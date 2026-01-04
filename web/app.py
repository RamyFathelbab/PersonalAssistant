#!/usr/bin/env python3
"""
Web Interface for AI Personal Assistant
Built with FastAPI and WebSockets for real-time interaction
"""

import asyncio
import sys
from pathlib import Path
from typing import List, Dict
from datetime import datetime
import json

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Request
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import uvicorn
from dotenv import load_dotenv

from tools.memory_manager import MemoryManager, ConversationMemory, load_personality_profile

# Load environment
load_dotenv()

# Initialize FastAPI app
app = FastAPI(title="AI Personal Assistant")

# Setup static files and templates
app.mount("/static", StaticFiles(directory=Path(__file__).parent / "static"), name="static")
templates = Jinja2Templates(directory=Path(__file__).parent / "templates")

# Initialize managers
memory_manager = MemoryManager()
conversation_memory = ConversationMemory()


class ConnectionManager:
    """Manages WebSocket connections"""

    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def send_message(self, message: dict, websocket: WebSocket):
        await websocket.send_json(message)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            await connection.send_json(message)


manager = ConnectionManager()


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Main chat interface"""
    return templates.TemplateResponse("index.html", {
        "request": request,
        "title": "AI Personal Assistant"
    })


@app.get("/api/profile")
async def get_profile():
    """Get user personality profile"""
    personality = load_personality_profile()
    return {
        "profile": personality[:500] + "..." if len(personality) > 500 else personality,
        "has_profile": Path("CLAUDE.md").exists()
    }


@app.get("/api/memory")
async def get_memory():
    """Get memory summary"""
    memory_content = memory_manager.load_all_memory()
    goals = memory_manager.get_goals_summary()

    return {
        "goals": goals,
        "memory_preview": memory_content[:1000] + "..." if len(memory_content) > 1000 else memory_content,
        "files": {
            "preferences": memory_manager.preferences_file.exists(),
            "goals": memory_manager.goals_file.exists(),
            "habits": memory_manager.habits_file.exists(),
            "context": memory_manager.context_file.exists(),
            "learning": memory_manager.learning_file.exists()
        }
    }


@app.get("/api/history")
async def get_history(limit: int = 20):
    """Get conversation history"""
    history = conversation_memory.get_conversation_history(limit=limit)
    return {"history": history}


@app.post("/api/memory/add-note")
async def add_memory_note(data: dict):
    """Add a note to memory"""
    note_type = data.get("type", "insight")
    content = data.get("content", "")

    if note_type == "preference":
        memory_manager.add_preference("user_added", content)
    elif note_type == "habit":
        memory_manager.add_habit(content)
    elif note_type == "insight":
        memory_manager.add_insight(content)
    else:
        return {"success": False, "error": "Invalid note type"}

    return {"success": True}


@app.websocket("/ws/chat")
async def websocket_chat(websocket: WebSocket):
    """WebSocket endpoint for real-time chat"""
    await manager.connect(websocket)

    try:
        # Send welcome message
        await manager.send_message({
            "type": "system",
            "content": "Connected to AI Personal Assistant",
            "timestamp": datetime.now().isoformat()
        }, websocket)

        # Load context
        personality = load_personality_profile()
        memory = memory_manager.load_all_memory()

        # Check if SDK is available
        try:
            from claude_agent_sdk import query, ClaudeAgentOptions
            sdk_available = True
        except ImportError:
            sdk_available = False
            await manager.send_message({
                "type": "error",
                "content": "Claude Agent SDK not installed. Install with: pip install claude-agent-sdk",
                "timestamp": datetime.now().isoformat()
            }, websocket)

        while True:
            # Receive message from client
            data = await websocket.receive_json()
            user_message = data.get("message", "")

            if not user_message:
                continue

            # Log user message
            conversation_memory.add_message("user", user_message)

            # Send acknowledgment
            await manager.send_message({
                "type": "user",
                "content": user_message,
                "timestamp": datetime.now().isoformat()
            }, websocket)

            if not sdk_available:
                # Fallback response
                response = "I'm currently in offline mode. Please install the Claude Agent SDK to enable full functionality."
                conversation_memory.add_message("assistant", response)

                await manager.send_message({
                    "type": "assistant",
                    "content": response,
                    "timestamp": datetime.now().isoformat()
                }, websocket)
                continue

            # Process with Claude Agent SDK
            try:
                # Build prompt with context
                prompt = f"""
{personality}

---

MEMORY & CONTEXT:

{memory}

---

USER REQUEST: {user_message}

Respond naturally and helpfully based on what you know about this person.
"""

                # Send typing indicator
                await manager.send_message({
                    "type": "typing",
                    "content": "Assistant is thinking...",
                    "timestamp": datetime.now().isoformat()
                }, websocket)

                # Query the agent
                full_response = ""

                async for message in query(
                    prompt=prompt,
                    options=ClaudeAgentOptions(
                        allowed_tools=["Read", "Write", "WebSearch", "Bash"],
                        permission_mode="acceptEdits"
                    )
                ):
                    # Stream the response
                    if hasattr(message, 'content'):
                        content = str(message.content)
                    elif hasattr(message, 'result'):
                        content = str(message.result)
                    else:
                        content = str(message)

                    full_response += content

                    # Send chunk to client
                    await manager.send_message({
                        "type": "assistant_chunk",
                        "content": content,
                        "timestamp": datetime.now().isoformat()
                    }, websocket)

                # Log assistant response
                conversation_memory.add_message("assistant", full_response)

                # Send completion signal
                await manager.send_message({
                    "type": "assistant_complete",
                    "timestamp": datetime.now().isoformat()
                }, websocket)

            except Exception as e:
                error_message = f"Error processing request: {str(e)}"
                await manager.send_message({
                    "type": "error",
                    "content": error_message,
                    "timestamp": datetime.now().isoformat()
                }, websocket)

    except WebSocketDisconnect:
        manager.disconnect(websocket)
    except Exception as e:
        print(f"WebSocket error: {e}")
        manager.disconnect(websocket)


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "has_profile": Path("CLAUDE.md").exists(),
        "memory_files": {
            "preferences": memory_manager.preferences_file.exists(),
            "goals": memory_manager.goals_file.exists(),
            "habits": memory_manager.habits_file.exists(),
            "context": memory_manager.context_file.exists(),
            "learning": memory_manager.learning_file.exists()
        }
    }


def main():
    """Run the web server"""
    import os

    host = os.getenv("WEB_HOST", "127.0.0.1")
    port = int(os.getenv("WEB_PORT", 8000))

    print("\n" + "="*60)
    print("AI PERSONAL ASSISTANT - Web Interface")
    print("="*60)
    print(f"\n🌐 Server starting at: http://{host}:{port}")
    print("\nPress Ctrl+C to stop\n")

    uvicorn.run(app, host=host, port=port)


if __name__ == "__main__":
    main()

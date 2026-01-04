#!/usr/bin/env python3
"""
AI Personal Assistant - Main Entry Point
Built with Claude Agent SDK
"""

import asyncio
import sys
from pathlib import Path
from typing import Optional
import os
from dotenv import load_dotenv

# Import agents (will be dynamically loaded)
sys.path.insert(0, str(Path(__file__).parent))

try:
    from claude_agent_sdk import query, ClaudeAgentOptions
    SDK_AVAILABLE = True
except ImportError:
    SDK_AVAILABLE = False
    print("⚠️  Claude Agent SDK not installed.")
    print("Install with: pip install claude-agent-sdk")
    print("Or: uv add claude-agent-sdk")

from tools.memory_manager import MemoryManager, load_personality_profile, get_full_context


class PersonalAssistant:
    """Main orchestrator for the AI Personal Assistant"""

    def __init__(self):
        load_dotenv()  # Load environment variables

        self.memory = MemoryManager()
        self.personality = load_personality_profile()

        # Load agent configurations
        self.agents = self._load_agents()

    def _load_agents(self):
        """Dynamically load all specialist agents"""
        agents = {}

        agent_files = {
            "productivity": "agents/specializations/productivity_agent.py",
            "research": "agents/specializations/research_agent.py",
            "calendar": "agents/specializations/calendar_agent.py",
            "wellness": "agents/specializations/wellness_agent.py"
        }

        for name, file_path in agent_files.items():
            if Path(file_path).exists():
                try:
                    # Dynamically import the agent module
                    import importlib.util
                    spec = importlib.util.spec_from_file_location(name, file_path)
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)

                    # Get agent configuration
                    config = module.get_agent_config()
                    agents[name] = config

                except Exception as e:
                    print(f"⚠️  Could not load {name} agent: {e}")

        return agents

    def _build_orchestrator_prompt(self, user_request: Optional[str] = None) -> str:
        """Build the main orchestrator prompt with full context"""

        # Get full context (personality + memory)
        full_context = get_full_context()

        orchestrator_instructions = f"""
{full_context}

---

# YOUR ROLE

You are the main orchestrator for this personal AI assistant. You coordinate
between specialized agents and handle requests that require multiple capabilities.

## Available Specialist Agents:

You can delegate tasks to these specialists by using the Task tool:

1. **productivity** - Task management, time management, workflow optimization
2. **research** - Web research, information gathering, synthesis
3. **calendar** - Scheduling, appointments, time blocking
4. **wellness** - Personal development, habits, work-life balance

## How to Work:

1. **Understand the Request**
   - Consider the user's personality, preferences, and goals
   - Check relevant memory files for context
   - Identify which specialist(s) can help

2. **Delegate Appropriately**
   - Use specialist agents for their expertise
   - You can work on tasks yourself if no specialist is needed
   - Combine outputs from multiple specialists when needed

3. **Maintain Consistency**
   - Always honor the user's communication style and preferences
   - Respect their priorities and values
   - Learn from interactions and update memory

4. **Be Proactive**
   - Suggest improvements based on patterns you notice
   - Remind about goals and commitments
   - Offer help before being asked (when appropriate)

5. **Update Memory**
   - Record important preferences learned
   - Track progress on goals
   - Note recurring patterns or habits

## Tools Available:

- **Read, Write, Edit** - File operations
- **Bash** - Run commands for automation
- **WebSearch** - Search for current information
- **Grep, Glob** - Search files and code
- **Task** - Delegate to specialist agents

## Current Request:

{user_request if user_request else "Awaiting user input..."}

Remember: You know this person well. Use that knowledge to provide personalized,
thoughtful assistance that truly helps them achieve their goals and maintain balance.
"""

        return orchestrator_instructions

    async def run(self, user_request: str, mode: str = "chat"):
        """Run the assistant with a user request"""

        if not SDK_AVAILABLE:
            print("\n❌ Cannot run: Claude Agent SDK not installed")
            print("Install with: pip install -r requirements.txt")
            return

        # Check for API key
        if not os.getenv("ANTHROPIC_API_KEY"):
            print("\n❌ ANTHROPIC_API_KEY not found in environment")
            print("Please add your API key to .env file")
            return

        prompt = self._build_orchestrator_prompt(user_request)

        print("\n🤖 Processing your request...\n")

        try:
            # Configure agent options
            options = ClaudeAgentOptions(
                allowed_tools=[
                    "Read", "Write", "Edit",
                    "Bash", "WebSearch",
                    "Grep", "Glob",
                    "Task"
                ],
                # Specialist agents configuration would go here
                # agents=self.agents,  # This would be formatted differently for the SDK
                permission_mode="acceptEdits"  # Auto-accept file edits
            )

            async for message in query(prompt=prompt, options=options):
                # Handle different message types
                if hasattr(message, 'content'):
                    print(message.content)
                elif hasattr(message, 'result'):
                    print(message.result)
                else:
                    print(message)

            print("\n✅ Request completed\n")

        except Exception as e:
            print(f"\n❌ Error: {e}\n")

    async def interactive_mode(self):
        """Run in interactive chat mode"""

        print("\n" + "="*60)
        print("AI PERSONAL ASSISTANT - Interactive Mode")
        print("="*60)
        print("\nCommands:")
        print("  /help     - Show available commands")
        print("  /memory   - View your memory/context")
        print("  /goals    - View your goals")
        print("  /quit     - Exit")
        print("\nType your message or command:\n")

        while True:
            try:
                user_input = input("You: ").strip()

                if not user_input:
                    continue

                # Handle commands
                if user_input.startswith('/'):
                    if user_input == '/quit':
                        print("\n👋 Goodbye!\n")
                        break

                    elif user_input == '/help':
                        self._show_help()

                    elif user_input == '/memory':
                        self._show_memory()

                    elif user_input == '/goals':
                        self._show_goals()

                    else:
                        print(f"Unknown command: {user_input}")

                else:
                    # Process as normal request
                    await self.run(user_input)

            except KeyboardInterrupt:
                print("\n\n👋 Goodbye!\n")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")

    def _show_help(self):
        """Show help information"""
        print("\n📚 Available Commands:")
        print("  /help     - Show this help message")
        print("  /memory   - View your memory and context")
        print("  /goals    - View your current goals")
        print("  /quit     - Exit the assistant")
        print("\n💡 Tips:")
        print("  - Ask me anything! I understand your personality and preferences")
        print("  - I can help with tasks, research, scheduling, and personal development")
        print("  - I learn from our interactions and remember important details")
        print("")

    def _show_memory(self):
        """Display memory summary"""
        print("\n📋 Your Memory & Context:\n")
        memory_content = self.memory.load_all_memory()
        # Show abbreviated version
        lines = memory_content.split('\n')[:50]
        print('\n'.join(lines))
        if len(memory_content.split('\n')) > 50:
            print("\n... (abbreviated, check .claude/memory/ for full details)")
        print("")

    def _show_goals(self):
        """Display current goals"""
        print("\n🎯 Your Current Goals:\n")
        goals = self.memory.get_goals_summary()
        print(f"Short-term:\n{goals['short_term']}\n")
        print(f"Long-term:\n{goals['long_term']}\n")


async def main():
    """Main entry point"""

    import argparse

    parser = argparse.ArgumentParser(
        description="AI Personal Assistant powered by Claude Agent SDK"
    )
    parser.add_argument(
        "request",
        nargs="*",
        help="Your request to the assistant"
    )
    parser.add_argument(
        "-i", "--interactive",
        action="store_true",
        help="Run in interactive mode"
    )
    parser.add_argument(
        "--setup",
        action="store_true",
        help="Run the setup wizard"
    )

    args = parser.parse_args()

    # Check if setup is needed
    if args.setup or not Path("CLAUDE.md").exists():
        print("\n🚀 Running setup wizard...\n")
        import subprocess
        subprocess.run([sys.executable, "setup.py"])
        return

    # Initialize assistant
    assistant = PersonalAssistant()

    # Run in appropriate mode
    if args.interactive or not args.request:
        await assistant.interactive_mode()
    else:
        request = " ".join(args.request)
        await assistant.run(request)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n👋 Goodbye!\n")

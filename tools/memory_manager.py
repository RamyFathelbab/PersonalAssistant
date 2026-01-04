"""
Memory Management System for Personal Assistant
Handles reading, writing, and updating memory files
"""

from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional
import json
import re


class MemoryManager:
    """Manages the AI assistant's memory system"""

    def __init__(self, memory_dir: str = ".claude/memory"):
        self.memory_dir = Path(memory_dir)
        self.memory_dir.mkdir(parents=True, exist_ok=True)

        # Memory file paths
        self.preferences_file = self.memory_dir / "preferences.md"
        self.goals_file = self.memory_dir / "goals.md"
        self.habits_file = self.memory_dir / "habits.md"
        self.context_file = self.memory_dir / "context.md"
        self.learning_file = self.memory_dir / "learning.md"

    def load_all_memory(self) -> str:
        """Load all memory files into a single context string"""
        memory_sections = []

        files = {
            "Current Context": self.context_file,
            "Goals": self.goals_file,
            "Preferences": self.preferences_file,
            "Habits & Routines": self.habits_file,
            "Learning & Insights": self.learning_file
        }

        for section_name, file_path in files.items():
            if file_path.exists():
                content = file_path.read_text()
                memory_sections.append(f"## {section_name}\n\n{content}")

        return "\n\n".join(memory_sections)

    def load_memory_file(self, filename: str) -> Optional[str]:
        """Load a specific memory file"""
        file_path = self.memory_dir / filename
        if file_path.exists():
            return file_path.read_text()
        return None

    def update_memory_file(self, filename: str, content: str):
        """Update a specific memory file"""
        file_path = self.memory_dir / filename
        file_path.write_text(content)
        self._update_timestamp(file_path)

    def append_to_memory(self, filename: str, section: str, content: str):
        """Append content to a specific section in a memory file"""
        file_path = self.memory_dir / filename

        if file_path.exists():
            existing_content = file_path.read_text()
        else:
            existing_content = f"# {filename.replace('.md', '').title()}\n\n"

        # Find the section or append at the end
        section_pattern = f"## {section}"
        if section_pattern in existing_content:
            # Insert after section header
            lines = existing_content.split('\n')
            new_lines = []
            in_section = False
            inserted = False

            for i, line in enumerate(lines):
                new_lines.append(line)
                if line.strip() == section_pattern and not inserted:
                    in_section = True
                elif in_section and line.startswith('## ') and not inserted:
                    # Found next section, insert before it
                    new_lines.insert(-1, content)
                    new_lines.insert(-1, "")
                    inserted = True
                    in_section = False

            if not inserted and in_section:
                # Section was last, append at end
                new_lines.append("")
                new_lines.append(content)

            existing_content = '\n'.join(new_lines)
        else:
            # Section doesn't exist, create it
            existing_content += f"\n\n## {section}\n\n{content}\n"

        self.update_memory_file(filename, existing_content)

    def add_preference(self, category: str, preference: str):
        """Add a learned preference"""
        timestamp = datetime.now().strftime("%Y-%m-%d")
        entry = f"- [{timestamp}] {preference}"
        self.append_to_memory("preferences.md", "Learned Patterns", entry)

    def add_habit(self, habit: str):
        """Add an observed habit"""
        timestamp = datetime.now().strftime("%Y-%m-%d")
        entry = f"- [{timestamp}] {habit}"
        self.append_to_memory("habits.md", "Observed Habits", entry)

    def add_insight(self, insight: str):
        """Add an insight or observation"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        entry = f"\n### {timestamp}\n{insight}\n"
        self.append_to_memory("learning.md", "Insights & Observations", entry)

    def update_context(self, context_type: str, content: str):
        """Update current context (projects, decisions, etc.)"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M")
        entry = f"\n### Updated {timestamp}\n{content}\n"
        self.append_to_memory("context.md", context_type, entry)

    def get_recent_context(self, days: int = 7) -> str:
        """Get context from recent interactions"""
        if not self.context_file.exists():
            return "No recent context available."

        content = self.context_file.read_text()

        # Extract entries from the last N days
        # This is a simple implementation - could be enhanced with actual date parsing
        return content

    def search_memory(self, query: str) -> List[Dict[str, str]]:
        """Search across all memory files for a query"""
        results = []

        for file_path in self.memory_dir.glob("*.md"):
            content = file_path.read_text()
            lines = content.split('\n')

            for i, line in enumerate(lines):
                if query.lower() in line.lower():
                    # Get context around the match
                    start = max(0, i - 2)
                    end = min(len(lines), i + 3)
                    context = '\n'.join(lines[start:end])

                    results.append({
                        "file": file_path.name,
                        "match": line.strip(),
                        "context": context
                    })

        return results

    def get_goals_summary(self) -> Dict[str, str]:
        """Extract goals summary"""
        if not self.goals_file.exists():
            return {"short_term": "Not set", "long_term": "Not set"}

        content = self.goals_file.read_text()

        # Simple extraction - could be enhanced
        short_term = self._extract_section(content, "Short-Term Goals")
        long_term = self._extract_section(content, "Long-Term Goals")

        return {
            "short_term": short_term or "Not set",
            "long_term": long_term or "Not set"
        }

    def _extract_section(self, content: str, section_name: str) -> Optional[str]:
        """Extract content from a specific section"""
        pattern = f"## {section_name}.*?(?=##|\Z)"
        match = re.search(pattern, content, re.DOTALL)

        if match:
            section_content = match.group(0)
            # Remove the header
            lines = section_content.split('\n')[1:]
            return '\n'.join(lines).strip()

        return None

    def _update_timestamp(self, file_path: Path):
        """Update the Last Updated timestamp in a file"""
        content = file_path.read_text()
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M')

        # Replace existing timestamp
        content = re.sub(
            r'\*\*Last Updated:\*\* .*',
            f'**Last Updated:** {timestamp}',
            content
        )

        file_path.write_text(content)

    def create_session_summary(self) -> str:
        """Create a summary of current session for next session"""
        summary = {
            "timestamp": datetime.now().isoformat(),
            "goals": self.get_goals_summary(),
            "recent_context": self.get_recent_context(days=1)
        }

        return json.dumps(summary, indent=2)

    def export_memory(self, export_path: str):
        """Export all memory to a single file for backup"""
        export_file = Path(export_path)
        all_memory = self.load_all_memory()

        header = f"""# Personal Assistant Memory Export
**Exported:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

---

"""
        export_file.write_text(header + all_memory)

    def import_memory(self, import_path: str):
        """Import memory from a backup file"""
        import_file = Path(import_path)
        if not import_file.exists():
            raise FileNotFoundError(f"Import file not found: {import_path}")

        # This is a placeholder - actual implementation would parse
        # the exported file and distribute content to appropriate files
        content = import_file.read_text()
        print(f"Import functionality - would process: {len(content)} characters")


class ConversationMemory:
    """Manages conversation history and session memory"""

    def __init__(self, history_dir: str = ".claude/history"):
        self.history_dir = Path(history_dir)
        self.history_dir.mkdir(parents=True, exist_ok=True)
        self.current_session_file = self.history_dir / "current_session.json"
        self.conversations = []

    def add_message(self, role: str, content: str, metadata: Optional[Dict] = None):
        """Add a message to conversation history"""
        message = {
            "timestamp": datetime.now().isoformat(),
            "role": role,  # 'user' or 'assistant'
            "content": content,
            "metadata": metadata or {}
        }
        self.conversations.append(message)
        self._save_session()

    def get_conversation_history(self, limit: int = 10) -> List[Dict]:
        """Get recent conversation history"""
        return self.conversations[-limit:]

    def save_session(self, session_name: Optional[str] = None):
        """Save current session to history"""
        if not session_name:
            session_name = f"session_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"

        session_file = self.history_dir / session_name

        session_data = {
            "start_time": self.conversations[0]["timestamp"] if self.conversations else None,
            "end_time": datetime.now().isoformat(),
            "messages": self.conversations
        }

        with open(session_file, 'w') as f:
            json.dump(session_data, f, indent=2)

        # Clear current session
        self.conversations = []

    def load_session(self, session_name: str):
        """Load a previous session"""
        session_file = self.history_dir / session_name

        if session_file.exists():
            with open(session_file, 'r') as f:
                session_data = json.load(f)
                self.conversations = session_data.get("messages", [])

    def _save_session(self):
        """Auto-save current session"""
        if self.conversations:
            with open(self.current_session_file, 'w') as f:
                json.dump(self.conversations, f, indent=2)

    def get_session_summary(self) -> str:
        """Generate a summary of the current session"""
        if not self.conversations:
            return "No conversation history in this session."

        user_messages = [m for m in self.conversations if m["role"] == "user"]
        assistant_messages = [m for m in self.conversations if m["role"] == "assistant"]

        summary = f"""Session Summary:
- Total messages: {len(self.conversations)}
- User messages: {len(user_messages)}
- Assistant responses: {len(assistant_messages)}
- Duration: {self._get_session_duration()}
"""
        return summary

    def _get_session_duration(self) -> str:
        """Calculate session duration"""
        if len(self.conversations) < 2:
            return "Just started"

        start = datetime.fromisoformat(self.conversations[0]["timestamp"])
        end = datetime.fromisoformat(self.conversations[-1]["timestamp"])
        duration = end - start

        minutes = duration.total_seconds() / 60
        if minutes < 60:
            return f"{int(minutes)} minutes"
        else:
            hours = minutes / 60
            return f"{hours:.1f} hours"


# Utility functions
def load_personality_profile(profile_path: str = "CLAUDE.md") -> str:
    """Load the personality profile from CLAUDE.md"""
    profile_file = Path(profile_path)

    if profile_file.exists():
        return profile_file.read_text()
    else:
        return "No personality profile found. Run setup.py to create one."


def get_full_context() -> str:
    """Get complete context including personality and memory"""
    personality = load_personality_profile()
    memory_manager = MemoryManager()
    memory = memory_manager.load_all_memory()

    context = f"""# PERSONALITY PROFILE

{personality}

---

# MEMORY & CONTEXT

{memory}
"""
    return context

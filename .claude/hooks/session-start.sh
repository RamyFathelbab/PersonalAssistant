#!/bin/bash
# Session Start Hook - Loads context for new AI assistant session

echo "🤖 Initializing AI Personal Assistant..."
echo "📋 Loading your profile and context..."

# Check if Python is available
if ! command -v python3 &> /dev/null; then
    echo "⚠️  Python3 not found. Please install Python to use full features."
    exit 0
fi

# Run the session initialization script
python3 << 'EOF'
import sys
from pathlib import Path
from datetime import datetime
import json

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

try:
    from tools.memory_manager import MemoryManager, ConversationMemory, load_personality_profile

    # Load personality profile
    print("\n" + "="*60)
    print("PERSONAL ASSISTANT SESSION START")
    print("="*60)

    # Check if setup has been run
    if not Path("CLAUDE.md").exists():
        print("\n⚠️  No personality profile found!")
        print("Please run: python setup.py")
        print("\nThis will help me understand your preferences and personality.")
        exit(0)

    # Load memory
    memory = MemoryManager()
    goals = memory.get_goals_summary()

    print(f"\n📅 Session started: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("\n📌 Your Current Goals:")
    print(f"\nShort-term: {goals['short_term'][:100]}..." if len(goals['short_term']) > 100 else f"\nShort-term: {goals['short_term']}")
    print(f"Long-term: {goals['long_term'][:100]}..." if len(goals['long_term']) > 100 else f"\nLong-term: {goals['long_term']}")

    # Load recent context
    recent = memory.get_recent_context(days=1)

    # Initialize conversation memory
    conv_memory = ConversationMemory()

    print("\n✅ Context loaded successfully!")
    print("="*60 + "\n")

    # Return context summary for the AI
    context_summary = {
        "session_start": datetime.now().isoformat(),
        "goals_loaded": True,
        "memory_loaded": True,
        "ready": True
    }

    print(json.dumps(context_summary))

except ImportError as e:
    print(f"\n⚠️  Memory system not fully initialized: {e}")
    print("Run: pip install -r requirements.txt")
except Exception as e:
    print(f"\n⚠️  Error loading context: {e}")

EOF

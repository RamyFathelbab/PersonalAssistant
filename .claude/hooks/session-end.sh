#!/bin/bash
# Session End Hook - Saves session summary and learnings

echo "💾 Saving session summary..."

python3 << 'EOF'
import sys
from pathlib import Path
from datetime import datetime

# Add project root to path
project_root = Path(__file__).parent.parent.parent
sys.path.insert(0, str(project_root))

try:
    from tools.memory_manager import MemoryManager, ConversationMemory

    memory = MemoryManager()
    conv_memory = ConversationMemory()

    # Save conversation history
    conv_memory.save_session()

    # Create session summary
    summary = memory.create_session_summary()

    print("\n" + "="*60)
    print("SESSION END")
    print("="*60)
    print(f"\n📅 Session ended: {datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("✅ Session summary saved")
    print("✅ Memory updated")
    print("\n" + "="*60 + "\n")

except Exception as e:
    print(f"⚠️  Error saving session: {e}")

EOF

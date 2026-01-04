# 🤖 AI Personal Assistant

An advanced AI-powered personal assistant built with the [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview). This assistant understands your personality, learns your preferences, and helps you achieve your goals through intelligent task management, research, scheduling, and personal development support.

## ✨ Features

### Core Capabilities
- 🧠 **Personality Understanding** - Learns and adapts to your communication style, preferences, and values
- 💾 **Persistent Memory** - Remembers your goals, habits, and context across sessions
- 🎯 **Goal Tracking** - Helps you set, track, and achieve short and long-term goals
- 📊 **Specialized Agents** - Delegates tasks to expert agents for productivity, research, scheduling, and wellness

### Interaction Modes
- 💬 **Web Interface** - Beautiful real-time chat interface with WebSockets
- ⌨️ **CLI Interface** - Command-line interaction for quick tasks
- 🔄 **Interactive Mode** - Conversational sessions with context retention

### Intelligence Features
- 🔍 **Web Research** - Searches and synthesizes information from the web
- 📅 **Calendar Management** - Intelligent scheduling and time management
- ✅ **Task Organization** - Smart prioritization and workflow optimization
- 🌱 **Personal Development** - Habit tracking and wellness coaching

### Extensibility
- 🔌 **MCP Integration** - Connect to external services (Calendar, Slack, GitHub, etc.)
- 🎨 **Customizable Agents** - Add new specialist agents easily
- 🪝 **Session Hooks** - Automatic context loading and session management

## 🚀 Quick Start

### Prerequisites

- Python 3.9 or higher
- [Claude Code CLI](https://claude.ai/download) (optional but recommended)
- Anthropic API key ([Get one here](https://console.anthropic.com/))

### Installation

1. **Clone or download this repository**

```bash
cd PersonalAssistant
```

2. **Install dependencies**

```bash
# Using pip
pip install -r requirements.txt

# Or using uv (recommended)
uv sync
```

3. **Run the setup wizard**

```bash
python setup.py
```

This interactive setup will:
- Ask about your personality and preferences
- Create your personalized CLAUDE.md profile
- Set up the memory system
- Generate configuration files

4. **Configure your API key**

```bash
# Copy the example env file
cp .env.example .env

# Edit .env and add your Anthropic API key
nano .env  # or use your preferred editor
```

Add your API key:
```
ANTHROPIC_API_KEY=your-actual-api-key-here
```

5. **Run the assistant!**

```bash
# Web interface (recommended for first use)
python web/app.py

# Or CLI mode
python main.py -i

# Or one-off command
python main.py "Help me plan my day"
```

## 📖 Usage Guide

### Web Interface

The web interface provides a beautiful, real-time chat experience:

```bash
python web/app.py
```

Then open your browser to: `http://127.0.0.1:8000`

Features:
- Real-time streaming responses
- Conversation history
- Quick action shortcuts
- Profile and goals sidebar
- Mobile-responsive design

### CLI Interface

#### Interactive Mode

```bash
python main.py -i
```

Commands available in interactive mode:
- `/help` - Show available commands
- `/memory` - View your memory and context
- `/goals` - View your current goals
- `/quit` - Exit the assistant

#### One-off Commands

```bash
# Ask a question
python main.py "What should I focus on today?"

# Get help with planning
python main.py "Help me break down this project into tasks"

# Research assistance
python main.py "Research the latest developments in AI agents"
```

## 🧩 Architecture

### Project Structure

```
PersonalAssistant/
├── main.py                      # Main orchestrator agent
├── setup.py                     # Interactive setup wizard
├── requirements.txt             # Python dependencies
│
├── .claude/
│   ├── memory/                  # Persistent memory files
│   │   ├── preferences.md       # Learned preferences
│   │   ├── goals.md             # Your goals
│   │   ├── habits.md            # Observed habits
│   │   ├── context.md           # Current context
│   │   └── learning.md          # Insights and learnings
│   ├── hooks/
│   │   ├── session-start.sh     # Session initialization
│   │   └── session-end.sh       # Session cleanup
│   └── history/                 # Conversation history
│
├── agents/
│   └── specializations/
│       ├── productivity_agent.py    # Task & time management
│       ├── research_agent.py        # Research & synthesis
│       ├── calendar_agent.py        # Scheduling specialist
│       └── wellness_agent.py        # Personal development
│
├── tools/
│   └── memory_manager.py        # Memory system
│
├── web/
│   ├── app.py                   # FastAPI web server
│   ├── templates/
│   │   └── index.html           # Web UI
│   └── static/                  # Static assets
│
├── config/
│   ├── mcp_servers.json         # MCP integrations
│   ├── agent_config.json        # Agent configuration
│   └── settings.json            # User settings (generated)
│
├── CLAUDE.md                    # Your personality profile (generated)
└── .env                         # API keys and secrets
```

### Specialist Agents

The assistant uses specialized sub-agents for different domains:

1. **Productivity Agent** (`productivity_agent.py`)
   - Task organization and prioritization
   - Time blocking and workflow optimization
   - Focus and deep work strategies

2. **Research Agent** (`research_agent.py`)
   - Web research and information gathering
   - Source verification and synthesis
   - Decision-support analysis

3. **Calendar Agent** (`calendar_agent.py`)
   - Intelligent scheduling
   - Time allocation optimization
   - Conflict prevention

4. **Wellness Agent** (`wellness_agent.py`)
   - Goal achievement support
   - Habit development
   - Work-life balance coaching

## 🎨 Customization

### Updating Your Profile

Re-run the setup to update your personality profile:

```bash
python setup.py
```

Or manually edit `CLAUDE.md` to adjust:
- Communication preferences
- Priorities and values
- Working hours and energy patterns
- Goals and focus areas

### Adding New Agents

Create a new file in `agents/specializations/`:

```python
# agents/specializations/my_agent.py

AGENT_DESCRIPTION = "Brief description of what this agent does"

AGENT_PROMPT = """
You are a specialist in [domain].

Your expertise includes:
- Capability 1
- Capability 2

When helping the user:
1. Do this
2. Do that
"""

ALLOWED_TOOLS = ["Read", "Write", "WebSearch"]
MODEL = "sonnet"

def get_agent_config():
    return {
        "description": AGENT_DESCRIPTION,
        "prompt": AGENT_PROMPT,
        "tools": ALLOWED_TOOLS,
        "model": MODEL
    }
```

The orchestrator will automatically load it on next run.

### Configuring MCP Servers

Edit `config/mcp_servers.json` to enable integrations:

```json
{
  "mcpServers": {
    "google-calendar": {
      "enabled": true,  // Change to true
      "command": "uvx",
      "args": ["mcp-server-google-calendar"],
      "env": {
        "GOOGLE_CALENDAR_CREDENTIALS": "${GOOGLE_CALENDAR_CREDENTIALS}"
      }
    }
  }
}
```

Then add credentials to `.env`:
```
GOOGLE_CALENDAR_CREDENTIALS=/path/to/credentials.json
```

## 🔧 Advanced Configuration

### Memory System

The memory system automatically:
- Tracks your preferences and patterns
- Records important decisions
- Monitors progress on goals
- Learns from interactions

Memory files are in `.claude/memory/`:
- `preferences.md` - Communication style, work patterns
- `goals.md` - Short and long-term goals
- `habits.md` - Recurring patterns and habits
- `context.md` - Current projects and pending decisions
- `learning.md` - Insights and knowledge base

### Session Hooks

Hooks run automatically at session start/end:

**Session Start** (`.claude/hooks/session-start.sh`):
- Loads your profile and context
- Displays current goals
- Initializes conversation memory

**Session End** (`.claude/hooks/session-end.sh`):
- Saves conversation history
- Creates session summary
- Updates memory files

### Agent Configuration

Edit `config/agent_config.json` to:
- Enable/disable specialist agents
- Change models (sonnet, opus, haiku)
- Adjust temperature and token limits
- Configure tool permissions

## 📚 Examples

### Daily Planning

```bash
python main.py "What should I focus on today?"
```

The assistant will:
- Review your goals and priorities
- Consider your energy patterns
- Check your calendar
- Suggest a prioritized task list

### Research Task

```bash
python main.py "Research the best project management tools for solo developers"
```

The research agent will:
- Search for current information
- Compare options
- Provide pros/cons
- Make recommendations based on your preferences

### Goal Setting

```bash
python main.py -i
```

Then in interactive mode:
```
You: Help me set a goal to learn Python better
Assistant: I'll help you create a learning goal. Let me break this down:
1. What specific aspect of Python? (e.g., web development, data science, automation)
2. What's your current skill level?
3. What's your target deadline?
4. How much time can you dedicate per week?

Based on your answers, I'll create a structured learning plan with milestones.
```

The wellness agent will help you set SMART goals and track progress.

## 🔌 Integrations

### Available MCP Servers

The assistant supports these external integrations via MCP:

- **Google Calendar** - Sync and manage your calendar
- **Slack** - Send messages and manage channels
- **GitHub** - Track issues, PRs, and repositories
- **Brave Search** - Enhanced web search capabilities
- **Memory Server** - Additional persistent memory storage

See `config/mcp_servers.json` for configuration.

### Setting Up Integrations

1. **Google Calendar Example:**

```bash
# Install the MCP server
npx -y @modelcontextprotocol/server-google-calendar

# Get credentials from Google Cloud Console
# https://developers.google.com/calendar/api/quickstart/python

# Add to .env
GOOGLE_CALENDAR_CREDENTIALS=/path/to/credentials.json

# Enable in config/mcp_servers.json
"google-calendar": {
  "enabled": true
}
```

2. **Slack Example:**

```bash
# Create a Slack app at https://api.slack.com/apps

# Add to .env
SLACK_BOT_TOKEN=xoxb-your-token
SLACK_TEAM_ID=your-team-id

# Enable in config/mcp_servers.json
"slack": {
  "enabled": true
}
```

## 🛠️ Troubleshooting

### Common Issues

**"Claude Agent SDK not installed"**
```bash
pip install claude-agent-sdk
# or
uv add claude-agent-sdk
```

**"ANTHROPIC_API_KEY not found"**
- Make sure you've created `.env` from `.env.example`
- Add your API key: `ANTHROPIC_API_KEY=your-key-here`

**Web interface won't start**
```bash
# Make sure all dependencies are installed
pip install fastapi uvicorn websockets

# Check if port 8000 is available
lsof -i :8000

# Use a different port
WEB_PORT=3000 python web/app.py
```

**Session hooks not running**
```bash
# Make hooks executable
chmod +x .claude/hooks/*.sh

# Check Python path in hooks
which python3
```

### Getting Help

- 📖 [Claude Agent SDK Documentation](https://platform.claude.com/docs/en/agent-sdk/overview)
- 💬 [Anthropic Community](https://community.anthropic.com/)
- 🐛 [Report Issues](https://github.com/anthropics/claude-agent-sdk/issues)

## 🔐 Security & Privacy

### Your Data

- **Local Storage**: All memory and conversations are stored locally on your machine
- **API Calls**: Requests go directly to Anthropic's API
- **No Third-Party Storage**: Your data is not stored on any external servers
- **API Key Security**: Keep your `.env` file secure and never commit it to version control

### Best Practices

1. Never commit `.env` or `CLAUDE.md` to public repositories
2. Use environment variables for sensitive data
3. Regularly backup your `.claude/memory/` directory
4. Review memory files periodically to ensure accuracy

## 🚧 Roadmap

Future enhancements planned:

- [ ] Voice interaction mode
- [ ] Mobile app interface
- [ ] Automated daily/weekly reports
- [ ] Integration with more productivity tools
- [ ] Multi-user support (family/team mode)
- [ ] Advanced analytics and insights dashboard
- [ ] Plugin system for community extensions

## 📄 License

This project is provided as-is for personal use. Built with the Claude Agent SDK.

## 🙏 Acknowledgments

- Built with [Claude Agent SDK](https://platform.claude.com/docs/en/agent-sdk/overview) by Anthropic
- Inspired by the vision of truly personal AI assistants
- Thanks to the Claude Code and Agent SDK teams

## 🤝 Contributing

This is a personal project template, but feel free to:
- Fork and customize for your own needs
- Share improvements and ideas
- Report bugs or suggest features

---

**Built with ❤️ using Claude Agent SDK**

For questions or support, consult the [official documentation](https://platform.claude.com/docs/en/agent-sdk/overview).

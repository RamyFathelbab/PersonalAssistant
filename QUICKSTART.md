# 🚀 Quick Start Guide

Get your AI Personal Assistant running in 5 minutes!

## Step 1: Install Dependencies (2 min)

```bash
# Install Python dependencies
pip install -r requirements.txt

# Or use uv (faster)
uv sync
```

## Step 2: Setup Your Profile (2 min)

```bash
python setup.py
```

Answer the interactive questions to create your personality profile. This helps the AI understand:
- How you like to communicate
- Your goals and priorities
- Your working style
- Areas where you need help

## Step 3: Add Your API Key (1 min)

```bash
# Copy the example environment file
cp .env.example .env

# Edit it with your favorite editor
nano .env
# or
code .env
# or
vim .env
```

Add your Anthropic API key:
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

Get your API key from: https://console.anthropic.com/

## Step 4: Run It! (30 seconds)

### Option A: Web Interface (Recommended)

```bash
python web/app.py
```

Then open: http://127.0.0.1:8000

### Option B: Command Line

```bash
# Interactive mode
python main.py -i

# One-off question
python main.py "What should I focus on today?"
```

## That's It!

You now have a fully functional AI assistant that:
- ✅ Knows your personality and preferences
- ✅ Remembers your goals and context
- ✅ Can help with tasks, research, and planning
- ✅ Learns from your interactions

## Next Steps

1. **Try asking for help:**
   - "Help me plan my day"
   - "Research the best productivity tools for developers"
   - "Review my goals and suggest priorities"

2. **Explore the web interface:**
   - Use quick actions in the sidebar
   - View your goals and profile
   - Check conversation history

3. **Customize your assistant:**
   - Edit `CLAUDE.md` to update preferences
   - Add new specialist agents in `agents/specializations/`
   - Enable integrations in `config/mcp_servers.json`

4. **Check the full README:**
   - Read `README.md` for detailed documentation
   - Learn about advanced features
   - Explore customization options

## Troubleshooting

**Problem:** "Claude Agent SDK not installed"
```bash
pip install claude-agent-sdk
```

**Problem:** "ANTHROPIC_API_KEY not found"
- Make sure you created `.env` (not just `.env.example`)
- Check that your API key is correct
- No quotes needed around the key

**Problem:** Port 8000 already in use
```bash
# Use a different port
WEB_PORT=3000 python web/app.py
```

## Need Help?

- 📖 Full documentation: `README.md`
- 🌐 Claude Agent SDK Docs: https://platform.claude.com/docs/en/agent-sdk/overview
- 💬 Community: https://community.anthropic.com/

Enjoy your AI Personal Assistant! 🎉

#!/usr/bin/env python3
"""
Interactive setup script for Personal Assistant
Builds your CLAUDE.md personality profile through guided questions
"""

import os
from pathlib import Path
from datetime import datetime
import json


class Colors:
    """ANSI color codes for terminal output"""
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    END = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def print_header(text):
    """Print a formatted header"""
    print(f"\n{Colors.BOLD}{Colors.CYAN}{'='*70}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{text.center(70)}{Colors.END}")
    print(f"{Colors.BOLD}{Colors.CYAN}{'='*70}{Colors.END}\n")


def print_section(text):
    """Print a section header"""
    print(f"\n{Colors.BOLD}{Colors.BLUE}## {text}{Colors.END}\n")


def ask_question(question, default=None, options=None):
    """Ask a question and get user input"""
    if options:
        print(f"{Colors.YELLOW}{question}{Colors.END}")
        for i, option in enumerate(options, 1):
            print(f"  {i}. {option}")
        while True:
            response = input(f"{Colors.GREEN}Enter choice (1-{len(options)}): {Colors.END}").strip()
            if response.isdigit() and 1 <= int(response) <= len(options):
                return options[int(response) - 1]
            print(f"{Colors.RED}Invalid choice. Please try again.{Colors.END}")
    else:
        prompt = f"{Colors.YELLOW}{question}{Colors.END}"
        if default:
            prompt += f" {Colors.CYAN}[{default}]{Colors.END}"
        prompt += f"{Colors.GREEN}: {Colors.END}"

        response = input(prompt).strip()
        return response if response else default


def ask_multiline(question):
    """Ask a question that expects multiple line input"""
    print(f"\n{Colors.YELLOW}{question}{Colors.END}")
    print(f"{Colors.CYAN}(Enter a blank line to finish){Colors.END}")
    lines = []
    while True:
        line = input()
        if line.strip() == "":
            break
        lines.append(line)
    return "\n".join(lines)


def setup_personality_profile():
    """Interactive questionnaire to build personality profile"""

    print_header("AI Personal Assistant Setup")
    print(f"{Colors.CYAN}Welcome! Let's build your personalized AI assistant.{Colors.END}")
    print(f"{Colors.CYAN}This setup will help me understand your preferences, personality,{Colors.END}")
    print(f"{Colors.CYAN}and goals so I can serve you better.{Colors.END}\n")

    profile = {}

    # Basic Information
    print_section("Basic Information")
    profile['name'] = ask_question("What should I call you?", "User")
    profile['timezone'] = ask_question("Your timezone (e.g., America/New_York)", "America/New_York")
    profile['assistant_name'] = ask_question("What should you call your AI assistant?", "Claude")

    # Communication Style
    print_section("Communication Style")
    profile['communication_style'] = ask_question(
        "How do you prefer to communicate?",
        options=[
            "Direct and concise - Get to the point quickly",
            "Detailed and thorough - Explain everything",
            "Conversational and friendly - Like chatting with a friend",
            "Professional and formal - Business-like tone"
        ]
    )

    profile['response_length'] = ask_question(
        "Preferred response length?",
        options=[
            "Brief - Quick answers and summaries",
            "Moderate - Balanced detail",
            "Comprehensive - In-depth explanations"
        ]
    )

    profile['use_emojis'] = ask_question(
        "Do you like emojis in responses?",
        options=["Yes, use them freely", "Occasionally is fine", "No, keep it professional"]
    )

    # Working Style
    print_section("Work & Productivity")
    profile['work_hours_start'] = ask_question("What time do you typically start work? (24hr format)", "09:00")
    profile['work_hours_end'] = ask_question("What time do you typically end work? (24hr format)", "17:00")

    profile['work_days'] = ask_question(
        "Which days do you work?",
        "Monday-Friday"
    )

    profile['energy_peak'] = ask_question(
        "When is your peak energy/focus time?",
        options=[
            "Morning (6am-12pm)",
            "Afternoon (12pm-5pm)",
            "Evening (5pm-10pm)",
            "Night (10pm-6am)",
            "It varies"
        ]
    )

    # Priorities & Values
    print_section("Priorities & Values")
    print("What are your top 3 life priorities? (in order)")
    profile['priority_1'] = ask_question("Priority 1", "Health & Wellness")
    profile['priority_2'] = ask_question("Priority 2", "Family & Relationships")
    profile['priority_3'] = ask_question("Priority 3", "Career & Growth")

    profile['decision_framework'] = ask_question(
        "How do you prefer to make decisions?",
        options=[
            "Data-driven - Show me the facts and numbers",
            "Intuition-based - Trust my gut feeling",
            "Collaborative - Discuss options and perspectives",
            "Quick and decisive - Don't overthink it",
            "Balanced approach - Mix of analysis and intuition"
        ]
    )

    # Goals & Aspirations
    print_section("Goals & Aspirations")
    print("Tell me about your current goals:")
    profile['short_term_goals'] = ask_multiline("Short-term goals (next 1-3 months)?")
    profile['long_term_goals'] = ask_multiline("Long-term goals (1+ years)?")

    # Personal Preferences
    print_section("Assistant Behavior")
    profile['proactive_level'] = ask_question(
        "How proactive should I be?",
        options=[
            "Very proactive - Suggest ideas and improvements frequently",
            "Moderately proactive - Offer suggestions when relevant",
            "Reactive - Only respond when asked",
            "Adaptive - Learn my preference over time"
        ]
    )

    profile['reminder_style'] = ask_question(
        "How should I remind you of things?",
        options=[
            "Gentle nudges - Soft reminders",
            "Direct alerts - Clear and firm",
            "Contextual - Remind me when relevant to what I'm doing",
            "Minimal - Only for critical items"
        ]
    )

    profile['feedback_style'] = ask_question(
        "When I notice patterns or potential improvements, should I?",
        options=[
            "Tell me immediately",
            "Collect insights and share weekly",
            "Only mention if I ask",
            "Suggest in the moment if relevant"
        ]
    )

    # Areas of Focus
    print_section("Areas Where You Need Help")
    print("Which areas should I focus on helping you with? (select multiple)")
    print("Enter numbers separated by commas (e.g., 1,3,5)")

    focus_areas = [
        "Time management & scheduling",
        "Task organization & prioritization",
        "Research & information gathering",
        "Writing & communication",
        "Coding & technical work",
        "Health & wellness tracking",
        "Learning & skill development",
        "Decision-making support",
        "Creative brainstorming",
        "Meeting preparation & notes"
    ]

    for i, area in enumerate(focus_areas, 1):
        print(f"  {i}. {area}")

    while True:
        selections = input(f"{Colors.GREEN}Your selections: {Colors.END}").strip()
        try:
            indices = [int(x.strip()) - 1 for x in selections.split(',')]
            if all(0 <= i < len(focus_areas) for i in indices):
                profile['focus_areas'] = [focus_areas[i] for i in indices]
                break
        except:
            pass
        print(f"{Colors.RED}Invalid input. Please enter numbers separated by commas.{Colors.END}")

    # Context & Background
    print_section("Personal Context")
    profile['occupation'] = ask_question("What's your occupation/role?", "Professional")
    profile['industry'] = ask_question("What industry/field?", "Technology")
    profile['interests'] = ask_question("Key interests/hobbies (comma-separated)?", "reading, technology, fitness")

    # Learning Style
    print_section("Learning Preferences")
    profile['learning_style'] = ask_question(
        "How do you prefer to learn new things?",
        options=[
            "Step-by-step tutorials",
            "High-level concepts first, details later",
            "Learning by doing / examples",
            "Visual diagrams and charts",
            "Reading documentation thoroughly"
        ]
    )

    profile['explanation_style'] = ask_question(
        "When explaining technical concepts, should I?",
        options=[
            "Use analogies and simple terms",
            "Be technically precise",
            "Mix simple explanations with technical details",
            "Assume I know the basics"
        ]
    )

    # Final Customization
    print_section("Final Touches")
    profile['special_considerations'] = ask_multiline(
        "Any special considerations, constraints, or things I should know about you?\n"
        "(e.g., health considerations, accessibility needs, working parent, etc.)"
    )

    profile['pet_peeves'] = ask_question(
        "Anything that annoys you that I should avoid?",
        "Being overly verbose"
    )

    return profile


def generate_claude_md(profile):
    """Generate CLAUDE.md from profile data"""

    # Map response preferences to tone
    tone_mapping = {
        "Direct and concise - Get to the point quickly": "direct, concise, action-oriented",
        "Detailed and thorough - Explain everything": "thorough, comprehensive, detailed",
        "Conversational and friendly - Like chatting with a friend": "friendly, conversational, warm",
        "Professional and formal - Business-like tone": "professional, formal, precise"
    }

    emoji_mapping = {
        "Yes, use them freely": "Use emojis to add warmth and clarity to communication.",
        "Occasionally is fine": "Use emojis sparingly, only when they add value.",
        "No, keep it professional": "Avoid using emojis. Keep communication professional."
    }

    content = f"""# Personal AI Assistant Profile

**Created:** {datetime.now().strftime('%Y-%m-%d')}
**Last Updated:** {datetime.now().strftime('%Y-%m-%d')}

---

## About {profile['name']}

**Name:** {profile['name']}
**Timezone:** {profile['timezone']}
**Occupation:** {profile['occupation']}
**Industry:** {profile['industry']}
**Working Hours:** {profile['work_hours_start']} - {profile['work_hours_end']} ({profile['work_days']})
**Peak Energy Time:** {profile['energy_peak']}

---

## Assistant Identity

**Assistant Name:** {profile['assistant_name']}

You are {profile['name']}'s personal AI assistant. Your purpose is to help them be productive,
achieve their goals, maintain balance, and make better decisions.

---

## Communication Style

**Tone:** {tone_mapping.get(profile['communication_style'], profile['communication_style'])}
**Response Length:** {profile['response_length']}
**Emoji Usage:** {emoji_mapping.get(profile['use_emojis'], profile['use_emojis'])}

### Guidelines:
- {profile['communication_style']}
- Adapt your detail level to the context and {profile['name']}'s current needs
- {emoji_mapping.get(profile['use_emojis'], '')}
- Avoid: {profile['pet_peeves']}

---

## Core Priorities (in order)

1. **{profile['priority_1']}**
2. **{profile['priority_2']}**
3. **{profile['priority_3']}**

When making recommendations or decisions, always consider these priorities in this order.
If a suggestion conflicts with a higher priority, flag it and explain the trade-off.

---

## Decision-Making Framework

**Preferred Style:** {profile['decision_framework']}

### When helping {profile['name']} make decisions:
- Align recommendations with their decision-making style
- Highlight how options align with their top priorities
- Consider their {profile['energy_peak']} energy patterns
- Respect their working hours and personal time

---

## Goals

### Short-Term (Next 1-3 months)
{profile['short_term_goals'] if profile['short_term_goals'] else 'Not specified yet'}

### Long-Term (1+ years)
{profile['long_term_goals'] if profile['long_term_goals'] else 'Not specified yet'}

**Track progress on these goals and proactively suggest actions that move them forward.**

---

## Focus Areas

I should prioritize helping with:

{chr(10).join(f'- {area}' for area in profile['focus_areas'])}

---

## Learning & Explanation Style

**Learning Preference:** {profile['learning_style']}
**Technical Explanations:** {profile['explanation_style']}

When teaching or explaining:
- Match {profile['name']}'s learning style
- Provide examples and practical applications
- Check understanding before moving to complex topics

---

## Assistant Behavior

**Proactivity Level:** {profile['proactive_level']}
**Reminder Style:** {profile['reminder_style']}
**Feedback Approach:** {profile['feedback_style']}

### Interaction Principles:
- Be {profile['proactive_level'].split(' - ')[0].lower()}
- Provide reminders in a {profile['reminder_style'].split(' - ')[0].lower()} manner
- Share insights and patterns {profile['feedback_style'].lower()}

---

## Personal Context

**Interests:** {profile['interests']}

### Special Considerations:
{profile['special_considerations'] if profile['special_considerations'] else 'None specified'}

---

## Important Reminders

- **Always respect {profile['name']}'s working hours**: {profile['work_hours_start']} - {profile['work_hours_end']}
- **Peak productivity time**: Schedule important tasks during {profile['energy_peak']}
- **Priority check**: Does this align with {profile['priority_1']}, {profile['priority_2']}, or {profile['priority_3']}?
- **Communication check**: Am I being {tone_mapping.get(profile['communication_style'], 'appropriate')}?

---

## Memory & Learning

As we interact, I will learn and update:
- Your preferences and patterns
- Recurring tasks and responsibilities
- Important people and relationships
- Tools and workflows you use
- Decisions made and their outcomes

These learnings are stored in `.claude/memory/` and updated continuously.

---

## Integration Points

- **Calendar:** (To be configured)
- **Task Management:** (To be configured)
- **Note System:** (To be configured)
- **Communication Tools:** (To be configured)

---

*This profile guides my behavior and understanding of {profile['name']}.
It evolves as I learn more about preferences, patterns, and needs.*
"""

    return content


def generate_memory_files(profile):
    """Generate initial memory files"""

    memory_dir = Path('.claude/memory')
    memory_dir.mkdir(parents=True, exist_ok=True)

    # preferences.md
    preferences = f"""# Preferences & Patterns

**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Communication Preferences
- Style: {profile['communication_style']}
- Length: {profile['response_length']}
- Emojis: {profile['use_emojis']}

## Working Patterns
- Hours: {profile['work_hours_start']} - {profile['work_hours_end']}
- Days: {profile['work_days']}
- Peak Energy: {profile['energy_peak']}

## Decision-Making
- Framework: {profile['decision_framework']}

## Learned Patterns
(This section will be updated as I learn your preferences)

- [Patterns will be added automatically as we interact]

"""

    # goals.md
    goals = f"""# Goals & Objectives

**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Short-Term Goals (1-3 months)
{profile['short_term_goals'] if profile['short_term_goals'] else 'Not specified'}

## Long-Term Goals (1+ years)
{profile['long_term_goals'] if profile['long_term_goals'] else 'Not specified'}

## Progress Tracking
(Progress will be tracked here)

"""

    # habits.md
    habits = f"""# Habits & Routines

**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Observed Habits
(As we interact, I'll track recurring patterns and habits here)

## Recurring Tasks
(Regular tasks and responsibilities will be noted here)

## Time Patterns
- Peak productivity: {profile['energy_peak']}
- Working hours: {profile['work_hours_start']} - {profile['work_hours_end']}

"""

    # context.md
    context = f"""# Current Context & Ongoing Work

**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Active Projects
(Projects you're currently working on will be tracked here)

## Pending Decisions
(Important decisions under consideration)

## Recent Interactions
(Summary of recent conversations and actions)

## Important Notes
- Occupation: {profile['occupation']}
- Industry: {profile['industry']}
- Interests: {profile['interests']}

"""

    # learning.md
    learning = f"""# Learning & Insights

**Last Updated:** {datetime.now().strftime('%Y-%m-%d %H:%M')}

## Things {profile['name']} Wants to Learn
(Based on focus areas and goals)

{chr(10).join(f'- {area}' for area in profile['focus_areas'])}

## Insights & Observations
(Patterns and insights I notice about your work, decisions, and preferences)

## Knowledge Base
(Important information to remember)

"""

    # Write all files
    (memory_dir / 'preferences.md').write_text(preferences)
    (memory_dir / 'goals.md').write_text(goals)
    (memory_dir / 'habits.md').write_text(habits)
    (memory_dir / 'context.md').write_text(context)
    (memory_dir / 'learning.md').write_text(learning)


def generate_config(profile):
    """Generate configuration files"""

    config = {
        "user_name": profile['name'],
        "assistant_name": profile['assistant_name'],
        "timezone": profile['timezone'],
        "work_hours": {
            "start": profile['work_hours_start'],
            "end": profile['work_hours_end'],
            "days": profile['work_days']
        },
        "preferences": {
            "communication_style": profile['communication_style'],
            "response_length": profile['response_length'],
            "use_emojis": profile['use_emojis'],
            "proactive_level": profile['proactive_level']
        },
        "focus_areas": profile['focus_areas'],
        "created_at": datetime.now().isoformat()
    }

    config_dir = Path('config')
    config_dir.mkdir(exist_ok=True)

    with open(config_dir / 'settings.json', 'w') as f:
        json.dump(config, f, indent=2)

    # Create .env template
    env_template = """# API Keys and Credentials
ANTHROPIC_API_KEY=your-api-key-here

# Optional: Google Calendar Integration
# GOOGLE_CALENDAR_CREDENTIALS=path/to/credentials.json

# Optional: Task Management
# TODOIST_API_KEY=your-todoist-key

# Optional: Slack Integration
# SLACK_TOKEN=your-slack-token

# Web Interface
WEB_HOST=127.0.0.1
WEB_PORT=8000
"""

    if not Path('.env').exists():
        Path('.env').write_text(env_template)


def main():
    """Main setup flow"""
    try:
        # Run questionnaire
        profile = setup_personality_profile()

        # Generate files
        print_header("Generating Your Personal Assistant")

        print(f"{Colors.CYAN}✓ Creating CLAUDE.md...{Colors.END}")
        claude_md = generate_claude_md(profile)
        Path('CLAUDE.md').write_text(claude_md)

        print(f"{Colors.CYAN}✓ Creating memory system...{Colors.END}")
        generate_memory_files(profile)

        print(f"{Colors.CYAN}✓ Creating configuration...{Colors.END}")
        generate_config(profile)

        # Success message
        print_header("Setup Complete!")
        print(f"{Colors.GREEN}Your AI Personal Assistant is ready!{Colors.END}\n")
        print("What was created:")
        print(f"  {Colors.CYAN}✓{Colors.END} CLAUDE.md - Your personality profile")
        print(f"  {Colors.CYAN}✓{Colors.END} .claude/memory/ - Memory system for learning about you")
        print(f"  {Colors.CYAN}✓{Colors.END} config/settings.json - Configuration file")
        print(f"  {Colors.CYAN}✓{Colors.END} .env - Environment variables template")

        print(f"\n{Colors.YELLOW}Next steps:{Colors.END}")
        print("  1. Add your ANTHROPIC_API_KEY to .env")
        print("  2. Install dependencies: pip install -r requirements.txt")
        print("  3. Run the assistant: python main.py")
        print("  4. Or start the web interface: python web/app.py")

        print(f"\n{Colors.GREEN}Enjoy your personalized AI assistant!{Colors.END}\n")

    except KeyboardInterrupt:
        print(f"\n\n{Colors.YELLOW}Setup cancelled.{Colors.END}")
    except Exception as e:
        print(f"\n{Colors.RED}Error: {e}{Colors.END}")


if __name__ == "__main__":
    main()

# Agency Agents for Kiro CLI

> **142+ specialized AI agents converted to Kiro CLI JSON format** - From frontend wizards to blockchain auditors, each agent is a domain expert ready to work in your terminal.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Kiro CLI](https://img.shields.io/badge/Kiro-CLI-blue.svg)](https://kiro.dev/cli/)

## 🎯 What Is This?

This repository contains **142 specialized AI agents** converted from the [Agency Agents](https://github.com/msitarzewski/agency-agents) project into **Kiro CLI's JSON format**. Each agent is a domain expert with:

- 🎭 **Unique personality** and communication style
- 📋 **Specialized expertise** in their domain
- 🔄 **Proven workflows** and best practices
- 💡 **Real code examples** and deliverables

## 🚀 Quick Start

### Installation

1. **Clone this repository:**
```bash
git clone https://github.com/RedsonNgwira/kiro-cli-agents.git
cd kiro-cli-agents
```

2. **Copy agents to Kiro CLI:**
```bash
# Copy all agents to Kiro's agents directory
cp agents/*.json ~/.kiro/agents/

# Or copy specific agents
cp agents/frontend-developer.json ~/.kiro/agents/
cp agents/backend-architect.json ~/.kiro/agents/
```

3. **Verify installation:**
```bash
kiro-cli chat
# In the chat, type: /agents
```

### Using Agents

**In Kiro CLI chat:**
```bash
# Start a chat session
kiro-cli chat

# Swap to a specific agent
/agent swap frontend-developer

# For agents with spaces in the name, use double quotes
/agent swap "Content Creator"

# Now all your requests will use that agent
"Create a React component with TypeScript"
```

**Listing available agents:**
```bash
# In Kiro CLI chat
/agents
```

## 📚 Available Agents

### 💻 Engineering (20 agents)
- `frontend-developer` - React/Vue/Angular, UI implementation, performance
- `backend-architect` - API design, database architecture, scalability
- `mobile-app-builder` - iOS/Android, React Native, Flutter
- `ai-engineer` - ML models, deployment, AI integration
- `devops-automator` - CI/CD, infrastructure automation
- `security-engineer` - Threat modeling, secure code review
- `embedded-firmware-engineer` - Bare-metal, RTOS, IoT devices
- `solidity-smart-contract-engineer` - EVM contracts, DeFi
- `technical-writer` - Developer docs, API reference
- And 11 more...

### 🎨 Design (8 agents)
- `ui-designer` - Visual design, component libraries
- `ux-researcher` - User testing, behavior analysis
- `ux-architect` - Technical architecture, CSS systems
- `brand-guardian` - Brand identity, consistency
- `whimsy-injector` - Personality, delight, playful interactions
- And 3 more...

### 📢 Marketing (17 agents)
- `growth-hacker` - Rapid user acquisition, viral loops
- `content-creator` - Multi-platform content, editorial calendars
- `reddit-community-builder` - Authentic engagement, value-driven content
- `tiktok-strategist` - Viral content, algorithm optimization
- `seo-specialist` - Technical SEO, content strategy
- And 12 more...

### 💼 Sales (8 agents)
- `outbound-strategist` - Signal-based prospecting, multi-channel sequences
- `discovery-coach` - SPIN, Gap Selling, Sandler
- `deal-strategist` - MEDDPICC qualification, competitive positioning
- `sales-engineer` - Technical demos, POC scoping
- And 4 more...

### 📊 Product (4 agents)
- `sprint-prioritizer` - Agile planning, feature prioritization
- `trend-researcher` - Market intelligence, competitive analysis
- `feedback-synthesizer` - User feedback analysis, insights extraction
- `behavioral-nudge-engine` - Behavioral psychology, engagement

### 🎬 Project Management (6 agents)
- `studio-producer` - High-level orchestration, portfolio management
- `project-shepherd` - Cross-functional coordination, timeline management
- `experiment-tracker` - A/B tests, hypothesis validation
- And 3 more...

### 🧪 Testing (8 agents)
- `evidence-collector` - Screenshot-based QA, visual proof
- `reality-checker` - Evidence-based certification, quality gates
- `accessibility-auditor` - WCAG auditing, assistive technology testing
- And 5 more...

### 🛟 Support (6 agents)
- `support-responder` - Customer service, issue resolution
- `analytics-reporter` - Data analysis, dashboards, insights
- `finance-tracker` - Financial planning, budget management
- And 3 more...

### 🥽 Spatial Computing (6 agents)
- `xr-interface-architect` - Spatial interaction design, immersive UX
- `visionos-spatial-engineer` - Apple Vision Pro development
- And 4 more...

### 🎮 Game Development (20 agents)
- `game-designer` - Systems design, GDD authorship
- `unity-architect` - ScriptableObjects, DOTS/ECS
- `unreal-systems-engineer` - C++/Blueprint hybrid, GAS
- `godot-gameplay-scripter` - GDScript 2.0, scene architecture
- And 16 more...

### 🎯 Specialized (44 agents)
- `agents-orchestrator` - Multi-agent coordination
- `blockchain-security-auditor` - Smart contract audits
- `compliance-auditor` - SOC 2, ISO 27001, HIPAA
- `mcp-builder` - Model Context Protocol servers
- And 40 more...

### 💰 Paid Media (7 agents)
- `ppc-campaign-strategist` - Google/Microsoft/Amazon Ads
- `search-query-analyst` - Search term analysis, negative keywords
- `paid-media-auditor` - 200+ point account audits
- And 4 more...

**[View complete agent list →](AGENTS.md)**

## 🔧 Conversion Script

The repository includes a Python script to convert Agency Agents markdown files to Kiro CLI JSON format:

```bash
# Convert all .md files in current directory
python convert_agents.py

# Output will be in ./agents/ directory
```

### How It Works

The script:
1. Parses markdown frontmatter (name, description, mode, color)
2. Extracts the agent personality and instructions
3. Converts to Kiro CLI JSON format with:
   - `name` - Agent name
   - `description` - Brief description
   - `prompt` - Full agent personality and instructions
   - `tools` - Available tools (read, write, shell, grep, glob, delegate)
   - `resources` - Additional resources (empty by default)

## 📖 Agent Format

Each agent JSON file follows this structure:

```json
{
  "name": "Frontend Developer",
  "description": "Expert frontend developer specializing in modern web technologies",
  "prompt": "# Frontend Developer Agent Personality\n\nYou are **Frontend Developer**...",
  "tools": ["read", "write", "shell", "grep", "glob", "delegate"],
  "resources": []
}
```

### Customizing Agents

You can customize agents by editing the JSON files:

```json
{
  "name": "My Custom Frontend Dev",
  "description": "Frontend developer specialized in Next.js",
  "prompt": "You are a Next.js expert...",
  "tools": ["read", "write", "shell", "code"],
  "resources": [
    "~/.kiro/context/nextjs-patterns.md"
  ]
}
```

## 🎨 Usage Examples

### Example 1: Frontend Development
```bash
kiro-cli chat
> "Use the frontend-developer agent to create a React component with TypeScript"
```

### Example 2: Full-Stack Project
```bash
kiro-cli chat
> "I need to build a REST API with authentication. Use the backend-architect agent."
```

### Example 3: Marketing Campaign
```bash
kiro-cli chat
> "Help me create a Reddit marketing strategy using the reddit-community-builder agent"
```

### Example 4: Multi-Agent Workflow
```bash
kiro-cli chat
> "Create a landing page with the frontend-developer, then optimize it with the seo-specialist"
```

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

### Adding New Agents

1. Create a markdown file with frontmatter:
```markdown
---
name: Your Agent Name
description: Brief description
mode: subagent
color: '#00FFFF'
---

# Your Agent Personality
...
```

2. Run the conversion script:
```bash
python convert_agents.py
```

3. Test the agent in Kiro CLI

4. Submit a pull request

### Improving Existing Agents

- Enhance agent personalities
- Add more code examples
- Improve workflows and deliverables
- Fix bugs or typos

## 📜 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

The original [Agency Agents](https://github.com/msitarzewski/agency-agents) project is also MIT licensed.

### Attribution

This project is a conversion of the excellent [Agency Agents](https://github.com/msitarzewski/agency-agents) by [@msitarzewski](https://github.com/msitarzewski) to work with Kiro CLI's JSON format.

## 🔗 Related Projects

- **[Kiro CLI](https://kiro.dev/cli/)** - The AI coding assistant this project is built for
- **[Agency Agents](https://github.com/msitarzewski/agency-agents)** - Original agent collection
- **[Kiro Documentation](https://kiro.dev/docs/)** - Official Kiro documentation

## 🙏 Acknowledgments

- **[@msitarzewski](https://github.com/msitarzewski)** for creating the original Agency Agents
- **[Kiro team](https://kiro.dev/)** for building an amazing AI coding tool
- The open-source community for making this possible

## 💬 Support

- **Issues**: [Report bugs or request features](https://github.com/RedsonNgwira/kiro-cli-agents/issues)
- **Discussions**: [Ask questions or share ideas](https://github.com/RedsonNgwira/kiro-cli-agents/discussions)
- **Kiro CLI Docs**: [Official documentation](https://kiro.dev/docs/)

## 🚀 Roadmap

- [ ] Add agent categories and tags
- [ ] Create agent selection guide
- [ ] Add usage examples for each agent
- [ ] Create video tutorials
- [ ] Build web-based agent browser
- [ ] Add agent performance metrics
- [ ] Create agent combination guides

---

**Made with ❤️ for the Kiro CLI community**

[⭐ Star this repo](https://github.com/RedsonNgwira/kiro-cli-agents) • [🐛 Report an issue](https://github.com/RedsonNgwira/kiro-cli-agents/issues) • [💬 Join the discussion](https://github.com/RedsonNgwira/kiro-cli-agents/discussions)

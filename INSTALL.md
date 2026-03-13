# Installation Guide

Complete guide to installing and using Agency Agents with Kiro CLI.

## Prerequisites

- **Kiro CLI** installed ([Installation guide](https://kiro.dev/docs/cli/installation/))
- **Python 3.6+** (for conversion script)
- **Git** (for cloning the repository)

## Quick Installation

### 1. Clone the Repository

```bash
git clone https://github.com/RedsonNgwira/kiro-cli-agents.git
cd kiro-cli-agents
```

### 2. Copy Agents to Kiro CLI

**Option A: Install all agents**
```bash
cp agents/*.json ~/.kiro/agents/
```

**Option B: Install specific agents**
```bash
# Engineering agents
cp agents/frontend-developer.json ~/.kiro/agents/
cp agents/backend-architect.json ~/.kiro/agents/
cp agents/devops-automator.json ~/.kiro/agents/

# Design agents
cp agents/ui-designer.json ~/.kiro/agents/
cp agents/ux-researcher.json ~/.kiro/agents/

# Marketing agents
cp agents/growth-hacker.json ~/.kiro/agents/
cp agents/seo-specialist.json ~/.kiro/agents/
```

### 3. Verify Installation

```bash
kiro-cli chat
```

In the chat, type:
```
/agents
```

You should see your installed agents listed.

### 4. Use an Agent

```bash
# Swap to an agent
/agent swap "Frontend Developer"

# Or for agents without spaces
/agent swap backend-architect

# Now make requests
Create a REST API with authentication
```

## Detailed Installation

### For Linux/macOS

1. **Create agents directory if it doesn't exist:**
```bash
mkdir -p ~/.kiro/agents
```

2. **Copy agents:**
```bash
cp agents/*.json ~/.kiro/agents/
```

3. **Set permissions:**
```bash
chmod 644 ~/.kiro/agents/*.json
```

### For Windows

1. **Create agents directory:**
```powershell
New-Item -ItemType Directory -Force -Path "$env:USERPROFILE\.kiro\agents"
```

2. **Copy agents:**
```powershell
Copy-Item agents\*.json "$env:USERPROFILE\.kiro\agents\"
```

## Using the Conversion Script

If you want to convert your own markdown agents:

### 1. Install Python Dependencies

No external dependencies required - uses only Python standard library.

### 2. Place Markdown Files

Put your `.md` agent files in the same directory as `convert_agents.py`.

### 3. Run Conversion

```bash
python convert_agents.py
```

Output will be in the `agents/` directory.

### 4. Copy to Kiro CLI

```bash
cp agents/*.json ~/.kiro/agents/
```

## Configuration

### Custom Agent Location

If you want to use a different directory:

1. **Set environment variable:**
```bash
export KIRO_AGENTS_DIR="/path/to/your/agents"
```

2. **Copy agents there:**
```bash
cp agents/*.json "$KIRO_AGENTS_DIR/"
```

### Agent Customization

Edit JSON files in `~/.kiro/agents/` to customize:

```json
{
  "name": "My Custom Agent",
  "description": "Customized for my needs",
  "prompt": "Your custom prompt...",
  "tools": ["read", "write", "shell", "code"],
  "resources": [
    "~/.kiro/context/my-patterns.md"
  ]
}
```

## Verification

### Test an Agent

```bash
kiro-cli chat
```

Then:
```
Use the frontend-developer agent to create a React component
```

### Check Agent Files

```bash
ls -la ~/.kiro/agents/
```

You should see your `.json` files.

### Validate JSON

```bash
python -m json.tool ~/.kiro/agents/frontend-developer.json
```

## Troubleshooting

### Agents Not Showing Up

**Check directory:**
```bash
ls ~/.kiro/agents/
```

**Check Kiro CLI version:**
```bash
kiro-cli --version
```

**Restart Kiro CLI:**
```bash
# Exit current session and start new one
kiro-cli chat
```

### JSON Validation Errors

**Validate JSON:**
```bash
python -m json.tool agents/your-agent.json
```

**Common issues:**
- Missing commas
- Unescaped quotes in prompt
- Invalid UTF-8 characters

**Fix:**
```bash
# Re-run conversion script
python convert_agents.py
```

### Permission Issues

**Linux/macOS:**
```bash
chmod 644 ~/.kiro/agents/*.json
```

**Windows:**
```powershell
icacls "$env:USERPROFILE\.kiro\agents\*.json" /grant:r "$env:USERNAME:(R)"
```

### Agent Not Working as Expected

1. **Check the prompt:**
```bash
cat ~/.kiro/agents/your-agent.json | jq .prompt
```

2. **Verify tools:**
```bash
cat ~/.kiro/agents/your-agent.json | jq .tools
```

3. **Test with simple request:**
```
Use the [agent-name] agent to help me with [simple task]
```

## Updating Agents

### Update All Agents

```bash
cd kiro-cli-agents
git pull origin main
cp agents/*.json ~/.kiro/agents/
```

### Update Specific Agent

```bash
cp agents/frontend-developer.json ~/.kiro/agents/
```

### Backup Before Updating

```bash
cp -r ~/.kiro/agents ~/.kiro/agents.backup
```

## Uninstallation

### Remove All Agents

```bash
rm ~/.kiro/agents/*.json
```

### Remove Specific Agent

```bash
rm ~/.kiro/agents/frontend-developer.json
```

### Keep Backup

```bash
mkdir -p ~/.kiro/agents.disabled
mv ~/.kiro/agents/*.json ~/.kiro/agents.disabled/
```

## Next Steps

- Read the [Usage Guide](USAGE.md) for examples
- Check [AGENTS.md](AGENTS.md) for complete agent list
- See [CONTRIBUTING.md](CONTRIBUTING.md) to add your own agents

## Support

- **Issues**: [Report problems](https://github.com/RedsonNgwira/kiro-cli-agents/issues)
- **Discussions**: [Ask questions](https://github.com/RedsonNgwira/kiro-cli-agents/discussions)
- **Kiro Docs**: [Official documentation](https://kiro.dev/docs/)

# Contributing to Agency Agents for Kiro CLI

Thank you for your interest in contributing! This document provides guidelines for contributing to this project.

## 🤝 How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:

1. Check if the issue already exists in [Issues](https://github.com/RedsonNgwira/kiro-cli-agents/issues)
2. If not, create a new issue with:
   - Clear title and description
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - Kiro CLI version and OS

### Adding New Agents

1. **Fork the repository**
2. **Create a markdown file** with frontmatter:

```markdown
---
name: Your Agent Name
description: Brief description of the agent's expertise
mode: subagent
color: '#00FFFF'
---

# Your Agent Name Agent Personality

You are **Your Agent Name**, a specialist in [domain]...

## 🧠 Your Identity & Memory
- **Role**: [Specific role]
- **Personality**: [Key traits]
- **Memory**: [What you remember]
- **Experience**: [Background]

## 🎯 Your Core Mission
[Main responsibilities and goals]

## 🚨 Critical Rules You Must Follow
[Non-negotiable rules]

## 📋 Your Technical Deliverables
[Code examples and outputs]

## 🔄 Your Workflow Process
[Step-by-step process]

## 💭 Your Communication Style
[How you communicate]
```

3. **Run the conversion script:**
```bash
python convert_agents.py
```

4. **Test the agent** in Kiro CLI:
```bash
cp agents/your-agent.json ~/.kiro/agents/
kiro-cli chat
# Test the agent
```

5. **Submit a pull request** with:
   - Clear description of the agent
   - Use cases and examples
   - Any special requirements

### Improving Existing Agents

1. **Fork the repository**
2. **Edit the markdown file** (not the JSON directly)
3. **Run the conversion script** to regenerate JSON
4. **Test your changes** in Kiro CLI
5. **Submit a pull request** explaining the improvements

### Improving Documentation

Documentation improvements are always welcome:
- Fix typos or unclear explanations
- Add usage examples
- Improve installation instructions
- Add troubleshooting guides

## 📝 Style Guidelines

### Agent Naming
- Use kebab-case for file names: `frontend-developer.md`
- Use Title Case for agent names: `Frontend Developer`
- Be specific and descriptive

### Agent Structure
- Start with a clear identity section
- Include concrete code examples
- Provide step-by-step workflows
- Define success metrics
- Use emojis consistently for sections

### Code Examples
- Use proper syntax highlighting
- Include comments explaining key parts
- Show realistic, production-ready code
- Demonstrate best practices

## 🧪 Testing

Before submitting:

1. **Validate JSON:**
```bash
python -m json.tool agents/your-agent.json
```

2. **Test in Kiro CLI:**
```bash
cp agents/your-agent.json ~/.kiro/agents/
kiro-cli chat
# Test various scenarios
```

3. **Check for:**
   - Agent responds appropriately to requests
   - Code examples are correct
   - Personality is consistent
   - Tools are appropriate

## 🔄 Pull Request Process

1. **Create a feature branch:**
```bash
git checkout -b feature/your-agent-name
```

2. **Make your changes**

3. **Commit with clear messages:**
```bash
git commit -m "Add: Frontend Developer agent"
git commit -m "Fix: Improve Backend Architect code examples"
git commit -m "Docs: Add installation troubleshooting"
```

4. **Push to your fork:**
```bash
git push origin feature/your-agent-name
```

5. **Create a pull request** with:
   - Clear title
   - Description of changes
   - Related issues (if any)
   - Testing performed

## 📋 Checklist

Before submitting a PR:

- [ ] Agent markdown file follows the template
- [ ] Conversion script runs without errors
- [ ] JSON is valid
- [ ] Agent tested in Kiro CLI
- [ ] Documentation updated (if needed)
- [ ] Commit messages are clear
- [ ] No sensitive information included

## 🎯 What We're Looking For

### High Priority
- Agents for emerging technologies
- Agents for underserved domains
- Improvements to existing agents
- Better code examples
- Usage documentation

### Medium Priority
- Agent combination guides
- Performance optimizations
- Tool configuration improvements
- Additional resources

### Low Priority
- Minor text improvements
- Formatting changes
- Cosmetic updates

## 💬 Questions?

- Open a [Discussion](https://github.com/RedsonNgwira/kiro-cli-agents/discussions)
- Check existing [Issues](https://github.com/RedsonNgwira/kiro-cli-agents/issues)
- Review the [README](README.md)

## 📜 Code of Conduct

- Be respectful and inclusive
- Provide constructive feedback
- Focus on the work, not the person
- Help others learn and grow

## 🙏 Recognition

Contributors will be:
- Listed in the README
- Credited in release notes
- Acknowledged in the community

Thank you for contributing! 🎉

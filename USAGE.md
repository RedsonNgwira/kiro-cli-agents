# Usage Guide

Learn how to effectively use Agency Agents with Kiro CLI.

## Basic Usage

### Starting a Chat Session

```bash
kiro-cli chat
```

### Listing Available Agents

```
/agents
```

### Swapping to an Agent

**For agents without spaces:**
```
/agent swap frontend-developer
```

**For agents with spaces (use double quotes):**
```
/agent swap "Content Creator"
/agent swap "Frontend Developer"
/agent swap "Growth Hacker"
```

**After swapping, all requests use that agent:**
```
# After: /agent swap "Frontend Developer"
Create a React component with TypeScript and accessibility features
```

## Agent Categories

### 💻 Engineering Agents

**Frontend Development:**
```
# Swap to the agent
/agent swap "Frontend Developer"

# Then make requests
- Create a responsive navbar component
- Optimize Core Web Vitals
- Implement accessibility features
```

**Backend Development:**
```
# Swap to the agent
/agent swap "Backend Architect"

# Then make requests
- Design a scalable API architecture
- Implement authentication with JWT
- Optimize database queries
```

**DevOps:**
```
# Swap to the agent
/agent swap "DevOps Automator"

# Then make requests
- Set up CI/CD pipeline
- Configure Docker containers
- Implement monitoring
```

### 🎨 Design Agents

**UI Design:**
```
/agent swap "UI Designer"

# Then make requests
- Create a design system
- Design a landing page
- Build component library
```

**UX Research:**
```
/agent swap "UX Researcher"

# Then make requests
- Plan user testing sessions
- Analyze user feedback
- Create user personas
```

### 📢 Marketing Agents

**SEO:**
```
/agent swap "SEO Specialist"

# Then make requests
- Audit website SEO
- Create content strategy
- Optimize meta tags
```

**Social Media:**
```
/agent swap "TikTok Strategist"

# Then make requests
- Plan viral content strategy
- Analyze trending topics
- Optimize posting schedule
```

### 💼 Sales Agents

**Outbound Sales:**
```
/agent swap "Outbound Strategist"

# Then make requests
- Create prospecting sequences
- Write cold email templates
- Develop ICP targeting
```

**Deal Strategy:**
```
/agent swap "Deal Strategist"

# Then make requests
- Qualify opportunities with MEDDPICC
- Build competitive positioning
- Create win strategies
```

## Advanced Usage

### Multi-Agent Workflows

**Full-Stack Development:**
```
# Step 1: Design the API
/agent swap "Backend Architect"
Design a REST API for a blog platform

# Step 2: Build the UI
/agent swap "Frontend Developer"
Create a React frontend for the blog

# Step 3: Deploy
/agent swap "DevOps Automator"
Set up CI/CD pipeline and deploy to AWS
```

**Product Launch:**
```
# Step 1: Market analysis
/agent swap "Trend Researcher"
Analyze the market for a new SaaS product

# Step 2: Plan features
/agent swap "Sprint Prioritizer"
Prioritize features for MVP

# Step 3: Launch strategy
/agent swap "Growth Hacker"
Create a launch strategy

# Step 4: SEO
/agent swap "SEO Specialist"
Optimize landing page for search
```

### Agent Delegation

Kiro CLI can automatically delegate to specialized agents:

```
Build a complete e-commerce platform with:
- React frontend
- Node.js backend
- PostgreSQL database
- Stripe integration
- SEO optimization

# Kiro may delegate to:
# - frontend-developer
# - backend-architect
# - database-optimizer
# - seo-specialist
```

### Combining Agents

**Code Review + Security:**
```
Use the code-reviewer agent to review this PR, then use the security-engineer agent to check for vulnerabilities
```

**Design + Development:**
```
Use the ui-designer agent to create mockups, then use the frontend-developer agent to implement them
```

## Real-World Examples

### Example 1: Building a Landing Page

```bash
kiro-cli chat
```

```
/agent swap "Frontend Developer"

Create a landing page with:
- Hero section with CTA
- Features section
- Testimonials
- Contact form
- Mobile responsive
- Accessibility compliant
```

**Expected output:**
- Complete HTML/CSS/JS code
- React components (if requested)
- Accessibility features
- Performance optimizations

### Example 2: API Development

```
/agent swap "Backend Architect"

Design a REST API for a blog with:
- User authentication
- CRUD operations for posts
- Comments system
- Rate limiting
- Caching strategy
```

**Expected output:**
- API architecture diagram
- Endpoint specifications
- Database schema
- Authentication flow
- Code examples

### Example 3: Marketing Campaign

```
/agent swap "Growth Hacker"

Create a launch strategy for a SaaS product targeting developers
```

**Expected output:**
- Target audience analysis
- Channel strategy
- Content calendar
- Growth experiments
- Success metrics

### Example 4: Code Review

```
/agent swap "Code Reviewer"

Review this React component:

[paste your code]
```

**Expected output:**
- Code quality assessment
- Security issues
- Performance suggestions
- Best practice recommendations
- Refactoring suggestions

## Tips and Best Practices

### Be Specific

❌ **Vague:**
```
Help me with my website
```

✅ **Specific:**
```
/agent swap "Frontend Developer"
Optimize my React app's Core Web Vitals, focusing on reducing LCP and CLS
```

### Provide Context

❌ **No context:**
```
Fix this code
```

✅ **With context:**
```
/agent swap "Backend Architect"
Refactor this Express.js API endpoint. Current issues: slow response times, no error handling, not scalable.

[paste code]
```

### Use the Right Agent

Match your task to the agent's expertise:

- **Code implementation** → Engineering agents
- **Visual design** → Design agents
- **User research** → UX researcher
- **Marketing strategy** → Marketing agents
- **Sales process** → Sales agents

### Iterate and Refine

```
# Step 1
/agent swap "Frontend Developer"
Create a navbar component

# Step 2 (review output)
/agent swap "Accessibility Auditor"
Check this navbar for WCAG compliance

# Step 3 (fix issues)
/agent swap "Frontend Developer"
Fix the accessibility issues found
```

## Common Workflows

### Web Development

```
1. backend-architect: Design API
2. database-optimizer: Design schema
3. frontend-developer: Build UI
4. security-engineer: Security audit
5. devops-automator: Deploy
```

### Product Launch

```
1. trend-researcher: Market analysis
2. sprint-prioritizer: Feature planning
3. ui-designer: Design mockups
4. frontend-developer: Implementation
5. seo-specialist: SEO optimization
6. growth-hacker: Launch strategy
```

### Content Creation

```
1. content-creator: Content strategy
2. seo-specialist: Keyword research
3. technical-writer: Write content
4. social-media-strategist: Distribution plan
```

## Troubleshooting

### Agent Not Responding Appropriately

**Try:**
1. Be more specific in your request
2. Provide more context
3. Reference the agent explicitly
4. Break down complex tasks

### Wrong Agent Selected

**Solution:**
```
# Explicitly specify the agent
Use the [specific-agent-name] agent to [task]
```

### Need Multiple Perspectives

**Solution:**
```
First, use the frontend-developer agent to implement this feature.
Then, use the security-engineer agent to review it for vulnerabilities.
Finally, use the accessibility-auditor agent to check WCAG compliance.
```

## Getting Help

- **Agent list**: Type `/agents` in chat
- **Agent details**: Check [AGENTS.md](AGENTS.md)
- **Installation**: See [INSTALL.md](INSTALL.md)
- **Issues**: [Report problems](https://github.com/RedsonNgwira/kiro-cli-agents/issues)

## Next Steps

- Explore the [complete agent list](AGENTS.md)
- Try different agent combinations
- Share your workflows in [Discussions](https://github.com/RedsonNgwira/kiro-cli-agents/discussions)
- Contribute your own agents via [CONTRIBUTING.md](CONTRIBUTING.md)

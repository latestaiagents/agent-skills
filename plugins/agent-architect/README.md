# Agent Architect Plugin for Claude Code

**The complete toolkit for building production multi-agent systems.**

Design, build, and deploy sophisticated multi-agent architectures with LangGraph workflows, supervisor patterns, human-in-the-loop controls, and durable state management.

## Quick Install

```bash
# In Claude Code: add the marketplace once, then install this plugin
/plugin marketplace add latestaiagents/agent-skills
/plugin install agent-plugin@latestaiagents
```

To install only the skills into another agent, use the Skills CLI with a skill name, for example `npx skills add latestaiagents/agent-skills --skill <skill-name>`.

> **Note**: For complete plugin documentation, see the [official Claude Code plugins guide](https://code.claude.com/docs/en/plugins).

## What's Included

### 2 Slash Commands

| Command | Description |
|---------|-------------|
| `/design-agent` | Design multi-agent architecture for your use case |
| `/debug-agent` | Diagnose and fix multi-agent system issues |

### 13 Professional Skills

#### LangGraph (3 skills)

| Skill | Description |
|-------|-------------|
| **LangGraph Workflows** | Build stateful, cyclical agent workflows |
| **Durable State Patterns** | Persist agent state across sessions |
| **Agent Checkpointing** | Save and resume agent execution |

#### Patterns (9 skills)

| Skill | Description |
|-------|-------------|
| **Agent Supervisor Pattern** | Orchestrate worker agents with oversight |
| **Agent Handoff Protocols** | Transfer context between agents |
| **Human-in-Loop Agents** | Add human approval checkpoints |
| **Agent Mesh Architecture** | Peer-to-peer agent collaboration |
| **A2A Protocols** | Agent-to-agent communication standards |
| **Agent Memory Systems** | Short/long-term memory for agents |
| **Agent Tool Routing** | Dynamic tool selection and execution |
| **Agent Error Recovery** | Graceful failure handling |
| **Agent Cost Budgeting** | Token limits and cost controls |

#### Testing (1 skill)

| Skill | Description |
|-------|-------------|
| **Agent Testing Harness** | Test multi-agent systems reliably |

## MCP Tool Integrations

This plugin ships no preconfigured MCP servers: we could not verify official MCP servers for the services its skills discuss. The skills and commands work without MCP. To connect your own tools, add servers you trust with `claude mcp add`; see https://code.claude.com/docs/en/mcp.

## Usage Examples

### Design a Multi-Agent System

```
You: /design-agent

I need to build a research assistant that can search the web,
analyze documents, and write summaries.

Claude: I'll design a multi-agent architecture for this...
[Provides supervisor pattern with SearchAgent, AnalyzerAgent,
WriterAgent, complete LangGraph implementation, and state schema]
```

### Debug Agent Issues

```
You: /debug-agent

My supervisor agent keeps selecting the wrong worker.
The search agent gets called when it should be the analyzer.

Claude: Let's diagnose the routing issue...
[Analyzes router prompt, identifies ambiguity, provides
improved routing logic with clearer task descriptions]
```

## Skills Auto-Activation

Skills activate based on context:

- Mention "LangGraph" or "workflow" → LangGraph Workflows
- Ask about "supervisor" or "orchestration" → Supervisor Pattern
- Discuss "human approval" or "human in loop" → Human-in-Loop Agents
- Say "agent memory" or "conversation history" → Memory Systems
- Mention "agent testing" or "test agents" → Testing Harness

## Architecture Patterns

```
Single Agent:
User → Agent → Response

Supervisor (Star):
        ┌─────────────┐
        │  Supervisor │
        └──────┬──────┘
     ┌────┬────┼────┬────┐
     ▼    ▼    ▼    ▼    ▼
    A1   A2   A3   A4   A5

Hierarchical (Tree):
              ┌───────┐
              │ Chief │
              └───┬───┘
        ┌─────────┴─────────┐
        ▼                   ▼
   ┌─────────┐         ┌─────────┐
   │Manager A│         │Manager B│
   └────┬────┘         └────┬────┘
     ┌──┴──┐             ┌──┴──┐
     ▼     ▼             ▼     ▼
    W1    W2            W3    W4

Mesh (P2P):
    A1 ←──→ A2
    ↑  ╲  ╱  ↑
    │   ╲╱   │
    │   ╱╲   │
    ↓  ╱  ╲  ↓
    A4 ←──→ A3
```

## Requirements

- Claude Code CLI (latest version)
- Node.js 18+ (for npx)
- Python 3.9+ (for LangGraph implementations)
- Optional: LangSmith account for tracing

## Security & Trust

If you add MCP servers:

- **Review credentials**: Only add API keys for services you trust
- **Principle of least privilege**: Use scoped API keys
- **Audit MCP servers**: Review `.mcp.json` before copying

## Contributing

Want to add an agent pattern?

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

See [CLAUDE.md](../../CLAUDE.md) for development guidelines.

## License

MIT License - See [LICENSE](../../LICENSE) for details.

---

**Built by [latestaiagents](https://github.com/latestaiagents)** | Part of the [Agent Skills](https://github.com/latestaiagents/agent-skills) collection

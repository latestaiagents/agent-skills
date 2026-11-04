---
name: sub-agent-delegation
description: |
  Delegate work to subagents in the Claude Agent SDK: define them with the agents option (AgentDefinition), restrict their tools, pass the right context in the Agent tool prompt, detect subagent messages, resume subagents, and cap depth, concurrency, and spend.
  Use this skill when parallelizing research or review across subagents, keeping the main context small, giving a subtask specialized instructions or read-only tools, or debugging why Claude does not delegate.
  Activate when: subagent, sub-agent, agents option, AgentDefinition, Agent tool, Task tool, parallel agents, delegate to agent, parent_tool_use_id, CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS.
---

# Subagent Delegation

**A subagent is a separate agent instance the main agent spawns through the Agent tool. It starts with its own context, does focused work, and returns only its final report. Use it to isolate context, run independent work in parallel, specialize instructions, and restrict tools.**

## When to Use

- Independent subtasks that can run in parallel (for example style, security, and test-coverage reviews)
- Exploration that would flood the main context with file contents
- A subtask that needs a specialized prompt or a narrower tool set

## When NOT to Use

- Small tasks where the spawn overhead outweighs the benefit
- Tightly coupled steps where each depends on the previous result
- When the subagent would need most of the parent's context anyway (consider a fork, below)

## Workflow

### Step 1: Define subagents with the `agents` option

```ts
import { query } from "@anthropic-ai/claude-agent-sdk";

for await (const message of query({
  prompt: "Review the authentication module for security issues",
  options: {
    allowedTools: ["Read", "Grep", "Glob", "Agent"],
    agents: {
      "code-reviewer": {
        description: "Expert code review specialist. Use for quality, security, and maintainability reviews.",
        prompt: "You are a code review specialist. Identify vulnerabilities and suggest specific fixes. Be concise.",
        tools: ["Read", "Grep", "Glob"], // read-only
      },
      "test-runner": {
        description: "Runs and analyzes test suites. Use for test execution and coverage analysis.",
        prompt: "Run tests and explain failures clearly.",
        tools: ["Bash", "Read", "Grep"],
      },
    },
  },
})) {
  if ("result" in message) console.log(message.result);
}
```

Python uses `ClaudeAgentOptions(agents={"code-reviewer": AgentDefinition(description=..., prompt=..., tools=[...])})`. Subagents can also be defined as Markdown files in `.claude/agents/`; programmatic definitions win on name conflicts. Claude can always use the built-in `general-purpose` subagent.

Key `AgentDefinition` fields (per docs): `description` and `prompt` (required), `tools`, `disallowedTools`, `model` (an alias such as `"sonnet"`, `"inherit"`, or a full ID), `maxTurns`, `skills`, `mcpServers`, `background`, `effort`, `permissionMode`. Some fields are TypeScript-only; check the reference for your SDK.

### Step 2: Write descriptions that trigger delegation

Claude chooses a subagent by matching the task to each `description`. Say when to use it, not just what it is. To force delegation, name the agent in the prompt: "Use the code-reviewer agent to check the auth module."

### Step 3: Pass context explicitly

A non-fork subagent does not see the parent's conversation, tool results, or system prompt. It receives its own `prompt`, the Agent tool's prompt string, project CLAUDE.md (unless omitted), and its tool definitions. Put file paths, error messages, and decisions it needs into the delegation prompt. A fork (`subagent_type: "fork"`) instead copies the conversation so far; deny it with `disallowedTools: ["Agent(fork)"]` if you do not want that.

### Step 4: Restrict tools

Omit `tools` to inherit the tools available to subagents, or list only what the job needs. A tool left out is simply absent, with no prompt or error.

| Use case | Tools |
|----------|-------|
| Read-only analysis | `Read`, `Grep`, `Glob` |
| Test execution | `Bash`, `Read`, `Grep` |
| Code modification | `Read`, `Edit`, `Write`, `Grep`, `Glob` |

Permission modes interact with inheritance (for example, a plan-mode parent keeps subagents in plan mode); see the permissions page before relying on a subagent's own `permissionMode`.

### Step 5: Detect subagent activity

Subagents are invoked through a `tool_use` block named `"Agent"`; older versions used `"Task"` (and the `system` `init` tools list still shows `Task`), so match both. Messages produced inside a subagent carry `parent_tool_use_id`. In TypeScript, assistant content is at `message.message.content`.

```ts
for (const block of (message as any).message?.content ?? []) {
  if (block.type === "tool_use" && (block.name === "Agent" || block.name === "Task")) {
    console.log("delegated to", block.input.subagent_type);
  }
}
if ((message as any).parent_tool_use_id) console.log("  (inside subagent)");
```

Token-level stream events are not forwarded from subagents (see `agent-sdk-streaming`).

### Step 6: Expect background runs and resumption

By default a spawned subagent can run in the background (the Agent tool result reports `status: "async_launched"`) and its report arrives in a later turn; Claude waits when its next step needs the report. To resume a subagent, capture the session ID and the `agentId` from the Agent tool result, then `resume` the same session with the same `agents` definitions and reference the agent ID in the prompt.

### Step 7: Cap depth, concurrency, and spend

Each subagent makes its own API requests, which count toward the query's cost, and subagents can spawn their own. Bound the tree:

| Limit | Setting |
|-------|---------|
| Nesting depth | `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` via the `env` option |
| Concurrent subagents | `CLAUDE_CODE_MAX_CONCURRENT_SUBAGENTS` via the `env` option |
| Total spend | `maxBudgetUsd` / `max_budget_usd` |

In TypeScript the `env` option replaces the subprocess environment, so spread `process.env` into it; Python merges it. These limits depend on recent SDK versions; check the subagents page for the minimums and defaults.

## Best Practices

1. Give each subagent one clear job, a "use when" description, and the smallest tool set
2. Put all needed context in the delegation prompt
3. Ask for a structured, concise final report so the parent's context stays small
4. Match both `Agent` and `Task` when detecting delegation
5. Set depth, concurrency, and budget limits on unattended runs
6. If Claude does not delegate, sharpen the description or name the agent explicitly

## References

- Subagents in the SDK: https://code.claude.com/docs/en/agent-sdk/subagents
- Claude Code subagents: https://code.claude.com/docs/en/sub-agents
- Permissions (subagent inheritance): https://code.claude.com/docs/en/agent-sdk/permissions
- TypeScript reference: https://code.claude.com/docs/en/agent-sdk/typescript
- Python reference: https://code.claude.com/docs/en/agent-sdk/python

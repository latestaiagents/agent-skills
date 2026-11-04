---
name: session-lifecycle
description: |
  Manage agent sessions correctly in both the Claude Agent SDK (local transcripts with continue, resume, and forkSession) and Claude Managed Agents (server-side sessions with idle, running, rescheduling, and terminated states). Covers capturing session IDs, resuming across processes and hosts, forking to explore alternatives, when to start fresh, and retention.
  Use this skill when building multi-turn agents, debugging "my agent forgot the earlier context", choosing between continue, resume, fork, or a new session, or designing session retention.
  Activate when: agent session, session resume, continue conversation, forkSession, fork_session, session ID, ClaudeSDKClient, Managed Agents session status, session retention.
---

# Session Lifecycle

**"Session" means different things in the two Anthropic agent products. In the Agent SDK it is a conversation transcript on local disk that you continue, resume, or fork. In Managed Agents it is a server-side resource with a status that you drive with events. Do not mix their APIs.**

## When to Use

- Designing multi-turn agent UX
- An agent lost context between calls or after a restart
- Choosing between continue, resume, fork, or starting fresh
- Setting retention and cleanup for stored sessions

## Workflow

### Step 1: Identify which product you are using

| | Agent SDK | Managed Agents |
|--|-----------|----------------|
| Where state lives | Transcript files on the machine that ran the agent | Anthropic servers |
| How you continue | `continue`, `resume`, `forkSession` options on `query()` | Send more events to the same session |
| Fork | Yes (`forkSession: true` / `fork_session=True`) | No |
| Cleanup | Your files or session-store adapter | `sessions.archive` / `sessions.delete` |

### Step 2 (Agent SDK): Pick continue, resume, or fork

The SDK docs give this guidance:

| You are building | Use |
|------------------|-----|
| One-shot task | One `query()` call; nothing extra |
| Multi-turn chat in one process | `ClaudeSDKClient` (Python) or `continue: true` (TypeScript) |
| Pick up after a restart, one conversation at a time | `continue: true` / `continue_conversation=True` (most recent session in the directory) |
| Return to a specific session | Capture its ID and pass `resume` |
| Try an alternative without losing the original | `resume` plus `forkSession: true` |
| Nothing written to disk | `persistSession: false` (TypeScript only) |

### Step 3 (Agent SDK): Capture the session ID

Read `session_id` from the result message (present on success and error results). In TypeScript it is also on the `system` `init` message.

```ts
import { query } from "@anthropic-ai/claude-agent-sdk";

let sessionId: string | undefined;
try {
  for await (const message of query({ prompt: "Analyze the auth module", options: { allowedTools: ["Read", "Glob", "Grep"] } })) {
    if (message.type === "result") sessionId = message.session_id;
  }
} catch (error) {
  // query() throws after yielding an error result; sessionId was already captured
}
```

### Step 4 (Agent SDK): Resume or fork

```ts
// Continue the same history
for await (const m of query({ prompt: "Now implement the refactor you suggested",
  options: { resume: sessionId, allowedTools: ["Read", "Edit", "Glob", "Grep"] } })) { /* ... */ }

// Branch: new session ID, original history unchanged
for await (const m of query({ prompt: "Instead, outline an OAuth2 approach",
  options: { resume: sessionId, forkSession: true, maxTurns: 5 } })) {
  if (m.type === "system" && m.subtype === "init") console.log("fork:", m.session_id);
}
```

```python
from claude_agent_sdk import query, ClaudeAgentOptions

async for m in query(prompt="Continue with the JWT approach",
                     options=ClaudeAgentOptions(resume=session_id)):
    ...
async for m in query(prompt="Try OAuth2 instead",
                     options=ClaudeAgentOptions(resume=session_id, fork_session=True)):
    ...
```

Sessions and forks branch the conversation, not the filesystem. File edits made in a fork are real; use the SDK's file checkpointing to revert them.

### Step 5 (Agent SDK): Resume on another host

Transcripts are local files (under `~/.claude/projects/<encoded-cwd>/` by default, or under `$CLAUDE_CONFIG_DIR/projects/`). To resume on a different machine, either attach a session-store adapter (`sessionStore` / `session_store`) so transcripts mirror to your backend, copy the transcript file to the new host, or skip resume and pass the results you need into a fresh session's prompt. The last option is often the most robust. The SDKs also expose `listSessions()` / `list_sessions()` and `getSessionMessages()` / `get_session_messages()` for building pickers and cleanup jobs.

### Step 6 (Managed Agents): Drive the server-side lifecycle

```text
rescheduling -> running <-> idle -> terminated
```

- `idle`: waiting for input, blocked on a tool confirmation or custom tool result (`stop_reason` `requires_action`), or paused at its budget (`budget_reached`)
- `running`: the agent is working; new events are queued
- `rescheduling`: recovering from a retryable error
- `terminated`: over, either completed or failed; retrieve the session to tell which

Continue a session by sending another `user.message` event to the same session ID (see `managed-agents-api`). Compaction and prompt caching are built into the harness. To change tools for one running session, `sessions.update` accepts session-local overrides while the session is idle.

### Step 7: Decide when to start fresh

Start a new session when:

- The topic changed and earlier context would mislead the agent
- Accumulated history is mostly stale tool output
- You need a reproducible run (pin inputs and, for Managed Agents, the agent version)

Carry forward only what matters (decisions, file paths, open questions) in the new prompt or in a memory store.

### Step 8: Set retention deliberately

Retention is a policy decision, not a technical default to copy. Agent SDK transcripts stay on disk until you delete them; Managed Agents sessions persist until you call `sessions.delete` (archive keeps them read-only). Decide per use case how long you keep sessions, document it, and automate deletion.

## Best Practices

1. Know which product's session you are handling before writing code
2. Always capture and store the session ID with your own user or task ID
3. Use fork for experiments; keep the original session untouched
4. Prefer passing explicit state into a fresh session over shipping transcript files around
5. Treat Managed Agents `terminated` as "inspect the session", not "it failed"
6. Automate session deletion according to a written retention policy

## References

- Agent SDK sessions: https://code.claude.com/docs/en/agent-sdk/sessions
- Agent SDK TypeScript reference: https://code.claude.com/docs/en/agent-sdk/typescript
- Agent SDK Python reference: https://code.claude.com/docs/en/agent-sdk/python
- Managed Agents overview: https://platform.claude.com/docs/en/managed-agents/overview
- Managed Agents sessions: https://platform.claude.com/docs/en/managed-agents/sessions

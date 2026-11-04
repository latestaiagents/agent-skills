---
name: agent-sdk-streaming
description: |
  Stream Claude Agent SDK output to a UI: the default message flow, enabling partial messages with includePartialMessages / include_partial_messages, handling stream_event deltas for text and tool input, attributing subagent output, and handling cut-off streams.
  Use this skill when building a chat or progress UI on top of the Agent SDK, showing tool activity live, or debugging missing or out-of-order streamed output.
  Activate when: agent SDK streaming, includePartialMessages, include_partial_messages, stream_event, StreamEvent, SDKPartialAssistantMessage, text_delta, input_json_delta, real-time agent output.
---

# Agent SDK Streaming

**By default the Agent SDK yields a complete assistant message per content block. Turn on partial messages to receive raw Claude API stream events as tokens arrive, then render text and tool activity yourself.**

## When to Use

- A chat UI that should show text as it is generated
- A progress view that shows which tool is running
- Diagnosing why streamed output looks incomplete or ordered unexpectedly

## Workflow

### Step 1: Know the default flow

Without partial messages you still get a useful stream of whole messages:

| Message | TypeScript check | Python type |
|---------|------------------|-------------|
| Session init | `type === "system" && subtype === "init"` | `SystemMessage` |
| Complete content block | `type === "assistant"` (content at `message.message.content`) | `AssistantMessage` (content at `message.content`) |
| Final outcome | `type === "result"` | `ResultMessage` |

Each non-empty content block arrives as its own assistant message; a response with text and a tool call yields two assistant messages that share a message ID. If one progress line per tool call is enough, you may not need partial messages at all.

### Step 2: Enable partial messages

```ts
import { query } from "@anthropic-ai/claude-agent-sdk";

for await (const message of query({
  prompt: "Find all TODO comments in the codebase",
  options: { includePartialMessages: true, allowedTools: ["Read", "Grep"] },
})) {
  if (message.type === "stream_event") {
    const event = message.event;
    if (event.type === "content_block_delta" && event.delta.type === "text_delta") {
      process.stdout.write(event.delta.text);
    }
  } else if (message.type === "result") {
    console.log(`\n[${message.subtype}]`);
  }
}
```

```python
from claude_agent_sdk import query, ClaudeAgentOptions, ResultMessage
from claude_agent_sdk.types import StreamEvent

async for message in query(
    prompt="Find all TODO comments in the codebase",
    options=ClaudeAgentOptions(include_partial_messages=True, allowed_tools=["Read", "Grep"]),
):
    if isinstance(message, StreamEvent):
        event = message.event
        if event.get("type") == "content_block_delta" and event.get("delta", {}).get("type") == "text_delta":
            print(event["delta"].get("text", ""), end="", flush=True)
    elif isinstance(message, ResultMessage):
        print(f"\n[{message.subtype}]")
```

The wrapper type is `SDKPartialAssistantMessage` (`type: "stream_event"`) in TypeScript and `StreamEvent` in Python. Its `event` field is a raw Claude API streaming event, not accumulated text: you accumulate deltas yourself.

### Step 3: Stream tool calls

Track `content_block_start` for `tool_use` blocks, accumulate `input_json_delta.partial_json`, and finalize on `content_block_stop`.

```ts
let currentTool: string | null = null;
let toolInput = "";

if (message.type === "stream_event") {
  const e = message.event;
  if (e.type === "content_block_start" && e.content_block.type === "tool_use") {
    currentTool = e.content_block.name;
    toolInput = "";
    ui.showToolStarted(currentTool);
  } else if (e.type === "content_block_delta" && e.delta.type === "input_json_delta") {
    toolInput += e.delta.partial_json;
  } else if (e.type === "content_block_stop" && currentTool) {
    ui.showToolInput(currentTool, toolInput);
    currentTool = null;
  }
}
```

Partial JSON is unvalidated until the block completes. Do not act on it.

### Step 4: Understand ordering

With partial messages on, the docs describe this order per block: `content_block_start`, the deltas, then the complete assistant message, then `content_block_stop`; then `message_delta` and `message_stop`, tool execution, more events for the next turn, and finally the result. Render from deltas for responsiveness, but treat the complete assistant message as the source of truth.

### Step 5: Attribute subagent work

Stream events are emitted for the main session only; token-level deltas from subagents are not forwarded, and `parent_tool_use_id` on stream events is always null. To show subagent progress, use the complete messages, which carry `parent_tool_use_id` (see `sub-agent-delegation`).

### Step 6: Handle cut-off streams

An interrupted turn, a dropped connection, or a fallback to a non-streaming request can cut a message short. The docs say you still receive `message_stop`, but `content_block_stop` (for an open tool call) and `message_delta` may be missing. If `message_stop` arrives while a tool block is open, treat that tool input as incomplete, and do not wait for `message_delta` on a cut message. Older SDK versions could end a turn without `message_stop`; upgrade if replies stay marked as in progress.

### Step 7: Know the limitations

With structured output, the JSON streams as unvalidated `input_json_delta` chunks of a tool call; only the validated value reaches the final result's `structured_output`.

## Best Practices

1. Enable partial messages only where a UI needs token-level updates
2. Accumulate deltas per content block, then reconcile with the complete message
3. Never execute or persist partial tool input
4. Show subagent activity from complete messages, not stream events
5. Close any open UI state on `message_stop` and on the final result
6. Record cost and session ID from the result message only

## References

- Stream responses in real time: https://code.claude.com/docs/en/agent-sdk/streaming-output
- TypeScript reference: https://code.claude.com/docs/en/agent-sdk/typescript
- Python reference: https://code.claude.com/docs/en/agent-sdk/python
- Subagents (detecting subagent messages): https://code.claude.com/docs/en/agent-sdk/subagents

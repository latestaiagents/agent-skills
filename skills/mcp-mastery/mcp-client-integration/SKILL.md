---
name: mcp-client-integration
description: |
  Connect MCP servers to AI clients — Claude Desktop, Claude Code, Cursor, the Claude Agent SDK, and custom apps — including config file locations, auth, and debugging connection failures.
  Use this skill when the user wants to wire an MCP server into a client, troubleshoot "server not connecting" errors, or build a custom MCP client with the SDK.
  Activate when: MCP client, mcp.json, claude_desktop_config.json, connect MCP, MCP not working, list MCP tools, programmatic MCP client.
---

# MCP Client Integration

**Wire any MCP server into the client that will consume it — declaratively for IDEs, programmatically for custom apps.**

## When to Use

- Installing an MCP server into Claude Desktop, Claude Code, or Cursor
- Building a custom MCP client (web app, CLI, agent framework)
- Debugging "server failed to start" or "no tools showing up"
- Sharing MCP config across a team

## Config File Locations

| Client | Config path |
|---|---|
| Claude Desktop (macOS) | `~/Library/Application Support/Claude/claude_desktop_config.json` |
| Claude Desktop (Windows) | `%APPDATA%\Claude\claude_desktop_config.json` |
| Claude Code | `~/.claude.json` (user and local scope) or `.mcp.json` (project scope); add with `claude mcp add` |
| Cursor | `~/.cursor/mcp.json` (user) or `.cursor/mcp.json` (project) |

## Declarative Install — stdio Server

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-filesystem", "/Users/me/projects"]
    }
  }
}
```

## Declarative Install — Remote (Streamable HTTP) Server

```json
{
  "mcpServers": {
    "linear": {
      "type": "http",
      "url": "https://mcp.linear.app/mcp"
    }
  }
}
```

Claude Code supports OAuth for remote servers: with no `headers`, authenticate from `/mcp` in a browser. For servers that take a static token, add `"headers": { "Authorization": "Bearer ${TOKEN}" }` (Claude Code expands `${VAR}` and `${VAR:-default}` in `command`, `args`, `env`, `url`, and `headers`). The legacy SSE transport (`"type": "sse"`, often a `/sse` URL) is deprecated; prefer a server's Streamable HTTP endpoint.

## Project-Scoped Config

Check a `.mcp.json` into the repo so teammates auto-inherit the right servers:

```json
{
  "mcpServers": {
    "postgres-dev": {
      "command": "npx",
      "args": ["-y", "@bytebase/dbhub", "--dsn", "${DEV_DATABASE_URL:-postgresql://readonly@localhost:5432/dev}"]
    }
  }
}
```

Claude Code reads this on startup. Add `.mcp.json` to `.gitignore` only if it contains secrets; otherwise commit it.

## Programmatic Client — TypeScript

```ts
import { Client } from "@modelcontextprotocol/sdk/client/index.js";
import { StdioClientTransport } from "@modelcontextprotocol/sdk/client/stdio.js";

const transport = new StdioClientTransport({
  command: "npx",
  args: ["-y", "@modelcontextprotocol/server-filesystem", "/Users/me/projects"],
});

const client = new Client({ name: "my-app", version: "1.0.0" });
await client.connect(transport);

const tools = await client.listTools();
const result = await client.callTool({
  name: "list_directory",
  arguments: { path: "/Users/me/projects" },
});
```

## Programmatic Client — HTTP Transport

```ts
import { StreamableHTTPClientTransport } from "@modelcontextprotocol/sdk/client/streamableHttp.js";

const transport = new StreamableHTTPClientTransport(
  new URL("https://mcp.example.com/mcp"),
  { requestInit: { headers: { Authorization: `Bearer ${token}` } } },
);
await client.connect(transport);
```

## Using MCP from the Claude Messages API (MCP connector)

The Messages API can call a **remote** MCP server for you (beta). Declare the server in `mcp_servers` and enable it with a matching `mcp_toolset` entry in `tools`; one without the other is rejected.

```ts
import Anthropic from "@anthropic-ai/sdk";
const client = new Anthropic();

const response = await client.beta.messages.create({
  model: MODEL_ID, // a current model ID that supports the MCP connector
  max_tokens: 4096,
  betas: ["mcp-client-2025-11-20"],
  mcp_servers: [
    {
      type: "url",
      url: "https://mcp.example.com/mcp",
      name: "example",
      authorization_token: process.env.EXAMPLE_MCP_TOKEN,
    },
  ],
  tools: [{ type: "mcp_toolset", mcp_server_name: "example" }],
  messages: [{ role: "user", content: "What tools do you have available?" }],
});
```

The API runs the MCP tool calls server-side and returns `mcp_tool_use` / `mcp_tool_result` blocks. Check the MCP connector docs for the current beta header (newer headers add features such as tool-list pinning) and supported models: https://platform.claude.com/docs/en/agents-and-tools/mcp-connector. The Claude Agent SDK is a separate product with its own `mcpServers` option.

## Debugging Connection Failures

1. **Check stderr** — Claude Desktop logs MCP server stderr to `~/Library/Logs/Claude/mcp*.log`. Tail it while restarting the client
2. **Run the command manually** — if `npx -y @modelcontextprotocol/server-filesystem /tmp` fails in your terminal, it'll fail for Claude
3. **Absolute paths** — `command: "node"` depends on PATH; prefer `command: "/usr/local/bin/node"` or `npx`
4. **Env var substitution** — Claude Desktop doesn't expand `${VAR}` in all fields; inline the value or use an env manager
5. **Tool list empty?** — the server connected but registered no tools. Check server logs for schema validation errors

## Best Practices

1. Prefer vendor-hosted remote servers or packages published by the vendor; check that an npm package exists and is not deprecated before adding it
2. Pin versions (`@modelcontextprotocol/server-filesystem@<version>`) for production CI; unpinned `npx -y` runs whatever is latest
3. Use project-scoped `.mcp.json` for team-shared servers, user-scoped for personal ones
4. Never put secrets in committed config — use env var interpolation or OS keychain
5. When a server misbehaves, start with MCP Inspector before blaming the client

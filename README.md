# Agent Skills by latestaiagents

**109 skills in 17 suites, plus 7 Claude Code plugins that bundle skills with slash commands and MCP server configs.** Organized by audience: safety, development, agent architecture, LLMOps, RAG, security, MCP, Claude API features, evals, design, SEO, and video.

Skills are plain `SKILL.md` files. Install them with the [Skills CLI](https://github.com/vercel-labs/skills) for any agent it supports, or as Claude Code plugins from this repository's marketplace.

```bash
# Skills CLI: list, then install
npx skills add latestaiagents/agent-skills --list
npx skills add latestaiagents/agent-skills --skill git-undo-wizard --skill migration-safety

# Claude Code plugins (run inside Claude Code)
/plugin marketplace add latestaiagents/agent-skills
/plugin install evals@latestaiagents
```

> **Upgrading from 1.x?** Version 2.0.0 renames the Claude 4.6 features pack to `messages-api-features` and the `claude-agent-sdk` plugin to `agent-sdk`, and fixes plugin installs that loaded no skills. See [CHANGELOG.md](CHANGELOG.md).

---

## Quick Start

### Option 1: Skills CLI

```bash
# See every skill in the repository
npx skills add latestaiagents/agent-skills --list

# Install specific skills by name (repeat --skill as needed)
npx skills add latestaiagents/agent-skills --skill merge-conflict-surgeon --skill rebase-safely

# Install one skill by its path
npx skills add https://github.com/latestaiagents/agent-skills/tree/main/skills/developer/git-mastery/git-undo-wizard

# Install everything to every detected agent without prompts
npx skills add latestaiagents/agent-skills --all
```

Use a current Skills CLI (`npx skills@latest ...` if `npx` has an old version cached): in testing, version 1.7.6 listed all 109 skills, while 1.5.18 missed the skills in nested category folders such as `skills/developer/git-mastery/`.

Add `-a <agent>` to target one agent (for example `-a claude-code`) and `-g` to install globally. See the [Skills CLI reference](https://github.com/vercel-labs/skills/blob/main/docs/commands.md) for all options.

### Option 2: Claude Code plugins

```bash
# Add the marketplace once
/plugin marketplace add latestaiagents/agent-skills

# Install a skill pack or a full plugin
/plugin install safety@latestaiagents
/plugin install developer-toolkit@latestaiagents
```

The same commands work from your shell as `claude plugin marketplace add ...` and `claude plugin install ...`. The part after `@` is the marketplace name, `latestaiagents`.

### Install by audience

| You are | Claude Code plugin | Skills CLI (example) |
|---------|--------------------|----------------------|
| Everyone | `safety@latestaiagents` | `--skill destructive-operation-guard` |
| Developer | `developer@latestaiagents` or `developer-toolkit@latestaiagents` | `--skill merge-conflict-surgeon` |
| Agent / platform engineer | `mlops@latestaiagents` or `agent-plugin@latestaiagents` | `--skill agent-supervisor-pattern` |
| Building on the Claude API | `messages-api-features@latestaiagents`, `agent-sdk@latestaiagents` | `--skill prompt-caching` |
| RAG engineer | `rag-architect@latestaiagents` or `rag-plugin@latestaiagents` | `--skill hybrid-retrieval` |
| Security engineer | `security@latestaiagents` or `security-guardian@latestaiagents` | `--skill secure-code-review` |
| DevOps / SRE | `devops-sre@latestaiagents` | (plugin only) |
| QA / testing | `qa-testing@latestaiagents` | (plugin only) |
| HR / People Ops | `hr-people-ops@latestaiagents` | (plugin only) |
| Frontend / product design | `design-taste@latestaiagents` | `--skill ui-template-audit` |
| Growth / marketing | `growth-seo@latestaiagents` | `--skill technical-seo-audit` |
| Video / content | `video-motion@latestaiagents` | `--skill video-production-pipeline` |

`latestaiagents-full@latestaiagents` installs every skill under `skills/` plus the 10 root slash commands.

---

## Skill packs vs plugins

| | Skill packs (`skills/`) | Plugins (`plugins/`) |
|--|--|--|
| What | The canonical skill files, organized by audience | Claude Code plugins that bundle skills with slash commands and MCP server configs |
| Install with | Skills CLI or Claude Code | Claude Code |
| Content | 109 skills | 69 skills (copies or variants of `skills/` content, plus DevOps, QA, and HR skills that exist only here) + 20 commands |

Overlaps, so you don't install the same thing twice:

- `developer` (skill pack) and `developer-toolkit` (plugin) contain the same 19 skills; the plugin adds 2 commands and MCP servers.
- `agent-architect` (skill pack) and `agent-plugin` (plugin) contain the same 13 skills; the plugin adds 2 commands.
- `security` (skill pack, 16 skills) has the same skills as `security-guardian` (plugin: those 16 skills + 2 commands + a GitHub MCP server).
- `rag-architect` (skill pack) and `rag-plugin` (plugin) cover the same 7 topics with separate write-ups; the skill pack has the longer versions.

---

## What Are Skills?

Skills are instructions that teach an agent how to handle a specific kind of task: a workflow, the checks to run, and the mistakes to avoid. An agent loads a skill when the task matches the skill's description, so most skills need no special command.

---

## Skill Packs

### Safety (recommended for everyone)

| Skill | What It Does |
|-------|--------------|
| `destructive-operation-guard` | Core confirmation protocol for destructive operations |
| `migration-safety` | Database migrations with backups and data checks first |
| `database-safety` | Guards against accidental DELETE, DROP, TRUNCATE |
| `file-operation-safety` | Guards against `rm -rf` and bulk deletions |
| `git-safety` | Guards against force push, `reset --hard`, and history loss |

### Developer: Git Mastery (6)

| Skill | What It Does |
|-------|--------------|
| `merge-conflict-surgeon` | Step-by-step conflict resolution with context analysis |
| `commit-message-crafter` | Conventional, informative commit messages |
| `branch-strategy-advisor` | GitFlow vs trunk-based: choose what fits |
| `git-history-detective` | Find when and where a change or bug was introduced |
| `rebase-safely` | Interactive rebase without losing work |
| `git-undo-wizard` | Recover from reset, rebase, and force-push mistakes |

### Developer: Code Intelligence (7)

| Skill | What It Does |
|-------|--------------|
| `codebase-context-builder` | Create CLAUDE.md and focused context for agents |
| `ai-code-reviewer` | Systematic review of AI-generated code |
| `refactor-with-ai` | Incremental, test-backed refactoring |
| `test-generation-patterns` | Generate tests that check behavior, not implementation |
| `debug-with-ai` | Hypothesize, verify, fix |
| `doc-sync-automation` | Keep docs in step with code changes |
| `code-explanation-generator` | Clear explanations of complex code |

### Developer: Debug Detective (6)

| Skill | What It Does |
|-------|--------------|
| `error-pattern-analyzer` | Group errors by root cause |
| `log-forensics` | Extract timelines and causes from logs |
| `stack-trace-decoder` | Read and explain complex stack traces |
| `reproduction-builder` | Build minimal reproduction cases |
| `performance-profiler` | Find bottlenecks systematically |
| `dependency-conflict-resolver` | Untangle version conflicts |

### MLOps: Agent Architect (13)

| Skill | What It Does |
|-------|--------------|
| `agent-supervisor-pattern` | Hub-and-spoke orchestration |
| `agent-mesh-architecture` | Peer-to-peer agent networks |
| `agent-handoff-protocols` | Clean task delegation between agents |
| `agent-memory-systems` | Working, short-term, and long-term memory patterns |
| `agent-tool-routing` | Dynamic tool selection and MCP integration |
| `agent-error-recovery` | Circuit breakers, retries, graceful degradation |
| `agent-cost-budgeting` | Token and spend limits across agents |
| `agent-testing-harness` | Unit and integration testing for agents |
| `langgraph-workflows` | LangGraph state machines and graph patterns |
| `durable-state-patterns` | Persistent agent state across failures and restarts |
| `human-in-loop-agents` | Approval workflows and supervision |
| `agent-checkpointing` | Recovery, replay, and debugging |
| `a2a-protocols` | Agent-to-agent communication alongside MCP |

### MLOps: LLMOps Guardian (7)

| Skill | What It Does |
|-------|--------------|
| `token-cost-analyzer` | Audit token usage against current published pricing |
| `prompt-caching-patterns` | Provider and application-level caching strategies |
| `model-routing-strategy` | Route requests to the smallest model that meets the bar |
| `llm-rate-limiting` | Token buckets, backoff, and provider rate-limit headers |
| `ai-audit-logging` | Audit trails for AI systems, with EU AI Act pointers |
| `prompt-injection-guard` | Input validation, canary tokens, output filtering |
| `llm-fallback-chains` | Multi-provider failover |

### RAG Architect (7)

| Skill | What It Does |
|-------|--------------|
| `hybrid-retrieval` | Vector + keyword search with fusion and reranking |
| `chunking-strategies` | Semantic, parent-child, and structure-aware chunking |
| `graphrag-patterns` | Knowledge graphs for multi-hop questions |
| `agentic-rag` | Agent-driven retrieval with planning and reflection |
| `corrective-rag` | Document grading and fallbacks |
| `rag-evaluation` | Retrieval and answer quality metrics |
| `production-rag-checklist` | End-to-end production readiness |

### Security: OWASP Guardian (10)

Organized by the OWASP Top 10:2017 categories; each skill notes its OWASP Top 10:2025 category.

| Skill | What It Does |
|-------|--------------|
| `injection-prevention` | SQL, NoSQL, and command injection |
| `broken-auth-detector` | Authentication and session security |
| `sensitive-data-protection` | Encryption, masking, secure storage |
| `xxe-prevention` | XML external entity attacks |
| `access-control-audit` | Authorization and IDOR |
| `security-misconfiguration` | Server, cloud, and app hardening |
| `xss-prevention` | Cross-site scripting |
| `insecure-deserialization` | Safe object deserialization |
| `dependency-vulnerability` | Package and supply chain risk |
| `logging-monitoring` | Security event logging and alerting |

### Security: Common Security (6)

| Skill | What It Does |
|-------|--------------|
| `api-security` | REST and GraphQL API security |
| `secrets-detection` | Find leaked credentials and keys |
| `secure-code-review` | Security-focused review method |
| `csrf-protection` | Cross-site request forgery |
| `secure-headers` | CSP, HSTS, and other HTTP security headers |
| `jwt-security` | Safe JWT implementation |

### MCP Mastery (7)

| Skill | What It Does |
|-------|--------------|
| `mcp-server-authoring` | Build MCP servers in TypeScript or Python |
| `mcp-client-integration` | Connect MCP servers to Claude Code, Claude Desktop, and custom apps |
| `mcp-tool-design` | Tool schemas agents choose correctly |
| `mcp-resource-patterns` | Tools vs resources vs prompts |
| `mcp-auth-oauth` | Authorization for remote MCP servers |
| `mcp-transport-stdio-http` | stdio vs Streamable HTTP |
| `mcp-security-sandboxing` | Threat model, sandboxing, audit, injection defense |

### Messages API Features (7)

Claude API features, written to stay accurate across model releases: each skill links to the official docs and shows how to check per-model support instead of assuming it.

| Skill | What It Does |
|-------|--------------|
| `thinking-and-effort` | Adaptive thinking, `effort`, `display`, and migrating from `budget_tokens` |
| `prompt-caching` | Breakpoints, TTLs, invalidation rules, and measuring hit rate |
| `long-context` | Context window lookup, token counting, recall structure, compaction and context editing |
| `memory-tool` | Client-side `/memories` store, handler commands, path safety |
| `code-execution` | Sandbox tool versions, file upload and retrieval, container reuse |
| `web-search-and-fetch` | Server-side search and fetch, domain filtering, citations, errors |
| `computer-use` | Computer use toolset, agent loop, isolation, injection defense |

### Agent SDK (5)

| Skill | What It Does |
|-------|--------------|
| `agent-sdk-quickstart` | First Claude Agent SDK agent in TypeScript or Python: tools, hooks, permissions |
| `agent-sdk-streaming` | Stream partial messages and tool activity to a UI |
| `managed-agents-api` | Environments, agents, and sessions on Managed Agents |
| `session-lifecycle` | Continue, resume, and fork (Agent SDK) vs Managed Agents sessions |
| `sub-agent-delegation` | Define and run subagents |

### Skills Authoring (4)

| Skill | What It Does |
|-------|--------------|
| `skill-frontmatter` | Names and descriptions that trigger reliably, within documented limits |
| `skill-activation-patterns` | Design triggers; disambiguate overlapping skills |
| `progressive-disclosure` | Structure SKILL.md and supporting files |
| `skill-testing` | Lint, validation, and activation tests in CI |

### Evals (5)

| Skill | What It Does |
|-------|--------------|
| `llm-as-judge` | Rubrics, pairwise comparison, calibration, bias mitigation |
| `eval-dataset-design` | Coverage, stratification, label quality, contamination |
| `regression-evals` | Significance testing, CI gating, baselines |
| `golden-set-maintenance` | Curate must-not-regress cases |
| `cost-quality-tradeoff` | Compare configurations on cost and quality |

### Design Taste (5)

Complements Anthropic's [frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) skill: that skill guides building; these add review, written direction, and an accessibility baseline.

| Skill | What It Does |
|-------|--------------|
| `ui-template-audit` | Score a page for generic template defaults and fix them |
| `visual-direction` | Direction statement, constraints, and tokens from the product's subject |
| `typography-and-color-systems` | Type scale, line length, role-based color tokens, contrast, dark mode |
| `specific-copy` | Concrete headlines, sourced claims, action labels, empty and error states |
| `accessible-by-default` | WCAG 2.2 AA baseline: contrast, focus, target size, motion, semantics |

### Growth & SEO (4)

| Skill | What It Does |
|-------|--------------|
| `technical-seo-audit` | Robots, indexability, canonicals, sitemaps, hreflang, rendering, Core Web Vitals, structured data |
| `ai-search-visibility` | AI crawler policy by purpose (training, search, user fetch), with an honest look at llms.txt |
| `programmatic-seo-guardrails` | Quality gates for templated pages against search spam policies |
| `launch-checklist` | Launch readiness plus Product Hunt and Show HN rules |

### Video & Motion (5)

Complements the official [Remotion](https://github.com/remotion-dev/skills) and [HyperFrames](https://github.com/heygen-com/hyperframes) skills, which cover framework code.

| Skill | What It Does |
|-------|--------------|
| `video-production-pipeline` | Brief to delivery, with a Remotion / HyperFrames / FFmpeg-only decision guide |
| `motion-design-principles` | Timing, easing, readable on-screen text, safe areas, reduced motion |
| `ffmpeg-post-production` | Trim, concat, reframe, loudness normalization, captions, web encodes, thumbnails |
| `captions-and-transcription` | Whisper-family transcription, timing and line limits, caption formats, WCAG |
| `product-demo-video` | Clean demo setup, screen recording, editing, overlays |

---

## Claude Code Plugins

| Plugin | Skills | Commands | MCP servers in `.mcp.json` |
|--------|--------|----------|----------------------------|
| `devops-sre` | 8 | 6 | Datadog, PagerDuty, GitHub |
| `rag-plugin` | 7 | 3 | Pinecone |
| `security-guardian` | 16 | 2 | GitHub |
| `agent-plugin` | 13 | 2 | None |
| `developer-toolkit` | 19 | 2 | GitHub, Sentry, Linear, Atlassian |
| `hr-people-ops` | 6 | 2 | None |
| `qa-testing` | 6 | 3 | BrowserStack, Atlassian, GitHub |

### MCP servers

MCP servers start when the plugin is enabled. Each one connects to a vendor-operated service and needs your own account; hosted servers authenticate through their own sign-in flow, and the Pinecone server reads `PINECONE_API_KEY` from your environment. Review a plugin's `.mcp.json` before enabling it, and check server status with `/mcp`. See the [Claude Code MCP docs](https://code.claude.com/docs/en/mcp).

### Slash commands

| Plugin | Commands |
|--------|----------|
| Root (`latestaiagents-full`) | `/build-context`, `/cost-analyze`, `/debug-this`, `/design-agent`, `/explain-code`, `/git-undo`, `/migration-check`, `/resolve-conflict`, `/review-ai-code`, `/safety-check` |
| `devops-sre` | `/incident-response`, `/postmortem`, `/runbook-execute`, `/on-call-handoff`, `/slo-report`, `/deploy-checklist` |
| `rag-plugin` | `/build-rag`, `/rag-debug`, `/eval-rag` |
| `security-guardian` | `/security-scan`, `/fix-vulnerability` |
| `developer-toolkit` | `/git-undo`, `/debug-this` |
| `qa-testing` | `/write-test-cases`, `/test-plan`, `/bug-report` |
| `hr-people-ops` | `/write-job-description`, `/performance-review` |
| `agent-plugin` | `/design-agent`, `/debug-agent` |

Plugin commands are namespaced by plugin, for example `/devops-sre:incident-response`.

---

## Staying Updated

```bash
# Skills CLI
npx skills check
npx skills update
npx skills list

# Claude Code plugins
claude plugin marketplace update latestaiagents
claude plugin update <plugin>@latestaiagents
```

---

## Directory Structure

```
agent-skills/
├── skills/                      # Canonical skills (Skills CLI and Claude Code)
│   ├── safety/ai-safety-guardrails/      # 5
│   ├── developer/{git-mastery,code-intelligence,debug-detective}/  # 19
│   ├── mlops/{agent-architect,llmops-guardian}/                    # 20
│   ├── rag-architect/           # 7
│   ├── security/{owasp-guardian,common-security}/                  # 16
│   ├── mcp-mastery/             # 7
│   ├── messages-api-features/   # 7
│   ├── claude-agent-sdk/        # 5 (plugin name: agent-sdk)
│   ├── skills-authoring/        # 4
│   ├── evals/                   # 5
│   ├── design-taste/            # 5
│   ├── growth-seo/              # 4
│   └── video-motion/            # 5
├── plugins/                     # Claude Code plugins (skills + commands + .mcp.json)
├── commands/                    # Root slash commands
├── scripts/validate.py          # Repository checks
├── .claude-plugin/
│   ├── plugin.json              # latestaiagents-full
│   └── marketplace.json         # All plugin entries
├── CHANGELOG.md
├── RELEASING.md
└── CLAUDE.md                    # Contributor guide
```

---

## Contributing

Found a bug or have a skill idea? [Open an issue](https://github.com/latestaiagents/agent-skills/issues). See [CLAUDE.md](CLAUDE.md) for authoring guidelines and run `python3 scripts/validate.py` before opening a pull request.

---

## Security and Trust

- Skills are instructions; they run with whatever permissions your agent already has. Read a skill before installing it.
- MCP servers connect to external services with your credentials. Enable only the ones you use.
- This repository contains no telemetry.

## Disclaimer

Provided "as is", without warranty of any kind. Test in safe environments, keep backups, and review agent actions before they run. Agents may interpret skills differently; always confirm destructive operations.

## License

MIT. See [LICENSE](LICENSE).

# Changelog

All notable changes to this project are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [2.1.0] - 2026-11-04

### Changed

- The `security-guardian` plugin now ships all 16 skills from `skills/security` as byte-identical copies (it previously carried 10). Plugin directories for `access-control-audit`, `broken-auth-detector`, and `dependency-vulnerability` were moved to match the canonical layout; skill names are unchanged.
- The `rag-plugin` plugin now ships byte-identical copies of the 7 `skills/rag-architect` skills instead of separate, shorter write-ups. `scripts/validate.py` checks them as synced copies.
- RAG skills consolidated. Material that only the plugin versions had was folded into the canonical skills after checking it against current docs:
  - `agentic-rag`: retrieval gate with structured output, adaptive retrieval with query expansion, synthesis with numbered citations, and guidance against `eval()`-style tools.
  - `chunking-strategies`: `HTMLHeaderTextSplitter`, LangChain `ParentDocumentRetriever` (from `langchain-classic`), metadata enrichment with content hashes, and a structural checklist for chunks.
  - `corrective-rag`: structured relevance grades, the paper's "ambiguous" action (retrieved documents plus web results), per-document knowledge refinement, a query-rewrite alternative to web search, and CRAG evaluation (action and fallback rates, grader calibration).
  - `graphrag-patterns`: entity normalization, schema-validated Cypher, path-based retrieval with `shortestPath`, graph expansion from entities in retrieved chunks.
  - `hybrid-retrieval`: the exact-match failure example, Weaviate native hybrid search, notes on Pinecone hybrid weighting, and a retrieval evaluation function.
  - `production-rag-checklist`: deletion and change detection, vector index and access-control checks, an API layer with timeouts, permission-aware cache keys with per-source invalidation, Prometheus alert rules, and go-live items (failover, runbook, feedback).
  - `rag-evaluation`: ID-based precision@k and NDCG@k, an LLM-as-judge rubric, retrieval vs generation failure analysis, and a CI regression gate.
- RAG skills updated to current APIs: LangChain 1.x `create_agent` instead of `AgentExecutor`, `langchain-tavily` instead of `TavilySearchResults`, `langchain-chroma`, Qdrant `RrfQuery`, Weaviate Python client v4, Cohere `ClientV2` with the rerank model read from config, RAGAS 0.4 `ragas.metrics.collections` metrics, and the Microsoft GraphRAG CLI in place of an invented Python API. Each RAG skill now has a References section.
- `rag-plugin` commands: `/eval-rag` and `/build-rag` use current RAGAS and LangChain APIs; `/eval-rag` replaces fixed benchmark targets with baseline-derived targets.
- All marketplace entries and plugin manifests are versioned 2.1.0.

### Removed

- From the RAG write-ups: unsourced score thresholds and benchmark targets (replaced by baseline-derived targets), a Pinecone `alpha` query argument that the API does not take, a Cypher pattern with a parameterized variable-length bound (not allowed in Cypher), a community-detection snippet that misused `hierarchical_leiden`'s return value, and an `eval()` calculator tool.

### Fixed

- Plugin READMEs now show the working install flow (`/plugin marketplace add` then `/plugin install <name>@latestaiagents`) instead of unsupported path-based commands.
- RAG code samples: Cypher built from f-strings now uses parameters; `histogram_quantile` alert expressions use bucket rates; NDCG uses the ideal ranking of all relevant documents; a retrieval-gate substring check that matched "NO_RETRIEVE" as "RETRIEVE".

## [2.0.0] - 2026-11-04

### Added

- `video-motion` pack (5 skills): video-production-pipeline, motion-design-principles, ffmpeg-post-production, captions-and-transcription, product-demo-video. Complements the official Remotion and HyperFrames skills.
- `design-taste` pack (5 skills): ui-template-audit, visual-direction, typography-and-color-systems, specific-copy, accessible-by-default. Complements Anthropic's frontend-design skill.
- `growth-seo` pack (4 skills): technical-seo-audit, ai-search-visibility, programmatic-seo-guardrails, launch-checklist.
- `web-search-and-fetch` skill in `messages-api-features`.
- References sections citing official sources in all new and rewritten skills.
- `scripts/validate.py` for frontmatter, manifest, plugin-copy, and count checks.
- `RELEASING.md` and this changelog.

### Changed

- **BREAKING:** `skills/claude-4-6-features` is now `skills/messages-api-features`, and its plugin is `messages-api-features`. Skills renamed: `long-context-1m` to `long-context`, `extended-thinking` to `thinking-and-effort`, `prompt-caching-ttl` to `prompt-caching`. All seven skills were rewritten against the current Claude API docs (adaptive thinking and effort, current tool versions, GA Files API) without model-version claims.
- **BREAKING:** the `claude-agent-sdk` plugin is now `agent-sdk` (plugin names starting with `claude-` are reserved). The directory `skills/claude-agent-sdk` is unchanged. Its five skills were rewritten to remove APIs that do not exist and to separate Agent SDK sessions from Managed Agents sessions.
- **BREAKING:** the plugin manifest names of `plugins/agent-architect` and `plugins/rag-architect` are now `agent-plugin` and `rag-plugin`, matching their marketplace entries, which changes the prefix of their skills and commands.
- **BREAKING:** plugin MCP configurations now list only vendor-operated servers (see Fixed). Servers removed from a plugin's `.mcp.json` must be configured separately if you relied on them.
- Marketplace `renames` map points the old plugin names to the new ones.
- All marketplace entries and plugin manifests are versioned 2.0.0.
- README rewritten: derived counts, correct `@latestaiagents` install suffix, Skills CLI syntax as documented, skill-pack vs plugin overlaps explained, and unsupported claims removed.
- CLAUDE.md documents canonical sources (`skills/`), synced plugin copies, frontmatter limits, and the content standards for verification.
- Older skills: pricing tables and savings percentages without sources replaced by links to official pricing; hard-coded model IDs moved to config placeholders; LangChain/LangGraph imports, MCP client and authorization guidance, OWASP Top 10:2025 mapping, and EU AI Act dates updated.

### Fixed

- Plugins installed through Claude Code loaded no skills: skill-only entries now declare `skills` paths, and plugins with nested `skills/<group>/<skill>` layouts list their group directories.
- Plugin `.mcp.json` files launched `npx -y` on npm packages that do not exist (all `@anthropic/mcp-*` names and several others). They now reference GitHub, Sentry, Linear, Atlassian, Datadog, PagerDuty, BrowserStack, and Pinecone servers documented by those vendors or by Claude Code.
- `claude plugin validate .` errors for reserved plugin names, and warnings for unrecognized `plugin.json` fields and mismatched versions.
- README install commands used `@latestaiagents-agent-skills`; the marketplace name is `latestaiagents`.

### Removed

- The undocumented `npx skills add owner/repo/path` install form from the README, and the direct-path `/plugin install` example.

## [1.0.0] - 2026-04-16

Baseline for versioned releases, corresponding to commit `6120c55`. Some 1.x manifests carried the label 1.1.0 at that commit.

### Added

- Initial release of 39 skills and 10 slash commands: safety guardrails, Git mastery, code intelligence, debug detective, agent architect, and LLMOps guardian (2026-02-04).
- Security category with OWASP and common-security skills (16 skills).
- RAG Architect pack and LangGraph skills.
- Claude Code plugins with commands and MCP configurations: devops-sre, rag-architect, security-guardian, agent-architect, developer-toolkit, hr-people-ops, qa-testing, and the marketplace manifest.
- MCP Mastery, Claude 4.6 Features, Claude Agent SDK, Skills Authoring, and Evals packs (27 skills, 2026-04-16).

[Unreleased]: https://github.com/latestaiagents/agent-skills/compare/v2.1.0...HEAD
[2.1.0]: https://github.com/latestaiagents/agent-skills/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/latestaiagents/agent-skills/compare/6120c55...v2.0.0
[1.0.0]: https://github.com/latestaiagents/agent-skills/tree/6120c55

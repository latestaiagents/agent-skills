# Security Guardian Plugin for Claude Code

**Complete application security toolkit covering OWASP Top 10 and beyond.**

Protect your applications from common vulnerabilities with expert guidance on secure coding, vulnerability detection, and security best practices.

## Quick Install

```bash
# In Claude Code: add the marketplace once, then install this plugin
/plugin marketplace add latestaiagents/agent-skills
/plugin install security-guardian@latestaiagents
```

To install only the skills into another agent, use the Skills CLI with a skill name, for example `npx skills add latestaiagents/agent-skills --skill <skill-name>`.

> **Note**: For complete plugin documentation, see the [official Claude Code plugins guide](https://code.claude.com/docs/en/plugins).

## What's Included

### 2 Slash Commands

| Command | Description |
|---------|-------------|
| `/security-scan` | Run comprehensive OWASP vulnerability scan on codebase |
| `/fix-vulnerability` | Step-by-step guidance to fix specific security issues |

### 10 Security Skills

#### OWASP Top 10 (5 skills)

| Skill | OWASP ID | Description |
|-------|----------|-------------|
| **Injection Prevention** | A01 | SQL, NoSQL, Command injection defense |
| **XSS Prevention** | A07 | Cross-site scripting protection |
| **Broken Auth Detector** | A02 | Authentication vulnerability detection |
| **Access Control Audit** | A05 | Authorization and access control |
| **Security Misconfiguration** | A06 | Configuration security checks |

#### Common Security (5 skills)

| Skill | Description |
|-------|-------------|
| **Secrets Detection** | Find hardcoded credentials and API keys |
| **JWT Security** | Secure JSON Web Token implementation |
| **API Security** | REST/GraphQL API protection patterns |
| **Secure Code Review** | Security-focused code review checklist |
| **Dependency Vulnerability** | Third-party component security |

## MCP Tool Integrations

The plugin's `.mcp.json` declares these vendor-operated MCP servers. Claude Code starts a plugin's MCP servers when the plugin is enabled; remote servers ask you to sign in (OAuth) the first time you use them. Turn off any you don't need with `/mcp`.

| Service | Endpoint | Source |
|---------|----------|--------|
| **GitHub** | https://api.githubcopilot.com/mcp/ | GitHub-hosted server (github/github-mcp-server) |

Other tools mentioned in the skills (for example ticketing, cloud, or vector-database tools without an official MCP server listed here) are not preconfigured. Add servers you trust with `claude mcp add`; see https://code.claude.com/docs/en/mcp.

## Usage Examples

### Security Scan

```
You: /security-scan

Claude: I'll scan your codebase for security vulnerabilities. What language/framework?

You: Node.js Express app

Claude: Running OWASP Top 10 analysis...
[Identifies SQL injection in user controller,
missing CSRF protection, hardcoded API key,
provides severity-ranked findings with fixes]
```

### Fix Specific Vulnerability

```
You: /fix-vulnerability

This code has XSS:
res.send(`<h1>Hello ${req.query.name}</h1>`)

Claude: This is a reflected XSS vulnerability...
[Explains attack vector, provides escaped version,
shows CSP headers to add, suggests testing approach]
```

## Skills Auto-Activation

Skills activate based on context:

- Mention "SQL injection" or "parameterized query" → Injection Prevention
- Ask about "XSS" or "script injection" → XSS Prevention
- Discuss "JWT" or "token security" → JWT Security
- Say "secrets" or "API key exposed" → Secrets Detection
- Mention "code review" for security → Secure Code Review

## OWASP Coverage

Mapped to the current [OWASP Top 10:2025](https://top10.owasp.org/2025/):

```
OWASP Top 10:2025
├── A01: Broken Access Control              ✓ access-control
├── A02: Security Misconfiguration          ✓ security-misconfiguration (also XXE)
├── A03: Software Supply Chain Failures     ✓ dependency-vulnerability (partial: known-vulnerable components)
├── A04: Cryptographic Failures             ~ covered across several skills
├── A05: Injection                          ✓ injection-prevention, xss-prevention
├── A06: Insecure Design                    ~ secure-code-review
├── A07: Authentication Failures            ✓ broken-auth
├── A08: Software or Data Integrity Failures ~ jwt-security (partial)
├── A09: Security Logging and Alerting Failures ~ partial
└── A10: Mishandling of Exceptional Conditions ~ not covered by a dedicated skill
```

The skills' titles use the older OWASP Top 10:2017 numbering; each skill notes its 2025 category.

## Requirements

- Claude Code CLI (latest version)
- Node.js 18+ (for npx)
- Optional: Security scanning tools (Snyk, Semgrep, etc.)

## Security & Trust

This plugin includes MCP server configurations for security tools. Before enabling:

- **Review credentials**: Only add tokens for tools you trust
- **Principle of least privilege**: Use read-only API keys
- **Audit MCP servers**: Review `.mcp.json` before copying

Plugin MCP servers start when the plugin is enabled; disable any you don't use with `/mcp`.

## Contributing

Found a security pattern we should cover?

1. Fork the repository
2. Create a feature branch
3. Submit a pull request

See [CLAUDE.md](../../CLAUDE.md) for development guidelines.

## License

MIT License - See [LICENSE](../../LICENSE) for details.

---

**Built by [latestaiagents](https://github.com/latestaiagents)** | Part of the [Agent Skills](https://github.com/latestaiagents/agent-skills) collection

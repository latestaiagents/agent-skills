# Hermes Tweet Plugin Companion

Hermes Tweet is a native Hermes Agent plugin for X/Twitter automation through
Xquik. It gives Hermes structured tools for X search, account reads, tweet
posting, replies, likes, retweets, follows, DMs, monitors, webhooks, draws,
extraction jobs, media, and trend reads.

This marketplace entry adds a lightweight skill companion that teaches agents
when to use the published `hermes-tweet` runtime plugin and how to keep reads
separate from approval-gated actions.

## Install the Runtime Plugin

Install Hermes Tweet into the Hermes runtime:

```bash
hermes plugins install Xquik-dev/hermes-tweet
hermes plugins enable hermes-tweet
```

Or install the PyPI package into the Hermes Python environment:

```bash
uv pip install --python ~/.hermes/hermes-agent/venv/bin/python hermes-tweet
hermes plugins enable hermes-tweet
```

## Install This Companion

```bash
/plugin marketplace add latestaiagents/agent-skills
/plugin install hermes-tweet@latestaiagents-agent-skills
```

## Configure

Set the API key where the Hermes runtime executes:

```bash
export XQUIK_API_KEY="xq_..."
```

Action endpoints stay disabled unless this variable is set to `true`:

```bash
export HERMES_TWEET_ENABLE_ACTIONS="false"
```

Keep actions disabled for unattended sessions unless the workflow has an
explicit approval step.

## Tools

| Tool | Purpose |
| --- | --- |
| `tweet_explore` | Search the bundled Xquik endpoint catalog. No API call. |
| `tweet_read` | Call catalog-listed read-only endpoints. |
| `tweet_action` | Call write-like or private endpoints. Disabled by default. |

Use `tweet_explore` first, then call `tweet_read` or `tweet_action` with a
concrete `/api/v1/...` path.

## Good Fits

- Social listening and trend research.
- Launch and campaign monitoring.
- Creator or brand research.
- Support triage from public mentions.
- Giveaway and community audits.
- Controlled publishing after explicit approval.

## Links

- Repository: <https://github.com/Xquik-dev/hermes-tweet>
- PyPI: <https://pypi.org/project/hermes-tweet/>
- Documentation: <https://github.com/Xquik-dev/hermes-tweet#readme>
- License: MIT

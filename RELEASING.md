# Releasing

This repository follows [Semantic Versioning](https://semver.org/spec/v2.0.0.html) and records changes in [CHANGELOG.md](CHANGELOG.md) using [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## Version rules

| Change | Bump |
|--------|------|
| Renaming or removing a pack, plugin, or skill; changing an install path or plugin name | Major |
| Adding a pack, plugin, skill, or command | Minor |
| Fixing facts, wording, examples, or manifests without changing names or paths | Patch |

All versions move together: `metadata.version` and every entry `version` in `.claude-plugin/marketplace.json`, the root `.claude-plugin/plugin.json`, and each `plugins/*/.claude-plugin/plugin.json`. Claude Code uses the `plugin.json` version when both are set, so a mismatch is silently resolved in favor of `plugin.json`.

## Checklist

1. Move the `[Unreleased]` entries in `CHANGELOG.md` under a new `## [X.Y.Z] - YYYY-MM-DD` heading and update the comparison links at the bottom.
2. Bump every version listed above to `X.Y.Z`.
3. Update counts in `README.md` and `CLAUDE.md` from the output of the validation script, not by hand.
4. Run the checks:

   ```bash
   python3 scripts/validate.py
   claude plugin validate .
   ```

   Both must pass. `claude plugin validate .` currently warns that `CLAUDE.md` at the plugin root is not loaded as plugin context; that warning is expected.

5. Optional smoke test of skill discovery in a throwaway config directory:

   ```bash
   export CLAUDE_CONFIG_DIR="$(mktemp -d)"
   claude plugin marketplace add ./
   claude plugin install evals@latestaiagents
   claude plugin details evals   # "Skills (N)" must be non-zero
   ```

6. Commit with a message such as `Release vX.Y.Z`.
7. Create an annotated tag and push it with the branch:

   ```bash
   git tag -a vX.Y.Z -m "vX.Y.Z"
   git push origin main --follow-tags
   ```

8. Create the GitHub Release from the tag, using that version's CHANGELOG section as the notes:

   ```bash
   awk '/^## \[X.Y.Z\]/{f=1;next} /^## \[/{f=0} f' CHANGELOG.md > /tmp/notes.md
   gh release create vX.Y.Z --title "vX.Y.Z" --notes-file /tmp/notes.md
   ```

## Renaming a plugin

When a plugin entry is renamed, add the old name to the top-level `renames` map in `marketplace.json` (`"old-name": "new-name"`, or `null` for a removed plugin) so installed copies can follow the change, and call out the rename under **Changed** with a "BREAKING" note in the changelog.

## Notes

- Tags use the `vX.Y.Z` form for the whole repository. `claude plugin tag` creates per-plugin `{name}--v{version}` tags; this repository does not use those.
- The website at latestaiagents.com reads a committed snapshot of this repository; regenerate it there after a release.

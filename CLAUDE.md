@AGENTS.md

## Claude Code specifics
- A SessionStart hook in `.claude/settings.json` already runs `scripts/import-stash.ps1`, so `stash.md` is fresh when a session starts. Run it again only if I drop a new export mid-session (`/update stash`).
- Slash commands in `.claude/commands/`: `/status` `/gear` `/update` `/farm` `/rune` `/filter` `/handoff`. `/update` applies a reported change and commits; `/handoff` writes the session handoff.

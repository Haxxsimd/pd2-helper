# PD2 Helper Discord Bot: Design

Date: 2026-10-25

## Goal
A private, read-only Discord bot that runs on the X79 and answers Project Diablo 2 questions about Bruks (HC ladder Blizzard Sorceress) from Discord, including from a phone. Answers come from headless Claude Code run inside a clone of this repo, so `CLAUDE.md`, its hard rules and the `data/` files apply exactly as they do on the X370.

## Decisions (agreed)
- Purpose: Ask-Claude helper (not a no-AI lookup bot, not alerts).
- Engine: `claude -p` on the X79, using the existing Claude login. No API key.
- Access: read-only. `/update` stays on the X370 and is the only writer of `character.md` and `goals.md`.
- Users: the owner only, on one private server.

## Non-goals
- Writing or committing state from Discord.
- Alerts, market watching, farm-run logging.
- Waking the X79 from Discord. If it sleeps, the bot is offline (use WoL from the X370 or phone first).

## Components
- `bot/bot.py`: discord.py client. Slash commands `/ask <question>`, `/status`, `/gear`, `/farm`, `/rune <name>`. Each builds a prompt and calls the runner. Replies use `defer()`, and output over 2000 characters is split into several messages.
- `bot/runner.py`: runs `claude -p "<prompt>"` with the repo clone as working directory. Tools limited to Read, Grep and Glob. 90 second timeout. Calls are serialized through a queue, one at a time. Before each call it runs `git pull --ff-only`; on failure it answers from the existing files and notes that the data may be stale.
- `bot/prompts.py`: prompt builders. `/status`, `/gear`, `/farm` and `/rune` reuse the instructions in `.claude/commands/*.md`; `/ask` passes the question with a short instruction to read `character.md`, `goals.md` and the newest file in `handoffs/` first.
- `bot/config.py`: reads `.env` (`DISCORD_TOKEN`, `OWNER_ID`, `GUILD_ID`, `REPO_PATH`, `CLAUDE_TIMEOUT`). `.env` is gitignored; `.env.example` is committed.
- Service: Task Scheduler or NSSM starts the bot at boot and writes a log file.

## Data flow
Discord slash command → owner/guild check → defer → queue → `git pull --ff-only` → `claude -p` in repo → text → split → follow-up messages.

## Error handling
- Wrong user or guild: ignore silently.
- Timeout: reply "Claude took too long, try a shorter question."
- `claude` not found or not signed in: reply with a clear error and log the cause.
- Queue full (more than 3 waiting): reply "busy, try again".
- Tokens and secrets never appear in replies or logs.

## Sync
This repo already has a private remote (`origin`, GitHub `Haxxsimd/pd2-helper`). The X79 clones it and only pulls. The X370 pushes after `/update`. Pushing is currently denied by `.claude/settings.json`, so the owner pushes manually.

## Testing
- `--dry-run` prints the prompt and the exact `claude` command instead of running them. This covers prompt building and the message splitter on the X370 without Discord.
- Unit tests for the splitter, config loading and the owner check.
- One manual end-to-end check on the X79 with the real token.

## Setup prerequisites (X79)
Python 3.11+, Claude Code installed and signed in, Git, a clone of the repo, and a Discord application with a bot token (`applications.commands` scope, invited to the private server only).

## Open items
- Whether the 5–30 second reply time is acceptable in practice.
- Whether to automate `git pull` on a timer in addition to before each call.

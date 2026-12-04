# PD2 Helper

Project Diablo 2 assistant for one player, kept as markdown plus PowerShell scripts in git. Character: **KalasKulan {LLM}**, **HC ladder Whirlwind Barbarian** (account lampinen91). Bruks, the previous HC ladder Sorceress, is dead; her sheet is in git history (`git show ab490b9^:character.md`).
`character.md` is the source of truth for the build. `goals.md` holds open items, upgrade targets and stash notes.

## How to answer
- No lectures on hardcore risk unless I ask. Numbers over adjectives.
- If a fact isn't in `data/` or `character.md`, say you don't know. Don't fill gaps from vanilla D2 memory.

## Commands
- Import the newest stash export: `pwsh scripts/import-stash.ps1` (searches the project root, `stash/` and Downloads; `-Path <file>` picks one). It warns on softcore, non-ladder or older exports; on a warning, stop and tell me.
- Regenerate `data/`: save wiki pages as `.html` into `raw/`, then `pwsh scripts/html2md.ps1`.

## Hard rules
1. **PD2 data only.** PD2 differs from vanilla D2 (runewords, uniques, sets, breakpoints, crafting, corruptions, maps). Never assume vanilla values. Look it up in `data/` first.
2. **Runeword items have every socket filled.** Never suggest gems, jewels or runes for sockets in a runeword item, and never suggest re-socketing it.
3. **Check the slot before suggesting a change.** Read what is in that slot in `character.md` and state what is lost (stats, skills, set bonuses, breakpoints, resists, leech) next to what is gained.
4. **Use Barbarian breakpoint tables**, never Sorceress ones. FHR uses the Barbarian row (0 / 7 / 15 / 27 / 48 / 86 / 200). Merc breakpoints use the merc's own row.
5. **Whirlwind ignores IAS.** Don't suggest IAS for WW damage. PD2 WW hits on a fixed frame count (`data/Breakpoints.md`, line 53). FCR doesn't matter unless a gear piece needs it for another reason.
6. **Set bonuses count.** The Immortal King set is partly worn; before swapping any IK piece, state which 2/3/4-item bonuses are lost.
7. **Never edit `stash.md` by hand.** The import script makes it; read it to see what is owned.
8. **Stage files by name, never `git add -A` or `git add .`.** The folder holds loose stash exports, installers and torrents that must not be committed.
9. If unsure, look it up in `data/` or say so.

## Hardcore priorities
- Survivability beats damage: resists to cap, FHR breakpoint, life, leech, physical damage reduction.
- When recommending a farm spot, flag dangerous monster mods and immunities for a physical WW build (physical immunes, curse/aura-heavy packs) and the cheapest answer.

## Keeping state current
- When I report a change (new item, level up, respec, merc swap, death), update `character.md` and `goals.md` and commit.
- A fresh PD2 Trader export (hardcore, ladder) dropped in this folder or Downloads is the ground truth for the stash. If an item is gone from the stash and I didn't report it, note it in `goals.md` instead of guessing why.
- Commit message format: `char: <what changed>`, `stash: <date> <n> changes`, `handoff: <date> <topic>`, `guides: <what>`.
- If the character dies, say so in `character.md`, keep the final sheet in git, and ask which character is next.

## Sessions
- At the start of a session, read `character.md`, `goals.md` and the newest file in `handoffs/`.
- Keep conversations short. When one gets long, update `character.md`, then write a dated handoff to `handoffs/YYYY-MM-DD-<topic>.md` so the next session can continue.

## Known pitfalls
- **Whirlwind frames are out of date in `data/`**: `Breakpoints.md` says 1 hit per 5 frames (single weapon). S14 changed it to 1 per 6 (2H or 1H + shield) and 2 per 6 (dual-wield). Use the S14 values from `guides/ww-barb-s14.md`.
- **No Barbarian skill data in `data/`**: only Sorceress skill pages were fetched. For Barb skill values, say so and use `guides/` or ask me to save the wiki page into `raw/`.
- **Runeword pages show Before / After columns**: the *After* column is the PD2 value.
- **`Item_Bases.md` has two socket tables**: use the one split by ilvl (1-25 / 26-40 / 41+). Other quirks are listed in `data/README.md`.

## Related files
- `data/README.md` — which reference file answers which question, and known gaps
- `guides/README.md` — saved builds from other players; WW barb: `ww-barb-s14.md`, `ww-barb-youtube-s14.md`
- `filter/` — loot filter files

---
description: Apply a reported change to character.md and goals.md, import the newest stash export, then commit
argument-hint: <what changed, or "stash" to only refresh the stash>
---
Change: $ARGUMENTS

1. **Stash first.** Run `pwsh scripts/import-stash.ps1`. It finds the newest `pd2-stash-*.json` in the project root, `stash/` and Downloads, archives it in `stash/`, and regenerates `stash.md` with a "Changes since last import" list.
   - If it prints a WARNING (softcore, non-ladder, or older than the last import), tell the player in one line and stop updating the stash. KalasKulan is hardcore ladder.
   - If no export is found, say so and continue with the rest.
2. Read the "Changes since last import" section of `stash.md`. Treat the stash export as ground truth for what exists. Anything gone from the stash that the player did not report (e.g. a rune used up, an item equipped or sold) should be noted in `goals.md` rather than assumed.
3. Update `character.md` (stats, resists, skills, gear slot, merc) and `goals.md` (remove completed items, add new targets) from the reported change. Don't copy the stash into `goals.md`; it points to `stash.md`.
4. Recompute FCR/FHR and where they sit relative to breakpoints if gear or stats changed. Use the Barbarian FHR row in `data/Breakpoints.md` (FCR and IAS do not matter for Whirlwind).
5. If the change leaves a gap (resist under cap, breakpoint lost), say so in one line.
6. Stage only the files you changed (`character.md`, `goals.md`, `stash.md`, `stash/`); never `git add -A`, the folder holds loose exports and installers. Commit as `char: <short summary>`. If only the stash changed, use `stash: <date> <n> changes`.
7. Reply with what changed, nothing else. Ask only if the change is ambiguous.

To export a fresh stash: PD2 Trader (hardcore mode) -> export stash -> save the `.json` to Downloads or this folder, then run `/update stash`.
---
description: Apply a reported change to character.md and goals.md, then commit
argument-hint: <what changed>
---
Change: $ARGUMENTS

1. Update `character.md` (stats, resists, skills, gear slot, merc) and `goals.md` (remove completed items, add new targets, adjust stash).
2. Recompute FCR/FHR and where they sit relative to breakpoints if gear or stats changed.
3. If the change leaves a gap (resist under cap, breakpoint lost), say so in one line.
4. `git add -A` and commit with message `char: <short summary>`.
5. Reply with what changed, nothing else. Ask only if the change is ambiguous.

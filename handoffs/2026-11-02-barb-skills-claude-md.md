# Handoff 2026-11-02: Barbarian setup, CLAUDE.md rewrite, skill plan

## Current state
Active character is **KalasKulan {LLM}**, level 68 Whirlwind Barbarian, **HC ladder** (stated by the player; Nightmare, Rogue Encampment). 4 of 6 Immortal King pieces worn, Skull Mangler 2H, merc Pratham (act and gear unknown). **69 skill points are unspent** and no skills are allocated, yet the player reports about 6.5k Whirlwind damage. Resists in Nightmare are under cap: cold -48, lightning -16, fire -15. FHR 49 sits on the 48 breakpoint.

## Decisions made
- `CLAUDE.md` rewritten for the HC ladder Barbarian: Barbarian FHR row, Whirlwind ignores IAS, FCR unused, set-bonus check before swapping IK pieces, hardcore priorities.
- Slash commands (`/farm /gear /status /rune /update`) switched to the Barbarian. `/update` no longer uses `git add -A` (loose exports and installers in the folder).
- Skill plan for the 69 points, in order: Whirlwind chain 23, Two-Hand Mastery 20, Battle Command chain 23 (66 spent), 3 spare on Natural Resistance, Iron Skin, Combat Reflexes, Increased Speed last. Source: Harrype v2.4 guide and the JuxtAPoser video screenshots.

## What changed (commits)
- `6c55a17` CLAUDE.md rewrite, 69 unspent points in `character.md` and `goals.md`
- `3e80ccc` slash commands updated for the Barbarian
- `ea54e67` skill priority order, WW damage about 6.5k

## Open questions
- Is the skill-to-icon mapping right? One mastery showed 18 in the video and Iron Skin looked unallocated there. Confirm by hover in-game.
- Pratham's act, level, aura and gear.
- Skull Mangler's 5 sockets: empty, and what to put in them (corrupted, not a runeword).
- Skill totals in the video are not verified against PD2 skill tables.
- `stash.md` is stale for the barb (still lists worn items); needs a fresh PD2 Trader export.

## Next 3 actions
1. Spend the 69 points in the order above, then send a panel screenshot to record real Whirlwind and Battle Command levels, damage and mana.
2. Fix resists before Hell (cold -48 is the big gap): gear or charms; compare Seraph's Hymn vs Raven Wing for the amulet slot.
3. Read Pratham's stats in-game and re-export the stash, then run `/update stash`.

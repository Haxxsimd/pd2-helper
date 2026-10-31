# Handoff 2026-10-31: live API pull, level 84, stash import

## Current state
Bruks is level 84, HC ladder Blizzard Sorceress, alive. `character.md` was rebuilt from the public PD2 API this session and `stash.md` is from the 2026-10-31 06:25 export (184 items). Gear: Spirit + Splendor, Cruel Horn Tiara, corrupted Glacial Amulet, Smoke, Plague Chain, corrupted Wyrmhide Boots, two new rare rings, corrupted rare Heavy Gloves, Visceratuant in the switch slot. Computed FCR 95 (105 next), FHR 83 (86 next), raw resists fire 151 / cold 101 / lightning 109 / poison 133 before the Hell penalty. Ahsab was re-geared (Rattlecage, Infernostride, War Hat, Mithril Coil, Chain Gloves) with Insight unchanged.

## Decisions made
- Use the API as the source for gear, skills and charms: `curl https://api.projectdiablo2.com/game/character/bruks` (public, no login). API attributes are base values.
- Commit only `character.md`, `goals.md`, `stash.md`. `stash/` is gitignored; the untracked installer, docx and loose exports stay out of git.

## What changed
- `character.md` rewritten (commit e0261e3): level 77 to 84, Teleport and Lesser Hydra learned, new offhand, boots, rings, gloves, merc gear, charms table, computed breakpoints.
- Stash imported (commit cd31045): Pledge, Rite of Passage, Grim Hold, Dread Emblem, Boneflesh, Sigon's set and Tempest are in the stash; Infernostride moved to Ahsab. Rune and gem counts changed a lot (see `goals.md`).
- Asked what Lilith's Mirror is: cube item, duplicates magic/rare/crafted gear, both copies become unusable in cube recipes. No change to the character.

## Open questions
- Real Hell resist totals. The 50 Hell penalty is my inference; if right, cold is about 51 and lightning about 59 (under cap). Read the in-game panel.
- Defense, durability, Blizzard damage at 84 and merc level are not in the API.
- Ring of the Apprentice, Eagle Gyre and Ghoul Hood are not on the character or in the stash.
- Merc life leech fell from 29% to 8%; is that intended?
- Whether the player wants to mirror an item (Mirror question).

## Next 3 actions
1. Player reports the in-game resist panel (Hell), FCR, FHR and Blizzard damage; update `character.md`.
2. Fix the biggest gap: cold/lightning resist if confirmed under cap, then FCR 105 (10 short) and FHR 86 (3 short), checking what each slot loses first.
3. Pick a farming zone from `goals.md` item 7 and check merc durability (Insight is ethereal and unrepairable).

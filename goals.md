# Goals

Last updated: 2026-10-31 (live API pull, level 84). Reset after the first Bruks died; old goals are in git history.

## Open items (priority order)
1. **Confirm Hell resists in game.** Raw gear + charms: fire 151, cold 101, lightning 109, poison 133. With the inferred Hell penalty of 50, cold is about 51 (24 under the cap) and lightning 59 (16 under). The API has no resist totals, so open the character screen and read the Hell panel.
2. **FCR 95, 10 short of 105** (Normal Spells). Candidates need a slot trade: check what a slot loses first (see `character.md` gear table).
3. **FHR 83, 3 short of 86.** A 5% FHR charm closes it.
4. **Merc**: FHR 41, 1 short of 42. Life leech fell from 29% to 8% after the gear rebuild (Boneflesh and Sigon's gone). Insight Ogre Axe is ethereal and cannot be repaired (65/100 on 10-27, current durability not in the API).
5. **Repair/durability**: not in the API. Check Tiara (12/25 on 10-27), Smoke charges (13/18 Weaken), merc gear.
6. **Not seen yet**: Blizzard damage at level 84, defense, the Splendor and Wyrmhide tooltips in game (stats come from the API), merc level.
7. **Endgame farming** (level 84, Hell cleared): candidates from `data/Zones.md` with zero cold-immune monster types at level 85: Mausoleum, Crypt, Stony Tomb 1, Maggot Lair 1-2, Swampy Pit 1-3, Ancient Tunnels, Sewers 2. See `handoffs/2026-10-27-hell-cleared-level77.md`.

## Changes since 2026-10-27 (API vs `character.md`)
- Level 77 to 84. Skills now Blizzard / Ice Blast / Ice Bolt / Cold Mastery all base 20, Teleport 1 and Lesser Hydra 1 added.
- Offhand: Ancients' Pledge replaced by Splendor (+1 all skills, FCR 20, FBR 20). Pledge's resists (cold 43, others 48) are gone.
- Ring 1: Grim Hold and Ring of the Apprentice replaced by a Nova rare ring (ilvl 81) and a corrupted rare ring (all res 12, replenish life 16).
- Boots: Rite of Passage replaced by corrupted rare Wyrmhide Boots.
- Gloves identified: corrupted rare Heavy Gloves.
- Right-hand switch empty, Visceratuant (+1 sorc skills) in the left-hand switch. Eagle Gyre is no longer on the character.
- Merc fully re-geared (Rattlecage, Infernostride, War Hat, Mithril Coil, Chain Gloves).

## Stash notes
- No new stash export was found on 2026-10-31 (import ran, 0 changes against the 10-27 19:41 export). Items equipped or moved since then are not reflected in `stash.md`. Re-export from PD2 Trader (hardcore, ladder) and run `/update stash`.
- Not in the character data and not reported: Ancients' Pledge, Grim Hold, Ring of the Apprentice, Rite of Passage, Eagle Gyre, Boneflesh, Sigon's Wrap and Sabot, Ghoul Hood. They may be in the stash, sold or traded.

## Plans

- **Insight upgrade DONE 2026-10-27**: in an ethereal 4os Ogre Axe on Ahsab. Ethereal, cannot be repaired: plan a replacement base before it breaks (Colossus Voulge qlvl 64 Str 210, Thresher qlvl 71 Str 152 Dex 118; must be 4os with Normal quality, ethereal or not).
- **Larzuk NM reward used (2026-10-27)** on an eth Partizan, ilvl 64, 5 sockets (61-135 dmg, req Str 103 / Dex 57, durability 80/130). 5os cannot take Insight. 5os polearm runewords in data: Obedience (Hel Ko Thul Eth Fal), Grief, Destruction, Doom, Zenith, Honor (Amn El Ith Tir Sol). Check `data/` for Honor's polearm validity and merc suitability before acting. Not decided.

## Stash
Lives in `stash.md` (generated from the newest PD2 Trader export by `scripts/import-stash.ps1`, refreshed by `/update`). Archived exports are in `stash/`. Re-export after any big change.

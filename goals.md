# Goals

Last updated: 2026-10-27 (level 70 sheet + Plague Chain belt). Reset after the first Bruks died; old goals are in git history.

## Open items (priority order)
1. **Resist gaps**: level 70 sheet shows cold 71 (-4) and lightning 61 (-14, lost with Gale Lock). Fire and poison capped. Planned fix: Smoke (Nef Lum, all res +30-50) in a 2os Normal chest, replacing Stealth. FCR would be 65 (still on 63), FHR 62 (Smoke 20 = Stealth 20). Needs the only Lum. Not done yet.
2. **Repair**: Tiara 12/25, Rite of Passage 10/12. Merc: Sigon's Wrap 14/24, Boneflesh 36/60, Insight Bill (72/100 earlier, current not seen).
3. **Level 70, still Nightmare**: NM cows (64) is the farm spot. Per-zone NM immunities are not in `data/`.
4. **Skill check**: confirm the cold skill at 13 is Cold Mastery. Blizzard 25 / Ice Blast 25 displayed (base 20 each), 0 points left. Teleport is not learned.
5. **Still unseen**: Bruks' second weapon slot (II), Stealth tooltip (stats inferred from the earlier export). Merc gloves tooltip, merc helm sockets (2), merc Bill durability.

## Done 2026-10-27
- Tiara + Dread Emblem swap done (both equipped). Gear tooltips for rings, gloves, belt, boots now seen.
- Ancients' Pledge made and equipped (replaced Swordback Hold).
- Merc life leech solved: 29% from helm, Boneflesh, Sigon's Wrap, Sigon's Sabot.
- FCR 65 (on 63 breakpoint), FHR 62 (on 60) confirmed.

## Stash notes (2026-10-27 03:54 export)
- Gone from stash and not reported: Hellplague, Jewel of Bliss, Dun Jewel of Carnage, Skull Cap of Dexterity, Rare Ring ilvl 64 (now Grim Hold, equipped), Normal Bill, Normal Spiked Shield (became Pledge), Boneflesh (on Ahsab), Tiara and Dread Emblem (equipped), Maiden Javelins, Wirt's Legs. Swordback Hold and Rare Buckler were not in the previous export either, so they are probably in inventory or sold.
- New in stash: Rare Ring Mail ilvl 59 (198% ED, +56 life, cold/light/fire res 18, poison 58, attacker takes 10), Rare Circlet, Superior Circlet, set pieces (Angelic Halo, Cathan's Seal, Hsarus' Iron Fist), Tempest orb, Rare Demonhide Boots ilvl 39, Normal Grim Shield 3os ilvl 49, 5 magic amulets (+3 lightning, +2 fire, +2 lightning, +1 sorc).
- Runes changed a lot (Nef 9 to 3, Eth 9 to 4, Ort 5 to 2, Ith 4 to 2, Thul 1 to 4, Tal 1 to 3, Sol 3 to 5, new Amn 2 and Shael 4). Pledge used Ral/Ort/Tal. The rest was not reported, probably cube/other use.

## Plans

- **Insight upgrade hunt (optional, Insight Bill already made)**: Ogre Axe (qlvl 60, Str 195, Dex 75, avg 108), later Colossus Voulge (qlvl 64, Str 210) or Thresher (qlvl 71, Str 152, Dex 118). Must be Normal with exactly 4 sockets. Ahsab is Str 158 / Dex 127: Dex is fine, Str is 37 short for Ogre Axe. NM cows area level 64 is above the Ogre Axe qlvl 60, but I have no drop rates.

- **Larzuk NM reward used (2026-10-27)** on an eth Partizan, ilvl 64, 5 sockets (61-135 dmg, req Str 103 / Dex 57, durability 80/130). 5os cannot take Insight. 5os polearm runewords in data: Obedience (Hel Ko Thul Eth Fal), Grief, Destruction, Doom, Zenith, Honor (Amn El Ith Tir Sol). Honor needs Amn 1, El 1, Ith 1, Tir 1, Sol 1 and the stash now has Amn 2, El 3, Ith 2, Tir 5, Sol 5: check `data/` for Honor's polearm validity and merc suitability before acting. Not decided.

## Stash
Lives in `stash.md` (generated from the newest PD2 Trader export by `scripts/import-stash.ps1`, refreshed by `/update`). Archived exports are in `stash/`. Re-export after any big change.

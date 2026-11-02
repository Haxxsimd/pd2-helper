# Goals

**Bruks (second) died 2026-11-02 at level 88, tier 1 maps, magic resistant Hierophants.** The open items below are for the dead character. See `handoffs/2026-11-02-bruks-2-dead.md` for what carries over to the next character.

Last updated: 2026-11-01 (level 87 panel, new gloves and boots, surplus resists). Reset after the first Bruks died; old goals are in git history.

## Open items (priority order)
1. **Resists capped with surplus** (level 87 panel, raw): fire 139, cold 119, lightning 105, poison 85 vs cap 75. Surplus: fire 64, cold 44, lightning 30, poison 10. Spend it on damage; poison is the tightest.
2. **FCR 116** (on 105, next 200) and **FHR 100** (past 86, next 142): both breakpoints hit. FBR 0 (Pledge, no Splendor).
3. **Candidates that use the surplus** (check the slot first): Skin of the Vipermagi for Smoke gives +1 all skills and FCR 30 but costs all res -29 (poison 56, 19 under cap), FHR 100 to 80 (86 lost). Splendor for Pledge gives +1 all skills, FCR 20, FBR 20, +10 energy but costs cold 43, other 48 each (lightning 57, poison 37 under cap).
4. **Merc**: FHR 41, 1 short of 42. Life leech fell from 29% to 8% after the gear rebuild (Boneflesh and Sigon's gone). Insight Ogre Axe is ethereal and cannot be repaired (65/100 on 10-27, current durability not in the API).
5. **Repair/durability**: not in the API. Check Tiara (12/25 on 10-27), Smoke charges (13/18 Weaken), merc gear.
6. **Not seen yet**: defense with Wyrmhide on, merc level. Seen at level 85: Blizzard 1906-2628, Wyrmhide and Plague Slippers tooltips.
7. **Endgame farming** (level 84, Hell cleared): candidates from `data/Zones.md` with zero cold-immune monster types at level 85: Mausoleum, Crypt, Stony Tomb 1, Maggot Lair 1-2, Swampy Pit 1-3, Ancient Tunnels, Sewers 2. See `handoffs/2026-10-27-hell-cleared-level77.md`.

## Changes since the 2026-10-31 handoff
- Level 84 to 85. Boots back to Carrion Trample (Wyrmhide); Plague Slippers in inventory. FCR 105 confirmed in game. The flat 50 Hell penalty inference was wrong.

## Changes since 2026-10-27 (API vs `character.md`)
- Level 77 to 84. Skills now Blizzard / Ice Blast / Ice Bolt / Cold Mastery all base 20, Teleport 1 and Lesser Hydra 1 added.
- Offhand: Ancients' Pledge replaced by Splendor (+1 all skills, FCR 20, FBR 20). Pledge's resists (cold 43, others 48) are gone.
- Ring 1: Grim Hold and Ring of the Apprentice replaced by a Nova rare ring (ilvl 81) and a corrupted rare ring (all res 12, replenish life 16).
- Boots: Rite of Passage replaced by corrupted rare Wyrmhide Boots.
- Gloves identified: corrupted rare Heavy Gloves.
- Right-hand switch empty, Visceratuant (+1 sorc skills) in the left-hand switch. Eagle Gyre is no longer on the character.
- Merc fully re-geared (Rattlecage, Infernostride, War Hat, Mithril Coil, Chain Gloves).

## Stash notes (2026-10-31 23:40 export, 114 changes vs the 09:05 import)
- Gone and not reported (check before assuming): Ancients' Pledge, Sigon's Guard / Sabot / Shelter / Wrap (one Wrap is back as a new entry), Rixot's Keen, Lum (1 to 0), 2 Rare Battle Staves, Quarterstaff, rare Field Plate / Mage Plate / Ring Mail and more.
- Added: a Spirit Crystal Sword runeword (spare, in stash), Vipermagi, Rattlecage, Visceratuant, Mage Slayer, Steelclash, Waterwalk, The Minotaur, Demon Limb, several sets (Cathan's, Haemosu's, Naj's Circlet, Sazabi's, Immortal King's Forge and more), Larzuk's Puzzlepiece.
- Runes now: El 4, Eld 4, Tir 7, Nef 1, Eth 6, Ith 6, Tal 6, Ral 2, Ort 6, Thul 1, Amn 4, Sol 1, Shael 3, Dol 2, Hel 2, Io 2, Ko 1, Fal 2, Pul 1, Um 1, Mal 1. Big drops: Ort 14 to 6, Nef 4 to 1, Thul 4 to 1, Lum 1 to 0; gems down a lot (flawless stacks halved or worse). The player is crafting or cubing; ask what was made.

## Older stash notes (2026-10-31 06:25 export, 184 items)
- Imported. Found in the stash: Ancients' Pledge, Rite of Passage, Grim Hold (rare ring ilvl 64), Dread Emblem (rare amulet, +2 cold), Boneflesh, Sigon's Wrap x2 / Sabot / Guard / Shelter, Tempest (unique Glowing Orb: +1 all skills, FCR 30, +144 mana, level 16 Energy Shield aura).
- Infernostride left the stash (now on Ahsab). Not found in the stash and not on the character: Ring of the Apprentice, Eagle Gyre, Ghoul Hood.
- Runes since 10-27: Ral 9 to 1, Shael 9 to 2, Thul 8 to 3, Sol 6 to 2, El 5 to 2, Amn 4 to 2, Hel 5 to 2, Eth 8 to 4 (Splendor used Eth + Lum); Ort 5 to 10, Io 1 to 3, Nef 3 to 4. Gems went up a lot.
- Magic Gold Maiden Javelins x60 and Rare Heavy Bolts x161 are stack items; ignore for sorc.

## Evaluated 2026-10-31 (no action needed unless noted)
- **Skin of the Vipermagi** (found, in inventory): +1 all skills, FCR 30, all res +21. Not a straight swap for Smoke: resists fall 29 each (cold to about 7). Worth it only if FCR and resist can be rebalanced elsewhere (surplus 30 FCR frees ring/belt slots).
- **Memory** (Lum Io Sol Eth): no longer makeable after the 23:40 export (Lum 0, Sol 1), and it still needs a 4os staff. +4 all skills, FCR 33, but two-handed (loses Splendor).
- **Duress** (Shael Um Thul): makeable, not an upgrade over Smoke (-35 on fire/lightning/poison, +20 FHR).
- Rejected: Tal Rasha's Lidless Eye (set piece, no +all skills), Loath Song (lightning orb), Glyph Visor (no FCR, Cruel Horn stays), eth Mancatcher (Ral+Amn socketed, no runeword fits), Skull Mangler (WW barb idea, not Bruks).
- Reference builds saved in `guides/` (Hiim Blizzard S14 and five more). Skull Collector + 6 cold facets is the aspirational weapon.

## Plans

- **Insight upgrade DONE 2026-10-27**: in an ethereal 4os Ogre Axe on Ahsab. Ethereal, cannot be repaired: plan a replacement base before it breaks (Colossus Voulge qlvl 64 Str 210, Thresher qlvl 71 Str 152 Dex 118; must be 4os with Normal quality, ethereal or not).
- **Larzuk NM reward used (2026-10-27)** on an eth Partizan, ilvl 64, 5 sockets (61-135 dmg, req Str 103 / Dex 57, durability 80/130). 5os cannot take Insight. 5os polearm runewords in data: Obedience (Hel Ko Thul Eth Fal), Grief, Destruction, Doom, Zenith, Honor (Amn El Ith Tir Sol). Check `data/` for Honor's polearm validity and merc suitability before acting. Not decided.

## Stash
Lives in `stash.md` (generated from the newest PD2 Trader export by `scripts/import-stash.ps1`, refreshed by `/update`). Archived exports are in `stash/`. Re-export after any big change.

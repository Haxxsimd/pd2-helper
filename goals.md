# Goals

Active character: **KalasKulan {LLM}, Barbarian level 68** (`character.md`). Bruks (second) died 2026-11-02; its goals and plans are in git (`git show ab490b9^:goals.md`) and `handoffs/2026-11-02-bruks-2-dead.md`.
Last updated: 2026-11-02.

## Open items (priority order)
0. **Spend 69 unspent skill points** (2H phys WW, budget half-IK; plan from the JuxtAPoser S14 video screenshots, read from blue skill levels so base points are approximate). Priority order:
   1. Whirlwind chain, 23 points (Whirlwind 20 + 3 combat-tree prerequisites at 1 each).
   2. Two-Hand Mastery 20 (about 40% splash).
   3. Battle Command chain, 23 points (Battle Command 20 + 3 Warcries prerequisites at 1 each, including Battle Orders for life and mana). This is 66 spent.
   4. Remaining 3: 1 each in Natural Resistance, Iron Skin, Combat Reflexes.
   5. Increased Speed last, as levels come in (walk/run speed only, no effect on Whirlwind).
   Check in-game: confirm icon-to-skill mapping by hover (one mastery showed 18 and Iron Skin looked unallocated in the video), then read the real Whirlwind and Battle Command levels. Video gear gives far more +skills than this character (about +26 vs about +4 on the Combat Skills tab), yet the player reports about 6.5k Whirlwind damage, the same as the video character, with lower skills.
1. **Resists:** cold 27 (-48), fire 60 (-15), lightning 59 (-16) in Nightmare. Poison 79 is fine. Fix with resist gear or charms before Hell.
2. **Complete the Immortal King set (4 of 6):** needs Stone Crusher (Str 225, level 76) and Soul Cage. Full set gives +3 Barbarian skills, +100% ED, +20% splash, +150 life, all res +50.
3. **Amulet slot:** Raven Wing gives +1 Necromancer skills (no use). **Seraph's Hymn** (+2 all skills, +80-120% damage to demons and undead, level 65) is in the stash. Compare before swapping: the Hymn has no leech, life or res, Raven Wing has 5% mana leech, +38 life, all res +12.
4. **Skull Mangler sockets:** 5 sockets, apparently empty, corrupted so they cannot be changed. Decide on gems, jewels or runes (check `data/` for PD2 values; not a runeword).
5. **Mana 186** and **life 1276**: Vit 255. Leech is 17% life, 14% mana. Stat plan from the video guide: enough Str/Dex for gear, about 40 points to Vit, rest Str.
6. **Mercenary** (Pratham): not seen. Guide recommends Act 2 Defiance with Templar's Might and Pride for HC.
7. **Unknown, ask the player:** hardcore or softcore (the player says HC ladder), difficulty target (levels 70-80 is the stated goal), Pratham's act and gear.
8. **Durability:** Storm Wrap 23/48, Skull Mangler is ethereal and cannot be repaired (99/120).

## Stash notes (stash.md is stale for the barb)
- No new export since 2026-10-31 22:40, so `stash.md` still lists items now worn by the barb: Skull Mangler (War Club rare 86), Storm Wrap (Field Plate rare 88), Raven Wing (amulet rare 81), Order Spiral (ring rare 81), Immortal King's Will, Forge, Detail, Pillar. Re-export from PD2 Trader to refresh.
- Items worn by Bruks at death (Spirit FCR 32 sword, Ancients' Pledge, Splendor, Lidless Eye, Tal Rasha's Fine-Spun Cloth, charms) are lost with the character.

## Stash notes (2026-10-31 23:40 export, 114 changes vs the 09:05 import)
- Gone and not reported (check before assuming): Ancients' Pledge, Sigon's Guard / Sabot / Shelter / Wrap (one Wrap is back as a new entry), Rixot's Keen, Lum (1 to 0), 2 Rare Battle Staves, Quarterstaff, rare Field Plate / Mage Plate / Ring Mail and more.
- Added: a Spirit Crystal Sword runeword (spare, in stash), Vipermagi, Rattlecage, Visceratuant, Mage Slayer, Steelclash, Waterwalk, The Minotaur, Demon Limb, several sets (Cathan's, Haemosu's, Naj's Circlet, Sazabi's, Immortal King's Forge and more), Larzuk's Puzzlepiece.
- Runes now: El 4, Eld 4, Tir 7, Nef 1, Eth 6, Ith 6, Tal 6, Ral 2, Ort 6, Thul 1, Amn 4, Sol 1, Shael 3, Dol 2, Hel 2, Io 2, Ko 1, Fal 2, Pul 1, Um 1, Mal 1. Big drops: Ort 14 to 6, Nef 4 to 1, Thul 4 to 1, Lum 1 to 0; gems down a lot (flawless stacks halved or worse). The player is crafting or cubing; ask what was made.

## Older stash notes (2026-10-31 06:25 export, 184 items)
- Imported. Found in the stash: Ancients' Pledge, Rite of Passage, Grim Hold (rare ring ilvl 64), Dread Emblem (rare amulet, +2 cold), Boneflesh, Sigon's Wrap x2 / Sabot / Guard / Shelter, Tempest (unique Glowing Orb: +1 all skills, FCR 30, +144 mana, level 16 Energy Shield aura).
- Infernostride left the stash (now on Ahsab). Not found in the stash and not on the character: Ring of the Apprentice, Eagle Gyre, Ghoul Hood.
- Runes since 10-27: Ral 9 to 1, Shael 9 to 2, Thul 8 to 3, Sol 6 to 2, El 5 to 2, Amn 4 to 2, Hel 5 to 2, Eth 8 to 4 (Splendor used Eth + Lum); Ort 5 to 10, Io 1 to 3, Nef 3 to 4. Gems went up a lot.
- Magic Gold Maiden Javelins x60 and Rare Heavy Bolts x161 are stack items; ignore for sorc.

(Bruks-era evaluations and plans, e.g. Memory, Duress, Insight/Ahsab, removed; see git history.)

## Stash
Lives in `stash.md` (generated from the newest PD2 Trader export by `scripts/import-stash.ps1`, refreshed by `/update`). Archived exports are in `stash/`. Re-export after any big change.

# Bruks — HC Ladder Blizzard Sorceress (second Bruks)

Account lampinen91. Replaces the first Bruks (HC ladder, level 65, Nightmare), which died. Full old state is in git history (commit e1ba1ea and earlier).
Last updated: 2026-10-27 (merc + gear screenshot). Sheet below is level 30; player reports level 56, NM cows. HC ladder.

## Stats
- Sheet (level 30): Str 45, Dex 32, Vit 120, Eng 50. Life 444, mana 213, defense 397, attack rating 167, stamina 303.
- Blizzard damage 209-291 on the sheet. XP 4,695,827, next level 5,493,363. Attack damage 13-30.
- FCR/FHR not visible at level 30. At level 25 (Spirit sword equipped): FCR 45 (37 breakpoint, next 63), FHR 62 (60 breakpoint, next 86). Recheck after the weapon question below.
- Inventory gold 130,571. Stash gold 676,979.
- Stat plan: Vit, plus Str only if gear needs it.

## Resists (Normal, as displayed at level 30)
| | Now | Cap |
|---|---|---|
| Fire | 54 | 75 |
| Cold | 46 | 75 |
| Lightning | 42 | 75 |
| Poison | 47 | 75 |

## Skills
- Last confirmed at level 24: Ice Blast 15, Ice Bolt 5, Frost Nova 1, Glacial Spike 1, Cold Enchant 1, Shiver Armor 1, Blizzard 1. Points since then (levels 25-30) not seen.
- Blizzard synergies: Ice Bolt +12%/lvl, Ice Blast +12%/lvl. New points go to Blizzard (to 20), Cold Mastery unlocked at 30.
- Frozen Orb rejected (synergies 4%/lvl vs Blizzard 12%+12%).
- Old build for reference: Blizzard 20, Cold Mastery 20, Ice Blast 16.

## Gear (as seen 2026-10-26, level 30)
| Slot | Item | Key stats |
|---|---|---|
| Weapon I | Spirit Crystal Sword (Tal Thul Ort Amn, made 10-26), sword shown in slot I on 2026-10-27 | 7% life leech, adds 1-50 lightning, 3-14 cold, poison dmg, FCR 25, FHR 25. The old blue orb is no longer in slot I |
| Weapon II / swap | not seen | |
| Offhand | Swordback Hold (unique Spiked Shield), confirmed on screenshot 2026-10-27 | 48% block, req Str 30 / lvl 15, +20% blocking, 50% open wounds, +8 OW dps, 46% ED, +10 def, attacker takes 30 |
| Body | Stealth (Hard Leather Armor, Tal Eth, 2os full) | def 25, req lvl 17, +20% FCR, +20% FHR, +10% FRW, +6 Dex, mana regen 20%, +15 stamina, poison res 30%, magic dmg taken -3 |
| Helm | Glyph Casque (rare Circlet) | def 69, req lvl 27, +1 sorceress skills, +91% ED, +39 life, fire res 11%, magic dmg taken -2 |
| Amulet | Angel's Amulet (magic) | req lvl 27, ilvl 64, +1 sorceress skills. Suffix line not visible in the screenshot (stash shows it as "of Health") |
| Ring | Angelic Halo (set ring) | req lvl 12, +20 life, replenish life +6 |
| Ring 2 | blue-stone ring | tooltip not seen |
| Gloves | leather gloves | tooltip not seen |
| Belt | metal-buckle belt | tooltip not seen |
| Boots | leather boots | tooltip not seen |

## Mercenary
Ahsab, Act 2 Desert Guard (screenshots 2026-10-27). Latest: life 975, resists fire 75 / cold 75 / lightning 73 / poison 73, level appears to be 50 (text partly hidden). Earlier screenshot: level 41, life 620, Str 126; player reports Str 156.
- Weapon: **Insight Bill** (Ral Tir Tal Sol, made 2026-10-27, ilvl 38, 4os full): two-hand 74-247, durability 72/100, Meditation aura lvl 17, 35% FCR, 226% ED, +9 min dmg, 193% AR, fire 5-30, poison 75/5s, 15% crit, +12 all attributes, +2 mana per kill, 23% MF, splash. Not ethereal, so it loses durability and needs repair.
- Other gear: purple helm, golden breast plate (changed since the first screenshot), greaves. Gloves and belt not seen in the latest shot. Item stats unknown.
- Life leech not confirmed. The old Bruks' Ahsab (level 59, Insight partizan) is dead state, see `handoffs/2026-10-24-old-bruks.md`.

## Breakpoints (Sorceress, verified against `data/Breakpoints.md`)
- FCR Normal Spells (Blizzard, Ice Blast, everything but CL/FO): 0 / 9 / 20 / 37 / 63 / 105 / 200
- FCR Slow Spells (Chain Lightning, Frozen Orb only): 0 / 7 / 15 / 23 / 35 / 52 / 78 / 117 / 194
- FHR: 0 / 5 / 9 / 14 / 20 / 30 / 42 / 60 / 86 / 142 / 280
- FBR: 0 / 7 / 15 / 27 / 48 / 86 / 200
- The earlier "48 FCR" target came from the Necro/Paladin table. Ignore it.

## Rules the player has corrected me on
- Runeword items (Stealth, Spirit) have every socket filled. Never suggest gems or sockets in them.
- Before suggesting a slot change, check what is in the slot and what is lost.
- Check breakpoints against the sorc table, not other classes.
- When comparing merc damage, account for merc level/stat changes, not only the weapon.
- PD2 data only, never vanilla D2.

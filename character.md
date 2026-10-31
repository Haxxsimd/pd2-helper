# Bruks — HC Ladder Blizzard Sorceress (second Bruks)

Account lampinen91. Replaces the first Bruks (HC ladder, level 65, Nightmare), which died. Older sheets (levels 70/71/77) and old gear are in git history (commit a1deca3 and earlier).
Last updated: 2026-10-31 (MF set noted at the end of the session) from the live PD2 API (`https://api.projectdiablo2.com/game/character/bruks`, public, no login), then level 85 and 86 and the in-game panel (player screenshots, 2026-11-01). HC ladder, alive.

## Data source
- `curl https://api.projectdiablo2.com/game/character/bruks` returns the full character, equipped items, inventory charms and mercenary as JSON. It has no defense, durability, resist totals or merc level; those are computed or unknown below.
- `attributes` in the API are **base** values (gear bonuses not included). Totals below are computed from the gear.

## Stats (in-game panel, level 86, 2026-11-01)
- **Level 86**, XP 1,248,312,468 (next level 1,248,718,217).
- Str 62, Dex 34, Vit 416, Eng 45 (Energy was 55 with Splendor's +10).
- Life 1101, mana 477, stamina 640, defense 535, attack rating 396.
- Blizzard damage **1744-2403** (was 1906-2628 with Splendor's +1 all skills).
- **Resists, Hell panel: fire 75, cold 75, lightning 75, poison 75. All at cap** (Ancients' Pledge).
- Gold on char 864,132.

## Skills (API base points; displayed = base + 2 all skills + 5 cold)
- Blizzard 20, Ice Blast 20, Ice Bolt 20, Cold Mastery 20 (all four displayed 27).
- Chilling Armor 4. One point each: Warmth, Cold Enchant, Static Field, Telekinesis, Frost Nova, Shiver Armor, **Teleport**, Glacial Spike, **Lesser Hydra**.
- Teleport and Lesser Hydra are new since the level 77 note ("Teleport not learned"). Frozen Orb not taken (rejected: synergies 4%/lvl vs Blizzard 12% + 12%).
- Blizzard synergies: Ice Bolt +12%/lvl, Ice Blast +12%/lvl.
- Blizzard damage 1906-2628 at level 85 (was 1591-2193 at 77).

## Gear (API 2026-10-31, boots updated 2026-10-31 at level 85; defense and durability are not in the API)
| Slot | Item | Key stats |
|---|---|---|
| Weapon I | **Spirit** Crystal Sword (Tal Thul Ort Amn, 4os full, ilvl 64, durability 27/40). **New sword made 2026-11-01** | +1 all skills, **FCR 32** (old sword 25), FHR 25, adds 1-50 lightning, 3-14 cold, 75 poison/5s, 7% life leech, +16 vit, +70 mana, **magic absorb 6**, splash, req -15% |
| Offhand | **Ancients' Pledge** Spiked Shield (Ral Ort Tal, 3os full, ilvl 24, 40/40). **Back on 2026-11-01, replaces Splendor** | 28% block, +50% ED, cold res 43, lightning/fire/poison res 48 each, attacker takes 4, 10% damage taken gained as mana. No skills, FCR or FBR. Splendor (+1 all skills, FCR 20, FBR 20, +10 energy) is off |
| Helm | **Cruel Horn** rare Tiara (ilvl 79) | +2 cold skills, FCR 10, 8% life leech, all res +17, phys dmg taken -8 |
| Amulet | **Glacial Amulet of Health** (corrupted, ilvl 64) | +3 cold skills, +2 mana per kill |
| Body | **Smoke** Splint Mail (Nef Lum, 2os full) | FHR 20, +75% ED, +280 def vs missile, +10 energy, all res +50, -1 light radius, level 6 Weaken (13/18 charges) |
| Gloves | rare Heavy Gloves (corrupted, ilvl 68) | 13% pierce (corrupted), +14% ED, +68% ED def, +3 mana per kill, +80% gold, 22% MF. No skills, FCR or res |
| Belt | **Plague Chain** rare Heavy Belt (ilvl 66) | 12% level 4 Nova when struck, FCR 20, FHR 17, +184% ED, fire res 22, poison res 11 |
| Boots | rare **Carrion Trample** Wyrmhide Boots (corrupted, ilvl 81, durability 12/12) | FRW 20, +58% ED def (corrupted), cold res 14, fire res 27, poison res 24, 12% MF, repairs 1 durability in 3s. **Re-equipped 2026-10-31, replacing Plague Slippers.** Plague Slippers (rare Chain Boots, corrupted, ilvl 24, 16/16) are in the inventory: cold 29, lightning 9, fire 41, poison length -25%, 10% level 3 Charged Bolt when struck, 9% MF |
| Ring 1 (left) | rare Ring (ilvl 81) | 10% level 3 Nova when struck, FCR 10, +75 AR, +7 Str, lightning res 30, cold/fire/poison res 3 |
| Ring 2 (right) | rare Ring (corrupted, ilvl 68, req lvl 59) | FCR 10, +94 AR, +6 Dex, +10 Vit (corrupted), replenish life 16, all res +12. **Replaces Grim Hold** and Ring of the Apprentice |
| Switch | **Visceratuant** Defender (corrupted unique, 0/1 sockets) in the left-hand switch slot | +1 sorc skills, FBR 30, 30% block, +9% lightning skill damage, +116% ED, attacker takes lightning 47. Right-hand switch slot is empty (Eagle Gyre is no longer on the character) |
- **Life leech from gear: 15%** (Tiara 8 + Spirit 7), confirmed by the panel. No mana leech.

### Charms (all in inventory, all count)
- Life: Small of Substinence +14, Grand of Substinence +32 / +32 / +30, Large of Substinence +25, Small Vita +18 (+9 AR). Total about **151**.
- Mana: Serpent's Grand +46, Serpent's Small +16, Snake's Small +12, Lizard's Large +4. Total 78.
- FHR: Jade Large +8, Lizard's Large +8, Small of Balance +5. Total **21**.
- Resists: Ruby Large fire 15, Crimson Small fire 5, Azure Small cold 5, Jade Large poison 11, Beryl Small poison 5 (also adds 7-12 cold damage).
- Other: Ruby Large +3 Dex, Small of Strength +2 Str, Small of Fortune 4% and Small of Good Luck 6% MF, Small of Inertia FRW 3.

## MF set (temporary, reported 2026-10-31)
- Player is MFing with **Gemmed Death Mask <3>** (3 sockets, 72% MF, ilvl 64, 13/20) instead of Cruel Horn. Cruel Horn (+2 cold, FCR 10, 8% leech, all res +17, phys -8) is back in the stash or inventory. Using the Mask drops FCR 105 to 95 (below the breakpoint) and costs +2 cold skills.
- Panel while in the MF set (level 85, XP 1,125,210,114): Dex 37, defense 592, life 1131, fire 75, cold 34, lightning 73, poison 22, Blizzard 1631-22xx. The weapon slot shows a different sword and the gloves look different, so other slots changed too. Full MF gear not reported. The Blizzard set above is the main set.

## Gear not re-reported (2026-11-01)
- Gloves, boots, rings and belt in the level 86 screenshots look different from the table below (grey plate gloves, tall gold boots). I did not read their tooltips; the rows below for those slots may be stale. Ask the player.
- FCR and FHR are not on the screenshots. Estimate if only the weapon and offhand changed from the 105 / 83 sheet: FCR 105 - 25 - 20 + 32 = **92** (below the 105 breakpoint, on the 63 row), FHR 83 (Spirit 25 unchanged), FBR 20 to 0. Unverified.

## Panel values (in-game, level 85)
- **FCR 105** = **on the Normal Spells breakpoint (105)**, next 200. Blizzard and Ice Blast use this row. My earlier computed 95 was 10 low (a source I did not count).
- **FHR 83**: Sorceress row, on 60, **next 86 (3 short)**.
- **FBR 20**: on 15, next 27.
- **Run/walk 23** with Wyrmhide (20) + charm (3). The panel read 3 with Slippers on. No "cannot be frozen" since Rite of Passage left.
- **Resists, Hell panel** (read with Plague Slippers on): fire 95 raw (capped 75), cold 51, lightning 48, poison 39. Curse 0.
- **Expected with Carrion Trample** (computed from the item difference, not re-read): fire 81 raw (capped 75), cold **36 (39 under the cap)**, lightning **39 (36 under)**, poison **63**. Poison length goes from 175% to about 200% (the Slippers' -25% is gone).
- The Hell penalty of 50 I inferred from the level 77 sheet was wrong. Raw gear + charms predicted lightning 59 and poison 83, the panel read 48 and 39, so the penalty is not a flat 50 or my gear sum has a gap. Use the panel, not the sum.

## Mercenary
Ahsab, Act 2 Desert Guard. Merc level is not in the API (77 on 2026-10-27; API XP field 66,143,038). Gear rebuilt since 10-27: Boneflesh, the Sigon's pieces and the Ghoul Hood are gone.
- Weapon: **Insight** Ogre Axe (Ral Tir Tal Sol, 4os full, **ethereal**, ilvl 65): Meditation 12, 35% FCR, +9 min dmg, +237% ED, 211% AR, fire 5-30, poison 75/5s, 16% crit, +12 all attributes, +2 mana per kill, 23% MF, splash. Durability not in the API (65/100 on 10-27, cannot be repaired).
- Helm: rare **War Hat** (ilvl 84): FHR 17, 12% AR, 5% life leech, 11% deadly strike, +167% ED, 9% MF, +5 light radius.
- Body: **Rattlecage** Gothic Plate (unique): +79% ED, +143 AR, 25% crushing blow, hit causes monster to flee, +200 def.
- Belt: rare **Mithril Coil** (ilvl 88): FHR 24, +61% ED, +14 Str, +31 life, cold res 30, lightning res 19.
- Gloves: rare **Chain Gloves** (ilvl 67): 10% IAS, +45% ED, +99 AR, 3% life leech, poison length -25%.
- Boots: **Infernostride** Demonhide Boots (unique): 18% level 16 Blaze when struck, FRW 30, adds 24-66 fire, +136% ED, +5 max fire res, fire res 30, 49% gold.
- **Merc FHR 41** (War Hat 17 + Mithril Coil 24). Desert Guard row: on 30, **next 42 (1 short)**.
- **Merc life leech from gear: 8%** (War Hat 5 + Gloves 3), down from 29%. Insight has none.
- Old Bruks' Ahsab (level 59, Insight partizan) is dead state, see `handoffs/2026-10-24-old-bruks.md`.

## Breakpoints (Sorceress, verified against `data/Breakpoints.md`)
- FCR Normal Spells (Blizzard, Ice Blast, everything but CL/FO): 0 / 9 / 20 / 37 / 63 / 105 / 200
- FCR Slow Spells (Chain Lightning, Frozen Orb only): 0 / 7 / 15 / 23 / 35 / 52 / 78 / 117 / 194
- FHR (Sorceress and Desert Guard rows are identical): 0 / 5 / 9 / 14 / 20 / 30 / 42 / 60 / 86 / 142 / 280
- FBR: 0 / 7 / 15 / 27 / 48 / 86 / 200
- The earlier "48 FCR" target came from the Necro/Paladin table. Ignore it.

## Rules the player has corrected me on
- Runeword items (Spirit, Splendor, Smoke, Insight) have every socket filled. Never suggest gems or sockets in them.
- Before suggesting a slot change, check what is in the slot and what is lost.
- Check breakpoints against the sorc table, not other classes.
- When comparing merc damage, account for merc level/stat changes, not only the weapon.
- Check the socket table by ilvl before stating a base's max sockets.
- PD2 data only, never vanilla D2.

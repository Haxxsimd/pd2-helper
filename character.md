# Bruks — HC Ladder Blizzard Sorceress (second Bruks) — **DEAD (2026-11-02, level 88)**

**Died 2026-11-02 at level 88 doing tier 1 maps, killed by magic resistant Hierophants** (player report; API `is_dead: true`, level 88, XP 1,363,934,878). Everything below is the last live state (level 87 panel) and is history. Equipped gear, charms and the character's inventory are assumed lost with the character; the shared stash is not. Merc Ahsab's status is not known.

Account lampinen91. Replaces the first Bruks (HC ladder, level 65, Nightmare), which died. Older sheets (levels 70/71/77) and old gear are in git history (commit a1deca3 and earlier).
Last updated: 2026-10-31 (MF set noted at the end of the session) from the live PD2 API (`https://api.projectdiablo2.com/game/character/bruks`, public, no login), then level 85 and 86 and the in-game panel (player screenshots, 2026-11-01). HC ladder, alive.

## Data source
- `curl https://api.projectdiablo2.com/game/character/bruks` returns the full character, equipped items, inventory charms and mercenary as JSON. It has no defense, durability, resist totals or merc level; those are computed or unknown below.
- `attributes` in the API are **base** values (gear bonuses not included). Totals below are computed from the gear.

## Stats (in-game panel, level 87, 2026-11-01)
- **Level 87**, XP 1.27% into the level. Stash gold 7,331,534.
- Resists (Hell panel, raw sums over the 75 cap): **fire 139, cold 119, lightning 105, poison 85**. All four capped. Surplus over cap: fire 64, cold 44, lightning 30, poison 10. Poison length 200%.
- **FCR 116** (on the 105 breakpoint, next 200), **FHR 100** (past 86, next 142), FBR 0, run/walk 36, IAS 0.
- Life leech 15, mana leech 0, HP/MP per kill 4 / 2, magic absorb 6, physical reduction 8, attacker takes 4. Crushing blow 6.
- Elemental mastery cold 60%, cold pierce 30%. Added cold 4-22, lightning 1-50, poison 177 over 7s. Attack rating 396, base defense 282.
- MF 73, gold find 309.
- Str 62, Dex 34, Vit 416, Eng 45, life 1101, mana 477 (level 86 panel, not re-read at 87). Blizzard 1744-2403 at level 86.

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
| Gloves | **Bramble Hand** rare Gauntlets (corrupted, ilvl 81, 24/24). **New 2026-11-01** | FCR 20, +68 AR, 6% crushing blow, cold res 28, +67% gold, 13% MF, repairs 1 durability in 20s |
| Belt | **Plague Chain** rare Heavy Belt (ilvl 66) | 12% level 4 Nova when struck, FCR 20, FHR 17, +184% ED, fire res 22, poison res 11 |
| Boots | **Ghoul Stalker** rare Heavy Boots (corrupted, ilvl 81, 10/14). **New 2026-11-01** | FRW 30, +178% ED def, 83% slower stamina drain, cold res 23, fire res 39, +93% gold, 23% MF |
| Ring 1 (left) | rare Ring (ilvl 81) | 10% level 3 Nova when struck, FCR 10, +75 AR, +7 Str, lightning res 30, cold/fire/poison res 3 |
| Ring 2 (right) | rare Ring (corrupted, ilvl 68, req lvl 59) | FCR 10, +94 AR, +6 Dex, +10 Vit (corrupted), replenish life 16, all res +12. **Replaces Grim Hold** and Ring of the Apprentice |
| Switch (weapon II) | Right hand: **Tal Rasha's Lidless Eye** Swirling Crystal (set piece, 1 of 5 worn, no set bonus). Left hand: **Splendor** Kite Shield (Eth Lum, 2os full, from API 2026-11-01) | Lidless Eye: FCR 30, +2-3 Cold/Lightning/Fire Mastery, +10 energy, +57 life, +77 mana (values from `data/Sets.md`). Splendor: +1 all skills, FCR 20, FBR 20, +93% ED, +10 energy, mana regen 20%, +17% max durability. Visceratuant is no longer in the switch slot |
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

## Gear note (2026-11-01)
- Gloves and boots read from tooltips. Belt, rings, amulet and body armor were not re-read; the rows still show 2026-10-31 values. FCR 116 does not add up from the rows I have (Spirit 32 + belt 20 + Tiara 10 + two rings 20 + gloves 20 = 102), so one of those slots differs. Trust the panel.

## Older panel notes (level 85, superseded by the level 87 panel above)
- The Hell penalty of 50 I inferred from the level 77 sheet was wrong. Use the panel, not a gear sum.
- Wyrmhide and Plague Slippers are no longer worn; Ghoul Stalker boots are.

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

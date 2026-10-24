# Handoff: Bruks (PD2 Blizzard Sorc), 2026-10-24 (updated same day: amulet + breakpoint correction)

## Character
- Bruks, Blizzard Sorceress, hardcore ladder, account lampinen91. Level 59, Nightmare. 0 deaths, ~8h36m played.
- Goal: survive Nightmare, then MF farming in Hell.
- Sheet: Str 48, Dex 43, Vit 295, En 42, life 858 (with Ghoul Clasp), mana 295.
- Resists (NM, as displayed): FR 75, CR 49 before belt; ~62 with Ghoul Clasp (13 short of 75), LR 75 (+16 over cap from amulet, useful in Hell), PR 75. Other over-cap amounts unknown.
- 0 skill and stat points unspent.
- Act boss kills (all difficulties): Andariel 8, Duriel 0, Mephisto 10, Diablo 1, Baal 2.

## Merc: Ahsab (Act 2, level 59)
- Aura: Blessed Aim (user believes; attack rating aura, offensive type). No help vs cold immunes beyond his physical damage.
- Life 1030, Str 188, Dex 135, damage 688-1319, defense 958. Resists all 75 (capped, NM).
- Weapon: Insight partizan (Ral Tir Tal Sol): Meditation aura lvl 14, 35% FCR, 202% ED, 22% crit strike, +13 all attributes, +2 mana per kill, 23% MF.
- Helm: The Face of Horror mask: +20 Str, all res +17, 50% hit causes flee, +50% dmg to undead, +25 def.
- Armor: Cruel Mantle rare Breast Plate: +19 Energy, all res +10, 24% ED.
- Gloves: Imp Fist rare gauntlets: +98 AR, 6% deadly strike, +2 Str, 6% light res, half freeze duration, 22% MF.
- Boots: Tearhaunch greaves: all res +10, +20% FRW, +8 Str, +7 Dex, 80% ED.
- Missing on merc: life leech. Main upgrade target before Hell (e.g. leech helm).
- Option later: a Might merc (more damage vs cold immunes) instead of Blessed Aim. Not urgent.

## Skills (hard points; gear now adds +2 all skills and +3 cold skills from amulet)
- Blizzard 20 hard (maxed), Cold Mastery 20 hard, Ice Blast 16 hard, Ice Bolt / Frost Nova / Shiver Armor / Glacial Spike / prereqs 1 hard each. Teleport learned.
- Total 64 points = 58 levels + 6 quest points (Normal + NM skill quests).
- The respec went Cold Mastery-heavy instead of synergy-heavy (est. about half the damage of a synergy split). Redo only if a free respec exists (Token of Absolution).
- The old planned split listing "Blizzard 36" is invalid (hard cap 20).
- Future level-up skill points: Ice Blast to 20 hard, then the next Blizzard synergy (check Blizzard tooltip in-game for PD2 synergies).
- Frozen Orb rejected: synergies only 4%/lvl vs Blizzard 12%+12%.
- Stats: future points to Vit; Str 48 is enough for gear.

## Gear (Bruks)
- Weapon: Spirit broad sword (+1 skills, 26% FCR, 25% FHR). Shield: Ancients' Pledge kite shield (43% cold). Both runewords, sockets full.
- Chest: Stealth (20% FCR/FHR).
- Helm: Lore circlet (+1 all skills) vs 48% MF helm (stats unknown). Rule: Lore for progression, MF helm for safe farming only.
- Amulet: Glacial Amulet, corrupted (2026-10-24): +3 cold skills (sorc only), +16% lightning res, req lvl 46. Equipped. Corrupted = cannot be modified further.
- Belt: Ghoul Clasp rare sash: +84 life, +15 Str, cold res +13%, +2% max cold res, +29 def, 78% extra gold. Equipped.
- Ring: user says a new ring is now usable (likely the blue-stone ring in inventory). Stats not yet seen.
- Stash: see the stash export JSON (pd2-stash-lampinen91-*.json) in stash/ for the full list.

## Stash notes (from export 2026-10-24)
- Smoke possible: Nef + Lum in stash, 2-socket Ghost Armor in stash. +50 all res but would replace Stealth (lose 20 FCR, drop to 20 FCR breakpoint). Not decided yet. Verify PD2 Smoke stats first.
- Sigon's Sabot (40% cold res, 20% FRW) in stash, but Greaves Str requirement likely too high for Str 48. Check in-game.

## Breakpoints (verified from PD2 wiki via search, 2026-10-24)
- Sorc FCR, normal spells (Blizzard, Ice Blast etc.): 0/9/20/37/63/105/200. Slow spells (Chain Lightning, Frozen Orb only): 0/7/15/23/35/52/78/117/194.
- Sorc FHR: 0/5/9/14/20/30/42/60/86/142/280.
- Sorc FBR: 0/7/15/27/48/86/200.
- The earlier "48 FCR" target was wrong (Necro/Paladin table). Ignore it.
- Current (before new ring): FCR 46 = 37 breakpoint (10 frames), next 63 (+17). FHR 45 = 42 breakpoint, next 60 (+15).

## Open items
1. Fix cold resist (~+13 after belt). Options: Smoke, rings with cold or all res, small charms with cold res, rare boots/gloves with res. Keep Ancients' Pledge.
2. FCR: +17 needed for 63. Path: 2x 10% FCR rings, or ring + gloves/charms. Check new ring tooltip.
3. Mana: handled mostly by merc's Insight (Meditation). Low priority.
4. Cold immunes: merc physical damage only for now; plan farm zones accordingly.
5. Merc life leech before Hell.
6. Wiki may block automated fetching; WebSearch snippets of wiki.projectdiablo2.com work. User can also save pages as .html.
7. Still need: tooltips for the new ring, current rings, gloves, boots, helm.

## Rules for Claude (learned from corrections)
- Runeword items (Spirit, Stealth, Ancients' Pledge, Insight, Lore) have every socket filled by runes. Never suggest putting gems in them or adding sockets.
- Before suggesting a change to a slot, check what currently occupies it and what would be lost.
- Verify breakpoints against the sorc table, not other classes.
- PD2 data only, never vanilla D2 assumptions.

## Preferences
- Direct, short answers. Keep conversations short; write a handoff .md when one gets long, then continue in a new session.

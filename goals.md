# Goals

Last updated: 2026-10-24.

## Open items (priority order)
1. **Cold resist**: 13 short of 75 in NM. Options: Smoke, rings with cold or all res, small charms with cold res, rare boots/gloves with res. Keep Ancients' Pledge.
2. **FCR**: +17 needed for the 63 breakpoint. Path: 2x 10% FCR rings, or ring + gloves/charms. Check the new ring tooltip first.
3. **Merc life leech** before Hell.
4. **Cold immunes**: merc deals physical damage only for now. Plan farm zones accordingly.
5. Mana: mostly handled by the merc's Insight (Meditation). Low priority.
6. **Still need tooltips for**: new ring, current rings, gloves, boots, helm.

## Upgrade decisions pending
### Smoke (Nef + Lum in a 2os chest)
Stash has Nef, Lum and a 2os Ghost Armor (ilvl 43). PD2 Smoke (`data/RWChests.md`, After): +20% FHR, +75% ED, +280 def vs missile, +10 Energy, **All Res +[30-50]**, -1 light radius, level 6 Weaken (18 charges).
- Gain: +30-50 all res (fixes the 13 cold gap, plus fire/poison headroom), +10 Energy.
- Loss: replaces Stealth, so **-20% FCR** (46 -> 26, falls from the 37 breakpoint to the 20 breakpoint, 10 -> 11 frames) and -10% FRW.
- FHR unchanged (Smoke and Stealth both give 20%), stays at 45 (42 breakpoint).
- Net: trades the FCR breakpoint for resists. Not decided. The roll on all res is variable.

### Sigon's Sabot (stash)
Cold res 40%, 20% FRW. Greaves Str requirement is probably too high for Str 48. Check in-game.

### Options if FCR matters more
Keep Stealth and solve cold res with rings/charms/boots instead.

## Stash
Source: `pd2-stash-lampinen91-2026-10-24.json` / `(1).csv`, account lampinen91 (confirmed as Bruks).
The handoff mentions a `stash/` folder; the exports are in the project root.

### Runes and gems
- Runes: El 1, Eld 1, Tir 2, Nef 5, Eth 5, Ith 1, Tal 3, Ral 4, Ort 6, Thul 5, Amn 2, Sol 2, Dol 2, Hel 1, Lum 1
- Gems: Flawless Diamond 4, Amethyst 8, Sapphire 5, Emerald 8, Ruby 5, Skull 1; Perfect Topaz 1, Diamond 2, Sapphire 1

### Caster-relevant items
- Arcanna's set: Flesh (Light Plate, 10% FCR), Deathwand (War Staff, +1 Sorc skills, 10% FCR)
- Jared's Stone (orb): +2 Ice Bolt, +3 Shiver Armor, +2 Blizzard, +20 Life
- Swirling Crystal (superior orb, 3os): +3 Fire Bolt, +1 Telekinesis, +33 Life
- Sigon's set: Gage, Wrap x2, Sabot. Angelic Halo ring
- Mnemonic Circlet of Sorcery (magic, +15 Energy)
- Rare Buckler: +75 Life, 14% PDR, 16% fire/poison res
- Rare Light Belt: 17% FHR, 27% light res, 19% fire res
- Rare Full Helm: All Res +14%
- Rare Demonhide Boots: 10% FRW, 16% MF

### Runeword bases (unsocketed or open)
- 3os: Serpentskin Armor, Light Plate (ilvl 37), Death Mask (ilvl 65), Matriarchal Bow
- 2os: Ghost Armor (ilvl 43), Grand Scepter, Club, Circlet
- 4os: Akaran Targe (ilvl 42, All Res +10%), Long Bow, Ogre Axe, Bill
- 0os: Ghost Armor (ilvl 35), Lance (eth)

### Not for a sorc
Javelins, claws, daggers, Rogue's Bow, Swiftwind Needle, Culwen's Point, Swordback Hold, Hotspur, Cathan's Mesh, Hsarus' Iron Heel. Full list in the CSV.

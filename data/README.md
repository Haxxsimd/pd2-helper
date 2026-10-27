# PD2 reference data

Converted from https://wiki.projectdiablo2.com (fetched 2026-10-24) with `scripts/html2md.ps1`. Raw HTML is in `../raw/`. Each file starts with a `<!-- source -->` link.

| Need | File |
|---|---|
| Breakpoints (FCR, FHR, FBR, IAS, FRW, all classes + mercs) | `Breakpoints.md` |
| Runewords (all) | `Runewords.md` |
| Runewords by slot | `RWHelms.md` `RWChests.md` `RWShields.md` `RWWeapons.md` `RWQuivers.md` `Staff_Runewords.md` `Orb_Runewords.md` |
| Act 2 merc runewords | `Act_2_Mercenary_Runewords.md` |
| Runes | `Rune.md` |
| Cube recipes (incl. socketing/upgrades) | `Cube_recipes.md` |
| Crafting | `Crafting.md` |
| Corruptions | `Corruption.md` |
| Uniques | `All_Unique_Non_Weapons.md` `All_Unique_Weapons.md` |
| Sets | `Sets.md` `Item_Sets.md` |
| Bases | `Item_Bases.md` |
| Charms | `Charms.md` |
| Sorc skills | `All_Sorceress_Skills.md` `Cold_Spells.md` |
| Mercs (hirelings + skills) | `Hirelings.md` `Mercenary_Skills.md` |
| Areas, area levels, monster levels | `Zones.md` `Maps.md` `Monsters.md` |
| Game mechanics (resists, curse res, etc.) | `Game_Mechanics.md` |
| Loot filter syntax | `Filters.md` `Filter_Info.md` |

## Known gaps and quirks
- `Item_Bases.md` has two socket tables. The one with single numbers (e.g. Partizan 4) is the old max. The one with 3/4/5 splits is max by ilvl (1-25 / 26-40 / 41+). Larzuk and recipes use the by-ilvl table. Read that one.
- The runeword pages show **Before / After** columns (changes vs. the older version). Use **After**.
- Page tables are flattened: nested tables, rowspans and icons can lose structure. If a table looks wrong, check the `raw/` HTML or the wiki source link.
- Table-of-contents bullets from the wiki are left in at the top of each file.
- Farming spots with immunities are not on one wiki page. Use `Zones.md` (area levels), `Monsters.md` (monster immunities) and `Maps.md`. `/farm` combines them and says so when a field is missing.
- Pages not fetched: guides, patch notes, other classes' skill trees. Add by saving the wiki page into `raw/` and running the script.

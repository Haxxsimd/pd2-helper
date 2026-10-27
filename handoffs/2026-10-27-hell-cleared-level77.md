# Handoff 2026-10-27: Bruks level 77, Hell cleared, Baal killed

Paste this whole file into a new Claude desktop app chat. It is self-contained. The desktop app cannot read the project folder, so ask me for data you need and say when you don't know something.

## Rules for the assistant
- Project Diablo 2 only. Never assume vanilla D2 values. If a fact is not here, say you don't know.
- Direct, short, honest. Verdict first, then the reason. Numbers over adjectives. No hardcore-risk lectures unless asked.
- Runeword items have every socket filled (Spirit, Smoke, Ancients' Pledge, Insight). Never suggest gems, runes or re-socketing for them.
- Before suggesting a slot change, say what is in that slot and what is lost next to what is gained.
- Sorceress breakpoints only. Chain Lightning and Frozen Orb use Slow Spells FCR, every other spell (Blizzard included) uses Normal Spells. FHR uses the Sorceress row. Merc breakpoints use the merc's own row.
- Max sockets depend on ilvl. Check the table before stating a base's limit.
- Immunities: only "reduce" effects break them. Pierce effects (including my 21% cold pierce) do not.

## Current state
Bruks, HC ladder Blizzard Sorceress, account lampinen91. **Player says: level 77, Hell cleared, Baal killed.** No screenshots at 77. The last verified sheet is level 71 (Nightmare, Rogue Encampment):
- Str 53, Dex 36, Vit 335, Eng 45. Life 850, mana 443, defense 532, AR 225.
- **Blizzard damage 1420-1950.** Cold mastery 42%, cold pierce 21%. Life leech 15, mana leech 5, MF 30.
- Resists (cap 75): fire 165, cold 120, lightning 129, poison 138. All capped with big buffers.
- **FCR 65** (on 63, next 105). **FHR 70** (on 60, next 86; Spirit 25 + Smoke 20 + belt 17 = 62, so +8 is unexplained, probably the new gloves). Run/walk 20.
- Skills (level 59 reading, unconfirmed since): Blizzard 25, Ice Blast 25, Ice Bolt 12 displayed (+5 cold from gear then, +6 now with the Glacial Amulet). Teleport not learned. Stat plan: all points to Vit.
- At level 77 everything above is stale except the gear list. Ask for a fresh sheet before judging resists or breakpoints.

## Gear (as of level 71)
- Weapon I: **Spirit** Crystal Sword (+1 all skills, FCR 25, FHR 25, 7% life leech, +15 vit, +68 mana).
- Weapon II: **Eagle Gyre** rare Glowing Orb (+2 Ice Bolt, +2 fire skills, FCR 20, +16 Energy, +15 Dex, cold res 20), with an unseen round red shield. Spirit stays: +1 all skills and FHR 25 beat +2 Ice Bolt alone.
- Offhand: **Ancients' Pledge** (cold 43 / light, fire, poison 48 res, 28% block).
- Body: **Smoke** Splint Mail (Nef Lum, all res +50 max roll, FHR 20, +75% ED, +10 Energy, def 147). Replaced Stealth.
- Helm: **Cruel Horn** rare Tiara (+2 cold skills, FCR 10, 8% life leech, all res 17). Durability was 12/25.
- Amulet: **Glacial Amulet** (corrupted, +3 cold skills, +2 mana per kill). Replaced Dread Emblem, which is in the stash.
- Rings: Grim Hold (rare, corrupted) and Ring of the Apprentice (FCR 10).
- Gloves: new golden gloves, tooltip not seen (Beast Hold before).
- Belt: **Plague Chain** rare (FCR 20, FHR 17, +184% ED, 12% level 4 Nova when struck, fire res 22). Replaced Gale Lock.
- Boots: Rite of Passage (Disciple set, eth, FRW 30, cannot be frozen). Durability was 10/12.

## Mercenary
Ahsab, Act 2 Desert Guard, level 59 when last seen (life 1050, Str 158, Dex 127, all resists 75). Weapon: Insight Bill (Ral Tir Tal Sol, two-hand 74-247, Meditation 17). Gear life leech 29% (Ghoul Hood, Boneflesh, Sigon's Wrap, Sigon's Sabot). Current level and gear not seen. Durability was low: Sigon's Wrap 14/24, Boneflesh 36/60, Sabot 20/24, Bill unknown.

## Where to go now (my analysis, from `data/Zones.md`)
- **Corrupted zones are live.** Baal is dead in Hell, so Hell games get corrupted zones: monster level 85, more Worldstone Shards and Tier 1 maps, more density (cows unchanged). They rotate every 15 minutes, are the same for everyone, and you must make a new game to get the next one. Tracker: pd2.tools/tools/corrupted-zone-tracker.
- **Level 85 zones with no cold-immune monster types** (best for Blizzard): Mausoleum (85), Crypt (83), Stony Tomb 1 (85), Maggot Lair 1-2 (84), Swampy Pit 1-3 (85), Ancient Tunnels (85), Sewers 2 (85). Mausoleum and Crypt corrupt together with Burial Grounds. Their lightning immunes do not matter to a cold build.
- **Avoid for now:** Worldstone Keep 1 (5 cold-immune types), Drifter Cavern (6), Infernal Pit (4), Throne (3 + 1), Matron's Den and Furnace of Pain (3 each). Per-monster immunities are in the Amazon Basin charts, not in `data/`.
- **Maps:** Tier 1 is zone level 87, Tier 2 is 88, Tier 3 is 89, Tier 4 dungeons are 92 (group content). Per-map monster resists are in `data/Maps.md`. Check a map's cold-immune list before running it.
- **Hell resist penalty:** not in `data/`. The resist buffers above the cap are what protects me.
- The Hell cows (level 81) have 65 cold res, not immune. I did not check the Hell cow density.

## Stash (export 2026-10-27 17:52, hardcore ladder, 121 items)
Runes: El 5, Eld 2, Tir 7, Nef 2, Eth 8, Ith 2, Tal 5, Ral 7, Ort 5, Thul 8, Amn 4, Sol 5, Shael 7, Dol 2, Hel 5, Io 1, Lem 1, Mal 1. No Lum, no Fal (the player thought they found Fal and Lum; they may be in inventory). Gems: Flawless Topaz 15, Diamond 21, Amethyst 13, Sapphire 10, Emerald 21, Ruby 16, Skull 16. Useful: Normal Ogre Axe ilvl 64 (unsocketed), 5-socket eth Partizan (cannot take Insight; Honor needs Amn El Ith Tir Sol, all owned), Rare Amulet +2 cold (Dread Emblem), Rare Ring Mail ilvl 59, Hwanin's Blessing, Infernostride, second Rite of Passage. The export was taken at level 71, so it is stale.

## Open questions
- Fresh sheet at level 77: stats, resists, FCR/FHR, skill points spent, Blizzard damage.
- Gear changes since 71, and the gloves tooltip. Ahsab's level and gear.
- What is on the Eagle Gyre set's offhand.
- Repairs: Tiara, boots, and all of Ahsab's gear.
- Whether to chase a 4-socket Normal Ogre Axe for Insight (Ahsab is 37 Str short at 158, may differ now).

## Next 3 actions
1. Send the level 77 character sheet and resist panel, and re-export the stash.
2. Repair gear on Bruks and Ahsab, then start in Mausoleum or Crypt (or whichever of the cold-clean zones is corrupted).
3. Test one Tier 1 map once shards drop, checking its cold-immune list in `data/Maps.md` first.

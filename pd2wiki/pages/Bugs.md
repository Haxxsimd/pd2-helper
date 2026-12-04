# Bugs

Source: https://wiki.projectdiablo2.com/wiki/Bugs

|  |
| --- |
| *This article is marked as a stub, meaning it is incomplete or out of date. You can help Project Diablo 2 Wiki by adding missing information, or updating it.*  *Reason: Many old bugs listed here are (probably) fixed; in general if it isn't marked "S11" don't assume it still is a bug* |

This page lists errors, unintended behavior, and glitches found in PD2. Some major vanilla bugs are also listed. Also see: #known-bugs discord channel

For help with crashes or other game issues, see the Support FAQ or the #tech-support discord channel.

## Non-Vanilla

*Bugs introduced in PD2 due to new features*

**General Bugs:**

* Flawless gems can only be promoted to perfect gems while in their *stacked* form. This should no longer apply as of Season 14 with the unification of the stacked forms.
* In some cases, having two equipment items of the same type within the cube when using a recipe which only requires one, one of those items may be destroyed.
* When attempting to connect while too many players are active, players may be presented with a dialogue box showing their position in a queue. This is misleading since the queue system is not used - players will need to connect manually instead. This may take several attempts, especially if the server they've selected is at its limit and others are also trying to join it. If other servers are acceptable, try using one of them temporarily instead.
* Certain corruptions may not show their red dot indicator. Especially with half freeze duration, all attributes, and minimum damage when the item already has maximum damage or vice versa.
* (S11) Occasionally, some parts of the Demon Road Map cannot be walked/ran through and line of sight skills cannot be cast through them.
* (S11) Diablo Clone Nova can go through pillars.

**Bugs for Specific Skills or Equipment:**

* Revives' own summon/sentry abilities (e.g. hydras cast by revived council members) don't grant player experience or quest progress if they kill enemies. Similar with Assassin Shadows' using trap skills.
* Similarly Tornado does not grant quest credit in some circumstances, primarily with Baal.
* Being in Whirlwind (Blade Dance) animation when leveling up on assassin or barbarian locks up your animation when using certain buffs like Burst of Speed or Energy Shield.
* Hydras spawned from the Dragon runeword (chest) are only staying up for ~1 second before despawning if trigged by whirlwind.
* Fire Resist aura from Flickering Flame on merc reduces max res back to 75 on paladin.
* Heart of the Wolverine (from Wisp Projector) despawns when you level up.
* Some items in the Immortal King set have their set bonuses displayed in blue (like normal attributes) rather than in green.
* Adding jewels with maximum damage to an item that already has maximum damage may show the quantity in the added maximum damage affix incorrectly, but the weapon's shown and applied total damage will incorporate both sources of maximum damage properly.
* (S11) Ethereal versions of Immortal King's Stone Crusher may display the incorrect damage (missing the set bonus) depending on the order of the set items being equipped. In Season 14, the item normally cannot spawn as ethereal and is indestructible so this should no longer apply.
* (S11) The Conviction debuff can apply to the Player/Mercenary even if the source is dead.

**BH-Related Bugs:**

* Attribute ranges on tooltips are sometimes incorrect
  + When multiple sources add the same attribute, only a single source's attribute range is shown rather than a combined range. Examples:
    - The 50% Damage to Undead automod for blunt weapons isn't included in the attribute's range.
    - Crafted items will display the standard attribute range (e.g. rolled affixes) without taking into account the attribute range from predetermined affixes.
    - When a runeword adds the same attribute as one of its runes, the attribute range doesn't include values from the rune. Example: Chains of Honor shows [35-45] all res in-game but is actually [50-60] since Um adds +15

    :   List of attribute sources: prefixes, suffixes, automods, superior affixes, predetermined crafting affixes, corruptions, socketed gems/runes/jewels, pointmods
  + When an item has a "hybrid" affix with multiple attributes, each attribute range is still treated separately which can result in inaccurate/ambiguous comparisons. Example:
    - A Fine Small Charm adds +[1-3] damage & +[10-20] AR but the attribute range for AR shows [2-36] in-game since the Bronze/Iron/Steel affixes can add that much AR (but of course those affixes don't add any damage)
  + The attribute range may only reference affixes which are possible for rare items so some higher magic-only affixes won't have accurate ranges
  + Some items with low ilvl and high qlvl (e.g. ilvl 1 small charm, qlvl = 28) may show a lower range than the highest level affix that can spawn on that item.
* Some items have their default color built into **%NAME%**, so their color won't change unless their name is rewritten completely.

Note that attribute ranges and lootfilters are handled by PD2's open-source version of BH, which anyone may submit improvements for. The discord's #lootfilter channel may be a good place to learn more about it if you have questions, since devs and editors often frequent the channel and discuss BH-related changes there.

### Singleplayer-Only Bugs

* PlugY: Having too many maps in a stash page can cause crashes if that page is the most recently visited stash page

  :   Fix: Reduce the number of maps stored per page, or switch to another page before leaving the stash
* PlugY: Having gold in the shared stash can cause issues such as preventing oskills from working correctly

  :   Fix: Remove all gold from the shared stash, or disable the shared gold feature in the config file
* PlugY: The "toggle stash" button may be set to the wrong stash upon loading until interacting with the current stash - this happens if the most recent stash interaction prior to saving/exiting involved using a PlugY stash button instead of manipulating an item in the stash

  :   Workaround: Add or remove an item from the stash prior to saving/exiting (this also fixes the button at any time if it's set wrong)
* PlugY: Stash navigation may be buggy if the stash pages are empty - the navigation will appear to jump between the wrong pages, but it is actually just displaying the wrong page numbers for all pages between the first page (page 1) and the first index (page 10)

  :   Fix: Put an item on page 10 or higher and save/exit

For all singleplayer differences, see: Singleplayer

## Vanilla

*Bugs found in vanilla and PD2*

* Multiple corpse bug - rejoining a game with more than one corpse will result in only the highest value corpse being carried over and items on all other corpses being lost
* Corpse limit bug - only ~15 corpses can exist simultaneously, so if a player dies while wearing gear and at the corpse limit, the gear will be lost even without rejoining a game
* Strength bug - if stat requirements of equipped items are only met via the stats granted by those items, the gear won't be visible to other players; this may also contribute to losing items when there are multiple corpses or there isn't enough inventory space to store unequippable items when recovering them from a corpse

:   When recovering items from a corpse, they are re-equipped in the following order: helm, amulet, chest, left weapon/offhand, right weapon/offhand, left ring, right ring, belt, boots, gloves

* Broken-offhand-whirlwind (BOW) bug - when dual-wielding and using whirlwind, if the offhand weapon is broken (0 durability) and has 1 gemmed socket (to prevent it from disappearing), the mainhand weapon is used as both the mainhand *and* offhand weapons
* Failed to Join Game (FTJ) bug
* Blood Witch sometimes doesn't spawn in Halls of the Dead. As of Season 14, this should be fixed.

For a more complete list of vanilla bugs, see wikis dedicated to vanilla. The Amazon Basin wiki does an especially good job, with bugs typically written in red in their relevant categories. Another example is this list of 200+ bugs that focuses on what should be fixed for D2: Resurrected.

For bugs fixed in PD2, see  General Changes.

## Not Bugs

These are not considered to be bugs but have been explicitly posted in #known-bugs to avoid support tickets being opened about them.

* (S11) Some stats only apply to your main hand while dual wielding and will not be added together in the advanced stats screen.
* (S11) The Key Map Event does not guarantee 6 keys, as the drop rate may vary.

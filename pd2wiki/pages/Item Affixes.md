# Item Affixes

Source: https://wiki.projectdiablo2.com/wiki/Item_Affixes

This page lists changes made to item affixes in PD2 relative to the vanilla game. For changes made to automod affixes, see Item Bases.

Expand/Collapse All

# General Affix Info

Affixes are item modifiers which each add one or more item attributes. They are randomly selected for magic/rare/crafted items when those items are initially generated and each affix has its own weighted frequency, making some affixes rarer than others. Affixes are grouped and items cannot have more than one affix from each group - similar attributes are usually grouped together, but not always (notably prefixes/suffixes) so items can have multiple affixes which add the same attributes in some cases.

Item rarity and item level (ilvl) determine how many affixes the item can have.

In addition to determining how many affixes an item can have, the item's rarity can also affect *which* affixes can spawn - some affixes are limited to magic items only. Item types are colored blue if the affix can only appear on magic versions, and yellow if they can appear on magic *and* rare/crafted versions. In tables that include a rarity column, the possible rarities on which an affix can spawn are indicated as follows: M (magic), R (rare), and C (crafted). Affixes exclusive to rare items can appear on both dropped and gambled items.

The required level (rlvl) for a character to use an item with a given affix is typically 75% of the alvl, but this is not always the case. It is shown alongside alvl, frequency (freq) and group in the tables on this page.

## Magic Items

1–2 total affixes

1 Prefix and/or 1 Suffix

Guaranteed 2-Affix Threshold:

| Item Level (ilvl) | Item Types |
| --- | --- |
| 65+ | Weapons and Armor |
| 85+ | Jewels and Jewelry |
| 90+ | Charms |

## Rare Items

3–6 total affixes

Max 3 Prefixes and/or 3 Suffixes

| Item Level (ilvl) | 3 Affixes | 4 Affixes | 5 Affixes | 6 Affixes |
| --- | --- | --- | --- | --- |
| 1–44 | 12.5% | 37.5% | 37.5% | 12.5% |
| 45-64 | — | 25% | 50% | 25% |
| 65-84 | — | — | 50% | 50% |
| 85+ | — | — | — | 100% |

**Note**: Rare Jewels will always have exactly 4 affixes regardless of ilvl.

## Crafted Items

1–4 affixes in addition to fixed attributes (See Crafting for more information).

Max 3 Prefixes or 3 Suffixes

| Item Level (ilvl) | 1 Affix | 2 Affixes | 3 Affixes | 4 Affixes |
| --- | --- | --- | --- | --- |
| 1–30 | 40% | 20% | 20% | 20% |
| 31–50 | — | 60% | 20% | 20% |
| 51–70 | — | — | 80% | 20% |
| 71+ | — | — | — | 100% |

## Affix Level

An item's affix level (alvl) determines which affixes can spawn on it. The alvl is determined by 3 item properties: item level (ilvl), quality level (qlvl), and magic level (maglvl). Specific item bases always have the same qlvl & maglvl, whereas the ilvl varies depending on where the item is found.

Firstly, if the qlvl is higher than the ilvl, it gets used instead. Items won't naturally drop at ilvls below their qlvl, so this is only relevant if an item's ilvl gets modified afterward somehow, such as via imbuing or cube recipes.

if 
(
q
l
v
l
>
i
l
v
l
)

 then 
i
l
v
l
=
q
l
v
l
{\displaystyle {\displaystyle \color {Tan}{\text{if }}(qlvl>ilvl){\text{ then }}ilvl=qlvl}}
{\displaystyle \color {Tan}{\text{if }}(qlvl>ilvl){\text{ then }}ilvl=qlvl}

Most items have a maglvl of 0 so this isn't relevant for them, but a few items have a non-zero magic level: non-elite wands (1), staves (1), orbs (1), and circlets: Circlet (3), Coronet (8), Tiara (13), Diadem (18). For these items, the alvl is simple to calculate:

if 
(
m
a
g
l
v
l
>
0
)

then 
a
l
v
l
=
i
l
v
l
+
m
a
g
l
v
l
{\displaystyle {\displaystyle \color {Tan}{\begin{aligned}&{\text{if }}(maglvl>0)\\&\quad {\text{then }}alvl=ilvl+maglvl\end{aligned}}}}
{\displaystyle \color {Tan}{\begin{aligned}&{\text{if }}(maglvl>0)\\&\quad {\text{then }}alvl=ilvl+maglvl\end{aligned}}}

For items with a magic level, this has the effect of reducing the minimum ilvl needed for an affix to spawn. For example, a tiara can get +2 to class skills at ilvl 77 rather than needing to be ilvl 90+. Diadems are an interesting case here - they have such a high qlvl and maglvl that their ilvl is irrelevant and their alvl is always 99.

For other items, the alvl follows the formula below. Items with very low qlvls will often have higher alvls than other items of the same ilvl - items with a qlvl of 1 (e.g. amulets/rings/quivers/jewels) will always have an alvl that's equal to their ilvl.

if 
i
l
v
l
<
(
99
−
⌊
q
l
v
l

/
2
⌋
)

then 
a
l
v
l
=
{
i
l
v
l
−
⌊
q
l
v
l

/
2
⌋
}

else 
a
l
v
l
=
{
2
⋅
i
l
v
l
−
99
}
{\displaystyle {\displaystyle \color {Tan}{\begin{aligned}&{\text{if }}ilvl<(99-\lfloor qlvl/2\rfloor )\\&\quad {\text{then }}alvl=\{ilvl-\lfloor qlvl/2\rfloor \}\\&{\text{else }}alvl=\{2\cdot ilvl-99\}\end{aligned}}}}
{\displaystyle \color {Tan}{\begin{aligned}&{\text{if }}ilvl<(99-\lfloor qlvl/2\rfloor )\\&\quad {\text{then }}alvl=\{ilvl-\lfloor qlvl/2\rfloor \}\\&{\text{else }}alvl=\{2\cdot ilvl-99\}\end{aligned}}}

For a visual, see the alvl chart. A portion of the chart is included below, showing the relevant info for alvls 71 and higher. Follow the diagonal line of alvl values and you'll notice:

* any ilvl 85+ item will be alvl 71 or higher, and items with qlvl 1-27 can reach that alvl at lower ilvls
* any ilvl 92+ item will be alvl 85 or higher, and items with qlvl 1-13 can reach that alvl at lower ilvls

Partial ALVL Chart

## Item Quality Levels

Weapon qlvls

| Item (Normal) | qlvl |  | Item (Exceptional) | qlvl |  | Item (Elite) | qlvl |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Hand Axe | 3 | Hatchet | 31 | Tomahawk | 54 |
| Axe | 7 | Cleaver | 34 | Small Crescent | 61 |
| Double Axe | 13 | Twin Axe | 39 | Ettin Axe | 70 |
| Military Pick | 19 | Crowbill | 43 | War Spike | 79 |
| War Axe | 25 | Naga | 48 | Berserker Axe | 85 |
| Large Axe | 6 | Military Axe | 34 | Feral Axe | 57 |
| Broad Axe | 12 | Bearded Axe | 38 | Silver-edged Axe | 65 |
| Battle Axe | 17 | Tabar | 42 | Decapitator | 73 |
| Great Axe | 23 | Gothic Axe | 46 | Champion Axe | 82 |
| Giant Axe | 27 | Ancient Axe | 51 | Glorious Axe | 85 |
|  | | | | | | | |
| Club | 1 | Cudgel | 30 | Truncheon | 52 |
| Spiked Club | 4 | Barbed Club | 32 | Tyrant Club | 57 |
| Mace | 8 | Flanged Mace | 35 | Reinforced Mace | 63 |
| Morning Star | 13 | Jagged Star | 39 | Devil Star | 70 |
| Flail | 19 | Knout | 43 | Scourge | 76 |
| War Hammer | 25 | Battle Hammer | 48 | Legendary Mallet | 82 |
| Maul | 21 | War Club | 45 | Ogre Maul | 69 |
| Great Maul | 32 | Martel de Fer | 53 | Thunder Maul | 85 |
|  | | | | | | | |
| Short Sword | 1 | Gladius | 30 | Falcata | 56 |
| Scimitar | 5 | Cutlass | 43 | Ataghan | 61 |
| Sabre | 8 | Shamshir | 35 | Elegant Blade | 63 |
| Falchion | 11 | Tulwar | 37 | Hydra Edge | 69 |
| Crystal Sword | 11 | Dimensional Blade | 37 | Phase Blade | 73 |
| Broad Sword | 15 | Battle Sword | 40 | Conquest Sword | 78 |
| Long Sword | 20 | Rune Sword | 44 | Cryptic Sword | 82 |
| War Sword | 27 | Ancient Sword | 49 | Mythical Sword | 85 |
| Two-handed Sword | 10 | Espandon | 37 | Legend Sword | 59 |
| Claymore | 17 | Dacian Falx | 42 | Highland Blade | 66 |
| Giant Sword | 21 | Tusk Sword | 45 | Balrog Blade | 71 |
| Bastard Sword | 24 | Gothic Sword | 48 | Champion Sword | 77 |
| Flamberge | 27 | Zweihander | 49 | Colossus Sword | 80 |
| Great Sword | 33 | Executioner Sword | 54 | Colossus Blade | 85 |
|  | | | | | | | |
| Dagger | 3 | Poignard | 31 | Bone Knife | 58 |
| Dirk | 9 | Rondel | 36 | Mithril Point | 70 |
| Kris | 17 | Cinquedeas | 42 | Fanged Knife | 83 |
| Blade | 23 | Stiletto | 46 | Legend Spike | 85 |
|  | | | | | | | |
| Throwing Knife | 2 | Battle Dart | 31 | Flying Knife | 64 |
| Throwing Axe | 7 | Francisca | 34 | Flying Axe | 56 |
| Balanced Knife | 13 | War Dart | 39 | Winged Knife | 77 |
| Balanced Axe | 16 | Hurlbat | 41 | Winged Axe | 80 |
|  | | | | | | | |
| Javelin | 1 | War Javelin | 30 | Hyperion Javelin | 54 |
| Pilum | 10 | Great Pilum | 37 | Stygian Pilum | 62 |
| Short Spear | 15 | Simbilan | 40 | Balrog Spear | 71 |
| Glaive | 23 | Spiculum | 46 | Ghost Glaive | 79 |
| Throwing Spear | 29 | Harpoon | 51 | Winged Harpoon | 85 |
|  | | | | | | | |
| Spear | 5 | War Spear | 33 | Hyperion Spear | 58 |
| Trident | 9 | Fuscina | 36 | Stygian Pike | 66 |
| Brandistock | 16 | War Fork | 41 | Mancatcher | 74 |
| Spetum | 20 | Yari | 44 | Ghost Spear | 83 |
| Pike | 24 | Lance | 47 | War Pike | 85 |
|  | | | | | | | |
| Bardiche | 5 | Lochaber Axe | 33 | Ogre Axe | 60 |
| Voulge | 11 | Bill | 37 | Colossus Voulge | 64 |
| Scythe | 15 | Battle Scythe | 40 | Thresher | 71 |
| Poleaxe | 21 | Partizan | 35 | Cryptic Axe | 79 |
| Halberd | 29 | Bec-de-Corbin | 51 | Great Poleaxe | 84 |
| War Scythe | 34 | Grim Scythe | 55 | Giant Thresher | 85 |
|  | | | | | | | |
| Short Bow | 1 | Edge Bow | 30 | Spider Bow | 55 |
| Hunter’s Bow | 5 | Razor Bow | 33 | Blade Bow | 60 |
| Long Bow | 8 | Cedar Bow | 35 | Shadow Bow | 63 |
| Composite Bow | 12 | Double Bow | 39 | Great Bow | 68 |
| Short Battle Bow | 18 | Short Siege Bow | 43 | Diamond Bow | 72 |
| Long Battle Bow | 23 | Large Siege Bow | 46 | Crusader Bow | 77 |
| Short War Bow | 27 | Rune Bow | 49 | Ward Bow | 80 |
| Long War Bow | 31 | Gothic Bow | 52 | Hydra Bow | 85 |
|  | | | | | | | |
| Light Crossbow | 6 | Arbalest | 34 | Pellet Bow | 57 |
| Crossbow | 15 | Siege Crossbow | 40 | Gorgon Crossbow | 67 |
| Heavy Crossbow | 24 | Ballista | 47 | Colossus Crossbow | 75 |
| Repeating Crossbow | 33 | Chu-Ko-Nu | 54 | Demon Crossbow | 84 |
|  | | | | | | | |
| Short Staff | 1 | Jo Staff | 30 | Walking Stick | 58 |
| Long Staff | 8 | Quarterstaff | 35 | Stalagmite | 66 |
| Gnarled Staff | 12 | Cedar Staff | 38 | Elder Staff | 74 |
| Battle Staff | 17 | Gothic Staff | 42 | Shillelagh | 83 |
| War Staff | 24 | Rune Staff | 47 | Archon Staff | 85 |
|  | | | | | | | |
| Wand | 2 | Burnt Wand | 31 | Polished Wand | 55 |
| Yew Wand | 12 | Petrified Wand | 38 | Ghost Wand | 65 |
| Bone Wand | 18 | Tomb Wand | 43 | Lich Wand | 75 |
| Grim Wand | 26 | Grave Wand | 49 | Unearthed Wand | 86 |
|  | | | | | | | |
| Scepter | 3 | Rune Scepter | 31 | Mighty Scepter | 62 |
| Grand Scepter | 15 | Holy Water Sprinkler | 40 | Seraph Rod | 76 |
| War Scepter | 21 | Divine Scepter | 45 | Caduceus | 85 |
|  | | | | | | | |
| Katar | 1 | Quhab | 28 | Suwayyah | 59 |
| Wrist Blade | 9 | Wrist Spike | 32 | Wrist Sword | 62 |
| Hatchet Hands | 12 | Fascia | 36 | War Fist | 68 |
| Cestus | 15 | Hand Scythe | 41 | Battle Cestus | 73 |
| Claws | 18 | Greater Claws | 45 | Feral Claws | 78 |
| Blade Talons | 21 | Greater Talons | 50 | Runic Talons | 81 |
| Scissors Katar | 24 | Scissors Quhab | 54 | Scissors Suwayyah | 85 |
|  | | | | | | | |
| Eagle Orb | 1 | Glowing Orb | 32 | Heavenly Stone | 59 |
| Sacred Globe | 8 | Crystalline Globe | 37 | Eldritch Orb | 67 |
| Smoked Sphere | 12 | Cloudy Sphere | 41 | Demon Heart | 75 |
| Clasped Orb | 17 | Sparkling Ball | 46 | Vortex Orb | 84 |
| Jared's Stone | 24 | Swirling Crystal | 50 | Dimensional Shard | 85 |
|  | | | | | | | |
| Stag Bow | 18 | Ashwood Bow | 39 | Matriarchal Bow | 53 |
| Reflex Bow | 27 | Ceremonial Bow | 47 | Grand Matron Bow | 78 |
| Maiden Spear | 18 | Ceremonial Spear | 43 | Matriarchal Spear | 61 |
| Maiden Pike | 27 | Ceremonial Pike | 51 | Matriarchal Pike | 81 |
| Maiden Javelin | 23 | Ceremonial Javelin | 35 | Matriarchal Javelin | 65 |

Armor qlvls

| Item (Normal) | qlvl |  | Item (Exceptional) | qlvl |  | Item (Elite) | qlvl |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cap | 1 | War Hat | 34 | Shako | 58 |
| Skull Cap | 5 | Sallet | 37 | Hydraskull | 63 |
| Helm | 11 | Casque | 42 | Armet | 68 |
| Full Helm | 15 | Basinet | 45 | Giant Conch | 54 |
| Mask | 19 | Death Mask | 48 | Demonhead | 74 |
| Bone Helm | 22 | Grim Helm | 50 | Bone Visage | 84 |
| Great Helm | 23 | Winged Helm | 51 | Spired Helm | 79 |
| Crown | 29 | Grand Crown | 55 | Corona | 85 |
|  | | | | | | | |
| Quilted Armor | 1 | Ghost Armor | 34 | Dusk Shroud | 65 |
| Leather Armor | 3 | Serpentskin Armor | 36 | Wyrmhide | 67 |
| Hard Leather Armor | 5 | Demonhide Armor | 37 | Scarab Husk | 68 |
| Studded Leather | 8 | Trellised Armor | 40 | Wire Fleece | 70 |
| Ring Mail | 11 | Linked Mail | 42 | Diamond Mail | 72 |
| Scale Mail | 13 | Tigulated Mail | 43 | Loricated Mail | 73 |
| Chain Mail | 15 | Mesh Armor | 45 | Boneweave | 62 |
| Breast Plate | 18 | Cuirass | 47 | Great Hauberk | 75 |
| Splint Mail | 20 | Russet Armor | 49 | Balrog Skin | 76 |
| Plate Mail | 24 | Templar Coat | 52 | Hellforge Plate | 78 |
| Field Plate | 28 | Sharktooth Armor | 55 | Kraken Shell | 81 |
| Gothic Plate | 32 | Embossed Plate | 58 | Lacquered Plate | 82 |
| Light Plate | 35 | Mage Plate | 60 | Archon Plate | 84 |
| Full Plate Mail | 37 | Chaos Armor | 61 | Shadow Plate | 83 |
| Ancient Armor | 40 | Ornate Plate | 64 | Sacred Armor | 85 |
|  | | | | | | | |
| Buckler | 1 | Defender | 34 | Heater | 58 |
| Small Shield | 5 | Round Shield | 37 | Luna | 61 |
| Large Shield | 11 | Scutum | 42 | Hyperion | 64 |
| Spiked Shield | 11 | Barbed Shield | 42 | Blade Barrier | 68 |
| Kite Shield | 15 | Dragon Shield | 45 | Monarch | 72 |
| Bone Shield | 19 | Grim Shield | 48 | Troll Nest | 76 |
| Tower Shield | 22 | Pavise | 50 | Aegis | 79 |
| Gothic Shield | 30 | Ancient Shield | 56 | Ward | 84 |
|  | | | | | | | |
| Leather Gloves | 3 | Demonhide Gloves | 33 | Bramble Mitts | 57 |
| Heavy Gloves | 7 | Sharkskin Gloves | 39 | Vampirebone Gloves | 63 |
| Chain Gloves | 12 | Heavy Bracers | 43 | Vambraces | 69 |
| Light Gauntlets | 20 | Battle Gauntlets | 49 | Crusader Gauntlets | 76 |
| Gauntlets | 27 | War Gauntlets | 54 | Ogre Gauntlets | 85 |
|  | | | | | | | |
| Boots | 3 | Demonhide Boots | 36 | Wyrmhide Boots | 60 |
| Heavy Boots | 7 | Sharkskin Boots | 39 | Scarabshell Boots | 66 |
| Chain Boots | 12 | Mesh Boots | 43 | Boneweave Boots | 72 |
| Light Plated Boots | 20 | Battle Boots | 49 | Mirrored Boots | 81 |
| Greaves | 27 | War Boots | 54 | Myrmidon Greaves | 85 |
|  | | | | | | | |
| Sash | 3 | Demonhide Sash | 36 | Spiderweb Sash | 61 |
| Light Belt | 7 | Sharkskin Belt | 39 | Vampirefang Belt | 68 |
| Belt | 12 | Mesh Belt | 43 | Mithril Coil | 75 |
| Heavy Belt | 20 | Battle Belt | 49 | Troll Belt | 82 |
| Plated Belt | 27 | War Belt | 54 | Colossus Girdle | 85 |
|  | | | | | | | |
| Circlet | 24 | Tiara | 70 | Diadem | 85 |
| Coronet | 52 |
|  | | | | | | | |
| Wolf Head | 4 | Alpha Helm | 35 | Blood Spirit | 62 |
| Hawk Helm | 8 | Griffon Headress | 40 | Sun Spirit | 69 |
| Antlers | 16 | Hunter's Guise | 46 | Earth Spirit | 76 |
| Falcon Mask | 20 | Sacred Feathers | 50 | Sky Spirit | 83 |
| Spirit Mask | 24 | Totemic Mask | 55 | Dream Spirit | 85 |
|  | | | | | | | |
| Jawbone Cap | 4 | Jawbone Visor | 33 | Carnage Helm | 60 |
| Fanged Helm | 8 | Lion Helm | 38 | Fury Visor | 66 |
| Horned Helm | 16 | Rage Mask | 44 | Destroyer Helm | 73 |
| Assault Helmet | 20 | Savage Helmet | 49 | Conqueror Crown | 80 |
| Avenger Guard | 24 | Slayer Guard | 54 | Guardian Crown | 85 |
|  | | | | | | | |
| Targe | 4 | Akaran Targe | 35 | Sacred Targe | 63 |
| Rondache | 8 | Akaran Rondache | 40 | Sacred Rondache | 70 |
| Heraldic Shield | 16 | Protector Shield | 46 | Kurast Shield | 74 |
| Aerin Shield | 20 | Gilded Shield | 51 | Zakarum Shield | 82 |
| Crown Shield | 24 | Royal Shield | 55 | Vortex Shield | 85 |
|  | | | | | | | |
| Preserved Head | 4 | Mummified Trophy | 33 | Minion Skull | 59 |
| Zombie Head | 8 | Fetish Trophy | 39 | Hellspawn Skull | 67 |
| Unraveller Head | 16 | Sexton Trophy | 45 | Overseer Skull | 66 |
| Gargoyle Head | 20 | Cantor Trophy | 49 | Succubus Skull | 81 |
| Demon Head | 24 | Hierophant Trophy | 54 | Bloodlord Skull | 85 |

Other qlvls

| Item | qlvl |
| --- | --- |
| Amulet | 1 |
| Ring | 1 |
| Quiver | 1 |
| Jewel | 1 |
| Grand Charm | 1 |
| Large Charm | 14 |
| Small Charm | 28 |

## Item Types

Notes about listed affix-capable item types:

* Armor includes Helmets, Chest, Gloves, Boots, Belt and Shield
* Helm *includes* Circlet
* Rod includes Staff/Wand/Scepter
* Blunt Weapon includes all mace subtypes (Club, Tipped Mace, Hammer) and Rods
* Melee Weapon includes all weapons except Bow/Crossbow/Orb
* Missile Weapon includes regular Bow/Crossbow and Amazon bows
* Scythe includes a subset of polearms: Scythe, War Scythe, Battle Scythe, Grim Scythe, Thresher, Giant Thresher
* Crystal Sword includes Crystal Sword, Dimensional Blade and Phase Blade
* For item types that have throwing versions, those versions are included unless otherwise noted:
  + Spear includes Two-Handed Spear and Javelin
  + Axe includes Non-Throwing Axe and Throwing Axe
  + Knife includes Dagger and Throwing Knife
* For item types that have class versions, those versions are included alongside non-class versions unless otherwise noted:
  + Helm includes class versions (Barbarian Helm and Druid Helm)
  + Shield includes class versions (Necromancer Shield and Paladin Shield)
  + Bow/Spear/Javelin include their respective class versions (Amazon Bow/Spear/Javelin)
* Tipped Mace refers to the Mace subtype and *excludes* Club/Hammer
* Item types followed by a superscript refer to a subset of those types:
  + GroupNC "Non-Class", excludes class-specific items (Barbarian/Druid Helms, Necromancer/Paladin Shields, Amazon Bows/Spears/Javelins)
  + GroupP "Physical", excludes traditionally non-physical weapons (Orb, Wand, Staff)
  + GroupPS "Physical+Staff", excludes Orb & Wand

# All Item Affixes

Many affix "names" have multiple entries. They're all listed here as they appear in the text files, and ordered by group. Multiple affixes from the same group cannot appear together.

## Equipment Affixes

### Equipment Prefixes

| ID | Affix | Attributes | Item Types | Rarity | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 143 | Sturdy | +[10-20]% Enhanced Defense | Armor | M, R, C | 1-41 | 1 | 140 | 101 |
| 144 | Sturdy | +[21-30]% Enhanced Defense | Armor | M, R, C | 4-44 | 3 | 140 | 101 |
| 145 | Strong | +[31-40]% Enhanced Defense | Armor | M, R, C | 9-49 | 6 | 120 | 101 |
| 146 | Glorious | +[41-50]% Enhanced Defense | Armor | M, R, C | 19-59 | 14 | 120 | 101 |
| 147 | Blessed | +[51-65]% Enhanced Defense | Armor | M, R, C | 25 | 18 | 110 | 101 |
| 148 | Saintly | +[66-80]% Enhanced Defense | Armor | M, R, C | 31 | 23 | 110 | 101 |
| 149 | Holy | +[81-100]% Enhanced Defense | Armor | M, R, C | 36 | 27 | 90 | 101 |
| 150 | Godly | +[101-200]% Enhanced Defense | Armor | M, R, C | 45 | 38 | 60 | 101 |
| 521 | Faithful | +[0-49] Defense (+0.5 per Level) | Gloves, Boots, Belt, Shield | M, R, C | 30 | 22 | 30 | 101 |
| 520 | Faithful | +[3-297] Defense (+3 per Level) | Chest | M, R, C | 30 | 22 | 40 | 101 |
| 166 | Scarlet | +[1-4] to Minimum Damage | Quiver | M, R, C | 8 | 6 | 40 | 103 |
| 796 | Crimson | +[5-8] to Minimum Damage | Quiver | M, R, C | 38 | 30 | 40 | 103 |
| 784 | Cardinal | +[10-14] to Minimum Damage | Quiver | M, R, C | 38 | 30 | 40 | 103 |
| 183 | Carbuncle | +[1-5] to Maximum Damage | Quiver | M, R, C | 12 | 9 | 40 | 104 |
| 184 | Carmine | +[6-9] to Maximum Damage | Quiver | M, R, C | 35 | 27 | 40 | 104 |
| 185 | Vermilion | +[11-15] to Maximum Damage | Quiver | M, R, C | 58 | 50 | 40 | 104 |
| 531 | Grinding | +[0-74] to Maximum Damage (+0.75 per Level) | WeaponP | M, R, C | 50 | 37 | 70 | 105 |
| 186 | Jagged | +[10-20]% Enhanced Damage | WeaponP | M, R, C | 1-41 | 1 | 90 | 105 |
| 757 | Supporting | +[10-20]% Enhanced Damage | Chest, Shield | M, R, C | 25 | 18 | 20 | 105 |
| 799 | Jagged | +[10-20]% Enhanced Damage | Quiver | M, R, C | 1 | 1 | 90 | 105 |
| 932 | Jagged | +[10-20]% Enhanced Damage | Helm, Gloves | M, R, C | 21 | 17 | 30 | 105 |
| 758 | Reinforcing | +[20-40]% Enhanced Damage | Chest, Shield | M, R, C | 35 | 28 | 20 | 105 |
| 960 | Reinforcing | +[20-40]% Enhanced Damage | Non-Circlet Helm, Gloves | M, R, C | 35 | 28 | 20 | 105 |
| 187 | Deadly | +[21-30]% Enhanced Damage | WeaponP | M, R, C | 5-45 | 3 | 90 | 105 |
| 800 | Deadly | +[21-30]% Enhanced Damage | Quiver | M, R, C | 5 | 3 | 90 | 105 |
| 933 | Deadly | +[21-30]% Enhanced Damage | Circlet | M, R, C | 41 | 34 | 20 | 105 |
| 188 | Vicious | +[31-40]% Enhanced Damage | WeaponP | M, R, C | 8-48 | 6 | 80 | 105 |
| 801 | Vicious | +[31-40]% Enhanced Damage | Quiver | M, R, C | 8 | 6 | 80 | 105 |
| 759 | Empowering | +[40-60]% Enhanced Damage | Chest, Shield | M, R, C | 45 | 38 | 20 | 105 |
| 961 | Empowering | +[40-60]% Enhanced Damage | Non-Circlet Helm, Gloves | M, R, C | 55 | 48 | 15 | 105 |
| 189 | Brutal | +[41-50]% Enhanced Damage | WeaponP | M, R, C | 14-54 | 10 | 80 | 105 |
| 802 | Brutal | +[41-50]% Enhanced Damage | Quiver | M, R, C | 14 | 10 | 80 | 105 |
| 190 | Massive | +[51-65]% Enhanced Damage | WeaponP | M, R, C | 20-60 | 15 | 70 | 105 |
| 803 | Massive | +[51-65]% Enhanced Damage | Quiver | M, R, C | 20 | 15 | 70 | 105 |
| 760 | Bolstering | +[60-80]% Enhanced Damage | Chest, Shield | M, R, C | 55 | 48 | 20 | 105 |
| 962 | Bolstering | +[60-80]% Enhanced Damage | Non-Circlet Helm | R | 75 | 68 | 10 | 105 |
| 191 | Savage | +[66-80]% Enhanced Damage | WeaponP | M, R, C | 26 | 19 | 70 | 105 |
| 783 | Savage | +[66-80]% Enhanced Damage | Quiver | M | 26 | 19 | 70 | 105 |
| 952 | Savage | +[66-80]% Enhanced Damage | Quiver | R | 46 | 39 | 15 | 105 |
| 761 | Fortifying | +[80-120]% Enhanced Damage | Chest, Shield | M, R, C | 65 | 58 | 20 | 105 |
| 192 | Merciless | +[81-100]% Enhanced Damage | WeaponP | M, R, C | 32 | 24 | 60 | 105 |
| 193 | Ferocious | +[101-200]% Enhanced Damage | WeaponP | M, R, C | 41 | 33 | 60 | 105 |
| 762 | Embattled | +[120-160]% Enhanced Damage | Chest, Shield | M, R, C | 75 | 68 | 20 | 105 |
| 763 | Rampaging | +[160-200]% Enhanced Damage | Chest | M, R, C | 70 | 73 | 10 | 105 |
| 194 | Cruel | +[201-300]% Enhanced Damage | WeaponP | M, R, C | 51 | 43 | 50 | 105 |
| 753 | Visceral | +[301-400]% Enhanced Damage | WeaponP | R | 75 | 69 | 10 | 105 |
| 199 | Vulpine | [7-12]% Damage Taken Gained as Mana when Hit | Shield, Amulet, Orb, Staff | M, R, C | 9-49 | 6 | 30 | 107 |
| 900 | Tricky | [13-20]% Damage Taken Gained as Mana when Hit | Shield, Amulet, Orb, Staff | M, R, C | 29 | 21 | 30 | 107 |
| 901 | Devious | [21-30]% Damage Taken Gained as Mana when Hit | Shield, Amulet, Orb, Staff | M, R, C | 49 | 41 | 30 | 107 |
| 662 | Tireless | Heal Stamina Plus 10% | Boots | M, R, C | 1-5 | 1 | 40 | 108 |
| 201 | Tireless | Heal Stamina Plus 25% | Boots | M, R, C | 6 | 4 | 40 | 108 |
| 202 | Tireless | Heal Stamina Plus 50% | Boots | M, R, C | 14 | 10 | 40 | 108 |
| 238 | Bronze | +[10-20] to Attack Rating | WeaponP, Ring, Gloves, Amulet, Helm, Chest | M, R, C | 1-41 | 1 | 80 | 110 |
| 239 | Iron | +[21-40] to Attack Rating | WeaponP, Ring, Gloves, Helm, Chest | M, R, C | 4-44 | 3 | 80 | 110 |
| 240 | Steel | +[41-60] to Attack Rating | WeaponP, Ring, Gloves, Helm, Chest | M, R, C | 8 | 6 | 70 | 110 |
| 241 | Silver | +[61-80] to Attack Rating | WeaponP, Ring, Gloves, Helm, Chest, Quiver | M, R, C | 12 | 9 | 70 | 110 |
| 242 | Gold | +[81-100] to Attack Rating | WeaponP, Ring, Gloves, Helm, Chest, Quiver | M, R, C | 17 | 12 | 60 | 110 |
| 243 | Platinum | +[101-120] to Attack Rating | WeaponP, Ring, Gloves, Helm, Chest, Quiver | M, R, C | 22 | 16 | 60 | 110 |
| 244 | Meteoric | +[121-150] to Attack Rating | WeaponP, Quiver | M, R, C | 27 | 20 | 50 | 110 |
| 245 | Strange | +[151-300] to Attack Rating | WeaponP | M, R, C | 32 | 24 | 50 | 110 |
| 780 | Strange | +[151-300] to Attack Rating | Quiver | M | 32 | 24 | 50 | 110 |
| 246 | Weird | +[301-450] to Attack Rating | WeaponP | M | 37 | 27 | 40 | 110 |
| 526 | Fool's | +[0-49] to Maximum Damage (+0.5 per Level), +[16-1633] to Attack Rating (+16.5 per Level) | WeaponP | M, R, C | 50 | 37 | 70 | 111 |
| 539 | Visionary | [1-99]% Bonus to Attack Rating (1% per Level) | Helm, Missile Weapon | M, R, C | 25 | 18 | 10 | 111 |
| 537 | Hawkeye | +[6-594] to Attack Rating (+6 per Level) | WeaponP | M | 35 | 26 | 70 | 111 |
| 257 | Sharp | +[10-20] to Attack Rating, +[10-20]% Enhanced Damage | WeaponP | M, R, C | 5-45 | 3 | 90 | 111 |
| 258 | Fine | +[21-40] to Attack Rating, +[21-30]% Enhanced Damage | WeaponP | M, R, C | 12-52 | 9 | 90 | 111 |
| 259 | Warrior's | +[41-60] to Attack Rating, +[31-40]% Enhanced Damage | WeaponP | M, R, C | 19-59 | 13 | 80 | 111 |
| 260 | Soldier's | +[61-80] to Attack Rating, +[41-50]% Enhanced Damage | WeaponP | M, R, C | 27 | 19 | 80 | 111 |
| 261 | Knight's | +[81-100] to Attack Rating, +[51-65]% Enhanced Damage | WeaponP | M, R, C | 38 | 30 | 70 | 111 |
| 262 | Lord's | +[101-120] to Attack Rating, +[66-80]% Enhanced Damage | WeaponP | M, R, C | 47 | 39 | 60 | 111 |
| 263 | King's | +[121-150] to Attack Rating, +[81-100]% Enhanced Damage | WeaponP | M, R, C | 56 | 48 | 50 | 111 |
| 264 | Master's | +[151-250] to Attack Rating, +[101-150]% Enhanced Damage | WeaponP | M, R, C | 56 | 48 | 50 | 111 |
| 265 | Grandmaster's | +[251-300] to Attack Rating, +[151-200]% Enhanced Damage | WeaponP | M | 69 | 61 | 40 | 111 |
| 756 | Grandmaster's | +[251-300] to Attack Rating, +[151-200]% Enhanced Damage | Missile Weapon | M, R, C | 69 | 61 | 40 | 111 |
| 266 | Glimmering | +1 to Light Radius | Armor, Wand, Staff, Ring, Amulet, Orb | M, R, C | 1-41 | 1 | 10 | 112 |
| 267 | Glowing | +2 to Light Radius | Armor, Wand, Staff, Ring, Amulet, Orb | M, R, C | 6-46 | 4 | 10 | 112 |
| 281 | Felicitous | [5-10]% Better Chance of Getting Magic Items | Ring, Amulet, Helm | M, R, C | 5 | 3 | 40 | 114 |
| 282 | Fortuitous | [11-15]% Better Chance of Getting Magic Items | Ring, Amulet, Helm | M, R, C | 12 | 8 | 40 | 114 |
| 663 | Lizard's | +[1-2] to Mana | Chest, Helm, Belt, Shield, Ring, Amulet, Rod, Orb | M, R, C | 1-2 | 1 | 40 | 115 |
| 304 | Lizard's | +[3-5] to Mana | Chest, Helm, Belt, Shield, Ring, Amulet, Rod, Orb | M, R, C | 3-43 | 2 | 40 | 115 |
| 305 | Snake's | +[5-10] to Mana | Shield, Rod, Belt, Ring, Amulet, Circlet, Quiver | M, R, C | 6-46 | 4 | 40 | 115 |
| 306 | Serpent's | +[11-20] to Mana | Shield, Rod, Circlet, Quiver | M, R, C | 14-54 | 10 | 30 | 115 |
| 307 | Serpent's | +[11-20] to Mana | Chest, Non-Rod Weapon, Orb | M, R, C | 37-77 | 27 | 20 | 115 |
| 797 | Serpent's | +[11-20] to Mana | Ring, Amulet, Belt | M, R, C | 14 | 10 | 30 | 115 |
| 798 | Serpent's | +[11-20] to Mana | Boots, Gloves | M, R, C | 37 | 27 | 20 | 115 |
| 308 | Drake's | +[21-30] to Mana | Rod, Ring, Amulet, Orb, Circlet, Quiver | M, R, C | 20 | 15 | 20 | 115 |
| 309 | Dragon's | +[31-40] to Mana | Rod, Ring, Amulet, Orb, Circlet, Quiver | M, R, C | 24 | 18 | 20 | 115 |
| 310 | Dragon's | +[31-40] to Mana | Chest, Boots, Gloves | M, R, C | 52 | 39 | 20 | 115 |
| 311 | Wyrm's | +[41-60] to Mana | Rod, Ring, Amulet, Orb, Circlet, Chest, Shield | M, R, C | 30 | 22 | 20 | 115 |
| 312 | Great Wyrm's | +[61-90] to Mana | Rod, Ring, Amulet, Orb, Circlet, Chest, Shield | M, R, C | 37 | 29 | 20 | 115 |
| 313 | Bahamut's | +[91-120] to Mana | Rod, Ring, Amulet, Orb, Circlet | M, R, C | 45 | 37 | 20 | 115 |
| 540 | Mnemonic | +[0-74] to Mana (+0.75 per Level) | Helm | M, R, C | 25 | 18 | 10 | 115 |
| 323 | Shimmering | All Resistances +[3-7] | Shield, Chest | M, R, C | 6-46 | 4 | 50 | 116 |
| 328 | Shimmering | All Resistances +[3-7] | Amulet, Helm | M, R, C | 8-48 | 6 | 50 | 116 |
| 333 | Shimmering | All Resistances +[3-7] | Ring | M, R, C | 45 | 37 | 30 | 116 |
| 336 | Shimmering | All Resistances +[5-10] | Quiver | M, R, C | 16 | 12 | 10 | 116 |
| 324 | Rainbow | All Resistances +[8-11] | Shield, Chest | M, R, C | 18 | 13 | 50 | 116 |
| 329 | Rainbow | All Resistances +[8-11] | Amulet, Helm | M, R, C | 21 | 15 | 50 | 116 |
| 334 | Rainbow | All Resistances +[8-11] | Ring | M, R, C | 56 | 48 | 20 | 116 |
| 325 | Scintillating | All Resistances +[12-15] | Shield, Chest | M, R, C | 28 | 21 | 50 | 116 |
| 330 | Scintillating | All Resistances +[12-15] | Amulet, Quiver, Helm | M, R, C | 34 | 25 | 50 | 116 |
| 335 | Scintillating | All Resistances +[12-15] | Ring | M | 67 | 59 | 20 | 116 |
| 953 | Scintillating | All Resistances +[12-15] | Ring | R | 67 | 59 | 15 | 116 |
| 326 | Prismatic | All Resistances +[16-20] | Shield, Chest | M, R, C | 39 | 31 | 40 | 116 |
| 331 | Prismatic | All Resistances +[16-20] | Amulet, Helm | M, R, C | 42 | 31 | 40 | 116 |
| 327 | Chromatic | All Resistances +[21-30] | Shield, Chest, Helm | M, R, C | 50 | 42 | 40 | 116 |
| 332 | Chromatic | All Resistances +[21-30] | Amulet, Circlet | M | 55 | 41 | 30 | 116 |
| 664 | Azure | Cold Resist +5% | Armor, Ring, Amulet, Orb | M, R, C | 1-4 | 1 | 30 | 117 |
| 350 | Azure | Cold Resist +[5-10]% | Armor, Weapon, Ring, Amulet, Orb, Quiver | M, R, C | 5-45 | 3 | 20 | 117 |
| 351 | Lapis | Cold Resist +[11-20]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 12 | 9 | 40 | 117 |
| 352 | Lapis | Cold Resist +[11-20]% | Non-Orb Weapon | M, R, C | 35 | 26 | 20 | 117 |
| 353 | Cobalt | Cold Resist +[21-30]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 18 | 13 | 30 | 117 |
| 354 | Cobalt | Cold Resist +[21-30]% | Non-Orb Weapon | M, R, C | 55 | 41 | 20 | 117 |
| 355 | Sapphire | Cold Resist +[31-40]% | Rod, Boots, Amulet, Orb, Chest, Helm | M, R, C | 25 | 18 | 30 | 117 |
| 909 | Sapphire | Cold Resist +[31-40]% | Shield | M, R, C | 25 | 18 | 30 | 117 |
| 665 | Crimson | Fire Resist +5% | Armor, Ring, Amulet, Orb | M, R, C | 1-4 | 1 | 30 | 118 |
| 601 | Crimson | Fire Resist +[5-10]% | Armor, Ring, Amulet, Orb, Weapon, Quiver | M, R, C | 5-45 | 3 | 40 | 118 |
| 370 | Russet | Fire Resist +[11-20]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 12 | 9 | 40 | 118 |
| 371 | Russet | Fire Resist +[11-20]% | Non-Orb Weapon | M, R, C | 35 | 26 | 10 | 118 |
| 372 | Garnet | Fire Resist +[21-30]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 18 | 13 | 30 | 118 |
| 373 | Garnet | Fire Resist +[21-30]% | Non-Orb Weapon | M, R, C | 55 | 41 | 10 | 118 |
| 374 | Ruby | Fire Resist +[31-40]% | Rod, Boots, Amulet, Orb, Chest, Helm | M, R, C | 25 | 18 | 30 | 118 |
| 908 | Ruby | Fire Resist +[31-40]% | Shield | M, R, C | 25 | 18 | 30 | 118 |
| 666 | Tangerine | Lightning Resist +5% | Armor, Ring, Amulet, Orb | M, R, C | 1-4 | 1 | 30 | 119 |
| 389 | Tangerine | Lightning Resist +[5-10]% | Armor, Weapon, Ring, Amulet, Orb, Quiver | M, R, C | 5-45 | 3 | 40 | 119 |
| 390 | Ocher | Lightning Resist +[11-20]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 12 | 9 | 40 | 119 |
| 391 | Ocher | Lightning Resist +[11-20]% | Non-Orb Weapon | M, R, C | 35 | 26 | 10 | 119 |
| 392 | Coral | Lightning Resist +[21-30]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 18 | 13 | 30 | 119 |
| 393 | Coral | Lightning Resist +[21-30]% | Non-Orb Weapon | M, R, C | 55 | 41 | 10 | 119 |
| 394 | Amber | Lightning Resist +[31-40]% | Rod, Boots, Amulet, Orb, Chest, Helm | M, R, C | 25 | 18 | 30 | 119 |
| 910 | Amber | Lightning Resist +[31-40]% | Shield | M, R, C | 25 | 18 | 30 | 119 |
| 667 | Beryl | Poison Resist +5% | Armor, Ring, Amulet, Orb | M, R, C | 1-4 | 1 | 30 | 120 |
| 409 | Beryl | Poison Resist +[5-10]% | Armor, Weapon, Ring, Amulet, Orb, Quiver | M, R, C | 5-45 | 3 | 40 | 120 |
| 410 | Viridian | Poison Resist +[11-20]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 12 | 9 | 40 | 120 |
| 411 | Viridian | Poison Resist +[11-20]% | Non-Orb Weapon | M, R, C | 35 | 26 | 10 | 120 |
| 412 | Jade | Poison Resist +[21-30]% | Armor, Ring, Amulet, Orb, Quiver | M, R, C | 18 | 13 | 30 | 120 |
| 413 | Jade | Poison Resist +[21-30]% | Non-Orb Weapon | M, R, C | 55 | 41 | 10 | 120 |
| 414 | Emerald | Poison Resist +[31-40]% | Rod, Boots, Amulet, Orb, Chest, Helm | M, R, C | 25 | 18 | 30 | 120 |
| 911 | Emerald | Poison Resist +[31-40]% | Shield | M, R, C | 25 | 18 | 30 | 120 |
| 417 | Triumphant | +[1-2] to Mana after each Kill | Weapon, Chest, Helm, Shield, Quiver, Gloves | M, R, C | 3-53 | 2 | 40 | 121 |
| 924 | Triumphant | +[1-2] to Mana after each Kill | Ring, Amulet | M, R, C | 3 | 2 | 40 | 121 |
| 419 | Aureolic | +[2-3] to Mana after each Kill | Weapon, Chest, Helm, Shield, Quiver, Gloves | M, R, C | 12 | 9 | 40 | 121 |
| 926 | Aureolic | +[2-3] to Mana after each Kill | Ring, Amulet | M, R, C | 12 | 9 | 40 | 121 |
| 418 | Victorious | +[3-5] to Mana after each Kill | Weapon, Chest, Helm, Shield, Quiver, Gloves | M, R, C | 17 | 12 | 40 | 121 |
| 925 | Victorious | +[3-5] to Mana after each Kill | Ring, Amulet | M, R, C | 17 | 12 | 40 | 121 |
| 906 | Siphoning | +[5-8] to Mana after each Kill | Orb, Staff, Wand | M, R, C | 63 | 55 | 50 | 121 |
| 907 | Lifeforged | +[5-8] Life after each Kill | Orb, Staff, Wand | M, R, C | 63 | 55 | 50 | 121 |
| 420 | Mechanic's | Socketed ([1-2]) | Non-Throwing Weapon, Shield, Helm, Chest | M, R, C | 10 | 7 | 30 | 122 |
| 421 | Artisan's | Socketed (3) | Non-Throwing Weapon, Shield, Helm, Chest | M, R, C | 33 | 25 | 20 | 122 |
| 766 | Artisan's | Socketed (3) | Non-Throwing Weapon, Shield, Helm, Chest | M | 33 | 25 | 20 | 122 |
| 422 | Jeweler's | Socketed (4) | Non-Throwing Weapon, Shield, Chest | M, R, C | 55 | 47 | 10 | 122 |
| 423 | Lunar | +[25-50] to Attack Rating against Demons, +[10-25]% Damage to Demons | WeaponP, Circlet | M, R, C | 3-43 | 1 | 20 | 123 |
| 804 | Lunar | +[25-50] to Attack Rating against Demons, +[10-25]% Damage to Demons | Quiver | M, R, C | 3-43 | 1 | 20 | 123 |
| 424 | Arcadian | +[51-100] to Attack Rating against Demons, +[26-50]% Damage to Demons | WeaponP, Helm | M, R, C | 15-55 | 11 | 20 | 123 |
| 805 | Arcadian | +[51-100] to Attack Rating against Demons, +[26-50]% Damage to Demons | Quiver | M, R, C | 15-55 | 11 | 20 | 123 |
| 425 | Unearthly | +[101-150] to Attack Rating against Demons, +[51-100]% Damage to Demons | WeaponP | M, R, C | 25 | 18 | 10 | 123 |
| 781 | Unearthly | +[101-150] to Attack Rating against Demons, +[51-100]% Damage to Demons | Quiver | M | 25 | 18 | 10 | 123 |
| 954 | Unearthly | +[101-150] to Attack Rating against Demons, +[51-100]% Damage to Demons | Quiver | R | 45 | 38 | 10 | 123 |
| 426 | Astral | +[151-200] to Attack Rating against Demons, +[101-150]% Damage to Demons | WeaponP | M, R, C | 35 | 26 | 10 | 123 |
| 427 | Elysian | +[201-300] to Attack Rating against Demons, +[151-200]% Damage to Demons | WeaponP | M, R, C | 45 | 33 | 10 | 123 |
| 428 | Celestial | +[301-400] to Attack Rating against Demons, +[201-300]% Damage to Demons | WeaponP | M | 55 | 41 | 10 | 123 |
| 755 | Celestial | +[301-400] to Attack Rating against Demons, +[201-300]% Damage to Demons | WeaponP | R | 55 | 41 | 10 | 123 |
| 436 | Acrobatic | +1 to Passive and Magic Skills (Amazon Only) | Gloves, Amulet, Circlet, Quiver | M, R, C | 20 | 15 | 10 | 125 |
| 437 | Gymnastic | +2 to Passive and Magic Skills (Amazon Only) | Gloves, Amulet, Circlet, Quiver | M, R, C | 40 | 30 | 10 | 125 |
| 438 | Athletic | +3 to Passive and Magic Skills (Amazon Only) | Gloves, Amulet, Circlet, Quiver | M | 60 | 45 | 10 | 125 |
| 439 | Harpoonist's | +1 to Javelin and Spear Skills (Amazon Only) | Spear, Gloves, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 440 | Spearmaiden's | +2 to Javelin and Spear Skills (Amazon Only) | Spear, Gloves, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 441 | Lancer's | +3 to Javelin and Spear Skills (Amazon Only) | Spear | M, R, C | 60 | 45 | 10 | 125 |
| 764 | Lancer's | +3 to Javelin and Spear Skills (Amazon Only) | Amazon Spear, Amazon Javelin | R | 60 | 45 | 10 | 125 |
| 768 | Lancer's | +3 to Javelin and Spear Skills (Amazon Only) | Circlet, Gloves | M | 60 | 45 | 10 | 125 |
| 777 | Lancer's | +3 to Javelin and Spear Skills (Amazon Only) | Amulet | M | 60 | 45 | 10 | 125 |
| 433 | Fletcher's | +1 to Bow and Crossbow Skills (Amazon Only) | Missile Weapon, Gloves, Circlet, Quiver, Amulet | M, R, C | 20 | 15 | 10 | 125 |
| 434 | Bowyer's | +2 to Bow and Crossbow Skills (Amazon Only) | Missile Weapon, Gloves, Circlet, Quiver, Amulet | M, R, C | 40 | 30 | 10 | 125 |
| 435 | Archer's | +3 to Bow and Crossbow Skills (Amazon Only) | Missile Weapon, Gloves, Circlet, Quiver, Amulet | M | 60 | 45 | 10 | 125 |
| 765 | Archer's | +3 to Bow and Crossbow Skills (Amazon Only) | Missile Weapon | M, R, C | 60 | 45 | 10 | 125 |
| 972 | Archer's | +3 to Bow and Crossbow Skills (Amazon Only) | Missile Weapon | R | 60 | 45 | 10 | 125 |
| 560 | Maiden's | +1 to Amazon Skill Levels | Amulet, Circlet | M, R, C | 36 | 27 | 40 | 125 |
| 562 | Maiden's | +1 to Amazon Skill Levels | Missile Weapon, Spear | M, R, C | 30 | 22 | 40 | 125 |
| 769 | Maiden's | +1 to Amazon Skill Levels | Chest, ShieldNC, HelmNC | M, R, C | 36 | 27 | 10 | 125 |
| 561 | Valkyrie's | +2 to Amazon Skill Levels | Amulet, Circlet | M, R, C | 90 | 67 | 20 | 125 |
| 563 | Valkyrie's | +2 to Amazon Skill Levels | Missile Weapon, Spear | M, R, C | 50 | 42 | 20 | 125 |
| 943 | Valkyrie's | +2 to Amazon Skill Levels | HelmNC, Chest, ShieldNC | R | 75 | 68 | 3 | 125 |
| 505 | Entrapping | +1 to Traps (Assassin Only) | Claw, Amulet, Circlet, Dagger | M, R, C | 20 | 15 | 10 | 125 |
| 506 | Trickster's | +2 to Traps (Assassin Only) | Claw, Amulet, Circlet, Dagger | M, R, C | 40 | 30 | 10 | 125 |
| 507 | Cunning | +3 to Traps (Assassin Only) | Claw, Amulet, Circlet, Dagger | M | 60 | 45 | 10 | 125 |
| 976 | Cunning | +3 to Traps (Assassin Only) | Claw, Dagger | R | 60 | 45 | 10 | 125 |
| 508 | Mentalist's | +1 to Shadow Disciplines (Assassin Only) | Claw, Amulet, HelmNC, Dagger | M, R, C | 20 | 15 | 10 | 125 |
| 509 | Psychic | +2 to Shadow Disciplines (Assassin Only) | Claw, Amulet, HelmNC, Dagger | M, R, C | 40 | 30 | 10 | 125 |
| 510 | Shadow | +3 to Shadow Disciplines (Assassin Only) | Claw, Amulet, HelmNC, Dagger | M | 60 | 45 | 10 | 125 |
| 978 | Shadow | +3 to Shadow Disciplines (Assassin Only) | Claw, Dagger | R | 60 | 45 | 10 | 125 |
| 511 | Shogukusha's | +1 to Martial Arts (Assassin Only) | Claw, Amulet, Gloves, Circlet, Dagger | M, R, C | 20 | 15 | 10 | 125 |
| 512 | Sensei's | +2 to Martial Arts (Assassin Only) | Claw, Amulet, Gloves, Circlet, Dagger | M, R, C | 40 | 30 | 10 | 125 |
| 513 | Kenshi's | +3 to Martial Arts (Assassin Only) | Claw, Amulet, Gloves, Circlet, Dagger | M | 60 | 45 | 10 | 125 |
| 977 | Kenshi's | +3 to Martial Arts (Assassin Only) | Claw, Dagger | R | 60 | 45 | 10 | 125 |
| 588 | Magekiller's | +1 to Assassin Skills | Amulet, Circlet | M, R, C | 36 | 27 | 40 | 125 |
| 590 | Magekiller's | +1 to Assassin Skills | Claw, Dagger | M, R, C | 30 | 22 | 40 | 125 |
| 775 | Magekiller's | +1 to Assassin Skills | Chest, ShieldNC, HelmNC | M, R, C | 36 | 27 | 10 | 125 |
| 589 | Witch-hunter's | +2 to Assassin Skills | Amulet, Circlet | M, R, C | 90 | 67 | 20 | 125 |
| 591 | Witch-hunter's | +2 to Assassin Skills | Claw, Dagger | M, R, C | 50 | 42 | 20 | 125 |
| 944 | Witch-hunter's | +2 to Assassin Skills | HelmNC, Chest, ShieldNC | R | 75 | 68 | 3 | 125 |
| 487 | Sounding | +1 to Warcries (Barbarian Only) | Barbarian Helm, Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Amulet | M, R, C | 20 | 15 | 10 | 125 |
| 488 | Resonant | +2 to Warcries (Barbarian Only) | Barbarian Helm, Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Amulet | M, R, C | 40 | 30 | 10 | 125 |
| 489 | Echoing | +3 to Warcries (Barbarian Only) | Barbarian Helm, Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Amulet | M | 60 | 45 | 10 | 125 |
| 980 | Echoing | +3 to Warcries (Barbarian Only) | Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC | R | 60 | 45 | 10 | 125 |
| 481 | Expert's | +1 to Combat Skills (Barbarian Only) | Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Non-Druid Helm | M, R, C | 20 | 15 | 10 | 125 |
| 482 | Veteran's | +2 to Combat Skills (Barbarian Only) | Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Non-Druid Helm, Gloves | M, R, C | 40 | 30 | 10 | 125 |
| 483 | Master's | +3 to Combat Skills (Barbarian Only) | Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Non-Druid Helm, Gloves | M | 60 | 45 | 10 | 125 |
| 979 | Master's | +3 to Combat Skills (Barbarian Only) | Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC | R | 60 | 45 | 10 | 125 |
| 484 | Fanatic | +1 to Combat Masteries (Barbarian Only) | Barbarian Helm, Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Amulet | M, R, C | 20 | 15 | 10 | 125 |
| 485 | Raging | +2 to Combat Masteries (Barbarian Only) | Barbarian Helm, Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Amulet | M, R, C | 40 | 30 | 10 | 125 |
| 486 | Furious | +3 to Combat Masteries (Barbarian Only) | Barbarian Helm, Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC, Amulet | M | 60 | 45 | 10 | 125 |
| 981 | Furious | +3 to Combat Masteries (Barbarian Only) | Axe, Tipped Mace, Hammer, Sword, Polearm, SpearNC | R | 60 | 45 | 10 | 125 |
| 578 | Slayer's | +1 to Barbarian Skill Levels | Amulet, Circlet | M, R, C | 36 | 27 | 40 | 125 |
| 580 | Slayer's | +1 to Barbarian Skill Levels | Throwing Knife, Axe, SpearNC, Sword, Hammer, Tipped Mace | M, R, C | 30 | 22 | 40 | 125 |
| 582 | Slayer's | +1 to Barbarian Skill Levels | Barbarian Helm | M, R, C | 30 | 22 | 40 | 125 |
| 773 | Slayer's | +1 to Barbarian Skill Levels | Chest, ShieldNC, Non-Druid Helm | M, R, C | 36 | 27 | 10 | 125 |
| 930 | Slayer's | +1 to Barbarian Skill Levels | JavelinNC | M, R, C | 30 | 22 | 40 | 125 |
| 579 | Berserker's | +2 to Barbarian Skill Levels | Amulet, Circlet | M, R, C | 90 | 67 | 20 | 125 |
| 581 | Berserker's | +2 to Barbarian Skill Levels | Throwing Knife, Axe, SpearNC, Sword, Hammer, Tipped Mace | M, R, C | 50 | 42 | 10 | 125 |
| 583 | Berserker's | +2 to Barbarian Skill Levels | Barbarian Helm | M, R, C | 50 | 42 | 20 | 125 |
| 931 | Berserker's | +2 to Barbarian Skill Levels | JavelinNC | M, R, C | 50 | 42 | 10 | 125 |
| 945 | Berserker's | +2 to Barbarian Skill Levels | Non-Druid Helm, Chest, ShieldNC | R | 75 | 68 | 3 | 125 |
| 493 | Trainer's | +1 to Summoning (Druid Only) | Club, Druid Helm, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 494 | Caretaker's | +2 to Summoning (Druid Only) | Club, Druid Helm, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 495 | Keeper's | +3 to Summoning (Druid Only) | Club, Druid Helm, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 975 | Keeper's | +3 to Summoning (Druid Only) | Club, Druid Helm | R | 60 | 45 | 10 | 125 |
| 496 | Spiritual | +1 to Shape Shifting (Druid Only) | Club, Druid Helm, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 497 | Feral | +2 to Shape Shifting (Druid Only) | Club, Druid Helm, Amulet, Circlet, Gloves | M, R, C | 40 | 30 | 10 | 125 |
| 498 | Communal | +3 to Shape Shifting (Druid Only) | Club, Druid Helm, Amulet, Circlet, Gloves | M | 60 | 45 | 10 | 125 |
| 973 | Communal | +3 to Shape Shifting (Druid Only) | Club, Druid Helm | R | 60 | 45 | 10 | 125 |
| 499 | Natural | +1 to Elemental (Druid Only) | Club, Druid Helm, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 500 | Terrene | +2 to Elemental (Druid Only) | Club, Druid Helm, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 501 | Gaean | +3 to Elemental (Druid Only) | Club, Druid Helm, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 974 | Gaean | +3 to Elemental (Druid Only) | Club, Druid Helm | R | 60 | 45 | 10 | 125 |
| 584 | Shaman's | +1 to Druid Skill Levels | Amulet, Circlet | M, R, C | 36 | 27 | 40 | 125 |
| 586 | Shaman's | +1 to Druid Skill Levels | Club, Druid Helm | M, R, C | 30 | 22 | 40 | 125 |
| 774 | Shaman's | +1 to Druid Skill Levels | Chest, ShieldNC, Non-Barbarian Helm | M, R, C | 36 | 27 | 10 | 125 |
| 585 | Hierophant's | +2 to Druid Skill Levels | Amulet, Circlet | M, R, C | 90 | 67 | 20 | 125 |
| 587 | Hierophant's | +2 to Druid Skill Levels | Club, Druid Helm | M, R, C | 50 | 42 | 20 | 125 |
| 946 | Hierophant's | +2 to Druid Skill Levels | Non-Barbarian Helm, Chest, ShieldNC | R | 75 | 68 | 3 | 125 |
| 463 | Graverobber's | +1 to Summoning Spells (Necromancer Only) | Wand, Necromancer Shield, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 464 | Mojo | +2 to Summoning Spells (Necromancer Only) | Wand, Necromancer Shield, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 465 | Golemlord's | +3 to Summoning Spells (Necromancer Only) | Wand, Necromancer Shield, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 965 | Golemlord's | +3 to Summoning Spells (Necromancer Only) | Wand | R | 60 | 45 | 10 | 125 |
| 460 | Fungal | +1 to Poison & Bone Spells (Necromancer Only) | Wand, Necromancer Shield, Amulet, Dagger, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 461 | Noxious | +2 to Poison & Bone Spells (Necromancer Only) | Wand, Necromancer Shield, Amulet, Dagger, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 462 | Venomous | +3 to Poison & Bone Spells (Necromancer Only) | Wand, Necromancer Shield, Amulet, Dagger, Circlet | M | 60 | 45 | 10 | 125 |
| 967 | Venomous | +3 to Poison & Bone Spells (Necromancer Only) | Wand | R | 60 | 45 | 10 | 125 |
| 570 | Summoner's | +1 to Necromancer Skill Levels | Amulet, Circlet | M, R, C | 36 | 27 | 40 | 125 |
| 572 | Summoner's | +1 to Necromancer Skill Levels | Wand, Dagger, Necromancer Shield | M, R, C | 30 | 22 | 40 | 125 |
| 771 | Summoner's | +1 to Necromancer Skill Levels | Chest, Non-Paladin Shield, HelmNC | M, R, C | 36 | 27 | 10 | 125 |
| 571 | Necromancer's | +2 to Necromancer Skill Levels | Amulet, Circlet | M, R, C | 90 | 67 | 20 | 125 |
| 573 | Necromancer's | +2 to Necromancer Skill Levels | Wand, Dagger, Necromancer Shield | M, R, C | 50 | 42 | 20 | 125 |
| 947 | Necromancer's | +2 to Necromancer Skill Levels | HelmNC, Chest, Non-Paladin Shield | R | 75 | 68 | 3 | 125 |
| 457 | Hexing | +1 to Curses (Necromancer Only) | Wand, Necromancer Shield, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 458 | Blighting | +2 to Curses (Necromancer Only) | Wand, Necromancer Shield, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 459 | Cursing | +3 to Curses (Necromancer Only) | Wand, Necromancer Shield, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 966 | Cursing | +3 to Curses (Necromancer Only) | Wand | R | 60 | 45 | 10 | 125 |
| 564 | Monk's | +1 to Paladin Skill Levels | Amulet, Circlet | M, R, C | 36 | 27 | 40 | 125 |
| 566 | Monk's | +1 to Paladin Skill Levels | Scepter, Paladin Shield | M, R, C | 30 | 22 | 40 | 125 |
| 568 | Monk's | +1 to Paladin Skill Levels | Sword, Tipped Mace, Hammer, Non-Necromancer Shield | M, R, C | 35 | 27 | 40 | 125 |
| 770 | Monk's | +1 to Paladin Skill Levels | Chest, Non-Necromancer Shield, HelmNC | M, R, C | 36 | 27 | 10 | 125 |
| 565 | Priest's | +2 to Paladin Skill Levels | Amulet, Circlet | M, R, C | 90 | 67 | 20 | 125 |
| 567 | Priest's | +2 to Paladin Skill Levels | Scepter, Paladin Shield | M, R, C | 50 | 42 | 20 | 125 |
| 569 | Priest's | +2 to Paladin Skill Levels | Sword, Tipped Mace, Hammer, Non-Necromancer Shield | M, R, C | 65 | 58 | 20 | 125 |
| 948 | Priest's | +2 to Paladin Skill Levels | HelmNC, Chest, Non-Necromancer Shield | R | 75 | 68 | 3 | 125 |
| 472 | Captain's | +1 to Offensive Auras (Paladin Only) | Scepter, Sword, Tipped Mace, Non-Necromancer Shield, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 473 | Commander's | +2 to Offensive Auras (Paladin Only) | Scepter, Sword, Tipped Mace, Non-Necromancer Shield, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 474 | Marshal's | +3 to Offensive Auras (Paladin Only) | Scepter, Sword, Tipped Mace, Non-Necromancer Shield, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 963 | Marshal's | +3 to Offensive Auras (Paladin Only) | Paladin Shield | R | 60 | 45 | 15 | 125 |
| 475 | Preserver's | +1 to Defensive Auras (Paladin Only) | Non-Necromancer Shield, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 476 | Warden's | +2 to Defensive Auras (Paladin Only) | Non-Necromancer Shield, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 477 | Guardian's | +3 to Defensive Auras (Paladin Only) | Non-Necromancer Shield, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 971 | Guardian's | +3 to Defensive Auras (Paladin Only) | Paladin Shield | R | 60 | 45 | 10 | 125 |
| 469 | Lion Branded | +1 to Combat Skills (Paladin Only) | Scepter, Sword, Tipped Mace, Non-Necromancer Shield, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 470 | Hawk Branded | +2 to Combat Skills (Paladin Only) | Scepter, Sword, Tipped Mace, Non-Necromancer Shield, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 471 | Rose Branded | +3 to Combat Skills (Paladin Only) | Scepter, Sword, Tipped Mace, Non-Necromancer Shield, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 964 | Rose Branded | +3 to Combat Skills (Paladin Only) | Paladin Shield | R | 60 | 45 | 15 | 125 |
| 574 | Angel's | +1 to Sorceress Skill Levels | Amulet, Circlet | M, R, C | 36 | 27 | 40 | 125 |
| 772 | Angel's | +1 to Sorceress Skill Levels | Chest, ShieldNC, HelmNC | M, R, C | 36 | 27 | 10 | 125 |
| 922 | Angel's | +1 to Sorceress Skill Levels | Orb | M, R, C | 30 | 22 | 40 | 125 |
| 576 | Angel's | +[1-2] to Sorceress Skill Levels | Staff | M, R, C | 30 | 22 | 40 | 125 |
| 575 | Arch-Angel's | +2 to Sorceress Skill Levels | Amulet, Circlet | M, R, C | 90 | 67 | 20 | 125 |
| 923 | Arch-Angel's | +2 to Sorceress Skill Levels | Orb | M, R, C | 50 | 42 | 20 | 125 |
| 949 | Arch-Angel's | +2 to Sorceress Skill Levels | HelmNC, Chest, ShieldNC | R | 75 | 68 | 3 | 125 |
| 577 | Arch-Angel's | +[3-4] to Sorceress Skill Levels | Staff | M, R, C | 50 | 42 | 20 | 125 |
| 448 | Sparking | +1 to Lightning Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 449 | Charged | +2 to Lightning Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 450 | Powered | +3 to Lightning Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 968 | Powered | +3 to Lightning Spells (Sorceress Only) | Staff, Orb | R | 60 | 45 | 10 | 125 |
| 445 | Burning | +1 to Fire Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 446 | Blazing | +2 to Fire Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 447 | Volcanic | +3 to Fire Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 969 | Volcanic | +3 to Fire Spells (Sorceress Only) | Staff, Orb | R | 60 | 45 | 10 | 125 |
| 451 | Chilling | +1 to Cold Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M, R, C | 20 | 15 | 10 | 125 |
| 452 | Freezing | +2 to Cold Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M, R, C | 40 | 30 | 10 | 125 |
| 453 | Glacial | +3 to Cold Spells (Sorceress Only) | Staff, Orb, Amulet, Circlet | M | 60 | 45 | 10 | 125 |
| 970 | Glacial | +3 to Cold Spells (Sorceress Only) | Staff, Orb | R | 60 | 45 | 10 | 125 |
| 813 | Snowy | Adds [6-9] to [19-30] Cold Damage (1 second chill) | Circlet | M, R, C | 25-65 | 18 | 30 | 137 |
| 541 | Snowy | Adds [20-30] to [64-101] Cold Damage (1 second chill) | WeaponP, Quiver | M, R, C | 25-65 | 18 | 30 | 137 |
| 542 | Shivering | Adds [37-56] to [115-166] Cold Damage (2 second chill) | WeaponP, Quiver | M, R, C | 35 | 26 | 20 | 137 |
| 543 | Boreal | Adds [46-62] to [131-256] Cold Damage (3 second chill) | WeaponP, Quiver | M, R, C | 50 | 40 | 10 | 137 |
| 544 | Hibernal | Adds [60-112] to [226-348] Cold Damage (4 second chill) | WeaponP, Quiver | M, R, C | 70 | 60 | 10 | 137 |
| 812 | Fiery | Adds [16-25] to [31-60] Fire Damage | Circlet | M, R, C | 25-65 | 18 | 30 | 138 |
| 545 | Fiery | Adds [28-43] to [53-103] Fire Damage | WeaponP, Quiver | M, R, C | 25-65 | 18 | 30 | 138 |
| 546 | Smoldering | Adds [47-72] to [109-161] Fire Damage | WeaponP, Quiver | M, R, C | 35 | 26 | 20 | 138 |
| 547 | Smoking | Adds [81-128] to [145-208] Fire Damage | WeaponP, Quiver | M, R, C | 47 | 37 | 10 | 138 |
| 548 | Flaming | Adds [138-204] to [224-306] Fire Damage | WeaponP, Quiver | M, R, C | 61 | 51 | 10 | 138 |
| 549 | Condensing | Adds [217-306] to [325-432] Fire Damage | WeaponP, Quiver | M, R, C | 65 | 58 | 10 | 138 |
| 550 | Static | Adds 1 to [49-120] Lightning Damage | WeaponP, Circlet, Quiver | M, R, C | 25-65 | 18 | 30 | 139 |
| 551 | Glowing | Adds 1 to [121-180] Lightning Damage | WeaponP, Quiver | M, R, C | 34 | 25 | 20 | 139 |
| 552 | Buzzing | Adds 1 to [181-260] Lightning Damage | WeaponP, Quiver | M, R, C | 46 | 36 | 10 | 139 |
| 553 | Arcing | Adds 1 to [287-396] Lightning Damage | WeaponP, Quiver | M, R, C | 60 | 50 | 10 | 139 |
| 554 | Shocking | Adds 1 to [433-576] Lightning Damage | WeaponP, Quiver | M, R, C | 65 | 57 | 10 | 139 |
| 555 | Septic | +6 Poison Damage over 2 seconds | WeaponP, Circlet, Quiver | M, R, C | 1-41 | 1 | 30 | 140 |
| 556 | Foul | +24 Poison Damage over 2 seconds | WeaponP, Quiver | M, R, C | 10-50 | 7 | 20 | 140 |
| 557 | Corrosive | +78 Poison Damage over 2 seconds | WeaponP, Quiver | M, R, C | 20 | 15 | 10 | 140 |
| 558 | Toxic | +227 Poison Damage over 2 seconds | WeaponP, Quiver | M, R, C | 35 | 26 | 10 | 140 |
| 559 | Pestilent | +385 Poison Damage over 2 seconds | WeaponP, Quiver | M, R, C | 50 | 37 | 10 | 140 |
| 814 | Virulent | +738 Poison Damage over 2 seconds | WeaponP, Quiver | M, R, C | 65 | 57 | 10 | 140 |
| 815 | Infectious | +886 Poison Damage over 2 seconds | Dagger, Scythe | M, R, C | 65 | 57 | 10 | 140 |
| 782 | Plague | +367 Poison Damage over 6 seconds | WeaponP, Quiver | M, R, C | 50 | 37 | 10 | 140 |
| 789 | Devout | +[25-50] to Attack Rating against Undead, +[10-25]% Damage to Undead | Quiver | M, R, C | 3 | 1 | 40 | 142 |
| 595 | Consecrated | +[25-75] to Attack Rating against Undead, +[25-75]% Damage to Undead | WeaponP | M, R, C | 1-41 | 1 | 40 | 142 |
| 790 | Consecrated | +[25-75] to Attack Rating against Undead, +[25-75]% Damage to Undead | Quiver | M, R, C | 15 | 11 | 40 | 142 |
| 596 | Pure | +[76-175] to Attack Rating against Undead, +[76-125]% Damage to Undead | WeaponP | M, R, C | 15 | 11 | 30 | 142 |
| 791 | Pure | +[76-175] to Attack Rating against Undead, +[76-125]% Damage to Undead | Quiver | M | 25 | 18 | 30 | 142 |
| 955 | Pure | +[76-175] to Attack Rating against Undead, +[76-125]% Damage to Undead | Quiver | R | 45 | 38 | 25 | 142 |
| 597 | Sacred | +[175-250] to Attack Rating against Undead, +[126-200]% Damage to Undead | WeaponP | M, R, C | 25 | 18 | 20 | 142 |
| 598 | Hallowed | +[251-325] to Attack Rating against Undead, +[201-275]% Damage to Undead | WeaponP | M, R, C | 35 | 27 | 10 | 142 |
| 599 | Divine | +[326-450] to Attack Rating against Undead, +[276-350]% Damage to Undead | WeaponP | M | 45 | 37 | 10 | 142 |
| 754 | Divine | +[326-450] to Attack Rating against Undead, +[276-350]% Damage to Undead | Missile Weapon | M, R, C | 45 | 37 | 10 | 142 |
| 785 | Penetrating | +[5-10]% Chance to Pierce | Quiver | M, R, C | 15 | 10 | 40 | 143 |
| 786 | Puncturing | +[11-20]% Chance to Pierce | Quiver | M, R, C | 30 | 25 | 30 | 143 |
| 787 | Piercing | +[21-30]% Chance to Pierce | Quiver | M, R, C | 45 | 40 | 20 | 143 |
| 788 | Impaling | +[31-40]% Chance to Pierce | Quiver | M | 60 | 55 | 20 | 143 |
| 806 | Cultist's | 20% Chance of Open Wounds, +[30-40] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 28-68 | 25 | 40 | 170 |
| 807 | Bloodthirster's | 20% Chance of Open Wounds, +[204-285] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 48 | 45 | 40 | 170 |
| 808 | Gorelust's | 20% Chance of Open Wounds, +[407-563] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 68 | 65 | 40 | 170 |
| 831 | Decaying | -[2-4] to Enemy Poison Resistance | Javelin, Wand, Claw | M, R, C | 10-29 | 9 | 20 | 171 |
| 832 | Festering | -[4-6] to Enemy Poison Resistance | Javelin, Wand, Claw | M, R, C | 30-59 | 26 | 20 | 171 |
| 833 | Necrotic | -[6-10] to Enemy Poison Resistance | Javelin, Wand, Claw | M, R, C | 60 | 53 | 20 | 171 |
| 828 | Crackling | -[2-4] to Enemy Lightning Resistance | Javelin, Scepter, Crystal Sword, Orb, Claw | M, R, C | 10-29 | 8 | 20 | 171 |
| 840 | Crackling | -[3-6] to Enemy Lightning Resistance | Staff, Amazon Spear | M, R, C | 10-29 | 8 | 20 | 171 |
| 829 | Jolting | -[4-6] to Enemy Lightning Resistance | Javelin, Scepter, Crystal Sword, Orb, Claw | M, R, C | 30-59 | 26 | 20 | 171 |
| 830 | Surging | -[6-10] to Enemy Lightning Resistance | Javelin, Scepter, Crystal Sword, Orb, Claw | M, R, C | 60 | 53 | 20 | 171 |
| 841 | Jolting | -[6-10] to Enemy Lightning Resistance | Staff, Amazon Spear | M, R, C | 30-59 | 26 | 20 | 171 |
| 842 | Surging | -[10-15] to Enemy Lightning Resistance | Staff, Amazon Spear | M, R, C | 60 | 53 | 20 | 171 |
| 822 | Sizzling | -[2-4] to Enemy Fire Resistance | Missile Weapon, Scepter, Crystal Sword, Orb, Claw, Druid Helm | M, R, C | 10-29 | 8 | 20 | 171 |
| 834 | Sizzling | -[3-6] to Enemy Fire Resistance | Staff | M, R, C | 10-29 | 8 | 20 | 171 |
| 823 | Singeing | -[4-6] to Enemy Fire Resistance | Missile Weapon, Scepter, Crystal Sword, Orb, Claw, Druid Helm | M, R, C | 30-59 | 26 | 20 | 171 |
| 824 | Infernal | -[6-10] to Enemy Fire Resistance | Missile Weapon, Scepter, Crystal Sword, Orb, Claw, Druid Helm | M, R, C | 60 | 53 | 20 | 171 |
| 835 | Singeing | -[6-10] to Enemy Fire Resistance | Staff | M, R, C | 30-59 | 26 | 20 | 171 |
| 836 | Infernal | -[10-15] to Enemy Fire Resistance | Staff | M, R, C | 60 | 53 | 20 | 171 |
| 825 | Frigid | -[2-4] to Enemy Cold Resistance | Missile Weapon, Scepter, Crystal Sword, Orb, Claw, Druid Helm | M, R, C | 10-29 | 8 | 20 | 171 |
| 837 | Frigid | -[3-6] to Enemy Cold Resistance | Staff | M, R, C | 10-29 | 8 | 20 | 171 |
| 826 | Frostbitten | -[4-6] to Enemy Cold Resistance | Missile Weapon, Scepter, Crystal Sword, Orb, Claw, Druid Helm | M, R, C | 30-59 | 26 | 20 | 171 |
| 827 | Subzero | -[6-10] to Enemy Cold Resistance | Missile Weapon, Scepter, Crystal Sword, Orb, Claw, Druid Helm | M, R, C | 60 | 53 | 20 | 171 |
| 838 | Frostbitten | -[6-10] to Enemy Cold Resistance | Staff | M, R, C | 30-59 | 26 | 20 | 171 |
| 839 | Subzero | -[10-15] to Enemy Cold Resistance | Staff | M, R, C | 60 | 53 | 20 | 171 |
| 735 | Blood Letting | +[1-2] Life after each Kill | Weapon, Chest, Helm, Shield, Quiver, Gloves | M, R, C | 13-53 | 12 | 30 | 200 |
| 927 | Blood Letting | +[1-2] Life after each Kill | Ring, Amulet | M, R, C | 13 | 12 | 30 | 200 |
| 737 | Blood Sucking | +[2-3] Life after each Kill | Chest, Helm, Shield, Weapon, Quiver, Gloves | M, R, C | 32 | 26 | 20 | 200 |
| 929 | Blood Sucking | +[2-3] Life after each Kill | Ring, Amulet | M, R, C | 32 | 26 | 20 | 200 |
| 736 | Murderous | +[3-5] Life after each Kill | Weapon, Chest, Helm, Shield, Quiver, Gloves | M, R, C | 51 | 44 | 10 | 200 |
| 928 | Murderous | +[3-5] Life after each Kill | Ring, Amulet | M, R, C | 51 | 44 | 10 | 200 |
| 914 | Rending | [4-7]% Deadly Strike | Gloves | M, R, C | 28 | 25 | 20 | 203 |
| 912 | Relentless | [5-10]% Deadly Strike | Non-Circlet Helm | M, R, C | 18-58 | 15 | 20 | 203 |
| 916 | Ruthless | [7-10]% Deadly Strike | Gloves | M, R, C | 38 | 35 | 20 | 203 |
| 913 | Rending | [10-15]% Deadly Strike | Non-Circlet Helm | M, R, C | 28 | 25 | 20 | 203 |
| 957 | Devastating | [10-20]% Deadly Strike | Gloves | R | 58 | 55 | 10 | 203 |
| 915 | Ruthless | [15-20]% Deadly Strike | Non-Circlet Helm | M, R, C | 38 | 35 | 20 | 203 |
| 956 | Devastating | [20-30]% Deadly Strike | Non-Circlet Helm | R | 58 | 55 | 10 | 203 |
| 919 | Shattering | [4-7]% Crushing Blow | Gloves | M, R, C | 28 | 25 | 20 | 203 |
| 917 | Cracking | [5-10]% Crushing Blow | Non-Circlet Helm | M, R, C | 18-58 | 15 | 20 | 203 |
| 921 | Sundering | [7-10]% Crushing Blow | Gloves | M, R, C | 38 | 35 | 20 | 203 |
| 918 | Shattering | [10-15]% Crushing Blow | Non-Circlet Helm | M, R, C | 28 | 25 | 20 | 203 |
| 959 | Destructive | [10-20]% Crushing Blow | Gloves | R | 58 | 55 | 10 | 203 |
| 920 | Sundering | [15-20]% Crushing Blow | Non-Circlet Helm | M, R, C | 38 | 35 | 20 | 203 |
| 958 | Destructive | [20-30]% Crushing Blow | Non-Circlet Helm | R | 58 | 55 | 10 | 203 |
| 984 | Toxinwarded | +[2-3]% to Maximum Poison Resist | Belt, Shield | M, R, C | 60 | 52 | 15 | 316 |
| 985 | Plaguemaster's | +[3-5]% to Maximum Poison Resist | Shield | M, R, C | 70 | 67 | 15 | 316 |
| 986 | Stormwarded | +[2-3]% to Maximum Lightning Resist | Belt, Shield | M, R, C | 60 | 52 | 15 | 316 |
| 987 | Tempestguard's | +[3-5]% to Maximum Lightning Resist | Shield | M, R, C | 70 | 67 | 15 | 316 |
| 982 | Heatwarded | +[2-3]% to Maximum Fire Resist | Belt, Shield | M, R, C | 60 | 52 | 15 | 316 |
| 983 | Emberlord's | +[3-5]% to Maximum Fire Resist | Shield | M, R, C | 70 | 67 | 15 | 316 |
| 988 | Frostwarded | +[2-3]% to Maximum Cold Resist | Belt, Shield | M, R, C | 60 | 52 | 15 | 316 |
| 989 | Winterlord's | +[3-5]% to Maximum Cold Resist | Shield | M, R, C | 70 | 67 | 15 | 316 |
| 950 | Vanguard's | Physical Damage Taken Reduced by [4-6]% | Non-Circlet Helm, Chest, Shield | R | 65 | 40 | 15 | 328 |
| 951 | Immortal's | Physical Damage Taken Reduced by [6-10]% | Chest, Shield | R | 70 | 56 | 15 | 328 |

### Equipment Suffixes

| ID | Affix | Attributes | Item Types | Rarity | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 115 | Health | Physical Damage Taken Reduced by 1 | Chest, Shield, Ring, Amulet, Circlet, Quiver | M, R, C | 7-47 | 5 | 40 | 1 |
| 116 | Protection | Physical Damage Taken Reduced by 2 | Ring, Amulet, Circlet, Quiver | M, R, C | 18-48 | 13 | 40 | 1 |
| 120 | Protection | Physical Damage Taken Reduced by 2 | Chest, Shield, Circlet | M, R, C | 24-64 | 18 | 40 | 1 |
| 117 | Absorption | Physical Damage Taken Reduced by 3 | Amulet, Circlet, Quiver | M, R, C | 26-66 | 19 | 40 | 1 |
| 121 | Absorption | Physical Damage Taken Reduced by 3 | Chest, Shield, Circlet, Ring | M, R, C | 32-72 | 24 | 40 | 1 |
| 118 | Life | Physical Damage Taken Reduced by 4 | Amulet, Circlet, Quiver | M, R, C | 35 | 26 | 40 | 1 |
| 122 | Life | Physical Damage Taken Reduced by [4-7] | Chest, Shield, Circlet, Ring | M, R, C | 41 | 33 | 40 | 1 |
| 123 | Anima | Physical Damage Taken Reduced by [8-15] | Chest, Shield, Circlet, Amulet | M, R, C | 51 | 43 | 40 | 1 |
| 119 | Life Everlasting | Physical Damage Taken Reduced by [10-25] | Amulet, Circlet | M | 45 | 37 | 40 | 1 |
| 979 | Life Everlasting | Physical Damage Taken Reduced by [10-25] | Shield, Chest | M, R, C | 45 | 37 | 40 | 1 |
| 124 | Warding | Magic Damage Taken Reduced by [1-2] | Chest, Shield, Ring, Amulet, Orb, Circlet, Quiver | M, R, C | 7-47 | 5 | 40 | 2 |
| 125 | Sentinel | Magic Damage Taken Reduced by [2-4] | Ring, Amulet, Orb, Circlet, Quiver | M, R, C | 18 | 12 | 40 | 2 |
| 128 | Sentinel | Magic Damage Taken Reduced by [2-4] | Chest, Shield, Circlet | M, R, C | 24-64 | 18 | 40 | 2 |
| 126 | Guarding | Magic Damage Taken Reduced by [3-6] | Amulet, Orb, Circlet, Quiver | M, R, C | 26 | 19 | 40 | 2 |
| 129 | Guarding | Magic Damage Taken Reduced by [3-6] | Chest, Shield, Circlet, Ring | M, R, C | 32 | 24 | 40 | 2 |
| 127 | Negation | Magic Damage Taken Reduced by [8-12] | Amulet, Orb, Circlet, Quiver | M, R, C | 42 | 35 | 40 | 2 |
| 130 | Negation | Magic Damage Taken Reduced by [8-12] | Chest, Shield, Circlet | M | 41 | 33 | 40 | 2 |
| 980 | Fortification | Magic Damage Taken Reduced by [12-16] | Chest, Shield | M | 61 | 53 | 30 | 2 |
| 158 | Piercing | Ignore Target's Defense | Scepter, Knife, Claw | M, R, C | 25 | 18 | 20 | 4 |
| 734 | Thorns | Attacker Takes Damage of 1 | Chest, Belt, Shield | M, R, C | 1-13 | 1 | 40 | 6 |
| 161 | Thorns | Attacker Takes Damage of [3-6] | Chest, Shield, Belt, Circlet | M, R, C | 14-54 | 10 | 40 | 6 |
| 162 | Spikes | Attacker Takes Damage of [8-12] | Chest, Shield, Belt, Circlet | M, R, C | 21-61 | 15 | 40 | 6 |
| 163 | Razors | Attacker Takes Damage of [31-40] | Chest, Shield, Circlet | M, R, C | 34-74 | 26 | 40 | 6 |
| 164 | Swords | Attacker Takes Damage of [80-160] | Chest, Shield, Circlet | M, R, C | 47 | 39 | 40 | 6 |
| 900 | Swords | Attacker Takes Damage of [200-400] | Chest, Shield, Circlet | M, R, C | 67 | 50 | 40 | 6 |
| 166 | Readiness | +10% Increased Attack Speed | WeaponP, Quiver | M, R, C | 5 | 3 | 60 | 7 |
| 167 | Alacrity | +20% Increased Attack Speed | WeaponP, Quiver | M, R, C | 25 | 17 | 60 | 7 |
| 168 | Swiftness | +30% Increased Attack Speed | Melee WeaponP, Missile Weapon | M, R, C | 34 | 26 | 60 | 7 |
| 169 | Quickness | +40% Increased Attack Speed | Melee WeaponP, Missile Weapon | M, R, C | 46 | 38 | 50 | 7 |
| 172 | Blocking | 10% Increased Chance of Blocking, +15% Faster Block Rate | Shield | M, R, C | 1 | 1 | 110 | 8 |
| 173 | Deflecting | 20% Increased Chance of Blocking, +30% Faster Block Rate | Shield | M, R, C | 11 | 8 | 90 | 8 |
| 675 | Readiness | +10% Increased Attack Speed | Gloves | M, R, C | 20 | 15 | 20 | 9 |
| 170 | Alacrity | +20% Increased Attack Speed | Gloves | M, R, C | 43 | 35 | 40 | 9 |
| 174 | Apprentice | +10% Faster Cast Rate | Ring, Amulet | M, R, C | 5 | 3 | 60 | 9 |
| 816 | Apprentice | +10% Faster Cast Rate | Chest, Shield, Circlet | M, R, C | 17 | 20 | 40 | 9 |
| 817 | Apprentice | +10% Faster Cast Rate | Gloves, Belt | M, R, C | 25 | 29 | 40 | 9 |
| 1014 | Apprentice | +10% Faster Cast Rate | Rod, Orb, Club | M, R, C | 5-36 | 3 | 60 | 9 |
| 175 | Magus | +20% Faster Cast Rate | Rod, Orb, Circlet, Club | M, R, C | 29 | 21 | 60 | 9 |
| 818 | Magus | +20% Faster Cast Rate | Chest, Shield | M, R, C | 25 | 29 | 20 | 9 |
| 1043 | Magus | +20% Faster Cast Rate | Belt, Amulet, Gloves | R | 49 | 41 | 25 | 9 |
| 978 | Archmage | +30% Faster Cast Rate | Non-Staff Rod, Orb, Club | M, R, C | 49 | 41 | 20 | 9 |
| 1041 | Archmage | +30% Faster Cast Rate | Chest, Shield | R | 49 | 41 | 10 | 9 |
| 981 | Archmage | +40% Faster Cast Rate | Staff | M, R, C | 49 | 41 | 30 | 9 |
| 735 | Frost | +1 Cold Damage | WeaponP | M, R, C | 1-3 | 1 | 40 | 10 |
| 176 | Frost | Adds 1 to [1-2] Cold Damage (2 second chill) | WeaponP, Quiver | M, R, C | 4-44 | 3 | 50 | 10 |
| 180 | Frost | Adds 1 to [3-6] Cold Damage (2 second chill) | Belt, Amulet | M, R, C | 45-85 | 37 | 20 | 10 |
| 177 | Icicle | Adds [3-4] to [12-16] Cold Damage (3 second chill) | WeaponP, Quiver | M, R, C | 13-53 | 9 | 40 | 10 |
| 178 | Glacier | Adds [14-21] to [45-71] Cold Damage (4 second chill) | WeaponP, Quiver | M, R, C | 27 | 20 | 30 | 10 |
| 179 | Winter | Adds [44-60] to [126-246] Cold Damage (6 second chill) | Melee WeaponP, Quiver | M, R, C | 45 | 37 | 20 | 10 |
| 914 | Hypothermia | Adds [63-118] to [238-365] Cold Damage (6 second chill) | Melee WeaponP, Quiver | M, R, C | 70 | 53 | 20 | 10 |
| 182 | Warmth | Half Freeze Duration | Shield, Boots, Gloves, Ring, Amulet, Circlet, Orb | M, R, C | 10 | 7 | 40 | 11 |
| 1042 | Frostward | Cannot Be Frozen | Chest, Shield | R | 52 | 47 | 5 | 11 |
| 736 | Flame | +[1-2] Fire Damage | WeaponP | M, R, C | 1-3 | 1 | 40 | 12 |
| 183 | Flame | Adds 1 to [2-5] Fire Damage | WeaponP, Quiver | M, R, C | 4-44 | 3 | 50 | 12 |
| 184 | Fire | Adds [2-8] to [12-22] Fire Damage | WeaponP, Quiver | M, R, C | 15-55 | 11 | 40 | 12 |
| 185 | Burning | Adds [20-30] to [37-72] Fire Damage | WeaponP, Quiver | M, R, C | 25-65 | 18 | 30 | 12 |
| 186 | Incineration | Adds [57-90] to [102-146] Fire Damage | Melee WeaponP, Quiver | M, R, C | 43 | 35 | 20 | 12 |
| 915 | Ashes | Adds [152-214] to [228-302] Fire Damage | Melee WeaponP, Quiver | M, R, C | 70 | 53 | 20 | 12 |
| 738 | Shock | +[1-3] Lightning Damage | WeaponP | M, R, C | 1-3 | 1 | 40 | 13 |
| 189 | Shock | Adds 1 to [3-8] Lightning Damage | WeaponP, Quiver | M, R, C | 4-44 | 3 | 50 | 13 |
| 193 | Shock | Adds 1 to [11-23] Lightning Damage | Boots, Ring, Amulet | M, R, C | 45-85 | 37 | 20 | 13 |
| 190 | Lightning | Adds 1 to [14-24] Lightning Damage | WeaponP, Quiver | M, R, C | 15-55 | 11 | 40 | 13 |
| 191 | Thunder | Adds 1 to [34-84] Lightning Damage | WeaponP, Quiver | M, R, C | 25 | 18 | 30 | 13 |
| 192 | Storms | Adds [1-6] to [85-126] Lightning Damage | Melee WeaponP, Quiver | M, R, C | 34 | 26 | 20 | 13 |
| 916 | Maelstrom | Adds [1-6] to [303-403] Lightning Damage | Melee WeaponP, Quiver | M, R, C | 70 | 53 | 20 | 13 |
| 195 | Craftsmanship | +1 to Maximum Damage | WeaponP, Ring, Amulet | M, R, C | 1-41 | 1 | 80 | 14 |
| 205 | Craftsmanship | +[1-2] to Maximum Damage | Helm | M, R, C | 1-7 | 1 | 40 | 14 |
| 196 | Quality | +2 to Maximum Damage | WeaponP | M, R, C | 4-44 | 3 | 80 | 14 |
| 206 | Craftsmanship | +[2-3] to Maximum Damage | Helm | M, R, C | 8-14 | 6 | 40 | 14 |
| 197 | Maiming | +[3-4] to Maximum Damage | WeaponP | M, R, C | 7-47 | 5 | 70 | 14 |
| 204 | Maiming | +[3-4] to Maximum Damage | Shield, Ring, Amulet | M, R, C | 42 | 34 | 40 | 14 |
| 207 | Craftsmanship | +[4-5] to Maximum Damage | Helm | M, R, C | 15-55 | 11 | 40 | 14 |
| 198 | Slaying | +[5-7] to Maximum Damage | WeaponP | M, R, C | 11-51 | 8 | 70 | 14 |
| 208 | Quality | +[6-7] to Maximum Damage | Helm | M, R, C | 23-29 | 17 | 40 | 14 |
| 209 | Quality | +[7-8] to Maximum Damage | Helm | M, R, C | 30-70 | 22 | 40 | 14 |
| 199 | Gore | +[8-10] to Maximum Damage | WeaponP | M, R, C | 14 | 10 | 60 | 14 |
| 210 | Maiming | +[9-10] to Maximum Damage | Helm | M, R, C | 37-44 | 29 | 40 | 14 |
| 211 | Maiming | +[11-12] to Maximum Damage | Helm | M, R, C | 45 | 37 | 40 | 14 |
| 200 | Carnage | +[11-14] to Maximum Damage | WeaponP | M, R, C | 19 | 14 | 60 | 14 |
| 828 | Carnage | +[11-14] to Maximum Damage | Ring, Amulet, Helm | M, R, C | 71 | 58 | 20 | 14 |
| 201 | Slaughter | +[15-20] to Maximum Damage | WeaponP | M, R, C | 25 | 18 | 50 | 14 |
| 202 | Butchery | +[21-40] to Maximum Damage | WeaponP | M, R, C | 35 | 27 | 50 | 14 |
| 203 | Evisceration | +[41-63] to Maximum Damage | WeaponP | M | 45 | 37 | 40 | 14 |
| 827 | Evisceration | +[41-63] to Maximum Damage | Missile Weapon | M, R, C | 45 | 37 | 30 | 14 |
| 1038 | Evisceration | +[41-63] to Maximum Damage | WeaponP | R | 45 | 37 | 25 | 14 |
| 223 | Worth | +[1-2] to Minimum Damage | WeaponP | M, R, C | 1-41 | 1 | 80 | 15 |
| 228 | Worth | +[2-3] to Minimum Damage | Ring, Amulet, Helm | M, R, C | 15-55 | 11 | 40 | 15 |
| 224 | Measure | +[3-4] to Minimum Damage | WeaponP | M, R, C | 12-52 | 9 | 70 | 15 |
| 229 | Measure | +[4-5] to Minimum Damage | Ring, Amulet, Helm | M, R, C | 37-77 | 29 | 40 | 15 |
| 225 | Excellence | +[5-8] to Minimum Damage | WeaponP | M, R, C | 24 | 18 | 60 | 15 |
| 230 | Excellence | +[6-9] to Minimum Damage | Ring, Amulet, Helm | M, R, C | 59 | 51 | 40 | 15 |
| 226 | Performance | +[9-14] to Minimum Damage | WeaponP | M, R, C | 48 | 40 | 50 | 15 |
| 231 | Performance | +[10-13] to Minimum Damage | Ring, Amulet, Helm | M, R, C | 60 | 50 | 20 | 15 |
| 227 | Transcendence | +[15-20] to Minimum Damage | WeaponP | M, R, C | 76 | 68 | 40 | 15 |
| 737 | Blight | +2 Poison Damage over 2 seconds | Non-Scepter WeaponP | M, R, C | 1-4 | 1 | 40 | 16 |
| 234 | Blight | +7 Poison Damage over 3 seconds | Non-Scepter WeaponP, Circlet, Quiver | M, R, C | 5-45 | 3 | 50 | 16 |
| 238 | Blight | +50 Poison Damage over 3 seconds | Ring, Amulet | M, R, C | 45-85 | 33 | 20 | 16 |
| 235 | Venom | +21 Poison Damage over 4 seconds | Non-Scepter WeaponP, Circlet, Quiver | M, R, C | 15-55 | 11 | 40 | 16 |
| 236 | Pestilence | +50 Poison Damage over 5 seconds | Non-Scepter WeaponP, Circlet, Quiver | M, R, C | 25 | 18 | 30 | 16 |
| 237 | Anthrax | +100 Poison Damage over 6 seconds | Non-Scepter WeaponP, Quiver | M, R, C | 33 | 25 | 20 | 16 |
| 730 | Dexterity | +1 to Dexterity | Boots, Gloves | M, R, C | 1-12 | 1 | 40 | 17 |
| 731 | Dexterity | +1 to Dexterity | Ring | M, R, C | 1-5 | 1 | 40 | 17 |
| 240 | Dexterity | +[1-2] to Dexterity | Amulet, Missile Weapon, Helm | M, R, C | 1-41 | 1 | 40 | 17 |
| 246 | Dexterity | +[1-2] to Dexterity | Ring, Gloves | M, R, C | 6-46 | 4 | 40 | 17 |
| 251 | Dexterity | +[2-3] to Dexterity | Chest, Boots | M, R, C | 13-53 | 9 | 30 | 17 |
| 241 | Skill | +[3-5] to Dexterity | Amulet, Missile Weapon, Quiver, Helm, Orb, Wand | M, R, C | 11-51 | 8 | 30 | 17 |
| 247 | Skill | +[3-5] to Dexterity | Ring, Gloves, Boots | M, R, C | 22 | 16 | 30 | 17 |
| 252 | Skill | +[4-5] to Dexterity | Chest | M, R, C | 34-74 | 26 | 30 | 17 |
| 242 | Accuracy | +[6-9] to Dexterity | Amulet, Missile Weapon, Quiver, Helm, Orb, Wand | M, R, C | 27 | 20 | 30 | 17 |
| 248 | Accuracy | +[6-9] to Dexterity | Ring, Gloves | M, R, C | 39 | 31 | 30 | 17 |
| 253 | Accuracy | +[6-9] to Dexterity | Chest, Boots | M, R, C | 46 | 38 | 30 | 17 |
| 243 | Precision | +[10-15] to Dexterity | Amulet, Missile Weapon, Quiver, Helm, Orb, Wand | M, R, C | 43 | 35 | 30 | 17 |
| 249 | Precision | +[10-15] to Dexterity | Ring, Gloves | M, R, C | 56 | 48 | 30 | 17 |
| 254 | Precision | +[10-15] to Dexterity | Boots, Shield | M, R, C | 60 | 52 | 30 | 17 |
| 244 | Perfection | +[16-20] to Dexterity | Amulet, Missile Weapon, Chest, Shield, Helm | M, R, C | 59 | 51 | 30 | 17 |
| 250 | Perfection | +[16-20] to Dexterity | Ring, Gloves | M | 75 | 67 | 30 | 17 |
| 245 | Nirvana | +[21-30] to Dexterity | Amulet, Missile Weapon, Helm, Shield, Chest | M, R, C | 72 | 64 | 30 | 17 |
| 262 | Balance | +10% Faster Hit Recovery | Non-Gloves Armor | M, R, C | 5-45 | 3 | 40 | 18 |
| 989 | Balance | +10% Faster Hit Recovery | Boots | M, R, C | 5 | 3 | 40 | 18 |
| 263 | Equilibrium | +17% Faster Hit Recovery | Chest, Belt, Shield, Helm | M, R, C | 9 | 6 | 40 | 18 |
| 264 | Stability | +24% Faster Hit Recovery | Chest, Belt, Helm, Shield | M, R, C | 18 | 13 | 40 | 18 |
| 739 | Regeneration | Replenish Life +4 | Amulet, Circlet | M, R, C | 1-9 | 1 | 30 | 19 |
| 269 | Regeneration | Replenish Life +[6-10] | Scepter, Belt, Ring, Amulet, Circlet | M, R, C | 10 | 7 | 40 | 19 |
| 270 | Regeneration | Replenish Life +[6-10] | Shield, Gloves | M, R, C | 40 | 30 | 40 | 19 |
| 271 | Regeneration | Replenish Life +[6-10] | Chest, Non-Scepter Weapon, Boots | M, R, C | 70 | 52 | 40 | 19 |
| 273 | Regrowth | Replenish Life +[12-18] | Belt, Ring | M, R, C | 55 | 41 | 40 | 19 |
| 272 | Regrowth | Replenish Life +[12-20] | Scepter, Amulet, Circlet | M, R, C | 17 | 12 | 40 | 19 |
| 274 | Revivification | Replenish Life +[22-30] | Scepter, Amulet, Circlet | M, R, C | 38 | 30 | 40 | 19 |
| 276 | Vileness | Prevent Monster Heal | Non-Scepter Melee WeaponP, Quiver | M, R, C | 9 | 6 | 30 | 20 |
| 277 | Greed | [25-40]% Extra Gold from Monsters | Ring, Amulet, Circlet, Quiver | M, R, C | 1 | 1 | 40 | 21 |
| 278 | Wealth | [41-80]% Extra Gold from Monsters | Boots, Gloves, Belt, Amulet, Circlet, Quiver | M, R, C | 17 | 12 | 40 | 21 |
| 286 | Chance | [5-15]% Better Chance of Getting Magic Items | Boots, Gloves, Ring, Amulet, Helm, Quiver | M, R, C | 12 | 9 | 40 | 22 |
| 287 | Fortune | [16-25]% Better Chance of Getting Magic Items | Boots, Gloves, Amulet, Helm, Quiver | M, R, C | 16 | 12 | 40 | 22 |
| 288 | Fortune | [16-25]% Better Chance of Getting Magic Items | Ring | M, R, C | 42 | 31 | 20 | 22 |
| 289 | Luck | [26-35]% Better Chance of Getting Magic Items | Boots, Amulet, Circlet, Quiver | M | 26 | 19 | 40 | 22 |
| 740 | Energy | +1 to Energy | Amulet, Orb, Wand, Staff, Helm, Ring | M, R, C | 1-4 | 1 | 40 | 23 |
| 293 | Energy | +[1-3] to Energy | Amulet, Orb, Wand, Staff, Helm, Chest | M, R, C | 1-41 | 1 | 40 | 23 |
| 299 | Energy | +[1-3] to Energy | Ring | M, R, C | 7-47 | 5 | 40 | 23 |
| 304 | Energy | +[1-3] to Energy | Helm, Scepter | M, R, C | 4-44 | 3 | 30 | 23 |
| 983 | Energy | +[1-3] to Energy | Shield | M, R, C | 1-41 | 1 | 40 | 23 |
| 294 | Mind | +[4-6] to Energy | Quiver, Orb, Wand, Staff, Helm, Chest | M, R, C | 7-47 | 3 | 40 | 23 |
| 300 | Mind | +[4-6] to Energy | Ring, Amulet | M, R, C | 13 | 9 | 30 | 23 |
| 305 | Mind | +[4-6] to Energy | Helm, Scepter | M, R, C | 10-50 | 7 | 30 | 23 |
| 984 | Mind | +[4-6] to Energy | Shield | M, R, C | 7-47 | 3 | 40 | 23 |
| 295 | Brilliance | +[7-10] to Energy | Amulet, Orb, Wand, Staff, Quiver, Helm | M, R, C | 13 | 9 | 30 | 23 |
| 301 | Brilliance | +[7-10] to Energy | Ring | M, R, C | 21 | 16 | 30 | 23 |
| 306 | Brilliance | +[7-10] to Energy | Helm, Scepter | M, R, C | 16 | 12 | 30 | 23 |
| 985 | Brilliance | +[7-10] to Energy | Chest, Shield | M, R, C | 13 | 9 | 30 | 23 |
| 296 | Sorcery | +[11-15] to Energy | Amulet, Orb, Wand, Staff, Quiver, Helm | M, R, C | 21 | 16 | 30 | 23 |
| 302 | Sorcery | +[11-15] to Energy | Ring | M, R, C | 31 | 23 | 30 | 23 |
| 307 | Sorcery | +[11-15] to Energy | Helm, Scepter | M | 26 | 21 | 30 | 23 |
| 986 | Sorcery | +[11-15] to Energy | Chest, Shield | M, R, C | 21 | 16 | 30 | 23 |
| 297 | Wizardry | +[16-20] to Energy | Amulet, Orb, Wand, Staff, Helm, Chest | M, R, C | 31 | 23 | 30 | 23 |
| 303 | Wizardry | +[16-20] to Energy | Ring | M | 41 | 33 | 30 | 23 |
| 987 | Wizardry | +[16-20] to Energy | Shield | M, R, C | 31 | 23 | 30 | 23 |
| 298 | Enlightenment | +[21-30] to Energy | Amulet, Orb, Wand, Staff, Helm, Chest | M, R, C | 41 | 33 | 30 | 23 |
| 988 | Enlightenment | +[21-30] to Energy | Shield | M, R, C | 41 | 33 | 30 | 23 |
| 309 | Bear | Knockback | Melee Weapon | M, R, C | 8 | 6 | 30 | 24 |
| 834 | Bear | Knockback | Quiver | M, R, C | 30 | 24 | 20 | 24 |
| 741 | Light | +1 to Light Radius, +10 to Attack Rating | Ring, Amulet | M, R, C | 1-5 | 1 | 40 | 25 |
| 310 | Light | +1 to Light Radius, +[15-30] to Attack Rating | Armor, Rod, Ring, Amulet, Quiver | M, R, C | 6-46 | 4 | 10 | 25 |
| 311 | Radiance | +3 to Light Radius, +[30-60] to Attack Rating | Ring, Amulet | M, R, C | 15 | 11 | 10 | 25 |
| 850 | Radiance | +3 to Light Radius, +[30-60] to Attack Rating | Scepter, Missile Weapon, Helm, Chest, Quiver | M, R, C | 15-55 | 11 | 10 | 25 |
| 822 | Clarity | +4 to Light Radius, +[60-120] to Attack Rating | Scepter, Missile Weapon, Amulet, Helm, Chest, Ring | M, R, C | 25 | 21 | 10 | 25 |
| 824 | Dawn | +5 to Light Radius, 10% Bonus to Attack Rating | Scepter, Missile Weapon, Gloves, Ring, Amulet, Helm, Chest | M, R, C | 27 | 22 | 10 | 25 |
| 312 | Sun | +5 to Light Radius, [10-20]% Bonus to Attack Rating | Scepter, Missile Weapon, Gloves, Ring, Amulet, Helm, Chest | M, R, C | 17 | 12 | 10 | 25 |
| 823 | Divinity | +5 to Light Radius, +[120-240] to Attack Rating | Scepter, Missile Weapon, Amulet, Chest | M, R, C | 50 | 42 | 10 | 25 |
| 855 | Dawn | +[5-8] to Light Radius, 10% Bonus to Attack Rating | Scepter, Missile Weapon, Gloves, Ring, Amulet, Helm, Chest | M, R, C | 34 | 26 | 10 | 25 |
| 313 | Jackal | +[1-5] to Life | Chest, Belt, Amulet, Barbarian Helm, Circlet | M, R, C | 1-41 | 1 | 30 | 26 |
| 321 | Jackal | +[1-5] to Life | Shield, Druid Helm | M, R, C | 4-44 | 3 | 30 | 26 |
| 327 | Jackal | +[1-5] to Life | Club, Hammer, Tipped Mace, Ring, Helm | M, R, C | 8-48 | 6 | 30 | 26 |
| 314 | Fox | +[6-10] to Life | Chest, Belt, Amulet, Barbarian Helm, Circlet, Quiver | M, R, C | 7-47 | 5 | 30 | 26 |
| 322 | Fox | +[6-10] to Life | Shield, Druid Helm | M, R, C | 11-51 | 8 | 30 | 26 |
| 328 | Fox | +[6-10] to Life | Club, Hammer, Tipped Mace, Helm | M, R, C | 17-57 | 13 | 30 | 26 |
| 851 | Fox | +[6-10] to Life | Ring | M, R, C | 17 | 13 | 30 | 26 |
| 315 | Wolf | +[11-20] to Life | Chest, Quiver, Barbarian Helm, Circlet | M, R, C | 15-55 | 11 | 30 | 26 |
| 323 | Wolf | +[11-20] to Life | Shield, Druid Helm | M, R, C | 27-67 | 20 | 30 | 26 |
| 329 | Wolf | +[11-20] to Life | Club, Hammer, Tipped Mace, Helm | M, R, C | 34-74 | 26 | 30 | 26 |
| 853 | Wolf | +[11-20] to Life | Belt, Amulet | M, R, C | 15 | 11 | 30 | 26 |
| 854 | Wolf | +[11-20] to Life | Ring | M, R, C | 34 | 26 | 30 | 26 |
| 316 | Tiger | +[21-30] to Life | Chest, Belt, Amulet, Barbarian Helm, Circlet, Quiver | M, R, C | 20 | 15 | 30 | 26 |
| 324 | Tiger | +[21-30] to Life | Shield, Druid Helm | M, R, C | 43 | 35 | 30 | 26 |
| 330 | Tiger | +[21-30] to Life | Club, Hammer, Tipped Mace, Ring, Helm | M, R, C | 51 | 43 | 30 | 26 |
| 317 | Mammoth | +[31-40] to Life | Chest, Belt, Amulet, Barbarian Helm, Circlet, Quiver | M, R, C | 25 | 18 | 30 | 26 |
| 325 | Mammoth | +[31-40] to Life | Shield, Druid Helm | M, R, C | 59 | 51 | 30 | 26 |
| 331 | Mammoth | +[31-40] to Life | Club, Hammer, Tipped Mace, Ring, Helm | M, R, C | 68 | 60 | 30 | 26 |
| 318 | Colosuss | +[41-60] to Life | Chest, Belt, Amulet, Barbarian Helm, Circlet | M, R, C | 30 | 22 | 30 | 26 |
| 326 | Colosuss | +[41-60] to Life | Shield, Druid Helm | M, R, C | 75 | 67 | 30 | 26 |
| 319 | Squid | +[61-80] to Life | Amulet | M | 40 | 30 | 30 | 26 |
| 819 | Squid | +[61-80] to Life | Chest, Belt, Barbarian Helm, Circlet, Shield | M, R, C | 40 | 30 | 30 | 26 |
| 1039 | Squid | +[61-80] to Life | Amulet | R | 40 | 30 | 20 | 26 |
| 320 | Whale | +[81-100] to Life | Amulet | M | 50 | 37 | 30 | 26 |
| 820 | Whale | +[81-100] to Life | Chest, Belt, Barbarian Helm, Circlet, Shield | M, R, C | 50 | 37 | 30 | 26 |
| 742 | Leech | [2-3]% Life Stolen per Hit | Amulet | M, R, C | 24 | 20 | 20 | 27 |
| 358 | Leech | 3% Life Stolen per Hit | Gloves | M, R, C | 34 | 26 | 40 | 27 |
| 355 | Leech | [3-4]% Life Stolen per Hit | Ring, Helm | M, R, C | 14 | 10 | 40 | 27 |
| 352 | Leech | [4-5]% Life Stolen per Hit | WeaponP, Quiver | M, R, C | 6 | 4 | 70 | 27 |
| 743 | Locust | [4-5]% Life Stolen per Hit | Amulet | M, R, C | 57 | 45 | 20 | 27 |
| 356 | Locust | [5-6]% Life Stolen per Hit | Ring, Helm | M, R, C | 47 | 35 | 40 | 27 |
| 744 | Lamprey | 6% Life Stolen per Hit | Amulet | M, R, C | 75 | 63 | 20 | 27 |
| 353 | Locust | [6-7]% Life Stolen per Hit | Melee WeaponP, Quiver | M, R, C | 20 | 15 | 70 | 27 |
| 835 | Lamprey | [6-9]% Life Stolen per Hit | Quiver | M | 55 | 43 | 70 | 27 |
| 357 | Lamprey | [7-8]% Life Stolen per Hit | Ring, Circlet | M, R, C | 60 | 52 | 40 | 27 |
| 354 | Lamprey | [8-9]% Life Stolen per Hit | Melee WeaponP | M, R, C | 55 | 43 | 70 | 27 |
| 745 | Bat | [2-3]% Mana Stolen per Hit | Ring | M, R, C | 25 | 21 | 20 | 28 |
| 365 | Bat | 3% Mana Stolen per Hit | Gloves | M, R, C | 35 | 27 | 40 | 28 |
| 362 | Bat | [3-4]% Mana Stolen per Hit | Amulet, Helm | M, R, C | 15 | 11 | 40 | 28 |
| 359 | Bat | [4-5]% Mana Stolen per Hit | WeaponP, Quiver | M, R, C | 7 | 4 | 70 | 28 |
| 746 | Wraith | [4-5]% Mana Stolen per Hit | Ring | M, R, C | 58 | 46 | 20 | 28 |
| 363 | Wraith | [5-6]% Mana Stolen per Hit | Amulet, Helm | M, R, C | 58 | 40 | 40 | 28 |
| 747 | Vampire | 6% Mana Stolen per Hit | Ring | M, R, C | 76 | 64 | 20 | 28 |
| 360 | Wraith | [6-7]% Mana Stolen per Hit | Melee WeaponP, Quiver | M, R, C | 21 | 16 | 70 | 28 |
| 836 | Vampire | [6-9]% Mana Stolen per Hit | Quiver | M | 56 | 48 | 70 | 28 |
| 364 | Vampire | [7-8]% Mana Stolen per Hit | Amulet, Circlet | M, R, C | 60 | 53 | 40 | 28 |
| 361 | Vampire | [8-9]% Mana Stolen per Hit | Melee WeaponP | M, R, C | 56 | 48 | 70 | 28 |
| 368 | Remedy | Poison Length Reduced by 25% | Armor, Ring, Amulet, Quiver | M, R, C | 7 | 5 | 30 | 29 |
| 367 | Amelioration | Poison Length Reduced by 50% | Chest, Shield, Amulet, Circlet, Quiver | M, R, C | 18 | 13 | 30 | 29 |
| 366 | Defiance | Poison Length Reduced by 75% | Chest, Shield, Amulet, Circlet, Quiver | M, R, C | 25 | 18 | 20 | 29 |
| 370 | Ease | Requirements -20% | Chest, WeaponPS, Shield | M, R, C | 15 | 11 | 30 | 30 |
| 369 | Simplicity | Requirements -30% | Chest, WeaponPS, Shield | M, R, C | 25 | 18 | 20 | 30 |
| 732 | Strength | +1 to Strength | Gloves | M, R, C | 1-11 | 1 | 40 | 31 |
| 733 | Strength | +1 to Strength | Ring | M, R, C | 1-4 | 1 | 40 | 31 |
| 372 | Strength | +[1-2] to Strength | Amulet, Belt, Club, Hammer, Helm | M, R, C | 1-41 | 1 | 40 | 31 |
| 378 | Strength | +[1-2] to Strength | Ring, Rod, Tipped Mace, Orb | M, R, C | 5-45 | 3 | 40 | 31 |
| 383 | Strength | +[1-2] to Strength | Non-Blunt Melee Weapon, Gloves, Shield, Chest | M, R, C | 12-52 | 8 | 30 | 31 |
| 373 | Might | +[3-5] to Strength | Quiver, Belt, Club, Hammer, Helm | M, R, C | 10-50 | 8 | 30 | 31 |
| 379 | Might | +[3-5] to Strength | Chest, Rod, Tipped Mace, Orb | M, R, C | 21-61 | 15 | 30 | 31 |
| 384 | Might | +[3-5] to Strength | Non-Blunt Melee Weapon, Shield, Chest | M, R, C | 33-73 | 25 | 30 | 31 |
| 852 | Might | +[3-5] to Strength | Amulet, Ring, Gloves | M, R, C | 10 | 8 | 30 | 31 |
| 374 | Ox | +[6-9] to Strength | Amulet, Belt, Club, Hammer, Quiver, Helm | M, R, C | 26 | 19 | 30 | 31 |
| 380 | Ox | +[6-9] to Strength | Ring, Rod, Tipped Mace, Chest, Orb | M, R, C | 38 | 30 | 30 | 31 |
| 385 | Ox | +[6-9] to Strength | Non-Blunt Melee Weapon, Gloves, Shield, Chest | M, R, C | 45 | 37 | 30 | 31 |
| 375 | Giant | +[10-15] to Strength | Amulet, Belt, Club, Hammer, Quiver, Helm | M, R, C | 42 | 34 | 30 | 31 |
| 381 | Giant | +[10-15] to Strength | Ring, Scepter, Tipped Mace, Chest, Shield | M, R, C | 55 | 47 | 30 | 31 |
| 386 | Giant | +[10-15] to Strength | Non-Blunt Melee Weapon, Gloves | M, R, C | 59 | 51 | 30 | 31 |
| 376 | Titan | +[16-20] to Strength | Amulet, Belt, Club, Hammer, Helm | M, R, C | 58 | 50 | 30 | 31 |
| 382 | Titan | +[16-20] to Strength | Ring, Scepter, Tipped Mace, Chest, Shield | M, R, C | 74 | 66 | 30 | 31 |
| 377 | Atlas | +[21-30] to Strength | Amulet, Belt, Club, Hammer, Helm, Shield | M, R, C | 71 | 63 | 30 | 31 |
| 982 | Atlas | +[21-30] to Strength | Chest | M, R, C | 71 | 63 | 30 | 31 |
| 394 | Pacing | +10% Faster Run/Walk | Boots | M, R, C | 12 | 8 | 50 | 35 |
| 825 | Pacing | +10% Faster Run/Walk | Amazon Weapon, Quiver | M, R, C | 12 | 8 | 40 | 35 |
| 1015 | Pacing | +10% Faster Run/Walk | Circlet | M, R, C | 12 | 8 | 30 | 35 |
| 395 | Haste | +20% Faster Run/Walk | Boots | M, R, C | 22 | 16 | 60 | 35 |
| 826 | Haste | +20% Faster Run/Walk | Amazon Weapon, Quiver | M, R, C | 22 | 16 | 40 | 35 |
| 1016 | Haste | +20% Faster Run/Walk | Circlet | M, R, C | 22 | 16 | 40 | 35 |
| 396 | Speed | +30% Faster Run/Walk | Boots | M, R, C | 37 | 29 | 40 | 35 |
| 1017 | Speed | +30% Faster Run/Walk | Circlet | M, R, C | 37 | 29 | 40 | 35 |
| 398 | Acceleration | +40% Faster Run/Walk | Boots | M | 51 | 43 | 40 | 35 |
| 1040 | Acceleration | +40% Faster Run/Walk | Boots | R | 51 | 43 | 10 | 35 |
| 397 | Traveling | +30% Faster Run/Walk, [80-90]% Slower Stamina Drain | Boots | M, R, C | 65 | 57 | 40 | 35 |
| 402 | Self-Repair | Repairs 1 Durability in 33 seconds | Non-Throwing Melee WeaponPS, Armor | M, R, C | 3 | 1 | 30 | 37 |
| 403 | Fast Repair | Repairs 1 Durability in 20 seconds | Non-Throwing Melee WeaponPS, Armor | M, R, C | 20 | 12 | 20 | 37 |
| 404 | Ages | Indestructible | Non-Throwing Melee WeaponPS, Armor | M | 50 | 42 | 10 | 39 |
| 408 | Memory | +[0-74] to Mana (+0.75 per Level) | Circlet, Amulet, Druid Helm | M, R, C | 20 | 1 | 10 | 41 |
| 407 | Kraken | +[0-74] to Life (+0.75 per Level) | Amulet | M | 20 | 1 | 10 | 41 |
| 821 | Kraken | +[0-74] to Life (+0.75 per Level) | Chest, Druid Helm, Barbarian Helm, Shield | M, R, C | 20 | 1 | 10 | 41 |
| 409 | Elephant | +[0-49] to Life (+0.5 per Level), +[0-24] to Mana (+0.25 per Level) | Circlet, Druid Helm | M, R, C | 37 | 7 | 20 | 41 |
| 421 | Charged Shield | 10% Chance to Cast Level 3 Charged Bolt when Struck | Armor, Ring, Amulet | M, R, C | 6 | 4 | 10 | 44 |
| 422 | Charged Shield | 12% Chance to Cast Level 4 Charged Bolt when Struck | Armor, Ring, Amulet | M, R, C | 16 | 12 | 10 | 44 |
| 423 | Charged Shield | 14% Chance to Cast Level 5 Charged Bolt when Struck | Armor, Ring, Amulet | M, R, C | 26 | 19 | 10 | 44 |
| 428 | Frost Shield | 5% Chance to Cast Level 3 Frost Nova when Struck | Armor, Amulet | M, R, C | 12 | 9 | 10 | 44 |
| 434 | Nova Shield | 10% Chance to Cast Level 3 Nova when Struck | Armor, Ring | M, R, C | 18 | 13 | 10 | 44 |
| 435 | Nova Shield | 12% Chance to Cast Level 4 Nova when Struck | Armor, Ring | M, R, C | 28 | 21 | 10 | 44 |
| 436 | Nova Shield | 14% Chance to Cast Level 5 Nova when Struck | Armor, Ring | M, R, C | 38 | 28 | 10 | 44 |
| 454 | Hydra Shield | 10% Chance to Cast Level 3 Hydra when Struck | Amulet | M, R, C | 40 | 30 | 10 | 44 |
| 418 | Firebolts | 10% Chance to Cast Level 8 Firebolt on Striking | Melee WeaponP | M, R, C | 16-36 | 12 | 10 | 44 |
| 883 | Charged Bolt | 20% Chance to Cast Level 18 Charged Bolt on Striking | WeaponP | M, R, C | 36-56 | 27 | 10 | 44 |
| 884 | Charged Bolt | 20% Chance to Cast Level 24 Charged Bolt on Striking | WeaponP | M, R, C | 56-76 | 42 | 10 | 44 |
| 885 | Charged Bolt | 20% Chance to Cast Level 30 Charged Bolt on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 889 | Frost Nova | 18% Chance to Cast Level 18 Frost Nova on Striking | WeaponP | M, R, C | 36-56 | 27 | 10 | 44 |
| 890 | Frost Nova | 18% Chance to Cast Level 24 Frost Nova on Striking | WeaponP | M, R, C | 56-76 | 42 | 10 | 44 |
| 891 | Frost Nova | 18% Chance to Cast Level 30 Frost Nova on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 859 | Fireball | 16% Chance to Cast Level 18 Fireball on Striking | WeaponP | M, R, C | 36 | 27 | 10 | 44 |
| 860 | Fireball | 16% Chance to Cast Level 24 Fireball on Striking | WeaponP | M, R, C | 56 | 42 | 10 | 44 |
| 861 | Fireball | 16% Chance to Cast Level 30 Fireball on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 432 | Nova | 10% Chance to Cast Level 3 Nova on Striking | Melee WeaponP | M, R, C | 12-36 | 9 | 10 | 44 |
| 433 | Nova | 12% Chance to Cast Level 4 Nova on Striking | Melee WeaponP | M, R, C | 18-36 | 14 | 10 | 44 |
| 871 | Nova | 16% Chance to Cast Level 18 Nova on Striking | WeaponP | M, R, C | 36-56 | 27 | 10 | 44 |
| 872 | Nova | 16% Chance to Cast Level 24 Nova on Striking | WeaponP | M, R, C | 56-76 | 42 | 10 | 44 |
| 873 | Nova | 16% Chance to Cast Level 30 Nova on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 865 | Lightning | 16% Chance to Cast Level 18 Lightning on Striking | WeaponP | M, R, C | 36-56 | 27 | 10 | 44 |
| 866 | Lightning | 16% Chance to Cast Level 24 Lightning on Striking | WeaponP | M, R, C | 56-76 | 42 | 10 | 44 |
| 867 | Lightning | 16% Chance to Cast Level 30 Lightning on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 877 | Chain Lightning | 14% Chance to Cast Level 18 Chain Lightning on Striking | WeaponP | M, R, C | 36-56 | 27 | 10 | 44 |
| 878 | Chain Lightning | 14% Chance to Cast Level 24 Chain Lightning on Striking | WeaponP | M, R, C | 56-76 | 42 | 10 | 44 |
| 879 | Chain Lightning | 14% Chance to Cast Level 30 Chain Lightning on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 895 | Ice Barrage | 12% Chance to Cast Level 18 Ice Barrage on Striking | WeaponP | M, R, C | 36-56 | 27 | 10 | 44 |
| 896 | Ice Barrage | 12% Chance to Cast Level 24 Ice Barrage on Striking | WeaponP | M, R, C | 56-76 | 42 | 10 | 44 |
| 897 | Ice Barrage | 12% Chance to Cast Level 30 Ice Barrage on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 662 | Damage Amplification | 8% Chance to Cast Level 11 Amplify Damage on Striking | WeaponP | M, R, C | 15-55 | 15 | 10 | 44 |
| 898 | Damage Amplification | 10% Chance to Cast Level 19 Amplify Damage on Striking | WeaponP | M, R, C | 36-76 | 27 | 10 | 44 |
| 899 | Damage Amplification | 12% Chance to Cast Level 27 Amplify Damage on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 907 | Lower Resist | 8% Chance to Cast Level 1 Lower Resist on Striking | WeaponP | M, R, C | 15-55 | 15 | 10 | 44 |
| 908 | Lower Resist | 10% Chance to Cast Level 1 Lower Resist on Striking | WeaponP | M, R, C | 36-76 | 27 | 10 | 44 |
| 909 | Lower Resist | 12% Chance to Cast Level 6 Lower Resist on Striking | WeaponP | M, R, C | 76 | 57 | 10 | 44 |
| 880 | Charged Bolt | 18% Chance to Cast Level 18 Charged Bolt on Casting | Staff | M, R, C | 36-56 | 27 | 10 | 44 |
| 881 | Charged Bolt | 18% Chance to Cast Level 24 Charged Bolt on Casting | Staff | M, R, C | 56-76 | 42 | 10 | 44 |
| 882 | Charged Bolt | 18% Chance to Cast Level 30 Charged Bolt on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 886 | Frost Nova | 16% Chance to Cast Level 18 Frost Nova on Casting | Staff | M, R, C | 36-56 | 27 | 10 | 44 |
| 887 | Frost Nova | 16% Chance to Cast Level 24 Frost Nova on Casting | Staff | M, R, C | 56-76 | 42 | 10 | 44 |
| 888 | Frost Nova | 16% Chance to Cast Level 30 Frost Nova on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 856 | Fireball | 14% Chance to Cast Level 18 Fireball on Casting | Staff | M, R, C | 36 | 27 | 10 | 44 |
| 857 | Fireball | 14% Chance to Cast Level 24 Fireball on Casting | Staff | M, R, C | 56 | 42 | 10 | 44 |
| 858 | Fireball | 14% Chance to Cast Level 30 Fireball on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 868 | Nova | 14% Chance to Cast Level 18 Nova on Casting | Staff | M, R, C | 36-56 | 27 | 10 | 44 |
| 869 | Nova | 14% Chance to Cast Level 24 Nova on Casting | Staff | M, R, C | 56-76 | 42 | 10 | 44 |
| 870 | Nova | 14% Chance to Cast Level 30 Nova on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 862 | Lightning | 14% Chance to Cast Level 18 Lightning on Casting | Staff | M, R, C | 36-56 | 27 | 10 | 44 |
| 863 | Lightning | 14% Chance to Cast Level 24 Lightning on Casting | Staff | M, R, C | 56-76 | 42 | 10 | 44 |
| 864 | Lightning | 14% Chance to Cast Level 30 Lightning on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 874 | Chain Lightning | 12% Chance to Cast Level 18 Chain Lightning on Casting | Staff | M, R, C | 36-56 | 27 | 10 | 44 |
| 875 | Chain Lightning | 12% Chance to Cast Level 24 Chain Lightning on Casting | Staff | M, R, C | 56-76 | 42 | 10 | 44 |
| 876 | Chain Lightning | 12% Chance to Cast Level 30 Chain Lightning on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 892 | Ice Barrage | 10% Chance to Cast Level 18 Ice Barrage on Casting | Staff | M, R, C | 36-56 | 27 | 10 | 44 |
| 893 | Ice Barrage | 10% Chance to Cast Level 24 Ice Barrage on Casting | Staff | M, R, C | 56-76 | 42 | 10 | 44 |
| 894 | Ice Barrage | 10% Chance to Cast Level 30 Ice Barrage on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 904 | Damage Amplification | 8% Chance to Cast Level 11 Amplify Damage on Casting | Staff | M, R, C | 15-55 | 15 | 10 | 44 |
| 905 | Damage Amplification | 10% Chance to Cast Level 19 Amplify Damage on Casting | Staff | M, R, C | 36-76 | 27 | 10 | 44 |
| 906 | Damage Amplification | 12% Chance to Cast Level 27 Amplify Damage on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 910 | Lower Resist | 8% Chance to Cast Level 1 Lower Resist on Casting | Staff | M, R, C | 15-55 | 15 | 10 | 44 |
| 911 | Lower Resist | 10% Chance to Cast Level 1 Lower Resist on Casting | Staff | M, R, C | 36-76 | 27 | 10 | 44 |
| 912 | Lower Resist | 12% Chance to Cast Level 6 Lower Resist on Casting | Staff | M, R, C | 76 | 57 | 10 | 44 |
| 511 | Telekinesis | Level 5 Telekinesis (32 charges) | Ring | M, R, C | 24 | 24 | 10 | 44 |
| 533 | Teleportation | Level [1-3] Teleport ([22-27] charges) | Amulet, Circlet | M, R, C | 48 | 48 | 10 | 44 |
| 532 | Teleportation | Level [1-6] Teleport ([33-52] charges) | Staff | M, R, C | 24 | 24 | 10 | 44 |
| 579 | Life Tap | Level 1 Life Tap ([22-27] charges) | Axe | M, R, C | 48 | 48 | 10 | 44 |
| 578 | Life Tap | Level 1 Life Tap ([67-105] charges) | Wand, Knife, Necromancer Shield | M, R, C | 24 | 24 | 10 | 44 |
| 594 | Lower Resistance | Level 15 Lower Resist ([28-82] charges) | Wand, Knife, Necromancer Shield | M, R, C | 36 | 36 | 10 | 44 |
| 595 | Lower Resistance | Level 15 Lower Resist ([28-82] charges) | Staff | M, R, C | 72 | 72 | 10 | 44 |
| 798 | Defending | Physical Damage Taken Reduced by [5-10]% | Belt, Helm | M, R, C | 65 | 40 | 20 | 251 |
| 797 | Defending | Physical Damage Taken Reduced by [8-14]% | Chest, Shield | M, R, C | 45 | 20 | 30 | 251 |
| 1037 | Protecting | Physical Damage Taken Reduced by [10-15]% | Non-Circlet Helm | M, R, C | 65 | 40 | 20 | 251 |
| 799 | Protecting | Physical Damage Taken Reduced by [14-20]% | Chest, Shield | M, R, C | 65 | 40 | 20 | 251 |
| 800 | Guardianship | Physical Damage Taken Reduced by [20-25]% | Chest, Shield | M, R, C | 70 | 56 | 10 | 251 |
| 801 | Savagery | [5-10]% Deadly Strike | WeaponP, Quiver | M, R, C | 18-58 | 15 | 20 | 252 |
| 802 | Devastation | [10-15]% Deadly Strike | WeaponP, Quiver | M, R, C | 28-68 | 25 | 20 | 252 |
| 803 | Havoc | [15-20]% Deadly Strike | WeaponP, Quiver | M, R, C | 38 | 35 | 20 | 252 |
| 804 | Destruction | [20-25]% Deadly Strike | WeaponP, Quiver | M, R, C | 48 | 45 | 20 | 252 |
| 805 | Desolation | [25-30]% Deadly Strike | WeaponP, Quiver | M, R, C | 58 | 55 | 20 | 252 |
| 811 | Chipping | [5-10]% Crushing Blow | WeaponP, Quiver | M, R, C | 18-58 | 15 | 20 | 252 |
| 812 | Crumbling | [10-15]% Crushing Blow | WeaponP, Quiver | M, R, C | 28-68 | 25 | 20 | 252 |
| 813 | Breaking | [15-20]% Crushing Blow | WeaponP, Quiver | M, R, C | 38 | 35 | 20 | 252 |
| 814 | Crushing | [20-25]% Crushing Blow | WeaponP, Quiver | M, R, C | 48 | 45 | 20 | 252 |
| 815 | Pulverizing | [25-30]% Crushing Blow | WeaponP, Quiver | M, R, C | 58 | 55 | 20 | 252 |
| 806 | Bleeding | 10% Chance of Open Wounds, +[8-12] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 18-58 | 15 | 20 | 252 |
| 807 | Siphoning | 10% Chance of Open Wounds, +[15-20] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 28-68 | 25 | 20 | 252 |
| 808 | Gory | 10% Chance of Open Wounds, +[33-46] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 38 | 35 | 20 | 252 |
| 809 | Sanguinary | 10% Chance of Open Wounds, +[122-172] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 48 | 45 | 20 | 252 |
| 810 | Hematic | 10% Chance of Open Wounds, +[235-325] Open Wounds Damage per Second | WeaponP, Quiver | M, R, C | 58 | 55 | 20 | 252 |
| 1008 | Disease | +[2-6]% to Poison Skill Damage | Wand | M, R, C | 14 | 14 | 40 | 319 |
| 1009 | Contagion | +[6-12]% to Poison Skill Damage | Wand | M, R, C | 30 | 28 | 40 | 319 |
| 1010 | Pox | +[12-20]% to Poison Skill Damage | Wand | M, R, C | 52 | 47 | 20 | 319 |
| 1011 | Oracle | +[2-6]% to Magic Skill Damage | Wand | M, R, C | 14 | 14 | 40 | 319 |
| 1012 | Warlock | +[6-12]% to Magic Skill Damage | Wand | M, R, C | 30 | 28 | 40 | 319 |
| 1013 | Eldritch | +[12-20]% to Magic Skill Damage | Wand | M, R, C | 52 | 47 | 20 | 319 |
| 990 | Overcharge | +[2-6]% to Lightning Skill Damage | Orb | M, R, C | 14 | 14 | 40 | 319 |
| 991 | Conductivity | +[6-12]% to Lightning Skill Damage | Orb | M, R, C | 30 | 28 | 40 | 319 |
| 999 | Overcharge | +[6-12]% to Lightning Skill Damage | Staff | M, R, C | 14 | 14 | 40 | 319 |
| 992 | Maelstrom | +[12-20]% to Lightning Skill Damage | Orb | M, R, C | 52 | 47 | 20 | 319 |
| 1000 | Conductivity | +[12-20]% to Lightning Skill Damage | Staff | M, R, C | 30 | 28 | 40 | 319 |
| 1001 | Maelstrom | +[20-30]% to Lightning Skill Damage | Staff | M, R, C | 52 | 47 | 20 | 319 |
| 996 | Ashes | +[2-6]% to Fire Skill Damage | Orb, Wand | M, R, C | 14 | 14 | 40 | 319 |
| 997 | Searing | +[6-12]% to Fire Skill Damage | Orb, Wand | M, R, C | 30 | 28 | 40 | 319 |
| 1005 | Ashes | +[6-12]% to Fire Skill Damage | Staff | M, R, C | 14 | 14 | 40 | 319 |
| 998 | Hellfire | +[12-20]% to Fire Skill Damage | Orb, Wand | M, R, C | 52 | 47 | 20 | 319 |
| 1006 | Searing | +[12-20]% to Fire Skill Damage | Staff | M, R, C | 30 | 28 | 40 | 319 |
| 1007 | Hellfire | +[20-30]% to Fire Skill Damage | Staff | M, R, C | 52 | 47 | 20 | 319 |
| 993 | Icewind | +[2-6]% to Cold Skill Damage | Orb | M, R, C | 14 | 14 | 40 | 319 |
| 994 | Deepfreeze | +[6-12]% to Cold Skill Damage | Orb | M, R, C | 30 | 28 | 40 | 319 |
| 1002 | Icewind | +[6-12]% to Cold Skill Damage | Staff | M, R, C | 14 | 14 | 40 | 319 |
| 995 | Hoarfrost | +[12-20]% to Cold Skill Damage | Orb | M, R, C | 52 | 47 | 20 | 319 |
| 1003 | Deepfreeze | +[12-20]% to Cold Skill Damage | Staff | M, R, C | 30 | 28 | 40 | 319 |
| 1004 | Hoarfrost | +[20-30]% to Cold Skill Damage | Staff | M, R, C | 52 | 47 | 20 | 319 |
| 1027 | Regeneration | Replenish Life +[5-10] | Orb, Wand | M, R, C | 14 | 14 | 40 | 320 |
| 1028 | Regeneration | Replenish Life +[10-20] | Orb, Wand | M, R, C | 30 | 28 | 40 | 320 |
| 1030 | Regeneration | Replenish Life +[10-20] | Staff | M, R, C | 14 | 14 | 40 | 320 |
| 1029 | Regeneration | Replenish Life +[20-30] | Orb, Wand | M, R, C | 52 | 47 | 20 | 320 |
| 1031 | Regeneration | Replenish Life +[20-30] | Staff | M, R, C | 30 | 28 | 40 | 320 |
| 1032 | Regeneration | Replenish Life +[30-40] | Staff | M, R, C | 52 | 47 | 20 | 320 |
| 1021 | Insight | Regenerate Mana [5-10]% | Orb, Wand | M, R, C | 14 | 14 | 40 | 320 |
| 1022 | Focus | Regenerate Mana [10-20]% | Orb, Wand | M, R, C | 30 | 28 | 40 | 320 |
| 1024 | Insight | Regenerate Mana [10-20]% | Staff | M, R, C | 14 | 14 | 40 | 320 |
| 1023 | Tranquility | Regenerate Mana [20-30]% | Orb, Wand | M, R, C | 52 | 47 | 20 | 320 |
| 1025 | Focus | Regenerate Mana [20-30]% | Staff | M, R, C | 30 | 28 | 40 | 320 |
| 1026 | Tranquility | Regenerate Mana [30-40]% | Staff | M, R, C | 52 | 47 | 20 | 320 |
| 1033 | Control | [6-12]% Increased Chance of Blocking | Gloves | M, R, C | 21 | 19 | 20 | 321 |
| 1034 | Discipline | [12-16]% Increased Chance of Blocking | Gloves | M, R, C | 41 | 37 | 20 | 321 |
| 1035 | Momentum | 10% Faster Block Rate | Gloves | M, R, C | 21 | 19 | 20 | 321 |
| 1036 | Evasion | 20% Faster Block Rate | Gloves | M, R, C | 41 | 37 | 20 | 321 |

## Jewel Affixes

* All jewel affixes are listed separately from other affixes. Most are completely separate from others in the game files even if they share a name, but the following are not: Scarlet, Cardinal, Carbuncle, Carmine, Vermillion, Shimmering, Aureolic, Blood Sucking (they all overlap with Quiver affixes, and the last two overlap with several other item types)

### Jewel Prefixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 139 | Blanched | +[5-8] Defense | Jewel | 1 | 1 | 40 | 101 |
| 140 | Eburine | +[9-20] Defense | Jewel | 16 | 12 | 40 | 101 |
| 141 | Bone | +[21-40] Defense | Jewel | 32 | 24 | 40 | 101 |
| 142 | Ivory | +[41-64] Defense | Jewel | 64 | 56 | 40 | 101 |
| 166 | Scarlet | +[1-4] to Minimum Damage | Jewel | 8 | 6 | 40 | 103 |
| 167 | Crimson | +[5-8] to Minimum Damage | Jewel | 38 | 30 | 40 | 103 |
| 784 | Cardinal | +[10-14] to Minimum Damage | Jewel | 38 | 30 | 40 | 103 |
| 183 | Carbuncle | +[1-5] to Maximum Damage | Jewel | 12 | 9 | 40 | 104 |
| 184 | Carmine | +[6-9] to Maximum Damage | Jewel | 35 | 27 | 40 | 104 |
| 185 | Vermilion | +[11-15] to Maximum Damage | Jewel | 58 | 50 | 40 | 104 |
| 195 | Cinnabar | +[5-10]% Enhanced Damage | Jewel | 1-41 | 1 | 50 | 105 |
| 196 | Rusty | +[11-20]% Enhanced Damage | Jewel | 13 | 9 | 50 | 105 |
| 197 | Realgar | +[21-30]% Enhanced Damage | Jewel | 45 | 37 | 50 | 105 |
| 198 | Ruby | +[31-40]% Enhanced Damage | Jewel | 66 | 58 | 40 | 105 |
| 200 | Dun | [7-12]% Damage Taken Gained as Mana when Hit | Jewel | 7 | 5 | 30 | 107 |
| 247 | Nickel | +[10-20] to Attack Rating | Jewel | 1 | 1 | 40 | 110 |
| 248 | Tin | +[21-40] to Attack Rating | Jewel | 8 | 6 | 40 | 110 |
| 249 | Silver | +[41-60] to Attack Rating | Jewel | 25 | 18 | 40 | 110 |
| 250 | Argent | +[61-100] to Attack Rating | Jewel | 44 | 36 | 40 | 110 |
| 268 | Bright | +1 to Light Radius, +10 to Attack Rating | Jewel | 1-41 | 1 | 10 | 112 |
| 283 | Emerald | [3-7]% Better Chance of Getting Magic Items | Jewel | 16-56 | 12 | 40 | 114 |
| 897 | Felicitous | [5-10]% Better Chance of Getting Magic Items | Jewel | 26 | 3 | 40 | 114 |
| 898 | Fortuitous | [11-15]% Better Chance of Getting Magic Items | Jewel | 46 | 8 | 40 | 114 |
| 314 | Zircon | +[5-10] to Mana | Jewel | 3-43 | 2 | 20 | 115 |
| 315 | Jacinth | +[11-15] to Mana | Jewel | 17 | 12 | 20 | 115 |
| 316 | Turquoise | +[16-20] to Mana | Jewel | 29 | 21 | 20 | 115 |
| 776 | Cerulean | +[21-30] to Mana | Jewel | 49 | 41 | 20 | 115 |
| 899 | Drake's | +[21-30] to Mana | Jewel | 49 | 41 | 20 | 115 |
| 336 | Shimmering | All Resistances +[5-10] | Jewel | 16 | 12 | 10 | 116 |
| 337 | Scintillating | All Resistances +[11-15] | Jewel | 34 | 26 | 10 | 116 |
| 415 | Beryl | Poison Resist +[5-15]% | Jewel | 2 | 1 | 40 | 117 |
| 416 | Jade | Poison Resist +[16-30]% | Jewel | 19 | 14 | 40 | 117 |
| 395 | Camphor | Lightning Resist +[5-15]% | Jewel | 2 | 1 | 40 | 117 |
| 396 | Ambergris | Lightning Resist +[16-30]% | Jewel | 19 | 14 | 40 | 117 |
| 375 | Garnet | Fire Resist +[5-15]% | Jewel | 2 | 1 | 40 | 117 |
| 376 | Ruby | Fire Resist +[16-30]% | Jewel | 18 | 13 | 40 | 117 |
| 356 | Lapis Lazuli | Cold Resist +[5-15]% | Jewel | 2 | 1 | 40 | 117 |
| 357 | Sapphire | Cold Resist +[16-30]% | Jewel | 19 | 14 | 40 | 117 |
| 419 | Aureolic | +[2-3] to Mana after each Kill | Jewel | 12 | 9 | 40 | 121 |
| 429 | Diamond | +[25-50] to Attack Rating against Demons, +[25-40]% Damage to Demons | Jewel | 26 | 19 | 10 | 123 |
| 600 | Pearl | +[25-50] to Attack Rating against Undead, +[25-50]% Damage to Undead | Jewel | 18 | 13 | 10 | 142 |
| 809 | Cultist's | 5% Chance of Open Wounds, +[30-40] Open Wounds Damage per Second | Jewel | 28-68 | 25 | 30 | 170 |
| 810 | Bloodthirster's | 5% Chance of Open Wounds, +[65-85] Open Wounds Damage per Second | Jewel | 48 | 45 | 30 | 170 |
| 811 | Gorelust's | 5% Chance of Open Wounds, +[95-125] Open Wounds Damage per Second | Jewel | 68 | 65 | 30 | 170 |
| 737 | Blood Sucking | +[2-3] Life after each Kill | Jewel | 32 | 26 | 20 | 200 |
| 937 | Malicious | +[2-3]% to Poison Skill Damage | Jewel | 28-42 | 28 | 30 | 201 |
| 941 | Infectious | +[3-5]% to Poison Skill Damage | Jewel | 50 | 42 | 20 | 201 |
| 942 | Effervescent | +[2-3]% to Magic Skill Damage | Jewel | 28 | 28 | 30 | 201 |
| 990 | Scintillating | +[3-5]% to Magic Skill Damage | Jewel | 50 | 42 | 20 | 201 |
| 934 | Discharging | +[2-3]% to Lightning Skill Damage | Jewel | 28-42 | 28 | 30 | 201 |
| 938 | Conduit | +[3-5]% to Lightning Skill Damage | Jewel | 50 | 42 | 20 | 201 |
| 936 | Wildfire | +[2-3]% to Fire Skill Damage | Jewel | 28-42 | 28 | 30 | 201 |
| 940 | Inferno | +[3-5]% to Fire Skill Damage | Jewel | 50 | 42 | 20 | 201 |
| 935 | Frigid | +[2-3]% to Cold Skill Damage | Jewel | 28-42 | 28 | 30 | 201 |
| 939 | Numbing | +[3-5]% to Cold Skill Damage | Jewel | 50 | 42 | 20 | 201 |

### Jewel Suffixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 165 | Malice | Attacker Takes Damage of [30-40] | Jewel | 37 | 29 | 40 | 6 |
| 171 | Fervor | +15% Increased Attack Speed | Jewel | 39 | 31 | 40 | 7 |
| 181 | Frigidity | Adds 1 to [3-5] Cold Damage (2 second chill) | Jewel | 16 | 12 | 20 | 10 |
| 663 | Icicle | Adds [2-3] to [6-10] Cold Damage (2 second chill) | Jewel | 37 | 29 | 20 | 10 |
| 664 | Glacier | Adds [4-5] to [11-15] Cold Damage (2 second chill) | Jewel | 58 | 50 | 20 | 10 |
| 188 | Passion | Adds [1-3] to [6-10] Fire Damage | Jewel | 15 | 11 | 20 | 12 |
| 665 | Fire | Adds [4-10] to [11-30] Fire Damage | Jewel | 36 | 28 | 20 | 12 |
| 666 | Burning | Adds [11-25] to [31-50] Fire Damage | Jewel | 57 | 49 | 20 | 12 |
| 194 | Ennui | Adds 1 to [10-20] Lightning Damage | Jewel | 15 | 11 | 20 | 13 |
| 667 | Lightning | Adds 1 to [21-60] Lightning Damage | Jewel | 36 | 28 | 20 | 13 |
| 668 | Thunder | Adds 1 to [61-100] Lightning Damage | Jewel | 57 | 49 | 20 | 13 |
| 220 | Ire | +[2-5] to Maximum Damage | Jewel | 4 | 3 | 40 | 14 |
| 221 | Wrath | +[6-9] to Maximum Damage | Jewel | 11 | 8 | 40 | 14 |
| 222 | Carnage | +[11-15] to Maximum Damage | Jewel | 25 | 18 | 40 | 14 |
| 232 | Joyfulness | +[1-4] to Minimum Damage | Jewel | 5 | 3 | 40 | 15 |
| 233 | Bliss | +[5-10] to Minimum Damage | Jewel | 43 | 37 | 40 | 15 |
| 239 | Envy | +20 Poison Damage over 2 seconds | Jewel | 1 | 1 | 20 | 16 |
| 261 | Daring | +[1-3] to Dexterity | Jewel | 7 | 5 | 30 | 17 |
| 669 | Daring | +[4-6] to Dexterity | Jewel | 19 | 14 | 30 | 17 |
| 670 | Daring | +[7-9] to Dexterity | Jewel | 36 | 28 | 30 | 17 |
| 268 | Truth | +7% Faster Hit Recovery | Jewel | 44 | 36 | 40 | 18 |
| 275 | Honor | Replenish Life +[1-4] | Jewel | 47 | 35 | 40 | 19 |
| 285 | Avarice | [10-30]% Extra Gold from Monsters | Jewel | 1 | 1 | 40 | 21 |
| 292 | Prosperity | [5-10]% Better Chance of Getting Magic Items | Jewel | 26 | 19 | 20 | 22 |
| 308 | Knowledge | +[1-5] to Energy | Jewel | 9 | 6 | 30 | 23 |
| 671 | Knowledge | +[4-6] to Energy | Jewel | 24 | 18 | 30 | 23 |
| 672 | Knowledge | +[7-9] to Energy | Jewel | 41 | 33 | 30 | 23 |
| 350 | Spirit | +[3-8] to Life | Jewel | 1 | 1 | 40 | 26 |
| 351 | Hope | +[9-20] to Life | Jewel | 45 | 37 | 40 | 26 |
| 371 | Freedom | Requirements -15% | Jewel | 1 | 1 | 30 | 30 |
| 393 | Virility | +[1-4] to Strength | Jewel | 18 | 13 | 40 | 31 |
| 673 | Virility | +[5-6] to Strength | Jewel | 33 | 25 | 40 | 31 |
| 674 | Virility | +[7-9] to Strength | Jewel | 50 | 42 | 40 | 31 |

## Charm Affixes

### Small Charm Affixes

### Small Charm Prefixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 135 | Stout | +1 Defense | Small Charm | 1 | 1 | 40 | 101 |
| 136 | Stout | +[4-8] Defense | Small Charm | 21 | 15 | 40 | 101 |
| 137 | Burly | +[15-20] Defense | Small Charm | 36 | 28 | 40 | 101 |
| 138 | Stalwart | +[20-30] Defense | Small Charm | 48 | 40 | 40 | 101 |
| 234 | Bronze | +[2-4] to Attack Rating | Small Charm | 1 | 1 | 40 | 110 |
| 235 | Bronze | +[6-12] to Attack Rating | Small Charm | 21 | 15 | 40 | 110 |
| 236 | Iron | +[13-24] to Attack Rating | Small Charm | 39 | 31 | 40 | 110 |
| 237 | Steel | +[25-36] to Attack Rating | Small Charm | 57 | 49 | 40 | 110 |
| 256 | Fine | +[10-20] to Attack Rating, +[1-3] Maximum Damage | Small Charm | 28 | 21 | 40 | 111 |
| 300 | Lizard's | +[1-2] to Mana | Small Charm | 16 | 12 | 40 | 115 |
| 301 | Lizard's | +[3-7] to Mana | Small Charm | 16 | 12 | 40 | 115 |
| 302 | Snake's | +[8-12] to Mana | Small Charm | 32 | 24 | 40 | 115 |
| 303 | Serpent's | +[13-17] to Mana | Small Charm | 48 | 40 | 40 | 115 |
| 322 | Shimmering | All Resistances +[3-5] | Small Charm | 33 | 25 | 10 | 116 |
| 346 | Azure | Cold Resist +[3-5]% | Small Charm | 1 | 1 | 20 | 117 |
| 347 | Lapis | Cold Resist +[6-7]% | Small Charm | 14 | 10 | 20 | 117 |
| 348 | Cobalt | Cold Resist +[8-9]% | Small Charm | 27 | 20 | 20 | 117 |
| 349 | Sapphire | Cold Resist +[10-11]% | Small Charm | 40 | 32 | 20 | 117 |
| 366 | Crimson | Fire Resist +[3-5]% | Small Charm | 1 | 1 | 20 | 118 |
| 367 | Russet | Fire Resist +[6-7]% | Small Charm | 14 | 10 | 20 | 118 |
| 368 | Garnet | Fire Resist +[8-9]% | Small Charm | 27 | 20 | 20 | 118 |
| 369 | Ruby | Fire Resist +[10-11]% | Small Charm | 40 | 32 | 20 | 118 |
| 385 | Tangerine | Lightning Resist +[3-5]% | Small Charm | 1 | 1 | 20 | 119 |
| 386 | Ocher | Lightning Resist +[6-7]% | Small Charm | 14 | 10 | 20 | 119 |
| 387 | Coral | Lightning Resist +[8-9]% | Small Charm | 27 | 20 | 20 | 119 |
| 388 | Amber | Lightning Resist +[10-11]% | Small Charm | 40 | 32 | 20 | 119 |
| 405 | Beryl | Poison Resist +[3-5]% | Small Charm | 1 | 1 | 20 | 120 |
| 406 | Viridian | Poison Resist +[6-7]% | Small Charm | 14 | 10 | 20 | 120 |
| 407 | Jade | Poison Resist +[8-9]% | Small Charm | 27 | 20 | 20 | 120 |
| 408 | Emerald | Poison Resist +[10-11]% | Small Charm | 40 | 32 | 20 | 120 |
| 622 | Snowy | Adds [1-2] to [2-4] Cold Damage (1 second chill) | Small Charm | 9 | 6 | 20 | 137 |
| 623 | Shivering | Adds [3-4] to [5-8] Cold Damage (1 second chill) | Small Charm | 15 | 11 | 10 | 137 |
| 624 | Boreal | Adds [6-8] to [10-16] Cold Damage (1 second chill) | Small Charm | 30 | 22 | 10 | 137 |
| 625 | Hibernal | Adds [11-13] to [20-27] Cold Damage (1 second chill) | Small Charm | 45 | 38 | 10 | 137 |
| 634 | Fiery | Adds 1 to [2-3] Fire Damage | Small Charm | 5 | 3 | 20 | 138 |
| 635 | Smoldering | Adds [2-3] to [4-10] Fire Damage | Small Charm | 15 | 11 | 10 | 138 |
| 636 | Smoking | Adds [4-9] to [11-19] Fire Damage | Small Charm | 28 | 21 | 10 | 138 |
| 637 | Flaming | Adds [10-19] to [20-29] Fire Damage | Small Charm | 43 | 35 | 10 | 138 |
| 646 | Static | Adds 1 to [6-11] Lightning Damage | Small Charm | 7 | 5 | 20 | 139 |
| 647 | Glowing | Adds 1 to [8-17] Lightning Damage | Small Charm | 14 | 10 | 10 | 139 |
| 648 | Arcing | Adds 1 to [17-30] Lightning Damage | Small Charm | 29 | 21 | 10 | 139 |
| 649 | Shocking | Adds 1 to [31-50] Lightning Damage | Small Charm | 44 | 36 | 10 | 139 |
| 658 | Septic | +5 Poison Damage over 2 seconds | Small Charm | 1 | 1 | 20 | 140 |
| 659 | Foul | +13 Poison Damage over 2 seconds | Small Charm | 12 | 9 | 10 | 140 |
| 660 | Toxic | +25 Poison Damage over 2 seconds | Small Charm | 27 | 20 | 10 | 140 |
| 661 | Pestilent | +65 Poison Damage over 2 seconds | Small Charm | 42 | 34 | 10 | 140 |

### Small Charm Suffixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 702 | Frost | Adds 1 to 2 Cold Damage (1 second chill) | Small Charm | 5 | 3 | 20 | 10 |
| 703 | Icicle | Adds 2 to [3-5] Cold Damage (1 second chill) | Small Charm | 8 | 6 | 10 | 10 |
| 704 | Glacier | Adds 4 to [6-8] Cold Damage (1 second chill) | Small Charm | 15 | 11 | 10 | 10 |
| 705 | Winter | Adds [6-7] to [10-13] Cold Damage (1 second chill) | Small Charm | 23 | 17 | 10 | 10 |
| 714 | Flame | Adds 1 to 2 Fire Damage | Small Charm | 3 | 2 | 20 | 12 |
| 715 | Fire | Adds 2 to [3-5] Fire Damage | Small Charm | 8 | 6 | 10 | 12 |
| 716 | Burning | Adds [3-5] to [7-9] Fire Damage | Small Charm | 14 | 10 | 10 | 12 |
| 717 | Incineration | Adds [6-8] to [10-15] Fire Damage | Small Charm | 22 | 16 | 10 | 12 |
| 726 | Shock | Adds 1 to [3-5] Lightning Damage | Small Charm | 4 | 3 | 20 | 13 |
| 727 | Lightning | Adds 1 to [6-9] Lightning Damage | Small Charm | 7 | 5 | 10 | 13 |
| 728 | Thunder | Adds 1 to [10-16] Lightning Damage | Small Charm | 15 | 11 | 10 | 13 |
| 729 | Storms | Adds 1 to [17-25] Lightning Damage | Small Charm | 22 | 16 | 10 | 13 |
| 690 | Blight | +4 Poison Damage over 2 seconds | Small Charm | 1 | 1 | 20 | 16 |
| 691 | Venom | +7 Poison Damage over 2 seconds | Small Charm | 6 | 4 | 10 | 16 |
| 692 | Pestilence | +13 Poison Damage over 2 seconds | Small Charm | 14 | 10 | 10 | 16 |
| 693 | Anthrax | +21 Poison Damage over 2 seconds | Small Charm | 21 | 15 | 10 | 16 |
| 267 | Balance | +5% Faster Hit Recovery | Small Charm | 37 | 29 | 40 | 18 |
| 284 | Greed | [5-10]% Extra Gold from Monsters | Small Charm | 1 | 15 | 40 | 21 |
| 290 | Fortune | [3-5]% Better Chance of Getting Magic Items | Small Charm | 31 | 18 | 30 | 22 |
| 291 | Good Luck | [6-7]% Better Chance of Getting Magic Items | Small Charm | 47 | 33 | 20 | 22 |
| 347 | Life | +[5-10] to Life | Small Charm | 1 | 14 | 40 | 26 |
| 348 | Substinence | +[11-15] to Life | Small Charm | 23 | 17 | 40 | 26 |
| 349 | Vita | +[16-20] to Life | Small Charm | 47 | 39 | 40 | 26 |
| 389 | Strength | +1 to Strength | Small Charm | 7 | 5 | 40 | 31 |
| 392 | Strength | +2 to Strength | Small Charm | 22 | 16 | 40 | 31 |
| 257 | Dexterity | +1 to Dexterity | Small Charm | 7 | 5 | 40 | 31 |
| 260 | Dexterity | +2 to Dexterity | Small Charm | 22 | 16 | 40 | 31 |
| 401 | Inertia | +3% Faster Run/Walk | Small Charm | 35 | 27 | 40 | 35 |

### Large Charm Affixes

### Large Charm Prefixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 128 | Stout | +[2-3] Defense | Large Charm | 1 | 1 | 40 | 101 |
| 129 | Stout | +[4-6] Defense | Large Charm | 14 | 10 | 40 | 101 |
| 130 | Stout | +[8-12] Defense | Large Charm | 20 | 15 | 40 | 101 |
| 131 | Burly | +[13-18] Defense | Large Charm | 26 | 19 | 40 | 101 |
| 132 | Burly | +[20-30] Defense | Large Charm | 32 | 24 | 40 | 101 |
| 133 | Stalwart | +[30-40] Defense | Large Charm | 38 | 30 | 40 | 101 |
| 134 | Stalwart | +[45-60] Defense | Large Charm | 45 | 37 | 40 | 101 |
| 605 | Red | +1 to Minimum Damage | Large Charm | 30 | 22 | 40 | 103 |
| 606 | Sanguinary | +2 to Minimum Damage | Large Charm | 60 | 52 | 40 | 103 |
| 611 | Jagged | +1 to Maximum Damage | Large Charm | 22 | 16 | 40 | 104 |
| 612 | Forked | +2 to Maximum Damage | Large Charm | 52 | 44 | 40 | 104 |
| 227 | Bronze | +[4-8] to Attack Rating | Large Charm | 1 | 1 | 40 | 110 |
| 228 | Bronze | +[6-12] to Attack Rating | Large Charm | 7 | 5 | 40 | 110 |
| 229 | Bronze | +[13-25] to Attack Rating | Large Charm | 16 | 12 | 40 | 110 |
| 230 | Iron | +[26-38] to Attack Rating | Large Charm | 25 | 18 | 40 | 110 |
| 231 | Iron | +[39-51] to Attack Rating | Large Charm | 34 | 26 | 40 | 110 |
| 232 | Steel | +[52-64] to Attack Rating | Large Charm | 43 | 36 | 40 | 110 |
| 233 | Steel | +[65-77] to Attack Rating | Large Charm | 52 | 44 | 40 | 110 |
| 254 | Fine | +[10-20] to Attack Rating, +[1-3] Maximum Damage | Large Charm | 19 | 14 | 40 | 111 |
| 255 | Sharp | +[21-48] to Attack Rating, +[4-6] Maximum Damage | Large Charm | 28 | 21 | 40 | 111 |
| 278 | Lucky | 1% Better Chance of Getting Magic Items | Large Charm | 34 |  | 40 | 114 |
| 279 | Lucky | [2-3]% Better Chance of Getting Magic Items | Large Charm | 53 |  | 40 | 114 |
| 280 | Lucky | [4-6]% Better Chance of Getting Magic Items | Large Charm | 51 |  | 40 | 114 |
| 293 | Lizard's | +[2-4] to Mana | Large Charm | 1 | 1 | 40 | 115 |
| 294 | Lizard's | +[5-7] to Mana | Large Charm | 9 | 6 | 40 | 115 |
| 295 | Lizard's | +[8-12] to Mana | Large Charm | 17 | 12 | 40 | 115 |
| 296 | Snake's | +[13-18] to Mana | Large Charm | 25 | 18 | 40 | 115 |
| 297 | Snake's | +[19-23] to Mana | Large Charm | 33 | 25 | 40 | 115 |
| 298 | Serpent's | +[24-29] to Mana | Large Charm | 41 | 33 | 40 | 115 |
| 299 | Serpent's | +[30-34] to Mana | Large Charm | 49 | 41 | 40 | 115 |
| 320 | Shimmering | All Resistances +[3-5] | Large Charm | 17 | 12 | 10 | 116 |
| 321 | Shimmering | All Resistances +[6-8] | Large Charm | 34 | 26 | 10 | 116 |
| 342 | Azure | Cold Resist +[4-7]% | Large Charm | 1 | 1 | 20 | 117 |
| 343 | Lapis | Cold Resist +[8-10]% | Large Charm | 16 | 12 | 20 | 117 |
| 344 | Cobalt | Cold Resist +[11-12]% | Large Charm | 25 | 18 | 20 | 117 |
| 345 | Sapphire | Cold Resist +[13-15]% | Large Charm | 35 | 27 | 20 | 117 |
| 362 | Crimson | Fire Resist +[4-7]% | Large Charm | 1 | 1 | 20 | 118 |
| 363 | Russet | Fire Resist +[8-10]% | Large Charm | 16 | 12 | 20 | 118 |
| 364 | Garnet | Fire Resist +[11-12]% | Large Charm | 25 | 18 | 20 | 118 |
| 365 | Ruby | Fire Resist +[13-15]% | Large Charm | 35 | 27 | 20 | 118 |
| 381 | Tangerine | Lightning Resist +[4-7]% | Large Charm | 1 | 1 | 20 | 119 |
| 382 | Ocher | Lightning Resist +[8-10]% | Large Charm | 16 | 12 | 20 | 119 |
| 383 | Coral | Lightning Resist +[11-12]% | Large Charm | 25 | 18 | 20 | 119 |
| 384 | Amber | Lightning Resist +[13-15]% | Large Charm | 35 | 27 | 20 | 119 |
| 401 | Beryl | Poison Resist +[4-7]% | Large Charm | 1 | 1 | 20 | 120 |
| 402 | Viridian | Poison Resist +[8-10]% | Large Charm | 16 | 12 | 20 | 120 |
| 403 | Jade | Poison Resist +[11-12]% | Large Charm | 25 | 18 | 20 | 120 |
| 404 | Emerald | Poison Resist +[13-15]% | Large Charm | 35 | 27 | 20 | 120 |
| 618 | Snowy | Adds [2-4] to [4-8] Cold Damage (1 second chill) | Large Charm | 18 | 13 | 20 | 137 |
| 619 | Shivering | Adds [6-8] to [10-16] Cold Damage (1 second chill) | Large Charm | 29 | 21 | 10 | 137 |
| 620 | Boreal | Adds [12-16] to [20-30] Cold Damage (1 second chill) | Large Charm | 49 | 41 | 10 | 137 |
| 621 | Hibernal | Adds [22-26] to [40-54] Cold Damage (1 second chill) | Large Charm | 69 | 61 | 10 | 137 |
| 630 | Fiery | Adds 2 to [4-6] Fire Damage | Large Charm | 13 | 9 | 20 | 138 |
| 631 | Smoldering | Adds [4-6] to [8-20] Fire Damage | Large Charm | 27 | 20 | 10 | 138 |
| 632 | Smoking | Adds [8-18] to [22-38] Fire Damage | Large Charm | 47 | 39 | 10 | 138 |
| 633 | Flaming | Adds [20-38] to [40-58] Fire Damage | Large Charm | 67 | 59 | 10 | 138 |
| 642 | Static | Adds 1 to [12-22] Lightning Damage | Large Charm | 14 | 10 | 20 | 139 |
| 643 | Glowing | Adds 1 to [16-34] Lightning Damage | Large Charm | 28 | 20 | 10 | 139 |
| 644 | Arcing | Adds 1 to [34-60] Lightning Damage | Large Charm | 48 | 40 | 10 | 139 |
| 645 | Shocking | Adds 1 to [62-100] Lightning Damage | Large Charm | 68 | 60 | 10 | 139 |
| 654 | Septic | +10 Poison Damage over 2 seconds | Large Charm | 9 | 6 | 20 | 140 |
| 655 | Foul | +26 Poison Damage over 2 seconds | Large Charm | 26 | 19 | 10 | 140 |
| 656 | Toxic | +50 Poison Damage over 2 seconds | Large Charm | 46 | 38 | 10 | 140 |
| 657 | Pestilent | +130 Poison Damage over 2 seconds | Large Charm | 66 | 58 | 10 | 140 |
| 741 | Morbid | +2% to Poison Skill Damage | Large Charm | 14 | 14 | 30 | 201 |
| 746 | Malicious | +[2-3]% to Poison Skill Damage | Large Charm | 28 | 28 | 30 | 201 |
| 751 | Infectious | +3% to Poison Skill Damage | Large Charm | 42 | 42 | 20 | 201 |
| 742 | Sparkling | +2% to Magic Skill Damage | Large Charm | 14 | 14 | 30 | 201 |
| 747 | Effervescent | +[2-3]% to Magic Skill Damage | Large Charm | 28 | 28 | 30 | 201 |
| 752 | Scintillating | +3% to Magic Skill Damage | Large Charm | 42 | 42 | 20 | 201 |
| 738 | Channeling | +2% to Lightning Skill Damage | Large Charm | 14 | 14 | 30 | 201 |
| 743 | Discharging | +[2-3]% to Lightning Skill Damage | Large Charm | 28 | 28 | 30 | 201 |
| 748 | Conduit | +3% to Lightning Skill Damage | Large Charm | 42 | 42 | 20 | 201 |
| 740 | Cinder | +2% to Fire Skill Damage | Large Charm | 14 | 14 | 30 | 201 |
| 745 | Wildfire | +[2-3]% to Fire Skill Damage | Large Charm | 28 | 28 | 30 | 201 |
| 750 | Inferno | +3% to Fire Skill Damage | Large Charm | 42 | 42 | 20 | 201 |
| 739 | Cold | +2% to Cold Skill Damage | Large Charm | 14 | 14 | 30 | 201 |
| 744 | Frigid | +[2-3]% to Cold Skill Damage | Large Charm | 28 | 28 | 30 | 201 |
| 749 | Numbing | +3% to Cold Skill Damage | Large Charm | 42 | 42 | 20 | 201 |
| 902 | Swift | +[4-5]% Increased Attack Speed | Large Charm | 28 | 28 | 30 | 202 |
| 903 | Quick | +[6-7]% Increased Attack Speed | Large Charm | 48 | 42 | 20 | 202 |
| 904 | Arcane | +[3-4]% Faster Cast Rate | Large Charm | 28 | 28 | 30 | 202 |
| 905 | Mystic | +[5-6]% Faster Cast Rate | Large Charm | 48 | 42 | 20 | 202 |

### Large Charm Suffixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 698 | Frost | Adds 2 to [3-4] Cold Damage (1 second chill) | Large Charm | 9 | 6 | 20 | 10 |
| 699 | Icicle | Adds 4 to [6-10] Cold Damage (1 second chill) | Large Charm | 15 | 11 | 10 | 10 |
| 700 | Glacier | Adds 8 to [12-16] Cold Damage (1 second chill) | Large Charm | 25 | 18 | 10 | 10 |
| 701 | Winter | Adds [12-14] to [20-26] Cold Damage (1 second chill) | Large Charm | 35 | 27 | 10 | 10 |
| 710 | Flame | Adds 2 to 4 Fire Damage | Large Charm | 7 | 5 | 20 | 12 |
| 711 | Fire | Adds 4 to [6-10] Fire Damage | Large Charm | 14 | 10 | 10 | 12 |
| 712 | Burning | Adds [6-10] to [14-18] Fire Damage | Large Charm | 24 | 18 | 10 | 12 |
| 713 | Incineration | Adds [12-16] to [20-30] Fire Damage | Large Charm | 34 | 26 | 10 | 12 |
| 722 | Shock | Adds 1 to [6-10] Lightning Damage | Large Charm | 7 | 5 | 20 | 13 |
| 723 | Lightning | Adds 1 to [12-18] Lightning Damage | Large Charm | 14 | 10 | 10 | 13 |
| 724 | Thunder | Adds 1 to [20-32] Lightning Damage | Large Charm | 24 | 18 | 10 | 13 |
| 725 | Storms | Adds 1 to [34-50] Lightning Damage | Large Charm | 34 | 26 | 10 | 13 |
| 679 | Craftsmanship | +1 to Maximum Damage | Large Charm | 26 | 19 | 40 | 14 |
| 680 | Quality | +2 to Maximum Damage | Large Charm | 56 | 48 | 40 | 14 |
| 686 | Blight | +8 Poison Damage over 2 seconds | Large Charm | 5 | 3 | 20 | 16 |
| 687 | Venom | +14 Poison Damage over 2 seconds | Large Charm | 13 | 9 | 10 | 16 |
| 688 | Pestilence | +26 Poison Damage over 2 seconds | Large Charm | 23 | 17 | 10 | 16 |
| 689 | Anthrax | +42 Poison Damage over 2 seconds | Large Charm | 33 | 25 | 10 | 16 |
| 266 | Balance | +8% Faster Hit Recovery | Large Charm | 19 | 14 | 40 | 18 |
| 282 | Greed | [5-10]% Extra Gold from Monsters | Large Charm | 1 | 5 | 40 | 21 |
| 283 | Greed | [11-22]% Extra Gold from Monsters | Large Charm | 20 | 15 | 40 | 21 |
| 341 | Life | +[6-10] to Life | Large Charm | 1 | 9 | 40 | 26 |
| 342 | Life | +[11-15] to Life | Large Charm | 12 | 9 | 40 | 26 |
| 343 | Substinence | +[16-20] to Life | Large Charm | 26 | 19 | 40 | 26 |
| 344 | Substinence | +[21-25] to Life | Large Charm | 42 | 34 | 40 | 26 |
| 345 | Vita | +[26-30] to Life | Large Charm | 58 | 50 | 40 | 26 |
| 346 | Vita | +[31-35] to Life | Large Charm | 74 | 66 | 40 | 26 |
| 388 | Strength | +[2-3] to Strength | Large Charm | 3 | 2 | 40 | 31 |
| 391 | Strength | +[4-5] to Strength | Large Charm | 18 | 13 | 40 | 31 |
| 256 | Dexterity | +[2-3] to Dexterity | Large Charm | 3 | 2 | 40 | 31 |
| 259 | Dexterity | +[4-5] to Dexterity | Large Charm | 18 | 13 | 40 | 31 |
| 400 | Inertia | +5% Faster Run/Walk | Large Charm | 24 | 18 | 40 | 35 |

### Grand Charm Affixes

### Grand Charm Prefixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 119 | Stout | +[3-5] Defense | Grand Charm | 1 | 1 | 40 | 101 |
| 120 | Stout | +[6-9] Defense | Grand Charm | 7 | 5 | 40 | 101 |
| 121 | Stout | +[10-12] Defense | Grand Charm | 12 | 9 | 40 | 101 |
| 122 | Burly | +[13-15] Defense | Grand Charm | 17 | 12 | 40 | 101 |
| 123 | Burly | +[16-22] Defense | Grand Charm | 22 | 16 | 40 | 101 |
| 124 | Burly | +[23-30] Defense | Grand Charm | 27 | 20 | 40 | 101 |
| 125 | Stalwart | +[33-40] Defense | Grand Charm | 32 | 24 | 40 | 101 |
| 126 | Stalwart | +[44-50] Defense | Grand Charm | 37 | 29 | 40 | 101 |
| 127 | Stalwart | +[60-100] Defense | Grand Charm | 42 | 34 | 40 | 101 |
| 602 | Red | +1 to Minimum Damage | Grand Charm | 15 | 11 | 40 | 103 |
| 603 | Sanguinary | +2 to Minimum Damage | Grand Charm | 45 | 37 | 40 | 103 |
| 604 | Bloody | +3 to Minimum Damage | Grand Charm | 75 | 67 | 40 | 103 |
| 608 | Jagged | +1 to Maximum Damage | Grand Charm | 7 | 5 | 40 | 104 |
| 609 | Forked | +2 to Maximum Damage | Grand Charm | 37 | 29 | 40 | 104 |
| 610 | Serrated | +3 to Maximum Damage | Grand Charm | 67 | 59 | 40 | 104 |
| 218 | Bronze | +[6-12] to Attack Rating | Grand Charm | 1 | 1 | 40 | 110 |
| 219 | Bronze | +[13-27] to Attack Rating | Grand Charm | 7 | 5 | 40 | 110 |
| 220 | Bronze | +[28-42] to Attack Rating | Grand Charm | 13 | 9 | 40 | 110 |
| 221 | Iron | +[43-57] to Attack Rating | Grand Charm | 19 | 14 | 40 | 110 |
| 222 | Iron | +[58-72] to Attack Rating | Grand Charm | 25 | 18 | 40 | 110 |
| 223 | Iron | +[73-87] to Attack Rating | Grand Charm | 31 | 23 | 40 | 110 |
| 224 | Steel | +[88-102] to Attack Rating | Grand Charm | 37 | 29 | 40 | 110 |
| 225 | Steel | +[103-117] to Attack Rating | Grand Charm | 43 | 35 | 40 | 110 |
| 226 | Steel | +[118-132] to Attack Rating | Grand Charm | 49 | 41 | 40 | 110 |
| 251 | Fine | +[10-20] to Attack Rating, +[1-3] Maximum Damage | Grand Charm | 15 | 11 | 40 | 111 |
| 252 | Fine | +[21-48] to Attack Rating, +[4-6] Maximum Damage | Grand Charm | 22 | 16 | 40 | 111 |
| 253 | Sharp | +[49-76] to Attack Rating, +[7-10] Maximum Damage | Grand Charm | 29 | 21 | 40 | 111 |
| 275 | Lucky | [1-4]% Better Chance of Getting Magic Items | Grand Charm | 21 |  | 40 | 114 |
| 276 | Lucky | [5-7]% Better Chance of Getting Magic Items | Grand Charm | 38 |  | 40 | 114 |
| 277 | Lucky | [8-12]% Better Chance of Getting Magic Items | Grand Charm | 55 |  | 40 | 114 |
| 284 | Lizard's | +[3-7] to Mana | Grand Charm | 1 | 1 | 40 | 115 |
| 285 | Lizard's | +[8-13] to Mana | Grand Charm | 7 | 5 | 40 | 115 |
| 286 | Lizard's | +[14-20] to Mana | Grand Charm | 13 | 9 | 40 | 115 |
| 287 | Snake's | +[21-26] to Mana | Grand Charm | 19 | 14 | 40 | 115 |
| 288 | Snake's | +[27-33] to Mana | Grand Charm | 25 | 18 | 40 | 115 |
| 289 | Snake's | +[34-39] to Mana | Grand Charm | 31 | 23 | 40 | 115 |
| 290 | Serpent's | +[40-46] to Mana | Grand Charm | 37 | 29 | 40 | 115 |
| 291 | Serpent's | +[47-52] to Mana | Grand Charm | 43 | 35 | 40 | 115 |
| 292 | Serpent's | +[53-59] to Mana | Grand Charm | 49 | 41 | 40 | 115 |
| 317 | Shimmering | All Resistances +[3-6] | Grand Charm | 8 | 6 | 10 | 116 |
| 318 | Shimmering | All Resistances +[8-12] | Grand Charm | 14 | 10 | 10 | 116 |
| 319 | Shimmering | All Resistances +[13-15] | Grand Charm | 35 | 27 | 10 | 116 |
| 338 | Azure | Cold Resist +[7-15]% | Grand Charm | 1 | 1 | 20 | 117 |
| 339 | Lapis | Cold Resist +[16-20]% | Grand Charm | 10 | 7 | 20 | 117 |
| 340 | Cobalt | Cold Resist +[21-25]% | Grand Charm | 20 | 15 | 20 | 117 |
| 341 | Sapphire | Cold Resist +[26-30]% | Grand Charm | 30 | 22 | 20 | 117 |
| 358 | Crimson | Fire Resist +[7-15]% | Grand Charm | 1 | 1 | 20 | 118 |
| 359 | Russet | Fire Resist +[16-20]% | Grand Charm | 10 | 7 | 20 | 118 |
| 360 | Garnet | Fire Resist +[21-25]% | Grand Charm | 20 | 15 | 20 | 118 |
| 361 | Ruby | Fire Resist +[26-30]% | Grand Charm | 30 | 22 | 20 | 118 |
| 377 | Tangerine | Lightning Resist +[7-15]% | Grand Charm | 1 | 1 | 20 | 119 |
| 378 | Ocher | Lightning Resist +[16-20]% | Grand Charm | 10 | 7 | 20 | 119 |
| 379 | Coral | Lightning Resist +[21-25]% | Grand Charm | 20 | 15 | 20 | 119 |
| 380 | Amber | Lightning Resist +[26-30]% | Grand Charm | 30 | 22 | 20 | 119 |
| 397 | Beryl | Poison Resist +[7-15]% | Grand Charm | 1 | 1 | 20 | 120 |
| 398 | Viridian | Poison Resist +[16-20]% | Grand Charm | 10 | 7 | 20 | 120 |
| 399 | Jade | Poison Resist +[21-25]% | Grand Charm | 20 | 15 | 20 | 120 |
| 400 | Emerald | Poison Resist +[26-30]% | Grand Charm | 30 | 22 | 20 | 120 |
| 431 | Acrobatic | +1 to Passive and Magic Skills (Amazon Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 432 | Harpoonist's | +1 to Javelin and Spear Skills (Amazon Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 430 | Fletcher's | +1 to Bow and Crossbow Skills (Amazon Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 502 | Entrapping | +1 to Traps (Assassin Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 503 | Mentalist's | +1 to Shadow Disciplines (Assassin Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 504 | Shogukusha's | +1 to Martial Arts (Assassin Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 480 | Sounding | +1 to Warcries (Barbarian Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 478 | Expert's | +1 to Combat Skills (Barbarian Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 479 | Fanatic | +1 to Combat Masteries (Barbarian Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 490 | Trainer's | +1 to Summoning (Druid Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 491 | Spiritual | +1 to Shape Shifting (Druid Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 492 | Natural | +1 to Elemental (Druid Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 456 | Graverobber's | +1 to Summoning Spells (Necromancer Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 455 | Fungal | +1 to Poison & Bone Spells (Necromancer Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 454 | Hexing | +1 to Curses (Necromancer Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 467 | Captain's | +1 to Offensive Auras (Paladin Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 468 | Preserver's | +1 to Defensive Auras (Paladin Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 466 | Lion Branded | +1 to Combat Skills (Paladin Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 443 | Sparking | +1 to Lightning Spells (Sorceress Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 442 | Burning | +1 to Fire Spells (Sorceress Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 444 | Chilling | +1 to Cold Spells (Sorceress Only) | Grand Charm | 50 | 42 | 10 | 125 |
| 614 | Snowy | Adds [3-5] to [5-11] Cold Damage (1 second chill) | Grand Charm | 27 | 20 | 20 | 137 |
| 615 | Shivering | Adds [8-11] to [12-22] Cold Damage (1 second chill) | Grand Charm | 42 | 34 | 10 | 137 |
| 616 | Boreal | Adds [11-16] to [27-43] Cold Damage (1 second chill) | Grand Charm | 66 | 58 | 10 | 137 |
| 617 | Hibernal | Adds [30-35] to [54-73] Cold Damage (1 second chill) | Grand Charm | 65 | 72 | 10 | 137 |
| 626 | Fiery | Adds 1 to [2-3] Fire Damage | Grand Charm | 21 | 15 | 20 | 138 |
| 627 | Smoldering | Adds [5-8] to [11-27] Fire Damage | Grand Charm | 40 | 32 | 10 | 138 |
| 628 | Smoking | Adds [11-24] to [30-51] Fire Damage | Grand Charm | 64 | 56 | 10 | 138 |
| 629 | Flaming | Adds [27-51] to [54-78] Fire Damage | Grand Charm | 65 | 70 | 10 | 138 |
| 638 | Static | Adds 1 to [16-30] Lightning Damage | Grand Charm | 23 | 17 | 20 | 139 |
| 639 | Glowing | Adds 1 to [22-46] Lightning Damage | Grand Charm | 41 | 33 | 10 | 139 |
| 640 | Arcing | Adds 1 to [46-81] Lightning Damage | Grand Charm | 65 | 57 | 10 | 139 |
| 641 | Shocking | Adds 1 to [84-135] Lightning Damage | Grand Charm | 65 | 71 | 10 | 139 |
| 650 | Septic | +14 Poison Damage over 2 seconds | Grand Charm | 18 | 13 | 20 | 140 |
| 651 | Foul | +36 Poison Damage over 2 seconds | Grand Charm | 39 | 31 | 10 | 140 |
| 652 | Toxic | +68 Poison Damage over 2 seconds | Grand Charm | 63 | 55 | 10 | 140 |
| 653 | Pestilent | +175 Poison Damage over 2 seconds | Grand Charm | 65 | 69 | 10 | 140 |

### Grand Charm Suffixes

| ID | Affix | Attributes | Item Types | alvl | rlvl | freq | group |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 694 | Frost | Adds 3 to [4-5] Cold Damage (1 second chill) | Grand Charm | 14 | 10 | 20 | 10 |
| 695 | Icicle | Adds 5 to [8-13] Cold Damage (1 second chill) | Grand Charm | 21 | 15 | 10 | 10 |
| 696 | Glacier | Adds 11 to [16-22] Cold Damage (1 second chill) | Grand Charm | 33 | 25 | 10 | 10 |
| 697 | Winter | Adds [16-19] to [27-35] Cold Damage (1 second chill) | Grand Charm | 46 | 38 | 10 | 10 |
| 706 | Flame | Adds [2-3] to [5-6] Fire Damage | Grand Charm | 11 | 8 | 20 | 12 |
| 707 | Fire | Adds 5 to [8-13] Fire Damage | Grand Charm | 20 | 15 | 10 | 12 |
| 708 | Burning | Adds [9-15] to [19-24] Fire Damage | Grand Charm | 32 | 24 | 10 | 12 |
| 709 | Incineration | Adds [16-22] to [27-41] Fire Damage | Grand Charm | 45 | 37 | 10 | 12 |
| 718 | Shock | Adds 1 to [8-14] Lightning Damage | Grand Charm | 12 | 9 | 20 | 13 |
| 719 | Lightning | Adds 1 to [16-32] Lightning Damage | Grand Charm | 21 | 15 | 10 | 13 |
| 720 | Thunder | Adds 1 to [27-43] Lightning Damage | Grand Charm | 33 | 25 | 10 | 13 |
| 721 | Storms | Adds 1 to [46-68] Lightning Damage | Grand Charm | 45 | 37 | 10 | 13 |
| 676 | Craftsmanship | +1 to Maximum Damage | Grand Charm | 1 | 1 | 40 | 14 |
| 677 | Quality | +2 to Maximum Damage | Grand Charm | 41 | 33 | 40 | 14 |
| 678 | Maiming | +[3-4] to Maximum Damage | Grand Charm | 71 | 63 | 40 | 14 |
| 682 | Blight | +11 Poison Damage over 2 seconds | Grand Charm | 9 | 6 | 20 | 16 |
| 683 | Venom | +19 Poison Damage over 2 seconds | Grand Charm | 20 | 15 | 10 | 16 |
| 684 | Pestilence | +32 Poison Damage over 2 seconds | Grand Charm | 32 | 24 | 10 | 16 |
| 685 | Anthrax | +154 Poison Damage over 2 seconds | Grand Charm | 44 | 36 | 10 | 16 |
| 265 | Balance | +12% Faster Hit Recovery | Grand Charm | 1 | 1 | 40 | 18 |
| 279 | Greed | [10-20]% Extra Gold from Monsters | Grand Charm | 1 | 1 | 40 | 21 |
| 280 | Greed | [21-30]% Extra Gold from Monsters | Grand Charm | 7 | 5 | 40 | 21 |
| 281 | Greed | [31-40]% Extra Gold from Monsters | Grand Charm | 19 | 14 | 40 | 21 |
| 332 | Life | +[5-10] to Life | Grand Charm | 1 | 1 | 40 | 26 |
| 333 | Life | +[11-15] to Life | Grand Charm | 9 | 6 | 40 | 26 |
| 334 | Life | +[16-20] to Life | Grand Charm | 19 | 14 | 40 | 26 |
| 335 | Substinence | +[21-25] to Life | Grand Charm | 31 | 23 | 40 | 26 |
| 336 | Substinence | +[26-30] to Life | Grand Charm | 45 | 37 | 40 | 26 |
| 337 | Substinence | +[31-35] to Life | Grand Charm | 61 | 53 | 40 | 26 |
| 338 | Vita | +[36-40] to Life | Grand Charm | 77 | 69 | 40 | 26 |
| 339 | Vita | +[41-45] to Life | Grand Charm | 91 | 83 | 40 | 26 |
| 387 | Strength | +[3-4] to Strength | Grand Charm | 1 | 1 | 40 | 31 |
| 390 | Strength | +[5-6] to Strength | Grand Charm | 14 | 10 | 40 | 31 |
| 255 | Dexterity | +[3-4] to Dexterity | Grand Charm | 1 | 1 | 40 | 31 |
| 258 | Dexterity | +[5-6] to Dexterity | Grand Charm | 14 | 10 | 40 | 31 |
| 399 | Inertia | +7% Faster Run/Walk | Grand Charm | 19 | 14 | 40 | 35 |

## Affix Changes

### Removed Affixes

| Affix | P/S | Attributes | Item Types | alvl | rlvl | freq | group | Changes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Brown | P | *regen-stam* [10-15] | was Jewel | 39 | 31 | 4 | 108 | removed |
| Rugged | P | *stam* [12-24] | was Grand Charm | 1 | 1 | 4 | 109 | removed |
| Rugged | P | *stam* [25-36] | was Grand Charm | 7 | 5 | 4 | 109 | removed |
| Rugged | P | *stam* [37-50] | was Grand Charm | 21 | 15 | 4 | 109 | removed |
| Rugged | P | *stam* [8-16] | was Large Charm | 1 | 1 | 4 | 109 | removed |
| Rugged | P | *stam* [17-25] | was Large Charm | 7 | 5 | 4 | 109 | removed |
| Rugged | P | *stam* [26-32] | was Large Charm | 21 | 15 | 4 | 109 | removed |
| Rugged | P | *stam* [4-8] | was Small Charm | 1 | 1 | 4 | 109 | removed |
| Rugged | P | *stam* [9-16] | was Small Charm | 21 | 15 | 4 | 109 | removed |
| Rugged | P | *stam* [5-10] | was Boots, Gloves, Belt, Ring, Amulet, Circlet | 1 | 1 | 4 | 109 | removed |
| Rugged | P | *stam* [11-20] | was Boots, Belt | 8 | 6 | 4 | 109 | removed |
| Rugged | P | *stam* [11-20] | was Ring, Amulet, Circlet | 8 | 6 | 4 | 109 | removed |
| Rugged | P | *stam* [21-30] | was Boots, Belt | 16 | 12 | 4 | 109 | removed |
| Rugged | P | *stam* [10-15] | was Jewel | 1 | 1 | 4 | 109 | removed |
| Rugged | P | *stam* [16-25] | was Jewel | 17 | 12 | 4 | 109 | removed |
| Compact | P | *stack* [20-40] | was Throwing Weapon | 1 | 1 | 6 | 141 | removed |
| Thin | P | *stack* [41-80] | was Throwing Weapon | 17 | 12 | 5 | 141 | removed |
| Dense | P | *stack* [81-120] | was Throwing Weapon | 38 | 30 | 4 | 141 | removed |
| Replenishing | S | *rep-quant* 5 | was Throwing Weapon | 5 | 3 | 6 | 39 | removed |
| Propagation | S | *rep-quant* 10 | was Throwing Weapon | 24 | 18 | 5 | 39 | removed |
| Firebolts | S | 5% Chance to Cast Level 3 Fire Bolt on Attack | was Melee Weapon, Orb | 6 | 4 | 1 | 44 | removed |
| Firebolts | S | 10% Chance to Cast Level 4 Fire Bolt on Attack | was Melee Weapon, Orb | 20 | 15 | 1 | 44 | removed |
| Icebolt | S | 5% Chance to Cast Level 3 Ice Bolt on Attack | was Melee Weapon, Orb | 6 | 4 | 1 | 44 | removed |
| Lightning | S | 5% Chance to Cast Level 3 Lightning on Attack | was Melee Weapon, Orb | 18 | 13 | 1 | 44 | removed |
| Chain Lightning | S | 5% Chance to Cast Level 3 Chain Lightning on Attack | was Melee Weapon, Orb, Ring, Amulet | 25 | 18 | 1 | 44 | removed |
| Chain Lightning | S | 8% Chance to Cast Level 3 Chain Lightning on Attack | was Melee Weapon, Orb, Ring, Amulet | 35 | 26 | 1 | 44 | removed |
| Chain Lightning | S | 8% Chance to Cast Level 5 Chain Lightning on Attack | was Melee Weapon, Orb, Ring, Amulet | 45 | 33 | 1 | 44 | removed |
| Damage Amplification | S | 5% Chance to Cast Level 1 Amplify Damage on Striking | was Non-Orb Weapon | 3 | 1 | 1 | 44 | removed |
| Magic Arrows | S | Level 10 Magic Arrow (30 Charges) | was Missile Weapon | 12 | 11 | 1 | 44 | removed |
| Fire Arrows | S | Level 6 Fire Arrow (20 Charges) | was Gloves | 40 | 32 | 1 | 44 | removed |
| Inner Sight | S | Level 6 Inner Sight (30 Charges) | was Amulet, Amazon Weapon, Circlet | 18 | 14 | 1 | 44 | removed |
| Inner Sight | S | Level 4 Inner Sight (20 Charges) | was Gloves | 50 | 42 | 1 | 44 | removed |
| Cold Arrows | S | Level 8 Cold Arrow (30 Charges) | was Missile Weapon | 15 | 16 | 1 | 44 | removed |
| Cold Arrows | S | Level 5 Cold Arrow (20 Charges) | was Gloves | 47 | 39 | 1 | 44 | removed |
| Multiple Shot | S | Level 8 Multiple Shot (30 Charges) | was Missile Weapon | 18 | 19 | 1 | 44 | removed |
| Multiple Shot | S | Level 4 Multiple Shot (20 Charges) | was Gloves | 63 | 55 | 1 | 44 | removed |
| Power Strike | S | Level 6 Power Strike (60 Charges) | was Spear | 12 | 13 | 1 | 44 | removed |
| Power Strike | S | Level 4 Power Strike (20 Charges) | was Gloves | 55 | 47 | 1 | 44 | removed |
| Exploding Arrows | S | Level 6 Exploding Arrow (30 Charges) | was Missile Weapon | 30 | 26 | 1 | 44 | removed |
| Exploding Arrows | S | Level 4 Exploding Arrow (20 Charges) | was Gloves | 69 | 61 | 1 | 44 | removed |
| Ice Arrows | S | Level 5 Ice Arrow (30 Charges) | was Missile Weapon | 36 | 28 | 1 | 44 | removed |
| Ice Arrows | S | Level 3 Ice Arrow (20 Charges) | was Gloves | 72 | 64 | 1 | 44 | removed |
| Charged Strike | S | Level 5 Charged Strike (60 Charges) | was Spear | 33 | 25 | 1 | 44 | removed |
| Charged Strike | S | Level 3 Charged Strike (20 Charges) | was Gloves | 68 | 60 | 1 | 44 | removed |
| Freezing Arrows | S | Level 4 Freezing Arrow (30 Charges) | was Missile Weapon | 50 | 42 | 1 | 44 | removed |
| Freezing Arrows | S | Level 2 Freezing Arrow (20 Charges) | was Gloves | 94 | 86 | 1 | 44 | removed |
| Lightning Strike | S | Level 4 Lightning Strike (60 Charges) | was Spear | 47 | 39 | 1 | 44 | removed |
| Lightning Strike | S | Level 2 Lightning Strike (20 Charges) | was Gloves | 90 | 82 | 1 | 44 | removed |
| Fire Bolts | S | Level 10 Fire Bolt (30 Charges) | was Staff, Orb | 7 | 7 | 1 | 44 | removed |
| Fire Bolts | S | Level 6 Fire Bolt (20 Charges) | was Sword, Ring, Circlet | 14 | 14 | 1 | 44 | removed |
| Charged Bolts | S | Level 10 Charged Bolt (30 Charges) | was Staff, Orb | 7 | 7 | 1 | 44 | removed |
| Charged Bolts | S | Level 6 Charged Bolt (20 Charges) | was Hammer, Tipped Mace, Scepter, Ring, Circlet | 14 | 14 | 1 | 44 | removed |
| Ice Bolts | S | Level 10 Ice Bolt (30 Charges) | was Staff, Orb | 7 | 7 | 1 | 44 | removed |
| Ice Bolts | S | Level 6 Ice Bolt (20 Charges) | was Knife | 14 | 14 | 1 | 44 | removed |
| Telekinesis | S | Level 8 Telekinesis (30 Charges) | was Staff, Orb | 12 | 12 | 1 | 44 | removed |
| Frost Novas | S | Level 8 Frost Nova (30 Charges) | was Staff, Orb | 12 | 12 | 1 | 44 | removed |
| Frost Novas | S | Level 5 Frost Nova (20 Charges) | was Knife, Amulet, Circlet | 24 | 24 | 1 | 44 | removed |
| Ice Blasts | S | Level 8 Ice Blast (30 Charges) | was Staff, Orb | 12 | 12 | 1 | 44 | removed |
| Ice Blasts | S | Level 5 Ice Blast (20 Charges) | was Hammer, Tipped Mace, Scepter, Ring, Circlet | 24 | 24 | 1 | 44 | removed |
| Fire Balls | S | Level 7 Fire Ball (30 Charges) | was Staff, Orb | 18 | 18 | 1 | 44 | removed |
| Fire Balls | S | Level 4 Fire Ball (20 Charges) | was Spear, Wand | 36 | 36 | 1 | 44 | removed |
| Novas | S | Level 7 Nova (30 Charges) | was Staff, Orb | 18 | 18 | 1 | 44 | removed |
| Novas | S | Level 4 Nova (20 Charges) | was Shield | 36 | 36 | 1 | 44 | removed |
| Lightning | S | Level 7 Lightning (30 Charges) | was Staff, Orb | 18 | 18 | 1 | 44 | removed |
| Lightning | S | Level 4 Lightning (20 Charges) | was Axe, Hammer | 36 | 36 | 1 | 44 | removed |
| Enchantment | S | Level 3 Enchant (20 Charges) | was Staff, Orb | 24 | 24 | 1 | 44 | removed |
| Enchantment | S | Level 1 Enchant (10 Charges) | was Melee Weapon | 48 | 48 | 1 | 44 | removed |
| Chain Lightning | S | Level 6 Chain Lightning (30 Charges) | was Staff, Orb | 24 | 24 | 1 | 44 | removed |
| Chain Lightning | S | Level 3 Chain Lightning (20 Charges) | was Spear | 48 | 48 | 1 | 44 | removed |
| Glacial Spikes | S | Level 6 Glacial Spike (30 Charges) | was Staff, Orb | 24 | 24 | 1 | 44 | removed |
| Glacial Spikes | S | Level 3 Glacial Spike (20 Charges) | was Knife | 48 | 48 | 1 | 44 | removed |
| Meteors | S | Level 5 Meteor (30 Charges) | was Staff, Orb | 30 | 30 | 1 | 44 | removed |
| Meteors | S | Level 2 Meteor (20 Charges) | was Knife, Club | 60 | 60 | 1 | 44 | removed |
| Blizzards | S | Level 5 Blizzard (30 Charges) | was Staff, Orb | 30 | 30 | 1 | 44 | removed |
| Blizzards | S | Level 2 Blizzard (20 Charges) | was Knife | 60 | 60 | 1 | 44 | removed |
| Frozen Orbs | S | Level 3 Frozen Orb (30 Charges) | was Staff, Orb | 36 | 36 | 1 | 44 | removed |
| Frozen Orbs | S | Level 1 Frozen Orb (20 Charges) | was Knife | 72 | 72 | 1 | 44 | removed |
| Teeth | S | Level 10 Teeth (60 Charges) | was Wand, Knife, Necromancer Shield | 7 | 7 | 1 | 44 | removed |
| Teeth | S | Level 6 Teeth (20 Charges) | was Sword | 14 | 14 | 1 | 44 | removed |
| Dim Vision | S | Level 8 Dim Vision (60 Charges) | was Wand, Knife, Necromancer Shield | 12 | 12 | 1 | 44 | removed |
| Dim Vision | S | Level 5 Dim Vision (20 Charges) | was Ring, Circlet | 24 | 24 | 1 | 44 | removed |
| Weaken | S | Level 8 Weaken (60 Charges) | was Wand, Knife, Necromancer Shield | 12 | 12 | 1 | 44 | removed |
| Weaken | S | Level 5 Weaken (20 Charges) | was Gloves | 24 | 24 | 1 | 44 | removed |
| Poison Dagger | S | Level 8 Poison Dagger (60 Charges) | was Knife, Necromancer Shield | 12 | 12 | 1 | 44 | removed |
| Poison Dagger | S | Level 5 Poison Dagger (20 Charges) | was Gloves, Ring, Circlet | 24 | 24 | 1 | 44 | removed |
| Terror | S | Level 7 Terror (60 Charges) | was Wand, Knife, Necromancer Shield | 18 | 18 | 1 | 44 | removed |
| Terror | S | Level 4 Terror (20 Charges) | was Shield | 36 | 36 | 1 | 44 | removed |
| Confusion | S | Level 6 Confuse (60 Charges) | was Wand, Knife, Necromancer Shield | 24 | 24 | 1 | 44 | removed |
| Confusion | S | Level 3 Confuse (20 Charges) | was Ring, Circlet | 48 | 48 | 1 | 44 | removed |
| Bone Spears | S | Level 6 Bone Spear (60 Charges) | was Wand, Knife, Necromancer Shield | 24 | 24 | 1 | 44 | removed |
| Bone Spears | S | Level 3 Bone Spear (20 Charges) | was Spear | 48 | 48 | 1 | 44 | removed |
| Attraction | S | Level 5 Attract (60 Charges) | was Wand, Knife, Necromancer Shield | 30 | 30 | 1 | 44 | removed |
| Attraction | S | Level 2 Attract (20 Charges) | was Ring, Amulet, Circlet | 60 | 60 | 1 | 44 | removed |
| Poison Novas | S | Level 3 Poison Nova (60 Charges) | was Wand, Knife, Necromancer Shield | 36 | 36 | 1 | 44 | removed |
| Poison Novas | S | Level 1 Poison Nova (20 Charges) | was Gloves | 72 | 72 | 1 | 44 | removed |
| Bone Spirits | S | Level 3 Bone Spirit (60 Charges) | was Wand, Knife, Necromancer Shield | 36 | 36 | 1 | 44 | removed |
| Bone Spirits | S | Level 1 Bone Spirit (20 Charges) | was Amulet, Circlet | 72 | 72 | 1 | 44 | removed |
| Sacrifice | S | Level 10 Sacrifice (30 Charges) | was Scepter, Paladin Shield | 7 | 7 | 1 | 44 | removed |
| Sacrifice | S | Level 6 Sacrifice (20 Charges) | was Non-Scepter Melee Weapon | 14 | 14 | 1 | 44 | removed |
| Holy Bolts | S | Level 8 Holy Bolt (30 Charges) | was Scepter, Paladin Shield | 12 | 12 | 1 | 44 | removed |
| Holy Bolts | S | Level 5 Holy Bolt (20 Charges) | was Amulet, Circlet | 24 | 24 | 1 | 44 | removed |
| Zeal | S | Level 7 Zeal (30 Charges) | was Scepter, Paladin Shield | 18 | 18 | 1 | 44 | removed |
| Zeal | S | Level 4 Zeal (20 Charges) | was Non-Scepter Melee Weapon | 36 | 36 | 1 | 44 | removed |
| Vengeance | S | Level 6 Vengeance (30 Charges) | was Scepter, Paladin Shield | 24 | 24 | 1 | 44 | removed |
| Vengeance | S | Level 3 Vengeance (20 Charges) | was Sword, Axe | 48 | 48 | 1 | 44 | removed |
| Blessed Hammers | S | Level 6 Blessed Hammer (30 Charges) | was Scepter, Paladin Shield | 24 | 24 | 1 | 44 | removed |
| Blessed Hammers | S | Level 3 Blessed Hammer (20 Charges) | was Hammer | 48 | 48 | 1 | 44 | removed |
| Bashing | S | Level 10 Bash (60 Charges) | was Barbarian Helm | 7 | 7 | 1 | 44 | removed |
| Bashing | S | Level 6 Bash (20 Charges) | was Melee WeaponP | 14 | 14 | 1 | 44 | removed |
| Stunning | S | Level 7 Stun (60 Charges) | was Barbarian Helm | 18 | 18 | 1 | 44 | removed |
| Stunning | S | Level 4 Stun (20 Charges) | was Melee Weapon | 36 | 36 | 1 | 44 | removed |
| Concentration | S | Level 6 Concentrate (60 Charges) | was Barbarian Helm | 24 | 24 | 1 | 44 | removed |
| Concentration | S | Level 3 Concentrate (20 Charges) | was Melee WeaponP | 48 | 48 | 1 | 44 | removed |
| Grim Ward | S | Level 5 Grim Ward (60 Charges) | was Barbarian Helm | 30 | 30 | 1 | 44 | removed |
| Grim Ward | S | Level 2 Grim Ward (20 Charges) | was Amulet | 60 | 60 | 1 | 44 | removed |
| Firestorms | S | Level 10 Firestorm (30 Charges) | was Club | 7 | 7 | 1 | 44 | removed |
| Firestorms | S | Level 6 Firestorm (20 Charges) | was Staff | 14 | 14 | 1 | 44 | removed |
| Fissure | S | Level 7 Fissure (30 Charges) | was Club | 18 | 18 | 1 | 44 | removed |
| Fissure | S | Level 4 Fissure (20 Charges) | was Staff | 36 | 36 | 1 | 44 | removed |
| Twister | S | Level 6 Twister (30 Charges) | was Club | 24 | 24 | 1 | 44 | removed |
| Twister | S | Level 3 Twister (20 Charges) | was Amulet, Circlet | 48 | 48 | 1 | 44 | removed |
| Volcano | S | Level 6 Volcano (30 Charges) | was Club | 30 | 30 | 1 | 44 | removed |
| Volcano | S | Level 3 Volcano (20 Charges) | was Hammer | 60 | 60 | 1 | 44 | removed |
| Tornado | S | Level 5 Tornado (30 Charges) | was Club | 30 | 30 | 1 | 44 | removed |
| Tornado | S | Level 2 Tornado (20 Charges) | was Amulet, Circlet | 60 | 60 | 1 | 44 | removed |

### Affix Changes Compilation (Patch Notes)

Compilation of Affix-Related Patch Notes

|  |
| --- |
| **Season 14:**   * Added +2-5% (fire/light/cold/poison/magic) damage as a prefix on jewels * Implemented a new system that increases the chance for high end affixes to appear on items in maps based on the tier   + E.g. Tier 1 will receive a small increased chance for high end affixes to drop and Tier 3 will receive a larger increased chance with dungeons receiving the largest increased chance * Prefix Changes   + Scorching (217–306 minimum / 325–432 maximum Fire Damage) on weapons affix level reduced from 77 to 65 and required level reduced from 67 to 58   + Shocking (1 minimum / 433–576 maximum Lightning Damage) on weapons affix level reduced from 76 to 65 and required level reduced from 66 to 57   + Virulent (~738 Poison Damage over 2 seconds) on weapons affix level reduced from 76 to 65 and required level reduced from 66 to 57   + Infectious (~886 Poison Damage over 2 seconds) on daggers and scythes affix level reduced from 76 to 65 and required level reduced from 66 to 57   + Hibernal (30–35 minimum / 54–73 maximum Cold Damage) on Grand Charms affix level reduced from 91 to 65 and required level reduced from 83 to 72   + Flaming (27–51 minimum / 54–78 maximum Fire Damage) on Grand Charms affix level reduced from 89 to 65 and required level reduced from 81 to 70   + Shocking (1 minimum / 84–135 maximum Lightning Damage) on Grand Charms affix level reduced from 90 to 65 and required level reduced from 82 to 71   + Pestilent (~175 Poison Damage over 2 seconds) on Grand Charms affix level reduced from 88 to 65 and required level reduced from 80 to 69   + Rampaging (160–200% Enhanced Damage) on body armor affix level reduced from 85 to 70 and required level reduced from 78 to 73   + Removed the Red, Jagged, and of Craftsmanship Small Charm affixes, which granted +1 minimum or maximum damage   + Cinnabar (+5-10% enhanced damage) jewel prefix no longer rolls above affix level 41 * Added several new prefixes   + +2 to class skill affixes can now spawn on dropped rare chest, helm and shields   + Visceral (+301-400% Enhanced Damage) is now a dropped rare only affix and can spawn on all weapon types (excluding staves, orbs and wands)   + Scintillating (+12-15 all resistance) can now also spawn on dropped rare rings   + Celestial (+301-400 to Attack Rating against Demons, +201-300% Damage to Demons) is now a dropped rare only affix and can now spawn on all weapons instead of only magic bows and crossbows   + Vanguard's (physical damage reduced by 4-6%) can now spawn on dropped rare helmets, chests and shields   + Immortal's (physical damage reduced by 6-10%) can now spawn on dropped rare chests and shields   + Savage (66-80% enhanced damage) can now spawn on rare dropped quivers   + Unearthly (+101-150 to Attack Rating against Demons, +51-100% Damage to Demons) can now also spawn on dropped rare quivers   + Pure (+76-175 to Attack Rating against Undead, +76-125% Damage to Undead) can now also spawn on dropped rare quivers   + Devastating (10-20% deadly strike) can now spawn on dropped rare gloves   + Devastating (20-30% deadly strike) can now spawn on dropped rare helmets   + Destructive (10-20% crushing blow) can now spawn on dropped rare gloves   + Destructive (20-30% crushing blow) can now spawn on dropped rare helmets   + Deadly strike no longer spawns on circlets, coronets, tiaras or diadems   + Crushing blow no longer spawns on circlets, coronets, tiaras or diadems   + Deadly (21-30% enhanced damage) no longer spawns on helmets (still spawns on circlets)   + Reinforcing (20-40% enhanced damage) can now spawn on, magic, rare and crafted helmets   + Empowering (40-60% enhanced damage) can now spawn on magic, rare and crafted helmets   + Bolstering (60-80% enhanced damage) can now spawn on dropped rare helmets   + Gloves can now roll up to 60% enhanced damage on magic, rare and crafted gloves   + Marshal's (+3 to offensive aura's (paladin only)) can now spawn on dropped rare paladin shields   + Rose Branded (+3 to combat skills (paladin only)) can now spawn on dropped rare paladin shields   + Guardian's (+3 to defensive auras (paladin only)) can now spawn on dropped rare paladin shields   + Golemlord's (+3 to summoning skills (necromancer only)) can now spawn on dropped rare wands   + Venomous (+3 to poison and bone skills (necromancer only)) can now spawn on dropped rare wands   + Cursing (+3 to curses (necromancer only)) can now spawn on dropped rare wands   + Powered (+3 to lightning spells (sorceress only)) can now spawn on dropped rare staves and orbs   + Volcanic (+3 to fire spells (sorceress only)) can now spawn on dropped rare staves and orbs   + Glacial (+3 to cold spells (sorceress only)) can now spawn on dropped rare staves and orbs   + Archer's (+3 to bow and crossbow skills (amazon only)) can now spawn on dropped rare bows   + Lancer's (+3 to javelin and spear skills (amazon only)) can now spawn on dropped rare amazon spears and javelins   + Communal (+3 to shape shifting (druid only)) can now spawn on dropped rare clubs and druid pelts   + Gaean (+3 to Elemental (druid only)) can now spawn on dropped rare clubs and druid pelts   + Keeper's (+3 to Summoning (druid only)) can now spawn on dropped rare clubs and druid pelts   + Cunning (+3 to traps (assassin only)) can now spawn on dropped rare claws and non throwing daggers   + Kenshi's (+3 to martial arts (assassin only)) can now spawn on dropped rare claws and non throwing daggers   + Shadow (+3 to shadow disciplines (assassin only)) can now spawn on dropped rare claws and non throwing daggers   + Master's (+3 to combat skills (barbarian only)) can now spawn on dropped rare weapons   + Echoing (+3 to warcry skills (barbarian only)) can now spawn on dropped rare weapons   + Furious (+3 to combat masteries (barbarian only)) can now spawn on dropped rare weapons   + +2-3% to maximum resistances can now spawn on magic, rare and crafted belts or shields   + +3-5% to maximum resistances can now spawn on magic, rare and crafted shields * Suffixes   + of Guardianship (20–25% Physical Damage Reduction) on body armor and shields affix level reduced from 85 to 70 and required level reduced from 60 to 56   + of Performance (10–13 Minimum Damage) on rings, amulets, circlets, and helmets affix level reduced from 81 to 60 and required level reduced from 63 to 50   + of the Lamprey (7–8% Life Stolen per Hit) on rings and circlets affix level reduced from 77 to 60 and required level reduced from 65 to 52   + of the Vampire (7–8% Mana Stolen per Hit) on amulets and circlets affix level reduced from 78 to 60 and required level reduced from 66 to 53 * Added several new suffixes   + Savage (+66-80% Enhanced Damage) can now spawn on dropped rare quivers   + of Evisceration (+41-63 to Maximum Damage) can now also spawn on dropped rare weapons (excluding staves, orbs and wands)   + of the Squid (+61-80 to Life) can now also spawn on dropped rare amulets   + of Acceleration (40% faster run/walk) can now spawn on dropped rare boots   + of the Archmage (30% faster cast rate) can now spawn on dropped rare chests and shields   + of the Magus (20% faster cast rate) can now spawn on dropped rare belts, gloves and amulets   + of Thawing (cannot be frozen) can now spawn on dropped rare chests and shields   **Season 13:**   * Increased the values of life and mana after each kill affixes * Helmets   + Can now roll up to 15% physical damage reduction as a suffix   + Can now roll up to 20% crushing blow or deadly strike as a prefix (Cannot roll both on the same item)   + Can now roll up to 3 sockets as an affix on rares   + Fixed +10-30% enhanced damage affix not spawning on high level circlets and now spawns on all helmet types * Armors & Shields   + can now roll up to 25% physical damage reduction   + Can now roll up to 4 sockets as an affix on rares * Gloves   + Can now roll +2 to combat skills (barbarian only) on rare gloves and +3 on magic   + Can now roll +2 to shapeshifting (druid only) on rare gloves and +3 on magic   + Can now roll up to +16% increased chance to block as a suffix (cannot roll on an item with faster block rate suffix)   + Can now roll up to +20% faster block rate (cannot roll on an item with increased chance to block suffix)   + Can now roll life after each kill   + Can now roll mana after each kill   + Disabled the +1 to 2-6 fire damage affix   + Can now roll up to +10% deadly strike   + Can now roll up to +10% crushing blow * Weapons   + Can now roll up to 4 sockets as an affix on rares   + Removed barbarian skills from clubs   + Staves can now roll +2-4 to sorceress skills (up from +1-2) * Amulets   + Can now roll life after each kill   + Can now roll mana after each kill   **Season 12:**   * Added faster cast rate prefixes to large charms (+3-4% / 5-6%). * Added attack speed prefixes to large charms (+4-5% / 6-7%). * Increased the spawn chance of 10/20% faster run walk mods on boots. * Removed visceral mod from bows. * Removed chance to flee prefixes from staves, orbs and wands. * Removed all flat elemental damage affixes from staves, orbs and wands. * Removed life and mana leech affixes from orbs and wands. * Removed -requirements affixes from wands. * Removed repairs durability affixes from orbs and wands. * Removed all on hit/attack skill affixes from orbs and wands. * Removed teleport charges affix from orbs. * Increased the spawn rate of faster cast rate affixes on orbs, staves and clubs. * Added new 4 - 8 LPK/MPK prefixes for staves, orbs and wands. * Added new 3 tiers of +% fire/cold/lightning damage to orbs and staves. * Added new 3 tiers of +% poison/magic/fire damage to wands. * Added +5-10/10-20/20-30% mana regeneration as an affix for orbs and wands. * Added +10-20/20-30/30-40% mana regeneration as an affix for staves. * Added +5-10/10-20/20-30 life replenish as an affix for orbs and wands. * Added +10-20/20-30/30-40 life replenish as an affix for staves. * Added +1-2/3-5/6-9 strength as an affix for orbs, wands and staves. * Added +3-5/6-9/10-15 dexterity as an affix for orbs and wands. * Fixed +10% faster cast rate not spawning on high level circlets. * Fixed +30-40% single element resistance affixes not properly spawning on shields. * Reduced the shop price of several affixes. * Fixed boots no longer rolling 10% faster hit recovery mod after ilvl 45. * Added crafting recipes for arrows (uses the same ingredients as shield recipes).   + Blood: 5-10% crushing blow, 10-20 life, 2-4% life stolen on hit.   + Caster: 5-10% faster cast rate, 10-20 mana, 2-4 mana after each kill.   + Hitpower: 5% chance to cast level 4 Frost Nova when struck, -10 to -20% target defense, knockback.   + Safety: magic damage reduced by 4-7, physical damage reduced by 4-7, 10% faster run/walk.   + Vampiric: 2-4% mana stolen per hit, 20-30% poison length reduction, replenish life +5-10.   + Bountiful: 5-10 vitality, 15-25% better chance of magic items, 20-30% extra gold from monsters.   + Brilliant: 5-10 all resists, 100-150 defense vs. missile, 10% faster hit recovery.   **Season 11:**   * Magic weapons and armor now always roll 2 affixes above ilvl 65 * Magic jewels and jewelry now always roll 2 affixes above ilvl 85 * Magic charms now always roll 2 affixes above ilvl 90 * Druid pelts can now roll up to -10% cold pierce as a prefix (frigid, frostbitten and subzero affixes) * Druid pelts can now roll up to -10% fire pierce as a prefix (sizzling, singeing and infernal affixes) * Increased the frequency on +% enhanced defense prefixes * Reduced the level requirement of the Godly prefix (+101-200% enhanced defense) on rares to match the magic version * Increased the frequency of the Cruel prefix (+201-300% enhanced damage) on rares to match magic items * Reduced the level requirement of the Cruel prefix (+201-300% enhanced damage) on rares to match the magic version * Increased the frequency of the Visceral prefix (+301-400% enhanced damage) * Shimmering prefix (+3-5% all resistance) can now roll on chests and helmets * Rainbow prefix (+8-11% all resistance) can now roll on chests and helmets * Scintillating prefix (+12-15% all resistance) can now roll on chests and helmets * Prismatic prefix (+16-20% all resistance) can now roll on chests and helmets * Chromatic prefix (+20-30% all resistance) can now roll on chests and helmets * Sapphire prefix (+31-40% cold resist) can now roll on chests, helmets and shields * Ruby prefix (+31-40% fire resist) can now roll on chests, helmets and shields * Amber prefix (+31-40% lightning resist) can now roll on chests, helmets and shields * Emerald prefix (+31-40% poison resist) can now roll on chests, helmets and shields * Bright prefix will no longer spawn on items above ilvl 41 * Glimmering prefix will no longer spawn on items above ilvl 41 * Glowing prefix will no longer spawn on items above ilvl 46 * Emerald prefix (+3-7% magic find) will no longer spawn on jewels above ilvl 56 * Felicitous prefix (+7-10% magic find) now spawns on jewels above ilvl 26 * Fortuitous prefix (+11-15% magic find) now spawns on jewels above ilvl 46 * Zircon prefix (+5-10 to mana) will no longer spawn on jewels above ilvl 43 * Drake prefix (+21-30 to mana) will now spawn on jewels above ilvl 49 * Added Wyrm's prefix (+41-60 to mana) to chests and shields * Added Great Wyrm's prefix (+61-90 to mana) to chests and shields * Vulpine prefix (7-12% of damage taken goes to mana) will no longer spawn on items above ilvl 49 * Added new Tricky prefix (13-20% damage taken goes to mana) on orbs, staves, shields and amulets above ilvl 29 * Added new Devious prefix (21-30% damage taken goes to mana) on orbs, staves, shields and amulets above ilvl 49 * Increased the frequency of the Blocking suffix (10% increased chance of blocking / 15% faster block rate) * Increased the frequency of the Deflecting suffix (20% increased chance of blocking / 30% faster block rate) * Balance suffix (10% faster hit recovery) can now spawn on helmets and shields * Balance suffix (10% faster hit recovery) no longer spawns on items above ilvl 45 * Equilibrium suffix (17% faster hit recovery) now spawns on helmets * Stability suffix (24% faster hit recovery) can now spawn on helmets and shields * Apprentice suffix (+10% faster cast rate) can now spawn on clubs * Magus suffix (+20% faster cast rate) can now spawn on clubs * Added new Archmage suffix (30% faster cast rate) to orbs, rods and clubs * Added new Archmage suffix (40% faster cast rate) to staves * Life Everlasting suffix (damage reduced by 10-25) added to rare chests and shields * Sentinel suffix (magic damage reduced by 2-4) on circlets, chests and shields no longer spawns on items above ilvl 64 * Added new Fortification suffix (magic damage reduced by 12-16) on chests and shields above item level 61 * Increased the frequency of the Pacing suffix (+10% faster run walk) on amazon weapons * Increased the frequency of the Haste suffix (+20% faster run walk) on amazon weapons * Locust suffix (+4-7% life stolen per hit) added to helms * Wraith suffix (+4-7% mana stolen per hit) added to helms * Doubled the value of all replenish life affixes * Sun suffix (+5 to light radius, +5% bonus to attack rating) increased to +10-20% bonus to attack rating * Added Dexterity suffix (+1-3 to dexterity) to helmets * Added Skill suffix (+3-5 to dexterity) to helmets * Added Accuracy suffix (+6-9 to dexterity) to helmets * Added Precision suffix (+10-15 to dexterity) to helmets * Added Perfection suffix (+16-20 to dexterity) to helmets * Added Nirvana suffix (+21-30 to dexterity) to chests, helmets and shields * Added Energy suffix (+1-3 to energy) to chests, helmets and shields * Added Mind suffix (+3-5 to energy) to chests, helmets and shields * Added Brilliance suffix (+6-9 to energy) to chests, helmets and shields * Added Sorcery suffix (+10-15 to energy) to chests, helmets and shields * Added Wizardy suffix (+16-20 to energy) to chests, helmets and shields * Added Enlightenment suffix (+21-30 to energy) to chests, helmets and shields * Added Strength suffix (+1-3 to strength) to helmets * Added Might suffix (+3-5 to strength) to helmets * Added Ox suffix (+6-9 to strength) to helmets * Added Giant suffix (+10-15 to strength) to helmets * Added Titan suffix (+16-20 to strength) to helmets * Added Atlas suffix (+21-30 to strength) to chests, helmets and shields * Increased the frequency of % physical damage reduction affixes * Bloodthirster's prefix on weapons +136-190 open wounds damage per second increased to 204-285 * Gorelust's prefix on weapons +224-310 open wounds damage per second increased to 407-563 * Gory suffix on weapons +30-42 open wounds damage per second increased to +33-46 increased * Sanguinary suffix on weapons +88-124 open wounds damage per second increased to 122-172 * Hematic suffix on weapons +112-155 open wounds damage per second increased to 235-325 * Fixed level 15 amplify damage procs not spawning on weapons   **Season 10:**   * Amplify Damage proc radius increased from 9 to 14 * Weaken proc radius increased from 12 to 17 * Iron Maiden proc radius increased from 12 to 17 * Life Tap proc radius increased from 6 to 11 * Decrepify proc radius increased from 12 to 17 * Lower Resist proc radius increased from 9 to 14 * Added new affix "Sizzling"   + Spawns on bows, crossbows, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 10-29 items   + Grants -[2-4]% to Enemy Fire Resistance (staves will roll -[3-6]% instead) * Added new affix "Singeing"   + Spawns on bows, crossbows, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 30-59 items   + Grants -[4-6]% to Enemy Fire Resistance (staves will roll -[6-10]% instead) * Added new affix "Infernal"   + Spawns on bows, crossbows, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 60+ items   + Grants -[6-10]% to Enemy Fire Resistance (staves will roll -[10-15]% instead) * Added new affix "Frigid"   + Spawns on bows, crossbows, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 10-29 items   + Grants -[2-4]% to Enemy Cold Resistance (staves will roll -[3-6]% instead) * Added new affix "Frostbitten"   + Spawns on bows, crossbows, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 30-59 items   + Grants -[4-6]% to Enemy Cold Resistance (staves will roll -[6-10]% instead) * Added new affix "Subzero"   + Spawns on bows, crossbows, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 60+ items   + Grants -[6-10]% to Enemy Cold Resistance (staves will roll -[10-15]% instead) * Added new affix "Crackling"   + Spawns on javelins, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 10-29 items   + Grants -[2-4]% to Enemy Lightning Resistance (staves and two-handed Amazon spears will roll -[3-6]% instead) * Added new affix "Jolting"   + Spawns on javelins, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 30-59 items   + Grants -[4-6]% to Enemy Lightning Resistance (staves and two-handed Amazon spears will roll -[6-10]% instead) * Added new affix "Surging"   + Spawns on javelins, scepters, crystal-based swords, orbs, claws, and staves   + Spawns on level 60+ items   + Grants -[6-10]% to Enemy Lightning Resistance (staves and two-handed Amazon spears will roll -[10-15]% instead) * Added a new affix "Decaying"   + Spawns on javelins, wands, and claws   + Spawns on level 10-29 items   + Grants -[2-4]% to Enemy Poison Resistance * Added a new affix "Festering"   + Spawns on javelins, wands, and claws   + Spawns on level 30-59 items   + Grants -[4-6]% to Enemy Poison Resistance * Added a new affix "Necrotic"   + Spawns on javelins, wands, and claws   + Spawns on level 60+ items   + Grants -[6-10]% to Enemy Poison Resistance   **Season 9:**   * Increased elemental damage prefixes and suffixes   + Suffixes will now be roughly 70% of the prefix damage values   + Cold damage prefixes and suffixes are unfortunately not being buffed as much as other elements due to maximum damage limitations that we will review in a future season * Added a new level 76 poison damage prefix: "Virulent" * Added new level 70 elemental damage suffixes for each element type   + Of Ashes (Fire)   + Of Maelstrom (Lightning)   + Of Hypothermia (Cold)   + Of Contagion (Poison) * Added Lower Resist and Amplify Damage procs to the rare affix pool (on cast and on attack)   + 8/10/12% chance to cast levels 5/10/15 lower resist on cast/striking * Kris/Cinquedas/Fanged knife 20% deadly strike automod replaced with poison damage over 2 seconds * Daggers can no longer roll +1/+2 barbarian skill affixes * Daggers can no longer roll barbarian skill tabs as an affix * Daggers can now roll +1/+2 to assassin skills as an affix * Daggers can now roll all assassin skill tabs as affixes * Daggers can now roll the following automods   + Poison Strike   + Tiger Strike   + Fists of Fire   + Claws of Thunder   + Blades of Ice   + Cobra Strike   + Phoenix Strike   + Dragon Talon   + Dragon Tail   + Dragon Flight   + Blade Sentinel   + Blade Fury   + Blade Shield   **Season 7:**   * Rare items have received a massive overhaul   + Many low level affixes will no longer spawn 40 levels after they are first available *(fixed - added list of affixes below)*     - Sturdy, Strong, Glorious (10-50% enhanced defense)     - Jagged, Deadly, Vicious, Brutal, Massive (10-65% enhanced damage)     - Bronze, Iron (10-40 attack rating)     - Sharp, Fine, Warrior's (10-60 attack rating & 10-40% enhanced damage)     - Lizard's, Snake's, Serpent's (3-20 mana)     - Shimmering (3-7 all resistances)     - Azure, Crimson, Tangerine, Beryl (5-10% elemental resist)     - Triumphant (1 mana after each kill)     - Lunar, Arcadian (25-100 attack rating vs demons & 10-50% enhanced damage vs demons)     - Snowy, Fiery, Static, Septic, Foul (flat elemental damage)     - Consecrated (25-75 attack rating vs undead & 25-75% enhanced damage vs undead)     - Blood Letting (1 life after each kill)     - Health, Protection, Absorption (physical damage taken reduced by 1-3)     - Warding (magic damage taken reduced by 1-2)     - Thorns, Spikes, Razors (attack takes damage of 3-40)     - Frost, Icicle, Flame, Fire, Burning, Shock, Lightning, Blight, Venom (flat elemental damage)     - Craftsmanship, Quality, Maiming, Slaying (1-8 maximum damage)     - Worth, Measure (1-5 minimum damage)     - Dexterity, Skill (1-5 dexterity)     - Energy, Mind (1-6 energy)     - Light, Radiance (1-3 light radius & 15-60 attack rating)     - Jackal, Fox, Wolf (1-20 life)     - Strength, Might (1-5 strength)     - Damage Amplification (level 15 amplify damage on striking)     - Savagery, Devastation (5-15% deadly strike)     - Bleeding, Siphoning (open wounds)     - Chipping, Crumbling (5-15% crushing blow)   + There are two new tiers of amplify damage procs   + Magic and rare staves now have three tiers (alevels of affixes 37/56/76) of chance to cast on casting procs for the following skills (Fireball, Lightning, Chain Lightning, Nova, Charged Bolt, Frost Nova, Ice Barrage) These procs are level 18/24/30 based on their tiers and have different chance to proc based on the level of the skill   + Magic and rare weapons now have three tiers (alevels of affixes 37/56/76) of chance to cast on striking procs for the following skills (Fireball, Lightning, Chain Lightning, Nova, Charged Bolt, Frost Nova, Ice Barrage) These procs are level 18/24/30 based on their tiers and have different chance to proc based on the level of the skill   + Higher values of damage reduced by and magic damaged reduced by are available   + Thorns stats on rares have been massively buffed and a new tier has been added   + There is now an open wounds and added open wounds damage per level hybrid prefix on jewels   **Season 3:**   * Skill charges no longer appear on items (with the exception of curse charges and teleport charges still spawning on items) * Vampire Mana leech mod has been reduced from item level 86 and required level 74 to item level 76 and required level 74 to 64 (this will prevent super high level crafted mana leech rings) * Lamprey Life leech mod has been reduced from item level 86 and required level 85 to item level 75 and required level 73 to 63 (this will prevent super high level crafted life leech rings) * **THE FOLLOWING MODS NOW SPAWN ON MAGIC AND RARE ITEMS**   Cerulean   * 21-30 mana * Jewels (49)   Apprentice   * 10% Faster Cast Rate * Armor (17), Shield (17), Gloves (25), Belt (25) *(fixed - listed rlvls instead of alvls)*   Magus   * 20% Faster Cast Rate * Armor (25), Shield (25) (scepters now as well) *(fixed - listed rlvls instead of alvls)*   Defending   * 5-10% Damage Reduction * Armor (45), Shield (45), Belt (65)   Protecting   * 10-15% Damage Reduction * Armor (65), Shield (65)   Guardianship   * 15-20% Damage Reduction * Armor (85), Shield (85)   Supporting   * 10-20% Enhanced Damage * Armor (25), Shield (25)   Reinforcing   * 20-40% Enhanced Damage * Armor (35), Shield (35)   Empowering   * 40-60% Enhanced Damage * Armor (45), Shield (45)   Bolstering   * 60-80% Enhanced Damage * Armor (55), Shield (55)   Fortifying   * 80-120% Enhanced Damage * Armor (65), Shield (65)   Nirvana   * +21-30 to Dexterity * Amulets(72), Bows(72), Circlets(72), Crossbows(72)   Enlightenment   * +21-30 to Energy * Amulets(41), Circlets(41), Orbs(41), Staves(41), Wands(41)   Amicae   * Damage Reduced by 8-15 * Chests(51), Circlets(51), Shields(51)   Negation   * Magic Damage Reduced by 4-6 * Circlets(42), Amulets(42), Orbs(42) *(fixed - included chest/shield)*   Fortune   * 16-25% Better Chance of Getting Magic Items * Amulets(16), Boots(16), Circlets(16), Gloves(16), Rings(42)   Revivification   * Replenish Life +11-15 * Amulets(38), Circlets(38), Scepters(38)   Transportation   * 30% Faster Run/Walk, 80-90% Slower Stamina Drain * Boots(65)   Performance   * +9-14 to Minimum Damage * Weapons(48), Amulets(81[10-13]), Circlets(81[10-13]), Rings(81[10-13])   Butchery   * +21-40 to Maximum Damage * Weapons(35)   Carnage   * +11-15 to Maximum Damage * Jewels(25)   Swords   * Attacker Takes Damage of 10-20 * Chests(47), Circlets(47), Shields(47)   Turquoise   * +16-20 to Mana * Jewels(29)   Fortuitous   * 11-15% Better Chance of Getting Magic Items * Amulets(12), Circlets(12), Rings(12), can now spawn on Helms(12) *(fixed - didn't mention helms)*   Argent   * +61-100 to Attack Rating * Jewels(44)   Artisan's   * Adds 3 Sockets * Chests(33) Shields(33) Weapons(33)   Pestilent   * +275 Poison Damage over 6 Seconds * Weapons(50)   Elephant   * (+0.5 per Character Level) 0.5-49.5 to Life and (+0.25 per Character Level) 0.25-24.75 to Mana (Based on Character Level) * Circlets(37), Druid Pelts(37) *(fixed - included helms)*   Memory   * (+0.75 per Character Level) 0.75-74.25 to Mana (Based on Character Level) * Amulets(20), Circlets(20), Druid Pelts(20)   Vermilion   * +11-15 to Maximum Damage * Jewels(58)   Bahamut's   * +91-120 to Mana * Amulets(45), Circlets(45), Orbs(45), Rings(45), Rods(45)   Colossus   * +41-60 to Life * Amulets(30), Barbarian Helms(30), Belts(30), Chests(30), Circlets(30), Druid Pelts(75), Shields(75)   Archer's   * +3 to Bow and Crossbow Skills (Amazon only) * Bows(60), Crossbows(60),   Lancer's   * +3 to Javelin and Spear Skills (Amazon only) * Amazon Specific Two Handed Spears(60), also spawns on magic Amulets(60) and Circlets(60) *(fixed)*   Harpoonist's   * +1 to Javelin and Spear Skills (Amazon only) * Gloves(20), Spears(20), Grand Charms(50), Circlets (20), Amulets (20)   Spearmaiden's   * +2 to Javelin and Spear Skills (Amazon only) * Gloves(40), Spears(40), Circlets (20), Amulets (20)   Squid   * +61-80 to Life * Barbarian Helms(40), Belts(40), Chests(40), Circlets(40), can now spawn on Shields(40) *(fixed - didn't mention shields)*   Whale   * +81-100 to Life * Barbarian Helms(50), Belts(50), Chests(50), Circlets(50), can now spawn on Shields(50) *(fixed - didn't mention shields)*   Centaur   * (+0.75 per Character Level) 0.75-74.25 to Life (Based on Character Level) * Barbarian Helms(20), Chests(20), Druid Pelts(20), can now spawn on Shields(20) *(fixed - didn't mention shields)*   Slayer   * +1 to Barbarian Skill Levels Armor (65), Shield (65), Helm (65) *(fixed alvl)*   Maiden's   * +1 to Amazon Skill Levels Armor (36), Shield (36), Helm (36) *(fixed alvl)*   Monk's   * +1 to Paladin Skill Levels Armor (65), Shield (65), Helm (65) *(fixed alvl)*   Summoner's   * +1 to Necromancer Skill Levels Armor (65), Shield (65), Helm (65) *(fixed alvl)*   Angel's   * +1 to Sorceress Skill Levels Armor (65), Shield (65), Helm (65) *(fixed alvl)*   Shaman's   * +1 to Druid Skill Levels Armor (65), Shield (65), Helm (65) *(fixed alvl)*   Magekiller's   * +1 to Assassin Skill Levels Armor (65), Shield (65), Helm (65) *(fixed alvl)*   Triumphant --- ADDED TO HELMS / SHIELDS / ARMORS   * +1 Mana After Each Kill   Aureolic --- ADDED TO HELMS / SHIELDS / ARMORS   * +1-3 Mana After Each Kill   Victorious --- ADDED TO HELMS / SHIELDS / ARMORS   * +2-5 Mana After Each Kill   Blood Letting --- ADDED TO HELMS / SHIELDS / ARMORS / WEAPONS / RINGS / CIRCLETS *(fixed - didn't include circlets)*   * +1 Life After Each Kill   Blood Sucking --- ADDED TO HELMS / SHIELDS / ARMORS / WEAPONS / RINGS   * +1-3 Life After Each Kill   Murderous --- ADDED TO HELMS / SHIELDS / ARMORS / WEAPONS / CIRCLETS *(fixed - didn't include circlets)*   * +2-5 Life After Each Kill   **THE FOLLOWING MODS HAVE BEEN ADDED TO RARE CHEST ARMORS AND GLOVES**  Iron   * +21-40 to Attack Rating * Circlets(4) Rings(4) Weapons(4)   Steel   * +41-60 to Attack Rating * Circlets(8) Rings(8) Weapons(8)   Silver   * +61-80 to Attack Rating * Circlets(12) Rings(12) Weapons(12)   Gold   * +81-100 to Attack Rating * Circlets(17) Rings(17) Weapons(17)   Platinum   * +101-120 to Attack Rating * Circlets(22) Rings(22) Weapons(22)   **THE FOLLOWING NOW ROLL ON CHEST ARMOR**  Radiance   * +3 to Light Radius, +30 to Attack Rating (changed to 30-60) * Amulets(15), Bows(15), Crossbows(15), Helms(15), Rings(15), Rods(15), Chests (15)   Added a new mod: Clarity   * +4 light radius +60-120 to attack rating (requires level 21) * Amulets(25), Bows(25), Crossbows(25), Helms(25), Rings(25), Rods(25), Chests (25) *(fixed - alvl/rlvl were incorrect)*   Added new mod: of divinity   * +5 light radius and 120-240 attack rating (requires level 42) * Amulets(50), Bows(50), Crossbows(50), Rods(50), Chests (50) *(fixed - alvls were incorrect)*   Sun   * +5 to Light Radius, 5% Bonus to Attack Rating * Amulets(17), Bows(17), Crossbows(17), Gloves(17), Helms(17), Rings(17), Rods(17)   Added new mod: Sunset   * +5 light radius, 10% attack rating (requires level 22) * Amulets(27), Bows(27), Crossbows(27), Gloves(27), Helms(27), Rings(27), Rods(27) *(fixed - alvls were incorrect)*   Perfection   * +16-20 to Dexterity * Amulets(59), Bows(59), Circlets(59), Crossbows(59), Gloves(75), Rings(75)   **THE FOLLOWING CAN NOW SPAWN ON RARE HELMS**  Chance   * 5-15% Better Chance of Getting Magic Items * Helms (12)   Fortune   * 16-25% Better Chance of Getting Magic Items * Helms (16)   Leech   * 2-5% Life Stolen per Hit * Helms (14[3-4])   Bat   * 2-5% Mana Stolen per Hit * Helms (15[3-4])   Bronze   * +10-20 to Attack Rating * Helms (1)   Iron   * +21-40 to Attack Rating * Helms (4)   Steel   * +41-60 to Attack Rating * Helms (8)   Silver   * +61-80 to Attack Rating * Helms (12)   Gold   * +81-100 to Attack Rating * Helms (17)   Platinum   * +101-120 to Attack Rating * Helms (22)   Arcadian   * +51-100 to Attack Rating against Demons +26-50% Damage to Demons * Helms (15)   Craftsmanship   * +1-5 to Maximum Damage * Helms (1-7[1-2];8-14[2-3];15[4-5])   Quality   * +2-8 to Maximum Damage * Helms (23-29[6-7];30[7-8])   Maiming   * +3-12 to Maximum Damage * Helms (37-44[9-10];45[11-12])   Worth   * +1-3 to Minimum Damage * Helms (15[2-3])   Measure   * +3-5 to Minimum Damage * Helms (37[4-5])   Excellence   * +5-9 to Minimum Damage * Helms (59[6-9])   Performance   * +10-13 to min damage * 81 level 73 level req   Carnage   * +11-14 to max damage * 71 level 58 level req (now on amulets, rings, circlets, helms) *(fixed - alvl/rlvl were incorrect)*   **THE FOLLOWING NOW ROLL ON AMAZON SPECIFIC RARE / MAGIC WEAPONS**  Pacing   * 10% Faster Run/Walk * Boots(12), Circlets(12)   Haste   * 20% Faster Run/Walk * Boots(22), Circlets(22)   **THE FOLLOWING MODS HAVE BEEN ADDED TO MAGIC AND RARE SHIELDS**  Giant   * +10-15 to Strength * Amulets(42), Belts(42), Circlets(42), Clubs(42), Hammers(42), Chests(55), Maces(55), Rings(55), Scepters(55), Gloves(59), Melee Weapons(59)   Titan   * +16-20 to Strength * Amulets(58), Belts(58), Circlets(58), Clubs(58), Hammers(58), Chests(74), Maces(74), Rings(74), Scepters(74)   Precision   * +10-15 to Dexterity * Amulets(43), Bows(43), Circlets(43), Crossbows(43), Gloves(56), Rings(56), Chests(60), Boots(60) * also appears on rare chests/boots instead of just magic chests/boots *(fixed - wasn't mentioned)*   Perfection   * +16-20 to Dexterity * Amulets(59), Bows(59), Circlets(59), Crossbows(59), Gloves(75), Rings(75)   Chromatic   * All Resistances +21-30% * Shields(50)   **THE FOLLOWING HAVE BEEN ADDED TO RARE WEAPONS**  NEW MOD: Visceral   * 301-400% enhanced damage * (affix level 75 and rolls on bows / xbows, daggers, throwing knives, throwing axes, clubs, maces, amazon javelins) *(fixed - alvl 75, not rlvl 75)*   New Deadly Strike, Open Wounds and Crushing Blow suffixes for rares and crafts that can spawn on all weapons besides staves, wands and orbs   * weapons (18) - 5-10% deadly strike, cb or ow (can only roll one of the three) * weapons (28) - 10-15% * weapons (38) - 15-20% * weapons (48) - 20-25% * weapons (58) - 25-30%   **THE FOLLOWING CAN NOW SPAWN ON RARE BOWS**  Grandmaster's   * +251-300 to Attack Rating; 151-200% Enhanced Damage - Weapons(69)   Celestial   * +301-400 to Attack Rating vs. Demons; 201-300% Enhanced Damage vs. Demons - Weapons(55)   Divine   * +326-450 to Attack Rating vs. Undead; 276-350% Enhanced Damage vs. Undead - Weapons(45)   Swiftness   * 30% Increased Attack Speed * Melee Weapons(34)   Quickness   * 40% Increased Attack Speed * Melee Weapons(46)   **THE FOLLOWING HAVE BEEN ADDED TO RARE JEWELS** Victorious   * ~~+2-5 Mana After Each Kill~~ *(fixed - not available on jewels)*   Blood Letting   * ~~+1 Life After Each Kill~~ *(fixed - not available on jewels)*   Blood Sucking   * +1-3 Life After Each Kill   Ruby   * +31-40% Enhanced Damage *(fixed - wasn't included)* |

## Highest-Level Affixes (above alvl 71)

The following chart duplicates some of the information from the above charts, and presents it a slightly different (older) form. This same info can be seen by simply sorting the above charts by alvl.

| Affix | P/S | Attributes | Item Type (alvl) |  |
| --- | --- | --- | --- | --- |
| Valkyrie's | P | +2 to Amazon Skill Levels | Missile Weapon(50), Spear(50), Amulet(90), Circlet(90) (rlvl 42, 67) | 90 |
| Witch-Hunter's | P | +2 to Assassin Skills | Claw(50), Amulet(90), Circlet(90) (rlvl 42, 67) | 90 |
| Berserker's | P | +2 to Barbarian Skill Levels | Barbarian Helm(50), Club(50), Hammer(50), Tipped Mace(50), Axe(50), Throwing Knife(50), Two-Handed SpearNC(50), Sword(50), Amulet(90), Circlet(90) (rlvl 42, 67) | 90 |
| Hierophant's | P | +2 to Druid Skill Levels | Druid Helm(50), Club(50), Amulet(90), Circlet(90) (rlvl 42, 67) | 90 |
| Necromancer's | P | +2 to Necromancer Skill Levels | Necromancer Shield(50), Wand(50), Knife(50), Amulet(90), Circlet(90) (rlvl 42, 67) | 90 |
| Priest's | P | +2 to Paladin Skill Levels | Paladin Shield(50), Scepter(50), Hammer(65), Tipped Mace(65), ShieldNC(65), Sword(65), Amulet(90), Circlet(90) (rlvl 42, 58, 67) | 90 |
| Arch-Angel's | P | +2 to Sorceress Skill Levels | Orb(50), Staff(50), Amulet(90), Circlet(90) (rlvl 42, 67) | 90 |
| Craftsmanship | S | +1 to Maximum Damage | Grand Charm(1), Large Charm(26), Small Charm(85) (rlvl 1, 19, 77) | 85 |
| Jagged | P | +1 to Maximum Damage | Small Charm(81) (rlvl 73) | 81 |
| Red | P | +1 to Minimum Damage | Grand Charm(15), Large Charm(30), Small Charm(90) (rlvl 11, 22, 82) | 90 |
| Bloody | P | +3 to Minimum Damage | Grand Charm(75) (rlvl 67) | 75 |
| Pestilent | P | +174 Poison Damage over 2 Seconds | Grand Charm(88) (rlvl 80) | 88 |
| Flaming | P | Adds [27-51] to [54-78] Fire Damage | Grand Charm(89) (rlvl 81) | 89 |
| Shocking | P | Adds 1 to [84-135] Lightning Damage | Grand Charm(90) (rlvl 82) | 90 |
| Hibernal | P | Adds [30-35] to [54-73] Cold Damage | Grand Charm(91) (rlvl 83) | 91 |
| Vita | S | +[36-45] to Life | Grand Charm(77[36-40];91[41-45]) (rlvl 69, 83) | 91 |
| Vita | S | +[31-35] to Life | Large Charm(74) (rlvl 66) | 74 |
| Guardianship | S | Physical Damage Taken Reduced by [15-20]% | Chest(85), Shield(85) (rlvl 60) | 85 |
| Rampaging | P | +[160-200]% Enhanced Damage | Chest(85), Shield(85) (rlvl 78) | 85 |
| Embattled | P | +[120-160]% Enhanced Damage | Chest(75), Shield(75) (rlvl 68) | 75 |
| Visceral | P | +[301-400]% Enhanced Damage | Club(75), Tipped Mace(75), Knife(75), Throwing Axe(75), Amazon Javelin(75), Missile Weapon(75) (rlvl 69) | 75 |
| Scorching | P | Adds [217-306] to [325-432] Fire Damage | Weapon(77), Quiver(77) (rlvl 67) | 77 |
| Shocking | P | Adds 1 to [433-576] Lightning Damage | Weapon(76), Quiver(76) (rlvl 66) | 76 |
| Performance | S | +[9-14] to Minimum Damage | WeaponP(48), Amulet(81[10-13]), Ring(81[10-13]), Circlet(81[10-13]), Helm(81[10-13]) (rlvl 40, 63) | 81 |
| Transcendence | S | +[15-20] to Minimum Damage | WeaponP(76) (rlvl 68) | 76 |
| Vampire | S | [6-9]% Mana Stolen per Hit | Melee Weapon(56[8-9]), Ring(76[6]), Amulet(78[7-8]), Circlet(78[7-8]) (rlvl 48, 64, 66) | 78 |
| Lamprey | S | [6-9]% Life Stolen per Hit | Melee Weapon(55[8-9]), Amulet(75[6]), Ring(77[7-8]), Circlet(77[7-8]) (rlvl 43, 63, 65) | 77 |
| Colossus | S | +[41-60] to Life | Amulet(30), Circlet(30), Barbarian Helm(30), Belt(30), Chest(30), Druid Helm(75), Shield(75) (rlvl 22, 67) | 75 |
| Titan | S | +[16-20] to Strength | Amulet(58), Circlet(58), Belt(58), Club(58), Hammer(58), Tipped Mace(74), Scepter(74), Ring(74), Chest(74), Shield(74) (rlvl 50, 66) | 74 |
| Perfection | S | +[16-20] to Dexterity | Amulet(59), Circlet(59), Missile Weapon(59), Chest(59), Shield(59),  Gloves(75), Ring(75) (rlvl 51, 67) | 75 |
| Nirvana | S | +[21-30] to Dexterity | Amulet(72), Circlet(72), Missile Weapon(72) (rlvl 64) | 72 |
| Lower Resistance | S | Level X Lower Resist (Y Charges) | Necromancer Shield(36[28/15]), Wand(36[28/15]), Knife(36[28/15]), Staff(72[28/15]) (rlvl 36, 72) | 72 |
| Lower Resist | S | 12% Chance to Cast Level 15 Lower Resist on Striking | WeaponP(76) (rlvl 57) | 76 |
| Lower Resist | S | 12% Chance to Cast Level 15 Lower Resist on Casting | Staff(76) (rlvl 57) | 76 |
| Damage Amplification | S | 12% Chance to Cast Level 31 Amplify Damage on Striking | WeaponP(76) (rlvl 57) | 76 |
| Damage Amplification | S | 12% Chance to Cast Level 31 Amplify Damage on Casting | Staff(76) (rlvl 57) | 76 |
| Fireball | S | 16% Chance to Cast Level 30 Fire Ball on Striking | WeaponP(76) (rlvl 57) | 76 |
| Fireball | S | 14% Chance to Cast Level 30 Fire Ball on Casting | Staff(76) (rlvl 57) | 76 |
| Charged Bolt | S | 20% Chance to Cast Level 30 Charged Bolt on Striking | WeaponP(76) (rlvl 57) | 76 |
| Charged Bolt | S | 18% Chance to Cast Level 30 Charged Bolt on Casting | Staff(76) (rlvl 57) | 76 |
| Lightning | S | 16% Chance to Cast Level 30 Lightning on Striking | WeaponP(76) (rlvl 57) | 76 |
| Lightning | S | 14% Chance to Cast Level 30 Lightning on Casting | Staff(76) (rlvl 57) | 76 |
| Chain Lightning | S | 14% Chance to Cast Level 30 Chain Lightning on Striking | WeaponP(76) (rlvl 57) | 76 |
| Chain Lightning | S | 12% Chance to Cast Level 30 Chain Lightning on Casting | Staff(76) (rlvl 57) | 76 |
| Nova | S | 16% Chance to Cast Level 30 Nova on Striking | WeaponP(76) (rlvl 57) | 76 |
| Nova | S | 14% Chance to Cast Level 30 Nova on Casting | Staff(76) (rlvl 57) | 76 |
| Frost Nova | S | 18% Chance to Cast Level 30 Frost Nova on Striking | WeaponP(76) (rlvl 57) | 76 |
| Frost Nova | S | 16% Chance to Cast Level 30 Frost Nova on Casting | Staff(76) (rlvl 57) | 76 |
| Ice Barrage | S | 12% Chance to Cast Level 30 Ice Barrage on Striking | WeaponP(76) (rlvl 57) | 76 |
| Ice Barrage | S | 10% Chance to Cast Level 30 Ice Barrage on Casting | Staff(76) (rlvl 57) | 76 |

While items dropped from monsters will always have an ilvl that's equal to the monster level (which is generally just the zone level, or +2/+3 higher for champion/unique monsters), the alvl is what matters and that's sometimes harder to figure out. Using the formula above, here are some examples of affixes and the ilvls needed for them:

:   **Witch-Hunter's**: ilvl 90 (amulets), ilvl 87 (Circlet), ilvl 82 (Coronet), ilvl 77 (Tiara), ilvl 1 (Diadem), ilvl 75 (most claws), ilvl 50-74 for claws with a qlvl lower than 50 (e.g. Greater Claws)
:   **Arch-Angel's**: ilvl 90 (amulets), ilvl 87 (Circlet), ilvl 82 (Coronet), ilvl 77 (Tiara), ilvl 1 (Diadem), ilvl 49 (orbs/staves)
:   **Vita**: ilvl 91 (41-45 life) or ilvl 77 (36-40 life) for grand charms, ilvl 81 for large charms
:   **Craftsmanship**: ilvl 92 for small charms
:   **Guardianship**: ilvl 92 for most chests/shields, ilvl 85-91 for chests/shields with a qlvl lower than 14 (Scale Mail, Spiked Shield, Rondache, Zombie Head, etc)
:   **Rampaging**: ilvl 92 for most, ilvl 85-91 for low qlvls (same as Guardianship)
:   **Embattled**: ilvl 87 for most chests/shields, ilvl 75-86 for chests/shields with a qlvl lower than 24 (Splint Mail, Tower Shield, Aerin Shield, Gargoyle Head, etc)
:   **Visceral**: ilvl 87 for most eligible weapons, ilvl 75-86 for weapons with a qlvl lower than 24 (Spiked Club, Flail, Blade, Balanced Axe/Knife, Maiden Javelin, Stag Bow, Long Battle Bow, Crossbow, etc)

Source of Information on this Page

See PD2's text files for updated info when game changes are made. Affix info is listed in MagicPrefix.txt and MagicSuffix.txt. The files are best viewed in table format since they are tab-delineated, so they should be opened with Microsoft Excel (or similar programs) or their text should be copy/pasted into a spreadsheet. For convenience, many of the game's text files are also saved on Google Drive: D2 Text File Tables.

If the files in these locations are not updated by others, you can extract them yourself from *pd2data.mpq* (found in *Diablo II/ProjectD2*) using an MPQ editor and D2 listfile - the text files will be in */data/global/excel*.

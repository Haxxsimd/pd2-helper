---
description: Write or edit loot filter rules in filter/
argument-hint: <request>
---
Request: $ARGUMENTS

1. Read `data/Filters.md` and `data/Filter_Info.md` for the PD2 filter syntax before writing anything. If a needed field/keyword isn't documented there, say so rather than guessing.
2. List `filter/`. Edit the existing filter if there is one, otherwise create `filter/pd2.filter`.
3. Keep rules ordered most-specific first, add a comment per rule, and don't remove existing rules unless asked.
4. Show the diff and tell the player where to place the file in their PD2 install.

# Singleplayer

Source: https://wiki.projectdiablo2.com/wiki/Singleplayer

This page lists all differences between the multiplayer and singleplayer versions of the game.

### Differences

* The **/players X** command (X is 1-8) artificially adjusts the number of "players in the game", which affects the nodrop rate and monster difficulty
* Non-PlugY: The shared stash is not enabled for singleplayer since PlugY already includes its own shared stash which has more features suited for offline play
* Major new endgame content may be restricted during the season it's introduced, in which case it won't be available in singleplayer or non-ladder during that time:
  + Season 4 - Rathma disabled
  + Season 7 - Difficulty levels above level 1 for Diablo Clone & Rathma disabled
* The DPS meter doesn't work in singleplayer (nor do new commands such as .roll or .party)
* The "lock inventory" button doesn't work in singleplayer

### Singleplayer-Only Bugs

* PlugY: Having too many maps in a stash page can cause crashes if that page is the most recently visited stash page

  :   Fix: Reduce the number of maps stored per page, or switch to another page before leaving the stash
* PlugY: Having gold in the shared stash can cause issues such as preventing oskills from working correctly

  :   Fix: Remove all gold from the shared stash, or disable the shared gold feature in the config file
* PlugY: The "toggle stash" button may be set to the wrong stash upon loading until interacting with the current stash - this happens if the most recent stash interaction prior to saving/exiting involved using a PlugY stash button instead of manipulating an item in the stash

  :   Workaround: Add or remove an item from the stash prior to saving/exiting (this also fixes the button at any time if it's set wrong)
* PlugY: Stash navigation may be buggy if the stash pages are empty - the navigation will appear to jump between the wrong pages, but it is actually just displaying the wrong page numbers for all pages between the first page (page 1) and the first index (page 10)

  :   Fix: Put an item on page 10 or higher and save/exit

Also see: Bugs

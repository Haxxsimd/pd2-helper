# Support FAQ

Source: https://wiki.projectdiablo2.com/wiki/Support_FAQ

# Game errors & crashes

## Unhandled Exception: ACCESS\_VIOLATION (c0000005)

**This is a generic, catch-all error and is not a Project Diablo 2 only issue. Nearly all other Diablo II mods have had some users suffer from this problem. You can also read the D2R page which mentions the same issue with a few steps to address it too.**

**The issue does not affect everyone, only some people ever run into this issue. For some it has appeared after their first time playing, and for others it has come up after many seasons with no prior issues.**

**Try each of these one at a time and test the game after. Don't change them all at once**

1. Reboot your computer as a first step and see if it goes away. This is all it is for some people. Try rebooting 4-5 times even.
   * **Note: Shutting down is not the same as rebooting. Only a reboot will fully clear out certain portions of Windows.**
2. If you are using PlugY, make sure you are not mixing -3dfx and -w options in the shortcut and/or PlugY.ini file. Remove one or the other.
3. Make sure you have an exception/exclusion created in your anti-virus (likely Windows Defender) for the entire Diablo II folder. **See: #How-to create an exception in Windows Security/Defender**
   * This is part of the normal install process so you should have it anyways. If you get to the last option and end up changing the installation folder, you will need to update this.
4. Create overrides for the **ASLR** protection settings in Windows Exploit Protection for the **Diablo II.exe** and **Game.exe** files inside of the **ProjectD2** folder.
   1. Go to **Settings -> Windows Security -> App & browser control -> Exploit protection -> Exploit protection settings.**
   2. Click on **Program settings**, click the **Plus (+)**, select “**Choose exact file path**” and select the **Game.exe** file in the **ProjectD2** folder, **NOT** the base **Diablo II** folder.
   3. **There are two ASLR exclusions.** At a minimum, these must be overridden but you can also do all of them as well.
   4. **Make sure to check the override and that the switch is set to Off**

      :   Windows Exploit Protection Program Exclusion Window
      :   Windows Exploit Protection Program Exclusion - Mandatory ASLR
      :   Windows Exploit Protection Override - Bottom-up ASLR
   5. **Once again, make sure to check the override and that the switch is set to Off, exactly as it shows in the images above.**
   6. Repeat for **Diablo II.exe** as well as **PlugY.exe** if you are using it.
   7. **Reboot your computer. DO NOT SKIP THIS**
5. If you still receive the error or a new one whether at the same or different spot, go back to the previous step but apply every override.
   1. Pay careful attention to the checkboxes and toggles to make sure they match the images above (checked and toggled off).
   2. Reboot again
6. **See: #How-to run the game with different compatibility settings**
7. This could be due to sound device issues. **See: #Crash due to sound issues**
8. This could be due to display drivers issues. **See: page** for steps. Windows Update does not always automatically update the display drivers. Check the Nvidia or AMD software/website to check if there are newer display drivers.
9. **AMD GPUs only:** Some users have reported issues with particular versions of AMD GPU drivers. A good test for this is to try booting the game in ddraw mode. If ddraw works, this can be an indicator that an AMD driver is to blame. A good next step is to try rolling back your AMD drivers, rebooting, and seeing if you can start the game in 3dfx. Sometimes rolling back and then redoing the update to the latest driver again can resolve the issue as well.
10. If the issue is still not resolved, backup your Save folder and any other files you want to keep (you can just make a copy of the entire Diablo II folder) and then perform a clean reinstall (properly uninstall Diablo 2 and any PD2 Launchers), and delete the Diablo II folder if it still exists. See the **#How-to install Project Diablo 2** guide.
    * **Again, make sure to backup anything you may want to keep (save files, loot filters, etc). Please read and follow the instructions closely.**
    * If you have any questions, please ask on Discord in the the **#tech-support** channel.

## Halt error

1. Make sure you have an English version of Diablo 2 + LoD installed. **See: #How-to install Project Diablo 2** for links and information on downloading the proper installer.
2. Try changing loot filters -- this is harder to test unless you can consistently reproduce the error.
3. If you have tried using any Glide wrappers (such as Sven's) you may need to remove it or perform a reinstall of the game and launcher.
4. Your installation may be corrupt. Reinstall everything (Diablo II and the launcher) and make sure you have an exception created. **See: #How-to install Project Diablo 2**
5. This could be due to sound device issues. **See: #Crash due to sound issues**
6. If it happens during Rathma or other specific encounters, use the **#create-ticket** channel on Discord to report the issue. The ticket will have information about logs you can submit.

## Failed to load ProjectDiablo.dll

1. **See: #Problems with the PD2 Launcher**
2. **Make a backup of anything you may want to keep (save files, loot filters, etc).**
3. Perform a clean reinstall (properly uninstall Diablo 2 and any PD2 Launchers), and delete the Diablo II folder if it still exists. See the **#How-to install Project Diablo 2** guide.
   * **Please read and follow the instructions closely.**
   * If you have any questions, please ask on Discord in the the **#tech-support** channel.

## Crash when changing acts

1. Remove the -ns (no sound) argument from your game shortcut.
2. Check your system sound settings. If you do not have any active sound output devices, it is the same as using the -ns option.
   * Connect or enable a sound device for the game to use. You can mute the game volume in-game or through the system's sound mixer.
   * If you don't have one then you will simply have to deal with the problem until you can add or enable a device.

## Crash when creating or joining games

1. **See: #Halt error**
2. **See: #Unhandled Exception: ACCESS\_VIOLATION (c0000005)**
3. **See: #Crash due to sound issues**
4. Make sure you have an exception in Defender or other anti-virus. **See: #How-to create an exception in Windows Security/Defender**
5. Try compatibility mode. **See: #How-to run the game with different compatibility settings**
6. Your installation may be corrupt and you'll need to reinstall. **See: #How-to install Project Diablo 2**
   * Try installing to a non-default location (as mentioned in the install guide)
   * Try reinstalling with enGB (English EU) version of both the Diablo 2 + Expansion installers instead of enUS (as mentioned in the install guide)

## Crash when joining games but able to create them

**Try these one at a time and re-test joining a game. You do not need to make all of these changes all at once.**

1. Make sure you have an exception in Defender or other anti-virus. **See: #How-to create an exception in Windows Security/Defender**
2. Try compatibility mode. **See: #How-to run the game with different compatibility settings**
3. Create an override for the **Validate Heap Integrity** protection in **Windows Exploit Protection** for the **Diablo II.exe** and **Game.exe** files inside of the **ProjectD2** folder.
   1. Go to **Settings -> Windows Security -> App & browser control -> Exploit protection -> Exploit protection settings.**
   2. Click on **Program settings**, click the **Plus (+)**, select “**Choose exact file path**” and select the **Game.exe** file in the **ProjectD2** folder, **NOT** the base **Diablo II** folder.
   3. **Make sure to check the override and that the switch is set to Off**

      :   Windows Exploit Protection Program Exclusion Window
      :   Windows Exploit Protection Program - Validate Heap Integrity
   4. **Once again, make sure to check the override and that the switch is set to Off, exactly as it shows in the images above.**
   5. Repeat for **Diablo II.exe** as well as **PlugY.exe** if you are using it.
   6. **Reboot your computer. DO NOT SKIP THIS**
4. Your installation may be corrupt and you'll need to reinstall. **See: #How-to install Project Diablo 2**
   * Try installing to a non-default location (as mentioned in the install guide)
   * Try reinstalling with enGB (English EU) version of both the Diablo 2 + Expansion installers instead of enUS (as mentioned in the install guide)
   * **If you change the installation folder, you will need to update any exceptions or overrides you have made**

## Crash when looking at skills

1. Make sure you are using an English (US or EU) version of the game. **See: #How-to install Project Diablo 2**

## Crash when looking at items

1. Make sure you are using an English (US or EU) version of the game. **See: #How-to install Project Diablo 2**
2. The loot filter you are using likely has an error in it, try a different one to see if it still happens.

## Crash/error when viewing the Item menu in the in-game Settings screen

This happens when you disable your loot filter and your Filter level is set to anything but 1. Manually setting it back to 1 fixes it and you should be able to interact with the menu again. After you load your filter again you can set the level back to what it was.

1. Close out of Diablo II and the Launcher.
2. Go to into the ProjectD2 directory and open "ProjectDiablo.cfg" in notepad or another text editor.
3. Look for the line beginning with "Filter Level:" and set it to "Filter Level: 1"
4. Save the file and try the Settings/Item menu again

## Crash when launching game with SGD2FreeResolution.json error

1. Locate the **SGD2FreeResolution.json** in your **ProjectD2** folder and delete it.
2. Run the Launcher again and press Play to update
3. If that does not work, reinstall the PD2 Launcher -- you may have to delete the ProjectD2 folder to clear out any issues. Backup any filters/files if needed.

## Crash due to sound issues

If you have no sound devices listed in Windows and/or sound devices with driver issues you may have **Unhandled Exception** or **Halt** game crashes.

1. Check your Windows Sound Settings and make sure you have a valid output device selected. If you have none, try plugging in a USB headset or another sound device.
2. Check your Device Manager for any sound devices that may have issues -- they will typically have an exclamation on them. You may need to resolve any issues with those devices.
3. If you are unable to fix the problem, you can try creating a shortcut to **Game.exe** in the **ProjectD2** folder and adding the **-ns** argument to the target to set "No Sound"
   * This will likely cause you to #Crash when changing acts and if playing single player, can prevent you from completing the act.

## CD-ROM drive error

This is due to Anti-virus, Windows Security, Compatibility Mode or a corrupt install -- or a combination of them. The guides below include the various exceptions and overrides that typically correct the issue.

1. **See: #How-to run the game with different compatibility settings**
2. **See: #How-to create an exception in Windows Security/Defender**
3. **See: #Unhandled Exception: ACCESS\_VIOLATION (c0000005)**
4. **See: #Crash when joining games but able to create them**
5. **See: #How-to install Project Diablo 2**

## Unable to enter game, generic bad file/inventory data

You likely have one or more items that have been updated in a season and are not compatible. These changes are always explained well in advance on Discord in the **#announcements** channel.

**It is up to you to check for any changes like these. The PD2 team will not fix any stash or character that is no-longer playable other than to delete them.**

**Offline (Single Player/Plugy) Options**

1. Backup your saves and Diablo II folder in-case you need to start over
2. Try the character converter utility **https://github.com/BetweenWalls/PD2-Converter**

   :   * **Make sure to convert your character files and your PlugY stash file.**
3. If the converter doesn't work, check the pinned comments on Discord in the **#tech-support** channel to see if there is a method to roll-back your version
   1. If one exists, attempt to roll-back your version and then load each character and remove all items that were announced to be incompatible.

      :   * **You need to go through both the character and mercenary and every personal and shared stash tab.**
   2. Once you have removed all affected items, update to the latest version through the Launcher and make sure your Launcher version is the latest
   3. Repeat this process as needed until you remove all affected items
4. If no method is available or they do not solve the issue, your options are to:
   1. Continue to use your non-updated copy until a method is available (not always possible)
   2. Make a copy of your installation and saves to fix later and play with a fresh characters/stash
   3. Not play and wait for a possible method that works
   4. Delete all affected characters and/or your stash file and start from new

**Online (non-Ladder) Options**

1. **For Season 8 read this -> #announcements**
2. Create a new, non-Ladder character and attempt to create a game
3. If you are able to create a game then your shared stash doesn't contain affected items. You will have to delete any characters that receive the error.
4. If you receive the same error with a fresh character then your shared stash contains incompatible items and will not be able to use any non-Ladder characters.
   1. You will need to **#create-ticket** on Discord and request that your shared stash be deleted. You will lose all items in your shared stash.
   2. After your stash has been cleared, you can try each character again. If you still receive the error then an affected item is on that character either worn, in inventory or stash and will have to be deleted.

# Performance & graphical issues

## Choppy FPS while playing online or offline with DDraw graphics

1. Reboot
2. If you have a laptop and hybrid graphics (integrated + dedicated gpu) **See: #Poor performance with hybrid graphics**
3. If the Launcher Options for Show Window Borders is enabled, try turning it off.
4. Reset the settings by closing out of the game and launcher and delete the **ddraw.ini** file in the **ProjectD2** folder.

## Strange graphics when moving with Motion Prediction enabled

1. In the Diablo 2 in-game Video Options (ESC Menu), change the Lighting Quality to Medium or High
2. Also try turning Perspective Off in the same options menu

## Strange color shifts

1. Open the D2GL settings menu (CTRL+o)
2. On the Graphics tab disable **FXAA**
3. Update your video card drivers if possible
4. If you are using a laptop see #Poor performance with hybrid graphics if applicable

## Poor performance with hybrid graphics

If you have an integrated and dedicated video card (common in laptops) the game may be using the wrong video card. The steps below are for creating an override for the game to force it to use the dedicated video card.

1. Expand the section below for your make of video card and follow the steps
2. In some cases Windows 10/11 will override your video card drivers. You can also follow the **Windows 10/11 Graphics Settings** below to also set an additional override for the game.
3. You will need to restart the game and sometimes your computer
4. You can also adjust any performance settings in your video card's driver settings for the game, separate from your global settings. You may need to play with various in-game and video card setting to find what works best for you
5. **Also see: #Poor performance with 3dfx graphics mode**

**For Nvidia GPUs -->>**

|  |
| --- |
| 1. Open the Nvidia Control Panel and go into the Manage 3D Settings section Nvidia Control Panel 2. Click on the Program Settings tab 3. Click the Add button and find Diablo II in the list. Nvidia Control Panel Add Program 4. Hover over the program and make sure the path is to Game.exe in the ProjectD2 folder, not the base Diablo II folder or any other location 5. If you don't see it in the list, click the Browse button and navigate to Game.exe in the ProjectD2 folder to add it 6. Click Add Selected Program 7. Change the preferred graphics processor to your dedicated card instead of Auto-Select or Integrated. 8. Save the changes. |

**For AMD GPUs -->>**

|  |
| --- |
| 1. Follow this guide: https://www.amd.com/en/support/kb/faq/dh-017 |

**Other GPU and/or Windows 10/11 Graphics Settings -->>**

|  |
| --- |
| 1. Open the Graphics Settings options by going to Settings -> Display -> Graphics 2. Click **Add** and locate **Game.exe** in your **ProjectD2** folder Windows Graphics Settings    Windows Graphics Settings - Browse 3. Click **Diablo II** in the **app list** and then the **Options** button. Make sure the path is to the correct **Game.exe** in the **ProjectD2** folder. Windows Graphics Settings - App Options 4. Select the **High Performance** option which should list your dedicated GPU 5. Click **Save** Windows Graphics Settings - App Options |

## Poor performance with 3dfx graphics mode

1. If you only have an integrated or very old video card, you may have to switch to ddraw in the Launcher Options
2. If you have hybrid (integrated + dedicated) graphics see: **#Poor performance with hybrid graphics**
   * **Also try the "Other Graphics" option in the link above even if you don't have hybrid graphics** or an Nvidia/AMD card. Sometimes Windows will override the driver settings.
3. Even on high-end setups, uncapped or "ultra" settings can cause inconsistent performance which can lead to stuttering or more desync. Try the following settings in the 3dfx menu (ctrl+o):
   * FXAA off
   * V-Sync off
   * Max FPS = 60
   * Shader = Bilinear (1-pass) or XBRZ-Freescale (1-pass) -- or any other 1-pass shader.
4. Change the power settings in the OS/video drivers to High/Max Performance
5. Try adjusting other in-game or gpu software settings.
6. Update your video card drivers
7. If you are unable to resolve the issue, you may have something else on your system affecting the game's performance such as an OSD (on screen display) or audio software or anything else really.
8. You can also ask on Discord in the **#tech-support** channel.

## Slow mouse movement with 3dfx graphics enabled

1. In the advanced in-game settings (CTRL+O) try turning off FXAA and/or the HD Cursor setting.
2. Try turning off v-sync in the same options.
3. As a workaround, if you have more advanced mouse software you can also try creating a profile for the game with a higher DPI setting.

## Black screen and/or mouse cursor stuck in corner

1. Try turning off any On-Screen Display (OSD) or capture software you may have running:
   * Geforce Experience
   * AMD Catalyst
   * AMD Adrenaline
   * GPU Tweak
   * MSI Afterburner
   * OBS
   * etc.
2. Delete the **UI.ini** file in the **ProjectD2** folder and launch the game again
3. Try turning off the HD Cursor in the 3dfx menu (ctrl+o)
4. Try switching to ddraw and creating a game then back to 3dfx
   * If this fixes the issue, your resolution might be off. If so:
     + Switch to Windowed mode (ctrl+o) or ALT+Enter and then back to fullscreen
     + You may need to update your in-game res. **See: #Game resolution options missing and/or crash when changing resolution in game**
5. Try forcing Diablo II to run with the proper video card with the link below
   * This can sometimes be applicable even if you only have a single video card. Try the **"Other GPU"** option at a minimum.
   * **See: #Poor performance with hybrid graphics**

# In-game issues

## Stash tabs not working

1. Close out of the game and launcher.
2. If you are on a laptop with hybrid graphics first do this: **#Poor performance with hybrid graphics** and then try your stash tabs again.
3. Try changing your graphics mode to ddraw in the Launcher Options as a temporary workaround
   * If you are able to use both 3dfx and ddraw, try changing modes and testing in game then switch back and test again.
4. Try changing your in-game resolution (ESC menu -> Video) a couple times
   * If your game crashes see: **#Game resolution options missing and/or crash when changing resolution in game**

## Game resolution options missing and/or crash when changing resolution in game

1. Do not try to change the setting quickly, wait 1-2 seconds between each, longer if needed
2. These may seem strange however each method can give a different number of resolution options so you may have to try all of the following:
   * Try clicking on the resolution setting to change it
   * Try using the arrow keys to select the setting and then the left/right arrow keys to change it
   * Try using the arrow keys to select the setting and then press enter to change it

## You have music/ambient sound but no other game sounds

1. Try changing your surround sound settings on your sound card.
2. Try changing your sound output device to another (headset, monitor, speakers, etc).
3. Try running in ddraw and windowed mode (-w) from the Launcher options.
4. Try Compatibility mode if it is not already turned on. **See: #How-to run the game with different compatibility settings**

## Can’t click on in-game Settings button

1. Make sure you are using CTRL+Click and not just regular clicking.
2. Try switching graphics modes (3dfx or ddraw) in the Launcher Options

# Installation & other guides

## How-to install Project Diablo 2

* Project Diablo 2 is a free mod but it requires a legitimate install of Legacy Diablo 2 and Lord of Destruction **(not Resurrected)** from Blizzard. If you do not own a copy or need to purchase a new copy, use the links below.

* **Illegitimate cd-keys will result in the banning of your account.** This will not be reversed but you are allowed to properly purchase a new copy and create a new account.

:   :   https://us.shop.battle.net/en-us/product/diablo-ii
    :   https://us.shop.battle.net/en-us/product/diablo-ii-lord-of-destruction

* If you already own the game you can use this link to check your keys. If you have Physical copies go to Account Overview to Redeem your cd-keys and download the digital installers.

:   :   https://account.battle.net/games#classic-game-accounts

* **You must use an English installer.** To select the **enUS (English US)**, click the small gear icon next to the game's download link. You can also try the **enGB (English EU)** version which has fixed some additional issues for others.

:   :   https://www.blizzard.com/en-us/download/

* If you are having trouble with selecting an English installer on Blizzard's download page, below are direct links to the Downloaders from Blizzard's website:

:   **English US (enUS) installer**

    :   **https://us.battle.net/download/getLegacy?product=D2DV&locale=enUS&os=WIN**
    :   **https://us.battle.net/download/getLegacy?product=D2XP&locale=enUS&os=WIN**

:   **English EU (enGB) installer**

    :   **https://us.battle.net/download/getLegacy?product=D2DV&locale=enGB&os=WIN**
    :   **https://us.battle.net/download/getLegacy?product=D2XP&locale=enGB&os=WIN**

As a general tip, it is typically better to install Diablo II, ProjectD2 (and games in general) outside of a protected folder (C:\Program Files, C:\Program Files (x86), C:\Users) to prevent various issues. Your Desktop, Documents, and other user folders are in C:\Users, don't use them.

Example: C:\Games\<name of game>. For this guide we will be using "C:\Games\Diablo II" as the install location.

1. Make sure you have a legal purchased copy of Diablo II and Lord of Destruction as stated above.
2. Download the Diablo II and Lord of Destruction game clients from the link above.
3. Download and Install .NET 6.0 framework: https://dotnet.microsoft.com/en-us/download/dotnet/thank-you/runtime-desktop-6.0.29-windows-x86-installer
4. Download the PD2 Launcher from https://www.projectdiablo2.com
5. Install Diablo II and when prompted, change the installation directory to C:\Games – **the installation path should update to C:\Games\Diablo II – if not, create the Games or Games\Diablo II folder and try again.**
6. Install the Lord of Destruction expansion. It should automatically detect the Diablo II installation folder.

   :   **----- IMPORTANT ------**
7. Create an exception in your anti-virus for the **Diablo II** folder. **See: #How-to create an exception in Windows Security/Defender**
8. **If you had any other previous Exceptions made from other guides and troubleshooting, makes sure to update them to the folder path you've just installed to.**

   :   **----- IMPORTANT ------**
9. Install the PD2 Launcher – browse to the location you installed Diablo II (C:\Games\Diablo II in this example) if it does not find it automatically.
10. **Optional:** Set the game to run in compatibility mode. **See: #How-to run the game with different compatibility settings**
11. Run the PD2 Launcher and press Play to automatically install any updates and launch the game.

## How-to install Project Diablo 2 on Linux using Lutris

**Online installer from Lutris**
  
**PREREQUISITES:**

* Lutris installed
* Wine installed
  + Not all versions will work equally. Known working versions: wine-ge-8-26-x86\_64 (Redhat, SteamOS, Mint)

Click Install for the Wine Battle.net US version Installer for ProjectD2 on Lutris page https://lutris.net/games/project-diablo-2/

1. Select the path where you want the wine prefix to be created. The rest of the steps will run within this new folder.
2. Game files are downloaded directly from Blizzard servers, but P2P network seems to not work.
3. Install Diablo 2 & Diablo 2: LOD
   * Accept EULA
   * Enter valid key
   * OK installation destination directory default C:\Program File (x86)\Diablo II
   * Click Back and Exit installer
4. Install patch ( LODPatch\_114d.exe)
   * Click OK to install patch
   * Game will automatically launch. You can close the game normally. If you are encountering a black screen use ALT+F4 or tap ESC several times to close the game.
5. Install .net6 (click Install then once Installation was successful click Close)
   * Added environment variables to resolve an issue recognizing .net6 is installed. (July 10, 2025)
6. Install PD2Launcher.exe to location default C:\Program Files (x86)\Diablo II\ProjectD2
   * When asked to visit site select Yes if you don't already have a Project Diablo 2 account. If you accidentally select No and need to register: https://www.projectdiablo2.com/register
   * If the screen was black then disable DXVK from the game's runner configuration
7. Click Play on Project Diablo 2 in Lutris to open the PD2Launcher. When opening for the first time you may be prompted with Update dialog. Click OK on each Update dialog that appears until you reach the Project Diablo 2 menu with the button that switches from "Updating..." to "Play".
8. Clicking "Play" inside the PD2Launcher should open the modded version of the game.
   * If clicking the button changes it to "Updating" then "Play" without opening the game try closing the Launcher, change the Wine runner in the Lutris settings and try again.
9. Once the game opens, you may need to use ALT+TAB to change focus so you can minimize the PD2 launcher since it may stay over the top of the game.

**Manual Install**
  
**PREREQUISITES:**

* Blizzard Installers: **See: #How-to install Project Diablo 2**
* Lutris installed
* Wine installed
  + Not all versions will work equally. One known working version is lutris-GE-Proton7-43-x86\_64

1. Open **Lutris** and add a configuration for the game.
   1. From the **Lutris** window, click the **plus (+) icon** in top left corner and select **Add locally installed game**.
   2. Enter a name for the game such as **PD2**.
   3. Select **Wine** as the **Runner**
   4. Click the the **Game options** tab and enter or browse to a path for where you want to store the Wine prefix. You may need to create the folder you want to use.
      * The **Path** can be anything but the **recommended** setting is **/home/<user>/Games/<name from step above>** e.g. **/home/tomcik/Games/PD2/**
   5. Choose **64-bit** for the **Prefix architecture**.
   6. Click **Save**.
2. Manually run the **Diablo II** installation files in this new prefix
   1. Select the new game you created in **Lutris**
   2. Click the arrow button on the bottom of the **Lutris window**
   3. Select **Run EXE inside Wine prefix**
   4. When prompted, browse to the installer file for **Diablo II** and select it to open it
   5. Follow the installation steps as you would in Windows
      * The installation path can be the default location (C:\Program Files\Diablo II). It shouldn't cause any problems.
      * When you run the installer file for first time in the wine prefix it will be configured. **If you receive any prompts about wine-gecko and wine-mono**, choose **Yes**
3. **All of the previous steps for manually running the installation files and completing the install need to be done for each installer**
   * Diablo II
   * Diablo II: Lord of Destruction
   * PD2 Launcher
4. Configure game executable
   1. **After** completing the above steps for **all three installers**, right-click the new game you created in **Lutris** (PD2) and choose **Configure'**.
   2. Go to the **Game options tab** and click **Browse** next to the **Executable setting**
   3. Locate the **PD2Launcher.exe** file (installed in the Diablo II\ProjectD2 folder) and select it
   4. Go to the **Runner options tab** and select the desired version from the **Wine version** box
      * Additional versions can be installed from the main window while hovering your mouse over Wine in the sidebar
   5. Click **Save** in top right corner of the **Configure** window
5. Run **PD2** by double clicking on it in the **Lutris** main window or select it and click **Play** at the bottom

**COMMON ISSUES:**

1. No text in EULA window during D2/LoD installation
   * **Wine-gecko** is missing in the wine prefix. If it is missing, then during the steps to execute the launchers, **Lutris** will ask if you want install it, choose **Yes**.
2. Launcher does not start
   * Try using a different Wine version (the latest isn't always the greatest here)
3. Error 'OpenGL loader failed' after clicking play in launcher using 3dfx
   * You need to install 32bit libGL.so.1.
     + For Debian based distributions (Debian, Ubuntu, Pop!\_OS, etc) you can use the command

       :   `sudo apt install libgl1-mesa-dri:i386 libgl1:i386 libgl1-mesa-glx:i386`
     + For Arch based distributions (Arch, Manjaro, Endeavour, etc) you can use the command

       :   `sudo pacman -S libglvnd lib32-libglvnd`
     + For other distributions, you will need to Google what the equivalent commands/methods/packages are needed to install it

## How To Install Project Diablo 2 On Your Steam Deck! (Using Steam’s Proton)

Great video from Travic showing how to run Project Diablo 2 on Steam Deck, without needing a Windows PC.
  
https://www.youtube.com/watch?v=UOBXDjf6NLQ

Prerequisites

* Steam Deck on latest SteamOS (3.6+)
* Own a copy of Diablo 2 and Diablo 2 LoD (Lord of Destruction)
  + Purchase on the Blizzard Battle.net website ( https://us.shop.battle.net/en-us/family/diablo-ii#classic-game )
* Optional: USB-C hub + mouse/keyboard for Desktop Mode

1. . Switch to Desktop Mode
   1. Press the **Steam** button → Power → *Switch to Desktop*
   2. Wait for KDE to load (and plug in your hub if using one)
2. Install ProtonTricks
   1. Open Discover (blue shopping-bag icon)
   2. Search for and Install **ProtonTricks**.
3. Download Diablo 2 downloader, Diablo 2 Lord of Destruction downloader, and Project Diablo 2 Installer
   * These files from Blizzard/Battle.net are actually download apps that will be used to get the installers later in this guide
   1. Diablo 2 & Diablo 2 LOD Downloaders: https://us.support.blizzard.com/en/article/13867?flowTrackingId
   2. PD2 Installer (https://www.projectdiablo2.com/)
4. Download installers for Diablo 2 and Diablo 2 LoD using Blizzard download apps
   * Open Dolphin
   * Navigate to where you saved the Downloader\_Diablo2\_enUS.exe
     + Right-click the Downloader\_Diablo2\_enUS.exe and Click Add to Steam
   * Open Steam then the Library
   * Find Downloader\_Diablo2\_enUS.exe
     + Right-click and open Properties
       - Click Compatability
       - Click Force the use of a specific Steam Play compatibility tool
       - Select Proton 9.0-4 ( or similar ) and close
     + Click Play to run the Downloader
     + Choose a destination directory (ex: /home/deck/Downloads) and click OK
   * Navigate to where you saved the Downloader\_Diablo2\_Lord\_of\_Destruction\_enUS.exe
     + Right-click the downloader
     + Click Open with Protontricks Launcher
     + Find and click Non-Steam Shortcut for: Downloader\_Diablo2\_enUS.exe and click OK
     + Choose a destination directory (ex: /home/deck/Downloads) and click OK
     + The installers will auto-launch. Just close close the installer and downloader once they are done downloading.
5. Install Diablo 2
   * Navigate to the Downloads folder (or other folder) where you saved the Installer earlier.
   * Open D2-1.14b-Install-enUS folder
   * Right-click Installer.exe and Add to Steam
   * Open Steam then the Library
   * Find the Installer.exe you added.
     + Right-click and open Properties
       - Click Compatability
       - Click Force the use of a specific Steam Play compatibility tool
       - Select Proton 9.0-4 ( or similar ) and close
     + Click Play to run the Installer
       - Click Install Diablo II
       - Accept EULA to proceed
       - Enter a Name and valid Diablo II CD-Key then click OK
       - Choose an Installation Directory (ex: Z:\home\deck\battle.net\Games\Diablo II) and click OK
       - Once installed click the "X" to close the installer.
6. Install Diablo 2 LOD
   * Open Steam then the Library
   * Find the Installer.exe you added.
     + Right-click and open Properties
     + Shortcut
       - Target click Browse: Change to the LOD installer (Ex: /home/deck/Downloads/D2LOD-1.14b-Installer-enUS/Installer.exe)
       - Start In click Browse: change to LOD installer folder (ex:/home/deck/Downloads/D2LOD-1.14b-Installer-enUS )
     + Click Play to run the Installer
       - Click Install Diablo II - LOD
       - Accept EULA to proceed
       - Enter a Name and valid Diablo II CD-Key then click OK
       - Once installed click the "X" to close the installer.
7. Install Project Diablo 2 launcher
   * Open Steam then the Library
   * Find the Installer.exe you added.
     + Right-click and open Properties
     + Shortcut
       - Target click Browse: changed to ProjectD2Installer.exe (Ex: /home/deck/Downloads/ProjectD2Installer.exe)
       - Start In click Browse: change to folder where ProjectD2Installer.exe is (ex:/home/deck/Downloads/ )
     + Click Play to run the Installer
       - When prompted to visit the website and create an account select No. You can register later at https://projectdiablo2.com/register
       - When .Net Error appears, click No. We are going to fix this in a second.
   * Open Steam then the Library
   * Find the Installer.exe you added.
     + Right-click and Manage -> Remove non-Steam game from your library
8. Add Project Diablo 2 to Steam
   * Open Dolphin
   * Navigate to the ProjectD2 folder where you installed (ex: /home/deck/battle.net/Games/Diablo II/ProjectD2)
   * Right-click PD2Launcher.exe and Add to Steam
   * Open Steam then the Library
   * Find PD2Launcher.exe
     + Right-click and open Properties
       - Click Compatability
       - Click Force the use of a specific Steam Play compatibility tool
       - Select Proton 9.0-4 ( or similar ) and close\
       - Optional: Rename the shortcut
   * Try to play it. It is important we launch it once.
     + .net error will open again. Click No
   * Open ProtonTricks
     + Look for the Non-Steam shortcut: PD2Launcher.exe or whatever you named the shortcut to earlier. Click that and click OK
     + Select the default wineprefix and click OK
     + Select Install a Windows DLL or component and click OK
     + Checkmark dotnetdesktop6 ok click OK
       - The installer will run twice. Click installer and walk through it both times.
     + Close ProtonTricks
   * Now you should be able to click Play and play the game!

Enjoy demon-slaying on the go!

## How-to install PlugY

**If you have characters from prior seasons, make a backup of your Diablo II folder and saves before updating anything**

**Related: #Unable to enter game, generic bad file/inventory data**

1. **Read First:** https://github.com/TDLofCC/PD2-PlugY (Forked from the OG https://github.com/xkanzeon/PD2-PlugY)
2. Video installation guide: https://streamable.com/yhjhvs
3. **Optional:** Set PlugY to run in compatibility mode. **See: #How-to run the game with different compatibility settings** and also do this for the **plugy.exe** file that should be in the ProjectD2 folder. For some people, this will speed up loading times but doesn't work for everyone.
4. To change between new and old (3dfx and ddraw) graphics option:
   1. Open the Plugy.ini file in the ProjectD2 folder
   2. Locate the line starting with Params= and either add -3dfx to use 3dfx or delete it to use ddraw
   3. You can also change the shortcut for Plugy and add/remove -3dfx to the end of the Target. Don't mix this with the Plugy.ini method.

      :   Plugy Shortcut and ini settings
   * **Note: you can not mix -3dfx and -w options in your shortcut or PlugY.ini file.**
   * **As of Season 11:** If you still want to use PlugY, you MUST create a shortcut to PlugY.exe, right-click on it and go to Properties, and then in the Target field set "C:/your/path/to/PlugY.exe" -plugy -3dfx, note the new -plugy parameter.

## How-to create an exception in Windows Security/Defender

**Also See: #Security warning with PD2 Launcher**

Below are guides from Microsoft on how to create an exception. A **folder** exception for the entire **Diablo II** folder should be created to avoid certain issues.

1. :   **Windows 10:** https://support.microsoft.com/en-us/windows/add-an-exclusion-to-windows-security-811816c0-4dfd-af4a-47e4-c301afe13b26#ID0EBF=Windows\_10
   :   **Windows 11:** https://support.microsoft.com/en-us/windows/add-an-exclusion-to-windows-security-811816c0-4dfd-af4a-47e4-c301afe13b26#ID0EBF=Windows\_11
2. **If you are using a different anti-virus or firewall solution, you will need to look through the settings or find other documentation for creating any exceptions if the links below do not help.**
   * **AVG:** https://support.avg.com/SupportArticleView?l=en&urlname=avg-antivirus-scan-exclusions
   * **BitDefender:** https://www.bitdefender.com/consumer/support/answer/13427/
   * **ESET:** https://support.eset.com/en/kb2769-exclude-files-or-folders-from-scanning-in-eset-windows-home-products
   * **Kaspersky:** https://support.kaspersky.com/help/Kaspersky/Win21.5/en-US/227390.htm
   * **McAfee:** https://www.mcafee.com/support/?page=shell&shell=article-view&articleId=TS102056
     + **\*\* IMPORTANT NOTE \*\*** Some versions of McAfee will remove your exception anytime an excluded file is updated. You may need to add this exception again anytime PD2 is updated.
   * **Norton:** https://support.norton.com/sp/en/us/home/current/solutions/v3672136
   * **Sophos:** https://support.home.sophos.com/hc/en-us/articles/115005499966-Setting-Scan-Exceptions
3. Again, if possible, make sure to create the exception for the entire folder, not just one file.

## How-to run the game with different compatibility settings

1. **Open** the **ProjectD2** folder, **NOT** the base **Diablo II** folder, and locate the **Game.exe** and **Diablo II.exe** files.
2. **Right click** the file and select **Properties**.
3. Under the **Compatibility tab**, click the **Change settings for all users** button
   1. Check the box and set the **Compatibility Mode** to **Windows XP (Service Pack 3)**
   2. Check the box to **Run this program as an administrator**
   3. Click OK on both windows to save the changes
4. Repeat for the other file.

# Launcher issues

## Nothing happens when running the PD2 Launcher

As of Season 9, the PD2 Launcher uses the .NET 6.0 framework. This means the .NET 6.0 Desktop Runtime is needed for it to function. This is basically a Microsoft library (similar to DirectX for games), and can be downloaded directly from Microsoft here: https://dotnet.microsoft.com/en-us/download/dotnet/thank-you/runtime-desktop-6.0.35-windows-x86-installer

**Script Install Method**

|  |
| --- |
| Microsoft also supplies a script that can be used for installing anything .NET related here  This *may* be better in some cases, but generally has the same end effect  A simple usage of this script would be `dotnet-install.ps1 -Runtime windowsdesktop -Channel 6.0 -Architecture x86` to get the correct version for the PD2 Launcher |

## Could not find game.exe

If you press Play in the launcher and get an error message "could not find game.exe" it means the game.exe file is not in your PD2 folder. This can happen if you turn off auto-updates in launcher Options before hitting Play for the first time. Normally, Play triggers a check for updates which installs game content files including game.exe on first run.

To fix, enable auto-updates in launcher Options and hit Play. That will install game.exe and other needed files to run the game. After that, you can disable auto-updates again.

If you already ran PD2 successfully in the past, then game.exe is missing for another reason. It could be related to anti-virus / file quarantining. Check other parts of this guide for anti-virus settings.

## Problems with the PD2 Launcher

1. Reboot your computer.
2. Make sure you are using the latest version of the PD2 Launcher from projectdiablo2.com. Press Play to update and verify the version shown on the launcher is the latest
3. Make sure you are running the PD2 Launcher as an administrator
4. Make sure your anti-virus / firewall / anti-malware / ad-blocker is not blocking the launcher.
   1. You may need to manually unblock and/or create exceptions for the Launcher and the Diablo II and/or ProjectD2 folder.
   2. Look through your anti-virus (Defender or otherwise) for a detection. If it did block something you need to mark it as allowed/safe and restore the file.
   3. Make sure you have an exception created. **See: #How-to create an exception in Windows Security/Defender**
5. Uninstall the PD2 Launcher and reinstall with the latest version from projectdiablo2.com

## Security warning with PD2 Launcher

Windows Security/Defender (and other anti-virus/malware solutions) will sometimes trigger a false positive with one or more components of ProjectD2. While the team does try to submit the files to Microsoft and other companies to prevent this, they do still happen.

To prevent these from happening, you can create an exception/exclusion in your anti-virus for the entire Diablo II folder where PD2 is installed. **See: #How-to create an exception in Windows Security/Defender**

## Empty list of loot filters in launcher

1. If you've been changing filters frequently in a short period of time, you may have reached GitHub's hourly request limit. Try again later.
2. Make sure TLS 1.2 is enabled in the Windows Internet Options / Browser settings.
   * **See: https://knowledge.digicert.com/general-information/enabling-tls-1-1-and-tls-1-2-on-web-browsers**
3. See: **#Problems with the PD2 Launcher**
4. If you are unable to resolve the issue, you can manually download a filter you like from Item Filtering and place it in the ProjectD2 folder. The file must be named loot.filter or you can replace the default.filter with yours.
5. You can also create a local copy of any filter that will not be automatically updated (useful if you want to make your own edits)
   1. Create a folder in the **ProjectD2\filters\local** named whatever you want e.g. **ProjectD2\filters\local\MyFilter**
   2. Place a copy of the filter you downloaded into that folder
   3. From the Launcher, you can select **local** in the **Item Filter Profiles** and you should see and be able to select the local copies of any filters you've added
   4. **Reminder:** local filters will not automatically update when you press Play on the launcher, you will have to update them manually.

# Battle.net & other Network issues

## Failed to join game

In addition to "Failed to join game", error messages may also include "Lost Connection to Battle.net", "Your Account is Already Logged In", "Server Down", or "Please Wait".

The server "shard" you were logged into likely crashed. The realm server still has your character and stash tagged as in a game because the crashing server could not log you out. The realm will not allow the character/stash into a "second" game at the same time. Because the shared stash is used by all characters in a "mode" (HC Ladder | SC Ladder | HC Non-ladder | SC Non-ladder), any characters within the same mode **may** also experience the FTJ issue. Other "modes" may be affected as well.

You can try creating games on different game servers. If you continue to receive the same error then it is likely that the game server you were originally in crashed.

The ***only*** sure fix is to wait for the game server to complete its scheduled restart and report that you are not logged into it. There's no way to check when this is going to happen, but a general estimate can be based on the time the server said it had left when you created your game. This can range from several minutes to 4 hours.

## Unable to connect to Battle.net

1. The servers are down. Check the **#announcements** channel on Discord for any issues or maintenance updates.
2. Your antivirus and/or firewall is blocking the game.
3. You or your ISP or somewhere between your ISP and the PD2 servers are having network issues.
4. If the error message states you were banned, **do not** discuss this in any channel. Read the **#pd2-rules**.
5. Use the **#create-ticket** channel on Discord to check on your account status.

## Can’t connect to the realm, port 6112 error

1. If your account name begins with or ends with an underscore ( \_ ) this will prevent you from connecting. Either create a new account or use the **#create-ticket** channel in Discord to open a ticket about your account.
2. Your antivirus or firewall is blocking the game. **See: #How-to create an exception in Windows Security/Defender**
3. You will need to use the #create-ticket channel in Discord to open a ticket to check on your account and find out any additional information. **Mods will not discuss this in chat or DMs.**

# Other

## Offline characters missing after playing Diablo 2 Resurrected

1. Locate the D2R save game location.
   * **%USERPROFILE%\Saved Games\Diablo II Resurrected** is the default location
   * If nothing is there, the saves are either gone forever or you may have a different save location.
   * You can try searching your computer for <charname>.d2s
2. If you are able to locate them, now locate the Diablo II save location.
   * The normal location should be in the **Save** folder where you installed Diablo II, not the ProjectD2 folder and not the D2R folder.

     :   You can also look in:

     + **%USERPROFILE%\Saved Games\Diablo II**
     + **%USERPROFILE%\Documents\Saved Games\Diablo II**
     + **%USERPROFILE%\Documents\My Games\Diablo II**
     + Check the registry in **Computer\HKEY\_CURRENT\_USER\Software\Blizzard Entertainment\Diablo II** and look at the paths for **Save Path** and **NewSavePath**
     + If you are still unsure, create a new test character and look in all above locations, you should see a <charname>.d2s file and/or do a search for \*.d2s files.
3. Once you are able to locate the save files (including \_LOD\_SharedStashSave if you use PlugY) copy or move them back to the original Save folder.
4. Open up the game to see if they are restored. If D2R modified the files in any way, the characters are likely unrecoverable.
5. Make regular backups of your stuff.
6. You can set a custom save path for your characters in the **PlugY.ini** file located in the **ProjectD2** folder

## Other error solutions

If you still can't resolve the issue, please ask on Discord in the **#tech-support** channel

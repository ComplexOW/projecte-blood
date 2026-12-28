# ProjectE for Marrow (unofficial)

An unofficial port of [ProjectE](https://github.com/sinkillerj/projecte) to [Marrow](https://github.com/MarrowMC/marrow), written in Blood, for Minecraft 26.4.1. It is not made by, endorsed by or affiliated with the ProjectE authors. Please report problems with this port here, not to them.

Every item has an EMC value. Put an item in the transmutation table to learn it and turn it into EMC, then spend EMC on any item you know.

![The transmutation table](docs/transmutation.png)

## Versions

|Component|Version|
|---|---|
|This mod|0.0.1|
|Marrow|0.3.20|
|Minecraft|26.4.1, Java Edition|
|ProjectE (ported from)|1.1.0, branch `mc1.21.1`, commit [`f432b0c6`](https://github.com/sinkillerj/projecte/tree/f432b0c66837759fb0731c9144dc53176b949c5d)|
|Java|25|

The mod has its own version numbers, starting at 0.0.1. They say nothing about the version of Marrow, which is in the table above. 0.0.1 is newer than the early pre-release `v0.3.10`, which was numbered after Marrow. Other versions of Marrow and Minecraft are untested.

Testing covers Windows 11 on x86_64 in single player: the unit tests plus 26 scripted runs of the real game, one of them with the Mekanism port. macOS, Linux, dedicated servers and play with several people are untested.

## What works

- Transmutation table and tablet, with search, pages, Klein Stars and the tome
- EMC values for 1,528 items, and values worked out from the recipes of other Marrow mods
- Alchemical chest, bags, condensers, collectors, relays and matter furnaces
- Philosopher's stone, catalysts, lenses, divining rods, rings, amulets and the dark matter pedestal
- Dark and red matter tools and armor, gem armor, nova explosives and the interdiction torch
- Shots in flight fly on after the world or their chunk is loaded again, and area mining drops everything in one place
- Evertide and volcanite amulets start and stop rain, from a pedestal or with a shot above the world. A Swiftwolf shot turns rain into a thunderstorm
- A config file for tooltips, cooldowns, crafting, EMC loss and item rules
- The Harvest Goddess Band and its pedestal grow kelp, seagrass and sea pickles. They also grow seagrass in open water and coral in warm oceans.
- Repair talismans mend the held item between swings. Each talisman in a chest or bag waits a second after a repair.
- The Void Ring jumps to the block in view or 32 blocks ahead on a miss
- Name and EMC of the block you look at, unless `misc.lookingAtDisplay` is off
- World transmutations and collector fuel upgrades for the JEI and EMI ports, and filling the stone's crafting grid from JEI. The mod does not need a viewer
- Commands that change the EMC of any item or tag, which also changes everything made from it

[CHANGELOG.md](CHANGELOG.md) has the longer list. [PARITY.md](PARITY.md) compares the port with ProjectE feature by feature.

## What is missing

### Held back by Marrow

First listed for Marrow 0.3.13. Not every point was checked again with 0.3.20.

- On upgrade, Minecraft skips the old ProjectE block entities. Their blocks remain. Their contents, energy and progress are lost. Vanilla chests and shulker boxes keep item IDs, names and enchantments but lose ProjectE components. Empty machines and move valuable charged items to your inventory before upgrading.
- For unfamiliar plants, the harvest band cannot tell a failed bone meal roll from a plant that has finished growing. It leaves those plants in place.
- Gem boots do not widen the view.
- Lightning from shots and pedestals is not credited to the player who caused it.
- A nova lights as soon as fire or lava touches it. ProjectE waits for the fire to burn the block.
- Matter blocks and collectors have no special note block sounds.
- The interdiction torch cannot stand on top of a fence or wall.
- JEI shows ProjectE's own recipe kinds without a proper title, and does not list the stone, collectors and matter furnaces as workstations. EMI does both.
- EMI cannot fill the stone's crafting grid, and items cannot be dragged from it onto filter and target slots.

### Left out on purpose

- The Watch of Flowing Time does not change the time of day. That needs Marrow's `.Host` capability, which this mod does not ask for.

### Works differently

- Items dragged from JEI onto the target of a condenser, collector or Mercurial Eye only count when you carry that item. Filters take any item with EMC.
- The game and the mods in a pack number their recipes apart from each other, and JEI only sends the number. When it fits two crafting recipes, the stone's grid takes the one you have the items for.
- A recipe that the recipe book has unlocked stays there after `craftableTome` or `fullKleinStars` changes, but it no longer crafts.
- The watch and pedestals give at most 512 extra random block ticks per server tick, so plants in very large areas grow more slowly.
- An evertide pedestal or water shot also ends a clear sky set with `/weather clear`. In ProjectE that command wins.
- Stones, rings and Klein Stars do not dip in the hand when their charge or mode changes.
- `setemc`, `removeemc` and `resetemc` count at once, without `/reload`, and are saved with the world instead of in a config file. They change the plain item, not one variant of it.
- A custom value for the tome or gem armor still counts when its normal recipe is off. `resetemc` restores the value allowed by the crafting settings.
- `setemc` refuses a value above what an item costs to make, because crafting would then create EMC. A lower value also lowers other items that could be made from it for less than they sell.
- F3 + B also shows the reach of pedestals. If hitboxes were on when the game closed, the reach display is inverted until the next start.

## Import a player from ProjectE 1.1.0

Use a **copy** of the world. Keep an untouched backup of both the world and the original player files. This was tested with generated 1.21.1 data only. No real ProjectE world was tested.

1. Before upgrading, copy `playerdata/<uuid>.dat` from the old save to `config/projecte-blood/old_players/<uuid>.dat` in the new server or game folder. Use the original file for the same account. The command checks its UUID. It cannot read the player inside `level.dat`.
2. Join with that account. Leave items in their original slots. Close ProjectE menus and empty the destination bags and transmutation table.
3. An operator with permission level 2 runs `/projecte importold <player>` while the player is online. Check the report and remove the copied file. The import runs once per account per world.

In the fixture, the inventory kept 17 dark matter, Efficiency V and a custom name. ProjectE state was gone from inventory and ender chest items. The command restored state on nine carried items. It leaves ender chests alone.

The command adds the saved EMC balance and plain item knowledge. It restores table slots and bag contents. It restores supported state on carried ProjectE items only when slot, ID and count match and the item has no ProjectE state. It never gives a second copy of an inventory stack. Unsupported items and components can be skipped. Files over 1 MiB or over 2 MiB unpacked are rejected.

## Build

You need:

- [Marrow 0.3.20](https://github.com/MarrowMC/marrow/releases/tag/v0.3.20), with the `marrow` command on your path
- [Blood 0.0.25](https://github.com/anomalyco/blood)
- JDK 25

```sh
git clone https://github.com/ComplexOW/projecte-blood.git
cd projecte-blood
marrow sdk install
marrow check . --blood
marrow test .
marrow fuse --compile . -o dist/projecte-blood.clot
```

The import uses Marrow's `.Files` permission to read this mod's config folder. Normal builds and installs need no extra flag. With `--sandbox`, pass both `--allow-files` and `--allow-input-write` to check or fuse.

`marrow sdk install` is only needed once. The `.clot` file holds native code, so build it on the system you will play on.

[tests/e2e](tests/e2e/README.md) explains how to run the scripted game tests. [tools/emcgen](tools/emcgen/README.md) explains how the EMC values are made.

## Install

1. In Prism Launcher, create an instance with Minecraft 26.4.1 and no mod loader.
2. Close the game and back up any worlds you care about.
3. Attach Marrow and the mod to the instance:

```sh
marrow install --prism <instance folder> --mc 26.4.1 --clot dist/projecte-blood.clot
```

The instance loads the `.clot` file from where you built it, so keep the file there or run the command again after moving it.

## Controls

|Key|Action|
|---|---|
|V|Charge the held item, or lower the charge while sneaking|
|G|Change the mode|
|C|Extra function|
|R|Fire a projectile|
|K|Open the transmutation tablet|
|X|Toggle the gem boots|
|Shift + X|Toggle the gem helmet|

You can change them in the game's controls menu.

## Settings

The settings are in `config/projecte-blood.bcfg` in the game folder, or in the server folder on a dedicated server. The game writes the file with every default the first time you open a world. Names, defaults and limits are those of ProjectE.

Open it in a text editor, save it, then run `/marrow config reload` or restart the game.

- `pulsatingOverlay` and everything under `tooltips` belong to each player. No server changes them.
- Everything else is decided by the server. A client that joins sees the server's values, and its own file has no effect there.
- A number outside its limits moves to the nearest limit. Anything that is not a value counts as the default.
- The Tome of Knowledge can only be crafted when `crafting.craftableTome` is `true`, as in ProjectE.
- Cooldowns are in ticks, 20 per second. `-1` turns the action off.

## Commands

These need permission level 2.

- `/projecte emc add|remove|set|test <player> <value>` and `/projecte emc get <player>`
- `/projecte knowledge learn|unlearn|test <player> <item>` and `/projecte knowledge clear <player>`
- `/projecte showbag <color> <player>`. For players who are away, give their name or UUID to look at a copy of their bag. Names work once the player has joined with this version.
- `/projecte setemc <value> [item|#tag]`, `/projecte removeemc [item|#tag]` and `/projecte resetemc [item|#tag]`. Without an item they use the one in your hand.

This one works for everyone when typed in chat:

- `/projecte dumpmissingemc [true|false]` writes the items without EMC to your game log. `true` skips the ones that are meant to have none.

## Contributing

Changes go through pull requests. [CONTRIBUTING.md](CONTRIBUTING.md) explains the steps, titles, labels and review.

## Credits

The design, textures, sounds, translations and data come from ProjectE. All credit for them belongs to its team:

- SinKillerJ, project lead
- pupnewfster, new version ports
- MaPePeR, EMC mapper
- MozeIntel, original lead developer
- Kolatra, williewillus and Lilylicious, former team members
- x3n0ph0b3, creator of Equivalent Exchange 2, who allowed the use of its assets
- MidnightLightning, GUI textures
- Magic Banana, former texture artist

If you enjoy the mod, consider supporting the [original project](https://github.com/sinkillerj/projecte#support-development).

## License

MIT, the same as ProjectE. See [LICENSE](LICENSE) for this port, [LICENSE-UPSTREAM](LICENSE-UPSTREAM) for ProjectE and [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md) for what was used.

Minecraft is a trademark of Mojang Synergies AB. This project is not an official Minecraft product and is not approved by or associated with Mojang or Microsoft.

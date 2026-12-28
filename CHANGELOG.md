# Changelog

## Unreleased

- Needs Marrow 0.3.20 or a later 0.3 version. Building needs Blood 0.0.25.
- The evertide and volcanite amulets fill tanks of other mods with a whole bucket. They gave 1/81 of a bucket before.
- Evertide and volcanite amulets change the weather, on a pedestal and with shots that leave the top of the world. `cooldown.pedestal.evertide` and `cooldown.pedestal.volcanite` now have an effect. -1 turns the pedestal off.
- Swiftwolf and arcana lightning shots above the world turn rain into a thunderstorm. Without rain they fly on.
- The amulets also fill tanks that are registered without sides. Those took nothing before.
- Matter furnaces and the black hole band on a pedestal trade items with blocks of other mods that are registered without sides.
- Note blocks sound like a bass drum on matter blocks, fuel blocks and machines, and like a pling on collectors.
- The reach of pedestals follows the hitbox setting (F3 + B). It was inverted when hitboxes were on while the game closed.
- Gem boots no longer widen the view because of their speed. This follows the FOV Effects option, as in ProjectE.
- The interdiction torch stands on fences and walls, falls off a wall that is removed, and has blue flames.

## 0.0.1 (2026-12-26)

First public release, for Minecraft 26.4.1 and Marrow 0.3.13. The mod now has its own version numbers, so 0.0.1 is newer than the 0.3.10 pre-release below. The changes are since that pre-release.

- Needs Marrow 0.3.13 or a later 0.3 version.
- Packed files now carry the blocks and items, so the Marrow registry can build the mod.
- Custom EMC for the tome and gem armor now works when their normal recipes are off. Recipes that use them follow the new values.
- Operators can import a copied ProjectE 1.1.0 player file once with `/projecte importold <player>`. Tested with generated data only.
- The harvest band and pedestal grow water plants, seed open water and keep water when harvesting. Cane, cactus and wart use vanilla random ticks.
- The void ring lands at the target block coordinates.
- Shots in flight fly on after the world or their chunk is loaded again. They keep their owner, kind, charge and speed.
- Shots wait at the edge of the running chunks instead of flying on unseen, and also hit boats, minecarts, end crystals and item frames.
- Catalysts, the Mercurial Eye, hammers, shovels, axes, shears, vein mining and pickaxe modes drop everything in one place, merged into stacks. Tree felling and leaf clearing drop at the player instead of filling the inventory.
- Shulker boxes broken by a catalyst keep their contents.
- Config file `config/projecte-blood.bcfg` with ProjectE's names, defaults and limits. It covers tooltips, cooldowns, covalence loss, the watch, tools and rings.
- The Tome of Knowledge can only be crafted with `craftableTome` on, as in ProjectE. `fullKleinStars` makes gem armor and the tome need full stars.
- Enchantments add no EMC unless `processors.Enchantment-Processor.enabled` is on, as in ProjectE.
- `/projecte setemc`, `removeemc` and `resetemc` change the EMC of an item or tag at once, together with everything made from it. Values that would create EMC are refused.
- `/projecte dumpmissingemc` lists the items without EMC in the log.
- `/projecte showbag` shows the saved bags of players who are away.
- Clients use the item values of the server.
- Repair talismans mend the main hand between swings, skip unbreakable items and keep separate timers in chests and bags.
- Shows the name and EMC of the block you look at. `misc.lookingAtDisplay` turns it off.
- World transmutations and collector fuel upgrades show in the JEI and EMI ports.
- JEI can fill the crafting grid of the philosopher's stone, and items can be dragged from its list onto filters and targets.

## 0.3.10 pre-release (2026-12-26)

First version of the port, for Minecraft 26.4.1 and Marrow 0.3.10. This pre-release was numbered after Marrow.

- Transmutation table and tablet: learn items, turn them into EMC and back, search, pages, Klein stars and the tome.
- EMC values for 1,528 items, and values worked out for recipes that other mods add.
- Alchemical chest, condensers, collectors, relays, matter furnaces, alchemical bags and the Gem of Eternal Density.
- Philosopher's stone, catalysts, lenses, divining rods, mercurial eye, rings, amulets and the dark matter pedestal.
- Dark and red matter tools and armor, gem armor, nova explosives and the interdiction torch.
- `/projecte emc`, `/projecte knowledge` and `/projecte showbag`.
- Rings, stones, the watch and the gem show when they are on, and Arcana and Swiftwolf show their mode.
- Slots light up under the pointer in every ProjectE screen.
- Number keys, drop, offhand swap, middle click and dragging work in every ProjectE screen and follow your key bindings.
- Charge bars on the stone, lenses, catalyst, eye, zero ring and watch, and an EMC bar on Klein Stars.
- Tooltips show modes, item state, collector and relay numbers, keys and, with shift, whether you learned the item.
- The watch and the pedestal speed up furnaces, spawners and plants. Amulets and gem armor walk on water and lava.
- Rings and the Repair Talisman also work inside alchemical chests and bags.
- Matter shears work on animals, explosions drop everything in one place, and the matter furnaces accept fuels of other mods.
- Chest lids open and close, shots have their own look, and F3 + B shows how far a pedestal reaches.
- The recipe book shows the philosopher's stone, Klein Star, gem armor and ring recipes.
- Aiming the philosopher's stone at a block shows what it would become.

[PARITY.md](PARITY.md) lists what is missing or different.

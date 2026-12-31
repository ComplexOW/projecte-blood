# ProjectE parity

Unofficial port of ProjectE 1.1.0 at f432b0c6. Minecraft 26.4.1 and Marrow 0.3.20.
Status covers each named surface. Registration and data can be done while live behavior is still todo.
`tests/e2e` holds the in-game checks. A row not named there has unit tests at most.

## Original ProjectE saves

Only generated 1.21.1 fixtures were tested. No real old world was tested. See [the upgrade check](tests/oldworld/README.md).

|Surface|Status|Evidence|
|---|---|---|
|Player attachments|done|Level 2 import of a matching player file. The game imported two known items, 987,654,321 EMC and two bag stacks. A second import was refused. Unit tests cover table slots, occupied bags, wrong accounts, overflow and malformed files.|
|Carried items|partial|The game kept 17 dark matter and Efficiency V but dropped ProjectE state. The import restored state on nine matching stacks. Ender chests are outside its scope. Tests cover charge, modes, toggles, stored XP and EMC, eye slots, gem filters and consumed items. Cooldowns, fractional EMC and knowledge with components are skipped.|
|Vanilla chest and shulker contents|blocked|The game kept IDs, Efficiency V and a custom name. It discarded original ProjectE components before a mod could read them. The player file cannot restore containers in chunks.|
|Alchemical chest, MK1 condenser, collector and relay, dark matter furnace and pedestal|blocked|The blocks remained. Minecraft logged unknown block entity types and skipped all six records. Marrow 0.3.20 gives the mod no old records to convert. Its snapshots of saved chunks hold blocks, biomes and light only.|

## Blocks

All 22 block definitions and models are registered, plus three hidden ones that only draw open chests. Stone sound, solid rendering, no water, no signal and no random ticks unless listed.
Pickaxe required except torches and explosives. Tier 0 accepts any pickaxe. Horizontal facing opposes the player.
Full cubes use the same outline and collision. Chests occupy (1,0,1) to (15,14,15). The table projects four pixels from the clicked face.
The pedestal has three boxes for base, column and cap. Torches are vanilla torch blocks with blue flames.
Only the Nova pair ignites from lava. Comparator values and block entity logic still need runtime tests.

|ID|Hardness / blast|Light|Tier|State|Sound|Shape and signals|Definition|
|---|---|---|---|---|---|---|---|
|transmutation_table|10 / 30|0|0|facing (6), waterlogged|Stone|slab|done|
|alchemical_coal_block|0.5 / 1.5|0|0|-|Stone|cube|done|
|mobius_fuel_block|0.5 / 1.5|0|0|-|Stone|cube|done|
|aeternalis_fuel_block|0.5 / 1.5|0|0|-|Stone|cube|done|
|dark_matter_block|1000000 / 3000000|14|5|-|Stone|cube|done|
|red_matter_block|2000000 / 6000000|14|6|-|Stone|cube|done|
|alchemical_chest|10 / 3600000|0|0|facing, waterlogged|Stone|chest, comparator|done|
|condenser_mk1|10 / 3600000|0|0|facing, waterlogged|Stone|chest, comparator|done|
|condenser_mk2|10 / 3600000|0|0|facing, waterlogged|Stone|chest, comparator|done|
|collector_mk1|0.3 / 0.9|7|0|facing|Glass|cube, comparator|done|
|collector_mk2|0.3 / 0.9|11|0|facing|Glass|cube, comparator|done|
|collector_mk3|0.3 / 0.9|15|0|facing|Glass|cube, comparator|done|
|relay_mk1|10 / 30|7|0|facing|Stone|cube, comparator|done|
|relay_mk2|10 / 30|11|0|facing|Stone|cube, comparator|done|
|relay_mk3|10 / 30|15|0|facing|Stone|cube, comparator|done|
|dm_pedestal|1000000 / 3000000|12|5|waterlogged|Stone|pedestal, comparator|done|
|dm_furnace|1000000 / 3000000|14|5|facing, lit|Stone|cube, comparator|done|
|rm_furnace|2000000 / 6000000|14|6|facing, lit|Stone|cube, comparator|done|
|interdiction_torch|0 / 0|14|-|-|Stone|torch|done|
|nova_catalyst|0 / 0|0|-|unstable|Grass|cube|done|
|nova_cataclysm|0 / 0|0|-|unstable|Grass|cube|done|
|wall_interdiction_torch|0 / 0|14|-|facing|Stone|torch|done|

## Items and creative tab

Six more hidden items only give projectiles their look. The 107 rows give the upstream order of unique IDs, including 21 block items. The wall torch shares the standing item.
Tab `projecte:projecte` uses `misc.projecte.mod_name` and the philosopher's stone icon.
All have zero durability, enchantability, food and compost values. USE_FLAGS means ITEM_USE_ON_HOOK and ITEM_CONSUME_USE_CLIENT.
Attack includes the player's base point. Speed is an attribute delta. Tool tiers 5 and 6 represent dark and red matter. Both register as 5, the highest tier in Marrow.
Stone, both amulets, Zero and Arcana come back from crafting as the same stack with every component. `craft_eval.blood` does this, because the host cannot resolve an item that names itself as `craft_remainder`.

|ID|Stack|Rarity|Flags|Stats|Definition|
|---|---|---|---|---|---|
|philosophers_stone|1|common|USE_FLAGS|-|done|
|repair_talisman|1|common|-|-|done|
|tome|1|epic|-|-|done|
|transmutation_tablet|1|common|USE_FLAGS, FIREPROOF|-|done|
|transmutation_table|64|common|-|-|done|
|low_covalence_dust|64|common|-|-|done|
|medium_covalence_dust|64|common|-|-|done|
|high_covalence_dust|64|common|-|-|done|
|alchemical_coal|64|common|-|6400 fuel ticks|done|
|mobius_fuel|64|common|-|25600 fuel ticks|done|
|aeternalis_fuel|64|rare|-|102400 fuel ticks|done|
|dark_matter|64|common|FIREPROOF|-|done|
|red_matter|64|common|FIREPROOF|-|done|
|alchemical_coal_block|64|common|-|57600 fuel ticks|done|
|mobius_fuel_block|64|common|-|230400 fuel ticks|done|
|aeternalis_fuel_block|64|common|-|921600 fuel ticks|done|
|dark_matter_block|64|common|FIREPROOF|-|done|
|red_matter_block|64|common|FIREPROOF|-|done|
|klein_star_ein|1|common|-|-|done|
|klein_star_zwei|1|common|-|-|done|
|klein_star_drei|1|common|-|-|done|
|klein_star_vier|1|common|-|-|done|
|klein_star_sphere|1|common|-|-|done|
|klein_star_omega|1|epic|-|-|done|
|dm_pick|1|common|USE_FLAGS, FIREPROOF|attack 8, speed -2.8, mining 14|done|
|dm_axe|1|common|USE_FLAGS, FIREPROOF|attack 9, speed -3, mining 14|done|
|dm_shovel|1|common|USE_FLAGS, FIREPROOF|attack 6, speed -3, mining 14|done|
|dm_hoe|1|common|USE_FLAGS, FIREPROOF|attack 1, speed +0, mining 14|done|
|dm_shears|1|common|USE_FLAGS, FIREPROOF|attack 1, speed +0, mining 14|done|
|dm_hammer|1|common|USE_FLAGS, FIREPROOF|attack 14, speed -3, mining 14|done|
|dm_sword|1|common|USE_FLAGS, FIREPROOF|attack 13, speed -2.4, mining 14|done|
|rm_pick|1|common|USE_FLAGS, FIREPROOF|attack 9, speed -2.8, mining 16|done|
|rm_axe|1|common|USE_FLAGS, FIREPROOF|attack 10, speed -3, mining 16|done|
|rm_shovel|1|common|USE_FLAGS, FIREPROOF|attack 7, speed -3, mining 16|done|
|rm_hoe|1|common|USE_FLAGS, FIREPROOF|attack 1, speed +1, mining 16|done|
|rm_shears|1|common|USE_FLAGS, FIREPROOF|attack 1, speed +0, mining 16|done|
|rm_hammer|1|common|USE_FLAGS, FIREPROOF|attack 15, speed -3, mining 16|done|
|rm_morning_star|1|common|USE_FLAGS, FIREPROOF|attack 21, speed -3, mining 16|done|
|rm_sword|1|common|USE_FLAGS, FIREPROOF|attack 17, speed -2.4, mining 16|done|
|rm_katar|1|common|USE_FLAGS, FIREPROOF|attack 24, speed -2.4, mining 16|done|
|dm_helmet|1|common|FIREPROOF|armor 3, toughness 2, knockback 0.1|done|
|dm_chestplate|1|common|FIREPROOF|armor 8, toughness 2, knockback 0.1|done|
|dm_leggings|1|common|FIREPROOF|armor 6, toughness 2, knockback 0.1|done|
|dm_boots|1|common|FIREPROOF|armor 3, toughness 2, knockback 0.1|done|
|rm_helmet|1|common|FIREPROOF|armor 3, toughness 2, knockback 0.2|done|
|rm_chestplate|1|common|FIREPROOF|armor 8, toughness 2, knockback 0.2|done|
|rm_leggings|1|common|FIREPROOF|armor 6, toughness 2, knockback 0.2|done|
|rm_boots|1|common|FIREPROOF|armor 3, toughness 2, knockback 0.2|done|
|gem_helmet|1|common|FIREPROOF|armor 3, toughness 2, knockback 0.25|done|
|gem_chestplate|1|common|FIREPROOF|armor 8, toughness 2, knockback 0.25|done|
|gem_leggings|1|common|FIREPROOF|armor 6, toughness 2, knockback 0.25|done|
|gem_boots|1|common|FIREPROOF|armor 3, toughness 2, knockback 0.25|done|
|destruction_catalyst|1|common|USE_FLAGS|-|done|
|hyperkinetic_lens|1|common|USE_FLAGS, FIREPROOF|-|done|
|catalytic_lens|1|common|USE_FLAGS, FIREPROOF|-|done|
|iron_band|64|common|-|-|done|
|black_hole_band|1|common|USE_FLAGS, FIREPROOF|-|done|
|archangel_smite|1|common|USE_FLAGS, FIREPROOF|-|done|
|harvest_goddess_band|1|common|USE_FLAGS, FIREPROOF|-|done|
|ignition_ring|1|common|USE_FLAGS, FIREPROOF|-|done|
|zero_ring|1|common|USE_FLAGS, FIREPROOF|-|done|
|swiftwolf_rending_gale|1|common|USE_FLAGS, FIREPROOF|-|done|
|watch_of_flowing_time|1|common|USE_FLAGS, FIREPROOF|-|done|
|evertide_amulet|1|common|USE_FLAGS, FIREPROOF|-|done|
|volcanite_amulet|1|common|USE_FLAGS, FIREPROOF|-|done|
|gem_of_eternal_density|1|common|USE_FLAGS, FIREPROOF|-|done|
|mercurial_eye|1|common|USE_FLAGS, FIREPROOF|-|done|
|void_ring|1|common|USE_FLAGS, FIREPROOF|-|done|
|arcana_ring|1|rare|USE_FLAGS, FIREPROOF|-|done|
|body_stone|1|common|USE_FLAGS, FIREPROOF|-|done|
|soul_stone|1|common|USE_FLAGS, FIREPROOF|-|done|
|mind_stone|1|common|USE_FLAGS, FIREPROOF|-|done|
|life_stone|1|common|USE_FLAGS, FIREPROOF|-|done|
|divining_rod_1|1|common|USE_FLAGS|-|done|
|divining_rod_2|1|common|USE_FLAGS|-|done|
|divining_rod_3|1|common|USE_FLAGS|-|done|
|white_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|orange_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|magenta_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|light_blue_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|yellow_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|lime_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|pink_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|gray_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|light_gray_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|cyan_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|purple_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|blue_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|brown_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|green_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|red_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|black_alchemical_bag|1|common|USE_FLAGS, NO_CONTAINER_NEST|-|done|
|alchemical_chest|64|common|-|-|done|
|condenser_mk1|64|common|-|-|done|
|condenser_mk2|64|common|FIREPROOF|-|done|
|collector_mk1|64|common|-|-|done|
|collector_mk2|64|common|-|-|done|
|collector_mk3|64|common|-|-|done|
|relay_mk1|64|common|-|-|done|
|relay_mk2|64|common|-|-|done|
|relay_mk3|64|common|-|-|done|
|dm_pedestal|64|common|FIREPROOF|-|done|
|dm_furnace|64|common|FIREPROOF|-|done|
|rm_furnace|64|common|FIREPROOF|-|done|
|interdiction_torch|64|common|-|-|done|
|nova_catalyst|64|common|-|-|done|
|nova_cataclysm|64|common|-|-|done|

## Recipes and data

|Surface|Status|
|---|---|
|84 shaped, 31 shapeless and 41 server-evaluated recipes, all 156 upstream files|done|
|Catalysts return with their components, buckets come back empty, each craft pays one item per slot|done|
|Klein star upgrades add up stored EMC and cap it at the new star, as upstream|done|
|Covalence repair keeps enchantments and names|done|
|Philosopher's stone smelting of seven items, vanilla and pack furnace recipes|done|
|Recipe book entry and ghost placement for the catalyst and star recipes that upstream lists there. The book shows shapeless ones as a fixed pattern, but any order still works|done|
|Six full_star alternatives for gem armor and tome, used when `fullKleinStars` is on. The recipe book draws the star without its charge|done|
|`craftableTome` and `fullKleinStars` decide which recipes work, and the tome and gem armor lose their EMC as upstream. Marrow loads recipe files without conditions, so the server refuses the recipe and the book does not unlock it. A recipe that is already unlocked stays in the book after a change|done|
|Phantom conversions from pe_custom_conversions defaults and metals, built into the generated EMC table|done|
|All 363 world transmutations for colors, defaults, oxidization and wood|done|
|31 ProjectE, 42 vanilla and 30 conventional tag files. Optional external memberships and 314 SDK common tags|done|
|21 loot tables, player_attack damage type and four vanilla damage tags. Each loot table and advancement was compared with upstream|done|
|All 173 advancements. The 12 for gem armor and the tome also wait for the settings through the criterion `projecte:recipe_works`|done|
|World transmutations and collector fuel upgrades as recipe data, which JEI and EMI read. Recipes checked by the server show up through their pattern|done|
|EMI: both categories with title, icon, stone, collectors and matter furnaces as workstations, the EMC cost of upgrades, search aliases and default recipes|done|
|Recipe transfer from JEI into the stone's crafting grid. The server looks up the recipe and moves the player's own items, all or nothing|done|
|Items dragged from JEI's list onto filter and target slots. A target needs the item in the inventory|done|
|JEI: titles, icons, workstations, search aliases, click areas and the EMC cost for ProjectE's categories|blocked:JEI for Marrow has no interface for other mods, and compiled recipes carry no names|
|EMI: recipe transfer and dragging into ProjectE's screens|blocked:EMI for Marrow only transfers into its own list of screens and shares no dragged item|
|No upstream worldgen, dimensions, professions, trades, fluids, registered effects or enchantments|done|

### EMC rounding

ProjectE keeps fractions below one EMC and truncates larger results at each conversion. Nine iron nuggets at 28 EMC cost 252 EMC. Crafting them into a fixed 256 EMC ingot gains 4 EMC. Nine gold nuggets at 227 EMC gain 5 EMC the same way. The base table preserves these upstream values. See [EMC generation](tools/emcgen/README.md) for the unvalued items.

### Custom EMC

The mod carries the conversions behind the base table (`emc_graph.blood`) and solves them again when a value is set by command. Without custom values the result equals the base table. ProjectE's own gaps stay as they are: andesite, its slabs, stairs and walls, and name tags sell for more than one of their recipes costs. A custom value that makes such a recipe cheaper lowers the item. Rounding differences as described above remain.

Recipes of other mods are added after that. If one of them makes an item for less than its value because of a custom value, the command is refused. If a pack update causes that later, the custom values are kept but not used until one is changed, and the log names the item.

## Screens and live behavior

|Surface|Status|
|---|---|
|Transmutation table and tablet, knowledge, learn and forget, burn, fuel, target, balance, search, paging, locks and shift clicks|done|
|Alchemical chest: contents, viewers, quick moves, hoppers, comparator, save and drops|done|
|Alchemical chest and carried bags run active gems, Black Hole Bands and Void Rings and the Repair Talisman inside them. Bags with an active band take picked up items first|done|
|16 bag colors, stored per player and color, opened from either hand|done|
|Two condensers: template, input and output, EMC bar, hoppers, comparator, save and drops|done|
|Three collectors and three relays: light, fuel, stars, target, EMC sharing, bonus, sided hoppers, comparator, save and drops|done|
|Two matter furnaces: fuel, stars, grids, progress, ore doubling, experience, sided hoppers, inventories above and below, comparator, save and drops|done|
|Fuels of other mods in matter furnaces|done|
|Eternal Density: filter, whitelist and blacklist, five targets, switch, drops and tooltip|done|
|Mercurial Eye: target and Klein slot, four modes, charge, undo of cost on refused blocks|done, gaps below|
|Dark matter pedestal: 16 item effects, hand and redstone switching, comparator, hoppers, drops, save, floating item and tooltips|done, gaps below|
|Matter tools: charge speed, modes, area mining, tree felling, vein mining, tilling, flattening, stripping and area attack|done|
|Dark matter, red matter and gem armor: damage reduction, set behavior and gem abilities|done, gaps below|
|Nova catalyst and cataclysm: ignition by hand, power, dispenser and fire charge, chaining and explosion|done, gaps below|
|Interdiction torch: repulsion, wall and floor placement|done|
|Philosopher's stone: area transmutation, three shapes, charge, outline, mob randomizer, portable crafting grid and stone smelting|done|
|Destruction and hyperkinetic catalysts, lenses, divining rods and their shots|done, gaps below|
|Rings, amulets, life, body, soul and mind stones, watch, talisman and arcana ring|done, gaps below|
|Matter tool charge bars and modes|done|
|Charge and Klein Star bars, tooltips for modes, state, stats, keys, EMC, stored EMC and (with shift) learned items|done|
|Exact EMC when pointing at a shortened number in the table and condensers|done|
|Number keys, drop, offhand swap, middle click and drags in ProjectE screens. They follow the player's key bindings. Marrow's slot widget only reports clicks, so the mod reads the keys itself|done|
|Icon of what the philosopher's stone would make, in the corner of the screen|done|
|Holding the drop key keeps throwing in ProjectE screens, at the rate the system repeats keys|done|
|Looking-at display: name and EMC at the top of the screen, below boss bars. Marrow has no shared display like Jade, and The One Probe for Marrow takes no lines from other mods|done|
|Client rebinding, conflicts, held keys, press dispatch and authoritative cost checks|todo|
|Vanilla tab placements and additional Arcana mode stacks|todo|

The 15 upstream menus are grouped above. The two matter furnaces, six energy machines, two condensers, chest, bag, table, Eye and Density each have a separate menu.
Stored EMC has a component implementation. The mod keeps the same values as upstream for charge, mode, active, stored experience, eye inventory and gem data. They use the encoding of this mod. `/projecte importold` converts the upstream form for carried items, tested with generated data only.

## Controls, audio and entities

|Binding (in game)|Default|Registration|
|---|---|---|
|boots_toggle|X|done|
|helmet_toggle|Shift+X|done|
|charge|V|done|
|extra_function|C|done|
|fire_projectile|R|done|
|mode|G|done|
|transmutation_tablet|K|done|

|Event|Sound|Subtitle|Registration|
|---|---|---|---|
|charge|projecte:item/pecharge|sound_event.projecte.charge|done|
|destruct|projecte:item/pedestruct|sound_event.projecte.destruct|done|
|heal|projecte:item/peheal|sound_event.projecte.heal|done|
|power|projecte:item/pepower|sound_event.projecte.power|done|
|transmute|projecte:item/petransmute|sound_event.projecte.transmute|done|
|uncharge|projecte:item/peuncharge|sound_event.projecte.uncharge|done|
|watermagic|projecte:item/pewatermagic|sound_event.projecte.watermagic|done|
|windmagic|projecte:item/pewindmagic|sound_event.projecte.windmagic|done|

All 15 upstream Ogg files are included. Eight have events. Default volume and pitch are 1.

|Non-living entity|Size|Physics|Registration|
|---|---|---|---|
|fire_projectile|0.5 cube|no gravity|done|
|homing_arrow|0.5 cube|gravity|done|
|lava_projectile|0.5 cube|no gravity|done|
|lens_projectile|0.5 cube|no gravity|done|
|mob_randomizer|0.5 cube|no gravity|done|
|nova_primed|0.98 cube|gravity|done|
|swrg_projectile|0.5 cube|no gravity|done|
|water_projectile|0.5 cube|no gravity|done|

Marrow 0.3.7 crashed on a second plain entity type. 0.3.10 gives each type its own renderer provider, so own shot entities are possible.
A lit Nova uses the vanilla primed TNT entity with its own fuse, power and block. It saves and reloads with the world.
Seven projectiles use the thrown item base. Six of them carry a hidden item with the upstream texture.
Homing arrows are done with vanilla arrows that the mod steers. Exact lighting is todo.

## Commands and networking

|Command under /projecte|Status|
|---|---|
|setemc value, removeemc and resetemc with held item, item or tag, level 2. Custom values survive disabled tome and gem armor recipes. Values apply at once, where upstream waits for /reload, and are saved with the world instead of in custom_emc.json. Held items change the plain item, because this port has no values per component. A value above the cost of a recipe is refused, where upstream allows it and logs an exploit|done, differs|
|showbag color with an online target or the UUID of a saved player, level 2. Saved bags are a copy nobody can change, as upstream. Names of absent players work too|done|
|emc add, remove, set, test and get with player and value, level 2|done|
|knowledge learn, unlearn, test and clear with one player and item, level 2|done|
|Client dumpmissingemc with optional skip_expected. It lists plain items, not potions and other variants by component. Tab completion shows it to operators only, because Marrow registers one command root per name|done, differs|
|Permission denials, invalid player, amount, item, tag, bag and knowledge errors. The text is English in every language|done|

Three client requests and thirteen server messages. Validate menu owner, session, slot bounds, stack identity, counts, funds and permissions on the server.
Test stale windows, replay, malicious lengths, overflow, disconnect and save recovery. Sync on join, open and change. Bounds and conservation tests are todo.

Rows marked replaced are not ported as they are. The mod has its own messages in `protocol.blood` instead, or works the value out on each side.

|Direction|Upstream payload|Status|
|---|---|---|
|S2C|`SyncAllBagDataPKT(AlchemicalBagAttachment data)`|done, only the open bag is sent|
|S2C|`SyncBagsDataPKT(Map<DyeColor, ItemStackHandler> handlers)`|done, only the open bag is sent|
|S2C|`SyncOffhandPkt(short windowId, ItemStack stack)`|replaced|
|S2C|`UpdateCondenserLockPKT(short windowId, @Nullable ItemInfo lockInfo)`|done, as a menu slot|
|S2C|`UpdateWindowLongPKT(short windowId, short propId, long propVal)`|replaced|
|S2C|`KnowledgeSyncChangePKT(ItemInfo change, boolean learned)`|replaced|
|S2C|`KnowledgeSyncEmcPKT(BigInteger emc)`|replaced|
|S2C|`KnowledgeSyncInputsAndLocksPKT(Int2ObjectMap<ItemStack> stacksToSync, TargetUpdateType updateTargets)`|replaced|
|S2C|`KnowledgeSyncPKT(KnowledgeAttachment data)`|replaced|
|S2C|`NovaExplosionSyncPKT(Vec3 explosionCenter, float explosionRadius, Holder<SoundEvent> explosionSound, List<BlockPos> positions)`|replaced|
|S2C|`SyncEmcPKT(Object2LongMap<ItemInfo> data)`|done, in parts of at most 3,000 items|
|S2C|`SyncFuelMapperPKT(HolderSet<Item> items)`|replaced|
|S2C|`SyncWorldTransmutations(Reference2ObjectMap<Block, SequencedSet<IWorldTransmutation>> transmutations)`|replaced|
|C2S|`KeyPressPKT(PEKeybind key)`|replaced|
|C2S|`SearchUpdatePKT(int slot, ItemStack itemStack)`|replaced|
|C2S|`UpdateGemModePKT(InteractionHand hand, boolean mode)`|done|

## Config

Defaults and inclusive limits follow the upstream config builders. All settings share `config/projecte-blood.bcfg`. Limits are applied when a value is read, and `/marrow config reload` loads an edited file. There is no config screen.
Boolean entries show only a default. Cooldowns are integer ticks with -1 disabling the action.

|Scope|Key|Default and bounds|Status|
|---|---|---|---|
|Client|pulsatingOverlay|false|done, the outline fades instead of a filled overlay|
|Client|emc|true|done|
|Client|shift_emc|false|done|
|Client|shift_learned|true|done|
|Client|pedestal|true|done|
|Client|statToolTips|true|done|
|Client|tag|false|done|
|Common|debugLogging|false|not applicable, this port writes no debug messages|
|Common|craftableTome|false|done|
|Common|fullKleinStars|false|done|
|Mapping|dumpToFile|false|not applicable, a mod may not write files without the `.Files` capability|
|Mapping|usePregenerated|false|not applicable, the values of vanilla and ProjectE items always ship with the mod|
|Mapping|logFoundExploits|true|not applicable, exploits in pack recipes are blocked without a log line|
|Mapping|mapper.enabled|mapper.isAvailable()|not applicable, the mappers ran when the shipped values were built|
|Mapping|processors.Damage-Processor.enabled|true|done|
|Mapping|processors.Enchantment-Processor.enabled|false|done|
|Mapping|processors.Enchantment-Processor.enchantment_emc_bonus|5000, 0, 9223372036854775807|done, the limit here is 2147483647|
|Mapping|processors.Stored-EMC-Processor.enabled|true|done|
|Mapping|other processors|processor.isAvailable()|not applicable, this port does not value those components|
|Mapping|processor.persistent|processor.usePersistentComponents()|not applicable, knowledge holds plain items without components|
|Server.cooldown.pedestal|archangel|40, -1, 2147483647|done|
|Server.cooldown.pedestal|body|10, -1, 2147483647|done|
|Server.cooldown.pedestal|evertide|20, -1, 2147483647|done|
|Server.cooldown.pedestal|harvest|10, -1, 2147483647|done|
|Server.cooldown.pedestal|ignition|40, -1, 2147483647|done|
|Server.cooldown.pedestal|life|5, -1, 2147483647|done|
|Server.cooldown.pedestal|repair|20, -1, 2147483647|done|
|Server.cooldown.pedestal|swrg|70, -1, 2147483647|done|
|Server.cooldown.pedestal|soul|10, -1, 2147483647|done|
|Server.cooldown.pedestal|volcanite|20, -1, 2147483647|done|
|Server.cooldown.pedestal|zero|40, -1, 2147483647|done|
|Server.cooldown.player|projectile|0, -1, 2147483647|done|
|Server.cooldown.player|gemChest|0, -1, 2147483647|done|
|Server.cooldown.player|repair|20, -1, 2147483647|done|
|Server.cooldown.player|heal|20, -1, 2147483647|done|
|Server.cooldown.player|feed|20, -1, 2147483647|done|
|Server.difficulty|offensiveAbilities|false|done|
|Server.difficulty|katarDeathAura|1_000F, 0, 2147483647|done|
|Server.difficulty|covalenceLoss|1.0, 0.1, 1.0|done|
|Server.difficulty|covalenceLossRounding|true|done|
|Server.effects|timePedBonus|18, 0, 256|done|
|Server.effects|timePedMobSlowness|0.10, 0, 1|done|
|Server.effects|interdictionMode|true|done|
|Server.items|pickaxeAoeVeinMining|false|done|
|Server.items|harvBandIndirect|false|done|
|Server.items|disableAllRadiusMining|false|done|
|Server.items|enableTimeWatch|true|done|
|Server.items|opEvertide|false|done|
|Server.misc|unsafeKeyBinds|false|done|
|Server.misc|lookingAtDisplay|true|done|

## Art, provenance and remaining gaps

|Surface|Status|
|---|---|
|107 client items, 22 blockstates, three equipment assets, 12 armor trim selectors, 13 languages|done|
|Pedestal item, name and particles. Charge bars, stone and eye outlines|done|
|Upstream projectile textures, drawn at full brightness through six hidden items|done|
|Looks for active items and modes|done|
|Alchemical chest and condensers: model, moving lid and sounds. Three hidden blocks hold the body and the lid. A client only shows lids within 64 blocks|done|
|Matter tier mining. The netherite incorrect tag is emptied, so vanilla netherite tools also count as correct on matter blocks|done|
|One torch item for floor and wall, placed by vanilla. A torch falls when its support goes|done|
|Floor torch on a fence or wall|done|
|Note block instruments: bass drum under the 15 stone-like blocks and pling under collectors|done|
|Charged tool speed, per player through the mining efficiency attribute|done|
|Shears speed overrides per tag|todo|
|Matter shears on entities: area shearing, double drops and cloning|done|
|Stones, rings and Klein Stars stay still in the hand when their charge or stored EMC changes. Marrow sets this per item, so switching one on or changing its mode does not dip it either. Upstream dips then|done, differs|
|Gem boots without the wider view their speed gives. Half the FOV Effects option comes off the view, as upstream. Marrow scales the finished view, so the mod follows vanilla's own blend and limits|done|
|Gem boots air control, gem helmet and chestplate walking on water and lava|done|
|Gem helmet air refill under water|done|
|Nova lit by fire as soon as fire or lava touches it. Upstream waits for the fire to burn the block|blocked:blocks can have fire odds, but nothing tells the mod that fire burned one, and the block would vanish|
|Drops of nova and lens explosions gathered at one place|done|
|Morning star charge speed on blocks where its base speed is 1|done|
|Keyframes, real item validation and clean shutdown on 26.4.1|todo|

### Gaps of rings, catalysts, the eye and the pedestal

|Gap|Status|
|---|---|
|Weather from evertide and volcanite pedestals, from water and lava shots above the world, and thunder from Swiftwolf and arcana shots there while it rains. Only the Overworld, and also without the owner, as upstream|done|
|Marrow sets one duration for rain and thunder together, while upstream can change one timer or flag alone. A shot keeps the rain time that was left, but thunder then lasts exactly as long as the rain. Rain that returns after a lava shot comes without the thunder it had|done, differs|
|Rain from a pedestal or water shot ends a clear time set by `/weather clear`. Upstream leaves that time running, so the game stops the rain on the next tick. The rain of a water shot then lasts a random time|done, differs|
|A volcanite pedestal starts a random clear time and renews it once less than 12000 ticks are left. Upstream resets the rain timer at every use. Both give at least 12000 dry ticks after the last use. With a cooldown above 12000, rain can start before the next use in both|done, differs|
|Watch of Flowing Time changing the time of day, and its tooltip lines about it. It needs the `.Host` capability|blocked|
|Watch and pedestal speed up vanilla block entities and random ticks. Marrow allows 512 extra random ticks per server tick, so a box with more blocks than that takes turns and grows more slowly than upstream|done, differs|
|Walking on water and lava with the amulets and the arcana ring, and the air refill of the evertide amulet|done|
|Filling tanks of other mods with the amulets. This reaches fluid ports of other Marrow mods, with or without sides, and vanilla cauldrons. A tank gets one bucket, 81,000 units|done|
|Lightning from shots and pedestals does not name the player who caused it. Entity data has no field for it and Marrow 0.3.20 has no call that sets it|blocked|
|Shots in flight are saved with their chunk and fly on with owner, kind, charge and speed. A shot of an offline player flies on, but only a lens shot does something when it lands, as upstream. A shot that lands in the very first tick after loading has no effect, because the mod sees loaded entities one tick later|done, differs|
|Clearing a target's hurt invulnerability after an archangel arrow hits|done|
|Catalysts, the Mercurial Eye and area mining of matter tools drop everything at one place, merged into stacks. Contents of chests still fall out at the chest, as upstream|done|
|Divining rods roll the real loot of each block, with loot changes of other mods|done|
|The harvest band and pedestal grow water plants and seed open water. They keep water when cutting plants and leave kelp roots in place|done|
|Harvesting unfamiliar bone meal targets. Marrow 0.3.20 returns false for both invalid targets and failed growth rolls. Forcing success tells them apart, but it also grows plants whose roll failed, which upstream does not. Plants of other Marrow mods only report that the request was queued. The band leaves plants without known maturity rules in place|blocked|
|The repair talisman skips the main hand during swings and ignores unbreakable items. Players share a cooldown across talismans. Each talisman in a chest or bag has its own timer|done|
|The void ring lands at the hit block coordinates and resets fall distance|done|
|Entity hitboxes (F3 + B) also show the reach of pedestals. The game's own setting decides, also after a restart|done|

For tiered tools, expose the incorrect block tag to Minecraft Tool.Rule through item extras. Test dark versus red and vanilla denial in SimHost.

See LICENSE-UPSTREAM and THIRD_PARTY_NOTICES.md. The pinned MIT tree credits x3n0ph0b3 for EE2 assets, Magic Banana for texture work and MidnightLightning for GUI art.
No separate asset license was found. GUI sheets are outside this asset audit. Check for vanilla container elements before distributing them.
The 150 non-GUI PNGs were compared as decoded pixels against vanilla 26.4.1. No exact matches were found.
The 16 by 16 comparison also found no match above 30 percent of visible pixels. This does not establish the origin of modified art.
Chest UVs, armor silhouettes, furnace faces, torch and explosive textures warrant visual review. Vanilla trim sprites come from the game atlas.
Curios, CraftTweaker, Patreon and kappa art are excluded.

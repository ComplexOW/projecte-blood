# projecte-blood

Unofficial Marrow port of ProjectE (MIT) in Blood for Minecraft 26.4.1. Mod ID `projecte-blood`, Blood namespace `projecte_blood`, resource namespace `projecte`.

## Rules

- Follow the Marrow porting playbook (`marrowmc/site/docs/specs/MOD_PORTING_PLAYBOOK.md`) and `marrowmc/AGENTS.md`. The Marrow checkout is read-only from here.
- Build against the installed SDK (0.3.20). Test with `marrow test . --db <unique temp dir>`. Every agent uses its own `--db`.
- Plain, short prose. No em dashes. `///` docs on every `pub` item. Explicit `pub`/`priv`.
- The server decides everything. Never trust a client item, count, slot or cost. Items and EMC are conserved.
- A missing Marrow feature is recorded in `PARITY.md` as `blocked` with the reason. No fake behavior and no `Admin.exec_cmd`.
- Never run upstream Gradle, Java or scripts. Upstream is data to read.

## Module contracts

Item stacks are `storage.SlotStack` (`item_hash`, `count`, `max_stack`, `meta_id`). A single item value is `u64`. A player balance is `prim.U128`.

`emc.blood`
- `EmcTable`, `emc_table_new() -> EmcTable`: base table, no host calls.
- `emc_table_load(mut t: EmcTable, custom: [(u64, u64)]) -> Option<EmcClash> needs { marrow.Core, marrow.Data }`: adds custom values, live tags and the recipes of other mods in the pack. With a clash the table has no custom values.
- `emc_base(t, item_hash) -> u64`: value of a plain item, 0 when it has none.
- `emc_value(t, item_hash, meta_id) -> u64 needs { marrow.WorldRead, marrow.Save }`: adds damage, enchantments, stored EMC.
- `emc_sell_value(v: u64) -> u64 needs { marrow.Save }`, `emc_is_fuel(t, item_hash) -> bool`.
- `emc_format(v: prim.U128) -> str` (`1,234`), `emc_format_short(v: prim.U128) -> str` (`1.23 Trillion`).

`emc_solve.blood`, `emc_graph.blood`
- `emc_solve(custom) -> EmcSolved`: solves the generated conversions again. Without custom values it must equal `EMC_DATA`, and a test checks that. Regenerate both data files together with `tools/emcgen`.

`custom_emc.blood`, `offline.blood`, `missing.blood`
- `ServerState.custom` holds the values set by command and `ServerState.seen` the names of known players. Both are saved with the world.
- The server sends its whole table to each client on join and after a change (`send_values`). `ClientState.emc` is only the client's own table until then.
- `seal_bytes` and `sealed_len` add and check the checksum of a save.

`config.blood`
- Every setting of `config/projecte-blood.bcfg` is a `CFG_*` constant with its default and limits. Read it with `cfg_on(CFG_LOOK_AT)`, `cfg_int(..) -> i32` or `cfg_num(..) -> f64`, all `needs { marrow.Save }`, on the server or the client. Reads are live, so do not keep a copy.
- `CFG_SERVER` settings decide things on the server only. A remote client sees the server's values. `CFG_CLIENT` settings belong to the player and must also be listed under `client_config` in `marrow.blood`.
- Never call `cfg_set` outside `cfg_start`, which writes missing defaults to the file.

`craft_gates.blood`
- `gate_bits()` reads the crafting settings, `gate_open(bits, tome, full)` tells whether a recipe variant works. `emc_load_gated` applies the settings before solving pack recipes. Explicit values survive disabled recipes. The server sends the new table when the bits change.

`old_player.blood`, `old_items.blood`
- `old_import(mut st, pi)` reads the server's copy of the original player file with `.Files`. Check its UUID and the destination slots before writing the world marker. Never grant inventory stacks from the file.
- `old_stack` converts legacy NBT. Keep imported values bounded and preserve live components on carried items.

`star.blood`
- `star_capacity(item_hash) -> u64`: 0 when the item stores no EMC.
- `star_stored(meta_id) -> u64 needs { marrow.WorldRead }`.
- `star_with_stored(meta_id, stored: u64) -> Option<u32> needs { marrow.WorldRead, marrow.WorldWrite }`: a new meta ID that keeps every other component.
- Component `projecte:stored_emc`, 8 bytes little endian.

`smelt.blood`
- `smelt_match(t, inputs: [u64]) -> Option<(u64, i64)> needs { marrow.Data }`: result item and count of the first furnace recipe (vanilla or pack) that accepts every given item. Pass one item for a furnace.
- `ServerState.smelt` holds the table. `ensure_emc` loads it.

`craft_eval.blood`
- `pe_craft_eval()`: every `marrow:custom_crafting` recipe. A catalyst comes back as the same stack.

`defs.blood`
- `register_content(mut pack: content.ContentPackBuilder)`: every block, item, sound, tab and keybind.

`blasts.blood`
- `blast_spawn(player, dim, at, nbt) -> bool`: primed TNT whose drops are gathered. Use it for every ProjectE explosion.
- `spawn_live(dim, at, type_hash, nbt) -> EntityId`: use it when a later event must match the entity. Plain `spawn_entity_nbt` returns a temporary ID that events never carry, and the test host hides that.
- `gather_drops(dim, at, cells)`: call it once after breaking many blocks with `drop_block_loot`. Their loot falls together at `at`. The game rolls that loot after the hook, so other mods can still change it.
- Its state is a third box in `STATE_DOMAIN_SHARED`, because loot hooks run while the server state may be claimed.

`machines_ports.blood`
- `port_face(at, face, domain)` gives the face for `port_insert` and `port_extract` on a block of another mod. Always use it: a port registered without sides ignores calls that name a side.

`catalysts_shots.blood`
- `shot_spawn` and `shot_fire` start a shot. The game entity flies and is saved with its chunk. Kind, charge and owner UUID are in its entity data (`entity_data_set`), and `shots_tick` picks up entities it has not seen. Kind 0 marks a shot that already hit.
- `Shot.owner` is zero while the owner is offline. `Shot.who` is the UUID.

`weather.blood`
- `weather_pedestal_rain`, `weather_pedestal_clear`, `weather_shot(dim, kind)`: every weather change. They only work in the Overworld, as upstream. The time of day still needs `.Host`.

`interdiction.blood`
- Both torches are vanilla torch blocks, which send no random ticks. `torch_find` reads Marrow's block changes to find torches set by commands.

`flow.blood`
- `flow_box(mut st, dim, lo, hi, ticks)`: extra ticks for machines, vanilla block entities and random blocks, at most 512 random ticks per server tick.

`suction.blood`, `lids.blood`
- Rings inside chests and bags, and open chests. `slots_insert` in `stacks.blood` fills any list of slots.

`hooks.blood`, `state.blood`, `session.blood`, `protocol.blood`, `transmute*.blood`: live state, menus, networking and the transmutation table.

`lookat.blood`
- `look_hud()` draws the panel for the block in view. `look_top(bars, vh)` is its place below the boss bars.

`viewer.blood`, `viewer_transfer.blood`, `viewer_ghost.blood`
- `data/projecte/marrow_recipe` only describes things for recipe viewers. `view_only(category)` is true for it, and everything that reads compiled recipes must skip it.
- When `PHILO_RULES` or the fuel list changes, change those files too.
- `viewer_step(mut c)` registers with EMI's service once. `transfer_drain(mut st)` answers transfer requests on Marrow's shared channel.
- `ghost_slot(kind, extra, slot)` names the slots a dragged item may be dropped on. `ghost_set` checks it on the server.

## Live framework

- State: server state in `state.blood` (`claim_server`), client state in `client.blood` (`claim_client`). They are separate state boxes. Never hold both.
- Menus: `open_menu` in `server.blood` opens a `KIND_*` menu for a player. `build_menu` in `session.blood` is the slot layout shared by both sides. `menu_click`, `menu_data` and `close_menu` branch on the kind. The client draws in `screen.blood` (`draw_menu`, `sheet`, `panel_size`). Clicks run through `storage.apply_click`; limit slots with `allowed_tag_hash` plus `cs.add_item_tag` before the click, as `transmute.blood` does.
- Player slots go through `session_pull_player` and `session_push_player`, because the host mirror lags a tick behind.
- Stacks held outside a player slot need `st_pin`. Save them with `st_encode` and `st_decode`, never by component ID.
- `player.blood` holds balance and knowledge: `rec_available`, `rec_add_emc`, `rec_remove_emc`, `rec_knows`, `rec_learn`.
- Some host calls allocate only in the real game, so `@budget(max_heap_allocs: 0)` around them passes in tests and traps live. A trap while the server state is claimed blocks every later claim.
- Keep `hooks.blood` thin. A feature lives in its own files and gets one call per hook.

## Working in parallel

- Work in your own clone and on your own branch. See Pull requests below.
- This repository is public. Keep names, email addresses and local paths out of files and commits.
- Tests: `marrow check . --blood` and `marrow test . --db <your own db>` can run at the same time.
- Game runs: `python tests/e2e/run.py <names>`. At most three games run on this machine, and the runner waits for a free slot. A game started by hand takes the first slot with `mkdir "$TEMP/pe-game.lock"`. Remove it afterwards, and only remove a lock you took. Details: `tests/e2e/README.md`.

## Pull requests

`main` is protected. Direct pushes, force pushes and deleting the branch are blocked, for the owner too.

1. Branch from the latest `origin/main`. Name it `<type>/<short-name>`, such as `fix/void-ring-drops`.
2. Keep one topic per pull request. Update `PARITY.md` and `CHANGELOG.md` when behavior changes.
3. Run `marrow check . --blood` and `marrow test . --db <your own db>`. Run the game checks that cover what you changed.
4. Push the branch and open a pull request against `main`. Use a draft while it is unfinished.
5. Title it `<type>: <what changes>`, such as `fix: keep void ring drops together`. Add the matching label.
6. In the description, say what changed and why, which checks ran with their results, and what was not tested. Link an issue with `Fixes #<number>`.
7. Agents stop here. Merge only when the owner asks for that pull request to be merged.

Types and labels: `feat` is `enhancement`, `fix` is `bug`, `docs` is `documentation`. `refactor`, `perf`, `test` and `chore` have no label. Add `!` after the type for a change that breaks saves, config or networking.

`CONTRIBUTING.md` explains the types and who can merge. No approval is required, and only the owner can merge. Keep both files in step.

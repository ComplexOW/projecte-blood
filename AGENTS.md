# projecte-blood

Unofficial Marrow port of ProjectE (MIT) in Blood for Minecraft 26.4.1. Mod ID `projecte-blood`, Blood namespace `projecte_blood`, resource namespace `projecte`.

## Rules

- Follow the Marrow porting playbook (`marrowmc/site/docs/specs/MOD_PORTING_PLAYBOOK.md`) and `marrowmc/AGENTS.md`. The Marrow checkout is read-only from here.
- Build against the installed SDK (0.3.7). Test with `marrow test . --db <unique temp dir>`. Every agent uses its own `--db`.
- Plain, short prose. No em dashes. `///` docs on every `pub` item. Explicit `pub`/`priv`.
- The server decides everything. Never trust a client item, count, slot or cost. Items and EMC are conserved.
- A missing Marrow feature is recorded in `PARITY.md` as `blocked` with the reason. No fake behavior and no `Admin.exec_cmd`.
- Never run upstream Gradle, Java or scripts. Upstream is data to read.

## Module contracts

Item stacks are `storage.SlotStack` (`item_hash`, `count`, `max_stack`, `meta_id`). A single item value is `u64`. A player balance is `prim.U128`.

`emc.blood`
- `EmcTable`, `emc_table_new() -> EmcTable`: base table, no host calls.
- `emc_table_load(mut t: EmcTable) needs { marrow.Core, marrow.Data }`: adds live tags and the recipes of other mods in the pack.
- `emc_base(t, item_hash) -> u64`: value of a plain item, 0 when it has none.
- `emc_value(t, item_hash, meta_id) -> u64 needs { marrow.WorldRead }`: adds damage, enchantments, stored EMC.
- `emc_sell_value(v: u64) -> u64`, `emc_is_fuel(t, item_hash) -> bool`.
- `emc_format(v: prim.U128) -> str` (`1,234`), `emc_format_short(v: prim.U128) -> str` (`1.23 Trillion`).

`star.blood`
- `star_capacity(item_hash) -> u64`: 0 when the item stores no EMC.
- `star_stored(meta_id) -> u64 needs { marrow.WorldRead }`.
- `star_with_stored(meta_id, stored: u64) -> Option<u32> needs { marrow.WorldRead, marrow.WorldWrite }`: a new meta ID that keeps every other component.
- Component `projecte:stored_emc`, 8 bytes little endian.

`defs.blood`
- `register_content(mut pack: content.ContentPackBuilder)`: every block, item, sound, tab and keybind.

`hooks.blood`, `state.blood`, `session.blood`, `protocol.blood`, `transmute*.blood`: live state, menus, networking and the transmutation table.

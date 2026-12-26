# Old ProjectE save check

Use only a new temporary folder. No old game or mod is needed. The Python fixture writer uses the standard library. It builds NBT from the 1.21.1 formats in ProjectE 1.1.0. It does not run ProjectE.

1. Run `python -B tests/oldworld/make_world.py <temp>/fixture`.
2. Follow [the instructions without the runner](../e2e/README.md#without-the-runner) with the game lock, `--world <temp>/fixture/world`, `--scenario tests/e2e/21_old_items_720p.json` and `--keep-gamedir`.
3. While Minecraft waits for confirmation, copy the generated `.dat` beside the world folder into the driver's new `config/projecte-blood/old_players/` folder. Keep the filename.
4. The driver waits for a world before it runs scenario steps. In another Git Bash shell set `G` to that throwaway game directory. At 1280 by 720, confirm the upgrade and then join once it finishes.

```sh
marrow drive act '{"type":"click","x":800,"y":274,"button":0}' --game-dir "$G" --json
# Wait for "Upgrading World Completed".
marrow drive act '{"type":"click","x":480,"y":410,"button":0}' --game-dir "$G" --json
```

Inspect `logs/latest.log` in the temporary game directory. The six unknown block entity types are expected. Check the alchemical chest at (2,64,4), condenser, collector, relay, furnace and pedestal at even x through 12. Compare the vanilla chest at (2,64,8) and shulker at (4,64,8) with the generated stacks. The pick has Efficiency V. The star loses its stored EMC. Check for 17 dark matter before and after import, restored Marrow data on the star and enchanted pick, nine carried items in the import report, the refusal on the second attempt and the final balance of 987,654,321 EMC.

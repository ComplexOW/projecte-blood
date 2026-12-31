# In-game checks

These drive unmodified Minecraft 26.4.1 hidden and without sound. `run.py` compiles the mod and runs up to three games at once. It needs Python 3.9 or newer, an installed Marrow and a JDK 25.

```sh
python tests/e2e/run.py                # everything
python tests/e2e/run.py rings 09       # scenarios with these words in their name
python tests/e2e/run.py --failed       # only what failed last time
python tests/e2e/run.py 18 --repeat 5  # look for a check that fails now and then
```

The exit code is 0 when everything passed. Screenshots, `report.json` and logs are in `dist/e2e/<scenario>`. `--java` picks the JDK when `JAVA_HOME` and `PATH` do not. `--help` lists the other options.

## Three games per machine

The three slots belong to the machine, not to one run. A second clone or agent waits for a free slot, and the system frees a slot when its run ends, even after a crash. Every game has its own temporary folder, port and world. The runner starts another game only while enough memory is free, about 2.5 GB each.

A game started by hand must take the first slot with `mkdir "$TEMP/pe-game.lock"` and remove it afterwards.

## What the runner changes

It never edits a scenario file. The game gets a changed copy, `dist/e2e/<scenario>/<scenario>.json`. Step numbers in a failure refer to that copy.

- Waits of 40 ticks or more run at 100 server ticks per second, then the game returns to 20. The number of ticks stays the same. A wait with a key or button held keeps normal speed, because the client never runs faster than 20.
- The frame rate is capped at 120, so a game that waits does not slow down its neighbors.

Add `"note": "real time"` to a long wait that depends on the clock, such as chunks being saved or the player moving. `--fast-rate 20` turns the fast waits off, which helps to tell a bug from a timing problem.

## Writing scenarios

Marrow reads a request about every 50 ms, so each step also takes about one tick. The existing scenarios count on it.

A 1280x720 window has a 640x360 GUI. Menus are centered in it. `/setblock` skips the mod's place hook, so place blocks with a real click.

`16_config_720p.json` needs its config file edited while the game runs. The runner does that. `21_old_items_720p.json` needs an old world and is not part of a normal run. See [tests/oldworld](../oldworld/README.md).

`24_closed_gaps_720p.json` checks blocks and items by itself. Look at its screenshots for the rest: `03_view_boots.png` must be as wide as `02_view_plain.png`, and the pedestal reach shows in `06` and `07` only.

`22_mekanism_tank_720p.json` needs a build of the [Mekanism port](https://github.com/MarrowMC/mekanism). Without it the runner says that it skips the scenario. The file name must be the mod's name:

```sh
marrow fuse --compile <mekanism checkout> --mc 26.4.1 -o mekanism.clot
python tests/e2e/run.py --mod mekanism.clot
```

It does not check the log strictly, because that build has no textures of the original mod.

## Without the runner

```sh
marrow fuse --compile . -o dist/projecte-blood.clot --db <temp db>
ALSOFT_DRIVERS=null marrow mc-driver --mc 26.4.1 --headless \
  --clot dist/projecte-blood.clot \
  --scenario tests/e2e/01_transmutation_720p.json \
  --java "<JDK 25>/bin/javaw.exe" \
  --dll "$LOCALAPPDATA/marrow/lib/marrow.dll" \
  --agent-jar "$LOCALAPPDATA/marrow/lib/marrow-agent-core.jar" \
  --out-dir dist/e2e --timeout-sec 240
```

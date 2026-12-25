# In-game checks

These drive unmodified Minecraft 26.4.1 hidden and without sound. One game at a time.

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

A 1280x720 window has a 640x360 GUI. Menus are centered in it. `/setblock` skips the mod's place hook, so place blocks with a real click.

`16_config_720p.json` needs a helper that edits the config file while the game runs. Give the game its own `TEMP` folder and start both:

```sh
sh tests/e2e/edit_config.sh <that TEMP folder> <out dir> &
```

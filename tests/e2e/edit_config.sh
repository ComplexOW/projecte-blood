#!/bin/sh
# Edits the config file while 16_config_720p.json runs. Start it next to the game.
# Usage: edit_config.sh <temp dir of the game> <screenshot dir>
out=$2
wait_for() { n=0; while [ ! -s "$1" ]; do n=$((n + 1)); [ "$n" -gt 1200 ] && echo "no $1" && exit 1; sleep 0.2; done; }
put() {
    grep -q "^$1 *=" "$cfg" || { echo "no key $1"; exit 1; }
    sed "s|^\($1 *= *\).*|\1$2|" "$cfg" > "$cfg.new" && cat "$cfg.new" > "$cfg" && rm "$cfg.new"
}
wait_for "$out/02_edit_tome.png"
cfg=$(find "$1" -path "*/config/projecte-blood.bcfg" | head -n 1)
[ -s "$cfg" ] || { echo "no config file"; exit 1; }
put crafting.craftableTome true
wait_for "$out/04_edit_full.png"
put crafting.fullKleinStars true
put tooltips.tag true
put tooltips.statToolTips false
put cooldown.pedestal.soul -1
echo edited

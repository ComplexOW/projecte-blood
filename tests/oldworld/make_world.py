"""Writes a tiny Minecraft 1.21.1 world with items and blocks the way ProjectE 1.1.0 saves them.

Usage: make_world.py <new fixture folder>
The shapes come from reading ProjectE's source. No Minecraft 1.21.1 was involved.
"""

import os
import sys
import zlib

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "oldworld"))
import nbt  # noqa: E402
from nbt import byte, double, floats, int_, long  # noqa: E402

VERSION = 3955
UUID = [0, 12288, -2147483648, 1]  # MarrowE2E


def stack(item, count=1, **parts):
    out = {"id": item if ":" in item else "projecte:" + item, "count": int_(count)}
    if parts:
        out["components"] = {("minecraft:" + k[3:] if k.startswith("mc_") else "projecte:" + k): v for k, v in parts.items()}
    return out


def handler(size, items):
    """An ItemStackHandler. Its stacks carry an int slot."""
    return {"Size": int_(size), "Items": [{"Slot": int_(i), **s} for i, s in items]}


def stacks(size, items):
    """The list form of the player attachments. An empty slot is an empty compound."""
    out = [{} for _ in range(size)]
    for i, s in items:
        out[i] = s
    return out


EFFICIENCY = {"levels": {"minecraft:efficiency": int_(5)}}


def cases():
    """Upstream stacks, valid ones first."""
    dirt = stack("minecraft:dirt", 7)
    pick = stack("minecraft:diamond_pickaxe", 1, mc_enchantments=EFFICIENCY)
    return [
        stack("klein_star_omega", stored_emc=long(12345678)),
        stack("dm_pick", charge=int_(1), pickaxe_mode="tallshot", mc_enchantments=EFFICIENCY),
        stack("gem_of_eternal_density", active=byte(1), gem_mode="diamond", stored_emc=long(8),
              gem_data={"isWhitelist": byte(1), "whitelist": [stack("minecraft:dirt"), pick], "consumed": [dirt, pick]}),
        stack("mind_stone", active=byte(1), stored_exp=int_(1395)),
        stack("mercurial_eye", charge=int_(2), eye_mode="pillar", eye_inventory=[
            {"slot": int_(0), "item": stack("klein_star_ein", stored_emc=long(4000))},
            {"slot": int_(1), "item": stack("minecraft:stone")}]),
        stack("swiftwolf_rending_gale", swrg_mode="shielded_flight", stored_emc=long(64), unprocessed_emc=double(0.5)),
        stack("philosophers_stone", charge=int_(4), philosophers_mode="line", mc_custom_name='{"text":"Old"}'),
        stack("arcana_ring", active=byte(1), arcana_mode="harvest"),
        stack("gem_helmet", night_vision=byte(1)),
        # Values a working ProjectE never writes.
        stack("klein_star_ein", stored_emc=long(9000000000000000000)),
        stack("klein_star_ein", stored_emc=long(-5)),
        stack("klein_star_ein", stored_emc="many"),
        stack("dm_pick", charge=int_(200), pickaxe_mode="huge"),
    ]


def machines():
    """Blocks with contents, at x = 2, 4 and so on."""
    star = stack("klein_star_ein", stored_emc=long(777))
    diamond = stack("minecraft:diamond", 5)
    face = {"facing": "north"}
    return [
        ("alchemical_chest", {**face, "waterlogged": "false"}, {"emc": long(0), **handler(104, [(0, star), (103, diamond)])}),
        ("condenser_mk1", {**face, "waterlogged": "false"},
         {"emc": long(1234), "input": handler(91, [(0, diamond)]), "lock": {"item": "minecraft:diamond"}}),
        ("collector_mk1", face, {"emc": long(500), "unprocessed_emc": double(0.25), "input": handler(8, [(0, diamond)]), "aux_slots": handler(3, [])}),
        ("relay_mk1", face, {"emc": long(900), "bonus_emc": double(0.5), "input": handler(7, [(1, star)]), "output": handler(1, [])}),
        ("dm_furnace", {**face, "lit": "true"},
         {"emc": long(0), "burn_time": int_(100), "cook_time": int_(3), "cook_time_total": int_(10), "input": handler(9, [(0, diamond)]),
          "output": handler(9, []), "fuel": handler(1, []), "recipes_used": {}}),
        ("dm_pedestal", {"waterlogged": "false"},
         {"emc": long(0), "active": byte(1), "activity_cooldown": int_(5), "powered": byte(0), **handler(1, [(0, stack("mind_stone"))])}),
    ]


def chunk(cx, cz, blocks, entities):
    """A flat chunk: bedrock at y = -64, stone at 63, and `blocks` as {(x, y, z): state}."""
    sections = []
    for sy in range(-4, 20):
        palette = [{"Name": "minecraft:air"}]
        cells = [0] * 4096
        for (x, y, z), state in blocks.items():
            if y >> 4 != sy:
                continue
            if state not in palette:
                palette.append(state)
            cells[(y & 15) << 8 | z << 4 | x] = palette.index(state)
        section = {"Y": byte(sy), "biomes": {"palette": ["minecraft:plains"]}, "block_states": {"palette": palette}}
        if len(palette) > 1:
            bits = max(4, (len(palette) - 1).bit_length())
            per = 64 // bits
            longs = []
            for i in range(0, 4096, per):
                v = sum(c << (j * bits) for j, c in enumerate(cells[i : i + per]))
                longs.append(v - (1 << 64) if v >> 63 else v)
            section["block_states"]["data"] = nbt.Tag(12, longs)
        sections.append(section)
    return {
        "DataVersion": int_(VERSION), "xPos": int_(cx), "zPos": int_(cz), "yPos": int_(-4), "Status": "minecraft:full",
        "LastUpdate": long(0), "InhabitedTime": long(0), "sections": sections, "block_entities": entities, "Heightmaps": {},
        "structures": {"References": {}, "starts": {}}, "block_ticks": [], "fluid_ticks": [], "PostProcessing": [], "isLightOn": byte(0),
    }


def player():
    bag = stacks(104, [(0, stack("minecraft:diamond", 9)), (5, stack("klein_star_ein", stored_emc=long(50)))])
    return {
        "DataVersion": int_(VERSION), "UUID": nbt.Tag(11, UUID), "Pos": [double(0.5), double(64.0), double(0.5)],
        "Rotation": floats(0.0, 0.0), "Motion": [double(0.0), double(0.0), double(0.0)], "Dimension": "minecraft:overworld",
        "playerGameType": int_(1), "Health": nbt.Tag(5, 20.0), "OnGround": byte(1),
        "Inventory": [{"Slot": byte(i), **s} for i, s in enumerate(cases()[:9] + [stack("dark_matter", 17)])],
        "EnderItems": [{"Slot": byte(0), **cases()[0]}],
        "neoforge:attachments": {
            "projecte:knowledge": {
                "knowledge": [{"item": "minecraft:diamond"}, {"item": "projecte:dark_matter"}], "input_locks": stacks(9, [(0, cases()[0])]),
                "emc": "987654321", "full_knowledge": byte(0)},
            "projecte:alchemical_bags": {"white": bag}, "projecte:gem_armor_state": byte(1)},
    }


def main(folder):
    out = os.path.join(folder, "world")
    os.makedirs(os.path.join(out, "region"))
    dimensions = {"minecraft:overworld": {"type": "minecraft:overworld", "generator": {
        "type": "minecraft:flat", "settings": {"biome": "minecraft:plains", "features": byte(0), "lakes": byte(0),
        "layers": [{"block": "minecraft:stone", "height": int_(128)}], "structure_overrides": []}}}}
    for name, preset in [("the_nether", "nether"), ("the_end", "end")]:
        biome = {"type": "minecraft:the_end"} if preset == "end" else {"type": "minecraft:multi_noise", "preset": "minecraft:nether"}
        dimensions["minecraft:" + name] = {"type": "minecraft:" + name, "generator": {
            "type": "minecraft:noise", "settings": "minecraft:" + preset, "biome_source": biome}}
    data = {
        "DataVersion": int_(VERSION), "version": int_(19133), "LevelName": "Old ProjectE fixture",
        "Version": {"Id": int_(VERSION), "Name": "1.21.1", "Series": "main", "Snapshot": byte(0)},
        "GameType": int_(1), "allowCommands": byte(1), "SpawnX": int_(0), "SpawnY": int_(64), "SpawnZ": int_(0),
        "DataPacks": {"Enabled": ["vanilla"], "Disabled": []}, "enabled_features": ["minecraft:vanilla"],
        "WorldGenSettings": {"seed": long(42), "generate_features": byte(0), "bonus_chest": byte(0), "dimensions": dimensions},

    }
    nbt.write_dat(os.path.join(out, "level.dat"), {"Data": data})
    os.makedirs(os.path.join(out, "playerdata"))
    for directory in [folder, os.path.join(out, "playerdata")]:
        nbt.write_dat(os.path.join(directory, "00000000-0000-3000-8000-000000000001.dat"), player())

    entities = []
    top = {}
    for i, (name, props, tag) in enumerate(machines()):
        x = 2 + i * 2
        top[(x, 64, 4)] = {"Name": "projecte:" + name, "Properties": props}
        entities.append({"id": "projecte:" + name, "x": int_(x), "y": int_(64), "z": int_(4), "keepPacked": byte(0), **tag})
    chest = {"Name": "minecraft:chest", "Properties": {"facing": "north", "type": "single", "waterlogged": "false"}}
    box = {"Name": "minecraft:shulker_box", "Properties": {"facing": "up"}}
    top[(2, 64, 8)] = chest
    top[(4, 64, 8)] = box
    items = [{"Slot": byte(i), **s} for i, s in enumerate(cases())]
    nested = [{"slot": int_(i), "item": s} for i, s in enumerate(cases())]
    items.append({"Slot": byte(26), **stack("minecraft:shulker_box", 1, mc_container=nested)})
    entities.append({"id": "minecraft:chest", "x": int_(2), "y": int_(64), "z": int_(8), "keepPacked": byte(0), "Items": items})
    entities.append({"id": "minecraft:shulker_box", "x": int_(4), "y": int_(64), "z": int_(8), "keepPacked": byte(0), "Items": items[:13]})

    files = {}
    for cx in range(-3, 4):
        for cz in range(-3, 4):
            blocks = {(x, y, z): {"Name": "minecraft:stone"} for y in (62, 63) for x in range(16) for z in range(16)}
            here = cx == 0 and cz == 0
            if here:
                blocks.update(top)
            raw = zlib.compress(nbt.dump(chunk(cx, cz, blocks, entities if here else [])))
            files.setdefault((cx >> 5, cz >> 5), []).append(((cz & 31) * 32 + (cx & 31), 0, 2, raw))
    for (rx, rz), chunks in files.items():
        nbt.write_region(os.path.join(out, "region", f"r.{rx}.{rz}.mca"), sorted(chunks))


if __name__ == "__main__":
    main(sys.argv[1])

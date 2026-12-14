#!/usr/bin/env python3
"""Merge IAF backgrounds into the actual AGOT/compatch Barbershop catalogue.

Run from any directory:
  python tools/patch_barbershop_backgrounds.py "path/to/AGOT/barbershop.txt"
Optional: --include-small (also include images below 1600x900), --force.
Never edit the source catalogue in place. The generated override belongs in IAF.
"""
import argparse
import re
import struct
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REL = Path("gfx/interface/illustrations/scripted_illustrations")
SCENES = ROOT / "gfx/interface/illustrations/event_scenes"
BACKGROUNDS = [
    ("segrellion_the_beacon_throne_room", "environment_frontend_west_main"),
    ("segrellion_the_beacon_inside_event_background", "environment_event_study"),
    ("segrellion_the_beacon", "environment_event_courtyard"),
    ("segrellion_vhalerion_throne_room", "environment_frontend_west_main"),
    ("segrellion_vhalerion_bedchamber", "environment_event_bedchamber"),
    ("segrellion_vhal_inside_event_background", "environment_event_study"),
    ("segrellion_vhal_island", "environment_bp3_coast"),
    ("segrellion_white_hall_inside_event_background", "environment_frontend_west_main"),
    ("segrellion_starfort_inside_event_background", "environment_frontend_west_main"),
    ("vladwyn_ironkeep_throne_hall_event_background", "environment_frontend_west_main"),
    ("vladwyn_ironkeep_common_room_event_background", "environment_event_study"),
    ("tower_highwatch_hall_event_background", "environment_frontend_west_main"),
    ("tower_highwatch_courtyard_event_background", "environment_event_courtyard"),
    ("iaf_driftmark_jousting_arena", "environment_event_bp1_plains"),
    ("iaf_driftmark_tourney_grounds", "environment_event_bp1_plains"),
    ("segrellion_castle_black_courtyard", "environment_hunt_snowy_forest"),
    ("segrellion_castle_black_great_hall", "environment_event_study"),
    ("segrellion_winterfell_great_hall", "environment_frontend_west_main"),
    ("segrellion_winterfell_council", "environment_event_councilchamber"),
    ("segrellion_wall_tunnel", "environment_hunt_forest_cave"),
    ("segrellion_beyond_the_wall", "environment_hunt_snowy_forest"),
    ("segrellion_skagos", "environment_bp3_coast"),
    ("segrellion_lonely_light", "environment_bp3_coast"),
    ("segrellion_serwyn_hill", "environment_event_bp1_plains"),
    ("segrellion_summerhall_ruins_event_background", "environment_event_courtyard"),
    ("segrellion_valyrian_doom", "environment_event_bp1_bonfire"),
    ("segrellion_valyrian_grand_library", "environment_event_study"),
    ("segrellion_hidden_cavern", "environment_hunt_forest_cave"),
    ("segrellion_dragon_lair", "environment_hunt_forest_cave"),
    ("segrellion_icebringer_event", "environment_hunt_forest_cave"),
    ("segrellion_icebringer_fountain_event", "environment_event_courtyard"),
    ("segrellion_icebringer_weirwood_event", "environment_event_forest"),
    ("segrellion_ice_dragon_event", "environment_hunt_snowy_forest"),
    ("segrellion_darkness", "environment_event_dungeon"),
    ("segrellion_dreamer_event_background", "environment_event_study"),
    ("dreamer_tier_2_event_background", "environment_event_study"),
    ("dreamer_tier_3_event_background", "environment_event_study"),
    ("dreamer_tier_4_event_background", "environment_event_study"),
    ("segrellion_barren_expanse", "environment_event_desert"),
    ("segrellion_dothraki_vision", "environment_event_bp1_plains"),
    ("segrellion_drowned_god", "environment_bp3_coast"),
    ("segrellion_essosi_palace_event_background", "environment_cw_east_throneroom_main"),
    ("segrellion_meereen_event_background", "environment_event_desert"),
    ("segrellion_pentos_fleet_council", "environment_event_councilchamber"),
    ("segrellion_dragon_fleet_ready", "environment_event_docks"),
    ("segrellion_painted_table", "environment_event_councilchamber"),
    ("segrellion_iron_bank_braavos_event_background", "environment_event_study"),
    ("segrellion_westerosi_northern_tavern", "environment_event_tavern"),
    ("segrellion_westerosi_southern_tavern", "environment_event_tavern"),
    ("segrellion_insidious_castle", "environment_event_dungeon"),
    ("segrellion_ruins", "environment_event_courtyard"),
    ("beacon_emergency_provisions", "environment_event_study"),
    ("beacon_household_refuge", "environment_event_study"),
    ("segrellion_red_keep_throne_room_event_background", "environment_frontend_west_main"),
    ("segrellion_storms_end_throne_hall_event_background", "environment_frontend_west_main"),
    ("segrellion_casterly_rock_throne_hall_event_background", "environment_frontend_west_main"),
    ("segrellion_eyrie_throne_hall_event_background", "environment_frontend_west_main"),
    ("segrellion_dragonstone_throne_hall_event_background", "environment_frontend_west_main"),
    ("segrellion_dragonstone_arrival", "environment_bp3_coast"),
]

def mask(text):
    # Preserve offsets while ignoring braces and comments in quoted strings.
    return re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*', lambda m: " " * len(m[0]), text)

def catalogue_bounds(text):
    clean = mask(text)
    matches = list(re.finditer(r"\bbarbershop_background\s*=\s*\{", clean))
    if len(matches) != 1:
        raise ValueError("Expected exactly one barbershop_background block")
    start = matches[0].end()
    depth = 1
    for i in range(start, len(clean)):
        if clean[i] == "{":
            depth += 1
        elif clean[i] == "}":
            depth -= 1
            if depth == 0:
                return start, i
    raise ValueError("Unclosed barbershop_background block")

def dds_size(path):
    with path.open("rb") as f:
        header = f.read(128)
    if len(header) != 128 or header[:4] != b"DDS ":
        raise ValueError(f"Invalid DDS: {path}")
    height, width = struct.unpack_from("<II", header, 12)
    return width, height

def merge(source, include_small=False):
    start, end = catalogue_bounds(source)
    body = source[start:end]
    active = mask(body)
    textures = len(re.findall(r"\btexture\s*=\s*\{", active))
    environments = len(re.findall(r"\benvironment\s*=\s*\{", active))
    if textures != environments or not textures:
        raise ValueError(f"Source has {textures} textures and {environments} environments; not safe to merge")
    # Strip comments without removing texture references in quoted strings.
    uncommented = re.sub(r'"(?:\\.|[^"\\])*"|#[^\n]*',
                         lambda m: m[0] if m[0].startswith('"') else "", body)
    entries, small = [], []
    for stem, environment in BACKGROUNDS:
        ref = f"event_scenes/{stem}.dds"
        if re.search(r'\breference\s*=\s*"' + re.escape(ref) + r'"', uncommented):
            continue
        width, height = dds_size(SCENES / (stem + ".dds"))
        if not include_small and (width < 1600 or height < 900):
            small.append((stem, width, height))
            continue
        entries.append(f'\ttexture = {{ reference = "{ref}" }}\n'
                       f'\tenvironment = {{ reference = "{environment}" }}\n')
    if not entries:
        return source, 0, small
    addition = "\n\t# ICE AND FIRE - Barbershop backgrounds\n" + "\n".join(entries)
    return source[:end] + addition + "\n" + source[end:], len(entries), small

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Effective AGOT or compatibility patch catalogue")
    parser.add_argument("--include-small", action="store_true")
    parser.add_argument("--force", action="store_true", help="Replace an existing IAF override")
    args = parser.parse_args()
    source = args.source.resolve()
    target = ROOT / REL / source.name
    if source == target.resolve():
        parser.error("Use an external source catalogue, not the IAF output file")
    if target.exists() and not args.force:
        parser.error(f"{target} exists. Use --force only after checking the active base catalogue.")
    original = source.read_text(encoding="utf-8-sig")
    merged, added, small = merge(original, args.include_small)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(merged, encoding="utf-8-sig")
    print(f"Added {added} backgrounds to {target}")
    for stem, w, h in small:
        print(f"Skipped small image: {stem} ({w}x{h})")

if __name__ == "__main__":
    main()

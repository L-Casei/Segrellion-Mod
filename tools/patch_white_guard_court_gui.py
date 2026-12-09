#!/usr/bin/env python3
"""Build a version-matched White Guard category using the installed AGOT GUI.

Usage:
    python tools/patch_white_guard_court_gui.py "PATH TO AGOT"
    python tools/patch_white_guard_court_gui.py "PATH TO AGOT" --check

No AGOT files are edited. The generated GUI belongs in the Segrellion mod.
If AGOT's native grid no longer matches the known structure, fail without writing.
"""
import argparse
import re
from pathlib import Path

MARKER = "# SEGRELLION WHITE GUARD COURT CATEGORY"
TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|#[^\n]*|[{}=]|[^\s{}=#"]+')
MODEL = '"[CourtPositionsWindow.GetCourtOrCouncilPositionItems]"'
ROLES = ("horn", "first", "second", "third", "fourth")
SHOWN = ("GetScriptedGui( 'segrellion_white_guard_court_category_gui' )"
         ".IsShown( GuiScope.SetRoot( CourtPositionsWindow.CourtOwner.MakeScope ).End )")

def tokens(s):
    return [m for m in TOKEN.finditer(s) if not m.group().startswith("#")]

def end_brace(ts, i):
    depth = 0
    for j in range(i, len(ts)):
        if ts[j].group() == "{":
            depth += 1
        elif ts[j].group() == "}":
            depth -= 1
            if depth == 0:
                return j
    raise ValueError("Unbalanced braces")

def children(ts, start, end):
    i = start + 1
    while i < end:
        if i + 2 < end and ts[i + 1].group() == "=":
            k = ts[i].group()
            j = end_brace(ts, i + 2) if ts[i + 2].group() == "{" else i + 2
            yield k, i, j
            i = j + 1
        else:
            i += 1

def OR(expressions):
    if len(expressions) == 1:
        return expressions[0]
    return "Or( " + expressions[0] + ", " + OR(expressions[1:]) + " )"

def is_guard():
    matches = [
        "ObjectsEqual( CourtOrCouncilPositionItem.GetCourtPositionItem.GetType, "
        "GetCourtPositionType( 'segrellion_white_guard_" + role + "_court_position' ) )"
        for role in ROLES
    ]
    return ("And( Not( CourtOrCouncilPositionItem.IsCouncilPosition ), "
            + OR(matches) + " )")

def patch(text):
    if MARKER in text:
        return text
    ts = tokens(text)
    found = []
    for i in range(len(ts) - 2):
        if [ts[j].group() for j in range(i, i + 3)] != ["fixedgridbox", "=", "{"]:
            continue
        end = end_brace(ts, i + 2)
        kids = list(children(ts, i + 2, end))
        if any(k == "datamodel" and ts[a + 2].group() == MODEL for k, a, _ in kids):
            found.append((i, end, kids))
    if len(found) != 1:
        raise ValueError(f"Expected one native court/council grid, found {len(found)}")
    i, end, kids = found[0]
    by_key = {k: (a, b) for k, a, b in kids}
    for key in ("item", "addcolumn", "addrow", "datamodel_wrap"):
        if key not in by_key:
            raise ValueError("Unrecognized court grid: missing " + key)
    if "visible" in by_key:
        raise ValueError("Native grid has custom visibility; review manually")
    item_i, item_end = by_key["item"]
    item_kids = list(children(ts, item_i + 2, item_end))
    if len(item_kids) != 1 or item_kids[0][0] != "widget":
        raise ValueError("Expected one native item widget")
    _, wi, we = item_kids[0]
    if any(k in ("visible", "size") for k, _, _ in children(ts, wi + 2, we)):
        raise ValueError("Native item already has size/visibility; review manually")
    if "widget_court_position_item" not in text[ts[wi].start():ts[we].end()]:
        raise ValueError("Native court card is missing")
    width = ts[by_key["addcolumn"][0]+2].group()
    height = ts[by_key["addrow"][0]+2].group()
    columns = ts[by_key["datamodel_wrap"][0]+2].group()
    if not all(re.fullmatch(r"\d+", s) for s in (width, height, columns)):
        raise ValueError("Expected static native grid dimensions")
    native_widget = text[ts[wi].start():ts[we].end()]
    widget_open = native_widget.index("{") + 1
    def grid(name, predicate):
        widget = (native_widget[:widget_open]
                  + '\n visible = "[' + predicate + ']"\n'
                  + " size = { " + width + " " + height + " }\n"
                  + native_widget[widget_open:])
        return (
            "dynamicgridbox = {\n"
            ' name = "' + name + '"\n'
            " layoutpolicy_horizontal = expanding\n"
            " ignoreinvisible = yes\n"
            " datamodel_wrap = " + columns + "\n"
            " flipdirection = yes\n"
            " datamodel = " + MODEL + "\n"
            " item = {\n" + widget + "\n }\n}"
        )
    native = text[ts[i].start():ts[end].end()]
    native_open = native.index("{") + 1
    original = native[:native_open] + '\n visible = "[Not( ' + SHOWN + ' )]"\n' + native[native_open:]
    section = (
        MARKER + "\n"
        "vbox = {\n"
        ' name = "segrellion_white_guard_category"\n'
        ' visible = "[' + SHOWN + ']"\n'
        " layoutpolicy_horizontal = expanding\n spacing = 6\n margin_bottom = 10\n"
        " hbox = {\n"
        "  layoutpolicy_horizontal = expanding\n"
        "  icon = { size = { 30 30 } texture = \"gfx/interface/icons/traits/segrellion_the_guardian_trait.dds\" }\n"
        "  text_single = { text = \"segrellion_white_guard_category_title\" using = Font_Size_Medium }\n"
        "  expand = {}\n }\n"
        + grid("segrellion_white_guard_items", is_guard()) + "\n"
        " text_single = { text = \"segrellion_white_guard_other_court_positions\" using = Font_Size_Medium }\n"
        + grid("segrellion_other_court_position_items", "Not( " + is_guard() + " )")
        + "\n}\n" + original
    )
    result = text[:ts[i].start()] + section + text[ts[end].end():]
    # Check braces while ignoring comments and quoted localization/GUI expressions.
    depth = 0
    for token in tokens(result):
        if token.group() == "{":
            depth += 1
        elif token.group() == "}":
            depth -= 1
        if depth < 0:
            raise ValueError("Generated GUI has invalid braces")
    if depth:
        raise ValueError("Generated GUI has unbalanced braces")
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agot", type=Path, help="AGOT root or exact window_court_positions.gui")
    parser.add_argument("--mod", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--check", action="store_true", help="Validate without writing")
    parser.add_argument("--force", action="store_true", help="Replace an existing local override")
    args = parser.parse_args()
    source = args.agot if args.agot.is_file() else args.agot / "gui" / "window_court_positions.gui"
    if not source.is_file():
        parser.error("Provide the original AGOT window_court_positions.gui, not a CK3 folder.")
    dest = args.mod / "gui" / "window_court_positions.gui"
    if source.resolve() == dest.resolve():
        parser.error("The source must not be the destination override.")
    raw = source.read_bytes()
    try:
        updated = patch(raw.decode("utf-8-sig"))
        if patch(updated) != updated:
            raise ValueError("Non-idempotent patch")
    except ValueError as exc:
        parser.error(str(exc))
    data = updated.encode("utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8")
    if args.check:
        print("Native grid recognized; White Guard category patch can be generated.")
        return
    if dest.exists() and dest.read_bytes() != data and not args.force:
        parser.error("Local override already exists. Review it before using --force.")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(f"Written {dest}. Launch CK3 and check the category and ordinary court positions.")

if __name__ == "__main__":
    main()

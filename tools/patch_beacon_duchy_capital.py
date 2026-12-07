#!/usr/bin/env python3
"""Generate the minimum version-matched AGOT landed_titles override.

Usage: python tools/patch_beacon_duchy_capital.py "PATH TO AGOT"
Run from the Segrellion-Mod repository. Never edits the AGOT installation.
"""
import argparse
import re
from pathlib import Path

TOKEN = re.compile(r'"(?:\\.|[^"\\])*"|#[^\n]*|[{}=]|[^\s{}=#"]+')

def tokens(text):
    return [m for m in TOKEN.finditer(text) if not m.group().startswith("#")]

def end_brace(ts, i):
    depth = 0
    for j in range(i, len(ts)):
        if ts[j].group() == "{":
            depth += 1
        elif ts[j].group() == "}":
            depth -= 1
            if depth == 0:
                return j
    raise ValueError("Unbalanced braces in landed titles")

def children(ts, start, end):
    i = start + 1
    while i < end:
        if i + 2 < end and ts[i+1].group() == "=":
            k, v = ts[i].group(), ts[i+2].group()
            j = end_brace(ts, i+2) if v == "{" else i+2
            yield k, i, j
            i = j+1
        else:
            i += 1

def move_first(text, parent, target, prefix, set_capital=False):
    ts = tokens(text)
    found = [i for i in range(len(ts)-2)
             if ts[i].group() == parent and ts[i+1].group() == "="
             and ts[i+2].group() == "{"]
    if len(found) != 1:
        raise ValueError(f"Expected one definition of {parent}, found {len(found)}")
    start = found[0]+2
    end = end_brace(ts, start)
    kids = list(children(ts, start, end))
    titles = [(k,i,j) for k,i,j in kids if k.startswith(prefix)]
    selected = [x for x in titles if x[0] == target]
    if len(selected) != 1:
        raise ValueError(f"{target} is not a unique direct child of {parent}")
    if titles[0][0] != target:
        _, i, j = selected[0]
        at = ts[titles[0][1]].start()
        a, b = ts[i].start(), ts[j].end()
        piece = text[a:b]
        text = text[:at] + piece + "\n\n\t" + text[at:a] + text[b:]
    if set_capital:
        ts = tokens(text)
        i = next(i for i in range(len(ts)-2)
                 if ts[i].group() == parent and ts[i+1].group() == "="
                 and ts[i+2].group() == "{") + 2
        cap = [x for x in children(ts,i,end_brace(ts,i)) if x[0]=="capital"]
        if len(cap)>1:
            raise ValueError("Multiple capital assignments")
        if cap:
            _, a, b = cap[0]
            text = text[:ts[a+2].start()] + target + text[ts[b].end():]
        else:
            at = ts[i].end()
            text = text[:at] + "\n\tcapital = " + target + text[at:]
    return text

def patch(text):
    text = move_first(text, "d_wendwater_forest", "c_farring_cross", "c_", True)
    return move_first(text, "c_farring_cross", "b_castle_farring", "b_")

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("agot", type=Path)
    parser.add_argument("--mod", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()
    base = args.agot / "common" / "landed_titles"
    if not base.is_dir():
        parser.error("Pass the actual AGOT root containing common/landed_titles")
    matches = []
    for path in base.rglob("*.txt"):
        raw = path.read_bytes()
        txt = raw.decode("utf-8-sig")
        if re.search(r"(?m)^\s*d_wendwater_forest\s*=\s*\{", txt):
            matches.append((path, raw, txt))
    if len(matches) != 1:
        parser.error(f"Expected exactly one AGOT file containing d_wendwater_forest, found {len(matches)}")
    source, raw, txt = matches[0]
    dest = args.mod / source.relative_to(args.agot)
    new = patch(txt)
    if patch(new) != new:
        raise ValueError("Patch is not idempotent")
    data = new.encode("utf-8-sig" if raw.startswith(b"\xef\xbb\xbf") else "utf-8")
    if dest.exists() and dest.read_bytes() != data and not args.force:
        parser.error(f"Existing override {dest}; review before using --force")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    print(f"Written {dest}; check git diff and start a new campaign.")

if __name__ == "__main__":
    main()

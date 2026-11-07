#!/usr/bin/env python3
"""Create the small browser catalog from WFCD's maintained Warframes dataset."""
import json
import pathlib
import urllib.request

SOURCE = "https://raw.githubusercontent.com/WFCD/warframe-items/master/data/json/Warframes.json"
ROOT = pathlib.Path(__file__).resolve().parents[1]
SPECIAL = {"Excalibur Prime", "Excalibur Umbra Prime"}

with urllib.request.urlopen(SOURCE, timeout=30) as response:
    source = json.load(response)

catalog = []
for item in source:
    if item.get("type") != "Warframe" or not item.get("masterable", True):
        continue
    name = item["name"]
    kind = "Special" if name in SPECIAL else "Prime" if item.get("isPrime") else "Normal"
    catalog.append({
        "name": name,
        "kind": kind,
        "description": item.get("description", ""),
        "wiki": item.get("wikiaUrl") or "https://wiki.warframe.com/w/" + name.replace(" ", "_"),
    })

catalog.sort(key=lambda frame: frame["name"].casefold())
target = ROOT / "data" / "warframes.json"
target.parent.mkdir(exist_ok=True)
target.write_text(json.dumps(catalog, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Wrote {len(catalog)} Warframes to {target.relative_to(ROOT)}")

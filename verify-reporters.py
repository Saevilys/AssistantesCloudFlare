#!/usr/bin/env python3
"""Verify the 3 reporters are in the repo's data.json"""
import json
with open("data.json", "r", encoding="utf-8") as f:
    citizens = json.load(f)
for name in ("Ketsana", "Moushumi", "Cholpon"):
    found = [c for c in citizens if c.get("name") == name]
    if found:
        c = found[0]
        print(f"  ✓ {name}: tag={c.get('tag')}, category={c.get('category')}, photos={len(c.get('photos', []))}")
    else:
        print(f"  ✗ {name}: NOT FOUND")
print(f"Total entries: {len(citizens)}")

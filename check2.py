#!/usr/bin/env python3
import json
d = json.load(open("data.json"))
names = [e["name"] for e in d]
print(f"Total: {len(d)}")
print("Last 10:")
for n in names[-10:]:
    print(f"  '{n}'")
print("Any containing 'thati' or 'aede' or 'aisy':")
for n in names:
    if "thati" in n.lower() or "aede" in n.lower() or "aisy" in n.lower():
        print(f"  '{n}'")

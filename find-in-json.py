import json, sys

with open("data.json") as f:
    data = json.load(f)

items = data if isinstance(data, list) else data.get("citizens", [])
print("entries:", len(items))
if items:
    print("keys:", list(items[0].keys()))

for it in items:
    if str(it.get("name", "")).lower() in [a.lower() for a in sys.argv[1:]]:
        print("---")
        for k, v in it.items():
            print(f"  {k}: {str(v)[:300]}")

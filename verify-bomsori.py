import json
with open("data.json") as f:
    data = json.load(f)
for c in data:
    if c.get("name") == "Bomsori":
        photos = c.get("photos", [])
        print(f"Bomsori: {len(photos)} photos")
        for p in photos:
            print(f"  {p}")
        break
else:
    print("Bomsori not found!")
print(f"Total citizens: {len(data)}")

#!/usr/bin/env python3
import json
d = json.load(open("data.json"))
names = [e["name"] for e in d]
print(f"Total: {len(d)}")
for n in ["Nthati","Kaede","Daisy"]:
    if n in names:
        e = [x for x in d if x["name"]==n][0]
        print(f"  {n}: OK — {len(e.get('photos',[]))} photos")
    else:
        print(f"  {n}: MISSING")
print("Sentinelles:")
for n in ["Datchesi","Joelle","Malya","Kurenai","Iseul"]:
    print(f"  {n}: {'OK' if n in names else 'MISSING'}")

#!/usr/bin/env python3
"""Export citizens.db to data.json and data-roomservice.json — runs from /github/assistantescloudflare/."""
import sqlite3, json, os

db_path = os.path.join(os.path.dirname(__file__), "..", "..", "code", "citizens", "citizens.db")
print(f"DB path: {db_path}")

conn = sqlite3.connect(db_path)
conn.row_factory = sqlite3.Row
c = conn.cursor()

# Roster
rows = c.execute("SELECT * FROM citizens WHERE category='roster' ORDER BY id").fetchall()
roster = []
for r in rows:
    d = dict(r)
    photos = c.execute("SELECT url, position FROM photos WHERE citizen_id=? ORDER BY position", (d["id"],)).fetchall()
    d["photos"] = [p["url"] for p in photos]
    roster.append(d)

# Room service
rows = c.execute("SELECT * FROM citizens WHERE category='room_service' ORDER BY id").fetchall()
rs = []
for r in rows:
    d = dict(r)
    photos = c.execute("SELECT url, position FROM photos WHERE citizen_id=? ORDER BY position", (d["id"],)).fetchall()
    d["photos"] = [p["url"] for p in photos]
    rs.append(d)

# Write in current folder
with open("data.json", "w", encoding="utf-8") as f:
    json.dump(roster, f, ensure_ascii=False, indent=2)
print(f"Wrote {len(roster)} citizens to data.json")

with open("data-roomservice.json", "w", encoding="utf-8") as f:
    json.dump(rs, f, ensure_ascii=False, indent=2)
print(f"Wrote {len(rs)} room service to data-roomservice.json")

# Verify Bomsori
for c in roster:
    if c.get("name") == "Bomsori":
        print(f"\nBomsori: {len(c['photos'])} photos")
        for p in c["photos"]:
            if "0712" in p:
                print(f"  NEW: {p}")
        break

conn.close()

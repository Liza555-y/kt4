import sqlite3
import json

conn = sqlite3.connect("nanoedu.db")
cursor = conn.cursor()

cursor.execute("""
SELECT c.id, c.name, r.id, r.name, f.id, f.name
FROM sp_fo AS f
JOIN sp_region AS r ON f.id = r.sp_fo_id
JOIN sp_city AS c ON r.id = c.sp_region_id
""")

rows = cursor.fetchall()

with open("cities.json", "w", encoding="utf-8") as file:
    for row in rows:
        document = {
            "_id": row[0],
            "city": row[1],
            "region": {
                "id": row[2],
                "name": row[3]
            },
            "district": {
                "id": row[4],
                "name": row[5]
            }
        }

        file.write(json.dumps(document, ensure_ascii=False) + "\n")

print("Количество городов:", len(rows))

conn.close()

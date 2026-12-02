# Q3: Read users from a CSV file -> insert into SQLite
import csv
import sqlite3

conn = sqlite3.connect("users.db")
conn.execute("""CREATE TABLE IF NOT EXISTS users (
                   id INTEGER PRIMARY KEY,
                   name TEXT NOT NULL,
                   email TEXT UNIQUE NOT NULL)""")

added, skipped = 0, 0
with open("users.csv") as f:
    for row in csv.DictReader(f):
        name, email = row["name"].strip(), row["email"].strip().lower()
        if not name or "@" not in email:        # basic check
            skipped += 1
            continue
        cur = conn.execute("INSERT OR IGNORE INTO users (name, email) VALUES (?, ?)", (name, email))
        if cur.rowcount == 1:
            added += 1
        else:
            skipped += 1                          # duplicate email

conn.commit()
print("Added:", added, "| Skipped:", skipped)
for row in conn.execute("SELECT * FROM users"):
    print(row)
conn.close()

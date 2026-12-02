# Q1: Fetch books from an API -> save in SQLite -> show them
import sqlite3
import requests

URL = "https://openlibrary.org/search.json?q=python+programming&limit=10"

# 1. Get the data from the API
data = requests.get(URL, timeout=10).json()

books = []
for item in data["docs"]:
    title = item.get("title")
    author = ", ".join(item.get("author_name", ["Unknown"]))
    year = item.get("first_publish_year")
    books.append((title, author, year))

# 2. Save it in SQLite (UNIQUE title+author = no duplicates if run again)
conn = sqlite3.connect("books.db")
conn.execute("""CREATE TABLE IF NOT EXISTS books (
                   title TEXT, author TEXT, year INTEGER,
                   UNIQUE(title, author))""")
conn.executemany("INSERT OR IGNORE INTO books VALUES (?, ?, ?)", books)
conn.commit()

# 3. Display what is stored
for title, author, year in conn.execute("SELECT * FROM books ORDER BY year"):
    print(f"{year} | {title[:40]} | {author[:30]}")
conn.close()

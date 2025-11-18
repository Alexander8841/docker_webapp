import csv
import sqlite3
import os

conn = sqlite3.connect("../data/db_volume.sqlite3")
cur = conn.cursor()

# Создаем таблицы
cur.execute("DROP TABLE IF EXISTS books")
cur.execute("""
CREATE TABLE books (
    id INTEGER PRIMARY KEY,
    title TEXT,
    author TEXT
)
""")
cur.execute("DROP TABLE IF EXISTS reviews")
cur.execute("""
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    book_id INTEGER,
    rating INTEGER,
    review_text TEXT,
    created_at TEXT
)
""")


# Загружаем books.csv
with open("books.csv", encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute(
            "INSERT INTO books (id, title, author) VALUES (?, ?, ?)",
            (row["id"], row["title"], row["author"])
        )

# Загружаем reviews.csv
with open("reviews.csv", encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute(
            "INSERT INTO reviews (id, book_id, rating, review_text, created_at) VALUES (?, ?, ?, ?, ?)",
            (row["id"], row["book_id"], row["rating"], row["review_text"], row["created_at"])
        )

conn.commit()
conn.close()





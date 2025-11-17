import csv
import sqlite3
import os

db_path = os.path.join(os.getcwd(), "database.sqlite")

conn = sqlite3.connect(db_path)
cur = conn.cursor()

# Чистим таблицы
cur.execute("DELETE FROM reviews")
cur.execute("DELETE FROM books")

# Загружаем books.csv
with open("data/books.csv", encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute(
            "INSERT INTO books (id, title, author) VALUES (?, ?, ?)",
            (row["id"], row["title"], row["author"])
        )

# Загружаем reviews.csv
with open("data/reviews.csv", encoding='utf-8') as f:
    reader = csv.DictReader(f)
    for row in reader:
        cur.execute(
            "INSERT INTO reviews (id, book_id, rating, review_text, created_at) VALUES (?, ?, ?, ?, ?)",
            (row["id"], row["book_id"], row["rating"], row["review_text"], row["created_at"])
        )

conn.commit()
conn.close()





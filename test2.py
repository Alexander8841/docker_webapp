import sqlite3

conn = sqlite3.connect("data/db_bindmount.sqlite3")
cur = conn.cursor()

cur.execute('SELECT * FROM reviews WHERE book_id = 1 ORDER BY created_at DESC LIMIT 5')

for row in cur.fetchall():
    print(row)

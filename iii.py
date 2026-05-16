import requests
from bs4 import BeautifulSoup
import sqlite3


conn = sqlite3.connect("books.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT
)
""")

cursor.execute("DELETE FROM books")

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

all_books = []

for page in range(1, 51):

    url = base_url.format(page)

    print(f"Парсимо сторінку {page}...")

    response = requests.get(url)

    if response.status_code != 200:
        print(f"Помилка при відкритті сторінки {page}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")

    for book in books:

        title = book.h3.a["title"]

        all_books.append((title,))



cursor.executemany(
    "INSERT INTO books (title) VALUES (?)",
    all_books
)

conn.commit()


cursor.execute("SELECT COUNT(*) FROM books")
count = cursor.fetchone()[0]

print("\n==============================")
print(f"Успішно збережено {count} книг у books.db")
print("==============================\n")

cursor.execute("SELECT * FROM books LIMIT 10")

for row in cursor.fetchall():
    print(row)

conn.close()
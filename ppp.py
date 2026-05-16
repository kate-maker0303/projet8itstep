import sqlite3
weather_data = [
    ("2026-05-16 00:00:00", 13),
    ("2026-05-16 03:00:00", 13),
    ("2026-05-16 06:00:00", 13),
    ("2026-05-16 09:00:00", 18),
    ("2026-05-16 12:00:00", 20),
    ("2026-05-16 15:00:00", 22),
    ("2026-05-16 18:00:00", 20),
    ("2026-05-16 21:00:00", 18)
]
conn = sqlite3.connect("weather.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS weather_temperature (
    datetime TEXT,
    temperature_c INTEGER
)
""")

cursor.execute("DELETE FROM weather_temperature")

cursor.executemany("""
INSERT INTO weather_temperature (datetime, temperature_c)
VALUES (?, ?)
""", weather_data)

conn.commit()

cursor.execute("SELECT * FROM weather_temperature")

print("Дані у базі:")
for row in cursor.fetchall():
    print(f"Дата/час: {row[0]} | Температура: {row[1]}°C")

conn.close()

print("\nБаза даних weather.db успішно створена.")
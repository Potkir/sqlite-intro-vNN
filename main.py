import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

con.execute("""
CREATE TABLE IF NOT EXISTS competitions (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

data = [
    ("Весенний старт", "Бег", 12),
    ("Городская эстафета", "Бег", 24),
    ("Кубок новичков", "Бег", 18),
    ("Ночной полумарафон", "Бег", 36),
    ("Открытая вода", "Плавание", 15),
    ("Кубок дорожек", "Плавание", 28),
    ("Юниорский заплыв", "Плавание", 9),
    ("Осенний марафон", "Бег", 52),
]

count = con.execute("SELECT COUNT(*) FROM competitions").fetchone()[0]
if count == 0:
    con.executemany(
        "INSERT INTO competitions (name, category, value) VALUES (?, ?, ?)",
        data,
    )
    con.commit()


def show(title, rows):
    print(f"\n{title}")
    print("id | name | category | value")
    for row in rows:
        print(" | ".join(str(item) for item in row))


show("Все записи", con.execute(
    "SELECT * FROM competitions ORDER BY id"
).fetchall())

chosen_category = "Бег"
show("Категория: Бег", con.execute(
    "SELECT * FROM competitions WHERE category = ? ORDER BY id",
    (chosen_category,),
).fetchall())

threshold = 20
show("Число участников больше 20", con.execute(
    "SELECT * FROM competitions WHERE value > ? ORDER BY id",
    (threshold,),
).fetchall())

show("Сортировка по числу участников (убывание)", con.execute(
    "SELECT * FROM competitions ORDER BY value DESC, id ASC"
).fetchall())

record_id = 3
new_value = 21
con.execute(
    "UPDATE competitions SET value = ? WHERE id = ?",
    (new_value, record_id),
)
con.commit()
print("\nПосле изменения value у id=3:")
print(con.execute(
    "SELECT * FROM competitions WHERE id = ?",
    (record_id,),
).fetchone())

delete_id = 7
con.execute("DELETE FROM competitions WHERE id = ?", (delete_id,))
con.commit()
show("После удаления записи id=7", con.execute(
    "SELECT * FROM competitions ORDER BY id"
).fetchall())

con.close()

import sqlite3
from pathlib import Path

folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")

con.execute("""
CREATE TABLE IF NOT EXISTS printers (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")

data = [
    ("HP LaserJet Pro M404", "Лазерный", 38),
    ("Canon i-SENSYS LBP6030", "Лазерный", 18),
    ("Brother HL-L2300DR", "Лазерный", 30),
    ("Xerox Phaser 3020", "Лазерный", 20),
    ("Epson L805", "Струйный", 15),
    ("Canon PIXMA TS3340", "Струйный", 9),
    ("Kyocera ECOSYS P2040dn", "Лазерный", 40),
    ("Epson EcoTank M1100", "Струйный", 14),
]

count = con.execute("SELECT COUNT(*) FROM printers").fetchone()[0]
if count == 0:
    con.executemany(
        "INSERT INTO printers (name, category, value) VALUES (?, ?, ?)",
        data,
    )
    con.commit()

print("Все записи:")
for row in con.execute("SELECT * FROM printers ORDER BY id"):
    print(row)

print("\nКатегория 'Лазерный':")
for row in con.execute(
    "SELECT * FROM printers WHERE category = ?", ("Лазерный",)
):
    print(row)

print("\nСкорость больше 20 стр/мин:")
for row in con.execute("SELECT * FROM printers WHERE value > ?", (20,)):
    print(row)

print("\nСортировка по скорости (DESC):")
for row in con.execute(
    "SELECT * FROM printers ORDER BY value DESC, id ASC"
):
    print(row)

record_id = 2
new_value = 25
con.execute(
    "UPDATE printers SET value = ? WHERE id = ?", (new_value, record_id)
)
con.commit()
print("\nПосле изменения id =", record_id, ":")
print(con.execute(
    "SELECT * FROM printers WHERE id = ?", (record_id,)
).fetchone())

record_id = 6
con.execute("DELETE FROM printers WHERE id = ?", (record_id,))
con.commit()
print("\nПосле удаления id =", record_id, ":")
for row in con.execute("SELECT * FROM printers ORDER BY id"):
    print(row)

con.close()

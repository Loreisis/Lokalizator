from database import init_db, add_room, add_eq, get_db_connection

init_db()

rooms = [
    "BO",
    "SOR",
    "OIT",
    "OITD",

]

for room in rooms:
    connection = get_db_connection()

    connection.execute(
        "INSERT OR IGNORE INTO rooms (name) VALUES (?)",
        (room,)
    )

    connection.commit()
    connection.close()

connection = get_db_connection()

room_ids = {}

for room in rooms:
    result = connection.execute(
        "SELECT id FROM rooms WHERE name = ?",
        (room,)
    ).fetchone()

    room_ids[room] = result["id"]

connection.close()

eq = [
    ("SimMan SOR", "SOR"),
    ("SimMan BO", "BO"),
    ("SimJunior", "OITD"),
    ("SimJunior", "OITD"),
    ("MegaCode Zbisław", "BO"),
    ("MegaCode Krzysiek", "OIT")
]

for name, room in eq:
    add_eq(name, room_ids[room])

print("Dodano dane testowe")
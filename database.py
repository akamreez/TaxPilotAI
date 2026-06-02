import sqlite3

connection = sqlite3.connect(
    "taxpilot.db",
    check_same_thread=False
)

cursor = connection.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS reports(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    state_revenue TEXT,
    nexus_states TEXT
)
""")

connection.commit()
import sqlite3

conn = sqlite3.connect("events.db")
conn.execute("""
CREATE TABLE events (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,        -- np. "Wesele – Gdańsk"
    start DATE NOT NULL,        -- data imprezy
    end DATE,                   -- opcjonalnie data zakończenia
    imie TEXT,
    email TEXT,
    telefon TEXT,
    miejsce TEXT,
    rodzaj TEXT,
    uwagi TEXT
)
""")
conn.commit()
conn.close()

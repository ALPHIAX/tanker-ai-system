import sqlite3
import os

DIR_PATH = os.path.dirname(os.path.realpath(__file__))
DB_PATH = os.path.join(DIR_PATH, "tanker_data.db")
SCHEMA_PATH = os.path.join(DIR_PATH, "schema.sql")

def init_db():
    with open(SCHEMA_PATH, "r") as f:
        schema = f.read()
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.executescript(schema)
    conn.commit()
    conn.close()
    print("Database initialized successfully.")

if __name__ == "__main__":
    init_db()
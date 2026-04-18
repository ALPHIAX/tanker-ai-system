from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# 🔹 Data Model
class Tanker(BaseModel):
    tanker_id: str
    expected: float
    actual: float

# 🔹 Storage (temporary)
tankers = []
alerts = []

# 🔹 Home API
@app.get("/")
def home():
    return {"message": "Backend Running"}

# 🔥 Main Process API
@app.post("/api/telemetry")
def telemetry(data: dict):
    tanker_id = data["tanker_id"]
    expected = data["expected_volume"]
    actual = data["actual_volume"]

    loss = expected - actual
    percent = loss / expected

    if percent > 0.1:
        status = "fraud"
    else:
        status = "normal"
    import sqlite3
    from db import DB_PATH

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tankers (tanker_id, expected, actual, status) VALUES (?, ?, ?, ?)",
        (tanker_id, expected, actual, status)
    )

    conn.commit()
    conn.close()    

    return {
        "tanker_id": tanker_id,
        "status": status,
        "loss_percent": percent * 100
    }


# 🔹 Get all alerts
@app.get("/alerts")
def get_alerts():
    return alerts

# 🔹 Get all tankers
@app.get("/tankers")
def get_tankers():
    return tankers

# 🔹 Add tanker manually
@app.post("/add-tanker")
def add_tanker(data: dict):
    tanker = {
        "tanker_id": data["tanker_id"],
        "expected": data["expected"],
        "actual": data["actual"]
    }

    tankers.append(tanker)
    return {"message": "Tanker added successfully"}

# 🔹 Simple detect API
@app.post("/detect")
def detect(data: dict):
    expected = data["expected"]
    actual = data["actual"]

    loss = expected - actual
    percent = loss / expected

    if percent > 0.1:
        status = "fraud"
    else:
        status = "normal"

    return {
        "status": status,
        "loss_percent": percent * 100
    }
@app.get("/alerts")
def get_alerts():
    import sqlite3
    from db import DB_PATH

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tankers WHERE status='fraud'")
    data = cursor.fetchall()

    conn.close()
    return data
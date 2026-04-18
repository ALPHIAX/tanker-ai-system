CREATE TABLE IF NOT EXISTS delivery_logs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    tanker_id TEXT NOT NULL,
    expected_volume INTEGER NOT NULL,
    actual_volume INTEGER NOT NULL,
    unload_duration_minutes INTEGER NOT NULL,
    status TEXT NOT NULL,
    timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
);
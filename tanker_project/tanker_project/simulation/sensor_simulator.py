import random
import time
import json

def simulate_water_flow(tanker_id, expected_volume):
    print(f"--- Incoming Delivery ---")
    print(f"Tanker {tanker_id} connected. Expected: {expected_volume}L")
    
    actual_volume = expected_volume - random.choice([0, 0, 50, 500, 1500]) 
    unload_duration = random.randint(5, 15)
    
    payload = {
        "tanker_id": tanker_id,
        "expected_volume": expected_volume,
        "actual_volume": actual_volume,
        "unload_duration_minutes": unload_duration
    }
    
    print(f"Streaming data payload: \n{json.dumps(payload, indent=2)}\n")
    
    # requests.post("http://localhost:8000/api/telemetry", json=payload)

if __name__ == "__main__":
    simulate_water_flow("TNK101", 10000)
    time.sleep(1)
    simulate_water_flow("TNK102", 10000)
    time.sleep(1)
    simulate_water_flow("TNK103", 5000)
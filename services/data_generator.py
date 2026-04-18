import pandas as pd
import random

def generate_data(n=1000):
    data = []

    for i in range(n):
        tanker_id = f"TNK{100 + i}"

        expected_duration = 10

        # Normal ya suspicious decide karo
        actual_duration = random.choice([
            random.randint(9, 11),   # normal
            random.randint(5, 8),    # suspicious
            random.randint(2, 4)     # fraud type
        ])

        entry_hour = random.randint(8, 20)
        entry_time = f"{entry_hour}:00"
        exit_time = f"{entry_hour}:{actual_duration:02d}"

        volume = random.choice([8000, 10000, 12000])

        data.append([
            tanker_id,
            entry_time,
            exit_time,
            expected_duration,
            actual_duration,
            volume
        ])

    df = pd.DataFrame(data, columns=[
        "tanker_id",
        "entry_time",
        "exit_time",
        "expected_duration",
        "actual_duration",
        "volume"
    ])

    return df


if __name__ == "__main__":
    df = generate_data(2000)   # 👈 change size here

    df.to_csv("../data/tanker_logs.csv", index=False)

    print("✅ Large dataset generated successfully!")
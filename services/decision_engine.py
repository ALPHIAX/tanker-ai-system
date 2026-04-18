import pandas as pd
from services.data_analysis import analyze_data
from services.anomaly_detection import train_model

def hybrid_decision(file_path):
    # Step 1: Get rule-based result
    df_data = analyze_data(file_path)

    # Step 2: Get AI result
    df_ai = train_model(file_path)

    # Step 3: Merge both results
    df_data['anomaly'] = df_ai['anomaly']

    # Step 4: Final decision logic
    def final_status(row):
        if row['status'] == "Highly Suspicious" and row['anomaly'] == -1:
            return "FRAUD CONFIRMED"
        elif row['status'] == "Suspicious" or row['anomaly'] == -1:
            return "CHECK REQUIRED"
        else:
            return "NORMAL"

    df_data['final_status'] = df_data.apply(final_status, axis=1)

    return df_data


if __name__ == "__main__":
    file_path = "../data/tanker_logs.csv"

    print("🚀 Running Hybrid System...\n")

    result = hybrid_decision(file_path)

    print(result.to_string())
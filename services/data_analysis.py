import pandas as pd

def analyze_data(file_path):
    # Step 1: Read CSV file
    df = pd.read_csv(file_path)

    # Step 2: Calculate deviation
    df['deviation'] = df['expected_duration'] - df['actual_duration']

    # Step 3: Apply logic for fraud detection
    def check_status(row):
        if row['deviation'] >= 5:
            return "Highly Suspicious"
        elif row['deviation'] >= 2:
            return "Suspicious"
        else:
            return "Normal"

    df['status'] = df.apply(check_status, axis=1)

    return df


# Main execution
if __name__ == "__main__":
    file_path = "../data/tanker_logs.csv"

    result = analyze_data(file_path)

    print("\n🚀 Tanker Analysis Result:\n")
    print(result.to_string())
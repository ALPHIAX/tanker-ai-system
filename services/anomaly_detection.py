import pandas as pd
from sklearn.ensemble import IsolationForest

def train_model(file_path):
    # Load dataset
    df = pd.read_csv(file_path)

    # Feature selection
    X = df[['actual_duration']]

    # Create model
    model = IsolationForest(contamination=0.3, random_state=42)

    # Train model
    model.fit(X)

    # Predict anomalies
    df['anomaly'] = model.predict(X)

    return df


if __name__ == "__main__":
    file_path = "../data/tanker_logs.csv"

    print("📂 Loading data...")

    result = train_model(file_path)

    print("\n🤖 AI Detection Result:\n")
    print(result.to_string())
import pandas as pd
from sklearn.ensemble import IsolationForest
import os
from config import FLOW_FEATURES, ANOMALY_RESULTS

def detect():

    if not os.path.exists(FLOW_FEATURES):
        print("❌ flow_features.csv not found")
        return

    df = pd.read_csv(FLOW_FEATURES)

    if df.empty:
        print("❌ No flow data")
        return

    features = [
        "packets_per_flow",
        "bytes_per_flow",
        "avg_packet_size",
        "flow_duration"
    ]

    X = df[features]

    model = IsolationForest(contamination=0.05, random_state=42)
    df["anomaly"] = model.fit_predict(X)

    df["anomaly"] = df["anomaly"].map({
        1: "Normal",
        -1: "Anomaly"
    })

    os.makedirs(os.path.dirname(ANOMALY_RESULTS), exist_ok=True)
    df.to_csv(ANOMALY_RESULTS, index=False)

    print("✅ anomaly_results.csv created")
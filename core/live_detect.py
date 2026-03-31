import pandas as pd
from sklearn.ensemble import IsolationForest

# Lightweight model for live detection
model = IsolationForest(contamination=0.05, random_state=42)

def detect_live_anomaly(df):

    if df is None or df.empty:
        return False, None

    if "packet_size" not in df.columns:
        return False, None

    # Use last 30 packets (fast)
    recent = df.tail(30).copy()

    X = recent[["packet_size"]]

    # Fit + predict
    preds = model.fit_predict(X)

    recent["anomaly"] = preds

    anomaly_count = (preds == -1).sum()

    # Threshold
    if anomaly_count > 2:
        return True, recent[recent["anomaly"] == -1]

    return False, None
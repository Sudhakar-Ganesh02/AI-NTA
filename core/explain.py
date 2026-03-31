import pandas as pd
import os
from config import ANOMALY_RESULTS, AI_RESULTS

def explain_anomalies():

    if not os.path.exists(ANOMALY_RESULTS):
        print("❌ anomaly_results.csv not found")
        return

    df = pd.read_csv(ANOMALY_RESULTS)

    anomalies = df[df["anomaly"] == "Anomaly"].copy()

    if anomalies.empty:
        anomalies.to_csv(AI_RESULTS, index=False)
        return

    def classify(row):
        if row["bytes_per_flow"] > 5000:
            return "Data Exfiltration"
        if row["packets_per_flow"] > 100:
            return "DDoS"
        if row["flow_duration"] < 0.5:
            return "Port Scan"
        return "Suspicious"

    def risk(row):
        score = 0
        if row["bytes_per_flow"] > 5000: score += 40
        if row["packets_per_flow"] > 100: score += 30
        if row["flow_duration"] < 0.5: score += 30
        return score

    anomalies["attack_type"] = anomalies.apply(classify, axis=1)
    anomalies["risk_score"] = anomalies.apply(risk, axis=1)

    anomalies.to_csv(AI_RESULTS, index=False)

    print("✅ AI explanation done")
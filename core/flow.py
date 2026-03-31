import pandas as pd
import os
from config import PACKET_FEATURES, FLOW_FEATURES

def create_flows():

    if not os.path.exists(PACKET_FEATURES):
        print("❌ packet_features.csv missing")
        return

    df = pd.read_csv(PACKET_FEATURES)

    if df.empty:
        print("❌ No data")
        return

    grouped = df.groupby(["src_ip", "dst_ip", "protocol"])

    flows = []

    for (src, dst, proto), group in grouped:
        flows.append({
            "src_ip": src,
            "dst_ip": dst,
            "protocol": proto,
            "packets_per_flow": len(group),
            "bytes_per_flow": group["packet_length"].sum(),
            "avg_packet_size": group["packet_length"].mean(),
            "flow_duration": group["timestamp"].max() - group["timestamp"].min()
        })

    flow_df = pd.DataFrame(flows)

    os.makedirs(os.path.dirname(FLOW_FEATURES), exist_ok=True)
    flow_df.to_csv(FLOW_FEATURES, index=False)

    print("✅ Flow features created")
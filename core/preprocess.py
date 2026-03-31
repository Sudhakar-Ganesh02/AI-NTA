import pandas as pd
import socket
import struct
from sklearn.preprocessing import StandardScaler   # ✅ FIXED
import os

def preprocess_data():

    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    file_path = os.path.join(BASE_DIR, "data", "outputs", "packet_features.csv")

    if not os.path.exists(file_path):
        print("❌ packet_features.csv not found")
        return

    df = pd.read_csv(file_path)

    # -------- CLEAN --------
    df.fillna(0, inplace=True)

    # -------- PROTOCOL ENCODE --------
    protocol_map = {
        "TCP": 1,
        "UDP": 2,
        "ICMP": 3,
        "OTHER": 0
    }
    df["protocol"] = df["protocol"].map(protocol_map)

    # -------- IP ENCODE --------
    def ip_to_int(ip):
        try:
            return struct.unpack("!I", socket.inet_aton(ip))[0]
        except:
            return 0

    df["src_ip"] = df["src_ip"].apply(ip_to_int)
    df["dst_ip"] = df["dst_ip"].apply(ip_to_int)

    # -------- DROP --------
    df.drop(columns=["flags"], inplace=True, errors="ignore")

    # -------- FEATURES --------
    features = [
        "src_ip",
        "dst_ip",
        "protocol",
        "packet_length",
        "src_port",
        "dst_port"
    ]

    X = df[features]

    # -------- NORMALIZE --------
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    output_path = os.path.join(BASE_DIR, "data", "outputs", "preprocessed_data.csv")

    preprocessed_df = pd.DataFrame(X_scaled, columns=features)
    preprocessed_df.to_csv(output_path, index=False)

    print("✅ Preprocessing completed")
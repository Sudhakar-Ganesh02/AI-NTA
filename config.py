import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DATA_DIR = os.path.join(BASE_DIR, "data")
RAW_DIR = os.path.join(DATA_DIR, "raw", "pcap_files")
OUTPUT_DIR = os.path.join(DATA_DIR, "outputs")

# FILES
PACKET_FEATURES = os.path.join(OUTPUT_DIR, "packet_features.csv")
FLOW_FEATURES = os.path.join(OUTPUT_DIR, "flow_features.csv")
ANOMALY_RESULTS = os.path.join(OUTPUT_DIR, "anomaly_results.csv")
AI_RESULTS = os.path.join(OUTPUT_DIR, "ai_explained_anomalies.csv")
LIVE_FILE = os.path.join(OUTPUT_DIR, "live_packets.csv")

# CREATE FOLDERS
os.makedirs(RAW_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
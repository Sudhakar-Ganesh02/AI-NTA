import pandas as pd
import os
from scapy.all import rdpcap, IP, TCP, UDP
from config import RAW_DIR, PACKET_FEATURES


def extract():

    # -------- GET PCAP FILE --------
    pcap_files = [
        os.path.join(RAW_DIR, f)
        for f in os.listdir(RAW_DIR)
        if f.endswith(".pcap")
    ]

    if not pcap_files:
        print("❌ No PCAP files found")
        return

    latest_pcap = max(pcap_files, key=os.path.getmtime)
    print(f"📡 Using PCAP: {latest_pcap}")

    # -------- READ PCAP SAFELY --------
    try:
        packets = rdpcap(latest_pcap)
    except Exception as e:
        print("❌ Error reading PCAP:", e)
        return

    if len(packets) == 0:
        print("❌ No packets in PCAP")
        return

    data = []

    # -------- EXTRACT FEATURES --------
    for pkt in packets:

        if IP in pkt:

            record = {
                "timestamp": pkt.time,
                "src_ip": pkt[IP].src,
                "dst_ip": pkt[IP].dst,
                "protocol": pkt[IP].proto,
                "packet_length": len(pkt),
                "src_port": 0,
                "dst_port": 0
            }

            # ✅ TCP
            if pkt.haslayer(TCP):
                record["src_port"] = pkt[TCP].sport
                record["dst_port"] = pkt[TCP].dport

            # ✅ UDP
            elif pkt.haslayer(UDP):
                record["src_port"] = pkt[UDP].sport
                record["dst_port"] = pkt[UDP].dport

            data.append(record)

    # -------- CHECK DATA --------
    if not data:
        print("❌ No valid IP packets found")
        return

    df = pd.DataFrame(data)

    # 🔥 DEBUG (VERY IMPORTANT)
    print("✅ Columns Generated:", df.columns.tolist())

    # -------- SAVE --------
    os.makedirs(os.path.dirname(PACKET_FEATURES), exist_ok=True)
    df.to_csv(PACKET_FEATURES, index=False)

    print("✅ Packet features saved successfully")
    print(df.head())
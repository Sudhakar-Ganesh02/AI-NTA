import sys
import os

# 🔥 FIX PATH
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scapy.all import sniff, PcapWriter, IP, TCP, UDP
from datetime import datetime
import pandas as pd
import time
from config import RAW_DIR, LIVE_FILE

# -------- CREATE PCAP FILE --------
filename = f"capture_{datetime.now().strftime('%H%M%S')}.pcap"
pcap_path = os.path.join(RAW_DIR, filename)

pcap_writer = PcapWriter(pcap_path, append=True, sync=True)


# -------- MAIN FUNCTION --------
def start_capture():

    def packet_handler(packet):

        # ✅ SAVE RAW PACKET
        pcap_writer.write(packet)

        # ✅ PROCESS ONLY IP PACKETS
        if IP in packet:

            data = {
                "src_ip": packet[IP].src,
                "dst_ip": packet[IP].dst,
                "packet_size": len(packet),
                "timestamp": time.time(),
                "src_port": 0,
                "dst_port": 0
            }

            # ✅ TCP
            if packet.haslayer(TCP):
                data["src_port"] = packet[TCP].sport
                data["dst_port"] = packet[TCP].dport

            # ✅ UDP
            elif packet.haslayer(UDP):
                data["src_port"] = packet[UDP].sport
                data["dst_port"] = packet[UDP].dport

            # ✅ SAVE TO CSV
            df = pd.DataFrame([data])

            df.to_csv(
                LIVE_FILE,
                mode="a",
                header=not os.path.exists(LIVE_FILE),
                index=False
            )

    # -------- START SNIFFING --------
    print("📡 Capturing packets for 10 seconds...")
    sniff(prn=packet_handler, timeout=10, store=False)

    print("✅ Capture completed:", pcap_path)
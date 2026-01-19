from scapy.all import sniff
from scapy.layers.inet import IP, TCP
from datetime import datetime

SUSPICIOUS_IPS = ["192.168.1.100"]

def log_event(message):
    with open("report.txt", "a") as file:
        file.write(message + "\n")

def analyze_packet(packet):
    if packet.haslayer(IP):
        src = packet[IP].src
        dst = packet[IP].dst

        if src in SUSPICIOUS_IPS:
            alert = f"[ALERT] Suspicious IP detected: {src} -> {dst}"
            print(alert)
            log_event(alert)

        if packet.haslayer(TCP) and packet[TCP].flags == "S":
            scan = f"[WARNING] Possible Port Scan from {src}"
            print(scan)
            log_event(scan)

print("Starting Packet Analysis Tool...")
print("Press CTRL+C to stop.\n")

sniff(prn=analyze_packet, store=False)

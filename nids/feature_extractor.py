"""Extract simple bidirectional flow features from an authorized PCAP."""
from scapy.all import PcapReader, IP, TCP, UDP, ICMP

def extract_flows(pcap_path):
    flows = {}
    with PcapReader(str(pcap_path)) as reader:
        for pkt in reader:
            if IP not in pkt:
                continue
            ip = pkt[IP]
            proto, sport, dport = "OTHER", 0, 0
            if TCP in pkt:
                proto, sport, dport = "TCP", int(pkt[TCP].sport), int(pkt[TCP].dport)
            elif UDP in pkt:
                proto, sport, dport = "UDP", int(pkt[UDP].sport), int(pkt[UDP].dport)
            elif ICMP in pkt:
                proto = "ICMP"
            a, b = sorted([(ip.src, sport), (ip.dst, dport)])
            key = (a[0], b[0], proto, a[1], b[1])
            ts = float(pkt.time)
            row = flows.setdefault(key, {"src_ip":a[0], "dst_ip":b[0], "protocol":proto,
                "src_port":a[1], "dst_port":b[1], "packets":0, "bytes":0,
                "start":ts, "end":ts, "ports":set()})
            row["packets"] += 1
            row["bytes"] += len(pkt)
            row["start"] = min(row["start"], ts)
            row["end"] = max(row["end"], ts)
            if proto in ("TCP", "UDP"):
                row["ports"].add(dport)
    result = []
    for r in flows.values():
        duration = max(r["end"] - r["start"], 0.001)
        result.append({"src_ip":r["src_ip"], "dst_ip":r["dst_ip"], "protocol":r["protocol"],
            "src_port":r["src_port"], "dst_port":r["dst_port"], "packets":r["packets"],
            "bytes":r["bytes"], "duration_sec":round(duration,4),
            "packets_per_sec":round(r["packets"]/duration,4),
            "bytes_per_sec":round(r["bytes"]/duration,4), "unique_dst_ports":len(r["ports"])})
    return result

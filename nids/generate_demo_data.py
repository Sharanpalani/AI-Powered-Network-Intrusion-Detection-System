"""Create synthetic flow records locally; no packets are transmitted."""
from pathlib import Path
import random
import pandas as pd

random.seed(7)
rows = []
for i in range(90):
    packets = random.randint(2, 25)
    duration = round(random.uniform(1, 30), 3)
    size = packets * random.randint(60, 900)
    rows.append({"src_ip":"192.0.2.10", "dst_ip":f"198.51.100.{i%20+1}",
        "protocol":random.choice(["TCP","UDP"]), "src_port":random.randint(20000,60000),
        "dst_port":random.choice([53,80,443,123]), "packets":packets, "bytes":size,
        "duration_sec":duration, "packets_per_sec":round(packets/duration,4),
        "bytes_per_sec":round(size/duration,4), "unique_dst_ports":random.randint(1,3)})
rows.append({"src_ip":"192.0.2.99","dst_ip":"198.51.100.77","protocol":"TCP",
    "src_port":50123,"dst_port":1,"packets":900,"bytes":90000,"duration_sec":5,
    "packets_per_sec":180,"bytes_per_sec":18000,"unique_dst_ports":18})
Path("data").mkdir(exist_ok=True)
pd.DataFrame(rows).to_csv("data/demo_flows.csv", index=False)
print("Created data/demo_flows.csv using synthetic data (no network traffic sent).")

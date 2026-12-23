import argparse
from pathlib import Path
import pandas as pd
from nids.feature_extractor import extract_flows

p = argparse.ArgumentParser(description="Analyze an authorized PCAP file")
p.add_argument("--pcap", required=True)
p.add_argument("--output", required=True)
a = p.parse_args()
rows = extract_flows(a.pcap)
Path(a.output).parent.mkdir(parents=True, exist_ok=True)
pd.DataFrame(rows).to_csv(a.output, index=False)
print(f"Extracted {len(rows)} flows to {a.output}")

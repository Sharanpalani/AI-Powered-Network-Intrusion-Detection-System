# AI-Powered Network Intrusion Detection System (NIDS)

A defensive, beginner-friendly mini project for Windows 11 and Python 3.13. It analyzes authorized PCAP files, extracts flow features, applies explainable traffic rules, and uses scikit-learn Isolation Forest to flag unusual flows.

**Safety:** Analyze only packet captures from networks you own or are explicitly authorized to monitor. This project does not exploit, scan, block, or attack systems.

## Features
- Offline PCAP analysis using Scapy
- Flow features: protocol, packet count, bytes, duration, packet/byte rates, port diversity
- Rule-based indicators for unusually high traffic rates and destination-port diversity
- Unsupervised anomaly scoring with Isolation Forest
- CSV reports and Streamlit dashboard
- Synthetic demo data that sends no network packets

## Architecture
PCAP / synthetic data -> Scapy parser -> flow features -> rules + Isolation Forest -> CSV / dashboard

## Setup (Windows 11)
```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m nids.generate_demo_data
python -m nids.detector --input data/demo_flows.csv --output reports/demo_alerts.csv
streamlit run app.py
```
Open the local URL printed by Streamlit, usually http://localhost:8501.

## Analyze an authorized PCAP
Put your PCAP in `data/`:
```powershell
python -m nids.analyze_pcap --pcap data/my_capture.pcap --output reports/flows.csv
python -m nids.detector --input reports/flows.csv --output reports/alerts.csv
```

## Limitations
Educational prototype only. Anomaly scores are not proof of an attack. The model is trained on the supplied dataset, and thresholds need tuning against representative traffic. Encrypted payloads are not decrypted.

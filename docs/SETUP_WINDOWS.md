# Setup – Windows 11 / Python 3.13

1. Install Python 3.13 from https://www.python.org/downloads/windows/ and enable Add Python to PATH.
2. Extract the project ZIP and open PowerShell in the project folder.
3. Run:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If activation is blocked in this terminal, run `Set-ExecutionPolicy -Scope Process Bypass` and activate again.

## Safe demo
```powershell
python -m nids.generate_demo_data
python -m nids.detector --input data/demo_flows.csv --output reports/demo_alerts.csv
streamlit run app.py
```
Open the local URL printed in the terminal (normally http://localhost:8501).

## Authorized PCAP analysis
Save a PCAP you are allowed to inspect in `data/`, then run:
```powershell
python -m nids.analyze_pcap --pcap data/my_capture.pcap --output reports/flows.csv
python -m nids.detector --input reports/flows.csv --output reports/alerts.csv
```
For capture, Wireshark/Npcap may be used on your own lab network. Offline PCAP analysis does not require live capture privileges.

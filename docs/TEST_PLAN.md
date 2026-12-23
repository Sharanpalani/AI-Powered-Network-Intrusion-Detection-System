# Test Plan

| ID | Test | Command | Expected evidence |
|---|---|---|---|
| T01 | Install dependencies | `pip install -r requirements.txt` | Successful installation |
| T02 | Generate demo data | `python -m nids.generate_demo_data` | `data/demo_flows.csv` |
| T03 | Run detector | `python -m nids.detector --input data/demo_flows.csv --output reports/demo_alerts.csv` | CSV report and summary |
| T04 | Launch dashboard | `streamlit run app.py` | Dashboard at local URL |
| T05 | Unit tests | `pytest -q` | Passing tests |
| T06 | PCAP analysis | `python -m nids.analyze_pcap --pcap data/my_capture.pcap --output reports/flows.csv` | Flow CSV |

Capture genuine screenshots of the terminal, dashboard and test output. Do not report synthetic demo results as detection of a real attack. Validate every flagged flow; unusual does not necessarily mean malicious.

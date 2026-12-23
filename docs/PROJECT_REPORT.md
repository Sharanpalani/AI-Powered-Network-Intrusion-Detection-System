# Mini Project Report

## Title
AI-Powered Network Intrusion Detection System (NIDS)

## Abstract
This project builds an educational NIDS prototype that analyzes authorized packet captures. It extracts flow-level features including packet count, bytes, duration, packet rate, byte rate, protocol and destination-port diversity. Rule-based checks and an Isolation Forest model identify traffic patterns that may warrant investigation. Results are exported to CSV and displayed in a Streamlit dashboard. Synthetic data allows safe testing without transmitting network packets.

## Objectives
- Parse authorized PCAP files.
- Aggregate IP packets into simplified bidirectional flows.
- Extract numerical traffic features.
- Apply rule-based checks and unsupervised anomaly scoring.
- Display and export results.
- Validate the workflow using synthetic data.

## Technologies
Python 3.13, Scapy, pandas, scikit-learn, Isolation Forest, Streamlit, pytest, Windows 11.

## Methodology
PCAP input -> packet parsing -> flow aggregation -> feature extraction -> rule checks and Isolation Forest -> analyst review and CSV report.

## Starter detection rules
Flag packet rates above 30 packets/second, byte rates above 1,000,000 bytes/second, or at least 10 distinct destination ports. Isolation Forest uses an initial contamination setting of 8%. These are demonstration values and require tuning against representative traffic.

## Limitations
This is not production-grade protection. Statistical outliers are not proof of attacks. Model results depend on the supplied dataset. The prototype does not decrypt encrypted traffic, block connections, or perform automatic response.

## Future enhancements
Use labeled datasets, measure precision/recall, tune thresholds, add protocol-aware features, and add an optional authorized live-capture module.

## References
- https://scapy.readthedocs.io/
- https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html
- https://docs.streamlit.io/
- https://www.wireshark.org/docs/

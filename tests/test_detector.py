import pandas as pd
from nids.detector import detect

def sample(rate=5):
    return pd.DataFrame([{"src_ip":"192.0.2.1","dst_ip":"198.51.100.1","protocol":"TCP",
        "src_port":50000,"dst_port":443,"packets":10,"bytes":5000,"duration_sec":2,
        "packets_per_sec":rate,"bytes_per_sec":2500,"unique_dst_ports":1}])

def test_detector_returns_alert_column():
    assert "alert" in detect(sample()).columns

def test_high_packet_rate_rule():
    assert bool(detect(sample(100)).iloc[0].rule_alert)

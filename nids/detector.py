"""Rule-based and Isolation Forest flow anomaly detection."""
import argparse
from pathlib import Path
import pandas as pd
from sklearn.ensemble import IsolationForest

FEATURES = ["packets", "bytes", "duration_sec", "packets_per_sec", "bytes_per_sec", "unique_dst_ports"]

def detect(df, contamination=0.08):
    out = df.copy()
    if out.empty:
        for col in ["rule_alert", "ml_anomaly", "anomaly_score", "alert_reason", "alert"]:
            out[col] = []
        return out
    out["rule_alert"] = ((out.packets_per_sec > 30) | (out.bytes_per_sec > 1_000_000) | (out.unique_dst_ports >= 10))
    X = out[FEATURES].replace([float("inf"), -float("inf")], 0).fillna(0)
    if len(out) >= 5:
        model = IsolationForest(n_estimators=150, contamination=contamination, random_state=42)
        model.fit(X)
        out["ml_anomaly"] = model.predict(X) == -1
        out["anomaly_score"] = -model.score_samples(X)
    else:
        out["ml_anomaly"], out["anomaly_score"] = False, 0.0
    reasons = []
    for _, r in out.iterrows():
        tags = []
        if r.packets_per_sec > 30: tags.append("high packet rate")
        if r.bytes_per_sec > 1_000_000: tags.append("high byte rate")
        if r.unique_dst_ports >= 10: tags.append("many destination ports")
        if r.ml_anomaly: tags.append("ML outlier")
        reasons.append(", ".join(tags) if tags else "no indicator")
    out["alert_reason"] = reasons
    out["alert"] = out.rule_alert | out.ml_anomaly
    return out.sort_values(["alert", "anomaly_score"], ascending=[False, False])

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--input", required=True)
    p.add_argument("--output", required=True)
    a = p.parse_args()
    result = detect(pd.read_csv(a.input))
    Path(a.output).parent.mkdir(parents=True, exist_ok=True)
    result.to_csv(a.output, index=False)
    print(f"Analyzed {len(result)} flows; flagged {int(result.alert.sum())}. Saved {a.output}")

import pandas as pd
import streamlit as st
from pathlib import Path
from nids.detector import detect

st.set_page_config(page_title="AI-Powered NIDS", page_icon="🛡️", layout="wide")
st.title("🛡️ AI-Powered Network Intrusion Detection System")
st.caption("Educational defensive prototype. Analyze only traffic you are authorized to inspect.")
uploaded = st.file_uploader("Upload flow feature CSV", type=["csv"])
if uploaded:
    df = pd.read_csv(uploaded)
elif Path("data/demo_flows.csv").exists():
    df = pd.read_csv("data/demo_flows.csv")
else:
    st.info("Run: python -m nids.generate_demo_data")
    st.stop()
required = {"src_ip","dst_ip","protocol","packets","bytes","duration_sec","packets_per_sec","bytes_per_sec","unique_dst_ports"}
missing = required - set(df.columns)
if missing:
    st.error("Missing columns: " + ", ".join(sorted(missing)))
    st.stop()
result = detect(df)
a,b,c = st.columns(3)
a.metric("Flows analyzed", len(result))
b.metric("Flagged flows", int(result.alert.sum()))
c.metric("Rule alerts", int(result.rule_alert.sum()))
st.subheader("Detection results")
st.dataframe(result, use_container_width=True)
st.warning("Flagged flows are investigation leads, not confirmed attacks.")
st.download_button("Download CSV report", result.to_csv(index=False).encode(), "nids_report.csv", "text/csv")

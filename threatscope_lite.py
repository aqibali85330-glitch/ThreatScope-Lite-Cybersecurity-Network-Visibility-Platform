import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="ThreatScope Lite",
    page_icon="🛡️",
    layout="wide"
)

# Use your real current data
data = pd.DataFrame({
    "IP": [
        "78.104.75.36",
        "172.64.155.209",
        "104.18.33.206",
        "142.251.150.119"
    ],
    "Packets": [6184, 813, 419, 275],
    "Risk": ["High", "High", "Medium", "Low"]
})

st.title("🛡️ ThreatScope Lite")
st.caption("Python Network Threat Visibility Dashboard")

c1, c2, c3 = st.columns(3)

with c1:
    st.metric("🚨 High Risk", len(data[data["Risk"] == "High"]))

with c2:
    st.metric("🌐 Destinations", len(data))

with c3:
    st.metric("📦 Total Packets", int(data["Packets"].sum()))

left, right = st.columns([1, 1])

with left:
    st.subheader("🚨 Suspicious Destinations")
    st.dataframe(data, use_container_width=True, height=250)

with right:
    st.subheader("📈 Packet Volume")
    st.bar_chart(data.set_index("IP")["Packets"])

st.info(
    "Repeated high-volume encrypted destinations should be baselined across multiple captures "
    "to differentiate normal CDN traffic from suspicious long-lived communication."
)
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AtmoSync | Control Center",
    page_icon="🌡️",
    layout="wide"
)

# ---------------- CUSTOM DESIGN ----------------
st.markdown("""
<style>
.stApp {
    background: #0b1220;
    color: #e5edf7;
}
.block-container {
    max-width: 1500px;
    padding-top: 2rem;
}
[data-testid="stSidebar"] {
    background: #111c2e;
}
[data-testid="stSidebar"] * {
    color: #e5edf7;
}
h1, h2, h3 {
    color: #f1f5f9 !important;
}
p, label {
    color: #cbd5e1;
}
[data-testid="stMetric"] {
    background: #172438;
    border: 1px solid #263a54;
    padding: 18px;
    border-radius: 12px;
}
[data-testid="stMetricLabel"] {
    color: #94a3b8;
}
[data-testid="stMetricValue"] {
    color: #f8fafc;
    font-weight: 700;
}
[data-testid="stDataFrame"] {
    border: 1px solid #263a54;
    border-radius: 10px;
}
hr {
    border-color: #263a54;
}
</style>
""", unsafe_allow_html=True)


# ---------------- LOAD DATA ----------------
@st.cache_data
def load_data():
    data = pd.read_csv("data/processed/spoilage_risk_data.csv")

    required_columns = [
        "timestamp", "container_id", "product",
        "temperature_c", "humidity_pct",
        "vibration_g", "spoilage_risk"
    ]

    missing = [col for col in required_columns if col not in data.columns]

    if missing:
        raise ValueError(f"Missing columns in CSV: {missing}")

    data["timestamp"] = pd.to_datetime(
        data["timestamp"], errors="coerce"
    )

    for col in ["temperature_c", "humidity_pct", "vibration_g"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    return data.dropna(subset=["timestamp", "container_id"])


try:
    df = load_data()
except Exception as error:
    st.error(f"Unable to load sensor data: {error}")
    st.stop()

if df.empty:
    st.warning("No valid sensor readings available.")
    st.stop()


# ---------------- SIDEBAR ----------------
st.sidebar.title("🌡️ AtmoSync")
st.sidebar.caption("INDUSTRIAL MONITORING PLATFORM")
st.sidebar.divider()

st.sidebar.subheader("Control Center")

containers = ["All"] + sorted(
    df["container_id"].dropna().unique().tolist()
)

risks = ["All"] + sorted(
    df["spoilage_risk"].dropna().unique().tolist()
)

selected_container = st.sidebar.selectbox(
    "Select Container", containers
)

selected_risk = st.sidebar.selectbox(
    "Spoilage Risk", risks
)

st.sidebar.divider()
st.sidebar.info(
    "Monitoring simulated container sensor readings, "
    "environmental conditions and spoilage risk."
)

st.sidebar.caption("Data Mode: SIMULATION")


# ---------------- FILTER DATA ----------------
filtered_df = df.copy()

if selected_container != "All":
    filtered_df = filtered_df[
        filtered_df["container_id"] == selected_container
    ]

if selected_risk != "All":
    filtered_df = filtered_df[
        filtered_df["spoilage_risk"] == selected_risk
    ]

if filtered_df.empty:
    st.warning("No readings found for the selected filters.")
    st.stop()


# ---------------- HEADER ----------------
header_col1, header_col2 = st.columns([3, 1])

with header_col1:
    st.markdown("# 🌡️ AtmoSync")
    st.markdown("### Smart Cold-Chain Monitoring Center")
    st.caption(
        "Environmental Intelligence • Sensor Analytics • Spoilage Risk"
    )

with header_col2:
    st.markdown(
        "<div style='background:#12352e; padding:12px;"
        "border-radius:10px; text-align:center; margin-top:15px;'>"
        "<span style='color:#4ade80; font-weight:bold;'>● SYSTEM ONLINE</span>"
        "<br><span style='color:#a7f3d0; font-size:12px;'>SIMULATION MODE</span>"
        "</div>",
        unsafe_allow_html=True
    )

st.divider()


# ---------------- KPI METRICS ----------------
total_readings = len(filtered_df)
total_containers = filtered_df["container_id"].nunique()
avg_temperature = filtered_df["temperature_c"].mean()
avg_humidity = filtered_df["humidity_pct"].mean()
high_risk = (
    filtered_df["spoilage_risk"] == "High Risk"
).sum()

st.markdown("## 📊 Monitoring Overview")

k1, k2, k3, k4, k5 = st.columns(5)

k1.metric("Active Containers", total_containers)
k2.metric("Total Readings", f"{total_readings:,}")
k3.metric(
    "Avg Temperature",
    f"{avg_temperature:.1f} °C" if pd.notna(avg_temperature) else "N/A"
)
k4.metric(
    "Avg Humidity",
    f"{avg_humidity:.1f}%" if pd.notna(avg_humidity) else "N/A"
)
k5.metric("High-Risk Alerts", int(high_risk))

st.divider()


# ---------------- CONTAINER HEALTH ----------------
st.markdown("## 🚛 Container Health")

latest_data = (
    filtered_df.sort_values("timestamp")
    .groupby("container_id")
    .tail(1)
    .sort_values("container_id")
)

card_columns = st.columns(3)

for index, (_, row) in enumerate(latest_data.iterrows()):
    with card_columns[index % 3]:
        risk = str(row["spoilage_risk"])

        if risk == "High Risk":
            status_color = "#f87171"
            status_text = "HIGH RISK"
        elif risk == "Low Risk":
            status_color = "#4ade80"
            status_text = "LOW RISK"
        else:
            status_color = "#fbbf24"
            status_text = risk.upper()

        temp = row["temperature_c"]
        humidity = row["humidity_pct"]
        vibration = row["vibration_g"]

        with st.container(border=True):
            st.markdown(f"### {row['container_id']}")
            st.markdown(
                f"<span style='color:{status_color}; font-weight:bold;'>"
                f"● {status_text}</span>",
                unsafe_allow_html=True
            )
            st.caption(f"Product: {row['product']}")
            st.metric(
                "Temperature",
                f"{temp:.1f} °C" if pd.notna(temp) else "N/A"
            )
            st.write(
                f"💧 Humidity: **{humidity:.1f}%**"
                if pd.notna(humidity) else "💧 Humidity: N/A"
            )
            st.write(
                f"〰️ Vibration: **{vibration:.2f} g**"
                if pd.notna(vibration) else "〰️ Vibration: N/A"
            )
            st.caption(
                f"Last reading: {row['timestamp'].strftime('%d %b %Y, %H:%M:%S')}"
            )

st.divider()


# ---------------- ANALYTICS ----------------
st.markdown("## 📈 Environmental Analytics")

chart_left, chart_right = st.columns(2)

with chart_left:
    st.markdown("### 🌡️ Temperature Trends")

    temperature_chart = filtered_df.pivot_table(
        index="timestamp",
        columns="container_id",
        values="temperature_c",
        aggfunc="mean"
    ).sort_index()

    st.line_chart(temperature_chart, height=320)

with chart_right:
    st.markdown("### ⚠️ Spoilage Risk Distribution")

    risk_counts = (
        filtered_df["spoilage_risk"]
        .value_counts()
        .rename_axis("Risk Level")
        .to_frame("Readings")
    )

    st.bar_chart(risk_counts, height=320)

st.markdown("### 💧 Humidity Monitoring")

humidity_chart = filtered_df.pivot_table(
    index="timestamp",
    columns="container_id",
    values="humidity_pct",
    aggfunc="mean"
).sort_index()

st.line_chart(humidity_chart, height=280)

st.divider()


# ---------------- ALERT CENTER ----------------
st.markdown("## 🚨 Smart Alert Center")

alerts = filtered_df[
    filtered_df["spoilage_risk"] == "High Risk"
].sort_values("timestamp", ascending=False)

if alerts.empty:
    st.success("No High Risk readings found in the selected data.")
else:
    st.warning(f"{len(alerts)} High Risk reading(s) detected.")

    st.dataframe(
        alerts[
            [
                "timestamp", "container_id", "product",
                "temperature_c", "humidity_pct", "spoilage_risk"
            ]
        ],
        width="stretch",
        hide_index=True
    )

st.divider()


# ---------------- SENSOR RECORDS ----------------
st.markdown("## 📋 Sensor Data Explorer")
st.caption("Latest sensor readings appear first.")

display_df = filtered_df.sort_values(
    "timestamp", ascending=False
).copy()

display_df["timestamp"] = display_df["timestamp"].dt.strftime(
    "%Y-%m-%d %H:%M:%S"
)

st.dataframe(
    display_df,
    width="stretch",
    hide_index=True
)


# ---------------- DOWNLOAD REPORT ----------------
st.markdown("## 📥 Export Monitoring Report")

csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download Sensor Report (CSV)",
    data=csv_data,
    file_name="atmosync_monitoring_report.csv",
    mime="text/csv"
)

st.divider()

st.caption(
    "AtmoSync | Smart Micro-Climate Analytics | "
    "Demonstration using simulated sensor data"
)

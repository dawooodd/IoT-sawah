"""Streamlit monitoring dashboard for Smart Agriculture IoT Sawah."""

from __future__ import annotations

import streamlit as st

from iot_sawah.analytics import detect_sensor_anomalies, summarize_daily_telemetry
from iot_sawah.simulator import generate_paddy_telemetry

st.set_page_config(page_title="IoT Sawah — Smart Agriculture Analytics", layout="wide")
st.title("🌾 Smart Agriculture IoT Sawah — Pantau Air & Deteksi Anomali Lahan")
st.caption(
    "Analisis data sensor kelembapan tanah, tinggi air, pH & cuaca "
    "untuk membantu petani menghemat air irigasi."
)

days = st.sidebar.slider("Rentang Simulasi Data Sensor (Hari)", 7, 60, 30)
z_th = st.sidebar.slider("Sensitivitas Deteksi Anomali (Z-Score)", 2.0, 4.0, 3.0, 0.2)

raw = generate_paddy_telemetry(days=days)
analyzed = detect_sensor_anomalies(raw, z_threshold=z_th)
daily = summarize_daily_telemetry(analyzed)
latest = analyzed.iloc[-1]

c1, c2, c3, c4 = st.columns(4)
c1.metric("Kelembapan Tanah Terkini", f"{latest['soil_moisture_pct']:.1f}%")
c2.metric("Tinggi Air Sawah", f"{latest['water_level_cm']:.1f} cm")
c3.metric("Status Irigasi", str(latest["irrigation_status"]))
c4.metric("Jam Terdeteksi Anomali", int(analyzed["is_anomaly"].sum()))

st.info(f"💡 **Saran Saat Ini:** {latest['recommendation']}")
st.subheader("Tren Kelembapan Tanah & Tinggi Air per Jam")
st.line_chart(analyzed.set_index("timestamp")[["soil_moisture_pct", "water_level_cm"]])

st.subheader("Daftar Kejadian Anomali Sensor / Pompa Terdeteksi")
anom = analyzed[analyzed["is_anomaly"]][
    [
        "timestamp",
        "soil_moisture_pct",
        "water_level_cm",
        "soil_ph",
        "irrigation_status",
        "recommendation",
    ]
]
st.dataframe(anom, use_container_width=True)

st.subheader("Ringkasan Harian Lahan")
st.dataframe(daily, use_container_width=True)

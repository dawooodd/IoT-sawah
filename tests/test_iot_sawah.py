"""Offline unit tests for Smart Agriculture IoT Sawah analytics."""

from iot_sawah.analytics import (
    detect_sensor_anomalies,
    recommend_irrigation,
    summarize_daily_telemetry,
)
from iot_sawah.simulator import generate_paddy_telemetry


def test_irrigation_advisor_rules() -> None:
    st_dry, _ = recommend_irrigation(soil_moisture_pct=42.0, water_level_cm=1.0, rainfall_mm=0.0)
    assert st_dry == "IRIGASI_SEGERA"

    st_rain, _ = recommend_irrigation(soil_moisture_pct=45.0, water_level_cm=2.0, rainfall_mm=8.5)
    assert st_rain == "TUNDA_POMPA"

    st_flood, _ = recommend_irrigation(soil_moisture_pct=90.0, water_level_cm=10.2, rainfall_mm=2.0)
    assert st_flood == "KURAS_AIR"

    st_ok, _ = recommend_irrigation(soil_moisture_pct=70.0, water_level_cm=4.0, rainfall_mm=0.0)
    assert st_ok == "OPTIMAL"


def test_anomaly_detection_and_daily_summary() -> None:
    df = generate_paddy_telemetry(days=15, seed=7)
    assert len(df) == 15 * 24
    analyzed = detect_sensor_anomalies(df)
    assert int(analyzed["is_anomaly"].sum()) >= 5
    daily = summarize_daily_telemetry(analyzed)
    assert len(daily) == 15
    assert "avg_soil_moisture_pct" in daily.columns

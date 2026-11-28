"""Smart Agriculture IoT Sawah telemetry analytics & irrigation advisor."""

from iot_sawah.analytics import (
    detect_sensor_anomalies,
    recommend_irrigation,
    summarize_daily_telemetry,
)
from iot_sawah.simulator import generate_paddy_telemetry

__all__ = [
    "detect_sensor_anomalies",
    "generate_paddy_telemetry",
    "recommend_irrigation",
    "summarize_daily_telemetry",
]

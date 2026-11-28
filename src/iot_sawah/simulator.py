"""Realistic hourly IoT sensor telemetry generator for Indonesian paddy fields (sawah)."""

from __future__ import annotations

import numpy as np
import pandas as pd


def generate_paddy_telemetry(days: int = 30, seed: int = 42) -> pd.DataFrame:
    """Generate hourly paddy field telemetry (soil moisture, water level, temp, pH, rain)."""
    rng = np.random.default_rng(seed)
    n = days * 24
    timestamps = pd.date_range("2026-10-01 00:00:00", periods=n, freq="h")
    hours = timestamps.hour.to_numpy()

    # Diurnal temperature & humidity patterns
    air_temp = 28.0 + 4.5 * np.sin((hours - 8) * np.pi / 12) + rng.normal(0, 0.7, n)
    humidity = np.clip(
        78.0 - 11.0 * np.sin((hours - 8) * np.pi / 12) + rng.normal(0, 2.5, n), 45, 98
    )

    # Intermittent rain events
    rain_events = rng.random(n) < 0.08
    rainfall = np.where(rain_events, rng.gamma(2.0, 4.0, n), 0.0)

    # Soil moisture & water level physics with evapotranspiration and irrigation pulses
    soil_moisture = np.empty(n)
    water_level = np.empty(n)
    sm, wl = 72.0, 4.5
    for i in range(n):
        evap = 0.55 if 9 <= hours[i] <= 16 else 0.18
        wl = wl - (evap * 0.12) + (rainfall[i] * 0.15)
        sm = sm - (evap * 0.85) + (rainfall[i] * 0.9)
        if sm < 52.0:  # Automatic pump irrigation trigger
            sm += 18.0
            wl += 2.8
        wl = float(np.clip(wl + rng.normal(0, 0.15), 0.0, 12.0))
        sm = float(np.clip(sm + rng.normal(0, 0.8), 25.0, 98.0))
        soil_moisture[i] = sm
        water_level[i] = wl

    soil_ph = np.clip(6.4 + rng.normal(0, 0.18, n), 5.0, 7.8)

    # Inject realistic sensor/pump anomalies for testing anomaly detection
    if n > 200:
        soil_moisture[120:124] = 24.0  # Dry spell / pump failure
        water_level[180:183] = 11.8  # Overflow warning
        soil_ph[250] = 4.2  # Sensor spike

    return pd.DataFrame(
        {
            "timestamp": timestamps,
            "soil_moisture_pct": np.round(soil_moisture, 2),
            "water_level_cm": np.round(water_level, 2),
            "air_temp_c": np.round(air_temp, 2),
            "humidity_pct": np.round(humidity, 2),
            "soil_ph": np.round(soil_ph, 2),
            "rainfall_mm": np.round(rainfall, 2),
        }
    )

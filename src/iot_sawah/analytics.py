"""Sensor anomaly detection (rolling Z-score + domain bounds) and irrigation advisor."""

from __future__ import annotations

import pandas as pd


def recommend_irrigation(
    soil_moisture_pct: float,
    water_level_cm: float,
    rainfall_mm: float = 0.0,
) -> tuple[str, str]:
    """Return actionable irrigation status and plain-Indonesian farmer recommendation."""
    if water_level_cm >= 9.0:
        return (
            "KURAS_AIR",
            "Genangan terlalu tinggi (>=9 cm). Buka saluran pembuangan agar akar tidak busuk.",
        )
    if rainfall_mm >= 5.0:
        return (
            "TUNDA_POMPA",
            "Sedang turun hujan cukup deras. Tunda pompa air untuk hemat listrik/BBM.",
        )
    if soil_moisture_pct < 50.0 or water_level_cm < 1.5:
        return (
            "IRIGASI_SEGERA",
            "Lahan mulai kering (<50% lembap). Nyalakan pompa irigasi sekarang.",
        )
    if soil_moisture_pct < 60.0:
        return (
            "WASPADA",
            "Kelembapan mulai turun (50-60%). Siapkan jadwal pengairan berikutnya.",
        )
    return "OPTIMAL", "Kondisi air & kelembapan sawah ideal untuk pertumbuhan padi."


def detect_sensor_anomalies(df: pd.DataFrame, z_threshold: float = 3.0) -> pd.DataFrame:
    """Flag statistical (rolling Z-score) and physical agronomic anomalies in telemetry."""
    out = df.copy()
    for col in ["soil_moisture_pct", "water_level_cm", "soil_ph"]:
        roll_mean = out[col].rolling(window=24, min_periods=6).mean()
        roll_std = out[col].rolling(window=24, min_periods=6).std().replace(0, pd.NA)
        z = (out[col] - roll_mean).abs() / roll_std
        out[f"{col}_z"] = z.fillna(0.0)

    out["is_anomaly"] = (
        (out["soil_moisture_pct_z"] >= z_threshold)
        | (out["water_level_cm_z"] >= z_threshold)
        | (out["soil_ph_z"] >= z_threshold)
        | (out["soil_moisture_pct"] < 35.0)
        | (out["water_level_cm"] >= 10.0)
        | (out["soil_ph"] < 5.2)
        | (out["soil_ph"] > 7.6)
    )
    recs = [
        recommend_irrigation(sm, wl, rn)
        for sm, wl, rn in zip(
            out["soil_moisture_pct"], out["water_level_cm"], out["rainfall_mm"], strict=True
        )
    ]
    out["irrigation_status"] = [r[0] for r in recs]
    out["recommendation"] = [r[1] for r in recs]
    return out


def summarize_daily_telemetry(df: pd.DataFrame) -> pd.DataFrame:
    """Aggregate hourly sensor telemetry into daily agronomic summary KPIs."""
    work = detect_sensor_anomalies(df) if "is_anomaly" not in df.columns else df.copy()
    work["date"] = pd.to_datetime(work["timestamp"]).dt.date
    return (
        work.groupby("date", as_index=False)
        .agg(
            avg_soil_moisture_pct=("soil_moisture_pct", "mean"),
            min_water_level_cm=("water_level_cm", "min"),
            max_water_level_cm=("water_level_cm", "max"),
            avg_temp_c=("air_temp_c", "mean"),
            total_rainfall_mm=("rainfall_mm", "sum"),
            anomaly_hours=("is_anomaly", "sum"),
            irrigation_needed_hours=(
                "irrigation_status",
                lambda s: int((s == "IRIGASI_SEGERA").sum()),
            ),
        )
        .round(2)
    )

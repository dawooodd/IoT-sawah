# 🌾 Smart Agriculture IoT Sawah — Analitik Sensor & Panduan Irigasi Otomatis

[![CI](https://github.com/dawooodd/IoT-sawah/actions/workflows/ci.yml/badge.svg)](https://github.com/dawooodd/IoT-sawah/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)

## 💡 Apa Fungsi Proyek Ini? (Bahasa Mudah untuk Orang Awam)

Petani padi sering menghadapi dua masalah air: lahan kekeringan saat pompa terlambat dinyalakan, atau boros listrik/BBM karena menyiram padahal hujan akan turun.

**IoT Sawah Analytics** mengubah data sensor lahan per jam (*kelembapan tanah, tinggi air, suhu, pH tanah, dan curah hujan*) menjadi **panduan praktis yang langsung dipahami petani**:
- **🔔 Saran Irigasi Otomatis:** Memberi status jelas — *IRIGASI SEGERA*, *TUNDA POMPA (saat hujan)*, *OPTIMAL*, atau *KURAS AIR (saat genangan berlebih)*.
- **🚨 Deteksi Gangguan Dini (Anomaly Detection):** Menangkap lonjakan/penurunan mendadak akibat pompa macet atau sensor rusak menggunakan *Rolling Z-Score* & batas agronomi.
- **📊 Dashboard Monitoring Web:** Menampilkan tren kelembapan & ringkasan harian sawah secara interaktif di Streamlit.

---

## 🚀 Cara Menjalankan

```bash
git clone https://github.com/dawooodd/IoT-sawah.git
cd IoT-sawah
pip install -e ".[dev]"

# Jalankan dashboard monitoring interaktif
streamlit run app.py

# Jalankan pemeriksaan kode & unit test
ruff check .
pytest -q
```

---

## 📂 Struktur Proyek

```text
IoT-sawah/
├── src/iot_sawah/
│   ├── simulator.py        # Generator data telemetri sensor sawah per jam (30 hari)
│   └── analytics.py        # Deteksi anomali Z-Score, saran irigasi & ringkasan harian
├── tests/
│   └── test_iot_sawah.py   # Pengujian otomatis (pytest)
├── app.py                  # Dashboard monitoring Streamlit
└── .github/workflows/ci.yml
```

Dikembangkan oleh **Muchammad Nasich** (`github.com/dawooodd`).

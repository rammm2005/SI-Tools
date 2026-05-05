# AI Stock Screener Dashboard 🚀

Aplikasi dashboard analisis saham berbasis Python yang menggunakan Streamlit untuk visualisasi data dan Pandas-TA untuk kalkulasi indikator teknikal. Aplikasi ini dirancang untuk mempermudah pemantauan saham dengan fitur penyimpanan data lokal (SQLite) untuk performa yang lebih cepat.

## ✨ Fitur Utama

- **Analisis Saham Individual**: Masukkan ticker saham (contoh: `BBCA.JK`) untuk melihat histori harga dan indikator.
- **Indikator Teknikal**:
  - Moving Averages (MA5, MA20, MA50)
  - Bollinger Bands (BB Upper & Lower)
  - Stochastic Oscillator (K & D)
- **Database Terintegrasi**: Menggunakan SQLite untuk menyimpan hasil kalkulasi sehingga tidak perlu fetch data berulang kali.
- **Bulk Screener**: Fitur scan cepat untuk daftar saham unggulan (Blue Chip Indonesia).
- **Interactive Charts**: Visualisasi harga dan indikator menggunakan Plotly yang interaktif.

## 🛠️ Prasyarat (Prerequisites)

Sebelum menjalankan aplikasi, pastikan Anda sudah menginstal:
- Python 3.8 atau versi yang lebih baru.
- Koneksi internet (untuk fetch data dari Yahoo Finance).

## 🚀 Cara Instalasi

1. **Clone atau Download** repository ini ke komputer Anda.
2. Buka terminal atau Command Prompt di folder project tersebut.
3. Buat virtual environment (opsional tapi disarankan):
   ```bash
   python -m venv venv
   # Aktifkan di Windows:
   ./venv/Scripts/activate
   # Atau di Mac/Linux:
   source venv/bin/activate
   ```
4. Instal semua dependensi yang dibutuhkan:
   ```bash
   pip install -r requirements.txt
   ```

## 🏃 Cara Menjalankan

Untuk menjalankan aplikasi, gunakan perintah berikut di terminal:

```bash
streamlit run app.py
```

Setelah perintah dijalankan, browser Anda akan otomatis terbuka dan menampilkan dashboard di alamat `http://localhost:8501`.

## 📁 Struktur Folder

- `app.py`: Entry point utama aplikasi Streamlit.
- `database/`: Logika manajemen database SQLite (`db_manager.py`).
- `processor/`: Logika perhitungan indikator teknikal.
- `data_sources/`: Konektor untuk mengambil data (Yahoo Finance, API lainnya).
- `ui/`: Komponen UI dan styling custom.
- `requirements.txt`: Daftar library Python yang diperlukan.

## 📝 Catatan Ticker
Untuk saham di Bursa Efek Indonesia (BEI), gunakan suffix `.JK`.
Contoh:
- `BBCA.JK` (Bank Central Asia)
- `TLKM.JK` (Telkom Indonesia)
- `ASII.JK` (Astra International)

---
*Dibuat untuk keperluan Tugas Topik Khusus Sistem Informasi.*

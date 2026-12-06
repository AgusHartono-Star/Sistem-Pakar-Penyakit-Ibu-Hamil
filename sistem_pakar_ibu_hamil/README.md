# Cek Kesehatan Ibu Hamil (Sistem Pakar Forward Chaining + Certainty Factor)

## Jalankan lokal
    pip install -r requirements.txt
    streamlit run app.py

## Deploy ke Streamlit Community Cloud
1. Upload SEMUA file dan folder ini ke repo GitHub (termasuk folder `assets` dan `.streamlit`).
2. Buka share.streamlit.io, login GitHub, klik New app.
3. Pilih repo, branch main, Main file path: app.py, lalu Deploy.

## Struktur
- app.py            : antarmuka Streamlit (beranda, pertanyaan per langkah, hasil)
- style.py          : CSS tema biru langit
- engine.py         : inferensi Forward Chaining + hitung CF
- knowledge_base.py : gejala, penyakit, rule, CF pakar, pertanyaan, pengelompokan langkah
- assets/           : dokter.png, ibu_hamil.jpg (gambar di aplikasi)
- .streamlit/config.toml : tema warna
- test_engine.py    : uji contoh kasus Anemia dari jurnal (hasil 0.9967)

import base64
import functools
import html
import pathlib

import pandas as pd
import streamlit as st

from engine import diagnose, tingkat
from knowledge_base import (CF_ASUMSI, CF_PAKAR, GEJALA, KELOMPOK, KEYAKINAN, PENYAKIT,
                            PERTANYAAN, RULES)
from style import CSS

st.set_page_config(page_title="Cek Kesehatan Ibu Hamil", page_icon="🤰", layout="centered")
st.markdown(CSS, unsafe_allow_html=True)

BASE = pathlib.Path(__file__).parent
OPSI = list(KEYAKINAN.keys())  # Tidak ada ... Sangat yakin
KOSONG = {g: "Tidak ada" for g in GEJALA}
JUMLAH = len(KELOMPOK)
NOMOR = {g: i + 1 for i, g in enumerate(g for _, ks, _ in KELOMPOK for g in ks)}
ss = st.session_state
ss.setdefault("step", -1)  # -1 = beranda, 0..JUMLAH-1 = pertanyaan, JUMLAH = hasil
ss.setdefault("jawab", dict(KOSONG))


@functools.cache
def img64(nama):
    p = BASE / "assets" / nama
    mime = "image/png" if nama.endswith("png") else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(p.read_bytes()).decode()


def H(s):
    """Rapatkan HTML supaya tidak dianggap blok kode oleh markdown."""
    return "".join(line.strip() for line in s.splitlines())


def tampil(s):
    st.markdown(H(s), unsafe_allow_html=True)


# ---------- aksi tombol ----------
def _simpan(kodes):
    for g in kodes:
        if f"sl_{g}" in ss:
            ss.jawab[g] = ss[f"sl_{g}"]


def _bersihkan_slider():
    for g in GEJALA:
        ss.pop(f"sl_{g}", None)


def ke(step, kodes=()):
    _simpan(kodes)
    ss.step = step


def ulang():
    _bersihkan_slider()
    ss.jawab = dict(KOSONG)
    ss.step = -1


def contoh_anemia():
    _bersihkan_slider()
    ss.jawab = dict(KOSONG)
    ss.jawab.update({"G01": "Cukup yakin", "G02": "Yakin", "G04": "Cukup yakin", "G08": "Yakin",
                     "G11": "Kurang yakin", "G13": "Cukup yakin", "G19": "Cukup yakin", "G20": "Kurang yakin"})
    ss.step = 0


# ---------- komponen tampilan ----------
def stepper(aktif):
    bagian = []
    for i in range(JUMLAH):
        kelas = "done" if i < aktif else ("now" if i == aktif else "")
        isi = "✓" if i < aktif else str(i + 1)
        bagian.append(f'<div class="dot {kelas}">{isi}</div>')
        if i < JUMLAH - 1:
            bagian.append(f'<div class="line {"done" if i < aktif else ""}"></div>')
    tampil(f'<div class="stepper">{"".join(bagian)}</div>')


def topbar():
    tampil(f"""<div class="topbar sp"><img src="{img64('dokter.png')}">
    <div><b>Cek Kesehatan Ibu Hamil</b><span>Sistem pakar Forward Chaining + Certainty Factor</span></div></div>""")


def beranda():
    tampil(f"""<div class="hero sp"><div class="hero-text">
    <span class="chip">Sistem Pakar</span><span class="chip">Forward Chaining</span><span class="chip">Certainty Factor</span>
    <div class="hero-title">CEK KESEHATAN<br>IBU HAMIL</div>
    <div class="hero-sub">Jawab pertanyaan seputar gejala yang Anda rasakan, lalu dapatkan gambaran awal penyakit
    yang mungkin dialami beserta tingkat keyakinannya.</div></div>
    <img src="{img64('dokter.png')}"></div>""")

    c1, c2 = st.columns(2)
    c1.button("Mulai Konsultasi ➜", type="primary", on_click=ke, args=(0,))
    c2.button("Coba contoh kasus Anemia", on_click=contoh_anemia)

    tampil(f"""<div class="sp"><div class="label">Apa Itu?</div>
    <div class="intro-flex"><div class="para">Aplikasi ini adalah sistem pakar yang membantu mengenali penyakit
    yang umum terjadi pada ibu hamil berdasarkan gejala yang dirasakan. Sistem meniru cara berpikir seorang pakar:
    gejala dicocokkan dengan aturan (Forward Chaining), lalu tingkat keyakinan hasilnya dihitung dengan
    Certainty Factor.</div><img class="pic" src="{img64('ibu_hamil.jpg')}"></div></div>""")

    tampil("""<div class="sp"><div class="sec-title">KEUNGGULAN</div>
    <div class="feat"><div class="ico" style="background:#4B2FA5">📋</div><div><b>30 Gejala</b><span>Pertanyaan sederhana
    tentang keluhan dan hasil pemeriksaan yang Anda alami.</span></div></div>
    <div class="feat"><div class="ico" style="background:#F29A2E">🩺</div><div><b>5 Penyakit</b><span>Anemia, Kekurangan Energi
    Kronis (KEK), Preeklampsia, Diabetes Gestasional, dan Infeksi Saluran Kemih (ISK).</span></div></div>
    <div class="feat"><div class="ico" style="background:#D9455B">🧠</div><div><b>Forward Chaining</b><span>Penalaran dari
    gejala menuju kesimpulan memakai aturan IF–THEN.</span></div></div>
    <div class="feat"><div class="ico" style="background:#2F7BE8">📊</div><div><b>Certainty Factor</b><span>Hasil
    disertai persentase keyakinan, bukan sekadar ya atau tidak.</span></div></div>
    <div class="sec-title">DIGUNAKAN OLEH</div>
    <div class="who"><div><b>IBU HAMIL</b>Memeriksa gejala yang dirasakan untuk mendapat gambaran awal sebelum
    berkonsultasi.</div><div><b>TENAGA KESEHATAN</b>Membantu menelaah gejala sebagai pendukung keputusan awal.</div></div>
    <div class="cta">MULAI KONSULTASI SEKARANG!</div></div>""")
    st.button("Mulai Konsultasi ➜", type="primary", on_click=ke, args=(0,), key="mulai2")
    tampil('<div class="note sp">Hasil bukan diagnosa dokter. Selalu konsultasikan ke bidan, dokter, atau puskesmas.</div>')


def pertanyaan(step):
    judul, kodes, petunjuk = KELOMPOK[step]
    topbar()
    stepper(step)
    tampil(f'<div class="sp"><div class="steptitle">{html.escape(judul)}</div>'
           f'<div class="stepcap">Langkah {step + 1} dari {JUMLAH} · geser ke kanan kalau makin yakin, '
           f'biarkan di <b>Tidak ada</b> kalau tidak dialami</div></div>')
    if petunjuk:
        st.info(petunjuk)
    for g in kodes:
        with st.container(key=f"q_{g}"):
            tampil(f'<div class="sp"><span class="qnum">Pertanyaan {NOMOR[g]} dari 30</span>'
                   f'<div class="qtext">{html.escape(PERTANYAAN[g])}</div></div>')
            st.select_slider(GEJALA[g], options=OPSI, value=ss.jawab[g], key=f"sl_{g}",
                             label_visibility="collapsed")
    c1, _, c3 = st.columns([1, 1, 1])
    if step > 0:
        c1.button("⬅ Sebelumnya", on_click=ke, args=(step - 1, kodes))
    else:
        c1.button("⬅ Beranda", on_click=ke, args=(-1, kodes))
    if step < JUMLAH - 1:
        c3.button("Selanjutnya ➜", type="primary", on_click=ke, args=(step + 1, kodes))
    else:
        c3.button("🔍 Lihat Hasil", type="primary", on_click=ke, args=(JUMLAH, kodes))


def hasil_halaman():
    fakta = {g: KEYAKINAN[ss.jawab[g]] for g in GEJALA}
    dipilih = [g for g, v in fakta.items() if v > 0]
    topbar()
    if not dipilih:
        st.warning("Anda belum memilih gejala apa pun.")
    else:
        hasil = diagnose(fakta)
        if not hasil:
            st.warning("Gejala yang dipilih tidak cocok dengan rule manapun.")
        else:
            utama = hasil[0]
            info = PENYAKIT[utama["kode"]]
            penuh = utama["rule_terpenuhi_penuh"]
            kel = utama["kelengkapan"] * 100
            if penuh:
                kepala = "Hasil diagnosa"
                angka = f"{utama['cf'] * 100:.2f}%"
                badge = f'<span class="badge">{tingkat(utama["cf"])}</span>'
                catatan = ""
            else:
                kepala = "Dugaan awal (gejala belum lengkap)"
                angka = f"{kel:.0f}%"
                badge = ""
                catatan = (f'<div class="small" style="text-transform:none;letter-spacing:0;margin-top:8px">'
                           f'gejala rule terpenuhi ({utama["gejala_cocok"]} dari {utama["gejala_total"]}) '
                           f'· CF sementara {utama["cf"] * 100:.0f}%</div>')
            tampil(f"""<div class="result sp"><div class="result-text">
            <div class="small">{kepala}</div>
            <div class="name">{html.escape(utama['nama'])}</div>
            <div class="pct">{angka}{badge}</div>{catatan}</div>
            <img src="{img64('ibu_hamil.jpg')}"></div>""")
            if penuh:
                st.success(f"Semua {utama['gejala_total']} gejala pada rule {utama['nama']} terpenuhi.")
            else:
                st.warning(f"Baru {utama['gejala_cocok']} dari {utama['gejala_total']} gejala rule yang terpenuhi "
                           f"({kel:.0f}%). Gejala yang dipilih belum cukup untuk menyimpulkan penyakit. "
                           "Angka CF hanya menunjukkan keyakinan dari gejala yang ada, bukan kepastian diagnosa.")
            if "G30" in dipilih and "G06" not in dipilih:
                st.info("KEK terutama ditentukan dari lingkar lengan atas (LiLA) < 23,5 cm. "
                        "Berat badan saja belum cukup, sebaiknya ukur LiLA di puskesmas atau posyandu.")
            tampil(f"""<div class="card sp"><b class="h">Keterangan</b>{html.escape(info['keterangan'])}</div>
            <div class="card sp"><b class="h">Saran</b>{html.escape(info['solusi'])}<br>
            <small>Hasil ini bukan diagnosa dokter. Konsultasikan ke bidan, dokter, atau puskesmas terdekat.</small></div>""")
            if utama["kode"] in CF_ASUMSI:
                st.caption("⚠️ Nilai CF pakar penyakit ini memakai nilai asumsi (belum ada di jurnal).")

            baris = []
            for i, h in enumerate(hasil):
                baris.append(f'<div class="bar-row"><div class="bar-label"><span>{html.escape(h["nama"])} '
                             f'({h["gejala_cocok"]}/{h["gejala_total"]} gejala)</span>'
                             f'<span>Kelengkapan {h["kelengkapan"] * 100:.0f}% · CF {h["cf"] * 100:.1f}%</span></div>'
                             f'<div class="bar {"top" if i == 0 else ""}"><i style="width:{h["kelengkapan"] * 100:.1f}%"></i></div></div>')
            tampil(f'<div class="card sp"><b class="h">Perbandingan semua penyakit</b>{"".join(baris)}'
                   '<small>Batang = kelengkapan gejala rule. CF = keyakinan dari gejala yang dipilih.</small></div>')

            with st.expander("Langkah perhitungan CF"):
                for h in hasil:
                    st.markdown(f"**{h['nama']}**")
                    st.dataframe(pd.DataFrame([{
                        "Gejala": l["gejala"], "CF User": l["cf_user"], "CF Pakar": l["cf_pakar"],
                        "CF Gejala (User x Pakar)": round(l["cf_gejala"], 4),
                        "CF Kombinasi": round(l["cf_kombinasi"], 4)} for l in h["langkah"]]),
                        hide_index=True, width="stretch")
            with st.expander("Jawaban Anda"):
                st.dataframe(pd.DataFrame([{"Kode": g, "Gejala": GEJALA[g], "Jawaban": ss.jawab[g]}
                                           for g in dipilih]), hide_index=True, width="stretch")
    c1, c2 = st.columns(2)
    c1.button("⬅ Ubah jawaban", on_click=ke, args=(JUMLAH - 1,))
    c2.button("🔄 Mulai ulang", type="primary", on_click=ulang)


# ---------- halaman ----------
tab1, tab2, tab3 = st.tabs(["Konsultasi", "Basis Pengetahuan", "Tentang"])

with tab1:
    if ss.step < 0:
        beranda()
    elif ss.step < JUMLAH:
        pertanyaan(ss.step)
    else:
        hasil_halaman()

with tab2:
    st.subheader("Rule Forward Chaining (Tabel 4)")
    st.dataframe(pd.DataFrame([{
        "Rule": f"Rule {i}", "Penyakit": PENYAKIT[p]["nama"],
        "IF (semua gejala)": " AND ".join(g)} for i, (p, g) in enumerate(RULES.items(), 1)]),
        hide_index=True, width="stretch")
    st.subheader("Daftar Gejala (Tabel 2) dan pertanyaannya")
    st.dataframe(pd.DataFrame({"Kode": list(GEJALA), "Gejala": list(GEJALA.values()),
                               "Pertanyaan": [PERTANYAAN[g] for g in GEJALA]}),
                 hide_index=True, width="stretch")
    st.subheader("Nilai CF Pakar")
    baris = []
    for p, d in CF_PAKAR.items():
        for g, v in d.items():
            baris.append({"Penyakit": PENYAKIT[p]["nama"], "Gejala": g, "CF Pakar": v,
                          "Sumber": "Jurnal (Tabel 6)" if p not in CF_ASUMSI else "Asumsi"})
    st.dataframe(pd.DataFrame(baris), hide_index=True, width="stretch")

with tab3:
    tampil(
        '<div class="card sp"><b class="h">Alur sistem</b>'
        'Jawaban pengguna (fakta) → Forward Chaining mencocokkan dengan rule IF-THEN → Certainty Factor: '
        '<code>CF gejala = CF pakar × CF user</code>, lalu digabung dengan '
        '<code>CF combine = CF1 + CF2 × (1 − CF1)</code>.</div>'
        '<div class="card sp"><b class="h">Tingkat keyakinan</b>'
        'Posisi slider sama dengan Tabel 1 jurnal: Tidak yakin 0,2 · Kurang yakin 0,4 · '
        'Cukup yakin 0,6 · Yakin 0,8 · Sangat yakin 1.</div>'
        '<div class="card sp"><b class="h">Sumber</b>'
        'Yasmin dkk. (2025), Bulletin of Computer Science Research 5(5). Nilai CF pakar untuk KEK, '
        'Preeklampsia, Diabetes Gestasional, dan ISK adalah asumsi dan bisa diganti di '
        '<code>knowledge_base.py</code>.</div>'
    )

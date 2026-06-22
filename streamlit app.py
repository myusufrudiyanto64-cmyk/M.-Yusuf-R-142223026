"""
streamlit_app.py
================
Dashboard Kerja Praktek (VERSI SATU FILE).

Pemeliharaan dan Perawatan Hoist Crane di PT Timur Megah Steel.
Oleh: Muhammad Yusuf Rudiyanto (142223026) — Teknik Industri, UMAHA, 2026.

Versi ini menggabungkan SELURUH halaman ke dalam satu file agar mudah
di-deploy langsung lewat website Streamlit (share.streamlit.io) atau ditempel
ke editor web, tanpa perlu folder "pages/".

Jalankan lokal:  streamlit run streamlit_app.py
"""

import pandas as pd
import plotly.express as px
import streamlit as st

# ===========================================================================
#  KONFIGURASI HALAMAN
# ===========================================================================
st.set_page_config(
    page_title="Dashboard KP — Hoist Crane PT TMS",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ===========================================================================
#  DATA  (seluruh data laporan dikumpulkan di sini)
# ===========================================================================
INFO = {
    "judul": "Pemeliharaan dan Perawatan Hoist Crane",
    "perusahaan": "PT Timur Megah Steel",
    "penulis": "Muhammad Yusuf Rudiyanto",
    "nim": "142223026",
    "prodi": "Teknik Industri",
    "fakultas": "Fakultas Teknik",
    "kampus": "Universitas Maarif Hasyim Latif (UMAHA), Sidoarjo",
    "pembimbing_lapangan": "Agus Setiawan",
    "dosen_pembimbing": "Moch. Anshori, S.T., M.T.",
    "kaprodi": "Ir. Ika Widya Ardhyani, S.T., M.T.",
    "periode": "02 Februari 2026 – 28 Februari 2026",
    "alamat": "Jl. Raya Tenaru No.18, Dusun Cangkir, Kec. Driyorejo, Kab. Gresik, Jawa Timur",
    "bidang": "Industri manufaktur (produksi nuts and bolts)",
    "total_kasus": 46,
}

VISI = "Menjadi Produsen Fastener Bolt dan Nut Terbesar dan Terbaik di Asia Tenggara"

MISI = [
    "Dikenal dan berkembang di pasar Asia Tenggara dan Australia",
    "Melaksanakan sistem manajemen mutu secara efektif",
    "Meningkatkan pasar special parts, automotive parts, dan mining fastener",
]

PRESTASI = [
    ("Pionir Fastener Indonesia (1977)",
     "Produsen baut dan mur pertama di Indonesia, mengakhiri ketergantungan impor dari Jepang dan Eropa."),
    ("BLUE PROPER Award KLHK",
     "Penghargaan kinerja lingkungan terbaik kategori industri logam dasar Kabupaten Gresik dari KLHK."),
    ("Sertifikasi ISO 9001:2015 & ISO 14001:2015",
     "Sertifikasi mutu dan lingkungan internasional, menjadi benchmark kualitas heavy manufacturing Indonesia."),
]

SEJARAH = [
    (1975, "Didirikan sebagai PT Timur Jaya oleh Bapak Budi Agusalim di Surabaya (peralatan rumah tangga aluminium)."),
    (1977, "Berpindah total ke manufaktur baut dan mur (fastener industri)."),
    (1979, "Berganti nama menjadi PT Timur Megah Steel dan relokasi pabrik ke Driyorejo, Gresik."),
    (1981, "Memulai produksi high tensile fasteners untuk konstruksi berat."),
    (1987, "Mendirikan anak perusahaan PT Forgindo Prima Steel."),
    (1988, "Ekspor pertama ke Amerika Serikat dan akuisisi mesin Hatebur Hot-1."),
    (1997, "Meraih sertifikasi ISO Guide 25 dan Fastener Quality Act (FQA) dari AS."),
    (2000, "Puncak omset ekspor 35% dari total produksi (Malaysia, Afrika Selatan, Jerman)."),
    (2002, "Menerapkan ISO 9002 tentang Sistem Manajemen Mutu."),
]

PRODUK = pd.DataFrame({
    "Kategori Produk": ["Bolts (Baut)", "Nuts (Mur)", "Washers (Ring)",
                        "Screws (Sekrup)", "Heavy Equipment & Custom Order"],
    "Jenis Produk": [
        "Hexagon Head Bolts, Stud Bolts, Anchor Bolts, TC Bolts, Socket Screws, Flange Bolts, Carriage Bolts",
        "Hexagon Nuts, Flange Nuts, Heavy Hex Nuts",
        "Flat Washer, Spring Washer, Lock Washer",
        "Self Drilling Screws, Drywall Screws, Self Tapping Screws, Machine Screws",
        "Produk khusus sesuai spesifikasi pelanggan, termasuk Stainless Steel dan High Strength Alloy",
    ],
})

_LOG = [
    ("Hoist crane mati total; kabel push button ketarik putus", "Cek voltase power dan kontrol; perbaikan kabel push button yang putus", "Kelistrikan & Kontrol"),
    ("Hoist crane mati total; MCB kontrol trip", "Cek voltase power dan kontrol; perbaikan kabel kontrol yang terkelupas dan nempel body", "Kelistrikan & Kontrol"),
    ("Panel berasap, trafo terbakar", "Cek panel, lepas trafo yang terbakar", "Kelistrikan & Kontrol"),
    ("Kabel konslet dan arah utara bermasalah, platina kontaktor aus", "Perbaikan kabel konslet dan ganti kontaktor arah utara", "Kelistrikan & Kontrol"),
    ("Trafo terbakar", "Pasang trafo", "Kelistrikan & Kontrol"),
    ("Arah barat-timur bermasalah", "As dinamo patah, bongkar dynamo", "Penggerak (Motor/Dinamo)"),
    ("Motor samping lepas", "Tap ulang lubang baut dan pasang dynamo", "Penggerak (Motor/Dinamo)"),
    ("Hoist crane mati", "Trip MCB, cek panel, perbaikan kabel konslet", "Kelistrikan & Kontrol"),
    ("Hoist crane mati", "Sambung kabel power putus 1 phase", "Kelistrikan & Kontrol"),
    ("Motor samping lepas", "Pasang motor samping", "Penggerak (Motor/Dinamo)"),
    ("Hoist crane konslet", "Cek dan perbaikan kabel trafo", "Kelistrikan & Kontrol"),
    ("Hoist crane arah selatan tidak bisa", "Perbaikan kabel push button putus", "Kelistrikan & Kontrol"),
    ("Overhoul motor hoist crane hotdip", "Overhoul motor", "Overhaul & Penggantian Unit Terencana"),
    ("Arah naik rewel", "Perbaikan kabel push button arah naik ketarik", "Kelistrikan & Kontrol"),
    ("Hoist crane kanan kiri bermasalah", "Pengajuan penggantian roda gigi dan motor traveling", "Mekanik"),
    ("Motor samping mati sebelah", "Sambung kabel motor putus; kondisi balak sudah tidak layak", "Penggerak (Motor/Dinamo)"),
    ("Progres pemasangan motor traveling", "Pemasangan motor traveling", "Penggerak (Motor/Dinamo)"),
    ("Roda hoist crane anjlok", "Pengajuan penggantian unit set balak, roda, motor samping", "Mekanik"),
    ("Hoist crane mati", "Perbaikan kabel kontrol yang konslet", "Kelistrikan & Kontrol"),
    ("Naik turun mati; trip overload platina kontaktor aus", "Ganti kontaktor SC N1 220v", "Kelistrikan & Kontrol"),
    ("Arah timur barat macet; kabel motor putus 1", "Sambung kabel", "Penggerak (Motor/Dinamo)"),
    ("Push button rusak", "Ganti dan pasang push button COB-63", "Kelistrikan & Kontrol"),
    ("Motor samping mati 1; kabel putus 1", "Sambung kabel", "Penggerak (Motor/Dinamo)"),
    ("Progres lepas motor samping", "On progress", "Penggerak (Motor/Dinamo)"),
    ("Kabel power konslet", "Sambung kembali kabel", "Kelistrikan & Kontrol"),
    ("Kabel power konslet", "Sambung kembali kabel, rakit motor hotdip", "Kelistrikan & Kontrol"),
    ("Copot motor samping yang akan diganti", "Copot motor samping", "Penggerak (Motor/Dinamo)"),
    ("Preparing motor yang akan dipasang", "Persiapan motor baru", "Overhaul & Penggantian Unit Terencana"),
    ("Motor samping lepas", "Progres lepas motor samping dan dudukan untuk penggantian unit baru", "Penggerak (Motor/Dinamo)"),
    ("Progres penggantian motor", "Pengelasan dan pemasangan 2 unit motor samping baru", "Penggerak (Motor/Dinamo)"),
    ("Hoist crane mati", "Perbaikan kabel konslet", "Kelistrikan & Kontrol"),
    ("Kabel power putus 1 phase", "Penggantian 20m kabel power 4x4mm²", "Kelistrikan & Kontrol"),
    ("Naik turun tidak bisa", "Penggantian kampas hoist crane", "Mekanik"),
    ("Motor samping suara kasar", "Bongkar dan las ulang dudukan motor", "Penggerak (Motor/Dinamo)"),
    ("Motor naik turun bermasalah", "Bongkar dan overhoul di bengkel; menunggu sparepart", "Overhaul & Penggantian Unit Terencana"),
    ("4 arah tidak bisa", "Perbaikan kabel kontrol putus dan ganti push button pecah", "Kelistrikan & Kontrol"),
    ("Kabel power putus ketarik", "Perbaikan dan penggantian kabel 5 meter 4x4mm²", "Kelistrikan & Kontrol"),
    ("Hoist crane mati", "Ganti dan pasang power connector KYEC 1 set", "Kelistrikan & Kontrol"),
    ("Hoist crane mati", "Perbaikan kabel konslet", "Kelistrikan & Kontrol"),
    ("Motor samping mati 1", "Bongkar dan lepas motor untuk penggantian gear; belum selesai", "Penggerak (Motor/Dinamo)"),
    ("Overhoul motor samping", "On progress", "Penggerak (Motor/Dinamo)"),
    ("Naik turun tidak bisa", "Perbaikan kabel overload putus", "Kelistrikan & Kontrol"),
    ("Hoist crane mati", "Perbaikan kabel kontrol konslet", "Kelistrikan & Kontrol"),
    ("Tombol bermasalah", "Pengecekan tombol remote dan pengajuan penggantian kabel dan push button", "Kelistrikan & Kontrol"),
    ("Hoist crane mati dan naik turun melorot", "Perbaikan kabel konslet dan setel kampas", "Kelistrikan & Kontrol"),
    ("Progress penggantian set kabel & push button baru", "Pemasangan set kabel dan push button baru", "Kelistrikan & Kontrol"),
]
LOG_KEGIATAN = pd.DataFrame(_LOG, columns=["Kegiatan / Permasalahan", "Tindakan", "Kategori"])
LOG_KEGIATAN.insert(0, "No", range(1, len(LOG_KEGIATAN) + 1))

KLASIFIKASI = pd.DataFrame({
    "Kategori Kerusakan": [
        "Sistem Kelistrikan & Kontrol", "Sistem Penggerak (Motor/Dinamo)",
        "Sistem Mekanik", "Overhaul & Penggantian Unit Terencana",
    ],
    "Jenis Kerusakan Utama": [
        "Kabel konslet/putus, MCB trip, kontaktor aus, trafo terbakar, push button rusak",
        "Dinamo lepas, dinamo mati, kabel dinamo putus, bearing aus",
        "Roda gigi aus, kampas rem habis, roda anjlok",
        "Overhaul dinamo, persiapan unit baru",
    ],
    "Jumlah": [24, 14, 5, 3],
    "Persentase": [52.2, 30.4, 10.9, 6.5],
})

FREKUENSI = pd.DataFrame({
    "Komponen": [
        "Kabel listrik (power & kontrol)", "Motor listrik (dinamo)",
        "Kontaktor & komponen panel", "Push button & pendant control",
        "Sistem mekanik (roda, kampas, roda gigi)",
    ],
    "Jumlah Kasus": [15, 14, 7, 4, 5],
    "Persentase": [32.6, 30.4, 15.2, 8.7, 10.9],
    "Penyebab Dominan": [
        "Tidak ada proteksi routing; tertarik/terjepit komponen bergerak",
        "Baut pengikat longgar; tidak ada PM untuk pengencangan berkala",
        "Frekuensi switching tinggi; beban lebih pada trafo kontrol",
        "Operator menarik crane melalui kabel pendant (tidak sesuai SOP)",
        "Keausan normal tanpa PM; overload berulang",
    ],
})

FIVE_WHY = {
    "Sistem Kelistrikan & Kontrol": [
        ("Kabel listrik sering konslet dan putus",
         ["Karena kabel tidak terlindungi dan tertarik oleh gerakan crane atau operator",
          "Karena tidak ada pelindung routing kabel (cable tray/conduit) pada unit hoist crane",
          "Karena belum ada standar pemasangan dan inspeksi berkala kondisi kabel",
          "Karena sistem perawatan masih bersifat reaktif, tidak ada PM terjadwal untuk kabel"]),
        ("MCB kontrol sering trip",
         ["Karena terjadi arus lebih akibat kabel konslet atau beban berlebih pada rangkaian",
          "Karena tidak ada pengecekan rutin kondisi kabel dan beban rangkaian kontrol",
          "Karena tidak ada jadwal PM yang mencakup pemeriksaan sistem kelistrikan"]),
        ("Kontaktor cepat aus dan terbakar",
         ["Karena frekuensi switching sangat tinggi akibat operasi jogging oleh operator",
          "Karena tidak ada SOP yang membatasi frekuensi operasi switching",
          "Karena operator tidak mendapat pelatihan teknis dampak jogging terhadap kontaktor"]),
        ("Trafo kontrol 380/220V terbakar",
         ["Karena trafo menanggung beban berlebih (overload) secara terus-menerus",
          "Karena kapasitas trafo tidak dievaluasi ulang seiring peningkatan beban operasional",
          "Karena tidak ada pemantauan suhu dan beban trafo secara berkala"]),
        ("Push button dan kabel pendant rusak/putus",
         ["Karena operator menarik posisi crane melalui kabel pendant, bukan melalui tombol",
          "Karena tidak ada SOP yang melarang penggunaan kabel pendant sebagai pegangan",
          "Karena pelatihan operator tidak mencakup prosedur penggunaan yang benar"]),
    ],
    "Sistem Penggerak (Motor/Dinamo)": [
        ("Dinamo/motor lepas dari dudukan",
         ["Karena baut pengikat dudukan motor longgar akibat getaran operasional",
          "Karena tidak ada jadwal PM untuk pengecekan dan pengencangan torsi baut dudukan",
          "Karena belum ada program PM terstruktur untuk seluruh unit hoist crane",
          "Karena sistem perawatan yang berjalan masih sepenuhnya reaktif"]),
        ("Dinamo/motor mati total",
         ["Karena kabel dinamo putus atau belitan terbakar akibat overload",
          "Karena kondisi kabel dan belitan motor tidak dipantau secara berkala",
          "Karena tidak ada jadwal inspeksi kondisi motor sebelum mencapai titik kritis"]),
        ("Kabel dinamo putus (kehilangan 1 phase)",
         ["Karena kabel tertarik atau terjepit saat motor bergerak/bergetar",
          "Karena tidak ada pelindung dan pengikat kabel (strain relief) pada jalur kabel motor",
          "Karena standar routing kabel motor belum ditetapkan"]),
        ("Bearing motor aus menyebabkan kerusakan lanjutan",
         ["Karena pelumasan bearing tidak dilakukan secara rutin",
          "Karena tidak ada jadwal penggantian grease bearing dalam program PM",
          "Karena komponen ini tidak masuk dalam checklist inspeksi bulanan yang berjalan"]),
    ],
    "Sistem Mekanik": [
        ("Roda gigi (gearbox) aus",
         ["Karena pelumasan oli gearbox tidak dilakukan sesuai jadwal",
          "Karena tidak ada jadwal penggantian oli gearbox yang terdokumentasi",
          "Karena pemeliharaan sistem mekanik belum masuk dalam program PM terjadwal"]),
        ("Kampas rem hoist habis menyebabkan beban melorot",
         ["Karena kampas rem tidak diperiksa ketebalannya secara berkala",
          "Karena tidak ada standar minimum ketebalan kampas yang dijadikan acuan penggantian",
          "Karena pemeriksaan kampas rem tidak tercantum dalam checklist inspeksi rutin"]),
        ("Roda trolley anjlok dari rel",
         ["Karena roda mengalami keausan flens sehingga tidak dapat menahan posisi di rel",
          "Karena kondisi dan diameter roda tidak diperiksa secara berkala",
          "Karena tidak ada jadwal inspeksi alignment rel dan kondisi roda dalam program PM"]),
    ],
    "Overhaul & Penggantian Unit Terencana": [
        ("Overhaul dinamo diperlukan setelah kerusakan berulang",
         ["Karena kerusakan berulang pada dinamo yang sama menyebabkan keausan komponen internal",
          "Karena perbaikan yang dilakukan hanya bersifat sementara tanpa penanganan akar masalah",
          "Karena tidak ada evaluasi kondisi keseluruhan dinamo setelah perbaikan berulang",
          "Karena belum ada program overhaul berkala berdasarkan jam operasi unit"]),
        ("Penggantian unit baru diperlukan karena komponen sudah tidak layak",
         ["Karena keausan komponen dipercepat oleh tidak adanya perawatan preventif rutin",
          "Karena tidak ada pencatatan umur pakai dan riwayat perbaikan per unit crane",
          "Karena keputusan penggantian unit tidak didasarkan pada data kondisi yang terstruktur"]),
        ("Persiapan dan pemasangan unit dinamo baru membutuhkan waktu lama",
         ["Karena unit pengganti tidak selalu tersedia di gudang saat dibutuhkan",
          "Karena tidak ada manajemen stok spare part kritis (critical spare part list)",
          "Karena pengadaan spare part dilakukan secara reaktif setelah kerusakan terjadi"]),
    ],
}

STRATEGI = pd.DataFrame({
    "Strategi": [
        "Breakdown / Corrective", "Preventive Maintenance", "Predictive Maintenance",
        "Total Productive Maintenance (TPM)", "Reliability-Centered Maintenance (RCM)",
    ],
    "Basis Tindakan": [
        "Setelah kerusakan terjadi", "Jadwal berkala (waktu/pemakaian)",
        "Kondisi aktual peralatan (sensor/vibration)", "Seluruh organisasi terlibat aktif",
        "Analisis mode kegagalan (FMEA)",
    ],
    "Keunggulan": [
        "Biaya perencanaan rendah; sederhana",
        "Mengurangi downtime; memperpanjang umur pakai komponen",
        "Efisien; hanya dilakukan saat tanda kerusakan terdeteksi",
        "Meningkatkan OEE; operator ikut bertanggung jawab merawat unit",
        "Terstruktur; berbasis risiko dan keandalan sistem",
    ],
    "Kelemahan": [
        "Downtime tidak terprediksi; biaya darurat tinggi; tekanan teknisi besar",
        "Biaya inspeksi rutin; risiko mengganti komponen masih layak",
        "Butuh alat monitoring khusus dan SDM terlatih",
        "Perubahan budaya kerja; pelatihan intensif semua lini",
        "Kompleks; butuh data historis lengkap dan waktu analisis panjang",
    ],
})

HIRARC = pd.DataFrame({
    "Kegiatan Perawatan": [
        "Perbaikan komponen kelistrikan (kontaktor, MCB, kabel, trafo)",
        "Penggantian wire rope pada drum",
        "Inspeksi struktur girder dan runway di ketinggian",
        "Penggantian kampas rem (brake pad)",
        "Pelumasan gearbox dan wire rope",
        "Pengujian fungsi limit switch dan overload protection",
        "Seluruh kegiatan perawatan di area produksi (lingkungan bising)",
    ],
    "Identifikasi Bahaya": [
        "Sengatan listrik akibat kontak dengan bagian bertegangan 380V",
        "Terpukul/tergores ujung wire rope; jari terjepit drum",
        "Terjatuh dari ketinggian (>5 meter)",
        "Paparan debu kampas rem; terjepit mekanisme rem saat pengujian",
        "Terpeleset tumpahan oli/grease; paparan bahan kimia pelumas",
        "Crane bergerak tidak terkendali; tertabrak hook atau beban uji",
        "Paparan kebisingan mesin produksi (>85 dB) durasi panjang",
    ],
    "Potensi Dampak": [
        "Kematian / luka bakar berat", "Luka sayat / amputasi jari",
        "Kematian / cacat permanen", "Gangguan pernafasan; cedera tangan",
        "Luka memar / iritasi kulit dan mata", "Luka benturan berat / patah tulang",
        "Gangguan pendengaran permanen (NIHL)",
    ],
    "S": [5, 4, 5, 3, 2, 4, 3],
    "L": [3, 3, 2, 3, 4, 2, 5],
    "R": [15, 12, 10, 9, 8, 8, 15],
    "Tingkat Risiko": ["Tinggi", "Sedang", "Sedang", "Sedang", "Sedang", "Sedang", "Tinggi"],
    "Pengendalian Risiko": [
        "Prosedur LOTO wajib; sarung tangan isolasi 1000V; pengukuran tegangan; izin kerja listrik",
        "Sarung tangan anti-potong; LOTO sebelum bekerja; dua orang teknisi saat penggantian",
        "Full body harness; anchor point tersertifikasi; izin kerja ketinggian; buddy system; barrier",
        "Masker respirator N95; LOTO sebelum pengujian rem; sarung tangan mekanik",
        "Sarung tangan nitrile; kacamata safety; bersihkan tumpahan segera; ventilasi area kerja",
        "Pasang barrier; pengujian satu orang; komunikasi radio antar teknisi",
        "Earplug wajib di area produksi; rotasi kerja untuk batasi durasi paparan",
    ],
})

KESIMPULAN = [
    "Sistem pemeliharaan hoist crane di PT Timur Megah Steel masih bersifat reaktif "
    "(corrective maintenance), sehingga menyebabkan risiko downtime tinggi dan menghambat produksi.",
    "Analisis pola kerusakan dengan metode 5 Why menunjukkan kerusakan paling sering terjadi pada "
    "sistem kelistrikan & kontrol, sistem penggerak motor/dinamo, sistem mekanik, dan komponen yang "
    "memerlukan overhaul terjadwal. Penyebab utamanya kurangnya inspeksi berkala dan overload.",
    "Perusahaan memiliki peluang besar bertransisi dari corrective maintenance menuju perawatan "
    "terencana: Preventive (PM), Predictive (PdM), Total Productive Maintenance (TPM), dan "
    "Reliability-Centered Maintenance (RCM).",
    "Aspek K3 mencakup prosedur LOTO dan APD. Penilaian risiko dengan Matriks HIRARC menunjukkan "
    "masih ada potensi bahaya yang memerlukan pengendalian lebih lanjut.",
    "Kerja Praktek ini memberikan pengalaman langsung memahami sistem pemeliharaan peralatan industri "
    "dan mengaplikasikan ilmu Teknik Industri di bidang manajemen perawatan serta keselamatan kerja.",
]


def kategori_risiko(nilai: int) -> str:
    if nilai <= 4:
        return "Rendah"
    if nilai <= 12:
        return "Sedang"
    return "Tinggi"


# ===========================================================================
#  HALAMAN-HALAMAN (tiap fungsi = satu halaman)
# ===========================================================================
def halaman_beranda():
    st.title("Pemeliharaan dan Perawatan Hoist Crane")
    st.subheader(f"{INFO['perusahaan']} — Laporan Kerja Praktek 2026")
    st.markdown(
        f"""
Dashboard ini merangkum hasil Kerja Praktek mengenai sistem pemeliharaan dan
perawatan **hoist crane** di {INFO['perusahaan']}, berdasarkan **{INFO['total_kasus']}
kasus kerusakan** yang tercatat selama periode **{INFO['periode']}**.
"""
    )

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Kasus", INFO["total_kasus"])
    c2.metric("Kategori Sistem", len(KLASIFIKASI))
    top = KLASIFIKASI.iloc[0]
    c3.metric("Kerusakan Dominan", f"{top['Persentase']}%", help=top["Kategori Kerusakan"])
    risiko_tinggi = int((HIRARC["Tingkat Risiko"] == "Tinggi").sum())
    c4.metric("Aktivitas Risiko Tinggi", f"{risiko_tinggi} dari {len(HIRARC)}")

    st.divider()
    left, right = st.columns([1.1, 1])
    with left:
        st.markdown("#### Distribusi Kerusakan per Sistem Komponen")
        fig = px.pie(KLASIFIKASI, names="Kategori Kerusakan", values="Jumlah", hole=0.45,
                     color_discrete_sequence=px.colors.sequential.Blues_r)
        fig.update_traces(textinfo="percent+label", textposition="inside")
        fig.update_layout(showlegend=False, margin=dict(t=10, b=10, l=10, r=10), height=380)
        st.plotly_chart(fig, use_container_width=True)
    with right:
        st.markdown("#### Temuan Utama")
        st.markdown(
            """
- **Sistem kelistrikan & kontrol** adalah titik lemah utama (52,2% kasus).
- **Kabel listrik** jadi komponen paling sering rusak akibat tidak ada proteksi routing.
- Sistem perawatan masih **reaktif** — belum ada *Preventive Maintenance* terjadwal.
- Terdapat **2 aktivitas berisiko tinggi** menurut analisis HIRARC.
"""
        )
        st.info("Rekomendasi inti: transisi dari *corrective* ke *preventive maintenance* "
                "yang terjadwal dan terdokumentasi.", icon="💡")

    st.divider()
    st.markdown("#### Identitas Kerja Praktek")
    i1, i2 = st.columns(2)
    with i1:
        st.markdown(
            f"""
- **Penulis:** {INFO['penulis']} ({INFO['nim']})
- **Program Studi:** {INFO['prodi']}, {INFO['fakultas']}
- **Kampus:** {INFO['kampus']}
- **Periode KP:** {INFO['periode']}
"""
        )
    with i2:
        st.markdown(
            f"""
- **Perusahaan:** {INFO['perusahaan']}
- **Bidang Usaha:** {INFO['bidang']}
- **Alamat:** {INFO['alamat']}
- **Pembimbing Lapangan:** {INFO['pembimbing_lapangan']}
"""
        )


def halaman_profil():
    st.title("🏢 Profil Perusahaan")
    st.subheader(INFO["perusahaan"])
    st.markdown(
        f"""
**{INFO['perusahaan']}** adalah perusahaan manufaktur yang bergerak di bidang
**produksi komponen pengikat (fastener)** berupa baut dan mur berbagai ukuran.

- **Alamat:** {INFO['alamat']}
- **Bidang usaha:** {INFO['bidang']}
"""
    )
    st.divider()
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("### 🎯 Visi")
        st.success(f"“{VISI}”")
    with col2:
        st.markdown("### 🧭 Misi")
        for m in MISI:
            st.markdown(f"- {m}")

    st.divider()
    st.markdown("### 🏆 Prestasi Perusahaan")
    cols = st.columns(len(PRESTASI))
    for col, (judul, deskripsi) in zip(cols, PRESTASI):
        with col:
            st.markdown(f"**{judul}**")
            st.caption(deskripsi)

    st.divider()
    st.markdown("### 📜 Sejarah Singkat")
    for tahun, peristiwa in SEJARAH:
        st.markdown(f"**{tahun}** — {peristiwa}")

    st.divider()
    st.markdown("### 📦 Kategori Produk")
    st.dataframe(PRODUK, use_container_width=True, hide_index=True)
    st.caption("Sumber: PT Timur Megah Steel (Tabel 2.1).")


def halaman_log():
    st.title("📋 Log Kegiatan Pemeliharaan & Perawatan")
    st.caption(f"{INFO['total_kasus']} kasus kerusakan dan tindakan selama periode {INFO['periode']}.")
    df = LOG_KEGIATAN
    c1, c2 = st.columns([1, 2])
    with c1:
        kategori = st.multiselect("Filter kategori", sorted(df["Kategori"].unique()),
                                  default=sorted(df["Kategori"].unique()))
    with c2:
        cari = st.text_input("Cari kata kunci (mis. 'kabel', 'dinamo', 'trafo')", "")

    filtered = df[df["Kategori"].isin(kategori)]
    if cari.strip():
        mask = (filtered["Kegiatan / Permasalahan"].str.contains(cari, case=False, na=False)
                | filtered["Tindakan"].str.contains(cari, case=False, na=False))
        filtered = filtered[mask]

    st.markdown(f"**{len(filtered)}** kasus ditampilkan dari total **{len(df)}**.")
    st.dataframe(filtered, use_container_width=True, hide_index=True)

    st.divider()
    st.markdown("#### Jumlah Kasus per Kategori (hasil filter)")
    ringkas = filtered["Kategori"].value_counts().reset_index()
    ringkas.columns = ["Kategori", "Jumlah Kasus"]
    if not ringkas.empty:
        fig = px.bar(ringkas, x="Jumlah Kasus", y="Kategori", orientation="h",
                     text="Jumlah Kasus", color="Jumlah Kasus", color_continuous_scale="Blues")
        fig.update_layout(coloraxis_showscale=False, height=320, yaxis_title="",
                          margin=dict(t=10, b=10, l=10, r=10))
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("Tidak ada data sesuai filter.")
    st.caption("Sumber: Data diolah oleh penulis (Tabel 3.1).")


def halaman_analisis():
    st.title("📊 Analisis Pola Kerusakan")
    st.caption(f"Berdasarkan {INFO['total_kasus']} kasus pada log kegiatan.")

    st.markdown("### Klasifikasi Kerusakan Berdasarkan Sistem Komponen")
    col1, col2 = st.columns(2)
    with col1:
        fig1 = px.bar(KLASIFIKASI.sort_values("Jumlah"), x="Jumlah", y="Kategori Kerusakan",
                      orientation="h", text="Jumlah", color="Jumlah", color_continuous_scale="Blues")
        fig1.update_layout(coloraxis_showscale=False, height=360, yaxis_title="",
                           margin=dict(t=10, b=10, l=10, r=10))
        st.plotly_chart(fig1, use_container_width=True)
    with col2:
        fig2 = px.pie(KLASIFIKASI, names="Kategori Kerusakan", values="Persentase", hole=0.4,
                      color_discrete_sequence=px.colors.sequential.Blues_r)
        fig2.update_traces(textinfo="percent", textposition="inside")
        fig2.update_layout(height=360, margin=dict(t=10, b=10, l=10, r=10),
                           legend=dict(orientation="h", y=-0.1))
        st.plotly_chart(fig2, use_container_width=True)

    st.dataframe(KLASIFIKASI, use_container_width=True, hide_index=True,
                 column_config={"Persentase": st.column_config.NumberColumn(format="%.1f %%")})
    st.caption("Sumber: Data diolah oleh penulis (Tabel 3.2).")

    st.divider()
    st.markdown("### Frekuensi Kerusakan Berdasarkan Komponen")
    fig3 = px.bar(FREKUENSI.sort_values("Jumlah Kasus"), x="Jumlah Kasus", y="Komponen",
                  orientation="h", text="Jumlah Kasus", color="Jumlah Kasus",
                  color_continuous_scale="Tealgrn")
    fig3.update_layout(coloraxis_showscale=False, height=360, yaxis_title="",
                       margin=dict(t=10, b=10, l=10, r=10))
    st.plotly_chart(fig3, use_container_width=True)
    st.dataframe(FREKUENSI, use_container_width=True, hide_index=True,
                 column_config={"Persentase": st.column_config.NumberColumn(format="%.1f %%")})
    st.caption("Sumber: Data diolah oleh penulis (Tabel 3.3).")
    st.info("Kabel listrik (32,6%) dan motor/dinamo (30,4%) menyumbang lebih dari separuh total "
            "kerusakan — keduanya berakar pada tidak adanya proteksi routing kabel dan PM terjadwal.",
            icon="🔍")


def halaman_5why():
    st.title("❓ Analisis Akar Penyebab (5 Why)")
    st.caption("Pilih kategori untuk melihat rantai sebab hingga akar masalahnya.")
    kategori = st.selectbox("Pilih kategori kerusakan", list(FIVE_WHY.keys()))
    st.markdown(f"### {kategori}")
    for masalah, whys in FIVE_WHY[kategori]:
        with st.expander(f"⚠️ {masalah}", expanded=False):
            for i, w in enumerate(whys, start=1):
                st.markdown(f"**Why {i}:** {w}")
            st.success(f"**Akar penyebab:** {whys[-1]}", icon="🎯")
    st.divider()
    st.info("Hampir seluruh kategori bermuara pada akar masalah yang sama: belum diterapkannya "
            "**Preventive Maintenance terstruktur** dan **kurangnya SOP** yang dipahami operator.",
            icon="💡")
    st.caption("Sumber: Data diolah oleh penulis (Tabel 3.4 – 3.7).")


def halaman_strategi():
    st.title("🛠️ Strategi Manajemen Perawatan")
    st.caption("Perbandingan lima strategi perawatan sebagai dasar usulan transisi.")
    st.dataframe(STRATEGI, use_container_width=True, hide_index=True)
    st.caption("Sumber: Data diolah oleh penulis (Tabel 3.9).")
    st.divider()
    st.markdown("### Posisi Saat Ini vs Arah yang Disarankan")
    col1, col2 = st.columns(2)
    with col1:
        st.error("**Saat ini: Corrective / Breakdown Maintenance**\n\n"
                 "Perbaikan baru dilakukan setelah kerusakan terjadi → downtime tidak "
                 "terprediksi dan biaya darurat tinggi.", icon="🔴")
    with col2:
        st.success("**Disarankan: Preventive → Predictive → TPM / RCM**\n\n"
                   "Perawatan terjadwal dan berbasis kondisi → keandalan naik, downtime turun, "
                   "umur pakai komponen lebih panjang.", icon="🟢")
    st.divider()
    st.markdown("### ✅ Kesimpulan Kerja Praktek")
    for i, k in enumerate(KESIMPULAN, start=1):
        st.markdown(f"**{i}.** {k}")
    st.caption("Sumber: Bab IV Laporan Kerja Praktek.")


def halaman_k3():
    st.title("⚠️ Keselamatan Kerja (K3) & Analisis HIRARC")
    st.caption("Identifikasi bahaya dan penilaian risiko dengan metode HIRARC.")

    st.markdown("### Identifikasi Bahaya & Penilaian Risiko")

    def _warna(row):
        warna = {"Tinggi": "#f8d7da", "Sedang": "#fff3cd", "Rendah": "#d4edda"}
        return [f"background-color: {warna.get(row['Tingkat Risiko'], '')}"] * len(row)

    st.dataframe(HIRARC.style.apply(_warna, axis=1), use_container_width=True, hide_index=True)
    st.caption("S = Severity, L = Likelihood, R = S × L. Sumber: Tabel 3.10.")

    st.divider()
    st.markdown("### Distribusi Tingkat Risiko")
    dist = HIRARC["Tingkat Risiko"].value_counts().reset_index()
    dist.columns = ["Tingkat Risiko", "Jumlah"]
    fig = px.bar(dist, x="Tingkat Risiko", y="Jumlah", text="Jumlah", color="Tingkat Risiko",
                 color_discrete_map={"Tinggi": "#dc3545", "Sedang": "#ffc107", "Rendah": "#28a745"})
    fig.update_layout(showlegend=False, height=320, margin=dict(t=10, b=10, l=10, r=10))
    st.plotly_chart(fig, use_container_width=True)

    st.divider()
    st.markdown("### Matriks HIRARC 5 × 5")
    sev = ["1 (Sangat Rendah)", "2 (Rendah)", "3 (Sedang)", "4 (Tinggi)", "5 (Sangat Tinggi)"]
    lik = ["1 (Sangat Jarang)", "2 (Jarang)", "3 (Kadang)", "4 (Mungkin)", "5 (Hampir Pasti)"]
    matrix = [[(s + 1) * (l + 1) for s in range(5)] for l in range(5)]
    mdf = pd.DataFrame(matrix, index=lik, columns=sev)
    fig_m = px.imshow(mdf, text_auto=True, aspect="auto",
                      color_continuous_scale=[[0, "#28a745"], [0.48, "#ffc107"],
                                              [0.52, "#fd7e14"], [1, "#dc3545"]],
                      labels=dict(x="Severity (S)", y="Likelihood (L)", color="Nilai Risiko"))
    fig_m.update_layout(height=420, margin=dict(t=20, b=10, l=10, r=10))
    fig_m.update_yaxes(autorange="reversed")
    st.plotly_chart(fig_m, use_container_width=True)
    st.caption("Rendah (R = 1–4) · Sedang (R = 5–12) · Tinggi (R = 13–25). Sumber: Tabel 3.11.")

    st.divider()
    st.markdown("### 🧮 Kalkulator Risiko")
    st.caption("Hitung tingkat risiko untuk aktivitas perawatan baru.")
    col1, col2, col3 = st.columns(3)
    with col1:
        s = st.slider("Severity (S)", 1, 5, 3)
    with col2:
        l = st.slider("Likelihood (L)", 1, 5, 3)
    with col3:
        r = s * l
        tingkat = kategori_risiko(r)
        st.metric("Nilai Risiko (R = S × L)", r, delta=tingkat, delta_color="off")
    if tingkat == "Tinggi":
        st.error(f"Tingkat risiko **{tingkat}** — perlu pengendalian prioritas segera.", icon="🔴")
    elif tingkat == "Sedang":
        st.warning(f"Tingkat risiko **{tingkat}** — perlu pengendalian terjadwal.", icon="🟡")
    else:
        st.success(f"Tingkat risiko **{tingkat}** — dapat diterima dengan kontrol standar.", icon="🟢")


# ===========================================================================
#  NAVIGASI SIDEBAR (pengganti folder pages/)
# ===========================================================================
HALAMAN = {
    "🏠 Beranda": halaman_beranda,
    "🏢 Profil Perusahaan": halaman_profil,
    "📋 Log Kegiatan": halaman_log,
    "📊 Analisis Kerusakan": halaman_analisis,
    "❓ Analisis 5 Why": halaman_5why,
    "🛠️ Strategi Perawatan": halaman_strategi,
    "⚠️ K3 & HIRARC": halaman_k3,
}

with st.sidebar:
    st.markdown("### 🏗️ Dashboard Kerja Praktek")
    st.markdown(f"**{INFO['penulis']}**")
    st.caption(f"NIM {INFO['nim']} — {INFO['prodi']}")
    st.caption(INFO["kampus"])
    st.divider()
    pilihan = st.radio("Navigasi", list(HALAMAN.keys()), label_visibility="collapsed")
    st.divider()
    st.caption("Sumber data: Laporan Kerja Praktek 2026.")

# Render halaman terpilih
HALAMAN[pilihan]()

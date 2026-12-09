# -*- coding: utf-8 -*-
"""bab32_c18.py — Bab 18 Buku 32: Aplikasi: Menghitung Nilai Numerik dari Deret Taylor."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 penerapan taksiran galat pada nilai numerik."
S2 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh perhitungan nilai dengan jaminan ketelitian."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 perhitungan nilai dan ketelitian."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh penghitungan sinus dan eksponen."

BAB = bab(
    "Aplikasi: Menghitung Nilai Numerik dari Deret Taylor",
    "Bab ini memakai deret Taylor untuk menghitung nilai fungsi sampai ketelitian yang dijamin, lengkap dengan pemilihan "
    "pusat dan orde.",
    "Setiap perhitungan dituntut menyertakan jaminan ketelitian. Nilai tanpa jaminan dianggap belum menjawab pertanyaan "
    "ketelitian.",
    s(
        "Menghitung nilai dengan pusat nol",
        "Pembaca mampu menghitung nilai fungsi di dekat nol dengan deret pusat nol dan jaminan ketelitian.",
        ["Pusat nol", "Orde minimum", "Batas galat"],
        "Untuk sasaran dekat nol, deret pusat nol sudah memadai. Orde minimum ditentukan dari toleransi, dan batas galat "
        "dihitung dengan sisa Lagrange.",
        "Tentukan orde dari toleransi, hitung T_n pada titiknya, lalu tulis hasil beserta batas galatnya.",
        "Contoh: e^{0,1} ≈ 1,105167 dengan n = 3 memberi batas galat 0,0000046. Latihan: hitung sin 0,2 dengan jaminan "
        "10⁻⁴.",
        "Pembahasan tidak menuntut batas terketat; batas aman dari M dianggap cukup.",
        "Subbab ini melanjutkan aplikasi nilai Bab 11 dan menjadi langkah pertama bab ini.",
        "Menghitung nilai tanpa memeriksa orde yang diperlukan.",
        S2,
    ),
    s(
        "Memindahkan pusat untuk sasaran jauh",
        "Pembaca mampu memilih pusat yang lebih dekat agar orde yang diperlukan turun.",
        ["Pusat dekat sasaran", "Penurunan orde", "Perbandingan banyak suku"],
        "Sasaran yang jauh dari nol menuntut orde tinggi bila pusatnya nol. Memindahkan pusat ke titik yang dekat dengan "
        "sasaran menurunkan orde secara nyata.",
        "Hitung orde untuk pusat nol, hitung orde untuk pusat dekat, bandingkan, lalu pilih yang lebih hemat.",
        "Contoh: ln(1,5) memerlukan orde jauh lebih tinggi di pusat 0 daripada di pusat 1. Latihan: bandingkan orde untuk "
        "√4,5 di pusat 4 dan pusat 0.",
        "Pembahasan tidak membahas pemilihan pusat secara optimasi; dua kandidat dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan memakai pemilihan pusat Bab 16.",
        "Mempertahankan pusat nol lalu menambah orde berkali-kali.",
        S1,
    ),
    s(
        "Menjamin angka yang dapat dipercaya",
        "Pembaca mampu menentukan banyak angka yang dapat dipercaya dari batas galat.",
        ["Batas galat", "Angka pertama yang tidak dijamin", "Pembulatan hasil"],
        "Banyak angka yang dapat dipercaya ditentukan oleh besarnya batas galat. Angka pertama yang posisinya lebih kecil "
        "daripada batas galat tidak dijamin.",
        "Hitung batas galat, bandingkan dengan posisi angka desimal, lalu tulis hasil sampai angka yang dijamin.",
        "Contoh: hasil 1,105167 dengan batas 0,0000046 dapat dipercaya sampai empat angka desimal. Latihan: tentukan angka "
        "yang dijamin untuk batas 0,002.",
        "Pembahasan tidak membahas aturan pembulatan formal; posisi angka terhadap batas yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti jaminan ketelitian.",
        "Menuliskan semua angka hasil hitung tanpa memeriksa batas galatnya.",
        S4,
    ),
    s(
        "Menghitung nilai trigonometri dan logaritma",
        "Pembaca mampu menghitung nilai sinus, kosinus, dan logaritma lewat deret dengan jaminan ketelitian.",
        ["Deret sinus dan kosinus", "Deret logaritma", "Satuan radian"],
        "Nilai trigonometri dihitung dengan deret pusat nol dalam satuan radian. Nilai logaritma memakai deret ln(1 + x) "
        "dengan sasaran ditulis sebagai 1 + x.",
        "Tulis sasarannya dalam bentuk deret yang sesuai, tentukan orde, hitung, lalu sertakan batas galatnya.",
        "Contoh: cos 0,3 ≈ 0,9553375 dengan n = 4 dan batas galat 0,0000011. Latihan: hitung ln 1,25 dengan n = 4.",
        "Pembahasan tidak membahas konversi satuan derajat; seluruh nilai dinyatakan dalam radian.",
        "Subbab ini melanjutkan Subbab A dan merangkum deret dasar Bab 3 dan Bab 4.",
        "Memakai derajat tanpa mengonversi ke radian.",
        S3,
    ),
    s(
        "Menyusun laporan perhitungan numerik",
        "Pembaca mampu menuliskan laporan perhitungan numerik yang lengkap.",
        ["Fungsi dan titik", "Pusat dan orde", "Hasil dan jaminan ketelitian"],
        "Laporan perhitungan memuat fungsi, titik sasaran, pusat, orde, hasil, dan jaminan ketelitian. Struktur itu "
        "memudahkan pemeriksaan dan pemakaian ulang hasilnya.",
        "Tulis kelima unsur itu berurutan, lalu periksa bahwa jaminan ketelitiannya konsisten dengan batas galat.",
        "Contoh: laporan untuk e^{0,1} memuat pusat 0, n = 3, hasil 1,105167, jaminan empat angka. Latihan: susun laporan "
        "untuk sin 0,2.",
        "Pembahasan tidak mengatur format baku; kelengkapan unsur yang dinilai.",
        "Subbab ini menutup Bab 18 dan menyambung ke latihan lintas topik Bab 19.",
        "Menuliskan hasil tanpa menyebut orde dan jaminan ketelitiannya.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab31_c12.py — Bab 12 Buku 31: Latihan Operasi Deret Pangkat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 soal latihan operasi deret."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, himpunan latihan manipulasi deret."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 soal operasi deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal penggeseran indeks dan turunan deret."

BAB = bab(
    "Latihan Operasi Deret Pangkat",
    "Bab ini melatih penjumlahan, pengurangan, perkalian, turunan, dan integrasi deret pangkat dalam bentuk soal "
    "bertingkat.",
    "Setiap jawaban menuntut pemeriksaan dua suku pertama dan penyebutan daerah kekonvergenan hasilnya. Kedua hal itu "
    "menjadi bagian penilaian.",
    s(
        "Latihan penjumlahan dan penggeseran indeks",
        "Pembaca mampu menjumlahkan deret pangkat yang indeks awalnya berbeda.",
        ["Penyamaan indeks", "Penjumlahan koefisien", "Daerah hasil"],
        "Penjumlahan menuntut indeks yang sejajar. Pergeseran dilakukan lebih dahulu, lalu koefisien suku berpangkat sama "
        "dijumlahkan.",
        "Geser salah satu deret, sejajarkan pangkatnya, jumlahkan koefisien, lalu tulis daerah dan dua suku pertamanya.",
        "Contoh: ∑ dari k=0 x^k/k! + ∑ dari k=1 x^k/k! memberi koefisien 2/k! untuk k ≥ 1. Latihan: jumlahkan "
        "∑ x^k dan ∑ dari k=1 x^k/2^k.",
        "Pembahasan tidak memakai pergeseran yang mengubah pusat deret; hanya indeksnya yang bergeser.",
        "Subbab ini merangkum Bab 4 dalam bentuk soal.",
        "Menjumlahkan koefisien yang pangkatnya belum sejajar.",
        S2,
    ),
    s(
        "Latihan perkalian deret sampai orde tertentu",
        "Pembaca mampu menghitung hasil kali dua deret sampai orde yang diminta.",
        ["Orde yang diminta", "Pengumpulan pangkat", "Pemeriksaan hasil"],
        "Hasil kali deret dihitung sampai orde tertentu dengan mengumpulkan semua pasangan yang jumlah pangkatnya tidak "
        "melebihi orde itu.",
        "Tetapkan orde, kalikan pasangan yang relevan, kumpulkan menurut pangkat, lalu periksa hasilnya pada satu titik.",
        "Contoh: (1 + x + x²)(1 − x + x²) sampai orde 3 memberi 1 + x² + x⁴ yang dipotong pada x². Latihan: hitung "
        "(1 + x/2 + x²/8)(1 − x/2) sampai orde 3.",
        "Pembahasan tidak menuntut penulisan suku sisa; cukup suku sampai orde yang diminta.",
        "Subbab ini merangkum Bab 5 dalam bentuk soal.",
        "Membuang pasangan yang sebenarnya masih menyumbang pada orde yang diminta.",
        S3,
    ),
    s(
        "Latihan turunan deret",
        "Pembaca mampu menurunkan deret pangkat dan menyesuaikan indeks hasilnya.",
        ["Turunan suku", "Pergeseran indeks", "Radius tetap"],
        "Turunan deret dilakukan suku demi suku dengan menurunkan pangkat dan mengalikan koefisien. Indeks hasilnya "
        "bergeser dan radiusnya tetap.",
        "Turunkan suku umumnya, sesuaikan indeks awal, tulis hasilnya, lalu periksa dua suku pertama.",
        "Contoh: turunan ∑ x^k/k adalah ∑ x^{k−1} yang sama dengan 1/(1 − x). Latihan: turunkan ∑ x^k/k² dan tulis tiga "
        "suku pertamanya.",
        "Pembahasan tidak memakai aturan turunan hasil kali pada deret; hanya turunan suku tunggal.",
        "Subbab ini merangkum Bab 6 Subbab A dalam bentuk soal.",
        "Menurunkan deret tanpa mengalikan koefisien dengan pangkatnya.",
        S1,
    ),
    s(
        "Latihan integrasi deret",
        "Pembaca mampu mengintegrasikan deret pangkat dan menentukan konstanta integrasinya.",
        ["Integral suku", "Pembagi k + 1", "Konstanta dari nilai di pusat"],
        "Integrasi deret dilakukan suku demi suku dengan pembagi k + 1. Konstanta integrasi ditentukan dari nilai fungsi "
        "di pusat deret.",
        "Integrasikan suku umumnya, tentukan konstanta dari nilai di pusat, lalu tulis hasilnya beserta daerahnya.",
        "Contoh: integral ∑ x^k memberi ∑ x^{k+1}/(k+1) yang bernilai 0 di pusat. Latihan: integrasikan ∑ x^k/3^k.",
        "Pembahasan tidak membahas integrasi deret yang pusatnya bukan nol; pusat disamakan lebih dahulu.",
        "Subbab ini merangkum Bab 6 Subbab B dalam bentuk soal.",
        "Menentukan konstanta integrasi dari titik selain pusat deret.",
        S4,
    ),
    s(
        "Latihan membentuk deret fungsi baru",
        "Pembaca mampu memilih operasi yang tepat untuk memperoleh deret suatu fungsi.",
        ["Fungsi yang dituju", "Operasi yang sesuai", "Pemeriksaan hasil"],
        "Deret fungsi baru dibentuk dari deret geometri dengan operasi yang sesuai bentuk fungsinya. Turunan untuk "
        "penyebut berpangkat, integrasi untuk logaritma, dan substitusi untuk bentuk tergeser.",
        "Kenali bentuk fungsinya, pilih operasi, jalankan, lalu periksa hasilnya dengan ketunggalan koefisien.",
        "Contoh: 1/(1 − x)² diperoleh lewat turunan ∑ x^k. Latihan: bentuk deret untuk ln(1 − x) lewat integrasi.",
        "Pembahasan tidak memakai operasi gabungan lebih dari dua langkah dalam satu soal.",
        "Subbab ini menutup Bab 12 dan menyambung ke kesalahan umum Bab 13.",
        "Memilih operasi tanpa memeriksa hasilnya terhadap koefisien yang seharusnya.",
        S2,
    ),
)

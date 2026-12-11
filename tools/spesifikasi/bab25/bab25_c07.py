# -*- coding: utf-8 -*-
"""bab25_c07.py — Bab 7 Buku 25: Potensial hingga Konstanta dan Energi Potensial."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 tetapan potensial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 acuan energi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Potential Constants and Reference Points*."

BAB = bab(
    "Potensial hingga Konstanta dan Energi Potensial",
    "Bab ini membahas kebebasan konstanta potensial dan kaitannya dengan titik acuan energi.",
    "Tanpa pemilihan acuan energi yang baku untuk setiap sistem fisika; acuan ditetapkan menurut kebutuhan soal.",
    s(
        "Penambahan konstanta pada potensial",
        "Pembaca mampu menambahkan konstanta, lalu menunjukkan hasil kerjanya tidak berubah.",
        ["Kebebasan konstanta", "Gradien yang tidak terpengaruh", "Contoh φ = x² y + C"],
        "Potensial hanya tertentu sampai sebuah konstanta karena turunan konstanta itu nol. Penambahan konstanta tidak mengubah "
        "medan yang dihasilkan maupun kerja antara dua titik.",
        "Pertama tambahkan konstanta pada potensial, lalu hitung gradiennya, kemudian periksa medannya tetap, misalnya "
        "φ = x² y + C.",
        "Contoh: potensial x² y + 5 memberi medan yang sama dengan x² y − 2. Latihan: periksa gradien potensial x y + 10.",
        "Pembahasan tidak membahas pemilihan konstanta berdasarkan syarat batas; pemilihan itu bebas.",
        "Subbab ini memakai Subbab B Bab 6 dan Subbab A Bab 2.",
        "Menganggap konstanta mengubah medan sehingga hasil ujinya berbeda.",
        S1,
    ),
    s(
        "Memilih titik acuan energi",
        "Pembaca mampu memilih acuan, lalu menyesuaikan konstanta potensialnya.",
        ["Acuan sebagai titik potensial nol", "Penyesuaian konstanta", "Contoh pegas dengan acuan di simpangan nol"],
        "Titik acuan energi ditetapkan sebagai tempat potensial bernilai nol. Konstanta potensial disesuaikan agar nilai di titik "
        "acuan itu benar-benar nol.",
        "Pertama pilih titik acuannya, lalu hitung potensial di titik itu, kemudian sesuaikan konstantanya, misalnya pegas dengan "
        "acuan di simpangan nol.",
        "Contoh: potensial pegas −k x²/2 sudah nol di x = 0 sehingga konstantanya nol. Latihan: sesuaikan konstanta bila acuannya "
        "di x = 1.",
        "Pembahasan tidak membahas acuan pada medan dengan singularitas; acuan selalu dipilih di titik halus.",
        "Subbab ini memakai Subbab A dan kerja pegas Buku 24 Bab 6.",
        "Memilih acuan di titik yang tidak termasuk domain medan.",
        S2,
    ),
    s(
        "Energi potensial sebagai fungsi negatif kerja",
        "Pembaca mampu menghubungkan keduanya, lalu menghitung kerja dari energi potensial.",
        ["Hubungan U dan φ yang bertanda berlawanan", "Kerja sebagai penurunan energi", "Contoh gravitasi"],
        "Energi potensial fisika biasanya ditulis sebagai negatif potensial matematis, sehingga kerja medan sama dengan penurunan "
        "energi potensial. Tanda itu perlu disepakati sebelum perhitungan dimulai.",
        "Pertama tetapkan konvensinya, lalu hitung energi potensialnya, kemudian turunkan kerjanya, misalnya gravitasi.",
        "Contoh: energi potensial gravitasi m g y memberi kerja −m g Δy saat benda naik. Latihan: hitung kerja gravitasi untuk "
        "kenaikan 4 meter dengan m g = 20.",
        "Pembahasan tidak membahas energi potensial listrik secara rinci; contohnya ada pada Bab 9.",
        "Subbab ini memakai Subbab B dan kerja gravitasi Buku 24 Bab 6.",
        "Menukar tanda antara energi potensial dan potensial matematis.",
        S3,
    ),
    s(
        "Potensial dengan acuan di tak hingga",
        "Pembaca mampu memilih acuan jauh, lalu menjelaskan akibatnya pada nilai potensial.",
        ["Acuan di tak hingga", "Potensial yang menuju nol", "Contoh gravitasi Newton"],
        "Pada medan yang melemah jauh dari pusat, acuan sering dipilih di tak hingga agar potensial di sana nol. Nilai potensial "
        "lalu menjadi negatif di dekat pusat.",
        "Pertama pilih acuan di tak hingga, lalu hitung potensialnya, kemudian periksa tandanya di dekat pusat, misalnya gravitasi "
        "Newton.",
        "Contoh: potensial gravitasi Newton −G M/r bernilai nol di tak hingga dan negatif di r berhingga. Latihan: tentukan tanda "
        "potensial listrik muatan positif.",
        "Pembahasan tidak membahas medan yang tidak melemah di tak hingga; contoh memakai medan berpangkat negatif.",
        "Subbab ini memakai Subbab B dan Subbab E Bab 2.",
        "Memilih acuan di tak hingga untuk medan yang tidak melemah di sana.",
        S1,
    ),
    s(
        "Kasus batas: acuan yang membuat potensial tak terdefinisi",
        "Pembaca mampu memeriksa kelayakan acuan, lalu memilih acuan lain.",
        ["Acuan di titik singular", "Konstanta yang tidak berhingga", "Contoh medan 1/r"],
        "Acuan yang diletakkan pada titik singular membuat potensial tak terdefinisi di sana. Acuan seperti itu harus diganti titik "
        "halus lain dalam domain.",
        "Pertama periksa kehalusan titik acuannya, lalu hitung potensialnya, kemudian ganti acuan bila perlu, misalnya medan 1/r.",
        "Contoh: acuan di r = 0 untuk potensial −1/r tidak sah sehingga acuan dipindah ke r = 1. Latihan: pilih acuan sah untuk "
        "potensial ln r.",
        "Pembahasan tidak membahas pergeseran acuan secara rinci; pergeseran hanya mengubah konstanta.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian konstanta potensial.",
        "Memakai acuan pada singularitas sehingga nilai potensialnya tak berhingga.",
        S2,
    ),
)

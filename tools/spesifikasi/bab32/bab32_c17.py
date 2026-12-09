# -*- coding: utf-8 -*-
"""bab32_c17.py — Bab 17 Buku 32: Tinjauan Terpadu Deret Taylor."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10–11.11 ringkasan deret Taylor."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, ringkasan rumus dan batas galat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 ikhtisar deret Taylor."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, ikhtisar sifat utama."

BAB = bab(
    "Tinjauan Terpadu Deret Taylor",
    "Bab ini menyusun seluruh isi Buku 32 menjadi satu peta: koefisien, daerah berlaku, batas galat, dan syarat "
    "kesetaraan.",
    "Bab ini bersifat tinjauan dan tidak menambah teorema. Rujukan tiap butir diarahkan ke bab asalnya agar dapat "
    "ditelusuri kembali.",
    s(
        "Peta koefisien dan pusat",
        "Pembaca mampu menghubungkan pusat pengembangan dengan bentuk koefisien dan pangkatnya.",
        ["Pusat a", "Koefisien dari turunan", "Pangkat (x − a)"],
        "Koefisien ditentukan oleh turunan di pusat, sedangkan pangkat ditentukan oleh pusatnya. Kedua unsur ini harus "
        "selalu ditulis bersama agar deretnya sah.",
        "Tentukan pusat, hitung koefisien, lalu tulis deret beserta pangkat yang sesuai pusat itu.",
        "Contoh: pusat 1 pada ln x memberi koefisien (−1)^{k+1}/k dengan pangkat (x − 1). Latihan: susun peta untuk "
        "√x di pusat 4.",
        "Pembahasan tidak mengulang contoh perhitungan; peta kaitannya yang ditampilkan.",
        "Subbab ini merangkum Bab 2 dan Bab 6 dalam bentuk peta.",
        "Menuliskan koefisien yang benar dengan pangkat yang salah pusatnya.",
        S2,
    ),
    s(
        "Peta deret dasar dan turunannya",
        "Pembaca mampu menghubungkan deret dasar dengan operasi yang menghasilkannya.",
        ["e^x dan turunannya", "sin dan cos", "Logaritma dan binomial"],
        "Deret dasar saling terhubung lewat turunan dan integrasi: sinus dan kosinus saling bertukar, logaritma diperoleh "
        "dari integrasi geometri, dan binomial mencakup akar.",
        "Susun deret dasar dalam satu tabel, lalu tandai operasi yang menghubungkan pasangannya.",
        "Contoh: turunan deret sinus memberi deret kosinus. Latihan: tandai hubungan antara e^x dan dirinya sendiri.",
        "Pembahasan tidak menambah deret fungsi khusus di luar yang dibahas.",
        "Subbab ini merangkum Bab 3 sampai Bab 5 dalam bentuk peta.",
        "Menghubungkan deret dasar tanpa memeriksa kesesuaian daerah berlakunya.",
        S1,
    ),
    s(
        "Peta daerah berlaku",
        "Pembaca mampu menentukan daerah berlaku setiap deret dari bentuk fungsinya.",
        ["Radius dari singularitas", "Batas logaritma", "Batas binomial"],
        "Daerah berlaku bergantung pada titik singular fungsi dan bergeser bersama pusatnya. Deret eksponen dan "
        "trigonometri berlaku di seluruh garis real, sedangkan logaritma dan binomial beradius satu.",
        "Tentukan singularitasnya, hitung jaraknya ke pusat, lalu tulis daerah berlakunya.",
        "Contoh: deret ln(1 + x) berlaku untuk −1 < x ≤ 1. Latihan: tentukan daerah untuk (1 + x)^{1/2}.",
        "Pembahasan tidak memeriksa ujung setiap selang; contoh dipilih agar batasnya jelas.",
        "Subbab ini merangkum Bab 4 Subbab B dan Bab 5 Subbab D.",
        "Menyalin daerah deret berpusat nol pada pengembangan berpusat lain.",
        S3,
    ),
    s(
        "Peta batas galat",
        "Pembaca mampu memilih bentuk batas galat yang sesuai dengan jenis deret.",
        ["Sisa Lagrange", "Batas deret berganti", "Batas geometri"],
        "Sisa Lagrange berlaku umum tetapi menuntut batas turunan M. Untuk deret berganti tanda dan geometri, batas yang "
        "lebih sederhana sudah tersedia.",
        "Kenali jenis deretnya, pilih bentuk batas yang paling sederhana, lalu hitung batasnya.",
        "Contoh: untuk deret berganti tanda, batas galat adalah suku pertama yang dibuang. Latihan: pilih batas untuk "
        "deret e^{−x} dengan x positif.",
        "Pembahasan tidak membandingkan ketatnya batas; pemilihan bentuk yang sesuai menjadi fokus.",
        "Subbab ini merangkum Bab 7, Bab 8, dan Buku 30 Bab 13.",
        "Memakai sisa Lagrange pada deret berganti tanda padahal batasnya sudah tersedia lebih sederhana.",
        S4,
    ),
    s(
        "Ujian mandiri atas deret Taylor",
        "Pembaca mampu menimbang penguasaannya lewat empat pertanyaan baku pada satu fungsi.",
        ["Pertanyaan koefisien", "Pertanyaan daerah", "Pertanyaan galat"],
        "Penguasaan deret Taylor terbaca dari empat jawaban: koefisiennya, deretnya, daerah berlakunya, dan batas galat "
        "aproksimasinya. Keempat jawaban itu saling melengkapi.",
        "Ambil satu fungsi, jawab keempat pertanyaan itu, lalu nilai kelengkapan alasan setiap jawaban.",
        "Contoh: untuk f(x) = cos x jawabannya 1 − x²/2 + x⁴/24, berlaku di semua x, dengan batas galat x⁶/720. Latihan: "
        "lakukan untuk f(x) = ln(1 + x).",
        "Pembahasan tidak memberi kunci jawaban; penilaian lewat kelengkapan alasan.",
        "Subbab ini menutup Bab 17 dan menyambung ke aplikasi numerik Bab 18.",
        "Menjawab deret dengan benar tetapi tidak dapat menyebut batas galatnya.",
        S2,
    ),
)

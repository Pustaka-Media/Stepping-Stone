# -*- coding: utf-8 -*-
"""bab24_c01.py — Bab 1 Buku 24: Pengantar Integral Garis Medan Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 integral garis medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 integral garis medan vektor."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Line Integrals of Vector Fields*."

BAB = bab(
    "Pengantar Integral Garis Medan Vektor dan Bedanya dengan Skalar",
    "Bab ini membedakan integral garis medan vektor dari integral skalar pada Buku 21 beserta notasi F · dr.",
    "Tanpa penilaian integral medan vektor; penilaiannya dibahas pada Bab 3.",
    s(
        "Beda integral skalar dan integral medan",
        "Pembaca mampu membandingkan kedua integral, lalu menjelaskan peran arah pada masing-masing.",
        ["Unsur ds pada integral skalar", "Unsur F · dr pada integral medan", "Contoh satu medan dan satu fungsi skalar"],
        "Integral skalar mengalikan nilai fungsi dengan panjang potongan busur, sedangkan integral medan mengalikan komponen medan "
        "dengan perpindahan berarah. Akibatnya hanya integral medan yang berubah tanda saat arah tempuh dibalik.",
        "Pertama kenali besaran yang diintegralkan, lalu tentukan unsur yang dipakai, kemudian periksa ketergantungan arahnya, "
        "misalnya satu medan dan satu fungsi skalar pada kurva yang sama.",
        "Contoh: integral medan F = ⟨0, 1⟩ sepanjang ruas dari (0, 0) ke (1, 0) bernilai nol, sedangkan integral skalar f = 1 "
        "bernilai 1. Latihan: hitung integral medan yang sama pada arah sebaliknya.",
        "Pembahasan tidak mengulang rumus integral skalar; rumus itu ada pada Buku 21 Bab 2.",
        "Subbab ini memakai integral skalar Buku 21 Bab 2 dan medan vektor Buku 22 Bab 5.",
        "Menambahkan tanda negatif pada integral skalar saat arahnya dibalik.",
        S1,
    ),
    s(
        "Notasi F · dr dan arti dr",
        "Pembaca mampu menuliskan notasi integral medan, lalu menjelaskan arti setiap lambangnya.",
        ["dr = ⟨dx, dy, dz⟩", "Hasil kali titik dengan medan", "Contoh penulisan integral garis medan"],
        "Simbol dr menyatakan vektor perpindahan kecil sepanjang kurva. Hasil kali titik F · dr memilih komponen medan yang searah "
        "perpindahan.",
        "Pertama tuliskan medan dan kurvanya, lalu nyatakan dr dalam komponen, kemudian susun hasil kali titiknya, misalnya "
        "penulisan pada satu kurva.",
        "Contoh: untuk F = ⟨P, Q⟩ dan kurva bidang, F · dr ditulis P dx + Q dy. Latihan: tuliskan F · dr untuk medan ruang "
        "⟨P, Q, R⟩.",
        "Pembahasan tidak membahas notasi diferensial bentuk pada lipatan; bentuk diferensial dipakai hanya sebagai notasi.",
        "Subbab ini memakai Subbab A dan hasil kali titik Buku 22 Bab 2.",
        "Menganggap dr sebagai panjang skalar, sehingga hasil kali titiknya tidak dapat dijalankan.",
        S2,
    ),
    s(
        "Integral medan sebagai jumlah lokal",
        "Pembaca mampu menjelaskan definisi melalui jumlah, lalu menyusun jumlah Riemann untuk satu kurva.",
        ["Potongan kurva dan perpindahan kecil", "Hasil kali titik pada tiap potongan", "Contoh ruas dari (0, 0) ke (2, 0)"],
        "Integral medan adalah limit jumlah hasil kali titik antara medan dan perpindahan pada setiap potongan kurva. Jumlah itu "
        "memperlihatkan bahwa hanya komponen searah perpindahan yang menyumbang.",
        "Pertama potong kurvanya, lalu hitung hasil kali titik tiap potongan, kemudian jumlahkan dan ambil limitnya, misalnya ruas "
        "sepanjang sumbu x.",
        "Contoh: medan F = ⟨3, 0⟩ sepanjang ruas dari (0, 0) ke (2, 0) memberi jumlah 3·2 = 6. Latihan: hitung jumlah untuk medan "
        "⟨0, 3⟩ pada ruas yang sama.",
        "Pembahasan tidak membahas kekonvergenan jumlah secara formal; medan pada contoh selalu kontinu.",
        "Subbab ini memakai Subbab B dan jumlah Riemann Buku 10 Bab 1.",
        "Menjumlahkan besar medan tanpa memproyeksikannya pada arah perpindahan.",
        S3,
    ),
    s(
        "Tafsir tanda hasil integral medan",
        "Pembaca mampu menafsirkan tanda hasil, lalu menghubungkannya dengan arah medan terhadap lintasan.",
        ["Hasil positif bila medan searah", "Hasil negatif bila berlawanan arah", "Contoh medan tetap pada ruas"],
        "Hasil positif berarti medan bekerja searah perpindahan, sedangkan hasil negatif berarti berlawanan arah. Hasil nol terjadi "
        "ketika medan tegak lurus perpindahan.",
        "Pertama tentukan arah medan dan lintasannya, lalu hitung hasilnya, kemudian tafsirkan tandanya, misalnya medan tetap pada "
        "ruas lurus.",
        "Contoh: medan ⟨2, 0⟩ pada ruas dari (0, 0) ke (3, 0) memberi 6, sedangkan medan ⟨−2, 0⟩ memberi −6. Latihan: tafsirkan "
        "hasil medan ⟨0, 2⟩ pada ruas yang sama.",
        "Pembahasan tidak membahas tafsir fisis pada konteks tertentu; tafsirannya dibatasi pada arah kerja.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 3.",
        "Membuang tanda negatif karena menganggap hasil integral selalu besaran panjang.",
        S1,
    ),
    s(
        "Kasus batas: medan tegak lurus lintasan di seluruh titik",
        "Pembaca mampu mengenali medan tegak lurus, lalu menjelaskan hasil integralnya nol.",
        ["Hasil kali titik yang lenyap", "Medan yang tidak melakukan kerja", "Contoh medan ⟨0, 3⟩ pada sumbu x"],
        "Medan yang tegak lurus lintasan di seluruh titiknya memberi hasil kali titik nol sehingga integralnya nol. Keadaan itu "
        "dikenali dari arah medan terhadap arah lintasan.",
        "Pertama tentukan arah lintasannya, lalu periksa arah medannya, kemudian simpulkan hasilnya, misalnya medan ⟨0, 3⟩ pada "
        "sumbu x.",
        "Contoh: medan ⟨0, 3⟩ tegak lurus sumbu x sehingga integralnya nol sepanjang ruas mana pun pada sumbu itu. Latihan: periksa "
        "medan ⟨0, 3⟩ pada ruas tegak x = 1.",
        "Pembahasan tidak membahas medan yang tegak lurus hanya di sebagian lintasan; bentuk itu diuji pada latihan Bab 14.",
        "Subbab ini memakai Subbab A sampai D dan menutup pengantar.",
        "Menyimpulkan integral nol karena medannya nol, padahal medannya dapat bukan nol tetapi tegak lurus.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab23_c07.py — Bab 7 Buku 23: Interpretasi Geometris Curl."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 tafsir curl."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 putaran lokal."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Meaning of Curl*."

BAB = bab(
    "Interpretasi Geometris Curl: Putaran Lokal",
    "Bab ini menafsirkan besar curl sebagai kecenderungan medan memutar benda kecil di sekitarnya.",
    "Tanpa teorema Stokes; hubungan curl dengan sirkulasi batas ada pada Buku 27.",
    s(
        "Percobaan kincir air sebagai gambaran lokal",
        "Pembaca mampu menjelaskan percobaan kincir, lalu menghubungkannya dengan besar curl.",
        ["Kincir kecil yang berputar mengikuti medan", "Besar putaran sebanding besar curl", "Contoh medan geser"],
        "Kincir kecil yang diletakkan pada satu titik akan berputar bila medan di sekitarnya tidak seimbang. Besar putarannya "
        "sebanding dengan besar curl di titik itu.",
        "Pertama bayangkan kincir pada satu titik, lalu perhatikan beda kecepatan pada kedua lengannya, kemudian hubungkan dengan "
        "curl, misalnya medan geser.",
        "Contoh: pada medan ⟨y, 0⟩ kincir berputar searah jarum jam karena curl-nya ⟨0, 0, −1⟩. Latihan: tentukan arah putar "
        "kincir pada medan ⟨0, x⟩.",
        "Pembahasan tidak membahas momen inersia kincir; gambarannya hanya dipakai sebagai alat bantu.",
        "Subbab ini memakai curl Bab 6 dan medan nonseragam Buku 22 Bab 10.",
        "Menganggap kincir selalu berputar pada medan yang panahnya panjang, padahal beda kecepatan yang menentukan.",
        S1,
    ),
    s(
        "Arah sumbu putar dari vektor curl",
        "Pembaca mampu menentukan sumbu putar, lalu menjelaskan peran arah curl di dalamnya.",
        ["Sumbu putar sejajar curl", "Aturan tangan kanan", "Contoh curl ⟨0, 0, 2⟩"],
        "Sumbu putar kincir sejajar vektor curl, dan arah putarnya mengikuti aturan tangan kanan terhadap vektor itu. Medan "
        "dengan curl sejajar sumbu z memutar kincir pada bidang xy.",
        "Pertama hitung curl-nya, lalu tentukan arahnya, kemudian tentukan arah putar dengan aturan tangan kanan, misalnya curl "
        "⟨0, 0, 2⟩.",
        "Contoh: curl ⟨0, 0, 2⟩ memberi putaran berlawanan arah jarum jam pada bidang xy. Latihan: tentukan arah putar untuk "
        "curl ⟨0, 0, −3⟩.",
        "Pembahasan tidak membahas putaran pada bidang miring; contoh memakai sumbu koordinat.",
        "Subbab ini memakai Subbab A dan hasil kali vektor Buku 22 Bab 3.",
        "Membalik arah putar karena mengabaikan aturan tangan kanan.",
        S2,
    ),
    s(
        "Curl nol dan medan irrotasional",
        "Pembaca mampu mengenali medan irrotasional, lalu menjelaskan mengapa kincirnya tidak berputar.",
        ["Curl nol di seluruh medan", "Kincir yang tidak berputar", "Contoh medan radial"],
        "Pada medan irrotasional, kincir kecil tidak berputar meskipun medannya tidak seragam. Keadaan itu terjadi karena beda "
        "kecepatan pada kedua lengan kincir saling menghapus.",
        "Pertama hitung curl-nya, lalu periksa hasilnya nol, kemudian jelaskan putaran kincirnya, misalnya medan radial.",
        "Contoh: medan radial ⟨x, y⟩ memiliki curl nol sehingga kincir tidak berputar meskipun panahnya memancar. Latihan: periksa "
        "putaran kincir pada medan ⟨2x, 2y⟩.",
        "Pembahasan tidak membahas medan dengan curl nol hanya di satu titik; contoh memakai curl nol menyeluruh.",
        "Subbab ini memakai Subbab A dan medan radial Buku 22 Bab 13.",
        "Menganggap medan yang panahnya memancar pasti memutar kincir.",
        S3,
    ),
    s(
        "Pengaruh skala pada tafsir curl",
        "Pembaca mampu menjelaskan pengaruh ukuran kincir, lalu memakai skala kecil sebagai pendekatan lokal.",
        ["Curl sebagai besaran lokal", "Ukuran kincir yang mengecil", "Contoh medan dengan curl berubah"],
        "Curl adalah besaran lokal sehingga tafsirnya paling tepat pada kincir yang sangat kecil. Pada kincir besar, medan di "
        "sepanjang lengannya sudah berubah sehingga putarannya tidak lagi mewakili satu titik.",
        "Pertama perhatikan perubahan medan pada ukuran kincir, lalu perkecil ukurannya, kemudian bandingkan hasilnya, misalnya "
        "medan dengan curl berubah.",
        "Contoh: pada medan ⟨x², 0⟩ kincir besar tidak mewakili satu titik karena curl-nya 0, tetapi medannya berubah terhadap x. "
        "Latihan: jelaskan pengaruh ukuran kincir pada medan ⟨y², 0⟩.",
        "Pembahasan tidak membahas limit ukuran kincir secara formal; gambarannya dipakai secara kualitatif.",
        "Subbab ini memakai Subbab A dan batas lokal Buku 16 Bab 1.",
        "Menganggap hasil pada kincir besar berlaku untuk titik pusatnya.",
        S1,
    ),
    s(
        "Kasus batas: medan dengan putaran tetapi curl nol di satu titik",
        "Pembaca mampu menemukan titik curl nol di dalam medan berputar, lalu menjelaskan artinya.",
        ["Titik tempat curl lenyap", "Putaran yang hilang hanya di titik itu", "Contoh F = ⟨−y², x², 0⟩"],
        "Sebagian medan berputar di hampir semua titik tetapi curl-nya lenyap pada suatu garis atau titik. Pada titik itu kincir "
        "tidak berputar meskipun medan di sekitarnya berputar.",
        "Pertama hitung curl-nya, lalu cari tempat nilainya nol, kemudian jelaskan putaran di titik itu, misalnya "
        "F = ⟨−y², x², 0⟩.",
        "Contoh: F = ⟨−y², x², 0⟩ memiliki curl ⟨0, 0, 2x + 2y⟩ yang lenyap pada garis y = −x. Latihan: cari garis curl nol pada "
        "F = ⟨−y², x², 0⟩ setelah komponennya diubah menjadi ⟨−y³, x³, 0⟩.",
        "Pembahasan tidak membahas klasifikasi titik netral; contoh memakai garis lurus.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir curl.",
        "Menyimpulkan medan irrotasional dari satu titik tempat curl lenyap.",
        S2,
    ),
)

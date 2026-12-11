# -*- coding: utf-8 -*-
"""bab27_c05.py — Bab 5 Buku 27: Memilih Permukaan Penutup."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 pemilihan permukaan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 permukaan penutup."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Choosing a Capping Surface*."

BAB = bab(
    "Memilih Permukaan Penutup yang Paling Sederhana",
    "Bab ini melatih memilih permukaan penutup apa pun dengan batas yang sama agar perhitungan paling ringan.",
    "Tanpa permukaan penutup yang memotong dirinya sendiri; semua permukaan dipilih sederhana.",
    s(
        "Kebebasan memilih permukaan",
        "Pembaca mampu menjelaskan kebebasan itu, lalu memilih dua permukaan berbeda untuk satu batas.",
        ["Batas yang sama pada dua permukaan", "Hasil yang sama", "Contoh cakram dan setengah bola"],
        "Setiap permukaan yang batasnya sama dengan lintasan soal memberi hasil yang sama pada teorema. Kebebasan itu dipakai memilih "
        "permukaan yang paling ringan.",
        "Pertama tentukan batasnya, lalu pilih dua permukaan pembentangnya, kemudian bandingkan bebannya, misalnya cakram dan setengah "
        "bola.",
        "Contoh: lintasan lingkaran di khatulistiwa dapat dibentangi cakram datar atau setengah bola. Latihan: sebutkan pengganti "
        "untuk lintasan persegi panjang pada bidang miring.",
        "Pembahasan tidak membahas bukti kebebasan itu; pembuktiannya bergantung pada teorema Gauss.",
        "Subbab ini memakai Subbab A Bab 1 dan Subbab A Bab 2.",
        "Menganggap setiap permukaan memberi hasil berbeda sehingga pemilihan diabaikan.",
        S1,
    ),
    s(
        "Kriteria permukaan paling ringan",
        "Pembaca mampu menilai kandidat, lalu memilih yang paling sederhana.",
        ["Normal tetap sebagai keunggulan", "Permukaan datar lebih ringan", "Contoh tiga kandidat"],
        "Permukaan datar dengan normal tetap memberi integran sederhana sehingga biasanya paling ringan. Permukaan lengkung dipilih "
        "hanya bila permukaan datar tidak praktis.",
        "Pertama susun kandidat permukaannya, lalu bandingkan normalnya, kemudian pilih yang paling sederhana, misalnya tiga kandidat.",
        "Contoh: cakram datar lebih ringan daripada setengah bola untuk batas lingkaran. Latihan: pilih permukaan untuk lintasan "
        "segitiga pada bidang miring.",
        "Pembahasan tidak membahas perbandingan waktu secara rinci; penilaian memakai bentuk normalnya.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 3.",
        "Memilih permukaan lengkung hanya karena tampak lebih sesuai gambar.",
        S2,
    ),
    s(
        "Permukaan datar yang membentangi lintasan ruang",
        "Pembaca mampu menyusun bidang pembentang, lalu menghitung normalnya.",
        ["Bidang melalui tiga titik", "Normal dari hasil kali silang", "Contoh segitiga ruang"],
        "Lintasan yang terletak pada satu bidang dapat dibentangi oleh bidang itu sendiri. Normalnya diperoleh dari hasil kali silang "
        "dua vektor pada bidang tersebut.",
        "Pertama pilih tiga titik pada lintasan, lalu susun dua vektornya, kemudian hitung normalnya, misalnya segitiga ruang.",
        "Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) terletak pada bidang x + y + z = 1 dengan normal ⟨1, 1, 1⟩. Latihan: "
        "tentukan normal bidang melalui (1, 0, 0), (0, 2, 0), (0, 0, 3).",
        "Pembahasan tidak membahas bidang yang ditentukan dua titik saja; contoh memakai tiga titik.",
        "Subbab ini memakai Subbab B dan bidang datar Buku 22 Bab 4.",
        "Menghitung normal dari titik yang tidak terletak pada bidang lintasan.",
        S3,
    ),
    s(
        "Kesulitan yang muncul pada permukaan lengkung",
        "Pembaca mampu mengenali kesulitan, lalu beralih ke permukaan datar.",
        ["Normal yang berubah arah", "Unsur luas yang bergantung posisi", "Contoh setengah bola"],
        "Permukaan lengkung memiliki normal yang berubah sehingga integrannya bergantung posisi. Kesulitan itu menjadi alasan "
        "menggantinya dengan permukaan datar bila mungkin.",
        "Pertama periksa arah normalnya, lalu nilai kesulitan integrannya, kemudian pilih permukaan datar pengganti, misalnya setengah "
        "bola.",
        "Contoh: setengah bola menuntut unsur luas yang bergantung posisi, sedangkan cakram tidak. Latihan: bandingkan keduanya untuk "
        "medan dengan curl tetap.",
        "Pembahasan tidak membahas permukaan lengkung yang tidak dapat diganti; bentuk itu tetap dihitung langsung.",
        "Subbab ini memakai Subbab B dan Subbab B Bab 3.",
        "Memakai permukaan lengkung meski permukaan datar dengan batas sama tersedia.",
        S1,
    ),
    s(
        "Kasus batas: permukaan penutup yang memotong medan bersingularitas",
        "Pembaca mampu memeriksa singularitas, lalu memilih permukaan lain.",
        ["Permukaan yang memotong singularitas", "Pemilihan permukaan pengganti", "Contoh medan kebalikan jarak"],
        "Permukaan penutup yang memotong singularitas medan tidak memenuhi syarat teorema. Permukaan pengganti yang menghindari "
        "singularitas itu harus dipilih.",
        "Pertama tandai singularitasnya, lalu periksa permukaannya, kemudian pilih pengganti yang menghindarinya, misalnya medan "
        "kebalikan jarak.",
        "Contoh: cakram yang memuat titik asal tidak dapat dipakai pada medan kebalikan jarak sehingga digeser ke z = 1. Latihan: "
        "pilih permukaan untuk lintasan lingkaran berjari-jari 2 di sekitar sumbu z.",
        "Pembahasan tidak membahas permukaan pengganti yang rumit; contoh memakai permukaan datar bergeser.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian pemilihan permukaan.",
        "Memilih permukaan yang memuat titik singular medan.",
        S2,
    ),
)

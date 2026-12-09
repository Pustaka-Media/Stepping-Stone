# -*- coding: utf-8 -*-
"""bab27_c01.py — Bab 1 Buku 27: Pengantar Teorema Stokes."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 teorema Stokes."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 pengantar Stokes."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Stokes' Theorem*."

BAB = bab(
    "Pengantar Teorema Stokes: Generalisasi Green ke Permukaan",
    "Bab ini menyatakan teorema Stokes sebagai penghubung lintasan tertutup dengan permukaan yang membentanginya.",
    "Tanpa pembuktian penuh; gagasan pembuktiannya cukup disebut sebagai pengulangan pola Green.",
    s(
        "Pernyataan teorema dalam satu kalimat",
        "Pembaca mampu menyatakan teorema, lalu menyebutkan peran lintasan dan permukaannya.",
        ["Lintasan tertutup sebagai batas", "Permukaan yang membentangi lintasan", "Contoh setengah bola"],
        "Teorema Stokes menyatakan integral garis medan sepanjang lintasan tertutup sama dengan integral permukaan curl medan pada "
        "permukaan yang dibatasi lintasan itu.",
        "Pertama kenali lintasannya, lalu tentukan permukaan pembentangnya, kemudian tuliskan kedua sisinya, misalnya setengah bola.",
        "Contoh: lintasan lingkaran di khatulistiwa dapat dibentangi cakram datar atau setengah bola dan hasilnya sama. Latihan: "
        "sebutkan dua permukaan pembentang untuk lingkaran mendatar.",
        "Pembahasan tidak membahas permukaan tak berorientasi; semua permukaan pada contoh berorientasi.",
        "Subbab ini memakai curl Buku 23 Bab 6 dan integral permukaan Buku 21 Bab 6.",
        "Menuliskan teorema tanpa curl sehingga integrannya salah.",
        S1,
    ),
    s(
        "Generalisasi teorema Green",
        "Pembaca mampu membandingkan kedua teorema, lalu menjelaskan perpindahan dimensinya.",
        ["Wilayah bidang pada Green", "Permukaan ruang pada Stokes", "Contoh bidang datar dalam ruang"],
        "Teorema Stokes memperluas teorema Green dari wilayah bidang ke permukaan ruang. Bentuk bidang datar teorema itu kembali "
        "menjadi teorema Green.",
        "Pertama tuliskan teorema Green, lalu naikkan permukaannya menjadi bidang datar dalam ruang, kemudian bandingkan hasilnya, "
        "misalnya bidang z = 0.",
        "Contoh: permukaan datar z = 0 mengembalikan teorema Stokes menjadi teorema Green pada bidang xy. Latihan: jelaskan kasus "
        "bidang y = 0.",
        "Pembahasan tidak membahas penurunan formal teorema Green dari Stokes; hubungannya dijelaskan secara geometris.",
        "Subbab ini memakai Subbab A dan teorema Green Buku 26 Bab 1.",
        "Menganggap kedua teorema berlaku pada permukaan lengkung mana pun.",
        S2,
    ),
    s(
        "Peran curl pada sisi permukaan",
        "Pembaca mampu menjelaskan peran curl, lalu menyebutkan komponen yang berperan pada bidang datar.",
        ["Curl sebagai integran permukaan", "Hasil kali titik dengan normal", "Contoh medan putar tegar"],
        "Pada sisi permukaan, integrannya adalah curl medan yang dihasilkan titik dengan normal permukaannya. Komponen curl yang "
        "berperan bergantung arah normal itu.",
        "Pertama hitung curl-nya, lalu tentukan normal permukaannya, kemudian hitung hasil kali titiknya, misalnya medan putar tegar.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram mendatar memberi integran tetap 2 karena curl-nya searah normal. Latihan: hitung "
        "integrannya untuk medan ⟨0, x, 0⟩.",
        "Pembahasan tidak membahas permukaan dengan normal berubah arah; contoh memakai bidang datar.",
        "Subbab ini memakai Subbab A dan curl Buku 23 Bab 6.",
        "Memakai seluruh komponen curl tanpa memproyeksikannya pada normal.",
        S3,
    ),
    s(
        "Kegunaan praktis teorema",
        "Pembaca mampu memilih sisi yang lebih ringan, lalu menjelaskan keuntungannya.",
        ["Lintasan sulit diganti permukaan sederhana", "Permukaan sulit diganti lintasan", "Contoh lintasan bersegi banyak"],
        "Teorema Stokes dapat dipakai dua arah: mengganti integral garis yang sulit dengan integral permukaan, atau sebaliknya. "
        "Pemilihan arah bergantung bentuk lintasan dan permukaannya.",
        "Pertama nilai kesulitan kedua sisi, lalu pilih yang lebih ringan, kemudian hitung, misalnya lintasan bersegi banyak.",
        "Contoh: lintasan bersegi banyak pada bidang datar lebih ringan dihitung melalui integral permukaan. Latihan: pilih sisi untuk "
        "lintasan lingkaran pada bidang miring.",
        "Pembahasan tidak membahas permukaan yang tidak dapat diparameterisasi; contoh memakai bentuk baku.",
        "Subbab ini memakai Subbab A sampai C dan peta Buku 26 Bab 13.",
        "Memilih sisi yang lebih sulit karena mengabaikan bentuk permukaannya.",
        S1,
    ),
    s(
        "Kasus batas: permukaan yang tidak membentangi lintasan",
        "Pembaca mampu memeriksa syarat, lalu menolak permukaan yang tidak cocok.",
        ["Permukaan yang batasnya berbeda", "Pemeriksaan batas permukaan", "Contoh cakram yang salah letak"],
        "Permukaan yang batasnya bukan lintasan soal tidak dapat dipakai pada teorema. Batas permukaan harus tepat sama dengan "
        "lintasannya.",
        "Pertama tentukan batas permukaannya, lalu bandingkan dengan lintasan soal, kemudian putuskan kecocokannya, misalnya cakram "
        "yang salah letak.",
        "Contoh: cakram pada bidang z = 1 tidak membentangi lintasan pada bidang z = 0. Latihan: periksa cakram miring untuk lintasan "
        "lingkaran satuan.",
        "Pembahasan tidak membahas permukaan dengan batas sebagian; bentuk itu dipecah lebih dulu.",
        "Subbab ini memakai Subbab A sampai D dan menutup pengantar.",
        "Memakai permukaan yang batasnya hanya beririsan dengan lintasan soal.",
        S2,
    ),
)

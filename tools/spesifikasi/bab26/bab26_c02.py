# -*- coding: utf-8 -*-
"""bab26_c02.py — Bab 2 Buku 26: Bentuk Standar Teorema Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 bentuk standar."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 dua bentuk teorema."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Forms of Green's Theorem*."

BAB = bab(
    "Bentuk Standar Teorema Green",
    "Bab ini menuliskan dua bentuk utama teorema beserta kondisi orientasi dan kesesuaiannya.",
    "Tanpa penurunan bentuk vektor; bentuk itu dibahas pada Bab 7.",
    s(
        "Bentuk sirkulasi ∮P dx + Q dy",
        "Pembaca mampu menuliskan bentuk sirkulasi, lalu memakainya pada satu medan.",
        ["Notasi P dx + Q dy", "Integran Q_x − P_y", "Contoh medan ⟨−y, x⟩"],
        "Bentuk sirkulasi menyatakan integral garis P dx + Q dy sepanjang batas positif sama dengan integral ganda Q_x − P_y atas "
        "wilayahnya. Urutan pengurangan itu bagian dari bentuk standar.",
        "Pertama tentukan P dan Q, lalu hitung selisih turunannya, kemudian integralkan atas wilayah, misalnya ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ memberi Q_x − P_y = 2 sehingga hasilnya dua kali luas wilayah. Latihan: hitung untuk ⟨−2y, 2x⟩.",
        "Pembahasan tidak membahas bentuk sirkulasi pada medan ruang; bentuk itu diangkat oleh teorema Stokes.",
        "Subbab ini memakai teorema Green Bab 1 dan turunan parsial Buku 23 Bab 1.",
        "Menukar urutan menjadi P_y − Q_x sehingga tanda hasilnya terbalik.",
        S1,
    ),
    s(
        "Bentuk fluks ∮P dy − Q dx",
        "Pembaca mampu menuliskan bentuk fluks, lalu membedakannya dari bentuk sirkulasi.",
        ["Notasi P dy − Q dx", "Integran P_x + Q_y", "Contoh medan radial"],
        "Bentuk fluks menyatakan integral garis komponen normal sepanjang batas sama dengan integral ganda divergensi di dalamnya. "
        "Integrannya berupa jumlah turunan, bukan selisih.",
        "Pertama tentukan komponen normalnya, lalu hitung divergensinya, kemudian integralkan atas wilayah, misalnya medan radial.",
        "Contoh: medan ⟨x, y⟩ memberi divergensi 2 sehingga fluks keluar lingkaran satuan 2π. Latihan: hitung fluks ⟨2x, 2y⟩.",
        "Pembahasan tidak membahas bentuk fluks pada permukaan ruang; bentuk itu menjadi teorema Gauss.",
        "Subbab ini memakai Subbab A dan divergensi Buku 23 Bab 2.",
        "Memakai selisih turunan pada bentuk fluks sehingga hasilnya nol.",
        S2,
    ),
    s(
        "Orientasi batas pada kedua bentuk",
        "Pembaca mampu menentukan orientasi, lalu menyesuaikan tanda hasilnya.",
        ["Arah berlawanan jarum jam pada batas luar", "Normal luar pada bentuk fluks", "Contoh dua orientasi"],
        "Kedua bentuk teorema memakai orientasi positif, yaitu arah berlawanan jarum jam pada batas luar. Pada bentuk fluks, arah "
        "itu berkaitan dengan normal luar wilayah.",
        "Pertama tentukan orientasi bakunya, lalu periksa arah soal, kemudian sesuaikan tandanya, misalnya dua orientasi berbeda.",
        "Contoh: hasil bentuk sirkulasi berubah tanda bila batas ditempuh searah jarum jam. Latihan: tentukan tanda fluks pada batas "
        "yang ditempuh terbalik.",
        "Pembahasan tidak membahas orientasi pada wilayah berlubang; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab A dan B serta orientasi Buku 24 Bab 9.",
        "Menukar orientasi batas dalam dan luar pada wilayah berlubang.",
        S3,
    ),
    s(
        "Kesesuaian kedua bentuk pada satu soal",
        "Pembaca mampu menghitung kedua bentuk, lalu menjelaskan hasilnya berbeda peran.",
        ["Perbedaan integrannya", "Kesesuaian hasil pada medan khusus", "Contoh medan ⟨x, −y⟩"],
        "Kedua bentuk teorema menghitung besaran berbeda pada soal yang sama, yaitu sirkulasi dan fluks. Hasilnya hanya sama pada "
        "medan khusus yang memenuhi syarat tertentu.",
        "Pertama hitung bentuk sirkulasi, lalu bentuk fluks, kemudian bandingkan perannya, misalnya ⟨x, −y⟩.",
        "Contoh: F = ⟨x, −y⟩ memberi sirkulasi 0 dan fluks 2π pada lingkaran satuan. Latihan: hitung keduanya untuk ⟨−y, x⟩.",
        "Pembahasan tidak membahas medan yang memberi hasil sama pada kedua bentuk; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan B serta Subbab C Bab 7.",
        "Menganggap kedua bentuk selalu memberi hasil yang sama.",
        S1,
    ),
    s(
        "Kasus batas: bentuk yang salah dipakai pada medan tiga dimensi",
        "Pembaca mampu mengenali batas keberlakuan, lalu mengalihkan ke teorema yang tepat.",
        ["Keterbatasan bentuk bidang", "Pengalihan ke teorema Stokes", "Contoh medan ruang"],
        "Teorema Green hanya berlaku pada medan dan wilayah bidang, sehingga bentuk standarnya tidak dapat dipakai langsung pada "
        "medan ruang. Soal semacam itu dialihkan ke teorema Stokes.",
        "Pertama periksa dimensi medannya, lalu pilih teoremanya, kemudian sesuaikan bentuknya, misalnya medan ruang.",
        "Contoh: medan ⟨z, x, y⟩ pada kurva ruang tidak dapat diselesaikan dengan Green tetapi dengan Stokes. Latihan: tentukan "
        "teorema untuk medan ⟨y z, x z, x y⟩ pada segitiga ruang.",
        "Pembahasan tidak membahas pernyataan teorema Stokes; pernyataannya ada pada Buku 27 Bab 1.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk standar.",
        "Memakai bentuk Green pada medan ruang lalu mengabaikan komponen ketiga.",
        S2,
    ),
)

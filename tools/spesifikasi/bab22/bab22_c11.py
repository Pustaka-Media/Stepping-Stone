# -*- coding: utf-8 -*-
"""bab22_c11.py — Bab 11 Buku 22: Komponen Medan pada Koordinat Kartesius."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 notasi komponen."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 komponen medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Component Notation*."

BAB = bab(
    "Komponen Medan pada Koordinat Kartesius",
    "Bab ini menulis medan dalam bentuk komponen P, Q, R beserta medan i, j, k khas.",
    "Tanpa komponen pada koordinat kutub, silinder, dan bola; bentuk itu dibahas pada Buku 23 Bab 12 dan Buku 20.",
    s(
        "Notasi komponen P, Q, dan R",
        "Pembaca mampu menuliskan medan dengan tiga fungsi komponen, lalu memisahkan peran masing-masing.",
        ["F = P i + Q j + R k", "Fungsi komponen bergantung tiga peubah", "Contoh F = ⟨x y, y z, z x⟩"],
        "Medan ruang ditulis F = P i + Q j + R k dengan P, Q, R berupa fungsi tiga peubah. Ketiga fungsi itu disebut komponen "
        "medan.",
        "Pertama tentukan fungsi komponennya, lalu tuliskan dalam bentuk basis, kemudian periksa peubah yang muncul, misalnya "
        "⟨x y, y z, z x⟩.",
        "Contoh: F = ⟨x y, y z, z x⟩ memiliki P = x y, Q = y z, dan R = z x. Latihan: tuliskan komponen medan ⟨z², 0, x − y⟩.",
        "Pembahasan tidak membahas medan dengan empat komponen; ruang yang dipakai selalu tiga dimensi.",
        "Subbab ini memakai vektor basis Bab 1 dan medan Bab 5.",
        "Menukar nama P, Q, R dengan urutan sumbu, sehingga komponennya bergeser.",
        S1,
    ),
    s(
        "Medan khas: i, j, k, dan medan radial",
        "Pembaca mampu mengenali medan khas, lalu menuliskan rumusnya dalam notasi komponen.",
        ["Medan tetap i, j, k", "Medan radial r = x i + y j + z k", "Contoh medan posisi"],
        "Medan tetap i, j, k bernilai konstan di seluruh ruang. Medan radial r = ⟨x, y, z⟩ menunjuk menjauhi titik asal dengan "
        "besar sepanjang jarak titiknya.",
        "Pertama kenali pola medannya, lalu tuliskan komponennya, kemudian periksa besarnya di satu titik, misalnya medan posisi.",
        "Contoh: medan posisi r pada titik (1, 2, 2) bernilai ⟨1, 2, 2⟩ dengan besar 3. Latihan: hitung besar medan itu pada "
        "(3, 0, 4).",
        "Pembahasan tidak membahas medan radial ternormalkan secara rinci; bentuk itu muncul pada Buku 23 Bab 3.",
        "Subbab ini memakai Subbab A dan panjang vektor Bab 1.",
        "Menganggap medan radial besarnya tetap, padahal besarnya bertambah sepanjang jarak.",
        S2,
    ),
    s(
        "Medan dua dimensi sebagai kasus khusus",
        "Pembaca mampu menurunkan medan bidang dari medan ruang, lalu menjelaskan komponen yang hilang.",
        ["Komponen R yang bernilai nol", "Ketergantungan pada x dan y saja", "Contoh F = ⟨−y, x, 0⟩"],
        "Medan bidang diperoleh dari medan ruang dengan menetapkan komponen ketiga nol dan menghilangkan peubah z. Bentuk itu "
        "memudahkan penggambaran pada satu potongan.",
        "Pertama tetapkan z = 0, lalu hilangkan peubah z pada komponen lainnya, kemudian periksa hasilnya, misalnya "
        "F = ⟨−y, x, 0⟩.",
        "Contoh: F = ⟨−y, x, z⟩ pada z = 0 menjadi medan bidang ⟨−y, x⟩. Latihan: turunkan medan bidang dari ⟨x z, y, z⟩.",
        "Pembahasan tidak membahas potongan miring; potongan yang dipakai selalu bidang z tetap.",
        "Subbab ini memakai Subbab A dan medan bidang Bab 5.",
        "Menghilangkan peubah z tanpa menetapkan komponen ketiga nol, sehingga medannya masih bergantung z.",
        S3,
    ),
    s(
        "Pemeriksaan notasi melalui titik uji",
        "Pembaca mampu memeriksa penulisan komponen, lalu memakai titik uji untuk menemukan kekeliruan urutan.",
        ["Substitusi satu titik", "Perbandingan hasil dengan tafsir geometris", "Contoh F = ⟨y, −x, z⟩"],
        "Penulisan komponen diperiksa dengan menyubstitusikan satu titik dan membandingkan hasilnya dengan tafsir geometris "
        "medan. Kekeliruan urutan komponen langsung terlihat dari arah yang salah.",
        "Pertama pilih titik uji, lalu hitung komponennya, kemudian bandingkan dengan arah yang diharapkan, misalnya "
        "F = ⟨y, −x, z⟩.",
        "Contoh: F = ⟨y, −x, z⟩ pada (1, 0, 2) memberi ⟨0, −1, 2⟩ yang berarah ke sumbu y negatif dan ke atas. Latihan: periksa "
        "medan itu pada (0, 1, 0).",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual pada satu titik.",
        "Subbab ini memakai Subbab A sampai C dan hasil kali vektor Bab 3.",
        "Memeriksa hanya besar medan tanpa memeriksa arahnya, sehingga urutan komponen yang salah lolos.",
        S1,
    ),
    s(
        "Kasus batas: medan dengan komponen yang tidak terdefinisi",
        "Pembaca mampu mengenali titik tempat komponen gagal terdefinisi, lalu mempersempit daerah asal medan.",
        ["Pembagian dengan nol pada komponen", "Daerah asal yang berlubang", "Contoh F = ⟨1/x, 0, 0⟩"],
        "Sebagian medan memuat pembagian sehingga komponennya tidak terdefinisi di sebagian titik. Daerah asal medan itu harus "
        "dipersempit dengan mengecualikan titik tersebut.",
        "Pertama cari titik yang membuat penyebut nol, lalu kecualikan titik itu, kemudian periksa daerah asalnya, misalnya "
        "F = ⟨1/x, 0, 0⟩.",
        "Contoh: F = ⟨1/x, 0, 0⟩ tidak terdefinisi pada bidang x = 0 sehingga daerah asalnya terbelah dua. Latihan: tentukan "
        "daerah asal F = ⟨1/(x² + y²), 0, 0⟩.",
        "Pembahasan tidak membahas singularitas yang dapat dihapus; titik yang dikecualikan dibiarkan terbuka.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian notasi komponen.",
        "Mengabaikan titik singular, sehingga medan dianggap terdefinisi di seluruh ruang.",
        S2,
    ),
)

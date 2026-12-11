# -*- coding: utf-8 -*-
"""bab32_c06.py — Bab 6 Buku 32: Ekspansi Taylor pada Titik Sembarang dan Pergeseran Sumbu."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret Taylor pada pusat sembarang."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh deret berpusat di a bukan nol."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 pergeseran pusat pengembangan."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh ln x di pusat 1."

BAB = bab(
    "Ekspansi Taylor pada Titik Sembarang dan Pergeseran Sumbu",
    "Bab ini melatih pengembangan fungsi pada pusat selain nol, termasuk penentuan daerah berlaku yang ikut bergeser "
    "bersama pusatnya.",
    "Pergeseran pusat tidak mengubah radius, tetapi mengubah selang berlaku. Kekeliruan menyamakan selang dengan pusat "
    "nol menjadi fokus Subbab D.",
    s(
        "Pusat sembarang dan bentuk pangkatnya",
        "Pembaca mampu menuliskan deret Taylor pada pusat a beserta bentuk pangkat yang sesuai.",
        ["Bentuk (x − a)^k", "Evaluasi turunan di a", "Peran pergeseran sumbu"],
        "Pada pusat a, seluruh pangkat berbentuk (x − a)^k dan turunan dievaluasi di a. Pengembangan di pusat bukan nol "
        "sama dengan menggeser sumbu koordinat ke titik a.",
        "Tentukan pusatnya, evaluasi turunan di titik itu, susun koefisiennya, lalu tulis deret dengan pangkat (x − a).",
        "Contoh: ln x di pusat 1 memberi (x − 1) − (x − 1)²/2 + (x − 1)³/3 − ... . Latihan: tulis tiga suku pertama "
        "√x di pusat 4.",
        "Pembahasan tidak membahas pusat di luar domain fungsi; pusat selalu di dalam domain.",
        "Subbab ini melanjutkan rumus Taylor Bab 2 dan menjadi inti bab ini.",
        "Menuliskan pangkat x^k padahal pusatnya bukan nol.",
        S2,
    ),
    s(
        "Turunan fungsi rasional di pusat bukan nol",
        "Pembaca mampu menghitung turunan berulang fungsi rasional di pusat selain nol.",
        ["Turunan berulang", "Pola tanda", "Penyederhanaan koefisien"],
        "Fungsi rasional di pusat bukan nol memiliki turunan berulang yang membentuk pola tanda dan pangkat. Pola itu "
        "memungkinkan penulisan rumus koefisien umum.",
        "Hitung beberapa turunan di pusat, kenali polanya, lalu tulis koefisiennya secara umum bila pola sudah jelas.",
        "Contoh: 1/x di pusat 1 memberi koefisien (−1)^k karena turunannya berganti tanda. Latihan: tentukan pola "
        "koefisien 1/(x + 2) di pusat 1.",
        "Pembahasan tidak menuntut pembuktian pola lewat induksi; pola diperiksa pada beberapa orde pertama.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada latihan Bab 13.",
        "Menghitung turunan tanpa menyamakan penyebut sehingga polanya tidak terlihat.",
        S1,
    ),
    s(
        "Daerah berlaku setelah pergeseran",
        "Pembaca mampu menentukan selang berlaku deret Taylor setelah pusatnya digeser.",
        ["Radius tetap", "Selang bergeser", "Titik singular terdekat"],
        "Radius deret tidak berubah karena pergeseran pusat, tetapi selangnya bergeser menjadi (a − R, a + R). Radius "
        "ditentukan oleh jarak pusat ke titik singular terdekat.",
        "Tentukan titik singular, hitung jaraknya ke pusat, lalu tulis selang berlakunya.",
        "Contoh: ln x di pusat 1 memiliki radius 1 dan berlaku pada 0 < x ≤ 2. Latihan: tentukan selang untuk 1/x di "
        "pusat 2.",
        "Pembahasan tidak membahas fungsi dengan beberapa titik singular pada subbab ini; contoh dibatasi satu singular.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Subbab E.",
        "Menyalin selang deret berpusat nol padahal pusatnya sudah bergeser.",
        S3,
    ),
    s(
        "Menggeser hasil deret yang sudah dikenal",
        "Pembaca mampu memperoleh deret berpusat a dengan mensubstitusikan x − a ke deret berpusat nol.",
        ["Substitusi x − a", "Deret baku", "Pemeriksaan dua suku"],
        "Sebagian besar deret berpusat a diperoleh dengan mensubstitusikan x − a ke deret baku berpusat nol. Cara ini "
        "lebih hemat daripada menghitung turunan berulang.",
        "Pilih deret baku, substitusikan x − a, sesuaikan pangkatnya, lalu tentukan selang berlakunya.",
        "Contoh: 1/(1 − (x − 2)) memberi ∑ (x − 2)^k untuk |x − 2| < 1. Latihan: tulis deret e^{x−1} di pusat 1.",
        "Pembahasan tidak memakai substitusi yang mengubah bentuk fungsi secara rumit.",
        "Subbab ini melanjutkan Subbab A dan C serta menjadi cara tercepat pada latihan Bab 13.",
        "Mensubstitusikan x − a tanpa menyesuaikan selang berlakunya.",
        S4,
    ),
    s(
        "Kekeliruan lazim pada pusat bergeser",
        "Pembaca mampu menghindari kekeliruan yang sering muncul saat pusatnya bukan nol.",
        ["Pangkat tanpa pengurangan", "Selang tanpa pergeseran", "Turunan di titik salah"],
        "Kekeliruan tersering adalah menulis x^k alih-alih (x − a)^k, memakai selang berpusat nol, dan mengevaluasi "
        "turunan di nol padahal pusatnya a.",
        "Periksa pangkatnya, periksa titik evaluasi turunannya, lalu periksa selang berlakunya sebelum menutup jawaban.",
        "Contoh: deret √x di pusat 4 harus memakai (x − 4)^k, bukan x^k. Latihan: perbaiki penulisan deret 1/x di pusat 2.",
        "Pembahasan tidak menuntut pemeriksaan formal; tiga pemeriksaan di atas menangkap sebagian besar kekeliruan.",
        "Subbab ini menutup Bab 6 dan menyambung ke sisa Lagrange Bab 7.",
        "Memeriksa pangkat tetapi lupa memeriksa selang berlakunya.",
        S2,
    ),
)

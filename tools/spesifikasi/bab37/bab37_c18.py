# -*- coding: utf-8 -*-
"""bab37_c18.py — Bab 18 Buku 37: Studi Kasus: Menganalisis Sistem Model Interaktif."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of DEs*, contoh analisis sistem interaktif."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh terapan lengkap."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 studi kasus sistem."
S4 = "MIT OpenCourseWare 18.03SC, *Case Studies*, analisis lengkap sistem dua peubah."

BAB = bab(
    "Studi Kasus: Menganalisis Sistem Model Interaktif",
    "Bab ini menuntun satu analisis lengkap sistem interaksi dua peubah, dari formulasi sampai simpulan kualitatif beserta "
    "verifikasinya.",
    "Pembahasan dibatasi pada satu sistem dengan parameter yang diberikan. Perbandingan beberapa rancangan tidak dibahas.",
    s(
        "Merumuskan sistem studi kasus",
        "Pembaca mampu merumuskan sistem studi kasus dari data yang diberikan.",
        ["Data parameter", "Besaran yang dicari", "Asumsi"],
        "Perumusan dimulai dengan mendaftar parameter, menetapkan besaran yang dicari, dan menuliskan asumsi. Asumsi menentukan "
        "batas keberlakuan simpulan akhirnya.",
        "Daftar parameternya, tetapkan yang dicari, tulis asumsi, lalu susun sistemnya.",
        "Contoh: model x' = x(2 − y) dan y' = y(x − 1) dipakai untuk menanyakan keberlangsungan kedua populasi. Latihan: "
        "tetapkan besaran yang dicari bila yang diberikan adalah nilai awal.",
        "Pembahasan tidak membahas ketidakpastian parameter; nilai tunggal dipakai.",
        "Subbab ini melanjutkan formulasi Bab 3 dan menjadi langkah pertama studi kasus.",
        "Menuliskan simpulan tanpa menyebut asumsi sehingga batasnya kabur.",
        S1,
    ),
    s(
        "Mencari titik keseimbangan",
        "Pembaca mampu mencari semua titik keseimbangan sistem studi kasus.",
        ["Turunan nol", "Titik sepele", "Titik hidup bersama"],
        "Pencarian titik keseimbangan menuntut penetapan kedua turunan sama dengan nol, lalu penyaringan titik yang bermakna. "
        "Titik sepele dan titik hidup bersama harus sama-sama didaftar.",
        "Tetapkan turunannya nol, selesaikan sistemnya, saring titiknya, lalu tandai pada bidang fase.",
        "Contoh: model x' = x(2 − y) dan y' = y(x − 1) memiliki titik (0, 0) dan (1, 2). Latihan: cari titik untuk model "
        "kompetisi Bab 13.",
        "Pembahasan tidak membahas titik di luar kuadran positif; daerah populasi positif dipakai.",
        "Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6.",
        "Melewatkan titik sepele sehingga bidang fasenya tidak lengkap.",
        S4,
    ),
    s(
        "Mengklasifikasikan tiap titik",
        "Pembaca mampu mengklasifikasikan tiap titik keseimbangan melalui pelinearan.",
        ["Matriks Jacobi", "Nilai karakteristik", "Pusat dan pelana"],
        "Setiap titik diklasifikasikan dengan melinearkan sistemnya di titik itu dan menghitung nilai karakteristik matriksnya. "
        "Nilai imajiner murni menandakan pusat pada pendekatan linear.",
        "Susun matriks Jacobinya, evaluasi di tiap titik, hitung nilainya, lalu klasifikasikan titiknya.",
        "Contoh: pelinearan di (1, 2) memberi nilai ±i√2 sehingga titik itu berbentuk pusat. Latihan: klasifikasikan titik "
        "(0, 0) pada model yang sama.",
        "Pembahasan tidak membahas keabsahan pendekatan linear pada pusat; hasilnya dipakai sebagai petunjuk.",
        "Subbab ini melanjutkan Subbab B dan kestabilan Bab 7.",
        "Menyimpulkan kestabilan asimtotik dari nilai imajiner murni.",
        S3,
    ),
    s(
        "Menggambar bidang fase",
        "Pembaca mampu menggambar bidang fase sistem studi kasus.",
        ["Titik ditandai", "Arah lintasan", "Daerah tarikan"],
        "Gambar bidang fase memuat semua titik keseimbangan, beberapa lintasan dengan arah panah, dan daerah tarikan bila ada. "
        "Gambar itu dipakai untuk memeriksa hasil klasifikasi.",
        "Tandai titiknya, gambar lintasan di sekitarnya, beri arah panah, lalu periksa kesesuaiannya dengan klasifikasi.",
        "Contoh: bidang fase dengan pusat di (1, 2) memuat lintasan tertutup di sekitarnya. Latihan: gambar bidang fase untuk "
        "model kompetisi.",
        "Pembahasan tidak membahas gambar berskala; gambar kualitatif dipakai.",
        "Subbab ini melanjutkan Subbab C dan bidang fase Bab 5.",
        "Menggambar lintasan yang berpotongan sehingga gambarnya tidak sesuai sistem.",
        S2,
    ),
    s(
        "Menafsirkan hasil dan menyusun simpulan",
        "Pembaca mampu menafsirkan hasil studi kasus dan menyusun simpulannya.",
        ["Keberlangsungan keadaan", "Ketergantungan awal", "Batas simpulan"],
        "Simpulan studi kasus menyebutkan keadaan yang bertahan, ketergantungannya pada keadaan awal, dan batas keberlakuannya. "
        "Pada model dengan pusat, keadaan yang bertahan bergantung pada titik awalnya.",
        "Hubungkan klasifikasi dengan keberlangsungan, sebut ketergantungan awalnya, lalu tutup dengan batas simpulan.",
        "Contoh: pada model dengan pusat, kedua populasi berosilasi dengan amplitudo yang bergantung pada keadaan awal. Latihan: "
        "susun simpulan untuk model kompetisi.",
        "Pembahasan tidak membahas keputusan pengelolaan; simpulan pada batas model yang dipakai.",
        "Subbab ini menutup Bab 18 dan seluruh Buku 37.",
        "Menyimpulkan satu keadaan selalu bertahan padahal modelnya bergantung pada keadaan awal.",
        S1,
    ),
)

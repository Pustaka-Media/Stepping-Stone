# -*- coding: utf-8 -*-
"""bab37_c11.py — Bab 11 Buku 37: Model Predasi: Lotka-Volterra."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of DEs*, contoh model pemangsa-mangsa."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh interaksi populasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan model populasi."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Predator-Prey*, model Lotka-Volterra dan titik keseimbangannya."

BAB = bab(
    "Model Predasi: Lotka-Volterra",
    "Bab ini memformulasikan interaksi pemangsa-mangsa dengan suku interaksi berbentuk hasil kali, lalu membaca titik "
    "keseimbangan dan periodisitas solusinya.",
    "Pembahasan dibatasi pada model dua spesies tanpa batas daya dukung dan tanpa pemanenan. Model dengan pemanenan tidak "
    "dibahas.",
    s(
        "Menyusun model Lotka-Volterra",
        "Pembaca mampu menyusun model Lotka-Volterra dari asumsi interaksi.",
        ["Pertumbuhan mangsa", "Kematian pemangsa", "Suku interaksi"],
        "Model disusun dengan asumsi mangsa tumbuh sebanding jumlahnya dan berkurang karena interaksi, sedangkan pemangsa "
        "berkurang sebanding jumlahnya dan bertambah karena interaksi. Bentuk bakunya x' = x(a − by) dan y' = y(cx − d).",
        "Tetapkan laju pertumbuhan dan kematian, tulis suku interaksinya, lalu susun kedua persamaannya.",
        "Contoh: model x' = x(2 − y) dan y' = y(x − 1) memiliki laju pertumbuhan mangsa 2 dan ambang pemangsa 1. Latihan: susun "
        "model dengan laju pertumbuhan 3 dan ambang 2.",
        "Pembahasan tidak membahas batas daya dukung; pertumbuhan dianggap tak terbatas tanpa pemangsa.",
        "Subbab ini melanjutkan formulasi interaksi Bab 3 dan menjadi model utama bab.",
        "Memberi tanda positif pada suku interaksi mangsa sehingga pemangsaan justru menambah mangsa.",
        S4,
    ),
    s(
        "Titik keseimbangan model",
        "Pembaca mampu menentukan titik keseimbangan model Lotka-Volterra.",
        ["Titik sepele", "Titik hidup bersama", "Bentuk titik"],
        "Model ini memiliki dua titik keseimbangan: titik sepele dengan kedua populasi nol dan titik hidup bersama dengan kedua "
        "populasi positif. Titik hidup bersama ditentukan oleh nisbah laju pada modelnya.",
        "Tetapkan kedua turunan nol, selesaikan sistemnya, lalu tandai kedua titik keseimbangannya.",
        "Contoh: model x' = x(2 − y) dan y' = y(x − 1) memiliki titik (0, 0) dan (1, 2). Latihan: cari titik keseimbangan untuk "
        "model pada Subbab A.",
        "Pembahasan tidak membahas titik keseimbangan di luar kuadran positif; daerah populasi positif dipakai.",
        "Subbab ini melanjutkan Subbab A dan titik keseimbangan Bab 6.",
        "Mengabaikan titik sepele sehingga gambarnya hanya memuat satu titik.",
        S1,
    ),
    s(
        "Pelinearan di titik hidup bersama",
        "Pembaca mampu melinearkan model di titik hidup bersamanya.",
        ["Matriks Jacobi", "Nilai karakteristik imajiner", "Pusat"],
        "Pelinearan di titik hidup bersama memberi matriks dengan entri yang saling meniadakan sehingga nilai karakteristiknya "
        "imajiner murni. Keadaan itu menandakan bentuk pusat pada pendekatan linear.",
        "Susun matriks Jacobinya, evaluasi di titik hidup bersama, hitung nilainya, lalu simpulkan bentuk pendekatannya.",
        "Contoh: pelinearan model x' = x(2 − y) dan y' = y(x − 1) di (1, 2) memberi matriks dengan nilai ±i√2. Latihan: "
        "linearkan di titik sepele.",
        "Pembahasan tidak membahas keabsahan pendekatan linear pada pusat; hasilnya dibaca sebagai petunjuk.",
        "Subbab ini melanjutkan Subbab B dan pelinearan Bab 6.",
        "Menyimpulkan kestabilan asimtotik dari nilai imajiner murni.",
        S3,
    ),
    s(
        "Periodisitas dan besaran konservasi",
        "Pembaca mampu menjelaskan periodisitas solusi model Lotka-Volterra.",
        ["Lintasan tertutup", "Besaran tetap", "Amplitudo bergantung awal"],
        "Model Lotka-Volterra memiliki besaran yang tetap sepanjang lintasan sehingga lintasannya tertutup di sekitar titik "
        "hidup bersama. Periodenya bergantung pada titik awalnya, bukan hanya pada parameternya.",
        "Cari besarannya, periksa bentuk kurvanya, lalu simpulkan periodisitas dan ketergantungannya pada titik awal.",
        "Contoh: pelinearan di (1, 2) memberi frekuensi √2 sehingga periode pendekatannya sekitar 4,4429. Latihan: hitung "
        "periode pendekatan untuk model pada Subbab A.",
        "Pembahasan tidak menghitung periode sebenarnya secara eksak; periode pendekatan yang dipakai.",
        "Subbab ini melanjutkan Subbab C dan besaran konservasi Bab 8.",
        "Menganggap periode model ini tetap untuk semua titik awal.",
        S2,
    ),
    s(
        "Menafsirkan hasil bagi model",
        "Pembaca mampu menafsirkan hasil model Lotka-Volterra dan menyebut batasnya.",
        ["Naik turun bergantian", "Batas model", "Data yang menuntut perluasan"],
        "Hasil model menunjukkan populasi yang naik turun bergantian: puncak pemangsa menyusul puncak mangsa. Tafsiran itu "
        "dibatasi oleh asumsi tanpa daya dukung dan tanpa pemanenan.",
        "Baca urutan puncaknya, hubungkan dengan interaksi, lalu sebutkan asumsi yang membatasi tafsirannya.",
        "Contoh: puncak populasi mangsa mendahului puncak pemangsa pada lintasan tertutup. Latihan: sebutkan dua keadaan nyata "
        "yang tidak tercakup model ini.",
        "Pembahasan tidak membahas perluasan model dengan daya dukung; batasnya hanya ditandai.",
        "Subbab ini menutup Bab 11 dan menyambung ke model penyebaran penyakit Bab 12.",
        "Memakai hasil model untuk meramalkan jumlah populasi nyata tanpa menyebut batasnya.",
        S1,
    ),
)

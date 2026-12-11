# -*- coding: utf-8 -*-
"""bab37_c10.py — Bab 10 Buku 37: Penyelesaian Kuantitatif Sistem Linear Homogen."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Solutions to Systems*, penyusunan solusi dari pasangan karakteristik."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan solusi sistem."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan bentuk solusi sistem linear."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Linear Systems*, solusi untuk akar real, berulang, dan kompleks."

BAB = bab(
    "Penyelesaian Kuantitatif Sistem Linear Homogen",
    "Bab ini menurunkan bentuk solusi sistem linear homogen dari pasangan nilai dan vektor karakteristiknya, untuk ketiga jenis "
    "akar.",
    "Pembahasan dibatasi pada matriks 2×2 berkoefisien tetap. Sistem berukuran lebih besar dan sistem tak homogen dibahas pada "
    "Bab 14.",
    s(
        "Akar real berbeda",
        "Pembaca mampu menyusun solusi sistem untuk akar real berbeda.",
        ["Dua pasangan", "Dua eksponensial", "Kombinasi linear"],
        "Akar real berbeda memberi dua solusi berbentuk eksponensial pada arah vektor karakteristiknya. Solusi umumnya adalah "
        "kombinasi linear keduanya dengan dua konstanta bebas.",
        "Hitung akarnya, cari vektornya, susun dua solusinya, lalu kombinasikan dengan dua konstanta.",
        "Contoh: akar −1 dan 4 pada matriks dengan entri 1, 2, 3, 2 memberi solusi kombinasikan eksponensial pada arah masing-"
        "masing. Latihan: susun solusi umum untuk akar −2 dan −3.",
        "Pembahasan tidak membahas pemilihan vektor berskala khusus; vektor sederhana dipakai.",
        "Subbab ini melanjutkan nilai karakteristik Bab 9 dan menjadi kasus pertama.",
        "Mengalikan vektor karakteristik dengan eksponensial yang salah nilainya.",
        S4,
    ),
    s(
        "Akar kompleks konjugat",
        "Pembaca mampu menyusun solusi sistem untuk akar kompleks konjugat.",
        ["Bagian real dan imajiner", "Kosinus dan sinus", "Arah berputar"],
        "Akar kompleks memberi solusi yang memuat kosinus dan sinus dikalikan eksponensial bagian realnya. Arah putarannya "
        "ditentukan oleh tanda bagian imajinernya.",
        "Ambil pasangan kompleksnya, susun bagian real dan imajinernya, lalu tulis solusinya dengan kosinus dan sinus.",
        "Contoh: akar ±i memberi solusi berputar dengan lintasan lingkaran pada bidang fase. Latihan: susun solusi untuk akar "
        "−1 ± 2i.",
        "Pembahasan tidak membahas penurunan bentuk kosinus-sinus secara panjang; hasilnya dipakai.",
        "Subbab ini melanjutkan Subbab A dan akar kompleks Buku 36 Bab 3.",
        "Mengabaikan bagian real akar sehingga solusinya tidak meluruh.",
        S1,
    ),
    s(
        "Akar real berulang",
        "Pembaca mampu menangani akar real berulang pada sistem.",
        ["Kekurangan vektor", "Faktor t", "Vektor tambahan"],
        "Akar real berulang dapat memberi hanya satu vektor karakteristik bebas. Dalam keadaan itu solusi kedua memuat faktor t "
        "bersama vektor tambahan yang diselesaikan dari sistem terkait.",
        "Periksa jumlah vektor bebasnya, bila kurang cari vektor tambahannya, lalu susun solusi dengan faktor t.",
        "Contoh: matriks dengan akar −1 berulang dan satu vektor bebas memerlukan solusi kedua berfaktor t. Latihan: periksa "
        "jumlah vektor bebas untuk matriks dengan akar 2 berulang.",
        "Pembahasan tidak membahas bentuk kanonik Jordan secara rinci; kasus dua dimensi dipakai.",
        "Subbab ini melanjutkan Subbab A dan akar berulang Buku 36 Bab 2.",
        "Mengalikan vektor yang sama dengan faktor t tanpa mencari vektor tambahannya.",
        S3,
    ),
    s(
        "Menerapkan syarat awal",
        "Pembaca mampu menerapkan syarat awal pada solusi sistem.",
        ["Dua syarat", "Sistem linear konstanta", "Pemeriksaan"],
        "Syarat awal pada sistem dua peubah memberi dua persamaan linear untuk konstantanya. Penyelesaian kedua persamaan itu "
        "menentukan satu lintasan tunggal.",
        "Susun solusi umumnya, terapkan kedua syarat awal, selesaikan sistem linearnya, lalu periksa hasilnya.",
        "Contoh: syarat x(0) = 1 dan y(0) = 0 pada solusi berputar memberi satu lintasan lingkaran tertentu. Latihan: terapkan "
        "syarat x(0) = 0 dan y(0) = 2.",
        "Pembahasan tidak membahas syarat awal yang saling bertentangan; syarat bebas dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi penutup perhitungan.",
        "Menerapkan syarat awal pada satu komponen solusi saja sehingga konstantanya tidak lengkap.",
        S2,
    ),
    s(
        "Membandingkan hasil dengan bidang fase",
        "Pembaca mampu mencocokkan solusi kuantitatif dengan pembacaan bidang fase.",
        ["Jenis akar dan bentuk lintasan", "Arah putar", "Pemeriksaan silang"],
        "Hasil kuantitatif harus cocok dengan pembacaan bidang fase: akar real memberi lintasan tanpa putaran, akar kompleks "
        "memberi putaran, dan tanda bagian real menentukan arah menuju atau menjauh.",
        "Bandingkan jenis akarnya dengan bentuk lintasan, periksa arah putarnya, lalu perbaiki bila tidak cocok.",
        "Contoh: akar −1 ± 2i harus memberi lintasan spiral menuju titik asal, bukan lingkaran. Latihan: cocokkan hasil Subbab B "
        "dengan sketsa bidang fase.",
        "Pembahasan tidak membahas pencocokan dengan data pengamatan; pencocokan dua cara analisis yang dipakai.",
        "Subbab ini menutup Bab 10 dan menyambung ke model predasi Bab 11.",
        "Menerima hasil yang tidak cocok dengan bidang fase karena perhitungannya tampak rapi.",
        S1,
    ),
)

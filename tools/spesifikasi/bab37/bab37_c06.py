# -*- coding: utf-8 -*-
"""bab37_c06.py — Bab 6 Buku 37: Titik Keseimbangan dan Klasifikasi Kualitatifnya."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Equilibrium Solutions*, titik keseimbangan sistem."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan titik tetap."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan titik keseimbangan."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Critical Points*, pencarian dan penamaan titik kritis."

BAB = bab(
    "Titik Keseimbangan dan Klasifikasi Kualitatifnya",
    "Bab ini mencari titik keseimbangan sistem dua peubah dan memberi nama bentuk lintasan di sekitarnya secara kualitatif.",
    "Pembahasan dibatasi pada sistem dua peubah dengan koefisien tetap atau tak linear sederhana. Klasifikasi penuh melalui "
    "nilai karakteristik menjadi urusan Bab 7 dan Bab 9.",
    s(
        "Mencari titik keseimbangan",
        "Pembaca mampu mencari titik keseimbangan sistem dua peubah.",
        ["Turunan nol", "Sistem aljabar", "Titik pada bidang fase"],
        "Titik keseimbangan dicari dengan menetapkan kedua turunan sama dengan nol. Hasilnya berupa sistem persamaan aljabar "
        "yang penyelesaiannya adalah titik tetap pada bidang fase.",
        "Tetapkan kedua turunan nol, selesaikan sistem aljabarnya, lalu tandai titiknya pada bidang fase.",
        "Contoh: sistem x' = x(2 − y) dan y' = y(x − 1) memiliki titik keseimbangan (0, 0) dan (1, 2). Latihan: cari titik "
        "keseimbangan sistem x' = x − y dan y' = y − x.",
        "Pembahasan tidak membahas titik keseimbangan yang tak terhingga banyaknya; kasus terpisah dipakai.",
        "Subbab ini melanjutkan bidang fase Bab 5 dan menjadi langkah pertama klasifikasi.",
        "Menetapkan peubah sama dengan nol, bukan turunannya, sehingga titik yang diperoleh bukan keseimbangan.",
        S1,
    ),
    s(
        "Menggolongkan bentuk sekitar titik",
        "Pembaca mampu menggolongkan bentuk lintasan di sekitar titik keseimbangan.",
        ["Simpul", "Pusat", "Pelana"],
        "Bentuk lintasan di sekitar titik keseimbangan digolongkan menjadi simpul, pusat, dan pelana. Simpul memusat ke satu "
        "arah, pusat melingkar, dan pelana mendekat pada satu arah tetapi menjauh pada arah lain.",
        "Gambar beberapa trajektori di sekitar titiknya, bandingkan arah masuk dan keluarnya, lalu namai bentuknya.",
        "Contoh: sistem x' = x dan y' = −y memberi bentuk pelana karena satu arah menjauh dan lainnya mendekat. Latihan: "
        "golongkan bentuk sekitar titik asal untuk x' = −x dan y' = −y.",
        "Pembahasan tidak membahas penggolongan melalui nilai karakteristik; pembacaan bentuk yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menjadi penamaan kualitatif.",
        "Menyebut pusat untuk lintasan yang sebenarnya berbentuk spiral menuju titik.",
        S4,
    ),
    s(
        "Pelinearan di sekitar titik",
        "Pembaca mampu melinearkan sistem tak linear di sekitar titik keseimbangannya.",
        ["Turunan parsial", "Matriks Jacobi", "Sistem linear pendekatan"],
        "Pelinearan dilakukan dengan mengambil turunan parsial fungsi ruas kanan di titik keseimbangannya. Matriks yang "
        "diperoleh memberi sistem linear yang mendekati perilaku sistem aslinya di dekat titik itu.",
        "Hitung turunan parsialnya, evaluasi di titik keseimbangan, susun matriksnya, lalu tuliskan sistem linearnya.",
        "Contoh: pelinearan x' = x(2 − y) di sekitar (1, 2) memberi matriks dengan entri 0, 1, 2, dan 0. Latihan: linearkan di "
        "sekitar (0, 0).",
        "Pembahasan tidak membahas titik yang pelinearannya gagal; titik dengan matriks tak singular dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi jembatan ke Bab 9.",
        "Mengevaluasi turunan parsial di titik asal padahal titik keseimbangannya bukan titik asal.",
        S3,
    ),
    s(
        "Menafsirkan titik keseimbangan pada model",
        "Pembaca mampu menafsirkan titik keseimbangan pada model terapan.",
        ["Kesetimbangan populasi", "Kesetimbangan konsentrasi", "Kesetimbangan sepele"],
        "Pada model terapan, titik keseimbangan menyatakan keadaan yang tidak berubah terhadap waktu. Sebagian titik itu sepele, "
        "misalnya populasi nol, sedangkan yang lain bermakna bagi modelnya.",
        "Cari titik keseimbangannya, tandai yang sepele, lalu tafsirkan yang bermakna bagi modelnya.",
        "Contoh: titik (0, 0) pada model pemangsa-mangsa berarti kedua populasi nol, sedangkan (1, 2) berarti keduanya hidup "
        "bersama. Latihan: tafsirkan titik keseimbangan pada model dua tangki.",
        "Pembahasan tidak membahas kestabilan titik secara rinci; tafsirannya yang ditekankan.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi tafsiran model.",
        "Mengabaikan titik keseimbangan sepele sehingga jumlah titiknya kurang.",
        S2,
    ),
    s(
        "Menyusun gambar kualitatif",
        "Pembaca mampu menyusun gambar kualitatif lengkap untuk sistem dua peubah.",
        ["Titik ditandai", "Arah panah", "Keterangan gambar"],
        "Gambar kualitatif lengkap memuat semua titik keseimbangan, beberapa trajektori dengan arah panahnya, dan keterangan "
        "singkat tentang nama bentuknya.",
        "Tandai titik keseimbangannya, gambar trajektori di sekitarnya, beri arah panah, lalu lengkapi keterangannya.",
        "Contoh: gambar untuk sistem dengan titik (0, 0) dan (1, 2) memuat dua titik beserta arah lintasan di sekitarnya. "
        "Latihan: susun gambar untuk sistem x' = y dan y' = −x.",
        "Pembahasan tidak membahas gambar berskala; gambar kualitatif yang dipakai.",
        "Subbab ini menutup Bab 6 dan menyambung ke kestabilan Bab 7.",
        "Menggambar trajektori tanpa menandai arah waktunya sehingga kestabilannya tidak terbaca.",
        S1,
    ),
)

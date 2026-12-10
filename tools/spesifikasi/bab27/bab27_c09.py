# -*- coding: utf-8 -*-
"""bab27_c09.py — Bab 9 Buku 27: Lintasan Planar di Ruang."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 lintasan planar."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 kasus bidang datar."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Planar Paths in Space*."

BAB = bab(
    "Lintasan Tertutup Planar di Ruang dengan Permukaan Datar",
    "Bab ini menangani kasus paling lazim: lintasan di bidang datar dengan permukaan bidang sebagai penutupnya.",
    "Tanpa lintasan yang tidak terletak pada satu bidang; bentuk itu dibahas pada Bab 7 dan Bab 8.",
    s(
        "Mengenali lintasan planar",
        "Pembaca mampu memeriksa keseplanaran, lalu memilih bidang penutupnya.",
        ["Uji keseplanaran tiga titik", "Bidang penutup dari titik lintasan", "Contoh segitiga ruang"],
        "Lintasan disebut planar bila seluruh titiknya terletak pada satu bidang. Bidang itu langsung dipakai sebagai permukaan penutup "
        "sehingga perhitungannya paling ringan.",
        "Pertama ambil tiga titik pada lintasan, lalu susun bidangnya, kemudian periksa titik lainnya, misalnya segitiga ruang.",
        "Contoh: segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) planar pada bidang x + y + z = 1. Latihan: periksa keseplanaran titik "
        "(0, 0, 0), (1, 1, 0), (0, 1, 1), (1, 0, 1).",
        "Pembahasan tidak membahas uji keseplanaran dengan determinan; ujinya memakai persamaan bidang.",
        "Subbab ini memakai Subbab A Bab 5 dan bidang datar Buku 22 Bab 4.",
        "Menganggap empat titik selalu planar tanpa memeriksanya.",
        S1,
    ),
    s(
        "Normal bidang dan unsur luas",
        "Pembaca mampu menghitung normal, lalu menyusun unsur luasnya.",
        ["Normal dari hasil kali silang", "Unsur luas melalui proyeksi", "Contoh bidang x + y + z = 1"],
        "Normal bidang dihitung dari hasil kali silang dua vektor pada bidangnya. Unsur luasnya diperoleh dari perbandingan dengan "
        "proyeksi bidang itu pada bidang koordinat.",
        "Pertama hitung normalnya, lalu tentukan faktor proyeksinya, kemudian susun unsur luasnya, misalnya bidang "
        "x + y + z = 1.",
        "Contoh: bidang x + y + z = 1 memiliki normal ⟨1, 1, 1⟩ dan faktor proyeksi √3 terhadap bidang xy. Latihan: hitung faktor "
        "proyeksi bidang 2x + y + z = 1.",
        "Pembahasan tidak membahas bidang dengan normal yang tidak ternormalkan; normal selalu dipakai dalam bentuk ternormalkan.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 7.",
        "Memakai normal tanpa menormalkannya pada hasil kali titik.",
        S2,
    ),
    s(
        "Menyusun integrannya dengan curl",
        "Pembaca mampu menyusun integrannya, lalu menghitungnya pada satu contoh.",
        ["Hasil kali titik curl dengan normal", "Integran tetap pada bidang", "Contoh medan dengan curl tetap"],
        "Integran sisi permukaan adalah hasil kali titik curl dengan normal bidangnya. Bila keduanya tetap, integralnya cukup dihitung "
        "sebagai hasil kali dengan luas permukaan.",
        "Pertama hitung curl-nya, lalu hitung hasil kali titiknya dengan normal, kemudian kalikan dengan luasnya, misalnya medan dengan "
        "curl tetap.",
        "Contoh: curl ⟨0, 0, 2⟩ dengan normal ⟨0, 0, 1⟩ memberi integran 2. Latihan: hitung integrannya untuk curl ⟨2, 0, 0⟩ dengan "
        "normal ⟨1, 1, 1⟩/√3.",
        "Pembahasan tidak membahas medan dengan curl yang bergantung posisi; contoh memakai bentuk tetap.",
        "Subbab ini memakai Subbab B dan Subbab B Bab 6.",
        "Menghilangkan faktor normal ternormalkan sehingga hasilnya berlebih.",
        S3,
    ),
    s(
        "Pemeriksaan dengan jalur garis",
        "Pembaca mampu memeriksa hasil, lalu membandingkannya dengan jalur garis.",
        ["Perbandingan dua jalur", "Pemeriksaan pada satu segmen", "Contoh segitiga ruang"],
        "Hasil sisi permukaan diperiksa dengan menghitung satu segmen pada jalur garis atau menghitung seluruh jalur bila segmennya "
        "sedikit. Kesamaan hasil kedua jalur memastikan orientasinya benar.",
        "Pertama hitung sisi permukaannya, lalu hitung jalur garisnya, kemudian bandingkan hasilnya, misalnya segitiga ruang.",
        "Contoh: medan dengan curl (2z − 1) j pada segitiga (1, 0, 0), (0, 1, 0), (0, 0, 1) memberi hasil yang sama pada kedua jalur. "
        "Latihan: periksa hasil pada segitiga (2, 0, 0), (0, 2, 0), (0, 0, 2).",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab C dan Subbab A Bab 3.",
        "Membandingkan hasil dua jalur yang sebenarnya memakai permukaan berbeda.",
        S1,
    ),
    s(
        "Kasus batas: lintasan planar pada bidang miring curam",
        "Pembaca mampu menangani kemiringan curam, lalu memakai faktor proyeksi yang tepat.",
        ["Faktor proyeksi yang membesar", "Pilihan bidang proyeksi", "Contoh bidang hampir tegak"],
        "Bidang yang hampir tegak memiliki faktor proyeksi besar pada bidang koordinat yang sesuai. Pemilihan bidang proyeksi yang "
        "tepat menjaga perhitungan tetap stabil.",
        "Pertama periksa arah normalnya, lalu pilih bidang proyeksinya, kemudian hitung faktor proyeksinya, misalnya bidang hampir "
        "tegak.",
        "Contoh: bidang dengan normal ⟨1, 0, 0,5⟩ lebih mudah diproyeksikan ke bidang yz. Latihan: pilih bidang proyeksi untuk bidang "
        "x + 0,01y = 1.",
        "Pembahasan tidak membahas kestabilan numerik secara formal; pilihan didasarkan pada besar faktor proyeksi.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian lintasan planar.",
        "Memproyeksikan bidang hampir tegak ke bidang yang membuat faktornya sangat besar.",
        S2,
    ),
)

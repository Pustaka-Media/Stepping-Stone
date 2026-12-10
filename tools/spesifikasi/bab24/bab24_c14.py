# -*- coding: utf-8 -*-
"""bab24_c14.py — Bab 14 Buku 24: Latihan Terpadu Kerja dan Integral Garis Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 latihan integral medan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Line Integrals*."

BAB = bab(
    "Latihan Terpadu Kerja dan Integral Garis Vektor",
    "Bab ini menggabungkan berbagai bentuk kurva dan medan dalam satu rangkaian latihan.",
    "Tanpa latihan pada medan konservatif; latihannya ada pada Buku 25 Bab 7.",
    s(
        "Latihan pada ruas lurus dan medan polinomial",
        "Pembaca mampu menghitung integral ruas lurus, lalu memeriksanya dengan parameterisasi linear.",
        ["Parameterisasi linear sederhana", "Medan polinomial berpangkat rendah", "Contoh F = ⟨x², x y⟩"],
        "Ruas lurus dengan parameterisasi linear memberi turunan tetap sehingga perhitungannya ringkas. Medan polinomial berpangkat "
        "rendah menjadi latihan pemanasan yang tepat.",
        "Pertama parameterisasi ruasnya, lalu substitusikan medannya, kemudian hitung integralnya, misalnya F = ⟨x², x y⟩.",
        "Contoh: F = ⟨x², x y⟩ pada r(t) = (t, t) dengan 0 ≤ t ≤ 1 memberi ∫2t² dt = 2/3. Latihan: hitung medan itu pada "
        "r(t) = (t, 2t).",
        "Pembahasan tidak membahas medan berpangkat tinggi; latihan dibatasi derajat dua.",
        "Subbab ini memakai penilaian Bab 3 dan ruas lurus Bab 4.",
        "Menghitung turunan parameter sebagai ⟨1, 0⟩ untuk lintasan miring.",
        S1,
    ),
    s(
        "Latihan pada lingkaran dan busur",
        "Pembaca mampu menghitung integral pada busur, lalu memeriksa arah putarnya.",
        ["Parameterisasi sudut", "Batas busur yang sesuai arah", "Contoh F = ⟨−y, x⟩ pada seperempat busur"],
        "Busur lingkaran dihitung dengan parameter sudut dan batas yang sesuai arahnya. Pemeriksaan arah memastikan tanda hasil "
        "sesuai orientasi soal.",
        "Pertama parameterisasi busurnya, lalu tentukan batas sudutnya, kemudian hitung integralnya, misalnya F = ⟨−y, x⟩ pada "
        "seperempat busur.",
        "Contoh: F = ⟨−y, x⟩ pada busur satuan dari (1, 0) ke (0, 1) memberi π/2. Latihan: hitung pada busur jari-jari 2.",
        "Pembahasan tidak membahas busur yang tidak berpusat di asal; bentuk itu dipakai pada latihan berikutnya.",
        "Subbab ini memakai Subbab A dan sirkulasi Bab 8.",
        "Memakai batas 0 sampai 2π untuk busur seperempat lingkaran.",
        S2,
    ),
    s(
        "Latihan pada kurva grafik fungsi",
        "Pembaca mampu menghitung integral pada kurva grafik, lalu memakai parameter x.",
        ["Parameter x dan turunan y", "Batas x yang sesuai", "Contoh F = ⟨y, x⟩ pada parabola"],
        "Kurva berbentuk grafik fungsi paling mudah diparameterisasi dengan x sebagai parameter. Turunan y terhadap x masuk ke "
        "komponen kedua hasil kali titik.",
        "Pertama tuliskan y sebagai fungsi x, lalu hitung dy/dx, kemudian integralkan pada batas x-nya, misalnya F = ⟨y, x⟩ pada "
        "parabola.",
        "Contoh: F = ⟨y, x⟩ pada y = x² dari x = 0 ke 1 memberi ∫(x² + 2x²) dx = 1. Latihan: hitung pada y = x² dari x = 1 ke 2.",
        "Pembahasan tidak membahas kurva yang berbalik arah terhadap x; kurva pada latihan selalu fungsi x.",
        "Subbab ini memakai Subbab A dan kurva grafik Buku 21 Bab 1.",
        "Memakai dx = dt pada parameter x sehingga komponen kedua hilang.",
        S3,
    ),
    s(
        "Latihan pada kurva ruang",
        "Pembaca mampu menghitung integral kurva ruang, lalu memeriksa ketiga komponennya.",
        ["Parameterisasi ruang", "Tiga suku hasil kali titik", "Contoh heliks"],
        "Kurva ruang menuntut tiga suku hasil kali titik yang diperiksa satu per satu. Pemeriksaan itu menangkap komponen yang "
        "terlewat sebelum integral dihitung.",
        "Pertama parameterisasi kurvanya, lalu hitung ketiga turunannya, kemudian jumlahkan suku hasil kali titiknya, misalnya "
        "heliks.",
        "Contoh: F = ⟨z, x, y⟩ pada heliks (cos t, sin t, t) dari 0 ke 2π memberi 3π. Latihan: hitung medan ⟨y, z, x⟩ pada heliks "
        "yang sama.",
        "Pembahasan tidak membahas kurva ruang dengan parameterisasi tidak halus; kurva pada latihan selalu halus.",
        "Subbab ini memakai Subbab A dan kurva ruang Buku 21 Bab 2.",
        "Menghitung dua suku saja sehingga sebagian hasilnya hilang.",
        S1,
    ),
    s(
        "Latihan lintasan bersegmen dan pemeriksaan akhir",
        "Pembaca mampu menghitung lintasan bersegmen, lalu memeriksa hasil dengan medan tetap.",
        ["Penjumlahan kerja per segmen", "Pemeriksaan dengan medan tetap", "Contoh lintasan tiga segmen"],
        "Lintasan bersegmen dihitung per segmen lalu dijumlahkan. Pemeriksaan dengan medan tetap yang sama memastikan tanda tiap "
        "segmen benar.",
        "Pertama pecah lintasannya, lalu hitung tiap segmen, kemudian jumlahkan dan periksa dengan medan tetap, misalnya lintasan "
        "tiga segmen.",
        "Contoh: medan ⟨0, x⟩ pada lintasan (0, 0) ke (2, 0) ke (2, 3) memberi 0 + 6 = 6. Latihan: hitung medan itu pada lintasan "
        "(0, 0) ke (0, 3) ke (2, 3).",
        "Pembahasan tidak membahas lintasan dengan segmen lengkung di tengah; contoh memakai segmen lurus.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan.",
        "Menjumlahkan hasil segmen tanpa memeriksa tanda arahnya.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab17_c12.py — Bab 12 Buku 17: Latihan Terpadu Gradien dan Bidang Singgung."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 latihan gradien."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 latihan turunan berarah."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 latihan bidang singgung."

BAB = bab(
    "Latihan Terpadu Gradien dan Bidang Singgung",
    "Bab ini menggabungkan perhitungan gradien, turunan berarah, dan bidang singgung dalam satu kumpulan soal. Setiap "
    "butir meminta dua alat sekaligus, dan pemeriksaannya memakai satu titik yang sama.",
    "Tanpa soal optimasi dan tanpa bidang singgung orde dua; keduanya menjadi bahan Buku 18.",
    s(
        "Gradien dan turunan berarah pada satu titik",
        "Pembaca mampu menghitung gradien dan turunan berarah pada satu titik, lalu memeriksa hasilnya dengan batas norma "
        "gradien.",
        [
            "Gradien sebagai vektor dua komponen",
            "Turunan berarah dengan arah bersatuan",
            "Contoh f(x, y) = x² + 2y² di (1, 1)",
        ],
        "Butir gabungan meminta gradien lebih dahulu, lalu turunan berarah memakai arah bersatuan. Pemeriksaannya memakai "
        "batas bahwa laju tidak melebihi norma gradien.",
        "Pertama hitung gradiennya, lalu normalkan arahnya, kemudian kalikan titik keduanya, misalnya x² + 2y² di (1, 1) "
        "memberi (2, 4).",
        "Contoh: f(x, y) = x² + 2y² di (1, 1) memiliki gradien (2, 4) dan turunan berarah 4,4 pada arah (0,6; 0,8). "
        "Latihan: hitung turunan berarah di titik yang sama pada arah (0, 1).",
        "Pembahasan tidak membahas arah yang bergantung titik; seluruh arah diberikan tetap.",
        "Subbab ini memakai gradien Bab 1 dan turunan berarah Bab 3.",
        "Menghitung turunan berarah tanpa memeriksa hasilnya terhadap norma gradien, sehingga kekeliruan besarnya lolos.",
        S1,
    ),
    s(
        "Bidang singgung dan linearisasi pada satu titik",
        "Pembaca mampu menyusun bidang singgung dan linearisasi, lalu memeriksa keduanya memberi nilai yang sama di satu "
        "titik.",
        [
            "Bidang singgung sebagai grafik linearisasi",
            "Pemeriksaan nilai di titik kerja",
            "Contoh f(x, y) = x²y di (1, 2)",
        ],
        "Bidang singgung dan linearisasi adalah dua penulisan untuk fungsi yang sama. Pemeriksaannya dilakukan dengan "
        "memasukkan titik kerja ke keduanya.",
        "Pertama hitung nilai fungsi dan kedua turunan parsialnya, lalu susun linearisasinya, kemudian periksa nilainya di "
        "titik kerja, misalnya x²y di (1, 2) memberi L = 4x + y − 4.",
        "Contoh: f(x, y) = x²y di (1, 2) memiliki bidang singgung z = 4x + y − 4 yang bernilai 2 di (1, 2). Latihan: susun "
        "bidang singgung f(x, y) = x y² di (2, 1).",
        "Pembahasan tidak membahas galat linearisasi; galat itu menjadi bahan Bab 14.",
        "Subbab ini memakai bidang singgung Bab 5 dan linearisasi Bab 7.",
        "Menuliskan linearisasi dengan koefisien tertukar, sehingga bidangnya bukan bidang singgung.",
        S2,
    ),
    s(
        "Vektor normal dan garis normal pada satu titik",
        "Pembaca mampu menyusun vektor normal dan garis normal, lalu memeriksa keduanya saling sesuai.",
        [
            "Normal sebagai koefisien bidang singgung",
            "Garis normal dengan arah normal",
            "Contoh permukaan z = x² + y² di (1, 2)",
        ],
        "Vektor normal permukaan menjadi koefisien bidang singgungnya dan sekaligus arah garis normalnya. Kedua hasil itu "
        "harus saling sesuai di titik yang sama.",
        "Pertama hitung turunan parsialnya, lalu susun vektor normalnya, kemudian tulis garis normalnya, misalnya "
        "x² + y² di (1, 2) memberi (−2, −4, 1).",
        "Contoh: permukaan z = x² + y² di (1, 2) memiliki normal (−2, −4, 1) dan garis normal berarah vektor itu. Latihan: "
        "susun normal dan garis normal permukaan z = xy di (2, 3).",
        "Pembahasan tidak membahas normal pada permukaan implisit selain sebagai pembanding; bentuk itu dibahas pada Bab 6.",
        "Subbab ini memakai bidang singgung Bab 5 dan normal permukaan Bab 8.",
        "Menukar tanda satu komponen normal, sehingga garis normalnya menyimpang.",
        S3,
    ),
    s(
        "Latihan pada permukaan implisit dan normal ruang",
        "Pembaca mampu menghitung normal permukaan implisit dan turunan berarah ruang, lalu memeriksa hasilnya di satu "
        "titik.",
        [
            "Gradien ruang sebagai bahan normal",
            "Turunan berarah dengan arah ruang bersatuan",
            "Contoh x² + y² + z² = 14 di (1, 2, 3)",
        ],
        "Butir ini menggabungkan gradien ruang dengan turunan berarah tiga komponen. Pemeriksaannya memakai bidang "
        "singgung permukaan di titik yang sama.",
        "Pertama hitung gradien ruangnya, lalu normalkan arah ruangnya, kemudian kalikan titik keduanya, misalnya "
        "x² + y² + z² = 14 di (1, 2, 3) memberi (2, 4, 6).",
        "Contoh: permukaan x² + y² + z² = 14 di (1, 2, 3) memiliki normal (2, 4, 6), dan turunan berarah pada arah "
        "(1, 0, 0) bernilai 2. Latihan: hitung turunan berarah pada arah (0, 0, 1) di titik yang sama.",
        "Pembahasan tidak membahas sisa linearisasi ruang; sisa itu menjadi bahan Bab 14.",
        "Subbab ini memakai normal Bab 8 dan turunan berarah ruang Bab 9.",
        "Memakai gradien dua komponen pada permukaan implisit, sehingga satu komponen hilang.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 latihan implisit ruang.",
    ),
    s(
        "Soal berjenjang dengan pemeriksaan seragam",
        "Pembaca mampu mengerjakan satu set soal berjenjang, lalu memeriksa seluruh butir di satu titik yang sama.",
        [
            "Jenjang dari gradien sampai normal",
            "Pemeriksaan seragam di satu titik",
            "Contoh empat butir pada titik (1, 1)",
        ],
        "Soal berjenjang disusun dari gradien sampai garis normal, dan seluruh butir diperiksa di titik yang sama. "
        "Pemeriksaan seragam memudahkan pembandingan hasil.",
        "Pertama kerjakan butir gradiennya, lalu naik ke turunan berarah, kemudian bidang singgung dan garis normal, "
        "misalnya seluruh butir pada (1, 1).",
        "Contoh: empat butir tentang x² + y², xy, x² + 2y², dan x y² diperiksa di titik (1, 1) yang memberi gradien (2, 2) "
        "pada butir pertama. Latihan: periksa gradien x y² di titik (1, 1).",
        "Pembahasan tidak membahas penilaian otomatis; pemeriksaan dikerjakan sendiri dengan satu titik uji.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan terpadu.",
        "Memakai titik uji berbeda pada tiap butir, sehingga hasilnya tidak dapat dibandingkan.",
        S1,
    ),
)

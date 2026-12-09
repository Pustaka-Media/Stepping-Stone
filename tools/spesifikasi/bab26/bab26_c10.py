# -*- coding: utf-8 -*-
"""bab26_c10.py — Bab 10 Buku 26: Wilayah dengan Beberapa Lubang."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 wilayah berlubang."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 perluasan wilayah."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Multiply Connected Regions*."

BAB = bab(
    "Wilayah dengan Beberapa Lubang dan Perluasan Teorema",
    "Bab ini menangani wilayah berlubang dengan membatasi medan dan menjumlahkan batasnya.",
    "Tanpa perhitungan bilangan lilit; pembahasan dibatasi pada satu atau dua lubang.",
    s(
        "Memecah wilayah berlubang dengan potongan",
        "Pembaca mampu memotong wilayah, lalu menjelaskan batas bantu yang saling meniadakan.",
        ["Potongan dari lubang ke batas luar", "Batas bantu dua arah", "Contoh cincin"],
        "Wilayah berlubang dipecah dengan potongan yang menghubungkan lubang ke batas luar. Batas bantu potongan itu ditempuh dua arah "
        "sehingga saling meniadakan.",
        "Pertama gambar potongannya, lalu tentukan arah batas bantunya, kemudian jumlahkan hasilnya, misalnya cincin.",
        "Contoh: cincin dipotong satu kali menjadi wilayah simpel terhubung dengan dua batas. Latihan: potong wilayah dengan dua "
        "lubang.",
        "Pembahasan tidak membahas potongan berbentuk lengkung; contoh memakai potongan lurus.",
        "Subbab ini memakai Subbab A Bab 1 dan penggabungan wilayah Bab 3.",
        "Menjumlahkan batas bantu dua kali searah sehingga hasilnya berlipat.",
        S1,
    ),
    s(
        "Menjumlahkan sirkulasi seluruh batas",
        "Pembaca mampu menghitung sirkulasi, lalu menjumlahkan batas luar dan batas lubang.",
        ["Batas luar berlawanan jarum jam", "Batas lubang searah jarum jam", "Contoh cincin"],
        "Sirkulasi wilayah berlubang sama dengan jumlah integral atas batas luar dan seluruh batas lubang dengan orientasi masing-"
        "masing. Orientasi batas lubang berlawanan dengan batas luar.",
        "Pertama hitung batas luarnya, lalu batas lubangnya, kemudian jumlahkan, misalnya cincin.",
        "Contoh: medan ⟨−y, x⟩ pada cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 2π(4 − 1). Latihan: hitung untuk jari-"
        "jari luar 3 dan dalam 1.",
        "Pembahasan tidak membahas wilayah dengan banyak lubang sekaligus; contoh dibatasi dua lubang.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 8.",
        "Menjumlahkan batas lubang tanpa membalik orientasinya.",
        S2,
    ),
    s(
        "Kasus medan dengan singularitas di lubang",
        "Pembaca mampu menerapkan teorema, lalu menjelaskan hasil yang bertahan meski lubangnya mengecil.",
        ["Singularitas di dalam lubang", "Integran nol di luar lubang", "Contoh medan kebalikan jarak"],
        "Bila singularitas medan berada di dalam lubang, integrannya nol di seluruh wilayah sehingga sirkulasinya berasal dari batas "
        "lubang saja. Hasilnya tidak bergantung besar lubangnya.",
        "Pertama periksa letak singularitasnya, lalu hitung integralnya, kemudian bandingkan dua ukuran lubang, misalnya medan "
        "kebalikan jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² memberi sirkulasi 2π untuk lubang berjari-jari berapa pun. Latihan: hitung untuk lubang berjari-"
        "jari 0,5.",
        "Pembahasan tidak membahas singularitas ganda; contoh memakai satu titik singular.",
        "Subbab ini memakai Subbab B dan Subbab A Buku 25 Bab 11.",
        "Mengharapkan hasil bergantung ukuran lubang padahal integrannya nol.",
        S3,
    ),
    s(
        "Perluasan teorema pada batas bercabang",
        "Pembaca mampu menyusun batas gabungan, lalu menghitung hasil akhirnya.",
        ["Batas gabungan dari beberapa komponen", "Penjumlahan aljabar", "Contoh wilayah berbentuk huruf C"],
        "Wilayah dengan batas bercabang disusun sebagai gabungan beberapa komponen batas. Hasil integralnya dijumlahkan secara aljabar "
        "menurut orientasi tiap komponen.",
        "Pertama susun daftar batasnya, lalu hitung tiap komponen, kemudian jumlahkan, misalnya wilayah huruf C.",
        "Contoh: wilayah huruf C memiliki batas luar dan satu lekukan yang dihitung terpisah. Latihan: susun batas wilayah berbentuk "
        "tapal kuda.",
        "Pembahasan tidak membahas batas dengan cabang lebih dari tiga; contoh dibatasi dua atau tiga komponen.",
        "Subbab ini memakai Subbab A dan Subbab B serta orientasi Bab 8.",
        "Menggabungkan dua komponen batas tanpa memperhatikan arahnya.",
        S1,
    ),
    s(
        "Kasus batas: wilayah berlubang yang lubangnya bersinggungan",
        "Pembaca mampu memeriksa persinggungan, lalu memisahkan wilayahnya.",
        ["Lubang yang bersinggungan", "Wilayah yang terpecah", "Contoh dua lubang bersinggungan"],
        "Lubang yang bersinggungan membuat wilayah terpecah menjadi bagian yang tidak lagi berlubang. Wilayah seperti itu dihitung "
        "per bagian.",
        "Pertama periksa persinggungannya, lalu pecah wilayahnya, kemudian hitung per bagian, misalnya dua lubang bersinggungan.",
        "Contoh: dua lubang bersinggungan membagi wilayah menjadi dua bagian simpel terhubung. Latihan: periksa tiga lubang "
        "bersinggungan.",
        "Pembahasan tidak membahas lubang yang berimpit sebagian; contoh memakai persinggungan di satu titik.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian wilayah berlubang.",
        "Memperlakukan dua lubang bersinggungan sebagai satu lubang.",
        S2,
    ),
)

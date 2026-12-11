# -*- coding: utf-8 -*-
"""bab18_c10.py — Bab 10 Buku 18: Interpretasi Geometris Pengali Lagrange."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 tafsir geometris."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 gradien sejajar."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 singgungan kurva tingkat."

BAB = bab(
    "Interpretasi Geometris Pengali Lagrange",
    "Bab ini menunjukkan gradien f dan g sejajar di solusi sebagai makna balik pengali Lagrange.",
    "Tanpa pembahasan bidang singgung berkendala dan tanpa bentuk orde dua berkendala; keduanya di luar cakupan bab ini.",
    s(
        "Gradien sejajar sebagai syarat singgungan",
        "Pembaca mampu menjelaskan syarat gradien sejajar sebagai singgungan kurva tingkat dengan kendala, lalu "
        "memeriksanya pada satu contoh.",
        [
            "Kurva tingkat yang bersinggungan dengan kendala",
            "Gradien sejajar di titik singgung",
            "Contoh f(x, y) = x² + y² dengan x + y = 4",
        ],
        "Di titik kandidat, kurva tingkat fungsi sasaran bersinggungan dengan kurva kendala. Pada singgungan itu, gradien "
        "keduanya sejajar.",
        "Pertama gambar kurva tingkat dan kendalanya, lalu periksa titik singgungnya, kemudian periksa kesejajaran "
        "gradiennya, misalnya lingkaran dan garis bersinggungan di (2, 2).",
        "Contoh: f(x, y) = x² + y² dengan kendala x + y = 4 memiliki kurva tingkat x² + y² = 8 yang bersinggungan dengan "
        "garis di (2, 2). Latihan: periksa singgungan untuk f = x y dengan x + y = 10.",
        "Pembahasan tidak membahas singgungan pada kendala lengkung yang rumit; kendala dibatasi pada garis dan lingkaran.",
        "Subbab ini memakai kurva tingkat Bab 2 dan pengali Lagrange Bab 8.",
        "Menyimpulkan singgungan dari satu gambar tanpa memeriksa kesejajaran gradiennya.",
        S1,
    ),
    s(
        "Membaca pengali dari perbandingan gradien",
        "Pembaca mampu membaca nilai pengali dari perbandingan gradien, lalu memeriksa hasilnya dengan perhitungan.",
        [
            "Pengali sebagai perbandingan komponen gradien",
            "Pemeriksaan pada kedua komponen",
            "Contoh f(x, y) = x² + y² dengan x + y = 4",
        ],
        "Nilai pengali sama dengan perbandingan komponen gradien fungsi sasaran terhadap komponen gradien kendala, dan "
        "perbandingan itu harus sama pada semua komponen.",
        "Pertama hitung kedua gradiennya di titik kandidat, lalu bagi komponennya, kemudian periksa kesamaannya, misalnya "
        "(4, 4) dibagi (1, 1) memberi 4.",
        "Contoh: di titik (2, 2), ∇f = (4, 4) dan ∇g = (1, 1) sehingga λ = 4 pada kedua komponen. Latihan: baca λ dari "
        "∇f = (5, 5) dan ∇g = (1, 1).",
        "Pembahasan tidak membahas pembagian komponen yang bernilai nol; kasus itu diperiksa dengan komponen lain.",
        "Subbab ini memakai Subbab A dan pengali Bab 8.",
        "Membagi komponen yang tertukar, sehingga nilai pengalinya tidak konsisten.",
        S2,
    ),
    s(
        "Interpretasi pada kendala lingkaran",
        "Pembaca mampu menafsirkan kandidat Lagrange pada kendala lingkaran, lalu menjelaskan letaknya secara geometris.",
        [
            "Kendala sebagai lingkaran berjari-jari tetap",
            "Kandidat di titik terjauh dan terdekat dari pusat",
            "Contoh f(x, y) = x + y dengan x² + y² = 2",
        ],
        "Pada kendala lingkaran, kandidat Lagrange terletak di titik terjauh atau terdekat dari pusat menurut arah fungsi "
        "sasaran. Kedua titik itu berseberangan pada diameter.",
        "Pertama tentukan arah fungsi sasarannya, lalu cari titik pada lingkaran searah arah itu, kemudian tentukan titik "
        "berlawanannya, misalnya x + y memberi (1, 1) dan (−1, −1).",
        "Contoh: f(x, y) = x + y dengan kendala x² + y² = 2 memiliki kandidat di (1, 1) dan (−1, −1) dengan nilai 2 dan "
        "−2. Latihan: tentukan kedua kandidat f(x, y) = x − y pada kendala yang sama.",
        "Pembahasan tidak membahas kendala elips; bentuk itu tetap diselesaikan dengan metode yang sama.",
        "Subbab ini memakai Subbab A dan B serta kendala Bab 8.",
        "Melaporkan satu kandidat saja, sehingga nilai terkecilnya terlewat.",
        S3,
    ),
    s(
        "Memeriksa kandidat dengan gambar kurva tingkat",
        "Pembaca mampu memeriksa kandidat dengan gambar kurva tingkat, lalu menyimpulkan kandidat mana yang optimum.",
        [
            "Kurva tingkat yang memotong kendala",
            "Kurva tingkat yang bersinggungan sebagai kandidat",
            "Contoh f(x, y) = x² + y² dengan x + y = 4",
        ],
        "Kurva tingkat yang memotong kendala masih dapat dinaikkan atau diturunkan nilainya, sedangkan yang bersinggungan "
        "sudah tidak. Karena itu singgungan menandai kandidat optimum.",
        "Pertama gambar beberapa kurva tingkat, lalu cari yang bersinggungan, kemudian simpulkan kandidatnya, misalnya "
        "lingkaran jari-jari 2√2 bersinggungan dengan garis.",
        "Contoh: pada f(x, y) = x² + y² dengan x + y = 4, kurva tingkat jari-jari kecil memotong garis, sedangkan jari-jari "
        "2√2 bersinggungan di (2, 2). Latihan: periksa singgungan untuk f = x y dengan x + y = 10.",
        "Pembahasan tidak membahas gambar berskala; pembacaan dibantu perhitungan singgungan.",
        "Subbab ini memakai Subbab A sampai C dan kurva tingkat Bab 2.",
        "Memilih kurva tingkat yang memotong kendala sebagai kandidat optimum, padahal nilainya masih dapat berubah.",
        S1,
    ),
    s(
        "Kasus batas: singgungan di ujung kendala",
        "Pembaca mampu mengenali singgungan di ujung kendala, lalu menjelaskan mengapa kandidatnya tidak selalu tertangkap "
        "metode Lagrange.",
        [
            "Kendala dengan ujung berupa titik",
            "Kandidat di ujung yang tidak memenuhi gradien sejajar",
            "Contoh kendala berupa ruas garis",
        ],
        "Kendala yang memiliki ujung dapat mencapai optimum di ujung itu tanpa gradien sejajar. Karena itu pemeriksaan ujung "
        "kendala tetap diperlukan pada setiap masalah terbatas.",
        "Pertama periksa apakah kendalanya memiliki ujung, lalu hitung nilai di ujung itu, kemudian bandingkan dengan "
        "kandidat Lagrange, misalnya ruas garis memiliki dua ujung.",
        "Contoh: kendala berupa ruas garis x + y = 4 dengan 0 ≤ x ≤ 4 dapat mencapai optimum di titik (0, 4) yang tidak "
        "tertangkap syarat gradien sejajar. Latihan: sebutkan ujung kendala ruas 0 ≤ y ≤ 3 pada x = 1.",
        "Pembahasan tidak membahas kendala dengan ujung yang saling bergantung; pemeriksaan ujung dilakukan satu per satu.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tafsir geometris.",
        "Mengandalkan metode Lagrange saja pada kendala berujung, sehingga nilai di ujung terlewat.",
        S2,
    ),
)

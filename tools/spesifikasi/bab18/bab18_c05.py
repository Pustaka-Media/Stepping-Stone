# -*- coding: utf-8 -*-
"""bab18_c05.py — Bab 5 Buku 18: Klasifikasi Titik Kritis dan Kasus Tak Pasti."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 kasus tak pasti."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 kasus determinan nol."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 uji alternatif."

BAB = bab(
    "Klasifikasi Titik Kritis dan Kasus Tak Pasti",
    "Bab ini menangani determinan nol yang hasilnya belum pasti dengan uji alternatif di sekitar titik.",
    "Tanpa pembahasan uji turunan orde tiga dan keempat secara formal; pemeriksaan alternatif dibatasi pada nilai di "
    "sekitar titik dan bentuk penampang.",
    s(
        "Mengapa determinan nol belum memberi kesimpulan",
        "Pembaca mampu menjelaskan mengapa determinan nol belum memberi kesimpulan, lalu menyebutkan langkah lanjutan "
        "yang diperlukan.",
        [
            "Tiga kemungkinan pada determinan nol",
            "Lembah, puncak, pelana, atau datar",
            "Contoh x⁴ + y⁴, −x⁴ − y⁴, dan x y",
        ],
        "Determinan nol dapat terjadi pada lembah, puncak, pelana, bahkan bagian permukaan yang datar. Karena itu hasil uji "
        "belum menentukan apa pun sebelum pemeriksaan lanjutan dilakukan.",
        "Pertama catat bahwa determinannya nol, lalu pilih pemeriksaan lanjutan, kemudian simpulkan setelah pemeriksaan "
        "itu, misalnya x⁴ + y⁴ memberi lembah.",
        "Contoh: x⁴ + y⁴ memiliki determinan nol di titik asal dan berupa lembah, sedangkan −x⁴ − y⁴ juga determinan nol "
        "tetapi berupa puncak. Latihan: periksa determinan Hessian x³ di titik asal.",
        "Pembahasan tidak memakai deret Taylor untuk memutuskan kasus tak pasti; pemeriksaan dilakukan dengan nilai dan "
        "penampang.",
        "Subbab ini memakai uji turunan kedua Bab 4.",
        "Menyimpulkan jenis titik dari determinan nol, padahal tandanya tidak memberi informasi apa pun.",
        S1,
    ),
    s(
        "Uji alternatif dengan nilai di sekitar titik",
        "Pembaca mampu memakai uji nilai di sekitar titik, lalu mengklasifikasikan titik kritis yang tak pasti.",
        [
            "Nilai pada beberapa arah di sekitar titik",
            "Pola naik atau turun ke segala arah",
            "Contoh f(x, y) = x⁴ + y⁴ di titik asal",
        ],
        "Uji alternatif membandingkan nilai fungsi di titik kritis dengan nilai pada beberapa titik di sekitarnya. Pola "
        "naik ke segala arah menandakan lembah, dan pola turun menandakan puncak.",
        "Pertama hitung nilai di titik kritis, lalu hitung nilai pada beberapa arah, kemudian simpulkan polanya, misalnya "
        "x⁴ + y⁴ selalu positif di luar titik asal.",
        "Contoh: f(x, y) = x⁴ + y⁴ bernilai 0 di titik asal dan positif di delapan arah pemeriksaan, sehingga titik asal "
        "berupa lembah. Latihan: periksa jenis titik asal pada f(x, y) = −x⁴ − y⁴.",
        "Pembahasan tidak membahas jumlah arah yang memadai; delapan arah dipakai sebagai pemeriksaan praktis.",
        "Subbab ini memakai Subbab A dan pemeriksaan nilai Bab 4.",
        "Memeriksa satu arah saja lalu menyimpulkan, sehingga pelana tampak sebagai lembah.",
        S2,
    ),
    s(
        "Uji alternatif dengan penampang potong",
        "Pembaca mampu memakai penampang potong sebagai uji alternatif, lalu menyimpulkan jenis titik dari bentuk "
        "potongannya.",
        [
            "Penampang pada dua arah utama",
            "Bentuk potongan yang berbeda-beda",
            "Contoh f(x, y) = x² y² di titik asal",
        ],
        "Penampang potong melalui titik kritis memperlihatkan bentuk permukaan pada arah yang dipotong. Bila dua arah "
        "memberi bentuk berbeda, titik itu bukan ekstrem.",
        "Pertama potong pada arah x, lalu pada arah y, kemudian bandingkan bentuknya, misalnya x² y² memberi nol di "
        "sepanjang kedua sumbu.",
        "Contoh: f(x, y) = x² y² memiliki penampang yang nol di sepanjang kedua sumbu, sehingga di titik asal permukaannya "
        "datar pada dua arah. Latihan: potong f(x, y) = x⁴ + y⁴ pada arah x = y.",
        "Pembahasan tidak membahas penampang miring yang rumit; penampang diambil pada arah sumbu dan diagonal utama.",
        "Subbab ini memakai Subbab A dan penampang potong Bab 6 Buku 15.",
        "Mengambil penampang yang tidak melalui titik kritis, sehingga bentuknya tidak berkaitan.",
        S3,
    ),
    s(
        "Klasifikasi lengkap sebuah fungsi",
        "Pembaca mampu mengklasifikasikan seluruh titik kritis sebuah fungsi, lalu menyusun kesimpulan lengkapnya.",
        [
            "Daftar titik kritis beserta jenisnya",
            "Pemeriksaan bertahap: determinan lalu uji alternatif",
            "Contoh f(x, y) = x⁴ + y⁴ − 2x²",
        ],
        "Klasifikasi lengkap memuat seluruh titik kritis beserta jenisnya. Pemeriksaannya bertahap: uji turunan kedua lebih "
        "dahulu, lalu uji alternatif untuk kasus tak pasti.",
        "Pertama cari seluruh titik kritis, lalu terapkan uji turunan kedua, kemudian pakai uji alternatif bila perlu, "
        "misalnya x⁴ + y⁴ − 2x² memberi tiga titik kritis.",
        "Contoh: f(x, y) = x⁴ + y⁴ − 2x² memiliki titik kritis di (0, 0), (1, 0), dan (−1, 0) dengan jenis yang berbeda. "
        "Latihan: kumpulkan titik kritis f(x, y) = x² + y² − 2x.",
        "Pembahasan tidak membahas klasifikasi pada fungsi tiga peubah; bentuk itu dibahas pada Bab 14.",
        "Subbab ini memakai Subbab A sampai C dan titik kritis Bab 3.",
        "Berhenti pada satu titik kritis, sehingga titik lain yang mungkin lebih penting terlewat.",
        S1,
    ),
    s(
        "Kasus batas: permukaan datar di sekitar titik kritis",
        "Pembaca mampu mengenali permukaan yang datar di sekitar titik kritis, lalu menjelaskan akibatnya bagi "
        "kesimpulan ekstrem.",
        [
            "Nilai yang sama di seluruh arah",
            "Titik kritis yang tidak tergolong ekstrem tegas",
            "Contoh f(x, y) = x² y² di titik asal",
        ],
        "Sebagian permukaan datar di sekitar titik kritis sehingga titik itu tidak tergolong lembah, puncak, maupun "
        "pelana secara tegas. Kesimpulannya harus dinyatakan sebagai kasus datar.",
        "Pertama periksa nilai pada beberapa arah, lalu periksa apakah semuanya sama, kemudian simpulkan, misalnya "
        "x² y² memberi nol di sepanjang kedua sumbu.",
        "Contoh: f(x, y) = x² y² bernilai nol di sepanjang kedua sumbu, tetapi positif di titik lain, sehingga titik asal "
        "bukan pelana maupun lembah tegas. Latihan: periksa titik asal pada f(x, y) = x³.",
        "Pembahasan tidak membahas klasifikasi formal untuk kasus datar; kesimpulan dinyatakan secara deskriptif.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kasus tak pasti.",
        "Memaksa salah satu dari tiga jenis titik pada kasus datar, padahal tidak satu pun berlaku tegas.",
        S2,
    ),
)

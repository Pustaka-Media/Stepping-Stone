# -*- coding: utf-8 -*-
"""bab26_c03.py — Bab 3 Buku 26: Gagasan Bukti dan Pemecahan Wilayah."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 gagasan bukti."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 bukti untuk wilayah sederhana."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Proving Green's Theorem*."

BAB = bab(
    "Gagasan Bukti dan Pemecahan Wilayah Sederhana",
    "Bab ini memberi intuisi pembuktian melalui wilayah tipe sederhana lalu penggabungannya.",
    "Tanpa bukti formal lengkap; langkah yang dituntut hanya kerangka untuk wilayah tipe I dan tipe II.",
    s(
        "Wilayah tipe I dan tipe II",
        "Pembaca mampu menggolongkan wilayah, lalu memilih tipe yang sesuai.",
        ["Wilayah tipe I dengan batas atas dan bawah", "Wilayah tipe II dengan batas kiri dan kanan", "Contoh setengah cakram"],
        "Wilayah tipe I dibatasi grafik fungsi x dengan batas atas dan bawah, sedangkan wilayah tipe II dibatasi grafik fungsi y. "
        "Penggolongan itu menentukan urutan integrasi yang dipakai pada bukti.",
        "Pertama gambar wilayahnya, lalu tentukan batas atas bawah atau kiri kanannya, kemudian golongkan tipenya, misalnya setengah "
        "cakram.",
        "Contoh: setengah cakram di atas sumbu x merupakan wilayah tipe I sekaligus tipe II. Latihan: golongkan wilayah di antara dua "
        "parabola.",
        "Pembahasan tidak membahas wilayah yang bukan kedua tipe; wilayah seperti itu dipecah lebih dulu.",
        "Subbab ini memakai integral lipat dua Buku 19 Bab 3 dan Subbab A Bab 1.",
        "Menganggap semua wilayah hanya bertipe I sehingga batas kirinya terlewat.",
        S1,
    ),
    s(
        "Bukti untuk satu suku bentuk sirkulasi",
        "Pembaca mampu mengikuti kerangka bukti, lalu menyusun langkahnya untuk satu suku.",
        ["Suku P dx dan suku Q dy dipisah", "Teorema dasar kalkulus pada batas", "Contoh wilayah tipe I"],
        "Kerangka bukti memisahkan kedua suku bentuk sirkulasi. Suku Q dy dibuktikan dengan wilayah tipe I, sedangkan suku P dx "
        "dengan wilayah tipe II.",
        "Pertama pisahkan sukunya, lalu pilih tipe wilayahnya, kemudian terapkan teorema dasar kalkulus pada batasnya, misalnya "
        "wilayah tipe I.",
        "Contoh: pada wilayah tipe I, suku Q dy terbukti melalui integral dalam terhadap y lalu teorema dasar kalkulus. Latihan: "
        "susun langkah untuk suku P dx pada wilayah tipe II.",
        "Pembahasan tidak membahas syarat kehalusan batas secara rinci; batas dianggap halus.",
        "Subbab ini memakai Subbab A dan teorema dasar kalkulus Buku 10 Bab 5.",
        "Memakai wilayah tipe I untuk membuktikan suku P dx sehingga batasnya tidak sesuai.",
        S2,
    ),
    s(
        "Penggabungan wilayah menjadi satu",
        "Pembaca mampu memecah wilayah, lalu menjelaskan pemusnahan batas dalam.",
        ["Pemecahan wilayah menjadi bagian sederhana", "Batas dalam yang saling meniadakan", "Contoh persegi panjang terbagi dua"],
        "Wilayah yang rumit dipecah menjadi bagian bertipe sederhana, lalu hasil tiap bagian dijumlahkan. Batas dalam yang berimpit "
        "ditempuh dua arah sehingga saling meniadakan.",
        "Pertama pecah wilayahnya, lalu jumlahkan hasil tiap bagian, kemudian periksa batas dalamnya, misalnya persegi panjang "
        "terbagi dua.",
        "Contoh: persegi panjang terbagi dua garis tegak memberi hasil yang sama dengan dihitung utuh karena batas dalam meniadakan. "
        "Latihan: pecah wilayah huruf L menjadi dua persegi panjang.",
        "Pembahasan tidak membahas pemecahan menjadi lebih dari tiga bagian; contoh dibatasi dua atau tiga bagian.",
        "Subbab ini memakai Subbab B dan penjumlahan wilayah Buku 19 Bab 5.",
        "Menjumlahkan batas dalam dua kali searah sehingga hasilnya berlipat.",
        S3,
    ),
    s(
        "Mengapa orientasi positif muncul",
        "Pembaca mampu menjelaskan asal orientasi, lalu memakainya pada bukti.",
        ["Arah tempuh pada batas atas dan bawah", "Tanda yang berasal dari arah", "Contoh wilayah tipe I"],
        "Orientasi positif muncul karena batas atas ditempuh ke kanan dan batas bawah ke kiri pada wilayah tipe I. Arah itu "
        "menghasilkan tanda yang tepat pada kedua suku.",
        "Pertama tentukan arah tiap batasnya, lalu periksa tandanya, kemudian susun hasilnya, misalnya wilayah tipe I.",
        "Contoh: batas bawah wilayah tipe I ditempuh dari kanan ke kiri sehingga menyumbang tanda negatif. Latihan: tentukan arah "
        "batas pada wilayah tipe II.",
        "Pembahasan tidak membahas orientasi pada wilayah berlubang; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab B serta orientasi Buku 24 Bab 9.",
        "Menempuh batas bawah ke kanan sehingga tanda hasilnya terbalik.",
        S1,
    ),
    s(
        "Kasus batas: wilayah yang menuntut pemecahan lebih halus",
        "Pembaca mampu menilai syarat, lalu memecah wilayah lebih kecil.",
        ["Wilayah berlubang sebagai batas", "Pemecahan bertahap", "Contoh wilayah berbentuk cincin"],
        "Wilayah dengan lubang atau batas berlekuk menuntut pemecahan bertahap sebelum bukti dapat dijalankan. Pemecahan itu menjaga "
        "agar setiap bagian termasuk tipe sederhana.",
        "Pertama tandai bagian yang rumit, lalu pecah bertahap, kemudian buktikan per bagian, misalnya wilayah cincin.",
        "Contoh: cincin dipecah menjadi empat bagian sederhana agar bukti berlaku di tiap bagian. Latihan: pecah wilayah berbentuk "
        "huruf U.",
        "Pembahasan tidak membahas pemecahan minimal; jumlah bagian tidak dioptimalkan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian gagasan bukti.",
        "Menjalankan bukti pada wilayah berlubang tanpa memecahnya.",
        S2,
    ),
)

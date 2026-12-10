# -*- coding: utf-8 -*-
"""bab30_c01.py — Bab 1 Buku 30: Pengantar Deret: Dari Barisan ke Penjumlahan Tak Hingga."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.2 deret sebagai jumlah parsial."
S2 = "Paul's Online Math Notes, *Calculus II — Series Basics*, definisi deret dan notasi sigma."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 notasi penjumlahan dan deret tak hingga."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh penulisan deret dan jumlah parsialnya."

BAB = bab(
    "Pengantar Deret: Dari Barisan ke Penjumlahan Tak Hingga",
    "Bab ini memindahkan gagasan barisan pada Buku 29 ke penjumlahan suku-sukunya, sekaligus menetapkan notasi dan "
    "arti penjumlahan tak hingga.",
    "Bab ini hanya menyiapkan kerangka. Seluruh uji konvergensi dibahas pada Bab 5 sampai Bab 15, sedangkan deret "
    "pangkat menjadi isi Buku 31.",
    s(
        "Notasi sigma dan suku umum deret",
        "Pembaca mampu menuliskan deret memakai notasi sigma dan menentukan suku umumnya.",
        ["Notasi ∑", "Batas indeks", "Suku umum a_k"],
        "Deret ditulis dengan notasi sigma, misalnya ∑ dari k = 1 sampai tak hingga a_k. Batas indeks dan suku umum "
        "harus sama-sama jelas agar deretnya tidak bermakna ganda.",
        "Tentukan suku umum, tetapkan indeks awal, tulis notasi sigmanya, lalu periksa dua suku pertama hasilnya.",
        "Contoh: deret 1/2 + 1/4 + 1/8 + ... ditulis ∑ 1/2^k dengan k mulai 1. Latihan: tulis 1/3 + 1/9 + 1/27 + ... "
        "dalam notasi sigma.",
        "Pembahasan tidak memakai indeks awal negatif; semua contoh mulai dari 0 atau 1.",
        "Subbab ini melanjutkan notasi barisan Buku 29 Bab 1 dan menjadi dasar seluruh Buku 30.",
        "Menuliskan batas indeks yang tidak sesuai dengan suku umum sehingga deretnya bergeser.",
        S2,
    ),
    s(
        "Jumlah parsial sebagai jembatan",
        "Pembaca mampu membentuk barisan jumlah parsial dari suatu deret dan memakai barisan itu untuk menetapkan jumlahnya.",
        ["Definisi S_n", "Hubungan dengan suku", "Jumlah sebagai limit"],
        "Jumlah parsial S_n adalah jumlah n suku pertama, dan S_n − S_{n−1} = a_n. Deret konvergen bila barisan jumlah "
        "parsialnya konvergen, dan jumlahnya adalah limit barisan itu.",
        "Susun S_n dari suku umumnya, periksa hubungannya dengan a_n, lalu hitung limit barisan S_n.",
        "Contoh: untuk a_k = 1/2^k diperoleh S_n = 1 − 1/2^n sehingga jumlahnya 1. Latihan: tentukan S_n untuk "
        "a_k = 1/3^k.",
        "Pembahasan tidak memakai rumus jadi deret geometri; rumus itu diturunkan pada Bab 2.",
        "Subbab ini melanjutkan Subbab A dan menjadi acuan definisi pada Bab 3.",
        "Menganggap jumlah deret sebagai nilai S_n untuk suatu n yang besar.",
        S1,
    ),
    s(
        "Membedakan deret dari barisan",
        "Pembaca mampu menjaga batas antara pertanyaan suku dan pertanyaan jumlah.",
        ["Objek barisan", "Objek deret", "Kesimpulan yang berbeda"],
        "Barisan menanyakan tujuan suku-sukunya, sedangkan deret menanyakan tujuan jumlah parsialnya. Barisan yang "
        "konvergen dapat menghasilkan deret yang divergen, seperti pada deret harmonik.",
        "Tentukan objeknya, pilih barisan yang sesuai, lalu pakai kriteria kekonvergenan yang tepat untuk objek itu.",
        "Contoh: barisan 1/k menuju 0, tetapi deretnya divergen. Latihan: bandingkan barisan 1/k² dengan deretnya.",
        "Pembahasan tidak membahas deret yang sukunya tidak menuju nol; kasus itu diuji pada Bab 5.",
        "Subbab ini merangkum Buku 29 Bab 16 dan menutup kerangka pengantar.",
        "Menjawab pertanyaan deret dengan memeriksa limit suku umumnya saja.",
        S3,
    ),
    s(
        "Sifat kelinieran pada penulisan deret",
        "Pembaca mampu memindahkan kelipatan dan penjumlahan deret ke dalam notasi sigma dengan benar.",
        ["Kelipatan konstanta", "Penjumlahan dua deret", "Pergeseran indeks"],
        "Deret yang konvergen dapat dikalikan konstanta dan dijumlahkan suku demi suku, dengan hasil mengikuti aturan "
        "yang sama. Pergeseran indeks diperbolehkan asalkan suku umumnya ikut disesuaikan.",
        "Keluarkan konstanta atau pisahkan penjumlahannya, sesuaikan indeks, lalu tulis suku umum yang baru.",
        "Contoh: ∑ 3/2^k = 3 ∑ 1/2^k = 3. Latihan: tulis ∑ (1/2^k + 1/3^k) sebagai dua deret terpisah.",
        "Penjumlahan hanya sah bila kedua deret konvergen; syarat itu ditegaskan pada Bab 4.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal operasi deret pada Bab 4.",
        "Memisahkan deret yang tidak konvergen lalu menyimpulkan jumlahnya berhingga.",
        S4,
    ),
    s(
        "Kapan penjumlahan tak hingga bermakna",
        "Pembaca mampu menjelaskan arti penjumlahan tak hingga dan membedakannya dari penjumlahan berhingga.",
        ["Limit jumlah parsial", "Bukan penjumlahan biasa", "Prasyarat kebermaknaan"],
        "Penjumlahan tak hingga tidak dilakukan dengan menjumlahkan suku satu per satu sampai habis, melainkan dengan "
        "mengambil limit jumlah parsial. Tanpa limit itu, penulisan deret hanya bentuk, belum nilai.",
        "Nyatakan deret sebagai limit jumlah parsial, periksa apakah limitnya ada, lalu tafsirkan hasilnya sebagai jumlah.",
        "Contoh: deret 1 − 1 + 1 − 1 + ... memiliki jumlah parsial 1; 0; 1; 0 sehingga tidak punya jumlah. Latihan: "
        "tentukan jumlah parsial deret 2 − 2 + 2 − 2 + ...",
        "Pembahasan tidak membahas penjumlahan cara Cesàro; hanya limit jumlah parsial yang dipakai.",
        "Subbab ini menutup Bab 1 dan menjadi landasan definisi pada Bab 3.",
        "Menjumlahkan deret dengan mengelompokkan suku secara bebas sehingga hasilnya berubah.",
        S2,
    ),
)

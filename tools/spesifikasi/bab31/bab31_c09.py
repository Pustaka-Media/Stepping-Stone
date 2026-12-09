# -*- coding: utf-8 -*-
"""bab31_c09.py — Bab 9 Buku 31: Keunikan Penulisan Deret Pangkat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 keunikan koefisien deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, catatan keunikan representasi deret pangkat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 ketunggalan koefisien deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, bukti koefisien tunggal lewat turunan di pusat."

BAB = bab(
    "Keunikan Penulisan Deret Pangkat",
    "Bab ini menunjukkan bahwa bila sebuah fungsi memiliki deret pangkat pada suatu selang, koefisiennya tunggal dan "
    "ditentukan oleh turunan fungsi di pusatnya.",
    "Keunikan berlaku pada selang kekonvergenan, bukan pada satu titik. Akibatnya dua deret pangkat yang sama sebagai "
    "fungsi harus memiliki koefisien yang sama.",
    s(
        "Pernyataan ketunggalan koefisien",
        "Pembaca mampu menyatakan bahwa koefisien deret pangkat suatu fungsi bersifat tunggal.",
        ["Dua deret sama sebagai fungsi", "Koefisien sama", "Berlaku pada selang"],
        "Bila ∑ c_k (x − a)^k sama dengan ∑ d_k (x − a)^k untuk semua x pada suatu selang, maka c_k = d_k untuk setiap k. "
        "Penulisan deret pangkat suatu fungsi karenanya tunggal.",
        "Samakan kedua deret, bandingkan koefisien suku sejenis, lalu simpulkan kesamaan koefisiennya.",
        "Contoh: bila 1/(1 − x) ditulis dua cara, koefisien x² harus sama pada keduanya. Latihan: bandingkan koefisien "
        "x³ pada dua penulisan 1/(1 + x).",
        "Pembahasan tidak membuktikan ketunggalan secara formal; buktinya cukup ditunjukkan lewat turunan di pusat.",
        "Subbab ini melanjutkan operasi deret Bab 4 sampai Bab 8 dan menjadi dasar teknik koefisien tak tentu.",
        "Menyimpulkan kesamaan koefisien dari kesamaan nilai di satu titik saja.",
        S2,
    ),
    s(
        "Koefisien dari turunan di pusat",
        "Pembaca mampu menentukan koefisien deret pangkat lewat turunan fungsi di pusatnya.",
        ["Rumus c_k = f^{(k)}(a)/k!", "Penurunan lewat turunan berulang", "Peran faktorial"],
        "Menurunkan deret k kali lalu mengevaluasi di x = a menyisakan k! c_k. Karena itu c_k = f^{(k)}(a)/k!, yang menjadi "
        "dasar deret Taylor pada Buku 32.",
        "Turunkan deretnya bertahap, evaluasi di pusat, bagi dengan faktorialnya, lalu tulis koefisiennya.",
        "Contoh: untuk f(x) = 1/(1 − x) di pusat 0 diperoleh c_2 = 1 karena f''(0) = 2 dan 2/2! = 1. Latihan: tentukan "
        "c_3 untuk f(x) = 1/(1 + x).",
        "Pembahasan tidak menurunkan rumus umum secara penuh; penurunan tiga orde pertama dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan menjadi jembatan ke Buku 32 Bab 2.",
        "Lupa membagi dengan faktorial sehingga koefisiennya terlalu besar.",
        S3,
    ),
    s(
        "Akibat: dua fungsi berbeda tidak dapat memiliki deret sama",
        "Pembaca mampu memakai ketunggalan untuk menolak penulisan deret yang keliru.",
        ["Pemeriksaan koefisien", "Penolakan deret", "Contoh fungsi berbeda"],
        "Bila dua deret pangkat memiliki koefisien berbeda, keduanya tidak dapat mewakili fungsi yang sama pada selang "
        "yang sama. Ketunggalan ini dipakai untuk memeriksa hasil perhitungan.",
        "Bandingkan koefisien dua deret, bila ada yang berbeda simpulkan keduanya bukan deret fungsi yang sama.",
        "Contoh: deret 1 + x + 2x² tidak mungkin mewakili 1/(1 − x) yang koefisien x²-nya 1. Latihan: periksa apakah "
        "1 + 2x + 4x² dapat mewakili 1/(1 − 2x).",
        "Pembahasan tidak membahas deret yang hanya berbeda di titik pusat; kasus itu dianggap sepele.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat periksa pada latihan Bab 12.",
        "Menerima deret yang koefisiennya berbeda karena nilainya kebetulan cocok di satu titik.",
        S4,
    ),
    s(
        "Ketunggalan pada operasi deret",
        "Pembaca mampu memakai ketunggalan untuk memeriksa hasil penjumlahan dan perkalian deret.",
        ["Pemeriksaan hasil operasi", "Perbandingan koefisien", "Konsistensi hasil"],
        "Hasil operasi deret pangkat harus konsisten dengan ketunggalan. Bila koefisien hasil operasi berbeda dari deret "
        "yang seharusnya, ada kekeliruan pada langkah operasinya.",
        "Hitung hasil operasi, bandingkan koefisiennya dengan deret acuan, lalu telusuri bila ada ketidaksesuaian.",
        "Contoh: hasil kali ∑ x^k dengan (1 − x) harus memberi koefisien nol untuk semua pangkat positif. Latihan: "
        "periksa hasil kali ∑ x^k dengan (1 + x).",
        "Pembahasan tidak menuntut pemeriksaan seluruh koefisien; cukup beberapa suku pertama.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat pemeriksaan pada Bab 12.",
        "Mengabaikan ketidaksesuaian koefisien karena hasil akhirnya tampak wajar.",
        S1,
    ),
    s(
        "Menuju deret Taylor",
        "Pembaca mampu menjelaskan bahwa ketunggalan menjadi dasar penentuan deret Taylor suatu fungsi.",
        ["Koefisien dari turunan", "Bentuk deret Taylor", "Jembatan ke Buku 32"],
        "Karena deret pangkat suatu fungsi tunggal, koefisiennya harus ditentukan oleh turunan fungsi di pusat. Bentuk "
        "inilah yang disebut deret Taylor dan dibahas tuntas pada Buku 32.",
        "Tentukan turunan fungsi di pusat, susun koefisiennya, lalu tulis deretnya beserta daerah berlakunya.",
        "Contoh: f(x) = e^x memiliki semua turunan bernilai 1 di pusat sehingga c_k = 1/k!. Latihan: tentukan tiga "
        "koefisien pertama untuk f(x) = cos x di pusat 0.",
        "Pembahasan tidak masuk ke sisa Taylor dan batas galat; keduanya menjadi isi Buku 32 Bab 7.",
        "Subbab ini menutup Bab 9 dan menyambung ke titik singular Bab 10.",
        "Menyusun deret dari turunan tanpa memeriksa daerah kekonvergenannya.",
        S3,
    ),
)

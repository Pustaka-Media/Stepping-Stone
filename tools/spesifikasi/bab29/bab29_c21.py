# -*- coding: utf-8 -*-
"""bab29_c21.py — Bab 21 Buku 29: Pendahuluan Barisan Fungsi dan Kekonvergenan Titik per Titik."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 barisan fungsi dan kekonvergenan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 catatan barisan fungsi dan kekonvergenan titik per titik."
S3 = "Paul's Online Math Notes, *Calculus II — Power Series*, bagian fungsi sebagai limit barisan fungsi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh f_n(x) = x^n pada selang satuan."

BAB = bab(
    "Pendahuluan Barisan Fungsi dan Kekonvergenan Titik per Titik",
    "Bab ini memperluas gagasan barisan dari bilangan ke fungsi: setiap suku berupa fungsi, dan kekonvergenannya "
    "diperiksa pada tiap titik secara terpisah.",
    "Pembahasan hanya sampai kekonvergenan titik per titik. Kekonvergenan seragam, penukaran limit dengan turunan dan "
    "integral, serta deret pangkat menjadi isi Buku 31 dan buku lanjutan.",
    s(
        "Barisan fungsi dan nilai pada tiap titik",
        "Pembaca mampu menjelaskan bahwa barisan fungsi menghasilkan barisan bilangan untuk setiap titik x yang dipilih.",
        ["Suku f_n(x)", "Titik x tetap", "Barisan bilangan yang bergantung pada x"],
        "Barisan fungsi {f_n} memuat fungsi untuk setiap indeks n. Bila titik x ditahan tetap, nilai f_n(x) membentuk "
        "barisan bilangan biasa yang dapat diperiksa limitnya.",
        "Pilih titik x, hitung nilai tiap fungsi pada titik itu, susun barisan bilangannya, lalu tentukan limitnya.",
        "Contoh: f_n(x) = x^n pada x = 0,5 memberi 0,5; 0,25; 0,125; ... menuju 0. Latihan: hitung barisan nilai pada "
        "x = 0,9.",
        "Pembahasan tidak memakai fungsi yang tidak terdefinisi pada sebagian titik; domain selalu disepakati lebih dahulu.",
        "Subbab ini melanjutkan barisan bilangan Bab 1 dan menjadi dasar Subbab B sampai E.",
        "Menghitung nilai pada beberapa titik lalu menganggap semua titik berperilaku sama.",
        S1,
    ),
    s(
        "Fungsi limit dan penentuannya per titik",
        "Pembaca mampu menentukan fungsi limit dari barisan fungsi dengan menghitung limit pada tiap titik.",
        ["Limit untuk x tetap", "Fungsi limit f(x)", "Daerah kekonvergenan"],
        "Fungsi limit f didefinisikan dengan f(x) sama dengan limit barisan f_n(x) pada setiap titik x yang limitnya ada. "
        "Himpunan titik itu disebut daerah kekonvergenan.",
        "Ambil x sembarang, tentukan syarat agar limitnya ada, tulis fungsi limitnya, lalu sebutkan daerah kekonvergenannya.",
        "Contoh: f_n(x) = x^n pada [0,1] memberi fungsi limit 0 untuk x < 1 dan 1 untuk x = 1. Latihan: tentukan fungsi "
        "limit g_n(x) = x^n pada [0,2].",
        "Pembahasan tidak menuntut bukti keseragaman; daerah kekonvergenan cukup ditentukan per titik.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal contoh titik ketidakseragaman pada Subbab D.",
        "Menyimpulkan fungsi limit dari beberapa titik contoh tanpa memeriksa batas daerahnya.",
        S3,
    ),
    s(
        "Kekonvergenan titik per titik",
        "Pembaca mampu merumuskan arti kekonvergenan titik per titik dan membedakannya dari kekonvergenan menyeluruh.",
        ["Syarat per titik", "Ambang N bergantung pada x", "Kesimpulan menyeluruh"],
        "Barisan fungsi konvergen titik per titik bila pada setiap titik x, barisan bilangannya konvergen. Ambang indeks "
        "N boleh bergantung pada titik x yang dipilih dan pada toleransinya.",
        "Ambil titik x, tetapkan toleransi, cari ambang N untuk titik itu, lalu tunjukkan hal yang sama berlaku untuk "
        "setiap titik di daerahnya.",
        "Contoh: f_n(x) = x/n konvergen titik per titik ke 0 pada seluruh garis real. Latihan: tunjukkan h_n(x) = x/n² "
        "juga konvergen titik per titik.",
        "Pembahasan tidak membahas keseragaman ambang N; hal itu menjadi isi Buku 31 Bab 18.",
        "Subbab ini melanjutkan Subbab B dan menjadi bahan pembanding pada Subbab D.",
        "Menganggap ambang N harus sama untuk semua titik, lalu menyimpulkan kekonvergenan gagal.",
        S2,
    ),
    s(
        "Contoh yang tidak seragam: x^n pada satuan",
        "Pembaca mampu menunjukkan bahwa kekonvergenan titik per titik tidak menjamin sifat fungsi limit yang baik.",
        ["Fungsi kontinu", "Limit yang tidak kontinu", "Sumber ketidakseragaman"],
        "Setiap f_n(x) = x^n kontinu pada [0,1], tetapi fungsi limitnya tidak kontinu di x = 1. Jadi kekonvergenan "
        "titik per titik tidak mempertahankan kesinambungan.",
        "Tunjukkan kekontinuan tiap suku, tentukan fungsi limitnya, periksa kesinambungannya, lalu jelaskan penyebabnya.",
        "Contoh: f_n(x) = x^n memberi limit 0 pada [0,1) dan 1 di x = 1 sehingga melompat di ujung selang. Latihan: "
        "periksa kesinambungan fungsi limit g_n(x) = x^n pada [0;0,5].",
        "Pembahasan tidak membahas ukuran ketidakseragaman secara kuantitatif; cukup ditunjukkan contohnya.",
        "Subbab ini melanjutkan Subbab C dan menjadi alasan kehati-hatian pada Buku 31 Bab 18.",
        "Menukar limit dan operasi kesinambungan tanpa memeriksa keseragaman.",
        S4,
    ),
    s(
        "Kaitan ke deret fungsi",
        "Pembaca mampu menjelaskan bahwa deret fungsi adalah barisan jumlah parsial fungsi, sehingga alatnya sama.",
        ["Jumlah parsial fungsi", "Kekonvergenan per titik", "Jembatan ke deret pangkat"],
        "Deret fungsi dibaca sebagai limit barisan jumlah parsial fungsinya. Karena itu seluruh pengertian pada bab ini "
        "berlaku juga bagi deret fungsi, termasuk peringatan tentang ketidakseragaman.",
        "Bentuk jumlah parsial fungsinya, tentukan limitnya per titik, lalu tafsirkan hasilnya sebagai fungsi jumlah.",
        "Contoh: jumlah parsial 1 + x + x² + ... adalah (1 − x^{n+1})/(1 − x) yang menuju 1/(1 − x) untuk |x| < 1. "
        "Latihan: tentukan fungsi jumlah untuk 1 + x² + x⁴ + ...",
        "Rumus jumlah deret geometri dipakai sebagai contoh; penurunannya ada pada Buku 30 Bab 2 dan Buku 31 Bab 7.",
        "Subbab ini menutup Bab 21 dan menyambung ke deret fungsi Buku 30 Bab 18 serta deret pangkat Buku 31.",
        "Menjumlahkan deret fungsi dengan rumus deret bilangan tanpa memeriksa daerah kekonvergenannya.",
        S3,
    ),
)

# -*- coding: utf-8 -*-
"""bab29_c11.py — Bab 11 Buku 29: Sifat Limit dan Pertidaksamaan pada Barisan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 sifat urutan pada limit."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian limit barisan dan ketaksamaan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 sifat perbandingan limit."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh pelanggaran arah ketaksamaan pada limit."

BAB = bab(
    "Sifat Limit dan Pertidaksamaan pada Barisan",
    "Bab ini membahas bagaimana ketaksamaan antar suku terbawa ke limit, termasuk batas yang tidak boleh dilanggar "
    "dan kasus kesamaan yang hilang.",
    "Ketaksamaan tegas tidak selalu terbawa menjadi ketaksamaan tegas pada limit. Penyimpangan ini menjadi fokus "
    "Subbab C dan D.",
    s(
        "Ketaksamaan yang terbawa ke limit",
        "Pembaca mampu memindahkan ketaksamaan a_n ≤ b_n menjadi perbandingan limit yang sah.",
        ["Sifat a_n ≤ b_n", "Kesimpulan A ≤ B", "Ketaksamaan tidak tegas"],
        "Bila a_n ≤ b_n untuk semua n besar dan kedua barisan konvergen, maka limitnya memenuhi A ≤ B. Tanda sama "
        "dengan tetap dipertahankan; tanda tegas belum tentu bertahan.",
        "Periksa ketaksamaan sukunya, pastikan kedua limit ada, lalu tuliskan kesimpulan dengan tanda tidak tegas.",
        "Contoh: 1 − 1/n < 1 + 1/n memberi limit 1 ≤ 1, bukan 1 < 1. Latihan: tentukan perbandingan limit "
        "2 − 1/n² dan 2 + 1/n.",
        "Pembahasan tidak membuktikan sifat ini; sifat dipakai sebagai akibat kelengkapan Bab 3.",
        "Subbab ini melanjutkan metode apit Bab 5 dan menjadi dasar Subbab B sampai E.",
        "Menuliskan kesimpulan dengan tanda tegas padahal limitnya dapat sama.",
        S1,
    ),
    s(
        "Batas bawah dan batas atas limit",
        "Pembaca mampu memakai batas suku untuk membatasi nilai limit, atau menunjukkan bahwa limitnya tidak mungkin di luar batas.",
        ["Batas dari ketaksamaan suku", "Limit di dalam selang", "Pemakaian untuk menolak nilai"],
        "Bila m ≤ a_n ≤ M untuk semua n besar, maka limit barisan (bila ada) juga berada dalam [m, M]. Sifat ini "
        "dipakai untuk menolak calon limit yang berada di luar batas.",
        "Tentukan batas bawah dan atas suku, periksa calon limitnya, lalu simpulkan apakah calon itu mungkin.",
        "Contoh: barisan 1/n² selalu di antara 0 dan 1 sehingga limitnya tidak mungkin 2. Latihan: tentukan batas yang "
        "sah untuk (n + 3)/(n + 1) dan periksa calon limit 1.",
        "Pembahasan tidak menuntut batas terketat; yang dinilai kesahihan batasnya.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada pemeriksaan nilai limit rekursif di Bab 9 Subbab D.",
        "Menyimpulkan nilai limit dari batas suku tanpa memeriksa keberadaan limitnya.",
        S3,
    ),
    s(
        "Ketaksamaan tegas yang hilang di limit",
        "Pembaca mampu menjelaskan mengapa ketaksamaan tegas dapat menjadi kesamaan setelah diambil limit.",
        ["Contoh a_n < b_n", "Limit sama", "Penjelasan lewat selisih"],
        "Ketaksamaan tegas pada suku tidak menjamin ketegasan pada limit. Selisih b_n − a_n dapat menuju 0 sehingga "
        "kedua limit bertemu di satu nilai.",
        "Hitung selisih kedua barisan, tunjukkan selisih itu menuju 0, lalu simpulkan limitnya sama.",
        "Contoh: 1/n > 0 untuk semua n, tetapi limitnya 0 sehingga ketegasan hilang. Latihan: tunjukkan 1 + 1/n > 1 "
        "tetapi limitnya 1.",
        "Pembahasan tidak masuk ke kasus barisan yang selisihnya tidak menuju nol; kasus itu justru mempertahankan ketegasan.",
        "Subbab ini memperjelas Subbab A dan menjadi bahan kesalahan umum pada Bab 17.",
        "Menyimpulkan limit barisan positif selalu positif karena semua sukunya positif.",
        S4,
    ),
    s(
        "Sifat urutan pada operasi limit",
        "Pembaca mampu memakai sifat urutan bersama aritmetika limit untuk membandingkan dua barisan konvergen.",
        ["Perbandingan selisih", "Perbandingan hasil bagi", "Pemeriksaan tanda"],
        "Bila a_n → A dan b_n → B dengan A < B, maka untuk n besar berlaku a_n < b_n. Sebaliknya a_n ≤ b_n tidak "
        "menjamin A < B. Arah pemakaian sifat ini penting.",
        "Hitung kedua limit, bandingkan nilainya, lalu simpulkan perbandingan suku hanya bila limitnya benar-benar berbeda.",
        "Contoh: a_n = 2 + 1/n dan b_n = 3 − 1/n memberi A = 2 < 3 = B sehingga a_n < b_n untuk n besar. Latihan: "
        "bandingkan c_n = 1 − 1/n dan d_n = 1 + 1/n².",
        "Pembahasan tidak menyebut ambang N secara eksplisit; cukup dinyatakan berlaku untuk n besar.",
        "Subbab ini melanjutkan Subbab A dan C serta menyiapkan pembuktian pada Bab 15 Subbab D.",
        "Menggunakan perbandingan limit untuk menyimpulkan perbandingan yang berlaku untuk semua indeks.",
        S2,
    ),
    s(
        "Nilai mutlak dan limit",
        "Pembaca mampu memakai hubungan limit nilai mutlak dengan limit barisan aslinya.",
        ["Sifat |a_n| → 0", "Arah sebaliknya tidak berlaku", "Pemakaian pada barisan berayun"],
        "Bila |a_n| menuju 0 maka a_n juga menuju 0. Namun bila |a_n| menuju L ≠ 0, barisan aslinya belum tentu "
        "konvergen karena tandanya dapat berayun.",
        "Hitung limit nilai mutlaknya, periksa apakah hasilnya nol, lalu simpulkan hanya pada kasus nol.",
        "Contoh: |(−1)^n/n| = 1/n → 0 sehingga (−1)^n/n → 0. Latihan: jelaskan mengapa |(−1)^n| = 1 tidak memberi "
        "limit bagi (−1)^n.",
        "Pembahasan tidak memakai sifat serupa untuk limit tak hingga; hanya limit berhingga yang dibahas.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada uji deret berganti di Buku 30 Bab 13 serta konvergensi mutlak Bab 14.",
        "Menyimpulkan barisan konvergen dari fakta nilai mutlaknya konvergen ke bilangan bukan nol.",
        S3,
    ),
)

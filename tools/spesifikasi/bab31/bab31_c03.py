# -*- coding: utf-8 -*-
"""bab31_c03.py — Bab 3 Buku 31: Interval Konvergensi dan Perilaku di Titik Ujung."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 interval konvergensi."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, pemeriksaan titik ujung dan contoh interval."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 interval konvergensi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh dua titik ujung yang berbeda perilakunya."

BAB = bab(
    "Interval Konvergensi dan Perilaku di Titik Ujung",
    "Bab ini menuntaskan daerah kekonvergenan deret pangkat dengan memeriksa kedua titik ujung secara terpisah.",
    "Pemeriksaan titik ujung tidak memakai uji rasio atau uji akar karena keduanya memberi L = 1 di sana. Titik ujung "
    "harus diperiksa dengan uji deret bilangan.",
    s(
        "Dari radius ke interval",
        "Pembaca mampu mengubah radius konvergensi menjadi interval kekonvergenan.",
        ["Bentuk |x − a| < R", "Dua titik ujung", "Penulisan selang"],
        "Radius R memberi selang terbuka (a − R, a + R). Interval kekonvergenan adalah selang itu ditambah titik ujung "
        "yang lolos pemeriksaan.",
        "Tulis selang terbuka dari radius, tandai kedua titik ujungnya, lalu periksa keduanya satu per satu.",
        "Contoh: R = 3 dengan pusat a = 1 memberi selang terbuka (−2, 4). Latihan: tulis selang terbuka untuk R = 0,5 "
        "dan a = −1.",
        "Pembahasan tidak memakai notasi selang campuran sebelum pemeriksaan selesai; urutan ini penting.",
        "Subbab ini melanjutkan radius Bab 2 dan menjadi langkah pertama bab ini.",
        "Menuliskan interval tertutup hanya karena deretnya konvergen di dalam radius.",
        S1,
    ),
    s(
        "Pemeriksaan titik ujung kiri",
        "Pembaca mampu memeriksa titik ujung kiri dengan uji deret bilangan yang sesuai.",
        ["Substitusi x = a − R", "Deret bilangan yang muncul", "Uji yang dipakai"],
        "Di titik ujung kiri, deret pangkat berubah menjadi deret bilangan yang sering berbentuk deret p atau deret "
        "berganti tanda. Uji dari Buku 30 dipakai untuk menetapkannya.",
        "Substitusikan x = a − R, sederhanakan suku umumnya, pilih uji yang sesuai, lalu simpulkan.",
        "Contoh: ∑ x^k/k di x = −1 menjadi deret harmonik berganti tanda yang konvergen. Latihan: periksa titik ujung "
        "kiri ∑ x^k/k².",
        "Pembahasan tidak memakai uji rasio di titik ujung; uji itu memberi hasil tidak tegas di sana.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah kedua bab ini.",
        "Menyimpulkan titik ujung ikut konvergen hanya karena deretnya konvergen mutlak di dalam.",
        S2,
    ),
    s(
        "Pemeriksaan titik ujung kanan",
        "Pembaca mampu memeriksa titik ujung kanan dan membandingkan hasilnya dengan ujung kiri.",
        ["Substitusi x = a + R", "Deret positif atau berganti", "Kesimpulan berbeda"],
        "Di titik ujung kanan, deretnya sering menjadi deret positif yang lebih mudah diuji. Kedua titik ujung dapat "
        "memberi kesimpulan berbeda, sehingga pemeriksaannya tidak boleh disamakan.",
        "Substitusikan x = a + R, sederhanakan, pilih uji, lalu simpulkan hasilnya secara terpisah.",
        "Contoh: ∑ x^k/k di x = 1 menjadi deret harmonik yang divergen. Latihan: periksa titik ujung kanan "
        "∑ x^k/k².",
        "Pembahasan tidak memakai uji perbandingan batas di titik ujung bila uji sederhana sudah cukup.",
        "Subbab ini melanjutkan Subbab B dan menegaskan perlunya pemeriksaan terpisah.",
        "Menyamakan hasil kedua titik ujung karena bentuk deretnya tampak serupa.",
        S4,
    ),
    s(
        "Empat bentuk interval yang mungkin",
        "Pembaca mampu mengenali empat bentuk interval kekonvergenan yang dapat muncul.",
        ["Interval terbuka", "Interval tertutup", "Interval setengah terbuka"],
        "Interval kekonvergenan dapat berbentuk terbuka, tertutup, atau setengah terbuka di kiri maupun di kanan. "
        "Keempat bentuk itu menunjukkan pentingnya pemeriksaan titik ujung.",
        "Periksa kedua titik ujung secara terpisah, catat hasilnya, lalu susun notasi selang yang sesuai.",
        "Contoh: ∑ x^k/k memberi interval [−1, 1), sedangkan ∑ x^k/k² memberi [−1, 1]. Latihan: tentukan interval "
        "∑ (x − 2)^k/k.",
        "Pembahasan tidak memakai contoh dengan radius tak hingga pada subbab ini; kasus itu dibahas terpisah.",
        "Subbab ini melanjutkan Subbab B dan C dan menjadi rangkuman bentuk hasil.",
        "Menuliskan interval dengan tanda kurung di kedua ujung sebelum pemeriksaan dilakukan.",
        S3,
    ),
    s(
        "Kesalahan lazim pada pemeriksaan ujung",
        "Pembaca mampu menghindari kekeliruan yang sering muncul saat memeriksa titik ujung.",
        ["Lupa mengganti x", "Tetap memakai uji rasio", "Salah tanda selang"],
        "Kekeliruan tersering adalah memeriksa titik ujung tanpa benar-benar mensubstitusikan x, dan tetap memakai uji "
        "rasio yang hasilnya tidak tegas di ujung.",
        "Substitusikan nilainya, tulis deret bilangan yang muncul, pilih uji bilangan, lalu simpulkan tanpa uji rasio.",
        "Contoh: memeriksa x = 1 pada ∑ x^k/k tanpa substitusi membuat kesimpulan tidak berdasar. Latihan: perbaiki "
        "pemeriksaan ujung pada satu soal pilihan sendiri.",
        "Pembahasan tidak menuntut penulisan ulang seluruh prosedur; cukup perbaikan langkah yang keliru.",
        "Subbab ini menutup Bab 3 dan menjadi peringatan pada Bab 13.",
        "Memakai uji rasio di titik ujung lalu menyimpulkan divergensi.",
        S2,
    ),
)

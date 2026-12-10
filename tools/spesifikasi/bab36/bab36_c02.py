# -*- coding: utf-8 -*-
"""bab36_c02.py — Bab 2 Buku 36: Persamaan Karakteristik: Akar Real dan Akar Berulang."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan karakteristik akar real."
S2 = "Paul's Online Math Notes, *Differential Equations — Real Roots*, akar real tunggal dan akar berulang."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 akar real persamaan karakteristik."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, penyelesaian dengan akar real dan berulang."

BAB = bab(
    "Persamaan Karakteristik: Akar Real dan Akar Berulang",
    "Bab ini menyelesaikan persamaan linear homogen berkoefisien tetap dengan menurunkan persamaan karakteristiknya dan "
    "membaca solusi dari akar-akarnya.",
    "Pembahasan dibatasi pada koefisien tetap dan akar real. Akar kompleks dibahas pada Bab 3.",
    s(
        "Menurunkan persamaan karakteristik",
        "Pembaca mampu menurunkan persamaan karakteristik dari persamaan diferensialnya.",
        ["Substitusi e^{rt}", "Polinomial karakteristik", "Derajat sama dengan orde"],
        "Substitusi y = e^{rt} mengubah persamaan linear berkoefisien tetap menjadi polinomial dalam r. Polinomial itu "
        "berderajat sama dengan orde persamaannya.",
        "Substitusikan e^{rt}, sederhanakan, lalu tulis polinomial karakteristiknya.",
        "Contoh: y'' − 4y' − 12y = 0 memberi r² − 4r − 12 = 0. Latihan: turunkan persamaan karakteristik y'' + 5y' + 6y = 0.",
        "Pembahasan tidak membahas persamaan berkoefisien tidak tetap; koefisien tetap dianggap syarat.",
        "Subbab ini melanjutkan struktur solusi Bab 1 dan menjadi alat utama bab ini.",
        "Menurunkan persamaan karakteristik dari turunan yang salah sehingga derajatnya tidak sesuai.",
        S4,
    ),
    s(
        "Akar real berbeda",
        "Pembaca mampu menyusun solusi umum ketika akar karakteristiknya real dan berbeda.",
        ["Dua akar berbeda", "Dua eksponensial", "Kebebasan linear"],
        "Akar real berbeda r₁ dan r₂ memberi dua solusi e^{r₁t} dan e^{r₂t} yang bebas linear. Solusi umumnya adalah kombinasi "
        "linear keduanya.",
        "Faktorkan polinomialnya, tentukan kedua akar, lalu susun kombinasi eksponensialnya.",
        "Contoh: r² − 4r − 12 = 0 memberi akar −2 dan 6 sehingga y = c₁e^{−2t} + c₂e^{6t}. Latihan: selesaikan y'' + 5y' + 6y = 0.",
        "Pembahasan tidak membahas akar yang sangat berdekatan; kasus itu tetap dianggap berbeda.",
        "Subbab ini melanjutkan Subbab A dan menjadi kasus paling sederhana.",
        "Menukar tanda akar sehingga eksponensialnya salah arah pertumbuhan.",
        S1,
    ),
    s(
        "Akar real berulang",
        "Pembaca mampu menangani akar real berulang dengan faktor tambahan t.",
        ["Akar ganda", "Faktor t", "Solusi kedua"],
        "Bila akar karakteristik berulang, satu solusi eksponensial tidak cukup karena keduanya sama. Solusi kedua diperoleh "
        "dengan mengalikan eksponensial itu dengan t.",
        "Tentukan akar gandanya, tulis solusi pertama, lalu kalikan dengan t untuk solusi kedua.",
        "Contoh: r² + 4r + 4 = 0 memberi akar −2 berulang sehingga y = (c₁ + c₂t)e^{−2t}. Latihan: selesaikan y'' − 6y' + 9y = 0.",
        "Pembahasan tidak menurunkan asal faktor t; faktor itu dipakai sebagai hasil pengurangan orde.",
        "Subbab ini melanjutkan Subbab B dan menjadi kasus khusus penting.",
        "Menuliskan dua solusi yang sama sehingga kombinasinya hanya memberi satu konstanta.",
        S2,
    ),
    s(
        "Membaca perilaku solusi dari tanda akar",
        "Pembaca mampu membaca perilaku jangka panjang solusi dari tanda akar karakteristik.",
        ["Akar negatif", "Akar positif", "Perilaku menuju nol"],
        "Akar negatif memberi suku yang meluruh menuju nol, sedangkan akar positif memberi suku yang tumbuh. Bila salah satu "
        "akar positif, solusinya tumbuh meskipun suku lain meluruh.",
        "Tentukan tanda akar, tafsirkan tiap sukunya, lalu simpulkan perilaku keseluruhan.",
        "Contoh: pada akar −2 dan 6, suku e^{6t} mendominasi sehingga solusinya tumbuh. Latihan: tentukan perilaku untuk akar "
        "−1 dan −5.",
        "Pembahasan tidak membahas akar nol; kasus itu dianggap terpisah.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi tafsiran kualitatif.",
        "Menyimpulkan peluruhan hanya karena satu akar negatif.",
        S3,
    ),
    s(
        "Menerapkan syarat awal pada akar real",
        "Pembaca mampu menerapkan dua syarat awal pada solusi dengan akar real.",
        ["Substitusi t = 0", "Turunan solusi", "Penyelesaian dua persamaan"],
        "Penerapan dua syarat awal menghasilkan dua persamaan linear untuk kedua konstanta. Persamaan itu diselesaikan "
        "bersama-sama, bukan satu per satu.",
        "Substitusikan syarat pertama ke solusi, turunkan untuk syarat kedua, lalu selesaikan kedua persamaannya.",
        "Contoh: y = c₁e^{−2t} + c₂e^{6t} dengan y(0) = 1 dan y'(0) = 0 memberi c₁ = 3/4 dan c₂ = 1/4. Latihan: tentukan "
        "konstanta untuk y(0) = 0 dan y'(0) = 8.",
        "Pembahasan tidak membahas sistem persamaan yang singular; dua syarat dianggap bebas.",
        "Subbab ini menutup Bab 2 dan menyambung ke akar kompleks Bab 3.",
        "Menerapkan syarat kedua pada solusi, bukan pada turunannya.",
        S4,
    ),
)

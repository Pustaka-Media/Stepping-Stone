# -*- coding: utf-8 -*-
"""bab32_c05.py — Bab 5 Buku 32: Deret Binomial untuk Pangkat Rasional."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret binomial."
S2 = "Paul's Online Math Notes, *Calculus II — Binomial Series*, koefisien binomial dan contoh pangkat setengah."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 deret binomial."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh (1 + x)^k untuk k bukan bilangan bulat."

BAB = bab(
    "Deret Binomial untuk Pangkat Rasional",
    "Bab ini memperluas teorema binomial dari pangkat bilangan bulat ke pangkat bilangan real, sehingga fungsi berpangkat "
    "pecahan dan negatif dapat dikembangkan menjadi deret.",
    "Deret binomial hanya berlaku untuk |x| < 1. Pada pangkat bilangan bulat positif, deretnya berhenti dan kembali "
    "menjadi polinomial biasa.",
    s(
        "Koefisien binomial untuk pangkat real",
        "Pembaca mampu menghitung koefisien binomial yang pangkatnya bukan bilangan bulat.",
        ["Definisi koefisien", "Perkalian menurun", "Pembagi faktorial"],
        "Koefisien binomial untuk pangkat k didefinisikan sebagai hasil kali menurun k, k − 1, k − 2, dan seterusnya, "
        "dibagi faktorial indeksnya. Definisi ini berlaku juga untuk k bukan bilangan bulat.",
        "Hitung hasil kali menurunnya, bagi dengan faktorial, lalu sederhanakan tandanya.",
        "Contoh: untuk k = 1/2 diperoleh koefisien kedua (1/2)(−1/2)/2 = −1/8. Latihan: hitung koefisien ketiga untuk "
        "k = 1/3.",
        "Pembahasan tidak memakai notasi kombinatorial formal; definisinya ditulis eksplisit.",
        "Subbab ini melanjutkan deret pangkat pecah Bab 4 dan menjadi inti bab ini.",
        "Menghentikan hasil kali menurun lebih awal sehingga koefisiennya keliru.",
        S2,
    ),
    s(
        "Rumus deret binomial",
        "Pembaca mampu menuliskan deret binomial (1 + x)^k beserta daerah berlakunya.",
        ["Bentuk jumlah koefisien", "Daerah |x| < 1", "Kasus k bilangan bulat"],
        "Deret binomial menyatakan (1 + x)^k = ∑ c(k, n) x^n untuk |x| < 1. Bila k bilangan bulat tak negatif, deretnya "
        "berhenti pada n = k dan menjadi polinomial.",
        "Tulis koefisiennya satu per satu, susun deretnya, lalu tentukan batas daerah dan kasus berhentinya.",
        "Contoh: (1 + x)^{1/2} = 1 + x/2 − x²/8 + x³/16 − ... untuk |x| < 1. Latihan: tulis empat suku pertama "
        "(1 + x)^{1/3}.",
        "Pembahasan tidak membuktikan rumusnya; rumus dipakai sebagai hasil pengembangan Taylor di pusat nol.",
        "Subbab ini melanjutkan Subbab A dan menjadi rumus baku bab ini.",
        "Memakai deret binomial di luar |x| < 1 sehingga hasilnya menyimpang.",
        S1,
    ),
    s(
        "Pangkat negatif dan tanda koefisien",
        "Pembaca mampu menangani deret binomial dengan pangkat negatif dan menentukan pola tandanya.",
        ["Pangkat negatif", "Tanda seluruh koefisien", "Bentuk kebalikan"],
        "Untuk pangkat negatif, seluruh koefisien binomial bertanda sama atau berganti menurut pangkatnya. Bentuk ini "
        "setara dengan deret geometri untuk pangkat −1.",
        "Hitung koefisiennya, periksa tanda yang muncul, lalu tulis deretnya dan bandingkan dengan deret geometri.",
        "Contoh: (1 + x)^{−1} = 1 − x + x² − x³ + ... sesuai deret geometri. Latihan: tulis empat suku pertama "
        "(1 − x)^{−2}.",
        "Pembahasan tidak memakai pangkat negatif yang bukan bilangan bulat pada contoh utama; contoh dipilih sederhana.",
        "Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan konsistensi dengan Buku 31 Bab 7.",
        "Mengabaikan tanda negatif pada hasil kali menurun sehingga koefisiennya salah tanda.",
        S3,
    ),
    s(
        "Batas berlakunya deret binomial",
        "Pembaca mampu menjelaskan mengapa batas |x| < 1 muncul dan bagaimana perilaku di titik ujungnya.",
        ["Radius 1", "Perilaku di x = 1", "Ketergantungan pada k"],
        "Deret binomial memiliki radius 1 karena fungsi (1 + x)^k memiliki titik singular di x = −1. Perilaku di x = 1 "
        "bergantung pada nilai k dan harus diperiksa terpisah.",
        "Tentukan titik singular, tulis radiusnya, lalu periksa titik ujung dengan uji deret bilangan.",
        "Contoh: (1 + x)^{1/2} konvergen di x = 1 tetapi divergen di x = −1. Latihan: periksa titik ujung untuk "
        "k = −1/2.",
        "Pembahasan tidak menyimpulkan titik ujung secara umum untuk semua k; contoh dipilih per kasus.",
        "Subbab ini melanjutkan Subbab B dan menjadi peringatan pada Bab 15.",
        "Menuliskan deret binomial dengan tanda sama dengan tanpa batas |x| < 1.",
        S4,
    ),
    s(
        "Pemakaian binomial untuk aproksimasi akar",
        "Pembaca mampu memakai deret binomial untuk menaksir nilai akar dan pangkat pecahan.",
        ["Penulisan 1 + x", "Beberapa suku pertama", "Perbandingan dengan nilai acuan"],
        "Akar dan pangkat pecahan didekati dengan menulis bilangannya sebagai 1 + x dengan x kecil, lalu memakai beberapa "
        "suku deret binomial.",
        "Tulis bilangan sebagai kelipatan 1 + x, hitung beberapa suku, lalu bandingkan hasilnya dengan nilai acuan.",
        "Contoh: ∜16,8 = 2(1 + 0,05)^{1/4} ≈ 2(1 + 0,0125 − 0,00023 + 0,00001) = 2,02455 sedangkan nilai acuannya 2,02454. Latihan: "
        "taksir ∛8,4 dengan cara yang sama.",
        "Pembahasan tidak menyertakan batas galat; batas galat dibahas pada Bab 7 dan Bab 18.",
        "Subbab ini menutup Bab 5 dan menyambung ke perluasan pada pusat sembarang Bab 6.",
        "Memakai x yang tidak kecil sehingga banyak suku diperlukan dan galat membesar.",
        S2,
    ),
    s(
        "Deret binomial untuk akar pangkat tiga",
        "Pembaca mampu memakai deret binomial berpangkat sepertiga untuk menaksir akar pangkat tiga.",
        ["Pangkat 1/3", "Tiga suku pertama", "Pemilihan titik pusat"],
        "Deret binomial berpangkat sepertiga memakai koefisien 1/3, −1/9, dan 5/81. Deret itu dipakai menaksir akar pangkat "
        "tiga bilangan yang dekat dengan satu.",
        "Tulis bilangan sebagai pangkat tiga dikali (1 + x), terapkan deret binomial, lalu kalikan kembali pangkat tiganya.",
        "Contoh: ∜16,8 ditaksir lewat bentuk 2(1 + 0,05)^{1/4} dan memberi 2,02455. Latihan: taksir ∛1,2 dengan tiga suku.",
        "Pembahasan tidak membahas pemilihan titik pusat selain satu; penggeseran pangkat dilakukan lewat pemfaktoran.",
        "Subbab ini melanjutkan Subbab A sampai D dan melengkapi contoh pangkat pecah.",
        "Lupa mengalikan kembali pangkat tiga di luar kurung sehingga hasilnya jauh terlalu kecil.",
        S1,
    ),
)

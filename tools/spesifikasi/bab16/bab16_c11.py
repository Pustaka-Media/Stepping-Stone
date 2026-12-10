# -*- coding: utf-8 -*-
"""bab16_c11.py — Bab 11 Buku 16: Turunan Peubah pada Sistem dengan Batasan."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Turunan Peubah pada Sistem dengan Batasan",
    "Bab ini membedakan turunan parsial biasa dari laju perubahan menyeluruh pada sistem yang terikat persamaan. Batasan "
    "membuat peubah tidak bebas, sehingga laju total harus memperhitungkan ketergantungan itu.",
    "Tanpa pengali Lagrange dan tanpa optimasi berkendala; kedua alat itu menjadi bahan Buku 18.",
    s(
        "Batasan sebagai pengikat peubah",
        "Pembaca mampu menjelaskan pengaruh batasan terhadap kebebasan peubah, lalu menyebutkan jumlah peubah bebas "
        "sistemnya.",
        [
            "Satu batasan mengurangi satu peubah bebas",
            "Peubah yang dapat dipilih sebagai peubah bebas",
            "Contoh x + y = 10",
        ],
        "Satu persamaan batasan mengurangi satu peubah bebas sistem. Sistem dua peubah dengan satu batasan hanya memiliki "
        "satu peubah bebas.",
        "Pertama hitung jumlah peubahnya, lalu kurangi dengan jumlah batasan, kemudian tentukan peubah bebasnya, misalnya "
        "x + y = 10 menyisakan satu peubah bebas.",
        "Contoh: sistem x + y = 10 dengan dua peubah memiliki satu peubah bebas, sehingga y = 10 − x. Latihan: tentukan "
        "jumlah peubah bebas sistem x + y + z = 6 dengan tiga peubah.",
        "Pembahasan tidak membahas sistem dengan batasan yang saling bergantung; seluruh batasan dianggap saling bebas.",
        "Subbab ini memakai aturan rantai Bab 9 dan sistem persamaan Buku 01 Bab 6.",
        "Menganggap semua peubah tetap bebas meskipun ada batasan, sehingga laju totalnya keliru.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 laju pada sistem "
        "terbatas.",
    ),
    s(
        "Laju total pada sistem satu batasan",
        "Pembaca mampu menghitung laju total fungsi pada sistem satu batasan, lalu membandingkannya dengan turunan parsial "
        "biasa.",
        [
            "Substitusi batasan sebelum penurunan",
            "Perbedaan laju total dari turunan parsial",
            "Contoh f(x, y) = x y dengan x + y = 10",
        ],
        "Laju total fungsi pada sistem terbatas dihitung setelah batasan disubstitusikan. Hasilnya berbeda dari turunan "
        "parsial biasa karena peubah kedua ikut berubah bersama peubah pertama.",
        "Pertama substitusikan batasannya, lalu turunkan terhadap peubah bebas, kemudian bandingkan dengan turunan "
        "parsial, misalnya xy dengan y = 10 − x memberi 10 − 2x.",
        "Contoh: f(x, y) = xy dengan x + y = 10 menjadi 10x − x², sehingga laju totalnya 10 − 2x dan bukan y saja. Latihan: "
        "hitung laju total f(x, y) = x² + y² dengan x + y = 6.",
        "Pembahasan tidak membahas sistem dengan batasan berbentuk kurva lengkung selain contoh sederhana.",
        "Subbab ini memakai Subbab A dan substitusi Bab 4 Buku 15.",
        "Memakai turunan parsial sebagai laju total, sehingga ketergantungan peubah kedua hilang.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 laju total terbatas.",
    ),
    s(
        "Rumus laju total dengan aturan rantai",
        "Pembaca mampu menurunkan rumus laju total pada sistem terbatas dengan aturan rantai, lalu memeriksanya dengan "
        "substitusi.",
        [
            "Suku f_x dan f_y y'(x)",
            "Turunan peubah terikat dari batasan",
            "Contoh f(x, y) = x²y dengan x + y = 10",
        ],
        "Laju total terhadap x sama dengan f_x ditambah f_y dikali turunan y terhadap x. Turunan y itu diperoleh dari "
        "batasan yang menghubungkan kedua peubah.",
        "Pertama turunkan batasannya untuk memperoleh y'(x), lalu susun rumus laju totalnya, kemudian periksa dengan "
        "substitusi, misalnya x + y = 10 memberi y' = −1.",
        "Contoh: f(x, y) = x²y dengan x + y = 10 memberi laju total 2xy − x², yang sama dengan hasil substitusi. Latihan: "
        "hitung laju total f(x, y) = xy² dengan x + y = 6.",
        "Pembahasan tidak membahas sistem dengan lebih dari satu batasan; bentuk itu hanya disebut sebagai perluasan.",
        "Subbab ini memakai Subbab B dan aturan rantai Bab 9.",
        "Melupakan suku f_y y'(x), sehingga laju totalnya sama dengan turunan parsial.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 rumus laju terbatas.",
    ),
    s(
        "Membaca laju total pada model nyata",
        "Pembaca mampu menafsirkan laju total pada model nyata yang terikat batasan, lalu menjelaskan artinya bagi "
        "keputusan.",
        [
            "Batasan anggaran atau bahan sebagai pengikat",
            "Tafsir tanda laju total",
            "Contoh produksi dua barang dengan bahan terbatas",
        ],
        "Pada model nyata, batasan biasanya berupa anggaran, bahan, atau waktu. Laju total menunjukkan perubahan hasil "
        "ketika satu pilihan diubah sambil batasan tetap dipenuhi.",
        "Pertama tafsirkan batasannya, lalu hitung laju totalnya, kemudian baca tandanya, misalnya menambah satu barang "
        "mengurangi barang lain karena bahannya terbatas.",
        "Contoh: hasil P(x, y) = 4x + 3y dengan batasan x + y = 20 memberi laju total 1, sehingga menambah x satu satuan "
        "menaikkan hasil satu satuan. Latihan: hitung laju total P(x, y) = 5x + 2y dengan x + y = 12.",
        "Pembahasan tidak membahas keputusan optimum; penentuan pilihan terbaik menjadi bahan Buku 18.",
        "Subbab ini memakai Subbab B dan C serta model verbal Bab 3.",
        "Menafsirkan laju total sebagai turunan parsial, sehingga pengaruh batasan tidak terlihat.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.7 laju pada model terbatas.",
    ),
    s(
        "Kasus batas: batasan yang tidak dapat disubstitusi",
        "Pembaca mampu menangani batasan yang tidak dapat disubstitusi secara eksplisit, lalu memakai aturan rantai "
        "implisit.",
        [
            "Batasan berbentuk implisit",
            "Turunan peubah terikat dari aturan implisit",
            "Contoh x² + y² = 25",
        ],
        "Batasan yang tidak dapat disubstitusi ditangani dengan menurunkan peubah terikatnya secara implisit. Setelah itu "
        "laju total dihitung dengan rumus aturan rantai.",
        "Pertama turunkan batasannya secara implisit, lalu masukkan hasilnya ke rumus laju total, kemudian sederhanakan, "
        "misalnya x² + y² = 25 memberi y' = −x/y.",
        "Contoh: f(x, y) = x + y dengan batasan x² + y² = 25 memiliki laju total 1 − x/y. Latihan: hitung laju total "
        "f(x, y) = xy dengan batasan x² + y² = 25.",
        "Pembahasan tidak membahas batasan yang tidak terdiferensialkan di beberapa titik; titik itu diperiksa terpisah.",
        "Subbab ini memakai Subbab C dan turunan implisit Bab 10.",
        "Menganggap batasan implisit dapat diabaikan karena tidak dapat disubstitusi.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 batasan implisit.",
    ),
)

# -*- coding: utf-8 -*-
"""bab32_c03.py — Bab 3 Buku 32: Mengembangkan Fungsi Dasar: e pangkat x, sin, dan cos."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret Maclaurin e^x, sin x, cos x."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh pengembangan e^x, sin, dan cos."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 deret Maclaurin fungsi dasar."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, pola koefisien sinus dan kosinus."

BAB = bab(
    "Mengembangkan Fungsi Dasar: e pangkat x, sin, dan cos",
    "Bab ini mengembangkan tiga fungsi dasar yang turunannya berpola sederhana, sehingga deret Maclaurinnnya dapat "
    "ditulis dengan rumus umum.",
    "Rumus yang diperoleh berlaku untuk semua bilangan real, tetapi bukti keberlakuannya ditunda sampai Bab 9. Di sini "
    "deretnya dibangun lewat pola koefisien.",
    s(
        "Deret Maclaurin e pangkat x",
        "Pembaca mampu menuliskan deret Maclaurin e^x dan menyebutkan pola koefisiennya.",
        ["Semua turunan sama", "Koefisien 1/k!", "Berlaku untuk semua x"],
        "Fungsi e^x memiliki semua turunan sama dengan e^x sehingga nilainya di pusat nol selalu 1. Koefisiennya karena "
        "itu 1/k! dan deretnya berlaku untuk semua x.",
        "Hitung turunan di nol, susun koefisiennya, lalu tulis deretnya beserta daerah berlakunya.",
        "Contoh: e^x = 1 + x + x²/2 + x³/6 + ... dan di x = 1 memberi 2,66667 dengan empat suku lalu 2,70833 dengan lima suku. Latihan: hitung dengan "
        "enam suku.",
        "Pembahasan tidak membuktikan berlakunya untuk semua x; hal itu dibahas pada Bab 9 Subbab C.",
        "Subbab ini melanjutkan rumus Maclaurin Bab 2 dan menjadi sumber deret bagi subbab berikutnya.",
        "Menganggap deretnya hanya berlaku di sekitar nol karena pangkatnya kecil.",
        S2,
    ),
    s(
        "Deret Maclaurin sin dan cos",
        "Pembaca mampu menuliskan deret Maclaurin sinus dan kosinus beserta pola tandanya.",
        ["Pola empat turunan", "Pangkat ganjil untuk sin", "Pangkat genap untuk cos"],
        "Turunan sinus dan kosinus berulang dengan pola empat langkah, sehingga hanya pangkat ganjil atau genap yang "
        "muncul. Tandanya berganti setiap dua suku.",
        "Hitung empat turunan pertama di nol, kenali pola yang muncul, lalu tulis deretnya dengan rumus umum.",
        "Contoh: sin x = x − x³/6 + x⁵/120 − ... dan cos x = 1 − x²/2 + x⁴/24 − ... . Latihan: hitung sin(0,5) dengan "
        "tiga suku.",
        "Pembahasan tidak memakai satuan derajat; seluruh perhitungan memakai satuan radian.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh pola tanda pada latihan Bab 13.",
        "Menghitung sinus dalam derajat lalu memakai rumus yang berlaku untuk radian.",
        S4,
    ),
    s(
        "Turunan deret sinus dan kosinus saling bertukar",
        "Pembaca mampu menunjukkan bahwa turunan deret sinus menghasilkan deret kosinus dan sebaliknya.",
        ["Turunan suku demi suku", "Pertukaran sin dan cos", "Pemeriksaan konsistensi"],
        "Menurunkan deret sinus suku demi suku menghasilkan deret kosinus, dan menurunkan deret kosinus menghasilkan "
        "min deret sinus. Hasil ini konsisten dengan sifat turunan kedua fungsi itu.",
        "Turunkan deretnya suku demi suku, susun ulang indeksnya, lalu bandingkan dengan deret pasangannya.",
        "Contoh: turunan dari x − x³/6 + x⁵/120 adalah 1 − x²/2 + x⁴/24 yang tepat deret kosinus. Latihan: turunkan "
        "deret kosinus dan bandingkan dengan min deret sinus.",
        "Pembahasan tidak mengulang bukti keabsahan penukaran turunan; sifat itu dipakai dari Buku 31 Bab 6.",
        "Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan mandiri yang murah.",
        "Menurunkan deret tanpa menyesuaikan indeks sehingga sukunya bergeser.",
        S1,
    ),
    s(
        "Menggabungkan deret dasar",
        "Pembaca mampu membentuk deret fungsi baru dari kombinasi deret dasar.",
        ["Penjumlahan deret", "Perkalian konstanta", "Substitusi sederhana"],
        "Kombinasi linear deret dasar memberi deret fungsi baru tanpa perlu menghitung turunan ulang. Substitusi sederhana "
        "seperti −x juga dapat dipakai.",
        "Tulis deret dasar yang terlibat, gabungkan suku demi suku, lalu periksa dua suku pertamanya.",
        "Contoh: cosh x = (e^x + e^{−x})/2 memberi 1 + x²/2 + x⁴/24 + ... . Latihan: tentukan deret untuk "
        "(e^x − e^{−x})/2.",
        "Pembahasan tidak membahas perkalian dua deret dasar; kasus itu memakai Bab 12.",
        "Subbab ini melanjutkan Subbab A dan B dan menjadi bekal deret komposisi Bab 12.",
        "Menjumlahkan deret dengan pusat berbeda tanpa menyamakan pusatnya.",
        S3,
    ),
    s(
        "Nilai pendekatan dari deret dasar",
        "Pembaca mampu menghitung nilai pendekatan fungsi dasar dengan beberapa suku dan membandingkannya dengan nilai acuan.",
        ["Substitusi nilai kecil", "Jumlah beberapa suku", "Perbandingan dengan nilai acuan"],
        "Nilai pendekatan diperoleh dengan mensubstitusikan bilangan kecil ke deret dan menjumlahkan beberapa suku. "
        "Makin dekat nilai x ke nol, makin sedikit suku yang diperlukan.",
        "Substitusikan nilai x, jumlahkan suku-sukunya, lalu bandingkan hasilnya dengan nilai acuan yang diketahui.",
        "Contoh: sin(0,5) dengan tiga suku memberi 0,479427 sedangkan nilai acuannya 0,479426. Latihan: hitung cos(0,5) "
        "dengan tiga suku.",
        "Pembahasan tidak menyertakan batas galat; batas galat dibahas pada Bab 7 dan Bab 18.",
        "Subbab ini menutup Bab 3 dan menyambung ke deret logaritma serta pangkat pecah Bab 4.",
        "Memakai nilai x yang jauh dari pusat sehingga banyak suku diperlukan.",
        S2,
    ),
)

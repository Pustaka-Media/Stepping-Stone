# -*- coding: utf-8 -*-
"""bab24_c16.py — Bab 16 Buku 24: Pendahuluan Energi Potensial."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 menuju potensial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 pengantar potensial."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Potential Functions Preview*."

BAB = bab(
    "Pendahuluan Energi Potensial dan Delegasi ke Buku 25",
    "Bab ini menyinggung potensi skalar sebagai jalan pintas menghitung kerja, dirampungkan di Buku 25.",
    "Tanpa prosedur pencarian fungsi potensial; prosedurnya menjadi isi Buku 25 Bab 4.",
    s(
        "Gagasan jalan pintas melalui energi",
        "Pembaca mampu menjelaskan gagasan potensial, lalu memakainya pada kerja pegas.",
        ["Energi potensial sebagai cadangan kerja", "Kerja sebagai selisih potensial", "Contoh pegas"],
        "Bila kerja hanya bergantung pada posisi awal dan akhir, kerja itu dapat ditulis sebagai selisih sebuah fungsi skalar. "
        "Fungsi itu disebut potensial dan memangkas perhitungan integral garis.",
        "Pertama periksa ketergantungan kerja pada ujungnya, lalu cari fungsi yang selisihnya memberi kerja, kemudian pakai fungsi "
        "itu, misalnya pegas.",
        "Contoh: kerja pegas k = 2 dari 0 ke 3 sama dengan selisih potensial −9, yaitu 0 − 9. Latihan: hitung kerja pegas k = 4 dari "
        "0 ke 2 lewat selisih potensial.",
        "Pembahasan tidak membahas pencarian fungsi potensial; caranya ada pada Buku 25 Bab 4.",
        "Subbab ini memakai kerja Bab 2 dan kerja pegas Bab 6.",
        "Menukar posisi awal dan akhir pada selisih potensial sehingga tandanya terbalik.",
        S1,
    ),
    s(
        "Syarat agar jalan pintas berlaku",
        "Pembaca mampu memeriksa syarat, lalu memutuskan pemakaian potensial.",
        ["Bebas lintasan sebagai syarat", "Uji dua lintasan sebagai pemeriksaan awal", "Contoh medan pegas dan medan putar"],
        "Jalan pintas potensial hanya berlaku pada medan yang bebas lintasan. Uji dua lintasan atau uji turunan silang menjadi "
        "pemeriksaan awal sebelum fungsi potensial dicari.",
        "Pertama periksa bebas lintasan, lalu tentukan apakah potensial ada, kemudian pakai jalan pintasnya, misalnya medan pegas "
        "dan medan putar.",
        "Contoh: medan pegas memenuhi syarat sehingga potensialnya ada, sedangkan medan ⟨−y, x⟩ tidak. Latihan: periksa medan "
        "⟨2x, 3y⟩.",
        "Pembahasan tidak membahas daerah berlubang sebagai penghalang; bentuk itu ada pada Buku 25 Bab 5.",
        "Subbab ini memakai Subbab A dan bebas lintasan Bab 5.",
        "Memakai potensial pada medan nonkonservatif sehingga hasilnya tidak konsisten.",
        S2,
    ),
    s(
        "Membaca hasil jalan pintas dari grafik",
        "Pembaca mampu membaca selisih potensial, lalu menjelaskan arah penurunan energi.",
        ["Puncak dan lembah potensial", "Arah penurunan sebagai arah kerja medan", "Contoh kurva potensial"],
        "Pada grafik potensial, medan bekerja ke arah penurunan potensial. Arah itu menjelaskan tanda kerja tanpa menghitung "
        "integral garis.",
        "Pertama baca bentuk grafiknya, lalu tentukan arah penurunannya, kemudian tafsirkan kerja medannya, misalnya kurva "
        "potensial.",
        "Contoh: potensial U = x² menurun ke arah x negatif pada x > 0 sehingga medannya berarah negatif. Latihan: tentukan arah "
        "medan untuk U = −x² di x > 0.",
        "Pembahasan tidak membahas grafik potensial dua peubah; contoh memakai satu peubah.",
        "Subbab ini memakai Subbab A dan grafik fungsi Buku 07 Bab 3.",
        "Menganggap medan bekerja ke arah kenaikan potensial.",
        S3,
    ),
    s(
        "Delegasi perhitungan ke Buku 25",
        "Pembaca mampu menentukan kapan perhitungan dialihkan, lalu menyebutkan bagian yang dipakai.",
        ["Pencarian potensial di Buku 25", "Penggunaan potensial untuk kerja", "Contoh soal kerja berliku"],
        "Soal kerja pada medan bebas lintasan sebaiknya dialihkan ke prosedur potensial Buku 25. Pengalihan itu menghemat "
        "perhitungan pada lintasan berliku.",
        "Pertama periksa sifat medannya, lalu tentukan perlunya pengalihan, kemudian pakai prosedur Buku 25, misalnya soal kerja "
        "berliku.",
        "Contoh: kerja medan ⟨2x, 2y⟩ pada lintasan berliku dari (0, 0) ke (1, 2) selesai dengan potensial x² + y² dan memberi 5. "
        "Latihan: hitung kerja medan ⟨3x², 3y²⟩ pada lintasan serupa.",
        "Pembahasan tidak mengulang prosedur potensial; prosedurnya sepenuhnya ada pada Buku 25.",
        "Subbab ini memakai Subbab A sampai C dan bebas lintasan Bab 12.",
        "Mengalihkan soal medan nonkonservatif ke prosedur potensial yang tidak berlaku.",
        S1,
    ),
    s(
        "Kasus batas: potensial yang tidak tunggal",
        "Pembaca mampu menjelaskan ketidaktunggalan, lalu memakai selisih potensial sebagai hasil akhir.",
        ["Penambahan tetapan pada potensial", "Selisih yang tidak terpengaruh tetapan", "Contoh U = x² + C"],
        "Fungsi potensial hanya tertentu sampai sebuah tetapan. Karena kerja dihitung dari selisihnya, tetapan itu tidak memengaruhi "
        "hasil.",
        "Pertama tambahkan tetapan pada potensial, lalu hitung selisihnya, kemudian periksa hasilnya tetap, misalnya U = x² + C.",
        "Contoh: potensial x² + 5 dan x² − 3 memberi kerja yang sama antara x = 1 dan x = 2, yaitu 3. Latihan: periksa untuk "
        "potensial −x² + C.",
        "Pembahasan tidak membahas pemilihan tetapan berdasarkan acuan energi; pemilihan itu bebas.",
        "Subbab ini memakai Subbab A sampai D dan menutup pendahuluan potensial.",
        "Menganggap tetapan potensial mengubah hasil kerja.",
        S2,
    ),
)

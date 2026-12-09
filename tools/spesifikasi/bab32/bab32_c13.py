# -*- coding: utf-8 -*-
"""bab32_c13.py — Bab 13 Buku 32: Latihan Pengembangan Deret Taylor."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 soal latihan pengembangan deret."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, himpunan latihan pengembangan deret."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 soal latihan deret Taylor."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Taylor Series*, soal pengembangan bertingkat."

BAB = bab(
    "Latihan Pengembangan Deret Taylor",
    "Bab ini menghimpun latihan pengembangan deret dengan berbagai pusat dan bentuk fungsi, disertai pemeriksaan "
    "koefisien dan daerah berlaku.",
    "Setiap jawaban menuntut tiga unsur: deretnya, pusatnya, dan daerah berlakunya. Jawaban yang hanya menuliskan "
    "beberapa suku tanpa daerah dianggap belum lengkap.",
    s(
        "Latihan fungsi elementer di pusat nol",
        "Pembaca mampu mengembangkan fungsi elementer di pusat nol dengan pola koefisien yang benar.",
        ["Pola turunan", "Tanda berganti", "Penggunaan deret baku"],
        "Fungsi elementer di pusat nol paling cepat dikembangkan lewat deret baku atau substitusi sederhana. Pola turunan "
        "dipakai untuk memeriksa hasilnya.",
        "Pilih deret baku atau substitusi, tulis beberapa suku, lalu periksa polanya dengan turunan di nol.",
        "Contoh: e^{−x} = 1 − x + x²/2 − x³/6 + ... . Latihan: kembangkan cos(3x) sampai tiga suku.",
        "Pembahasan tidak menuntut penulisan rumus umum; empat suku pertama dianggap cukup.",
        "Subbab ini merangkum Bab 3 dan Bab 12 dalam bentuk soal.",
        "Lupa menyesuaikan pangkat saat melakukan substitusi berskala.",
        S2,
    ),
    s(
        "Latihan pusat bukan nol",
        "Pembaca mampu mengembangkan fungsi di pusat selain nol beserta daerah berlakunya.",
        ["Evaluasi turunan di pusat", "Bentuk (x − a)^k", "Selang bergeser"],
        "Pada pusat bukan nol, turunan dievaluasi di titik itu dan pangkatnya berbentuk (x − a). Daerah berlakunya ikut "
        "bergeser sesuai jarak ke titik singular.",
        "Hitung turunan di pusat, susun koefisiennya, tulis deret dengan (x − a), lalu tentukan selangnya.",
        "Contoh: √x di pusat 4 memberi 2 + (x − 4)/4 − (x − 4)²/64 + ... untuk 0 < x < 8. Latihan: kembangkan ln x di "
        "pusat 1 sampai tiga suku.",
        "Pembahasan tidak menuntut pemeriksaan ujung selang pada setiap latihan.",
        "Subbab ini merangkum Bab 6 dalam bentuk soal.",
        "Menuliskan pangkat x^k padahal pusatnya bukan nol.",
        S1,
    ),
    s(
        "Latihan deret binomial dan pangkat pecahan",
        "Pembaca mampu mengembangkan fungsi berpangkat pecahan lewat deret binomial.",
        ["Koefisien binomial", "Syarat |x| < 1", "Beberapa suku pertama"],
        "Fungsi berpangkat pecahan dikembangkan dengan deret binomial setelah ditulis dalam bentuk (1 + u)^k dengan u "
        "kecil. Daerah berlakunya mengikuti |u| < 1.",
        "Tulis bentuk bakunya, tentukan k dan u, susun koefisiennya, lalu tulis daerah berlakunya.",
        "Contoh: 1/√(1 + x) = 1 − x/2 + 3x²/8 − ... untuk |x| < 1. Latihan: kembangkan ∛(1 + x) sampai tiga suku.",
        "Pembahasan tidak menuntut penurunan rumus koefisien umum; beberapa suku pertama dianggap cukup.",
        "Subbab ini merangkum Bab 5 dalam bentuk soal.",
        "Memakai deret binomial tanpa menuliskan syarat |u| < 1.",
        S3,
    ),
    s(
        "Latihan memeriksa hasil dengan turunan",
        "Pembaca mampu memeriksa deret hasil pengembangan dengan membandingkan koefisien turunannya.",
        ["Turunan di pusat", "Perbandingan koefisien", "Perbaikan hasil"],
        "Setiap deret hasil pengembangan dapat diperiksa dengan menghitung turunan fungsi di pusat dan membandingkannya "
        "dengan koefisien yang diperoleh. Cara ini menangkap kekeliruan tanda dan faktorial.",
        "Hitung dua turunan di pusat, bandingkan dengan koefisien deret, lalu perbaiki bila ada ketidaksesuaian.",
        "Contoh: koefisien x² pada deret √(1 + x) harus −1/8 sesuai f''(0) = −1/4. Latihan: periksa koefisien x³ pada "
        "deret yang sama.",
        "Pembahasan tidak menuntut pemeriksaan seluruh koefisien; dua koefisien pertama dianggap cukup.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi kebiasaan baik pada latihan.",
        "Memeriksa koefisien tanpa membagi turunan dengan faktorialnya.",
        S4,
    ),
    s(
        "Latihan menuliskan jawaban lengkap",
        "Pembaca mampu menuliskan jawaban pengembangan dengan tiga unsur lengkap.",
        ["Deret", "Pusat", "Daerah berlaku"],
        "Jawaban lengkap memuat deret, pusat pengembangannya, dan daerah berlakunya. Ketiga unsur itu memungkinkan "
        "pembaca lain memakai hasilnya dengan aman.",
        "Tulis deretnya, sebut pusatnya, tentukan daerahnya, lalu periksa kembali koefisien pertamanya.",
        "Contoh: 'ln x = ∑ (−1)^{k+1}(x − 1)^k/k di pusat 1 untuk 0 < x ≤ 2'. Latihan: tulis jawaban lengkap untuk "
        "e^{2x}.",
        "Pembahasan tidak mengatur urutan penulisan; kelengkapan unsurnya yang dinilai.",
        "Subbab ini menutup Bab 13 dan menyambung ke latihan galat Bab 14.",
        "Menuliskan deret tanpa menyebut pusat sehingga bentuk pangkatnya tidak dapat diperiksa.",
        S2,
    ),
)

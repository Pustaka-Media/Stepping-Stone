# -*- coding: utf-8 -*-
"""bab25_c02.py — Bab 2 Buku 25: Medan sebagai Gradien Fungsi Skalar."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 gradien potensial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 fungsi potensial."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Gradient Fields*."

BAB = bab(
    "Menulis Medan sebagai Gradien Fungsi Skalar",
    "Bab ini memperkenalkan bentuk F = ∇φ dan makna eksistensi fungsi potensial.",
    "Tanpa prosedur pencarian potensial; langkahnya ada pada Bab 6.",
    s(
        "Bentuk F = ∇φ",
        "Pembaca mampu memeriksa bentuk gradien, lalu mencocokkan medan dengan potensialnya.",
        ["Definisi medan gradien", "Komponen sebagai turunan potensial", "Contoh φ = x² + y²"],
        "Medan disebut medan gradien bila komponennya merupakan turunan parsial sebuah fungsi skalar. Fungsi skalar itu disebut "
        "potensial dan ditulis F = ∇φ.",
        "Pertama hitung gradien kandidat potensialnya, lalu bandingkan dengan medan, kemudian simpulkan kecocokannya, misalnya "
        "φ = x² + y².",
        "Contoh: potensial φ = x² + y² memberi medan ⟨2x, 2y⟩. Latihan: periksa apakah φ = x y memberi medan ⟨y, x⟩.",
        "Pembahasan tidak membahas potensial vektor; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai gradien Buku 22 Bab 12 dan Subbab A Bab 1.",
        "Menganggap setiap medan memiliki potensial tanpa memeriksa komponennya.",
        S1,
    ),
    s(
        "Kesetaraan medan konservatif dan medan gradien",
        "Pembaca mampu menjelaskan kesetaraan, lalu memakainya untuk memilih cara hitung.",
        ["Medan konservatif memiliki potensial", "Kerja melalui selisih potensial", "Contoh pegas"],
        "Medan konservatif selalu dapat ditulis sebagai gradien potensial, dan sebaliknya. Kesetaraan itu memungkinkan kerja dihitung "
        "cukup dari selisih nilai potensial di kedua ujung.",
        "Pertama pastikan medannya konservatif, lalu tentukan potensialnya, kemudian hitung selisihnya, misalnya pegas.",
        "Contoh: medan pegas ⟨−k x, 0⟩ memiliki potensial −k x²/2 sehingga kerja bergantung selisih kuadrat simpangan. Latihan: "
        "tentukan potensial medan ⟨0, −k y⟩.",
        "Pembahasan tidak membuktikan kesetaraan itu; buktinya ada pada Bab 4 dan Bab 5.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 1.",
        "Memakai selisih potensial pada medan yang tidak konservatif.",
        S2,
    ),
    s(
        "Membaca medan gradien dari peta kontur",
        "Pembaca mampu membaca peta kontur, lalu menyimpulkan arah medan gradiennya.",
        ["Gradien tegak lurus kontur", "Arah ke kenaikan tercepat", "Contoh peta kontur sederhana"],
        "Pada peta kontur potensial, medan gradien tegak lurus garis kontur dan berarah ke kenaikan potensial tercepat. Arah itu "
        "dipakai memeriksa hasil hitung komponennya.",
        "Pertama gambar konturnya, lalu tentukan arah tegak lurusnya, kemudian cocokkan dengan komponen medannya, misalnya peta "
        "kontur sederhana.",
        "Contoh: potensial φ = x + y memiliki kontur berupa garis miring sehingga medannya ⟨1, 1⟩ tegak lurus kontur itu. Latihan: "
        "tentukan arah medan untuk φ = x − y.",
        "Pembahasan tidak membahas kontur potensial tiga peubah; contoh dibatasi bidang.",
        "Subbab ini memakai Subbab A dan kontur Buku 22 Bab 12.",
        "Menggambar medan sejajar kontur, padahal arahnya tegak lurus.",
        S3,
    ),
    s(
        "Medan gradien yang komponennya saling terkait",
        "Pembaca mampu memeriksa keterkaitan komponen, lalu menjelaskan akibatnya pada potensial.",
        ["Keterkaitan turunan silang", "Komponen yang tidak bebas", "Contoh medan ⟨y, x⟩ dan ⟨y, −x⟩"],
        "Pada medan gradien, komponen-komponennya tidak bebas karena berasal dari satu fungsi. Keterkaitan itu terlihat pada "
        "kesamaan turunan silang yang diuji pada Bab 3.",
        "Pertama hitung turunan silangnya, lalu bandingkan, kemudian simpulkan keterkaitan komponennya, misalnya ⟨y, x⟩ dan "
        "⟨y, −x⟩.",
        "Contoh: medan ⟨y, x⟩ memiliki turunan silang sama sehingga berasal dari potensial x y, sedangkan ⟨y, −x⟩ tidak. Latihan: "
        "periksa medan ⟨2x y, x²⟩.",
        "Pembahasan tidak membahas bukti keterkaitan itu; ujinya ada pada Bab 3.",
        "Subbab ini memakai Subbab A dan turunan parsial Buku 23 Bab 1.",
        "Menganggap komponen medan gradien dapat dipilih sembarang.",
        S1,
    ),
    s(
        "Kasus batas: potensial yang tidak dapat ditulis dalam bentuk dasar",
        "Pembaca mampu mengenali bentuk sulit, lalu memakai bentuk lain yang setara.",
        ["Potensial berbentuk logaritma", "Bentuk setara melalui kuadrat", "Contoh φ = ln r"],
        "Sebagian medan gradien memiliki potensial berbentuk logaritma atau akar sehingga penulisannya perlu disesuaikan. Bentuk "
        "setara seperti kuadrat jarak sering dipakai agar turunannya lebih sederhana.",
        "Pertama coba bentuk sederhana, lalu sesuaikan dengan komponen medan, kemudian periksa turunannya, misalnya φ = ln r.",
        "Contoh: potensial ½ln(x² + y²) memberi medan ⟨x, y⟩/(x² + y²). Latihan: periksa gradien potensial √(x² + y²).",
        "Pembahasan tidak membahas potensial bersingularitas di titik asal; bentuk itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk gradien.",
        "Menolak potensial berbentuk logaritma karena tidak berbentuk polinomial.",
        S2,
    ),
)

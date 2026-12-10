# -*- coding: utf-8 -*-
"""bab16_c10.py — Bab 10 Buku 16: Turunan Parsial Melalui Persamaan Implisit."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Turunan Parsial Melalui Persamaan Implisit",
    "Bab ini memperoleh turunan parsial dari persamaan F(x, y, z) = 0 tanpa memisahkan peubah utamanya. Rumusnya "
    "memakai turunan parsial F terhadap peubah yang dicari dan terhadap peubah yang menjadi pembagi.",
    "Tanpa pembahasan teorema fungsi implisit secara formal dan tanpa gradien; syarat keberadaan fungsi implisit hanya "
    "disebut sebagai syarat penyebut tak nol.",
    s(
        "Bentuk implisit dan peubah yang dipilih",
        "Pembaca mampu mengenali persamaan implisit, lalu menentukan peubah mana yang akan dinyatakan sebagai fungsi.",
        [
            "Bentuk F(x, y) = 0 dan F(x, y, z) = 0",
            "Pemilihan peubah terikat",
            "Contoh x² + y² = 25",
        ],
        "Persamaan implisit menyatakan hubungan antarbeubah tanpa memisahkan salah satunya. Peubah yang dipilih sebagai "
        "fungsi disebut peubah terikat, sedangkan sisanya menjadi peubah bebas.",
        "Pertama tulis persamaannya dalam bentuk F = 0, lalu pilih peubah terikatnya, kemudian tentukan peubah bebasnya, "
        "misalnya x² + y² − 25 = 0 dengan y sebagai peubah terikat.",
        "Contoh: x² + y² = 25 dapat ditulis F(x, y) = x² + y² − 25 dengan y sebagai fungsi x. Latihan: tuliskan x² + xy = 4 "
        "dalam bentuk F = 0 dengan y sebagai peubah terikat.",
        "Pembahasan tidak membahas persamaan yang tidak mendefinisikan fungsi di sekitar titik tertentu; syaratnya "
        "disebut pada Subbab E.",
        "Subbab ini memakai turunan parsial Bab 3 dan bentuk implisit Buku 01 Bab 15.",
        "Memilih dua peubah terikat sekaligus, sehingga persamaannya tidak dapat diturunkan terhadap satu peubah saja.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 turunan implisit.",
    ),
    s(
        "Rumus turunan implisit dy/dx",
        "Pembaca mampu menghitung dy/dx dengan rumus turunan implisit, lalu memeriksanya dengan penurunan langsung.",
        [
            "Rumus dy/dx = −F_x/F_y",
            "Syarat penyebut tak nol",
            "Contoh lingkaran x² + y² = 25",
        ],
        "Turunan implisit dy/dx sama dengan −F_x dibagi F_y. Penyebutnya harus tak nol agar turunannya terdefinisi pada "
        "titik itu.",
        "Pertama susun F, lalu hitung F_x dan F_y, kemudian bagi dan beri tanda negatif, misalnya lingkaran memberi "
        "−x/y.",
        "Contoh: pada x² + y² = 25 berlaku dy/dx = −x/y, sehingga di titik (3, 4) nilainya −3/4. Latihan: hitung dy/dx "
        "dari x² + xy = 4 di titik (2, 0).",
        "Pembahasan tidak memakai diferensial total untuk menurunkan rumus; rumus diturunkan sekali dan dipakai berulang.",
        "Subbab ini memakai Subbab A dan aturan hasil bagi Bab 3.",
        "Lupa memberi tanda negatif pada hasil bagi, sehingga kemiringannya terbalik.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 turunan implisit dua peubah.",
    ),
    s(
        "Turunan implisit pada tiga peubah",
        "Pembaca mampu menghitung ∂z/∂x dari persamaan tiga peubah, lalu memeriksanya dengan satu titik.",
        [
            "Rumus ∂z/∂x = −F_x/F_z",
            "Peubah ketiga dianggap tetap",
            "Contoh x² + y² + z² = 9",
        ],
        "Pada persamaan tiga peubah, ∂z/∂x sama dengan −F_x dibagi F_z. Peubah y dianggap tetap selama penurunan itu.",
        "Pertama susun F, lalu hitung F_x dan F_z, kemudian bagi dengan tanda negatif, misalnya bola memberi −x/z.",
        "Contoh: pada x² + y² + z² = 9 berlaku ∂z/∂x = −x/z, sehingga di titik (1, 2, 2) nilainya −1/2. Latihan: hitung "
        "∂z/∂y di titik yang sama.",
        "Pembahasan tidak membahas permukaan yang tidak dapat dinyatakan sebagai z = f(x, y); bentuk itu dibaca dengan "
        "turunan implisit terhadap peubah lain.",
        "Subbab ini memakai Subbab B dan persamaan bola Bab 2 Buku 15.",
        "Membagi dengan turunan terhadap peubah yang salah, sehingga hasilnya bukan ∂z/∂x.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 implisit tiga peubah.",
    ),
    s(
        "Pemeriksaan hasil implisit dengan penurunan langsung",
        "Pembaca mampu memeriksa hasil turunan implisit dengan memisahkan peubah terlebih dahulu, lalu membandingkan "
        "kedua hasilnya.",
        [
            "Pemisahan peubah bila mungkin",
            "Perbandingan dengan hasil implisit",
            "Contoh x² + y² = 25 dengan y = √(25 − x²)",
        ],
        "Bila peubah terikatnya dapat dipisahkan, hasil turunan implisit dapat diperiksa dengan menurunkan bentuk "
        "eksplisitnya. Kedua hasil harus sama pada titik yang sama.",
        "Pertama pisahkan peubahnya, lalu turunkan bentuk eksplisit, kemudian bandingkan dengan hasil implisit, misalnya "
        "y = √(25 − x²) memberi −x/y.",
        "Contoh: pada x² + y² = 25, bentuk eksplisit y = √(25 − x²) memberi turunan −x/y yang sama dengan hasil implisit. "
        "Latihan: periksa dy/dx dari x² + xy = 4 dengan pemisahan y.",
        "Pembahasan tidak membahas pemeriksaan pada titik yang tidak dapat dipisahkan; titik itu diperiksa dengan rumus "
        "implisit saja.",
        "Subbab ini memakai Subbab B dan aturan rantai Bab 9.",
        "Memilih cabang eksplisit yang salah, sehingga tanda hasilnya berbeda dari hasil implisit.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 pemeriksaan turunan implisit.",
    ),
    s(
        "Kasus batas: penyebut nol pada turunan implisit",
        "Pembaca mampu menentukan titik tempat turunan implisit tidak terdefinisi, lalu menjelaskan arti geometrinya.",
        [
            "Penyebut nol sebagai tanda garis singgung tegak",
            "Titik tempat peubah terikat tidak dapat dipisahkan",
            "Contoh lingkaran di titik (5, 0)",
        ],
        "Turunan implisit tidak terdefinisi saat penyebutnya nol. Pada kurva, keadaan itu umumnya menandakan garis "
        "singgung tegak di titik tersebut.",
        "Pertama cari titik yang membuat penyebutnya nol, lalu periksa letaknya pada kurva, kemudian tafsirkan arah garis "
        "singgungnya, misalnya lingkaran x² + y² = 25 memberi titik (5, 0).",
        "Contoh: pada x² + y² = 25 turunan implisitnya tidak terdefinisi di (5, 0) dan (−5, 0) karena penyebutnya nol. "
        "Latihan: tentukan titik bermasalah pada x² + 4y² = 16.",
        "Pembahasan tidak membahas lengkungan dan garis normal; keduanya menjadi bahan Buku 22.",
        "Subbab ini memakai Subbab B dan menutup rangkaian turunan implisit.",
        "Menyimpulkan kurva tidak memiliki garis singgung di titik itu, padahal garis singgungnya tegak.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.5 penyebut nol implisit.",
    ),
)

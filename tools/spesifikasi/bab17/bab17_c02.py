# -*- coding: utf-8 -*-
"""bab17_c02.py — Bab 2 Buku 17: Gradien sebagai Arah Kenaikan Tercepat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 arah kenaikan tercepat."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 arah gradien."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 arah tercepat."

BAB = bab(
    "Gradien sebagai Arah Kenaikan Tercepat",
    "Bab ini menunjukkan bahwa gradien menunjuk arah peningkatan nilai fungsi paling curam. Arah maksimum dinyatakan "
    "sebagai gradien dibagi normanya, dan pernyataan itu hanya berlaku bila gradiennya tidak nol.",
    "Tanpa pembahasan kurva ketinggian yang tegak lurus gradien secara formal; sifat tegak lurus hanya dipakai sebagai "
    "pemeriksa gambar.",
    s(
        "Arah gradien dan arah kenaikan",
        "Pembaca mampu menentukan arah kenaikan tercepat dari gradien, lalu menyatakannya sebagai vektor satuan.",
        [
            "Gradien sebagai arah kenaikan tercepat",
            "Vektor satuan gradien sebagai arah tanpa panjang",
            "Contoh ∇f = (3, 4) memberi arah (0,6; 0,8)",
        ],
        "Arah kenaikan tercepat di satu titik adalah arah gradien di titik itu. Karena yang dibutuhkan hanya arah, "
        "gradien dibagi normanya agar panjangnya satu.",
        "Pertama hitung gradiennya, lalu bagi dengan normanya, kemudian tuliskan vektor satuannya, misalnya (3, 4) menjadi "
        "(0,6; 0,8).",
        "Contoh: ∇f = (3, 4) memberi arah kenaikan tercepat (0,6; 0,8) dan besar laju kenaikan 5. Latihan: tentukan arah "
        "kenaikan tercepat bila ∇f = (6, 8).",
        "Pembahasan tidak membahas arah pada titik dengan gradien nol; titik itu dibahas pada Subbab E.",
        "Subbab ini memakai gradien Bab 1 dan vektor satuan Bab 1 Subbab B.",
        "Memakai gradien tanpa dinormalkan sebagai arah, sehingga panjangnya ikut terbawa.",
        S1,
    ),
    s(
        "Besar laju kenaikan tercepat",
        "Pembaca mampu menghitung besar laju kenaikan tercepat, lalu membandingkannya dengan laju pada arah sumbu.",
        [
            "Norma gradien sebagai laju terbesar",
            "Perbandingan dengan laju pada arah x dan y",
            "Contoh ∇f = (3, 4) memberi laju 5",
        ],
        "Besar laju kenaikan tercepat sama dengan norma gradien. Nilainya tidak pernah lebih kecil daripada laju pada "
        "arah sumbu mana pun.",
        "Pertama hitung gradiennya, lalu hitung normanya, kemudian bandingkan dengan komponennya, misalnya (3, 4) memberi "
        "laju 5 yang lebih besar daripada 3 dan 4.",
        "Contoh: ∇f = (3, 4) memberi laju tercepat 5, lebih besar daripada laju 3 pada arah x dan 4 pada arah y. Latihan: "
        "tentukan laju tercepat bila ∇f = (5, 12).",
        "Pembahasan tidak membahas laju pada arah yang membentuk sudut tertentu; arah itu dibahas pada Bab 3.",
        "Subbab ini memakai Subbab A dan norma vektor Bab 1.",
        "Menjumlahkan komponen gradien sebagai pengganti norma, sehingga lajunya terlalu besar.",
        S2,
    ),
    s(
        "Arah penurunan tercepat",
        "Pembaca mampu menentukan arah penurunan tercepat, lalu menjelaskan hubungannya dengan arah kenaikan.",
        [
            "Arah berlawanan gradien",
            "Besar laju penurunan sama dengan norma gradien",
            "Contoh ∇f = (−2, 1) memberi arah penurunan",
        ],
        "Arah penurunan tercepat adalah arah berlawanan gradien, yaitu negatif dari vektor satuannya. Besar laju "
        "penurunannya sama dengan norma gradien.",
        "Pertama tentukan arah kenaikannya, lalu balik tandanya, kemudian tuliskan vektor satuannya, misalnya (3, 4) "
        "memberi arah penurunan (−0,6; −0,8).",
        "Contoh: ∇f = (3, 4) memberi arah penurunan tercepat (−0,6; −0,8) dengan laju 5. Latihan: tentukan arah penurunan "
        "tercepat bila ∇f = (−1, 2).",
        "Pembahasan tidak membahas arah dengan laju nol; arah itu dibahas pada Bab 4.",
        "Subbab ini memakai Subbab A dan B.",
        "Membalik komponen saat membalik tanda, sehingga arahnya tidak lagi berlawanan.",
        S3,
    ),
    s(
        "Membaca gradien pada peta kurva level",
        "Pembaca mampu membaca arah gradien pada peta kurva level, lalu menjelaskan mengapa arahnya tegak lurus kurva.",
        [
            "Gradien tegak lurus kurva level",
            "Arah menuju kurva level bernilai lebih tinggi",
            "Contoh f(x, y) = x² + y² di (1, 1)",
        ],
        "Pada peta kurva level, gradien tegak lurus kurva di titik itu dan menunjuk ke kurva bernilai lebih tinggi. Sifat "
        "itu dipakai memeriksa arah gradien secara gambar.",
        "Pertama gambar kurva levelnya, lalu tentukan arah tegak lurusnya, kemudian periksa arah nilainya naik, misalnya "
        "x² + y² di (1, 1) memberi arah (2, 2).",
        "Contoh: f(x, y) = x² + y² memiliki kurva level lingkaran, dan gradien di (1, 1) menunjuk radial keluar menuju "
        "nilai lebih besar. Latihan: tentukan arah gradien f(x, y) = x + y di titik mana pun.",
        "Pembahasan tidak membuktikan sifat tegak lurus secara formal; sifat itu dipakai sebagai pemeriksa gambar.",
        "Subbab ini memakai Subbab A dan kurva level Bab 4 Buku 15.",
        "Menggambar gradien sejajar kurva level, padahal arahnya tegak lurus.",
        S1,
    ),
    s(
        "Kasus batas: gradien nol dan arah yang tidak terdefinisi",
        "Pembaca mampu menangani titik dengan gradien nol, lalu menjelaskan mengapa arah tercepat tidak terdefinisi di "
        "titik itu.",
        [
            "Norma gradien nol pada pembagian arah",
            "Titik datar tanpa arah kenaikan",
            "Contoh f(x, y) = x² + y² di titik asal",
        ],
        "Bila gradiennya nol, pembagian dengan normanya tidak terdefinisi sehingga arah tercepat tidak ada. Di titik itu "
        "permukaan datar dan semua arah memberi laju nol.",
        "Pertama hitung gradiennya, lalu periksa normanya, kemudian simpulkan bila normanya nol, misalnya x² + y² di titik "
        "asal memberi gradien (0, 0).",
        "Contoh: f(x, y) = x² + y² memiliki ∇f = (0, 0) di titik asal, sehingga tidak ada arah kenaikan tercepat di sana. "
        "Latihan: periksa gradien f(x, y) = (x − 1)² + y² di titik (1, 0).",
        "Pembahasan tidak membahas titik pelana secara rinci; jenis titik dengan gradien nol dibahas pada Bab 13.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian arah tercepat.",
        "Membagi dengan norma nol lalu melaporkan arah tertentu, padahal arahnya tidak terdefinisi.",
        S2,
    ),
)

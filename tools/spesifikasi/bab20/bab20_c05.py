# -*- coding: utf-8 -*-
"""bab20_c05.py — Bab 5 Buku 20: Pengantar Koordinat Silinder dan Sistem Tabung."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 koordinat silinder."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7 koordinat silinder."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, bagian *Cylindrical Coordinates*."

BAB = bab(
    "Pengantar Koordinat Silinder dan Sistem Tabung",
    "Bab ini memperkenalkan koordinat silinder sebagai perpanjangan kutub ke ruang dengan sumbu tegak.",
    "Tanpa integral lipat silinder; evaluasinya dibahas pada Bab 6.",
    s(
        "Tiga koordinat r, θ, dan z",
        "Pembaca mampu menyebutkan tiga koordinat silinder, lalu menghubungkannya dengan koordinat kartesius.",
        [
            "r dan θ dari koordinat kutub",
            "z sebagai ketinggian tegak",
            "Contoh titik (1, 1, 3) menjadi (√2, π/4, 3)",
        ],
        "Koordinat silinder memakai jari-jari dan sudut kutub pada bidang xy serta ketinggian z yang sama dengan koordinat "
        "kartesius. Ketiganya ditulis sebagai (r, θ, z).",
        "Pertama ubah bagian xy-nya ke kutub, lalu biarkan z tetap, kemudian tuliskan pasangannya, misalnya (1, 1, 3).",
        "Contoh: titik (1, 1, 3) memiliki r = √2 dan θ = π/4 sehingga koordinat silindernya (√2, π/4, 3). Latihan: ubah titik "
        "(0, 2, −1) ke koordinat silinder.",
        "Pembahasan tidak membahas jari-jari negatif pada koordinat silinder; jari-jari dianggap tak negatif.",
        "Subbab ini memakai Subbab A Bab 1 dan koordinat ruang Buku 15 Bab 2.",
        "Menukar kedudukan z dengan θ, sehingga titiknya berpindah ketinggian.",
        S1,
    ),
    s(
        "Permukaan khas: tabung, setengah bidang, dan bidang datar",
        "Pembaca mampu mengenali permukaan khas koordinat silinder, lalu menuliskan persamaannya.",
        [
            "r tetap membentuk tabung",
            "θ tetap membentuk setengah bidang",
            "z tetap membentuk bidang datar",
        ],
        "Persamaan dengan r tetap membentuk tabung tegak, θ tetap membentuk setengah bidang yang memuat sumbu z, dan z tetap "
        "membentuk bidang datar mendatar.",
        "Pertama periksa peubah mana yang tetap, lalu tentukan bentuk permukaannya, kemudian tuliskan persamaannya, misalnya "
        "r = 2 membentuk tabung.",
        "Contoh: r = 2 membentuk tabung berjari-jari 2, θ = π/3 membentuk setengah bidang, dan z = 1 membentuk bidang datar. "
        "Latihan: sebutkan bentuk permukaan z = 4.",
        "Pembahasan tidak membahas permukaan yang memuat dua peubah sekaligus; bentuknya dibahas pada Bab 6.",
        "Subbab ini memakai tabung Buku 15 Bab 12 dan Subbab A.",
        "Menyebut r tetap sebagai lingkaran, padahal di ruang bentuknya tabung.",
        S2,
    ),
    s(
        "Konversi persamaan ruang ke silinder",
        "Pembaca mampu mengubah persamaan ruang ke silinder, lalu mengenali bentuk permukaannya.",
        [
            "Penggantian x² + y² dengan r²",
            "Persamaan tabung dan kerucut",
            "Contoh x² + y² = 9 dan z = x² + y²",
        ],
        "Persamaan ruang diubah dengan mengganti x² + y² menjadi r². Hasilnya sering jauh lebih sederhana dan langsung "
        "menunjukkan bentuk permukaannya.",
        "Pertama ganti x² + y² dengan r², lalu sederhanakan, kemudian kenali bentuk permukaannya, misalnya x² + y² = 9.",
        "Contoh: x² + y² = 9 menjadi r = 3, sedangkan z = x² + y² menjadi z = r². Latihan: ubah z² = x² + y² ke bentuk "
        "silinder.",
        "Pembahasan tidak membahas permukaan yang sumbunya tidak berimpit dengan sumbu z; bentuknya memerlukan pergeseran.",
        "Subbab ini memakai Subbab A dan B serta Subbab C Bab 1.",
        "Mengganti x² + y² dengan r, sehingga persamaan tabungnya menjadi r = 9.",
        S3,
    ),
    s(
        "Membaca letak titik dari koordinat silinder",
        "Pembaca mampu membaca letak titik, lalu menjelaskan arti tanda pada setiap koordinatnya.",
        [
            "Arah sudut menentukan kuadran",
            "Ketinggian z menentukan lapisan",
            "Contoh (2, π, 1) dan (2, 0, 1)",
        ],
        "Titik silinder dibaca berurutan: jari-jari menentukan jarak dari sumbu z, sudut menentukan arahnya, dan z menentukan "
        "ketinggiannya. Dua titik dengan sudut berbeda menempati arah yang berbeda.",
        "Pertama baca jari-jarinya, lalu arah sudutnya, kemudian ketinggiannya, misalnya (2, π, 1) dan (2, 0, 1).",
        "Contoh: titik (2, π, 1) berada di arah sumbu x negatif, sedangkan (2, 0, 1) berada di arah sumbu x positif. Latihan: "
        "tentukan letak titik (3, π/2, 2).",
        "Pembahasan tidak membahas sudut di luar selang 0 sampai 2π; sudut selalu dinyatakan dalam selang itu.",
        "Subbab ini memakai Subbab A dan sudut kutub Bab 1.",
        "Membaca sudut π sebagai arah sumbu y positif, sehingga letak titiknya bergeser seperempat putaran.",
        S1,
    ),
    s(
        "Pemeriksaan konversi bolak-balik",
        "Pembaca mampu memeriksa konversi bolak-balik, lalu memastikan titiknya kembali ke koordinat semula.",
        [
            "Konversi silinder ke kartesius dan kembali",
            "Pemeriksaan pada sudut istimewa",
            "Contoh (2, π/3, 1) menjadi (1, √3, 1)",
        ],
        "Konversi silinder diperiksa dengan mengubahnya ke kartesius lalu mengembalikannya. Kesalahan tanda pada sudut "
        "langsung terlihat dari titik yang berpindah kuadran.",
        "Pertama ubah ke kartesius, lalu ubah kembali, kemudian bandingkan hasilnya, misalnya (2, π/3, 1).",
        "Contoh: (2, π/3, 1) berubah menjadi (1, √3, 1) dan kembali menjadi (2, π/3, 1). Latihan: periksa bolak-balik titik "
        "(3, π/4, 2).",
        "Pembahasan tidak membahas pembulatan sudut; pemeriksaan memakai sudut istimewa.",
        "Subbab ini memakai Subbab A sampai D dan Subbab E Bab 1.",
        "Memeriksa konversi hanya satu arah, sehingga kekeliruan tanda sudut tidak terdeteksi.",
        S2,
    ),
    s(
        "Kasus batas: titik pada sumbu z",
        "Pembaca mampu menangani titik pada sumbu z, lalu menjelaskan mengapa sudutnya tidak tunggal.",
        [
            "Titik dengan r = 0",
            "Sudut yang bebas pada titik itu",
            "Contoh (0, θ, 2) untuk semua θ",
        ],
        "Titik pada sumbu z memiliki jari-jari nol sehingga sudutnya tidak menentukan letak. Semua pasangan (0, θ, z) menunjuk "
        "titik yang sama pada sumbu itu.",
        "Pertama periksa jari-jarinya, lalu simpulkan sudutnya bebas, kemudian tuliskan wakil yang dipakai, misalnya (0; θ; 2).",
        "Contoh: titik (0, 0, 2) dan (0, π/2, 2) menunjuk titik yang sama pada sumbu z. Latihan: periksa apakah titik "
        "(1, π, 3) berada pada sumbu z.",
        "Pembahasan tidak membahas titik yang mendekati sumbu z; bentuknya hanya disebut sebagai kasus limit.",
        "Subbab ini memakai Subbab A sampai E dan menutup pengantar silinder.",
        "Menyimpulkan dua titik berbeda karena sudutnya berbeda, padahal jari-jarinya nol.",
        S3,
    ),
)

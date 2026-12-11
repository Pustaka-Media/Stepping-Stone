# -*- coding: utf-8 -*-
"""bab20_c07.py — Bab 7 Buku 20: Pengantar Koordinat Bola."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8 koordinat bola."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7 koordinat bola."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, bagian *Spherical Coordinates*."

BAB = bab(
    "Pengantar Koordinat Bola",
    "Bab ini memperkenalkan jari-jari, azimut, dan kolatitud (sudut kutub) beserta wilayah ruang yang diwakilinya.",
    "Tanpa integral lipat bola; evaluasinya dibahas pada Bab 8.",
    s(
        "Tiga koordinat ρ, θ, dan φ",
        "Pembaca mampu menyebutkan tiga koordinat bola, lalu membedakan kedua sudutnya.",
        [
            "ρ sebagai jarak dari titik asal",
            "θ sebagai azimut dan φ sebagai kolatitud",
            "Contoh titik (0, 0, 2) menjadi (2, 0, 0)",
        ],
        "Koordinat bola memakai jarak ρ dari titik asal, azimut θ pada bidang xy, dan kolatitud φ yang diukur dari sumbu z "
        "positif. Ketiganya ditulis sebagai (ρ, θ, φ).",
        "Pertama hitung jaraknya dari titik asal, lalu tentukan azimutnya, kemudian tentukan kolatitudnya, misalnya titik "
        "(0, 0, 2).",
        "Contoh: titik (0, 0, 2) memiliki ρ = 2, θ = 0, dan φ = 0 karena terletak pada sumbu z positif. Latihan: tentukan "
        "koordinat bola titik (0; 0; −2).",
        "Pembahasan tidak membahas penamaan sudut yang berbeda pada sebagian buku; penamaan di sini memakai θ untuk azimut.",
        "Subbab ini memakai sudut ruang Buku 15 Bab 2 dan Subbab A Bab 5.",
        "Menukar azimut dengan kolatitud, sehingga titiknya berpindah ke kutub yang lain.",
        S1,
    ),
    s(
        "Hubungan dengan koordinat kartesius",
        "Pembaca mampu menuliskan hubungan koordinat bola dengan kartesius, lalu memakainya pada satu titik.",
        [
            "Rumus x, y, dan z dalam ρ, θ, φ",
            "Rumus balik ρ dan φ",
            "Contoh titik dengan ρ = 2, θ = π/2, φ = π/2",
        ],
        "Hubungan koordinat bola dengan kartesius memuat hasil kali ρ dengan sinus kolatitud. Suku sinus itu membuat jari-jari "
        "lingkaran lintang mengecil mendekati kutub.",
        "Pertama hitung ρ sin φ, lalu kalikan dengan kosinus dan sinus azimutnya, kemudian tentukan z, misalnya titik dengan "
        "ρ = 2, θ = π/2, dan φ = π/2.",
        "Contoh: titik dengan ρ = 2, θ = π/2, dan φ = π/2 berada di (0, 2, 0) karena ρ sin φ = 2. Latihan: ubah titik dengan "
        "ρ = 3, θ = 0, dan φ = π menjadi kartesius.",
        "Pembahasan tidak membahas jari-jari negatif; ρ selalu dianggap tak negatif.",
        "Subbab ini memakai Subbab A dan rumus kutub Bab 1.",
        "Menghilangkan faktor sin φ, sehingga titik di dekat kutub bergeser jauh.",
        S2,
    ),
    s(
        "Permukaan khas: bola, kerucut, dan setengah bidang",
        "Pembaca mampu mengenali permukaan khas koordinat bola, lalu menuliskan persamaannya.",
        [
            "ρ tetap membentuk bola",
            "φ tetap membentuk kerucut",
            "θ tetap membentuk setengah bidang",
        ],
        "Persamaan dengan ρ tetap membentuk bola berpusat di titik asal, φ tetap membentuk kerucut dengan puncak di titik "
        "asal, dan θ tetap membentuk setengah bidang.",
        "Pertama periksa peubah yang tetap, lalu tentukan bentuk permukaannya, kemudian tuliskan persamaannya, misalnya ρ = 3 "
        "membentuk bola.",
        "Contoh: ρ = 3 membentuk bola berjari-jari 3 dan φ = π/4 membentuk kerucut setengah sudut π/4. Latihan: sebutkan "
        "bentuk permukaan φ = π/2.",
        "Pembahasan tidak membahas kerucut yang puncaknya bukan di titik asal; bentuknya memerlukan pergeseran.",
        "Subbab ini memakai bola Buku 15 Bab 12 dan Subbab B.",
        "Menyebut φ tetap sebagai bidang datar, padahal bentuknya kerucut.",
        S3,
    ),
    s(
        "Membaca letak titik dari koordinat bola",
        "Pembaca mampu membaca letak titik, lalu menghubungkannya dengan lingkaran lintang.",
        [
            "Kolatitud menentukan lingkaran lintang",
            "Azimut menentukan arah pada lingkaran itu",
            "Contoh (2, π/4, π/2) dan (2, π/4, π/4)",
        ],
        "Titik bola dibaca dengan mencari lingkaran lintangnya lebih dahulu, lalu arah azimutnya pada lingkaran itu. "
        "Kolatitud kecil menempatkan titik dekat kutub utara.",
        "Pertama tentukan kolatitudnya, lalu arah azimutnya, kemudian ketinggiannya, misalnya (2, π/4, π/2) dan "
        "(2, π/4, π/4).",
        "Contoh: titik (2, π/4, π/2) berada pada bidang xy berjarak 2 dari titik asal, sedangkan (2, π/4, π/4) berada lebih "
        "tinggi. Latihan: tentukan letak titik (3, 0, π/3).",
        "Pembahasan tidak membahas titik dengan φ di luar selang 0 sampai π; kolatitud selalu dinyatakan dalam selang itu.",
        "Subbab ini memakai Subbab A sampai C dan Subbab D Bab 5.",
        "Membaca kolatitud sebagai sudut dari bidang xy, sehingga ketinggian titiknya terbalik.",
        S1,
    ),
    s(
        "Uji titik sumbu sebagai pemeriksa",
        "Pembaca mampu menguji titik sumbu sebagai pemeriksa, lalu memakai hasilnya untuk menolak konversi yang salah.",
        [
            "Titik pada sumbu x, y, dan z",
            "Nilai sudut yang sudah pasti pada titik itu",
            "Contoh (0, 0, 3) dan (3, 0, 0)",
        ],
        "Titik pada sumbu koordinat memiliki sudut yang sudah pasti sehingga cocok dipakai sebagai pemeriksa. Titik pada sumbu "
        "z memberi φ = 0, sedangkan titik pada sumbu x memberi θ = 0 dan φ = π/2.",
        "Pertama pilih titik pada sumbu, lalu konversi titik itu, kemudian bandingkan sudutnya dengan nilai yang seharusnya, "
        "misalnya (0, 0, 3) dan (3, 0, 0).",
        "Contoh: titik (0, 0, 3) memberi (3, 0, 0) dan titik (3, 0, 0) memberi (3, 0, π/2). Latihan: uji titik (0, −2, 0) pada "
        "konversi yang sama.",
        "Pembahasan tidak membahas titik dengan dua koordinat nol sekaligus di luar sumbu; kasus itu memakai batas limit.",
        "Subbab ini memakai Subbab A sampai D dan titik sumbu pada Subbab E Bab 5.",
        "Memilih titik uji yang sudutnya tidak pasti, sehingga pemeriksaannya tidak menyimpulkan apa pun.",
        S2,
    ),
    s(
        "Kasus batas: titik di kutub bola",
        "Pembaca mampu menangani titik di kutub bola, lalu menjelaskan mengapa azimutnya tidak tunggal.",
        [
            "Titik dengan φ = 0 atau φ = π",
            "Azimut yang bebas pada titik itu",
            "Contoh (2, 0, 0) dan (2, π/2, 0)",
        ],
        "Titik dengan kolatitud nol atau π terletak pada sumbu z sehingga azimutnya tidak menentukan letak. Semua azimut "
        "menunjuk titik yang sama di kutub itu.",
        "Pertama periksa kolatitudnya, lalu simpulkan azimutnya bebas, kemudian tuliskan wakil yang dipakai, misalnya "
        "(2, 0, 0).",
        "Contoh: titik (2, 0, 0) dan (2, π/2, 0) menunjuk titik yang sama, yaitu (0, 0, 2). Latihan: periksa apakah titik "
        "(2, π/3, π) berada pada sumbu z.",
        "Pembahasan tidak membahas titik yang mendekati kutub; bentuknya hanya disebut sebagai kasus limit.",
        "Subbab ini memakai Subbab A sampai E dan menutup pengantar koordinat bola.",
        "Menyimpulkan dua titik berbeda karena azimutnya berbeda, padahal keduanya berada di kutub.",
        S3,
    ),
)

# -*- coding: utf-8 -*-
"""bab20_c16.py — Bab 16 Buku 20: Latihan Terpadu Koordinat Silinder dan Bola."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 dan §15.8 latihan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 dan §5.5 latihan."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, latihan koordinat silinder dan bola."

BAB = bab(
    "Latihan Terpadu Koordinat Silinder dan Bola",
    "Bab ini melatih konversi dan penilaian integral tiga peubah pada dua sistem koordinat ruang.",
    "Tanpa perubahan peubah umum; latihan dibatasi pada dua sistem baku ini.",
    s(
        "Latihan konversi titik ruang",
        "Pembaca mampu menyelesaikan latihan konversi titik ruang, lalu memeriksanya pada titik sumbu.",
        [
            "Konversi kartesius ke silinder dan bola",
            "Pemeriksaan pada titik sumbu koordinat",
            "Contoh titik (1, 1, √2)",
        ],
        "Latihan konversi titik ruang mencakup dua sistem sekaligus. Hasilnya diperiksa pada titik sumbu yang sudutnya "
        "istimewa.",
        "Pertama hitung jari-jari atau jaraknya, lalu tentukan sudutnya, kemudian susun pasangannya, misalnya titik "
        "(1, 1, √2).",
        "Contoh: titik (1, 1, √2) memiliki koordinat silinder (√2, π/4, √2) dan koordinat bola (2, π/4, π/4). Latihan: ubah "
        "titik (0, 2, 0) ke kedua sistem itu.",
        "Pembahasan tidak membahas titik dengan sudut bukan istimewa; latihan memakai sudut istimewa.",
        "Subbab ini memakai Bab 5 dan Bab 7 serta Subbab E Bab 1.",
        "Menukar azimut dengan kolatitud pada koordinat bola, sehingga pasangannya salah urutan.",
        S1,
    ),
    s(
        "Latihan konversi persamaan ruang",
        "Pembaca mampu mengubah persamaan ruang, lalu mengenali bentuk permukaannya pada tiap sistem.",
        [
            "Persamaan tabung, kerucut, dan bola",
            "Pengenalan bentuk permukaan",
            "Contoh z = √(x² + y²)",
        ],
        "Latihan konversi persamaan menuntut pengenalan bentuk permukaan setelah penggantian. Bentuk yang paling sederhana "
        "menunjukkan sistem koordinat yang sesuai.",
        "Pertama ganti peubahnya, lalu sederhanakan, kemudian kenali bentuk permukaannya, misalnya z = √(x² + y²).",
        "Contoh: z = √(x² + y²) menjadi z = r pada silinder dan φ = π/4 pada bola. Latihan: ubah x² + y² + z² = 9 ke kedua "
        "sistem.",
        "Pembahasan tidak membahas permukaan yang sumbunya bergeser; bentuknya memerlukan pergeseran koordinat.",
        "Subbab ini memakai Subbab C Bab 5 dan Subbab C Bab 7.",
        "Mengubah kerucut menjadi φ tetap tanpa memeriksa kemiringannya, sehingga sudutnya salah.",
        S2,
    ),
    s(
        "Latihan volume dengan koordinat silinder",
        "Pembaca mampu menghitung volume dengan koordinat silinder, lalu memeriksanya dengan rumus bangun.",
        [
            "Batas z dari permukaan lengkung",
            "Batas r dari alas benda",
            "Contoh benda antara z = r² dan z = 9",
        ],
        "Latihan volume silinder memakai batas z dari permukaan lengkung ke batas atasnya. Hasilnya diperiksa dengan rumus "
        "bangun yang sesuai.",
        "Pertama susun batas z-nya, lalu susun batas r, kemudian periksa hasilnya, misalnya benda antara z = r² dan z = 9.",
        "Contoh: benda antara z = r² dan z = 9 memiliki volume 81π/2. Latihan: hitung volume benda antara z = r² dan z = 4.",
        "Pembahasan tidak membahas alas yang bukan cakram; bentuk itu memakai batas r yang bergantung sudut.",
        "Subbab ini memakai integral silinder Bab 6 dan volume Bab 9.",
        "Memakai batas r sampai 9, padahal batas itu berasal dari z = 9 dan harus diakar.",
        S3,
    ),
    s(
        "Latihan volume dengan koordinat bola",
        "Pembaca mampu menghitung volume dengan koordinat bola, lalu memeriksanya dengan rumus bola dan kerucut.",
        [
            "Batas ρ dan φ pada irisan",
            "Pemeriksaan dengan rumus bangun",
            "Contoh irisan bola di dalam kerucut",
        ],
        "Latihan volume bola memakai batas ρ dan φ yang berasal dari permukaan pembatasnya. Hasilnya diperiksa terhadap volume "
        "bola dan kerucut yang memuatnya.",
        "Pertama tentukan batas φ-nya, lalu susun batas ρ, kemudian periksa hasilnya, misalnya irisan bola di dalam kerucut.",
        "Contoh: irisan bola berjari-jari 1 di dalam kerucut φ = π/4 memiliki volume (2π/3)(1 − √2/2) ≈ 0,61. Latihan: hitung "
        "irisan yang sama untuk kerucut φ = π/3.",
        "Pembahasan tidak membahas irisan oleh bidang datar; bentuknya memakai batas ρ yang bergantung φ.",
        "Subbab ini memakai integral bola Bab 8 dan volume Bab 9.",
        "Memakai batas φ penuh pada kerucut, sehingga volumenya berubah menjadi belahan bola.",
        S1,
    ),
    s(
        "Latihan pemeriksaan hasil ruang",
        "Pembaca mampu memeriksa hasil latihan ruang, lalu menolak volume yang melebihi bangun pemuatnya.",
        [
            "Perbandingan dengan bangun pemuat",
            "Pemeriksaan satuan volume",
            "Contoh volume 81π/2",
        ],
        "Setiap hasil volume diperiksa dengan bangun pemuatnya dan satuannya. Volume yang melebihi bangun pemuatnya pasti "
        "keliru.",
        "Pertama tentukan bangun pemuatnya, lalu bandingkan hasilnya, kemudian periksa satuannya, misalnya volume 81π/2.",
        "Contoh: volume 81π/2 terletak di antara tabung bervolume 81π dan kerucut bervolume 27π. Latihan: periksa hasil 300 "
        "untuk benda yang sama.",
        "Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.",
        "Subbab ini memakai Subbab C dan D serta taksiran Buku 19 Bab 6.",
        "Menerima volume yang melebihi tabung pemuatnya karena langkah integralnya rapi.",
        S2,
    ),
    s(
        "Latihan pemilihan sistem",
        "Pembaca mampu memilih sistem untuk latihan campuran, lalu menuliskan alasan pilihannya.",
        [
            "Pengenalan bentuk wilayah lebih dahulu",
            "Alasan pemilihan sistem",
            "Contoh tiga soal dengan sistem berbeda",
        ],
        "Latihan pemilihan sistem menuntut alasan tertulis sebelum perhitungan. Alasan itu menyebut bentuk wilayah dan bentuk "
        "integrannya.",
        "Pertama kenali bentuk wilayahnya, lalu pilih sistemnya, kemudian tuliskan alasannya, misalnya tiga soal dengan sistem "
        "berbeda.",
        "Contoh: tabung memilih silinder, bola memilih bola, dan balok tetap kartesius. Latihan: pilih sistem untuk kerucut "
        "terpancung.",
        "Pembahasan tidak membahas soal yang sama kuat pada dua sistem; pilihan jatuh pada batas yang lebih sederhana.",
        "Subbab ini memakai peta pemilihan Bab 11 dan Subbab A sampai E.",
        "Memilih sistem tanpa menuliskan alasannya, sehingga kekeliruan pilihan tidak terlihat.",
        S3,
    ),
)

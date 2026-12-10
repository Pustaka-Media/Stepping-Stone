# -*- coding: utf-8 -*-
"""bab17_c09.py — Bab 9 Buku 17: Turunan Berarah pada Fungsi Tiga Peubah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 turunan berarah ruang."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 gradien tiga komponen."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 turunan berarah ruang."

BAB = bab(
    "Turunan Berarah pada Fungsi Tiga Peubah",
    "Bab ini memperluas konsep turunan berarah ke ruang tiga dimensi dengan gradien tiga komponen. Vektor arah ruang "
    "dinormalkan lebih dahulu, lalu lajunya dihitung dengan perkalian titik.",
    "Tanpa pembahasan permukaan level tegak lurus gradien secara formal dan tanpa turunan berarah orde dua; keduanya di "
    "luar cakupan bab ini.",
    s(
        "Gradien tiga komponen",
        "Pembaca mampu menyusun gradien fungsi tiga peubah, lalu menghitungnya di satu titik ruang.",
        [
            "Tiga komponen turunan parsial",
            "Substitusi titik ruang",
            "Contoh f(x, y, z) = x² + y² + z²",
        ],
        "Gradien fungsi tiga peubah memiliki tiga komponen, yaitu turunan parsial terhadap x, y, dan z. Nilainya bergantung "
        "pada titik ruang yang dipakai.",
        "Pertama hitung ketiga turunan parsialnya, lalu susun vektornya, kemudian substitusikan titiknya, misalnya "
        "x² + y² + z² di (1, 2, 2) memberi (2, 4, 4).",
        "Contoh: f(x, y, z) = x² + y² + z² memiliki ∇f = (2x, 2y, 2z), sehingga di (1, 2, 2) nilainya (2, 4, 4). Latihan: "
        "hitung ∇f dari x y z di (1, 2, 3).",
        "Pembahasan tidak membahas medan vektor gradien secara menyeluruh; medan itu menjadi bahan Buku 21.",
        "Subbab ini memakai gradien Bab 1 dan turunan parsial Buku 16 Bab 12.",
        "Menghitung hanya dua komponen gradien ruang, sehingga arahnya salah.",
        S1,
    ),
    s(
        "Turunan berarah ruang dengan vektor arah bersatuan",
        "Pembaca mampu menghitung turunan berarah fungsi tiga peubah, lalu memeriksa syarat vektor satuannya.",
        [
            "Penormalan vektor arah ruang",
            "Perkalian titik dengan gradien tiga komponen",
            "Contoh arah (2, 1, 2)",
        ],
        "Turunan berarah fungsi tiga peubah dihitung dengan perkalian titik gradien tiga komponen dan vektor arah "
        "bersatuan. Vektor arah ruang dinormalkan dengan cara yang sama seperti vektor bidang.",
        "Pertama normalkan vektor arahnya, lalu hitung gradiennya, kemudian kalikan titik keduanya, misalnya (2, 1, 2) "
        "menjadi (2/3, 1/3, 2/3).",
        "Contoh: pada f(x, y, z) = x² + y² + z² di (1, 2, 2) dengan arah (2/3, 1/3, 2/3) turunan berarahnya 6. Latihan: "
        "hitung turunan berarah f = x y z di (1, 2, 3) pada arah (1, 0, 0).",
        "Pembahasan tidak membahas arah yang bergantung titik; seluruh arah diberikan tetap.",
        "Subbab ini memakai Subbab A dan turunan berarah Bab 3.",
        "Menormalkan vektor arah dengan menjumlahkan komponennya, sehingga vektornya tidak bersatuan.",
        S2,
    ),
    s(
        "Arah tercepat pada ruang",
        "Pembaca mampu menentukan arah kenaikan tercepat fungsi tiga peubah, lalu menyebutkan besar lajunya.",
        [
            "Arah gradien tiga komponen",
            "Besar laju sebagai norma gradien",
            "Contoh ∇f = (2, 4, 4)",
        ],
        "Pada ruang, arah kenaikan tercepat tetap ditentukan oleh gradien, dan besar lajunya adalah norma gradien tiga "
        "komponen itu.",
        "Pertama hitung gradiennya, lalu normalkan untuk arahnya, kemudian hitung normanya untuk laju, misalnya (2, 4, 4) "
        "memberi laju 6.",
        "Contoh: ∇f = (2, 4, 4) memberi arah tercepat (1/3, 2/3, 2/3) dengan laju 6. Latihan: tentukan arah dan laju "
        "tercepat bila ∇f = (1, 2, 2).",
        "Pembahasan tidak membahas titik dengan gradien nol; keadaan itu dibahas pada Subbab E.",
        "Subbab ini memakai Subbab A dan B serta arah tercepat Bab 2.",
        "Menjumlahkan komponen gradien sebagai pengganti norma tiga komponen.",
        S3,
    ),
    s(
        "Membaca turunan berarah pada medan suhu ruang",
        "Pembaca mampu membaca turunan berarah pada medan suhu ruang, lalu menyimpulkan arah pendinginan pada satu titik.",
        [
            "Suhu sebagai fungsi tiga posisi",
            "Arah penurunan suhu tercepat",
            "Contoh T(x, y, z) = 100 − x² − 2y² − z²",
        ],
        "Pada medan suhu ruang, turunan berarah menyatakan laju perubahan suhu pada arah tertentu. Arah penurunan suhu "
        "tercepat berlawanan dengan gradien suhunya.",
        "Pertama hitung gradien suhunya, lalu tentukan arah berlawanannya, kemudian tafsirkan lajunya, misalnya "
        "T = 100 − x² − 2y² − z² di (1, 1, 1) memberi (−2, −4, −2).",
        "Contoh: T(x, y, z) = 100 − x² − 2y² − z² di (1, 1, 1) memiliki ∇T = (−2, −4, −2), sehingga pendinginan tercepat "
        "berada pada arah (2, 4, 2). Latihan: tentukan arah pendinginan tercepat di (2, 0, 1).",
        "Pembahasan tidak membahas perpindahan panas dan persamaan kalor; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab C dan aplikasi Bab 10.",
        "Menyebut arah perpindahan suhu sama dengan arah gradien, padahal panas bergerak berlawanan gradien.",
        S1,
    ),
    s(
        "Kasus batas: arah pada sumbu ruang dan gradien nol",
        "Pembaca mampu memeriksa turunan berarah pada arah sumbu ruang dan pada gradien nol, lalu menyimpulkan hasilnya.",
        [
            "Arah sumbu yang menghasilkan turunan parsial",
            "Gradien nol yang membuat semua arah nol",
            "Contoh f(x, y, z) = x y z di titik asal",
        ],
        "Turunan berarah pada arah sumbu ruang sama dengan turunan parsial yang bersangkutan. Bila gradiennya nol, "
        "turunan berarahnya nol pada semua arah.",
        "Pertama periksa arah sumbunya, lalu periksa gradiennya, kemudian simpulkan, misalnya x y z di titik asal memberi "
        "gradien nol.",
        "Contoh: f(x, y, z) = x y z memiliki gradien nol di titik asal, sehingga turunan berarahnya nol pada semua arah di "
        "sana. Latihan: hitung turunan berarah x y z di (1, 2, 3) pada arah (0, 0, 1).",
        "Pembahasan tidak membahas arah dengan sudut khusus secara rinci; seluruh arah dihitung dengan rumus yang sama.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian turunan berarah ruang.",
        "Menyimpulkan turunan berarah nol pada satu arah berarti gradien nol, padahal arah lain belum diperiksa.",
        S2,
    ),
)

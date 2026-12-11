# -*- coding: utf-8 -*-
"""bab17_c03.py — Bab 3 Buku 17: Turunan Berarah dan Hubungannya dengan Gradien."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 turunan berarah."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 turunan berarah."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 turunan berarah."

BAB = bab(
    "Turunan Berarah dan Hubungannya dengan Gradien",
    "Bab ini menghitung laju perubahan sepanjang arah sembarang melalui perkalian titik gradien dengan vektor arah. "
    "Vektor arah wajib bersatuan, sehingga rumusnya berbentuk D_u f = ∇f · u dengan norma u sama dengan satu.",
    "Tanpa pembahasan turunan berarah pada arah yang bergantung titik dan tanpa turunan kedua berarah; keduanya di luar "
    "cakupan buku ini.",
    s(
        "Rumus turunan berarah dengan vektor satuan",
        "Pembaca mampu menghitung turunan berarah dengan rumus perkalian titik, lalu memeriksa syarat vektor satuannya.",
        [
            "Bentuk D_u f = ∇f · u",
            "Syarat norma u sama dengan satu",
            "Contoh f(x, y) = x² + y² pada arah (1, 0)",
        ],
        "Turunan berarah adalah perkalian titik gradien dengan vektor arah bersatuan. Bila vektor arahnya belum bersatuan, "
        "vektor itu dinormalkan lebih dahulu.",
        "Pertama normalkan vektor arahnya, lalu hitung gradiennya, kemudian kalikan titik keduanya, misalnya x² + y² pada "
        "arah (1, 0) di (1, 2) memberi 2.",
        "Contoh: f(x, y) = x² + y² di (1, 2) pada arah (1, 0) memberi D_u f = 2, sedangkan pada arah (0, 1) memberi 4. "
        "Latihan: hitung turunan berarah f(x, y) = xy di (1, 2) pada arah (1, 1) setelah dinormalkan.",
        "Pembahasan tidak memakai definisi batas hasil bagi; rumus perkalian titik dipakai langsung setelah vektor arah "
        "dinormalkan.",
        "Subbab ini memakai gradien Bab 1 dan vektor satuan Bab 1 Subbab B.",
        "Memakai vektor arah yang belum dinormalkan, sehingga lajunya terlipat oleh panjang arah.",
        S1,
    ),
    s(
        "Menormalkan vektor arah sebelum menghitung",
        "Pembaca mampu menormalkan vektor arah, lalu menunjukkan akibatnya bila langkah itu terlewat.",
        [
            "Pembagian dengan norma vektor arah",
            "Perbandingan hasil sebelum dan sesudah penormalan",
            "Contoh arah (3, 4) menjadi (0,6; 0,8)",
        ],
        "Menormalkan vektor arah berarti membaginya dengan normanya sendiri. Tanpa penormalan, hasil perkalian titik "
        "terlipat oleh panjang vektor arah sehingga bukan lagi laju per satuan panjang.",
        "Pertama hitung norma vektor arahnya, lalu bagi komponennya, kemudian hitung turunan berarahnya, misalnya (3, 4) "
        "menjadi (0,6; 0,8).",
        "Contoh: pada arah (3, 4), vektor satuannya (0,6; 0,8) sehingga hasilnya lima kali lebih kecil daripada memakai "
        "(3, 4) langsung. Latihan: normalkan arah (6, 8) lalu hitung turunan berarah f(x, y) = x + y di (0, 0).",
        "Pembahasan tidak membahas penormalan pada arah ruang tiga dimensi; caranya sama dan hanya ditambah satu komponen.",
        "Subbab ini memakai Subbab A dan norma vektor Bab 1.",
        "Membagi dengan jumlah komponen, bukan dengan norma, sehingga vektor arahnya tidak bersatuan.",
        S2,
    ),
    s(
        "Turunan berarah sebagai proyeksi gradien",
        "Pembaca mampu membaca turunan berarah sebagai proyeksi gradien pada arah, lalu menjelaskan nilainya yang "
        "terbatas.",
        [
            "Nilai turunan berarah sebagai norma gradien kali kosinus sudut",
            "Batas nilai antara negatif dan positif norma gradien",
            "Contoh ∇f = (3, 4) pada arah (1, 0)",
        ],
        "Turunan berarah sama dengan norma gradien dikali kosinus sudut antara gradien dan arah. Karena kosinus terbatas "
        "antara −1 dan 1, nilainya tidak pernah melampaui norma gradien.",
        "Pertama hitung gradiennya, lalu tentukan sudut atau kosinusnya, kemudian kalikan, misalnya (3, 4) pada arah "
        "(1, 0) memberi 3.",
        "Contoh: ∇f = (3, 4) pada arah (0,6; 0,8) memberi 5, pada arah (1, 0) memberi 3, dan pada arah berlawanan "
        "memberi −5. Latihan: hitung turunan berarah ∇f = (6, 8) pada arah (−0,6; −0,8).",
        "Pembahasan tidak membahas sudut secara geometris dengan gambar; kosinus dihitung dari perkalian titik.",
        "Subbab ini memakai Subbab A dan Subbab B serta arah tercepat Bab 2.",
        "Menyimpulkan turunan berarah dapat melebihi norma gradien, padahal batasnya norma itu.",
        S3,
    ),
    s(
        "Membaca tanda turunan berarah",
        "Pembaca mampu menafsirkan tanda turunan berarah, lalu menyimpulkan arah naik atau turunnya nilai fungsi.",
        [
            "Tanda positif sebagai kenaikan pada arah itu",
            "Tanda negatif sebagai penurunan",
            "Contoh D_u f = −3 pada arah (1, 0)",
        ],
        "Tanda turunan berarah menyatakan apakah nilai fungsi naik atau turun ketika bergerak pada arah tersebut. Nilai "
        "nol menyatakan nilai fungsi tetap pada arah itu.",
        "Pertama hitung nilainya, lalu periksa tandanya, kemudian simpulkan, misalnya −3 berarti nilai turun 3 satuan per "
        "satuan panjang.",
        "Contoh: D_u f = −3 pada arah (1, 0) berarti fungsi turun 3 satuan per satuan panjang pada arah itu. Latihan: "
        "tafsirkan D_u f = 0 pada arah (0, 1).",
        "Pembahasan tidak membahas arah dengan laju nol secara rinci; arah itu dibahas pada Bab 4.",
        "Subbab ini memakai Subbab A dan tafsir tanda Bab 1 Subbab D.",
        "Mengabaikan tanda sehingga arah penurunan dilaporkan sebagai kenaikan.",
        S1,
    ),
    s(
        "Kasus batas: arah sumbu dan arah berlawanan",
        "Pembaca mampu memeriksa turunan berarah pada arah sumbu dan arah berlawanan, lalu membandingkannya dengan "
        "turunan parsial.",
        [
            "Arah (1, 0) yang menghasilkan f_x",
            "Arah berlawanan yang menghasilkan negatif f_x",
            "Contoh f(x, y) = x² + y² di (1, 2)",
        ],
        "Turunan berarah pada arah (1, 0) sama dengan turunan parsial terhadap x, dan pada arah berlawanan sama dengan "
        "negatifnya. Kedua kasus itu menjadi pemeriksa rumus umum.",
        "Pertama hitung turunan berarah pada arah sumbu, lalu bandingkan dengan turunan parsialnya, kemudian periksa arah "
        "berlawanan, misalnya x² + y² memberi 2 dan −2.",
        "Contoh: f(x, y) = x² + y² di (1, 2) memberi 2 pada arah (1, 0) dan −2 pada arah (−1, 0), sesuai turunan parsial "
        "f_x = 2. Latihan: hitung turunan berarah pada arah (0, 1) dan (0, −1) di titik yang sama.",
        "Pembahasan tidak membahas arah diagonal secara rinci; arah diagonal dihitung dengan rumus yang sama setelah "
        "dinormalkan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian turunan berarah.",
        "Menyimpulkan turunan berarah pada arah berlawanan sama nilainya, padahal tandanya berbalik.",
        S2,
    ),
)

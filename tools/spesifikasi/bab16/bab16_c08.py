# -*- coding: utf-8 -*-
"""bab16_c08.py — Bab 8 Buku 16: Propagasi Galat melalui Diferensial Total."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Propagasi Galat melalui Diferensial Total",
    "Bab ini menaksir galat hasil perhitungan dari galat masing-masing masukan. Diferensial total dipakai sebagai alat "
    "utama, dengan nilai mutlak agar sumbangan galat tidak saling meniadakan.",
    "Tanpa pembahasan peluang dan sebaran galat; seluruh galat diperlakukan sebagai batas terburuk, bukan sebagai nilai "
    "acak.",
    s(
        "Batas galat dan penulisannya",
        "Pembaca mampu menuliskan batas galat sebuah hasil, lalu membedakannya dari galat sebenarnya.",
        [
            "Penulisan galat sebagai ± batas",
            "Galat relatif dan galat mutlak",
            "Contoh panjang 12,4 cm dengan galat 0,1 cm",
        ],
        "Batas galat menyatakan besar penyimpangan terburuk yang mungkin, bukan penyimpangan yang pasti terjadi. Galat "
        "mutlak bersatuan sama dengan hasilnya, sedangkan galat relatif berupa perbandingan tanpa satuan.",
        "Pertama tentukan galat mutlak tiap masukan, lalu hitung galat relatifnya bila perlu, kemudian tuliskan hasil "
        "beserta batasnya, misalnya 12,4 ± 0,1 cm.",
        "Contoh: panjang 12,4 cm dengan batas galat 0,1 cm memiliki galat relatif sekitar 0,8 persen. Latihan: hitung "
        "galat relatif massa 25,0 g dengan batas 0,2 g.",
        "Pembahasan tidak membahas galat statistik seperti simpangan baku; seluruh galat dibaca sebagai batas terburuk.",
        "Subbab ini memakai diferensial total Bab 7 dan pembulatan Buku 01 Bab 1.",
        "Menuliskan galat relatif dengan satuan, padahal perbandingan itu tidak bersatuan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 galat dan diferensial.",
    ),
    s(
        "Propagasi galat pada penjumlahan dan perkalian",
        "Pembaca mampu menaksir galat hasil penjumlahan dan perkalian dari galat masukannya, lalu membandingkan keduanya.",
        [
            "Penjumlahan yang menjumlahkan galat mutlak",
            "Perkalian yang menjumlahkan galat relatif",
            "Contoh sisi 4 dan 5 dengan galat 0,1",
        ],
        "Pada penjumlahan, galat mutlak hasil adalah jumlah galat mutlak masukannya. Pada perkalian, galat relatif hasil "
        "adalah jumlah galat relatif masukannya.",
        "Pertama tentukan jenis operasinya, lalu jumlahkan galat yang sesuai, kemudian tuliskan batasnya, misalnya "
        "penjumlahan 4 ± 0,1 dan 5 ± 0,1 memberi 9 ± 0,2.",
        "Contoh: perkalian 4 ± 0,1 dan 5 ± 0,1 memberi hasil 20 dengan galat relatif sekitar 0,045 sehingga batas "
        "mutlaknya 0,9. Latihan: tentukan batas galat penjumlahan 7 ± 0,2 dan 3 ± 0,3.",
        "Pembahasan tidak membahas perambatan galat berarah; seluruh galat dijumlahkan sebagai batas terburuk.",
        "Subbab ini memakai Subbab A dan penjumlahan serta perkalian Buku 01 Bab 1.",
        "Menjumlahkan galat mutlak pada perkalian, sehingga batasnya menjadi terlalu kecil.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 perambatan galat.",
    ),
    s(
        "Propagasi galat dengan diferensial total",
        "Pembaca mampu menaksir galat hasil fungsi dua peubah dengan diferensial total, lalu menuliskan batasnya.",
        [
            "Penggunaan nilai mutlak turunan parsial",
            "Penjumlahan sumbangan galat tiap peubah",
            "Contoh luas persegi panjang 4 × 5 dengan galat 0,1",
        ],
        "Galat hasil fungsi dua peubah ditaksir dengan menjumlahkan nilai mutlak sumbangan galat tiap peubah. Nilai "
        "mutlak dipakai agar sumbangan galat tidak saling meniadakan.",
        "Pertama hitung kedua turunan parsial, lalu kalikan dengan batas galat masing-masing, kemudian jumlahkan nilai "
        "mutlaknya, misalnya luas p q memberi galat q Δp + p Δq.",
        "Contoh: luas persegi panjang p = 4 ± 0,1 dan q = 5 ± 0,1 adalah 20 dengan batas galat 5 · 0,1 + 4 · 0,1 = 0,9. "
        "Latihan: taksir batas galat volume balok 2 × 3 × 4 dengan galat 0,1 pada tiap sisi.",
        "Pembahasan tidak membahas gabungan galat yang saling bergantung; seluruh galat dianggap berdiri sendiri.",
        "Subbab ini memakai Subbab A dan B serta diferensial total Bab 7.",
        "Menjumlahkan sumbangan galat tanpa nilai mutlak, sehingga tanda negatif mengurangi batas galat.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 propagasi galat fungsi "
        "dua peubah.",
    ),
    s(
        "Membaca galat relatif hasil",
        "Pembaca mampu menghitung galat relatif hasil dari galat relatif masukan, lalu menyatakan hasilnya dalam persen.",
        [
            "Galat relatif hasil bagi dan perkalian",
            "Pengubahan ke persen",
            "Contoh hasil bagi 20 ± 0,9 dibagi 4 ± 0,1",
        ],
        "Galat relatif hasil perkalian atau pembagian adalah jumlah galat relatif masukannya. Perkalian dengan seratus "
        "mengubahnya menjadi persen.",
        "Pertama hitung galat relatif tiap masukan, lalu jumlahkan, kemudian ubah ke persen, misalnya 4 ± 0,1 memiliki "
        "galat relatif 2,5 persen.",
        "Contoh: hasil bagi dua besaran dengan galat relatif 2,5 persen dan 2 persen memiliki galat relatif sekitar 4,5 "
        "persen. Latihan: hitung galat relatif hasil kali galat relatif 1 persen dan 3 persen.",
        "Pembahasan tidak membahas galat relatif pada pangkat; bentuk itu hanya disebut sebagai pengali pangkat.",
        "Subbab ini memakai Subbab B dan C serta galat relatif Subbab A.",
        "Menjumlahkan galat relatif sebagai pecahan lalu lupa mengubahnya ke persen.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 galat relatif.",
    ),
    s(
        "Kasus batas: galat sangat kecil dan galat yang membesar",
        "Pembaca mampu menentukan kapan galat hasil dapat diabaikan dan kapan galat justru membesar, lalu menjelaskan "
        "sebabnya.",
        [
            "Galat kecil pada fungsi yang landai",
            "Galat membesar pada fungsi yang curam",
            "Contoh kuadrat sisi 10 dengan galat 0,01",
        ],
        "Galat hasil kecil bila turunan parsialnya kecil, dan membesar bila turunannya besar. Fungsi berpangkat tinggi "
        "memperbesar galat masukan.",
        "Pertama periksa turunan parsialnya, lalu bandingkan dengan galat masukan, kemudian simpulkan besar galat hasil, "
        "misalnya luas persegi sisi 10 dengan galat 0,01 memberi batas 0,2.",
        "Contoh: luas persegi sisi 10 ± 0,01 adalah 100 dengan batas galat 0,2, sedangkan volume kubus sisi 10 memberi "
        "batas 3. Latihan: bandingkan batas galat luas dan volume untuk sisi 5 ± 0,01.",
        "Pembahasan tidak membahas galat yang berubah tanda selama pengukuran; seluruh galat dibaca sebagai batas tetap.",
        "Subbab ini memakai Subbab C dan menutup rangkaian propagasi galat.",
        "Menganggap galat hasil selalu sama besar dengan galat masukan, padahal fungsi dapat memperbesar atau "
        "memperkecilnya.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 batas galat hasil.",
    ),
)

# -*- coding: utf-8 -*-
"""bab15_c09.py — Bab 9 Buku 15: Paraboloid dan Hiperboloid sebagai Permukaan Kuadratis."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 paraboloid elips."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 penampang paraboloid."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 hiperboloid satu lembar."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 hiperboloid dua lembar."
S_05 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 paraboloid hiperbolik."
S_06 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 kasus tepi hiperboloid."

BAB = bab(
    "Paraboloid dan Hiperboloid sebagai Permukaan Kuadratis",
    "Bab ini membandingkan permukaan yang dibangun dari jumlah kuadrat bertanda sama dengan permukaan yang dibangun "
    "dari selisih kuadrat. Perbedaan tanda pada rumus menentukan bentuk penampang mendatarnya.",
    "Tanpa pembahasan permukaan berderajat tiga dan tanpa perhitungan volume benda putar; keduanya berada di luar "
    "cakupan buku pengantar ini.",
    s(
        "Paraboloid elips dan titik puncaknya",
        "Pembaca mampu menentukan titik puncak paraboloid elips, lalu menyebutkan arah bukaannya.",
        [
            "Bentuk z = x² + y² dan z = 9 − x² − y²",
            "Puncak pada titik tempat kuadrat nol",
            "Arah bukaan dari tanda ruas kanan",
        ],
        "Paraboloid elips memiliki satu peubah berderajat satu dan dua peubah berderajat dua dengan tanda sama. Titik "
        "puncaknya terletak di tempat kedua kuadrat bernilai nol.",
        "Pertama susun bentuk bakunya, lalu cari titik yang membuat kuadratnya nol, kemudian tentukan arah bukaannya, "
        "misalnya z = x² + y² berpuncak di (0, 0, 0) dan membuka ke atas.",
        "Contoh: z = x² + y² berpuncak di titik asal dan membuka ke atas, sedangkan z = 9 − x² − y² berpuncak di "
        "(0, 0, 9) dan membuka ke bawah. Latihan: tentukan puncak z = 4 − x² − y².",
        "Pembahasan tidak membahas paraboloid dengan puncak tergeser selain melalui pelengkapan kuadrat sederhana.",
        "Subbab ini memakai kerucut Bab 8 dan penampang mendatar Bab 6.",
        "Menyebut kedua paraboloid sebagai kerucut karena penampang mendatarnya sama-sama lingkaran.",
        S_01,
    ),
    s(
        "Jari-jari penampang paraboloid",
        "Pembaca mampu menghitung jari-jari penampang mendatar paraboloid pada ketinggian tertentu, lalu memeriksanya "
        "dengan titik pada permukaan.",
        [
            "Potongan z = c yang memberi x² + y² = c",
            "Jari-jari sebagai akar ketinggian",
            "Contoh z = x² + y² pada z = 9 dengan jari-jari 3",
        ],
        "Penampang mendatar paraboloid z = x² + y² pada ketinggian c adalah lingkaran berjari-jari √c. Jari-jari itu "
        "membesar lebih lambat daripada ketinggiannya.",
        "Pertama potong pada ketinggian c, lalu tarik akar ruas kanan, kemudian periksa satu titik pada lingkaran itu, "
        "misalnya z = 9 memberi jari-jari 3.",
        "Contoh: z = x² + y² pada z = 9 memberi lingkaran berjari-jari 3 yang memuat titik (3, 0, 9), sedangkan pada "
        "z = 4 jari-jarinya 2. Latihan: tentukan jari-jari penampang z = x² + y² pada z = 16.",
        "Pembahasan tidak membahas luas penampang paraboloid terpancung; luas itu memerlukan integral lipat pada "
        "Buku 19.",
        "Subbab ini memakai Subbab A dan penampang mendatar kerucut Bab 8.",
        "Menuliskan jari-jari sama dengan setengah ketinggian, padahal hubungannya berbentuk akar.",
        S_02,
    ),
    s(
        "Hiperboloid satu lembar dan penampang hiperbolanya",
        "Pembaca mampu mengenali hiperboloid satu lembar dari tandanya, lalu menyebutkan bentuk penampang tegaknya.",
        [
            "Bentuk x² + y² − z² = 1",
            "Penampang mendatar berupa lingkaran yang mengecil lalu membesar",
            "Penampang tegak berupa hiperbola",
        ],
        "Hiperboloid satu lembar memuat dua kuadrat bertanda positif dan satu bertanda negatif dengan ruas kanan satu. "
        "Penampang mendatarnya berupa lingkaran, sedangkan penampang tegaknya berupa hiperbola.",
        "Pertama periksa tanda ketiga kuadrat, lalu potong mendatar dan tegak, kemudian simpulkan bentuknya, misalnya "
        "x² + y² − z² = 1 memberi lingkaran pada tiap z dan hiperbola pada potongan tegak.",
        "Contoh: x² + y² − z² = 1 pada z = 0 memberi lingkaran jari-jari 1 dan pada z = 2 memberi jari-jari √5. "
        "Latihan: tentukan jari-jari penampang x² + y² − z² = 1 pada z = 3.",
        "Pembahasan tidak membahas garis lurus pada hiperboloid satu lembar; sifat itu memerlukan vektor dan dibahas "
        "pada Buku 22.",
        "Subbab ini memakai Subbab A dan hiperbola Buku 01 Bab 9.",
        "Menyebut permukaan ini hiperboloid dua lembar karena melihat tanda negatif tanpa memeriksa ruas kanannya.",
        S_03,
    ),
    s(
        "Hiperboloid dua lembar dan jarak antar-lembar",
        "Pembaca mampu mengenali hiperboloid dua lembar, lalu menjelaskan mengapa permukaannya terpisah menjadi dua "
        "bagian.",
        [
            "Bentuk z² − x² − y² = 1",
            "Penampang mendatar yang kosong di antara dua lembar",
            "Batas lembar pada z = ±1",
        ],
        "Hiperboloid dua lembar memuat satu kuadrat positif dan dua kuadrat negatif dengan ruas kanan satu. Penampang "
        "mendatarnya kosong pada ketinggian kecil, sehingga permukaannya terpisah menjadi dua lembar.",
        "Pertama periksa tanda kuadratnya, lalu potong pada beberapa ketinggian, kemudian tentukan ketinggian tempat "
        "penampangnya mulai ada, misalnya z² − x² − y² = 1 mulai berpenampang pada |z| ≥ 1.",
        "Contoh: z² − x² − y² = 1 memberi penampang kosong pada z = 0 dan lingkaran berjari-jari 2 pada z = √5. "
        "Latihan: tentukan jari-jari penampang z² − x² − y² = 1 pada z = 2.",
        "Pembahasan tidak membahas jarak terpendek antara dua lembar; jarak itu dibaca langsung dari batas ketinggian.",
        "Subbab ini memakai Subbab C dan penampang kosong Bab 6.",
        "Menganggap penampang kosong di antara dua lembar sebagai kekeliruan hitung.",
        S_04,
    ),
    s(
        "Paraboloid hiperbolik dan titik pelana",
        "Pembaca mampu mengenali paraboloid hiperbolik dari selisih tanda, lalu menyebutkan titik pelananya.",
        [
            "Bentuk z = x² − y²",
            "Naik pada satu arah dan turun pada arah lain",
            "Titik pelana di titik asal",
        ],
        "Paraboloid hiperbolik memuat dua kuadrat dengan tanda berlawanan dan satu peubah berderajat satu. Permukaan "
        "seperti ini naik pada satu arah dan turun pada arah lainnya, sehingga titik asalnya menjadi titik pelana.",
        "Pertama periksa tanda kedua kuadrat, lalu potong pada dua arah utama, kemudian simpulkan bentuknya, misalnya "
        "z = x² − y² naik pada arah x dan turun pada arah y.",
        "Contoh: z = x² − y² bernilai 0 di titik asal, 1 di (1, 0, 1), dan −1 di (0, 1, −1). Latihan: tentukan nilai "
        "z = x² − y² di (2, 1) dan (−1, 3).",
        "Pembahasan tidak memakai uji turunan kedua untuk memastikan titik pelana; uji itu baru muncul pada Buku 18.",
        "Subbab ini memakai Subbab A dan C serta permukaan pelana Bab 5.",
        "Menyebut titik pelana sebagai titik terendah karena nilainya nol di titik asal.",
        S_05,
    ),
    s(
        "Kasus batas: ruas kanan nol pada hiperboloid",
        "Pembaca mampu menangani hiperboloid yang ruas kanannya nol, lalu menyatakan bentuk himpunannya sebagai "
        "kerucut.",
        [
            "Ruas kanan nol yang memberi kerucut",
            "Perubahan bentuk saat ruas kanan bergeser dari nol",
            "Contoh x² + y² − z² = 0",
        ],
        "Hiperboloid dengan ruas kanan nol berubah menjadi kerucut. Pergeseran kecil ruas kanan mengubah kerucut itu "
        "menjadi hiperboloid satu lembar atau dua lembar.",
        "Pertama periksa ruas kanannya, lalu bandingkan dengan bentuk kerucut Bab 8, kemudian tentukan jenis "
        "permukaannya, misalnya x² + y² − z² = 0 adalah kerucut.",
        "Contoh: x² + y² − z² = 0 adalah kerucut, x² + y² − z² = 1 hiperboloid satu lembar, dan x² + y² − z² = −1 "
        "hiperboloid dua lembar. Latihan: sebutkan jenis x² + y² − z² = −4.",
        "Pembahasan tidak membahas pergeseran ruas kanan secara kontinu; perubahan bentuk hanya dibandingkan pada tiga "
        "nilai tanda yang berbeda.",
        "Subbab ini memakai Bab 8 dan menutup rangkaian paraboloid serta hiperboloid.",
        "Menganggap ruas kanan nol sebagai permukaan kosong, padahal himpunannya berupa kerucut.",
        S_06,
    ),
)

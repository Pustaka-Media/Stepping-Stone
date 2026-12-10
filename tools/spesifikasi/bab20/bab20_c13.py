# -*- coding: utf-8 -*-
"""bab20_c13.py — Bab 13 Buku 20: Aplikasi Luas dan Volume pada Simetri Radial."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.4 dan §15.8 aplikasi radial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5 aplikasi simetri radial."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Applications in Polar and Spherical Coordinates*."

BAB = bab(
    "Aplikasi Luas dan Volume pada Simetri Radial",
    "Bab ini menyelesaikan luas dan volume benda bermassa simetris yang sulit dievaluasi secara kartesius.",
    "Tanpa momen inersia dan tanpa pusat massa; kedua besaran itu tetap di Buku 19.",
    s(
        "Luas daerah kutub yang rumit",
        "Pembaca mampu menghitung luas daerah kutub yang rumit, lalu memilih batas sudut yang tepat.",
        [
            "Kurva dengan beberapa daun",
            "Batas sudut satu daun",
            "Contoh mawar r = 3 cos 3θ",
        ],
        "Luas daerah kutub yang rumit dihitung per daun dengan batas sudut yang sesuai. Batas satu daun ditentukan oleh titik "
        "tempat jari-jarinya kembali nol.",
        "Pertama tentukan batas satu daunnya, lalu integralkan setengah r², kemudian kalikan banyaknya daun, misalnya mawar "
        "r = 3 cos 3θ.",
        "Contoh: mawar r = 3 cos 3θ berdaun tiga memiliki luas total 9π/2. Latihan: hitung luas satu daun mawar r = 2 sin 2θ.",
        "Pembahasan tidak membahas kurva yang daunnya saling menutup; bentuknya dihitung per daun yang terpisah.",
        "Subbab ini memakai luas daerah Bab 2 dan identitas sudut ganda Buku 02 Bab 6.",
        "Mengintegralkan sepanjang 2π untuk seluruh daun, sehingga sebagian daun terhitung dua kali.",
        S1,
    ),
    s(
        "Volume benda putar radial",
        "Pembaca mampu menghitung volume benda putar radial, lalu memeriksanya dengan rumus cakram.",
        [
            "Batas r dan z pada koordinat silinder",
            "Pembandingan dengan metode cakram Buku 13",
            "Contoh benda antara z = r² dan z = 4",
        ],
        "Volume benda putar terhadap sumbu z dihitung dalam koordinat silinder dengan batas z dari permukaan bawah ke atas. "
        "Hasilnya diperiksa dengan metode cakram dari Buku 13.",
        "Pertama susun batas z dan r, lalu integralkan, kemudian periksa dengan metode cakram, misalnya benda antara z = r² dan "
        "z = 4.",
        "Contoh: benda antara z = r² dan z = 4 bervolume 8π, sama dengan hasil metode cakram. Latihan: hitung volume benda "
        "antara z = r² dan z = 9 dengan kedua cara.",
        "Pembahasan tidak membahas benda putar terhadap sumbu mendatar; bentuknya memerlukan pergeseran sumbu.",
        "Subbab ini memakai Subbab D Bab 6 dan volume cakram Buku 13 Bab 2.",
        "Memakai batas z dari 0 pada benda yang bagian bawahnya dibatasi paraboloid.",
        S2,
    ),
    s(
        "Volume irisan bola dengan bidang dan kerucut",
        "Pembaca mampu menghitung volume irisan bola, lalu memilih batas φ yang sesuai.",
        [
            "Irisan oleh bidang z = a",
            "Irisan oleh kerucut φ = α",
            "Contoh tutup bola di atas z = 1 pada bola berjari-jari 2",
        ],
        "Irisan bola oleh bidang datar menghasilkan tutup bola dengan batas ρ yang bergantung φ. Irisan oleh kerucut justru "
        "memakai batas φ tetap sehingga lebih sederhana.",
        "Pertama tentukan bentuk irisannya, lalu pilih batas yang sesuai, kemudian integralkan, misalnya tutup bola di atas "
        "z = 1.",
        "Contoh: tutup bola berjari-jari 2 di atas bidang z = 1 memiliki volume 5π/3. Latihan: hitung tutup bola berjari-jari 3 "
        "di atas z = 1 yang bernilai 28π/3.",
        "Pembahasan tidak membahas irisan oleh bidang miring; bentuknya memerlukan penggantian peubah.",
        "Subbab ini memakai Subbab D Bab 8 dan Subbab A sampai C.",
        "Memakai batas ρ konstan pada tutup bola, sehingga irisannya dihitung sebagai belahan penuh.",
        S3,
    ),
    s(
        "Luas dan volume cincin serta tabung berlubang",
        "Pembaca mampu menghitung luas dan volume benda berlubang, lalu menyatakan batas r bawahnya.",
        [
            "Cincin dengan batas r bawah positif",
            "Tabung berlubang dengan dua jari-jari",
            "Contoh cincin 1 ≤ r ≤ 3 berketebalan 2",
        ],
        "Benda berlubang bersimetri radial memakai batas r bawah positif. Batas itu menyatakan jari-jari lubangnya, bukan nol.",
        "Pertama tentukan jari-jari lubangnya, lalu susun batas r-nya, kemudian integralkan, misalnya cincin 1 ≤ r ≤ 3.",
        "Contoh: cincin 1 ≤ r ≤ 3 dengan ketebalan 2 memiliki volume 16π. Latihan: hitung volume tabung berlubang dengan "
        "jari-jari 2 dan 4 serta tinggi 3.",
        "Pembahasan tidak membahas lubang yang tidak berpusat di sumbu z; bentuknya memerlukan pergeseran koordinat.",
        "Subbab ini memakai Subbab A Bab 3 dan Subbab A Bab 9.",
        "Memakai batas r dari nol pada benda berlubang, sehingga lubangnya ikut terhitung.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan rumus bangun",
        "Pembaca mampu memeriksa hasil dengan rumus bangun, lalu menjelaskan selisih yang muncul pada irisan.",
        [
            "Perbandingan dengan bola, kerucut, dan tabung",
            "Pemeriksaan pada kasus batas",
            "Contoh tutup bola 5π/3",
        ],
        "Hasil luas dan volume diperiksa dengan rumus bangun yang sesuai. Pada irisan, pembandingnya adalah bagian bangun "
        "yang terpotong, bukan bangun penuh.",
        "Pertama tentukan bangun pembandingnya, lalu hitung dengan rumusnya, kemudian bandingkan hasilnya, misalnya tutup bola "
        "bervolume 5π/3.",
        "Contoh: tutup bola 5π/3 lebih kecil daripada volume setengah bola berjari-jari 2 sebesar 16π/3. Latihan: periksa "
        "volume irisan φ = π/4 pada bola berjari-jari 2.",
        "Pembahasan tidak membahas bangun tanpa rumus dasar; pemeriksaan memakai taksiran selang.",
        "Subbab ini memakai Subbab A sampai D dan taksiran Buku 19 Bab 6.",
        "Membandingkan irisan dengan bangun penuh, sehingga hasil yang benar tampak salah.",
        S2,
    ),
    s(
        "Kasus batas: simetri yang hanya berlaku sebagian",
        "Pembaca mampu menangani wilayah yang hanya sebagian bersimetri radial, lalu menyesuaikan batas sudutnya.",
        [
            "Seperempat dan setengah cakram",
            "Selang sudut yang terbatas",
            "Contoh seperempat cincin",
        ],
        "Wilayah yang hanya sebagian bersimetri radial tetap dapat dihitung dalam koordinat kutub dengan selang sudut "
        "terbatas. Batas jari-jarinya tidak berubah.",
        "Pertama tentukan bagian bidang yang ditempati, lalu susun selang sudutnya, kemudian integralkan, misalnya seperempat "
        "cincin.",
        "Contoh: seperempat cincin 1 ≤ r ≤ 3 pada kuadran pertama memiliki volume 4π untuk ketebalan 2. Latihan: hitung luas "
        "seperempat cakram berjari-jari 2.",
        "Pembahasan tidak membahas wilayah yang terbelah dua kuadran; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian aplikasi radial.",
        "Memakai selang sudut penuh pada seperempat wilayah, sehingga hasilnya empat kali lipat.",
        S3,
    ),
)

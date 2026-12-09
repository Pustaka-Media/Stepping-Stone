# -*- coding: utf-8 -*-
"""bab13_c03.py — Bab 3 Buku 13: Volume Benda Putar dengan Metode Cincin."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Volume Benda Putar dengan Metode Cincin",
    "Bab ini menangani daerah yang tidak menyentuh sumbu putar. Setiap potongan menjadi cincin berlubang, dan volumenya "
    "adalah selisih dua cakram.",
    s(
        "Gagasan cincin dan dua jari-jarinya",
        "Pembaca mampu menjelaskan pembentukan cincin dari daerah berlubang, lalu menuliskan kedua jari-jarinya.",
        [
            "Jari-jari luar dan jari-jari dalam",
            "Selisih luas dua cakram",
            "Contoh daerah antara y = x dan y = x²",
        ],
        "Daerah yang tidak menyentuh sumbu putar menghasilkan cincin berlubang. Volumenya adalah selisih volume cakram "
        "luar dan cakram dalam, sehingga jari-jari luar dan dalam harus ditentukan lebih dahulu.",
        "Pertama tentukan jari-jari luar, lalu jari-jari dalam, kemudian susun selisihnya, misalnya daerah antara y = x "
        "dan y = x².",
        "Contoh: daerah antara y = x dan y = x² diputar terhadap sumbu x menghasilkan cincin dengan jari-jari luar x dan "
        "jari-jari dalam x². Latihan: tentukan kedua jari-jari untuk daerah antara y = 2x dan y = x².",
        "Pembahasan tidak membahas cincin yang jari-jari dalamnya berubah perpotongan; bentuk itu dibahas pada Subbab D.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi pola dasar bab ini.",
        "Menganggap jari-jari luar dan dalam dapat dipertukarkan, sehingga volumenya menjadi negatif.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 metode cincin.",
    ),
    s(
        "Rumus dan penerapannya",
        "Pembaca mampu menerapkan rumus cincin, lalu menghitung volume untuk beberapa daerah sederhana.",
        [
            "V = π∫(R² − r²) dx",
            "Penguadratan masing-masing jari-jari",
            "Contoh daerah antara y = x dan y = x² pada [0, 1]",
        ],
        "Volume cincin dijumlahkan dari selisih luas kedua cakram. Setiap jari-jari dikuadratkan sendiri, karena selisih "
        "kuadrat tidak sama dengan kuadrat selisih.",
        "Pertama susun kedua jari-jarinya, lalu kuadratkan masing-masing, kemudian integralkan selisihnya, misalnya "
        "y = x dan y = x².",
        "Contoh: volume daerah antara y = x dan y = x² pada [0, 1] terhadap sumbu x adalah 2π/15. Latihan: hitung volume "
        "untuk daerah antara y = x dan y = x³ pada [0, 1].",
        "Pembahasan tidak membahas pemutaran terhadap garis tegak; bentuk itu dibahas pada Subbab C.",
        "Subbab ini memakai Subbab A dan menjadi rumus utama.",
        "Menghitung (R − r)² sebagai pengganti R² − r², sehingga volumenya terlalu kecil.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 rumus cincin.",
    ),
    s(
        "Pemutaran terhadap garis tegak",
        "Pembaca mampu menyesuaikan metode cincin ketika pemutaran terhadap garis tegak, lalu menentukan jari-jari "
        "terhadap garis itu.",
        [
            "Jari-jari sebagai jarak mendatar ke garis putar",
            "Integral terhadap y",
            "Contoh x = y² diputar terhadap x = −1",
        ],
        "Pemutaran terhadap garis tegak menuntut jari-jari yang diukur mendatar, sehingga integralnya disusun terhadap y. "
        "Jarak diukur dari garis putar, bukan dari sumbu y.",
        "Pertama tentukan garis putarnya, lalu susun jari-jari mendatarnya, kemudian integralkan terhadap y, misalnya "
        "x = y² terhadap x = −1.",
        "Contoh: memutar x = y² pada [0, 1] terhadap x = −1 memberi cincin dengan jari-jari luar 1 + y² dan jari-jari "
        "dalam 1. Latihan: tentukan kedua jari-jari untuk x = y² terhadap x = 2.",
        "Pembahasan tidak membahas garis putar yang memotong daerah; bentuk itu dibahas pada Bab 10.",
        "Subbab ini memakai Subbab B dan menjadi penyesuaian arah.",
        "Mengukur jari-jari dari sumbu y walaupun garis putarnya x = −1.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 cincin pada garis tegak.",
    ),
    s(
        "Daerah yang kurvanya berpotongan di dalam selang",
        "Pembaca mampu memecah perhitungan cincin ketika kurvanya berpotongan, lalu memastikan jari-jari luar dan dalam "
        "tetap benar.",
        [
            "Pertukaran posisi kurva di titik potong",
            "Pemecahan selang pada titik itu",
            "Contoh y = x² dan y = 2x",
        ],
        "Titik potong di dalam selang menukar posisi kurva, sehingga jari-jari luar dan dalam berganti. Perhitungan harus "
        "dipecah pada titik potong itu.",
        "Pertama cari titik potongnya, lalu pecah selangnya, kemudian tentukan jari-jari pada setiap bagian, misalnya "
        "y = x² dan y = 2x.",
        "Contoh: y = x² dan y = 2x berpotongan di x = 0 dan x = 2 sehingga batasnya [0, 2] tanpa pemecahan tambahan. "
        "Latihan: periksa apakah y = x² dan y = 2 − x berpotongan di dalam [0, 1].",
        "Pembahasan tidak membahas pemecahan lebih dari satu titik; polanya sama dan diulang.",
        "Subbab ini memakai Subbab B dan Bab 1 Subbab C.",
        "Memakai urutan jari-jari yang sama di seluruh selang walaupun kurvanya bertukar posisi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 cincin dengan titik potong.",
    ),
    s(
        "Perbandingan dengan metode cakram",
        "Pembaca mampu memilih antara cakram dan cincin berdasarkan letak daerah, lalu menjelaskan alasan pilihannya.",
        [
            "Cakram untuk daerah yang menyentuh sumbu",
            "Cincin untuk daerah berlubang",
            "Contoh dua daerah yang mirip",
        ],
        "Pemilihan metode bergantung pada apakah daerahnya menyentuh sumbu putar. Daerah yang menyentuh sumbu cukup "
        "memakai cakram, sedangkan daerah berlubang memerlukan cincin.",
        "Pertama periksa letak daerah terhadap sumbu, lalu pilih metodenya, kemudian susun integralnya, misalnya dua "
        "daerah yang mirip.",
        "Contoh: daerah antara y = x dan sumbu x memakai cakram, sedangkan daerah antara y = x dan y = x² memakai cincin. "
        "Latihan: pilih metode untuk daerah antara y = x² dan y = 1.",
        "Pembahasan tidak membahas pemilihan melalui metode selimut; perbandingan itu dibahas pada Bab 4.",
        "Subbab ini memakai Subbab A sampai D dan menjadi patokan pemilihan.",
        "Memakai cincin pada daerah yang menyentuh sumbu, sehingga pekerjaannya lebih panjang tanpa manfaat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 pemilihan cakram atau "
        "cincin.",
    ),
    s(
        "Kasus batas: cincin yang jari-jari dalamnya nol di satu titik",
        "Pembaca mampu menangani cincin yang jari-jari dalamnya menyusut menjadi nol di satu titik, lalu menjelaskan "
        "akibatnya pada bentuk benda.",
        [
            "Daerah yang menyinggung sumbu di satu titik",
            "Bentuk ujung yang meruncing",
            "Contoh daerah antara y = x² dan y = 0 di titik nol",
        ],
        "Bila jari-jari dalam menyusut menjadi nol di satu titik, cincinnya menjadi cakram pejal di titik itu. Rumus "
        "cincin tetap berlaku, dan bentuk ujungnya menjadi meruncing.",
        "Pertama periksa titik tempat jari-jari dalam nol, lalu tetap pakai rumus cincin, kemudian periksa bentuknya, "
        "misalnya y = x² dan sumbu x di titik nol.",
        "Contoh: jari-jari dalam nol hanya di x = 0 sehingga rumus cincin tetap sah sepanjang selang. Latihan: periksa "
        "titik tempat jari-jari dalam nol untuk daerah antara y = x² dan y = 1.",
        "Pembahasan tidak membahas bentuk yang meruncing pada seluruh selang; bentuk itu menjadi kasus cakram.",
        "Subbab ini menutup Bab 3 dan menjadi peringatan bagi Bab 10.",
        "Mengabaikan titik tempat jari-jari dalam nol, sehingga bentuk benda yang dilaporkan tidak sesuai.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 cincin menyusut.",
    ),
)

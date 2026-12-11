# -*- coding: utf-8 -*-
"""bab13_c02.py — Bab 2 Buku 13: Volume Benda Putar dengan Metode Cakram."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Volume Benda Putar dengan Metode Cakram",
    "Bab ini memutar daerah terhadap sumbu sehingga setiap potongannya berupa cakram. Volume dijumlahkan dari cakram "
    "tipis, dan jari-jari cakram itu ditentukan oleh jarak kurva ke sumbu putar.",
    s(
        "Gagasan cakram tipis dan jari-jarinya",
        "Pembaca mampu menjelaskan pembentukan cakram dari potongan tegak yang diputar, lalu menuliskan jari-jarinya.",
        [
            "Potongan tegak yang diputar menjadi cakram",
            "Jari-jari sebagai jarak kurva ke sumbu putar",
            "Contoh y = √x pada [0, 4] diputar terhadap sumbu x",
        ],
        "Potongan tegak setinggi kurva yang diputar terhadap sumbu menghasilkan cakram tipis. Jari-jarinya adalah jarak "
        "kurva ke sumbu putar, dan tebalnya adalah dx.",
        "Pertama tentukan sumbu putarnya, lalu tentukan jari-jari cakram, kemudian susun integral volumenya, misalnya "
        "y = √x.",
        "Contoh: memutar y = √x pada [0, 4] terhadap sumbu x memberi volume 8π. Latihan: tentukan jari-jari cakram untuk "
        "y = x² pada [0, 1].",
        "Pembahasan tidak membahas benda putar dengan lubang; bentuk itu dibahas pada Bab 3.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi pola dasar bab ini.",
        "Mengukur jari-jari dari titik asal, bukan dari sumbu putarnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 metode cakram.",
    ),
    s(
        "Rumus volume dan penerapannya",
        "Pembaca mampu menerapkan rumus volume cakram, lalu menghitungnya untuk beberapa kurva sederhana.",
        [
            "V = π∫y² dx",
            "Penguadratan yang wajib",
            "Contoh y = x pada [0, 2]",
        ],
        "Volume cakram dijumlahkan dari luas cakram πy² dikali tebal dx. Penguadratan jari-jari wajib, karena yang "
        "dijumlahkan adalah luas penampang, bukan tingginya.",
        "Pertama susun jari-jarinya, lalu kuadratkan, kemudian integralkan, misalnya y = x pada [0, 2].",
        "Contoh: memutar y = x pada [0, 2] terhadap sumbu x memberi volume 8π/3. Latihan: hitung volume untuk y = 2x pada "
        "[0, 1].",
        "Pembahasan tidak membahas pemutaran terhadap garis mendatar lain; bentuk itu dibahas pada Bab 3.",
        "Subbab ini memakai Subbab A dan menjadi rumus utama.",
        "Mengintegralkan jari-jari tanpa menguadratkannya, sehingga volumenya terlalu kecil.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 rumus cakram.",
    ),
    s(
        "Pemutaran terhadap sumbu y dan penyesuaian peubah",
        "Pembaca mampu menyusun integral volume ketika pemutaran dilakukan terhadap sumbu y, lalu menyesuaikan peubah "
        "integrasinya.",
        [
            "Penulisan kurva sebagai x fungsi y",
            "Rumus V = π∫x² dy",
            "Contoh x = y² pada [0, 1]",
        ],
        "Pemutaran terhadap sumbu y menuntut jari-jari dinyatakan sebagai fungsi y. Integralnya disusun terhadap y, dan "
        "batasnya juga dinyatakan dalam y.",
        "Pertama tuliskan kurvanya sebagai x fungsi y, lalu susun jari-jarinya, kemudian integralkan terhadap y, misalnya "
        "x = y².",
        "Contoh: memutar x = y² pada [0, 1] terhadap sumbu y memberi volume π/5. Latihan: hitung volume untuk x = √y pada "
        "[0, 4].",
        "Pembahasan tidak membahas kurva yang tidak dapat ditulis sebagai x fungsi y; bentuk itu memerlukan pemecahan.",
        "Subbab ini memakai Subbab B dan menjadi penyesuaian arah.",
        "Memakai rumus dx padahal pemutarannya terhadap sumbu y, sehingga peubahnya tidak sesuai.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 pemutaran terhadap sumbu y.",
    ),
    s(
        "Pemutaran terhadap garis mendatar yang bukan sumbu",
        "Pembaca mampu menghitung volume ketika sumbu putarnya garis mendatar lain, lalu menentukan jari-jari yang benar.",
        [
            "Jari-jari sebagai selisih terhadap garis putar",
            "Contoh y = √x diputar terhadap y = −1",
            "Pemeriksaan tanda jari-jari",
        ],
        "Bila sumbu putarnya bukan sumbu x, jari-jarinya menjadi jarak kurva ke garis itu. Jarak tersebut adalah selisih "
        "ordinat, dan harus tetap positif sepanjang selang.",
        "Pertama tentukan garis putarnya, lalu hitung jarak kurva ke garis itu, kemudian integralkan, misalnya y = √x "
        "terhadap y = −1.",
        "Contoh: memutar y = √x pada [0, 4] terhadap y = −1 memberi volume 68π/3. Latihan: hitung volume untuk y = x² pada "
        "[0, 1] terhadap y = −2.",
        "Pembahasan tidak membahas pemutaran terhadap garis yang memotong daerah; bentuk itu dibahas pada Bab 10.",
        "Subbab ini memakai Subbab B dan menjadi perluasan jari-jari.",
        "Memakai ordinat kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 garis putar lain.",
    ),
    s(
        "Pemeriksaan hasil melalui perbandingan volume bangun",
        "Pembaca mampu membandingkan volume hasil integral dengan volume bangun sederhana, lalu memeriksa kewajarannya.",
        [
            "Tabung pembatas sebagai pembanding",
            "Kerucut sebagai pembanding untuk kurva linear",
            "Contoh y = x pada [0, 2]",
        ],
        "Volume benda putar dapat diperiksa dengan membandingkannya terhadap tabung atau kerucut pembatas. Hasil yang "
        "berada di luar batas itu menandakan kekeliruan pada jari-jari atau batasnya.",
        "Pertama tentukan bangun pembatasnya, lalu hitung volume bangun itu, kemudian bandingkan dengan hasil, misalnya "
        "y = x pada [0, 2].",
        "Contoh: volume 8π/3 untuk y = x pada [0, 2] adalah sepertiga volume tabung pembatas 8π, sesuai bentuk "
        "kerucutnya. Latihan: periksa hasil untuk y = 2x pada [0, 1].",
        "Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil.",
        "Menerima volume yang lebih besar daripada tabung pembatas tanpa memeriksa ulang jari-jarinya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 pemeriksaan volume.",
    ),
    s(
        "Kasus batas: daerah yang menyentuh sumbu putar",
        "Pembaca mampu menangani daerah yang sebagian sisinya berimpit dengan sumbu putar, lalu memastikan cakramnya "
        "tidak berlubang.",
        [
            "Sisi daerah yang berimpit dengan sumbu",
            "Tidak adanya lubang pada cakram",
            "Contoh daerah di antara y = x dan sumbu x",
        ],
        "Bila salah satu sisi daerah berimpit dengan sumbu putar, cakramnya pejal tanpa lubang. Keadaan itu sesuai dengan "
        "rumus cakram sederhana, dan tidak memerlukan pengurangan.",
        "Pertama periksa letak sisi daerah, lalu pastikan tidak ada lubang, kemudian pakai rumus cakram, misalnya daerah "
        "antara y = x dan sumbu x.",
        "Contoh: daerah antara y = x dan sumbu x yang diputar terhadap sumbu x menghasilkan cakram pejal. Latihan: "
        "tentukan apakah daerah antara y = x dan y = 2x berlubang.",
        "Pembahasan tidak membahas daerah dengan sisi yang hanya menyinggung sumbu di satu titik; bentuk itu tetap pejal.",
        "Subbab ini menutup Bab 2 dan menjadi jembatan ke Bab 3.",
        "Memakai rumus cakram pada daerah berlubang, sehingga volumenya terlalu besar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 cakram pejal.",
    ),
)

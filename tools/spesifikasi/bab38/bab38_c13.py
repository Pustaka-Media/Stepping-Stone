# -*- coding: utf-8 -*-
"""bab38_c13.py — Bab 13 Buku 38: Aplikasi: Lintasan Terpendek dan Masalah Brakistokron."""

from _umum import bab_batas as bab, s

S1 = "MIT OpenCourseWare 18.03SC, *Notes: Brachistochrone*, masalah lintasan tercepat turun."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 panjang busur dan penerapannya."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 panjang busur."
S4 = "Paul's Online Math Notes, *Calculus — Arc Length*, perhitungan panjang busur untuk lintasan pembanding."

BAB = bab(
    "Aplikasi: Lintasan Terpendek dan Masalah Brakistokron",
    "Bab ini menyelesaikan dua masalah klasik yang melahirkan kalkulus variasi: lintasan terpendek dan lintasan tercepat turun.",
    "Pembahasan dibatasi pada dua masalah itu dengan ujung terikat. Masalah dengan gesekan dan masalah dengan beberapa benda "
    "tidak dibahas.",
    s(
        "Masalah lintasan terpendek",
        "Pembaca mampu menyelesaikan masalah lintasan terpendek antara dua titik.",
        ["Fungsional panjang busur", "Persamaan tereduksi", "Garis lurus"],
        "Masalah lintasan terpendek menuntut meminimumkan panjang busur di antara semua kurva yang menghubungkan dua titik. "
        "Persamaan Euler-Lagrange tereduksi menjadi turunan kedua nol sehingga jawabannya garis lurus.",
        "Tulis fungsionalnya, terapkan persamaan Euler-Lagrange, integrasikan dua kali, lalu sesuaikan dengan kedua titiknya.",
        "Contoh: lintasan dari (0, 0) ke (1, 1) memberi panjang √2 ≈ 1,4142, sedangkan lintasan melalui (0, 1) memberi 2. "
        "Latihan: hitung panjang lintasan parabolik y = x² yang memberi sekitar 1,4789.",
        "Pembahasan tidak membahas lintasan yang tidak dapat ditulis sebagai fungsi; grafik fungsi dipakai.",
        "Subbab ini melanjutkan masalah dasar Bab 3 dan menjadi aplikasi pertama.",
        "Menyimpulkan garis lurus tanpa memeriksa bahwa persamaan Euler-Lagrange memang tereduksi menjadi turunan kedua nol.",
        S4,
    ),
    s(
        "Rumus waktu tempuh pada brakistokron",
        "Pembaca mampu menuliskan rumus waktu tempuh masalah brakistokron.",
        ["Kekekalan energi", "Kecepatan bergantung tinggi", "Fungsional waktu"],
        "Pada brakistokron, benda meluncur tanpa gesekan dari keadaan diam sehingga kecepatannya bergantung pada akar tinggi "
        "yang sudah ditempuh. Waktu tempuh ditulis sebagai integral panjang busur dibagi kecepatan itu.",
        "Tulis kecepatannya dari kekekalan energi, susun integral waktu tempuhnya, lalu tentukan batasnya.",
        "Contoh: dengan percepatan gravitasi 9,8, waktu tempuh pada lintasan sikloide dari (0, 0) ke (π, 2) sekitar 1,0035. "
        "Latihan: tulis fungsional waktunya untuk titik ujung yang berbeda.",
        "Pembahasan tidak membahas gesekan dan putaran benda; benda dianggap partikel tanpa gesekan.",
        "Subbab ini melanjutkan fungsional panjang busur dan menjadi inti masalah kedua.",
        "Menuliskan kecepatan sebagai fungsi waktu, padahal kecepatannya bergantung tinggi.",
        S1,
    ),
    s(
        "Penyelesaian dengan identitas Beltrami",
        "Pembaca mampu menyelesaikan brakistokron dengan identitas Beltrami.",
        ["Pembobot tanpa x", "Persamaan orde satu", "Sikloide"],
        "Pembobot masalah brakistokron tidak memuat peubah bebas secara eksplisit sehingga identitas Beltrami berlaku. Penyelesaian "
        "persamaan orde satunya memberi kurva sikloide berparameter.",
        "Periksa syaratnya, terapkan identitas Beltrami, integrasikan, lalu tulis jawabannya dalam bentuk berparameter.",
        "Contoh: jawaban brakistokron adalah sikloide dengan x = t − sin t dan y = 1 − cos t untuk parameter satu. Latihan: "
        "tentukan titik ujung sikloide pada parameter π.",
        "Pembahasan tidak membahas penurunan bentuk berparameter secara panjang; hasilnya dipakai.",
        "Subbab ini melanjutkan Subbab B dan identitas Beltrami Bab 5.",
        "Memakai persamaan Euler-Lagrange secara langsung sehingga persamaannya tidak terpisah.",
        S2,
    ),
    s(
        "Membandingkan waktu tempuh beberapa lintasan",
        "Pembaca mampu membandingkan waktu tempuh beberapa lintasan pembanding.",
        ["Garis lurus", "Lintasan patah", "Pendekatan berhingga"],
        "Perbandingan waktu tempuh menunjukkan bahwa garis lurus bukan lintasan tercepat, meskipun lintasan terpendek. Lintasan "
        "yang lebih curam di awal memberi kecepatan lebih besar sehingga waktunya lebih singkat.",
        "Hitung waktu tempuh beberapa lintasan, bandingkan hasilnya, lalu jelaskan mengapa lintasan terpendek bukan tercepat.",
        "Contoh: garis lurus dari (0, 0) ke (π, 2) memerlukan waktu sekitar 1,1896, sedangkan sikloide hanya sekitar 1,0035. "
        "Latihan: hitung waktu untuk lintasan patah dengan satu titik antara.",
        "Pembahasan tidak membahas bukti bahwa sikloide benar-benar tercepat; perbandingan nilai dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi pemeriksaan hasil.",
        "Menganggap lintasan terpendek selalu memberi waktu tercepat.",
        S3,
    ),
    s(
        "Pelajaran dari dua masalah klasik",
        "Pembaca mampu menyimpulkan pelajaran dari kedua masalah klasik.",
        ["Ukuran menentukan jawaban", "Peran pembobot", "Generalisasi"],
        "Kedua masalah memakai lintasan yang sama-sama menghubungkan dua titik, tetapi ukuran yang berbeda memberi jawaban "
        "berbeda. Pembobot fungsionalnya, bukan letak titik ujungnya, yang menentukan bentuk jawaban.",
        "Bandingkan kedua pembobotnya, hubungkan dengan bentuk jawabannya, lalu susun kesimpulannya.",
        "Contoh: pembobot panjang busur memberi garis lurus, sedangkan pembobot waktu memberi sikloide. Latihan: sebutkan satu "
        "ukuran lain yang mungkin dan dugaan bentuk jawabannya.",
        "Pembahasan tidak membahas masalah dengan ukuran gabungan; dua ukuran tunggal dipakai.",
        "Subbab ini menutup Bab 13 dan menyambung ke prinsip aksi Bab 14.",
        "Menganggap bentuk jawaban ditentukan oleh letak titik ujung saja.",
        S1,
    ),
)

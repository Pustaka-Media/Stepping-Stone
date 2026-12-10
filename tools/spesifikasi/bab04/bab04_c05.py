# -*- coding: utf-8 -*-
"""bab04_c05.py — Bab 5 Buku 04: Aturan Hasil Bagi dan Turunan Fungsi Rasional."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Aturan Hasil Bagi dan Turunan Fungsi Rasional",
    "Bab ini menambahkan aturan terakhir yang diperlukan sebelum seluruh aturan dasar lengkap, yaitu aturan hasil "
    "bagi. Kesulitan utamanya bukan pada bentuk aturannya, melainkan pada penandaan pembilang dan penyebut serta "
    "tanda kurang yang mudah tertukar.",
    s(
        "Aturan hasil bagi dua fungsi",
        "Pembaca mampu menurunkan hasil bagi dua fungsi dengan aturan hasil bagi, lalu memeriksa urutan sukunya.",
        [
            "Bentuk (f/g)′ = (f′ g − f g′)/g²",
            "Urutan suku yang tidak boleh dibalik karena memengaruhi tanda",
            "Contoh y = (3x² + 1)/(x − 2) di x = 3 yang memberi −3",
        ],
        "Aturan hasil bagi menyatakan bahwa turunan hasil bagi memuat pembilang f′g − fg′ dan penyebut g². Urutan "
        "suku pada pembilang menentukan tanda hasilnya.",
        "Pertama tandai pembilang dan penyebut, lalu hitung turunan masing-masing, kemudian susun pembilang barunya, "
        "misalnya (3x² + 1)/(x − 2) memberi ((6x)(x − 2) − (3x² + 1)(1))/(x − 2)².",
        "Contoh: y = (3x² + 1)/(x − 2) mempunyai y′(3) = (18 · 1 − 28)/1 = −3. Latihan: turunkan "
        "y = (x + 1)/(x − 1) dan hitung nilainya di x = 2.",
        "Pembahasan memakai aturan hasil bagi sebagai aturan hafalan; pembuktiannya melalui definisi limit tidak "
        "dituntut dan menjadi bahan Buku 39.",
        "Subbab ini memakai aturan hasil kali Bab 3 Subbab B sebagai pembanding dan menjadi dasar Subbab B sampai E.",
        "Membalik urutan suku pembilang, sehingga tanda hasil turunannya selalu berlawanan dengan yang seharusnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.2 aturan hasil bagi.",
    ),
    s(
        "Menurunkan fungsi rasional langkah demi langkah",
        "Pembaca mampu menurunkan fungsi rasional secara bertahap, mulai dari penandaan bagian sampai "
        "penyederhanaan hasil.",
        [
            "Urutan empat langkah: tandai, turunkan, susun, sederhanakan",
            "Pemeriksaan tanda dan derajat pembilang hasil",
            "Contoh y = (x² + 1)/(x + 1)",
        ],
        "Fungsi rasional adalah hasil bagi dua polinomial. Penurunannya memakai aturan hasil bagi, lalu hasilnya "
        "disederhanakan tanpa mengubah nilainya.",
        "Pertama tandai pembilang dan penyebut, lalu turunkan keduanya, kemudian susun pembilang baru dan "
        "sederhanakan, misalnya (x² + 1)/(x + 1) memberi (x² + 2x − 1)/(x + 1)².",
        "Contoh: y = (x² + 1)/(x + 1) mempunyai y′(1) = (1 + 2 − 1)/4 = 0,5. Latihan: turunkan y = (x² − 4)/(x + 2) "
        "dan jelaskan hasilnya.",
        "Pembahasan tidak membahas penyederhanaan yang mengubah domain fungsi; keadaan itu sudah dibahas pada Buku "
        "06 Bab 14 dan tidak diulang.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Menyederhanakan hasil dengan membagi pembilang dan penyebut tanpa memfaktorkan lebih dahulu, sehingga "
        "bentuknya tidak lagi setara.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.3 turunan fungsi rasional.",
    ),
    s(
        "Menyederhanakan fungsi rasional sebelum dan sesudah diturunkan",
        "Pembaca mampu membandingkan hasil penurunan sebelum dan sesudah penyederhanaan, lalu menjelaskan kapan "
        "urutan itu menguntungkan.",
        [
            "Penyederhanaan lebih dahulu ketika ada faktor sekutu",
            "Penyederhanaan sesudah penurunan ketika pembilang atau penyebut berupa hasil kali",
            "Contoh y = (x² − 1)/(x − 1) yang menyederhana menjadi x + 1",
        ],
        "Penyederhanaan sebelum penurunan menghilangkan faktor sekutu sehingga aturan yang dipakai menjadi lebih "
        "sederhana. Penyederhanaan sesudah penurunan dipakai ketika faktor sekutu baru muncul pada hasil.",
        "Pertama periksa apakah ada faktor sekutu, lalu pilih urutan penyederhanaan, kemudian periksa hasilnya pada "
        "satu titik, misalnya (x² − 1)/(x − 1) menjadi x + 1 dengan turunan 1.",
        "Contoh: y = (x² − 1)/(x − 1) sama dengan x + 1 untuk x ≠ 1, sehingga turunannya 1 di mana pun kecuali di "
        "x = 1. Latihan: bandingkan kedua urutan untuk y = (x² − 9)/(x − 3).",
        "Pembahasan tidak membahas hilangnya titik terlarang setelah penyederhanaan; keadaan itu sudah dibahas pada "
        "Buku 06 Bab 14.",
        "Subbab ini memakai Subbab B dan menjadi bahan pemeriksaan Bab 17.",
        "Menyederhanakan dengan menghapus faktor sekutu lalu melupakan titik yang hilang dari domain.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.6 penyederhanaan sebelum penurunan.",
    ),
    s(
        "Hasil bagi yang pembilang atau penyebutnya berupa komposisi",
        "Pembaca mampu menurunkan hasil bagi yang salah satu bagiannya berupa komposisi, lalu menyusun urutan aturan "
        "yang dipakai.",
        [
            "Penggabungan aturan hasil bagi dengan aturan rantai",
            "Urutan kerja: bagian dalam, bagian luar, lalu aturan hasil bagi",
            "Contoh y = √(x² + 1)/(x + 2)",
        ],
        "Hasil bagi berkemposisi adalah hasil bagi yang pembilang atau penyebutnya memuat fungsi komposisi. "
        "Penurunannya menuntut aturan rantai di dalam aturan hasil bagi.",
        "Pertama turunkan pembilangnya dengan aturan rantai, lalu turunkan penyebutnya, kemudian susun aturan hasil "
        "bagi, misalnya √(x² + 1) memberi x/√(x² + 1).",
        "Contoh: y = √(x² + 1)/(x + 2) mempunyai pembilang baru x(x + 2)/√(x² + 1) − √(x² + 1). Latihan: turunkan "
        "y = (x + 1)/√(x − 1).",
        "Pembahasan berbatas pada dua lapisan; hasil bagi dengan komposisi tiga lapis dikerjakan dengan pola yang "
        "sama pada Bab 15.",
        "Subbab ini memakai Bab 3 Subbab D dan menjadi bahan Bab 15.",
        "Menurunkan pembilang komposisi tanpa aturan rantai, sehingga hasilnya kehilangan faktor turunan bagian "
        "dalamnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.4 hasil bagi dengan "
        "komposisi.",
    ),
    s(
        "Kasus batas: titik lubang terhapuskan pada grafik fungsi rasional",
        "Pembaca mampu menunjukkan bahwa penyederhanaan fungsi rasional menghapus satu titik dari domain, lalu "
        "menjelaskan akibatnya pada turunan.",
        [
            "Contoh y = (x² − 1)/(x − 1) yang tidak terdefinisi di x = 1",
            "Turunan bentuk sederhana yang tetap berlaku di semua titik kecuali titik itu",
            "Perbedaan nilai fungsi dan nilai batas di titik lubang",
        ],
        "Titik lubang adalah titik yang hilang dari domain setelah penyederhanaan, walaupun batas fungsinya di titik "
        "itu berhingga. Turunan bentuk sederhana berlaku di semua titik lain, tetapi tidak di titik lubang itu.",
        "Pertama catat titik yang membuat penyebut nol sebelum penyederhanaan, lalu sederhanakan, kemudian periksa "
        "turunan di titik itu, misalnya (x² − 1)/(x − 1) mempunyai lubang di x = 1.",
        "Contoh: y = (x² − 1)/(x − 1) berbentuk garis y = x + 1 dengan lubang di (1, 2), sehingga turunannya 1 di "
        "semua x ≠ 1. Latihan: periksa titik lubang pada y = (x² − 4)/(x − 2).",
        "Pembahasan berhenti pada pengenalan keadaan itu; penggambarannya dibahas pada Buku 06 Bab 14.",
        "Subbab ini menutup Bab 5 dan menegaskan bahwa penyederhanaan tidak mengubah domain asal.",
        "Melaporkan turunan berlaku di titik lubang karena bentuk sederhananya terdefinisi di sana.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.6 titik lubang pada fungsi rasional.",
    ),
)

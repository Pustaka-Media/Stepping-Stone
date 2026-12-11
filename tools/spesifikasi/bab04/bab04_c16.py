# -*- coding: utf-8 -*-
"""bab04_c16.py — Bab 16 Buku 04: Menyederhanakan Bentuk Sebelum Menurunkan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Menyederhanakan Bentuk Sebelum Menurunkan",
    "Bab ini membahas penyederhanaan sebagai keputusan strategis, bukan sebagai pekerjaan tambahan. Penyederhanaan "
    "yang tepat memangkas setengah pekerjaan, sedangkan penyederhanaan yang salah mengubah fungsi yang sedang "
    "diturunkan.",
    s(
        "Menguraikan hasil kali dan membagi suku per suku",
        "Pembaca mampu memilih antara memakai aturan hasil kali dan menguraikan lebih dahulu, lalu menjelaskan "
        "keuntungan masing-masing pada contoh konkret.",
        [
            "Penguraian hasil kali polinomial yang menghilangkan aturan hasil kali",
            "Perbandingan panjang pekerjaan kedua cara",
            "Contoh y = (x + 1)(x² + 2) dan y = (x + 1)³",
        ],
        "Penguraian hasil kali mengubah perkalian menjadi penjumlahan suku, sehingga aturan hasil kali tidak lagi "
        "diperlukan. Cara ini menguntungkan untuk hasil kali polinomial, tetapi tidak untuk pangkat tinggi.",
        "Pertama periksa apakah hasil kalinya dapat diuraikan dengan mudah, lalu bandingkan dengan penggunaan aturan "
        "hasil kali, kemudian pilih yang lebih singkat, misalnya (x + 1)(x² + 2) menjadi x³ + x² + 2x + 2.",
        "Contoh: y = (x + 1)(x² + 2) lebih singkat diuraikan menjadi x³ + x² + 2x + 2 dengan turunan 3x² + 2x + 2. "
        "Latihan: pilih cara tercepat untuk y = (x + 2)(x − 3).",
        "Pembahasan tidak membahas penguraian pangkat tinggi; untuk (x + 1)^20 aturan rantai jelas lebih singkat dan "
        "hal itu sudah dibahas pada Bab 15.",
        "Subbab ini memakai aturan hasil kali Bab 3 dan menjadi dasar Subbab B sampai E.",
        "Menguraikan pangkat tinggi hanya karena ingin menghindari aturan rantai, sehingga pekerjaannya menjadi jauh "
        "lebih panjang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 penyederhanaan hasil "
        "kali.",
    ),
    s(
        "Memfaktorkan dan membatalkan faktor sekutu",
        "Pembaca mampu memfaktorkan pembilang dan penyebut lebih dahulu, lalu membatalkan faktor sekutu sebelum "
        "menurunkan.",
        [
            "Pemfaktoran sebagai cara menghindari aturan hasil bagi yang panjang",
            "Pencatatan titik yang hilang setelah pembatalan",
            "Contoh y = (x² − 4)/(x − 2)",
        ],
        "Pembatalan faktor sekutu mengubah hasil bagi menjadi bentuk yang lebih sederhana. Titik yang hilang akibat "
        "pembatalan tetap harus dicatat karena domain aslinya tidak berubah.",
        "Pertama faktorkan kedua bagian, lalu batalkan faktor yang sama, kemudian catat titik yang hilang, misalnya "
        "(x² − 4)/(x − 2) menjadi x + 2 dengan catatan x ≠ 2.",
        "Contoh: y = (x² − 4)/(x − 2) sama dengan x + 2 untuk x ≠ 2 sehingga turunannya 1 di semua titik itu. Latihan: "
        "sederhanakan lebih dahulu y = (x² − 9)/(x + 3).",
        "Pembahasan tidak mengulang penggolongan titik lubang yang sudah dibahas pada Bab 5 Subbab E dan Buku 06 Bab "
        "14.",
        "Subbab ini memakai pemfaktoran Buku 01 Bab 6 dan menjadi bahan Subbab C.",
        "Membatalkan faktor sekutu tanpa mencatat titik yang hilang, sehingga turunan dilaporkan berlaku di titik yang "
        "tidak termasuk domain.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.1 pemfaktoran sebelum penurunan.",
    ),
    s(
        "Menulis ulang akar dan pangkat sebagai pangkat pecahan",
        "Pembaca mampu menulis ulang bentuk akar dan bentuk pecahan bersarang sebagai pangkat, lalu menurunkannya "
        "dengan aturan pangkat.",
        [
            "Penulisan √x sebagai x^{1/2} dan 1/√x sebagai x^{−1/2}",
            "Keuntungan: aturan pangkat menggantikan aturan hasil bagi dan akar",
            "Contoh y = x√x dan y = 1/∛x",
        ],
        "Penulisan ulang sebagai pangkat mengubah akar dan pecahan menjadi satu bentuk yang ditangani aturan pangkat. "
        "Cara ini mengurangi jumlah aturan yang harus dipakai pada satu soal.",
        "Pertama ubah setiap akar dan pecahan menjadi pangkat, lalu gabungkan pangkatnya, kemudian turunkan, misalnya "
        "x√x menjadi x^{3/2} dengan turunan 1,5x^{1/2}.",
        "Contoh: y = x√x diturunkan menjadi 1,5√x, dan y = 1/∛x menjadi −(1/3)x^{−4/3}. Latihan: turunkan "
        "y = √x/x² dengan cara ini.",
        "Pembahasan tidak membahas pangkat tak rasional yang memerlukan logaritma; keadaan itu sudah dibahas pada Bab 9 "
        "dan Bab 15.",
        "Subbab ini memakai aturan pangkat Bab 2 Subbab C dan menjadi bahan Subbab D.",
        "Mengubah akar menjadi pangkat tetapi lupa mengubah batas domainnya, sehingga hasilnya dipakai di titik yang "
        "tidak sah.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.2 penulisan ulang sebagai pangkat.",
    ),
    s(
        "Kapan penyederhanaan tidak dianjurkan",
        "Pembaca mampu mengenali keadaan ketika penyederhanaan justru memperpanjang pekerjaan, lalu memilih menurunkan "
        "langsung.",
        [
            "Contoh bentuk yang sudah paling sederhana untuk penurunan",
            "Penyederhanaan yang menghilangkan struktur sehingga aturan menjadi tidak jelas",
            "Contoh y = ln(x) + ln(x²) yang lebih singkat disederhanakan lebih dahulu",
        ],
        "Penyederhanaan tidak selalu menguntungkan. Pada sebagian bentuk, penurunan langsung lebih singkat dan lebih "
        "sedikit berisiko keliru.",
        "Pertama perkirakan panjang pekerjaan kedua jalur, lalu pilih yang lebih pendek, kemudian periksa hasilnya pada "
        "satu titik, misalnya ln x + ln x² disederhanakan menjadi 3 ln x sehingga turunannya 3/x.",
        "Contoh: y = ln x + ln x² disederhanakan menjadi 3 ln x sehingga turunannya 3/x, jauh lebih singkat daripada "
        "menurunkan dua suku. Latihan: tentukan jalur tercepat untuk y = e^x e^{2x}.",
        "Pembahasan hanya memberi patokan praktis; tidak ada aturan mutlak karena pilihan bergantung pada bentuk "
        "fungsinya.",
        "Subbab ini memakai Subbab A sampai C dan menjadi bahan pemeriksaan Bab 17.",
        "Menyederhanakan secara berlebihan sampai struktur fungsinya hilang, sehingga aturan yang dipakai tidak lagi "
        "sesuai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 batas penyederhanaan "
        "yang berguna.",
    ),
    s(
        "Kasus batas: penyederhanaan yang mengubah domain fungsi",
        "Pembaca mampu menemukan penyederhanaan yang mengubah domain, lalu menjelaskan cara mencatatnya pada hasil "
        "turunan.",
        [
            "Contoh ln(x²) yang disederhanakan menjadi 2 ln x padahal domainnya berbeda",
            "Contoh √(x²) yang disederhanakan menjadi x padahal nilainya |x|",
            "Pencatatan domain sebagai bagian hasil",
        ],
        "Penyederhanaan yang mengubah domain adalah penyederhanaan yang sah secara aljabar pada sebagian domain, tetapi "
        "tidak pada seluruh domain aslinya. Penyederhanaan semacam itu harus disertai catatan batasnya.",
        "Pertama tentukan domain bentuk asli, lalu tentukan domain bentuk sederhana, kemudian bandingkan keduanya, "
        "misalnya ln(x²) berdomain x ≠ 0 sedangkan 2 ln x hanya x > 0.",
        "Contoh: √(x²) sama dengan |x|, bukan x, sehingga penyederhanaan menjadi x hanya sah untuk x ≥ 0. Latihan: "
        "periksa penyederhanaan ln(x³) menjadi 3 ln x.",
        "Pembahasan berhenti pada pencatatan domain; penggolongan fungsi yang rumit domainnya sudah dibahas pada Buku "
        "01 dan Buku 06.",
        "Subbab ini menutup Bab 16 dan menjadi peringatan bagi Bab 18.",
        "Menyederhanakan ln(x²) menjadi 2 ln x tanpa catatan, sehingga hasil turunannya dipakai di luar domain yang "
        "sah.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 penyederhanaan yang mengubah domain.",
    ),
)

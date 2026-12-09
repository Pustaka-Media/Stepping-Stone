# -*- coding: utf-8 -*-
"""bab10_c02.py — Bab 2 Buku 10: Jumlah Riemann Kiri, Kanan, dan Tengah."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Jumlah Riemann Kiri, Kanan, dan Tengah",
    "Bab ini memberi nama dan notasi pada gagasan Bab 1. Tiga pilihan titik sampel dibandingkan, lalu dipakai "
    "untuk membaca ketelitian taksiran secara kualitatif.",
    s(
        "Notasi jumlah Riemann dan tiga pilihan titik sampel",
        "Pembaca mampu menuliskan jumlah Riemann dengan notasi sigma, lalu menyebutkan tiga pilihan titik sampel "
        "yang lazim.",
        [
            "Lebar potongan Δx dan titik sampel xᵢ*",
            "Pilihan kiri, kanan, dan tengah",
            "Contoh penulisan jumlah Riemann untuk y = x² di [0, 1]",
        ],
        "Jumlah Riemann menjumlahkan hasil kali tinggi fungsi di titik sampel dengan lebar potongan. Notasi sigma "
        "menuliskan penjumlahan itu secara ringkas dan dapat diperiksa suku demi suku.",
        "Pertama tetapkan banyak potongan n, lalu tentukan lebar Δx dan titik sampelnya, kemudian tuliskan "
        "jumlahnya, misalnya n = 4 pada [0, 1] memberi Δx = 0,25.",
        "Contoh: untuk y = x² di [0, 1] dengan n = 4, jumlah kiri bernilai 0,21875 dan jumlah kanan 0,46875. "
        "Latihan: tuliskan jumlah tengah untuk n = 4.",
        "Pembahasan belum memakai batas n menuju tak hingga; batas itu baru dibahas pada Bab 3.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi dasar Bab 3.",
        "Menukar lebar potongan dengan banyaknya potongan, sehingga jumlahnya menjadi n kali terlalu besar.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 notasi jumlah "
        "Riemann.",
    ),
    s(
        "Jumlah kiri dan kanan pada fungsi naik dan turun",
        "Pembaca mampu menentukan mana di antara jumlah kiri dan kanan yang menjadi taksiran bawah pada fungsi naik "
        "atau turun, lalu menjelaskan alasannya.",
        [
            "Fungsi naik: kiri bawah, kanan atas",
            "Fungsi turun: kiri atas, kanan bawah",
            "Contoh pada x² dan pada 1 − x",
        ],
        "Posisi ujung potongan menentukan apakah tingginya menjadi yang terkecil atau terbesar. Pada fungsi naik, "
        "ujung kiri selalu yang terendah; pada fungsi turun, kebalikannya.",
        "Pertama tentukan arah fungsi, lalu pilih ujung yang memberi tinggi terkecil, kemudian bandingkan kedua "
        "jumlahnya, misalnya x² memakai ujung kiri untuk taksiran bawah.",
        "Contoh: pada y = 1 − x di [0, 1] dengan n = 4, jumlah kiri 0,625 dan jumlah kanan 0,375, sedangkan luas "
        "sebenarnya 0,5. Latihan: tentukan jumlah kiri dan kanan untuk y = x³.",
        "Pembahasan tidak membahas fungsi yang naik lalu turun pada satu selang; fungsi semacam itu dipecah pada "
        "Subbab D.",
        "Subbab ini memakai Subbab A dan menjadi gagasan pengapitan yang dipakai pada Bab 5.",
        "Menganggap jumlah kiri selalu taksiran bawah, padahal pada fungsi turun kedudukannya terbalik.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.1 jumlah kiri dan kanan.",
    ),
    s(
        "Jumlah tengah dan ketelitiannya yang lebih baik",
        "Pembaca mampu menghitung jumlah tengah, lalu membandingkan ketelitiannya dengan jumlah kiri dan kanan pada "
        "contoh yang sama.",
        [
            "Titik sampel di tengah potongan",
            "Kelebihan dan kekurangan yang saling meniadakan",
            "Contoh jumlah tengah untuk y = x² di [0, 1]",
        ],
        "Titik tengah potongan memberi tinggi yang mewakili nilai rata-rata pada potongan itu, sehingga kelebihan di "
        "satu bagian menutup kekurangan di bagian lain. Hasilnya biasanya lebih dekat ke nilai sebenarnya.",
        "Pertama tentukan titik tengah setiap potongan, lalu hitung jumlahnya, kemudian bandingkan dengan jumlah "
        "kiri dan kanan, misalnya y = x² dengan n = 4.",
        "Contoh: pada y = x² di [0, 1] dengan n = 4, jumlah tengah sekitar 0,328125, jauh lebih dekat ke 1/3 "
        "daripada kedua jumlah lainnya. Latihan: hitung jumlah tengah untuk n = 2.",
        "Pembahasan belum memberi taksiran galat; batas galat dibahas pada Bab 15 dan Bab 16.",
        "Subbab ini memakai Subbab A dan menjadi dasar aturan titik tengah pada Bab 15.",
        "Menganggap jumlah tengah selalu tepat, sehingga tidak ada pemeriksaan tambahan yang dilakukan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.2 jumlah tengah.",
    ),
    s(
        "Fungsi yang berubah arah di dalam selang",
        "Pembaca mampu memecah selang ketika fungsinya berubah arah, lalu menyusun jumlah Riemann pada setiap bagian.",
        [
            "Titik balik sebagai titik pemecah",
            "Penjumlahan hasil kedua bagian",
            "Contoh fungsi yang naik lalu turun",
        ],
        "Fungsi yang berubah arah di dalam selang tidak memiliki satu ujung yang selalu memberi taksiran bawah. "
        "Selangnya dipecah di titik balik, lalu setiap bagian dijumlahkan.",
        "Pertama cari titik baliknya, lalu pecah selang di titik itu, kemudian jumlahkan hasil kedua bagian, "
        "misalnya fungsi yang naik lalu turun pada [0, 2].",
        "Contoh: pada selang yang memuat puncak, jumlah kiri bagian pertama menjadi taksiran bawah dan bagian kedua "
        "menjadi taksiran atas. Latihan: pecah selang untuk fungsi dengan titik balik di x = 1.",
        "Pembahasan tidak membahas fungsi dengan banyak titik balik; fungsi semacam itu dipecah dengan pola yang "
        "sama.",
        "Subbab ini memakai Subbab B dan menjadi peringatan bagi Bab 12.",
        "Memakai satu jenis jumlah untuk seluruh selang yang berubah arah, sehingga pengapitan luas tidak berlaku.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.1 fungsi berubah arah.",
    ),
    s(
        "Memilih banyak potongan untuk ketelitian yang ditargetkan",
        "Pembaca mampu memperkirakan banyak potongan yang diperlukan untuk mencapai ketelitian tertentu, lalu "
        "memeriksanya dengan selisih dua taksiran berurutan.",
        [
            "Selisih dua taksiran berurutan sebagai ukuran ketelitian",
            "Penggandaan potongan dan penyusutan selisih",
            "Contoh ketelitian 0,01 pada y = x²",
        ],
        "Ketelitian taksiran diperiksa dengan membandingkan dua banyak potongan berurutan. Bila selisihnya sudah di "
        "bawah target, taksiran itu memadai untuk keperluan praktis.",
        "Pertama hitung taksiran untuk n dan 2n, lalu hitung selisihnya, kemudian gandakan lagi bila belum mencapai "
        "target, misalnya n = 8 dan n = 16 pada x².",
        "Contoh: pada y = x² di [0, 1] selisih jumlah tengah antara n = 4 dan n = 8 sudah di bawah 0,01. Latihan: "
        "tentukan selisih antara n = 8 dan n = 16.",
        "Pembahasan tidak memberi batas galat yang dijamin; batas itu dibahas pada Bab 16.",
        "Subbab ini memakai Subbab C dan menjadi pratinjau bab integrasi numerik.",
        "Mengandalkan banyak potongan tanpa menghitung selisih, sehingga ketelitiannya tidak pernah diperiksa.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.1 pemilihan banyak potongan.",
    ),
)

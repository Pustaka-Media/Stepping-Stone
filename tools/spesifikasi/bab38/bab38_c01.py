# -*- coding: utf-8 -*-
"""bab38_c01.py — Bab 1 Buku 38: Pengantar Kalkulus Variasi: Masalah Optimalitas Fungsi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan optimasi fungsi sebagai pembanding."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan soal optimasi lintasan."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Optimization*, optimasi satu peubah sebagai titik tolak."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Calculus of Variations*, pengantar masalah variasi."

BAB = bab(
    "Pengantar Kalkulus Variasi: Masalah Optimalitas Fungsi",
    "Bab ini mengubah pertanyaan optimal dari mencari satu angka menjadi mencari sebuah fungsi utuh, lalu memperkenalkan bentuk "
    "masalah yang akan dibahas sepanjang buku.",
    "Pembahasan dibatasi pada gambaran umum dan contoh pembanding. Penurunan persamaan Euler-Lagrange dilakukan pada Bab 4.",
    s(
        "Dari angka ke fungsi",
        "Pembaca mampu menjelaskan pergeseran pertanyaan optimal dari mencari angka ke mencari fungsi.",
        ["Peubah bebas tunggal", "Fungsi sebagai jawaban", "Ruang jawaban yang luas"],
        "Pada optimasi biasa, jawabannya berupa satu atau beberapa angka. Pada kalkulus variasi, jawabannya berupa fungsi utuh "
        "sehingga ruang kemungkinan jawabannya jauh lebih luas dan tidak dapat disusun sebagai daftar.",
        "Bandingkan dua pertanyaan, tandai jenis jawabannya, lalu jelaskan mengapa daftar jawaban tidak dapat disusun.",
        "Contoh: memilih panjang pagar bersifat optimasi angka, sedangkan memilih bentuk lintasan bersifat variasi fungsi. "
        "Latihan: golongkan pertanyaan tentang bentuk talang air yang menampung paling banyak.",
        "Pembahasan tidak membahas teori ruang fungsi secara formal; gambaran intuitif dipakai.",
        "Subbab ini melanjutkan optimasi Buku 05 dan Buku 18 serta membuka cara pandang baru.",
        "Menganggap jawaban variasi dapat dicari dengan mencoba beberapa fungsi saja.",
        S4,
    ),
    s(
        "Bentuk umum masalah variasi",
        "Pembaca mampu menuliskan bentuk umum masalah variasi yang dipakai buku ini.",
        ["Integral fungsional", "Fungsi pembobot", "Batas tetap"],
        "Masalah variasi buku ini berbentuk pencarian fungsi yang membuat integral suatu pembobot menjadi minimum atau maksimum. "
        "Pembobotnya bergantung pada peubah bebas, fungsinya, dan turunannya.",
        "Tentukan pembobotnya, tulis integralnya, tetapkan batasnya, lalu nyatakan masalahnya sebagai pencarian fungsi.",
        "Contoh: panjang busur lintasan ditulis sebagai integral akar satu tambah kuadrat turunan. Latihan: tulis ukuran luas "
        "permukaan putaran sebagai integral fungsional.",
        "Pembahasan tidak membahas fungsional yang memuat turunan tinggi; bentuk orde satu dipakai sampai Bab 11.",
        "Subbab ini melanjutkan Subbab A dan menjadi kerangka seluruh buku.",
        "Menuliskan integral tanpa menyebut fungsi pembobotnya sehingga masalahnya tidak jelas.",
        S1,
    ),
    s(
        "Contoh pembanding: optimasi satu peubah",
        "Pembaca mampu membandingkan masalah variasi dengan optimasi satu peubah.",
        ["Turunan nol", "Titik kritis", "Perbedaan syarat"],
        "Pada optimasi satu peubah, syarat perlu adalah turunan pertama nol. Pada masalah variasi, syarat serupa berupa persamaan "
        "diferensial yang harus dipenuhi seluruh fungsi, bukan hanya satu titik.",
        "Selesaikan satu contoh optimasi biasa, bandingkan syaratnya dengan masalah variasi, lalu catat perbedaannya.",
        "Contoh: meminimumkan x² cukup dengan turunan nol di satu titik, sedangkan meminimumkan panjang lintasan menuntut "
        "persamaan untuk seluruh lintasan. Latihan: bandingkan untuk kasus memilih tinggi tabung.",
        "Pembahasan tidak mengulang teknik optimasi Buku 05; hanya perbandingannya yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi jembatan dari materi sebelumnya.",
        "Menerapkan syarat turunan nol pada fungsi pembobot, bukan pada integral fungsionalnya.",
        S3,
    ),
    s(
        "Mengapa masalah ini penting",
        "Pembaca mampu menjelaskan kegunaan kalkulus variasi pada bidang lain.",
        ["Lintasan terpendek", "Prinsip fisika", "Bentuk permukaan"],
        "Kalkulus variasi dipakai untuk mencari lintasan terpendek, menurunkan prinsip fisika, dan menentukan bentuk permukaan "
        "yang paling efisien. Sebagian besar hukum fisika klasik dapat ditulis sebagai pencarian nilai stasioner.",
        "Sebutkan satu contoh dari tiap bidang, hubungkan dengan bentuk umum masalah, lalu catat kegunaannya.",
        "Contoh: bentuk tali yang menggantung dan lintasan tercepat turun keduanya merupakan masalah variasi. Latihan: sebutkan "
        "satu contoh dari bidang teknik.",
        "Pembahasan tidak membahas penurunan hukum fisika secara rinci; contoh pemakaian yang ditunjukkan.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan contoh Bab 13 dan Bab 14.",
        "Menganggap kalkulus variasi hanya soal geometri sehingga contoh fisiknya terlewat.",
        S2,
    ),
    s(
        "Syarat batas pada masalah variasi",
        "Pembaca mampu menjelaskan peran syarat batas pada masalah variasi.",
        ["Ujung terikat", "Ujung bebas", "Pengaruh pada jawaban"],
        "Jawaban masalah variasi bergantung pada syarat di kedua ujungnya. Ujung yang terikat menetapkan nilai fungsi, sedangkan "
        "ujung bebas menuntut syarat tambahan yang dibahas pada Bab 8.",
        "Tentukan status tiap ujungnya, tulis syarat yang sesuai, lalu periksa apakah jawabannya memenuhinya.",
        "Contoh: masalah lintasan terpendek dengan kedua ujung terikat memberi garis lurus. Latihan: tentukan syarat untuk "
        "masalah dengan satu ujung bebas.",
        "Pembahasan tidak membahas syarat batas campuran secara rinci; dua ujung terikat dipakai lebih dahulu.",
        "Subbab ini menutup Bab 1 dan menyambung ke ruang fungsi Bab 2.",
        "Mengabaikan syarat batas sehingga jawabannya memuat konstanta yang tidak ditentukan.",
        S1,
    ),
)

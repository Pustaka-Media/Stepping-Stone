# -*- coding: utf-8 -*-
"""bab34_c14.py — Bab 14 Buku 34: Latihan Terpadu Konvergensi dan Ekstensi."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal gabungan konvergensi dan ekstensi deret."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan nilai deret di titik loncatan."
S3 = "MIT OpenCourseWare 18.03SC, *Problem Set: Fourier Series*, soal ekstensi setengah periode."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 latihan pemeriksaan kekonvergenan."

BAB = bab(
    "Latihan Terpadu Konvergensi dan Ekstensi",
    "Bab ini menggabungkan syarat kekonvergenan, nilai deret di titik loncatan, dan ekstensi setengah periode dalam rangkaian "
    "soal yang menuntut keputusan sebelum perhitungan.",
    "Soal dikerjakan pada periode 2π atau periode 2L yang dinyatakan pada tiap butir. Penyelesaian menuntut alasan pemilihan "
    "ekstensi, bukan hanya hasil koefisien.",
    s(
        "Latihan memeriksa syarat kekonvergenan",
        "Pembaca mampu memeriksa syarat Dirichlet pada beberapa fungsi dan menyimpulkan kekonvergenannya.",
        ["Fungsi terbatas", "Jumlah loncatan", "Kesimpulan"],
        "Pemeriksaan dimulai dari keterbatasan fungsi, dilanjutkan penghitungan loncatan per periode, lalu ditutup kesimpulan "
        "tentang kekonvergenan deretnya.",
        "Periksa keterbatasan, hitung loncatan per periode, lalu simpulkan konvergen atau tidak.",
        "Contoh: fungsi 1/x pada −π sampai π tidak terbatas di 0 sehingga syaratnya tidak dipenuhi. Latihan: periksa fungsi "
        "tangga dengan tiga loncatan per periode.",
        "Pembahasan tidak membahas kasus fungsi tak terbatas yang masih memiliki deret; kasus itu di luar cakupan.",
        "Subbab ini melanjutkan syarat Dirichlet Bab 6 dalam bentuk latihan.",
        "Menyimpulkan konvergen hanya dari grafik yang tampak rapi tanpa memeriksa keterbatasan.",
        S1,
    ),
    s(
        "Latihan nilai deret di titik loncatan",
        "Pembaca mampu menentukan nilai deret di beberapa titik loncatan sekaligus.",
        ["Limit kiri dan kanan", "Rata-rata", "Tabel nilai"],
        "Setiap titik loncatan ditangani dengan menghitung kedua limitnya lalu mengambil rata-rata. Hasilnya disusun dalam "
        "tabel agar mudah diperiksa.",
        "Tandai titik loncatan, hitung kedua limit, ambil rata-rata, lalu susun tabel nilainya.",
        "Contoh: fungsi bernilai −1 dan 1 memiliki nilai deret 0 di titik loncatan. Latihan: susun tabel untuk fungsi bernilai "
        "0 dan 4 dengan loncatan di dua titik.",
        "Pembahasan tidak membahas titik loncatan yang berimpit; titik loncatan dianggap terpisah.",
        "Subbab ini melanjutkan Subbab A dan menjadi latihan nilai istimewa.",
        "Memakai nilai fungsi di titik loncatan karena terlanjur membaca grafiknya.",
        S2,
    ),
    s(
        "Latihan ekstensi genap",
        "Pembaca mampu menyusun deret kosinus setengah periode untuk fungsi yang diberikan pada setengah selang.",
        ["Perpanjangan genap", "Integral digandakan", "Deret kosinus"],
        "Ekstensi genap menuntut integral dari 0 sampai L digandakan. Hasilnya deret kosinus yang menerus di titik nol dengan "
        "turunan nol.",
        "Perpanjang genap, gandakan integral, hitung suku tetap dan koefisien kosinus, lalu tulis deretnya.",
        "Contoh: fungsi 1 pada 0 sampai π diperpanjang genap menghasilkan suku tetap 1 dan deret yang bernilai 1 di seluruh "
        "selang. Latihan: kerjakan fungsi x pada 0 sampai π.",
        "Pembahasan tidak membahas ekstensi genap untuk fungsi yang tidak kontinu di L; fungsi dianggap terbatas.",
        "Subbab ini melanjutkan ekstensi Bab 8 dalam bentuk latihan.",
        "Lupa menggandakan integral sehingga seluruh koefisien menjadi separuh nilai yang benar.",
        S3,
    ),
    s(
        "Latihan ekstensi ganjil",
        "Pembaca mampu menyusun deret sinus setengah periode dan memeriksa nilainya di titik nol.",
        ["Perpanjangan ganjil", "Nilai nol di titik asal", "Deret sinus"],
        "Ekstensi ganjil menghasilkan deret sinus yang selalu bernilai nol di titik asal. Bila fungsi aslinya tidak nol di "
        "sana, titik itu menjadi loncatan dan nilainya mengikuti rata-rata dua sisi.",
        "Perpanjang ganjil, hitung koefisien sinus, tulis deretnya, lalu periksa nilainya di titik asal.",
        "Contoh: fungsi 1 pada 0 sampai π memberi deret sinus dengan koefisien 4/(nπ) untuk n ganjil. Latihan: hitung nilai "
        "deret itu di titik asal.",
        "Pembahasan tidak membahas ekstensi ganjil pada fungsi yang sudah bernilai nol di titik asal; contoh tetap dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi pasangan latihan ekstensi.",
        "Mengharapkan deret sinus bernilai sama dengan fungsi di titik nol.",
        S1,
    ),
    s(
        "Latihan memilih ekstensi beralasan",
        "Pembaca mampu memilih jenis ekstensi disertai alasan yang sesuai keperluan soal.",
        ["Perilaku di titik ujung", "Kemulusan yang diinginkan", "Alasan tertulis"],
        "Pemilihan ekstensi didasarkan pada perilaku yang diinginkan di titik ujung dan pada kemulusan hasil. Alasan itu "
        "ditulis sebelum perhitungan agar pilihan dapat diperiksa.",
        "Baca keperluan soal, tentukan perilaku di titik ujung, pilih ekstensi, tulis alasannya, lalu hitung.",
        "Contoh: fungsi yang harus mendatar di titik nol lebih sesuai diperpanjang genap. Latihan: pilih ekstensi untuk fungsi "
        "yang harus bernilai nol di kedua ujung.",
        "Pembahasan tidak menyediakan kunci tunggal; ketepatan alasan yang dinilai.",
        "Subbab ini menutup Bab 14 dan menyambung ke peta keputusan Bab 15.",
        "Memilih ekstensi karena perhitungannya lebih pendek tanpa menuliskan alasan yang dapat diperiksa.",
        S4,
    ),
)

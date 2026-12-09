# -*- coding: utf-8 -*-
"""bab33_c11.py — Bab 11 Buku 33: Interpolasi Polinomial sebagai Penaksir Nilai."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 polinomial Taylor sebagai penginterpolasi."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 interpolasi data pada integrasi numerik."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, interpolasi linear dan kuadratik pada tabel data."
S4 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, hubungan polinomial Taylor dengan pencocokan nilai di satu titik."

BAB = bab(
    "Interpolasi Polinomial sebagai Penaksir Nilai",
    "Bab ini memperkenalkan gagasan mencocokkan polinomial pada sejumlah titik data agar nilai di antaranya dapat "
    "ditaksir, lalu membandingkannya dengan pendekatan Taylor.",
    "Pembahasan dibatasi pada interpolasi linear dan kuadratik yang dihitung langsung. Rumus pembagi selisih Newton "
    "ditampilkan sebagai alat bantu, bukan diturunkan penuh.",
    s(
        "Gagasan mencocokkan polinomial pada titik data",
        "Pembaca mampu menjelaskan mengapa polinomial dipakai untuk menaksir nilai di antara titik data.",
        ["Titik data", "Polinomial pencocok", "Penaksiran di antaranya"],
        "Polinomial dipilih karena mudah dihitung dan cukup lentur untuk mencocokkan beberapa titik. Polinomial berderajat "
        "n dapat mencocokkan n + 1 titik, sehingga nilai di antaranya dapat ditaksir.",
        "Tentukan titik data, pilih derajat polinomial, cocokkan koefisiennya, lalu hitung nilai di titik yang ditanyakan.",
        "Contoh: tiga titik (0; 1), (1; 2), dan (2; 5) dicocokkan oleh x² + 1 sehingga nilai di 0,5 adalah 1,25. Latihan: "
        "taksir nilai di 1,5.",
        "Pembahasan tidak membahas galat interpolasi secara formal; perbandingan dengan fungsi asal dipakai.",
        "Subbab ini melanjutkan taksiran turunan Bab 9 dan menjadi dasar interpolasi.",
        "Memakai polinomial berderajat lebih rendah daripada jumlah titik yang harus dicocokkan.",
        S3,
    ),
    s(
        "Interpolasi linear antara dua titik",
        "Pembaca mampu menaksir nilai dengan interpolasi linear dan menaksir galatnya secara kasar.",
        ["Dua titik terdekat", "Rumus garis", "Taksiran galat"],
        "Interpolasi linear memakai dua titik terdekat dan menghubungkannya dengan garis lurus. Taksirannya baik bila fungsi "
        "nyaris lurus pada selang itu, dan galatnya sebanding dengan kuadrat jarak.",
        "Ambil dua titik yang mengapit nilai yang dicari, susun persamaan garisnya, lalu hitung nilainya di titik itu.",
        "Contoh: dari (1; 2) dan (2; 5) diperoleh taksiran 3,5 di x = 1,5, sedangkan nilai sebenarnya 3,25. Latihan: "
        "taksir nilai di 1,25.",
        "Pembahasan tidak menurunkan rumus galat interpolasi linear; besar galat ditunjukkan lewat contoh.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk paling sederhana.",
        "Memakai dua titik yang tidak mengapit nilai yang dicari sehingga taksirannya jauh melenceng.",
        S2,
    ),
    s(
        "Interpolasi kuadratik melalui tiga titik",
        "Pembaca mampu mencocokkan parabola pada tiga titik dan memakainya menaksir nilai.",
        ["Tiga titik", "Parabola pencocok", "Perbaikan hasil"],
        "Interpolasi kuadratik mencocokkan parabola pada tiga titik sehingga melengkung mengikuti data. Hasilnya biasanya "
        "jauh lebih dekat daripada interpolasi linear pada data yang sama.",
        "Susun tiga persamaan dari tiga titik, selesaikan koefisiennya, lalu hitung nilai yang ditanyakan.",
        "Contoh: tiga titik (0; 1), (1; 2), dan (2; 5) memberi parabola x² + 1 dengan taksiran tepat di 1,5 sebesar 3,25. "
        "Latihan: cocokkan parabola pada tiga titik lain.",
        "Pembahasan tidak membahas interpolasi berderajat lebih tinggi; tiga titik dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan menunjukkan perbaikan ketelitian.",
        "Menyusun persamaan dari titik yang salah urut sehingga koefisiennya keliru.",
        S1,
    ),
    s(
        "Membandingkan interpolasi dengan pendekatan Taylor",
        "Pembaca mampu menjelaskan perbedaan titik acuan antara interpolasi dan deret Taylor.",
        ["Taylor memusat di satu titik", "Interpolasi mencocokkan banyak titik", "Pilihan pemakaian"],
        "Deret Taylor memusatkan seluruh informasi turunan di satu titik, sedangkan interpolasi mencocokkan nilai di "
        "beberapa titik sekaligus. Interpolasi dipakai untuk data, Taylor dipakai untuk fungsi yang rumusnya diketahui.",
        "Periksa apakah yang tersedia rumus fungsi atau tabel data, lalu pilih pendekatan yang sesuai.",
        "Contoh: untuk e^x yang rumusnya diketahui, Taylor di 0 memberi taksiran baik di dekat 0. Latihan: jelaskan pilihan "
        "untuk data hasil pengukuran.",
        "Pembahasan tidak membandingkan ketelitian kedua pendekatan secara formal; perbedaan titik acuan yang dibahas.",
        "Subbab ini melanjutkan Subbab C dan menyambung ke pendekatan Taylor Buku 32.",
        "Memakai deret Taylor ketika yang tersedia hanya tabel data tanpa turunan.",
        S4,
    ),
    s(
        "Bahaya polinomial berderajat tinggi pada data berderau",
        "Pembaca mampu mengenali gejala ayunan pada interpolasi berderajat tinggi.",
        ["Ayunan di antara titik", "Data berderau", "Derajat rendah lebih aman"],
        "Polinomial berderajat tinggi yang mencocokkan banyak titik cenderung berayun di antara titik data, terutama bila "
        "datanya berderau. Karena itu interpolasi berderajat rendah sering lebih dapat dipercaya.",
        "Bandingkan hasil derajat rendah dan derajat tinggi, amati ayunan di antara titik, lalu pilih derajat yang wajar.",
        "Contoh: mencocokkan tujuh titik pengukuran dengan polinomial derajat enam memberi lonjakan di antara titik. "
        "Latihan: bandingkan dengan interpolasi linear pada data yang sama.",
        "Pembahasan tidak membahas metode pemulusan khusus; pemilihan derajat rendah dipakai sebagai jalan keluar.",
        "Subbab ini melanjutkan Subbab C dan D serta menjadi peringatan praktis.",
        "Menaikkan derajat polinomial setiap kali data bertambah tanpa memeriksa ayunannya.",
        S2,
    ),
    s(
        "Menerapkan interpolasi pada tabel fungsi",
        "Pembaca mampu menaksir nilai fungsi dari tabel dengan interpolasi yang sesuai.",
        ["Nilai yang dicari di antara dua baris", "Pemilihan dua atau tiga titik", "Penyajian hasil"],
        "Untuk tabel fungsi, titik yang dipakai sebaiknya yang terdekat dengan nilai yang dicari. Dua titik cukup bila "
        "perubahan fungsi hampir seragam, tiga titik dipakai bila kelengkungannya nyata.",
        "Cari baris yang mengapit nilai, pilih dua atau tiga titik terdekat, terapkan interpolasi, lalu sajikan hasil "
        "bersama ketelitiannya.",
        "Contoh: tabel sin pada 30 dan 45 derajat memberi taksiran sin 40 derajat dengan interpolasi linear 0,6381. Latihan: "
        "perbaiki dengan interpolasi kuadratik.",
        "Pembahasan tidak membahas tabel dengan jarak tidak seragam; jarak seragam dianggap syarat.",
        "Subbab ini menutup Bab 11 dan menyambung ke PDB numerik Bab 12.",
        "Memakai titik yang berjauhan sehingga taksirannya menyimpang.",
        S3,
    ),
)

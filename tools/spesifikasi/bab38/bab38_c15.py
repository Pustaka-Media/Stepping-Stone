# -*- coding: utf-8 -*-
"""bab38_c15.py — Bab 15 Buku 38: Penyelesaian Numerik Masalah Variasi (Pengantar)."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 pendekatan jumlah untuk panjang busur."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 pendekatan jumlah hingga."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Numerical Approaches*, pendekatan diskrit masalah variasi."
S4 = "Paul's Online Math Notes, *Calculus — Numerical Integration*, jumlah hingga sebagai pendekatan integral."

BAB = bab(
    "Penyelesaian Numerik Masalah Variasi (Pengantar)",
    "Bab ini memperkenalkan pendekatan diskrit untuk masalah variasi sebagai pengantar metode numerik, yaitu mengganti fungsi "
    "dengan titik-titik yang nilainya dicari.",
    "Pembahasan dibatasi pada diskretisasi sederhana dengan titik terbagi rata dan pengecekan dengan beberapa jumlah titik. "
    "Metode numerik tingkat lanjut tidak dibahas.",
    s(
        "Gagasan diskretisasi",
        "Pembaca mampu menjelaskan gagasan diskretisasi pada masalah variasi.",
        ["Titik terbagi", "Selisih hingga", "Fungsi diganti daftar nilai"],
        "Diskretisasi mengganti fungsi yang dicari dengan daftar nilai di sejumlah titik terbagi. Turunannya didekati dengan "
        "selisih nilai antar titik yang berdekatan.",
        "Pilih titik terbaginya, ganti turunannya dengan selisih, lalu tulis fungsionalnya sebagai jumlah hingga.",
        "Contoh: lintasan dengan empat titik antara diganti oleh lima nilai yang dicari. Latihan: tentukan jumlah nilai untuk enam "
        "bagian.",
        "Pembahasan tidak membahas pemilihan titik tak seragam; titik terbagi rata dipakai.",
        "Subbab ini melanjutkan fungsional Bab 2 dan menjadi dasar pendekatan numerik.",
        "Mengganti turunan dengan nilai fungsi itu sendiri sehingga fungsionalnya berubah arti.",
        S3,
    ),
    s(
        "Fungsional sebagai jumlah hingga",
        "Pembaca mampu menuliskan fungsional sebagai jumlah hingga dan menghitung nilainya.",
        ["Jumlah suku", "Panjang tiap bagian", "Penjumlahan"],
        "Fungsional ditulis sebagai jumlah suku yang masing-masing menyatakan sumbangan satu bagian. Nilai jumlah itu menghampiri "
        "nilai fungsional sebenarnya bila jumlah bagiannya diperbesar.",
        "Bagi selangnya, hitung sumbangan tiap bagian, jumlahkan, lalu bandingkan dengan nilai sebenarnya.",
        "Contoh: panjang busur garis lurus dihampiri jumlah yang nilainya tetap √2 ≈ 1,4142 untuk semua jumlah bagian. Latihan: "
        "hitung hampiran untuk lintasan patah dengan empat bagian.",
        "Pembahasan tidak membahas galat pemotongan secara rinci; perbandingan nilai dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi bentuk yang dihitung.",
        "Menjumlahkan tanpa mengalikan dengan panjang tiap bagian sehingga nilainya bergantung skala.",
        S4,
    ),
    s(
        "Memperbaiki hampiran secara berulang",
        "Pembaca mampu memperbaiki hampiran dengan memperbesar jumlah bagian.",
        ["Jumlah bagian", "Perubahan nilai", "Kecenderungan"],
        "Hampiran diperbaiki dengan memperbesar jumlah bagian, lalu memeriksa perubahan nilainya. Bila perubahannya mengecil, "
        "nilai itu mendekati nilai sebenarnya.",
        "Hitung untuk beberapa jumlah bagian, catat perubahannya, lalu simpulkan kecenderungannya.",
        "Contoh: waktu tempuh sikloide dihampiri dua bagian memberi 1,1896, empat bagian 1,0107, dan delapan bagian 1,0052, "
        "mendekati 1,0035. Latihan: hitung untuk enam belas bagian.",
        "Pembahasan tidak membahas orde galat metode; kecenderungan nilainya dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi cara pemeriksaan.",
        "Menyimpulkan hampiran terbaik dari satu jumlah bagian saja.",
        S1,
    ),
    s(
        "Menyelesaikan masalah diskrit",
        "Pembaca mampu menyelesaikan masalah diskrit dengan syarat di titik-titiknya.",
        ["Nilai titik sebagai peubah", "Syarat ujung", "Penyelesaian"],
        "Pada masalah diskrit, nilai fungsi di titik-titik antara menjadi peubah yang dicari, sedangkan nilai di ujung tetap. "
        "Penyelesaiannya menuntut turunan jumlah terhadap tiap peubah bernilai nol.",
        "Tetapkan peubahnya, tulis jumlahnya, turunkan terhadap tiap peubah, selesaikan, lalu bandingkan dengan jawaban analitis.",
        "Contoh: masalah lintasan terpendek dengan satu titik antara memberi titik yang terletak pada garis lurus. Latihan: "
        "selesaikan dengan dua titik antara.",
        "Pembahasan tidak membahas sistem persamaan besar; jumlah titik kecil dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi inti penyelesaian.",
        "Lupa bahwa nilai di ujung tetap sehingga turut diturunkan.",
        S2,
    ),
    s(
        "Batas pendekatan numerik",
        "Pembaca mampu menyebutkan batas pendekatan numerik yang dipakai.",
        ["Galat hampiran", "Jumlah titik", "Kebutuhan ketelitian"],
        "Pendekatan numerik hanya memberi hampiran dengan galat yang bergantung jumlah titiknya. Untuk masalah dengan syarat "
        "rumit, pendekatan ini lebih praktis daripada penyelesaian analitis, tetapi hasilnya tetap perlu diperiksa.",
        "Taksir galatnya, periksa dengan beberapa jumlah titik, lalu tentukan apakah ketelitiannya memadai.",
        "Contoh: hampiran waktu sikloide dengan delapan bagian masih berselisih sekitar 0,0017 dari nilai sebenarnya. Latihan: "
        "taksir ketelitian yang diperoleh dengan tiga puluh dua bagian.",
        "Pembahasan tidak membahas analisis galat formal; pemeriksaan praktis dipakai.",
        "Subbab ini menutup Bab 15 dan menyambung ke kesalahan umum Bab 16.",
        "Menyajikan hasil hampiran sebagai nilai eksak tanpa menyebut galatnya.",
        S3,
    ),
)

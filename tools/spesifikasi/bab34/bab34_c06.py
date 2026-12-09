# -*- coding: utf-8 -*-
"""bab34_c06.py — Bab 6 Buku 34: Syarat Dirichlet dan Kekonvergenan Deret."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 syarat kekonvergenan deret Fourier."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan konvergensi di titik kontinu dan loncatan."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, pernyataan syarat Dirichlet secara ringkas."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 gagasan kekonvergenan deret sebagai pembanding."

BAB = bab(
    "Syarat Dirichlet dan Kekonvergenan Deret",
    "Bab ini menyatakan syarat yang cukup agar deret Fourier konvergen, lalu menjelaskan nilai apa yang dicapai deret di "
    "titik kontinu dan di titik loncatan.",
    "Syarat dinyatakan tanpa pembuktian. Pembuktian kekonvergenan deret Fourier berada di luar cakupan buku ini dan "
    "diserahkan pada kajian analisis.",
    s(
        "Syarat Dirichlet secara ringkas",
        "Pembaca mampu menyebutkan syarat cukup kekonvergenan deret Fourier dan memeriksanya pada contoh.",
        ["Fungsi terbatas", "Loncatan berhingga", "Ekstrem berhingga"],
        "Deret Fourier konvergen bila fungsi terbatas, memiliki loncatan berhingga, dan jumlah ekstremnya berhingga dalam satu "
        "periode. Ketiga syarat itu dipenuhi hampir semua gelombang yang dipakai dalam penerapan.",
        "Periksa ketiga syarat pada fungsi, bila terpenuhi deretnya konvergen, lalu tentukan nilai yang dicapai di tiap titik.",
        "Contoh: gelombang persegi memiliki dua loncatan berhingga per periode sehingga memenuhi syarat Dirichlet. Latihan: "
        "periksa fungsi 1/x pada −π sampai π.",
        "Pembahasan tidak membahas syarat yang lebih lemah; syarat cukup sudah memadai untuk keperluan buku.",
        "Subbab ini melanjutkan deret ganjil dan genap Bab 5 dan menjadi syarat keabsahan seluruh bab berikutnya.",
        "Menganggap fungsi dengan loncatan tidak memiliki deret Fourier.",
        S3,
    ),
    s(
        "Nilai deret di titik kontinu",
        "Pembaca mampu menyimpulkan nilai deret di titik kontinu.",
        ["Nilai fungsi", "Titik dalam selang", "Pemeriksaan contoh"],
        "Di titik kontinu, deret Fourier konvergen menuju nilai fungsi di titik itu. Sifat ini memungkinkan deret dipakai "
        "menghitung nilai fungsi lewat penjumlahan suku-sukunya.",
        "Periksa kekontinuan titik, bila kontinu nilai deret sama dengan nilai fungsi, lalu bandingkan dengan deret "
        "terpotongnya.",
        "Contoh: untuk f(x) = x² di x = 0, deretnya konvergen menuju 0, dan deret terpotong tiga suku memberi 0,0954. "
        "Latihan: hitung deret terpotong empat suku di titik yang sama.",
        "Pembahasan tidak membahas kecepatan konvergensi; hanya nilainya yang dibahas.",
        "Subbab ini melanjutkan Subbab A dan menjadi nilai deret pada titik biasa.",
        "Menyimpulkan nilai deret dari satu suku pertama sehingga hasilnya jauh menyimpang.",
        S1,
    ),
    s(
        "Nilai deret di titik loncatan",
        "Pembaca mampu menghitung nilai deret di titik loncatan sebagai rata-rata dua nilai sisi.",
        ["Nilai kiri dan kanan", "Rata-rata", "Perbedaan dengan nilai fungsi"],
        "Di titik loncatan, deret Fourier konvergen menuju rata-rata nilai fungsi dari kiri dan dari kanan. Bila fungsi "
        "didefinisikan lain di titik itu, nilai definisinya tidak dipakai deret.",
        "Hitung limit kiri dan kanan, ambil rata-ratanya, lalu bandingkan dengan nilai fungsi yang tertulis.",
        "Contoh: gelombang persegi bernilai 1 dan −1 memiliki loncatan di 0 dengan nilai deret 0. Latihan: tentukan nilai deret "
        "di titik loncatan fungsi yang bernilai 1 dan 3.",
        "Pembahasan tidak membahas loncatan tak berhingga; loncatan dianggap berhingga.",
        "Subbab ini melanjutkan Subbab B dan menjadi nilai deret pada titik istimewa.",
        "Memakai nilai fungsi di titik loncatan, padahal deretnya menuju rata-rata dua sisi.",
        S2,
    ),
    s(
        "Kekonvergenan seragam pada selang tanpa loncatan",
        "Pembaca mampu menjelaskan mengapa kekonvergenan lebih baik pada selang tanpa loncatan.",
        ["Selang tertutup tanpa loncatan", "Pendekatan menyeluruh", "Gejala dekat loncatan"],
        "Pada selang tertutup yang tidak memuat loncatan, deret Fourier konvergen seragam sehingga deret terpotong mendekati "
        "fungsi secara menyeluruh. Di dekat loncatan, pendekatan itu tidak menyeluruh lagi.",
        "Pilih selang yang tidak memuat loncatan, bandingkan deret terpotong dengan fungsi di beberapa titik, lalu simpulkan "
        "keseragamannya.",
        "Contoh: pada gelombang persegi, selang 0,2 sampai 1,2 memberi pendekatan yang rapat di seluruh selang. Latihan: "
        "periksa selang yang mendekati titik loncatan.",
        "Pembahasan tidak membuktikan keseragaman; gejalanya ditunjukkan lewat perbandingan titik.",
        "Subbab ini melanjutkan Subbab B dan C serta menjelaskan mutu pendekatan.",
        "Menganggap pendekatan selalu rapat di dekat loncatan seperti di tengah selang.",
        S4,
    ),
    s(
        "Uji cepat sebelum memakai deret",
        "Pembaca mampu memeriksa kelayakan pemakaian deret Fourier dengan uji cepat.",
        ["Pemeriksaan syarat", "Pemeriksaan titik loncatan", "Pemeriksaan paritas"],
        "Uji cepat terdiri atas pemeriksaan syarat Dirichlet, penandaan titik loncatan, dan pemeriksaan paritas. Ketiganya "
        "dilakukan sebelum perhitungan koefisien dimulai.",
        "Jalankan ketiga pemeriksaan, catat hasilnya, lalu mulai perhitungan dengan bentuk deret yang sudah dipastikan.",
        "Contoh: gelombang persegi lolos ketiga pemeriksaan dengan catatan dua titik loncatan per periode. Latihan: jalankan "
        "uji cepat pada satu fungsi pilihan.",
        "Pembahasan tidak membahas fungsi dengan tak hingga loncatan; fungsi semacam itu di luar cakupan.",
        "Subbab ini menutup Bab 6 dan menyambung ke perilaku di titik loncatan Bab 7.",
        "Melewati uji cepat lalu menemukan gejala aneh yang sebenarnya sudah diperkirakan.",
        S3,
    ),
)

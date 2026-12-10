# -*- coding: utf-8 -*-
"""bab31_c05.py — Bab 5 Buku 31: Perkalian Deret Pangkat dan Pembentukan Deret Baru."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 perkalian deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, contoh perkalian deret secara bersarang."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 hasil kali deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh perkalian dua deret geometri."

BAB = bab(
    "Perkalian Deret Pangkat dan Pembentukan Deret Baru",
    "Bab ini membahas perkalian dua deret pangkat suku demi suku, pengumpulan suku berpangkat sama, dan penentuan "
    "koefisien hasilnya.",
    "Perkalian deret hanya sah di dalam irisan daerah kedua deret. Koefisien hasilnya berupa jumlah hasil kali berhingga, "
    "bukan hasil kali koefisien berpasangan yang sama indeksnya.",
    s(
        "Gagasan perkalian deret",
        "Pembaca mampu menjelaskan mengapa koefisien hasil kali berupa jumlah, bukan hasil kali tunggal.",
        ["Suku dari dua deret", "Pengumpulan pangkat sama", "Banyaknya pasangan"],
        "Pada perkalian dua deret, suku berpangkat n muncul dari semua pasangan indeks yang jumlahnya n. Karena itu "
        "koefisiennya adalah jumlah beberapa hasil kali koefisien.",
        "Tulis suku umum kedua deret, kalikan, kelompokkan menurut pangkat, lalu jumlahkan koefisien yang berpangkat sama.",
        "Contoh: hasil kali ∑ x^k dengan dirinya sendiri memberi koefisien n + 1 pada x^n. Latihan: hitung koefisien "
        "x² pada hasil kali ∑ x^k dengan ∑ x^k/2^k.",
        "Pembahasan tidak memakai notasi konvolusi secara formal; gagasannya dijelaskan lewat contoh.",
        "Subbab ini melanjutkan penjumlahan deret Bab 4 dan menjadi dasar Subbab B sampai E.",
        "Mengalikan koefisien yang indeksnya sama sehingga koefisien hasilnya salah.",
        S2,
    ),
    s(
        "Perkalian deret geometri dengan deret lain",
        "Pembaca mampu mengalikan deret geometri dengan deret lain dan menyederhanakan hasilnya.",
        ["Koefisien hasil", "Pengumpulan suku", "Daerah yang berlaku"],
        "Perkalian dengan deret geometri menggeser dan menumpuk koefisien. Hasilnya sering dapat ditulis lebih ringkas "
        "dengan rumus jumlah geometri.",
        "Kalikan suku demi suku, kelompokkan menurut pangkat, sederhanakan jumlah koefisiennya, lalu tulis daerahnya.",
        "Contoh: (∑ x^k)(1 − x) = 1 karena seluruh suku berpangkat positif saling menghapus. Latihan: hitung "
        "(∑ x^k)(1 + x).",
        "Pembahasan tidak membahas perkalian deret yang daerahnya tidak beririsan; kasus itu dihindari.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh baku pada latihan Bab 12.",
        "Menyederhanakan hasil kali tanpa memperhatikan pangkat suku yang dikumpulkan.",
        S3,
    ),
    s(
        "Pembentukan deret baru dengan perkalian",
        "Pembaca mampu membentuk deret pangkat baru untuk fungsi yang berupa hasil kali dua fungsi.",
        ["Fungsi sebagai hasil kali", "Deret masing-masing faktor", "Deret hasil"],
        "Bila dua fungsi sudah memiliki deret pangkat, hasil kalinya memiliki deret pangkat yang diperoleh dari perkalian "
        "kedua deret itu, dengan koefisien hasil pengumpulan pangkat.",
        "Tulis deret setiap faktor, kalikan, kumpulkan menurut pangkat, lalu tentukan koefisien hasilnya.",
        "Contoh: 1/(1 − x)² dapat diperoleh dari hasil kali ∑ x^k dengan dirinya sendiri. Latihan: bentuk deret untuk "
        "1/((1 − x)(1 − 2x)) sampai suku x².",
        "Pembahasan tidak menuntut penurunan rumus koefisien umum; cukup beberapa suku pertama.",
        "Subbab ini melanjutkan Subbab A dan B dan menyambung ke turunan deret Bab 6.",
        "Menuliskan hasil kali dua deret sebagai deret dengan koefisien hasil kali.",
        S4,
    ),
    s(
        "Batasan daerah pada hasil kali",
        "Pembaca mampu menetapkan daerah kekonvergenan hasil kali dua deret.",
        ["Irisan daerah", "Radius terkecil", "Pemeriksaan ujung"],
        "Daerah hasil kali adalah irisan daerah kedua deret. Radiusnya tidak pernah melebihi radius terkecil, dan titik "
        "ujungnya diperiksa ulang.",
        "Tentukan daerah kedua deret, hitung irisannya, periksa titik ujungnya, lalu tulis daerah hasilnya.",
        "Contoh: hasil kali deret dengan R = 1 dan R = 2 berlaku pada |x| < 1. Latihan: tentukan daerah hasil kali deret "
        "dengan R = 3 dan R = 0,5.",
        "Pembahasan tidak membahas kemungkinan hasil kali konvergen di luar irisan; kasus itu diabaikan.",
        "Subbab ini melanjutkan Subbab A dan menjadi syarat keabsahan seluruh contoh pada bab ini.",
        "Mengambil radius terbesar agar daerah hasilnya tampak lebih luas.",
        S1,
    ),
    s(
        "Perkalian terbatas dan kesalahan pengumpulan",
        "Pembaca mampu menghitung hasil kali sampai orde tertentu tanpa mengumpulkan suku secara keliru.",
        ["Orde yang diminta", "Suku yang diabaikan", "Pemeriksaan hasil"],
        "Menghitung hasil kali sampai orde N hanya menuntut suku-suku yang pangkatnya tidak melebihi N. Suku berpangkat "
        "lebih tinggi dibuang, tetapi pengumpulannya harus tetap lengkap sampai orde itu.",
        "Tetapkan orde, tulis suku yang relevan, kalikan berpasangan, kumpulkan menurut pangkat, lalu periksa hasilnya.",
        "Contoh: (1 + x + x²)(1 + x + x²) sampai orde 2 memberi 1 + 2x + 3x². Latihan: hitung sampai orde 3 untuk "
        "(1 + x + x²/2)(1 − x + x²/2).",
        "Pembahasan tidak menuntut penulisan suku sisa; cukup suku sampai orde yang diminta.",
        "Subbab ini menutup Bab 5 dan menyambung ke turunan serta integrasi deret Bab 6.",
        "Membuang suku yang sebenarnya masih menyumbang pada orde yang diminta.",
        S2,
    ),
)

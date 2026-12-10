# -*- coding: utf-8 -*-
"""bab36_c09.py — Bab 9 Buku 36: Getaran Bebas Tanpa Redaman: Model Pegas-Massa."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, getaran bebas tanpa redaman."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 getaran pegas-massa."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 model pegas-massa tanpa redaman."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Mechanical Vibrations*, frekuensi alami dan amplitudo getaran."

BAB = bab(
    "Getaran Bebas Tanpa Redaman: Model Pegas-Massa",
    "Bab ini memakai persamaan linear orde dua untuk memodelkan getaran benda pada pegas tanpa redaman dan tanpa gaya luar.",
    "Pembahasan dibatasi pada getaran satu massa dengan pegas linear. Redaman dan gaya luar dibahas pada Bab 10 dan Bab 11.",
    s(
        "Menurunkan persamaan pegas-massa",
        "Pembaca mampu menurunkan persamaan gerak benda pada pegas dari hukum Newton dan hukum Hooke.",
        ["Hukum Newton", "Hukum Hooke", "Kesetimbangan awal"],
        "Hukum Newton menggabungkan gaya berat dan gaya pegas. Dengan mengukur simpangan dari posisi setimbang, kedua gaya "
        "tetap itu saling meniadakan sehingga persamaannya menjadi mu'' + ku = 0.",
        "Tulis gaya-gayanya, terapkan kesetimbangan, ukur simpangan dari titik setimbang, lalu susun persamaannya.",
        "Contoh: pegas dengan k = 4 dan massa 1 memberi u'' + 4u = 0 sehingga frekuensi alaminya 2. Latihan: turunkan "
        "persamaan untuk k = 9 dan massa 1.",
        "Pembahasan tidak membahas pegas tak linear; hukum Hooke dianggap berlaku.",
        "Subbab ini melanjutkan solusi berosilasi Bab 3 dan menjadi model getaran pertama.",
        "Mengukur simpangan dari panjang alami pegas sehingga suku tetap gaya berat tidak hilang.",
        S1,
    ),
    s(
        "Frekuensi alami dan periode",
        "Pembaca mampu menghitung frekuensi alami dan periode getaran.",
        ["Akar k/m", "Frekuensi sudut", "Periode"],
        "Frekuensi alami getaran adalah akar dari k/m. Periode getarannya adalah 2π dibagi frekuensi itu, sehingga pegas yang "
        "lebih kaku bergetar lebih cepat.",
        "Hitung k/m, ambil akarnya, lalu hitung periodenya sebagai 2π dibagi frekuensi.",
        "Contoh: k = 4 dan m = 1 memberi frekuensi 2 dan periode π. Latihan: hitung periode untuk k = 16 dan m = 4.",
        "Pembahasan tidak membahas satuan sudut secara rinci; frekuensi sudut dalam radian per satuan waktu.",
        "Subbab ini melanjutkan Subbab A dan menjadi besaran khas getaran.",
        "Memakai periode sebagai frekuensi sehingga nilainya terbalik.",
        S4,
    ),
    s(
        "Solusi umum dan bentuk amplitudo-fase",
        "Pembaca mampu menuliskan solusi getaran bebas dalam bentuk amplitudo dan fase.",
        ["Kosinus dan sinus", "Amplitudo", "Sudut fase"],
        "Solusi umum getaran bebas adalah kombinasi kosinus dan sinus berfrekuensi alami. Kombinasi itu dapat ditulis sebagai "
        "satu kosinus dengan amplitudo dan fase tertentu.",
        "Tulis solusi umumnya, tentukan amplitudo dan fasenya dari syarat awal, lalu sajikan dalam bentuk ringkas.",
        "Contoh: u = c₁ cos 2t + c₂ sin 2t dengan u(0) = 1 dan u'(0) = 0 memberi u = cos 2t. Latihan: tentukan amplitudo "
        "untuk u(0) = 0 dan u'(0) = 2.",
        "Pembahasan tidak membahas fase negatif secara rinci; fase ditulis dalam rentang satu putaran.",
        "Subbab ini melanjutkan bentuk amplitudo-fase Bab 3 dan Subbab B.",
        "Menuliskan amplitudo sebagai c₁ + c₂ sehingga nilainya terlalu besar.",
        S3,
    ),
    s(
        "Pengaruh massa dan kekakuan",
        "Pembaca mampu menjelaskan pengaruh massa dan kekakuan pada getaran.",
        ["Massa besar", "Pegas kaku", "Perbandingan periode"],
        "Massa yang lebih besar memperlambat getaran karena frekuensinya berkurang, sedangkan pegas yang lebih kaku "
        "mempercepatnya. Keduanya bekerja berlawanan melalui nisbah k/m.",
        "Ubah satu besaran sambil menahan yang lain, hitung frekuensinya, lalu bandingkan hasilnya.",
        "Contoh: menggandakan massa membuat frekuensi menjadi 1/√2 kali semula. Latihan: hitung perubahan frekuensi bila "
        "kekakuan digandakan.",
        "Pembahasan tidak membahas perubahan massa selama getaran; massa dianggap tetap.",
        "Subbab ini melanjutkan Subbab B dan menjadi tafsiran praktis.",
        "Menganggap massa besar mempercepat getaran karena tarikannya lebih kuat.",
        S2,
    ),
    s(
        "Membaca grafik getaran bebas",
        "Pembaca mampu membaca grafik getaran bebas beserta amplitudo dan periodenya.",
        ["Puncak berulang", "Jarak antar puncak", "Amplitudo tetap"],
        "Grafik getaran bebas berupa osilasi dengan amplitudo tetap dan jarak antar puncak sebesar satu periode. Tidak ada "
        "peluruhan karena tidak ada redaman.",
        "Ukur jarak antar puncak untuk periode, ukur tinggi puncak untuk amplitudo, lalu periksa apakah amplitudonya tetap.",
        "Contoh: grafik u = cos 2t memiliki puncak di 0, π, dan 2π dengan amplitudo 1. Latihan: tentukan periode dari grafik "
        "u = cos 3t.",
        "Pembahasan tidak membahas getaran dengan amplitudo berubah; redaman belum dipakai.",
        "Subbab ini menutup Bab 9 dan menyambung ke getaran teredam Bab 10.",
        "Mengukur periode dari jarak antar dua titik potong nol yang berdekatan, padahal itu setengah periode.",
        S1,
    ),
)

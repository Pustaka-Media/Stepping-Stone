# -*- coding: utf-8 -*-
"""bab22_c19.py — Bab 19 Buku 22: Jembatan ke Buku 23–25."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 sampai §16.4 peta lanjutan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 sampai §6.5 peta lanjutan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Where the Course Goes Next*."

BAB = bab(
    "Jembatan ke Buku 23–25: Pertanyaan Lanjutan tentang Medan",
    "Bab ini memetakan pertanyaan tersebar, putaran, dan potensi yang dijawab tiga buku berikutnya.",
    "Tanpa perhitungan divergensi, curl, integral garis medan, dan potensial; bab ini hanya memetakan tempatnya.",
    s(
        "Pertanyaan tentang penyebaran: divergensi",
        "Pembaca mampu merumuskan pertanyaan penyebaran, lalu menyebutkan operator yang menjawabnya.",
        ["Pertanyaan tentang sumber dan serapan", "Operator divergensi sebagai jawaban", "Contoh medan yang menyebar"],
        "Pertanyaan penyebaran menanyakan apakah medan memancar keluar atau mengumpul di satu titik. Operator divergensi pada Buku "
        "23 menjawab pertanyaan itu secara kuantitatif.",
        "Pertama bayangkan aliran di sekitar satu titik, lalu tanyakan arah pancarannya, kemudian hubungkan dengan divergensi, "
        "misalnya medan radial.",
        "Contoh: medan radial ⟨x, y⟩ memancar keluar sehingga divergensinya positif, yaitu 2. Latihan: tanyakan arah pancaran "
        "medan ⟨−x, −y⟩.",
        "Pembahasan tidak menghitung divergensi; perhitungannya ada pada Buku 23 Bab 2.",
        "Subbab ini memakai medan radial Bab 13 dan menyiapkan Buku 23 Bab 2.",
        "Menganggap medan yang mengarah keluar selalu berdivergensi positif di setiap titik, padahal nilainya dapat berubah.",
        S1,
    ),
    s(
        "Pertanyaan tentang putaran: curl",
        "Pembaca mampu merumuskan pertanyaan putaran, lalu menyebutkan operator yang menjawabnya.",
        ["Pertanyaan tentang pusaran lokal", "Operator curl sebagai jawaban", "Contoh medan berputar"],
        "Pertanyaan putaran menanyakan apakah medan memutar di sekitar satu titik. Operator curl pada Buku 23 menjawab pertanyaan "
        "itu beserta arah sumbu putarnya.",
        "Pertama bayangkan sebuah kincir kecil di satu titik, lalu tanyakan arah putarnya, kemudian hubungkan dengan curl, misalnya "
        "medan sirkular.",
        "Contoh: medan sirkular ⟨−y, x⟩ memutar berlawanan arah jarum jam sehingga curl-nya menunjuk sumbu z positif. Latihan: "
        "tanyakan arah putar medan ⟨y, −x⟩.",
        "Pembahasan tidak menghitung curl; perhitungannya ada pada Buku 23 Bab 6.",
        "Subbab ini memakai medan sirkular Bab 13 dan menyiapkan Buku 23 Bab 6.",
        "Menganggap medan yang panahnya melingkar selalu bercurl besar, padahal besarnya bergantung posisi.",
        S2,
    ),
    s(
        "Pertanyaan tentang akumulasi sepanjang lintasan",
        "Pembaca mampu merumuskan pertanyaan akumulasi lintasan, lalu menyebutkan integral yang menjawabnya.",
        ["Akumulasi medan sepanjang kurva", "Integral garis medan sebagai jawaban", "Contoh kerja gaya"],
        "Pertanyaan akumulasi menanyakan berapa banyak medan yang bekerja sepanjang satu lintasan. Integral garis medan pada Buku 24 "
        "menjawab pertanyaan itu, misalnya sebagai kerja.",
        "Pertama tentukan lintasannya, lalu bayangkan medan yang bekerja di sepanjangnya, kemudian hubungkan dengan integral garis, "
        "misalnya kerja gaya.",
        "Contoh: kerja gaya tetap ⟨2, 0⟩ sepanjang ruas dari (0, 0) ke (3, 0) bernilai 6. Latihan: tanyakan kerja gaya ⟨0, 1⟩ "
        "sepanjang ruas yang sama.",
        "Pembahasan tidak menilai integral garis; penilaiannya ada pada Buku 24 Bab 3.",
        "Subbab ini memakai medan gaya Bab 6 dan menyiapkan Buku 24.",
        "Menghitung kerja sebagai hasil kali besar gaya dengan panjang lintasan meskipun arahnya berbeda.",
        S3,
    ),
    s(
        "Pertanyaan tentang potensi: medan konservatif",
        "Pembaca mampu merumuskan pertanyaan potensi, lalu menyebutkan syarat yang menjawabnya.",
        ["Pertanyaan tentang kerja yang tidak bergantung lintasan", "Potensial skalar sebagai jawaban", "Contoh medan gradien"],
        "Pertanyaan potensi menanyakan apakah kerja medan hanya bergantung titik ujung. Jawabannya berupa potensial skalar yang "
        "dibahas pada Buku 25.",
        "Pertama bandingkan kerja pada dua lintasan berbeda, lalu tanyakan kesamaannya, kemudian hubungkan dengan potensial, "
        "misalnya medan gradien.",
        "Contoh: medan gradien ⟨2x, 2y⟩ memberi kerja yang sama pada dua lintasan dengan ujung sama. Latihan: bandingkan kerja "
        "medan ⟨−y, x⟩ pada dua lintasan.",
        "Pembahasan tidak membahas potensial pada medan dengan titik singular; bentuknya ada pada Buku 25 Bab 6.",
        "Subbab ini memakai gradien Bab 12 dan menyiapkan Buku 25.",
        "Menganggap semua medan memiliki potensial, sehingga kerja dianggap tidak bergantung lintasan.",
        S1,
    ),
    s(
        "Peta tempat setiap pertanyaan dijawab",
        "Pembaca mampu memakai peta tempat, lalu menempatkan pertanyaan pada buku yang tepat.",
        ["Peta pertanyaan dan buku", "Penanda pertanyaan pada soal", "Contoh empat pertanyaan berbeda"],
        "Peta tempat menghubungkan setiap pertanyaan dengan buku yang menjawabnya. Peta itu dipakai agar pembaca tidak mencari "
        "jawaban pada buku yang salah.",
        "Pertama kenali pertanyaannya, lalu cocokkan dengan bukunya, kemudian buka bab yang sesuai, misalnya empat pertanyaan "
        "berbeda.",
        "Contoh: pertanyaan penyebaran dijawab Buku 23, putaran di Buku 23, akumulasi di Buku 24, dan potensi di Buku 25. Latihan: "
        "tempatkan pertanyaan tentang fluks.",
        "Pembahasan tidak membahas isi rinci setiap buku lanjutan; peta hanya menyebut letaknya.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian jembatan.",
        "Mencari jawaban pertanyaan putaran pada Buku 24, sehingga pembahasannya tidak sesuai.",
        S2,
    ),
)

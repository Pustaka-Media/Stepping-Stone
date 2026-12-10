# -*- coding: utf-8 -*-
"""bab39_c08.py — Bab 8 Buku 39: Teorema-Teorema Limit Fungsi dari Definisi."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §4.2 teorema limit fungsi."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §4.3 aljabar limit."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Limit Theorems*, pembuktian sifat limit."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum limit."

BAB = bab(
    "Teorema-Teorema Limit Fungsi dari Definisi",
    "Bab ini menurunkan sifat aritmetika dan ketaksamaan limit langsung dari definisi epsilon-delta, tanpa memakai teorema yang "
    "belum dibuktikan.",
    "Pembahasan dibatasi pada limit berhingga di titik berhingga. Limit di tak hingga dan limit sepihak hanya dipakai sebagai "
    "kasus pembanding.",
    s(
        "Ketunggalan limit",
        "Pembaca mampu membuktikan bahwa limit fungsi tunggal bila ada.",
        ["Dua nilai dugaan", "Jarak kecil", "Pertentangan"],
        "Ketunggalan dibuktikan dengan mengandaikan dua nilai limit berbeda, lalu memakai dua lingkungan yang saling terpisah untuk "
        "memperoleh pertentangan.",
        "Andaikan dua nilai limit, pilih dua lingkungan terpisah, gunakan definisinya, lalu tunjukkan pertentangannya.",
        "Contoh: dua nilai limit yang berjarak positif tidak dapat keduanya memenuhi definisi. Latihan: susun bukti ketunggalan "
        "limit barisan sebagai pembanding.",
        "Pembahasan tidak membahas limit yang tidak ada; ketunggalan bila ada yang dibuktikan.",
        "Subbab ini melanjutkan definisi limit Bab 3 dan menjadi teorema pertama.",
        "Memakai jarak yang sama untuk kedua nilai limit sehingga lingkungannya tidak terpisah.",
        S3,
    ),
    s(
        "Sifat aritmetika limit",
        "Pembaca mampu membuktikan sifat penjumlahan dan perkalian limit.",
        ["Ketaksamaan segitiga", "Batas suku", "Pembagian epsilon"],
        "Pembuktian sifat penjumlahan memakai ketaksamaan segitiga dengan membagi epsilon menjadi dua bagian. Sifat perkalian "
        "memerlukan pembatasan salah satu faktor lebih dahulu agar hasil kalinya kecil.",
        "Taksir selisihnya dengan ketaksamaan segitiga, bagi epsilon, lalu pilih delta terkecil yang memenuhi kedua bagian.",
        "Contoh: pembuktian limit jumlah menuntut delta yang membuat masing-masing suku kurang dari setengah epsilon. Latihan: "
        "susun bukti serupa untuk limit selisih.",
        "Pembahasan tidak membahas hasil bagi secara panjang; syarat penyebutnya tidak nol disebut.",
        "Subbab ini melanjutkan Subbab A dan menjadi teorema inti.",
        "Memakai delta yang sama untuk dua suku tanpa mengambil yang terkecil.",
        S1,
    ),
    s(
        "Sifat urutan dan pengapit",
        "Pembaca mampu membuktikan sifat urutan dan teorema pengapit.",
        ["Ketaksamaan yang dipertahankan", "Tiga fungsi", "Pertentangan"],
        "Limit mempertahankan ketaksamaan tak tegas, dan fungsi yang terapit dua fungsi lain yang limitnya sama memiliki limit yang "
        "sama pula. Kedua sifat itu dibuktikan langsung dari definisi.",
        "Susun ketiga ketaksamaannya, gunakan definisi pada kedua fungsi pengapit, lalu simpulkan limit fungsi yang diapitnya.",
        "Contoh: fungsi yang nilainya di antara dua fungsi menuju nol juga menuju nol. Latihan: apit fungsi sinus dibagi peubah di "
        "sekitar nol.",
        "Pembahasan tidak membahas ketaksamaan tegas; ketaksamaan tak tegas dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi teorema kedua.",
        "Menyimpulkan limit fungsi yang diapit dari satu pengapit saja.",
        S4,
    ),
    s(
        "Limit komposisi",
        "Pembaca mampu menjelaskan syarat pada limit komposisi.",
        ["Kekontinuan fungsi luar", "Nilai antara", "Syarat tambahan"],
        "Limit komposisi dapat dipindahkan ke dalam fungsi luar bila fungsi luar kontinu di titik limit yang bersangkutan. Tanpa "
        "syarat itu, pemindahan tersebut tidak sah.",
        "Periksa kekontinuan fungsi luarnya, periksa nilai antara yang terlibat, lalu pindahkan limitnya bila syaratnya terpenuhi.",
        "Contoh: memindahkan limit ke dalam fungsi akar sah bila nilai limitnya positif. Latihan: tentukan syarat untuk fungsi luar "
        "berupa nilai mutlak.",
        "Pembahasan tidak membahas kasus nilai antara yang tidak tercapai; kekontinuan dipakai sebagai syarat.",
        "Subbab ini melanjutkan Subbab B dan kekontinuan Bab 5.",
        "Memindahkan limit ke dalam fungsi luar tanpa memeriksa kekontinuannya.",
        S2,
    ),
    s(
        "Pemakaian pada perhitungan limit",
        "Pembaca mampu memakai teorema limit untuk menghitung limit secara sah.",
        ["Langkah yang dirujuk", "Bukan manipulasi bebas", "Pemeriksaan"],
        "Perhitungan limit yang sah menyebut teorema yang dipakai pada tiap langkah. Manipulasi aljabar tanpa rujukan membuat "
        "bukti tidak lengkap meskipun hasilnya benar.",
        "Tulis langkahnya, rujuk teoremanya, lalu periksa bahwa syarat tiap teorema terpenuhi.",
        "Contoh: menghitung limit polinomial memakai sifat aritmetika dan kekontinuan polinomial secara bertahap. Latihan: hitung "
        "limit fungsi rasional dengan menyebut rujukannya.",
        "Pembahasan tidak membahas perhitungan limit bentuk tak tentu; kasus yang dapat dirujuk dipakai.",
        "Subbab ini menutup Bab 8 dan menyambung ke turunan Bab 9.",
        "Menghitung limit dengan membagi peubah tanpa memeriksa apakah nilainya nol.",
        S1,
    ),
)

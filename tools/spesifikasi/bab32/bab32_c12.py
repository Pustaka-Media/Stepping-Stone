# -*- coding: utf-8 -*-
"""bab32_c12.py — Bab 12 Buku 32: Deret Taylor Fungsi Komposisi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret fungsi komposisi lewat substitusi."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh komposisi seperti e^{x²} dan sin(x²)."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 substitusi pada deret Taylor."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh komposisi dan pengaruhnya pada daerah."

BAB = bab(
    "Deret Taylor Fungsi Komposisi",
    "Bab ini memakai substitusi ke deret yang sudah dikenal untuk memperoleh deret fungsi komposisi tanpa menghitung "
    "turunan berulang.",
    "Substitusi hanya sah bila nilai dalam fungsi berada di daerah kekonvergenan deret asalnya. Syarat ini yang paling "
    "sering terlewat pada penghitungan komposisi.",
    s(
        "Substitusi ke deret baku",
        "Pembaca mampu memperoleh deret fungsi komposisi dengan mensubstitusikan bentuk dalam ke deret baku.",
        ["Deret baku e^u", "Substitusi u = g(x)", "Penyesuaian pangkat"],
        "Bila g(x) berada di daerah deret baku, deret komposisi diperoleh dengan mengganti variabel deret itu oleh g(x). "
        "Hasilnya deret dalam pangkat g(x) yang dapat disusun ulang.",
        "Pilih deret baku, tentukan g(x), lakukan substitusi, susun ulang pangkatnya, lalu tentukan daerah berlakunya.",
        "Contoh: e^{x²} = ∑ x^{2k}/k! yang berlaku untuk semua x. Latihan: tulis deret sin(x²) sampai tiga suku.",
        "Pembahasan tidak membahas komposisi dua fungsi yang keduanya bukan fungsi dasar.",
        "Subbab ini melanjutkan deret dasar Bab 3 dan menjadi cara utama bab ini.",
        "Mensubstitusikan g(x) tanpa memeriksa apakah nilainya di dalam daerah deret asal.",
        S2,
    ),
    s(
        "Daerah berlaku setelah komposisi",
        "Pembaca mampu menentukan daerah berlaku deret komposisi dari syarat deret asalnya.",
        ["Syarat |g(x)| < R", "Ketaksamaan dalam x", "Penulisan selang"],
        "Daerah komposisi ditentukan oleh syarat nilai g(x) berada di dalam radius deret asal. Syarat itu diselesaikan "
        "menjadi ketaksamaan dalam x.",
        "Tulis syarat |g(x)| < R, selesaikan untuk x, lalu periksa titik batasnya.",
        "Contoh: ln(1 + x²) berlaku untuk |x²| < 1 yaitu |x| < 1. Latihan: tentukan daerah untuk 1/(1 + x²).",
        "Pembahasan tidak membahas kasus yang syaratnya menghasilkan himpunan kosong; kasus itu dihindari.",
        "Subbab ini melanjutkan Subbab A dan menjadi syarat keabsahan seluruh contoh.",
        "Menyalin daerah deret asal tanpa menerjemahkannya ke x.",
        S1,
    ),
    s(
        "Komposisi menghasilkan deret berlubang",
        "Pembaca mampu menangani komposisi yang hanya memunculkan pangkat kelipatan.",
        ["Pangkat kelipatan dua atau tiga", "Suku yang hilang", "Penulisan indeks"],
        "Komposisi dengan g(x) = x² hanya memunculkan pangkat genap, sehingga banyak suku deret hilang. Penulisan "
        "indeksnya harus disesuaikan agar tidak menuliskan suku yang sebenarnya nol.",
        "Substitusikan g(x), kumpulkan pangkat yang muncul, lalu tulis indeks yang sesuai untuk pangkat kelipatan itu.",
        "Contoh: cos(x²) = 1 − x⁴/2 + x⁸/24 − ... hanya memuat pangkat kelipatan empat. Latihan: tulis tiga suku pertama "
        "sin(x³).",
        "Pembahasan tidak memakai komposisi dengan pangkat pecahan; contoh dibatasi pangkat bulat.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal integrasi deret berlubang.",
        "Menuliskan suku yang sebenarnya nol karena pangkatnya tidak muncul.",
        S4,
    ),
    s(
        "Komposisi dan turunan berulang",
        "Pembaca mampu membandingkan hasil substitusi dengan hasil turunan berulang pada satu contoh.",
        ["Turunan komposisi", "Aturan rantai", "Kesamaan hasil"],
        "Menghitung deret komposisi lewat turunan berulang menuntut aturan rantai berlapis, sedangkan substitusi memberi "
        "hasil yang sama dengan jauh lebih sedikit langkah.",
        "Hitung dua cara pada satu contoh, bandingkan hasilnya, lalu simpulkan kehematan substitusi.",
        "Contoh: e^{2x} lewat substitusi memberi ∑ 2^k x^k/k!, sama dengan hasil turunan berulang. Latihan: bandingkan "
        "kedua cara untuk cos(2x).",
        "Pembahasan tidak menuntut penurunan lengkap dengan aturan rantai; cukup dua orde pertama.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan praktis pemakaian substitusi.",
        "Menurunkan komposisi tanpa menerapkan aturan rantai pada faktor dalamnya.",
        S3,
    ),
    s(
        "Menyusun deret komposisi yang lebih rumit",
        "Pembaca mampu menyusun deret komposisi gabungan seperti e^{x} sin x lewat perkalian deret sederhana.",
        ["Komposisi dan perkalian", "Pengumpulan suku", "Pemeriksaan daerah"],
        "Komposisi gabungan dapat memerlukan substitusi lalu perkalian deret. Setiap langkah memperhatikan daerah "
        "berlakunya sendiri.",
        "Substitusikan lebih dahulu, kalikan bila perlu, kumpulkan suku menurut pangkat, lalu tentukan daerah hasilnya.",
        "Contoh: e^{x} sin x sampai orde tiga memberi x + x² + x³/3. Latihan: hitung cos x · sin x sampai orde lima.",
        "Pembahasan tidak menuntut orde lebih dari lima; contoh dipilih agar pengumpulannya masih ringkas.",
        "Subbab ini menutup Bab 12 dan menyambung ke latihan pengembangan Bab 13.",
        "Mengalikan deret tanpa memeriksa daerah irisan keduanya.",
        S2,
    ),
)

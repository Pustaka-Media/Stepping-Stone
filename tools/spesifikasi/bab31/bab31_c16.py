# -*- coding: utf-8 -*-
"""bab31_c16.py — Bab 16 Buku 31: Jembatan ke Deret Taylor: Dari Koefisien ke Turunan Fungsi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 dari deret pangkat ke Taylor."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, penurunan koefisien dari turunan fungsi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 jembatan ke deret Taylor."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh koefisien dari turunan di pusat."

BAB = bab(
    "Jembatan ke Deret Taylor: Dari Koefisien ke Turunan Fungsi",
    "Bab ini menutup Buku 31 dengan menunjukkan bahwa koefisien deret pangkat suatu fungsi ditentukan oleh turunan "
    "fungsi itu di pusatnya.",
    "Pembahasan berhenti pada bentuk koefisien. Sisa Taylor, batas galat, dan pemilihan orde menjadi isi Buku 32 Bab 7 "
    "dan Bab 8.",
    s(
        "Dari deret ke turunan fungsi",
        "Pembaca mampu memperoleh turunan fungsi dari deret pangkatnya lewat penurunan suku demi suku.",
        ["Turunan deret", "Evaluasi di pusat", "Hubungan berulang"],
        "Menurunkan deret pangkat memberi deret turunan fungsi itu di dalam radiusnya. Mengevaluasi hasilnya di pusat "
        "memberi nilai turunan fungsi di titik itu.",
        "Turunkan deretnya, evaluasi di pusat, lalu catat nilai turunan yang diperoleh.",
        "Contoh: dari ∑ x^k diperoleh f'(0) = 1 dan f''(0) = 2. Latihan: tentukan f'(0) dan f''(0) untuk ∑ x^k/k!.",
        "Pembahasan tidak membuktikan keabsahan penurunan deret; sifat itu dipakai dari Bab 6.",
        "Subbab ini melanjutkan operasi turunan Bab 6 dan menjadi langkah pertama bab ini.",
        "Mengevaluasi turunan deret di titik selain pusat sehingga koefisiennya tidak langsung terbaca.",
        S2,
    ),
    s(
        "Rumus koefisien dari turunan",
        "Pembaca mampu menyusun koefisien deret pangkat dari nilai turunan di pusat.",
        ["Rumus c_k = f^{(k)}(a)/k!", "Peran faktorial", "Pemeriksaan dua koefisien"],
        "Koefisien ke-k deret pangkat suatu fungsi adalah turunan ke-k di pusat dibagi k!. Faktorial muncul karena setiap "
        "penurunan menyisakan faktor pangkat.",
        "Hitung turunan sampai orde yang diperlukan, evaluasi di pusat, bagi dengan faktorialnya, lalu susun deretnya.",
        "Contoh: f(x) = e^{2x} memberi c_k = 2^k/k!. Latihan: tentukan tiga koefisien pertama untuk f(x) = e^{−x}.",
        "Pembahasan tidak menuntut penurunan rumus umum untuk semua fungsi; cukup fungsi yang turunannya berpola.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti jembatan ke Buku 32.",
        "Membagi turunan dengan pangkat alih-alih dengan faktorialnya.",
        S3,
    ),
    s(
        "Kecocokan dengan deret yang sudah dikenal",
        "Pembaca mampu memeriksa bahwa rumus koefisien memberi hasil yang sama dengan deret yang diperoleh lewat operasi.",
        ["Deret geometri", "Koefisien hasil rumus", "Kesamaan hasil"],
        "Rumus koefisien harus memberi hasil yang sama dengan deret yang diperoleh lewat operasi pada Bab 7 sampai Bab 9. "
        "Kesamaan ini menjadi pemeriksaan konsistensi teori.",
        "Tentukan koefisien lewat rumus turunan, bandingkan dengan deret hasil operasi, lalu simpulkan kesesuaiannya.",
        "Contoh: untuk 1/(1 − x), rumus memberi c_k = 1 yang sama dengan deret geometri. Latihan: periksa "
        "1/(1 + x) dengan kedua cara.",
        "Pembahasan tidak menuntut pembuktian ketunggalan; ketunggalan dipakai dari Bab 9.",
        "Subbab ini melanjutkan Subbab B dan memakai keunikan koefisien Bab 9.",
        "Menyimpulkan ketidaksesuaian tanpa memeriksa ulang perhitungan turunannya.",
        S1,
    ),
    s(
        "Fungsi yang turunannya berpola",
        "Pembaca mampu memilih fungsi yang turunannya membentuk pola sehingga koefisiennya mudah ditulis.",
        ["Pola berulang", "Pola berganti tanda", "Pola berfaktorial"],
        "Fungsi eksponen memiliki turunan yang berulang tanpa berubah, sinus dan kosinus berganti dengan pola empat, "
        "sedangkan fungsi rasional memberi pola berfaktorial. Pengenalan pola ini mempercepat penulisan koefisien.",
        "Hitung empat turunan pertama, kenali polanya, tulis koefisien umumnya, lalu periksa pada orde yang lebih tinggi.",
        "Contoh: f(x) = cos x memberi pola 1; 0; −1; 0; 1; ... pada koefisiennya. Latihan: tentukan pola koefisien untuk "
        "f(x) = sin x.",
        "Pembahasan tidak menuntut penulisan rumus koefisien dengan notasi indeks ganda; pola cukup dijelaskan.",
        "Subbab ini melanjutkan Subbab B dan menyiapkan pengembangan fungsi dasar pada Buku 32 Bab 3.",
        "Menyimpulkan pola dari dua turunan saja sehingga tandanya keliru pada orde berikutnya.",
        S4,
    ),
    s(
        "Batas Buku 31 dan sambutan Buku 32",
        "Pembaca mampu menjelaskan apa yang belum tercakup dan apa yang akan dibahas berikutnya.",
        ["Yang sudah dibangun", "Yang belum dibahas", "Sambungan ke Buku 32"],
        "Buku 31 sudah membangun bentuk, radius, interval, dan operasi deret pangkat beserta koefisien dari turunan. Yang "
        "belum dibahas adalah sisa Taylor, batas galat, dan pemilihan orde aproksimasi.",
        "Daftar yang sudah dibahas, daftar yang belum, lalu hubungkan dengan judul bab pada Buku 32.",
        "Contoh: aproksimasi e dengan lima suku memerlukan batas galat yang baru dibahas pada Buku 32. Latihan: sebutkan "
        "dua pertanyaan yang belum terjawab oleh Buku 31.",
        "Pembahasan tidak menjanjikan materi di luar cakupan Buku 32; rujukan dibatasi pada bab yang ada.",
        "Subbab ini menutup Bab 16 dan menutup Buku 31.",
        "Menganggap Buku 31 sudah menjawab pertanyaan ketelitian aproksimasi.",
        S1,
    ),
)

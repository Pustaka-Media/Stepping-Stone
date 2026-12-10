# -*- coding: utf-8 -*-
"""bab29_c02.py — Bab 2 Buku 29: Batas Barisan: Definisi dan Uji Dasar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 definisi limit barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian definisi kerja limit barisan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 limit barisan dan contoh dasar."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, uji dasar dan contoh barisan divergen."

BAB = bab(
    "Batas Barisan: Definisi dan Uji Dasar",
    "Bab ini menetapkan arti limit barisan dan menyediakan uji cepat untuk menilai kekonvergenan barisan sederhana.",
    "Definisi dipakai dalam bentuk kerja: cukup menuntut suku-suku akhirnya sedekat apa pun ke satu nilai. "
    "Penyusunan bukti epsilon-N yang formal disimpan untuk Buku 39.",
    s(
        "Gagasan limit sebagai tujuan suku-suku",
        "Pembaca mampu menjelaskan arti a_n → L melalui perilaku suku-suku jauh, bukan melalui satu suku tertentu.",
        ["Suku-suku akhir mendekati L", "Jarak |a_n − L| mengecil", "Peran indeks besar"],
        "Barisan {a_n} konvergen ke L bila untuk indeks yang cukup besar, suku a_n berada sedekat apa pun yang "
        "diinginkan ke L. Yang menentukan bukan suku awal, melainkan perilaku pada indeks besar.",
        "Hitung beberapa suku jauh, periksa jaraknya ke calon limit, lalu simpulkan arah perilakunya.",
        "Contoh: a_n = 1/n memberi a_10 = 0,1; a_100 = 0,01; a_1000 = 0,001 sehingga arahnya ke 0. Latihan: ulangi "
        "untuk a_n = 1/n² dan a_n = 3 + 1/n.",
        "Tidak menuntut barisan mencapai limitnya; nilai limit boleh tidak pernah muncul sebagai suku.",
        "Subbab ini melanjutkan barisan sebagai fungsi pada Bab 1 dan menjadi dasar seluruh pembahasan limit berikutnya.",
        "Menyimpulkan limit dari tiga suku pertama sehingga perilaku jangka panjang tidak terbaca.",
        S1,
    ),
    s(
        "Definisi kerja dengan epsilon dan N",
        "Pembaca mampu memakai syarat epsilon-N sebagai alat periksa, lalu menentukan N untuk toleransi tertentu.",
        ["Toleransi epsilon", "Ambang indeks N", "Kuantor untuk setiap dan ada"],
        "a_n → L berarti untuk setiap epsilon > 0 ada bilangan asli N sehingga |a_n − L| < epsilon untuk semua "
        "n ≥ N. Epsilon mengatur ketelitian, N menyatakan seberapa jauh suku harus dihitung.",
        "Tetapkan epsilon, selesaikan |a_n − L| < epsilon menjadi n > sesuatu, lalu ambil N sebagai pembulatan ke atas.",
        "Contoh: untuk a_n = 1/n dan L = 0, syarat 1/n < 0,01 memberi n > 100 sehingga N = 101. Latihan: tentukan N "
        "untuk epsilon = 0,001 pada barisan yang sama.",
        "Bukti formal lengkap dengan penyusunan kuantor menjadi isi Buku 39; di sini definisi hanya dipakai memeriksa.",
        "Subbab ini memperjelas gagasan Subbab A dan menjadi acuan pembuktian pada Bab 15 serta barisan Cauchy pada Bab 12.",
        "Membalik peran epsilon dan N sehingga ambang indeks ditetapkan lebih dahulu daripada toleransi.",
        S2,
    ),
    s(
        "Barisan konstan dan barisan 1/n^p",
        "Pembaca mampu menentukan limit barisan konstan dan barisan pangkat kebalikan secara langsung.",
        ["Limit barisan konstan", "Perilaku 1/n^p untuk p > 0", "Kasus p = 1 sebagai acuan"],
        "Barisan konstan a_n = c konvergen ke c karena jaraknya nol sejak suku pertama. Barisan 1/n^p konvergen ke 0 "
        "untuk setiap p > 0, dan makin besar p makin cepat penurunannya.",
        "Kenali bentuk barisan, tentukan pangkat penyebutnya, lalu tuliskan limitnya beserta alasan singkatnya.",
        "Contoh: 1/√n → 0 karena p = 1/2 > 0, sedangkan 1/n³ → 0 lebih cepat sehingga a_10 = 0,001. Latihan: "
        "tentukan limit 5, 5, 5, ... dan limit 1/n^0,5.",
        "Pembahasan hanya memakai p > 0; kasus p ≤ 0 dibahas sebagai barisan divergen pada Subbab E.",
        "Subbab ini melanjutkan definisi kerja Subbab B dan menjadi pembanding pada uji integral di Buku 30 Bab 6.",
        "Menganggap 1/n^p menuju 1 karena pangkatnya kecil, padahal limitnya tetap 0.",
        S3,
    ),
    s(
        "Barisan (−1)^n dan barisan yang berayun",
        "Pembaca mampu menunjukkan bahwa barisan berayun tidak konvergen karena suku-sukunya mendekati dua nilai berbeda.",
        ["Dua nilai tujuan berbeda", "Sub-barisan tetap", "Ketidakkonvergenan"],
        "Barisan (−1)^n menghasilkan 1 pada indeks genap dan −1 pada indeks ganjil sehingga tidak dapat mendekati "
        "satu nilai tunggal. Barisan seperti ini divergen, tetapi tetap terbatas.",
        "Pisahkan suku berindeks genap dan ganjil, tentukan nilai tujuan masing-masing, lalu bandingkan keduanya.",
        "Contoh: a_n = (−1)^n + 1/n memberi suku genap menuju 1 dan suku ganjil menuju −1. Latihan: selidiki "
        "b_n = (−1)^n · n/(n+1) dengan cara yang sama.",
        "Pembahasan tidak memakai istilah limit dua arah secara teknis; cukup ditunjukkan dua nilai tujuan berbeda.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan sub-barisan pada Bab 12 serta uji deret berganti pada Buku 30 Bab 13.",
        "Menyebut barisan berayun sebagai konvergen karena semua sukunya terbatas.",
        S4,
    ),
    s(
        "Uji dasar: menebak limit lalu memeriksanya",
        "Pembaca mampu memilih uji cepat yang sesuai untuk barisan rasional, akar, dan eksponen sederhana.",
        ["Bagi pangkat tertinggi", "Rasionalisasi bentuk akar", "Pembandingan dengan barisan baku"],
        "Uji dasar bekerja dengan tiga langkah: tebak nilai limit, sederhanakan bentuk suku umum, lalu periksa "
        "apakah sisa suku menuju nol. Untuk bentuk rasional, pangkat tertinggi pembilang dan penyebut menentukan hasil.",
        "Tebak dari koefisien pangkat tertinggi, bagi pembilang dan penyebut dengan pangkat tertinggi, lalu hitung "
        "limit setiap bagian.",
        "Contoh: (3n² − 1)/(10 + 5n²) → 3/5 karena pangkat tertinggi kedua pihak sama. Contoh lain: (2n)/(n + 3) → 2. "
        "Latihan: tentukan limit (n + 5)/(n² + 1) dan (√n)/(√n + 4).",
        "Pembahasan tidak memakai aturan L'Hôpital; cara itu disiapkan pada Bab 10 setelah kaitan limit fungsi dibuka.",
        "Subbab ini merangkum Subbab A sampai D dan menjadi bekal teorema aritmetika limit pada Bab 6.",
        "Membagi hanya pembilang atau hanya penyebut sehingga bentuk barunya tidak setara.",
        S2,
    ),
)

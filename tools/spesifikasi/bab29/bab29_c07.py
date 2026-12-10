# -*- coding: utf-8 -*-
"""bab29_c07.py — Bab 7 Buku 29: Barisan Geometri, Aritmetika, dan Polinomial."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 barisan geometri dan limit r^n."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.2 barisan geometri dan penerapannya."
S3 = "Paul's Online Math Notes, *Calculus II — Sequences*, bagian barisan geometri dan tujuh kasus r^n."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, contoh barisan aritmetika dan geometri."

BAB = bab(
    "Barisan Geometri, Aritmetika, dan Polinomial",
    "Bab ini mengelompokkan barisan menurut pola beda dan rasio, lalu menetapkan kapan tiap jenisnya konvergen.",
    "Rumus jumlah deret geometri tak hingga tidak dibahas di sini; rumus itu menjadi isi Buku 30 Bab 2. Bab ini "
    "hanya membicarakan barisannya, bukan jumlahnya.",
    s(
        "Barisan aritmetika dan pertumbuhannya",
        "Pembaca mampu mengenali barisan aritmetika, menuliskan suku umumnya, dan menjelaskan mengapa ia divergen.",
        ["Beda tetap d", "Suku umum a + (n−1)d", "Divergensi kecuali d = 0"],
        "Barisan aritmetika memiliki beda tetap: a_{n+1} − a_n = d. Suku umumnya a_n = a_1 + (n − 1)d sehingga "
        "barisannya divergen untuk d ≠ 0 dan konstan untuk d = 0.",
        "Hitung selisih dua suku berurutan, tentukan d, tulis suku umum, lalu simpulkan perilakunya untuk n besar.",
        "Contoh: 3, 8, 13, 18, ... memiliki d = 5 sehingga a_n = 5n − 2 dan menuju ∞. Latihan: tentukan suku ke-20 "
        "barisan 7, 11, 15, ...",
        "Pembahasan tidak memakai barisan aritmetika untuk uji deret; deret aritmetika selalu divergen.",
        "Subbab ini melanjutkan pola suku pada Bab 1 dan menjadi pembanding bagi barisan geometri pada Subbab B.",
        "Menganggap barisan aritmetika dengan d kecil tetap konvergen karena pertambahannya lambat.",
        S4,
    ),
    s(
        "Barisan geometri dan rasio tetap",
        "Pembaca mampu menuliskan suku umum barisan geometri dan membaca perilakunya dari nilai rasionya.",
        ["Rasio tetap r", "Suku umum a r^{n−1}", "Tanda suku bergantung r"],
        "Barisan geometri memiliki rasio tetap: a_{n+1}/a_n = r. Suku umumnya a_n = a_1 r^{n−1}, dan perilakunya "
        "untuk n besar sepenuhnya ditentukan oleh nilai r.",
        "Bagi dua suku berurutan, tentukan r, tulis suku umum, lalu bandingkan |r| dengan 1.",
        "Contoh: 5, 15, 45, ... memiliki r = 3 sehingga menuju ∞; 8; 4; 2; 1; ... memiliki r = 1/2 sehingga menuju 0. "
        "Latihan: tentukan suku ke-8 barisan 3; 1,5; 0,75; ...",
        "Pembahasan hanya menyangkut barisan; penjumlahan suku-sukunya dibahas pada Buku 30 Bab 2.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar Subbab C serta uji rasio di Buku 30 Bab 10.",
        "Menghitung rasio dengan membagi suku yang tidak berurutan sehingga rasionya keliru.",
        S1,
    ),
    s(
        "Limit r^n menurut nilai r",
        "Pembaca mampu menentukan limit r^n untuk semua nilai r tanpa terkecuali.",
        ["Kasus |r| < 1", "Kasus r = 1", "Kasus r = −1 dan |r| > 1"],
        "Barisan r^n menuju 0 bila |r| < 1, tetap 1 bila r = 1, berayun tanpa limit bila r = −1, dan membesar tanpa "
        "batas bila |r| > 1. Khusus r = 0 barisannya nol sejak suku kedua.",
        "Tentukan nilai mutlak r, bandingkan dengan 1, periksa tanda negatifnya, lalu tetapkan perilakunya.",
        "Contoh: (0,9)^n → 0; (−0,5)^n → 0; (−1)^n divergen; (1,1)^n → ∞. Latihan: tentukan limit (2/3)^n dan "
        "(−4/3)^n.",
        "Pembahasan memakai konvensi bahwa r^n untuk n bilangan asli tidak menimbulkan kasus 0^0.",
        "Subbab ini melanjutkan Subbab B dan dipakai pada deret geometri Buku 30 Bab 2 serta deret pangkat Buku 31 Bab 2.",
        "Menyimpulkan (−1)^n menuju 0 hanya karena nilai mutlaknya tidak membesar.",
        S3,
    ),
    s(
        "Barisan polinomial dan derajatnya",
        "Pembaca mampu menentukan limit barisan polinomial dari tanda dan derajat suku tertingginya.",
        ["Suku berderajat tertinggi", "Tanda koefisien terdepan", "Perilaku menuju ±∞"],
        "Pada barisan polinomial, suku berderajat tertinggi menentukan perilaku untuk n besar. Derajat positif memberi "
        "divergensi menuju ±∞ sesuai tanda koefisien terdepannya.",
        "Tentukan derajat dan koefisien terdepan, abaikan suku berderajat rendah, lalu simpulkan arah divergensinya.",
        "Contoh: a_n = −2n³ + 100n menuju −∞ karena suku −2n³ mendominasi. Latihan: tentukan perilaku "
        "b_n = 5n² − 1000n + 7 untuk n besar.",
        "Pembahasan tidak membahas pendekatan polinomial pada fungsi lain; itu masuk Buku 32 Bab 2.",
        "Subbab ini melanjutkan bentuk rasional Bab 6 dan menjadi bahan perbandingan pangkat pada Bab 8.",
        "Menyimpulkan limit dari suku berderajat rendah yang nilainya kebetulan lebih besar pada n kecil.",
        S2,
    ),
    s(
        "Membandingkan ketiga jenis barisan",
        "Pembaca mampu memilih langkah pemeriksaan yang tepat berdasarkan jenis barisan yang dihadapi.",
        ["Ciri beda tetap", "Ciri rasio tetap", "Ciri bentuk polinomial"],
        "Ketiga jenis barisan dibedakan oleh cara memperoleh suku berikutnya: penambahan tetap, perkalian tetap, atau "
        "rumus polinomial. Pengenalan jenis ini menentukan uji mana yang dipakai lebih dahulu.",
        "Periksa selisih, lalu rasio, lalu bentuk rumus, kemudian pilih uji yang sesuai dan tuliskan kesimpulannya.",
        "Contoh: 2, 6, 18, 54, ... bergaris r = 3 sehingga divergen, bukan aritmetika. Latihan: klasifikasikan "
        "1, 4, 9, 16, ... dan 1, 3, 5, 7, ...",
        "Pembahasan tidak memaksa satu klasifikasi tunggal; barisan tertentu dapat ditulis dalam lebih dari satu bentuk.",
        "Subbab ini menutup Bab 7 dan menyambung ke perbandingan laju pertumbuhan pada Bab 8.",
        "Mengklasifikasikan barisan hanya dari selisih pertama tanpa memeriksa keseragaman polanya.",
        S1,
    ),
)

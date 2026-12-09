# -*- coding: utf-8 -*-
"""bab30_c09.py — Bab 9 Buku 30: Uji pangkat p."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.3 deret p."
S2 = "Paul's Online Math Notes, *Calculus II — Special Series*, bagian p-series dan contohnya."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.3 deret p dan sifatnya."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh deret p dengan eksponen pecahan."

BAB = bab(
    "Uji pangkat p",
    "Bab ini menetapkan kekonvergenan deret berbentuk ∑ 1/k^p secara ringkas dan memakainya sebagai pembanding baku.",
    "Batas p = 1 menjadi garis pemisah: untuk p > 1 konvergen, untuk p ≤ 1 divergen. Pangkat yang bergantung pada k "
    "tidak dibahas di sini.",
    s(
        "Bentuk deret p dan batas pemisahnya",
        "Pembaca mampu menyatakan sifat deret p dan menempatkan p = 1 sebagai batas.",
        ["Bentuk 1/k^p", "Konvergen untuk p > 1", "Divergen untuk p ≤ 1"],
        "Deret ∑ 1/k^p konvergen tepat bila p > 1. Untuk p = 1 deretnya harmonik yang divergen, dan untuk p < 1 sukunya "
        "menurun terlalu lambat.",
        "Kenali bentuknya, tentukan nilai p, bandingkan dengan 1, lalu simpulkan kekonvergenannya.",
        "Contoh: ∑ 1/k^{1,1} konvergen karena p > 1, sedangkan ∑ 1/k^{0,99} divergen. Latihan: tentukan sifat "
        "∑ 1/k^{2/3}.",
        "Pembahasan tidak mengulang bukti lewat uji integral; buktinya sudah ada pada Bab 6 Subbab D.",
        "Subbab ini merangkum uji integral Bab 6 dan menjadi pembanding baku bagi Bab 7 dan Bab 8.",
        "Menganggap semua pangkat pecahan menghasilkan deret divergen.",
        S2,
    ),
    s(
        "Deret p pada pangkat pecahan",
        "Pembaca mampu menilai deret p dengan pangkat pecahan dengan membandingkannya terhadap 1.",
        ["Pangkat rasional", "Perbandingan dengan satu", "Bentuk akar"],
        "Pangkat pecahan diperlakukan sama seperti pangkat lain: yang menentukan hanya apakah nilainya lebih besar atau "
        "lebih kecil dari 1. Bentuk akar hanyalah penulisan lain dari pangkat pecahan.",
        "Ubah bentuk akar menjadi pangkat, tentukan nilainya terhadap 1, lalu simpulkan.",
        "Contoh: ∑ 1/√k sama dengan ∑ 1/k^{0,5} sehingga divergen. Latihan: tentukan sifat ∑ 1/∛(k²).",
        "Pembahasan tidak memakai bentuk akar bersarang; hanya akar tunggal.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal penanganan akar pada uji batas Bab 8.",
        "Memakai pangkat dua pada akar tanpa mengubahnya menjadi pangkat pecahan.",
        S4,
    ),
    s(
        "Pemakaian deret p sebagai pembanding",
        "Pembaca mampu memilih deret p yang tepat sebagai pembanding pada uji banding.",
        ["Selisih pangkat", "Pembanding baku", "Pemeriksaan arah"],
        "Pembanding pada uji banding hampir selalu berupa deret p. Pangkatnya ditentukan oleh selisih pangkat tertinggi "
        "pembilang dan penyebut.",
        "Tentukan selisih pangkat, tulis pembanding 1/k^p, periksa sifatnya, lalu jalankan uji banding.",
        "Contoh: untuk ∑ (k + 1)/(k³ + 2) dipilih pembanding 1/k² sehingga konvergen. Latihan: pilih pembanding untuk "
        "∑ (k² + 3)/(k⁴ + k).",
        "Pembahasan tidak memakai pembanding geometri pada deret rasional; pilihan itu hanya untuk deret berpangkat tetap.",
        "Subbab ini melanjutkan Subbab A dan menjadi jembatan ke uji banding batas Bab 8.",
        "Menentukan pangkat pembanding dari suku berpangkat rendah.",
        S1,
    ),
    s(
        "Deret p yang digeser dan dikalikan konstanta",
        "Pembaca mampu menangani deret p dengan indeks awal bergeser atau pengali konstanta.",
        ["Pergeseran indeks", "Pengali konstanta", "Sifat yang tetap"],
        "Pergeseran indeks awal dan pengali konstanta tidak mengubah kekonvergenan deret p. Keduanya hanya mengubah "
        "nilai jumlahnya, bukan sifatnya.",
        "Periksa bentuknya, keluarkan konstanta, tetapkan indeks awal, lalu simpulkan berdasarkan nilai p saja.",
        "Contoh: ∑ dari k=2 sampai tak hingga 5/k³ konvergen karena p = 3 > 1. Latihan: tentukan sifat "
        "∑ dari k=3 2/k^{0,5}.",
        "Pembahasan tidak menghitung nilai jumlah deret p; hanya sifatnya yang ditetapkan.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal sifat deret konvergen Bab 4.",
        "Menyimpulkan deret p divergen karena indeks awalnya bukan 1.",
        S3,
    ),
    s(
        "Batas uji pangkat p",
        "Pembaca mampu mengenali deret yang tidak termasuk deret p dan memilih uji lain.",
        ["Pangkat bergantung pada k", "Suku tambahan pada pangkat", "Peralihan uji"],
        "Deret p hanya mencakup pangkat tetap. Bila pangkatnya bergantung pada k atau penyebutnya memuat tambahan yang "
        "tumbuh, deretnya memerlukan uji banding atau uji rasio.",
        "Periksa apakah pangkatnya tetap, bila tidak beralih ke uji banding atau rasio, lalu tuliskan alasannya.",
        "Contoh: ∑ 1/k^k bukan deret p sehingga memerlukan uji akar. Latihan: tentukan uji untuk ∑ 1/(k² + 1).",
        "Pembahasan tidak menuntut penyelesaian deret yang sangat rumit; pemilihan uji yang tepat menjadi fokus.",
        "Subbab ini menutup Bab 9 dan menyambung ke uji rasio Bab 10.",
        "Memakai uji p pada deret dengan pangkat yang bergantung pada indeks.",
        S2,
    ),
)

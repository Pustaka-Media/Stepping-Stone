# -*- coding: utf-8 -*-
"""bab30_c06.py — Bab 6 Buku 30: Uji Integral dan Kaitannya dengan Buku 12."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.3 uji integral."
S2 = "Paul's Online Math Notes, *Calculus II — Integral Test*, syarat dan contoh penerapan uji integral."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.3 uji integral dan deret p."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, bukti uji integral lewat perbandingan persegi panjang."

BAB = bab(
    "Uji Integral dan Kaitannya dengan Buku 12",
    "Bab ini menghubungkan deret dengan integral tak wajar sehingga konvergensi deret dapat disimpulkan dari "
    "konvergensi integralnya.",
    "Uji integral menuntut tiga syarat: fungsi kontinu, positif, dan menurun. Kaitannya dengan integral tak wajar "
    "Buku 12 dinyatakan sebagai landasan, tanpa mengulang teknik integrasi.",
    s(
        "Syarat berlakunya uji integral",
        "Pembaca mampu memeriksa ketiga syarat sebelum memakai uji integral.",
        ["Kontinu pada selang", "Positif", "Menurun"],
        "Uji integral berlaku bila f kontinu, positif, dan menurun pada [N, ∞) serta f(k) = a_k. Syarat menurun cukup "
        "berlaku akhirnya, tidak harus sejak suku pertama.",
        "Tentukan f dari suku umum, periksa kekontinuan, tanda, dan kemonotonannya lewat turunan, lalu nyatakan syaratnya.",
        "Contoh: f(x) = 1/x² kontinu, positif, dan menurun karena f′(x) = −2/x³ < 0. Latihan: periksa syarat untuk "
        "f(x) = 1/(x ln x) pada x ≥ 2.",
        "Pembahasan tidak membuktikan uji integral; buktinya cukup dirujuk pada perbandingan persegi panjang.",
        "Subbab ini melanjutkan uji divergensi Bab 5 dan menjadi prasyarat Subbab B sampai E.",
        "Memakai uji integral pada fungsi yang tidak monoton sehingga kesimpulannya tidak sah.",
        S2,
    ),
    s(
        "Pernyataan uji dan arti kesetaraannya",
        "Pembaca mampu menyatakan kesetaraan konvergensi deret dan integralnya.",
        ["Deret dan integral searah", "Nilai tidak sama", "Kesimpulan yang diperoleh"],
        "Untuk fungsi yang memenuhi syarat, deret ∑ f(k) konvergen tepat bila integral ∫ f(x) dx dari N sampai tak "
        "hingga konvergen. Keduanya searah, tetapi nilai jumlah dan nilai integralnya tidak sama.",
        "Hitung integralnya, periksa kekonvergenannya, lalu pindahkan kesimpulan itu ke deretnya.",
        "Contoh: ∫ dari 1 sampai ∞ dx/x² = 1 berhingga sehingga ∑ 1/k² konvergen. Latihan: selidiki ∑ 1/k³ lewat "
        "integralnya.",
        "Pembahasan tidak menyamakan jumlah deret dengan nilai integral; keduanya hanya searah kekonvergenannya.",
        "Subbab ini melanjutkan Subbab A dan memakai integral tak wajar Buku 12.",
        "Menuliskan jumlah deret sama dengan nilai integralnya karena keduanya konvergen.",
        S1,
    ),
    s(
        "Bukti pengantar lewat persegi panjang",
        "Pembaca mampu menjelaskan gagasan pembuktian uji integral dengan perbandingan luas persegi panjang.",
        ["Persegi panjang kiri", "Persegi panjang kanan", "Pengapitan jumlah parsial"],
        "Jumlah suku deret dapat diapit oleh luas persegi panjang di bawah dan di atas kurva. Pengapitan ini "
        "menunjukkan deret dan integralnya konvergen bersama-sama.",
        "Gambar persegi panjang pada kurva menurun, bandingkan luasnya dengan jumlah suku, lalu susun ketaksamaannya.",
        "Contoh: untuk f(x) = 1/x diperoleh ∑ dari k=2 sampai n 1/k < ∫ dari 1 sampai n dx/x = ln n. Latihan: susun "
        "ketaksamaan serupa untuk f(x) = 1/x².",
        "Pembahasan tidak menyusun bukti formal lengkap; cukup gagasan pengapitannya.",
        "Subbab ini melanjutkan Subbab B dan menjadi alasan di balik pernyataan uji.",
        "Membalik arah ketaksamaan antara persegi panjang kiri dan kanan.",
        S4,
    ),
    s(
        "Uji integral pada deret harmonik dan deret p",
        "Pembaca mampu memakai uji integral untuk menetapkan kekonvergenan deret p.",
        ["Harmonik p = 1", "Deret p dengan p > 1", "Deret p dengan p ≤ 1"],
        "Deret ∑ 1/k^p konvergen tepat bila p > 1. Untuk p = 1 integralnya ln x yang membesar tanpa batas, sedangkan "
        "untuk p > 1 integralnya berhingga.",
        "Hitung integral x^{−p}, periksa perilakunya di tak hingga, lalu simpulkan menurut nilai p.",
        "Contoh: ∑ 1/k^{1,5} konvergen karena p = 1,5 > 1, sedangkan ∑ 1/k^{0,5} divergen. Latihan: tentukan sifat "
        "∑ 1/k^{0,9}.",
        "Pembahasan tidak mengulang teknik integrasi pangkat; hasil integral dipakai langsung.",
        "Subbab ini melanjutkan Subbab B dan menjadi acuan uji banding pada Bab 7 serta uji p pada Bab 9.",
        "Menyimpulkan deret p dengan p < 1 konvergen karena integralnya berhingga pada batas bawah.",
        S3,
    ),
    s(
        "Taksiran sisa lewat integral",
        "Pembaca mampu menaksir galat penghentian deret dengan membandingkan sisa dan integral.",
        ["Batas sisa", "Pemilihan N", "Ketelitian yang dijamin"],
        "Sisa setelah N suku dibatasi oleh integral fungsi pada selang [N, ∞). Batas ini dipakai untuk memilih N agar "
        "ketelitian yang diinginkan tercapai.",
        "Tulis batas sisanya lewat integral, selesaikan ketaksamaan terhadap N, lalu bulatkan ke atas.",
        "Contoh: untuk ∑ 1/k² sisa setelah N suku kurang dari 1/N sehingga N = 100 memberi galat di bawah 0,01. Latihan: "
        "tentukan N agar galat ∑ 1/k³ di bawah 0,001.",
        "Pembahasan tidak membahas taksiran sisa yang lebih tajam; hanya batas lewat integral.",
        "Subbab ini melanjutkan Subbab B dan menyambung ke penaksiran jumlah pada Bab 19.",
        "Memakai suku pertama sisa sebagai batas tanpa memeriksa arah penurunannya.",
        S2,
    ),
    s(
        "Pilihan antara uji integral dan uji lain",
        "Pembaca mampu memilih uji integral hanya ketika syaratnya mudah diperiksa dan integralnya terhitung.",
        ["Kemudahan syarat", "Kemudahan integral", "Pilihan uji banding"],
        "Uji integral paling tepat bila fungsi mudah diperiksa kemonotonannya dan integralnya sederhana. Bila integralnya "
        "sulit, uji banding atau uji rasio biasanya lebih hemat.",
        "Periksa syarat, coba hitung integralnya, bila terlalu sulit beralih ke uji banding, lalu tuliskan alasannya.",
        "Contoh: ∑ 1/(k² + 1) lebih mudah dibandingkan dengan ∑ 1/k² daripada diintegralkan. Latihan: pilih uji untuk "
        "∑ k e^{−k²}.",
        "Pembahasan tidak menuntut penyelesaian integral yang rumit; pemilihan uji menjadi fokus.",
        "Subbab ini menutup Bab 6 dan menyambung ke uji banding pada Bab 7.",
        "Memaksakan uji integral pada fungsi yang integralnya tidak dapat dihitung secara dasar.",
        S1,
    ),
)

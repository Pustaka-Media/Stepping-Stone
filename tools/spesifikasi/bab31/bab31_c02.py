# -*- coding: utf-8 -*-
"""bab31_c02.py — Bab 2 Buku 31: Radius Konvergensi melalui Uji Rasio dan Akar."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 radius konvergensi."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, penentuan radius dengan uji rasio."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 radius dan interval konvergensi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh radius dari uji akar."

BAB = bab(
    "Radius Konvergensi melalui Uji Rasio dan Akar",
    "Bab ini memakai uji rasio dan uji akar dari Buku 30 untuk menentukan radius konvergensi deret pangkat secara "
    "sistematis.",
    "Radius hanya menyatakan lebar daerah tanpa memutuskan perilaku di titik ujung. Titik ujung diperiksa terpisah "
    "pada Bab 3.",
    s(
        "Definisi radius konvergensi",
        "Pembaca mampu menyatakan arti radius konvergensi dan hubungannya dengan daerah kekonvergenan.",
        ["Bilangan R", "Konvergen untuk |x − a| < R", "Divergen untuk |x − a| > R"],
        "Setiap deret pangkat memiliki radius konvergensi R dengan 0 ≤ R ≤ ∞. Di dalam radius deret konvergen mutlak, "
        "di luar radius deret divergen, dan di titik |x − a| = R perilakunya belum ditentukan.",
        "Tentukan R, tulis daerah dalam bentuk |x − a| < R, lalu tandai bahwa titik ujung masih perlu diperiksa.",
        "Contoh: ∑ x^k/k memiliki R = 1 sehingga konvergen di |x| < 1. Latihan: tentukan R untuk ∑ x^k/k².",
        "Pembahasan tidak membahas deret pangkat dengan R = 0 secara rinci; kasus itu hanya disebut sebagai kemungkinan.",
        "Subbab ini melanjutkan bentuk deret pangkat Bab 1 dan menjadi dasar Subbab B sampai E.",
        "Menganggap radius sudah menentukan perilaku di titik ujungnya.",
        S2,
    ),
    s(
        "Menentukan radius dengan uji rasio",
        "Pembaca mampu menghitung radius konvergensi lewat nisbah koefisien berurutan.",
        ["Nisbah |c_{k+1}/c_k|", "Rumus R = 1/L", "Nisbah yang memuat x"],
        "Uji rasio pada suku mutlak menghasilkan L |x − a|, dengan L = limit |c_{k+1}/c_k|. Deret konvergen bila "
        "|x − a| < 1/L sehingga R = 1/L.",
        "Susun nisbah koefisiennya, hitung limitnya, ambil kebalikannya sebagai R, lalu tulis daerahnya.",
        "Contoh: untuk ∑ x^k/k diperoleh L = 1 sehingga R = 1. Latihan: tentukan R untuk ∑ x^k/k².",
        "Pembahasan tidak memakai uji rasio langsung pada suku yang memuat x; nisbah dihitung pada koefisiennya.",
        "Subbab ini melanjutkan Subbab A dan menjadi prosedur baku pada latihan Bab 11.",
        "Mengambil R sama dengan L sehingga nilainya terbalik.",
        S1,
    ),
    s(
        "Menentukan radius dengan uji akar",
        "Pembaca mampu menghitung radius konvergensi lewat akar ke-k koefisien.",
        ["Akar ke-k dari |c_k|", "Rumus R = 1/L", "Kegunaan pada koefisien berpangkatan"],
        "Uji akar memberi L = limit akar ke-k dari |c_k| sehingga R = 1/L. Cara ini lebih mudah bila koefisiennya "
        "berbentuk pangkat ke-k.",
        "Ambil akar ke-k koefisiennya, sederhanakan, hitung limitnya, lalu ambil kebalikannya sebagai R.",
        "Contoh: untuk ∑ (2^k) x^k diperoleh akar ke-k 2 sehingga R = 1/2. Latihan: tentukan R untuk "
        "∑ (k/(k+1))^k x^k.",
        "Pembahasan tidak memakai uji akar pada deret yang koefisiennya berfaktorial; uji rasio lebih mudah di sana.",
        "Subbab ini melanjutkan Subbab B dan menjadi alternatif yang setara.",
        "Mengambil akar ke-k dari seluruh suku termasuk faktor x.",
        S3,
    ),
    s(
        "Radius tak hingga dan radius nol",
        "Pembaca mampu mengenali deret pangkat dengan radius tak hingga maupun radius nol.",
        ["Koefisien berfaktorial", "Radius tak hingga", "Radius nol"],
        "Radius tak hingga muncul bila koefisiennya menurun sangat cepat, misalnya berfaktorial. Radius nol muncul bila "
        "koefisiennya tumbuh lebih cepat daripada pangkat mana pun.",
        "Hitung L, periksa nilainya, lalu simpulkan R = ∞ bila L = 0 dan R = 0 bila L = ∞.",
        "Contoh: ∑ x^k/k! memiliki R = ∞, sedangkan ∑ k! x^k memiliki R = 0. Latihan: tentukan R untuk "
        "∑ (k!)² x^k.",
        "Pembahasan tidak membahas deret pangkat dengan radius yang bergantung pada titik; radius selalu bilangan tetap.",
        "Subbab ini melanjutkan Subbab B dan C dan menjadi kasus batas pada latihan Bab 11.",
        "Menyebut R = 0 sebagai deret yang tidak terdefinisi padahal deretnya tetap konvergen di pusat.",
        S4,
    ),
    s(
        "Kesetaraan uji rasio dan uji akar pada deret pangkat",
        "Pembaca mampu memilih uji yang lebih hemat dan menyadari kesetaraan hasilnya.",
        ["Hasil yang sama", "Kemudahan hitung", "Pilihan berdasarkan bentuk koefisien"],
        "Untuk deret pangkat, kedua uji memberi radius yang sama bila keduanya berhasil. Pilihan di antara keduanya "
        "semata soal kemudahan perhitungan koefisiennya.",
        "Periksa bentuk koefisiennya, pilih uji yang lebih sederhana, lalu hitung R dan periksa hasilnya pada satu contoh.",
        "Contoh: ∑ x^k/3^k lebih mudah dengan uji akar, sedangkan ∑ x^k/k! lebih mudah dengan uji rasio. Latihan: pilih "
        "uji untuk ∑ (k²) x^k.",
        "Pembahasan tidak menuntut pemakaian kedua uji pada satu deret; pemilihan satu uji dianggap cukup.",
        "Subbab ini menutup Bab 2 dan menyambung ke pemeriksaan titik ujung Bab 3.",
        "Memakai uji akar pada koefisien berfaktorial sehingga perhitungannya menjadi rumit.",
        S2,
    ),
)

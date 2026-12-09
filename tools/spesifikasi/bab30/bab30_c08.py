# -*- coding: utf-8 -*-
"""bab30_c08.py — Bab 8 Buku 30: Uji Perbandingan Asimtotik dan Bentuk Batas."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.4 uji perbandingan batas."
S2 = "Paul's Online Math Notes, *Calculus II — Comparison Test / Limit Comparison*, bagian limit comparison test."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.4 uji perbandingan limit."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh nisbah limit yang berhingga dan tak hingga."

BAB = bab(
    "Uji Perbandingan Asimtotik dan Bentuk Batas",
    "Bab ini memakai limit nisbah antara suku deret dan suku pembanding untuk menetapkan kekonvergenan tanpa menyusun "
    "ketaksamaan antar suku.",
    "Uji ini menuntut suku tak negatif dan limit nisbah yang berhingga positif atau tak hingga. Limit nisbah nol "
    "memerlukan kehati-hatian tersendiri pada Subbab D.",
    s(
        "Pernyataan uji perbandingan batas",
        "Pembaca mampu menyatakan syarat dan kesimpulan uji perbandingan batas.",
        ["Nisbah a_k/b_k", "Limit berhingga positif", "Kesimpulan searah"],
        "Bila a_k, b_k > 0 dan limit a_k/b_k sama dengan L dengan 0 < L < ∞, maka kedua deret konvergen atau keduanya "
        "divergen. Bila L = 0 atau L = ∞, kesimpulannya hanya satu arah.",
        "Pilih pembanding, hitung limit nisbahnya, tentukan nilai L, lalu pilih kesimpulan yang sesuai nilainya.",
        "Contoh: untuk ∑ 1/(k² + 3k) dengan pembanding 1/k² diperoleh L = 1 sehingga deretnya konvergen. Latihan: "
        "selidiki ∑ (2k + 1)/(k³ + 5).",
        "Pembahasan tidak memakai pembanding yang tidak sejenis; pembanding selalu deret p atau geometri.",
        "Subbab ini melanjutkan uji perbandingan Bab 7 dan menjadi alat utama Subbab B sampai E.",
        "Menggunakan kesimpulan dua arah padahal limit nisbahnya nol atau tak hingga.",
        S2,
    ),
    s(
        "Memilih pembanding lewat suku dominan",
        "Pembaca mampu menentukan pembanding secara sistematis dari suku berpangkat tertinggi.",
        ["Pangkat tertinggi pembilang", "Pangkat tertinggi penyebut", "Bentuk pembanding"],
        "Pembanding diperoleh dengan membandingkan pangkat tertinggi pembilang dan penyebut. Hasilnya berupa deret p "
        "dengan pangkat selisih kedua pangkat itu.",
        "Tentukan pangkat tertinggi masing-masing, hitung selisihnya, tulis pembanding 1/k^p, lalu periksa sifatnya.",
        "Contoh: untuk ∑ (k + 2)/(k⁴ + 1) dipilih pembanding 1/k³ sehingga deretnya konvergen. Latihan: pilih "
        "pembanding untuk ∑ (3k² + k)/(k⁵ + 2).",
        "Pembahasan tidak membahas suku dengan akar; bentuk akar ditangani pada Bab 9.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah pertama pemakaian uji batas.",
        "Memilih pembanding dari pangkat tertinggi hanya pada penyebut sehingga pangkatnya keliru.",
        S1,
    ),
    s(
        "Menghitung limit nisbah dengan benar",
        "Pembaca mampu menghitung limit nisbah memakai pembagian pangkat tertinggi.",
        ["Bagi pangkat tertinggi", "Penyederhanaan", "Nilai L yang diperoleh"],
        "Limit nisbah dihitung dengan membagi pembilang dan penyebut dengan pangkat tertinggi. Nilai L yang diperoleh "
        "menentukan jenis kesimpulan yang boleh diambil.",
        "Susun nisbahnya, bagi pangkat tertinggi, sederhanakan, lalu hitung limit setiap bagian.",
        "Contoh: nisbah antara 1/(k² + 3k) dan 1/k² menuju 1. Latihan: hitung nisbah antara (2k + 1)/(k³ + 5) dan "
        "1/k².",
        "Pembahasan tidak memakai L'Hôpital untuk nisbah rasional; pembagian pangkat sudah cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi penentu kesimpulan pada Subbab D.",
        "Menghitung nisbah terbalik sehingga nilai L menjadi kebalikannya.",
        S3,
    ),
    s(
        "Kasus limit nol dan tak hingga",
        "Pembaca mampu menafsirkan kesimpulan satu arah ketika limit nisbahnya nol atau tak hingga.",
        ["Kasus L = 0", "Kasus L = ∞", "Arah kesimpulan yang sah"],
        "Bila L = 0 dan pembandingnya konvergen maka deret yang diuji konvergen. Bila L = ∞ dan pembandingnya divergen "
        "maka deret yang diuji divergen. Arah sebaliknya tidak dijamin.",
        "Tentukan nilai L, periksa sifat pembandingnya, lalu pilih kesimpulan yang memang dijamin untuk kasus itu.",
        "Contoh: nisbah 1/k³ terhadap 1/k² menuju 0 dan ∑ 1/k² konvergen sehingga ∑ 1/k³ konvergen. Latihan: simpulkan "
        "untuk nisbah yang menuju ∞ dengan pembanding harmonik.",
        "Pembahasan tidak membahas kasus L negatif; semua suku dianggap positif.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan penting pada Bab 16.",
        "Menyimpulkan divergensi dari L = 0 sehingga arah kesimpulannya terbalik.",
        S4,
    ),
    s(
        "Membandingkan uji batas dengan uji langsung",
        "Pembaca mampu memilih uji yang lebih hemat untuk deret tertentu.",
        ["Kemudahan ketaksamaan", "Kemudahan nisbah", "Pilihan akhir"],
        "Uji batas lebih hemat bila ketaksamaan sulit disusun, sedangkan uji langsung lebih hemat bila ketaksamaannya "
        "jelas. Keduanya sahih dan memberikan kesimpulan yang sama.",
        "Periksa apakah ketaksamaan mudah, bila ya pakai uji langsung, bila tidak pakai uji batas, lalu tulis alasannya.",
        "Contoh: ∑ 1/(k² + 1) mudah dengan uji langsung, sedangkan ∑ (k + 1)/(k³ + k + 2) lebih hemat dengan uji batas. "
        "Latihan: pilih uji untuk ∑ √k/(k² + 1).",
        "Pembahasan tidak menuntut pemakaian kedua uji sekaligus pada satu deret.",
        "Subbab ini menutup Bab 8 dan menyambung ke uji pangkat p serta uji rasio.",
        "Memakai uji batas dengan pembanding yang tidak sejenis sehingga limit nisbahnya tidak informatif.",
        S2,
    ),
    s(
        "Penerapan pada deret dengan campuran pangkat",
        "Pembaca mampu menangani deret yang memuat dua pangkat berbeda dalam satu suku.",
        ["Pangkat dominan", "Suku pengganggu", "Pembanding akhir"],
        "Pada suku dengan dua pangkat, pangkat tertinggi tetap menentukan pembanding. Suku berpangkat lebih rendah hanya "
        "memengaruhi nilai L, bukan jenis kesimpulannya.",
        "Tentukan pangkat dominan, tetapkan pembanding, hitung L, lalu simpulkan berdasarkan sifat pembandingnya.",
        "Contoh: ∑ (k³ + k)/(k⁶ + 2) memakai pembanding 1/k³ sehingga konvergen. Latihan: selidiki "
        "∑ (k² + 5)/(k⁵ + k).",
        "Pembahasan tidak membahas deret dengan pangkat yang bergantung pada k; kasus itu masuk uji rasio.",
        "Subbab ini melengkapi Bab 8 dan menjadi bekal uji rasio Bab 10 serta uji akar Bab 11.",
        "Menganggap suku berpangkat rendah menentukan pembandingnya.",
        S1,
    ),
)

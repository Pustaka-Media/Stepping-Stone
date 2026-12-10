# -*- coding: utf-8 -*-
"""bab30_c07.py — Bab 7 Buku 30: Uji Perbandingan untuk Deret Nilai Positif."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.4 uji perbandingan."
S2 = "Paul's Online Math Notes, *Calculus II — Comparison Test*, bagian perbandingan langsung dan contohnya."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.4 uji perbandingan deret positif."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh perbandingan dengan deret geometri dan deret p."

BAB = bab(
    "Uji Perbandingan untuk Deret Nilai Positif",
    "Bab ini melatih perbandingan suku suatu deret dengan deret pembanding yang sifatnya sudah diketahui, untuk "
    "menetapkan konvergensi atau divergensi.",
    "Uji ini hanya berlaku untuk deret dengan suku tak negatif. Arah ketaksamaan menentukan kesimpulan, sehingga "
    "pemilihan pembanding yang tepat menjadi inti bab.",
    s(
        "Pernyataan dua arah uji perbandingan",
        "Pembaca mampu memakai uji perbandingan pada kedua arahnya dengan benar.",
        ["Arah konvergen", "Arah divergen", "Syarat suku tak negatif"],
        "Bila 0 ≤ a_k ≤ b_k dan ∑ b_k konvergen maka ∑ a_k konvergen. Bila 0 ≤ b_k ≤ a_k dan ∑ b_k divergen maka ∑ a_k "
        "divergen. Kedua arah memakai pembanding yang berbeda jenis.",
        "Pilih pembanding, susun ketaksamaan yang sesuai arah yang dituju, periksa sifat pembandingnya, lalu simpulkan.",
        "Contoh: ∑ 1/(k² + k) konvergen karena 1/(k² + k) ≤ 1/k² dan ∑ 1/k² konvergen. Latihan: tunjukkan "
        "∑ 1/(k + 3) divergen.",
        "Pembahasan tidak memakai pembanding yang berubah tanda; semua suku dianggap tak negatif.",
        "Subbab ini melanjutkan uji p Bab 6 dan menjadi dasar Subbab B sampai E.",
        "Memakai arah konvergen untuk membuktikan divergensi sehingga kesimpulannya tidak sah.",
        S2,
    ),
    s(
        "Memilih pembanding yang tepat",
        "Pembaca mampu memilih deret pembanding dari suku dominan penyebut atau pembilang.",
        ["Suku dominan", "Penghapusan suku kecil", "Pembanding baku"],
        "Pembanding biasanya diperoleh dengan membuang suku berderajat rendah. Hasilnya berupa deret p atau deret "
        "geometri yang sifatnya sudah diketahui.",
        "Tentukan suku dominan, buang suku lain, tulis pembandingnya, lalu periksa arah ketaksamaannya.",
        "Contoh: untuk ∑ 1/(k³ + 2k) dipilih pembanding 1/k³ sehingga deretnya konvergen. Latihan: pilih pembanding "
        "untuk ∑ k/(k⁴ + 1).",
        "Pembahasan tidak menuntut pembanding terbaik; yang dinilai kesahihan dan kemudahan pemeriksaannya.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal uji perbandingan batas pada Bab 8.",
        "Memilih pembanding yang lebih kecil untuk membuktikan konvergensi sehingga arahnya terbalik.",
        S1,
    ),
    s(
        "Menyusun ketaksamaan yang sah",
        "Pembaca mampu membuktikan ketaksamaan antar suku secara aljabar, bukan hanya menduga.",
        ["Perkecilan penyebut", "Pembesaran pembilang", "Ketaksamaan berantai"],
        "Ketaksamaan disusun dengan memperkecil penyebut atau memperbesar pembilang. Setiap langkah harus sah dan "
        "berlaku untuk semua k yang cukup besar.",
        "Mulai dari suku asli, perbesar atau perkecil satu bagian, sederhanakan, lalu pastikan hasilnya berbentuk baku.",
        "Contoh: 1/(k² + 5) < 1/k² karena penyebutnya diperbesar. Latihan: tunjukkan (k + 1)/(k³ + 2) < 2/k² untuk "
        "k ≥ 1.",
        "Pembahasan tidak menuntut ketaksamaan terketat; cukup ketaksamaan yang menjamin kesimpulan.",
        "Subbab ini melanjutkan Subbab B dan menjadi bagian terpenting pada latihan Bab 17.",
        "Membalik arah ketaksamaan saat memperkecil penyebut.",
        S3,
    ),
    s(
        "Perbandingan dengan deret geometri",
        "Pembaca mampu memakai deret geometri sebagai pembanding pada deret yang memuat pangkat.",
        ["Bentuk r^k", "Perbandingan langsung", "Syarat rasio kurang dari satu"],
        "Deret dengan suku berbentuk pangkat atau campuran pangkat dapat dibandingkan dengan deret geometri. Bila "
        "sukunya lebih kecil dari suatu r^k dengan r < 1, deretnya konvergen.",
        "Cari bentuk pangkat dominan, susun perbandingan dengan r^k, periksa r < 1, lalu simpulkan.",
        "Contoh: ∑ (2/3)^k/(k + 1) konvergen karena sukunya kurang dari (2/3)^k. Latihan: selidiki ∑ k/4^k.",
        "Pembahasan tidak memakai perbandingan dengan deret yang rasionya tidak tetap; pembanding selalu geometri baku.",
        "Subbab ini melanjutkan Subbab B dan menjadi bekal uji rasio pada Bab 10.",
        "Memilih rasio pembanding sama dengan 1 sehingga deret geometrinya tidak konvergen.",
        S4,
    ),
    s(
        "Batas kemampuan uji perbandingan",
        "Pembaca mampu mengenali deret yang sulit ditangani perbandingan langsung dan memilih uji batas.",
        ["Pembanding tidak jelas", "Ketaksamaan sulit", "Peralihan ke uji batas"],
        "Uji perbandingan langsung menjadi sulit bila ketaksamaan antar suku tidak mudah disusun. Pada kasus itu uji "
        "perbandingan batas lebih praktis karena hanya menuntut limit nisbah.",
        "Coba susun ketaksamaan, bila tidak berhasil beralih ke limit nisbah, lalu simpulkan dengan uji batas.",
        "Contoh: ∑ 1/(k² + k + 1) lebih mudah ditangani lewat limit nisbah dengan 1/k². Latihan: tentukan uji yang "
        "paling hemat untuk ∑ (2k + 1)/(k³ + 3).",
        "Pembahasan tidak memaksa perbandingan langsung; peralihan uji justru menjadi bagian penilaian.",
        "Subbab ini menutup Bab 7 dan menyambung langsung ke uji perbandingan batas Bab 8.",
        "Memaksakan ketaksamaan yang salah demi mempertahankan uji perbandingan langsung.",
        S2,
    ),
)

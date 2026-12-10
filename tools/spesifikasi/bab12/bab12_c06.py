# -*- coding: utf-8 -*-
"""bab12_c06.py — Bab 6 Buku 12: Uji Perbandingan Limit."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Uji Perbandingan Limit",
    "Bab ini mengganti pertidaksamaan dengan nisbah. Nisbah yang berhingga dan positif menyatakan kedua integran "
    "berperilaku sama di ujung, sehingga statusnya sejalan.",
    s(
        "Gagasan nisbah di ujung selang",
        "Pembaca mampu menjelaskan gagasan perbandingan limit, lalu menuliskan nisbah yang dipakai.",
        [
            "Nisbah dua integran di ujung",
            "Nilai nisbah berhingga dan positif",
            "Contoh 1/(x² + 1) dan 1/x²",
        ],
        "Uji perbandingan limit membandingkan nisbah dua integran ketika mendekati ujung. Nisbah berhingga dan positif "
        "menyatakan kedua integral memiliki status yang sama.",
        "Pertama tuliskan nisbahnya, lalu hitung limitnya di ujung, kemudian simpulkan, misalnya "
        "1/(x² + 1) terhadap 1/x².",
        "Contoh: nisbah (1/(x² + 1))/(1/x²) menuju 1 di tak hingga, sehingga kedua integral konvergen. Latihan: hitung "
        "nisbah 1/(x³ + 2) terhadap 1/x³.",
        "Pembahasan tidak membahas pembuktian uji ini; pembuktiannya memakai pertidaksamaan perbandingan langsung.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi dasar bab ini.",
        "Menghitung nisbah tanpa mengambil limitnya, sehingga kesimpulan tentang perilaku di ujung tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 perbandingan limit.",
    ),
    s(
        "Nisbah positif berhingga",
        "Pembaca mampu menyimpulkan kesamaan status dari nisbah positif berhingga, lalu menyebutkan pembanding yang "
        "dipakai.",
        [
            "Nilai limit antara nol dan tak hingga",
            "Status kedua integral sama",
            "Contoh 1/(x² + 3x) dan 1/x²",
        ],
        "Nisbah dengan limit positif berhingga menyatakan kedua integran seorde di ujung. Status kekonvergenannya sama, "
        "sehingga pembanding yang sudah diketahui dapat dipakai.",
        "Pertama pilih pembanding, lalu hitung limit nisbahnya, kemudian simpulkan, misalnya 1/(x² + 3x).",
        "Contoh: ∫₁^∞ dx/(x² + 3x) konvergen karena nisbahnya terhadap 1/x² menuju 1. Latihan: uji "
        "∫₁^∞ dx/(x² + 5x + 1).",
        "Pembahasan tidak membahas nisbah yang menuju nol atau tak hingga; kedua kasus itu dibahas pada Subbab C dan D.",
        "Subbab ini memakai Subbab A dan menjadi kasus utama.",
        "Menyimpulkan status hanya dari pembanding tanpa menghitung nisbahnya, padahal ordenya belum tentu sama.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 nisbah berhingga.",
    ),
    s(
        "Nisbah menuju nol",
        "Pembaca mampu menafsirkan nisbah yang menuju nol, lalu menyimpulkan konvergensi dari pembanding yang konvergen.",
        [
            "Integran meluruh lebih cepat daripada pembanding",
            "Kesimpulan yang tetap sah satu arah",
            "Contoh 1/(x³ + 1) dan 1/x²",
        ],
        "Nisbah yang menuju nol menyatakan integran meluruh jauh lebih cepat daripada pembanding. Bila pembandingnya "
        "konvergen, integral yang diuji juga konvergen.",
        "Pertama hitung nisbahnya, lalu periksa status pembanding, kemudian simpulkan, misalnya 1/(x³ + 1) terhadap "
        "1/x².",
        "Contoh: nisbah (1/(x³ + 1))/(1/x²) menuju nol, sehingga ∫₁^∞ dx/(x³ + 1) konvergen. Latihan: uji "
        "∫₁^∞ dx/(x⁴ + x).",
        "Pembahasan tidak membahas kesimpulan divergensi dari nisbah nol; arah itu tidak berlaku.",
        "Subbab ini memakai Subbab B dan menjadi kasus arah.",
        "Menyimpulkan divergensi dari nisbah nol terhadap pembanding divergen, padahal arah itu tidak sah.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 nisbah menuju nol.",
    ),
    s(
        "Nisbah menuju tak hingga",
        "Pembaca mampu menafsirkan nisbah yang menuju tak hingga, lalu menyimpulkan divergensi dari pembanding yang "
        "divergen.",
        [
            "Integran meluruh lebih lambat daripada pembanding",
            "Kesimpulan yang sah satu arah",
            "Contoh 1/√(x² + 1) dan 1/x",
        ],
        "Nisbah yang menuju tak hingga menyatakan integran meluruh lebih lambat daripada pembanding. Bila pembandingnya "
        "divergen, integral yang diuji juga divergen.",
        "Pertama hitung nisbahnya, lalu periksa status pembanding, kemudian simpulkan, misalnya 1/√(x² + 1) terhadap "
        "1/x.",
        "Contoh: nisbah (1/√(x² + 1))/(1/x) menuju 1, sehingga ∫₁^∞ dx/√(x² + 1) divergen seperti ∫₁^∞ dx/x. Latihan: "
        "uji ∫₁^∞ dx/√(x³ + 1).",
        "Pembahasan tidak membahas nisbah yang berayun; bentuk itu memerlukan nilai mutlak.",
        "Subbab ini memakai Subbab C dan menjadi pasangan arahnya.",
        "Menyimpulkan konvergensi dari nisbah tak hingga, padahal arah itu hanya memberi kesimpulan divergensi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 nisbah menuju tak hingga.",
    ),
    s(
        "Memilih pembanding yang paling mudah",
        "Pembaca mampu memilih pembanding dari suku dominan, lalu memakai uji perbandingan limit dengan pembanding itu.",
        [
            "Suku dominan pembilang dan penyebut",
            "Pembanding dari hasil bagi suku dominan",
            "Contoh (2x + 1)/(x³ + x)",
        ],
        "Pembanding disusun dari hasil bagi suku dominan pembilang dan penyebut. Pembanding itu memperlihatkan orde "
        "integran tanpa perhitungan panjang.",
        "Pertama ambil suku dominan, lalu susun pembandingnya, kemudian hitung nisbahnya, misalnya (2x + 1)/(x³ + x).",
        "Contoh: (2x + 1)/(x³ + x) berperilaku seperti 2/x² sehingga integralnya konvergen. Latihan: uji "
        "∫₁^∞ (3x² + 1)/(x⁴ + 2) dx.",
        "Pembahasan tidak membahas pembanding yang memerlukan pengurangan; bentuk itu dibahas pada Bab 8.",
        "Subbab ini memakai Subbab B dan menjadi keterampilan pemilihan.",
        "Mengambil suku dominan dari penyebut saja tanpa memperhatikan pembilangnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 pembanding suku "
        "dominan.",
    ),
    s(
        "Kasus batas: nisbah yang tidak memiliki limit",
        "Pembaca mampu menangani nisbah yang limitnya tidak ada, lalu memilih jalan lain yang sah.",
        [
            "Contoh nisbah yang berayun",
            "Pemakaian nilai mutlak",
            "Peralihan ke uji lain",
        ],
        "Sebagian nisbah tidak memiliki limit karena berayun. Pada keadaan itu, uji perbandingan limit tidak dapat "
        "dipakai langsung dan uji lain diperlukan.",
        "Pertama periksa keberadaan limit nisbahnya, lalu pilih uji lain bila tidak ada, kemudian simpulkan, misalnya "
        "integran dengan faktor sinus.",
        "Contoh: nisbah integran yang memuat sin x terhadap pembanding pangkat tidak memiliki limit. Latihan: tentukan "
        "uji yang sesuai untuk ∫₁^∞ (2 + sin x)/x² dx.",
        "Pembahasan tidak membahas uji Dirichlet; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 6 dan menjadi jembatan ke Bab 13.",
        "Memakai nilai limit yang tidak ada sebagai nilai nol, sehingga kesimpulannya menjadi keliru.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 nisbah tanpa limit.",
    ),
)

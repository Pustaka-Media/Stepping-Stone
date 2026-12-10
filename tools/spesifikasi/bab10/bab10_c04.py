# -*- coding: utf-8 -*-
"""bab10_c04.py — Bab 4 Buku 10: Sifat Integral Tentu dan Tafsir Luas Bertanda."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Sifat Integral Tentu dan Tafsir Luas Bertanda",
    "Bab ini menyusun sifat-sifat integral tentu yang dipakai terus-menerus, lalu menafsirkan hasilnya sebagai luas "
    "bertanda. Setiap sifat diturunkan dari definisi jumlah, bukan dihafal.",
    s(
        "Linearitas integral tentu",
        "Pembaca mampu memakai sifat penjumlahan dan pengeluaran konstanta pada integral tentu, lalu memeriksanya "
        "pada contoh kecil.",
        [
            "Integral jumlah sebagai jumlah integral",
            "Konstanta boleh keluar dari integral tentu",
            "Contoh ∫₀¹ (3x² + 2x) dx",
        ],
        "Integral tentu bersifat linear karena jumlah Riemann juga linear. Penjumlahan fungsi menjadi penjumlahan "
        "integral, dan konstanta dapat dikeluarkan tanpa mengubah nilai.",
        "Pertama pecah integran menjadi suku, lalu hitung setiap integral, kemudian jumlahkan hasilnya, misalnya "
        "3x² + 2x pada [0, 1].",
        "Contoh: ∫₀¹ (3x² + 2x) dx = 1 + 1 = 2. Latihan: hitung ∫₀² (x + 1) dx dengan sifat linearitas.",
        "Pembahasan tidak membahas linearitas pada hasil kali; sifat itu tidak berlaku dan diuji pada Subbab E.",
        "Subbab ini memakai Bab 3 Subbab A dan menjadi alat hitung utama bab ini.",
        "Mengeluarkan faktor yang memuat peubah dari integral, sehingga hasilnya bukan lagi integral yang setara.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 sifat linearitas.",
    ),
    s(
        "Penjumlahan selang dan pemecahan batas",
        "Pembaca mampu memecah integral pada satu titik dalam selang, lalu menyusun kembali hasilnya dari dua bagian.",
        [
            "Sifat ∫ₐᵇ = ∫ₐᶜ + ∫꜀ᵇ",
            "Berlaku juga bila c berada di luar [a, b]",
            "Contoh ∫₀² x dx yang dipecah di x = 1",
        ],
        "Integral pada sebuah selang dapat dipecah di titik mana pun, karena jumlah luas pada dua bagian sama dengan "
        "luas keseluruhan. Sifat ini berlaku juga bila titik pemecahnya di luar selang, dengan tanda yang menyesuaikan.",
        "Pertama pilih titik pemecah, lalu hitung kedua bagian, kemudian jumlahkan, misalnya ∫₀² x dx dipecah di 1.",
        "Contoh: ∫₀² x dx = ∫₀¹ x dx + ∫₁² x dx = ½ + 1,5 = 2. Latihan: pecah ∫₀³ x² dx di x = 2.",
        "Pembahasan tidak membahas pemecahan di luar selang secara rinci; tandanya mengikuti sifat batas terbalik.",
        "Subbab ini memakai Bab 3 Subbab E dan menjadi dasar penanganan integran sepotong.",
        "Menjumlahkan dua bagian dengan tanda yang sama padahal salah satu batasnya terbalik.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.3 sifat penjumlahan selang.",
    ),
    s(
        "Perbandingan integral dan penaksiran kasar",
        "Pembaca mampu membandingkan dua integral berdasarkan perbandingan integrannya, lalu memakai perbandingan itu "
        "untuk menaksir nilai.",
        [
            "Integran lebih besar menghasilkan integral lebih besar",
            "Penaksiran melalui batas atas dan bawah integran",
            "Contoh penaksiran ∫₀¹ x² dx antara 0 dan 1",
        ],
        "Bila integran pertama tidak lebih kecil dari integran kedua di seluruh selang, integralnya juga tidak lebih "
        "kecil. Sifat ini memberi penaksiran murah tanpa menghitung nilai tepatnya.",
        "Pertama tentukan batas atas dan bawah integran, lalu integralkan batas itu, kemudian apit nilai integralnya, "
        "misalnya x² di antara 0 dan x pada [0, 1].",
        "Contoh: karena 0 ≤ x² ≤ x pada [0, 1], maka 0 ≤ ∫₀¹ x² dx ≤ ½. Latihan: apit ∫₀¹ sin x dx.",
        "Pembahasan tidak membahas penaksiran yang lebih tajam; batas galat numerik dibahas pada Bab 16.",
        "Subbab ini memakai Bab 3 Subbab D dan menjadi bekal pemeriksaan hasil.",
        "Membalik arah pertidaksamaan, sehingga penaksiran yang diperoleh tidak sah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.2 sifat perbandingan.",
    ),
    s(
        "Luas bertanda dan pemisahan bagian positif dan negatif",
        "Pembaca mampu memisahkan bagian positif dan negatif sebuah integral, lalu menghitung luas geometri daerahnya.",
        [
            "Integral menjumlahkan luas bertanda",
            "Luas geometri sebagai jumlah nilai mutlak bagian",
            "Contoh y = x pada [−1, 1]",
        ],
        "Integral tentu memberi luas bertanda, sedangkan luas geometri menghitung semua bagian sebagai positif. "
        "Pemisahan selang di titik nol fungsi menghubungkan keduanya.",
        "Pertama cari titik nol fungsi, lalu hitung integral setiap bagian, kemudian jumlahkan nilai mutlaknya, "
        "misalnya y = x pada [−1, 1].",
        "Contoh: ∫₋₁¹ x dx = 0, tetapi luas geometri daerahnya 1. Latihan: hitung luas geometri y = x² − 1 pada "
        "[−1, 1].",
        "Pembahasan tidak membahas luas antara dua kurva; bentuk itu menjadi bahan Buku 13 Bab 1.",
        "Subbab ini memakai Bab 3 Subbab D dan menjadi jembatan ke Buku 13.",
        "Melaporkan luas geometri sama dengan nilai integral, padahal keduanya hanya sama bila fungsi tak negatif.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.2 luas bertanda.",
    ),
    s(
        "Sifat yang tidak berlaku pada hasil kali",
        "Pembaca mampu menunjukkan melalui contoh bahwa integral hasil kali bukan hasil kali integral, lalu "
        "menjelaskan akibatnya.",
        [
            "Penyangkalan aturan keliru pada hasil kali",
            "Contoh angka yang membuktikan penyangkalan",
            "Contoh ∫₀¹ x · x dx",
        ],
        "Sifat linearitas hanya menjamin perlakuan terhadap jumlah dan konstanta. Pada hasil kali fungsi, integralnya "
        "tidak dapat dipecah menjadi hasil kali integral.",
        "Pertama hitung integral hasil kali secara langsung, lalu hitung hasil kali kedua integralnya, kemudian "
        "bandingkan, misalnya x · x pada [0, 1].",
        "Contoh: ∫₀¹ x · x dx = 1/3, sedangkan (∫₀¹ x dx)² = 1/4, sehingga keduanya tidak sama. Latihan: bandingkan "
        "∫₀¹ x(1 − x) dx dengan hasil kali kedua integralnya.",
        "Pembahasan tidak membahas cara menghitung integral hasil kali yang sulit; tekniknya ada pada Buku 11.",
        "Subbab ini memakai Subbab A dan menegaskan batas sifat linearitas.",
        "Memakai sifat hasil kali karena bentuknya menyerupai linearitas, sehingga hasilnya salah tanpa terdeteksi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.2 batas sifat "
        "linearitas.",
    ),
)

# -*- coding: utf-8 -*-
"""bab12_c05.py — Bab 5 Buku 12: Uji Perbandingan Langsung."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Uji Perbandingan Langsung",
    "Bab ini memakai pembanding yang sudah diketahui statusnya untuk menyimpulkan status integral baru. Uji ini "
    "bekerja pada integran tak negatif, dan arah pertidaksamaannya menentukan arah kesimpulannya.",
    s(
        "Syarat integran tak negatif",
        "Pembaca mampu memeriksa syarat tak negatif sebelum memakai uji perbandingan, lalu menjelaskan akibat "
        "pelanggarannya.",
        [
            "Ketaknegatifan pada seluruh selang",
            "Akibat tanda yang berubah-ubah",
            "Contoh 1/(x² + 1) dan sin x/x",
        ],
        "Uji perbandingan langsung mensyaratkan integran tak negatif pada seluruh selang. Bila tandanya berubah, "
        "perbandingan antarnilai tidak lagi memberi kesimpulan tentang kekonvergenan.",
        "Pertama periksa tanda integrannya, lalu pilih pembanding yang sah, kemudian simpulkan, misalnya "
        "1/(x² + 1).",
        "Contoh: 1/(x² + 1) tak negatif sehingga uji perbandingan dapat dipakai, sedangkan sin x/x pada (0, ∞) tidak. "
        "Latihan: periksa tanda 1/(x³ − 1) pada (2, ∞).",
        "Pembahasan tidak membahas pengubahan tanda melalui nilai mutlak; bentuk itu menjadi bahan Bab 9.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi syarat uji.",
        "Memakai perbandingan pada integran bertanda berubah, sehingga kesimpulannya tidak berlaku.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 syarat perbandingan.",
    ),
    s(
        "Perbandingan dengan pembanding yang lebih besar",
        "Pembaca mampu memakai pembanding yang lebih besar untuk menyimpulkan konvergensi, lalu memilih pembanding yang "
        "tepat.",
        [
            "Arah: integran lebih kecil dari pembanding yang konvergen",
            "Pemilihan pembanding yang sederhana",
            "Contoh 1/(x³ + 1)",
        ],
        "Bila integran lebih kecil daripada pembanding yang konvergen, integralnya juga konvergen. Pembanding dipilih "
        "agar bentuknya sederhana dan ordenya diketahui.",
        "Pertama cari batas atas yang sederhana, lalu periksa kekonvergenan pembanding, kemudian simpulkan, misalnya "
        "1/(x³ + 1).",
        "Contoh: 1/(x³ + 1) lebih kecil dari 1/x³ pada [1, ∞), sehingga integralnya konvergen. Latihan: uji "
        "∫₁^∞ dx/(x⁴ + 5).",
        "Pembahasan tidak membahas pemilihan pembanding yang paling tajam; pembanding sederhana sudah cukup.",
        "Subbab ini memakai Subbab A dan Bab 4 Subbab A.",
        "Memakai pembanding yang lebih kecil untuk menyimpulkan konvergensi, sehingga arah kesimpulannya salah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 perbandingan batas atas.",
    ),
    s(
        "Perbandingan dengan pembanding yang lebih kecil",
        "Pembaca mampu memakai pembanding yang lebih kecil untuk menyimpulkan divergensi, lalu menjelaskan mengapa arah "
        "ini sah.",
        [
            "Arah: integran lebih besar dari pembanding yang divergen",
            "Contoh 1/(x + 1)",
            "Kesimpulan yang hanya satu arah",
        ],
        "Bila integran lebih besar daripada pembanding yang divergen, integralnya juga divergen. Arah ini hanya memberi "
        "kesimpulan divergensi, bukan konvergensi.",
        "Pertama cari batas bawah yang sederhana, lalu periksa status pembanding, kemudian simpulkan, misalnya "
        "1/(x + 1).",
        "Contoh: 1/(x + 1) lebih besar dari 1/(2x) pada [1, ∞), sehingga integralnya divergen. Latihan: uji "
        "∫₁^∞ dx/√(x + 3).",
        "Pembahasan tidak membahas pembanding dengan faktor konstanta; faktor itu tidak mengubah status.",
        "Subbab ini memakai Subbab B dan menjadi pasangan arahnya.",
        "Menyimpulkan konvergensi dari perbandingan ke bawah, padahal arah itu tidak memberi kesimpulan apa pun.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 perbandingan batas bawah.",
    ),
    s(
        "Menyusun pembanding melalui taksiran kasar",
        "Pembaca mampu menyusun pembanding melalui taksiran kasar pada penyebut, lalu memakai uji perbandingan dengan "
        "pembanding itu.",
        [
            "Taksiran dengan membuang suku positif",
            "Contoh 1/(x² + x + 1)",
            "Pemeriksaan arah pertidaksamaan",
        ],
        "Pembanding disusun dengan membuang suku positif pada penyebut sehingga nilainya membesar atau mengecil sesuai "
        "keperluan. Arah pertidaksamaannya harus diperiksa setelah penyusunan.",
        "Pertama sederhanakan penyebutnya, lalu periksa arah pertidaksamaannya, kemudian terapkan perbandingan, misalnya "
        "x² + x + 1.",
        "Contoh: 1/(x² + x + 1) lebih kecil dari 1/x² pada [1, ∞), sehingga integralnya konvergen. Latihan: susun "
        "pembanding untuk 1/(x² − x + 1).",
        "Pembahasan tidak membahas pembanding yang memerlukan pemecahan selang; bentuk itu dibahas pada Bab 8.",
        "Subbab ini memakai Subbab B dan C dan menjadi keterampilan utama.",
        "Membuang suku tanpa memeriksa arahnya, sehingga pembanding yang dipakai justru membalik kesimpulan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 menyusun pembanding.",
    ),
    s(
        "Kasus batas: perbandingan yang tidak memberi kesimpulan",
        "Pembaca mampu mengenali perbandingan yang gagal memberi kesimpulan, lalu memilih uji lain.",
        [
            "Pembanding yang salah arah",
            "Contoh 1/(x² + 1) dibanding 1/x",
            "Peralihan ke uji perbandingan limit",
        ],
        "Perbandingan yang arahnya tidak sesuai tidak memberi kesimpulan apa pun. Pada keadaan itu, uji perbandingan "
        "limit menjadi pilihan berikutnya.",
        "Pertama periksa arah perbandingannya, lalu cari pembanding lain, kemudian beralih ke uji lain bila perlu, "
        "misalnya 1/(x² + 1).",
        "Contoh: membandingkan 1/(x² + 1) dengan 1/x tidak memberi kesimpulan karena arahnya salah. Latihan: pilih "
        "pembanding yang tepat untuk 1/(x² + 1).",
        "Pembahasan tidak membahas uji perbandingan limit secara rinci; rinciannya ada pada Bab 6.",
        "Subbab ini menutup Bab 5 dan menjadi jembatan ke Bab 6.",
        "Menerima kesimpulan dari perbandingan yang arahnya tidak sesuai, sehingga hasilnya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 perbandingan tanpa "
        "kesimpulan.",
    ),
)

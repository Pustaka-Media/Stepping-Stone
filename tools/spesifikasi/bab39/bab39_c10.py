# -*- coding: utf-8 -*-
"""bab39_c10.py — Bab 10 Buku 39: Teorema Nilai Rata-Rata (Lagrange) dan Akibatnya Secara Formal."""

from _umum import bab_batas as bab, s

S1 = "Bartle dan Sherbert, *Introduction to Real Analysis* 4e, Wiley (2011), §6.2 teorema nilai rata-rata."
S2 = "Abbott, *Understanding Analysis* 2e, Springer (2015), §5.3 teorema nilai rata-rata."
S3 = "MIT OpenCourseWare 18.100A, *Notes: Mean Value Theorem*, teorema Rolle dan akibatnya."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.2 teorema nilai rata-rata."

BAB = bab(
    "Teorema Nilai Rata-Rata (Lagrange) dan Akibatnya Secara Formal",
    "Bab ini membuktikan teorema nilai rata-rata beserta akibatnya dari kekontinuan dan keterdiferensiatan, dengan daftar akibat "
    "dibatasi pada teorema Rolle dan teorema nilai rata-rata itu sendiri.",
    "Pembahasan dibatasi pada dua teorema itu beserta status dan ketergantungannya. Perluasan ke fungsi bernilai vektor tidak "
    "dibahas.",
    s(
        "Teorema Rolle sebagai dasar",
        "Pembaca mampu membuktikan teorema Rolle dari teorema nilai ekstrem.",
        ["Nilai sama di ujung", "Titik ekstrem", "Turunan nol"],
        "Teorema Rolle menyatakan bahwa fungsi kontinu pada selang tertutup, terdiferensiasi di dalamnya, dan bernilai sama di "
        "kedua ujungnya memiliki titik dengan turunan nol. Pembuktiannya memakai teorema nilai ekstrem.",
        "Periksa ketiga syaratnya, gunakan teorema nilai ekstrem, lalu tunjukkan titik ekstremnya memberi turunan nol.",
        "Contoh: fungsi yang bernilai nol di nol dan di dua memiliki titik dengan turunan nol di antaranya. Latihan: tentukan titik "
        "itu untuk fungsi kuadrat yang sesuai.",
        "Pembahasan tidak membahas kasus fungsi konstan secara terpisah; kasus itu termasuk.",
        "Subbab ini melanjutkan teorema nilai ekstrem Bab 5 dan turunan Bab 9.",
        "Menyimpulkan adanya titik ekstrem di dalam tanpa memakai teorema nilai ekstrem.",
        S1,
    ),
    s(
        "Pembuktian teorema nilai rata-rata",
        "Pembaca mampu membuktikan teorema nilai rata-rata dari teorema Rolle.",
        ["Fungsi bantu", "Selisih dengan garis potong", "Penerapan Rolle"],
        "Teorema nilai rata-rata dibuktikan dengan menyusun fungsi bantu berupa selisih fungsi asal dan garis potong kedua titik "
        "ujungnya. Fungsi bantu itu memenuhi syarat Rolle sehingga turunannya nol di suatu titik.",
        "Susun fungsi bantunya, periksa syarat Rolle, lalu terjemahkan kesimpulannya ke bentuk teorema nilai rata-rata.",
        "Contoh: fungsi bantu untuk selang nol sampai dua memakai garis potong yang menghubungkan kedua nilai ujungnya. Latihan: "
        "susun fungsi bantu untuk selang satu sampai tiga.",
        "Pembahasan tidak membahas teorema nilai rata-rata umum; bentuk Lagrange dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi hasil utama bab.",
        "Menyusun fungsi bantu tanpa memastikan nilainya sama di kedua ujung sehingga syarat Rolle tidak terpenuhi.",
        S3,
    ),
    s(
        "Akibat: fungsi dengan turunan nol",
        "Pembaca mampu membuktikan bahwa fungsi dengan turunan nol adalah konstan.",
        ["Dua titik sebarang", "Nilai rata-rata", "Kesimpulan"],
        "Bila turunan fungsi nol di seluruh selang, maka fungsi itu konstan. Buktinya memakai teorema nilai rata-rata pada dua titik "
        "sebarang di dalam selang.",
        "Ambil dua titik sebarang, terapkan teorema nilai rata-rata, lalu simpulkan kesamaan nilainya.",
        "Contoh: fungsi yang turunannya nol di semua titik bernilai sama di setiap titik. Latihan: gunakan akibat ini untuk "
        "menunjukkan dua antiturunan hanya berbeda konstanta.",
        "Pembahasan tidak membahas fungsi yang turunannya nol kecuali di satu titik; kasus seluruh selang dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi akibat pertama.",
        "Menerapkan teorema pada selang yang memuat titik ketidakterdiferensiatan sehingga syaratnya gagal.",
        S2,
    ),
    s(
        "Akibat: tanda turunan dan kemonotonan",
        "Pembaca mampu menghubungkan tanda turunan dengan kemonotonan fungsi.",
        ["Turunan positif", "Turunan negatif", "Ketaksamaan nilai"],
        "Turunan yang positif di seluruh selang menjamin fungsi naik tegas, sedangkan turunan negatif menjamin fungsi turun tegas. "
        "Keduanya dibuktikan dengan teorema nilai rata-rata pada dua titik sebarang.",
        "Ambil dua titik berurutan, terapkan teorema nilai rata-rata, lalu gunakan tanda turunannya untuk membandingkan nilainya.",
        "Contoh: fungsi dengan turunan positif di semua titik bernilai lebih besar di titik yang lebih kanan. Latihan: tentukan "
        "kemonotonan fungsi kuadrat pada selang positif.",
        "Pembahasan tidak membahas kemonotonan tak tegas secara rinci; kemonotonan tegas dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi akibat kedua.",
        "Menyimpulkan kemonotonan dari tanda turunan di satu titik saja.",
        S4,
    ),
    s(
        "Status dan ketergantungan akibat",
        "Pembaca mampu menyatakan status dua teorema itu dan ketergantungannya.",
        ["Yang dibuktikan", "Yang diterima", "Urutan rantai"],
        "Teorema Rolle dan teorema nilai rata-rata dibuktikan pada bab ini. Keduanya bergantung pada teorema nilai ekstrem, yang "
        "bergantung pada kelengkapan, sehingga rantainya tetap linear dari bab pertama.",
        "Daftar teoremanya, tandai statusnya, lalu susun urutan ketergantungannya sampai kelengkapan.",
        "Contoh: teorema nilai rata-rata bergantung pada Rolle, yang bergantung pada nilai ekstrem dan kelengkapan. Latihan: susun "
        "rantai yang sama untuk akibat kemonotonan.",
        "Pembahasan tidak membuktikan teorema Taylor; daftar akibat dibatasi pada dua teorema itu.",
        "Subbab ini menutup Bab 10 dan menyambung ke kekonvergenan seragam Bab 11.",
        "Menyebut teorema nilai rata-rata sebagai akibat langsung kelengkapan tanpa menyebut perantaraannya.",
        S1,
    ),
)

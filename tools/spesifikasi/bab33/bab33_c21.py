# -*- coding: utf-8 -*-
"""bab33_c21.py — Bab 21 Buku 33: Studi Kasus: Memilih Metode dan Langkah untuk Ketepatan Tertentu."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), penerapan §7.7 pada studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 studi kasus ketelitian integrasi."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, contoh pemilihan langkah dari ketelitian yang diminta."
S4 = "Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh penyelesaian lengkap satu soal integrasi hampiran."

BAB = bab(
    "Studi Kasus: Memilih Metode dan Langkah untuk Ketepatan Tertentu",
    "Bab ini menuntun penyelesaian lengkap satu masalah: menaksir nilai integral dengan ketepatan tertentu, mulai dari "
    "pemilihan aturan sampai penyajian hasil beserta batas galatnya.",
    "Studi kasus dibatasi pada satu fungsi dan satu tuntutan ketelitian. Pola pengerjaannya dapat dipindahkan ke masalah lain, "
    "tetapi tidak dibahas sebagai algoritme umum.",
    s(
        "Merumuskan masalah dan tuntutan ketelitian",
        "Pembaca mampu merumuskan masalah hitung beserta tuntutan ketelitian yang jelas.",
        ["Fungsi sasaran", "Selang integrasi", "Ketepatan yang diminta"],
        "Rumusan masalah memuat fungsi sasaran, selang integrasi, dan ketepatan dalam bentuk batas galat. Tanpa ketepatan yang "
        "jelas, pemilihan langkah tidak dapat dipertanggungjawabkan.",
        "Tulis fungsi dan selangnya, nyatakan ketepatan sebagai batas galat, lalu periksa apakah antiturunannya tersedia.",
        "Contoh: masalah ∫ dari 0 sampai 1 e^{−x²} dx dengan batas galat 10⁻⁵. Latihan: rumuskan satu masalah serupa dengan "
        "batas 10⁻⁴.",
        "Pembahasan tidak membahas pemilihan selang; selang sudah ditetapkan pada soal.",
        "Subbab ini melanjutkan latihan aplikasi Bab 20 dan membuka studi kasus.",
        "Menyebut ketepatan sebagai banyak angka tanpa menyatakan batas galatnya.",
        S3,
    ),
    s(
        "Memeriksa ketersediaan antiturunan",
        "Pembaca mampu memutuskan perlu tidaknya metode numerik setelah memeriksa antiturunan.",
        ["Bentuk elementer", "Percobaan substitusi", "Keputusan pemakaian"],
        "Pemeriksaan antiturunan menentukan apakah metode numerik memang diperlukan. Bila antiturunannya tersedia dalam bentuk "
        "sederhana, hasil eksak lebih baik dipakai sebagai acuan.",
        "Coba substitusi dan pengintegralan per bagian, bila gagal putuskan memakai metode numerik.",
        "Contoh: e^{−x²} tidak memiliki antiturunan elementer sehingga metode numerik diperlukan. Latihan: periksa ∫ x e^{−x²} "
        "dx dan putuskan.",
        "Pembahasan tidak membuktikan ketiadaan antiturunan; pemeriksaan praktis yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi pembenaran pemakaian metode.",
        "Menyimpulkan ketiadaan antiturunan hanya karena satu percobaan gagal.",
        S1,
    ),
    s(
        "Memilih aturan dan menetapkan jumlah subselang",
        "Pembaca mampu memilih aturan integrasi dan menetapkan jumlah subselang dari batas galat.",
        ["Perbandingan aturan", "Rumus batas galat", "Pembulatan n"],
        "Aturan dipilih dari kemulusan fungsi dan ketepatan yang diminta. Jumlah subselang ditetapkan dengan menyelesaikan "
        "pertidaksamaan batas galat, lalu dibulatkan ke atas dan disesuaikan dengan syarat genap.",
        "Pilih aturan, susun pertidaksamaan batas galat, selesaikan untuk n, bulatkan, lalu sesuaikan syarat genap.",
        "Contoh: untuk e^{−x²} dengan batas 10⁻⁵, aturan Simpson memerlukan n = 9 sehingga dipakai n = 10. Latihan: hitung n "
        "untuk aturan trapesium.",
        "Pembahasan tidak membandingkan aturan berorde lebih tinggi; dua aturan yang telah dibahas dianggap cukup.",
        "Subbab ini melanjutkan Subbab B dan menjadi inti studi kasus.",
        "Membulatkan n ke bawah sehingga batas galat yang diminta justru terlampaui.",
        S2,
    ),
    s(
        "Menghitung dan memeriksa hasil",
        "Pembaca mampu menghitung taksiran dan memeriksanya dengan langkah berbeda.",
        ["Tabel nilai fungsi", "Penjumlahan berbobot", "Pemeriksaan dua langkah"],
        "Perhitungan dilakukan dengan tabel nilai fungsi, lalu diulang dengan jumlah subselang berbeda untuk pemeriksaan. "
        "Selisih kedua hasil dipakai menaksir galat sesungguhnya.",
        "Susun tabel, jumlahkan berbobot, ulangi dengan n berbeda, lalu bandingkan kedua hasilnya.",
        "Contoh: Simpson n = 8 memberi 0,7468261 dan n = 4 memberi 0,7468554, selisihnya 0,0000293. Latihan: hitung dengan n "
        "= 10 sesuai Subbab C.",
        "Pembahasan tidak membahas pemeriksaan dengan acuan eksternal; perbandingan dua langkah dianggap cukup.",
        "Subbab ini melanjutkan Subbab C dan menjadi pelaksanaan hitung.",
        "Membandingkan hasil dua aturan berbeda, bukan dua langkah pada aturan yang sama.",
        S4,
    ),
    s(
        "Menyajikan hasil beserta batas galatnya",
        "Pembaca mampu menyajikan hasil akhir studi kasus secara jujur dan lengkap.",
        ["Hasil taksiran", "Batas galat", "Angka yang dijamin"],
        "Hasil akhir disajikan bersama batas galat dan angka yang dijamin. Penyajian itu memungkinkan pembaca menilai apakah "
        "ketepatan yang diminta sudah terpenuhi.",
        "Tetapkan batas galat, tentukan angka terakhir yang dijamin, bulatkan, lalu sajikan hasil bersama keterangannya.",
        "Contoh: hasil 0,74682417 dengan batas 10⁻⁵ disajikan sebagai 0,74682. Latihan: sajikan hasil dengan batas 10⁻⁴.",
        "Pembahasan tidak membahas format laporan baku; penyertaan batas yang ditekankan.",
        "Subbab ini melanjutkan Subbab D dan menutup studi kasus.",
        "Menuliskan hasil dengan delapan angka padahal batas galatnya hanya menjamin lima.",
        S1,
    ),
    s(
        "Memindahkan pola ke masalah lain",
        "Pembaca mampu memindahkan pola studi kasus ke masalah sejenis.",
        ["Urutan langkah", "Penyesuaian aturan", "Pemeriksaan tetap"],
        "Pola studi kasus terdiri atas perumusan masalah, pemeriksaan antiturunan, pemilihan aturan, penetapan n, perhitungan, "
        "pemeriksaan, dan penyajian. Pola itu berlaku untuk masalah integral lain dengan penyesuaian pada pemilihan aturan.",
        "Terapkan urutan pola pada masalah baru, sesuaikan aturan bila fungsi kurang mulus, lalu pertahankan pemeriksaan.",
        "Contoh: masalah ∫ dari 0 sampai 1 sin(x²) dx ditangani dengan pola yang sama dan Simpson n = 8 memberi 0,31025. "
        "Latihan: terapkan pola pada satu integral pilihan.",
        "Pembahasan tidak menjamin pola berhasil untuk fungsi tak mulus; pola ditujukan untuk fungsi mulus.",
        "Subbab ini menutup Bab 21 dan menyambung ke verifikasi hasil Bab 22.",
        "Melompat langsung ke perhitungan tanpa menetapkan batas galat lebih dahulu.",
        S2,
    ),
)

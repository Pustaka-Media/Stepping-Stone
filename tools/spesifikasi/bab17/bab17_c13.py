# -*- coding: utf-8 -*-
"""bab17_c13.py — Bab 13 Buku 17: Gradien sebagai Jalan Menuju Optimasi Multivariabel."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 gradien dan optimasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 gradien nol."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 jalan menuju optimasi."

BAB = bab(
    "Gradien sebagai Jalan Menuju Optimasi Multivariabel",
    "Bab ini menyiapkan gagasan gradien nol sebagai syarat awal optimasi yang dibahas di Buku 18. Bab ini tidak "
    "menentukan nilai optimum, tetapi mempersempit pencarian ke titik-titik calon.",
    "Tanpa uji turunan kedua dan tanpa pengali Lagrange; kedua alat itu dibangun pada Buku 18.",
    s(
        "Syarat gradien nol sebagai penyaring calon",
        "Pembaca mampu menyaring titik calon optimum dengan syarat gradien nol, lalu menyebutkan keterbatasan penyaringan "
        "itu.",
        [
            "Gradien nol sebagai syarat perlu",
            "Titik calon yang belum tentu optimum",
            "Contoh f(x, y) = x² + y² − 4x",
        ],
        "Syarat gradien nol adalah syarat perlu, bukan syarat cukup, untuk titik optimum di dalam domain. Penyaringan itu "
        "memperkecil kandidat, tetapi jenis tiap kandidat belum ditentukan.",
        "Pertama hitung gradiennya, lalu cari titik yang membuatnya nol, kemudian kumpulkan sebagai calon, misalnya "
        "x² + y² − 4x memberi (2, 0).",
        "Contoh: f(x, y) = x² + y² − 4x memiliki ∇f = (2x − 4, 2y) yang nol di (2, 0), sehingga titik itu menjadi calon. "
        "Latihan: cari calon optimum f(x, y) = x² + 4y² − 2x.",
        "Pembahasan tidak menentukan jenis titik calon; penentuan itu menjadi bahan Buku 18.",
        "Subbab ini memakai gradien Bab 1 dan kondisi stasioner Bab 4.",
        "Menyimpulkan titik calon sebagai titik optimum, padahal jenisnya belum diperiksa.",
        S1,
    ),
    s(
        "Arah gerak menuju nilai yang lebih tinggi",
        "Pembaca mampu memilih arah gerak yang menaikkan nilai fungsi, lalu menjelaskan hubungannya dengan gradien.",
        [
            "Gerak searah gradien sebagai kenaikan",
            "Gerak berlawanan gradien sebagai penurunan",
            "Contoh f(x, y) = x² + y² di (1, 1)",
        ],
        "Bergerak searah gradien menaikkan nilai fungsi, dan bergerak berlawanan gradien menurunkannya. Arah gerak itu "
        "menjadi dasar pencarian nilai optimum secara bertahap.",
        "Pertama hitung gradiennya, lalu pilih arah geraknya, kemudian hitung nilai fungsi di titik baru, misalnya "
        "x² + y² di (1, 1) bergerak ke (1,1; 1,1) menaikkan nilainya.",
        "Contoh: f(x, y) = x² + y² di (1, 1) bernilai 2, dan bergerak searah gradien ke (1,1; 1,1) menaikkan nilainya "
        "menjadi 2,42. Latihan: hitung nilai fungsi di (0,9; 0,9) untuk fungsi yang sama.",
        "Pembahasan tidak membahas pemilihan panjang langkah; panjang langkah menjadi bahan Buku 18.",
        "Subbab ini memakai Subbab A dan arah tercepat Bab 2.",
        "Bergerak searah gradien untuk mencari nilai terkecil, sehingga nilainya justru naik.",
        S2,
    ),
    s(
        "Titik optimum di dalam dan di batas domain",
        "Pembaca mampu membedakan pencarian titik optimum di dalam domain dari pencarian di batasnya, lalu menyebutkan alat "
        "untuk masing-masing.",
        [
            "Gradien nol untuk titik di dalam",
            "Pemeriksaan batas secara terpisah",
            "Contoh f(x, y) = x + y pada cakram x² + y² ≤ 1",
        ],
        "Titik optimum di dalam domain dicari dengan gradien nol, sedangkan titik optimum di batas dicari dengan memeriksa "
        "batas itu sebagai kurva. Kedua kemungkinan harus diperiksa.",
        "Pertama cari calon di dalam dengan gradien nol, lalu periksa batasnya sebagai kurva, kemudian bandingkan nilainya, "
        "misalnya x + y pada cakram memberi optimum di batas.",
        "Contoh: f(x, y) = x + y pada cakram x² + y² ≤ 1 tidak memiliki calon di dalam, dan nilai terbesarnya muncul di "
        "batas. Latihan: periksa calon di dalam untuk f(x, y) = x² + y² pada cakram yang sama.",
        "Pembahasan tidak memakai pengali Lagrange untuk batas lengkung; batas yang dibahas masih sederhana.",
        "Subbab ini memakai Subbab A dan nilai ekstrem permukaan Bab 5 Buku 15.",
        "Memeriksa titik di dalam saja lalu menyimpulkan nilai terbesar, padahal nilai itu dapat muncul di batas.",
        S3,
    ),
    s(
        "Membaca permukaan level sebagai calon optimum",
        "Pembaca mampu membaca permukaan level fungsi tiga peubah sebagai calon optimum, lalu menjelaskan perannya pada "
        "pencarian nilai optimum.",
        [
            "Permukaan level yang saling bersinggungan",
            "Titik singgung sebagai calon optimum",
            "Contoh f(x, y) = x² + y² dengan batasan x + y = 2",
        ],
        "Pada pencarian optimum dengan batasan, permukaan level yang bersinggungan dengan batas menunjukkan calon optimum. "
        "Gagasan itu menjadi dasar pengali Lagrange pada Buku 18.",
        "Pertama gambar permukaan level fungsinya, lalu cari yang bersinggungan dengan batas, kemudian tandai titik "
        "singgungnya, misalnya x² + y² dengan x + y = 2 bersinggungan di (1, 1).",
        "Contoh: f(x, y) = x² + y² dengan batasan x + y = 2 memiliki calon optimum di (1, 1) karena kurva levelnya "
        "bersinggungan dengan garis batas. Latihan: tentukan calon optimum f(x, y) = x² + y² dengan x + y = 4.",
        "Pembahasan tidak memakai pengali Lagrange; gagasan singgungan hanya dibaca secara gambar dan angka.",
        "Subbab ini memakai Subbab A dan C serta kurva level Bab 4 Buku 15.",
        "Memilih titik potong batas dengan sumbu sebagai calon optimum, padahal singgungan yang menentukan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 permukaan level dan calon optimum.",
    ),
    s(
        "Menyiapkan daftar calon untuk Buku 18",
        "Pembaca mampu menyusun daftar calon optimum, lalu menandai alat yang akan menentukan jenis tiap calonnya.",
        [
            "Daftar calon dari gradien nol dan batas",
            "Penandaan alat uji untuk tiap calon",
            "Contoh f(x, y) = x² + y² − 2x pada cakram",
        ],
        "Daftar calon memuat titik dalam dengan gradien nol dan titik batas yang mencurigakan. Tiap calon ditandai dengan "
        "alat uji yang akan dipakai pada Buku 18.",
        "Pertama kumpulkan calon dari kedua sumber, lalu tandai alat ujinya, kemudian urutkan pemeriksaannya, misalnya "
        "x² + y² − 2x memberi calon (1, 0) dan titik batas.",
        "Contoh: f(x, y) = x² + y² − 2x memiliki calon (1, 0) di dalam dan titik batas pada lingkaran, keduanya diuji pada "
        "Buku 18. Latihan: susun daftar calon untuk f(x, y) = x² + 4y² pada cakram x² + y² ≤ 4.",
        "Pembahasan tidak menentukan jenis calon; seluruh daftar diserahkan ke Buku 18.",
        "Subbab ini memakai Subbab A sampai C dan menutup rangkaian jalan menuju optimasi.",
        "Membuang calon batas karena rumit diperiksa, sehingga nilai terbesar terlewat.",
        S1,
    ),
)

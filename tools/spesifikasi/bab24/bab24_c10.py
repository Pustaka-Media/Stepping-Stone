# -*- coding: utf-8 -*-
"""bab24_c10.py — Bab 10 Buku 24: Pengaruh Kontinuitas Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan tak kontinu."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 syarat keberadaan integral."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Continuity and Line Integrals*."

BAB = bab(
    "Pengaruh Kontinuitas Medan terhadap Hasil Integral",
    "Bab ini menganalisis dampak titik dan wilayah diskontinuitas medan pada keberadaan hasil integral.",
    "Tanpa teori ukuran; pembahasan dibatasi pada diskontinuitas titik dan garis.",
    s(
        "Syarat kontinuitas pada lintasan",
        "Pembaca mampu memeriksa syarat, lalu memutuskan keberadaan integralnya.",
        ["Komponen kontinu pada lintasan", "Parameterisasi yang halus", "Contoh medan bersuku 1/x"],
        "Integral medan ada bila komponennya kontinu pada seluruh lintasan dan parameterisasinya halus. Pelanggaran syarat itu "
        "membuat hasilnya tidak dapat dijamin.",
        "Pertama periksa komponen medannya, lalu periksa lintasannya, kemudian putuskan keberadaan integralnya, misalnya medan "
        "bersuku 1/x.",
        "Contoh: medan ⟨1/x, 0⟩ terdefinisi pada lintasan dari (1, 0) ke (2, 0) sehingga integralnya ada dan bernilai ln 2. Latihan: "
        "periksa lintasan dari (−1, 0) ke (1, 0).",
        "Pembahasan tidak membahas integral tak wajar secara rinci; contoh memakai titik singular yang dilewati.",
        "Subbab ini memakai integral medan Bab 1 dan kontinuitas Buku 06 Bab 2.",
        "Mengintegralkan medan melewati titik singular tanpa memeriksa batasnya.",
        S1,
    ),
    s(
        "Titik singular di luar lintasan",
        "Pembaca mampu menentukan keberadaan integral, lalu menjelaskan peran letak singularitas.",
        ["Singularitas di luar lintasan", "Integral tetap ada", "Contoh medan kebalikan jarak"],
        "Singularitas yang berada di luar lintasan tidak mengganggu integral karena medan tetap kontinu pada lintasan itu. Letak "
        "singularitas, bukan keberadaannya, yang menentukan.",
        "Pertama tandai letak singularitasnya, lalu periksa lintasannya, kemudian hitung integralnya, misalnya medan kebalikan "
        "jarak.",
        "Contoh: medan ⟨−y, x, 0⟩/r² tetap dapat diintegralkan pada lingkaran berjari-jari 1 yang tidak melalui titik asal. Latihan: "
        "periksa lingkaran berpusat di (2, 0).",
        "Pembahasan tidak membahas singularitas pada kurva ruang; contoh dibatasi medan bidang.",
        "Subbab ini memakai Subbab A dan daerah asal Buku 23 Bab 1.",
        "Menolak perhitungan karena ada singularitas, padahal letaknya di luar lintasan.",
        S2,
    ),
    s(
        "Lintasan yang melewati titik singular",
        "Pembaca mampu memecah lintasan, lalu menjelaskan mengapa hasilnya tidak ada atau tak wajar.",
        ["Pemecahan lintasan di titik singular", "Integral tak wajar yang menyimpang", "Contoh medan 1/x²"],
        "Lintasan yang melewati titik singular harus dipecah di titik itu. Bila integral pada bagian yang mendekati singularitas "
        "menyimpang, integral keseluruhannya tidak ada.",
        "Pertama tandai titik singularnya, lalu pecah lintasannya, kemudian periksa kekonvergenan tiap bagian, misalnya medan "
        "1/x².",
        "Contoh: medan ⟨1/x², 0⟩ pada lintasan dari 1 ke 0 menyimpang sehingga integralnya tidak ada. Latihan: periksa medan "
        "⟨1/√x, 0⟩ dari 1 ke 0.",
        "Pembahasan tidak membahas nilai utama Cauchy; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan Subbab B serta integral tak wajar Buku 11 Bab 5.",
        "Menerima hasil berhingga dari integral yang sebenarnya menyimpang.",
        S3,
    ),
    s(
        "Diskontinuitas satu titik di tengah lintasan",
        "Pembaca mampu menilai dampak diskontinuitas titik, lalu menghitung bagian yang masih sah.",
        ["Nilai medan yang melompat di satu titik", "Dampak pada hasil integral", "Contoh medan yang diubah di satu titik"],
        "Perubahan nilai medan pada satu titik tidak mengubah hasil integral karena satu titik tidak berpengaruh pada integral. "
        "Keadaan itu berbeda dari singularitas yang membuat medan tak terdefinisi.",
        "Pertama periksa jenis diskontinuitasnya, lalu hitung integral bagian yang sah, kemudian simpulkan dampaknya, misalnya medan "
        "yang diubah di satu titik.",
        "Contoh: medan ⟨1, 0⟩ yang diubah nilainya di satu titik tetap memberi integral 1 pada ruas berpanjang 1. Latihan: periksa "
        "medan yang diubah di dua titik.",
        "Pembahasan tidak membahas perubahan pada seluruh ruas; bentuk itu termasuk singularitas garis.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 3.",
        "Menganggap satu titik yang diubah membalik seluruh hasil integral.",
        S1,
    ),
    s(
        "Kasus batas: diskontinuitas sepanjang garis",
        "Pembaca mampu menangani diskontinuitas garis, lalu memutuskan pemecahan lintasannya.",
        ["Medan yang tak terdefinisi pada satu garis", "Pemecahan lintasan di garis itu", "Contoh medan 1/y"],
        "Medan yang tak terdefinisi sepanjang garis membuat lintasan yang memotong garis itu harus dipecah. Bagian lintasan di kedua "
        "sisi garis dihitung terpisah.",
        "Pertama tandai garis singularnya, lalu periksa perpotongannya dengan lintasan, kemudian pecah dan hitung tiap bagian, "
        "misalnya medan 1/y.",
        "Contoh: medan ⟨0, 1/y⟩ pada lintasan mendatar di y = 0 tidak terdefinisi sehingga lintasan harus digeser. Latihan: periksa "
        "lintasan yang memotong garis y = 1.",
        "Pembahasan tidak membahas medan dengan himpunan singular yang rumit; contoh memakai satu garis lurus.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kontinuitas.",
        "Menghitung lintasan yang memotong garis singular sebagai satu integral.",
        S2,
    ),
)

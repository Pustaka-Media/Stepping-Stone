# -*- coding: utf-8 -*-
"""bab38_c02.py — Bab 2 Buku 38: Ruang Fungsi dan Kerangka Pertanyaan Variasi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan keluarga fungsi dan parameternya."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan ruang fungsi secara intuitif."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Calculus of Variations*, keluarga fungsi dan variasi kecil."
S4 = "Paul's Online Math Notes, *Calculus — Optimization*, keluarga fungsi dan pembandingnya."

BAB = bab(
    "Ruang Fungsi dan Kerangka Pertanyaan Variasi",
    "Bab ini memperkenalkan ruang fungsi secara intuitif dan menyusun kerangka pertanyaan variasi sebagai pembanding antarfungsi "
    "dalam satu keluarga.",
    "Pembahasan tidak membahas struktur ruang fungsi secara formal seperti kelengkapan dan norma. Gagasan keluarga fungsi dan "
    "variasi kecil dipakai secara intuitif.",
    s(
        "Keluarga fungsi dan parameternya",
        "Pembaca mampu menyusun keluarga fungsi dengan parameter yang dapat diubah.",
        ["Bentuk umum", "Parameter bebas", "Anggota keluarga"],
        "Keluarga fungsi adalah himpunan fungsi yang berbentuk sama dengan beberapa parameter bebas. Mengubah parameter "
        "menghasilkan anggota keluarga yang berbeda sehingga pembandingan menjadi lebih sederhana.",
        "Tetapkan bentuk umumnya, tandai parameter bebasnya, lalu pilih beberapa nilai untuk memperoleh anggotanya.",
        "Contoh: keluarga y = ax + b dengan a dan b bebas memuat semua garis lurus. Latihan: susun keluarga parabola yang melalui "
        "titik asal.",
        "Pembahasan tidak membahas keluarga fungsi yang tidak dapat ditulis dengan parameter; bentuk berparameter dipakai.",
        "Subbab ini melanjutkan bentuk umum masalah Bab 1 dan menjadi alat pembandingan.",
        "Menganggap satu keluarga sudah mencakup semua fungsi yang mungkin, sehingga jawaban optimalnya terlewat.",
        S1,
    ),
    s(
        "Variasi kecil di sekitar satu fungsi",
        "Pembaca mampu menjelaskan arti variasi kecil di sekitar suatu fungsi.",
        ["Fungsi pembanding", "Selisih kecil", "Nilai nol di ujung"],
        "Variasi kecil adalah perubahan fungsi yang sangat kecil di sekitar fungsi yang sedang diperiksa. Pada masalah dengan "
        "ujung terikat, variasi itu harus bernilai nol di kedua ujungnya.",
        "Ambil satu fungsi, tambahkan variasi kecil yang lenyap di ujung, lalu periksa pengaruhnya pada integralnya.",
        "Contoh: variasi y + εη dengan η lenyap di ujung membuat fungsi tetap memenuhi syarat batas. Latihan: tentukan variasi "
        "yang lenyap di kedua ujung untuk masalah pada selang 0 sampai 2.",
        "Pembahasan tidak membahas variasi yang tidak lenyap di ujung; kasus ujung bebas ditunda ke Bab 8.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat utama penurunan syarat.",
        "Memakai variasi yang tidak lenyap di ujung sehingga fungsi pembandingnya melanggar syarat batas.",
        S3,
    ),
    s(
        "Fungsional dan nilainya",
        "Pembaca mampu menjelaskan arti fungsional dan menghitung nilainya untuk fungsi tertentu.",
        ["Masukan berupa fungsi", "Keluaran berupa angka", "Perbandingan nilai"],
        "Fungsional adalah aturan yang menerima fungsi dan menghasilkan angka. Nilainya dihitung dengan menyubstitusikan fungsi "
        "itu ke integralnya.",
        "Tulis fungsionalnya, substitusikan satu fungsi, hitung integralnya, lalu bandingkan dengan fungsi lain.",
        "Contoh: fungsional panjang busur memberi nilai √2 untuk garis lurus dari (0, 0) ke (1, 1). Latihan: hitung nilai "
        "fungsional yang sama untuk lintasan patah lewat (0, 1).",
        "Pembahasan tidak membahas fungsional bernilai vektor; fungsional bernilai skalar dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi inti pembandingan.",
        "Menghitung nilai fungsional pada satu titik, bukan pada seluruh fungsi.",
        S2,
    ),
    s(
        "Pertanyaan variasi yang tersusun rapi",
        "Pembaca mampu menyusun pertanyaan variasi secara rapi dan lengkap.",
        ["Fungsional", "Kelas fungsi", "Syarat batas"],
        "Pertanyaan variasi yang lengkap memuat tiga hal: fungsional yang dinilai, kelas fungsi yang dibandingkan, dan syarat "
        "batasnya. Tanpa ketiga hal itu, jawaban optimalnya tidak dapat ditentukan.",
        "Tulis fungsionalnya, tetapkan kelas fungsinya, sebutkan syarat batasnya, lalu nyatakan pertanyaannya.",
        "Contoh: meminimumkan panjang busur dalam kelas fungsi bernilai real yang melalui dua titik tetap. Latihan: susun "
        "pertanyaan untuk memaksimumkan luas dengan keliling tetap.",
        "Pembahasan tidak membahas kelas fungsi yang tidak terbatas; kelas wajar dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi format baku pertanyaan.",
        "Melewatkan kelas fungsinya sehingga jawaban yang diperoleh tidak dapat dibandingkan.",
        S4,
    ),
    s(
        "Keterbatasan kerangka intuitif",
        "Pembaca mampu menyebutkan keterbatasan kerangka intuitif yang dipakai.",
        ["Tanpa bukti keberadaan", "Tanpa syarat cukup", "Cukup untuk pengantar"],
        "Kerangka intuitif tidak membuktikan bahwa jawaban optimalnya ada, dan tidak memastikan bahwa titik stasioner yang "
        "diperoleh benar-benar minimum. Kedua hal itu dibahas secara terbatas pada Bab 12.",
        "Catat hal yang belum dibuktikan, hubungkan dengan bab terkait, lalu gunakan kerangka ini sesuai batasnya.",
        "Contoh: persamaan Euler-Lagrange hanya memberi syarat perlu sehingga jawabannya masih perlu diperiksa. Latihan: sebutkan "
        "dua hal yang belum dijamin kerangka intuitif.",
        "Pembahasan tidak membahas bukti keberadaan secara formal; batas kerangka yang ditandai.",
        "Subbab ini menutup Bab 2 dan menyambung ke masalah dasar Bab 3.",
        "Menyimpulkan titik stasioner otomatis minimum tanpa pemeriksaan tambahan.",
        S3,
    ),
)

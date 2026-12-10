# -*- coding: utf-8 -*-
"""bab38_c03.py — Bab 3 Buku 38: Masalah Dasar: Fungsi yang Meminimumkan Integral."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §8.1 panjang busur sebagai fungsional."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 panjang busur dan luas permukaan."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Calculus of Variations*, contoh masalah dasar variasi."
S4 = "Paul's Online Math Notes, *Calculus — Arc Length*, rumus panjang busur dan pemakaiannya."

BAB = bab(
    "Masalah Dasar: Fungsi yang Meminimumkan Integral",
    "Bab ini menuliskan masalah variasi paling sederhana dengan batas tetap, yaitu pencarian fungsi yang meminimumkan integral "
    "pembobot tertentu.",
    "Pembahasan dibatasi pada fungsional orde satu dengan dua ujung terikat. Pembobot yang memuat turunan kedua ditunda ke "
    "Bab 11.",
    s(
        "Panjang busur sebagai fungsional",
        "Pembaca mampu menuliskan panjang busur lintasan sebagai fungsional.",
        ["Rumus panjang busur", "Turunan fungsi", "Batas integrasi"],
        "Panjang busur lintasan ditulis sebagai integral akar satu tambah kuadrat turunannya. Rumus itu menjadi contoh baku "
        "fungsional yang akan diminimumkan.",
        "Tulis rumus panjang busurnya, tentukan batasnya, lalu susun fungsional yang sesuai.",
        "Contoh: lintasan dari (0, 0) ke (1, 1) memiliki panjang busur yang dihitung dengan integral dari nol sampai satu. "
        "Latihan: tulis fungsional untuk lintasan dari (0, 0) ke (2, 1).",
        "Pembahasan tidak membahas lintasan yang tidak dapat ditulis sebagai fungsi; grafik fungsi dipakai.",
        "Subbab ini melanjutkan bentuk umum fungsional Bab 2 dan menjadi contoh pertama.",
        "Menuliskan rumus panjang busur dengan akar satu tambah kuadrat absis sehingga tidak sesuai.",
        S4,
    ),
    s(
        "Nilai fungsional pada beberapa kandidat",
        "Pembaca mampu menghitung nilai fungsional pada beberapa kandidat lintasan.",
        ["Garis lurus", "Lintasan patah", "Perbandingan nilai"],
        "Nilai fungsional dihitung untuk beberapa kandidat agar terlihat perbedaan nilainya. Perbandingan itu memberi gambaran "
        "bahwa jawaban optimal bukan satu-satunya lintasan yang mungkin.",
        "Pilih beberapa kandidat, hitung nilai fungsionalnya, lalu bandingkan hasilnya.",
        "Contoh: garis lurus dari (0, 0) ke (1, 1) memberi panjang √2 ≈ 1,4142, sedangkan lintasan patah lewat (0, 1) memberi 2. "
        "Latihan: hitung untuk lintasan parabolik y = x².",
        "Pembahasan tidak membahas pembuktian bahwa garis lurus memang terpendek; perbandingan nilainya dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi gambaran awal.",
        "Menyimpulkan kandidat dengan nilai terkecil di antara beberapa contoh sudah pasti optimal.",
        S1,
    ),
    s(
        "Bentuk masalah dengan batas tetap",
        "Pembaca mampu menuliskan masalah variasi dengan batas tetap secara lengkap.",
        ["Ujung ditetapkan", "Kelas fungsi", "Pernyataan masalah"],
        "Masalah dengan batas tetap menetapkan nilai fungsi di kedua ujungnya. Penetapan itu membatasi kelas fungsi yang "
        "dibandingkan sehingga jawabannya tidak memuat konstanta bebas yang berlebihan.",
        "Tetapkan nilai di kedua ujung, batasi kelas fungsinya, lalu nyatakan masalahnya.",
        "Contoh: masalah panjang busur terpendek dari (0, 0) ke (1, 1) menetapkan nilai nol dan satu di kedua ujung. Latihan: "
        "nyatakan masalah untuk lintasan dari (0, 1) ke (2, 3).",
        "Pembahasan tidak membahas ujung bebas; kasus itu dibahas pada Bab 8.",
        "Subbab ini melanjutkan Subbab A dan menjadi format masalah baku.",
        "Menetapkan nilai di satu ujung saja sehingga jawabannya masih memuat konstanta.",
        S3,
    ),
    s(
        "Kasus pembobot yang hanya bergantung turunan",
        "Pembaca mampu menangani kasus pembobot yang hanya bergantung pada turunan fungsinya.",
        ["Pembobot tanpa y", "Persamaan sederhana", "Garis lurus"],
        "Bila pembobotnya hanya bergantung pada turunan, fungsionalnya tidak berubah terhadap geseran vertikal. Akibatnya jawaban "
        "optimalnya berupa garis lurus yang menyesuaikan syarat batasnya.",
        "Periksa ketergantungan pembobotnya, tulis kesimpulan bentuk jawabannya, lalu sesuaikan dengan syarat batasnya.",
        "Contoh: pembobot akar satu tambah kuadrat turunan hanya bergantung pada turunan sehingga jawabannya garis lurus. "
        "Latihan: tentukan garis untuk ujung (1, 2) dan (3, 6).",
        "Pembahasan tidak menurunkan sifat itu secara formal; pembacaan bentuk pembobotnya dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi jalan pintas.",
        "Menganggap semua masalah dengan pembobot sederhana berjawaban garis lurus.",
        S2,
    ),
    s(
        "Menyiapkan syarat stasioner",
        "Pembaca mampu menjelaskan mengapa masalah dasar ini menuntun pada persamaan Euler-Lagrange.",
        ["Nilai stasioner", "Variasi kecil", "Persamaan yang menyusul"],
        "Jawaban masalah dasar ditandai oleh nilai fungsional yang stasioner terhadap variasi kecil. Syarat itu diterjemahkan "
        "menjadi persamaan diferensial yang diturunkan pada Bab 4.",
        "Ambil variasi kecil, tuntut nilai fungsionalnya stasioner, lalu catat persamaan yang muncul.",
        "Contoh: variasi kecil pada panjang busur menuntun pada persamaan turunan kedua nol yang berarti garis lurus. Latihan: "
        "jelaskan mengapa variasi yang lenyap di ujung diperlukan.",
        "Pembahasan tidak menurunkan persamaannya secara rinci; arah penurunannya yang ditunjukkan.",
        "Subbab ini menutup Bab 3 dan menyambung ke persamaan Euler-Lagrange Bab 4.",
        "Menuntut nilai fungsional nol, padahal yang dituntut adalah nilai stasioner.",
        S1,
    ),
)

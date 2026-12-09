# -*- coding: utf-8 -*-
"""bab24_c04.py — Bab 4 Buku 24: Kerja oleh Medan Tetap pada Lintasan Lurus."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 medan tetap."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 medan konstan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Constant Field Work*."

BAB = bab(
    "Kerja oleh Medan Kekuatan Konstan pada Lintasan Lurus",
    "Bab ini menyelesaikan kasus paling sederhana yang menjadi pemeriksaan akal sehat hasil hitung.",
    "Tanpa lintasan lengkung pada medan tetap; bentuk itu dibahas sebagai pembanding pada Bab 12.",
    s(
        "Rumus kerja medan tetap W = F · (B − A)",
        "Pembaca mampu memakai rumus kerja medan tetap, lalu menjelaskannya melalui parameterisasi.",
        ["Hasil hanya bergantung titik ujung", "Rumus W = F · (B − A)", "Contoh F = ⟨2, 3⟩ dari (0, 0) ke (1, 4)"],
        "Pada medan tetap, kerja sepanjang lintasan lurus hanya bergantung pada vektor perpindahan ujung ke ujung. Rumusnya "
        "W = F · (B − A) sehingga parameterisasi lurus tidak perlu disusun.",
        "Pertama hitung vektor perpindahannya, lalu hitung hasil kali titiknya dengan medan, kemudian periksa satuannya, misalnya "
        "F = ⟨2, 3⟩ dari (0, 0) ke (1, 4).",
        "Contoh: F = ⟨2, 3⟩ dari (0, 0) ke (1, 4) memberi kerja 2 + 12 = 14. Latihan: hitung kerja F = ⟨−1, 4⟩ dari (1, 1) ke "
        "(3, 2).",
        "Pembahasan tidak membahas medan tetap yang bekerja pada lintasan lengkung bertingkat; bentuk itu hanya disebut sebagai "
        "pembanding.",
        "Subbab ini memakai kerja Bab 2 dan hasil kali titik Buku 22 Bab 2.",
        "Mengalikan besar medan dengan panjang lintasan, sehingga sudutnya terlewat.",
        S1,
    ),
    s(
        "Kerja nol pada perpindahan tegak lurus",
        "Pembaca mampu menentukan perpindahan yang memberi kerja nol, lalu menjelaskannya secara geometris.",
        ["Hasil kali titik nol", "Perpindahan tegak lurus medan", "Contoh F = ⟨3, 0⟩ dan perpindahan tegak"],
        "Kerja medan tetap bernilai nol bila perpindahannya tegak lurus medan. Keadaan itu dapat dipakai sebagai pemeriksaan cepat "
        "pada soal serupa.",
        "Pertama tentukan arah medan, lalu tentukan arah perpindahan, kemudian periksa ketegaklurusannya, misalnya F = ⟨3, 0⟩ "
        "dengan perpindahan tegak.",
        "Contoh: F = ⟨3, 0⟩ dengan perpindahan ⟨0, 5⟩ memberi kerja 0. Latihan: cari satu perpindahan yang memberi kerja nol untuk "
        "medan ⟨1, 2⟩.",
        "Pembahasan tidak membahas kerja nol karena perpindahan nol; kasus itu hanya disebut sebagai kasus sepele.",
        "Subbab ini memakai Subbab A dan uji tegak lurus Buku 22 Bab 2.",
        "Menyimpulkan kerja nol karena medannya nol, padahal medannya dapat bukan nol.",
        S2,
    ),
    s(
        "Kerja medan tetap pada lintasan bersegmen",
        "Pembaca mampu menghitung kerja lintasan bersegmen, lalu memeriksanya dengan perpindahan total.",
        ["Penjumlahan kerja tiap segmen", "Hasil sama dengan perpindahan ujung ke ujung", "Contoh lintasan huruf L"],
        "Pada medan tetap, kerja lintasan bersegmen sama dengan kerja perpindahan ujung ke ujungnya. Sifat itu menjadi pemeriksaan "
        "yang kuat untuk hasil hitung per segmen.",
        "Pertama hitung kerja tiap segmen, lalu jumlahkan, kemudian bandingkan dengan perpindahan ujung ke ujung, misalnya "
        "lintasan huruf L.",
        "Contoh: F = ⟨2, 1⟩ dari (0, 0) ke (1, 0) lalu ke (1, 3) memberi kerja 2 + 3 = 5, sama dengan 2 + 3 dari perpindahan "
        "⟨1, 3⟩. Latihan: hitung kerja F = ⟨1, 1⟩ pada lintasan (0, 0) ke (2, 0) lalu ke (2, 2).",
        "Pembahasan tidak membahas lintasan yang berbalik arah di tengah; bentuk itu dipecah pada titik baliknya.",
        "Subbab ini memakai Subbab A dan penjumlahan lintasan Buku 21 Bab 4.",
        "Menjumlahkan panjang kedua segmen sebagai pengganti kerja tiap segmen.",
        S3,
    ),
    s(
        "Pemeriksaan hasil dengan panjang dan sudut",
        "Pembaca mampu memeriksa hasil, lalu memakai batas W ≤ ‖F‖·‖d‖.",
        ["Batas atas hasil kerja", "Sudut yang memperkecil hasil", "Contoh F = ⟨3, 4⟩ dan perpindahan 5"],
        "Kerja tidak pernah melebihi hasil kali panjang medan dengan panjang perpindahan. Batas itu dipakai menolak hasil yang "
        "terlalu besar.",
        "Pertama hitung panjang medan dan perpindahan, lalu kalikan, kemudian bandingkan dengan hasil, misalnya F = ⟨3, 4⟩ dengan "
        "perpindahan berpanjang 5.",
        "Contoh: F = ⟨3, 4⟩ berpanjang 5 dengan perpindahan berpanjang 2 memberi kerja paling besar 10. Latihan: periksa hasil kerja "
        "12 untuk data yang sama.",
        "Pembahasan tidak membahas batas bawah hasil kerja; batas bawah hanya bernilai negatif dari batas atas itu.",
        "Subbab ini memakai Subbab A dan panjang vektor Buku 22 Bab 1.",
        "Menerima hasil kerja yang melebihi hasil kali kedua panjangnya.",
        S1,
    ),
    s(
        "Kasus batas: medan hampir tetap pada lintasan panjang",
        "Pembaca mampu menilai batas keberlakuan rumus, lalu memutuskan kapan rumus tetap dipakai.",
        ["Medan yang berubah sedikit", "Galat yang tumbuh dengan panjang lintasan", "Contoh medan ⟨1 + 0,01x, 0⟩"],
        "Rumus medan tetap hanya berlaku bila perubahannya dapat diabaikan sepanjang lintasan. Pada lintasan sangat panjang, "
        "perubahan kecil medan dapat menumpuk menjadi galat besar.",
        "Pertama periksa besar perubahan medan, lalu bandingkan dengan panjang lintasannya, kemudian putuskan pemakaian rumus, "
        "misalnya medan ⟨1 + 0,01x, 0⟩.",
        "Contoh: medan ⟨1 + 0,01x, 0⟩ sepanjang 100 satuan berubah 1 satuan sehingga galatnya mencapai 100 kali lipat perubahan. "
        "Latihan: periksa pemakaian rumus pada panjang 10.",
        "Pembahasan tidak membahas taksiran galat secara formal; keputusan diambil dari perbandingan perubahan dan panjang.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian medan tetap.",
        "Memakai rumus medan tetap pada medan yang berubah nyata, sehingga hasilnya menyimpang jauh.",
        S2,
    ),
)

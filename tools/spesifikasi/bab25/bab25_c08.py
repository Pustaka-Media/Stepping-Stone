# -*- coding: utf-8 -*-
"""bab25_c08.py — Bab 8 Buku 25: Perbedaan Potensial dan Kerja."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 teorema dasar integral garis."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 teorema dasar."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Fundamental Theorem for Line Integrals*."

BAB = bab(
    "Perbedaan Potensial dan Kerja antara Dua Titik",
    "Bab ini menunjukkan bahwa kerja hanya bergantung ujung melalui selisih nilai potensial.",
    "Tanpa bukti formal teorema dasar integral garis; pembuktiannya disarikan melalui aturan rantai.",
    s(
        "Rumus kerja melalui selisih potensial",
        "Pembaca mampu memakai rumus, lalu menghitung kerja tanpa integral garis.",
        ["Rumus W = φ(B) − φ(A)", "Ketergantungan hanya pada ujung", "Contoh F = ⟨2x, 2y⟩"],
        "Pada medan konservatif, kerja dari A ke B sama dengan selisih nilai potensial di kedua titik. Rumus itu menghapus "
        "kebutuhan menghitung integral garis sepanjang lintasan.",
        "Pertama tentukan potensialnya, lalu hitung nilainya di kedua ujung, kemudian kurangkan, misalnya F = ⟨2x, 2y⟩.",
        "Contoh: F = ⟨2x, 2y⟩ dari (0, 0) ke (1, 2) memberi 1 + 4 − 0 = 5. Latihan: hitung dari (1, 1) ke (2, 3).",
        "Pembahasan tidak membahas medan tidak konservatif; rumus hanya berlaku pada medan konservatif.",
        "Subbab ini memakai Subbab A Bab 2 dan kerja Buku 24 Bab 2.",
        "Mengurangkan nilai potensial dengan urutan terbalik sehingga tandanya salah.",
        S1,
    ),
    s(
        "Ketidakbergantungan pada lintasan",
        "Pembaca mampu menjelaskan akibat rumus, lalu memilih lintasan paling mudah.",
        ["Semua lintasan memberi hasil sama", "Pemilihan lintasan termudah", "Contoh lintasan berliku"],
        "Karena hasilnya hanya bergantung ujung, lintasan berliku boleh diganti lintasan lurus tanpa mengubah hasil. Penggantian "
        "itu mempercepat perhitungan manual.",
        "Pertama pastikan medannya konservatif, lalu pilih lintasan termudah, kemudian hitung integralnya, misalnya lintasan "
        "berliku.",
        "Contoh: medan ⟨2x, 2y⟩ pada lintasan berliku dari (0, 0) ke (1, 2) tetap memberi 5. Latihan: pilih lintasan termudah dari "
        "(0, 1) ke (2, 2).",
        "Pembahasan tidak membahas penggantian lintasan pada daerah berlubang; bentuk itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A dan pemilihan lintasan Buku 24 Bab 11.",
        "Mengganti lintasan pada medan nonkonservatif sehingga hasilnya berubah.",
        S2,
    ),
    s(
        "Kerja pada lintasan tertutup sebagai pemeriksaan",
        "Pembaca mampu memakai rumus, lalu menunjukkan kerja tertutup nol.",
        ["Selisih potensial nol pada ujung sama", "Pemeriksaan kerja tertutup", "Contoh kurva tertutup"],
        "Pada lintasan tertutup, titik awal dan akhirnya sama sehingga selisih potensialnya nol. Hasil itu memberi pemeriksaan cepat "
        "pada setiap perhitungan kerja tertutup.",
        "Pertama kenali lintasan tertutupnya, lalu hitung selisih potensialnya, kemudian simpulkan hasilnya nol, misalnya kurva "
        "tertutup.",
        "Contoh: medan ⟨2x, 2y⟩ pada segitiga tertutup mana pun memberi kerja 0. Latihan: periksa medan ⟨3x², 3y²⟩ pada persegi "
        "tertutup.",
        "Pembahasan tidak membahas lintasan tertutup yang memotong singularitas; bentuk itu ada pada Bab 11.",
        "Subbab ini memakai Subbab A dan lintasan tertutup Buku 24 Bab 5.",
        "Menghitung kerja tertutup per segmen lalu lupa bahwa ujungnya sama.",
        S3,
    ),
    s(
        "Beda potensial dan beda energi",
        "Pembaca mampu membedakan keduanya, lalu memakai satuan sebagai penanda.",
        ["Potensial matematis dan energi fisika", "Satuan yang berbeda", "Contoh potensial listrik"],
        "Potensial matematis bersatuan medan kali panjang, sedangkan energi potensial fisika bersatuan energi. Pada kasus listrik, "
        "potensial bersatuan volt dan energinya joule.",
        "Pertama tentukan besaran yang dicari, lalu pilih rumusnya, kemudian periksa satuannya, misalnya potensial listrik.",
        "Contoh: potensial listrik 5 volt pada muatan 2 coulomb memberi energi 10 joule. Latihan: hitung energi untuk muatan 3 "
        "coulomb pada potensial yang sama.",
        "Pembahasan tidak membahas perbedaan potensial dan beda potensial secara istilah; keduanya dipakai bergantian.",
        "Subbab ini memakai Subbab A dan satuan Buku 24 Bab 18.",
        "Menyamakan potensial dengan energi karena rumusnya mirip.",
        S1,
    ),
    s(
        "Kasus batas: kerja yang tampak bergantung lintasan karena salah potensial",
        "Pembaca mampu melacak penyebab, lalu menghitung ulang potensialnya.",
        ["Potensial yang tidak lolos verifikasi", "Hasil yang tampak berbeda", "Contoh potensial dengan fungsi sisa hilang"],
        "Hasil kerja yang tampak bergantung lintasan sering berasal dari potensial yang salah, misalnya fungsi sisa yang diabaikan. "
        "Verifikasi gradien potensial memunculkan kekeliruan itu.",
        "Pertama verifikasi potensialnya, lalu hitung ulang selisihnya, kemudian bandingkan dengan integral langsung, misalnya "
        "potensial dengan fungsi sisa hilang.",
        "Contoh: potensial x y yang ditulis tanpa fungsi sisa tetap benar, tetapi potensial x² yang diabaikan suku y² memberi hasil "
        "salah. Latihan: verifikasi potensial medan ⟨2x y, x² + 2y⟩.",
        "Pembahasan tidak membahas pelacakan galat numerik; pelacakan dilakukan pada bentuk potensialnya.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian selisih potensial.",
        "Menyalahkan lintasannya padahal potensial yang dipakai salah.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab23_c19.py — Bab 19 Buku 23: Studi Kasus Analisis Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 studi kasus operator."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study with div and curl*."

BAB = bab(
    "Studi Kasus: Menganalisis Medan dari Konteks Fisika",
    "Bab ini menuntun analisis divergensi dan curl pada medan hasil model fisika yang diberikan. Spesifikasi kasus: satu acuan "
    "analitik untuk verifikasi hasil analisis medan.",
    "Kasus dibatasi pada medan bidang berkomponen polinomial dengan acuan analitik berupa nilai divergensi dan curl yang "
    "diketahui dari pola bakunya.",
    s(
        "Membaca model medan kasus",
        "Pembaca mampu membaca model kasus, lalu memisahkan bagian yang memancar dan yang berputar.",
        ["Pemisahan bagian radial dan sirkular", "Penulisan model gabungan", "Contoh F = ⟨2x − y, x + 2y⟩"],
        "Model kasus ditulis sebagai gabungan bagian yang memancar dan bagian yang berputar. Pemisahan itu memudahkan analisis "
        "kedua operator.",
        "Pertama kelompokkan suku searah posisi, lalu kelompokkan suku silang, kemudian tuliskan model gabungannya, misalnya "
        "F = ⟨2x − y, x + 2y⟩.",
        "Contoh: F = ⟨2x − y, x + 2y⟩ memuat bagian pancar ⟨2x, 2y⟩ dan bagian putar ⟨−y, x⟩. Latihan: pisahkan model "
        "F = ⟨x − 2y, 2x + y⟩.",
        "Pembahasan tidak membahas model dengan komponen tak linear; kasus memakai polinomial derajat satu.",
        "Subbab ini memakai penjumlahan medan Buku 22 Bab 9 dan pola medan Buku 22 Bab 13.",
        "Menganggap setiap suku silang pasti bagian putar, padahal pasangannya harus diperiksa.",
        S1,
    ),
    s(
        "Menghitung divergensi dan curl model",
        "Pembaca mampu menghitung kedua operator, lalu memeriksanya dengan acuan pola baku.",
        ["Divergensi bagian pancar", "Curl bagian putar", "Contoh model gabungan"],
        "Divergensi model hanya bergantung pada bagian pancarnya, sedangkan curl hanya bergantung pada bagian putarnya. Acuan pola "
        "baku dipakai memastikan hasil hitung sesuai.",
        "Pertama hitung divergensinya, lalu curl-nya, kemudian bandingkan dengan acuan pola baku, misalnya model gabungan.",
        "Contoh: F = ⟨2x − y, x + 2y⟩ berdivergensi 4 dan bercurl ⟨0, 0, 2⟩, sesuai acuan pola 2r dan putaran tegar. Latihan: "
        "hitung keduanya untuk F = ⟨3x − 2y, 2x + 3y⟩.",
        "Pembahasan tidak membahas model dengan bagian yang saling memengaruhi; kasus memakai bagian yang terpisah.",
        "Subbab ini memakai Bab 2 dan Bab 6 serta Subbab A.",
        "Menghitung divergensi pada bagian putar, sehingga hasilnya selalu nol tanpa alasan.",
        S2,
    ),
    s(
        "Verifikasi dengan acuan analitik",
        "Pembaca mampu memverifikasi hasil, lalu memakai acuan yang disediakan kasus.",
        ["Acuan nilai divergensi dan curl", "Perbandingan hasil dengan acuan", "Contoh acuan 4 dan 2"],
        "Acuan analitik kasus berupa nilai divergensi dan curl yang sudah diketahui dari pola bakunya. Perbandingan hasil dengan "
        "acuan itu menjadi verifikasi utama.",
        "Pertama catat nilai acuannya, lalu bandingkan hasil hitung, kemudian tandai selisihnya, misalnya acuan 4 dan 2.",
        "Contoh: hasil divergensi 4 dan curl 2 pada model kasus sesuai acuan pola 2r dan putaran tegar. Latihan: verifikasi hasil "
        "untuk model F = ⟨−y, x⟩.",
        "Pembahasan tidak membahas acuan untuk model tak linear; kasus memakai acuan pola baku.",
        "Subbab ini memakai Subbab B dan verifikasi Bab 10.",
        "Membandingkan hasil dengan acuan yang satuannya berbeda, sehingga selisihnya tidak bermakna.",
        S3,
    ),
    s(
        "Menafsirkan hasil analisis",
        "Pembaca mampu menafsirkan hasil, lalu menyebutkan sifat aliran kasusnya.",
        ["Sifat memancar dan berputar", "Kesesuaian dengan data pengamatan", "Contoh aliran berpilin"],
        "Hasil analisis ditafsirkan sebagai sifat aliran: memancar, berputar, atau keduanya. Tafsiran itu dibandingkan dengan data "
        "pengamatan kasus.",
        "Pertama baca tanda divergensinya, lalu arah curl-nya, kemudian simpulkan sifat alirannya, misalnya aliran berpilin.",
        "Contoh: divergensi positif 4 dan curl 2 menandakan aliran yang memancar sekaligus berpilin. Latihan: tafsirkan model "
        "dengan divergensi 0 dan curl −3.",
        "Pembahasan tidak membahas dinamika fluida lanjutan; tafsiran dibatasi pada kedua operator itu.",
        "Subbab ini memakai Subbab B dan C serta tafsir Bab 13.",
        "Menafsirkan aliran hanya dari divergensi, sehingga sifat putarnya terlewat.",
        S1,
    ),
    s(
        "Laporan analisis kasus",
        "Pembaca mampu menyusun laporan kasus, lalu melengkapi kelima bagiannya.",
        ["Model, operator, hasil, verifikasi, tafsiran", "Pemeriksaan pada setiap bagian", "Contoh laporan model gabungan"],
        "Laporan kasus memuat model medan, kedua operator, hasil hitung, verifikasi acuan, dan tafsiran. Kelima bagian itu "
        "diperiksa sebelum laporan ditutup.",
        "Pertama tuliskan modelnya, lalu hasil kedua operator, kemudian verifikasinya, dan terakhir tafsirannya, misalnya laporan "
        "model gabungan.",
        "Contoh: laporan memuat F = ⟨2x − y, x + 2y⟩, divergensi 4, curl 2, verifikasi acuan, dan tafsiran aliran berpilin. "
        "Latihan: susun laporan untuk model F = ⟨3x, 3y⟩.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup studi kasus.",
        "Melaporkan hasil tanpa verifikasi acuan, sehingga kekeliruan tanda tidak terdeteksi.",
        S2,
    ),
)

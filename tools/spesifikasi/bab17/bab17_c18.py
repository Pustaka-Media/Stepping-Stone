# -*- coding: utf-8 -*-
"""bab17_c18.py — Bab 18 Buku 17: Studi Kasus: Menganalisis Permukaan Model di Titik Penting."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 studi kasus permukaan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 studi kasus gradien."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 studi kasus model."

BAB = bab(
    "Studi Kasus: Menganalisis Permukaan Model di Titik Penting",
    "Bab ini menuntun analisis lengkap permukaan model pada titik-titik yang khas dan bermakna. Kasus utama adalah suhu "
    "pada permukaan paraboloid beserta nilai pada titik-titik yang diperiksa.",
    "Tanpa peramalan dan tanpa optimasi; analisis dibatasi pada gradien, laju berarah, bidang singgung, dan garis normal "
    "di titik tertentu.",
    s(
        "Kasus suhu pada permukaan paraboloid",
        "Pembaca mampu menganalisis suhu pada permukaan paraboloid di satu titik, lalu menyimpulkan arah pendinginan "
        "tercepat.",
        [
            "Suhu sebagai fungsi dua posisi pada paraboloid",
            "Gradien suhu sebagai arah perubahan tercepat",
            "Contoh T(x, y) = 100 − x² − 2y² di (2, 1)",
        ],
        "Suhu pada permukaan paraboloid ditulis sebagai fungsi dua posisi dengan suku kuadrat negatif. Gradien suhunya "
        "menunjuk arah kenaikan tercepat, dan arah berlawanannya adalah arah pendinginan tercepat.",
        "Pertama susun rumus suhunya, lalu hitung gradien di titik yang diperiksa, kemudian tafsirkan arahnya, misalnya "
        "T = 100 − x² − 2y² di (2, 1) memberi (−4, −4).",
        "Contoh: T(x, y) = 100 − x² − 2y² di (2, 1) bernilai 94 dengan gradien (−4, −4), sehingga pendinginan tercepat "
        "berada pada arah (0,71; 0,71). Latihan: tentukan arah pendinginan tercepat di (1, 2).",
        "Pembahasan tidak membahas perpindahan panas; seluruh tafsir dibatasi pada pembacaan gradien.",
        "Subbab ini memakai gradien Bab 1 dan aplikasi medan suhu Bab 10.",
        "Menyebut arah gradien sebagai arah pendinginan, padahal pendinginan berada pada arah berlawanan.",
        S1,
    ),
    s(
        "Bidang singgung dan garis normal pada titik khas",
        "Pembaca mampu menyusun bidang singgung dan garis normal permukaan suhu, lalu menafsirkan kemiringannya.",
        [
            "Bidang singgung pada titik khas",
            "Garis normal sebagai arah perubahan tercepat",
            "Contoh T(x, y) = 100 − x² − 2y² di (2, 1)",
        ],
        "Bidang singgung permukaan suhu memberi gambaran kemiringan suhu di sekitar titik. Garis normalnya sejajar arah "
        "perubahan suhu tercepat.",
        "Pertama hitung nilai dan gradiennya, lalu susun bidang singgungnya, kemudian susun garis normalnya, misalnya "
        "T = 100 − x² − 2y² di (2, 1) memberi z = 94 − 4(x − 2) − 4(y − 1).",
        "Contoh: bidang singgung permukaan T di (2, 1) adalah z = 106 − 4x − 4y, dengan garis normal berarah (−4, −4, 1). "
        "Latihan: susun bidang singgung permukaan T di (1, 2).",
        "Pembahasan tidak membahas kelengkungan permukaan suhu; kelengkungan itu di luar cakupan buku ini.",
        "Subbab ini memakai bidang singgung Bab 5 dan normal Bab 8.",
        "Menyusun bidang singgung tanpa nilai fungsi, sehingga bidangnya tidak melalui titik kerja.",
        S2,
    ),
    s(
        "Analisis arah pada beberapa titik sekaligus",
        "Pembaca mampu menganalisis arah perubahan suhu di beberapa titik, lalu membandingkan titik mana yang paling cepat "
        "berubah.",
        [
            "Gradien di beberapa titik",
            "Perbandingan norma gradien",
            "Contoh titik (1, 0), (2, 1), dan (0, 2)",
        ],
        "Norma gradien di beberapa titik menunjukkan titik mana yang perubahannya paling cepat. Arah perubahannya dibaca "
        "dari arah gradien di titik yang sama.",
        "Pertama hitung gradien di tiap titik, lalu hitung normanya, kemudian bandingkan hasilnya, misalnya (2, 1) memberi "
        "norma √32.",
        "Contoh: T(x, y) = 100 − x² − 2y² memiliki gradien (−2, 0), (−4, −4), dan (0, −8) di tiga titik itu, sehingga titik "
        "(0, 2) paling cepat berubah. Latihan: bandingkan norma gradien di (1, 1) dan (2, 0).",
        "Pembahasan tidak membahas arah optimum global; analisis dibatasi pada titik yang diberikan.",
        "Subbab ini memakai Subbab A dan B serta arah tercepat Bab 2.",
        "Membandingkan besar komponen tunggal sebagai ganti norma, sehingga titik tercepat keliru.",
        S3,
    ),
    s(
        "Kasus perbandingan dua model suhu",
        "Pembaca mampu membandingkan dua model suhu pada titik yang sama, lalu menyimpulkan model mana yang lebih cepat "
        "berubah.",
        [
            "Dua model dengan koefisien berbeda",
            "Perbandingan norma gradien",
            "Contoh T₁ = 100 − x² − 2y² dan T₂ = 100 − 2x² − y²",
        ],
        "Dua model suhu dengan koefisien berbeda dapat dibandingkan melalui norma gradiennya di titik yang sama. Model "
        "dengan koefisien lebih besar pada arah yang dominan berubah lebih cepat.",
        "Pertama hitung gradien kedua model, lalu hitung normanya, kemudian bandingkan, misalnya T₁ memberi (−4, −4) dan "
        "T₂ memberi (−4, −2) di (2, 1).",
        "Contoh: pada titik (2, 1), T₁ = 100 − x² − 2y² memiliki norma gradien √32, sedangkan T₂ = 100 − 2x² − y² memiliki "
        "norma √20. Latihan: bandingkan kedua model di titik (1, 2).",
        "Pembahasan tidak membahas pemilihan model terbaik; perbandingan dibatasi pada laju perubahan di satu titik.",
        "Subbab ini memakai Subbab A dan C serta arah tercepat Bab 2.",
        "Membandingkan nilai suhu sebagai ganti norma gradien, padahal yang dibandingkan laju perubahannya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 perbandingan model.",
    ),
    s(
        "Laporan analisis model singkat",
        "Pembaca mampu menyusun laporan analisis model singkat, lalu memeriksa kelengkapan bagiannya.",
        [
            "Bagian model, perhitungan, tafsir, dan pemeriksaan",
            "Pemeriksaan kelengkapan laporan",
            "Contoh laporan suhu di titik (2, 1)",
        ],
        "Laporan analisis memuat empat bagian: model, perhitungan, tafsir, dan pemeriksaan. Laporan yang lengkap dapat "
        "dibaca ulang tanpa membuka catatan perhitungan.",
        "Pertama tulis modelnya, lalu catat perhitungannya, kemudian susun tafsir dan pemeriksaannya, misalnya laporan suhu "
        "memuat gradien (−4, −4) dan pemeriksaannya.",
        "Contoh: laporan analisis suhu di (2, 1) mencatat nilai 94, gradien (−4, −4), arah pendinginan, dan pemeriksaan "
        "pada arah sumbu. Latihan: susun laporan singkat untuk titik (1, 2).",
        "Pembahasan tidak membahas format laporan formal; empat bagian itu sudah cukup untuk keperluan belajar.",
        "Subbab ini memakai Subbab A sampai D dan menutup Buku 17.",
        "Menuliskan laporan tanpa bagian pemeriksaan, sehingga kekeliruan hitung tidak tertangkap.",
        S1,
    ),
)

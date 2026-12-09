# -*- coding: utf-8 -*-
"""bab24_c09.py — Bab 9 Buku 24: Orientasi dan Pembalikan Arah."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 orientasi kurva."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 arah penelusuran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Orientation of a Curve*."

BAB = bab(
    "Ketergantungan pada Orientasi dan Pembalikan Arah Lintasan",
    "Bab ini menunjukkan pengaruh arah tempuh pada hasil integral garis medan vektor.",
    "Tanpa aturan orientasi pada permukaan; aturan itu dibahas pada Buku 27.",
    s(
        "Aturan ∫_{−C} F · dr = −∫_C F · dr",
        "Pembaca mampu memakai aturan pembalikan, lalu menjelaskan asalnya dari hasil kali titik.",
        ["Pembalikan tanda turunan parameter", "Aturan ∫_{−C} = −∫_C", "Contoh ruas lurus dua arah"],
        "Menempuh kurva dalam arah sebaliknya membalik tanda turunan parameternya sehingga hasil integral medan berubah tanda. "
        "Aturan itu ditulis ∫_{−C} F · dr = −∫_C F · dr.",
        "Pertama tentukan arah semula, lalu balik arah tempuhnya, kemudian periksa perubahan tandanya, misalnya ruas lurus dua "
        "arah.",
        "Contoh: F = ⟨x, y⟩ dari (0, 0) ke (1, 0) memberi ½, sedangkan arah sebaliknya memberi −½. Latihan: periksa aturan itu pada "
        "ruas dari (1, 0) ke (2, 0).",
        "Pembahasan tidak membahas orientasi pada kurva ruang tertutup; contoh dibatasi kurva bidang.",
        "Subbab ini memakai penilaian Bab 3 dan orientasi Buku 21 Bab 5.",
        "Membalik batas parameter tanpa membalik tanda hasil integralnya.",
        S1,
    ),
    s(
        "Perbandingan dengan integral skalar",
        "Pembaca mampu membandingkan kedua integral, lalu menjelaskan mengapa hanya integral medan berubah tanda.",
        ["Integral skalar tidak bergantung arah", "Integral medan bergantung arah", "Contoh fungsi f = 1 pada satu ruas"],
        "Integral skalar menjumlahkan panjang busur tanpa arah sehingga tidak berubah tanda. Integral medan memuat hasil kali titik "
        "dengan perpindahan berarah sehingga berubah tanda.",
        "Pertama hitung integral skalar kedua arah, lalu integral medannya, kemudian bandingkan tandanya, misalnya f = 1 pada satu "
        "ruas.",
        "Contoh: f = 1 pada ruas berpanjang 1 memberi 1 pada kedua arah, sedangkan medan ⟨1, 0⟩ memberi 1 dan −1. Latihan: ulangi "
        "untuk medan ⟨0, 2⟩ pada ruas tegak.",
        "Pembahasan tidak mengulang definisi integral skalar; definisinya ada pada Buku 21 Bab 2.",
        "Subbab ini memakai Subbab A dan integral skalar Buku 21 Bab 2.",
        "Memberi tanda negatif pada integral skalar saat arahnya dibalik.",
        S2,
    ),
    s(
        "Pengaruh orientasi pada lintasan bersegmen",
        "Pembaca mampu menghitung lintasan bersegmen, lalu menjumlahkan kerja dengan tanda yang tepat.",
        ["Tanda tiap segmen sesuai arahnya", "Penjumlahan aljabar segmen", "Contoh lintasan pergi dan kembali"],
        "Pada lintasan bersegmen, setiap segmen membawa tandanya sendiri sesuai arah tempuhnya. Penjumlahan dilakukan secara "
        "aljabar, bukan dengan menjumlahkan besarnya.",
        "Pertama tentukan arah tiap segmen, lalu hitung kerja masing-masing, kemudian jumlahkan secara aljabar, misalnya lintasan "
        "pergi dan kembali.",
        "Contoh: F = ⟨1, 0⟩ pada lintasan dari (0, 0) ke (2, 0) lalu kembali ke (0, 0) memberi 2 − 2 = 0. Latihan: hitung bila "
        "kembalinya hanya sampai (1, 0).",
        "Pembahasan tidak membahas lintasan yang memotong dirinya sendiri; contoh memakai lintasan sederhana.",
        "Subbab ini memakai Subbab A dan penjumlahan segmen Bab 4.",
        "Menjumlahkan besar kerja tiap segmen sehingga hasilnya berlipat.",
        S3,
    ),
    s(
        "Orientasi baku lintasan tertutup",
        "Pembaca mampu menentukan orientasi baku, lalu menyesuaikan tanda hasilnya.",
        ["Arah berlawanan jarum jam sebagai baku", "Penyesuaian bila arahnya berlawanan", "Contoh lingkaran dua arah"],
        "Orientasi baku lintasan tertutup bidang adalah berlawanan jarum jam. Bila soal memakai arah sebaliknya, hasil integral "
        "dikalikan negatif.",
        "Pertama tentukan orientasi bakunya, lalu periksa arah soal, kemudian sesuaikan tandanya, misalnya lingkaran dua arah.",
        "Contoh: sirkulasi baku medan ⟨−y, x⟩ pada lingkaran satuan adalah 2π, sedangkan arah sebaliknya −2π. Latihan: tentukan "
        "sirkulasi baku medan ⟨y, −x⟩.",
        "Pembahasan tidak membahas orientasi baku pada kurva ruang; aturan untuk permukaan ada pada Buku 27 Bab 3.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 8.",
        "Memakai hasil arah sebaliknya sebagai nilai baku, sehingga tandanya tertukar.",
        S1,
    ),
    s(
        "Kasus batas: lintasan yang arahnya berubah di tengah",
        "Pembaca mampu memecah lintasan, lalu menjumlahkan hasil dengan tanda yang tepat.",
        ["Titik balik sebagai pemecah", "Tanda berbeda pada tiap bagian", "Contoh lintasan bolak-balik sebagian"],
        "Lintasan yang berbalik arah di tengah harus dipecah pada titik baliknya. Setiap bagian membawa tandanya sendiri sehingga "
        "hasil akhirnya tidak dapat dihitung sebagai satu integral.",
        "Pertama tandai titik baliknya, lalu pecah lintasannya, kemudian jumlahkan hasil tiap bagian, misalnya lintasan "
        "bolak-balik sebagian.",
        "Contoh: medan ⟨1, 0⟩ pada lintasan (0, 0) ke (2, 0), kembali ke (1, 0), lalu ke (3, 0) memberi 2 − 1 + 2 = 3. Latihan: "
        "hitung bila bagian terakhir berakhir di (1, 0).",
        "Pembahasan tidak membahas lintasan dengan banyak titik balik; contoh dibatasi dua titik balik.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian orientasi.",
        "Mengintegralkan lintasan berbalik arah sebagai satu parameter naik.",
        S2,
    ),
)

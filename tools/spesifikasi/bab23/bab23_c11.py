# -*- coding: utf-8 -*-
"""bab23_c11.py — Bab 11 Buku 23: Laplasian dan Operasi Turunan Orde Dua."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.7 Laplasian."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.7 operator Laplace."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: The Laplacian*."

BAB = bab(
    "Laplasian dan Operasi Turunan Orde Dua pada Skalar",
    "Bab ini memperkenalkan Laplasian sebagai gabungan divergensi gradien beserta tampilannya.",
    "Tanpa persamaan diferensial parsial dan tanpa penyelesaiannya; fungsi harmonik hanya dikenali dari nilai Laplasiannya.",
    s(
        "Definisi Laplasian fungsi skalar",
        "Pembaca mampu menuliskan Laplasian, lalu menghitungnya pada fungsi dua dan tiga peubah.",
        ["∇²f = f_xx + f_yy + f_zz", "Bentuk dua dimensi tanpa suku z", "Contoh f = x² + y²"],
        "Laplasian fungsi skalar adalah jumlah turunan parsial kedua terhadap setiap peubah. Operator ini ditulis ∇² atau Δ.",
        "Pertama turunkan dua kali terhadap x, lalu terhadap y, kemudian terhadap z bila ada, lalu jumlahkan, misalnya "
        "f = x² + y².",
        "Contoh: f = x² + y² memiliki Laplasian 2 + 2 = 4. Latihan: hitung Laplasian f = x³ + y³.",
        "Pembahasan tidak membahas Laplasian pada koordinat lengkung; bentuknya dihitung pada koordinat Kartesius.",
        "Subbab ini memakai turunan parsial Bab 1 dan divergensi Bab 2.",
        "Menambahkan turunan campuran ke dalam jumlah, padahal Laplasian hanya memuat turunan murni.",
        S1,
    ),
    s(
        "Laplasian sebagai divergensi gradien",
        "Pembaca mampu menjelaskan hubungan ∇²f = div(grad f), lalu memeriksanya pada satu fungsi.",
        ["Urutan operator div setelah grad", "Hasil berupa skalar", "Contoh f = x y"],
        "Laplasian dapat dipandang sebagai divergensi dari medan gradien fungsi itu. Karena itu hasilnya selalu skalar meskipun "
        "gradiennya vektor.",
        "Pertama hitung gradiennya, lalu hitung divergensi medan itu, kemudian bandingkan dengan Laplasian langsung, misalnya "
        "f = x y.",
        "Contoh: f = x y memiliki gradien ⟨y, x⟩ yang berdivergensi 0, sama dengan Laplasian langsungnya. Latihan: periksa "
        "hubungan itu pada f = x² y².",
        "Pembahasan tidak membahas bukti umum hubungan itu; pemeriksaan dilakukan pada contoh.",
        "Subbab ini memakai Subbab A dan gradien Buku 17 Bab 2.",
        "Menghitung curl gradien sebagai pengganti divergensi gradien, sehingga hasilnya nol.",
        S2,
    ),
    s(
        "Fungsi harmonik dan pengenalannya",
        "Pembaca mampu mengenali fungsi harmonik, lalu menyebutkan contohnya.",
        ["Laplasian nol di seluruh daerah", "Contoh f = x² − y²", "Pemeriksaan pada satu titik"],
        "Fungsi harmonik memiliki Laplasian nol di seluruh daerah asalnya. Fungsi seperti itu muncul pada persamaan panas dan "
        "aliran potensial.",
        "Pertama hitung Laplasiannya, lalu periksa hasilnya nol, kemudian namai fungsinya, misalnya f = x² − y².",
        "Contoh: f = x² − y² memiliki Laplasian 2 − 2 = 0 sehingga harmonik. Latihan: periksa apakah f = x³ − 3x y² harmonik.",
        "Pembahasan tidak membahas sifat nilai rata-rata fungsi harmonik; sifat itu hanya disebut sebagai catatan.",
        "Subbab ini memakai Subbab A dan fungsi dua peubah Buku 15 Bab 1.",
        "Menganggap fungsi harmonik selalu fungsi konstan, padahal banyak fungsi tak tetap yang harmonik.",
        S3,
    ),
    s(
        "Turunan orde dua lain: curl gradien dan div curl",
        "Pembaca mampu membedakan tiga hasil turunan orde dua, lalu menempatkan masing-masing pada jenisnya.",
        ["curl grad f = 0", "div curl F = 0", "Contoh f = x y z"],
        "Tiga gabungan operator orde dua menghasilkan jenis berbeda: curl gradien memberi vektor nol, divergensi curl memberi "
        "skalar nol, sedangkan Laplasian memberi skalar umum.",
        "Pertama tentukan gabungan operatornya, lalu hitung hasilnya, kemudian periksa jenis dan nilainya, misalnya f = x y z.",
        "Contoh: curl grad f untuk f = x y z adalah vektor nol, sedangkan Laplasian fungsi itu bernilai 0 juga karena seluruh "
        "sukunya turunan campuran. Latihan: hitung Laplasian f = x² + y² + z².",
        "Pembahasan tidak membahas operator orde tiga; pembahasan dibatasi pada orde dua.",
        "Subbab ini memakai Subbab A dan identitas Bab 10.",
        "Menukar hasil ketiga gabungan operator, sehingga kesimpulannya salah.",
        S1,
    ),
    s(
        "Kasus batas: Laplasian yang lenyap pada satu garis",
        "Pembaca mampu menemukan tempat Laplasian lenyap, lalu membedakannya dari fungsi harmonik.",
        ["Laplasian nol hanya di sebagian daerah", "Perbedaan dengan harmonik menyeluruh", "Contoh f = x³"],
        "Sebagian fungsi memiliki Laplasian yang lenyap hanya pada satu garis atau titik. Keadaan itu berbeda dari fungsi harmonik "
        "yang Laplasiannya lenyap di seluruh daerah.",
        "Pertama hitung Laplasiannya, lalu cari tempat nilainya nol, kemudian bandingkan dengan daerah asalnya, misalnya f = x³.",
        "Contoh: f = x³ memiliki Laplasian 6x yang lenyap pada garis x = 0 saja sehingga tidak harmonik. Latihan: periksa f = x² y.",
        "Pembahasan tidak membahas klasifikasi titik nol Laplasian; contoh memakai garis lurus.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian Laplasian.",
        "Menyimpulkan fungsi harmonik dari satu titik tempat Laplasiannya nol.",
        S2,
    ),
)

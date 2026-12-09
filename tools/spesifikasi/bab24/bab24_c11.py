# -*- coding: utf-8 -*-
"""bab24_c11.py — Bab 11 Buku 24: Memilih Lintasan Paling Sederhana."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.3 pemilihan lintasan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.3 lintasan sederhana."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Choosing a Path*."

BAB = bab(
    "Aplikasi Teknik: Memilih Lintasan yang Paling Sederhana",
    "Bab ini melatih memilih lintasan parametrik paling ringan tanpa mengubah hasil permasalahan yang sah.",
    "Tanpa penggantian lintasan pada medan nonkonservatif; penggantian itu hanya sah bila medannya bebas lintasan.",
    s(
        "Kriteria lintasan yang ringan",
        "Pembaca mampu menilai kandidat lintasan, lalu memilih yang paling mudah dihitung.",
        ["Parameterisasi linear sebagai pilihan pertama", "Kesederhanaan turunan parameter", "Contoh dua kandidat lintasan"],
        "Lintasan paling ringan memiliki parameterisasi sederhana dengan turunan yang mudah dihitung. Ruas lurus dengan parameter "
        "linear biasanya menjadi pilihan pertama.",
        "Pertama susun kandidat lintasannya, lalu bandingkan turunan parameternya, kemudian pilih yang paling sederhana, misalnya dua "
        "kandidat lintasan.",
        "Contoh: dari (0, 0) ke (1, 1) ruas lurus memberi turunan tetap ⟨1, 1⟩ sehingga lebih ringan daripada parabola. Latihan: "
        "pilih lintasan untuk soal pada medan ⟨x, y⟩.",
        "Pembahasan tidak membahas pemilihan lintasan yang mengubah nilai integral; lintasan pengganti hanya dipakai bila sah.",
        "Subbab ini memakai penilaian Bab 3 dan parameterisasi Buku 21 Bab 1.",
        "Memilih lintasan lengkung hanya karena tampak lebih pendek di sketsa.",
        S1,
    ),
    s(
        "Syarat sahnya penggantian lintasan",
        "Pembaca mampu memeriksa syarat, lalu menolak penggantian yang tidak sah.",
        ["Penggantian hanya sah pada medan bebas lintasan", "Ujung yang tetap", "Contoh medan pegas"],
        "Penggantian lintasan hanya mengubah bentuk hitung bila medannya bebas lintasan. Pada medan nonkonservatif, penggantian itu "
        "mengubah hasil sehingga tidak sah.",
        "Pertama periksa sifat medannya, lalu pastikan ujungnya tetap, kemudian putuskan penggantiannya, misalnya medan pegas.",
        "Contoh: medan pegas ⟨−k x, 0⟩ bebas lintasan sehingga ruas lurus dapat menggantikan lintasan berliku. Latihan: periksa "
        "penggantian pada medan ⟨−y, x⟩.",
        "Pembahasan tidak membahas bukti bebas lintasan; syaratnya dipakai dari Buku 25 Bab 2.",
        "Subbab ini memakai Subbab A dan bebas lintasan Bab 5.",
        "Mengganti lintasan pada medan nonkonservatif sehingga hasilnya berubah.",
        S2,
    ),
    s(
        "Penggantian lintasan bersegmen menjadi satu ruas",
        "Pembaca mampu menyederhanakan lintasan, lalu menghitung kerja dengan satu integral.",
        ["Penggabungan segmen pada medan tetap", "Satu integral menggantikan beberapa segmen", "Contoh lintasan huruf L"],
        "Pada medan tetap atau medan bebas lintasan, lintasan bersegmen dapat diganti satu ruas lurus. Cara itu memangkas "
        "perhitungan menjadi satu integral.",
        "Pertama pastikan medannya bebas lintasan, lalu tentukan ruas lurus ujung ke ujung, kemudian hitung satu integral itu, "
        "misalnya lintasan huruf L.",
        "Contoh: medan tetap ⟨2, 3⟩ pada lintasan huruf L dari (0, 0) ke (1, 2) cukup dihitung dengan ruas lurus dan memberi 8. "
        "Latihan: hitung medan ⟨1, 4⟩ pada lintasan bersegmen dari (0, 0) ke (2, 1).",
        "Pembahasan tidak membahas lintasan yang tidak dapat digabung karena memotong singularitas.",
        "Subbab ini memakai Subbab B dan medan tetap Bab 4.",
        "Menggabungkan segmen pada medan nonkonservatif sehingga hasilnya terlalu kecil.",
        S3,
    ),
    s(
        "Pemilihan parameter pada lingkaran",
        "Pembaca mampu memilih parameter lingkaran, lalu menghitung integral tanpa kekeliruan arah.",
        ["Parameter sudut berlawanan jarum jam", "Turunan parameter yang sederhana", "Contoh lingkaran berjari-jari 2"],
        "Lingkaran paling mudah diparameterisasi dengan sudut yang bertambah berlawanan jarum jam. Pemilihan itu membuat turunan "
        "parameternya sederhana dan arahnya sesuai baku.",
        "Pertama pilih parameter sudutnya, lalu tuliskan turunannya, kemudian hitung integralnya, misalnya lingkaran berjari-jari 2.",
        "Contoh: lingkaran berjari-jari 2 dengan parameter sudut memberi sirkulasi 8π pada medan ⟨−y, x⟩. Latihan: hitung pada "
        "lingkaran berjari-jari 1,5.",
        "Pembahasan tidak membahas parameterisasi lingkaran yang tidak berpusat di asal; bentuk itu dipakai pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 8.",
        "Memakai parameter sudut yang menurun, sehingga tanda hasilnya terbalik.",
        S1,
    ),
    s(
        "Kasus batas: lintasan sederhana yang melewati singularitas",
        "Pembaca mampu memeriksa lintasan sederhana, lalu menolaknya bila melewati singularitas.",
        ["Kesederhanaan yang menutupi masalah", "Pemeriksaan titik singular", "Contoh ruas lurus melalui titik asal"],
        "Lintasan paling sederhana belum tentu sah bila melewati titik singular medan. Pemeriksaan singularitas harus dijalankan "
        "sebelum lintasan dipakai.",
        "Pertama tandai singularitasnya, lalu periksa lintasan sederhananya, kemudian pilih lintasan lain bila perlu, misalnya ruas "
        "lurus melalui titik asal.",
        "Contoh: ruas lurus dari (−1, 0) ke (1, 0) melewati titik asal sehingga tidak dapat dipakai pada medan kebalikan jarak. "
        "Latihan: pilih lintasan pengganti yang menghindari titik asal.",
        "Pembahasan tidak membahas lintasan pengganti yang rumit; contoh memakai busur setengah lingkaran.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian pemilihan lintasan.",
        "Memilih lintasan terpendek tanpa memeriksa singularitas medan.",
        S2,
    ),
)

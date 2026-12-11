# -*- coding: utf-8 -*-
"""bab28_c04.py — Bab 4 Buku 28: Volume Sederhana."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 volume sederhana."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 contoh struktur."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Simple Volumes*."

BAB = bab(
    "Penggunaan untuk Volume Sederhana",
    "Bab ini menjalankan teorema pada kubus, bola, dan tabung sebagai latihan struktural awal.",
    "Tanpa volume dengan batas miring; bentuk itu dibahas pada Bab 9.",
    s(
        "Kubus satuan dengan medan seragam",
        "Pembaca mampu menghitung kedua sisi, lalu memeriksa kesesuaiannya.",
        ["Enam sisi dengan normal tetap", "Divergensi medan seragam nol", "Contoh F = ⟨2, 1, 3⟩"],
        "Kubus memiliki enam sisi dengan normal tetap sehingga fluksnya mudah dihitung per sisi. Medan seragam memberi jumlah fluks nol "
        "karena sisi berhadapan saling meniadakan.",
        "Pertama hitung fluks tiap sisi, lalu jumlahkan, kemudian bandingkan dengan integral divergensinya, misalnya "
        "F = ⟨2, 1, 3⟩.",
        "Contoh: medan ⟨2, 1, 3⟩ pada kubus satuan memberi fluks 0 karena divergensinya nol. Latihan: hitung medan ⟨0, 0, 5⟩ pada kubus "
        "yang sama.",
        "Pembahasan tidak membahas kubus dengan sisi miring; contoh memakai kubus sejajar sumbu.",
        "Subbab ini memakai Subbab C Bab 2 dan medan seragam Buku 22 Bab 6.",
        "Menjumlahkan besar fluks tiap sisi sehingga hasilnya berlebih.",
        S1,
    ),
    s(
        "Bola dengan medan radial",
        "Pembaca mampu menghitung kedua sisi, lalu menjelaskan hasilnya.",
        ["Normal sejajar posisi pada bola", "Divergensi medan radial", "Contoh F = ⟨x, y, z⟩"],
        "Pada bola berpusat di titik asal, normalnya sejajar vektor posisi sehingga hasil kali titiknya sederhana. Medan radial "
        "berpangkat satu memberi divergensi tetap.",
        "Pertama hitung divergensinya, lalu kalikan dengan volume bolanya, kemudian bandingkan dengan fluksnya, misalnya "
        "F = ⟨x, y, z⟩.",
        "Contoh: medan ⟨x, y, z⟩ pada bola berjari-jari 1 memberi 4π dari kedua sisi. Latihan: hitung pada bola berjari-jari 3.",
        "Pembahasan tidak membahas bola yang tidak berpusat di titik asal; bentuknya dipakai pada latihan.",
        "Subbab ini memakai Subbab A dan koordinat bola Buku 20 Bab 4.",
        "Mengalikan divergensi dengan luas bola alih-alih volumenya.",
        S2,
    ),
    s(
        "Tabung tertutup dengan medan searah sumbu",
        "Pembaca mampu menghitung fluks, lalu memisahkan sisi lengkung dan penutupnya.",
        ["Sisi lengkung dan dua penutup", "Normal tiap bagian", "Contoh F = ⟨0, 0, z⟩"],
        "Tabung tertutup memiliki tiga bagian permukaan: sisi lengkung dan dua penutup datar. Medan searah sumbu hanya memberi fluks "
        "pada kedua penutupnya.",
        "Pertama tentukan normal tiap bagian, lalu hitung fluksnya, kemudian jumlahkan hasilnya, misalnya F = ⟨0, 0, z⟩.",
        "Contoh: medan ⟨0, 0, z⟩ pada tabung berjari-jari 1 dan tinggi 2 memberi fluks 2π. Latihan: hitung medan ⟨0, 0, 3⟩ pada tabung "
        "yang sama.",
        "Pembahasan tidak membahas tabung yang sumbunya tidak sejajar sumbu z; bentuk itu dipakai pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab B serta fluks permukaan Buku 21 Bab 8.",
        "Menghitung fluks sisi lengkung meski medannya tegak lurus normalnya.",
        S3,
    ),
    s(
        "Pemeriksaan struktural hasil volume sederhana",
        "Pembaca mampu memeriksa hasil, lalu memakai dua jalur sebagai pembanding.",
        ["Perbandingan dua sisi teorema", "Pemeriksaan satuan", "Contoh tiga bangun"],
        "Hasil pada volume sederhana diperiksa dengan menghitung kedua sisi teorema dan memeriksa satuannya. Pemeriksaan itu memastikan "
        "pemahaman strukturnya benar.",
        "Pertama hitung sisi permukaannya, lalu sisi volumenya, kemudian bandingkan hasilnya, misalnya tiga bangun berbeda.",
        "Contoh: kubus, bola, dan tabung memberi hasil yang cocok pada kedua sisi untuk medan yang sesuai. Latihan: periksa hasil 8π "
        "pada tabung berjari-jari 2.",
        "Pembahasan tidak membahas pemeriksaan numerik terperinci; perbandingan memakai bentuk tertutup.",
        "Subbab ini memakai Subbab A sampai C dan verifikasi Buku 27 Bab 16.",
        "Membandingkan dua hasil yang satuannya berbeda.",
        S1,
    ),
    s(
        "Kasus batas: volume sederhana dengan medan bersingularitas",
        "Pembaca mampu memeriksa singularitas, lalu membatasi kesimpulannya.",
        ["Singularitas di dalam bola", "Fluks yang tidak sesuai divergensi", "Contoh medan kebalikan jarak"],
        "Medan bersingularitas di dalam volume sederhana tidak memenuhi syarat teorema sehingga kedua sisinya tidak sama. Kesimpulan "
        "harus dibatasi pada volume yang tidak memuat singularitas.",
        "Pertama tandai singularitasnya, lalu periksa volumenya, kemudian bandingkan kedua sisi, misalnya medan kebalikan jarak.",
        "Contoh: medan r/r³ berdivergensi nol namun fluksnya 4π pada bola pengeliling. Latihan: periksa bola yang tidak memuat titik "
        "asal.",
        "Pembahasan tidak membahas penanganan sumber titik secara rinci; bentuknya dipakai sebagai kasus batas.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian volume sederhana.",
        "Menyimpulkan kedua sisi sama pada volume yang memuat singularitas.",
        S2,
    ),
    s(
        "Prisma segitiga dengan medan linear",
        "Pembaca mampu menghitung fluks, lalu memakai volume prismanya.",
        ["Lima sisi prisma", "Divergensi medan linear", "Contoh prisma dengan tinggi dua"],
        "Prisma segitiga memiliki lima sisi dengan normal tetap sehingga fluksnya mudah dihitung per sisi. Hasilnya diperiksa dengan "
        "integral volume divergensinya.",
        "Pertama daftar sisinya, lalu hitung fluks tiap sisi, kemudian periksa dengan volumenya, misalnya prisma dengan tinggi dua.",
        "Contoh: medan ⟨x, y, z⟩ pada prisma dengan luas alas 1 dan tinggi 2 memberi fluks 6. Latihan: hitung medan ⟨2x, 2y, 2z⟩ pada "
        "prisma yang sama.",
        "Pembahasan tidak membahas prisma dengan alas tak beraturan; contoh memakai alas segitiga siku-siku.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab A Bab 11.",
        "Melewati sisi alas sehingga hasilnya terlalu kecil.",
        S3,
    ),
)

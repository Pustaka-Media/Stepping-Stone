# -*- coding: utf-8 -*-
"""bab23_c16.py — Bab 16 Buku 23: Latihan Terpadu Divergensi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 latihan divergensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 latihan."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Divergence*."

BAB = bab(
    "Latihan Terpadu Divergensi",
    "Bab ini menggabungkan beragam bentuk medan dalam satu rangkaian latihan divergensi.",
    "Tanpa divergensi pada koordinat lengkung selain bentuk kutub pengantar.",
    s(
        "Latihan pada medan polinomial",
        "Pembaca mampu menghitung divergensi medan polinomial, lalu memeriksanya pada satu titik.",
        ["Komponen berpangkat bulat", "Pemeriksaan pada satu titik", "Contoh F = ⟨x² y, y² z, z² x⟩"],
        "Medan polinomial memberi divergensi yang juga polinomial sehingga mudah diperiksa pada satu titik. Pemeriksaan itu "
        "menangkap kekeliruan turunan dengan cepat.",
        "Pertama turunkan tiap komponen terhadap peubahnya, lalu jumlahkan, kemudian evaluasi pada satu titik, misalnya "
        "F = ⟨x² y, y² z, z² x⟩.",
        "Contoh: F = ⟨x² y, y² z, z² x⟩ berdivergensi 2x y + 2y z + 2z x yang bernilai 6 di (1, 1, 1). Latihan: hitung nilainya di "
        "(2, 0, 1).",
        "Pembahasan tidak membahas medan dengan komponen trigonometri; latihan memakai polinomial.",
        "Subbab ini memakai divergensi Bab 2 dan turunan komponen Bab 1.",
        "Menjumlahkan turunan tanpa mengevaluasi titiknya, sehingga pemeriksaannya tidak berjalan.",
        S1,
    ),
    s(
        "Latihan pada medan dengan pangkat negatif",
        "Pembaca mampu menghitung divergensi medan berpangkat negatif, lalu menentukan daerah asalnya.",
        ["Komponen berbentuk 1/x", "Daerah asal yang berlubang", "Contoh F = ⟨1/x, 1/y, 0⟩"],
        "Medan berpangkat negatif memiliki divergensi yang juga berpangkat negatif. Daerah asalnya harus dikecualikan dari titik "
        "tempat penyebutnya nol.",
        "Pertama tentukan daerah asalnya, lalu turunkan komponennya, kemudian sederhanakan hasilnya, misalnya "
        "F = ⟨1/x, 1/y, 0⟩.",
        "Contoh: F = ⟨1/x, 1/y, 0⟩ berdivergensi −1/x² − 1/y² pada daerah x, y bukan nol. Latihan: hitung divergensi "
        "F = ⟨1/x², 0, 0⟩.",
        "Pembahasan tidak membahas titik singular secara mendalam; titik itu hanya dikecualikan.",
        "Subbab ini memakai Subbab A dan aturan pangkat Buku 04 Bab 4.",
        "Menghitung divergensi pada titik singular, sehingga hasilnya tidak bermakna.",
        S2,
    ),
    s(
        "Latihan pada medan khas dan pembandingan pola",
        "Pembaca mampu membandingkan pola medan, lalu menebak divergensinya sebelum menghitung.",
        ["Pola seragam, radial, sirkular", "Penebakan sebelum hitung", "Contoh tiga medan berbeda"],
        "Latihan ini meminta penebakan divergensi berdasarkan pola sebelum menghitung. Tebakan yang tepat mempercepat pemeriksaan "
        "hasil.",
        "Pertama kenali polanya, lalu tebak divergensinya, kemudian hitung untuk memastikan, misalnya tiga medan berbeda.",
        "Contoh: medan seragam ⟨3, −2, 1⟩ berdivergensi 0, radial ⟨x, y, z⟩ bernilai 3, dan sirkular ⟨−y, x, 0⟩ bernilai 0. "
        "Latihan: tebak divergensi medan ⟨4x, 4y, 0⟩.",
        "Pembahasan tidak membahas pola gabungan; bentuk itu diperiksa pada Subbab E.",
        "Subbab ini memakai Subbab B dan D Bab 4.",
        "Memakai hasil pola radial pada medan yang komponennya tidak sebanding jarak.",
        S3,
    ),
    s(
        "Latihan dengan aturan hasil kali",
        "Pembaca mampu memakai aturan hasil kali, lalu memeriksa hasilnya dengan perhitungan langsung.",
        ["div(fF) = f div F + ∇f · F", "Pemeriksaan dengan perhitungan langsung", "Contoh f = x², F = ⟨x, y, 0⟩"],
        "Aturan hasil kali mempercepat perhitungan divergensi medan berskala. Pemeriksaan dengan perhitungan langsung memastikan "
        "aturan itu dipakai dengan benar.",
        "Pertama terapkan aturannya, lalu hitung langsung sebagai pembanding, kemudian bandingkan hasilnya, misalnya f = x² dan "
        "F = ⟨x, y, 0⟩.",
        "Contoh: untuk f = x² dan F = ⟨x, y, 0⟩ aturan memberi x²·2 + 2x·x = 4x², sama dengan hitungan langsung. Latihan: kerjakan "
        "untuk f = y dan F = ⟨0, y, 0⟩.",
        "Pembahasan tidak membahas aturan untuk hasil kali dua medan; bentuk itu di luar latihan.",
        "Subbab ini memakai Subbab B Bab 5 dan Subbab A.",
        "Menghilangkan suku gradien, sehingga hasilnya hanya setengah dari nilai sebenarnya.",
        S1,
    ),
    s(
        "Latihan menentukan medan dari divergensi",
        "Pembaca mampu menyusun medan dengan divergensi tertentu, lalu memeriksanya.",
        ["Penyusunan medan sederhana", "Pemeriksaan dengan divergensi", "Contoh divergensi tetap 3"],
        "Latihan ini meminta penyusunan medan yang divergensinya diketahui. Medan hasil susunan diperiksa dengan menghitung "
        "divergensinya kembali.",
        "Pertama pilih bentuk komponennya, lalu sesuaikan agar divergensinya sesuai, kemudian periksa hasilnya, misalnya "
        "divergensi tetap 3.",
        "Contoh: medan ⟨x, y, z⟩ memiliki divergensi 3 sehingga cocok untuk permintaan itu. Latihan: susun medan berdivergensi "
        "tetap 5.",
        "Pembahasan tidak membahas ketunggalan medan; banyak medan dapat memiliki divergensi yang sama.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan divergensi.",
        "Menganggap medan dengan divergensi tertentu hanya ada satu, sehingga jawaban lain ditolak.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab28_c06.py — Bab 6 Buku 28: Memilih Permukaan Tertutup yang Efisien."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 penutup tambahan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 permukaan penutup."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Adding a Cap*."

BAB = bab(
    "Memilih Permukaan Tertutup yang Efisien",
    "Bab ini melatih menyusun permukaan penutup tambahan agar perhitungan paling hemat.",
    "Tanpa penutup yang berpotongan dengan permukaan asal; penutup dipilih yang hanya berimpit pada batasnya.",
    s(
        "Menutup permukaan terbuka dengan penutup datar",
        "Pembaca mampu menyusun penutup, lalu menghitung fluksnya terpisah.",
        ["Penutup datar sebagai pelengkap", "Fluks penutup dihitung sendiri", "Contoh setengah bola"],
        "Permukaan terbuka ditutup dengan penutup datar sehingga terbentuk volume tertutup. Fluks penutup dihitung terpisah lalu "
        "dikurangkan dari hasil teorema.",
        "Pertama susun penutupnya, lalu hitung fluksnya, kemudian kurangkan dari hasil volume, misalnya setengah bola.",
        "Contoh: setengah bola berjari-jari 1 yang dibuka pada alasnya ditutup dengan cakram satuan berfluks 0 untuk medan radial. "
        "Latihan: hitung fluks penutup untuk medan ⟨0, 0, 1⟩.",
        "Pembahasan tidak membahas penutup lengkung sebagai pelengkap; contoh memakai penutup datar.",
        "Subbab ini memakai Subbab E Bab 1 dan Subbab A Bab 3.",
        "Lupa mengurangkan fluks penutup sehingga hasilnya terlalu besar.",
        S1,
    ),
    s(
        "Memilih penutup paling sederhana",
        "Pembaca mampu membandingkan kandidat, lalu memilih yang paling ringan.",
        ["Penutup datar lebih ringan", "Normal tetap sebagai keunggulan", "Contoh dua kandidat"],
        "Penutup datar dengan normal tetap memberi fluks yang mudah dihitung sehingga biasanya paling ringan. Penutup lengkung dipilih "
        "hanya bila bentuk permukaan asalnya memaksa.",
        "Pertama susun kandidat penutupnya, lalu bandingkan normalnya, kemudian pilih yang paling sederhana, misalnya dua kandidat.",
        "Contoh: cakram datar lebih ringan daripada tutup setengah bola untuk batas lingkaran yang sama. Latihan: pilih penutup untuk "
        "tabung yang dibuka pada sisi lengkungnya.",
        "Pembahasan tidak membahas penutup yang tidak berimpit pada batas; bentuk itu tidak sah.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 5.",
        "Memilih penutup lengkung padahal penutup datar tersedia.",
        S2,
    ),
    s(
        "Pengaruh penutup pada hasil akhir",
        "Pembaca mampu menjelaskan pengaruh, lalu menghitung fluks permukaan asal.",
        ["Fluks asal sebagai selisih", "Tanda penutup yang harus dibalik", "Contoh tabung terbuka"],
        "Fluks permukaan asal diperoleh dengan mengurangkan fluks penutup dari fluks volume tertutup. Tanda penutup dibalik karena arah "
        "normalnya berlawanan dengan normal keluar volume.",
        "Pertama hitung fluks volume tertutupnya, lalu fluks penutupnya, kemudian kurangkan, misalnya tabung terbuka.",
        "Contoh: tabung terbuka pada sisi lengkung dengan medan searah sumbu memberi fluks volume dikurangi fluks dua penutupnya. "
        "Latihan: hitung untuk medan ⟨0, 0, 2⟩.",
        "Pembahasan tidak membahas penutup dengan beberapa bagian; contoh memakai satu atau dua bagian.",
        "Subbab ini memakai Subbab A dan Subbab B serta Subbab B Bab 3.",
        "Menjumlahkan fluks penutup tanpa membalik tandanya.",
        S3,
    ),
    s(
        "Penutup pada permukaan yang memotong sumbu",
        "Pembaca mampu memilih penutup, lalu menghindari singularitas medan.",
        ["Permukaan yang memotong sumbu singular", "Penutup yang menghindari sumbu", "Contoh kerucut terbuka"],
        "Permukaan yang memotong sumbu singular medan memerlukan penutup yang menghindari sumbu itu. Penutup semacam itu menjaga agar "
        "medan tetap halus di dalam volume.",
        "Pertama tandai sumbu singularnya, lalu pilih penutup yang menghindarinya, kemudian hitung, misalnya kerucut terbuka.",
        "Contoh: kerucut yang dibuka pada puncaknya ditutup dengan cakram kecil di luar titik puncak. Latihan: pilih penutup untuk "
        "permukaan silinder yang memuat sumbu z.",
        "Pembahasan tidak membahas penanganan sumber titik secara rinci; bentuknya ada pada Bab 2.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 2.",
        "Memilih penutup yang memuat titik singular medan.",
        S1,
    ),
    s(
        "Kasus batas: penutup yang menambah bagian tidak perlu",
        "Pembaca mampu memilih penutup minimal, lalu menjelaskan akibat penutup berlebih.",
        ["Penutup berlebih yang merumitkan", "Pemilihan penutup minimal", "Contoh permukaan bersegmen"],
        "Penutup yang terdiri atas banyak bagian menambah pekerjaan tanpa keuntungan. Penutup minimal dipilih agar perhitungan tetap "
        "ringkas.",
        "Pertama periksa batas permukaan asalnya, lalu pilih penutup minimal, kemudian hitung, misalnya permukaan bersegmen.",
        "Contoh: permukaan bersegmen dengan satu lubang cukup ditutup satu bidang datar. Latihan: pilih penutup minimal untuk kubus "
        "tanpa dua sisi.",
        "Pembahasan tidak membahas penutup minimal secara formal; pilihan didasarkan bentuk batasnya.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian penutup.",
        "Menambahkan penutup pada bagian yang tidak berlubang.",
        S2,
    ),
)

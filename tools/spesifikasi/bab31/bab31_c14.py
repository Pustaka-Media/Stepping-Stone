# -*- coding: utf-8 -*-
"""bab31_c14.py — Bab 14 Buku 31: Peta Keputusan: Uji, Operasi, atau Pergeseran Indeks."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8–11.9 strategi pada deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, urutan pengerjaan soal deret pangkat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 ringkasan pengerjaan deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh pemilihan langkah pembuka."

BAB = bab(
    "Peta Keputusan: Uji, Operasi, atau Pergeseran Indeks",
    "Bab ini menyusun peta keputusan untuk soal deret pangkat: kapan memakai uji, kapan memakai operasi, dan kapan "
    "memerlukan pergeseran indeks lebih dahulu.",
    "Peta ini bersifat praktis dan tidak menambah teorema. Setiap cabang merujuk pada bab tempat langkah itu dibangun.",
    s(
        "Membaca pertanyaan lebih dahulu",
        "Pembaca mampu menentukan jenis pertanyaan sebelum memilih langkah pengerjaan.",
        ["Pertanyaan radius", "Pertanyaan fungsi", "Pertanyaan operasi"],
        "Soal deret pangkat dapat menanyakan radius dan interval, fungsi asal dari deret, atau hasil suatu operasi. "
        "Jenis pertanyaan menentukan langkah pembuka yang paling hemat.",
        "Baca pertanyaannya, klasifikasikan jenisnya, lalu pilih langkah pembuka yang sesuai.",
        "Contoh: pertanyaan interval dimulai dari radius, sedangkan pertanyaan fungsi dimulai dari pengenalan deret geometri. "
        "Latihan: klasifikasikan lima soal pilihan sendiri.",
        "Pembahasan tidak memaksa satu urutan untuk soal gabungan; klasifikasi jenis soal menjadi acuan.",
        "Subbab ini melanjutkan seluruh bab sebelumnya dan menjadi kerangka peta pada Subbab B.",
        "Memulai perhitungan sebelum memahami apa yang ditanyakan.",
        S2,
    ),
    s(
        "Cabang uji: radius dan interval",
        "Pembaca mampu memilih uji yang tepat untuk pertanyaan radius.",
        ["Uji rasio untuk faktorial", "Uji akar untuk pangkat k", "Pemeriksaan ujung"],
        "Pertanyaan radius diselesaikan dengan uji rasio atau uji akar pada koefisien, lalu dilanjutkan pemeriksaan titik "
        "ujung. Pemilihan uji bergantung bentuk koefisiennya.",
        "Kenali bentuk koefisiennya, pilih uji, hitung radius, lalu periksa kedua titik ujungnya.",
        "Contoh: koefisien 1/k! memakai uji rasio, sedangkan koefisien (1/2)^k memakai uji akar. Latihan: pilih uji untuk "
        "koefisien (k/(k+1))^k.",
        "Pembahasan tidak menuntut pemakaian kedua uji; satu uji yang sesuai dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan merangkum Bab 2 serta Bab 3.",
        "Memilih uji akar pada koefisien berfaktorial sehingga perhitungannya berbelit.",
        S1,
    ),
    s(
        "Cabang operasi: membentuk deret baru",
        "Pembaca mampu memilih operasi yang sesuai untuk membentuk deret fungsi baru.",
        ["Substitusi", "Turunan dan integrasi", "Perkalian deret"],
        "Pembentukan deret fungsi baru dimulai dari deret geometri, lalu dilanjutkan dengan operasi yang sesuai bentuk "
        "fungsi yang dituju.",
        "Kenali bentuk fungsinya, pilih operasi, jalankan, lalu periksa hasilnya dengan ketunggalan koefisien.",
        "Contoh: penyebut berpangkat dua memakai turunan, logaritma memakai integrasi. Latihan: pilih operasi untuk "
        "memperoleh deret x/(1 − x²).",
        "Pembahasan tidak memakai operasi gabungan lebih dari dua langkah dalam satu soal.",
        "Subbab ini melanjutkan Subbab A dan merangkum Bab 4 sampai Bab 8.",
        "Memilih turunan untuk fungsi yang lebih mudah diperoleh lewat substitusi.",
        S4,
    ),
    s(
        "Cabang pergeseran indeks",
        "Pembaca mampu mengenali soal yang memerlukan pergeseran indeks sebagai langkah pembuka.",
        ["Indeks tidak sejajar", "Penyesuaian pangkat", "Pemeriksaan suku"],
        "Soal yang memuat dua deret dengan indeks berbeda atau yang menuntut penulisan ulang hasil turunan memerlukan "
        "pergeseran indeks lebih dahulu.",
        "Periksa indeks kedua deret, geser bila perlu, sejajarkan pangkatnya, lalu lanjutkan operasi yang dimaksud.",
        "Contoh: penjumlahan deret dengan indeks mulai 0 dan 1 memerlukan pergeseran. Latihan: sejajarkan indeks pada "
        "penjumlahan ∑ x^k dan ∑ dari k=2 x^k.",
        "Pembahasan tidak memakai pergeseran yang mengubah pusat; hanya indeks yang bergeser.",
        "Subbab ini melanjutkan Subbab A dan merangkum Bab 4 Subbab B.",
        "Melewati pergeseran indeks lalu menjumlahkan suku yang tidak sejajar.",
        S3,
    ),
    s(
        "Menggabungkan cabang pada soal gabungan",
        "Pembaca mampu menjalankan dua cabang secara berurutan pada satu soal.",
        ["Urutan cabang", "Pencatatan langkah", "Kesimpulan"],
        "Soal gabungan menuntut lebih dari satu cabang, misalnya pergeseran indeks lalu integrasi. Urutan langkah harus "
        "dicatat agar hasilnya dapat diperiksa.",
        "Tentukan cabang pertama, catat hasilnya, lanjutkan ke cabang kedua, lalu tutup dengan kesimpulan lengkap.",
        "Contoh: deret untuk ln(1 + x) diperoleh lewat substitusi lalu integrasi. Latihan: bentuk deret untuk "
        "x²/(1 − x) dengan dua cabang.",
        "Pembahasan tidak membatasi jumlah cabang selama setiap langkah sah dan dicatat.",
        "Subbab ini menutup Bab 14 dan menyambung ke tinjauan terpadu Bab 15.",
        "Melompat ke cabang kedua tanpa mencatat hasil cabang pertama.",
        S2,
    ),
)

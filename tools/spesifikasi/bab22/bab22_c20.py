# -*- coding: utf-8 -*-
"""bab22_c20.py — Bab 20 Buku 22: Studi Kasus Medan dari Konteks Fisika."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 studi kasus medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Case Study in Field Modeling*."

BAB = bab(
    "Studi Kasus: Membaca dan Menyusun Medan dari Konteks Fisika",
    "Bab ini menuntun penyusunan medan dari data situasi fisik beserta verifikasi dimensinya. Spesifikasi kasus: satu medan gaya "
    "terdefinisi beserta lintasan, titik tegak lurus, dan hasil akhir yang diserahkan.",
    "Kasus dibatasi pada medan gaya dua dimensi dengan komponen polinomial; kerja pada lintasan hanya ditaksir, bukan "
    "diintegralkan.",
    s(
        "Membaca data kasus",
        "Pembaca mampu membaca data kasus, lalu menuliskan besaran yang diketahui dan yang dicari.",
        ["Data titik, gaya, dan lintasan", "Pemisahan besaran diketahui dan dicari", "Contoh gaya pegas dua dimensi"],
        "Data kasus memuat titik pengamatan, vektor gaya pada titik itu, dan lintasan yang ditempuh benda. Kedua kelompok besaran "
        "itu dipisahkan sebelum penyusunan medan.",
        "Pertama catat titik dan gayanya, lalu catat lintasannya, kemudian tandai besaran yang dicari, misalnya gaya pegas dua "
        "dimensi.",
        "Contoh: kasus memuat gaya ⟨−4, 0⟩ pada titik (2, 0) dan gaya ⟨0, 0⟩ pada titik asal dengan lintasan sepanjang sumbu x. "
        "Latihan: catat besaran yang perlu dicari pada kasus itu.",
        "Pembahasan tidak membahas gerak benda setelah gaya bekerja; kasus dibatasi pada medannya.",
        "Subbab ini memakai medan gaya Bab 6 dan garis lurus Bab 4.",
        "Mencampur titik pengamatan dengan vektor gaya, sehingga data kasus tidak terbaca.",
        S1,
    ),
    s(
        "Menyusun model medan gaya",
        "Pembaca mampu menyusun model medan, lalu memeriksanya pada titik data yang diberikan.",
        ["Pencocokan komponen dengan data", "Pemilihan bentuk paling sederhana", "Contoh model pegas F = ⟨−k x, 0⟩"],
        "Model medan disusun dengan mencocokkan komponennya pada titik data. Bentuk paling sederhana yang cocok pada seluruh data "
        "dipilih sebagai model.",
        "Pertama tebak bentuk komponennya, lalu cocokkan dengan data, kemudian sederhanakan modelnya, misalnya model pegas "
        "F = ⟨−k x, 0⟩.",
        "Contoh: data gaya ⟨−4, 0⟩ pada x = 2 memberi k = 2 sehingga modelnya F = ⟨−2x, 0⟩. Latihan: tentukan k bila gaya pada "
        "x = 3 adalah −9.",
        "Pembahasan tidak membahas pencocokan dengan lebih dari tiga parameter; model dibatasi satu parameter.",
        "Subbab ini memakai Subbab A dan medan radial Bab 13.",
        "Memilih model berparameter banyak sehingga data tidak cukup untuk menentukannya.",
        S2,
    ),
    s(
        "Menentukan titik tegak lurus gaya dan lintasan",
        "Pembaca mampu menentukan titik tegak lurus, lalu menafsirkan kerjanya.",
        ["Syarat hasil kali titik nol", "Titik tempat kerja gaya lenyap", "Contoh gaya pegas pada sumbu y"],
        "Gaya tegak lurus lintasan pada titik tempat hasil kali titiknya dengan arah lintasan bernilai nol. Di titik itu gaya tidak "
        "melakukan kerja.",
        "Pertama tentukan arah lintasannya, lalu hitung hasil kali titiknya dengan gaya, kemudian cari titik yang membuatnya nol, "
        "misalnya gaya pegas pada sumbu y.",
        "Contoh: gaya ⟨−2x, 0⟩ tegak lurus lintasan sepanjang sumbu y di setiap titiknya sehingga kerjanya nol. Latihan: cari titik "
        "tegak lurus gaya itu pada lintasan y = x.",
        "Pembahasan tidak membahas kerja pada lintasan lengkung; kasus dibatasi lintasan lurus.",
        "Subbab ini memakai uji tegak lurus Bab 2 dan model Subbab B.",
        "Menganggap gaya tegak lurus selalu berarti gaya nol, padahal hasil kali titiknya saja yang nol.",
        S3,
    ),
    s(
        "Verifikasi dimensi dan tanda model",
        "Pembaca mampu memverifikasi model, lalu menolak model yang satuannya tidak konsisten.",
        ["Satuan parameter model", "Tanda gaya pemulih", "Contoh satuan k pada model pegas"],
        "Verifikasi model memeriksa satuan parameter dan tanda gayanya. Gaya pemulih harus berlawanan arah perpindahan sehingga "
        "tandanya negatif.",
        "Pertama tentukan satuan parameternya, lalu periksa tanda gaya, kemudian bandingkan dengan data, misalnya satuan k pada "
        "model pegas.",
        "Contoh: model F = ⟨−2x, 0⟩ dengan x dalam meter memberi k = 2 newton per meter bersatuan N/m. Latihan: periksa satuan "
        "parameter pada model F = ⟨−3x², 0⟩.",
        "Pembahasan tidak membahas konversi satuan antarsistem; satuan mengikuti data kasus.",
        "Subbab ini memakai Subbab B dan verifikasi dimensi Bab 14.",
        "Membuang tanda negatif pada gaya pemulih, sehingga arahnya berbalik.",
        S1,
    ),
    s(
        "Laporan hasil kasus",
        "Pembaca mampu menyusun laporan kasus, lalu melengkapi kelima bagiannya.",
        ["Data, model, titik tegak lurus, verifikasi, kesimpulan", "Pemeriksaan pada setiap bagian", "Contoh laporan model pegas"],
        "Laporan kasus memuat data, model medan, titik tegak lurus, verifikasi dimensi, dan kesimpulan. Kelima bagian itu diperiksa "
        "sebelum laporan ditutup.",
        "Pertama tuliskan datanya, lalu modelnya, kemudian titik tegak lurusnya, verifikasinya, dan kesimpulannya, misalnya "
        "laporan model pegas.",
        "Contoh: laporan model pegas memuat data ⟨−4, 0⟩ pada x = 2, model ⟨−2x, 0⟩, titik tegak lurus pada sumbu y, dan "
        "verifikasi N/m. Latihan: susun laporan untuk model gaya berparameter tiga.",
        "Pembahasan tidak membahas format laporan teknis; susunannya dibatasi pada lima bagian itu.",
        "Subbab ini memakai Subbab A sampai D dan menutup studi kasus.",
        "Melaporkan model tanpa verifikasi satuan, sehingga parameter yang salah tetap lolos.",
        S2,
    ),
)

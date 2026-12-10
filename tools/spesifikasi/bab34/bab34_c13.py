# -*- coding: utf-8 -*-
"""bab34_c13.py — Bab 13 Buku 34: Latihan Menghitung Koefisien Fourier."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 soal latihan koefisien deret Fourier."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, latihan berjenjang perhitungan koefisien."
S3 = "MIT OpenCourseWare 18.03SC, *Problem Set: Fourier Series*, soal koefisien berbagai bentuk gelombang."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 latihan integral trigonometri untuk koefisien."

BAB = bab(
    "Latihan Menghitung Koefisien Fourier",
    "Bab ini melatih perhitungan koefisien secara berjenjang, dari fungsi linear dan kuadrat sampai gelombang berpotongan "
    "yang menuntut pemecahan integral menjadi dua bagian.",
    "Semua soal dikerjakan pada periode 2π kecuali dinyatakan lain. Penyelesaian dituntut menyertakan bentuk deret akhir, "
    "bukan hanya koefisien.",
    s(
        "Latihan fungsi linear",
        "Pembaca mampu menghitung koefisien deret untuk fungsi linear pada selang simetris.",
        ["Fungsi ganjil", "Integrasi bagian demi bagian", "Koefisien 2(−1)ⁿ⁺¹/n"],
        "Fungsi x pada −π sampai π adalah fungsi ganjil sehingga hanya koefisien sinusnya yang tidak nol. Integrasi bagian "
        "demi bagian memberi koefisien 2(−1)ⁿ⁺¹/n.",
        "Periksa paritas, integrasikan bagian demi bagian, tentukan koefisien untuk n umum, lalu tulis deretnya.",
        "Contoh: koefisien sinus pertama adalah 2 dan kedua adalah −1. Latihan: hitung koefisien sinus ketiga.",
        "Pembahasan tidak menuntut penulisan ulang dalam bentuk tertutup; bentuk deret dengan indeks dianggap cukup.",
        "Subbab ini melanjutkan rumus koefisien Bab 3 dalam bentuk latihan.",
        "Memakai tanda yang seragam untuk semua indeks sehingga deretnya tidak berselang-seling.",
        S2,
    ),
    s(
        "Latihan fungsi kuadrat",
        "Pembaca mampu menghitung koefisien deret untuk fungsi kuadrat pada selang simetris.",
        ["Fungsi genap", "Suku tetap 2π²/3", "Koefisien 4(−1)ⁿ/n²"],
        "Fungsi x² pada −π sampai π adalah fungsi genap sehingga hanya suku tetap dan koefisien kosinus yang tidak nol. "
        "Integrasi bagian demi bagian dua kali memberi koefisien 4(−1)ⁿ/n².",
        "Periksa paritas, hitung suku tetap, integrasikan dua kali untuk koefisien kosinus, lalu tulis deretnya.",
        "Contoh: koefisien kosinus pertama −4 dan kedua 1. Latihan: hitung koefisien kosinus ketiga.",
        "Pembahasan tidak membahas fungsi bernilai mutlak; fungsi kuadrat dipakai sebagai contoh genap.",
        "Subbab ini melanjutkan Subbab A dan menjadi latihan fungsi genap.",
        "Melewatkan integrasi kedua kali sehingga koefisiennya mengandung pangkat yang salah.",
        S1,
    ),
    s(
        "Latihan fungsi yang bernilai berbeda pada dua selang",
        "Pembaca mampu memecah integral untuk fungsi yang rumusnya berbeda pada dua bagian selang.",
        ["Pemecahan batas", "Dua integral", "Pemeriksaan suku tetap"],
        "Fungsi yang bernilai berbeda pada dua bagian selang ditangani dengan memecah integral pada titik batas itu. Setiap "
        "bagian diintegralkan dengan rumusnya sendiri, lalu hasilnya dijumlahkan.",
        "Pecah batas pada titik ganti rumus, integrasikan tiap bagian, jumlahkan, lalu periksa dengan nilai rata-rata.",
        "Contoh: fungsi bernilai 0 dan 1 pada dua bagian selang memberi suku tetap 1/2. Latihan: hitung koefisien kosinus "
        "pertamanya.",
        "Pembahasan tidak membahas fungsi dengan lebih dari dua ganti rumus; dua bagian dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan B serta menambah keterampilan memecah integral.",
        "Memakai satu rumus untuk seluruh selang sehingga bagian lain fungsi terabaikan.",
        S3,
    ),
    s(
        "Latihan gelombang persegi dan gigi gergaji",
        "Pembaca mampu menghitung koefisien dua gelombang baku dan membandingkan deretnya.",
        ["Koefisien ganjil", "Deret sinus", "Perbandingan bentuk"],
        "Gelombang persegi hanya memiliki harmonik ganjil dengan koefisien 4/(nπ), sedangkan gelombang gigi gergaji memiliki "
        "seluruh harmonik dengan koefisien yang menurun lebih lambat.",
        "Hitung koefisien kedua gelombang, bandingkan indeks yang muncul, lalu tulis kedua deretnya.",
        "Contoh: gelombang persegi memberi 4/(π) untuk n = 1 dan 4/(3π) untuk n = 3. Latihan: hitung koefisien gigi gergaji "
        "untuk n = 2.",
        "Pembahasan tidak membahas gelombang dengan puncak asimetris; dua gelombang baku itu dianggap cukup.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi latihan penggabungan.",
        "Memasukkan harmonik genap pada gelombang persegi sehingga deretnya keliru.",
        S2,
    ),
    s(
        "Latihan membaca hasil dan memeriksanya",
        "Pembaca mampu memeriksa hasil koefisien dengan paritas dan nilai di satu titik.",
        ["Pemeriksaan paritas", "Nilai di titik nol", "Kesesuaian tanda"],
        "Hasil koefisien diperiksa dengan paritas fungsi dan dengan nilai deret di satu titik yang mudah dihitung. Kesesuaian "
        "tanda pada beberapa suku pertama juga menjadi penanda hasil yang benar.",
        "Periksa paritas, hitung deret terpotong di satu titik, bandingkan dengan nilai fungsi, lalu periksa tandanya.",
        "Contoh: deret x dengan tiga suku di x = 1 memberi 0,8677 sedangkan nilai fungsinya 1. Latihan: periksa tanda "
        "koefisien keempat.",
        "Pembahasan tidak membahas batas penyimpangan yang boleh diterima; perbandingan besarnya selisih dipakai.",
        "Subbab ini menutup Bab 13 dan menyambung ke latihan konvergensi Bab 14.",
        "Memeriksa hasil pada titik loncatan sehingga nilai pembandingnya keliru.",
        S4,
    ),
)

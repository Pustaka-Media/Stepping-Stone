# -*- coding: utf-8 -*-
"""bab26_c12.py — Bab 12 Buku 26: Kesalahan Umum Penerapan Teorema Green."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 kekeliruan lazim."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 pemeriksaan hasil."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Common Errors with Green's Theorem*."

BAB = bab(
    "Kesalahan Umum Penerapan Teorema Green",
    "Bab ini menghimpun kesalahan orientasi, lupa syarat kontinuitas, dan tertukarnya bentuk P dx dan bentuk fluks.",
    "Tanpa daftar kesalahan pada teorema Stokes dan Gauss; daftar itu ada pada Buku 27 dan Buku 28.",
    s(
        "Orientasi batas yang terbalik",
        "Pembaca mampu mengenali gejala, lalu memperbaiki tanda hasilnya.",
        ["Gejala tanda yang berlawanan", "Pemeriksaan arah batas", "Contoh persegi dua arah"],
        "Orientasi terbalik membuat hasil teorema berbeda tanda dari hasil integral garis langsung. Gejala itu terlihat saat kedua "
        "sisi dibandingkan.",
        "Pertama hitung integral garisnya, lalu bandingkan dengan sisi gandanya, kemudian periksa arah batasnya, misalnya persegi dua "
        "arah.",
        "Contoh: batas persegi yang ditempuh searah jarum jam memberi hasil −2, bukan 2. Latihan: perbaiki hasil −6 pada medan putar "
        "tegar.",
        "Pembahasan tidak membahas orientasi pada wilayah berlubang; bentuknya ada pada Subbab E.",
        "Subbab ini memakai Subbab C Bab 2 dan orientasi Bab 8.",
        "Memakai arah searah jarum jam pada batas luar tanpa membalik tanda hasilnya.",
        S1,
    ),
    s(
        "Menukar bentuk sirkulasi dengan bentuk fluks",
        "Pembaca mampu membedakan keduanya, lalu memilih bentuk yang sesuai soal.",
        ["Perbedaan integrannya", "Gejala hasil nol yang mencurigakan", "Contoh medan radial dan putar"],
        "Bentuk sirkulasi memakai selisih turunan, sedangkan bentuk fluks memakai jumlahnya. Menukar keduanya memberi hasil yang "
        "berbeda peran, misalnya fluks nol pada medan putar tegar.",
        "Pertama kenali besaran yang diminta, lalu pilih bentuknya, kemudian periksa integrannya, misalnya medan radial dan putar.",
        "Contoh: medan ⟨−y, x⟩ memberi sirkulasi 2π namun fluks 0 sehingga bentuk yang dipakai harus sesuai soal. Latihan: pilih "
        "bentuk untuk medan ⟨x, y⟩.",
        "Pembahasan tidak membahas bentuk lain teorema; hanya dua bentuk standar yang dipakai.",
        "Subbab ini memakai Subbab A Bab 2 dan Subbab C Bab 7.",
        "Memakai bentuk sirkulasi untuk soal aliran keluar.",
        S2,
    ),
    s(
        "Lupa memeriksa kontinuitas medan",
        "Pembaca mampu memeriksa syarat, lalu menolak pemakaian teorema.",
        ["Medan bersingularitas di dalam wilayah", "Hasil teorema yang menyimpang", "Contoh medan 1/x"],
        "Medan dengan singularitas di dalam wilayah tidak memenuhi syarat teorema sehingga hasilnya tidak sah. Pemeriksaan "
        "kontinuitas harus dijalankan sebelum teorema dipakai.",
        "Pertama periksa singularitasnya, lalu tentukan wilayahnya, kemudian putuskan pemakaian teorema, misalnya medan 1/x.",
        "Contoh: medan ⟨1/x, 0⟩ pada persegi yang memuat x = 0 tidak memenuhi syarat teorema. Latihan: periksa medan ⟨0, 1/y⟩ pada "
        "persegi satuan.",
        "Pembahasan tidak membahas penanganan singularitas melalui lubang; bentuknya ada pada Bab 10.",
        "Subbab ini memakai Subbab A Bab 4 dan Subbab C Bab 10.",
        "Menerapkan teorema pada wilayah yang memuat titik singular medan.",
        S3,
    ),
    s(
        "Mengabaikan batas lubang",
        "Pembaca mampu menghitung batas lengkap, lalu memperbaiki hasilnya.",
        ["Batas lubang yang terlewat", "Selisih hasil dengan perhitungan langsung", "Contoh cincin"],
        "Wilayah berlubang menuntut perhitungan seluruh batasnya, bukan hanya batas luar. Batas yang terlewat membuat hasilnya terlalu "
        "besar.",
        "Pertama daftar seluruh batasnya, lalu hitung masing-masing, kemudian jumlahkan, misalnya cincin.",
        "Contoh: cincin berjari-jari luar 2 dan dalam 1 memberi sirkulasi 6π, bukan 8π. Latihan: hitung untuk jari-jari luar 3 dan "
        "dalam 1.",
        "Pembahasan tidak membahas wilayah dengan banyak lubang; contoh dibatasi satu lubang.",
        "Subbab ini memakai Subbab B Bab 10 dan Subbab A.",
        "Menghitung hanya batas luar pada wilayah berlubang.",
        S1,
    ),
    s(
        "Kasus batas: dua kekeliruan yang saling menutupi",
        "Pembaca mampu memeriksa kekeliruan berganda, lalu memakai perbandingan dua jalur.",
        ["Kesalahan tanda dan batas yang berpasangan", "Perbandingan dua jalur perhitungan", "Contoh wilayah bersegmen"],
        "Kesalahan orientasi dan kesalahan batas dapat saling menutupi sehingga hasilnya tampak benar. Perbandingan dua jalur "
        "perhitungan memunculkan keduanya.",
        "Pertama hitung kedua jalurnya, lalu bandingkan, kemudian periksa tanda dan batasnya, misalnya wilayah bersegmen.",
        "Contoh: hasil yang sama pada kedua jalur tetap perlu diperiksa bila integrannya nol di sebagian wilayah. Latihan: periksa "
        "hasil pada medan ⟨2x, 2y⟩ di wilayah bersegmen.",
        "Pembahasan tidak membahas pemeriksaan otomatis; perbandingan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian kesalahan umum.",
        "Menerima hasil yang cocok pada dua jalur tanpa memeriksa integrannya.",
        S2,
    ),
    s(
        "Menghitung integral lipat dengan batas terbalik",
        "Pembaca mampu menyusun batas, lalu memperbaiki urutan integrasinya.",
        ["Batas atas dan bawah tertukar", "Gejala hasil negatif pada luas", "Contoh wilayah tipe I"],
        "Batas integral lipat yang tertukar membalik tanda hasil, termasuk pada luas yang seharusnya positif. Penyusunan batas dari "
        "bawah ke atas perlu diperiksa sebelum integrasi.",
        "Pertama susun batasnya, lalu periksa urutannya, kemudian hitung ulang, misalnya wilayah tipe I.",
        "Contoh: wilayah di antara y = 0 dan y = 2x dengan batas tertukar memberi luas negatif. Latihan: perbaiki batas untuk wilayah "
        "di antara y = 1 dan y = 3.",
        "Pembahasan tidak membahas batas berbentuk fungsi implisit; contoh memakai fungsi eksplisit.",
        "Subbab ini memakai Subbab A Bab 4 dan integral lipat dua Buku 19 Bab 3.",
        "Menjumlahkan hasil integrasi dengan batas yang tidak berurutan.",
        S1,
    ),
)

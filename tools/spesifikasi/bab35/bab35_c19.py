# -*- coding: utf-8 -*-
"""bab35_c19.py — Bab 19 Buku 35: Studi Kasus: Memformulasikan dan Menyelesaikan Model Sederhana."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh tangki lengkap."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 studi kasus pendinginan."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 penyelesaian lengkap satu model."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, pola penyelesaian masalah terapan orde satu."

BAB = bab(
    "Studi Kasus: Memformulasikan dan Menyelesaikan Model Sederhana",
    "Bab ini menuntun satu penyelesaian lengkap: dari keterangan nyata menjadi model, penyelesaian, penentuan tetapan dari "
    "data, sampai tafsiran hasil.",
    "Studi kasus dibatasi pada satu gejala pendinginan. Pola pengerjaannya dapat dipindahkan ke gejala lain, tetapi tidak "
    "dibahas sebagai prosedur umum.",
    s(
        "Membaca keterangan dan menetapkan besaran",
        "Pembaca mampu mengubah keterangan menjadi besaran yang jelas beserta satuannya.",
        ["Besaran yang berubah", "Satuan", "Keterangan yang tidak dipakai"],
        "Langkah pertama adalah menetapkan besaran yang berubah, satuannya, dan keterangan mana yang tidak diperlukan untuk "
        "model. Penetapan itu mencegah penggunaan data yang tidak relevan.",
        "Daftar besaran dan satuannya, tandai keterangan yang dipakai, lalu abaikan yang tidak relevan.",
        "Contoh: pada kasus pendinginan, besaran yang berubah adalah suhu benda, sedangkan suhu lingkungan menjadi tetapan. "
        "Latihan: tetapkan besaran untuk kasus serupa dengan dua benda.",
        "Pembahasan tidak membahas gejala dengan lebih dari satu besaran yang berubah; satu besaran dipakai.",
        "Subbab ini melanjutkan formulasi Bab 2 dan membuka studi kasus.",
        "Memasukkan semua angka yang disebut keterangan tanpa memilah yang relevan.",
        S4,
    ),
    s(
        "Menyusun model dan asumsinya",
        "Pembaca mampu menyusun model pendinginan beserta asumsi yang mendasarinya.",
        ["Hukum pendinginan", "Suhu lingkungan tetap", "Pengadukan suhu"],
        "Model pendinginan disusun dari hukum Newton dengan asumsi suhu lingkungan tetap dan suhu benda seragam. Kedua asumsi "
        "itu menentukan batas keberlakuan hasil.",
        "Tulis model, tulis asumsinya, lalu tandai keadaan yang melanggar asumsi itu.",
        "Contoh: model T' = −0,03365(T − 20) berlaku selama suhu lingkungan tetap 20 derajat. Latihan: tentukan asumsi yang "
        "dilanggar bila ruangan dibuka.",
        "Pembahasan tidak membahas pendinginan dengan suhu lingkungan berubah; asumsi tetap dipakai.",
        "Subbab ini melanjutkan Subbab A dan Bab 11.",
        "Memakai model di luar asumsinya lalu menyimpulkan modelnya salah.",
        S2,
    ),
    s(
        "Menentukan tetapan dari data",
        "Pembaca mampu menentukan tetapan model dari dua pengamatan.",
        ["Dua titik data", "Logaritma nisbah", "Pemeriksaan hasil"],
        "Tetapan pendinginan ditentukan dari dua pengamatan suhu. Nisbah selisih suhu pada dua waktu memberi persamaan "
        "eksponensial yang diselesaikan dengan logaritma.",
        "Hitung selisih suhu pada dua waktu, susun nisbahnya, ambil logaritma, lalu selesaikan tetapannya.",
        "Dari 90 ke 70 derajat dalam 10 menit dengan lingkungan 20 derajat diperoleh k = 0,03365 per menit. Latihan: tentukan "
        "k bila suhu mencapai 65 derajat dalam 10 menit.",
        "Pembahasan tidak membahas penyesuaian tetapan dengan banyak data; dua titik dipakai.",
        "Subbab ini melanjutkan Subbab B dan Bab 11.",
        "Mengambil logaritma suhu, bukan selisih suhu, sehingga tetapannya terlalu kecil.",
        S1,
    ),
    s(
        "Menjawab pertanyaan yang diajukan",
        "Pembaca mampu menjawab pertanyaan waktu atau suhu dari model yang sudah ditentukan.",
        ["Waktu mencapai suhu", "Suhu pada waktu tertentu", "Ketelitian jawaban"],
        "Setelah tetapan diketahui, pertanyaan waktu dijawab dengan menyelesaikan persamaan suhu, sedangkan pertanyaan suhu "
        "dijawab dengan mensubstitusikan waktunya. Keduanya disajikan dengan ketelitian yang wajar.",
        "Tentukan besaran yang ditanyakan, susun persamaannya, selesaikan, lalu sajikan dengan ketelitian yang sesuai.",
        "Contoh: dengan model itu suhu mencapai 60 derajat pada menit ke-16,6. Latihan: hitung waktu mencapai 30 derajat.",
        "Pembahasan tidak membahas ketidakpastian tetapan; nilai tetapan dianggap tepat.",
        "Subbab ini melanjutkan Subbab C dan menjadi kegunaan model.",
        "Menyajikan jawaban dengan banyak angka padahal tetapan hanya diketahui dari dua titik.",
        S3,
    ),
    s(
        "Memeriksa dan menafsirkan hasil",
        "Pembaca mampu memeriksa hasil model dan menafsirkannya dalam bahasa gejala.",
        ["Pemeriksaan syarat", "Nilai keseimbangan", "Tafsiran fisis"],
        "Hasil diperiksa dengan memastikan suhu awal terpenuhi dan suhu menuju suhu lingkungan. Tafsirannya menyebutkan waktu "
        "yang diperlukan dan batas keberlakuan modelnya.",
        "Periksa suhu awal, periksa nilai keseimbangan, lalu tulis tafsiran beserta batas keberlakuannya.",
        "Contoh: model memberi suhu awal 90 derajat dan menuju 20 derajat, sesuai gejala pendinginan. Latihan: tafsirkan hasil "
        "untuk satu kasus pilihan.",
        "Pembahasan tidak membahas pembandingan dengan data nyata; pemeriksaan kewajaran dipakai.",
        "Subbab ini melanjutkan Subbab D dan menutup studi kasus.",
        "Menafsirkan hasil tanpa menyebut batas keberlakuan asumsinya.",
        S2,
    ),
    s(
        "Menyusun laporan singkat",
        "Pembaca mampu menyusun laporan singkat berisi model, tetapan, jawaban, dan batasnya.",
        ["Model dan asumsi", "Tetapan hasil hitung", "Jawaban dan batas"],
        "Laporan memuat model beserta asumsinya, tetapan yang diperoleh, jawaban pertanyaan, dan batas keberlakuan. Susunan itu "
        "memudahkan pemeriksaan ulang.",
        "Tulis model dan asumsi, tetapan, jawaban, lalu batas keberlakuan beserta pemeriksaan yang dilakukan.",
        "Contoh: laporan memuat T' = −0,03365(T − 20), suhu 55,7 derajat pada menit ke-20, dan batas suhu lingkungan tetap. "
        "Latihan: susun laporan untuk kasus pendinginan lain.",
        "Pembahasan tidak menyediakan format baku; empat bagian itu dianggap cukup.",
        "Subbab ini menutup Bab 19 dan seluruh rangkaian Buku 35.",
        "Menyerahkan jawaban tanpa model dan asumsinya sehingga tidak dapat diperiksa.",
        S4,
    ),
)

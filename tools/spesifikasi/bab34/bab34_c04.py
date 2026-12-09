# -*- coding: utf-8 -*-
"""bab34_c04.py — Bab 4 Buku 34: Deret pada Interval Periode Umum dan Pemetaannya."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 deret Fourier pada periode umum 2L."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, rumus koefisien untuk periode 2L."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 substitusi untuk menyesuaikan periode."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh periode 2 dan pemetaan ke periode 2π."

BAB = bab(
    "Deret pada Interval Periode Umum dan Pemetaannya",
    "Bab ini memperluas deret Fourier dari periode 2π ke periode 2L, baik lewat penyesuaian rumus maupun lewat pemetaan "
    "selang ke selang baku.",
    "Pembahasan dibatasi pada periode simetris di sekitar nol. Selang tidak simetris ditangani dengan pergeseran yang "
    "dibahas pada Bab 9.",
    s(
        "Periode 2L dan bentuk rumusnya",
        "Pembaca mampu menuliskan bentuk deret Fourier untuk periode 2L.",
        ["Panjang periode 2L", "Argumen nπx/L", "Pembagi L"],
        "Untuk periode 2L, gelombang dasarnya adalah cos(nπx/L) dan sin(nπx/L). Argumen itu membuat satu periode penuh "
        "tercapai tepat ketika x berjalan sepanjang 2L.",
        "Tentukan L dari panjang periode, tulis argumen gelombangnya, lalu susun bentuk deretnya.",
        "Contoh: untuk periode 2 (L = 1), gelombang dasarnya cos πx dan sin πx. Latihan: tulis gelombang dasar untuk periode "
        "8.",
        "Pembahasan tidak membahas periode tak berhingga; perluasan ke transformasi Fourier berada di luar cakupan.",
        "Subbab ini melanjutkan rumus koefisien Bab 3 dan menjadi perluasannya.",
        "Memakai argumen nx, bukan nπx/L, sehingga periodenya salah.",
        S2,
    ),
    s(
        "Rumus koefisien pada periode umum",
        "Pembaca mampu menghitung koefisien Fourier pada periode 2L.",
        ["Pembagi 2L dan L", "Batas −L sampai L", "Faktor dua pada suku tetap"],
        "Koefisien pada periode 2L memakai pembagi 2L untuk suku tetap dan L untuk koefisien kosinus serta sinus. Batas "
        "integralnya berjalan dari −L sampai L.",
        "Tentukan L, susun batas integral, hitung tiap koefisien menurut pembaginya, lalu tulis deretnya.",
        "Contoh: untuk f(x) = x pada 0 sampai 2 dengan L = 1, suku tetapnya 1 dan koefisien kosinusnya nol. Latihan: hitung "
        "koefisien sinus pertamanya.",
        "Pembahasan tidak membahas pemilihan titik awal selang; selang simetris dipakai agar rumusnya sederhana.",
        "Subbab ini melanjutkan Subbab A dan menjadi rumus kerja periode umum.",
        "Memakai batas −π sampai π padahal periode fungsinya 2L dengan L berbeda.",
        S1,
    ),
    s(
        "Pemetaan selang ke periode baku",
        "Pembaca mampu memetakan selang umum ke selang baku agar rumus lama dapat dipakai.",
        ["Substitusi penskalaan", "Perubahan batas", "Pengembalian ke peubah asal"],
        "Selang −L sampai L dapat dipetakan ke −π sampai π dengan substitusi t = πx/L. Setelah deret dalam t diperoleh, "
        "peubahnya dikembalikan ke x.",
        "Tetapkan substitusi, ubah batasnya, hitung deret dalam peubah baru, lalu kembalikan ke peubah asal.",
        "Contoh: untuk L = 2 dipakai t = πx/2 sehingga batas −2 sampai 2 menjadi −π sampai π. Latihan: petakan selang −3 "
        "sampai 3.",
        "Pembahasan tidak membahas pemetaan selang tak simetris; hal itu menjadi urusan Bab 9.",
        "Subbab ini melanjutkan Subbab A dan B sebagai jalan pintas perhitungan.",
        "Lupa mengembalikan peubah sehingga deret akhirnya masih dalam t.",
        S4,
    ),
    s(
        "Contoh periode 2 dan pemeriksaan hasil",
        "Pembaca mampu menghitung deret Fourier untuk fungsi berperiode 2 dan memeriksanya.",
        ["Fungsi x pada 0 sampai 2", "Koefisien −2/(nπ)", "Pemeriksaan di titik tengah"],
        "Fungsi x pada selang 0 sampai 2 memiliki suku tetap 1 dan koefisien sinus −2/(nπ). Deretnya memuat suku tetap dan "
        "seluruh harmonik sinus.",
        "Hitung suku tetap, hitung koefisien sinus, tulis deretnya, lalu masukkan satu titik untuk pemeriksaan.",
        "Contoh: deret terpotong lima suku di x = 0,5 memberi 0,4483 sedangkan nilai fungsinya 0,5. Latihan: hitung deret "
        "terpotong di x = 1.",
        "Pembahasan tidak membahas penyimpangan di titik ujung selang; hal itu dibahas pada Bab 7.",
        "Subbab ini melanjutkan Subbab B dan menjadi contoh baku periode umum.",
        "Memakai suku tetap 2, bukan 1, karena tertukar dengan rumus periode 2π.",
        S3,
    ),
    s(
        "Menyesuaikan hasil ketika periode berubah",
        "Pembaca mampu menjelaskan bagaimana perubahan periode mempengaruhi deret yang diperoleh.",
        ["Perubahan skala sumbu", "Perubahan frekuensi harmonik", "Amplitudo yang tetap"],
        "Memperpanjang periode meregangkan sumbu sehingga harmoniknya menjadi lebih rapat. Amplitudo fungsi tidak berubah, "
        "tetapi letak harmoniknya bergeser sesuai panjang periode baru.",
        "Bandingkan dua periode untuk fungsi yang sama, catat letak harmoniknya, lalu simpulkan pergeserannya.",
        "Contoh: periode 2π memberi harmonik sin nx, sedangkan periode 2 memberi harmonik sin nπx. Latihan: sebutkan letak "
        "harmonik kedua untuk periode 4.",
        "Pembahasan tidak membahas spektrum secara rinci; hal itu menjadi isi Bab 17.",
        "Subbab ini menutup Bab 4 dan menyambung ke fungsi ganjil dan genap Bab 5.",
        "Menganggap amplitudo harmonik tetap sama ketika periode diubah.",
        S1,
    ),
)

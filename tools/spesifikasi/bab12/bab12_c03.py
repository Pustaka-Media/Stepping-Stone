# -*- coding: utf-8 -*-
"""bab12_c03.py — Bab 3 Buku 12: Singularitas di Ujung Selang dan Penulisan Limit."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Singularitas di Ujung Selang dan Penulisan Limit",
    "Bab ini menangani integran yang meledak tepat di ujung selang. Penulisan limit dipakai untuk menggantikan ujung "
    "itu, dan nilai integralnya dibaca dari keberadaan limit tersebut.",
    s(
        "Mengenali singularitas di ujung selang",
        "Pembaca mampu menemukan titik tempat integran meledak, lalu memastikan bahwa titik itu berada di ujung selang.",
        [
            "Pencarian titik nol penyebut",
            "Pembedaan singularitas ujung dan singularitas dalam",
            "Contoh 1/√x pada (0, 1]",
        ],
        "Singularitas di ujung selang muncul ketika integran tidak terbatas pada salah satu batas. Titik itu harus "
        "ditemukan lebih dahulu agar penulisan limitnya tepat.",
        "Pertama cari titik yang membuat integran tak terbatas, lalu periksa letaknya terhadap selang, kemudian golongkan, "
        "misalnya 1/√x.",
        "Contoh: pada ∫₀¹ dx/√x, integran meledak di x = 0 sehingga titik itu menjadi ujung selang. Latihan: periksa "
        "titik kejanggalan ∫₀² dx/(x − 2).",
        "Pembahasan tidak membahas singularitas yang tidak terlihat dari penyebut; bentuk itu memerlukan pemeriksaan "
        "limit.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi langkah pertama bab ini.",
        "Memeriksa singularitas hanya dari bentuk tertulis tanpa menghitung letak titiknya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 singularitas ujung.",
    ),
    s(
        "Penulisan limit untuk ujung yang meledak",
        "Pembaca mampu menuliskan integral dengan singularitas ujung sebagai limit, lalu menilai antiturunannya pada "
        "batas pengganti.",
        [
            "Penggantian ujung dengan peubah menuju titik itu",
            "Arah pendekatan dari dalam selang",
            "Contoh ∫₀¹ dx/√x",
        ],
        "Ujung yang meledak diganti oleh peubah yang menuju titik itu dari dalam selang. Penilaian antiturunan dilakukan "
        "pada batas pengganti, lalu limitnya dihitung.",
        "Pertama tuliskan limitnya, lalu cari antiturunannya, kemudian nilai dan ambil limitnya, misalnya dx/√x pada "
        "(0, 1].",
        "Contoh: ∫₀¹ dx/√x = 2, walaupun integrannya tak terbatas di x = 0. Latihan: hitung ∫₀¹ dx/∛x.",
        "Pembahasan tidak membahas penulisan limit dua arah; bentuk itu dibahas pada Bab 8.",
        "Subbab ini memakai Subbab A dan Bab 1 Subbab B.",
        "Mengambil pendekatan dari luar selang, sehingga tanda dan nilainya tidak sesuai definisi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 penulisan limit ujung.",
    ),
    s(
        "Singularitas yang tetap konvergen",
        "Pembaca mampu menunjukkan bahwa integran yang meledak dapat menghasilkan nilai berhingga, lalu menjelaskan "
        "syaratnya.",
        [
            "Peluruhan yang cukup cepat di dekat titik kejanggalan",
            "Contoh 1/√x dan 1/x",
            "Perbandingan dua perilaku",
        ],
        "Meledaknya integran tidak dengan sendirinya membuat integral divergen. Bila peluruhannya cukup cepat, nilai "
        "integralnya tetap berhingga.",
        "Pertama periksa orde ledakannya, lalu bandingkan dengan batas yang dikenal, kemudian simpulkan, misalnya "
        "1/√x dan 1/x.",
        "Contoh: ∫₀¹ dx/√x konvergen ke 2, sedangkan ∫₀¹ dx/x divergen. Latihan: tentukan status ∫₀¹ dx/x^{2/3}.",
        "Pembahasan tidak membahas pembuktian syarat orde secara formal; syarat itu menjadi bahan Bab 4.",
        "Subbab ini memakai Subbab B dan menjadi pengamatan kunci.",
        "Menyimpulkan divergen hanya karena integran tak terbatas di satu titik.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 singularitas yang konvergen.",
    ),
    s(
        "Perbandingan perilaku di dekat titik kejanggalan",
        "Pembaca mampu membandingkan perilaku dua integran di dekat titik kejanggalan, lalu menaksir hasilnya.",
        [
            "Taksiran melalui perilaku pangkat",
            "Nilai yang diperoleh dari perhitungan langsung",
            "Contoh 1/√x dan 1/x^{2/3}",
        ],
        "Perilaku integran di dekat titik kejanggalan menentukan status integralnya. Perbandingan dua perilaku "
        "memperlihatkan mengapa satu bentuk konvergen dan bentuk lain divergen.",
        "Pertama taksir orde ledakannya, lalu hitung nilai langsung bila mungkin, kemudian bandingkan, misalnya "
        "1/√x.",
        "Contoh: ∫₀¹ dx/x^{2/3} = 3, lebih besar dari ∫₀¹ dx/√x = 2 karena ledakannya lebih lambat. Latihan: hitung "
        "∫₀¹ dx/x^{3/4}.",
        "Pembahasan tidak membahas taksiran asimtotik secara formal; taksiran itu menjadi bahan Bab 4.",
        "Subbab ini memakai Subbab C dan menjadi latihan taksiran.",
        "Menaksir besar nilai dari kecuraman grafik tanpa menghitung ordenya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 perilaku dekat kejanggalan.",
    ),
    s(
        "Kasus batas: singularitas yang tersembunyi pada penulisan",
        "Pembaca mampu menemukan singularitas yang tidak tampak pada penulisan integran, lalu memperbaiki penanganannya.",
        [
            "Contoh ln x pada (0, 1]",
            "Perilaku logaritma di dekat nol",
            "Penulisan limit yang tetap diperlukan",
        ],
        "Sebagian integran tidak berbentuk pecahan tetapi tetap tak terbatas di ujung selang. Logaritma di dekat nol "
        "adalah contoh yang paling sering terlewat.",
        "Pertama periksa perilaku setiap fungsi di ujung, lalu tuliskan limitnya bila perlu, kemudian nilai, misalnya "
        "ln x.",
        "Contoh: ∫₀¹ ln x dx = −1 walaupun ln x menuju tak berhingga negatif di x = 0. Latihan: hitung "
        "∫₀¹ √x ln x dx.",
        "Pembahasan tidak membahas penilaian limit logaritma secara rinci; aturan limitnya sudah dipakai pada Buku 04.",
        "Subbab ini menutup Bab 3 dan menjadi peringatan bagi Bab 18.",
        "Menganggap integran tanpa penyebut selalu terbatas, sehingga penulisan limitnya dilewati.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 singularitas "
        "tersembunyi.",
    ),
)

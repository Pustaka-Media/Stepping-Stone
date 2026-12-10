# -*- coding: utf-8 -*-
"""bab10_c15.py — Bab 15 Buku 10: Integrasi Numerik Aturan Titik Tengah dan Trapesium."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integrasi Numerik: Aturan Titik Tengah dan Trapesium",
    "Bab ini memberi dua aturan hitung yang dipakai ketika antiturunan tidak tersedia atau terlalu mahal. Keduanya "
    "memakai data fungsi dan mengapit nilai integral dari dua sisi.",
    s(
        "Aturan titik tengah dan penulisannya",
        "Pembaca mampu menerapkan aturan titik tengah pada selang beraturan, lalu memeriksa hasilnya dengan aturan "
        "lain.",
        [
            "Rumus Mₙ dengan lebar h = (b − a)/n",
            "Ketinggian diambil dari titik tengah setiap potongan",
            "Contoh aturan titik tengah pada ∫₁² dx/x",
        ],
        "Aturan titik tengah menghampiri integral dengan persegi panjang yang tingginya diambil di tengah potongan. "
        "Pemilihan titik tengah membuat kelebihan dan kekurangan bagian potongan saling meniadakan.",
        "Pertama tentukan h dan titik tengahnya, lalu hitung jumlah tinggi, kemudian kalikan dengan h, misalnya n = 2 "
        "pada ∫₁² dx/x.",
        "Contoh: dengan n = 2, aturan titik tengah memberi 0,685714 untuk ∫₁² dx/x, sedangkan ln 2 ≈ 0,693147. "
        "Latihan: hitung M₄ untuk integral yang sama.",
        "Pembahasan belum memberi batas galat; batas itu dibahas pada Bab 16.",
        "Subbab ini memakai Bab 2 Subbab C dan menjadi aturan numerik pertama.",
        "Mengambil tinggi di ujung potongan, sehingga aturan itu menjadi aturan kiri atau kanan, bukan titik tengah.",
        "Burden dan Faires, *Numerical Analysis* 10e, Cengage (2016), §4.2 aturan titik tengah.",
    ),
    s(
        "Aturan trapesium dan penulisannya",
        "Pembaca mampu menerapkan aturan trapesium, lalu menjelaskan mengapa ujung selang berbobot setengah.",
        [
            "Rumus Tₙ dengan bobot ½ pada ujung dan 1 di titik dalam",
            "Trapesium sebagai pengganti persegi panjang",
            "Contoh aturan trapesium pada ∫₁² dx/x",
        ],
        "Aturan trapesium menghampiri integral dengan trapesium, bukan persegi panjang. Titik dalam dipakai dua kali "
        "karena menjadi sisi dua trapesium yang bertetangga, sedangkan ujung hanya sekali.",
        "Pertama tentukan titik bagi, lalu terapkan bobot ½ dan 1, kemudian kalikan dengan h, misalnya n = 2 pada "
        "∫₁² dx/x.",
        "Contoh: dengan n = 2, aturan trapesium memberi 0,708333 untuk ∫₁² dx/x. Latihan: hitung T₄ untuk integral "
        "yang sama.",
        "Pembahasan tidak membahas trapesium dengan lebar tidak sama; bentuk itu menjadi bahan Subbab E.",
        "Subbab ini memakai Subbab A dan menjadi aturan kedua.",
        "Memberi bobot 1 pada titik ujung, sehingga hasilnya menjadi dua kali terlalu besar di ujung.",
        "Burden dan Faires, *Numerical Analysis* 10e, Cengage (2016), §4.3 aturan trapesium.",
    ),
    s(
        "Membandingkan kedua aturan pada contoh yang sama",
        "Pembaca mampu membandingkan hasil kedua aturan dengan nilai sebenarnya, lalu menafsirkan arah kelebihannya.",
        [
            "Perbandingan galat titik tengah dan trapesium",
            "Arah kelebihan pada fungsi cekung",
            "Contoh pada 1/x dan pada x²",
        ],
        "Trapesium dan titik tengah cenderung menyimpang ke arah berlawanan pada fungsi yang sama. Perbandingan "
        "keduanya memberi gambaran tentang besar galat tanpa mengetahui nilai sebenarnya.",
        "Pertama hitung kedua aturan, lalu bandingkan hasilnya, kemudian periksa arah selisihnya, misalnya pada 1/x "
        "dengan n = 2.",
        "Contoh: pada ∫₁² dx/x, titik tengah 0,685714 dan trapesium 0,708333 mengapit ln 2 ≈ 0,693147. Latihan: "
        "bandingkan keduanya pada ∫₀¹ x² dx.",
        "Pembahasan tidak membahas rata-rata berbobot kedua aturan; bentuk itu muncul pada Bab 16.",
        "Subbab ini memakai Subbab A dan B dan menjadi bekal aturan Simpson.",
        "Menyimpulkan aturan yang memberi angka lebih besar pasti lebih buruk, padahal arah kelebihan bergantung pada "
        "kecekungan fungsi.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.5 perbandingan aturan numerik.",
    ),
    s(
        "Penggandaan potongan dan penyusutan galat",
        "Pembaca mampu menunjukkan bagaimana galat menyusut ketika potongan digandakan, lalu memperkirakan galat "
        "tersisa.",
        [
            "Galat kedua aturan berorde h²",
            "Penggandaan potongan menyusutkan galat sekitar empat kali",
            "Contoh penyusutan pada ∫₁² dx/x",
        ],
        "Galat kedua aturan bergantung pada kuadrat lebar potongan. Menggandakan banyak potongan memotong lebar menjadi "
        "separuh, sehingga galatnya menyusut sekitar empat kali.",
        "Pertama hitung galat pada n dan 2n, lalu bandingkan rasionya, kemudian perkirakan galat pada n berikutnya, "
        "misalnya pada 1/x.",
        "Contoh: galat trapesium pada n = 2 sekitar 0,0152 dan pada n = 4 sekitar 0,0038, yaitu sekitar seperempatnya. "
        "Latihan: perkirakan galat pada n = 8.",
        "Pembahasan tidak membahas orde galat secara formal; notasi orde dibahas pada Buku 08 Bab 4.",
        "Subbab ini memakai Subbab C dan menjadi bekal batas galat Bab 16.",
        "Menganggap penggandaan potongan memotong galat menjadi separuh, sehingga perkiraan galatnya terlalu besar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 penyusutan galat.",
    ),
    s(
        "Kasus batas: selang dengan lebar tidak sama",
        "Pembaca mampu menerapkan kedua aturan pada selang yang lebarnya tidak sama, lalu menjelaskan mengapa rumus "
        "baku tidak dapat dipakai langsung.",
        [
            "Rumus baku menuntut lebar sama",
            "Penyesuaian melalui penjumlahan per potongan",
            "Contoh data dengan jarak tidak beraturan",
        ],
        "Rumus baku aturan titik tengah dan trapesium mengandaikan lebar potongan sama. Pada data dengan jarak tidak "
        "beraturan, penjumlahan dilakukan per potongan dengan lebarnya masing-masing.",
        "Pertama hitung lebar setiap potongan, lalu kalikan dengan tinggi wakilnya, kemudian jumlahkan, misalnya data "
        "pada 0; 0,5; 2; 3.",
        "Contoh: data pada 0; 0,5; 2; 3 memerlukan lebar 0,5; 1,5; 1 sehingga rumus baku tidak dapat dipakai. Latihan: "
        "hitung jumlah trapesium untuk data serupa.",
        "Pembahasan tidak membahas pemilihan titik pengukuran yang optimal; hal itu menjadi bahan Buku 08 Bab 14.",
        "Subbab ini menutup Bab 15 dan menjadi peringatan bagi pemakaian rumus baku.",
        "Memakai rumus baku pada data berjarak tidak sama, sehingga hasilnya tidak sesuai data.",
        "Burden dan Faires, *Numerical Analysis* 10e, Cengage (2016), §4.4 lebar tidak sama.",
    ),
)

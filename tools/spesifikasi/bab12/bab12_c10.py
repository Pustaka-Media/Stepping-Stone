# -*- coding: utf-8 -*-
"""bab12_c10.py — Bab 10 Buku 12: Sifat Linearitas dan Penaksiran Nilai."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Sifat Linearitas dan Penaksiran Nilai",
    "Bab ini memindahkan sifat dasar integral tentu ke wilayah tak wajar. Sebagian sifat bertahan, sebagian hanya "
    "bertahan dengan syarat, dan syarat itulah yang dibahas.",
    s(
        "Linearitas yang bertahan",
        "Pembaca mampu memakai linearitas pada integral tak wajar yang konvergen, lalu menyebutkan syaratnya.",
        [
            "Penjumlahan dan perkalian konstanta",
            "Syarat kedua integral konvergen",
            "Contoh ∫₁^∞ (1/x² + 1/x³) dx",
        ],
        "Linearitas bertahan pada integral tak wajar selama setiap bagian yang dijumlahkan konvergen. Bila salah satu "
        "bagian divergen, penjumlahannya tidak sah.",
        "Pertama periksa kekonvergenan setiap bagian, lalu terapkan linearitas, kemudian jumlahkan, misalnya "
        "1/x² + 1/x³.",
        "Contoh: ∫₁^∞ (1/x² + 1/x³) dx = 1 + 1/2 = 3/2. Latihan: hitung ∫₁^∞ (2/x² − 1/x³) dx.",
        "Pembahasan tidak membahas linearitas pada integral yang hanya konvergen bersyarat; bentuk itu memerlukan "
        "kehati-hatian tambahan.",
        "Subbab ini memakai Bab 2 Subbab A dan Buku 10 Bab 4.",
        "Menjumlahkan dua integral divergen seolah-olah hasilnya berhingga.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 linearitas.",
    ),
    s(
        "Penaksiran nilai dari pembanding",
        "Pembaca mampu menaksir nilai integral tak wajar melalui pembanding, lalu menyatakan batas taksirannya.",
        [
            "Batas atas dan batas bawah dari pembanding",
            "Ketelitian taksiran",
            "Contoh ∫₁^∞ dx/(x² + 1)",
        ],
        "Nilai integral tak wajar dapat ditaksir melalui pembanding yang lebih besar dan lebih kecil. Selisih kedua "
        "taksiran menunjukkan ketelitiannya.",
        "Pertama cari pembanding atas dan bawah, lalu hitung keduanya, kemudian nyatakan selang taksirannya, misalnya "
        "1/(x² + 1).",
        "Contoh: ∫₁^∞ dx/(x² + 1) terletak antara 1/2 dan 1. Latihan: taksir ∫₁^∞ dx/(x² + 4).",
        "Pembahasan tidak membahas penaksiran melalui integrasi numerik; bentuk itu menjadi bahan Buku 10 Bab 15.",
        "Subbab ini memakai Subbab A dan Bab 5 Subbab B.",
        "Melaporkan satu taksiran tanpa menyebut selangnya, sehingga ketelitiannya tidak diketahui.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 penaksiran nilai.",
    ),
    s(
        "Ekor integral dan sisa penilaian",
        "Pembaca mampu memisahkan ekor integral dari bagian utamanya, lalu menaksir galat pemotongan.",
        [
            "Pemotongan di titik R",
            "Taksiran ekor melalui pembanding",
            "Contoh ∫₁^∞ dx/x² dipotong di R",
        ],
        "Pemotongan integral tak wajar di titik R menyisakan ekor yang nilainya perlu ditaksir. Ekor itulah yang menjadi "
        "galat pemotongan.",
        "Pertama potong integralnya, lalu taksir ekornya, kemudian nyatakan galatnya, misalnya dx/x² dipotong di R.",
        "Contoh: ekor ∫_R^∞ dx/x² bernilai 1/R sehingga galat pemotongan mengecil sebanding 1/R. Latihan: taksir ekor "
        "∫_R^∞ dx/x³.",
        "Pembahasan tidak membahas galat pembulatan; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Buku 10 Bab 16.",
        "Mengabaikan ekor integral, sehingga nilai yang dilaporkan terlalu kecil tanpa batas galat.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 ekor integral.",
    ),
    s(
        "Perbandingan nilai dengan taksiran kasar",
        "Pembaca mampu membandingkan hasil eksak dengan taksiran kasar, lalu menjelaskan sumber selisihnya.",
        [
            "Contoh hasil eksak dan taksiran",
            "Sumber selisih pada taksiran",
            "Pemeriksaan kewajaran hasil",
        ],
        "Taksiran kasar memberi pemeriksaan kewajaran atas hasil eksak. Selisih yang besar menandakan kekeliruan pada "
        "penilaian batas atau antiturunannya.",
        "Pertama hitung hasil eksaknya, lalu bandingkan dengan taksiran, kemudian periksa bila selisihnya besar, misalnya "
        "1/(x² + 1).",
        "Contoh: hasil π/2 ≈ 1,5708 untuk ∫₀^∞ dx/(1 + x²) masih berada di dalam taksiran kasar 1 sampai 2. Latihan: "
        "bandingkan hasil dan taksiran untuk ∫₀^∞ dx/(4 + x²).",
        "Pembahasan tidak membahas taksiran melalui grafik; bentuk itu menjadi bahan Buku 13 Bab 1.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil.",
        "Menerima hasil jauh di luar taksiran kasar tanpa memeriksa kembali pekerjaannya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 pemeriksaan kewajaran.",
    ),
    s(
        "Kasus batas: penaksiran pada integran yang berubah tanda",
        "Pembaca mampu menaksir nilai integral bertanda, lalu menunjukkan mengapa taksiran pembanding langsung tidak "
        "berlaku.",
        [
            "Contoh sin x/x",
            "Taksiran melalui nilai mutlak",
            "Batas ketelitian yang lebih longgar",
        ],
        "Penaksiran melalui pembanding langsung tidak berlaku pada integran bertanda, karena bagian positif dan negatif "
        "saling mengurangi. Taksiran harus dilakukan melalui nilai mutlaknya.",
        "Pertama ambil nilai mutlaknya, lalu taksir integral itu, kemudian nyatakan batasnya, misalnya sin x/x.",
        "Contoh: nilai ∫₁^∞ sin x/x dx terletak di antara −∫|sin x/x| dan ∫|sin x/x|. Latihan: taksir "
        "∫₁^∞ cos x/x² dx.",
        "Pembahasan tidak membahas taksiran melalui deret; bentuk itu menjadi bahan Buku 32.",
        "Subbab ini menutup Bab 10 dan menjadi peringatan bagi Bab 18.",
        "Menaksir integral bertanda dengan pembanding positif, sehingga taksirannya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 penaksiran bertanda.",
    ),
)

# -*- coding: utf-8 -*-
"""bab31_c06.py — Bab 6 Buku 31: Turunan dan Integrasi Deret Pangkat dalam Radius Konvergensinya."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 turunan dan integrasi deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, penukaran turunan dan integral dengan deret."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 turunan dan integrasi deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh turunan deret geometri."

BAB = bab(
    "Turunan dan Integrasi Deret Pangkat dalam Radius Konvergensinya",
    "Bab ini memakai turunan dan integrasi suku demi suku untuk menghasilkan deret pangkat baru dari deret yang sudah "
    "dikenal.",
    "Penukaran turunan dan integral dengan penjumlahan hanya dijamin di dalam radius konvergensi. Di titik ujung, "
    "hasilnya belum tentu berlaku.",
    s(
        "Turunan suku demi suku",
        "Pembaca mampu menurunkan deret pangkat suku demi suku dan menyesuaikan indeksnya.",
        ["Turunan x^k = k x^{k−1}", "Pergeseran indeks", "Radius yang tetap"],
        "Turunan deret pangkat diperoleh dengan menurunkan setiap suku, sehingga koefisien c_k menjadi k c_k dan "
        "pangkatnya turun satu. Radius konvergensinya tidak berubah.",
        "Turunkan suku umumnya, sesuaikan indeks, tulis deret hasilnya, lalu periksa dua suku pertamanya.",
        "Contoh: turunan ∑ x^k adalah ∑ k x^{k−1} = 1/(1 − x)² untuk |x| < 1. Latihan: turunkan ∑ x^k/k².",
        "Pembahasan tidak membuktikan keabsahan penukaran; sifat itu diterima sebagai teorema deret pangkat.",
        "Subbab ini melanjutkan operasi deret Bab 4 dan menjadi alat utama Subbab B sampai E.",
        "Menurunkan deret tanpa menurunkan pangkatnya sehingga suku hasilnya salah.",
        S2,
    ),
    s(
        "Integrasi suku demi suku",
        "Pembaca mampu mengintegrasikan deret pangkat suku demi suku dan menyesuaikan konstanta integrasinya.",
        ["Integral x^k = x^{k+1}/(k+1)", "Konstanta integrasi", "Radius yang tetap"],
        "Integrasi deret pangkat dilakukan suku demi suku, dengan pembagi k + 1 pada setiap suku. Konstanta integrasi "
        "ditentukan oleh nilai deret di pusatnya.",
        "Integrasikan suku umumnya, tentukan konstanta dari nilai di pusat, lalu tulis deret hasilnya.",
        "Contoh: integral ∑ x^k memberi ∑ x^{k+1}/(k+1) = −ln(1 − x) untuk |x| < 1. Latihan: integrasikan "
        "∑ x^k/2^k.",
        "Pembahasan tidak membahas integrasi deret yang pusatnya bukan nol; pusat disamakan lebih dahulu.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar Bab 18 tentang integrasi lewat deret.",
        "Melupakan konstanta integrasi sehingga nilai di pusatnya salah.",
        S3,
    ),
    s(
        "Turunan berulang dan deret baru",
        "Pembaca mampu menurunkan deret beberapa kali untuk memperoleh deret fungsi rasional berpangkat lebih tinggi.",
        ["Turunan kedua", "Faktor k(k−1)", "Pola koefisien"],
        "Setiap turunan menambah faktor pada koefisien dan menurunkan pangkat. Turunan berulang menghasilkan deret untuk "
        "fungsi dengan penyebut berpangkat lebih tinggi.",
        "Turunkan berulang, catat faktor yang muncul, tulis deret hasilnya, lalu periksa pada satu nilai x.",
        "Contoh: turunan kedua ∑ x^k memberi ∑ k(k−1) x^{k−2} = 2/(1 − x)³. Latihan: cari deret untuk 6/(1 − x)⁴.",
        "Pembahasan tidak menuntut penurunan rumus koefisien umum; cukup dua sampai tiga turunan.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh penerapan pada Bab 17.",
        "Menghitung turunan kedua tanpa menyesuaikan indeks awal deretnya.",
        S4,
    ),
    s(
        "Batas keabsahan penukaran",
        "Pembaca mampu menjelaskan mengapa penukaran turunan dan integral hanya sah di dalam radius.",
        ["Syarat di dalam radius", "Titik ujung tidak dijamin", "Pemeriksaan terpisah"],
        "Penukaran turunan dan integral dengan penjumlahan dijamin di dalam radius konvergensi. Di titik ujung, hasilnya "
        "harus diperiksa ulang karena penukaran belum tentu sah.",
        "Tentukan radius, lakukan penukaran di dalamnya, lalu periksa titik ujung secara terpisah bila diperlukan.",
        "Contoh: ∑ x^k/k memberi −ln(1 − x) untuk |x| < 1, dan di x = −1 nilainya masih dapat diperiksa langsung. "
        "Latihan: periksa titik ujung untuk ∑ x^k/k².",
        "Pembahasan tidak membahas syarat keseragaman secara teknis; syarat di dalam radius dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan B dan menjadi peringatan pada Bab 13.",
        "Memakai hasil penukaran di titik ujung tanpa pemeriksaan.",
        S1,
    ),
    s(
        "Membentuk deret fungsi baru",
        "Pembaca mampu memilih antara turunan dan integrasi untuk memperoleh deret fungsi tertentu.",
        ["Fungsi dengan penyebut berpangkat", "Fungsi dengan logaritma", "Pilihan operasi"],
        "Turunan dipakai bila fungsi yang dituju memiliki penyebut berpangkat lebih tinggi, sedangkan integrasi dipakai "
        "bila fungsi yang dituju memuat logaritma atau arctan.",
        "Kenali bentuk fungsi yang dituju, pilih turunan atau integrasi, jalankan, lalu periksa hasilnya di satu titik.",
        "Contoh: 1/(1 − x)² diperoleh lewat turunan, sedangkan ln(1 + x) lewat integrasi. Latihan: tentukan cara untuk "
        "memperoleh arctan x.",
        "Pembahasan tidak memakai substitusi fungsi trigonometri; hanya operasi turunan dan integral dasar.",
        "Subbab ini menutup Bab 6 dan menyambung ke fungsi geometri sebagai deret pangkat Bab 7.",
        "Memilih integrasi untuk fungsi yang sebenarnya lebih mudah diperoleh lewat turunan.",
        S2,
    ),
)

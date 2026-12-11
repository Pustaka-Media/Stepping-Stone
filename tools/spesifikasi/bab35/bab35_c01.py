# -*- coding: utf-8 -*-
"""bab35_c01.py — Bab 1 Buku 35: Pengantar PDB: Konsep, Notasi, dan Orde Persamaan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.1 pengertian persamaan diferensial dan ordenya."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 dasar persamaan diferensial dan istilahnya."
S3 = "Paul's Online Math Notes, *Differential Equations — Definitions*, definisi PDB, orde, linearitas, dan penyelesaian."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, notasi dan tafsiran solusi PDB."

BAB = bab(
    "Pengantar PDB: Konsep, Notasi, dan Orde Persamaan",
    "Bab ini memperkenalkan persamaan diferensial sebagai persamaan yang memuat turunan fungsi, lalu menata istilah yang "
    "dipakai sepanjang buku: orde, kelinearan, solusi umum, dan solusi khusus.",
    "Pembahasan hanya menyangkut persamaan diferensial biasa orde satu. Persamaan diferensial parsial dan teori keberadaan "
    "yang formal tidak dibahas di sini.",
    s(
        "Apa yang membedakan PDB dari persamaan biasa",
        "Pembaca mampu menjelaskan ciri persamaan diferensial dan membedakannya dari persamaan aljabar.",
        ["Adanya turunan", "Fungsi sebagai jawaban", "Bukan bilangan sebagai jawaban"],
        "Persamaan diferensial memuat turunan fungsi yang belum diketahui. Jawabannya bukan sebuah bilangan, melainkan sebuah "
        "fungsi yang memenuhi persamaan itu pada suatu selang.",
        "Periksa apakah persamaan memuat turunan, tentukan fungsi yang dicari, lalu nyatakan selang berlakunya jawaban.",
        "Contoh: y' = 2x memuat turunan dan jawabannya adalah fungsi y = x² + C. Latihan: tentukan jawaban persamaan y' = 3x².",
        "Pembahasan tidak membahas persamaan yang memuat turunan parsial; hanya turunan biasa yang dipakai.",
        "Subbab ini melanjutkan kalkulus turunan dan integral Buku 01–02 serta membuka cara kerja baru.",
        "Menjawab persamaan diferensial dengan sebuah bilangan karena terbiasa pada persamaan aljabar.",
        S3,
    ),
    s(
        "Notasi turunan yang dipakai",
        "Pembaca mampu berpindah antara notasi aksen, notasi Leibniz, dan notasi dengan titik.",
        ["Notasi y′", "Notasi dy/dx", "Notasi titik untuk waktu"],
        "Turunan dapat ditulis dengan aksen, dengan bentuk dy/dx yang menegaskan peubah bebasnya, atau dengan titik bila "
        "peubah bebasnya waktu. Ketiga notasi menyatakan hal yang sama.",
        "Tentukan peubah bebasnya, pilih notasi yang paling menjelaskan, lalu pakai satu notasi secara konsisten dalam satu "
        "soal.",
        "Contoh: dy/dx = 2x sama dengan y' = 2x pada peubah bebas x. Latihan: tulis dT/dt = −kT dengan notasi titik.",
        "Pembahasan tidak membahas notasi turunan orde tinggi selain bentuk y'' dan d²y/dx².",
        "Subbab ini melanjutkan Subbab A dan menjadi kesepakatan penulisan seluruh buku.",
        "Mencampur notasi dalam satu perhitungan sehingga peubah bebasnya menjadi kabur.",
        S1,
    ),
    s(
        "Orde dan derajat persamaan",
        "Pembaca mampu menentukan orde suatu persamaan diferensial.",
        ["Turunan tertinggi", "Orde satu dan orde dua", "Derajat sebagai pangkat"],
        "Orde persamaan diferensial adalah orde turunan tertinggi yang muncul di dalamnya. Derajat menyatakan pangkat "
        "turunan tertinggi itu setelah persamaan ditata rapi.",
        "Cari turunan tertinggi, tentukan ordenya, lalu periksa pangkatnya bila derajat ditanyakan.",
        "Contoh: y'' + 3y' + 2y = 0 berorde dua, sedangkan (y')² = x berorde satu berderajat dua. Latihan: tentukan orde dan "
        "derajat persamaan y''' = x + y.",
        "Pembahasan tidak membahas persamaan berderajat tak tentu akibat akar; contoh diambil dari bentuk polinomial.",
        "Subbab ini melanjutkan Subbab A dan menjadi penentu batas cakupan buku.",
        "Menentukan orde dari pangkat tertinggi, bukan dari turunan tertinggi.",
        S3,
    ),
    s(
        "Kelinearan persamaan",
        "Pembaca mampu memilah persamaan linear dan tak linear pada orde satu.",
        ["Bentuk y′ + p(x)y = g(x)", "Pangkat satu pada y", "Larangan hasil kali y dan y′"],
        "Persamaan orde satu disebut linear bila dapat ditulis dengan y dan y' berpangkat satu serta tidak memuat hasil kali "
        "keduanya. Bentuk baku linear adalah y' + p(x)y = g(x).",
        "Tata persamaan ke bentuk baku, periksa pangkat y dan y', lalu simpulkan linearnya.",
        "Contoh: y' + 2xy = x² linear, sedangkan y' = y² tak linear. Latihan: periksa kelinearan persamaan y' + y sin x = 1.",
        "Pembahasan tidak membahas linearisasi persamaan tak linear; hanya penggolongan yang dilakukan.",
        "Subbab ini melanjutkan Subbab C dan menentukan metode yang boleh dipakai pada Bab 6.",
        "Menyebut persamaan linear hanya karena fungsi x-nya sederhana, tanpa memeriksa pangkat y.",
        S2,
    ),
    s(
        "Solusi umum, solusi khusus, dan solusi singular",
        "Pembaca mampu membedakan tiga jenis solusi persamaan diferensial.",
        ["Konstanta sembarang", "Penentuan oleh nilai awal", "Solusi yang tidak tercakup"],
        "Solusi umum memuat konstanta sembarang, solusi khusus diperoleh setelah konstanta itu ditentukan, sedangkan solusi "
        "singular tidak dapat diperoleh dari solusi umum dengan nilai konstanta apa pun.",
        "Periksa banyak konstanta, tentukan dengan nilai awal bila ada, lalu periksa apakah ada solusi lain yang tidak "
        "tercakup.",
        "Contoh: y = x² + C adalah solusi umum y' = 2x, dan C = 1 memberi solusi khusus. Latihan: tentukan konstanta dari "
        "syarat y(0) = 3.",
        "Pembahasan tidak membahas teori kelengkapan solusi secara formal; contoh dipakai sebagai penjelas.",
        "Subbab ini menutup Bab 1 dan menyambung ke formulasi model Bab 2.",
        "Menyebut satu solusi khusus sebagai solusi umum karena tidak memuat konstanta.",
        S4,
    ),
)

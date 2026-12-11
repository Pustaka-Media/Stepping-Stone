# -*- coding: utf-8 -*-
"""bab23_c05.py — Bab 5 Buku 23: Sifat dan Aturan Diferensiasi Divergensi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 sifat divergensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 aturan divergensi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Rules for Divergence*."

BAB = bab(
    "Sifat dan Aturan Diferensiasi Divergensi",
    "Bab ini membahas sifat linear dan interaksi divergensi dengan operasi dasar pada medan.",
    "Tanpa aturan divergensi hasil kali vektor secara rinci; bentuk itu hanya disebut sebagai aturan tambahan.",
    s(
        "Kelinearan divergensi",
        "Pembaca mampu memakai kelinearan, lalu memecah divergensi medan gabungan.",
        ["div(F + G) = div F + div G", "div(cF) = c div F", "Contoh dua medan polinomial"],
        "Divergensi bersifat linear sehingga berlaku pada penjumlahan medan dan perkalian dengan konstanta. Sifat itu memungkinkan "
        "penghitungan per suku.",
        "Pertama pecah medan menjadi suku, lalu hitung divergensi tiap suku, kemudian jumlahkan hasilnya, misalnya "
        "F = ⟨x, y⟩ dan G = ⟨x², y², 0⟩.",
        "Contoh: div(F + G) untuk F = ⟨x, y⟩ dan G = ⟨x², y², 0⟩ adalah 2 + 2x + 2y. Latihan: hitung div(3F − 2G) untuk medan yang "
        "sama.",
        "Pembahasan tidak membahas divergensi hasil kali dua medan vektor; bentuk itu berada di luar cakupan bab ini.",
        "Subbab ini memakai divergensi Bab 2 dan kelinearan turunan Buku 16 Bab 2.",
        "Mengeluarkan konstanta dari dalam turunan tanpa mengalikannya, sehingga hasilnya tidak linear.",
        S1,
    ),
    s(
        "Divergensi hasil kali fungsi skalar dengan medan",
        "Pembaca mampu memakai aturan hasil kali, lalu memeriksa hasilnya pada satu titik.",
        ["div(fF) = f div F + ∇f · F", "Pemeriksaan pada satu titik", "Contoh f = x dan F = ⟨x, 0, 0⟩"],
        "Divergensi hasil kali fungsi skalar dengan medan memuat dua suku: fungsi dikali divergensi medan dan gradien fungsi "
        "dikalikan medan.",
        "Pertama hitung divergensi medannya, lalu hitung gradien fungsinya, kemudian jumlahkan kedua suku itu, misalnya f = x dan "
        "F = ⟨x, 0, 0⟩.",
        "Contoh: untuk f = x dan F = ⟨x, 0, 0⟩ diperoleh div(fF) = x·1 + 1·x = 2x. Latihan: hitung aturan itu untuk f = y dan "
        "F = ⟨0, y, 0⟩.",
        "Pembahasan tidak membahas aturan untuk hasil kali dua medan vektor; aturan itu hanya disebut pada catatan.",
        "Subbab ini memakai Subbab A dan gradien Buku 17 Bab 2.",
        "Menghilangkan suku kedua, sehingga hasilnya hanya fungsi dikali divergensi medan.",
        S2,
    ),
    s(
        "Divergensi medan yang berasal dari geseran",
        "Pembaca mampu menghitung divergensi medan tergeser, lalu menjelaskan mengapa nilainya tidak berubah.",
        ["Pergeseran peubah pada komponen", "Nilai divergensi yang tetap", "Contoh F = ⟨x − 1, y − 2⟩"],
        "Menggeser peubah pada komponen medan tidak mengubah divergensinya karena turunannya tetap satu. Sifat itu dipakai untuk "
        "menyederhanakan perhitungan pada medan bergeser.",
        "Pertama tuliskan medan tergesernya, lalu turunkan komponennya, kemudian bandingkan dengan medan asalnya, misalnya "
        "F = ⟨x − 1, y − 2⟩.",
        "Contoh: F = ⟨x − 1, y − 2⟩ berdivergensi 2, sama dengan medan ⟨x, y⟩. Latihan: hitung divergensi F = ⟨x − 3, y + 4, z⟩.",
        "Pembahasan tidak membahas penskalaan peubah; bentuk itu diuji pada latihan Bab 16.",
        "Subbab ini memakai Subbab A dan pergeseran grafik Buku 02 Bab 3.",
        "Mengira pergeseran menambah konstanta pada divergensi, padahal turunannya hilang.",
        S3,
    ),
    s(
        "Aturan divergensi untuk medan radial terskala",
        "Pembaca mampu memakai aturan perkalian pada medan radial terskala, lalu memeriksa hasilnya.",
        ["Bentuk g(r) r", "Hasil yang memuat g dan turunannya", "Contoh g(r) = r²"],
        "Medan radial terskala berbentuk g(r) r dengan g fungsi jarak. Divergensinya memuat suku g dikali tiga ditambah suku "
        "turunan g dikali jarak.",
        "Pertama tuliskan komponennya, lalu turunkan dengan aturan hasil kali, kemudian sederhanakan hasilnya, misalnya "
        "g(r) = r².",
        "Contoh: medan r² r berdivergensi 3r² + 2r² = 5r². Latihan: hitung divergensi medan r r dengan cara yang sama.",
        "Pembahasan tidak membahas pembuktian umum aturan itu; aturan dipakai langsung pada contoh pangkat bulat.",
        "Subbab ini memakai Subbab B dan Subbab B Bab 4.",
        "Menghilangkan suku turunan g, sehingga hasilnya hanya tiga kali g.",
        S1,
    ),
    s(
        "Kasus batas: divergensi yang hanya bergantung satu peubah",
        "Pembaca mampu mengenali divergensi satu peubah, lalu menjelaskan pola sumbernya.",
        ["Rumus divergensi yang memuat satu peubah", "Pola sumber berupa lapisan sejajar", "Contoh F = ⟨x², 0, 0⟩"],
        "Sebagian medan memiliki divergensi yang hanya bergantung satu peubah sehingga pola sumbernya berupa lapisan sejajar. "
        "Bentuk itu memudahkan penggambaran sumber dan serapan.",
        "Pertama hitung divergensinya, lalu periksa peubah yang muncul, kemudian gambar lapisan sumbernya, misalnya "
        "F = ⟨x², 0, 0⟩.",
        "Contoh: F = ⟨x², 0, 0⟩ berdivergensi 2x sehingga lapisan sumbernya sejajar bidang yz. Latihan: tentukan lapisan sumber "
        "F = ⟨0, y², 0⟩.",
        "Pembahasan tidak membahas medan dengan divergensi dua peubah sekaligus; bentuk itu ada pada latihan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aturan divergensi.",
        "Menganggap divergensi satu peubah berarti medannya juga hanya satu komponen.",
        S2,
    ),
)

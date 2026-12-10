# -*- coding: utf-8 -*-
"""bab23_c09.py — Bab 9 Buku 23: Sifat dan Aturan Diferensiasi Curl."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 sifat curl."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 aturan curl."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Rules for Curl*."

BAB = bab(
    "Sifat dan Aturan Diferensiasi Curl",
    "Bab ini membahas sifat linear curl dan interaksinya dengan operasi medan lain.",
    "Tanpa pembuktian formal aturan hasil kali; aturan dipakai langsung pada contoh.",
    s(
        "Kelinearan curl",
        "Pembaca mampu memakai kelinearan curl, lalu memecah perhitungan medan gabungan.",
        ["curl(F + G) = curl F + curl G", "curl(cF) = c curl F", "Contoh dua medan bidang"],
        "Curl bersifat linear sehingga berlaku pada penjumlahan medan dan perkalian konstanta. Sifat itu memungkinkan perhitungan "
        "per suku tanpa menggabungkan medan lebih dahulu.",
        "Pertama pecah medannya, lalu hitung curl tiap suku, kemudian jumlahkan hasilnya, misalnya F = ⟨x, 0, 0⟩ dan "
        "G = ⟨0, y, 0⟩.",
        "Contoh: curl F + curl G untuk F = ⟨x, 0, 0⟩ dan G = ⟨0, y, 0⟩ adalah ⟨0, 0, 0⟩ + ⟨0, 0, 0⟩ = 0. Latihan: hitung "
        "curl(2F − 3G) untuk medan yang sama.",
        "Pembahasan tidak membahas curl hasil kali dua medan vektor; bentuk itu hanya disebut sebagai aturan tambahan.",
        "Subbab ini memakai curl Bab 6 dan kelinearan turunan Buku 16 Bab 2.",
        "Menukar urutan penjumlahan pada satu komponen, sehingga tandanya terbalik.",
        S1,
    ),
    s(
        "Aturan curl untuk medan bergantung satu peubah",
        "Pembaca mampu menurunkan curl medan satu peubah, lalu menjelaskan arah putar yang muncul.",
        ["Medan yang hanya memuat satu peubah", "Curl yang tetap pada satu arah", "Contoh F = ⟨0, x², 0⟩"],
        "Medan yang hanya bergantung satu peubah menghasilkan curl dengan satu komponen tetap. Bentuk itu dipakai sebagai "
        "pemeriksa cepat sebelum menghitung medan yang lebih rumit.",
        "Pertama periksa peubah yang muncul, lalu turunkan komponennya, kemudian tentukan sumbu putarnya, misalnya "
        "F = ⟨0, x², 0⟩.",
        "Contoh: F = ⟨0, x², 0⟩ memiliki curl ⟨0, 0, 2x⟩ yang bergantung x saja. Latihan: hitung curl F = ⟨0, 0, y³⟩.",
        "Pembahasan tidak membahas aturan hasil kali pada fungsi peubah tunggal; kasus itu dibahas pada Subbab berikutnya.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 6.",
        "Menganggap curl medan satu peubah selalu tetap, padahal nilainya dapat bergantung peubah itu.",
        S3,
    ),
    s(
        "Curl medan tergeser dan terskala",
        "Pembaca mampu menghitung curl medan tergeser, lalu menjelaskan pengaruh penskalaan.",
        ["Pergeseran yang tidak mengubah curl", "Penskalaan yang melipatgandakan curl", "Contoh F = ⟨x − 2, y + 1, 0⟩"],
        "Pergeseran peubah tidak mengubah curl, sedangkan penskalaan komponen melipatgandakan nilainya sesuai faktor skala. Kedua "
        "sifat itu dipakai untuk menyederhanakan perhitungan.",
        "Pertama tuliskan medan tergeser atau terskalanya, lalu hitung curl-nya, kemudian bandingkan dengan medan asalnya, misalnya "
        "F = ⟨x − 2, y + 1, 0⟩.",
        "Contoh: F = ⟨x − 2, y + 1, 0⟩ bercurl nol, sama dengan medan ⟨x, y, 0⟩. Latihan: hitung curl medan ⟨2x, 2y, 0⟩ yang "
        "komponennya diskalakan dua.",
        "Pembahasan tidak membahas penskalaan peubah bebas; contoh memakai penskalaan nilai komponen.",
        "Subbab ini memakai Subbab A dan pergeseran Buku 22 Bab 13.",
        "Menganggap pergeseran menambah konstanta pada curl, padahal turunannya hilang.",
        S3,
    ),
    s(
        "Urutan curl dan divergensi yang tidak dapat ditukar",
        "Pembaca mampu membedakan urutan kedua operator, lalu menjelaskan hasil yang berbeda jenis.",
        ["div curl F berupa skalar", "curl grad f berupa vektor", "Contoh f = x² y"],
        "Divergensi curl menghasilkan skalar, sedangkan curl gradien menghasilkan vektor. Kedua urutan itu tidak dapat ditukar "
        "karena jenis hasilnya berbeda.",
        "Pertama tentukan operator dalamnya, lalu hitung hasilnya, kemudian periksa jenis hasilnya, misalnya f = x² y.",
        "Contoh: curl grad f untuk f = x² y adalah ⟨0, 0, 0⟩ karena gradiennya ⟨2x y, x², 0⟩ bercurl nol. Latihan: hitung "
        "div curl untuk F = ⟨0, 0, x y⟩.",
        "Pembahasan tidak membahas bukti identitas kedua urutan; buktinya ada pada Bab 10.",
        "Subbab ini memakai Subbab A dan operator divergensi Bab 2.",
        "Menganggap kedua urutan memberi hasil yang sama karena notasinya mirip.",
        S1,
    ),
    s(
        "Kasus batas: aturan yang gagal pada medan tidak halus",
        "Pembaca mampu mengenali medan tidak halus, lalu menjelaskan mengapa aturan curl tidak berlaku.",
        ["Titik dengan turunan yang tidak ada", "Medan dengan komponen bernilai mutlak", "Contoh F = ⟨|x|, 0, 0⟩"],
        "Aturan curl memerlukan komponen yang dapat diturunkan. Pada medan dengan komponen bernilai mutlak, turunannya tidak ada di "
        "titik sudut sehingga curl tidak terdefinisi di sana.",
        "Pertama periksa kehalusan komponennya, lalu cari titik sudutnya, kemudian tentukan daerah berlakunya aturan, misalnya "
        "F = ⟨|x|, 0, 0⟩.",
        "Contoh: F = ⟨|x|, 0, 0⟩ tidak memiliki turunan di x = 0 sehingga curl hanya terdefinisi untuk x bukan nol. Latihan: "
        "periksa F = ⟨|y|, 0, 0⟩.",
        "Pembahasan tidak membahas turunan lemah; medan yang dipakai selalu halus kecuali pada contoh batas ini.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian aturan curl.",
        "Menerapkan aturan curl pada titik sudut, sehingga hasilnya tidak bermakna.",
        S2,
    ),
)

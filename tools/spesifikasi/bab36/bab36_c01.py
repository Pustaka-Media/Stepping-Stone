# -*- coding: utf-8 -*-
"""bab36_c01.py — Bab 1 Buku 36: Pengantar PDB Orde Tinggi dan Teknik Pengurangan Orde."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 persamaan linear orde dua dan pengurangan orde."
S2 = "Paul's Online Math Notes, *Differential Equations — Reduction of Order*, teknik pengurangan orde."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 catatan orde tinggi dan syarat awalnya."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Second Order ODEs*, pengurangan orde dan struktur solusi."

BAB = bab(
    "Pengantar PDB Orde Tinggi dan Teknik Pengurangan Orde",
    "Bab ini memperkenalkan persamaan diferensial linear orde tinggi, menjelaskan struktur solusinya, lalu melatih teknik "
    "pengurangan orde ketika satu solusi sudah diketahui.",
    "Pembahasan dibatasi pada persamaan linear. Persamaan tak linear orde tinggi hanya disinggung sebagai batas cakupan dan "
    "tidak diselesaikan.",
    s(
        "Struktur solusi persamaan linear orde dua",
        "Pembaca mampu menjelaskan mengapa solusi umum persamaan linear orde dua memuat dua konstanta.",
        ["Solusi homogen", "Solusi khusus", "Penjumlahan keduanya"],
        "Solusi umum persamaan linear tak homogen adalah jumlah solusi homogen dan satu solusi khusus. Solusi homogen memuat "
        "dua konstanta karena persamaannya berorde dua.",
        "Selesaikan persamaan homogennya, cari satu solusi khusus, lalu jumlahkan keduanya.",
        "Contoh: y'' + y = 0 memiliki solusi homogen dengan dua konstanta, yaitu c₁ cos t + c₂ sin t. Latihan: sebutkan bentuk "
        "solusi umum y'' + 4y = 0.",
        "Pembahasan tidak membahas bukti kelengkapan solusi; struktur diterima sebagai sifat persamaan linear.",
        "Subbab ini melanjutkan PDB orde satu Buku 35 dan membuka struktur orde tinggi.",
        "Mencari solusi khusus lebih dahulu lalu lupa menambahkan solusi homogennya.",
        S4,
    ),
    s(
        "Persamaan homogen dan prinsip superposisi",
        "Pembaca mampu menerapkan prinsip superposisi pada persamaan homogen.",
        ["Jumlah dua solusi", "Kelipatan solusi", "Kebebasan linear"],
        "Pada persamaan homogen, jumlah dua solusi dan kelipatan suatu solusi juga merupakan solusi. Karena itu seluruh solusi "
        "dapat disusun dari dua solusi bebas linear.",
        "Periksa persamaan homogennya, ambil dua solusi, susun kombinasinya, lalu periksa kebebasan linearnya.",
        "Contoh: cos t dan sin t keduanya solusi y'' + y = 0 sehingga kombinasinya juga solusi. Latihan: periksa apakah e^{t} "
        "dan e^{2t} bebas linear.",
        "Pembahasan tidak memakai determinan Wronski secara formal; pemeriksaan kebebasan dilakukan lewat nisbah.",
        "Subbab ini melanjutkan Subbab A dan menjadi dasar pembentukan solusi umum.",
        "Menjumlahkan solusi dari dua persamaan berbeda lalu menganggapnya solusi.",
        S1,
    ),
    s(
        "Pengurangan orde dengan satu solusi diketahui",
        "Pembaca mampu memakai satu solusi yang diketahui untuk menurunkan orde persamaan.",
        ["Substitusi y = u y₁", "Persamaan untuk u", "Penurunan orde"],
        "Bila satu solusi y₁ diketahui, substitusi y = u y₁ mengubah persamaan menjadi persamaan orde satu untuk u'. Dengan "
        "demikian orde persamaan turun satu.",
        "Substitusikan y = u y₁, sederhanakan, selesaikan persamaan untuk u', lalu integrasikan untuk memperoleh solusi kedua.",
        "Contoh: pada t²y'' − 2y = 0 dengan y₁ = t², substitusi y = u t² menurunkan orde menjadi persamaan untuk u'. Latihan: "
        "kerjakan substitusi itu sampai selesai.",
        "Pembahasan tidak membahas pemilihan solusi y₁; solusi pertama dianggap sudah diketahui.",
        "Subbab ini melanjutkan Subbab B dan menjadi teknik utama bab ini.",
        "Mensubstitusikan y = u y₁ tanpa menghitung turunan keduanya secara lengkap.",
        S2,
    ),
    s(
        "Rumus solusi kedua secara ringkas",
        "Pembaca mampu memakai rumus solusi kedua yang memuat integral faktor.",
        ["Rumus dengan integral", "Faktor bobot", "Pemeriksaan hasil"],
        "Solusi kedua dapat ditulis sebagai y₁ dikali integral dari faktor bobot yang bergantung pada koefisien persamaan. "
        "Rumus itu mempercepat pekerjaan bila koefisiennya sederhana.",
        "Tentukan y₁, susun faktor bobotnya, integralkan, lalu kalikan dengan y₁ dan periksa hasilnya.",
        "Contoh: untuk y'' − y = 0 dengan y₁ = e^{t}, solusi keduanya e^{−t}. Latihan: tentukan solusi kedua untuk y'' − 4y = 0.",
        "Pembahasan tidak menurunkan rumus secara penuh; pemakaiannya yang dilatih.",
        "Subbab ini melanjutkan Subbab C dan menjadi jalan pintas perhitungan.",
        "Menghilangkan faktor y₁ di depan integral sehingga solusi keduanya hilang.",
        S3,
    ),
    s(
        "Menyusun solusi umum orde dua",
        "Pembaca mampu menyusun solusi umum dari dua solusi bebas linear.",
        ["Kombinasi linear", "Dua konstanta", "Penerapan syarat awal"],
        "Solusi umum orde dua adalah kombinasi linear dua solusi bebas linear dengan dua konstanta. Kedua konstanta ditentukan "
        "dari dua syarat awal, yaitu nilai fungsi dan nilai turunannya.",
        "Tentukan dua solusi bebas, susun kombinasinya, lalu tentukan kedua konstanta dari syarat awal.",
        "Contoh: y = c₁ cos t + c₂ sin t dengan y(0) = 1 dan y'(0) = 0 memberi c₁ = 1 dan c₂ = 0. Latihan: tentukan konstanta "
        "untuk y(0) = 0 dan y'(0) = 2.",
        "Pembahasan tidak membahas syarat batas di dua titik berbeda; syarat awal di satu titik dipakai.",
        "Subbab ini menutup Bab 1 dan menyambung ke persamaan karakteristik Bab 2.",
        "Menentukan dua konstanta dari satu syarat awal sehingga solusinya belum tertentu.",
        S1,
    ),
)

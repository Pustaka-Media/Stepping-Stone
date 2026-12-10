# -*- coding: utf-8 -*-
"""bab37_c04.py — Bab 4 Buku 37: Penyelesaian Eksak Sederhana: Substitusi dan Eliminasi."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Solving Systems by Elimination*, penyelesaian lewat penghapusan peubah."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan sistem kecil."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan penyelesaian sistem sederhana."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Elimination*, penghapusan peubah pada sistem dua persamaan."

BAB = bab(
    "Penyelesaian Eksak Sederhana: Substitusi dan Eliminasi",
    "Bab ini menyelesaikan sistem kecil melalui penggantian dan penghapusan peubah, yaitu cara yang tidak menuntut nilai "
    "karakteristik.",
    "Pembahasan dibatasi pada sistem linear dua persamaan berkoefisien tetap dan sistem yang dapat direduksi menjadi satu "
    "persamaan orde dua.",
    s(
        "Penyelesaian dengan substitusi",
        "Pembaca mampu menyelesaikan sistem dua persamaan dengan substitusi.",
        ["Nyatakan satu peubah", "Substitusi ke persamaan lain", "Selesaikan persamaan tunggal"],
        "Substitusi dilakukan dengan menyatakan satu peubah dari satu persamaan, lalu memasukkannya ke persamaan lainnya. Hasil "
        "akhirnya berupa satu persamaan tunggal yang lebih mudah diselesaikan.",
        "Nyatakan satu peubah, substitusikan, selesaikan persamaan tunggalnya, lalu kembalikan ke peubah semula.",
        "Contoh: dari x' = y dan y' = −x diperoleh x'' = −x sehingga x = c₁ cos t + c₂ sin t. Latihan: selesaikan x' = 2y dan "
        "y' = 2x dengan cara yang sama.",
        "Pembahasan tidak membahas sistem dengan koefisien bergantung waktu; koefisien tetap dipakai.",
        "Subbab ini melanjutkan formulasi Bab 3 dan menjadi cara penyelesaian pertama.",
        "Mensubstitusikan hasil tanpa menurunkan kembali sehingga turunan keduanya hilang.",
        S4,
    ),
    s(
        "Penyelesaian dengan eliminasi",
        "Pembaca mampu menyelesaikan sistem dua persamaan dengan eliminasi.",
        ["Turunkan satu persamaan", "Hapus peubah lain", "Persamaan orde dua"],
        "Eliminasi dilakukan dengan menurunkan satu persamaan lalu memakainya untuk menghapus peubah lainnya. Hasilnya berupa "
        "satu persamaan orde dua untuk peubah yang tersisa.",
        "Turunkan satu persamaan, hapus peubah lainnya, selesaikan persamaan orde duanya, lalu tentukan peubah kedua.",
        "Contoh: sistem x' = x + 2y dan y' = 3x + 2y tereduksi menjadi persamaan orde dua dengan akar −1 dan 4. Latihan: "
        "kerjakan eliminasi pada sistem x' = y dan y' = x.",
        "Pembahasan tidak membahas sistem berpersamaan tiga; dua persamaan dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi cara penyelesaian kedua.",
        "Menghapus peubah tanpa menurunkan persamaannya sehingga orde persamaan tidak naik.",
        S1,
    ),
    s(
        "Memulihkan peubah kedua",
        "Pembaca mampu memulihkan peubah kedua setelah satu peubah diperoleh.",
        ["Gunakan persamaan asal", "Konstanta bersama", "Pemeriksaan"],
        "Setelah satu peubah diperoleh, peubah kedua dipulihkan dari persamaan aslinya. Konstanta integrasi yang muncul di sini "
        "harus konsisten dengan konstanta yang sudah ada.",
        "Ambil persamaan asal yang paling sederhana, substitusikan peubah pertama, lalu tentukan peubah keduanya tanpa "
        "menambah konstanta baru yang berlebihan.",
        "Contoh: dari x = c₁e^{−t} + c₂e^{4t} diperoleh y yang memuat konstanta yang sama. Latihan: pulihkan y untuk sistem "
        "x' = y dan y' = x.",
        "Pembahasan tidak membahas kasus yang menuntut turunan tambahan; persamaan asal dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi langkah penutup.",
        "Menambahkan konstanta baru saat memulihkan peubah kedua sehingga jumlah konstanta melebihi orde sistemnya.",
        S3,
    ),
    s(
        "Sistem yang mudah dipisah",
        "Pembaca mampu mengenali sistem yang dapat diselesaikan tanpa eliminasi.",
        ["Persamaan terpisah", "Penyelesaian berurutan", "Substitusi balik"],
        "Sebagian sistem memuat satu persamaan yang hanya bergantung pada satu peubah sehingga dapat diselesaikan lebih dahulu. "
        "Hasilnya disubstitusikan ke persamaan lainnya.",
        "Periksa apakah ada persamaan yang terpisah, selesaikan lebih dahulu, lalu substitusikan hasilnya.",
        "Contoh: sistem x' = −x dan y' = x − y diselesaikan dari persamaan pertama. Latihan: selesaikan x' = 0 dan y' = x.",
        "Pembahasan tidak membahas sistem yang terpisah sebagian; satu persamaan terpisah dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi jalan pintas.",
        "Menjalankan eliminasi pada sistem yang sebenarnya sudah terpisah sehingga langkahnya berlebihan.",
        S2,
    ),
    s(
        "Batas cara substitusi dan eliminasi",
        "Pembaca mampu menjelaskan batas cara substitusi dan eliminasi.",
        ["Terbatas pada dua persamaan", "Koefisien tetap", "Pilihan cara lain"],
        "Cara substitusi dan eliminasi mudah dipakai pada dua persamaan berkoefisien tetap, tetapi menjadi berbelit untuk tiga "
        "persamaan atau lebih. Untuk sistem semacam itu, pendekatan nilai karakteristik dipakai pada Bab 9 dan Bab 10.",
        "Hitung jumlah persamaannya, periksa koefisiennya, lalu pilih cara yang sesuai dengan batas itu.",
        "Contoh: sistem tiga persamaan lebih baik diselesaikan dengan nilai karakteristik daripada eliminasi berulang. Latihan: "
        "tentukan cara untuk sistem empat persamaan.",
        "Pembahasan tidak mengajarkan nilai karakteristik pada bab ini; hanya arah pemilihannya yang ditandai.",
        "Subbab ini menutup Bab 4 dan menyambung ke bidang fase Bab 5.",
        "Memaksakan eliminasi pada sistem besar sehingga kekeliruan aljabarnya menumpuk.",
        S4,
    ),
)

# -*- coding: utf-8 -*-
"""bab40_c17.py — Bab 17 Buku 40: Peta Keputusan: Model Diskret, Kontinu, atau Numerik."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan pemilihan pendekatan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan pendekatan numerik."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Choosing a Model Type*, peta keputusan model."
S4 = "Paul's Online Math Notes, *Calculus — Numerical Methods*, pengantar pendekatan numerik."

BAB = bab(
    "Peta Keputusan: Model Diskret, Kontinu, atau Numerik",
    "Bab ini menyusun kriteria pemilihan bentuk model dan cara penyelesaiannya berdasarkan data yang tersedia dan tujuan yang "
    "hendak dicapai.",
    "Pembahasan bersifat pemetaan keputusan. Teknik numerik rinci hanya dirujuk beserta buku asalnya, bukan diturunkan.",
    s(
        "Tiga pilihan bentuk model",
        "Pembaca mampu membandingkan tiga pilihan bentuk model.",
        ["Diskret", "Kontinu", "Numerik"],
        "Model diskret memakai langkah, model kontinu memakai fungsi malar, dan pendekatan numerik memberi hampiran ketika "
        "penyelesaian eksak sulit diperoleh. Ketiganya dapat dipakai pada masalah yang sama dengan ketelitian berbeda.",
        "Bandingkan ketiga pilihan itu pada satu masalah, lalu catat kelebihan dan kekurangannya.",
        "Contoh: model tangki dapat diselesaikan eksak secara kontinu atau dihampiri langkah demi langkah secara numerik. Latihan: "
        "bandingkan ketiganya untuk model tabungan.",
        "Pembahasan tidak membahas perbandingan galat secara kuantitatif; gambaran pilihan dipakai.",
        "Subbab ini melanjutkan pilihan model Bab 12 dan menjadi kerangka bab.",
        "Menganggap satu bentuk model selalu paling baik untuk semua masalah.",
        S3,
    ),
    s(
        "Kriteria berdasarkan data",
        "Pembaca mampu memilih bentuk model berdasarkan data yang tersedia.",
        ["Jumlah data", "Selang data", "Ketelitian"],
        "Data yang sedikit dan berjarak lebar lebih wajar dipakai dengan model sederhana, sedangkan data rapat dan banyak "
        "memungkinkan model yang lebih rinci. Ketelitian data juga membatasi pilihan.",
        "Periksa jumlah dan kerapatan datanya, periksa ketelitiannya, lalu pilih bentuk yang sesuai.",
        "Contoh: tiga titik data tidak mendukung model dengan lima parameter. Latihan: pilih bentuk model untuk lima data berjarak "
        "lebar.",
        "Pembahasan tidak membahas pencocokan dengan banyak parameter; kewajaran jumlah parameter dipakai.",
        "Subbab ini melanjutkan Subbab A dan pembacaan data Bab 8.",
        "Memilih model dengan parameter lebih banyak daripada datanya.",
        S1,
    ),
    s(
        "Kriteria berdasarkan tujuan",
        "Pembaca mampu memilih bentuk model berdasarkan tujuan yang hendak dicapai.",
        ["Perkiraan nilai", "Pemahaman perilaku", "Keputusan"],
        "Tujuan perkiraan nilai menuntut ketelitian angka, tujuan pemahaman perilaku menuntut bentuk yang mudah ditafsirkan, dan "
        "tujuan keputusan menuntut perbandingan pilihan yang jelas.",
        "Rumuskan tujuannya, tentukan tuntutannya, lalu pilih bentuk model yang memenuhinya.",
        "Contoh: memahami kestabilan tangki cukup dengan model kontinu sederhana tanpa penyelesaian numerik. Latihan: tentukan "
        "bentuk model untuk tujuan keputusan pada model biaya.",
        "Pembahasan tidak membahas keputusan dengan banyak kriteria; satu tujuan dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi kriteria kedua.",
        "Memilih model paling rinci meskipun tujuannya hanya memahami perilaku umum.",
        S4,
    ),
    s(
        "Menentukan cara penyelesaian",
        "Pembaca mampu menentukan cara penyelesaian yang sesuai bagi model terpilih.",
        ["Penyelesaian eksak", "Pendekatan numerik", "Pemeriksaan silang"],
        "Penyelesaian eksak dipilih bila bentuk modelnya sederhana, sedangkan pendekatan numerik dipilih bila bentuknya sulit "
        "diselesaikan. Keduanya diperiksa silang pada kasus yang dapat dihitung dua cara.",
        "Periksa bentuk modelnya, tentukan cara penyelesaiannya, lalu periksa hasilnya dengan cara lain bila mungkin.",
        "Contoh: model tangki dengan laju sebanding dapat diselesaikan eksak dan diperiksa dengan langkah numerik. Latihan: tentukan "
        "cara penyelesaian untuk model periodik.",
        "Pembahasan tidak membahas metode numerik tertentu; rujukan ke buku asalnya dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi langkah terakhir peta.",
        "Memakai hasil numerik tanpa pemeriksaan silang sehingga kekeliruannya tidak terdeteksi.",
        S2,
    ),
    s(
        "Menyusun tabel keputusan",
        "Pembaca mampu menyusun tabel keputusan model.",
        ["Kondisi masukan", "Pilihan model", "Alasan"],
        "Tabel keputusan memuat kondisi masukan seperti jumlah data dan tujuan, pilihan model yang disarankan, dan alasan "
        "pemilihannya. Tabel itu memudahkan pemilihan pada masalah baru.",
        "Susun baris kondisinya, isi pilihan modelnya, lalu tuliskan alasannya.",
        "Contoh: kondisi tiga data dengan tujuan perkiraan menyarankan model satu parameter. Latihan: lengkapi tabel untuk kondisi "
        "data rapat dan tujuan keputusan.",
        "Pembahasan tidak membahas tabel keputusan yang sangat rinci; kondisi utama dipakai.",
        "Subbab ini menutup Bab 17 dan menyambung ke latihan formulasi Bab 18.",
        "Menyusun tabel tanpa alasan sehingga pilihannya tidak dapat dipertanggungjawabkan.",
        S3,
    ),
)

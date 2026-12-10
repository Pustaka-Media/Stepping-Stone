# -*- coding: utf-8 -*-
"""bab33_c08.py — Bab 8 Buku 33: Galat Pembulatan dan Galat Pemotongan dalam Integrasi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.7 taksiran galat integrasi."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 batas galat aturan trapesium dan Simpson."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Integration*, sumber galat pembulatan pada penjumlahan panjang."
S4 = "Paul's Online Math Notes, *Calculus II — Approximating Integrals*, contoh batas galat dengan turunan kedua dan keempat."

BAB = bab(
    "Galat Pembulatan dan Galat Pemotongan dalam Integrasi",
    "Bab ini memisahkan dua sumber galat pada integrasi numerik, yaitu galat pemotongan yang berasal dari rumus hampiran "
    "dan galat pembulatan yang berasal dari penyimpanan angka.",
    "Rumus batas galat dipakai sebagai alat taksir, bukan dibuktikan. Turunan yang muncul dalam rumus diambil nilai "
    "maksimumnya pada selang integrasi.",
    s(
        "Dua sumber galat pada satu taksiran",
        "Pembaca mampu memisahkan galat pemotongan dan galat pembulatan pada satu perhitungan integral.",
        ["Asal galat pemotongan", "Asal galat pembulatan", "Arah pengaruh langkah"],
        "Galat pemotongan menyusut ketika langkah diperkecil, sedangkan galat pembulatan cenderung membesar karena jumlah "
        "penjumlahan bertambah. Keduanya bekerja berlawanan arah.",
        "Hitung taksiran pada beberapa lebar langkah, amati galat total, lalu tentukan lebar tempat galat total terkecil.",
        "Contoh: pada trapesium, galat pemotongan n = 4 sebesar 0,00384. Latihan: jelaskan apa yang terjadi bila langkah "
        "diperhalus sampai 10⁻⁸.",
        "Pembahasan tidak membahas aritmetika mesin secara rinci; galat pembulatan ditaksir secara kasar.",
        "Subbab ini melanjutkan aturan trapesium dan Simpson Bab 6 sampai Bab 7.",
        "Menganggap pengecilan langkah selalu memperkecil galat total.",
        S3,
    ),
    s(
        "Batas galat trapesium dengan turunan kedua",
        "Pembaca mampu memakai batas galat trapesium yang memuat turunan kedua.",
        ["Rumus batas galat", "Nilai maksimum turunan kedua", "Pengaruh n kuadrat"],
        "Batas galat trapesium sebanding dengan panjang selang, kuadrat lebar langkah, dan nilai maksimum turunan kedua. "
        "Karena bergantung pada n kuadrat, penggandaan n memperkecil batas sekitar empat kali.",
        "Tentukan turunan kedua, cari nilai maksimumnya pada selang, masukkan ke rumus, lalu selesaikan untuk n bila batas "
        "yang diminta diketahui.",
        "Contoh: untuk ∫ dari 0 sampai 1 e^{−x²} dx dengan n = 4, batas galatnya 0,01042 sedangkan galat sebenarnya "
        "0,00384. Latihan: hitung batas itu untuk n = 8.",
        "Pembahasan tidak menurunkan rumus batas galat; rumus dipakai langsung dengan turunan maksimum.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat taksir utama trapesium.",
        "Memakai turunan kedua di titik ujung saja, padahal yang diperlukan nilai maksimumnya.",
        S2,
    ),
    s(
        "Batas galat Simpson dengan turunan keempat",
        "Pembaca mampu memakai batas galat Simpson yang memuat turunan keempat.",
        ["Turunan keempat", "Pengaruh n pangkat empat", "Perbandingan dengan trapesium"],
        "Batas galat Simpson memuat turunan keempat dan bergantung pada n pangkat empat, sehingga penyusutannya jauh lebih "
        "cepat daripada trapesium. Turunan keempat yang besar memperkecil keunggulan itu.",
        "Hitung turunan keempat, cari maksimumnya, masukkan ke rumus batas, lalu bandingkan dengan batas trapesium.",
        "Contoh: pada e^{−x²} dengan n = 4, batas galat Simpson 0,0002604 sedangkan galat sebenarnya 0,0000312. Latihan: "
        "hitung batas untuk n = 8.",
        "Pembahasan tidak membahas kasus turunan keempat tak terbatas; fungsi dianggap cukup mulus.",
        "Subbab ini melanjutkan Subbab B dan melengkapi pasangan batas galat.",
        "Memakai rumus batas Simpson untuk n ganjil yang tidak sah.",
        S4,
    ),
    s(
        "Menentukan jumlah subselang dari batas galat",
        "Pembaca mampu menentukan jumlah subselang terkecil yang memenuhi ketelitian yang diminta.",
        ["Penyelesaian pertidaksamaan", "Pembulatan ke atas", "Syarat genap untuk Simpson"],
        "Jumlah subselang diperoleh dengan menyelesaikan pertidaksamaan batas galat lebih kecil dari toleransi. Hasilnya "
        "dibulatkan ke atas, dan untuk Simpson dibulatkan lagi ke bilangan genap.",
        "Susun pertidaksamaan, selesaikan untuk n, bulatkan ke atas, lalu sesuaikan dengan syarat genap.",
        "Contoh: menuntut galat trapesium di bawah 10⁻⁴ pada e^{−x²} memerlukan n = 41. Latihan: hitung n untuk toleransi "
        "10⁻⁵.",
        "Pembahasan tidak membahas pemilihan n yang jauh lebih besar dari kebutuhan; nilai terkecil yang memenuhi dipakai.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi penerapan praktisnya.",
        "Membulatkan ke bawah sehingga batas galat justru terlampaui.",
        S1,
    ),
    s(
        "Ketika galat pembulatan mendominasi",
        "Pembaca mampu mengenali keadaan ketika galat pembulatan menjadi lebih besar daripada galat pemotongan.",
        ["Jumlah penjumlahan besar", "Selisih bilangan hampir sama", "Batas praktis langkah"],
        "Galat pembulatan mendominasi ketika langkah sangat halus sehingga penjumlahannya sangat banyak, atau ketika nilai "
        "fungsi saling meniadakan. Pada keadaan itu, memperhalus langkah tidak lagi menolong.",
        "Amati apakah hasil berhenti membaik ketika langkah diperhalus, periksa orde nilainya, lalu hentikan penghalusan.",
        "Contoh: hasil trapesium dengan langkah 10⁻⁸ pada fungsi bernilai sekitar 1 memberi galat pembulatan orde 10⁻⁸ kali "
        "jumlah suku. Latihan: jelaskan mengapa hasilnya dapat berhenti membaik.",
        "Pembahasan tidak membahas analisis galat mesin secara mendalam; gejala praktisnya yang dibahas.",
        "Subbab ini melanjutkan Subbab D dan menjadi peringatan penutup.",
        "Terus memperhalus langkah setelah hasil berhenti berubah secara berarti.",
        S3,
    ),
)

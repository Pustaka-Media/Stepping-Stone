# -*- coding: utf-8 -*-
"""bab36_c05.py — Bab 5 Buku 36: Metode Koefisien Tak Tentu: Gaya Polinomial."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Undetermined Coefficients*, tebakan untuk gaya polinomial."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 metode koefisien tak tentu."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 solusi khusus untuk gaya polinomial."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Forced Second Order ODEs*, tebakan polinomial dan pengaruh akar nol."

BAB = bab(
    "Metode Koefisien Tak Tentu: Gaya Polinomial",
    "Bab ini memperkenalkan metode koefisien tak tentu untuk persamaan tak homogen dengan gaya berupa polinomial, termasuk "
    "keharusan mengalikan tebakan dengan t ketika gaya itu menyerupai solusi homogen.",
    "Pembahasan dibatasi pada koefisien tetap dan gaya polinomial. Gaya eksponen dan trigonometri dibahas pada Bab 6.",
    s(
        "Gagasan menebak bentuk solusi khusus",
        "Pembaca mampu menjelaskan gagasan metode koefisien tak tentu.",
        ["Bentuk tebakan", "Koefisien belum diketahui", "Pencocokan koefisien"],
        "Metode ini menebak bentuk solusi khusus dengan koefisien yang belum diketahui, lalu mensubstitusikannya ke persamaan. "
        "Koefisien ditentukan dengan mencocokkan suku sejenis di kedua ruas.",
        "Tebak bentuk sesuai gaya, substitusikan, cocokkan koefisien, lalu tulis solusi khususnya.",
        "Contoh: untuk gaya 3e^{5t} ditebak bentuk Ae^{5t} dan diperoleh A = −3/7 pada persamaan y'' − 4y' − 12y = 3e^{5t}. "
        "Latihan: tebak bentuk untuk gaya 4t.",
        "Pembahasan tidak membahas alasan kebenaran metode; pemakaiannya yang dilatih.",
        "Subbab ini melanjutkan solusi homogen Bab 2 sampai Bab 4 dan membuka persamaan tak homogen.",
        "Menebak bentuk yang tidak memuat semua pangkat sehingga koefisiennya tidak dapat ditentukan.",
        S1,
    ),
    s(
        "Tebakan untuk gaya polinomial",
        "Pembaca mampu menyusun tebakan lengkap untuk gaya polinomial.",
        ["Derajat tertinggi", "Semua pangkat ikut", "Koefisien tak tentu"],
        "Tebakan untuk gaya polinomial harus memuat semua pangkat sampai derajat tertingginya, meskipun gaya aslinya tidak "
        "memuat sebagian pangkat itu. Kelengkapan tebakan diperlukan agar pencocokan koefisien berhasil.",
        "Tentukan derajat gaya, tulis tebakan dengan semua pangkat, substitusikan, lalu cocokkan koefisiennya.",
        "Gaya 4t ditebak dengan At + B, bukan hanya At. Latihan: susun tebakan untuk gaya t² − 1.",
        "Pembahasan tidak membahas gaya polinomial berderajat sangat tinggi; derajat sampai tiga dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi aturan penting metode.",
        "Menebak hanya suku yang muncul pada gaya sehingga pencocokan gagal.",
        S2,
    ),
    s(
        "Tebakan yang perlu dikalikan t",
        "Pembaca mampu mengenali keadaan yang menuntut tebakan dikalikan t.",
        ["Gaya menyerupai solusi homogen", "Perkalian dengan t", "Pemeriksaan hasil"],
        "Bila bentuk tebakan sudah muncul sebagai solusi homogen, tebakan itu dikalikan t agar tidak lenyap saat "
        "disubstitusikan. Bila masih muncul, perkalian diulang sesuai pangkat kebersamaannya.",
        "Periksa apakah bentuk tebakan muncul pada solusi homogen, bila ya kalikan dengan t, lalu substitusikan dan cocokkan.",
        "Contoh: gaya konstan pada persamaan yang solusi homogennya memuat konstanta menuntut tebakan At. Latihan: tentukan "
        "tebakan untuk gaya t pada y'' − y = t.",
        "Pembahasan tidak membahas perkalian berulang lebih dari dua kali; contoh dibatasi pada satu pengulangan.",
        "Subbab ini melanjutkan Subbab B dan menjadi kekeliruan yang paling sering terjadi.",
        "Tetap memakai tebakan semula sehingga substitusi menghasilkan persamaan yang mustahil.",
        S3,
    ),
    s(
        "Mencocokkan koefisien dan menyusun solusi lengkap",
        "Pembaca mampu mencocokkan koefisien dan menyusun solusi lengkap dengan syarat awal.",
        ["Pencocokan suku", "Solusi lengkap", "Dua syarat awal"],
        "Setelah koefisien tebakan ditentukan, solusi lengkap diperoleh dengan menambahkan solusi homogen. Syarat awal "
        "diterapkan pada solusi lengkap itu, bukan pada solusi homogennya saja.",
        "Tentukan koefisien, jumlahkan dengan solusi homogen, terapkan syarat awal, lalu tulis jawabannya.",
        "Persamaan y'' − 4y' − 12y = 3e^{5t} memberi y = c₁e^{−2t} + c₂e^{6t} − (3/7)e^{5t}. Latihan: tentukan konstanta "
        "untuk y(0) = 1 dan y'(0) = 0.",
        "Pembahasan tidak membahas gaya yang berubah terhadap waktu; gaya dianggap tetap bentuknya.",
        "Subbab ini melanjutkan Subbab A sampai C serta menjadi penyelesaian lengkap.",
        "Menerapkan syarat awal pada solusi homogen sebelum solusi khusus ditambahkan.",
        S4,
    ),
    s(
        "Memeriksa solusi khusus",
        "Pembaca mampu memeriksa solusi khusus dengan substitusi.",
        ["Substitusi ke persamaan", "Pemeriksaan koefisien", "Kesalahan tanda"],
        "Solusi khusus diperiksa dengan mensubstitusikannya ke persamaan tak homogen. Bila ruas kanan tidak sesuai gaya yang "
        "diberikan, ada kekeliruan pada koefisien atau pada tebakan.",
        "Substitusikan solusi khusus, sederhanakan, bandingkan dengan gaya, lalu telusuri kekeliruan bila tidak sesuai.",
        "Solusi khusus y = −(3/7)e^{5t} memberi ruas kiri 3e^{5t} sehingga jawabannya benar. Latihan: periksa solusi khusus "
        "untuk gaya 4t.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini menutup Bab 5 dan menyambung ke gaya eksponen dan trigonometri Bab 6.",
        "Memeriksa solusi khusus pada persamaan homogennya sehingga hasilnya selalu nol.",
        S2,
    ),
)

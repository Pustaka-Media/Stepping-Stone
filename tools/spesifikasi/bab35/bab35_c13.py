# -*- coding: utf-8 -*-
"""bab35_c13.py — Bab 13 Buku 35: PDB Tanpa Salah Satu Peubah (Kasus Khusus)."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Substitutions*, persamaan autonom dan penggantian peubah."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 persamaan autonom dan perilakunya."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 penyelesaian persamaan yang tidak memuat peubah bebas."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, persamaan autonom dan penyelesaian implisitnya."

BAB = bab(
    "PDB Tanpa Salah Satu Peubah (Kasus Khusus)",
    "Bab ini membahas dua bentuk khusus yang lebih mudah diselesaikan: persamaan yang tidak memuat peubah bebas dan "
    "persamaan yang tidak memuat peubah tak bebas.",
    "Pembahasan dibatasi pada orde satu. Bentuk khusus pada orde dua menjadi urusan Buku 36 dan tidak dibahas di sini.",
    s(
        "Persamaan yang tidak memuat peubah bebas",
        "Pembaca mampu mengenali persamaan autonom dan menyelesaikannya dengan pemisahan peubah.",
        ["Bentuk y′ = f(y)", "Pemisahan langsung", "Bentuk implisit"],
        "Persamaan yang tidak memuat t berbentuk y' = f(y) sehingga dapat dipisah langsung menjadi dy/f(y) = dt. "
        "Penyelesaiannya sering berbentuk implisit.",
        "Kenali ketiadaan t, pisahkan peubah, integrasikan kedua ruas, lalu tata hasilnya.",
        "Contoh: y' = 1 − y dapat ditulis dy/(1 − y) = dt sehingga jawabannya −ln|1 − y| = t + C. Latihan: selesaikan "
        "y' = y(2 − y).",
        "Pembahasan tidak membahas persamaan autonom orde dua; hanya orde satu yang dipakai.",
        "Subbab ini melanjutkan pemisahan peubah Bab 12 dan menjadi kasus khusus pertama.",
        "Memasukkan t ke dalam f(y) padahal persamaan itu tidak memuatnya.",
        S4,
    ),
    s(
        "Keseimbangan pada persamaan autonom",
        "Pembaca mampu menentukan keseimbangan dan perilaku jangka panjang persamaan autonom.",
        ["Titik f(y) = 0", "Tanda f", "Perilaku menuju atau menjauh"],
        "Pada persamaan autonom, titik tempat f(y) = 0 memberi solusi konstan. Tanda f di antara titik itu menentukan apakah "
        "solusi bergerak menuju atau menjauh dari titik keseimbangan.",
        "Cari titik nol f, bagi garis bilangan menurut titik itu, periksa tanda f, lalu simpulkan arah geraknya.",
        "Contoh: y' = y(1 − y) memiliki keseimbangan di 0 dan 1; di antara keduanya f positif sehingga solusinya naik menuju "
        "1. Latihan: tentukan arah gerak untuk y di atas 1.",
        "Pembahasan tidak memakai uji kestabilan formal; pemeriksaan tanda dipakai.",
        "Subbab ini melanjutkan model logistik Bab 4 dan Subbab A.",
        "Menganggap setiap titik nol f merupakan keseimbangan stabil.",
        S2,
    ),
    s(
        "Persamaan yang tidak memuat peubah tak bebas",
        "Pembaca mampu menyelesaikan persamaan yang tidak memuat y secara langsung.",
        ["Bentuk y′ = g(t)", "Integrasi langsung", "Konstanta"],
        "Persamaan yang tidak memuat y berbentuk y' = g(t) sehingga penyelesaiannya hanya integrasi langsung terhadap t. "
        "Konstanta ditentukan dari syarat awal.",
        "Kenali ketiadaan y, integrasikan g(t), tambahkan konstanta, lalu tentukan dari syarat awal.",
        "Contoh: y' = 3t² memberi y = t³ + C. Latihan: selesaikan y' = cos t dengan y(0) = 1.",
        "Pembahasan tidak membahas persamaan berbentuk y' = g(t, y') yang lebih rumit; bentuk sederhana dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi kasus khusus kedua.",
        "Menganggap persamaan itu memerlukan faktor pengintegral padahal cukup integrasi langsung.",
        S3,
    ),
    s(
        "Penggantian peubah untuk persamaan serupa",
        "Pembaca mampu memakai penggantian peubah agar persamaan menyerupai bentuk yang sudah dikenal.",
        ["Substitusi v", "Persamaan baru", "Pengembalian peubah"],
        "Sebagian persamaan menyerupai bentuk tertentu setelah diganti peubahnya, misalnya v = ay + bt. Setelah penggantian, "
        "persamaan menjadi terpisah dan dapat diselesaikan.",
        "Pilih penggantian, turunkan hubungannya, substitusikan, selesaikan persamaan baru, lalu kembalikan peubahnya.",
        "Contoh: y' = (y + t)² menyerupai bentuk kuadrat setelah diganti v = y + t. Latihan: pilih penggantian untuk "
        "y' = (2y − t)².",
        "Pembahasan tidak membahas semua jenis penggantian; satu jenis dipakai sebagai contoh.",
        "Subbab ini melanjutkan Subbab A dan menjadi perluasan kasus khusus.",
        "Mengganti peubah tanpa menurunkan hubungannya sehingga muncul y' yang tidak terganti.",
        S1,
    ),
    s(
        "Memilih antara langsung, terpisah, dan penggantian",
        "Pembaca mampu memilih cara penyelesaian berdasarkan bentuk persamaan.",
        ["Persamaan langsung", "Persamaan terpisah", "Persamaan bersubstitusi"],
        "Persamaan berbentuk y' = g(t) diselesaikan langsung, bentuk terpisah diselesaikan dengan pemisahan, dan bentuk "
        "serupa diselesaikan dengan penggantian. Pilihan itu menghemat langkah yang tidak perlu.",
        "Periksa bentuknya, cocokkan dengan tiga kemungkinan, lalu pilih cara yang paling singkat dan periksa hasilnya.",
        "Contoh: y' = 3t² langsung, y' = ty terpisah, sedangkan y' = (y + t)² memerlukan penggantian. Latihan: tentukan cara "
        "untuk y' = e^{y}.",
        "Pembahasan tidak membahas persamaan yang tidak dapat diselesaikan dengan ketiga cara itu; kasus tersebut disebut "
        "sebagai batas.",
        "Subbab ini menutup Bab 13 dan menyambung ke kesalahan umum Bab 14.",
        "Memakai penggantian pada persamaan yang sebenarnya cukup dipisah, lalu menambah peluang kekeliruan.",
        S2,
    ),
)

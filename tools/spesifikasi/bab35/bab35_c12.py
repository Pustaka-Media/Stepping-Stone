# -*- coding: utf-8 -*-
"""bab35_c12.py — Bab 12 Buku 35: Solusi Implisit dan Kasus Bentuk Eksplisit Tidak Ada."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Separable Equations*, solusi implisit dan penyelesaiannya."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 penyelesaian implisit."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 pemisahan peubah pada persamaan tak linear."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, bentuk implisit dan penafsirannya."

BAB = bab(
    "Solusi Implisit dan Kasus Bentuk Eksplisit Tidak Ada",
    "Bab ini membahas jawaban persamaan diferensial yang hanya dapat ditulis sebagai hubungan antara y dan t, tanpa y "
    "dinyatakan sendiri.",
    "Pembahasan dibatasi pada persamaan yang dapat dipisah peubahnya. Persamaan yang menuntut fungsi khusus di luar jangkauan "
    "kalkulus dasar hanya disinggung sebagai catatan.",
    s(
        "Kapan jawaban tinggal berbentuk implisit",
        "Pembaca mampu menjelaskan sebab jawaban tidak dapat ditulis eksplisit.",
        ["Persamaan transenden", "Penyelesaian tak tersedia", "Bentuk hubungan"],
        "Setelah pemisahan peubah dan integrasi, jawaban sering berbentuk persamaan yang tidak dapat diselesaikan untuk y "
        "dengan fungsi elementer. Dalam keadaan itu jawaban dibiarkan sebagai hubungan implisit.",
        "Integrasikan kedua ruas, periksa apakah y dapat dinyatakan sendiri, bila tidak biarkan bentuk implisitnya.",
        "Contoh: y' = y/(1 + y²) memberi ln|y| + y²/2 = t + C yang tidak dapat diselesaikan untuk y. Latihan: tentukan bentuk "
        "implisit untuk y' = y²/(1 + t²).",
        "Pembahasan tidak membahas keberadaan fungsi khusus untuk menyatakan y; bentuk implisit dianggap jawaban sah.",
        "Subbab ini melanjutkan pemisahan peubah dan menjadi alasan bab ini.",
        "Memaksa menyatakan y secara eksplisit dengan manipulasi yang keliru.",
        S1,
    ),
    s(
        "Menulis jawaban implisit secara rapi",
        "Pembaca mampu menata jawaban implisit sehingga mudah diperiksa.",
        ["Pengelompokan suku", "Konstanta tunggal", "Pemeriksaan dengan turunan implisit"],
        "Jawaban implisit ditata dengan mengumpulkan suku y di satu ruas dan suku t di ruas lain, serta menggabungkan "
        "konstanta menjadi satu huruf. Setelah rapi, jawaban diperiksa dengan turunan implisit.",
        "Kumpulkan suku, gabungkan konstanta, lalu turunkan secara implisit untuk memeriksa kebenarannya.",
        "Contoh: bentuk ln|y| + y²/2 − t = C dapat diperiksa dengan menurunkan kedua ruas terhadap t. Latihan: tata dan "
        "periksa satu bentuk implisit pilihan.",
        "Pembahasan tidak membahas pemilihan bentuk yang paling sederhana; penataan secukupnya dilakukan.",
        "Subbab ini melanjutkan Subbab A dan menjadi kebiasaan penulisan.",
        "Membiarkan dua konstanta berbeda pada satu jawaban sehingga bentuknya membingungkan.",
        S2,
    ),
    s(
        "Menentukan konstanta pada jawaban implisit",
        "Pembaca mampu menentukan konstanta jawaban implisit dari syarat awal.",
        ["Substitusi titik awal", "Penyelesaian konstanta", "Pemeriksaan hasil"],
        "Konstanta pada jawaban implisit ditentukan dengan memasukkan titik awal ke bentuk implisitnya, bukan ke bentuk "
        "eksplisit yang tidak tersedia.",
        "Masukkan titik awal ke bentuk implisit, selesaikan konstantanya, lalu tulis jawaban lengkapnya.",
        "Contoh: bentuk ln|y| + y²/2 − t = C dengan y(0) = 1 memberi C = 0,5. Latihan: tentukan C untuk y(0) = 2.",
        "Pembahasan tidak membahas syarat awal yang membuat jawaban tidak terdefinisi; titik awal dianggap sah.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi penerapan syarat awal.",
        "Menentukan konstanta dari bentuk eksplisit yang sebenarnya tidak ada.",
        S4,
    ),
    s(
        "Menafsirkan jawaban implisit",
        "Pembaca mampu membaca perilaku jawaban meskipun bentuknya implisit.",
        ["Nilai pada titik tertentu", "Arah perubahan", "Batas keberlakuan"],
        "Jawaban implisit tetap dapat dipakai menghitung nilai y pada t tertentu secara numerik, membaca arah perubahan dari "
        "tanda turunannya, dan menentukan batas keberlakuannya dari titik singular.",
        "Substitusikan t yang ditanyakan, selesaikan y secara numerik bila perlu, lalu tafsirkan arah dan batasnya.",
        "Contoh: dari ln|y| + y²/2 = t + 0,5 dapat ditaksir y pada t = 1 dengan penyelesaian numerik sederhana. Latihan: "
        "taksir y pada t = 2.",
        "Pembahasan tidak membahas metode numerik secara rinci; penaksiran sederhana dipakai.",
        "Subbab ini menutup Bab 12 dan menyambung ke kasus khusus Bab 13.",
        "Menyimpulkan jawaban tidak berguna karena tidak berbentuk eksplisit.",
        S3,
    ),
    s(
        "Pemeriksaan jawaban implisit dengan turunan",
        "Pembaca mampu memeriksa jawaban implisit dengan menurunkan hubungannya secara implisit.",
        ["Turunan implisit", "Substitusi y′", "Penyederhanaan"],
        "Jawaban implisit diperiksa dengan menurunkan hubungannya terhadap t, lalu mengganti y' dengan bentuk yang diberikan "
        "persamaan asal. Bila diperoleh identitas, jawaban itu benar.",
        "Turunkan hubungan secara implisit, ganti y' dengan ruas kanan persamaan, lalu sederhanakan sampai identitas.",
        "Contoh: hubungan ln y + y²/2 = t + 0,5 diturunkan memberi y'/y + y y' = 1 sehingga y' = y/(1 + y²). Latihan: periksa "
        "satu hubungan implisit pilihan.",
        "Pembahasan tidak membahas turunan implisit dari awal; pembaca dianggap sudah mengenalnya dari Buku 01.",
        "Subbab ini melanjutkan Subbab A sampai C dan menutup Bab 12.",
        "Menurunkan hubungan tanpa mengingat bahwa y bergantung pada t sehingga suku y dianggap tetap.",
        S2,
    ),
)

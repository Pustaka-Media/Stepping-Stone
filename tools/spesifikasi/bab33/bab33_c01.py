# -*- coding: utf-8 -*-
"""bab33_c01.py — Bab 1 Buku 33: Pengantar Metode Numerik dan Klasifikasi Galat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.11 taksiran dan galat pada perhitungan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 perhitungan hampiran dan sumber galat."
S3 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, catatan ketelitian perhitungan hampiran."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Numerical Methods*, pengantar galat pemotongan dan pembulatan."

BAB = bab(
    "Pengantar Metode Numerik dan Klasifikasi Galat",
    "Bab ini memperkenalkan gagasan metode numerik sebagai cara memperoleh nilai hampiran ketika jawaban eksak tidak "
    "terjangkau, lalu mengelompokkan galat yang menyertainya.",
    "Pembahasan bersifat pengantar dan tidak menuntut analisis galat formal yang ketat. Setiap jenis galat diperkenalkan "
    "lewat contoh hitung yang dapat diperiksa.",
    s(
        "Mengapa metode numerik diperlukan",
        "Pembaca mampu menjelaskan situasi yang menuntut metode numerik dan situasi yang tidak memerlukannya.",
        ["Persamaan tanpa rumus tertutup", "Integral tanpa antiturunan elementer", "Perhitungan berulang"],
        "Metode numerik dipakai ketika jawaban eksak sulit atau tidak mungkin diperoleh dengan rumus tertutup. Metode ini "
        "memberi hampiran yang dapat diperbaiki dengan menambah usaha hitung.",
        "Periksa apakah rumus tertutup tersedia, bila tidak pilih metode hampiran, lalu tentukan ketelitian yang "
        "diinginkan.",
        "Contoh: akar x = cos x tidak memiliki rumus tertutup sehingga ditangani secara numerik. Latihan: tentukan apakah "
        "∫ e^{−x²} dx dari 0 sampai 1 memerlukan metode numerik.",
        "Pembahasan tidak membahas pemilihan algoritme yang rumit; contoh dibatasi pada masalah satu variabel.",
        "Subbab ini melanjutkan aproksimasi deret Buku 32 dan menjadi kerangka seluruh Buku 33.",
        "Menganggap metode numerik selalu lebih baik daripada penyelesaian eksak.",
        S2,
    ),
    s(
        "Galat pemotongan",
        "Pembaca mampu menjelaskan asal galat pemotongan dan membedakannya dari galat pembulatan.",
        ["Penghentian proses tak hingga", "Pengabaian suku sisa", "Perbaikan dengan menambah langkah"],
        "Galat pemotongan muncul karena proses yang seharusnya tak hingga dihentikan pada langkah berhingga. Galat ini "
        "dapat diperkecil dengan menambah langkah atau suku.",
        "Kenali bagian yang dipotong, taksir besarnya, lalu tentukan apakah penambahan langkah memperkecilnya.",
        "Contoh: deret e^x yang dihentikan pada lima suku meninggalkan galat pemotongan sekitar 0,0016 di x = 1. Latihan: "
        "taksir galat pemotongan sin 1 dengan tiga suku.",
        "Pembahasan tidak menurunkan rumus galat pemotongan secara umum; taksiran dilakukan per contoh.",
        "Subbab ini melanjutkan sisa Taylor Buku 32 Bab 7 dan menjadi jenis galat pertama yang dibahas.",
        "Menyamakan galat pemotongan dengan galat pembulatan.",
        S1,
    ),
    s(
        "Galat pembulatan",
        "Pembaca mampu menunjukkan bagaimana pembulatan angka menimbulkan galat dan bagaimana galat itu menjalar.",
        ["Batas angka yang disimpan", "Penjalaran melalui operasi", "Perbesaran pada pembagian"],
        "Galat pembulatan muncul karena bilangan disimpan dengan jumlah angka terbatas. Galat ini dapat membesar ketika "
        "bilangan kecil dikurangkan atau ketika terjadi pembagian oleh bilangan kecil.",
        "Tentukan banyak angka yang disimpan, hitung selisihnya dengan nilai sebenarnya, lalu periksa apakah operasi "
        "berikutnya memperbesarnya.",
        "Contoh: 1/3 disimpan sebagai 0,3333 sehingga selisihnya 0,0000333. Latihan: hitung galat 2/3 yang disimpan "
        "dengan empat angka.",
        "Pembahasan tidak membahas representasi bilangan mesin secara rinci; hal itu disebut sebagai batas praktis.",
        "Subbab ini melanjutkan Subbab B dan menjadi jenis galat kedua yang dibahas.",
        "Menganggap penambahan angka selalu memperbaiki hasil tanpa memeriksa galat yang sudah ada.",
        S4,
    ),
    s(
        "Galat mutlak dan galat relatif",
        "Pembaca mampu menghitung galat mutlak dan galat relatif serta menafsirkan bedanya.",
        ["Selisih terhadap nilai acuan", "Perbandingan dengan nilai acuan", "Penafsiran ketelitian"],
        "Galat mutlak adalah besar selisih terhadap nilai acuan, sedangkan galat relatif adalah galat mutlak dibagi nilai "
        "acuan. Galat relatif lebih berguna untuk menilai ketelitian pada nilai berukuran besar.",
        "Tentukan nilai acuan, hitung selisihnya, bagi dengan nilai acuan bila perlu, lalu tafsirkan hasilnya.",
        "Contoh: nilai 3,14 untuk π memberi galat mutlak 0,00159 dan galat relatif 0,000507. Latihan: hitung keduanya "
        "untuk nilai 2,718 untuk e.",
        "Pembahasan tidak memakai notasi persen pada rumus; penafsiran dilakukan dalam bentuk pecahan.",
        "Subbab ini melanjutkan Subbab B dan C dan menjadi ukuran galat yang dipakai pada bab berikutnya.",
        "Memakai galat mutlak untuk membandingkan ketelitian pada nilai berukuran sangat berbeda.",
        S3,
    ),
    s(
        "Ketelitian yang dapat dijamin",
        "Pembaca mampu menyatakan hasil perhitungan bersama jaminan ketelitiannya.",
        ["Batas galat", "Angka yang dijamin", "Pembulatan yang sah"],
        "Hasil perhitungan dinyatakan bersama batas galatnya, sehingga pembaca tahu angka mana yang dapat dipercaya. "
        "Menulis angka melebihi batas galat termasuk menyesatkan.",
        "Hitung batas galatnya, tentukan angka pertama yang tidak dijamin, lalu bulatkan hasil sampai angka sebelumnya.",
        "Contoh: hasil 1,4142 dengan batas galat 0,001 ditulis 1,414. Latihan: bulatkan 2,71828 dengan batas galat 0,01.",
        "Pembahasan tidak membahas aturan pembulatan formal; posisi angka terhadap batas yang dipakai.",
        "Subbab ini melengkapi Bab 1 dan menjadi kebiasaan wajib pada seluruh Buku 33.",
        "Menuliskan hasil dengan banyak angka tanpa menyebut batas galatnya.",
        S2,
    ),
)

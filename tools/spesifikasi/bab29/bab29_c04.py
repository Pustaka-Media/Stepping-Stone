# -*- coding: utf-8 -*-
"""bab29_c04.py — Bab 4 Buku 29: Kemonotonan, Keterbatasan, dan Bukti Kekonvergenan e."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 teorema barisan monoton terbatas."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 barisan monoton dan bukti konvergensi menuju e."
S3 = "Paul's Online Math Notes, *Calculus II — More on Sequences*, bagian barisan monoton dan terbatas."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, bukti konvergensi (1 + 1/n)^n."

BAB = bab(
    "Kemonotonan, Keterbatasan, dan Bukti Kekonvergenan e",
    "Bab ini memadukan kemonotonan dan keterbatasan menjadi teorema yang menjamin kekonvergenan tanpa menghitung "
    "limit, lalu menerapkannya pada barisan yang menuju bilangan e.",
    "Teorema dipakai dalam bentuk siap pakai; buktinya cukup dirujuk pada kelengkapan Bab 3. Nilai e diperkenalkan "
    "sebagai limit, bukan lewat deret, karena deret menjadi milik Buku 30.",
    s(
        "Teorema barisan monoton terbatas",
        "Pembaca mampu memakai teorema untuk menyimpulkan kekonvergenan dari dua pemeriksaan sederhana.",
        ["Syarat naik dan terbatas", "Kesimpulan konvergen", "Nilai limit sebagai supremum"],
        "Barisan yang naik dan terbatas di atas selalu konvergen, dan limitnya adalah supremum himpunan nilainya. "
        "Sebaliknya barisan turun yang terbatas di bawah konvergen ke infimumnya.",
        "Tunjukkan kenaikan lewat a_{n+1} − a_n > 0 atau rasio lebih dari 1, tunjukkan batasnya, lalu simpulkan konvergen.",
        "Contoh: a_n = 3 − 1/n naik karena a_{n+1} − a_n = 1/(n(n+1)) > 0, dan terbatas oleh 3 sehingga konvergen. "
        "Latihan: periksa barisan b_n = 2 + 1/n terhadap teorema.",
        "Pembahasan tidak membuktikan teoremanya; bukti cukup dirujuk pada kelengkapan di Bab 3 Subbab E.",
        "Subbab ini memakai kelengkapan Bab 3 dan menjadi alat utama Subbab B sampai E.",
        "Memakai teorema pada barisan yang terbatas tetapi tidak monoton sehingga kesimpulannya tidak sah.",
        S1,
    ),
    s(
        "Menguji kemonotonan lewat selisih dan rasio",
        "Pembaca mampu memilih uji selisih atau uji rasio dan menafsirkan hasilnya dengan tepat.",
        ["Uji selisih a_{n+1} − a_n", "Uji rasio a_{n+1}/a_n", "Kemonotonan mulai suku tertentu"],
        "Barisan naik bila a_{n+1} ≥ a_n untuk semua n, dan turun bila sebaliknya. Uji selisih cocok untuk bentuk "
        "tambahan, uji rasio cocok untuk bentuk perkalian dan pangkat.",
        "Susun a_{n+1}, hitung selisih atau rasio, sederhanakan tandanya, lalu simpulkan arahnya untuk n yang cukup besar.",
        "Contoh: a_n = n/(n+1) memberi rasio (n+1)²/(n(n+2)) > 1 sehingga naik. Latihan: tentukan arah barisan "
        "c_n = 2^n/n! lewat uji rasio.",
        "Kemonotonan hanya perlu berlaku akhirnya, bukan sejak suku pertama; contoh dengan penurunan awal diizinkan.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada uji deret di Buku 30 Bab 6 serta deret berganti Bab 13.",
        "Menyimpulkan kenaikan dari dua suku pertama saja tanpa memeriksa bentuk umumnya.",
        S3,
    ),
    s(
        "Keterbatasan: mencari batas atas yang sah",
        "Pembaca mampu membangun batas atas eksplisit dan membedakannya dari calon limit.",
        ["Batas atas longgar", "Batas atas ketat", "Batas yang dibuktikan lewat ketaksamaan"],
        "Terbatas di atas berarti ada bilangan M dengan a_n ≤ M untuk semua n. Batas atas tidak harus ketat dan tidak "
        "harus menjadi limit, tetapi harus sah untuk seluruh indeks.",
        "Cari bentuk yang lebih besar dari suku umum, sederhanakan dengan ketaksamaan, lalu pastikan hasilnya konstan.",
        "Contoh: a_n = n/(n² + 1) < 1/n ≤ 1 sehingga terbatas oleh 1. Latihan: tunjukkan barisan (3n + 2)/(n + 7) "
        "terbatas di atas oleh 3.",
        "Batas atas yang dipakai cukup satu bilangan; pembahasan tidak menuntut batas terkecil.",
        "Subbab ini melanjutkan Subbab A dan menjadi syarat kedua teorema barisan monoton terbatas di Subbab A.",
        "Memakai batas atas yang bergantung pada n sehingga sifat terbatasnya hilang.",
        S2,
    ),
    s(
        "Barisan (1 + 1/n)^n menuju e",
        "Pembaca mampu menunjukkan bahwa barisan itu naik dan terbatas, lalu mengenali limitnya sebagai bilangan e.",
        ["Bentuk (1 + 1/n)^n", "Kenaikan barisan", "Batas atas oleh 3"],
        "Barisan a_n = (1 + 1/n)^n naik dan terbatas di atas oleh 3. Limitnya didefinisikan sebagai bilangan e yang "
        "nilainya sekitar 2,71828.",
        "Hitung beberapa suku untuk melihat arahnya, tunjukkan kenaikan lewat ekspansi binomial, tunjukkan batas atas, "
        "lalu sebut limitnya e.",
        "Contoh: a_1 = 2; a_2 = 2,25; a_10 ≈ 2,5937; a_100 ≈ 2,7048; a_1000 ≈ 2,7169. Latihan: hitung a_5 dan a_20 "
        "lalu bandingkan dengan e.",
        "Pembahasan tidak menurunkan deret e^x; ekspansi binomial dipakai hanya untuk menunjukkan kenaikan dan batas.",
        "Subbab ini memakai Subbab A sampai C dan menjadi bekal bentuk 1^∞ pada Bab 14 serta deret e^x di Buku 32 Bab 3.",
        "Menganggap barisan itu mencapai e pada suatu indeks berhingga.",
        S4,
    ),
    s(
        "Barisan terkait e: (1 + k/n)^n dan bentuk kebalikannya",
        "Pembaca mampu menentukan limit bentuk (1 + k/n)^n untuk k tetap dan bentuk (1 − 1/n)^n.",
        ["Substitusi u = n/k", "Bentuk (1 + k/n)^n menuju e^k", "Bentuk (1 − 1/n)^n menuju 1/e"],
        "Dengan substitusi u = n/k, bentuk (1 + k/n)^n menjadi ((1 + 1/u)^{u})^k sehingga limitnya e^k. Bentuk "
        "(1 − 1/n)^n menuju e^(−1) lewat substitusi serupa.",
        "Ubah variabel agar berbentuk baku, hitung limit bagian dalamnya, lalu naikkan ke pangkat yang tersisa.",
        "Contoh: (1 + 2/n)^n → e² dan (1 − 1/n)^n → 1/e ≈ 0,3679. Latihan: tentukan limit (1 + 3/n)^{2n}.",
        "Pembahasan hanya untuk k konstan; bila k bergantung pada n, bentuknya masuk kategori tak tentu pada Bab 14.",
        "Subbab ini melanjutkan Subbab D dan menyiapkan pengenalan bentuk 1^∞ pada Bab 14 serta penerapan pada Bab 20.",
        "Mengganti (1 + k/n)^n dengan e^{k/n} sehingga pangkatnya hilang.",
        S3,
    ),
    s(
        "Kapan monoton-terbatas tidak menjawab",
        "Pembaca mampu mengenali barisan yang memenuhi syarat tetapi nilai limitnya belum diketahui, lalu memilih alat lain.",
        ["Konvergen tanpa nilai", "Perlu alat tambahan", "Peran tebakan dan aritmetika limit"],
        "Teorema barisan monoton terbatas hanya menjamin keberadaan limit, bukan nilainya. Untuk memperoleh nilai, "
        "diperlukan tebakan yang diverifikasi atau aturan aritmetika limit pada Bab 6.",
        "Simpulkan dulu keberadaan limit lewat teorema, tetapkan L sebagai nilainya, lalu gunakan hubungan rekursif "
        "atau aritmetika limit untuk menentukan L.",
        "Contoh: barisan a_1 = 1 dan a_{n+1} = √(2 + a_n) naik dan terbatas oleh 2; dengan L = √(2 + L) diperoleh "
        "L = 2. Latihan: tentukan nilai limit barisan serupa dengan a_{n+1} = √(6 + a_n).",
        "Pembahasan rekursif di sini hanya sebagai contoh pemakaian; pola rekursif dibahas lebih jauh pada Bab 9.",
        "Subbab ini menutup Bab 4 dan menyambung ke aritmetika limit Bab 6 serta barisan rekursif Bab 9.",
        "Memakai L = √(2 + L) sebelum keberadaan L dijamin sehingga penalarannya melingkar.",
        S1,
    ),
)

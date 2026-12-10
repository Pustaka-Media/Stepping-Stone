# -*- coding: utf-8 -*-
"""bab29_c03.py — Bab 3 Buku 29: Landasan Kelengkapan: Supremum dan Jaminan Eksistensi Batas."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), Lampiran bilangan real dan kelengkapan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 catatan kelengkapan dan barisan monoton terbatas."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, aksioma kelengkapan dan teorema barisan monoton terbatas."
S4 = "Paul's Online Math Notes, *Calculus II — More on Sequences*, bagian barisan monoton dan terbatas."

BAB = bab(
    "Landasan Kelengkapan: Supremum dan Jaminan Eksistensi Batas",
    "Bab ini menerima sifat kelengkapan bilangan real sebagai landasan, membangun gagasan supremum dan infimum, "
    "lalu memakainya untuk menjamin bahwa barisan monoton terbatas selalu memiliki limit.",
    "Kelengkapan diterima sebagai aksioma, bukan dibuktikan. Konstruksi bilangan real dari potongan Dedekind atau "
    "barisan Cauchy menjadi isi Buku 39. Bab ini hanya memakai akibatnya.",
    s(
        "Apa yang dijamin oleh kelengkapan",
        "Pembaca mampu menjelaskan mengapa bilangan rasional saja tidak cukup untuk menjamin setiap barisan naik terbatas memiliki limit.",
        ["Bilangan rasional memiliki celah", "Contoh barisan naik terbatas tanpa limit rasional", "Peran bilangan real"],
        "Kelengkapan menyatakan setiap himpunan tak kosong yang terbatas di atas memiliki batas atas terkecil di "
        "dalam bilangan real. Tanpa sifat ini, barisan naik yang terbatas dapat menuju celah yang tidak terisi.",
        "Ambil barisan rasional naik yang terbatas, tunjukkan batasnya bukan bilangan rasional, lalu tunjukkan bilangan "
        "real mengisinya.",
        "Contoh: 1; 1,4; 1,41; 1,414; ... naik dan terbatas oleh 2, tetapi batasnya √2 bukan bilangan rasional. "
        "Latihan: susun lima suku pendekatan √3 dengan cara yang sama.",
        "Pembahasan tidak membangun bilangan real; ia hanya memakai kenyataan bahwa garis real tidak berlubang.",
        "Subbab ini menopang Subbab B dan C serta menjadi alasan keberadaan limit pada teorema barisan monoton di Bab 4.",
        "Menganggap setiap barisan terbatas sudah pasti konvergen padahal belum tentu monoton.",
        S1,
    ),
    s(
        "Batas atas terkecil dan batas bawah terbesar",
        "Pembaca mampu menentukan supremum dan infimum suatu himpunan nilai barisan dengan benar.",
        ["Definisi supremum", "Definisi infimum", "Bedanya dengan maksimum"],
        "Supremum adalah batas atas terkecil, infimum adalah batas bawah terbesar. Keduanya belum tentu anggota "
        "himpunan, berbeda dengan maksimum dan minimum yang harus menjadi anggota.",
        "Kumpulkan nilai barisan, tentukan batas atas dan bawahnya, lalu periksa apakah batas itu tercapai sebagai suku.",
        "Contoh: barisan 1/n memiliki supremum 1 karena a_1 = 1, dan infimum 0 yang tidak pernah dicapai. Latihan: "
        "tentukan supremum dan infimum barisan n/(n+1) dan barisan (−1)^n/n.",
        "Pembahasan tidak masuk ke supremum himpunan tak terbatas; seluruh contoh memakai himpunan nilai barisan.",
        "Subbab ini melanjutkan Subbab A dan dipakai pada bukti teorema barisan monoton terbatas di Bab 4.",
        "Menyebut infimum sebagai minimum sehingga nilai yang tidak pernah dicapai dianggap tercapai.",
        S3,
    ),
    s(
        "Sifat Archimedes dan akibatnya pada barisan",
        "Pembaca mampu memakai sifat Archimedes untuk membuktikan bahwa 1/n dapat dibuat sekecil apa pun.",
        ["Sifat Archimedes", "Kebalikan bilangan asli", "Ketaksamaan yang mengikutinya"],
        "Sifat Archimedes menyatakan untuk setiap bilangan real positif x ada bilangan asli n dengan 1/n < x. "
        "Akibatnya barisan 1/n menuju 0 dan tidak ada bilangan positif terkecil.",
        "Ambil toleransi positif, gunakan sifat Archimedes untuk mendapat n, lalu simpulkan posisi suku setelah n.",
        "Contoh: untuk toleransi 10⁻⁶ cukup ambil n > 10⁶ sehingga 1/n < 10⁻⁶. Latihan: tentukan n agar 1/n < 0,0004.",
        "Pembahasan tidak menurunkan sifat Archimedes dari aksioma lain; sifat ini diterima sebagai akibat kelengkapan.",
        "Subbab ini melengkapi Subbab B dan menjadi bekal definisi kerja epsilon-N pada Bab 2 Subbab B serta Bab 15.",
        "Menyimpulkan bahwa 1/n mencapai 0 untuk suatu n yang berhingga.",
        S2,
    ),
    s(
        "Selang bersarang dan titik temu",
        "Pembaca mampu menjelaskan mengapa selang tertutup yang bersarang selalu memiliki titik bersama.",
        ["Selang tertutup bersarang", "Panjang menuju nol", "Titik temu tunggal"],
        "Bila selang tertutup I_1 ⊇ I_2 ⊇ I_3 ⊇ ... dengan panjang menuju nol, maka ada tepat satu titik yang "
        "menjadi anggota semua selang. Sifat ini adalah wujud lain kelengkapan.",
        "Tentukan kedua ujung setiap selang, periksa sarangnya, hitung panjangnya, lalu tunjukkan ujung-ujungnya "
        "mengarah ke satu titik.",
        "Contoh: selang [0,1], [0;0,5], [0;0,25], ... memiliki titik temu 0 dan panjangnya menuju 0. Latihan: "
        "tentukan titik temu selang [1;2], [1,5;2], [1,5;1,75], ...",
        "Pembahasan tidak memakai selang terbuka; pada selang terbuka titik temunya bisa hilang.",
        "Subbab ini melanjutkan Subbab B dan menjadi bahan bukti Bolzano-Weierstrass pada Bab 12.",
        "Memakai selang terbuka sehingga titik temu yang seharusnya ada justru terbuang.",
        S3,
    ),
    s(
        "Dari kelengkapan ke jaminan limit",
        "Pembaca mampu merangkai kelengkapan, supremum, dan Archimedes menjadi satu pernyataan jaminan eksistensi limit.",
        ["Rangkaian tiga alat", "Jaminan tanpa menghitung limit", "Kapan jaminan dipakai"],
        "Kelengkapan menjamin supremum, supremum memberi calon limit, dan sifat Archimedes memastikan calon itu "
        "benar-benar didekati. Hasil akhirnya: barisan naik yang terbatas selalu konvergen.",
        "Periksa kenaikan barisan, periksa keterbatasannya, ambil supremum himpunan nilainya, lalu tunjukkan suku-suku "
        "mendekati supremum itu.",
        "Contoh: barisan a_n = 1 − 1/n naik dan terbatas oleh 1 sehingga konvergen ke 1 tanpa perlu rumus limit. "
        "Latihan: jelaskan jaminan limit untuk barisan 2 − 1/n².",
        "Pembahasan tidak menuntut penentuan nilai limit lewat jaminan ini; jaminan hanya menyatakan limitnya ada.",
        "Subbab ini merangkum Bab 3 dan langsung dipakai pada teorema barisan monoton terbatas di Bab 4 Subbab A.",
        "Memakai jaminan eksistensi untuk menyimpulkan nilai limit tertentu tanpa bukti tambahan.",
        S4,
    ),
)

# -*- coding: utf-8 -*-
"""bab32_c09.py — Bab 9 Buku 32: Fungsi Analitik dan Kapan Deret Taylor Mewakili Fungsi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 syarat deret Taylor mewakili fungsi."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, teorema sisa menuju nol dan syarat representasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 fungsi yang sama dengan deret Taylor-nya."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, catatan syarat sisa menuju nol."

BAB = bab(
    "Fungsi Analitik dan Kapan Deret Taylor Mewakili Fungsi",
    "Bab ini menetapkan syarat agar deret Taylor benar-benar mewakili fungsinya, yaitu sisa yang menuju nol pada titik "
    "yang ditinjau.",
    "Koefisien yang benar belum menjamin kesetaraan. Bab ini menjelaskan mengapa syarat tambahan diperlukan dan bagaimana "
    "syarat itu diperiksa.",
    s(
        "Syarat sisa menuju nol",
        "Pembaca mampu menyatakan syarat yang membuat deret Taylor sama dengan fungsinya.",
        ["R_n(x) menuju nol", "Kesetaraan fungsi dan deret", "Berlaku per titik"],
        "Deret Taylor mewakili fungsi di titik x bila sisa R_n(x) menuju nol saat n membesar. Tanpa syarat ini, deretnya "
        "hanya memiliki koefisien yang benar tetapi belum tentu jumlahnya sama dengan fungsi.",
        "Tulis hubungan fungsi dengan polinomial dan sisa, lalu periksa apakah sisanya menuju nol di titik itu.",
        "Contoh: untuk e^x, sisa Lagrange dibatasi M |x|^{n+1}/(n+1)! yang menuju nol untuk semua x. Latihan: periksa "
        "syarat itu untuk cos x.",
        "Pembahasan tidak membuktikan bahwa sisa menuju nol untuk semua fungsi; pemeriksaan dilakukan per contoh.",
        "Subbab ini melanjutkan sisa Lagrange Bab 7 dan menjadi pernyataan inti bab ini.",
        "Menyimpulkan kesetaraan hanya dari kesamaan koefisien.",
        S2,
    ),
    s(
        "Fungsi analitik pada selang",
        "Pembaca mampu menjelaskan arti fungsi analitik dan menyebutkan contohnya.",
        ["Semua turunan ada", "Deret mewakili pada selang", "Contoh fungsi elementer"],
        "Fungsi disebut analitik pada selang bila deret Taylor di setiap titik selang mewakili fungsi itu pada suatu "
        "lingkungan titik tersebut. Fungsi elementer seperti eksponen, sinus, kosinus, dan rasional bersifat analitik di "
        "dalam daerahnya.",
        "Periksa keberadaan semua turunan, periksa sisa menuju nol, lalu simpulkan sifat analitiknya pada selang itu.",
        "Contoh: e^x, sin x, dan cos x analitik pada seluruh garis real. Latihan: jelaskan mengapa 1/(1 − x) analitik "
        "pada |x| < 1.",
        "Pembahasan tidak masuk ke syarat analitik pada bilangan kompleks.",
        "Subbab ini melanjutkan Subbab A dan menjadi istilah baku pada bab ini.",
        "Menyebut fungsi analitik di seluruh garis real padahal ada titik singular.",
        S3,
    ),
    s(
        "Bukti sisa menuju nol untuk fungsi dasar",
        "Pembaca mampu menunjukkan bahwa sisa menuju nol pada fungsi eksponen dan trigonometri.",
        ["Batas turunan oleh M", "Faktorial mengalahkan pangkat", "Kesimpulan untuk semua x"],
        "Pada fungsi eksponen dan trigonometri, seluruh turunannya dibatasi oleh satu bilangan. Karena faktorial tumbuh "
        "lebih cepat daripada pangkat, batas sisanya menuju nol untuk setiap x.",
        "Batasi turunannya, tulis batas sisanya, tunjukkan batas itu menuju nol, lalu simpulkan kesetaraannya.",
        "Contoh: untuk sin x, turunannya dibatasi 1 sehingga batas sisa |x|^{n+1}/(n+1)! menuju nol. Latihan: tulis "
        "argumen serupa untuk cos x.",
        "Pembahasan memakai tangga pertumbuhan Buku 29 Bab 8 tanpa membuktikannya ulang.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi bukti terpenting bab ini.",
        "Menganggap pangkat mengalahkan faktorial sehingga batas sisanya tidak menuju nol.",
        S1,
    ),
    s(
        "Fungsi yang deretnya tidak mewakili",
        "Pembaca mampu menjelaskan bahwa ada fungsi dengan semua turunan di pusat tetapi deretnya tidak mewakili fungsi.",
        ["Turunan nol di pusat", "Deret nol", "Fungsi bukan nol di luar pusat"],
        "Terdapat fungsi yang semua turunannya di pusat bernilai nol, sehingga deret Taylor-nya nol, padahal fungsinya "
        "tidak nol di titik lain. Kasus ini menunjukkan koefisien yang benar tidak cukup.",
        "Periksa turunan di pusat, tulis deret yang muncul, lalu bandingkan nilainya dengan fungsi di titik lain.",
        "Contoh: fungsi yang bernilai nol di pusat namun positif di sekitarnya memiliki deret Taylor nol di pusat. "
        "Latihan: jelaskan mengapa kasus ini tidak melanggar ketunggalan koefisien.",
        "Pembahasan tidak menyusun rumus fungsi rumit; contohnya dijelaskan secara deskriptif pada Bab 10.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan keberadaan Bab 10.",
        "Menganggap setiap fungsi dengan semua turunan memiliki deret yang mewakilinya.",
        S4,
    ),
    s(
        "Menyimpulkan dengan benar pada soal",
        "Pembaca mampu menuliskan kesimpulan kesetaraan dengan syarat yang tepat pada soal.",
        ["Pemeriksaan sisa", "Penulisan selang", "Kesimpulan yang tidak melampaui bukti"],
        "Kesimpulan kesetaraan ditulis bersama selang berlakunya dan alasan sisa menuju nol. Kesimpulan tanpa salah satu "
        "unsur itu dianggap belum lengkap.",
        "Periksa sisa, tentukan selangnya, lalu tulis kesimpulan beserta alasan yang dipakai.",
        "Contoh: 'e^x = ∑ x^k/k! untuk semua x karena batas sisanya menuju nol'. Latihan: tulis kesimpulan serupa untuk "
        "ln(1 + x) pada −1 < x ≤ 1.",
        "Pembahasan tidak menuntut pemeriksaan ujung selang pada setiap contoh; contoh dipilih agar batasnya jelas.",
        "Subbab ini menutup Bab 9 dan menyambung ke contoh fungsi tandingan Bab 10.",
        "Menuliskan kesetaraan tanpa menyebut alasan sisa menuju nol.",
        S2,
    ),
)

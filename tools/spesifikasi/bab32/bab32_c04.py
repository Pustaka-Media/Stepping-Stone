# -*- coding: utf-8 -*-
"""bab32_c04.py — Bab 4 Buku 32: Deret Maclaurin Logaritma dan Pangkat Pecah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 deret ln(1 + x) dan pangkat pecahan."
S2 = "Paul's Online Math Notes, *Calculus II — Taylor Series*, contoh deret ln(1 + x) lewat integrasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.3 deret logaritma dan pangkat rasional."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh ln(1 + x) dan (1 + x)^{1/2}."

BAB = bab(
    "Deret Maclaurin Logaritma dan Pangkat Pecah",
    "Bab ini mengembangkan deret untuk ln(1 + x) dan fungsi berpangkat pecahan, dengan penekanan pada batas daerah "
    "berlakunya.",
    "Kedua deret memiliki batas daerah yang lebih sempit daripada deret eksponen. Batas itu menjadi bagian wajib pada "
    "setiap penulisan hasil.",
    s(
        "Deret ln(1 + x) lewat integrasi",
        "Pembaca mampu menurunkan deret ln(1 + x) dari deret geometri dengan integrasi.",
        ["Deret 1/(1 + x)", "Integrasi suku demi suku", "Konstanta dari nilai di nol"],
        "Deret ln(1 + x) diperoleh dengan mengintegrasikan deret 1/(1 + t) = ∑ (−1)^k t^k. Konstanta integrasinya nol "
        "karena ln 1 = 0.",
        "Tulis deret 1/(1 + t), integrasikan suku demi suku, tentukan konstantanya, lalu tulis hasilnya beserta batasnya.",
        "Contoh: ln(1 + x) = x − x²/2 + x³/3 − x⁴/4 + ... untuk −1 < x ≤ 1. Latihan: hitung ln(1,2) dengan tiga suku.",
        "Pembahasan tidak membahas perilaku di x = −1; titik itu di luar daerah yang dipakai pada contoh.",
        "Subbab ini melanjutkan integrasi deret Buku 31 Bab 6 dan menjadi contoh pertama bab ini.",
        "Menuliskan deretnya tanpa batas −1 < x ≤ 1 sehingga kesetaraannya salah.",
        S2,
    ),
    s(
        "Batas daerah deret logaritma",
        "Pembaca mampu menjelaskan mengapa daerah deret logaritma lebih sempit daripada deret eksponen.",
        ["Radius 1", "Perilaku di x = 1", "Kegagalan di x = −1"],
        "Deret ln(1 + x) memiliki radius 1 karena titik singular fungsi aslinya di x = −1. Di x = 1 deretnya konvergen "
        "bersyarat, sedangkan di x = −1 deretnya divergen.",
        "Tentukan titik singularnya, hitung jarak ke pusat, lalu periksa kedua titik ujung dengan uji bilangan.",
        "Contoh: di x = 1 deretnya menjadi deret harmonik berganti tanda yang konvergen ke ln 2. Latihan: periksa x = −1.",
        "Pembahasan tidak memakai uji lanjutan di luar Buku 30; pemeriksaan ujung memakai uji yang sudah ada.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan pada Bab 15.",
        "Menyimpulkan deret berlaku juga di x = −1 karena fungsinya terdefinisi di sana.",
        S3,
    ),
    s(
        "Deret untuk pangkat pecahan satu per dua",
        "Pembaca mampu menuliskan deret √(1 + x) beserta koefisiennya.",
        ["Turunan berulang akar", "Pola koefisien", "Daerah |x| < 1"],
        "Koefisien deret √(1 + x) mengikuti pola yang melibatkan pangkat setengah. Bentuk umumnya diturunkan dari rumus "
        "binomial pada Bab 5, tetapi beberapa suku pertamanya dapat dihitung langsung.",
        "Hitung turunan di nol sampai orde yang diperlukan, susun koefisiennya, lalu tulis deret beserta daerahnya.",
        "Contoh: √(1 + x) = 1 + x/2 − x²/8 + x³/16 − 5x⁴/128 + ... . Latihan: hitung √1,1 dengan tiga suku.",
        "Pembahasan tidak menurunkan rumus koefisien umum; rumus itu menjadi isi Bab 5.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal deret binomial Bab 5.",
        "Menghitung turunan akar tanpa menyederhanakan pangkat negatifnya.",
        S4,
    ),
    s(
        "Deret 1/(1 − x) sebagai pembanding",
        "Pembaca mampu membandingkan deret logaritma dan deret pangkat pecah dengan deret geometri.",
        ["Koefisien deret geometri", "Perbedaan kecepatan", "Perbandingan ketelitian"],
        "Deret geometri memiliki koefisien konstan sehingga lebih cepat dijumlahkan, sedangkan deret logaritma dan pangkat "
        "pecah memiliki koefisien yang menurun perlahan. Perbandingan ini penting saat memilih representasi.",
        "Tulis kedua deret, bandingkan koefisiennya, lalu tentukan mana yang lebih cepat mencapai ketelitian tertentu.",
        "Contoh: ln(1,1) dengan tiga suku memberi 0,09533 sedangkan nilai acuannya 0,09531, dan 1/(1 − 0,1) dengan empat suku "
        "memberi 1,1111. Latihan: bandingkan untuk nilai x = 0,2.",
        "Pembahasan tidak membahas percepatan konvergensi; perbandingan dibatasi pada suku-suku awal.",
        "Subbab ini melanjutkan Subbab A dan C dan menjadi bekal pemilihan representasi Bab 18.",
        "Membandingkan jumlah suku tanpa memperhatikan besarnya nilai x.",
        S1,
    ),
    s(
        "Menulis hasil dengan batas berlakunya",
        "Pembaca mampu menuliskan hasil pengembangan disertai batas daerah yang tepat.",
        ["Notasi selang", "Pemeriksaan ujung", "Penulisan hasil lengkap"],
        "Setiap pengembangan fungsi ditulis bersama batas daerahnya, termasuk keterangan apakah titik ujung termasuk. "
        "Penulisan tanpa batas dianggap belum lengkap.",
        "Tulis deretnya, tentukan radius dan titik ujungnya, lalu tulis batasnya dalam notasi selang.",
        "Contoh: ln(1 + x) = ∑ (−1)^{k+1} x^k/k untuk −1 < x ≤ 1. Latihan: tulis hasil √(1 + x) beserta batasnya.",
        "Pembahasan tidak menuntut pemeriksaan ujung untuk setiap contoh; contoh dipilih agar batasnya jelas.",
        "Subbab ini menutup Bab 4 dan menyambung ke deret binomial Bab 5.",
        "Menuliskan deret dengan tanda sama dengan tanpa menyebut batas berlakunya.",
        S2,
    ),
)

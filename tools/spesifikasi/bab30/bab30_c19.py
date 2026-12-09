# -*- coding: utf-8 -*-
"""bab30_c19.py — Bab 19 Buku 30: Aplikasi Menghitung Nilai Konstanta melalui Deret."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 taksiran jumlah deret."
S2 = "Paul's Online Math Notes, *Calculus II — Estimating the Value of a Series*, contoh taksiran dan batas galat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.6 taksiran jumlah deret."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Series*, contoh taksiran π dan e lewat deret."

BAB = bab(
    "Aplikasi Menghitung Nilai Konstanta melalui Deret",
    "Bab ini memakai deret yang kekonvergenannya sudah ditetapkan untuk menaksir nilai konstanta dan memilih banyak "
    "suku yang diperlukan.",
    "Penaksiran selalu disertai batas galat. Tanpa batas galat, angka hasil penaksiran tidak dapat dipertanggungjawabkan "
    "ketelitiannya.",
    s(
        "Menaksir jumlah dengan batas galat",
        "Pembaca mampu menaksir jumlah deret dan menyertakan batas galat taksirannya.",
        ["Jumlah parsial", "Batas sisa", "Pemilihan N"],
        "Taksiran jumlah deret adalah jumlah parsial S_N, dengan galat sebesar sisa deret. Batas sisa menentukan "
        "ketelitian yang dapat dijamin dari taksiran itu.",
        "Pilih N, hitung S_N, taksir batas sisanya dengan uji yang sesuai, lalu tulis hasil beserta batas galatnya.",
        "Contoh: ∑ 1/k² ditaksir dengan S_10 = 1,5498 dan batas galat di bawah 0,1. Latihan: taksir jumlah "
        "∑ 1/k³ dengan N = 5.",
        "Pembahasan tidak menuntut taksiran terketat; batas galat yang sah dan mudah diperiksa sudah cukup.",
        "Subbab ini melanjutkan batas sisa Bab 4 dan Bab 6 serta menjadi keterampilan inti bab ini.",
        "Menuliskan hasil taksiran tanpa batas galat sehingga ketelitiannya tidak diketahui.",
        S2,
    ),
    s(
        "Taksiran deret geometri dan batas sisanya",
        "Pembaca mampu menaksir jumlah deret geometri dan menuliskan sisa secara eksak.",
        ["Rumus S_N", "Sisa eksak", "Ketelitian yang dijamin"],
        "Pada deret geometri, sisa setelah N suku dapat ditulis eksak sebagai a r^N/(1 − r). Bentuk eksak ini memberi "
        "batas galat yang lebih tajam daripada taksiran umum.",
        "Hitung S_N dengan rumus, hitung sisanya secara eksak, lalu tentukan N agar sisa di bawah toleransi.",
        "Contoh: untuk ∑ 1/2^k, sisa setelah 10 suku adalah 1/1024 ≈ 0,00098. Latihan: tentukan N agar sisa "
        "∑ 1/3^k di bawah 10⁻⁵.",
        "Pembahasan tidak memakai deret geometri dengan rasio negatif pada contoh taksiran; contoh dipilih positif.",
        "Subbab ini melanjutkan Subbab A dan memakai rumus jumlah geometri Bab 2.",
        "Memakai suku terakhir sebagai batas sisa tanpa memeriksa rasionya.",
        S4,
    ),
    s(
        "Taksiran deret berganti tanda",
        "Pembaca mampu menaksir jumlah deret berganti tanda dengan batas galat dari suku berikutnya.",
        ["Batas galat b_{N+1}", "Arah galat", "Pemilihan N"],
        "Pada deret berganti tanda yang memenuhi syarat uji, galat taksiran tidak melebihi suku pertama yang dibuang. "
        "Batas ini sangat praktis karena mudah dihitung.",
        "Hentikan pada N, ambil suku ke-N+1 sebagai batas galat, lalu pilih N agar batasnya memenuhi toleransi.",
        "Contoh: deret harmonik berganti tanda dengan N = 10 memberi galat di bawah 1/11 ≈ 0,0909. Latihan: tentukan N "
        "agar galatnya di bawah 0,01.",
        "Pembahasan tidak menurunkan ulang batas galat; batas dipakai sebagai akibat syarat uji Bab 13.",
        "Subbab ini melanjutkan Subbab A dan memakai batas galat Bab 13 Subbab E.",
        "Memakai suku ke-N sebagai batas galat, bukan suku ke-N+1.",
        S1,
    ),
    s(
        "Taksiran deret p lewat integral",
        "Pembaca mampu menaksir jumlah deret p dengan batas sisa dari integral.",
        ["Batas sisa lewat integral", "Perhitungan N", "Ketelitian hasil"],
        "Pada deret p, sisa setelah N suku dibatasi oleh integral fungsi pada [N, ∞). Batas ini dipakai untuk memilih N "
        "agar ketelitian tertentu tercapai.",
        "Tulis batas sisa lewat integral, selesaikan ketaksamaan terhadap N, lalu hitung S_N dengan N itu.",
        "Contoh: untuk ∑ 1/k², sisa setelah N suku kurang dari 1/N sehingga N = 1000 memberi galat di bawah 0,001. "
        "Latihan: tentukan N untuk galat ∑ 1/k⁴ di bawah 10⁻⁶.",
        "Pembahasan tidak memakai taksiran sisa yang lebih tajam; batas integral dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan memakai taksiran sisa Bab 6 Subbab E.",
        "Menggunakan integral dari 0 sebagai batas sisa sehingga nilainya tidak berhingga.",
        S3,
    ),
    s(
        "Menaksir konstanta yang dikenal",
        "Pembaca mampu memakai deret untuk menaksir konstanta seperti π dan e beserta ketelitiannya.",
        ["Deret untuk π", "Deret untuk e", "Perbandingan ketelitian"],
        "Beberapa konstanta dapat ditaksir lewat deret yang sudah dikenal. Ketelitian taksiran bergantung pada kecepatan "
        "penurunan suku, sehingga pemilihan deret menentukan banyaknya suku yang diperlukan.",
        "Pilih deret yang sesuai, hitung beberapa suku, taksir batas galatnya, lalu bandingkan dengan nilai acuan.",
        "Contoh: e ditaksir lewat ∑ 1/k! dengan 10 suku memberi 2,71828 dengan galat di bawah 3·10⁻⁷. Latihan: taksir e "
        "dengan 5 suku dan bandingkan.",
        "Pembahasan tidak menurunkan deret untuk π secara rinci; deret itu menjadi isi Buku 32 Bab 3.",
        "Subbab ini melanjutkan Subbab A sampai D dan menyiapkan studi kasus Bab 20.",
        "Membandingkan taksiran dengan nilai acuan tanpa menyebut batas galat yang dijamin.",
        S2,
    ),
    s(
        "Memilih deret yang paling cepat konvergen",
        "Pembaca mampu memilih di antara beberapa deret untuk konstanta yang sama berdasarkan kecepatan konvergensinya.",
        ["Kecepatan penurunan suku", "Banyak suku yang diperlukan", "Pilihan akhir"],
        "Deret dengan suku menurun cepat memerlukan lebih sedikit suku untuk ketelitian yang sama. Pemilihan deret "
        "karena itu memengaruhi banyaknya perhitungan.",
        "Bandingkan penurunan suku tiap deret, hitung banyak suku yang diperlukan, lalu pilih yang paling hemat.",
        "Contoh: ∑ 1/k! memerlukan 10 suku untuk 7 angka, sedangkan deret harmonik berganti tanda memerlukan ratusan. "
        "Latihan: bandingkan dua deret untuk π dari sisi banyak suku.",
        "Pembahasan tidak membahas percepatan konvergensi secara khusus; perbandingan dilakukan pada suku-suku awal.",
        "Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20.",
        "Memilih deret dengan suku terbesar pada awal tanpa memeriksa kecepatan penurunannya.",
        S1,
    ),
)

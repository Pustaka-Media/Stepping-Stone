# -*- coding: utf-8 -*-
"""bab31_c18.py — Bab 18 Buku 31: Aplikasi: Menghitung Integral melalui Deret Pangkat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 integrasi deret pangkat untuk integral sulit."
S2 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, contoh integral tanpa antiturunan elementer."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 integrasi deret untuk integral tentu."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh ∫ e^{−x²} dx lewat deret."

BAB = bab(
    "Aplikasi: Menghitung Integral melalui Deret Pangkat",
    "Bab ini memakai integrasi deret pangkat untuk menghitung integral yang tidak memiliki antiturunan elementer, lalu "
    "menaksir nilai integral tentunya.",
    "Batas galat taksiran integral memakai batas deret pembanding. Penurunan batas galat yang lebih tajam disimpan untuk "
    "Buku 32 Bab 8.",
    s(
        "Kapan deret pangkat menolong",
        "Pembaca mampu mengenali integral yang lebih mudah dihitung lewat deret daripada lewat antiturunan.",
        ["Integral tanpa antiturunan elementer", "Integran berbentuk fungsi baku", "Pilihan metode"],
        "Deret pangkat menolong bila integran memiliki deret yang mudah diperoleh tetapi antiturunannya tidak elementer, "
        "misalnya e^{−x²} atau sin(x)/x.",
        "Periksa antiturunannya, bila tidak elementer cari deret integrannya, integrasikan suku demi suku, lalu jumlahkan.",
        "Contoh: ∫ e^{−x²} dx tidak elementer tetapi dapat dihitung lewat deret. Latihan: tentukan cara untuk "
        "∫ sin(x)/x dx.",
        "Pembahasan tidak memakai metode numerik lain; perbandingan metode menjadi isi Buku 33.",
        "Subbab ini melanjutkan integrasi deret Bab 6 dan menjadi dasar Subbab B sampai E.",
        "Memaksakan antiturunan elementer pada integran yang tidak memilikinya.",
        S2,
    ),
    s(
        "Membentuk deret integran",
        "Pembaca mampu menyusun deret pangkat untuk integran sebelum diintegrasikan.",
        ["Substitusi ke deret baku", "Penggeseran pusat", "Daerah berlakunya"],
        "Deret integran diperoleh dari deret baku lewat substitusi, misalnya e^{−x²} dari deret e^u dengan u = −x². "
        "Daerah berlakunya mengikuti substitusi itu.",
        "Pilih deret baku, tentukan substitusinya, tulis deret integrannya, lalu periksa daerah berlakunya.",
        "Contoh: e^{−x²} = ∑ (−1)^k x^{2k}/k! yang berlaku untuk semua x. Latihan: susun deret untuk cos(x²).",
        "Pembahasan tidak memakai deret dengan pusat bukan nol pada integran; pusatnya nol.",
        "Subbab ini melanjutkan Subbab A dan menjadi langkah pertama perhitungan.",
        "Mensubstitusikan x² tanpa menyesuaikan pangkat pada deret bakunya.",
        S4,
    ),
    s(
        "Integrasi suku demi suku pada integral tentu",
        "Pembaca mampu menghitung integral tentu lewat integrasi deret suku demi suku.",
        ["Integrasi setiap suku", "Batas integrasi", "Penjumlahan hasil"],
        "Integral tentu dihitung dengan mengintegrasikan setiap suku deret pada batas yang diberikan, lalu menjumlahkan "
        "hasilnya. Batas harus berada di dalam daerah kekonvergenan deret.",
        "Integrasikan suku umumnya, terapkan batasnya, jumlahkan beberapa suku, lalu periksa besar sukunya.",
        "Contoh: ∫ dari 0 sampai 1 e^{−x²} dx = 1 − 1/3 + 1/10 − 1/42 + ... ≈ 0,7429, sedangkan nilai acuannya 0,7468. Latihan: hitung dua suku berikutnya.",
        "Pembahasan tidak menuntut penulisan rumus umum suku hasil integrasi secara penuh.",
        "Subbab ini melanjutkan Subbab B dan memakai integrasi suku demi suku Bab 6.",
        "Menerapkan batas di luar daerah kekonvergenan deret.",
        S1,
    ),
    s(
        "Menaksir nilai integral dan batas galatnya",
        "Pembaca mampu menaksir nilai integral tentu beserta batas galatnya.",
        ["Suku pertama yang dibuang", "Batas galat", "Pemilihan banyak suku"],
        "Galat taksiran integral dibatasi oleh jumlah suku-suku yang dibuang setelah penghentian. Untuk deret berganti "
        "tanda, batasnya adalah suku pertama yang dibuang.",
        "Hentikan pada suku ke-N, ambil suku berikutnya sebagai batas galat, lalu tulis hasil beserta batasnya.",
        "Contoh: ∫ dari 0 sampai 1 e^{−x²} dx dengan empat suku memberi 0,7429 dengan galat di bawah 0,005, dan suku kelima menurunkan galat ke bawah 0,0001. Latihan: "
        "tentukan banyak suku agar galat di bawah 10⁻⁴.",
        "Pembahasan tidak memakai batas galat integral secara umum; batas deret berganti dianggap cukup.",
        "Subbab ini melanjutkan Subbab C dan menjadi keterampilan inti bab ini.",
        "Memakai suku terakhir yang dijumlahkan sebagai batas galat.",
        S3,
    ),
    s(
        "Menuliskan hasil integral sebagai deret",
        "Pembaca mampu menuliskan antiturunan dalam bentuk deret beserta konstanta integrasinya.",
        ["Bentuk deret antiturunan", "Konstanta integrasi", "Daerah berlaku"],
        "Antiturunan yang tidak elementer dapat ditulis sebagai deret pangkat ditambah konstanta. Konstanta ditentukan "
        "oleh nilai antiturunan di titik acuan.",
        "Integrasikan deretnya, tentukan konstanta dari nilai di titik acuan, lalu tulis hasilnya beserta daerahnya.",
        "Contoh: ∫ e^{−x²} dx = ∑ (−1)^k x^{2k+1}/((2k+1) k!) dengan konstanta nol di titik asal. Latihan: tulis "
        "antiturunan sin(x)/x sebagai deret.",
        "Pembahasan tidak menuntut penulisan antiturunan dalam fungsi khusus; bentuk deret dianggap jawaban akhir.",
        "Subbab ini menutup Bab 18 dan menyambung ke latihan lintas topik Bab 19.",
        "Melupakan konstanta integrasi sehingga nilai di titik acuan tidak cocok.",
        S2,
    ),
)

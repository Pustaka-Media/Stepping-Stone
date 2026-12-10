# -*- coding: utf-8 -*-
"""bab31_c19.py — Bab 19 Buku 31: Latihan Aplikasi Lintas Topik: Operasi, Radius, dan Sisa Deret."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 soal aplikasi deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, himpunan latihan aplikasi deret."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 soal aplikasi gabungan."
S4 = "MIT OpenCourseWare 18.01SC, *Problem Set: Power Series*, soal aplikasi bertingkat."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Operasi, Radius, dan Sisa Deret",
    "Bab ini menghimpun latihan yang memadukan tiga keterampilan: operasi deret, penentuan radius, dan penaksiran sisa.",
    "Setiap latihan menuntut lebih dari satu langkah, dan jawaban dinilai lengkap hanya bila ketiga unsur itu disebut.",
    s(
        "Latihan membentuk deret lalu menentukan radiusnya",
        "Pembaca mampu membentuk deret suatu fungsi dan sekaligus menentukan radiusnya.",
        ["Pembentukan deret", "Radius hasil", "Pemeriksaan dua suku"],
        "Setelah deret dibentuk lewat operasi, radiusnya ditentukan dari deret hasilnya, bukan disalin dari deret asal "
        "bila terjadi penskalaan.",
        "Bentuk deretnya, tentukan radius hasilnya, periksa dua suku pertamanya, lalu tulis kesimpulan lengkap.",
        "Contoh: 1/(1 − 2x) memberi deret ∑ 2^k x^k dengan radius 1/2. Latihan: bentuk deret 1/(1 + 3x) dan tentukan "
        "radiusnya.",
        "Pembahasan tidak menuntut pemeriksaan titik ujung pada setiap latihan; fokusnya pada radius.",
        "Subbab ini merangkum Bab 7, Bab 8, dan Bab 2 dalam bentuk soal.",
        "Menyalin radius deret asal setelah substitusi berskala.",
        S2,
    ),
    s(
        "Latihan operasi deret dengan pemeriksaan ketunggalan",
        "Pembaca mampu memakai ketunggalan koefisien untuk memeriksa hasil operasi deret.",
        ["Hasil operasi", "Perbandingan koefisien", "Perbaikan langkah"],
        "Hasil operasi deret diperiksa dengan membandingkan koefisiennya terhadap deret acuan. Ketidaksesuaian menandakan "
        "kekeliruan pada langkah operasinya.",
        "Hitung hasil operasi, bandingkan tiga koefisien pertama dengan deret acuan, lalu perbaiki bila ada "
        "ketidaksesuaian.",
        "Contoh: hasil kali ∑ x^k dengan (1 − x) harus memberi koefisien positif pertama nol. Latihan: periksa hasil "
        "kali ∑ x^k dengan (1 − 2x).",
        "Pembahasan tidak menuntut pemeriksaan seluruh koefisien; tiga koefisien pertama dianggap cukup.",
        "Subbab ini merangkum Bab 5 dan Bab 9 dalam bentuk soal.",
        "Menerima hasil operasi yang hanya cocok pada satu koefisien.",
        S1,
    ),
    s(
        "Latihan integral tentu dan penaksiran sisa",
        "Pembaca mampu menghitung integral tentu lewat deret dan menaksir sisanya.",
        ["Integrasi deret", "Batas galat", "Banyak suku"],
        "Integral tentu lewat deret dihitung dengan mengintegrasikan suku demi suku, lalu sisa taksirannya dibatasi oleh "
        "suku pertama yang dibuang.",
        "Integrasikan deretnya, hitung beberapa suku, tentukan batas galatnya, lalu tulis hasil beserta batasnya.",
        "Contoh: ∫ dari 0 sampai 1/2 e^{−x²} dx dihitung tiga suku dengan galat di bawah 0,0003. Latihan: hitung integral "
        "yang sama dengan empat suku.",
        "Pembahasan tidak menuntut penulisan rumus antiturunan umum; bentuk deret dianggap cukup.",
        "Subbab ini merangkum Bab 18 dan Bab 17 dalam bentuk soal.",
        "Menuliskan hasil integral tanpa batas galat sehingga ketelitiannya tidak diketahui.",
        S3,
    ),
    s(
        "Latihan memilih representasi yang paling hemat",
        "Pembaca mampu memilih representasi deret yang paling sedikit memerlukan suku untuk ketelitian tertentu.",
        ["Kecepatan penurunan suku", "Banyak suku", "Pilihan akhir"],
        "Beberapa representasi dapat memberi nilai yang sama dengan banyak suku berbeda. Representasi dengan penurunan "
        "suku tercepat dipilih agar perhitungan lebih hemat.",
        "Bandingkan penurunan suku tiap representasi, hitung banyak suku yang diperlukan, lalu pilih yang paling hemat.",
        "Contoh: nilai 1/(1 − 0,1) memerlukan empat suku, sedangkan bentuk lain mungkin memerlukan lebih banyak. Latihan: "
        "bandingkan dua representasi untuk nilai yang sama.",
        "Pembahasan tidak membahas percepatan konvergensi secara khusus; perbandingan dibatasi pada suku-suku awal.",
        "Subbab ini merangkum Bab 17 dalam bentuk soal perbandingan.",
        "Memilih representasi dengan suku terbesar pada awal tanpa memeriksa penurunannya.",
        S4,
    ),
    s(
        "Latihan menulis laporan perhitungan",
        "Pembaca mampu menuliskan laporan perhitungan deret yang memuat semua unsur penting.",
        ["Struktur laporan", "Alasan langkah", "Batas galat"],
        "Laporan perhitungan memuat fungsi yang dihitung, deret yang dipakai, radius atau daerah berlakunya, hasil, dan "
        "batas galatnya. Struktur ini membuat hasil dapat diperiksa ulang.",
        "Tulis fungsinya, deretnya, daerah berlakunya, hasil, dan batas galatnya, lalu periksa kelengkapan unsurnya.",
        "Contoh: laporan untuk 1/(1 − 0,1) memuat deret geometri, radius 1, empat suku, dan batas galat 0,00011. Latihan: "
        "susun laporan untuk 1/(1 + 0,2).",
        "Pembahasan tidak mengatur format baku; kelengkapan unsur yang menjadi acuan.",
        "Subbab ini menutup Bab 19 dan menyambung ke studi kasus Bab 20.",
        "Menuliskan hasil tanpa menyebut daerah berlaku dan batas galatnya.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab27_c15.py — Bab 15 Buku 27: Tinjauan Keluarga Teorema Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 rangkuman teorema."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 rangkuman keluarga teorema."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: The Family of Integral Theorems*."

BAB = bab(
    "Tinjauan: Green, Stokes, dan Keluarga Teorema Vektor",
    "Bab ini membandingkan tiga teorema vektor dalam satu tabel syarat dan makna.",
    "Tanpa pernyataan resmi teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.",
    s(
        "Tabel wilayah dan batas ketiga teorema",
        "Pembaca mampu melengkapi tabel, lalu memakainya untuk memilih teorema.",
        ["Wilayah bidang, permukaan, dan volume", "Batas garis, kurva ruang, dan permukaan tertutup", "Contoh tiga soal"],
        "Tabel keluarga teorema memuat wilayah, batas, dan integrannya. Penyusunan tabel itu memudahkan pemilihan teorema pada soal "
        "baru.",
        "Pertama isi kolom wilayahnya, lalu kolom batasnya, kemudian kolom integrannya, misalnya tiga soal berbeda.",
        "Contoh: Green memakai wilayah bidang berbatas kurva, Stokes permukaan berbatas kurva ruang, dan Gauss volume berbatas "
        "permukaan tertutup. Latihan: lengkapi tabel untuk ketiga contoh soal.",
        "Pembahasan tidak membahas teorema vektor lain di luar ketiganya; cakupannya dibatasi tiga teorema itu.",
        "Subbab ini memakai Subbab A Bab 14 dan Subbab A Buku 26 Bab 1.",
        "Menukar batas Stokes dan Gauss pada tabel.",
        S1,
    ),
    s(
        "Kesamaan pola dan perbedaan operator",
        "Pembaca mampu menjelaskan pola, lalu membedakan operator tiap teorema.",
        ["Pola batas dan turunan", "Curl pada Green dan Stokes", "Divergensi pada Gauss"],
        "Ketiga teorema mengikuti pola yang sama, yaitu integral di batas sama dengan integral turunan di dalamnya. Operatornya "
        "berbeda: curl pada Green dan Stokes, divergensi pada Gauss.",
        "Pertama kenali batasnya, lalu tentukan operatornya, kemudian susun integrannya, misalnya tiga teorema tersebut.",
        "Contoh: teorema Green bentuk sirkulasi memakai curl, sedangkan bentuk fluksnya memakai divergensi. Latihan: tentukan operator "
        "untuk teorema Gauss.",
        "Pembahasan tidak membahas bentuk umum teorema pada lipatan; bentuk itu di luar cakupan.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 14.",
        "Memakai divergensi pada teorema Stokes sehingga integrannya salah.",
        S2,
    ),
    s(
        "Syarat yang serupa pada ketiga teorema",
        "Pembaca mampu membandingkan syarat, lalu menyusun daftar periksa bersama.",
        ["Kontinuitas medan dan turunannya", "Kehalusan batas", "Kecocokan orientasi"],
        "Ketiga teorema menuntut kontinuitas medan dan turunannya, kehalusan batas, serta kecocokan orientasi. Daftar periksa bersama "
        "itu dapat dipakai pada teorema mana pun.",
        "Pertama periksa kontinuitas, lalu kehalusan batas, kemudian orientasinya, misalnya tiga teorema tersebut.",
        "Contoh: medan bersingularitas gagal pada ketiga teorema sehingga perlu penanganan khusus. Latihan: periksa syarat untuk medan "
        "⟨1/x, 0, 0⟩ pada soal permukaan.",
        "Pembahasan tidak membahas syarat yang berbeda secara rinci; daftar dipakai bersama.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 4.",
        "Memeriksa syarat hanya pada satu teorema lalu menganggap yang lain sama.",
        S3,
    ),
    s(
        "Peta pemakaian pada soal campuran",
        "Pembaca mampu memilih teorema, lalu menjelaskan pilihan pada soal campuran.",
        ["Pemilihan berdasarkan wilayah", "Pemilihan berdasarkan besaran", "Contoh soal campuran"],
        "Soal campuran dipilih teoremanya berdasarkan wilayah dan besaran yang ditanyakan. Wilayah menentukan teorema, sedangkan "
        "besaran menentukan bentuknya.",
        "Pertama kenali wilayahnya, lalu kenali besarannya, kemudian pilih teorema dan bentuknya, misalnya soal campuran.",
        "Contoh: soal fluks keluar dari bola tertutup memakai Gauss, sedangkan soal sirkulasi pada lingkaran memakai Green. Latihan: "
        "pilih teorema untuk soal sirkulasi pada segitiga ruang.",
        "Pembahasan tidak membahas soal yang memerlukan lebih dari satu teorema; bentuk itu ada pada Bab 14.",
        "Subbab ini memakai Subbab A sampai C dan peta Bab 14.",
        "Memilih teorema dari besarannya saja tanpa melihat wilayahnya.",
        S1,
    ),
    s(
        "Kasus batas: teorema yang tampak serupa tetapi tidak berlaku",
        "Pembaca mampu mengenali jebakan, lalu memeriksa kelayakan teoremanya.",
        ["Permukaan terbuka pada soal fluks volume", "Wilayah bidang pada soal ruang", "Contoh salah pilih"],
        "Sebagian soal tampak cocok dengan satu teorema tetapi sebenarnya tidak berlaku karena wilayahnya tidak memenuhi. Pemeriksaan "
        "kelayakan wilayah mencegah kekeliruan itu.",
        "Pertama periksa wilayahnya, lalu periksa besaran yang dicari, kemudian putuskan kelayakan teoremanya, misalnya salah pilih "
        "teorema.",
        "Contoh: soal fluks pada permukaan terbuka tidak dapat diselesaikan dengan teorema Gauss. Latihan: tentukan teorema untuk fluks "
        "pada cakram terbuka.",
        "Pembahasan tidak membahas penyelesaian soal semacam itu; bentuknya ada pada Buku 21 Bab 8.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan.",
        "Memakai teorema Gauss pada permukaan yang tidak tertutup.",
        S2,
    ),
    s(
        "Rangkuman bentuk sirkulasi dan fluks",
        "Pembaca mampu membandingkan dua bentuk, lalu memilih sesuai besaran yang dicari.",
        ["Bentuk sirkulasi memakai curl", "Bentuk fluks memakai divergensi", "Contoh dua besaran"],
        "Keluarga teorema vektor memiliki dua bentuk pada tiap dimensi: bentuk sirkulasi yang memakai curl dan bentuk fluks yang "
        "memakai divergensi. Pemilihan bentuk mengikuti besaran yang dicari.",
        "Pertama kenali besarannya, lalu pilih bentuknya, kemudian periksa operatornya, misalnya dua besaran berbeda.",
        "Contoh: sirkulasi pada lingkaran memakai curl, sedangkan fluks keluar cakram memakai divergensi. Latihan: pilih bentuk untuk "
        "soal aliran keluar dari kubus.",
        "Pembahasan tidak membahas bentuk fluks pada teorema Stokes; bentuk itu jarang dipakai.",
        "Subbab ini memakai Subbab A dan Subbab A Buku 26 Bab 7.",
        "Memakai curl pada bentuk fluks sehingga hasilnya nol.",
        S3,
    ),
)

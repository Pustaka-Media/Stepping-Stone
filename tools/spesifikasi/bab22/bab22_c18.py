# -*- coding: utf-8 -*-
"""bab22_c18.py — Bab 18 Buku 22: Tinjauan Terpadu Vektor dan Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.4 dan §16.1 tinjauan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.7 dan §6.1 ringkasan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Vectors and Fields Recap*."

BAB = bab(
    "Tinjauan Terpadu Vektor dan Medan",
    "Bab ini merangkum operasi vektor dan gagasan medan dalam satu kerangka sebelum turunan medan.",
    "Tanpa tambahan rumus baru; bab ini menata ulang bahan Bab 1 sampai Bab 15.",
    s(
        "Daftar operasi vektor dan hasilnya",
        "Pembaca mampu menyusun daftar operasi vektor, lalu mencocokkan setiap operasi dengan jenis hasilnya.",
        ["Operasi yang menghasilkan skalar", "Operasi yang menghasilkan vektor", "Contoh hasil kali titik dan vektor"],
        "Operasi vektor dibedakan dari jenis hasilnya: hasil kali titik menghasilkan skalar, sedangkan hasil kali vektor "
        "menghasilkan vektor. Pencocokan itu mencegah kesalahan pada langkah berikutnya.",
        "Pertama daftarkan operasinya, lalu tentukan jenis hasilnya, kemudian cocokkan dengan pemakaiannya, misalnya hasil kali "
        "titik dan vektor.",
        "Contoh: hasil kali titik ⟨1, 2, 0⟩·⟨0, 1, 3⟩ = 2 berupa skalar, sedangkan hasil kali vektornya ⟨6, −3, 1⟩ berupa vektor. "
        "Latihan: tentukan jenis hasil penjumlahan dua vektor.",
        "Pembahasan tidak menambah operasi baru; daftar dibatasi pada operasi Bab 1 sampai Bab 3.",
        "Subbab ini memakai Bab 1 sampai Bab 3 dan menjadi dasar Subbab B.",
        "Menganggap hasil kali titik menghasilkan vektor, sehingga langkah normalkannya salah.",
        S1,
    ),
    s(
        "Peta medan dan ciri pengenalannya",
        "Pembaca mampu memakai peta medan, lalu mengenali jenis medan dari komponennya dalam satu langkah.",
        ["Ciri medan seragam", "Ciri medan radial dan sirkular", "Contoh empat medan berbeda"],
        "Peta medan memuat ciri pengenalan tiap jenis medan: komponen tetap untuk seragam, komponen sebanding posisi untuk radial, "
        "dan komponen silang untuk sirkular.",
        "Pertama periksa keseragamannya, lalu periksa pola komponennya, kemudian namai medannya, misalnya empat medan berbeda.",
        "Contoh: ⟨3, 0⟩ seragam, ⟨x, y⟩ radial, ⟨−y, x⟩ sirkular, dan ⟨y, 0⟩ nonseragam dengan arah berubah. Latihan: namai "
        "medan ⟨0, x²⟩.",
        "Pembahasan tidak membahas medan yang merupakan gabungan dua pola; bentuk itu disebut pada Bab 19.",
        "Subbab ini memakai Bab 10 dan Bab 13 serta Subbab A.",
        "Menamai medan hanya dari besarnya, padahal arahnya juga menentukan jenisnya.",
        S2,
    ),
    s(
        "Kaitan vektor dengan gradien dan normal",
        "Pembaca mampu menghubungkan gradien dengan normal, lalu memakainya pada satu contoh.",
        ["Gradien sebagai normal kurva aras", "Arah kenaikan terbesar", "Contoh f = x² + y²"],
        "Gradien berperan ganda: sebagai arah kenaikan terbesar dan sebagai normal kurva aras. Kedua peran itu dipakai bergantian "
        "sesuai kebutuhan soal.",
        "Pertama hitung gradiennya, lalu tentukan peran yang dipakai, kemudian susun jawabannya, misalnya f = x² + y².",
        "Contoh: gradien f = x² + y² di (1, 1) adalah ⟨2, 2⟩, yang sekaligus normal kurva aras x + y = 2. Latihan: tentukan "
        "normal kurva aras f = x y di (2, 1).",
        "Pembahasan tidak membahas permukaan aras tiga dimensi; peran normal di sini dibatasi kurva aras bidang.",
        "Subbab ini memakai gradien Bab 12 dan daftar operasi Subbab A.",
        "Memakai gradien sebagai arah garis singgung, sehingga normalnya tertukar.",
        S3,
    ),
    s(
        "Kesalahan yang paling sering muncul",
        "Pembaca mampu memilih kesalahan tersering, lalu menyebutkan cara menghindarinya.",
        ["Kesalahan komponen dan tanda", "Kesalahan daerah asal", "Contoh tiga kesalahan utama"],
        "Kesalahan tersering pada operasi vektor dan medan adalah komponen tertukar, tanda terbalik, dan daerah asal yang "
        "diabaikan. Ketiganya dicegah dengan titik uji dan pemeriksaan satuan.",
        "Pertama periksa komponennya, lalu periksa tandanya, kemudian periksa daerah asalnya, misalnya tiga kesalahan utama.",
        "Contoh: menukar komponen medan ⟨y, x⟩ membuat arahnya terputar 90° pada sumbu koordinat. Latihan: sebutkan cara "
        "menghindari kesalahan daerah asal.",
        "Pembahasan tidak membahas kesalahan pada operator turunan medan; daftarnya ada pada Buku 23.",
        "Subbab ini memakai Bab 15 dan Subbab A sampai C.",
        "Memeriksa hasil akhir saja tanpa memeriksa komponen dan daerah asalnya.",
        S1,
    ),
    s(
        "Alur kerja empat langkah",
        "Pembaca mampu memakai alur kerja empat langkah, lalu menerapkannya pada soal baru.",
        ["Kenali objek, pilih operasi, hitung, periksa", "Pemeriksaan pada langkah terakhir", "Contoh soal gabungan"],
        "Alur kerja empat langkah dimulai dari mengenali objek dan berakhir dengan pemeriksaan hasil. Urutan itu mencegah "
        "pengerjaan yang melompat ke perhitungan.",
        "Pertama kenali objeknya, lalu pilih operasinya, kemudian hitung, dan periksa hasilnya, misalnya soal gabungan.",
        "Contoh: soal luas segitiga diselesaikan lewat empat langkah mulai dari objek tiga titik sampai pemeriksaan luasnya. "
        "Latihan: terapkan alur itu pada soal proyeksi.",
        "Pembahasan tidak membahas alur kerja untuk turunan medan; alurnya sedikit berbeda pada Buku 23.",
        "Subbab ini memakai Subbab A sampai D dan menutup tinjauan terpadu.",
        "Melompat ke perhitungan, sehingga operasi dan pemeriksaannya tidak pernah dipilih sadar.",
        S2,
    ),
)

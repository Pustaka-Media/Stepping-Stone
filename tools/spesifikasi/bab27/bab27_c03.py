# -*- coding: utf-8 -*-
"""bab27_c03.py — Bab 3 Buku 27: Bentuk Standar Teorema Stokes."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 bentuk standar."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 bentuk Stokes."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Standard Form of Stokes*."

BAB = bab(
    "Bentuk Standar Teorema Stokes",
    "Bab ini menuliskan bentuk integral garis sama dengan integral curl pada permukaan beserta notasinya.",
    "Tanpa bentuk diferensial tingkat lanjut; notasi yang dipakai dibatasi pada ∮F · dr dan ∬curl F · n dS.",
    s(
        "Notasi kedua sisi teorema",
        "Pembaca mampu menuliskan kedua sisi, lalu mengenali lambangnya.",
        ["Notasi ∮F · dr", "Notasi ∬curl F · n dS", "Contoh permukaan datar"],
        "Sisi kiri teorema adalah integral garis medan sepanjang batas, sedangkan sisi kanan integral permukaan curl medan pada "
        "permukaan pembentangnya. Keduanya dihubungkan oleh orientasi yang konsisten.",
        "Pertama tuliskan sisi garisnya, lalu sisi permukaannya, kemudian periksa orientasi keduanya, misalnya permukaan datar.",
        "Contoh: medan ⟨−y, x, 0⟩ pada cakram satuan memberi sisi garis 2π dan sisi permukaan 2 dikali luas π. Latihan: tuliskan "
        "kedua sisi untuk medan ⟨0, x, 0⟩.",
        "Pembahasan tidak membahas notasi bentuk diferensial; notasi yang dipakai adalah notasi integral baku.",
        "Subbab ini memakai Subbab A Bab 1 dan integral permukaan Buku 21 Bab 6.",
        "Menuliskan sisi permukaan tanpa curl sehingga integrannya salah.",
        S1,
    ),
    s(
        "Bentuk komponen pada permukaan grafik",
        "Pembaca mampu menyusun bentuk komponen, lalu menerapkannya pada satu permukaan.",
        ["Permukaan z = g(x, y)", "Unsur luas dengan faktor akar", "Contoh bidang datar"],
        "Pada permukaan grafik, hasil kali curl dengan normal dituliskan dalam komponennya lalu dikalikan unsur luas. Bentuk itu "
        "memudahkan penilaian integral permukaan.",
        "Pertama hitung curl-nya, lalu tentukan normal permukaannya, kemudian susun integrannya, misalnya bidang datar.",
        "Contoh: permukaan z = 0 memiliki normal ⟨0, 0, 1⟩ sehingga hanya komponen z curl yang berperan. Latihan: susun integrannya "
        "untuk permukaan z = x.",
        "Pembahasan tidak membahas permukaan dengan gradien tak terbatas; contoh memakai grafik halus.",
        "Subbab ini memakai Subbab A dan permukaan grafik Buku 21 Bab 6.",
        "Menghilangkan faktor akar pada unsur luas.",
        S2,
    ),
    s(
        "Kesesuaian dengan teorema Green pada bidang datar",
        "Pembaca mampu menunjukkan kesesuaian, lalu memakai hasilnya sebagai pemeriksaan.",
        ["Normal tegak pada bidang datar", "Kembalinya bentuk Green", "Contoh cakram mendatar"],
        "Pada bidang datar mendatar, normal permukaannya tegak sehingga hanya komponen z curl yang berperan. Hasilnya kembali menjadi "
        "bentuk sirkulasi teorema Green.",
        "Pertama tetapkan bidang datarnya, lalu hitung komponen z curl, kemudian bandingkan dengan teorema Green, misalnya cakram "
        "mendatar.",
        "Contoh: medan bidang pada cakram mendatar memberi hasil yang sama dengan teorema Green. Latihan: periksa kesesuaian pada "
        "persegi mendatar.",
        "Pembahasan tidak membahas bidang datar miring; bentuk itu memerlukan seluruh komponen curl.",
        "Subbab ini memakai Subbab A dan Subbab B Bab 1.",
        "Memakai bentuk Green pada bidang miring tanpa menyesuaikan normalnya.",
        S3,
    ),
    s(
        "Tafsir sisi permukaan sebagai jumlah putaran",
        "Pembaca mampu menafsirkan sisi permukaan, lalu menghubungkannya dengan sirkulasi batas.",
        ["Curl sebagai putaran lokal", "Penjumlahan atas permukaan", "Contoh permukaan lengkung"],
        "Sisi permukaan teorema menjumlahkan putaran lokal di seluruh titik permukaan. Jumlah itu sama dengan sirkulasi sepanjang "
        "batasnya.",
        "Pertama hitung putaran lokalnya, lalu integralkan atas permukaan, kemudian bandingkan dengan sirkulasi batasnya, misalnya "
        "permukaan lengkung.",
        "Contoh: putaran tetap 2 pada cakram seluas π memberi sirkulasi 2π. Latihan: tafsirkan hasil 6 pada permukaan seluas 3.",
        "Pembahasan tidak membahas putaran yang berubah tanda pada permukaan; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan tafsir curl Buku 23 Bab 7.",
        "Menganggap sirkulasi hanya ditentukan putaran di batasnya.",
        S1,
    ),
    s(
        "Kasus batas: bentuk standar pada permukaan tertutup",
        "Pembaca mampu mengenali batas kasus, lalu mengalihkan ke teorema yang tepat.",
        ["Permukaan tertutup tanpa batas", "Pengalihan ke teorema Gauss", "Contoh bola tertutup"],
        "Permukaan tertutup tidak memiliki batas sehingga teorema Stokes tidak dapat dipakai langsung. Permukaan semacam itu menjadi "
        "wilayah teorema Gauss.",
        "Pertama periksa apakah permukaannya tertutup, lalu pilih teoremanya, kemudian sesuaikan notasinya, misalnya bola tertutup.",
        "Contoh: bola tertutup tidak memiliki lintasan batas sehingga diselesaikan dengan teorema Gauss. Latihan: tentukan teorema "
        "untuk permukaan kubus tertutup.",
        "Pembahasan tidak membahas pernyataan teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian bentuk standar.",
        "Memakai teorema Stokes pada permukaan tertutup tanpa batas.",
        S2,
    ),
)

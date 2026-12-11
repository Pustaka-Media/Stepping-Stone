# -*- coding: utf-8 -*-
"""bab32_c16.py — Bab 16 Buku 32: Peta Keputusan: Aproksimasi Linear, Pangkat, atau Taylor."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10–11.11 pemilihan bentuk aproksimasi."
S2 = "Paul's Online Math Notes, *Calculus II — Applications of Series*, urutan pemilihan aproksimasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 ringkasan pemilihan aproksimasi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Taylor Series*, contoh pemilihan bentuk aproksimasi."

BAB = bab(
    "Peta Keputusan: Aproksimasi Linear, Pangkat, atau Taylor",
    "Bab ini menyusun peta pemilihan bentuk aproksimasi: linear untuk perkiraan cepat, deret pangkat baku untuk fungsi "
    "yang sudah dikenal, dan Taylor untuk pusat sembarang.",
    "Peta ini bersifat praktis dan tidak menambah teorema. Setiap cabang merujuk pada bab tempat bentuk itu dibangun.",
    s(
        "Kapan aproksimasi linear cukup",
        "Pembaca mampu memilih aproksimasi linear untuk perkiraan cepat dengan toleransi longgar.",
        ["Toleransi longgar", "Titik sangat dekat pusat", "Biaya hitung rendah"],
        "Aproksimasi linear cukup bila titik sangat dekat pusat dan toleransi yang diminta longgar. Untuk tuntutan yang "
        "lebih ketat, orde harus dinaikkan.",
        "Periksa jarak ke pusat dan toleransinya, bila keduanya longgar pakai linear, bila tidak naikkan orde.",
        "Contoh: √1,01 dengan linear memberi 1,005 dan galatnya 0,0000124. Latihan: periksa kecukupannya untuk toleransi "
        "10⁻⁵.",
        "Pembahasan tidak menuntut perhitungan galat linear secara khusus; perbandingan dengan nilai acuan dianggap cukup.",
        "Subbab ini melanjutkan gagasan aproksimasi Bab 1 dan menjadi cabang pertama peta.",
        "Memakai aproksimasi linear untuk titik yang jauh dari pusat.",
        S2,
    ),
    s(
        "Kapan deret baku dipakai",
        "Pembaca mampu memilih deret baku untuk fungsi yang sudah memiliki pengembangan terkenal.",
        ["Fungsi elementer", "Pusat nol", "Suku sudah tersedia"],
        "Untuk fungsi elementer di pusat nol, deret baku lebih cepat dipakai daripada menurunkan ulang. Substitusi "
        "sederhana dapat memperluas pemakaiannya.",
        "Kenali fungsinya, pilih deret bakunya, lakukan substitusi bila perlu, lalu tentukan daerah berlakunya.",
        "Contoh: e^{−x²} memakai deret baku e^u dengan u = −x². Latihan: pilih deret baku untuk cos(2x).",
        "Pembahasan tidak memakai deret baku yang tidak dibahas pada bab sebelumnya.",
        "Subbab ini melanjutkan Subbab A dan merangkum Bab 3 sampai Bab 5.",
        "Menurunkan ulang fungsi elementer padahal deret bakunya sudah tersedia.",
        S1,
    ),
    s(
        "Kapan Taylor pada pusat sembarang diperlukan",
        "Pembaca mampu mengenali situasi yang menuntut pengembangan pada pusat selain nol.",
        ["Sasaran jauh dari nol", "Fungsi rasional berpusat a", "Tuntutan ketelitian tinggi"],
        "Pengembangan pada pusat sembarang diperlukan bila sasaran jauh dari nol atau bila fungsinya memiliki singularitas "
        "dekat sasaran. Pusat dipilih dekat sasaran agar orde tetap rendah.",
        "Periksa jarak sasaran ke nol, tentukan pusat yang dekat, lalu kembangkan di pusat itu.",
        "Contoh: menghampiri ln(1,5) lebih hemat dengan pusat 1 daripada pusat 0. Latihan: pilih pusat untuk menghampiri "
        "√4,2.",
        "Pembahasan tidak membahas pemilihan pusat secara optimasi numerik.",
        "Subbab ini melanjutkan Subbab B dan merangkum Bab 6.",
        "Memaksa pusat nol untuk sasaran yang jauh sehingga orde melonjak.",
        S4,
    ),
    s(
        "Kapan pendekatan numerik lain lebih tepat",
        "Pembaca mampu mengenali kasus yang lebih baik diselesaikan dengan metode numerik lain.",
        ["Fungsi tanpa deret mudah", "Tuntutan galat mesin", "Peralihan ke Buku 33"],
        "Bila fungsi tidak memiliki deret yang mudah atau tuntutan ketelitiannya mendekati batas mesin, metode numerik "
        "khusus lebih tepat. Pembahasannya ada pada Buku 33.",
        "Periksa ketersediaan deret dan tuntutan ketelitiannya, bila tidak memadai beralih ke metode numerik Buku 33.",
        "Contoh: penyelesaian persamaan yang tidak memiliki bentuk tertutup lebih tepat ditangani metode numerik. Latihan: "
        "tentukan cara untuk menyelesaikan x = cos x.",
        "Pembahasan tidak membahas algoritme numerik; hanya arah peralihan yang ditunjukkan.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi batas buku ini.",
        "Memaksakan ekspansi Taylor pada masalah yang bukan masalah aproksimasi fungsi.",
        S3,
    ),
    s(
        "Menyusun peta pemilihan sendiri",
        "Pembaca mampu menyusun catatan pemilihan aproksimasi yang dapat dipakai ulang.",
        ["Catatan bentuk dan syarat", "Alasan pemilihan", "Pembaruan catatan"],
        "Catatan pemilihan memuat bentuk aproksimasi, syarat pemakaiannya, dan alasan pemilihannya. Catatan diperbarui "
        "setiap kali menemukan bentuk baru.",
        "Catat bentuk, syarat, dan alasan, lalu tambahkan baris baru saat menemukan kasus yang belum tercatat.",
        "Contoh: catatan memuat baris 'sasaran jauh → Taylor di pusat dekat'. Latihan: tambahkan tiga baris dari soal yang "
        "sudah dikerjakan.",
        "Pembahasan tidak mengatur format catatan; kelengkapan isinya yang menjadi acuan.",
        "Subbab ini menutup Bab 16 dan menyambung ke tinjauan terpadu Bab 17.",
        "Mencatat bentuk tanpa mencatat syaratnya sehingga catatan menyesatkan.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab31_c13.py — Bab 13 Buku 31: Kesalahan Umum pada Deret Pangkat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.9 catatan peringatan deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, bagian kesalahan lazim pada deret pangkat."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 peringatan pada operasi deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, catatan kekeliruan mahasiswa."

BAB = bab(
    "Kesalahan Umum pada Deret Pangkat",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada penentuan radius, pemeriksaan titik ujung, dan "
    "operasi deret pangkat.",
    "Bab ini tidak menambah materi baru. Setiap butir dikaitkan ke bab tempat aturan yang benar dibangun, sehingga "
    "pembaca dapat kembali ke sumbernya.",
    s(
        "Menyamakan radius dengan limit nisbah",
        "Pembaca mampu menghindari kekeliruan pembalikan nilai radius.",
        ["Rumus R = 1/L", "Pembalikan nilai", "Pemeriksaan hasil"],
        "Radius adalah kebalikan dari limit nisbah koefisien. Mengambil R sama dengan L membalik hasilnya, sehingga deret "
        "yang seharusnya beradius 2 dilaporkan beradius 1/2.",
        "Hitung L lebih dahulu, ambil kebalikannya, lalu periksa hasilnya dengan titik singular atau uji pada satu nilai x.",
        "Contoh: koefisien 2^k memberi L = 2 sehingga R = 1/2, bukan 2. Latihan: perbaiki perhitungan R untuk "
        "koefisien 3^k.",
        "Pembahasan tidak memakai rumus radius dari akar koefisien secara terpisah; rumusnya ekuivalen.",
        "Subbab ini merujuk pada Bab 2 Subbab B dan menjadi peringatan pertama bab ini.",
        "Menuliskan R = L sehingga seluruh interval menjadi terbalik.",
        S2,
    ),
    s(
        "Lupa memeriksa titik ujung",
        "Pembaca mampu menyelesaikan pemeriksaan sampai titik ujung.",
        ["Selang terbuka bukan jawaban akhir", "Pemeriksaan uji bilangan", "Penulisan selang"],
        "Radius hanya memberi selang terbuka. Tanpa pemeriksaan titik ujung, jawaban belum lengkap dan sering keliru "
        "pada batasnya.",
        "Tulis selang terbuka, substitusikan kedua titik ujung, periksa dengan uji bilangan, lalu susun notasi selang.",
        "Contoh: ∑ x^k/k berinterval [−1, 1), bukan (−1, 1). Latihan: lengkapi interval ∑ x^k/k².",
        "Pembahasan tidak memakai uji rasio di titik ujung karena hasilnya tidak tegas di sana.",
        "Subbab ini merujuk pada Bab 3 Subbab B sampai D.",
        "Menuliskan selang terbuka sebagai jawaban akhir tanpa memeriksa batasnya.",
        S1,
    ),
    s(
        "Menggeser indeks tanpa menyesuaikan pangkat",
        "Pembaca mampu memeriksa kesesuaian pangkat setelah pergeseran indeks.",
        ["Pergeseran indeks", "Penyesuaian pangkat", "Pemeriksaan dua suku"],
        "Pergeseran indeks menuntut penyesuaian pangkat dan koefisien sekaligus. Bila hanya indeksnya yang diubah, "
        "sukunya bergeser dan hasilnya salah.",
        "Geser indeksnya, sesuaikan pangkat dan koefisiennya, lalu periksa dua suku pertama hasilnya.",
        "Contoh: ∑ dari k=1 x^k bukan sama dengan ∑ dari k=0 x^k. Latihan: perbaiki penulisan ∑ dari k=2 x^k dalam "
        "indeks mulai nol.",
        "Pembahasan tidak memakai pergeseran ganda; satu pergeseran per langkah.",
        "Subbab ini merujuk pada Bab 4 Subbab B dan Bab 6 Subbab A.",
        "Mengubah indeks tanpa mengubah pangkat sehingga sukunya bergeser.",
        S3,
    ),
    s(
        "Memakai hasil operasi di luar daerahnya",
        "Pembaca mampu memeriksa daerah kekonvergenan sebelum memakai hasil operasi.",
        ["Daerah hasil operasi", "Irisan daerah", "Titik batas"],
        "Hasil operasi deret hanya berlaku di irisan daerah kedua deret. Memakainya di luar daerah itu menghasilkan "
        "kesimpulan yang tidak sah.",
        "Tentukan daerah hasil, periksa titik yang dipakai, lalu gunakan hasil operasi hanya bila titiknya di dalam daerah.",
        "Contoh: hasil kali dua deret beradius 1 hanya berlaku untuk |x| < 1. Latihan: periksa keabsahan pemakaian di "
        "x = 1,5.",
        "Pembahasan tidak membahas kemungkinan hasil operasi berlaku lebih luas; kasus itu diabaikan.",
        "Subbab ini merujuk pada Bab 4 Subbab D dan Bab 5 Subbab D.",
        "Menggunakan hasil operasi pada nilai x di luar radius tanpa pemeriksaan.",
        S4,
    ),
    s(
        "Melupakan konstanta integrasi",
        "Pembaca mampu menentukan konstanta integrasi dari nilai di pusat deret.",
        ["Konstanta integrasi", "Nilai di pusat", "Pemeriksaan hasil"],
        "Integrasi deret pangkat menghasilkan konstanta yang ditentukan oleh nilai fungsi di pusat. Mengabaikannya "
        "membuat hasilnya meleset sebesar konstanta itu.",
        "Integrasikan suku demi suku, tentukan konstanta dari nilai di pusat, lalu periksa hasilnya di satu titik.",
        "Contoh: integral ∑ x^k adalah ∑ x^{k+1}/(k+1) yang bernilai 0 di pusat sehingga konstantanya nol. Latihan: "
        "tentukan konstanta untuk integral ∑ x^k/2^k.",
        "Pembahasan tidak membahas integrasi dengan batas bawah bukan pusat; kasus itu dihindari.",
        "Subbab ini merujuk pada integrasi deret Bab 6 Subbab B.",
        "Menuliskan hasil integrasi tanpa konstanta sehingga nilainya di pusat tidak cocok.",
        S1,
    ),
    s(
        "Menganggap daerah kekonvergenan tidak berubah",
        "Pembaca mampu memeriksa perubahan radius setelah substitusi dan operasi.",
        ["Substitusi berskala", "Radius baru", "Perubahan titik ujung"],
        "Substitusi berskala mengubah radius, sedangkan pergeseran pusat tidak. Menerapkan aturan yang sama pada kedua "
        "operasi menimbulkan kekeliruan.",
        "Kenali jenis operasinya, hitung radius baru bila ada penskalaan, lalu periksa titik ujung barunya.",
        "Contoh: ∑ (3x)^k memiliki radius 1/3, bukan 1. Latihan: tentukan radius ∑ (x − 1)^k/4^k.",
        "Pembahasan tidak memakai substitusi yang mengubah bentuk koefisien secara rumit.",
        "Subbab ini merujuk pada Bab 8 Subbab A dan C, lalu menutup rangkaian kesalahan umum pada Bab 13.",
        "Menyalin radius deret asal setelah substitusi berskala.",
        S2,
    ),
)

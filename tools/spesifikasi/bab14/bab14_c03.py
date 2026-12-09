# -*- coding: utf-8 -*-
"""bab14_c03.py — Bab 3 Buku 14: Kerja Pegas dan Gaya Pemulih."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kerja Pegas dan Gaya Pemulih",
    "Pegas memberi contoh gaya yang berubah secara linear terhadap simpangan. Bab ini memakai pegas untuk membangun "
    "kebiasaan membaca konstanta dan satuan sebelum mengintegralkan.",
    s(
        "Hukum Hooke dan gaya pemulih",
        "Pembaca mampu menjelaskan hukum Hooke, lalu menuliskan gaya pemulih sebuah pegas.",
        [
            "F = kx dengan k konstanta pegas",
            "Arah gaya pemulih berlawanan simpangan",
            "Contoh pegas k = 200 N/m pada simpangan 0,1 m",
        ],
        "Gaya pemulih pegas sebanding dengan simpangannya dan berarah kembali ke posisi setimbang. Pada pembahasan kerja, "
        "yang dipakai adalah besarnya gaya yang harus dilawan.",
        "Pertama tentukan konstanta pegasnya, lalu hitung gayanya pada simpangan tertentu, kemudian tentukan arahnya, "
        "misalnya k = 200 N/m.",
        "Contoh: pegas k = 200 N/m pada simpangan 0,1 m memberi gaya 20 N. Latihan: hitung gaya pada simpangan 0,25 m bila "
        "k = 120 N/m.",
        "Pembahasan tidak membahas pegas yang melewati batas elastisnya; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 2 Subbab C dan menjadi dasar bab ini.",
        "Menghilangkan arah pemulih, sehingga tanda kerja pada penarikan dan pelepasan tertukar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 hukum Hooke.",
    ),
    s(
        "Kerja untuk menarik pegas",
        "Pembaca mampu menghitung kerja penarikan pegas, lalu memeriksa hasilnya melalui gaya rata-rata.",
        [
            "W = ½kx² dari simpangan nol",
            "Peran kuadrat simpangan",
            "Contoh k = 200 N/m ditarik 0,1 m",
        ],
        "Kerja penarikan pegas sebanding dengan kuadrat simpangan, bukan simpangan itu sendiri. Akibatnya menarik dua kali "
        "lebih jauh memerlukan kerja empat kali lebih besar.",
        "Pertama susun gaya pegasnya, lalu integralkan pada simpangan, kemudian periksa hasilnya, misalnya k = 200 N/m.",
        "Contoh: menarik pegas k = 200 N/m sejauh 0,1 m memerlukan kerja 1 J. Latihan: hitung kerja untuk menarik pegas "
        "k = 100 N/m sejauh 0,2 m.",
        "Pembahasan tidak membahas kehilangan energi karena gesekan; bentuk itu diabaikan pada model sederhana.",
        "Subbab ini memakai Subbab A dan Bab 2 Subbab C.",
        "Menganggap kerja sebanding simpangan, sehingga hasilnya menjadi setengah dari nilai yang benar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 kerja pegas.",
    ),
    s(
        "Kerja dari satu simpangan ke simpangan lain",
        "Pembaca mampu menghitung kerja pegas antara dua simpangan, lalu menjelaskan mengapa batas nol tidak perlu.",
        [
            "W = ½k(x₂² − x₁²)",
            "Pemilihan batas selain nol",
            "Contoh pegas ditarik dari 0,1 m ke 0,2 m",
        ],
        "Kerja pegas antara dua simpangan dihitung dari selisih kuadrat kedua simpangan. Batas bawah tidak harus nol, dan "
        "memilih nol hanya berlaku bila pegas mulai dari posisi setimbang.",
        "Pertama tentukan kedua simpangannya, lalu susun batas integralnya, kemudian hitung, misalnya dari 0,1 m ke "
        "0,2 m.",
        "Contoh: pegas k = 200 N/m yang ditarik dari 0,1 m ke 0,2 m memerlukan kerja 3 J. Latihan: hitung kerja pegas "
        "k = 100 N/m dari 0,1 m ke 0,3 m.",
        "Pembahasan tidak membahas kerja yang dikembalikan pegas; bentuk itu bertanda berlawanan dengan penarikan.",
        "Subbab ini memakai Subbab B dan menjadi perluasan batas.",
        "Memakai simpangan awal nol padahal pegas sudah tertarik, sehingga kerjanya terlalu besar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 kerja antara dua simpangan.",
    ),
    s(
        "Membaca konstanta pegas dari data",
        "Pembaca mampu menentukan konstanta pegas dari data pengukuran, lalu memakainya pada perhitungan kerja.",
        [
            "Konstanta sebagai kemiringan hubungan gaya dan simpangan",
            "Pemeriksaan satuan konstanta",
            "Contoh gaya 20 N pada simpangan 0,1 m",
        ],
        "Konstanta pegas dibaca dari perbandingan gaya dan simpangan pada data. Satuannya newton per meter, dan "
        "pemeriksaan satuan itu mencegah kekeliruan pada hasil kerjanya.",
        "Pertama ambil satu pasangan data, lalu bagi gaya dengan simpangannya, kemudian periksa satuannya, misalnya 20 N "
        "pada 0,1 m.",
        "Contoh: gaya 20 N pada simpangan 0,1 m memberi k = 200 N/m. Latihan: tentukan k dari gaya 45 N pada simpangan "
        "0,3 m.",
        "Pembahasan tidak membahas pencocokan garis melalui regresi; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Subbab A dan menjadi keterampilan data.",
        "Membagi simpangan dengan gaya, sehingga satuannya terbalik dan hasil kerjanya keliru.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 konstanta pegas dari data.",
    ),
    s(
        "Kasus batas: pegas yang sudah tertarik sebelum diukur",
        "Pembaca mampu menangani pegas yang sudah tertarik pada awal pengukuran, lalu menyesuaikan batas integralnya.",
        [
            "Simpangan awal bukan nol",
            "Pergeseran titik acuan",
            "Contoh pegas ditarik dari 0,2 m ke 0,5 m",
        ],
        "Pegas yang sudah tertarik pada awal pengukuran tetap memakai rumus yang sama, asalkan simpangannya diukur dari "
        "posisi setimbang, bukan dari posisi awal pengamatan.",
        "Pertama tetapkan posisi setimbangnya, lalu ukur simpangan dari titik itu, kemudian integralkan, misalnya dari "
        "0,2 m ke 0,5 m.",
        "Contoh: pegas k = 200 N/m dari 0,2 m ke 0,5 m memberi kerja 21 J. Latihan: hitung kerja pegas k = 80 N/m dari "
        "0,1 m ke 0,4 m.",
        "Pembahasan tidak membahas pegas yang dipasang miring; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab C dan menjadi peringatan titik acuan.",
        "Mengukur simpangan dari posisi awal pengamatan, sehingga batas integralnya tidak sesuai posisi setimbang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 titik acuan pegas.",
    ),
)

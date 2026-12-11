# -*- coding: utf-8 -*-
"""bab34_c12.py — Bab 12 Buku 34: Kesalahan Umum Deret Fourier."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 kekeliruan lazim pada perhitungan koefisien."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, peringatan tentang periode dan batas integral."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, daftar kesalahan mahasiswa pada deret Fourier."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 pemeriksaan integral trigonometri."

BAB = bab(
    "Kesalahan Umum Deret Fourier",
    "Bab ini mengumpulkan kekeliruan yang paling sering muncul pada perhitungan deret Fourier, mulai dari periode yang keliru "
    "sampai penulisan deret yang tidak lengkap.",
    "Pembahasan bersifat pemeriksaan praktis. Setiap kekeliruan ditampilkan dengan contoh hitung yang memperlihatkan "
    "akibatnya.",
    s(
        "Salah menentukan periode",
        "Pembaca mampu menentukan periode fungsi dengan benar sebelum menghitung koefisien.",
        ["Panjang satu gelombang penuh", "Batas integral", "Pembagi koefisien"],
        "Periode adalah panjang satu gelombang penuh, bukan setengah panjang selang yang digambar. Kekeliruan menentukan "
        "periode membuat batas integral dan pembagi koefisien ikut salah.",
        "Periksa pengulangan fungsi, ukur satu gelombang penuh, tentukan L, lalu susun batas integral dan pembaginya.",
        "Contoh: fungsi yang berulang setiap 4 satuan memiliki periode 4 sehingga L = 2. Latihan: tentukan L untuk fungsi "
        "berulang setiap 6 satuan.",
        "Pembahasan tidak membahas fungsi dengan dua periode berbeda; fungsi tunggal dianggap kasus yang ditangani.",
        "Subbab ini melanjutkan periode umum Bab 4 dan menjadi kekeliruan pertama.",
        "Mengambil setengah panjang grafik sebagai periode sehingga harmoniknya terlalu rapat.",
        S2,
    ),
    s(
        "Memakai batas integral yang tidak sesuai periode",
        "Pembaca mampu memasang batas integral yang tepat untuk periode yang dipilih.",
        ["Batas selebar satu periode", "Selang simetris", "Kesetaraan hasil"],
        "Batas integral koefisien harus selebar satu periode penuh. Batas selebar setengah periode atau lebih dari satu "
        "periode menghasilkan koefisien yang keliru.",
        "Periksa lebar batas, bandingkan dengan periode, lalu sesuaikan sebelum menghitung.",
        "Contoh: fungsi berperiode 2 diintegralkan dari 0 sampai 2, bukan 0 sampai 1. Latihan: perbaiki batas untuk fungsi "
        "berperiode 3.",
        "Pembahasan tidak membahas pemilihan titik awal batas; lebar batas yang ditekankan.",
        "Subbab ini melanjutkan Subbab A dan menjadi kekeliruan kedua.",
        "Memakai batas 0 sampai π untuk fungsi berperiode 2π lalu mengira hasilnya sudah benar.",
        S1,
    ),
    s(
        "Lupa faktor seperdua pada suku tetap",
        "Pembaca mampu menempatkan faktor seperdua pada suku tetap secara benar.",
        ["Rumus suku tetap", "Bentuk deret", "Pemeriksaan rata-rata"],
        "Suku tetap dihitung dengan pembagi 2L, sehingga nilainya adalah dua kali rata-rata fungsi. Dalam deret, suku tetap itu "
        "ditulis sebagai setengahnya.",
        "Hitung suku tetap dengan pembagi 2L, tulis setengahnya di depan deret, lalu periksa dengan rata-rata fungsi.",
        "Contoh: fungsi x pada 0 sampai 2 memiliki suku tetap 2 sehingga deretnya dimulai dengan 1. Latihan: periksa suku "
        "tetap fungsi 2x pada selang yang sama.",
        "Pembahasan tidak membahas dua bentuk penulisan yang berbeda; satu bentuk dipakai secara konsisten.",
        "Subbab ini melanjutkan Subbab A dan menjadi kekeliruan ketiga.",
        "Menulis suku tetap penuh di depan deret sehingga seluruh nilai deret menjadi dua kali terlalu besar.",
        S4,
    ),
    s(
        "Menghitung koefisien untuk fungsi yang seharusnya nol",
        "Pembaca mampu menghindari perhitungan koefisien yang seharusnya nol karena paritas.",
        ["Pemeriksaan paritas", "Penghematan kerja", "Pemeriksaan hasil"],
        "Fungsi ganjil memiliki koefisien kosinus nol dan fungsi genap memiliki koefisien sinus nol. Menghitung koefisien itu "
        "membuang usaha dan membuka peluang kekeliruan tanda.",
        "Periksa paritas lebih dahulu, lewati koefisien yang seharusnya nol, lalu hitung yang tersisa.",
        "Contoh: fungsi x adalah ganjil sehingga koefisien kosinusnya nol tanpa perlu dihitung. Latihan: tentukan koefisien "
        "yang dapat dilewati untuk fungsi x².",
        "Pembahasan tidak membahas fungsi tanpa paritas; fungsi semacam itu tetap memerlukan seluruh perhitungan.",
        "Subbab ini melanjutkan Bab 5 dan menjadi kekeliruan keempat.",
        "Menghitung koefisien yang seharusnya nol lalu memaksakan hasilnya menjadi nol.",
        S3,
    ),
    s(
        "Menulis deret tanpa suku yang lengkap",
        "Pembaca mampu menuliskan deret lengkap beserta tanda kurung dan faktor di luarnya.",
        ["Faktor bersama", "Tanda kurung", "Indeks yang benar"],
        "Deret sering memuat faktor bersama di luar tanda kurung, misalnya 4/π. Faktor yang tertinggal atau tanda kurung yang "
        "salah membuat nilai deret menyimpang meskipun koefisiennya benar.",
        "Tulis faktor bersama, buka tanda kurung, masukkan setiap suku, lalu periksa satu nilai untuk memastikan hasilnya.",
        "Gelombang persegi ditulis sebagai 4/π dikali jumlah sin x + sin 3x/3 + …, bukan sebagai jumlah suku yang faktornya "
        "dipasang pada suku pertama saja. Latihan: perbaiki satu penulisan deret yang keliru.",
        "Pembahasan tidak membahas tata tulis baku; kelengkapan deret yang ditekankan.",
        "Subbab ini menutup Bab 12 dan menyambung ke latihan koefisien Bab 13.",
        "Mengeluarkan faktor bersama hanya dari suku pertama sehingga sukunya tidak seimbang.",
        S2,
    ),
)

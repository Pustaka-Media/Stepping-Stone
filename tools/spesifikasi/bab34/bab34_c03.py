# -*- coding: utf-8 -*-
"""bab34_c03.py — Bab 3 Buku 34: Rumus Koefisien Fourier dan Langkah Perhitungannya."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 rumus koefisien deret Fourier."
S2 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, penurunan koefisien lewat ortogonalitas."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 bahan integral untuk koefisien."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh perhitungan koefisien gelombang persegi."

BAB = bab(
    "Rumus Koefisien Fourier dan Langkah Perhitungannya",
    "Bab ini menurunkan rumus koefisien deret Fourier dengan memanfaatkan ortogonalitas, lalu memakainya menghitung deret "
    "beberapa gelombang sederhana.",
    "Perhitungan dibatasi pada periode 2π dan fungsi yang mudah diintegralkan bagian demi bagian. Fungsi dengan loncatan "
    "diizinkan selama integralnya berhingga.",
    s(
        "Menurunkan rumus koefisien dari ortogonalitas",
        "Pembaca mampu menjelaskan mengapa koefisien dapat dihitung satu per satu.",
        ["Pengintegralan seluruh deret", "Suku lain lenyap", "Penyelesaian satu koefisien"],
        "Bila seluruh deret diintegralkan setelah dikalikan satu gelombang dasar, semua suku lain lenyap karena ortogonal. "
        "Yang tersisa hanya suku dengan gelombang itu, sehingga koefisiennya dapat diselesaikan.",
        "Kalikan deret dengan gelombang yang dicari, integrasikan pada satu periode, pakai ortogonalitas, lalu bagi dengan "
        "nilai normanya.",
        "Contoh: mengalikan deret dengan cos x lalu mengintegralkan menyisakan hanya suku cos x. Latihan: jelaskan langkah "
        "serupa untuk suku sin 2x.",
        "Pembahasan tidak membahas penukaran urutan jumlah dan integral secara formal; pertukaran itu dianggap sah untuk "
        "fungsi yang ditangani.",
        "Subbab ini melanjutkan ortogonalitas Bab 2 dan menjadi dasar rumus koefisien.",
        "Mengintegralkan deret tanpa mengalikannya dengan gelombang dasar sehingga semua suku lenyap.",
        S2,
    ),
    s(
        "Rumus suku tetap dan rumus kosinus",
        "Pembaca mampu menuliskan dan memakai rumus suku tetap serta koefisien kosinus.",
        ["Pembagi 2π", "Pembagi π", "Faktor dua pada suku tetap"],
        "Suku tetap dihitung sebagai integral fungsi dibagi 2π, sedangkan koefisien kosinus dihitung sebagai integral fungsi "
        "kali cos nx dibagi π. Faktor pembagi itu berasal dari nilai norma yang dihitung pada Bab 2.",
        "Tentukan periode, hitung integral fungsi, bagi menurut rumus, lalu tulis koefisiennya berurutan.",
        "Contoh: untuk f(x) = x² pada −π sampai π, suku tetapnya 2π²/3 dan koefisien kosinus pertamanya −4. Latihan: hitung "
        "koefisien kosinus kedua.",
        "Pembahasan tidak membahas pemilihan bentuk suku tetap setengah atau penuh; bentuk yang dipakai dijelaskan pada "
        "contoh.",
        "Subbab ini melanjutkan Subbab A dan menjadi rumus kerja bab ini.",
        "Memakai pembagi π untuk suku tetap sehingga hasilnya dua kali terlalu besar.",
        S1,
    ),
    s(
        "Rumus koefisien sinus",
        "Pembaca mampu menghitung koefisien sinus untuk fungsi yang tidak simetris.",
        ["Pembagi π", "Fungsi ganjil", "Koefisien yang lenyap"],
        "Koefisien sinus dihitung sebagai integral fungsi kali sin nx dibagi π. Untuk fungsi genap, seluruh koefisien sinus "
        "lenyap sehingga deretnya hanya memuat kosinus.",
        "Periksa paritas fungsi, hitung integralnya, bagi dengan π, lalu tulis koefisiennya.",
        "Contoh: untuk gelombang persegi, koefisien sinus bernilai 4/(nπ) untuk n ganjil dan nol untuk n genap. Latihan: "
        "hitung koefisien sinus ketiga.",
        "Pembahasan tidak membahas fungsi yang tidak ganjil maupun genap secara terpisah; rumus umum tetap dipakai.",
        "Subbab ini melanjutkan Subbab B dan melengkapi rumus koefisien.",
        "Menghitung koefisien sinus untuk fungsi genap lalu terkejut hasilnya nol; hasil nol itu memang benar.",
        S3,
    ),
    s(
        "Langkah perhitungan yang tersusun",
        "Pembaca mampu mengerjakan perhitungan koefisien dengan urutan langkah yang tidak melewatkan pemeriksaan.",
        ["Pemeriksaan paritas", "Integrasi bagian demi bagian", "Pemeriksaan hasil nol"],
        "Perhitungan yang tersusun dimulai dari pemeriksaan paritas, dilanjutkan integrasi bagian demi bagian, dan ditutup "
        "dengan pemeriksaan apakah koefisien yang nol memang seharusnya nol.",
        "Periksa paritas, hitung suku tetap, hitung koefisien kosinus dan sinus, lalu periksa hasilnya dengan sifat paritas.",
        "Contoh: f(x) = x pada −π sampai π adalah fungsi ganjil sehingga seluruh koefisien kosinusnya nol. Latihan: tentukan "
        "koefisien mana yang nol untuk f(x) = x³.",
        "Pembahasan tidak menuntut penggunaan tabel integral; integrasi dikerjakan langsung.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi prosedur baku.",
        "Melewatkan pemeriksaan paritas sehingga menghitung integral yang sebenarnya nol.",
        S4,
    ),
    s(
        "Contoh lengkap gelombang persegi",
        "Pembaca mampu menurunkan deret Fourier gelombang persegi secara lengkap.",
        ["Nilai 1 dan −1", "Koefisien ganjil", "Penulisan deret"],
        "Gelombang persegi bernilai 1 pada selang positif dan −1 pada selang negatif memiliki suku tetap nol dan koefisien "
        "sinus 4/(nπ) untuk n ganjil. Deretnya hanya memuat sinus berindeks ganjil.",
        "Hitung suku tetap, hitung koefisien sinus, periksa indeks genap, lalu tulis deretnya.",
        "Contoh: deretnya adalah 4/π kali jumlah sin x + sin 3x/3 + sin 5x/5 dan seterusnya. Latihan: hitung nilai deret "
        "terpotong empat suku di x = π/2 dan bandingkan dengan 1.",
        "Pembahasan tidak membahas kekonvergenan di titik loncatan; hal itu dibahas pada Bab 6 dan Bab 7.",
        "Subbab ini melanjutkan Subbab B sampai D dan menjadi contoh baku.",
        "Memasukkan indeks genap ke dalam deret sehingga muncul suku yang seharusnya nol.",
        S4,
    ),
    s(
        "Contoh fungsi kuadrat dan pemeriksaan hasil",
        "Pembaca mampu menghitung deret Fourier fungsi kuadrat dan memeriksa hasilnya pada satu titik.",
        ["Fungsi genap", "Koefisien 4(−1)ⁿ/n²", "Pemeriksaan di titik nol"],
        "Fungsi x² pada −π sampai π adalah fungsi genap sehingga deretnya hanya memuat kosinus dengan koefisien 4(−1)ⁿ/n². "
        "Memasukkan x = 0 memberi deret bilangan yang dapat dibandingkan dengan nilai fungsi.",
        "Hitung suku tetap, hitung koefisien kosinus, tulis deretnya, lalu masukkan satu nilai x untuk pemeriksaan.",
        "Contoh: di x = 0 deretnya memberi π²/3 − 4 + 1 − 4/9 + … yang menuju 0. Latihan: hitung deret terpotong tiga suku di "
        "x = 0.",
        "Pembahasan tidak membahas pembuktian identitas yang muncul dari pemeriksaan; hasilnya dipakai sebagai pemeriksaan.",
        "Subbab ini menutup Bab 3 dan menyambung ke periode umum Bab 4.",
        "Memeriksa hasil pada titik loncatan yang nilai deretnya berbeda dari nilai fungsi.",
        S1,
    ),
)

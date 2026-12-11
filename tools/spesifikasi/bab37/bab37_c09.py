# -*- coding: utf-8 -*-
"""bab37_c09.py — Bab 9 Buku 37: Pendahuluan Nilai Karakteristik untuk Sistem Linear."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Review: Eigenvalues and Eigenvectors*, cara menghitung nilai karakteristik."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan nilai karakteristik."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan matriks sistem."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Eigenvalues and Eigenvectors*, algoritme lengkap untuk matriks 2×2."

BAB = bab(
    "Pendahuluan Nilai Karakteristik untuk Sistem Linear",
    "Bab ini memberi algoritme kerja menghitung nilai dan vektor karakteristik matriks 2×2 sehingga sistem linear dapat "
    "diselesaikan secara sistematis.",
    "Pembahasan dibatasi pada matriks 2×2 berkoefisien tetap dan real. Matriks berukuran lebih besar dan matriks kompleks tidak "
    "dibahas.",
    s(
        "Arti nilai karakteristik bagi sistem",
        "Pembaca mampu menjelaskan arti nilai karakteristik bagi sistem linear.",
        ["Arah tetap", "Faktor pengali", "Bentuk eksponensial"],
        "Nilai karakteristik menyatakan faktor pengali pada arah yang tidak berubah saat matriks diterapkan, sedangkan vektor "
        "karakteristik menyatakan arah itu. Pasangan keduanya memberi solusi berbentuk eksponensial pada arah tersebut.",
        "Kenali sistemnya sebagai x' = Ax, lalu tafsirkan nilai karakteristik sebagai laju pada arah tetapnya.",
        "Contoh: matriks dengan nilai −1 dan 4 memiliki satu arah yang meluruh dan satu arah yang tumbuh. Latihan: tafsirkan "
        "nilai 0 pada suatu arah.",
        "Pembahasan tidak membahas nilai karakteristik berulang yang tidak diagonalisabel; kasus berbeda dipakai.",
        "Subbab ini melanjutkan bentuk matriks Bab 2 dan menjadi gagasan utama bab.",
        "Menganggap nilai karakteristik sebagai solusi, padahal ia faktor pengali pada suatu arah.",
        S4,
    ),
    s(
        "Menghitung nilai karakteristik 2×2",
        "Pembaca mampu menghitung nilai karakteristik matriks 2×2 dengan persamaan karakteristiknya.",
        ["Jejak dan determinan", "Persamaan kuadrat", "Rumus akar"],
        "Nilai karakteristik matriks 2×2 diperoleh dari persamaan λ² − (jejak)λ + (determinan) = 0. Akar persamaan itu dapat "
        "dihitung dengan rumus kuadrat biasa.",
        "Hitung jejak dan determinannya, susun persamaan karakteristiknya, lalu hitung akarnya.",
        "Contoh: matriks dengan jejak 3 dan determinan −4 memberi λ² − 3λ − 4 = 0 dengan akar −1 dan 4. Latihan: hitung akar "
        "untuk matriks dengan jejak −5 dan determinan 6.",
        "Pembahasan tidak membahas matriks berukuran lebih besar; 2×2 dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi algoritme inti.",
        "Memakai tanda positif pada suku jejak sehingga akarnya salah.",
        S1,
    ),
    s(
        "Mencari vektor karakteristik",
        "Pembaca mampu mencari vektor karakteristik bagi setiap nilai yang diperoleh.",
        ["Substitusi nilai", "Persamaan bergantung", "Pilihan komponen"],
        "Vektor karakteristik dicari dengan mensubstitusikan nilai karakteristik ke dalam matriks (A − λI) lalu menyelesaikan "
        "sistem yang bergantung. Satu komponen dipilih bebas dan komponen lainnya ditentukan.",
        "Substitusikan nilainya, tulis sistemnya, pilih satu komponen bebas, lalu tentukan komponen lainnya.",
        "Contoh: nilai 4 pada matriks dengan entri 1, 2, 3, 2 memberi vektor karakteristik berarah (2, 3). Latihan: cari vektor "
        "untuk nilai −1 pada matriks yang sama.",
        "Pembahasan tidak membahas pemilihan skala vektor; vektor tak nol dipakai apa adanya.",
        "Subbab ini melanjutkan Subbab B dan menjadi pasangan yang diperlukan.",
        "Memakai baris yang salah sehingga sistemnya tidak konsisten dengan nilainya.",
        S3,
    ),
    s(
        "Memeriksa hasil perhitungan",
        "Pembaca mampu memeriksa nilai dan vektor karakteristik yang diperoleh.",
        ["Perkalian matriks", "Kesebandingan", "Jumlah dan hasil kali akar"],
        "Pemeriksaan dilakukan dengan mengalikan matriks dengan vektornya dan memastikan hasilnya sebanding dengan vektor itu. "
        "Jumlah akar harus sama dengan jejak dan hasil kalinya sama dengan determinan.",
        "Kalikan matriks dengan vektornya, periksa kesebandingannya, lalu periksa jumlah dan hasil kali akarnya.",
        "Contoh: matriks dengan akar −1 dan 4 harus berjejak 3 dan berdeterminan −4. Latihan: periksa pasangan yang diperoleh "
        "pada Subbab C.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi kendali mutu.",
        "Memeriksa hanya jumlah akar tanpa memeriksa vektornya.",
        S2,
    ),
    s(
        "Tiga kemungkinan jenis akar",
        "Pembaca mampu menggolongkan nilai karakteristik menjadi tiga kemungkinan.",
        ["Real berbeda", "Real berulang", "Kompleks konjugat"],
        "Persamaan karakteristik dapat memberi akar real berbeda, real berulang, atau kompleks konjugat. Ketiga kemungkinan itu "
        "menentukan bentuk solusi yang disusun pada Bab 10.",
        "Hitung diskriminan persamaan karakteristiknya, lalu golongkan akarnya menurut tiga kemungkinan itu.",
        "Contoh: diskriminan positif memberi akar real berbeda, sedangkan diskriminan negatif memberi pasangan kompleks. Latihan: "
        "golongkan akar untuk matriks dengan jejak 0 dan determinan 9.",
        "Pembahasan tidak membahas kasus diskriminan nol secara panjang; penyusunan solusinya ada di Bab 10.",
        "Subbab ini menutup Bab 9 dan menyambung ke penyelesaian sistem linear Bab 10.",
        "Menganggap diskriminan negatif berarti tidak ada solusi real sama sekali.",
        S1,
    ),
)

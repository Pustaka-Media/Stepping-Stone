# -*- coding: utf-8 -*-
"""bab24_c03.py — Bab 3 Buku 24: Notasi F·dr dan Evaluasi dengan Parameter."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.2 penilaian."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.2 penilaian integral medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Evaluating Line Integrals*."

BAB = bab(
    "Notasi F · dr dan Evaluasi dengan Parameter",
    "Bab ini menilai integral garis medan dengan mensubstitusikan parameter kurva beserta orientasinya.",
    "Tanpa pemilihan parameterisasi yang rumit; parameter selalu dipilih dari bentuk baku kurva.",
    s(
        "Langkah penilaian melalui parameter",
        "Pembaca mampu menjalankan langkah penilaian, lalu menyebutkan urutan kerjanya.",
        ["Parameterisasi, substitusi, hasil kali titik, integral", "Batas parameter yang naik", "Contoh medan pada ruas lurus"],
        "Penilaian integral medan berjalan dalam empat langkah tetap: parameterisasi kurva, substitusi medan, hasil kali titik "
        "dengan turunan parameter, lalu integrasi. Urutan itu mencegah peubah yang tersisa.",
        "Pertama parameterisasi kurvanya, lalu substitusikan medan, kemudian hitung hasil kali titiknya, dan terakhir "
        "integralkan, misalnya medan pada ruas lurus.",
        "Contoh: F = ⟨x, y⟩ pada ruas r(t) = (t, t) dengan 0 ≤ t ≤ 1 memberi ∫2t dt = 1. Latihan: hitung medan itu pada ruas "
        "r(t) = (t, 2t).",
        "Pembahasan tidak membahas parameterisasi yang menurun; batas parameter selalu naik sehingga arah diatur oleh pemilihan "
        "kurva.",
        "Subbab ini memakai integral medan Bab 1 dan kurva parametrik Buku 21 Bab 1.",
        "Mengintegralkan hasil kali titik tanpa menghitung turunan parameter, sehingga unsurnya hilang.",
        S1,
    ),
    s(
        "Penulisan P dx + Q dy",
        "Pembaca mampu menilai bentuk diferensial, lalu menyetarakannya dengan notasi vektor.",
        ["Bentuk P dx + Q dy", "Kesetaraan dengan F · dr", "Contoh lingkaran satuan"],
        "Bentuk P dx + Q dy setara dengan F · dr untuk medan bidang F = ⟨P, Q⟩. Penilaiannya memakai dx dan dy dari "
        "parameterisasi kurva.",
        "Pertama substitusikan x dan y, lalu hitung dx dan dy, kemudian integralkan pada batas parameternya, misalnya lingkaran "
        "satuan.",
        "Contoh: bentuk x dy − y dx pada lingkaran satuan dengan 0 ≤ t ≤ 2π bernilai 2π. Latihan: nilai bentuk y dx pada lingkaran "
        "yang sama.",
        "Pembahasan tidak membahas bentuk diferensial orde lebih tinggi; bentuk yang dipakai selalu orde satu.",
        "Subbab ini memakai Subbab A dan diferensial Buku 10 Bab 4.",
        "Mengganti dx dan dy dengan dt tanpa memperhatikan turunan parameternya.",
        S2,
    ),
    s(
        "Penilaian pada kurva ruang",
        "Pembaca mampu menilai integral medan ruang, lalu memeriksa ketiga komponennya.",
        ["Tiga komponen hasil kali titik", "Parameterisasi heliks", "Contoh medan ⟨z, x, y⟩"],
        "Pada kurva ruang, hasil kali titik memuat tiga suku yang masing-masing berasal dari satu komponen. Pemeriksaan pada "
        "tiap suku mencegah komponen yang terlewat.",
        "Pertama parameterisasi kurvanya, lalu hitung turunan ketiga komponennya, kemudian jumlahkan hasil kali titik tiap suku, "
        "misalnya heliks.",
        "Contoh: F = ⟨z, x, y⟩ pada heliks (cos t, sin t, t) dengan 0 ≤ t ≤ 2π memberi ∫(t(−sin t) + cos t + sin t) dt = 3π. "
        "Latihan: hitung medan ⟨0, 0, z⟩ pada heliks yang sama.",
        "Pembahasan tidak membahas kurva ruang dengan parameterisasi tidak halus; kurva pada contoh selalu halus.",
        "Subbab ini memakai Subbab A dan kurva ruang Buku 21 Bab 2.",
        "Menghitung hanya dua komponen sehingga sumbangan komponen ketiga hilang.",
        S3,
    ),
    s(
        "Orientasi pada penilaian",
        "Pembaca mampu menentukan orientasi, lalu memakai batas yang sesuai arah tempuh.",
        ["Arah tempuh dari batas parameter", "Pembalikan tanda pada arah sebaliknya", "Contoh ruas dua arah"],
        "Orientasi kurva ditentukan oleh arah pertambahan parameter. Menempuh kurva dalam arah sebaliknya membalik tanda hasil "
        "integral medan.",
        "Pertama tentukan arah tempuhnya, lalu susun batas parameternya, kemudian periksa tanda hasilnya, misalnya ruas yang "
        "ditempuh dua arah.",
        "Contoh: F = ⟨1, 0⟩ pada ruas dari (0, 0) ke (1, 0) memberi 1, sedangkan arah sebaliknya memberi −1. Latihan: hitung medan "
        "⟨0, 1⟩ pada ruas tegak dua arah.",
        "Pembahasan tidak membahas orientasi pada kurva tertutup; bentuk itu ada pada Bab 5 dan Bab 8.",
        "Subbab ini memakai Subbab A dan orientasi kurva Buku 21 Bab 5.",
        "Membalik batas parameter tanpa membalik tanda hasilnya.",
        S1,
    ),
    s(
        "Kasus batas: parameterisasi yang tidak satu-satu",
        "Pembaca mampu mengenali parameterisasi tidak satu-satu, lalu menjelaskan hasil yang berlipat.",
        ["Kurva yang tertempuh dua kali", "Hasil integral yang berlipat", "Contoh ruas bolak-balik"],
        "Parameterisasi yang menempuh kurva dua kali membuat integral terhitung dua kali. Keadaan itu dikenali dari batas "
        "parameter yang melebihi satu lintasan.",
        "Pertama periksa batas parameternya, lalu tentukan banyaknya lintasan, kemudian sesuaikan batasnya, misalnya ruas "
        "bolak-balik.",
        "Contoh: ruas dari (0, 0) ke (1, 0) lalu kembali dengan medan ⟨1, 0⟩ memberi 0, bukan 2. Latihan: hitung medan ⟨1, 0⟩ pada "
        "ruas yang ditempuh tiga kali bolak-balik.",
        "Pembahasan tidak membahas kurva yang menempuh dirinya sendiri tak berhingga kali; bentuk itu tidak muncul pada contoh.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian penilaian.",
        "Menjumlahkan hasil dua arah seolah keduanya positif, sehingga hasilnya berlipat.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab23_c01.py — Bab 1 Buku 23: Tinjauan Turunan Parsial pada Komponen Medan."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan parsial."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan parsial orde tinggi."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Partial Derivatives of Field Components*."

BAB = bab(
    "Tinjauan Turunan Parsial pada Komponen Medan",
    "Bab ini mengulang turunan parsial yang menjadi bahan baku perhitungan divergensi dan curl.",
    "Tanpa definisi divergensi dan curl; kedua operator itu dibahas pada Bab 2 dan Bab 6.",
    s(
        "Turunan parsial komponen medan",
        "Pembaca mampu menurunkan komponen medan, lalu menyebutkan peubah yang dipertahankan.",
        ["Turunan terhadap x, y, dan z", "Peubah lain dianggap tetap", "Contoh P = x² y z"],
        "Turunan parsial komponen medan dihitung terhadap satu peubah dengan peubah lain dianggap tetap. Setiap komponen medan "
        "dapat diturunkan terhadap ketiga peubah.",
        "Pertama pilih peubah turunannya, lalu anggap peubah lain tetap, kemudian turunkan seperti biasa, misalnya P = x² y z.",
        "Contoh: P = x² y z memiliki P_x = 2x y z, P_y = x² z, dan P_z = x² y. Latihan: turunkan Q = x y² terhadap ketiga peubah.",
        "Pembahasan tidak membahas turunan berarah; turunan yang dipakai hanya parsial terhadap sumbu koordinat.",
        "Subbab ini memakai turunan parsial Buku 16 Bab 2 dan komponen medan Buku 22 Bab 11.",
        "Menurunkan terhadap dua peubah sekaligus, sehingga hasilnya bukan turunan parsial.",
        S1,
    ),
    s(
        "Turunan campuran dan kesamaan urutannya",
        "Pembaca mampu menghitung turunan campuran, lalu memeriksa kesamaan urutannya.",
        ["Turunan kedua campuran", "Kesamaan urutan pada fungsi halus", "Contoh P = x³ y²"],
        "Turunan campuran adalah turunan parsial yang dilakukan dua kali terhadap peubah berbeda. Pada fungsi halus, urutan "
        "penurunannya tidak mengubah hasilnya.",
        "Pertama turunkan terhadap satu peubah, lalu turunkan hasilnya terhadap peubah lain, kemudian bandingkan dengan urutan "
        "terbalik, misalnya P = x³ y².",
        "Contoh: P = x³ y² memberi P_xy = 6x² y dan P_yx = 6x² y sehingga urutannya sama. Latihan: periksa kesamaan itu pada "
        "Q = x² y³.",
        "Pembahasan tidak membahas fungsi yang turunan campurannya tidak sama; fungsi pada contoh selalu halus.",
        "Subbab ini memakai Subbab A dan turunan orde tinggi Buku 16 Bab 3.",
        "Menganggap urutan selalu berpengaruh, sehingga hasil yang sama dianggap kekeliruan.",
        S2,
    ),
    s(
        "Menyusun tabel turunan komponen",
        "Pembaca mampu menyusun tabel turunan, lalu memakainya untuk membaca pola medan.",
        ["Tabel tiga komponen dan tiga peubah", "Pembacaan pola dari tabel", "Contoh F = ⟨x y, y z, z x⟩"],
        "Tabel turunan memuat sembilan entri untuk medan ruang, yaitu tiga komponen dikali tiga peubah. Tabel itu menjadi bahan "
        "langsung bagi divergensi dan curl.",
        "Pertama turunkan tiap komponen terhadap tiap peubah, lalu susun tabelnya, kemudian baca pola yang muncul, misalnya "
        "F = ⟨x y, y z, z x⟩.",
        "Contoh: F = ⟨x y, y z, z x⟩ memberi P_x = y, Q_y = z, dan R_z = x sehingga jumlahnya x + y + z. Latihan: susun tabel untuk "
        "F = ⟨x², y², z²⟩.",
        "Pembahasan tidak membahas medan dengan lebih dari tiga komponen; tabel selalu berukuran tiga kali tiga.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 2 serta Bab 6.",
        "Menukar baris komponen dengan kolom peubah, sehingga entri tabelnya berselisih posisi.",
        S3,
    ),
    s(
        "Turunan pada titik dan nilainya",
        "Pembaca mampu mengevaluasi turunan pada satu titik, lalu menafsirkan tandanya.",
        ["Substitusi titik setelah penurunan", "Tanda turunan sebagai arah perubahan", "Contoh P = x y² di titik (1, 2)"],
        "Turunan parsial dapat dievaluasi pada satu titik setelah penurunannya selesai. Tanda hasilnya menunjukkan arah perubahan "
        "komponen di titik itu.",
        "Pertama turunkan komponennya, lalu substitusikan titiknya, kemudian tafsirkan tandanya, misalnya P = x y² di (1, 2).",
        "Contoh: P = x y² memberi P_x = y² = 4 dan P_y = 2x y = 4 pada titik (1, 2). Latihan: evaluasi kedua turunan itu pada "
        "(2, 1).",
        "Pembahasan tidak membahas evaluasi turunan pada kurva; evaluasi di sini hanya pada satu titik.",
        "Subbab ini memakai Subbab A dan substitusi Buku 15 Bab 1.",
        "Mensubstitusikan titik sebelum menurunkan, sehingga seluruh turunannya menjadi nol.",
        S1,
    ),
    s(
        "Kasus batas: turunan yang lenyap di seluruh medan",
        "Pembaca mampu mengenali turunan yang lenyap, lalu menjelaskan artinya bagi komponen medan.",
        ["Turunan nol berarti komponen tetap terhadap peubah itu", "Perbedaan dengan komponen yang nol", "Contoh P = 3"],
        "Turunan yang lenyap di seluruh medan berarti komponen itu tidak berubah terhadap peubah tersebut. Keadaan itu berbeda "
        "dari komponen yang bernilai nol.",
        "Pertama turunkan komponennya, lalu periksa hasilnya nol, kemudian tafsirkan ketetapannya, misalnya P = 3.",
        "Contoh: P = 3 memiliki P_x = P_y = P_z = 0 sehingga komponennya tetap di seluruh ruang meskipun nilainya tidak nol. "
        "Latihan: periksa turunan P = 2y terhadap x dan y.",
        "Pembahasan tidak membahas turunan yang lenyap hanya pada satu bidang; contoh memakai ketetapan menyeluruh.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian tinjauan turunan.",
        "Menyimpulkan komponen bernilai nol dari turunannya yang nol, padahal komponennya dapat tetap bukan nol.",
        S2,
    ),
)

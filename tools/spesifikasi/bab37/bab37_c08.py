# -*- coding: utf-8 -*-
"""bab37_c08.py — Bab 8 Buku 37: Konservasi Besaran dalam Bidang Fase."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of DEs*, catatan besaran yang tetap sepanjang lintasan."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan besaran konservasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan lintasan tertutup."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Conserved Quantities*, besaran tetap dan lintasan tertutup."

BAB = bab(
    "Konservasi Besaran dalam Bidang Fase",
    "Bab ini memperkenalkan besaran yang tetap sepanjang trajektori sebagai alat tambahan untuk membaca bidang fase tanpa "
    "menyelesaikan sistem.",
    "Pembahasan dibatasi pada sistem dua peubah yang memiliki besaran konservasi sederhana. Sistem dengan lebih dari satu "
    "besaran konservasi tidak dibahas.",
    s(
        "Gagasan besaran yang tetap",
        "Pembaca mampu menjelaskan gagasan besaran yang tetap sepanjang trajektori.",
        ["Nilai tetap", "Fungsi peubah keadaan", "Satu besaran per lintasan"],
        "Besaran konservasi adalah fungsi peubah keadaan yang nilainya tetap sepanjang satu trajektori. Nilainya berbeda antar "
        "lintasan sehingga lintasan dapat dikenali dari nilai besaran itu.",
        "Cari fungsi yang turunannya nol sepanjang solusi, lalu periksa ketetapannya pada beberapa titik.",
        "Contoh: pada sistem x' = −y dan y' = x, besaran x² + y² tetap sehingga lintasannya lingkaran. Latihan: periksa "
        "ketetapan besaran itu di titik (1, 0) dan (0, 1).",
        "Pembahasan tidak membahas cara umum mencari besaran konservasi; tebakan sederhana dipakai.",
        "Subbab ini melanjutkan bidang fase Bab 5 dan menjadi gagasan utama bab.",
        "Menganggap setiap fungsi peubah keadaan bernilai tetap, padahal hanya fungsi tertentu yang tetap.",
        S4,
    ),
    s(
        "Memeriksa ketetapan dengan turunan",
        "Pembaca mampu memeriksa ketetapan suatu besaran melalui turunannya.",
        ["Aturan rantai", "Turunan nol", "Substitusi sistem"],
        "Ketetapan diperiksa dengan menurunkan fungsi itu terhadap waktu lalu mensubstitusikan sistemnya. Bila hasilnya nol, "
        "besarannya tetap sepanjang semua solusi.",
        "Turunkan fungsinya dengan aturan rantai, substitusikan sistemnya, sederhanakan, lalu periksa apakah hasilnya nol.",
        "Contoh: turunan x² + y² pada sistem x' = −y dan y' = x adalah 2x(−y) + 2y(x) = 0. Latihan: periksa besaran xy pada "
        "sistem x' = x dan y' = −y.",
        "Pembahasan tidak membahas pemeriksaan kestabilan lewat besaran konservasi; ketetapan yang diperiksa.",
        "Subbab ini melanjutkan Subbab A dan menjadi cara verifikasi.",
        "Menurunkan fungsi tanpa mensubstitusikan sistemnya sehingga hasilnya tidak dapat diperiksa.",
        S1,
    ),
    s(
        "Lintasan tertutup dan periodisitas",
        "Pembaca mampu menjelaskan hubungan besaran konservasi dengan lintasan tertutup.",
        ["Kurva tertutup", "Solusi periodik", "Titik pusat"],
        "Bila kurva tempat besaran konservasi bernilai tetap berupa kurva tertutup, solusinya periodik. Keadaan itu biasanya "
        "muncul di sekitar titik keseimbangan berbentuk pusat.",
        "Gambar kurva nilai tetapnya, periksa apakah tertutup, lalu simpulkan periodisitas solusinya.",
        "Contoh: nilai tetap x² + y² menghasilkan lingkaran sehingga solusinya periodik dengan periode 2π. Latihan: tentukan "
        "periode untuk sistem x' = −2y dan y' = 2x.",
        "Pembahasan tidak membahas pembuktian periodisitas secara formal; pembacaan kurva dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi tafsiran penting.",
        "Menyimpulkan periodisitas dari lintasan yang hanya tampak melingkar pada sketsa kasar.",
        S3,
    ),
    s(
        "Besaran konservasi pada model terapan",
        "Pembaca mampu membaca besaran konservasi pada model terapan.",
        ["Energi mekanis", "Jumlah populasi", "Batas lintasan"],
        "Pada model mekanis, besaran konservasi lazimnya berupa energi. Pada model populasi tertentu, besaran lain dapat tetap "
        "sepanjang lintasan sehingga membatasi daerah yang dapat dicapai.",
        "Kenali modelnya, cari besarannya, lalu tafsirkan batas lintasan yang diberikannya.",
        "Contoh: pada model pemangsa-mangsa klasik terdapat besaran yang tetap sehingga lintasannya tertutup di sekitar "
        "keseimbangan. Latihan: sebutkan besaran yang tetap pada model pegas tanpa redaman.",
        "Pembahasan tidak membahas penurunan besarannya secara panjang; bentuk sederhana dipakai.",
        "Subbab ini melanjutkan Subbab C dan menyiapkan model Bab 11.",
        "Menganggap besaran konservasi berlaku juga pada model teredam.",
        S2,
    ),
    s(
        "Batas alat ini",
        "Pembaca mampu menyebutkan batas penggunaan besaran konservasi.",
        ["Tidak selalu ada", "Sulit dicari", "Tidak memberi laju waktu"],
        "Besaran konservasi tidak selalu ada, terutama pada sistem teredam, dan tidak selalu mudah dicari. Selain itu, besaran "
        "itu tidak memberi tahu seberapa cepat lintasan ditempuh sehingga laju waktunya tetap perlu dihitung terpisah.",
        "Periksa apakah besarannya ada, cari bila mungkin, lalu catat bahwa laju waktunya belum diperoleh.",
        "Contoh: pada sistem teredam x' = −x − y dan y' = x − y tidak ada besaran konservasi sederhana karena lintasannya "
        "menuju titik asal. Latihan: tentukan apakah sistem dengan redaman memiliki lintasan tertutup.",
        "Pembahasan tidak membahas teori umum sistem konservatif; batas praktis yang ditandai.",
        "Subbab ini menutup Bab 8 dan menyambung ke nilai karakteristik Bab 9.",
        "Menyimpulkan periodisitas pada sistem teredam karena lintasannya tampak berputar.",
        S1,
    ),
)

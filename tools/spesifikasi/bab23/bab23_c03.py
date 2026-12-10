# -*- coding: utf-8 -*-
"""bab23_c03.py — Bab 3 Buku 23: Interpretasi Geometris Divergensi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.5 tafsir divergensi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 sumber dan serapan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Meaning of Divergence*."

BAB = bab(
    "Interpretasi Geometris Divergensi: Sumber dan Serapan",
    "Bab ini menafsirkan divergensi positif, negatif, dan nol sebagai sumber, serapan, dan keseimbangan.",
    "Tanpa teorema divergensi; hubungan divergensi dengan fluks permukaan tertutup ada pada Buku 28.",
    s(
        "Divergensi positif sebagai sumber",
        "Pembaca mampu menafsirkan divergensi positif, lalu menunjuk titik sumber pada gambar medan.",
        ["Pancaran bersih keluar dari titik", "Contoh medan radial keluar", "Penanda pada gambar panah"],
        "Divergensi positif menandakan medan memancar keluar dari titik itu sehingga titik tersebut berperan sebagai sumber. "
        "Pada gambar panah, sumber terlihat dari panah yang saling menjauh.",
        "Pertama hitung divergensinya, lalu periksa tandanya, kemudian tunjukkan titik sumbernya pada gambar, misalnya medan "
        "radial keluar.",
        "Contoh: F = ⟨x, y⟩ berdivergensi 2 di seluruh bidang sehingga setiap titik berperan sebagai sumber. Latihan: hitung "
        "divergensi F = ⟨2x, 3y⟩ dan simpulkan sifatnya.",
        "Pembahasan tidak membahas laju sumber per satuan volume secara fisis; tafsirannya dibatasi pada tanda.",
        "Subbab ini memakai divergensi Bab 2 dan medan radial Buku 22 Bab 13.",
        "Menganggap panah yang panjang selalu menandakan sumber, padahal arahnya harus saling menjauh.",
        S1,
    ),
    s(
        "Divergensi negatif sebagai serapan",
        "Pembaca mampu menafsirkan divergensi negatif, lalu menunjuk titik serapan pada gambar medan.",
        ["Pengerutan bersih menuju titik", "Contoh medan radial masuk", "Penanda pada gambar panah"],
        "Divergensi negatif menandakan medan mengumpul menuju titik itu sehingga titik tersebut berperan sebagai serapan. Pada "
        "gambar panah, serapan terlihat dari panah yang saling mendekat.",
        "Pertama hitung divergensinya, lalu periksa tandanya negatif, kemudian tunjukkan titik serapannya, misalnya medan radial "
        "masuk.",
        "Contoh: F = ⟨−x, −y⟩ berdivergensi −2 sehingga setiap titik berperan sebagai serapan. Latihan: hitung divergensi "
        "F = ⟨−3x, −y⟩.",
        "Pembahasan tidak membahas serapan pada medan yang hanya mengecil pada satu arah; bentuk itu dijelaskan pada Subbab E.",
        "Subbab ini memakai Subbab A dan divergensi Bab 2.",
        "Membuang tanda negatif, sehingga serapan terbaca sebagai sumber.",
        S2,
    ),
    s(
        "Divergensi nol sebagai keseimbangan",
        "Pembaca mampu menafsirkan divergensi nol, lalu membedakannya dari medan yang lenyap.",
        ["Keseimbangan aliran masuk dan keluar", "Medan tak lenyap namun berdivergensi nol", "Contoh F = ⟨−y, x⟩"],
        "Divergensi nol menandakan aliran masuk dan keluar di sekitar titik seimbang. Medan seperti itu belum tentu lenyap di "
        "titik tersebut.",
        "Pertama hitung divergensinya, lalu periksa hasilnya nol, kemudian periksa nilai medannya di titik itu, misalnya "
        "F = ⟨−y, x⟩.",
        "Contoh: F = ⟨−y, x⟩ berdivergensi nol tetapi bernilai ⟨−1, 0⟩ di titik (0, 1) sehingga tidak lenyap. Latihan: periksa "
        "divergensi dan nilai medan F = ⟨y, −x⟩.",
        "Pembahasan tidak membahas medan dengan divergensi nol di sebagian titik saja; contoh memakai divergensi nol menyeluruh.",
        "Subbab ini memakai Subbab A dan B serta medan sirkular Buku 22 Bab 13.",
        "Menyimpulkan medan lenyap dari divergensi nol, padahal keduanya tidak berhubungan langsung.",
        S3,
    ),
    s(
        "Membaca tanda divergensi dari gambar panah",
        "Pembaca mampu membaca tanda divergensi dari gambar, lalu memeriksanya dengan perhitungan.",
        ["Kerapatan panah di sekitar titik", "Arah panah pada sisi berlawanan", "Contoh medan dengan sumber di satu sisi"],
        "Tanda divergensi dapat dibaca dari kerapatan panah: panah yang merenggang menandakan sumber, yang merapat menandakan "
        "serapan. Perhitungan dipakai untuk memastikan bacaan itu.",
        "Pertama amati kerapatan panahnya, lalu tentukan tandanya, kemudian hitung divergensinya sebagai pemeriksaan, misalnya "
        "medan dengan sumber di satu sisi.",
        "Contoh: F = ⟨x², 0⟩ memiliki divergensi 2x sehingga menjadi sumber pada x positif dan serapan pada x negatif. Latihan: "
        "baca tanda divergensi F = ⟨0, y²⟩ pada kedua sisi sumbu x.",
        "Pembahasan tidak membahas gambar medan berskala logaritma; gambar dibaca dengan skala linear.",
        "Subbab ini memakai Subbab A sampai C dan pembacaan panah Buku 22 Bab 7.",
        "Membaca kerapatan panah dari satu sisi saja, sehingga tanda divergensinya terbalik.",
        S1,
    ),
    s(
        "Kasus batas: divergensi yang berubah tanda di dalam medan",
        "Pembaca mampu menemukan garis tempat divergensi berganti tanda, lalu menafsirkannya.",
        ["Garis tempat divergensi nol", "Perubahan sumber menjadi serapan", "Contoh F = ⟨x² − y², 0⟩"],
        "Sebagian medan memiliki divergensi yang berganti tanda pada suatu garis atau kurva. Garis itu memisahkan wilayah sumber "
        "dari wilayah serapan.",
        "Pertama hitung rumus divergensinya, lalu cari tempat nilainya nol, kemudian tentukan tanda pada kedua sisinya, misalnya "
        "F = ⟨x² − y², 0⟩.",
        "Contoh: F = ⟨x² − y², 0⟩ berdivergensi 2x sehingga berganti tanda pada garis x = 0. Latihan: cari garis pergantian tanda "
        "untuk F = ⟨x y, 0⟩.",
        "Pembahasan tidak membahas klasifikasi titik netral yang lebih rumit; contoh memakai garis lurus.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian interpretasi.",
        "Menganggap tanda divergensi tetap di seluruh medan karena hanya diuji pada satu titik.",
        S2,
    ),
)

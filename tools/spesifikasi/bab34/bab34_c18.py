# -*- coding: utf-8 -*-
"""bab34_c18.py — Bab 18 Buku 34: Pendahuluan Deret Fourier Kompleks."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 catatan bentuk kompleks deret Fourier."
S2 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, bentuk eksponensial dan hubungannya dengan bentuk trigonometri."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan koefisien kompleks gelombang persegi."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8 deret dengan suku kompleks sebagai pembanding."

BAB = bab(
    "Pendahuluan Deret Fourier Kompleks",
    "Bab ini memperkenalkan bentuk kompleks deret Fourier yang memakai eksponensial imajiner, lalu menunjukkan hubungannya "
    "dengan bentuk trigonometri yang telah dibahas.",
    "Pembahasan dibatasi pada penulisan bentuk dan hubungan koefisien. Perhitungan dengan bilangan kompleks yang rumit tidak "
    "dituntut, dan transformasi Fourier tidak dibahas.",
    s(
        "Rumus Euler sebagai jembatan",
        "Pembaca mampu memakai rumus Euler untuk mengubah sinus dan kosinus menjadi eksponensial.",
        ["Eksponensial imajiner", "Bagian nyata dan imajiner", "Penggunaan pada deret"],
        "Rumus Euler menyatakan eksponensial imajiner sebagai jumlah kosinus dan sinus dikali satuan imajiner. Rumus itu "
        "memungkinkan seluruh suku deret Fourier ditulis dalam satu bentuk eksponensial.",
        "Tulis rumus Euler, ganti kosinus dan sinus pada deret, lalu kelompokkan sukunya menurut indeks eksponensial.",
        "Contoh: cos nx ditulis sebagai setengah jumlah eksponensial inx dan −inx. Latihan: tulis sin 2x dalam bentuk "
        "eksponensial.",
        "Pembahasan tidak membahas bilangan kompleks dari awal; pembaca dianggap sudah mengenal satuan imajiner.",
        "Subbab ini melanjutkan deret trigonometri Bab 3 dan menjadi pintu masuk bentuk kompleks.",
        "Menukar tanda pada eksponen negatif sehingga suku imajinernya tidak meniadakan.",
        S2,
    ),
    s(
        "Bentuk kompleks deret dan koefisiennya",
        "Pembaca mampu menuliskan bentuk kompleks deret Fourier beserta koefisiennya.",
        ["Indeks dari −∞ sampai ∞", "Pembagi 2π", "Koefisien kompleks"],
        "Bentuk kompleks menjumlahkan suku eksponensial untuk seluruh indeks bilangan bulat. Koefisiennya dihitung sebagai "
        "integral fungsi kali eksponensial berindeks negatif, dibagi 2π.",
        "Tentukan periode, hitung koefisien untuk indeks umum, lalu tulis deretnya dalam bentuk penjumlahan.",
        "Contoh: gelombang persegi memiliki koefisien −i/(nπ) untuk indeks ganjil. Latihan: hitung koefisien untuk n = 3.",
        "Pembahasan tidak membahas kekonvergenan bentuk kompleks secara terpisah; sifatnya mengikuti bentuk trigonometri.",
        "Subbab ini melanjutkan Subbab A dan menjadi rumus kerja bab ini.",
        "Memakai pembagi π, bukan 2π, sehingga seluruh koefisien menjadi dua kali terlalu besar.",
        S3,
    ),
    s(
        "Hubungan koefisien kompleks dengan koefisien trigonometri",
        "Pembaca mampu menghubungkan koefisien kompleks dengan koefisien kosinus dan sinus.",
        ["Setengah selisih", "Setengah jumlah", "Indeks negatif"],
        "Koefisien kompleks berindeks positif berkaitan dengan setengah selisih koefisien kosinus dan sinus, sedangkan indeks "
        "negatif adalah pasangan konjugatnya. Suku tetap trigonometri menjadi koefisien indeks nol.",
        "Hitung koefisien trigonometri, susun hubungannya dengan koefisien kompleks, lalu periksa pasangan konjugatnya.",
        "Contoh: untuk gelombang persegi, koefisien indeks 1 bernilai −0,3183i. Latihan: hitung koefisien indeks −1.",
        "Pembahasan tidak menurunkan hubungan itu secara penuh; hubungan ditunjukkan lewat contoh.",
        "Subbab ini melanjutkan Subbab B dan menjadi pemeriksaan kesetaraan kedua bentuk.",
        "Menganggap koefisien indeks negatif selalu nol sehingga deretnya kehilangan separuh suku.",
        S1,
    ),
    s(
        "Kelebihan bentuk kompleks secara ringkas",
        "Pembaca mampu menjelaskan kelebihan bentuk kompleks untuk penulisan dan perhitungan lanjut.",
        ["Penulisan yang ringkas", "Satu rumus koefisien", "Kemudahan pada turunan dan integral"],
        "Bentuk kompleks hanya memerlukan satu rumus koefisien dan menuliskan seluruh harmonik dalam satu penjumlahan. "
        "Keringkasan itu memudahkan penurunan dan pengintegralan suku demi suku.",
        "Bandingkan penulisan kedua bentuk untuk deret yang sama, lalu catat penghematan yang diperoleh.",
        "Contoh: gelombang persegi ditulis dengan satu penjumlahan atas indeks ganjil, tanpa memisahkan kosinus dan sinus. "
        "Latihan: tulis deret fungsi x dalam bentuk kompleks.",
        "Pembahasan tidak membahas penerapan pada persamaan diferensial; hal itu berada di luar cakupan buku.",
        "Subbab ini melanjutkan Subbab B dan C serta menjadi alasan pemakaian bentuk kompleks.",
        "Memakai bentuk kompleks lalu melupakan bahwa hasil akhir harus dikembalikan ke bilangan nyata.",
        S4,
    ),
    s(
        "Menghitung satu contoh sampai selesai",
        "Pembaca mampu menghitung deret kompleks satu gelombang sederhana secara lengkap.",
        ["Koefisien indeks ganjil", "Penulisan deret", "Pemeriksaan nilai"],
        "Gelombang persegi memberi contoh lengkap: koefisiennya nol untuk indeks genap dan −i/(nπ) untuk indeks ganjil. "
        "Deret kompleksnya dapat diperiksa dengan mengambil bagian imajinernya.",
        "Hitung koefisien, tulis deretnya, ambil bagian imajiner, lalu bandingkan dengan deret sinus yang telah dikenal.",
        "Contoh: bagian imajiner deret kompleks gelombang persegi memberi 4/π kali jumlah sin x + sin 3x/3 + …. Latihan: "
        "periksa dengan tiga suku di x = π/2.",
        "Pembahasan tidak membahas gelombang lain secara lengkap; satu contoh dianggap cukup.",
        "Subbab ini menutup Bab 18 dan menyambung ke tinjauan terpadu Bab 19.",
        "Mengambil bagian nyata, bukan bagian imajiner, sehingga hasilnya nol.",
        S2,
    ),
)

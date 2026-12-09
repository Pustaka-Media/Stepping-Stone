# -*- coding: utf-8 -*-
"""bab31_c10.py — Bab 10 Buku 31: Titik Singular Terdekat sebagai Batas Radius Konvergensi."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.10 catatan radius dan titik singular."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series and Functions*, catatan batas radius oleh titik singular."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 batas radius konvergensi."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, contoh 1/(1 + x²) dan radiusnya."

BAB = bab(
    "Titik Singular Terdekat sebagai Batas Radius Konvergensi",
    "Bab ini menjelaskan bahwa radius konvergensi deret pangkat suatu fungsi dibatasi oleh jarak ke titik tempat fungsi "
    "itu tidak berperilaku baik.",
    "Penjelasan memakai fungsi rasional dan titik singular real. Titik singular kompleks hanya disebut sebagai "
    "penjelasan mengapa radius dapat lebih kecil dari yang tampak pada garis real.",
    s(
        "Titik singular pada fungsi rasional",
        "Pembaca mampu menentukan titik singular fungsi rasional dan jaraknya ke pusat deret.",
        ["Penyebut bernilai nol", "Jarak ke pusat", "Batas radius"],
        "Titik singular fungsi rasional adalah titik yang membuat penyebutnya nol. Jarak titik singular terdekat ke pusat "
        "deret menjadi batas atas radius konvergensinya.",
        "Tentukan titik singularnya, hitung jaraknya ke pusat, lalu bandingkan dengan radius hasil uji rasio.",
        "Contoh: 1/(1 − x) berpusat di 0 memiliki titik singular x = 1 sehingga radiusnya 1. Latihan: tentukan radius "
        "deret 1/(2 − x) berpusat di 0.",
        "Pembahasan tidak membahas fungsi dengan singularitas tak hingga; contoh dibatasi pada penyebut berderajat satu.",
        "Subbab ini melanjutkan keunikan deret Bab 9 dan menjadi alat periksa bagi radius Bab 2.",
        "Menghitung jarak ke pusat tanpa memeriksa apakah titik itu benar-benar singular.",
        S2,
    ),
    s(
        "Radius dengan pusat bergeser",
        "Pembaca mampu menghitung radius deret yang pusatnya bukan nol dari jarak titik singularnya.",
        ["Jarak |a − s|", "Pusat a", "Titik singular s"],
        "Untuk deret berpusat di a, radiusnya adalah jarak dari a ke titik singular terdekat. Pergeseran pusat karena itu "
        "mengubah radius meskipun fungsinya sama.",
        "Tentukan titik singular, hitung jarak ke pusat, lalu tuliskan radiusnya.",
        "Contoh: 1/(1 − x) berpusat di 2 memiliki titik singular 1 sehingga radiusnya 1. Latihan: tentukan radius "
        "1/(1 − x) berpusat di −1.",
        "Pembahasan tidak memakai pusat yang berimpit dengan titik singular; kasus itu dinyatakan tidak terdefinisi.",
        "Subbab ini melanjutkan Subbab A dan menjadi contoh penting pada latihan Bab 11.",
        "Memakai radius yang sama untuk semua pusat karena fungsinya sama.",
        S1,
    ),
    s(
        "Fungsi dengan singularitas tersembunyi",
        "Pembaca mampu menjelaskan mengapa 1/(1 + x²) memiliki radius terbatas meski penyebutnya tidak nol pada garis real.",
        ["Penyebut tidak nol real", "Singularitas kompleks", "Radius tetap 1"],
        "Fungsi 1/(1 + x²) tidak memiliki titik singular real, tetapi deretnya berpusat di 0 hanya berlaku untuk |x| < 1. "
        "Batasnya berasal dari titik singular kompleks x = ±i yang jaraknya 1.",
        "Periksa penyebutnya pada bilangan kompleks, hitung jaraknya ke pusat, lalu bandingkan dengan hasil uji rasio.",
        "Contoh: deret 1/(1 + x²) berpusat di 0 memiliki radius 1 sesuai hasil uji rasio. Latihan: tentukan radius "
        "1/(4 + x²) berpusat di 0.",
        "Pembahasan hanya menyebut bilangan kompleks sebagai penjelasan; perhitungan tidak menuntut aritmetika kompleks.",
        "Subbab ini melanjutkan Subbab A dan menjadi alasan radius tidak selalu tampak dari grafik real.",
        "Menyimpulkan radius tak hingga karena penyebutnya tidak pernah nol pada bilangan real.",
        S4,
    ),
    s(
        "Memeriksa radius dengan dua cara",
        "Pembaca mampu membandingkan radius hasil uji rasio dengan batas dari titik singular.",
        ["Hasil uji rasio", "Batas singular", "Pemeriksaan silang"],
        "Radius hasil uji rasio harus sama dengan jarak ke titik singular terdekat pada fungsi rasional. Kesamaan ini "
        "dipakai sebagai pemeriksaan silang yang murah.",
        "Hitung radius lewat uji rasio, hitung jarak ke titik singular, lalu bandingkan kedua hasilnya.",
        "Contoh: 1/(3 − x) memberi radius 3 baik lewat uji rasio maupun lewat jarak singular. Latihan: periksa radius "
        "1/(5 + 2x) dengan kedua cara.",
        "Pembahasan tidak memakai fungsi nonrasional pada pemeriksaan silang; contoh dibatasi pada fungsi rasional.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi prosedur periksa pada latihan Bab 11.",
        "Menerima radius uji rasio tanpa memeriksa kemungkinan kekeliruan hitung.",
        S3,
    ),
    s(
        "Batas penjelasan singularitas",
        "Pembaca mampu mengenali fungsi yang radiusnya tidak dapat dijelaskan lewat titik singular sederhana.",
        ["Fungsi dengan koefisien rumit", "Radius dari uji langsung", "Keterbatasan penjelasan"],
        "Penjelasan lewat titik singular hanya praktis pada fungsi rasional. Untuk fungsi dengan koefisien rumit, radius "
        "ditentukan langsung lewat uji rasio atau uji akar.",
        "Periksa bentuk fungsinya, bila rasional pakai jarak singular, bila tidak pakai uji langsung, lalu tulis alasannya.",
        "Contoh: deret dengan koefisien k! memiliki radius 0 yang tidak dapat dijelaskan lewat titik singular sederhana. "
        "Latihan: tentukan cara untuk radius deret ∑ x^k/k^k.",
        "Pembahasan tidak menuntut analisis singularitas lanjut; keterbatasan metode justru ditegaskan.",
        "Subbab ini menutup Bab 10 dan menyambung ke latihan radius Bab 11.",
        "Memaksakan penjelasan singularitas pada fungsi yang bukan rasional.",
        S2,
    ),
)

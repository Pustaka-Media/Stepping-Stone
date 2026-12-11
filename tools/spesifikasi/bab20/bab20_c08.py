# -*- coding: utf-8 -*-
"""bab20_c08.py — Bab 8 Buku 20: Konversi dan Integral Lipat dalam Koordinat Bola."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.8 integral bola."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.5 integral lipat bola."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals in Spherical Coordinates*."

BAB = bab(
    "Konversi dan Integral Lipat dalam Koordinat Bola",
    "Bab ini mengubah integrand dan batas ke koordinat bola termasuk faktor pengali volumenya.",
    "Tanpa penurunan Jacobian lewat determinan; penurunannya ada pada Bab 12.",
    s(
        "Unsur volume ρ² sin φ dρ dφ dθ",
        "Pembaca mampu menjelaskan unsur volume bola, lalu memakainya pada integral sederhana.",
        [
            "Sisi baji dρ, ρ dφ, dan ρ sin φ dθ",
            "Faktor ρ² dan sin φ",
            "Contoh volume bola berjari-jari 2",
        ],
        "Unsur volume bola adalah ρ² sin φ dρ dφ dθ. Faktor sin φ muncul karena lingkaran lintang mengecil mendekati kutub.",
        "Pertama ganti unsur volumenya, lalu susun batasnya, kemudian integralkan, misalnya bola berjari-jari 2.",
        "Contoh: bola berjari-jari 2 memiliki volume ∫₀²π∫₀^π∫₀² ρ² sin φ dρ dφ dθ = 32π/3. Latihan: hitung volume bola "
        "berjari-jari 3.",
        "Pembahasan tidak menurunkan faktor sin φ; asalnya ditunjukkan lewat panjang sisi baji.",
        "Subbab ini memakai Subbab B Bab 7 dan unsur volume Bab 6.",
        "Menghilangkan faktor sin φ, sehingga volume bola berjari-jari 1 menjadi 2π² yang salah.",
        S1,
    ),
    s(
        "Mengubah integran dan batas ke bola",
        "Pembaca mampu mengubah integran dan batas ke bola, lalu memastikan tidak ada peubah kartesius tersisa.",
        [
            "Penggantian x² + y² + z² dengan ρ²",
            "Batas φ dari permukaan kerucut",
            "Contoh z² menjadi ρ² cos² φ",
        ],
        "Integran diubah dengan mengganti x² + y² + z² menjadi ρ² serta memakai bentuk bola untuk peubah lainnya. Batas φ "
        "dibaca dari permukaan kerucut yang membatasi bendanya.",
        "Pertama ubah integrannya, lalu tentukan batas φ dari kerucutnya, kemudian susun batas ρ dan θ, misalnya z² menjadi "
        "ρ² cos² φ.",
        "Contoh: integran z² pada bola berjari-jari 1 menjadi ρ² cos² φ dengan unsur volume ρ² sin φ. Latihan: ubah integran "
        "x² + y² menjadi bentuk bola.",
        "Pembahasan tidak membahas permukaan yang tidak berbentuk bola atau kerucut; bentuknya memerlukan sistem lain.",
        "Subbab ini memakai Subbab B Bab 7 dan Subbab A.",
        "Membiarkan z pada integran, sehingga hasilnya masih memuat peubah kartesius.",
        S2,
    ),
    s(
        "Evaluasi pada bola dan bagiannya",
        "Pembaca mampu mengevaluasi integral pada bola dan bagiannya, lalu memeriksa hasilnya dengan rumus volume.",
        [
            "Batas ρ tetap untuk bola",
            "Batas φ untuk belahan dan seperempat bola",
            "Contoh setengah bola berjari-jari 3",
        ],
        "Pada bola berpusat di titik asal, batas ρ berupa konstanta sehingga integralnya terpisah rapi. Belahan bola dibedakan "
        "oleh batas φ-nya, bukan oleh batas ρ.",
        "Pertama susun batas ρ, lalu tentukan batas φ-nya, kemudian integralkan, misalnya setengah bola berjari-jari 3.",
        "Contoh: setengah bola z ≥ 0 berjari-jari 3 memiliki volume 18π dengan φ dari 0 sampai π/2. Latihan: hitung volume "
        "belahan bola berjari-jari 2.",
        "Pembahasan tidak membahas bola yang pusatnya bukan di titik asal; bentuk itu memerlukan pergeseran koordinat.",
        "Subbab ini memakai Subbab A dan B serta volume Buku 19 Bab 11.",
        "Memakai batas φ penuh pada belahan bola, sehingga volumenya dua kali lipat.",
        S3,
    ),
    s(
        "Evaluasi pada kerucut dan irisan bola",
        "Pembaca mampu mengevaluasi integral pada kerucut, lalu menentukan batas φ dari kemiringannya.",
        [
            "Hubungan φ tetap dengan kemiringan kerucut",
            "Batas ρ dari titik asal ke bola",
            "Contoh kerucut φ = π/4 dengan ρ sampai 2",
        ],
        "Kerucut dengan puncak di titik asal memiliki persamaan φ tetap, sedangkan kemiringannya menentukan nilai φ itu. "
        "Irisan bola di dalam kerucut memakai batas ρ dari nol ke jari-jari bolanya.",
        "Pertama tentukan φ dari kemiringan kerucutnya, lalu susun batas ρ-nya, kemudian integralkan, misalnya kerucut "
        "φ = π/4 dengan ρ sampai 2.",
        "Contoh: irisan bola berjari-jari 2 di dalam kerucut φ = π/4 memiliki volume 2π(8/3 − 4√2/3) ≈ 4,9. Latihan: hitung "
        "volume irisan yang sama untuk kerucut φ = π/6.",
        "Pembahasan tidak membahas kerucut yang puncaknya bukan di titik asal; bentuknya memerlukan pergeseran.",
        "Subbab ini memakai Subbab C dan Subbab C Bab 7.",
        "Menuliskan φ = π/4 sebagai batas ρ, sehingga bentuk irisannya salah.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan rumus bangun",
        "Pembaca mampu memeriksa hasil integral bola dengan rumus bangun, lalu menjelaskan selisih yang muncul.",
        [
            "Pembandingan dengan volume bola dan kerucut",
            "Pemeriksaan pada kasus setengah bola",
            "Contoh volume 18π untuk bola berjari-jari 3",
        ],
        "Hasil integral bola diperiksa dengan rumus volume bangun yang sesuai. Bila bendanya irisan, pembandingnya adalah "
        "bagian dari volume bangun itu.",
        "Pertama tentukan bangun pembandingnya, lalu hitung dengan rumusnya, kemudian bandingkan hasilnya, misalnya setengah "
        "bola berjari-jari 3.",
        "Contoh: volume 18π untuk setengah bola berjari-jari 3 sama dengan separuh dari 36π. Latihan: periksa volume 12π untuk "
        "setengah bola berjari-jari 2.",
        "Pembahasan tidak membahas bangun tanpa rumus dasar; pemeriksaan memakai taksiran selang.",
        "Subbab ini memakai Subbab C dan D serta volume Buku 19 Bab 11.",
        "Membandingkan volume irisan dengan volume bola penuh, sehingga hasilnya tampak salah.",
        S2,
    ),
    s(
        "Kasus batas: penyebut nol di kutub",
        "Pembaca mampu menangani titik kutub pada integral bola, lalu menjelaskan mengapa faktor sin φ menghilangkan masalahnya.",
        [
            "Faktor sin φ bernilai nol di kutub",
            "Unsur volume yang mengecil di kutub",
            "Contoh baji di sekitar φ = 0",
        ],
        "Di kutub, faktor sin φ bernilai nol sehingga unsur volumenya mengecil menjadi nol. Karena itu titik kutub tidak "
        "menyumbang volume berlebih meski banyak sinar bertemu di sana.",
        "Pertama periksa nilai sin φ di kutub, lalu periksa unsur volumenya, kemudian simpulkan sumbangannya, misalnya baji di "
        "sekitar φ = 0.",
        "Contoh: baji di sekitar φ = 0 memiliki unsur volume yang menuju nol sehingga sumbangannya dapat diabaikan. Latihan: "
        "periksa unsur volume pada φ = π/2.",
        "Pembahasan tidak membahas bukti kekonvergenan integral di kutub; sifatnya hanya ditunjukkan lewat unsur volume.",
        "Subbab ini memakai Subbab A dan menutup rangkaian integral bola.",
        "Menganggap kutub menyumbang volume besar karena banyak sinar bertemu di sana.",
        S3,
    ),
)

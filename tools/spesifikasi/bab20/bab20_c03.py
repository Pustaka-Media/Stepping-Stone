# -*- coding: utf-8 -*-
"""bab20_c03.py — Bab 3 Buku 20: Integral Lipat Kutub dan Faktor Jacobian pada Domain Kutub."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.4 integral lipat kutub."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.3 integral lipat kutub."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.2: Integration in polar coordinates*, bagian unsur luas."

BAB = bab(
    "Integral Lipat Kutub dan Faktor Jacobian pada Domain Kutub",
    "Bab ini menjalankan integral lipat dalam koordinat kutub: faktor r pada unsur luas, konversi integrand ke "
    "pasangan (r, θ), penetapan batas r dan sudut, serta evaluasi pada domain yang jelas. Batas: integrasi di sini "
    "wilayah kutub dua peubah, bukan permukaan melengkung.",
    "Integrasi di sini wilayah kutub dua peubah, bukan permukaan melengkung; permukaan melengkung dengan luas ‖r_u × r_v‖ "
    "menjadi milik Buku 21.",
    s(
        "Unsur luas r dr dθ",
        "Pembaca mampu menjelaskan asal unsur luas r dr dθ, lalu memakainya pada integral sederhana.",
        [
            "Sisi juring kecil Δr dan r Δθ",
            "Faktor r sebagai pengubah luas",
            "Contoh luas cakram berjari-jari 2",
        ],
        "Pada koordinat kutub, sel kecil memiliki sisi sepanjang Δr dan r Δθ, sehingga luasnya r Δr Δθ. Faktor r muncul "
        "karena panjang busur sebanding dengan jari-jarinya.",
        "Pertama ganti unsur luasnya dengan r dr dθ, lalu susun batasnya, kemudian integralkan, misalnya luas cakram "
        "berjari-jari 2.",
        "Contoh: luas cakram berjari-jari 2 dihitung dengan ∫₀²π∫₀² r dr dθ = 4π. Latihan: hitung luas cakram berjari-jari 3 "
        "dengan cara yang sama.",
        "Pembahasan tidak menurunkan faktor r lewat determinan Jacobian; penurunannya ada pada Bab 12.",
        "Subbab ini memakai Subbab B Bab 2 dan unsur luas Buku 19 Bab 8.",
        "Menghilangkan faktor r, sehingga luas cakramnya terlalu kecil.",
        S1,
    ),
    s(
        "Mengubah integran ke pasangan r dan θ",
        "Pembaca mampu mengubah integran ke pasangan r dan θ, lalu menyederhanakannya dengan identitas Pythagoras.",
        [
            "Penggantian x dan y dengan bentuk kutub",
            "Penyederhanaan x² + y² menjadi r²",
            "Contoh x² + y² pada cakram satuan",
        ],
        "Integran diubah dengan mengganti x dan y menurut bentuk kutubnya. Suku x² + y² langsung menjadi r² sehingga "
        "bentuknya jauh lebih sederhana.",
        "Pertama ganti x dan y, lalu sederhanakan memakai x² + y² = r², kemudian kalikan dengan unsur luasnya, misalnya "
        "x² + y² pada cakram satuan.",
        "Contoh: integran x² + y² pada cakram satuan menjadi r² dengan unsur luas r dr dθ dan bernilai π/2. Latihan: hitung "
        "integran x² + y² pada cakram berjari-jari 2.",
        "Pembahasan tidak membahas integran yang memuat suku campuran rumit; bentuknya tetap dihitung apa adanya.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 1.",
        "Mengganti x² + y² dengan r, padahal nilainya r².",
        S2,
    ),
    s(
        "Menetapkan batas r dan sudut",
        "Pembaca mampu menetapkan batas r dan sudut, lalu membacanya dari gambar domain kutub.",
        [
            "Batas r dari kutub ke tepi domain",
            "Batas sudut dari arah sapuan",
            "Contoh daerah di dalam r = 2 cos θ",
        ],
        "Batas r dibaca sepanjang satu sinar dari kutub ke tepi domain, sedangkan batas sudut dibaca dari arah sapuan "
        "sinarnya. Pada domain yang memuat kutub, batas bawah r adalah nol.",
        "Pertama gambar domainnya, lalu baca batas r pada satu sinar, kemudian tentukan selang sudutnya, misalnya daerah di "
        "dalam r = 2 cos θ.",
        "Contoh: daerah di dalam r = 2 cos θ memakai batas r dari 0 sampai 2 cos θ dengan θ dari −π/2 sampai π/2. Latihan: "
        "tentukan batas untuk daerah di dalam r = 1 + sin θ.",
        "Pembahasan tidak membahas domain yang terbelah dua sinar; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A dan luas daerah Bab 2.",
        "Menetapkan batas r yang memuat sudut sebagai batas luar, sehingga urutannya tertukar.",
        S3,
    ),
    s(
        "Evaluasi integral pada domain lingkaran",
        "Pembaca mampu mengevaluasi integral pada domain lingkaran, lalu memakai substitusi u = r².",
        [
            "Domain cakram dan cincin",
            "Substitusi u = r² pada integran radial",
            "Contoh e^(−r²) pada cakram satuan",
        ],
        "Pada domain lingkaran, batas r berupa konstanta sehingga integral terpisah rapi. Integran radial yang memuat r² "
        "sering diselesaikan dengan substitusi u = r².",
        "Pertama susun batasnya, lalu pilih substitusi radialnya, kemudian integralkan terhadap sudutnya, misalnya e^(−r²) "
        "pada cakram satuan.",
        "Contoh: integral e^(−r²) pada cakram satuan bernilai π(1 − e⁻¹) ≈ 1,986. Latihan: hitung integral r pada cincin "
        "1 ≤ r ≤ 2.",
        "Pembahasan tidak membahas integral radial yang tidak memiliki antiturunan dasar; kasus itu memakai hampiran.",
        "Subbab ini memakai Subbab A sampai C dan substitusi Buku 11 Bab 2.",
        "Memakai batas r yang bergantung sudut pada domain yang sebenarnya berupa cakram penuh.",
        S1,
    ),
    s(
        "Pemeriksaan hasil dengan luas domain",
        "Pembaca mampu memeriksa hasil integral kutub dengan luas domainnya, lalu menaksir kelayakan nilainya.",
        [
            "Perbandingan hasil dengan luas domain",
            "Perbandingan dengan nilai integran terbesar",
            "Contoh r² pada cakram satuan bernilai π/2",
        ],
        "Hasil integral kutub diperiksa dengan mengalikan luas domainnya dengan nilai integran terkecil dan terbesarnya. "
        "Hasil di luar selang itu pasti salah.",
        "Pertama hitung luas domainnya, lalu tentukan nilai integran terkecil dan terbesarnya, kemudian apit hasilnya, "
        "misalnya r² pada cakram satuan.",
        "Contoh: hasil π/2 untuk r² pada cakram satuan terletak antara 0 dan π, sehingga masuk akal. Latihan: periksa hasil "
        "12 untuk integran r² pada cakram berjari-jari 2.",
        "Pembahasan tidak membahas batas galat yang ketat; pemeriksaan bersifat kasar.",
        "Subbab ini memakai Subbab A sampai D dan taksiran Buku 19 Bab 6.",
        "Menerima hasil yang melebihi luas domain dikali integran terbesarnya.",
        S2,
    ),
    s(
        "Kasus batas: domain yang memuat kutub di tepi",
        "Pembaca mampu menangani domain yang memuat kutub di tepinya, lalu menjelaskan batas sudutnya.",
        [
            "Kutub sebagai titik pada tepi domain",
            "Batas sudut yang tidak penuh",
            "Contoh setengah cakram y ≥ 0",
        ],
        "Domain yang memuat kutub di tepinya tetap memakai batas r dari nol, tetapi selang sudutnya tidak penuh. Selang itu "
        "mengikuti bagian bidang yang ditempati domain.",
        "Pertama periksa letak kutub terhadap domain, lalu tentukan selang sudutnya, kemudian susun batasnya, misalnya "
        "setengah cakram y ≥ 0.",
        "Contoh: setengah cakram y ≥ 0 berjari-jari 1 memakai batas θ dari 0 sampai π dan r dari 0 sampai 1. Latihan: "
        "tentukan batas untuk seperempat cakram pada kuadran pertama.",
        "Pembahasan tidak membahas domain yang menyentuh kutub hanya di satu titik terpencil; bentuknya ditangani sebagai "
        "selang sudut sempit.",
        "Subbab ini memakai Subbab C dan menutup rangkaian integral lipat kutub.",
        "Memakai selang sudut penuh pada setengah cakram, sehingga luasnya dua kali lipat.",
        S3,
    ),
)

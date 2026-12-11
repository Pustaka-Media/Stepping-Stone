# -*- coding: utf-8 -*-
"""bab37_c02.py — Bab 2 Buku 37: Penulisan Ulang Orde Tinggi menjadi Sistem Orde Satu."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Systems of Differential Equations*, contoh pengubahan orde."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 catatan pengubahan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan bentuk sistem."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Converting to First Order Systems*, peubah keadaan berturut-turut."

BAB = bab(
    "Penulisan Ulang Orde Tinggi menjadi Sistem Orde Satu",
    "Bab ini menunjukkan prosedur baku mengubah satu persamaan orde tinggi menjadi sistem orde satu melalui peubah keadaan, "
    "beserta pemindahan syarat awalnya.",
    "Pembahasan dibatasi pada persamaan linear dan tak linear yang dapat ditulis eksplisit terhadap turunan tertingginya.",
    s(
        "Prosedur peubah keadaan",
        "Pembaca mampu menjalankan prosedur peubah keadaan pada persamaan orde dua dan tiga.",
        ["Peubah berturut-turut", "Turunan berantai", "Jumlah persamaan"],
        "Prosedur peubah keadaan menetapkan peubah pertama sebagai fungsi aslinya dan peubah berikutnya sebagai turunan "
        "berturut-turut. Persamaan orde n berubah menjadi sistem n persamaan orde satu.",
        "Tetapkan peubahnya berturut-turut, tulis turunan tiap peubah, lalu pakai persamaan aslinya untuk turunan terakhir.",
        "Contoh: y'' = −y menjadi x₁' = x₂ dan x₂' = −x₁. Latihan: ubah y'' + 3y' + 2y = 0 menjadi sistem.",
        "Pembahasan tidak membahas persamaan yang tak eksplisit terhadap turunan tertingginya; bentuk eksplisit dipakai.",
        "Subbab ini melanjutkan jembatan sistem Buku 36 Bab 19 dan menjadi prosedur utama bab ini.",
        "Menetapkan peubah kedua sebagai turunan kedua, sehingga turunan pertamanya hilang.",
        S4,
    ),
    s(
        "Memindahkan syarat awal",
        "Pembaca mampu memindahkan syarat awal persamaan asal ke peubah keadaan.",
        ["Nilai awal tiap peubah", "Jumlah syarat", "Pemeriksaan"],
        "Syarat awal persamaan asal dipindahkan dengan mengevaluasi tiap peubah keadaan pada titik awalnya. Jumlah syaratnya "
        "sama dengan orde persamaan asalnya.",
        "Evaluasi tiap peubah pada titik awal, susun vektor syaratnya, lalu periksa jumlahnya.",
        "Contoh: y(0) = 1 dan y'(0) = 2 pada persamaan orde dua memberi x₁(0) = 1 dan x₂(0) = 2. Latihan: pindahkan syarat "
        "y(3) = 6 dan y'(3) = −1.",
        "Pembahasan tidak membahas syarat batas dua titik; syarat awal satu titik dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi kelengkapan pengubahan.",
        "Memindahkan hanya syarat y tanpa syarat turunannya sehingga sistemnya kekurangan syarat.",
        S1,
    ),
    s(
        "Bentuk matriks untuk persamaan linear",
        "Pembaca mampu menuliskan sistem hasil pengubahan dalam bentuk matriks bila persamaannya linear.",
        ["Matriks koefisien", "Suku tak homogen", "Orde matriks"],
        "Untuk persamaan linear, sistem hasil pengubahan dapat ditulis x' = Ax + g(t). Matriks A memuat koefisien persamaan asal "
        "dan berorde sama dengan orde persamaan itu.",
        "Susun koefisiennya ke dalam matriks, taruh suku bebas sebagai g(t), lalu tuliskan bentuk matriksnya.",
        "Contoh: 2y'' − 5y' + y = 0 menjadi matriks dengan baris pertama 0 dan 1, baris kedua −1/2 dan 5/2. Latihan: susun "
        "matriks untuk y'' + 4y = t.",
        "Pembahasan tidak membahas matriks berkoefisien bergantung waktu; koefisien tetap dipakai.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan nilai karakteristik Bab 9.",
        "Menempatkan koefisien pada baris yang salah sehingga matriksnya bukan bentuk baku.",
        S3,
    ),
    s(
        "Pengubahan persamaan tak linear",
        "Pembaca mampu mengubah persamaan tak linear menjadi sistem tanpa membuatnya linear.",
        ["Koefisien bergantung peubah", "Bentuk tak linear", "Peringatan"],
        "Pengubahan orde tidak mengubah sifat tak linear persamaan. Sistem yang dihasilkan tetap tak linear meskipun bentuknya "
        "ordo satu, sehingga metode linear tidak langsung berlaku.",
        "Ubah ordenya, periksa apakah suku tak linearnya masih ada, lalu catat bahwa metode linear belum tentu berlaku.",
        "Contoh: y'' + sin y = 0 menjadi x₁' = x₂ dan x₂' = −sin x₁ yang tetap tak linear. Latihan: ubah y'' = y² menjadi "
        "sistem.",
        "Pembahasan tidak menyelesaikan sistem tak linear secara rinci; pengubahan bentuk yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menjadi peringatan penting.",
        "Menganggap sistem orde satu selalu dapat diselesaikan dengan cara linear.",
        S2,
    ),
    s(
        "Memilih peubah keadaan yang menguntungkan",
        "Pembaca mampu memilih peubah keadaan yang memudahkan pembacaan hasil.",
        ["Peubah bermakna", "Skala besaran", "Bacaan fisis"],
        "Pemilihan peubah keadaan tidak selalu harus turunan berturut-turut. Pada model terapan, peubah yang bermakna seperti "
        "simpangan dan kecepatan lebih memudahkan pembacaan hasil.",
        "Tentukan besaran yang bermakna, periksa apakah himpunannya lengkap, lalu susun sistemnya dengan peubah itu.",
        "Contoh: pada model pegas dipakai simpangan dan kecepatan sebagai peubah keadaan. Latihan: pilih peubah untuk model "
        "tangki dua bejana.",
        "Pembahasan tidak membahas perubahan peubah secara sistematis; pemilihan yang wajar dipakai.",
        "Subbab ini menutup Bab 2 dan menyambung ke formulasi model Bab 3.",
        "Memilih peubah yang tidak lengkap sehingga sistemnya tidak dapat disusun.",
        S4,
    ),
)

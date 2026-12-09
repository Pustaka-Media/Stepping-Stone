# -*- coding: utf-8 -*-
"""bab27_c14.py — Bab 14 Buku 27: Persiapan Teorema Gauss."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 menuju Gauss."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 jembatan ke Gauss."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Preparing for the Divergence Theorem*."

BAB = bab(
    "Persiapan Teorema Divergensi Gauss",
    "Bab ini mengaitkan temuan Stokes dengan teorema divergensi yang menghubungkan volume dan permukaan tertutup.",
    "Tanpa pernyataan teorema Gauss; pernyataannya ada pada Buku 28 Bab 1.",
    s(
        "Pola perpindahan dari batas ke isi",
        "Pembaca mampu menyusun pola, lalu menempatkan ketiga teorema pada pola itu.",
        ["Green untuk bidang", "Stokes untuk permukaan", "Gauss untuk volume"],
        "Ketiga teorema vektor mengikuti pola yang sama: integral pada batas dihubungkan dengan turunan di dalamnya. Perbedaannya "
        "terletak pada dimensi wilayahnya.",
        "Pertama kenali wilayahnya, lalu tentukan batasnya, kemudian tempatkan teoremanya, misalnya tiga teorema tersebut.",
        "Contoh: Green memakai wilayah bidang, Stokes permukaan, dan Gauss volume. Latihan: tempatkan soal permukaan tertutup pada "
        "teorema yang sesuai.",
        "Pembahasan tidak membahas pembuktian pola itu; polanya ditunjukkan melalui contoh.",
        "Subbab ini memakai teorema Stokes Bab 1 dan teorema Green Buku 26 Bab 1.",
        "Menempatkan teorema Gauss pada wilayah bidang.",
        S1,
    ),
    s(
        "Permukaan tertutup dan batasnya",
        "Pembaca mampu membedakan permukaan tertutup, lalu menjelaskan mengapa Stokes tidak berlaku.",
        ["Permukaan tanpa batas", "Pembedaan dengan permukaan terbuka", "Contoh bola dan cakram"],
        "Permukaan tertutup tidak memiliki batas sehingga teorema Stokes tidak dapat dipakai. Permukaan semacam itu justru menjadi "
        "wilayah teorema Gauss.",
        "Pertama periksa batasnya, lalu tentukan jenis permukaannya, kemudian pilih teoremanya, misalnya bola dan cakram.",
        "Contoh: bola tertutup tidak memiliki batas, sedangkan cakram memiliki batas lingkaran. Latihan: golongkan permukaan tabung "
        "tanpa penutup.",
        "Pembahasan tidak membahas permukaan tertutup dengan lubang; bentuk itu diuji pada latihan.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 3.",
        "Memakai teorema Stokes pada permukaan tertutup.",
        S2,
    ),
    s(
        "Divergensi sebagai pengganti curl",
        "Pembaca mampu membandingkan keduanya, lalu memilih operator yang sesuai.",
        ["Curl pada teorema Stokes", "Divergensi pada teorema Gauss", "Contoh medan dengan keduanya"],
        "Teorema Stokes memakai curl sebagai integrannya, sedangkan teorema Gauss memakai divergensi. Pemilihan operator mengikuti "
        "jenis wilayah pada soal.",
        "Pertama periksa jenis wilayahnya, lalu pilih operatornya, kemudian susun integrannya, misalnya medan dengan keduanya.",
        "Contoh: medan ⟨x, y, z⟩ berdivergensi 3 sehingga cocok untuk wilayah volume. Latihan: pilih operator untuk soal pada permukaan "
        "terbuka.",
        "Pembahasan tidak membahas identitas yang menghubungkan kedua operator; identitasnya ada pada Buku 23 Bab 10.",
        "Subbab ini memakai Subbab A dan divergensi Buku 23 Bab 2.",
        "Memakai curl pada permukaan tertutup sehingga hasilnya selalu nol.",
        S3,
    ),
    s(
        "Peta pemakaian ketiga teorema",
        "Pembaca mampu memakai peta, lalu menempatkan soal baru pada teorema yang sesuai.",
        ["Peta tiga teorema", "Penempatan soal berdasarkan wilayah", "Contoh tiga soal"],
        "Peta ketiga teorema disusun menurut wilayahnya: bidang, permukaan terbuka, dan permukaan tertutup. Peta itu memudahkan "
        "pemilihan teorema pada soal baru.",
        "Pertama kenali wilayah soalnya, lalu cocokkan dengan peta, kemudian pilih teoremanya, misalnya tiga soal berbeda.",
        "Contoh: soal lingkaran pada bidang memakai Green, soal segitiga ruang memakai Stokes, dan soal bola tertutup memakai Gauss. "
        "Latihan: tempatkan soal kubus tertutup.",
        "Pembahasan tidak membahas soal yang memerlukan lebih dari satu teorema; bentuk itu dipecah pada Subbab E.",
        "Subbab ini memakai Subbab A sampai C dan Subbab B Bab 6.",
        "Memilih teorema berdasarkan bentuk medan tanpa melihat wilayahnya.",
        S1,
    ),
    s(
        "Kasus batas: soal yang memerlukan dua teorema",
        "Pembaca mampu memecah soal, lalu memakai dua teorema berurutan.",
        ["Pemecahan soal menjadi dua bagian", "Urutan pemakaian teorema", "Contoh permukaan dengan satu penutup"],
        "Sebagian soal memerlukan dua teorema, misalnya permukaan tertutup yang salah satu sisinya dipakai untuk menghitung sirkulasi. "
        "Soal semacam itu dipecah dan tiap bagian diselesaikan dengan teorema yang sesuai.",
        "Pertama pecah soalnya, lalu tentukan teorema tiap bagian, kemudian hitung berurutan, misalnya permukaan dengan satu penutup.",
        "Contoh: tabung dengan penutup atas dan bawah dipecah menjadi bagian tertutup dan bagian terbuka. Latihan: pecah soal pada "
        "kubus tanpa satu sisi.",
        "Pembahasan tidak membahas pemecahan optimal; jumlah bagian tidak dioptimalkan.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian persiapan.",
        "Memaksakan satu teorema pada soal yang memerlukan dua teorema.",
        S2,
    ),
)

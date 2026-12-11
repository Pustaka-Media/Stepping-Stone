# -*- coding: utf-8 -*-
"""bab19_c06.py — Bab 6 Buku 19: Sifat Integral Lipat dan Penilaian Tanpa Menghitung Penuh."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 sifat integral lipat."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.1 sifat dan penaksiran."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian sifat dan simetri."

BAB = bab(
    "Sifat Integral Lipat dan Penilaian Tanpa Menghitung Penuh",
    "Bab ini memakai sifat linear, simetri, dan estimasi untuk menilai integral lipat lebih hemat.",
    "Tanpa penaksiran galat yang ketat; taksiran di sini hanya dipakai sebagai pemeriksa hasil.",
    s(
        "Kelinearan dan penjumlahan wilayah",
        "Pembaca mampu memakai kelinearan dan penjumlahan wilayah, lalu menilai integral tanpa menghitung penuh.",
        [
            "Pemisahan suku pada integran",
            "Penjumlahan dua wilayah yang bersebelahan",
            "Contoh f + g pada dua bagian persegi",
        ],
        "Integral lipat dua bersifat linear dan dapat dijumlahkan antawilayah yang bersebelahan. Kedua sifat itu memungkinkan "
        "penilaian sebagian tanpa menghitung ulang seluruh integral.",
        "Pertama pisahkan integrannya, lalu pecah wilayahnya bila perlu, kemudian jumlahkan hasil tiap bagian, misalnya "
        "dua bagian persegi dengan integran berbeda.",
        "Contoh: pada persegi 0 ≤ x, y ≤ 2, integran 3 + x y terpisah menjadi 3·4 + 4 = 16. Latihan: hitung integran 5 − x y "
        "pada persegi yang sama lewat pemisahan.",
        "Pembahasan tidak membahas wilayah yang tumpang tindih; wilayah yang dipakai selalu bersebelahan.",
        "Subbab ini memakai kelinearan Subbab D Bab 1 dan penjumlahan wilayah Bab 4.",
        "Menjumlahkan dua wilayah yang tumpang tindih, sehingga sebagian luasnya terhitung dua kali.",
        S1,
    ),
    s(
        "Simetri genap dan ganjil",
        "Pembaca mampu memakai simetri genap dan ganjil, lalu menyimpulkan integral yang bernilai nol.",
        [
            "Integran ganjil terhadap satu peubah",
            "Wilayah simetris terhadap sumbu",
            "Contoh x pada cakram simetris",
        ],
        "Integran ganjil terhadap satu peubah pada wilayah yang simetris terhadap sumbu itu memberi integral nol. Sifat itu "
        "dipakai untuk melewati perhitungan panjang.",
        "Pertama periksa simetri wilayahnya, lalu periksa kegenapan integrannya, kemudian simpulkan, misalnya x pada cakram "
        "berpusat di titik asal.",
        "Contoh: integran x pada cakram x² + y² ≤ 1 bernilai 0 karena ganjil terhadap x dan wilayahnya simetris. Latihan: "
        "tentukan nilai integran y pada cakram yang sama.",
        "Pembahasan tidak membahas simetri terhadap garis miring; simetri dibatasi pada sumbu koordinat.",
        "Subbab ini memakai fungsi ganjil Buku 02 Bab 3 dan wilayah simetris Bab 4.",
        "Menyimpulkan integral nol tanpa memeriksa simetri wilayahnya, sehingga hasilnya keliru.",
        S2,
    ),
    s(
        "Taksiran bawah dan atas",
        "Pembaca mampu menyusun taksiran bawah dan atas, lalu mempersempitnya dengan nilai integran.",
        [
            "Perkalian nilai terkecil dengan luas",
            "Perkalian nilai terbesar dengan luas",
            "Contoh x + y pada persegi satuan",
        ],
        "Taksiran bawah adalah nilai terkecil integran dikali luas wilayah, sedangkan taksiran atas memakai nilai "
        "terbesarnya. Hasil sebenarnya selalu berada di antara keduanya.",
        "Pertama tentukan nilai terkecil dan terbesar, lalu kalikan dengan luas wilayah, kemudian apit hasilnya, misalnya "
        "x + y pada persegi satuan terletak antara 0 dan 2.",
        "Contoh: integran x + y pada persegi satuan bernilai 1 dan terletak antara 0 dan 2. Latihan: apit integran 2 + x y "
        "pada persegi yang sama.",
        "Pembahasan tidak membahas taksiran yang lebih tajam dengan pembagian wilayah; cara itu masuk pada Bab 16.",
        "Subbab ini memakai ketaksamaan Subbab D Bab 1 dan luas wilayah Bab 4.",
        "Memakai nilai integran di satu titik sebagai taksiran atas, padahal nilainya belum tentu terbesar.",
        S3,
    ),
    s(
        "Nilai rata-rata pada wilayah",
        "Pembaca mampu menghitung nilai rata-rata pada wilayah, lalu menafsirkannya secara geometris.",
        [
            "Nilai rata-rata sebagai integral dibagi luas",
            "Tafsir sebagai tinggi rata-rata permukaan",
            "Contoh x + y pada persegi satuan",
        ],
        "Nilai rata-rata fungsi pada wilayah adalah integralnya dibagi luas wilayah. Secara geometris, nilai itu adalah "
        "tinggi rata-rata permukaan di atas wilayahnya.",
        "Pertama hitung integralnya, lalu bagi dengan luas wilayahnya, kemudian tafsirkan, misalnya x + y pada persegi "
        "satuan memberi 1/1 = 1.",
        "Contoh: nilai rata-rata x + y pada persegi satuan bernilai 1, yaitu separuh tinggi maksimumnya. Latihan: hitung "
        "nilai rata-rata x² pada persegi 0 ≤ x, y ≤ 1.",
        "Pembahasan tidak membahas nilai rata-rata berbobot; bentuk itu memakai kepadatan pada Bab 9.",
        "Subbab ini memakai nilai rata-rata Buku 14 Bab 6 dan luas wilayah Bab 4.",
        "Membagi dengan luas persegi luar, padahal wilayahnya hanya sebagian dari persegi itu.",
        S1,
    ),
    s(
        "Sifat yang tidak berlaku",
        "Pembaca mampu menunjukkan sifat yang tidak berlaku pada integral lipat, lalu memperbaikinya.",
        [
            "Perkalian integral yang tidak dapat dipisah",
            "Wilayah yang tidak berbentuk persegi",
            "Contoh x y pada segitiga",
        ],
        "Sifat pemisahan hasil kali hanya berlaku pada persegi panjang. Pada wilayah lain, pemisahan itu tidak sah karena "
        "batasnya saling bergantung.",
        "Pertama periksa bentuk wilayahnya, lalu pilih pemisahan atau integrasi berurutan, kemudian hitung, misalnya x y pada "
        "segitiga.",
        "Contoh: x y pada segitiga 0 ≤ y ≤ x ≤ 1 bernilai 1/8 dan tidak dapat dipisah menjadi hasil kali dua integral. "
        "Latihan: hitung x y pada segitiga 0 ≤ x ≤ y ≤ 1.",
        "Pembahasan tidak membahas wilayah yang dapat dipisah lewat penggantian peubah; bentuk itu masuk Bab 8.",
        "Subbab ini memakai Subbab A dan pemisahan Subbab C Bab 2.",
        "Memisahkan integral pada wilayah segitiga, sehingga nilai yang diperoleh tidak sesuai.",
        S2,
    ),
    s(
        "Kasus batas: simetri yang rusak oleh integran",
        "Pembaca mampu mengenali simetri yang rusak oleh integran, lalu menghitung sumbunya dengan benar.",
        [
            "Wilayah simetris dengan integran tak simetris",
            "Sumbangan suku ganjil dan suku genap",
            "Contoh 1 + x pada cakram satuan",
        ],
        "Wilayah yang simetris belum tentu memberi integral nol bila integrannya tidak simetris. Suku ganjilnya hilang, "
        "sedangkan suku genapnya tetap tersisa.",
        "Pertama pisahkan integrannya, lalu hilangkan suku ganjilnya, kemudian hitung suku genapnya, misalnya 1 + x pada "
        "cakram satuan.",
        "Contoh: integran 1 + x pada cakram satuan bernilai π karena suku x hilang dan suku 1 tersisa. Latihan: hitung "
        "integran 2 + y pada cakram yang sama.",
        "Pembahasan tidak membahas integran dengan suku silang x y pada wilayah simetris; bentuk itu dibahas di latihan.",
        "Subbab ini memakai Subbab B dan menutup rangkaian sifat integral.",
        "Menyimpulkan seluruh integral nol hanya karena wilayahnya simetris.",
        S3,
    ),
)

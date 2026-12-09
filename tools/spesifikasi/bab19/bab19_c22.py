# -*- coding: utf-8 -*-
"""bab19_c22.py — Bab 22 Buku 19: Studi Kasus: Menghitung Besaran Akumulatif pada Wilayah Rumit."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3 dan §15.6 studi kasus."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 studi kasus wilayah terpotong."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1* dan *I.2*, studi kasus domain lipat."

BAB = bab(
    "Studi Kasus: Menghitung Besaran Akumulatif pada Wilayah Rumit",
    "Bab ini menuntun penyelesaian akumulasi pada wilayah berkelok dari gambar sampai angka akhir. Spesifikasi "
    "kasus: satu domain lipat terpotong beserta batas integral yang diserahkan.",
    "Kasus dibatasi pada satu domain dua dimensi dengan batas parabola dan garis; volume yang dihitung memakai bidang atas "
    "datar miring, bukan permukaan lengkung.",
    s(
        "Membedah domain lipat terpotong",
        "Pembaca mampu membedah domain lipat terpotong, lalu menyebutkan batas bawah dan atasnya.",
        [
            "Domain antara y = x² dan y = 2 − x",
            "Titik potong sebagai ujung selang",
            "Contoh domain terpotong pada −2 ≤ x ≤ 1",
        ],
        "Domain kasus ini dibatasi parabola y = x² di bawah dan garis y = 2 − x di atas. Ujung selangnya adalah titik potong "
        "kedua kurva, yaitu x = −2 dan x = 1.",
        "Pertama cari titik potongnya, lalu tentukan batas bawah dan atasnya, kemudian tuliskan selangnya, misalnya domain "
        "antara y = x² dan y = 2 − x.",
        "Contoh: domain antara y = x² dan y = 2 − x memiliki titik potong (−2, 4) dan (1, 1) sehingga selangnya −2 ≤ x ≤ 1. "
        "Latihan: tentukan titik potong y = x² dan y = 3 − 2x.",
        "Pembahasan tidak membahas domain yang terbelah dua oleh kurva ketiga; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai wilayah tipe I Bab 4 dan titik potong Buku 01 Bab 9.",
        "Mengambil ujung selang dari gambar tanpa menghitung titik potongnya, sehingga batasnya bergeser.",
        S1,
    ),
    s(
        "Batas integral yang diserahkan",
        "Pembaca mampu menuliskan batas integral yang diserahkan, lalu memeriksanya dengan titik uji.",
        [
            "Batas dalam dari x² sampai 2 − x",
            "Batas luar dari −2 sampai 1",
            "Contoh pemeriksaan titik (0; 1)",
        ],
        "Batas integral kasus ini ditulis dengan integral luar dari −2 sampai 1 dan integral dalam dari x² sampai 2 − x. "
        "Keduanya diperiksa dengan satu titik uji di dalam domain.",
        "Pertama tuliskan batasnya, lalu pilih titik uji, kemudian periksa ketaksamaannya, misalnya titik (0; 1) memenuhi "
        "0 ≤ 1 ≤ 2.",
        "Contoh: titik (0; 1) memenuhi 0² = 0 ≤ 1 ≤ 2 − 0 = 2 sehingga berada di dalam domain. Latihan: periksa titik (0,5; 2) "
        "pada domain yang sama.",
        "Pembahasan tidak membahas penulisan batas dengan urutan terbalik; bentuk itu dibahas pada Bab 13.",
        "Subbab ini memakai Subbab A dan batas berganda Bab 3.",
        "Menuliskan batas luar sebagai fungsi x, sehingga hasil akhirnya masih memuat peubah.",
        S2,
    ),
    s(
        "Luas domain sebagai pemeriksa awal",
        "Pembaca mampu menghitung luas domain, lalu memakainya sebagai pemeriksa besaran berikutnya.",
        [
            "Integran tetap 1 pada domain",
            "Pemeriksaan dengan luas bangun pembanding",
            "Contoh luas 9/2",
        ],
        "Luas domain dihitung lebih dahulu sebagai pemeriksa awal. Nilainya menjadi pembanding bagi massa dan volume pada "
        "subbab berikutnya.",
        "Pertama integralkan selisih batasnya, lalu hitung hasilnya, kemudian bandingkan dengan luas bangun pembanding, "
        "misalnya luas 9/2.",
        "Contoh: domain antara y = x² dan y = 2 − x memiliki luas 9/2 ≈ 4,5 satuan luas. Latihan: hitung luas domain antara "
        "y = x² dan y = 3 − 2x.",
        "Pembahasan tidak membahas luas bangun pembanding yang tidak tersedia; pemeriksaan memakai taksiran selang.",
        "Subbab ini memakai luas wilayah Bab 7 dan Subbab A.",
        "Mengintegralkan selisih batas dengan urutan terbalik, sehingga luasnya menjadi negatif.",
        S3,
    ),
    s(
        "Volume di atas domain dengan bidang atas miring",
        "Pembaca mampu menghitung volume di atas domain, lalu memilih bidang atasnya sebagai integran.",
        [
            "Bidang atas z = 2 − x sebagai integran",
            "Batas z dari 0 sampai 2 − x",
            "Contoh volume 81/20",
        ],
        "Volume pada kasus ini memakai bidang atas z = 2 − x sehingga integran volumnya bergantung pada x saja. Batas z "
        "berjalan dari bidang z = 0 sampai bidang miring itu.",
        "Pertama tentukan bidang atasnya, lalu tuliskan batas z, kemudian integralkan pada domain, misalnya bidang atas "
        "z = 2 − x.",
        "Contoh: volume di atas domain dan di bawah z = 2 − x bernilai 81/20 = 4,05 satuan volume. Latihan: hitung volume "
        "dengan bidang atas z = 3 − x.",
        "Pembahasan tidak membahas bidang atas yang memotong domain di tengah; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai volume benda ruang Bab 11 dan Subbab C.",
        "Memakai bidang atas konstan, sehingga volumenya dihitung sebagai luas dikali tinggi tetap.",
        S1,
    ),
    s(
        "Massa dan momen dengan kepadatan 2 + x",
        "Pembaca mampu menghitung massa dan momen, lalu memeriksanya dengan taksiran selang.",
        [
            "Kepadatan 2 + x pada domain",
            "Momen terhadap kedua sumbu",
            "Contoh massa 27/4 dan momen 351/40 serta −27/20",
        ],
        "Kepadatan kasus ini adalah 2 + x yang selalu positif pada domain. Massa dan momennya dihitung dengan integran "
        "kepadatan dikali lengan yang sesuai.",
        "Pertama hitung massanya, lalu hitung kedua momennya, kemudian periksa tanda momennya, misalnya kepadatan 2 + x pada "
        "domain.",
        "Contoh: kepadatan 2 + x pada domain memberi massa 27/4 = 6,75 serta momen 351/40 = 8,775 dan −27/20 = −1,35. Latihan: "
        "hitung massa untuk kepadatan 3 + x pada domain yang sama.",
        "Pembahasan tidak membahas kepadatan yang berubah tanda pada domain; kepadatan selalu positif di sini.",
        "Subbab ini memakai massa dan momen Bab 9 serta Subbab B.",
        "Mengabaikan tanda momen yang negatif, sehingga koordinat pusat massanya bergeser ke sisi yang salah.",
        S2,
    ),
    s(
        "Pusat massa dan tafsirnya",
        "Pembaca mampu menentukan pusat massa, lalu menafsirkan pergeserannya terhadap titik berat domain.",
        [
            "Pusat massa (−1/5; 13/10)",
            "Perbandingan dengan titik berat domain",
            "Pemeriksaan letak di dalam domain",
        ],
        "Pusat massa kasus ini terletak di (−1/5; 13/10), yaitu (−0,2; 1,3). Letaknya bergeser ke kiri dan ke atas karena "
        "kepadatan 2 + x lebih besar pada sisi kiri domain.",
        "Pertama bagi momen dengan massanya, lalu periksa letaknya di dalam domain, kemudian tafsirkan arah pergeserannya, "
        "misalnya (−0,2; 1,3).",
        "Contoh: pusat massa (−1/5; 13/10) berada di dalam domain dan bergeser ke kiri dari titik beratnya. Latihan: tafsirkan "
        "arah pergeseran bila kepadatannya 2 − x.",
        "Pembahasan tidak membahas kestabilan pelat secara mekanika; tafsir dibatasi pada arah pergeseran.",
        "Subbab ini memakai pusat massa Bab 9 dan Subbab E.",
        "Menafsirkan pergeseran tanpa memeriksa sebaran kepadatannya, sehingga arahnya terbalik.",
        S3,
    ),
    s(
        "Kasus batas: pemeriksaan di titik potong",
        "Pembaca mampu memeriksa hasil di titik potong, lalu memastikan batasnya menutup rapat di kedua ujung.",
        [
            "Pemeriksaan batas di x = −2 dan x = 1",
            "Nilai kedua batas yang sama di ujung",
            "Contoh 4 = 4 dan 1 = 1",
        ],
        "Di kedua ujung selang, batas bawah dan batas atas harus memberi nilai yang sama. Bila tidak sama, titik potongnya "
        "salah dan seluruh hasil kasus ini perlu dihitung ulang.",
        "Pertama hitung nilai batas bawah di ujungnya, lalu hitung batas atasnya, kemudian bandingkan, misalnya 4 = 4 di "
        "x = −2.",
        "Contoh: di x = −2 kedua batas bernilai 4, dan di x = 1 kedua batas bernilai 1, sehingga selangnya menutup rapat. "
        "Latihan: periksa penutupan selang untuk domain antara y = x² dan y = 3 − 2x.",
        "Pembahasan tidak membahas domain yang batasnya bersilangan di tengah selang; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A sampai F dan menutup studi kasus.",
        "Memeriksa hanya satu ujung selang, sehingga titik potong yang salah tetap lolos.",
        S1,
    ),
)

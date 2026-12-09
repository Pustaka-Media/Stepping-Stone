# -*- coding: utf-8 -*-
"""bab19_c03.py — Bab 3 Buku 19: Batas Berganda yang Bergantung Peubah."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 batas bergantung peubah."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 batas wilayah umum."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1: Double Integrals*, bagian penentuan batas."

BAB = bab(
    "Batas Berganda yang Bergantung Peubah",
    "Bab ini menangani batas luar yang memuat peubah lain melalui integrasi berurutan yang benar. Bentuk batas "
    "ditulis eksplisit sebagai integral luar dx dari a sampai b berisi integral dalam dy dari g1(x) sampai g2(x) "
    "beserta analog tiga dimensinya, tanpa peubah lain tersisa pada batas integral luar yang dievaluasi.",
    "Batas luar wajib berupa konstanta; bila masih memuat peubah, penulisan batasnya belum selesai dan urutannya perlu "
    "disusun ulang.",
    s(
        "Bentuk baku batas bergantung peubah",
        "Pembaca mampu menuliskan bentuk baku batas bergantung peubah, lalu memeriksa batas luarnya konstan.",
        [
            "Integral luar dx dari a sampai b",
            "Integral dalam dy dari g1(x) sampai g2(x)",
            "Contoh y dari x sampai x² pada x dari 0 sampai 1",
        ],
        "Batas bergantung peubah ditulis dengan integral luar berbatas konstanta dan integral dalam berbatas fungsi peubah "
        "luar. Semua peubah pada batas dalam sudah terikat oleh batas luar.",
        "Pertama tetapkan peubah luar, lalu nyatakan batas dalam sebagai fungsi peubah luar, kemudian tuliskan integralnya, "
        "misalnya y dari x sampai x² dengan x dari 0 sampai 1.",
        "Contoh: integral dengan y dari x sampai x² dan x dari 0 sampai 1 bernilai ∫₀¹ (x² − x) dx = −1/6 untuk integran "
        "tetap 1, dan tanda negatif itu menandakan kedua batasnya tertukar. Latihan: hitung integral yang sama dengan batas "
        "y dari x² sampai x.",
        "Pembahasan tidak membahas wilayah yang tidak dapat ditulis dengan satu pasang batas; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai Subbab B Bab 2 dan grafik fungsi Buku 02 Bab 3.",
        "Menuliskan batas luar yang masih memuat peubah, sehingga hasil akhirnya bergantung pada peubah bebas.",
        S1,
    ),
    s(
        "Menentukan batas dari gambar wilayah",
        "Pembaca mampu menentukan batas dari gambar wilayah, lalu memindahkan gambar itu menjadi dua ketaksamaan.",
        [
            "Pembacaan sisi kiri dan kanan wilayah",
            "Pembacaan sisi bawah dan atas",
            "Contoh wilayah antara y = x dan y = x²",
        ],
        "Batas integral dibaca dari gambar wilayah: batas bawah dan atas menjadi batas integral dalam, sedangkan batas kiri "
        "dan kanan menjadi batas integral luar. Kedua pasang batas itu harus saling cocok di titik potongnya.",
        "Pertama gambar wilayahnya, lalu baca batas bawah dan atas, kemudian tentukan batas kiri dan kanannya, misalnya "
        "wilayah antara y = x dan y = x² dari x = 0 sampai 1.",
        "Contoh: wilayah antara y = x dan y = x² pada 0 ≤ x ≤ 1 memiliki batas dalam y dari x² sampai x. Latihan: gambar "
        "wilayah antara y = 0 dan y = 4 − x² pada 0 ≤ x ≤ 2.",
        "Pembahasan tidak membahas wilayah yang sisinya berupa kurva tertutup penuh; bentuk itu dipecah menjadi dua bagian.",
        "Subbab ini memakai gambar daerah Buku 15 Bab 1 dan pertidaksamaan Buku 01 Bab 4.",
        "Membaca batas atas dan bawah dari sisi kiri dan kanan, sehingga kedua batasnya tertukar.",
        S2,
    ),
    s(
        "Evaluasi berurutan dengan batas fungsi",
        "Pembaca mampu mengevaluasi integral dengan batas fungsi, lalu menyederhanakan hasil integral dalamnya.",
        [
            "Substitusi batas fungsi ke antiturunan",
            "Penyederhanaan sebelum integral luar",
            "Contoh x + y dengan y dari 0 sampai x",
        ],
        "Pada integral dalam, batas fungsi disubstitusikan ke antiturunannya sehingga hasilnya masih memuat peubah luar. "
        "Hasil itu disederhanakan lebih dahulu sebelum diintegralkan pada batas luar.",
        "Pertama integralkan terhadap peubah dalam, lalu substitusikan kedua batas fungsinya, kemudian sederhanakan, misalnya "
        "x + y dengan y dari 0 sampai x memberi x² + x²/2.",
        "Contoh: integran x + y dengan y dari 0 sampai x dan x dari 0 sampai 1 bernilai ∫₀¹ (3x²/2) dx = 1/2. Latihan: "
        "hitung integran 2x y dengan batas yang sama.",
        "Pembahasan tidak membahas integran yang menghasilkan bentuk akar; bentuk itu dibahas pada latihan Bab 17.",
        "Subbab ini memakai Subbab A dan antiturunan Buku 09 Bab 2.",
        "Mensubstitusikan batas fungsi ke integral luar, sehingga hasilnya memuat peubah yang seharusnya sudah hilang.",
        S3,
    ),
    s(
        "Analog tiga dimensi: dua batas dalam",
        "Pembaca mampu menyusun analog tiga dimensi, lalu memastikan hanya batas terluar yang konstan.",
        [
            "Integral luar dx dengan batas konstanta",
            "Dua batas dalam yang bergantung peubah luar",
            "Contoh z dari 0 sampai x y dengan y dari 0 sampai x",
        ],
        "Pada integral lipat tiga, dua batas dalam boleh bergantung peubah dan hanya batas terluar yang konstan. Setiap "
        "batas dalam hanya memuat peubah yang sudah ditetapkan oleh batas di luarnya.",
        "Pertama tetapkan peubah terluar, lalu susun batas tengah, kemudian batas terdalam, misalnya z dari 0 sampai x y, "
        "y dari 0 sampai x, dan x dari 0 sampai 1.",
        "Contoh: batas z dari 0 sampai x y, y dari 0 sampai x, dan x dari 0 sampai 1 memberi volume 1/8 untuk integran "
        "tetap 1. Latihan: hitung volume dengan z dari 0 sampai x + y pada batas yang sama.",
        "Pembahasan tidak membahas urutan tiga lapis selain dz dy dx; urutan lain dibahas pada Bab 13.",
        "Subbab ini memakai Subbab A dan integral lipat tiga Bab 10.",
        "Membiarkan peubah y muncul pada batas z padahal y baru ditetapkan setelahnya.",
        S1,
    ),
    s(
        "Mengubah batas fungsi menjadi batas konstan",
        "Pembaca mampu mengubah batas fungsi menjadi batas konstan, lalu menjelaskan syarat yang harus dipenuhi.",
        [
            "Penggantian peubah agar batas menjadi konstan",
            "Faktor Jacobian yang menyertai penggantian",
            "Contoh x = u, y = u v",
        ],
        "Batas fungsi dapat diubah menjadi batas konstan melalui penggantian peubah. Penggantian itu menuntut faktor "
        "Jacobian agar luasnya tetap terhitung benar.",
        "Pertama pilih penggantian yang meluruskan batas, lalu hitung Jacobiannya, kemudian tuliskan integral baru, misalnya "
        "x = u dan y = u v pada segitiga.",
        "Contoh: segitiga 0 ≤ y ≤ x ≤ 1 menjadi 0 ≤ u ≤ 1 dan 0 ≤ v ≤ 1 dengan Jacobian u. Latihan: tentukan penggantian "
        "untuk wilayah 0 ≤ y ≤ x².",
        "Pembahasan tidak membahas pemilihan penggantian yang rumit; faktor Jacobian dibahas pada Bab 8.",
        "Subbab ini memakai Subbab A dan penggantian peubah Buku 11 Bab 2.",
        "Mengganti peubah tanpa menghitung Jacobian, sehingga luas wilayahnya tidak lagi sesuai.",
        S2,
    ),
    s(
        "Pemeriksaan batas dengan titik uji",
        "Pembaca mampu memeriksa batas dengan titik uji, lalu memastikan titik itu benar-benar berada di dalam wilayah.",
        [
            "Pemilihan titik uji di dalam wilayah",
            "Pemeriksaan ketaksamaan batas",
            "Contoh titik (0,5; 0,6) pada wilayah antara y = x² dan y = x",
        ],
        "Batas yang benar selalu memuat titik uji dari wilayahnya. Titik di luar wilayah atau di luar batas menunjukkan "
        "bahwa salah satu ketaksamaan terbalik.",
        "Pertama pilih titik di dalam wilayah, lalu periksa kedua ketaksamaannya, kemudian perbaiki batas yang salah, "
        "misalnya (0,5; 0,6) berada antara x² = 0,25 dan x = 0,5.",
        "Contoh: titik (0,5; 0,6) tidak berada di antara y = x² dan y = x, sehingga wilayahnya bukan yang dimaksud. Latihan: "
        "periksa titik (0,5; 0,3) pada wilayah yang sama.",
        "Pembahasan tidak membahas wilayah yang tidak terhubung; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab B dan pertidaksamaan Subbab B Bab 1.",
        "Memilih titik uji di luar wilayah, sehingga batas yang salah tetap tampak benar.",
        S3,
    ),
    s(
        "Kasus batas: batas luar yang masih memuat peubah",
        "Pembaca mampu memperbaiki batas luar yang masih memuat peubah, lalu menuliskan ulang integralnya dengan benar.",
        [
            "Gejala batas luar tidak konstan",
            "Penyusunan ulang urutan integrasi",
            "Contoh y dari 0 sampai 2x pada x dari 0 sampai y",
        ],
        "Batas luar yang masih memuat peubah menandakan penulisan batasnya belum selesai. Integral seperti itu harus "
        "disusun ulang dengan memilih peubah luar yang batasnya benar-benar konstan.",
        "Pertama periksa batas terluarnya, lalu pilih peubah luar lain, kemudian susun ulang batasnya, misalnya y luar dari "
        "0 sampai 2 dengan x dalam dari y/2 sampai 1.",
        "Contoh: batas x dari 0 sampai y dengan y dari 0 sampai 2 sudah benar, sedangkan y dari 0 sampai 2x dengan x luar "
        "tidak sah. Latihan: susun ulang batas x dari y/2 sampai 1.",
        "Pembahasan tidak membahas wilayah yang batasnya tidak dapat diluruskan; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai Subbab A sampai F dan menutup rangkaian batas bergantung peubah.",
        "Membiarkan peubah tertinggal pada batas luar, sehingga hasil akhirnya bukan bilangan.",
        S1,
    ),
)

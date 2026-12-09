# -*- coding: utf-8 -*-
"""bab19_c04.py — Bab 4 Buku 19: Wilayah Tipe I dan Tipe II serta Penulisan Batas."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.3 wilayah tipe I dan II."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 wilayah tipe I dan tipe II."
S3 = "Paul Dawkins, *Paul's Online Math Notes: Calculus III*, Lamar University, bagian *Double Integrals over General Regions*."

BAB = bab(
    "Wilayah Tipe I dan Tipe II serta Penulisan Batas",
    "Bab ini membedakan wilayah dibatasi fungsi vertikal dan horizontal beserta cara menuliskan batasnya.",
    "Tanpa perubahan koordinat dan tanpa wilayah berlubang yang rumit; keduanya dibahas pada Bab 8 dan Bab 14.",
    s(
        "Wilayah tipe I: dibatasi dua grafik vertikal",
        "Pembaca mampu mengenali wilayah tipe I, lalu menuliskan batasnya sebagai integral berurutan.",
        [
            "Batas bawah dan atas berupa fungsi x",
            "Batas kiri dan kanan berupa konstanta",
            "Contoh wilayah antara y = x² dan y = 4",
        ],
        "Wilayah tipe I dibatasi dua grafik fungsi x dengan batas kiri dan kanan berupa konstanta. Integralnya ditulis "
        "dengan integral dalam terhadap y dan integral luar terhadap x.",
        "Pertama periksa batas bawah dan atasnya, lalu pastikan keduanya fungsi x, kemudian tuliskan batasnya, misalnya "
        "y dari x² sampai 4 dengan x dari −2 sampai 2.",
        "Contoh: wilayah antara y = x² dan y = 4 memiliki luas ∫₋₂² (4 − x²) dx = 32/3. Latihan: tentukan luas wilayah "
        "antara y = x² dan y = 9.",
        "Pembahasan tidak membahas wilayah yang batas atasnya berganti fungsi di tengah; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai batas fungsi Bab 3 dan grafik parabola Buku 02 Bab 5.",
        "Menuliskan batas kiri dan kanan sebagai fungsi x, padahal keduanya harus konstanta.",
        S1,
    ),
    s(
        "Wilayah tipe II: dibatasi dua grafik horizontal",
        "Pembaca mampu mengenali wilayah tipe II, lalu menuliskan batasnya dengan urutan terbalik.",
        [
            "Batas kiri dan kanan berupa fungsi y",
            "Batas bawah dan atas berupa konstanta",
            "Contoh wilayah antara x = y² dan x = 4",
        ],
        "Wilayah tipe II dibatasi dua grafik fungsi y dengan batas bawah dan atas berupa konstanta. Integralnya ditulis "
        "dengan integral dalam terhadap x dan integral luar terhadap y.",
        "Pertama periksa batas kiri dan kanannya, lalu pastikan keduanya fungsi y, kemudian tuliskan batasnya, misalnya "
        "x dari y² sampai 4 dengan y dari −2 sampai 2.",
        "Contoh: wilayah antara x = y² dan x = 4 memiliki luas ∫₋₂² (4 − y²) dy = 32/3, sama dengan luas pada Subbab A. "
        "Latihan: tentukan luas wilayah antara x = y² dan x = 1.",
        "Pembahasan tidak membahas wilayah yang sekaligus tipe I dan tipe II dengan batas berbeda; bentuk itu dibahas pada "
        "Subbab D.",
        "Subbab ini memakai Subbab A dan grafik fungsi Buku 02 Bab 3.",
        "Memakai batas y untuk integral dalam x, sehingga kedua batasnya tertukar.",
        S2,
    ),
    s(
        "Wilayah yang termasuk kedua tipe",
        "Pembaca mampu menentukan tipe wilayah, lalu memilih tipe yang batasnya lebih sederhana.",
        [
            "Pemeriksaan sudut dan sisi wilayah",
            "Perbandingan jumlah suku batas",
            "Contoh segitiga dengan titik (0, 0), (4, 0), dan (0, 2)",
        ],
        "Sebagian wilayah termasuk tipe I maupun tipe II, sehingga tipe yang dipilih bebas. Pilihannya didasarkan pada "
        "bentuk batas yang lebih sederhana, bukan pada kebiasaan.",
        "Pertama periksa apakah batasnya dapat ditulis sebagai fungsi x dan sebagai fungsi y, lalu bandingkan bentuknya, "
        "kemudian pilih yang lebih ringkas, misalnya segitiga dengan sisi miring 2x + 4y = 8.",
        "Contoh: segitiga (0, 0), (4, 0), (0, 2) dapat ditulis dengan y dari 0 sampai 2 − x/2 atau x dari 0 sampai 4 − 2y. "
        "Latihan: hitung luasnya dengan kedua tipe.",
        "Pembahasan tidak membandingkan panjang perhitungan secara rinci; pilihan didasarkan pada bentuk batasnya.",
        "Subbab ini memakai Subbab A dan B serta persamaan garis Buku 01 Bab 9.",
        "Memilih tipe tanpa memeriksa bentuk batasnya, sehingga muncul akar atau pecahan yang tidak perlu.",
        S3,
    ),
    s(
        "Memecah wilayah menjadi beberapa bagian",
        "Pembaca mampu memecah wilayah menjadi beberapa bagian, lalu menjumlahkan integral tiap bagian.",
        [
            "Titik tempat batas atas berganti",
            "Penjumlahan integral pada bagian-bagiannya",
            "Contoh wilayah antara y = x dan y = x² pada 0 ≤ x ≤ 2",
        ],
        "Wilayah yang batas atasnya berganti fungsi di tengah harus dipecah pada titik pergantiannya. Integral total adalah "
        "jumlah integral pada setiap bagian.",
        "Pertama cari titik pergantian batasnya, lalu pecah wilayahnya, kemudian jumlahkan integralnya, misalnya batas "
        "berganti di x = 1.",
        "Contoh: wilayah antara y = x dan y = x² pada 0 ≤ x ≤ 2 dipecah di x = 1 menjadi dua integral. Latihan: tentukan "
        "titik pergantian batas untuk wilayah antara y = 4 − x² dan y = x.",
        "Pembahasan tidak membahas wilayah dengan lebih dari dua titik pergantian; bentuk itu dipecah berulang.",
        "Subbab ini memakai Subbab A dan titik potong Buku 01 Bab 9.",
        "Menuliskan satu integral untuk wilayah yang batas atasnya berganti, sehingga sebagian wilayahnya hilang.",
        S1,
    ),
    s(
        "Pemeriksaan batas dengan arah panah",
        "Pembaca mampu memeriksa batas dengan arah panah, lalu memastikan batas dalam bergerak searah panahnya.",
        [
            "Panah vertikal untuk tipe I",
            "Panah horizontal untuk tipe II",
            "Contoh wilayah berbentuk segitiga",
        ],
        "Batas dalam bergerak searah panah yang digambar pada wilayah: panah vertikal untuk tipe I dan panah horizontal "
        "untuk tipe II. Ujung panah menunjukkan batas masuk dan batas keluarnya.",
        "Pertama gambar wilayahnya, lalu gambar panah pada arah yang dipilih, kemudian baca batas masuk dan keluarnya, "
        "misalnya panah vertikal masuk di y = x² dan keluar di y = 4.",
        "Contoh: pada wilayah antara y = x² dan y = 4, panah vertikal masuk di y = x² dan keluar di y = 4. Latihan: gambar "
        "panah horizontal untuk wilayah yang sama dan baca batasnya.",
        "Pembahasan tidak membahas wilayah yang panahnya keluar-masuk lebih dari sekali; bentuk itu dipecah.",
        "Subbab ini memakai Subbab A dan B serta gambar daerah Buku 15 Bab 1.",
        "Membaca batas masuk dari ujung panah yang salah, sehingga kedua batasnya terbalik.",
        S2,
    ),
    s(
        "Kasus batas: wilayah yang tidak bertipe tunggal",
        "Pembaca mampu mengenali wilayah yang tidak bertipe tunggal, lalu memilih cara penulisan yang sah.",
        [
            "Wilayah dengan lubang di tengah",
            "Wilayah dengan sisi melengkung tertutup",
            "Contoh cincin 1 ≤ x² + y² ≤ 4",
        ],
        "Sebagian wilayah tidak dapat ditulis sebagai satu wilayah tipe I atau tipe II. Wilayah seperti itu ditulis sebagai "
        "selisih dua wilayah atau dipecah menjadi beberapa bagian.",
        "Pertama periksa apakah wilayahnya berlubang, lalu tuliskan sebagai selisih wilayah luar dan dalam, kemudian "
        "hitung luasnya, misalnya cincin 1 ≤ x² + y² ≤ 4.",
        "Contoh: cincin 1 ≤ x² + y² ≤ 4 memiliki luas 4π − π = 3π lewat selisih dua cakram. Latihan: tentukan luas cincin "
        "1 ≤ x² + y² ≤ 9 dengan cara yang sama.",
        "Pembahasan tidak membahas wilayah berlubang yang lubangnya tidak di tengah; bentuk itu memerlukan koordinat lain.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian tipe wilayah.",
        "Memaksakan satu pasang batas pada wilayah berlubang, sehingga lubangnya ikut terhitung.",
        S3,
    ),
)

# -*- coding: utf-8 -*-
"""bab19_c13.py — Bab 13 Buku 19: Pertukaran Urutan Integrasi pada Integral Lipat Tiga."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.7 urutan integrasi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.4 pertukaran urutan tiga lapis."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Triple Integrals*, bagian pengaturan ulang urutan."

BAB = bab(
    "Pertukaran Urutan Integrasi pada Integral Lipat Tiga",
    "Bab ini menyusun ulang urutan integrasi tiga lapis untuk memudahkan penilaian wilayah rumit.",
    "Tanpa penggantian peubah; penyusunan ulang hanya memakai pertukaran urutan dan gambar proyeksi.",
    s(
        "Enam urutan yang mungkin",
        "Pembaca mampu menyebutkan enam urutan integrasi, lalu memilih urutan yang batasnya paling sederhana.",
        [
            "Enam urutan dari dz dy dx sampai dy dx dz",
            "Pemeriksaan batas tiap urutan",
            "Contoh kotak satuan dengan enam urutan sama",
        ],
        "Integral lipat tiga memiliki enam urutan integrasi yang mungkin. Pada kotak dengan batas konstan, keenam urutan "
        "memberi nilai yang sama; pada wilayah lain hanya sebagian urutan yang praktis.",
        "Pertama daftar keenam urutannya, lalu periksa batas tiap urutan, kemudian pilih yang paling sederhana, misalnya "
        "kotak satuan.",
        "Contoh: pada kotak satuan, integran x y z bernilai 1/8 pada keenam urutan integrasi. Latihan: sebutkan keenam urutan "
        "untuk wilayah z dari 0 sampai 1 − x − y.",
        "Pembahasan tidak membahas bukti kesamaan keenam urutan; kesamaannya dipakai sebagai akibat teorema Fubini.",
        "Subbab ini memakai teorema Fubini Bab 5 dan Subbab A Bab 10.",
        "Menganggap keenam urutan selalu sama mudahnya, padahal batasnya dapat berbeda jauh.",
        S1,
    ),
    s(
        "Menyusun ulang melalui gambar proyeksi",
        "Pembaca mampu menyusun ulang urutan melalui gambar proyeksi, lalu membaca batas barunya.",
        [
            "Proyeksi pada bidang xy, xz, dan yz",
            "Pembacaan batas dari proyeksi",
            "Contoh wilayah di bawah z = 1 − x − y",
        ],
        "Penyusunan ulang urutan dilakukan dengan memilih bidang proyeksi yang sesuai. Batas dua lapis luar dibaca dari "
        "proyeksi itu, sedangkan lapis terdalam dibaca dari arah tegak lurusnya.",
        "Pertama pilih bidang proyeksinya, lalu gambar wilayah proyeksinya, kemudian baca batasnya, misalnya wilayah di bawah "
        "z = 1 − x − y diproyeksikan ke bidang xy.",
        "Contoh: wilayah di bawah z = 1 − x − y dengan x, y ≥ 0 diproyeksikan ke segitiga x + y ≤ 1. Latihan: proyeksikan "
        "wilayah yang sama ke bidang xz.",
        "Pembahasan tidak membahas proyeksi yang terbelah dua; bentuk itu dipecah pada Bab 14.",
        "Subbab ini memakai Subbab A dan wilayah tipe I Bab 4.",
        "Membaca batas lapis terdalam dari proyeksi, sehingga batasnya tertukar dengan lapis luar.",
        S2,
    ),
    s(
        "Pertukaran dua lapis luar",
        "Pembaca mampu menukar dua lapis luar, lalu menyesuaikan batasnya dengan benar.",
        [
            "Penukaran urutan dx dan dy",
            "Batas dalam yang tidak berubah",
            "Contoh segitiga x + y ≤ 1",
        ],
        "Menukar dua lapis luar tidak mengubah batas lapis terdalamnya, tetapi menuntut penulisan ulang batas kedua lapis "
        "luarnya. Batas baru dibaca dari proyeksi yang sama dengan arah baca yang berbeda.",
        "Pertama tuliskan proyeksi wilayahnya, lalu baca batas dengan urutan baru, kemudian susun integralnya, misalnya "
        "segitiga x + y ≤ 1.",
        "Contoh: proyeksi segitiga 0 ≤ y ≤ 1 − x dengan x dari 0 sampai 1 ditukar menjadi 0 ≤ x ≤ 1 − y. Latihan: tukar dua "
        "lapis luar pada proyeksi 0 ≤ y ≤ x².",
        "Pembahasan tidak membahas penukaran yang menuntut pemecahan wilayah; bentuk itu dibahas pada Bab 14.",
        "Subbab ini memakai Subbab B dan pertukaran urutan Bab 5.",
        "Menukar dua lapis luar tanpa mengubah batasnya, sehingga wilayahnya ikut berubah.",
        S3,
    ),
    s(
        "Memilih urutan dengan batas konstan terbanyak",
        "Pembaca mampu memilih urutan dengan batas konstan terbanyak, lalu menjelaskan keuntungannya.",
        [
            "Penghitungan jumlah batas konstan",
            "Keuntungan pada penilaian manual",
            "Contoh benda dengan proyeksi persegi",
        ],
        "Urutan yang batasnya paling banyak konstan lebih mudah dinilai. Karena itu urutan dipilih dengan menghitung berapa "
        "banyak dari ketiga batasnya berupa konstanta.",
        "Pertama daftar urutan yang mungkin, lalu hitung batas konstan pada tiap urutan, kemudian pilih yang terbanyak, "
        "misalnya benda dengan proyeksi persegi.",
        "Contoh: benda dengan proyeksi persegi 0 ≤ x, y ≤ 1 dan z dari 0 sampai x y memiliki dua batas konstan pada urutan "
        "dz dy dx. Latihan: hitung batas konstan pada urutan dx dz dy untuk benda itu.",
        "Pembahasan tidak membahas biaya perhitungan antiturunannya; pilihan hanya mempertimbangkan bentuk batas.",
        "Subbab ini memakai Subbab A sampai C dan batas konstan Bab 2.",
        "Memilih urutan yang batas luarnya konstan tetapi integrannya sulit diintegralkan.",
        S1,
    ),
    s(
        "Pemeriksaan hasil setelah penyusunan ulang",
        "Pembaca mampu memeriksa hasil penyusunan ulang, lalu memastikan nilai dan wilayahnya tetap.",
        [
            "Pemeriksaan wilayah yang sama",
            "Pemeriksaan nilai akhir yang sama",
            "Contoh volume 1/6",
        ],
        "Hasil penyusunan ulang diperiksa dari wilayah yang tetap sama dan nilai akhir yang tetap sama. Bila nilai berubah, "
        "ada batas yang salah dibaca ulang.",
        "Pertama periksa wilayahnya, lalu hitung nilai akhirnya, kemudian bandingkan dengan hasil urutan semula, misalnya "
        "volume 1/6 pada dua urutan.",
        "Contoh: volume di bawah z = 1 − x − y bernilai 1/6 pada urutan dz dy dx maupun dz dx dy. Latihan: periksa volume "
        "1/6 pada urutan dy dz dx.",
        "Pembahasan tidak membahas pemeriksaan numerik dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan pemeriksaan hasil Bab 5.",
        "Hanya memeriksa nilai akhirnya tanpa memeriksa wilayahnya, sehingga batas yang salah tetap lolos.",
        S2,
    ),
    s(
        "Kasus batas: urutan yang tidak mungkin ditulis",
        "Pembaca mampu menentukan urutan yang tidak mungkin ditulis sebagai satu integral, lalu memecahnya.",
        [
            "Wilayah yang terbelah pada satu urutan",
            "Pemecahan menjadi dua integral",
            "Contoh wilayah di atas z = x² dan di bawah z = 1",
        ],
        "Sebagian wilayah tidak dapat ditulis sebagai satu integral pada urutan tertentu karena terbelah dua. Wilayah seperti "
        "itu dipecah menjadi dua integral pada titik belahnya.",
        "Pertama gambar wilayahnya pada urutan yang diminta, lalu cari titik belahnya, kemudian jumlahkan dua integralnya, "
        "misalnya wilayah di atas z = x² dan di bawah z = 1.",
        "Contoh: wilayah di atas z = x² dan di bawah z = 1 dengan |x| ≤ 1 terbelah pada urutan dz dx dy di x = 0. Latihan: "
        "tentukan titik belah untuk wilayah di atas z = y².",
        "Pembahasan tidak membahas wilayah dengan lebih dari dua belahan; bentuknya dipecah berulang.",
        "Subbab ini memakai Subbab B dan menutup rangkaian pertukaran urutan tiga lapis.",
        "Memaksa satu integral untuk wilayah yang terbelah, sehingga salah satu bagiannya terlewat.",
        S3,
    ),
)

# -*- coding: utf-8 -*-
"""bab15_c18.py — Bab 18 Buku 15: Kesalahan Umum Geometri Ruang dan Penulisan Persamaan."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 kekeliruan tanda "
S_01 += "koordinat."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 kekeliruan penarikan akar."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 kekeliruan peubah "
S_03 += "yang hilang."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.3 kekeliruan penulisan bidang."
S_05 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 kekeliruan pembacaan gambar."
S_06 = "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.1 kekeliruan penarikan kesimpulan."

BAB = bab(
    "Kesalahan Umum Geometri Ruang dan Penulisan Persamaan",
    "Bab ini menghimpun kekeliruan yang paling sering muncul pada geometri ruang dan fungsi peubah banyak. Setiap "
    "kekeliruan disertai cara memeriksanya agar dapat ditemukan sebelum jawaban dikumpulkan.",
    "Tanpa pembahasan kekeliruan pada turunan dan integral fungsi peubah banyak; kekeliruan itu dibahas pada Buku 16 "
    "sampai Buku 20.",
    s(
        "Kekeliruan tanda dan urutan koordinat",
        "Pembaca mampu menemukan kekeliruan tanda dan urutan koordinat pada jawaban sendiri, lalu memperbaikinya.",
        [
            "Tanda pusat bola yang terbalik",
            "Urutan x, y, z yang tertukar",
            "Contoh pusat (1, −2, 3) yang ditulis (−1, 2, −3)",
        ],
        "Kekeliruan tanda paling sering muncul saat membaca pusat dari bentuk baku. Kekeliruan urutan muncul saat "
        "koordinat dipasangkan tanpa memperhatikan urutan x, y, lalu z.",
        "Pertama periksa kembali tanda di dalam kurung, lalu periksa urutan koordinat, kemudian masukkan titik uji ke "
        "persamaan asalnya, misalnya pusat (1, −2, 3) harus memberi suku (y + 2)².",
        "Contoh: bentuk baku (x − 1)² + (y + 2)² + (z − 3)² = 16 berpusat (1, −2, 3), bukan (−1, 2, −3). Latihan: "
        "tentukan pusat (x + 4)² + (y − 5)² + (z + 1)² = 9.",
        "Pembahasan tidak membahas kekeliruan tanda pada trigonometri; pembahasan dibatasi pada koordinat ruang.",
        "Subbab ini memakai bola Bab 2 dan kuadrik Bab 10.",
        "Membalik tanda pusat tanpa memeriksa kembali bentuk bakunya.",
        S_01,
    ),
    s(
        "Kekeliruan penarikan akar dan pembulatan",
        "Pembaca mampu menemukan kekeliruan penarikan akar dan pembulatan pada jawaban sendiri, lalu memperbaikinya.",
        [
            "Jari-jari yang ditulis sebagai kuadratnya",
            "Pembulatan yang terlalu awal",
            "Contoh bola x² + y² + z² = 25 dengan jari-jari 5",
        ],
        "Kekeliruan akar muncul saat konstanta ruas kanan ditulis sebagai jari-jari tanpa ditarik akarnya. Kekeliruan "
        "pembulatan muncul saat hasil antara dibulatkan sebelum perhitungan selesai.",
        "Pertama periksa apakah akhir perhitungan memerlukan akar, lalu tunda pembulatan sampai langkah terakhir, "
        "kemudian bandingkan dengan taksiran, misalnya 25 memberi jari-jari 5.",
        "Contoh: bola x² + y² + z² = 25 berjari-jari 5, bukan 25, dan jarak √29 ditulis 5,39 bukan 5. Latihan: tentukan "
        "jari-jari bola x² + y² + z² = 49 dan taksiran √49.",
        "Pembahasan tidak membahas aturan angka penting secara rinci; pembulatan sekadar ditunda sampai akhir.",
        "Subbab ini memakai jarak Bab 3 dan bola Bab 2.",
        "Menuliskan konstanta ruas kanan sebagai jari-jari karena lupa menarik akar.",
        S_02,
    ),
    s(
        "Kekeliruan membaca peubah yang hilang",
        "Pembaca mampu menemukan kekeliruan pembacaan peubah yang hilang, lalu memperbaikinya dengan menyebut arah "
        "permukaannya.",
        [
            "Peubah yang hilang dianggap bernilai nol",
            "Silinder yang disalahartikan sebagai kurva",
            "Contoh x² + z² = 9",
        ],
        "Peubah yang tidak muncul pada persamaan berarti permukaannya memanjang searah sumbu peubah itu, bukan berarti "
        "peubahnya bernilai nol. Kekeliruan ini membuat silinder tampak sebagai kurva bidang.",
        "Pertama tandai peubah yang hilang, lalu sebutkan arah panjangnya, kemudian periksa satu titik dengan koordinat "
        "peubah itu berbeda, misalnya (0, 5, 3) tetap pada x² + z² = 9.",
        "Contoh: x² + z² = 9 adalah silinder searah sumbu y yang memuat (0, 5, 3), bukan lingkaran pada bidang xz. "
        "Latihan: sebutkan arah panjang permukaan y² + z² = 4.",
        "Pembahasan tidak membahas permukaan yang memanjang searah garis miring; seluruh silinder di sini sejajar sumbu "
        "koordinat.",
        "Subbab ini memakai silinder Bab 7 dan klasifikasi Bab 10.",
        "Menggambar silinder sebagai kurva datar karena peubah yang hilang dianggap nol.",
        S_03,
    ),
    s(
        "Kekeliruan menulis persamaan bidang",
        "Pembaca mampu menemukan kekeliruan penulisan persamaan bidang, lalu memperbaikinya dengan memeriksa tiga titik.",
        [
            "Tanda koefisien yang tertukar",
            "Konstanta ruas kanan yang tidak sesuai titik",
            "Contoh bidang melalui (1, 0, 0), (0, 2, 0), dan (0, 0, 3)",
        ],
        "Kekeliruan penulisan bidang paling mudah ditemukan dengan memasukkan tiga titik yang diketahui terletak pada "
        "bidang itu. Bila salah satu titik tidak memenuhi, koefisien atau konstantanya keliru.",
        "Pertama masukkan ketiga titik ke persamaan yang ditulis, lalu periksa hasilnya, kemudian perbaiki koefisien "
        "yang tidak sesuai, misalnya 6x + 3y + 2z = 6 memberi 6 pada ketiga titik.",
        "Contoh: bidang melalui (1, 0, 0), (0, 2, 0), dan (0, 0, 3) adalah 6x + 3y + 2z = 6, bukan 6x + 3y + 2z = 1. "
        "Latihan: periksa bidang x + y + z = 4 pada titik (2, 1, 1).",
        "Pembahasan tidak membahas bidang yang ditulis dalam bentuk parameter; seluruh bidang ditulis dalam bentuk "
        "ax + by + cz = d.",
        "Subbab ini memakai bidang Bab 13 dan jarak titik ke bidang Bab 14.",
        "Menulis konstanta ruas kanan dari satu titik saja tanpa memeriksa dua titik lainnya.",
        S_04,
    ),
    s(
        "Kekeliruan membaca gambar dan menyimpulkan",
        "Pembaca mampu menemukan kekeliruan pembacaan gambar, lalu menyimpulkan dengan memeriksa persamaan.",
        [
            "Gambar sebagai petunjuk, bukan bukti",
            "Kesimpulan yang melampaui data gambar",
            "Contoh dua permukaan yang tampak sama pada satu potongan",
        ],
        "Gambar hanya memberi petunjuk bentuk dan tidak dapat menjadi bukti tunggal. Kesimpulan tentang jenis permukaan "
        "harus diperiksa dengan persamaan atau penampang pada arah lain.",
        "Pertama tulis kesimpulan yang diambil dari gambar, lalu periksa dengan persamaannya, kemudian periksa satu "
        "penampang lain, misalnya z = x² + y² dan z = x² + 4y² tampak sama pada potongan y = 0.",
        "Contoh: z = x² + y² dan z = x² + 4y² tampak sama pada potongan y = 0 tetapi berbeda pada potongan x = 0. "
        "Latihan: sebutkan penampang yang membedakan x² + y² = 9 dari x² + 4y² = 9.",
        "Pembahasan tidak membahas keterbatasan proyeksi gambar tiga dimensi secara teknis; pembacaan selalu dibantu "
        "persamaan.",
        "Subbab ini memakai Subbab A sampai D dan penampang potong Bab 6.",
        "Menyimpulkan dua permukaan sama hanya karena gambarnya mirip pada satu sudut pandang.",
        S_05,
    ),
    s(
        "Daftar periksa sebelum jawaban dikumpulkan",
        "Pembaca mampu menjalankan daftar periksa akhir, lalu memutuskan apakah jawaban sudah layak dikumpulkan.",
        [
            "Pemeriksaan tanda, satuan, dan bentuk jawaban",
            "Pemeriksaan dengan satu titik uji",
            "Contoh daftar periksa lima butir",
        ],
        "Sebelum jawaban dikumpulkan, lima hal diperiksa: tanda, urutan koordinat, bentuk akar atau pecahan, satuan, "
        "dan satu titik uji. Daftar periksa itu menangkap sebagian besar kekeliruan pada bab ini.",
        "Pertama periksa tanda, lalu urutan koordinat, kemudian bentuk jawaban, satuan, dan terakhir satu titik uji, "
        "misalnya jarak 1 pada bidang 2x + 2y + z = 6 diperiksa dengan titik (3, 0, 0).",
        "Contoh: jawaban jarak 1 ke bidang 2x + 2y + z = 6 lolos daftar periksa karena tandanya positif, bentuknya "
        "sederhana, dan titik ujinya sesuai. Latihan: jalankan daftar periksa pada hasil jarak 3 ke bidang x + 2y + 2z = 9.",
        "Pembahasan tidak membahas penilaian jawaban secara formal; daftar periksa dipakai sendiri oleh pembaca.",
        "Subbab ini memakai seluruh bab dan menutup rangkaian kesalahan umum.",
        "Melampaui daftar periksa karena jawaban sudah tampak wajar, sehingga kekeliruan tanda tetap lolos.",
        S_06,
    ),
)

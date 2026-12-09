# -*- coding: utf-8 -*-
"""bab19_c14.py — Bab 14 Buku 19: Memotong Wilayah: Menggabungkan Beberapa Integral."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.2 dan §15.7 pemecahan wilayah."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §5.2 wilayah gabungan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes I.1*, bagian wilayah yang dipecah."

BAB = bab(
    "Memotong Wilayah: Menggabungkan Beberapa Integral",
    "Bab ini memecah wilayah kompleks menjadi beberapa bagian yang masing-masing mudah dibatasi.",
    "Tanpa penggantian peubah sebagai alat pemecah; pemecahan hanya memakai batas fungsi dan garis bantu.",
    s(
        "Kapan wilayah perlu dipecah",
        "Pembaca mampu menentukan kapan wilayah perlu dipecah, lalu menyebutkan tandanya pada batas integral.",
        [
            "Batas atas yang berganti fungsi",
            "Batas yang tidak dapat ditulis satu pasang",
            "Contoh wilayah antara y = x² dan y = 2 − x",
        ],
        "Wilayah perlu dipecah bila batas atasnya berganti fungsi atau bila satu pasang batas tidak dapat mewakilinya. "
        "Tandanya adalah munculnya dua persamaan berbeda pada sisi yang sama.",
        "Pertama periksa sisi-sisi wilayahnya, lalu cari titik pergantiannya, kemudian pecah wilayahnya, misalnya wilayah "
        "antara y = x² dan y = 2 − x.",
        "Contoh: wilayah yang dibatasi y = x², y = 2 − x, dan sumbu x dipecah pada titik potong x = 1 dan x = −2. Latihan: "
        "tentukan titik potong y = x² dan y = 4.",
        "Pembahasan tidak membahas wilayah yang memerlukan lebih dari tiga bagian; pemecahan diulang pada titik berikutnya.",
        "Subbab ini memakai wilayah tipe I Bab 4 dan titik potong Buku 01 Bab 9.",
        "Menuliskan satu integral untuk batas yang berganti, sehingga satu bagian wilayahnya terlewat.",
        S1,
    ),
    s(
        "Memecah menurut garis bantu",
        "Pembaca mampu memecah wilayah menurut garis bantu, lalu menjumlahkan hasil tiap bagian.",
        [
            "Garis bantu vertikal atau horizontal",
            "Penjumlahan integral pada bagian kiri dan kanan",
            "Contoh wilayah berbentuk huruf L",
        ],
        "Garis bantu dipilih agar setiap bagian menjadi wilayah tipe I atau tipe II. Integral total adalah jumlah integral "
        "pada semua bagian.",
        "Pertama gambar garis bantunya, lalu tuliskan batas tiap bagian, kemudian jumlahkan integralnya, misalnya wilayah "
        "berbentuk huruf L.",
        "Contoh: wilayah huruf L dengan sisi 2 dan potongan 1 × 1 dipecah menjadi dua persegi panjang berluas 3. Latihan: "
        "hitung luas huruf L dengan sisi 3 dan potongan 1 × 1.",
        "Pembahasan tidak membahas pemilihan garis bantu yang paling hemat; garis bantu diberikan pada contoh.",
        "Subbab ini memakai Subbab A dan penjumlahan wilayah Bab 6.",
        "Memilih garis bantu yang membuat salah satu bagian tetap rumit, sehingga pemecahannya tidak selesai.",
        S2,
    ),
    s(
        "Wilayah dengan lubang",
        "Pembaca mampu menangani wilayah berlubang, lalu menuliskan integralnya sebagai selisih.",
        [
            "Lubang di tengah wilayah",
            "Selisih integral wilayah luar dan lubang",
            "Contoh persegi berlubang lingkaran",
        ],
        "Wilayah berlubang ditulis sebagai selisih integral wilayah luarnya dan integral lubangnya. Cara itu menghindari "
        "penulisan batas yang berbelit.",
        "Pertama hitung integral wilayah luarnya, lalu hitung integral lubangnya, kemudian kurangkan, misalnya persegi "
        "2 × 2 berlubang cakram satuan.",
        "Contoh: persegi 2 × 2 berlubang cakram berjari-jari 1 memiliki luas 4 − π. Latihan: hitung luas persegi 4 × 4 "
        "berlubang cakram berjari-jari 1.",
        "Pembahasan tidak membahas lubang yang menyentuh tepi wilayah; bentuk itu dipecah menjadi dua bagian.",
        "Subbab ini memakai Subbab A dan wilayah berlubang Bab 4.",
        "Menjumlahkan integral lubang, sehingga luasnya bertambah padahal seharusnya berkurang.",
        S3,
    ),
    s(
        "Menjumlahkan bagian yang bersebelahan",
        "Pembaca mampu menjumlahkan bagian bersebelahan, lalu memastikan tidak ada bagian yang terhitung dua kali.",
        [
            "Batas bersama antara dua bagian",
            "Pemeriksaan tumpang tindih",
            "Contoh dua persegi yang berbagi sisi",
        ],
        "Dua bagian yang bersebelahan hanya berbagi batas, sehingga integralnya dapat dijumlahkan langsung. Bagian yang "
        "tumpang tindih harus dihindari karena luasnya akan terhitung dua kali.",
        "Pertama periksa batas bersamanya, lalu pastikan tidak ada tumpang tindih, kemudian jumlahkan, misalnya dua persegi "
        "yang berbagi sisi x = 1.",
        "Contoh: dua persegi satuan yang berbagi sisi x = 1 memiliki luas gabungan 2. Latihan: hitung luas gabungan dua "
        "persegi 2 × 2 yang berbagi sisi x = 2.",
        "Pembahasan tidak membahas bagian yang beririsan pada sebagian luas; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab B dan kelinearan Subbab A Bab 6.",
        "Menjumlahkan dua bagian yang beririsan, sehingga sebagian wilayahnya terhitung dua kali.",
        S1,
    ),
    s(
        "Memilih pemecahan yang paling hemat",
        "Pembaca mampu membandingkan dua cara pemecahan, lalu memilih yang paling sedikit bagiannya.",
        [
            "Pemecahan vertikal dan horizontal",
            "Perbandingan jumlah integral",
            "Contoh segitiga dengan sisi miring",
        ],
        "Pemecahan dipilih dengan membandingkan jumlah bagian yang diperlukan pada tiap arah. Cara dengan bagian paling "
        "sedikit biasanya lebih ringkas, tetapi bentuk batasnya juga harus diperiksa.",
        "Pertama coba pemecahan vertikal, lalu coba pemecahan horizontal, kemudian pilih yang lebih ringkas, misalnya "
        "segitiga dengan sisi miring.",
        "Contoh: segitiga dengan titik (0, 0), (2, 0), dan (0, 2) cukup satu integral horizontal tanpa pemecahan. Latihan: "
        "bandingkan kedua arah untuk segitiga (0, 0), (2, 0), dan (1, 2).",
        "Pembahasan tidak membandingkan panjang aljabarnya secara rinci; pilihan didasarkan pada jumlah bagian.",
        "Subbab ini memakai Subbab A sampai D dan peta keputusan Bab 20.",
        "Memilih pemecahan dengan bagian terbanyak karena terbiasa pada satu arah saja.",
        S2,
    ),
    s(
        "Pemeriksaan luas gabungan",
        "Pembaca mampu memeriksa luas gabungan, lalu mencocokkannya dengan jumlah luas bagiannya.",
        [
            "Pemeriksaan melalui jumlah luas bagian",
            "Pemeriksaan melalui luas bangun luar",
            "Contoh wilayah huruf L bersisi 2",
        ],
        "Luas gabungan diperiksa dengan menjumlahkan luas tiap bagian dan membandingkannya dengan luas bangun luarnya. Hasil "
        "yang melebihi luas bangun luar pasti salah.",
        "Pertama jumlahkan luas tiap bagian, lalu bandingkan dengan luas bangun luarnya, kemudian periksa selisihnya, misalnya "
        "huruf L bersisi 2.",
        "Contoh: huruf L bersisi 2 memiliki luas 3 dan tidak melebihi luas persegi luarnya 4. Latihan: periksa luas huruf L "
        "bersisi 3 yang dihitung 8.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan secara manual.",
        "Subbab ini memakai Subbab B dan pemeriksaan hasil Bab 7.",
        "Menerima luas gabungan yang melebihi luas bangun luarnya karena tiap bagian tampak benar.",
        S3,
    ),
    s(
        "Kasus batas: bagian yang berimpit pada satu garis",
        "Pembaca mampu menangani bagian yang berimpit pada satu garis, lalu memastikan tidak ada luas tambahan.",
        [
            "Dua bagian yang berbagi ruas garis",
            "Luas ruas garis yang nol",
            "Contoh dua segitiga yang berbagi sisi tegak",
        ],
        "Bagian yang hanya berimpit pada satu garis tidak menambah luas, karena luas ruas garis itu nol. Karena itu "
        "penjumlahannya tetap sah tanpa pengurangan.",
        "Pertama periksa bentuk irisan kedua bagian, lalu pastikan irisannya hanya ruas garis, kemudian jumlahkan, misalnya "
        "dua segitiga yang berbagi sisi tegak.",
        "Contoh: dua segitiga yang berbagi sisi tegak x = 1 memiliki luas gabungan sama dengan jumlah luas keduanya. Latihan: "
        "periksa irisan dua persegi yang berbagi titik sudut.",
        "Pembahasan tidak membahas irisan berupa kurva lengkung; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab D dan menutup rangkaian pemecahan wilayah.",
        "Mengurangkan luas irisan yang sebenarnya nol, sehingga luas gabungannya menjadi terlalu kecil.",
        S1,
    ),
)

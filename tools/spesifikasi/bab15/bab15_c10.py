# -*- coding: utf-8 -*-
"""bab15_c10.py — Bab 10 Buku 15: Klasifikasi Kuadrik melalui Pelengkapan Kuadrat."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 tabel kuadrik."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 bentuk baku kuadrik."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 elipsoid."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 klasifikasi berdasarkan penampang."
S_05 = "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), Bab 9 bentuk kuadrat dan penyelesaiannya."
S_06 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.6 kuadrik merosot."

BAB = bab(
    "Klasifikasi Kuadrik melalui Pelengkapan Kuadrat",
    "Bab ini menyusun urutan pemeriksaan tetap untuk mengenali jenis permukaan kuadrik dari persamaannya. Pembaca "
    "tidak menghafal daftar panjang, tetapi memeriksa satu ciri demi satu ciri dengan urutan yang selalu sama.",
    "Tanpa pembahasan kuadrik dengan suku hasil kali xy, xz, atau yz; bentuk seperti itu memerlukan rotasi sumbu yang "
    "dibangun pada Buku 22.",
    s(
        "Urutan pemeriksaan tetap permukaan kuadrik",
        "Pembaca mampu menjalankan urutan pemeriksaan tetap untuk mengenali jenis permukaan kuadrik dari persamaannya.",
        [
            "Pemeriksaan jumlah peubah yang muncul",
            "Pemeriksaan derajat tiap suku",
            "Pemeriksaan tanda dan ruas kanan",
        ],
        "Klasifikasi kuadrik memakai urutan pemeriksaan tetap: peubah yang muncul, derajat tiap suku, lalu tanda dan "
        "ruas kanan. Urutan tetap mencegah pemeriksaan yang terlewat.",
        "Pertama periksa peubah apa yang muncul, lalu derajat tiap sukunya, kemudian tanda dan ruas kanannya, misalnya "
        "tiga peubah berderajat dua dengan tanda sama mengarah ke elipsoid.",
        "Contoh: x² + y² + z² = 9 memunculkan tiga peubah berderajat dua sehingga diperiksa sebagai elipsoid, sedangkan "
        "x² + z² = 9 hanya dua peubah sehingga silinder. Latihan: jalankan urutan pemeriksaan pada z = x² + y².",
        "Pembahasan tidak membahas kuadrik dengan suku hasil kali antarpeubah; bentuk itu ditandai sebagai bahan "
        "Buku 22.",
        "Subbab ini merangkum silinder Bab 7 sampai hiperboloid Bab 9.",
        "Memeriksa tanda lebih dahulu sebelum memeriksa peubah yang muncul, sehingga silinder salah digolongkan.",
        S_01,
    ),
    s(
        "Bentuk baku dan penyetaraan koefisien",
        "Pembaca mampu menuliskan persamaan kuadrik dalam bentuk baku dengan menyetarakan koefisien, lalu menyebutkan "
        "jenis permukaannya.",
        [
            "Pembagian agar ruas kanan bernilai satu",
            "Penyetaraan koefisien pada elipsoid",
            "Contoh 4x² + 9y² + z² = 36",
        ],
        "Bentuk baku kuadrik dicapai dengan membagi seluruh persamaan sehingga ruas kanan bernilai satu. Koefisien yang "
        "tersisa memberi panjang setengah sumbu pada tiap arah.",
        "Pertama bagi dengan konstanta ruas kanan, lalu tulis koefisiennya sebagai kebalikan kuadrat setengah sumbu, "
        "kemudian simpulkan jenisnya, misalnya 4x² + 9y² + z² = 36 menjadi x²/9 + y²/4 + z²/36 = 1.",
        "Contoh: 4x² + 9y² + z² = 36 berbentuk baku x²/9 + y²/4 + z²/36 = 1 dengan setengah sumbu 3, 2, dan 6. "
        "Latihan: tulis bentuk baku x² + 4y² + 9z² = 36.",
        "Pembahasan tidak membahas bentuk baku dengan ruas kanan selain satu; bentuk itu dinormalkan lebih dahulu.",
        "Subbab ini memakai Subbab A dan pelengkapan kuadrat Bab 2.",
        "Membagi hanya satu ruas sehingga persamaannya tidak lagi setara.",
        S_02,
    ),
    s(
        "Elipsoid dan panjang setengah sumbunya",
        "Pembaca mampu menentukan panjang setengah sumbu elipsoid dari bentuk bakunya, lalu menyebutkan batas "
        "koordinatnya.",
        [
            "Setengah sumbu sebagai akar penyebut",
            "Batas koordinat |x| ≤ a, |y| ≤ b, |z| ≤ c",
            "Contoh x²/9 + y²/4 + z²/36 = 1",
        ],
        "Elipsoid memuat tiga kuadrat bertanda positif dengan ruas kanan satu. Panjang setengah sumbunya adalah akar "
        "penyebut masing-masing suku.",
        "Pertama tulis bentuk bakunya, lalu tarik akar tiap penyebut, kemudian tentukan batas koordinatnya, misalnya "
        "penyebut 9, 4, dan 36 memberi setengah sumbu 3, 2, dan 6.",
        "Contoh: x²/9 + y²/4 + z²/36 = 1 memiliki setengah sumbu 3, 2, dan 6 sehingga seluruh titiknya memenuhi "
        "|x| ≤ 3, |y| ≤ 2, dan |z| ≤ 6. Latihan: tentukan setengah sumbu x²/16 + y²/9 + z² = 1.",
        "Pembahasan tidak membahas luas permukaan elipsoid; luas itu tidak memiliki rumus elementer dan tidak dihitung "
        "di sini.",
        "Subbab ini memakai Subbab B dan bola Bab 2 sebagai kasus khusus.",
        "Memakai penyebut sebagai panjang setengah sumbu tanpa menarik akarnya.",
        S_03,
    ),
    s(
        "Klasifikasi dari penampang: satu langkah pemeriksa",
        "Pembaca mampu memeriksa hasil klasifikasi dengan satu penampang potong, lalu memperbaiki klasifikasi yang "
        "keliru.",
        [
            "Satu potongan mendatar sebagai pemeriksa",
            "Ciri pembeda elipsoid, paraboloid, dan hiperboloid",
            "Contoh x² + y² + z² = 9 dan x² + y² − z² = 9",
        ],
        "Satu penampang mendatar cukup untuk memeriksa hasil klasifikasi. Elipsoid memberi penampang terbatas, "
        "paraboloid memberi penampang yang membesar terus, dan hiperboloid satu lembar memberi penampang terkecil di "
        "suatu ketinggian.",
        "Pertama potong pada satu ketinggian sederhana, lalu periksa apakah penampangnya terbatas, kemudian cocokkan "
        "dengan klasifikasi awal, misalnya x² + y² + z² = 9 terbatas sehingga elipsoid.",
        "Contoh: x² + y² + z² = 9 memberi penampang lingkaran pada z = 0, 1, dan 2, sedangkan x² + y² − z² = 9 memberi "
        "penampang yang membesar setelah z = 0. Latihan: periksa klasifikasi 9x² + 4y² = 36 dengan satu potongan.",
        "Pembahasan tidak memakai lebih dari satu potongan sebagai pemeriksa; satu potongan dipilih yang paling "
        "membedakan.",
        "Subbab ini memakai Subbab A sampai C dan penampang potong Bab 6.",
        "Memilih potongan pada ketinggian nol saja, padahal pada ketinggian itu beberapa jenis permukaan tampak sama.",
        S_04,
    ),
    s(
        "Menyusun persamaan dari ciri yang diberikan",
        "Pembaca mampu menyusun persamaan kuadrik dari ciri yang diberikan, lalu memeriksanya dengan titik yang "
        "diketahui terletak pada permukaan.",
        [
            "Penyusunan persamaan dari jenis dan setengah sumbu",
            "Pemeriksaan dengan satu titik pada permukaan",
            "Contoh elipsoid setengah sumbu 2, 3, dan 1",
        ],
        "Persamaan kuadrik dapat disusun dari jenis permukaan dan panjang setengah sumbunya. Pemeriksaannya dilakukan "
        "dengan memasukkan satu titik yang diketahui terletak pada permukaan itu.",
        "Pertama tulis bentuk baku jenis yang diminta, lalu masukkan setengah sumbunya, kemudian periksa satu titik, "
        "misalnya setengah sumbu 2, 3, dan 1 memberi x²/4 + y²/9 + z² = 1.",
        "Contoh: elipsoid dengan setengah sumbu 2, 3, dan 1 adalah x²/4 + y²/9 + z² = 1 dan memuat titik (0, 3, 0). "
        "Latihan: susun persamaan elipsoid dengan setengah sumbu 1, 2, dan 2.",
        "Pembahasan tidak membahas permukaan yang diputar; elipsoid dengan dua setengah sumbu sama hanya disebut "
        "sebagai kasus khusus.",
        "Subbab ini memakai Subbab C dan pemeriksaan titik pada bola Bab 2.",
        "Menuliskan setengah sumbu langsung sebagai penyebut, padahal penyebutnya kuadrat setengah sumbu itu.",
        S_05,
    ),
    s(
        "Kasus batas: kuadrik merosot dan himpunan kosong",
        "Pembaca mampu mengenali kuadrik merosot yang menyusut menjadi titik, garis, atau himpunan kosong, lalu "
        "menjelaskan sebabnya.",
        [
            "Ruas kanan nol pada elipsoid",
            "Pasangan bidang sejajar sebagai kuadrik merosot",
            "Contoh x² + y² + z² = 0 dan x² = 4",
        ],
        "Sebagian persamaan kuadrik tidak menghasilkan permukaan melengkung, tetapi titik, garis, atau pasangan bidang. "
        "Bentuk seperti itu disebut kuadrik merosot dan tetap dikenali dari urutan pemeriksaan yang sama.",
        "Pertama jalankan urutan pemeriksaan, lalu periksa ruas kanannya, kemudian simpulkan bentuk merosotnya, "
        "misalnya x² + y² + z² = 0 memberi satu titik dan x² = 4 memberi dua bidang sejajar.",
        "Contoh: x² + y² + z² = 0 hanya dipenuhi titik asal, sedangkan x² = 4 memberi dua bidang x = 2 dan x = −2. "
        "Latihan: sebutkan bentuk merosot x² + y² = 0.",
        "Pembahasan tidak membahas kuadrik pada ruang berdimensi lebih tinggi; seluruh pemeriksaan dibatasi pada R³.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian klasifikasi.",
        "Melaporkan kuadrik merosot sebagai kekeliruan penulisan soal, padahal bentuknya sah dan perlu dikenali.",
        S_06,
    ),
)

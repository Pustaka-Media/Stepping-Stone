# -*- coding: utf-8 -*-
"""bab15_c02.py — Bab 2 Buku 15: Persamaan Permukaan. Pelengkapan Kuadrat dan Bola."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Persamaan Permukaan: Pelengkapan Kuadrat dan Bola",
    "Bab ini menyusun persamaan bola melalui pelengkapan kuadrat serta membaca jari-jari dan pusatnya dari bentuk "
    "akhir. Bentuk umum yang tampak rumit diubah menjadi bentuk baku yang pusatnya langsung terbaca.",
    "Tanpa pembahasan permukaan berderajat lebih dari dua; kuadrik berderajat tiga dan permukaan parametrik tidak "
    "termasuk cakupan bab ini.",
    s(
        "Bentuk umum persamaan bola dan ciri kuadratnya",
        "Pembaca mampu mengenali persamaan yang berbentuk bola dari kesamaan koefisien kuadrat ketiga peubah, lalu "
        "menyiapkan pelengkapan kuadratnya.",
        [
            "Ciri koefisien x², y², dan z² yang sama",
            "Ketiadaan suku hasil kali xy, xz, dan yz",
            "Contoh x² + y² + z² − 2x + 4y − 6z − 2 = 0",
        ],
        "Persamaan bola selalu memuat kuadrat ketiga peubah dengan koefisien sama dan tanpa suku hasil kali. Ciri itu "
        "dipakai memisahkan persamaan bola dari kuadrik lain sebelum pelengkapan kuadrat dikerjakan.",
        "Pertama periksa koefisien ketiga suku kuadrat, lalu pastikan tidak ada suku hasil kali, kemudian kumpulkan "
        "suku menurut peubahnya, misalnya x² − 2x dan y² + 4y disiapkan terpisah.",
        "Contoh: x² + y² + z² − 2x + 4y − 6z − 2 = 0 memenuhi ciri bola, sedangkan x² + 2y² + z² = 4 bukan bola "
        "karena koefisien y² berbeda. Latihan: tentukan mana yang persamaan bola antara x² + y² + z² = 9 dan "
        "x² − y² + z² = 9.",
        "Pembahasan tidak membahas bola dalam ruang berdimensi lebih tinggi maupun bola dengan jari-jari nol; "
        "keduanya hanya disebut sebagai kasus tepi.",
        "Subbab ini memakai persamaan bola Bab 1 Subbab E dan menjadi langkah pertama pelengkapan kuadrat.",
        "Menganggap setiap persamaan yang memuat tiga suku kuadrat sebagai bola tanpa memeriksa koefisiennya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 bentuk umum bola.",
    ),
    s(
        "Melengkapkan kuadrat pada tiga peubah",
        "Pembaca mampu melengkapkan kuadrat pada ketiga peubah sekaligus, lalu menuliskan hasilnya dalam bentuk baku.",
        [
            "Penambahan dan pengurangan kuadrat setengah koefisien linear",
            "Penyesuaian ruas kanan setiap kali kuadrat ditambahkan",
            "Contoh x² + y² + z² − 2x + 4y − 6z − 2 = 0 menjadi bentuk baku",
        ],
        "Pelengkapan kuadrat mengubah bentuk x² + bx menjadi (x + b/2)² − b²/4. Setiap penambahan pada ruas kiri "
        "harus diimbangi pada ruas kanan agar persamaannya tetap setara.",
        "Pertama ambil setengah koefisien linear tiap peubah, lalu kuadratkan dan tambahkan pada kedua ruas, kemudian "
        "tulis bentuk kuadratnya, misalnya x² − 2x menjadi (x − 1)² − 1.",
        "Contoh: x² + y² + z² − 2x + 4y − 6z − 2 = 0 menjadi (x − 1)² + (y + 2)² + (z − 3)² = 16. Latihan: "
        "lengkapi kuadrat x² + y² + z² + 6x − 2y = 6.",
        "Pembahasan tidak memakai cara matriks; pelengkapan kuadrat dikerjakan per peubah sehingga dapat diperiksa "
        "satu per satu.",
        "Subbab ini memakai Subbab A dan pelengkapan kuadrat bidang Buku 01 Bab 9.",
        "Menambahkan kuadrat pada ruas kiri tanpa menambahkannya pada ruas kanan, sehingga jari-jarinya keliru.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 pelengkapan kuadrat tiga peubah.",
    ),
    s(
        "Membaca pusat dan jari-jari dari bentuk baku",
        "Pembaca mampu membaca pusat dan jari-jari bola dari bentuk baku, lalu memeriksa hasilnya pada satu titik "
        "yang diketahui terletak pada bola.",
        [
            "Pembacaan pusat dari tanda di dalam kurung",
            "Jari-jari sebagai akar ruas kanan",
            "Contoh pemeriksaan titik (5, 0, 3) pada bola berpusat (1, 0, 3)",
        ],
        "Bentuk baku (x − a)² + (y − b)² + (z − c)² = r² memberi pusat (a, b, c) dan jari-jari r. Tanda di dalam "
        "kurung berlawanan dengan tanda pusatnya.",
        "Pertama baca bilangan di dalam tiap kurung, lalu balik tandanya untuk memperoleh pusat, kemudian tarik akar "
        "ruas kanan untuk memperoleh jari-jari, misalnya (x − 1)² + (y + 2)² + (z − 3)² = 16 memberi pusat "
        "(1, −2, 3) dan r = 4.",
        "Contoh: bola (x − 1)² + y² + (z − 3)² = 16 berpusat (1, 0, 3) berjari-jari 4 dan memuat titik (5, 0, 3). "
        "Latihan: tentukan pusat dan jari-jari (x + 2)² + (y − 1)² + z² = 25.",
        "Pembahasan tidak membahas bola yang ruas kanannya negatif; bentuk itu tidak berpenyelesaian dan hanya "
        "disebut sebagai kasus mustahil.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksa seluruh hasil pelengkapan kuadrat.",
        "Menulis pusat dengan tanda yang sama seperti di dalam kurung, sehingga tandanya terbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 pusat dan jari-jari "
        "bola.",
    ),
    s(
        "Permukaan bola sebagai tempat kedudukan berjarak sama",
        "Pembaca mampu menafsirkan persamaan bola sebagai himpunan titik berjarak sama, lalu memakainya menyusun "
        "persamaan dari uraian verbal.",
        [
            "Tafsir jarak sebagai dasar persamaan",
            "Penyusunan persamaan dari uraian jarak yang diberikan",
            "Contoh titik yang berjarak 5 dari (2, 1, 0)",
        ],
        "Persamaan bola adalah pernyataan bahwa jarak setiap titik pada permukaan ke pusat sama dengan jari-jarinya. "
        "Karena itu persamaan bola dapat disusun langsung dari uraian jarak tanpa menghafal bentuk baku.",
        "Pertama tulis jarak titik umum (x, y, z) ke pusat, lalu samakan dengan jari-jari, kemudian kuadratkan kedua "
        "ruas, misalnya jarak 5 dari (2, 1, 0) memberi (x − 2)² + (y − 1)² + z² = 25.",
        "Contoh: himpunan titik berjarak 5 dari (2, 1, 0) adalah bola (x − 2)² + (y − 1)² + z² = 25 dan memuat titik "
        "(5, 5, 0). Latihan: susun persamaan himpunan titik berjarak 3 dari (−1, 2, 4).",
        "Pembahasan tidak membahas tempat kedudukan dengan perbandingan jarak dua pusat berbeda; bentuk itu "
        "memerlukan bidang bagi yang baru muncul di Bab 13.",
        "Subbab ini memakai Subbab C dan rumus jarak Bab 1 Subbab C.",
        "Mengkuadratkan hanya salah satu ruas, sehingga persamaannya tidak lagi menyatakan jarak yang sama.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 bola sebagai tempat kedudukan.",
    ),
    s(
        "Ruas dalam dan luar bola sebagai pertidaksamaan",
        "Pembaca mampu menentukan letak sebuah titik di dalam, pada, atau di luar bola, lalu menuliskan "
        "pertidaksamaannya.",
        [
            "Perbandingan jarak terhadap jari-jari",
            "Penulisan daerah dalam bola sebagai pertidaksamaan",
            "Contoh titik (3, 0, 0) terhadap bola berpusat (1, 0, 0) berjari-jari 3",
        ],
        "Titik berada di dalam bola bila jaraknya ke pusat lebih kecil daripada jari-jari, pada bola bila sama, dan di "
        "luar bila lebih besar. Ketiga keadaan itu ditulis sebagai satu pertidaksamaan tiga arah.",
        "Pertama hitung jarak titik ke pusat, lalu bandingkan dengan jari-jari, kemudian tulis kesimpulannya, "
        "misalnya jarak 2 pada bola berjari-jari 3 berarti titik di dalam bola.",
        "Contoh: titik (3, 0, 0) berjarak 2 dari pusat (1, 0, 0) sehingga berada di dalam bola berjari-jari 3, "
        "sedangkan (5, 0, 0) berjarak 4 sehingga di luarnya. Latihan: tentukan letak (2, 2, 2) terhadap bola "
        "berpusat (0, 0, 0) berjari-jari 3.",
        "Pembahasan tidak membahas volume maupun luas permukaan bola; keduanya memerlukan integral lipat pada Buku 19 "
        "dan tidak dipakai di sini.",
        "Subbab ini memakai Subbab C dan pertidaksamaan Buku 01 Bab 2.",
        "Membandingkan kuadrat jarak dengan jari-jari, bukan dengan kuadrat jari-jari, sehingga batasnya bergeser.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §12.1 daerah di dalam "
        "bola.",
    ),
    s(
        "Kasus batas: ruas kanan nol dan ruas kanan negatif",
        "Pembaca mampu menangani hasil pelengkapan kuadrat yang ruas kanannya nol atau negatif, lalu menyatakan arti "
        "geometrinya.",
        [
            "Ruas kanan nol yang berarti satu titik saja",
            "Ruas kanan negatif yang berarti himpunan kosong",
            "Contoh (x − 1)² + y² + z² = 0 dan (x − 1)² + y² + z² = −4",
        ],
        "Ruas kanan nol hanya dipenuhi bila ketiga kuadratnya nol, sehingga himpunan penyelesaiannya satu titik. "
        "Ruas kanan negatif tidak mungkin dipenuhi karena jumlah kuadrat selalu tak negatif.",
        "Pertama periksa tanda ruas kanan, lalu simpulkan jenis himpunannya, kemudian tuliskan hasilnya, misalnya "
        "ruas kanan 0 memberi titik (1, 0, 0) dan ruas kanan −4 memberi himpunan kosong.",
        "Contoh: (x − 1)² + y² + z² = 0 hanya dipenuhi titik (1, 0, 0), sedangkan (x − 1)² + y² + z² = −4 tidak "
        "mempunyai titik penyelesaian. Latihan: tentukan himpunan penyelesaian (x + 2)² + y² + (z − 1)² = 0.",
        "Pembahasan tidak membahas bola berjari-jari imaginer; bentuk itu hanya ditandai sebagai himpunan kosong "
        "pada bilangan real.",
        "Subbab ini memakai Subbab C dan menutup seluruh rangkaian bola.",
        "Menarik akar ruas kanan negatif lalu menuliskan jari-jari sebagai bilangan negatif, padahal jari-jari "
        "selalu tak negatif.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 kasus tepi persamaan bola.",
    ),
)

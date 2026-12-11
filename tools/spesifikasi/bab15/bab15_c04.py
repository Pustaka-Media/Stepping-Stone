# -*- coding: utf-8 -*-
"""bab15_c04.py — Bab 4 Buku 15: Domain Fungsi Dua Peubah dan Tanda Ruas."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Domain Fungsi Dua Peubah dan Tanda Ruas",
    "Bab ini menentukan himpunan domain fungsi dua peubah dan membaca tanda hasil pada tiap bagian ruang. Domain "
    "dibaca dari syarat yang melekat pada bentuk fungsinya, dan hasilnya digambar sebagai daerah pada bidang xy.",
    "Tanpa pembahasan limit dua peubah yang memerlukan pendekatan dari segala arah; limit dan kekontinuan fungsi dua "
    "peubah dibuka pada Buku 16 Bab 1.",
    s(
        "Domain fungsi dua peubah dari syarat bentuknya",
        "Pembaca mampu menentukan domain fungsi dua peubah dengan membaca syarat pada setiap bentuk yang muncul.",
        [
            "Syarat penyebut tidak nol",
            "Syarat di dalam akar tak negatif",
            "Contoh f(x, y) = √(9 − x² − y²)",
        ],
        "Domain fungsi dua peubah adalah himpunan pasangan (x, y) yang membuat rumusnya terdefinisi. Syaratnya "
        "dibaca dari penyebut yang tidak boleh nol dan bentuk di dalam akar yang tidak boleh negatif.",
        "Pertama tandai setiap bentuk yang membatasi, lalu tuliskan syaratnya, kemudian gabungkan syarat itu dengan "
        "irisan, misalnya √(9 − x² − y²) mensyaratkan x² + y² ≤ 9.",
        "Contoh: f(x, y) = √(9 − x² − y²) berdomain cakram x² + y² ≤ 9, sedangkan f(x, y) = 1/(x − y) berdomain "
        "seluruh bidang kecuali garis y = x. Latihan: tentukan domain f(x, y) = √(x + y).",
        "Pembahasan tidak membahas domain fungsi tiga peubah yang memerlukan gambar ruang; bentuk itu dibahas pada "
        "Bab 12 dengan alat yang berbeda.",
        "Subbab ini memakai domain fungsi satu peubah Buku 01 Bab 11 dan menjadi dasar seluruh bab.",
        "Mengabaikan syarat penyebut sehingga domainnya ditulis sebagai seluruh bidang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 domain fungsi dua "
        "peubah.",
    ),
    s(
        "Menggambar domain sebagai daerah bidang",
        "Pembaca mampu menggambar domain fungsi dua peubah sebagai daerah pada bidang xy, lalu menandai batas yang "
        "termasuk dan tidak termasuk.",
        [
            "Batas domain sebagai kurva pada bidang",
            "Garis penuh untuk batas yang termasuk dan garis putus untuk yang tidak",
            "Contoh domain 4 ≤ x² + y² ≤ 16",
        ],
        "Domain fungsi dua peubah digambar sebagai daerah pada bidang xy. Batas yang termasuk digambar dengan garis "
        "penuh, sedangkan batas yang tidak termasuk digambar dengan garis putus.",
        "Pertama gambar batas tiap syarat, lalu tentukan sisi yang memenuhi, kemudian arsir daerah irisannya, misalnya "
        "4 ≤ x² + y² ≤ 16 menghasilkan cincin antara dua lingkaran.",
        "Contoh: domain 4 ≤ x² + y² ≤ 16 adalah cincin dengan batas dalam penuh dan batas luar penuh, sedangkan "
        "x² + y² < 9 adalah cakram tanpa batasnya. Latihan: gambar domain 1 < x² + y² ≤ 4.",
        "Pembahasan tidak memakai perangkat lunak penggambar; seluruh sketsa dibuat dari batas yang dikenal, yaitu "
        "lingkaran, garis, dan parabola.",
        "Subbab ini memakai Subbab A dan pertidaksamaan Buku 01 Bab 3.",
        "Mengarsir sisi yang salah karena tidak menguji satu titik contoh di dalam daerah.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 gambar domain bidang.",
    ),
    s(
        "Garis dan kurva level sebagai peta nilai",
        "Pembaca mampu menggambar beberapa kurva level sebuah fungsi, lalu membaca arah kenaikan nilainya dari peta "
        "kurva itu.",
        [
            "Kurva level f(x, y) = k sebagai himpunan titik bernilai sama",
            "Jarak antar-kurva level sebagai penanda laju perubahan",
            "Contoh kurva level f(x, y) = x² + y²",
        ],
        "Kurva level adalah himpunan titik tempat fungsi bernilai tetap. Kurva level yang rapat menandakan perubahan "
        "nilai yang cepat, sedangkan kurva yang renggang menandakan perubahan yang lambat.",
        "Pertama tetapkan nilai k, lalu selesaikan f(x, y) = k sebagai persamaan bidang, kemudian gambar beberapa k "
        "berurutan dan bandingkan kerapatannya, misalnya x² + y² = k menghasilkan lingkaran berjari-jari √k.",
        "Contoh: f(x, y) = x² + y² memiliki kurva level lingkaran berjari-jari 1, 2, dan 3 untuk k = 1, 4, dan 9. "
        "Latihan: gambar tiga kurva level f(x, y) = x + y.",
        "Pembahasan tidak membahas gradien sebagai vektor tegak lurus kurva level; hubungan itu baru dibangun pada "
        "Buku 17.",
        "Subbab ini memakai Subbab A dan B serta menyiapkan Bab 17.",
        "Menganggap kurva level sebagai grafik fungsi, sehingga gambar bidang disalahartikan sebagai permukaan ruang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 kurva level.",
    ),
    s(
        "Tanda fungsi pada tiap bagian domain",
        "Pembaca mampu menentukan tanda fungsi dua peubah pada tiap bagian domainnya, lalu menyusun peta tanda "
        "sederhana.",
        [
            "Titik uji pada tiap bagian domain",
            "Perubahan tanda pada garis atau kurva batas",
            "Contoh f(x, y) = x² − y yang berganti tanda pada parabola",
        ],
        "Tanda fungsi dua peubah dibaca dengan menguji satu titik pada setiap bagian domain. Batas tempat tanda "
        "berganti adalah kurva nol fungsi itu, yaitu himpunan titik dengan nilai nol.",
        "Pertama cari kurva nolnya, lalu tentukan bagian domain yang terpisah oleh kurva itu, kemudian uji satu titik "
        "pada setiap bagian, misalnya x² − y bernilai negatif di bawah parabola.",
        "Contoh: f(x, y) = x² − y bernilai nol pada y = x², negatif di atas parabola itu, dan positif di bawahnya. "
        "Latihan: tentukan peta tanda f(x, y) = x − y².",
        "Pembahasan tidak membahas fungsi yang tandanya berganti tanpa kurva nol; bentuk itu hanya mungkin pada "
        "fungsi tak kontinu dan tidak termasuk cakupan.",
        "Subbab ini memakai Subbab A dan tabel tanda Buku 01 Bab 3.",
        "Menguji satu titik saja lalu menyimpulkan tanda seluruh domain, padahal kurva nolnya membagi domain menjadi "
        "beberapa bagian.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 peta tanda fungsi dua peubah.",
    ),
    s(
        "Domain gabungan fungsi dan operasinya",
        "Pembaca mampu menentukan domain hasil operasi dua fungsi dua peubah sebagai irisan domain keduanya, lalu "
        "menyebutkan bagian yang hilang.",
        [
            "Irisan domain pada penjumlahan dan perkalian",
            "Tambahan syarat penyebut pada hasil bagi",
            "Contoh f(x, y) = √x + √y",
        ],
        "Domain hasil operasi dua fungsi adalah irisan domain keduanya, dengan tambahan syarat penyebut tidak nol pada "
        "hasil bagi. Bagian domain yang hilang berasal dari fungsi yang paling membatasi.",
        "Pertama tulis domain tiap fungsi, lalu iriskan keduanya, kemudian tambahkan syarat hasil bagi bila perlu, "
        "misalnya √x + √y mensyaratkan x ≥ 0 sekaligus y ≥ 0.",
        "Contoh: f(x, y) = √x + √y berdomain x ≥ 0 dan y ≥ 0, sedangkan √x/y menambahkan syarat y ≠ 0. Latihan: "
        "tentukan domain √(4 − x²) + √(y − 1).",
        "Pembahasan tidak membahas komposisi fungsi dua peubah secara mendalam; komposisi menunggu aturan rantai pada "
        "Buku 16.",
        "Subbab ini memakai Subbab A dan operasi fungsi Buku 01 Bab 13.",
        "Mengambil gabungan domain sebagai ganti irisan, sehingga titik yang tidak terdefinisi pada salah satu fungsi "
        "ikut masuk.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.1 domain gabungan.",
    ),
    s(
        "Kasus batas: domain kosong dan domain satu titik",
        "Pembaca mampu mengenali domain yang kosong atau hanya berisi satu titik, lalu menjelaskan sebabnya dari "
        "syarat yang saling bertentangan.",
        [
            "Syarat yang tidak dapat dipenuhi bersama",
            "Contoh √(−x² − y²) dengan domain satu titik",
            "Contoh √(x² + y² − 9) dengan domain di luar cakram",
        ],
        "Sebagian syarat hanya dapat dipenuhi pada satu titik atau tidak sama sekali. Domain seperti itu tetap ditulis "
        "sebagai himpunan, walaupun gambarnya hanya satu titik atau kosong.",
        "Pertama kumpulkan semua syarat, lalu periksa apakah ada titik yang memenuhinya, kemudian tuliskan hasilnya, "
        "misalnya x² + y² ≤ 0 hanya dipenuhi titik asal.",
        "Contoh: √(−x² − y²) hanya terdefinisi di (0, 0), sedangkan √(x² + y² − 9) berdomain di luar cakram jari-jari "
        "3. Latihan: tentukan domain √(1 − x² − y²) + 1/(x − 1).",
        "Pembahasan tidak membahas domain pada bilangan kompleks; seluruh fungsi dianggap bernilai real sehingga "
        "syarat akar dan penyebut berlaku penuh.",
        "Subbab ini memakai Subbab A dan menutup rangkaian domain.",
        "Menuliskan domain seluruh bidang karena tidak memeriksa apakah syaratnya dapat dipenuhi bersama.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 kasus domain tepi.",
    ),
)

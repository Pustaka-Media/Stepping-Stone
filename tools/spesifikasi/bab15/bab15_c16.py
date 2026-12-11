# -*- coding: utf-8 -*-
"""bab15_c16.py — Bab 16 Buku 15: Pertidaksamaan Multivariabel dan Daerah Solusinya."""

from _umum import bab_batas as bab, s

S_01 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 daerah pertidaksamaan."
S_02 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 pertidaksamaan dua peubah di bidang."
S_03 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 setengah bidang dan "
S_03 += "daerah arsir."
S_04 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §2.2 irisan dua pertidaksamaan bidang."
S_05 = "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), Bab 3 pertidaksamaan dan garis bilangan."
S_06 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 daerah tanpa titik."

BAB = bab(
    "Pertidaksamaan Multivariabel dan Daerah Solusinya",
    "Bab ini menggambar daerah solusi pertidaksamaan dua peubah pada bidang xy, bukan sebagai permukaan ruang. Setiap "
    "pertidaksamaan dipandang sebagai satu syarat, dan daerah solusinya adalah irisan seluruh syarat.",
    "Tanpa pembahasan daerah solusi sistem pertidaksamaan linear yang memerlukan program linear; pembahasan dibatasi "
    "pada dua atau tiga syarat sederhana, dan pertidaksamaan tiga peubah hanya disebut sebagai perluasan.",
    s(
        "Pertidaksamaan satu syarat dan batasnya",
        "Pembaca mampu menentukan daerah solusi satu pertidaksamaan dua peubah pada bidang, lalu menyebutkan batasnya "
        "sebagai kurva.",
        [
            "Batas pertidaksamaan sebagai kurva bidang",
            "Garis penuh dan garis putus untuk batas",
            "Contoh y ≥ x²",
        ],
        "Pertidaksamaan dua peubah memiliki batas berupa kurva pada bidang xy. Daerah solusinya adalah sisi kurva yang "
        "memenuhi tanda pertidaksamaan, dan batasnya termasuk bila tandanya memuat kesamaan.",
        "Pertama gambar kurva batasnya, lalu uji satu titik untuk menentukan sisinya, kemudian arsir daerah solusinya, "
        "misalnya y ≥ x² memuat titik (0, 1).",
        "Contoh: y ≥ x² memberi daerah di dalam parabola dan memuat (0, 1) tetapi tidak memuat (0, −1). Latihan: "
        "tentukan daerah solusi x² + y² ≤ 9.",
        "Pembahasan tidak membahas pertidaksamaan dengan suku hasil kali xy; bentuk itu memerlukan rotasi sumbu pada "
        "Buku 22.",
        "Subbab ini memakai kurva level Bab 4 dan garis bilangan Buku 01 Bab 3.",
        "Mengarsir sisi yang salah karena tidak menguji satu titik contoh di dalam daerah.",
        S_01,
    ),
    s(
        "Cakram, cincin, dan pita sebagai daerah bidang",
        "Pembaca mampu membedakan cakram, cincin, dan pita melalui pertidaksamaannya, lalu menyebutkan batas yang "
        "termasuk.",
        [
            "Cakram x² + y² ≤ R²",
            "Cincin sebagai selisih dua pertidaksamaan",
            "Pita sebagai batas pada satu peubah",
        ],
        "Cakram adalah daerah di dalam lingkaran, cincin adalah daerah antara dua lingkaran, dan pita adalah daerah "
        "antara dua garis sejajar. Ketiganya dibedakan dari bentuk pertidaksamaannya.",
        "Pertama tulis batas tiap syarat, lalu tentukan sisi yang memenuhi, kemudian iriskan bila ada dua syarat, "
        "misalnya 1 ≤ x² + y² ≤ 4 memberi cincin.",
        "Contoh: daerah 1 ≤ x² + y² ≤ 4 adalah cincin yang memuat (2, 0) tetapi tidak memuat (0, 0), dan 0 ≤ y ≤ 2 "
        "adalah pita mendatar. Latihan: tentukan daerah solusi x² + y² < 1.",
        "Pembahasan tidak menghitung luas daerah itu; luas daerah bidang dibahas pada Buku 11 dan Buku 19.",
        "Subbab ini memakai Subbab A dan lingkaran Buku 01 Bab 9.",
        "Menuliskan cakram dengan tanda < lalu menyebutnya memuat lingkaran batasnya.",
        S_02,
    ),
    s(
        "Setengah bidang dari pertidaksamaan linear",
        "Pembaca mampu menentukan setengah bidang yang memenuhi pertidaksamaan linear, lalu memeriksanya dengan satu "
        "titik uji.",
        [
            "Garis pembatas pada pertidaksamaan linear",
            "Titik asal sebagai titik uji termudah",
            "Contoh 2x + 3y ≤ 6",
        ],
        "Pertidaksamaan linear dua peubah membatasi satu setengah bidang. Garis pembatasnya adalah persamaan linear yang "
        "sama dengan tanda kesamaan.",
        "Pertama gambar garis pembatasnya, lalu uji titik asal bila tidak terletak pada garis itu, kemudian tentukan "
        "sisinya, misalnya 2x + 3y ≤ 6 memuat titik asal.",
        "Contoh: 2x + 3y ≤ 6 memuat titik asal dan titik (1, 1), tetapi tidak memuat (2, 2). Latihan: tentukan setengah "
        "bidang yang memenuhi y > 2x − 1.",
        "Pembahasan tidak membahas titik sudut daerah yang dibentuk beberapa garis; titik sudut menjadi bahan Buku 22.",
        "Subbab ini memakai garis pada bidang Buku 01 Bab 8 dan Subbab A.",
        "Menguji titik yang terletak pada garis pembatas, sehingga tandanya nol dan sisinya tidak dapat ditentukan.",
        S_03,
    ),
    s(
        "Irisan dua pertidaksamaan",
        "Pembaca mampu menentukan irisan dua pertidaksamaan bidang, lalu menyebutkan bentuk daerahnya.",
        [
            "Irisan sebagai daerah yang memenuhi kedua syarat",
            "Contoh irisan cakram dengan setengah bidang",
            "Contoh irisan parabola dengan pita",
        ],
        "Irisan dua pertidaksamaan adalah himpunan titik yang memenuhi keduanya sekaligus. Bentuk irisannya dapat berupa "
        "potongan cakram, potongan pita, atau daerah lain yang dibatasi kedua kurva.",
        "Pertama tentukan daerah tiap pertidaksamaan, lalu iriskan, kemudian periksa satu titik pada irisan itu, "
        "misalnya cakram dengan y ≥ 0 memberi setengah cakram atas.",
        "Contoh: irisan x² + y² ≤ 9 dan y ≥ 0 adalah setengah cakram atas berjari-jari 3. Latihan: tentukan irisan "
        "y ≤ x dan y ≥ 0.",
        "Pembahasan tidak membahas irisan lebih dari tiga pertidaksamaan; tiga syarat sudah cukup untuk melatih "
        "pembacaan daerah.",
        "Subbab ini memakai Subbab A sampai C dan irisan himpunan Buku 01 Bab 2.",
        "Mengambil gabungan dua pertidaksamaan sebagai ganti irisan, sehingga daerahnya menjadi terlalu luas.",
        S_04,
    ),
    s(
        "Pemeriksaan daerah dengan titik uji",
        "Pembaca mampu memeriksa hasil penggambaran daerah dengan beberapa titik uji, lalu melaporkan titik yang keliru "
        "dimasukkan.",
        [
            "Titik di dalam, pada, dan di luar daerah",
            "Pemeriksaan ketiga jenis titik",
            "Contoh daerah x² + y² ≤ 9",
        ],
        "Pemeriksaan daerah dilakukan dengan tiga titik uji: satu di dalam, satu pada batas, dan satu di luar. Ketiga "
        "titik itu memastikan batas maupun sisinya benar.",
        "Pertama pilih satu titik di dalam, lalu satu titik pada batas, kemudian satu titik di luar, dan periksa "
        "ketiganya, misalnya (0, 0) di dalam, (3, 0) pada batas, dan (0, 4) di luar.",
        "Contoh: untuk daerah x² + y² ≤ 9, titik (0, 0) di dalam, (3, 0) pada batas, dan (0, 4) di luar. Latihan: uji "
        "(1, 1), (2, 2), dan (4, 0) pada daerah yang sama.",
        "Pembahasan tidak membahas titik uji yang terletak pada dua batas sekaligus; titik seperti itu diperiksa "
        "terpisah.",
        "Subbab ini memakai Subbab A sampai D dan pemeriksaan titik pada pertidaksamaan Buku 01 Bab 3.",
        "Menguji satu titik saja lalu menyimpulkan seluruh daerah, sehingga batas yang salah tetap lolos.",
        S_05,
    ),
    s(
        "Kasus batas: daerah kosong dan perluasan ke tiga peubah",
        "Pembaca mampu menentukan bahwa irisan pertidaksamaan kosong atau hanya berisi satu titik, lalu menyebutkan "
        "perluasan syarat yang sama ke ruang tiga peubah.",
        [
            "Syarat yang saling bertentangan pada bidang",
            "Contoh x² + y² ≤ 1 dan x² + y² ≥ 4",
            "Perluasan x² + y² + z² ≤ 9 sebagai daerah ruang",
        ],
        "Irisan pertidaksamaan dapat kosong bila syaratnya bertentangan, dan dapat berisi satu titik bila batasnya hanya "
        "bersentuhan di satu titik. Syarat yang sama dapat diperluas ke tiga peubah dengan menambah suku kuadrat ketiga.",
        "Pertama tulis batas tiap syarat, lalu bandingkan, kemudian simpulkan bentuk irisannya, misalnya cakram "
        "berjari-jari 1 dan 2 tidak beririsan.",
        "Contoh: irisan x² + y² ≤ 1 dan x² + y² ≥ 4 kosong pada bidang, sedangkan perluasannya x² + y² + z² ≤ 9 menjadi "
        "bola pejal di ruang. Latihan: tentukan irisan y ≥ 1 dan y ≤ 1.",
        "Pembahasan tidak membahas daerah ruang secara mendalam; perluasan tiga peubah hanya ditunjukkan sebagai "
        "perbandingan dan dibaca dengan urutan pemeriksaan yang sama.",
        "Subbab ini memakai Subbab A sampai E dan menutup rangkaian daerah solusi.",
        "Melaporkan daerah kosong sebagai kekeliruan penulisan soal tanpa memeriksa pertentangan syaratnya.",
        S_06,
    ),
)

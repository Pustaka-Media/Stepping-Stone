# -*- coding: utf-8 -*-
"""bab13_c04.py — Bab 4 Buku 13: Volume Benda Putar dengan Metode Selimut Silinder."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Volume Benda Putar dengan Metode Selimut Silinder",
    "Bab ini memutar potongan yang sejajar sumbu putar. Setiap potongan menjadi selimut tipis, dan volumenya adalah "
    "keliling selimut kali tingginya kali tebalnya.",
    s(
        "Gagasan selimut tipis dan unsur-unsurnya",
        "Pembaca mampu menjelaskan pembentukan selimut dari potongan yang sejajar sumbu putar, lalu menuliskan "
        "unsur-unsurnya.",
        [
            "Potongan sejajar sumbu putar",
            "Jari-jari, tinggi, dan tebal selimut",
            "Contoh y = x² pada [0, 1] terhadap sumbu y",
        ],
        "Potongan yang sejajar sumbu putar membentuk selimut tipis. Volumenya adalah keliling selimut dikali tingginya "
        "dikali tebalnya, sehingga tiga unsur itu harus ditentukan lebih dahulu.",
        "Pertama tentukan jari-jari selimutnya, lalu tingginya, kemudian tebalnya, misalnya y = x² terhadap sumbu y.",
        "Contoh: y = x² pada [0, 1] yang diputar terhadap sumbu y menghasilkan selimut berjari-jari x dan tinggi x². "
        "Latihan: tentukan tiga unsur selimut untuk y = √x terhadap sumbu y.",
        "Pembahasan tidak membahas selimut dengan sumbu putar tegak terhadap potongan; bentuk itu justru kasus cakram.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi pola dasar bab ini.",
        "Menukar jari-jari dengan tinggi selimut, sehingga volumenya salah secara sistematis.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.3 metode selimut.",
    ),
    s(
        "Rumus volume selimut dan penerapannya",
        "Pembaca mampu menerapkan rumus volume selimut, lalu menghitungnya untuk beberapa daerah sederhana.",
        [
            "V = 2π∫(jari-jari)(tinggi) dx",
            "Tidak ada penguadratan pada selimut",
            "Contoh y = x² pada [0, 1] terhadap sumbu y",
        ],
        "Volume selimut dijumlahkan dari keliling 2πr dikali tinggi dan tebal. Tidak ada penguadratan, karena yang "
        "dijumlahkan adalah luas permukaan selimut, bukan luas penampang.",
        "Pertama susun jari-jari dan tingginya, lalu kalikan dengan 2π, kemudian integralkan, misalnya y = x² terhadap "
        "sumbu y.",
        "Contoh: volume y = x² pada [0, 1] terhadap sumbu y adalah π/2. Latihan: hitung volume y = x² pada [0, 2] "
        "terhadap sumbu y.",
        "Pembahasan tidak membahas selimut yang tingginya berubah tanda; bentuk itu memerlukan pemeriksaan daerah.",
        "Subbab ini memakai Subbab A dan menjadi rumus utama.",
        "Menguadratkan jari-jari pada rumus selimut karena terbawa kebiasaan rumus cakram.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 rumus selimut.",
    ),
    s(
        "Pemutaran terhadap garis tegak yang bukan sumbu y",
        "Pembaca mampu menghitung volume selimut ketika sumbu putarnya garis tegak lain, lalu menentukan jari-jari "
        "terhadap garis itu.",
        [
            "Jari-jari sebagai jarak mendatar ke garis putar",
            "Contoh y = x² pada [0, 1] terhadap x = 2",
            "Pemeriksaan tanda jari-jari",
        ],
        "Bila garis putarnya bukan sumbu y, jari-jarinya menjadi jarak mendatar kurva ke garis itu. Jarak tersebut harus "
        "tetap positif sepanjang selang.",
        "Pertama tentukan garis putarnya, lalu hitung jarak mendatarnya, kemudian integralkan, misalnya y = x² terhadap "
        "x = 2.",
        "Contoh: volume y = x² pada [0, 1] terhadap x = 2 adalah 5π/6. Latihan: hitung volume y = x pada [0, 1] terhadap "
        "x = 3.",
        "Pembahasan tidak membahas garis putar yang memotong daerah; bentuk itu dibahas pada Bab 10.",
        "Subbab ini memakai Subbab B dan menjadi perluasan jari-jari.",
        "Memakai absis kurva sebagai jari-jari, sehingga jarak ke garis putar terlewat.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 selimut pada garis lain.",
    ),
    s(
        "Memilih antara selimut dan cincin",
        "Pembaca mampu memilih metode yang lebih sederhana untuk sebuah daerah, lalu menjelaskan alasan pilihannya.",
        [
            "Selimut memerlukan satu integral, cincin memerlukan penguraian fungsi",
            "Contoh y = x² dan y = 2 − x",
            "Perbandingan panjang pekerjaan",
        ],
        "Pemilihan metode ditentukan oleh kemudahan penulisan, bukan oleh kebiasaan. Selimut sering lebih singkat ketika "
        "fungsi mudah diselesaikan terhadap peubah yang dipakai.",
        "Pertama periksa kemudahan menulis fungsi, lalu bandingkan kedua metode, kemudian pilih yang lebih singkat, "
        "misalnya y = x² dan y = 2 − x.",
        "Contoh: daerah antara y = x² dan y = 2 − x lebih singkat dihitung dengan selimut terhadap sumbu y. Latihan: "
        "pilih metode untuk daerah antara y = x² dan y = 1 terhadap sumbu y.",
        "Pembahasan tidak membahas pemilihan melalui gambar; gambar dipakai sebagai alat bantu, bukan patokan tunggal.",
        "Subbab ini memakai Subbab A sampai C dan Bab 3 Subbab E.",
        "Memilih metode hanya karena lebih dikenal, sehingga pekerjaan menjadi jauh lebih panjang.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 pemilihan selimut atau cincin.",
    ),
    s(
        "Pemeriksaan hasil melalui tabung pembatas",
        "Pembaca mampu memeriksa volume selimut melalui tabung pembatas, lalu menyimpulkan kewajaran hasilnya.",
        [
            "Tabung dengan jari-jari terbesar dan tinggi terbesar",
            "Batas atas volume",
            "Contoh y = x² pada [0, 1] terhadap sumbu y",
        ],
        "Volume selimut selalu lebih kecil daripada tabung pembatas yang memakai jari-jari dan tinggi terbesar. Batas itu "
        "menangkap kekeliruan besar pada unsur selimutnya.",
        "Pertama tentukan tabung pembatasnya, lalu hitung volumenya, kemudian bandingkan dengan hasil, misalnya y = x² "
        "terhadap sumbu y.",
        "Contoh: hasil π/2 untuk y = x² pada [0, 1] masih di bawah tabung pembatas berjari-jari 1 dan tinggi 1 yang "
        "volumenya 2π. Latihan: periksa hasil untuk y = x² pada [0, 2].",
        "Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan hasil.",
        "Menerima volume yang melebihi tabung pembatasnya tanpa memeriksa ulang unsur selimutnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.3 pemeriksaan selimut.",
    ),
    s(
        "Kasus batas: daerah yang seluruhnya berada di satu sisi garis putar",
        "Pembaca mampu memastikan daerah berada di satu sisi garis putar, lalu menangani daerah yang melintasinya.",
        [
            "Syarat jarak positif pada selimut",
            "Contoh daerah yang melintasi garis putar",
            "Pemecahan atau penggantian metode",
        ],
        "Rumus selimut menuntut jarak yang positif, sehingga daerahnya harus berada di satu sisi garis putar. Daerah yang "
        "melintasi garis putar harus dipecah atau dihitung dengan metode lain.",
        "Pertama periksa letak daerahnya, lalu pilih metode atau pecah selangnya, kemudian hitung, misalnya daerah yang "
        "melintasi garis putar.",
        "Contoh: daerah yang melintasi x = 1 tidak dapat dihitung dengan satu integral selimut terhadap garis itu. "
        "Latihan: periksa letak daerah antara y = x² dan y = 1 terhadap x = 0.",
        "Pembahasan tidak membahas pemecahan menjadi dua selimut berlawanan arah; bentuk itu jarang dan di luar cakupan.",
        "Subbab ini menutup Bab 4 dan menjadi peringatan bagi Bab 10.",
        "Memakai rumus selimut pada daerah yang melintasi garis putar, sehingga sebagian volumenya terhitung dua kali.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 selimut satu sisi.",
    ),
)

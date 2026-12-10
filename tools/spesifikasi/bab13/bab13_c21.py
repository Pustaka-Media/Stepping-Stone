# -*- coding: utf-8 -*-
"""bab13_c21.py — Bab 21 Buku 13: Latihan Terpadu Bangun Gabungan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Latihan Terpadu Bangun Gabungan",
    "Bab penutup ini memakai seluruh alat buku pada bangun yang tersusun dari beberapa bagian. Setiap bagian dihitung "
    "dengan alatnya sendiri, lalu hasilnya digabungkan dan diperiksa bersama.",
    s(
        "Membaca bangun gabungan sebagai beberapa bagian",
        "Pembaca mampu memecah bangun gabungan menjadi bagian yang masing-masing dapat dihitung, lalu menetapkan alat setiap "
        "bagian.",
        [
            "Batas antarbagian sebagai titik pemecah",
            "Alat setiap bagian ditetapkan terpisah",
            "Contoh bangun berbentuk tabung dengan kerucut di atasnya",
        ],
        "Bangun gabungan dipecah pada batas antarbagian, dan setiap bagian memakai alatnya sendiri. Pemecahan itu mencegah "
        "pemaksaan satu rumus pada seluruh bangun.",
        "Pertama tandai batas antarbagian, lalu tetapkan alat setiap bagian, kemudian hitung bergiliran, misalnya tabung "
        "dengan kerucut.",
        "Contoh: bangun berupa tabung dengan kerucut di atasnya memakai cakram pada tabung dan penampang pada kerucut. "
        "Latihan: pecah bangun berbentuk dua kerucut terpancung yang bertemu pada bagian tengahnya.",
        "Pembahasan tidak membahas bangun dengan bagian yang saling menembus; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 6 Subbab C dan menjadi langkah pertama.",
        "Memakai satu rumus pada seluruh bangun gabungan, sehingga salah satu bagian terhitung keliru.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 bangun gabungan.",
    ),
    s(
        "Volume bangun gabungan",
        "Pembaca mampu menghitung volume bangun gabungan, lalu memastikan tidak ada bagian yang terhitung dua kali.",
        [
            "Penjumlahan volume bagian",
            "Pemeriksaan pada batas antarbagian",
            "Contoh tabung dengan kerucut",
        ],
        "Volume bangun gabungan adalah jumlah volume bagiannya. Pemeriksaan pada batas antarbagian memastikan tidak ada bagian "
        "yang terhitung dua kali atau terlewat.",
        "Pertama hitung volume setiap bagian, lalu periksa batasnya, kemudian jumlahkan, misalnya tabung dengan kerucut.",
        "Contoh: tabung berjari-jari 1 m dan tinggi 3 m dengan kerucut setinggi 2 m di atasnya bervolume 3π + 2π/3, yaitu "
        "sekitar 11,52 m³. Latihan: hitung volume tabung berjari-jari 2 m dan tinggi 2 m dengan kerucut setinggi 3 m.",
        "Pembahasan tidak membahas bagian yang bertumpang tindih; bentuk itu memerlukan pengurangan.",
        "Subbab ini memakai Subbab A dan Bab 2 Subbab B.",
        "Menjumlahkan bagian tanpa memeriksa batasnya, sehingga bagian yang berimpit terhitung dua kali.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 volume gabungan.",
    ),
    s(
        "Luas permukaan bangun gabungan",
        "Pembaca mampu menghitung luas permukaan bangun gabungan, lalu mengecualikan bidang yang saling menempel.",
        [
            "Permukaan luar saja yang dihitung",
            "Bidang tempel sebagai pengurang",
            "Contoh tabung dengan kerucut",
        ],
        "Luas permukaan bangun gabungan hanya menghitung permukaan luar. Bidang tempat dua bagian menempel tidak termasuk, dan "
        "pengurangan itu harus dilakukan secara sadar.",
        "Pertama hitung permukaan setiap bagian, lalu kurangkan bidang tempelnya, kemudian jumlahkan, misalnya tabung dengan "
        "kerucut.",
        "Contoh: tabung dengan kerucut di atasnya mengurangi luas lingkaran penutup tabung dan alas kerucut yang berimpit. "
        "Latihan: hitung permukaan untuk tabung dengan dua kerucut di kedua ujungnya.",
        "Pembahasan tidak membahas sambungan yang tidak rapat; bentuk itu menjadi bahan pekerjaan teknik.",
        "Subbab ini memakai Subbab B dan Bab 9 Subbab B.",
        "Menjumlahkan seluruh permukaan bagian, sehingga bidang tempel terhitung sebagai permukaan luar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.3 permukaan gabungan.",
    ),
    s(
        "Panjang garis pada bangun gabungan",
        "Pembaca mampu menghitung panjang garis pada bangun gabungan, lalu memecahnya menurut bagian yang dilalui.",
        [
            "Garis yang melintasi beberapa bagian",
            "Pemecahan menurut batas bagian",
            "Contoh garis pelukis kerucut dan sisi tabung",
        ],
        "Garis pada bangun gabungan dipecah menurut bagian yang dilaluinya. Setiap bagian dihitung dengan alatnya sendiri, dan "
        "hasilnya dijumlahkan.",
        "Pertama pecah garisnya, lalu hitung setiap bagian, kemudian jumlahkan, misalnya garis pelukis dan sisi tabung.",
        "Contoh: garis yang menuruni kerucut setinggi 2 m dan berjari-jari 1 m lalu menyusuri tabung 3 m berpanjang "
        "√5 + 3 meter. Latihan: hitung panjang garis untuk kerucut berjari-jari 3 m dan tinggi 4 m dengan tabung 2 m.",
        "Pembahasan tidak membahas garis yang melilit permukaan; bentuk itu memerlukan perhitungan tersendiri.",
        "Subbab ini memakai Bab 7 Subbab B dan Bab 18 Subbab D.",
        "Menghitung garis lurus tanpa memecahnya, sehingga bagian yang melengkung terlewat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.4 garis pada bangun gabungan.",
    ),
    s(
        "Pemeriksaan hasil bangun gabungan",
        "Pembaca mampu memeriksa hasil bangun gabungan melalui uji skala dan kubikasi kasar, lalu menafsirkan selisihnya.",
        [
            "Uji skala pada seluruh bangun",
            "Kubikasi kasar dari balok pembatas",
            "Contoh tabung dengan kerucut",
        ],
        "Hasil bangun gabungan diperiksa dengan uji skala dan kubikasi kasar. Kedua pemeriksaan itu menangkap kekeliruan yang "
        "berasal dari satu bagian saja.",
        "Pertama jalankan uji skalanya, lalu hitung kubikasi kasarnya, kemudian bandingkan hasilnya, misalnya tabung dengan "
        "kerucut.",
        "Contoh: volume 11,52 m³ untuk tabung dengan kerucut masih di bawah balok pembatas berjari-jari 1 m dan tinggi 4 m, yaitu sekitar 12,57 m³. "
        "Latihan: periksa hasil untuk tabung berjari-jari 2 m dengan kerucut setinggi 3 m.",
        "Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Subbab B dan C serta Bab 13 Subbab B.",
        "Menerima hasil yang melebihi balok pembatasnya tanpa memeriksa bagian yang keliru.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 pemeriksaan gabungan.",
    ),
    s(
        "Kasus batas: bangun gabungan yang sebagian permukaannya tertutup",
        "Pembaca mampu menangani bangun gabungan yang sebagian permukaannya tertutup, lalu menyatakan bagian yang tidak "
        "dihitung.",
        [
            "Permukaan yang menempel pada bidang lain",
            "Pernyataan batas pada laporan",
            "Contoh bangun yang berdiri di atas alas",
        ],
        "Sebagian permukaan bangun gabungan dapat tertutup oleh bidang lain, misalnya alas lantai. Bagian itu dinyatakan "
        "tidak dihitung, dan pernyataannya masuk ke laporan hasil.",
        "Pertama periksa bagian yang tertutup, lalu kecualikan, kemudian nyatakan pada laporan, misalnya bangun yang berdiri "
        "di atas alas.",
        "Contoh: tabung yang berdiri di atas lantai tidak menghitung luas alas bawahnya sebagai permukaan luar. Latihan: "
        "tentukan bagian yang dikecualikan pada kerucut yang diletakkan di atas meja.",
        "Pembahasan tidak membahas bangun yang tertanam sebagian; bentuk itu memerlukan perhitungan bagian yang tersembunyi.",
        "Subbab ini menutup Bab 21 dan seluruh Buku 13.",
        "Menghitung seluruh permukaan tanpa mengecualikan bagian yang tertutup, sehingga bahannya terlalu banyak.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 permukaan tertutup.",
    ),
)

# -*- coding: utf-8 -*-
"""bab13_c12.py — Bab 12 Buku 13: Aplikasi Volume pada Tangki dan Galian."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Aplikasi Volume pada Tangki dan Galian",
    "Bab ini memakai volume integral pada tangki dan galian nyata. Bentuk benda menentukan metode, dan satuan menentukan "
    "makna angka yang diperoleh.",
    s(
        "Tangki silinder dan kerucut terpancung",
        "Pembaca mampu memodelkan tangki silinder dan kerucut terpancung, lalu menghitung isinya.",
        [
            "Cakram untuk tangki silinder",
            "Cincin atau penampang untuk kerucut terpancung",
            "Contoh tangki jari-jari 2 m dan tinggi 5 m",
        ],
        "Tangki silinder dihitung dengan cakram berjari-jari tetap, sedangkan kerucut terpancung memerlukan jari-jari yang "
        "berubah terhadap ketinggian. Keduanya memakai prinsip penjumlahan penampang.",
        "Pertama tentukan bentuk penampangnya, lalu nyatakan jari-jarinya, kemudian integralkan, misalnya tangki "
        "silinder.",
        "Contoh: tangki silinder berjari-jari 2 m dan tinggi 5 m berisi 20π m³, yaitu sekitar 62,83 m³. Latihan: hitung "
        "isi tangki berjari-jari 1,5 m dan tinggi 4 m.",
        "Pembahasan tidak membahas tangki dengan sekat; bentuk itu dijumlahkan dari beberapa bagian.",
        "Subbab ini memakai Bab 2 Subbab B dan menjadi penerapan pertama.",
        "Memakai jari-jari tetap pada tangki yang jari-jarinya berubah, sehingga isinya keliru.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 volume tangki.",
    ),
    s(
        "Galian dengan penampang trapesium",
        "Pembaca mampu memodelkan galian dengan penampang trapesium, lalu menghitung volumenya.",
        [
            "Luas penampang trapesium sebagai fungsi posisi",
            "Dinding miring pada galian",
            "Contoh galian lebar atas 6 m, lebar dasar 4 m, dan dalam 2 m sepanjang 50 m",
        ],
        "Galian dengan dinding miring memiliki penampang trapesium yang tetap sepanjang saluran. Volumenya adalah luas "
        "penampang dikali panjangnya, dan hasilnya dapat diperiksa dengan rumus prisma.",
        "Pertama hitung luas penampangnya, lalu kalikan dengan panjangnya, kemudian periksa satuannya, misalnya galian "
        "trapesium.",
        "Contoh: galian dengan lebar atas 6 m, lebar dasar 4 m, dan dalam 2 m sepanjang 50 m bervolume 500 m³. Latihan: "
        "hitung volume galian serupa sepanjang 80 m.",
        "Pembahasan tidak membahas galian dengan penampang yang berubah sepanjang saluran; bentuk itu memerlukan integral.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi penerapan penampang.",
        "Memakai lebar atas saja sebagai lebar galian, sehingga volumenya terlalu besar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 volume galian.",
    ),
    s(
        "Tangki dengan penampang yang berubah",
        "Pembaca mampu menghitung isi tangki yang penampangnya berubah sepanjang ketinggian, lalu memilih metode yang "
        "sesuai.",
        [
            "Jari-jari sebagai fungsi ketinggian",
            "Integral terhadap ketinggian",
            "Contoh tangki berbentuk kerucut terbalik",
        ],
        "Tangki yang penampangnya berubah sepanjang ketinggian menuntut integral terhadap ketinggian. Jari-jarinya "
        "dinyatakan sebagai fungsi ketinggian melalui kesebangunan.",
        "Pertama nyatakan jari-jarinya, lalu susun integralnya, kemudian hitung isinya, misalnya kerucut terbalik.",
        "Contoh: kerucut terbalik berjari-jari puncak 3 m dan tinggi 6 m berisi 18π m³. Latihan: hitung isi kerucut "
        "terbalik berjari-jari 2 m dan tinggi 5 m.",
        "Pembahasan tidak membahas tangki dengan bentuk gabungan; bentuk itu dijumlahkan dari beberapa bagian.",
        "Subbab ini memakai Subbab A dan Bab 2 Subbab D.",
        "Memakai jari-jari puncak untuk seluruh ketinggian, sehingga isinya terlalu besar.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 tangki berubah.",
    ),
    s(
        "Konversi satuan volume",
        "Pembaca mampu mengubah hasil volume ke satuan lapangan, lalu memeriksa kewajaran angkanya.",
        [
            "Meter kubik dan liter",
            "Kubikasi pada pekerjaan galian",
            "Contoh 500 m³ setara 500.000 liter",
        ],
        "Satuan hasil integral volume adalah pangkat tiga satuan panjangnya. Konversi ke liter atau kubikasi pekerjaan "
        "memerlukan faktor yang tepat.",
        "Pertama periksa satuan panjangnya, lalu hitung volumenya, kemudian konversikan, misalnya 500 m³.",
        "Contoh: 500 m³ setara 500.000 liter. Latihan: konversikan 62,83 m³ ke liter.",
        "Pembahasan tidak membahas satuan nonmetrik; konversinya mengikuti faktor yang sama.",
        "Subbab ini memakai Subbab A sampai C dan menjadi keterampilan satuan.",
        "Mengalikan dengan faktor seratus, sehingga hasilnya meleset tiga orde besaran.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 satuan volume.",
    ),
    s(
        "Pemeriksaan hasil melalui kubikasi kasar",
        "Pembaca mampu memeriksa hasil volume melalui kubikasi kasar, lalu menafsirkan selisihnya.",
        [
            "Balok pembatas sebagai taksiran",
            "Selisih sebagai akibat bentuk",
            "Contoh kerucut dan tabung dengan ukuran sama",
        ],
        "Volume hasil integral dapat diperiksa dengan kubikasi kasar dari balok atau tabung pembatas. Selisih yang besar "
        "menandakan kekeliruan pada model atau batasnya.",
        "Pertama hitung kubikasi kasarnya, lalu bandingkan dengan hasil, kemudian telusuri selisihnya, misalnya kerucut "
        "dan tabung.",
        "Contoh: kerucut berjari-jari 3 m dan tinggi 6 m bervolume 18π m³, yaitu sepertiga tabung pembatas 54π m³. "
        "Latihan: periksa hasil tangki berjari-jari 2 m dan tinggi 5 m.",
        "Pembahasan tidak membahas kubikasi melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Subbab A sampai D dan menjadi pemeriksaan hasil.",
        "Menerima volume kerucut yang melebihi tabung pembatasnya tanpa memeriksa ulang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 kubikasi kasar.",
    ),
    s(
        "Kasus batas: tangki yang tidak penuh",
        "Pembaca mampu menghitung isi tangki yang terisi sebagian, lalu menyesuaikan batas integralnya.",
        [
            "Batas integral dari dasar sampai tinggi isi",
            "Perbandingan dengan isi penuh",
            "Contoh kerucut terbalik terisi setengah tinggi",
        ],
        "Tangki yang terisi sebagian dihitung dengan batas integral dari dasar sampai tinggi isi. Isinya tidak sebanding "
        "dengan perbandingan tinggi, karena penampangnya berubah.",
        "Pertama tentukan tinggi isinya, lalu susun batas integralnya, kemudian hitung, misalnya kerucut terbalik terisi "
        "setengah.",
        "Contoh: kerucut terbalik berjari-jari puncak 3 m dan tinggi 6 m yang terisi sampai 3 m berisi 2,25π m³, yaitu "
        "sekitar 7,07 m³. Latihan: hitung isi kerucut serupa yang terisi sampai 2 m.",
        "Pembahasan tidak membahas penyesuaian melalui perbandingan volume; cara itu sah tetapi memerlukan kesebangunan.",
        "Subbab ini menutup Bab 12 dan menjadi peringatan bagi Bab 16.",
        "Menganggap isi sebanding dengan tinggi isi, sehingga hasilnya terlalu besar pada tangki yang menyempit ke atas.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 tangki sebagian.",
    ),
)

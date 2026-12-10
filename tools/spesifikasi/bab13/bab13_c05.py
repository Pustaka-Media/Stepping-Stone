# -*- coding: utf-8 -*-
"""bab13_c05.py — Bab 5 Buku 13: Volume dengan Penampang Melintang."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Volume dengan Penampang Melintang",
    "Bab ini memperumum metode volume. Yang dijumlahkan bukan lagi cakram atau cincin, melainkan luas penampang yang "
    "bentuknya diberikan, dan alasnya cukup berupa daerah datar sembarang.",
    s(
        "Gagasan penampang melintang",
        "Pembaca mampu menjelaskan volume sebagai jumlah luas penampang, lalu menyusun integralnya dari luas itu.",
        [
            "Penampang tegak lurus sumbu tertentu",
            "Luas penampang sebagai fungsi posisi",
            "Contoh penampang persegi pada alas segitiga",
        ],
        "Benda dengan penampang melintang dapat dihitung volumenya dengan menjumlahkan luas penampang sepanjang sumbu. "
        "Bentuk penampangnya bebas, asalkan luasnya dapat dinyatakan sebagai fungsi posisi.",
        "Pertama tentukan arah penampangnya, lalu nyatakan luasnya, kemudian integralkan pada selang alasnya, misalnya "
        "penampang persegi.",
        "Contoh: alas berbentuk segitiga dengan penampang persegi tegak lurus sumbu x memberi volume tertentu yang "
        "dihitung dari luas persegi. Latihan: susun luas penampang bila bentuknya setengah lingkaran.",
        "Pembahasan tidak membahas benda dengan penampang yang berubah arah; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi gagasan pokok bab ini.",
        "Menjumlahkan panjang sisi penampang, bukan luasnya, sehingga hasilnya bukan volume.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 penampang melintang.",
    ),
    s(
        "Penampang persegi dan persegi panjang",
        "Pembaca mampu menyusun luas penampang persegi dari panjang sisi alas, lalu menghitung volumenya.",
        [
            "Sisi persegi sebagai panjang potongan alas",
            "Luas penampang = s²",
            "Contoh alas daerah antara y = x dan y = x²",
        ],
        "Penampang persegi memiliki luas sisi kuadrat, dan sisinya ditentukan oleh panjang potongan alas. Karena itu "
        "volumenya memuat kuadrat panjang potongan, bukan panjangnya sendiri.",
        "Pertama tentukan panjang potongan alas, lalu kuadratkan sebagai luas penampang, kemudian integralkan, misalnya "
        "daerah antara y = x dan y = x².",
        "Contoh: alas antara y = x dan y = x² dengan penampang persegi tegak lurus sumbu x memberi volume 1/30 satuan "
        "kubik. Latihan: hitung volume bila penampangnya persegi panjang dengan tinggi dua kali lebarnya.",
        "Pembahasan tidak membahas penampang yang bentuknya berubah sepanjang sumbu; bentuk itu jarang dan di luar "
        "cakupan.",
        "Subbab ini memakai Subbab A dan menjadi penerapan pertama.",
        "Mengintegralkan panjang sisi tanpa menguadratkannya, sehingga hasilnya bukan volume.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 penampang persegi.",
    ),
    s(
        "Penampang segitiga dan setengah lingkaran",
        "Pembaca mampu menyusun luas penampang segitiga sama sisi dan setengah lingkaran, lalu menghitung volumenya.",
        [
            "Luas segitiga sama sisi dari sisinya",
            "Luas setengah lingkaran dari diameternya",
            "Contoh alas yang sama dengan bentuk berbeda",
        ],
        "Bentuk penampang menentukan rumus luasnya. Segitiga sama sisi memakai faktor akar tiga, sedangkan setengah "
        "lingkaran memakai seperdelapan π kali kuadrat sisi.",
        "Pertama pilih rumus luas penampangnya, lalu susun fungsinya, kemudian integralkan, misalnya segitiga sama sisi.",
        "Contoh: penampang segitiga sama sisi pada alas yang sama memberi volume akar tiga per empat kali volume "
        "penampang persegi. Latihan: hitung volume dengan penampang setengah lingkaran pada alas yang sama.",
        "Pembahasan tidak membahas penampang yang tidak seragam sepanjang sumbu; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan menjadi perluasan bentuk.",
        "Memakai rumus luas segitiga sembarang, sehingga faktor akar tiganya hilang.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 penampang segitiga.",
    ),
    s(
        "Penampang tegak lurus sumbu y",
        "Pembaca mampu menyusun integral volume ketika penampangnya tegak lurus sumbu y, lalu menyesuaikan peubahnya.",
        [
            "Panjang potongan mendatar sebagai sisi penampang",
            "Integral terhadap y",
            "Contoh alas x = y² dan x = y + 2",
        ],
        "Penampang yang tegak lurus sumbu y memiliki sisi berupa potongan mendatar alas. Integralnya disusun terhadap y, "
        "dan batasnya diambil dari rentang y alas itu.",
        "Pertama tentukan panjang potongan mendatarnya, lalu susun luas penampangnya, kemudian integralkan terhadap y, "
        "misalnya alas antara x = y² dan x = y + 2.",
        "Contoh: alas antara x = y² dan x = y + 2 dengan penampang persegi memberi volume yang dihitung terhadap y. "
        "Latihan: susun luas penampang untuk alas antara x = y² dan x = 4.",
        "Pembahasan tidak membahas penampang yang miring terhadap sumbu; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Bab 1 Subbab D.",
        "Mengintegralkan terhadap x padahal penampangnya tegak lurus sumbu y.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 penampang pada sumbu y.",
    ),
    s(
        "Membaca alas dari gambar dan dari pertidaksamaan",
        "Pembaca mampu membaca alas benda dari gambar maupun pertidaksamaan, lalu memastikan batas dan panjang "
        "potongannya.",
        [
            "Pembacaan batas dari gambar",
            "Pembacaan batas dari pertidaksamaan",
            "Contoh alas berbentuk daerah di antara dua kurva",
        ],
        "Alas benda dapat dinyatakan melalui gambar atau pertidaksamaan. Keduanya harus memberi batas dan panjang potongan "
        "yang sama sebelum integralnya disusun.",
        "Pertama baca batasnya, lalu tentukan panjang potongannya, kemudian susun integralnya, misalnya alas antara dua "
        "kurva.",
        "Contoh: alas yang dinyatakan 0 ≤ x ≤ 1 dan x² ≤ y ≤ x memberi potongan setinggi x − x². Latihan: baca alas yang "
        "dinyatakan 0 ≤ y ≤ 2 dan y² ≤ x ≤ 4.",
        "Pembahasan tidak membahas alas dengan batas yang berubah bentuk; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A sampai D dan menjadi keterampilan pembacaan.",
        "Membaca batas dari gambar tanpa mencocokkannya dengan pertidaksamaan, sehingga panjang potongannya salah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 membaca alas.",
    ),
    s(
        "Kasus batas: penampang yang luasnya nol di satu ujung",
        "Pembaca mampu menangani benda yang penampangnya menyusut menjadi nol di satu ujung, lalu menjelaskan bentuknya.",
        [
            "Ujung yang meruncing",
            "Luas penampang nol tanpa mengubah rumus",
            "Contoh alas berbentuk segitiga",
        ],
        "Benda dengan penampang yang menyusut menjadi nol memiliki ujung meruncing. Rumus volume tetap berlaku, dan titik "
        "nol itu tidak menuntut penanganan khusus karena luasnya berhingga.",
        "Pertama periksa titik tempat luas penampang nol, lalu tetap pakai rumusnya, kemudian periksa bentuk ujungnya, "
        "misalnya alas berbentuk segitiga.",
        "Contoh: alas segitiga dengan penampang tegak lurus salah satu sisinya memberi ujung meruncing di titik sudut. "
        "Latihan: periksa ujung benda dengan alas berbentuk trapesium.",
        "Pembahasan tidak membahas penampang yang luasnya nol di seluruh selang; bentuk itu berarti bendanya tidak ada.",
        "Subbab ini menutup Bab 5 dan menjadi jembatan ke Bab 6.",
        "Menganggap luas penampang nol di satu ujung membuat volumenya tak wajar, sehingga rumusnya ditinggalkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 penampang menyusut.",
    ),
)

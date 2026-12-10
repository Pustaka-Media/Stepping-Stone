# -*- coding: utf-8 -*-
"""bab13_c20.py — Bab 20 Buku 13: Studi Kasus Proyek Perancangan Benda Putar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Studi Kasus: Proyek Perancangan Benda Putar",
    "Bab ini menutup buku dengan satu proyek utuh. Proyek dimulai dari gambar penampang, dilanjutkan dengan pemilihan "
    "alat, dan ditutup dengan laporan besaran beserta pemeriksaannya.",
    s(
        "Kasus 1: wadah berbentuk cekung",
        "Pembaca mampu merancang wadah cekung sederhana, lalu menghitung isi dan bahannya.",
        [
            "Penampang sebagai y = x² pada selang terbatas",
            "Volume isi melalui cakram",
            "Bahan melalui luas permukaan",
        ],
        "Penampang cekung dinyatakan sebagai fungsi sederhana, sehingga volume isinya dihitung dengan cakram. Bahannya "
        "dihitung dari luas permukaan yang dibentuk kurva itu.",
        "Pertama tetapkan penampangnya, lalu hitung isinya, kemudian hitung bahannya, misalnya y = x² pada [0, 2].",
        "Contoh: penampang y = x² pada [0, 2] yang diputar terhadap sumbu y memberi isi 25,13 satuan volume. Latihan: hitung "
        "isi penampang y = x² pada [0, 3].",
        "Pembahasan tidak membahas ketebalan bahan; bentuk itu diabaikan pada model sederhana.",
        "Subbab ini memakai Bab 2 Subbab B dan Bab 9 Subbab B.",
        "Menghitung bahan dari volume, sehingga satuannya tidak sesuai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 studi kasus wadah.",
    ),
    s(
        "Kasus 2: tangki dengan penampang berubah",
        "Pembaca mampu merancang tangki dengan penampang berubah, lalu menghitung isi dan tinggi isi tertentu.",
        [
            "Jari-jari sebagai fungsi ketinggian",
            "Isi penuh dan isi sebagian",
            "Pemeriksaan melalui uji skala",
        ],
        "Tangki dengan penampang berubah menuntut jari-jari sebagai fungsi ketinggian. Isi sebagian dihitung dengan batas "
        "integral yang disesuaikan, dan hasilnya diperiksa melalui uji skala.",
        "Pertama nyatakan jari-jarinya, lalu hitung isi penuh, kemudian hitung isi sebagian, misalnya tangki kerucut.",
        "Contoh: tangki berbentuk kerucut terbalik berjari-jari puncak 2 m dan tinggi 4 m berisi 16π/3 m³, yaitu sekitar 16,76 m³. Latihan: "
        "hitung isi tangki serupa yang terisi setengah tinggi.",
        "Pembahasan tidak membahas bentuk tangki yang tidak dapat dinyatakan fungsi tunggal; bentuk itu dipecah lebih "
        "dahulu.",
        "Subbab ini memakai Bab 12 Subbab C dan Bab 13 Subbab C.",
        "Menganggap isi sebagian sebanding dengan tinggi isi, sehingga hasilnya terlalu besar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 studi kasus tangki.",
    ),
    s(
        "Kasus 3: lengkung jembatan dan panjang bahannya",
        "Pembaca mampu merancang lengkung jembatan sederhana, lalu menghitung panjang bahannya.",
        [
            "Penampang lengkung sebagai parabola",
            "Panjang busur sebagai panjang bahan",
            "Pendekatan numerik bila perlu",
        ],
        "Lengkung jembatan dinyatakan sebagai fungsi, sehingga panjang bahannya dihitung dengan rumus panjang busur. Bila "
        "integralnya tidak tertutup, taksiran numerik dipakai.",
        "Pertama tetapkan fungsi lengkungnya, lalu hitung panjang busurnya, kemudian periksa hasilnya, misalnya parabola.",
        "Contoh: lengkung y = 4 − x² pada [−2, 2] memiliki panjang sekitar 9,294 satuan. Latihan: hitung panjang lengkung "
        "y = 9 − x² pada [−3, 3].",
        "Pembahasan tidak membahas beban dan kekuatan bahan; bentuk itu menjadi bahan teknik sipil.",
        "Subbab ini memakai Bab 7 Subbab B dan Bab 14 Subbab A.",
        "Memakai lebar mendatar sebagai panjang bahan, sehingga bahannya terlalu pendek.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.3 studi kasus lengkung.",
    ),
    s(
        "Kasus 4: pelat berpenampang berubah",
        "Pembaca mampu merancang pelat dengan penampang berubah, lalu menghitung volumenya.",
        [
            "Luas penampang sebagai fungsi posisi",
            "Alas berbentuk daerah sederhana",
            "Pemeriksaan melalui kubikasi kasar",
        ],
        "Pelat dengan penampang berubah dihitung dengan menjumlahkan luas penampang. Kubikasi kasar dari balok pembatas "
        "dipakai untuk memeriksa hasilnya.",
        "Pertama susun luas penampangnya, lalu integralkan pada alasnya, kemudian periksa hasilnya, misalnya pelat dengan "
        "penampang persegi.",
        "Contoh: pelat dengan alas persegi 2 kali 2 dan penampang persegi yang menyusut memberi volume tertentu yang "
        "diperiksa dengan balok pembatas. Latihan: hitung volume pelat dengan penampang segitiga.",
        "Pembahasan tidak membahas pelat yang penampangnya berubah dua arah; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 5 Subbab C dan Bab 13 Subbab E.",
        "Memakai luas penampang terbesar untuk seluruh panjang, sehingga volumenya terlalu besar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 studi kasus pelat.",
    ),
    s(
        "Menyusun laporan proyek",
        "Pembaca mampu menyusun laporan proyek lengkap, lalu menyatakan asumsi dan hasil pemeriksaan setiap besaran.",
        [
            "Daftar besaran, satuan, dan asumsi",
            "Hasil pemeriksaan satuan dan skala",
            "Contoh laporan singkat",
        ],
        "Laporan proyek memuat daftar besaran, satuannya, asumsi modelnya, dan hasil pemeriksaan. Kelengkapan itu membuat "
        "laporan dapat diperiksa ulang oleh pembaca lain.",
        "Pertama susun daftar besarannya, lalu tuliskan satuannya, kemudian cantumkan pemeriksaannya, misalnya proyek "
        "wadah.",
        "Contoh: laporan wadah mencantumkan isi, bahan, dan hasil uji skala kubik. Latihan: susun laporan untuk proyek "
        "lengkung jembatan.",
        "Pembahasan tidak membahas format laporan teknik; yang dilatih adalah kelengkapan isinya.",
        "Subbab ini memakai Bab 18 Subbab E dan menjadi langkah penutup.",
        "Melaporkan hasil tanpa pemeriksaan, sehingga kekeliruan yang sebenarnya mudah ditangkap tetap lolos.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 laporan proyek.",
    ),
    s(
        "Kasus batas: proyek yang berakhir dengan perubahan model",
        "Pembaca mampu menutup proyek yang berakhir dengan perubahan model, lalu menjelaskan alasan perubahannya.",
        [
            "Model awal yang gagal uji",
            "Perubahan model dan akibatnya pada hasil",
            "Penutupan proyek yang jujur",
        ],
        "Sebagian proyek berakhir dengan perubahan model karena model awal gagal pada pemeriksaan. Perubahan itu dinyatakan "
        "beserta akibatnya pada besaran yang sudah dihitung.",
        "Pertama catat kegagalan ujinya, lalu ubah modelnya, kemudian hitung ulang dan laporkan, misalnya model yang gagal "
        "uji skala.",
        "Contoh: model lebar yang menyusut linear menjadi negatif sehingga diganti model dengan lebar tetap. Latihan: "
        "tutup proyek dengan model yang gagal uji dimensi.",
        "Pembahasan tidak membahas pemilihan model terbaik; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini menutup Bab 20 dan seluruh Buku 13 serta mengarahkan ke Buku 14.",
        "Mempertahankan model yang gagal uji agar hasil lama tetap dipakai, sehingga laporannya menyesatkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 perubahan model.",
    ),
)

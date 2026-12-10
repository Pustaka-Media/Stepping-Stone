# -*- coding: utf-8 -*-
"""bab13_c01.py — Bab 1 Buku 13: Luas Daerah antara Dua Kurva."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Luas Daerah antara Dua Kurva",
    "Bab ini membuka penerapan integral pada geometri dengan daerah yang dibatasi dua kurva. Luasnya dibaca sebagai "
    "jumlah potongan tegak, dan selisih tinggi potongan itu menjadi integrannya.",
    s(
        "Gagasan potongan tegak dan selisih tinggi",
        "Pembaca mampu menjelaskan luas antara dua kurva sebagai jumlah potongan tegak, lalu menuliskan integrannya.",
        [
            "Potongan tegak dengan lebar dx",
            "Selisih tinggi sebagai panjang potongan",
            "Contoh y = x dan y = x² pada [0, 1]",
        ],
        "Daerah antara dua kurva dipecah menjadi potongan tegak selebar dx. Panjang setiap potongan adalah selisih tinggi "
        "kedua kurva pada posisi x, sehingga luasnya menjadi integral selisih itu.",
        "Pertama tentukan kurva atas dan bawah, lalu susun selisih tingginya, kemudian integralkan pada selang yang "
        "sesuai, misalnya y = x dan y = x².",
        "Contoh: luas daerah antara y = x dan y = x² pada [0, 1] adalah 1/6. Latihan: hitung luas antara y = x² dan "
        "y = x pada [0, 1] dengan urutan kurva yang benar.",
        "Pembahasan tidak membahas daerah yang kurvanya berpotongan di dalam selang; bentuk itu dibahas pada Subbab D.",
        "Subbab ini memakai Buku 10 Bab 1 dan menjadi pola dasar bab ini.",
        "Mengurangkan kurva bawah dari kurva atas tanpa memeriksa mana yang lebih tinggi pada selang itu.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 luas antara kurva.",
    ),
    s(
        "Menentukan batas melalui titik potong",
        "Pembaca mampu menentukan batas integrasi melalui titik potong kedua kurva, lalu memakai batas itu pada "
        "integralnya.",
        [
            "Penyelesaian persamaan titik potong",
            "Batas dari titik potong terkecil dan terbesar",
            "Contoh y = x dan y = x²",
        ],
        "Bila batas tidak diberikan, titik potong kedua kurva menjadi batasnya. Titik potong dicari dengan menyamakan "
        "kedua persamaan, lalu batasnya diambil dari nilai terkecil dan terbesar.",
        "Pertama samakan kedua persamaannya, lalu selesaikan titik potongnya, kemudian pakai batas itu, misalnya "
        "y = x dan y = x².",
        "Contoh: y = x dan y = x² berpotongan di x = 0 dan x = 1 sehingga batasnya [0, 1]. Latihan: tentukan batas untuk "
        "y = x² dan y = 2x.",
        "Pembahasan tidak membahas titik potong yang lebih dari dua; bentuk itu memerlukan pemecahan selang.",
        "Subbab ini memakai Subbab A dan menjadi keterampilan batas.",
        "Memakai batas yang diberikan soal sebagai batas titik potong, padahal keduanya berbeda.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 batas dari titik potong.",
    ),
    s(
        "Kurva yang berganti posisi di dalam selang",
        "Pembaca mampu memecah selang ketika kedua kurva berganti posisi, lalu menjumlahkan luas setiap bagian.",
        [
            "Titik potong di dalam selang sebagai titik pemecah",
            "Nilai mutlak selisih sebagai jalan ringkas",
            "Contoh y = x dan y = x³ pada [−1, 1]",
        ],
        "Bila kedua kurva berganti posisi di dalam selang, integral tunggal selisihnya dapat menghasilkan selisih luas, "
        "bukan jumlah luas. Selang harus dipecah di titik potongnya.",
        "Pertama cari titik potong di dalam selang, lalu pecah selangnya, kemudian jumlahkan luas setiap bagian, misalnya "
        "y = x dan y = x³.",
        "Contoh: luas antara y = x dan y = x³ pada [−1, 1] adalah 1/2. Latihan: hitung luas antara y = x² dan y = x⁴ pada "
        "[−1, 1].",
        "Pembahasan tidak membahas pemecahan di lebih dari satu titik; polanya sama dan diulang.",
        "Subbab ini memakai Subbab B dan menjadi peringatan utama bab ini.",
        "Mengintegralkan selisih tanpa memecah selang, sehingga sebagian luas saling menghapus.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.1 kurva berganti posisi.",
    ),
    s(
        "Daerah yang dibatasi kurva terhadap sumbu y",
        "Pembaca mampu menyusun integral terhadap y ketika potongan mendatar lebih sederhana, lalu menghitung luasnya.",
        [
            "Potongan mendatar dengan lebar dy",
            "Selisih absis sebagai panjang potongan",
            "Contoh x = y² dan x = y + 2",
        ],
        "Sebagian daerah lebih mudah dipotong mendatar, sehingga peubah integrasinya y. Panjang potongan menjadi selisih "
        "absis kedua kurva pada ketinggian y.",
        "Pertama tentukan kurva kanan dan kiri, lalu susun selisih absisnya, kemudian integralkan terhadap y, misalnya "
        "x = y² dan x = y + 2.",
        "Contoh: luas daerah antara x = y² dan x = y + 2 adalah 9/2. Latihan: hitung luas antara x = y² dan x = 4.",
        "Pembahasan tidak membahas daerah yang memerlukan pemecahan pada kedua arah; bentuk itu jarang dan dipilih yang "
        "lebih sederhana.",
        "Subbab ini memakai Subbab A dan menjadi pilihan arah.",
        "Menyusun integral terhadap y tanpa membalik persamaan kurvanya menjadi x sebagai fungsi y.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.1 integral terhadap y.",
    ),
    s(
        "Pemeriksaan hasil melalui taksiran geometri",
        "Pembaca mampu menaksir luas daerah melalui bentuk geometrinya, lalu membandingkan hasil integral dengan "
        "taksiran itu.",
        [
            "Taksiran melalui persegi pembatas",
            "Taksiran melalui segitiga atau trapesium",
            "Contoh luas 1/6 pada [0, 1]",
        ],
        "Taksiran geometri memberi batas kasar atas luas daerah. Hasil integral yang jauh di luar batas itu menandakan "
        "kekeliruan pada batas atau pada urutan kurvanya.",
        "Pertama gambar daerahnya, lalu taksir luasnya melalui bangun sederhana, kemudian bandingkan dengan hasil, "
        "misalnya luas 1/6.",
        "Contoh: luas 1/6 pada [0, 1] masih masuk akal karena daerahnya berada di dalam persegi berluas 0,5. Latihan: "
        "taksir luas antara y = x² dan y = 4.",
        "Pembahasan tidak membahas penaksiran melalui integrasi numerik; bentuk itu dibahas pada Bab 14.",
        "Subbab ini memakai Subbab A sampai D dan menjadi pemeriksaan hasil.",
        "Menerima hasil yang lebih besar daripada persegi pembatasnya tanpa memeriksa ulang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.1 taksiran luas.",
    ),
    s(
        "Kasus batas: daerah yang tidak terbatas",
        "Pembaca mampu mengenali daerah yang tidak terbatas, lalu menyatakan bahwa luasnya memerlukan integral tak wajar.",
        [
            "Contoh daerah di bawah 1/x² pada [1, ∞)",
            "Luas berhingga pada daerah tak terbatas",
            "Arahan ke Buku 12",
        ],
        "Sebagian daerah yang dibatasi dua kurva memanjang tanpa batas. Luasnya hanya dapat dinyatakan melalui integral "
        "tak wajar, dan nilainya dapat berhingga.",
        "Pertama periksa apakah daerahnya terbatas, lalu pilih alat yang sesuai, kemudian nyatakan hasilnya, misalnya "
        "1/x² pada [1, ∞).",
        "Contoh: luas daerah di bawah 1/x² pada [1, ∞) adalah 1. Latihan: tentukan status luas di bawah 1/x pada "
        "[1, ∞).",
        "Pembahasan tidak membahas penilaian integral tak wajar; cara itu sudah dibahas pada Buku 12 Bab 3.",
        "Subbab ini menutup Bab 1 dan menjadi jembatan ke Buku 12.",
        "Menghitung luas daerah tak terbatas dengan integral biasa, sehingga hasilnya tidak sah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 luas tak terbatas.",
    ),
)

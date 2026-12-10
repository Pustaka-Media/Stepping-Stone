# -*- coding: utf-8 -*-
"""bab14_c02.py — Bab 2 Buku 14: Kerja oleh Gaya Tetap dan Gaya yang Berubah."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kerja oleh Gaya Tetap dan Gaya yang Berubah",
    "Bab ini mengubah gaya menjadi kerja. Pada gaya tetap, kerja cukup dihitung dengan perkalian, tetapi pada gaya yang "
    "berubah kerja menuntut integral, dan peralihan itulah yang dibangun bab ini.",
    s(
        "Kerja oleh gaya tetap",
        "Pembaca mampu menghitung kerja oleh gaya tetap, lalu menjelaskan mengapa perkalian sederhana sudah memadai.",
        [
            "W = F·d pada gaya tetap",
            "Satuan joule",
            "Contoh gaya 20 N sepanjang 3 m",
        ],
        "Pada gaya tetap, kerja adalah hasil kali besar gaya dan jarak perpindahan searah gaya. Perkalian itu sah karena "
        "gaya yang sama bekerja pada setiap potongan jarak.",
        "Pertama periksa apakah gayanya tetap, lalu kalikan dengan jaraknya, kemudian tuliskan satuannya, misalnya 20 N "
        "sepanjang 3 m.",
        "Contoh: gaya 20 N sepanjang 3 m menghasilkan kerja 60 J. Latihan: hitung kerja gaya 15 N sepanjang 4 m.",
        "Pembahasan tidak membahas gaya yang arahnya berbeda dari perpindahan; bentuk itu memerlukan sudut.",
        "Subbab ini memakai Bab 1 Subbab B dan menjadi kasus sederhana.",
        "Menjumlahkan gaya dan jarak, padahal kerjanya adalah hasil kali keduanya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 kerja gaya tetap.",
    ),
    s(
        "Gagasan gaya yang berubah dan potongan jarak",
        "Pembaca mampu menjelaskan mengapa gaya yang berubah menuntut integral, lalu menyusun potongan kerjanya.",
        [
            "Gaya sebagai fungsi posisi",
            "Potongan kerja dW = F(x) dx",
            "Contoh gaya yang bertambah sepanjang jarak",
        ],
        "Bila gaya berubah sepanjang jarak, kerja dihitung dari potongan kecil F(x) dx. Penjumlahan potongan itu menjadi "
        "integral gaya terhadap jarak.",
        "Pertama nyatakan gayanya sebagai fungsi posisi, lalu susun potongan kerjanya, kemudian integralkan, misalnya gaya "
        "yang bertambah.",
        "Contoh: gaya F(x) = 2x pada [0, 3] menghasilkan kerja 9 J. Latihan: hitung kerja F(x) = 3x pada [0, 2].",
        "Pembahasan tidak membahas gaya yang berubah terhadap waktu saja; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 1 Subbab C dan menjadi gagasan pokok bab ini.",
        "Mengalikan gaya pada satu titik dengan seluruh jarak, padahal gayanya berubah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 kerja gaya berubah.",
    ),
    s(
        "Rumus kerja dan penerapannya",
        "Pembaca mampu menerapkan rumus kerja, lalu menghitungnya untuk beberapa fungsi gaya sederhana.",
        [
            "W = ∫F(x) dx dari a ke b",
            "Penentuan batas dari soal",
            "Contoh F(x) = 6x² pada [0, 2]",
        ],
        "Kerja oleh gaya berubah adalah integral gaya terhadap perpindahan. Batasnya diambil dari awal dan akhir "
        "perpindahan, bukan dari lamanya waktu.",
        "Pertama susun integrannya, lalu tentukan batasnya, kemudian hitung, misalnya F(x) = 6x².",
        "Contoh: gaya F(x) = 6x² pada [0, 2] menghasilkan kerja 16 J. Latihan: hitung kerja F(x) = 4x³ pada [0, 2].",
        "Pembahasan tidak membahas gaya yang berbalik arah; bentuk itu memerlukan pemecahan selang.",
        "Subbab ini memakai Subbab B dan menjadi rumus utama.",
        "Memakai batas waktu sebagai batas integral, sehingga hasilnya tidak bersatuan kerja.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 rumus kerja.",
    ),
    s(
        "Pemeriksaan hasil melalui gaya rata-rata",
        "Pembaca mampu memeriksa hasil kerja melalui gaya rata-rata, lalu menafsirkan selisihnya.",
        [
            "Gaya rata-rata sebagai pembanding",
            "Hasil kerja sebagai gaya rata-rata kali jarak",
            "Contoh gaya linear",
        ],
        "Kerja dapat diperiksa dengan mengalikan gaya rata-rata dengan jaraknya. Pada gaya linear, gaya rata-rata adalah "
        "nilai tengah kedua ujungnya.",
        "Pertama hitung gaya rata-ratanya, lalu kalikan dengan jaraknya, kemudian bandingkan dengan hasil integral, "
        "misalnya gaya linear.",
        "Contoh: gaya linear dari 0 N ke 20 N sepanjang 4 m memberi kerja 40 J. Latihan: periksa hasil untuk gaya linear "
        "dari 10 N ke 30 N sepanjang 5 m.",
        "Pembahasan tidak membahas pemeriksaan melalui grafik gaya; cara itu menjadi bahan Buku 13 Bab 1.",
        "Subbab ini memakai Subbab C dan menjadi pemeriksaan hasil.",
        "Memakai gaya terbesar sebagai gaya rata-rata, sehingga hasil pemeriksaannya terlalu besar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 gaya rata-rata.",
    ),
    s(
        "Kerja dengan arah gaya yang berubah",
        "Pembaca mampu menangani gaya yang arahnya berubah, lalu memecah integralnya dengan benar.",
        [
            "Gaya yang berbalik arah pada satu titik",
            "Pemecahan selang di titik itu",
            "Contoh gaya yang menahan lalu mendorong",
        ],
        "Gaya yang berbalik arah menuntut pemecahan selang, karena kerja pada setiap bagian dihitung dengan tanda yang "
        "sesuai arahnya. Penjumlahan langsung dapat saling menghapus.",
        "Pertama cari titik balik arahnya, lalu pecah integralnya, kemudian jumlahkan bagiannya, misalnya gaya yang "
        "menahan lalu mendorong.",
        "Contoh: gaya F(x) = x − 2 pada [0, 4] berbalik arah di x = 2 sehingga kerja totalnya nol. Latihan: hitung kerja "
        "F(x) = 2x − 4 pada [0, 4].",
        "Pembahasan tidak membahas gaya gesek; bentuk itu menjadi bahan pelajaran fisika.",
        "Subbab ini memakai Subbab C dan menjadi peringatan tanda.",
        "Menjumlahkan kerja bertanda tanpa memecah selang, sehingga hasilnya tidak sesuai pekerjaan nyata.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 arah gaya.",
    ),
    s(
        "Kasus batas: gaya yang hanya diketahui pada titik pengukuran",
        "Pembaca mampu menangani gaya yang hanya diketahui pada beberapa titik, lalu memilih pendekatan yang sesuai.",
        [
            "Gaya dari tabel pengukuran",
            "Pendekatan numerik untuk kerja",
            "Contoh lima titik pengukuran",
        ],
        "Gaya yang hanya diketahui pada beberapa titik tidak dapat diintegralkan secara eksak. Kerjanya ditaksir dengan "
        "aturan numerik, misalnya trapesium, dan ketelitiannya dinyatakan.",
        "Pertama susun tabel gayanya, lalu pilih aturan numeriknya, kemudian taksir kerjanya, misalnya lima titik "
        "pengukuran.",
        "Contoh: lima titik pengukuran pada jarak sama ditaksir dengan aturan trapesium. Latihan: taksir kerja dari empat "
        "titik dengan aturan yang sama.",
        "Pembahasan tidak membahas pencocokan kurva melalui regresi; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini menutup Bab 2 dan menjadi peringatan bagi Bab 20.",
        "Menganggap gaya di antara titik pengukuran sama dengan titik terdekat, sehingga taksirannya menyimpang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 gaya dari pengukuran.",
    ),
)

# -*- coding: utf-8 -*-
"""bab10_c01.py — Bab 1 Buku 10: Luas sebagai Batas Jumlah Gagasan Awal."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Luas sebagai Batas Jumlah: Gagasan Awal",
    "Bab pembuka ini menetapkan gagasan yang menopang seluruh buku: daerah yang bentuknya tidak dikenal "
    "didekati dengan potongan persegi panjang, lalu jumlahnya dirapatkan. Penekanannya pada gagasan, bukan "
    "pada perhitungan.",
    s(
        "Menaksir luas daerah di bawah kurva dengan persegi panjang",
        "Pembaca mampu menaksir luas daerah di bawah kurva dengan beberapa persegi panjang, lalu menjelaskan "
        "mengapa banyaknya potongan mengubah ketelitian taksiran.",
        [
            "Potongan tegak sebagai pendekatan daerah lengkung",
            "Lebar potongan dan jumlah potongan",
            "Contoh luas di bawah y = x² pada [0, 1] dengan empat potongan",
        ],
        "Daerah di bawah kurva dipecah menjadi potongan tegak yang tingginya diambil dari kurva. Jumlah luas "
        "potongan menjadi taksiran luas daerah, dan taksiran itu membaik ketika potongannya menyempit.",
        "Pertama bagi selang menjadi beberapa potongan, lalu hitung luas setiap potongan, kemudian jumlahkan, "
        "misalnya empat potongan selebar 0,25 di bawah y = x².",
        "Contoh: dengan empat potongan dan tinggi diambil dari ujung kiri, taksiran luas di bawah y = x² pada "
        "[0, 1] adalah 0,21875, sedangkan luas sebenarnya 1/3. Latihan: ulangi dengan delapan potongan.",
        "Pembahasan belum menetapkan definisi batas maupun notasi integral; keduanya dibahas pada Bab 2 dan "
        "Bab 3.",
        "Subbab ini memakai luas persegi panjang sekolah menengah dan menjadi dasar seluruh buku.",
        "Menganggap taksiran sama dengan luas sebenarnya, sehingga selisih akibat potongan tidak pernah "
        "diperiksa.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.1 masalah luas.",
    ),
    s(
        "Mengapa taksiran bawah dan atas mengapit luas",
        "Pembaca mampu menyusun taksiran bawah dan atas untuk satu daerah, lalu menjelaskan mengapa luas "
        "sebenarnya berada di antara keduanya.",
        [
            "Taksiran bawah dari tinggi terkecil setiap potongan",
            "Taksiran atas dari tinggi terbesar setiap potongan",
            "Contoh pengapitan pada y = x² di [0, 1]",
        ],
        "Pada fungsi yang naik, tinggi terkecil tiap potongan berada di ujung kiri dan tinggi terbesar di ujung "
        "kanan. Kedua pilihan itu menghasilkan dua taksiran yang mengapit luas sebenarnya.",
        "Pertama tentukan arah naik atau turun fungsinya, lalu pilih ujung untuk taksiran bawah dan atas, "
        "kemudian bandingkan keduanya, misalnya x² naik sehingga ujung kiri memberi taksiran bawah.",
        "Contoh: pada y = x² di [0, 1] dengan empat potongan, taksiran bawah 0,21875 dan taksiran atas 0,46875 "
        "mengapit 1/3. Latihan: tentukan kedua taksiran untuk lima potongan.",
        "Pembahasan tidak membahas fungsi yang tidak monoton; fungsi semacam itu dipecah lebih dahulu pada "
        "Subbab C.",
        "Subbab ini memakai Subbab A dan menjadi gagasan pengapitan pada Bab 3.",
        "Menganggap kedua taksiran selalu sama, sehingga pengapitan tidak dipakai untuk memeriksa hasil.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §5.1 taksiran bawah dan atas.",
    ),
    s(
        "Pengaruh penyempitan potongan pada selisih taksiran",
        "Pembaca mampu menunjukkan bahwa selisih taksiran bawah dan atas mengecil ketika potongan menyempit, "
        "lalu menafsirkan artinya.",
        [
            "Selisih taksiran sebagai ukuran ketelitian",
            "Penyempitan potongan dan penyusutan selisih",
            "Contoh selisih pada empat, delapan, dan enam belas potongan",
        ],
        "Selisih antara taksiran atas dan bawah menunjukkan seberapa jauh taksiran dapat menyimpang. Selisih itu "
        "menyusut ketika potongan menyempit, sehingga luas sebenarnya terkurung makin rapat.",
        "Pertama hitung kedua taksiran, lalu hitung selisihnya, kemudian ulangi dengan potongan lebih banyak, "
        "misalnya empat, delapan, dan enam belas potongan.",
        "Contoh: pada y = x² di [0, 1] selisih taksiran menyusut dari 0,25 pada empat potongan menjadi sekitar "
        "0,0625 pada enam belas potongan. Latihan: hitung selisih pada tiga puluh dua potongan.",
        "Pembahasan belum memberi rumus selisih secara umum; rumus itu muncul pada Bab 15 dan Bab 16.",
        "Subbab ini memakai Subbab B dan menjadi gagasan batas pada Bab 3.",
        "Menyimpulkan taksiran sudah tepat karena potongannya banyak, tanpa memeriksa selisih kedua taksiran.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §4.1 penyempitan potongan.",
    ),
    s(
        "Jarak tempuh sebagai jumlah potongan laju",
        "Pembaca mampu menaksir jarak tempuh dari grafik laju dengan potongan waktu, lalu menjelaskan kesamaan "
        "gagasannya dengan luas.",
        [
            "Laju konstan per potongan waktu sebagai pendekatan",
            "Kesamaan gagasan dengan luas di bawah kurva laju",
            "Contoh laju 2 m/det selama 5 detik",
        ],
        "Jarak tempuh pada laju yang berubah ditaksir dengan menganggap laju tetap pada setiap potongan waktu. "
        "Hasilnya sama bentuknya dengan luas di bawah grafik laju.",
        "Pertama bagi waktu menjadi potongan, lalu ambil satu nilai laju per potongan, kemudian jumlahkan hasil "
        "kalinya, misalnya laju 2 m/det selama 5 detik memberi 10 m.",
        "Contoh: laju 2 m/det yang tetap selama 5 detik menghasilkan jarak 10 m, dan laju yang naik linear "
        "memerlukan potongan lebih halus. Latihan: taksir jarak untuk laju 3t pada [0, 2].",
        "Pembahasan tidak membahas gerak dengan laju negatif; tanda laju dibahas pada Bab 13 dan Bab 14.",
        "Subbab ini memakai Subbab A dan menjadi jembatan ke tafsiran akumulasi Bab 9.",
        "Menjumlahkan laju tanpa mengalikannya dengan lebar waktu, sehingga satuannya menjadi laju, bukan jarak.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.1 masalah jarak.",
    ),
    s(
        "Kasus batas: daerah yang tidak dapat diukur dengan rumus sekolah",
        "Pembaca mampu menunjukkan daerah yang bentuknya tidak memiliki rumus luas sederhana, lalu menjelaskan "
        "mengapa pendekatan potongan tetap berguna.",
        [
            "Daerah dengan batas lengkung dan tidak beraturan",
            "Rumus sekolah yang tidak menjangkau bentuk semacam itu",
            "Contoh daerah di antara y = x² dan garis y = x",
        ],
        "Sebagian daerah tidak memiliki rumus luas dari geometri sekolah. Pendekatan potongan tetap dapat dipakai "
        "karena hanya menuntut tinggi fungsi, bukan bentuk daerah secara keseluruhan.",
        "Pertama tentukan batas daerahnya, lalu potong menurut arah yang sesuai, kemudian jumlahkan taksirannya, "
        "misalnya daerah antara x² dan x pada [0, 1].",
        "Contoh: daerah antara y = x² dan y = x pada [0, 1] memiliki luas 1/6, yang sulit diperoleh tanpa "
        "potongan. Latihan: taksir luas daerah antara y = x² dan y = x dengan empat potongan.",
        "Pembahasan tidak membahas luas antara dua kurva secara rinci; bentuk itu menjadi bahan Buku 13 Bab 1.",
        "Subbab ini menutup Bab 1 dan menjadi alasan keberadaan seluruh buku.",
        "Menyerah pada daerah lengkung karena tidak ada rumus sekolah, padahal pendekatan potongan tetap "
        "tersedia.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.1 daerah dengan "
        "batas lengkung.",
    ),
)

# -*- coding: utf-8 -*-
"""bab27_c17.py — Bab 17 Buku 27: Latihan Lintas Topik Permukaan dan Orientasi."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.8 latihan campuran."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.5 soal campuran."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Surfaces and Orientation*."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Permukaan, Orientasi, dan Dua Jalur",
    "Bab ini menyajikan soal yang menuntut pemilihan cepat antara permukaan penutup dan jalur parametrik.",
    "Tanpa soal permukaan tertutup; bentuk itu ada pada Buku 28 Bab 11.",
    s(
        "Soal pemilihan permukaan penutup",
        "Pembaca mampu memilih permukaan, lalu menjelaskan dasarnya pada soal cerita.",
        ["Kata kunci lintasan tertutup", "Permukaan datar sebagai pilihan", "Contoh dua soal cerita"],
        "Soal cerita dengan lintasan tertutup biasanya paling ringan diselesaikan melalui permukaan datar penutupnya. Pemilihan itu "
        "dijelaskan melalui bentuk lintasannya.",
        "Pertama baca soal ceritanya, lalu kenali bentuk lintasannya, kemudian pilih permukaan penutupnya, misalnya dua soal cerita.",
        "Contoh: soal tentang kawat melingkar pada bidang datar dipilih cakram datarnya. Latihan: pilih permukaan untuk kawat berbentuk "
        "segitiga ruang.",
        "Pembahasan tidak membahas soal dengan permukaan yang sudah ditentukan; bentuk itu dihitung langsung.",
        "Subbab ini memakai Subbab B Bab 5 dan Subbab A Bab 1.",
        "Memilih permukaan lengkung padahal cakram datar sudah memadai.",
        S1,
    ),
    s(
        "Soal orientasi dan tanda",
        "Pembaca mampu menetapkan orientasi, lalu menghitung hasil dengan tanda yang benar.",
        ["Normal sebagai penentu arah batas", "Penyesuaian tanda hasil", "Contoh normal ke bawah"],
        "Soal sering menetapkan arah normal yang berlawanan dengan pilihan awal sehingga tanda hasilnya perlu disesuaikan. Penetapan "
        "orientasi dijalankan sebelum integral dihitung.",
        "Pertama baca arah normal pada soalnya, lalu susun arah batasnya, kemudian sesuaikan tandanya, misalnya normal ke bawah.",
        "Contoh: normal ke bawah pada cakram mendatar membalik tanda hasil menjadi negatif. Latihan: sesuaikan hasil 4 untuk normal "
        "sebaliknya.",
        "Pembahasan tidak membahas soal tanpa arah normal; arah selalu dinyatakan.",
        "Subbab ini memakai Subbab B Bab 2 dan Subbab A.",
        "Mengabaikan arah normal pada soal sehingga tandanya berlawanan.",
        S2,
    ),
    s(
        "Soal jalur garis versus permukaan",
        "Pembaca mampu memilih jalur, lalu menghitung paling ringan.",
        ["Beban jalur garis per segmen", "Beban jalur permukaan", "Contoh lintasan banyak segmen"],
        "Soal dengan lintasan banyak segmen lebih ringan diselesaikan melalui jalur permukaan. Perbandingan beban itu menjadi dasar "
        "pemilihan jalur.",
        "Pertama nilai beban kedua jalur, lalu pilih yang lebih ringan, kemudian hitung, misalnya lintasan banyak segmen.",
        "Contoh: lintasan segi enam pada bidang miring lebih ringan dihitung melalui bidangnya. Latihan: pilih jalur untuk lintasan "
        "tiga segmen.",
        "Pembahasan tidak membahas penilaian beban secara kuantitatif; penilaian memakai bentuk aljabar.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 13.",
        "Memilih jalur garis meski segmennya banyak dan permukaannya sederhana.",
        S3,
    ),
    s(
        "Soal dengan dua besaran sekaligus",
        "Pembaca mampu memisahkan besaran, lalu menyusun jawaban terpisah.",
        ["Sirkulasi dan fluks ruang", "Perhitungan terpisah", "Contoh medan gabungan"],
        "Soal dengan dua besaran dijawab dengan menghitung keduanya secara terpisah. Pemisahan itu menjaga agar hasil tidak tertukar.",
        "Pertama hitung sirkulasinya, lalu fluksnya, kemudian susun jawabannya, misalnya medan gabungan.",
        "Contoh: medan ⟨x − y, x + y, 0⟩ memberi sirkulasi dan fluks berbeda pada cakram yang sama. Latihan: hitung keduanya untuk "
        "medan ⟨2x − y, x + 2y, 0⟩.",
        "Pembahasan tidak membahas fluks permukaan lengkung; bentuknya ada pada Buku 21 Bab 8.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 10.",
        "Menukar kedua hasil pada jawaban akhir.",
        S1,
    ),
    s(
        "Soal gabungan dan pemeriksaan menyeluruh",
        "Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa dengan tiga cara.",
        ["Pemeriksaan orientasi, syarat, dan besar", "Penyusunan langkah soal gabungan", "Contoh soal lengkap"],
        "Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui orientasi, syarat teorema, dan taksiran besar. "
        "Ketiga pemeriksaan itu menangkap kesalahan berbeda.",
        "Pertama susun langkahnya, lalu hitung, kemudian periksa ketiga hal itu, misalnya soal lengkap.",
        "Contoh: soal pada medan putar tegar dengan lintasan bersegmen memberi hasil yang lolos ketiga pemeriksaan. Latihan: selesaikan "
        "soal pada medan ⟨z, 0, 0⟩ dengan permukaan miring.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik.",
        "Melewati pemeriksaan syarat sehingga teorema dipakai pada permukaan yang salah.",
        S2,
    ),
)

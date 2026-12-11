# -*- coding: utf-8 -*-
"""bab35_c17.py — Bab 17 Buku 35: Tinjauan Terpadu PDB Orde Satu."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — First Order DE's*, ringkasan metode orde satu."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), ringkasan §4.1 sampai §4.5."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), ringkasan §9.1 sampai §9.5."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, peta metode dan pemeriksaan pada orde satu."

BAB = bab(
    "Tinjauan Terpadu PDB Orde Satu",
    "Bab ini menyatukan seluruh gagasan Buku 35 dalam satu peta: jenis persamaan, metode yang sesuai, dan pemeriksaan yang "
    "wajib dilakukan.",
    "Tinjauan bersifat ringkasan dan tidak menambah metode baru. Rincian tiap metode tetap berada pada bab asalnya.",
    s(
        "Peta jenis persamaan dan metodenya",
        "Pembaca mampu memetakan jenis persamaan orde satu ke metode penyelesaian yang sesuai.",
        ["Terpisah", "Linear", "Autonom", "Langsung"],
        "Persamaan terpisah diselesaikan dengan pemisahan peubah, persamaan linear dengan faktor pengintegral, persamaan "
        "autonom dengan pemisahan dan pembacaan keseimbangan, sedangkan bentuk y' = g(t) cukup diintegralkan langsung.",
        "Kenali bentuk persamaan, cocokkan dengan peta, pilih metode, lalu periksa hasilnya.",
        "Contoh: y' = ty terpisah, y' + 2y = 4 linear, dan y' = y(1 − y) autonom. Latihan: petakan empat persamaan pilihan.",
        "Pembahasan tidak menambah metode di luar yang telah dibahas; peta hanya merangkum.",
        "Subbab ini merangkum Bab 6 sampai Bab 13.",
        "Memakai faktor pengintegral pada persamaan yang cukup dipisah sehingga pekerjaannya berlipat.",
        S1,
    ),
    s(
        "Peta model dan besaran yang dituntaskan",
        "Pembaca mampu memetakan gejala nyata ke model yang telah dibahas.",
        ["Pertumbuhan dan peluruhan", "Pendinginan", "Pencampuran", "Gerak dengan hambatan"],
        "Pertumbuhan dan peluruhan memakai model sebanding besaran, pendinginan memakai selisih suhu, pencampuran memakai "
        "selisih masukan dan keluaran, sedangkan gerak dengan hambatan memakai selisih gaya berat dan gaya hambat.",
        "Kenali gejalanya, tentukan bentuk lajunya, susun model, lalu selesaikan dan tafsirkan.",
        "Contoh: suhu yang menurun mendekati suhu ruang menunjuk model pendinginan dengan keseimbangan di suhu ruang. Latihan: "
        "petakan empat gejala pilihan.",
        "Pembahasan tidak membahas gejala di luar empat kelompok itu; model lain berada di luar cakupan buku.",
        "Subbab ini merangkum Bab 3, Bab 4, dan Bab 10 sampai Bab 11.",
        "Memakai model pertumbuhan untuk gejala yang sebenarnya dibatasi daya tampung.",
        S2,
    ),
    s(
        "Peta pemeriksaan wajib",
        "Pembaca mampu menyusun pemeriksaan wajib bagi setiap jawaban.",
        ["Substitusi", "Syarat awal", "Selang berlaku", "Kewajaran"],
        "Setiap jawaban diperiksa dengan substitusi ke persamaan, pemenuhan syarat awal, penentuan selang berlaku, dan "
        "pemeriksaan kewajaran hasil terhadap model.",
        "Jalankan keempat pemeriksaan berurutan, catat hasilnya, lalu sajikan jawaban bersama selangnya.",
        "Contoh: jawaban y = 2 − e^{−2t} lolos keempat pemeriksaan untuk model y' + 2y = 4 dengan y(0) = 1. Latihan: terapkan "
        "pada satu jawaban pilihan.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan tangan dilatih.",
        "Subbab ini merangkum pemeriksaan solusi Bab 7 dan kesalahan umum Bab 14.",
        "Melewati pemeriksaan selang sehingga jawaban dipakai di luar batasnya.",
        S3,
    ),
    s(
        "Peta kesalahan yang paling sering",
        "Pembaca mampu mengenali kesalahan yang paling sering muncul dan gejalanya.",
        ["Gejala tanda", "Konstanta hilang", "Pembagi nol"],
        "Kesalahan tanda biasanya berasal dari tetapan laju atau faktor pengintegral, konstanta yang hilang berasal dari "
        "integrasi, dan solusi yang hilang berasal dari pembagian oleh nol saat memisah peubah.",
        "Catat gejala, cocokkan dengan jenis kesalahan, lalu periksa langkah yang bersangkutan.",
        "Contoh: jawaban yang menurun padahal modelnya menaik menandakan kesalahan tanda pada tetapan laju. Latihan: telusuri "
        "satu gejala pilihan.",
        "Pembahasan tidak membahas kesalahan di luar daftar itu; daftar dianggap sudah mewakili kasus lazim.",
        "Subbab ini merangkum kesalahan umum Bab 14 dan analisis dimensi Bab 15.",
        "Mengulang seluruh perhitungan tanpa memusatkan pemeriksaan pada langkah yang dicurigai.",
        S4,
    ),
    s(
        "Peta batas cakupan buku",
        "Pembaca mampu menjelaskan batas cakupan Buku 35 dan ke mana topik lanjutan berpindah.",
        ["Orde satu", "Orde tinggi", "Sistem", "Teori lanjut"],
        "Buku ini membatasi diri pada orde satu. Orde tinggi dibahas pada Buku 36, sistem pada Buku 37, sedangkan metode lanjut "
        "dan persamaan diferensial parsial berada di cabang Persamaan Diferensial.",
        "Periksa orde persamaan, tentukan buku yang sesuai, lalu lanjutkan ke pembahasan di sana.",
        "Contoh: y'' + y = 0 berada di luar cakupan buku ini dan dibahas pada Buku 36. Latihan: tentukan tempat bagi satu "
        "persamaan pilihan.",
        "Pembahasan tidak membahas isi buku lanjutan; hanya batasnya yang ditandai.",
        "Subbab ini menutup Bab 17 dan menyambung ke jembatan Bab 18.",
        "Memaksakan metode orde satu pada persamaan orde dua sehingga jawabannya tidak lengkap.",
        S1,
    ),
)

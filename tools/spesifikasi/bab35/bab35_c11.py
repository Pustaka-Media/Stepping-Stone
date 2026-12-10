# -*- coding: utf-8 -*-
"""bab35_c11.py — Bab 11 Buku 35: PDB dalam Model Fisika: Pendinginan dan Gerak."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 hukum pendinginan Newton."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 model pendinginan dan gerak dengan hambatan."
S3 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, contoh benda jatuh dengan hambatan udara."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, model pendinginan dan kecepatan batas."

BAB = bab(
    "PDB dalam Model Fisika: Pendinginan dan Gerak",
    "Bab ini memakai persamaan orde satu pada dua gejala fisika: pendinginan benda menuju suhu lingkungan dan gerak benda "
    "dengan hambatan udara.",
    "Model gerak dibatasi pada gerak satu dimensi dengan hambatan sebanding kecepatan. Gerak dua dimensi dan hambatan "
    "kuadratik tidak dibahas.",
    s(
        "Hukum pendinginan Newton",
        "Pembaca mampu memformulasikan dan menyelesaikan model pendinginan Newton.",
        ["Selisih suhu terhadap lingkungan", "Tetapan pendinginan", "Nilai keseimbangan"],
        "Hukum pendinginan Newton menyatakan laju penurunan suhu sebanding dengan selisih suhu benda terhadap suhu "
        "lingkungan. Modelnya menjadi linear orde satu dengan keseimbangan di suhu lingkungan.",
        "Tulis T' = −k(T − L), selesaikan dengan suhu awal, lalu tentukan tetapan k dari satu pengamatan.",
        "Benda bersuhu 90 derajat di lingkungan 20 derajat mencapai 70 derajat setelah 10 menit, memberi k = 0,03365 "
        "per menit. Latihan: hitung suhu pada menit ke-20.",
        "Pembahasan tidak membahas pendinginan dengan suhu lingkungan yang berubah; suhu lingkungan dianggap tetap.",
        "Subbab ini melanjutkan model peluruhan Bab 3 dan menjadi model fisika pertama.",
        "Memakai suhu benda, bukan selisih suhu, sehingga keseimbangannya bergeser ke nol.",
        S1,
    ),
    s(
        "Menentukan tetapan pendinginan dari data",
        "Pembaca mampu menentukan tetapan pendinginan dari dua pengamatan suhu.",
        ["Dua titik data", "Penyelesaian logaritma", "Pemeriksaan hasil"],
        "Tetapan pendinginan ditentukan dari dua pengamatan suhu pada waktu berbeda. Penyelesaiannya memakai logaritma dari "
        "nisbah selisih suhu.",
        "Tulis selisih suhu pada dua waktu, susun nisbahnya, ambil logaritmanya, lalu selesaikan tetapannya.",
        "Dari 90 ke 70 derajat dalam 10 menit dengan lingkungan 20 derajat diperoleh k = 0,03365 per menit. Latihan: "
        "tentukan k bila suhu mencapai 60 derajat dalam 15 menit.",
        "Pembahasan tidak membahas penaksiran tetapan dari banyak data; dua titik dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi cara menyesuaikan model dengan data.",
        "Mengambil logaritma suhu, bukan logaritma selisih suhu, sehingga tetapannya keliru.",
        S2,
    ),
    s(
        "Gerak jatuh dengan hambatan udara",
        "Pembaca mampu memformulasikan dan menyelesaikan model kecepatan benda jatuh dengan hambatan.",
        ["Gaya berat", "Hambatan sebanding kecepatan", "Kecepatan batas"],
        "Pada benda jatuh dengan hambatan sebanding kecepatan, model kecepatannya adalah v' = g − (k/m)v. Kecepatannya "
        "mendekati nilai tetap yang disebut kecepatan batas.",
        "Tulis model kecepatan, selesaikan dengan kecepatan awal, lalu hitung kecepatan batasnya.",
        "Dengan g = 9,8, k/m = 0,5, dan kecepatan awal nol diperoleh v = 19,6(1 − e^{−0,5t}) sehingga batasnya 19,6 "
        "meter per detik. Latihan: hitung kecepatan pada t = 2.",
        "Pembahasan tidak membahas hambatan kuadratik; hambatan linear dipakai sebagai pengantar.",
        "Subbab ini melanjutkan Subbab A dan menjadi model fisika kedua.",
        "Menganggap kecepatan bertambah tanpa batas padahal ada kecepatan batas.",
        S3,
    ),
    s(
        "Kecepatan batas dan waktu mendekatinya",
        "Pembaca mampu menafsirkan kecepatan batas dan waktu yang diperlukan untuk mendekatinya.",
        ["Nilai batas", "Pendekatan eksponensial", "Waktu praktis"],
        "Kecepatan batas adalah nilai kecepatan ketika percepatannya nol. Pendekatan ke nilai itu berlangsung eksponensial "
        "sehingga secara praktis tercapai setelah beberapa kali tetapan waktu.",
        "Hitung kecepatan batas dengan menyetel percepatan nol, lalu hitung waktu sampai kecepatan mencapai sebagian besar "
        "nilai batas itu.",
        "Pada v = 19,6(1 − e^{−0,5t}), kecepatan mencapai 90 persen batas pada t = 4,61 detik. Latihan: hitung waktu "
        "mencapai 99 persen batas.",
        "Pembahasan tidak membahas pengaruh massa terhadap waktu pendekatan secara terpisah; contoh memakai satu nilai.",
        "Subbab ini melanjutkan Subbab C dan menjadi tafsiran penting.",
        "Menyebut kecepatan batas tercapai pada waktu berhingga yang pasti.",
        S4,
    ),
    s(
        "Membandingkan model dengan dan tanpa hambatan",
        "Pembaca mampu membandingkan hasil model dengan dan tanpa hambatan udara.",
        ["Gerak tanpa hambatan", "Selisih jangka panjang", "Pemilihan model"],
        "Tanpa hambatan, kecepatan bertambah terus secara linear, sedangkan dengan hambatan kecepatannya mendekati batas. "
        "Pada jangka pendek keduanya hampir sama, tetapi jangka panjangnya sangat berbeda.",
        "Hitung kedua model pada beberapa waktu, bandingkan hasilnya, lalu pilih model yang sesuai keadaan.",
        "Setelah 10 detik model tanpa hambatan memberi 98 meter per detik, sedangkan model dengan hambatan hanya 19,5 "
        "meter per detik. Latihan: bandingkan keduanya pada t = 1.",
        "Pembahasan tidak membahas pemilihan model berdasarkan data; perbandingan nilai dipakai.",
        "Subbab ini menutup Bab 11 dan menyambung ke solusi implisit Bab 12.",
        "Memakai model tanpa hambatan untuk benda yang jatuh lama sehingga kecepatannya ditaksir terlalu besar.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab16_c07.py — Bab 7 Buku 16: Diferensial Total dan Pendekatan Perubahan Kecil."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Diferensial Total dan Pendekatan Perubahan Kecil",
    "Bab ini menyusun diferensial total sebagai perkiraan perubahan nilai ketika kedua peubah ikut berubah. "
    "Pendekatan ini memakai turunan parsial sebagai koefisien perubahan tiap peubah.",
    "Tanpa pembahasan diferensial orde dua dan tanpa analisis galat terperinci; galat dibahas pada Bab 8.",
    s(
        "Diferensial total sebagai jumlah dua suku",
        "Pembaca mampu menyusun diferensial total sebuah fungsi dua peubah, lalu menjelaskan arti tiap sukunya.",
        [
            "Bentuk dz = f_x dx + f_y dy",
            "Arti dx dan dy sebagai perubahan kecil",
            "Contoh z = x² + 3y",
        ],
        "Diferensial total dz adalah jumlah f_x dx dan f_y dy. Suku pertama menyatakan sumbangan perubahan x, dan suku "
        "kedua menyatakan sumbangan perubahan y.",
        "Pertama hitung kedua turunan parsial, lalu kalikan dengan perubahan kecil masing-masing peubah, kemudian "
        "jumlahkan, misalnya x² + 3y memberi dz = 2x dx + 3 dy.",
        "Contoh: z = x² + 3y memiliki dz = 2x dx + 3 dy, sehingga di (1, 2) dengan dx = 0,1 dan dy = 0,2 memberi 0,8. "
        "Latihan: susun dz dari z = x²y.",
        "Pembahasan tidak membahas diferensial pada fungsi tiga peubah; bentuk itu disinggung pada Bab 12.",
        "Subbab ini memakai turunan parsial Bab 3 dan pendekatan linear Buku 01 Bab 15.",
        "Menjumlahkan turunan parsial tanpa mengalikannya dengan perubahan peubah, sehingga satuannya tidak sesuai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 diferensial total.",
    ),
    s(
        "Menggunakan diferensial total untuk menaksir perubahan",
        "Pembaca mampu menaksir perubahan nilai fungsi dengan diferensial total, lalu membandingkannya dengan perubahan "
        "sebenarnya.",
        [
            "Penaksiran perubahan dari perubahan kecil peubah",
            "Perbandingan dengan nilai sebenarnya",
            "Contoh z = x²y dari (1, 2) ke (1,1; 2,1)",
        ],
        "Diferensial total menaksir perubahan nilai fungsi akibat perubahan kecil peubahnya. Taksiran itu dekat dengan "
        "perubahan sebenarnya bila perubahannya cukup kecil.",
        "Pertama hitung diferensial totalnya, lalu bandingkan dengan selisih nilai sebenarnya, kemudian simpulkan "
        "ketelitiannya, misalnya x²y berubah 0,541 dan taksirannya 0,5.",
        "Contoh: z = x²y dari (1, 2) ke (1,1; 2,1) berubah sebenarnya 0,541 dan taksiran diferensialnya 0,5. Latihan: "
        "taksir perubahan z = x + y² dari (1, 2) ke (1,05; 2,1).",
        "Pembahasan tidak membahas batas galat taksiran secara formal; perbandingan dengan nilai sebenarnya sudah cukup.",
        "Subbab ini memakai Subbab A dan pendekatan linear Buku 01 Bab 15.",
        "Memakai perubahan peubah yang terlalu besar, sehingga taksiran menyimpang jauh dari nilai sebenarnya.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 taksiran perubahan.",
    ),
    s(
        "Membedakan diferensial total dari turunan parsial",
        "Pembaca mampu membedakan diferensial total dari turunan parsial, lalu memilih alat yang sesuai untuk satu "
        "pertanyaan.",
        [
            "Turunan parsial untuk satu arah",
            "Diferensial total untuk perubahan gabungan",
            "Contoh z = x²y dengan satu dan dua peubah berubah",
        ],
        "Turunan parsial menjawab perubahan pada satu arah dengan peubah lain dikunci. Diferensial total menjawab "
        "perubahan gabungan ketika beberapa peubah berubah bersamaan.",
        "Pertama periksa berapa peubah yang berubah, lalu pilih alatnya, kemudian hitung, misalnya hanya x berubah memakai "
        "f_x dx, sedangkan keduanya memakai f_x dx + f_y dy.",
        "Contoh: z = x²y berubah 0,4 bila hanya x berubah 0,1, tetapi 0,5 bila x dan y berubah bersama. Latihan: hitung "
        "perubahan z = xy bila hanya y berubah 0,2 dari (2, 3).",
        "Pembahasan tidak membahas diferensial yang dinyatakan sebagai bentuk diferensial lanjutan; bentuk itu di luar "
        "cakupan.",
        "Subbab ini memakai Subbab A dan turunan parsial Bab 2.",
        "Memakai turunan parsial untuk soal dua peubah berubah, sehingga sumbangan peubah kedua hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 diferensial dan turunan "
        "parsial.",
    ),
    s(
        "Diferensial total untuk fungsi tiga peubah",
        "Pembaca mampu menyusun diferensial total fungsi tiga peubah, lalu menaksir perubahannya.",
        [
            "Bentuk dw = f_x dx + f_y dy + f_z dz",
            "Penaksiran dengan tiga sumbangan perubahan",
            "Contoh w = x + 2y + 3z",
        ],
        "Diferensial total fungsi tiga peubah menjumlahkan tiga suku, yaitu sumbangan perubahan x, y, dan z. Bentuknya "
        "merupakan perluasan langsung diferensial dua peubah.",
        "Pertama hitung ketiga turunan parsial, lalu kalikan dengan perubahan masing-masing, kemudian jumlahkan, misalnya "
        "x + 2y + 3z memberi dw = dx + 2 dy + 3 dz.",
        "Contoh: w = x + 2y + 3z dari (1, 1, 1) ke (1,1; 1,1; 1,1) berubah dengan taksiran 0,6. Latihan: susun dw dari "
        "w = xyz.",
        "Pembahasan tidak membahas diferensial fungsi lebih dari tiga peubah; perluasannya hanya disebut sebagai pola "
        "yang sama.",
        "Subbab ini memakai Subbab A dan fungsi tiga peubah Bab 12 Buku 15.",
        "Melupakan salah satu suku sehingga perubahan satu peubah tidak terhitung.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.4 diferensial tiga peubah.",
    ),
    s(
        "Kasus batas: perubahan besar dan taksiran yang menyimpang",
        "Pembaca mampu menentukan kapan taksiran diferensial menyimpang jauh, lalu menjelaskan sebabnya dari bentuk "
        "fungsinya.",
        [
            "Perubahan besar yang melanggar anggapan kecil",
            "Fungsi yang melengkung kuat",
            "Contoh z = x² dengan perubahan 1",
        ],
        "Taksiran diferensial menyimpang jauh bila perubahan peubahnya tidak lagi kecil atau fungsinya melengkung kuat. "
        "Dalam keadaan itu selisih nilai sebenarnya lebih besar daripada taksirannya.",
        "Pertama periksa besar perubahannya, lalu bandingkan taksiran dengan nilai sebenarnya, kemudian simpulkan "
        "ketelitiannya, misalnya x² dari 1 ke 2 berubah 3 tetapi taksirannya 2.",
        "Contoh: z = x² dari (1, 0) ke (2, 0) berubah sebenarnya 3, sedangkan taksiran diferensialnya 2. Latihan: "
        "bandingkan taksiran dan nilai sebenarnya untuk z = x³ dari 1 ke 2.",
        "Pembahasan tidak membahas suku koreksi orde kedua; koreksi itu hanya disebut sebagai penyebab penyimpangan.",
        "Subbab ini memakai Subbab B dan menutup rangkaian diferensial total.",
        "Memakai taksiran diferensial untuk perubahan besar tanpa memeriksa penyimpangannya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 batas taksiran diferensial.",
    ),
)

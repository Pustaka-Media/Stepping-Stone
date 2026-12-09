# -*- coding: utf-8 -*-
"""bab17_c04.py — Bab 4 Buku 17: Turunan Berarah Nol, Gradien Nol, dan Kondisi Stasioner."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.6 gradien nol."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.6 arah dengan laju nol."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.6 kondisi stasioner."

BAB = bab(
    "Turunan Berarah Nol, Gradien Nol, dan Kondisi Stasioner",
    "Bab ini menetapkan bahwa turunan berarah nol pada semua arah bersyarat gradien nol, lalu menafsirkan keadaan itu "
    "sebagai kandidat puncak, lembah, atau bidang datar. Latihan lawan contoh disertakan agar kesimpulan tidak "
    "berlebihan.",
    "Syarat utama bab ini adalah fungsi terdiferensialkan di titik yang diperiksa; tanpa syarat itu kesimpulannya tidak "
    "berlaku, dan jenis titiknya sendiri baru ditentukan pada Buku 18.",
    s(
        "Turunan berarah nol pada satu arah",
        "Pembaca mampu menentukan arah yang memberi turunan berarah nol, lalu menghubungkannya dengan arah tegak lurus "
        "gradien.",
        [
            "Arah tegak lurus gradien",
            "Turunan berarah nol pada arah itu",
            "Contoh ∇f = (3, 4) dengan arah (−0,8; 0,6)",
        ],
        "Turunan berarah bernilai nol pada arah yang tegak lurus gradien. Pada arah itu nilai fungsi tidak berubah "
        "sampai turunan kedua mulai berpengaruh.",
        "Pertama hitung gradiennya, lalu susun vektor tegak lurusnya dengan menukar komponen dan membalik satu tanda, "
        "kemudian hitung turunan berarahnya, misalnya (3, 4) memberi arah (−0,8; 0,6).",
        "Contoh: ∇f = (3, 4) memberi turunan berarah nol pada arah (−0,8; 0,6), sebagaimana dapat diperiksa dengan "
        "perkalian titiknya. Latihan: tentukan arah dengan turunan berarah nol bila ∇f = (1, 2).",
        "Pembahasan tidak membahas arah nol pada gradien nol; keadaan itu dibahas pada Subbab B.",
        "Subbab ini memakai turunan berarah Bab 3 dan vektor satuan Bab 1.",
        "Memakai arah sejajar gradien, sehingga turunan berarahnya justru bernilai terbesar.",
        S1,
    ),
    s(
        "Turunan berarah nol pada semua arah",
        "Pembaca mampu menyimpulkan bahwa turunan berarah nol pada semua arah hanya terjadi bila gradien nol, lalu "
        "menuliskannya sebagai syarat.",
        [
            "Perkalian titik yang nol untuk semua arah",
            "Kesimpulan gradien nol",
            "Contoh ∇f = (0, 0) di titik asal",
        ],
        "Bila turunan berarah nol untuk setiap arah, maka gradiennya harus nol. Sebaliknya, gradien nol membuat turunan "
        "berarah nol pada semua arah sekaligus.",
        "Pertama misalkan turunan berarah nol untuk arah sumbu, lalu untuk arah lainnya, kemudian simpulkan gradiennya "
        "nol, misalnya kedua komponen gradien harus nol.",
        "Contoh: f(x, y) = x² + y² memiliki gradien nol di titik asal, sehingga turunan berarahnya nol pada semua arah di "
        "sana. Latihan: periksa apakah gradien f(x, y) = x² + y² nol di titik (1, 0).",
        "Pembahasan tidak memakai bukti aljabar penuh; kesimpulan diperoleh dari arah sumbu dan syarat terdiferensialkan.",
        "Subbab ini memakai Subbab A dan gradien nol Bab 1 Subbab F.",
        "Menyimpulkan gradien nol dari turunan berarah nol pada satu arah saja, padahal arah lain belum diperiksa.",
        S2,
    ),
    s(
        "Kondisi stasioner dan tafsirnya",
        "Pembaca mampu menafsirkan kondisi stasioner sebagai kandidat puncak, lembah, atau bidang datar, lalu menyebutkan "
        "keterbatasannya.",
        [
            "Gradien nol sebagai syarat stasioner",
            "Kandidat puncak, lembah, atau titik pelana",
            "Contoh f(x, y) = x² + y² dan x² − y²",
        ],
        "Titik dengan gradien nol disebut titik stasioner. Titik itu hanya kandidat, karena dapat berupa puncak, lembah, "
        "titik pelana, atau bagian bidang yang datar.",
        "Pertama cari titik dengan gradien nol, lalu periksa bentuk permukaan di sekitarnya, kemudian simpulkan jenisnya, "
        "misalnya x² + y² memberi lembah dan x² − y² memberi pelana.",
        "Contoh: f(x, y) = x² + y² stasioner di titik asal dan berupa lembah, sedangkan x² − y² stasioner di titik asal "
        "dan berupa pelana. Latihan: sebutkan titik stasioner f(x, y) = x² + 4y².",
        "Pembahasan tidak menentukan jenis titik secara sistematis; penentuan itu menjadi bahan Bab 13 dan Buku 18.",
        "Subbab ini memakai Subbab B dan permukaan pelana Bab 9 Buku 15.",
        "Menyebut titik stasioner sebagai titik terendah tanpa memeriksa bentuk permukaannya.",
        S3,
    ),
    s(
        "Contoh lawan: gradien nol tetapi bukan ekstrem",
        "Pembaca mampu menunjukkan fungsi yang gradiennya nol di satu titik tetapi titik itu bukan ekstrem, lalu "
        "menjelaskan sebabnya.",
        [
            "Titik pelana sebagai lawan contoh",
            "Permukaan naik pada satu arah dan turun pada arah lain",
            "Contoh f(x, y) = x² − y²",
        ],
        "Gradien nol tidak menjamin titik itu puncak atau lembah. Fungsi x² − y² memiliki gradien nol di titik asal, "
        "tetapi permukaannya naik pada arah x dan turun pada arah y.",
        "Pertama periksa gradiennya, lalu periksa nilai fungsi pada dua arah, kemudian simpulkan bahwa titik itu bukan "
        "ekstrem, misalnya x² − y² memberi 1 dan −1 di sekitar titik asal.",
        "Contoh: f(x, y) = x² − y² memiliki ∇f = (0, 0) di titik asal, tetapi f(1, 0) = 1 dan f(0, 1) = −1 sehingga titik "
        "asal bukan ekstrem. Latihan: periksa titik asal pada f(x, y) = xy.",
        "Pembahasan tidak membahas fungsi yang memiliki garis titik stasioner; seluruh contoh memiliki satu titik "
        "stasioner terisolasi.",
        "Subbab ini memakai Subbab C dan turunan kedua Buku 16 Bab 18.",
        "Menyimpulkan titik stasioner sebagai ekstrem karena gradiennya nol, tanpa memeriksa arah lain.",
        S1,
    ),
    s(
        "Kasus batas: gradien nol di sepanjang garis",
        "Pembaca mampu mengenali gradien nol di sepanjang garis, lalu menjelaskan arti permukaan yang datar di daerah itu.",
        [
            "Gradien nol pada seluruh garis",
            "Permukaan datar pada satu arah",
            "Contoh f(x, y) = y²",
        ],
        "Sebagian fungsi memiliki gradien nol di sepanjang garis, bukan hanya di satu titik. Permukaannya datar pada satu "
        "arah dan melengkung pada arah lain.",
        "Pertama cari titik dengan gradien nol, lalu periksa apakah himpunannya berupa garis, kemudian tafsirkan "
        "permukaannya, misalnya y² memberi garis y = 0.",
        "Contoh: f(x, y) = y² memiliki gradien (0, 2y) yang nol di sepanjang garis y = 0, dan permukaannya datar pada arah "
        "x. Latihan: cari himpunan gradien nol pada f(x, y) = x².",
        "Pembahasan tidak membahas klasifikasi himpunan stasioner yang lebih rumit; pembahasan dibatasi pada titik dan "
        "garis.",
        "Subbab ini memakai Subbab C dan menutup rangkaian kondisi stasioner.",
        "Menganggap himpunan gradien nol selalu satu titik, sehingga garis stasioner terlewat.",
        S2,
    ),
)

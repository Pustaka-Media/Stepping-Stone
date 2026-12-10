# -*- coding: utf-8 -*-
"""bab13_c10.py — Bab 10 Buku 13: Luas Daerah pada Kurva Parametrik dan Polar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Luas Daerah pada Kurva Parametrik dan Polar",
    "Bab ini menghitung luas daerah yang batasnya bukan grafik fungsi biasa. Bentuk integralnya berubah, tetapi gagasan "
    "penjumlahan potongan tetap sama.",
    s(
        "Luas daerah di bawah kurva parametrik",
        "Pembaca mampu menyusun integral luas untuk kurva parametrik, lalu menjelaskan perubahan diferensialnya.",
        [
            "Perubahan dx menjadi x′(t) dt",
            "Tanda hasil dan arah penelusuran",
            "Contoh (t, t²) pada [0, 1]",
        ],
        "Luas di bawah kurva parametrik dihitung dengan mengganti dx oleh x′(t) dt. Arah penelusuran menentukan tanda "
        "hasilnya, sehingga batasnya harus disusun menaik.",
        "Pertama tentukan parametrisasinya, lalu ganti diferensialnya, kemudian integralkan, misalnya (t, t²).",
        "Contoh: luas di bawah (t, t²) pada [0, 1] adalah 1/3, sama dengan luas di bawah y = x². Latihan: hitung luas di "
        "bawah (t², t) pada [0, 1].",
        "Pembahasan tidak membahas daerah yang batasnya menelusuri kurva tertutup; bentuk itu dibahas pada Subbab D.",
        "Subbab ini memakai Bab 8 Subbab A dan Buku 10 Bab 1.",
        "Menukar arah batas tanpa menyesuaikan tanda, sehingga luasnya menjadi negatif.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.2 luas parametrik.",
    ),
    s(
        "Luas daerah pada koordinat polar",
        "Pembaca mampu menyusun rumus luas daerah polar, lalu menjelaskan asal faktor setengah.",
        [
            "A = ½∫r² dθ",
            "Potongan berupa juring kecil",
            "Contoh r = 2 pada satu putaran",
        ],
        "Daerah polar dipecah menjadi juring kecil dengan luas ½r² dθ. Faktor setengah berasal dari rumus luas segitiga "
        "juring, bukan dari kesepakatan.",
        "Pertama tentukan r sebagai fungsi θ, lalu susun integrannya, kemudian integralkan pada batas sudutnya, misalnya "
        "r = 2.",
        "Contoh: luas daerah r = 2 pada satu putaran adalah 4π. Latihan: hitung luas daerah r = 3 pada satu putaran.",
        "Pembahasan tidak membahas daerah yang dibatasi dua kurva polar; bentuk itu dibahas pada Subbab C.",
        "Subbab ini memakai Subbab A dan Bab 8 Subbab C.",
        "Menghilangkan faktor setengah, sehingga luasnya menjadi dua kali lipat.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 luas polar.",
    ),
    s(
        "Daerah yang dibatasi dua kurva polar",
        "Pembaca mampu menghitung luas daerah antara dua kurva polar, lalu menentukan batasnya dari titik potong.",
        [
            "Selisih dua juring",
            "Batas dari titik potong kurva polar",
            "Contoh r = 1 dan r = 2 cos θ",
        ],
        "Luas daerah antara dua kurva polar adalah selisih dua integral juring. Batasnya ditentukan oleh titik potong "
        "kedua kurva itu.",
        "Pertama cari titik potongnya, lalu susun selisih integrannya, kemudian hitung, misalnya r = 1 dan r = 2 cos θ.",
        "Contoh: daerah di dalam r = 1 dan di luar r = 2 cos θ memerlukan batas dari titik potong keduanya. Latihan: "
        "tentukan titik potong r = 2 dan r = 2 sin θ.",
        "Pembahasan tidak membahas daerah yang batasnya berganti kurva lebih dari sekali; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab B dan Bab 1 Subbab B.",
        "Memakai batas 0 sampai 2π pada daerah yang hanya menutup di sebagian putaran.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.3 luas antara kurva polar.",
    ),
    s(
        "Luas daerah yang ditelusuri kurva tertutup",
        "Pembaca mampu menghitung luas daerah yang ditelusuri kurva tertutup parametrik, lalu memeriksa tandanya.",
        [
            "Penelusuran berlawanan arah jarum jam",
            "Tanda hasil dan orientasi",
            "Contoh elips (2 cos t, sin t)",
        ],
        "Kurva tertutup yang ditelusuri berlawanan arah jarum jam memberi luas bertanda positif. Arah sebaliknya memberi "
        "tanda negatif dengan besar yang sama.",
        "Pertama periksa arah penelusurannya, lalu susun integralnya, kemudian periksa tandanya, misalnya elips.",
        "Contoh: elips (2 cos t, sin t) pada satu putaran memiliki luas 2π. Latihan: hitung luas elips (3 cos t, 2 sin t).",
        "Pembahasan tidak membahas rumus luas melalui integral garis; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan B dan menjadi pemeriksaan tanda.",
        "Mengabaikan orientasi penelusuran, sehingga luas yang dilaporkan bertanda negatif.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §7.4 luas kurva tertutup.",
    ),
    s(
        "Kasus batas: daerah yang sebagian batasnya bukan kurva polar",
        "Pembaca mampu menangani daerah yang batasnya bercampur, lalu memecahnya menjadi bagian polar dan bagian "
        "kartesius.",
        [
            "Contoh daerah di dalam lingkaran dan di bawah garis",
            "Pemecahan menjadi dua bagian",
            "Penjumlahan luas kedua bagian",
        ],
        "Daerah dengan batas bercampur tidak dapat dihitung dengan satu rumus. Bagiannya dipecah menurut jenis batasnya, "
        "lalu luas setiap bagian dijumlahkan.",
        "Pertama pecah daerahnya, lalu hitung setiap bagian dengan rumusnya, kemudian jumlahkan, misalnya daerah di dalam "
        "lingkaran dan di bawah garis.",
        "Contoh: daerah di dalam r = 2 dan di bawah y = 1 dipecah menjadi bagian polar dan bagian kartesius. Latihan: "
        "tentukan bagian-bagian untuk daerah di dalam r = 1 dan di atas sumbu x.",
        "Pembahasan tidak membahas pemecahan lebih dari dua bagian; polanya sama dan diulang.",
        "Subbab ini menutup Bab 10 dan menjadi peringatan bagi Bab 16.",
        "Memakai satu rumus untuk batas bercampur, sehingga sebagian daerah tidak terhitung.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.4 batas bercampur.",
    ),
)

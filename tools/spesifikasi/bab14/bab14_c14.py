# -*- coding: utf-8 -*-
"""bab14_c14.py — Bab 14 Buku 14: Kerja Memompa dan Pemilihan Sumbu Acuan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Kerja Memompa dan Pemilihan Sumbu Acuan",
    "Bab ini membahas satu keputusan yang paling sering menimbulkan kekeliruan: penempatan sumbu acuan. Letak sumbu "
    "mengubah bentuk fungsi jarak angkat, tetapi tidak mengubah hasil akhirnya bila disusun dengan benar.",
    s(
        "Dua pilihan sumbu acuan",
        "Pembaca mampu memilih sumbu acuan pada perhitungan kerja memompa, lalu menjelaskan akibatnya pada fungsi jarak.",
        [
            "Sumbu di dasar tangki",
            "Sumbu di permukaan atas tangki",
            "Contoh tangki silinder setinggi 4 m",
        ],
        "Sumbu acuan dapat diletakkan di dasar atau di permukaan atas tangki. Kedua pilihan memberi bentuk fungsi jarak yang "
        "berbeda, tetapi hasil integralnya sama bila batasnya disesuaikan.",
        "Pertama pilih sumbu acuannya, lalu susun jarak angkatnya, kemudian tentukan batasnya, misalnya tangki setinggi "
        "4 m.",
        "Contoh: dengan sumbu di dasar, jarak angkatnya 4 − y, sedangkan dengan sumbu di permukaan atas, jarak angkatnya y. "
        "Latihan: tentukan kedua bentuk untuk tangki setinggi 6 m.",
        "Pembahasan tidak membahas sumbu acuan di luar tangki; bentuk itu hanya menggeser fungsi jaraknya.",
        "Subbab ini memakai Bab 13 Subbab B dan menjadi pokok bab ini.",
        "Mencampur sumbu acuan dengan batas integral, sehingga jarak angkatnya menjadi negatif.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 pilihan sumbu acuan.",
    ),
    s(
        "Kesetaraan hasil pada dua sumbu",
        "Pembaca mampu menunjukkan kesetaraan hasil pada dua pilihan sumbu, lalu memeriksa perhitungannya.",
        [
            "Bentuk integral pada kedua pilihan",
            "Pemeriksaan numerik sebagai bukti",
            "Contoh tangki silinder",
        ],
        "Kedua pilihan sumbu memberi hasil yang sama karena keduanya hanya mengganti peubah. Pemeriksaan numerik pada satu "
        "kasus sederhana memperlihatkan kesetaraan itu.",
        "Pertama hitung dengan sumbu di dasar, lalu hitung dengan sumbu di atas, kemudian bandingkan hasilnya, misalnya "
        "tangki silinder.",
        "Contoh: tangki silinder berjari-jari 1 m dan tinggi 4 m memberi kerja sekitar 246.301 joule pada kedua pilihan "
        "sumbu. Latihan: bandingkan kedua pilihan pada tangki berjari-jari 2 m dan tinggi 3 m.",
        "Pembahasan tidak membahas pembuktian formal kesetaraan; kesetaraan itu dipakai sebagai sifat.",
        "Subbab ini memakai Subbab A dan Bab 13 Subbab B.",
        "Menyimpulkan salah satu pilihan salah karena bentuk integralnya berbeda.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 kesetaraan sumbu.",
    ),
    s(
        "Sumbu acuan pada tangki yang tertanam",
        "Pembaca mampu menangani tangki yang tertanam di bawah permukaan tanah, lalu memilih sumbu yang paling sederhana.",
        [
            "Permukaan tanah sebagai acuan alami",
            "Kedalaman sebagai peubah",
            "Contoh tangki tertanam 2 m",
        ],
        "Tangki yang tertanam memakai permukaan tanah sebagai acuan alami, sehingga jarak angkatnya adalah kedalaman. Pilihan "
        "itu menghindari jarak tetap yang harus ditambahkan kemudian.",
        "Pertama tetapkan permukaan tanahnya, lalu susun jarak angkatnya, kemudian integralkan, misalnya tangki tertanam "
        "2 m.",
        "Contoh: tangki silinder berjari-jari 1 m dan tinggi 4 m yang tertanam 2 m memerlukan jarak angkat dari 2 m sampai "
        "6 m. Latihan: tentukan jarak angkat untuk tangki tertanam 3 m.",
        "Pembahasan tidak membahas tanah yang tidak rata; bentuk itu memerlukan acuan tersendiri.",
        "Subbab ini memakai Subbab A dan menjadi penerapan acuan.",
        "Memakai dasar tangki sebagai acuan lalu menambahkan kedalaman secara terpisah, sehingga jaraknya terhitung dua kali.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 tangki tertanam.",
    ),
    s(
        "Memeriksa jarak angkat pada beberapa titik",
        "Pembaca mampu memeriksa fungsi jarak angkat pada beberapa titik, lalu menangkap kekeliruan tanda lebih awal.",
        [
            "Pemeriksaan di dasar dan di permukaan",
            "Jarak harus tidak negatif pada seluruh selang",
            "Contoh jarak angkat 4 − y",
        ],
        "Fungsi jarak angkat dapat diperiksa pada dua titik, yaitu dasar dan permukaan tangki. Jarak yang negatif pada salah "
        "satu titik menandakan sumbu acuan yang tertukar.",
        "Pertama uji di dasar tangki, lalu uji di permukaan atas, kemudian periksa tandanya, misalnya jarak 4 − y.",
        "Contoh: jarak angkat 4 − y bernilai 4 pada dasar dan 0 pada permukaan atas, sehingga tidak negatif. Latihan: periksa "
        "jarak angkat y − 1 pada tangki setinggi 4 m.",
        "Pembahasan tidak membahas pemeriksaan melalui grafik; dua titik uji sudah cukup untuk menangkap kekeliruan tanda.",
        "Subbab ini memakai Subbab A dan B dan menjadi pemeriksaan cepat.",
        "Melewati pemeriksaan tanda, sehingga jarak negatif di sebagian selang tidak terdeteksi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 pemeriksaan jarak angkat.",
    ),
    s(
        "Kasus batas: sumbu acuan yang membuat integrannya rumit",
        "Pembaca mampu mengenali sumbu acuan yang membuat integrannya rumit, lalu memilih sumbu lain yang lebih sederhana.",
        [
            "Integran rumit akibat pilihan acuan",
            "Pemilihan acuan yang meringkas bentuk",
            "Contoh tangki dengan penampang berubah",
        ],
        "Pilihan sumbu acuan memengaruhi kerumitan integrannya, walaupun hasil akhirnya sama. Acuan yang membuat luas lapisan "
        "dan jarak angkat sederhana dipilih lebih dahulu.",
        "Pertama susun integrannya pada satu acuan, lalu bandingkan dengan acuan lain, kemudian pilih yang sederhana, "
        "misalnya tangki berpenampang berubah.",
        "Contoh: pada tangki kerucut, acuan di puncak membuat jari-jari lapisan sebanding ketinggian sehingga integrannya "
        "lebih ringkas. Latihan: bandingkan kedua acuan pada tangki berpenampang setengah bola.",
        "Pembahasan tidak membahas pemilihan acuan melalui perangkat lunak; pilihan tetap dibuat oleh perancang soal.",
        "Subbab ini menutup Bab 14 dan menjadi jembatan ke Bab 15.",
        "Mempertahankan acuan yang membuat integrannya rumit hanya karena sudah terlanjur dipakai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 acuan yang meringkas.",
    ),
)

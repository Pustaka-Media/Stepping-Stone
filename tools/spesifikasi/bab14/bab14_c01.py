# -*- coding: utf-8 -*-
"""bab14_c01.py — Bab 1 Buku 14: Pengantar Besaran Kumulatif."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pengantar Besaran Kumulatif: Dari Laju Menuju Total",
    "Buku ini mengubah laju menjadi total, dan total menjadi besaran fisis. Bab pembuka menetapkan pola itu pada besaran "
    "sederhana sebelum masuk ke kerja, massa, dan nilai rata-rata.",
    s(
        "Pola laju menjadi total",
        "Pembaca mampu menjelaskan pola laju menjadi total, lalu menerapkannya pada satu besaran sederhana.",
        [
            "Laju sebagai integran",
            "Total sebagai integral pada selang",
            "Contoh laju 3 liter per menit selama 4 menit",
        ],
        "Besaran kumulatif dihitung dengan menjumlahkan laju pada setiap potongan waktu. Jumlah itulah integral laju pada "
        "selang yang bersangkutan.",
        "Pertama kenali lajunya, lalu tentukan selangnya, kemudian integralkan, misalnya 3 liter per menit selama empat "
        "menit.",
        "Contoh: laju tetap 3 liter per menit selama 4 menit menghasilkan total 12 liter. Latihan: hitung total laju 2,5 "
        "liter per menit selama 6 menit.",
        "Pembahasan tidak membahas laju yang berubah secara acak; bentuk itu memerlukan model statistik.",
        "Subbab ini memakai Buku 10 Bab 9 dan menjadi pola dasar buku ini.",
        "Mengalikan laju pada satu saat dengan seluruh selang, padahal lajunya berubah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 besaran kumulatif.",
    ),
    s(
        "Satuan hasil integral besaran fisis",
        "Pembaca mampu memeriksa satuan hasil integral besaran fisis, lalu menemukan sumber ketidaksesuaiannya.",
        [
            "Satuan integran dikali satuan diferensial",
            "Contoh gaya kali jarak menjadi kerja",
            "Pemeriksaan satuan sebelum pelaporan",
        ],
        "Satuan hasil integral adalah hasil kali satuan integran dan satuan diferensial. Pemeriksaan itu menangkap "
        "kekeliruan konversi sebelum angkanya dilaporkan.",
        "Pertama periksa satuan integrannya, lalu satuan diferensialnya, kemudian kalikan, misalnya gaya kali jarak.",
        "Contoh: gaya 5 newton sepanjang 3 meter menghasilkan kerja 15 joule. Latihan: tentukan satuan hasil untuk "
        "kepadatan kali panjang.",
        "Pembahasan tidak membahas sistem satuan non-SI; konversinya mengikuti faktor baku.",
        "Subbab ini memakai Subbab A dan menjadi keterampilan satuan.",
        "Melaporkan hasil tanpa satuan, sehingga angkanya tidak dapat ditafsirkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.4 satuan besaran.",
    ),
    s(
        "Gagasan potongan pada besaran fisis",
        "Pembaca mampu menjelaskan gagasan potongan pada besaran fisis, lalu menyusun integralnya dari potongan itu.",
        [
            "Potongan kecil dengan besar sumbangan sendiri",
            "Penjumlahan potongan menjadi integral",
            "Contoh potongan air pada tangki",
        ],
        "Besaran fisis dibangun dari potongan kecil yang masing-masing memberi sumbangan. Penjumlahan sumbangan itu "
        "menjadi integral, dan batasnya mengikuti bentuk bendanya.",
        "Pertama bagi bendanya menjadi potongan, lalu hitung sumbangan setiap potongan, kemudian jumlahkan, misalnya "
        "potongan air pada tangki.",
        "Contoh: setiap lapisan air pada tangki memberi sumbangan kerja sebesar beratnya dikali jarak angkatnya. Latihan: "
        "susun sumbangan potongan pada kawat bermassa.",
        "Pembahasan tidak membahas potongan yang tidak seragam arahnya; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab A dan menjadi gagasan pokok buku ini.",
        "Menjumlahkan potongan tanpa memperhatikan bahwa sumbangannya berbeda-beda.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.4 potongan besaran.",
    ),
    s(
        "Membaca besaran dari soal cerita",
        "Pembaca mampu memilah laju, selang, dan satuan pada soal cerita, lalu menyusun integral yang sesuai.",
        [
            "Pemisahan laju dan selang pada cerita",
            "Satuan yang menyertai setiap besaran",
            "Contoh aliran air dan kawat bermassa",
        ],
        "Soal cerita besaran kumulatif memuat tiga hal: laju, selang, dan satuan. Ketiganya harus dipisahkan sebelum "
        "integral disusun, karena kekeliruan pada salah satunya mengubah hasil secara menyeluruh.",
        "Pertama tandai lajunya, lalu tandai selangnya, kemudian periksa satuannya, misalnya aliran air pada tangki.",
        "Contoh: aliran 4 liter per menit selama 5 menit menghasilkan 20 liter. Latihan: baca soal massa kawat dengan "
        "kepadatan 2 gram per sentimeter.",
        "Pembahasan tidak membahas soal dengan data yang tidak lengkap; bentuk itu memerlukan asumsi yang dinyatakan.",
        "Subbab ini memakai Subbab A dan C dan menjadi keterampilan pembacaan soal.",
        "Menukar laju dengan total pada pembacaan soal, sehingga integralnya disusun dari besaran yang salah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.4 membaca soal besaran.",
    ),
    s(
        "Batas cakupan buku ini",
        "Pembaca mampu menyebutkan batas cakupan buku ini, lalu mengarahkan persoalan di luarnya ke buku yang sesuai.",
        [
            "Kerja, massa, pusat massa, dan nilai rata-rata",
            "Probabilitas bukan cakupan buku ini",
            "Geometri murni menjadi milik Buku 13",
        ],
        "Buku ini membahas kerja, massa, pusat massa, dan nilai rata-rata pada satu peubah. Probabilitas menjadi bahan "
        "cabang tersendiri, sedangkan geometri murni sudah dibahas pada Buku 13.",
        "Pertama kenali besarannya, lalu pilih buku yang sesuai, kemudian lanjutkan, misalnya nilai rata-rata.",
        "Contoh: nilai rata-rata fungsi dibahas di sini, sedangkan nilai harapan sebaran dibahas pada cabang "
        "Probabilitas. Latihan: tentukan buku untuk volume benda putar.",
        "Pembahasan tidak membahas besaran multivariabel; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini menutup Bab 1 dan menetapkan batas cakupan buku.",
        "Mencari pembahasan probabilitas di buku ini, sehingga waktu terpakai pada bagian yang disediakan cabang lain.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 batas cakupan besaran.",
    ),
)

# -*- coding: utf-8 -*-
"""bab22_c08.py — Bab 8 Buku 22: Membaca Medan dari Persamaan dan Gambar."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.1 membaca medan."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.1 menerjemahkan medan."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: Reading Vector Fields*."

BAB = bab(
    "Membaca Medan dari Persamaan dan Gambar",
    "Bab ini melatih menerjemahkan persamaan medan menjadi gambar dan sebaliknya.",
    "Tanpa penggambaran berskala presisi; gambar dipakai sebagai alat baca, bukan hasil akhir.",
    s(
        "Dari persamaan ke gambar",
        "Pembaca mampu menerjemahkan persamaan medan menjadi sketsa, lalu menjelaskan pola yang muncul.",
        ["Tanda komponen menentukan arah panah", "Besar komponen menentukan panjang", "Contoh F = ⟨y, 0⟩"],
        "Persamaan medan dibaca komponen demi komponen: tanda menentukan arah, besar menentukan panjang. Pola keseluruhan muncul "
        "dari perubahan tanda itu.",
        "Pertama periksa tanda komponen pada tiap kuadran, lalu tentukan arahnya, kemudian gambar beberapa panah wakil, misalnya "
        "F = ⟨y, 0⟩.",
        "Contoh: F = ⟨y, 0⟩ mengarah ke kanan pada y positif dan ke kiri pada y negatif. Latihan: sketsa medan F = ⟨0, x⟩.",
        "Pembahasan tidak membahas medan dengan komponen trigonometri rumit; contoh memakai komponen polinomial sederhana.",
        "Subbab ini memakai komponen medan Bab 5 dan panah medan Bab 7.",
        "Membaca komponen pertama sebagai arah vertikal, sehingga seluruh gambar terputar.",
        S1,
    ),
    s(
        "Dari gambar ke persamaan",
        "Pembaca mampu menyusun persamaan dari gambar, lalu memeriksanya pada dua titik uji.",
        ["Penentuan tanda tiap komponen", "Penentuan besar relatif", "Contoh medan yang mengarah menjauhi asal"],
        "Gambar medan diterjemahkan dengan menuliskan tanda dan besar relatif komponennya. Pemeriksaan pada dua titik uji "
        "memastikan persamaan yang disusun sesuai gambar.",
        "Pertama amati arah panah pada satu titik, lalu susun komponennya, kemudian uji pada titik kedua, misalnya medan yang "
        "menjauhi titik asal.",
        "Contoh: panah yang menjauhi titik asal dengan panjang sebanding jarak memberi F = ⟨x, y⟩. Latihan: susun persamaan bagi "
        "medan yang mendekati titik asal.",
        "Pembahasan tidak membahas pencocokan kurva dengan banyak parameter; bentuk yang dicari selalu sederhana.",
        "Subbab ini memakai Subbab A dan tafsir radial Bab 13.",
        "Menyimpulkan persamaan dari satu titik saja, sehingga tanda pada kuadran lain terlewat.",
        S2,
    ),
    s(
        "Membaca medan pada garis dan lingkaran uji",
        "Pembaca mampu memakai garis dan lingkaran uji, lalu memeriksa keseragaman medan di sepanjangnya.",
        ["Garis uji sejajar sumbu", "Lingkaran uji berpusat di asal", "Contoh medan dengan nilai tetap pada lingkaran"],
        "Medan dibaca lebih cepat dengan menelusuri garis uji sejajar sumbu atau lingkaran berpusat di titik asal. Nilai yang "
        "tetap pada lingkaran uji menandakan medan bergantung jari-jari saja.",
        "Pertama pilih garis atau lingkaran ujinya, lalu hitung medan di beberapa titik, kemudian simpulkan ketergantungannya, "
        "misalnya medan yang tetap pada lingkaran.",
        "Contoh: F = ⟨−y, x⟩ bernilai tetap sepanjang lingkaran berjari-jari tetap. Latihan: periksa F = ⟨x, y⟩ pada lingkaran "
        "berjari-jari 2.",
        "Pembahasan tidak membahas medan dengan simetri lipat tinggi; uji dibatasi garis dan lingkaran.",
        "Subbab ini memakai Subbab A dan tafsir radial Bab 5.",
        "Menyimpulkan medan seragam dari dua titik pada satu garis uji saja.",
        S3,
    ),
    s(
        "Kesalahan membaca arah pada sumbu",
        "Pembaca mampu memeriksa arah medan pada sumbu, lalu menghindari penafsiran yang keliru di titik nol.",
        ["Nilai medan pada sumbu koordinat", "Titik tempat salah satu komponen nol", "Contoh F = ⟨y, x⟩ pada sumbu x"],
        "Pada sumbu koordinat, salah satu komponen medan dapat bernilai nol sehingga arah panahnya tampak datar. Keadaan itu "
        "bukan berarti medan seluruhnya mendatar.",
        "Pertama hitung medan pada sumbu, lalu bandingkan dengan titik di sekitarnya, kemudian simpulkan arah umumnya, misalnya "
        "F = ⟨y, x⟩ pada sumbu x.",
        "Contoh: F = ⟨y, x⟩ pada sumbu x bernilai ⟨0, x⟩ sehingga panahnya tegak, bukan mendatar. Latihan: periksa medan itu pada "
        "sumbu y.",
        "Pembahasan tidak membahas medan yang benar-benar lenyap pada seluruh sumbu; contohnya dibatasi pada satu komponen nol.",
        "Subbab ini memakai Subbab A dan Subbab C Bab 7.",
        "Menganggap arah medan pada sumbu berlaku untuk seluruh kuadran.",
        S1,
    ),
    s(
        "Kasus batas: dua persamaan dengan gambar serupa",
        "Pembaca mampu membedakan dua medan bergambar serupa, lalu memilih titik pembeda yang tepat.",
        ["Perbedaan yang hanya tampak pada kuadran tertentu", "Pemilihan titik pembeda", "Contoh F = ⟨x, y⟩ dan F = ⟨x, −y⟩"],
        "Sebagian medan menghasilkan gambar yang mirip pada satu kuadran tetapi berbeda pada kuadran lain. Titik pembeda dipilih "
        "di kuadran tempat tandanya berbeda.",
        "Pertama bandingkan kedua persamaannya, lalu cari kuadran tempat tandanya berbeda, kemudian uji medan di titik itu, "
        "misalnya F = ⟨x, y⟩ dan F = ⟨x, −y⟩.",
        "Contoh: kedua medan itu hanya berbeda pada kuadran dengan y negatif. Latihan: tentukan titik pembeda untuk ⟨x, y⟩ dan "
        "⟨−x, y⟩.",
        "Pembahasan tidak membahas medan yang berbeda hanya pada himpunan ukuran nol; kasus itu tidak muncul pada contoh.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian membaca medan.",
        "Menguji kedua medan hanya pada satu titik, sehingga perbedaannya tidak terlihat.",
        S2,
    ),
)

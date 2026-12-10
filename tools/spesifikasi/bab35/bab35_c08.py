# -*- coding: utf-8 -*-
"""bab35_c08.py — Bab 8 Buku 35: Bidang Arah dan Pembacaan Kualitatif Solusi."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.2 bidang arah dan garis solusi."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.2 medan arah dan kurva solusi."
S3 = "Paul's Online Math Notes, *Differential Equations — Direction Fields*, cara menggambar dan membaca medan arah."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, isoklin dan pembacaan medan arah."

BAB = bab(
    "Bidang Arah dan Pembacaan Kualitatif Solusi",
    "Bab ini memperkenalkan bidang arah sebagai gambar kemiringan solusi di setiap titik, lalu memakainya membaca perilaku "
    "solusi tanpa menyelesaikan persamaannya.",
    "Pembacaan dilakukan pada persamaan orde satu yang autonom atau bergantung pada satu peubah bebas. Gambar dibuat pada "
    "kisi titik terbatas.",
    s(
        "Menggambar medan arah dari kemiringan",
        "Pembaca mampu menghitung kemiringan pada kisi titik dan menggambarkannya.",
        ["Kisi titik", "Nilai f(x, y)", "Segmen kemiringan"],
        "Medan arah dibuat dengan menghitung nilai f(x, y) pada sejumlah titik, lalu menggambar segmen pendek dengan "
        "kemiringan sebesar nilai itu. Kumpulan segmen itu menunjukkan arah solusi di setiap titik.",
        "Pilih kisi titik, hitung f di tiap titik, gambar segmen sesuai kemiringan, lalu periksa kesimetriannya.",
        "Contoh: untuk y' = x − y, titik (0; 1) memberi kemiringan −1 dan titik (1; 0) memberi kemiringan 1. Latihan: hitung "
        "kemiringan di (2; 0) dan (1; 1).",
        "Pembahasan tidak membahas penggambaran dengan perangkat lunak; gambar tangan pada kisi kecil dipakai.",
        "Subbab ini melanjutkan pemeriksaan solusi Bab 7 dan membuka cara membaca tanpa menyelesaikan.",
        "Menggambar segmen dengan kemiringan terbalik sehingga arah medannya salah.",
        S3,
    ),
    s(
        "Membaca kurva solusi dari medan",
        "Pembaca mampu menelusuri kurva solusi mengikuti arah medan.",
        ["Titik awal", "Penelusuran arah", "Bentuk kurva"],
        "Kurva solusi ditelusuri dari satu titik awal dengan mengikuti arah segmen di sekitarnya. Kurva itu tidak pernah "
        "berpotongan dengan kurva solusi lain dari titik awal berbeda.",
        "Tandai titik awal, telusuri arah medan, gambar kurvanya, lalu periksa apakah bentuknya masuk akal.",
        "Pada y' = x − y, kurva dari (0; 1) menurun lalu mendatar mengikuti garis y = x − 1. Latihan: telusuri kurva dari "
        "titik (0; −1).",
        "Pembahasan tidak membahas ketelitian gambar; bentuk kurva yang dibaca, bukan angkanya.",
        "Subbab ini melanjutkan Subbab A dan menjadi kegunaan utama medan arah.",
        "Menelusuri kurva melawan arah medan sehingga bentuknya terbalik.",
        S2,
    ),
    s(
        "Isoklin dan garis kemiringan tetap",
        "Pembaca mampu menentukan isoklin, yaitu himpunan titik dengan kemiringan sama.",
        ["Kemiringan tetap c", "Persamaan isoklin", "Garis keseimbangan"],
        "Isoklin adalah himpunan titik yang memenuhi f(x, y) = c, yaitu tempat semua segmen bermiringan sama. Isoklin dengan "
        "c = 0 menunjukkan tempat solusi mendatar.",
        "Tetapkan c, susun persamaan f(x, y) = c, gambar himpunannya, lalu tandai isoklin dengan c = 0.",
        "Contoh: untuk y' = x − y, isoklin dengan kemiringan nol adalah garis y = x. Latihan: tentukan isoklin untuk "
        "kemiringan 1.",
        "Pembahasan tidak membahas isoklin pada persamaan tak linear yang rumit; contoh dipilih yang mudah digambar.",
        "Subbab ini melanjutkan Subbab A dan menjadi alat bantu menggambar.",
        "Menganggap isoklin dengan kemiringan nol sebagai solusi, padahal hanya tempat solusi mendatar.",
        S4,
    ),
    s(
        "Solusi keseimbangan pada persamaan autonom",
        "Pembaca mampu menentukan solusi keseimbangan persamaan autonom dan menilai kestabilannya secara gambar.",
        ["Definisi keseimbangan", "Tanda f di kiri dan kanan", "Kestabilan"],
        "Pada persamaan autonom y' = f(y), keseimbangan terjadi di titik tempat f(y) = 0. Keseimbangan stabil bila solusi di "
        "sekitarnya bergerak menuju titik itu, dan tidak stabil bila menjauh.",
        "Cari titik f(y) = 0, periksa tanda f di kiri dan kanannya, lalu simpulkan arah gerak solusi di sekitar titik itu.",
        "Persamaan y' = y(1 − y) memiliki keseimbangan di 0 dan 1; titik 1 stabil karena solusi di bawahnya naik menuju 1. "
        "Latihan: tentukan kestabilan titik 0.",
        "Pembahasan tidak memakai uji turunan secara formal; pemeriksaan tanda dipakai sebagai pengganti.",
        "Subbab ini melanjutkan model logistik Bab 4 dan Subbab C serta menjadi pembacaan kestabilan.",
        "Menyimpulkan kestabilan dari arah medan di satu sisi saja.",
        S1,
    ),
    s(
        "Kapan pembacaan kualitatif sudah cukup",
        "Pembaca mampu menilai kapan pembacaan medan arah memadai tanpa penyelesaian eksak.",
        ["Pertanyaan yang diajukan", "Ketelitian yang dituntut", "Keterbatasan pembacaan"],
        "Pembacaan medan arah cukup bila pertanyaannya menyangkut perilaku jangka panjang, arah perubahan, atau letak "
        "keseimbangan. Pembacaan itu tidak cukup bila nilai solusi pada waktu tertentu dituntut dengan ketelitian tinggi.",
        "Periksa pertanyaannya, tentukan apakah bentuk atau nilai yang dicari, lalu pilih pembacaan kualitatif atau "
        "penyelesaian eksak.",
        "Pertanyaan tentang apakah populasi menuju 100 dapat dijawab dari medan, sedangkan pertanyaan tentang populasi pada "
        "tahun kelima memerlukan penyelesaian. Latihan: tentukan cara untuk pertanyaan tentang waktu mencapai separuh daya "
        "tampung.",
        "Pembahasan tidak membahas gabungan pembacaan kualitatif dan hitungan numerik secara rinci; pilihan cara yang "
        "ditekankan.",
        "Subbab ini menutup Bab 8 dan menyambung ke tinjauan keberadaan Bab 9.",
        "Memakai pembacaan medan untuk menuntut angka yang sebenarnya tidak dapat dibaca dari gambar.",
        S3,
    ),
)

# -*- coding: utf-8 -*-
"""bab33_c12.py — Bab 12 Buku 33: Penyelesaian Numerik PDB Orde Satu (Pendahuluan Euler)."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 medan arah dan garis singgung pada PDB orde satu."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.2 medan arah dan metode Euler ringkas."
S3 = "MIT OpenCourseWare 18.01SC, *Notes: Differential Equations*, metode Euler sebagai pendekatan langkah demi langkah."
S4 = "Paul's Online Math Notes, *Differential Equations — Euler's Method*, contoh tabel iterasi Euler."

BAB = bab(
    "Penyelesaian Numerik PDB Orde Satu (Pendahuluan Euler)",
    "Bab ini memperkenalkan pendekatan Euler untuk persamaan diferensial orde satu, yaitu penelusuran solusi langkah demi "
    "langkah mengikuti kemiringan yang diberikan persamaan.",
    "Pembahasan hanya menyangkut persamaan orde satu dengan nilai awal yang diketahui. Penyelesaian bentuk tertutup dan "
    "metode orde tinggi tidak dibahas di sini.",
    s(
        "Masalah nilai awal dan medan kemiringan",
        "Pembaca mampu membaca masalah nilai awal dan menghubungkannya dengan medan kemiringan.",
        ["Persamaan y' = f(x, y)", "Nilai awal", "Arah kemiringan di tiap titik"],
        "Masalah nilai awal terdiri atas persamaan diferensial dan satu nilai awal. Persamaan itu memberi kemiringan solusi "
        "di setiap titik, sedangkan nilai awal menentukan solusi mana yang ditelusuri.",
        "Tulis persamaan dan nilai awal, hitung kemiringan di titik awal, lalu telusuri arahnya bertahap.",
        "Contoh: y' = y dengan y(0) = 1 memberi kemiringan 1 di titik awal sehingga solusinya menanjak. Latihan: tentukan "
        "kemiringan di titik (0; 2) untuk persamaan yang sama.",
        "Pembahasan tidak membahas keberadaan dan ketunggalan solusi; keberadaannya dianggap terjamin.",
        "Subbab ini melanjutkan taksiran turunan Bab 9 dan menjadi dasar metode Euler.",
        "Mengabaikan nilai awal sehingga solusi yang ditelusuri tidak tertentu.",
        S1,
    ),
    s(
        "Langkah Euler dan tabel iterasinya",
        "Pembaca mampu menjalankan langkah Euler dan menyusun tabel iterasinya.",
        ["Lebar langkah h", "Perbaruan y", "Tabel x dan y"],
        "Langkah Euler memajukan nilai y sebesar h kali kemiringan di titik sekarang. Iterasi diulang sampai x yang "
        "diinginkan tercapai, dan hasilnya disusun dalam tabel.",
        "Tetapkan h, hitung kemiringan, perbarui y, majukan x, lalu ulangi dan catat hasilnya dalam tabel.",
        "Contoh: y' = y dengan y(0) = 1 dan h = 0,5 memberi 1; 1,5; 2,25; 3,375; 5,0625 sampai x = 2. Latihan: susun tabel "
        "untuk h = 0,25.",
        "Pembahasan tidak membahas langkah adaptif; lebar langkah dianggap tetap.",
        "Subbab ini melanjutkan Subbab A dan menjadi prosedur baku bab ini.",
        "Memakai kemiringan di titik baru untuk memajukan nilai di titik lama.",
        S4,
    ),
    s(
        "Mengukur galat Euler terhadap solusi eksak",
        "Pembaca mampu membandingkan hasil Euler dengan solusi eksak dan menghitung galatnya.",
        ["Solusi eksak pembanding", "Galat di titik akhir", "Pengaruh h"],
        "Galat Euler diukur dengan membandingkan hasil iterasi terhadap solusi eksak di titik yang sama. Galatnya menyusut "
        "kira-kira sebanding dengan h, sehingga pemangkasan h memberi perbaikan yang lambat.",
        "Cari solusi eksaknya, hitung nilai di titik akhir, bandingkan dengan hasil Euler, lalu hitung galatnya.",
        "Contoh: y' = y sampai x = 2 memberi 5,0625 untuk h = 0,5 dan 5,9605 untuk h = 0,25, sedangkan solusi eksaknya "
        "7,3891. Latihan: hitung galat untuk kedua h itu.",
        "Pembahasan tidak menurunkan rumus galat Euler; perbandingan angka dipakai sebagai pengganti.",
        "Subbab ini melanjutkan Subbab B dan menjadi ukuran mutu metode.",
        "Membandingkan hasil Euler dengan nilai awal, bukan dengan solusi eksak di titik akhir.",
        S3,
    ),
    s(
        "Euler selalu menaksir terlalu rendah pada fungsi cekung ke atas",
        "Pembaca mampu menjelaskan arah penyimpangan Euler pada solusi yang cekung ke atas.",
        ["Kemiringan di awal langkah", "Solusi sebenarnya makin menanjak", "Arah galat"],
        "Euler memakai kemiringan di awal langkah, sedangkan pada solusi cekung ke atas kemiringannya terus bertambah. "
        "Akibatnya hasil Euler selalu berada di bawah solusi sebenarnya.",
        "Periksa kecekungan solusi, bandingkan hasil Euler dengan solusi eksak, lalu tentukan arah galatnya.",
        "Contoh: pada y' = y hasil Euler 5,0625 selalu di bawah 7,3891. Latihan: tentukan arah galat untuk y' = −y.",
        "Pembahasan tidak membahas solusi cekung ke bawah secara terpisah; arah galat dibaca dari contoh.",
        "Subbab ini melanjutkan Subbab C dan menjelaskan pola galatnya.",
        "Menganggap galat Euler selalu positif tanpa memeriksa kecekungan solusi.",
        S2,
    ),
    s(
        "Memperkecil langkah dan batas praktisnya",
        "Pembaca mampu menentukan langkah yang memadai dan mengenali batas praktisnya.",
        ["Jumlah langkah", "Perbaikan galat", "Kestabilan"],
        "Memperkecil h memperbaiki galat, tetapi jumlah langkah bertambah dan galat pembulatan menumpuk. Pada persamaan "
        "tertentu, langkah yang terlalu besar bahkan membuat hasilnya menyimpang jauh.",
        "Hitung hasil pada beberapa h, bandingkan galatnya, lalu pilih h yang memberi ketelitian memadai dengan langkah "
        "terjangkau.",
        "Contoh: pada y' = y, h = 0,25 memberi galat 1,4286 sedangkan h = 0,125 memberi 0,8058. Latihan: taksir galat h = "
        "0,0625.",
        "Pembahasan tidak menganalisis kestabilan secara formal; gejalanya ditunjukkan pada Bab 13.",
        "Subbab ini melanjutkan Subbab C dan menyambung ke kestabilan Bab 13.",
        "Memilih h sangat kecil tanpa mempertimbangkan penumpukan galat pembulatan.",
        S3,
    ),
)

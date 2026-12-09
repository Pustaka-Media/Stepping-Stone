# -*- coding: utf-8 -*-
"""bab26_c19.py — Bab 19 Buku 26: Latihan Lintas Topik Sirkulasi dan Fluks."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.4 latihan campuran."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 soal campuran."
S3 = "MIT OpenCourseWare 18.02SC, *Problem Set: Circulation and Flux*."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Sirkulasi dan Fluks pada Bidang Planar",
    "Bab ini menyajikan soal yang menuntut pemilihan bentuk teorema dan orientasi yang tepat.",
    "Tanpa soal permukaan ruang; soal semacam itu ada pada Buku 27 Bab 11.",
    s(
        "Soal pemilihan bentuk teorema",
        "Pembaca mampu memilih bentuk, lalu menjelaskan dasarnya pada soal cerita.",
        ["Kata kunci aliran keluar", "Kata kunci putaran", "Contoh dua soal cerita"],
        "Soal cerita memuat kata kunci yang menunjukkan besaran yang dicari: aliran keluar menandakan fluks, sedangkan putaran "
        "menandakan sirkulasi. Kata kunci itu menentukan bentuk teorema yang dipakai.",
        "Pertama baca soal ceritanya, lalu tandai kata kuncinya, kemudian pilih bentuknya, misalnya dua soal cerita.",
        "Contoh: soal tentang air yang keluar dari wadah dibaca sebagai fluks, sedangkan soal tentang kincir dibaca sebagai "
        "sirkulasi. Latihan: pilih bentuk untuk soal tentang asap yang menyebar dari cerobong.",
        "Pembahasan tidak membahas soal dengan dua besaran sekaligus; bentuk itu dipecah pada Subbab D.",
        "Subbab ini memakai Subbab A Bab 11 dan Subbab A Bab 2.",
        "Memilih bentuk sirkulasi untuk soal aliran keluar.",
        S1,
    ),
    s(
        "Soal orientasi batas",
        "Pembaca mampu menetapkan arah, lalu menghitung hasil dengan tanda yang benar.",
        ["Arah baku pada batas luar", "Penyesuaian tanda hasil", "Contoh sketsa searah jarum jam"],
        "Soal sering menetapkan arah batas yang berlawanan baku sehingga hasilnya perlu disesuaikan tandanya. Penetapan arah "
        "dijalankan sebelum integral dihitung.",
        "Pertama baca arah pada soalnya, lalu hitung dengan arah baku, kemudian sesuaikan tandanya, misalnya sketsa searah jarum jam.",
        "Contoh: sirkulasi baku 2π pada sketsa searah jarum jam ditulis −2π. Latihan: sesuaikan hasil 8 untuk arah sebaliknya.",
        "Pembahasan tidak membahas soal tanpa sketsa; arah selalu dinyatakan pada soal.",
        "Subbab ini memakai orientasi Bab 8 dan Subbab A.",
        "Mengabaikan arah pada sketsa sehingga tanda hasilnya berlawanan.",
        S2,
    ),
    s(
        "Soal lubang di tengah wilayah",
        "Pembaca mampu memisahkan lubang, lalu menghitung dua batas dengan arah berlawanan.",
        ["Lubang sebagai sumbangan negatif", "Orientasi berlawanan pada batas lubang", "Contoh lubang persegi di dalam persegi"],
        "Soal dengan lubang di tengah wilayah menuntut batas luar dan batas lubang dihitung dengan arah berlawanan. Sumbangan lubang "
        "karena itu mengurangi hasil batas luarnya.",
        "Pertama hitung batas luarnya, lalu batas lubang dengan arah berlawanan, kemudian jumlahkan hasilnya, misalnya lubang persegi "
        "di dalam persegi.",
        "Contoh: sirkulasi medan ⟨−y, x⟩ pada cincin persegi berukuran luar 4 dan lubang 2 bernilai 2(16 − 4) = 24. Latihan: hitung "
        "untuk lubang berukuran 1.",
        "Pembahasan tidak membahas lubang yang letaknya tidak di tengah; kasus memakai lubang terpusat.",
        "Subbab ini memakai Subbab B Bab 10 dan Subbab A.",
        "Menghitung lubang dengan arah yang sama sehingga hasilnya bertambah.",
        S3,
    ),
    s(
        "Soal dengan dua besaran sekaligus",
        "Pembaca mampu menghitung kedua besaran, lalu menyusun jawabannya terpisah.",
        ["Perhitungan sirkulasi dan fluks terpisah", "Penyusunan jawaban", "Contoh medan gabungan"],
        "Soal dengan dua besaran dijawab dengan menghitung keduanya secara terpisah. Penyusunan jawaban menjaga agar kedua hasil tidak "
        "tertukar.",
        "Pertama hitung sirkulasinya, lalu fluksnya, kemudian susun jawabannya, misalnya medan gabungan.",
        "Contoh: medan ⟨x − y, x + y⟩ memberi sirkulasi 2π dan fluks 2π pada lingkaran satuan. Latihan: hitung keduanya untuk medan "
        "⟨3x − y, x + 3y⟩.",
        "Pembahasan tidak membahas medan dengan sumber dan putaran yang bergantung posisi; contoh memakai bentuk tetap.",
        "Subbab ini memakai Subbab A dan Subbab E Bab 11.",
        "Menukar kedua hasil pada jawaban akhir.",
        S1,
    ),
    s(
        "Soal gabungan dan pemeriksaan menyeluruh",
        "Pembaca mampu menyelesaikan soal gabungan, lalu memeriksa dengan tiga cara.",
        ["Pemeriksaan tanda, syarat, dan besaran", "Penyusunan langkah soal gabungan", "Contoh soal lengkap"],
        "Soal gabungan diselesaikan dengan urutan tetap, lalu hasilnya diperiksa melalui tanda, syarat teorema, dan taksiran besar. "
        "Ketiga pemeriksaan itu menangkap kesalahan berbeda.",
        "Pertama susun langkahnya, lalu hitung, kemudian periksa ketiga hal itu, misalnya soal lengkap.",
        "Contoh: soal pada medan putar tegar dengan wilayah bersegmen memberi hasil yang lolos ketiga pemeriksaan. Latihan: selesaikan "
        "soal pada medan ⟨x, y⟩ dengan wilayah berlubang.",
        "Pembahasan tidak membahas pemeriksaan dengan perangkat lunak; pemeriksaan dilakukan manual.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian latihan lintas topik.",
        "Melewati pemeriksaan syarat sehingga teorema dipakai pada wilayah yang salah.",
        S2,
    ),
)

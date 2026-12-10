# -*- coding: utf-8 -*-
"""bab28_c12.py — Bab 12 Buku 28: Peta Tiga Teorema Vektor."""

from _umum import bab_batas as bab, s
S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §16.9 keluarga teorema."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.6 peta tiga teorema."
S3 = "MIT OpenCourseWare 18.02SC, *Notes: The Three Integral Theorems*."

BAB = bab(
    "Peta Teorema Vektor: Green, Stokes, dan Gauss dalam Satu Keluarga",
    "Bab ini merangkum tiga teorema vektor sebagai satu keluarga kesamaan integral.",
    "Tanpa bentuk umum teorema pada lipatan berdimensi lebih tinggi; cakupan dibatasi tiga teorema.",
    s(
        "Tabel wilayah, batas, dan integrannya",
        "Pembaca mampu melengkapi tabel, lalu memakainya untuk memilih teorema.",
        ["Wilayah bidang, permukaan, dan volume", "Integran curl dan divergensi", "Contoh tiga soal"],
        "Tabel keluarga teorema memuat wilayah, batas, dan integrannya. Penyusunan tabel itu menjadi rujukan cepat saat memilih teorema.",
        "Pertama isi kolom wilayahnya, lalu batasnya, kemudian integrannya, misalnya tiga soal berbeda.",
        "Contoh: Green memakai wilayah bidang berintegran curl, Stokes memakai permukaan berintegran curl, dan Gauss memakai volume "
        "berintegran divergensi. Latihan: lengkapi tabel untuk soal pada kubus tertutup.",
        "Pembahasan tidak membahas teorema lain di luar ketiganya; cakupannya dibatasi.",
        "Subbab ini memakai tinjauan Buku 27 Bab 15 dan Subbab A Bab 2.",
        "Menukar integrannya antara Stokes dan Gauss.",
        S1,
    ),
    s(
        "Kesamaan pola dan perbedaan dimensi",
        "Pembaca mampu menjelaskan pola, lalu membedakan dimensi tiap teorema.",
        ["Pola batas dan turunan", "Dimensi wilayah yang naik", "Contoh tiga wilayah"],
        "Ketiga teorema mengikuti pola yang sama dengan dimensi wilayah yang naik dari bidang ke permukaan lalu ke volume. Pola itu "
        "memudahkan mengingat bentuk masing-masing.",
        "Pertama kenali wilayahnya, lalu tentukan batasnya, kemudian tentukan integrannya, misalnya tiga wilayah berbeda.",
        "Contoh: wilayah bidang berbatas kurva, permukaan berbatas kurva ruang, dan volume berbatas permukaan tertutup. Latihan: "
        "tempatkan soal pada permukaan tertutup.",
        "Pembahasan tidak membahas pola pada dimensi lebih tinggi; cakupan dibatasi tiga dimensi.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 1.",
        "Menganggap ketiga teorema memiliki batas yang sama jenisnya.",
        S2,
    ),
    s(
        "Syarat bersama dan perbedaannya",
        "Pembaca mampu membandingkan syarat, lalu menyusun daftar periksa bersama.",
        ["Kontinuitas medan dan turunannya", "Kehalusan batas dan ketertutupan", "Kecocokan orientasi"],
        "Ketiga teorema menuntut kontinuitas medan dan turunannya serta kecocokan orientasi. Perbedaannya terletak pada ketertutupan "
        "batas yang hanya dituntut teorema Gauss.",
        "Pertama periksa kontinuitasnya, lalu kehalusan batasnya, kemudian orientasinya, misalnya tiga teorema tersebut.",
        "Contoh: medan bersingularitas gagal pada ketiga teorema sehingga perlu penanganan khusus. Latihan: periksa syarat untuk medan "
        "⟨1/y, 0, 0⟩ pada soal volume.",
        "Pembahasan tidak membahas syarat yang berbeda secara rinci; daftar dipakai bersama.",
        "Subbab ini memakai Subbab A dan Subbab D Bab 3.",
        "Menuntut ketertutupan batas pada teorema Stokes.",
        S3,
    ),
    s(
        "Peta pemakaian pada soal campuran",
        "Pembaca mampu memilih teorema, lalu menjelaskan pilihan pada soal campuran.",
        ["Pemilihan berdasarkan wilayah", "Pemilihan berdasarkan besaran", "Contoh soal campuran"],
        "Soal campuran dipilih teoremanya berdasarkan wilayah dan besaran yang ditanyakan. Wilayah menentukan teorema, besaran menentukan "
        "bentuknya.",
        "Pertama kenali wilayahnya, lalu besarannya, kemudian pilih teorema dan bentuknya, misalnya soal campuran.",
        "Contoh: soal fluks keluar dari bola memakai Gauss, soal sirkulasi pada lingkaran memakai Green, dan soal segitiga ruang memakai "
        "Stokes. Latihan: pilih teorema untuk soal sirkulasi pada kurva ruang tertutup.",
        "Pembahasan tidak membahas soal yang memerlukan lebih dari satu teorema; bentuk itu dipecah pada Subbab E.",
        "Subbab ini memakai Subbab A sampai C dan peta Buku 27 Bab 14.",
        "Memilih teorema dari bentuk medannya saja tanpa melihat wilayahnya.",
        S1,
    ),
    s(
        "Kasus batas: soal yang tampak cocok tetapi tidak berlaku",
        "Pembaca mampu mengenali jebakan, lalu memeriksa kelayakan teoremanya.",
        ["Permukaan terbuka pada soal volume", "Wilayah bidang pada soal ruang", "Contoh salah pilih"],
        "Sebagian soal tampak cocok dengan satu teorema tetapi wilayahnya tidak memenuhi syarat. Pemeriksaan kelayakan wilayah mencegah "
        "kekeliruan itu.",
        "Pertama periksa wilayahnya, lalu besarannya, kemudian putuskan kelayakan teoremanya, misalnya salah pilih teorema.",
        "Contoh: soal fluks pada cakram terbuka tidak dapat diselesaikan dengan teorema Gauss. Latihan: tentukan teorema untuk fluks "
        "pada kerucut terbuka.",
        "Pembahasan tidak membahas penyelesaian soal semacam itu; bentuknya ada pada Buku 21 Bab 8.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian peta teorema.",
        "Memakai teorema Gauss pada permukaan yang tidak tertutup.",
        S2,
    ),
    s(
        "Rangkuman tafsir fisis ketiga teorema",
        "Pembaca mampu membandingkan tafsir, lalu menyebutkan besaran fisis tiap teorema.",
        ["Sirkulasi dan fluks bidang", "Sirkulasi ruang", "Fluks keluar volume"],
        "Ketiga teorema memiliki tafsir fisis yang berbeda meski polanya sama. Green membaca sirkulasi dan fluks bidang, Stokes sirkulasi "
        "ruang, dan Gauss fluks keluar volume.",
        "Pertama kenali wilayahnya, lalu tafsirkan besarannya, kemudian bandingkan ketiganya, misalnya tiga besaran fisis.",
        "Contoh: sirkulasi aliran pada lingkaran dibaca dengan Green, sedangkan fluks keluar bola dibaca dengan Gauss. Latihan: tafsirkan "
        "soal sirkulasi pada kurva ruang tertutup.",
        "Pembahasan tidak membahas tafsir fisis lanjutan; tafsirnya dibatasi pada kedua besaran itu.",
        "Subbab ini memakai Subbab A dan Subbab A Bab 14.",
        "Membaca fluks keluar volume sebagai sirkulasi.",
        S3,
    ),
)

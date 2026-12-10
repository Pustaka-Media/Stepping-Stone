# -*- coding: utf-8 -*-
"""bab05_c16.py — Bab 16 Buku 05: Pengantar Optimasi Multivariabel."""

from _umum import bab, s

BAB = bab(
    "Pengantar Optimasi Multivariabel",
    "Bab ini memberikan gambaran tentang apa yang berubah ketika sasaran optimasi bergantung pada "
    "dua peubah bebas: titik kritis menjadi pasangan nilai, dan pemeriksaan jenisnya memerlukan "
    "turunan parsial orde dua. Bab ini adalah jembatan, bukan sumber prasyarat: turunan parsial "
    "dibangun di Buku 16 dan penggolongan lengkap dengan matriks Hessian menjadi milik Buku 18.",
    s(
        "Fungsi dua peubah dan titik kritisnya",
        "Pembaca mampu menuliskan fungsi sasaran dua peubah bebas dan menyebutkan syarat yang "
        "harus dipenuhi titik kritisnya, yaitu kedua turunan parsial sama dengan nol.",
        [
            "Pengertian turunan parsial sebagai turunan terhadap satu peubah dengan peubah lain "
            "dianggap tetap",
            "Syarat titik kritis dua peubah: fx = 0 dan fy = 0 secara bersama",
            "Contoh f(x, y) = x² + y² − 4x − 6y dengan titik kritis (2, 3)",
        ],
        "Turunan parsial fx adalah turunan f terhadap x dengan y dianggap tetap. Titik kritis "
        "fungsi dua peubah adalah pasangan (x, y) yang memenuhi fx = 0 dan fy = 0 sekaligus.",
        "Pertama turunkan f terhadap x dengan y dianggap tetap, lalu turunkan f terhadap y dengan "
        "x dianggap tetap, kemudian selesaikan kedua persamaan itu bersama, misalnya "
        "f = x² + y² − 4x − 6y memberi fx = 2x − 4 dan fy = 2y − 6 sehingga titik kritisnya "
        "(2, 3).",
        "Contoh: f(x, y) = x² + y² − 4x − 6y mempunyai titik kritis (2, 3) dengan nilai "
        "f(2, 3) = −13. Latihan: tentukan titik kritis f(x, y) = x² + 2y² + 2x − 8y.",
        "Penetapan titik kritis di sini memakai turunan parsial yang dibangun pada Buku 16 Bab 2; "
        "pemeriksaan jenis titiknya memerlukan matriks Hessian yang dibahas pada Buku 18 Bab 8 "
        "dan hanya digambarkan pada Subbab C di sini.",
        "Subbab ini menjadi pintu masuk bab dan memakai pola titik kritis satu peubah dari Bab 1.",
        "Menurunkan terhadap x lalu menyelesaikan persamaannya saja tanpa menyelesaikan persamaan "
        "terhadap y, sehingga titik kritisnya belum lengkap.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.1 fungsi dua peubah dan "
        "turunan parsial.",
    ),
    s(
        "Pembacaan titik kritis pada peta kontur",
        "Pembaca mampu membaca letak ekstrem fungsi dua peubah dari peta konturnya, yaitu pada "
        "pusat lingkaran kontur yang tertutup atau pada titik pelana di antara dua bukit.",
        [
            "Pengertian kurva kontur f(x, y) = k sebagai garis dengan nilai fungsi tetap",
            "Ciri peta kontur pada maksimum lokal, minimum lokal, dan titik pelana",
            "Contoh kontur lingkaran x² + y² yang memusat di titik minimum",
        ],
        "Kurva kontur adalah himpunan titik dengan f(x, y) = k. Pada maksimum lokal, kontur "
        "berupa lingkaran tertutup yang mengecil menuju titik puncak; pada titik pelana, kontur "
        "berbentuk seperti dua lembah yang berhadapan.",
        "Pertama gambar beberapa kontur pada nilai k yang berbeda, lalu amati arah mengecil atau "
        "membesarnya nilai, kemudian tentukan titik pusatnya dan bandingkan dengan hasil turunan "
        "parsial, misalnya f = x² + y² memberi kontur lingkaran berpusat di (0, 0) yang mengecil "
        "menuju nol.",
        "Contoh: kontur f(x, y) = x² + y² berupa lingkaran yang mengecil menuju titik (0, 0) "
        "sehingga titik itu minimum, sedangkan f(x, y) = x² − y² memberi kontur hiperbola dengan "
        "titik pelana di (0, 0). Latihan: gambarkan tiga kontur f(x, y) = x² + 4y² dan tentukan "
        "jenis titik kritisnya.",
        "Pembacaan kontur di sini hanya dipakai sebagai gambaran; penggambaran kurva tingkat secara "
        "lengkap dan hubungannya dengan gradien menjadi bahan Buku 16 dan Buku 18.",
        "Subbab ini memberi cara memeriksa hasil Subbab A secara visual, dan bahan kontur yang "
        "dipakai melanjutkan pembacaan grafik Buku 02 Bab 3.",
        "Menyimpulkan maksimum dari kontur yang membesar ke luar, padahal arah nilai itulah yang "
        "menentukan jenis titik pusatnya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.1 "
        "peta kontur fungsi dua peubah.",
    ),
    s(
        "Pratinjau uji turunan kedua dengan matriks Hessian",
        "Pembaca mampu menyebutkan bentuk uji turunan kedua dua peubah dan memakainya pada contoh "
        "sederhana, sambil menyatakan bahwa pembuktian serta kasus rumitnya berada di Buku 18.",
        [
            "Susunan turunan parsial orde dua fxx, fyy, dan fxy",
            "Penentu D = fxx·fyy − (fxy)² dan aturan tandanya",
            "Contoh f = x² + y² dengan D = 4 > 0 dan fxx > 0 yang menandakan minimum",
        ],
        "Penentu Hessian dua peubah adalah D = fxx·fyy − (fxy)². Bila D > 0 dan fxx > 0, titik itu "
        "minimum lokal; bila D > 0 dan fxx < 0, titik itu maksimum lokal; bila D < 0, titik itu "
        "titik pelana.",
        "Pertama hitung fxx, fyy, dan fxy, lalu susun D, kemudian terapkan aturan tanda pada titik "
        "kritis yang diperiksa, misalnya f = x² + y² − 4x − 6y memberi fxx = 2, fyy = 2, fxy = 0 "
        "sehingga D = 4 > 0 dan titik (2, 3) adalah minimum.",
        "Contoh: f(x, y) = x² + y² − 4x − 6y mempunyai D = 4 > 0 dan fxx = 2 > 0 sehingga (2, 3) "
        "minimum dengan nilai −13; sedangkan f = x² − y² memberi D = −4 < 0 sehingga (0, 0) titik "
        "pelana. Latihan: periksa jenis titik kritis f(x, y) = x² + 2y² + 2x − 8y.",
        "Uji ini diperkenalkan tanpa pembuktian dan tanpa kasus D = 0; pembuktian, bentuk matriks "
        "Hessian lengkap, serta kendala lebih dari satu menjadi milik Aljabar Linier Buku 18 Bab 8, "
        "dan pemakaian optimasi skala besar di Ilmu Komputer Buku 33.",
        "Pratinjau ini menutup Bab 16 dan menjadi tanda bahwa bab ini jembatan, sebagaimana "
        "dinyatakan pada Batas Cakupan buku.",
        "Menganggap D > 0 selalu berarti maksimum, padahal jenisnya ditentukan juga oleh tanda "
        "fxx di titik itu.",
        "Nocedal dan Wright, *Numerical Optimization* 2e, Springer (2006), Bab 2 syarat orde kedua "
        "pada optimasi tanpa kendala.",
    ),
    s(
        "Membandingkan optimasi satu peubah dan dua peubah",
        "Pembaca mampu menyebutkan perbedaan-perbedaan pokok antara masalah optimasi satu peubah "
        "dan dua peubah, lalu menyatakan alat mana yang tetap berlaku dan mana yang tidak.",
        [
            "Perbedaan titik kritis: satu bilangan versus pasangan bilangan",
            "Alat yang tetap berlaku, yaitu penyusunan fungsi sasaran dan pemeriksaan batas",
            "Alat yang tidak dapat dipindahkan, yaitu uji turunan pertama berbasis selang",
        ],
        "Optimasi satu peubah mencari satu bilangan x, sedangkan optimasi dua peubah mencari "
        "pasangan (x, y). Konsep maksimum lokal dan global tetap sama, tetapi cara memeriksanya "
        "berbeda karena tidak ada garis bilangan tunggal untuk diuji.",
        "Pertama sebut jumlah peubah keputusan, lalu tentukan alat yang sesuai dengan jumlah itu, "
        "kemudian periksa apakah daerah layaknya berupa selang atau bidang, misalnya masalah "
        "kotak bervolume tetap tetap satu peubah setelah kendala dipakai, sedangkan memilih dua "
        "ukuran bebas sekaligus menjadi masalah dua peubah.",
        "Contoh: memaksimumkan x·y dengan kendala x + y = 10 dapat dikerjakan sebagai satu peubah "
        "lewat substitusi atau sebagai dua peubah lewat Lagrange, dan keduanya memberi jawaban "
        "x = y = 5. Latihan: sebutkan dua masalah pada bab ini yang tetap dapat diselesaikan "
        "sebagai satu peubah beserta alasannya.",
        "Perbandingan di sini hanya menyangkut pilihan alat; pembahasan tuntas optimasi dua "
        "peubah tanpa kendala menjadi bahan Buku 18, dan pembahasannya dengan kendala lebih dari "
        "satu juga menjadi milik Buku 18 Bab 8.",
        "Subbab ini merangkum posisi Bab 14 sampai Bab 16 dan menegaskan jalur baca ke Buku 18 "
        "sebelum pemakaian teknisnya.",
        "Memindahkan uji turunan pertama berbasis selang ke masalah dua peubah, padahal pada dua "
        "peubah tidak ada selang tunggal yang dapat diuji.",
        "Boyd dan Vandenberghe, *Convex Optimization*, Cambridge University Press (2004), Bab 1 "
        "perbandingan masalah optimasi menurut jumlah peubah keputusan.",
    ),
    s(
        "Kasus batas: titik kritis dua peubah yang tidak menghasilkan nilai ekstrem",
        "Pembaca mampu menunjukkan contoh titik kritis dua peubah yang bukan ekstrem, yaitu titik "
        "pelana, dan menjelaskan cirinya dengan dua arah pemeriksaan.",
        [
            "Contoh f(x, y) = x² − y² dengan titik pelana di (0, 0)",
            "Pemeriksaan dua arah: sepanjang sumbu x fungsi minimum, sepanjang sumbu y maksimum",
            "Kesimpulan bahwa satu titik dapat berperilaku berbeda menurut arah pendekatan",
        ],
        "Titik pelana adalah titik kritis yang bukan maksimum maupun minimum karena fungsi naik "
        "pada satu arah dan turun pada arah lain. Namanya diambil dari bentuk pelana kuda.",
        "Pertama tetapkan titik kritisnya, lalu periksa nilai fungsi sepanjang dua garis lurus "
        "yang melewati titik itu, kemudian bandingkan hasilnya, misalnya f = x² − y² memberi "
        "minimum di sepanjang sumbu x dan maksimum di sepanjang sumbu y pada titik (0, 0).",
        "Contoh: f(x, y) = x² − y² mempunyai titik pelana di (0, 0) karena f(x, 0) = x² mencapai "
        "minimum di x = 0 sedangkan f(0, y) = −y² mencapai maksimum di y = 0. Latihan: periksa "
        "titik kritis f(x, y) = xy dan sebutkan jenisnya.",
        "Pembahasan berhenti pada pengenalan titik pelana; penggolongan umum dan bentuk permukaan "
        "di sekitar titik itu menjadi bahan Buku 18 Bab 8 serta Buku 16 Bab 6.",
        "Subbab ini menutup Bab 16 dengan contoh yang menjelaskan mengapa uji turunan kedua dua "
        "peubah memerlukan penentu D, berbeda dari uji satu peubah.",
        "Menyimpulkan titik kritis dua peubah sebagai ekstrem hanya karena kedua turunan "
        "parsialnya nol, sehingga titik pelana dilaporkan sebagai maksimum.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.7 titik pelana fungsi dua "
        "peubah.",
    ),
)

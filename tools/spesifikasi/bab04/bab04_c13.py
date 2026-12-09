# -*- coding: utf-8 -*-
"""bab04_c13.py — Bab 13 Buku 04: Turunan Kurva Parametrik."""

from _umum import bab, s

BAB = bab(
    "Turunan Kurva Parametrik",
    "Bab ini menurunkan kurva yang kedua koordinatnya dinyatakan melalui satu parameter. Karena y tidak lagi "
    "dituliskan sebagai fungsi x, kemiringannya diperoleh dari perbandingan dua laju terhadap parameter, dan "
    "perbandingan itu dapat gagal di titik tertentu.",
    s(
        "Kurva parametrik dan parameter sebagai peubah penentu",
        "Pembaca mampu membaca kurva parametrik sebagai pasangan fungsi satu parameter, lalu menjelaskan mengapa "
        "kemiringannya tidak dihitung terhadap x secara langsung.",
        [
            "Bentuk x = f(t) dan y = g(t) beserta domain parameternya",
            "Pembacaan t sebagai peubah yang menentukan letak titik",
            "Contoh x = t², y = t³ yang membentuk kurva setengah parabola",
        ],
        "Kurva parametrik adalah kurva yang titik-titiknya dinyatakan melalui satu parameter t. Kedua koordinat "
        "bergantung pada t, sehingga y tidak lagi dituliskan sebagai fungsi x.",
        "Pertama tentukan domain parameternya, lalu hitung beberapa titik dengan memasukkan nilai t, kemudian gambar "
        "arah kurvanya, misalnya x = t² dan y = t³ hanya memberi x ≥ 0.",
        "Contoh: x = t² dan y = t³ memberi titik (0, 0), (1, 1), (4, 8) untuk t = 0, 1, 2. Latihan: tentukan lima "
        "titik pada x = t + 1, y = t² untuk t = −2 sampai 2.",
        "Pembahasan tidak membahas penghapusan parameter secara umum; penghapusan itu dipakai hanya sebagai "
        "pemeriksaan dan tidak dituntut selalu.",
        "Subbab ini memakai notasi fungsi Buku 01 Bab 15 dan menjadi dasar Subbab B sampai E.",
        "Menganggap tanda parameter sama dengan arah sumbu x, sehingga arah kurvanya tergambar terbalik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.1 kurva parametrik.",
    ),
    s(
        "Turunan pertama kurva parametrik sebagai hasil bagi dua laju",
        "Pembaca mampu menghitung kemiringan kurva parametrik dengan membagi laju y terhadap parameter dengan laju x "
        "terhadap parameter.",
        [
            "Bentuk dy/dx = (dy/dt)/(dx/dt)",
            "Penghitungan kedua laju secara terpisah sebelum dibagi",
            "Contoh x = t², y = t³ yang memberi dy/dx = 1,5t",
        ],
        "Kemiringan kurva parametrik adalah hasil bagi dua laju terhadap parameter. Pembagian itu sah selama laju x "
        "tidak nol di titik yang dibahas.",
        "Pertama hitung dy/dt, lalu hitung dx/dt, kemudian bagikan keduanya, misalnya x = t² dan y = t³ memberi "
        "3t²/(2t) = 1,5t.",
        "Contoh: pada x = t² dan y = t³, kemiringan di t = 2 adalah 3, dan di t = 1 adalah 1,5. Latihan: tentukan "
        "dy/dx untuk x = t + 1, y = t² pada t = 3.",
        "Pembahasan menurunkan rumus itu melalui aturan rantai secara singkat; penurunan tuntasnya tidak dituntut di "
        "sini.",
        "Subbab ini memakai aturan rantai Bab 3 dan menjadi dasar Subbab C sampai E.",
        "Membagi kedua laju dengan urutan terbalik, sehingga kemiringannya menjadi kebalikannya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §7.2 turunan kurva parametrik.",
    ),
    s(
        "Garis singgung dan garis mendatar pada kurva parametrik",
        "Pembaca mampu menyusun garis singgung kurva parametrik di satu nilai parameter, lalu menentukan titik dengan "
        "garis singgung mendatar.",
        [
            "Penyusunan garis singgung dari titik dan kemiringan pada satu t",
            "Syarat garis singgung mendatar: dy/dt = 0 dan dx/dt ≠ 0",
            "Contoh x = t², y = t³ − 3t",
        ],
        "Garis singgung kurva parametrik disusun dari titik (x(t), y(t)) dan kemiringan dy/dx pada nilai t itu. "
        "Garisnya mendatar ketika laju y nol sementara laju x tidak nol.",
        "Pertama hitung titik dan kemiringan pada t yang diminta, lalu susun persamaannya, kemudian periksa syarat "
        "mendatar melalui dy/dt, misalnya y = t³ − 3t memberi dy/dt nol di t = ±1.",
        "Contoh: pada x = t² dan y = t³ − 3t, garis singgungnya mendatar di t = ±1, yaitu di titik (1, −2) dan (1, 2). "
        "Latihan: tentukan titik dengan garis singgung mendatar pada x = t, y = t² − 4t.",
        "Pembahasan tidak membahas garis singgung tegak secara rinci; syaratnya bertukar peran dan dibahas pada "
        "Subbab E.",
        "Subbab ini memakai Subbab B dan menjadi bahan Subbab D.",
        "Menetapkan garis singgung mendatar hanya dari dy/dt tanpa memeriksa dx/dt, sehingga titik dengan kedua laju "
        "nol ikut dilaporkan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §9.1 garis singgung kurva parametrik.",
    ),
    s(
        "Turunan kedua kurva parametrik",
        "Pembaca mampu menghitung turunan kedua kurva parametrik dengan membagi laju perubahan dy/dx terhadap parameter "
        "dengan laju x.",
        [
            "Bentuk d²y/dx² = (d/dt(dy/dx))/(dx/dt)",
            "Keharusan menurunkan dy/dx terhadap parameter sebelum dibagi",
            "Contoh x = t², y = t³ yang memberi turunan kedua 3/(4t)",
        ],
        "Turunan kedua kurva parametrik diperoleh dengan menurunkan dy/dx terhadap parameter lebih dahulu, lalu "
        "membaginya dengan dx/dt. Urutan itu penting karena dy/dx masih bergantung pada t.",
        "Pertama hitung dy/dx, lalu turunkan hasilnya terhadap t, kemudian bagi dengan dx/dt, misalnya 1,5t "
        "menurunkan menjadi 1,5 dan dibagi 2t memberi 3/(4t).",
        "Contoh: pada x = t² dan y = t³, turunan keduanya adalah 3/(4t), sehingga di t = 2 nilainya 0,375. Latihan: "
        "tentukan d²y/dx² untuk x = t, y = t² di t = 1.",
        "Pembahasan berhenti pada orde dua; turunan orde lebih tinggi jarang dipakai dan memerlukan pola yang sama "
        "berulang.",
        "Subbab ini memakai Subbab B dan Buku 06 Bab 4 sebagai pemakaiannya.",
        "Membagi dy/dx dengan dx/dt tanpa menurunkannya lebih dahulu, sehingga hasilnya bukan turunan kedua.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §7.2 turunan kedua kurva parametrik.",
    ),
    s(
        "Panjang busur sebagai penerapan laju parameter",
        "Pembaca mampu menyusun bentuk panjang busur kurva parametrik dari kedua lajunya, lalu menjelaskan arti setiap "
        "faktornya.",
        [
            "Bentuk panjang busur dengan akar dari jumlah kuadrat kedua laju",
            "Pembacaan bentuk itu sebagai penjumlahan dua sumbangan arah",
            "Contoh busur x = t², y = t³ untuk t dari 0 sampai 1",
        ],
        "Panjang busur kurva parametrik adalah panjang lintasan yang ditempuh ketika parameter berjalan pada "
        "selangnya. Bentuknya memuat akar dari jumlah kuadrat kedua laju terhadap parameter.",
        "Pertama hitung kedua laju, lalu susun akar jumlah kuadratnya, kemudian tuliskan bentuk panjang busurnya, "
        "misalnya x = t² dan y = t³ memberi akar dari 4t² + 9t⁴.",
        "Contoh: untuk x = t² dan y = t³ pada 0 ≤ t ≤ 1, panjang busurnya dinyatakan oleh bentuk akar 4t² + 9t⁴ yang "
        "dihitung dari 0 sampai 1. Latihan: susun bentuk panjang busur x = t, y = t² pada 0 ≤ t ≤ 2.",
        "Pembahasan hanya menyusun bentuknya; penghitungan nilai panjang busur memerlukan integral dan menjadi bahan "
        "buku lanjutan.",
        "Subbab ini memakai Subbab B dan menjadi jembatan ke buku integral.",
        "Menjumlahkan kedua laju tanpa mengkuadratkannya, sehingga hasilnya bukan panjang lintasan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §10.2 panjang busur kurva "
        "parametrik.",
    ),
    s(
        "Kasus batas: titik parametrik tempat laju mendatarnya bernilai nol",
        "Pembaca mampu menunjukkan titik tempat dx/dt = 0 sehingga kemiringannya tidak berhingga, lalu menentukan "
        "persamaan garis singgung tegaknya.",
        [
            "Syarat garis singgung tegak: dx/dt = 0 dan dy/dt ≠ 0",
            "Keadaan ketika kedua laju nol yang memerlukan pemeriksaan lanjutan",
            "Contoh x = t², y = t di t = 0",
        ],
        "Laju mendatar nol adalah keadaan ketika dx/dt = 0, sehingga hasil bagi kemiringan menjadi tak berhingga dan "
        "garis singgungnya tegak. Bila kedua laju nol, titik itu memerlukan pemeriksaan tersendiri.",
        "Pertama periksa dx/dt, lalu periksa dy/dt di titik yang sama, kemudian tetapkan garis singgungnya, misalnya "
        "x = t² memberi dx/dt = 0 di t = 0 sehingga garis singgungnya x = 0.",
        "Contoh: pada x = t² dan y = t, titik t = 0 memberi garis singgung tegak x = 0, sedangkan pada x = t³ dan "
        "y = t³ kedua laju nol sehingga titiknya memerlukan pemeriksaan lanjutan. Latihan: tentukan garis singgung "
        "tegak x = t² − 1, y = t³.",
        "Pembahasan berhenti pada penetapan garis tegak; penanganan titik dengan kedua laju nol dibahas pada Buku 07 "
        "Bab 6 dengan pendekatan yang lebih umum.",
        "Subbab ini menutup Bab 13 dan menyiapkan Bab 14.",
        "Menyebut titik dengan kedua laju nol sebagai titik teratur, padahal kemiringannya belum dapat ditetapkan di "
        "sana.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §7.2 garis singgung tegak kurva parametrik.",
    ),
)

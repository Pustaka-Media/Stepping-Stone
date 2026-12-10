# -*- coding: utf-8 -*-
"""bab37_c17.py — Bab 17 Buku 37: Jembatan Menuju Kalkulus Variasi dan Pemodelan Lanjutan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), catatan soal optimasi lintasan."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), catatan kaitan sistem dinamis dengan optimasi."
S3 = "MIT OpenCourseWare 18.03SC, *Notes: Dynamics and Optimization*, kaitan sistem dengan pertanyaan optimalitas."
S4 = "Paul's Online Math Notes, *Differential Equations — Modeling*, catatan pemodelan lanjutan."

BAB = bab(
    "Jembatan Menuju Kalkulus Variasi dan Pemodelan Lanjutan",
    "Bab ini mengaitkan sistem dinamis dengan pertanyaan optimalitas yang dibahas pada Buku 38 dan pemodelan lanjutan pada "
    "Buku 40.",
    "Pembahasan bersifat pengantar kaitan antar bidang. Perhitungan variasi secara rinci tidak dilakukan pada bab ini.",
    s(
        "Pertanyaan dinamika dan pertanyaan optimalitas",
        "Pembaca mampu membedakan pertanyaan dinamika dari pertanyaan optimalitas.",
        ["Bagaimana berubah", "Bagaimana sebaiknya", "Kaitan keduanya"],
        "Pertanyaan dinamika menanyakan bagaimana keadaan berubah menurut waktu, sedangkan pertanyaan optimalitas menanyakan "
        "lintasan mana yang terbaik menurut suatu ukuran. Keduanya terkait karena lintasan yang dibandingkan biasanya memenuhi "
        "aturan dinamika tertentu.",
        "Rumuskan pertanyaannya, tentukan jenisnya, lalu periksa apakah lintasan yang dibandingkan memenuhi aturan dinamika.",
        "Contoh: menanyakan jumlah populasi pada waktu tertentu bersifat dinamika, sedangkan menanyakan cara pemanenan terbaik "
        "bersifat optimalitas. Latihan: golongkan pertanyaan tentang waktu tercepat menuju tujuan.",
        "Pembahasan tidak membahas teori kendali optimal; pembedaan pertanyaan yang ditekankan.",
        "Subbab ini melanjutkan seluruh analisis sistem dan membuka kaitan ke Buku 38.",
        "Menganggap kedua pertanyaan itu sama sehingga lintasan terbaik dipilih tanpa memeriksa aturan dinamikanya.",
        S3,
    ),
    s(
        "Ukuran yang hendak dioptimalkan",
        "Pembaca mampu merumuskan ukuran yang hendak dioptimalkan pada suatu persoalan.",
        ["Panjang lintasan", "Waktu tempuh", "Biaya atau hasil"],
        "Ukuran yang dioptimalkan dapat berupa panjang lintasan, waktu tempuh, atau gabungan biaya dan hasil. Perumusan ukuran "
        "itu menentukan bentuk soal variasi yang disusun pada Buku 38.",
        "Tentukan besaran yang dinilai, tuliskan bentuk ukurannya, lalu periksa apakah satuannya masuk akal.",
        "Contoh: ukuran waktu tempuh menuntut bentuk integral atas kebalikan kecepatan sepanjang lintasan. Latihan: rumuskan "
        "ukuran biaya bahan untuk lintasan yang panjangnya menjadi penentu.",
        "Pembahasan tidak menurunkan persamaan Euler-Lagrange; perumusan ukuran yang dilatih.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan bahan Buku 38.",
        "Merumuskan ukuran dengan satuan campuran sehingga hasil optimalnya tidak bermakna.",
        S1,
    ),
    s(
        "Dari sistem ke kendala",
        "Pembaca mampu menjelaskan bagaimana sistem dinamis menjadi kendala pada soal optimalitas.",
        ["Kendala dinamika", "Kebolehan lintasan", "Pemeriksaan"],
        "Sistem dinamis membatasi lintasan yang boleh dibandingkan sehingga menjadi kendala pada soal optimalitas. Lintasan yang "
        "melanggar sistemnya tidak boleh ikut dibandingkan meskipun nilainya tampak lebih baik.",
        "Tulis sistemnya sebagai kendala, periksa kebolehan tiap lintasan, lalu bandingkan hanya lintasan yang boleh.",
        "Contoh: lintasan populasi yang tidak memenuhi sistem pemangsa-mangsa tidak boleh dipilih sebagai lintasan terbaik. "
        "Latihan: periksa kebolehan satu lintasan pada model dua tangki.",
        "Pembahasan tidak membahas syarat batas pada soal kendali; kendala dinamika yang dipakai.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi kaitan utama.",
        "Membandingkan lintasan yang tidak memenuhi sistem sehingga kesimpulannya tidak sah.",
        S2,
    ),
    s(
        "Pemodelan lanjutan dan pilihan tingkat kerumitan",
        "Pembaca mampu memilih tingkat kerumitan model yang sesuai dengan pertanyaan.",
        ["Model sederhana", "Model rinci", "Biaya analisis"],
        "Model yang lebih rinci dapat menjawab lebih banyak pertanyaan, tetapi menuntut lebih banyak data dan analisis. Pilihan "
        "tingkat kerumitan ditentukan oleh pertanyaan yang hendak dijawab.",
        "Rumuskan pertanyaannya, bandingkan dua tingkat kerumitan, lalu pilih tingkat yang cukup untuk menjawabnya.",
        "Contoh: pertanyaan kualitatif tentang keberlangsungan cukup dijawab model dua populasi tanpa struktur umur. Latihan: "
        "pilih tingkat kerumitan untuk pertanyaan tentang puncak penyebaran penyakit.",
        "Pembahasan tidak membahas perbandingan model secara kuantitatif; pilihan wajar dipakai.",
        "Subbab ini melanjutkan Subbab A sampai C dan menyiapkan Buku 40.",
        "Memilih model paling rinci meskipun pertanyaannya sederhana sehingga datanya tidak tersedia.",
        S4,
    ),
    s(
        "Hal yang belum tercakup pada buku ini",
        "Pembaca mampu menyebutkan hal yang belum tercakup dan di mana dibahas.",
        ["Teori sistem lanjut", "Kalkulus variasi", "Pemodelan terapan"],
        "Buku ini belum mencakup teori sistem tingkat lanjut, kalkulus variasi, dan pemodelan terapan yang lebih luas. Ketiganya "
        "dibahas pada cabang Persamaan Diferensial, Buku 38, dan Buku 40.",
        "Daftar hal yang sudah diperoleh, tandai yang belum, lalu hubungkan dengan tempat pembahasannya.",
        "Contoh: soal lintasan tercepat dibahas pada Buku 38, sedangkan kestabilan sistem nonlinear lanjut pada cabang Persamaan "
        "Diferensial. Latihan: sebutkan dua hal yang ingin dipelajari setelah buku ini.",
        "Pembahasan tidak merinci isi buku lain; kaitannya yang ditunjukkan.",
        "Subbab ini menutup Bab 17 dan menyambung ke studi kasus Bab 18.",
        "Menganggap buku ini sudah mencakup seluruh persoalan sistem.",
        S3,
    ),
)

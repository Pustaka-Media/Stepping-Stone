# -*- coding: utf-8 -*-
"""bab34_c16.py — Bab 16 Buku 34: Aplikasi: Suara, Getaran, dan Sinyal Periodik."""

from _umum import bab_batas as bab, s

S1 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 penerapan deret Fourier pada gelombang periodik."
S2 = "MIT OpenCourseWare 18.03SC, *Notes: Fourier Series*, contoh penerapan pada getaran dan nada gabungan."
S3 = "Paul's Online Math Notes, *Differential Equations — Fourier Series*, catatan pemakaian deret pada sinyal berkala."
S4 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 model fungsi periodik sebagai pembanding."

BAB = bab(
    "Aplikasi: Suara, Getaran, dan Sinyal Periodik",
    "Bab ini memakai deret Fourier untuk membaca gejala suara dan getaran: nada dasar, nada tambahan, dan bentuk gelombang "
    "yang berbeda meskipun frekuensinya sama.",
    "Tafsiran fisis dibatasi pada gejala yang dapat dijelaskan dengan gelombang periodik sederhana. Analisis sinyal lanjut "
    "dan statistika sinyal berada di cabang lain.",
    s(
        "Nada dasar dan nada tambahan",
        "Pembaca mampu menjelaskan hubungan harmonik dengan nada dasar dan nada tambahan.",
        ["Frekuensi dasar", "Harmonik sebagai nada tambahan", "Amplitudo menentukan warna"],
        "Frekuensi dasar menentukan tinggi nada, sedangkan harmoniknya terdengar sebagai nada tambahan. Besar amplitudo tiap "
        "harmonik menentukan warna suara yang terdengar berbeda meskipun tingginya sama.",
        "Tentukan frekuensi dasar, daftar harmoniknya, lalu bandingkan amplitudo tiap harmonik untuk menjelaskan warna nada.",
        "Contoh: dua alat musik memainkan nada dasar 440 Hz dengan amplitudo harmonik berbeda sehingga terdengar berbeda. "
        "Latihan: jelaskan pengaruh penggandaan amplitudo harmonik kedua.",
        "Pembahasan tidak membahas fisiologi pendengaran; tafsirannya dibatasi pada amplitudo harmonik.",
        "Subbab ini melanjutkan gagasan harmonik Bab 1 dan menjadi penerapan pertama.",
        "Menganggap frekuensi dasar ditentukan oleh harmonik terbesar, bukan oleh pengulangan gelombang.",
        S2,
    ),
    s(
        "Getaran dengan syarat batas tertentu",
        "Pembaca mampu menjelaskan mengapa syarat batas menentukan pilihan ekstensi.",
        ["Ujung terikat", "Ujung bebas", "Kesesuaian ekstensi"],
        "Getaran dengan ujung terikat menuntut simpangan nol di kedua ujung sehingga ekstensi ganjil lebih sesuai. Ujung bebas "
        "menuntut kemiringan nol sehingga ekstensi genap lebih sesuai.",
        "Periksa syarat batas, pilih ekstensi yang memenuhinya, lalu susun deret yang dihasilkan.",
        "Contoh: dawai yang terikat di kedua ujung memakai deret sinus saja. Latihan: tentukan ekstensi untuk dawai dengan "
        "ujung bebas.",
        "Pembahasan tidak menurunkan persamaan getaran; syarat batas dipakai sebagai patokan pemilihan.",
        "Subbab ini melanjutkan ekstensi Bab 8 dan peta keputusan Bab 15.",
        "Memakai deret kosinus pada dawai terikat sehingga simpangannya tidak nol di ujung.",
        S1,
    ),
    s(
        "Bentuk gelombang berbeda dengan frekuensi sama",
        "Pembaca mampu menjelaskan bagaimana dua gelombang berfrekuensi sama dapat berbentuk berbeda.",
        ["Fase dan amplitudo harmonik", "Bentuk gelombang", "Contoh pembanding"],
        "Dua gelombang dengan frekuensi dasar sama dapat berbentuk berbeda karena amplitudo dan fase harmoniknya berbeda. "
        "Perbedaan itulah yang membedakan sumber suara yang berbeda.",
        "Bandingkan amplitudo harmonik dua gelombang, lalu jelaskan perbedaan bentuk yang muncul.",
        "Contoh: gelombang persegi hanya memuat harmonik ganjil, sedangkan gelombang gigi gergaji memuat seluruh harmonik. "
        "Latihan: bandingkan bentuk kedua gelombang itu di dekat puncaknya.",
        "Pembahasan tidak membahas fase secara mendalam; amplitudo dipakai sebagai pembeda utama.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi penjelasan warna nada.",
        "Menganggap dua gelombang berfrekuensi sama selalu berbentuk sama.",
        S3,
    ),
    s(
        "Menghitung besar simpangan pada satu waktu",
        "Pembaca mampu menghitung simpangan gelombang pada satu waktu dari deret terpotongnya.",
        ["Nilai deret terpotong", "Jumlah suku", "Ketelitian hasil"],
        "Simpangan pada satu waktu dihitung dengan menjumlahkan beberapa suku deret. Jumlah suku menentukan ketelitian, "
        "terutama di dekat titik loncatan gelombang.",
        "Tentukan waktu, hitung beberapa suku, bandingkan dengan penambahan suku, lalu tentukan ketelitian hasilnya.",
        "Contoh: gelombang persegi di waktu seperempat periode memberi 1,2732 dengan satu suku dan 1,1035 dengan tiga suku. "
        "Latihan: hitung dengan lima suku.",
        "Pembahasan tidak membahas pemilihan waktu terbaik; waktu pengamatan dianggap ditentukan soal.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi hitungan penerapan.",
        "Memakai satu suku saja lalu menyimpulkan bentuk gelombang secara keseluruhan.",
        S2,
    ),
    s(
        "Membaca gejala dari deret yang sudah dihitung",
        "Pembaca mampu membaca gejala fisis dari besaran koefisien yang diperoleh.",
        ["Harmonik dominan", "Kehadiran harmonik genap", "Tafsiran gejala"],
        "Koefisien yang besar menunjukkan harmonik dominan, sedangkan kehadiran harmonik genap menandakan gelombang yang tidak "
        "simetris terhadap setengah periode. Kedua petunjuk itu dipakai membaca gejala fisis.",
        "Urutkan koefisien menurut besarnya, periksa kehadiran harmonik genap, lalu tafsirkan gejalanya.",
        "Contoh: gelombang yang tidak memiliki harmonik genap bersifat simetris terhadap setengah periode. Latihan: tafsirkan "
        "gelombang yang harmonik keduanya besar.",
        "Pembahasan tidak membahas pengukuran sinyal nyata; tafsiran dibatasi pada deret hasil hitung.",
        "Subbab ini menutup Bab 16 dan menyambung ke pembacaan spektrum Bab 17.",
        "Mengabaikan harmonik kecil padahal kehadirannya menandakan sifat simetri gelombang.",
        S4,
    ),
)

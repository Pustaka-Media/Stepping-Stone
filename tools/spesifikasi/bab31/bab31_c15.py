# -*- coding: utf-8 -*-
"""bab31_c15.py — Bab 15 Buku 31: Tinjauan Terpadu Deret Pangkat."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.8–11.9 ringkasan deret pangkat."
S2 = "Paul's Online Math Notes, *Calculus II — Power Series*, ringkasan radius dan operasi."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 ikhtisar deret pangkat."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Power Series*, ikhtisar sifat utama."

BAB = bab(
    "Tinjauan Terpadu Deret Pangkat",
    "Bab ini menyusun seluruh isi Buku 31 menjadi satu peta: bentuk dan radius, interval, operasi, dan pembentukan deret "
    "fungsi baru.",
    "Bab ini bersifat tinjauan dan tidak menambah teorema. Rujukan tiap butir diarahkan ke bab asalnya agar dapat "
    "ditelusuri kembali.",
    s(
        "Peta bentuk dan radius",
        "Pembaca mampu menghubungkan bentuk deret pangkat dengan cara penentuan radiusnya.",
        ["Pusat dan koefisien", "Uji rasio dan uji akar", "Radius tak hingga dan nol"],
        "Radius deret pangkat ditentukan oleh koefisiennya, bukan oleh pusatnya. Bentuk koefisien menentukan uji yang "
        "dipakai dan kemungkinan radius tak hingga atau nol.",
        "Kenali bentuk koefisien, pilih uji, hitung radius, lalu periksa kemungkinan kasus batasnya.",
        "Contoh: koefisien berfaktorial di penyebut memberi radius tak hingga. Latihan: susun peta kecil untuk tiga "
        "bentuk koefisien.",
        "Pembahasan tidak mengulang contoh perhitungan; peta kaitannya yang ditampilkan.",
        "Subbab ini merangkum Bab 1 dan Bab 2 dalam bentuk peta.",
        "Menganggap pusat menentukan radius sehingga hasilnya keliru.",
        S2,
    ),
    s(
        "Peta interval dan titik ujung",
        "Pembaca mampu menempatkan pemeriksaan titik ujung sebagai bagian wajib penentuan interval.",
        ["Selang terbuka", "Pemeriksaan uji bilangan", "Empat bentuk selang"],
        "Interval kekonvergenan selalu diperoleh dari radius ditambah hasil pemeriksaan dua titik ujung. Keempat bentuk "
        "selang yang mungkin muncul dari kombinasi hasil pemeriksaan itu.",
        "Tentukan selang terbuka, periksa kedua ujungnya, lalu susun notasi selang yang sesuai.",
        "Contoh: ∑ x^k/k memberi selang setengah terbuka. Latihan: susun notasi untuk ∑ x^k/k².",
        "Pembahasan tidak mengulang prosedur pemeriksaan; rujukannya pada Bab 3.",
        "Subbab ini merangkum Bab 3 dalam bentuk peta.",
        "Melewatkan pemeriksaan salah satu titik ujung sehingga notasinya salah.",
        S1,
    ),
    s(
        "Peta operasi deret",
        "Pembaca mampu memilih operasi deret yang sesuai dengan fungsi yang dituju.",
        ["Penjumlahan dan penggeseran", "Turunan dan integrasi", "Perkalian deret"],
        "Operasi deret dipilih menurut bentuk fungsi yang dituju: penjumlahan untuk gabungan, turunan untuk penyebut "
        "berpangkat, integrasi untuk logaritma, dan perkalian untuk fungsi berbentuk hasil kali.",
        "Kenali bentuk fungsinya, pilih operasi, jalankan, lalu periksa hasilnya dengan ketunggalan koefisien.",
        "Contoh: fungsi dengan penyebut (1 − x)² memakai turunan. Latihan: pilih operasi untuk arctan x.",
        "Pembahasan tidak memakai operasi gabungan lebih dari dua langkah dalam satu contoh.",
        "Subbab ini merangkum Bab 4 sampai Bab 9 dalam bentuk peta.",
        "Memilih operasi tanpa memeriksa hasilnya pada koefisien pertama.",
        S3,
    ),
    s(
        "Peta batas daerah dan singularitas",
        "Pembaca mampu memakai titik singular sebagai pemeriksaan radius.",
        ["Jarak ke singular", "Radius hasil uji", "Pemeriksaan silang"],
        "Pada fungsi rasional, jarak ke titik singular terdekat harus sama dengan radius hasil uji. Kesamaan ini menjadi "
        "pemeriksaan silang yang murah dan cepat.",
        "Hitung radius lewat uji, hitung jarak ke singular, lalu bandingkan kedua hasilnya.",
        "Contoh: 1/(4 − x) memberi radius 4 lewat kedua cara. Latihan: periksa radius 1/(1 + 2x) dengan kedua cara.",
        "Pembahasan tidak membahas fungsi nonrasional pada pemeriksaan silang ini.",
        "Subbab ini merangkum Bab 10 dalam bentuk peta.",
        "Memakai pemeriksaan silang pada fungsi yang bukan rasional.",
        S4,
    ),
    s(
        "Ujian mandiri atas deret pangkat",
        "Pembaca mampu menimbang tingkat penguasaannya sendiri dengan menjawab tiga pertanyaan baku pada satu deret pilihan.",
        ["Pertanyaan radius", "Pertanyaan fungsi", "Pertanyaan operasi"],
        "Tingkat penguasaan deret pangkat terbaca dari tiga jawaban: berapa radiusnya, fungsi apa yang diwakilinya, dan "
        "deret apa yang dihasilkan suatu operasi atasnya. Ketiga jawaban itu saling menguatkan.",
        "Ambil satu deret, jawab tiga pertanyaan itu berurutan, lalu nilai kelengkapan alasan setiap jawaban.",
        "Contoh: untuk ∑ (x/2)^k jawabannya radius 2, fungsi 1/(1 − x/2), dan turunannya ∑ k x^{k−1}/2^k. Latihan: "
        "lakukan hal yang sama untuk ∑ (x − 1)^k/3^k.",
        "Pembahasan tidak memberi kunci jawaban; penilaian dilakukan lewat kelengkapan alasan.",
        "Subbab ini menutup Bab 15 dan menyambung ke jembatan deret Taylor Bab 16.",
        "Menjawab radius dengan benar tetapi tidak dapat menyebut fungsi yang diwakilinya.",
        S2,
    ),
)

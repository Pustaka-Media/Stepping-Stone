# -*- coding: utf-8 -*-
"""bab29_c23.py — Bab 23 Buku 29: Tinjauan Terpadu Teori Barisan."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 ringkasan teori barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, ringkasan uji dan sifat limit."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 ikhtisar barisan."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, ikhtisar teorema utama barisan."

BAB = bab(
    "Tinjauan Terpadu Teori Barisan",
    "Bab ini menyusun seluruh isi Buku 29 menjadi satu peta: definisi, sifat, alat keberadaan, dan alat penolakan "
    "kekonvergenan.",
    "Bab ini bersifat tinjauan dan tidak menambah teorema. Rujukan tiap butir diarahkan ke bab asalnya agar pembaca "
    "dapat menelusuri kembali.",
    s(
        "Peta definisi dan notasi",
        "Pembaca mampu menyusun urutan definisi yang membangun teori barisan dari notasi sampai limit.",
        ["Notasi suku umum", "Jumlah parsial", "Limit barisan"],
        "Teori barisan dibangun bertahap: notasi suku umum, lalu barisan sebagai fungsi, lalu limit sebagai tujuan suku, "
        "dan akhirnya jumlah parsial untuk deret.",
        "Susun urutan definisi, hubungkan satu ke berikutnya, lalu tandai definisi yang dipakai paling sering.",
        "Contoh: notasi a_n dari Bab 1 menjadi bahan definisi limit pada Bab 2 dan bahan jumlah parsial pada Bab 16. "
        "Latihan: susun peta serupa untuk istilah monoton dan terbatas.",
        "Pembahasan tidak mengulang definisi secara penuh; peta hanya menunjukkan kaitan antar bab.",
        "Subbab ini merangkum Bab 1, 2, dan 16 sebagai kerangka teori.",
        "Memakai istilah tanpa definisi yang disepakati sehingga kesimpulannya tidak dapat diperiksa.",
        S1,
    ),
    s(
        "Peta sifat limit",
        "Pembaca mampu menempatkan setiap sifat limit pada bab asalnya dan menyebutkan syaratnya.",
        ["Sifat aljabar", "Sifat urutan", "Sifat nilai mutlak"],
        "Sifat limit terbagi tiga kelompok: aljabar (jumlah, kali, bagi), urutan (ketaksamaan), dan nilai mutlak. "
        "Masing-masing memiliki syarat sendiri yang wajib disebut saat dipakai.",
        "Kelompokkan sifat, tuliskan syaratnya, lalu hubungkan ke bentuk barisan yang biasa ditangani sifat itu.",
        "Contoh: sifat hasil bagi dipakai pada bentuk rasional dengan syarat penyebut bukan nol. Latihan: sebutkan syarat "
        "sifat urutan dan beri satu contoh pemakaiannya.",
        "Pembahasan tidak mengulang bukti sifat; semuanya dirujuk ke Bab 6 dan Bab 11.",
        "Subbab ini merangkum Bab 6 dan Bab 11 dalam bentuk peta.",
        "Memakai sifat tanpa memeriksa syarat, terutama pada sifat hasil bagi.",
        S2,
    ),
    s(
        "Peta alat keberadaan dan penolakan",
        "Pembaca mampu memilih alat yang tepat antara menjamin keberadaan dan menolak kekonvergenan.",
        ["Teorema monoton terbatas", "Sub-barisan dan Bolzano-Weierstrass", "Penolakan lewat ketakterbatasan"],
        "Alat keberadaan menjamin limit tanpa memberi nilainya, sedangkan alat penolakan menunjukkan limit tidak "
        "mungkin ada. Keduanya berbeda tujuan dan tidak dapat saling menggantikan.",
        "Tentukan tujuan pemeriksaan, pilih alatnya, periksa syaratnya, lalu tuliskan kesimpulan yang sesuai tujuan itu.",
        "Contoh: barisan 1 − 1/n dijamin konvergen oleh Bab 4, sedangkan (−1)^n ditolak lewat dua sub-barisan Bab 12. "
        "Latihan: pilih alat untuk barisan a_{n+1} = (a_n + 4)/2.",
        "Pembahasan tidak menuntut bukti antar alat; pemilihan dan syarat menjadi fokus.",
        "Subbab ini merangkum Bab 4 dan Bab 12 dalam bentuk peta pemakaian.",
        "Memakai alat keberadaan untuk menyimpulkan nilai limit tertentu.",
        S4,
    ),
    s(
        "Peta bentuk tak tentu dan penyelesaiannya",
        "Pembaca mampu menyusun daftar bentuk tak tentu beserta langkah pembukanya.",
        ["Lima bentuk baku", "Langkah pembuka", "Pemeriksaan hasil"],
        "Lima bentuk baku pada barisan adalah ∞/∞, 0/0, ∞ − ∞, 1^∞, dan 0·∞. Setiap bentuk memiliki langkah pembuka "
        "yang sesuai, dan hasilnya selalu diperiksa kewajarannya.",
        "Sebut bentuknya, pilih langkah pembuka, jalankan, lalu periksa apakah bentuk tak tentunya benar-benar hilang.",
        "Contoh: bentuk ∞ − ∞ pada selisih akar dibuka dengan bentuk sekawan. Latihan: susun daftar lima bentuk beserta "
        "satu contoh masing-masing.",
        "Pembahasan tidak menambah bentuk lain; hanya lima bentuk yang muncul pada barisan.",
        "Subbab ini merangkum Bab 14 dalam bentuk daftar periksa.",
        "Menuliskan langkah pembuka tanpa memastikan bentuknya memang tak tentu.",
        S2,
    ),
    s(
        "Ujian mandiri atas teori barisan",
        "Pembaca mampu menilai penguasaan sendiri dengan memeriksa apakah setiap pertanyaan barisan dijawab dengan alat yang sahih.",
        ["Pertanyaan nilai", "Pertanyaan keberadaan", "Pertanyaan penolakan"],
        "Penguasaan teori barisan diukur dari kemampuan memilih alat sesuai pertanyaan dan menyebut syaratnya. "
        "Jawaban yang benar dengan alat yang salah tetap tidak sahih.",
        "Ambil satu barisan, ajukan tiga pertanyaan, pilih alat untuk masing-masing, lalu periksa kelengkapan syaratnya.",
        "Contoh: untuk barisan n/(n² + 1) pertanyaan nilai dijawab sifat hasil bagi, keberadaan dijamin aritmetika limit. "
        "Latihan: lakukan hal yang sama untuk barisan (1 + 1/n)^n.",
        "Pembahasan tidak memberi kunci jawaban; penilaian dilakukan lewat pemeriksaan syarat.",
        "Subbab ini menutup Bab 23 dan menyiapkan studi kasus pada Bab 24.",
        "Menjawab benar tanpa dapat menyebut sifat atau syarat yang dipakai.",
        S3,
    ),
)

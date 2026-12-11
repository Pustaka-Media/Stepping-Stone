# -*- coding: utf-8 -*-
"""bab29_c22.py — Bab 22 Buku 29: Membaca Kekonvergenan dari Grafik dan Tabel Data."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §11.1 pembacaan grafik barisan."
S2 = "Paul's Online Math Notes, *Calculus II — Sequences*, contoh tabel nilai dan grafik untuk menduga limit."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §5.1 penyajian data barisan."
S4 = "MIT OpenCourseWare 18.01SC, *Notes: Sequences*, latihan membaca data dan menaksir limit."

BAB = bab(
    "Membaca Kekonvergenan dari Grafik dan Tabel Data",
    "Bab ini melatih pembacaan data barisan, baik berupa tabel nilai maupun grafik titik, dan menuntut kesimpulan yang "
    "jujur sesuai kekuatan data yang tersedia.",
    "Data hanya dipakai untuk menduga dan memeriksa. Penetapan limit tetap menuntut alasan dari bentuk suku umumnya, "
    "sebagaimana dijelaskan pada Subbab E.",
    s(
        "Skala dan pemilihan indeks pada grafik",
        "Pembaca mampu memilih skala grafik yang memperlihatkan arah barisan tanpa menyesatkan.",
        ["Skala sumbu a_n", "Pemotongan sumbu", "Pengaruh skala pada kesan"],
        "Skala grafik menentukan kesan pembaca. Skala yang terlalu lebar menyembunyikan selisih kecil, sedangkan skala "
        "yang terlalu sempit membuat barisan tampak berayun.",
        "Tentukan rentang nilai barisan, pilih skala yang memuatnya, tandai beberapa titik kunci, lalu baca arahnya.",
        "Contoh: barisan 3 + 1/n pada skala 0 sampai 10 tampak datar, tetapi pada skala 2,9 sampai 4,5 arahnya jelas. "
        "Latihan: pilih skala untuk barisan 100 − 1/n.",
        "Pembahasan tidak memakai perangkat lunak grafik; skala dipilih manual dan dicatat.",
        "Subbab ini melanjutkan pembacaan grafik Bab 18 dan menjadi dasar Subbab B serta C.",
        "Menyimpulkan barisan konvergen dari grafik berskala terlalu lebar.",
        S2,
    ),
    s(
        "Membaca pola ayunan dan penyempitan",
        "Pembaca mampu membedakan ayunan tetap, ayunan menyempit, dan ayunan melebar dari data.",
        ["Ayunan tetap", "Ayunan menyempit", "Ayunan melebar"],
        "Ayunan tetap menandakan ketiadaan limit, ayunan menyempit menandakan limit yang mungkin ada, dan ayunan melebar "
        "menandakan divergensi. Pembedaan ini dibaca dari lebar sebaran titik pada indeks besar.",
        "Amati lebar sebaran pada indeks kecil dan besar, bandingkan, lalu klasifikasikan arah ayunannya.",
        "Contoh: (−1)^n berayun tetap; (−1)^n/n menyempit; (−1)^n n melebar. Latihan: klasifikasikan "
        "(−1)^n (1 + 1/n).",
        "Pembahasan tidak membahas ayunan yang berubah jenis pada indeks tertentu; contoh diambil dari bentuk baku.",
        "Subbab ini melanjutkan Subbab A dan menjadi bekal kesimpulan pada Subbab D.",
        "Menyebut ayunan menyempit sebagai ayunan tetap karena hanya melihat dua titik.",
        S4,
    ),
    s(
        "Membaca data dari tabel bertingkat",
        "Pembaca mampu menyusun tabel bertingkat dan menyimpulkan arah nilai dari selisih antar baris.",
        ["Indeks berlipat", "Selisih antar baris", "Arah selisih"],
        "Tabel bertingkat memakai indeks yang berlipat, misalnya 10, 100, 1000, sehingga arah nilai terlihat dari "
        "selisih antar baris. Selisih yang mengecil menandakan pendekatan ke suatu nilai.",
        "Susun indeks berlipat, hitung nilai dengan ketelitian tetap, hitung selisih antar baris, lalu tafsirkan arahnya.",
        "Contoh: untuk 1 − 1/n selisihnya 0,09; 0,009; 0,0009 sehingga nilai mendekati 1 makin rapat. Latihan: susun "
        "tabel serupa untuk 2 − 1/n².",
        "Pembahasan tidak memakai taksiran orde galat; cukup arah selisih yang dibaca.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan pembacaan kestabilan pada Bab 24.",
        "Menyimpulkan limit dari satu baris tabel tanpa membandingkan dengan baris sebelumnya.",
        S1,
    ),
    s(
        "Kesimpulan yang boleh dan tidak boleh diambil",
        "Pembaca mampu membedakan dugaan yang sah dari kesimpulan yang melampaui data.",
        ["Dugaan berbasis data", "Kesimpulan menuntut bukti", "Penulisan yang jujur"],
        "Data hanya mendukung dugaan, bukan kepastian. Penulisan yang jujur menyebut dugaan sebagai dugaan dan "
        "menyertakan alasan bentuk suku umum sebagai penopangnya.",
        "Tuliskan dulu dugaan dari data, lalu tambahkan alasan bentuk, lalu nyatakan kesimpulan dengan tingkat keyakinan "
        "yang sesuai.",
        "Contoh: 'tabel menunjukkan nilai mendekati 1, dan bentuk 1 − 1/n memastikan limitnya 1' adalah penulisan yang "
        "jujur. Latihan: perbaiki penulisan kesimpulan pada satu soal pilihan sendiri.",
        "Pembahasan tidak membahas penulisan laporan statistik; hanya penulisan kesimpulan matematis.",
        "Subbab ini melanjutkan Subbab C dan menjadi bahan pemeriksaan pada Subbab E.",
        "Menuliskan 'terbukti' untuk kesimpulan yang hanya didukung tabel.",
        S3,
    ),
    s(
        "Menutup celah antara data dan bukti",
        "Pembaca mampu memilih langkah pembuktian yang sesuai setelah data menunjukkan arah tertentu.",
        ["Dugaan dari data", "Pemilihan alat bukti", "Pemeriksaan akhir"],
        "Setelah dugaan diperoleh, langkah berikutnya adalah memilih alat bukti: aritmetika limit untuk bentuk rasional, "
        "apitan untuk bentuk berayun, atau teorema keberadaan untuk barisan monoton.",
        "Tetapkan dugaan, klasifikasikan bentuk barisan, pilih alat bukti, jalankan, lalu periksa kesesuaiannya dengan data.",
        "Contoh: dugaan bahwa (−1)^n/n menuju 0 dibuktikan lewat apitan dengan 1/n. Latihan: pilih alat bukti untuk "
        "barisan n/(n² + 1).",
        "Pembahasan tidak menuntut bukti formal panjang; cukup alat yang tepat beserta syaratnya.",
        "Subbab ini menutup Bab 22 dan menjadi rangkuman praktis sebelum tinjauan pada Bab 23.",
        "Memilih alat bukti tanpa memeriksa apakah syaratnya terpenuhi oleh barisan yang dihadapi.",
        S2,
    ),
)

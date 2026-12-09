# -*- coding: utf-8 -*-
"""bab33_c20.py — Bab 20 Buku 33: Latihan Aplikasi Lintas Topik: Metode dan Langkah Numerik."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), soal terapan §4.8 dan §7.7."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §3.6 dan §4.9 soal terapan gabungan."
S3 = "MIT OpenCourseWare 18.01SC, *Problem Set: Numerical Methods*, soal terapan berjenjang."
S4 = "Paul's Online Math Notes, *Differential Equations — Euler's Method*, contoh terapan langkah Euler pada laju pendinginan."

BAB = bab(
    "Latihan Aplikasi Lintas Topik: Metode dan Langkah Numerik",
    "Bab ini memakai metode numerik pada soal terapan: pertumbuhan, pendinginan, luas, dan laju perubahan, dengan penekanan "
    "pada pemilihan langkah dan penyajian batas galat.",
    "Soal diambil dari model sederhana satu variabel. Pemodelan lanjut dan penyelesaian bentuk tertutup PDB berada di luar "
    "cakupan buku ini.",
    s(
        "Pertumbuhan dengan langkah Euler",
        "Pembaca mampu menerapkan langkah Euler pada model pertumbuhan sederhana.",
        ["Model y' = ky", "Nilai awal", "Perbandingan dengan eksak"],
        "Model pertumbuhan menyatakan laju sebanding dengan besar populasinya. Langkah Euler menelusurinya bertahap, dan "
        "hasilnya dibandingkan dengan solusi eksak e^{kt}.",
        "Tetapkan k dan nilai awal, pilih h, jalankan iterasi, lalu bandingkan dengan solusi eksaknya.",
        "Contoh: y' = y dengan y(0) = 1 dan h = 0,5 memberi 5,0625 di x = 2, sedangkan solusi eksaknya 7,3891. Latihan: "
        "ulangi dengan h = 0,25.",
        "Pembahasan tidak membahas pemodelan pertumbuhan bersyarat; model linear dipakai sebagai contoh.",
        "Subbab ini melanjutkan langkah Euler Bab 12 pada soal terapan.",
        "Memakai h besar pada model dengan laju besar sehingga hasilnya menyimpang jauh.",
        S4,
    ),
    s(
        "Pendinginan dan penaksiran waktu",
        "Pembaca mampu menaksir waktu yang diperlukan sampai suhu tertentu dengan iterasi.",
        ["Model pendinginan", "Pencarian waktu", "Ketelitian taksiran"],
        "Model pendinginan menyatakan laju penurunan suhu sebanding dengan selisih suhu terhadap lingkungan. Waktu yang "
        "diperlukan ditaksir dengan menjalankan iterasi sampai suhu yang dicari tercapai.",
        "Susun model, jalankan iterasi, hentikan pada suhu sasaran, lalu taksir ketelitian waktunya.",
        "Contoh: suhu turun dari 90 ke 60 derajat dengan lingkungan 20 dan k = 0,05 memerlukan sekitar 11,2 menit menurut "
        "iterasi berlangkah 1 menit. Latihan: ulangi dengan langkah 0,5 menit.",
        "Pembahasan tidak membahas model pendinginan yang lebih rinci; model linear dipakai sebagai contoh.",
        "Subbab ini melanjutkan Subbab A dan menjadi penerapan kedua.",
        "Menghentikan iterasi pada suhu yang belum melewati sasaran sehingga waktunya ditaksir terlalu kecil.",
        S2,
    ),
    s(
        "Luas daerah dengan batas hasil taksiran",
        "Pembaca mampu menghitung luas daerah yang batasnya ditentukan secara numerik.",
        ["Akar sebagai batas", "Aturan integrasi", "Penyajian hasil"],
        "Luas daerah sering dibatasi oleh titik potong dua kurva yang hanya dapat ditentukan secara numerik. Setelah batas "
        "itu diperoleh, luasnya dihitung dengan aturan integrasi.",
        "Tentukan titik potongnya, pakai sebagai batas, hitung integralnya, lalu sajikan luas bersama ketelitiannya.",
        "Contoh: luas di bawah e^{−x} dari 0 sampai akar x² − 2 = 0 adalah 0,75688. Latihan: hitung luas untuk batas akar "
        "x³ − 2 = 0.",
        "Pembahasan tidak membahas daerah yang batasnya lebih dari dua titik potong; satu batas dipakai.",
        "Subbab ini melanjutkan latihan terpadu Bab 16 pada soal terapan.",
        "Memakai batas yang masih kasar sehingga luasnya menyimpang melebihi ketelitian yang diminta.",
        S1,
    ),
    s(
        "Laju perubahan dari data pengukuran",
        "Pembaca mampu menaksir laju perubahan dari data terapan dan menafsirkan hasilnya.",
        ["Selisih terhingga", "Satuan hasil", "Tafsiran fisis"],
        "Laju perubahan dari data ditaksir dengan selisih nilai dibagi jarak pengamatan. Hasilnya harus disertai satuan yang "
        "benar agar tafsirannya tidak keliru.",
        "Susun tabel data, pilih bentuk selisih, hitung laju, lalu tuliskan satuannya dan tafsirannya.",
        "Contoh: suhu turun dari 90 ke 60 derajat dalam 11,2 menit memberi laju rata-rata 2,68 derajat per menit. Latihan: hitung laju "
        "pada selang lain dari data yang sama.",
        "Pembahasan tidak membahas pemulusan data; data dianggap cukup teliti.",
        "Subbab ini melanjutkan selisih terhingga Bab 9 pada soal terapan.",
        "Menuliskan laju tanpa satuan sehingga tafsirannya tidak dapat diperiksa.",
        S3,
    ),
    s(
        "Memilih langkah untuk ketelitian terapan",
        "Pembaca mampu memilih langkah hitung berdasarkan ketelitian yang dituntut soal terapan.",
        ["Ketelitian yang diminta", "Pengaruh langkah", "Kesetaraan hasil"],
        "Soal terapan menetapkan ketelitian lewat keperluannya, misalnya dua angka di belakang koma untuk waktu. Langkah "
        "dipilih agar ketelitian itu tercapai tanpa usaha berlebih.",
        "Tetapkan ketelitian dari keperluan, taksir pengaruh langkah, lalu pilih langkah terkecil yang memenuhi.",
        "Contoh: waktu 11,2 menit dengan ketelitian 0,5 menit cukup dihitung dengan langkah 0,5 menit. Latihan: tentukan "
        "langkah untuk ketelitian 0,1 menit.",
        "Pembahasan tidak menuntut analisis galat formal; taksiran pengaruh langkah dianggap cukup.",
        "Subbab ini melanjutkan Subbab A sampai D dan menjadi patokan pilihan.",
        "Memakai langkah sangat halus untuk ketelitian yang sebenarnya longgar.",
        S1,
    ),
    s(
        "Menyajikan laporan hasil numerik",
        "Pembaca mampu menyusun laporan singkat berisi hasil numerik beserta batas galatnya.",
        ["Hasil utama", "Batas galat", "Pemeriksaan hasil"],
        "Laporan hasil numerik memuat hasil utama, batas galatnya, dan keterangan pemeriksaan yang dilakukan. Tanpa ketiga "
        "bagian itu, hasil sulit dipercaya pembaca lain.",
        "Tulis hasil, sertakan batas galat, sebutkan pemeriksaan yang dijalankan, lalu tutup dengan tafsiran singkat.",
        "Contoh: laporan luas 0,75688 dengan batas 0,00001 disertai pemeriksaan dua langkah berbeda. Latihan: susun laporan "
        "untuk satu soal pilihan.",
        "Pembahasan tidak menyediakan format baku; tiga bagian itu dianggap cukup.",
        "Subbab ini menutup Bab 20 dan rangkaian penerapan buku ini.",
        "Menyerahkan angka hasil tanpa menyebut cara pemeriksaan atau batas galatnya.",
        S2,
    ),
)

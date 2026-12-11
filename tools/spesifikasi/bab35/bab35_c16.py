# -*- coding: utf-8 -*-
"""bab35_c16.py — Bab 16 Buku 35: Latihan Terpadu Formulasi dan Penyelesaian."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Modeling with First Order DE's*, soal campuran tangki dan populasi."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.3 soal terapan pertumbuhan dan peluruhan."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.4 latihan model orde satu."
S4 = "MIT OpenCourseWare 18.03SC, *Problem Set: First Order ODEs*, soal berjenjang formulasi dan penyelesaian."

BAB = bab(
    "Latihan Terpadu Formulasi dan Penyelesaian",
    "Bab ini menyatukan langkah formulasi, penyelesaian, dan pemeriksaan dalam rangkaian soal berjenjang, dari model langsung "
    "sampai model yang menuntut faktor pengintegral.",
    "Semua soal dikerjakan dengan penyelesaian tertutup. Penyelesaian dituntut menyertakan selang berlaku dan pemeriksaan "
    "jawaban, bukan hanya rumus akhir.",
    s(
        "Soal pertumbuhan dan peluruhan",
        "Pembaca mampu menyelesaikan soal pertumbuhan dan peluruhan berjenjang.",
        ["Model eksponensial", "Penentuan tetapan", "Penaksiran waktu"],
        "Soal jenis ini menuntut penentuan tetapan lebih dahulu, lalu penaksiran waktu atau besaran pada waktu tertentu. "
        "Penyelesaiannya selalu menyertakan pemeriksaan nilai awal.",
        "Susun model, tentukan tetapan dari data, hitung besaran yang ditanyakan, lalu periksa nilai awalnya.",
        "Populasi berlipat dua setiap 12 tahun berawal 300 mencapai 1200 setelah 24 tahun. Latihan: hitung populasi pada "
        "tahun ke-18.",
        "Pembahasan tidak membahas model dengan daya tampung; model eksponensial dipakai pada subbab ini.",
        "Subbab ini melanjutkan model Bab 3 dan Bab 4 dalam bentuk latihan.",
        "Menentukan tetapan dari besaran akhir tanpa memperhatikan waktu yang bersesuaian.",
        S2,
    ),
    s(
        "Soal tangki dengan volume berubah",
        "Pembaca mampu menyelesaikan soal tangki yang menuntut faktor pengintegral.",
        ["Laju masuk dan keluar berbeda", "Faktor bergantung waktu", "Konsentrasi akhir"],
        "Tangki dengan laju masuk dan keluar berbeda menuntut model linear dengan faktor pengintegral bergantung waktu. "
        "Penyelesaiannya memberi massa zat, dan konsentrasinya diperoleh dengan membagi volume.",
        "Susun model, tata ke bentuk baku, susun faktor, selesaikan, lalu hitung konsentrasinya.",
        "Tangki 200 liter dengan masukan 10 gram per liter pada 5 liter per menit dan keluaran 4 liter per menit menuntut "
        "penyelesaian linear. Latihan: hitung massa zat pada menit ke-20.",
        "Pembahasan tidak membahas tangki yang meluap; volume dianggap masih tertampung.",
        "Subbab ini melanjutkan faktor pengintegral Bab 6 dalam bentuk latihan.",
        "Menganggap volume tetap sehingga faktor pengintegralnya menjadi salah.",
        S1,
    ),
    s(
        "Soal nilai awal dengan syarat tak lazim",
        "Pembaca mampu menyelesaikan masalah nilai awal dengan titik awal bukan nol.",
        ["Titik awal t₀", "Konstanta", "Selang berlaku"],
        "Titik awal yang bukan nol menuntut substitusi t₀, bukan nol, ke solusi umum. Kesalahan pada langkah itu membuat "
        "seluruh jawaban bergeser.",
        "Tulis solusi umum, substitusikan t₀, selesaikan konstanta, lalu tentukan selang berlakunya.",
        "Masalah y' + 2y = 4 dengan y(1) = 1 memberi y = 2 − e^{2}e^{−2t}. Latihan: hitung y(2) dari jawaban itu.",
        "Pembahasan tidak membahas syarat awal di titik singular; titik awal dianggap sah.",
        "Subbab ini melanjutkan masalah nilai awal Bab 5 dalam bentuk latihan.",
        "Mensubstitusikan t = 0 padahal titik awalnya bukan nol.",
        S4,
    ),
    s(
        "Soal logistik dengan data terbatas",
        "Pembaca mampu menyelesaikan soal logistik yang hanya memberi dua keterangan.",
        ["Daya tampung", "Tetapan laju", "Penaksiran waktu"],
        "Soal logistik sering hanya memberi daya tampung dan satu pasangan data. Dari data itu tetapan laju ditentukan, lalu "
        "waktu atau populasi lain ditaksir.",
        "Tentukan K, susun penyelesaian logistik, tentukan r dari data, lalu hitung besaran yang diminta.",
        "Dengan K = 100, populasi awal 10, dan populasi 50 pada waktu 4,39 diperoleh r = 0,5. Latihan: hitung populasi pada "
        "waktu 8.",
        "Pembahasan tidak membahas penaksiran K dari data; K dianggap diketahui.",
        "Subbab ini melanjutkan model logistik Bab 4 dalam bentuk latihan.",
        "Menentukan r dari data tanpa memperhatikan titik belok sehingga nilainya keliru.",
        S3,
    ),
    s(
        "Soal mandiri: memilih model untuk keterangan baru",
        "Pembaca mampu memilih model yang sesuai untuk keterangan yang belum pernah dijumpai.",
        ["Pembacaan keterangan", "Pemilihan model", "Pemeriksaan hasil"],
        "Soal mandiri menuntut pembacaan keterangan untuk menentukan apakah lajunya sebanding besaran, dibatasi daya tampung, "
        "atau bergantung pada selisih terhadap keseimbangan.",
        "Baca keterangan, tandai kata kunci laju, pilih model, selesaikan, lalu periksa kewajaran hasilnya.",
        "Keterangan tentang laju yang melambat mendekati batas menunjuk model logistik, sedangkan laju sebanding selisih suhu "
        "menunjuk model pendinginan. Latihan: pilih model untuk keterangan tentang obat yang berkurang sebanding kadarnya.",
        "Pembahasan tidak menyediakan kunci tunggal; ketepatan alasan pemilihan yang dinilai.",
        "Subbab ini menutup Bab 16 dan menyambung ke tinjauan terpadu Bab 17.",
        "Memilih model paling dikenal tanpa memeriksa kata kunci pada keterangannya.",
        S1,
    ),
)

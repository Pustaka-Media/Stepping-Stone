# -*- coding: utf-8 -*-
"""bab36_c20.py — Bab 20 Buku 36: Studi Kasus: Menganalisis dan Menafsirkan Solusi Orde Tinggi."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Mechanical Vibrations*, contoh lengkap getaran teredam."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.3 contoh terapan lengkap."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 studi kasus getaran."
S4 = "MIT OpenCourseWare 18.03SC, *Case Studies*, analisis lengkap sistem getaran teredam."

BAB = bab(
    "Studi Kasus: Menganalisis dan Menafsirkan Solusi Orde Tinggi",
    "Bab ini menuntun satu analisis lengkap sistem getaran teredam, dari penulisan persamaan sampai simpulan fisik beserta "
    "verifikasinya.",
    "Pembahasan dibatasi pada satu sistem satu derajat kebebasan dengan parameter yang diberikan. Perbandingan beberapa "
    "rancangan tidak dibahas.",
    s(
        "Merumuskan persoalan dan parameternya",
        "Pembaca mampu merumuskan persoalan studi kasus beserta parameternya.",
        ["Data yang diberikan", "Besaran yang dicari", "Asumsi"],
        "Perumusan dimulai dengan mendaftar data, menetapkan besaran yang dicari, dan menuliskan asumsi. Asumsi menentukan "
        "batas keberlakuan seluruh jawaban berikutnya.",
        "Daftar data, tetapkan yang dicari, tulis asumsi, lalu susun modelnya.",
        "Contoh: sistem dengan m = 1, γ = 2, dan k = 5 dicari amplitudo awal dan waktu peluruhannya. Latihan: tentukan besaran "
        "yang dicari bila yang diberikan adalah simpangan awal.",
        "Pembahasan tidak membahas ketidakpastian data; nilai tunggal dipakai.",
        "Subbab ini melanjutkan aplikasi teknik Bab 14 dan menjadi langkah pertama studi kasus.",
        "Menuliskan jawaban tanpa menyebut asumsi sehingga batasnya tidak jelas.",
        S1,
    ),
    s(
        "Menyelesaikan dan mengklasifikasikan",
        "Pembaca mampu menyelesaikan persamaan studi kasus dan mengklasifikasikan perilakunya.",
        ["Akar karakteristik", "Jenis peredaman", "Solusi lengkap"],
        "Penyelesaian dimulai dari persamaan karakteristik, dilanjutkan klasifikasi peredaman, dan ditutup penyusunan solusi "
        "lengkap dengan syarat awal yang diberikan.",
        "Hitung akar, klasifikasikan peredaman, susun solusi, lalu terapkan syarat awalnya.",
        "Contoh: u'' + 2u' + 5u = 0 memberi akar −1 ± 2i sehingga solusinya berosilasi meluruh. Latihan: klasifikasikan "
        "u'' + 4u' + 3u = 0.",
        "Pembahasan tidak membahas redaman tak linear; model linear dipakai.",
        "Subbab ini melanjutkan getaran teredam Bab 10 dan Subbab A.",
        "Menyusun solusi sebelum mengklasifikasikan akarnya sehingga bentuknya keliru.",
        S3,
    ),
    s(
        "Menghitung besaran yang bermakna",
        "Pembaca mampu menghitung besaran bermakna seperti amplitudo awal dan waktu peluruhan.",
        ["Amplitudo awal", "Selubung peluruhan", "Waktu mencapai ambang"],
        "Besaran bermakna dihitung dari solusi yang sudah diperoleh. Amplitudo awal berasal dari syarat awal, sedangkan waktu "
        "peluruhan dihitung dari selubung eksponensialnya.",
        "Tentukan amplitudo dari syarat awal, tentukan selubungnya, lalu hitung waktu ketika selubung mencapai ambang.",
        "Contoh: pada u'' + 2u' + 5u = 0 dengan u(0) = 1 dan u'(0) = 0, selubung e^{−t} mencapai 1/10 pada t = ln 10 ≈ 2,3026. "
        "Latihan: hitung waktu untuk ambang 1/100.",
        "Pembahasan tidak membahas ambang yang bergantung waktu; ambang tetap dipakai.",
        "Subbab ini melanjutkan Subbab B dan menjadi inti perhitungan.",
        "Menghitung waktu peluruhan dari puncak terakhir, bukan dari selubungnya.",
        S2,
    ),
    s(
        "Menafsirkan hasil secara fisik",
        "Pembaca mampu menafsirkan hasil hitungan secara fisik.",
        ["Jumlah osilasi", "Kecepatan peluruhan", "Batas keberlakuan"],
        "Tafsiran fisik menyebutkan berapa kali sistem berosilasi sebelum mereda, seberapa cepat peluruhannya, dan batas "
        "keberlakuan modelnya. Angka-angka itu dihubungkan dengan perilaku benda yang diamati.",
        "Hubungkan amplitudo dengan simpangan nyata, hubungkan waktu peluruhan dengan pengamatan, lalu sebutkan batasnya.",
        "Contoh: selubung yang meluruh sepuluh kali dalam 2,3026 satuan waktu berarti sistem berosilasi sekitar 0,733 periode "
        "dalam selang itu. Latihan: tafsirkan hasil untuk ambang 1/100.",
        "Pembahasan tidak membahas ketidakcocokan dengan data nyata; tafsiran pada model dipakai.",
        "Subbab ini melanjutkan Subbab C dan menjadi penutup tafsiran.",
        "Menyebut jumlah osilasi tanpa menghubungkannya dengan periodenya.",
        S4,
    ),
    s(
        "Verifikasi dan simpulan studi kasus",
        "Pembaca mampu memverifikasi hasil studi kasus dan menyusun simpulannya.",
        ["Substitusi balik", "Pemeriksaan syarat", "Simpulan bersyarat"],
        "Verifikasi dilakukan dengan substitusi balik dan pemeriksaan syarat awal. Simpulan disusun bersyarat pada asumsi yang "
        "dipakai agar tidak melampaui batas model.",
        "Substitusikan hasilnya, periksa syarat awal, lalu susun simpulan yang menyebut asumsinya.",
        "Contoh: solusi u = e^{−t} cos 2t memenuhi u(0) = 1 dan persamaan aslinya sehingga simpulannya sah pada model itu. "
        "Latihan: susun simpulan untuk hasil ambang 1/100.",
        "Pembahasan tidak membahas penerapan hasil pada standar teknik; simpulan pada batas model yang dipakai.",
        "Subbab ini menutup Bab 20 dan seluruh Buku 36.",
        "Menyusun simpulan umum padahal modelnya hanya satu derajat kebebasan.",
        S3,
    ),
)

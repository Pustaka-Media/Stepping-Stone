# -*- coding: utf-8 -*-
"""bab35_c14.py — Bab 14 Buku 35: Kesalahan Umum Formulasi dan Penyelesaian PDB."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Linear Equations*, peringatan konstanta integrasi dan faktor pengintegral."
S2 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.1 kekeliruan lazim pada pemeriksaan solusi."
S3 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §9.3 peringatan pembagian oleh nol saat memisah peubah."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: First Order ODEs*, kesalahan umum pada penerapan syarat awal."

BAB = bab(
    "Kesalahan Umum Formulasi dan Penyelesaian PDB",
    "Bab ini mengumpulkan kekeliruan yang paling sering muncul saat memformulasikan dan menyelesaikan persamaan orde satu, "
    "beserta cara mengenalinya.",
    "Pembahasan bersifat pemeriksaan praktis. Setiap kekeliruan ditampilkan lewat contoh yang memperlihatkan akibatnya pada "
    "jawaban.",
    s(
        "Salah menulis laju perubahan",
        "Pembaca mampu mengenali kekeliruan penulisan laju pada formulasi model.",
        ["Laju sebagai turunan", "Satuan laju", "Suku masuk dan keluar"],
        "Kekeliruan lazim pada formulasi adalah menuliskan besaran, bukan turunannya, sebagai ruas kiri, atau mencampur satuan "
        "laju dengan satuan besaran. Akibatnya model tidak lagi menyatakan laju perubahan.",
        "Periksa ruas kiri sebagai turunan, periksa satuan tiap suku, lalu periksa arah suku masuk dan keluar.",
        "Contoh: menulis Q = 6 − 0,03Q, bukan Q' = 6 − 0,03Q, membuat model tidak lagi persamaan diferensial. Latihan: "
        "perbaiki satu model yang ruas kirinya keliru.",
        "Pembahasan tidak membahas model dengan lebih dari satu besaran; satu besaran dipakai.",
        "Subbab ini melanjutkan formulasi model Bab 2 dan menjadi kekeliruan pertama.",
        "Menuliskan besaran sebagai ruas kiri karena terbiasa pada persamaan aljabar.",
        S1,
    ),
    s(
        "Membagi peubah tanpa memeriksa pembagi nol",
        "Pembaca mampu mengenali solusi yang hilang akibat pembagian oleh nol saat memisah peubah.",
        ["Pembagi nol", "Solusi konstan yang hilang", "Pemeriksaan setelahnya"],
        "Pemisahan peubah menuntut pembagian oleh fungsi y, sehingga solusi yang membuat pembagi itu nol hilang dari jawaban "
        "umum. Solusi konstan tersebut perlu ditambahkan kembali.",
        "Catat titik tempat pembagi nol, periksa apakah titik itu solusi, lalu tambahkan bila memang solusi.",
        "Contoh: pada y' = y(1 − y), pembagian oleh y(1 − y) menghilangkan solusi y ≡ 0 dan y ≡ 1. Latihan: tentukan solusi "
        "yang hilang pada y' = y².",
        "Pembahasan tidak membahas pelengkapan solusi secara umum; pemeriksaan titik nol pembagi dipakai.",
        "Subbab ini melanjutkan Subbab A dan menjadi kekeliruan kedua.",
        "Melewatkan solusi konstan karena hanya memakai jawaban hasil integrasi.",
        S3,
    ),
    s(
        "Lupa konstanta integrasi",
        "Pembaca mampu menjelaskan akibat menghilangkan konstanta integrasi.",
        ["Konstanta pada integrasi", "Keluarga solusi", "Ketidakmampuan memenuhi syarat awal"],
        "Menghilangkan konstanta integrasi membuat jawaban kehilangan keluarga solusinya, sehingga syarat awal tidak dapat "
        "dipenuhi. Kesalahan ini sering muncul saat mengintegralkan kedua ruas persamaan linear.",
        "Periksa apakah jawaban masih memuat konstanta, lalu tentukan konstantanya dari syarat awal.",
        "Contoh: jawaban y = 2 tanpa konstanta tidak dapat memenuhi y(0) = 1 pada model y' + 2y = 4. Latihan: tambahkan "
        "konstanta pada satu jawaban yang keliru.",
        "Pembahasan tidak membahas penempatan konstanta pada ruas mana; keberadaannya yang ditekankan.",
        "Subbab ini melanjutkan faktor pengintegral Bab 6 dan menjadi kekeliruan ketiga.",
        "Menuliskan konstanta hanya pada satu suku sehingga bentuk jawabannya tidak lengkap.",
        S2,
    ),
    s(
        "Menerapkan syarat awal pada solusi yang salah",
        "Pembaca mampu mengenali penerapan syarat awal pada solusi homogen atau solusi parsial.",
        ["Syarat pada solusi lengkap", "Solusi homogen saja", "Pemeriksaan hasil"],
        "Syarat awal harus diterapkan pada solusi lengkap, bukan pada solusi homogen atau pada suku tertentu saja. "
        "Menerapkannya pada bagian solusi menghasilkan konstanta yang keliru.",
        "Pastikan jawaban sudah lengkap, baru terapkan syarat awal, lalu periksa hasilnya pada persamaan asal.",
        "Contoh: menerapkan y(0) = 1 pada e^{−2t} saja, tanpa suku tetap 2, memberi konstanta yang salah. Latihan: perbaiki "
        "satu penerapan syarat yang keliru.",
        "Pembahasan tidak membahas persamaan orde dua; kasusnya dibatasi pada orde satu.",
        "Subbab ini melanjutkan masalah nilai awal Bab 5 dan menjadi kekeliruan keempat.",
        "Menerapkan syarat awal pada jawaban yang belum lengkap lalu menyalahkan syaratnya.",
        S4,
    ),
    s(
        "Mengabaikan selang berlaku jawaban",
        "Pembaca mampu mengenali jawaban yang dipakai di luar selang berlakunya.",
        ["Titik singular", "Batas selang", "Penyajian hasil"],
        "Jawaban yang memuat pecahan atau logaritma memiliki titik singular yang membatasi selang berlakunya. Memakai jawaban "
        "di luar selang itu memberi nilai yang tidak bermakna.",
        "Cari titik singular, tentukan selang yang memuat titik awal, lalu sajikan jawaban bersama selangnya.",
        "Jawaban y = 1/(1 − t) tidak berlaku di t = 1 sehingga nilainya tidak boleh dipakai di sana. Latihan: tentukan selang "
        "untuk satu jawaban pilihan.",
        "Pembahasan tidak membahas perpanjangan solusi melewati titik singular; batas selang dianggap tegas.",
        "Subbab ini menutup Bab 14 dan menyambung ke analisis dimensi Bab 15.",
        "Menyajikan jawaban tanpa selang lalu memakainya di luar batas yang sah.",
        S2,
    ),
)

# -*- coding: utf-8 -*-
"""bab11_c05.py — Bab 5 Buku 11: Integral Pangkat Sinus dan Kosinus."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Integral Pangkat Sinus dan Kosinus",
    "Bab ini menggarap pangkat sinus dan kosinus. Pemilihan caranya bergantung pada paritas pangkat, dan aturan itu "
    "diturunkan dari struktur integran, bukan dihafal.",
    s(
        "Pangkat ganjil: memisahkan satu faktor",
        "Pembaca mampu mengintegrasikan pangkat ganjil sinus atau kosinus dengan memisahkan satu faktor, lalu memakai "
        "identitas Pythagoras.",
        [
            "Pemisahan satu faktor untuk keperluan substitusi",
            "Identitas sin²x + cos²x = 1",
            "Contoh ∫sin³x dx dan ∫cos³x dx",
        ],
        "Pada pangkat ganjil, satu faktor dapat dipisahkan untuk menjadi diferensial substitusi. Sisa faktornya diubah "
        "dengan identitas Pythagoras sehingga menjadi bentuk pangkat genap.",
        "Pertama pisahkan satu faktor, lalu ubah sisanya dengan identitas, kemudian substitusikan, misalnya sin³x = "
        "sin x(1 − cos²x).",
        "Contoh: ∫sin³x dx = −cos x + cos³x/3 + C. Latihan: kerjakan ∫cos³x dx.",
        "Pembahasan tidak membahas pangkat ganjil yang sangat besar; polanya sama dan diulang.",
        "Subbab ini memakai Bab 1 Subbab A dan Buku 09 Bab 7.",
        "Mengubah pangkat ganjil dengan identitas tanpa memisahkan faktor, sehingga tidak ada diferensial untuk "
        "substitusi.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 pangkat ganjil.",
    ),
    s(
        "Pangkat genap: memakai identitas sudut ganda",
        "Pembaca mampu menurunkan pangkat genap menjadi bentuk linear melalui identitas sudut ganda, lalu "
        "mengintegrasikannya.",
        [
            "sin²x = (1 − cos 2x)/2 dan cos²x = (1 + cos 2x)/2",
            "Pengulangan untuk pangkat empat",
            "Contoh ∫sin²x dx dan ∫cos⁴x dx",
        ],
        "Pangkat genap tidak menyisakan faktor untuk substitusi, sehingga identitas sudut ganda dipakai untuk "
        "menurunkan pangkatnya. Pada pangkat empat, identitas dipakai dua kali.",
        "Pertama ubah pangkat dengan identitas, lalu integrasikan, kemudian periksa hasilnya, misalnya sin⁴x menjadi "
        "bentuk linear dengan sudut 4x.",
        "Contoh: ∫cos⁴x dx memuat suku 3x/8 dan suku bersudut 2x serta 4x. Latihan: kerjakan ∫sin²x cos²x dx.",
        "Pembahasan tidak membahas pangkat genap yang sangat besar; rumus reduksi untuk bentuk itu menjadi bahan Bab 17.",
        "Subbab ini memakai Subbab A dan menjadi pola pangkat genap.",
        "Memakai identitas Pythagoras pada pangkat genap, sehingga pangkatnya tidak turun dan integran tidak berubah.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 pangkat genap.",
    ),
    s(
        "Hasil kali dengan kedua pangkat ganjil",
        "Pembaca mampu memilih faktor mana yang dipisahkan pada hasil kali dengan dua pangkat ganjil, lalu memilih "
        "pilihan yang paling singkat.",
        [
            "Dua pilihan pemisahan yang sama-sama sah",
            "Pemilihan berdasarkan kesederhanaan hasil",
            "Contoh ∫sin³x cos⁵x dx",
        ],
        "Bila kedua pangkat ganjil, salah satu faktornya dipisahkan dan sisanya diubah dengan identitas. Kedua pilihan "
        "sah, tetapi panjang pekerjaannya dapat berbeda.",
        "Pertama periksa paritas kedua pangkat, lalu pilih faktor yang menyisakan pangkat lebih kecil, kemudian "
        "substitusikan, misalnya sin³x cos⁵x.",
        "Contoh: ∫sin³x cos⁵x dx diselesaikan dengan u = cos x dan sisanya diubah menjadi pangkat dalam cos x. Latihan: "
        "kerjakan ∫sin⁵x cos³x dx.",
        "Pembahasan tidak membahas hasil kali dengan argumen berbeda; bentuk itu dibahas pada Bab 6.",
        "Subbab ini memakai Subbab A dan menjadi latihan pemilihan.",
        "Memisahkan faktor dari fungsi yang salah, sehingga sisa faktornya tidak dapat diubah dengan identitas.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 hasil kali pangkat ganjil.",
    ),
    s(
        "Hasil kali dengan kedua pangkat genap",
        "Pembaca mampu menangani hasil kali dengan kedua pangkat genap, lalu menjelaskan mengapa identitas sudut ganda "
        "dipakai berulang.",
        [
            "Penggunaan identitas sudut ganda pada kedua faktor",
            "Kemunculan suku silang yang tetap perlu disederhanakan",
            "Contoh ∫sin²x cos²x dx",
        ],
        "Pada hasil kali dua pangkat genap, tidak ada faktor yang dapat dipisahkan. Identitas sudut ganda dipakai pada "
        "kedua faktor, lalu suku silangnya disederhanakan lagi.",
        "Pertama ubah kedua faktor, lalu kalikan, kemudian sederhanakan suku silangnya, misalnya sin²x cos²x.",
        "Contoh: ∫sin²x cos²x dx = x/8 − sin(4x)/32 + C. Latihan: kerjakan ∫sin²x cos⁴x dx.",
        "Pembahasan tidak membahas pangkat campuran yang sangat besar; bentuk itu memerlukan rumus reduksi.",
        "Subbab ini memakai Subbab C dan menjadi latihan aljabar.",
        "Melupakan suku silang setelah perkalian, sehingga hasilnya kehilangan sebagian suku.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 kedua pangkat genap.",
    ),
    s(
        "Pangkat ganjil dengan argumen berskala",
        "Pembaca mampu menangani pangkat ganjil yang argumennya berskala, lalu menyesuaikan diferensialnya sebelum "
        "substitusi.",
        [
            "Bentuk sin³(2x) dan cos⁵(3x)",
            "Faktor skala pada diferensial",
            "Contoh ∫sin³(2x) dx",
        ],
        "Argumen berskala menambahkan faktor pada diferensial. Faktor itu harus disertakan agar substitusinya sah, dan "
        "kekeliruan pada tahap ini mengubah hasil secara keseluruhan.",
        "Pertama pisahkan satu faktor seperti biasa, lalu sesuaikan diferensial argumennya, kemudian substitusikan, "
        "misalnya sin³(2x).",
        "Contoh: ∫sin³(2x) dx = −cos(2x)/2 + cos³(2x)/6 + C. Latihan: kerjakan ∫cos³(3x) dx.",
        "Pembahasan tidak membahas argumen yang memuat geseran; geseran tidak mengubah faktor skalanya.",
        "Subbab ini memakai Subbab A dan aturan rantai Buku 04 Bab 8.",
        "Menghilangkan faktor skala argumen, sehingga hasilnya berbeda sebesar konstanta tetap.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 argumen berskala.",
    ),
    s(
        "Kasus batas: pangkat yang memuat argumen berbeda",
        "Pembaca mampu mengenali hasil kali dengan argumen berbeda, lalu memilih rumus hasil kali ke jumlah sebagai "
        "jalan penyelesaian.",
        [
            "Argumen berbeda membatalkan pemisahan faktor",
            "Rumus hasil kali ke jumlah sebagai jalan lain",
            "Contoh ∫sin 2x cos 3x dx",
        ],
        "Bila argumen kedua fungsi berbeda, pemisahan faktor tidak menghasilkan substitusi yang berlaku. Rumus hasil "
        "kali ke jumlah mengubah bentuknya menjadi suku-suku berargumen tunggal.",
        "Pertama periksa argumennya, lalu pilih rumus hasil kali ke jumlah, kemudian integrasikan suku-sukunya, misalnya "
        "sin 2x cos 3x.",
        "Contoh: ∫sin 2x cos 3x dx diubah menjadi dua suku dengan argumen 5x dan x. Latihan: kerjakan ∫cos 2x cos 4x dx.",
        "Pembahasan hanya menandai jalan keluarnya; rincian rumus dibahas pada Bab 6.",
        "Subbab ini menutup Bab 5 dan menjadi jembatan ke Bab 6.",
        "Memaksakan pemisahan faktor pada argumen berbeda, sehingga substitusinya tidak berlaku.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 argumen berbeda.",
    ),
)

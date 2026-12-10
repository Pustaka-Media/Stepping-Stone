# -*- coding: utf-8 -*-
"""bab18_c07.py — Bab 7 Buku 18: Metode Substitusi untuk Optimasi Terbatas Sederhana."""

from _umum import bab_batas as bab, s

S1 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.8 optimasi dengan "
S1 += "substitusi."
S2 = "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §6.4 kendala sederhana."
S3 = "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.8 substitusi kendala."

BAB = bab(
    "Metode Substitusi untuk Optimasi Terbatas Sederhana",
    "Bab ini mengurangi peubah melalui kendala sederhana sebelum optimasi dikerjakan.",
    "Tanpa pengali Lagrange dan tanpa kendala berbentuk kurva tertutup; keduanya dibahas pada Bab 8 sampai Bab 10.",
    s(
        "Menyatakan satu peubah dari kendala",
        "Pembaca mampu menyatakan satu peubah dari persamaan kendala, lalu memeriksa hasilnya dengan substitusi balik.",
        [
            "Pemilihan peubah yang paling mudah dipisahkan",
            "Pemeriksaan dengan substitusi balik",
            "Contoh kendala x + y = 10",
        ],
        "Metode substitusi dimulai dengan menyatakan satu peubah dari persamaan kendala. Pemilihan peubah didasarkan pada "
        "kemudahan aljabarnya, dan hasilnya diperiksa dengan substitusi balik.",
        "Pertama pilih peubah yang mudah dipisahkan, lalu nyatakan dalam peubah lain, kemudian periksa dengan substitusi "
        "balik, misalnya x + y = 10 memberi y = 10 − x.",
        "Contoh: pada kendala x + y = 10 diperoleh y = 10 − x, yang dapat diperiksa dengan x = 3 memberi y = 7. Latihan: "
        "nyatakan y dari kendala 2x + y = 8.",
        "Pembahasan tidak membahas kendala yang tidak dapat dipisahkan; bentuk itu menjadi bahan Bab 8.",
        "Subbab ini memakai laju terbatas Buku 16 Bab 11.",
        "Menyatakan peubah dengan tanda yang salah, sehingga kendalanya tidak lagi dipenuhi.",
        S1,
    ),
    s(
        "Mengubah masalah menjadi satu peubah",
        "Pembaca mampu mengubah masalah terbatas menjadi masalah satu peubah, lalu menyebutkan daerah berlakunya.",
        [
            "Substitusi kendala ke fungsi sasaran",
            "Daerah berlaku peubah yang tersisa",
            "Contoh luas persegi panjang dengan keliling 20",
        ],
        "Setelah satu peubah dinyatakan, fungsi sasaran berubah menjadi fungsi satu peubah. Daerah berlakunya dibaca dari "
        "syarat panjang sisi yang tidak boleh negatif.",
        "Pertama substitusikan kendalanya, lalu tentukan daerah berlakunya, kemudian optimalkan fungsi satu peubah itu, "
        "misalnya luas dengan keliling 20 memberi 10x − x².",
        "Contoh: luas persegi panjang dengan keliling 20 adalah x(10 − x), dengan 0 ≤ x ≤ 10. Latihan: susun fungsi satu "
        "peubah untuk luas dengan keliling 16.",
        "Pembahasan tidak membahas kendala yang menghasilkan fungsi satu peubah berderajat tinggi; derajat tetap rendah.",
        "Subbab ini memakai Subbab A dan fungsi satu peubah Buku 05.",
        "Membuang syarat panjang sisi positif, sehingga muncul jawaban yang tidak bermakna.",
        S2,
    ),
    s(
        "Mengoptimalkan fungsi satu peubah hasil substitusi",
        "Pembaca mampu mengoptimalkan fungsi satu peubah hasil substitusi, lalu menafsirkan jawabannya.",
        [
            "Turunan pertama sama dengan nol",
            "Pemeriksaan titik ujung daerah",
            "Contoh luas 10x − x² pada 0 ≤ x ≤ 10",
        ],
        "Fungsi satu peubah hasil substitusi dioptimalkan dengan turunan pertama yang nol. Titik ujung daerah juga "
        "diperiksa karena nilai ekstrem dapat muncul di sana.",
        "Pertama turunkan fungsinya, lalu cari titik dengan turunan nol, kemudian periksa titik ujungnya, misalnya "
        "10 − 2x memberi x = 5.",
        "Contoh: luas 10x − x² memiliki turunan 10 − 2x yang nol di x = 5, sehingga luas terbesarnya 25 pada persegi 5 "
        "kali 5. Latihan: cari luas terbesar dengan keliling 16.",
        "Pembahasan tidak membahas uji turunan kedua satu peubah secara rinci; pemeriksaan cukup dengan nilai di sekitar "
        "titik.",
        "Subbab ini memakai Subbab B dan optimasi satu peubah Buku 05.",
        "Memeriksa titik dengan turunan nol saja tanpa memeriksa titik ujung daerahnya.",
        S3,
    ),
    s(
        "Menafsirkan jawaban dalam konteks kendala",
        "Pembaca mampu menafsirkan jawaban optimasi terbatas dalam konteks kendalanya, lalu memeriksa kesesuaiannya.",
        [
            "Pemeriksaan jawaban terhadap persamaan kendala",
            "Tafsir ukuran atau biaya yang diperoleh",
            "Contoh persegi 5 kali 5 dengan keliling 20",
        ],
        "Jawaban optimasi terbatas ditafsirkan sebagai ukuran atau besaran yang memenuhi kendala. Pemeriksaannya dilakukan "
        "dengan memasukkan jawaban itu ke persamaan kendalanya.",
        "Pertama periksa jawabannya pada kendala, lalu tafsirkan besarannya, kemudian simpulkan, misalnya 5 kali 5 memenuhi "
        "keliling 20.",
        "Contoh: persegi 5 kali 5 dengan keliling 20 memiliki luas terbesar 25 di antara seluruh persegi panjang "
        "berkeliling 20. Latihan: tafsirkan jawaban luas terbesar dengan keliling 16.",
        "Pembahasan tidak membahas kendala dengan satuan campuran; seluruh besaran memakai satuan yang sama.",
        "Subbab ini memakai Subbab C dan tafsir hasil Buku 16 Bab 21.",
        "Menafsirkan jawaban tanpa memeriksa kendalanya, sehingga jawaban yang melanggar kendala tetap dilaporkan.",
        S1,
    ),
    s(
        "Kasus batas: kendala yang memotong daerah kosong",
        "Pembaca mampu menentukan kendala yang tidak berpotongan dengan daerah berlaku, lalu menjelaskan akibatnya bagi "
        "masalah optimasi.",
        [
            "Kendala di luar jangkauan daerah",
            "Ketiadaan jawaban yang sah",
            "Contoh keliling 20 dengan sisi minimal 6",
        ],
        "Kendala dapat tidak berpotongan dengan daerah berlaku sehingga masalahnya tidak memiliki jawaban sah. Keadaan itu "
        "dikenali dari syarat yang bertentangan sebelum perhitungan dilakukan.",
        "Pertama periksa syarat daerahnya, lalu bandingkan dengan kendalanya, kemudian simpulkan, misalnya sisi minimal 6 "
        "tidak mungkin dengan keliling 20.",
        "Contoh: persegi panjang dengan keliling 20 dan sisi minimal 6 tidak memiliki jawaban sah, karena keliling minimumnya "
        "24. Latihan: periksa kendala luas 100 dengan sisi maksimal 5.",
        "Pembahasan tidak membahas kendala yang hanya bersentuhan di satu titik; bentuk itu diperiksa sebagai kasus tepi.",
        "Subbab ini memakai Subbab A sampai D dan menutup rangkaian metode substitusi.",
        "Memaksakan jawaban aljabar pada kendala yang bertentangan, sehingga muncul panjang sisi negatif.",
        S2,
    ),
)

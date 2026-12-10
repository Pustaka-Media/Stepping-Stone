# -*- coding: utf-8 -*-
"""bab37_c03.py — Bab 3 Buku 37: Formulasi Sistem dari Model yang Saling Terkait."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Modeling with Systems*, formulasi model interaksi."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.1 contoh pemodelan."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.6 catatan pemodelan sistem."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Modeling with Systems*, penyusunan sistem dari neraca besaran."

BAB = bab(
    "Formulasi Sistem dari Model yang Saling Terkait",
    "Bab ini menerjemahkan interaksi beberapa besaran yang berubah bersama menjadi sistem persamaan, dengan langkah yang sama "
    "seperti pemodelan satu persamaan.",
    "Pembahasan dibatasi pada model dengan dua besaran dan laju yang sebanding. Model dengan tunda waktu dan model stokastik "
    "tidak dibahas.",
    s(
        "Langkah formulasi sistem",
        "Pembaca mampu menjalankan langkah formulasi sistem secara berurutan.",
        ["Penetapan besaran", "Neraca laju", "Penulisan hubungan"],
        "Formulasi sistem dimulai dengan menetapkan besaran yang berubah, dilanjutkan neraca laju masuk dan keluar untuk "
        "masing-masing, lalu ditutup dengan menuliskan hubungan antar besaran.",
        "Tetapkan besarannya, susun neraca lajunya, tulis hubungannya, lalu susun sistem persamaannya.",
        "Contoh: dua tangki yang saling mengalirkan air menuntut neraca laju untuk masing-masing tangki. Latihan: susun "
        "langkahnya untuk dua bejana bersuhu berbeda yang bersentuhan.",
        "Pembahasan tidak membahas model dengan aliran berubah bentuk; laju dianggap sebanding.",
        "Subbab ini melanjutkan pemodelan Buku 35 dan menjadi kerangka bab ini.",
        "Menuliskan persamaan tanpa neraca laju sehingga tanda suku masuk dan keluar tertukar.",
        S1,
    ),
    s(
        "Sistem dua tangki yang saling terhubung",
        "Pembaca mampu menyusun sistem untuk dua tangki yang saling mengalirkan zat terlarut.",
        ["Konsentrasi keluar", "Laju aliran", "Tanda suku"],
        "Pada dua tangki terhubung, laju perubahan massa di tiap tangki bergantung pada konsentrasi di tangki asal aliran. "
        "Suku yang keluar dari satu tangki masuk ke tangki lainnya dengan laju yang sama.",
        "Tetapkan laju aliran antar tangki, hitung konsentrasi keluar, lalu susun neraca untuk kedua tangki.",
        "Contoh: tangki A berisi 100 L dengan aliran 5 L/jam ke B dan B mengalir balik 5 L/jam ke A memberi dua persamaan "
        "terkait. Latihan: susun sistem bila aliran balik hanya 3 L/jam.",
        "Pembahasan tidak membahas volume tangki yang berubah; volume dianggap tetap.",
        "Subbab ini melanjutkan model tangki Buku 35 dan menjadi contoh sistem pertama.",
        "Memakai konsentrasi tangki tujuan untuk suku keluar sehingga arah alirannya terbalik.",
        S4,
    ),
    s(
        "Interaksi dua populasi secara umum",
        "Pembaca mampu menyusun sistem interaksi dua populasi dengan tanda yang benar.",
        ["Suku interaksi", "Tanda menguntungkan", "Tanda merugikan"],
        "Pada interaksi dua populasi, suku interaksi berbentuk hasil kali kedua populasi. Tandanya positif bila interaksi "
        "menguntungkan dan negatif bila merugikan.",
        "Tetapkan jenis interaksinya, tulis suku interaksinya, tentukan tandanya, lalu susun kedua persamaannya.",
        "Contoh: interaksi pemangsa-mangsa memberi tanda negatif pada mangsa dan positif pada pemangsa. Latihan: susun sistem "
        "untuk dua spesies yang saling menguntungkan.",
        "Pembahasan tidak membahas interaksi tiga populasi; dua populasi dipakai.",
        "Subbab ini melanjutkan Subbab A dan menyiapkan model Bab 11 sampai Bab 13.",
        "Memberi tanda positif pada kedua suku interaksi padahal interaksinya merugikan salah satu pihak.",
        S2,
    ),
    s(
        "Pemeriksaan dimensi dan tanda",
        "Pembaca mampu memeriksa sistem hasil formulasi dari segi dimensi dan tanda.",
        ["Satuan tiap suku", "Tanda wajar", "Kesetimbangan masuk akal"],
        "Pemeriksaan formulasi mencakup kesesuaian satuan tiap suku, kewajaran tanda, dan kewajaran titik setimbangnya. "
        "Ketidaksesuaian satuan biasanya menandakan koefisien yang salah tempat.",
        "Periksa satuan tiap suku, periksa tandanya, lalu periksa apakah titik setimbangnya masuk akal.",
        "Contoh: suku dengan satuan massa per waktu harus sama satuannya dengan suku lainnya. Latihan: periksa sistem dua tangki "
        "yang disusun pada Subbab B.",
        "Pembahasan tidak membahas kalibrasi parameter dari data; pemeriksaan kewajaran yang dilatih.",
        "Subbab ini melanjutkan Subbab A sampai C dan menjadi pemeriksaan mutu formulasi.",
        "Mengabaikan satuan karena semua angka ditulis tanpa satuan.",
        S3,
    ),
    s(
        "Dari model ke pertanyaan yang dapat dijawab",
        "Pembaca mampu merumuskan pertanyaan yang dapat dijawab oleh model sistem.",
        ["Pertanyaan kualitatif", "Pertanyaan kuantitatif", "Batas model"],
        "Model sistem dapat menjawab pertanyaan kualitatif seperti kestabilan dan pertanyaan kuantitatif seperti nilai akhir. "
        "Pertanyaan yang dipilih harus berada dalam batas keberlakuan modelnya.",
        "Rumuskan pertanyaannya, tentukan jenisnya, periksa apakah modelnya dapat menjawab, lalu catat batasnya.",
        "Contoh: pertanyaan apakah kedua populasi dapat hidup berdampingan bersifat kualitatif dan dapat dijawab lewat titik "
        "tetap. Latihan: rumuskan satu pertanyaan kuantitatif untuk model dua tangki.",
        "Pembahasan tidak membahas peramalan jangka panjang di luar batas model; pertanyaan dalam batas dipakai.",
        "Subbab ini menutup Bab 3 dan menyambung ke penyelesaian eksak Bab 4.",
        "Mengajukan pertanyaan yang menuntut ketelitian data melebihi model yang disusun.",
        S1,
    ),
)

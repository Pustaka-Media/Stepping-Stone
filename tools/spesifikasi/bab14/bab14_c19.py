# -*- coding: utf-8 -*-
"""bab14_c19.py — Bab 19 Buku 14: Tinjauan Terpadu Besaran Kumulatif."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Tinjauan Terpadu Besaran Kumulatif",
    "Bab ini menyatukan seluruh alat buku menjadi satu pandangan. Yang dilatih adalah membaca besaran, memilih model, dan "
    "memeriksa hasil dalam satu alur yang utuh.",
    s(
        "Pola umum besaran kumulatif",
        "Pembaca mampu menjelaskan pola umum besaran kumulatif, lalu menerapkannya pada tiga besaran berbeda.",
        [
            "Laju atau sebaran sebagai integran",
            "Panjang atau luas sebagai pengali",
            "Contoh kerja, massa, dan rata-rata",
        ],
        "Semua besaran dalam buku ini mengikuti satu pola: sebaran atau laju dijumlahkan pada selangnya, dengan panjang atau "
        "luas sebagai pengali. Pola itu memudahkan perpindahan antar besaran.",
        "Pertama kenali sebaran atau lajunya, lalu tentukan pengalinya, kemudian susun integralnya, misalnya tiga besaran "
        "berbeda.",
        "Contoh: kerja memakai gaya sebagai laju terhadap jarak, massa memakai kepadatan sebagai laju terhadap panjang. "
        "Latihan: susun pola untuk nilai rata-rata.",
        "Pembahasan tidak membahas besaran yang tidak berbentuk kumulatif; bentuk itu di luar cakupan buku ini.",
        "Subbab ini merangkum Bab 1 sampai Bab 14.",
        "Memandang setiap besaran sebagai rumus terpisah, sehingga polanya tidak terlihat dan mudah tertukar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 pola besaran.",
    ),
    s(
        "Pemeriksaan tiga tingkat",
        "Pembaca mampu memeriksa hasil besaran pada tiga tingkat, lalu menyusun urutan pemeriksaannya.",
        [
            "Satuan, skala, dan kewajaran angka",
            "Urutan dari cepat ke lambat",
            "Contoh pemeriksaan kerja pompa",
        ],
        "Pemeriksaan besaran dilakukan bertingkat: satuan paling cepat, lalu skala, lalu kewajaran angka. Urutan itu "
        "menangkap sebagian besar kekeliruan dengan biaya kecil.",
        "Pertama periksa satuannya, lalu periksa skalanya, kemudian periksa kewajaran angkanya, misalnya kerja pompa.",
        "Contoh: kerja pompa yang bersatuan newton langsung tertangkap pada tingkat pertama. Latihan: periksa hasil massa "
        "pelat dengan tiga tingkat itu.",
        "Pembahasan tidak membahas pemeriksaan melalui perangkat lunak; pola ini dirancang untuk perhitungan tangan.",
        "Subbab ini memakai Bab 17 Subbab A sampai C dan menjadi patokan pemeriksaan.",
        "Memeriksa kewajaran angka lebih dahulu, sehingga kekeliruan satuan yang mudah terlewat.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 tiga tingkat pemeriksaan.",
    ),
    s(
        "Kesalahan yang paling mahal dan penangkalnya",
        "Pembaca mampu mengenali kekeliruan yang paling mahal, lalu menyebutkan penangkal masing-masing.",
        [
            "Satuan tidak selaras, jarak angkat seragam, dan momen tanpa lengan",
            "Penangkal: penyelarasan, uji dua titik, dan pemeriksaan lengan",
            "Contoh pekerjaan yang berputar",
        ],
        "Kekeliruan pada satuan, jarak angkat, dan lengan momen paling mahal karena mengubah hasil secara menyeluruh. "
        "Penangkalnya sederhana dan dapat dijalankan sebelum perhitungan panjang dimulai.",
        "Pertama kenali kekeliruannya, lalu jalankan penangkalnya, kemudian hitung, misalnya pekerjaan yang berputar.",
        "Contoh: jarak angkat yang dipakai seragam membuat kerja pompa terlalu besar dan sulit dilacak setelah perhitungan. "
        "Latihan: tentukan penangkal untuk momen tanpa lengan.",
        "Pembahasan tidak membahas daftar lengkap kekeliruan; daftar itu sudah ada pada Bab 15.",
        "Subbab ini memakai Bab 15 Subbab A sampai G dan menjadi ringkasan.",
        "Mengulang perhitungan tanpa memperbaiki sumber kekeliruannya, sehingga hasilnya tetap salah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 kekeliruan mahal.",
    ),
    s(
        "Meninjau kembali soal yang tampak sederhana",
        "Pembaca mampu meninjau kembali soal sederhana, lalu menemukan hal yang terlewat pada pandangan pertama.",
        [
            "Contoh gaya tetap dan pegas",
            "Peran titik acuan yang tidak disebut",
            "Pemeriksaan ulang yang menghasilkan koreksi",
        ],
        "Soal yang tampak sederhana sering menyembunyikan asumsi titik acuan atau satuan yang tidak disebut. Peninjauan ulang "
        "dengan pertanyaan yang tepat menemukan asumsi itu.",
        "Pertama tanyakan titik acuannya, lalu tanyakan satuannya, kemudian tanyakan batasnya, misalnya soal pegas.",
        "Contoh: soal pegas yang tidak menyebut posisi setimbang menuntut asumsi yang dinyatakan lebih dahulu. Latihan: "
        "tinjau soal kerja yang tidak menyebut arah gaya.",
        "Pembahasan tidak membahas soal yang datanya memang tidak lengkap; bentuk itu memerlukan asumsi tertulis.",
        "Subbab ini memakai Subbab A sampai C dan menjadi latihan peninjauan.",
        "Menerima jawaban pandangan pertama tanpa meninjau asumsi yang tidak disebut pada soal.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 peninjauan soal.",
    ),
    s(
        "Kasus batas: besaran yang hasilnya nol",
        "Pembaca mampu menjelaskan bagaimana besaran dapat bernilai nol, lalu membedakan nol yang sah dari nol yang keliru.",
        [
            "Kerja nol pada perpindahan tegak lurus gaya",
            "Massa nol pada batas yang berimpit",
            "Pemeriksaan melalui model dan batas",
        ],
        "Hasil nol dapat sah, misalnya kerja oleh gaya yang tegak lurus perpindahan, atau keliru, misalnya batas integral "
        "yang berimpit. Pembedaan keduanya menuntut pemeriksaan model dan batasnya.",
        "Pertama periksa modelnya, lalu periksa batasnya, kemudian tafsirkan hasil nol, misalnya kerja atau massa.",
        "Contoh: gaya yang tegak lurus perpindahan memberi kerja nol yang sah. Latihan: periksa hasil nol pada massa pelat "
        "dengan batas 1 sampai 1.",
        "Pembahasan tidak membahas besaran yang memang dapat nol pada seluruh sistem; bentuk itu jarang dan harus diperiksa "
        "tersendiri.",
        "Subbab ini menutup Bab 19 dan menjadi jembatan ke Bab 20.",
        "Melaporkan hasil nol sebagai jawaban sah tanpa memeriksa batas dan modelnya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 hasil nol.",
    ),
)

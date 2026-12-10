# -*- coding: utf-8 -*-
"""bab14_c16.py — Bab 16 Buku 14: Peta Keputusan Pemilihan Model Integral."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Peta Keputusan Pemilihan Model Integral",
    "Bab ini menyusun seluruh model besaran menjadi satu peta keputusan. Pertanyaan pertama bukan rumus mana yang dipakai, "
    "melainkan besaran apa yang diminta dan laju apa yang tersedia.",
    s(
        "Dua pertanyaan pembuka",
        "Pembaca mampu menetapkan dua pertanyaan pembuka pada soal besaran, lalu memakainya untuk memilih model.",
        [
            "Besaran apa yang diminta",
            "Laju atau sebaran apa yang tersedia",
            "Contoh kerja, massa, dan rata-rata",
        ],
        "Pemilihan model dimulai dari besaran yang diminta dan laju atau sebaran yang tersedia. Kedua jawaban itu menentukan "
        "integrannya, dan rumus baru dipilih setelahnya.",
        "Pertama tanyakan besarannya, lalu tanyakan lajunya, kemudian pilih modelnya, misalnya kerja dan rata-rata.",
        "Contoh: soal yang meminta kerja menyediakan gaya, sedangkan soal yang meminta rata-rata menyediakan fungsi nilainya. "
        "Latihan: tetapkan dua pertanyaan itu untuk soal massa pelat.",
        "Pembahasan tidak membahas soal yang menyediakan dua besaran sekaligus; bentuk itu dipecah menjadi dua bagian.",
        "Subbab ini memakai Bab 1 Subbab A dan menjadi dasar bab ini.",
        "Memilih rumus lebih dahulu, lalu mencocokkan soal dengan rumus itu, sehingga modelnya sering tidak sesuai.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 peta model.",
    ),
    s(
        "Peta model kerja",
        "Pembaca mampu memilih bentuk integral kerja yang sesuai, lalu menuliskan unsur gaya dan jaraknya.",
        [
            "Gaya berubah terhadap posisi",
            "Gaya berat lapisan fluida",
            "Contoh pegas dan tangki",
        ],
        "Model kerja memiliki dua bentuk utama: integral gaya terhadap perpindahan, dan integral berat lapisan terhadap jarak "
        "angkat. Pilihan bentuknya bergantung pada penyajian soalnya.",
        "Pertama periksa penyajian soalnya, lalu pilih bentuk integralnya, kemudian susun unsurnya, misalnya pegas dan "
        "tangki.",
        "Contoh: soal pegas menyediakan gaya sebagai fungsi simpangan, sedangkan soal tangki menyediakan lapisan fluida. "
        "Latihan: pilih bentuk untuk soal mengangkat benda dengan tali.",
        "Pembahasan tidak membahas kerja oleh gaya gesek; bentuk itu menjadi bahan pelajaran fisika.",
        "Subbab ini memakai Subbab A dan Bab 2 sampai Bab 4 serta Bab 13.",
        "Memakai bentuk gaya terhadap perpindahan pada soal tangki, sehingga unsur lapisannya hilang.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.6 peta kerja.",
    ),
    s(
        "Peta model massa dan pusat massa",
        "Pembaca mampu memilih model massa dan pusat massa, lalu menuliskan unsur kepadatan serta lengannya.",
        [
            "Kawat, pelat, dan media berlapis",
            "Lengan momen untuk pusat massa",
            "Contoh kawat dan pelat",
        ],
        "Model massa bergantung pada bentuk bahannya: garis, bidang, atau lapisan. Pusat massa menambahkan lengan momen pada "
        "model massa yang sudah dipilih.",
        "Pertama tentukan bentuk bahannya, lalu susun model massanya, kemudian tambahkan lengannya bila perlu, misalnya kawat "
        "dan pelat.",
        "Contoh: kawat memakai unsur panjang dx, pelat memakai jalur setinggi selisih kurva. Latihan: pilih model untuk media "
        "berlapis.",
        "Pembahasan tidak membahas bahan tiga dimensi; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Subbab A dan Bab 5 sampai Bab 7 serta Bab 11.",
        "Memakai unsur panjang pada pelat, sehingga massanya tidak memperhitungkan lebar jalurnya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 peta massa.",
    ),
    s(
        "Peta model nilai rata-rata",
        "Pembaca mampu memilih model nilai rata-rata, lalu memastikan pembaginya sesuai besaran yang diminta.",
        [
            "Rata-rata fungsi pada selang",
            "Rata-rata laju sebagai laju tetap setara",
            "Contoh laju produksi",
        ],
        "Model nilai rata-rata hanya memiliki satu bentuk integral, tetapi pembaginya bergantung pada besaran yang diminta. "
        "Rata-rata laju memakai panjang waktu, sedangkan rata-rata per satuan memakai jumlah satuan.",
        "Pertama tentukan besaran yang dirata-ratakan, lalu pilih pembaginya, kemudian hitung, misalnya laju produksi.",
        "Contoh: rata-rata laju produksi dibagi panjang waktu, sedangkan rata-rata biaya per satuan dibagi jumlah satuan. "
        "Latihan: pilih pembagi untuk rata-rata kepadatan penduduk.",
        "Pembahasan tidak membahas rata-rata berbobot; bentuk itu menjadi bahan cabang Statistika.",
        "Subbab ini memakai Subbab A dan Bab 8 sampai Bab 10.",
        "Memakai panjang waktu sebagai pembagi rata-rata biaya per satuan, sehingga hasilnya tidak sesuai besaran.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.5 peta rata-rata.",
    ),
    s(
        "Kasus batas: soal yang meminta dua besaran sekaligus",
        "Pembaca mampu memecah soal yang meminta dua besaran, lalu menyusun dua model yang berbeda dari satu penyajian.",
        [
            "Satu penyajian, dua besaran",
            "Pemisahan pekerjaan menjadi dua bagian",
            "Contoh tangki yang diminta volume dan kerja pompanya",
        ],
        "Soal yang meminta dua besaran menuntut dua model, walaupun penyajiannya satu. Pekerjaan dipecah menjadi dua bagian, "
        "dan setiap bagian memakai alatnya sendiri.",
        "Pertama daftar besarannya, lalu susun model setiap besaran, kemudian hitung terpisah, misalnya volume dan kerja "
        "pompa.",
        "Contoh: soal tangki yang meminta isi dan kerja pompa memakai model volume pada Buku 13 dan model kerja di sini. "
        "Latihan: pecah soal yang meminta massa dan pusat massa pelat.",
        "Pembahasan tidak membahas penyajian gabungan dalam satu laporan; bentuk itu dibahas pada Bab 18.",
        "Subbab ini menutup Bab 16 dan menjadi jembatan ke Bab 17.",
        "Memakai satu model untuk dua besaran, sehingga salah satu hasilnya tidak sesuai besaran yang diminta.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 dua besaran.",
    ),
)

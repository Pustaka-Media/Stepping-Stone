# -*- coding: utf-8 -*-
"""bab16_c20.py — Bab 20 Buku 16: Tinjauan Terpadu Turunan Parsial dan Diferensial Total."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Tinjauan Terpadu Turunan Parsial dan Diferensial Total",
    "Bab ini merangkum seluruh alat turunan peubah majemuk dalam satu kerangka penggunaan. Urutan kerjanya tetap: "
    "kenali bentuk masalah, pilih alat, hitung, lalu periksa hasil pada satu titik.",
    "Tanpa rumus baru dan tanpa optimasi; seluruh perhitungan memakai hasil Bab 1 sampai Bab 19.",
    s(
        "Kerangka kerja lima langkah",
        "Pembaca mampu menjalankan kerangka kerja lima langkah untuk soal turunan peubah majemuk, lalu menyebutkan "
        "keluaran tiap langkah.",
        [
            "Langkah mengenali bentuk soal",
            "Langkah memilih alat dan memeriksa hasil",
            "Contoh soal laju gabungan",
        ],
        "Kerangka kerja lima langkah terdiri atas pengenalan bentuk soal, pemilihan alat, perhitungan, tafsir, dan "
        "pemeriksaan. Setiap langkah menghasilkan keluaran yang dapat diperiksa sendiri.",
        "Pertama kenali bentuk soalnya, lalu pilih alatnya, kemudian hitung, tafsirkan, dan periksa, misalnya soal laju "
        "gabungan memakai aturan rantai lalu diperiksa dengan substitusi.",
        "Contoh: soal laju biaya dengan dua bahan bergantung waktu memakai aturan rantai pada langkah dua dan substitusi "
        "pada langkah lima. Latihan: jalankan kerangka lima langkah pada soal taksiran volume balok.",
        "Pembahasan tidak menambah rumus baru; seluruh langkah memakai hasil bab sebelumnya.",
        "Subbab ini merangkum Bab 1 sampai Bab 19.",
        "Melewati langkah tafsir, sehingga hasil hitung tidak pernah dihubungkan dengan besaran nyata.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.4 tinjauan alat turunan.",
    ),
    s(
        "Satu soal dibaca dengan tiga alat",
        "Pembaca mampu membaca satu soal dengan tiga alat berbeda, lalu membandingkan jawaban yang dihasilkan.",
        [
            "Pembacaan dengan turunan parsial",
            "Pembacaan dengan diferensial total dan aturan rantai",
            "Contoh volume silinder",
        ],
        "Satu soal dapat dibaca dengan beberapa alat, dan hasilnya harus saling sesuai. Perbandingan itu memperkuat "
        "keyakinan pada jawaban sekaligus memeriksa pemilihan alat.",
        "Pertama baca soal dengan turunan parsial, lalu dengan diferensial total, kemudian dengan aturan rantai bila ada "
        "ketergantungan, misalnya volume silinder dengan tinggi bergantung jari-jari.",
        "Contoh: volume silinder dengan h bergantung r dibaca dengan aturan rantai sebagai 6πr² dr, dan hasil yang sama "
        "diperoleh dari substitusi langsung. Latihan: baca soal luas persegi panjang dengan sisi bergantung waktu memakai "
        "dua alat.",
        "Pembahasan tidak membahas soal yang hanya dapat dibaca satu alat; seluruh contoh dapat diperiksa dua cara.",
        "Subbab ini memakai Bab 9 dan Bab 14.",
        "Membandingkan dua alat yang sebenarnya memakai asumsi berbeda, sehingga selisihnya bukan kekeliruan.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.5 beberapa alat untuk satu soal.",
    ),
    s(
        "Menilai ketelitian taksiran",
        "Pembaca mampu menilai ketelitian taksiran diferensial, lalu memutuskan apakah taksiran itu memadai untuk "
        "keperluan soal.",
        [
            "Penyimpangan relatif sebagai ukuran",
            "Pengaruh besar perubahan peubah",
            "Contoh taksiran volume dengan perubahan 0,1 dan 0,5",
        ],
        "Ketelitian taksiran dinilai dari penyimpangan relatif terhadap perubahan sebenarnya. Perubahan kecil memberi "
        "penyimpangan kecil, sedangkan perubahan besar memperbesar penyimpangan.",
        "Pertama hitung perubahan sebenarnya, lalu bandingkan dengan taksiran, kemudian hitung penyimpangan relatifnya, "
        "misalnya perubahan 0,1 memberi penyimpangan di bawah lima persen.",
        "Contoh: taksiran perubahan luas persegi sisi 10 dengan perubahan 0,1 menyimpang sekitar 0,5 persen, sedangkan "
        "perubahan 0,5 menyimpang lebih dari dua persen. Latihan: nilai ketelitian taksiran volume kubus sisi 5 dengan "
        "perubahan 0,2.",
        "Pembahasan tidak membahas kriteria penerimaan formal; ambang lima persen dipakai sebagai patokan praktis.",
        "Subbab ini memakai Bab 7 dan Bab 14.",
        "Menyimpulkan taksiran selalu tepat karena rumusnya benar, tanpa menghitung penyimpangannya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 ketelitian taksiran.",
    ),
    s(
        "Meninjau kembali hasil yang mencurigakan",
        "Pembaca mampu menandai hasil yang mencurigakan pada turunan peubah majemuk, lalu menelusuri penyebabnya.",
        [
            "Ciri hasil mencurigakan: satuan, tanda, atau besar",
            "Penelusuran dari hasil kembali ke langkah alat",
            "Contoh laju parsial yang berlebihan besar",
        ],
        "Hasil yang mencurigakan pada turunan peubah majemuk memiliki ciri satuan yang tidak sesuai, tanda yang "
        "berlawanan dengan tafsir, atau besar yang jauh dari taksiran. Penelusuran dimulai dari langkah pemilihan alat.",
        "Pertama tandai cirinya, lalu periksa alat yang dipilih, kemudian periksa titik substitusinya, misalnya laju 250 "
        "pada model berskala puluhan menandakan salah titik.",
        "Contoh: laju ∂P/∂x = 250 pada model dengan koefisien 20 menandakan titik substitusi yang keliru. Latihan: "
        "telusuri penyebab laju negatif pada model pendapatan yang seharusnya naik.",
        "Pembahasan tidak memakai perangkat lunak pemeriksa; penelusuran dikerjakan dengan tangan pada tiap langkah.",
        "Subbab ini memakai Bab 15 dan menutup rangkaian tinjauan bersama daftar pemeriksa akhir.",
        "Menerima hasil mencurigakan karena angkanya bulat, tanpa menelusuri alat dan titiknya.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.4 penelusuran hasil mencurigakan.",
    ),
    s(
        "Daftar pemeriksa akhir",
        "Pembaca mampu menjalankan daftar pemeriksa akhir, lalu memutuskan apakah jawaban sudah lengkap dan layak.",
        [
            "Pemeriksaan arah dan lambang",
            "Pemeriksaan satuan, tafsir, dan titik uji",
            "Contoh daftar lima butir",
        ],
        "Daftar pemeriksa akhir memuat lima butir: arah turunan, lambang, satuan, tafsir, dan satu titik uji. Kelima butir "
        "itu menutup kekeliruan yang paling sering muncul.",
        "Pertama periksa arah dan lambangnya, lalu satuannya, kemudian tafsir dan titik ujinya, misalnya ∂P/∂x = 30 "
        "diperiksa pada titik (10, 5).",
        "Contoh: hasil ∂P/∂x = 30 dengan satuan juta rupiah per unit dan tafsir yang benar lolos seluruh butir daftar "
        "periksa. Latihan: jalankan daftar periksa pada hasil ∂C/∂y = 16.",
        "Pembahasan tidak membahas penilaian formal; daftar periksa dipakai sendiri oleh pembaca.",
        "Subbab ini memakai Bab 15 dan menutup rangkaian tinjauan.",
        "Melampaui butir tafsir karena hasil hitung sudah benar, sehingga kalimat tafsirnya tetap keliru.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §12.4 daftar pemeriksa akhir.",
    ),
)

# -*- coding: utf-8 -*-
"""bab13_c17.py — Bab 17 Buku 13: Latihan Memilih Metode Volume."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Latihan Memilih Cakram, Cincin, Selimut, atau Penampang",
    "Bab ini berisi latihan pemilihan metode pada bentuk-bentuk yang mirip. Yang dilatih bukan perhitungan panjang, "
    "melainkan ketepatan memilih alat sebelum menghitung.",
    s(
        "Empat bentuk yang mirip dan metodenya",
        "Pembaca mampu memilih metode untuk empat daerah yang mirip, lalu menuliskan alasannya.",
        [
            "Daerah yang menyentuh sumbu dan yang berlubang",
            "Potongan tegak lurus dan potongan sejajar",
            "Contoh empat daerah pada sumbu yang sama",
        ],
        "Empat daerah yang mirip dapat menuntut metode berbeda karena letaknya terhadap sumbu dan arah potongannya. "
        "Alasannya ditulis bersama pilihan metodenya.",
        "Pertama periksa letak daerahnya, lalu periksa arah potongannya, kemudian pilih metodenya, misalnya empat daerah "
        "pada sumbu yang sama.",
        "Contoh: daerah yang menyentuh sumbu memakai cakram, sedangkan daerah berlubang memakai cincin. Latihan: pilih "
        "metode untuk daerah antara y = x² dan y = 2 − x.",
        "Pembahasan tidak memuat kunci jawaban terpisah; alasan pemilihan menjadi bagian penilaiannya.",
        "Subbab ini memakai Bab 6 Subbab B dan menjadi latihan pembuka.",
        "Memilih metode dari bentuk rumusnya, bukan dari letak daerah dan arah potongannya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 latihan metode.",
    ),
    s(
        "Daerah yang memerlukan penampang melintang",
        "Pembaca mampu mengenali soal yang menuntut penampang melintang, lalu menyusun luas penampangnya.",
        [
            "Bentuk penampang disebutkan pada soal",
            "Alas bebas dan bukan hasil putaran",
            "Contoh alas lingkaran dengan penampang persegi",
        ],
        "Soal dengan bentuk penampang yang disebutkan menuntut metode penampang melintang, bukan metode benda putar. "
        "Penentuan luas penampangnya menjadi inti pekerjaan.",
        "Pertama baca bentuk penampangnya, lalu susun luasnya, kemudian integralkan pada alas, misalnya alas lingkaran.",
        "Contoh: alas lingkaran dengan penampang persegi menuntut luas sisi kuadrat, bukan luas lingkaran. Latihan: susun "
        "luas penampang untuk alas persegi dengan penampang segitiga.",
        "Pembahasan tidak membahas penampang yang berubah bentuk sepanjang alas; bentuk itu jarang dan di luar cakupan.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi latihan pembeda.",
        "Memakai metode benda putar pada soal penampang, sehingga unsur jari-jarinya tidak relevan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 latihan penampang.",
    ),
    s(
        "Latihan dengan satu daerah dan dua sumbu",
        "Pembaca mampu menghitung volume satu daerah terhadap dua sumbu berbeda, lalu membandingkan hasilnya.",
        [
            "Sumbu putar berbeda memberi benda berbeda",
            "Metode yang sesuai untuk setiap sumbu",
            "Contoh daerah antara y = x² dan y = 1",
        ],
        "Satu daerah yang diputar terhadap sumbu berbeda menghasilkan benda yang berbeda. Perbandingan itu memperlihatkan "
        "bahwa sumbu putar adalah bagian dari soal, bukan pilihan bebas.",
        "Pertama tentukan sumbunya, lalu pilih metodenya, kemudian hitung dan bandingkan, misalnya daerah antara y = x² dan "
        "y = 1.",
        "Contoh: daerah antara y = x² dan y = 1 yang diputar terhadap sumbu x memberi cincin, dan terhadap sumbu y memberi "
        "selimut. Latihan: hitung volume daerah yang sama terhadap y = 2.",
        "Pembahasan tidak membahas hasil numerik kedua volume; yang ditekankan adalah pemilihan metode.",
        "Subbab ini memakai Subbab A dan Bab 6 Subbab D.",
        "Menganggap kedua sumbu memberi volume yang sama, sehingga salah satu hasilnya tidak diperiksa.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 satu daerah dua sumbu.",
    ),
    s(
        "Latihan membaca soal cerita",
        "Pembaca mampu menerjemahkan soal cerita menjadi model integral, lalu memilih metodenya.",
        [
            "Kata kunci pada soal cerita",
            "Penetapan sumbu dan batas dari cerita",
            "Contoh tangki dan galian",
        ],
        "Soal cerita menuntut penerjemahan kata kunci menjadi model: benda apa yang dibentuk, sumbu mana yang menjadi "
        "acuan, dan batas mana yang berlaku.",
        "Pertama cari kata kunci bentuknya, lalu tetapkan sumbu dan batasnya, kemudian susun integralnya, misalnya soal "
        "tangki.",
        "Contoh: soal tentang tangki kerucut terbalik menetapkan sumbu tegak sebagai acuan dan jari-jari sebagai fungsi "
        "ketinggian. Latihan: terjemahkan soal galian trapesium menjadi model.",
        "Pembahasan tidak membahas soal cerita yang datanya tidak lengkap; bentuk itu memerlukan asumsi yang dinyatakan.",
        "Subbab ini memakai Subbab A sampai C dan Bab 12 Subbab A.",
        "Menetapkan sumbu tanpa dasar pada cerita, sehingga modelnya tidak sesuai benda yang dimaksud.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 latihan soal cerita.",
    ),
    s(
        "Kasus batas: soal yang menyebut metode tertentu",
        "Pembaca mampu menangani soal yang menyebut metode tertentu, lalu memeriksa apakah metodenya memang berlaku.",
        [
            "Permintaan metode pada soal",
            "Pemeriksaan keberlakuan metode itu",
            "Contoh permintaan selimut pada daerah berlubang",
        ],
        "Soal kadang menyebut metode tertentu. Metode itu tetap harus diperiksa keberlakuannya, karena permintaan pada soal "
        "tidak menjamin modelnya sesuai.",
        "Pertama baca permintaan metodenya, lalu periksa keberlakuannya, kemudian kerjakan atau jelaskan mengapa tidak "
        "berlaku, misalnya permintaan selimut.",
        "Contoh: permintaan selimut pada daerah yang melintasi garis putar tidak dapat dipenuhi dengan satu integral. "
        "Latihan: periksa permintaan cakram pada daerah berlubang.",
        "Pembahasan tidak membahas penilaian soal yang keliru; yang dilatih adalah kejujuran memeriksa keberlakuan.",
        "Subbab ini menutup Bab 17 dan menjadi jembatan ke Bab 18.",
        "Mengerjakan metode yang diminta tanpa memeriksa apakah metode itu berlaku pada daerahnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 metode yang diminta.",
    ),
)

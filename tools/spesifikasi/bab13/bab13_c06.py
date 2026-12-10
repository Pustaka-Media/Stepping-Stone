# -*- coding: utf-8 -*-
"""bab13_c06.py — Bab 6 Buku 13: Pemilihan Metode Volume dan Peta Keputusan."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pemilihan Metode Volume dan Peta Keputusan",
    "Bab ini menyusun keempat metode volume menjadi satu peta keputusan. Metode dipilih dari letak daerah terhadap sumbu "
    "putar dan dari kemudahan penulisan fungsinya.",
    s(
        "Dua pertanyaan penentu pilihan",
        "Pembaca mampu menetapkan dua pertanyaan penentu pilihan metode, lalu memakainya pada satu contoh.",
        [
            "Apakah daerah menyentuh sumbu putar",
            "Apakah fungsi mudah ditulis terhadap peubah integrasi",
            "Contoh daerah antara y = x dan y = x²",
        ],
        "Pemilihan metode hanya bergantung pada dua pertanyaan: apakah daerah menyentuh sumbu putar, dan apakah fungsinya "
        "mudah ditulis terhadap peubah integrasi.",
        "Pertama tanyakan letak daerahnya, lalu tanyakan kemudahan penulisannya, kemudian pilih metodenya, misalnya "
        "y = x dan y = x².",
        "Contoh: daerah antara y = x dan y = x² menyentuh titik asal sehingga memakai cincin dengan jari-jari dalam nol di "
        "satu titik. Latihan: tetapkan dua pertanyaan itu untuk daerah antara y = x² dan y = 1.",
        "Pembahasan tidak membahas pemilihan melalui gambar berskala; gambar hanya alat bantu.",
        "Subbab ini memakai Bab 2 sampai Bab 5 dan menjadi dasar bab ini.",
        "Memilih metode berdasarkan kebiasaan, bukan berdasarkan dua pertanyaan penentu itu.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 peta metode.",
    ),
    s(
        "Peta keputusan cakram, cincin, dan selimut",
        "Pembaca mampu memakai peta keputusan untuk memilih antara cakram, cincin, dan selimut, lalu menuliskan "
        "alasannya.",
        [
            "Cakram: daerah menyentuh sumbu putar dan potongan tegak lurus",
            "Cincin: daerah berlubang dengan potongan tegak lurus",
            "Selimut: potongan sejajar sumbu putar",
        ],
        "Peta keputusan memetakan letak daerah dan arah potongan ke metode yang dipakai. Arah potongan menentukan apakah "
        "metode cakram-cincin atau selimut yang dipilih.",
        "Pertama periksa arah potongannya, lalu periksa letak daerahnya, kemudian pilih metodenya, misalnya tiga daerah "
        "berbeda.",
        "Contoh: potongan tegak lurus pada daerah berlubang memakai cincin, sedangkan potongan sejajar sumbu memakai "
        "selimut. Latihan: pilih metode untuk daerah antara y = x² dan y = 2x terhadap sumbu x.",
        "Pembahasan tidak membahas metode penampang melintang di dalam peta; metode itu dipakai bila bentuk penampangnya "
        "diberikan.",
        "Subbab ini memakai Subbab A dan Bab 3 Subbab E serta Bab 4 Subbab D.",
        "Memilih selimut pada potongan yang tegak lurus sumbu putar, sehingga unsur selimutnya tidak sesuai.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.2 peta keputusan.",
    ),
    s(
        "Peta keputusan untuk penampang melintang",
        "Pembaca mampu menempatkan metode penampang melintang pada peta, lalu memakainya ketika bentuk penampang "
        "diberikan.",
        [
            "Penampang diberikan bentuknya",
            "Alas bebas, bukan daerah antara dua kurva",
            "Contoh alas segitiga dengan penampang persegi",
        ],
        "Metode penampang melintang dipakai ketika bentuk penampangnya diberikan, bukan ketika daerahnya diputar. Alasnya "
        "boleh berupa daerah apa pun yang batasnya jelas.",
        "Pertama periksa apakah bentuk penampang diberikan, lalu susun luasnya, kemudian integralkan pada alas, misalnya "
        "alas segitiga.",
        "Contoh: alas segitiga dengan penampang persegi tidak termasuk benda putar, tetapi tetap dihitung dengan prinsip "
        "penjumlahan. Latihan: pilih metode untuk alas lingkaran dengan penampang persegi.",
        "Pembahasan tidak membahas benda yang penampangnya diberikan hanya melalui gambar tanpa ukuran; bentuk itu "
        "memerlukan pembacaan tambahan.",
        "Subbab ini memakai Subbab B dan Bab 5 Subbab A.",
        "Memakai metode benda putar pada alas yang bentuk penampangnya diberikan, sehingga modelnya tidak sesuai.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.2 peta penampang.",
    ),
    s(
        "Perbandingan panjang pekerjaan dua metode",
        "Pembaca mampu membandingkan panjang pekerjaan dua metode pada satu daerah, lalu memilih yang lebih efisien.",
        [
            "Contoh daerah antara y = x² dan y = 2 − x",
            "Selimut dengan satu integral",
            "Cincin dengan penguraian fungsi",
        ],
        "Sebagian daerah dapat dihitung dengan dua metode, tetapi salah satunya jauh lebih panjang. Perbandingan dilakukan "
        "sebelum memulai, bukan setelah pekerjaan selesai.",
        "Pertama susun kedua integralnya, lalu bandingkan panjangnya, kemudian pilih yang lebih singkat, misalnya "
        "y = x² dan y = 2 − x.",
        "Contoh: daerah antara y = x² dan y = 2 − x lebih singkat dengan selimut terhadap sumbu y. Latihan: bandingkan "
        "untuk daerah antara y = x² dan y = 4 terhadap sumbu x.",
        "Pembahasan tidak mengukur panjang pekerjaan secara kuantitatif; yang dibandingkan adalah jumlah langkah.",
        "Subbab ini memakai Subbab B dan menjadi latihan pemilihan.",
        "Memulai dengan metode yang lebih panjang tanpa membandingkan, sehingga pekerjaan berlipat.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.2 perbandingan metode.",
    ),
    s(
        "Kasus batas: dua metode yang sama panjangnya",
        "Pembaca mampu menangani keadaan ketika dua metode sama panjangnya, lalu memilih berdasarkan risiko keliru.",
        [
            "Contoh daerah simetris",
            "Risiko keliru pada masing-masing metode",
            "Pilihan berdasarkan pemeriksaan yang tersedia",
        ],
        "Ketika dua metode sama panjang, pilihan dijatuhkan pada metode dengan risiko keliru lebih kecil. Pemeriksaan yang "
        "tersedia, misalnya uji dimensi, ikut menentukan pilihan itu.",
        "Pertama bandingkan panjangnya, lalu bandingkan risikonya, kemudian pilih, misalnya daerah simetris.",
        "Contoh: pada daerah simetris, metode cincin lebih mudah diperiksa dengan uji skala daripada selimut. Latihan: "
        "pilih metode untuk daerah antara y = x² dan y = 1 terhadap sumbu x.",
        "Pembahasan tidak membahas pemilihan melalui perangkat lunak; pilihan tetap dibuat oleh perancang soal.",
        "Subbab ini menutup Bab 6 dan menjadi jembatan ke Bab 7.",
        "Memilih metode yang lebih rawan keliru hanya karena tampak lebih singkat pada awalnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.2 risiko metode.",
    ),
)

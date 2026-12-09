# -*- coding: utf-8 -*-
"""bab13_c15.py — Bab 15 Buku 13: Batas Cakupan Integral Satu Peubah."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Batas Cakupan: Apa yang Tidak Diselesaikan Integral Satu Peubah",
    "Bab ini menandai tepi buku. Sebagian persoalan geometri tampak cocok dengan integral satu peubah, tetapi "
    "sesungguhnya menuntut alat lain, dan pengakuan itu mencegah pemaksaan model.",
    s(
        "Persoalan yang menuntut integral lipat",
        "Pembaca mampu mengenali persoalan yang menuntut integral lipat, lalu menyebutkan buku yang membahasnya.",
        [
            "Volume benda dengan penampang yang berubah dua arah",
            "Luas permukaan yang tidak dibentuk putaran",
            "Contoh volume balok yang dipotong miring dua arah",
        ],
        "Persoalan yang berubah pada dua arah tidak dapat diselesaikan integral satu peubah. Alatnya adalah integral lipat "
        "yang menjadi bahan Buku 19.",
        "Pertama periksa jumlah arah perubahannya, lalu pilih alat yang sesuai, kemudian arahkan pembaca, misalnya volume "
        "dengan dua arah perubahan.",
        "Contoh: volume daerah yang batasnya berubah pada dua arah menuntut integral lipat, bukan integral tunggal. "
        "Latihan: tentukan jumlah arah perubahan pada luas permukaan bola.",
        "Pembahasan tidak membahas integral lipat; bentuk itu menjadi bahan Buku 19.",
        "Subbab ini memakai Bab 5 Subbab A dan menjadi batas pertama.",
        "Memaksakan integral satu peubah pada persoalan dua arah, sehingga sebagian perubahan diabaikan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §15.1 batas integral tunggal.",
    ),
    s(
        "Persoalan yang menuntut geometri ruang",
        "Pembaca mampu memilah persoalan yang menuntut geometri ruang, lalu menjelaskan alasannya.",
        [
            "Ukuran bangun ruang yang tidak dibentuk putaran",
            "Luas permukaan bangun sembarang",
            "Contoh luas permukaan limas",
        ],
        "Sebagian persoalan geometri ruang tidak berasal dari putaran dan tidak memerlukan integral. Penyelesaiannya menjadi "
        "bahan Buku 15, dan integral hanya dipakai bila bentuknya memang dibentuk kurva.",
        "Pertama periksa asal bentuknya, lalu pilih alatnya, kemudian arahkan pembaca, misalnya luas permukaan limas.",
        "Contoh: luas permukaan limas dihitung dengan geometri ruang, bukan dengan integral permukaan putar. Latihan: "
        "tentukan alat untuk volume prisma miring.",
        "Pembahasan tidak membahas geometri ruang secara rinci; bentuk itu menjadi bahan Buku 15.",
        "Subbab ini memakai Subbab A dan menjadi batas kedua.",
        "Memakai rumus permukaan putar pada bangun yang tidak dibentuk putaran.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §8.3 batas geometri ruang.",
    ),
    s(
        "Persoalan fisis yang menuntut besaran lain",
        "Pembaca mampu memisahkan persoalan fisis yang menuntut kerja, massa, atau rata-rata, lalu mengarahkannya ke "
        "Buku 14.",
        [
            "Kerja, massa, dan pusat massa",
            "Nilai rata-rata sebagai besaran tersendiri",
            "Contoh kerja memompa air",
        ],
        "Persoalan fisis yang menuntut kerja, massa, atau nilai rata-rata bukan cakupan buku ini. Pembahasannya ada pada "
        "Buku 14, walaupun alat integralnya sama.",
        "Pertama kenali besarannya, lalu arahkan ke buku yang sesuai, kemudian lanjutkan dengan alat yang sama, misalnya "
        "kerja memompa air.",
        "Contoh: kerja memompa air dari tangki dibahas pada Buku 14, bukan di sini. Latihan: tentukan besaran pada soal "
        "massa kawat.",
        "Pembahasan tidak membahas kerja dan massa; keduanya menjadi bahan Buku 14.",
        "Subbab ini memakai Subbab A dan menjadi batas ketiga.",
        "Menyelesaikan persoalan kerja dengan rumus volume, sehingga besarannya tidak sesuai.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 batas besaran fisis.",
    ),
    s(
        "Persoalan yang menuntut deret dan aproksimasi",
        "Pembaca mampu mengenali persoalan yang menuntut deret, lalu mengarahkannya ke buku yang sesuai.",
        [
            "Fungsi yang dinyatakan melalui deret",
            "Aproksimasi fungsi dengan polinomial",
            "Contoh integran yang hanya diketahui melalui deret",
        ],
        "Sebagian integran hanya diketahui melalui deret, sehingga integrasinya menuntut alat dari Buku 32. Pengenalan dini "
        "mencegah pemaksaan teknik integrasi yang tidak berlaku.",
        "Pertama periksa penyajian integrannya, lalu pilih alatnya, kemudian arahkan pembaca, misalnya integran berbentuk "
        "deret.",
        "Contoh: integran yang hanya tersedia sebagai deret pangkat diselesaikan dengan integrasi suku demi suku. Latihan: "
        "tentukan alat untuk integran yang dinyatakan sebagai polinomial Taylor.",
        "Pembahasan tidak membahas deret pangkat; bentuk itu menjadi bahan Buku 32.",
        "Subbab ini memakai Subbab A dan menjadi batas keempat.",
        "Memakai teknik integrasi dasar pada integran yang hanya diketahui melalui deret, sehingga hasilnya tidak sah.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §6.1 batas deret.",
    ),
    s(
        "Kasus batas: persoalan yang tampak satu peubah tetapi bukan",
        "Pembaca mampu mengenali persoalan yang tampak satu peubah tetapi sebenarnya bukan, lalu menjelaskan sumber "
        "kekeliruannya.",
        [
            "Benda yang bentuknya berubah pada dua arah",
            "Daerah yang batasnya bergantung pada dua peubah",
            "Contoh permukaan yang tidak simetris",
        ],
        "Sebagian persoalan tampak satu peubah karena penyajiannya sederhana, padahal perubahannya terjadi pada dua arah. "
        "Pengenalan itu menuntut pemeriksaan batas dan bentuknya lebih dahulu.",
        "Pertama periksa batasnya, lalu periksa arah perubahannya, kemudian pilih alatnya, misalnya permukaan tidak "
        "simetris.",
        "Contoh: permukaan yang tidak simetris terhadap sumbu putar tidak dapat dihitung dengan rumus permukaan putar. "
        "Latihan: periksa simetri pada daerah yang batasnya dua kurva miring.",
        "Pembahasan tidak membahas uji simetri secara formal; pemeriksaan dilakukan dengan membandingkan kedua sisi.",
        "Subbab ini menutup Bab 15 dan menjadi peringatan bagi Bab 16.",
        "Menganggap setiap persoalan geometri cocok dengan integral satu peubah karena bentuk rumusnya mirip.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §6.5 batas simetri.",
    ),
)

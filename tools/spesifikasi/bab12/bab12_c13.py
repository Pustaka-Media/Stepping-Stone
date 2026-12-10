# -*- coding: utf-8 -*-
"""bab12_c13.py — Bab 13 Buku 12: Uji Kekonvergenan untuk Integran Tak Bertanda."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Uji Kekonvergenan untuk Integran Tak Bertanda",
    "Bab ini menggarap integran yang nilainya berubah tanda. Nilai mutlak menjadi jembatan, dan bila jembatan itu "
    "gagal, sifat ayunan tanda yang dipakai.",
    s(
        "Mengapa uji lama tidak langsung berlaku",
        "Pembaca mampu menjelaskan mengapa uji perbandingan tidak berlaku langsung pada integran bertanda, lalu "
        "menyebutkan jalan keluarnya.",
        [
            "Perbandingan menuntut integran tak negatif",
            "Nilai mutlak sebagai jalan keluar pertama",
            "Contoh sin x/x²",
        ],
        "Uji perbandingan dan uji pangkat dibangun untuk integran tak negatif. Pada integran bertanda, keduanya tidak "
        "dapat dipakai langsung dan memerlukan nilai mutlak sebagai perantara.",
        "Pertama periksa tandanya, lalu ambil nilai mutlak bila perlu, kemudian terapkan uji yang sesuai, misalnya "
        "sin x/x².",
        "Contoh: sin x/x² berubah tanda, tetapi |sin x/x²| dapat dibandingkan dengan 1/x². Latihan: periksa tanda "
        "cos x/√x.",
        "Pembahasan tidak membahas uji yang langsung dirancang untuk integran bertanda; uji itu di luar cakupan buku ini.",
        "Subbab ini memakai Bab 5 Subbab A dan Bab 9 Subbab A.",
        "Menerapkan uji perbandingan langsung pada integran bertanda, sehingga kesimpulannya tidak sah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 integran bertanda.",
    ),
    s(
        "Jalan mutlak yang berhasil",
        "Pembaca mampu membuktikan kekonvergenan melalui nilai mutlak, lalu menyatakan jenis konvergensinya.",
        [
            "Pembanding nilai mutlak yang konvergen",
            "Kesimpulan konvergensi mutlak",
            "Contoh sin x/x²",
        ],
        "Bila nilai mutlak integrannya lebih kecil daripada pembanding yang konvergen, integralnya konvergen mutlak. "
        "Kesimpulan itu lebih kuat daripada konvergensi biasa.",
        "Pertama ambil nilai mutlaknya, lalu bandingkan dengan pembanding, kemudian simpulkan kemutlakannya, misalnya "
        "sin x/x².",
        "Contoh: ∫₁^∞ sin x/x² dx konvergen mutlak karena dibatasi 1/x². Latihan: uji ∫₁^∞ cos 3x/x³ dx.",
        "Pembahasan tidak membahas kasus pembanding yang hanya memberi konvergensi bersyarat.",
        "Subbab ini memakai Subbab A dan Bab 9 Subbab B.",
        "Menyimpulkan konvergensi tanpa menyebut jenisnya, sehingga kekuatan kesimpulannya tidak jelas.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.7 jalan mutlak.",
    ),
    s(
        "Jalan ayunan tanda ketika nilai mutlak gagal",
        "Pembaca mampu menunjukkan kekonvergenan yang hanya bersumber pada ayunan tanda, lalu menyebut syaratnya.",
        [
            "Contoh sin x/x",
            "Amplitudo yang mengecil menuju nol",
            "Kesimpulan konvergensi bersyarat",
        ],
        "Ketika nilai mutlaknya divergen, kekonvergenan masih mungkin terjadi karena ayunan tanda. Syaratnya adalah "
        "amplitudo yang mengecil menuju nol secara teratur.",
        "Pertama tunjukkan nilai mutlaknya divergen, lalu periksa pengecilan amplitudonya, kemudian simpulkan, misalnya "
        "sin x/x.",
        "Contoh: ∫₁^∞ sin x/x dx konvergen bersyarat karena amplitudonya mengecil menuju nol. Latihan: tentukan jenis "
        "konvergensi ∫₁^∞ sin x/√x dx.",
        "Pembahasan tidak membahas bukti formal melalui uji Dirichlet; bukti itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab B dan Bab 9 Subbab C.",
        "Menyimpulkan divergen dari divergensi nilai mutlak, padahal ayunan tanda masih dapat menyelamatkannya.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.5 ayunan tanda.",
    ),
    s(
        "Ayunan yang tidak menolong",
        "Pembaca mampu mengenali ayunan tanda yang tidak menolong, lalu menyimpulkan divergensi dengan benar.",
        [
            "Contoh sin x dan cos x pada [0, ∞)",
            "Amplitudo yang tidak mengecil",
            "Bedanya dengan amplitudo mengecil",
        ],
        "Ayunan tanda hanya menolong bila amplitudonya mengecil menuju nol. Bila amplitudonya tetap, integralnya "
        "divergen walaupun tandanya berubah-ubah.",
        "Pertama periksa amplitudonya, lalu tentukan apakah ia mengecil, kemudian simpulkan, misalnya sin x.",
        "Contoh: ∫₀^∞ sin x dx divergen karena amplitudonya tetap satu. Latihan: tentukan status ∫₀^∞ sin x/√x dx.",
        "Pembahasan tidak membahas nilai utama; bentuk itu di luar cakupan buku ini.",
        "Subbab ini memakai Subbab C dan menjadi pasangan pembedanya.",
        "Menyimpulkan konvergen hanya karena tandanya berganti-ganti, tanpa memeriksa amplitudonya.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.7 ayunan tanpa pengecilan.",
    ),
    s(
        "Kasus batas: ayunan yang berimpit dengan titik kejanggalan",
        "Pembaca mampu menangani ayunan tanda di dekat titik kejanggalan, lalu memisahkan kedua persoalan itu.",
        [
            "Contoh sin(1/x) di dekat nol",
            "Persoalan kejanggalan dan persoalan ayunan",
            "Pemecahan menjadi dua pemeriksaan",
        ],
        "Ayunan tanda di dekat titik kejanggalan menuntut dua pemeriksaan terpisah: kejanggalannya dan ayunannya. "
        "Mencampur keduanya membuat kesimpulannya tidak sah.",
        "Pertama periksa kejanggalannya, lalu periksa ayunannya, kemudian gabungkan kesimpulannya, misalnya sin(1/x).",
        "Contoh: sin(1/x) berayun tak terhingga di dekat nol sehingga integralnya divergen. Latihan: periksa "
        "x sin(1/x) di dekat nol.",
        "Pembahasan tidak membahas fungsi berayun tak terbatas secara formal; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 13 dan menjadi peringatan bagi Bab 18.",
        "Menganggap ayunan selalu menyelamatkan integral, sehingga kejanggalan yang sebenarnya diabaikan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.8 ayunan di dekat "
        "kejanggalan.",
    ),
)

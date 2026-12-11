# -*- coding: utf-8 -*-
"""bab06_c10.py — Bab 10 Buku 06: Ekstrem Fungsi Trigonometri dan Periodik."""

from _umum import bab, s

BAB = bab(
    "Ekstrem Fungsi Trigonometri dan Periodik",
    "Bab ini menetapkan letak puncak dan lembah kurva berosilasi beserta jumlahnya yang umumnya tak "
    "berhingga. Karena itu pertanyaan yang dijawab bukan \u201cberapa nilai terbaik\u201d seperti pada "
    "Buku 05 Bab 6, melainkan \u201cbagaimana pola puncak dan lembahnya tersebar\u201d sepanjang "
    "domain.",
    s(
        "Pola titik kritis berulang fungsi sinus dan kosinus",
        "Pembaca mampu menyatakan seluruh titik kritis fungsi sinus dan kosinus dalam satu rumus "
        "berindeks, lalu menyebutkan pola jaraknya.",
        [
            "Penulisan x = π/2 + kπ sebagai seluruh titik kritis sin x",
            "Jarak tetap antar-titik kritis sebesar π",
            "Pergantian jenis ekstrem secara teratur sepanjang domain",
        ],
        "Titik kritis berulang adalah titik kritis yang muncul kembali setiap satu periode atau setiap "
        "setengah periode. Pada sin x titik kritisnya x = π/2 + kπ dengan k bilangan bulat, sehingga "
        "jaraknya tetap π.",
        "Pertama turunkan fungsinya dan selesaikan f′(x) = 0 secara umum dengan penanda k, lalu "
        "tentukan jarak antar-jawabannya, kemudian periksa pergantian jenisnya, misalnya sin x memberi "
        "cos x = 0 pada x = π/2 + kπ dengan maksimum pada k genap dan minimum pada k ganjil.",
        "Contoh: titik kritis sin x berada di π/2, 3π/2, 5π/2, dan seterusnya, dengan maksimum di "
        "π/2 + 2kπ dan minimum di 3π/2 + 2kπ. Latihan: tuliskan seluruh titik kritis cos x beserta "
        "jenisnya.",
        "Penulisan pola ini hanya untuk fungsi dengan sudut tunggal tanpa geseran; fungsi bersudut "
        "ganda atau bergeser diselesaikan pada Subbab B, dan pembatasan ke satu periode untuk "
        "keperluan optimasi sudah dibahas pada Buku 05 Bab 6.",
        "Subbab ini memakai turunan trigonometri Buku 04 Bab 6 dan menjadi bahan Subbab B sampai D.",
        "Menuliskan satu titik kritis saja lalu menganggapnya satu-satunya, sehingga pola puncak dan "
        "lembahnya hilang.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "ekstrem fungsi trigonometri sepanjang domain.",
    ),
    s(
        "Periode, geseran, dan sudut ganda",
        "Pembaca mampu menentukan periode dan titik kritis fungsi trigonometri bersudut ganda atau "
        "bergeser dengan menyesuaikan rumus pola titik kritisnya.",
        [
            "Periode fungsi sin(bx) sebesar 2π/b",
            "Penyesuaian titik kritis menjadi x = (π/2 + kπ)/b",
            "Pengaruh geseran fasa terhadap letak puncak tanpa mengubah jumlahnya",
        ],
        "Periode adalah panjang selang terkecil tempat pola fungsi berulang. Untuk sin(bx) periodenya "
        "2π/b, sehingga jarak antar-titik kritisnya menjadi π/b.",
        "Pertama tentukan b pada sudut bx, lalu hitung periode 2π/b, kemudian sesuaikan rumus titik "
        "kritis dengan membagi seluruh jawaban oleh b, misalnya sin(2x) mempunyai titik kritis "
        "x = π/4 + kπ/2.",
        "Contoh: f(x) = sin(2x) mempunyai titik kritis di π/4, 3π/4, 5π/4, dan seterusnya dengan "
        "jarak π/2, sedangkan f(x) = sin(x − π/3) berpuncak di 5π/6 + 2kπ. Latihan: tentukan seluruh "
        "titik kritis f(x) = cos(3x) beserta periodenya.",
        "Pembahasan berbatas pada sudut linear dalam x; sudut yang memuat x² atau fungsi lain tidak "
        "lagi periodik sederhana dan tidak dibahas di sini, sedangkan penggambaran gelombangnya sudah "
        "dibangun pada Buku 02 Bab 14.",
        "Subbab ini memakai bahan periode Buku 02 Bab 14 dan menjadi bahan Subbab C.",
        "Membagi titik kritis dengan b dua kali, sehingga letak puncaknya menjadi dua kali lebih rapat "
        "daripada yang seharusnya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.3 ekstrem fungsi trigonometri "
        "bersudut ganda.",
    ),
    s(
        "Nilai ekstrem fungsi trigonometri gabungan",
        "Pembaca mampu menentukan nilai terbesar dan terkecil fungsi trigonometri gabungan beserta "
        "letaknya, lalu memeriksa hasilnya dengan amplitudo gabungan.",
        [
            "Penurunan fungsi gabungan seperti a sin bx + c cos bx",
            "Penyelesaian tan(bx) = a/c untuk titik kritisnya",
            "Pemeriksaan hasil dengan amplitudo √(a² + c²)",
        ],
        "Fungsi gabungan a sin bx + c cos bx mempunyai nilai terbesar √(a² + c²) dan terkecil "
        "−√(a² + c²), dengan titik puncaknya memenuhi tan(bx) = a/c.",
        "Pertama turunkan fungsi gabungan, lalu selesaikan persamaan titik kritisnya, kemudian hitung "
        "nilai fungsi di titik itu dan bandingkan dengan amplitudo gabungan, misalnya "
        "3 sin x + 4 cos x memberi amplitudo 5 dengan puncak di tan x = 3/4.",
        "Contoh: f(x) = 3 sin x + 4 cos x mempunyai nilai terbesar 5 dan terkecil −5, dengan titik "
        "puncaknya x ≈ 0,6435 + 2kπ. Latihan: tentukan nilai terbesar dan terkecil "
        "f(x) = 5 sin(2x) − 12 cos(2x).",
        "Pembahasan dibatasi pada dua suku bersudut sama; penjumlahan tiga suku atau sudut berbeda "
        "memerlukan alat lain dan tidak dibahas di sini, sedangkan amplitudo gabungan yang sama "
        "dipakai pada Buku 05 Bab 6 Subbab C.",
        "Subbab ini memperluas Subbab A dan B ke fungsi gabungan dan menyiapkan gambar gelombangnya.",
        "Menjumlahkan amplitudo kedua suku sehingga nilai terbesar dikira 7, padahal amplitudo "
        "gabungannya 5.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 nilai ekstrem fungsi "
        "trigonometri gabungan.",
    ),
    s(
        "Menggambar satu periode lengkap dengan penandanya",
        "Pembaca mampu menggambar satu periode lengkap fungsi trigonometri beserta seluruh titik "
        "penandanya, lalu menyatakan bahwa pola itu berulang.",
        [
            "Penandaan lima titik penting dalam satu periode: titik potong, puncak, dan lembah",
            "Pemeriksaan simetri gelombang terhadap titik tengahnya",
            "Pernyataan pengulangan pola pada periode berikutnya",
        ],
        "Satu periode lengkap adalah potongan grafik sepanjang satu periode dasar. Lima titik penting "
        "di dalamnya cukup untuk menggambar bentuk gelombang dengan benar.",
        "Pertama tandai titik potong sumbu, puncak, dan lembah dalam satu periode, lalu gambar "
        "gelombang yang menghubungkan titik itu, kemudian ulangi pola yang sama pada periode "
        "berikutnya, misalnya sin x pada [0, 2π] melalui 0 di 0, π, dan 2π serta puncak di π/2.",
        "Contoh: satu periode f(x) = 2 sin x tercapai dari 0 sampai 2π dengan puncak 2 di π/2 dan "
        "lembah −2 di 3π/2. Latihan: gambar satu periode f(x) = cos(2x) beserta lima titik pentingnya.",
        "Penggambaran transformasi lengkap beserta amplitudo dan fasa sudah dibangun pada Buku 02 "
        "Bab 14; bab ini hanya menambahkan penanda titik kritis yang diperoleh dari turunan.",
        "Subbab ini memakai penanda titik kritis Subbab A dan menjadi bahan gambar gelombang pada "
        "Bab 5.",
        "Menggambar lebih dari satu periode pada satu skala rapat, sehingga bentuk gelombangnya "
        "tampak sebagai garis tebal tanpa puncak yang jelas.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §4.3 "
        "sketsa fungsi trigonometri.",
    ),
    s(
        "Kasus batas: fungsi yang hampir periodik",
        "Pembaca mampu menunjukkan fungsi yang tampak berulang tetapi tidak benar-benar periodik, "
        "lalu menjelaskan cara membedakannya dari fungsi periodik.",
        [
            "Contoh f(x) = sin x + sin(1,1x) yang polanya bergeser terus",
            "Contoh f(x) = x + sin x yang naik tanpa berulang",
            "Pemeriksaan periodisitas melalui syarat f(x + T) = f(x)",
        ],
        "Fungsi hampir periodik adalah fungsi yang tampak berosilasi seperti fungsi periodik, tetapi "
        "tidak memenuhi syarat f(x + T) = f(x) untuk satu T tetap. Contohnya penjumlahan dua fungsi "
        "sinus dengan perbandingan periode yang bukan bilangan bulat sederhana.",
        "Pertama periksa apakah ada T tetap yang memenuhi syarat periodisitas untuk semua x, lalu bila "
        "tidak ada periksa apakah fungsi naik secara keseluruhan, kemudian simpulkan sifatnya, misalnya "
        "x + sin x naik tegas karena turunannya 1 + cos x tidak pernah negatif.",
        "Contoh: f(x) = x + sin x naik tegas pada seluruh garis bilangan walaupun turunannya nol di "
        "setiap x = π + 2kπ, sehingga tidak periodik; f(x) = sin x + sin(1,1x) bergeser terus tanpa "
        "mengulang pola. Latihan: periksa apakah f(x) = sin²x periodik dan tentukan periodenya bila ada.",
        "Pembahasan berhenti pada dua contoh; teori fungsi hampir periodik berada di luar cakupan "
        "rumpun ini, dan pemeriksaan naik tegas memakai bahan Bab 3 Subbab A.",
        "Subbab ini menutup Bab 10 dengan membedakan pola berulang dari pola yang hanya tampak "
        "berulang, pesan yang dipakai pada Bab 17.",
        "Menyimpulkan fungsi periodik dari gambar yang memuat dua atau tiga gelombang, padahal polanya "
        "dapat bergeser sedikit demi sedikit.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §4.5 catatan tentang fungsi berosilasi "
        "yang tidak periodik.",
    ),
)

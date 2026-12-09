# -*- coding: utf-8 -*-
"""bab16_c02.py — Bab 2 Buku 16: Definisi Turunan Parsial dan Pembacaan Laju Sesaat."""

from _umum import bab_batas as bab, s

BAB = bab(
    "Definisi Turunan Parsial dan Pembacaan Laju Sesaat",
    "Bab ini mendefinisikan turunan parsial sebagai laju perubahan terhadap satu peubah sambil peubah lain dikunci. "
    "Pembaca berlatih membacanya sebagai laju sesaat, bukan sebagai hasil bagi selisih yang masih kasar.",
    "Tanpa aturan turunan lanjutan dan tanpa turunan kedua; aturan pangkat, hasil kali, dan hasil bagi dibahas pada "
    "Bab 3, sedangkan turunan kedua pada Bab 5.",
    s(
        "Definisi turunan parsial terhadap x",
        "Pembaca mampu menuliskan definisi turunan parsial terhadap x, lalu menerapkannya pada fungsi sederhana.",
        [
            "Peubah y dikunci selama perubahan",
            "Batas hasil bagi selisih terhadap h",
            "Contoh f(x, y) = x² + 3y di titik (1, 2)",
        ],
        "Turunan parsial terhadap x adalah batas hasil bagi selisih f(x + h, y) − f(x, y) dibagi h ketika h menuju nol, "
        "dengan y dianggap tetap. Lambangnya ∂f/∂x atau f_x.",
        "Pertama kunci y, lalu susun hasil bagi selisih pada arah x, kemudian ambil batasnya, misalnya x² + 3y memberi "
        "2x sehingga di (1, 2) bernilai 2.",
        "Contoh: f(x, y) = x² + 3y memiliki ∂f/∂x = 2x, sehingga di (1, 2) nilainya 2. Latihan: hitung ∂f/∂x dari "
        "f(x, y) = 3x² + y di (2, 1).",
        "Pembahasan tidak memakai definisi epsilon-delta; batas hasil bagi dihitung dengan aturan aljabar biasa.",
        "Subbab ini memakai batas fungsi dua peubah Bab 1 dan laju sesaat Buku 01 Bab 13.",
        "Mengubah kedua peubah sekaligus saat menyusun hasil bagi, sehingga hasilnya bukan turunan parsial.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 definisi turunan "
        "parsial.",
    ),
    s(
        "Turunan parsial terhadap y dan kesetaraan cara",
        "Pembaca mampu menghitung turunan parsial terhadap y dengan mengunci x, lalu membandingkan hasilnya dengan "
        "turunan terhadap x.",
        [
            "Peubah x dikunci selama perubahan",
            "Perbedaan hasil dengan turunan terhadap x",
            "Contoh f(x, y) = x² + 3y",
        ],
        "Turunan parsial terhadap y memakai cara yang sama dengan x dikunci. Hasilnya umumnya berbeda dari turunan "
        "terhadap x, karena peran kedua peubah tidak simetris pada rumus.",
        "Pertama kunci x, lalu susun hasil bagi selisih pada arah y, kemudian ambil batasnya, misalnya x² + 3y memberi "
        "3 untuk setiap titik.",
        "Contoh: f(x, y) = x² + 3y memiliki ∂f/∂y = 3, yang bernilai sama di semua titik. Latihan: hitung ∂f/∂y dari "
        "f(x, y) = x³y² di (1, 2).",
        "Pembahasan tidak memakai lambang turunan total; seluruh lambang pada bab ini adalah parsial.",
        "Subbab ini memakai Subbab A dan kesetaraan notasi turunan Buku 01 Bab 13.",
        "Menukar peran x dan y tanpa memeriksa rumusnya, sehingga turunannya tertukar.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan parsial terhadap y.",
    ),
    s(
        "Menghitung turunan parsial dengan aturan pangkat",
        "Pembaca mampu menghitung turunan parsial fungsi polinomial dua peubah dengan aturan pangkat, lalu memeriksanya "
        "dengan definisi.",
        [
            "Aturan pangkat pada peubah yang bergerak",
            "Peubah yang dikunci diperlakukan sebagai konstanta",
            "Contoh f(x, y) = 3x²y + 2y³",
        ],
        "Turunan parsial fungsi polinomial dihitung dengan aturan pangkat pada peubah yang bergerak, sedangkan peubah "
        "lain diperlakukan sebagai konstanta pengali.",
        "Pertama tandai peubah yang bergerak, lalu turunkan suku demi suku, kemudian sederhanakan, misalnya 3x²y "
        "terhadap x memberi 6xy.",
        "Contoh: f(x, y) = 3x²y + 2y³ memberi ∂f/∂x = 6xy dan ∂f/∂y = 3x² + 6y². Latihan: hitung kedua turunan parsial "
        "dari f(x, y) = x³y² − 4xy.",
        "Pembahasan tidak membahas turunan fungsi yang memuat akar dan pecahan; bentuk itu dibahas pada Bab 3.",
        "Subbab ini memakai Subbab A dan B serta aturan pangkat Buku 01 Bab 14.",
        "Menurunkan peubah yang seharusnya dikunci, sehingga muncul suku yang tidak seharusnya ada.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 aturan pangkat parsial.",
    ),
    s(
        "Membaca turunan parsial sebagai laju sesaat",
        "Pembaca mampu membaca nilai turunan parsial sebagai laju sesaat pada satu arah, lalu menafsirkannya dalam "
        "kalimat.",
        [
            "Satuan laju sebagai satuan keluaran per satuan masukan",
            "Tafsir tanda positif dan negatif",
            "Contoh biaya C(x, y) dengan ∂C/∂x = 12",
        ],
        "Turunan parsial menyatakan laju sesaat perubahan nilai fungsi terhadap satu peubah. Tandanya menunjukkan arah "
        "perubahan, dan satuannya adalah satuan keluaran per satuan masukan.",
        "Pertama tentukan peubah yang bergerak, lalu baca nilainya, kemudian tafsirkan tandanya, misalnya ∂C/∂x = 12 "
        "berarti biaya naik 12 satuan untuk tiap tambahan satu satuan x.",
        "Contoh: bila C(x, y) = 12x + 20y, maka ∂C/∂x = 12 berarti biaya naik 12 satuan untuk tiap tambahan satu satuan "
        "x dengan y tetap. Latihan: tafsirkan ∂C/∂y = 20 pada model yang sama.",
        "Pembahasan tidak membahas laju rata-rata pada selang lebar; laju sesaat dibaca pada satu titik saja.",
        "Subbab ini memakai Subbab A sampai C dan jembatan laju Bab 22 Buku 15.",
        "Menafsirkan turunan parsial sebagai perubahan total padahal peubah lain dikunci.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §10.2 tafsir laju parsial.",
    ),
    s(
        "Turunan parsial di titik tertentu dan pemeriksaannya",
        "Pembaca mampu menghitung turunan parsial di satu titik, lalu memeriksanya dengan hasil bagi selisih kecil.",
        [
            "Substitusi titik setelah penurunan",
            "Pemeriksaan dengan hasil bagi selisih h kecil",
            "Contoh f(x, y) = x²y di titik (2, 3)",
        ],
        "Turunan parsial di satu titik dihitung dengan menurunkan lebih dahulu, lalu memasukkan koordinat titiknya. "
        "Pemeriksaannya memakai hasil bagi selisih dengan h kecil yang nilainya mendekati hasil turunan.",
        "Pertama turunkan fungsinya, lalu substitusikan titiknya, kemudian bandingkan dengan hasil bagi selisih, "
        "misalnya x²y terhadap x memberi 2xy sehingga di (2, 3) bernilai 12.",
        "Contoh: f(x, y) = x²y memiliki ∂f/∂x = 2xy, sehingga di (2, 3) bernilai 12 dan hasil bagi selisih h = 0,01 "
        "mendekati 12,03. Latihan: hitung ∂f/∂y di titik yang sama.",
        "Pembahasan tidak membahas ketelitian hasil bagi selisih; pemeriksaan cukup dengan satu nilai h kecil.",
        "Subbab ini memakai Subbab C dan pemeriksaan hasil Bab 17 Buku 15.",
        "Memasukkan titik sebelum menurunkan, sehingga turunan yang diperoleh berupa bilangan tetap.",
        "Strang dan Herman, *Calculus Volume 3*, OpenStax (2016), §4.3 turunan parsial di satu titik.",
    ),
    s(
        "Kasus batas: turunan parsial yang tidak ada",
        "Pembaca mampu menentukan turunan parsial yang tidak ada di satu titik, lalu menjelaskan sebabnya dari batas "
        "hasil bagi.",
        [
            "Batas hasil bagi yang bergantung arah tanda h",
            "Turunan parsial ada meski fungsi tak kontinu",
            "Contoh f(x, y) = |x| di titik asal",
        ],
        "Turunan parsial tidak ada bila batas hasil bagi selisihnya berbeda untuk h positif dan h negatif. Keberadaan "
        "turunan parsial juga tidak menjamin kekontinuan fungsi.",
        "Pertama susun hasil bagi selisih pada arah yang diperiksa, lalu hitung batas dari kedua sisi h, kemudian "
        "bandingkan, misalnya |x| memberi 1 dan −1 di titik asal.",
        "Contoh: f(x, y) = |x| tidak memiliki turunan parsial terhadap x di titik asal karena batas dari kiri −1 dan dari "
        "kanan 1. Latihan: periksa turunan parsial |y| di titik asal.",
        "Pembahasan tidak membahas turunan sepihak secara formal; pembahasan dibatasi pada perbandingan dua nilai batas.",
        "Subbab ini memakai Subbab A dan nilai mutlak Buku 01 Bab 2.",
        "Menyimpulkan turunan parsial ada karena fungsi kontinu, padahal keduanya tidak saling menjamin.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §14.3 turunan parsial yang "
        "tidak ada.",
    ),
)

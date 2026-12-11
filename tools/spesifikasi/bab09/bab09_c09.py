# -*- coding: utf-8 -*-
"""bab09_c09.py — Bab 9 Buku 09: Antiturunan Logaritma dan Bentuk arctan Dasar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Antiturunan Logaritma dan Bentuk arctan Dasar",
    "Bab ini melengkapi daftar bentuk dasar dengan keluarga yang hasilnya memuat logaritma dan arctangen. "
    "Keduanya berasal dari penyebut kuadrat yang tidak dapat difaktorkan lagi.",
    s(
        "Antiturunan 1/(x + a) dan peran konstanta geser",
        "Pembaca mampu mengintegrasikan bentuk 1/(x + a) sebagai logaritma nilai mutlak, lalu memeriksa hasil "
        "dengan penurunan.",
        [
            "Pola 1/(x + a) sebagai turunan ln|x + a|",
            "Pengaruh geseran pada penyebut",
            "Contoh ∫dx/(x + 3) dan ∫dx/(2x + 1)",
        ],
        "Penyebut linear menghasilkan logaritma nilai mutlak dengan argumen yang sama seperti penyebutnya. "
        "Konstanta geser tidak mengubah bentuk hasil, hanya argumen logaritmanya.",
        "Pertama kenali penyebut linear, lalu tuliskan logaritma atas nilai mutlak penyebutnya, kemudian periksa "
        "faktor koefisiennya, misalnya 1/(x + 3) menjadi ln|x + 3|.",
        "Contoh: ∫dx/(x + 3) = ln|x + 3| + C, dan ∫dx/(2x + 1) = ½ ln|2x + 1| + C. Latihan: hitung "
        "∫dx/(x − 5).",
        "Pembahasan tidak membahas penyebut linear berulang; bentuk itu memerlukan pecahan parsial pada Buku 11 "
        "Bab 6.",
        "Subbab ini memakai Bab 4 Subbab C dan menjadi dasar pecahan parsial.",
        "Menghilangkan faktor ½ pada penyebut berkoefisien 2, sehingga hasilnya dua kali terlalu besar.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 bentuk logaritma "
        "dasar.",
    ),
    s(
        "Antiturunan 1/(x² + a²) sebagai arctangen",
        "Pembaca mampu memakai bentuk baku arctangen pada penyebut kuadrat tanpa faktor, lalu memeriksa hasilnya "
        "pada satu titik.",
        [
            "Bentuk baku 1/(x² + a²) dan hasil arctangen",
            "Peran a pada pembagi di luar arctangen",
            "Contoh ∫dx/(x² + 4) dan ∫dx/(x² + 9)",
        ],
        "Penyebut kuadrat yang tidak dapat difaktorkan menghasilkan arctangen, bukan logaritma. Faktor pembagi di "
        "luar arctangen berasal dari akar konstanta pada penyebut.",
        "Pertama kenali bentuk x² + a², lalu tentukan a, kemudian tuliskan hasil dengan pembagi a, misalnya "
        "x² + 4 memberi a = 2.",
        "Contoh: ∫dx/(x² + 4) = ½ arctan(x/2) + C, dan ∫₀² dx/(x² + 4) = π/8 ≈ 0,3927. Latihan: hitung "
        "∫dx/(x² + 9).",
        "Pembahasan tidak membahas penyebut kuadrat yang dapat difaktorkan; bentuk itu diselesaikan dengan pecahan "
        "parsial pada Buku 11 Bab 6.",
        "Subbab ini memakai Subbab A dan menjadi pembanding bagi Bab 7 Subbab C.",
        "Menuliskan hasil sebagai logaritma karena penyebutnya kuadrat, padahal bentuk itu tidak dapat difaktorkan.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.5 bentuk arctangen.",
    ),
    s(
        "Bentuk 1/(x² − a²) dan pemfaktoran penyebut",
        "Pembaca mampu membedakan penyebut x² − a² dari x² + a², lalu memilih pemfaktoran sebagai jalan "
        "penyelesaian.",
        [
            "Pemfaktoran x² − a² = (x − a)(x + a)",
            "Hasil berupa selisih dua logaritma",
            "Contoh ∫dx/(x² − 1)",
        ],
        "Penyebut berbentuk selisih kuadrat dapat difaktorkan, sehingga hasilnya berupa logaritma, bukan arctangen. "
        "Pemilihan bentuk hasil bergantung sepenuhnya pada tanda konstanta.",
        "Pertama periksa tanda konstanta pada penyebut, lalu faktorkan bila selisih kuadrat, kemudian tuliskan "
        "hasilnya sebagai selisih logaritma, misalnya x² − 1 menjadi dua suku.",
        "Contoh: ∫dx/(x² − 1) = ½ ln|x − 1| − ½ ln|x + 1| + C. Latihan: hitung ∫dx/(x² − 4).",
        "Pembahasan berhenti pada penyebut dua faktor linear; penyebut dengan lebih dari dua faktor memerlukan "
        "pecahan parsial pada Buku 11.",
        "Subbab ini memakai Subbab B dan menjadi pratinjau Buku 11 Bab 6.",
        "Memakai bentuk arctangen pada penyebut yang dapat difaktorkan, sehingga hasilnya mengandung arctan yang "
        "tidak seharusnya muncul.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 selisih kuadrat.",
    ),
    s(
        "Antiturunan logaritma dan bentuk x ln x",
        "Pembaca mampu menyatakan bahwa ln x tidak memiliki antiturunan dasar sederhana, lalu mengenali bentuk "
        "bakunya bila muncul pada tabel.",
        [
            "Alasan ln x tidak masuk daftar dasar",
            "Bentuk baku x ln x − x",
            "Contoh ∫ln x dx",
        ],
        "Antiturunan logaritma natural memuat hasil kali x dengan ln x itu sendiri. Bentuk ini tidak dapat diperoleh "
        "dari aturan pangkat maupun linearitas saja.",
        "Pertama kenali bahwa integran berupa logaritma tunggal, lalu cari bentuk bakunya, kemudian periksa dengan "
        "penurunan, misalnya ln x menjadi x ln x − x.",
        "Contoh: ∫ln x dx = x ln x − x + C, dan ∫₁^e ln x dx = 1. Latihan: periksa hasil itu dengan menurunkannya.",
        "Pembahasan tidak menurunkan bentuk baku tersebut; penurunannya memerlukan integrasi parsial pada Buku 11 "
        "Bab 3.",
        "Subbab ini memakai Subbab A dan menjadi alasan pencantuman bentuk pada tabel Bab 19.",
        "Menuliskan antiturunan ln x sebagai 1/x, padahal 1/x adalah turunannya sehingga arahnya terbalik.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 antiturunan logaritma.",
    ),
    s(
        "Kasus batas: penyebut kuadrat dengan suku linear",
        "Pembaca mampu mengenali penyebut kuadrat yang memuat suku linear, lalu memilih penyelesaian kuadrat "
        "sempurna sebagai langkah pertama.",
        [
            "Bentuk x² + bx + c yang memerlukan kuadrat sempurna",
            "Perubahan menjadi (x + b/2)² + sisa",
            "Contoh ∫dx/(x² + 2x + 5)",
        ],
        "Penyebut kuadrat dengan suku linear tidak langsung berbentuk baku. Kuadrat sempurna mengubahnya menjadi "
        "bentuk baku sehingga aturan arctangen dapat dipakai.",
        "Pertama lengkapi kuadrat pada penyebut, lalu kenali bentuk bakunya, kemudian integrasikan, misalnya "
        "x² + 2x + 5 menjadi (x + 1)² + 4.",
        "Contoh: ∫dx/(x² + 2x + 5) = ½ arctan((x + 1)/2) + C. Latihan: hitung ∫dx/(x² + 4x + 8).",
        "Pembahasan tidak membahas pembilang yang memuat suku x; bentuk itu memerlukan pemisahan menjadi dua "
        "bagian pada Buku 11 Bab 6.",
        "Subbab ini menutup Bab 9 dan menjadi jembatan ke pemeriksaan Bab 10.",
        "Menganggap penyebut yang memuat suku linear dapat langsung memakai bentuk baku tanpa melengkapi kuadrat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 kuadrat sempurna "
        "pada penyebut.",
    ),
)

# -*- coding: utf-8 -*-
"""bab11_c09.py — Bab 9 Buku 11: Pecahan Parsial Faktor Berulang dan Kuadrat Tak Tereduksi."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Pecahan Parsial: Faktor Berulang dan Kuadrat Tak Tereduksi",
    "Bab ini menangani dua penyebut yang lebih rumit: faktor linear berulang dan faktor kuadrat yang tidak dapat "
    "difaktorkan. Bentuk penguraiannya berbeda, dan perbedaannya diturunkan dari aljabar.",
    s(
        "Faktor linear berulang dan bentuk bertingkat",
        "Pembaca mampu menuliskan penguraian untuk faktor linear berulang, lalu menentukan konstanta setiap tingkat.",
        [
            "Bentuk A/(x − a) + B/(x − a)²",
            "Jumlah suku sama dengan pangkat faktor",
            "Contoh 1/(x(x − 1)²)",
        ],
        "Faktor linear berulang menyumbang satu suku untuk setiap pangkatnya. Tanpa suku bertingkat itu, penguraian "
        "tidak dapat memenuhi semua kemungkinan pembilang.",
        "Pertama tuliskan suku untuk setiap tingkat, lalu samakan pembilang, kemudian tentukan konstantanya, misalnya "
        "1/(x(x − 1)²).",
        "Contoh: 1/(x(x − 1)²) = 1/x − 1/(x − 1) + 1/(x − 1)². Latihan: uraikan 1/(x²(x + 1)).",
        "Pembahasan tidak membahas faktor berulang berpangkat lebih dari tiga; polanya sama dan diulang.",
        "Subbab ini memakai Bab 8 Subbab B dan menjadi perluasan.",
        "Menuliskan hanya satu suku untuk faktor berulang, sehingga sistemnya tidak memiliki cukup konstanta.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 faktor linear berulang.",
    ),
    s(
        "Kuadrat tak tereduksi dan pembilang linear",
        "Pembaca mampu menuliskan penguraian dengan pembilang linear untuk faktor kuadrat tak tereduksi, lalu "
        "menentukan konstantanya.",
        [
            "Bentuk (Bx + C)/(x² + bx + c)",
            "Syarat diskriminan negatif",
            "Contoh (2x + 1)/((x + 1)(x² + 4))",
        ],
        "Faktor kuadrat yang tidak dapat difaktorkan menyumbang satu suku dengan pembilang linear. Pembilang linear itu "
        "diperlukan karena pembilang konstanta tidak cukup umum.",
        "Pertama periksa diskriminan penyebutnya, lalu tuliskan bentuk dengan pembilang linear, kemudian tentukan "
        "konstantanya, misalnya (x + 1)(x² + 4).",
        "Contoh: (2x + 1)/((x + 1)(x² + 4)) = A/(x + 1) + (Bx + C)/(x² + 4). Latihan: tentukan bentuk penguraian "
        "1/((x − 1)(x² + 1)).",
        "Pembahasan tidak membahas faktor kuadrat berulang; bentuk itu memerlukan suku bertingkat seperti Subbab A.",
        "Subbab ini memakai Bab 8 Subbab A dan menjadi inti bab ini.",
        "Memakai pembilang konstanta pada faktor kuadrat, sehingga penguraiannya tidak dapat memenuhi pembilang asli.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.4 kuadrat tak tereduksi.",
    ),
    s(
        "Mengintegrasikan suku kuadrat melalui kuadrat sempurna",
        "Pembaca mampu mengintegrasikan suku kuadrat hasil penguraian dengan melengkapi kuadrat, lalu memakai bentuk "
        "arctangen dan logaritma.",
        [
            "Pemisahan menjadi bagian logaritma dan arctangen",
            "Kuadrat sempurna sebagai langkah wajib",
            "Contoh ∫(2x + 1)/(x² + 4) dx",
        ],
        "Suku kuadrat menghasilkan dua bagian: logaritma dari turunan penyebut dan arctangen dari sisa konstanta. "
        "Kuadrat sempurna mempersiapkan bentuk arctangennya.",
        "Pertama pisahkan pembilangnya, lalu integrasikan bagian logaritma, kemudian lengkapi kuadrat untuk bagian "
        "arctangen, misalnya (2x + 1)/(x² + 4).",
        "Contoh: ∫(2x + 1)/(x² + 4) dx = ln(x² + 4) + ½ arctan(x/2) + C. Latihan: integrasikan (x + 3)/(x² + 9).",
        "Pembahasan tidak membahas faktor kuadrat berulang; bentuk itu memerlukan pengulangan cara yang sama.",
        "Subbab ini memakai Subbab B dan Buku 09 Bab 9 Subbab E.",
        "Mengintegrasikan suku kuadrat sebagai logaritma seluruhnya, sehingga bagian arctangennya hilang.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 integrasi suku kuadrat.",
    ),
    s(
        "Penguraian dengan campuran faktor linear dan kuadrat",
        "Pembaca mampu menyusun penguraian yang memuat ketiga jenis faktor sekaligus, lalu menyelesaikan sistem "
        "konstantanya secara bertahap.",
        [
            "Urutan penentuan konstanta dari faktor termudah",
            "Pemeriksaan jumlah konstanta",
            "Contoh penyebut berfaktor linear dan kuadrat",
        ],
        "Penyebut campuran menuntut bentuk penguraian yang memuat semua jenis faktornya. Penentuan konstanta dimulai "
        "dari faktor termudah agar sistemnya menyusut bertahap.",
        "Pertama tuliskan bentuk lengkapnya, lalu tentukan konstanta dari faktor termudah, kemudian selesaikan sisanya, "
        "misalnya penyebut linear kali kuadrat.",
        "Contoh: penyebut (x − 1)(x² + 1) memerlukan dua konstanta untuk faktor linear dan dua untuk faktor kuadrat. "
        "Latihan: susun bentuk untuk (x² + 2)/((x + 1)(x² + 9)).",
        "Pembahasan tidak membahas penyelesaian sistem dengan matriks; cara substitusi sudah cukup untuk ukuran buku ini.",
        "Subbab ini memakai Subbab A sampai C dan menjadi latihan terpadu.",
        "Melewatkan satu jenis faktor pada bentuk penguraian, sehingga jumlah konstanta tidak mencukupi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.4 penyebut campuran.",
    ),
    s(
        "Kasus batas: faktor kuadrat yang ternyata dapat difaktorkan",
        "Pembaca mampu memeriksa diskriminan sebelum memakai bentuk kuadrat, lalu mengubah penguraian bila ternyata "
        "dapat difaktorkan.",
        [
            "Pemeriksaan diskriminan sebagai langkah wajib",
            "Akibat salah golongan faktor",
            "Contoh x² + x − 6",
        ],
        "Faktor kuadrat yang diskriminannya tidak negatif sebenarnya terdiri atas dua faktor linear. Memakai bentuk "
        "kuadrat pada penyebut semacam itu menghasilkan penguraian yang sah tetapi jauh lebih panjang.",
        "Pertama hitung diskriminannya, lalu pilih bentuk yang sesuai, kemudian uraikan, misalnya x² + x − 6.",
        "Contoh: x² + x − 6 = (x + 3)(x − 2) sehingga memakai dua suku linear, bukan satu suku kuadrat. Latihan: "
        "periksa diskriminan x² + 2x + 5.",
        "Pembahasan tidak membahas penyebut berderajat lebih dari tiga; bentuk itu diurai bertahap dengan pola yang "
        "sama.",
        "Subbab ini menutup Bab 9 dan menjadi peringatan bagi Bab 19.",
        "Memakai bentuk kuadrat pada penyebut yang dapat difaktorkan, sehingga pekerjaan menjadi jauh lebih panjang.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 pemeriksaan diskriminan.",
    ),
)

# -*- coding: utf-8 -*-
"""bab09_c07.py — Bab 7 Buku 09: Bentuk Trigonometri yang Memerlukan Penulisan Ulang."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Bentuk Trigonometri yang Memerlukan Penulisan Ulang",
    "Bab ini menggarap integran trigonometri yang tidak dapat diintegrasikan apa adanya, tetapi berubah menjadi "
    "bentuk dasar setelah identitas dipakai. Seluruh pekerjaan bertumpu pada pemilihan identitas yang tepat.",
    s(
        "Identitas Pythagoras untuk mengubah sin²x dan cos²x",
        "Pembaca mampu mengubah kuadrat sinus atau kosinus menjadi bentuk linear melalui identitas sudut ganda, "
        "lalu mengintegrasikannya tanpa teknik lanjut.",
        [
            "sin²x = (1 − cos 2x)/2 dan cos²x = (1 + cos 2x)/2",
            "Perubahan pangkat dua menjadi jumlah bentuk linear",
            "Contoh ∫sin²x dx dan ∫cos²x dx",
        ],
        "Pangkat dua sinus atau kosinus tidak memiliki antiturunan dasar dalam bentuk itu. Identitas sudut ganda "
        "menurunkannya menjadi bentuk linear yang dapat diintegrasikan langsung.",
        "Pertama ubah kuadratnya dengan identitas, lalu integrasikan setiap suku, kemudian periksa hasilnya dengan "
        "penurunan, misalnya sin²x menjadi x/2 − sin 2x/4.",
        "Contoh: ∫sin²x dx = x/2 − sin(2x)/4 + C, dan ∫₀^π sin²x dx = π/2. Latihan: hitung ∫cos²x dx.",
        "Pembahasan tidak membahas pangkat tiga atau lebih; bentuk itu memerlukan pemisahan faktor dan dibahas "
        "pada Buku 11 Bab 4.",
        "Subbab ini memakai Bab 6 Subbab D dan identitas sudut ganda buku trigonometri.",
        "Memakai identitas sin²x + cos²x = 1 untuk mengubah kuadrat menjadi satu, sehingga integran hilang "
        "seluruhnya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 pangkat genap "
        "sinus dan kosinus.",
    ),
    s(
        "Hasil kali sin mx cos nx dan penjumlahan ke bentuk selisih",
        "Pembaca mampu mengubah hasil kali sinus dan kosinus berargumen berbeda menjadi jumlah atau selisih, lalu "
        "mengintegrasikannya suku demi suku.",
        [
            "Rumus hasil kali ke jumlah untuk sin·cos, sin·sin, dan cos·cos",
            "Argumen baru (m ± n)x sebagai hasil perubahan",
            "Contoh ∫sin 3x cos x dx",
        ],
        "Hasil kali dua fungsi trigonometri berargumen berbeda tidak memiliki antiturunan dasar. Rumus hasil kali "
        "ke jumlah mengubahnya menjadi suku-suku yang masing-masing dapat diintegrasikan langsung.",
        "Pertama pilih rumus yang sesuai dengan pasangan fungsinya, lalu jabarkan menjadi dua suku, kemudian "
        "integrasikan masing-masing, misalnya sin 3x cos x menjadi dua suku berargumen 4x dan 2x.",
        "Contoh: ∫sin 3x cos x dx = −cos(4x)/8 − cos(2x)/4 + C. Latihan: hitung ∫sin 2x sin x dx.",
        "Pembahasan tidak membahas hasil kali tiga fungsi atau lebih; bentuk semacam itu diuraikan bertahap "
        "dengan rumus yang sama.",
        "Subbab ini memakai Subbab A dan menjadi bahan Bab 8.",
        "Memakai rumus jumlah ke hasil kali dengan arah terbalik, sehingga integran berubah menjadi hasil kali "
        "yang lebih rumit.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 hasil kali ke jumlah.",
    ),
    s(
        "Bentuk tangen kuadrat melalui identitas 1 + tan²x = sec²x",
        "Pembaca mampu mengubah tan²x menjadi sec²x dikurangi satu, lalu mengintegrasikannya dengan hasil Bab 6.",
        [
            "Identitas 1 + tan²x = sec²x dan akibatnya",
            "Pemisahan menjadi dua suku yang mudah",
            "Contoh ∫tan²x dx dan ∫(tan²x + 1) dx",
        ],
        "Tangen kuadrat tidak memiliki antiturunan dasar, tetapi dapat ditulis sebagai sekan kuadrat dikurangi "
        "satu. Setelah penulisan itu, kedua sukunya termasuk bentuk dasar.",
        "Pertama ubah tan²x dengan identitas, lalu integrasikan kedua suku, kemudian periksa hasil dengan "
        "penurunan, misalnya tan²x menjadi tan x − x.",
        "Contoh: ∫tan²x dx = tan x − x + C, dan ∫(tan²x + 1) dx = tan x + C. Latihan: hitung ∫cot²x dx.",
        "Pembahasan tidak membahas pangkat tangen yang lebih tinggi; bentuk itu memerlukan pengurangan pangkat "
        "berulang pada Buku 11 Bab 4.",
        "Subbab ini memakai Bab 6 Subbab C dan menjadi bekal Bab 8.",
        "Memakai identitas sin²x + cos²x = 1 pada tangen tanpa membagi dengan kosinus, sehingga hasilnya tidak "
        "sederhana.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 tangen kuadrat.",
    ),
    s(
        "Bentuk hasil kali dengan satu faktor sebagai turunan faktor lain",
        "Pembaca mampu mengenali hasil kali sin x cos x sebagai turunan sin²x atau cos²x, lalu memilih penulisan "
        "yang paling singkat.",
        [
            "Dua penulisan yang sama-sama sah untuk sin x cos x",
            "Pemilihan berdasarkan kesederhanaan hasil",
            "Contoh ∫sin x cos x dx",
        ],
        "Hasil kali sin x cos x dapat ditulis sebagai turunan sin²x dibagi dua atau sebagai negatif turunan cos²x "
        "dibagi dua. Kedua jalan menghasilkan bentuk yang setara.",
        "Pertama kenali pasangan fungsi dan turunannya, lalu pilih penulisan yang paling singkat, kemudian periksa "
        "hasil dengan penurunan, misalnya sin x cos x menjadi sin²x/2.",
        "Contoh: ∫sin x cos x dx = sin²x/2 + C, yang setara dengan −cos²x/2 + C ditambah konstanta. Latihan: "
        "hitung ∫sin³x cos x dx.",
        "Pembahasan tidak membahas hasil kali yang menuntut penggantian peubah penuh; bentuk itu menjadi bahan "
        "Buku 11 Bab 1.",
        "Subbab ini memakai Subbab A dan B serta menjadi pratinjau Bab 15.",
        "Menuliskan dua antiturunan yang berbeda sebagai dua jawaban yang saling bertentangan, padahal keduanya "
        "hanya berbeda konstanta.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 hasil kali sinus kosinus.",
    ),
    s(
        "Kasus batas: identitas yang mengubah domain hasil",
        "Pembaca mampu menemukan penulisan ulang yang mengubah domain integran, lalu memutuskan apakah penulisan "
        "itu tetap boleh dipakai.",
        [
            "Contoh penulisan ulang yang memperluas domain",
            "Titik yang hilang setelah penulisan ulang",
            "Keputusan: catat batasnya atau hindari penulisan itu",
        ],
        "Sebagian identitas hanya berlaku pada titik tertentu, sehingga penulisan ulang dapat mengubah domain "
        "integran. Perubahan itu harus dicatat agar antiturunan tidak dipakai di luar daerah sahnya.",
        "Pertama tentukan domain bentuk asli, lalu tentukan domain bentuk hasil penulisan ulang, kemudian "
        "bandingkan keduanya, misalnya pembagian dengan cos x menghilangkan titik cos x = 0.",
        "Contoh: menulis tan x sebagai sin x/cos x menambah syarat cos x ≠ 0 yang harus dicatat pada antiturunan. "
        "Latihan: periksa syarat tambahan pada penulisan sec²x = 1/cos²x.",
        "Pembahasan tidak membahas penggolongan titik hilang secara rinci; penggolongan itu ada pada Buku 04 Bab "
        "11 dan Bab 12.",
        "Subbab ini menutup Bab 7 dan menjadi peringatan bagi Bab 12 dan Bab 18.",
        "Memakai identitas tanpa mencatat titik yang hilang, sehingga hasilnya dipakai di titik yang tidak "
        "termasuk domain.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 syarat identitas "
        "trigonometri.",
    ),
)

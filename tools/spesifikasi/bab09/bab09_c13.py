# -*- coding: utf-8 -*-
"""bab09_c13.py — Bab 13 Buku 09: Antiturunan Fungsi Periodik dan Sifat Periodenya."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Antiturunan Fungsi Periodik dan Sifat Periodenya",
    "Bab ini menelaah apa yang terjadi pada antiturunan ketika integrannya periodik. Hasilnya tidak selalu "
    "periodik, dan perbedaan itu penting untuk pemodelan getaran dan gelombang.",
    s(
        "Integran periodik: antiturunan yang tetap periodik",
        "Pembaca mampu menentukan apakah antiturunan sebuah fungsi periodik tetap periodik, lalu menjelaskan "
        "syaratnya.",
        [
            "Syarat antiturunan periodik: nilai rata-rata integran nol",
            "Contoh sin x yang antiturunannya −cos x tetap periodik",
            "Pembanding cos x yang antiturunannya naik terus",
        ],
        "Antiturunan fungsi periodik tetap periodik hanya bila nilai rata-rata integran pada satu periode nol. Bila "
        "tidak, antiturunannya memuat suku yang tumbuh terus.",
        "Pertama hitung nilai rata-rata integran pada satu periode, lalu tentukan apakah antiturunannya periodik, "
        "kemudian periksa hasilnya, misalnya sin x bernilai rata-rata nol.",
        "Contoh: antiturunan sin x adalah −cos x yang periodik, sedangkan antiturunan 1 + cos x memuat suku x yang "
        "tumbuh. Latihan: tentukan apakah antiturunan sin 2x periodik.",
        "Pembahasan tidak membahas deret Fourier; penguraian menjadi suku-suku periodik menjadi bahan Buku 32.",
        "Subbab ini memakai Bab 6 Subbab A dan menjadi dasar Subbab B.",
        "Menyimpulkan antiturunan fungsi periodik selalu periodik, sehingga suku tumbuh tidak diperhatikan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 antiturunan fungsi "
        "periodik.",
    ),
    s(
        "Suku tumbuh dan penafsirannya",
        "Pembaca mampu menunjukkan suku tumbuh pada antiturunan, lalu menafsirkan artinya dalam konteks perubahan "
        "kumulatif.",
        [
            "Suku linear yang muncul dari nilai rata-rata tidak nol",
            "Tafsiran: akumulasi yang bertambah setiap periode",
            "Contoh antiturunan 1 + cos x",
        ],
        "Nilai rata-rata yang tidak nol menambah sedikit akumulasi pada setiap periode, sehingga muncul suku linear. "
        "Suku itu bukan kesalahan hitung, melainkan ciri kumulasi yang nyata.",
        "Pertama hitung nilai rata-ratanya, lalu perkirakan kemiringan suku tumbuh, kemudian periksa hasilnya, "
        "misalnya 1 + cos x memberi suku x.",
        "Contoh: antiturunan 1 + cos x adalah x + sin x + C, dan sukunya tumbuh dengan kemiringan 1 per satuan. "
        "Latihan: tentukan suku tumbuh antiturunan 2 + sin x.",
        "Pembahasan tidak membahas penafsiran fisisnya; penerapan pada kerja dan massa menjadi bahan Buku 14.",
        "Subbab ini memakai Subbab A dan menjadi bahan Subbab C.",
        "Membuang suku x karena dianggap mengganggu sifat periodik, padahal suku itu bagian sah dari antiturunan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §6.1 suku tumbuh pada antiturunan periodik.",
    ),
    s(
        "Pergeseran fase pada antiturunan trigonometri",
        "Pembaca mampu menuliskan antiturunan trigonometri dalam bentuk pergeseran fase, lalu menunjukkan kesetaraan "
        "bentuk itu dengan hasil biasa.",
        [
            "Penulisan −cos x sebagai sin(x − π/2)",
            "Kesetaraan bentuk dengan konstanta tambahan",
            "Contoh antiturunan sin x dalam dua bentuk",
        ],
        "Antiturunan trigonometri dapat ditulis sebagai fungsi yang sama dengan pergeseran fase. Kesetaraan itu "
        "berguna untuk membandingkan hasil yang tampak berbeda.",
        "Pertama tuliskan hasil biasa, lalu ubah dengan identitas pergeseran, kemudian periksa kesetaraannya, misalnya "
        "−cos x sama dengan sin(x − π/2).",
        "Contoh: antiturunan sin x dapat ditulis −cos x + C atau sin(x − π/2) + C. Latihan: tuliskan antiturunan "
        "cos x dalam bentuk pergeseran fase.",
        "Pembahasan tidak membahas amplitudo dan fase secara fisis; pembahasan getaran menjadi bahan Buku 35.",
        "Subbab ini memakai Subbab A dan identitas pergeseran buku trigonometri.",
        "Menganggap dua bentuk yang berbeda fase sebagai hasil yang saling bertentangan, lalu menghapus salah satunya.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.3 pergeseran fase antiturunan.",
    ),
    s(
        "Periode antiturunan yang lebih panjang",
        "Pembaca mampu menentukan periode antiturunan yang berbeda dari periode integrannya, lalu menjelaskan "
        "penyebabnya.",
        [
            "Periode berubah karena pangkat atau argumen",
            "Contoh periode sin²x yang setengah periode sin x",
            "Pemeriksaan melalui nilai rata-rata",
        ],
        "Periode antiturunan tidak selalu sama dengan periode integran. Argumen atau pangkat dapat mengubah panjang "
        "periode, dan pemeriksaan nilai rata-rata membantu memastikannya.",
        "Pertama tentukan periode integran, lalu periksa pengaruh pangkat atau argumen, kemudian periksa antiturunannya, "
        "misalnya sin²x berperiode π.",
        "Contoh: sin²x berperiode π, sedangkan sin x berperiode 2π, sehingga antiturunannya berperiode π. Latihan: "
        "tentukan periode antiturunan cos²(2x).",
        "Pembahasan tidak membahas fungsi periodik dengan periode tak rasional; bentuk semacam itu jarang muncul pada "
        "buku ini.",
        "Subbab ini memakai Subbab A dan Bab 7 Subbab A.",
        "Menyamakan periode antiturunan dengan periode integran tanpa memeriksa pangkat atau argumennya.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 periode fungsi "
        "trigonometri berpangkat.",
    ),
    s(
        "Kasus batas: antiturunan yang tidak dapat ditulis dengan fungsi dasar",
        "Pembaca mampu mengenali integran periodik yang antiturunannya tidak tertutup, lalu memilih bentuk lain yang "
        "sah.",
        [
            "Contoh sin(x²) dan cos(e^x)",
            "Perbedaan antara tidak tertutup dan tidak periodik",
            "Pilihan: deret atau nilai numerik",
        ],
        "Periodisitas integran tidak menjamin antiturunannya dapat ditulis dengan fungsi dasar. Sebagian integran "
        "periodik hanya dapat dihampiri.",
        "Pertama periksa apakah integran termasuk keluarga dasar, lalu periksa apakah penulisan ulang mungkin, "
        "kemudian pilih jalan lain, misalnya sin(x²) diserahkan ke deret.",
        "Contoh: sin(x²) periodik tetapi antiturunannya tidak tertutup, sedangkan sin(2x) tertutup. Latihan: tentukan "
        "mana yang tertutup di antara cos(x³) dan cos(3x).",
        "Pembahasan tidak membahas deret pangkat secara rinci; bentuk itu menjadi bahan Buku 32 Bab 4.",
        "Subbab ini menutup Bab 13 dan menegaskan batas yang sama seperti Bab 1 Subbab E.",
        "Menganggap semua integran periodik memiliki antiturunan periodik yang tertutup, sehingga hasilnya dipaksakan.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §6.1 batas antiturunan elementer.",
    ),
)

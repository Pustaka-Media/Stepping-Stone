# -*- coding: utf-8 -*-
"""bab11_c06.py — Bab 6 Buku 11: Hasil Kali ke Jumlah dan Identitas Trigonometri."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Hasil Kali ke Jumlah dan Identitas Trigonometri",
    "Bab ini melengkapi perangkat trigonometri dengan rumus hasil kali ke jumlah. Rumus itu mengubah hasil kali "
    "berargumen berbeda menjadi penjumlahan yang mudah diintegrasikan.",
    s(
        "Tiga rumus hasil kali ke jumlah",
        "Pembaca mampu memilih rumus yang sesuai untuk pasangan fungsi, lalu menuliskan hasilnya dengan benar.",
        [
            "Rumus untuk sin·cos, sin·sin, dan cos·cos",
            "Tanda pada rumus sin·sin",
            "Contoh pengubahan sin 3x sin x",
        ],
        "Ketiga rumus hasil kali ke jumlah mengubah hasil kali dua fungsi trigonometri menjadi jumlah atau selisih dua "
        "fungsi berargumen tunggal. Tanda pada rumus sin·sin mudah tertukar.",
        "Pertama tentukan pasangan fungsinya, lalu pilih rumusnya, kemudian tuliskan hasilnya sebagai dua suku, misalnya "
        "sin 3x sin x.",
        "Contoh: sin 3x sin x = ½[cos 2x − cos 4x]. Latihan: ubah cos 5x cos x dengan rumus yang sesuai.",
        "Pembahasan tidak membahas penurunan rumus; penurunannya memakai rumus jumlah sudut.",
        "Subbab ini memakai Bab 5 Subbab F dan menjadi alat utama bab ini.",
        "Menukar tanda pada selisih argumen, sehingga suku hasilnya menjadi keliru.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 hasil kali ke jumlah.",
    ),
    s(
        "Mengintegrasikan hasil pengubahan",
        "Pembaca mampu mengintegrasikan suku-suku hasil pengubahan, lalu menyusun hasil akhirnya dengan rapi.",
        [
            "Integrasi suku berargumen kelipatan",
            "Penggabungan konstanta hasil",
            "Contoh ∫sin 3x cos x dx",
        ],
        "Setelah diubah menjadi jumlah, setiap suku dapat diintegrasikan dengan aturan argumen linear. Penggabungan "
        "konstanta menghasilkan bentuk akhir yang ringkas.",
        "Pertama ubah hasil kalinya, lalu integrasikan setiap suku, kemudian gabungkan hasilnya, misalnya sin 3x cos x.",
        "Contoh: ∫sin 3x cos x dx = −cos(4x)/8 − cos(2x)/4 + C. Latihan: kerjakan ∫sin 2x sin 4x dx.",
        "Pembahasan tidak membahas hasil kali tiga fungsi; bentuk semacam itu diubah bertahap dengan rumus yang sama.",
        "Subbab ini memakai Subbab A dan aturan argumen linear Buku 09 Bab 6.",
        "Mengintegrasikan hasil kali tanpa mengubahnya lebih dahulu, sehingga tidak ada bentuk dasar yang berlaku.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 integrasi hasil pengubahan.",
    ),
    s(
        "Hasil kali yang memuat pangkat pada faktor",
        "Pembaca mampu menggabungkan pengubahan hasil kali ke jumlah dengan penurunan pangkat, lalu menyusun urutan "
        "langkah yang paling singkat.",
        [
            "Urutan: turunkan pangkat, lalu ubah hasil kalinya",
            "Pilihan urutan sebaliknya dan akibatnya",
            "Contoh sin²x cos 3x",
        ],
        "Hasil kali yang memuat pangkat dapat diselesaikan dalam dua urutan. Menurunkan pangkat lebih dahulu biasanya "
        "lebih singkat karena jumlah sukunya lebih sedikit.",
        "Pertama turunkan pangkat faktornya, lalu ubah hasil kalinya dengan rumus, kemudian integrasikan, misalnya "
        "sin²x cos 3x.",
        "Contoh: sin²x cos 3x diubah lebih dahulu menjadi bentuk linear, lalu dipecah dengan rumus hasil kali ke jumlah. "
        "Latihan: pilih urutan untuk cos²x sin 4x.",
        "Pembahasan tidak membahas hasil kali tiga faktor berpangkat; bentuk itu diurai bertahap dengan pola yang sama.",
        "Subbab ini memakai Subbab A dan Bab 5 Subbab C.",
        "Mengubah hasil kali lebih dahulu tanpa menurunkan pangkatnya, sehingga jumlah suku menjadi berlipat.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 urutan pengubahan.",
    ),
    s(
        "Identitas sudut ganda dan sudut rangkap",
        "Pembaca mampu memilih di antara identitas sudut ganda dan rumus hasil kali ke jumlah sesuai bentuk integran.",
        [
            "Perbedaan kegunaan kedua keluarga identitas",
            "Bentuk yang memerlukan keduanya sekaligus",
            "Contoh sin²x cos²x dan sin 2x cos 3x",
        ],
        "Identitas sudut ganda menurunkan pangkat, sedangkan rumus hasil kali ke jumlah memisahkan argumen berbeda. "
        "Sebagian bentuk memerlukan keduanya secara berurutan.",
        "Pertama periksa apakah masalahnya pangkat atau argumen, lalu pilih identitasnya, kemudian terapkan berurutan, "
        "misalnya sin²x cos²x.",
        "Contoh: sin²x cos²x memakai sudut ganda pada kedua faktor, sedangkan sin 2x cos 3x memakai hasil kali ke jumlah. "
        "Latihan: tentukan urutan untuk sin²2x cos x.",
        "Pembahasan tidak membahas identitas jumlah ke hasil kali; arah itu jarang dipakai pada integrasi.",
        "Subbab ini memakai Subbab A sampai Subbab C dan Bab 5 Subbab C.",
        "Memakai identitas yang salah jenis, sehingga bentuk integran tidak berubah ke arah yang diinginkan.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 pemilihan identitas.",
    ),
    s(
        "Pemeriksaan hasil melalui penurunan",
        "Pembaca mampu memeriksa hasil integrasi trigonometri yang telah diubah, lalu menunjukkan kesesuaiannya dengan "
        "integran awal.",
        [
            "Penurunan hasil dengan aturan rantai",
            "Kembalinya hasil kali semula",
            "Contoh pemeriksaan pada sin 3x cos x",
        ],
        "Hasil integrasi trigonometri yang diubah dapat diperiksa dengan menurunkannya kembali. Kembalinya bentuk hasil "
        "kali semula menandakan hasilnya benar.",
        "Pertama turunkan hasilnya, lalu ubah kembali dengan rumus jumlah ke hasil kali, kemudian bandingkan dengan "
        "integran, misalnya sin 3x cos x.",
        "Contoh: hasil −cos(4x)/8 − cos(2x)/4 diturunkan menjadi sin(4x)/2 + sin(2x)/2 yang sama dengan sin 3x cos x. "
        "Latihan: periksa hasil ∫cos 2x cos x dx.",
        "Pembahasan tidak membahas pemeriksaan melalui nilai numerik; cara itu sudah dipakai pada Buku 09 Bab 10.",
        "Subbab ini memakai Subbab B dan menjadi pemeriksaan wajib.",
        "Memeriksa hasil tanpa mengubah kembali ke bentuk hasil kali, sehingga kesesuaiannya tidak terlihat.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.2 pemeriksaan hasil "
        "trigonometri.",
    ),
    s(
        "Kasus batas: bentuk yang tidak tertutup walau sudah diubah",
        "Pembaca mampu mengenali bentuk trigonometri yang tetap tidak tertutup setelah pengubahan, lalu memilih jalan "
        "lain.",
        [
            "Contoh sin(x²) dan cos(e^x)",
            "Pengubahan tidak menolong karena argumennya bukan linear",
            "Pilihan: deret atau numerik",
        ],
        "Rumus hasil kali ke jumlah hanya menolong bila argumennya linear. Pada argumen tak linear, bentuknya tetap "
        "tidak tertutup walaupun sudah diubah.",
        "Pertama periksa kelinieran argumen, lalu periksa apakah pengubahan menolong, kemudian pilih jalan lain, misalnya "
        "sin(x²).",
        "Contoh: sin(x²) dan cos(e^x) tidak tertutup walaupun diubah dengan identitas apa pun yang sederhana. Latihan: "
        "tentukan apakah sin²(3x) tertutup.",
        "Pembahasan tidak membahas deret pangkat; bentuk itu menjadi bahan Buku 32 Bab 4.",
        "Subbab ini menutup Bab 6 dan menjadi peringatan bagi Bab 15.",
        "Mengubah bentuk tanpa memeriksa apakah hasilnya tertutup, sehingga pekerjaan berlangsung tanpa akhir.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 batas pengubahan identitas.",
    ),
)

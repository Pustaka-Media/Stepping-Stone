# -*- coding: utf-8 -*-
"""bab11_c07.py — Bab 7 Buku 11: Substitusi Tangen Separuh."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Substitusi Tangen Separuh",
    "Bab ini memperkenalkan substitusi yang mengubah fungsi trigonometri menjadi fungsi rasional. Cara ini mahal "
    "tetapi menjamin, sehingga dipakai ketika cara lain gagal.",
    s(
        "Gagasan substitusi tangen separuh",
        "Pembaca mampu menjelaskan gagasan mengubah sinus dan kosinus menjadi bentuk rasional melalui tangen separuh "
        "sudut, lalu menuliskan bentuk penggantinya.",
        [
            "Penetapan t = tan(x/2)",
            "Penggantian sin x, cos x, dan dx dalam t",
            "Contoh pengubahan sin x menjadi 2t/(1 + t²)",
        ],
        "Substitusi tangen separuh menyatakan sinus, kosinus, dan diferensial melalui satu peubah rasional. Hasilnya "
        "adalah integran rasional yang selalu dapat diselesaikan dengan pecahan parsial.",
        "Pertama tetapkan t, lalu ganti sinus, kosinus, dan dx, kemudian integrasikan sebagai fungsi rasional, misalnya "
        "1/(1 + sin x).",
        "Contoh: ∫dx/(1 + sin x) menjadi integral rasional dalam t setelah substitusi. Latihan: ubah cos x menjadi bentuk "
        "dalam t.",
        "Pembahasan tidak menurunkan rumus penggantian; penurunannya memakai identitas sudut ganda.",
        "Subbab ini memakai Bab 1 Subbab A dan Bab 8 sebagai tujuan.",
        "Mengganti hanya sinus tanpa mengganti diferensialnya, sehingga bentuknya bercampur dua peubah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 substitusi tangen "
        "separuh.",
    ),
    s(
        "Menerapkan substitusi pada integran rasional trigonometri",
        "Pembaca mampu menjalankan substitusi tangen separuh dari awal sampai akhir, lalu mengembalikan hasilnya ke "
        "peubah asal.",
        [
            "Urutan: tetapkan t, ganti, sederhanakan, integrasikan, kembalikan",
            "Pengembalian t = tan(x/2)",
            "Contoh ∫dx/(1 + cos x)",
        ],
        "Penerapan substitusi ini menuntut penggantian ketiga bagian integran sekaligus. Pengembalian ke peubah asal "
        "dilakukan melalui t = tan(x/2).",
        "Pertama ganti seluruh bagian, lalu sederhanakan menjadi rasional, kemudian integrasikan dan kembalikan, misalnya "
        "1/(1 + cos x).",
        "Contoh: ∫dx/(1 + cos x) = tan(x/2) + C. Latihan: kerjakan ∫dx/(1 + sin x).",
        "Pembahasan tidak membahas integran rasional yang menuntut pecahan parsial rumit; pola penyelesaiannya ada pada "
        "Bab 8.",
        "Subbab ini memakai Subbab A dan menjadi penerapan utama.",
        "Lupa mengembalikan hasil ke x, sehingga jawaban tidak dalam peubah yang diminta.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.3 tangen separuh.",
    ),
    s(
        "Kapan substitusi ini tidak perlu dipakai",
        "Pembaca mampu menilai kapan cara yang lebih sederhana sudah cukup, lalu memilih substitusi tangen separuh "
        "hanya sebagai pilihan terakhir.",
        [
            "Bentuk yang sudah tertangani substitusi biasa",
            "Bentuk yang tertangani identitas",
            "Contoh sin x cos x dan 1/(1 + cos x)",
        ],
        "Substitusi tangen separuh selalu berhasil pada integran rasional trigonometri, tetapi pekerjaannya panjang. "
        "Bentuk yang sudah tertangani cara lain sebaiknya diselesaikan dengan cara itu.",
        "Pertama periksa apakah substitusi biasa berlaku, lalu periksa identitas, kemudian pilih tangen separuh bila "
        "keduanya gagal, misalnya 1/(1 + cos x).",
        "Contoh: sin x cos x cukup memakai substitusi biasa, sedangkan 1/(1 + cos x) lebih mudah dengan identitas. "
        "Latihan: pilih cara tercepat untuk 1/(1 + sin²x).",
        "Pembahasan tidak melarang pemakaian substitusi ini; yang dianjurkan adalah memilih cara paling murah.",
        "Subbab ini memakai Subbab B dan menjadi patokan pemilihan.",
        "Memakai tangen separuh pada bentuk sederhana, sehingga pekerjaan menjadi jauh lebih panjang tanpa manfaat.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 pemilihan cara trigonometri.",
    ),
    s(
        "Bentuk yang memuat selisih kosinus di penyebut",
        "Pembaca mampu menangani integran dengan selisih di penyebut, lalu memakai substitusi tangen separuh tanpa "
        "terjebak bentuk tak terdefinisi.",
        [
            "Contoh 1/(1 − cos x)",
            "Penyederhanaan sebelum substitusi",
            "Pemeriksaan titik nol penyebut",
        ],
        "Selisih kosinus di penyebut menuntut pemeriksaan titik nol sebelum substitusi. Setelah aman, substitusi tangen "
        "separuh berjalan seperti biasa.",
        "Pertama periksa titik nol penyebutnya, lalu sederhanakan bila mungkin, kemudian substitusikan, misalnya "
        "1/(1 − cos x).",
        "Contoh: ∫dx/(1 − cos x) = −cot(x/2) + C. Latihan: kerjakan ∫dx/(1 − sin x).",
        "Pembahasan tidak membahas bentuk berpenyebut jumlah dan selisih sekaligus; bentuk itu dipecah lebih dahulu.",
        "Subbab ini memakai Subbab A dan Subbab B serta titik nol penyebut dari Buku 10 Bab 2.",
        "Mensubstitusikan tanpa memeriksa titik nol penyebut, sehingga hasilnya melampaui titik tak terdefinisi.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 selisih kosinus.",
    ),
    s(
        "Penyederhanaan integran rasional hasil substitusi",
        "Pembaca mampu menyederhanakan integran rasional yang muncul, lalu memilih cara integrasi yang tepat untuknya.",
        [
            "Penyederhanaan bentuk rasional dalam t",
            "Pemilihan antara pembagian dan pecahan parsial",
            "Contoh integran rasional berderajat sama",
        ],
        "Hasil substitusi sering berupa integran rasional dengan derajat pembilang dan penyebut sama. Pembagian "
        "polinomial atau pecahan parsial menyelesaikannya.",
        "Pertama sederhanakan bentuk rasionalnya, lalu pilih cara, kemudian integrasikan, misalnya bentuk berderajat "
        "sama.",
        "Contoh: integran rasional berderajat sama disederhanakan dengan pembagian lebih dahulu. Latihan: sederhanakan "
        "bentuk (1 + t²)/(1 − t²).",
        "Pembahasan tidak membahas pecahan parsial secara rinci; rinciannya ada pada Bab 8 sampai Bab 10.",
        "Subbab ini memakai Subbab B dan menjadi jembatan ke Bab 8.",
        "Mengintegrasikan bentuk rasional tanpa menyederhanakan, sehingga bentuknya tidak termasuk bentuk dasar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.2 penyederhanaan hasil tangen separuh.",
    ),
    s(
        "Kasus batas: titik tempat tangen separuh tidak terdefinisi",
        "Pembaca mampu menentukan titik yang harus dikecualikan pada substitusi tangen separuh, lalu menyatakan "
        "batasnya.",
        [
            "Titik x = π membuat t tidak terdefinisi",
            "Pemecahan selang pada titik itu",
            "Contoh integran yang memuat titik tersebut",
        ],
        "Tangen separuh tidak terdefinisi di x = π dan kelipatannya. Bila selang integrasi memuat titik itu, "
        "selangnya harus dipecah atau hasilnya dinyatakan dengan catatan.",
        "Pertama periksa letak titik itu terhadap selang, lalu pecah selang bila perlu, kemudian catat batasnya, "
        "misalnya integran pada [0, 2π].",
        "Contoh: integran rasional trigonometri pada [0, 2π] memuat titik x = π yang harus dikecualikan. Latihan: "
        "tentukan titik pengecualian pada [0, 3π].",
        "Pembahasan tidak membahas penanganan melalui limit; bentuk itu menjadi bahan Buku 12.",
        "Subbab ini menutup Bab 7 dan menjadi peringatan bagi Bab 19.",
        "Mengabaikan titik pengecualian, sehingga hasilnya dilaporkan berlaku pada selang yang memuat titik itu.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.4 titik pengecualian "
        "tangen separuh.",
    ),
)

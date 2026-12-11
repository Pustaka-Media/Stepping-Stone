# -*- coding: utf-8 -*-
"""bab11_c13.py — Bab 13 Buku 11: Rasionalisasi dan Bentuk Akar Kubik."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Rasionalisasi dan Bentuk Akar Kubik",
    "Bab ini menggarap integran yang memuat akar tetapi tidak termasuk keluarga kuadrat. Rasionalisasi dan substitusi "
    "pangkat menjadi dua alat utamanya.",
    s(
        "Rasionalisasi bentuk sekawan sederhana",
        "Pembaca mampu merasionalkan integran dengan bentuk sekawan, lalu mengintegrasikan hasilnya.",
        [
            "Perkalian dengan sekawan pembilang atau penyebut",
            "Penghapusan akar kuadrat",
            "Contoh ∫dx/(1 + √x)",
        ],
        "Rasionalisasi menghilangkan akar dari pembilang atau penyebut dengan memakai bentuk sekawannya. Setelah itu "
        "integran menjadi bentuk rasional atau pangkat yang mudah.",
        "Pertama tentukan bagian yang memuat akar, lalu kalikan dengan sekawannya, kemudian sederhanakan, misalnya "
        "1/(1 + √x).",
        "Contoh: ∫dx/(1 + √x) = 2√x − 2 ln(1 + √x) + C. Latihan: kerjakan ∫dx/(√x − 1).",
        "Pembahasan tidak membahas sekawan yang melibatkan akar pangkat tiga; bentuk itu dibahas pada Subbab C.",
        "Subbab ini memakai Bab 2 Subbab C dan menjadi alat pertama bab ini.",
        "Mengalikan hanya pembilang dengan sekawan, sehingga nilai integran berubah.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 rasionalisasi.",
    ),
    s(
        "Substitusi untuk akar pangkat tiga sederhana",
        "Pembaca mampu menghapus akar pangkat tiga melalui substitusi pangkat, lalu mengintegrasikan bentuk hasilnya.",
        [
            "Penetapan u sebagai akar pangkat tiga",
            "Penyelesaian x dalam u",
            "Contoh ∫∛x dx dan ∫dx/(1 + ∛x)",
        ],
        "Akar pangkat tiga dihapus dengan menetapkan peubah bantu sama dengan akar itu. Sisa peubah dinyatakan melalui "
        "pangkat tiga peubah bantu tersebut.",
        "Pertama tetapkan u sebagai akarnya, lalu selesaikan x = u³, kemudian ganti seluruh integran, misalnya "
        "u = ∛x.",
        "Contoh: ∫dx/(1 + ∛x) menjadi integral rasional dalam u setelah substitusi. Latihan: kerjakan ∫∛(x + 1) dx.",
        "Pembahasan tidak membahas akar berpangkat lebih tinggi dari tiga; polanya sama dengan substitusi pangkat.",
        "Subbab ini memakai Bab 2 Subbab A dan menjadi perluasan.",
        "Mengganti akar tanpa menyelesaikan x dalam u, sehingga sisa peubah tidak dapat dihilangkan.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §7.2 akar pangkat tiga.",
    ),
    s(
        "Bentuk yang memuat dua akar berbeda",
        "Pembaca mampu menyatukan dua akar berbeda dengan substitusi pangkat bersama, lalu mengintegrasikan bentuk "
        "hasilnya.",
        [
            "Kelipatan pangkat bersama sebagai peubah bantu",
            "Contoh √x dan ∛x pada satu integran",
            "Pemeriksaan bahwa semua akar hilang",
        ],
        "Dua akar dengan pangkat berbeda disatukan melalui peubah bantu berpangkat kelipatan bersama. Setelah itu semua "
        "akar berubah menjadi pangkat bulat.",
        "Pertama cari kelipatan pangkat bersama, lalu tetapkan substitusinya, kemudian ganti seluruh akar, misalnya "
        "u = x^{1/6}.",
        "Contoh: dengan u = x^{1/6}, akar pangkat dua dan pangkat tiga berubah menjadi pangkat bulat dalam u. Latihan: "
        "tentukan substitusi untuk x^{1/2} dan x^{1/4}.",
        "Pembahasan tidak membahas lebih dari dua akar berbeda; kelipatan bersama tetap dapat dipakai.",
        "Subbab ini memakai Subbab B dan Bab 2 Subbab B.",
        "Memakai kelipatan pangkat yang tidak mencakup kedua akar, sehingga salah satu akar masih tertinggal.",
        "Boelkins, Austin, and Schlicker, *Active Calculus* 2e (2025), §5.5 dua akar berbeda.",
    ),
    s(
        "Pemeriksaan hasil melalui penurunan",
        "Pembaca mampu memeriksa hasil integrasi bentuk berakar melalui penurunan, lalu menunjukkan kesesuaiannya dengan "
        "integran.",
        [
            "Penurunan dengan aturan rantai pada bentuk berakar",
            "Kesalahan yang tertangkap oleh pemeriksaan",
            "Contoh pemeriksaan pada hasil Subbab A",
        ],
        "Hasil integrasi bentuk berakar dapat diperiksa dengan menurunkannya. Aturan rantai akan memunculkan kembali "
        "akar dan penyebut yang sesuai.",
        "Pertama turunkan hasilnya, lalu sederhanakan, kemudian bandingkan dengan integran, misalnya hasil Subbab A.",
        "Contoh: hasil 2√x − 2 ln(1 + √x) diturunkan kembali menghasilkan 1/(1 + √x). Latihan: periksa hasil "
        "∫∛(x + 1) dx.",
        "Pembahasan tidak membahas pemeriksaan numerik; cara itu sudah dipakai pada Buku 09 Bab 10.",
        "Subbab ini memakai Subbab A sampai C dan menjadi penutup rangkaian.",
        "Memeriksa hasil tanpa aturan rantai, sehingga faktor turunan akar tidak ikut diperiksa.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §3.5 pemeriksaan hasil bentuk berakar.",
    ),
    s(
        "Kasus batas: bentuk berakar yang tidak tertutup",
        "Pembaca mampu mengenali bentuk berakar yang tetap tidak tertutup setelah rasionalisasi, lalu memilih jalan lain.",
        [
            "Contoh √(1 + x³) dan √(sin x)",
            "Rasionalisasi tidak menolong pada akar tak linear",
            "Pilihan: numerik atau deret",
        ],
        "Rasionalisasi dan substitusi pangkat hanya menolong pada akar yang berbentuk pangkat atau linear. Akar dari "
        "fungsi yang lebih rumit tetap tidak tertutup.",
        "Pertama periksa bentuk di dalam akar, lalu periksa apakah substitusi pangkat berlaku, kemudian pilih jalan "
        "lain, misalnya √(1 + x³).",
        "Contoh: √(1 + x³) dan √(sin x) tidak tertutup dengan teknik bab ini. Latihan: tentukan apakah √(1 + x²) "
        "tertutup.",
        "Pembahasan tidak membahas integral eliptik; bentuk itu di luar cakupan buku ini.",
        "Subbab ini menutup Bab 13 dan menjadi peringatan bagi Bab 15.",
        "Memaksakan rasionalisasi pada akar tak linear, sehingga pekerjaan berlangsung tanpa hasil.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 batas rasionalisasi.",
    ),
)

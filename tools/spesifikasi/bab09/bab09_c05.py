# -*- coding: utf-8 -*-
"""bab09_c05.py — Bab 5 Buku 09: Antiturunan Eksponensial dan Bentuk Akar."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Antiturunan Eksponensial dan Bentuk Akar",
    "Bab ini menggarap keluarga eksponensial bersama bentuk akar yang sudah ditulis sebagai pangkat. Keduanya "
    "diletakkan berdampingan karena sumber kesalahannya sama: pangkat yang berada di tempat yang salah.",
    s(
        "Antiturunan e^x dan sifat tetap dirinya",
        "Pembaca mampu memakai sifat e^x yang sama dengan turunannya sendiri untuk menuliskan antiturunannya, "
        "lalu memeriksa hasil dengan penurunan.",
        [
            "e^x sebagai satu-satunya fungsi dasar yang turunannya dirinya sendiri",
            "Faktor konstanta pada pangkat",
            "Contoh ∫e^x dx dan ∫3e^x dx",
        ],
        "Fungsi e^x memiliki turunan yang sama dengan dirinya sendiri, sehingga antiturunannya juga e^x "
        "ditambah konstanta. Sifat ini membuat pemeriksaan hasil sangat cepat.",
        "Pertama kenali bentuk e^x tanpa faktor peubah pada pangkat, lalu integrasikan, kemudian periksa dengan "
        "menurunkan, misalnya 3e^x menghasilkan 3e^x.",
        "Contoh: ∫e^x dx = e^x + C, dan ∫3e^x dx = 3e^x + C. Latihan: hitung ∫(e^x/2) dx.",
        "Pembahasan tidak membahas e^{kx} untuk k ≠ 1; bentuk itu memerlukan penulisan ulang dan dibahas pada "
        "Bab 15.",
        "Subbab ini memakai turunan eksponensial Buku 04 Bab 6 dan menjadi dasar Subbab B.",
        "Menganggap antiturunan e^x sama dengan e^x/x karena pangkatnya diperlakukan seperti pangkat biasa.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 antiturunan "
        "eksponensial.",
    ),
    s(
        "Antiturunan a^x dan peran faktor ln a",
        "Pembaca mampu menurunkan bentuk antiturunan a^x melalui penulisan ulang ke basis e, lalu memakai "
        "faktor 1/ln a.",
        [
            "Penulisan a^x sebagai e^{x ln a}",
            "Faktor 1/ln a sebagai pembagi tetap",
            "Contoh ∫2^x dx dan ∫10^x dx",
        ],
        "Basis selain e memerlukan faktor pembagi ln a karena turunan a^x memuat ln a. Penulisan ulang ke basis e "
        "memperlihatkan asal faktor itu.",
        "Pertama tuliskan a^x ke basis e, lalu integrasikan, kemudian bagi dengan ln a, misalnya 2^x menghasilkan "
        "2^x/ln 2.",
        "Contoh: ∫2^x dx = 2^x/ln 2 + C, dan ∫10^x dx = 10^x/ln 10 + C. Latihan: hitung ∫5^x dx.",
        "Pembahasan tidak membahas basis yang berupa parameter; bentuk semacam itu dipakai pada Buku 14 Bab 12.",
        "Subbab ini memakai Subbab A dan turunan a^x pada Buku 04 Bab 6.",
        "Menghilangkan faktor 1/ln a, sehingga hasil turunannya menjadi ln a kali terlalu besar.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.6 antiturunan fungsi eksponensial umum.",
    ),
    s(
        "Akar pangkat tiga dan pangkat rasional lain",
        "Pembaca mampu mengintegrasikan akar pangkat tiga dan pangkat rasional lain setelah menuliskannya sebagai "
        "pangkat pecahan.",
        [
            "Penulisan ∛(x²) sebagai x^{2/3}",
            "Penyederhanaan pangkat baru setelah integrasi",
            "Contoh ∫∛x dx dan ∫∛(x²) dx",
        ],
        "Akar pangkat tiga dan akar berpangkat lain mengikuti aturan pangkat begitu ditulis sebagai pangkat "
        "pecahan. Penyederhanaan di akhir menjaga hasil tetap terbaca.",
        "Pertama ubah akar menjadi pangkat, lalu integrasikan, kemudian sederhanakan pangkat barunya, misalnya "
        "x^{1/3} menjadi (3/4)x^{4/3}.",
        "Contoh: ∫∛x dx = (3/4)x^{4/3} + C, dan ∫∛(x²) dx = (3/5)x^{5/3} + C. Latihan: hitung ∫x^{2/3} dx.",
        "Pembahasan tidak membahas akar yang berada di penyebut bersama suku lain; bentuk itu memerlukan "
        "penulisan ulang pada Bab 14.",
        "Subbab ini memakai Bab 4 Subbab D dan menjadi bekal Bab 7.",
        "Membalik pembilang dan penyebut pada pangkat baru, sehingga hasilnya menjadi kebalikan dari yang benar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.2 akar pangkat tiga.",
    ),
    s(
        "Bentuk yang tampak eksponensial tetapi bukan",
        "Pembaca mampu membedakan x^e dari e^x, lalu memilih aturan yang tepat untuk masing-masing.",
        [
            "Letak peubah sebagai penentu aturan",
            "Bentuk e^e dan x^e sebagai pembanding",
            "Contoh ∫x^e dx dan ∫e^x dx",
        ],
        "Fungsi yang tampak serupa dapat berasal dari keluarga berbeda. Letak peubah menentukan apakah aturan "
        "pangkat atau aturan eksponensial yang berlaku.",
        "Pertama periksa letak peubahnya, lalu pilih aturannya, kemudian periksa hasil dengan penurunan, misalnya "
        "x^e memakai aturan pangkat.",
        "Contoh: ∫x^e dx = x^{e+1}/(e+1) + C, sedangkan ∫e^x dx = e^x + C. Latihan: tentukan aturan untuk "
        "∫e^{e} dx.",
        "Pembahasan tidak membahas x^x yang memerlukan penulisan ulang khusus; bentuk itu menjadi bahan Buku 11.",
        "Subbab ini memakai Subbab A dan B serta menegaskan kembali Bab 3 Subbab E.",
        "Memakai aturan eksponensial pada x^e, sehingga hasilnya memuat ln x yang tidak seharusnya muncul.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.4 bentuk eksponensial dan pangkat.",
    ),
    s(
        "Kasus batas: integran eksponensial yang tidak elementer",
        "Pembaca mampu mengenali integran eksponensial yang antiturunannya tidak tertutup, lalu memilih jalan "
        "lain yang sah.",
        [
            "Contoh e^{−x²} dan e^{x}/x",
            "Perbedaan antara tidak tertutup dan tidak ada",
            "Pilihan: penulisan deret atau nilai numerik",
        ],
        "Sebagian integran eksponensial tidak memiliki antiturunan elementer walaupun fungsinya kontinu. "
        "Pengenalan keadaan ini menghindari penelusuran teknik yang tidak akan berhasil.",
        "Pertama periksa apakah pangkatnya linear, lalu periksa apakah ada faktor pendamping, kemudian pilih "
        "jalan lain bila keduanya gagal, misalnya e^{−x²} diserahkan ke deret.",
        "Contoh: e^{−x²} dan e^{x}/x tidak memiliki antiturunan elementer, sedangkan x e^{x²} memilikinya. "
        "Latihan: tentukan mana yang tertutup di antara e^{2x} dan e^{x²}.",
        "Pembahasan tidak membahas deret pangkat; bentuk itu menjadi bahan Buku 32 Bab 4.",
        "Subbab ini menutup Bab 5 dan menjadi peringatan bagi Bab 19.",
        "Memaksakan aturan eksponensial pada e^{−x²} lalu melaporkan hasil yang salah sebagai antiturunan.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §7.5 integran "
        "eksponensial tanpa antiturunan elementer.",
    ),
)

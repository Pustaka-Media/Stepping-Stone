# -*- coding: utf-8 -*-
"""bab09_c06.py — Bab 6 Buku 09: Antiturunan Sinus, Kosinus, dan Sekan Kuadrat."""

from __future__ import annotations

from _umum import bab, s

BAB = bab(
    "Antiturunan Sinus, Kosinus, dan Sekan Kuadrat",
    "Bab ini menggarap tiga bentuk trigonometri yang paling langsung, sekaligus menegaskan peran satuan radian. "
    "Bentuk yang lebih rumit ditunda sampai Bab 7 dan Bab 8.",
    s(
        "Pasangan sinus dan kosinus beserta tanda negatifnya",
        "Pembaca mampu menuliskan antiturunan sin x dan cos x tanpa menukar tandanya, lalu memeriksa hasil dengan "
        "penurunan.",
        [
            "Antiturunan sin x bernilai negatif kosinus",
            "Antiturunan cos x bernilai positif sinus",
            "Contoh ∫sin x dx dan ∫cos x dx",
        ],
        "Antiturunan diperoleh dengan membalik pasangan turunan. Karena turunan cos x bernilai −sin x, antiturunan "
        "sin x memuat tanda negatif, sedangkan antiturunan cos x tidak.",
        "Pertama ingat pasangan turunan yang bersesuaian, lalu balik arahnya sambil menjaga tanda, kemudian "
        "periksa dengan penurunan, misalnya sin x menjadi −cos x.",
        "Contoh: ∫sin x dx = −cos x + C, dan ∫cos x dx = sin x + C. Latihan: hitung ∫3 sin x dx.",
        "Pembahasan tidak membahas sudut bersatuan derajat; seluruh bab memakai radian seperti pada Buku 04 Bab 6.",
        "Subbab ini memakai turunan trigonometri Buku 04 Bab 6 dan menjadi dasar Bab 7.",
        "Menuliskan antiturunan sin x sebagai cos x, sehingga tanda hasilnya terbalik dan pemeriksaan gagal.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 antiturunan "
        "trigonometri.",
    ),
    s(
        "Radian sebagai satuan wajib pada antiturunan trigonometri",
        "Pembaca mampu menjelaskan mengapa hasil antiturunan trigonometri hanya berlaku dalam radian, lalu "
        "menunjukkan akibat pemakaian derajat.",
        [
            "Asal faktor satuan pada turunan trigonometri",
            "Akibat pemakaian derajat pada hasil",
            "Contoh ∫sin(2x) dx dalam radian dan pembandingnya dalam derajat",
        ],
        "Rumus turunan trigonometri yang dipakai seluruh buku berlaku untuk sudut dalam radian. Pemakaian derajat "
        "menyisipkan faktor π/180 yang membuat hasil antiturunan tidak lagi sederhana.",
        "Pertama pastikan sudut dinyatakan dalam radian, lalu integrasikan dengan rumus baku, kemudian periksa "
        "satuannya, misalnya sin(2x) dengan x dalam radian.",
        "Contoh: ∫sin(2x) dx = −cos(2x)/2 + C bila x dalam radian. Latihan: jelaskan apa yang berubah bila x "
        "dinyatakan dalam derajat.",
        "Pembahasan tidak menurunkan faktor konversi derajat ke radian; penurunannya ada pada buku trigonometri.",
        "Subbab ini memakai Subbab A dan menjadi syarat berlakunya Bab 7 sampai Bab 8.",
        "Mengabaikan satuan sudut, sehingga hasil antiturunan dilaporkan tanpa faktor konversi yang diperlukan.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §5.5 satuan radian pada antiturunan "
        "trigonometri.",
    ),
    s(
        "Antiturunan sekan kuadrat dan kosekan kuadrat",
        "Pembaca mampu memakai pasangan turunan tangen dan kotangen untuk menuliskan antiturunan sekan kuadrat dan "
        "kosekan kuadrat.",
        [
            "Turunan tan x adalah sec²x",
            "Turunan cot x adalah −csc²x",
            "Contoh ∫sec²x dx dan ∫csc²x dx",
        ],
        "Sekan kuadrat dan kosekan kuadrat muncul sebagai turunan tangen dan kotangen. Arah baliknya memberi "
        "antiturunan yang sangat singkat, dengan tanda yang berbeda pada kedua pasangan.",
        "Pertama kenali bentuk kuadratnya, lalu pilih pasangan turunan yang sesuai, kemudian periksa tandanya, "
        "misalnya sec²x kembali ke tan x tanpa tanda tambahan.",
        "Contoh: ∫sec²x dx = tan x + C, dan ∫csc²x dx = −cot x + C. Latihan: hitung ∫2 sec²x dx.",
        "Pembahasan tidak membahas sekan berpangkat lain; bentuk itu memerlukan penulisan ulang pada Bab 8.",
        "Subbab ini memakai Subbab A dan turunan tangen Buku 04 Bab 6.",
        "Menuliskan antiturunan csc²x sebagai cot x tanpa tanda negatif, sehingga hasilnya berlawanan tanda.",
        "Strang and Herman, *Calculus Volume 2*, OpenStax (2016), §1.6 antiturunan sekan dan kosekan kuadrat.",
    ),
    s(
        "Bentuk linear di dalam argumen trigonometri",
        "Pembaca mampu mengintegrasikan sin(kx) dan cos(kx) dengan membagi hasilnya dengan k, lalu memeriksa "
        "kembali hasilnya.",
        [
            "Pembagi k berasal dari turunan argumen kx",
            "Berlaku untuk k positif maupun negatif",
            "Contoh ∫cos(3x) dx dan ∫sin(x/2) dx",
        ],
        "Argumen linear menyumbang faktor k pada turunan, sehingga antiturunannya dibagi dengan k. Pola ini adalah "
        "bentuk paling sederhana dari penggantian peubah yang dibahas pada Bab 15.",
        "Pertama tandai koefisien argumennya, lalu integrasikan fungsi luarnya, kemudian bagi dengan koefisien "
        "itu, misalnya cos(3x) menjadi sin(3x)/3.",
        "Contoh: ∫cos(3x) dx = sin(3x)/3 + C, dan ∫sin(x/2) dx = −2 cos(x/2) + C. Latihan: hitung ∫cos(5x) dx.",
        "Pembahasan berhenti pada argumen linear; argumen kuadrat atau hasil kali memerlukan teknik Buku 11.",
        "Subbab ini memakai Subbab A dan menjadi pratinjau Bab 15.",
        "Mengalikan dengan k alih-alih membaginya, sehingga hasil turunannya menjadi k² kali terlalu besar.",
        "Hughes-Hallett dkk., *Calculus: Single Variable* 7e, Wiley (2017), §6.3 argumen linear pada "
        "antiturunan trigonometri.",
    ),
    s(
        "Kasus batas: tanda yang berubah pada selang berbeda",
        "Pembaca mampu memeriksa hasil antiturunan trigonometri pada beberapa titik berbeda, lalu menunjukkan "
        "bahwa tanda negatif berlaku di seluruh selang.",
        [
            "Pemeriksaan tanda pada dua titik berbeda",
            "Kesalahan yang hanya muncul pada satu jenis selang",
            "Contoh antiturunan cos x pada selang (0, π/2) dan (π, 3π/2)",
        ],
        "Kesalahan tanda pada antiturunan trigonometri tidak selalu terlihat bila pemeriksaan hanya dilakukan pada "
        "satu titik. Pemeriksaan pada dua selang berbeda membuat kesalahan itu tampak.",
        "Pertama pilih dua titik dari selang berbeda, lalu bandingkan hasil turunan dengan integran di kedua "
        "titik, kemudian perbaiki tandanya bila ada ketidaksesuaian, misalnya cos x pada (0, π/2).",
        "Contoh: ∫cos x dx = sin x + C benar di semua selang karena turunannya kembali cos x. Latihan: periksa "
        "∫sin x dx = cos x + C pada x = π/2.",
        "Pembahasan tidak membahas antiturunan yang berbeda bentuk pada selang berbeda; kasus itu muncul pada "
        "Bab 12.",
        "Subbab ini menutup Bab 6 dan menjadi latihan bagi pemeriksaan Bab 10.",
        "Memeriksa hasil hanya pada x = 0, tempat banyak kesalahan tanda tidak terlihat karena nilainya nol.",
        "Stewart, Clegg, and Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §5.4 pemeriksaan "
        "antiturunan trigonometri.",
    ),
)

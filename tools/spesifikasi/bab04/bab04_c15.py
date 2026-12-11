# -*- coding: utf-8 -*-
"""bab04_c15.py — Bab 15 Buku 04: Aturan Rantai Berlapis dan Strategi Memilih Aturan."""

from _umum import bab, s

BAB = bab(
    "Aturan Rantai Berlapis dan Strategi Memilih Aturan",
    "Bab ini mengubah kumpulan aturan menjadi cara kerja: membaca struktur terluar fungsi, menentukan aturan mana "
    "yang dipakai lebih dahulu, lalu menyusun urutan lapisan. Tanpa strategi ini, fungsi majemuk sering diturunkan "
    "dengan aturan yang salah walaupun setiap aturan sudah dihafal.",
    s(
        "Membaca struktur terluar sebuah fungsi majemuk",
        "Pembaca mampu menandai operasi terluar sebuah fungsi majemuk, lalu menyebutkan aturan yang dipakai lebih "
        "dahulu.",
        [
            "Operasi terluar sebagai penentu aturan pertama",
            "Urutan lazim: pangkat, hasil kali, hasil bagi, komposisi",
            "Contoh y = sin(x²) dan y = sin²x yang struktur terluarnya berbeda",
        ],
        "Struktur terluar adalah operasi yang terakhir dikerjakan ketika fungsi dihitung. Operasi itulah yang "
        "menentukan aturan pertama, sedangkan bagian dalamnya ditangani kemudian.",
        "Pertama tulis fungsi dalam bentuk yang menunjukkan operasi terluarnya, lalu tentukan aturannya, kemudian "
        "tandai bagian dalamnya, misalnya sin(x²) berstruktur komposisi sedangkan sin²x berstruktur pangkat.",
        "Contoh: y = sin(x²) diturunkan dengan aturan rantai menjadi 2x cos(x²), sedangkan y = sin²x diturunkan "
        "menjadi 2 sin x cos x. Latihan: tentukan struktur terluar y = e^{x²} dan y = (e^x)².",
        "Pembahasan tidak membahas fungsi dengan struktur yang benar-benar tumpang tindih tanpa bentuk baku; fungsi "
        "semacam itu ditulis ulang lebih dahulu.",
        "Subbab ini memakai aturan dasar Bab 3 dan Bab 5 serta menjadi dasar Subbab B sampai E.",
        "Menganggap sin(x²) dan sin²x sama, sehingga aturan yang dipakai tertukar dan hasilnya salah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 strategi memilih "
        "aturan.",
    ),
    s(
        "Komposisi bersarang tiga lapis dan urutan aturan rantainya",
        "Pembaca mampu menurunkan komposisi tiga lapis dengan mengalikan turunan setiap lapisan menurut urutan dari "
        "luar ke dalam.",
        [
            "Perkalian tiga faktor: turunan lapisan luar, tengah, dan dalam",
            "Pemeriksaan jumlah faktor sebagai pemeriksaan kelengkapan",
            "Contoh y = √(1 + sin(3x))",
        ],
        "Komposisi tiga lapis menuntut aturan rantai yang dipakai dua kali. Hasilnya memuat tiga faktor, satu untuk "
        "setiap lapisan, dan jumlah faktor itu menjadi pemeriksaan kelengkapan.",
        "Pertama tandai ketiga lapisan, lalu turunkan dari luar ke dalam, kemudian kalikan semuanya, misalnya "
        "√(1 + sin 3x) memberi tiga faktor dengan hasil cos(3x) di salah satunya.",
        "Contoh: y = √(1 + sin 3x) mempunyai y′ = 3 cos(3x)/(2√(1 + sin 3x)). Latihan: turunkan y = (1 + cos(2x))³.",
        "Pembahasan berbatas pada tiga lapisan; komposisi lebih dalam dikerjakan dengan pola yang sama dan tidak "
        "menambah aturan baru.",
        "Subbab ini memakai aturan rantai Bab 3 dan menjadi bahan Subbab C.",
        "Menghasilkan dua faktor untuk komposisi tiga lapis, sehingga turunan lapisan terdalam hilang.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §3.4 aturan rantai berlapis.",
    ),
    s(
        "Menggabungkan aturan hasil bagi dengan aturan rantai",
        "Pembaca mampu menurunkan fungsi yang memuat hasil bagi sekaligus komposisi dengan menyusun urutan aturan "
        "yang tepat.",
        [
            "Aturan hasil bagi di luar dan aturan rantai di dalam",
            "Penurunan pembilang dan penyebut secara terpisah lebih dahulu",
            "Contoh y = (x² + 1)³/(x − 1)²",
        ],
        "Penggabungan aturan terjadi ketika sebuah fungsi memuat hasil bagi yang pembilang atau penyebutnya berupa "
        "komposisi. Urutan kerjanya: turunkan bagian dalam lebih dahulu, lalu susun aturan hasil bagi.",
        "Pertama turunkan pembilang dengan aturan rantai, lalu penyebutnya, kemudian susun aturan hasil bagi, misalnya "
        "(x² + 1)³ memberi 6x(x² + 1)².",
        "Contoh: y = (x² + 1)³/(x − 1)² memerlukan dua penurunan dengan aturan rantai sebelum aturan hasil bagi "
        "disusun. Latihan: turunkan y = √(x)/(x² + 1).",
        "Pembahasan tidak mengulang bentuk aturan hasil bagi yang sudah dibahas pada Bab 5; di sini yang dilatih "
        "urutannya.",
        "Subbab ini memakai Bab 5 Subbab D dan menjadi bahan Subbab D.",
        "Menyusun aturan hasil bagi lebih dahulu lalu lupa menurunkan bagian dalam, sehingga hasilnya kehilangan "
        "faktor.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.1 penggabungan aturan.",
    ),
    s(
        "Menyederhanakan bentuk sebelum menurunkan",
        "Pembaca mampu memilih antara menyederhanakan lebih dahulu atau menurunkan langsung, lalu menjelaskan "
        "keuntungan masing-masing.",
        [
            "Penyederhanaan yang menghilangkan kebutuhan aturan hasil bagi",
            "Kasus ketika penurunan langsung lebih singkat",
            "Contoh y = (x² − 1)/(x − 1) dan y = x²/x³",
        ],
        "Penyederhanaan sebelum penurunan mengubah bentuk fungsi menjadi lebih sederhana tanpa mengubah nilainya di "
        "titik yang sah. Keuntungannya berupa lebih sedikit aturan yang harus dipakai.",
        "Pertama periksa apakah bentuknya dapat disederhanakan, lalu pilih jalur yang lebih singkat, kemudian periksa "
        "hasilnya di satu titik, misalnya x²/x³ disederhanakan menjadi 1/x dengan turunan −1/x².",
        "Contoh: y = x²/x³ disederhanakan menjadi 1/x sehingga turunannya −1/x² tanpa aturan hasil bagi. Latihan: "
        "sederhanakan lebih dahulu y = (x³ + x)/x lalu turunkan.",
        "Pembahasan tidak membahas penyederhanaan yang mengubah domain; titik yang hilang tetap dicatat seperti pada "
        "Bab 5 Subbab E.",
        "Subbab ini memakai Subbab C dan menjadi bahan pemeriksaan Bab 17.",
        "Menyederhanakan dengan membagi suku per suku pada penjumlahan di penyebut, padahal cara itu tidak sah.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §3.6 penyederhanaan "
        "sebelum penurunan.",
    ),
    s(
        "Kasus batas: bentuk menyamar antara pangkat konstan dan pangkat peubah",
        "Pembaca mampu membedakan fungsi berpangkat konstan dari fungsi berpangkat peubah yang bentuknya mirip, lalu "
        "memilih aturan yang tepat.",
        [
            "Contoh x^π yang berpangkat konstan dan π^x yang berbasis konstan",
            "Contoh x^x yang berpangkat peubah sehingga memerlukan logaritma",
            "Pemeriksaan cepat melalui letak peubahnya",
        ],
        "Bentuk menyamar adalah fungsi yang tampak serupa tetapi berbeda letak peubahnya. Letak itu menentukan aturan "
        "yang dipakai, dan kekeliruannya menghasilkan turunan yang sama sekali salah.",
        "Pertama periksa letak peubahnya, lalu pilih aturannya, kemudian periksa hasilnya pada satu titik, misalnya "
        "x^π memakai aturan pangkat sedangkan π^x memakai aturan eksponensial.",
        "Contoh: x^π diturunkan menjadi πx^{π−1}, π^x menjadi π^x ln π, dan x^x memerlukan diferensiasi logaritmik. "
        "Latihan: tentukan aturan untuk x^{√2} dan (√2)^x.",
        "Pembahasan berhenti pada pemilihan aturan; diferensiasi logaritmik secara rinci sudah dibahas pada Bab 9.",
        "Subbab ini menutup Bab 15 dan menjadi bahan pemeriksaan Bab 18.",
        "Memakai aturan pangkat pada π^x, sehingga hasilnya kehilangan faktor ln π.",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §2.4 bentuk menyamar fungsi pangkat.",
    ),
)

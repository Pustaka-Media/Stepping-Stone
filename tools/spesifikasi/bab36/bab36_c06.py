# -*- coding: utf-8 -*-
"""bab36_c06.py — Bab 6 Buku 36: Metode Koefisien Tak Tentu: Gaya Eksponen dan Trigonometri."""

from _umum import bab_batas as bab, s

S1 = "Paul's Online Math Notes, *Differential Equations — Undetermined Coefficients*, tebakan untuk eksponen dan sinus-kosinus."
S2 = "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §17.2 gaya eksponen dan trigonometri."
S3 = "Strang dan Herman, *Calculus Volume 2*, OpenStax (2016), §4.7 solusi khusus untuk gaya trigonometri."
S4 = "MIT OpenCourseWare 18.03SC, *Notes: Forced Second Order ODEs*, tebakan pasangan sinus dan kosinus."

BAB = bab(
    "Metode Koefisien Tak Tentu: Gaya Eksponen dan Trigonometri",
    "Bab ini melanjutkan metode koefisien tak tentu untuk gaya eksponensial dan gaya trigonometri, termasuk keharusan menebak "
    "pasangan sinus dan kosinus sekaligus.",
    "Pembahasan dibatasi pada gaya tunggal berbentuk eksponen atau sinus-kosinus. Gaya gabungan dibahas secara ringkas pada "
    "subbab terakhir.",
    s(
        "Tebakan untuk gaya eksponensial",
        "Pembaca mampu menyusun dan menentukan tebakan untuk gaya eksponensial.",
        ["Bentuk Ae^{kt}", "Pencocokan koefisien", "Pengali t bila perlu"],
        "Gaya eksponensial ditebak dengan bentuk eksponensial berkoefisien tak tentu. Bila eksponennya sama dengan akar "
        "karakteristik, tebakan dikalikan t.",
        "Tulis tebakan eksponensial, substitusikan, cocokkan koefisiennya, lalu periksa apakah perlu pengali t.",
        "Contoh: y'' − 4y' − 12y = 3e^{5t} memberi A = −3/7. Latihan: tentukan tebakan untuk gaya e^{−2t} pada persamaan yang "
        "sama.",
        "Pembahasan tidak membahas gaya eksponensial berkoefisien variabel; eksponen dianggap tetap.",
        "Subbab ini melanjutkan gaya polinomial Bab 5 dan menjadi kasus gaya pertama bab ini.",
        "Memakai tebakan e^{5t} tanpa koefisien sehingga tidak ada yang dapat dicocokkan.",
        S4,
    ),
    s(
        "Tebakan pasangan sinus dan kosinus",
        "Pembaca mampu menyusun tebakan yang memuat sinus dan kosinus sekaligus.",
        ["Dua koefisien", "Turunan yang bertukar", "Pencocokan bersama"],
        "Gaya sinus atau kosinus ditebak dengan pasangan sinus dan kosinus, karena turunan sinus menghasilkan kosinus dan "
        "sebaliknya. Menebak satu suku saja tidak cukup.",
        "Tulis tebakan berpasangan, turunkan dua kali, substitusikan, lalu selesaikan kedua koefisien bersama-sama.",
        "Contoh: y'' − 4y' − 12y = sin 2t memberi A = −1/20 dan B = 1/40. Latihan: tentukan tebakan untuk gaya cos 3t.",
        "Pembahasan tidak membahas gaya dengan fase awal; bentuk sinus dan kosinus sudah mencakupnya.",
        "Subbab ini melanjutkan Subbab A dan menjadi kasus gaya kedua.",
        "Menebak hanya A sin 2t sehingga suku kosinusnya tidak dapat dicocokkan.",
        S1,
    ),
    s(
        "Gaya yang menyerupai solusi homogen",
        "Pembaca mampu menangani gaya trigonometri atau eksponen yang frekuensinya sama dengan solusi homogen.",
        ["Frekuensi sama", "Pengali t", "Pertumbuhan amplitudo"],
        "Bila frekuensi gaya sama dengan frekuensi solusi homogen, tebakan dikalikan t. Akibatnya amplitudo solusi khusus "
        "tumbuh terhadap waktu, gejala yang mendasari resonansi.",
        "Bandingkan frekuensi gaya dengan akar karakteristik, bila sama kalikan tebakan dengan t, lalu cocokkan koefisiennya.",
        "Contoh: y'' + 4y = sin 2t memiliki solusi khusus yang memuat faktor t cos 2t. Latihan: tentukan tebakan untuk "
        "y'' + 9y = cos 3t.",
        "Pembahasan tidak membahas resonansi secara fisis; hal itu menjadi urusan Bab 11.",
        "Subbab ini melanjutkan Subbab B dan menjadi gejala penting pada getaran.",
        "Mengabaikan kesamaan frekuensi sehingga substitusi menghasilkan persamaan mustahil.",
        S3,
    ),
    s(
        "Gaya gabungan dan prinsip penjumlahan",
        "Pembaca mampu menangani gaya yang merupakan jumlah beberapa bentuk.",
        ["Pemisahan gaya", "Solusi khusus tiap bagian", "Penjumlahan hasil"],
        "Bila gaya merupakan jumlah beberapa bentuk, solusi khususnya adalah jumlah solusi khusus masing-masing bagian. Setiap "
        "bagian ditangani dengan tebakannya sendiri.",
        "Pecah gaya menjadi bagian, tentukan solusi khusus tiap bagian, lalu jumlahkan hasilnya.",
        "Contoh: gaya 3e^{5t} + sin 2t ditangani dengan dua tebakan terpisah. Latihan: tentukan solusi khusus untuk gaya "
        "t + cos t.",
        "Pembahasan tidak membahas gaya berjumlah banyak; dua bagian dianggap cukup.",
        "Subbab ini melanjutkan Subbab A dan B serta menjadi perluasan metode.",
        "Menebak satu bentuk untuk seluruh gaya gabungan sehingga sebagian suku tidak tercakup.",
        S2,
    ),
    s(
        "Membandingkan dengan variasi parameter",
        "Pembaca mampu menjelaskan kapan metode koefisien tak tentu tidak dipakai.",
        ["Kelas gaya terbatas", "Koefisien tetap", "Pilihan metode lain"],
        "Metode koefisien tak tentu hanya berlaku untuk kelas gaya yang terbatas dan koefisien tetap. Untuk gaya di luar kelas "
        "itu, metode variasi parameter dipakai dan tidak dibahas pada buku ini.",
        "Periksa bentuk gaya dan koefisiennya, bila di luar kelas metode ini gunakan cara lain, lalu catat batasnya.",
        "Contoh: gaya berbentuk 1/t tidak termasuk kelas yang dapat ditebak sehingga metode ini tidak berlaku. Latihan: "
        "tentukan apakah gaya sec t dapat ditangani metode ini.",
        "Pembahasan tidak mengajarkan variasi parameter; hanya batas metode yang ditandai.",
        "Subbab ini menutup Bab 6 dan menyambung ke pengurangan orde lanjutan Bab 7.",
        "Memaksakan tebakan pada gaya yang tidak termasuk kelasnya.",
        S4,
    ),
)

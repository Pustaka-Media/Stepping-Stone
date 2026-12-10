# -*- coding: utf-8 -*-
"""bab01_c11.py — Bab 11 Buku 01: Pemetaan fungsi: definisi, notasi, domain, dan range."""

from _umum import bab, s

BAB = bab(
    "Pemetaan fungsi: definisi, notasi, domain, dan range",
    "Fungsi didefinisikan sebagai relasi pemetaan tunggal satu peubah real, lalu notasi evaluasi "
    "diterapkan pada masukan numerik dan aljabar, dan domain alami serta range fungsi elementer "
    "ditentukan dari bentuk rumusnya, dan pembaca dapat memutuskan apakah sebuah aturan merupakan "
    "fungsi, mengevaluasi f(a) dengan benar, menemukan domain dari penyebut dan akar, serta "
    "memperoleh range lewat pemetaan balik, dan uji garis vertikal tidak diajarkan di sini, "
    "begitu pula kekontinuan dan limit. Tidak mengajarkan uji garis vertikal karena kriteria itu "
    "milik Bab 12; kekontinuan dan limit menjadi wewenang Buku 03 Bab 1 sampai Bab 10.",
    s(
        "Definisi pemetaan dan syarat ketunggalan nilai",
        "Pembaca memahami fungsi sebagai aturan yang memasangkan setiap anggota domain dengan tepat "
        "satu anggota kodomain serta dapat menguji syarat ketunggalan itu.",
        [
            "Pengertian aturan pemetaan",
            "Domain, kodomain, dan range",
            "Syarat setiap masukan memiliki tepat satu keluaran",
            "Contoh aturan yang gagal memenuhi syarat ketunggalan",
        ],
        "Fungsi dari A ke B adalah aturan yang menetapkan tepat satu anggota B untuk setiap anggota "
        "A. Himpunan A disebut domain dan himpunan nilai yang benar-benar tercapai disebut range. f: "
        "A → B untuk menyatakan pemetaan; f(x) untuk nilai yang dipasangkan dengan x; domain "
        "dilambangkan D_f dan range dilambangkan R_f.",
        "Uji ketunggalan dengan mengambil satu masukan sembarang lalu menghitung keluarannya; bila "
        "muncul dua nilai berbeda untuk masukan yang sama, aturan itu bukan fungsi.",
        "Contoh: Aturan f(x) = √x dengan domain x ≥ 0 adalah fungsi karena setiap masukan memberi "
        "satu nilai, sedangkan aturan y² = x bukan fungsi pada ℝ karena x = 4 memberi y = 2 dan y = "
        "−2. Latihan: jelaskan mengapa aturan y² = x bukan fungsi y atas x.",
        "Definisi verbal disertai empat contoh aturan, dua di antaranya ditolak dengan alasan yang "
        "dinyatakan secara eksplisit. Domain dan kodomain harus dinyatakan lebih dulu karena aturan "
        "yang sama dapat menjadi fungsi atau bukan bergantung pada himpunan yang dipilih.",
        "Bab 12 buku ini menyediakan kriteria geometris untuk menolak aturan yang gagal, pengertian "
        "pemetaan sebagai struktur aljabar diperluas di berkas Aljabar Buku 06, dan fungsi sebagai "
        "objek limit diperkenalkan di Buku 03 Bab 1.",
        "Menyebut setiap persamaan dua peubah sebagai fungsi; menyamakan kodomain dengan range; "
        "menganggap aturan yang tidak terdefinisi di sebagian domain otomatis bukan fungsi.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 tabel "
        "tanda.",
    ),
    s(
        "Notasi f(a) dan perbedaan f dari peubah bebas x",
        "Pembaca dapat membaca notasi fungsi secara tepat, membedakan f sebagai aturan dari f(a) "
        "sebagai nilai, serta menghitung f pada masukan berbentuk ekspresi aljabar.",
        [
            "Notasi f(x) dan f(a)",
            "Evaluasi pada masukan numerik serta aljabar",
            "Bentuk f(x + h) yang menjadi bahan kerja kalkulus",
            "Perbedaan lambang f dari peubah bebas x",
        ],
        "Notasi f(x) dibaca f dari x dan menyatakan nilai yang dihasilkan aturan f pada masukan x. "
        "Simbol f sendiri adalah nama aturan, bukan hasil kali f dengan x. f(x), f(a), f(x + h), dan "
        "f(a + Δx); tanda kurung pada notasi fungsi bukan tanda kurung perkalian; Δx dipakai untuk "
        "selisih masukan.",
        "Ganti setiap kemunculan peubah pada aturan dengan masukan yang diberikan, beri tanda kurung "
        "bila masukannya berbentuk jumlah, lalu sederhanakan hasil akhirnya.",
        "Contoh: Untuk f(x) = 2x² − 3x + 1 diperoleh f(2) = 8 − 6 + 1 = 3 dan f(x + h) = 2(x + h)² − "
        "3(x + h) + 1 = 2x² + 4xh + 2h² − 3x − 3h + 1. Latihan: tentukan f(3) dan f(x + h) untuk f(x) "
        "= x² − 2x.",
        "Evaluasi pada lima jenis masukan termasuk bentuk x + h dan a + Δx, disertai penyederhanaan "
        "hasil yang benar langkah demi langkah. Masukan harus berada di dalam domain; bila tidak, "
        "nilai fungsi tidak terdefinisi sehingga pernyataan f(a) tidak bermakna.",
        "Bab 23 buku ini memakai selisih f(x + h) − f(x) sebagai pembilang hasil bagi beda hingga, "
        "dan notasi yang sama dipakai pada definisi turunan di Buku 04 Bab 1.",
        "Menghitung f(2) dengan mengganti hanya suku pertama; menulis f(x + h) = f(x) + f(h) untuk "
        "fungsi non-linear; mengira f adalah sebuah bilangan yang dikalikan dengan x.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 tabel "
        "tanda.",
    ),
    s(
        "Domain alami dari penyebut, akar, dan logaritma",
        "Pembaca dapat menentukan domain alami sebuah aturan dengan mengumpulkan seluruh syarat "
        "keabsahan yang muncul dari penyebut, akar genap, dan logaritma.",
        [
            "Syarat penyebut tidak nol",
            "Syarat isi akar genap tidak negatif",
            "Syarat numerus logaritma positif",
            "Penggabungan beberapa syarat lewat irisan",
            "Penulisan domain akhir sebagai gabungan beberapa ruas",
        ],
        "Domain alami adalah himpunan bilangan real terbesar yang membuat sebuah aturan terdefinisi "
        "tanpa perlu dinyatakan lebih dulu oleh soal. Setiap syarat dituliskan sebagai pertidaksamaan "
        "lalu diselesaikan; hasil akhirnya dinyatakan dengan notasi interval memakai ∪ atau sebagai ℝ "
        "tanpa titik tertentu.",
        "Daftarkan semua syarat, selesaikan masing-masing menjadi interval, lalu ambil irisannya; "
        "titik yang melanggar salah satu syarat dibuang dari domain akhir.",
        "Contoh: Fungsi f(x) = √(x − 1)/(x − 3) mensyaratkan x − 1 ≥ 0 sekaligus x ≠ 3 sehingga "
        "domainnya [1, 3) ∪ (3, ∞). Latihan: tentukan domain f(x) = √(x + 2)/(x − 1).",
        "Prosedur irisan syarat pada tiga contoh yang memuat dua syarat sekaligus, masing-masing "
        "ditutup pernyataan domain dalam notasi gabungan ruas. Bila soal menetapkan domain yang lebih "
        "kecil, domain soal yang dipakai; domain alami hanya berlaku ketika soal tidak memberi "
        "batasan tambahan.",
        "Bab 7 buku ini melatih penyelesaian syarat penyebut tidak nol, dan domain fungsi logaritma "
        "ditetapkan pada Bab 17 buku ini serta dipakai pada kekontinuan di Buku 03 Bab 13.",
        "Melupakan syarat penyebut ketika syarat akar sudah ditangani; menulis domain √(x − 1) "
        "sebagai x > 1 sehingga titik ujungnya hilang; menggabungkan syarat dengan gabungan alih-alih "
        "irisan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 tabel "
        "tanda.",
    ),
    s(
        "Menentukan range melalui pemetaan balik",
        "Pembaca dapat menentukan range sebuah fungsi dengan menyelesaikan y = f(x) terhadap x lalu "
        "membaca nilai y yang membuat penyelesaian itu mungkin dilakukan.",
        [
            "Metode pemetaan balik",
            "Range fungsi kuadrat lewat nilai puncak",
            "Range fungsi rasional sederhana",
            "Range fungsi akar",
            "Peran domain dalam membatasi range",
        ],
        "Range adalah himpunan seluruh nilai keluaran yang benar-benar dihasilkan fungsi pada "
        "domainnya. Pemetaan balik adalah penyelesaian persamaan y = f(x) terhadap peubah x. "
        "Persamaan y = f(x) ditukar menjadi x = g(y); syarat keberadaan x yang real menjadi penentu "
        "keanggotaan y pada range.",
        "Tulis y = f(x), selesaikan terhadap x, lalu tentukan syarat agar x real dan tetap berada "
        "dalam domain; himpunan y yang memenuhi syarat itulah range fungsinya.",
        "Contoh: Untuk f(x) = 1/(x − 2), persamaan y = 1/(x − 2) memberi x = 2 + 1/y yang terdefinisi "
        "untuk semua y ≠ 0 sehingga range-nya (−∞, 0) ∪ (0, ∞). Latihan: tentukan range f(x) = 3/(x + "
        "1) dengan pemetaan balik.",
        "Tiga contoh lengkap dengan alasan aljabar mengapa sebagian nilai y tidak tercapai, tanpa "
        "memakai turunan maupun pembacaan grafik. Metode ini paling efektif untuk fungsi yang "
        "persamaannya dapat diselesaikan secara aljabar; bila tidak terbalikkan secara eksplisit, "
        "pembacaan grafik pada Bab 20 yang dipakai.",
        "Bab 19 buku ini memakai range sebagai domain fungsi invers, dan penentuan range lewat grafik "
        "serta perilaku ujung kurva dikerjakan di Buku 06 Bab 5.",
        "Menyebut range sama dengan kodomain ℝ tanpa pemeriksaan; melupakan bahwa puncak parabola "
        "membatasi range; menyertakan nilai y yang membuat x keluar dari domain.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 tabel "
        "tanda.",
    ),
    s(
        "Kasus batas: menuliskan range sebagai ℝ tanpa pemeriksaan",
        "Pembaca dapat menunjukkan bahwa klaim range seluruh ℝ sering keliru pada fungsi kuadrat, "
        "rasional, dan akar, lalu memperbaikinya dengan argumen aljabar singkat.",
        [
            "Range f(x) = x² yang hanya [0, ∞)",
            "Range f(x) = 1/x yang mengecualikan nol",
            "Range f(x) = √x yang juga [0, ∞)",
            "Cara memeriksa klaim lewat persamaan y = f(x)",
        ],
        "Klaim range berlebih adalah pernyataan bahwa fungsi mencapai semua bilangan real padahal ada "
        "nilai yang tidak memiliki prapeta. Prapeta dari y adalah x yang memenuhi f(x) = y. f(x) = x² "
        "dengan range [0, ∞); nilai y = −1 sebagai contoh yang tidak memiliki prapeta real; penulisan "
        "R_f ⊂ ℝ sebagai pernyataan yang lebih tepat.",
        "Ambil satu kandidat y, selesaikan f(x) = y, lalu periksa apakah solusinya real dan berada "
        "dalam domain; bila tidak, y bukan anggota range fungsi itu.",
        "Contoh: Klaim range f(x) = x² + 3 adalah ℝ terbukti salah karena x² + 3 = 0 menuntut x² = −3 "
        "yang tidak bersolusi real, sehingga range sebenarnya [3, ∞). Latihan: periksa klaim bahwa "
        "range f(x) = x² − 5 adalah ℝ.",
        "Tiga sanggahan singkat yang masing-masing disertai satu nilai y terbukti tidak tercapai, "
        "ditutup prosedur periksa dua langkah. Sanggahan cukup dengan satu nilai y yang gagal; "
        "pembuktian range secara penuh memerlukan alasan yang berlaku untuk seluruh y di luar "
        "himpunan tersebut.",
        "Bab 14 buku ini memakai sifat genap untuk menjelaskan mengapa sebagian range tidak tercapai, "
        "dan pembacaan range langsung dari grafik dikerjakan di Buku 02 Bab 3.",
        "Menulis range ℝ untuk setiap fungsi yang domainnya ℝ; menyamakan range dengan domain pada "
        "fungsi genap; memeriksa klaim hanya pada nilai y yang mudah tercapai.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 tabel "
        "tanda.",
    ),
)

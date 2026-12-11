# -*- coding: utf-8 -*-
"""bab01_c14.py — Bab 14 Buku 01: Simetri fungsi: genap, ganjil, dan periodik."""

from _umum import bab, s

BAB = bab(
    "Simetri fungsi: genap, ganjil, dan periodik",
    "Sifat genap, ganjil, dan periodik diuji secara aljabar dengan membandingkan f(−x) terhadap "
    "f(x) dan −f(x), lalu konsekuensinya terhadap bentuk grafik dan efisiensi perhitungan nilai "
    "diturunkan, dan pembaca mampu menentukan periode fundamental fungsi trigonometri dasar dan "
    "menyimpulkan bentuk kurva dari simetri yang terbukti, dan integral dan pembuktian "
    "kemonotonan melalui turunan tidak dikerjakan, karena simetri di sini dipakai sebagai alat "
    "baca grafik dan bukan sebagai pengganti analisis kualitatif.",
    s(
        "Uji aljabar fungsi genap dan fungsi ganjil",
        "Pembaca dapat menguji kegenapan dan keganjilan sebuah fungsi dengan membandingkan f(−x) "
        "terhadap f(x) serta terhadap −f(x) pada seluruh domain.",
        [
            "Syarat genap f(−x) = f(x)",
            "Syarat ganjil f(−x) = −f(x)",
            "Fungsi yang tidak genap sekaligus tidak ganjil",
            "Pengujian pada polinomial berpangkat genap dan ganjil",
            "Pengujian pada fungsi rasional",
        ],
        "Fungsi genap memenuhi f(−x) = f(x) untuk setiap x di domain sehingga grafiknya simetris "
        "terhadap sumbu y. Fungsi ganjil memenuhi f(−x) = −f(x) sehingga grafiknya simetris terhadap "
        "titik asal. f(−x), f(x), dan −f(x) sebagai tiga bentuk yang dibandingkan; domain harus "
        "simetris terhadap nol agar pengujian ini bermakna.",
        "Substitusikan −x ke aturan fungsi, sederhanakan, lalu bandingkan hasilnya dengan f(x) dan "
        "dengan −f(x); bila keduanya tidak cocok, fungsi tidak genap dan tidak ganjil.",
        "Contoh: F(x) = x³ − x memenuhi f(−x) = −x³ + x = −(x³ − x) = −f(x) sehingga ganjil, "
        "sedangkan g(x) = x³ + x² tidak genap dan tidak ganjil karena suku berpangkat genap dan "
        "ganjil bercampur. Latihan: uji genap atau ganjil f(x) = x⁴ − 3x² dan g(x) = x³ + x.",
        "Pengujian pada lima fungsi berbeda dengan kesimpulan tiap kasus, termasuk penjelasan mengapa "
        "kedua sifat dapat gagal secara bersamaan. Domain harus simetris terhadap titik asal; bila "
        "domainnya [0, ∞) maka pengujian tidak dapat dilakukan karena f(−x) tidak terdefinisi.",
        "Bab 11 buku ini menetapkan notasi evaluasi yang dipakai pengujian tersebut, dan simetri "
        "grafik sebagai alat bantu melukis kurva dibahas di Buku 02 Bab 6.",
        "Menguji hanya pada satu nilai x lalu menyimpulkan sifat berlaku umum; menganggap f(x) = x² + "
        "x genap karena memuat pangkat genap; melupakan syarat domain yang simetris.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "penyebut nol dan domain.",
    ),
    s(
        "Periode dan periode fundamental",
        "Pembaca dapat menentukan periode sebuah fungsi periodik serta membedakan periode fundamental "
        "dari kelipatannya yang juga memenuhi definisi.",
        [
            "Definisi f(x + T) = f(x)",
            "Periode sin x dan cos x bernilai 2π",
            "Periode tan x bernilai π",
            "Pengaruh koefisien dalam pada periode",
            "Pencarian periode fundamental",
        ],
        "Fungsi periodik adalah fungsi yang nilainya berulang setelah selang tetap T. Periode "
        "fundamental adalah nilai T positif terkecil yang memenuhi pengulangan tersebut. f(x + T) = "
        "f(x) untuk setiap x di domain dengan T > 0; bentuk sin(bx) memiliki periode 2π/|b| dengan "
        "syarat b ≠ 0.",
        "Cari T terkecil dengan menyelesaikan f(x + T) = f(x) secara aljabar atau membaca pola "
        "pengulangan nilainya; untuk bentuk sin(bx), bagi periode dasar dengan |b|.",
        "Contoh: Fungsi f(x) = sin(3x) memiliki periode 2π/3 karena sin(3(x + 2π/3)) = sin(3x + 2π) = "
        "sin(3x), dan 2π/3 adalah nilai terkecil yang memenuhi kesamaan itu. Latihan: tentukan "
        "periode fundamental y = cos(4x).",
        "Pengujian definisi pada tiga fungsi trigonometri dan satu fungsi non-trigonometri, disertai "
        "perhitungan periode untuk bentuk sin(bx). Setiap kelipatan periode fundamental juga "
        "merupakan periode sehingga jawaban harus dinyatakan sebagai nilai terkecil kecuali soal "
        "meminta bentuk lain.",
        "Bab 15 buku ini menetapkan radian sebagai satuan yang membuat periode bernilai 2π, dan "
        "fungsi periodik sebagai model gejala berulang dipakai di Buku 40 Bab 6.",
        "Menyebut periode tan x sebagai 2π; mengalikan periode dengan b alih-alih membaginya; "
        "menganggap setiap fungsi genap pasti periodik.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "penyebut nol dan domain.",
    ),
    s(
        "Kaitan simetri dengan kemudahan melukis kurva",
        "Pembaca dapat memanfaatkan sifat genap dan ganjil untuk mengurangi separuh pekerjaan melukis "
        "grafik sekaligus memeriksa kebenaran hasil lukisannya.",
        [
            "Pelukisan separuh domain lalu pencerminan terhadap sumbu y untuk fungsi genap",
            "Pemutaran setengah putaran terhadap titik asal untuk fungsi ganjil",
            "Pemakaian simetri untuk memeriksa tabel nilai",
        ],
        "Pencerminan terhadap sumbu y memetakan titik (x, y) menjadi (−x, y). Pemutaran setengah "
        "putaran terhadap titik asal memetakan titik (x, y) menjadi (−x, −y). Titik (x, y) dengan "
        "bayangan (−x, y) untuk fungsi genap dan bayangan (−x, −y) untuk fungsi ganjil; tabel nilai "
        "cukup diisi untuk x ≥ 0.",
        "Isi tabel nilai pada x ≥ 0, gambar titik-titiknya, lalu cerminkan terhadap sumbu y bila "
        "fungsinya genap atau putar terhadap titik asal bila fungsinya ganjil.",
        "Contoh: Untuk f(x) = x² cukup dihitung f(0) = 0, f(1) = 1, dan f(2) = 4; pencerminan "
        "terhadap sumbu y langsung memberi f(−1) = 1 dan f(−2) = 4 tanpa perhitungan ulang. Latihan: "
        "jelaskan mengapa cukup melukis separuh kurva y = x⁶ − 1.",
        "Prosedur melukis dua fungsi dengan tabel nilai separuh domain, diikuti penjelasan cara "
        "memulihkan separuh lainnya melalui simetri yang sudah terbukti. Simetri hanya membantu "
        "ketika sifatnya sudah terbukti secara aljabar; dugaan berdasarkan gambar semata tidak cukup "
        "dan dapat menyesatkan pada skala sempit.",
        "Bab 20 buku ini memakai tabel nilai serupa untuk memperkirakan bentuk grafik, dan "
        "transformasi pencerminan sebagai operasi grafik dibahas di Buku 02 Bab 13.",
        "Mencerminankan grafik fungsi ganjil terhadap sumbu y; menghitung seluruh tabel nilai padahal "
        "simetri sudah terbukti; menyimpulkan simetri hanya dari dua titik yang dicoba.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "penyebut nol dan domain.",
    ),
    s(
        "Fungsi dengan dua sifat simetri sekaligus",
        "Pembaca dapat mengenali fungsi yang genap sekaligus periodik atau ganjil sekaligus periodik "
        "serta menyimpulkan konsekuensi gabungan kedua sifat tersebut.",
        [
            "Cos x yang genap dan berperiode 2π",
            "Sin x yang ganjil dan berperiode 2π",
            "Fungsi konstan sebagai kasus yang genap sekaligus ganjil",
            "Akibat gabungan sifat pada pengulangan nilai di empat kuadran",
        ],
        "Simetri ganda adalah keadaan ketika satu fungsi memenuhi syarat kegenapan atau keganjilan "
        "sekaligus syarat keperiodikan dengan periode tertentu. cos(−x) = cos x bersama cos(x + 2π) = "
        "cos x; sin(−x) = −sin x bersama sin(x + 2π) = sin x; fungsi konstan f(x) = c memenuhi kedua "
        "syarat paritas hanya bila c = 0.",
        "Uji kedua sifat secara terpisah lalu gabungkan kesimpulannya: bila genap dan periodik, "
        "grafik cukup dilukis pada setengah periode kemudian dicerminkan dan diulang.",
        "Contoh: Untuk f(x) = cos(2x) diperoleh f(−x) = cos(−2x) = cos(2x) sehingga genap, dan "
        "periodenya 2π/2 = π, jadi grafik cukup dilukis pada [0, π/2] lalu dicerminkan dan diulang. "
        "Latihan: tentukan apakah f(x) = x² cos(2x) genap, ganjil, atau tidak keduanya.",
        "Pengujian ganda pada empat fungsi disertai kesimpulan bentuk grafiknya, dengan fungsi nol "
        "dibahas sebagai kasus khusus yang memenuhi kedua syarat paritas. Fungsi nol adalah "
        "satu-satunya fungsi yang genap sekaligus ganjil; di luar itu kedua sifat paritas saling "
        "meniadakan sehingga tidak perlu diuji keduanya bila salah satu sudah gagal.",
        "Bab 16 buku ini memakai sifat paritas untuk menyederhanakan identitas trigonometri, sifat "
        "periodik menyederhanakan perhitungan integral pada satu periode di Buku 10 Bab 8, dan deret "
        "fungsi periodik dibahas di Buku 34.",
        "Menganggap fungsi genap tidak mungkin periodik; menyebut fungsi konstan sebagai fungsi "
        "ganjil; melukis satu periode penuh padahal simetri memotong pekerjaan menjadi separuh.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "penyebut nol dan domain.",
    ),
    s(
        "Kasus batas: mengira −f(x) sama dengan f(−x)",
        "Pembaca dapat membedakan −f(x) sebagai pencerminan terhadap sumbu x dari f(−x) sebagai "
        "pencerminan terhadap sumbu y serta menghindari galat pada uji keganjilan.",
        [
            "Makna grafik −f(x) dan f(−x)",
            "Contoh fungsi yang memenuhi salah satu tetapi tidak keduanya",
            "Akibat galat pada kesimpulan keganjilan",
            "Verifikasi memakai satu titik",
        ],
        "Bentuk −f(x) mengubah tanda seluruh nilai fungsi sehingga grafiknya tercermin terhadap sumbu "
        "x. Bentuk f(−x) mengubah tanda masukan sehingga grafiknya tercermin terhadap sumbu y. f(−x) "
        "≠ −f(x) secara umum; kesamaan keduanya hanya terjadi pada fungsi ganjil; titik (2, 3) "
        "menjadi (2, −3) pada −f dan menjadi (−2, 3) pada f(−x).",
        "Hitung kedua bentuk secara terpisah untuk satu fungsi, bandingkan hasilnya, lalu simpulkan "
        "apakah fungsi itu ganjil, genap, atau keduanya tidak.",
        "Contoh: Untuk f(x) = x² + x diperoleh f(−x) = x² − x sedangkan −f(x) = −x² − x; kedua hasil "
        "berbeda satu sama lain dan berbeda dari f(x), sehingga fungsi ini tidak genap dan tidak "
        "ganjil. Latihan: bandingkan f(−x) dan −f(x) untuk f(x) = x² + x.",
        "Perbandingan dua bentuk pada tiga fungsi konkret disertai kesimpulan grafik masing-masing, "
        "ditutup prosedur periksa dua langkah. Pemeriksaan satu titik hanya sanggup menyangkal "
        "kesamaan; untuk memastikan keganjilan, kesamaan f(−x) = −f(x) harus ditunjukkan berlaku "
        "untuk setiap x di domain.",
        "Bab 20 buku ini memakai hasil pencerminan untuk memperkirakan bentuk grafik, dan penelusuran "
        "efek transformasi secara sistematis dibahas di Buku 02 Bab 13.",
        "Menulis −f(x) = f(−x) untuk setiap fungsi; menguji keganjilan dengan membandingkan f(−x) "
        "terhadap f(x); menyimpulkan fungsi ganjil hanya karena grafiknya melalui titik asal.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.5 "
        "penyebut nol dan domain.",
    ),
)

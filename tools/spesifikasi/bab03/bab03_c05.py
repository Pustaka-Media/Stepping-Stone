# -*- coding: utf-8 -*-
"""bab03_c05.py — Bab 5 Buku 03: Bentuk tak tentu 0/0 dan pembatalan faktor sekutu."""

from _umum import bab, s

BAB = bab(
    "Bentuk tak tentu 0/0 dan pembatalan faktor sekutu",
    "Limit pada pecahan yang pembilang dan penyebutnya sama-sama lenyap di titik tujuan dihitung "
    "lewat pembatalan faktor sekutu, rasionalisasi konjugat, dan identitas jumlah pangkat, dan "
    "pembaca dapat memilih teknik penyederhanaan yang tepat untuk bentuk 0/0 yang memuat akar "
    "atau fungsi trigonometri, serta menuliskan syarat domain pada setiap hasil pembatalan, dan "
    "aturan turunan tidak dipakai sebagai alat hitung di bab ini. Aturan turunan sebagai alat "
    "hitung tuntas di: Buku 04; aljabar pembatalan faktor serta pola selisih dan jumlah pangkat "
    "tuntas di Buku 01 Bab 7 dan Buku 01 Bab 6.",
    s(
        "Pembatalan faktor sekutu dan syarat yang wajib menyertainya",
        "Menghitung limit bentuk 0/0 dengan membatalkan faktor sekutu sambil menegaskan bahwa fungsi "
        "hasil pembatalan tidak identik dengan fungsi asalnya",
        [
            "Faktorisasi pembilang dan penyebut",
            "Pembatalan faktor bersama beserta syaratnya",
            "Penulisan domain fungsi hasil penyederhanaan",
        ],
        "Bentuk tak tentu 0/0 adalah keadaan ketika pembilang dan penyebut sama-sama menuju nol "
        "sehingga nilai limitnya belum dapat dibaca langsung dari bentuknya. f(x) = (x² − 4)/(x − 2) "
        "dengan x ≠ 2; g(x) = (x² − x − 6)/(x − 3) dengan x ≠ 3; bentuk sederhananya dituliskan "
        "setelah pembatalan faktor.",
        "Pertama faktorkan pembilang menjadi (x − 2)(x + 2), lalu batalkan faktor (x − 2) dengan "
        "syarat x ≠ 2 sehingga f(x) = x + 2, kemudian substitusikan x = 2 yang memberi 4, selanjutnya "
        "ulangi pada g dengan faktorisasi (x − 3)(x + 2) sehingga g(x) = x + 2 untuk x ≠ 3 dengan "
        "g(2,9) = 4,9 lalu g(3,1) = 5,1 yang menuju 5",
        "Contoh: Contoh pertama memakai f(x) = (x² − 4)/(x − 2) yang berlaku untuk x ≠ 2 dengan "
        "f(1,999) = 3,999 dan f(2,001) = 4,001; contoh kedua memakai g(x) = (x² − x − 6)/(x − 3) yang "
        "berlaku untuk x ≠ 3 dengan g(2,9) = 4,9 dan g(3,1) = 5,1. Latihan: tentukan lim x→3 (x² − "
        "9)/(x − 3).",
        "Dua bentuk pecahan dikerjakan sampai nilainya diperoleh, sedangkan aturan hasil bagi limit "
        "yang membenarkan langkah pembatalan tidak diturunkan di subbab ini. Pembilang dan penyebut "
        "berupa polinomial yang terfaktorkan atas bilangan real, sedangkan koordinat lubang sebagai "
        "objek geometris tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada fungsi rasional.",
        "Bab 1 buku ini memperkenalkan kasus fungsi tanpa nilai di titik, sedangkan pembatalan faktor "
        "sekutu pada sebuah pecahan aljabar dikerjakan di Buku 01 Bab 7",
        "Menuliskan f(2) = 4 setelah pembatalan padahal fungsi asalnya tidak terdefinisi di titik "
        "itu; membatalkan suku dan bukan faktor sehingga hasilnya salah; melupakan syarat domain "
        "setiap kali sebuah faktor dibatalkan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 "
        "bentuk tak tentu.",
    ),
    s(
        "Rasionalisasi konjugat pada selisih akar kuadrat",
        "Menghilangkan bentuk tak tentu yang memuat selisih akar kuadrat dengan mengalikan konjugat, "
        "sehingga pembilangnya menjadi polinomial yang dapat difaktorkan",
        [
            "Perkalian konjugat pada pembilang atau penyebut",
            "Penyederhanaan selisih kuadrat",
            "Pembatalan faktor yang muncul setelah rasionalisasi",
        ],
        "Konjugat kuadrat dari a − b adalah a + b, dan perkalian keduanya menghasilkan selisih "
        "kuadrat a² − b² yang menghilangkan tanda akarnya. (√x − 2)/(x − 4) dikalikan (√x + 2)/(√x + "
        "2); bentuk (√(1 + x) − 1)/x dikalikan (√(1 + x) + 1)/(√(1 + x) + 1).",
        "Pertama kalikan (√x − 2)/(x − 4) dengan (√x + 2)/(√x + 2), lalu sederhanakan pembilangnya "
        "menjadi x − 4, kemudian batalkan faktor (x − 4) dengan syarat x ≠ 4 sehingga bentuknya "
        "menjadi 1/(√x + 2), selanjutnya substitusikan x = 4 yang memberi 1/4 = 0,25 dan uji dengan x "
        "= 4,01 yang memberi 0,249844",
        "Contoh: Contoh pertama memakai (√x − 2)/(x − 4) yang berlaku untuk x ≥ 0 dan x ≠ 4 dengan x "
        "= 4,01 memberi 0,249844 dan x = 3,99 memberi 0,250156; contoh kedua memakai (√(1 + x) − 1)/x "
        "yang berlaku untuk x > −1 dan x ≠ 0 dengan x = 0,01 memberi 0,498756 dan x = 0,001 memberi "
        "0,499875. Latihan: tentukan lim x→2 (x³ − 8)/(x − 2).",
        "Dua bentuk akar dikerjakan penuh sampai nilainya, sedangkan konjugat untuk akar pangkat tiga "
        "ditangani pada subbab berikutnya dalam bab ini. Basis akar diharuskan nonnegatif sehingga x "
        "≥ 0, sedangkan cara menyederhanakan akar beserta syarat basisnya tidak dibahas di sini "
        "karena tuntas di: Buku 01 Bab 4 pada menyederhanakan akar dan syarat basis nonnegatif.",
        "Subbab A di bab ini melatih pembatalan faktor sekutunya, sedangkan pola sekawan kuadrat "
        "untuk merasionalkan penyebut dijelaskan di Buku 01 Bab 4",
        "Mengalikan konjugat pada pembilang saja sehingga nilai pecahannya berubah; menuliskan √x − 2 "
        "sebagai konjugat dari √x − 2 sehingga perkaliannya tidak menghasilkan selisih kuadrat; "
        "membagi dengan x − 4 tanpa syarat x ≠ 4 setelah pembatalan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 "
        "bentuk tak tentu.",
    ),
    s(
        "Faktor sekawan pangkat tiga dan identitas jumlah pangkat",
        "Memperluas teknik rasionalisasi ke selisih akar pangkat tiga memakai identitas jumlah "
        "pangkat, sehingga bentuk 0/0 yang memuat akar kubik tetap dapat dihitung",
        [
            "Identitas selisih pangkat tiga beserta faktor pengalinya",
            "Penerapannya pada selisih akar pangkat tiga",
            "Perhitungan nilai limit setelah pembatalan",
        ],
        "Faktor pengali akar pangkat tiga dari a − b adalah a² + ab + b², sehingga (a − b)(a² + ab + "
        "b²) = a³ − b³ dan tanda akarnya hilang. (∛x − 2)/(x − 8) dengan ∛x dibaca akar pangkat tiga "
        "dari x; faktor pengalinya ditulis ∛x² + 2∛x + 4.",
        "Pertama kalikan (∛x − 2)/(x − 8) dengan (∛x² + 2∛x + 4)/(∛x² + 2∛x + 4), lalu ubah "
        "pembilangnya menjadi x − 8, kemudian batalkan dengan syarat x ≠ 8 sehingga bentuknya menjadi "
        "1/(∛x² + 2∛x + 4), selanjutnya substitusikan x = 8 yang memberi 1/12 = 0,083333 dan uji "
        "dengan x = 8,01 yang memberi 0,083299",
        "Contoh: Contoh pertama memakai (∛x − 2)/(x − 8) yang berlaku untuk x ≠ 8 dengan x = 8,01 "
        "memberi 0,083299 dan x = 7,99 memberi 0,083368; contoh kedua memakai rumus 1/(3∛a²) dengan a "
        "= 8 yang berlaku untuk setiap a ≠ 0 sehingga hasilnya 1/12 = 0,083333. Latihan: tentukan lim "
        "x→1 (√x − 1)/(x − 1) dengan mengalikan sekawan.",
        "Satu bentuk akar kubik dikerjakan penuh dengan verifikasi numerik, sedangkan faktorisasi "
        "selisih dan jumlah pangkat yang lebih tinggi tidak diulang di subbab ini. Akar pangkat tiga "
        "terdefinisi untuk semua bilangan real sehingga tidak ada pembatasan tanda, sedangkan pola "
        "selisih dan jumlah pangkat tinggi tidak dibahas di sini karena tuntas di: Buku 01 Bab 6 pada "
        "pola selisih dan jumlah pangkat tinggi.",
        "Subbab B di bab ini menangani akar pangkat dua, sedangkan sekawan akar pangkat tiga dan pola "
        "jumlah pangkat dijelaskan di Buku 01 Bab 4",
        "Memakai konjugat kuadrat ∛x + 2 untuk selisih akar pangkat tiga sehingga akarnya tidak "
        "hilang; melupakan suku tengah 2∛x pada faktor pengali; membatalkan x − 8 tanpa menuliskan "
        "syarat x ≠ 8",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 "
        "bentuk tak tentu.",
    ),
    s(
        "Bentuk 0/0 trigonometri tanpa aturan turunan",
        "Mengenali bentuk 0/0 yang memuat fungsi trigonometri lalu mengubahnya menjadi kombinasi dua "
        "limit baku, sehingga nilainya dapat dihitung tanpa aturan turunan",
        [
            "Pengenalan bentuk 0/0 trigonometri",
            "Penyesuaian koefisien argumen",
            "Pemakaian identitas sudut rangkap untuk menurunkan pangkatnya",
        ],
        "Limit baku trigonometri adalah lim x → 0 sin x / x = 1 dan lim x → 0 (1 − cos x)/x² = 1/2, "
        "dan keduanya menjadi sasaran bentuk setelah manipulasi aljabar. sin 3x / x ditulis ulang "
        "sebagai 3 · sin 3x / 3x; bentuk (1 − cos x)/x² ditulis ulang memakai identitas 1 − cos x = 2 "
        "sin²(x/2).",
        "Pertama tulis sin 3x / x = 3 · sin 3x / 3x, lalu substitusikan u = 3x sehingga bentuknya "
        "menjadi 3 · sin u / u, kemudian terapkan limit baku sehingga hasilnya 3 = 3 · 1, selanjutnya "
        "untuk (1 − cos x)/x² uraikan menjadi 2 sin²(x/2)/x² = 1/2 · (sin(x/2)/(x/2))² dan simpulkan "
        "hasilnya 1/2",
        "Contoh: Contoh pertama memakai sin 3x / x yang berlaku untuk x ≠ 0 dalam radian dengan x = "
        "0,01 memberi 2,999550 dan x = 0,001 memberi 2,999996; contoh kedua memakai (1 − cos x)/x² "
        "yang berlaku untuk x ≠ 0 dalam radian dengan x = 0,01 memberi 0,49999583 dan x = 0,001 "
        "memberi 0,49999996. Latihan: tentukan lim h→0 ((2 + h)³ − 8)/h.",
        "Tiga bentuk dikerjakan sampai nilainya, sedangkan alasan geometris mengapa kedua limit baku "
        "itu benar tidak diturunkan di subbab ini. Seluruh argumen diukur dalam radian dan x menuju "
        "nol, sedangkan nilai baku kedua limit itu dinyatakan di sini dan penurunan geometrisnya "
        "tidak dibahas di sini karena tuntas di: bab teorema apit dan batas geometris serta bab limit "
        "trigonometri khusus yang didefinisikan pada Bab 6 sampai Bab 7 buku ini.",
        "Pembatalan faktor sekutu yang dilatih subbab sebelumnya memakai bentuk penurunan pangkat "
        "untuk kuadrat sinus yang dijelaskan di Buku 01 Bab 16, dan bentuk baku yang dipakainya "
        "didefinisikan pada Bab 7 buku ini",
        "Menerapkan limit baku sin u / u = 1 tanpa menyesuaikan koefisien argumennya; mengganti "
        "ukuran sudut ke derajat sehingga nilai tabelnya menyimpang dari 1; menguraikan 1 − cos x "
        "menjadi (1 − cos x)(1 + cos x) lalu lupa membagi dengan x² secara benar",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 "
        "bentuk tak tentu.",
    ),
    s(
        "Kasus batas: pembatalan faktor yang menyingkirkan dua titik",
        "Menunjukkan bahwa sebuah pecahan dapat kehilangan lebih dari satu titik domain ketika faktor "
        "sekutu dibatalkan, sehingga syarat domain harus diperiksa titik demi titik",
        [
            "Pecahan dengan dua titik terhapus",
            "Pembatalan satu faktor sekutu",
            "Perbandingan domain fungsi asal dengan domain bentuk sederhananya",
        ],
        "Titik terhapus adalah titik yang membuat penyebut bernilai nol tetapi faktornya habis "
        "dibatalkan dari pembilang dan penyebut, sehingga fungsi asal tidak terdefinisi di sana "
        "sedangkan bentuk sederhananya terdefinisi, dan pembatalan hanya sah pada titik yang "
        "faktornya benar-benar hilang. p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) dengan penyebut (x "
        "− 1)(x + 1)(x − 3); bentuk sederhananya q(x) = (x + 2)/(x − 3) dengan x ≠ 3.",
        "Pertama faktorkan penyebut menjadi (x − 1)(x + 1)(x − 3), lalu batalkan faktor (x² − 1) "
        "dengan syarat x ≠ 1 dan x ≠ −1 sehingga p(x) = (x + 2)/(x − 3), kemudian bandingkan "
        "domainnya yaitu p menolak x = −1, x = 1, dan x = 3 sedangkan q hanya menolak x = 3, "
        "selanjutnya substitusikan x = 1 pada q yang memberi 3/(−2) = −1,5 dan x = −1 yang memberi "
        "1/(−4) = −0,25, dan uji dengan x = 1,01 yang memberi −1,512563 lalu x = −1,01 yang memberi "
        "−0,246883",
        "Contoh: Contoh pertama memakai p(x) = ((x² − 1)(x + 2))/((x² − 1)(x − 3)) yang berlaku untuk "
        "x ≠ −1, x ≠ 1, dan x ≠ 3 dengan x = 1,01 memberi −1,512563 dan x = 0,99 memberi −1,487562; "
        "contoh kedua memakai q(x) = (x + 2)/(x − 3) yang berlaku untuk x ≠ 3 dengan x = −1,01 "
        "memberi −0,246883 dan x = −0,99 memberi −0,253133 sehingga kedua titik terhapus itu terisi "
        "nilai. Latihan: tentukan lim x→0 (√(x + 4) − 2)/x dan jelaskan bentuk tak tentu yang muncul "
        "sebelum disederhanakan.",
        "Domain kedua bentuk dibandingkan secara eksplisit pada dua titik, sedangkan penulisan domain "
        "hasil penyederhanaan untuk kasus umum tidak diulang di subbab ini. Kedua polinomial "
        "terfaktorkan penuh atas bilangan real, sedangkan perbedaan lubang dari penyebut nol tanpa "
        "faktor sekutu tidak dibahas di sini karena tuntas di: Buku 01 Bab 21 pada beda lubang dan "
        "penyebut nol tanpa faktor sekutu.",
        "Subbab A di bab ini menangani satu titik terhapus, sedangkan keharusan menuliskan syarat "
        "domain saat menyederhanakan dijelaskan di Buku 01 Bab 7",
        "Menyatakan domain q sebagai domain p padahal p menolak dua titik tambahan; menghitung p(1) = "
        "−1,5 tanpa menyadari bahwa p tidak terdefinisi di titik itu; membatalkan faktor yang "
        "sebenarnya tidak sekutu karena tanda atau pangkatnya berbeda",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 "
        "bentuk tak tentu.",
    ),
)

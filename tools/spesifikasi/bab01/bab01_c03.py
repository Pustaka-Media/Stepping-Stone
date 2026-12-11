# -*- coding: utf-8 -*-
"""bab01_c03.py — Bab 3 Buku 01: Analisis tanda himpunan penyelesaian."""

from _umum import bab, s

BAB = bab(
    "Analisis tanda himpunan penyelesaian",
    "Titik berat bab ini adalah pembuat nol pembilang dan penyebut sebagai titik partisi yang "
    "membelah garis bilangan, lalu tabel tanda sebagai cara menetapkan himpunan penyelesaian "
    "secara sistematis, dan pembaca mampu menyelesaikan pertidaksamaan kuadrat dan rasional lewat "
    "titik partisi, interval uji, dan pemilihan tanda, serta menuliskan hasilnya dalam notasi "
    "interval, dan asimtot tidak dibahas, dan pembuat nol penyebut hanya menandai batas interval "
    "yang dikecualikan dari solusi. Tanpa asimtot; pembuat nol penyebut hanya menandai interval "
    "yang dikecualikan. lubang fungsi rasional milik Bab 21; asimtot formal milik Buku 06 Bab 6 "
    "sampai Bab 8.",
    s(
        "Pembuat nol dan titik partisi garis bilangan",
        "Pembaca dapat menentukan seluruh titik partisi sebuah pertidaksamaan dan menjelaskan mengapa "
        "titik-titik itu membagi garis menjadi interval bertanda tetap.",
        [
            "Pembuat nol pembilang",
            "Pembuat nol penyebut sebagai titik tak terdefinisi",
            "Penstandaran bentuk dengan nol di satu ruas",
            "Alasan tanda tidak berubah di dalam satu interval",
        ],
        "Pembuat nol adalah nilai x yang membuat sebuah faktor bernilai nol. Titik partisi adalah "
        "pembuat nol pembilang maupun penyebut yang dipakai memotong garis bilangan menjadi interval "
        "uji. P(x) untuk pembilang dan Q(x) untuk penyebut; titik partisi terurut x₁ < x₂ < x₃; "
        "interval uji terletak di antara dua titik partisi yang bersebelahan.",
        "Pindahkan semua suku ke satu ruas sehingga berbentuk P(x)/Q(x) ≥ 0, faktorkan kedua "
        "polinomial, lalu kumpulkan x yang membuat P(x) = 0 atau Q(x) = 0 sebagai titik partisi.",
        "Contoh: Pada (x − 1)(x + 2)/(x − 3) > 0 titik partisinya adalah −2, 1, dan 3 sehingga garis "
        "bilangan terbagi menjadi (−∞, −2), (−2, 1), (1, 3), dan (3, ∞). Latihan: tentukan titik "
        "partisi (x + 3)(x − 1)/(x − 2) > 0.",
        "Prosedur menstandarkan bentuk, memfaktorkan, lalu mendaftar titik partisi secara terurut; "
        "tanpa pembahasan asimtot maupun limit satu sisi. Ekspresi harus rasional dan terfaktor "
        "penuh; bentuk yang memuat akar atau nilai mutlak perlu ditata lebih dulu dengan teknik Bab 4 "
        "dan Bab 2 sebelum dipartisi.",
        "Bab 2 buku ini menyediakan aturan tanda yang dipakai menilai setiap interval uji, dan teknik "
        "partisi yang sama menjadi dasar penentuan interval kenaikan fungsi di Buku 06 Bab 3.",
        "Melupakan pembuat nol penyebut sebagai titik partisi; mempartisi sebelum ekspresi "
        "dipindahkan ke satu ruas; membagi kedua ruas dengan ekspresi yang memuat x.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "notasi interval.",
    ),
    s(
        "Tabel tanda pada interval uji",
        "Pembaca dapat menyusun tabel tanda per faktor, menggabungkannya menjadi tanda hasil bagi, "
        "dan membaca himpunan penyelesaian sesuai relasi yang diminta soal.",
        [
            "Pemilihan satu nilai uji per interval",
            "Penentuan tanda tiap faktor",
            "Aturan tanda hasil kali dan hasil bagi",
            "Perlakuan ujung interval yang termasuk atau tidak termasuk",
        ],
        "Tabel tanda adalah susunan baris faktor dan kolom interval yang memuat tanda positif atau "
        "negatif. Nilai uji adalah bilangan dalam interval yang mewakili tanda seluruh interval itu. "
        "Tanda + dan − untuk setiap faktor; ruas interval di antara titik partisi; ∪ untuk "
        "menggabungkan ruas solusi; kurung lengkung pada ujung yang tidak ikut.",
        "Kalikan tanda per interval: jumlah faktor bertanda negatif yang ganjil memberi hasil negatif "
        "dan yang genap memberi hasil positif; pada hasil bagi, tanda penyebut membalik tanda "
        "pembilang.",
        "Contoh: Untuk (x − 1)(x + 2)/(x − 3) > 0 dengan nilai uji x = −3, 0, 2, dan 4 diperoleh "
        "tanda −, +, −, dan + sehingga solusinya adalah (−2, 1) ∪ (3, ∞). Latihan: susun tabel tanda "
        "(x + 3)(x − 1)/(x − 2) dengan nilai uji −4, 0, 1,5, dan 3.",
        "Penyusunan tabel tanda penuh untuk tiga faktor yang ditutup keputusan akhir dan penulisan "
        "solusi sebagai gabungan interval. Setiap faktor dianggap tidak berubah tanda di dalam satu "
        "interval uji; faktor yang selalu positif seperti x² + 1 boleh dikeluarkan dari perhitungan "
        "tanda.",
        "Bab 1 buku ini menyediakan notasi interval untuk menuliskan hasil dan Bab 20 memakai "
        "pembacaan tanda yang sama saat memperkirakan bentuk grafik, sedangkan analisis tanda untuk "
        "interval kenaikan dibahas di Buku 06 Bab 3.",
        "Menilai tanda pada satu interval lalu menyamakannya untuk semua interval; memasukkan titik "
        "partisi penyebut ke dalam solusi; salah menghitung banyaknya faktor negatif.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "notasi interval.",
    ),
    s(
        "Kasus kuadrat dan pola selisih kuadrat",
        "Pembaca dapat menyelesaikan pertidaksamaan kuadrat dengan memfaktorkan selisih kuadrat atau "
        "kuadrat sempurna serta menafsirkan kasus diskriminan negatif.",
        [
            "Bentuk (x − p)(x − q) > 0",
            "Pola selisih kuadrat x² − a² = (x − a)(x + a)",
            "Kuadrat sempurna (x − a)² ≥ 0",
            "Kuadrat berdiskriminan negatif yang bertanda tetap",
        ],
        "Diskriminan D = b² − 4ac menentukan banyaknya akar real sebuah kuadrat. Kuadrat sempurna "
        "adalah bentuk (x − a)² yang tidak pernah bernilai negatif untuk x real. ax² + bx + c dengan "
        "a ≠ 0; D = b² − 4ac; akar-akar ditulis x₁ dan x₂; tanda a menentukan arah perubahan tanda di "
        "sekitar akar.",
        "Bila D > 0 dan a > 0 maka ax² + bx + c > 0 di luar selang antara x₁ dan x₂; bila D < 0 dan a "
        "> 0 ekspresi positif untuk semua x; bila D = 0 ekspresi nol tepat di x = −b/(2a).",
        "Contoh: X² − 9 ≤ 0 menjadi (x − 3)(x + 3) ≤ 0 dengan titik partisi −3 dan 3; nilai uji x = 0 "
        "memberi −9 ≤ 0 yang benar sehingga solusinya [−3, 3]. Latihan: selesaikan x² − 16 ≥ 0 dengan "
        "pola selisih kuadrat.",
        "Empat pola kuadrat diselesaikan penuh dengan tabel tanda ringkas dan solusi akhir dalam "
        "notasi interval. Analisis memakai tanda faktor, bukan gambar parabola; bila a negatif "
        "seluruh tanda berbalik sehingga kedua ruas boleh dikali −1 dengan relasi yang dibalik.",
        "Bab 5 buku ini menyediakan teorema faktor untuk kuadrat yang akarnya tidak langsung "
        "terlihat, dan penyelesaian pertidaksamaan kuadrat dalam konteks grafik dibahas di Buku 06 "
        "Bab 4.",
        "Menulis solusi x² − 9 ≤ 0 sebagai x ≤ 3; menganggap D < 0 berarti tidak ada solusi padahal "
        "seluruh ℝ memenuhi bila a > 0; melupakan kasus kesamaan pada kuadrat sempurna.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "notasi interval.",
    ),
    s(
        "Penyebut bernilai nol dan pengecualiannya dari solusi",
        "Pembaca dapat membedakan pembuat nol pembilang yang boleh masuk solusi dari pembuat nol "
        "penyebut yang wajib dikecualikan tanpa pengecualian apa pun.",
        [
            "Titik tak terdefinisi pada pecahan rasional",
            "Perlakuan relasi ≤ dan ≥ pada titik pembuat nol pembilang",
            "Penulisan kurung lengkung pada titik yang dibuang",
            "Verifikasi domain",
        ],
        "Titik tak terdefinisi adalah nilai x yang membuat penyebut bernilai nol sehingga ekspresi "
        "tidak bermakna. Pengecualian berarti titik itu tidak pernah menjadi anggota himpunan solusi. "
        "Q(x) = 0 sebagai syarat pengecualian; pernyataan x ≠ c ditulis terpisah dari interval; "
        "kurung lengkung pada ujung ruas yang tidak termasuk.",
        "Selesaikan P(x)/Q(x) ≥ 0 dengan tabel tanda, masukkan x yang membuat P(x) = 0 sebagai "
        "anggota solusi, lalu buang setiap x yang membuat Q(x) = 0 walau tandanya tampak memenuhi.",
        "Contoh: Pada (x − 2)/(x + 4) ≥ 0 titik partisi −4 dan 2 memberi solusi (−∞, −4) ∪ [2, ∞); x "
        "= 2 ikut karena pembilang nol, sedangkan x = −4 tetap dibuang. Latihan: selesaikan (x − "
        "1)/(x + 2) < 0 dan sebutkan titik yang dikecualikan.",
        "Aturan pengecualian disertai tiga contoh dengan relasi berbeda; tanpa limit satu sisi dan "
        "tanpa klasifikasi diskontinuitas yang menjadi wewenang Buku 03. Penyebut dianggap polinomial "
        "yang dapat difaktorkan; bila penyebut selalu positif seperti x² + 1, tidak ada titik yang "
        "perlu dikecualikan dari solusi.",
        "Bab 7 buku ini membahas domain pecahan rasional secara penuh dan Bab 21 membedakan titik ini "
        "dari lubang terhapuskan, sedangkan klasifikasi titik tak terdefinisi menjadi diskontinuitas "
        "ada di Buku 03 Bab 9.",
        "Memasukkan pembuat nol penyebut ke solusi karena tanda di sekitarnya positif; menulis ujung "
        "tertutup pada titik tak terdefinisi; mengali kedua ruas dengan penyebut tanpa memeriksa "
        "tandanya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "notasi interval.",
    ),
    s(
        "Kasus batas: faktor kuadrat tanpa akar real yang sering dilewatkan",
        "Pembaca mengenali faktor kuadrat yang tidak memiliki akar real dan memahami bahwa faktor "
        "semacam itu bertanda tetap sehingga memengaruhi analisis tanda.",
        [
            "Faktor x² + 1 dan x² + 2x + 5 dengan diskriminan negatif",
            "Alasan faktor semacam itu selalu positif",
            "Akibatnya pada banyaknya titik partisi",
            "Kasus koefisien utama negatif",
        ],
        "Faktor kuadrat tak tereduksi adalah polinomial berderajat dua dengan diskriminan negatif "
        "yang tidak dapat difaktorkan lagi atas bilangan real. x² + 2x + 5 = (x + 1)² + 4 > 0 untuk "
        "setiap x ∈ ℝ; tanda D = b² − 4ac < 0 sebagai penanda faktor tak tereduksi.",
        "Lengkapkan kuadratnya: x² + 2x + 5 = (x + 1)² + 4, dan karena (x + 1)² ≥ 0 maka seluruh "
        "ekspresi bernilai ≥ 4 > 0 sehingga tandanya selalu positif.",
        "Contoh: Pada (x − 1)(x² + 4) > 0 faktor x² + 4 selalu positif sehingga tanda hanya "
        "ditentukan oleh x − 1 dan solusinya (1, ∞), bukan gabungan dua ruas. Latihan: selesaikan x² "
        "+ 9 > 0 lalu jelaskan mengapa semua bilangan real menjadi penyelesaian.",
        "Verifikasi tanda melalui melengkapkan kuadrat dan satu contoh penuh yang menunjukkan solusi "
        "tidak berubah meski faktor itu tidak dipartisi. Kesimpulan tanda tetap hanya sah bila "
        "koefisien x² positif; bila negatif, faktor selalu bernilai negatif dan membalik tanda hasil "
        "kali secara menyeluruh.",
        "Bab 6 buku ini membahas faktor kuadrat tak tereduksi saat memfaktorkan polinomial berderajat "
        "tinggi, dan faktor semacam ini muncul kembali sebagai penyebut pada penguraian pecahan "
        "parsial di Buku 11 Bab 6.",
        "Mencari akar x² + 4 = 0 lalu menyimpulkan pertidaksamaan tidak bersolusi sama sekali; "
        "menghapus faktor tanpa akar real tanpa memeriksa koefisien utamanya.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "notasi interval.",
    ),
)

# -*- coding: utf-8 -*-
"""bab01_c21.py — Bab 21 Buku 01: Fungsi rasional: faktor sekutu dan titik lubang terhapuskan."""

from _umum import bab, s

BAB = bab(
    "Fungsi rasional: faktor sekutu dan titik lubang terhapuskan",
    "Pembatalan faktor sekutu pada fungsi rasional diperlakukan sebagai sumber diskontinuitas "
    "terhapuskan, dan koordinat titik lubang yang dihasilkannya ditentukan secara aljabar, dan "
    "pembaca dapat menemukan lokasi lubang, menghitung koordinatnya, membedakan lubang dari titik "
    "tempat penyebut nol tanpa faktor sekutu, serta menuliskan domain fungsi hasil "
    "penyederhanaan, dan asimtot datar, tegak, dan miring tidak dibahas sama sekali, dan nilai di "
    "lubang diperoleh lewat penyederhanaan aljabar, bukan lewat notasi limit formal.",
    s(
        "Faktor sekutu sebagai pembentuk titik lubang",
        "Pembaca dapat mengenali faktor sekutu pada pembilang dan penyebut fungsi rasional serta "
        "menjelaskan mengapa faktor itu menghasilkan satu titik yang hilang dari grafik.",
        [
            "Ciri faktor sekutu pada bentuk terfaktor",
            "Perbedaannya dari faktor yang hanya ada di penyebut",
            "Akibat pembatalan terhadap grafik",
            "Banyaknya lubang yang mungkin muncul pada satu fungsi",
        ],
        "Faktor sekutu adalah faktor yang muncul pada pembilang sekaligus penyebut sebuah fungsi "
        "rasional. Titik lubang adalah titik yang koordinatnya terhitung dari bentuk sederhana tetapi "
        "tidak termasuk grafik fungsi asal. f(x) = (x − c)P(x)/((x − c)Q(x)) dengan syarat x ≠ c; "
        "lubang ditulis sebagai pasangan koordinat (c, P(c)/Q(c)) dengan penanda titik kosong.",
        "Faktorkan pembilang dan penyebut, cari faktor yang sama, lalu catat nilai x yang membuatnya "
        "nol sebagai calon absis lubang sebelum faktor itu dibatalkan.",
        "Contoh: Fungsi f(x) = (x² − 4)/(x − 2) memiliki faktor sekutu (x − 2) sehingga lubangnya di "
        "x = 2, dan bentuk sederhananya x + 2 berlaku untuk semua x ≠ 2. Latihan: tentukan letak "
        "lubang f(x) = (x² − 16)/(x − 4).",
        "Pengenalan ciri pada tiga fungsi rasional disertai penjelasan satu kalimat mengapa titik "
        "yang bersangkutan tidak tergambar. Pembatalan sah untuk semua x kecuali nilai yang membuat "
        "faktor sekutu nol; bila faktor sekutu berpangkat lebih dari satu, seluruh pangkatnya "
        "dibatalkan tetapi lubangnya tetap satu titik.",
        "Bab 7 buku ini melatih pembatalan faktor sekutu beserta syaratnya, dan klasifikasi titik ini "
        "sebagai diskontinuitas terhapuskan dibahas di Buku 03 Bab 9.",
        "Menyebut lubang sebagai titik potong sumbu; mengira setiap faktor penyebut menghasilkan "
        "lubang; membatalkan faktor sekutu tanpa mencatat nilai x yang dikecualikan.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 suku "
        "dan derajat polinomial.",
    ),
    s(
        "Koordinat lubang dari penyederhanaan aljabar",
        "Pembaca dapat menghitung ordinat sebuah titik lubang dengan menyubstitusi absisnya ke bentuk "
        "fungsi yang sudah disederhanakan lebih dulu.",
        [
            "Prosedur menyederhanakan lalu menyubstitusi",
            "Kasus ordinat bernilai nol sehingga lubang terletak pada sumbu x",
            "Kasus faktor sekutu berpangkat dua",
            "Penulisan koordinat lubang sebagai pasangan absis dan ordinat",
        ],
        "Ordinat lubang adalah nilai bentuk sederhana pada absis yang dikecualikan. Nilai ini tidak "
        "pernah dicapai fungsi asal sehingga titik tersebut digambar sebagai lubang kosong. Lubang "
        "ditulis (c, g(c)) dengan g sebagai bentuk sederhana dan syarat x ≠ c; contoh (2, 4) untuk "
        "fungsi f(x) = (x² − 4)/(x − 2).",
        "Sederhanakan fungsi dengan membatalkan faktor sekutu, substitusikan absis lubang ke bentuk "
        "sederhana, lalu tuliskan hasilnya sebagai koordinat lubang beserta syarat pengecualiannya.",
        "Contoh: Untuk f(x) = (x² − x − 6)/(x − 3) = ((x − 3)(x + 2))/(x − 3) = x + 2 dengan x ≠ 3, "
        "lubangnya terletak di (3, 5) karena substitusi x = 3 ke x + 2 memberi 5. Latihan: tentukan "
        "koordinat lubang f(x) = (x² + x − 6)/(x − 2).",
        "Tiga contoh perhitungan koordinat lubang lengkap dengan penulisan domain akhir fungsi serta "
        "penjelasan mengapa substitusi ke bentuk asal tidak mungkin dilakukan. Substitusi ke bentuk "
        "asal menghasilkan 0/0 sehingga tidak dapat dikerjakan; bentuk sederhana yang dipakai harus "
        "berasal dari pembatalan yang sah pada domain asal.",
        "Bab 7 buku ini menetapkan bentuk sederhana yang dipakai substitusi tersebut, dan bentuk 0/0 "
        "yang muncul pada bentuk asal diselesaikan secara formal lewat limit di Buku 03 Bab 5.",
        "Menyubstitusi absis lubang ke bentuk asal lalu menyebut hasilnya nol; menulis lubang tanpa "
        "ordinatnya; menganggap ordinat lubang boleh dihitung dari faktor yang tersisa di penyebut.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 suku "
        "dan derajat polinomial.",
    ),
    s(
        "Beda lubang dan penyebut nol tanpa faktor sekutu",
        "Pembaca dapat membedakan titik lubang dari titik tempat penyebut nol tanpa faktor sekutu "
        "serta menjelaskan akibat masing-masing pada grafik dan pada domain.",
        [
            "Ciri titik dengan penyebut nol tanpa faktor sekutu",
            "Bentuk 0/0 sebagai penanda lubang sedangkan bentuk tak nol dibagi nol sebagai penanda titik "
            "lain",
            "Akibat keduanya pada domain",
            "Pemeriksaan lewat faktorisasi",
        ],
        "Titik lubang muncul bila pembilang dan penyebut sama-sama nol sehingga bentuk sederhananya "
        "terdefinisi. Titik penyebut nol tanpa faktor sekutu muncul bila hanya penyebut yang nol "
        "sehingga bentuk sederhananya tetap tidak terdefinisi. Bentuk 0/0 sebagai penanda lubang; "
        "bentuk a/0 dengan a ≠ 0 sebagai penanda titik yang tidak dapat disederhanakan; keduanya "
        "tetap ditulis sebagai pengecualian domain x ≠ c.",
        "Faktorkan kedua bagian, substitusi calon titik ke pembilang dan penyebut, lalu "
        "klasifikasikan: bila keduanya nol maka lubang, dan bila hanya penyebut yang nol maka titik "
        "itu tidak dapat disederhanakan.",
        "Contoh: Pada f(x) = (x − 1)/(x² − 1) titik x = 1 adalah lubang karena pembilang dan penyebut "
        "sama-sama nol, sedangkan x = −1 bukan lubang karena pembilangnya bernilai −2. Latihan: "
        "bedakan lubang dan asimtot tegak pada f(x) = (x + 1)/(x² − 1).",
        "Perbandingan dua fungsi rasional yang pembilangnya serupa tetapi penyebutnya berbeda, "
        "disertai penjelasan akibat grafis tanpa memakai istilah asimtot. Klasifikasi ini tidak "
        "menentukan perilaku grafik di sekitar titik yang tidak dapat disederhanakan; perilaku "
        "tersebut memerlukan analisis limit yang menjadi milik Buku 06 Bab 6.",
        "Bab 3 buku ini menetapkan titik pengecualian sebagai batas interval solusi, Bab 7 membedakan "
        "kedua jenis titik ini lewat syarat domain, dan perilaku grafik di sekitarnya ditetapkan di "
        "Buku 06 Bab 6.",
        "Menyebut setiap titik pengecualian domain sebagai lubang; membatalkan faktor yang bukan "
        "sekutu; mengira bentuk a/0 dapat disederhanakan menjadi nol.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 suku "
        "dan derajat polinomial.",
    ),
    s(
        "Menuliskan domain fungsi hasil penyederhanaan",
        "Pembaca dapat menuliskan domain fungsi rasional hasil penyederhanaan dengan tetap "
        "mempertahankan seluruh pengecualian yang berasal dari fungsi asalnya.",
        [
            "Pengumpulan pengecualian dari penyebut asal",
            "Pengecualian tambahan akibat faktor sekutu",
            "Penulisan domain hasil dalam notasi interval gabungan",
            "Pembedaan domain bentuk sederhana dari domain fungsi asal",
        ],
        "Domain fungsi asal adalah himpunan nilai yang membuat penyebut asal tidak bernilai nol. "
        "Domain bentuk sederhana sering lebih lebar karena faktor sekutu sudah hilang sehingga "
        "selisihnya wajib dinyatakan. Domain ditulis dalam notasi interval dengan ∪; setiap "
        "pengecualian dinyatakan sebagai x ≠ c; contoh penulisannya ℝ tanpa titik 1 dan −3.",
        "Faktorkan penyebut asal, kumpulkan seluruh akarnya sebagai pengecualian, lalu tulis domain "
        "sebagai ℝ tanpa titik-titik itu dalam notasi gabungan interval.",
        "Contoh: Fungsi f(x) = (x − 1)/((x − 1)(x + 3)) memiliki domain (−∞, −3) ∪ (−3, 1) ∪ (1, ∞), "
        "sedangkan bentuk sederhananya 1/(x + 3) secara terpisah berdomain x ≠ −3. Latihan: tuliskan "
        "domain f(x) = (x − 3)/((x − 3)(x + 5)) sesudah disederhanakan.",
        "Tiga contoh pernyataan domain fungsi rasional dalam notasi interval, termasuk kasus dengan "
        "dua titik pengecualian yang berbeda jenisnya. Domain bentuk sederhana boleh lebih lebar "
        "secara aljabar, tetapi fungsi hasil penyederhanaan hanya setara dengan fungsi asal pada "
        "domain asal yang lebih sempit.",
        "Bab 11 buku ini menetapkan cara menuliskan domain alami, Bab 7 menetapkan syarat penyebut "
        "tidak nol, dan domain hasil penyederhanaan ini dipakai memeriksa kekontinuan di Buku 03 Bab "
        "9.",
        "Menulis domain bentuk sederhana sebagai domain fungsi asal; membuang titik lubang dari "
        "daftar pengecualian; menggabungkan pengecualian dengan notasi kurung tutup.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 suku "
        "dan derajat polinomial.",
    ),
    s(
        "Kasus batas: menganggap fungsi tersederhana identik dengan fungsi aslinya",
        "Pembaca dapat menunjukkan bahwa fungsi hasil penyederhanaan tidak identik dengan fungsi "
        "aslinya karena selisih domain, serta membiasakan penulisan syarat pada setiap "
        "penyederhanaan.",
        [
            "Perbandingan f(x) = (x² − 9)/(x − 3) dengan g(x) = x + 3",
            "Selisih domain keduanya",
            "Akibatnya pada evaluasi di x = 3",
            "Kebiasaan menuliskan syarat setelah pembatalan faktor",
        ],
        "Dua fungsi identik bila domain dan aturannya sama pada setiap anggota domain. Penyederhanaan "
        "yang menghilangkan faktor sekutu mengubah domain sehingga identitas itu gugur. f(x) = (x² − "
        "9)/(x − 3) dengan syarat x ≠ 3 dan g(x) = x + 3 dengan domain ℝ; pernyataan f = g hanya sah "
        "pada wilayah x ≠ 3.",
        "Bandingkan domain kedua fungsi lebih dulu, lalu bandingkan nilainya pada setiap anggota "
        "irisan domain; bila ada titik yang hanya dimiliki satu fungsi, keduanya tidak identik.",
        "Contoh: Pada x = 3 nilai g(3) = 6 sedangkan f(3) tidak terdefinisi, sehingga grafik f adalah "
        "garis y = x + 3 berlubang di titik (3, 6) dan bukan garis penuh. Latihan: jelaskan mengapa "
        "grafik f tidak identik dengan grafik bentuk sederhananya.",
        "Satu contoh penuh yang membandingkan kedua fungsi pada empat masukan, ditutup prosedur "
        "periksa tiga langkah. Dalam perhitungan limit selisih domain di satu titik tidak memengaruhi "
        "hasil, tetapi pada identitas fungsi dan pada gambar grafik selisih itu wajib dinyatakan.",
        "Bab 7 buku ini menetapkan syarat yang menyertai pembatalan faktor, Bab 11 memberi definisi "
        "kesamaan fungsi yang dilanggar, dan diskontinuitas terhapuskan ini diklasifikasikan di Buku "
        "03 Bab 9.",
        "Menulis (x² − 9)/(x − 3) = x + 3 tanpa syarat; menggambar grafik f sebagai garis penuh; "
        "memeriksa kesamaan hanya pada masukan yang aman dari pengecualian.",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.2 suku "
        "dan derajat polinomial.",
    ),
)

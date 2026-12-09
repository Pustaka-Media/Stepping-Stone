# -*- coding: utf-8 -*-
"""bab01_c10.py — Bab 10 Buku 01: Elips dan hiperbola dalam bentuk standar."""

from _umum import bab, s

BAB = bab(
    "Elips dan hiperbola dalam bentuk standar",
    "Elips dan hiperbola dibaca dari parameter aljabarnya, yaitu pusat, sumbu utama, fokus, "
    "eksentrisitas, dan selisih jarak fokus, dan pembaca mampu menentukan unsur-unsur itu dari "
    "persamaan bentuk standar, baik yang berpusat di titik asal maupun di (h, k), serta "
    "memperoleh garis bantu hiperbola secara aljabar, dan sifat fokus-direktriks sebagai tempat "
    "kedudukan titik tidak diturunkan, dan garis bantu di sini hanyalah pasangan garis y = "
    "±(b/a)x hasil manipulasi aljabar, bukan asimtot formal. Tanpa penurunan sifat "
    "fokus-direktriks yang milik berkas Geometri Buku 07; garis bantu di sini hanya pasangan y = "
    "±(b/a)x, bukan asimtot formal lewat limit.",
    s(
        "Elips berpusat di titik asal dan di (h, k)",
        "Pembaca dapat membaca unsur elips dari kedua bentuk standarnya serta menuliskan persamaan "
        "elips dari data pusat dan panjang kedua sumbunya.",
        [
            "Bentuk x²/a² + y²/b² = 1 dengan a > b",
            "Bentuk (x − h)²/a² + (y − k)²/b² = 1",
            "Sumbu utama dan sumbu minor",
            "Letak titik puncak serta titik ujung minor",
        ],
        "Elips adalah himpunan titik yang jumlah jaraknya ke dua titik tetap bernilai konstan. Sumbu "
        "utama adalah ruas yang melalui kedua fokus, sedangkan sumbu minor tegak lurus padanya tepat "
        "di pusat. a untuk setengah panjang sumbu utama; b untuk setengah panjang sumbu minor; syarat "
        "a > b > 0; pusat ditulis (h, k).",
        "Bandingkan persamaan dengan bentuk standar, tentukan penyebut yang lebih besar sebagai a², "
        "lalu tulis pusat serta puncak (h ± a, k) dan ujung minor (h, k ± b) untuk elips horizontal.",
        "Contoh: Elips x²/25 + y²/9 = 1 memiliki a = 5 dan b = 3 dengan puncak (±5, 0), ujung minor "
        "(0, ±3), dan pusat di titik asal. Latihan: sebutkan puncak dan ujung minor elips x²/36 + "
        "y²/16 = 1.",
        "Pembacaan unsur dari persamaan dan penulisan persamaan dari unsur, disertai dua contoh "
        "lengkap untuk elips berpusat di titik asal dan di (h, k). Elips dianggap bersumbu sejajar "
        "sumbu koordinat; bila suku xy muncul, reduksi lewat rotasi sumbu diperlukan dan dirujuk ke "
        "berkas Geometri Buku 07.",
        "Bab 9 buku ini menyediakan teknik melengkapkan kuadrat untuk memperoleh bentuk standar "
        "elips, dan kurva tingkat berbentuk elips pada fungsi dua peubah muncul di Buku 18 Bab 2.",
        "Mengambil penyebut pertama sebagai a² tanpa membandingkan besarnya; menulis puncak elips "
        "vertikal pada sumbu x; menganggap a atau b boleh bernilai negatif.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 aturan tanda pada "
        "pertidaksamaan.",
    ),
    s(
        "Jarak fokus dan eksentrisitas sebagai pembentuk bentuk elips",
        "Pembaca dapat menghitung jarak fokus elips lewat hubungan c² = a² − b² dan menafsirkan "
        "eksentrisitas sebagai ukuran kepipihan bentuk kurva.",
        [
            "Hubungan c² = a² − b²",
            "Koordinat fokus pada sumbu utama",
            "Eksentrisitas e = c/a dengan rentang 0 < e < 1",
            "Kasus e mendekati nol yang membuat elips menyerupai lingkaran",
        ],
        "Jarak fokus elips adalah setengah jarak antara kedua fokus dan dilambangkan c. Eksentrisitas "
        "adalah perbandingan e = c/a yang mengukur seberapa jauh elips menyimpang dari lingkaran. c² "
        "= a² − b² dengan a > b > 0; fokus elips horizontal di (h ± c, k); eksentrisitas e = c/a "
        "dengan 0 < e < 1.",
        "Hitung c = √(a² − b²), tempatkan fokus pada sumbu yang penyebutnya lebih besar, lalu hitung "
        "e = c/a dan tafsirkan nilainya terhadap bentuk kurva.",
        "Contoh: Elips x²/25 + y²/9 = 1 memberi c = √(25 − 9) = 4 sehingga fokusnya di (±4, 0) dan e "
        "= 4/5 = 0,8 yang menandai elips cukup pipih. Latihan: tentukan fokus dan eksentrisitas elips "
        "x²/25 + y²/16 = 1.",
        "Hubungan c diverifikasi secara aljabar dari bentuk standar, bukan diturunkan dari definisi "
        "jumlah jarak, disertai dua contoh hitung lengkap. Hubungan c² = a² − b² hanya berlaku untuk "
        "elips; hiperbola memakai c² = a² + b² sehingga pertukaran keduanya menjadi galat yang paling "
        "sering terjadi.",
        "Bab 9 buku ini menetapkan pengertian parameter pada kurva kuadrat, dan hubungan c untuk "
        "hiperbola yang berbeda tanda dikerjakan pada subbab C serta dipakai ulang di Buku 20 Bab 4.",
        "Memakai c² = a² + b² pada elips sehingga c menjadi √34; menempatkan fokus pada sumbu minor; "
        "menyebut e = 1 untuk elips padahal nilai itu milik parabola.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 aturan tanda pada "
        "pertidaksamaan.",
    ),
    s(
        "Hiperbola horizontal dan vertikal beserta selisih jarak fokus",
        "Pembaca dapat membedakan bentuk standar hiperbola horizontal dari vertikal serta menentukan "
        "puncak, fokus, dan sumbu nyata dari persamaannya.",
        [
            "Bentuk x²/a² − y²/b² = 1 dan y²/a² − x²/b² = 1",
            "Hubungan c² = a² + b²",
            "Selisih jarak fokus yang konstan bernilai 2a",
            "Sumbu nyata dan sumbu sekutu",
        ],
        "Hiperbola adalah himpunan titik yang selisih jaraknya ke dua titik tetap bernilai konstan "
        "2a. Sumbu nyata adalah sumbu yang memuat kedua puncak sekaligus kedua fokus. a untuk "
        "setengah panjang sumbu nyata; b untuk setengah panjang sumbu sekutu; c² = a² + b²; fokus "
        "hiperbola horizontal di (±c, 0).",
        "Tentukan suku positif sebagai penentu orientasi, baca a² dari penyebut suku itu, hitung c = "
        "√(a² + b²), lalu tulis puncak (±a, 0) dan fokus (±c, 0) untuk hiperbola horizontal.",
        "Contoh: Hiperbola x²/9 − y²/16 = 1 memiliki a = 3, b = 4, dan c = √(9 + 16) = 5 sehingga "
        "puncaknya di (±3, 0) dan fokusnya di (±5, 0). Latihan: sebutkan puncak dan fokus hiperbola "
        "x²/16 − y²/9 = 1.",
        "Kedua orientasi dibandingkan lewat contoh, termasuk pembacaan a dari suku positif dan "
        "penempatan fokus pada sumbu nyata. Ruas kanan bentuk standar harus bernilai 1; bila negatif, "
        "seluruh persamaan dikali −1 lebih dulu agar orientasi kurva terbaca dengan benar.",
        "Bab 6 buku ini menyediakan faktorisasi selisih kuadrat yang mendasari bentuk hiperbola, dan "
        "cabang kurva yang mendekati garis bantu dianalisis perilakunya di Buku 06 Bab 7.",
        "Mengira suku pertama selalu menentukan orientasi padahal tandanya yang menentukan; memakai "
        "c² = a² − b² sehingga diperoleh √(−7); membaca b sebagai setengah sumbu nyata.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 aturan tanda pada "
        "pertidaksamaan.",
    ),
    s(
        "Garis bantu hiperbola diperoleh secara aljabar",
        "Pembaca dapat memperoleh pasangan garis bantu y = ±(b/a)x dari bentuk standar hiperbola lalu "
        "memakainya sebagai kerangka ketika melukis cabang kurva.",
        [
            "Penulisan ulang x²/a² − y²/b² = 1 menjadi y = ±(b/a)√(x² − a²)",
            "Perilaku perbandingan y terhadap (b/a)x saat |x| membesar",
            "Pelukisan garis bantu lewat pusat dan titik (a, b)",
        ],
        "Garis bantu hiperbola adalah dua garis lurus yang melalui pusat dan menjadi arah pendekatan "
        "cabang kurva ketika absisnya menjauh dari pusat. y = ±(b/a)x untuk hiperbola berpusat di "
        "titik asal; y − k = ±(b/a)(x − h) untuk pusat (h, k); perbandingan b/a berperan sebagai "
        "kemiringannya.",
        "Selesaikan bentuk standar terhadap y menjadi y = ±(b/a)√(x² − a²), lalu bandingkan dengan "
        "±(b/a)x; untuk |x| besar selisihnya mengecil karena √(x² − a²) mendekati |x|.",
        "Contoh: Hiperbola x²/9 − y²/16 = 1 memberi garis bantu y = ±(4/3)x; pada x = 30 nilai kurva "
        "y = (4/3)√(900 − 9) = (4/3)√891 ≈ 39,8 sedangkan garis bantunya bernilai 40. Latihan: "
        "tentukan garis bantu hiperbola x²/16 − y²/9 = 1.",
        "Manipulasi aljabar dua langkah disertai penjelasan intuitif mengapa cabang mendekati garis "
        "bantu; tanpa definisi asimtot lewat limit dan tanpa perhitungan jarak yang menuju nol. "
        "Pembahasan dibatasi pada garis bantu aljabar; penentuan asimtot secara formal melalui limit "
        "dan perilaku ujung kurva menjadi wewenang Buku 06 Bab 6 sampai Bab 8.",
        "Bab 8 buku ini menyediakan pengertian kemiringan yang dipakai garis bantu ini, dan "
        "pendekatan nilai fungsi terhadap sebuah garis ditetapkan secara formal di Buku 06 Bab 7.",
        "Menukar kemiringan menjadi ±(a/b) pada hiperbola horizontal; mengira garis bantu memotong "
        "cabang kurva di suatu titik; menyamakan garis bantu dengan asimtot formal tanpa menyebut "
        "batas pembahasannya.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 aturan tanda pada "
        "pertidaksamaan.",
    ),
    s(
        "Kasus batas: tukar posisi a² dan b² serta syarat keduanya positif",
        "Pembaca dapat mendeteksi galat tertukarnya peran a² dan b² pada elips maupun hiperbola serta "
        "menjaga syarat keduanya positif saat membaca persamaan.",
        [
            "Perbedaan cara menentukan a² pada elips dan pada hiperbola",
            "Akibat galat terhadap letak fokus dan kemiringan garis bantu",
            "Syarat a > 0 dan b > 0",
            "Pemeriksaan hasil lewat titik puncak",
        ],
        "Pada elips a² adalah penyebut terbesar, sedangkan pada hiperbola a² adalah penyebut suku "
        "positif tanpa memandang besarnya. Kekeliruan menukar keduanya disebut galat peran parameter. "
        "Elips x²/9 + y²/25 = 1 memberi a = 5 pada sumbu y, sedangkan hiperbola x²/9 − y²/25 = 1 "
        "memberi a = 3 pada sumbu x meski angkanya serupa.",
        "Baca tanda lebih dulu dan bukan besarnya angka: jumlah kuadrat berarti elips dengan a² "
        "terbesar, selisih kuadrat berarti hiperbola dengan a² pada suku positif, lalu hitung c "
        "sesuai kurbanya.",
        "Contoh: Elips x²/9 + y²/25 = 1 bersumbu utama vertikal dengan a = 5, b = 3, dan c = √(25 − "
        "9) = 4 sehingga fokusnya di (0, ±4), bukan di (±4, 0). Latihan: sebutkan sumbu utama elips "
        "x²/9 + y²/36 = 1 dan jelaskan kekeliruan bila a² dan b² ditukar.",
        "Dua contoh diagnosis dengan koreksi penuh, dilengkapi prosedur periksa empat langkah yang "
        "membedakan kedua kurva secara tegas. Kedua parameter harus positif karena nilai negatif "
        "tidak memiliki arti geometris; akar dari penyebut selalu diambil yang bernilai positif.",
        "Bab 3 buku ini melatih pembacaan tanda ekspresi yang menjadi kunci pembeda kedua kurva, dan "
        "bentuk standar kurva kuadrat dipakai lagi pada koordinat kutub di Buku 20 Bab 4.",
        "Mengambil a² dari penyebut pertama tanpa melihat tanda dan besarnya; menghitung c dengan "
        "rumus milik kurva yang lain; menempatkan fokus elips vertikal pada sumbu x.",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 aturan tanda pada "
        "pertidaksamaan.",
    ),
)

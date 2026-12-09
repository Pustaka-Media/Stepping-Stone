# -*- coding: utf-8 -*-
"""bab02_c14.py — Bab 14 Buku 02: Transformasi grafik trigonometri: amplitudo, periode, dan fase."""

from _umum import bab, s

BAB = bab(
    "Transformasi grafik trigonometri: amplitudo, periode, dan fase",
    "Grafik sinus dan kosinus ditransformasikan melalui tiga parameter yang masing-masing "
    "mengatur tinggi gelombang, lebar pengulangannya, dan letak awalnya, dan bab ini melatih "
    "pembacaan ketiga parameter itu dari sebuah gambar, dan pembaca dilatih menyusun persamaan "
    "sebuah gelombang dari gambarnya dengan membaca garis tengah lebih dulu sebelum amplitudonya, "
    "dan gelombang yang garis tengahnya berpindah dari sumbu masukan dihadirkan sebagai kasus "
    "batas yang mengubah cara amplitudo dibaca. Nilai fungsi trigonometri dalam radian tuntas di "
    "Buku 01 Bab 15; identitas kerja kalkulus tuntas di Buku 01 Bab 16.",
    s(
        "Amplitudo sebagai skala tegak pada sebuah gelombang",
        "Menetapkan amplitudo sebagai skala tegak pada sebuah gelombang, yaitu setengah jarak antara "
        "puncak dan lembahnya, yang dibaca dari ketinggian gelombang tanpa mengubah letak "
        "puncak-puncaknya pada arah mendatar",
        [
            "Perkalian keluaran gelombang dengan faktor positif",
            "Pembacaan amplitudo dari puncak dan lembah",
            "Garis tengah gelombang sebagai tempat mengukur amplitudo",
            "Keadaan gelombang yang diperkecil amplitudonya menjadi lebih pipih",
        ],
        "Amplitudo sebuah gelombang adalah jarak tegak dari garis tengahnya ke sebuah puncak, dan "
        "amplitudo itu sama dengan faktor skala tegak yang diterapkan pada gelombang dasar yang "
        "tingginya satu. y = 3 sin x beramplitudo 3 dengan puncak 3 dan lembah −3; y = 0,5 sin x "
        "beramplitudo 0,5; y = sin x beramplitudo 1; jarak puncak ke lembah pada gelombang pertama "
        "adalah 6 sehingga amplitudonya 6 dibagi 2 = 3.",
        "Pertama baca puncak dan lembah gelombang yaitu 3 dan −3 pada y = 3 sin x, lalu hitung "
        "amplitudonya sebagai setengah jarak keduanya yaitu (3 − (−3)) dibagi 2 = 3, kemudian "
        "bandingkan dengan gelombang dasar y = sin x yang beramplitudo 1, selanjutnya nyatakan faktor "
        "skala tegaknya yaitu 3, dan simpulkan bahwa letak puncak pada arah mendatar tidak berubah "
        "oleh amplitudo",
        "Contoh: Contoh pertama membaca amplitudo y = 3 sin x yang berlaku untuk x real dari puncak 3 "
        "dan lembah −3; contoh kedua menerapkan amplitudo setengah pada sebuah gelombang bertinggi 5 "
        "yang berlaku untuk x real sehingga puncak barunya 2,5 dan jarak antar-puncaknya tidak "
        "berubah. Latihan: sebutkan amplitudo dan periode y = 4 sin(3x).",
        "Amplitudo dibahas pada sinus dan kosinus dengan faktor 2, 3, dan setengah, sedangkan "
        "gelombang yang garis tengahnya tidak pada ketinggian nol ditunda ke kasus batas bab ini. "
        "Gelombang yang dibahas bergaris tengah pada ketinggian nol, sedangkan nilai fungsi sinus dan "
        "kosinus pada sudut khusus beserta satuannya dalam radian tidak dibahas di sini karena tuntas "
        "di: Buku 01 Bab 15.",
        "Skala tegak sebagai perkalian keluaran pada tiap titik sebuah kurva dikerjakan di Bab 9 buku "
        "ini, sedangkan gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di Buku 01 "
        "Bab 15",
        "Menyatakan amplitudo sebagai jarak penuh dari puncak ke lembah sehingga nilainya dua kali "
        "terlalu besar; membaca amplitudo dari ketinggian puncak saja padahal garis tengah gelombang "
        "tidak selalu pada ketinggian nol; menganggap amplitudo yang lebih besar menggeser letak "
        "puncak ke kanan atau ke kiri",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 amplitudo dan periode.",
    ),
    s(
        "Periode sebagai akibat skala mendatar pada argumen gelombangnya",
        "Menetapkan periode sebagai akibat skala mendatar pada argumen gelombang, yaitu panjang satu "
        "pengulangan penuh yang menyusut bila argumen dikalikan bilangan yang lebih besar dan "
        "memanjang bila dikalikan pecahan",
        [
            "Pengulangan gelombang dasar setiap 2 pi",
            "Pembagian periode dasar dengan faktor pada argumen",
            "Pembacaan jarak dua puncak berurutan sebagai periode",
            "Gelombang yang tampak lebih rapat karena periodenya menyusut",
        ],
        "Periode sebuah gelombang adalah jarak mendatar terkecil sesudah mana gambar gelombang "
        "berulang persis seperti sebelumnya, dan periode itu sama dengan periode dasar dibagi faktor "
        "yang mengalikan argumennya. y = sin x berperiode 2 pi; y = sin(2x) berperiode pi yaitu "
        "3,14159265; y = sin(x/2) berperiode 4 pi; y = 3 sin(2x) berperiode pi dengan amplitudo 3 "
        "yang tidak ikut menentukan periode.",
        "Pertama tulis periode dasar gelombang yaitu 2 pi untuk y = sin x, lalu bagi dengan faktor "
        "argumennya sehingga 2 pi dibagi 2 = pi untuk y = sin(2x), kemudian periksa dari gambar bahwa "
        "puncak berikutnya muncul sesudah jarak pi, selanjutnya bandingkan dengan y = sin(x/2) yang "
        "berperiode 4 pi, dan simpulkan bahwa faktor argumen bekerja terbalik terhadap periode",
        "Contoh: Contoh pertama menentukan periode y = sin(2x) yang berlaku untuk x real sebagai pi "
        "dari dua puncak berurutan yang berjarak 3,14159265; contoh kedua menentukan periode sebuah "
        "gelombang yang puncaknya berjarak 12 yang berlaku untuk x real sebagai 12 dan menyimpulkan "
        "faktor argumennya adalah 2 pi dibagi 12. Latihan: sebutkan garis tengah y = 2 cos x − 1.",
        "Periode dihitung untuk faktor 2, 3, dan setengah dengan periode dasar 2 pi, sedangkan "
        "pembuktian bahwa gelombang benar-benar berulang dengan panjang itu dibaca dari gambar dan "
        "bukan dibuktikan. Argumen gelombang berupa faktor tetap kali peubah tanpa tambahan "
        "konstanta, sedangkan pergeseran fase yang menyertai tambahan konstanta pada argumen tidak "
        "dibahas di sini karena tuntas di: Subbab C di bab ini.",
        "Skala mendatar sebagai perkalian masukan yang bekerja terbalik terhadap lebar kurva "
        "dikerjakan di Bab 10 buku ini, sedangkan sifat periodik sebuah fungsi sebagai pengulangan "
        "nilai diberikan di Buku 01 Bab 14",
        "Mengalikan periode dasar dengan faktor argumen sehingga gelombang berfaktor 2 dinyatakan "
        "berperiode 4 pi; membaca periode dari jarak puncak ke lembah yang hanya separuh pengulangan "
        "penuh; mencampurkan amplitudo ke dalam perhitungan periode padahal keduanya ditentukan oleh "
        "faktor yang berbeda",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 amplitudo dan periode.",
    ),
    s(
        "Pergeseran fase sebagai pergeseran mendatar pada gelombangnya",
        "Menetapkan pergeseran fase sebagai pergeseran mendatar sebuah gelombang yang dibaca dari "
        "letak puncak pertamanya, dengan arah yang berlawanan dari tanda konstanta di dalam argumen "
        "seperti seluruh pergeseran mendatar",
        [
            "Bentuk argumen faktor kali peubah kurang konstanta",
            "Pembagian konstanta dengan faktor argumen sebagai besar pergeseran",
            "Titik mulai satu pengulangan sebagai penanda fase",
            "Bedanya dengan pergeseran tegak pada garis tengah gelombang",
        ],
        "Pergeseran fase adalah pergeseran mendatar sebuah gelombang dari kedudukan dasarnya, dan "
        "besarnya sama dengan konstanta di dalam argumen dibagi faktor argumennya dengan arah "
        "berlawanan dari tanda konstanta itu. y = sin(x − pi/2) bergeser ke kanan sebesar pi/2; y = "
        "sin(2x − pi) ditulis 2(x − pi/2) sehingga fasenya pi/2 ke kanan dan periodenya pi; puncak "
        "pertama y = sin x pada pi/2 berpindah ke pi pada gelombang kedua.",
        "Pertama keluarkan faktor argumennya sehingga 2x − pi menjadi 2(x − pi/2), lalu baca "
        "pergeseran fasenya sebagai pi/2 ke kanan karena tanda di dalam kurung adalah kurang, "
        "kemudian periksa puncak pertama yang berpindah dari pi/2 menjadi pi/2 tambah pi/2 = pi, "
        "selanjutnya nyatakan periodenya tetap pi, dan simpulkan bahwa fase hanya memindahkan "
        "gelombang tanpa mengubah periodenya",
        "Contoh: Contoh pertama membaca pergeseran fase y = sin(x − pi/2) yang berlaku untuk x real "
        "sebagai pi/2 ke kanan dari puncak pertamanya pada pi; contoh kedua membaca y = 3 sin(2x − "
        "pi) + 1 yang berlaku untuk x real sebagai amplitudo 3, periode pi, fase pi/2 ke kanan, dan "
        "garis tengah pada ketinggian 1. Latihan: gambar y = 3 sin(2x) pada satu periode penuh dengan "
        "lima titik acuan.",
        "Fase dibaca pada gelombang dengan faktor argumen 1 dan 2, sedangkan penulisan ulang bentuk "
        "menjadi faktor kali kurung masukan kurang fase ditunjukkan sebagai cara membaca dan bukan "
        "manipulasi identitas. Gelombang yang dibahas tidak sekaligus diskalakan tegak dengan faktor "
        "negatif, sedangkan identitas trigonometri yang dapat mengubah bentuk gelombang tidak dibahas "
        "di sini karena tuntas di: Buku 01 Bab 16.",
        "Pergeseran mendatar dan alasan arahnya berlawanan dengan tanda tertulis dikerjakan di Bab 8 "
        "buku ini, sedangkan nilai fungsi trigonometri dalam radian yang menjadi satuan fase di sini "
        "diberikan di Buku 01 Bab 15",
        "Membaca besar fase langsung dari konstanta di dalam argumen tanpa membaginya dengan faktor "
        "argumen; menyatakan arah fase searah dengan tanda konstanta seperti pada pergeseran tegak; "
        "mencampurkan pergeseran fase dengan pergeseran garis tengah yang arahnya tegak",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 amplitudo dan periode.",
    ),
    s(
        "Menyusun persamaan sebuah gelombang dari gambarnya",
        "Melatih menyusun persamaan sebuah gelombang dari gambarnya dengan membaca keempat cirinya "
        "satu demi satu, yaitu garis tengah, amplitudo, periode, dan fase, lalu menguji persamaan itu "
        "pada sebuah puncak yang tidak dipakai",
        [
            "Pembacaan garis tengah dari rata-rata puncak dan lembah",
            "Amplitudo dari setengah jarak keduanya",
            "Periode dari jarak dua puncak",
            "Fase dari letak puncak pertama",
            "Pemilihan sinus atau kosinus menurut bentuk awal gelombangnya",
        ],
        "Persamaan sebuah gelombang dari gambarnya adalah aturan berbentuk amplitudo kali sinus dari "
        "faktor kali masukan kurang fase ditambah garis tengah, yang keempat hurufnya masing-masing "
        "dibaca dari satu ciri gambar. gambar berpuncak 4 dan berlembah −2 memberi garis tengah 1 dan "
        "amplitudo 3; jarak dua puncak pi memberi faktor argumen 2; puncak pertama pada pi memberi "
        "fase pi/2; persamaannya y = 3 sin(2x − pi) + 1.",
        "Pertama hitung garis tengahnya yaitu (4 + (−2)) dibagi 2 = 1, lalu hitung amplitudonya yaitu "
        "(4 − (−2)) dibagi 2 = 3, kemudian bagi periode dasar dengan jarak dua puncak sehingga 2 pi "
        "dibagi pi = 2 sebagai faktor argumen, selanjutnya baca fasenya pi/2 dari puncak pertama pada "
        "pi dan tuliskan y = 3 sin(2x − pi) + 1, dan simpulkan dengan menguji puncak pada x = pi yang "
        "memberi nilai 4",
        "Contoh: Contoh pertama menyusun y = 3 sin(2x − pi) + 1 yang berlaku untuk x real dari gambar "
        "berpuncak 4 dan berlembah −2; contoh kedua menyusun persamaan gelombang berpuncak 2, "
        "berlembah −2, dan berjarak puncak 4 pi yang berlaku untuk x real sebagai y = 2 sin(x/2) "
        "dengan garis tengah nol. Latihan: sebutkan amplitudo, periode, dan garis tengah y = −2 "
        "sin(0,5x) + 3.",
        "Gelombang yang disusun mempunyai keempat ciri yang terbaca bulat atau setengah bulat, "
        "sedangkan gelombang yang gambarannya terpotong sebelum satu pengulangan penuh dinyatakan "
        "belum cukup terbaca fasenya. Gambar gelombang memuat sedikitnya dua puncak dan satu lembah "
        "dengan skala sumbu yang terbaca, sedangkan pembacaan grafik berosilasi yang bukan gelombang "
        "teratur tidak dibahas di sini karena tuntas di: Bab 17 buku ini yang didefinisikan pada bab "
        "pembacaan grafik fungsi berosilasi.",
        "Pembacaan grafik fungsi berosilasi yang didefinisikan pada Bab 17 buku ini menjadi lanjutan "
        "pembacaan gelombang yang tidak teratur, sedangkan identitas trigonometri yang dapat mengubah "
        "tampang gelombang yang sama diberikan di Buku 01 Bab 16",
        "Membaca amplitudo dari ketinggian puncak tanpa mengurangkan garis tengahnya lebih dulu; "
        "menentukan faktor argumen dari jarak puncak ke lembah yang hanya separuh periode; menerima "
        "persamaan yang disusun tanpa mengujinya pada titik yang tidak dipakai saat membacanya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 amplitudo dan periode.",
    ),
    s(
        "Kasus batas: gelombang yang diberi pergeseran tegak sehingga sumbu tengahnya berpindah",
        "Menguji gelombang yang diberi pergeseran tegak sehingga garis tengahnya berpindah dari sumbu "
        "masukan, yaitu keadaan ketika puncak dan lembah tidak lagi berlawanan tanda dan amplitudo "
        "tidak dapat dibaca dari satu puncak saja",
        [
            "Pembacaan garis tengah sebagai rata-rata puncak dan lembah",
            "Amplitudo yang tetap diukur dari garis tengah baru",
            "Range gelombang yang seluruhnya positif",
            "Gelombang yang lembahnya tepat menyentuh sumbu masukan",
        ],
        "Garis tengah sebuah gelombang adalah garis datar yang terletak tepat di tengah antara puncak "
        "dan lembahnya, dan amplitudo diukur dari garis tengah itu dan bukan dari sumbu masukan. y = "
        "3 sin(2x) + 1 berpuncak 4 dan berlembah −2 dengan garis tengah y = 1; range-nya −2 ≤ y ≤ 4; "
        "gelombang beramplitudo 3 yang digeser naik 3 mempunyai lembah 0 dan puncak 6 sehingga tidak "
        "pernah negatif.",
        "Pertama baca puncak dan lembah gambar yaitu 4 dan −2, lalu hitung garis tengahnya sebagai (4 "
        "+ (−2)) dibagi 2 = 1 dan amplitudonya sebagai (4 − (−2)) dibagi 2 = 3, kemudian tuliskan "
        "range-nya yaitu −2 ≤ y ≤ 4, selanjutnya periksa bahwa nilai tengah itu dicapai dua kali "
        "dalam satu periode, dan simpulkan bahwa amplitudo tidak berubah oleh pergeseran tegak",
        "Contoh: Contoh pertama membaca y = 3 sin(2x) + 1 yang berlaku untuk x real dan menyatakan "
        "garis tengah 1, amplitudo 3, dan periode pi; contoh kedua membaca gelombang berpuncak 6 dan "
        "berlembah 0 yang berlaku untuk x real dan menyatakan garis tengah 3 serta amplitudo 3 "
        "sehingga gelombangnya tidak pernah bernilai negatif. Latihan: jelaskan mengapa y = sin(2x) "
        "menyelesaikan dua periode pada selang [0, 2π].",
        "Pergeseran tegak yang dibahas sebesar 1 dan 2 satuan pada gelombang beramplitudo 3, "
        "sedangkan gelombang yang sekaligus bergeser fase dinyatakan terbaca dengan urutan garis "
        "tengah lebih dulu baru fase. Gelombang yang dibahas beramplitudo dan berperiode tetap, "
        "sedangkan akibat garis tengah yang berpindah pada tanda keluaran sebuah model berkala tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 15 pada fungsi trigonometri sebagai model "
        "berkala.",
        "Pergeseran tegak pada fungsi yang range-nya terbatas dikerjakan di Bab 7 buku ini, sedangkan "
        "gelombang sinus beserta garis tengahnya sebagai nilai rata-rata diberikan di Buku 01 Bab 15",
        "Menyatakan amplitudo gelombang yang bergeser tegak sebagai ketinggian puncaknya dari sumbu "
        "masukan; menyimpulkan gelombang menjadi tidak berkala karena lembahnya tidak lagi berlawanan "
        "tanda dengan puncaknya; membaca garis tengah dari titik potong gelombang dengan sumbu "
        "keluaran yang bergantung pada fasenya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.3 amplitudo dan periode.",
    ),
)

# -*- coding: utf-8 -*-
"""bab02_c19.py — Bab 19 Buku 02: Sketsa gabungan dari rumus ke gambar."""

from _umum import bab, s

BAB = bab(
    "Sketsa gabungan dari rumus ke gambar",
    "Satu alur kerja utuh mengubah sebuah rumus menjadi sketsa yang dapat dipercaya dengan "
    "mengenali fungsi dasarnya, menerapkan transformasinya menurut urutan baku, lalu menandai "
    "titik-titik kuncinya sebelum kurva dilukis, dan sketsa yang selesai diperiksa dengan "
    "beberapa titik uji yang tidak dipakai saat menandainya, dan Rumus yang fungsi dasarnya "
    "tersamar oleh sebuah faktor sekutu dihadirkan sebagai kasus batas, karena sketsanya yang "
    "benar bergantung pada syarat yang menyertai penyederhanaannya. Analisis kualitatif berupa "
    "kemonotonan, kecekungan, dan asimtot sebagai alat sketsa tuntas di Buku 06 Bab 3 sampai Buku "
    "06 Bab 8.",
    s(
        "Mengenali fungsi dasar di dalam sebuah rumus majemuk",
        "Melatih mengenali fungsi dasar di dalam sebuah rumus majemuk, yaitu membaca bentuk terdalam "
        "rumus itu sebelum konstanta di luarnya diperhatikan, sehingga sketsa dimulai dari kurva yang "
        "memang sudah dikenal gambarnya",
        [
            "Pembacaan bentuk terdalam berupa nilai mutlak, kuadrat, akar, dan pecahan",
            "Penundaan pembacaan konstanta pengali dan penambah sampai fungsi dasarnya tetap",
            "Penolakan fungsi dasar yang hanya cocok pada satu suku rumus",
        ],
        "Fungsi dasar di dalam sebuah rumus majemuk adalah bentuk baku yang terletak pada lapisan "
        "terdalam rumus itu, dan seluruh konstanta di luarnya adalah transformasi yang akan "
        "diterapkan pada gambar bentuk baku tersebut. pada y = −2|x − 1| + 3 fungsi dasarnya |x| "
        "dengan titik sudut dasar (0, 0); pada y = 2(x − 1)² + 3 fungsi dasarnya x²; pada y = akar(x "
        "− 4) + 1 fungsi dasarnya akar(x) bertitik awal (0, 0).",
        "Pertama lingkari bentuk terdalam pada rumus yaitu |x − 1| pada y = −2|x − 1| + 3, lalu "
        "nyatakan fungsi dasarnya yaitu nilai mutlak dengan gambar huruf V, kemudian tunda pembacaan "
        "pengali −2 dan penambah 3 untuk langkah berikutnya, selanjutnya periksa bahwa bentuk dasar "
        "itu melalui titik sudut (0, 0) sebelum ditransformasikan, dan simpulkan fungsi dasar yang "
        "menjadi titik berangkat sketsa",
        "Contoh: Contoh pertama mengenali |x| sebagai fungsi dasar y = −2|x − 1| + 3 yang berlaku "
        "untuk x real dari titik sudut dasarnya; contoh kedua mengenali akar(x) sebagai fungsi dasar "
        "y = akar(x − 4) + 1 yang berlaku untuk x ≥ 4 dari titik awal dasarnya (0, 0) yang kelak "
        "berpindah ke (4, 1). Latihan: kenali fungsi dasar pada y = 3|x + 2| − 1 lalu sebut titik "
        "sudutnya.",
        "Pengenalan dilakukan pada rumus dengan satu fungsi dasar dan sampai dua lapis konstanta, "
        "sedangkan rumus yang memuat dua fungsi dasar berbeda dinyatakan sebagai jumlah dua sketsa "
        "dan bukan satu transformasi. Rumus majemuk memuat satu fungsi dasar yang dikenal bentuknya, "
        "sedangkan analisis kualitatif berupa kemonotonan dan kecekungan sebagai alat sketsa tidak "
        "dibahas di sini karena tuntas di: Buku 06 Bab 3 sampai Buku 06 Bab 8.",
        "Memilih fungsi dasar dari bentuk keseluruhan sebuah gambar dikerjakan di Bab 15 buku ini "
        "dari arah yang berlawanan, sedangkan bentuk nilai mutlak beserta titik sudutnya diberikan di "
        "Buku 01 Bab 18",
        "Membaca konstanta terluar lebih dulu sehingga fungsi dasarnya tidak pernah dinyatakan dan "
        "sketsa dimulai dari bentuk yang salah; mengenali kuadrat sebagai fungsi dasar pada rumus "
        "nilai mutlak karena melihat tanda pangkat pada suku lain; menyatakan dua fungsi dasar "
        "sekaligus untuk satu rumus yang hanya memuat satu bentuk terdalam",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 sketsa dari rumus.",
    ),
    s(
        "Menyusun urutan transformasi dari bentuk rumusnya",
        "Melatih menyusun urutan transformasi dari bentuk sebuah rumus majemuk dengan membaca "
        "huruf-hurufnya menurut urutan baku, sehingga daftar langkah yang akan digambar sudah lengkap "
        "sebelum titik mana pun dipindahkan",
        [
            "Pembacaan pengali keluaran sebagai skala dan pencerminan",
            "Pembacaan konstanta di dalam kurung sebagai pergeseran mendatar",
            "Pembacaan penambah sebagai pergeseran tegak",
            "Penulisan daftar langkah berurutan dari fungsi dasarnya",
        ],
        "Urutan transformasi dari sebuah rumus adalah daftar langkah yang dibaca dari huruf-huruf "
        "rumus itu menurut urutan baku, dan daftar itu lengkap bila menerapkannya pada fungsi dasar "
        "menghasilkan rumus yang sama persis. y = −2|x − 1| + 3 dibaca sebagai cermin terhadap sumbu "
        "mendatar, skala tegak 2, geser kanan 1, dan naik 3; titik sudutnya berpindah dari (0, 0) ke "
        "(1, 3); nilai pada x = 0 dan x = 2 sama-sama 1.",
        "Pertama baca tanda dan pengali di luar bentuk dasar pada y = −2|x − 1| + 3 yaitu −2 yang "
        "berarti cermin lalu skala tegak 2, lalu baca konstanta di dalam kurung yaitu −1 pada masukan "
        "yang berarti geser kanan 1, kemudian baca penambah di luar yaitu +3 yang berarti naik 3, "
        "selanjutnya tuliskan keempat langkah itu berurutan, dan simpulkan titik sudut hasilnya yaitu "
        "(1, 3) sebelum menggambar",
        "Contoh: Contoh pertama menyusun daftar langkah y = −2|x − 1| + 3 yang berlaku untuk x real "
        "sebagai cermin, skala 2, kanan 1, dan naik 3; contoh kedua menyusun daftar langkah y = 0,5 "
        "akar(x + 2) − 1 yang berlaku untuk x ≥ −2 sebagai skala tegak setengah, kiri 2, dan turun 1 "
        "tanpa pencerminan. Latihan: susun urutan transformasi y = −(x − 2)² + 4.",
        "Daftar disusun untuk gabungan sampai empat transformasi dengan konstanta bulat dan setengah, "
        "sedangkan pembuktian bahwa urutan lain pada umumnya memberi hasil lain sudah dikerjakan pada "
        "bab gabungan. Rumus ditulis dalam bentuk keluaran sama dengan gabungan transformasi dari "
        "satu fungsi dasar, sedangkan dua transformasi yang dapat ditukar tanpa mengubah hasil tidak "
        "dibahas di sini karena tuntas di: Bab 11 buku ini pada gabungan transformasi dan urutannya.",
        "Urutan baku penerapan beberapa transformasi sekaligus dikerjakan di Bab 11 buku ini, "
        "sedangkan perkalian keluaran sebagai operasi aljabar yang mendasari skala diberikan di Buku "
        "01 Bab 13",
        "Membaca pergeseran mendatar searah dengan tanda konstanta di dalam kurung sehingga titik "
        "kuncinya berpindah ke sisi yang salah; menggabungkan cermin dan skala menjadi satu langkah "
        "tanpa mencatat bahwa tanda kurva berbalik; melewatkan penambah terluar karena sudah merasa "
        "selesai sesudah skala dibaca",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 sketsa dari rumus.",
    ),
    s(
        "Menandai titik kunci sebelum sebuah kurva dilukis",
        "Menegaskan bahwa titik kunci wajib ditandai sebelum sebuah kurva dilukis, karena letak titik "
        "kunci hasil transformasi menentukan seluruh kedudukan kurva dan kesalahan padanya tidak "
        "dapat diperbaiki oleh ketelitian melukis",
        [
            "Penentuan titik kunci fungsi dasar",
            "Penerapan seluruh transformasi pada titik itu lebih dulu",
            "Penandaan satu titik biasa pada tiap cabang",
            "Pelarangan melukis cabang sebelum kedua titik pada cabang itu tertandai",
        ],
        "Titik kunci sebuah sketsa adalah titik hasil transformasi dari titik kunci fungsi dasar, dan "
        "menandai titik kunci berarti menempatkan titik itu pada bidang beserta satu titik biasa pada "
        "tiap cabang sebelum kurva dihubungkan. untuk y = −2|x − 1| + 3 titik kuncinya (1, 3) dari "
        "titik dasar (0, 0); titik cabang kirinya (0, 1) dan titik cabang kanannya (2, 1); untuk y = "
        "2(x − 1)² + 3 titik kuncinya (1, 3) dengan titik cabang (0, 5) dan (2, 5).",
        "Pertama tentukan titik kunci fungsi dasar yaitu (0, 0) untuk nilai mutlak, lalu terapkan "
        "daftar transformasi pada titik itu sehingga menjadi (1, 3), kemudian hitung satu titik pada "
        "tiap cabang yaitu −2|0 − 1| + 3 = 1 dan −2|2 − 1| + 3 = 1, selanjutnya tandai ketiga titik "
        "itu pada bidang, dan simpulkan bahwa kurva tinggal dihubungkan melalui titik yang sudah "
        "tertandai",
        "Contoh: Contoh pertama menandai titik (1, 3), (0, 1), dan (2, 1) untuk y = −2|x − 1| + 3 "
        "yang berlaku untuk x real sebelum kedua ruasnya dilukis; contoh kedua menandai titik (1, 3), "
        "(0, 5), dan (3, 11) untuk y = 2(x − 1)² + 3 yang berlaku untuk x real sebelum parabolanya "
        "dilukis. Latihan: tandai tiga titik kunci y = 2(x + 1)² − 3 sebelum melukisnya.",
        "Titik kunci yang ditandai berupa titik terendah, titik sudut, dan titik awal, sedangkan "
        "titik potong sumbu kedua ditandai sesudahnya sebagai penguji kedudukan kurva. Fungsi dasar "
        "mempunyai titik kunci tunggal yang dikenal, sedangkan titik kunci sebuah gelombang berupa "
        "puncak dan lembah pertamanya tidak dibahas di sini karena tuntas di: Bab 14 buku ini pada "
        "transformasi grafik trigonometri.",
        "Titik kunci sebagai penentu besar tiap transformasi dikerjakan di Bab 15 buku ini dari arah "
        "gambar ke rumus, sedangkan penulisan nilai mutlak sebagai aturan sepotong yang memberi dua "
        "ruas dari titik sudutnya diberikan di Buku 01 Bab 18",
        "Melukis kurva lebih dulu lalu menempatkan titik kuncinya mengikuti gambar yang sudah "
        "terlanjur digambar; hanya menandai titik kunci tanpa titik cabang sehingga arah bukaan kurva "
        "ditebak; menandai titik cabang yang belum ditransformasikan dengan seluruh langkah pada "
        "daftar",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 sketsa dari rumus.",
    ),
    s(
        "Memeriksa sebuah sketsa dengan beberapa titik uji terpilih",
        "Melatih memeriksa sebuah sketsa dengan beberapa titik uji terpilih, yaitu titik yang tidak "
        "dipakai menandai kurva, untuk memastikan bahwa rumus dan gambar benar-benar menyatakan "
        "fungsi yang sama",
        [
            "Pemilihan titik uji pada tiap cabang dan pada titik potong sumbu",
            "Perhitungan nilai rumus pada titik itu",
            "Pembandingan dengan ketinggian gambar",
            "Jenis perbaikan yang ditunjuk oleh letak titik yang meleset",
        ],
        "Titik uji sebuah sketsa adalah titik yang dipilih sesudah sketsa selesai dan tidak dipakai "
        "saat menandainya, dan sketsa dinyatakan lulus bila ketinggian gambar pada titik uji sama "
        "dengan nilai rumus di titik itu. sketsa y = −2|x − 1| + 3 diuji pada x = 3 yang memberi "
        "−2(2) + 3 = −1 dan pada x = −1 yang memberi −1 juga; sketsa y = 2(x − 1)² + 3 diuji pada x = "
        "3 yang memberi 11 dan pada x = −1 yang memberi 11.",
        "Pertama pilih titik uji yang tidak dipakai menandai yaitu x = 3 dan x = −1, lalu hitung "
        "nilai rumusnya yaitu −2|3 − 1| + 3 = −1 dan −2|−1 − 1| + 3 = −1, kemudian bandingkan dengan "
        "ketinggian sketsa pada kedua masukan itu, selanjutnya periksa bahwa kedua hasil sama dengan "
        "gambar, dan simpulkan bahwa sketsa lulus dua pengujian pada dua cabang berbeda",
        "Contoh: Contoh pertama menguji sketsa y = −2|x − 1| + 3 yang berlaku untuk x real pada x = 3 "
        "dan memperoleh −1 yang sama dengan gambarnya; contoh kedua menguji sketsa parabola y = 2(x − "
        "1)² + 3 yang berlaku untuk x real pada x = −1 dan memperoleh 11 yang sama dengan gambarnya. "
        "Latihan: uji sketsa y = 2(x + 1)² − 3 pada x = 0 dan bandingkan dengan hitungan.",
        "Pemeriksaan memakai dua sampai tiga titik uji yang nilainya bulat, sedangkan titik uji yang "
        "meleset karena ketelitian menggambar dibedakan dari yang meleset karena transformasi salah "
        "dengan memeriksa titik kedua. Sketsa yang diperiksa berasal dari rumus yang dinyatakan "
        "dengan jelas, sedangkan menguji aturan yang disusun dari sebuah gambar pada titik yang tidak "
        "dipakai tidak dibahas di sini karena tuntas di: Bab 15 buku ini pada pembangunan persamaan "
        "dari grafik.",
        "Menguji aturan yang diperoleh dari sebuah gambar pada titik yang tidak dipakai dikerjakan di "
        "Bab 15 buku ini, sedangkan galat penyederhanaan yang mengubah bentuk sebuah grafik beserta "
        "syarat domainnya diberikan di Buku 01 Bab 7",
        "Memeriksa sketsa pada titik kunci dan titik cabang yang memang dipakai menandainya sehingga "
        "pengujian tidak menguji apa pun; menerima sketsa yang lulus pada satu cabang tanpa menguji "
        "cabang lainnya; menyalahkan skala ketika satu titik meleset padahal pergeserannya yang salah "
        "tempat",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 sketsa dari rumus.",
    ),
    s(
        "Kasus batas: rumus yang fungsi dasarnya tersamar oleh sebuah faktor sekutu",
        "Menghadirkan rumus yang fungsi dasarnya tersamar oleh sebuah faktor sekutu, yaitu bentuk "
        "pecahan yang sesudah disederhanakan ternyata adalah garis lurus dengan satu lubang sehingga "
        "sketsa yang benar bergantung pada syarat yang menyertainya",
        [
            "Pemfaktoran pembilang yang memuat faktor yang sama dengan penyebut",
            "Penyederhanaan dengan mencatat masukan yang dikecualikan",
            "Pengenalan garis sebagai fungsi dasar hasil penyederhanaan",
            "Penandaan lubang pada sketsa garis itu",
        ],
        "Faktor sekutu adalah faktor yang sama pada pembilang dan penyebut sebuah pecahan yang dapat "
        "dicoret hanya dengan mencatat masukan yang membuat faktor itu nol sebagai masukan yang "
        "dikecualikan. hasil penyederhanaan pecahan itu adalah garis y = x + 1 yang hanya berlaku "
        "untuk x ≠ 1; garis tersebut melalui (0, 1) dan (2, 3) serta berlubang pada (1, 2); faktor "
        "sekutunya x − 1 yang bernilai nol pada x = 1.",
        "Pertama faktorkan pembilangnya yaitu x² − 1 = (x − 1)(x + 1), lalu coret faktor sekutu x − 1 "
        "sambil mencatat syarat x ≠ 1, kemudian kenali fungsi dasar hasil penyederhanaan yaitu garis "
        "y = x + 1, selanjutnya tandai titik kuncinya (0, 1) dan lubangnya (1, 2), dan simpulkan "
        "bahwa sketsa yang benar adalah garis berlubang dan bukan garis utuh",
        "Contoh: Contoh pertama membuat sketsa (x² − 1) dibagi (x − 1) yang berlaku untuk x ≠ 1 "
        "sebagai garis melalui (0, 1) dengan lubang pada (1, 2); contoh kedua membuat sketsa (x² − 9) "
        "dibagi (x − 3) yang berlaku untuk x ≠ 3 sebagai garis y = x + 3 dengan lubang pada (3, 6) "
        "dan nilai 3 pada x = 0. Latihan: sketsa f(x) = (x² − 4)/(x − 2) beserta lubangnya.",
        "Faktor sekutu yang dibahas berupa faktor linear tunggal, sedangkan fungsi rasional dengan "
        "penyebut kuadrat dan asimtot formal dinyatakan berada di luar wilayah buku ini. Penyebut "
        "aturan tidak nol pada masukan yang digambar selain pada titik sekutunya, sedangkan fungsi "
        "rasional dan titik lubang terhapuskan beserta faktor sekutunya tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 21.",
        "Menandai lubang dan loncatan pada sebuah grafik dikerjakan di Bab 18 buku ini, sedangkan "
        "faktor sekutu dan titik lubang terhapuskan pada fungsi rasional diberikan di Buku 01 Bab 21",
        "Mencoret faktor sekutu tanpa mencatat syaratnya sehingga sketsa kehilangan lubangnya; "
        "menganggap hasil penyederhanaan adalah fungsi dasar kuadrat karena pembilang asal berpangkat "
        "dua; menandai lubang pada masukan yang membuat pembilang nol dan bukan pada masukan yang "
        "membuat penyebut nol",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 sketsa dari rumus.",
    ),
)

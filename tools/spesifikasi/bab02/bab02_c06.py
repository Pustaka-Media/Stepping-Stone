# -*- coding: utf-8 -*-
"""bab02_c06.py — Bab 6 Buku 02: Simetri grafik dan pembacaan bentuk tangga."""

from _umum import bab, s

BAB = bab(
    "Simetri grafik dan pembacaan bentuk tangga",
    "Simetri sebuah kurva terhadap sumbu tegak, terhadap titik asal, dan terhadap garis tegak "
    "lain dipakai sebagai alat menghemat pekerjaan melukis, karena separuh kurva menentukan "
    "separuh sisanya, dan pembaca dilatih mengenali simetri itu dari gambar, mencerminkan separuh "
    "kurva yang sudah dilukis, dan membaca tinggi serta letak tiap anak tangga pada sebuah grafik "
    "tangga, dan sumbu lipat yang bukan sumbu koordinat dihadirkan sebagai kasus batas yang "
    "garisnya wajib dicari dari pasangan titiknya. Uji aljabar sifat genap dan ganjil beserta "
    "periodisitas tuntas di Buku 01 Bab 14.",
    s(
        "Simetri terhadap sumbu tegak dan cara mengenalinya dari gambar",
        "Melatih mengenali simetri sebuah kurva terhadap sumbu tegak langsung dari gambarnya, yaitu "
        "keadaan ketika separuh kiri kurva adalah cermin separuh kanannya sehingga satu separuh "
        "menentukan separuh lainnya",
        [
            "Uji lipat pada gambar terhadap sumbu tegak",
            "Pasangan titik cermin yang tingginya sama",
            "Syarat nilai yang sama pada masukan berlawanan tanda",
            "Beda antara simetri gambar dengan kebetulan bentuk yang mirip",
        ],
        "Kurva simetris terhadap sumbu tegak adalah kurva yang berimpit dengan dirinya sendiri "
        "sesudah dicerminkan pada sumbu itu, sehingga tiap titik pada kurva mempunyai pasangan cermin "
        "dengan tinggi yang sama. y = x² − 4 memberi nilai −3 pada x = −1 dan pada x = 1; nilai −4 "
        "pada x = 0; nilai 0 pada x = −2 dan pada x = 2; pasangan cerminnya (−1, −3) dan (1, −3).",
        "Pertama pilih beberapa masukan berlawanan tanda yaitu −2, −1, 1, dan 2, lalu hitung nilainya "
        "dengan y = x² − 4 sehingga y(−2) = 0, y(−1) = −3, y(1) = −3, dan y(2) = 0, kemudian "
        "bandingkan tiap pasangan dan catat bahwa tingginya selalu sama, selanjutnya nyatakan "
        "pasangan titiknya sebagai cermin terhadap sumbu tegak, dan simpulkan bahwa separuh kanan "
        "kurva menentukan separuh kirinya",
        "Contoh: Contoh pertama menguji y = x² − 4 pada x dari −2 sampai 2 yang berlaku untuk x real "
        "dan menemukan pasangan nilai yang sama pada masukan berlawanan tanda; contoh kedua menguji y "
        "= x² + 3x pada x = −1 yang memberi −2 dan pada x = 1 yang memberi 4 yang berlaku untuk x "
        "real, sehingga kurva kedua dinyatakan tidak simetris terhadap sumbu tegak. Latihan: uji "
        "apakah y = x⁴ − 2x² simetris terhadap sumbu tegak dengan memeriksa y(−x).",
        "Pengenalan dilakukan pada parabola dan kurva nilai mutlak yang sudah dikenal, sedangkan uji "
        "aljabar ke-genap-an sebuah aturan tidak diulang karena sudah tuntas di buku prasyarat. Kurva "
        "yang diuji digambar pada selang yang simetris terhadap sumbu tegak, sedangkan uji aljabar "
        "sifat genap dan ganjil sebuah fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 14.",
        "Sifat genap sebuah fungsi sebagai uji aljabar bagi simetri ini diberikan di Buku 01 Bab 14, "
        "sedangkan pencerminan terhadap sumbu tegak sebagai sebuah transformasi yang didefinisikan "
        "pada Bab 13 buku ini",
        "Menyatakan sebuah kurva simetris hanya karena bentuknya tampak seimbang tanpa memeriksa satu "
        "pasangan titik pun; membandingkan nilai pada masukan yang tidak berlawanan tanda sehingga "
        "kesimpulan simetrinya tidak berdasar; menganggap titik terendah kurva otomatis terletak pada "
        "sumbu tegak tanpa memeriksa pasangan cerminnya",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.2 simetri grafik.",
    ),
    s(
        "Simetri terhadap titik asal dan akibatnya pada separuh kurva",
        "Melatih mengenali simetri terhadap titik asal, yaitu keadaan ketika kurva yang diputar "
        "setengah putaran mengelilingi titik asal berimpit dengan kurva semula sehingga tanda masukan "
        "dan keluaran sama-sama berbalik",
        [
            "Uji putar pada gambar terhadap titik asal",
            "Pasangan titik yang berlawanan tanda pada kedua koordinatnya",
            "Syarat nilai berlawanan pada masukan berlawanan",
            "Bedanya dengan simetri terhadap sumbu tegak",
        ],
        "Kurva simetris terhadap titik asal adalah kurva yang berimpit dengan dirinya sesudah diputar "
        "180 derajat mengelilingi titik asal, sehingga tiap titik (x, y) pada kurva disertai titik "
        "(−x, −y) yang juga pada kurva. y = x³ memberi −8 pada x = −2, −1 pada x = −1, 0 pada x = 0, "
        "1 pada x = 1, dan 8 pada x = 2; pasangan berlawanan tandanya (−2, −8) dan (2, 8).",
        "Pertama hitung nilai pada masukan berlawanan tanda dengan y = x³ yaitu y(−2) = −8, y(−1) = "
        "−1, y(1) = 1, dan y(2) = 8, lalu periksa bahwa tiap nilai berbalik tanda bersamaan dengan "
        "baliknya tanda masukan, kemudian nyatakan pasangan titiknya sebagai pasangan putar terhadap "
        "titik asal, selanjutnya bedakan hasilnya dengan uji sumbu tegak yang menuntut tinggi yang "
        "sama, dan simpulkan jenis simetri yang dimiliki kurva itu",
        "Contoh: Contoh pertama menguji y = x³ pada x dari −2 sampai 2 yang berlaku untuk x real dan "
        "menemukan nilai yang berbalik tanda pada masukan berlawanan; contoh kedua menguji y = x³ + 1 "
        "pada x = −1 yang memberi 0 dan pada x = 1 yang memberi 2 yang berlaku untuk x real, sehingga "
        "pergeseran tegak sebesar 1 itu merusak simetri terhadap titik asal. Latihan: uji apakah y = "
        "x⁵ − x simetris terhadap titik asal dengan memeriksa y(−x).",
        "Pengenalan dilakukan pada kurva pangkat tiga dan garis lurus lewat titik asal, sedangkan "
        "akibat simetri titik asal pada integral atau luas tidak dibicarakan sama sekali di buku ini. "
        "Kurva yang diuji melalui titik asal dan digambar pada selang yang simetris, sedangkan uji "
        "aljabar sifat ganjil sebuah fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 14.",
        "Sifat ganjil sebuah fungsi sebagai uji aljabar bagi simetri ini diberikan di Buku 01 Bab 14, "
        "sedangkan nilai mutlak pada masukan yang melipat kurva ke satu sisi yang didefinisikan pada "
        "Bab 13 buku ini",
        "Menyamakan simetri titik asal dengan simetri sumbu tegak karena keduanya memakai masukan "
        "berlawanan tanda; memeriksa balik tanda masukan saja tanpa memeriksa balik tanda "
        "keluarannya; menyatakan kurva yang tidak melalui titik asal tetap dapat simetris terhadap "
        "titik asal tanpa memeriksa pasangan titiknya",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.2 simetri grafik.",
    ),
    s(
        "Melukis separuh kurva lalu mencerminkannya dengan bantuan simetri",
        "Menghemat pekerjaan melukis dengan menggambar separuh kurva saja lalu memperoleh separuh "
        "lainnya dari simetri yang sudah dikenali, lengkap dengan pemeriksaan satu titik cermin "
        "sebagai penguji kebenaran lipatan itu",
        [
            "Pemilihan separuh yang digambar lebih dulu",
            "Langkah mencerminkan titik demi titik terhadap sumbu simetrinya",
            "Penandaan titik pada sumbu simetri yang tidak berpindah",
            "Pemeriksaan silang satu titik hasil cerminan",
        ],
        "Separuh kurva adalah bagian kurva pada satu sisi sumbu simetri, dan separuh cerminnya adalah "
        "bayangan bagian itu pada sisi lain, sehingga kurva utuh adalah gabungan separuh asal, "
        "separuh cermin, dan titik pada sumbunya. separuh kanan y = x² − 4 pada 0 ≤ x ≤ 2 memuat (0, "
        "−4), (1, −3), dan (2, 0); cerminnya memuat (−1, −3) dan (−2, 0); titik (0, −4) terletak pada "
        "sumbu simetri.",
        "Pertama hitung separuh kanan pada x = 0, 1, dan 2 sehingga diperoleh −4, −3, dan 0, lalu "
        "cerminkan tiap titik dengan membalik tanda koordinat pertamanya sehingga (1, −3) menjadi "
        "(−1, −3) dan (2, 0) menjadi (−2, 0), kemudian gambar kedua separuh dalam satu bidang, "
        "selanjutnya uji satu titik cermin dengan aturan asalnya yaitu (−1)² − 4 = −3, dan simpulkan "
        "bahwa kurva utuh diperoleh tanpa menghitung separuh kiri",
        "Contoh: Contoh pertama melukis y = x² − 4 pada selang −2 sampai 2 yang berlaku untuk x real "
        "dari separuh kanan (0, −4), (1, −3), dan (2, 0) beserta cerminnya; contoh kedua melukis y = "
        "|x| − 1 pada selang −3 sampai 3 yang berlaku untuk x real dari separuh kanan (0, −1), (1, "
        "0), dan (3, 2) beserta cerminnya (−3, 2). Latihan: lukis separuh kanan y = x² − 9 pada [0, "
        "3] lalu cerminkan untuk memperoleh seluruh kurvanya.",
        "Pelukisan dikerjakan pada kurva yang simetrinya sudah dipastikan oleh dua subbab sebelumnya, "
        "dan separuh yang digambar berasal dari tabel kecil berisi empat sampai lima titik. Simetri "
        "kurva sudah dipastikan lebih dulu dan sumbu simetrinya adalah sumbu tegak, sedangkan melukis "
        "kurva yang sumbu simetrinya bukan sumbu tegak tidak dibahas di sini karena tuntas di: Subbab "
        "E di bab ini pada kasus batas garis tegak lain.",
        "Simetri terhadap sumbu tegak yang menjadi dasar pelukisan ini dikerjakan di Subbab A di bab "
        "ini, sedangkan bentuk parabola beserta titik baliknya yang menjadi contoh utama pelukisan "
        "diberikan di Buku 01 Bab 9",
        "Mencerminkan titik dengan membalik tanda koordinat keduanya sehingga hasilnya adalah cermin "
        "titik asal dan bukan cermin sumbu tegak; menggambar ulang separuh kiri dari tabel baru "
        "padahal simetrinya sudah memberi separuh itu secara cuma-cuma; melupakan titik yang terletak "
        "pada sumbu simetri sehingga kurva tampak terputus di tengah",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.2 simetri grafik.",
    ),
    s(
        "Membaca tinggi dan letak anak tangga pada sebuah grafik tangga",
        "Melatih membaca sebuah grafik tangga dari tinggi tiap anak tangganya dan letak lompatan di "
        "antara anak tangga itu, termasuk menentukan nilai pada masukan yang tepat berada pada sebuah "
        "lompatan",
        [
            "Pembacaan tinggi anak tangga sebagai nilai fungsi pada satu selang satuan",
            "Letak lompatan pada bilangan bulat",
            "Keikutsertaan ujung kiri tiap anak tangga",
            "Penulisan domain serta range yang terbaca dari bentuk tangganya",
        ],
        "Anak tangga adalah ruas datar sebuah grafik tangga yang tingginya tetap pada satu selang, "
        "sedangkan lompatan adalah kenaikan tegak yang terjadi tepat pada batas selang itu dan bukan "
        "bagian dari grafiknya. anak tangga y = 0 pada 0 ≤ x < 1; y = 1 pada 1 ≤ x < 2; y = 2 pada 2 "
        "≤ x < 3; tinggi pada x = 1,5 adalah 1; nilai pada x = 2 adalah 2 dan bukan 1.",
        "Pertama baca tinggi anak tangga yang memuat masukan yang ditanyakan sehingga x = 1,5 memberi "
        "tinggi 1, lalu periksa keikutsertaan ujung kiri anak tangga berikutnya sehingga x = 2 "
        "memberi nilai 2, kemudian daftar seluruh tinggi yang muncul pada selang gambar yaitu 0, 1, "
        "dan 2 sebagai range terbaca, selanjutnya nyatakan domainnya sebagai selang gambar yang utuh, "
        "dan simpulkan bahwa range sebuah grafik tangga berupa himpunan bilangan bulat terpisah",
        "Contoh: Contoh pertama membaca grafik lantai pada selang 0 sampai 3 yang berlaku untuk x "
        "real dan menyatakan nilai 1 pada x = 1,5 serta nilai 2 pada x = 2; contoh kedua membaca "
        "tarif parkir bertingkat 4000 untuk jam pertama dan naik 4000 tiap jam berikutnya yang "
        "berlaku untuk lama parkir positif, sehingga lama 2,5 jam terbaca pada anak tangga ketiga "
        "yaitu 12000. Latihan: baca nilai grafik lantai pada x = 1,5, x = 2, dan x = 2,9.",
        "Grafik tangga yang dibaca berasal dari fungsi lantai pada selang terbatas, sedangkan fungsi "
        "langit-langit dan pembulatan ke bulat terdekat hanya disebut sebagai pembanding bentuk tanpa "
        "digambar ulang. Grafik tangga yang dibaca mempunyai anak tangga berlebar sama dan lompatan "
        "sebesar satu satuan, sedangkan penentuan aturan lantai dari sebuah gambar tangga tidak "
        "dibahas di sini karena tuntas di: Bab 5 buku ini pada fungsi lantai.",
        "Fungsi lantai sebagai aturan sepotong dengan tak hingga bagian dikerjakan di Bab 5 buku ini, "
        "sedangkan pengertian range sebagai himpunan nilai yang tercapai diberikan di Buku 01 Bab 11",
        "Membaca nilai pada sebuah lompatan dari anak tangga sebelah kiri padahal ujung kirinya yang "
        "penuh adalah anak tangga sebelah kanan; menganggap ruas tegak penghubung dua anak tangga "
        "sebagai bagian grafik sehingga satu masukan tampak mempunyai banyak nilai; menyatakan range "
        "grafik tangga sebagai sebuah selang menerus padahal yang tercapai hanya bilangan bulat "
        "tertentu",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.2 simetri grafik.",
    ),
    s(
        "Kasus batas: kurva yang simetris terhadap garis tegak yang bukan sumbu",
        "Menguji batas alat simetri dengan menghadirkan kurva yang simetris terhadap sebuah garis "
        "tegak yang bukan sumbu koordinat, sehingga sumbu lipatnya wajib dicari dari pasangan "
        "titiknya dan bukan dibaca dari sumbu yang tersedia",
        [
            "Penentuan garis lipat dari titik tengah pasangan titik yang tingginya sama",
            "Pencerminan terhadap garis tegak x sama dengan sebuah konstanta",
            "Akibatnya pada separuh kurva yang digambar",
            "Syarat dua titik cukup untuk menebak garis lipatnya",
        ],
        "Garis lipat sebuah kurva adalah garis tegak tempat kurva berimpit dengan cerminnya, dan "
        "garis itu adalah garis bagi tegak lurus bagi ruas yang menghubungkan dua titik cermin mana "
        "pun pada kurva. y = (x − 2)² memberi 4 pada x = 0, 1 pada x = 1, 0 pada x = 2, 1 pada x = 3, "
        "dan 4 pada x = 4; garis lipatnya x = 2; pasangan cerminnya (1, 1) dan (3, 1).",
        "Pertama cari dua titik yang tingginya sama yaitu (1, 1) dan (3, 1), lalu ambil titik tengah "
        "masukan keduanya sehingga (1 + 3) dibagi 2 = 2 dan garis lipatnya adalah x = 2, kemudian "
        "cerminkan titik (4, 4) terhadap garis itu menjadi (0, 4), selanjutnya uji hasil cermin "
        "dengan aturannya yaitu (0 − 2)² = 4, dan simpulkan bahwa sumbu lipat sebuah kurva tidak "
        "harus berimpit dengan sumbu koordinat",
        "Contoh: Contoh pertama menentukan garis lipat y = (x − 2)² dari pasangan (1, 1) dan (3, 1) "
        "yang berlaku untuk x real sehingga garisnya adalah x = 2; contoh kedua menentukan garis "
        "lipat kurva bertitik terendah (5, −1) yang berlaku untuk masukan di sekitar 5 dan memperoleh "
        "x = 5 lalu memeriksa pasangan (4, 0) dan (6, 0). Latihan: tentukan garis lipat grafik y = (x "
        "− 3)² dari pasangan (2, 1) dan (4, 1).",
        "Garis lipat yang dibahas berbentuk x sama dengan bilangan bulat atau setengah bulat, dan "
        "penentuan garis lipat dari rumus kuadrat lewat melengkapkan kuadrat tidak dikerjakan di "
        "subbab ini. Kurva yang dibahas mempunyai tepat satu garis lipat tegak, sedangkan simetri "
        "sebuah kurva terhadap garis miring tidak dibahas di sini karena tuntas di: Buku 01 Bab 9 "
        "pada kurva irisan kerucut.",
        "Pergeseran mendatar yang menjelaskan mengapa garis lipat parabola berpindah dari sumbu tegak "
        "yang didefinisikan pada Bab 8 buku ini, sedangkan bentuk parabola beserta titik baliknya "
        "diberikan di Buku 01 Bab 9",
        "Menganggap setiap parabola simetris terhadap sumbu tegak koordinat sehingga separuh "
        "cerminnya dilukis pada tempat yang salah; menentukan garis lipat dari satu titik saja "
        "padahal satu titik tidak menentukan cermin mana pun; mencerminkan titik terhadap garis lipat "
        "dengan membalik tanda koordinat pertama tanpa mengukur jaraknya ke garis itu",
        "Marecek dkk., *Prealgebra 2e*, OpenStax (2020), §3.2 simetri grafik.",
    ),
)

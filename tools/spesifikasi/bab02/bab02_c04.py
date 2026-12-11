# -*- coding: utf-8 -*-
"""bab02_c04.py — Bab 4 Buku 02: Empat representasi fungsi dan perpindahan antar-representasi."""

from _umum import bab, s

BAB = bab(
    "Empat representasi fungsi dan perpindahan antar-representasi",
    "Sebuah fungsi disajikan dalam empat wajah, yaitu rumus, tabel, grafik, dan uraian kata, dan "
    "bab ini melatih perpindahan antar-wajah itu beserta kesadaran tentang informasi yang hilang "
    "pada tiap perpindahan, dan pembaca dilatih mengubah tabel menjadi sketsa, mengubah uraian "
    "kata menjadi aturan hitung, dan memilih wajah yang paling hemat untuk sebuah pertanyaan "
    "tertentu, dan kasus batasnya memperlihatkan bahwa satu tabel berhingga dapat diwakili oleh "
    "dua rumus yang berbeda di luar baris-barisnya. Penyusunan fungsi model dari kendala geometri "
    "atau fisis tuntas di Buku 01 Bab 24.",
    s(
        "Rumus, tabel, grafik, dan uraian kata sebagai empat wajah satu fungsi",
        "Menegaskan bahwa satu fungsi dapat disajikan sebagai rumus, tabel, grafik, dan uraian kata, "
        "dan bahwa keempat penyajian itu menyimpan informasi yang tidak sama sehingga pilihan "
        "penyajian ikut menentukan apa yang dapat dibaca daripadanya",
        [
            "Keempat penyajian sebuah fungsi beserta contoh pasangan yang saling menerjemahkan",
            "Informasi yang tersedia pada tiap penyajian",
            "Syarat agar sebuah tabel benar-benar mewakili fungsi yang sama dengan rumus yang dinyatakan",
        ],
        "Representasi adalah penyajian sebuah fungsi dalam satu bentuk tertentu, yaitu rumus yang "
        "memberi aturan hitung, tabel yang memberi daftar pasangan, grafik yang memberi himpunan "
        "titik, dan uraian kata yang memberi aturan dalam bahasa sehari-hari. rumusnya f(x) = x² − "
        "2x; tabelnya daftar pasangan (x, f(x)) yaitu (0, 0), (1, −1), dan (2, 0); grafiknya himpunan "
        "titik dengan y = x² − 2x; uraian katanya menyatakan keluaran sebagai hasil kali masukan "
        "dengan selisih masukan dan dua.",
        "Pertama tulis rumusnya sebagai f(x) = x² − 2x = x(x − 2), lalu daftar nilainya pada x = 0 "
        "yang memberi f(0) = 0, pada x = 1 yang memberi f(1) = −1, dan pada x = 2 yang memberi f(2) = "
        "0, kemudian plot ketiga pasangan itu sebagai titik pada bidang, selanjutnya hubungkan "
        "titik-titiknya mengikuti bentuk yang dinyatakan rumusnya, dan simpulkan bahwa uraian kata "
        "tentang hasil kali masukan dengan selisih masukan dan dua menyatakan aturan yang sama",
        "Contoh: Contoh pertama menerjemahkan rumus f(x) = x² − 2x yang berlaku untuk setiap x real "
        "menjadi tabel pada x = −1, 0, 1, 2, dan 3 dengan nilai 3, 0, −1, 0, dan 3; contoh kedua "
        "menerjemahkan uraian kata tentang jarak sebuah titik dari angka empat menjadi aturan h(x) = "
        "|x − 4| yang berlaku untuk x real dengan h(1) = 3, h(4) = 0, dan h(7) = 3. Latihan: ubah "
        "rumus f(x) = x² + 1 menjadi tabel pada x = −2, −1, 0, 1, dan 2.",
        "Penerjemahan dikerjakan pada fungsi kuadrat sederhana dan fungsi nilai mutlak tanpa "
        "menurunkan sifat baru dari gambarnya, dan keabsahan sebuah kurva sebagai grafik fungsi tidak "
        "diuji ulang di subbab ini. Fungsi yang dipakai polinomial derajat dua dengan koefisien "
        "bulat, sedangkan keabsahan sebuah kurva sebagai grafik sebuah fungsi tidak dibahas di sini "
        "karena tuntas di: Buku 01 Bab 12 pada uji garis tegak.",
        "Penafsiran sebuah fungsi sebagai himpunan titik pada bidang dikerjakan di Bab 1 buku ini, "
        "sedangkan pengertian pemetaan beserta domain dan range sebagai bahan yang diterjemahkan di "
        "sini diberikan di Buku 01 Bab 11",
        "Menganggap tabel dan rumus selalu memuat informasi yang sama padahal tabel hanya memuat "
        "contoh masukan yang terpilih; menganggap grafik sebagai satu-satunya penyajian yang sah "
        "sehingga uraian kata diperlakukan bukan sebagai fungsi; membaca nilai di antara dua baris "
        "tabel seolah-olah nilai itu tertulis padanya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 empat representasi fungsi.",
    ),
    s(
        "Dari tabel ke sketsa dan informasi yang hilang di antaranya",
        "Menyadari bahwa sebuah sketsa yang dibangun dari tabel hanya mewarisi informasi yang ada "
        "pada baris-barisnya, sehingga bentuk kurva di antara dua baris adalah tambahan pembaca dan "
        "bukan isi tabel yang digambarkannya",
        [
            "Langkah menggambar titik dari baris sebuah tabel",
            "Cara menghubungkan titik-titik itu menjadi sketsa",
            "Jenis informasi yang hilang ketika jarak antarbaris lebar",
            "Cara menandai bagian sketsa yang statusnya dugaan pembaca",
        ],
        "Informasi yang hilang adalah sifat fungsi pada masukan yang tidak terdaftar di tabel, "
        "misalnya letak titik balik dan tanda fungsi di antara dua baris, sehingga sketsa yang "
        "menggambarkannya memuat dugaan pembaca dan bukan catatan tabelnya. tabel T berbaris (0, 0), "
        "(2, 0), dan (4, 8) untuk f(x) = x² − 2x; titik balik minimumnya (1, −1) tidak termasuk T; "
        "sketsa yang dibangun dari T ditulis S dan berbeda dari grafik penuh yang memuat setiap "
        "pasangan dengan y = x² − 2x.",
        "Pertama plot setiap baris tabel sebagai titik yaitu (0, 0), (2, 0), dan (4, 8), lalu periksa "
        "apakah ada ciri yang terlewat di antara dua baris dengan menghitung f(1) = 1 − 2 = −1, "
        "kemudian bandingkan nilai terkecil pada tabel yaitu 0 dengan nilai hitungan −1 sehingga "
        "selisihnya satu satuan di bawah tabel, selanjutnya gambar sketsa yang lewat ketiga titik itu "
        "dan tandai bagian antara x = 0 dan x = 2 sebagai dugaan, dan simpulkan informasi apa yang "
        "tidak dijamin oleh tabelnya",
        "Contoh: Contoh pertama memakai tabel berbaris (0, 0), (2, 0), dan (4, 8) dari f(x) = x² − 2x "
        "yang berlaku untuk x pada selang 0 sampai 4 dan menunjukkan titik balik minimum (1, −1) "
        "tidak terbaca dari barisnya; contoh kedua memakai tabel tiga baris untuk h(x) = |x − 4| pada "
        "x = 1, 4, dan 7 dengan nilai 3, 0, dan 3 yang berlaku untuk x real, dan menunjukkan patahan "
        "di x = 4 tetap terbaca karena ada baris tepat di titik itu. Latihan: susun sketsa dari tabel "
        "(0, 1), (1, 3), (2, 5) lalu sebut informasi yang hilang di antara titik-titik itu.",
        "Sketsa digambar dari tabel berjarak sama dengan tiga sampai lima baris dan tidak ada "
        "penurunan batas galat interpolasi di sini, karena penaksiran galat sebuah bacaan sudah "
        "dikerjakan pada bab sebelumnya. Tabel yang dipakai memuat masukan berjarak sama dan "
        "fungsinya tidak meloncat pada selang yang digambar, sedangkan pembuktian kekontinuan sebuah "
        "fungsi pada satu titik tidak dibahas di sini karena tuntas di: Buku 03 Bab 9.",
        "Perkiraan nilai di antara dua tanda pada sebuah sumbu dikerjakan di Bab 2 buku ini, "
        "sedangkan bentuk sebuah kurva polinomial di sekitar akarnya dan di ujung-ujungnya dijelaskan "
        "di Buku 01 Bab 20",
        "Menghubungkan dua baris tabel dengan garis lurus tanpa memeriksa apakah fungsinya memang "
        "berpangkat satu di antaranya; menyajikan sketsa dari tabel sebagai grafik yang pasti tanpa "
        "menandai bagian yang merupakan dugaan; menyimpulkan nilai terkecil sebuah fungsi hanya dari "
        "nilai terkecil yang kebetulan terdaftar pada tabelnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 empat representasi fungsi.",
    ),
    s(
        "Dari uraian kata ke aturan hitung lalu ke gambarnya",
        "Melatih penerjemahan sebuah uraian kata menjadi aturan hitung yang eksplisit lalu menjadi "
        "gambar, dan memeriksa bahwa ketiga bentuk itu menyatakan fungsi yang sama pada setiap "
        "masukan yang diuji bersama",
        [
            "Ciri kata yang menandakan sebuah operasi",
            "Urutan menerjemahkan kalimat menjadi rumus",
            "Pemilihan domain yang sesuai dengan uraiannya",
            "Pemeriksaan silang antara rumus, tabel kecil",
            "Sketsa yang dihasilkannya",
        ],
        "Uraian kata adalah pernyataan bahasa sehari-hari yang menentukan aturan sebuah fungsi tanpa "
        "menyebut lambangnya, dan menerjemahkannya berarti memilih lambang masukan, operasi, serta "
        "domain yang membuat kalimat itu benar untuk tiap kasus yang dimaksud. kalimat tentang "
        "keluaran yang selalu tiga lebihnya dari dua kali masukan ditulis g(x) = 2x + 3; kalimat "
        "tentang jarak dari angka empat ditulis h(x) = |x − 4| dengan h(4) = 0 dan h(2,5) = 1,5.",
        "Pertama tandai besaran yang menjadi masukan dan besaran yang menjadi keluaran pada "
        "uraiannya, lalu terjemahkan tiap kata operasi menjadi lambang sehingga dua kali masukan "
        "menjadi 2x dan tiga lebihnya menjadi tambah 3 dengan hasil g(x) = 2x + 3, kemudian hitung "
        "tiga nilai contoh yaitu g(−2) = −1, g(0) = 3, dan g(2) = 7, selanjutnya plot ketiganya lalu "
        "tarik garis karena aturannya berpangkat satu, dan simpulkan bahwa gambar itu mewarisi domain "
        "yang disebut uraiannya",
        "Contoh: Contoh pertama menerjemahkan uraian tentang jarak sebuah titik pada garis bilangan "
        "dari angka empat menjadi h(x) = |x − 4| yang berlaku untuk setiap x real dengan h(1) = 3, "
        "h(4) = 0, dan h(7) = 3 sehingga gambarnya berbentuk huruf V dengan titik terendah di (4, 0); "
        "contoh kedua menerjemahkan uraian tentang keluaran yang selalu tiga lebihnya dari dua kali "
        "masukan menjadi g(x) = 2x + 3 yang berlaku untuk x real dengan g(−1) = 1 dan g(2) = 7. "
        "Latihan: terjemahkan uraian jarak sebuah titik dari angka 5 pada garis bilangan menjadi "
        "rumus, lalu gambarkan.",
        "Uraian yang diterjemahkan bersifat aljabar dan geometris sederhana, sedangkan penyusunan "
        "sebuah fungsi dari kendala luas atau volume tidak dikerjakan di subbab ini karena bentuk itu "
        "adalah pemodelan yang sudah tuntas di tempat lain. Uraian kata yang dipakai menyatakan satu "
        "aturan tunggal untuk seluruh domainnya, sedangkan penyusunan sebuah fungsi model dari "
        "kendala geometri dan fisis tidak dibahas di sini karena tuntas di: Buku 01 Bab 24.",
        "Empat wajah satu fungsi yang menjadi tempat penerjemahan ini didaftar di Subbab A di bab "
        "ini, sedangkan arti nilai mutlak sebagai jarak pada garis bilangan dijelaskan di Buku 01 Bab "
        "2",
        "Menerjemahkan frasa lebihnya dari sebagai pengurangan sehingga tanda konstantanya terbalik; "
        "menggambar aturan nilai mutlak sebagai satu garis lurus padahal grafiknya patah di titik "
        "sudutnya; menetapkan domain dari kebiasaan aljabar tanpa memeriksa apakah uraiannya "
        "membatasi masukan yang masuk akal",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 empat representasi fungsi.",
    ),
    s(
        "Memilih representasi yang paling hemat untuk sebuah pertanyaan",
        "Melatih pemilihan penyajian yang paling hemat untuk sebuah pertanyaan tertentu, sehingga "
        "pembaca tidak selalu menggambar grafik dan tidak selalu menurunkan rumus ketika satu bentuk "
        "saja sudah cukup menjawabnya",
        [
            "Daftar pertanyaan khas beserta penyajian yang paling langsung menjawabnya",
            "Biaya tiap perpindahan penyajian",
            "Tanda bahwa sebuah pertanyaan tidak dapat dijawab dari penyajian yang sedang tersedia",
        ],
        "Penyajian paling hemat untuk sebuah pertanyaan adalah bentuk yang menjawab pertanyaan itu "
        "dengan langkah paling sedikit dan tanpa informasi tambahan yang tidak terpakai, dan "
        "kehewmatan itu bergantung pada pertanyaannya bukan pada fungsinya. pertanyaan tentang nilai "
        "f di x = 3 dijawab tabel dengan f(3) = 3; pertanyaan tentang banyaknya akar dijawab rumus "
        "x(x − 2) = 0 sehingga x = 0 atau x = 2; pertanyaan tentang tanda fungsi dijawab grafik atau "
        "analisis tanda.",
        "Pertama tuliskan pertanyaannya sebagai satu kalimat yang menyebut besaran yang dicari, lalu "
        "daftar penyajian yang tersedia beserta informasi yang dimuat masing-masing, kemudian pilih "
        "penyajian yang memuat besaran itu secara langsung misalnya untuk pertanyaan banyaknya akar "
        "pilih rumusnya karena x(x − 2) = 0 memberi x = 0 dan x = 2 tanpa menggambar apa pun, "
        "selanjutnya periksa apakah jawabannya masih memerlukan informasi yang tidak ada pada "
        "penyajian terpilih, dan simpulkan perpindahan penyajian apa yang perlu dilakukan",
        "Contoh: Contoh pertama menanyakan banyaknya titik potong grafik f(x) = x² − 2x dengan sumbu "
        "masukan yang berlaku untuk x real, dan rumusnya menjawab langsung karena x(x − 2) = 0 "
        "memberi x = 0 dan x = 2 tanpa perlu menggambar apa pun; contoh kedua menanyakan apakah f "
        "pernah bernilai negatif yang berlaku untuk x pada selang 0 sampai 2, dan tabel berbaris (0, "
        "0), (2, 0), serta (4, 8) tidak dapat menjawabnya sedangkan grafiknya langsung memperlihatkan "
        "bagian yang berada di bawah sumbu. Latihan: tentukan representasi paling hemat untuk "
        "menjawab banyaknya titik potong grafik f(x) = x² − 4 dengan sumbu x.",
        "Pemilihan dikerjakan pada fungsi polinomial dan fungsi nilai mutlak yang sudah dikenal, dan "
        "tidak ada pembahasan tentang efisiensi penyimpanan data atau pemampatan sebuah gambar karena "
        "itu di luar wilayah buku ini. Seluruh penyajian yang dibandingkan menggambarkan fungsi yang "
        "sama dan bukan pendekatan atas sebuah data, dan tidak ada materi yang didelegasikan ke bab "
        "lain karena pemilihan penyajian dikerjakan tuntas di subbab ini.",
        "Pembacaan domain dan range langsung dari sebuah gambar dikerjakan di Bab 3 buku ini, "
        "sedangkan aturan yang berbeda per selang sebagai kasus yang paling bergantung pada pilihan "
        "penyajian dijelaskan di Buku 01 Bab 18",
        "Menggambar grafik untuk setiap pertanyaan meskipun pertanyaannya hanya menanyakan satu nilai "
        "fungsi; menyimpulkan bahwa sebuah fungsi tidak pernah negatif hanya karena tidak ada nilai "
        "negatif yang terdaftar pada tabel; mengganti penyajian tanpa memeriksa apakah informasi yang "
        "dibutuhkan pertanyaannya ikut berpindah",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 empat representasi fungsi.",
    ),
    s(
        "Kasus batas: satu tabel yang dapat diwakili oleh dua rumus yang berbeda",
        "Memperlihatkan bahwa sebuah tabel berhingga baris dapat diwakili oleh lebih dari satu rumus "
        "yang berbeda di luar barisnya, sehingga kesesuaian pada tabel tidak pernah cukup untuk "
        "menetapkan satu aturan sebagai aturannya",
        [
            "Satu tabel empat baris",
            "Dua rumus yang cocok pada seluruh barisnya",
            "Nilai keduanya pada masukan yang tidak terdaftar",
            "Pernyataan tentang apa yang dapat serta tidak dapat disimpulkan dari kecocokan itu",
        ],
        "Dua rumus dikatakan cocok pada sebuah tabel bila keduanya memberi nilai yang sama pada "
        "setiap masukan yang terdaftar, dan keduanya berbeda di luar tabel bila ada masukan lain yang "
        "memberi nilai yang berlainan. tabel T berbaris (0, 0), (1, 1), (2, 0), dan (3, 1); rumus "
        "pertama p(x) = (1 − cos πx)/2; rumus kedua r(x) = |sin(πx/2)|; aturan ketiga berupa paritas "
        "yaitu 0 untuk masukan genap dan 1 untuk masukan ganjil.",
        "Pertama periksa tiap baris tabel dengan rumus pertama sehingga p(0) = 0, p(1) = 1, p(2) = 0, "
        "dan p(3) = 1, lalu lakukan pemeriksaan yang sama untuk rumus kedua yaitu r(0) = 0, r(1) = 1, "
        "r(2) = 0, dan r(3) = 1, kemudian hitung keduanya pada masukan yang tidak terdaftar yaitu x = "
        "0,5 sehingga p(0,5) = 0,5 sedangkan r(0,5) = 0,70710678, selanjutnya catat bahwa aturan "
        "paritas tidak memberi nilai untuk x = 0,5 karena ia hanya ditetapkan untuk bilangan bulat, "
        "dan simpulkan bahwa kecocokan pada empat baris tidak menetapkan satu rumus",
        "Contoh: Contoh pertama memakai tabel berbaris (0, 0), (1, 1), (2, 0), dan (3, 1) yang "
        "berlaku untuk masukan bilangan bulat dan menunjukkan p(x) = (1 − cos πx)/2 serta r(x) = "
        "|sin(πx/2)| sama-sama cocok padanya; contoh kedua menghitung keduanya di x = 1,5 yang "
        "berlaku untuk x real sehingga p(1,5) = 0,5 dan r(1,5) = 0,70710678, dan perbedaan itu "
        "memperlihatkan batas informasi sebuah tabel. Latihan: jelaskan mengapa tabel (0, 1), (1, 0), "
        "(2, 1) dapat diwakili lebih dari satu rumus.",
        "Kedua rumus dibandingkan pada beberapa masukan bukan bulat tanpa membuktikan bahwa tidak ada "
        "rumus lain yang juga cocok pada tabelnya, karena ketidakmungkinan itu bersifat umum dan "
        "tidak memerlukan contoh tambahan. Masukan pada tabel berupa bilangan bulat dan kedua rumus "
        "memakai sudut dalam radian, sedangkan sifat periodik yang membuat kedua rumus itu berulang "
        "tidak dibahas di sini karena tuntas di: Buku 01 Bab 14.",
        "Pembacaan grafik berosilasi yang didefinisikan pada Bab 17 buku ini menjadi tempat menilai "
        "apa yang boleh disimpulkan dari kedua rumus itu, sedangkan nilai fungsi trigonometri dalam "
        "radian yang dipakai keduanya dijelaskan di Buku 01 Bab 15",
        "Menyimpulkan satu rumus sebagai aturan yang benar hanya karena cocok pada seluruh baris "
        "sebuah tabel; membandingkan dua rumus pada masukan yang terdaftar saja sehingga perbedaannya "
        "tidak pernah terlihat; memakai aturan yang hanya ditetapkan untuk bilangan bulat pada "
        "masukan pecahan tanpa menyatakannya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §1.1 empat representasi fungsi.",
    ),
)

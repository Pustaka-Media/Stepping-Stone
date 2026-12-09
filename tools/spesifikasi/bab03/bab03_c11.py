# -*- coding: utf-8 -*-
"""bab03_c11.py — Bab 11 Buku 03: Hukum aljabar limit dan limit komposisi."""

from _umum import bab, s

BAB = bab(
    "Hukum aljabar limit dan limit komposisi",
    "Limit dihitung melalui operasi jumlah, selisih, hasil kali, dan hasil bagi atas limit yang "
    "sudah ada, dengan syarat keberlakuan tiap hukum ditegaskan dan batasnya pada fungsi "
    "komposisi diperiksa, dan pembaca mampu memecah bentuk rumit menjadi bagian-bagian yang "
    "limitnya diketahui, membatalkan penerapan hukum ketika salah satu bagiannya tidak memiliki "
    "limit, serta menguji syarat fungsi luar sebelum substitusi pada komposisi, dan bukti tiap "
    "hukum tidak diulang di bab ini. Bukti tiap hukum tidak diulang di sini dan alat buktinya "
    "didefinisikan pada Bab 4 buku ini; syarat kekontinuan fungsi luar didefinisikan pada Bab 13 "
    "buku ini.",
    s(
        "Hukum jumlah dan hasil kali beserta syarat keberadaannya",
        "Menetapkan bahwa limit jumlah dan limit hasil kali boleh dihitung dari limit masing-masing "
        "bagiannya, dengan syarat kedua limit bagian itu benar-benar ada lebih dulu",
        [
            "Bunyi hukum jumlah, selisih, dan hasil kali",
            "Syarat keberadaan limit tiap bagian",
            "Akibatnya bila salah satu bagian tidak memiliki limit",
            "Pemakaian berulang pada bentuk yang lebih panjang",
        ],
        "Limit bagian adalah limit tiap suku yang dioperasikan; hukum jumlah menyatakan limit jumlah "
        "sama dengan jumlah limitnya; syarat keberadaan menuntut setiap limit bagian berupa bilangan "
        "hingga. hukum jumlah ditulis lim (f + g) = lim f + lim g; hukum hasil kali ditulis lim (f × "
        "g) = lim f × lim g; keduanya hanya sah bila setiap limit di ruas kanan ada.",
        "Pertama pecah bentuknya menjadi bagian-bagian yang lebih sederhana, lalu hitung limit tiap "
        "bagian secara terpisah, kemudian pastikan setiap hasilnya berupa bilangan hingga, "
        "selanjutnya jumlahkan atau kalikan hasil-hasil itu sesuai hukumnya, dan simpulkan nilai "
        "bentuk semula yaitu lim (f + g) = lim f + lim g = 4 + 6 = 10",
        "Contoh: Contoh pertama menghitung lim (x² + 3x) untuk x menuju 2 dengan memecahnya menjadi "
        "lim x² = 4 dan lim 3x = 6 sehingga jumlahnya 10; contoh kedua menghitung lim x²(x + 1) untuk "
        "x menuju 2 dengan hasil kali 4 × 3 = 12 dan menunjukkan syarat keberadaannya terpenuhi pada "
        "kedua bagiannya. Latihan: tentukan lim x→3 (2x² − 5x + 1) dengan hukum aljabar limit.",
        "Hukum diterima sebagai pernyataan jadi lalu dipakai untuk menghitung, sedangkan bukti "
        "epsilon-delta atas tiap hukum tidak diulang pada subbab ini. Sifat aljabar bilangan real "
        "yang menjamin operasi pada ruas kanan sah dipakai begitu saja, dan landasan sifat itu tidak "
        "dibahas di sini karena tuntas di: Buku 39 Bab 1.",
        "Alat bukti yang menjamin kebenaran tiap hukum ini dibangun pada Bab 2 buku ini, sedangkan "
        "operasi jumlah, selisih, hasil kali, dan hasil bagi atas dua fungsi beserta domain irisannya "
        "dijelaskan di Buku 01 Bab 13",
        "Memakai hukum jumlah pada bentuk yang salah satu bagiannya tidak memiliki limit; "
        "menjumlahkan limit bagian tanpa memeriksa apakah keduanya berupa bilangan hingga; memecah "
        "bentuk menjadi bagian yang justru lebih rumit sehingga hukumnya tidak menyederhanakan apa "
        "pun",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum "
        "limit.",
    ),
    s(
        "Hukum hasil bagi dan larangan membagi pada limit nol",
        "Menegaskan batas yang paling sering dilanggar pada hukum hasil bagi, yaitu bahwa "
        "pembagiannya hanya sah selama limit penyebutnya bukan nol",
        [
            "Bunyi hukum hasil bagi beserta syaratnya",
            "Dua keadaan yang membuat syarat itu gagal",
            "Cara mengenali kegagalannya sebelum menghitung",
            "Akibatnya bagi bentuk yang tersisa",
        ],
        "Hukum hasil bagi menyatakan limit sebuah pecahan sama dengan pecahan dari kedua limitnya; "
        "penyebut lenyap berarti limit penyebutnya nol; bentuk yang tersisa sesudah kegagalan itu "
        "menuntut teknik lain. hukumnya ditulis lim f/g = lim f dibagi lim g dengan syarat lim g ≠ 0; "
        "kegagalan syaratnya ditandai oleh lim g = 0; keadaan pembilang yang juga nol disebut bentuk "
        "tak tentu.",
        "Pertama hitung limit pembilang dan limit penyebut secara terpisah, lalu uji apakah limit "
        "penyebutnya ≠ 0, kemudian hentikan penerapan hukum bila hasilnya nol, selanjutnya "
        "sederhanakan bentuk asalnya dengan faktorisasi atau sekawan, dan ulangi pemeriksaan syarat "
        "itu pada bentuk yang sudah sederhana",
        "Contoh: Contoh pertama menghitung lim (x² − 1)/(x + 1) untuk x menuju 2 dengan limit "
        "pembilang 3 dan limit penyebut 3 sehingga hasilnya 1 karena syaratnya terpenuhi; contoh "
        "kedua menunjukkan lim (x² − 4)/(x − 2) untuk x menuju 2 yang memberi nol dibagi nol sehingga "
        "hukumnya wajib ditolak dan bentuknya disederhanakan lebih dulu. Latihan: tentukan lim x→2 "
        "√(x² + 5) dan sebutkan hukum yang dipakai.",
        "Pemeriksaan syarat dikerjakan sampai pembaca dapat memutuskan hukumnya boleh dipakai atau "
        "tidak, tanpa penurunan bukti dari definisi epsilon-delta. Penyederhanaan pecahan dan "
        "penentuan domain keabsahannya dianggap sudah dikuasai, dan keduanya tidak dibahas di sini "
        "karena tuntas di: Buku 01 Bab 7.",
        "Pembatalan faktor sekutu yang menjadi jalan keluar saat hukum ini gagal adalah teknik yang "
        "dibangun pada Bab 5 buku ini, sedangkan teorema sisa dan teorema faktor sebagai alat "
        "menemukan faktor pembilang dijelaskan di Buku 01 Bab 5",
        "Membagi dengan limit penyebut yang nol lalu memperoleh hasil tanpa batas dan menyebutnya "
        "sebagai sebuah nilai; menyederhanakan pecahan tanpa mencatat syarat domain yang "
        "menyertainya; menganggap setiap pecahan yang pembilangnya lenyap pasti bernilai nol",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum "
        "limit.",
    ),
    s(
        "Limit fungsi komposisi dan syarat pada fungsi luar",
        "Menetapkan kapan sebuah nilai limit boleh disubstitusikan langsung ke fungsi luar, yaitu "
        "hanya bila fungsi luar itu kontinu di titik yang menjadi limit fungsi dalam",
        [
            "Bentuk umum limit komposisi",
            "Letak syarat pada fungsi luar",
            "Contoh substitusi yang sah",
            "Contoh substitusi yang gagal karena fungsi luarnya tidak kontinu",
        ],
        "Fungsi dalam adalah fungsi yang nilainya lebih dulu dihitung; fungsi luar adalah fungsi yang "
        "menerima nilai itu sebagai masukannya; substitusi langsung berarti mengganti peubah dengan "
        "limit fungsi dalam. bentuknya ditulis lim f(g(x)) ketika x menuju a; syarat sahnya adalah f "
        "kontinu di L dengan L = lim g(x); bila syaratnya gagal maka lim f(g(x)) ≠ f(L).",
        "Pertama hitung limit fungsi dalamnya yaitu L = lim g(x), lalu periksa apakah fungsi luar f "
        "kontinu di L, kemudian substitusikan bila syaratnya terpenuhi sehingga lim f(g(x)) = f(L), "
        "selanjutnya uji nilai di sekitar a dari dua arah bila syaratnya diragukan, dan simpulkan "
        "apakah substitusinya sah",
        "Contoh: Contoh pertama menghitung lim √(x + 1) untuk x menuju 3 dengan limit fungsi dalam 4 "
        "dan fungsi luar yang kontinu di 4 sehingga hasilnya √4 = 2, cocok dengan √(3,1 + 1) = "
        "2,02484567 dan √(2,9 + 1) = 1,97484177; contoh kedua memakai fungsi luar berupa fungsi "
        "lantai yang tidak kontinu sehingga substitusinya wajib ditolak. Latihan: tentukan lim x→1 "
        "(x² + 3x)/(2x − 1).",
        "Pemeriksaan syarat fungsi luar dikerjakan sampai keputusan sah atau tidak sah diperoleh, "
        "tanpa bukti umum atas teorema limit komposisi. Pengertian komposisi serta urutan penyusunan "
        "fungsi dalam dan fungsi luar diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 13.",
        "Tiga syarat kekontinuan yang menjadi penentu sah tidaknya substitusi ini adalah syarat yang "
        "ditetapkan pada Bab 9 buku ini, sedangkan kebutuhan syarat fungsi luar pada aturan rantai "
        "turunan komposisi dijelaskan di Buku 04 Bab 3",
        "Menyubstitusikan limit fungsi dalam ke fungsi luar tanpa memeriksa kekontinuan fungsi "
        "luarnya; mengira setiap fungsi luar boleh menerima substitusi langsung karena rumusnya "
        "tampak sederhana; menyimpulkan limitnya tidak ada padahal yang gagal hanyalah jalan "
        "substitusinya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum "
        "limit.",
    ),
    s(
        "Pemecahan bentuk rumit sebelum substitusi langsung",
        "Melatih alur kerja yang benar pada bentuk yang substitusi langsungnya gagal, yaitu memecah "
        "atau menyederhanakan bentuknya lebih dulu lalu mengulang pemeriksaan syarat",
        [
            "Tanda bahwa substitusi langsung akan gagal",
            "Tiga teknik penyederhanaan yang tersedia, urutan pemakaiannya",
            "Pemeriksaan ulang syarat sesudah penyederhanaan",
        ],
        "Pemecahan bentuk adalah penulisan ulang sebuah ekspresi menjadi bagian-bagian yang limitnya "
        "diketahui; teknik yang tersedia meliputi faktorisasi, perkalian sekawan, dan penataan "
        "pecahan bersusun. bentuk asal ditulis sebagai pecahan yang memberi nol dibagi nol; bentuk "
        "sederhananya ditulis sesudah pembatalan dengan syarat x ≠ a; nilainya diperoleh dari "
        "substitusi pada bentuk sederhana itu.",
        "Pertama substitusikan titik tujuannya lalu catat bentuk yang muncul, kemudian pilih teknik "
        "penyederhanaan yang sesuai dengan bentuk itu, selanjutnya faktorkan atau kalikan dengan "
        "sekawan, lalu batalkan faktor sekutu beserta syaratnya x ≠ a, dan uji ulang apakah limit "
        "penyebutnya sudah tidak nol sebelum menyimpulkan hasilnya",
        "Contoh: Contoh pertama menyelesaikan lim (x³ − 8)/(x − 2) untuk x menuju 2 dengan "
        "memfaktorkan pembilangnya menjadi (x − 2)(x² + 2x + 4) sehingga hasilnya 4 + 4 + 4 = 12; "
        "contoh kedua menyelesaikan lim (1/x − 1/2)/(x − 2) untuk x menuju 2 dengan menyatukan "
        "pecahannya, yang nilainya mendekati −0,25 dari dua sisi yaitu −0,23809524 pada x = 2,1 dan "
        "−0,26315789 pada x = 1,9. Latihan: tentukan lim x→4 (x² − 16)/(x² − 3x − 4).",
        "Alur dikerjakan sampai nilai limit diperoleh dari bentuk yang sudah sederhana, tanpa "
        "pembahasan bentuk tak tentu selain yang muncul dari sebuah pecahan. Teknik faktorisasi dan "
        "rasionalisasi yang menjadi bahan bakunya dianggap sudah tersedia, dan keduanya tidak dibahas "
        "di sini karena tuntas di: Buku 01 Bab 6 untuk faktorisasi dan Buku 01 Bab 4 untuk "
        "rasionalisasi.",
        "Bentuk tak tentu nol dibagi nol yang menjadi pemicu seluruh alur ini dikerjakan tekniknya "
        "pada Bab 5 buku ini, sedangkan penataan pecahan bersusun menjadi satu pecahan tunggal "
        "dijelaskan di Buku 01 Bab 7",
        "Memilih teknik penyederhanaan sebelum mengenali bentuk yang muncul sehingga pekerjaannya "
        "berputar; membatalkan faktor sekutu tanpa menuliskan syarat pengecualiannya; berhenti pada "
        "bentuk sederhana tanpa mengulang pemeriksaan syarat limit penyebutnya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum "
        "limit.",
    ),
    s(
        "Kasus batas: komposisi dengan fungsi lantai yang menolak substitusi",
        "Menunjukkan sebuah fungsi luar yang membuat substitusi langsung menghasilkan nilai yang "
        "salah, sehingga pembaca terlatih memeriksa syarat dan bukan mengandalkan bentuk",
        [
            "Fungsi lantai sebagai fungsi luar",
            "Masukan yang mendekati sebuah bilangan bulat dari bawah",
            "Nilai yang diberikan substitusi",
            "Nilai limit yang sebenarnya",
        ],
        "Fungsi lantai memetakan sebuah bilangan ke bilangan bulat terbesar yang tidak melebihinya; "
        "pendekatan dari bawah berarti seluruh nilai masukannya lebih kecil dari titik tujuannya. "
        "fungsi lantai ditulis floor(t); komposisinya ditulis floor(g(x)); hasil substitusinya "
        "floor(g(a)) sedangkan nilai limitnya lim floor(g(x)) dan keduanya tidak sama.",
        "Pertama tentukan fungsi dalamnya lalu hitung limitnya yaitu L, kemudian periksa apakah L "
        "berupa sebuah bilangan bulat, selanjutnya hitung nilai floor pada masukan yang mendekati L "
        "dari bawah, lalu bandingkan dengan floor(L) hasil substitusi, dan simpulkan bahwa "
        "substitusinya gagal karena fungsi luarnya tidak kontinu di L",
        "Contoh: Contoh pertama memakai komposisi floor(1 − x²) untuk x menuju 0 dengan limit fungsi "
        "dalam 1, tetapi pada masukan x = 0,5 nilainya floor(0,75) = 0 dan pada x = 0,1 nilainya "
        "floor(0,99) = 0 sehingga limitnya 0; contoh kedua membandingkannya dengan hasil substitusi "
        "floor(1) = 1 untuk menunjukkan selisih sebesar 1 antara keduanya. Latihan: jelaskan mengapa "
        "hukum hasil bagi limit tidak dapat dipakai langsung pada lim x→2 (x − 2)/(x² − 4).",
        "Kasus ini dikerjakan sampai selisih antara hasil substitusi dan nilai limit yang benar "
        "tampak jelas, tanpa pendaftaran seluruh fungsi yang tidak kontinu. Pengertian pemetaan dan "
        "nilai sebuah fungsi di titik tertentu diterima sebagai bahan yang sudah dikenal, dan tidak "
        "dibahas di sini karena tuntas di: Buku 01 Bab 11.",
        "Loncatan pada fungsi lantai yang menjadi sebab kegagalan ini diukur besarnya dengan cara Bab "
        "10 buku ini, sedangkan grafik dan notasi fungsi lantai beserta fungsi atap dijelaskan di "
        "Buku 01 Bab 18",
        "Menyubstitusikan langsung ke fungsi lantai tanpa memeriksa arah pendekatan masukannya; "
        "menganggap fungsi lantai kontinu karena grafiknya tersusun dari ruas garis; menyimpulkan "
        "limitnya tidak ada padahal nilainya ada tetapi berbeda dari hasil substitusi",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.3 hukum "
        "limit.",
    ),
)

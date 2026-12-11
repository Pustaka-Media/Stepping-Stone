# -*- coding: utf-8 -*-
"""bab03_c13.py — Bab 13 Buku 03: Kekontinuan hasil operasi dan fungsi elementer."""

from _umum import bab, s

BAB = bab(
    "Kekontinuan hasil operasi dan fungsi elementer",
    "Sifat kontinu ditularkan melalui jumlah, hasil kali, hasil bagi, dan komposisi, sehingga "
    "kekontinuan seluruh fungsi elementer dapat dinyatakan dari sejumlah kecil fungsi dasar, dan "
    "pembaca mampu menurunkan kekontinuan sebuah fungsi baru dari fungsi-fungsi penyusunnya, "
    "menentukan selang tempat hasil bagi itu sah, serta menyatakan domain kekontinuan sebuah "
    "fungsi elementer majemuk, dan kekontinuan seragam yang menguatkan klaim pada seluruh selang "
    "belum dikerjakan di bab ini. Dasar satu titik dan penggolongan kecacatannya sudah tuntas di "
    "Bab 8, Bab 9, dan Bab 10 buku ini; kekontinuan seragam didefinisikan pada Bab 16 buku ini.",
    s(
        "Kekontinuan jumlah dan hasil kali dari fungsi-fungsi kontinu",
        "Menularkan sifat kontinu dari fungsi-fungsi penyusun ke fungsi hasil operasinya, sehingga "
        "sebuah fungsi baru tidak perlu diuji dari definisi setiap kali",
        [
            "Bunyi sifat penularan pada jumlah dan hasil kali",
            "Syarat yang wajib dipenuhi tiap penyusun",
            "Contoh penerapannya pada polinomial",
            "Batas keberlakuan sifat itu",
        ],
        "Penularan sifat adalah penurunan kekontinuan sebuah fungsi baru dari kekontinuan "
        "penyusunnya; polinomial adalah jumlah hasil kali fungsi identitas dan fungsi konstan. bila f "
        "dan g kontinu di a maka (f + g) dan (f × g) ikut kontinu di a; jumlah keduanya ditulis (f + "
        "g)(x) = f(x) + g(x) dan hasil kalinya (f × g)(x) = f(x) × g(x).",
        "Pertama daftar seluruh fungsi penyusunnya, lalu uji kekontinuan tiap penyusun di titik yang "
        "diperiksa, kemudian nyatakan bahwa jumlah dan hasil kalinya ikut kontinu yaitu (f + g)(a) = "
        "f(a) + g(a), selanjutnya susun fungsi barunya dari operasi yang tersedia, dan simpulkan "
        "kekontinuannya tanpa menghitung limit dari definisi",
        "Contoh: Contoh pertama memakai f(x) = x² dan g(x) = 3x + 1 yang keduanya kontinu di mana "
        "pun, sehingga pada x = 2 diperoleh (f + g)(2) = 4 + 7 = 11 dan (f × g)(2) = 4 × 7 = 28 tanpa "
        "perlu menguji limitnya; contoh kedua menyimpulkan setiap polinomial kontinu untuk semua x "
        "karena tersusun dari fungsi identitas dan fungsi konstan. Latihan: tentukan selang "
        "kekontinuan f(x) = (x + 1)/(x² − 4).",
        "Penularan dipakai sampai kekontinuan sebuah polinomial dinyatakan, tanpa bukti epsilon-delta "
        "atas sifat penularan itu sendiri. Sifat aljabar bilangan real yang menjadi landasan "
        "penularan ini diterima begitu saja, dan landasan itu tidak dibahas di sini karena tuntas di: "
        "Buku 39 Bab 1.",
        "Hukum aljabar limit yang menjadi dasar penularan sifat ini ditetapkan pada Bab 11 buku ini, "
        "sedangkan jumlah, selisih, dan hasil kali dua fungsi beserta domain irisannya dijelaskan di "
        "Buku 01 Bab 13",
        "Menerapkan penularan sifat pada penyusun yang kekontinuannya belum diuji; menganggap hasil "
        "kali dua fungsi yang tidak kontinu pasti tidak kontinu pula; lupa bahwa penularan ini "
        "berlaku titik demi titik dan bukan otomatis untuk seluruh selang",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan fungsi elementer.",
    ),
    s(
        "Kekontinuan hasil bagi dan syarat penyebut tidak lenyap",
        "Melengkapi penularan sifat pada operasi bagi, dengan penekanan bahwa kekontinuan sebuah "
        "hasil bagi hanya berlaku di tempat penyebutnya tidak lenyap",
        [
            "Bunyi sifat penularan pada hasil bagi, syarat penyebutnya",
            "Cara menentukan selang keberlakuannya",
            "Contoh fungsi rasional beserta domain kekontinuannya",
        ],
        "Penyebut lenyap berarti nilai penyebutnya nol di titik itu; domain kekontinuan adalah "
        "himpunan titik tempat fungsinya kontinu; fungsi rasional adalah hasil bagi dua polinomial. "
        "bila f dan g kontinu di a dan g(a) ≠ 0 maka f/g kontinu di a; domain kekontinuannya "
        "dinyatakan sebagai himpunan semua x dengan g(x) ≠ 0.",
        "Pertama tulis fungsinya sebagai hasil bagi dua fungsi yang sudah diketahui kontinu, lalu "
        "tentukan himpunan titik tempat penyebutnya lenyap yaitu g(x) = 0, kemudian keluarkan "
        "titik-titik itu dari domain kekontinuan, selanjutnya uji sebuah titik di dalam domain itu "
        "dengan tiga syarat kekontinuan, dan simpulkan selang tempat fungsinya kontinu",
        "Contoh: Contoh pertama memakai (x² + 1)/(x − 3) yang kontinu untuk setiap x kecuali 3, "
        "dengan nilai −5 pada x = 2 dan 17 pada x = 4; contoh kedua memeriksa titik x = 3 yang wajib "
        "dikeluarkan dari domain kekontinuan karena penyebutnya lenyap sedangkan pembilangnya "
        "bernilai 10. Latihan: tentukan selang kekontinuan f(x) = √(x − 3).",
        "Penularan dikerjakan sampai domain kekontinuan sebuah fungsi rasional dinyatakan, tanpa "
        "pembahasan jenis kecacatan di titik yang dikecualikan. Penentuan tanda sebuah polinomial "
        "pada tiap interval dipakai untuk menyatakan selangnya, dan caranya tidak dibahas di sini "
        "karena tuntas di: Buku 01 Bab 3.",
        "Tiga syarat yang diuji pada sebuah titik di dalam domain ini adalah syarat yang sama dengan "
        "Bab 9 buku ini, sedangkan penyebut bernilai nol dan penentuan domain keabsahan sebuah "
        "pecahan dijelaskan di Buku 01 Bab 7",
        "Menyatakan sebuah fungsi rasional kontinu di mana pun tanpa mengecualikan pembuat nol "
        "penyebutnya; mengira kekontinuan hasil bagi tetap berlaku selama pembilangnya tidak nol; "
        "menuliskan domain kekontinuan sebagai seluruh bilangan real karena rumusnya tampak sederhana",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan fungsi elementer.",
    ),
    s(
        "Kekontinuan komposisi dan batasnya pada fungsi luar",
        "Menetapkan bahwa komposisi dua fungsi kontinu ikut kontinu, sekaligus menegaskan bahwa "
        "syaratnya terletak pada fungsi luar tepat di nilai yang didekati fungsi dalam",
        [
            "Bunyi sifat penularan pada komposisi",
            "Letak syarat pada fungsi luar",
            "Contoh komposisi yang sah",
            "Contoh yang gagal karena fungsi luarnya tidak kontinu",
        ],
        "Komposisi adalah fungsi yang nilainya diperoleh dengan memasukkan keluaran fungsi dalam ke "
        "fungsi luar; syaratnya menuntut fungsi luar kontinu tepat di nilai yang didekati fungsi "
        "dalam. komposisinya ditulis (f ∘ g)(x) = f(g(x)); bila g kontinu di a dan f kontinu di g(a) "
        "maka f ∘ g kontinu di a; nilai perantaranya ditulis g(a) = L.",
        "Pertama identifikasi fungsi dalam dan fungsi luarnya, lalu uji kekontinuan fungsi dalam di "
        "titik yang diperiksa, kemudian hitung nilai fungsi dalam di titik itu yaitu g(a) = L, "
        "selanjutnya uji kekontinuan fungsi luar tepat di L, dan simpulkan kekontinuan komposisinya "
        "bila keduanya terpenuhi",
        "Contoh: Contoh pertama memakai √(x² + 1) yang merupakan komposisi fungsi dalam x² + 1 dan "
        "fungsi luar akar, keduanya kontinu sehingga hasilnya kontinu untuk semua x dengan nilai 1 "
        "pada x = 0 dan 3,16227766 pada x = 3; contoh kedua mengganti fungsi luarnya dengan fungsi "
        "lantai untuk menunjukkan sebuah komposisi yang gagal kontinu. Latihan: tentukan selang "
        "kekontinuan f(x) = ln(x − 1).",
        "Penularan dipakai sampai kekontinuan sebuah fungsi majemuk dinyatakan, tanpa bukti umum yang "
        "memakai urutan epsilon dan delta. Pengertian komposisi serta penguraian fungsi majemuk "
        "menjadi dua penyusunnya diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di sini "
        "karena tuntas di: Buku 01 Bab 13.",
        "Syarat pada fungsi luar yang dipakai di sini adalah syarat yang sama dengan yang ditetapkan "
        "pada Bab 11 buku ini, sedangkan peran syarat itu pada aturan rantai turunan sebuah komposisi "
        "dijelaskan di Buku 04 Bab 3",
        "Menguji kekontinuan fungsi luar di titik a dan bukan di nilai fungsi dalam pada titik itu; "
        "menganggap sebuah komposisi selalu kontinu karena kedua fungsinya tampak sederhana; lupa "
        "memeriksa domain fungsi luar sehingga komposisinya ditulis di luar daerah asalnya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan fungsi elementer.",
    ),
    s(
        "Domain kekontinuan keluarga fungsi elementer",
        "Menyatakan domain kekontinuan seluruh fungsi elementer dari sejumlah kecil fungsi dasar, "
        "sehingga pembaca tidak perlu menguji tiap fungsi dari definisinya",
        [
            "Daftar fungsi dasar beserta domain kekontinuannya",
            "Cara menyusun fungsi majemuk dari daftar itu",
            "Perlakuan titik ujung domain",
            "Contoh penentuan domainnya",
        ],
        "Fungsi elementer adalah fungsi yang tersusun dari polinomial, rasional, akar, eksponensial, "
        "logaritma, dan trigonometri melalui sejumlah hingga operasi; domain kekontinuan adalah "
        "himpunan titik tempat fungsi itu kontinu. domain kekontinuan dinyatakan sebagai sebuah "
        "selang atau gabungan beberapa selang; titik ujung domain hanya dapat didekati dari satu arah "
        "sehingga syaratnya satu sisi; syarat sebuah akar ditulis x ≥ 0.",
        "Pertama uraikan fungsi majemuk menjadi fungsi-fungsi dasarnya, lalu ambil domain kekontinuan "
        "tiap dasarnya, kemudian iris seluruh domain itu dan keluarkan titik yang membuat penyebut "
        "lenyap, selanjutnya periksa titik ujung domain dengan syarat satu sisi karena batasnya x ≥ "
        "0, dan simpulkan himpunan akhirnya",
        "Contoh: Contoh pertama menentukan domain kekontinuan √(4 − x²) dengan syarat 4 − x² ≥ 0 "
        "sehingga hasilnya −2 ≤ x ≤ 2, dengan nilai 2 pada x = 0 dan nilai 0 pada kedua ujungnya; "
        "contoh kedua menunjukkan x = 2,1 berada di luar domain karena 4 − 4,41 = −0,41 yang negatif "
        "sehingga akarnya tidak terdefinisi untuk masukan itu. Latihan: tentukan selang kekontinuan "
        "f(x) = (√(x + 2))/(x − 1).",
        "Penyusunan daftar dikerjakan sampai domain kekontinuan sebuah fungsi majemuk dapat "
        "dinyatakan, tanpa penurunan kekontinuan fungsi trigonometri dari definisinya. Domain dan "
        "range fungsi eksponensial serta logaritma yang menjadi bagian daftar diterima dari "
        "sumbernya, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 17.",
        "Syarat penyebut tidak lenyap yang mempersempit domain ini adalah syarat yang sama dengan "
        "Subbab B di bab ini, sedangkan domain alami sebuah fungsi dari penyebut, akar, dan logaritma "
        "dijelaskan di Buku 01 Bab 11",
        "Menyatakan domain kekontinuan sama dengan domain fungsi tanpa memeriksa titik ujungnya; "
        "menggabungkan domain dengan gabungan dan bukan dengan irisan sehingga hasilnya terlalu "
        "lebar; lupa mengecualikan titik yang membuat penyebut lenyap pada sebuah fungsi majemuk",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan fungsi elementer.",
    ),
    s(
        "Kasus batas: fungsi rasional di titik penyebutnya lenyap",
        "Membedakan dua akibat yang sangat berbeda dari lenyapnya sebuah penyebut, yaitu lubang yang "
        "masih dapat dihapus dan perilaku tanpa batas yang tidak dapat dihapus",
        [
            "Dua keluarga fungsi rasional di titik yang dikecualikan",
            "Ciri pembedanya pada pembilang, cara memutuskan jenisnya",
            "Nilai yang didekati pada tiap keluarga",
        ],
        "Pembilang ikut lenyap berarti keduanya nol di titik itu sehingga faktor sekutunya dapat "
        "dibatalkan; pembilang tidak lenyap berarti hanya penyebutnya nol sehingga nilainya membesar "
        "tanpa batas. lubangnya ditulis sebagai titik (a; L) dengan L nilai bentuk tersederhana; "
        "perilaku tanpa batasnya ditulis lim f(x) = ∞ atau lim f(x) = −∞ pada sisi yang bersangkutan.",
        "Pertama substitusikan titik yang dikecualikan ke pembilang dan penyebut, lalu catat apakah "
        "keduanya nol atau hanya penyebutnya, kemudian faktorkan bila keduanya nol dan batalkan "
        "faktor sekutunya, selanjutnya hitung nilai bentuk tersederhana di titik itu yaitu L = nilai "
        "yang didekati dari kedua sisi, dan simpulkan jenis kecacatannya dari hasil tersebut",
        "Contoh: Contoh pertama memakai (x² − 9)/(x − 3) di x = 3 yang pembilang dan penyebutnya "
        "sama-sama lenyap sehingga lubangnya bernilai 6, cocok dengan f(3,1) = 6,1 dan f(2,9) = 5,9; "
        "contoh kedua memakai (x + 1)/(x − 3) di x = 3 yang penyebutnya lenyap sendirian sehingga "
        "f(3,1) = 41 dan f(2,9) = −39 untuk perilaku tanpa batas. Latihan: jelaskan mengapa f(x) = "
        "√(x² − 1) tidak kontinu pada (−1, 1).",
        "Pembedaan dikerjakan sampai jenis kecacatannya diputuskan dari nilai numerik di sekitar "
        "titik, tanpa penamaan garis yang didekati sebuah kurva. Penyederhanaan pecahan aljabar "
        "beserta syarat domain yang menyertainya diterima sebagai bahan yang sudah tersedia, dan "
        "tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.",
        "Penggolongan kecacatan yang menempatkan kedua keluarga ini pada jenis yang berbeda mengikuti "
        "Bab 9 buku ini, sedangkan faktor sekutu dan titik lubang terhapuskan pada fungsi rasional "
        "dijelaskan di Buku 01 Bab 21",
        "Menyatakan kedua keluarga itu sama-sama berlubang karena keduanya tidak terdefinisi di titik "
        "itu; membatalkan faktor sekutu lalu menganggap fungsi barunya identik dengan fungsi asalnya; "
        "menyimpulkan perilaku tanpa batas tanpa memeriksa tanda pada tiap sisinya",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §2.5 "
        "kekontinuan fungsi elementer.",
    ),
)

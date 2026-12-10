# -*- coding: utf-8 -*-
"""bab03_c12.py — Bab 12 Buku 03: Perilaku tak hingga dua arah."""

from _umum import bab, s

BAB = bab(
    "Perilaku tak hingga dua arah",
    "Dua keadaan tanpa batas disatukan dalam satu bahasa, yaitu nilai fungsi yang membesar tanpa "
    "batas ketika x mendekati sebuah titik, dan nilai fungsi yang mendekati sebuah bilangan "
    "ketika x membesar tanpa batas, dan pembaca dapat menyatakan limit tak hingga dengan notasi "
    "yang benar beserta tanda pada tiap sisi titik, menghitung limit di tak hingga melalui "
    "pembagian suku dominan, serta menolak klaim konvergen pada fungsi yang berosilasi tanpa "
    "redaman, dan penamaan asimtot sebagai objek penggambaran kurva bukan milik buku ini. "
    "Penamaan asimtot dituntaskan di Buku 06 Bab 6 sampai Bab 8; osilasi tanpa redaman yang di "
    "Bab 6 buku ini hanya sebagai pembanding, bentuk penolakannya lengkap di sini.",
    s(
        "Limit tak hingga sebagai pola penyebut yang menuju nol",
        "Menyatakan dengan notasi yang benar keadaan nilai fungsi yang membesar tanpa batas, "
        "sekaligus mengenali pola penyebut yang menuju nol sebagai sumber utamanya",
        [
            "Arti sebuah pernyataan limit yang bernilai tak hingga",
            "Pola penyebut yang lenyap",
            "Perbedaan pembilang yang tetap dan yang ikut lenyap",
            "Cara memastikan pola itu dari nilai numerik",
        ],
        "Membesar tanpa batas berarti nilainya melewati bilangan sebesar apa pun bila masukannya "
        "cukup dekat ke titik tujuan; tak hingga bukan sebuah bilangan melainkan pernyataan tentang "
        "perilaku. pernyataannya ditulis lim f(x) = ∞ ketika x menuju a; bila pembilangnya negatif "
        "ditulis lim f(x) = −∞; penyebut yang lenyap ditandai oleh lim g(x) = 0 dengan g(x) ≠ 0 di "
        "sekitarnya.",
        "Pertama tulis fungsinya sebagai sebuah pecahan, lalu hitung limit penyebutnya dan pastikan "
        "hasilnya nol, kemudian periksa tanda pembilang di sekitar titik itu, selanjutnya susun "
        "daftar nilai untuk masukan yang makin dekat, dan simpulkan pernyataannya yaitu lim f(x) = ∞ "
        "atau lim f(x) = −∞ sesuai tandanya",
        "Contoh: Contoh pertama memakai f(x) = 1/x² untuk x menuju 0 dengan f(0,1) = 100, f(0,01) = "
        "10000, dan f(0,001) = 1000000 sehingga nilainya membesar tanpa batas dari kedua sisi; contoh "
        "kedua memakai −1/x² untuk masukan yang sama guna menunjukkan tandanya berbalik menjadi "
        "negatif tanpa batas. Latihan: tentukan lim x→2⁺ 1/(x − 2) dan lim x→2⁻ 1/(x − 2).",
        "Pengenalan pola dikerjakan sampai pembaca dapat menuliskan pernyataannya dengan notasi yang "
        "benar, tanpa definisi epsilon untuk keadaan tanpa batas. Penamaan garis yang didekati sebuah "
        "kurva ketika nilainya membesar tanpa batas bukan milik buku ini dan tidak dibahas di sini "
        "karena tuntas di: Buku 06 Bab 8.",
        "Penyebut yang lenyap ketika pembilangnya tidak lenyap adalah kebalikan dari bentuk yang "
        "dikerjakan pada Bab 5 buku ini, sedangkan penyebut bernilai nol dan pengecualiannya dari "
        "domain dijelaskan di Buku 01 Bab 7",
        "Menulis tak hingga sebagai sebuah bilangan lalu mengoperasikannya seperti bilangan biasa; "
        "menyimpulkan limitnya tanpa batas hanya karena penyebutnya nol tanpa memeriksa pembilangnya; "
        "lupa memeriksa tanda sehingga arah membesarnya keliru",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot "
        "tegak.",
    ),
    s(
        "Tanda pada tiap sisi dan keharusan memisahkan arah",
        "Menunjukkan bahwa perilaku tanpa batas di sebuah titik dapat berbeda arah pada sisi kiri dan "
        "sisi kanan, sehingga pernyataannya wajib dipisah untuk tiap arah",
        [
            "Pemisahan keadaan tanpa batas menjadi sisi kiri dan sisi kanan",
            "Penentuan tandanya dari tanda penyebut",
            "Contoh kedua sisi yang berbeda",
            "Contoh kedua sisi yang sama",
        ],
        "Keadaan tanpa batas satu sisi adalah pernyataan bahwa nilainya membesar tanpa batas ketika "
        "masukan mendekati titik hanya dari satu arah; tandanya ditentukan oleh tanda pecahan di sisi "
        "itu. sisi kanan ditulis lim f(x) = ∞ ketika x menuju a dari kanan dan sisi kiri diberi "
        "keterangan dari kiri; kedua arah yang berbeda ditulis sebagai dua pernyataan yang terpisah.",
        "Pertama pisahkan kedua arah pendekatannya, lalu tentukan tanda penyebut pada masing-masing "
        "sisi, kemudian tentukan tanda pembilangnya, selanjutnya gabungkan kedua tanda itu untuk "
        "memperoleh arah membesarnya yaitu lim f(x) = ∞ atau lim f(x) = −∞, dan uji dengan daftar "
        "nilai pada masukan yang makin dekat dari tiap sisi",
        "Contoh: Contoh pertama memakai f(x) = 1/x untuk x menuju 0 dengan f(0,1) = 10 dan f(0,01) = "
        "100 di sisi kanan tetapi f(−0,1) = −10 dan f(−0,01) = −100 di sisi kiri sehingga kedua "
        "arahnya berlawanan; contoh kedua memakai 1/x² untuk masukan yang sama guna menunjukkan kedua "
        "sisinya membesar ke arah positif yang sama. Latihan: tentukan lim x→0⁻ 1/x² dan lim x→∞ "
        "1/x².",
        "Pemisahan dikerjakan sampai kedua pernyataan satu sisi tertulis dengan benar, tanpa "
        "pembahasan titik ujung domain yang hanya memiliki satu arah. Nilai mutlak dipakai untuk "
        "mengukur jarak masukan ke titik tujuan, dan penafsirannya sebagai jarak antara dua titik "
        "tidak dibahas di sini karena tuntas di: Buku 01 Bab 2.",
        "Pemisahan pendekatan menjadi dua arah ini memakai pengertian yang sama dengan Bab 3 buku "
        "ini, sedangkan penafsiran selisih dua nilai sebagai jarak pada garis bilangan dijelaskan di "
        "Buku 01 Bab 2",
        "Menuliskan satu pernyataan tanpa batas untuk kedua sisi padahal tandanya berbeda; menentukan "
        "tanda hanya dari pembilang lalu mengabaikan tanda penyebut di sisi itu; menyamakan keadaan "
        "tanpa batas satu sisi dengan nilai fungsi di titik tersebut",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot "
        "tegak.",
    ),
    s(
        "Limit di tak hingga melalui pembagian suku dominan",
        "Menghitung nilai yang didekati sebuah fungsi ketika masukannya membesar tanpa batas, dengan "
        "membagi setiap sukunya oleh suku berderajat tertinggi pada penyebut",
        [
            "Perbedaan arah tak hingga pada masukan dan pada nilai",
            "Pembagian oleh suku dominan",
            "Tiga kemungkinan hasil menurut derajat pembilang dan penyebut, serta pembacaan hasilnya",
        ],
        "Suku dominan adalah suku berderajat tertinggi pada sebuah polinomial; limit di tak hingga "
        "adalah nilai yang didekati sebuah fungsi ketika masukannya membesar tanpa batas. "
        "pernyataannya ditulis lim f(x) = L ketika x membesar tanpa batas; pembagiannya ditulis tiap "
        "suku dibagi pangkat tertinggi penyebutnya; hasilnya L berupa sebuah bilangan hingga.",
        "Pertama tentukan suku dominan pada penyebutnya, lalu bagilah setiap suku pembilang dan "
        "penyebut dengan suku dominan itu, kemudian hitung limit tiap suku yang masih mengandung "
        "pembagi tersebut sehingga nilainya nol, selanjutnya sederhanakan pecahan yang tersisa, dan "
        "simpulkan nilai L = hasil bagi kedua koefisien dominannya",
        "Contoh: Contoh pertama menghitung f(x) = (3x² + 2x)/(x² − 5) untuk x yang membesar dengan "
        "membagi tiap suku oleh x² sehingga hasilnya 3, cocok dengan f(10) = 3,36842105, f(100) = "
        "3,02151076, dan f(1000) = 3,00201501; contoh kedua menyatakan derajat pembilang yang lebih "
        "tinggi menghasilkan perilaku tanpa batas dan bukan sebuah bilangan hingga. Latihan: tentukan "
        "asimtot tegak f(x) = (x + 1)/(x² − 1).",
        "Teknik dikerjakan sampai nilainya berupa bilangan hingga atau sebuah pernyataan tanpa batas, "
        "tanpa pembuktian bahwa selisihnya menuju nol. Penamaan garis yang didekati sebuah kurva pada "
        "arah ini bukan milik buku ini dan tidak dibahas di sini karena tuntas di: Buku 06 Bab 6.",
        "Pola penyebut yang lenyap sebagai sumber perilaku tanpa batas adalah pola yang sama dengan "
        "Subbab A di bab ini, sedangkan pembacaan perilaku ujung kurva dari suku berderajat tertinggi "
        "dijelaskan di Buku 01 Bab 20",
        "Membagi hanya penyebutnya oleh suku dominan lalu membiarkan pembilangnya utuh; menyimpulkan "
        "hasilnya nol setiap kali pembaginya membesar tanpa memeriksa suku yang tersisa; keliru "
        "menentukan derajat tertinggi karena terpaku pada koefisien yang paling besar",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot "
        "tegak.",
    ),
    s(
        "Bentuk tak hingga selisih akar yang menuntut perkalian sekawan",
        "Menangani bentuk selisih dua suku yang keduanya membesar tanpa batas, karena pengurangan dua "
        "keadaan tanpa batas tidak dapat disimpulkan secara langsung",
        [
            "Ciri sebuah bentuk selisih akar",
            "Perkalian dengan sekawan sebagai jalan keluarnya",
            "Penyederhanaan yang menghasilkan pecahan",
            "Penerapan teknik suku dominan sesudahnya",
        ],
        "Selisih akar adalah bentuk pengurangan dua ekspresi yang masing-masing membesar tanpa batas; "
        "sekawannya adalah bentuk yang sama dengan tanda tengahnya dibalik; hasil keduanya "
        "menghilangkan akarnya. bentuknya ditulis √(x² + x) − x; sekawannya ditulis √(x² + x) + x; "
        "hasil kalinya (x² + x) − x² = x sehingga bentuk asalnya menjadi x dibagi sekawannya.",
        "Pertama tuliskan bentuk selisih akarnya, lalu kalikan pembilang dan penyebut dengan "
        "sekawannya, kemudian sederhanakan hasil kalinya sehingga akarnya hilang, selanjutnya bagi "
        "tiap suku dengan suku dominan pada penyebut yang baru, dan simpulkan nilai akhirnya yaitu "
        "lim = 1/2",
        "Contoh: Contoh pertama menghitung √(x² + x) − x untuk x yang membesar dan memperoleh "
        "0,48808848 pada x = 10, 0,49875621 pada x = 100, serta 0,49987506 pada x = 1000 sehingga "
        "mendekati 1/2; contoh kedua menunjukkan pengurangan langsung tanpa sekawan memberi bentuk "
        "yang tidak dapat disimpulkan sehingga jalannya buntu. Latihan: tentukan lim x→3⁻ (x + 2)/(x "
        "− 3)².",
        "Penanganan dikerjakan sampai nilainya berupa bilangan hingga, tanpa pembahasan bentuk tak "
        "tentu lain yang melibatkan fungsi trigonometri. Perkalian sekawan dan pola selisih pangkat "
        "yang menjadi alat utamanya diterima sebagai bahan yang sudah tersedia, dan tidak dibahas di "
        "sini karena tuntas di: Buku 01 Bab 6 untuk faktorisasi dan Buku 01 Bab 4 untuk "
        "rasionalisasi.",
        "Rasionalisasi dengan sekawan yang menjadi kunci bentuk ini adalah teknik yang sama dengan "
        "Bab 5 buku ini, sedangkan sekawan kuadrat dan pola selisih kuadrat untuk merasionalkan "
        "dijelaskan di Buku 01 Bab 4",
        "Mengurangkan dua keadaan tanpa batas lalu menyimpulkan hasilnya nol; mengalikan dengan "
        "sekawan hanya pada salah satu ruas sehingga kesamaannya rusak; berhenti pada bentuk pecahan "
        "tanpa melanjutkan pembagian oleh suku dominannya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot "
        "tegak.",
    ),
    s(
        "Kasus batas: sinus satu per x tanpa redaman di titik nol",
        "Menutup bab ini dengan sebuah fungsi yang berosilasi tanpa redaman di titik nol, untuk "
        "menunjukkan bahwa mendekati sebuah titik tidak selalu berarti mendekati satu nilai",
        [
            "Perilaku sinus dengan argumen yang membesar tanpa batas",
            "Dua kelompok masukan yang memberi nilai berbeda",
            "Alasan limitnya tidak ada",
            "Pembedanya dari osilasi yang teredam",
        ],
        "Osilasi tanpa redaman adalah keadaan nilai yang berayun antara dua batas tanpa selisih yang "
        "mengecil; redaman adalah faktor yang memaksa amplitudo ayunannya menuju nol. fungsinya "
        "ditulis sin(1/x) untuk x ≠ 0; kelompok masukan pertama memberi nilai 1 dan kelompok kedua "
        "memberi nilai −1; pernyataan penolakannya ditulis limitnya tidak ada.",
        "Pertama tentukan masukan yang membuat argumennya sebuah kelipatan tertentu, lalu susun dua "
        "kelompok masukan yang keduanya menuju nol, kemudian hitung nilai fungsinya pada tiap "
        "kelompok yaitu sin(π/2) = 1 dan sin(3π/2) = −1, selanjutnya uji apakah kedua kelompok itu "
        "memberi nilai yang sama, dan simpulkan limitnya tidak ada",
        "Contoh: Contoh pertama memakai sin(1/x) dengan masukan x = 0,63661977 yang memberi argumen "
        "π/2 dan nilai 1, lalu masukan x = 0,21220659 yang memberi argumen 3π/2 dan nilai −1, padahal "
        "keduanya menuju nol; contoh kedua memakai masukan x = 0,31830989 yang memberi nilai 0 untuk "
        "menunjukkan ayunannya melewati setiap nilai di antara −1 dan 1. Latihan: jelaskan mengapa "
        "lim x→0 1/x tidak sama dengan tak hingga.",
        "Penolakan dikerjakan sampai dua kelompok masukan dengan nilai berbeda ditemukan, tanpa "
        "pembahasan fungsi lain yang berosilasi tanpa batas. Sifat periodik sinus yang membuat "
        "ayunannya berulang diterima sebagai bahan baca, dan sifat itu tidak dibahas di sini karena "
        "tuntas di: Buku 01 Bab 14.",
        "Osilasi dengan amplitudo meredam yang menjadi pembanding kasus ini dijepit memakai teorema "
        "pada Bab 6 buku ini, sedangkan ukuran radian dan nilai eksak sudut istimewa pada sinus "
        "dijelaskan di Buku 01 Bab 15",
        "Menyatakan limitnya nol karena fungsinya terbatas di antara −1 dan 1; mengira osilasi yang "
        "cepat sama saja dengan osilasi yang teredam; memakai tabel nilai yang terlalu jarang "
        "sehingga ayunannya tidak tampak sama sekali",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 limit tak hingga dan asimtot "
        "tegak.",
    ),
)

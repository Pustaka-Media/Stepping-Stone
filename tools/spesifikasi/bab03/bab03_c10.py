# -*- coding: utf-8 -*-
"""bab03_c10.py — Bab 10 Buku 03: Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak."""

from _umum import bab, s

BAB = bab(
    "Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak",
    "Kecacatan yang lahir ketika aturan fungsi berganti di sebuah titik diperiksa satu per satu, "
    "yaitu besarnya loncatan antara dua sisi, fungsi sepotong bersyarat, dan sudut pada grafik "
    "nilai mutlak, dan pembaca dapat menghitung besar loncatan dari dua limit satu sisi, "
    "menuliskan aturan tiap wilayah dengan syarat yang tepat, serta memutuskan apakah sebuah "
    "titik sudut masih kontinu meskipun limit kemiringannya tidak ada, dan Notasi kurung kurawal "
    "dan grafik fungsi lantai maupun fungsi atap diterima sebagai bahan baca yang sudah tersedia.",
    s(
        "Besar loncatan dan cara menghitungnya dari dua limit satu sisi",
        "Memberi ukuran tunggal bagi kecacatan yang tidak dapat dihapus, yaitu selisih antara limit "
        "kanan dan limit kiri, sehingga pembaca dapat menyatakan besarnya loncatan sebagai sebuah "
        "bilangan",
        [
            "Pengertian besar loncatan sebagai selisih dua limit satu sisi, cara menghitungnya",
            "Tafsiran tandanya sebagai arah loncatan",
            "Pembedaannya dari titik yang tidak meloncat sama sekali",
        ],
        "Loncatan adalah kecacatan yang kedua limit satu sisinya ada tetapi tidak sama; besar "
        "loncatan adalah selisih limit kanan dikurangi limit kiri; titik tanpa loncatan memberi "
        "selisih nol. limit kiri dan limit kanan ditulis terpisah di titik a; besar loncatannya "
        "ditulis sebagai selisih keduanya dan diberi tanda; loncatan yang naik bernilai positif dan "
        "yang turun bernilai negatif.",
        "Pertama hitung limit kiri di titik yang diperiksa, lalu hitung limit kanannya, kemudian "
        "kurangkan keduanya yaitu besar loncatan = limit kanan − limit kiri, selanjutnya uji tanda "
        "selisih itu untuk menentukan arah loncatannya, dan simpulkan apakah titiknya meloncat atau "
        "tidak dari besar yang diperoleh",
        "Contoh: Contoh pertama menghitung besar loncatan fungsi lantai di x = 2 dengan limit kiri 1 "
        "dan limit kanan 2 sehingga selisihnya 1 untuk loncatan yang naik; contoh kedua memeriksa "
        "titik x = 2,5 pada fungsi yang sama dan memperoleh limit kiri 2 serta limit kanan 2 sehingga "
        "selisihnya 0 dan titiknya tidak meloncat. Latihan: klasifikasikan ketakkontinuan f(x) = (x² "
        "− 1)/(x − 1) di x = 1.",
        "Perhitungan dikerjakan sampai besarnya loncatan berupa angka, sedangkan penggolongan "
        "kecacatannya sendiri tidak diulang karena sudah ditetapkan pada subbab terdahulu di bab ini. "
        "Kedua limit satu sisi dianggap berhingga, dan notasi serta grafik fungsi lantai yang menjadi "
        "contoh utamanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18.",
        "Limit kiri dan limit kanan yang menjadi bahan perhitungannya ditetapkan pada Bab 3 buku ini, "
        "sedangkan penafsiran selisih dua nilai sebagai sebuah jarak dijelaskan di Buku 01 Bab 2",
        "Menghitung besar loncatan sebagai selisih nilai fungsi dan bukan sebagai selisih kedua limit "
        "satu sisinya; melupakan tanda selisihnya sehingga arah loncatan tidak terbaca; menyatakan "
        "sebuah titik meloncat padahal kedua limit satu sisinya sama",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.",
    ),
    s(
        "Fungsi sepotong dua aturan pada titik pergantian",
        "Menerapkan perhitungan loncatan pada fungsi yang aturannya berganti di satu titik, sehingga "
        "pembaca dapat memutuskan kekontinuannya dan menyebutkan besar ketidakcocokan kedua sisinya",
        [
            "Pembacaan notasi dua aturan beserta syarat wilayahnya",
            "Evaluasi tepat di titik pergantian",
            "Perhitungan kedua limit satu sisi dari aturan yang berbeda, dan keputusan akhirnya",
        ],
        "Fungsi sepotong adalah fungsi yang aturannya bergantung pada wilayah masukan; titik "
        "pergantian adalah batas antara dua wilayah itu; aturan yang memuat titik pergantian "
        "menentukan nilai fungsinya. kedua aturannya ditulis dengan syarat wilayah masing-masing; "
        "titik pergantiannya ditulis x = a; nilai fungsinya di titik itu diambil dari aturan yang "
        "syaratnya memuat titik tersebut.",
        "Pertama tulis kedua aturan beserta syarat wilayahnya, lalu tentukan aturan mana yang berlaku "
        "tepat di titik pergantian, kemudian hitung limit kiri dari aturan sebelah kiri dan limit "
        "kanan dari aturan sebelah kanan, selanjutnya uji kesamaannya dengan nilai f(a), dan "
        "simpulkan kontinu atau meloncat beserta besarnya",
        "Contoh: Contoh pertama memakai fungsi bernilai x + 1 untuk x < 2 dan 7 − x untuk x ≥ 2 "
        "dengan limit kiri 3, limit kanan 5, dan f(2) = 5 sehingga loncatannya 2 dan fungsinya "
        "kontinu dari kanan saja; contoh kedua memeriksa f(1,9) = 2,9 dan f(2,1) = 4,9 untuk "
        "menunjukkan kedua sisi mendekati nilai yang berlainan. Latihan: klasifikasikan "
        "ketakkontinuan fungsi lantai di x = 3.",
        "Pemeriksaan dikerjakan pada fungsi dengan dua aturan saja, sedangkan keluarga fungsi yang "
        "aturannya berganti lebih dari sekali tidak dikerjakan pada subbab ini. Tiap aturan hanya "
        "berlaku pada wilayahnya sendiri, dan cara menetapkan wilayah itu dari sebuah pertidaksamaan "
        "tidak dibahas di sini karena tuntas di: Buku 01 Bab 3.",
        "Tiga syarat yang diuji pada titik pergantian ini adalah syarat yang sama dengan yang dipakai "
        "pada Bab 9 buku ini, sedangkan notasi kurung kurawal untuk aturan per wilayah dijelaskan di "
        "Buku 01 Bab 18",
        "Mengevaluasi titik pergantian dengan aturan wilayah sebelah kiri padahal syaratnya memuat "
        "wilayah kanan; menghitung kedua limit satu sisi dari aturan yang sama sehingga loncatannya "
        "tampak nol; menuliskan syarat wilayah yang tumpang tindih sehingga nilai fungsinya menjadi "
        "ganda",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.",
    ),
    s(
        "Nilai mutlak sebagai sumber sudut dan loncatan kemiringan",
        "Membedakan dua perkara yang sering tertukar, yaitu fungsi yang tetap kontinu di sebuah titik "
        "tetapi kemiringannya meloncat di titik itu sehingga grafiknya membentuk sudut",
        [
            "Nilai mutlak sebagai fungsi sepotong",
            "Titik sudut pada grafiknya",
            "Kekontinuan yang tetap terpenuhi di titik itu",
            "Loncatan kemiringan yang membuat turunannya tidak ada",
        ],
        "Titik sudut adalah titik tempat grafik berbelok tajam karena kemiringan kedua sisinya "
        "berbeda; nilai mutlak mengubah setiap masukan negatif menjadi positif; kemiringan adalah "
        "rasio perubahan nilai terhadap perubahan masukan. nilai mutlak ditulis |x| dengan dua aturan "
        "yaitu −x untuk x < 0 dan x untuk x ≥ 0; kemiringan kiri dan kemiringan kanan di titik sudut "
        "ditulis sebagai dua bilangan yang berlawanan tanda.",
        "Pertama tulis nilai mutlak sebagai fungsi sepotong dengan dua aturan, lalu hitung nilai "
        "fungsinya di titik sudut yaitu |0| = 0, kemudian bandingkan dengan kedua limit satu sisinya "
        "yang keduanya juga 0, selanjutnya uji kemiringan kiri dan kanan di titik itu, dan simpulkan "
        "bahwa fungsinya kontinu tetapi kemiringannya meloncat",
        "Contoh: Contoh pertama memeriksa |x| di x = 0 dengan nilai fungsi 0, limit kiri 0, dan limit "
        "kanan 0 sehingga kontinu, tetapi kemiringan kirinya −1 dan kemiringan kanannya 1 untuk "
        "selisih 2; contoh kedua memeriksa |x − 2| di x = 2 yang juga bersudut di titik itu karena "
        "kemiringannya berpindah dari −1 ke 1. Latihan: klasifikasikan ketakkontinuan f(x) = 1/x² di "
        "x = 0.",
        "Pemeriksaan dikerjakan sampai pembaca dapat menyatakan titik sudutnya kontinu tetapi tidak "
        "mulus, sedangkan pengertian turunan sebagai sebuah limit tidak diturunkan di sini. "
        "Pengertian kemiringan sebagai rasio perubahan diterima sebagai bahan yang sudah dikenal, dan "
        "penurunannya dari dua titik pada sebuah garis tidak dibahas di sini karena tuntas di: Buku "
        "01 Bab 8.",
        "Perhitungan selisih dua nilai satu sisi yang dipakai untuk menyatakan loncatan kemiringan "
        "ini mengikuti cara Subbab A di bab ini, sedangkan ketiadaan turunan di sebuah titik sudut "
        "dijelaskan di Buku 04 Bab 1",
        "Menyatakan fungsi nilai mutlak tidak kontinu di titik sudut karena gambarnya tampak patah; "
        "menyamakan loncatan kemiringan dengan loncatan nilai fungsi; mengira setiap fungsi yang "
        "bersudut pasti gagal memenuhi syarat kekontinuan",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.",
    ),
    s(
        "Fungsi tangga dan keluarga loncatan yang berulang",
        "Memperlihatkan bahwa loncatan tidak selalu tunggal, karena ada fungsi yang meloncat berulang "
        "kali dengan ukuran yang sama sehingga kecacatannya membentuk sebuah keluarga",
        [
            "Fungsi tangga sebagai pengulangan loncatan pada jarak yang teratur",
            "Cara menentukan letak tiap titik loncatannya, ukuran loncatannya",
            "Akibatnya terhadap kekontinuan di titik lain",
        ],
        "Fungsi tangga adalah fungsi yang nilainya tetap pada tiap wilayah lalu meloncat di batas "
        "wilayah itu; jarak antar loncatan adalah selisih dua titik loncatan yang berurutan; ukuran "
        "tiap loncatannya sama. letak loncatan fungsi lantai dari 2x ditulis pada kelipatan 0,5; "
        "ukuran tiap loncatannya ditulis sebagai selisih dua nilai utuh yang berurutan yaitu 1.",
        "Pertama tulis aturan fungsi tangganya, lalu tentukan himpunan titik tempat aturannya "
        "berganti, kemudian hitung limit kiri dan limit kanan di salah satu titik itu sehingga "
        "selisihnya = 1, selanjutnya uji apakah selisih yang sama muncul di setiap titik loncatan, "
        "dan simpulkan ukuran serta jarak yang berlaku bagi seluruh keluarganya",
        "Contoh: Contoh pertama memakai fungsi lantai dari 2x yang meloncat di x = 0,5 lalu 1 lalu "
        "1,5 lalu 2 dengan ukuran 1 di tiap titiknya, dan di x = 1 limit kirinya 1 serta limit "
        "kanannya 2 untuk selisih 1; contoh kedua membandingkannya dengan fungsi lantai biasa yang "
        "meloncat hanya di bilangan bulat sehingga jaraknya 1. Latihan: tentukan jenis ketakkontinuan "
        "f(x) = (x + 1)/(x² − 1) di x = −1 dan di x = 1.",
        "Pemeriksaan dikerjakan pada satu keluarga fungsi tangga dengan jarak loncatan yang tetap, "
        "sedangkan keluarga yang jarak loncatannya mengecil tidak dikerjakan pada subbab ini. "
        "Loncatan yang berulang ini dianggap teratur dengan jarak yang tetap, dan sifat keteraturan "
        "yang membuat polanya berulang tidak dibahas di sini karena tuntas di: Buku 01 Bab 14.",
        "Pemeriksaan di satu titik pergantian yang kemudian diulang pada seluruh keluarga ini "
        "mengikuti cara Subbab B di bab ini, sedangkan alat yang memastikan sebuah fungsi selalu naik "
        "sehingga tiap loncatannya positif dijelaskan di Buku 06 Bab 3",
        "Menganggap fungsi tangga hanya punya satu titik loncatan karena gambar yang tersedia terlalu "
        "sempit; menghitung ukuran loncatan dari nilai fungsi dan bukan dari selisih kedua limit satu "
        "sisinya; menyatakan fungsi tangga tidak kontinu di setiap titik padahal ia kontinu di dalam "
        "tiap wilayahnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.",
    ),
    s(
        "Kasus batas: fungsi signum di titik nol",
        "Menguji sebuah fungsi yang loncatannya sebesar mungkin untuk nilainya yang terbatas, dan "
        "menunjukkan bahwa memberi nilai di titik nol tidak menghapus kecacatannya",
        [
            "Aturan fungsi signum pada tiga wilayah",
            "Kedua limit satu sisinya di titik nol",
            "Nilai yang ditetapkan di titik itu",
            "Alasan kecacatannya tetap tidak dapat dihapus",
        ],
        "Fungsi signum bernilai −1 untuk masukan negatif, bernilai 0 di titik nol, dan bernilai 1 "
        "untuk masukan positif; ia disebut juga fungsi tanda; loncatannya di titik nol berukuran 2. "
        "aturannya ditulis tiga baris dengan syarat wilayah x < 0, x = 0, dan x > 0; untuk x ≠ 0 "
        "fungsinya dapat ditulis sebagai nilai mutlak x dibagi x; kedua limit satu sisinya ditulis −1 "
        "dan 1.",
        "Pertama tulis ketiga aturan fungsi signum beserta syarat wilayahnya, lalu hitung limit kiri "
        "di titik nol yang bernilai −1, kemudian hitung limit kanan yang bernilai 1, selanjutnya uji "
        "selisih keduanya yaitu 1 − (−1) = 2, dan simpulkan bahwa kecacatannya berupa loncatan yang "
        "tidak dapat dihapus",
        "Contoh: Contoh pertama memeriksa fungsi signum di x = 0 dengan limit kiri −1, limit kanan 1, "
        "dan nilai fungsi 0 sehingga selisih kedua sisinya 2 untuk loncatan yang tidak terhapus; "
        "contoh kedua memeriksa x = 2,5 dan x = −2,5 yang masing-masing memberi nilai 1 dan −1 "
        "sehingga fungsinya tetap di dalam tiap wilayahnya. Latihan: jelaskan mengapa ketakkontinuan "
        "tak hingga tidak dapat diperbaiki dengan menetapkan satu nilai fungsi.",
        "Kasus ini dikerjakan sampai pembaca dapat memutuskan jenis kecacatannya dan menyadari bahwa "
        "pengisian nilai tidak menolong, tanpa pembahasan fungsi tanda pada bentuk lain. Nilai mutlak "
        "dipakai untuk menuliskan fungsi ini dalam satu rumus, dan sifat nilai mutlak sebagai jarak "
        "antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2.",
        "Penggolongan kecacatan yang menempatkan kasus ini sebagai sebuah loncatan mengikuti "
        "penggolongan pada Bab 9 buku ini, sedangkan sifat fungsi signum sebagai fungsi ganjil "
        "dijelaskan di Buku 01 Bab 14",
        "Mengira penetapan nilai 0 di titik nol sudah membuat fungsi signum kontinu di sana; menyebut "
        "loncatan berukuran 2 sebagai kecacatan yang dapat dihapus karena nilainya terbatas; menulis "
        "fungsi signum sebagai nilai mutlak dibagi x tanpa mengecualikan titik nol dari domainnya",
        "Strang dan Herman, *Calculus Volume 1*, OpenStax (2016), §2.4 klasifikasi diskontinuitas.",
    ),
)

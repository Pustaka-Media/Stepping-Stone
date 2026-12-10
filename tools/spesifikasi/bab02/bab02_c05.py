# -*- coding: utf-8 -*-
"""bab02_c05.py — Bab 5 Buku 02: Fungsi sepotong: aturan per bagian dan grafiknya."""

from _umum import bab, s

BAB = bab(
    "Fungsi sepotong: aturan per bagian dan grafiknya",
    "Fungsi sepotong dibaca sebagai daftar aturan yang masing-masing berlaku pada selangnya "
    "sendiri, dan bab ini melatih cara menggambar tiap bagian hanya pada selang kekuasaannya "
    "serta menandai ujung mana yang diikutkan, dan pembaca juga dilatih menuliskan kembali aturan "
    "sepotong dari sebuah gambar yang diberikan, dan fungsi lantai dihadirkan sebagai aturan "
    "sepotong dengan bagian yang tidak berhingga banyaknya, sehingga cara membacanya tidak "
    "berhenti pada daftar baris yang tertulis. Penulisan nilai mutlak sebagai fungsi sepotong "
    "tuntas di Buku 01 Bab 18; akibat kepotongan aturan pada kekontinuan digarap di Buku 03 Bab "
    "10.",
    s(
        "Bentuk umum sebuah aturan yang berganti pada titik tertentu",
        "Menetapkan bentuk umum sebuah fungsi sepotong sebagai daftar aturan yang masing-masing "
        "berlaku pada selangnya sendiri, lengkap dengan cara membaca syarat selang sebelum aturan "
        "mana pun dipakai menghitung",
        [
            "Penulisan aturan berganti dengan kurung kurawal",
            "Arti tiap baris aturan beserta selangnya",
            "Kewajiban selang-selang itu tidak tumpang tindih",
            "Cara memilih baris yang benar untuk satu masukan yang diberikan",
        ],
        "Fungsi sepotong adalah fungsi yang aturannya berganti dari satu selang ke selang lain, "
        "sedangkan titik ganti adalah batas tempat satu baris aturan berhenti berlaku dan baris "
        "berikutnya mulai berlaku. f(x) = x + 3 untuk x < 0; f(x) = 1 untuk 0 ≤ x < 2; f(x) = 2x − 3 "
        "untuk x ≥ 2; titik gantinya x = 0 dan x = 2; nilai ujungnya f(0) = 1 dan f(2) = 1.",
        "Pertama baca syarat selang tiap baris sebelum menyentuh rumusnya, lalu tentukan baris yang "
        "memuat masukan yang diberikan, kemudian hitung dengan baris itu saja misalnya f(3) = 2(3) − "
        "3 = 3 dan f(−1) = −1 + 3 = 2, selanjutnya periksa nilai pada titik ganti yaitu f(0) = 1 dan "
        "f(2) = 1, dan simpulkan bahwa satu masukan selalu dikerjakan oleh tepat satu baris",
        "Contoh: Contoh pertama menghitung f(−2) = 1 dan f(1) = 1 untuk fungsi tiga bagian di atas "
        "yang berlaku untuk setiap x real; contoh kedua memakai aturan biaya parkir 5000 untuk jam "
        "pertama dan 3000 per jam berikutnya yang berlaku untuk lama parkir positif, sehingga dua jam "
        "pertama menelan 5000 dan jam ketiga menambahnya menjadi 8000. Latihan: hitung f(−1) dan f(2) "
        "untuk f(x) = x + 1 bila x < 1 dan f(x) = 2x untuk x ≥ 1.",
        "Bentuk umum dibahas pada fungsi tiga bagian dengan batas selang bilangan bulat, dan "
        "pembuktian bahwa gabungan selangnya menutupi seluruh domain tidak diformalkan di subbab ini. "
        "Selang tiap baris dinyatakan dengan ketaksamaan sederhana dan titik gantinya berhingga "
        "banyaknya, sedangkan penulisan nilai mutlak sebagai aturan sepotong tidak dibahas di sini "
        "karena tuntas di: Buku 01 Bab 18.",
        "Aturan yang berbeda per selang sebagai bahan dasar bentuk ini diberikan di Buku 01 Bab 18, "
        "sedangkan cara menggambar tiap bagiannya pada selangnya sendiri dikerjakan di Subbab B di "
        "bab ini",
        "Memakai baris aturan tanpa membaca syarat selangnya lebih dulu sehingga masukan negatif "
        "dikerjakan rumus selang positif; menggabungkan dua baris pada satu masukan yang sama karena "
        "selangnya ditulis tumpang tindih; menganggap titik ganti otomatis milik kedua baris yang "
        "bertemu di titik itu",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "fungsi sepotong.",
    ),
    s(
        "Menggambar tiap bagian pada selangnya sendiri",
        "Melatih menggambar tiap bagian sebuah fungsi sepotong hanya pada selang tempat bagian itu "
        "berlaku, sehingga tidak ada ruas kurva yang digambar melampaui wilayah kekuasaan aturannya "
        "sendiri",
        [
            "Urutan menggambar bagian demi bagian",
            "Pemotongan ruas kurva tepat pada titik ganti",
            "Pemakaian nilai ujung tiap bagian sebagai penanda mulai dan berhenti",
            "Pemeriksaan bahwa gambar gabungannya tidak memuat ruas ganda",
        ],
        "Ruas gambar adalah potongan kurva yang berasal dari satu baris aturan, dan ruas itu hanya "
        "sah digambar pada selang barisnya, sedangkan di luar selang itu kurva yang sama tidak "
        "mempunyai arti bagi fungsi sepotongnya. bagian pertama y = x + 3 pada x < 0 berakhir menuju "
        "titik (0, 3) yang tidak diikutkan; bagian datar y = 1 pada 0 ≤ x < 2; bagian ketiga y = 2x − "
        "3 mulai dari titik penuh (2, 1).",
        "Pertama hitung nilai ujung tiap bagian yaitu menuju 3 dari kiri pada x = 0 dan tepat 1 pada "
        "x = 2, lalu gambar bagian pertama hanya untuk x < 0 dan berhenti sebelum titik (0, 3), "
        "kemudian gambar bagian datar dari (0, 1) sampai sebelum (2, 1), selanjutnya gambar bagian "
        "ketiga mulai dari (2, 1) ke kanan, dan simpulkan bahwa gambar gabungan tidak memuat satu pun "
        "ruas di luar selangnya",
        "Contoh: Contoh pertama menggambar f(x) = x + 3 untuk x < 0, f(x) = 1 untuk 0 ≤ x < 2, dan "
        "f(x) = 2x − 3 untuk x ≥ 2 yang berlaku untuk x real dan memperlihatkan loncatan turun dari "
        "ketinggian 3 ke ketinggian 1 pada x = 0; contoh kedua menggambar aturan dua bagian y = 4 − x "
        "untuk x ≤ 1 dan y = 2x untuk x > 1 yang berlaku untuk x real dengan nilai sambung 3 pada x = "
        "1 dari kedua sisi. Latihan: gambar f(x) = x + 1 untuk x < 0 dan f(x) = x² untuk x ≥ 0 pada "
        "satu bidang.",
        "Penggambaran dikerjakan pada bagian garis lurus dan satu bagian datar, sedangkan bagian "
        "berbentuk kurva lengkung digambar dengan titik ujung dan satu titik tengah tanpa analisis "
        "bentuk lebih jauh. Tiap bagian adalah garis lurus atau kurva yang sudah dikenal bentuk "
        "dasarnya, sedangkan penandaan lingkaran terbuka dan penuh sebagai lambang resmi sebuah cacat "
        "gambar tidak dibahas di sini karena tuntas di: Buku 02 Bab 18 pada penandaan lubang dan "
        "loncatan.",
        "Lambang lingkaran terbuka dan penuh dibakukan pada Bab 18 buku ini yang didefinisikan pada "
        "bab penandaan lubang dan loncatan itu, sedangkan penggolongan loncatan sebagai "
        "diskontinuitas digarap di Buku 03 Bab 10",
        "Memperpanjang ruas sebuah bagian melewati titik gantinya karena kurvanya tampak belum "
        "selesai; menggambar kedua bagian sampai titik ganti yang sama tanpa memeriksa nilai mana "
        "yang benar-benar dicapai; menghubungkan ujung dua bagian dengan ruas tegak buatan yang tidak "
        "berasal dari aturan mana pun",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "fungsi sepotong.",
    ),
    s(
        "Ujung yang diikutkan dan ujung yang ditinggalkan pada tiap bagian",
        "Menegaskan bahwa pada titik ganti hanya satu nilai yang menjadi milik fungsi, sehingga ujung "
        "yang diikutkan dan ujung yang ditinggalkan wajib dibedakan baik pada aturan tertulis maupun "
        "pada gambarnya",
        [
            "Arti tanda sama dengan pada syarat selang",
            "Pasangan lingkaran penuh dan lingkaran terbuka pada satu masukan yang sama",
            "Akibatnya pada nilai fungsi di titik ganti",
            "Cara memeriksa keikutsertaan dari aturan tertulis",
        ],
        "Ujung yang diikutkan adalah ujung selang yang nilai fungsinya benar-benar dicapai dan "
        "digambar sebagai titik penuh, sedangkan ujung yang ditinggalkan adalah ujung yang hanya "
        "didekati dan digambar sebagai lingkaran terbuka. pada x = 0 nilai yang dicapai f(0) = 1 dari "
        "baris datar; nilai yang ditinggalkan adalah limit kiri 3 dari baris x + 3; pada x = 2 nilai "
        "yang dicapai f(2) = 1 dari baris 2x − 3.",
        "Pertama cari baris yang syarat selangnya memuat tanda sama dengan pada titik ganti, lalu "
        "hitung nilai baris itu sehingga f(0) = 1 dan f(2) = 1, kemudian hitung nilai baris "
        "tetangganya pada titik yang sama yaitu 0 + 3 = 3 untuk perbandingan, selanjutnya tandai "
        "nilai pertama sebagai titik penuh dan nilai kedua sebagai lingkaran terbuka, dan simpulkan "
        "bahwa fungsi hanya mempunyai satu nilai pada titik gantinya",
        "Contoh: Contoh pertama menentukan f(0) = 1 pada fungsi tiga bagian Bab ini yang berlaku "
        "untuk x real, bukan 3, karena baris datar memuat tanda sama dengan; contoh kedua memakai "
        "aturan y = x untuk x < 1 dan y = 5 untuk x ≥ 1 yang berlaku untuk x real, sehingga nilai "
        "pada titik ganti adalah 5 dan angka 1 hanya menjadi lingkaran terbuka. Latihan: tentukan "
        "f(0) pada fungsi yang bernilai x + 1 untuk x < 0, 2 untuk x = 0, dan x² untuk x > 0.",
        "Keikutsertaan dibahas pada titik ganti tunggal dan ganda dengan nilai yang berbeda, "
        "sedangkan penggolongan resmi akibatnya bagi kekontinuan diserahkan seluruhnya kepada buku "
        "tentang limit. Titik ganti yang dibahas mempunyai tepat dua baris yang bertemu, sedangkan "
        "penggolongan loncatan sebagai satu jenis diskontinuitas tidak dibahas di sini karena tuntas "
        "di: Buku 03 Bab 10.",
        "Ujung terbuka dan ujung tertutup pada pembacaan sebuah selang dikerjakan di Bab 3 buku ini, "
        "sedangkan akibat keikutsertaan ujung bagi kekontinuan satu titik digarap di Buku 03 Bab 9",
        "Menganggap nilai fungsi pada titik ganti adalah nilai baris yang gambarnya tampak lebih "
        "panjang; menandai kedua ujung pada satu masukan sebagai titik penuh sehingga gambarnya "
        "memberi dua nilai; menulis syarat selang tanpa tanda sama dengan di baris mana pun sehingga "
        "titik gantinya hilang dari domain",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "fungsi sepotong.",
    ),
    s(
        "Menulis sebuah aturan sepotong dari gambar yang diberikan",
        "Melatih arah kerja sebaliknya yaitu menuliskan aturan sepotong dari sebuah gambar yang "
        "diberikan, dengan membaca tiap ruasnya beserta selang dan keikutsertaan ujungnya satu demi "
        "satu",
        [
            "Pembacaan kemiringan dan titik potong tiap ruas garis dari gambarnya",
            "Penentuan selang tiap ruas dari letak ujungnya",
            "Penulisan syarat selang yang setia pada lingkaran penuh dan terbuka",
            "Pemeriksaan ulang dengan menggambar kembali",
        ],
        "Menulis aturan dari gambar berarti menerjemahkan tiap ruas yang tampak menjadi satu baris "
        "rumus beserta selangnya, dan hasil terjemahan itu benar hanya bila gambar ulang dari aturan "
        "tertulisnya sama dengan gambar asal. ruas kiri pada gambar terbaca y = x + 3 untuk x < 0; "
        "ruas tengah terbaca y = 1 untuk 0 ≤ x < 2; ruas kanan terbaca y = 2x − 3 untuk x ≥ 2 dengan "
        "titik penuh di (2, 1).",
        "Pertama pisahkan gambar menjadi ruas-ruas pada titik gantinya yaitu x = 0 dan x = 2, lalu "
        "baca kemiringan dan potong sumbu tiap ruas sehingga ruas kiri memberi y = x + 3 dan ruas "
        "kanan memberi y = 2x − 3, kemudian tuliskan selang tiap ruas lengkap dengan tanda sama "
        "dengan pada baris pemilik titik ganti, selanjutnya gambar kembali aturan tertulis itu dan "
        "bandingkan titik demi titik, dan simpulkan bahwa terjemahan diterima hanya bila kedua gambar "
        "berimpit",
        "Contoh: Contoh pertama menuliskan aturan tiga bagian dari gambar beruas x + 3, datar 1, dan "
        "2x − 3 yang berlaku untuk x real lalu memeriksanya pada x = 3 yang memberi 3; contoh kedua "
        "membaca gambar dua ruas y = 4 − x untuk x ≤ 1 dan y = 2x untuk x > 1 yang berlaku untuk x "
        "real dan memeriksa titik sambungnya yang sama-sama memberi 3. Latihan: tuliskan aturan "
        "sepotong dari gambar yang bernilai −1 untuk x < 1, 0 untuk 1 ≤ x < 3, dan 2 untuk x ≥ 3.",
        "Gambar yang dibaca terdiri atas ruas garis lurus dan ruas datar, sedangkan ruas lengkung "
        "dibaca hanya bila bentuk dasarnya dikenali dari bab transformasi yang sudah lewat. Ruas pada "
        "gambar berupa garis lurus yang kemiringannya terbaca dari dua titik bertanda jelas, "
        "sedangkan penyusunan persamaan sebuah gelombang dari gambarnya tidak dibahas di sini karena "
        "tuntas di: Buku 02 Bab 14 pada transformasi grafik trigonometri.",
        "Kalibrasi skala sumbu sebelum sebuah gambar dibaca dikerjakan di Bab 2 buku ini, sedangkan "
        "pemilihan fungsi dasar dari bentuk keseluruhan sebuah gambar digarap di Buku 02 Bab 15 pada "
        "pembangunan persamaan dari grafik",
        "Membaca kemiringan dari gambar tanpa memeriksa skala kedua sumbu sehingga nilai "
        "kemiringannya keliru; menuliskan selang dari letak ruas tetapi lupa menyalin keikutsertaan "
        "ujungnya; menerima aturan tertulis tanpa menggambarnya kembali sehingga ruas yang tertukar "
        "selang tidak ketahuan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "fungsi sepotong.",
    ),
    s(
        "Kasus batas: fungsi lantai sebagai aturan sepotong dengan tak hingga bagian",
        "Memperlihatkan fungsi lantai sebagai aturan sepotong yang banyak bagiannya tidak berhingga, "
        "sehingga cara menggambar dan membacanya tidak dapat berhenti pada daftar baris yang ditulis "
        "satu demi satu",
        [
            "Definisi lantai sebagai bilangan bulat terbesar yang tidak melampaui masukannya",
            "Daftar nilai pada masukan bulat dan bukan bulat",
            "Bentuk anak tangga yang dihasilkannya",
            "Keikutsertaan ujung kiri tiap anak tangga",
        ],
        "Fungsi lantai memasangkan setiap bilangan real dengan bilangan bulat terbesar yang tidak "
        "lebih besar daripadanya, dan akibatnya nilainya tetap pada tiap selang satuan lalu melompat "
        "tepat pada tiap bilangan bulat. floor(−1,5) = −2; floor(−0,5) = −1; floor(0,5) = 0; "
        "floor(2,9) = 2; floor(3) = 3; anak tangganya y = 0 pada 0 ≤ x < 1 dan y = 1 pada 1 ≤ x < 2.",
        "Pertama cari bilangan bulat terbesar yang tidak melampaui masukan sehingga floor(2,9) = 2 "
        "dan floor(−0,5) = −1, lalu daftar nilai pada tiap selang satuan dari 0 sampai 3, kemudian "
        "gambar tiap nilai sebagai ruas datar yang ujung kirinya penuh dan ujung kanannya terbuka, "
        "selanjutnya periksa loncatan pada tiap bilangan bulat yaitu dari 0 ke 1 pada x = 1, dan "
        "simpulkan bahwa daftar barisnya tidak pernah selesai ditulis",
        "Contoh: Contoh pertama menggambar fungsi lantai pada selang −2 sampai 3 yang berlaku untuk x "
        "real dan menunjukkan nilai −2, −1, 0, 1, 2, serta 3 pada anak tangganya; contoh kedua "
        "memakai tarif angkutan 7000 per kilometer yang dibulatkan ke atas bagi jarak 2,3 kilometer "
        "yang berlaku untuk jarak positif, sehingga yang dibayar adalah tarif 3 kilometer yaitu "
        "21000. Latihan: hitung ⌊2,7⌋, ⌊−0,5⌋, dan ⌈2,1⌉ lalu jelaskan arti tiap hasil.",
        "Fungsi lantai digambar pada selang terbatas dengan anak tangga yang terhitung, sedangkan "
        "pembuktian sifat aljabar lantai dan pemakaiannya pada kekontinuan diserahkan kepada buku "
        "lain. Masukan yang digambar dibatasi pada selang yang memuat beberapa anak tangga saja, "
        "sedangkan akibat anak tangga itu pada kekontinuan dan limit satu sisi tidak dibahas di sini "
        "karena tuntas di: Buku 03 Bab 3 dan Buku 03 Bab 10.",
        "Bentuk tangga sebagai gambar yang dibaca dari tinggi dan letak anak tangganya yang "
        "didefinisikan pada Bab 6 buku ini, sedangkan penulisan nilai mutlak sebagai aturan sepotong "
        "yang menjadi pembanding bentuk ini diberikan di Buku 01 Bab 18",
        "Menganggap floor(−0,5) sama dengan 0 padahal bilangan bulat terbesar yang tidak melampauinya "
        "adalah −1; menggambar anak tangga dengan ujung kanan penuh sehingga satu masukan bulat "
        "tampak mempunyai dua nilai; menghubungkan ujung anak tangga yang berurutan dengan ruas "
        "miring buatan",
        "Stewart, Clegg, dan Watson, *Calculus: Early Transcendentals* 9e, Cengage (2021), §1.1 "
        "fungsi sepotong.",
    ),
)

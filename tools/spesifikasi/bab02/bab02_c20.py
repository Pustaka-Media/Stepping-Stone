# -*- coding: utf-8 -*-
"""bab02_c20.py — Bab 20 Buku 02: Grafik sebagai alat periksa hasil numerik dan aljabar."""

from _umum import bab, s

BAB = bab(
    "Grafik sebagai alat periksa hasil numerik dan aljabar",
    "Sebuah gambar dipakai sebagai pemeriksa silang atas hasil numerik dan aljabar, dengan "
    "membayangkan bentuk yang diharapkan sebelum menghitung lalu memperkirakan tanda dan besaran "
    "hasilnya dari sketsa, dan galat penyederhanaan yang mengubah bentuk grafik dikenali dengan "
    "membandingkan gambar sebelum dan sesudah langkah yang dicurigai, dan batas gambar sebagai "
    "alat periksa dinyatakan dengan tegas, dan hasil hitungan yang benar tetapi gambarnya "
    "menyesatkan karena pemotongan sumbu dihadirkan sebagai penutupnya. Akibat galat "
    "penyederhanaan tanpa syarat domain pada pecahan aljabar tuntas di Buku 01 Bab 7; pada titik "
    "lubang tuntas di Buku 01 Bab 21.",
    s(
        "Bentuk yang diharapkan dari sebuah aturan sebelum dihitung",
        "Menetapkan bentuk yang diharapkan dari sebuah aturan sebelum ia dihitung, yaitu membayangkan "
        "siluet, titik kunci, dan tanda nilai aturan itu sehingga hasil hitungan yang bertentangan "
        "dengan bayangan tersebut langsung dicurigai",
        [
            "Pembacaan fungsi dasar dan transformasi sebuah aturan sebagai ramalan bentuk",
            "Ramalan tanda nilai pada satu selang",
            "Ramalan titik potong dengan kedua sumbu",
            "Pencatatan ramalan itu sebelum perhitungan dimulai",
        ],
        "Bentuk yang diharapkan adalah gambaran kasar tentang gambar sebuah aturan sebelum aturan itu "
        "dihitung atau digambar, dan bentuk itu dipakai sebagai pembanding pertama bagi setiap hasil "
        "yang diperoleh kemudian. untuk y = 2(x − 1)² + 3 bentuk yang diharapkan adalah parabola "
        "membuka ke atas bertitik terendah (1, 3) dan tidak memotong sumbu masukan; nilai pada x = 0 "
        "diramalkan positif dan terbukti 5; untuk y = −2|x − 1| + 3 diramalkan huruf V terbalik "
        "bertitik tertinggi (1, 3).",
        "Pertama baca fungsi dasar dan transformasi aturan y = 2(x − 1)² + 3 yaitu parabola dengan "
        "skala 2, kanan 1, dan naik 3, lalu ramalkan titik kuncinya yaitu (1, 3) dan arah bukaannya "
        "ke atas, kemudian ramalkan tanda nilainya dari 2(x − 1)² + 3 ≥ 3 yaitu selalu positif, "
        "selanjutnya catat ramalan itu sebagai tiga pernyataan terpisah, dan simpulkan bahwa "
        "perhitungan yang memberi nilai negatif pada aturan itu patut dicurigai",
        "Contoh: Contoh pertama meramalkan y = 2(x − 1)² + 3 yang berlaku untuk x real sebagai "
        "parabola bertitik terendah (1, 3) yang tidak memotong sumbu masukan; contoh kedua meramalkan "
        "y = akar(x − 4) + 1 yang berlaku untuk x ≥ 4 sebagai cabang naik melambat bertitik awal (4, "
        "1) yang tidak pernah berada di bawah ketinggian 1. Latihan: ramalkan bentuk grafik y = −(x + "
        "1)² + 4 sebelum menghitung titik-titiknya.",
        "Ramalan dibuat untuk aturan yang fungsi dasarnya dikenal, sedangkan aturan yang belum "
        "dikenali bentuk dasarnya dinyatakan belum dapat diramal dan dikembalikan kepada pengenalan "
        "fungsi dasar. Aturan yang diramal ditulis dalam bentuk gabungan transformasi dari fungsi "
        "dasar yang dikenal, sedangkan memperkirakan tanda dan besaran sebuah hasil dari sketsanya "
        "tidak dibahas di sini karena tuntas di: Subbab B di bab ini.",
        "Mengenali fungsi dasar di dalam sebuah rumus majemuk dikerjakan di Bab 19 buku ini, "
        "sedangkan bentuk parabola beserta titik baliknya yang menjadi fungsi dasar paling sering "
        "diramal diberikan di Buku 01 Bab 9",
        "Menghitung lebih dulu tanpa ramalan apa pun sehingga hasil yang mustahil bentuknya diterima "
        "begitu saja; meramalkan bentuk dari satu suku rumus dan bukan dari fungsi dasar berikut "
        "transformasinya; menyatakan ramalan yang terlalu rinci sehingga perbedaan kecil pada gambar "
        "dianggap kesalahan hitung",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik sebagai alat "
        "periksa.",
    ),
    s(
        "Memperkirakan tanda dan besaran sebuah hasil dari sketsanya",
        "Melatih memperkirakan tanda dan besaran sebuah hasil dari sketsanya sebelum hasil itu "
        "dihitung teliti, sehingga jawaban numerik yang salah orde besar atau salah tanda tertangkap "
        "oleh gambar yang kasar sekalipun",
        [
            "Pembacaan kedudukan titik terhadap sumbu sebagai penentu tanda",
            "Pembandingan ketinggian dua titik sebagai penentu besaran relatif",
            "Penggunaan titik kunci sebagai patokan orde besar",
            "Batas ketelitian perkiraan yang hanya menuntut tanda dan orde",
        ],
        "Perkiraan dari sketsa adalah penentuan tanda dan orde besar sebuah nilai dari kedudukan "
        "titiknya pada gambar, dan perkiraan itu cukup kuat untuk menolak hasil yang salah tanda atau "
        "salah orde meskipun tidak memberi nilai yang teliti. pada sketsa y = 2(x − 1)² + 3 nilai "
        "pada x = 3 diperkirakan antara 9 dan 13 lalu hitungan memberi 11; nilai pada x = 0 "
        "diperkirakan positif antara 3 dan 7 lalu hitungan memberi 5; titik terendah (1, 3) menjadi "
        "patokan bawah.",
        "Pertama baca kedudukan titik sketsa pada masukan yang ditanyakan misalnya x = 3 yang berada "
        "jauh di kanan titik terendah (1, 3), lalu perkirakan ketinggiannya dari titik cabang yang "
        "sudah tertandai yaitu (2, 5) dan (3, 11), kemudian nyatakan perkiraannya sebagai selang 9 "
        "sampai 13 dengan tanda positif, selanjutnya bandingkan dengan hasil hitungan 11, dan "
        "simpulkan bahwa hitungan itu lolos perkiraan sketsa",
        "Contoh: Contoh pertama memperkirakan nilai y = 2(x − 1)² + 3 pada x = 3 yang berlaku untuk x "
        "real antara 9 dan 13 lalu menerima hitungan 11; contoh kedua memperkirakan nilai y = −2|x − "
        "1| + 3 pada x = 4 yang berlaku untuk x real sebagai negatif antara −5 dan −1 lalu menolak "
        "hitungan 3 yang salah tanda. Latihan: perkirakan nilai y = (x − 1)² + 2 pada x = 3 dari "
        "sketsanya lalu periksa dengan hitungan.",
        "Perkiraan dinyatakan dalam tanda dan selang kasar dan bukan nilai teliti, sedangkan hasil "
        "yang terletak sangat dekat dengan sumbu dinyatakan tidak dapat diperkirakan tandanya dari "
        "sketsa. Sketsa yang dipakai sudah lulus pemeriksaan titik uji, sedangkan galat "
        "penyederhanaan yang mengubah bentuk sebuah grafik tidak dibahas di sini karena tuntas di: "
        "Subbab C di bab ini.",
        "Memeriksa sebuah sketsa dengan beberapa titik uji terpilih dikerjakan di Bab 19 buku ini, "
        "sedangkan perilaku kurva polinomial di sekitar akarnya yang menjadi patokan perkiraan "
        "besaran diberikan di Buku 01 Bab 20",
        "Menuntut perkiraan sketsa memberi nilai teliti sehingga alat periksa ini ditinggalkan karena "
        "dianggap tidak berguna; memperkirakan besaran tanpa patokan titik kunci sehingga selang "
        "perkiraannya tidak berdasar; menerima hasil yang salah tanda karena merasa hitungan selalu "
        "lebih dapat dipercaya daripada gambar",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik sebagai alat "
        "periksa.",
    ),
    s(
        "Galat penyederhanaan yang mengubah bentuk sebuah grafik",
        "Mengenali galat penyederhanaan yang mengubah bentuk sebuah grafik, yaitu kesalahan mencoret "
        "atau memindahkan suku tanpa syaratnya yang membuat kurva hasil berbeda dari kurva aturan "
        "asal pada sebagian masukan",
        [
            "Pencoretan faktor sekutu tanpa mencatat syarat",
            "Pembagian kedua ruas dengan sebuah bentuk yang dapat bernilai nol",
            "Pengkuadratan yang menambah cabang",
            "Pembandingan gambar sebelum dan sesudah penyederhanaan sebagai cara menemukan galat itu",
        ],
        "Galat penyederhanaan yang mengubah bentuk adalah langkah aljabar yang menghasilkan aturan "
        "baru yang gambarnya tidak sama dengan gambar aturan asal, dan galat itu selalu meninggalkan "
        "masukan tempat kedua gambar berbeda. (x² − 9) dibagi (x − 3) menjadi x + 3 tanpa syarat "
        "membuat lubang pada (3, 6) hilang; nilai yang benar pada x = 3 tidak ada sedangkan aturan "
        "hasil memberi 6; pada x = 0 kedua aturan memberi 3 dan pada x = 4 memberi 7 sehingga hanya "
        "satu titik yang berbeda.",
        "Pertama tuliskan aturan asal beserta syaratnya yaitu (x² − 9) dibagi (x − 3) dengan x ≠ 3, "
        "lalu tuliskan aturan hasil penyederhanaan yaitu x + 3 tanpa syarat, kemudian gambar keduanya "
        "dan tandai titik (3, 6) yang ada pada gambar kedua tetapi tidak pada yang pertama, "
        "selanjutnya nyatakan langkah yang menghilangkan syarat itu sebagai galatnya, dan simpulkan "
        "bahwa dua aturan berbeda gambar tidak mungkin setara",
        "Contoh: Contoh pertama menemukan galat pada pencoretan (x² − 9) dibagi (x − 3) yang berlaku "
        "untuk x ≠ 3 karena gambar hasil menutup lubang pada (3, 6); contoh kedua menemukan galat "
        "pada penghilangan nilai mutlak sesudah pengkuadratan yang berlaku untuk x real karena gambar "
        "hasil kehilangan cabang kiri huruf V. Latihan: temukan galat penyederhanaan (x² − 16)/(x − "
        "4) = x + 4 yang menghapus lubang.",
        "Galat yang dibahas adalah galat yang mengubah himpunan titik kurva, sedangkan galat hitung "
        "angka yang tidak mengubah bentuk dinyatakan tertangkap oleh perkiraan tanda dan bukan oleh "
        "pembandingan gambar. Penyederhanaan yang diperiksa memuat faktor sekutu atau pembagian oleh "
        "bentuk yang dapat nol, sedangkan akibat galat penyederhanaan pada titik lubang sebuah fungsi "
        "rasional tidak dibahas di sini karena tuntas di: Buku 01 Bab 21.",
        "Rumus yang fungsi dasarnya tersamar oleh sebuah faktor sekutu dikerjakan di Bab 19 buku ini, "
        "sedangkan syarat keabsahan pemisahan cabang sebuah akar diberikan di Buku 01 Bab 12",
        "Membandingkan dua gambar hanya pada titik-titik yang jauh dari tempat syarat berlaku "
        "sehingga galatnya tidak terlihat; menyatakan dua aturan setara karena nilainya sama pada "
        "semua titik yang sempat diuji; memperbaiki galat dengan menambahkan kembali titik yang "
        "hilang sebagai titik penuh padahal titik itu adalah lubang",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik sebagai alat "
        "periksa.",
    ),
    s(
        "Batas sebuah gambar sebagai alat periksa dan kapan hitungan wajib dipakai",
        "Menetapkan batas sebuah gambar sebagai alat periksa, yaitu keadaan ketika dua hasil yang "
        "berbeda tampak sama pada gambar atau ketika ketelitian gambar tidak cukup sehingga hitungan "
        "yang wajib dipakai dan bukan gambar yang dipaksakan",
        [
            "Dua nilai yang berdekatan lebih rapat daripada ketebalan garis gambar",
            "Titik yang terletak sangat dekat dengan sumbu",
            "Gambar yang terpotong sebelum daerah yang ditanyakan",
            "Keputusan mengganti alat periksa menjadi hitungan pada keadaan itu",
        ],
        "Batas sebuah gambar sebagai alat periksa adalah perbedaan terkecil yang masih dapat "
        "dibedakan oleh gambar itu, dan hasil yang perbedaannya lebih kecil dari batas tersebut tidak "
        "dapat diputuskan benar atau salah oleh gambar. dua calon nilai 11,0 dan 11,2 pada gambar "
        "berskala 2 satuan per petak tidak dapat dibedakan; nilai pada x = 1,05 untuk y = −2|x − 1| + "
        "3 adalah 2,9 yang dekat dengan titik tertinggi 3; gambar yang berhenti pada x = 4 tidak "
        "memeriksa nilai pada x = 6.",
        "Pertama baca skala gambar yaitu 2 satuan per petak dan ketebalan garisnya, lalu nyatakan "
        "batas yang dapat dibedakannya kira-kira 0,4 satuan, kemudian bandingkan selisih dua calon "
        "hasil yaitu 11,2 − 11,0 = 0,2 dengan batas itu, selanjutnya nyatakan bahwa gambar tidak "
        "dapat memutuskan keduanya, dan simpulkan bahwa hitungan teliti wajib dipakai untuk "
        "pertanyaan itu",
        "Contoh: Contoh pertama menolak memutuskan antara hasil 11,0 dan 11,2 dari sebuah sketsa yang "
        "berlaku untuk gambar berskala 2 satuan per petak; contoh kedua menolak membaca nilai pada x "
        "= 6 dari gambar yang terpotong pada x = 4 yang berlaku untuk selang gambar itu saja lalu "
        "menggantinya dengan hitungan pada aturan asalnya. Latihan: jelaskan kapan sketsa berskala 2 "
        "satuan per petak tidak cukup memutuskan hasil 11,0 atau 11,2.",
        "Batas dinyatakan dari skala dan ketebalan garis gambar yang diberikan, sedangkan angka "
        "ketelitian bacaan sebuah sumbu tidak dihitung ulang karena sudah dibakukan pada bab "
        "kalibrasi. Skala dan ketebalan garis gambar dapat dibaca atau dinyatakan oleh pembuatnya, "
        "sedangkan batas ketelitian sebuah gambar dan kapan hitungan wajib dipakai tidak dibahas di "
        "sini karena tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik.",
        "Batas ketelitian sebuah gambar dan kapan hitungan wajib dipakai dikerjakan di Bab 2 buku "
        "ini, sedangkan akibat galat penyederhanaan tanpa syarat domain pada sebuah pecahan aljabar "
        "diberikan di Buku 01 Bab 7",
        "Memaksakan sebuah gambar memutuskan dua hasil yang lebih dekat daripada ketelitian gambar "
        "itu sendiri; menganggap gambar yang lebih besar otomatis lebih teliti tanpa memeriksa skala "
        "yang tertulis padanya; tetap memakai gambar yang terpotong untuk memeriksa daerah yang tidak "
        "digambarnya",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik sebagai alat "
        "periksa.",
    ),
    s(
        "Kasus batas: hasil hitungan yang benar namun gambarnya menyesatkan karena pemotongan sumbu",
        "Menghadirkan hasil hitungan yang benar tetapi gambarnya menyesatkan karena pemotongan sumbu, "
        "yaitu gambar yang sumbu ketinggiannya tidak mulai dari nol sehingga perbedaan kecil tampak "
        "besar dan perbandingan tinggi menjadi keliru",
        [
            "Pembacaan titik potong sumbu ketinggian sebelum ketinggian apa pun dibandingkan",
            "Pengaruh sumbu yang mulai dari nilai bukan nol pada kesan perbandingan dua batang atau dua "
            "titik",
            "Penggambaran ulang dengan sumbu utuh sebagai perbaikan",
        ],
        "Sumbu terpotong adalah sumbu yang titik awalnya bukan nol dan tidak digambar dari nol, dan "
        "gambar dengan sumbu terpotong mengecilkan atau membesarkan kesan perbedaan ketinggian tanpa "
        "mengubah angka yang tertulis. dua titik bernilai 11 dan 13 tampak berbeda dua kali lipat "
        "pada sumbu yang mulai dari 10 karena tinggi tergambarnya 1 dan 3; pada sumbu yang mulai dari "
        "0 tinggi tergambarnya 11 dan 13 dengan perbandingan yang sebenarnya; selisih kedua nilai "
        "tetap 2.",
        "Pertama baca titik mulai sumbu ketinggian pada gambar yaitu 10 dan bukan 0, lalu ukur tinggi "
        "tergambar kedua titik yaitu 11 − 10 = 1 dan 13 − 10 = 3, kemudian hitung perbandingan "
        "tergambarnya yaitu 3 dibagi 1 = 3 melawan perbandingan sebenarnya 13 dibagi 11, selanjutnya "
        "gambar ulang kedua titik pada sumbu yang mulai dari 0, dan simpulkan bahwa angka hitungan "
        "benar tetapi kesan gambarnya menyesatkan",
        "Contoh: Contoh pertama membaca dua titik bernilai 11 dan 13 pada gambar bersumbu mulai 10 "
        "yang berlaku untuk gambar itu dan menolak kesan bahwa nilai kedua tiga kali nilai pertama; "
        "contoh kedua menggambar ulang nilai 4 dan 5 pada sumbu yang mulai dari 0 yang berlaku untuk "
        "pembandingan keduanya dan memperoleh kesan perbedaan yang sebenarnya yaitu seperempat dari "
        "nilai pertama. Latihan: jelaskan mengapa grafik bersumbu mulai 10 menyesatkan pembaca.",
        "Pemotongan yang dibahas adalah pemotongan pada sumbu ketinggian dengan titik mulai yang "
        "tertulis, sedangkan pemotongan pada sumbu masukan dinyatakan berpengaruh pada domain terbaca "
        "dan bukan pada kesan besaran. Titik mulai sumbu tertulis atau terbaca dari tanda pertamanya, "
        "sedangkan satuan dan label sumbu beserta akibatnya pada penafsiran sebuah nilai tidak "
        "dibahas di sini karena tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik.",
        "Satuan, label sumbu, dan akibatnya pada penafsiran sebuah nilai dikerjakan di Bab 2 buku "
        "ini, sedangkan pengertian domain dan range yang dibaca dari gambar bersumbu terpotong itu "
        "diberikan di Buku 01 Bab 11",
        "Membandingkan tinggi tergambar dua titik tanpa membaca titik mulai sumbunya; menyatakan "
        "gambar dengan sumbu terpotong sebagai gambar yang salah angka padahal yang keliru adalah "
        "kesannya; memperbaiki gambar dengan membuang tanda titik mulai sumbu sehingga pembaca lain "
        "tetap tertipu",
        "Boelkins, Austin, dan Schlicker, *Active Calculus* 2e (2025), §1.1 grafik sebagai alat "
        "periksa.",
    ),
)

# -*- coding: utf-8 -*-
"""Field Brief Buku 03 Bab 10 − Diskontinuitas loncat, fungsi sepotong, dan nilai mutlak.

Judul bab dan kelima judul subbab disalin dari INDEKS_B03_PENETAPAN_ULANG_2.md baris
146-155, yaitu blok yang sha256-nya sudah diverifikasi cocok dengan penetapan Auditor
(3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30).

ANGKA: seluruh nilai pada berkas ini dihitung ulang dengan python3 pada 2026-10-16
sebelum ditulis, bukan diturunkan dari ingatan dan bukan disalin dari Bab 9. Fungsi
lantai dihitung dengan math.floor. Nilai yang dipakai:
fungsi lantai di x = 2 memberi limit kiri 1, limit kanan 2, f(2) = 2, dan besar
loncatan 1; di x = 2,5 limit kiri dan limit kanan sama-sama 2 sehingga selisihnya 0.
fungsi sepotong x + 1 untuk x < 2 dan 7 − x untuk x ≥ 2 memberi f(1,9) = 2,9;
f(2) = 5; f(2,1) = 4,9; limit kiri 3; limit kanan 5; dan besar loncatan 2.
|x| di x = 0 memberi nilai fungsi 0, limit kiri 0, limit kanan 0, kemiringan kiri −1,
kemiringan kanan 1, dan selisih kemiringan 2; |x − 2| memberi pola yang sama di x = 2.
fungsi lantai dari 2x meloncat di x = 0,5 / 1 / 1,5 / 2 / 2,5 dengan ukuran 1 di tiap
titiknya, dan di x = 1 limit kirinya 1 serta limit kanannya 2.
fungsi signum memberi limit kiri −1, limit kanan 1, nilai di titik nol 0, dan besar
loncatan 1 − (−1) = 2; di x = 2,5 nilainya 1 dan di x = −2,5 nilainya −1.

ANGGARAN R1 (dihitung mesin oleh periksa_indeks_b03.py, bukan diingat): baris BATAS
Bab 10 pada indeks tidak memuat rujukan maju, karena rujukannya ke Bab 9 adalah rujukan
meninggal dan Buku 01 Bab 18 adalah rujukan lintas buku yang tidak dihitung. Seluruh 3
slot karena itu masih tersedia. Berkas ini memakai NOL rujukan maju: seluruh rujukan
internalnya meninggal, yaitu ke Bab 3 dan Bab 9, atau berupa rujukan subbab di dalam bab
sendiri, yaitu Subbab A dan Subbab B. Kuota Bab 10 tetap 0 dari 3.

CATATAN CAKUPAN: angka_acuan_b03.md adalah hasil ekstraksi, maka berkas ini menambah
field tanpa menyentuh berkas acuan itu; pembangunan ulangnya dilakukan sesudahnya.
"""

BRIEF = {
10: {
"A": {
 "Tujuan": "Memberi ukuran tunggal bagi kecacatan yang tidak dapat dihapus, yaitu selisih antara limit kanan dan limit kiri, sehingga pembaca dapat menyatakan besarnya loncatan sebagai sebuah bilangan",
 "Cakupan": "Pengertian besar loncatan sebagai selisih dua limit satu sisi, cara menghitungnya, tafsiran tandanya sebagai arah loncatan, dan pembedaannya dari titik yang tidak meloncat sama sekali",
 "Kedalaman": "Perhitungan dikerjakan sampai besarnya loncatan berupa angka, sedangkan penggolongan kecacatannya sendiri tidak diulang karena sudah ditetapkan pada subbab terdahulu di bab ini",
 "Istilah dan definisi": "Loncatan adalah kecacatan yang kedua limit satu sisinya ada tetapi tidak sama; besar loncatan adalah selisih limit kanan dikurangi limit kiri; titik tanpa loncatan memberi selisih nol",
 "Notasi": "limit kiri dan limit kanan ditulis terpisah di titik a; besar loncatannya ditulis sebagai selisih keduanya dan diberi tanda; loncatan yang naik bernilai positif dan yang turun bernilai negatif",
 "Persamaan atau metode": "pertama hitung limit kiri di titik yang diperiksa, lalu hitung limit kanannya, kemudian kurangkan keduanya yaitu besar loncatan = limit kanan − limit kiri, selanjutnya uji tanda selisih itu untuk menentukan arah loncatannya, dan simpulkan apakah titiknya meloncat atau tidak dari besar yang diperoleh",
 "Asumsi dan batas": "Kedua limit satu sisi dianggap berhingga, dan notasi serta grafik fungsi lantai yang menjadi contoh utamanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18",
 "Contoh penerapan": "Contoh pertama menghitung besar loncatan fungsi lantai di x = 2 dengan limit kiri 1 dan limit kanan 2 sehingga selisihnya 1 untuk loncatan yang naik; contoh kedua memeriksa titik x = 2,5 pada fungsi yang sama dan memperoleh limit kiri 2 serta limit kanan 2 sehingga selisihnya 0 dan titiknya tidak meloncat",
 "Kesalahan umum": "menghitung besar loncatan sebagai selisih nilai fungsi dan bukan sebagai selisih kedua limit satu sisinya; melupakan tanda selisihnya sehingga arah loncatan tidak terbaca; menyatakan sebuah titik meloncat padahal kedua limit satu sisinya sama",
 "Keterkaitan": "Limit kiri dan limit kanan yang menjadi bahan perhitungannya ditetapkan pada Bab 3 buku ini, sedangkan penafsiran selisih dua nilai sebagai sebuah jarak dijelaskan di Buku 01 Bab 2",
},
"B": {
 "Tujuan": "Menerapkan perhitungan loncatan pada fungsi yang aturannya berganti di satu titik, sehingga pembaca dapat memutuskan kekontinuannya dan menyebutkan besar ketidakcocokan kedua sisinya",
 "Cakupan": "Pembacaan notasi dua aturan beserta syarat wilayahnya, evaluasi tepat di titik pergantian, perhitungan kedua limit satu sisi dari aturan yang berbeda, dan keputusan akhirnya",
 "Kedalaman": "Pemeriksaan dikerjakan pada fungsi dengan dua aturan saja, sedangkan keluarga fungsi yang aturannya berganti lebih dari sekali tidak dikerjakan pada subbab ini",
 "Istilah dan definisi": "Fungsi sepotong adalah fungsi yang aturannya bergantung pada wilayah masukan; titik pergantian adalah batas antara dua wilayah itu; aturan yang memuat titik pergantian menentukan nilai fungsinya",
 "Notasi": "kedua aturannya ditulis dengan syarat wilayah masing-masing; titik pergantiannya ditulis x = a; nilai fungsinya di titik itu diambil dari aturan yang syaratnya memuat titik tersebut",
 "Persamaan atau metode": "pertama tulis kedua aturan beserta syarat wilayahnya, lalu tentukan aturan mana yang berlaku tepat di titik pergantian, kemudian hitung limit kiri dari aturan sebelah kiri dan limit kanan dari aturan sebelah kanan, selanjutnya uji kesamaannya dengan nilai f(a), dan simpulkan kontinu atau meloncat beserta besarnya",
 "Asumsi dan batas": "Tiap aturan hanya berlaku pada wilayahnya sendiri, dan cara menetapkan wilayah itu dari sebuah pertidaksamaan tidak dibahas di sini karena tuntas di: Buku 01 Bab 3",
 "Contoh penerapan": "Contoh pertama memakai fungsi bernilai x + 1 untuk x < 2 dan 7 − x untuk x ≥ 2 dengan limit kiri 3, limit kanan 5, dan f(2) = 5 sehingga loncatannya 2 dan fungsinya kontinu dari kanan saja; contoh kedua memeriksa f(1,9) = 2,9 dan f(2,1) = 4,9 untuk menunjukkan kedua sisi mendekati nilai yang berlainan",
 "Kesalahan umum": "mengevaluasi titik pergantian dengan aturan wilayah sebelah kiri padahal syaratnya memuat wilayah kanan; menghitung kedua limit satu sisi dari aturan yang sama sehingga loncatannya tampak nol; menuliskan syarat wilayah yang tumpang tindih sehingga nilai fungsinya menjadi ganda",
 "Keterkaitan": "Tiga syarat yang diuji pada titik pergantian ini adalah syarat yang sama dengan yang dipakai pada Bab 9 buku ini, sedangkan notasi kurung kurawal untuk aturan per wilayah dijelaskan di Buku 01 Bab 18",
},
"C": {
 "Tujuan": "Membedakan dua perkara yang sering tertukar, yaitu fungsi yang tetap kontinu di sebuah titik tetapi kemiringannya meloncat di titik itu sehingga grafiknya membentuk sudut",
 "Cakupan": "Nilai mutlak sebagai fungsi sepotong, titik sudut pada grafiknya, kekontinuan yang tetap terpenuhi di titik itu, dan loncatan kemiringan yang membuat turunannya tidak ada",
 "Kedalaman": "Pemeriksaan dikerjakan sampai pembaca dapat menyatakan titik sudutnya kontinu tetapi tidak mulus, sedangkan pengertian turunan sebagai sebuah limit tidak diturunkan di sini",
 "Istilah dan definisi": "Titik sudut adalah titik tempat grafik berbelok tajam karena kemiringan kedua sisinya berbeda; nilai mutlak mengubah setiap masukan negatif menjadi positif; kemiringan adalah rasio perubahan nilai terhadap perubahan masukan",
 "Notasi": "nilai mutlak ditulis |x| dengan dua aturan yaitu −x untuk x < 0 dan x untuk x ≥ 0; kemiringan kiri dan kemiringan kanan di titik sudut ditulis sebagai dua bilangan yang berlawanan tanda",
 "Persamaan atau metode": "pertama tulis nilai mutlak sebagai fungsi sepotong dengan dua aturan, lalu hitung nilai fungsinya di titik sudut yaitu |0| = 0, kemudian bandingkan dengan kedua limit satu sisinya yang keduanya juga 0, selanjutnya uji kemiringan kiri dan kanan di titik itu, dan simpulkan bahwa fungsinya kontinu tetapi kemiringannya meloncat",
 "Asumsi dan batas": "Pengertian kemiringan sebagai rasio perubahan diterima sebagai bahan yang sudah dikenal, dan penurunannya dari dua titik pada sebuah garis tidak dibahas di sini karena tuntas di: Buku 01 Bab 8",
 "Contoh penerapan": "Contoh pertama memeriksa |x| di x = 0 dengan nilai fungsi 0, limit kiri 0, dan limit kanan 0 sehingga kontinu, tetapi kemiringan kirinya −1 dan kemiringan kanannya 1 untuk selisih 2; contoh kedua memeriksa |x − 2| di x = 2 yang juga bersudut di titik itu karena kemiringannya berpindah dari −1 ke 1",
 "Kesalahan umum": "menyatakan fungsi nilai mutlak tidak kontinu di titik sudut karena gambarnya tampak patah; menyamakan loncatan kemiringan dengan loncatan nilai fungsi; mengira setiap fungsi yang bersudut pasti gagal memenuhi syarat kekontinuan",
 "Keterkaitan": "Perhitungan selisih dua nilai satu sisi yang dipakai untuk menyatakan loncatan kemiringan ini mengikuti cara Subbab A di bab ini, sedangkan ketiadaan turunan di sebuah titik sudut dijelaskan di Buku 04 Bab 1",
},
"D": {
 "Tujuan": "Memperlihatkan bahwa loncatan tidak selalu tunggal, karena ada fungsi yang meloncat berulang kali dengan ukuran yang sama sehingga kecacatannya membentuk sebuah keluarga",
 "Cakupan": "Fungsi tangga sebagai pengulangan loncatan pada jarak yang teratur, cara menentukan letak tiap titik loncatannya, ukuran loncatannya, dan akibatnya terhadap kekontinuan di titik lain",
 "Kedalaman": "Pemeriksaan dikerjakan pada satu keluarga fungsi tangga dengan jarak loncatan yang tetap, sedangkan keluarga yang jarak loncatannya mengecil tidak dikerjakan pada subbab ini",
 "Istilah dan definisi": "Fungsi tangga adalah fungsi yang nilainya tetap pada tiap wilayah lalu meloncat di batas wilayah itu; jarak antar loncatan adalah selisih dua titik loncatan yang berurutan; ukuran tiap loncatannya sama",
 "Notasi": "letak loncatan fungsi lantai dari 2x ditulis pada kelipatan 0,5; ukuran tiap loncatannya ditulis sebagai selisih dua nilai utuh yang berurutan yaitu 1",
 "Persamaan atau metode": "pertama tulis aturan fungsi tangganya, lalu tentukan himpunan titik tempat aturannya berganti, kemudian hitung limit kiri dan limit kanan di salah satu titik itu sehingga selisihnya = 1, selanjutnya uji apakah selisih yang sama muncul di setiap titik loncatan, dan simpulkan ukuran serta jarak yang berlaku bagi seluruh keluarganya",
 "Asumsi dan batas": "Loncatan yang berulang ini dianggap teratur dengan jarak yang tetap, dan sifat keteraturan yang membuat polanya berulang tidak dibahas di sini karena tuntas di: Buku 01 Bab 14",
 "Contoh penerapan": "Contoh pertama memakai fungsi lantai dari 2x yang meloncat di x = 0,5 lalu 1 lalu 1,5 lalu 2 dengan ukuran 1 di tiap titiknya, dan di x = 1 limit kirinya 1 serta limit kanannya 2 untuk selisih 1; contoh kedua membandingkannya dengan fungsi lantai biasa yang meloncat hanya di bilangan bulat sehingga jaraknya 1",
 "Kesalahan umum": "menganggap fungsi tangga hanya punya satu titik loncatan karena gambar yang tersedia terlalu sempit; menghitung ukuran loncatan dari nilai fungsi dan bukan dari selisih kedua limit satu sisinya; menyatakan fungsi tangga tidak kontinu di setiap titik padahal ia kontinu di dalam tiap wilayahnya",
 "Keterkaitan": "Pemeriksaan di satu titik pergantian yang kemudian diulang pada seluruh keluarga ini mengikuti cara Subbab B di bab ini, sedangkan alat yang memastikan sebuah fungsi selalu naik sehingga tiap loncatannya positif dijelaskan di Buku 06 Bab 3",
},
"E": {
 "Tujuan": "Menguji sebuah fungsi yang loncatannya sebesar mungkin untuk nilainya yang terbatas, dan menunjukkan bahwa memberi nilai di titik nol tidak menghapus kecacatannya",
 "Cakupan": "Aturan fungsi signum pada tiga wilayah, kedua limit satu sisinya di titik nol, nilai yang ditetapkan di titik itu, dan alasan kecacatannya tetap tidak dapat dihapus",
 "Kedalaman": "Kasus ini dikerjakan sampai pembaca dapat memutuskan jenis kecacatannya dan menyadari bahwa pengisian nilai tidak menolong, tanpa pembahasan fungsi tanda pada bentuk lain",
 "Istilah dan definisi": "Fungsi signum bernilai −1 untuk masukan negatif, bernilai 0 di titik nol, dan bernilai 1 untuk masukan positif; ia disebut juga fungsi tanda; loncatannya di titik nol berukuran 2",
 "Notasi": "aturannya ditulis tiga baris dengan syarat wilayah x < 0, x = 0, dan x > 0; untuk x ≠ 0 fungsinya dapat ditulis sebagai nilai mutlak x dibagi x; kedua limit satu sisinya ditulis −1 dan 1",
 "Persamaan atau metode": "pertama tulis ketiga aturan fungsi signum beserta syarat wilayahnya, lalu hitung limit kiri di titik nol yang bernilai −1, kemudian hitung limit kanan yang bernilai 1, selanjutnya uji selisih keduanya yaitu 1 − (−1) = 2, dan simpulkan bahwa kecacatannya berupa loncatan yang tidak dapat dihapus",
 "Asumsi dan batas": "Nilai mutlak dipakai untuk menuliskan fungsi ini dalam satu rumus, dan sifat nilai mutlak sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2",
 "Contoh penerapan": "Contoh pertama memeriksa fungsi signum di x = 0 dengan limit kiri −1, limit kanan 1, dan nilai fungsi 0 sehingga selisih kedua sisinya 2 untuk loncatan yang tidak terhapus; contoh kedua memeriksa x = 2,5 dan x = −2,5 yang masing-masing memberi nilai 1 dan −1 sehingga fungsinya tetap di dalam tiap wilayahnya",
 "Kesalahan umum": "mengira penetapan nilai 0 di titik nol sudah membuat fungsi signum kontinu di sana; menyebut loncatan berukuran 2 sebagai kecacatan yang dapat dihapus karena nilainya terbatas; menulis fungsi signum sebagai nilai mutlak dibagi x tanpa mengecualikan titik nol dari domainnya",
 "Keterkaitan": "Penggolongan kecacatan yang menempatkan kasus ini sebagai sebuah loncatan mengikuti penggolongan pada Bab 9 buku ini, sedangkan sifat fungsi signum sebagai fungsi ganjil dijelaskan di Buku 01 Bab 14",
},
},
}

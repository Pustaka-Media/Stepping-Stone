# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 17-18 - 100 field.

Judul dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md Bagian 4 (blok sha256 2590c6e2...).
Bab 17 adalah bab yang paling banyak dirujuk buku lain (7 rujukan): Buku 03 Bab 6
dan Bab 12 serta subbab-subbab Buku 01 dan Buku 02 menunjuk ke sini untuk
pembacaan grafik berosilasi, jadi isinya wajib memuat puncak, lembah, amplitudo
yang mengecil, kekerapan, dan batas kesimpulan.

ANGKA dihitung python3 2026-10-17:
  sin x berpuncak 1 pada pi/2 dan berlembah -1 pada 3 pi/2 dengan jarak puncak
  2 pi; gelombang beramplitudo mengecil dibaca dari puncak 3, 2, 1 pada tiga
  pengulangan; osilasi yang merapat memakai nilai sin(1/x) yang dihitung pada
  x = 1/pi, 2/pi... tidak dipakai; sebagai gantinya tabel puncak pada
  x = 0,5, 0,4, 0,3 dengan jarak yang menyusut dinyatakan secara kualitatif
  dari gambar dan angka jaraknya 0,1.
  Bab 18: (x^2 - 1)/(x - 1) = x + 1 berlubang pada x = 1 dengan nilai yang
  didekati 2; aturan sepotong bernilai 3 dari kiri dan 5 dari kanan pada x = 2.

ANGGARAN R1: Bab 17 tanpa rujukan maju internal; Bab 18 satu maju
(18D ke Bab 22 buku ini, berfrasa). K-1: tiap Keterkaitan tepat dua rujukan.
"""

BRIEF = {
17: {
"A": {
 "Tujuan": "Melatih membaca puncak dan lembah sebuah grafik berosilasi beserta jarak antar-puncak, yaitu tiga bacaan dasar yang menentukan apakah gelombang itu teratur dan berapa panjang satu pengulangan penuhnya",
 "Cakupan": "Pembacaan ketinggian puncak dan lembah dari gambar, jarak mendatar dua puncak berurutan sebagai periode terbaca, lembah yang terletak di tengah antara dua puncak, dan jumlah pengulangan yang termuat dalam gambar",
 "Kedalaman": "Pembacaan dilakukan pada gelombang sinus dan satu gelombang bukan sinus yang bentuknya berulang, sedangkan gelombang yang amplitudonya berubah diserahkan kepada subbab berikutnya dan hanya disebut sebagai pengecualian",
 "Istilah dan definisi": "Puncak adalah titik tertinggi gelombang pada satu pengulangan dan lembah adalah titik terendahnya pada pengulangan yang sama, sedangkan jarak antar-puncak adalah jarak mendatar dua puncak yang berurutan",
 "Notasi": "y = sin x berpuncak 1 pada x = pi/2 dan berlembah −1 pada x = 3 pi/2; puncak berikutnya pada x = pi/2 + 2 pi; jarak antar-puncaknya 2 pi; nilai pada x = 0 adalah 0 dan naik menuju puncak pertama",
 "Persamaan atau metode": "pertama tandai puncak pertama pada gambar y = sin x yaitu (pi/2, 1), lalu tandai puncak berikutnya dan ukur jaraknya sehingga jaraknya = 2 pi sebagai periode terbaca, kemudian baca lembah di antaranya yaitu (3 pi/2, −1) dan periksa letaknya di tengah kedua puncak, selanjutnya hitung banyaknya pengulangan pada gambar, dan simpulkan bahwa gelombang itu teratur dengan amplitudo 1",
 "Asumsi dan batas": "Gambar memuat sedikitnya dua puncak dan satu lembah dengan skala sumbu yang terbaca, sedangkan keberadaan limit sebuah fungsi yang berosilasi tidak dibahas di sini karena tuntas di: Buku 03 Bab 6 pada teorema apit",
 "Contoh penerapan": "Contoh pertama membaca y = sin x yang berlaku untuk x real dan menyatakan puncak 1, lembah −1, serta jarak antar-puncak 2 pi; contoh kedua membaca gelombang bukan sinus yang berpuncak 5 dan berlembah 1 dengan jarak antar-puncak 4 yang berlaku untuk x real dan menyatakan garis tengahnya pada ketinggian 3",
 "Kesalahan umum": "membaca jarak antar-puncak dari sebuah puncak ke lembah berikutnya sehingga panjang yang terbaca hanya separuh pengulangan; menyatakan amplitudo dari ketinggian puncak tanpa memperhatikan lembahnya; menghitung pengulangan dari banyaknya puncak tanpa memeriksa apakah pengulangan terakhir utuh",
 "Keterkaitan": "Periode sebagai akibat skala mendatar pada argumen gelombang dikerjakan di Bab 14 buku ini, sedangkan gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di Buku 01 Bab 15",
},
"B": {
 "Tujuan": "Membedakan osilasi yang amplitudonya tetap dari osilasi yang amplitudonya mengecil, yaitu dengan membandingkan ketinggian puncak pada beberapa pengulangan dan menyatakan apakah gelombang itu terkurung dalam pita yang menyempit",
 "Cakupan": "Pembacaan tiga puncak berurutan beserta selisihnya, pita pengurung yang dibentuk dua garis datar untuk amplitudo tetap dan dua garis miring yang mendekat untuk amplitudo mengecil, dan gelombang yang amplitudonya membesar sebagai kasus ketiga",
 "Kedalaman": "Perbandingan dilakukan pada tiga sampai empat pengulangan yang terlihat pada gambar, sedangkan aturan yang menghasilkan pengecilan itu tidak diturunkan dan hanya disebut dari bentuk pitanya",
 "Istilah dan definisi": "Osilasi beramplitudo mengecil adalah gelombang yang puncak-puncaknya semakin rendah dan lembah-lembahnya semakin tinggi dari pengulangan ke pengulangan, sehingga seluruh gelombang terkurung dalam pita yang semakin sempit",
 "Notasi": "tiga puncak berurutan terbaca 3, 2, dan 1 dengan selisih −1 tiap pengulangan; lembahnya −3, −2, dan −1; gelombang pembanding berpuncak tetap 3 pada ketiga pengulangan; pada pengulangan kelima puncak yang mengecil terbaca mendekati 0",
 "Persamaan atau metode": "pertama baca tiga puncak berurutan pada gambar yaitu 3, 2, dan 1, lalu hitung selisihnya yaitu 2 − 3 = −1 dan 1 − 2 = −1, kemudian baca lembahnya yaitu −3, −2, dan −1 yang juga naik 1 tiap pengulangan, selanjutnya nyatakan bahwa pita pengurungnya menyempit 2 satuan tiap pengulangan, dan simpulkan bahwa gelombang itu beramplitudo mengecil dan bukan tetap",
 "Asumsi dan batas": "Gambar memuat sedikitnya tiga pengulangan penuh, sedangkan teorema apit yang membuktikan limit sebuah osilasi yang terkurung tidak dibahas di sini karena tuntas di: Buku 03 Bab 6",
 "Contoh penerapan": "Contoh pertama membaca tiga puncak 3, 2, dan 1 pada sebuah gelombang yang berlaku untuk x real dan menyimpulkan amplitudonya mengecil 1 satuan tiap pengulangan; contoh kedua membaca tiga puncak yang semuanya 4 pada gelombang lain yang berlaku untuk x real dan menyimpulkan amplitudonya tetap dengan pita pengurung −4 sampai 4",
 "Kesalahan umum": "menyimpulkan amplitudo mengecil dari dua puncak saja padahal puncak kedua dapat terbaca rendah karena gambarnya terpotong; membandingkan puncak gelombang dengan lembah tetangganya sehingga selisihnya tampak berubah; menyatakan gelombang yang garis tengahnya naik sebagai gelombang yang amplitudonya membesar",
 "Keterkaitan": "Amplitudo sebagai skala tegak pada sebuah gelombang dikerjakan di Bab 14 buku ini, sedangkan teorema apit yang mengatasi osilasi yang terkurung diberikan di Buku 03 Bab 6",
},
"C": {
 "Tujuan": "Melatih membaca kekerapan pengulangan sebuah grafik berosilasi dari banyaknya pengulangan yang termuat dalam satu satuan panjang, dan membedakannya dari periode yang merupakan kebalikan bacaan itu",
 "Cakupan": "Penghitungan banyaknya puncak pada satu selang yang panjangnya diketahui, pembagian banyaknya pengulangan dengan panjang selangnya, hubungan terbalik antara kekerapan dan jarak antar-puncak, dan gelombang yang semakin rapat karena jarak antar-puncaknya menyusut",
 "Kedalaman": "Kekerapan dibaca pada gelombang teratur dengan puncak yang terhitung dalam satu gambar, sedangkan gelombang yang jarak antar-puncaknya berubah dinyatakan kekerapan setempatnya dan bukan satu angka",
 "Istilah dan definisi": "Kekerapan pengulangan adalah banyaknya pengulangan penuh dalam satu satuan panjang sumbu masukan, dan kekerapan itu besar bila jarak antar-puncaknya kecil serta kecil bila jarak itu besar",
 "Notasi": "pada selang panjang 12 terbaca 6 puncak sehingga kekerapannya 6 dibagi 12 = 0,5 per satuan dan jarak antar-puncaknya 2; gelombang lain memuat 3 puncak pada selang yang sama sehingga kekerapannya 0,25 per satuan dengan jarak antar-puncak 4",
 "Persamaan atau metode": "pertama hitung puncak yang termuat pada selang yang dipilih yaitu 6 puncak pada panjang 12, lalu bagi banyaknya itu dengan panjang selangnya sehingga 6 dibagi 12 = 0,5 pengulangan per satuan, kemudian periksa jarak antar-puncaknya yaitu 12 dibagi 6 = 2, selanjutnya bandingkan dengan gelombang berjarak antar-puncak 4 yang kekerapannya separuhnya, dan simpulkan bahwa kekerapan dan jarak antar-puncak berbanding terbalik",
 "Asumsi dan batas": "Selang yang dipilih memuat pengulangan penuh dan gambar tidak terpotong di tengah sebuah pengulangan, sedangkan skala mendatar pada argumen gelombang sebagai penyebab kekerapannya tidak dibahas di sini karena tuntas di: Bab 14 buku ini pada transformasi grafik trigonometri",
 "Contoh penerapan": "Contoh pertama menghitung kekerapan gelombang yang memuat 6 puncak pada selang 12 yang berlaku untuk x real dan memperoleh 0,5 per satuan; contoh kedua menghitung kekerapan gelombang yang memuat 2 puncak pada selang 12 yang berlaku untuk x real dan memperoleh jarak antar-puncak 6 dengan kekerapan sepertiga dari contoh pertama",
 "Kesalahan umum": "menyatakan kekerapan sama dengan jarak antar-puncak sehingga gelombang yang rapat dinyatakan jarang; menghitung puncak pada selang yang ujungnya memotong sebuah pengulangan sehingga banyaknya kelebihan satu; mencampurkan kekerapan dengan amplitudo karena keduanya dibaca dari gambar yang sama",
 "Keterkaitan": "Periode sebagai akibat skala mendatar pada argumen sebuah gelombang dikerjakan di Bab 14 buku ini, sedangkan sifat periodik sebuah fungsi sebagai pengulangan nilai dengan jarak tetap diberikan di Buku 01 Bab 14",
},
"D": {
 "Tujuan": "Menetapkan kesimpulan yang tidak boleh ditarik dari sebuah grafik berosilasi, yaitu adanya limit, nilai pada sebuah titik yang tidak digambar, dan keteraturan di luar selang gambar, karena gambar yang berosilasi menyembunyikan perilaku pada skala yang lebih kecil",
 "Cakupan": "Tiga larangan berupa menyimpulkan limit hanya dari gambar yang tampak tenang, menganggap nilai pada titik yang terlewat pasti mengikuti pola tetangganya, dan memperpanjang keteraturan melewati tepi gambar, beserta alasan tiap larangan dari satu contoh penolak",
 "Kedalaman": "Larangan ditunjukkan dengan membandingkan dua gambar yang tampak sama pada selang yang digambar tetapi berbeda di luarnya, sedangkan syarat formal keberadaan limit diserahkan seluruhnya kepada buku limit",
 "Istilah dan definisi": "Kesimpulan yang tidak boleh ditarik adalah pernyataan tentang perilaku fungsi yang tidak ditentukan oleh gambar yang tersedia, dan sebuah gambar berosilasi selalu tidak menentukan perilaku pada masukan yang lebih rapat daripada ketelitian gambarnya",
 "Notasi": "pada gambar terbaca puncak 3, 2, 1 yang menurun; dua aturan yang sama pada tiga puncak itu memberi nilai berbeda yaitu 0,5 dan 0,70710678 pada masukan di antara dua titik yang digambar; gambar berhenti pada x = 6 sedangkan pertanyaannya menanyakan x = 10",
 "Persamaan atau metode": "pertama tuliskan kesimpulan yang hendak ditarik misalnya gelombang pasti menuju ketinggian nol, lalu cari pada gambar bagian yang tidak menentukan kesimpulan itu yaitu perilaku sesudah x = 6 yang tidak digambar, kemudian tunjukkan satu kemungkinan lain yang sama-sama cocok dengan gambar yaitu puncak berhenti menurun pada 1, selanjutnya nyatakan kesimpulan semula sebagai dugaan dan bukan bacaan, dan simpulkan batas yang boleh dinyatakan dari gambar itu",
 "Asumsi dan batas": "Gambar yang tersedia terbatas pada satu selang dan ketelitian tertentu, sedangkan keberadaan limit pada fungsi berosilasi beserta cara membuktikannya tidak dibahas di sini karena tuntas di: Buku 03 Bab 12 pada perilaku osilasi tanpa redaman",
 "Contoh penerapan": "Contoh pertama menolak kesimpulan bahwa gelombang berpuncak 3, 2, 1 pasti menuju nol yang berlaku untuk x real karena gambarnya hanya sampai pengulangan ketiga; contoh kedua menolak penentuan nilai pada masukan di antara dua titik yang digambar yang berlaku untuk x pada selang gambar karena dua aturan yang cocok pada titik itu memberi 0,5 dan 0,70710678",
 "Kesalahan umum": "menyimpulkan sebuah limit dari gambar yang tampak mengecil padahal pengecilan itu baru terbaca tiga kali; memperpanjang pola puncak melewati tepi gambar lalu menyatakan nilai jauh di luar gambar; menganggap gambar yang rapat pasti menerus sampai titik yang ditanyakan karena tidak tampak putus",
 "Keterkaitan": "Kesimpulan yang tidak boleh ditarik dari sebuah tabel berhingga baris dikerjakan di Bab 4 buku ini dengan alasan yang sama, sedangkan perilaku tak hingga dan osilasi tanpa redaman digarap di Buku 03 Bab 12",
},
"E": {
 "Tujuan": "Menghadirkan osilasi yang semakin rapat ketika mendekati sebuah titik, yaitu keadaan ketika jarak antar-puncak menyusut tanpa batas pada gambar sehingga tidak ada pengulangan terakhir yang dapat ditandai sebelum titik itu",
 "Cakupan": "Pembacaan jarak antar-puncak yang menyusut dari kiri ke kanan gambar, ketidakmungkinan menghitung banyaknya pengulangan pada selang yang memuat titik tujuannya, amplitudo yang tetap pada osilasi yang merapat, dan sikap membaca yang hanya menyatakan apa yang tampak",
 "Kedalaman": "Osilasi yang merapat dibaca secara kualitatif dari sebuah gambar yang diberikan, sedangkan aturan yang menghasilkannya dan limitnya tidak diturunkan sama sekali di buku ini",
 "Istilah dan definisi": "Osilasi yang merapat adalah gelombang yang jarak antar-puncaknya semakin kecil ketika masukan mendekati satu titik tertentu, sehingga pada setiap lingkungan titik itu terdapat pengulangan yang lebih rapat daripada yang sebelumnya",
 "Notasi": "jarak antar-puncak terbaca 0,4 lalu 0,2 lalu 0,1 pada gambar yang mendekati x = 0; puncak tetap pada ketinggian 1 dan lembah pada −1; pada selang 0 sampai 0,5 gambar memuat lebih dari sepuluh puncak yang tidak semuanya terlukis",
 "Persamaan atau metode": "pertama ukur tiga jarak antar-puncak berurutan pada gambar yaitu 0,4, 0,2, dan 0,1, lalu nyatakan polanya sebagai menyusut menjadi kira-kira separuh tiap langkah, kemudian periksa bahwa puncak dan lembahnya tetap 1 dan −1 sehingga amplitudonya tidak mengecil, selanjutnya nyatakan bahwa banyaknya pengulangan sebelum x = 0 tidak dapat dihitung dari gambar, dan simpulkan bahwa yang boleh dinyatakan hanyalah pola perapatan itu",
 "Asumsi dan batas": "Gambar dianggap jujur pada selang yang dilukis dan titik tujuannya berada pada tepi atau di dalam selang itu, sedangkan pembuktian bahwa osilasi semacam itu tidak mempunyai limit tidak dibahas di sini karena tuntas di: Buku 03 Bab 12",
 "Contoh penerapan": "Contoh pertama membaca jarak antar-puncak 0,4, 0,2, dan 0,1 yang berlaku untuk x positif mendekati nol dan menyatakan osilasinya merapat dengan amplitudo tetap 1; contoh kedua membaca gelombang yang jarak antar-puncaknya tetap 0,1 pada seluruh gambar yang berlaku untuk x real dan menolak menyebutnya merapat karena jaraknya tidak menyusut",
 "Kesalahan umum": "menyatakan osilasi yang merapat pasti berhenti pada titik tujuannya karena gambarnya tampak berakhir di sana; menghitung banyaknya pengulangan pada selang yang memuat titik tujuan lalu menyatakan angka itu sebagai sifat fungsinya; mencampurkan perapatan jarak antar-puncak dengan pengecilan amplitudo karena keduanya membuat gambar tampak menumpuk",
 "Keterkaitan": "Membaca kekerapan pengulangan dari sebuah gambar dikerjakan di Subbab C di bab ini, sedangkan bentuk penolakan limit bagi osilasi tanpa redaman digarap di Buku 03 Bab 12",
},
},
18: {
"A": {
 "Tujuan": "Menetapkan lingkaran terbuka sebagai tanda sebuah titik yang dikecualikan dari grafik, yaitu masukan yang nilai fungsinya tidak ada meskipun kurva mendekati satu ketinggian tertentu pada masukan itu",
 "Cakupan": "Pembacaan lingkaran terbuka pada ujung sebuah ruas dan di tengah sebuah kurva, perbedaan titik yang dikecualikan dari titik yang tidak terjangkau karena gambar terpotong, dan penulisan pengecualian itu dalam domain terbaca",
 "Kedalaman": "Tanda dibaca pada kurva yang berasal dari fungsi rasional dan dari aturan sepotong, sedangkan penyebab aljabar titik itu hilang dibaca dari penyebut dan bukan dibuktikan di subbab ini",
 "Istilah dan definisi": "Lingkaran terbuka adalah lingkaran kecil kosong yang digambar pada tempat sebuah titik seharusnya berada, dan lingkaran itu menyatakan bahwa titik tersebut bukan anggota grafik meskipun kurva melewati tempatnya",
 "Notasi": "(x² − 1) dibagi (x − 1) sama dengan x + 1 untuk x ≠ 1; pada x = 1 ketinggian yang didekati adalah 2 dan digambar lingkaran terbuka pada (1, 2); nilai pada x = 0 adalah 1 dan pada x = 2 adalah 3 yang keduanya titik penuh",
 "Persamaan atau metode": "pertama sederhanakan aturannya yaitu (x² − 1) dibagi (x − 1) = x + 1 dengan syarat x ≠ 1, lalu hitung ketinggian garis itu pada masukan yang dikecualikan yaitu 1 + 1 = 2, kemudian gambar garis lengkap lalu kosongkan titik (1, 2) sebagai lingkaran terbuka, selanjutnya nyatakan domain terbacanya yaitu seluruh real kecuali 1, dan simpulkan bahwa kurva utuh kecuali satu titiknya",
 "Asumsi dan batas": "Titik yang dikecualikan berasal dari penyederhanaan yang syaratnya tercatat, sedangkan titik lubang terhapuskan pada fungsi rasional beserta faktor sekutunya tidak dibahas di sini karena tuntas di: Buku 01 Bab 21",
 "Contoh penerapan": "Contoh pertama menandai lubang (x² − 1) dibagi (x − 1) pada (1, 2) yang berlaku untuk x ≠ 1 dengan lingkaran terbuka; contoh kedua menandai ujung terbuka sebuah aturan sepotong pada (2, 5) yang berlaku untuk x < 2 sedangkan nilai pada x = 2 berasal dari bagian berikutnya",
 "Kesalahan umum": "menggambar titik yang dikecualikan sebagai titik penuh karena garisnya tampak menerus melewati tempat itu; menandai setiap ujung gambar yang terpotong sebagai lingkaran terbuka padahal gambar hanya berhenti; menyatakan nilai fungsi pada titik berlubang sama dengan ketinggian lingkaran terbukanya",
 "Keterkaitan": "Ujung yang diikutkan dan ujung yang ditinggalkan pada tiap bagian sebuah fungsi sepotong dikerjakan di Bab 5 buku ini, sedangkan fungsi rasional dan titik lubang terhapuskan yang menjadi sumber contoh diberikan di Buku 01 Bab 21",
},
"B": {
 "Tujuan": "Membedakan lingkaran penuh dan lingkaran terbuka yang bertemu pada satu masukan yang sama, yaitu keadaan ketika sebuah kurva mendekati satu ketinggian tetapi nilai fungsinya adalah ketinggian lain pada masukan itu",
 "Cakupan": "Pembacaan pasangan tanda pada satu garis tegak, penentuan nilai fungsi dari lingkaran penuhnya, ketinggian pendekatan dari lingkaran terbukanya, dan akibatnya bagi gambar yang dibaca tergesa-gesa sebagai kurva menerus",
 "Kedalaman": "Pasangan tanda dibahas pada aturan sepotong dengan dua bagian dan pada satu titik yang nilainya dipindahkan, sedangkan pasangan yang berasal dari loncatan dengan dua ruas panjang dibahas pada subbab berikutnya",
 "Istilah dan definisi": "Pasangan lingkaran penuh dan terbuka pada satu masukan adalah tanda bahwa nilai fungsi dan ketinggian yang didekati kurva berbeda, dan hanya lingkaran penuh yang menyatakan nilai fungsi pada masukan itu",
 "Notasi": "pada x = 2 lingkaran terbuka pada ketinggian 5 dan lingkaran penuh pada ketinggian 3 sehingga nilai fungsinya 3; bagian kiri memberi 5 sebagai nilai yang didekati dari 2x + 1 pada x = 2; bagian kanan memberi 3 dari aturan datar",
 "Persamaan atau metode": "pertama tarik garis tegak pada masukan yang ditanyakan yaitu x = 2, lalu catat kedua tanda yang dilewatinya yaitu lingkaran terbuka pada 5 dan lingkaran penuh pada 3, kemudian nyatakan nilai fungsinya dari lingkaran penuh yaitu 3, selanjutnya sebutkan ketinggian pendekatan dari sisi kiri yaitu 5, dan simpulkan bahwa kedua angka itu menjawab dua pertanyaan yang berbeda",
 "Asumsi dan batas": "Gambar memuat kedua tanda pada masukan yang sama dengan skala yang terbaca, sedangkan pengujian kekontinuan satu titik dari nilai dan pendekatannya tidak dibahas di sini karena tuntas di: Buku 03 Bab 9",
 "Contoh penerapan": "Contoh pertama membaca nilai fungsi pada x = 2 sebagai 3 yang berlaku untuk aturan sepotong dengan lingkaran terbuka pada 5; contoh kedua membaca titik yang dipindahkan pada kurva garis yang nilainya diubah menjadi 7 pada satu masukan yang berlaku untuk masukan itu saja sedangkan lingkaran terbuka tetap pada ketinggian garisnya yaitu 4",
 "Kesalahan umum": "membaca nilai fungsi dari lingkaran terbuka karena letaknya segaris dengan ruas yang lebih panjang; menyatakan fungsi mempunyai dua nilai pada satu masukan karena kedua tanda terlihat bersamaan; menghapus salah satu tanda saat menyalin gambar sehingga nilai dan pendekatan tertukar",
 "Keterkaitan": "Ujung yang diikutkan dan ditinggalkan pada sebuah aturan sepotong dikerjakan di Bab 5 buku ini, sedangkan pengujian kekontinuan satu titik dari nilai dan ketinggian pendekatannya digarap di Buku 03 Bab 9",
},
"C": {
 "Tujuan": "Menetapkan loncatan sebagai dua ujung kurva yang terpisah ke arah tegak pada satu masukan, yaitu cacat gambar yang terjadi bila ketinggian pendekatan dari kiri dan dari kanan berbeda dan kurva berganti ruas pada ketinggian yang lain",
 "Cakupan": "Pembacaan dua ujung yang tidak bertemu pada satu garis tegak, jarak tegak di antara keduanya sebagai besar loncatan, ketiadaan ruas penghubung di antara keduanya, dan loncatan pada fungsi lantai sebagai contoh yang berulang",
 "Kedalaman": "Loncatan dibaca pada aturan sepotong dua bagian dan pada anak tangga, sedangkan loncatan yang terjadi di dalam satu aturan tanpa titik ganti dinyatakan terbaca dari gambarnya saja",
 "Istilah dan definisi": "Loncatan adalah terpisahnya dua ujung kurva pada satu masukan dengan ketinggian yang berbeda, dan besar loncatan adalah jarak tegak antara kedua ujung itu yang tidak pernah menjadi bagian kurva",
 "Notasi": "pada x = 2 ujung kiri pada ketinggian 3 dan ujung kanan pada ketinggian 5 sehingga besar loncatannya 5 − 3 = 2; pada fungsi lantai setiap bilangan bulat memuat loncatan sebesar 1; ujung kiri anak tangga pada x = 1 adalah (1, 0) terbuka dan ujung kanannya (1, 1) penuh",
 "Persamaan atau metode": "pertama tarik garis tegak pada masukan yang dicurigai yaitu x = 2, lalu baca ujung ruas kiri yaitu 3 dan ujung ruas kanan yaitu 5, kemudian hitung besar loncatannya yaitu 5 − 3 = 2, selanjutnya periksa bahwa tidak ada titik kurva pada ketinggian di antara 3 dan 5 untuk masukan itu, dan simpulkan bahwa gambar itu meloncat dan bukan sekadar curam",
 "Asumsi dan batas": "Kedua ujung yang dibandingkan berada pada masukan yang sama persis, sedangkan penggolongan loncatan sebagai satu jenis diskontinuitas tidak dibahas di sini karena tuntas di: Buku 03 Bab 10",
 "Contoh penerapan": "Contoh pertama mengukur loncatan aturan sepotong pada x = 2 dari ketinggian 3 ke 5 yang berlaku untuk x real dan memperoleh besar loncatan 2; contoh kedua mengukur loncatan fungsi lantai pada x = 1, 2, dan 3 yang berlaku untuk x real dan memperoleh besar 1 pada ketiga tempat itu",
 "Kesalahan umum": "menggambar ruas tegak penghubung dua ujung loncatan sehingga satu masukan tampak mempunyai banyak nilai; menyatakan ruas yang sangat curam sebagai loncatan padahal kedua ujungnya bertemu pada satu titik; mengukur besar loncatan dari dua masukan yang berbeda sehingga selisihnya tercampur kemiringan ruasnya",
 "Keterkaitan": "Fungsi lantai sebagai aturan sepotong dengan tak hingga bagian dikerjakan di Bab 5 buku ini, sedangkan klasifikasi diskontinuitas loncat beserta syaratnya digarap di Buku 03 Bab 10",
},
"D": {
 "Tujuan": "Melatih membaca cacat sebuah gambar dari sketsa yang dibuat orang lain, yaitu menemukan lubang dan loncatan yang ditandai maupun yang lupa ditandai pada sketsa itu sebelum sketsa tersebut dipakai lebih lanjut",
 "Cakupan": "Pemeriksaan tiap titik ganti dan tiap tempat penyebut bernilai nol pada sketsa orang lain, daftar cacat yang ditemukan beserta tandanya, cacat yang seharusnya ada tetapi tidak digambar, dan keputusan menerima atau mengembalikan sketsa",
 "Kedalaman": "Sketsa yang diperiksa memuat satu sampai dua cacat dari jenis yang sudah dibakukan, sedangkan sketsa yang fungsi dasarnya sendiri salah dinyatakan gugur sebelum cacatnya diperiksa",
 "Istilah dan definisi": "Membaca cacat sebuah gambar berarti menentukan pada masukan mana kurva kehilangan titik atau meloncat, dan sebuah cacat disebut tertandai bila sketsa memuat lingkaran terbuka, lingkaran penuh, atau dua ujung terpisah pada masukan itu",
 "Notasi": "sketsa yang diperiksa memuat lingkaran terbuka pada (1, 2) dan dua ujung pada x = 2 yaitu 3 dan 5; cacat yang lupa ditandai terletak pada x = 3 karena penyebutnya nol di sana; daftar cacat terbaca berisi tiga masukan yaitu 1, 2, dan 3",
 "Persamaan atau metode": "pertama daftar tempat yang wajib diperiksa yaitu tiap titik ganti aturan dan tiap masukan yang membuat penyebut nol misalnya x = 1, 2, dan 3, lalu periksa tanda pada tiap tempat itu satu demi satu, kemudian catat cacat yang tertandai yaitu lubang pada (1, 2) dan loncatan sebesar 2 pada x = 2, selanjutnya catat cacat yang tidak tertandai pada x = 3, dan simpulkan bahwa sketsa belum dapat diterima sebelum tanda ketiga ditambahkan",
 "Asumsi dan batas": "Aturan yang digambar orang lain tersedia untuk dibandingkan dengan sketsanya, sedangkan menilai benar atau salahnya sebuah sketsa secara keseluruhan tidak dibahas di sini karena tuntas di: Bab 22 buku ini yang didefinisikan pada bab sintesis memilih transformasi dan menilai sketsa",
 "Contoh penerapan": "Contoh pertama memeriksa sketsa aturan sepotong yang berlaku untuk x real dan menemukan loncatan pada x = 2 yang tertandai tetapi lubang pada x = 1 yang tidak; contoh kedua memeriksa sketsa fungsi lantai pada selang 0 sampai 3 yang berlaku untuk x real dan menemukan loncatan pada x = 3 yang digambar sebagai ruas tegak penghubung",
 "Kesalahan umum": "hanya memeriksa cacat yang sudah ditandai sehingga cacat yang lupa digambar lolos dari pemeriksaan; menyatakan sketsa salah seluruhnya karena satu tanda hilang padahal bentuk dan cacat lainnya benar; memeriksa titik ganti tanpa memeriksa tempat penyebut bernilai nol yang tidak tampak pada gambar",
 "Keterkaitan": "Sembilan sketsa keliru dan titik kegagalan masing-masing yang didefinisikan pada Bab 22 buku ini menjadi lanjutan pemeriksaan sketsa ini, sedangkan titik lubang terhapuskan pada fungsi rasional yang menjadi sumber salah satu cacat diberikan di Buku 01 Bab 21",
},
"E": {
 "Tujuan": "Menghadirkan grafik yang memuat lubang dan loncatan sekaligus pada satu fungsi, yaitu keadaan ketika satu gambar mempunyai dua jenis cacat pada dua masukan berbeda dan keduanya wajib ditandai dengan lambang yang tidak tertukar",
 "Cakupan": "Satu fungsi dengan lubang pada satu masukan dan loncatan pada masukan lain, urutan pemeriksaan kedua tempat itu, nilai fungsi yang ada pada loncatan tetapi tidak pada lubang, dan domain terbaca yang kehilangan tepat satu titik",
 "Kedalaman": "Gabungan dua cacat dibahas pada fungsi yang ruasnya berasal dari penyederhanaan rasional dan aturan sepotong, sedangkan gabungan yang memuat titik sudut tajam disebut hanya sebagai cacat bentuk yang berbeda jenis",
 "Istilah dan definisi": "Grafik bercacat ganda adalah grafik yang memuat lebih dari satu cacat pada masukan yang berbeda, dan tiap cacat pada grafik itu ditandai menurut jenisnya sendiri tanpa meminjam lambang cacat yang lain",
 "Notasi": "lubang pada (1, 2) dari aturan (x² − 1) dibagi (x − 1); loncatan pada x = 3 dari ketinggian 4 ke ketinggian 6 dengan besar 2; nilai fungsi pada x = 3 adalah 6 dari ruas kanan; domain terbaca seluruh real kecuali 1",
 "Persamaan atau metode": "pertama periksa masukan tempat penyebut nol yaitu x = 1 dan tandai lubang pada ketinggian 1 + 1 = 2, lalu periksa titik ganti aturan yaitu x = 3 dan baca kedua ujungnya yaitu 4 dan 6, kemudian hitung besar loncatannya yaitu 6 − 4 = 2 dan nyatakan nilai fungsinya 6 dari lingkaran penuh, selanjutnya tuliskan domain terbaca yaitu seluruh real kecuali 1, dan simpulkan bahwa kedua cacat itu berdiri sendiri-sendiri",
 "Asumsi dan batas": "Kedua cacat terjadi pada masukan yang berbeda, sedangkan titik sudut tajam sebagai cacat bentuk yang bukan cacat keberadaan titik tidak dibahas di sini karena tuntas di: Bab 13 buku ini pada pencerminan dan nilai mutlak",
 "Contoh penerapan": "Contoh pertama menandai lubang pada (1, 2) dan loncatan sebesar 2 pada x = 3 yang berlaku untuk x ≠ 1 pada satu fungsi gabungan; contoh kedua menandai loncatan pada x = 0 dari ketinggian −1 ke 1 dan lubang pada (2, 3) yang berlaku untuk x ≠ 2 pada fungsi lain lalu menyatakan nilai pada x = 0 adalah 1",
 "Kesalahan umum": "menandai loncatan dengan satu lingkaran terbuka saja sehingga nilai fungsi pada titik gantinya hilang dari gambar; menganggap ditemukannya satu cacat berarti pemeriksaan selesai sehingga cacat kedua tidak dicari; menuliskan domain yang mengecualikan masukan tempat loncatan padahal nilai fungsi pada masukan itu ada",
 "Keterkaitan": "Lingkaran terbuka sebagai tanda titik yang dikecualikan dikerjakan di Subbab A di bab ini, sedangkan penggolongan kedua cacat ini sebagai jenis diskontinuitas yang berbeda digarap di Buku 03 Bab 10",
},
},
}

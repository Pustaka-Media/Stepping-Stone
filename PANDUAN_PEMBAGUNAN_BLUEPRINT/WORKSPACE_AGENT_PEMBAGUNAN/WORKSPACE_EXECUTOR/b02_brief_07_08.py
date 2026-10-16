# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 7-8 - 100 field.

Judul dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md Bagian 4 (blok sha256 2590c6e2...).

ANGKA dihitung python3 2026-10-17:
  Bab 7: x^2 + 3 pada x = 0, 1, 2 memberi 3, 4, 7; akar(x) - 2 pada x = 0, 1, 4, 9
    memberi -2, -1, 0, 1; range y >= 0 menjadi y >= 3 sesudah digeser naik 3.
  Bab 8: (x - 2)^2 pada x = 0..4 memberi 4, 1, 0, 1, 4 dengan titik terendah (2, 0);
    (x + 3)^2 - 1 bertitik terendah (-3, -1); gabungan (x - 2)^2 + 3 bertitik
    terendah (2, 3) dan memberi 7, 4, 3, 4, 7.

ANGGARAN R1: Bab 7 satu maju (7A ke Bab 19 buku ini, berfrasa); Bab 8 satu maju
(8D ke Bab 11 buku ini, berfrasa). K-1: tiap Keterkaitan tepat dua rujukan.
"""

BRIEF = {
7: {
"A": {
 "Tujuan": "Menetapkan bahwa menambah konstanta pada keluaran memindahkan setiap titik kurva sejauh konstanta itu ke arah tegak, sehingga bentuk, lebar, dan kemiringan kurva tidak berubah sama sekali oleh pergeseran itu",
 "Cakupan": "Pengaruh penambahan konstanta positif dan negatif pada koordinat kedua tiap titik, perubahan persamaan dari y sama dengan f(x) menjadi y sama dengan f(x) tambah konstanta, dan akibatnya pada titik terendah serta titik potong sumbu",
 "Kedalaman": "Pergeseran dibahas pada parabola dan kurva akar dengan konstanta bulat, sedangkan pergeseran pada fungsi sepotong yang tiap bagiannya ikut naik diserahkan kepada penerapan langsung tanpa dibuktikan ulang",
 "Istilah dan definisi": "Pergeseran tegak adalah pemindahan seluruh kurva sejajar sumbu keluaran tanpa mengubah bentuknya, dan besar pergeserannya adalah jarak tegak antara sebuah titik pada kurva asal dan titik padanannya pada kurva hasil",
 "Notasi": "y = x² menjadi y = x² + 3; titik (0, 0) berpindah ke (0, 3); titik (1, 1) berpindah ke (1, 4); titik (2, 4) berpindah ke (2, 7); titik terendah berpindah dari (0, 0) ke (0, 3)",
 "Persamaan atau metode": "pertama ambil tiga titik pada kurva asal yaitu (0, 0), (1, 1), dan (2, 4), lalu tambahkan konstanta 3 pada koordinat kedua tiap titik sehingga diperoleh (0, 3), (1, 4), dan (2, 7), kemudian tulis persamaan hasilnya sebagai y = x² + 3 dan periksa x = 2 memberi y = 7, selanjutnya gambar kedua kurva pada satu bidang, dan simpulkan bahwa jarak tegak keduanya selalu 3 satuan",
 "Asumsi dan batas": "Konstanta yang ditambahkan berupa bilangan real tetap yang sama untuk seluruh masukan, sedangkan operasi aljabar dua fungsi beserta domain irisannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 13",
 "Contoh penerapan": "Contoh pertama menggeser y = x² naik 3 satuan yang berlaku untuk x real sehingga titik terendahnya berpindah dari (0, 0) ke (0, 3); contoh kedua menggeser y = akar(x) turun 2 satuan yang berlaku untuk x ≥ 0 sehingga titik awalnya berpindah dari (0, 0) ke (0, −2) dan nilai pada x = 9 menjadi 1",
 "Kesalahan umum": "menambahkan konstanta pada masukan padahal yang dimaksud adalah pergeseran tegak sehingga kurva berpindah ke arah yang salah; mengubah bentuk kurva saat menggesernya karena titik-titiknya tidak dipindah sejarak yang sama; menyatakan titik terendah kurva hasil tetap pada ketinggian semula",
 "Keterkaitan": "Penafsiran sebuah fungsi sebagai himpunan titik pada bidang dikerjakan di Bab 1 buku ini, sedangkan pengaruh penambahan konstanta pada keluaran sebagai operasi aljabar diberikan di Buku 01 Bab 13",
},
"B": {
 "Tujuan": "Melatih membaca arah dan besar sebuah pergeseran tegak langsung dari tanda dan nilai konstantanya, termasuk membedakan konstanta positif yang menaikkan kurva dari konstanta negatif yang menurunkannya",
 "Cakupan": "Hubungan tanda konstanta dengan arah perpindahan, pembacaan besar pergeseran sebagai jarak dua titik padanan, pengaruhnya pada range sebuah fungsi, dan keadaan khusus konstanta nol yang tidak memindahkan apa pun",
 "Kedalaman": "Pembacaan arah dilakukan pada konstanta bulat positif, negatif, dan nol, sedangkan konstanta yang bergantung pada masukan dinyatakan bukan pergeseran dan tidak digambar di subbab ini",
 "Istilah dan definisi": "Arah pergeseran tegak adalah ke atas bila konstantanya positif dan ke bawah bila konstantanya negatif, sedangkan besar pergeserannya adalah nilai mutlak konstanta itu diukur dalam satuan sumbu keluaran",
 "Notasi": "y = x² + 3 naik 3 satuan; y = x² − 1 turun 1 satuan dengan nilai −1 pada x = 0; y = x² + 0 berimpit dengan kurva asal; range y ≥ 0 berubah menjadi y ≥ 3 untuk pergeseran naik 3",
 "Persamaan atau metode": "pertama baca tanda konstanta pada persamaan hasilnya yaitu positif untuk y = x² + 3 dan negatif untuk y = x² − 1, lalu nyatakan arahnya sebagai naik 3 dan turun 1, kemudian periksa dengan satu titik padanan yaitu (0, 0) menjadi (0, 3) dan menjadi (0, −1), selanjutnya tulis perubahan range-nya dari y ≥ 0 menjadi y ≥ 3, dan simpulkan bahwa tanda konstanta selalu searah dengan perpindahan kurva",
 "Asumsi dan batas": "Persamaan hasil ditulis dalam bentuk keluaran sama dengan aturan tambah konstanta, sedangkan pembacaan pergeseran dari dua gambar tanpa persamaan apa pun tidak dibahas di sini karena tuntas di: Subbab D di bab ini",
 "Contoh penerapan": "Contoh pertama membaca y = x² + 5 yang berlaku untuk x real sebagai kenaikan 5 satuan dengan titik terendah (0, 5); contoh kedua membaca y = |x| − 4 yang berlaku untuk x real sebagai penurunan 4 satuan dengan titik sudut (0, −4) dan nilai 0 pada x = −4 serta pada x = 4",
 "Kesalahan umum": "membaca konstanta positif sebagai penurunan karena terbiasa dengan arah berlawanan pada pergeseran mendatar; menyatakan besar pergeseran dari selisih dua titik yang bukan titik padanan sehingga jaraknya keliru; menganggap konstanta nol tetap memindahkan kurva sejauh nol ke arah tertentu yang harus digambar ulang",
 "Keterkaitan": "Simetri terhadap sumbu tegak yang tidak rusak oleh pergeseran tegak dikerjakan di Bab 6 buku ini, sedangkan sifat nilai mutlak yang menjadi contoh kedua diberikan di Buku 01 Bab 2",
},
"C": {
 "Tujuan": "Melatih menggambar grafik hasil pergeseran tegak tanpa menghitung ulang seluruh titiknya, yaitu dengan memindahkan titik-titik kunci kurva asal lalu melukis bentuk yang sama melalui titik-titik yang sudah berpindah itu",
 "Cakupan": "Pemilihan titik kunci yang dipindahkan lebih dulu yaitu titik terendah, titik potong sumbu, dan titik sudut, cara melukis ulang bentuk asal melalui titik hasil pindahan, dan pemeriksaan satu titik biasa sebagai penguji",
 "Kedalaman": "Pelukisan dikerjakan pada parabola, kurva nilai mutlak, dan kurva akar, sedangkan titik kunci sebuah kurva yang belum dikenal bentuk dasarnya dicari dari tabel kecil dan bukan dari analisis",
 "Istilah dan definisi": "Titik kunci adalah titik yang letaknya menentukan gambar sebuah kurva, misalnya titik terendah sebuah parabola atau titik sudut sebuah kurva nilai mutlak, dan memindahkan kurva berarti memindahkan titik-titik kuncinya lebih dulu",
 "Notasi": "kurva asal y = |x| bertitik sudut (0, 0); hasil geser y = |x| + 2 bertitik sudut (0, 2); titik (3, 3) berpindah ke (3, 5); titik (−2, 2) berpindah ke (−2, 4)",
 "Persamaan atau metode": "pertama tandai titik kunci kurva asal yaitu titik sudut (0, 0) pada y = |x|, lalu pindahkan titik itu sejauh konstanta sehingga menjadi (0, 2) untuk y = |x| + 2, kemudian lukis dua ruas garis dengan kemiringan yang sama seperti asal yaitu naik 1 ke kanan dan turun 1 ke kiri, selanjutnya uji titik (3, 5) dengan aturannya yaitu |3| + 2 = 5, dan simpulkan bahwa gambar hasil diperoleh tanpa tabel baru",
 "Asumsi dan batas": "Bentuk kurva asal sudah dikenal dan titik kuncinya terbaca dari gambarnya, sedangkan pengenalan fungsi dasar di dalam sebuah rumus majemuk tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan pada bab sketsa gabungan dari rumus ke gambar",
 "Contoh penerapan": "Contoh pertama menggambar y = x² − 3 yang berlaku untuk x real dengan memindahkan titik terendah (0, 0) ke (0, −3) lalu melukis parabola yang sama; contoh kedua menggambar y = akar(x) + 1 yang berlaku untuk x ≥ 0 dengan memindahkan titik awal (0, 0) ke (0, 1) dan titik (4, 2) ke (4, 3)",
 "Kesalahan umum": "menghitung ulang tabel lengkap untuk kurva hasil padahal bentuknya sama persis dengan kurva asal; memindahkan titik kunci tetapi mengubah kemiringan ruasnya sehingga bentuk hasil berbeda dari asalnya; lupa memindahkan titik potong sumbu sehingga gambar hasil tampak bergeser sebagian saja",
 "Keterkaitan": "Melukis separuh kurva lalu mencerminkannya dengan bantuan simetri dikerjakan di Bab 6 buku ini, sedangkan bentuk kurva akar sebagai fungsi dasar yang digeser diberikan di Buku 01 Bab 17",
},
"D": {
 "Tujuan": "Melatih membaca besar dan arah sebuah pergeseran tegak dari dua gambar yang diberikan tanpa persamaan apa pun, dengan membandingkan titik-titik padanan yang dikenali pada kedua gambar itu",
 "Cakupan": "Pemilihan titik yang dikenali pada kedua gambar yaitu titik terendah atau titik sudut, pengukuran jarak tegak antara keduanya, penentuan arah dari urutan letaknya, dan penulisan persamaan hasil bila persamaan asalnya diketahui",
 "Kedalaman": "Kedua gambar yang dibandingkan mempunyai skala sumbu yang sama, dan pembacaan dinyatakan mustahil bila kedua gambar memakai skala yang berbeda tanpa keterangan tambahan",
 "Istilah dan definisi": "Dua titik disebut padanan bila keduanya berasal dari masukan yang sama pada kurva asal dan pada kurva hasil, dan pergeseran tegak antara dua gambar adalah jarak tegak sebuah pasangan padanan mana pun karena jarak itu sama untuk semua pasangan",
 "Notasi": "gambar asal bertitik terendah (0, 0); gambar hasil bertitik terendah (0, 3); jarak tegaknya 3 satuan; persamaan berubah dari y = x² menjadi y = x² + 3; titik padanan lain (2, 4) dan (2, 7)",
 "Persamaan atau metode": "pertama kenali satu titik pada kedua gambar yaitu titik terendah (0, 0) dan (0, 3), lalu ukur jarak tegaknya sehingga diperoleh 3 satuan ke atas, kemudian periksa pasangan padanan kedua yaitu (2, 4) dan (2, 7) yang jaraknya juga 3, selanjutnya nyatakan pergeserannya sebagai naik 3, dan simpulkan persamaan hasilnya yaitu y = x² + 3 bila asal adalah y = x²",
 "Asumsi dan batas": "Kedua gambar digambar pada bidang dan skala yang sama serta bentuknya berimpit sesudah digeser, sedangkan penentuan skala sebuah sumbu dari dua titik bertanda tidak dibahas di sini karena tuntas di: Bab 2 buku ini pada kalibrasi pembacaan grafik",
 "Contoh penerapan": "Contoh pertama membandingkan parabola bertitik terendah (0, 0) dan (0, −2) yang berlaku untuk x real dan membaca pergeseran turun 2 satuan; contoh kedua membandingkan kurva nilai mutlak bertitik sudut (0, 1) dan (0, 4) yang berlaku untuk x real dan membaca pergeseran naik 3 satuan lalu memeriksanya pada titik (2, 3) dan (2, 6)",
 "Kesalahan umum": "mengukur jarak dua titik yang bukan padanan sehingga besar pergeseran yang terbaca bergantung pada titik yang dipilih; membaca arah pergeseran dari letak kurva hasil tanpa memeriksa masukan yang sama; menyimpulkan dua gambar berbeda hanya bergeser padahal bentuknya juga berubah lebar",
 "Keterkaitan": "Kalibrasi pembacaan grafik beserta skala sumbunya dikerjakan di Bab 2 buku ini, sedangkan pembacaan domain dan range yang ikut berpindah bersama kurvanya digarap di Buku 01 Bab 11",
},
"E": {
 "Tujuan": "Menguji batas pergeseran tegak pada fungsi yang range-nya terbatas, yaitu keadaan ketika seluruh kurva berpindah tetapi himpunan nilai yang tercapainya tetap sebuah selang terbatas yang hanya berganti tempat",
 "Cakupan": "Pergeseran sebuah gelombang yang nilainya terkurung antara dua batas, perubahan batas atas dan batas bawah range-nya, kurva datar yang bergeser tanpa berubah bentuk, dan akibatnya pada nilai terbesar yang dapat dicapai",
 "Kedalaman": "Fungsi yang range-nya terbatas dibahas lewat gelombang sinus dan kurva datar, sedangkan pembuktian keterbatasan range sebuah aturan tidak dikerjakan karena keterbatasan itu dibaca dari gambarnya",
 "Istilah dan definisi": "Range terbatas adalah himpunan nilai yang terkurung di antara satu batas bawah dan satu batas atas, dan menggeser kurva dengan range terbatas memindahkan kedua batas itu sejauh konstanta yang sama tanpa memperlebar selangnya",
 "Notasi": "y = sin x mempunyai range −1 ≤ y ≤ 1; y = sin x + 2 mempunyai range 1 ≤ y ≤ 3; titik tertingginya berpindah dari ketinggian 1 ke ketinggian 3; kurva datar y = 1 menjadi y = 4 sesudah naik 3",
 "Persamaan atau metode": "pertama baca batas range kurva asal yaitu −1 ≤ y ≤ 1 untuk y = sin x, lalu tambahkan konstanta 2 pada kedua batas sehingga diperoleh 1 ≤ y ≤ 3, kemudian periksa titik tertingginya yang berpindah dari 1 menjadi 3 dan titik terendahnya dari −1 menjadi 1, selanjutnya nyatakan lebar range sebelum dan sesudah yaitu tetap 2 satuan, dan simpulkan bahwa pergeseran memindahkan range tanpa mengubah lebarnya",
 "Asumsi dan batas": "Range kurva asal sudah terbaca dari gambarnya dan konstantanya tetap, sedangkan pembacaan puncak dan lembah sebuah grafik berosilasi tidak dibahas di sini karena tuntas di: Bab 17 buku ini yang didefinisikan pada bab pembacaan grafik fungsi berosilasi",
 "Contoh penerapan": "Contoh pertama menggeser y = sin x naik 2 satuan yang berlaku untuk x real sehingga range-nya berubah dari −1 ≤ y ≤ 1 menjadi 1 ≤ y ≤ 3; contoh kedua menggeser gelombang yang terkurung antara −3 dan 3 turun 1 satuan yang berlaku untuk x real sehingga batasnya menjadi −4 dan 2 dengan nilai tengah −1",
 "Kesalahan umum": "menyatakan range hasil pergeseran ikut melebar karena kurvanya tampak lebih tinggi dari sebelumnya; hanya memindahkan batas atas range dan membiarkan batas bawahnya tetap pada tempat semula; menganggap fungsi berange terbatas menjadi tak terbatas sesudah digeser naik berapa pun besar konstantanya",
 "Keterkaitan": "Pembacaan range langsung dari sebuah grafik dikerjakan di Bab 3 buku ini, sedangkan gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di Buku 01 Bab 15",
},
},
8: {
"A": {
 "Tujuan": "Menetapkan bahwa mengganti masukan x dengan x kurang konstanta memindahkan setiap titik kurva sejauh konstanta itu ke arah mendatar, karena masukan yang lebih besar kini diperlukan untuk memperoleh keluaran yang sama seperti semula",
 "Cakupan": "Pengaruh penggantian masukan pada koordinat pertama tiap titik, perubahan persamaan dari y sama dengan f(x) menjadi y sama dengan f(x kurang konstanta), dan perpindahan titik terendah sebuah parabola sebagai penanda arahnya",
 "Kedalaman": "Pergeseran dibahas pada parabola dan kurva akar dengan konstanta bulat, sedangkan alasan arahnya ditunjukkan dengan membandingkan titik demi titik dan bukan dengan manipulasi pertidaksamaan domain",
 "Istilah dan definisi": "Pergeseran mendatar adalah pemindahan seluruh kurva sejajar sumbu masukan tanpa mengubah bentuknya, dan titik padanannya pada kurva hasil mempunyai keluaran yang sama dengan titik asal tetapi masukan yang bergeser",
 "Notasi": "y = x² menjadi y = (x − 2)²; titik (0, 0) berpindah ke (2, 0); titik (−1, 1) berpindah ke (1, 1); titik (2, 4) berpindah ke (4, 4); nilai (x − 2)² pada x = 0, 1, 2, 3, 4 adalah 4, 1, 0, 1, 4",
 "Persamaan atau metode": "pertama ambil titik (0, 0) pada y = x² yang diperoleh dari masukan 0, lalu cari masukan pada aturan baru yang memberi keluaran 0 yaitu (x − 2)² = 0 sehingga x = 2, kemudian catat titik padanannya (2, 0) dan ulangi untuk (2, 4) yang berpindah ke (4, 4), selanjutnya nyatakan perpindahannya sebagai sejauh 2 ke kanan, dan simpulkan bahwa keluaran lama dicapai pada masukan yang lebih besar",
 "Asumsi dan batas": "Konstanta yang dikurangkan dari masukan berupa bilangan real tetap, sedangkan penentuan domain alami sebuah aturan dari syarat penyebut dan akar tidak dibahas di sini karena tuntas di: Buku 01 Bab 11",
 "Contoh penerapan": "Contoh pertama menggeser y = x² ke kanan 2 satuan yang berlaku untuk x real sehingga titik terendahnya berpindah dari (0, 0) ke (2, 0); contoh kedua menggeser y = akar(x) ke kanan 4 satuan yang berlaku untuk x ≥ 4 sehingga titik awalnya berpindah dari (0, 0) ke (4, 0) dan nilai pada x = 8 menjadi 2",
 "Kesalahan umum": "mengira y sama dengan f(x kurang 2) bergeser ke kiri karena tandanya negatif padahal titik terendahnya berpindah ke kanan; memindahkan keluaran bukannya masukan sehingga kurva naik bukannya bergeser menyamping; mengganti masukan tetapi membiarkan titik terendah pada masukan semula saat menggambarnya",
 "Keterkaitan": "Pergeseran tegak sebagai bandingan arah perpindahan kurva dikerjakan di Bab 7 buku ini, sedangkan domain sebuah fungsi akar yang ikut bergeser bersama kurvanya diberikan di Buku 01 Bab 17",
},
"B": {
 "Tujuan": "Menjelaskan alasan arah pergeseran mendatar berlawanan dengan tanda yang tertulis pada masukan, yaitu karena keluaran lama hanya dapat diperoleh kembali bila masukan digeser berlawanan dari pengurangan yang dilakukan di dalam aturan",
 "Cakupan": "Pembacaan tanda di dalam kurung masukan, penelusuran satu keluaran tetap dari aturan asal ke aturan baru, perbandingan dengan pergeseran tegak yang tandanya searah, dan cara memeriksa arah dengan satu titik uji sebelum menggambar",
 "Kedalaman": "Alasan diberikan melalui penelusuran titik dan bukan melalui definisi transformasi fungsi secara umum, dan pergeseran yang konstantanya negatif dibahas sebagai kasus berlawanan dari yang positif",
 "Istilah dan definisi": "Tanda tertulis pada masukan adalah tanda operasi di dalam kurung yang memuat masukan, sedangkan arah pergeseran adalah perpindahan titik-titik kurva pada bidang, dan keduanya berlawanan untuk pergeseran mendatar",
 "Notasi": "y = (x − 2)² bergeser ke kanan 2; y = (x + 3)² bergeser ke kiri 3 dengan titik terendah (−3, 0); y = (x + 3)² − 1 bertitik terendah (−3, −1); titik uji (0, 4) pada kurva pertama berasal dari titik asal (−2, 4)",
 "Persamaan atau metode": "pertama tulis tanda tertulisnya yaitu kurang 2 pada (x − 2)², lalu selesaikan (x − 2)² = 0 untuk menemukan masukan pembuat nolnya yaitu x = 2, kemudian bandingkan dengan titik terendah asal (0, 0) sehingga perpindahannya ke kanan 2, selanjutnya periksa titik (4, 4) yang berasal dari (2, 4), dan simpulkan bahwa arah pergeseran berlawanan dengan tanda tertulis pada masukan",
 "Asumsi dan batas": "Aturan yang dibahas memuat masukan dalam satu kurung tunggal tanpa perkalian tambahan, sedangkan gabungan pergeseran mendatar dengan skala mendatar tidak dibahas di sini karena tuntas di: Bab 10 buku ini yang didefinisikan pada bab skala mendatar grafik",
 "Contoh penerapan": "Contoh pertama membaca y = (x + 3)² yang berlaku untuk x real sebagai pergeseran ke kiri 3 karena titik terendahnya berada di (−3, 0); contoh kedua membaca y = (x − 5)² yang berlaku untuk x real sebagai pergeseran ke kanan 5 lalu memeriksanya dengan nilai pada x = 5 yang memberi 0 dan pada x = 7 yang memberi 4",
 "Kesalahan umum": "membaca arah pergeseran mendatar sama seperti pergeseran tegak sehingga tanda kurang dibaca sebagai perpindahan ke kiri; memeriksa arah dari satu titik yang keluarannya berubah sehingga titik itu bukan padanan yang sah; menyatakan y sama dengan (x tambah 3) bergeser ke kanan karena melihat tanda tambah tanpa menelusuri titik terendahnya",
 "Keterkaitan": "Arah dan besar pergeseran yang dibaca dari tanda konstanta pada pergeseran tegak dikerjakan di Bab 7 buku ini, sedangkan titik balik sebuah parabola beserta letaknya diberikan di Buku 01 Bab 8",
},
"C": {
 "Tujuan": "Melatih menggambar grafik hasil pergeseran mendatar langsung dari grafik dasarnya dengan memindahkan titik-titik kunci sejauh konstanta yang tertulis, tanpa membangun tabel nilai baru untuk seluruh kurva hasil",
 "Cakupan": "Pemindahan titik terendah, titik awal, dan titik potong sebagai jangkar gambar, pelukisan ulang bentuk asal melalui jangkar yang berpindah, perubahan domain yang terbaca dari titik awal hasil, dan pemeriksaan satu titik uji",
 "Kedalaman": "Pelukisan dikerjakan pada parabola, kurva akar, dan kurva nilai mutlak, sedangkan jangkar sebuah kurva yang titik kuncinya tidak tampak dicari lebih dulu dari separuh tabel kecil",
 "Istilah dan definisi": "Jangkar gambar adalah titik kunci yang dipindahkan lebih dulu untuk menempatkan seluruh kurva hasil pada bidang, dan kurva hasil adalah bayangan kurva asal yang tiap titiknya bergeser sejarak yang sama ke arah mendatar",
 "Notasi": "kurva asal y = akar(x) bertitik awal (0, 0) dan melalui (4, 2); hasil geser y = akar(x − 4) bertitik awal (4, 0) dan melalui (8, 2); domain berubah dari x ≥ 0 menjadi x ≥ 4",
 "Persamaan atau metode": "pertama tandai titik awal kurva asal yaitu (0, 0) pada y = akar(x), lalu geser titik itu ke kanan 4 sehingga menjadi (4, 0), kemudian lukis cabang kurva yang sama melalui (8, 2) dan (5, 1), selanjutnya tulis domain hasilnya yaitu x ≥ 4 dari titik awal baru, dan simpulkan bahwa gambar selesai tanpa satu pun titik dihitung dari awal",
 "Asumsi dan batas": "Bentuk kurva asal dikenal dan titik kuncinya tampak pada gambarnya, sedangkan penentuan domain hasil operasi dua fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 13",
 "Contoh penerapan": "Contoh pertama menggambar y = (x − 2)² yang berlaku untuk x real dengan memindahkan titik terendah (0, 0) ke (2, 0) lalu melukis parabola yang sama melalui (4, 4); contoh kedua menggambar y = |x + 1| yang berlaku untuk x real dengan memindahkan titik sudut (0, 0) ke (−1, 0) dan memeriksa titik (2, 3)",
 "Kesalahan umum": "memindahkan titik kunci tetapi mempertahankan domain lama pada gambar hasil sehingga kurva akar tampak mulai dari tempat yang salah; menggambar kurva hasil dengan lebar yang berbeda padahal pergeseran tidak mengubah bentuk; menggeser sebagian titik ke kanan dan sebagian lain ke kiri karena membaca tanda tertulisnya secara tidak konsisten",
 "Keterkaitan": "Menggambar grafik yang digeser tegak tanpa menghitung ulang titiknya dikerjakan di Bab 7 buku ini, sedangkan arti nilai mutlak sebagai jarak yang menentukan titik sudut contoh kedua diberikan di Buku 01 Bab 2",
},
"D": {
 "Tujuan": "Melatih memakai pergeseran mendatar dan pergeseran tegak bersamaan pada satu kurva, dengan membaca perpindahan titik kuncinya sebagai gabungan satu langkah menyamping dan satu langkah tegak yang tidak saling mengganggu",
 "Cakupan": "Pembacaan bentuk keluaran sama dengan f(x kurang a) tambah b, perpindahan titik kunci sejauh a menyamping dan b tegak, penulisan titik kunci hasil dari kedua konstanta sekaligus, dan pemeriksaan titik uji pada kurva gabungan",
 "Kedalaman": "Gabungan dibahas pada parabola dan kurva nilai mutlak dengan dua konstanta bulat, sedangkan urutan resmi penerapan banyak transformasi sekaligus dibakukan pada bab gabungan berikutnya",
 "Istilah dan definisi": "Pergeseran gabungan adalah pemindahan kurva yang terdiri atas satu pergeseran mendatar dan satu pergeseran tegak, dan titik kunci hasilnya diperoleh dengan menerapkan kedua perpindahan itu pada titik kunci asal dalam urutan mana pun",
 "Notasi": "y = (x − 2)² + 3 bertitik terendah (2, 3); nilai pada x = 0, 1, 2, 3, 4 adalah 7, 4, 3, 4, 7; y = (x + 3)² − 1 bertitik terendah (−3, −1) dan memberi 3 pada x = −1",
 "Persamaan atau metode": "pertama baca konstanta di dalam kurung yaitu kurang 2 yang berarti ke kanan 2, lalu baca konstanta di luar yaitu tambah 3 yang berarti naik 3, kemudian terapkan keduanya pada titik terendah asal (0, 0) sehingga diperoleh (2, 3), selanjutnya uji titik (4, 7) dengan (4 − 2)² + 3 = 7, dan simpulkan bahwa titik kunci hasil ditentukan oleh kedua konstanta sekaligus",
 "Asumsi dan batas": "Kedua konstanta berupa bilangan tetap dan kurva dasarnya mempunyai titik kunci yang tunggal, sedangkan urutan baku penerapan beberapa transformasi sekaligus tidak dibahas di sini karena tuntas di: Bab 11 buku ini yang didefinisikan pada bab gabungan transformasi dan urutannya",
 "Contoh penerapan": "Contoh pertama menggambar y = (x − 2)² + 3 yang berlaku untuk x real dari titik terendah (2, 3) dan memeriksa nilai 7 pada x = 0; contoh kedua menggambar y = |x + 2| − 1 yang berlaku untuk x real dari titik sudut (−2, −1) dan memeriksa nilai 2 pada x = 1 serta nilai 0 pada x = −3",
 "Kesalahan umum": "menerapkan konstanta luar pada masukan dan konstanta dalam pada keluaran sehingga kedua arah perpindahan tertukar; memindahkan titik kunci hanya menyamping lalu menggambar kurva hasil pada ketinggian asal; membaca titik terendah gabungan sebagai (2, −3) karena tanda konstanta luar dibalik mengikuti kebiasaan mendatar",
 "Keterkaitan": "Urutan baku penerapan beberapa transformasi sekaligus yang didefinisikan pada Bab 11 buku ini menjadi tempat gabungan ini dibakukan, sedangkan bentuk parabola beserta titik baliknya diberikan di Buku 01 Bab 8",
},
"E": {
 "Tujuan": "Menguji pergeseran mendatar pada fungsi yang domainnya tidak utuh, yaitu keadaan ketika kurva yang bergeser membawa serta lubang dan ujung domainnya sehingga gambar hasil tidak boleh digambar menerus melewati bagian yang hilang itu",
 "Cakupan": "Perpindahan titik awal sebuah kurva akar dan lubang sebuah fungsi rasional bersama kurvanya, penulisan domain hasil dari domain asal yang digeser, dan keadaan kurva yang bergeser sampai sebagian gambarnya keluar dari selang yang sedang ditampilkan",
 "Kedalaman": "Domain tidak utuh yang dibahas berupa selang setengah terbuka dan satu titik yang dikecualikan, sedangkan penggolongan titik hilang itu sebagai lubang terhapuskan diserahkan kepada buku prasyarat dan buku limit",
 "Istilah dan definisi": "Domain tidak utuh adalah domain yang tidak memuat seluruh bilangan real, misalnya karena sebuah titik dikecualikan atau karena masukan dibatasi dari bawah, dan pergeseran mendatar memindahkan kekurangan itu sejauh pergeserannya",
 "Notasi": "y = akar(x) berdomain x ≥ 0 menjadi y = akar(x − 4) berdomain x ≥ 4; fungsi (x² − 1) dibagi (x − 1) berdomain x ≠ 1; hasil gesernya (x − 3) pada aturan yang digeser 2 satuan berdomain x ≠ 3",
 "Persamaan atau metode": "pertama tuliskan domain asal yaitu x ≥ 0 untuk y = akar(x) dan x ≠ 1 untuk aturan berlubang, lalu tambahkan besar pergeseran pada tiap batas domain sehingga menjadi x ≥ 4 dan x ≠ 3, kemudian gambar kurva hasil hanya pada domain barunya, selanjutnya periksa bahwa titik awal berpindah dari (0, 0) ke (4, 0) dan lubang dari x = 1 ke x = 3, dan simpulkan bahwa kekurangan domain ikut berpindah bersama kurvanya",
 "Asumsi dan batas": "Pergeseran yang dipakai murni mendatar tanpa skala yang mengubah lebar domain, sedangkan penandaan lubang dengan lingkaran terbuka sebagai lambang resmi tidak dibahas di sini karena tuntas di: Buku 02 Bab 18 pada penandaan lubang dan loncatan",
 "Contoh penerapan": "Contoh pertama menggeser y = akar(x) ke kanan 4 satuan yang berlaku untuk x ≥ 4 sehingga titik awalnya menjadi (4, 0) dan nilai pada x = 8 adalah 2; contoh kedua menggeser kurva berlubang pada x = 1 sejauh 2 satuan ke kanan yang berlaku untuk x ≠ 3 sehingga lubangnya berpindah ke x = 3 sedangkan nilai pada x = 4 tetap terbaca dari aturan yang digeser",
 "Kesalahan umum": "menggambar kurva hasil menerus melewati lubang yang sudah berpindah karena mengira pergeseran menutup kekurangan domain; menuliskan domain hasil sama dengan domain asal padahal seluruh kurva sudah berpindah tempat; menggeser kurva tetapi membiarkan titik awalnya pada masukan lama sehingga domain tertulis dan gambar tidak cocok",
 "Keterkaitan": "Fungsi rasional dan titik lubang terhapuskan yang menjadi contoh kedua diberikan di Buku 01 Bab 21, sedangkan pembacaan domain langsung dari sebuah gambar dikerjakan di Bab 3 buku ini",
},
},
}

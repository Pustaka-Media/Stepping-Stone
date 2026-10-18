# Buku 04 — Turunan dan Aturan Diferensiasi

**Catatan:** Batas: definisi dan aturan diferensiasi fungsi satu peubah beserta notasinya; optimasi dan analisis grafik menjadi milik Buku 05–06, implisit serta fungsi invers menjadi milik Buku 07, hampiran dan teorema nilai rata-rata menjadi milik Buku 08.

# DAFTAR BAB BUKU 04

<details>
<summary><strong>Bab 1: Definisi turunan: kemiringan garis singgung dan laju sesaat</strong></summary>

**Batas bab:** Hasil bagi beda hingga sebagai laju rata-rata sudah tuntas di Buku 01 Bab 23; yang digarap di sini adalah pengambilan limitnya, bukan penyederhanaan bentuk aljabarnya

**Catatan:** Turunan diperkenalkan sebagai nilai limit hasil bagi beda hingga, yang sekaligus dibaca sebagai kemiringan garis singgung kurva pada satu titik dan sebagai laju perubahan sesaat sebuah besaran, dan pembaca dilatih menyusun hasil bagi itu, mengambil limitnya pada satu titik, lalu memperluasnya menjadi fungsi turunan yang berlaku untuk banyak titik, dan kasus batasnya adalah titik sudut tajam, tempat kemiringan dari kiri dan dari kanan tidak sama sehingga turunan tidak ada walaupun kurvanya bersambung.

<details>
<summary><strong>A. Kemiringan garis sekan dan hasil bagi beda hingga</strong></summary>

**Catatan:** Pembaca mampu menyusun hasil bagi beda hingga dari sebuah fungsi pada selang yang diberikan dan menafsirkan nilainya sebagai kemiringan garis sekan yang menghubungkan dua titik kurva. Adapun bahan yang digarapnya garis sekan yang menghubungkan titik (a, f(a)) dan (a+h, f(a+h)), hasil bagi beda hingga (f(a+h) − f(a)) dibagi h, dan kemiringan rata-rata sebuah fungsi pada selang tertutup.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun hasil bagi beda hingga dari sebuah fungsi pada selang yang diberikan dan menafsirkan nilainya sebagai kemiringan garis sekan yang menghubungkan dua titik kurva.
- **Cakupan:** Garis sekan yang menghubungkan titik (a, f(a)) dan (a+h, f(a+h)), hasil bagi beda hingga (f(a+h) − f(a)) dibagi h, dan kemiringan rata-rata sebuah fungsi pada selang tertutup.
- **Kedalaman:** Pembahasan berhenti pada penyusunan dan penafsiran hasil bagi; pengambilan limit h menuju 0 belum dilakukan di sini karena itu pekerjaan Subbab B bab ini.
- **Istilah dan definisi:** Garis sekan adalah garis lurus yang memotong kurva pada dua titik; hasil bagi beda hingga adalah selisih nilai fungsi dibagi selisih nilai masukan pada selang yang sama.
- **Notasi:** Masukan awal ditulis a, langkah selangnya ditulis h, nilai fungsi ditulis f(a) dan f(a+h), dan kemiringan garis sekan ditulis m sekan supaya berbeda dari kemiringan garis singgung.
- **Persamaan atau metode:** Pertama tentukan dua titik kurva (a, f(a)) dan (a+h, f(a+h)), lalu hitung m sekan = (f(a+h) − f(a)) / h dan sederhanakan bentuknya sampai h pada penyebut tercoret, misalnya untuk f(x) = x^2 diperoleh m sekan = 2a + h.
- **Asumsi dan batas:** Fungsi dianggap terdefinisi pada seluruh selang dari a sampai a+h dan h dianggap tidak nol; tidak ada materi yang didelegasikan dari subbab pembuka ini.
- **Contoh penerapan:** Contoh pertama: untuk f(x) = x^2 pada domain x dari 2 sampai 3, kemiringan sekannya (9 − 4) / 1 = 5; contoh kedua: untuk fungsi yang sama dari 2 sampai 2,5, kemiringannya (6,25 − 4) / 0,5 = 4,5 dan berlaku pada selang yang lebih sempit itu.
- **Kesalahan umum:** Pembaca menukar urutan selisih pada pembilang sehingga tanda kemiringan terbalik dari yang seharusnya; pembaca memakai h = 0 pada hasil bagi sehingga memperoleh pembagian oleh nol yang tidak terdefinisi
- **Keterkaitan:** Hasil bagi ini menjadi bahan baku definisi turunan pada Subbab B di bab ini, sedangkan penyederhanaan aljabarnya sendiri sudah dilatih pada Buku 01 Bab 23.

</details>

<details>
<summary><strong>B. Definisi turunan pada satu titik sebagai limit hasil bagi beda hingga</strong></summary>

**Catatan:** Pembaca mampu menuliskan definisi turunan pada satu titik sebagai limit hasil bagi beda hingga dan menghitungnya untuk fungsi kuadrat sederhana sampai memperoleh satu bilangan kemiringan. Yang digarap di sini definisi f'(a) = limit h menuju 0 dari (f(a+h) − f(a)) / h, syarat limit kiri dan kanan pada definisi itu, dan perhitungan lengkap untuk fungsi pangkat dua serta fungsi linear-kuadrat campuran.

**Brief:**
- **Tujuan:** Pembaca mampu menuliskan definisi turunan pada satu titik sebagai limit hasil bagi beda hingga dan menghitungnya untuk fungsi kuadrat sederhana sampai memperoleh satu bilangan kemiringan.
- **Cakupan:** Definisi f'(a) = limit h menuju 0 dari (f(a+h) − f(a)) / h, syarat limit kiri dan kanan pada definisi itu, dan perhitungan lengkap untuk fungsi pangkat dua serta fungsi linear-kuadrat campuran.
- **Kedalaman:** Turunan dihitung hanya pada satu titik bernama a; turunan sebagai fungsi yang berlaku untuk semua x ditunda ke Subbab C di bab ini supaya dua gagasan itu tidak tercampur.
- **Istilah dan definisi:** Turunan f pada titik a adalah nilai limit hasil bagi beda hingga bila limit itu ada; fungsi disebut terturunkan pada a bila limit dari arah kiri dan kanan pada titik itu sama.
- **Notasi:** Turunan pada satu titik ditulis f'(a) dengan tanda aksen, peubah langkah ditulis h yang menuju 0, dan syarat keberadaannya ditulis sebagai limit dua arah pada titik a.
- **Persamaan atau metode:** Pertama susun f'(a) = limit dari (f(a+h) − f(a)) / h, lalu uraikan f(a+h) dan sederhanakan pembilangnya sampai faktor h dapat dicoret, kemudian substitusikan h = 0, misalnya f(x) = x^2 − 3x memberi f'(1) = limit dari (−h + h^2) / h = −1.
- **Asumsi dan batas:** Fungsi wajib terdefinisi pada lingkungan dua arah di sekitar a dan limitnya wajib ada; teknik membuktikan limit secara epsilon-delta tidak dibahas di sini karena tuntas di: Buku 03 Bab 2.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 pada domain semua bilangan real dan titik a = 2 memberi f'(2) = 4; contoh kedua: f(x) = x^2 − 3x pada titik a = 1 memberi f'(1) = −1, dan kedua hasil ini berlaku sebagai kemiringan setempat pada titiknya masing-masing.
- **Kesalahan umum:** Pembaca mensubstitusikan h = 0 sebelum mencoret h pada penyebut sehingga memperoleh bentuk 0/0 lalu menyerah; pembaca menulis hasil limit sebagai fungsi dari h padahal h sudah dilenyapkan oleh limit
- **Keterkaitan:** Bentuk umum untuk sembarang titik x dibangun pada Subbab C di bab ini, sedangkan gagasan limit yang dipakai di sini ditetapkan pada Buku 03 Bab 2.

</details>

<details>
<summary><strong>C. Turunan sebagai fungsi: dari turunan di satu titik ke aturan turunan</strong></summary>

**Catatan:** Pembaca mampu menjalankan definisi turunan dengan titik umum x sehingga diperoleh rumus turunan sebagai fungsi baru, lalu memakai rumus itu untuk menilai kemiringan pada titik mana pun. Bahannya peralihan dari f'(a) ke f'(x), turunan sebagai fungsi yang domainnya adalah himpunan titik tempat limitnya ada, dan pembacaan nilai f'(x) sebagai kemiringan setempat.

**Brief:**
- **Tujuan:** Pembaca mampu menjalankan definisi turunan dengan titik umum x sehingga diperoleh rumus turunan sebagai fungsi baru, lalu memakai rumus itu untuk menilai kemiringan pada titik mana pun.
- **Cakupan:** Peralihan dari f'(a) ke f'(x), turunan sebagai fungsi yang domainnya adalah himpunan titik tempat limitnya ada, dan pembacaan nilai f'(x) sebagai kemiringan setempat.
- **Kedalaman:** Rumus turunan diturunkan untuk fungsi pangkat dua dan pangkat tiga saja; aturan umum untuk keluarga fungsi lain dibangun bertahap mulai dari aturan yang didefinisikan pada Bab 2 buku ini.
- **Istilah dan definisi:** Fungsi turunan f' adalah fungsi baru yang memetakan tiap x ke kemiringan kurva f pada titik itu; domain f' dapat lebih kecil daripada domain f dan tidak pernah lebih besar.
- **Notasi:** Turunan sebagai fungsi ditulis f'(x) atau dy/dx bila fungsi dinyatakan sebagai y = f(x), dan nilai pada titik tertentu ditulis f'(a) dengan a menggantikan x pada rumus itu.
- **Persamaan atau metode:** Pertama tulis f'(x) = limit dari (f(x+h) − f(x)) / h, lalu uraikan f(x+h) dan coret faktor h yang sama, kemudian masukkan h = 0, misalnya f(x) = x^3 memberi f'(x) = limit dari (3x^2 h + 3x h^2 + h^3) / h = 3x^2.
- **Asumsi dan batas:** Rumus yang diperoleh hanya berlaku pada x tempat limit definisinya ada; penurunan rumus untuk pangkat yang lebih umum tidak dibahas di sini karena tuntas di: aturan pangkat pada bab turunan dari definisi di buku ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^3 pada domain semua bilangan real memberi f'(x) = 3x^2 sehingga f'(2) = 12; contoh kedua: f(x) = x^2 memberi f'(x) = 2x sehingga f'(−3) = −6, dan kedua nilai berlaku sebagai kemiringan kurva pada titiknya.
- **Kesalahan umum:** Pembaca menganggap f'(x) sebuah bilangan padahal ia fungsi yang nilainya berubah mengikuti x; pembaca memakai rumus turunan pada titik yang berada di luar domain fungsi asalnya
- **Keterkaitan:** Makna geometris dan fisis rumus ini ditafsirkan pada Subbab D di bab ini, sedangkan perhitungan limit satu sisi yang menopangnya dibahas pada Buku 03 Bab 3.

</details>

<details>
<summary><strong>D. Garis singgung kurva dan laju sesaat sebagai dua makna turunan</strong></summary>

**Catatan:** Pembaca mampu menafsirkan nilai turunan pada satu titik sebagai kemiringan garis singgung kurva dan sebagai laju perubahan sesaat, serta menyusun persamaan garis singgung dari nilai itu. Adapun bahan yang digarapnya garis singgung sebagai garis yang kemiringannya f'(a) dan melalui titik (a, f(a)), laju sesaat sebagai limit laju rata-rata, dan pembacaan tanda turunan sebagai arah perubahan sesaat.

**Brief:**
- **Tujuan:** Pembaca mampu menafsirkan nilai turunan pada satu titik sebagai kemiringan garis singgung kurva dan sebagai laju perubahan sesaat, serta menyusun persamaan garis singgung dari nilai itu.
- **Cakupan:** Garis singgung sebagai garis yang kemiringannya f'(a) dan melalui titik (a, f(a)), laju sesaat sebagai limit laju rata-rata, dan pembacaan tanda turunan sebagai arah perubahan sesaat.
- **Kedalaman:** Persamaan garis singgung disusun hanya bila kemiringannya sudah dihitung dari definisi; teknik garis singgung dan garis normal untuk kurva umum ditunda ke bab garis singgung dan garis normal buku ini.
- **Istilah dan definisi:** Garis singgung kurva pada titik (a, f(a)) adalah garis melalui titik itu yang kemiringannya sama dengan turunan di sana; laju sesaat adalah limit laju perubahan rata-rata pada selang yang menyempit ke satu saat.
- **Notasi:** Persamaan garis singgung ditulis y − f(a) = f'(a) (x − a), laju sesaat besaran s terhadap waktu ditulis ds/dt, dan satuan laju ditulis sebagai satuan besaran per satuan waktu.
- **Persamaan atau metode:** Pertama hitung f'(a) sebagai kemiringan, lalu tulis y − f(a) = f'(a)(x − a) dan sederhanakan ruas kanannya, misalnya f(x) = x^2 pada a = 1 memberi garis singgung y − 1 = 2(x − 1) atau y = 2x − 1.
- **Asumsi dan batas:** Penafsiran laju memakai besaran yang berubah kontinu terhadap waktu; penurunan persamaan garis dari dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 8.
- **Contoh penerapan:** Contoh pertama: pada f(x) = x^2 dengan domain semua bilangan real, garis singgung di titik (1, 1) adalah y = 2x − 1; contoh kedua: jarak s(t) = t^2 meter pada saat t = 3 detik memberi laju sesaat 6 meter per detik, berlaku pada saat itu juga.
- **Kesalahan umum:** Pembaca menyusun garis singgung dengan kemiringan laju rata-rata pada selang lebar, bukan turunan pada titiknya; pembaca menafsirkan turunan negatif sebagai besar laju padahal tanda itu menunjukkan arah penurunan besaran
- **Keterkaitan:** Persamaan garis singgung ini diperumum ke kurva apa pun yang persamaannya didefinisikan pada Bab 4 buku ini, sedangkan laju rata-rata yang menjadi titik tolaknya sudah dibahas pada Buku 01 Bab 23.

</details>

<details>
<summary><strong>E. Kasus batas: titik sudut tajam tempat kemiringan kiri dan kanan berbeda</strong></summary>

**Catatan:** Pembaca mampu menunjukkan bahwa fungsi nilai mutlak tidak terturunkan pada titik sudutnya dengan menghitung kemiringan sekan dari kiri dan dari kanan lalu membandingkan kedua limit sepihak itu. Yang digarap di sini kasus batas titik sudut tajam pada grafik fungsi nilai mutlak, kemiringan sekan kiri dan kanan pada titik sudut, dan kesimpulan bahwa turunan tidak ada bila kedua kemiringan sepihak itu berbeda.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan bahwa fungsi nilai mutlak tidak terturunkan pada titik sudutnya dengan menghitung kemiringan sekan dari kiri dan dari kanan lalu membandingkan kedua limit sepihak itu.
- **Cakupan:** Kasus batas titik sudut tajam pada grafik fungsi nilai mutlak, kemiringan sekan kiri dan kanan pada titik sudut, dan kesimpulan bahwa turunan tidak ada bila kedua kemiringan sepihak itu berbeda.
- **Kedalaman:** Kasus yang dibedah hanya titik sudut dari fungsi nilai mutlak yang digeser; klasifikasi umum ketakterturunan dikerjakan tuntas pada bab keterdiferensialan buku ini.
- **Istilah dan definisi:** Titik sudut tajam adalah titik pada grafik tempat arah kurva berubah mendadak; turunan sepihak adalah limit hasil bagi beda hingga yang h-nya menuju 0 dari satu arah saja.
- **Notasi:** Fungsi contoh ditulis f(x) = |x − 2| dengan titik sudut di x = 2, kemiringan sepihak kiri ditulis f'(2−) dan kemiringan sepihak kanan ditulis f'(2+) supaya keduanya dapat dibandingkan.
- **Persamaan atau metode:** Pertama hitung limit sepihak kiri (f(2+h) − f(2)) / h untuk h negatif dan diperoleh −1, lalu hitung limit sepihak kanan untuk h positif dan diperoleh 1, kemudian simpulkan f'(2) tidak ada karena −1 ≠ 1.
- **Asumsi dan batas:** Pemeriksaan memakai definisi sepihak pada titik sudut itu sendiri; pembahasan garis singgung yang tidak tunggal pada bentuk kurva lain tidak dibahas di sini karena tuntas di: bab garis singgung kurva umum pada buku ini.
- **Contoh penerapan:** Contoh pertama: f(x) = |x − 2| pada domain semua bilangan real tidak terturunkan di x = 2 karena kemiringan kirinya −1 dan kanannya 1; contoh kedua: f(x) = |x| + 3 pada titik x = 0 menunjukkan pola yang sama dan berlaku untuk semua titik sudut sejenis.
- **Kesalahan umum:** Pembaca menyatakan fungsi tidak kontinu pada titik sudut padahal fungsi nilai mutlak kontinu di sana; pembaca mengambil satu arah saja lalu menyimpulkan turunan ada dari kemiringan sepihak itu
- **Keterkaitan:** Pemeriksaan sepihak ini diperluas menjadi telaah keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan sifat grafik nilai mutlaknya sendiri sudah digambar pada Buku 02 Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 2: Menghitung turunan dari definisi: fungsi pangkat dan fungsi akar</strong></summary>

**Batas bab:** Bukti umum aturan pangkat untuk pangkat real dikerjakan lewat diferensiasi logaritmik pada bab-bab akhir buku ini; di sini pangkat yang digarap adalah pangkat bulat, pecahan sederhana, dan negatif

**Catatan:** Definisi turunan dijalankan secara eksplisit pada fungsi pangkat dan fungsi akar, supaya pembaca melihat dari mana aturan pangkat berasal sebelum aturan itu dipakai sebagai jalan pintas, dan perkalian sekawan dipakai untuk menghilangkan akar pada pembilang, dan fungsi kebalikan diturunkan dengan menyamakan penyebut, dan kasus batasnya adalah pangkat berpenyebut genap pada titik ujung domain, tempat kemiringan membesar tanpa batas dan garis singgungnya tegak.

<details>
<summary><strong>A. Turunan fungsi pangkat bulat dari definisi limit</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi pangkat bulat dari definisi limit dengan menguraikan (x+h) berpangkat n, lalu membaca pola hasilnya sebagai aturan pangkat untuk pangkat bulat positif. Yang digarap di sini penguraian binomial sederhana untuk pangkat dua, tiga, dan empat, pencoretan faktor h pada hasil bagi beda hingga, dan pola turunan x^n menjadi n x^(n−1) untuk n bulat positif.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi pangkat bulat dari definisi limit dengan menguraikan (x+h) berpangkat n, lalu membaca pola hasilnya sebagai aturan pangkat untuk pangkat bulat positif.
- **Cakupan:** Penguraian binomial sederhana untuk pangkat dua, tiga, dan empat, pencoretan faktor h pada hasil bagi beda hingga, dan pola turunan x^n menjadi n x^(n−1) untuk n bulat positif.
- **Kedalaman:** Pembuktian dibatasi pada pangkat bulat positif kecil yang uraian binomialnya masih tertulis penuh; aturan pangkat untuk pangkat real dibuktikan kemudian lewat diferensiasi logaritmik buku ini.
- **Istilah dan definisi:** Aturan pangkat adalah rumus turunan fungsi pangkat yang menyatakan turunan x^n sama dengan n dikali x^(n−1); uraian binomial adalah penjabaran (x+h)^n menjadi suku-suku berpangkat menurun.
- **Notasi:** Pangkat ditulis n sebagai bilangan bulat positif, hasil bagi beda hingga ditulis ((x+h)^n − x^n) / h, dan turunan fungsi pangkat ditulis d/dx x^n = n x^(n−1).
- **Persamaan atau metode:** Pertama uraikan (x+h)^n dan kurangkan x^n, lalu faktorkan h dari seluruh pembilang dan coret dengan penyebutnya, kemudian masukkan h = 0, misalnya n = 3 memberi turunan = limit dari (3x^2 h + 3x h^2 + h^3) / h = 3x^2.
- **Asumsi dan batas:** Pangkat n dianggap bilangan bulat positif dan x bebas pada seluruh bilangan real; pembuktian untuk pangkat pecahan tidak dibahas di sini karena tuntas di: Subbab C di bab ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^4 pada domain semua bilangan real memberi f'(x) = 4x^3 sehingga f'(1) = 4; contoh kedua: f(x) = x^2 memberi f'(−2) = −4, dan kedua hasil berlaku pada seluruh domain pangkat bulatnya.
- **Kesalahan umum:** Pembaca menurunkan pangkat dengan mengalikan koefisien tetapi lupa mengurangi pangkatnya satu; pembaca mencoret h sebelum mengurangkan x^n sehingga suku pertama hilang tanpa alasan
- **Keterkaitan:** Pola yang sama dijalankan untuk fungsi akar pada Subbab B di bab ini, sedangkan penguraian pangkat yang dipakai di sini dilatih pada Buku 01 Bab 4.

</details>

<details>
<summary><strong>B. Turunan fungsi akar kuadrat lewat perkalian sekawan</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi akar kuadrat dari definisi limit dengan merasionalkan pembilang memakai perkalian sekawan, sampai diperoleh rumus turunan satu per dua akar x. Bahannya hasil bagi beda hingga untuk fungsi akar kuadrat, perkalian sekawan (√(x+h) + √x) untuk menghilangkan akar pada pembilang, dan rumus turunan akar kuadrat beserta domain berlakunya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi akar kuadrat dari definisi limit dengan merasionalkan pembilang memakai perkalian sekawan, sampai diperoleh rumus turunan satu per dua akar x.
- **Cakupan:** Hasil bagi beda hingga untuk fungsi akar kuadrat, perkalian sekawan (√(x+h) + √x) untuk menghilangkan akar pada pembilang, dan rumus turunan akar kuadrat beserta domain berlakunya.
- **Kedalaman:** Teknik sekawan dijalankan penuh untuk akar kuadrat; akar pangkat tiga dan akar umum ditunda karena memerlukan identitas faktorisasi yang berbeda.
- **Istilah dan definisi:** Sekawan dari √(x+h) − √x adalah √(x+h) + √x; merasionalkan pembilang berarti mengalikan pembilang dan penyebut dengan sekawan itu supaya akar pada pembilang lenyap.
- **Notasi:** Fungsi ditulis f(x) = √x dengan domain x ≥ 0, hasil bagi beda hingga ditulis (√(x+h) − √x) / h, dan turunannya ditulis f'(x) = 1 / (2√x) untuk x > 0.
- **Persamaan atau metode:** Pertama kalikan hasil bagi dengan sekawan (√(x+h) + √x) / (√(x+h) + √x) sehingga pembilang menjadi (x + h) − x = h, lalu coret h dan masukkan h = 0, sehingga diperoleh f'(x) = 1 / (2√x).
- **Asumsi dan batas:** Rumus hanya berlaku untuk x > 0 karena pada x = 0 penyebutnya nol; sifat akar dan perkalian sekawan sebagai alat aljabar tidak dibahas di sini karena tuntas di: Buku 01 Bab 4.
- **Contoh penerapan:** Contoh pertama: f(x) = √x pada domain x > 0 memberi f'(4) = 1 / (2 · 2) = 0,25; contoh kedua: pada x = 9 diperoleh f'(9) = 1 / 6, dan kedua nilai berlaku hanya pada bagian dalam domain akarnya.
- **Kesalahan umum:** Pembaca mengalikan sekawan hanya pada pembilang sehingga nilai hasil bagi berubah; pembaca memakai rumus turunan akar pada x = 0 dan menerima penyebut nol sebagai jawaban
- **Keterkaitan:** Teknik yang sama diperluas ke pangkat pecahan pada Subbab C di bab ini, sedangkan penafsiran kemiringan hasilnya mengikuti makna garis singgung pada Buku 04 Bab 1.

</details>

<details>
<summary><strong>C. Turunan pangkat pecahan dan pangkat negatif dari definisi</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi berpangkat pecahan dan berpangkat negatif dari definisi pada titik tertentu, serta menyatakan pada titik mana turunan itu tidak ada. Adapun bahan yang digarapnya turunan x^(1/3) dan x^(1/2) pada titik positif dari definisi, turunan pangkat negatif lewat penulisan ulang sebagai pecahan, dan hubungan antara menyempitnya domain dengan tidak adanya turunan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi berpangkat pecahan dan berpangkat negatif dari definisi pada titik tertentu, serta menyatakan pada titik mana turunan itu tidak ada.
- **Cakupan:** Turunan x^(1/3) dan x^(1/2) pada titik positif dari definisi, turunan pangkat negatif lewat penulisan ulang sebagai pecahan, dan hubungan antara menyempitnya domain dengan tidak adanya turunan.
- **Kedalaman:** Perhitungan dari definisi dilakukan pada titik tertentu, bukan sebagai rumus umum; rumus umum pangkat real dibuktikan lewat diferensiasi logaritmik pada buku ini.
- **Istilah dan definisi:** Pangkat pecahan p/q berarti akar ke-q dari pangkat p; pangkat negatif berarti kebalikan dari pangkat positifnya, sehingga x^(−1) sama dengan 1/x untuk x tidak nol.
- **Notasi:** Pangkat pecahan ditulis x^(1/2) dan x^(1/3), pangkat negatif ditulis x^(−2), dan turunan pada titik a ditulis f'(a) supaya jelas bahwa hasilnya bilangan pada titik itu.
- **Persamaan atau metode:** Pertama tulis ulang pangkat pecahan sebagai akar dan pangkat negatif sebagai pecahan, lalu susun hasil bagi beda hingga pada titik a dan rasionalkan atau samakan penyebutnya, kemudian ambil limitnya, misalnya turunan x^(1/2) pada a = 9 adalah 1 / (2√9) = 1/6.
- **Asumsi dan batas:** Pangkat pecahan berpenyebut genap menuntut basis tidak negatif; pembuktian aturan pangkat untuk semua pangkat real tidak dibahas di sini karena tuntas di: aturan pangkat real yang didefinisikan pada Bab 11 buku ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^(1/3) pada domain semua bilangan real memberi f'(8) = 1 / (3 · 4) = 1/12 karena akar kubik dari 8 adalah 2; contoh kedua: f(x) = x^(−2) pada x = 1 memberi f'(1) = −2, dan keduanya berlaku pada titik yang disebut itu.
- **Kesalahan umum:** Pembaca menerapkan pola n x^(n−1) pada pangkat pecahan tanpa memeriksa domain basisnya; pembaca menganggap turunan x^(1/3) ada pada x = 0 padahal penyebut hasilnya nol di sana
- **Keterkaitan:** Kasus pangkat negatif diteruskan secara khusus pada Subbab D di bab ini, sedangkan pembacaan domain fungsi pangkatnya dilatih pada Buku 01 Bab 11.

</details>

<details>
<summary><strong>D. Turunan fungsi kebalikan satu per x dari definisi limit</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi kebalikan satu per x dari definisi limit dengan menyamakan penyebut pada pembilang, sampai diperoleh rumus turunan negatif satu per x kuadrat. Yang digarap di sini hasil bagi beda hingga untuk f(x) = 1/x, penyamaan penyebut x(x+h) pada pembilang, pencoretan faktor h, dan rumus turunan −1/x^2 beserta titik pengecualiannya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi kebalikan satu per x dari definisi limit dengan menyamakan penyebut pada pembilang, sampai diperoleh rumus turunan negatif satu per x kuadrat.
- **Cakupan:** Hasil bagi beda hingga untuk f(x) = 1/x, penyamaan penyebut x(x+h) pada pembilang, pencoretan faktor h, dan rumus turunan −1/x^2 beserta titik pengecualiannya.
- **Kedalaman:** Satu fungsi ini dikerjakan tuntas dari definisi; aturan hasil bagi yang menggeneralisasikannya didefinisikan pada Bab 5 buku ini dan tidak dipakai lebih dulu di sini.
- **Istilah dan definisi:** Fungsi kebalikan adalah fungsi yang memetakan x ke 1/x; titik pengecualian adalah titik yang dikeluarkan dari domain karena membuat penyebut bernilai nol.
- **Notasi:** Fungsi ditulis f(x) = 1/x dengan x ≠ 0, hasil bagi ditulis (1/(x+h) − 1/x) / h, dan turunannya ditulis f'(x) = −1 / x^2 pada domain yang sama.
- **Persamaan atau metode:** Pertama samakan penyebut pembilang menjadi (x − (x+h)) / (x(x+h)) = −h / (x(x+h)), lalu coret h dengan penyebut luar dan masukkan h = 0, sehingga diperoleh f'(x) = −1 / x^2.
- **Asumsi dan batas:** Seluruh perhitungan menuntut x tidak nol dan h cukup kecil supaya x+h juga tidak nol; tidak ada materi yang didelegasikan dari subbab ini.
- **Contoh penerapan:** Contoh pertama: f(x) = 1/x pada domain x > 0 memberi f'(2) = −1/4 = −0,25; contoh kedua: pada x = −1 diperoleh f'(−1) = −1, dan kedua nilai berlaku pada cabang domainnya masing-masing.
- **Kesalahan umum:** Pembaca lupa tanda negatif yang muncul dari urutan pengurangan pada pembilang; pembaca menyatakan turunan 1/x adalah 1 lagi karena menganggap kebalikan tidak berubah saat diturunkan
- **Keterkaitan:** Fungsi ini menjadi bahan kasus batas pangkat pada Subbab E di bab ini, sedangkan bentuk umumnya sebagai hasil bagi dibangun pada Buku 04 Bab 5.

</details>

<details>
<summary><strong>E. Kasus batas: pangkat pecahan yang domainnya menyempit di titik nol</strong></summary>

**Catatan:** Pembaca mampu menganalisis turunan fungsi berpangkat pecahan pada titik nol domainnya dan menyimpulkan bahwa garis singgungnya tegak sehingga turunan hingga tidak ada di sana. Bahannya kasus batas pangkat pecahan berpenyebut genap pada titik ujung domain, perilaku hasil bagi beda hingga √h dibagi h, dan pengertian garis singgung tegak sebagai pengganti turunan hingga.

**Brief:**
- **Tujuan:** Pembaca mampu menganalisis turunan fungsi berpangkat pecahan pada titik nol domainnya dan menyimpulkan bahwa garis singgungnya tegak sehingga turunan hingga tidak ada di sana.
- **Cakupan:** Kasus batas pangkat pecahan berpenyebut genap pada titik ujung domain, perilaku hasil bagi beda hingga √h dibagi h, dan pengertian garis singgung tegak sebagai pengganti turunan hingga.
- **Kedalaman:** Analisis berhenti pada kesimpulan garis singgung tegak; penggolongan lengkap titik tempat turunan tidak ada dikerjakan pada bab keterdiferensialan buku ini.
- **Istilah dan definisi:** Titik ujung domain adalah titik yang hanya mempunyai lingkungan sepihak di dalam domain; garis singgung tegak adalah garis vertikal yang menjadi posisi limit garis sekan bila kemiringannya membesar tanpa batas.
- **Notasi:** Fungsi contoh ditulis f(x) = √x pada domain x ≥ 0, hasil bagi pada titik nol ditulis √h / h = 1 / √h, dan kemiringan yang membesar ditulis menuju tak hingga.
- **Persamaan atau metode:** Pertama susun hasil bagi beda hingga pada a = 0 dan diperoleh √h / h, lalu sederhanakan menjadi 1 / √h dan amati nilainya membesar saat h mengecil, kemudian simpulkan kemiringan menuju tak hingga dan garis singgungnya adalah x = 0.
- **Asumsi dan batas:** Pemeriksaan hanya dari arah kanan karena domainnya sepihak; telaah turunan sepihak secara umum tidak dibahas di sini karena tuntas di: bab keterdiferensialan pada buku ini.
- **Contoh penerapan:** Contoh pertama: f(x) = √x pada domain x ≥ 0 mempunyai hasil bagi 1/√h yang bernilai 10 pada h = 0,01 dan terus membesar; contoh kedua: f(x) = x^(1/2) pada titik yang sama menunjukkan garis singgung tegak x = 0 dan berlaku sebagai kasus ujung domain.
- **Kesalahan umum:** Pembaca menulis f'(0) = tak hingga seolah tak hingga adalah bilangan turunan yang sah; pembaca memakai rumus 1/(2√x) pada x = 0 tanpa menyadari penyebutnya nol
- **Keterkaitan:** Kasus ujung domain ini menjadi satu golongan pada telaah keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan gambar grafik akarnya sudah dilukis pada Buku 02 Bab 19.

</details>

</details>

<details>
<summary><strong>Bab 3: Aturan penjumlahan, aturan hasil kali, dan aturan rantai</strong></summary>

**Batas bab:** Aturan hasil bagi sengaja tidak digarap di sini karena tuntas di bab aturan hasil bagi buku ini; aritmetika fungsi sebagai prasyarat sudah tuntas di Buku 01 Bab 13 dan komposisi di Buku 02 Bab 12

**Catatan:** Tiga aturan kerja utama diferensiasi dibangun di sini, yaitu turunan jumlah dan selisih, turunan hasil kali dua fungsi, dan turunan fungsi komposisi lewat aturan rantai beserta syarat fungsi luarnya, dan pembaca dilatih menyebutkan fungsi luar dan fungsi dalam yang dipilihnya sebelum mengalikan kedua turunan itu, dan kasus batasnya adalah komposisi yang fungsi luarnya tidak terturunkan pada titik bayangannya, sehingga aturan rantai gagal walaupun komposisinya terdefinisi.

<details>
<summary><strong>A. Aturan jumlah, selisih, dan kelipatan konstan</strong></summary>

**Catatan:** Pembaca mampu menurunkan jumlah, selisih, dan kelipatan konstan dua fungsi dengan menurunkan tiap sukunya sendiri-sendiri, lalu memeriksa domain tempat aturan itu berlaku. Bahannya turunan jumlah f+g, turunan selisih f−g, turunan kelipatan konstan c f, dan gabungan ketiganya pada polinomial serta fungsi akar yang sudah dikenal turunannya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan jumlah, selisih, dan kelipatan konstan dua fungsi dengan menurunkan tiap sukunya sendiri-sendiri, lalu memeriksa domain tempat aturan itu berlaku.
- **Cakupan:** Turunan jumlah f+g, turunan selisih f−g, turunan kelipatan konstan c f, dan gabungan ketiganya pada polinomial serta fungsi akar yang sudah dikenal turunannya.
- **Kedalaman:** Aturan dinyatakan dan dipakai; pembuktian dari definisi limit cukup disinggung lewat hukum aljabar limit dan tidak diulang penuh di subbab ini.
- **Istilah dan definisi:** Kelipatan konstan adalah fungsi c f yang nilainya c kali nilai f; turunan jumlah adalah jumlah turunan suku-sukunya bila kedua turunan itu ada pada titik yang sama.
- **Notasi:** Turunan jumlah ditulis (f + g)' = f' + g', kelipatan ditulis (c f)' = c f' dengan c konstan, dan turunan tiap suku ditulis sendiri sebelum dijumlahkan.
- **Persamaan atau metode:** Pertama pisahkan fungsi menjadi suku-sukunya, lalu turunkan tiap suku dengan aturan yang sudah dikenal dan jumlahkan hasilnya, misalnya aturan umumnya (f + g)' = f' + g' sehingga (x^3 + 2x)' = 3x^2 + 2 dan (5x^2 − √x)' = 10x − 1/(2√x).
- **Asumsi dan batas:** Kedua fungsi wajib terturunkan pada titik yang dinilai; aturan hasil bagi tidak dibahas di sini karena tuntas di: aturan hasil bagi yang didefinisikan pada Bab 5 buku ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^3 + 2x pada domain semua bilangan real memberi f'(1) = 3 + 2 = 5; contoh kedua: g(x) = 4x^2 − 3 pada titik x = 2 memberi g'(2) = 16, dan kedua aturan berlaku untuk tiap suku secara terpisah.
- **Kesalahan umum:** Pembaca menurunkan hasil jumlah dengan mengalikan turunan kedua suku seperti pada hasil kali; pembaca membuang konstanta pengali saat menurunkan kelipatan konstan sehingga suku itu mengecil
- **Keterkaitan:** Aturan ini menjadi suku-suku pembangun pada aturan hasil kali Subbab B di bab ini, sedangkan hukum limit yang menopangnya ditetapkan pada Buku 03 Bab 11.

</details>

<details>
<summary><strong>B. Aturan hasil kali dua fungsi</strong></summary>

**Catatan:** Pembaca mampu menurunkan hasil kali dua fungsi dengan aturan hasil kali, menyebutkan fungsi pertama dan keduanya secara eksplisit sebelum menghitung, lalu menilai hasilnya pada satu titik. Adapun bahan yang digarapnya aturan (f g)' = f' g + f g', penerapan pada hasil kali polinomial dengan polinomial dan polinomial dengan akar, serta penilaian nilai turunan hasil kali pada titik tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan hasil kali dua fungsi dengan aturan hasil kali, menyebutkan fungsi pertama dan keduanya secara eksplisit sebelum menghitung, lalu menilai hasilnya pada satu titik.
- **Cakupan:** Aturan (f g)' = f' g + f g', penerapan pada hasil kali polinomial dengan polinomial dan polinomial dengan akar, serta penilaian nilai turunan hasil kali pada titik tertentu.
- **Kedalaman:** Aturan dipakai pada dua faktor; hasil kali tiga faktor dikerjakan dengan pengelompokan berurutan dan menjadi latihan strategi pada bab strategi buku ini.
- **Istilah dan definisi:** Aturan hasil kali adalah rumus turunan perkalian dua fungsi yang menyatakan turunannya sama dengan turunan faktor pertama kali faktor kedua ditambah faktor pertama kali turunan faktor kedua.
- **Notasi:** Hasil kali ditulis (f g)' = f' g + f g', faktor pertama ditulis u dan faktor kedua ditulis v sehingga rumusnya terbaca (u v)' = u' v + u v'.
- **Persamaan atau metode:** Pertama tetapkan u = 2x + 1 dan v = x^2 − 3, lalu hitung u' = 2 dan v' = 2x, kemudian susun (u v)' = u' v + u v' = 2(x^2 − 3) + (2x + 1)(2x) = 6x^2 + 2x − 6.
- **Asumsi dan batas:** Kedua faktor wajib terturunkan pada titik yang dinilai; syarat kekontinuan faktor pada aturan rantai tidak dibahas di sini karena tuntas di: Subbab D di bab ini.
- **Contoh penerapan:** Contoh pertama: f(x) = (2x + 1)(x^2 − 3) pada domain semua bilangan real memberi f'(2) = 24 + 4 − 6 = 22; contoh kedua: g(x) = x · √x pada domain x > 0 memberi g'(4) = 1,5 · 2 = 3, dan hasil kali berlaku pada kedua contoh itu.
- **Kesalahan umum:** Pembaca menurunkan hasil kali dengan mengalikan kedua turunan faktor seperti aturan untuk hasil bagi terbalik; pembaca menurunkan faktor kedua tetapi lupa mengali faktor pertama yang belum diturunkan pada suku kedua
- **Keterkaitan:** Bentuk hasil kali ini dibandingkan dengan aturan rantai pada Subbab D di bab ini, sedangkan aritmetika fungsi yang menjadi prasyaratnya sudah dibahas pada Buku 01 Bab 13.

</details>

<details>
<summary><strong>C. Mengapa aturan hasil kali memuat dua suku</strong></summary>

**Catatan:** Pembaca mampu menjelaskan mengapa turunan hasil kali memuat dua suku dengan menelusuri perubahan luas persegi panjang yang kedua sisinya berubah bersama. Yang digarap di sini tafsiran geometris aturan hasil kali lewat luas u kali v, suku perubahan u' v dan u v', dan suku sudut u' v' yang menghilang karena orde kecilnya lebih tinggi.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa turunan hasil kali memuat dua suku dengan menelusuri perubahan luas persegi panjang yang kedua sisinya berubah bersama.
- **Cakupan:** Tafsiran geometris aturan hasil kali lewat luas u kali v, suku perubahan u' v dan u v', dan suku sudut u' v' yang menghilang karena orde kecilnya lebih tinggi.
- **Kedalaman:** Penjelasan berhenti pada tafsiran perubahan luas dan orde suku; pembuktian limit formalnya diringkas satu paragraf dan tidak dijadikan latihan mandiri.
- **Istilah dan definisi:** Perubahan luas adalah selisih luas sesudah dan sebelum kedua sisi bertambah; suku orde lebih tinggi adalah suku yang memuat kuadrat langkah sehingga lenyap lebih cepat saat langkah menuju nol.
- **Notasi:** Pertambahan sisi ditulis Δu dan Δv, perubahan luas ditulis Δ(u v) = u Δv + v Δu + Δu Δv, dan hasil bagi langkahnya ditulis Δ(u v)/Δx sebelum limit diambil.
- **Persamaan atau metode:** Pertama nyatakan perubahan luas sebagai Δ(u v) = u Δv + v Δu + Δu Δv, lalu bagi seluruhnya dengan Δx menjadi Δ(u v)/Δx = u (Δv/Δx) + v (Δu/Δx) + (Δu Δv)/Δx dan ambil limitnya sehingga suku terakhir lenyap, dan diperoleh (u v)' = u v' + v u'.
- **Asumsi dan batas:** Kedua sisi dianggap berubah terturunkan terhadap x; tidak ada materi yang didelegasikan dari subbab penjelas ini.
- **Contoh penerapan:** Contoh pertama: persegi dengan sisi u = v = x pada domain x > 0 memberi turunan luas 2x, sesuai dua suku yang masing-masing bernilai x; contoh kedua: u = x dan v = x^2 memberi turunan x^3 sebesar 3x^2, dan pembagian dua suku itu berlaku pada kedua contoh.
- **Kesalahan umum:** Pembaca membuang suku u Δv atau v Δu karena menganggap hanya satu sisi yang berubah; pembaca mempertahankan suku sudut Δu Δv sesudah limit padahal suku itu lenyap lebih cepat daripada langkahnya
- **Keterkaitan:** Tafsiran ini menjelaskan bentuk aturan pada Subbab B di bab ini, sedangkan gagasan orde suku yang lenyap sejalan dengan pembahasan limit pada Buku 03 Bab 5.

</details>

<details>
<summary><strong>D. Aturan rantai untuk fungsi komposisi</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi komposisi dengan aturan rantai, menyebutkan fungsi luar dan fungsi dalam yang dipilihnya, lalu mengalikan turunan luar pada titik bayangan dengan turunan dalam. Bahannya aturan rantai untuk komposisi dua lapis, syarat fungsi luar terturunkan pada titik bayangan dan fungsi dalam terturunkan pada titik asal, serta penilaian turunan komposisi pada satu titik.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi komposisi dengan aturan rantai, menyebutkan fungsi luar dan fungsi dalam yang dipilihnya, lalu mengalikan turunan luar pada titik bayangan dengan turunan dalam.
- **Cakupan:** Aturan rantai untuk komposisi dua lapis, syarat fungsi luar terturunkan pada titik bayangan dan fungsi dalam terturunkan pada titik asal, serta penilaian turunan komposisi pada satu titik.
- **Kedalaman:** Komposisi yang dikerjakan adalah dua lapis; sarang tiga lapis dilatih khusus pada bab strategi buku ini, bukan sebagai aturan baru.
- **Istilah dan definisi:** Fungsi luar adalah fungsi yang diterapkan terakhir pada komposisi; fungsi dalam adalah fungsi yang nilainya menjadi masukan fungsi luar, dan titik bayangan adalah nilai fungsi dalam pada titik asal.
- **Notasi:** Komposisi ditulis (f ∘ g)(x) = f(g(x)), aturan rantai ditulis (f ∘ g)'(x) = f'(g(x)) · g'(x), dan turunan luar selalu dinilai pada g(x), bukan pada x.
- **Persamaan atau metode:** Pertama tetapkan fungsi dalam g(x) = x^2 + 1 dan fungsi luar f(u) = u^5, lalu hitung f'(u) = 5u^4 dan g'(x) = 2x, kemudian kalikan hasilnya (f ∘ g)'(x) = 5(x^2 + 1)^4 · 2x sehingga pada x = 1 diperoleh 160.
- **Asumsi dan batas:** Fungsi luar wajib terturunkan pada titik bayangan g(x); peran syarat kekontinuan fungsi dalam pada pembuktiannya tidak dibahas di sini karena tuntas di: Buku 03 Bab 13.
- **Contoh penerapan:** Contoh pertama: y = (x^2 + 1)^5 pada domain semua bilangan real memberi turunan 160 pada x = 1; contoh kedua: y = √(3x + 1) pada domain x > 0 memberi turunan 3/(2√(3x+1)) sehingga pada x = 1 bernilai 0,75, dan rantai berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menilai turunan fungsi luar pada x, bukan pada nilai fungsi dalam yang menjadi bayangannya; pembaca lupa mengalikan turunan fungsi dalam sehingga hasil akhirnya kehilangan faktor g'(x)
- **Keterkaitan:** Aturan ini dipakai bersama hasil bagi yang didefinisikan pada Bab 5 buku ini, sedangkan komposisi dan pengulangannya sebagai operasi fungsi sudah dibahas pada Buku 02 Bab 12.

</details>

<details>
<summary><strong>E. Kasus batas: komposisi yang fungsi luarnya tidak terturunkan pada titik bayangannya</strong></summary>

**Catatan:** Pembaca mampu mengenali komposisi yang aturan rantainya gagal karena fungsi luar tidak terturunkan pada titik bayangannya, dan membuktikan kegagalan itu dari definisi sepihak. Adapun bahan yang digarapnya kasus batas komposisi akar dari kuadrat yang sama dengan fungsi nilai mutlak, titik bayangan nol tempat fungsi luar akar tidak terturunkan, dan pemeriksaan dari definisi sebagai pengganti aturan rantai.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali komposisi yang aturan rantainya gagal karena fungsi luar tidak terturunkan pada titik bayangannya, dan membuktikan kegagalan itu dari definisi sepihak.
- **Cakupan:** Kasus batas komposisi akar dari kuadrat yang sama dengan fungsi nilai mutlak, titik bayangan nol tempat fungsi luar akar tidak terturunkan, dan pemeriksaan dari definisi sebagai pengganti aturan rantai.
- **Kedalaman:** Satu keluarga kasus dibedah tuntas; penggolongan umum titik tempat komposisi gagal ditunda ke bab keterdiferensialan buku ini.
- **Istilah dan definisi:** Titik bayangan kritis adalah nilai fungsi dalam yang menjadi titik tidak terturunkan bagi fungsi luar; aturan rantai disebut gagal bila satu syaratnya tidak terpenuhi walaupun komposisinya sendiri terdefinisi.
- **Notasi:** Komposisi contoh ditulis y = √(x^2) dengan fungsi dalam g(x) = x^2 dan fungsi luar f(u) = √u, dan kesetaraannya ditulis √(x^2) = |x| untuk semua x real.
- **Persamaan atau metode:** Pertama periksa syarat fungsi luar pada bayangan g(0) = 0 dan temukan f'(0) tidak ada karena 1/(2√u) tak terdefinisi di u = 0, lalu tulis √(x^2) = |x| dan periksa dari definisi bahwa kemiringan kiri di 0 adalah −1 dan kanan adalah 1.
- **Asumsi dan batas:** Pemeriksaan dilakukan pada titik bayangan yang tunggal itu; tidak ada materi yang didelegasikan dari subbab kasus batas ini.
- **Contoh penerapan:** Contoh pertama: y = √(x^2) pada domain semua bilangan real tidak terturunkan di x = 0 walaupun kedua penyusunnya halus di tempat lain; contoh kedua: y = √((x−1)^2) pada titik x = 1 menunjukkan pola yang sama dan berlaku sebagai pergeseran kasus pertama.
- **Kesalahan umum:** Pembaca tetap menerapkan aturan rantai karena komposisinya tampak sederhana dan menghasilkan kemiringan yang salah di titik itu; pembaca menyalahkan fungsi dalam padahal yang gagal adalah fungsi luar pada titik bayangannya
- **Keterkaitan:** Kasus ini menjadi contoh pembuka telaah syarat keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan bentuk grafik nilai mutlaknya sudah dibahas pada Buku 02 Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 4: Persamaan garis singgung dan garis normal kurva</strong></summary>

**Batas bab:** Persamaan garis dari dua titik dan syarat sejajar tegak lurus sudah tuntas di Buku 01 Bab 8; yang baru di sini hanyalah sumber kemiringannya, yaitu nilai turunan pada titik singgung

**Catatan:** Turunan dipakai sebagai kemiringan untuk menyusun persamaan garis singgung sebuah kurva pada satu titik, dan garis normal diperoleh sebagai garis yang tegak lurus terhadap garis singgung itu, dan pembaca dilatih menentukan titik tempat garis singgung mendatar serta mencari garis singgung yang ditarik dari satu titik di luar kurva, dan kasus batasnya adalah titik yang garis singgungnya tegak atau tidak tunggal, yang persamaannya tidak dapat ditulis dalam bentuk kemiringan biasa.

<details>
<summary><strong>A. Menyusun persamaan garis singgung pada satu titik kurva</strong></summary>

**Catatan:** Pembaca mampu menyusun persamaan garis singgung sebuah kurva pada satu titik dengan memakai nilai turunan sebagai kemiringan dan titik singgung sebagai titik yang dilalui garis itu. Adapun bahan yang digarapnya rumus garis singgung y − f(a) = f'(a)(x − a), langkah menghitung kemiringan dari aturan turunan yang sudah dikenal, dan penyusunan persamaan untuk kurva pangkat serta kurva akar.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun persamaan garis singgung sebuah kurva pada satu titik dengan memakai nilai turunan sebagai kemiringan dan titik singgung sebagai titik yang dilalui garis itu.
- **Cakupan:** Rumus garis singgung y − f(a) = f'(a)(x − a), langkah menghitung kemiringan dari aturan turunan yang sudah dikenal, dan penyusunan persamaan untuk kurva pangkat serta kurva akar.
- **Kedalaman:** Kurva yang dipakai adalah fungsi eksplisit y = f(x); garis singgung kurva implisit dan kurva parametrik ditunda ke kurva yang didefinisikan pada Bab 9 dan Bab 7 buku ini.
- **Istilah dan definisi:** Titik singgung adalah titik pada kurva tempat garis singgung menyentuh kurva; kemiringan garis singgung adalah nilai turunan fungsi pada absis titik singgung itu.
- **Notasi:** Titik singgung ditulis (a, f(a)), kemiringan ditulis m = f'(a), dan persamaan garis singgung ditulis dalam bentuk titik-kemiringan y − f(a) = m(x − a).
- **Persamaan atau metode:** Pertama hitung m = f'(a) dari aturan turunan, lalu substitusikan ke y − f(a) = m(x − a) dan sederhanakan, misalnya y = x^2 pada a = 1 memberi m = 2 dan garis singgung y = 2x − 1.
- **Asumsi dan batas:** Fungsi wajib terturunkan pada titik singgungnya; penurunan bentuk titik-kemiringan dari persamaan garis tidak dibahas di sini karena tuntas di: Buku 01 Bab 8.
- **Contoh penerapan:** Contoh pertama: y = x^2 pada domain semua bilangan real di titik (1, 1) memberi garis singgung y = 2x − 1; contoh kedua: y = √x pada domain x > 0 di titik (4, 2) memberi kemiringan 0,25 dan garis y = 0,25x + 1, keduanya berlaku pada titik singgungnya.
- **Kesalahan umum:** Pembaca memakai nilai fungsi f(a) sebagai kemiringan padahal kemiringan adalah nilai turunan f'(a); pembaca menyusun garis melalui titik asal karena lupa menggeser bentuk titik-kemiringan ke titik singgung
- **Keterkaitan:** Garis normal yang tegak lurus terhadap garis ini dibangun pada Subbab B di bab ini, sedangkan makna kemiringannya ditetapkan pada Buku 04 Bab 1.

</details>

<details>
<summary><strong>B. Garis normal sebagai garis yang tegak lurus garis singgung</strong></summary>

**Catatan:** Pembaca mampu menyusun persamaan garis normal sebuah kurva pada satu titik dengan mengambil kemiringan negatif kebalikan dari kemiringan garis singgungnya. Yang digarap di sini garis normal sebagai garis yang tegak lurus garis singgung pada titik singgung, hubungan kemiringan m normal = −1/m singgung, dan kasus khusus garis singgung mendatar serta tegak.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun persamaan garis normal sebuah kurva pada satu titik dengan mengambil kemiringan negatif kebalikan dari kemiringan garis singgungnya.
- **Cakupan:** Garis normal sebagai garis yang tegak lurus garis singgung pada titik singgung, hubungan kemiringan m normal = −1/m singgung, dan kasus khusus garis singgung mendatar serta tegak.
- **Kedalaman:** Garis normal disusun untuk kurva eksplisit yang turunannya sudah dapat dihitung; normal kurva implisit ditunda ke bab diferensiasi implisit buku ini mengikuti cara turunannya.
- **Istilah dan definisi:** Garis normal adalah garis yang melalui titik singgung dan tegak lurus terhadap garis singgung kurva pada titik itu; dua garis tegak lurus bila hasil kali kemiringannya −1.
- **Notasi:** Kemiringan garis singgung ditulis m s, kemiringan garis normal ditulis m n = −1/m s, dan persamaan normal ditulis y − f(a) = m n (x − a).
- **Persamaan atau metode:** Pertama hitung m s = f'(a), lalu ambil m n = −1/m s dan susun y − f(a) = m n (x − a), misalnya y = x^2 pada a = 1 memberi m s = 2, m n = −0,5, dan garis normal y = −0,5x + 1,5.
- **Asumsi dan batas:** Rumus negatif kebalikan menuntut kemiringan singgung tidak nol dan tidak tegak; syarat dua garis tegak lurus tidak dibahas di sini karena tuntas di: Buku 01 Bab 8.
- **Contoh penerapan:** Contoh pertama: y = x^2 pada domain semua bilangan real di (1, 1) memberi garis normal y = −0,5x + 1,5; contoh kedua: y = x^3 di (1, 1) memberi m s = 3 dan garis normal y = −(1/3)x + 4/3, keduanya berlaku pada titik singgungnya.
- **Kesalahan umum:** Pembaca membalik tanda tetapi lupa membalik nilai kemiringan sehingga garisnya tidak tegak lurus; pembaca memakai rumus negatif kebalikan pada garis singgung mendatar yang normalnya justru garis tegak
- **Keterkaitan:** Titik tempat garis singgung mendatar dan normalnya tegak diperiksa pada Subbab C di bab ini, sedangkan syarat dua garis tegak lurus yang dipakai di sini ditetapkan pada Buku 01 Bab 8.

</details>

<details>
<summary><strong>C. Garis singgung mendatar dan titik tempat turunan bernilai nol</strong></summary>

**Catatan:** Pembaca mampu menentukan titik pada kurva tempat garis singgung mendatar dengan menyelesaikan persamaan turunan sama dengan nol, lalu menyatakan garis singgung dan garis normal pada titik itu. Bahannya syarat garis singgung mendatar f'(a) = 0, penyelesaian persamaan turunan nol untuk polinomial sederhana, dan garis normal tegak x = a pada titik yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan titik pada kurva tempat garis singgung mendatar dengan menyelesaikan persamaan turunan sama dengan nol, lalu menyatakan garis singgung dan garis normal pada titik itu.
- **Cakupan:** Syarat garis singgung mendatar f'(a) = 0, penyelesaian persamaan turunan nol untuk polinomial sederhana, dan garis normal tegak x = a pada titik yang sama.
- **Kedalaman:** Titik yang dicari hanyalah titik singgung mendatar; penafsirannya sebagai titik ekstrem adalah milik Buku 05 dan tidak dibahas di sini.
- **Istilah dan definisi:** Garis singgung mendatar adalah garis singgung yang kemiringannya nol; titik stasioner adalah titik pada kurva tempat turunan fungsi bernilai nol.
- **Notasi:** Syaratnya ditulis f'(a) = 0, garis singgung mendatarnya ditulis y = f(a), dan garis normal tegaknya ditulis x = a untuk titik singgung (a, f(a)).
- **Persamaan atau metode:** Pertama turunkan fungsi dan selesaikan f'(x) = 0, lalu nilai f pada akar yang diperoleh dan tulis garis singgungnya y = f(a), misalnya y = x^3 − 3x memberi f'(x) = 3x^2 − 3 = 0 sehingga x = 1 atau x = −1.
- **Asumsi dan batas:** Akar persamaan turunan wajib berada pada domain fungsi, dan untuk subbab penentu titik stasioner ini tidak ada materi yang didelegasikan.
- **Contoh penerapan:** Contoh pertama: y = x^3 − 3x pada domain semua bilangan real mempunyai garis singgung mendatar di (1, −2) dan (−1, 2); contoh kedua: y = x^2 − 4x + 3 pada titik (2, −1) memberi garis singgung y = −1, dan keduanya berlaku sebagai titik stasioner kurvanya.
- **Kesalahan umum:** Pembaca menyatakan setiap titik berturunan nol adalah titik ekstrem padahal di sini ia hanya titik singgung mendatar; pembaca berhenti pada nilai x dan lupa menyatakan titik serta persamaan garisnya
- **Keterkaitan:** Penafsiran titik stasioner sebagai calon ekstrem diserahkan kepada Buku 05 Bab 3, sedangkan cara menurunkan fungsinya memakai aturan penjumlahan pada Bab 3 buku ini.

</details>

<details>
<summary><strong>D. Garis singgung yang ditarik dari satu titik di luar kurva</strong></summary>

**Catatan:** Pembaca mampu mencari persamaan semua garis singgung sebuah parabola yang ditarik dari satu titik di luar kurva dengan menetapkan absis titik singgung sebagai peubah yang dicari. Adapun bahan yang digarapnya penetapan titik singgung tak dikenal (a, a^2), syarat garis singgung melalui titik luar yang diberikan, penyelesaian persamaan untuk a, dan kemungkinan diperolehnya dua garis singgung.

**Brief:**
- **Tujuan:** Pembaca mampu mencari persamaan semua garis singgung sebuah parabola yang ditarik dari satu titik di luar kurva dengan menetapkan absis titik singgung sebagai peubah yang dicari.
- **Cakupan:** Penetapan titik singgung tak dikenal (a, a^2), syarat garis singgung melalui titik luar yang diberikan, penyelesaian persamaan untuk a, dan kemungkinan diperolehnya dua garis singgung.
- **Kedalaman:** Kurva yang dikerjakan adalah parabola y = x^2; persoalan garis singgung dari titik luar untuk kurva umum menjadi latihan bab strategi buku ini.
- **Istilah dan definisi:** Titik luar adalah titik yang tidak terletak pada kurva tetapi dilalui garis singgung yang dicari; absis singgung adalah absis titik singgung yang belum diketahui dan menjadi peubah persamaan.
- **Notasi:** Titik singgung ditulis (a, a^2) dengan a tak dikenal, kemiringan garisnya ditulis 2a, dan syarat melalui titik luar (x0, y0) ditulis y0 = 2a x0 − a^2.
- **Persamaan atau metode:** Pertama tulis garis singgung parabola sebagai y = 2a x − a^2, lalu substitusikan titik luar (0, −1) sehingga diperoleh −1 = −a^2 dan a = 1 atau a = −1, kemudian tulis kedua garisnya y = 2x − 1 dan y = −2x − 1.
- **Asumsi dan batas:** Titik luar dianggap tidak berada pada kurva, sehingga untuk persoalan dua garis singgung ini tidak ada materi yang didelegasikan.
- **Contoh penerapan:** Contoh pertama: dari titik (0, −1) di bawah parabola y = x^2 pada domain semua bilangan real diperoleh dua garis singgung y = 2x − 1 dan y = −2x − 1; contoh kedua: dari titik (0, 1) di dalam parabola tidak ada garis singgung real, dan perbedaan kedua keadaan itu berlaku dari posisi titiknya.
- **Kesalahan umum:** Pembaca menurunkan terhadap titik luar seolah titik itu titik singgung pada kurva; pembaca membuang satu akar persamaan a sehingga satu garis singgung hilang dari jawaban
- **Keterkaitan:** Teknik menetapkan absis singgung ini dipakai lagi untuk kurva implisit yang didefinisikan pada Bab 9 buku ini, sedangkan bentuk parabola dan titik-titiknya dilatih pada Buku 01 Bab 9.

</details>

<details>
<summary><strong>E. Kasus batas: titik singgung yang garis singgungnya tidak tunggal</strong></summary>

**Catatan:** Pembaca mampu menangani titik singgung yang garis singgungnya tegak dengan menyatakan persamaannya sebagai garis vertikal, dan mengenali titik yang tidak mempunyai garis singgung tunggal sama sekali. Yang digarap di sini kasus batas garis singgung tegak pada kurva akar pangkat tiga, persamaan garis vertikal x = a sebagai pengganti bentuk kemiringan, dan titik sudut yang menolak satu garis singgung tunggal.

**Brief:**
- **Tujuan:** Pembaca mampu menangani titik singgung yang garis singgungnya tegak dengan menyatakan persamaannya sebagai garis vertikal, dan mengenali titik yang tidak mempunyai garis singgung tunggal sama sekali.
- **Cakupan:** Kasus batas garis singgung tegak pada kurva akar pangkat tiga, persamaan garis vertikal x = a sebagai pengganti bentuk kemiringan, dan titik sudut yang menolak satu garis singgung tunggal.
- **Kedalaman:** Kasus dibatasi pada dua bentuk itu; penggolongan lengkap ketakterturunan dikerjakan pada bab keterdiferensialan buku ini dan tidak didahului di sini.
- **Istilah dan definisi:** Garis singgung tegak adalah garis vertikal yang menjadi posisi limit garis sekan pada titik dengan kemiringan tak hingga; garis singgung tidak tunggal berarti dua kemiringan sepihak yang berbeda menuntut dua garis berbeda.
- **Notasi:** Garis tegaknya ditulis x = a, kemiringan sepihak yang membesar ditulis menuju tak hingga, dan fungsi contoh ditulis y = x^(1/3) serta y = |x − 1|.
- **Persamaan atau metode:** Pertama periksa hasil bagi beda hingga pada titik itu dan temukan kemiringannya membesar tanpa batas sehingga m tidak terdefinisi, lalu nyatakan garis singgungnya sebagai x = a, misalnya y = x^(1/3) pada a = 0 memberi garis x = 0.
- **Asumsi dan batas:** Pemeriksaan kemiringan memakai definisi pada titik itu sendiri, dan khusus untuk kasus garis tegak ini tidak ada materi yang didelegasikan.
- **Contoh penerapan:** Contoh pertama: y = x^(1/3) pada domain semua bilangan real mempunyai garis singgung tegak x = 0 di titik asal; contoh kedua: y = |x − 1| pada titik (1, 0) tidak mempunyai garis singgung tunggal karena kemiringan kirinya −1 dan kanannya 1, dan keduanya berlaku sebagai dua golongan kasus yang berbeda.
- **Kesalahan umum:** Pembaca memaksakan bentuk y = m x + c pada garis tegak yang kemiringannya tidak ada; pembaca menyatakan titik sudut mempunyai garis singgung karena kurvanya kontinu di titik itu
- **Keterkaitan:** Kedua golongan kasus ini digolongkan secara resmi dalam telaah yang didefinisikan pada Bab 12 buku ini, sedangkan garis singgung tegak dari kurva parametrik ditangani pada Buku 04 Bab 7.

</details>

</details>

<details>
<summary><strong>Bab 5: Aturan hasil bagi dan turunan fungsi rasional</strong></summary>

**Batas bab:** Faktor sekutu dan titik lubang terhapuskan sebagai perilaku grafik sudah tuntas di Buku 01 Bab 21; di sini yang digarap adalah akibatnya pada nilai turunan, bukan pada gambar kurvanya

**Catatan:** Aturan hasil bagi dua fungsi dibangun sebagai pasangan aturan hasil kali, lalu dijalankan pada fungsi rasional dengan perhatian khusus pada penyederhanaan dan pada titik yang hilang dari domainnya, dan pembaca dilatih membandingkan hasil menurunkan secara langsung dengan menyederhanakan lebih dulu, yang sama pada domain asal tetapi berbeda keberlakuannya, dan kasus batasnya adalah titik lubang terhapuskan, tempat fungsi asal tidak terdefinisi sehingga turunannya tidak ada.

<details>
<summary><strong>A. Aturan hasil bagi dua fungsi</strong></summary>

**Catatan:** Pembaca mampu menurunkan hasil bagi dua fungsi dengan aturan hasil bagi, menyebutkan pembilang dan penyebutnya secara eksplisit, lalu menilai hasilnya pada titik yang penyebutnya tidak nol. Yang digarap di sini aturan hasil bagi (u/v)' = (u'v − u v') / v^2, urutan pengurangan pada pembilang hasil, dan syarat penyebut tidak nol pada titik yang dinilai.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan hasil bagi dua fungsi dengan aturan hasil bagi, menyebutkan pembilang dan penyebutnya secara eksplisit, lalu menilai hasilnya pada titik yang penyebutnya tidak nol.
- **Cakupan:** Aturan hasil bagi (u/v)' = (u'v − u v') / v^2, urutan pengurangan pada pembilang hasil, dan syarat penyebut tidak nol pada titik yang dinilai.
- **Kedalaman:** Aturan dibangun dari aturan hasil kali dan turunan 1/x yang sudah dikenal; pembuktian lengkapnya cukup ditelusuri garis besarnya dan tidak menjadi latihan tersendiri.
- **Istilah dan definisi:** Aturan hasil bagi adalah rumus turunan pembagian dua fungsi yang menyatakan turunannya adalah turunan pembilang kali penyebut dikurangi pembilang kali turunan penyebut, seluruhnya dibagi kuadrat penyebut.
- **Notasi:** Pembilang ditulis u dan penyebut ditulis v sehingga rumusnya terbaca (u/v)' = (u' v − u v') / v^2, dan penyebut hasil selalu ditulis v^2 tanpa pernah diturunkan terpisah.
- **Persamaan atau metode:** Pertama tetapkan u = x^2 + 1 dan v = x − 2, lalu hitung u' = 2x dan v' = 1, kemudian susun (u/v)' = (u' v − u v') / v^2 = (2x(x − 2) − (x^2 + 1)) / (x − 2)^2 sehingga pada x = 3 diperoleh −4.
- **Asumsi dan batas:** Penyebut wajib tidak nol pada titik yang dinilai; tidak ada materi yang didelegasikan dari subbab pembangun aturan ini.
- **Contoh penerapan:** Contoh pertama: f(x) = (x^2 + 1)/(x − 2) pada domain x ≠ 2 memberi f'(3) = −4; contoh kedua: g(x) = 3x/(x^2 + 1) pada domain semua bilangan real memberi g'(0) = 3, dan aturan hasil bagi berlaku pada kedua titik itu.
- **Kesalahan umum:** Pembaca menukar urutan pengurangan pada pembilang sehingga tanda seluruh turunan terbalik; pembaca menguadratkan penyebut sesudah menurunkannya, bukan menguadratkan penyebut asal
- **Keterkaitan:** Aturan ini dijalankan pada fungsi rasional langkah demi langkah pada Subbab B di bab ini, sedangkan turunan 1/x yang menjadi bahan bangunannya dihitung dari definisi pada Buku 04 Bab 2.

</details>

<details>
<summary><strong>B. Menurunkan fungsi rasional langkah demi langkah</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi rasional langkah demi langkah dengan menuliskan pembilang dan penyebutnya, menurunkan keduanya, menyusun aturan hasil bagi, lalu menyederhanakan hasil akhirnya. Bahannya fungsi rasional sebagai hasil bagi dua polinomial, langkah kerja aturan hasil bagi pada derajat dua dan tiga, dan penyederhanaan hasil turunan dengan memfaktorkan pembilangnya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi rasional langkah demi langkah dengan menuliskan pembilang dan penyebutnya, menurunkan keduanya, menyusun aturan hasil bagi, lalu menyederhanakan hasil akhirnya.
- **Cakupan:** Fungsi rasional sebagai hasil bagi dua polinomial, langkah kerja aturan hasil bagi pada derajat dua dan tiga, dan penyederhanaan hasil turunan dengan memfaktorkan pembilangnya.
- **Kedalaman:** Fungsi rasional yang dikerjakan berderajat paling tinggi tiga; fungsi rasional yang pembilang atau penyebutnya komposisi ditunda ke Subbab D di bab ini.
- **Istilah dan definisi:** Fungsi rasional adalah fungsi yang dinyatakan sebagai hasil bagi dua polinomial; menyederhanakan hasil turunan berarti memfaktorkan pembilang hasil dan mencoret faktor yang sama dengan penyebut bila ada.
- **Notasi:** Fungsi ditulis f(x) = p(x) / q(x) dengan p pembilang dan q penyebut, turunannya ditulis f'(x) = (p' q − p q') / q^2, dan domain selalu disertai syarat q(x) ≠ 0.
- **Persamaan atau metode:** Pertama tetapkan p = x^2 + 1 dan q = x − 2, lalu hitung p' = 2x dan q' = 1, kemudian susun f' = (p' q − p q') / q^2 dan faktorkan pembilang hasilnya, misalnya pada x = 3 diperoleh f'(3) = −4 sesuai aturan umum itu.
- **Asumsi dan batas:** Seluruh langkah hanya berlaku pada domain tempat penyebut asal tidak nol; pemfaktoran polinomial yang dipakai tidak dibahas di sini karena tuntas di: Buku 01 Bab 5–6.
- **Contoh penerapan:** Contoh pertama: f(x) = (x^2 + 1)/(x − 2) pada domain x ≠ 2 mempunyai turunan (x^2 − 4x − 1)/(x − 2)^2; contoh kedua: g(x) = (x − 1)/(x + 3) pada domain x ≠ −3 memberi g'(0) = 4/9, dan langkah kerja yang sama berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menurunkan pembilang dan penyebut secara terpisah lalu membaginya seperti turunan hasil bagi yang keliru; pembaca mencoret faktor penyebut yang belum tentu sama dengan faktor pembilang hasil
- **Keterkaitan:** Penyederhanaan sebelum menurunkan dibandingkan akibatnya pada Subbab C di bab ini, sedangkan pengertian fungsi rasional dan faktor sekutunya sudah dibahas pada Buku 01 Bab 21.

</details>

<details>
<summary><strong>C. Menyederhanakan fungsi rasional sebelum dan sesudah diturunkan</strong></summary>

**Catatan:** Pembaca mampu membandingkan hasil menurunkan fungsi rasional secara langsung dengan menyederhanakannya lebih dulu, dan menjelaskan mengapa kedua jalan itu sama pada domain asal tetapi berbeda di titik lubang. Adapun bahan yang digarapnya fungsi rasional yang dapat disederhanakan karena faktor sekutu, kesamaan turunan kedua jalan pada domain asal, dan perbedaan keberlakuan jawaban di titik yang mencoret faktor itu.

**Brief:**
- **Tujuan:** Pembaca mampu membandingkan hasil menurunkan fungsi rasional secara langsung dengan menyederhanakannya lebih dulu, dan menjelaskan mengapa kedua jalan itu sama pada domain asal tetapi berbeda di titik lubang.
- **Cakupan:** Fungsi rasional yang dapat disederhanakan karena faktor sekutu, kesamaan turunan kedua jalan pada domain asal, dan perbedaan keberlakuan jawaban di titik yang mencoret faktor itu.
- **Kedalaman:** Perbandingan dilakukan pada satu keluarga contoh faktor sekutu; penggolongan titik lubang sebagai perilaku grafik sudah dibahas buku lain dan tidak diulang di sini.
- **Istilah dan definisi:** Faktor sekutu adalah faktor yang sama pada pembilang dan penyebut yang dapat dicoret dengan syarat nilainya tidak nol; bentuk sederhana adalah fungsi hasil pencoretan yang domainnya dapat lebih luas.
- **Notasi:** Fungsi asal ditulis f(x) = (x^2 − 4)/(x − 2) dengan syarat x ≠ 2, bentuk sederhananya ditulis x + 2, dan turunan keduanya dibandingkan pada titik x = 3.
- **Persamaan atau metode:** Pertama turunkan bentuk asal dengan aturan hasil bagi dan diperoleh f'(3) = (2·3·1 − 5) / 1 = 1, lalu turunkan bentuk sederhana x + 2 dan diperoleh turunan = 1 juga, kemudian simpulkan keduanya sama pada domain asal.
- **Asumsi dan batas:** Pencoretan faktor hanya sah bila faktor itu tidak nol; perilaku grafik di sekitar lubang tidak dibahas di sini karena tuntas di: Buku 01 Bab 21.
- **Contoh penerapan:** Contoh pertama: f(x) = (x^2 − 4)/(x − 2) pada domain x ≠ 2 berurunan 1 pada x = 3 lewat kedua jalan; contoh kedua: bentuk sederhananya x + 2 tampak berurunan 1 juga pada x = 2, tetapi titik itu tidak termasuk domain asal dan kesimpulan itu tidak berlaku untuk fungsi asal.
- **Kesalahan umum:** Pembaca mencoret faktor lalu memakai domain bentuk sederhana untuk menyimpulkan turunan di titik lubang; pembaca menganggap perbedaan hasil kedua jalan sebagai kesalahan hitung padahal sumbernya adalah domain
- **Keterkaitan:** Titik lubang itu sendiri dibedah sebagai kasus batas pada Subbab E di bab ini, sedangkan cara mencoret faktor sekutu dilatih pada Buku 01 Bab 7.

</details>

<details>
<summary><strong>D. Hasil bagi yang pembilang atau penyebutnya berupa komposisi</strong></summary>

**Catatan:** Pembaca mampu menurunkan hasil bagi yang pembilang atau penyebutnya berupa fungsi komposisi dengan menggabungkan aturan hasil bagi dan aturan rantai dalam satu urutan kerja yang dinyatakan eksplisit. Yang digarap di sini hasil bagi berkomposisi, urutan kerja menurunkan bagian komposisi lebih dulu sebagai bahan aturan hasil bagi, dan penilaian hasil pada titik tempat semua syarat terpenuhi bersama.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan hasil bagi yang pembilang atau penyebutnya berupa fungsi komposisi dengan menggabungkan aturan hasil bagi dan aturan rantai dalam satu urutan kerja yang dinyatakan eksplisit.
- **Cakupan:** Hasil bagi berkomposisi, urutan kerja menurunkan bagian komposisi lebih dulu sebagai bahan aturan hasil bagi, dan penilaian hasil pada titik tempat semua syarat terpenuhi bersama.
- **Kedalaman:** Komposisi yang muncul hanya satu lapis pada pembilang atau penyebut; sarang yang lebih dalam menjadi pekerjaan strategi yang didefinisikan pada Bab 16 buku ini.
- **Istilah dan definisi:** Hasil bagi berkomposisi adalah hasil bagi yang pembilang atau penyebutnya sendiri merupakan fungsi komposisi; bahan turunan adalah turunan bagian komposisi yang dihitung lebih dulu sebelum aturan hasil bagi disusun.
- **Notasi:** Fungsi contoh ditulis f(x) = √(x^2 + 1) / x, turunan pembilangnya ditulis x / √(x^2 + 1) berkat aturan rantai, dan turunan keseluruhan disusun dalam bentuk (u/v)' = (u' v − u v') / v^2.
- **Persamaan atau metode:** Pertama turunkan pembilang komposisi u = √(x^2 + 1) menjadi u' = x / √(x^2 + 1), lalu susun (u/v)' = (u' v − u v') / v^2 dengan v = x dan v' = 1, kemudian sederhanakan hasilnya menjadi 1 / (x √(x^2 + 1)) − √(x^2 + 1) / x^2 sesuai bentuk yang dipilih.
- **Asumsi dan batas:** Penyebut dan isi akar wajib memenuhi syaratnya bersama-sama; tidak ada materi yang didelegasikan dari subbab gabungan ini.
- **Contoh penerapan:** Contoh pertama: f(x) = √(x^2 + 1)/x pada domain x > 0 mempunyai turunan yang pada x = 1 bernilai sekitar −0,7071 dari penggabungan dua aturan; contoh kedua: g(x) = x / √(x^2 + 1) pada domain yang sama memberi g'(1) sekitar 0,3536, dan urutan kerja yang sama berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menerapkan aturan hasil bagi dengan pembilang komposisi yang belum diturunkan oleh aturan rantai; pembaca menurunkan komposisi penyebut tetapi lupa penyebut hasil tetap kuadrat bentuk asal
- **Keterkaitan:** Penggabungan dua aturan ini dilatih sebagai strategi umum yang didefinisikan pada Bab 16 buku ini, sedangkan aturan rantai yang menjadi bahannya dibangun pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>E. Kasus batas: titik lubang terhapuskan pada grafik fungsi rasional</strong></summary>

**Catatan:** Pembaca mampu menyimpulkan bahwa fungsi rasional tidak mempunyai turunan pada titik lubang terhapuskan walaupun bentuk sederhananya halus, karena fungsi asal sendiri tidak terdefinisi di titik itu. Bahannya kasus batas titik lubang terhapuskan pada fungsi rasional bersaktor sekutu, syarat turunan menuntut fungsi terdefinisi pada titiknya, dan kekeliruan menyimpulkan dari bentuk sederhana.

**Brief:**
- **Tujuan:** Pembaca mampu menyimpulkan bahwa fungsi rasional tidak mempunyai turunan pada titik lubang terhapuskan walaupun bentuk sederhananya halus, karena fungsi asal sendiri tidak terdefinisi di titik itu.
- **Cakupan:** Kasus batas titik lubang terhapuskan pada fungsi rasional bersaktor sekutu, syarat turunan menuntut fungsi terdefinisi pada titiknya, dan kekeliruan menyimpulkan dari bentuk sederhana.
- **Kedalaman:** Kasus dibatasi pada lubang dari faktor sekutu linear; penggolongan diskontinuitas titik itu sudah dibahas Buku 03 dan tidak digolongkan ulang di sini.
- **Istilah dan definisi:** Titik lubang terhapuskan adalah titik yang hilang dari domain karena faktor sekutunya bernilai nol di sana, walaupun limit fungsi pada titik itu ada dan hingga.
- **Notasi:** Fungsi contoh ditulis f(x) = (x^2 − 4)/(x − 2) dengan x ≠ 2, limitnya pada x menuju 2 ditulis 4, dan ketiadaan turunan ditulis f'(2) tidak ada.
- **Persamaan atau metode:** Pertama periksa keberadaan fungsi pada titiknya dan temukan f(2) tidak terdefinisi karena penyebut = 0, lalu simpulkan turunan = limit hasil bagi beda hingga tidak dapat disusun pada titik itu, kemudian nyatakan f'(2) tidak ada walaupun bentuk sederhananya x + 2.
- **Asumsi dan batas:** Kesimpulan memakai syarat turunan yang menuntut titik itu termasuk domain; penggolongan lubang sebagai diskontinuitas terhapuskan tidak dibahas di sini karena tuntas di: Buku 03 Bab 9.
- **Contoh penerapan:** Contoh pertama: f(x) = (x^2 − 4)/(x − 2) pada domain x ≠ 2 tidak mempunyai turunan di x = 2; contoh kedua: f(x) = (x^2 − 9)/(x − 3) pada domain x ≠ 3 menunjukkan keadaan yang sama di x = 3, dan syarat domain ini berlaku untuk semua fungsi rasional bersaktor sekutu.
- **Kesalahan umum:** Pembaca menurunkan bentuk sederhana lalu melaporkan turunannya sebagai turunan fungsi asal pada titik lubang; pembaca menyimpulkan turunan tidak ada karena limit fungsi tidak ada, padahal limitnya ada dan yang hilang adalah nilai fungsinya
- **Keterkaitan:** Syarat keberadaan turunan ini menjadi satu butir pemeriksaan yang didefinisikan pada Bab 12 buku ini, sedangkan klasifikasi lubangnya sebagai diskontinuitas ditetapkan pada Buku 03 Bab 9.

</details>

</details>

<details>
<summary><strong>Bab 6: Turunan fungsi trigonometri, eksponensial, dan logaritma</strong></summary>

**Batas bab:** Identitas trigonometri yang dipakai sudah tuntas di Buku 01 Bab 15 sampai Bab 16 dan limit dasar sinus sudah tuntas di Buku 03 Bab 7; keduanya dipakai, tidak diturunkan ulang di sini

**Catatan:** Keluarga fungsi transenden diturunkan di sini, yaitu sinus dan kosinus dengan kewajiban memakai radian, fungsi eksponensial basis e dan basis a, serta logaritma alami dan logaritma berbasis a, dan pembaca dilatih menurunkan fungsi trigonometri lainnya lewat aturan hasil bagi dan menjelaskan faktor pengali yang muncul bila sudut diukur dalam derajat, dan kasus batasnya adalah fungsi trigonometri yang memuat nilai mutlak pada titik nol sinusnya.

<details>
<summary><strong>A. Turunan sinus dan cosinus serta kewajiban memakai radian</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi sinus dan cosinus, serta menjelaskan mengapa rumus itu hanya benar bila sudut diukur dalam radian, bukan dalam derajat. Bahannya turunan sin x adalah cos x dan turunan cos x adalah −sin x, peran limit sin h / h = 1 yang hanya berlaku dalam radian, dan faktor pengali pi/180 yang muncul pada pengukuran derajat.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi sinus dan cosinus, serta menjelaskan mengapa rumus itu hanya benar bila sudut diukur dalam radian, bukan dalam derajat.
- **Cakupan:** Turunan sin x adalah cos x dan turunan cos x adalah −sin x, peran limit sin h / h = 1 yang hanya berlaku dalam radian, dan faktor pengali pi/180 yang muncul pada pengukuran derajat.
- **Kedalaman:** Pembuktian memakai identitas jumlah sudut dan limit dasar yang sudah ditetapkan buku lain; penurunan limit dasar itu sendiri tidak diulang di sini.
- **Istilah dan definisi:** Radian adalah ukuran sudut berdasarkan panjang busur lingkaran satuan; kewajiban radian berarti seluruh rumus turunan trigonometri di buku ini menganggap masukan fungsi adalah bilangan radian.
- **Notasi:** Turunan sinus ditulis d/dx sin x = cos x, turunan cosinus ditulis d/dx cos x = −sin x, dan sudut dalam derajat ditandai dengan lambang derajat supaya tidak tertukar dengan radian.
- **Persamaan atau metode:** Pertama uraikan sin(x + h) dengan identitas jumlah sudut menjadi sin x cos h + cos x sin h, lalu susun hasil bagi beda hingga dan pakai limit sin h / h = 1 serta limit (cos h − 1)/h = 0, sehingga diperoleh turunan sin x = cos x.
- **Asumsi dan batas:** Masukan wajib dalam radian; identitas jumlah sudut tidak dibahas di sini karena tuntas di: Buku 01 Bab 16 serta limit dasar sinus pada Buku 03 Bab 7.
- **Contoh penerapan:** Contoh pertama: f(x) = sin x pada domain semua bilangan real memberi f'(0) = cos 0 = 1; contoh kedua: g(x) = cos x pada titik x = 0 memberi g'(0) = 0, dan kedua rumus ini berlaku hanya selama masukan dibaca sebagai radian.
- **Kesalahan umum:** Pembaca memakai rumus turunan sinus untuk sudut berderajat sehingga jawabannya meleset sebesar faktor pi/180; pembaca menulis turunan cosinus sebagai sin x tanpa tanda negatif di depannya
- **Keterkaitan:** Fungsi trigonometri lainnya diturunkan dari dua rumus ini pada Subbab B di bab ini, sedangkan ukuran radian yang menjadi syaratnya ditetapkan pada Buku 01 Bab 15.

</details>

<details>
<summary><strong>B. Turunan tangen dan fungsi trigonometri lainnya</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi tangen dan fungsi trigonometri lainnya dengan menyatakan mereka sebagai hasil bagi sinus dan cosinus lalu memakai aturan hasil bagi. Adapun bahan yang digarapnya turunan tangen sebagai 1/cos^2 x, turunan kotangen dan sekan dalam bentuk yang setara, dan domain titik tempat cosinus bernilai nol yang mengeluarkan titik dari daerah berlaku.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi tangen dan fungsi trigonometri lainnya dengan menyatakan mereka sebagai hasil bagi sinus dan cosinus lalu memakai aturan hasil bagi.
- **Cakupan:** Turunan tangen sebagai 1/cos^2 x, turunan kotangen dan sekan dalam bentuk yang setara, dan domain titik tempat cosinus bernilai nol yang mengeluarkan titik dari daerah berlaku.
- **Kedalaman:** Tangen dikerjakan penuh; fungsi trigonometri sisanya dinyatakan rumusnya dan dipakai tanpa pembuktian ulang satu per satu.
- **Istilah dan definisi:** Tangen adalah hasil bagi sinus oleh cosinus; sekan adalah kebalikan cosinus, dan keduanya tidak terdefinisi pada titik tempat cosinus bernilai nol.
- **Notasi:** Turunan tangen ditulis d/dx tan x = 1 / cos^2 x = sec^2 x, domainnya ditulis x ≠ pi/2 + k pi untuk bilangan bulat k, dan turunan kotangen ditulis −1 / sin^2 x.
- **Persamaan atau metode:** Pertama tulis tan x = sin x / cos x, lalu terapkan aturan hasil bagi (u/v)' = (u' v − u v') / v^2 dengan u = sin x dan v = cos x, kemudian sederhanakan pembilangnya (cos^2 x + sin^2 x) / cos^2 x = 1 / cos^2 x memakai identitas jumlah kuadrat.
- **Asumsi dan batas:** Titik tempat cosinus nol dikeluarkan dari domain; identitas jumlah kuadrat sinus dan cosinus tidak dibahas di sini karena tuntas di: Buku 01 Bab 15.
- **Contoh penerapan:** Contoh pertama: f(x) = tan x pada domain x ≠ pi/2 memberi f'(0) = 1 / cos^2 0 = 1; contoh kedua: f(x) = tan x pada titik x = pi/4 memberi f'(pi/4) = 2 karena cos^2 (pi/4) = 0,5, dan kedua nilai berlaku pada domain tangen itu.
- **Kesalahan umum:** Pembaca menurunkan tangen menjadi satu per cos x karena lupa menguadratkan penyebut hasil bagi; pembaca menilai turunan tangen pada pi/2 yang berada di luar domain fungsinya
- **Keterkaitan:** Keluarga eksponensial yang diturunkan berikutnya memakai pola yang berbeda pada Subbab C di bab ini, sedangkan aturan hasil bagi yang dipakai di sini dibangun pada Buku 04 Bab 5.

</details>

<details>
<summary><strong>C. Turunan fungsi eksponensial basis e dan basis a</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi eksponensial basis e dan basis a, serta menjelaskan keistimewaan basis e yang turunannya sama dengan fungsi itu sendiri tanpa faktor tambahan. Yang digarap di sini turunan e^x adalah e^x, turunan a^x adalah a^x ln a untuk basis a positif, dan peran bilangan e sebagai basis yang faktor logaritma alaminya bernilai satu.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi eksponensial basis e dan basis a, serta menjelaskan keistimewaan basis e yang turunannya sama dengan fungsi itu sendiri tanpa faktor tambahan.
- **Cakupan:** Turunan e^x adalah e^x, turunan a^x adalah a^x ln a untuk basis a positif, dan peran bilangan e sebagai basis yang faktor logaritma alaminya bernilai satu.
- **Kedalaman:** Keistimewaan e dinyatakan dari definisinya sebagai basis berfaktor satu; pembuktian keberadaan bilangan itu tidak dikerjakan di sini.
- **Istilah dan definisi:** Fungsi eksponensial adalah fungsi yang peubahnya menjadi pangkat dari basis positif tetap; logaritma alami ln a adalah logaritma basis e dari basis a itu.
- **Notasi:** Turunan basis e ditulis d/dx e^x = e^x, turunan basis a ditulis d/dx a^x = a^x ln a, dan faktor tambahannya selalu ditulis ln a supaya terlihat hilang pada a = e.
- **Persamaan atau metode:** Pertama tulis a^x sebagai e^(x ln a) memakai sifat logaritma, lalu turunkan dengan aturan rantai sehingga diperoleh turunan = e^(x ln a) · ln a, kemudian kembalikan bentuknya menjadi turunan = a^x ln a dan periksa bahwa faktor ln e = 1 membuat hasil untuk a = e tepat e^x.
- **Asumsi dan batas:** Basis wajib positif dan tidak sama dengan satu untuk pembacaan logaritma; sifat eksponensial sebagai fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 17.
- **Contoh penerapan:** Contoh pertama: f(x) = e^x pada domain semua bilangan real memberi f'(0) = e^0 = 1; contoh kedua: g(x) = 2^x pada titik x = 0 memberi g'(0) = ln 2 ≈ 0,6931, dan faktor ln a itu berlaku untuk setiap basis selain e.
- **Kesalahan umum:** Pembaca menurunkan a^x dengan aturan pangkat menjadi x a^(x−1) seolah pangkatnya konstan; pembaca membuang faktor ln a sehingga turunan 2^x ditulis sama dengan 2^x
- **Keterkaitan:** Invers keluarga ini, yaitu logaritma, diturunkan pada Subbab D di bab ini, sedangkan aturan rantai yang dipakai untuk basis a dibangun pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>D. Turunan logaritma alami dan logaritma berbasis a</strong></summary>

**Catatan:** Pembaca mampu menurunkan logaritma alami dan logaritma berbasis a, serta mengubah logaritma berbasis a menjadi logaritma alami sebelum menurunkannya. Bahannya turunan ln x adalah 1/x pada domain x > 0, turunan logaritma basis a adalah 1/(x ln a), dan pemakaian aturan rantai untuk logaritma dari fungsi dalam.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan logaritma alami dan logaritma berbasis a, serta mengubah logaritma berbasis a menjadi logaritma alami sebelum menurunkannya.
- **Cakupan:** Turunan ln x adalah 1/x pada domain x > 0, turunan logaritma basis a adalah 1/(x ln a), dan pemakaian aturan rantai untuk logaritma dari fungsi dalam.
- **Kedalaman:** Logaritma alami diturunkan lewat hubungan invers; teknik logaritma sebagai alat menurunkan fungsi rumit dibahas khusus dalam teknik yang didefinisikan pada Bab 11 buku ini.
- **Istilah dan definisi:** Logaritma alami ln x adalah logaritma basis e; logaritma berbasis a adalah invers fungsi eksponensial basis a dan hanya terdefinisi untuk masukan positif.
- **Notasi:** Turunan logaritma alami ditulis d/dx ln x = 1/x untuk x > 0, turunan basis a ditulis d/dx log_a x = 1 / (x ln a), dan pengubah basisnya ditulis log_a x = ln x / ln a.
- **Persamaan atau metode:** Pertama ubah log_a x menjadi ln x / ln a bila basisnya bukan e, lalu turunkan dengan kelipatan konstan dan diperoleh 1 / (x ln a), kemudian periksa kasus basis 2 pada x = 2 memberikan nilai = 1 / (2 ln 2) ≈ 0,7213 dan kasus basis e memberikan nilai = 1/x.
- **Asumsi dan batas:** Masukan logaritma wajib positif; tidak ada materi yang didelegasikan dari subbab penutup keluarga transenden ini.
- **Contoh penerapan:** Contoh pertama: f(x) = ln x pada domain x > 0 memberi f'(e) = 1/e; contoh kedua: g(x) = ln(x^2 + 1) pada domain semua bilangan real memberi g'(1) = 2/2 = 1 lewat aturan rantai, dan syarat masukan positif itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menurunkan ln x menjadi satu tanpa membagi oleh x yang menjadi masukannya; pembaca memakai rumus logaritma untuk masukan negatif yang berada di luar domain logaritma
- **Keterkaitan:** Logaritma dipakai sebagai alat menurunkan fungsi berpangkat peubah yang didefinisikan pada Bab 11 buku ini, sedangkan fungsi invers yang menjadi dasar rumus ini dibahas tuntas pada Buku 04 Bab 10.

</details>

<details>
<summary><strong>E. Kasus batas: turunan fungsi trigonometri yang memuat nilai mutlak</strong></summary>

**Catatan:** Pembaca mampu menganalisis turunan fungsi trigonometri yang memuat nilai mutlak pada titik nol sinusnya, dengan membuka tanda nilai mutlak berdasarkan daerah di kiri dan kanan titik itu. Adapun bahan yang digarapnya kasus batas turunan nilai mutlak dari sinus pada titik pi, pembukaan tanda berdasarkan tanda sinus pada tiap daerah, dan kemiringan sepihak yang berbeda sebagai bukti turunan tidak ada.

**Brief:**
- **Tujuan:** Pembaca mampu menganalisis turunan fungsi trigonometri yang memuat nilai mutlak pada titik nol sinusnya, dengan membuka tanda nilai mutlak berdasarkan daerah di kiri dan kanan titik itu.
- **Cakupan:** Kasus batas turunan nilai mutlak dari sinus pada titik pi, pembukaan tanda berdasarkan tanda sinus pada tiap daerah, dan kemiringan sepihak yang berbeda sebagai bukti turunan tidak ada.
- **Kedalaman:** Satu titik nol sinus dibedah; kaidah umum menurunkan fungsi nilai mutlak dikerjakan pada bab fungsi sepotong dan nilai mutlak buku ini sebagai teknik tersendiri.
- **Istilah dan definisi:** Pembukaan tanda adalah penulisan ulang fungsi nilai mutlak menjadi fungsi bertanda positif pada satu daerah dan negatif pada daerah lainnya, dengan titik peralihan pada nol fungsi dalamnya.
- **Notasi:** Fungsi contoh ditulis f(x) = |sin x| dengan titik peralihan x = pi, turunannya ditulis cos x untuk x < pi dekat pi dan −cos x untuk x > pi dekat pi.
- **Persamaan atau metode:** Pertama buka tanda berdasarkan daerah sehingga f(x) = sin x di kiri pi dan f(x) = −sin x di kanan pi, lalu turunkan tiap bentuk dan nilai pada titiknya, kemudian bandingkan kemiringan kiri = cos pi = −1 dengan kemiringan kanan = −cos pi = 1 dan simpulkan tidak sama.
- **Asumsi dan batas:** Sudut tetap dalam radian dan titik yang diperiksa adalah nol sinus, sehingga untuk kasus nilai mutlak sinus ini tidak ada materi yang didelegasikan.
- **Contoh penerapan:** Contoh pertama: f(x) = |sin x| pada domain semua bilangan real tidak terturunkan di x = pi karena kemiringan kirinya −1 dan kanannya 1; contoh kedua: pada x = 0 pola yang sama muncul dengan urutan tanda terbalik, dan pembukaan tanda itu berlaku pada setiap nol sinus.
- **Kesalahan umum:** Pembaca menurunkan nilai mutlak sinus menjadi nilai mutlak cosinus tanpa membuka tandanya lebih dulu; pembaca menyatakan fungsi tidak kontinu pada titik nol sinus padahal yang gagal hanyalah turunannya
- **Keterkaitan:** Teknik membuka tanda ini digeneralisasikan dalam kaidah yang didefinisikan pada Bab 14 buku ini, sedangkan grafik nilai mutlak sinus sebagai gambar sudah dibahas pada Buku 02 Bab 14.

</details>

</details>

<details>
<summary><strong>Bab 7: Turunan kurva parametrik dan laju berkaitan</strong></summary>

**Batas bab:** Kurva parametrik sebagai cara menyajikan gerak sudah tuntas di Buku 01 Bab 22 dan optimasi satu peubah adalah milik Buku 05 Bab 3; di sini yang digarap adalah laju dan kemiringannya saja

**Catatan:** Dua pemakaian turunan sebagai laju dibangun di sini, yaitu kemiringan kurva yang dinyatakan secara parametrik sebagai hasil bagi dua laju, dan hubungan laju dua besaran yang berubah bersama terhadap waktu, dan pembaca dilatih menyusun persamaan pengikat sebuah model geometri, menurunkannya terhadap waktu, lalu menyelesaikan laju yang ditanyakan, dan kasus batasnya adalah titik parametrik tempat laju mendatarnya nol, sehingga garis singgungnya tegak.

<details>
<summary><strong>A. Turunan pertama kurva parametrik sebagai hasil bagi dua laju</strong></summary>

**Catatan:** Pembaca mampu menghitung kemiringan kurva parametrik sebagai hasil bagi dy/dt oleh dx/dt, serta menyatakan syarat laju mendatar penyebutnya tidak nol pada nilai parameter yang dinilai. Adapun bahan yang digarapnya kurva parametrik x = x(t) dan y = y(t), rumus dy/dx = (dy/dt) / (dx/dt), dan penafsiran kemiringan sebagai laju tegak per laju mendatar pada saat yang sama.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung kemiringan kurva parametrik sebagai hasil bagi dy/dt oleh dx/dt, serta menyatakan syarat laju mendatar penyebutnya tidak nol pada nilai parameter yang dinilai.
- **Cakupan:** Kurva parametrik x = x(t) dan y = y(t), rumus dy/dx = (dy/dt) / (dx/dt), dan penafsiran kemiringan sebagai laju tegak per laju mendatar pada saat yang sama.
- **Kedalaman:** Turunan pertama dikerjakan tuntas; turunan kedua parametrik hanya dinyatakan rumusnya dan tidak dilatih di subbab pembuka ini.
- **Istilah dan definisi:** Kurva parametrik adalah kurva yang absis dan ordinatnya sama-sama dinyatakan sebagai fungsi parameter ketiga; laju mendatar adalah turunan posisi x terhadap parameter itu.
- **Notasi:** Posisi ditulis x = x(t) dan y = y(t), lajunya ditulis dx/dt dan dy/dt, dan kemiringan kurva ditulis dy/dx = (dy/dt)/(dx/dt) dengan syarat dx/dt ≠ 0.
- **Persamaan atau metode:** Pertama hitung dx/dt = 2t dan dy/dt = 3t^2 dari x = t^2 dan y = t^3, lalu bagi keduanya menjadi dy/dx = 3t^2 / (2t) = 3t/2, kemudian nilai pada t = 2 diperoleh dy/dx = 3.
- **Asumsi dan batas:** Kedua laju dianggap terturunkan dan dx/dt tidak nol pada titik itu; penyajian kurva parametrik sebagai gerak tidak dibahas di sini karena tuntas di: Buku 01 Bab 22.
- **Contoh penerapan:** Contoh pertama: x = t^2 dan y = t^3 pada domain parameter t > 0 memberi kemiringan 3 pada t = 2 di titik (4, 8); contoh kedua: x = 2t dan y = t^2 memberi dy/dx = t sehingga pada t = 3 kemiringannya 3, dan hasil bagi dua laju itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca membagi dy/dt dengan dx/dt secara terbalik sehingga kemiringan menjadi kebalikannya; pembaca menurunkan y terhadap x secara langsung seolah x adalah parameter bebas
- **Keterkaitan:** Garis singgung dari kemiringan ini disusun pada Subbab B di bab ini, sedangkan makna turunan sebagai laju ditetapkan pada Buku 04 Bab 1.

</details>

<details>
<summary><strong>B. Garis singgung dan garis mendatar pada kurva parametrik</strong></summary>

**Catatan:** Pembaca mampu menyusun persamaan garis singgung kurva parametrik pada satu nilai parameter, serta menentukan titik tempat garis singgungnya mendatar atau tegak dari nol kedua lajunya. Yang digarap di sini titik kurva pada nilai parameter tertentu, garis singgung dengan kemiringan dy/dx di titik itu, syarat garis mendatar dy/dt = 0 dan syarat garis tegak dx/dt = 0.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun persamaan garis singgung kurva parametrik pada satu nilai parameter, serta menentukan titik tempat garis singgungnya mendatar atau tegak dari nol kedua lajunya.
- **Cakupan:** Titik kurva pada nilai parameter tertentu, garis singgung dengan kemiringan dy/dx di titik itu, syarat garis mendatar dy/dt = 0 dan syarat garis tegak dx/dt = 0.
- **Kedalaman:** Garis singgung disusun dalam bentuk titik-kemiringan; garis normal parametrik tidak dilatih khusus karena mengikuti pola Bab 4 buku ini.
- **Istilah dan definisi:** Garis singgung mendatar parametrik adalah garis singgung pada titik tempat laju tegak sesaat berhenti; garis singgung tegak adalah garis singgung pada titik tempat laju mendatar sesaat berhenti.
- **Notasi:** Titik pada parameter t0 ditulis (x(t0), y(t0)), kemiringannya ditulis dy/dx pada t0, dan persamaannya ditulis y − y(t0) = (dy/dx)(x − x(t0)).
- **Persamaan atau metode:** Pertama nilai titiknya pada t = 2 menjadi (4, 8) untuk x = t^2 dan y = t^3, lalu hitung kemiringan dy/dx = 3t/2 = 3 pada t yang sama, kemudian susun garis singgungnya y − 8 = 3(x − 4) atau y = 3x − 4.
- **Asumsi dan batas:** Nilai parameter yang dinilai wajib menghasilkan titik kurva yang tunggal; tidak ada materi yang didelegasikan dari subbab garis singgung parametrik ini.
- **Contoh penerapan:** Contoh pertama: kurva x = t^2 dan y = t^3 pada domain parameter semua bilangan real mempunyai garis singgung y = 3x − 4 pada t = 2; contoh kedua: pada t = 0 kedua lajunya menghasilkan kemiringan 0 di titik asal, dan pembacaan titik beserta kemiringan itu berlaku pada tiap nilai parameter.
- **Kesalahan umum:** Pembaca memakai nilai parameter sebagai absis titik singgung, bukan nilai x(t0) yang dihasilkan parameter itu; pembaca menyimpulkan garis tegak dari dy/dt = 0 padahal syarat garis tegak adalah dx/dt = 0
- **Keterkaitan:** Titik tempat garis singgung tidak dapat disusun dengan rumus biasa dibedah pada Subbab E di bab ini, sedangkan bentuk persamaan garisnya mengikuti pola Buku 04 Bab 4.

</details>

<details>
<summary><strong>C. Laju berkaitan: menghubungkan laju dua besaran yang berubah bersama</strong></summary>

**Catatan:** Pembaca mampu menyusun hubungan laju dua besaran yang terikat oleh satu persamaan geometri dengan menurunkan kedua ruas terhadap waktu, lalu menyelesaikan laju yang ditanyakan. Bahannya persamaan pengikat dua besaran berubah, penurunan terhadap waktu dengan aturan rantai, dan penyelesaian laju tak dikenal dari laju yang diberikan pada saat tertentu.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun hubungan laju dua besaran yang terikat oleh satu persamaan geometri dengan menurunkan kedua ruas terhadap waktu, lalu menyelesaikan laju yang ditanyakan.
- **Cakupan:** Persamaan pengikat dua besaran berubah, penurunan terhadap waktu dengan aturan rantai, dan penyelesaian laju tak dikenal dari laju yang diberikan pada saat tertentu.
- **Kedalaman:** Soal yang dikerjakan mempunyai satu persamaan pengikat dan satu laju tak dikenal; model dengan dua persamaan pengikat dilatih pada Subbab D di bab ini.
- **Istilah dan definisi:** Laju berkaitan adalah laju perubahan dua besaran atau lebih yang terikat satu persamaan sehingga lajunya tidak bebas satu sama lain; persamaan pengikat adalah persamaan yang menghubungkan besaran-besaran itu pada setiap saat.
- **Notasi:** Laju ditulis dA/dt untuk luas dan dr/dt untuk jari-jari, persamaan pengikat lingkaran ditulis A = pi r^2, dan hubungan lajunya ditulis dA/dt = 2 pi r dr/dt.
- **Persamaan atau metode:** Pertama tulis persamaan pengikat A = pi r^2, lalu turunkan kedua ruas terhadap t menjadi dA/dt = 2 pi r dr/dt, kemudian substitusikan r = 5 dan dr/dt = 0,2 sehingga diperoleh dA/dt = 2 pi ≈ 6,2832 satuan luas per detik.
- **Asumsi dan batas:** Semua besaran dianggap berubah terturunkan terhadap waktu; tidak ada materi yang didelegasikan dari subbab pembangun laju berkaitan ini.
- **Contoh penerapan:** Contoh pertama: lingkaran yang jari-jarinya membesar dengan dr/dt = 0,2 pada domain waktu t ≥ 0 mempunyai laju luas 2 pi saat r = 5; contoh kedua: persegi yang sisinya memanjang 0,5 per detik pada sisi 4 mempunyai laju luas 2 · 4 · 0,5 = 4, dan penurunan terhadap waktu itu berlaku pada kedua model.
- **Kesalahan umum:** Pembaca mensubstitusikan nilai sesaat sebelum menurunkan sehingga persamaan pengikat menjadi bilangan konstan yang turunannya nol; pembaca menurunkan terhadap jari-jari, bukan terhadap waktu yang menjadi peubah bersama
- **Keterkaitan:** Model geometri yang lebih lengkap disusun pada Subbab D di bab ini, sedangkan aturan rantai yang membuat penurunan terhadap waktu itu mungkin dibangun pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>D. Menyusun model laju berkaitan pada soal geometri</strong></summary>

**Catatan:** Pembaca mampu menyusun model laju berkaitan pada soal geometri dengan menggambar besaran yang berubah, menulis persamaan pengikatnya, menurunkan terhadap waktu, lalu menilai laju pada saat yang ditanyakan. Adapun bahan yang digarapnya langkah pemodelan laju berkaitan pada soal balon bola dan sejenisnya, pemilihan persamaan pengikat volume bola, dan pemeriksaan satuan serta tanda hasil akhir sebagai bagian dari jawaban.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun model laju berkaitan pada soal geometri dengan menggambar besaran yang berubah, menulis persamaan pengikatnya, menurunkan terhadap waktu, lalu menilai laju pada saat yang ditanyakan.
- **Cakupan:** Langkah pemodelan laju berkaitan pada soal balon bola dan sejenisnya, pemilihan persamaan pengikat volume bola, dan pemeriksaan satuan serta tanda hasil akhir sebagai bagian dari jawaban.
- **Kedalaman:** Model yang dikerjakan adalah geometri tiga dimensi sederhana; soal laju berkaitan dengan sudut dan segitiga menjadi latihan lanjutan dan tidak dibedah di sini.
- **Istilah dan definisi:** Besaran pengikut adalah besaran yang lajunya ditanyakan; besaran pendorong adalah besaran yang lajunya diberikan, dan keduanya dihubungkan oleh persamaan pengikat model itu.
- **Notasi:** Volume bola ditulis V = (4/3) pi r^3, hubungan lajunya ditulis dV/dt = 4 pi r^2 dr/dt, dan satuan hasil ditulis satuan volume per satuan waktu.
- **Persamaan atau metode:** Pertama tulis V = (4/3) pi r^3 sebagai persamaan pengikat, lalu turunkan terhadap t menjadi dV/dt = 4 pi r^2 dr/dt, kemudian substitusikan r = 3 dan dr/dt = 0,5 sehingga diperoleh dV/dt = 18 pi ≈ 56,5487 satuan volume per detik.
- **Asumsi dan batas:** Bentuk benda dianggap tetap bola selama perubahan; tidak ada materi yang didelegasikan dari subbab pemodelan ini.
- **Contoh penerapan:** Contoh pertama: balon bola berjari-jari 3 yang mengembang dengan dr/dt = 0,5 pada domain waktu pengisian mempunyai laju volume 18 pi; contoh kedua: kubus bersisi 2 yang memuai 0,25 per detik mempunyai laju volume 3 · 4 · 0,25 = 3, dan langkah pemodelan yang sama berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menurunkan rumus volume terhadap jari-jari lalu menyebutnya laju terhadap waktu; pembaca melupakan faktor turunan dalam dr/dt sesudah menerapkan aturan rantai pada r^3
- **Keterkaitan:** Pemeriksaan kewajaran tanda dan satuan hasil model ini dilatih lagi dalam sintesis yang didefinisikan pada Bab 17 buku ini, sedangkan volume bola diterima sebagai rumus geometri prasyarat lokal yang tidak dibangun di sini.

</details>

<details>
<summary><strong>E. Kasus batas: titik parametrik tempat laju mendatarnya bernilai nol</strong></summary>

**Catatan:** Pembaca mampu menganalisis titik parametrik tempat laju mendatar bernilai nol dan menyimpulkan bahwa garis singgung kurvanya tegak walaupun rumus kemiringan biasa tidak dapat dipakai. Yang digarap di sini kasus batas dx/dt = 0 pada satu nilai parameter, garis singgung tegak sebagai kesimpulan dari laju tegak yang tidak nol, dan keadaan pengecualian bila kedua laju nol bersama.

**Brief:**
- **Tujuan:** Pembaca mampu menganalisis titik parametrik tempat laju mendatar bernilai nol dan menyimpulkan bahwa garis singgung kurvanya tegak walaupun rumus kemiringan biasa tidak dapat dipakai.
- **Cakupan:** Kasus batas dx/dt = 0 pada satu nilai parameter, garis singgung tegak sebagai kesimpulan dari laju tegak yang tidak nol, dan keadaan pengecualian bila kedua laju nol bersama.
- **Kedalaman:** Kasus kedua laju nol hanya dinyatakan sebagai keadaan yang memerlukan pemeriksaan limit; pembedahan penuhnya ditunda dan tidak dilatih di sini.
- **Istilah dan definisi:** Titik stasioner mendatar parametrik adalah titik tempat laju mendatar sesaat bernilai nol; garis singgung tegak parametrik adalah garis vertikal pada titik itu bila laju tegaknya tidak nol.
- **Notasi:** Kurva contoh ditulis x = (t − 1)^2 dan y = t^2, lajunya ditulis dx/dt = 2(t − 1) dan dy/dt = 2t, dan titik yang diperiksa adalah t = 1.
- **Persamaan atau metode:** Pertama hitung dx/dt = 2(t − 1) dan temukan nilainya = 0 pada t = 1, lalu periksa dy/dt = 2 yang tidak nol pada t yang sama, kemudian simpulkan garis singgungnya adalah garis tegak x = 0 melalui titik (0, 1).
- **Asumsi dan batas:** Kesimpulan garis tegak menuntut laju tegak tidak nol pada saat yang sama; tidak ada materi yang didelegasikan dari subbab kasus batas parametrik ini.
- **Contoh penerapan:** Contoh pertama: kurva x = (t − 1)^2 dan y = t^2 pada domain parameter semua bilangan real mempunyai garis singgung tegak x = 0 pada t = 1; contoh kedua: kurva x = t^2 dan y = t^3 pada t = 0 mempunyai kedua laju nol sehingga rumus kemiringan tidak berlaku dan titik itu memerlukan pemeriksaan tersendiri.
- **Kesalahan umum:** Pembaca menyatakan kemiringan tak hingga sebagai bilangan dan tetap menyusun garis berbentuk kemiringan; pembaca menyimpulkan garis tegak hanya dari dx/dt = 0 tanpa memeriksa dy/dt pada saat yang sama
- **Keterkaitan:** Pemeriksaan limit untuk keadaan dua laju nol sejalan dengan telaah turunan sepihak yang didefinisikan pada Bab 12 buku ini, sedangkan kurva parametrik sebagai sajian gerak dibahas pada Buku 01 Bab 22.

</details>

</details>

<details>
<summary><strong>Bab 8: Turunan tingkat tinggi dan pola turunan berulang</strong></summary>

**Batas bab:** Makna turunan kedua sebagai kecekungan dan laju perubahan kemiringan untuk analisis kurva adalah milik Buku 06; di sini turunan tingkat tinggi digarap murni sebagai hitungan dan pola

**Catatan:** Turunan diturunkan lagi secara berulang, notasi turunan tingkat tinggi ditetapkan, dan pola yang muncul pada keluarga pangkat, sinus, kosinus, serta eksponensial dibaca sebagai aturan tersendiri, dan pembaca dilatih meramalkan turunan berikutnya dari pola yang sudah terlihat dan mengumpulkan suku sejenis sesudah penurunan bertingkat pada hasil kali, dan kasus batasnya adalah fungsi yang terturunkan satu kali di mana-mana tetapi turunan keduanya berhenti ada pada satu titik.

<details>
<summary><strong>A. Turunan kedua dan notasi turunan tingkat tinggi</strong></summary>

**Catatan:** Pembaca mampu menghitung turunan kedua sebuah fungsi dengan menurunkan fungsi turunannya, serta memakai notasi turunan tingkat tinggi secara benar dalam menuliskan jawaban. Yang digarap di sini turunan kedua sebagai turunan dari turunan pertama, notasi f''(x), d^2y/dx^2, dan turunan tingkat n, beserta pembacaan turunan kedua sebagai laju perubahan kemiringan.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung turunan kedua sebuah fungsi dengan menurunkan fungsi turunannya, serta memakai notasi turunan tingkat tinggi secara benar dalam menuliskan jawaban.
- **Cakupan:** Turunan kedua sebagai turunan dari turunan pertama, notasi f''(x), d^2y/dx^2, dan turunan tingkat n, beserta pembacaan turunan kedua sebagai laju perubahan kemiringan.
- **Kedalaman:** Notasi dan hitungan ditetapkan di sini; makna turunan kedua untuk kecekungan kurva adalah milik Buku 06 dan hanya disebut sebagai arah lanjutan.
- **Istilah dan definisi:** Turunan kedua adalah turunan dari fungsi turunan pertama; turunan tingkat n adalah hasil menurunkan fungsi n kali berturut-turut selama setiap tingkatnya masih ada.
- **Notasi:** Turunan kedua ditulis f''(x) atau d^2y/dx^2, turunan tingkat n ditulis f^(n)(x), dan turunan pertama tetap ditulis f'(x) supaya tingkatnya terbaca dari banyaknya aksen.
- **Persamaan atau metode:** Pertama turunkan f(x) = x^4 menjadi f'(x) = 4x^3, lalu turunkan hasilnya sekali lagi menjadi f''(x) = 12x^2, kemudian nilai pada x = 2 diperoleh f''(2) = 48.
- **Asumsi dan batas:** Fungsi wajib terturunkan dua kali pada titik yang dinilai; tidak ada materi yang didelegasikan dari subbab pembuka turunan tingkat tinggi ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^4 pada domain semua bilangan real memberi f''(2) = 48; contoh kedua: g(x) = x^3 − 2x memberi g''(x) = 6x sehingga g''(1) = 6, dan penurunan bertingkat itu berlaku selama tiap tingkatnya ada.
- **Kesalahan umum:** Pembaca membaca d^2y/dx^2 sebagai kuadrat dari dy/dx padahal ia notasi turunan kedua; pembaca berhenti pada turunan pertama ketika soal meminta turunan kedua
- **Keterkaitan:** Pola turunan berulang untuk keluarga pangkat dibaca pada Subbab B di bab ini, sedangkan aturan menurunkan yang dipakai tetap aturan pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>B. Turunan berulang fungsi pangkat dan polinomial</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi pangkat dan polinomial berulang kali sampai suku-sukunya lenyap, serta merumuskan turunan tingkat n dari x^n sebagai hasil kali menurun. Bahannya turunan berulang x^n sampai nol, turunan tingkat n yang memuat faktor n!, dan lenyapnya turunan polinomial sesudah tingkat yang sama dengan derajatnya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi pangkat dan polinomial berulang kali sampai suku-sukunya lenyap, serta merumuskan turunan tingkat n dari x^n sebagai hasil kali menurun.
- **Cakupan:** Turunan berulang x^n sampai nol, turunan tingkat n yang memuat faktor n!, dan lenyapnya turunan polinomial sesudah tingkat yang sama dengan derajatnya.
- **Kedalaman:** Pola dinyatakan untuk pangkat bulat positif; turunan tingkat tinggi fungsi transenden dibaca polanya pada Subbab C di bab ini, bukan di sini.
- **Istilah dan definisi:** Hasil kali menurun adalah perkalian n (n−1) (n−2) dan seterusnya sampai faktor yang dituju; faktorial n! adalah hasil kali menurun sampai faktor satu.
- **Notasi:** Turunan tingkat k dari x^n ditulis n (n−1) (n−2) sampai (n−k+1), seluruhnya dikali x^(n−k), turunan tingkat n-nya ditulis n! sebagai konstanta, dan turunan sesudahnya ditulis 0.
- **Persamaan atau metode:** Pertama turunkan x^5 berturut-turut sehingga turunan pertama = 5x^4, lalu turunan kedua = 20x^3, kemudian turunan ketiga = 60x^2 dan turunan keempat = 120x, sedangkan turunan kelimanya = 120.
- **Asumsi dan batas:** Pangkat dianggap bulat positif dan x bebas pada bilangan real; tidak ada materi yang didelegasikan dari subbab pola pangkat ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^5 pada domain semua bilangan real mempunyai turunan keempat 120x yang pada x = 1 bernilai 120; contoh kedua: polinomial berderajat 3 mempunyai turunan keempat nol, dan lenyapnya turunan sesudah derajat itu berlaku untuk semua polinomial.
- **Kesalahan umum:** Pembaca terus menurunkan konstanta hasil turunan tingkat derajat dan memperoleh suku baru yang keliru; pembaca menulis turunan tingkat n dari x^n sebagai nol padahal hasilnya faktorial n
- **Keterkaitan:** Keluarga yang turunannya tidak pernah lenyap dibaca polanya pada Subbab C di bab ini, sedangkan aturan pangkat dasarnya dibangun pada Buku 04 Bab 2.

</details>

<details>
<summary><strong>C. Pola siklus turunan sinus, cosinus, dan fungsi eksponensial</strong></summary>

**Catatan:** Pembaca mampu membaca pola siklus turunan sinus, cosinus, dan fungsi eksponensial, lalu memakai perioda empat pada keluarga trigonometri untuk meramalkan turunan tingkat tinggi. Adapun bahan yang digarapnya siklus empat turunan sinus kembali ke sinus, siklus cosinus yang bergeser satu langkah, dan fungsi eksponensial yang setiap tingkat turunannya adalah dirinya sendiri.

**Brief:**
- **Tujuan:** Pembaca mampu membaca pola siklus turunan sinus, cosinus, dan fungsi eksponensial, lalu memakai perioda empat pada keluarga trigonometri untuk meramalkan turunan tingkat tinggi.
- **Cakupan:** Siklus empat turunan sinus kembali ke sinus, siklus cosinus yang bergeser satu langkah, dan fungsi eksponensial yang setiap tingkat turunannya adalah dirinya sendiri.
- **Kedalaman:** Pola dipakai untuk tingkat tinggi yang besar; kombinasi siklus dengan aturan rantai dilatih dalam strategi pada bab strategi buku ini.
- **Istilah dan definisi:** Pola siklus adalah urutan turunan yang berulang sesudah sejumlah tingkat tetap; perioda siklus empat berarti turunan tingkat kelipatan empat sama dengan fungsi semula.
- **Notasi:** Turunan sinus bertingkat ditulis f = sin x, f' = cos x, f'' = −sin x, f''' = −cos x, dan turunan keempat ditulis kembali sin x.
- **Persamaan atau metode:** Pertama turunkan sin x empat kali berturut-turut sehingga turunan pertama = cos x, lalu turunan kedua = −sin x, kemudian turunan ketiga = −cos x dan turunan keempat = sin x, sehingga turunan tingkat 4k = sin x untuk setiap bilangan bulat k ≥ 0.
- **Asumsi dan batas:** Sudut tetap dalam radian mengikuti Bab 6 buku ini; tidak ada materi yang didelegasikan dari subbab pola siklus ini.
- **Contoh penerapan:** Contoh pertama: turunan keenam dari sin x pada domain semua bilangan real adalah −sin x karena 6 menyisakan 2 pada siklus empat; contoh kedua: setiap turunan dari e^x pada titik x = 0 bernilai 1, dan perioda siklus itu berlaku pada semua tingkat.
- **Kesalahan umum:** Pembaca menghitung sisa tingkat terhadap lima, bukan terhadap perioda empat siklusnya; pembaca menulis turunan kedua sinus sebagai cosinus lagi karena berhenti menghitung tanda pada tingkat kedua
- **Keterkaitan:** Siklus ini menjadi bahan ramalan cepat pada strategi yang didefinisikan pada Bab 16 buku ini, sedangkan rumus turunan pertama keluarga ini dibangun pada Buku 04 Bab 6.

</details>

<details>
<summary><strong>D. Turunan tingkat tinggi dari hasil kali sederhana</strong></summary>

**Catatan:** Pembaca mampu menghitung turunan kedua dari hasil kali sederhana dengan menerapkan aturan hasil kali dua kali berturut-turut dan mengumpulkan suku-suku yang sejenis. Yang digarap di sini turunan pertama dan kedua dari hasil kali polinomial dengan eksponensial, pengumpulan suku sejenis sesudah penurunan kedua, dan pemeriksaan hasil lewat penilaian pada satu titik.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung turunan kedua dari hasil kali sederhana dengan menerapkan aturan hasil kali dua kali berturut-turut dan mengumpulkan suku-suku yang sejenis.
- **Cakupan:** Turunan pertama dan kedua dari hasil kali polinomial dengan eksponensial, pengumpulan suku sejenis sesudah penurunan kedua, dan pemeriksaan hasil lewat penilaian pada satu titik.
- **Kedalaman:** Hasil kali yang dikerjakan adalah dua faktor yang turunannya sederhana; rumus umum turunan tingkat tinggi hasil kali hanya disebut namanya dan tidak dibuktikan.
- **Istilah dan definisi:** Penurunan bertingkat hasil kali adalah penerapan aturan hasil kali pada turunan pertama yang masih berupa jumlah hasil kali, sehingga tiap suku diturunkan sekali lagi.
- **Notasi:** Fungsi contoh ditulis f(x) = x e^x, turunan pertamanya ditulis f'(x) = (x + 1) e^x, dan turunan keduanya ditulis f''(x) = (x + 2) e^x.
- **Persamaan atau metode:** Pertama turunkan x e^x dengan aturan hasil kali menjadi f' = e^x + x e^x = (x + 1) e^x, lalu turunkan sekali lagi dengan cara yang sama menjadi f'' = (x + 2) e^x, kemudian nilai pada x = 0 diperoleh f''(0) = 2.
- **Asumsi dan batas:** Kedua faktor wajib terturunkan dua kali pada titik yang dinilai; tidak ada materi yang didelegasikan dari subbab penurunan bertingkat ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x e^x pada domain semua bilangan real memberi f''(0) = 2; contoh kedua: g(x) = x^2 e^x memberi g''(0) = 2 dari pengumpulan suku yang sama, dan penerapan aturan hasil kali dua kali itu berlaku pada kedua contoh.
- **Kesalahan umum:** Pembaca menguadratkan turunan pertama dan menyebutnya turunan kedua dari hasil kali; pembaca menurunkan faktor eksponensial tetapi membiarkan faktor polinomial pada suku yang salah
- **Keterkaitan:** Penurunan bertingkat seperti ini dipakai untuk turunan kedua implisit yang didefinisikan pada Bab 9 buku ini, sedangkan aturan hasil kalinya dibangun pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>E. Kasus batas: fungsi yang turunan tingkat tertentu berhenti ada</strong></summary>

**Catatan:** Pembaca mampu menunjukkan fungsi yang terturunkan satu kali di mana-mana tetapi turunan keduanya tidak ada pada satu titik, dengan menurunkan x kali nilai mutlak x secara bertahap. Bahannya kasus batas fungsi x|x| yang turunan pertamanya 2|x| ada di semua titik, sedangkan turunan keduanya gagal pada titik asal karena fungsi nilai mutlak tidak terturunkan di sana.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan fungsi yang terturunkan satu kali di mana-mana tetapi turunan keduanya tidak ada pada satu titik, dengan menurunkan x kali nilai mutlak x secara bertahap.
- **Cakupan:** Kasus batas fungsi x|x| yang turunan pertamanya 2|x| ada di semua titik, sedangkan turunan keduanya gagal pada titik asal karena fungsi nilai mutlak tidak terturunkan di sana.
- **Kedalaman:** Satu contoh dibedah bertahap; syarat umum keberadaan turunan tingkat n tidak dirumuskan di sini dan bukan tujuan subbab ini.
- **Istilah dan definisi:** Turunan tingkat tertentu berhenti ada berarti fungsi masih terturunkan sampai satu tingkat, tetapi fungsi hasil tingkat itu tidak terturunkan pada titik yang diperiksa.
- **Notasi:** Fungsi contoh ditulis f(x) = x |x| yang sama dengan x^2 untuk x ≥ 0 dan −x^2 untuk x < 0, turunan pertamanya ditulis f'(x) = 2|x|, dan ketiadaan turunan kedua ditulis f''(0) tidak ada.
- **Persamaan atau metode:** Pertama turunkan tiap cabang menjadi f'(x) = 2x untuk x > 0 dan f'(x) = −2x untuk x < 0 yang tergabung sebagai f'(x) = 2|x|, lalu periksa turunan 2|x| pada x = 0 dan temukan kemiringan kiri = −2 serta kanan = 2, kemudian simpulkan f''(0) tidak ada.
- **Asumsi dan batas:** Pemeriksaan memakai pembukaan cabang berdasarkan tanda x; tidak ada materi yang didelegasikan dari subbab kasus batas tingkat tinggi ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x |x| pada domain semua bilangan real terturunkan di mana-mana tetapi turunan keduanya tidak ada di x = 0; contoh kedua: f(x) = |x| sendiri sudah gagal pada turunan pertama di titik x = 0 yang sama, dan perbedaan tingkat kegagalan itu berlaku sebagai dua golongan yang berbeda.
- **Kesalahan umum:** Pembaca menyimpulkan turunan kedua ada karena turunan pertama ada dan kontinu pada titik itu; pembaca menurunkan nilai mutlak menjadi satu tanpa membuka cabangnya lebih dulu
- **Keterkaitan:** Kegagalan bertingkat ini melengkapi telaah titik sudut yang didefinisikan pada Bab 12 buku ini, sedangkan grafik nilai mutlak yang menjadi bahannya dibahas pada Buku 02 Bab 13.

</details>

</details>

<details>
<summary><strong>Bab 9: Diferensiasi implisit</strong></summary>

**Batas bab:** Relasi yang bukan fungsi dan uji garis vertikalnya sudah tuntas di Buku 01 Bab 12 dan Buku 02 Bab 1; di sini relasi implisit diterima apa adanya dan tidak digambar ulang sebagai grafik fungsi

**Catatan:** Relasi yang tidak menyelesaikan y sebagai fungsi eksplisit diturunkan terhadap x dengan memperlakukan y sebagai fungsi tersembunyi sehingga kemiringan kurva implisit diperoleh tanpa menyelesaikan relasinya, dan pembaca dilatih menyusun garis singgung serta garis normal kurva implisit dengan mensubstitusikan kembali turunan pertama, dengan kasus batas pada titik reguler tempat penyebut turunan Fy = 0 dan pembilang Fx ≠ 0 sehingga garis singgungnya tegak sementara kasus Fx = Fy = 0 memerlukan analisis singular tersendiri yang tidak digarap di sini, karena pendalaman cabang, singularitas, dan persoalan lanjutan menjadi milik Buku 07 Bab 1 sampai Bab 7.

<details>
<summary><strong>A. Gagasan menurunkan relasi implisit terhadap x</strong></summary>

**Catatan:** Pembaca mampu menurunkan relasi implisit terhadap x dengan memperlakukan y sebagai fungsi tersembunyi dari x, sehingga setiap suku bery diperlakukan dengan aturan rantai. Bahannya gagasan y sebagai fungsi tersembunyi, penurunan suku y^2 menjadi 2y y', dan penataan ulang hasil untuk memperoleh dy/dx dari relasi yang tidak menyelesaikan y.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan relasi implisit terhadap x dengan memperlakukan y sebagai fungsi tersembunyi dari x, sehingga setiap suku bery diperlakukan dengan aturan rantai.
- **Cakupan:** Gagasan y sebagai fungsi tersembunyi, penurunan suku y^2 menjadi 2y y', dan penataan ulang hasil untuk memperoleh dy/dx dari relasi yang tidak menyelesaikan y.
- **Kedalaman:** Gagasan dan langkah dasar ditetapkan di sini; penerapannya pada kurva tertentu dikerjakan pada Subbab B di bab ini.
- **Istilah dan definisi:** Relasi implisit adalah persamaan yang mengaitkan x dan y tanpa menyelesaikan y sebagai fungsi eksplisit; diferensiasi implisit adalah penurunan relasi itu dengan menganggap y bergantung pada x.
- **Notasi:** Turunan y terhadap x ditulis dy/dx atau y', turunan suku y^2 ditulis 2y y', dan turunan suku xy ditulis y + x y' berkat aturan hasil kali.
- **Persamaan atau metode:** Pertama turunkan kedua ruas terhadap x dengan y dianggap fungsi dari x sehingga d/dx (y^2) = 2y y', lalu kumpulkan semua suku yang memuat y' pada satu ruas, kemudian faktorkan y' dan bagi untuk memperoleh dy/dx = ungkapan dalam x dan y.
- **Asumsi dan batas:** Relasi dianggap menentukan y sebagai fungsi terturunkan di sekitar titik yang diperiksa; relasi bukan fungsi dan garis vertikalnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 12.
- **Contoh penerapan:** Contoh pertama: relasi x^2 + y^2 = 25 pada domain titik-titik lingkarannya memberi 2x + 2y y' = 0 sehingga y' = −x/y; contoh kedua: relasi x + y = 5 memberi y' = −1 tanpa penyelesaian eksplisit, dan perlakuan y sebagai fungsi tersembunyi itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menurunkan y^2 menjadi 2y tanpa mengalikan y' sehingga aturan rantai hilang dari suku itu; pembaca memperlakukan y sebagai konstanta dan membuang seluruh suku bery dari hasil
- **Keterkaitan:** Langkah ini dijalankan penuh pada contoh lingkaran pada Subbab B di bab ini, sedangkan aturan rantai yang menjadi mesinnya dibangun pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>B. Turunan kurva implisit pada contoh lingkaran</strong></summary>

**Catatan:** Subbab ini pembaca mampu menghitung turunan kurva lingkaran pada satu titik lewat diferensiasi implisit dan menafsirkan nilainya sebagai kemiringan kurva pada titik itu.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung turunan kurva lingkaran pada satu titik lewat diferensiasi implisit dan menafsirkan nilainya sebagai kemiringan kurva pada titik itu.
- **Cakupan:** Penurunan implisit x^2 + y^2 = 25 menjadi y' = −x/y, penilaian pada titik (3, 4), dan pemeriksaan bahwa titik itu memang terletak pada kurva sebelum diturunkan.
- **Kedalaman:** Satu kurva dikerjakan tuntas termasuk pemeriksaan titiknya; elips dinyatakan sebagai contoh kedua dengan langkah yang sama tanpa dibedah ulang.
- **Istilah dan definisi:** Titik pada kurva implisit adalah pasangan (x, y) yang memenuhi relasinya; kemiringan kurva implisit adalah nilai dy/dx pada titik itu walaupun kurva bukan grafik fungsi tunggal.
- **Notasi:** Relasi ditulis x^2 + y^2 = 25, turunannya ditulis y' = −x/y, dan penilaian pada titik ditulis y'(3, 4) = −3/4.
- **Persamaan atau metode:** Pertama turunkan kedua ruas menjadi 2x + 2y y' = 0, lalu pindahkan suku menjadi 2y y' = −2x dan bagi kedua ruas dengan 2y, sehingga diperoleh y' = −x/y dan pada titik (3, 4) nilainya = −3/4.
- **Asumsi dan batas:** Penyebut y pada hasil menuntut titik dengan y ≠ 0; tidak ada materi yang didelegasikan dari subbab contoh lingkaran ini.
- **Contoh penerapan:** Contoh pertama: lingkaran x^2 + y^2 = 25 pada domain titik lingkarannya mempunyai kemiringan −3/4 di titik (3, 4); contoh kedua: elips x^2/9 + y^2/4 = 1 di titik (0, 2) memberi y' = 0 karena pembilang turunannya memuat faktor x, dan langkah implisit yang sama berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menilai y' pada titik yang tidak memenuhi relasi kurvanya; pembaca menyelesaikan y = √(25 − x^2) lebih dulu dan kehilangan cabang bawah lingkaran dari perhatiannya
- **Keterkaitan:** Kemiringan ini dipakai untuk garis singgung kurva implisit pada Subbab C di bab ini, sedangkan dua cabang lingkaran sebagai fungsi dibahas pada Buku 01 Bab 12.

</details>

<details>
<summary><strong>C. Garis singgung dan garis normal kurva implisit</strong></summary>

**Catatan:** Pembaca mampu menyusun persamaan garis singgung dan garis normal kurva implisit pada satu titik dengan memakai kemiringan dari diferensiasi implisit. Yang digarap di sini garis singgung kurva implisit berbentuk titik-kemiringan dengan kemiringan dy/dx, garis normal sebagai negatif kebalikannya, dan titik tempat garis singgung kurva implisit mendatar.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun persamaan garis singgung dan garis normal kurva implisit pada satu titik dengan memakai kemiringan dari diferensiasi implisit.
- **Cakupan:** Garis singgung kurva implisit berbentuk titik-kemiringan dengan kemiringan dy/dx, garis normal sebagai negatif kebalikannya, dan titik tempat garis singgung kurva implisit mendatar.
- **Kedalaman:** Kurva yang dipakai tetap lingkaran dan elips dari subbab sebelumnya; kurva implisit yang lebih rumit menjadi latihan strategi yang didefinisikan pada Bab 16 buku ini.
- **Istilah dan definisi:** Garis singgung kurva implisit adalah garis melalui titik kurva yang kemiringannya sama dengan dy/dx di titik itu; garis normalnya adalah garis tegak lurus terhadapnya pada titik yang sama.
- **Notasi:** Kemiringan singgung ditulis m = y'(3, 4) = −3/4, garis singgungnya ditulis y − 4 = −3/4 (x − 3), dan kemiringan normalnya ditulis 4/3.
- **Persamaan atau metode:** Pertama ambil kemiringan m = −3/4 dari Subbab B, lalu susun garis singgung y − 4 = −3/4 (x − 3), kemudian ambil kemiringan normal = 4/3 dan susun garis normal y − 4 = (4/3)(x − 3).
- **Asumsi dan batas:** Titik singgung wajib memenuhi relasi dan penyebut kemiringannya tidak nol; bentuk persamaan garis dari titik dan kemiringan tidak dibahas di sini karena tuntas di: Buku 01 Bab 8.
- **Contoh penerapan:** Contoh pertama: lingkaran x^2 + y^2 = 25 pada domain titik lingkarannya di (3, 4) mempunyai garis singgung y = −0,75x + 6,25; contoh kedua: pada titik (4, 3) kemiringannya −4/3 dan garis singgungnya y = −(4/3)x + 25/3, dan susunan titik-kemiringan yang sama berlaku pada keduanya.
- **Kesalahan umum:** Pembaca memakai kemiringan normal sebagai kemiringan singgung sehingga kedua garis tertukar tempatnya; pembaca menyusun garis melalui titik yang tidak terletak pada kurva implisitnya
- **Keterkaitan:** Titik tempat garis singgung implisit gagal disusun dengan cara ini dibedah pada Subbab E di bab ini, sedangkan pola garis singgung dan normal untuk fungsi eksplisit dibangun pada Buku 04 Bab 4.

</details>

<details>
<summary><strong>D. Turunan kedua dari relasi implisit</strong></summary>

**Catatan:** Pembaca mampu menghitung turunan kedua sebuah relasi implisit dengan menurunkan hasil turunan pertamanya sekali lagi dan mensubstitusikan kembali nilai turunan pertama itu. Bahannya penurunan kedua pada lingkaran sampai diperoleh y'' = −25/y^3, substitusi nilai y' ke dalam hasil antara, dan penilaian turunan kedua pada satu titik kurva.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung turunan kedua sebuah relasi implisit dengan menurunkan hasil turunan pertamanya sekali lagi dan mensubstitusikan kembali nilai turunan pertama itu.
- **Cakupan:** Penurunan kedua pada lingkaran sampai diperoleh y'' = −25/y^3, substitusi nilai y' ke dalam hasil antara, dan penilaian turunan kedua pada satu titik kurva.
- **Kedalaman:** Turunan kedua dikerjakan untuk lingkaran; turunan kedua relasi yang lebih rumit dinyatakan langkahnya dan menjadi latihan lanjutan.
- **Istilah dan definisi:** Turunan kedua implisit adalah turunan dari dy/dx yang masih memuat y, sehingga hasilnya adalah ungkapan dalam x dan y yang dinilai pada titik kurva.
- **Notasi:** Turunan pertama ditulis y' = −x/y, turunan keduanya ditulis y'' = −(y − x y') / y^2 = −25 / y^3, dan penilaian pada titik ditulis y''(3, 4) = −25/64.
- **Persamaan atau metode:** Pertama turunkan y' = −x/y dengan aturan hasil bagi menjadi y'' = −(y − x y') / y^2, lalu substitusikan y' = −x/y sehingga pembilang menjadi y + x^2/y, kemudian sederhanakan memakai x^2 + y^2 = 25 menjadi y'' = −25 / y^3.
- **Asumsi dan batas:** Titik yang dinilai wajib mempunyai y ≠ 0 dua kali berturut-turut; tidak ada materi yang didelegasikan dari subbab turunan kedua implisit ini.
- **Contoh penerapan:** Contoh pertama: lingkaran x^2 + y^2 = 25 pada domain titik lingkarannya memberi y'' = −25/64 di titik (3, 4); contoh kedua: pada titik (4, 3) diperoleh y'' = −25/27, dan substitusi kembali turunan pertama itu berlaku pada setiap penilaian titiknya.
- **Kesalahan umum:** Pembaca menurunkan y' = −x/y seolah y konstanta sehingga suku yang memuat y' hilang; pembaca berhenti pada bentuk antara dan tidak mensubstitusikan relasi asal untuk menyederhanakannya
- **Keterkaitan:** Penurunan bertingkat ini sejalan dengan turunan tingkat tinggi pada Bab 8 buku ini, sedangkan aturan hasil bagi yang dipakai dibangun pada Buku 04 Bab 5.

</details>

<details>
<summary><strong>E. Kasus batas: titik kurva implisit tempat penyebut turunan bernilai nol</strong></summary>

**Catatan:** Subbab ini pembaca mampu mengenali titik kurva implisit tempat dy/dx tidak terdefinisi karena penyebutnya nol, dan menyimpulkan bahwa garis singgung pada titik itu tegak.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali titik kurva implisit tempat dy/dx tidak terdefinisi karena penyebutnya nol, dan menyimpulkan bahwa garis singgung pada titik itu tegak.
- **Cakupan:** Kasus batas penyebut turunan implisit bernilai nol pada titik (5, 0) lingkaran, garis singgung tegak x = 5 sebagai kesimpulan, dan pembedaan dari titik yang kemiringannya nol.
- **Kedalaman:** Satu titik dibedah; keadaan penyebut dan pembilang nol bersama hanya disebut sebagai keadaan yang memerlukan pemeriksaan lain.
- **Istilah dan definisi:** Titik singgung tegak implisit adalah titik kurva tempat penyebut dy/dx bernilai nol sedangkan pembilangnya tidak, sehingga garis singgungnya adalah garis vertikal.
- **Notasi:** Turunan lingkaran ditulis y' = −x/y dengan penyebut y, titik yang diperiksa adalah (5, 0), dan garis singgungnya ditulis x = 5.
- **Persamaan atau metode:** Pertama nilai penyebut hasil y' = −x/y pada titik (5, 0) dan temukan penyebut = 0 sedangkan pembilang = −5 tidak nol, lalu simpulkan kemiringan tidak hingga, kemudian nyatakan garis singgungnya sebagai x = 5.
- **Asumsi dan batas:** Kesimpulan tegak memakai titik reguler dengan Fy = 0 dan Fx ≠ 0 pada titik yang sama; kasus Fx = Fy = 0 memerlukan analisis singular tersendiri, dan tidak ada materi yang didelegasikan dari subbab kasus batas implisit ini.
- **Contoh penerapan:** Contoh pertama: lingkaran x^2 + y^2 = 25 pada domain titik lingkarannya mempunyai garis singgung tegak x = 5 di titik (5, 0); contoh kedua: pada titik (0, 5) kemiringannya 0 dan garis singgungnya mendatar y = 5, dan pembedaan penyebut nol dari pembilang nol itu berlaku pada semua titik lingkaran.
- **Kesalahan umum:** Pembaca menulis kemiringan tak hingga sebagai bilangan dan tetap memakai bentuk titik-kemiringan biasa; pembaca menyimpulkan turunan nol pada titik berpenyebut nol karena tertukar dengan titik berpembilang nol
- **Keterkaitan:** Kesimpulan garis tegak ini sejalan dengan kasus batas garis singgung pada Bab 4 buku ini, sedangkan lingkaran sebagai kurva konik dibahas pada Buku 01 Bab 9.

</details>

</details>

<details>
<summary><strong>Bab 10: Turunan fungsi invers dan trigonometri invers</strong></summary>

**Batas bab:** Fungsi invers sebagai operasi dan cara memeriksa keinvertibelan sudah tuntas di Buku 01 Bab 19; di sini yang digarap hanyalah turunannya, bukan penyusunan rumus inversnya

**Catatan:** Turunan sebuah fungsi invers diperoleh dari turunan fungsi asalnya lewat hubungan kemiringan yang saling berkebalikan lalu dijalankan pada fungsi trigonometri invers dan fungsi akar, sehingga pembaca dapat menghitung turunan invers pada satu titik tanpa menyusun rumus inversnya dan menyebutkan domain tempat hasilnya berlaku, dengan kasus batas pada titik tempat turunan fungsi asal bernilai nol yang membuat inversnya bergaris singgung tegak, sedangkan pembuktian syarat invers dan persoalan yang tidak selesai pada contoh dasar menjadi milik Buku 07 Bab 9 sampai Bab 13.

<details>
<summary><strong>A. Teorema turunan fungsi invers pada satu titik</strong></summary>

**Catatan:** Pembaca mampu menghitung turunan fungsi invers pada satu titik dari turunan fungsi asalnya tanpa menyusun rumus invers, dengan memakai hubungan kemiringan yang berkebalikan. Adapun bahan yang digarapnya teorema turunan fungsi invers (f invers)'(b) = 1 / f'(a) untuk b = f(a), syarat fungsi asal terturunkan dengan turunan tidak nol, dan penilaian pada titik yang bersesuaian.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung turunan fungsi invers pada satu titik dari turunan fungsi asalnya tanpa menyusun rumus invers, dengan memakai hubungan kemiringan yang berkebalikan.
- **Cakupan:** Teorema turunan fungsi invers (f invers)'(b) = 1 / f'(a) untuk b = f(a), syarat fungsi asal terturunkan dengan turunan tidak nol, dan penilaian pada titik yang bersesuaian.
- **Kedalaman:** Teorema dipakai pada titik tertentu; pembuktiannya diringkas dari hubungan dua garis singgung yang saling cermin dan tidak menjadi latihan.
- **Istilah dan definisi:** Fungsi invers adalah fungsi yang membalik pemetaan fungsi asal; titik bersesuaian adalah pasangan a dan b = f(a) yang tempatnya tertukar pada fungsi invers.
- **Notasi:** Invers ditulis f^(−1), turunannya pada b ditulis (f^(−1))'(b) = 1 / f'(a), dan syaratnya ditulis f'(a) ≠ 0.
- **Persamaan atau metode:** Pertama cari a yang memenuhi f(a) = b, lalu hitung f'(a) dari fungsi asal, kemudian ambil kebalikannya (f^(−1))'(b) = 1 / f'(a), misalnya f(x) = x^3 pada b = 8 memberi a = 2 dan hasil = 1 / (3 · 4) = 1/12.
- **Asumsi dan batas:** Fungsi asal wajib satu-satu dan terturunkan dengan turunan tidak nol pada titik itu; cara memeriksa keinvertibelan tidak dibahas di sini karena tuntas di: Buku 01 Bab 19.
- **Contoh penerapan:** Contoh pertama: invers dari f(x) = x^3 pada domain semua bilangan real mempunyai turunan 1/12 pada nilai 8; contoh kedua: invers dari g(x) = x^3 + x mempunyai turunan 1/4 pada nilai 0 karena g'(0) = 1, dan hubungan kebalikan kemiringan itu berlaku pada kedua titiknya.
- **Kesalahan umum:** Pembaca menilai turunan fungsi asal pada b, bukan pada titik asal a yang bersesuaian dengan b; pembaca menginverskan nilai fungsi, bukan nilai turunan, sehingga yang dibalik adalah pasangan titiknya
- **Keterkaitan:** Teorema ini dijalankan pada fungsi trigonometri invers pada Subbab B di bab ini, sedangkan pengertian fungsi invers sebagai operasi dibangun pada Buku 01 Bab 19.

</details>

<details>
<summary><strong>B. Turunan arcsinus, arccosinus, dan arctangen</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi arcsinus, arccosinus, dan arctangen, serta menyebutkan domain tempat tiap rumus berlaku beserta tanda yang membedakan dua rumus pertama. Yang digarap di sini turunan arcsin x adalah 1/√(1 − x^2), turunan arccos x adalah negatifnya, turunan arctan x adalah 1/(1 + x^2), dan domain keberlakuan masing-masing.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi arcsinus, arccosinus, dan arctangen, serta menyebutkan domain tempat tiap rumus berlaku beserta tanda yang membedakan dua rumus pertama.
- **Cakupan:** Turunan arcsin x adalah 1/√(1 − x^2), turunan arccos x adalah negatifnya, turunan arctan x adalah 1/(1 + x^2), dan domain keberlakuan masing-masing.
- **Kedalaman:** Arcsinus dibuktikan dari teorema invers; dua rumus lain dinyatakan dan dipakai dengan langkah yang setara tanpa pembuktian ulang.
- **Istilah dan definisi:** Arcsinus adalah invers sinus pada domain terbatas min pi/2 sampai pi/2; arctangen adalah invers tangen yang range-nya selang terbuka antara kedua asimtotnya.
- **Notasi:** Turunan arcsinus ditulis d/dx arcsin x = 1 / √(1 − x^2) untuk −1 < x < 1, turunan arctangen ditulis d/dx arctan x = 1 / (1 + x^2), dan turunan arccosinus adalah negatif turunan arcsinus.
- **Persamaan atau metode:** Pertama tetapkan y = arcsin x sehingga x = sin y, lalu turunkan menjadi 1 = cos y · y' dan selesaikan y' = 1 / cos y, kemudian ganti cos y = √(1 − x^2) sehingga diperoleh y' = 1 / √(1 − x^2).
- **Asumsi dan batas:** Rumus arcsinus hanya berlaku pada selang terbuka antara −1 dan 1; tidak ada materi yang didelegasikan dari subbab trigonometri invers ini.
- **Contoh penerapan:** Contoh pertama: f(x) = arcsin x pada domain −1 < x < 1 memberi f'(0,5) = 1/√0,75 = 2/√3; contoh kedua: g(x) = arctan x pada domain semua bilangan real memberi g'(1) = 1/2, dan pembatasan domain itu berlaku sesuai keluarga fungsinya.
- **Kesalahan umum:** Pembaca menulis turunan arccosinus sama dengan turunan arcsinus tanpa tanda negatif; pembaca memakai rumus arcsinus pada x = 1 yang penyebutnya nol dan berada di ujung domain
- **Keterkaitan:** Fungsi akar sebagai invers pangkat diturunkan dengan cara yang sama pada Subbab C di bab ini, sedangkan invers trigonometri sebagai fungsi diperkenalkan pada Buku 01 Bab 19.

</details>

<details>
<summary><strong>C. Turunan fungsi akar sebagai invers fungsi pangkat</strong></summary>

**Catatan:** Subbab ini pembaca mampu menurunkan fungsi akar sebagai invers fungsi pangkat dengan teorema invers, dan menunjukkan kesesuaiannya dengan rumus turunan akar yang diperoleh dari definisi.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi akar sebagai invers fungsi pangkat dengan teorema invers, dan menunjukkan kesesuaiannya dengan rumus turunan akar yang diperoleh dari definisi.
- **Cakupan:** Akar kuadrat sebagai invers kuadrat pada daerah x ≥ 0, penerapan teorema invers untuk memperoleh 1/(2√x), dan kesesuaian hasil dengan perhitungan Bab 2 buku ini.
- **Kedalaman:** Satu keluarga akar dikerjakan; akar pangkat tiga dan akar umum dinyatakan hasilnya dan diserahkan sebagai latihan pola.
- **Istilah dan definisi:** Invers terbatas adalah invers fungsi yang domain asalnya dibatasi supaya satu-satu; akar kuadrat adalah invers terbatas dari fungsi kuadrat pada daerah tidak negatif.
- **Notasi:** Fungsi asal ditulis f(x) = x^2 untuk x ≥ 0, inversnya ditulis f^(−1)(x) = √x, dan turunannya ditulis (√x)' = 1 / (2√x).
- **Persamaan atau metode:** Pertama ambil titik asal a dengan f(a) = a^2 = x sehingga a = √x, lalu hitung f'(a) = 2a = 2√x, kemudian ambil kebalikannya dan diperoleh turunan akar = 1 / (2√x) yang sama dengan hasil definisi.
- **Asumsi dan batas:** Daerah asal dibatasi pada x ≥ 0 supaya inversnya ada; perhitungan akar dari definisi tidak dibahas di sini karena tuntas di: Bab 2 buku ini pada turunan fungsi akar.
- **Contoh penerapan:** Contoh pertama: f(x) = √x pada domain x > 0 memberi f'(4) = 1/(2 · 2) = 0,25 lewat teorema invers; contoh kedua: akar pangkat tiga dari 8 mempunyai turunan 1/12 pada titik itu dari pola yang sama, dan kesesuaian dua jalan itu berlaku pada keluarga akar.
- **Kesalahan umum:** Pembaca mengambil invers kuadrat tanpa membatasi daerah asal sehingga memperoleh dua cabang sekaligus; pembaca menilai turunan fungsi asal pada nilai akar, bukan pada titik asal yang bersesuaian
- **Keterkaitan:** Hasil ini menutup lingkaran dengan perhitungan definisi pada Bab 2 buku ini, sedangkan pembatasan daerah untuk invers dibahas pada Buku 01 Bab 19.

</details>

<details>
<summary><strong>D. Domain dan range fungsi invers yang terturunkan</strong></summary>

**Catatan:** Pembaca mampu menentukan domain dan range fungsi invers yang terturunkan dan menyatakan pada titik mana turunan invers itu membesar tanpa batas di ujung daerahnya. Adapun bahan yang digarapnya pertukaran domain dan range antara fungsi asal dan inversnya, titik ujung daerah invers tempat turunan asal pada titik bersesuaian kecil, dan pembacaan daerah berlaku rumus turunan invers.

**Brief:**
- **Tujuan:** Pembaca mampu menentukan domain dan range fungsi invers yang terturunkan dan menyatakan pada titik mana turunan invers itu membesar tanpa batas di ujung daerahnya.
- **Cakupan:** Pertukaran domain dan range antara fungsi asal dan inversnya, titik ujung daerah invers tempat turunan asal pada titik bersesuaian kecil, dan pembacaan daerah berlaku rumus turunan invers.
- **Kedalaman:** Daerah berlaku ditelaah untuk arcsinus dan fungsi akar; telaah umum keterdiferensialan invers tidak dirumuskan di sini.
- **Istilah dan definisi:** Daerah berlaku turunan invers adalah himpunan titik tempat fungsi asal terturunkan dengan turunan tidak nol pada titik bersesuaiannya; titik ujung adalah titik perbatasan daerah itu.
- **Notasi:** Domain arcsinus ditulis [−1, 1] sedangkan domain turunannya ditulis (−1, 1), dan range arcsinus ditulis [−pi/2, pi/2].
- **Persamaan atau metode:** Pertama tukar domain dan range fungsi asal untuk memperoleh daerah invers, lalu periksa turunan asal pada titik yang bersesuaian dengan ujungnya dan temukan nilai f'(a) = 0 di sana, kemudian nyatakan domain turunan invers = daerah invers tanpa kedua ujungnya dan keluarkan ujung itu dari jawabannya.
- **Asumsi dan batas:** Fungsi asal dianggap kontinu dan satu-satu pada daerahnya; tidak ada materi yang didelegasikan dari subbab daerah berlaku ini.
- **Contoh penerapan:** Contoh pertama: arcsin x pada domain tertutup [−1, 1] mempunyai turunan hanya pada domain terbuka (−1, 1) karena penyebut √(1 − x^2) nol di kedua ujung; contoh kedua: √x pada domain x ≥ 0 mempunyai turunan hanya untuk x > 0, dan pengeluaran ujung itu berlaku pada kedua invers.
- **Kesalahan umum:** Pembaca memakai domain fungsi invers sebagai domain turunannya tanpa memeriksa ujung daerah; pembaca menyatakan turunan invers besar di ujung sebagai nilai turunan yang sah di titik ujung itu
- **Keterkaitan:** Keadaan turunan asal nol dibedah sebagai kasus batas pada Subbab E di bab ini, sedangkan kekontinuan invers yang menopangnya dibahas pada Buku 03 Bab 13.

</details>

<details>
<summary><strong>E. Kasus batas: titik tempat turunan fungsi asal bernilai nol</strong></summary>

**Catatan:** Pembaca mampu menganalisis titik tempat turunan fungsi asal bernilai nol dan menyimpulkan bahwa fungsi inversnya mempunyai garis singgung tegak di titik bersesuaian. Yang digarap di sini kasus batas f'(a) = 0 pada fungsi x^3 di titik asal, garis singgung tegak inversnya x^(1/3) di titik nol, dan ketiadaan turunan invers pada titik itu.

**Brief:**
- **Tujuan:** Pembaca mampu menganalisis titik tempat turunan fungsi asal bernilai nol dan menyimpulkan bahwa fungsi inversnya mempunyai garis singgung tegak di titik bersesuaian.
- **Cakupan:** Kasus batas f'(a) = 0 pada fungsi x^3 di titik asal, garis singgung tegak inversnya x^(1/3) di titik nol, dan ketiadaan turunan invers pada titik itu.
- **Kedalaman:** Satu keluarga pangkat dibedah; keadaan turunan asal nol pada kurva umum menjadi bagian pemeriksaan yang didefinisikan pada Bab 12 buku ini.
- **Istilah dan definisi:** Titik singgung tegak invers adalah titik bersesuaian pada invers tempat kemiringan asal nol sehingga kemiringan invers membesar tanpa batas dan garis singgungnya vertikal.
- **Notasi:** Fungsi asal ditulis f(x) = x^3 dengan f'(0) = 0, inversnya ditulis f^(−1)(x) = x^(1/3), dan ketiadaan turunannya ditulis pada titik x = 0.
- **Persamaan atau metode:** Pertama hitung f'(a) = 3a^2 dan temukan nilainya = 0 pada a = 0, lalu bentuk kebalikannya 1 / f'(a) yang penyebutnya nol sehingga tidak terdefinisi, kemudian simpulkan invers x^(1/3) beraris singgung tegak x = 0 di titik asal.
- **Asumsi dan batas:** Kesimpulan memakai syarat teorema invers yang menuntut turunan asal tidak nol; tidak ada materi yang didelegasikan dari subbab kasus batas invers ini.
- **Contoh penerapan:** Contoh pertama: invers dari f(x) = x^3 pada domain semua bilangan real, yaitu x^(1/3), tidak terturunkan di x = 0; contoh kedua: f(x) = x^3 pada titik a = 1 memberi turunan invers 1/3 di nilai 1, dan perbedaan keadaan nol dan tidak nol itu berlaku pada seluruh domainnya.
- **Kesalahan umum:** Pembaca menulis turunan invers di titik itu sebagai tak hingga dan menerimanya sebagai jawaban bilangan; pembaca menyimpulkan invers tidak ada karena turunannya tidak ada, padahal inversnya ada dan hanya tidak terturunkan
- **Keterkaitan:** Garis singgung tegak ini bergabung dengan golongan ketakterturunan yang didefinisikan pada Bab 12 buku ini, sedangkan fungsi pangkat tiga dilatih pada Buku 01 Bab 4 dan inversnya pada Buku 01 Bab 19.

</details>

</details>

<details>
<summary><strong>Bab 11: Diferensiasi logaritmik untuk fungsi berpangkat peubah</strong></summary>

**Batas bab:** Sifat logaritma sebagai invers eksponensial sudah tuntas di Buku 01 Bab 17 dan turunannya di Bab 6 buku ini; di sini logaritma dipakai sebagai alat menurunkan, bukan sebagai objek baru

**Catatan:** Fungsi yang basis dan pangkatnya sama-sama peubah diturunkan dengan mengambil logaritma alami kedua ruas lebih dulu, dan teknik yang sama dipakai untuk menguraikan hasil kali serta hasil bagi yang rumit menjadi jumlah logaritma, dan pembaca dilatih memutuskan kapan jalan logaritmik lebih hemat daripada aturan langsung dan membuktikan aturan pangkat untuk pangkat real, dan kasus batasnya adalah basis yang tidak positif, tempat logaritma tidak terdefinisi.

<details>
<summary><strong>A. Fungsi dengan basis dan pangkat sama-sama peubah</strong></summary>

**Catatan:** Pembaca mampu mengenali fungsi berpangkat peubah yang basis dan pangkatnya sama-sama memuat x, dan menjelaskan mengapa aturan pangkat maupun aturan eksponensial tidak dapat dipakai sendirian padanya. Yang digarap di sini fungsi berpangkat peubah berbentuk f(x) pangkat g(x), contoh utama x^x, dan kegagalan dua aturan lama: aturan pangkat menuntut pangkat konstan sedangkan aturan eksponensial menuntut basis konstan.

**Brief:**
- **Tujuan:** Pembaca mampu mengenali fungsi berpangkat peubah yang basis dan pangkatnya sama-sama memuat x, dan menjelaskan mengapa aturan pangkat maupun aturan eksponensial tidak dapat dipakai sendirian padanya.
- **Cakupan:** Fungsi berpangkat peubah berbentuk f(x) pangkat g(x), contoh utama x^x, dan kegagalan dua aturan lama: aturan pangkat menuntut pangkat konstan sedangkan aturan eksponensial menuntut basis konstan.
- **Kedalaman:** Pengenalan masalah ditetapkan di sini; teknik penyelesaian logaritmiknya dikerjakan langkah demi langkah pada Subbab B di bab ini.
- **Istilah dan definisi:** Fungsi berpangkat peubah adalah fungsi yang basis dan pangkatnya keduanya fungsi dari peubah yang sama; basis adalah bilangan pokok yang dipangkatkan dan pangkat adalah eksponen di atasnya.
- **Notasi:** Bentuk umumnya ditulis y = f(x)^(g(x)), contoh utamanya ditulis y = x^x untuk x > 0, dan kedua aturan lama ditulis d/dx x^n = n x^(n−1) serta d/dx a^x = a^x ln a.
- **Persamaan atau metode:** Pertama periksa bentuknya dan temukan basis = x yang berubah serta pangkat = x yang juga berubah, lalu uji aturan pangkat memberi x · x^(x−1) dan aturan eksponensial memberi x^x ln x, kemudian simpulkan kedua jawaban itu berbeda dan tidak satu pun lengkap.
- **Asumsi dan batas:** Fungsi contoh dibatasi pada x > 0 supaya bernilai real dan kontinu; tidak ada materi yang didelegasikan dari subbab pengenal masalah ini.
- **Contoh penerapan:** Contoh pertama: y = x^x pada domain x > 0 tidak tunduk pada aturan pangkat maupun aturan eksponensial sendirian; contoh kedua: y = (x + 1)^x pada domain x > 0 menunjukkan masalah yang sama dengan basis bergeser, dan pengenalan bentuk itu berlaku sebelum teknik apa pun dipilih.
- **Kesalahan umum:** Pembaca menerapkan aturan pangkat karena melihat pangkat di atas basis yang memuat x; pembaca menerapkan aturan eksponensial karena melihat bentuk pangkat, dan kedua jalan itu sama-sama kehilangan satu perubahan
- **Keterkaitan:** Penyelesaiannya dibangun pada Subbab B di bab ini, sedangkan sifat pangkat dan eksponensial yang menjadi bahan kedua aturan lama itu dilatih pada Buku 01 Bab 17.

</details>

<details>
<summary><strong>B. Langkah diferensiasi logaritmik dari pengambilan logaritma sampai turunan</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi berpangkat peubah dengan mengambil logaritma alami kedua ruas, menurunkan secara implisit, lalu mengalikan kembali dengan fungsi semula. Bahannya langkah diferensiasi logaritmik: menulis ln y = g(x) ln f(x), menurunkan kedua ruas dengan aturan hasil kali dan rantai, dan menyelesaikan y' = y dikali turunan logaritmanya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi berpangkat peubah dengan mengambil logaritma alami kedua ruas, menurunkan secara implisit, lalu mengalikan kembali dengan fungsi semula.
- **Cakupan:** Langkah diferensiasi logaritmik: menulis ln y = g(x) ln f(x), menurunkan kedua ruas dengan aturan hasil kali dan rantai, dan menyelesaikan y' = y dikali turunan logaritmanya.
- **Kedalaman:** Teknik dikerjakan penuh pada x^x; penerapannya pada hasil kali rumit dilatih pada Subbab C di bab ini.
- **Istilah dan definisi:** Diferensiasi logaritmik adalah penurunan tidak langsung dengan menurunkan logaritma alami fungsi terlebih dahulu; turunan logaritmik adalah hasil y'/y yang diperoleh dari langkah itu.
- **Notasi:** Langkahnya ditulis ln y = x ln x, hasilnya ditulis y' / y = ln x + 1, dan jawaban akhirnya ditulis y' = x^x (ln x + 1).
- **Persamaan atau metode:** Pertama ambil logaritma kedua ruas menjadi ln y = x ln x, lalu turunkan dengan aturan hasil kali menjadi y' / y = ln x + x · (1/x) = ln x + 1, kemudian kalikan dengan y sehingga diperoleh y' = x^x (ln x + 1).
- **Asumsi dan batas:** Fungsi wajib positif pada daerah yang dikerjakan supaya logaritmanya terdefinisi; turunan logaritma yang dipakai tidak dibahas di sini karena tuntas di: Bab 6 buku ini.
- **Contoh penerapan:** Contoh pertama: y = x^x pada domain x > 0 memberi y'(1) = 1 · (0 + 1) = 1; contoh kedua: pada x = 2 diperoleh y'(2) = 4 (ln 2 + 1) ≈ 6,7726, dan langkah logaritmik yang sama berlaku pada kedua titik itu.
- **Kesalahan umum:** Pembaca lupa mengalikan hasil turunan logaritma dengan fungsi semula y pada langkah terakhir; pembaca menurunkan ln y menjadi 1/y tanpa faktor y' dari aturan rantai implisit
- **Keterkaitan:** Teknik yang sama diringankan untuk hasil kali rumit pada Subbab C di bab ini, sedangkan penurunan implisit yang menjadi langkah tengahnya dibangun pada Buku 04 Bab 9.

</details>

<details>
<summary><strong>C. Hasil kali dan hasil bagi rumit yang diringankan logaritma</strong></summary>

**Catatan:** Pembaca mampu memakai diferensiasi logaritmik untuk menurunkan hasil kali dan hasil bagi yang faktornya banyak, dengan mengubah perkalian menjadi penjumlahan logaritma. Adapun bahan yang digarapnya pengubahan hasil kali berpangkat menjadi jumlah logaritma, penurunan suku demi suku, dan pengalian kembali dengan nilai fungsi untuk memperoleh turunan pada satu titik.

**Brief:**
- **Tujuan:** Pembaca mampu memakai diferensiasi logaritmik untuk menurunkan hasil kali dan hasil bagi yang faktornya banyak, dengan mengubah perkalian menjadi penjumlahan logaritma.
- **Cakupan:** Pengubahan hasil kali berpangkat menjadi jumlah logaritma, penurunan suku demi suku, dan pengalian kembali dengan nilai fungsi untuk memperoleh turunan pada satu titik.
- **Kedalaman:** Faktor yang dikerjakan paling banyak tiga; hasil kali yang lebih panjang mengikuti pola yang sama dan menjadi latihan mandiri.
- **Istilah dan definisi:** Faktor berpangkat adalah faktor yang masing-masing berpangkat konstan dalam hasil kali; logaritma hasil kali adalah jumlah logaritma faktor-faktornya selama semuanya positif.
- **Notasi:** Fungsi contoh ditulis y = (x + 1)^2 (x + 2)^3, logaritmanya ditulis ln y = 2 ln(x + 1) + 3 ln(x + 2), dan turunan logaritmanya ditulis y'/y = 2/(x + 1) + 3/(x + 2).
- **Persamaan atau metode:** Pertama ambil logaritma menjadi ln y = 2 ln(x + 1) + 3 ln(x + 2), lalu turunkan suku demi suku menjadi y'/y = 2/(x + 1) + 3/(x + 2), kemudian nilai pada x = 0 diperoleh y'/y = 3,5 dan y(0) = 8 sehingga y'(0) = 28.
- **Asumsi dan batas:** Semua faktor dianggap positif pada titik yang dinilai; tidak ada materi yang didelegasikan dari subbab hasil kali rumit ini.
- **Contoh penerapan:** Contoh pertama: y = (x + 1)^2 (x + 2)^3 pada domain x > 0 memberi y'(0) = 28 lewat tiga langkah logaritmik; contoh kedua: y = (x + 3)/(x + 1) pada domain yang sama memberi turunan logaritma 1/(x + 3) − 1/(x + 1) yang pada x = 0 bernilai −2/3, dan perubahan kali menjadi tambah itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca mengambil logaritma hanya pada sebagian faktor sehingga faktor lain tertinggal dari jumlah logaritma; pembaca menurunkan pangkat pada logaritma seolah pangkat itu ikut diturunkan sebagai pengali x
- **Keterkaitan:** Pemilihan teknik ini dibandingkan aturan langsung pada Subbab D di bab ini, sedangkan aturan hasil kali yang menjadi pembandingnya dibangun pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>D. Memilih antara aturan langsung dan diferensiasi logaritmik</strong></summary>

**Catatan:** Pembaca mampu memutuskan kapan diferensiasi logaritmik lebih hemat daripada aturan hasil kali dan hasil bagi langsung, dengan membaca banyak faktor dan adanya pangkat peubah pada bentuk fungsi. Yang digarap di sini pembandingan dua jalan pada fungsi yang sama, tolok ukur kepraktisan berdasarkan banyak faktor berpangkat, dan keadaan wajib logaritmik bila pangkatnya memuat peubah.

**Brief:**
- **Tujuan:** Pembaca mampu memutuskan kapan diferensiasi logaritmik lebih hemat daripada aturan hasil kali dan hasil bagi langsung, dengan membaca banyak faktor dan adanya pangkat peubah pada bentuk fungsi.
- **Cakupan:** Pembandingan dua jalan pada fungsi yang sama, tolok ukur kepraktisan berdasarkan banyak faktor berpangkat, dan keadaan wajib logaritmik bila pangkatnya memuat peubah.
- **Kedalaman:** Keputusan dilatih pada dua keluarga bentuk; peta keputusan yang lebih umum menjadi bagian strategi yang didefinisikan pada Bab 16 buku ini.
- **Istilah dan definisi:** Jalan langsung adalah penurunan dengan aturan hasil kali atau hasil bagi tanpa logaritma; jalan logaritmik adalah penurunan lewat logaritma alami yang mengubah kali dan bagi menjadi tambah dan kurang.
- **Notasi:** Fungsi pembanding ditulis y = (x + 1)^2 (x + 2)^3 untuk jalan logaritmik dan y = x^2 (x + 1) untuk jalan langsung yang masih pendek.
- **Persamaan atau metode:** Pertama hitung banyak faktor berpangkat pada bentuknya dan periksa apakah pangkat memuat x, lalu pilih jalan logaritmik bila faktor ≥ 3 atau pangkatnya peubah, kemudian kerjakan fungsi terpilih dengan jalan itu sampai diperoleh y' = y dikali turunan logaritmanya dan catat pilihan jalannya = logaritmik atau langsung sesuai pemeriksaan tadi.
- **Asumsi dan batas:** Perbandingan menganggap semua faktor positif pada daerah kerja; tidak ada materi yang didelegasikan dari subbab pembanding jalan ini.
- **Contoh penerapan:** Contoh pertama: y = x^x pada domain x > 0 wajib memakai jalan logaritmik karena pangkatnya peubah; contoh kedua: y = x^2 (x + 1) pada domain yang sama lebih cepat diturunkan langsung menjadi 3x^2 + 2x, dan tolok ukur pemilihan itu berlaku pada kedua bentuk.
- **Kesalahan umum:** Pembaca memakai diferensiasi logaritmik untuk dua faktor sederhana sehingga langkahnya lebih panjang dari jalan langsung; pembaca mencoba jalan langsung pada pangkat peubah dan memperoleh jawaban yang kehilangan suku
- **Keterkaitan:** Teknik logaritmiknya sendiri dibangun pada Subbab B di bab ini, sedangkan keterampilan membaca struktur terluar sebuah bentuk dari luar ke dalam dilatih pada Buku 02 Bab 11.

</details>

<details>
<summary><strong>E. Kasus batas: basis yang tidak positif pada fungsi berpangkat peubah</strong></summary>

**Catatan:** Pembaca mampu menjelaskan mengapa fungsi berpangkat peubah dengan basis tidak positif tidak membentuk fungsi real yang kontinu, sehingga diferensiasi logaritmik tidak berlaku di sana. Bahannya kasus batas basis negatif dan basis nol pada fungsi berpangkat peubah, kegagalan logaritma alami untuk basis tidak positif, dan pembatasan domain x > 0 sebagai syarat teknik ini.

**Brief:**
- **Tujuan:** Pembaca mampu menjelaskan mengapa fungsi berpangkat peubah dengan basis tidak positif tidak membentuk fungsi real yang kontinu, sehingga diferensiasi logaritmik tidak berlaku di sana.
- **Cakupan:** Kasus batas basis negatif dan basis nol pada fungsi berpangkat peubah, kegagalan logaritma alami untuk basis tidak positif, dan pembatasan domain x > 0 sebagai syarat teknik ini.
- **Kedalaman:** Kasus dinyatakan sebagai batas keberlakuan; pembahasan nilai pada titik negatif terpisah yang kebetulan terdefinisi tidak dikerjakan di sini.
- **Istilah dan definisi:** Basis tidak positif adalah basis yang negatif atau nol; daerah keberlakuan teknik adalah himpunan titik tempat fungsi positif dan logaritma alaminya terdefinisi.
- **Notasi:** Fungsi contoh ditulis y = x^x dengan syarat x > 0, bentuk terlarangnya ditulis (−2)^x yang tidak terdefinisi sebagai fungsi real kontinu, dan syarat logaritma ditulis basis > 0.
- **Persamaan atau metode:** Pertama periksa tanda basis pada daerah yang diminta dan temukan basis ≤ 0 di sana, lalu periksa langkah pembuka ln y = pangkat dikali ln basis dan temukan ln basis tidak terdefinisi, kemudian simpulkan teknik berhenti dan domain dibatasi pada basis > 0.
- **Asumsi dan batas:** Seluruh teknik bab ini memakai logaritma bilangan positif; tidak ada materi yang didelegasikan dari subbab kasus batas basis ini.
- **Contoh penerapan:** Contoh pertama: y = x^x pada domain x > 0 sah diturunkan logaritmik, tetapi perpanjangan ke x = −1 tidak membentuk fungsi real di sekitarnya; contoh kedua: y = (x − 3)^(x) pada domain x > 3 baru sah sesudah basisnya positif, dan syarat tanda basis itu berlaku pada semua fungsi berpangkat peubah.
- **Kesalahan umum:** Pembaca mengambil logaritma basis negatif dan melanjutkan hitungan seolah hasilnya bilangan real; pembaca menganggap titik negatif yang kebetulan terdefinisi cukup untuk menyatakan turunan di sekitarnya
- **Keterkaitan:** Pembatasan domain ini menjadi satu pemeriksaan yang didefinisikan pada Bab 14 buku ini untuk fungsi sepotong, sedangkan sifat logaritma pada bilangan positif ditetapkan pada Buku 01 Bab 17.

</details>

</details>

<details>
<summary><strong>Bab 12: Keterdiferensialan dan kekontinuan: turunan sepihak dan garis singgung tegak</strong></summary>

**Batas bab:** Klasifikasi diskontinuitas dan kekontinuan satu titik sudah tuntas di Buku 03 Bab 9 dan Buku 03 Bab 10; telaah di sini berhenti pada ada atau tidak adanya turunan, bukan pada jenis diskontinuitasnya

**Catatan:** Syarat sebuah fungsi memiliki turunan pada satu titik ditelaah lewat turunan sepihak dari kiri dan kanan, dan dibuktikan bahwa keterdiferensialan mengharuskan kekontinuan, bukan sebaliknya, dan pembaca dilatih memeriksa ketakterturunan dengan urutan tetap dan membedakan titik sudut, titik balik tajam, dan garis singgung tegak, dan kasus batasnya adalah fungsi yang terturunkan pada satu titik tetapi fungsi turunannya berosilasi di sekitar titik itu.

<details>
<summary><strong>A. Terturunkan pada satu titik mengharuskan kontinu di titik itu</strong></summary>

**Catatan:** Pembaca mampu membuktikan secara ringkas bahwa fungsi yang terturunkan pada satu titik pasti kontinu pada titik itu, dan memberikan contoh bahwa kebalikannya tidak berlaku. Bahannya pembuktian terturunkan mengharuskan kontinu lewat penulisan selisih fungsi sebagai hasil bagi beda hingga kali h, dan contoh penyangkal kebalikannya yaitu fungsi nilai mutlak pada titik sudutnya.

**Brief:**
- **Tujuan:** Pembaca mampu membuktikan secara ringkas bahwa fungsi yang terturunkan pada satu titik pasti kontinu pada titik itu, dan memberikan contoh bahwa kebalikannya tidak berlaku.
- **Cakupan:** Pembuktian terturunkan mengharuskan kontinu lewat penulisan selisih fungsi sebagai hasil bagi beda hingga kali h, dan contoh penyangkal kebalikannya yaitu fungsi nilai mutlak pada titik sudutnya.
- **Kedalaman:** Pembuktian ditulis penuh dalam bentuk ringkas; syarat kekontinuan yang dipakai adalah kekontinuan satu titik dari Buku 03.
- **Istilah dan definisi:** Keterdiferensialan adalah keberadaan turunan pada satu titik; kekontinuan pada satu titik berarti limit fungsi di titik itu sama dengan nilai fungsinya di sana.
- **Notasi:** Selisih fungsi ditulis f(a + h) − f(a) = ((f(a + h) − f(a)) / h) · h, dan kesimpulannya ditulis limit f(a + h) = f(a) saat h menuju 0.
- **Persamaan atau metode:** Pertama tulis f(a + h) − f(a) = hasil bagi beda hingga dikali h, lalu ambil limit kedua ruas saat h menuju 0 sehingga ruas kanan menjadi f'(a) · 0 = 0, kemudian simpulkan limit f(a + h) = f(a) yang berarti f kontinu di a.
- **Asumsi dan batas:** Pembuktian menuntut turunan pada titik itu ada dan hingga; pengertian kekontinuan satu titik tidak dibahas di sini karena tuntas di: Buku 03 Bab 9.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 pada domain semua bilangan real terturunkan dan kontinu di x = 2 sesuai teorema ini; contoh kedua: f(x) = |x| pada titik x = 0 kontinu tetapi tidak terturunkan, dan arah implikasi satu arah itu berlaku pada kedua contoh.
- **Kesalahan umum:** Pembaca membalik teorema dan menyimpulkan fungsi kontinu pasti terturunkan; pembaca menganggap contoh nilai mutlak menyangkal teorema padahal ia menyangkal kebalikannya
- **Keterkaitan:** Alat pemeriksaan arah sebaliknya, yaitu turunan sepihak, dibangun pada Subbab B di bab ini, sedangkan kekontinuan satu titik yang menjadi bahannya ditetapkan pada Buku 03 Bab 9.

</details>

<details>
<summary><strong>B. Turunan sepihak dari kiri dan dari kanan</strong></summary>

**Catatan:** Pembaca mampu menghitung turunan sepihak dari kiri dan dari kanan pada satu titik dan memakai kesamaannya sebagai syarat keberadaan turunan pada titik itu. Adapun bahan yang digarapnya definisi turunan sepihak dengan h menuju nol dari satu arah, syarat turunan ada bila kedua turunan sepihak sama, dan penerapan pada fungsi nilai mutlak serta fungsi sepotong.

**Brief:**
- **Tujuan:** Pembaca mampu menghitung turunan sepihak dari kiri dan dari kanan pada satu titik dan memakai kesamaannya sebagai syarat keberadaan turunan pada titik itu.
- **Cakupan:** Definisi turunan sepihak dengan h menuju nol dari satu arah, syarat turunan ada bila kedua turunan sepihak sama, dan penerapan pada fungsi nilai mutlak serta fungsi sepotong.
- **Kedalaman:** Turunan sepihak dipakai sebagai alat periksa; hubungannya dengan limit satu sisi fungsi dianggap sudah dikenal dari Buku 03.
- **Istilah dan definisi:** Turunan sepihak kiri adalah limit hasil bagi beda hingga dengan h negatif yang menuju nol; turunan sepihak kanan adalah limit yang sama dengan h positif.
- **Notasi:** Turunan sepihak ditulis f'(a−) untuk arah kiri dan f'(a+) untuk arah kanan, dan syarat keberadaan turunan ditulis f'(a−) = f'(a+).
- **Persamaan atau metode:** Pertama hitung limit sepihak kiri (f(a + h) − f(a)) / h untuk h < 0 dan diperoleh f'(a−), lalu hitung limit sepihak kanan untuk h > 0 dan diperoleh f'(a+), kemudian bandingkan keduanya dan simpulkan turunan ada hanya bila f'(a−) = f'(a+).
- **Asumsi dan batas:** Fungsi wajib terdefinisi pada kedua sisi titik kecuali bila domainnya sepihak; pengertian limit satu sisi tidak dibahas di sini karena tuntas di: Buku 03 Bab 3.
- **Contoh penerapan:** Contoh pertama: f(x) = |x| pada domain semua bilangan real mempunyai f'(0−) = −1 dan f'(0+) = 1 sehingga tidak terturunkan di 0; contoh kedua: f(x) = x^2 pada titik x = 1 mempunyai kedua turunan sepihak 2, dan kesamaan sepihak itu berlaku sebagai syaratnya.
- **Kesalahan umum:** Pembaca hanya menghitung satu arah lalu menyatakan turunan ada dari kemiringan sepihak itu; pembaca menyamakan turunan sepihak dengan nilai fungsi sepihak yang merupakan gagasan berbeda
- **Keterkaitan:** Dua keadaan sepihak yang tidak sama digolongkan bentuknya pada Subbab C di bab ini, sedangkan kasus titik sudut pertamanya sudah muncul pada Buku 04 Bab 1.

</details>

<details>
<summary><strong>C. Garis singgung tegak dan titik balik tajam</strong></summary>

**Catatan:** Pembaca mampu membedakan tiga bentuk ketakterturunan pada satu titik, yaitu titik sudut dengan kemiringan sepihak hingga yang berbeda, garis singgung tegak, dan titik balik tajam. Yang digarap di sini titik sudut pada fungsi nilai mutlak, garis singgung tegak pada akar pangkat tiga dan fungsi pangkat dua pertiga, serta titik balik tajam yang kedua kemiringan sepihaknya tak hingga berlawanan tanda.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan tiga bentuk ketakterturunan pada satu titik, yaitu titik sudut dengan kemiringan sepihak hingga yang berbeda, garis singgung tegak, dan titik balik tajam.
- **Cakupan:** Titik sudut pada fungsi nilai mutlak, garis singgung tegak pada akar pangkat tiga dan fungsi pangkat dua pertiga, serta titik balik tajam yang kedua kemiringan sepihaknya tak hingga berlawanan tanda.
- **Kedalaman:** Ketiga bentuk dibedakan dari perilaku kemiringan sepihaknya; pemeriksaan berurutan untuk memutuskan bentuknya disusun pada Subbab D di bab ini.
- **Istilah dan definisi:** Titik balik tajam atau cusp adalah titik tempat kurva berbalik arah dengan kemiringan sepihak tak hingga yang berlawanan tanda; garis singgung tegak adalah garis vertikal tempat kemiringan membesar tanpa batas dengan tanda sama.
- **Notasi:** Contoh sudut ditulis f(x) = |x| di x = 0, contoh tegak ditulis f(x) = x^(1/3) di x = 0, dan contoh titik balik ditulis f(x) = x^(2/3) di x = 0.
- **Persamaan atau metode:** Pertama hitung kemiringan sepihak kiri dan kanan pada titik itu, lalu golongkan hasilnya: f'(a−) = f'(a+) yang hingga berarti terturunkan, kedua hingga tetapi f'(a−) ≠ f'(a+) berarti titik sudut, kedua membesar setanda berarti garis singgung tegak, dan kedua membesar berlawanan tanda berarti titik balik tajam, dengan patokan bahwa nilai gabungan = f'(a) hanya ada pada golongan pertama dan kemiringan patokan = nilai sepihak itu sendiri.
- **Asumsi dan batas:** Penggolongan memakai kemiringan sepihak, bukan bentuk gambar semata; tidak ada materi yang didelegasikan dari subbab penggolongan bentuk ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^(1/3) pada domain semua bilangan real mempunyai garis singgung tegak di x = 0 karena kemiringan sepihaknya sama-sama membesar positif; contoh kedua: f(x) = x^(2/3) pada titik x = 0 mempunyai titik balik tajam karena kemiringan kirinya membesar negatif dan kanannya positif, dan penggolongan sepihak itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menyebut semua titik berturunan tak hingga sebagai garis singgung tegak tanpa memeriksa tanda kedua arah; pembaca menggolongkan titik sudut sebagai diskontinu padahal fungsinya kontinu di sana
- **Keterkaitan:** Penggolongan ini dipakai dalam urutan pemeriksaan pada Subbab D di bab ini, sedangkan klasifikasi diskontinuitas yang berbeda darinya ditetapkan pada Buku 03 Bab 10.

</details>

<details>
<summary><strong>D. Pemeriksaan berurutan untuk ketakterturunan sebuah fungsi</strong></summary>

**Catatan:** Pembaca mampu memeriksa ketakterturunan sebuah fungsi dengan urutan tetap: memeriksa nilai fungsi, memeriksa kekontinuan, lalu membandingkan turunan sepihak, dan melaporkan golongan kesimpulannya. Bahannya urutan pemeriksaan tiga langkah untuk ketakterturunan, penerapan pada fungsi sepotong yang sambungannya diperiksa, dan penulisan kesimpulan yang menyebut langkah tempat kegagalan terjadi.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa ketakterturunan sebuah fungsi dengan urutan tetap: memeriksa nilai fungsi, memeriksa kekontinuan, lalu membandingkan turunan sepihak, dan melaporkan golongan kesimpulannya.
- **Cakupan:** Urutan pemeriksaan tiga langkah untuk ketakterturunan, penerapan pada fungsi sepotong yang sambungannya diperiksa, dan penulisan kesimpulan yang menyebut langkah tempat kegagalan terjadi.
- **Kedalaman:** Urutan dipakai pada fungsi sepotong dan nilai mutlak; fungsi dengan osilasi turunan menjadi kasus batas Subbab E di bab ini.
- **Istilah dan definisi:** Pemeriksaan berurutan adalah tata cara memeriksa syarat turunan dari yang paling dasar, yaitu keberadaan nilai fungsi, kekontinuan, kemudian kesamaan turunan sepihak.
- **Notasi:** Langkahnya ditulis (1) f(a) terdefinisi, (2) limit f(x) = f(a) saat x menuju a, dan (3) f'(a−) = f'(a+) sebagai syarat terakhir.
- **Persamaan atau metode:** Pertama periksa f(a) ada dan hitung limitnya untuk memastikan limit = f(a), lalu hitung turunan sepihak kiri dan kanan pada titik itu, kemudian simpulkan terturunkan hanya bila ketiga langkah lolos dan golongkan kegagalannya menurut langkah yang berhenti.
- **Asumsi dan batas:** Urutan ini memeriksa satu titik pada satu waktu; tidak ada materi yang didelegasikan dari subbab tata cara pemeriksaan ini.
- **Contoh penerapan:** Contoh pertama: fungsi sepotong f(x) = x^2 untuk x ≤ 1 dan 2x − 1 untuk x > 1 pada domain semua bilangan real lolos ketiga langkah di x = 1 karena nilai, limit, dan kedua kemiringannya sama; contoh kedua: fungsi yang cabangnya x^2 dan 2x pada titik yang sama berhenti di langkah kekontinuan, dan urutan yang sama berlaku pada keduanya.
- **Kesalahan umum:** Pembaca langsung menghitung turunan cabang tanpa memeriksa nilai dan kekontinuan titik sambung lebih dulu; pembaca melaporkan tidak terturunkan tanpa menyebut langkah tempat pemeriksaan berhenti
- **Keterkaitan:** Urutan ini dipakai untuk menurunkan fungsi sepotong yang didefinisikan pada Bab 14 buku ini, sedangkan syarat titik sambungnya dirumuskan dari kekontinuan pada Buku 03 Bab 9.

</details>

<details>
<summary><strong>E. Kasus batas: fungsi kontinu yang turunannya berosilasi di dekat satu titik</strong></summary>

**Catatan:** Pembaca mampu menunjukkan fungsi yang terturunkan pada satu titik tetapi fungsi turunannya tidak kontinu pada titik itu, lewat fungsi x kuadrat kali sinus satu per x. Adapun bahan yang digarapnya kasus batas fungsi x^2 sin(1/x) yang dilengkapi nilai nol pada titik asal, perhitungan turunan di titik asal dari definisi, dan osilasi turunan di sekitar titik itu.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan fungsi yang terturunkan pada satu titik tetapi fungsi turunannya tidak kontinu pada titik itu, lewat fungsi x kuadrat kali sinus satu per x.
- **Cakupan:** Kasus batas fungsi x^2 sin(1/x) yang dilengkapi nilai nol pada titik asal, perhitungan turunan di titik asal dari definisi, dan osilasi turunan di sekitar titik itu.
- **Kedalaman:** Kasus ini menandai batas telaah: turunan dapat ada tanpa fungsi turunan kontinu, dan keadaan itu cukup ditunjukkan, bukan digolongkan lebih jauh.
- **Istilah dan definisi:** Fungsi turunan tidak kontinu berarti turunan ada pada titik itu tetapi limit fungsi turunan dari sekitarnya tidak sama dengan nilai turunan pada titiknya; osilasi adalah perilaku berayun yang tidak mengumpul ke satu nilai.
- **Notasi:** Fungsi contoh ditulis f(x) = x^2 sin(1/x) untuk x ≠ 0 dan f(0) = 0, turunannya pada titik asal ditulis f'(0) = 0, dan turunan di titik lain memuat suku cos(1/x) yang berosilasi.
- **Persamaan atau metode:** Pertama susun hasil bagi beda hingga pada titik asal menjadi h sin(1/h), lalu apit nilainya di antara −|h| dan |h| sehingga limitnya = 0 dan diperoleh f'(0) = 0, kemudian turunkan untuk x ≠ 0 menjadi f'(x) = 2x sin(1/x) − cos(1/x) dan temukan suku cos(1/x) yang tidak mempunyai limit saat x menuju 0.
- **Asumsi dan batas:** Pengapitan memakai fakta sinus terbatas antara −1 dan 1; teorema apit sebagai alat limit tidak dibahas di sini karena tuntas di: Buku 03 Bab 6.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 sin(1/x) dengan f(0) = 0 pada domain semua bilangan real terturunkan di 0 dengan f'(0) = 0 tetapi f' tidak kontinu di sana; contoh kedua: f(x) = x sin(1/x) dengan pelengkap yang sama bahkan tidak terturunkan di 0, dan perbedaan pangkat pengapit itu berlaku pada kedua contoh.
- **Kesalahan umum:** Pembaca menyimpulkan turunan selalu kontinu karena fungsi asal terturunkan di titik itu; pembaca menghitung turunan di titik asal dengan rumus turunan titik lain lalu mengambil limitnya
- **Keterkaitan:** Kasus ini melengkapi penggolongan pada Subbab C di bab ini sebagai batas telaah keterdiferensialan, sedangkan teorema apit yang menjadi alatnya ditetapkan pada Buku 03 Bab 6.

</details>

</details>

<details>
<summary><strong>Bab 13: Diferensial dan aproksimasi linear</strong></summary>

**Batas bab:** Pembahasan galat berhenti pada perbandingan taksiran dengan nilai sebenarnya; rumus galat sisa dan deret pangkat bukan milik buku ini dan tidak digarap di sini sama sekali

**Catatan:** Turunan pada satu titik dipakai sebagai laju linear setempat dengan diferensial sebagai perubahan linear pendekatan dan aproksimasi linear untuk menaksir nilai fungsi di dekat titik yang diketahui, sehingga pembaca dapat menaksir nilai akar dan pangkat tanpa kalkulator serta menyatakan arah taksiran dan besar galat pendekatannya, dengan kasus batas pada pemakaian jauh dari titik pusatnya tempat galatnya tumbuh lebih cepat daripada jaraknya, sedangkan sisa berorde tinggi, deret Taylor, dan galat algoritme tidak masuk karena menjadi milik Buku 08, Buku 31, Buku 32, dan Buku 33.

<details>
<summary><strong>A. Diferensial sebagai perubahan linear pendekatan</strong></summary>

**Catatan:** Pembaca mampu menyatakan diferensial dy sebagai perubahan linear pendekatan yang sebanding dengan perubahan masukan dx, dan membedakannya dari perubahan sebenarnya fungsi. Adapun bahan yang digarapnya diferensial dy = f'(x) dx, perubahan sebenarnya Δy, dan hubungan keduanya yang menyimpang sebesar galat yang mengecil lebih cepat daripada dx.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan diferensial dy sebagai perubahan linear pendekatan yang sebanding dengan perubahan masukan dx, dan membedakannya dari perubahan sebenarnya fungsi.
- **Cakupan:** Diferensial dy = f'(x) dx, perubahan sebenarnya Δy, dan hubungan keduanya yang menyimpang sebesar galat yang mengecil lebih cepat daripada dx.
- **Kedalaman:** Gagasan diferensial ditetapkan; pemakaiannya untuk menaksir nilai fungsi dikerjakan pada Subbab B di bab ini sebagai aproksimasi linear.
- **Istilah dan definisi:** Diferensial dy adalah perubahan yang diramalkan garis singgung bila masukan berubah sebesar dx; perubahan sebenarnya Δy adalah selisih nilai fungsi sesudah dan sebelum perubahan itu.
- **Notasi:** Perubahan masukan ditulis dx atau Δx, diferensialnya ditulis dy = f'(x) dx, dan perubahan sebenarnya ditulis Δy = f(x + dx) − f(x).
- **Persamaan atau metode:** Pertama hitung turunan f'(x) pada titik kerja, lalu kalikan dengan perubahan masukan menjadi dy = f'(x) dx, kemudian bandingkan dengan perubahan sebenarnya Δy = f(x + dx) − f(x) untuk melihat selisih keduanya.
- **Asumsi dan batas:** Perubahan masukan dianggap kecil terhadap skala lengkung fungsi; tidak ada materi yang didelegasikan dari subbab pembuka diferensial ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 pada domain semua bilangan real di x = 3 dengan dx = 0,1 memberi dy = 6 · 0,1 = 0,6 sedangkan Δy = 0,61; contoh kedua: pada x = 1 dengan dx yang sama diperoleh dy = 0,2 dan Δy = 0,21, dan kedekatan dy dengan Δy itu berlaku untuk perubahan kecil.
- **Kesalahan umum:** Pembaca menyamakan dy dengan Δy dan melaporkan ramalan garis singgung sebagai perubahan sebenarnya; pembaca memakai dx besar lalu heran galatnya tidak lagi kecil
- **Keterkaitan:** Diferensial ini menjadi rumus aproksimasi linear pada Subbab B di bab ini, sedangkan garis singgung yang menjadi sumbernya dibangun pada Buku 04 Bab 4.

</details>

<details>
<summary><strong>B. Aproksimasi linear di sekitar satu titik</strong></summary>

**Catatan:** Pembaca mampu menyusun aproksimasi linear sebuah fungsi di sekitar satu titik dan memakainya untuk menaksir nilai fungsi pada titik dekat yang sulit dihitung langsung. Yang digarap di sini rumus aproksimasi linear L(x) = f(a) + f'(a)(x − a), pemilihan titik pusat a yang nilainya diketahui, dan penaksiran nilai akar serta pangkat di sekitar titik itu.

**Brief:**
- **Tujuan:** Pembaca mampu menyusun aproksimasi linear sebuah fungsi di sekitar satu titik dan memakainya untuk menaksir nilai fungsi pada titik dekat yang sulit dihitung langsung.
- **Cakupan:** Rumus aproksimasi linear L(x) = f(a) + f'(a)(x − a), pemilihan titik pusat a yang nilainya diketahui, dan penaksiran nilai akar serta pangkat di sekitar titik itu.
- **Kedalaman:** Aproksimasi dipakai pada jarak dekat dari titik pusat; penilaian seberapa jauh ia masih layak menjadi pekerjaan Subbab E di bab ini.
- **Istilah dan definisi:** Aproksimasi linear adalah pemakaian persamaan garis singgung pada titik pusat sebagai pengganti fungsi untuk nilai masukan di dekatnya; titik pusat adalah titik tempat nilai dan turunan fungsi diketahui tepat.
- **Notasi:** Aproksimasinya ditulis L(x) = f(a) + f'(a)(x − a), titik pusatnya ditulis a, dan hasil taksirannya dibaca L(x) ≈ f(x) untuk x dekat a.
- **Persamaan atau metode:** Pertama pilih titik pusat a = 4 untuk menaksir √4,04 karena f(4) = 2 diketahui, lalu hitung f'(4) = 1/4 dan susun L(x) = 2 + (1/4)(x − 4), kemudian nilai pada x = 4,04 diperoleh taksiran = 2,01.
- **Asumsi dan batas:** Titik yang ditaksir wajib dekat dengan titik pusat; rumus galat sisa yang mengukur ketepatan secara teoritis tidak dibahas di sini karena tuntas di: buku lanjutan tentang deret pangkat yang berada di luar Kluster 1 ini.
- **Contoh penerapan:** Contoh pertama: √4,04 pada domain x > 0 ditaksir 2,01 dengan nilai sebenarnya 2,00998; contoh kedua: (1,02)^5 pada domain semua bilangan real ditaksir 1 + 5 · 0,02 = 1,1 dengan nilai sebenarnya 1,10408, dan kedekatan titik taksir dengan pusat itu berlaku sebagai syarat keduanya.
- **Kesalahan umum:** Pembaca memilih titik pusat yang nilai fungsinya sendiri tidak diketahui tepat sehingga taksiran kehilangan pijakan; pembaca memakai aproksimasi untuk titik yang jauh dan melaporkan hasilnya seolah tetap teliti
- **Keterkaitan:** Arah dan besar selisih taksiran ini diperiksa pada Subbab C di bab ini, sedangkan turunan akar yang menjadi bahannya dihitung pada Buku 04 Bab 2.

</details>

<details>
<summary><strong>C. Galat aproksimasi dan arah taksirannya</strong></summary>

**Catatan:** Pembaca mampu menyatakan galat aproksimasi linear sebagai selisih taksiran dengan nilai sebenarnya dan menentukan arah taksiran dari bentuk lengkung fungsi di sekitar titik pusat. Bahannya galat aproksimasi sebagai nilai sebenarnya dikurangi taksiran, taksiran berlebih pada fungsi cekung ke bawah, dan taksiran kurang pada fungsi cekung ke atas di sekitar titik pusat.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan galat aproksimasi linear sebagai selisih taksiran dengan nilai sebenarnya dan menentukan arah taksiran dari bentuk lengkung fungsi di sekitar titik pusat.
- **Cakupan:** Galat aproksimasi sebagai nilai sebenarnya dikurangi taksiran, taksiran berlebih pada fungsi cekung ke bawah, dan taksiran kurang pada fungsi cekung ke atas di sekitar titik pusat.
- **Kedalaman:** Arah taksiran dibaca dari posisi kurva terhadap garis singgungnya; pembuktian umum lewat turunan kedua hanya disinggung dan menjadi milik Buku 06.
- **Istilah dan definisi:** Galat aproksimasi adalah selisih antara nilai sebenarnya dan nilai taksiran; taksiran berlebih berarti garis singgung meramalkan nilai yang lebih besar daripada nilai fungsi sebenarnya.
- **Notasi:** Galatnya ditulis galat = f(x) − L(x), taksiran berlebih ditandai galat < 0, dan taksiran kurang ditandai galat > 0.
- **Persamaan atau metode:** Pertama hitung taksiran L(x) = f(a) + f'(a)(x − a), lalu hitung nilai sebenarnya f(x) pada titik yang sama bila tersedia, kemudian kurangkan keduanya menjadi galat = f(x) − L(x) dan baca tandanya untuk menyatakan arah taksiran.
- **Asumsi dan batas:** Penentuan arah memakai bentuk lengkung setempat; analisis kecekungan secara umum tidak dibahas di sini karena tuntas di: Buku 06 Bab 12 pada kecekungan.
- **Contoh penerapan:** Contoh pertama: taksiran √4,04 = 2,01 pada domain x > 0 berlebih karena nilai sebenarnya 2,00998 dan galatnya sekitar −0,00002; contoh kedua: taksiran (1,02)^5 = 1,1 berkekurangan karena nilai sebenarnya 1,10408, dan tanda galat yang berlawanan itu berlaku sesuai lengkung fungsinya.
- **Kesalahan umum:** Pembaca melaporkan galat tanpa tanda sehingga arah taksiran hilang dari jawaban; pembaca menganggap galat kecil pada satu jarak menjamin galat kecil pada jarak yang lebih jauh
- **Keterkaitan:** Batas jarak pemakaian aproksimasi ini dibedah pada Subbab E di bab ini, sedangkan pembacaan lengkung kurva dari grafiknya dilatih pada Buku 02 Bab 6.

</details>

<details>
<summary><strong>D. Aproksimasi nilai akar dan pangkat tanpa kalkulator</strong></summary>

**Catatan:** Pembaca mampu menaksir nilai akar dan pangkat yang tidak bulat tanpa kalkulator dengan memilih pangkat bulat terdekat sebagai titik pusat aproksimasi linear. Adapun bahan yang digarapnya penaksiran akar kuadrat dan akar pangkat tiga dari bilangan dekat pangkat sempurna, pemilihan titik pusat dari pangkat bulat terdekat, dan perkiraan banyak angka benar hasil taksiran.

**Brief:**
- **Tujuan:** Pembaca mampu menaksir nilai akar dan pangkat yang tidak bulat tanpa kalkulator dengan memilih pangkat bulat terdekat sebagai titik pusat aproksimasi linear.
- **Cakupan:** Penaksiran akar kuadrat dan akar pangkat tiga dari bilangan dekat pangkat sempurna, pemilihan titik pusat dari pangkat bulat terdekat, dan perkiraan banyak angka benar hasil taksiran.
- **Kedalaman:** Latihan dibatasi pada akar dan pangkat sederhana; penaksiran fungsi transenden mengikuti pola yang sama dan tidak dilatih khusus di sini.
- **Istilah dan definisi:** Pangkat sempurna terdekat adalah pangkat bulat dari bilangan bulat yang paling dekat dengan bilangan yang ditaksir; titik pusat taksiran adalah pangkat sempurna itu beserta turunannya.
- **Notasi:** Taksiran akar ditulis √(a + h) ≈ √a + h / (2√a), taksiran pangkat ditulis (a + h)^n ≈ a^n + n a^(n−1) h, dan h adalah selisih kecil dari titik pusat.
- **Persamaan atau metode:** Pertama pilih pangkat sempurna terdekat a = 8 untuk menaksir akar pangkat tiga dari 8,12, lalu hitung turunan di pusat = 1 / (3 · 4) = 1/12, kemudian susun taksiran = 2 + (1/12)(0,12) = 2,01.
- **Asumsi dan batas:** Selisih h dari titik pusat wajib jauh lebih kecil daripada titik pusatnya; tidak ada materi yang didelegasikan dari subbab latihan taksiran ini.
- **Contoh penerapan:** Contoh pertama: akar pangkat tiga dari 8,12 pada domain bilangan positif ditaksir 2,01; contoh kedua: √9,18 ditaksir 3 + 0,18/6 = 3,03 dengan nilai sebenarnya sekitar 3,0299, dan pemilihan pangkat sempurna terdekat itu berlaku pada kedua taksiran.
- **Kesalahan umum:** Pembaca memilih titik pusat yang bukan pangkat sempurna sehingga nilai awalnya sendiri harus ditaksir lagi; pembaca membulatkan turunan titik pusat terlalu dini sehingga galat hitung menutupi galat aproksimasi
- **Keterkaitan:** Ketepatan taksiran ini menjadi tidak terkendali pada jarak jauh seperti dibedah pada Subbab E di bab ini, sedangkan turunan pangkat yang menjadi bahannya dibangun pada Buku 04 Bab 11.

</details>

<details>
<summary><strong>E. Kasus batas: aproksimasi yang dipakai jauh dari titik pusatnya</strong></summary>

**Catatan:** Pembaca mampu menunjukkan bagaimana aproksimasi linear memburuk bila dipakai jauh dari titik pusatnya, dengan membandingkan taksiran dan nilai sebenarnya pada jarak yang membesar. Yang digarap di sini kasus batas aproksimasi akar yang dipakai pada jarak besar dari pusatnya, pertumbuhan galat yang lebih cepat daripada jarak, dan kesimpulan bahwa aproksimasi linear adalah alat setempat.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan bagaimana aproksimasi linear memburuk bila dipakai jauh dari titik pusatnya, dengan membandingkan taksiran dan nilai sebenarnya pada jarak yang membesar.
- **Cakupan:** Kasus batas aproksimasi akar yang dipakai pada jarak besar dari pusatnya, pertumbuhan galat yang lebih cepat daripada jarak, dan kesimpulan bahwa aproksimasi linear adalah alat setempat.
- **Kedalaman:** Satu keluarga contoh dibedah pada beberapa jarak; rumus batas jarak yang aman tidak dirumuskan karena memerlukan galat sisa yang bukan milik buku ini.
- **Istilah dan definisi:** Alat setempat adalah pendekatan yang hanya dapat dipercaya pada lingkungan kecil titik pusatnya; pertumbuhan galat adalah membesarnya selisih taksiran dengan nilai sebenarnya saat jarak dari pusat bertambah.
- **Notasi:** Fungsi contoh ditulis f(x) = √x dengan titik pusat a = 4, taksirannya ditulis L(x) = 2 + (1/4)(x − 4), dan jaraknya ditulis |x − 4|.
- **Persamaan atau metode:** Pertama susun L(x) = 2 + (1/4)(x − 4) pada pusat 4, lalu nilai taksirannya pada x = 9 menjadi 3,25 sedangkan nilai sebenarnya = 3, kemudian hitung galat = 3 − 3,25 = −0,25 dan simpulkan taksirannya sudah tidak layak pada jarak itu.
- **Asumsi dan batas:** Perbandingan memakai nilai sebenarnya yang kebetulan diketahui; tidak ada materi yang didelegasikan dari subbab kasus batas aproksimasi ini.
- **Contoh penerapan:** Contoh pertama: taksiran √9 dari pusat 4 pada domain x > 0 adalah 3,25 berbanding nilai sebenarnya 3 sehingga meleset 0,25; contoh kedua: taksiran √4,04 dari pusat yang sama hanya meleset sekitar 0,00002, dan perbedaan jarak kedua titik dari pusat itu berlaku sebagai penyebabnya.
- **Kesalahan umum:** Pembaca memperpanjang garis singgung ke titik jauh karena rumusnya tetap dapat dihitung; pembaca menyalahkan pemilihan titik pusat padahal penyebabnya adalah jarak pemakaian yang terlalu jauh
- **Keterkaitan:** Batas setempat ini melengkapi syarat pemakaian pada Subbab B di bab ini, sedangkan garis singgung yang diperpanjang itu dibangun pada Buku 04 Bab 4.

</details>

</details>

<details>
<summary><strong>Bab 14: Menurunkan fungsi sepotong dan fungsi nilai mutlak</strong></summary>

**Batas bab:** Penggambaran grafik fungsi sepotong dan bentuk tangga sudah tuntas di Buku 02 Bab 5 dan Buku 02 Bab 6; di sini kedua bentuk itu diterima sebagai aturan dan hanya turunannya yang digarap

**Catatan:** Fungsi yang aturannya berubah antar-selang diturunkan cabang demi cabang, sedangkan titik sambungnya diperiksa tersendiri, dan fungsi nilai mutlak diturunkan lewat pembukaan tanda berdasarkan daerahnya, dan pembaca dilatih menyatakan syarat turunan di titik sambung serta menurunkan fungsi tangga dan fungsi lantai dengan menyebut titik tempat turunannya tidak ada, dan kasus batasnya adalah titik sambung yang kontinu tetapi turunannya meloncat.

<details>
<summary><strong>A. Turunan fungsi sepotong pada tiap cabang</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi sepotong pada tiap cabangnya dengan aturan yang berlaku pada cabang itu, sambil menandai titik sambung sebagai titik yang belum diputuskan turunannya. Yang digarap di sini turunan cabang demi cabang pada fungsi sepotong, penulisan turunan akhir sebagai fungsi sepotong pula, dan penundaan keputusan pada titik sambung sampai diperiksa tersendiri.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi sepotong pada tiap cabangnya dengan aturan yang berlaku pada cabang itu, sambil menandai titik sambung sebagai titik yang belum diputuskan turunannya.
- **Cakupan:** Turunan cabang demi cabang pada fungsi sepotong, penulisan turunan akhir sebagai fungsi sepotong pula, dan penundaan keputusan pada titik sambung sampai diperiksa tersendiri.
- **Kedalaman:** Cabang yang dikerjakan adalah polinomial dan akar; keputusan pada titik sambung dirumuskan syaratnya pada Subbab B di bab ini.
- **Istilah dan definisi:** Fungsi sepotong adalah fungsi yang aturannya berbeda pada selang-selang yang saling lepas; cabang adalah satu aturan beserta selang keberlakuannya.
- **Notasi:** Fungsi ditulis f(x) = x^2 untuk x < 2 dan 4x − 4 untuk x ≥ 2, turunannya ditulis f'(x) = 2x untuk x < 2 dan 4 untuk x > 2, dan titik sambungnya adalah x = 2.
- **Persamaan atau metode:** Pertama pisahkan fungsi menurut cabangnya, lalu turunkan aturan tiap cabang pada selang terbukanya sehingga f'(x) = 2x pada cabang pertama dan f'(x) = 4 pada cabang kedua, kemudian tulis hasil gabungannya sebagai fungsi sepotong dengan titik sambung x = 2 yang diberi tanda belum diputuskan.
- **Asumsi dan batas:** Tiap cabang dianggap terturunkan pada selang terbukanya; tidak ada materi yang didelegasikan dari subbab penurunan cabang ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 untuk x < 2 dan 4x − 4 untuk x ≥ 2 pada domain semua bilangan real berurunan 2x di kiri dan 4 di kanan titik sambung 2; contoh kedua: fungsi tangga yang konstan pada tiap selangnya berurunan 0 pada semua titik dalam selang, dan penurunan cabang demi cabang itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menurunkan kedua cabang lalu langsung menggabungkan titik sambung tanpa pemeriksaan apa pun; pembaca memakai aturan cabang kanan untuk titik yang berada pada daerah cabang kiri
- **Keterkaitan:** Keputusan pada titik yang ditandai itu dirumuskan pada Subbab B di bab ini, sedangkan aturan sepotong sebagai penyajian fungsi dibahas pada Buku 02 Bab 5.

</details>

<details>
<summary><strong>B. Syarat turunan di titik sambung dua cabang</strong></summary>

**Catatan:** Pembaca mampu menyatakan dan memakai syarat turunan di titik sambung dua cabang: fungsi harus kontinu di sana dan kedua turunan sepihak dari cabang-cabangnya harus sama. Bahannya syarat sambungan turunan yang terdiri atas kekontinuan dan kesamaan turunan sepihak, penerapannya pada titik sambung fungsi sepotong, dan penentuan nilai turunan di titik sambung.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan dan memakai syarat turunan di titik sambung dua cabang: fungsi harus kontinu di sana dan kedua turunan sepihak dari cabang-cabangnya harus sama.
- **Cakupan:** Syarat sambungan turunan yang terdiri atas kekontinuan dan kesamaan turunan sepihak, penerapannya pada titik sambung fungsi sepotong, dan penentuan nilai turunan di titik sambung.
- **Kedalaman:** Syarat dipakai untuk memutuskan satu titik sambung; urutan pemeriksaan umumnya sudah disusun pada Bab 12 buku ini dan dipakai, bukan disusun ulang.
- **Istilah dan definisi:** Titik sambung adalah titik perbatasan dua cabang yang termasuk pada salah satu cabang; turunan sepihak cabang adalah nilai turunan aturan cabang yang didekatkan ke titik sambung dari arah cabangnya.
- **Notasi:** Syaratnya ditulis limit f(x) = f(a) saat x menuju a dan f'(a−) = f'(a+), dan nilai turunan pada sambungan ditulis f'(a) sama dengan nilai sepihak yang sama itu.
- **Persamaan atau metode:** Pertama periksa nilai kedua cabang pada titik sambung dan pastikan f dari kiri = f dari kanan sehingga fungsi kontinu, lalu hitung turunan sepihak kiri dan kanan dari aturan cabangnya, kemudian simpulkan turunan ada di sana hanya bila f'(a−) = f'(a+) juga terpenuhi.
- **Asumsi dan batas:** Kedua cabang dianggap terturunkan sampai ke titik sambung dari arahnya masing-masing; tidak ada materi yang didelegasikan dari subbab syarat sambungan ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 untuk x < 2 dan 4x − 4 untuk x ≥ 2 pada domain semua bilangan real kontinu di 2 dengan nilai 4 dan kedua turunan sepihaknya 4 sehingga f'(2) = 4; contoh kedua: fungsi x^2 dan 3x − 2 pada titik 1 kontinu tetapi turunan sepihaknya 2 dan 3 sehingga tidak terturunkan di sana, dan kedua syarat itu berlaku berurutan.
- **Kesalahan umum:** Pembaca hanya memeriksa kekontinuan lalu menyatakan turunan ada di titik sambung; pembaca hanya menyamakan turunan cabang tanpa memeriksa nilai fungsi pada titik sambungnya
- **Keterkaitan:** Keadaan sambungan yang kontinu tetapi turunan meloncat dibedah pada Subbab E di bab ini, sedangkan urutan pemeriksaan umumnya disusun pada Buku 04 Bab 12.

</details>

<details>
<summary><strong>C. Turunan fungsi nilai mutlak berdasarkan daerah tandanya</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi nilai mutlak dari sebuah fungsi dengan membuka tanda berdasarkan daerah positif dan negatif fungsi dalamnya, lalu menentukan titik tempat turunan tidak ada. Adapun bahan yang digarapnya pembukaan tanda |g(x)| menjadi g(x) dan −g(x) berdasarkan tanda g, turunan pada tiap daerah, dan titik nol g sebagai titik yang memerlukan pemeriksaan sepihak.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi nilai mutlak dari sebuah fungsi dengan membuka tanda berdasarkan daerah positif dan negatif fungsi dalamnya, lalu menentukan titik tempat turunan tidak ada.
- **Cakupan:** Pembukaan tanda |g(x)| menjadi g(x) dan −g(x) berdasarkan tanda g, turunan pada tiap daerah, dan titik nol g sebagai titik yang memerlukan pemeriksaan sepihak.
- **Kedalaman:** Fungsi dalam yang dikerjakan adalah polinomial sederhana; pembukaan tanda pada komposisi yang lebih rumit mengikuti pola yang sama.
- **Istilah dan definisi:** Daerah tanda adalah selang tempat fungsi dalam bernilai positif atau negatif; titik nol fungsi dalam adalah titik peralihan daerah tanda yang menjadi calon titik tidak terturunkan.
- **Notasi:** Fungsi contoh ditulis f(x) = |x^2 − 1| dengan titik nol dalam x = 1 dan x = −1, turunannya ditulis f'(x) = 2x di luar selang dan −2x di dalam selang antara kedua nol itu.
- **Persamaan atau metode:** Pertama tentukan tanda x^2 − 1 pada tiap daerah dan buka mutlaknya menjadi x^2 − 1 atau 1 − x^2, lalu turunkan tiap bentuk menjadi 2x atau −2x, kemudian periksa titik nol x = 1 dan temukan kemiringan kiri = −2 serta kanan = 2 sehingga turunan tidak ada di sana.
- **Asumsi dan batas:** Fungsi dalam dianggap terturunkan pada daerahnya; grafik nilai mutlak sebagai gambar tidak dibahas di sini karena tuntas di: Buku 02 Bab 13.
- **Contoh penerapan:** Contoh pertama: f(x) = |x^2 − 1| pada domain semua bilangan real tidak terturunkan di x = 1 dan x = −1; contoh kedua: f(x) = |x − 3| pada titik x = 3 menunjukkan pola satu nol yang sama, dan pembukaan tanda berdasarkan daerah itu berlaku pada semua fungsi nilai mutlak.
- **Kesalahan umum:** Pembaca menurunkan nilai mutlak menjadi nilai mutlak turunan tanpa membuka tandanya lebih dulu; pembaca menyatakan turunan ada pada titik nol karena kedua cabang nilai fungsinya bertemu di sana
- **Keterkaitan:** Fungsi tangga yang sekeluarga dengan pembukaan daerah ini diturunkan pada Subbab D di bab ini, sedangkan titik sudut sebagai golongan dibahas pada Buku 04 Bab 12.

</details>

<details>
<summary><strong>D. Turunan fungsi tangga dan fungsi lantai</strong></summary>

**Catatan:** Pembaca mampu menyatakan turunan fungsi tangga dan fungsi lantai pada titik dalam tiap anak tangganya dan menjelaskan mengapa turunan tidak ada pada titik loncatan. Yang digarap di sini turunan nol pada bagian mendatar fungsi tangga, ketiadaan turunan pada titik loncatan karena fungsi tidak kontinu di sana, dan pembatasan kesimpulan pada titik dalam selang.

**Brief:**
- **Tujuan:** Pembaca mampu menyatakan turunan fungsi tangga dan fungsi lantai pada titik dalam tiap anak tangganya dan menjelaskan mengapa turunan tidak ada pada titik loncatan.
- **Cakupan:** Turunan nol pada bagian mendatar fungsi tangga, ketiadaan turunan pada titik loncatan karena fungsi tidak kontinu di sana, dan pembatasan kesimpulan pada titik dalam selang.
- **Kedalaman:** Kesimpulan diturunkan dari kekontinuan dan kemiringan cabang; penggambaran bentuk tangga dianggap sudah dikenal dari Buku 02.
- **Istilah dan definisi:** Fungsi tangga adalah fungsi sepotong yang tiap cabangnya konstan; titik loncatan adalah titik tempat nilai fungsi berubah mendadak dari satu konstanta ke konstanta lain.
- **Notasi:** Fungsi lantai ditulis f(x) = lantai(x) dengan turunan f'(x) = 0 untuk x bukan bilangan bulat, dan pada bilangan bulat ditulis f'(n) tidak ada.
- **Persamaan atau metode:** Pertama ambil titik dalam satu anak tangga dan hitung hasil bagi beda hingga dari fungsi konstan sehingga kemiringan = 0, lalu ambil titik loncatan dan periksa limit kiri serta kanan fungsi yang berbeda, kemudian simpulkan turunan tidak ada pada titik loncatan itu.
- **Asumsi dan batas:** Titik yang berurunan nol hanyalah titik dalam selang antarloncatan; pembacaan grafik tangga tidak dibahas di sini karena tuntas di: Buku 02 Bab 6.
- **Contoh penerapan:** Contoh pertama: fungsi lantai pada domain bilangan real berurunan 0 pada x = 2,5 dan tidak berurunan pada x = 3; contoh kedua: fungsi tangga yang nilainya 1 sampai x = 1 lalu 4 sesudahnya tidak terturunkan pada titik loncatan 1, dan pembedaan titik dalam dari titik loncatan itu berlaku pada semua fungsi tangga.
- **Kesalahan umum:** Pembaca menyatakan turunan fungsi tangga nol di semua titik termasuk titik loncatan; pembaca menyatakan turunan tidak ada pada titik dalam karena gambarnya berupa garis mendatar
- **Keterkaitan:** Kegagalan di titik loncatan ini kembali kepada syarat kekontinuan pada Bab 12 buku ini, sedangkan klasifikasi loncatan sebagai diskontinuitas ditetapkan pada Buku 03 Bab 10.

</details>

<details>
<summary><strong>E. Kasus batas: titik sambung yang kontinu tetapi turunannya meloncat</strong></summary>

**Catatan:** Pembaca mampu menganalisis titik sambung yang fungsinya kontinu tetapi turunannya meloncat, dan menyimpulkan ketakterturunan dari ketidakseimbangan turunan sepihak walaupun nilainya bertemu. Bahannya kasus batas sambungan kontinu berurutan meloncat pada fungsi x^2 dan 3x − 2 di titik satu, perbedaan titik sudut halus ini dari loncatan nilai, dan kesimpulan dari pemeriksaan sepihak.

**Brief:**
- **Tujuan:** Pembaca mampu menganalisis titik sambung yang fungsinya kontinu tetapi turunannya meloncat, dan menyimpulkan ketakterturunan dari ketidakseimbangan turunan sepihak walaupun nilainya bertemu.
- **Cakupan:** Kasus batas sambungan kontinu berurutan meloncat pada fungsi x^2 dan 3x − 2 di titik satu, perbedaan titik sudut halus ini dari loncatan nilai, dan kesimpulan dari pemeriksaan sepihak.
- **Kedalaman:** Satu titik dibedah tuntas; perbaikan cabang kedua supaya sambungan menjadi terturunkan disebut sebagai soal kebalikan dan tidak dikerjakan.
- **Istilah dan definisi:** Loncatan turunan adalah ketidakseimbangan nilai turunan sepihak pada titik yang nilai fungsinya sendiri bertemu; sambungan kontinu adalah titik sambung tempat kedua cabang memberi nilai yang sama.
- **Notasi:** Fungsi contoh ditulis f(x) = x^2 untuk x ≤ 1 dan 3x − 2 untuk x > 1, nilai sambungannya f(1) = 1, dan turunan sepihaknya ditulis f'(1−) = 2 serta f'(1+) = 3.
- **Persamaan atau metode:** Pertama nilai kedua cabang pada titik sambung dan temukan sama-sama = 1 sehingga fungsi kontinu, lalu turunkan tiap cabang dan nilai sepihaknya menjadi 2 dan 3, kemudian simpulkan f'(1) tidak ada karena f'(1−) ≠ f'(1+).
- **Asumsi dan batas:** Kedua cabang terturunkan sampai titik sambung dari arahnya; tidak ada materi yang didelegasikan dari subbab kasus batas sambungan ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 untuk x ≤ 1 dan 3x − 2 untuk x > 1 pada domain semua bilangan real kontinu di 1 tetapi tidak terturunkan di sana; contoh kedua: pasangan cabang x^2 dan 4x − 4 pada titik 2 pada Subbab B justru terturunkan, dan perbedaan nasib kedua sambungan itu berlaku dari kesamaan turunan sepihaknya.
- **Kesalahan umum:** Pembaca menyimpulkan turunan ada karena grafik kedua cabang bertemu tanpa celah pada titik itu; pembaca menyebut keadaan ini loncatan fungsi padahal yang meloncat adalah turunannya
- **Keterkaitan:** Kasus ini adalah wujud sepotong dari titik sudut pada Bab 12 buku ini, sedangkan penggambaran fungsi sepotongnya sendiri dilatih pada Buku 02 Bab 5.

</details>

</details>

<details>
<summary><strong>Bab 15: Teorema Rolle dan teorema nilai rata-rata</strong></summary>

**Batas bab:** Nilai ekstrem dan syarat titik ekstrem sebagai penerapan optimasi adalah milik Buku 05 Bab 3; di sini kedua teorema digarap sebagai pernyataan tentang turunan, bukan sebagai alat optimasi

**Catatan:** Dua teorema keberadaan untuk turunan dibaca maknanya secara geometris, yaitu teorema Rolle tentang garis singgung mendatar dan teorema nilai rata-rata tentang kemiringan rata-rata yang tercapai pada satu titik dalam, dan pembaca dilatih memeriksa ketiga syaratnya sebelum memakainya dan mengikat perubahan sebuah fungsi dari batas laju turunannya, dan kasus batasnya adalah fungsi yang gagal memenuhi satu syarat, sehingga jaminan keberadaan titik itu gugur.

<details>
<summary><strong>A. Teorema Rolle dan syaratnya</strong></summary>

**Catatan:** Pembaca mampu memeriksa tiga syarat teorema Rolle pada sebuah fungsi dan menyimpulkan keberadaan titik dalam dengan turunan nol bila ketiga syarat itu terpenuhi. Bahannya teorema Rolle: fungsi kontinu pada selang tertutup, terturunkan pada selang terbuka, dan nilai ujung yang sama mengharuskan adanya titik c dengan f'(c) = 0.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa tiga syarat teorema Rolle pada sebuah fungsi dan menyimpulkan keberadaan titik dalam dengan turunan nol bila ketiga syarat itu terpenuhi.
- **Cakupan:** Teorema Rolle: fungsi kontinu pada selang tertutup, terturunkan pada selang terbuka, dan nilai ujung yang sama mengharuskan adanya titik c dengan f'(c) = 0.
- **Kedalaman:** Syarat diperiksa dan titik c dicari pada polinomial sederhana; pembuktian teorema lewat nilai ekstrem hanya disinggung garis besarnya.
- **Istilah dan definisi:** Teorema Rolle adalah pernyataan bahwa fungsi yang kontinu dan terturunkan dengan nilai ujung sama pasti mempunyai titik dalam yang garis singgungnya mendatar.
- **Notasi:** Syaratnya ditulis f kontinu pada [a, b], f terturunkan pada (a, b), dan f(a) = f(b), sedangkan kesimpulannya ditulis terdapat c pada (a, b) dengan f'(c) = 0.
- **Persamaan atau metode:** Pertama periksa f(a) = f(b) beserta kekontinuan dan keterdiferensialannya, lalu turunkan f dan selesaikan f'(x) = 0, kemudian periksa akar yang diperoleh berada pada selang terbuka, misalnya f(x) = x^2 − 4x + 3 memberi f'(x) = 2x − 4 = 0 sehingga c = 2.
- **Asumsi dan batas:** Ketiga syarat wajib diperiksa sebelum kesimpulan dipakai; nilai ekstrem sebagai alat bukti tidak dibahas di sini karena tuntas di: Buku 03 Bab 16 untuk teorema nilai ekstrem dan Buku 05 Bab 2 untuk syarat titik ekstrem.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 − 4x + 3 pada domain selang [1, 3] memenuhi f(1) = f(3) = 0 sehingga terdapat c = 2 dengan f'(c) = 0; contoh kedua: f(x) = x^2 pada selang [−1, 1] memberi c = 0, dan ketiga syarat itu berlaku sebagai pintu masuk teorema.
- **Kesalahan umum:** Pembaca menyelesaikan f'(x) = 0 tanpa memeriksa nilai ujung yang sama lebih dulu; pembaca menerima akar persamaan turunan yang berada di luar selang terbuka sebagai titik c
- **Keterkaitan:** Teorema ini menjadi kasus khusus teorema nilai rata-rata pada Subbab B di bab ini, sedangkan titik singgung mendatar yang menjadi kesimpulannya dibangun pada Buku 04 Bab 4.

</details>

<details>
<summary><strong>B. Teorema nilai rata-rata dan kemiringan rata-rata</strong></summary>

**Catatan:** Pembaca mampu memakai teorema nilai rata-rata untuk menyatakan bahwa kemiringan rata-rata sebuah fungsi pada satu selang pasti tercapai sebagai turunan pada satu titik dalam. Adapun bahan yang digarapnya teorema nilai rata-rata dengan kesimpulan f'(c) = (f(b) − f(a))/(b − a), penafsiran geometrisnya sebagai garis singgung sejajar garis sekan, dan pencarian titik c pada fungsi kuadrat.

**Brief:**
- **Tujuan:** Pembaca mampu memakai teorema nilai rata-rata untuk menyatakan bahwa kemiringan rata-rata sebuah fungsi pada satu selang pasti tercapai sebagai turunan pada satu titik dalam.
- **Cakupan:** Teorema nilai rata-rata dengan kesimpulan f'(c) = (f(b) − f(a))/(b − a), penafsiran geometrisnya sebagai garis singgung sejajar garis sekan, dan pencarian titik c pada fungsi kuadrat.
- **Kedalaman:** Titik c dicari secara eksplisit pada fungsi pangkat; pada fungsi umum teorema hanya menjamin keberadaannya dan tidak memberi cara mencarinya.
- **Istilah dan definisi:** Kemiringan rata-rata adalah hasil bagi beda nilai fungsi dengan beda masukan pada satu selang; titik nilai rata-rata adalah titik dalam c yang turunannya sama dengan kemiringan rata-rata itu.
- **Notasi:** Kemiringan rata-rata ditulis (f(b) − f(a)) / (b − a), kesimpulan teorema ditulis f'(c) = (f(b) − f(a))/(b − a), dan titiknya ditulis c pada (a, b).
- **Persamaan atau metode:** Pertama hitung kemiringan rata-rata (f(3) − f(1))/(3 − 1) = (9 − 1)/2 = 4 untuk f(x) = x^2, lalu samakan dengan turunan 2c = 4, kemudian selesaikan menjadi c = 2 dan periksa titik itu di dalam selang.
- **Asumsi dan batas:** Syarat kekontinuan dan keterdiferensialan sama seperti teorema Rolle; tidak ada materi yang didelegasikan dari subbab teorema nilai rata-rata ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 pada domain selang [1, 3] mempunyai titik nilai rata-rata c = 2; contoh kedua: f(x) = x^3 pada selang [0, 2] memberi kemiringan rata-rata 4 dan c = 2/√3, dan keberadaan titik dalam itu berlaku selama syarat teorema terpenuhi.
- **Kesalahan umum:** Pembaca membaca teorema sebagai rumus mencari c untuk semua fungsi padahal teorema hanya menjamin keberadaannya; pembaca memakai kemiringan sekan pada selang yang fungsinya tidak terturunkan di dalamnya
- **Keterkaitan:** Akibat langsung teorema ini tentang dua fungsi berturunan sama dibaca pada Subbab C di bab ini, sedangkan kemiringan sekan yang menjadi pembandingnya dibangun pada Buku 04 Bab 1.

</details>

<details>
<summary><strong>C. Dua fungsi yang turunannya sama berbeda oleh konstanta</strong></summary>

**Catatan:** Pembaca mampu menyimpulkan bahwa dua fungsi yang turunannya sama pada satu selang hanya berbeda oleh konstanta, dan memakai kesimpulan itu untuk mengenali keluarga antiderivatif sederhana. Yang digarap di sini akibat teorema nilai rata-rata: turunan selisih yang nol mengharuskan selisih itu konstan, pemeriksaan pada pasangan fungsi berpangkat, dan pembatasan kesimpulan pada satu selang utuh.

**Brief:**
- **Tujuan:** Pembaca mampu menyimpulkan bahwa dua fungsi yang turunannya sama pada satu selang hanya berbeda oleh konstanta, dan memakai kesimpulan itu untuk mengenali keluarga antiderivatif sederhana.
- **Cakupan:** Akibat teorema nilai rata-rata: turunan selisih yang nol mengharuskan selisih itu konstan, pemeriksaan pada pasangan fungsi berpangkat, dan pembatasan kesimpulan pada satu selang utuh.
- **Kedalaman:** Akibat ini dinyatakan dan dipakai; pengerjaan antiturunan secara sistematis adalah milik buku integral dan tidak dikerjakan di sini.
- **Istilah dan definisi:** Berbeda oleh konstanta berarti selisih dua fungsi itu sama dengan satu bilangan tetap pada seluruh selang; keluarga fungsi berturunan sama adalah semua fungsi yang selisihnya konstanta.
- **Notasi:** Kesimpulannya ditulis f'(x) = g'(x) pada satu selang mengharuskan f(x) = g(x) + C, dan selisihnya ditulis f(x) − g(x) = C.
- **Persamaan atau metode:** Pertama bentuk selisih h(x) = f(x) − g(x) dan turunkan menjadi h'(x) = f'(x) − g'(x) = 0, lalu terapkan akibat teorema nilai rata-rata sehingga h konstan, kemudian periksa contoh f(x) = x^2 dan g(x) = x^2 + 7 yang selisihnya = 7.
- **Asumsi dan batas:** Selang yang dimaksud wajib satu selang utuh tanpa celah diskontinuitas; tidak ada materi yang didelegasikan dari subbab akibat teorema ini.
- **Contoh penerapan:** Contoh pertama: f(x) = x^2 dan g(x) = x^2 + 7 pada domain semua bilangan real mempunyai turunan sama 2x dan berbeda konstanta 7; contoh kedua: fungsi yang turunannya nol pada satu selang, misalnya fungsi konstan 4, hanya dapat berbentuk konstan pada selang itu, dan kesimpulan satu selang utuh itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menyimpulkan dua fungsi sama hanya karena turunannya sama, tanpa menambahkan konstanta selisih; pembaca menerapkan kesimpulan pada gabungan dua selang yang terpisah oleh diskontinuitas
- **Keterkaitan:** Teorema yang menopangnya dibangun pada Subbab B di bab ini, sedangkan pemakaian nilai ekstrem yang menjadi alat buktinya dikembangkan pada Buku 03 Bab 16 untuk teorema nilai ekstrem dan Buku 05 Bab 2 untuk syarat titik ekstrem.

</details>

<details>
<summary><strong>D. Memakai teorema nilai rata-rata pada pertidaksamaan laju</strong></summary>

**Catatan:** Pembaca mampu memakai teorema nilai rata-rata untuk mengikat perubahan sebuah fungsi dari batas laju turunannya, dan menyatakan pertidaksamaan laju sederhana dari ikatan itu. Bahannya pertaksamaan nilai rata-rata: bila turunan terikat oleh M pada satu selang maka perubahan fungsi terikat oleh M kali panjang selang, beserta penerapan pada perkiraan nilai fungsi.

**Brief:**
- **Tujuan:** Pembaca mampu memakai teorema nilai rata-rata untuk mengikat perubahan sebuah fungsi dari batas laju turunannya, dan menyatakan pertidaksamaan laju sederhana dari ikatan itu.
- **Cakupan:** Pertaksamaan nilai rata-rata: bila turunan terikat oleh M pada satu selang maka perubahan fungsi terikat oleh M kali panjang selang, beserta penerapan pada perkiraan nilai fungsi.
- **Kedalaman:** Ikatan dipakai pada satu selang dengan batas turunan yang diberikan; pembuktian pertidaksamaan umum dari teorema tidak dilatih terpisah.
- **Istilah dan definisi:** Batas laju adalah bilangan M yang membatasi besar turunan pada seluruh selang; pertaksamaan nilai rata-rata adalah pertaksamaan yang mengikat selisih nilai fungsi lewat batas laju dan panjang selang itu.
- **Notasi:** Batasnya ditulis |f'(x)| ≤ M untuk semua x pada [a, b], akibatnya ditulis |f(b) − f(a)| ≤ M (b − a), dan panjang selang ditulis b − a.
- **Persamaan atau metode:** Pertama ambil titik nilai rata-rata c sehingga f(b) − f(a) = f'(c) (b − a), lalu batasi f'(c) oleh M menjadi |f(b) − f(a)| ≤ M (b − a), kemudian terapkan pada f'(x) ≤ 2 dan selang panjang 3 untuk memperoleh perubahan ≤ 6.
- **Asumsi dan batas:** Batas turunan wajib berlaku pada seluruh titik selang; tidak ada materi yang didelegasikan dari subbab pertaksamaan laju ini.
- **Contoh penerapan:** Contoh pertama: fungsi dengan f(0) = 1 dan laju terikat 2 pada domain selang [0, 3] memenuhi f(3) ≤ 7; contoh kedua: fungsi dengan turunan terikat 0,5 pada selang [2, 6] berubah paling banyak 2, dan pengikatan perubahan oleh panjang selang itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca mengikat perubahan fungsi hanya dari turunan pada satu ujung selang, bukan dari batas pada seluruh selang; pembaca membuang nilai mutlak sehingga arah perubahan ikut diklaim padahal yang diikat hanya besarnya
- **Keterkaitan:** Pertaksamaan ini menjadi alat pemeriksaan kewajaran yang didefinisikan pada Bab 17 buku ini, sedangkan pengertian laju terikat itu berpangkal pada makna turunan pada Buku 04 Bab 1.

</details>

<details>
<summary><strong>E. Kasus batas: fungsi yang gagal memenuhi satu syarat teorema</strong></summary>

**Catatan:** Pembaca mampu menunjukkan teorema Rolle dan teorema nilai rata-rata gagal dipakai bila satu syaratnya dilanggar, dengan memberi contoh fungsi yang tidak kontinu atau tidak terturunkan di dalam selang. Adapun bahan yang digarapnya kasus batas fungsi nilai mutlak pada selang simetris yang nilai ujungnya sama tetapi tidak mempunyai titik berturunan nol, beserta fungsi yang diskontinu di dalam selang sebagai pelanggaran kedua.

**Brief:**
- **Tujuan:** Pembaca mampu menunjukkan teorema Rolle dan teorema nilai rata-rata gagal dipakai bila satu syaratnya dilanggar, dengan memberi contoh fungsi yang tidak kontinu atau tidak terturunkan di dalam selang.
- **Cakupan:** Kasus batas fungsi nilai mutlak pada selang simetris yang nilai ujungnya sama tetapi tidak mempunyai titik berturunan nol, beserta fungsi yang diskontinu di dalam selang sebagai pelanggaran kedua.
- **Kedalaman:** Dua pelanggaran dibedah; daftar lengkap syarat tidak dijadikan hafalan melainkan alat memeriksa sebelum teorema dipakai.
- **Istilah dan definisi:** Pelanggaran syarat adalah keadaan satu dari tiga syarat teorema tidak terpenuhi sehingga kesimpulan teorema tidak lagi dijamin walaupun bentuknya tampak terpenuhi.
- **Notasi:** Contoh utama ditulis f(x) = |x| pada selang [−1, 1] dengan f(−1) = f(1) = 1, dan ketiadaan titiknya ditulis tidak ada c dengan f'(c) = 0.
- **Persamaan atau metode:** Pertama periksa ketiga syarat dan temukan keterdiferensialan gagal pada x = 0 karena kemiringan sepihaknya −1 dan 1, lalu hitung turunan pada kedua daerah dan temukan f'(x) = −1 atau 1 yang tidak pernah 0, kemudian simpulkan jaminan teorema gugur bersama syaratnya.
- **Asumsi dan batas:** Contoh pelanggaran memakai titik tunggal yang tidak terturunkan; penggolongan titik semacam itu tidak dibahas di sini karena tuntas di: Bab 12 buku ini.
- **Contoh penerapan:** Contoh pertama: f(x) = |x| pada domain selang [−1, 1] memenuhi nilai ujung sama tetapi tidak mempunyai titik berturunan nol; contoh kedua: f(x) = 1/x pada selang [−1, 1] bahkan tidak kontinu di dalamnya, dan gugurnya jaminan bersama syarat yang dilanggar itu berlaku pada kedua contoh.
- **Kesalahan umum:** Pembaca menyimpulkan teorema salah karena menemukan contoh tanpa titik c, padahal syarat teorema memang dilanggar contoh itu; pembaca memeriksa hanya dua syarat dan melewatkan keterdiferensialan di dalam selang
- **Keterkaitan:** Kegagalan syarat ini melengkapi urutan pemeriksaan pada Bab 12 buku ini, sedangkan klasifikasi diskontinuitas contoh kedua ditetapkan pada Buku 03 Bab 10.

</details>

</details>

<details>
<summary><strong>Bab 16: Strategi diferensiasi: memilih dan menggabungkan aturan</strong></summary>

**Batas bab:** Bab ini tidak memperkenalkan aturan baru apa pun; fungsi yang muncul adalah gabungan keluarga yang sudah diturunkan pada Bab 2 sampai Bab 11 buku ini, bukan keluarga fungsi baru

**Catatan:** Seluruh aturan yang sudah dibangun dilatih sebagai keterampilan memilih, dengan membaca struktur terluar sebuah fungsi majemuk lebih dulu lalu menerapkan aturan yang sesuai dari luar ke dalam secara berurutan, dan pembaca dilatih menyusun peta aturan sebelum menghitung, menggabungkan aturan hasil bagi dengan aturan rantai, dan menyederhanakan bentuk aljabarnya terlebih dahulu bila itu menghemat langkah, dan kasus batasnya adalah tiga bentuk yang menyamar satu sama lain karena letak konstannya berbeda.

<details>
<summary><strong>A. Membaca struktur terluar sebuah fungsi majemuk</strong></summary>

**Catatan:** Pembaca mampu membaca struktur terluar sebuah fungsi majemuk dan menyebut aturan pertama yang harus diterapkan, sebelum menyentuh bagian dalamnya sama sekali. Adapun bahan yang digarapnya pembacaan struktur terluar: operasi terakhir yang dikenakan pada fungsi menentukan apakah aturan pertama adalah pangkat, hasil kali, hasil bagi, atau rantai, beserta penulisan peta aturan singkat.

**Brief:**
- **Tujuan:** Pembaca mampu membaca struktur terluar sebuah fungsi majemuk dan menyebut aturan pertama yang harus diterapkan, sebelum menyentuh bagian dalamnya sama sekali.
- **Cakupan:** Pembacaan struktur terluar: operasi terakhir yang dikenakan pada fungsi menentukan apakah aturan pertama adalah pangkat, hasil kali, hasil bagi, atau rantai, beserta penulisan peta aturan singkat.
- **Kedalaman:** Pembacaan dilatih pada fungsi dua dan tiga lapis; perhitungan lengkapnya dikerjakan pada subbab-subbab sesudahnya di bab ini.
- **Istilah dan definisi:** Struktur terluar adalah operasi terakhir yang membentuk fungsi secara keseluruhan; peta aturan adalah catatan urutan aturan yang akan diterapkan dari luar ke dalam sebelum hitungan dimulai.
- **Notasi:** Fungsi contoh ditulis y = (3x + 1)^4 dengan struktur terluar pangkat empat dan fungsi dalam 3x + 1, dan peta aturannya ditulis pangkat lalu linear.
- **Persamaan atau metode:** Pertama tentukan operasi terakhir yang membentuk fungsi dan temukan struktur terluar = pangkat empat, lalu sebutkan aturan pertama = aturan rantai berpangkat dan fungsi dalamnya = 3x + 1, kemudian turunkan menjadi y' = 4(3x + 1)^3 · 3 = 12(3x + 1)^3.
- **Asumsi dan batas:** Bab ini tidak memperkenalkan aturan baru; tidak ada materi yang didelegasikan dari subbab pembacaan struktur ini.
- **Contoh penerapan:** Contoh pertama: y = (3x + 1)^4 pada domain semua bilangan real berpeta aturan pangkat lalu linear; contoh kedua: y = x^2 sin x pada domain yang sama berpeta aturan hasil kali pada tingkat terluarnya, dan pembacaan operasi terakhir itu berlaku sebelum hitungan apa pun dimulai.
- **Kesalahan umum:** Pembaca mulai menurunkan bagian dalam lebih dulu sebelum menentukan aturan terluar yang mengikat keseluruhan; pembaca membaca pangkat pada faktor sebagai struktur terluar padahal operasi terakhirnya adalah perkalian
- **Keterkaitan:** Peta aturan ini dijalankan pada komposisi bersarang pada Subbab B di bab ini, sedangkan aturan pangkat yang menjadi contohnya dibangun pada Buku 04 Bab 2.

</details>

<details>
<summary><strong>B. Komposisi bersarang tiga lapis dan urutan aturan rantainya</strong></summary>

**Catatan:** Pembaca mampu menurunkan komposisi bersarang tiga lapis dengan menerapkan aturan rantai dari lapisan terluar ke lapisan terdalam secara berurutan tanpa melompat. Yang digarap di sini komposisi tiga lapis berbentuk fungsi luar dari fungsi tengah dari fungsi dalam, urutan perkalian tiga turunan lapisan, dan penilaian hasil pada satu titik.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan komposisi bersarang tiga lapis dengan menerapkan aturan rantai dari lapisan terluar ke lapisan terdalam secara berurutan tanpa melompat.
- **Cakupan:** Komposisi tiga lapis berbentuk fungsi luar dari fungsi tengah dari fungsi dalam, urutan perkalian tiga turunan lapisan, dan penilaian hasil pada satu titik.
- **Kedalaman:** Tiga lapis dikerjakan penuh; sarang yang lebih dalam mengikuti urutan yang sama dan menjadi latihan lanjutan pembaca.
- **Istilah dan definisi:** Lapisan tengah adalah fungsi yang menjadi jembatan antara fungsi dalam dan fungsi luar pada komposisi bersarang; urutan luar ke dalam adalah tata cara menurunkan mulai dari lapisan yang terakhir diterapkan.
- **Notasi:** Fungsi contoh ditulis y = sin((x + 1)^2) dengan lapisan luar sinus, tengah kuadrat, dan dalam x + 1, dan turunannya ditulis y' = cos((x + 1)^2) · 2(x + 1) · 1.
- **Persamaan atau metode:** Pertama turunkan lapisan luar menjadi cos((x + 1)^2), lalu turunkan lapisan tengah menjadi 2(x + 1) dan lapisan dalam menjadi 1, kemudian kalikan ketiganya y' = cos((x + 1)^2) · 2(x + 1) · 1 sehingga pada x = 0 diperoleh 2 cos 1.
- **Asumsi dan batas:** Setiap lapisan wajib terturunkan pada titik bayangannya masing-masing; tidak ada materi yang didelegasikan dari subbab sarang tiga lapis ini.
- **Contoh penerapan:** Contoh pertama: y = sin((x + 1)^2) pada domain semua bilangan real memberi y'(0) = 2 cos 1 ≈ 1,0806; contoh kedua: y = ((2x − 1)^2 + 3)^2 pada titik x = 1 memberi turunan 2 · (1 + 3) · 2 · 1 · 2 = 32 lewat urutan yang sama, dan perkalian berlapis itu berlaku pada kedua sarang.
- **Kesalahan umum:** Pembaca berhenti sesudah dua lapisan dan kehilangan turunan lapisan terdalam dari hasil akhirnya; pembaca menilai turunan lapisan luar pada x, bukan pada bayangan lapisan tengah
- **Keterkaitan:** Urutan berlapis ini digabungkan dengan hasil bagi pada Subbab C di bab ini, sedangkan aturan rantai dua lapis dibangun pada Buku 04 Bab 3.

</details>

<details>
<summary><strong>C. Menggabungkan aturan hasil bagi dengan aturan rantai</strong></summary>

**Catatan:** Pembaca mampu menurunkan hasil bagi yang pembilang dan penyebutnya masing-masing fungsi komposisi dengan menggabungkan aturan hasil bagi sebagai rangka luar dan aturan rantai sebagai isi tiap bagiannya. Bahannya penggabungan hasil bagi dan rantai: turunan pembilang dan penyebut dihitung lebih dulu dengan aturan masing-masing, lalu disusun ke dalam rangka aturan hasil bagi tanpa mengubah penyebut kuadratnya.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan hasil bagi yang pembilang dan penyebutnya masing-masing fungsi komposisi dengan menggabungkan aturan hasil bagi sebagai rangka luar dan aturan rantai sebagai isi tiap bagiannya.
- **Cakupan:** Penggabungan hasil bagi dan rantai: turunan pembilang dan penyebut dihitung lebih dulu dengan aturan masing-masing, lalu disusun ke dalam rangka aturan hasil bagi tanpa mengubah penyebut kuadratnya.
- **Kedalaman:** Komposisi pada tiap bagian dibatasi satu lapis; sarang campuran yang lebih dalam menjadi bahan bab sintesis sesudah ini.
- **Istilah dan definisi:** Rangka luar adalah aturan yang diterapkan terakhir menurut struktur fungsi; isi bagian adalah turunan pembilang dan penyebut yang masing-masing dapat memerlukan aturan rantai sendiri.
- **Notasi:** Fungsi contoh ditulis y = (x^2 + 1)/(x^2 − 1), rangka luarnya aturan hasil bagi (u/v)' = (u' v − u v')/v^2, dan hasil akhirnya ditulis y' = −4x / (x^2 − 1)^2.
- **Persamaan atau metode:** Pertama hitung turunan pembilang u' = 2x dan turunan penyebut v' = 2x, lalu susun (u/v)' = (u' v − u v') / v^2 dan sederhanakan pembilangnya menjadi −4x, kemudian nilai pada x = 2 diperoleh y' = −8/9.
- **Asumsi dan batas:** Penyebut asal wajib tidak nol pada titik yang dinilai; tidak ada materi yang didelegasikan dari subbab gabungan hasil bagi dan rantai ini.
- **Contoh penerapan:** Contoh pertama: y = (x^2 + 1)/(x^2 − 1) pada domain x ≠ 1 dan x ≠ −1 memberi y'(2) = −8/9; contoh kedua: y = √(x^2 + 1)/x pada domain x > 0 mengikuti rangka yang sama dengan turunan pembilang berkomposisi, dan susunan rangka luar beserta isi bagian itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca menurunkan pembilang dan penyebut lalu membaginya tanpa rangka aturan hasil bagi yang benar; pembaca menguadratkan turunan penyebut pada hasil akhir, bukan penyebut asal
- **Keterkaitan:** Penggabungan rangka dan isi ini menjadi pola umum yang didefinisikan pada Bab 17 buku ini, sedangkan aturan hasil baginya dibangun pada Buku 04 Bab 5.

</details>

<details>
<summary><strong>D. Menyederhanakan bentuk sebelum menurunkan</strong></summary>

**Catatan:** Pembaca mampu menyederhanakan bentuk aljabar sebuah fungsi sebelum menurunkannya bila penyederhanaan itu sah pada domainnya, dan membandingkan hematnya langkah dengan jalan langsung. Adapun bahan yang digarapnya penyederhanaan pembagi bersaktor sekutu dan penguraian pangkat sederhana sebelum penurunan, syarat pencoretan pada domain asal, dan perbandingan banyak langkah kedua jalan.

**Brief:**
- **Tujuan:** Pembaca mampu menyederhanakan bentuk aljabar sebuah fungsi sebelum menurunkannya bila penyederhanaan itu sah pada domainnya, dan membandingkan hematnya langkah dengan jalan langsung.
- **Cakupan:** Penyederhanaan pembagi bersaktor sekutu dan penguraian pangkat sederhana sebelum penurunan, syarat pencoretan pada domain asal, dan perbandingan banyak langkah kedua jalan.
- **Kedalaman:** Penyederhanaan yang dibahas adalah yang mengubah bentuk tanpa mengubah fungsi pada domainnya; penyederhanaan yang mengubah domain ditandai sebagai jalan terlarang.
- **Istilah dan definisi:** Menyederhanakan sebelum menurunkan berarti menulis ulang fungsi menjadi bentuk yang setara pada domain asal lalu menurunkannya; bentuk setara adalah bentuk yang nilainya sama pada setiap titik domain asal.
- **Notasi:** Fungsi contoh ditulis y = (x^2 − 1)/(x − 1) = x + 1 untuk x ≠ 1, dan turunannya ditulis y' = 1 pada domain yang sama.
- **Persamaan atau metode:** Pertama faktorkan pembilang menjadi (x − 1)(x + 1) dan coret faktor (x − 1) dengan syarat x ≠ 1 sehingga bentuknya = x + 1, lalu turunkan bentuk sederhana itu menjadi y' = 1, kemudian bandingkan dengan jalan hasil bagi langsung yang memberi hasil sama pada domain asal.
- **Asumsi dan batas:** Pencoretan hanya sah pada domain tempat faktor yang dicoret tidak nol; titik lubang yang timbul dari pencoretan tidak dibahas di sini karena tuntas di: Bab 5 buku ini.
- **Contoh penerapan:** Contoh pertama: y = (x^2 − 1)/(x − 1) pada domain x ≠ 1 berurunan 1 lewat bentuk sederhana x + 1; contoh kedua: y = (x^2 + 2x)/x pada domain x ≠ 0 disederhanakan menjadi x + 2 dan berurunan 1 juga, dan keabsahan pencoretan pada domain asal itu berlaku pada keduanya.
- **Kesalahan umum:** Pembaca mencoret faktor lalu melaporkan turunan pada titik yang dicoret seolah titik itu termasuk domain asal; pembaca menyederhanakan bentuk yang tidak setara karena membuang suku, bukan mencoret faktor
- **Keterkaitan:** Keputusan menyederhanakan ini menjadi satu langkah pada peta strategi yang didefinisikan pada Bab 17 buku ini, sedangkan faktor sekutu dan pencoretannya dilatih pada Buku 01 Bab 7.

</details>

<details>
<summary><strong>E. Kasus batas: bentuk menyamar antara pangkat konstan dan pangkat peubah</strong></summary>

**Catatan:** Pembaca mampu membedakan tiga bentuk yang menyamar satu sama lain, yaitu pangkat konstan, basis konstan berpangkat peubah, dan pangkat peubah, lalu memilih aturan yang benar untuk tiap bentuk. Yang digarap di sini kasus batas penyamaran bentuk: x^2 yang tunduk aturan pangkat, 2^x yang tunduk aturan eksponensial, dan x^x yang menuntut diferensiasi logaritmik, beserta satu tolok ukur membaca mana yang konstan.

**Brief:**
- **Tujuan:** Pembaca mampu membedakan tiga bentuk yang menyamar satu sama lain, yaitu pangkat konstan, basis konstan berpangkat peubah, dan pangkat peubah, lalu memilih aturan yang benar untuk tiap bentuk.
- **Cakupan:** Kasus batas penyamaran bentuk: x^2 yang tunduk aturan pangkat, 2^x yang tunduk aturan eksponensial, dan x^x yang menuntut diferensiasi logaritmik, beserta satu tolok ukur membaca mana yang konstan.
- **Kedalaman:** Ketiga bentuk dibedakan tolok ukurnya; pengerjaan tekniknya masing-masing sudah dibangun pada bab-bab sebelumnya dan dirujuk, bukan diulang.
- **Istilah dan definisi:** Bentuk menyamar adalah bentuk fungsi yang tampak mirip secara tulisan tetapi aturan turunannya berbeda karena letak konstannya berbeda; tolok ukur bentuk adalah pemeriksaan mana dari basis dan pangkat yang konstan.
- **Notasi:** Ketiga bentuk ditulis berdampingan sebagai y = x^2, y = 2^x, dan y = x^x, dengan hasil yang benar berturut-turut y' = 2x, y' = 2^x ln 2, dan y' = x^x (ln x + 1).
- **Persamaan atau metode:** Pertama periksa basis dan pangkatnya satu per satu dan catat mana yang konstan, lalu pasangkan bentuknya dengan aturan yang sesuai: pangkat konstan memakai aturan pangkat, basis konstan memakai aturan eksponensial, dan keduanya peubah memakai diferensiasi logaritmik, kemudian tulis hasil akhirnya sesuai pasangan itu: turunan x^2 = 2x, turunan 2^x = 2^x ln 2, dan turunan x^x = x^x (ln x + 1).
- **Asumsi dan batas:** Pemeriksaan berlaku pada daerah basis positif; tidak ada materi yang didelegasikan dari subbab kasus batas penyamaran ini.
- **Contoh penerapan:** Contoh pertama: pada domain x > 0, turunan x^2 adalah 2x sedangkan turunan 2^x adalah 2^x ln 2 walaupun tulisannya berdekatan; contoh kedua: x^x pada domain yang sama menghasilkan x^x (ln x + 1) yang memuat kedua suku, dan tolok ukur membaca konstanta itu berlaku sebelum aturan apa pun diterapkan.
- **Kesalahan umum:** Pembaca memilih aturan dari kemiripan tulisan dan bukan dari letak konstanta pada bentuknya; pembaca menjawab x^x dengan satu suku saja karena memaksakan satu dari dua aturan lama
- **Keterkaitan:** Tolok ukur ini menjadi pemeriksaan pertama yang didefinisikan pada Bab 17 buku ini, sedangkan diferensiasi logaritmik yang menjadi jalan ketiganya dibangun pada Buku 04 Bab 11.

</details>

</details>

<details>
<summary><strong>Bab 17: Sintesis: menurunkan fungsi majemuk dan memeriksa kewajaran hasil turunan</strong></summary>

**Batas bab:** Bab ini adalah sintesis keterampilan menurunkan, bukan penerapan: pemakaian turunan untuk optimasi dan analisis kurva adalah milik Buku 05 dan Buku 06, dan keduanya tidak digarap di sini

**Catatan:** Seluruh kelompok konsep wajib buku ini dilatih dalam satu bab penutup, tempat fungsi majemuk campuran diturunkan secara utuh lalu hasil turunannya diperiksa kewajarannya lewat tanda, titik uji, dan titik tempat turunan tidak ada, dan pembaca juga dilatih mengerjakan soal gabungan yang mencampur pembacaan grafik, laju berkaitan, dan kurva parametrik dengan memilih alat yang sesuai untuk tiap bagiannya, dan bab ini adalah sintesis keterampilan menurunkan, bukan tempat konsep baru diperkenalkan.

<details>
<summary><strong>A. Menurunkan fungsi majemuk campuran dari banyak keluarga</strong></summary>

**Catatan:** Pembaca mampu menurunkan fungsi majemuk campuran yang menggabungkan beberapa keluarga sekaligus dengan menyusun peta aturan lebih dulu, lalu menjalankan tiap lapisan tanpa melompat. Yang digarap di sini penurunan fungsi majemuk campuran yang meliput seluruh kelompok konsep wajib buku ini: definisi turunan sebagai limit hasil bagi beda hingga, turunan fungsi pangkat dan fungsi akar dari definisi, aturan penjumlahan dan aturan hasil kali, aturan rantai untuk fungsi komposisi, persamaan garis singgung dan garis normal, aturan hasil bagi dan turunan fungsi rasional, turunan fungsi trigonometri dalam radian, turunan fungsi eksponensial dan logaritma, turunan kurva parametrik, laju berkaitan antarbesaran, turunan tingkat tinggi dan pola berulang, diferensiasi implisit, turunan fungsi invers, diferensiasi logaritmik berpangkat peubah, keterdiferensialan dan turunan sepihak, diferensial dan aproksimasi linear, serta teorema nilai rata-rata dan strategi diferensiasi gabungan.

**Brief:**
- **Tujuan:** Pembaca mampu menurunkan fungsi majemuk campuran yang menggabungkan beberapa keluarga sekaligus dengan menyusun peta aturan lebih dulu, lalu menjalankan tiap lapisan tanpa melompat.
- **Cakupan:** Penurunan fungsi majemuk campuran yang meliput seluruh kelompok konsep wajib buku ini: definisi turunan sebagai limit hasil bagi beda hingga, turunan fungsi pangkat dan fungsi akar dari definisi, aturan penjumlahan dan aturan hasil kali, aturan rantai untuk fungsi komposisi, persamaan garis singgung dan garis normal, aturan hasil bagi dan turunan fungsi rasional, turunan fungsi trigonometri dalam radian, turunan fungsi eksponensial dan logaritma, turunan kurva parametrik, laju berkaitan antarbesaran, turunan tingkat tinggi dan pola berulang, diferensiasi implisit, turunan fungsi invers, diferensiasi logaritmik berpangkat peubah, keterdiferensialan dan turunan sepihak, diferensial dan aproksimasi linear, serta teorema nilai rata-rata dan strategi diferensiasi gabungan.
- **Kedalaman:** Fungsi campuran yang diturunkan memuat paling banyak tiga aturan sekaligus; pemeriksaan kewajaran hasil dipisahkan ke Subbab B supaya penurunan dan pemeriksaan tidak tercampur.
- **Istilah dan definisi:** Fungsi majemuk campuran adalah fungsi yang strukturnya menggabungkan dua keluarga fungsi atau lebih sehingga penurunannya memerlukan gabungan aturan yang berbeda dalam satu soal.
- **Notasi:** Fungsi contoh ditulis y = (x^2 + 1) e^x dengan struktur terluar hasil kali, dan peta aturannya ditulis hasil kali lalu pangkat dan eksponensial pada tiap faktor.
- **Persamaan atau metode:** Pertama baca struktur terluar dan tetapkan aturan pertama = aturan hasil kali dengan u = x^2 + 1 dan v = e^x, lalu hitung u' = 2x dan v' = e^x, kemudian susun y' = u' v + u v' = (2x + x^2 + 1) e^x sehingga pada x = 0 diperoleh y'(0) = 1.
- **Asumsi dan batas:** Bab ini tidak memperkenalkan aturan atau keluarga fungsi baru; penerapan turunan untuk optimasi tidak dibahas di sini karena tuntas di: Buku 05 Bab 3.
- **Contoh penerapan:** Contoh pertama: y = (x^2 + 1) e^x pada domain semua bilangan real mempunyai y'(0) = 1 dari peta hasil kali dua keluarga; contoh kedua: y = sin(x^2 + 1) pada domain yang sama mempunyai y'(0) = 0 karena faktor 2x pada aturan rantainya bernilai nol di sana, dan penyusunan peta sebelum hitungan itu berlaku pada kedua campuran.
- **Kesalahan umum:** Pembaca langsung menurunkan suku pertama yang terlihat tanpa membaca struktur terluar keseluruhan fungsi; pembaca mencampur langkah pemeriksaan tanda ke dalam hitungan sehingga turunan setengah jadi ikut dinilai
- **Keterkaitan:** Pemeriksaan hasil penurunan campuran ini dilatih pada Subbab B di bab ini, sedangkan peta strategi yang menjadi kerangkanya disusun pada Buku 04 Bab 16.

</details>

<details>
<summary><strong>B. Memeriksa kewajaran tanda dan besar turunan</strong></summary>

**Catatan:** Pembaca mampu memeriksa kewajaran hasil turunan yang diperolehnya lewat pemeriksaan tanda pada satu titik uji dan pemeriksaan orde besar kemiringan, sebelum hasil itu dipakai lebih lanjut. Bahannya pemeriksaan kewajaran tanda turunan dari arah perubahan fungsi, pemeriksaan besar turunan terhadap perubahan fungsi pada selang kecil, dan penolakan hasil yang mustahil dari kedua pemeriksaan itu.

**Brief:**
- **Tujuan:** Pembaca mampu memeriksa kewajaran hasil turunan yang diperolehnya lewat pemeriksaan tanda pada satu titik uji dan pemeriksaan orde besar kemiringan, sebelum hasil itu dipakai lebih lanjut.
- **Cakupan:** Pemeriksaan kewajaran tanda turunan dari arah perubahan fungsi, pemeriksaan besar turunan terhadap perubahan fungsi pada selang kecil, dan penolakan hasil yang mustahil dari kedua pemeriksaan itu.
- **Kedalaman:** Pemeriksaan dilakukan dengan satu titik uji dan satu selang kecil; teorema nilai rata-rata dipakai sebagai pembenaran ikatan perubahan dan bukan sebagai hitungan utama.
- **Istilah dan definisi:** Titik uji adalah titik yang nilainya mudah dihitung untuk memeriksa tanda atau besar sebuah hasil turunan; orde besar adalah perkiraan pangkat sepuluh atau skala kasar sebuah bilangan.
- **Notasi:** Pemeriksaan ditulis sebagai tanda f'(a) dibandingkan arah naik turun f di sekitar a, dan ikatan perubahan ditulis |f(b) − f(a)| ≤ M (b − a).
- **Persamaan atau metode:** Pertama nilai hasil turunan pada titik uji a dan periksa tandanya terhadap arah perubahan fungsi, lalu ambil titik dekat b dan bandingkan perubahan fungsi dengan hasil bagi beda hingga (f(b) − f(a))/(b − a), kemudian tolak hasil turunan yang tandanya atau ordenya mustahil terhadap kedua pemeriksaan itu.
- **Asumsi dan batas:** Pemeriksaan kewajaran tidak membuktikan kebenaran, hanya menolak hasil yang mustahil; tidak ada materi yang didelegasikan dari subbab pemeriksaan kewajaran ini.
- **Contoh penerapan:** Contoh pertama: untuk f(x) = x^2 pada domain x > 0, hasil f'(2) = 4 lolos karena fungsi naik di sana dan hasil bagi beda hingga menuju 3 dari titik 2,5 bernilai 4,5 yang seorde; contoh kedua: jawaban f'(2) = −4 untuk fungsi yang sama wajib ditolak dari tandanya saja, dan dua pemeriksaan bebas itu berlaku untuk setiap hasil turunan.
- **Kesalahan umum:** Pembaca memeriksa hasil turunan dengan mengulang perhitungan yang sama sehingga kesalahan yang sama lolos dua kali; pembaca menerima turunan negatif untuk fungsi yang jelas naik pada daerah titik ujinya
- **Keterkaitan:** Kesalahan aturan yang tertangkap pemeriksaan ini dilatih bentuknya pada Subbab C di bab ini, sedangkan ikatan perubahan yang menjadi pembenarannya dibuktikan pada Buku 04 Bab 15.

</details>

<details>
<summary><strong>C. Menangkap kesalahan aturan lewat pemeriksaan titik uji</strong></summary>

**Catatan:** Pembaca mampu menangkap kesalahan aturan yang khas, seperti turunan hasil kali yang ditulis sebagai hasil kali turunan, dengan membandingkannya pada satu titik uji berangka sederhana. Adapun bahan yang digarapnya galeri kesalahan aturan yang khas beserta titik uji penangkapnya: hasil kali yang diturunkan sebagai perkalian turunan, rantai yang kehilangan turunan dalam, dan hasil bagi yang tertukar urutan pengurangannya.

**Brief:**
- **Tujuan:** Pembaca mampu menangkap kesalahan aturan yang khas, seperti turunan hasil kali yang ditulis sebagai hasil kali turunan, dengan membandingkannya pada satu titik uji berangka sederhana.
- **Cakupan:** Galeri kesalahan aturan yang khas beserta titik uji penangkapnya: hasil kali yang diturunkan sebagai perkalian turunan, rantai yang kehilangan turunan dalam, dan hasil bagi yang tertukar urutan pengurangannya.
- **Kedalaman:** Tiga kesalahan dibedah dengan titik uji masing-masing; kesalahan tanda dan pangkat yang lebih halus menjadi latihan mandiri pembaca.
- **Istilah dan definisi:** Titik uji penangkap adalah titik sederhana yang membuat jawaban salah dan jawaban benar memberi bilangan berbeda secara jelas; kesalahan aturan adalah pemakaian rumus yang tidak sesuai struktur fungsi.
- **Notasi:** Contoh penangkap ditulis untuk y = x · x pada x = 2: jawaban keliru memberi 1 · 1 = 1 sedangkan jawaban benar (x · x)' = 2x memberi 4.
- **Persamaan atau metode:** Pertama curigai langkah yang melanggar struktur terluar fungsi, lalu nilai jawaban yang dicurigai dan jawaban perbaikan pada satu titik uji yang sama, kemudian putuskan dari perbedaan bilangannya jawaban mana yang bertahan, misalnya untuk y = (x^2 + 1)^5 pada x = 0 jawaban tanpa turunan dalam memberi 0 dengan cara yang salah arah.
- **Asumsi dan batas:** Titik uji harus membuat kedua jawaban berbeda nilai; tidak ada materi yang didelegasikan dari subbab galeri kesalahan ini.
- **Contoh penerapan:** Contoh pertama: jawaban (x · x)' = 1 · 1 pada domain semua bilangan real tertangkap pada titik uji x = 2 karena nilai benarnya 4; contoh kedua: jawaban turunan (x^2 + 1)/(x − 2) yang tertukar pengurangannya tertangkap pada x = 3 karena tanda hasilnya terbalik dari −4, dan satu titik uji berangka itu berlaku sebagai penangkap umum.
- **Kesalahan umum:** Pembaca memilih titik uji nol atau satu yang membuat jawaban salah dan benar kebetulan sama nilainya; pembaca membetulkan jawaban akhir tanpa menandai langkah aturan yang menjadi sumber kesalahannya
- **Keterkaitan:** Pemeriksaan titik uji ini melengkapi pemeriksaan tanda pada Subbab B di bab ini, sedangkan galeri kesalahan per aturan tersebar pada Buku 04 Bab 3 sampai Bab 5.

</details>

<details>
<summary><strong>D. Turunan pada gabungan grafik, laju, dan kurva parametrik</strong></summary>

**Catatan:** Pembaca mampu memakai turunan dalam satu soal gabungan yang mencampur pembacaan grafik, laju berkaitan, dan kurva parametrik, dengan memilih alat yang sesuai untuk tiap bagian soal. Yang digarap di sini soal gabungan tiga konteks: kemiringan yang dibaca dari grafik untuk memeriksa tanda turunan, laju berkaitan pada model geometri yang berubah, dan kemiringan kurva parametrik sebagai hasil bagi dua laju.

**Brief:**
- **Tujuan:** Pembaca mampu memakai turunan dalam satu soal gabungan yang mencampur pembacaan grafik, laju berkaitan, dan kurva parametrik, dengan memilih alat yang sesuai untuk tiap bagian soal.
- **Cakupan:** Soal gabungan tiga konteks: kemiringan yang dibaca dari grafik untuk memeriksa tanda turunan, laju berkaitan pada model geometri yang berubah, dan kemiringan kurva parametrik sebagai hasil bagi dua laju.
- **Kedalaman:** Tiap konteks muncul satu kali dalam soal gabungan; pendalaman tiap konteks tetap berada pada babnya masing-masing dan tidak diulang di sini.
- **Istilah dan definisi:** Soal gabungan adalah soal yang bagian-bagiannya menuntut alat turunan yang berbeda; kesesuaian alat berarti aturan yang dipilih cocok dengan cara fungsi atau besaran disajikan.
- **Notasi:** Kemiringan parametrik ditulis dy/dx = (dy/dt)/(dx/dt), laju berkaitan ditulis dA/dt = 2 pi r dr/dt, dan tanda kemiringan grafik dibaca dari arah naik turun kurva.
- **Persamaan atau metode:** Pertama kenali sajian tiap bagian soal, lalu pasangkan grafik dengan pembacaan tanda, besaran berubah dengan laju berkaitan dA/dt = 2 pi r dr/dt, dan kurva parametrik dengan dy/dx = (dy/dt)/(dx/dt) yang pada contohnya bernilai = 3, kemudian kerjakan tiap bagian dengan alat pasangannya sampai selesai.
- **Asumsi dan batas:** Soal gabungan tidak memperkenalkan konteks baru; analisis kurva lengkap dari grafik tidak dibahas di sini karena tuntas di: Buku 06 Bab 5.
- **Contoh penerapan:** Contoh pertama: lingkaran yang membesar dengan dr/dt = 0,2 pada domain waktu pengisian mempunyai laju luas 2 pi saat r = 5, dibaca bersama kemiringan grafik jari-jarinya yang positif; contoh kedua: kurva x = t^2 dan y = t^3 mempunyai kemiringan 3 pada t = 2, dan pemasangan alat dengan sajian itu berlaku pada ketiga konteks.
- **Kesalahan umum:** Pembaca memakai satu alat yang paling dikuasai untuk semua bagian soal tanpa membaca cara besaran disajikan; pembaca membaca kemiringan grafik sebagai nilai fungsi karena tertukar antara kurva dan turunannya
- **Keterkaitan:** Soal gabungan ini merangkum alat dari Bab 7 buku ini, sedangkan pembacaan grafik yang menjadi konteks pertamanya dilatih pada Buku 02 Bab 20.

</details>

<details>
<summary><strong>E. Kasus batas: fungsi majemuk yang tidak terturunkan pada satu titik domainnya</strong></summary>

**Catatan:** Pembaca mampu menyimpulkan ketakterturunan sebuah fungsi majemuk campuran pada satu titik domainnya dengan menelusuri titik tempat satu penyusunnya tidak terturunkan. Bahannya kasus batas fungsi campuran nilai mutlak kali eksponensial yang tidak terturunkan pada titik nol nilai mutlaknya, penelusuran komponen penyebab, dan kesimpulan yang menyebut komponen itu secara eksplisit.

**Brief:**
- **Tujuan:** Pembaca mampu menyimpulkan ketakterturunan sebuah fungsi majemuk campuran pada satu titik domainnya dengan menelusuri titik tempat satu penyusunnya tidak terturunkan.
- **Cakupan:** Kasus batas fungsi campuran nilai mutlak kali eksponensial yang tidak terturunkan pada titik nol nilai mutlaknya, penelusuran komponen penyebab, dan kesimpulan yang menyebut komponen itu secara eksplisit.
- **Kedalaman:** Satu campuran dibedah; campuran dengan titik gagal pada hasil bagi atau akar mengikuti penelusuran yang sama.
- **Istilah dan definisi:** Komponen penyebab adalah penyusun fungsi campuran yang tidak terturunkan pada titik yang diperiksa; penelusuran komponen adalah pemeriksaan tiap penyusun pada titik itu sampai penyebabnya ditemukan.
- **Notasi:** Fungsi contoh ditulis y = |x| e^x dengan titik periksa x = 0, kemiringan sepihaknya ditulis −1 dari kiri dan 1 dari kanan sesudah faktor e^x bernilai 1 di sana.
- **Persamaan atau metode:** Pertama periksa tiap penyusun pada titik x = 0 dan temukan |x| tidak terturunkan di sana sedangkan e^x terturunkan, lalu buka cabang berdasarkan tanda x dan turunkan menjadi kemiringan kiri = −1 serta kemiringan kanan = 1 pada titik itu, kemudian simpulkan y tidak terturunkan di x = 0 karena kedua kemiringan sepihaknya berbeda.
- **Asumsi dan batas:** Kesimpulan memakai pemeriksaan sepihak pada titik gagal itu; tidak ada materi yang didelegasikan dari subbab kasus batas sintesis ini.
- **Contoh penerapan:** Contoh pertama: y = |x| e^x pada domain semua bilangan real tidak terturunkan di x = 0 walaupun faktor eksponensialnya halus di mana-mana; contoh kedua: y = √(x^2) pada domain yang sama tidak terturunkan di titik yang sama karena akarnya sama dengan nilai mutlak, dan penelusuran komponen penyebab itu berlaku pada semua campuran.
- **Kesalahan umum:** Pembaca menyatakan campuran terturunkan karena sebagian besar penyusunnya halus pada titik itu; pembaca menyalahkan faktor eksponensial yang justru terturunkan karena ia tampak paling rumit
- **Keterkaitan:** Penelusuran ini memakai penggolongan titik gagal pada Bab 12 buku ini, sedangkan campuran nilai mutlak dengan fungsi lain grafiknya dibahas pada Buku 02 Bab 13.

</details>

</details>

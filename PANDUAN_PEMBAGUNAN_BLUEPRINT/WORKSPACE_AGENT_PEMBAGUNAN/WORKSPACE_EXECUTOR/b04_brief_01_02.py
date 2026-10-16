# -*- coding: utf-8 -*-
"""b04_brief_01_02.py - naskah Brief Buku 04 Bab 1 dan Bab 2 (100 field).

Bab 1: definisi turunan, kemiringan garis singgung, laju sesaat, titik sudut.
Bab 2: turunan dari definisi untuk pangkat bulat, akar, pangkat pecahan, 1/x.

Angka yang dipakai sudah dihitung dengan python3 sebelum ditulis:
f(x)=x^2-3x pada a=1 memberi f'(1) = -1; garis sekan x^2 antara x=2 dan
x=3 berkemiringan 5; turunan akar kuadrat pada x=4 adalah 0,25; turunan
1/x pada x=2 adalah -0,25. Anggaran R1: Bab 1 dan Bab 2 tidak memakai
rujukan maju "Bab N buku ini" sama sekali; rujukan internal memakai
"Subbab X di bab ini" dan rujukan mundur ke bab yang sudah lewat.
"""
BRIEF = {
1: {
"A": {
"Tujuan": "Pembaca mampu menyusun hasil bagi beda hingga dari sebuah fungsi pada selang yang diberikan dan menafsirkan nilainya sebagai kemiringan garis sekan yang menghubungkan dua titik kurva.",
"Cakupan": "Garis sekan yang menghubungkan titik (a, f(a)) dan (a+h, f(a+h)), hasil bagi beda hingga (f(a+h) − f(a)) dibagi h, dan kemiringan rata-rata sebuah fungsi pada selang tertutup.",
"Kedalaman": "Pembahasan berhenti pada penyusunan dan penafsiran hasil bagi; pengambilan limit h menuju 0 belum dilakukan di sini karena itu pekerjaan Subbab B bab ini.",
"Istilah dan definisi": "Garis sekan adalah garis lurus yang memotong kurva pada dua titik; hasil bagi beda hingga adalah selisih nilai fungsi dibagi selisih nilai masukan pada selang yang sama.",
"Notasi": "Masukan awal ditulis a, langkah selangnya ditulis h, nilai fungsi ditulis f(a) dan f(a+h), dan kemiringan garis sekan ditulis m sekan supaya berbeda dari kemiringan garis singgung.",
"Persamaan atau metode": "Pertama tentukan dua titik kurva (a, f(a)) dan (a+h, f(a+h)), lalu hitung m sekan = (f(a+h) − f(a)) / h dan sederhanakan bentuknya sampai h pada penyebut tercoret, misalnya untuk f(x) = x^2 diperoleh m sekan = 2a + h.",
"Asumsi dan batas": "Fungsi dianggap terdefinisi pada seluruh selang dari a sampai a+h dan h dianggap tidak nol; tidak ada materi yang didelegasikan dari subbab pembuka ini.",
"Contoh penerapan": "Contoh pertama: untuk f(x) = x^2 pada domain x dari 2 sampai 3, kemiringan sekannya (9 − 4) / 1 = 5; contoh kedua: untuk fungsi yang sama dari 2 sampai 2,5, kemiringannya (6,25 − 4) / 0,5 = 4,5 dan berlaku pada selang yang lebih sempit itu.",
"Kesalahan umum": "Pembaca menukar urutan selisih pada pembilang sehingga tanda kemiringan terbalik dari yang seharusnya; pembaca memakai h = 0 pada hasil bagi sehingga memperoleh pembagian oleh nol yang tidak terdefinisi",
"Keterkaitan": "Hasil bagi ini menjadi bahan baku definisi turunan pada Subbab B di bab ini, sedangkan penyederhanaan aljabarnya sendiri sudah dilatih pada Buku 01 Bab 23.",
},
"B": {
"Tujuan": "Pembaca mampu menuliskan definisi turunan pada satu titik sebagai limit hasil bagi beda hingga dan menghitungnya untuk fungsi kuadrat sederhana sampai memperoleh satu bilangan kemiringan.",
"Cakupan": "Definisi f'(a) = limit h menuju 0 dari (f(a+h) − f(a)) / h, syarat limit kiri dan kanan pada definisi itu, dan perhitungan lengkap untuk fungsi pangkat dua serta fungsi linear-kuadrat campuran.",
"Kedalaman": "Turunan dihitung hanya pada satu titik bernama a; turunan sebagai fungsi yang berlaku untuk semua x ditunda ke Subbab C di bab ini supaya dua gagasan itu tidak tercampur.",
"Istilah dan definisi": "Turunan f pada titik a adalah nilai limit hasil bagi beda hingga bila limit itu ada; fungsi disebut terturunkan pada a bila limit dari arah kiri dan kanan pada titik itu sama.",
"Notasi": "Turunan pada satu titik ditulis f'(a) dengan tanda aksen, peubah langkah ditulis h yang menuju 0, dan syarat keberadaannya ditulis sebagai limit dua arah pada titik a.",
"Persamaan atau metode": "Pertama susun f'(a) = limit dari (f(a+h) − f(a)) / h, lalu uraikan f(a+h) dan sederhanakan pembilangnya sampai faktor h dapat dicoret, kemudian substitusikan h = 0, misalnya f(x) = x^2 − 3x memberi f'(1) = limit dari (−h + h^2) / h = −1.",
"Asumsi dan batas": "Fungsi wajib terdefinisi pada lingkungan dua arah di sekitar a dan limitnya wajib ada; teknik membuktikan limit secara epsilon-delta tidak dibahas di sini karena tuntas di: Buku 03 Bab 2.",
"Contoh penerapan": "Contoh pertama: f(x) = x^2 pada domain semua bilangan real dan titik a = 2 memberi f'(2) = 4; contoh kedua: f(x) = x^2 − 3x pada titik a = 1 memberi f'(1) = −1, dan kedua hasil ini berlaku sebagai kemiringan setempat pada titiknya masing-masing.",
"Kesalahan umum": "Pembaca mensubstitusikan h = 0 sebelum mencoret h pada penyebut sehingga memperoleh bentuk 0/0 lalu menyerah; pembaca menulis hasil limit sebagai fungsi dari h padahal h sudah dilenyapkan oleh limit",
"Keterkaitan": "Bentuk umum untuk sembarang titik x dibangun pada Subbab C di bab ini, sedangkan gagasan limit yang dipakai di sini ditetapkan pada Buku 03 Bab 2.",
},
"C": {
"Tujuan": "Pembaca mampu menjalankan definisi turunan dengan titik umum x sehingga diperoleh rumus turunan sebagai fungsi baru, lalu memakai rumus itu untuk menilai kemiringan pada titik mana pun.",
"Cakupan": "Peralihan dari f'(a) ke f'(x), turunan sebagai fungsi yang domainnya adalah himpunan titik tempat limitnya ada, dan pembacaan nilai f'(x) sebagai kemiringan setempat.",
"Kedalaman": "Rumus turunan diturunkan untuk fungsi pangkat dua dan pangkat tiga saja; aturan umum untuk keluarga fungsi lain dibangun bertahap mulai dari aturan yang didefinisikan pada Bab 2 buku ini.",
"Istilah dan definisi": "Fungsi turunan f' adalah fungsi baru yang memetakan tiap x ke kemiringan kurva f pada titik itu; domain f' dapat lebih kecil daripada domain f dan tidak pernah lebih besar.",
"Notasi": "Turunan sebagai fungsi ditulis f'(x) atau dy/dx bila fungsi dinyatakan sebagai y = f(x), dan nilai pada titik tertentu ditulis f'(a) dengan a menggantikan x pada rumus itu.",
"Persamaan atau metode": "Pertama tulis f'(x) = limit dari (f(x+h) − f(x)) / h, lalu uraikan f(x+h) dan coret faktor h yang sama, kemudian masukkan h = 0, misalnya f(x) = x^3 memberi f'(x) = limit dari (3x^2 h + 3x h^2 + h^3) / h = 3x^2.",
"Asumsi dan batas": "Rumus yang diperoleh hanya berlaku pada x tempat limit definisinya ada; penurunan rumus untuk pangkat yang lebih umum tidak dibahas di sini karena tuntas di: aturan pangkat pada bab turunan dari definisi di buku ini.",
"Contoh penerapan": "Contoh pertama: f(x) = x^3 pada domain semua bilangan real memberi f'(x) = 3x^2 sehingga f'(2) = 12; contoh kedua: f(x) = x^2 memberi f'(x) = 2x sehingga f'(−3) = −6, dan kedua nilai berlaku sebagai kemiringan kurva pada titiknya.",
"Kesalahan umum": "Pembaca menganggap f'(x) sebuah bilangan padahal ia fungsi yang nilainya berubah mengikuti x; pembaca memakai rumus turunan pada titik yang berada di luar domain fungsi asalnya",
"Keterkaitan": "Makna geometris dan fisis rumus ini ditafsirkan pada Subbab D di bab ini, sedangkan perhitungan limit satu sisi yang menopangnya dibahas pada Buku 03 Bab 3.",
},
"D": {
"Tujuan": "Pembaca mampu menafsirkan nilai turunan pada satu titik sebagai kemiringan garis singgung kurva dan sebagai laju perubahan sesaat, serta menyusun persamaan garis singgung dari nilai itu.",
"Cakupan": "Garis singgung sebagai garis yang kemiringannya f'(a) dan melalui titik (a, f(a)), laju sesaat sebagai limit laju rata-rata, dan pembacaan tanda turunan sebagai arah perubahan sesaat.",
"Kedalaman": "Persamaan garis singgung disusun hanya bila kemiringannya sudah dihitung dari definisi; teknik garis singgung dan garis normal untuk kurva umum ditunda ke bab garis singgung dan garis normal buku ini.",
"Istilah dan definisi": "Garis singgung kurva pada titik (a, f(a)) adalah garis melalui titik itu yang kemiringannya sama dengan turunan di sana; laju sesaat adalah limit laju perubahan rata-rata pada selang yang menyempit ke satu saat.",
"Notasi": "Persamaan garis singgung ditulis y − f(a) = f'(a) (x − a), laju sesaat besaran s terhadap waktu ditulis ds/dt, dan satuan laju ditulis sebagai satuan besaran per satuan waktu.",
"Persamaan atau metode": "Pertama hitung f'(a) sebagai kemiringan, lalu tulis y − f(a) = f'(a)(x − a) dan sederhanakan ruas kanannya, misalnya f(x) = x^2 pada a = 1 memberi garis singgung y − 1 = 2(x − 1) atau y = 2x − 1.",
"Asumsi dan batas": "Penafsiran laju memakai besaran yang berubah kontinu terhadap waktu; penurunan persamaan garis dari dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 8.",
"Contoh penerapan": "Contoh pertama: pada f(x) = x^2 dengan domain semua bilangan real, garis singgung di titik (1, 1) adalah y = 2x − 1; contoh kedua: jarak s(t) = t^2 meter pada saat t = 3 detik memberi laju sesaat 6 meter per detik, berlaku pada saat itu juga.",
"Kesalahan umum": "Pembaca menyusun garis singgung dengan kemiringan laju rata-rata pada selang lebar, bukan turunan pada titiknya; pembaca menafsirkan turunan negatif sebagai besar laju padahal tanda itu menunjukkan arah penurunan besaran",
"Keterkaitan": "Persamaan garis singgung ini diperumum ke kurva apa pun yang persamaannya didefinisikan pada Bab 4 buku ini, sedangkan laju rata-rata yang menjadi titik tolaknya sudah dibahas pada Buku 01 Bab 23.",
},
"E": {
"Tujuan": "Pembaca mampu menunjukkan bahwa fungsi nilai mutlak tidak terturunkan pada titik sudutnya dengan menghitung kemiringan sekan dari kiri dan dari kanan lalu membandingkan kedua limit sepihak itu.",
"Cakupan": "Kasus batas titik sudut tajam pada grafik fungsi nilai mutlak, kemiringan sekan kiri dan kanan pada titik sudut, dan kesimpulan bahwa turunan tidak ada bila kedua kemiringan sepihak itu berbeda.",
"Kedalaman": "Kasus yang dibedah hanya titik sudut dari fungsi nilai mutlak yang digeser; klasifikasi umum ketakterturunan dikerjakan tuntas pada bab keterdiferensialan buku ini.",
"Istilah dan definisi": "Titik sudut tajam adalah titik pada grafik tempat arah kurva berubah mendadak; turunan sepihak adalah limit hasil bagi beda hingga yang h-nya menuju 0 dari satu arah saja.",
"Notasi": "Fungsi contoh ditulis f(x) = |x − 2| dengan titik sudut di x = 2, kemiringan sepihak kiri ditulis f'(2−) dan kemiringan sepihak kanan ditulis f'(2+) supaya keduanya dapat dibandingkan.",
"Persamaan atau metode": "Pertama hitung limit sepihak kiri (f(2+h) − f(2)) / h untuk h negatif dan diperoleh −1, lalu hitung limit sepihak kanan untuk h positif dan diperoleh 1, kemudian simpulkan f'(2) tidak ada karena −1 ≠ 1.",
"Asumsi dan batas": "Pemeriksaan memakai definisi sepihak pada titik sudut itu sendiri; pembahasan garis singgung yang tidak tunggal pada bentuk kurva lain tidak dibahas di sini karena tuntas di: bab garis singgung kurva umum pada buku ini.",
"Contoh penerapan": "Contoh pertama: f(x) = |x − 2| pada domain semua bilangan real tidak terturunkan di x = 2 karena kemiringan kirinya −1 dan kanannya 1; contoh kedua: f(x) = |x| + 3 pada titik x = 0 menunjukkan pola yang sama dan berlaku untuk semua titik sudut sejenis.",
"Kesalahan umum": "Pembaca menyatakan fungsi tidak kontinu pada titik sudut padahal fungsi nilai mutlak kontinu di sana; pembaca mengambil satu arah saja lalu menyimpulkan turunan ada dari kemiringan sepihak itu",
"Keterkaitan": "Pemeriksaan sepihak ini diperluas menjadi telaah keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan sifat grafik nilai mutlaknya sendiri sudah digambar pada Buku 02 Bab 13.",
},
},
2: {
"A": {
"Tujuan": "Pembaca mampu menurunkan fungsi pangkat bulat dari definisi limit dengan menguraikan (x+h) berpangkat n, lalu membaca pola hasilnya sebagai aturan pangkat untuk pangkat bulat positif.",
"Cakupan": "Penguraian binomial sederhana untuk pangkat dua, tiga, dan empat, pencoretan faktor h pada hasil bagi beda hingga, dan pola turunan x^n menjadi n x^(n−1) untuk n bulat positif.",
"Kedalaman": "Pembuktian dibatasi pada pangkat bulat positif kecil yang uraian binomialnya masih tertulis penuh; aturan pangkat untuk pangkat real dibuktikan kemudian lewat diferensiasi logaritmik buku ini.",
"Istilah dan definisi": "Aturan pangkat adalah rumus turunan fungsi pangkat yang menyatakan turunan x^n sama dengan n dikali x^(n−1); uraian binomial adalah penjabaran (x+h)^n menjadi suku-suku berpangkat menurun.",
"Notasi": "Pangkat ditulis n sebagai bilangan bulat positif, hasil bagi beda hingga ditulis ((x+h)^n − x^n) / h, dan turunan fungsi pangkat ditulis d/dx x^n = n x^(n−1).",
"Persamaan atau metode": "Pertama uraikan (x+h)^n dan kurangkan x^n, lalu faktorkan h dari seluruh pembilang dan coret dengan penyebutnya, kemudian masukkan h = 0, misalnya n = 3 memberi turunan = limit dari (3x^2 h + 3x h^2 + h^3) / h = 3x^2.",
"Asumsi dan batas": "Pangkat n dianggap bilangan bulat positif dan x bebas pada seluruh bilangan real; pembuktian untuk pangkat pecahan tidak dibahas di sini karena tuntas di: Subbab C di bab ini.",
"Contoh penerapan": "Contoh pertama: f(x) = x^4 pada domain semua bilangan real memberi f'(x) = 4x^3 sehingga f'(1) = 4; contoh kedua: f(x) = x^2 memberi f'(−2) = −4, dan kedua hasil berlaku pada seluruh domain pangkat bulatnya.",
"Kesalahan umum": "Pembaca menurunkan pangkat dengan mengalikan koefisien tetapi lupa mengurangi pangkatnya satu; pembaca mencoret h sebelum mengurangkan x^n sehingga suku pertama hilang tanpa alasan",
"Keterkaitan": "Pola yang sama dijalankan untuk fungsi akar pada Subbab B di bab ini, sedangkan penguraian pangkat yang dipakai di sini dilatih pada Buku 01 Bab 4.",
},
"B": {
"Tujuan": "Pembaca mampu menurunkan fungsi akar kuadrat dari definisi limit dengan merasionalkan pembilang memakai perkalian sekawan, sampai diperoleh rumus turunan satu per dua akar x.",
"Cakupan": "Hasil bagi beda hingga untuk fungsi akar kuadrat, perkalian sekawan (√(x+h) + √x) untuk menghilangkan akar pada pembilang, dan rumus turunan akar kuadrat beserta domain berlakunya.",
"Kedalaman": "Teknik sekawan dijalankan penuh untuk akar kuadrat; akar pangkat tiga dan akar umum ditunda karena memerlukan identitas faktorisasi yang berbeda.",
"Istilah dan definisi": "Sekawan dari √(x+h) − √x adalah √(x+h) + √x; merasionalkan pembilang berarti mengalikan pembilang dan penyebut dengan sekawan itu supaya akar pada pembilang lenyap.",
"Notasi": "Fungsi ditulis f(x) = √x dengan domain x ≥ 0, hasil bagi beda hingga ditulis (√(x+h) − √x) / h, dan turunannya ditulis f'(x) = 1 / (2√x) untuk x > 0.",
"Persamaan atau metode": "Pertama kalikan hasil bagi dengan sekawan (√(x+h) + √x) / (√(x+h) + √x) sehingga pembilang menjadi (x + h) − x = h, lalu coret h dan masukkan h = 0, sehingga diperoleh f'(x) = 1 / (2√x).",
"Asumsi dan batas": "Rumus hanya berlaku untuk x > 0 karena pada x = 0 penyebutnya nol; sifat akar dan perkalian sekawan sebagai alat aljabar tidak dibahas di sini karena tuntas di: Buku 01 Bab 7.",
"Contoh penerapan": "Contoh pertama: f(x) = √x pada domain x > 0 memberi f'(4) = 1 / (2 · 2) = 0,25; contoh kedua: pada x = 9 diperoleh f'(9) = 1 / 6, dan kedua nilai berlaku hanya pada bagian dalam domain akarnya.",
"Kesalahan umum": "Pembaca mengalikan sekawan hanya pada pembilang sehingga nilai hasil bagi berubah; pembaca memakai rumus turunan akar pada x = 0 dan menerima penyebut nol sebagai jawaban",
"Keterkaitan": "Teknik yang sama diperluas ke pangkat pecahan pada Subbab C di bab ini, sedangkan penafsiran kemiringan hasilnya mengikuti makna garis singgung pada Buku 04 Bab 1.",
},
"C": {
"Tujuan": "Pembaca mampu menurunkan fungsi berpangkat pecahan dan berpangkat negatif dari definisi pada titik tertentu, serta menyatakan pada titik mana turunan itu tidak ada.",
"Cakupan": "Turunan x^(1/3) dan x^(1/2) pada titik positif dari definisi, turunan pangkat negatif lewat penulisan ulang sebagai pecahan, dan hubungan antara menyempitnya domain dengan tidak adanya turunan.",
"Kedalaman": "Perhitungan dari definisi dilakukan pada titik tertentu, bukan sebagai rumus umum; rumus umum pangkat real dibuktikan lewat diferensiasi logaritmik pada buku ini.",
"Istilah dan definisi": "Pangkat pecahan p/q berarti akar ke-q dari pangkat p; pangkat negatif berarti kebalikan dari pangkat positifnya, sehingga x^(−1) sama dengan 1/x untuk x tidak nol.",
"Notasi": "Pangkat pecahan ditulis x^(1/2) dan x^(1/3), pangkat negatif ditulis x^(−2), dan turunan pada titik a ditulis f'(a) supaya jelas bahwa hasilnya bilangan pada titik itu.",
"Persamaan atau metode": "Pertama tulis ulang pangkat pecahan sebagai akar dan pangkat negatif sebagai pecahan, lalu susun hasil bagi beda hingga pada titik a dan rasionalkan atau samakan penyebutnya, kemudian ambil limitnya, misalnya turunan x^(1/2) pada a = 9 adalah 1 / (2√9) = 1/6.",
"Asumsi dan batas": "Pangkat pecahan berpenyebut genap menuntut basis tidak negatif; pembuktian aturan pangkat untuk semua pangkat real tidak dibahas di sini karena tuntas di: aturan pangkat real yang didefinisikan pada Bab 11 buku ini.",
"Contoh penerapan": "Contoh pertama: f(x) = x^(1/3) pada domain semua bilangan real memberi f'(8) = 1 / (3 · 4) = 1/12 karena akar kubik dari 8 adalah 2; contoh kedua: f(x) = x^(−2) pada x = 1 memberi f'(1) = −2, dan keduanya berlaku pada titik yang disebut itu.",
"Kesalahan umum": "Pembaca menerapkan pola n x^(n−1) pada pangkat pecahan tanpa memeriksa domain basisnya; pembaca menganggap turunan x^(1/3) ada pada x = 0 padahal penyebut hasilnya nol di sana",
"Keterkaitan": "Kasus pangkat negatif diteruskan secara khusus pada Subbab D di bab ini, sedangkan pembacaan domain fungsi pangkatnya dilatih pada Buku 01 Bab 17.",
},
"D": {
"Tujuan": "Pembaca mampu menurunkan fungsi kebalikan satu per x dari definisi limit dengan menyamakan penyebut pada pembilang, sampai diperoleh rumus turunan negatif satu per x kuadrat.",
"Cakupan": "Hasil bagi beda hingga untuk f(x) = 1/x, penyamaan penyebut x(x+h) pada pembilang, pencoretan faktor h, dan rumus turunan −1/x^2 beserta titik pengecualiannya.",
"Kedalaman": "Satu fungsi ini dikerjakan tuntas dari definisi; aturan hasil bagi yang menggeneralisasikannya didefinisikan pada Bab 5 buku ini dan tidak dipakai lebih dulu di sini.",
"Istilah dan definisi": "Fungsi kebalikan adalah fungsi yang memetakan x ke 1/x; titik pengecualian adalah titik yang dikeluarkan dari domain karena membuat penyebut bernilai nol.",
"Notasi": "Fungsi ditulis f(x) = 1/x dengan x ≠ 0, hasil bagi ditulis (1/(x+h) − 1/x) / h, dan turunannya ditulis f'(x) = −1 / x^2 pada domain yang sama.",
"Persamaan atau metode": "Pertama samakan penyebut pembilang menjadi (x − (x+h)) / (x(x+h)) = −h / (x(x+h)), lalu coret h dengan penyebut luar dan masukkan h = 0, sehingga diperoleh f'(x) = −1 / x^2.",
"Asumsi dan batas": "Seluruh perhitungan menuntut x tidak nol dan h cukup kecil supaya x+h juga tidak nol; tidak ada materi yang didelegasikan dari subbab ini.",
"Contoh penerapan": "Contoh pertama: f(x) = 1/x pada domain x > 0 memberi f'(2) = −1/4 = −0,25; contoh kedua: pada x = −1 diperoleh f'(−1) = −1, dan kedua nilai berlaku pada cabang domainnya masing-masing.",
"Kesalahan umum": "Pembaca lupa tanda negatif yang muncul dari urutan pengurangan pada pembilang; pembaca menyatakan turunan 1/x adalah 1 lagi karena menganggap kebalikan tidak berubah saat diturunkan",
"Keterkaitan": "Fungsi ini menjadi bahan kasus batas pangkat pada Subbab E di bab ini, sedangkan bentuk umumnya sebagai hasil bagi dibangun pada Buku 04 Bab 5.",
},
"E": {
"Tujuan": "Pembaca mampu menganalisis turunan fungsi berpangkat pecahan pada titik nol domainnya dan menyimpulkan bahwa garis singgungnya tegak sehingga turunan hingga tidak ada di sana.",
"Cakupan": "Kasus batas pangkat pecahan berpenyebut genap pada titik ujung domain, perilaku hasil bagi beda hingga √h dibagi h, dan pengertian garis singgung tegak sebagai pengganti turunan hingga.",
"Kedalaman": "Analisis berhenti pada kesimpulan garis singgung tegak; penggolongan lengkap titik tempat turunan tidak ada dikerjakan pada bab keterdiferensialan buku ini.",
"Istilah dan definisi": "Titik ujung domain adalah titik yang hanya mempunyai lingkungan sepihak di dalam domain; garis singgung tegak adalah garis vertikal yang menjadi posisi limit garis sekan bila kemiringannya membesar tanpa batas.",
"Notasi": "Fungsi contoh ditulis f(x) = √x pada domain x ≥ 0, hasil bagi pada titik nol ditulis √h / h = 1 / √h, dan kemiringan yang membesar ditulis menuju tak hingga.",
"Persamaan atau metode": "Pertama susun hasil bagi beda hingga pada a = 0 dan diperoleh √h / h, lalu sederhanakan menjadi 1 / √h dan amati nilainya membesar saat h mengecil, kemudian simpulkan kemiringan menuju tak hingga dan garis singgungnya adalah x = 0.",
"Asumsi dan batas": "Pemeriksaan hanya dari arah kanan karena domainnya sepihak; telaah turunan sepihak secara umum tidak dibahas di sini karena tuntas di: bab keterdiferensialan pada buku ini.",
"Contoh penerapan": "Contoh pertama: f(x) = √x pada domain x ≥ 0 mempunyai hasil bagi 1/√h yang bernilai 10 pada h = 0,01 dan terus membesar; contoh kedua: f(x) = x^(1/2) pada titik yang sama menunjukkan garis singgung tegak x = 0 dan berlaku sebagai kasus ujung domain.",
"Kesalahan umum": "Pembaca menulis f'(0) = tak hingga seolah tak hingga adalah bilangan turunan yang sah; pembaca memakai rumus 1/(2√x) pada x = 0 tanpa menyadari penyebutnya nol",
"Keterkaitan": "Kasus ujung domain ini menjadi satu golongan pada telaah keterdiferensialan yang didefinisikan pada Bab 12 buku ini, sedangkan gambar grafik akarnya sudah dilukis pada Buku 02 Bab 2.",
},
},
}

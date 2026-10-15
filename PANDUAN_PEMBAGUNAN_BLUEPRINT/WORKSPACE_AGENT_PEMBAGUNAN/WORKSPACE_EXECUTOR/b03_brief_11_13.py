# -*- coding: utf-8 -*-
"""Field Brief Buku 03 Bab 11, 12, dan 13 − 150 field.

Judul bab dan kelima belas judul subbab disalin dari INDEKS_B03_PENETAPAN_ULANG_2.md
baris 157-166 (Bab 11), 168-177 (Bab 12), dan 179-188 (Bab 13), yaitu blok yang
sha256-nya sudah diverifikasi cocok dengan penetapan Auditor
(3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30).

ANGKA: seluruh nilai dihitung ulang dengan python3 pada 2026-10-16 sebelum ditulis.
Nilai yang dipakai:
Bab 11  lim x² di 2 = 4; lim 3x di 2 = 6; jumlah 10; hasil kali x²(x+1) di 2 = 12;
        (x²−1)/(x+1) di 2 = 1; √(x+1) di 3 = 2 dengan √4,1 = 2,02484567 dan
        √3,9 = 1,97484177; (x³−8)/(x−2) di 2 memberi x²+2x+4 = 12;
        (1/x−1/2)/(x−2) memberi −0,23809524 dari x = 2,1 dan −0,26315789 dari x = 1,9;
        floor(1−x²) memberi floor(0,75) = 0, floor(0,99) = 0, dan floor(1) = 1.
Bab 12  1/x² memberi 100, 10000, 1000000 untuk x = 0,1 / 0,01 / 0,001; 1/x memberi 10,
        100, −10, −100; (3x²+2x)/(x²−5) memberi 3,36842105 / 3,02151076 / 3,00201501
        untuk x = 10 / 100 / 1000 dan limitnya 3; √(x²+x) − x memberi 0,48808848 /
        0,49875621 / 0,49987506 dan limitnya 1/2; sin(1/x) memberi 1 pada x = 0,63661977,
        −1 pada x = 0,21220659, dan 0 pada x = 0,31830989.
Bab 13  f = x² dan g = 3x+1 di 2 memberi 4, 7, jumlah 11, hasil kali 28;
        (x²+1)/(x−3) memberi −5 di x = 2 dan 17 di x = 4; √(x²+1) memberi 1 di x = 0 dan
        3,16227766 di x = 3; √(4−x²) memberi 2 di x = 0, 0 di x = ±2, dan tidak
        terdefinisi di x = 2,1 karena 4 − 4,41 = −0,41; (x²−9)/(x−3) memberi 6,1 di
        x = 3,1 dan 5,9 di x = 2,9 dengan limit 6; (x+1)/(x−3) memberi 41 di x = 3,1 dan
        −39 di x = 2,9.

CATATAN PENULISAN: bilangan besar ditulis tanpa pemisah ribuan, sebab pemisah titik seperti
10.000 akan tertangkap larangan angka bertitik desimal pada pemeriksa field.

ANGGARAN R1 (dihitung mesin oleh periksa_indeks_b03.py, bukan diingat): sebelum berkas ini
kuotanya Bab 11 terpakai 1 dari 3, Bab 12 terpakai 0 dari 3, dan Bab 13 terpakai 1 dari 3,
semuanya dari baris indeks. Berkas ini memakai NOL rujukan maju sehingga ketiga kuota itu
tidak berubah: rujukan internalnya meninggal, yaitu ke Bab 2, 3, 5, 6, 9, 10, dan 11, atau
berupa rujukan subbab di dalam bab sendiri. Rujukan lintas buku tidak dihitung oleh R1 dan
selalu ditulis lengkap Buku NN Bab M supaya tidak menambah rujukan telanjang.

CATATAN CAKUPAN: angka_acuan_b03.md adalah hasil ekstraksi, maka berkas ini menambah field
tanpa menyentuh berkas acuan itu; pembangunan ulangnya dilakukan sesudahnya.
"""

BRIEF = {
11: {
"A": {
 "Tujuan": "Menetapkan bahwa limit jumlah dan limit hasil kali boleh dihitung dari limit masing-masing bagiannya, dengan syarat kedua limit bagian itu benar-benar ada lebih dulu",
 "Cakupan": "Bunyi hukum jumlah, selisih, dan hasil kali, syarat keberadaan limit tiap bagian, akibatnya bila salah satu bagian tidak memiliki limit, dan pemakaian berulang pada bentuk yang lebih panjang",
 "Kedalaman": "Hukum diterima sebagai pernyataan jadi lalu dipakai untuk menghitung, sedangkan bukti epsilon-delta atas tiap hukum tidak diulang pada subbab ini",
 "Istilah dan definisi": "Limit bagian adalah limit tiap suku yang dioperasikan; hukum jumlah menyatakan limit jumlah sama dengan jumlah limitnya; syarat keberadaan menuntut setiap limit bagian berupa bilangan hingga",
 "Notasi": "hukum jumlah ditulis lim (f + g) = lim f + lim g; hukum hasil kali ditulis lim (f × g) = lim f × lim g; keduanya hanya sah bila setiap limit di ruas kanan ada",
 "Persamaan atau metode": "pertama pecah bentuknya menjadi bagian-bagian yang lebih sederhana, lalu hitung limit tiap bagian secara terpisah, kemudian pastikan setiap hasilnya berupa bilangan hingga, selanjutnya jumlahkan atau kalikan hasil-hasil itu sesuai hukumnya, dan simpulkan nilai bentuk semula yaitu lim (f + g) = lim f + lim g = 4 + 6 = 10",
 "Asumsi dan batas": "Sifat aljabar bilangan real yang menjamin operasi pada ruas kanan sah dipakai begitu saja, dan landasan sifat itu tidak dibahas di sini karena tuntas di: Buku 35 Bab 1",
 "Contoh penerapan": "Contoh pertama menghitung lim (x² + 3x) untuk x menuju 2 dengan memecahnya menjadi lim x² = 4 dan lim 3x = 6 sehingga jumlahnya 10; contoh kedua menghitung lim x²(x + 1) untuk x menuju 2 dengan hasil kali 4 × 3 = 12 dan menunjukkan syarat keberadaannya terpenuhi pada kedua bagiannya",
 "Kesalahan umum": "memakai hukum jumlah pada bentuk yang salah satu bagiannya tidak memiliki limit; menjumlahkan limit bagian tanpa memeriksa apakah keduanya berupa bilangan hingga; memecah bentuk menjadi bagian yang justru lebih rumit sehingga hukumnya tidak menyederhanakan apa pun",
 "Keterkaitan": "Alat bukti yang menjamin kebenaran tiap hukum ini dibangun pada Bab 2 buku ini, sedangkan operasi jumlah, selisih, hasil kali, dan hasil bagi atas dua fungsi beserta domain irisannya dijelaskan di Buku 01 Bab 13",
},
"B": {
 "Tujuan": "Menegaskan batas yang paling sering dilanggar pada hukum hasil bagi, yaitu bahwa pembagiannya hanya sah selama limit penyebutnya bukan nol",
 "Cakupan": "Bunyi hukum hasil bagi beserta syaratnya, dua keadaan yang membuat syarat itu gagal, cara mengenali kegagalannya sebelum menghitung, dan akibatnya bagi bentuk yang tersisa",
 "Kedalaman": "Pemeriksaan syarat dikerjakan sampai pembaca dapat memutuskan hukumnya boleh dipakai atau tidak, tanpa penurunan bukti dari definisi epsilon-delta",
 "Istilah dan definisi": "Hukum hasil bagi menyatakan limit sebuah pecahan sama dengan pecahan dari kedua limitnya; penyebut lenyap berarti limit penyebutnya nol; bentuk yang tersisa sesudah kegagalan itu menuntut teknik lain",
 "Notasi": "hukumnya ditulis lim f/g = lim f dibagi lim g dengan syarat lim g ≠ 0; kegagalan syaratnya ditandai oleh lim g = 0; keadaan pembilang yang juga nol disebut bentuk tak tentu",
 "Persamaan atau metode": "pertama hitung limit pembilang dan limit penyebut secara terpisah, lalu uji apakah limit penyebutnya ≠ 0, kemudian hentikan penerapan hukum bila hasilnya nol, selanjutnya sederhanakan bentuk asalnya dengan faktorisasi atau sekawan, dan ulangi pemeriksaan syarat itu pada bentuk yang sudah sederhana",
 "Asumsi dan batas": "Penyederhanaan pecahan dan penentuan domain keabsahannya dianggap sudah dikuasai, dan keduanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 7",
 "Contoh penerapan": "Contoh pertama menghitung lim (x² − 1)/(x + 1) untuk x menuju 2 dengan limit pembilang 3 dan limit penyebut 3 sehingga hasilnya 1 karena syaratnya terpenuhi; contoh kedua menunjukkan lim (x² − 4)/(x − 2) untuk x menuju 2 yang memberi nol dibagi nol sehingga hukumnya wajib ditolak dan bentuknya disederhanakan lebih dulu",
 "Kesalahan umum": "membagi dengan limit penyebut yang nol lalu memperoleh hasil tanpa batas dan menyebutnya sebagai sebuah nilai; menyederhanakan pecahan tanpa mencatat syarat domain yang menyertainya; menganggap setiap pecahan yang pembilangnya lenyap pasti bernilai nol",
 "Keterkaitan": "Pembatalan faktor sekutu yang menjadi jalan keluar saat hukum ini gagal adalah teknik yang dibangun pada Bab 5 buku ini, sedangkan teorema sisa dan teorema faktor sebagai alat menemukan faktor pembilang dijelaskan di Buku 01 Bab 5",
},
"C": {
 "Tujuan": "Menetapkan kapan sebuah nilai limit boleh disubstitusikan langsung ke fungsi luar, yaitu hanya bila fungsi luar itu kontinu di titik yang menjadi limit fungsi dalam",
 "Cakupan": "Bentuk umum limit komposisi, letak syarat pada fungsi luar, contoh substitusi yang sah, dan contoh substitusi yang gagal karena fungsi luarnya tidak kontinu",
 "Kedalaman": "Pemeriksaan syarat fungsi luar dikerjakan sampai keputusan sah atau tidak sah diperoleh, tanpa bukti umum atas teorema limit komposisi",
 "Istilah dan definisi": "Fungsi dalam adalah fungsi yang nilainya lebih dulu dihitung; fungsi luar adalah fungsi yang menerima nilai itu sebagai masukannya; substitusi langsung berarti mengganti peubah dengan limit fungsi dalam",
 "Notasi": "bentuknya ditulis lim f(g(x)) ketika x menuju a; syarat sahnya adalah f kontinu di L dengan L = lim g(x); bila syaratnya gagal maka lim f(g(x)) ≠ f(L)",
 "Persamaan atau metode": "pertama hitung limit fungsi dalamnya yaitu L = lim g(x), lalu periksa apakah fungsi luar f kontinu di L, kemudian substitusikan bila syaratnya terpenuhi sehingga lim f(g(x)) = f(L), selanjutnya uji nilai di sekitar a dari dua arah bila syaratnya diragukan, dan simpulkan apakah substitusinya sah",
 "Asumsi dan batas": "Pengertian komposisi serta urutan penyusunan fungsi dalam dan fungsi luar diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 13",
 "Contoh penerapan": "Contoh pertama menghitung lim √(x + 1) untuk x menuju 3 dengan limit fungsi dalam 4 dan fungsi luar yang kontinu di 4 sehingga hasilnya √4 = 2, cocok dengan √(3,1 + 1) = 2,02484567 dan √(2,9 + 1) = 1,97484177; contoh kedua memakai fungsi luar berupa fungsi lantai yang tidak kontinu sehingga substitusinya wajib ditolak",
 "Kesalahan umum": "menyubstitusikan limit fungsi dalam ke fungsi luar tanpa memeriksa kekontinuan fungsi luarnya; mengira setiap fungsi luar boleh menerima substitusi langsung karena rumusnya tampak sederhana; menyimpulkan limitnya tidak ada padahal yang gagal hanyalah jalan substitusinya",
 "Keterkaitan": "Tiga syarat kekontinuan yang menjadi penentu sah tidaknya substitusi ini adalah syarat yang ditetapkan pada Bab 9 buku ini, sedangkan kebutuhan syarat fungsi luar pada aturan rantai turunan komposisi dijelaskan di Buku 04 Bab 3",
},
"D": {
 "Tujuan": "Melatih alur kerja yang benar pada bentuk yang substitusi langsungnya gagal, yaitu memecah atau menyederhanakan bentuknya lebih dulu lalu mengulang pemeriksaan syarat",
 "Cakupan": "Tanda bahwa substitusi langsung akan gagal, tiga teknik penyederhanaan yang tersedia, urutan pemakaiannya, dan pemeriksaan ulang syarat sesudah penyederhanaan",
 "Kedalaman": "Alur dikerjakan sampai nilai limit diperoleh dari bentuk yang sudah sederhana, tanpa pembahasan bentuk tak tentu selain yang muncul dari sebuah pecahan",
 "Istilah dan definisi": "Pemecahan bentuk adalah penulisan ulang sebuah ekspresi menjadi bagian-bagian yang limitnya diketahui; teknik yang tersedia meliputi faktorisasi, perkalian sekawan, dan penataan pecahan bersusun",
 "Notasi": "bentuk asal ditulis sebagai pecahan yang memberi nol dibagi nol; bentuk sederhananya ditulis sesudah pembatalan dengan syarat x ≠ a; nilainya diperoleh dari substitusi pada bentuk sederhana itu",
 "Persamaan atau metode": "pertama substitusikan titik tujuannya lalu catat bentuk yang muncul, kemudian pilih teknik penyederhanaan yang sesuai dengan bentuk itu, selanjutnya faktorkan atau kalikan dengan sekawan, lalu batalkan faktor sekutu beserta syaratnya x ≠ a, dan uji ulang apakah limit penyebutnya sudah tidak nol sebelum menyimpulkan hasilnya",
 "Asumsi dan batas": "Teknik faktorisasi dan rasionalisasi yang menjadi bahan bakunya dianggap sudah tersedia, dan keduanya tidak dibahas di sini karena tuntas di: Buku 01 Bab 6",
 "Contoh penerapan": "Contoh pertama menyelesaikan lim (x³ − 8)/(x − 2) untuk x menuju 2 dengan memfaktorkan pembilangnya menjadi (x − 2)(x² + 2x + 4) sehingga hasilnya 4 + 4 + 4 = 12; contoh kedua menyelesaikan lim (1/x − 1/2)/(x − 2) untuk x menuju 2 dengan menyatukan pecahannya, yang nilainya mendekati −0,25 dari dua sisi yaitu −0,23809524 pada x = 2,1 dan −0,26315789 pada x = 1,9",
 "Kesalahan umum": "memilih teknik penyederhanaan sebelum mengenali bentuk yang muncul sehingga pekerjaannya berputar; membatalkan faktor sekutu tanpa menuliskan syarat pengecualiannya; berhenti pada bentuk sederhana tanpa mengulang pemeriksaan syarat limit penyebutnya",
 "Keterkaitan": "Bentuk tak tentu nol dibagi nol yang menjadi pemicu seluruh alur ini dikerjakan tekniknya pada Bab 5 buku ini, sedangkan penataan pecahan bersusun menjadi satu pecahan tunggal dijelaskan di Buku 01 Bab 7",
},
"E": {
 "Tujuan": "Menunjukkan sebuah fungsi luar yang membuat substitusi langsung menghasilkan nilai yang salah, sehingga pembaca terlatih memeriksa syarat dan bukan mengandalkan bentuk",
 "Cakupan": "Fungsi lantai sebagai fungsi luar, masukan yang mendekati sebuah bilangan bulat dari bawah, nilai yang diberikan substitusi, dan nilai limit yang sebenarnya",
 "Kedalaman": "Kasus ini dikerjakan sampai selisih antara hasil substitusi dan nilai limit yang benar tampak jelas, tanpa pendaftaran seluruh fungsi yang tidak kontinu",
 "Istilah dan definisi": "Fungsi lantai memetakan sebuah bilangan ke bilangan bulat terbesar yang tidak melebihinya; pendekatan dari bawah berarti seluruh nilai masukannya lebih kecil dari titik tujuannya",
 "Notasi": "fungsi lantai ditulis floor(t); komposisinya ditulis floor(g(x)); hasil substitusinya floor(g(a)) sedangkan nilai limitnya lim floor(g(x)) dan keduanya tidak sama",
 "Persamaan atau metode": "pertama tentukan fungsi dalamnya lalu hitung limitnya yaitu L, kemudian periksa apakah L berupa sebuah bilangan bulat, selanjutnya hitung nilai floor pada masukan yang mendekati L dari bawah, lalu bandingkan dengan floor(L) hasil substitusi, dan simpulkan bahwa substitusinya gagal karena fungsi luarnya tidak kontinu di L",
 "Asumsi dan batas": "Pengertian pemetaan dan nilai sebuah fungsi di titik tertentu diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 11",
 "Contoh penerapan": "Contoh pertama memakai komposisi floor(1 − x²) untuk x menuju 0 dengan limit fungsi dalam 1, tetapi pada masukan x = 0,5 nilainya floor(0,75) = 0 dan pada x = 0,1 nilainya floor(0,99) = 0 sehingga limitnya 0; contoh kedua membandingkannya dengan hasil substitusi floor(1) = 1 untuk menunjukkan selisih sebesar 1 antara keduanya",
 "Kesalahan umum": "menyubstitusikan langsung ke fungsi lantai tanpa memeriksa arah pendekatan masukannya; menganggap fungsi lantai kontinu karena grafiknya tersusun dari ruas garis; menyimpulkan limitnya tidak ada padahal nilainya ada tetapi berbeda dari hasil substitusi",
 "Keterkaitan": "Loncatan pada fungsi lantai yang menjadi sebab kegagalan ini diukur besarnya dengan cara Bab 10 buku ini, sedangkan grafik dan notasi fungsi lantai beserta fungsi atap dijelaskan di Buku 01 Bab 18",
},
},
12: {
"A": {
 "Tujuan": "Menyatakan dengan notasi yang benar keadaan nilai fungsi yang membesar tanpa batas, sekaligus mengenali pola penyebut yang menuju nol sebagai sumber utamanya",
 "Cakupan": "Arti sebuah pernyataan limit yang bernilai tak hingga, pola penyebut yang lenyap, perbedaan pembilang yang tetap dan yang ikut lenyap, serta cara memastikan pola itu dari nilai numerik",
 "Kedalaman": "Pengenalan pola dikerjakan sampai pembaca dapat menuliskan pernyataannya dengan notasi yang benar, tanpa definisi epsilon untuk keadaan tanpa batas",
 "Istilah dan definisi": "Membesar tanpa batas berarti nilainya melewati bilangan sebesar apa pun bila masukannya cukup dekat ke titik tujuan; tak hingga bukan sebuah bilangan melainkan pernyataan tentang perilaku",
 "Notasi": "pernyataannya ditulis lim f(x) = ∞ ketika x menuju a; bila pembilangnya negatif ditulis lim f(x) = −∞; penyebut yang lenyap ditandai oleh lim g(x) = 0 dengan g(x) ≠ 0 di sekitarnya",
 "Persamaan atau metode": "pertama tulis fungsinya sebagai sebuah pecahan, lalu hitung limit penyebutnya dan pastikan hasilnya nol, kemudian periksa tanda pembilang di sekitar titik itu, selanjutnya susun daftar nilai untuk masukan yang makin dekat, dan simpulkan pernyataannya yaitu lim f(x) = ∞ atau lim f(x) = −∞ sesuai tandanya",
 "Asumsi dan batas": "Penamaan garis yang didekati sebuah kurva ketika nilainya membesar tanpa batas bukan milik buku ini dan tidak dibahas di sini karena tuntas di: Buku 06 Bab 6",
 "Contoh penerapan": "Contoh pertama memakai f(x) = 1/x² untuk x menuju 0 dengan f(0,1) = 100, f(0,01) = 10000, dan f(0,001) = 1000000 sehingga nilainya membesar tanpa batas dari kedua sisi; contoh kedua memakai −1/x² untuk masukan yang sama guna menunjukkan tandanya berbalik menjadi negatif tanpa batas",
 "Kesalahan umum": "menulis tak hingga sebagai sebuah bilangan lalu mengoperasikannya seperti bilangan biasa; menyimpulkan limitnya tanpa batas hanya karena penyebutnya nol tanpa memeriksa pembilangnya; lupa memeriksa tanda sehingga arah membesarnya keliru",
 "Keterkaitan": "Penyebut yang lenyap ketika pembilangnya tidak lenyap adalah kebalikan dari bentuk yang dikerjakan pada Bab 5 buku ini, sedangkan penyebut bernilai nol dan pengecualiannya dari domain dijelaskan di Buku 01 Bab 7",
},
"B": {
 "Tujuan": "Menunjukkan bahwa perilaku tanpa batas di sebuah titik dapat berbeda arah pada sisi kiri dan sisi kanan, sehingga pernyataannya wajib dipisah untuk tiap arah",
 "Cakupan": "Pemisahan keadaan tanpa batas menjadi sisi kiri dan sisi kanan, penentuan tandanya dari tanda penyebut, contoh kedua sisi yang berbeda, dan contoh kedua sisi yang sama",
 "Kedalaman": "Pemisahan dikerjakan sampai kedua pernyataan satu sisi tertulis dengan benar, tanpa pembahasan titik ujung domain yang hanya memiliki satu arah",
 "Istilah dan definisi": "Keadaan tanpa batas satu sisi adalah pernyataan bahwa nilainya membesar tanpa batas ketika masukan mendekati titik hanya dari satu arah; tandanya ditentukan oleh tanda pecahan di sisi itu",
 "Notasi": "sisi kanan ditulis lim f(x) = ∞ ketika x menuju a dari kanan dan sisi kiri diberi keterangan dari kiri; kedua arah yang berbeda ditulis sebagai dua pernyataan yang terpisah",
 "Persamaan atau metode": "pertama pisahkan kedua arah pendekatannya, lalu tentukan tanda penyebut pada masing-masing sisi, kemudian tentukan tanda pembilangnya, selanjutnya gabungkan kedua tanda itu untuk memperoleh arah membesarnya yaitu lim f(x) = ∞ atau lim f(x) = −∞, dan uji dengan daftar nilai pada masukan yang makin dekat dari tiap sisi",
 "Asumsi dan batas": "Nilai mutlak dipakai untuk mengukur jarak masukan ke titik tujuan, dan penafsirannya sebagai jarak antara dua titik tidak dibahas di sini karena tuntas di: Buku 01 Bab 2",
 "Contoh penerapan": "Contoh pertama memakai f(x) = 1/x untuk x menuju 0 dengan f(0,1) = 10 dan f(0,01) = 100 di sisi kanan tetapi f(−0,1) = −10 dan f(−0,01) = −100 di sisi kiri sehingga kedua arahnya berlawanan; contoh kedua memakai 1/x² untuk masukan yang sama guna menunjukkan kedua sisinya membesar ke arah positif yang sama",
 "Kesalahan umum": "menuliskan satu pernyataan tanpa batas untuk kedua sisi padahal tandanya berbeda; menentukan tanda hanya dari pembilang lalu mengabaikan tanda penyebut di sisi itu; menyamakan keadaan tanpa batas satu sisi dengan nilai fungsi di titik tersebut",
 "Keterkaitan": "Pemisahan pendekatan menjadi dua arah ini memakai pengertian yang sama dengan Bab 3 buku ini, sedangkan penafsiran selisih dua nilai sebagai jarak pada garis bilangan dijelaskan di Buku 01 Bab 2",
},
"C": {
 "Tujuan": "Menghitung nilai yang didekati sebuah fungsi ketika masukannya membesar tanpa batas, dengan membagi setiap sukunya oleh suku berderajat tertinggi pada penyebut",
 "Cakupan": "Perbedaan arah tak hingga pada masukan dan pada nilai, pembagian oleh suku dominan, tiga kemungkinan hasil menurut derajat pembilang dan penyebut, serta pembacaan hasilnya",
 "Kedalaman": "Teknik dikerjakan sampai nilainya berupa bilangan hingga atau sebuah pernyataan tanpa batas, tanpa pembuktian bahwa selisihnya menuju nol",
 "Istilah dan definisi": "Suku dominan adalah suku berderajat tertinggi pada sebuah polinomial; limit di tak hingga adalah nilai yang didekati sebuah fungsi ketika masukannya membesar tanpa batas",
 "Notasi": "pernyataannya ditulis lim f(x) = L ketika x membesar tanpa batas; pembagiannya ditulis tiap suku dibagi pangkat tertinggi penyebutnya; hasilnya L berupa sebuah bilangan hingga",
 "Persamaan atau metode": "pertama tentukan suku dominan pada penyebutnya, lalu bagilah setiap suku pembilang dan penyebut dengan suku dominan itu, kemudian hitung limit tiap suku yang masih mengandung pembagi tersebut sehingga nilainya nol, selanjutnya sederhanakan pecahan yang tersisa, dan simpulkan nilai L = hasil bagi kedua koefisien dominannya",
 "Asumsi dan batas": "Penamaan garis yang didekati sebuah kurva pada arah ini bukan milik buku ini dan tidak dibahas di sini karena tuntas di: Buku 06 Bab 8",
 "Contoh penerapan": "Contoh pertama menghitung f(x) = (3x² + 2x)/(x² − 5) untuk x yang membesar dengan membagi tiap suku oleh x² sehingga hasilnya 3, cocok dengan f(10) = 3,36842105, f(100) = 3,02151076, dan f(1000) = 3,00201501; contoh kedua menyatakan derajat pembilang yang lebih tinggi menghasilkan perilaku tanpa batas dan bukan sebuah bilangan hingga",
 "Kesalahan umum": "membagi hanya penyebutnya oleh suku dominan lalu membiarkan pembilangnya utuh; menyimpulkan hasilnya nol setiap kali pembaginya membesar tanpa memeriksa suku yang tersisa; keliru menentukan derajat tertinggi karena terpaku pada koefisien yang paling besar",
 "Keterkaitan": "Pola penyebut yang lenyap sebagai sumber perilaku tanpa batas adalah pola yang sama dengan Subbab A di bab ini, sedangkan pembacaan perilaku ujung kurva dari suku berderajat tertinggi dijelaskan di Buku 01 Bab 20",
},
"D": {
 "Tujuan": "Menangani bentuk selisih dua suku yang keduanya membesar tanpa batas, karena pengurangan dua keadaan tanpa batas tidak dapat disimpulkan secara langsung",
 "Cakupan": "Ciri sebuah bentuk selisih akar, perkalian dengan sekawan sebagai jalan keluarnya, penyederhanaan yang menghasilkan pecahan, dan penerapan teknik suku dominan sesudahnya",
 "Kedalaman": "Penanganan dikerjakan sampai nilainya berupa bilangan hingga, tanpa pembahasan bentuk tak tentu lain yang melibatkan fungsi trigonometri",
 "Istilah dan definisi": "Selisih akar adalah bentuk pengurangan dua ekspresi yang masing-masing membesar tanpa batas; sekawannya adalah bentuk yang sama dengan tanda tengahnya dibalik; hasil keduanya menghilangkan akarnya",
 "Notasi": "bentuknya ditulis √(x² + x) − x; sekawannya ditulis √(x² + x) + x; hasil kalinya (x² + x) − x² = x sehingga bentuk asalnya menjadi x dibagi sekawannya",
 "Persamaan atau metode": "pertama tuliskan bentuk selisih akarnya, lalu kalikan pembilang dan penyebut dengan sekawannya, kemudian sederhanakan hasil kalinya sehingga akarnya hilang, selanjutnya bagi tiap suku dengan suku dominan pada penyebut yang baru, dan simpulkan nilai akhirnya yaitu lim = 1/2",
 "Asumsi dan batas": "Perkalian sekawan dan pola selisih pangkat yang menjadi alat utamanya diterima sebagai bahan yang sudah tersedia, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 6",
 "Contoh penerapan": "Contoh pertama menghitung √(x² + x) − x untuk x yang membesar dan memperoleh 0,48808848 pada x = 10, 0,49875621 pada x = 100, serta 0,49987506 pada x = 1000 sehingga mendekati 1/2; contoh kedua menunjukkan pengurangan langsung tanpa sekawan memberi bentuk yang tidak dapat disimpulkan sehingga jalannya buntu",
 "Kesalahan umum": "mengurangkan dua keadaan tanpa batas lalu menyimpulkan hasilnya nol; mengalikan dengan sekawan hanya pada salah satu ruas sehingga kesamaannya rusak; berhenti pada bentuk pecahan tanpa melanjutkan pembagian oleh suku dominannya",
 "Keterkaitan": "Rasionalisasi dengan sekawan yang menjadi kunci bentuk ini adalah teknik yang sama dengan Bab 5 buku ini, sedangkan sekawan kuadrat dan pola selisih kuadrat untuk merasionalkan dijelaskan di Buku 01 Bab 4",
},
"E": {
 "Tujuan": "Menutup bab ini dengan sebuah fungsi yang berosilasi tanpa redaman di titik nol, untuk menunjukkan bahwa mendekati sebuah titik tidak selalu berarti mendekati satu nilai",
 "Cakupan": "Perilaku sinus dengan argumen yang membesar tanpa batas, dua kelompok masukan yang memberi nilai berbeda, alasan limitnya tidak ada, dan pembedanya dari osilasi yang teredam",
 "Kedalaman": "Penolakan dikerjakan sampai dua kelompok masukan dengan nilai berbeda ditemukan, tanpa pembahasan fungsi lain yang berosilasi tanpa batas",
 "Istilah dan definisi": "Osilasi tanpa redaman adalah keadaan nilai yang berayun antara dua batas tanpa selisih yang mengecil; redaman adalah faktor yang memaksa amplitudo ayunannya menuju nol",
 "Notasi": "fungsinya ditulis sin(1/x) untuk x ≠ 0; kelompok masukan pertama memberi nilai 1 dan kelompok kedua memberi nilai −1; pernyataan penolakannya ditulis limitnya tidak ada",
 "Persamaan atau metode": "pertama tentukan masukan yang membuat argumennya sebuah kelipatan tertentu, lalu susun dua kelompok masukan yang keduanya menuju nol, kemudian hitung nilai fungsinya pada tiap kelompok yaitu sin(π/2) = 1 dan sin(3π/2) = −1, selanjutnya uji apakah kedua kelompok itu memberi nilai yang sama, dan simpulkan limitnya tidak ada",
 "Asumsi dan batas": "Sifat periodik sinus yang membuat ayunannya berulang diterima sebagai bahan baca, dan sifat itu tidak dibahas di sini karena tuntas di: Buku 01 Bab 14",
 "Contoh penerapan": "Contoh pertama memakai sin(1/x) dengan masukan x = 0,63661977 yang memberi argumen π/2 dan nilai 1, lalu masukan x = 0,21220659 yang memberi argumen 3π/2 dan nilai −1, padahal keduanya menuju nol; contoh kedua memakai masukan x = 0,31830989 yang memberi nilai 0 untuk menunjukkan ayunannya melewati setiap nilai di antara −1 dan 1",
 "Kesalahan umum": "menyatakan limitnya nol karena fungsinya terbatas di antara −1 dan 1; mengira osilasi yang cepat sama saja dengan osilasi yang teredam; memakai tabel nilai yang terlalu jarang sehingga ayunannya tidak tampak sama sekali",
 "Keterkaitan": "Osilasi dengan amplitudo meredam yang menjadi pembanding kasus ini dijepit memakai teorema pada Bab 6 buku ini, sedangkan ukuran radian dan nilai eksak sudut istimewa pada sinus dijelaskan di Buku 01 Bab 15",
},
},
13: {
"A": {
 "Tujuan": "Menularkan sifat kontinu dari fungsi-fungsi penyusun ke fungsi hasil operasinya, sehingga sebuah fungsi baru tidak perlu diuji dari definisi setiap kali",
 "Cakupan": "Bunyi sifat penularan pada jumlah dan hasil kali, syarat yang wajib dipenuhi tiap penyusun, contoh penerapannya pada polinomial, dan batas keberlakuan sifat itu",
 "Kedalaman": "Penularan dipakai sampai kekontinuan sebuah polinomial dinyatakan, tanpa bukti epsilon-delta atas sifat penularan itu sendiri",
 "Istilah dan definisi": "Penularan sifat adalah penurunan kekontinuan sebuah fungsi baru dari kekontinuan penyusunnya; polinomial adalah jumlah hasil kali fungsi identitas dan fungsi konstan",
 "Notasi": "bila f dan g kontinu di a maka (f + g) dan (f × g) ikut kontinu di a; jumlah keduanya ditulis (f + g)(x) = f(x) + g(x) dan hasil kalinya (f × g)(x) = f(x) × g(x)",
 "Persamaan atau metode": "pertama daftar seluruh fungsi penyusunnya, lalu uji kekontinuan tiap penyusun di titik yang diperiksa, kemudian nyatakan bahwa jumlah dan hasil kalinya ikut kontinu yaitu (f + g)(a) = f(a) + g(a), selanjutnya susun fungsi barunya dari operasi yang tersedia, dan simpulkan kekontinuannya tanpa menghitung limit dari definisi",
 "Asumsi dan batas": "Sifat aljabar bilangan real yang menjadi landasan penularan ini diterima begitu saja, dan landasan itu tidak dibahas di sini karena tuntas di: Buku 35 Bab 1",
 "Contoh penerapan": "Contoh pertama memakai f(x) = x² dan g(x) = 3x + 1 yang keduanya kontinu di mana pun, sehingga pada x = 2 diperoleh (f + g)(2) = 4 + 7 = 11 dan (f × g)(2) = 4 × 7 = 28 tanpa perlu menguji limitnya; contoh kedua menyimpulkan setiap polinomial kontinu untuk semua x karena tersusun dari fungsi identitas dan fungsi konstan",
 "Kesalahan umum": "menerapkan penularan sifat pada penyusun yang kekontinuannya belum diuji; menganggap hasil kali dua fungsi yang tidak kontinu pasti tidak kontinu pula; lupa bahwa penularan ini berlaku titik demi titik dan bukan otomatis untuk seluruh selang",
 "Keterkaitan": "Hukum aljabar limit yang menjadi dasar penularan sifat ini ditetapkan pada Bab 11 buku ini, sedangkan jumlah, selisih, dan hasil kali dua fungsi beserta domain irisannya dijelaskan di Buku 01 Bab 13",
},
"B": {
 "Tujuan": "Melengkapi penularan sifat pada operasi bagi, dengan penekanan bahwa kekontinuan sebuah hasil bagi hanya berlaku di tempat penyebutnya tidak lenyap",
 "Cakupan": "Bunyi sifat penularan pada hasil bagi, syarat penyebutnya, cara menentukan selang keberlakuannya, dan contoh fungsi rasional beserta domain kekontinuannya",
 "Kedalaman": "Penularan dikerjakan sampai domain kekontinuan sebuah fungsi rasional dinyatakan, tanpa pembahasan jenis kecacatan di titik yang dikecualikan",
 "Istilah dan definisi": "Penyebut lenyap berarti nilai penyebutnya nol di titik itu; domain kekontinuan adalah himpunan titik tempat fungsinya kontinu; fungsi rasional adalah hasil bagi dua polinomial",
 "Notasi": "bila f dan g kontinu di a dan g(a) ≠ 0 maka f/g kontinu di a; domain kekontinuannya dinyatakan sebagai himpunan semua x dengan g(x) ≠ 0",
 "Persamaan atau metode": "pertama tulis fungsinya sebagai hasil bagi dua fungsi yang sudah diketahui kontinu, lalu tentukan himpunan titik tempat penyebutnya lenyap yaitu g(x) = 0, kemudian keluarkan titik-titik itu dari domain kekontinuan, selanjutnya uji sebuah titik di dalam domain itu dengan tiga syarat kekontinuan, dan simpulkan selang tempat fungsinya kontinu",
 "Asumsi dan batas": "Penentuan tanda sebuah polinomial pada tiap interval dipakai untuk menyatakan selangnya, dan caranya tidak dibahas di sini karena tuntas di: Buku 01 Bab 3",
 "Contoh penerapan": "Contoh pertama memakai (x² + 1)/(x − 3) yang kontinu untuk setiap x kecuali 3, dengan nilai −5 pada x = 2 dan 17 pada x = 4; contoh kedua memeriksa titik x = 3 yang wajib dikeluarkan dari domain kekontinuan karena penyebutnya lenyap sedangkan pembilangnya bernilai 10",
 "Kesalahan umum": "menyatakan sebuah fungsi rasional kontinu di mana pun tanpa mengecualikan pembuat nol penyebutnya; mengira kekontinuan hasil bagi tetap berlaku selama pembilangnya tidak nol; menuliskan domain kekontinuan sebagai seluruh bilangan real karena rumusnya tampak sederhana",
 "Keterkaitan": "Tiga syarat yang diuji pada sebuah titik di dalam domain ini adalah syarat yang sama dengan Bab 9 buku ini, sedangkan penyebut bernilai nol dan penentuan domain keabsahan sebuah pecahan dijelaskan di Buku 01 Bab 7",
},
"C": {
 "Tujuan": "Menetapkan bahwa komposisi dua fungsi kontinu ikut kontinu, sekaligus menegaskan bahwa syaratnya terletak pada fungsi luar tepat di nilai yang didekati fungsi dalam",
 "Cakupan": "Bunyi sifat penularan pada komposisi, letak syarat pada fungsi luar, contoh komposisi yang sah, dan contoh yang gagal karena fungsi luarnya tidak kontinu",
 "Kedalaman": "Penularan dipakai sampai kekontinuan sebuah fungsi majemuk dinyatakan, tanpa bukti umum yang memakai urutan epsilon dan delta",
 "Istilah dan definisi": "Komposisi adalah fungsi yang nilainya diperoleh dengan memasukkan keluaran fungsi dalam ke fungsi luar; syaratnya menuntut fungsi luar kontinu tepat di nilai yang didekati fungsi dalam",
 "Notasi": "komposisinya ditulis (f ∘ g)(x) = f(g(x)); bila g kontinu di a dan f kontinu di g(a) maka f ∘ g kontinu di a; nilai perantaranya ditulis g(a) = L",
 "Persamaan atau metode": "pertama identifikasi fungsi dalam dan fungsi luarnya, lalu uji kekontinuan fungsi dalam di titik yang diperiksa, kemudian hitung nilai fungsi dalam di titik itu yaitu g(a) = L, selanjutnya uji kekontinuan fungsi luar tepat di L, dan simpulkan kekontinuan komposisinya bila keduanya terpenuhi",
 "Asumsi dan batas": "Pengertian komposisi serta penguraian fungsi majemuk menjadi dua penyusunnya diterima sebagai bahan yang sudah dikenal, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 13",
 "Contoh penerapan": "Contoh pertama memakai √(x² + 1) yang merupakan komposisi fungsi dalam x² + 1 dan fungsi luar akar, keduanya kontinu sehingga hasilnya kontinu untuk semua x dengan nilai 1 pada x = 0 dan 3,16227766 pada x = 3; contoh kedua mengganti fungsi luarnya dengan fungsi lantai untuk menunjukkan sebuah komposisi yang gagal kontinu",
 "Kesalahan umum": "menguji kekontinuan fungsi luar di titik a dan bukan di nilai fungsi dalam pada titik itu; menganggap sebuah komposisi selalu kontinu karena kedua fungsinya tampak sederhana; lupa memeriksa domain fungsi luar sehingga komposisinya ditulis di luar daerah asalnya",
 "Keterkaitan": "Syarat pada fungsi luar yang dipakai di sini adalah syarat yang sama dengan yang ditetapkan pada Bab 11 buku ini, sedangkan peran syarat itu pada aturan rantai turunan sebuah komposisi dijelaskan di Buku 04 Bab 3",
},
"D": {
 "Tujuan": "Menyatakan domain kekontinuan seluruh fungsi elementer dari sejumlah kecil fungsi dasar, sehingga pembaca tidak perlu menguji tiap fungsi dari definisinya",
 "Cakupan": "Daftar fungsi dasar beserta domain kekontinuannya, cara menyusun fungsi majemuk dari daftar itu, perlakuan titik ujung domain, dan contoh penentuan domainnya",
 "Kedalaman": "Penyusunan daftar dikerjakan sampai domain kekontinuan sebuah fungsi majemuk dapat dinyatakan, tanpa penurunan kekontinuan fungsi trigonometri dari definisinya",
 "Istilah dan definisi": "Fungsi elementer adalah fungsi yang tersusun dari polinomial, rasional, akar, eksponensial, logaritma, dan trigonometri melalui sejumlah hingga operasi; domain kekontinuan adalah himpunan titik tempat fungsi itu kontinu",
 "Notasi": "domain kekontinuan dinyatakan sebagai sebuah selang atau gabungan beberapa selang; titik ujung domain hanya dapat didekati dari satu arah sehingga syaratnya satu sisi; syarat sebuah akar ditulis x ≥ 0",
 "Persamaan atau metode": "pertama uraikan fungsi majemuk menjadi fungsi-fungsi dasarnya, lalu ambil domain kekontinuan tiap dasarnya, kemudian iris seluruh domain itu dan keluarkan titik yang membuat penyebut lenyap, selanjutnya periksa titik ujung domain dengan syarat satu sisi karena batasnya x ≥ 0, dan simpulkan himpunan akhirnya",
 "Asumsi dan batas": "Domain dan range fungsi eksponensial serta logaritma yang menjadi bagian daftar diterima dari sumbernya, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 17",
 "Contoh penerapan": "Contoh pertama menentukan domain kekontinuan √(4 − x²) dengan syarat 4 − x² ≥ 0 sehingga hasilnya −2 ≤ x ≤ 2, dengan nilai 2 pada x = 0 dan nilai 0 pada kedua ujungnya; contoh kedua menunjukkan x = 2,1 berada di luar domain karena 4 − 4,41 = −0,41 yang negatif sehingga akarnya tidak terdefinisi untuk masukan itu",
 "Kesalahan umum": "menyatakan domain kekontinuan sama dengan domain fungsi tanpa memeriksa titik ujungnya; menggabungkan domain dengan gabungan dan bukan dengan irisan sehingga hasilnya terlalu lebar; lupa mengecualikan titik yang membuat penyebut lenyap pada sebuah fungsi majemuk",
 "Keterkaitan": "Syarat penyebut tidak lenyap yang mempersempit domain ini adalah syarat yang sama dengan Subbab B di bab ini, sedangkan domain alami sebuah fungsi dari penyebut, akar, dan logaritma dijelaskan di Buku 01 Bab 11",
},
"E": {
 "Tujuan": "Membedakan dua akibat yang sangat berbeda dari lenyapnya sebuah penyebut, yaitu lubang yang masih dapat dihapus dan perilaku tanpa batas yang tidak dapat dihapus",
 "Cakupan": "Dua keluarga fungsi rasional di titik yang dikecualikan, ciri pembedanya pada pembilang, cara memutuskan jenisnya, dan nilai yang didekati pada tiap keluarga",
 "Kedalaman": "Pembedaan dikerjakan sampai jenis kecacatannya diputuskan dari nilai numerik di sekitar titik, tanpa penamaan garis yang didekati sebuah kurva",
 "Istilah dan definisi": "Pembilang ikut lenyap berarti keduanya nol di titik itu sehingga faktor sekutunya dapat dibatalkan; pembilang tidak lenyap berarti hanya penyebutnya nol sehingga nilainya membesar tanpa batas",
 "Notasi": "lubangnya ditulis sebagai titik (a; L) dengan L nilai bentuk tersederhana; perilaku tanpa batasnya ditulis lim f(x) = ∞ atau lim f(x) = −∞ pada sisi yang bersangkutan",
 "Persamaan atau metode": "pertama substitusikan titik yang dikecualikan ke pembilang dan penyebut, lalu catat apakah keduanya nol atau hanya penyebutnya, kemudian faktorkan bila keduanya nol dan batalkan faktor sekutunya, selanjutnya hitung nilai bentuk tersederhana di titik itu yaitu L = nilai yang didekati dari kedua sisi, dan simpulkan jenis kecacatannya dari hasil tersebut",
 "Asumsi dan batas": "Penyederhanaan pecahan aljabar beserta syarat domain yang menyertainya diterima sebagai bahan yang sudah tersedia, dan tidak dibahas di sini karena tuntas di: Buku 01 Bab 7",
 "Contoh penerapan": "Contoh pertama memakai (x² − 9)/(x − 3) di x = 3 yang pembilang dan penyebutnya sama-sama lenyap sehingga lubangnya bernilai 6, cocok dengan f(3,1) = 6,1 dan f(2,9) = 5,9; contoh kedua memakai (x + 1)/(x − 3) di x = 3 yang penyebutnya lenyap sendirian sehingga f(3,1) = 41 dan f(2,9) = −39 untuk perilaku tanpa batas",
 "Kesalahan umum": "menyatakan kedua keluarga itu sama-sama berlubang karena keduanya tidak terdefinisi di titik itu; membatalkan faktor sekutu lalu menganggap fungsi barunya identik dengan fungsi asalnya; menyimpulkan perilaku tanpa batas tanpa memeriksa tanda pada tiap sisinya",
 "Keterkaitan": "Penggolongan kecacatan yang menempatkan kedua keluarga ini pada jenis yang berbeda mengikuti Bab 9 buku ini, sedangkan faktor sekutu dan titik lubang terhapuskan pada fungsi rasional dijelaskan di Buku 01 Bab 21",
},
},
}

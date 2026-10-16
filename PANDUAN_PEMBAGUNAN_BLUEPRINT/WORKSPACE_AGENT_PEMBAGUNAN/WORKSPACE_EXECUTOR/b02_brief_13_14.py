# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 13-14 - 100 field.

Judul dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md Bagian 4 (blok sha256 2590c6e2...).

ANGKA dihitung python3 2026-10-17:
  Bab 13: |x^2 - 4| pada x = 0, 1, 2, 3 memberi 4, 3, 0, 5; bagian kurva di bawah
    sumbu pada -2 < x < 2 terlipat ke atas; titik sudut tajam contoh pada
    |x - 4| di (4, 0) dengan nilai 3 pada x = 1 dan x = 7.
  Bab 14: y = 3 sin(2x) beramplitudo 3 dan berperiode pi; y = sin(x/2)
    berperiode 4 pi; y = 3 sin(2x - pi) + 1 beramplitudo 3, berperiode pi,
    bergeser fase setengah pi ke kanan, dan garis tengahnya y = 1.

ANGGARAN R1: Bab 13 satu maju (13E ke Bab 18 buku ini, berfrasa); Bab 14 satu
maju (14D ke Bab 17 buku ini, berfrasa). K-1: tiap Keterkaitan tepat dua rujukan.
"""

BRIEF = {
13: {
"A": {
 "Tujuan": "Menetapkan pencerminan terhadap sumbu mendatar sebagai perkalian negatif pada keluaran, yaitu membalik tanda ketinggian setiap titik sehingga bagian kurva di atas sumbu bertukar tempat dengan bagian di bawahnya",
 "Cakupan": "Pengaruh tanda negatif pada koordinat kedua tiap titik, titik yang tidak berpindah yaitu titik pada sumbu masukan, berubahnya titik tertinggi menjadi titik terendah, dan penulisan persamaan hasil pencerminan",
 "Kedalaman": "Pencerminan dibahas pada parabola dan kurva akar dengan satu tanda negatif, sedangkan pencerminan gabungan terhadap kedua sumbu sekaligus dinyatakan sebagai penerapan dua langkah dan bukan aturan baru",
 "Istilah dan definisi": "Pencerminan terhadap sumbu mendatar adalah pemetaan tiap titik kurva ke titik dengan masukan yang sama dan ketinggian berlawanan tanda, sehingga kurva hasil adalah bayangan cermin kurva asal pada sumbu masukan",
 "Notasi": "y = x² − 4 menjadi y = −(x² − 4) = −x² + 4; titik (0, −4) berpindah ke (0, 4); titik (1, −3) berpindah ke (1, 3); akar −2 dan 2 tidak berpindah; titik tertinggi hasil adalah (0, 4)",
 "Persamaan atau metode": "pertama ambil titik (0, −4) dan (1, −3) pada y = x² − 4, lalu balik tanda ketinggian tiap titik sehingga diperoleh (0, 4) dan (1, 3), kemudian tulis persamaan hasilnya sebagai y = −(x² − 4) = −x² + 4 dan periksa x = 1 memberi y = 3, selanjutnya catat bahwa akar −2 dan 2 tetap pada tempatnya, dan simpulkan bahwa kurva berbalik arah buka",
 "Asumsi dan batas": "Kurva asal digambar lengkap pada selang yang dibahas, sedangkan sifat aljabar nilai mutlak yang berkaitan dengan pembalikan tanda tidak dibahas di sini karena tuntas di: Buku 01 Bab 2",
 "Contoh penerapan": "Contoh pertama mencerminkan y = x² − 4 yang berlaku untuk x real sehingga titik terendah (0, −4) menjadi titik tertinggi (0, 4); contoh kedua mencerminkan gelombang yang puncaknya 3 dan lembahnya −3 yang berlaku untuk x real sehingga puncak dan lembahnya bertukar tempat",
 "Kesalahan umum": "membalik tanda masukan padahal yang dicerminkan adalah sumbu mendatar sehingga kurva tertukar sisi dan bukan terbalik tinggi; memindahkan akar kurva seolah-olah titik pada sumbu ikut menjauh dari sumbu; menuliskan persamaan hasil tanpa tanda kurung sehingga hanya suku pertama yang berbalik tanda",
 "Keterkaitan": "Skala tegak dengan faktor negatif sebagai gabungan skala dan pencerminan dikerjakan di Bab 9 buku ini, sedangkan perkalian keluaran sebagai operasi aljabar pada sebuah fungsi diberikan di Buku 01 Bab 13",
},
"B": {
 "Tujuan": "Menetapkan pencerminan terhadap sumbu tegak sebagai penggantian tanda pada masukan, yaitu menukar sisi kiri dan sisi kanan kurva sedangkan ketinggian setiap titik yang berpindah tidak berubah sama sekali",
 "Cakupan": "Pengaruh penggantian masukan dengan negatifnya pada koordinat pertama tiap titik, titik yang tidak berpindah yaitu titik pada sumbu keluaran, tertukarnya ujung kiri dan ujung kanan sebuah cabang, dan hubungannya dengan sifat genap",
 "Kedalaman": "Pencerminan dibahas pada kurva akar dan kurva bergeser yang tidak simetris, sedangkan parabola simetris dipakai sebagai contoh yang gambarnya tidak berubah oleh pencerminan ini",
 "Istilah dan definisi": "Pencerminan terhadap sumbu tegak adalah pemetaan tiap titik kurva ke titik dengan ketinggian yang sama dan masukan berlawanan tanda, sehingga kurva hasil adalah bayangan cermin kurva asal pada sumbu keluaran",
 "Notasi": "y = akar(x) menjadi y = akar(−x) berdomain x ≤ 0; titik (4, 2) berpindah ke (−4, 2); titik (9, 3) berpindah ke (−9, 3); y = (x − 2)² bertitik terendah (2, 0) menjadi y = (x + 2)² bertitik terendah (−2, 0)",
 "Persamaan atau metode": "pertama ambil titik (4, 2) dan (9, 3) pada y = akar(x), lalu balik tanda masukan tiap titik sehingga diperoleh (−4, 2) dan (−9, 3), kemudian tulis persamaan hasilnya sebagai y = akar(−x) dengan domain x ≤ 0, selanjutnya periksa bahwa ketinggian kedua titik tidak berubah, dan simpulkan bahwa cabang kurva kini membuka ke kiri",
 "Asumsi dan batas": "Kurva asal yang dicerminkan tidak harus simetris dan domain hasilnya ditulis ulang sesudah pencerminan, sedangkan uji aljabar sifat genap untuk kurva yang tidak berubah oleh pencerminan ini tidak dibahas di sini karena tuntas di: Buku 01 Bab 14",
 "Contoh penerapan": "Contoh pertama mencerminkan y = akar(x) yang berlaku untuk x ≤ 0 sesudah dicerminkan dan memperoleh cabang yang melalui (−4, 2); contoh kedua mencerminkan parabola bertitik terendah (2, 0) yang berlaku untuk x real sehingga titik terendahnya berpindah ke (−2, 0) dan titik (4, 4) berpindah ke (−4, 4)",
 "Kesalahan umum": "membalik tanda ketinggian padahal cerminnya adalah sumbu tegak sehingga kurva terbalik arah bukanya; menuliskan domain hasil pencerminan tetap x ≥ 0 padahal cabangnya kini membuka ke kiri untuk x ≤ 0; menganggap setiap kurva berubah gambarnya oleh pencerminan ini padahal kurva yang simetris terhadap sumbu itu berimpit dengan dirinya",
 "Keterkaitan": "Simetri terhadap sumbu tegak yang menjelaskan kurva yang tidak berubah oleh pencerminan ini dikerjakan di Bab 6 buku ini, sedangkan domain sebuah fungsi akar yang berasal dari syarat di dalam akarnya diberikan di Buku 01 Bab 17",
},
"C": {
 "Tujuan": "Menunjukkan bahwa nilai mutlak pada keluaran melipat bagian kurva yang berada di bawah sumbu masukan ke atas, sedangkan bagian yang sudah di atas dibiarkan, sehingga seluruh kurva hasil tidak pernah berada di bawah sumbu",
 "Cakupan": "Pembagian kurva pada titik potongnya dengan sumbu masukan, pelipatan ruas di bawah sumbu dengan membalik tandanya, berubahnya titik terendah menjadi titik sudut pada sumbu, dan range hasil yang seluruhnya tidak negatif",
 "Kedalaman": "Pelipatan dibahas pada parabola dengan dua akar dan pada satu garis yang memotong sumbu, sedangkan penulisan hasil lipatan sebagai aturan sepotong hanya disebut sebagai cara memeriksa dan bukan digarap penuh",
 "Istilah dan definisi": "Nilai mutlak pada keluaran mengganti setiap ketinggian negatif dengan lawannya dan mempertahankan ketinggian yang tidak negatif, sehingga kurva hasil adalah kurva asal dengan bagian bawahnya terlipat ke atas",
 "Notasi": "|x² − 4| memberi 4 pada x = 0, 3 pada x = 1, 0 pada x = 2, dan 5 pada x = 3; bagian asal pada −2 < x < 2 berada di bawah sumbu; titik terendah asal (0, −4) menjadi titik sudut (0, 4) sesudah dilipat",
 "Persamaan atau metode": "pertama cari akar kurva asal dari x² − 4 = 0 sehingga x = −2 dan x = 2, lalu tentukan ruas di antara kedua akar itu yang berada di bawah sumbu, kemudian balik tanda ketinggian ruas itu sehingga titik (0, −4) menjadi (0, 4) sedangkan ruas luar dibiarkan, selanjutnya periksa nilai pada x = 1 yaitu |1 − 4| = 3 dan pada x = 3 yaitu |9 − 4| = 5, dan simpulkan bahwa kurva hasil tidak mempunyai bagian di bawah sumbu",
 "Asumsi dan batas": "Akar kurva asal dapat ditemukan dari gambar atau rumusnya, sedangkan penulisan nilai mutlak sebagai aturan sepotong beserta evaluasi aljabarnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18",
 "Contoh penerapan": "Contoh pertama melipat y = x² − 4 menjadi y = |x² − 4| yang berlaku untuk x real dan memperoleh titik sudut (0, 4) dengan nilai 0 pada x = −2 serta x = 2; contoh kedua melipat garis y = x − 3 menjadi y = |x − 3| yang berlaku untuk x real dan memperoleh titik sudut (3, 0) dengan nilai 3 pada x = 0 dan pada x = 6",
 "Kesalahan umum": "melipat seluruh kurva termasuk bagian yang sudah di atas sumbu sehingga bagian itu ikut terbalik ke bawah; menghapus bagian di bawah sumbu dan bukan melipatkannya sehingga kurva hasil kehilangan satu ruas; menyatakan range hasil lipatan masih memuat nilai negatif karena melihat gambar asalnya",
 "Keterkaitan": "Sifat aljabar nilai mutlak beserta penulisannya sebagai aturan sepotong diberikan di Buku 01 Bab 18, sedangkan simetri terhadap sumbu tegak yang tampak pada hasil lipatan parabola ini dikerjakan di Bab 6 buku ini",
},
"D": {
 "Tujuan": "Menunjukkan bahwa nilai mutlak pada masukan melipat bagian kurva yang berada di sisi kanan sumbu keluaran ke sisi kiri, sedangkan bagian kiri dibuang, sehingga kurva hasil selalu simetris terhadap sumbu keluaran",
 "Cakupan": "Penggantian masukan negatif dengan lawannya sebelum aturan diterapkan, pembuangan separuh kiri kurva asal, simetri hasil terhadap sumbu keluaran, dan perbedaan mendasar dengan nilai mutlak pada keluaran yang melipat ke arah tegak",
 "Kedalaman": "Pelipatan dibahas pada garis dan parabola yang separuh kanannya dikenal, sedangkan kurva asal yang hanya terdefinisi pada masukan negatif dinyatakan tidak mempunyai hasil lipatan yang bermakna di subbab ini",
 "Istilah dan definisi": "Nilai mutlak pada masukan membuat keluaran hanya bergantung pada jarak masukan dari nol, sehingga dua masukan yang berlawanan tanda selalu memberi keluaran yang sama dan kurvanya simetris terhadap sumbu keluaran",
 "Notasi": "f(|x|) untuk f(t) = t² − 4 memberi 4 pada x = 0, −3 pada x = −1 dan x = 1, serta 0 pada x = −2 dan x = 2; separuh kiri kurva asal pada masukan negatif tidak dipakai; titik terendah hasil tetap (0, −4)",
 "Persamaan atau metode": "pertama ambil separuh kanan kurva asal yaitu titik (1, −3) dan (2, 0) pada y = x² − 4, lalu salin separuh itu ke sisi kiri dengan membalik tanda masukan sehingga diperoleh (−1, −3) dan (−2, 0), kemudian buang separuh kiri asal yang tidak sama dengan salinan itu, selanjutnya periksa f(|−1|) = 1 − 4 = −3 dan f(|2|) = 0, dan simpulkan bahwa kurva hasil simetris terhadap sumbu keluaran",
 "Asumsi dan batas": "Separuh kanan kurva asal terdefinisi dan tergambar, sedangkan nilai mutlak pada keluaran yang melipat ke arah tegak tidak dibahas di sini karena tuntas di: Subbab C di bab ini",
 "Contoh penerapan": "Contoh pertama menerapkan nilai mutlak pada masukan y = x² − 4 yang berlaku untuk x real dan memperoleh nilai −3 pada x = −1 serta pada x = 1; contoh kedua menerapkan nilai mutlak pada masukan garis y = 2x − 2 yang berlaku untuk x real dan memperoleh huruf V bertitik terendah (0, −2) dengan nilai 2 pada x = −2 dan pada x = 2",
 "Kesalahan umum": "melipat separuh kiri kurva ke kanan padahal yang dipertahankan dan disalin adalah separuh kanannya; mencampur kedua peletakan nilai mutlak sehingga kurva yang digambar adalah lipatan keluaran; menyatakan hasil lipatan masukan tetap tidak simetris karena gambar asalnya tidak simetris",
 "Keterkaitan": "Nilai mutlak pada keluaran yang melipat kurva ke arah tegak dikerjakan di Subbab C di bab ini, sedangkan arti nilai mutlak sebagai jarak pada garis bilangan yang menjelaskan ketergantungan pada jarak diberikan di Buku 01 Bab 2",
},
"E": {
 "Tujuan": "Menghadirkan titik sudut tajam sebagai tempat dua bagian kurva bertemu dengan arah yang berbeda, yaitu cacat bentuk yang timbul khas dari nilai mutlak dan yang tidak dapat dilicinkan oleh pergeseran atau skala mana pun",
 "Cakupan": "Ciri titik sudut tajam berupa pertemuan dua ruas dengan kemiringan berbeda pada satu titik, letaknya pada titik balik nilai mutlak, bedanya dengan titik terendah yang mulus pada parabola, dan akibatnya pada gambar hasil transformasi",
 "Kedalaman": "Titik sudut dibahas secara visual tanpa kemiringan garis singgung, sedangkan keadaan sebuah kurva tidak mempunyai garis singgung pada titik sudut diserahkan seluruhnya kepada buku turunan",
 "Istilah dan definisi": "Titik sudut tajam adalah titik pada kurva tempat arah kurva berubah mendadak karena ruas kiri dan ruas kanannya mempunyai kemiringan yang berbeda, sehingga kurva tampak patah pada titik itu",
 "Notasi": "y = |x − 4| bertitik sudut (4, 0); nilai pada x = 1 adalah 3, pada x = 4 adalah 0, dan pada x = 7 adalah 3; kemiringan ruas kiri −1 dan ruas kanan 1; bandingannya y = (x − 4)² bertitik terendah mulus (4, 0)",
 "Persamaan atau metode": "pertama hitung nilai pada tiga masukan yaitu |1 − 4| = 3, |4 − 4| = 0, dan |7 − 4| = 3, lalu gambar ruas kiri yang menurun dengan kemiringan −1 dan ruas kanan yang naik dengan kemiringan 1, kemudian tandai titik pertemuannya (4, 0) sebagai titik sudut, selanjutnya bandingkan dengan titik terendah parabola (4, 0) yang arahnya berubah berangsur, dan simpulkan bahwa kepatahan adalah ciri bentuk nilai mutlak",
 "Asumsi dan batas": "Kemiringan ruas yang dibaca adalah kemiringan garis lurus pada tiap sisi titik sudut, sedangkan kemiringan garis singgung dan ketiadaan turunan pada titik sudut tidak dibahas di sini karena tuntas di: Buku 04 Bab 1 pada turunan dan kemiringan garis singgung",
 "Contoh penerapan": "Contoh pertama menandai titik sudut y = |x − 4| pada (4, 0) yang berlaku untuk x real dengan nilai 3 pada kedua sisi yang berjarak 3; contoh kedua menandai titik sudut y = 2|x + 1| + 3 pada (−1, 3) yang berlaku untuk x real dan menunjukkan skala 2 membuat kedua ruasnya lebih curam tanpa menghilangkan patahannya",
 "Kesalahan umum": "melicinkan gambar nilai mutlak pada titik sudutnya karena meniru bentuk parabola; menyatakan titik sudut hilang sesudah kurva digeser atau diskalakan padahal kepatahannya hanya berpindah tempat; menganggap titik sudut adalah lubang pada kurva padahal nilai fungsi pada titik itu ada dan tunggal",
 "Keterkaitan": "Penandaan lubang dan loncatan pada sebuah grafik yang didefinisikan pada Bab 18 buku ini menjadi tempat titik sudut dibedakan dari cacat gambar lain, sedangkan penulisan nilai mutlak sebagai aturan sepotong yang menjelaskan dua ruasnya diberikan di Buku 01 Bab 18",
},
},
14: {
"A": {
 "Tujuan": "Menetapkan amplitudo sebagai skala tegak pada sebuah gelombang, yaitu setengah jarak antara puncak dan lembahnya, yang dibaca dari ketinggian gelombang tanpa mengubah letak puncak-puncaknya pada arah mendatar",
 "Cakupan": "Perkalian keluaran gelombang dengan faktor positif, pembacaan amplitudo dari puncak dan lembah, garis tengah gelombang sebagai tempat mengukur amplitudo, dan keadaan gelombang yang diperkecil amplitudonya menjadi lebih pipih",
 "Kedalaman": "Amplitudo dibahas pada sinus dan kosinus dengan faktor 2, 3, dan setengah, sedangkan gelombang yang garis tengahnya tidak pada ketinggian nol ditunda ke kasus batas bab ini",
 "Istilah dan definisi": "Amplitudo sebuah gelombang adalah jarak tegak dari garis tengahnya ke sebuah puncak, dan amplitudo itu sama dengan faktor skala tegak yang diterapkan pada gelombang dasar yang tingginya satu",
 "Notasi": "y = 3 sin x beramplitudo 3 dengan puncak 3 dan lembah −3; y = 0,5 sin x beramplitudo 0,5; y = sin x beramplitudo 1; jarak puncak ke lembah pada gelombang pertama adalah 6 sehingga amplitudonya 6 dibagi 2 = 3",
 "Persamaan atau metode": "pertama baca puncak dan lembah gelombang yaitu 3 dan −3 pada y = 3 sin x, lalu hitung amplitudonya sebagai setengah jarak keduanya yaitu (3 − (−3)) dibagi 2 = 3, kemudian bandingkan dengan gelombang dasar y = sin x yang beramplitudo 1, selanjutnya nyatakan faktor skala tegaknya yaitu 3, dan simpulkan bahwa letak puncak pada arah mendatar tidak berubah oleh amplitudo",
 "Asumsi dan batas": "Gelombang yang dibahas bergaris tengah pada ketinggian nol, sedangkan nilai fungsi sinus dan kosinus pada sudut khusus beserta satuannya dalam radian tidak dibahas di sini karena tuntas di: Buku 01 Bab 15",
 "Contoh penerapan": "Contoh pertama membaca amplitudo y = 3 sin x yang berlaku untuk x real dari puncak 3 dan lembah −3; contoh kedua menerapkan amplitudo setengah pada sebuah gelombang bertinggi 5 yang berlaku untuk x real sehingga puncak barunya 2,5 dan jarak antar-puncaknya tidak berubah",
 "Kesalahan umum": "menyatakan amplitudo sebagai jarak penuh dari puncak ke lembah sehingga nilainya dua kali terlalu besar; membaca amplitudo dari ketinggian puncak saja padahal garis tengah gelombang tidak selalu pada ketinggian nol; menganggap amplitudo yang lebih besar menggeser letak puncak ke kanan atau ke kiri",
 "Keterkaitan": "Skala tegak sebagai perkalian keluaran pada tiap titik sebuah kurva dikerjakan di Bab 9 buku ini, sedangkan gelombang sinus beserta nilai terbesar dan terkecilnya diberikan di Buku 01 Bab 15",
},
"B": {
 "Tujuan": "Menetapkan periode sebagai akibat skala mendatar pada argumen gelombang, yaitu panjang satu pengulangan penuh yang menyusut bila argumen dikalikan bilangan yang lebih besar dan memanjang bila dikalikan pecahan",
 "Cakupan": "Pengulangan gelombang dasar setiap 2 pi, pembagian periode dasar dengan faktor pada argumen, pembacaan jarak dua puncak berurutan sebagai periode, dan gelombang yang tampak lebih rapat karena periodenya menyusut",
 "Kedalaman": "Periode dihitung untuk faktor 2, 3, dan setengah dengan periode dasar 2 pi, sedangkan pembuktian bahwa gelombang benar-benar berulang dengan panjang itu dibaca dari gambar dan bukan dibuktikan",
 "Istilah dan definisi": "Periode sebuah gelombang adalah jarak mendatar terkecil sesudah mana gambar gelombang berulang persis seperti sebelumnya, dan periode itu sama dengan periode dasar dibagi faktor yang mengalikan argumennya",
 "Notasi": "y = sin x berperiode 2 pi; y = sin(2x) berperiode pi yaitu 3,14159265; y = sin(x/2) berperiode 4 pi; y = 3 sin(2x) berperiode pi dengan amplitudo 3 yang tidak ikut menentukan periode",
 "Persamaan atau metode": "pertama tulis periode dasar gelombang yaitu 2 pi untuk y = sin x, lalu bagi dengan faktor argumennya sehingga 2 pi dibagi 2 = pi untuk y = sin(2x), kemudian periksa dari gambar bahwa puncak berikutnya muncul sesudah jarak pi, selanjutnya bandingkan dengan y = sin(x/2) yang berperiode 4 pi, dan simpulkan bahwa faktor argumen bekerja terbalik terhadap periode",
 "Asumsi dan batas": "Argumen gelombang berupa faktor tetap kali peubah tanpa tambahan konstanta, sedangkan pergeseran fase yang menyertai tambahan konstanta pada argumen tidak dibahas di sini karena tuntas di: Subbab C di bab ini",
 "Contoh penerapan": "Contoh pertama menentukan periode y = sin(2x) yang berlaku untuk x real sebagai pi dari dua puncak berurutan yang berjarak 3,14159265; contoh kedua menentukan periode sebuah gelombang yang puncaknya berjarak 12 yang berlaku untuk x real sebagai 12 dan menyimpulkan faktor argumennya adalah 2 pi dibagi 12",
 "Kesalahan umum": "mengalikan periode dasar dengan faktor argumen sehingga gelombang berfaktor 2 dinyatakan berperiode 4 pi; membaca periode dari jarak puncak ke lembah yang hanya separuh pengulangan penuh; mencampurkan amplitudo ke dalam perhitungan periode padahal keduanya ditentukan oleh faktor yang berbeda",
 "Keterkaitan": "Skala mendatar sebagai perkalian masukan yang bekerja terbalik terhadap lebar kurva dikerjakan di Bab 10 buku ini, sedangkan sifat periodik sebuah fungsi sebagai pengulangan nilai diberikan di Buku 01 Bab 14",
},
"C": {
 "Tujuan": "Menetapkan pergeseran fase sebagai pergeseran mendatar sebuah gelombang yang dibaca dari letak puncak pertamanya, dengan arah yang berlawanan dari tanda konstanta di dalam argumen seperti seluruh pergeseran mendatar",
 "Cakupan": "Bentuk argumen faktor kali peubah kurang konstanta, pembagian konstanta dengan faktor argumen sebagai besar pergeseran, titik mulai satu pengulangan sebagai penanda fase, dan bedanya dengan pergeseran tegak pada garis tengah gelombang",
 "Kedalaman": "Fase dibaca pada gelombang dengan faktor argumen 1 dan 2, sedangkan penulisan ulang bentuk menjadi faktor kali kurung masukan kurang fase ditunjukkan sebagai cara membaca dan bukan manipulasi identitas",
 "Istilah dan definisi": "Pergeseran fase adalah pergeseran mendatar sebuah gelombang dari kedudukan dasarnya, dan besarnya sama dengan konstanta di dalam argumen dibagi faktor argumennya dengan arah berlawanan dari tanda konstanta itu",
 "Notasi": "y = sin(x − pi/2) bergeser ke kanan sebesar pi/2; y = sin(2x − pi) ditulis 2(x − pi/2) sehingga fasenya pi/2 ke kanan dan periodenya pi; puncak pertama y = sin x pada pi/2 berpindah ke pi pada gelombang kedua",
 "Persamaan atau metode": "pertama keluarkan faktor argumennya sehingga 2x − pi menjadi 2(x − pi/2), lalu baca pergeseran fasenya sebagai pi/2 ke kanan karena tanda di dalam kurung adalah kurang, kemudian periksa puncak pertama yang berpindah dari pi/2 menjadi pi/2 tambah pi/2 = pi, selanjutnya nyatakan periodenya tetap pi, dan simpulkan bahwa fase hanya memindahkan gelombang tanpa mengubah periodenya",
 "Asumsi dan batas": "Gelombang yang dibahas tidak sekaligus diskalakan tegak dengan faktor negatif, sedangkan identitas trigonometri yang dapat mengubah bentuk gelombang tidak dibahas di sini karena tuntas di: Buku 01 Bab 16",
 "Contoh penerapan": "Contoh pertama membaca pergeseran fase y = sin(x − pi/2) yang berlaku untuk x real sebagai pi/2 ke kanan dari puncak pertamanya pada pi; contoh kedua membaca y = 3 sin(2x − pi) + 1 yang berlaku untuk x real sebagai amplitudo 3, periode pi, fase pi/2 ke kanan, dan garis tengah pada ketinggian 1",
 "Kesalahan umum": "membaca besar fase langsung dari konstanta di dalam argumen tanpa membaginya dengan faktor argumen; menyatakan arah fase searah dengan tanda konstanta seperti pada pergeseran tegak; mencampurkan pergeseran fase dengan pergeseran garis tengah yang arahnya tegak",
 "Keterkaitan": "Pergeseran mendatar dan alasan arahnya berlawanan dengan tanda tertulis dikerjakan di Bab 8 buku ini, sedangkan nilai fungsi trigonometri dalam radian yang menjadi satuan fase di sini diberikan di Buku 01 Bab 15",
},
"D": {
 "Tujuan": "Melatih menyusun persamaan sebuah gelombang dari gambarnya dengan membaca keempat cirinya satu demi satu, yaitu garis tengah, amplitudo, periode, dan fase, lalu menguji persamaan itu pada sebuah puncak yang tidak dipakai",
 "Cakupan": "Pembacaan garis tengah dari rata-rata puncak dan lembah, amplitudo dari setengah jarak keduanya, periode dari jarak dua puncak, fase dari letak puncak pertama, dan pemilihan sinus atau kosinus menurut bentuk awal gelombangnya",
 "Kedalaman": "Gelombang yang disusun mempunyai keempat ciri yang terbaca bulat atau setengah bulat, sedangkan gelombang yang gambarannya terpotong sebelum satu pengulangan penuh dinyatakan belum cukup terbaca fasenya",
 "Istilah dan definisi": "Persamaan sebuah gelombang dari gambarnya adalah aturan berbentuk amplitudo kali sinus dari faktor kali masukan kurang fase ditambah garis tengah, yang keempat hurufnya masing-masing dibaca dari satu ciri gambar",
 "Notasi": "gambar berpuncak 4 dan berlembah −2 memberi garis tengah 1 dan amplitudo 3; jarak dua puncak pi memberi faktor argumen 2; puncak pertama pada pi memberi fase pi/2; persamaannya y = 3 sin(2x − pi) + 1",
 "Persamaan atau metode": "pertama hitung garis tengahnya yaitu (4 + (−2)) dibagi 2 = 1, lalu hitung amplitudonya yaitu (4 − (−2)) dibagi 2 = 3, kemudian bagi periode dasar dengan jarak dua puncak sehingga 2 pi dibagi pi = 2 sebagai faktor argumen, selanjutnya baca fasenya pi/2 dari puncak pertama pada pi dan tuliskan y = 3 sin(2x − pi) + 1, dan simpulkan dengan menguji puncak pada x = pi yang memberi nilai 4",
 "Asumsi dan batas": "Gambar gelombang memuat sedikitnya dua puncak dan satu lembah dengan skala sumbu yang terbaca, sedangkan pembacaan grafik berosilasi yang bukan gelombang teratur tidak dibahas di sini karena tuntas di: Bab 17 buku ini yang didefinisikan pada bab pembacaan grafik fungsi berosilasi",
 "Contoh penerapan": "Contoh pertama menyusun y = 3 sin(2x − pi) + 1 yang berlaku untuk x real dari gambar berpuncak 4 dan berlembah −2; contoh kedua menyusun persamaan gelombang berpuncak 2, berlembah −2, dan berjarak puncak 4 pi yang berlaku untuk x real sebagai y = 2 sin(x/2) dengan garis tengah nol",
 "Kesalahan umum": "membaca amplitudo dari ketinggian puncak tanpa mengurangkan garis tengahnya lebih dulu; menentukan faktor argumen dari jarak puncak ke lembah yang hanya separuh periode; menerima persamaan yang disusun tanpa mengujinya pada titik yang tidak dipakai saat membacanya",
 "Keterkaitan": "Pembacaan grafik fungsi berosilasi yang didefinisikan pada Bab 17 buku ini menjadi lanjutan pembacaan gelombang yang tidak teratur, sedangkan identitas trigonometri yang dapat mengubah tampang gelombang yang sama diberikan di Buku 01 Bab 16",
},
"E": {
 "Tujuan": "Menguji gelombang yang diberi pergeseran tegak sehingga garis tengahnya berpindah dari sumbu masukan, yaitu keadaan ketika puncak dan lembah tidak lagi berlawanan tanda dan amplitudo tidak dapat dibaca dari satu puncak saja",
 "Cakupan": "Pembacaan garis tengah sebagai rata-rata puncak dan lembah, amplitudo yang tetap diukur dari garis tengah baru, range gelombang yang seluruhnya positif, dan gelombang yang lembahnya tepat menyentuh sumbu masukan",
 "Kedalaman": "Pergeseran tegak yang dibahas sebesar 1 dan 2 satuan pada gelombang beramplitudo 3, sedangkan gelombang yang sekaligus bergeser fase dinyatakan terbaca dengan urutan garis tengah lebih dulu baru fase",
 "Istilah dan definisi": "Garis tengah sebuah gelombang adalah garis datar yang terletak tepat di tengah antara puncak dan lembahnya, dan amplitudo diukur dari garis tengah itu dan bukan dari sumbu masukan",
 "Notasi": "y = 3 sin(2x) + 1 berpuncak 4 dan berlembah −2 dengan garis tengah y = 1; range-nya −2 ≤ y ≤ 4; gelombang beramplitudo 3 yang digeser naik 3 mempunyai lembah 0 dan puncak 6 sehingga tidak pernah negatif",
 "Persamaan atau metode": "pertama baca puncak dan lembah gambar yaitu 4 dan −2, lalu hitung garis tengahnya sebagai (4 + (−2)) dibagi 2 = 1 dan amplitudonya sebagai (4 − (−2)) dibagi 2 = 3, kemudian tuliskan range-nya yaitu −2 ≤ y ≤ 4, selanjutnya periksa bahwa nilai tengah itu dicapai dua kali dalam satu periode, dan simpulkan bahwa amplitudo tidak berubah oleh pergeseran tegak",
 "Asumsi dan batas": "Gelombang yang dibahas beramplitudo dan berperiode tetap, sedangkan akibat garis tengah yang berpindah pada tanda keluaran sebuah model berkala tidak dibahas di sini karena tuntas di: Buku 01 Bab 15 pada fungsi trigonometri sebagai model berkala",
 "Contoh penerapan": "Contoh pertama membaca y = 3 sin(2x) + 1 yang berlaku untuk x real dan menyatakan garis tengah 1, amplitudo 3, dan periode pi; contoh kedua membaca gelombang berpuncak 6 dan berlembah 0 yang berlaku untuk x real dan menyatakan garis tengah 3 serta amplitudo 3 sehingga gelombangnya tidak pernah bernilai negatif",
 "Kesalahan umum": "menyatakan amplitudo gelombang yang bergeser tegak sebagai ketinggian puncaknya dari sumbu masukan; menyimpulkan gelombang menjadi tidak berkala karena lembahnya tidak lagi berlawanan tanda dengan puncaknya; membaca garis tengah dari titik potong gelombang dengan sumbu keluaran yang bergantung pada fasenya",
 "Keterkaitan": "Pergeseran tegak pada fungsi yang range-nya terbatas dikerjakan di Bab 7 buku ini, sedangkan gelombang sinus beserta garis tengahnya sebagai nilai rata-rata diberikan di Buku 01 Bab 15",
},
},
}

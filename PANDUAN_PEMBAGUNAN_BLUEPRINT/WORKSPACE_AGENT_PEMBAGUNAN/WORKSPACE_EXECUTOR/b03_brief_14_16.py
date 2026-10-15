# -*- coding: utf-8 -*-
"""Field Brief Buku 03 Bab 14, 15, dan 16 − 150 field.

Judul bab dan kelima belas judul subbab disalin dari INDEKS_B03_PENETAPAN_ULANG_2.md
baris 190-199 (Bab 14), 201-210 (Bab 15), dan 212-221 (Bab 16), yaitu blok yang
sha256-nya sudah diverifikasi cocok dengan penetapan Auditor
(3dcef0473586e8fd11e8ad0cbdf290bfd52dda085ee5b10eb3a26ec9b1e85c30).

ANGKA: seluruh nilai dihitung ulang dengan python3 pada 2026-10-16 sebelum ditulis.
Nilai yang dipakai:
Bab 14  x³ memberi −1, 0, 1, 8 untuk x = −1 / 0 / 1 / 2; 1/x untuk x > 0 memberi 1, 0,5,
        0,25 dan 10, 100; floor(x)/2 pada [0; 4] memberi 0, 0,5, 1, 1,5 dan di x = 2
        limit kiri 0,5 dengan limit kanan 1; x/(1 + x) untuk x ≥ 0 memberi 0,5, 0,75, 0,9;
        x² pada [−1; 1] memberi 1, 0,25, 0, 0,25, 1; floor(x) pada [0; 5] meloncat di
        1, 2, 3, 4, 5 dengan limit kiri 2 dan limit kanan 3 di x = 3.
Bab 15  √2 = 1,41421356 dan √(2 + √2) = 1,84775907; pecahan bersusun tiga tingkat
        1,66666667 dan dua tingkat 1,5 menuju (1 + √5)/2 = 1,61803399; titik tetap
        x = √(2 + x) memberi x² − x − 2 = 0 dengan akar 2 dan −1; iterasi √(2 + x) dari
        0 memberi 1,41421356 / 1,84775907 / 1,96157056 / 1,99036945 / 1,99759091 dengan
        panjang selang 0,00963055 lalu 0,00240909; siklus 1/x dari 2 memberi 2, 0,5, 2;
        pelarian x² dari 2 memberi 4, 16, 256; titik tetap x = √(6 + x) memberi
        x² − x − 6 = 0 dengan akar 3 dan −2 serta iterasi 2,44948974 / 2,9068006 /
        2,98442634 / 2,99740327 dengan panjang selang 0,00259673.
Bab 16  x pada (0; 1) memberi 0,9 dan 0,99 tanpa mencapai 1; x² − 2x pada [0; 3] memberi
        0, −1, 0, 3; 2x dengan epsilon = 0,1 memakai delta = 0,05; 1/x pada (0; 1) memberi
        100 di x = 0,01 dan 90,90909091 di x = 0,011 dengan selisih 9,09090909 pada
        |x − y| = 0,001; fungsi sepotong x lalu 0,5 pada [0; 2] memberi 0,9, 0,5, 0,5;
        1/x pada (0; 1] memberi 1, 10, 100.

CATATAN PENULISAN: bilangan besar ditulis tanpa pemisah ribuan, sebab pemisah titik seperti
10.000 akan tertangkap larangan angka bertitik desimal pada pemeriksa field.

ANGGARAN R1 (dihitung mesin oleh periksa_indeks_b03.py, bukan diingat): sebelum berkas ini
kuotanya Bab 14 terpakai 0 dari 3, Bab 15 terpakai 0 dari 3, dan Bab 16 terpakai 0 dari 3,
semuanya dari baris indeks. Berkas ini memakai NOL rujukan maju sehingga ketiga kuota itu
tidak berubah: seluruh rujukan internalnya meninggal, yaitu ke Bab 1, 2, 3, 4, 6, 9, 10,
12, 13, dan 14. Rujukan lintas buku tidak dihitung oleh R1 dan selalu ditulis lengkap
Buku NN Bab M.

CATATAN RUJUKAN: sesuai INDEKS_B03_PENETAPAN_ULANG_2.md Bagian 6 angka 3, rujukan ke Buku 15
dan Buku 29 sengaja TIDAK dipakai di berkas ini karena nomor bab keduanya belum diterbitkan
dan nomornya tidak boleh dikarang. Nomor bab buku tujuan yang dipakai di sini diverifikasi
terhadap JUMLAH_BAB_36_BUKU.md: Buku 01 (24 bab), Buku 02 (22), Buku 04 (17), Buku 06 (18),
Buku 26 (16), Buku 35 (18).

CATATAN CAKUPAN: angka_acuan_b03.md adalah hasil ekstraksi, maka berkas ini menambah field
tanpa menyentuh berkas acuan itu; pembangunan ulangnya dilakukan sesudahnya.
"""

BRIEF = {
14: {
"A": {
 "Tujuan": "Menetapkan pengertian fungsi naik dan fungsi turun pada sebuah selang sebagai keteraturan nilai yang diuji lewat dua titik sembarang, sehingga arah perubahan dapat diputuskan tanpa melihat bentuk grafiknya",
 "Cakupan": "Bunyi syarat naik dan syarat turun dengan dua titik sembarang, selang tempat syarat itu diuji, tanda selisih nilai yang menandai tiap arah, dan cara memutuskan kemonotonan sebuah fungsi pada selang yang diberikan",
 "Kedalaman": "Syarat diuji dengan membandingkan nilai pada dua titik lalu menentukan tanda selisihnya, tanpa memakai turunan karena alat itu belum tersedia pada buku ini",
 "Istilah dan definisi": "Fungsi naik pada selang berarti setiap pasangan a dan b di selang itu dengan a < b memenuhi f(a) ≤ f(b); fungsi turun berarti f(a) ≥ f(b); monoton berarti salah satu dari kedua syarat itu berlaku untuk seluruh pasangan titik di selang tersebut",
 "Notasi": "syarat naik ditulis a < b berakibat f(a) ≤ f(b), syarat turun ditulis a < b berakibat f(a) ≥ f(b), dan selang tempat syarat diuji ditulis [p; q] bila kedua ujungnya diikutkan atau (p; q) bila keduanya tidak diikutkan",
 "Persamaan atau metode": "pertama ambil dua titik sembarang a dan b di selang yang diuji dengan syarat a < b, lalu bentuk selisih f(b) − f(a), kemudian faktorkan atau sederhanakan selisih itu sampai tandanya terbaca, selanjutnya nyatakan kesimpulannya sebagai f(b) − f(a) ≥ 0 untuk fungsi naik atau f(b) − f(a) ≤ 0 untuk fungsi turun, dan uji ulang apakah tanda itu berlaku untuk setiap pasangan titik sebelum menyimpulkan kemonotonannya",
 "Asumsi dan batas": "Keteraturan ini hanya menyatakan arah perubahan nilai dan sama sekali tidak memberi angka limitnya, sedangkan pengujian tanda selisih memakai turunan tidak dibahas di sini karena tuntas di: Buku 04 Bab 3",
 "Contoh penerapan": "Contoh pertama menguji f(x) = x³ pada selang [−2; 2] dengan pasangan a = −1 dan b = 2 sehingga f(a) = −1 dan f(b) = 8 yang memenuhi −1 ≤ 8, artinya fungsi itu naik; contoh kedua menguji g(x) = 1/x untuk x > 0 dengan pasangan a = 1 dan b = 4 sehingga g(a) = 1 dan g(b) = 0,25 yang memenuhi 1 ≥ 0,25, artinya fungsi itu turun pada selang (0; ∞)",
 "Kesalahan umum": "menyimpulkan kemonotonan dari bentuk grafik tanpa menguji dua titik sembarang; memeriksa hanya satu pasangan titik lalu menyatakan syaratnya berlaku untuk seluruh selang; melupakan bahwa syarat naik membolehkan f(a) = f(b) sehingga fungsi konstan juga tergolong naik; menguji kemonotonan pada selang yang memuat titik di luar domain fungsinya",
 "Keterkaitan": "Limit satu sisi yang keberadaannya dijamin oleh kemonotonan ini sudah diperkenalkan pada Bab 3 buku ini, sedangkan penafsiran arah perubahan nilai dari sebuah grafik dikerjakan di Buku 06 Bab 3",
},
"B": {
 "Tujuan": "Menunjukkan bahwa fungsi monoton yang nilainya terbatas memiliki limit kiri dan limit kanan di setiap titik dalam selangnya, walaupun nilai kedua limit itu tidak selalu dapat dituliskan sebagai angka sederhana",
 "Cakupan": "Bunyi kriteria keberadaan limit satu sisi bagi fungsi monoton terbatas, alasan keterbatasan menyediakan batas atas terkecil dan batas bawah terbesar, bentuk nilai kedua limit pada sebuah titik loncat, dan batas kemampuan kriteria ini yang tidak menyebut angkanya",
 "Kedalaman": "Kriteria diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan limit satu sisi, tanpa menurunkan buktinya dari himpunan pendekatan atau dari sifat kelengkapan",
 "Istilah dan definisi": "Terbatas berarti ada bilangan M sehingga |f(x)| ≤ M untuk setiap x di selang itu; limit kiri di c adalah nilai yang didekati f(x) ketika x menuju c dari bawah; limit kanan di c adalah nilai yang didekati f(x) ketika x menuju c dari atas",
 "Notasi": "keterbatasan ditulis |f(x)| ≤ M, limit kiri ditulis lim f(x) untuk x menuju c dari bawah, limit kanan ditulis lim f(x) untuk x menuju c dari atas, dan keberadaan keduanya dinyatakan sebagai satu kalimat tanpa menuliskan angkanya",
 "Persamaan atau metode": "pertama pastikan fungsinya monoton pada selang yang memuat titik c, lalu pastikan pula nilainya terbatas sehingga ada M dengan |f(x)| ≤ M, kemudian nyatakan himpunan nilai di sebelah kiri c dan himpunan nilai di sebelah kanan c, selanjutnya ambil batas atas terkecil atau batas bawah terbesar dari himpunan yang bersangkutan sebagai nilai limit satu sisinya, dan uji ulang apakah kedua syarat tadi benar-benar terpenuhi sebelum menyimpulkan bahwa limit kiri dan limit kanan itu ada",
 "Asumsi dan batas": "Kriteria ini menjamin keberadaan limit satu sisi tanpa memberi nilainya, dan landasan keberadaannya berupa sifat kelengkapan bilangan real tidak dibahas di sini karena tuntas di: Buku 35 Bab 1",
 "Contoh penerapan": "Contoh pertama menelaah f(x) = floor(x)/2 pada selang [0; 4] yang monoton naik dan terbatas oleh M = 2 sehingga di c = 2 limit kirinya 0,5 dan limit kanannya 1, keduanya ada walaupun tidak sama; contoh kedua menelaah g(x) = x/(1 + x) untuk x ≥ 0 pada selang [0; 9] yang monoton naik dengan nilai 0,5 di x = 1, 0,75 di x = 3, dan 0,9 di x = 9 sehingga limit satu sisinya ada di setiap titik selang itu",
 "Kesalahan umum": "menganggap keberadaan limit satu sisi sekaligus menjamin keduanya sama sehingga limit dua sisinya ikut ada; memakai kriteria ini pada fungsi yang monoton namun tidak terbatas nilainya; menyimpulkan sebuah angka dari kriteria ini padahal yang dijaminnya hanyalah keberadaan",
 "Keterkaitan": "Selisih antara limit kiri dan limit kanan sebagai satu-satunya jenis keterputusan yang dapat muncul pada fungsi monoton sudah digolongkan pada Bab 10 buku ini, sedangkan jaminan adanya batas atas terkecil bagi himpunan nilai yang terbatas dijelaskan di Buku 35 Bab 2",
},
"C": {
 "Tujuan": "Menegaskan bahwa keterbatasan merupakan syarat yang berdiri sendiri dan tidak otomatis mengikuti kemonotonan, sehingga kedua syarat itu wajib diperiksa satu per satu sebelum kriteria keberadaan dipakai",
 "Cakupan": "Pengertian batas atas dan batas bawah sebuah himpunan nilai, contoh fungsi monoton yang tidak memiliki batas atas hingga, contoh fungsi terbatas yang tidak monoton, dan cara memeriksa kedua syarat itu secara terpisah pada selang yang sama",
 "Kedalaman": "Pemeriksaan dikerjakan sampai pembaca dapat menyebut satu bilangan M yang membatasi atau menunjukkan bahwa bilangan semacam itu tidak ada, tanpa masuk ke pembahasan batas atas terkecil sebagai sebuah bilangan",
 "Istilah dan definisi": "Batas atas sebuah himpunan nilai adalah bilangan M sehingga f(x) ≤ M untuk setiap x di selang itu; batas bawah adalah bilangan m sehingga m ≤ f(x) untuk setiap x di selang itu; terbatas berarti kedua bilangan semacam itu ada sekaligus",
 "Notasi": "batas atas ditulis f(x) ≤ M, batas bawah ditulis m ≤ f(x), keterbatasan keduanya diringkas sebagai m ≤ f(x) ≤ M, dan ketiadaan batas atas dinyatakan dengan menunjukkan bahwa untuk setiap M ada x sehingga f(x) > M",
 "Persamaan atau metode": "pertama tebak satu bilangan M sebagai calon batas atas, lalu uji apakah f(x) ≤ M berlaku untuk setiap x di selang yang ditinjau, kemudian bila ada satu saja x dengan f(x) > M nyatakan calon itu gugur dan naikkan tebakannya, selanjutnya ulangi pengujian yang sama untuk calon batas bawah m dengan syarat m ≤ f(x), dan simpulkan fungsi itu terbatas hanya bila kedua pengujian tersebut berhasil",
 "Asumsi dan batas": "Selang yang ditinjau wajib disebutkan lebih dulu karena keterbatasan bergantung pada selangnya, dan pembahasan batas atas terkecil sebagai sebuah bilangan tidak dibahas di sini karena tuntas di: Buku 35 Bab 2",
 "Contoh penerapan": "Contoh pertama memeriksa g(x) = 1/x pada selang (0; 1] yang monoton turun namun tidak memiliki batas atas hingga karena g(0,1) = 10 dan g(0,01) = 100 menunjukkan nilainya dapat sebesar apa pun; contoh kedua memeriksa h(x) = x/(1 + x) untuk x ≥ 0 yang memenuhi 0 ≤ h(x) < 1 dengan nilai 0,5 di x = 1 dan 0,9 di x = 9 sehingga batas atas 1 dan batas bawah 0 keduanya ada",
 "Kesalahan umum": "menganggap setiap fungsi monoton otomatis terbatas tanpa memeriksa ujung selangnya; menyebut sebuah bilangan sebagai batas atas tanpa mengujinya untuk setiap x di selang itu; memeriksa keterbatasan pada selang yang lebih luas daripada selang yang dipakai dalam kriteria keberadaan",
 "Keterkaitan": "Perilaku fungsi yang nilainya membesar melewati setiap bilangan sudah diuraikan pada Bab 12 buku ini, sedangkan sifat hasil bagi yang menjadi sumber contoh tak terbatas di sini disediakan di Buku 01 Bab 13",
},
"D": {
 "Tujuan": "Menunjukkan bahwa hilangnya salah satu dari kedua syarat sudah cukup untuk membuat kriteria keberadaan tidak dapat dipakai, dan bahwa kegagalan kriteria itu tidak berarti limitnya pasti tidak ada",
 "Cakupan": "Dua bentuk kegagalan yaitu fungsi terbatas yang tidak monoton dan fungsi monoton yang tidak terbatas, contoh angka masing-masing, arti kegagalan bagi alur kerja pembaca, dan teknik pengganti yang harus dipakai sesudah kegagalan itu dikenali",
 "Kedalaman": "Kegagalan dikenali lewat hitungan nilai pada beberapa titik dan lewat penolakan syaratnya, tanpa membuktikan ketiadaan limit secara formal dari ingkaran definisi",
 "Istilah dan definisi": "Kegagalan kriteria berarti syarat kemonotonan atau syarat keterbatasan tidak terpenuhi sehingga keberadaan limit satu sisi tidak dapat dijamin oleh kriteria itu; kriteria yang tidak perlu berarti syaratnya cukup namun tidak wajib; melarikan diri berarti nilainya melewati setiap bilangan yang ditetapkan lebih dulu",
 "Notasi": "ketiadaan jaminan ditulis sebagai kriteria tidak berlaku, syarat yang gagal disebut dengan namanya, dan pelarian nilai ditulis |f(x)| > M untuk setiap M yang diberikan",
 "Persamaan atau metode": "pertama periksa apakah fungsinya monoton pada selang yang ditinjau dengan menguji dua titik sembarang, lalu periksa apakah nilainya terbatas dengan mencari calon M sehingga |f(x)| ≤ M, kemudian bila salah satu pemeriksaan itu gagal nyatakan kriteria ini tidak berlaku untuk fungsi tersebut, selanjutnya hitung nilai fungsinya pada beberapa titik yang mendekati titik tujuannya untuk melihat perilaku yang sebenarnya, dan simpulkan teknik pengganti mana yang harus dipakai sesudah kegagalan itu",
 "Asumsi dan batas": "Kegagalan kriteria tidak menyimpulkan ketiadaan limit, dan alat untuk menolak keberadaan sebuah limit secara formal sudah tersedia pada Bab 2 buku ini sehingga tidak ada materi yang didelegasikan",
 "Contoh penerapan": "Contoh pertama menelaah f(x) = x² pada selang [−1; 1] yang terbatas oleh M = 1 namun tidak monoton karena f(−0,5) = 0,25 lalu f(0) = 0 lalu f(0,5) = 0,25 sehingga kriteria tidak berlaku padahal limitnya tetap ada di setiap titik; contoh kedua menelaah g(x) = 1/x pada selang (0; 1] yang monoton turun namun tidak terbatas karena g(0,1) = 10 dan g(0,01) = 100 sehingga limitnya di 0 bukan sebuah bilangan hingga",
 "Kesalahan umum": "menyimpulkan limitnya tidak ada hanya karena kriterianya gagal padahal kriteria itu tidak perlu; memakai kriteria ini pada fungsi yang monoton hanya di sebagian selangnya; mengabaikan bahwa sebuah fungsi terbatas yang tidak monoton masih dapat memiliki limit di setiap titik",
 "Keterkaitan": "Alat untuk menolak keberadaan sebuah limit secara formal adalah ingkaran definisi yang dibangun pada Bab 2 buku ini, sedangkan sifat pangkat dua sebuah bilangan real yang dipakai contoh pertama dijelaskan di Buku 01 Bab 18",
},
"E": {
 "Tujuan": "Menguji kriteria kemonotonan pada fungsi lantai yang meloncat di setiap bilangan bulat, sehingga pembaca melihat bahwa banyaknya loncatan sekalipun tidak membatalkan keberadaan limit satu sisi",
 "Cakupan": "Perilaku floor(x) pada selang [0; 5] beserta kelima titik loncatnya, nilai limit kiri dan limit kanan di tiap loncatan, keterbatasan fungsi ini oleh ujung selangnya, dan arti kasus ini bagi fungsi monoton yang terputus di banyak titik sekaligus",
 "Kedalaman": "Kasus ini dihitung titiknya satu per satu sampai pembaca dapat menyebut nilai kedua limit satu sisi di setiap bilangan bulat, tanpa membuktikan kriteria itu secara umum",
 "Istilah dan definisi": "Fungsi lantai adalah fungsi yang memetakan x ke bilangan bulat terbesar yang tidak melebihi x; titik loncat adalah titik tempat limit kiri dan limit kanannya berbeda; banyaknya loncatan pada selang [0; 5] sama dengan banyaknya bilangan bulat di dalam selang itu",
 "Notasi": "fungsi lantai ditulis floor(x), sebuah loncatan di c ditandai oleh floor(c) dikurangi limit kirinya sama dengan 1, dan himpunan titik loncatnya pada selang [0; 5] ditulis {1, 2, 3, 4, 5}",
 "Persamaan atau metode": "pertama daftar bilangan bulat yang berada di dalam selang yang ditinjau, lalu hitung limit kiri di tiap bilangan bulat itu sebagai nilai lantai dari bilangan sebelumnya, kemudian hitung limit kanannya sebagai nilai lantai di bilangan itu sendiri, selanjutnya bandingkan keduanya untuk memastikan selisihnya tepat 1 yaitu floor(c) dikurangi limit kirinya = 1, dan uji ulang keterbatasannya dengan menyebut batas atas 5 serta batas bawah 0 sebelum menyimpulkan bahwa limit satu sisi ada di setiap titik",
 "Asumsi dan batas": "Fungsi lantai diterima sebagai fungsi yang sudah terdefinisi dengan baik di setiap bilangan real, dan pembahasannya sebagai sebuah fungsi sepotong tidak dibahas di sini karena tuntas di: Buku 02 Bab 5",
 "Contoh penerapan": "Contoh pertama menghitung floor(x) pada selang [0; 5] di c = 3 dengan limit kiri 2, limit kanan 3, dan nilai fungsinya 3 sehingga loncatannya berukuran 1; contoh kedua menghitung floor(x)/2 untuk x ≥ 0 pada selang yang sama di c = 3 dengan limit kiri 1 dan limit kanan 1,5 sehingga loncatannya berukuran 0,5 dan keterbatasannya tetap terjaga oleh batas atas 2,5",
 "Kesalahan umum": "menganggap fungsi yang meloncat di banyak titik pasti kehilangan limit satu sisinya; menghitung limit kanan di sebuah bilangan bulat dengan nilai lantai dari bilangan sebelumnya; menyebut banyaknya loncatan pada selang buka dan pada selang tutup dengan angka yang sama",
 "Keterkaitan": "Jenis keterputusan yang muncul di setiap loncatan ini adalah loncat hingga yang sudah dibedakan dari jenis lainnya pada Bab 10 buku ini, sedangkan pembacaan bentuk tangga pada grafik fungsi lantai dikerjakan di Buku 02 Bab 6",
},
},
15: {
"A": {
 "Tujuan": "Menunjukkan bahwa sebuah bentuk dapat memuat dirinya sendiri di dalam dirinya, misalnya akar bersarang dan pecahan bersusun, sehingga bentuk semacam itu wajib dibaca sebagai sebuah proses pengulangan dan bukan sebagai ungkapan yang sudah selesai",
 "Cakupan": "Tiga wujud bentuk yang mendefinisikan dirinya sendiri yaitu akar bersarang, pecahan bersusun, dan relasi berulang ordo pertama; cara menuliskan tiap wujud sebagai aturan pengulangan; jumlah pengulangan yang terhingga sebagai hampiran; dan tanda yang menunjukkan sebuah bentuk tergolong wujud ini",
 "Kedalaman": "Bentuk dikenali dan ditulis ulang sebagai aturan pengulangan sampai pembaca dapat menyebut suku berikutnya dari satu suku sebelumnya, tanpa membahas kekonvergenannya lebih dulu",
 "Istilah dan definisi": "Akar bersarang adalah bentuk yang memuat akar dari dirinya sendiri; pecahan bersusun adalah pecahan yang penyebutnya memuat pecahan serupa; relasi berulang ordo pertama adalah aturan yang menentukan suku berikutnya dari satu suku sebelumnya saja",
 "Notasi": "akar bersarang dua tingkat ditulis √(2 + √2), pecahan bersusun dua tingkat ditulis 1 + 1/(1 + 1), dan relasi berulang ditulis x berikutnya = √(2 + x) dengan nilai awalnya ditetapkan lebih dulu",
 "Persamaan atau metode": "pertama tulis bentuknya sampai sejumlah tingkat yang terhingga, lalu hitung nilainya dari tingkat paling dalam ke luar, kemudian bandingkan hasilnya dengan nilai bentuk yang tingkatnya ditambah satu, selanjutnya nyatakan aturan pengulangannya sebagai x berikutnya = f(x) sehingga bentuk semula adalah titik tetap dari f, dan uji ulang apakah aturan itu menghasilkan nilai yang semakin mendekati sebuah bilangan tertentu",
 "Asumsi dan batas": "Penulisan bentuk bersarang hanya sah sebagai singkatan dari sebuah proses pengulangan yang jumlahnya terhingga, dan penafsirannya sebagai komposisi fungsi yang diulang tidak dibahas di sini karena tuntas di: Buku 02 Bab 12",
 "Contoh penerapan": "Contoh pertama menghitung √(2 + √2) untuk x awal = 0 sebagai bentuk dua tingkat yang nilainya 1,84775907 dan membandingkannya dengan √2 = 1,41421356 sebagai bentuk satu tingkat; contoh kedua menghitung pecahan bersusun tiga tingkat 1 + 1/(1 + 1/(1 + 1)) yang nilainya 1,66666667 dan membandingkannya dengan bentuk dua tingkat yaitu 1,5 sehingga keduanya bergerak mendekati 1,61803399",
 "Kesalahan umum": "membaca bentuk bersarang sebagai ungkapan yang sudah selesai padahal ia singkatan dari sebuah proses; menghitung nilainya dari luar ke dalam sehingga tingkat paling dalam terlewat; menyamakan bentuk yang tingkatnya terhingga dengan bentuk yang tingkatnya tak terhingga tanpa memeriksa kekonvergenannya",
 "Keterkaitan": "Cara memperkirakan sebuah nilai lewat hitungan berhingga yang semakin rapat sudah dipakai sejak Bab 1 buku ini, sedangkan penulisan bentuk berulang sebagai komposisi yang diulang dijelaskan di Buku 02 Bab 12",
},
"B": {
 "Tujuan": "Menetapkan bahwa nilai sebuah bentuk berulang adalah titik tetap dari aturan pengulangannya, sehingga nilainya dapat ditemukan dengan menyelesaikan persamaan titik tetap lalu menyaring akarnya memakai syarat tanda dan selangnya",
 "Cakupan": "Pengertian titik tetap sebuah aturan, persamaan yang diperoleh dengan mengganti bentuk itu dengan x, penyaringan akar yang tidak memenuhi syarat tanda, cara menguji calon nilai dengan substitusi balik, dan arti ketunggalan titik tetap bagi nilai bentuk semula",
 "Kedalaman": "Persamaan titik tetap diselesaikan sampai seluruh akarnya diperoleh lalu disaring dan diuji balik, tanpa membuktikan bahwa pengulangannya benar-benar menuju akar yang tersisa",
 "Istilah dan definisi": "Titik tetap sebuah aturan f adalah bilangan x yang memenuhi f(x) = x; calon nilai adalah sebuah akar persamaan titik tetap yang belum disaring; akar yang sah adalah akar yang terletak di selang tempat bentuk semula mengambil nilainya",
 "Notasi": "persamaan titik tetap ditulis x = f(x), bentuk akar bersarang ditulis x = √(2 + x) sehingga kuadratnya menjadi x² = 2 + x, dan penyaringan akarnya ditulis dengan syarat x ≥ 0 karena akar kuadrat tidak bernilai negatif",
 "Persamaan atau metode": "pertama ganti bentuk berulang itu dengan x sehingga diperoleh persamaan x = f(x), lalu pindahkan seluruh suku ke satu ruas agar persamaannya menjadi sebuah polinom, kemudian faktorkan polinom itu dan sebut semua akarnya, selanjutnya saring akarnya dengan syarat tanda dan dengan selang tempat bentuk semula berada, dan uji ulang akar yang tersisa dengan mensubstitusikannya balik ke aturan semula sebelum menyimpulkan nilainya",
 "Asumsi dan batas": "Persamaan titik tetap hanya menghasilkan calon nilai dan tidak menjamin pengulangannya menuju calon itu, sedangkan jaminan ketunggalan titik tetap bagi sebuah aturan yang mengerut tidak dibahas di sini karena tuntas di: Buku 35 Bab 4",
 "Contoh penerapan": "Contoh pertama menyelesaikan x = √(2 + x) untuk akar bersarang yang mengulang dirinya sehingga diperoleh x² − x − 2 = 0 dengan akar 2 dan −1, lalu syarat x ≥ 0 menyisakan x = 2 yang diuji balik sebagai √(2 + 2) = 2; contoh kedua menyelesaikan x = 1 + 1/x untuk pecahan bersusun sehingga diperoleh x² − x − 1 = 0 dengan akar positif (1 + √5)/2 = 1,61803399 yang diuji balik sebagai 1 + 1/1,61803399 = 1,61803399",
 "Kesalahan umum": "menerima seluruh akar persamaan titik tetap tanpa menyaringnya dengan syarat tanda; menguji calon nilai hanya dengan menghitung akarnya tanpa mensubstitusikannya balik ke aturan semula; menganggap titik tetap yang tunggal otomatis membuat pengulangannya konvergen dari setiap nilai awal",
 "Keterkaitan": "Kriteria kemonotonan yang menjamin pengulangan ini bergerak searah disediakan oleh Bab 14 buku ini, sedangkan ketunggalan titik tetap bagi sebuah aturan yang mengerut dibuktikan di Buku 35 Bab 4",
},
"C": {
 "Tujuan": "Menjaga calon nilai sebuah bentuk berulang dengan sebuah selang yang panjangnya mengecil pada setiap langkah, sehingga pembaca dapat menyebut ketelitian perkiraannya dan tahu kapan pengulangannya boleh dihentikan",
 "Cakupan": "Cara membentuk selang yang memuat nilai sebenarnya dari dua perkiraan berurutan, panjang selang sebagai batas galat, syarat penghentian pengulangan berdasarkan ketelitian yang diminta, dan peran kemonotonan dalam menjamin selang itu benar-benar mengecil",
 "Kedalaman": "Penjagaan dikerjakan sampai pembaca dapat menuliskan selang beserta panjangnya pada setiap langkah, tanpa menurunkan laju kekonvergenan pengulangannya",
 "Istilah dan definisi": "Selang penjagaan adalah selang yang memuat nilai sebenarnya dan kedua ujungnya berupa dua perkiraan berurutan; panjang selang adalah selisih kedua ujungnya; galat sebuah perkiraan adalah selisih antara perkiraan itu dan nilai sebenarnya yang besarnya tidak melebihi panjang selang",
 "Notasi": "selang penjagaan ditulis [a; b] dengan a ≤ nilai sebenarnya ≤ b, panjangnya ditulis b − a, dan syarat penghentiannya ditulis b − a ≤ 0,0001 bila ketelitian empat angka di belakang koma yang diminta",
 "Persamaan atau metode": "pertama hitung dua perkiraan berurutan dari aturan pengulangannya, lalu tentukan mana yang lebih kecil dan mana yang lebih besar dengan memeriksa kemonotonan pengulangannya, kemudian bentuk selang yang kedua ujungnya adalah kedua perkiraan itu dan hitung panjangnya sebagai b − a = selisih keduanya, selanjutnya bandingkan panjang selang tersebut dengan ketelitian yang diminta, dan nyatakan pengulangannya boleh dihentikan bila panjang selangnya sudah tidak melebihi ketelitian itu",
 "Asumsi dan batas": "Penjagaan ini mengandaikan nilai sebenarnya terletak di dalam selang yang dibentuk, dan jaminan adanya satu titik persekutuan bagi selang bersarang yang mengecil tidak dibahas di sini karena tuntas di: Buku 35 Bab 2",
 "Contoh penerapan": "Contoh pertama menjaga nilai pengulangan √(2 + x) untuk x awal = 0 dengan perkiraan berurutan 1,41421356 lalu 1,84775907 lalu 1,96157056 lalu 1,99036945 sehingga selang [1,99036945; 2] panjangnya 0,00963055; contoh kedua melanjutkan pengulangan itu satu langkah lagi yang memberi 1,99759091 sehingga selangnya menjadi [1,99759091; 2] dengan panjang 0,00240909 dan ketelitiannya membaik",
 "Kesalahan umum": "menyebut panjang selang sebagai nilai sebenarnya padahal ia hanyalah batas atas galatnya; menghentikan pengulangan sebelum panjang selangnya memenuhi ketelitian yang diminta; membentuk selang dari dua perkiraan yang tidak berurutan sehingga nilai sebenarnya dapat terletak di luarnya",
 "Keterkaitan": "Kemonotonan yang menjamin selang ini mengecil searah adalah kriteria yang dibangun pada Bab 14 buku ini, sedangkan pengertian baris nilai yang menuju satu bilangan dituntaskan di Buku 26 Bab 10",
},
"D": {
 "Tujuan": "Membedakan dua kegagalan sebuah pengulangan yaitu nilai yang berputar di antara beberapa bilangan dan nilai yang membesar tanpa batas, sehingga pembaca tidak menyebut salah satu dari keduanya sebagai kekonvergenan",
 "Cakupan": "Ciri sebuah siklus beserta periodenya, ciri pelarian nilai, cara mengenal keduanya dari beberapa suku pertama pengulangan, dan tindakan yang harus diambil sesudah kegagalan itu dikenali",
 "Kedalaman": "Kegagalan dikenali dengan menghitung beberapa suku pengulangan lalu membandingkannya, tanpa menurunkan syarat umum kekonvergenan sebuah relasi berulang",
 "Istilah dan definisi": "Siklus adalah keadaan ketika sebuah pengulangan kembali ke nilai yang sudah pernah muncul sehingga baris nilainya berulang dengan periode tertentu; pelarian nilai adalah keadaan ketika besar nilainya melewati setiap bilangan yang ditetapkan lebih dulu; periode adalah banyaknya langkah sebelum pengulangan kembali ke nilai semula",
 "Notasi": "sebuah siklus berperiode dua ditulis sebagai baris nilai 2 lalu 0,5 lalu 2, pelarian ditulis |x| > M untuk setiap M yang diberikan, dan kegagalan kekonvergenan dinyatakan dengan menyebut bahwa baris nilainya tidak menuju satu bilangan",
 "Persamaan atau metode": "pertama hitung beberapa suku pengulangan dari nilai awal yang ditetapkan, lalu bandingkan suku-suku itu untuk melihat apakah ada nilai yang muncul kembali, kemudian bila ada nilai yang berulang nyatakan pengulangannya bersiklus dan sebut periodenya sebagai p = banyaknya langkah sebelum nilainya kembali, selanjutnya bila nilainya membesar terus uji apakah ia melewati setiap bilangan M yang ditetapkan untuk menyatakan pelarian, dan simpulkan jenis kegagalannya sebelum memilih tindakan perbaikan",
 "Asumsi dan batas": "Pengenalan kegagalan ini bersandar pada sejumlah suku yang terhingga sehingga tidak dapat menggantikan sebuah syarat umum, dan syarat umum kekonvergenan sebuah relasi berulang tidak dibahas di sini karena tuntas di: Buku 26 Bab 10",
 "Contoh penerapan": "Contoh pertama mengulang aturan x berikutnya = 1/x untuk x awal = 2 sehingga memperoleh 0,5 lalu kembali ke 2 yang berarti pengulangannya bersiklus dengan periode dua dan tidak memiliki satu nilai tujuan; contoh kedua mengulang aturan x berikutnya = x² untuk x awal = 2 sehingga memperoleh 4, 16, dan 256 yang berarti nilainya melarikan diri karena melewati setiap bilangan yang ditetapkan",
 "Kesalahan umum": "menyebut sebuah siklus sebagai kekonvergenan karena nilainya tetap berada di sekitar bilangan yang sama; menghentikan pengulangan pada suku pertama yang tampak besar lalu menyimpulkan pelarian tanpa memeriksa suku berikutnya; mengganti nilai awalnya tanpa mencatat bahwa jenis kegagalannya dapat berubah",
 "Keterkaitan": "Pelarian nilai yang membuat sebuah limit tidak berupa bilangan hingga sudah diuraikan pada Bab 12 buku ini, sedangkan syarat umum kekonvergenan sebuah relasi berulang dituntaskan di Buku 26 Bab 10",
},
"E": {
 "Tujuan": "Menguji seluruh alur bentuk berulang pada sebuah akar bersarang yang ternyata bernilai bilangan bulat, sehingga pembaca melihat bahwa titik tetap, selang penjagaan, dan kemonotonan menghasilkan angka yang tepat dan bukan sekadar hampiran",
 "Cakupan": "Persamaan titik tetap dari sebuah akar bersarang dengan angka 6, penyaringan kedua akarnya, pengulangan numerik yang menuju bilangan bulat itu, selang penjagaan pada tiap langkahnya, dan arti ketepatan ini bagi pembaca",
 "Kedalaman": "Kasus ini dihitung sampai nilai bulatnya terbukti lewat substitusi balik dan lewat empat suku pengulangan, tanpa membahas akar bersarang dengan angka yang lain",
 "Istilah dan definisi": "Akar bersarang bernilai bulat adalah bentuk berulang yang titik tetapnya berupa sebuah bilangan bulat; substitusi balik adalah pemeriksaan dengan memasukkan titik tetap itu ke aturan semula; suku pengulangan adalah nilai yang diperoleh pada tiap langkah pengulangan",
 "Notasi": "bentuknya ditulis x = √(6 + x), persamaan titik tetapnya menjadi x² − x − 6 = 0 dengan akar 3 dan −2, dan syarat x ≥ 0 menyisakan x = 3 sebagai satu-satunya calon nilai yang sah",
 "Persamaan atau metode": "pertama tulis persamaan titik tetapnya sebagai x = √(6 + x), lalu kuadratkan kedua ruasnya sehingga diperoleh x² = 6 + x dan pindahkan seluruh suku agar menjadi x² − x − 6 = 0, kemudian faktorkan menjadi (x − 3)(x + 2) = 0 dan sebut kedua akarnya, selanjutnya saring dengan syarat x ≥ 0 sehingga tersisa x = 3, dan uji ulang dengan mensubstitusikan balik √(6 + 3) = 3 sebelum menyimpulkan nilainya tepat 3",
 "Asumsi dan batas": "Bentuk akar bersarang di sini diartikan sebagai pengulangan yang jumlahnya tak terhingga dan nilainya ada, sedangkan jaminan keberadaan nilai itu bagi sebuah aturan yang mengerut tidak dibahas di sini karena tuntas di: Buku 35 Bab 4",
 "Contoh penerapan": "Contoh pertama mengulang x berikutnya = √(6 + x) untuk x awal = 0 sehingga memperoleh 2,44948974 lalu 2,9068006 lalu 2,98442634 lalu 2,99740327 yang jelas menuju 3; contoh kedua memeriksa selang penjagaan pada langkah keempatnya yaitu [2,99740327; 3] dengan panjang 0,00259673 sehingga ketelitiannya sudah mencapai tiga angka di belakang koma",
 "Kesalahan umum": "menganggap nilai bulat yang diperoleh berarti pengulangannya tidak perlu diperiksa lagi; menerima akar −2 sebagai nilai bentuk semula padahal syarat x ≥ 0 menolaknya; menghitung suku pengulangan dari dalam ke luar sehingga urutan nilainya terbalik",
 "Keterkaitan": "Kemonotonan pengulangan ini yang membuat selang penjagaannya mengecil searah dijamin oleh kriteria pada Bab 14 buku ini, sedangkan operasi akar dan pangkat yang dipakai untuk menyaring akarnya disediakan di Buku 01 Bab 21",
},
},
16: {
"A": {
 "Tujuan": "Membedakan sebuah bilangan yang hanya membatasi nilai sebuah fungsi dari bilangan yang benar-benar dicapai sebagai nilai fungsi, sebab keduanya sering disamakan padahal yang kedua menuntut adanya titik tempat nilai itu terjadi",
 "Cakupan": "Pengertian batas atas dan pengertian nilai terbesar yang dicapai, contoh fungsi terbatas yang tidak mencapai batasnya pada selang buka, contoh fungsi yang mencapainya pada selang tutup, dan cara memeriksa pencapaian itu dengan mencari titiknya",
 "Kedalaman": "Perbedaan ini ditunjukkan lewat dua selang yang isinya hampir sama sehingga pembaca dapat menyebut titik pencapaiannya atau menunjukkan bahwa titik semacam itu tidak ada",
 "Istilah dan definisi": "Batas atas adalah bilangan M dengan f(x) ≤ M untuk setiap x di selang itu; nilai terbesar yang dicapai adalah bilangan M dengan f(x) ≤ M untuk setiap x dan ada sebuah titik c di selang itu sehingga f(c) = M; selang buka tidak mengikutkan kedua ujungnya sedangkan selang tutup mengikutkannya",
 "Notasi": "batas atas ditulis f(x) ≤ M, pencapaiannya ditulis f(c) = M dengan c berada di dalam selang, dan ketiadaan pencapaian dinyatakan dengan menunjukkan bahwa f(x) < M untuk setiap x di selang itu",
 "Persamaan atau metode": "pertama tentukan satu calon batas atas M dari perilaku fungsinya, lalu uji apakah f(x) ≤ M berlaku untuk setiap x di selang yang ditinjau, kemudian cari sebuah titik c di selang itu yang memenuhi f(c) = M, selanjutnya bila titik semacam itu tidak ada tunjukkan bahwa f(x) < M untuk setiap x sehingga batasnya tidak pernah dicapai, dan simpulkan bedanya dengan menyebut selang mana yang mengizinkan pencapaian",
 "Asumsi dan batas": "Perbedaan ini bergantung pada selang yang dipilih sehingga selangnya wajib disebut lebih dulu, dan pembahasan batas atas terkecil sebagai sebuah bilangan tidak dibahas di sini karena tuntas di: Buku 35 Bab 2",
 "Contoh penerapan": "Contoh pertama menelaah f(x) = x pada selang (0; 1) yang terbatas oleh 1 dengan f(0,9) = 0,9 dan f(0,99) = 0,99 namun tidak pernah mencapai 1 karena setiap titik di selang itu kurang dari 1; contoh kedua menelaah fungsi yang sama untuk x pada selang [0; 1] yang mencapai batasnya di c = 1 sebab f(1) = 1 walaupun kedua selang itu berisi titik yang hampir sama",
 "Kesalahan umum": "menyebut sebuah batas atas sebagai nilai terbesar yang dicapai tanpa mencari titik pencapaiannya; memeriksa pencapaian pada selang buka yang kedua ujungnya tidak diikutkan; menganggap fungsi yang terbatas pasti memiliki nilai terbesar pada selang mana pun",
 "Keterkaitan": "Keterbatasan sebagai syarat yang berdiri sendiri sudah diperiksa pada Bab 14 buku ini, sedangkan pengertian batas atas terkecil bagi sebuah himpunan nilai dijelaskan di Buku 35 Bab 2",
},
"B": {
 "Tujuan": "Menyatakan teorema nilai ekstrem beserta kedua syaratnya secara tepat, yaitu kekontinuan pada sebuah selang yang tertutup dan terbatas, sehingga pembaca dapat memutuskan kapan teorema itu boleh dipakai",
 "Cakupan": "Bunyi teorema nilai ekstrem, kedua syarat yang tidak boleh dilewatkan, contoh pemakaian yang sah pada sebuah polinom, contoh penolakan ketika salah satu syaratnya hilang, dan bentuk kesimpulan yang dihasilkan teorema ini",
 "Kedalaman": "Teorema diterima sebagai pernyataan jadi lalu dipakai untuk memutuskan keberadaan nilai terbesar dan nilai terkecil, tanpa menurunkannya dari sifat kelengkapan bilangan real",
 "Istilah dan definisi": "Teorema nilai ekstrem menyatakan sebuah fungsi yang kontinu pada selang tertutup dan terbatas mencapai nilai terbesar dan nilai terkecilnya di selang itu; kontinu pada sebuah selang berarti kontinu di setiap titik dalam selang termasuk kedua ujungnya dengan limit satu sisi yang sesuai",
 "Notasi": "selang tertutup dan terbatas ditulis [a; b] dengan a dan b berupa bilangan hingga, dan kesimpulan teoremanya ditulis ada c dan d di [a; b] sehingga f(c) ≤ f(x) ≤ f(d) untuk setiap x di selang itu",
 "Persamaan atau metode": "pertama periksa apakah selangnya tertutup dan terbatas dengan menyebut kedua ujungnya sebagai bilangan hingga, lalu periksa kekontinuan fungsinya di setiap titik selang itu termasuk kedua ujungnya, kemudian bila kedua syarat itu terpenuhi nyatakan nilai terbesar dan nilai terkecilnya pasti dicapai, selanjutnya cari titik c dan d tempat keduanya dicapai sehingga f(c) ≤ f(x) ≤ f(d) dengan menghitung nilai fungsi pada titik-titik yang dicurigai, dan uji ulang bahwa tidak ada titik lain di selang itu yang memberi nilai lebih besar atau lebih kecil",
 "Asumsi dan batas": "Teorema ini diterima tanpa pembuktian dari sifat kelengkapan bilangan real, dan pembuktian itu tidak dibahas di sini karena tuntas di: Buku 35 Bab 3",
 "Contoh penerapan": "Contoh pertama memakai teorema ini untuk f(x) = x² − 2x pada selang [0; 3] yang kontinu dan selangnya tertutup sehingga nilai terkecilnya −1 dicapai di x = 1 dan nilai terbesarnya 3 dicapai di x = 3 dengan f(0) = 0 serta f(2) = 0 sebagai pembanding; contoh kedua menolak pemakaiannya untuk g(x) = x pada selang (0; 1) karena selangnya tidak tertutup sehingga batas atas 1 tidak pernah dicapai walaupun fungsinya kontinu",
 "Kesalahan umum": "memakai teorema ini pada sebuah selang buka lalu menyimpulkan nilai terbesarnya ada; memeriksa kekontinuan hanya di titik dalam dan melupakan kedua ujung selangnya; menyebut nilai terbesar sebagai sebuah batas atas tanpa menunjukkan titik pencapaiannya",
 "Keterkaitan": "Kekontinuan di sebuah titik yang menjadi syarat pertama teorema ini sudah ditetapkan pada Bab 9 buku ini, sedangkan pencarian nilai ekstrem sebuah fungsi dengan alat turunan dikerjakan di Buku 06 Bab 6",
},
"C": {
 "Tujuan": "Memperkenalkan kekontinuan seragam sebagai kekontinuan yang satu deltanya berlaku untuk seluruh titik di selang itu sekaligus, dan membedakannya dari kekontinuan titik demi titik yang deltanya boleh berbeda di tiap titik",
 "Cakupan": "Beda urutan penetapan delta dan epsilon pada kedua jenis kekontinuan, contoh fungsi yang kontinu seragam pada seluruh garis real, contoh fungsi yang kontinu namun tidak seragam pada sebuah selang buka, dan arti satu delta bagi seluruh selang",
 "Kedalaman": "Perbedaan ini dijelaskan lewat urutan penetapan delta terhadap titiknya dan lewat satu contoh berangka, tanpa membuktikan teorema yang menyatakan selang tertutup menjamin kekontinuan seragam",
 "Istilah dan definisi": "Kekontinuan titik demi titik berarti untuk setiap titik dan setiap epsilon ada delta yang bergantung pada titik itu; kekontinuan seragam berarti untuk setiap epsilon ada satu delta yang berlaku untuk setiap pasangan titik di selang itu; delta seragam adalah delta yang tidak bergantung pada titiknya",
 "Notasi": "kekontinuan seragam ditulis untuk setiap epsilon > 0 ada delta > 0 sehingga |x − y| < delta berakibat |f(x) − f(y)| < epsilon bagi setiap x dan y di selang itu, dan ketergantungan delta pada titiknya ditandai dengan menulis delta sebagai fungsi dari titik tersebut",
 "Persamaan atau metode": "pertama tetapkan epsilon lebih dulu tanpa menyebut titiknya, lalu cari delta yang hanya bergantung pada epsilon, kemudian uji delta itu pada dua titik sembarang di selang dengan memeriksa apakah |x − y| < delta berakibat |f(x) − f(y)| < epsilon, selanjutnya bila pengujian itu gagal untuk satu pasangan titik nyatakan deltanya bergantung pada titik sehingga kekontinuannya tidak seragam, dan simpulkan jenis kekontinuan yang dimiliki fungsi itu pada selang tersebut",
 "Asumsi dan batas": "Selang tempat kekontinuan seragam diuji wajib disebut karena sifat ini dapat hilang ketika selangnya diperluas, dan buktinya dari sifat kelengkapan tidak dibahas di sini karena tuntas di: Buku 35 Bab 3",
 "Contoh penerapan": "Contoh pertama memeriksa f(x) = 2x pada seluruh garis real dengan epsilon = 0,1 sehingga delta = 0,05 berlaku untuk setiap pasangan titik karena |f(x) − f(y)| = 2|x − y| = 2 × 0,05 = 0,1; contoh kedua memeriksa g(x) = 1/x pada selang (0; 1) yang kontinu di setiap titiknya namun tidak seragam sebab untuk epsilon = 0,1 pasangan x = 0,01 dan y = 0,011 memberi |x − y| = 0,001 dengan selisih nilai 100 − 90,90909091 = 9,09090909",
 "Kesalahan umum": "menyebut kekontinuan di setiap titik sebagai kekontinuan seragam tanpa memeriksa apakah satu delta berlaku untuk semuanya; mencari delta sesudah titiknya ditetapkan lalu mengklaim delta itu seragam; memperluas sebuah selang tanpa memeriksa ulang apakah delta seragamnya masih berlaku",
 "Keterkaitan": "Urutan penetapan epsilon lalu delta yang dibalik pada sifat ini berasal dari definisi yang dibangun pada Bab 2 buku ini, sedangkan pernyataan bahwa selang tertutup menjamin kekontinuan seragam dibuktikan di Buku 35 Bab 3",
},
"D": {
 "Tujuan": "Menunjukkan dua jalan kegagalan teorema nilai ekstrem yaitu selang yang tidak menutup dan fungsi yang terputus, sehingga pembaca dapat mengenali sumber kegagalannya dan tidak menyalahkan teoremanya",
 "Cakupan": "Kegagalan karena ujung selangnya tidak diikutkan, kegagalan karena sebuah loncat hingga di dalam selang, contoh angka masing-masing jalan, dan cara memperbaiki syaratnya agar teorema itu kembali berlaku",
 "Kedalaman": "Kegagalan ditunjukkan dengan menghitung nilai fungsi pada titik-titik yang semakin mendekati ujung selang atau titik loncatannya, tanpa membuktikan ketiadaan nilai terbesar secara formal",
 "Istilah dan definisi": "Selang buka adalah selang yang tidak mengikutkan ujungnya sehingga titik pencapaian dapat terletak di luar selang; fungsi terputus adalah fungsi yang memiliki sebuah titik tempat limit kiri dan limit kanannya tidak sama atau tidak sama dengan nilai fungsinya; loncat hingga adalah selisih antara kedua limit satu sisi yang berupa bilangan hingga",
 "Notasi": "ketiadaan nilai terbesar ditulis tidak ada c di selang itu sehingga f(c) = M, keterputusan di c ditulis limit kiri di c tidak sama dengan limit kanan di c, dan perbaikan syaratnya ditulis dengan mengganti selang buka menjadi selang tutup",
 "Persamaan atau metode": "pertama sebut syarat teorema yang diduga tidak terpenuhi, lalu tunjukkan kegagalannya dengan menghitung nilai fungsi pada titik-titik yang semakin mendekati ujung selang atau titik loncatannya, kemudian bandingkan nilai-nilai itu dengan calon nilai terbesar M untuk memperlihatkan bahwa f(x) ≠ M untuk setiap x di selang itu, selanjutnya perbaiki syaratnya dengan menutup selangnya atau dengan menghilangkan keterputusannya, dan uji ulang apakah sesudah perbaikan itu teoremanya kembali berlaku",
 "Asumsi dan batas": "Kegagalan yang ditunjukkan di sini bersifat contoh dan tidak menggantikan sebuah penolakan formal, sedangkan fungsi sepotong sebagai sumber keterputusan yang paling sering muncul tidak dibahas di sini karena tuntas di: Buku 02 Bab 5",
 "Contoh penerapan": "Contoh pertama menelaah g(x) = x untuk x < 1 dan g(x) = 0,5 untuk x ≥ 1 pada selang [0; 2] yang tertutup namun terputus di x = 1 sehingga g(0,9) = 0,9 mendekati 1 tetapi g(1) = 0,5 dan nilai terbesar 1 tidak pernah dicapai; contoh kedua menelaah f(x) = x pada selang (0; 1) yang kontinu namun selangnya buka sehingga f(0,99) = 0,99 dan nilai terbesar 1 terletak di ujung yang tidak diikutkan",
 "Kesalahan umum": "menyalahkan teoremanya padahal syarat selang tertutup atau syarat kekontinuan yang tidak terpenuhi; menganggap fungsi yang terputus pada satu titik saja masih dapat dijamin mencapai nilai terbesarnya; menutup sebuah selang tanpa memeriksa apakah fungsinya masih terdefinisi di kedua ujungnya",
 "Keterkaitan": "Jenis keterputusan yang membuat nilai terbesar tidak tercapai di sini sudah digolongkan pada Bab 10 buku ini, sedangkan fungsi sepotong sebagai sumber keterputusan itu dijelaskan di Buku 02 Bab 5",
},
"E": {
 "Tujuan": "Menguji teorema nilai ekstrem pada fungsi satu per x yang selangnya buka di sebelah kiri, sehingga pembaca melihat kegagalan keterbatasan dan kegagalan pencapaian terjadi bersamaan pada satu objek",
 "Cakupan": "Perilaku 1/x pada selang (0; 1] yang tidak terbatas di atas, nilai terkecil yang tetap dicapai di ujung kanannya, arti kasus ini bagi kedua syarat teorema, dan perbandingannya dengan selang yang ditutup di kedua ujung",
 "Kedalaman": "Kasus ini dihitung pada tiga titik yang semakin dekat ke nol sehingga pembaca dapat menyebut bahwa tidak ada batas atas hingga, tanpa memakai perilaku tak hingga sebagai alat bukti",
 "Istilah dan definisi": "Tidak terbatas di atas berarti untuk setiap bilangan M ada x di selang itu dengan f(x) > M; nilai terkecil yang dicapai berarti ada c di selang itu sehingga f(c) ≤ f(x) untuk setiap x di selang itu; ujung buka adalah ujung sebuah selang yang tidak diikutkan sebagai anggotanya",
 "Notasi": "selangnya ditulis (0; 1] sehingga 0 tidak diikutkan namun 1 diikutkan, ketiadaan batas atas ditulis f(x) > M untuk setiap M yang diberikan, dan nilai terkecilnya ditulis f(1) = 1",
 "Persamaan atau metode": "pertama tetapkan sebuah bilangan M sebesar apa pun sebagai calon batas atas, lalu pilih x = 1/M bila M lebih besar dari 1 sehingga x tetap berada di dalam selang (0; 1], kemudian hitung f(x) = 1/x = M yang menunjukkan calon itu dapat dilampaui, selanjutnya periksa ujung kanan selangnya dengan menghitung f(1) = 1 dan bandingkan dengan nilai fungsi di titik lain, dan simpulkan bahwa nilai terkecilnya dicapai di x = 1 sementara nilai terbesarnya tidak ada",
 "Asumsi dan batas": "Selang yang ditinjau tidak memuat nol sehingga fungsinya terdefinisi di setiap titiknya, dan perilaku hasil bagi yang penyebutnya menuju nol sudah diuraikan pada Bab 12 buku ini sehingga tidak ada materi yang didelegasikan",
 "Contoh penerapan": "Contoh pertama menghitung f(x) = 1/x pada selang (0; 1] di tiga titik yaitu f(1) = 1, f(0,1) = 10, dan f(0,01) = 100 sehingga calon batas atas M = 50 sudah terlampaui di x = 0,1; contoh kedua memeriksa apakah nilai terkecilnya dicapai pada selang yang sama dan memperoleh f(1) = 1 yang tidak melebihi f(x) untuk setiap x di selang itu, sehingga nilai terkecilnya ada walaupun nilai terbesarnya tidak",
 "Kesalahan umum": "menyebut fungsi ini terbatas karena nilainya kecil di dekat ujung kanan selangnya; menganggap nilai terkecil yang dicapai sekaligus menjamin adanya nilai terbesar; menutup selangnya di nol tanpa menyadari fungsinya tidak terdefinisi di titik itu",
 "Keterkaitan": "Perilaku hasil bagi yang penyebutnya menuju nol sudah diuraikan pada Bab 12 buku ini, sedangkan pembacaan grafik sebuah fungsi yang meledak di ujung selang dikerjakan di Buku 06 Bab 8",
},
},
}

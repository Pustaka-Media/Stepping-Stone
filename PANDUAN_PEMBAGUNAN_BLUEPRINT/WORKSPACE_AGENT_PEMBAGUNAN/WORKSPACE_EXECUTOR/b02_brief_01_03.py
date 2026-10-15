# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 1, 2, dan 3 − 150 field.

Judul bab dan kelima belas judul subbab disalin dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md
Bagian 4, yaitu blok di antara `=== MULAI INDEKS ===` dan `=== AKHIR INDEKS ===` yang
sha256-nya 2590c6e27e14a03eba4e667d33eb5a5a1960e60a992cf51010aaebd36cc886e4 ketika
calc_b2.json dibangun. Blok itu adalah RANCANGAN EKSEKUTOR dan masih MENUNGGU PENGESAHAN
AUDITOR, jadi bila Auditor menetapkan ulang strukturnya, naskah di berkas ini ikut
disesuaikan dan bukan dipertahankan.

ANGKA: seluruh nilai dihitung ulang dengan python3 pada 2026-10-16 sebelum ditulis.
Nilai yang dipakai:
Bab 1  f = 2x + 1 memberi −1, 1, 3, 5 untuk x = −1 / 0 / 1 / 2; f = x² − 1 memberi 3, 0,
       −1, 0, 3 untuk x = −2 / −1 / 0 / 1 / 2; x² dan x³ di x = 2 memberi 4 dan 8 serta
       di x = −2 memberi 4 dan −8; lingkaran x² + y² = 4 memberi y = 2 dan −2 di x = 0
       serta y = 1,73205081 dan −1,73205081 di x = 1; garis tegak x = 3 memuat titik
       (3, −1), (3, 0), dan (3, 5).
Bab 2  tanda 0 dan 4 dengan delapan bagian memberi skala 0,5 per bagian, tanda 0 dan 10
       dengan lima bagian memberi skala 2; interpolasi baca y = 2x + 1 antara x = 2 dengan
       y = 5 dan x = 4 dengan y = 9 memberi 7 di x = 3, tepat sama dengan hitungannya;
       5 km = 5000 m dengan faktor 1000; gambar berskala 1 mm per satuan yang dibaca 2,3
       padahal nilainya 2,31 memberi galat 0,01; sumbu patah yang bagian pertamanya
       mewakili 1 dan bagian keduanya mewakili 10 membuat titik yang tampak di tengah
       sebenarnya bernilai 10 dan bukan 5,5.
Bab 3  kurva dari x = −2 sampai x = 4 memberi domain [−2; 4] dengan panjang 6; f = x² − 1
       pada [−2; 2] memberi nilai terkecil −1 di x = 0 dan terbesar 3 di x = ±2 sehingga
       range-nya [−1; 3]; f = 1/x pada [1; 4] memberi 1, 0,5, dan 0,25 sehingga range-nya
       [0,25; 1]; f = √(x² − 4) memberi 0 di x = 2, 2,23606798 di x = 3 dan di x = −3,
       serta 1,5 di x = 2,5.

CATATAN PENULISAN: bilangan besar ditulis tanpa pemisah ribuan, sebab pemisah titik seperti
5.000 akan tertangkap larangan angka bertitik desimal pada pemeriksa field.

ANGGARAN R1: berkas ini memakai NOL rujukan maju. Rujukan internalnya meninggal atau berupa
`Subbab X di bab ini`, dan rujukan lintas buku selalu ditulis lengkap `Buku NN Bab M` dengan
nomor bab di dalam rentang buku tujuan menurut JUMLAH_BAB_36_BUKU.md: Buku 01 (24 bab),
Buku 03 (17), Buku 04 (17), Buku 06 (18).

CATATAN BATAS WILAYAH: uji garis vertikal BUKAN milik buku ini, pemiliknya Buku 01 Bab 12.
Karena itu Subbab 1D dan 1E hanya menggarap ciri visual sebuah kurva dan mendelegasikan
ujinya ke Buku 01 Bab 12, sesuai putusan Operator yang mengunci tujuh perkara Buku 01.
"""

BRIEF = {
1: {
"A": {
 "Tujuan": "Menetapkan bahwa sebuah titik pada bidang adalah catatan satu pasangan masukan dan keluaran, sehingga sebuah grafik tidak lain adalah kumpulan seluruh pasangan itu yang digambar bersamaan",
 "Cakupan": "Arti koordinat sebuah titik sebagai pasangan terurut, cara menempatkan satu titik dari satu pasangan nilai, arti kumpulan titik sebagai catatan seluruh pasangan, dan beda antara satu titik dan sebuah kurva",
 "Kedalaman": "Penempatan titik dikerjakan sampai pembaca dapat menyebut pasangan nilai yang diwakili sebuah titik, tanpa membahas persamaan kurva yang melalui titik-titik itu",
 "Istilah dan definisi": "Pasangan terurut adalah dua bilangan yang ditulis berurutan sehingga yang pertama disebut masukan dan yang kedua disebut keluaran; sebuah titik pada bidang adalah gambar satu pasangan terurut; kumpulan titik adalah seluruh pasangan yang dimiliki sebuah fungsi",
 "Notasi": "pasangan terurut ditulis (x, y) dengan x sebagai masukan dan y sebagai keluaran, sebuah titik ditulis sebagai anggota bidang, dan kumpulan titik dari sebuah fungsi ditulis sebagai himpunan seluruh pasangan (x, f(x))",
 "Persamaan atau metode": "pertama tetapkan aturan fungsinya, lalu pilih satu nilai masukan x, kemudian hitung keluarannya sehingga diperoleh y = f(x), selanjutnya tempatkan titik (x, y) pada bidang dengan berjalan sejauh x ke arah mendatar dan sejauh y ke arah tegak, dan uji ulang letaknya dengan membaca kembali koordinat titik itu dari kedua sumbu",
 "Asumsi dan batas": "Bidang yang dipakai adalah bidang koordinat tegak lurus dengan skala yang sama pada kedua sumbu, dan pengertian fungsi sebagai sebuah pemetaan tidak dibahas di sini karena tuntas di: Buku 01 Bab 11",
 "Contoh penerapan": "Contoh pertama menempatkan titik-titik dari f(x) = 2x + 1 untuk x = −1, 0, 1, dan 2 sehingga diperoleh pasangan (−1, −1), (0, 1), (1, 3), dan (2, 5) yang keempatnya terletak pada satu garis lurus; contoh kedua menempatkan satu titik saja dari aturan yang sama untuk x = 3 yaitu (3, 7) dan menunjukkan bahwa satu titik belum memperlihatkan bentuk apa pun",
 "Kesalahan umum": "menukar urutan masukan dan keluaran sehingga titik ditempatkan pada kedudukan yang salah; menggambar sebuah titik tanpa menyebut aturan yang menghasilkannya sehingga titik itu tidak dapat diperiksa ulang; menganggap satu titik sudah cukup untuk menyimpulkan bentuk sebuah kurva",
 "Keterkaitan": "Kumpulan seluruh titik yang dibahas pada Subbab B di bab ini disusun dari aturan yang sama, sedangkan pengertian pemetaan beserta notasi fungsi yang menjadi sumber pasangannya dijelaskan di Buku 01 Bab 11",
},
"B": {
 "Tujuan": "Menunjukkan alur dari sebuah aturan hitung menjadi himpunan titik lalu menjadi kurva, sehingga pembaca menyadari bahwa menggambar grafik adalah menghitung pasangan dan bukan mengira-ngira bentuk",
 "Cakupan": "Urutan memilih masukan, menghitung keluaran, menempatkan titik, dan menyambungnya menjadi kurva; banyaknya titik yang wajar; pemilihan masukan yang mewakili bentuk; dan beda kurva dari rangkaian titik yang terputus",
 "Kedalaman": "Alur dikerjakan sampai pembaca dapat menghasilkan sebuah kurva dari aturan yang diberikan, tanpa membahas cara memilih masukan yang optimal untuk fungsi yang rumit",
 "Istilah dan definisi": "Himpunan titik adalah seluruh pasangan yang sudah dihitung; kurva adalah gambar yang diperoleh ketika titik-titik yang berdekatan disambung karena aturannya berlaku untuk setiap masukan di antaranya; masukan yang mewakili adalah masukan yang memperlihatkan perubahan arah atau ujung sebuah selang",
 "Notasi": "himpunan titik ditulis sebagai daftar pasangan (x, f(x)), kurva ditulis sebagai himpunan seluruh pasangan dengan x berjalan pada sebuah selang, dan penyambungan titik dinyatakan dengan menulis selang tempat aturan itu berlaku",
 "Persamaan atau metode": "pertama tentukan selang masukan yang akan digambar, lalu pilih beberapa masukan yang mewakili termasuk ujung selang dan titik tempat bentuknya berubah, kemudian hitung keluaran tiap masukan sehingga diperoleh daftar pasangan (x, f(x)), selanjutnya tempatkan seluruh titik itu pada bidang, dan uji ulang dengan menghitung satu masukan tambahan di antara dua titik yang sudah ada sebelum menyambungnya menjadi kurva",
 "Asumsi dan batas": "Aturan yang digambar berlaku untuk setiap masukan pada selang yang dipilih sehingga penyambungan titik dapat dipertanggungjawabkan, dan cara membaca kedudukan titik pada bidang tidak dibahas di sini karena tuntas di: Buku 01 Bab 8",
 "Contoh penerapan": "Contoh pertama menggambar f(x) = x² − 1 untuk x pada selang [−2; 2] dengan masukan −2, −1, 0, 1, dan 2 sehingga diperoleh pasangan (−2, 3), (−1, 0), (0, −1), (1, 0), dan (2, 3) yang tersambung menjadi sebuah lengkung; contoh kedua menambahkan masukan x = 0,5 yang memberi −0,75 untuk memastikan lengkung itu tidak berpatah di antara dua titik yang sudah ada",
 "Kesalahan umum": "menyambung titik-titik tanpa menghitung masukan tambahan di antaranya sehingga bentuk sebenarnya terlewat; memilih masukan yang seluruhnya berada di satu sisi titik balik sehingga bentuk kurvanya tidak tampak; menggambar kurva tanpa menyebut selang masukan yang diwakilinya",
 "Keterkaitan": "Titik-titik yang dihasilkan alur ini dibaca kembali bentuknya pada Subbab C di bab ini, sedangkan penempatan titik pada bidang koordinat beserta pengertian jarak dua titik disediakan di Buku 01 Bab 8",
},
"C": {
 "Tujuan": "Melatih pembacaan bentuk sebuah kurva sebagai ringkasan perilaku fungsinya, sehingga pembaca dapat menyebut di mana fungsinya naik, di mana turun, dan bagaimana perilakunya di ujung selang tanpa menghitung ulang",
 "Cakupan": "Ciri bentuk yang terbaca dari sebuah kurva yaitu arah naik dan turun, kedudukan titik tertinggi dan terendah, perilaku di kedua ujung, dan simetri yang tampak; cara menerjemahkan tiap ciri menjadi pernyataan tentang fungsinya",
 "Kedalaman": "Pembacaan dikerjakan sampai pembaca dapat membuat empat pernyataan tentang sebuah kurva yang diberikan, tanpa menurunkan pernyataan itu dari sebuah aturan aljabar",
 "Istilah dan definisi": "Arah naik berarti keluarannya membesar ketika masukannya membesar pada selang yang ditinjau; titik tertinggi dan terendah adalah titik tempat arah itu berganti; perilaku ujung adalah kecenderungan kurva ketika masukannya mendekati ujung selangnya; simetri yang tampak adalah kesamaan bentuk pada dua bagian kurva",
 "Notasi": "arah naik dinyatakan untuk sebuah selang dengan menyebut kedua ujungnya, titik tertinggi ditulis sebagai pasangan (x, y), dan perilaku ujung dinyatakan dengan menyebut arah keluaran ketika masukan mendekati ujung selang",
 "Persamaan atau metode": "pertama sebut selang masukan yang digambar oleh kurva itu, lalu telusuri kurvanya dari kiri ke kanan dan catat setiap tempat arahnya berganti, kemudian nyatakan selang tempat kurvanya naik dan selang tempat kurvanya turun, selanjutnya sebut titik tertinggi dan terendah beserta pasangan koordinatnya dengan y = keluaran terbesar pada selang itu, dan uji ulang tiap pernyataan dengan memilih satu masukan di dalam selang yang dinyatakan lalu membandingkan keluarannya",
 "Asumsi dan batas": "Kurva yang dibaca dianggap sudah digambar dengan skala yang benar pada kedua sumbu, dan penelaahan perilaku ujung kurva secara aljabar tidak dibahas di sini karena tuntas di: Buku 01 Bab 20",
 "Contoh penerapan": "Contoh pertama membaca kurva f(x) = x² untuk x pada selang [−2; 2] yang turun pada selang [−2; 0], naik pada selang [0; 2], dan memiliki titik terendah (0, 0) dengan nilai 4 di kedua ujungnya; contoh kedua membandingkannya dengan kurva g(x) = x³ pada selang yang sama yang naik di seluruh selang, bernilai 8 di x = 2, dan bernilai −8 di x = −2 sehingga bentuk keduanya berbeda walaupun selangnya sama",
 "Kesalahan umum": "menyebut sebuah kurva naik di seluruh selang hanya karena ujung kanannya lebih tinggi dari ujung kirinya; membaca titik tertinggi dari gambar tanpa memeriksa apakah titik itu berada di dalam selang yang digambar; menerjemahkan simetri yang tampak menjadi pernyataan aljabar tanpa mengujinya pada dua masukan yang berpasangan",
 "Keterkaitan": "Bentuk kurva yang dibaca di sini digambar lebih dulu lewat alur pada Subbab B di bab ini, sedangkan perilaku akar, multiplisitas, dan ujung kurva secara aljabar digarap di Buku 01 Bab 20",
},
"D": {
 "Tujuan": "Menunjukkan ciri visual sebuah kurva yang gagal menjadi grafik satu fungsi, yaitu adanya satu garis tegak yang memuat lebih dari satu titik kurva, tanpa mengambil alih uji formal yang sudah dimiliki buku lain",
 "Cakupan": "Ciri visual kegagalan berupa dua titik atau lebih yang segaris tegak, contoh sebuah kurva lingkaran yang memperlihatkan ciri itu, cara menunjukkan kegagalan cukup dengan satu masukan, dan penunjukan ke uji formal yang sudah ada",
 "Kedalaman": "Ciri visual dikenali sampai pembaca dapat menunjuk satu masukan yang memiliki dua keluaran, tanpa menurunkan atau mengulang uji formalnya",
 "Istilah dan definisi": "Garis tegak adalah garis yang seluruh titiknya memiliki masukan yang sama; dua titik yang segaris tegak adalah dua titik dengan masukan sama namun keluaran berbeda; kegagalan menjadi grafik fungsi berarti ada satu masukan yang dipasangkan dengan lebih dari satu keluaran",
 "Notasi": "dua titik yang segaris tegak ditulis (x, y) dan (x, z) dengan y ≠ z, kedudukan mendatar yang diperiksa disebut dengan nilai masukannya, dan kegagalan dinyatakan dengan menyebut masukan x yang memiliki dua keluaran berbeda",
 "Persamaan atau metode": "pertama telusuri kurva dari kiri ke kanan sambil memperhatikan apakah ada kedudukan mendatar yang memuat dua titik atau lebih, lalu pilih satu kedudukan mendatar yang memuat dua titik dan catat masukan yang sama pada keduanya, kemudian bandingkan kedua keluarannya untuk memastikan y ≠ z pada kedua titik itu, selanjutnya nyatakan bahwa masukan itu memiliki lebih dari satu keluaran sehingga kurvanya gagal menjadi grafik sebuah fungsi, dan uji ulang dengan memilih kedudukan mendatar yang lain",
 "Asumsi dan batas": "Ciri visual ini hanya menunjukkan kegagalan dan uji formalnya beserta seluruh pengecualiannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 12",
 "Contoh penerapan": "Contoh pertama menunjukkan lingkaran x² + y² = 4 untuk x pada selang [−2; 2] yang di x = 0 memuat titik (0, 2) dan (0, −2) sehingga satu masukan memiliki dua keluaran yang berbeda; contoh kedua menunjukkan lingkaran yang sama di x = 1 memuat titik (1, 1,73205081) dan (1, −1,73205081) sehingga kegagalannya tidak hanya terjadi di satu kedudukan",
 "Kesalahan umum": "menyatakan sebuah kurva gagal menjadi grafik fungsi hanya karena bentuknya melengkung; menunjuk dua titik yang tidak segaris tegak sebagai bukti kegagalan; mengambil alih uji formal beserta pengecualiannya padahal uji itu milik buku lain",
 "Keterkaitan": "Kasus paling ekstrem dari ciri visual ini digarap pada Subbab E di bab ini, sedangkan uji formal atas relasi yang bukan fungsi beserta seluruh pengecualiannya dijelaskan di Buku 01 Bab 12",
},
"E": {
 "Tujuan": "Menguji pengertian grafik fungsi pada kasus paling ekstrem yaitu sebuah kurva yang seluruh titiknya terletak pada satu garis tegak, sehingga pembaca melihat bahwa kegagalan itu dapat terjadi secara menyeluruh dan bukan hanya di satu dua tempat",
 "Cakupan": "Kurva berupa satu garis tegak beserta seluruh titiknya, alasan setiap masukan pada garis itu memiliki banyak keluaran, perbandingannya dengan kurva yang gagal hanya di beberapa tempat, dan arti kasus ini bagi pembacaan sebuah gambar",
 "Kedalaman": "Kasus ini diperiksa pada tiga titik sehingga pembaca dapat menyebut bahwa kegagalannya terjadi di setiap titik kurva, tanpa membahas persamaan garis sebagai objek aljabar",
 "Istilah dan definisi": "Garis tegak sebagai kurva adalah himpunan seluruh titik dengan masukan yang sama; kegagalan menyeluruh berarti setiap titik pada kurva itu berbagi masukan yang sama dengan setiap titik lainnya; pembanding sebagian adalah kurva yang kegagalannya hanya terjadi pada beberapa kedudukan mendatar",
 "Notasi": "garis tegak di masukan 3 ditulis sebagai himpunan titik (3, y) untuk setiap y yang diizinkan, tiga titik contohnya ditulis (3, −1), (3, 0), dan (3, 5), dan kegagalan menyeluruh dinyatakan dengan menyebut bahwa seluruh titik berbagi masukan 3",
 "Persamaan atau metode": "pertama sebut masukan tunggal yang dimiliki seluruh titik kurva, lalu ambil tiga titik pada kurva itu dan tulis ketiga pasangannya, kemudian periksa bahwa ketiga masukan itu sama sehingga x = 3 pada ketiganya sedangkan ketiga keluarannya berbeda yaitu −1 ≠ 0 dan 0 ≠ 5, selanjutnya nyatakan bahwa setiap kedudukan mendatar pada kurva itu memuat lebih dari satu titik sehingga kegagalannya menyeluruh, dan uji ulang dengan membandingkannya terhadap sebuah kurva yang kegagalannya hanya terjadi di beberapa tempat",
 "Asumsi dan batas": "Kurva pada kasus ini diperlakukan sebagai himpunan titik dan bukan sebagai grafik sebuah fungsi, dan penulisan sebuah garis sebagai persamaan atau sebagai kurva parametrik tidak dibahas di sini karena tuntas di: Buku 01 Bab 22",
 "Contoh penerapan": "Contoh pertama memeriksa garis tegak di masukan 3 yang memuat titik (3, −1), (3, 0), dan (3, 5) sehingga satu masukan memiliki tiga keluaran berbeda dan kegagalannya berlaku di setiap titik kurva; contoh kedua membandingkannya dengan lingkaran x² + y² = 4 untuk x pada selang [−2; 2] yang kegagalannya hanya terjadi di kedudukan mendatar yang memotong lingkaran di dua titik, misalnya di x = 1 dengan y = 1,73205081 dan y = −1,73205081",
 "Kesalahan umum": "menganggap sebuah garis tegak tetap dapat menjadi grafik fungsi karena bentuknya lurus dan sederhana; memeriksa kegagalan hanya pada satu titik lalu menyimpulkan kurva itu sah di titik lain; menyamakan kegagalan menyeluruh pada garis tegak dengan kegagalan sebagian pada sebuah lingkaran",
 "Keterkaitan": "Ciri visual yang membuat kasus ini gagal sudah dikenali pada Subbab D di bab ini, sedangkan penulisan sebuah garis sebagai kurva parametrik beserta parameter yang membebaskan masukan tetap dijelaskan di Buku 01 Bab 22",
},
},
2: {
"A": {
 "Tujuan": "Menetapkan cara menentukan skala sebuah sumbu dari dua tanda yang tertulis padanya, sehingga setiap bagian di antara dua garis kisi dapat diberi nilai dan pembacaan tidak lagi bergantung pada perkiraan",
 "Cakupan": "Pengertian skala sebagai nilai satu bagian kisi, cara menghitungnya dari dua tanda dan banyaknya bagian di antaranya, skala yang berbeda pada sumbu masukan dan sumbu keluaran, dan pemeriksaan ulang skala yang sudah diperoleh",
 "Kedalaman": "Penentuan skala dikerjakan sampai pembaca dapat menyebut nilai satu bagian pada kedua sumbu, tanpa membahas pemilihan skala yang paling baik untuk menggambar",
 "Istilah dan definisi": "Tanda sumbu adalah bilangan yang tertulis pada sebuah sumbu; bagian kisi adalah jarak antara dua garis kisi yang berdekatan; skala sebuah sumbu adalah nilai yang diwakili oleh satu bagian kisi pada sumbu itu",
 "Notasi": "skala ditulis sebagai selisih dua tanda dibagi banyaknya bagian di antaranya, skala sumbu masukan dan skala sumbu keluaran disebut terpisah, dan hasil pembacaan sebuah titik ditulis dengan menyebut skala yang dipakai",
 "Persamaan atau metode": "pertama cari dua tanda yang berdekatan pada sumbu yang akan ditentukan skalanya, lalu hitung selisih kedua tanda itu, kemudian hitung banyaknya bagian kisi di antara keduanya, selanjutnya bagilah selisih tanda dengan banyaknya bagian sehingga diperoleh skala = selisih tanda dibagi banyaknya bagian, dan uji ulang dengan mengalikan skala itu dengan banyaknya bagian dari tanda pertama ke sebuah titik lain lalu membandingkannya dengan tanda pada titik tersebut",
 "Asumsi dan batas": "Kisi pada sumbu dianggap berjarak sama sehingga satu skala berlaku untuk seluruh sumbu, dan pengertian bilangan serta kedudukannya pada garis bilangan tidak dibahas di sini karena tuntas di: Buku 01 Bab 1",
 "Contoh penerapan": "Contoh pertama menentukan skala sebuah sumbu yang bertanda 0 dan 4 dengan delapan bagian kisi di antaranya sehingga skalanya 0,5 per bagian, berlaku untuk seluruh sumbu itu; contoh kedua menentukan skala sumbu lain yang bertanda 0 dan 10 dengan lima bagian sehingga skalanya 2 per bagian dan memperlihatkan bahwa kedua sumbu pada satu gambar dapat memiliki skala yang berbeda",
 "Kesalahan umum": "menganggap kedua sumbu pada satu gambar selalu memiliki skala yang sama; menghitung banyaknya bagian kisi dari tanda nol sampai titik yang dibaca dan bukan antara dua tanda yang berdekatan; memakai skala tanpa mengujinya ulang pada tanda ketiga yang sudah tertulis",
 "Keterkaitan": "Skala yang diperoleh di sini dipakai langsung untuk memperkirakan nilai pada Subbab B di bab ini, sedangkan kedudukan sebuah bilangan pada garis bilangan beserta urutannya dijelaskan di Buku 01 Bab 1",
},
"B": {
 "Tujuan": "Melatih perkiraan sebuah nilai yang letaknya di antara dua tanda dengan interpolasi baca, dan menetapkan kapan perkiraan itu boleh dipakai serta kapan ia wajib diganti dengan hitungan",
 "Cakupan": "Cara memperkirakan nilai di antara dua tanda dengan membandingkan kedudukannya, beda perkiraan pada kurva lurus dan pada kurva lengkung, besarnya galat yang wajar dari sebuah perkiraan baca, dan tanda bahwa sebuah perkiraan tidak dapat dipercaya",
 "Kedalaman": "Interpolasi baca dikerjakan sampai pembaca dapat menyebut nilai perkiraan beserta alasan kedudukannya, tanpa menurunkan rumus interpolasi yang lebih teliti",
 "Istilah dan definisi": "Interpolasi baca adalah perkiraan nilai di antara dua tanda berdasarkan kedudukan titik pada gambar; perkiraan pada kurva lurus bernilai tepat bila kurvanya memang lurus di antara kedua tanda; galat baca adalah selisih antara nilai perkiraan dan nilai sebenarnya",
 "Notasi": "nilai perkiraan ditulis dengan menyebut skala yang dipakai dan kedudukan titik relatif terhadap dua tanda terdekat, galat baca ditulis sebagai selisih nilai perkiraan dikurangi nilai sebenarnya, dan ketelitian baca dinyatakan dengan banyaknya angka di belakang koma yang masih dapat dipertanggungjawabkan",
 "Persamaan atau metode": "pertama tentukan skala sumbunya lebih dulu, lalu cari dua tanda terdekat yang mengapit titik yang akan dibaca, kemudian perkirakan kedudukan titik itu sebagai pecahan dari jarak antara kedua tanda, selanjutnya hitung nilai perkiraannya sebagai tanda bawah ditambah pecahan itu dikalikan skala, dan uji ulang dengan membandingkan hasilnya terhadap nilai hitungan bila aturannya diketahui sehingga galatnya = nilai perkiraan dikurangi nilai sebenarnya",
 "Asumsi dan batas": "Perkiraan ini mengandaikan kurva tidak berubah arah di antara dua tanda yang dipakai, dan hasil bagi beda hingga sebagai ukuran laju perubahan rata-rata tidak dibahas di sini karena tuntas di: Buku 01 Bab 23",
 "Contoh penerapan": "Contoh pertama memperkirakan nilai kurva y = 2x + 1 di x = 3 untuk x pada selang [2; 4] dari gambar yang menandai x = 2 dengan y = 5 dan x = 4 dengan y = 9 sehingga titik tengah memberi 7, dan hitungannya memang memberi 7 karena kurvanya lurus; contoh kedua menunjukkan bahwa cara yang sama pada sebuah kurva lengkung dapat meleset, sebab kedudukan tengah pada sebuah lengkung tidak selalu memberi nilai tengah antara kedua ujungnya",
 "Kesalahan umum": "memakai interpolasi baca pada kurva yang berubah arah di antara dua tanda tanpa menyadarinya; menyatakan nilai perkiraan dengan lebih banyak angka desimal daripada yang dapat dipertanggungjawabkan oleh skalanya; mengganti hitungan dengan perkiraan baca padahal aturannya sudah diketahui",
 "Keterkaitan": "Skala yang menjadi dasar perkiraan ini ditentukan pada Subbab A di bab ini, sedangkan hasil bagi beda hingga yang menjadi ukuran laju perubahan rata-rata antara dua titik dijelaskan di Buku 01 Bab 23",
},
"C": {
 "Tujuan": "Menegaskan bahwa sebuah angka pada grafik belum bermakna sebelum satuannya dan label sumbunya dibaca, sebab satuan yang berbeda menghasilkan tafsiran yang berbeda atas gambar yang sama",
 "Cakupan": "Letak dan arti label sumbu, akibat pergantian satuan pada tafsiran sebuah nilai, perbandingan dua gambar yang bentuknya sama namun satuannya berbeda, dan cara menyatakan sebuah nilai beserta satuannya agar maknanya tidak mendua",
 "Kedalaman": "Pemeriksaan satuan dikerjakan sampai pembaca dapat menyatakan sebuah nilai lengkap dengan satuannya, tanpa membahas konversi satuan yang rumit antar sistem pengukuran",
 "Istilah dan definisi": "Label sumbu adalah keterangan yang menyebut besaran dan satuan pada sebuah sumbu; satuan adalah ukuran yang membuat sebuah bilangan bermakna; dua gambar yang sebangun adalah dua gambar dengan bentuk kurva sama namun satuan atau skala yang berbeda",
 "Notasi": "sebuah nilai ditulis sebagai bilangan diikuti satuannya, perbandingan dua satuan dinyatakan dengan faktor pengali, dan keterangan sumbu dibaca lebih dulu sebelum nilai pada sumbu itu disebut",
 "Persamaan atau metode": "pertama baca label kedua sumbu dan catat besaran serta satuannya, lalu bandingkan satuan pada gambar yang sedang dibaca dengan satuan yang diminta oleh pertanyaannya, kemudian bila keduanya berbeda nyatakan faktor pengalinya, selanjutnya kalikan nilai yang terbaca dengan faktor itu sehingga nilai dalam satuan yang diminta = nilai terbaca × faktor pengali, dan uji ulang hasilnya dengan memastikan besarnya masuk akal terhadap keterangan pada label sumbunya",
 "Asumsi dan batas": "Label sumbu dianggap tertulis dengan benar pada gambar yang dibaca, dan penyusunan sebuah fungsi model dari besaran fisis beserta pemilihan satuannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 24",
 "Contoh penerapan": "Contoh pertama membaca sebuah grafik yang sumbu keluarnya berlabel kilometer sehingga nilai 5 dibaca sebagai 5 km dan sama dengan 5000 m dengan faktor pengali 1000 yang berlaku untuk setiap nilai pada sumbu itu; contoh kedua menunjukkan dua gambar dengan bentuk kurva yang sama namun sumbu keluarannya berlabel kilometer pada yang pertama dan meter pada yang kedua, sehingga angka 5 pada gambar kedua berarti 5 m dan seribu kali lebih kecil",
 "Kesalahan umum": "menyebut sebuah angka dari grafik tanpa menyebut satuannya sehingga nilainya tidak dapat dipakai; mengira dua gambar yang bentuknya sama pasti menyatakan besaran yang sama; mengalikan dengan faktor pengali yang arahnya terbalik sehingga hasilnya berbeda seribu kali",
 "Keterkaitan": "Ketelitian angka yang dibaca bersama satuannya dibatasi pada Subbab D di bab ini, sedangkan penyusunan sebuah fungsi model dari besaran geometri dan fisis beserta pemilihan satuannya digarap di Buku 01 Bab 24",
},
"D": {
 "Tujuan": "Menetapkan batas ketelitian sebuah gambar sebagai sumber angka, sehingga pembaca tahu kapan sebuah hasil baca sudah cukup dan kapan hitungan wajib menggantikan gambar",
 "Cakupan": "Sumber galat pada sebuah gambar yaitu ketebalan garis, skala kisi, dan ketajaman pembacaan; cara menaksir besar galat dari skala sumbunya; tanda bahwa pertanyaan menuntut ketelitian melebihi kemampuan gambar; dan keputusan memakai hitungan sebagai pengganti",
 "Kedalaman": "Penaksiran galat dikerjakan sampai pembaca dapat menyebut satu angka batas galat dari skala gambar, tanpa membahas analisis galat numerik secara umum",
 "Istilah dan definisi": "Batas ketelitian sebuah gambar adalah galat terbesar yang wajar dari sebuah pembacaan; ketebalan garis adalah lebar goresan yang membuat satu kedudukan mewakili sebuah selang kecil; tuntutan ketelitian adalah banyaknya angka di belakang koma yang diminta oleh sebuah pertanyaan",
 "Notasi": "batas ketelitian dinyatakan sebagai setengah skala kisi, galat baca ditulis sebagai selisih nilai terbaca dan nilai sebenarnya, dan tuntutan ketelitian dinyatakan dengan banyaknya angka desimal yang diminta",
 "Persamaan atau metode": "pertama tentukan skala kisi pada sumbu yang dibaca, lalu tetapkan batas ketelitiannya sebagai setengah skala itu, kemudian bandingkan batas ketelitian dengan tuntutan ketelitian yang diminta oleh pertanyaannya, selanjutnya bila batas ketelitian lebih besar dari tuntutan itu nyatakan gambar tidak cukup dan hitungan wajib dipakai, dan uji ulang keputusan itu dengan menghitung galat sebuah contoh baca yaitu galat = nilai terbaca dikurangi nilai sebenarnya",
 "Asumsi dan batas": "Gambar yang dibaca dianggap digambar dengan kisi yang berjarak sama, dan gagasan pendekatan terukur yang mendasari penilaian ketelitian tidak dibahas di sini karena tuntas di: Buku 03 Bab 1",
 "Contoh penerapan": "Contoh pertama membaca sebuah gambar berskala satu bagian kisi mewakili 0,2 satuan sehingga batas ketelitiannya 0,1 dan sebuah bacaan 2,3 dapat berarti nilai sebenarnya 2,31 dengan galat 0,01 yang masih di dalam batas; contoh kedua menunjukkan pertanyaan yang menuntut empat angka di belakang koma sehingga batas ketelitian 0,1 jelas tidak cukup dan hitungan wajib menggantikan pembacaan gambar untuk setiap masukan pada domain yang diminta",
 "Kesalahan umum": "menyebut hasil baca gambar dengan banyak angka desimal seolah-olah ketelitiannya setinggi hitungan; memakai sebuah gambar untuk memutuskan kesamaan dua nilai yang selisihnya lebih kecil dari batas ketelitiannya; mengabaikan ketebalan garis sehingga satu kedudukan dibaca sebagai satu nilai tunggal",
 "Keterkaitan": "Perkiraan nilai yang batas ketelitiannya dinilai di sini dikerjakan pada Subbab B di bab ini, sedangkan gagasan pendekatan terukur beserta tabel nilai dua arah yang menggantikannya dijelaskan di Buku 03 Bab 1",
},
"E": {
 "Tujuan": "Menguji seluruh keterampilan kalibrasi pada sebuah sumbu yang tiap bagiannya mewakili selisih nilai yang berbeda, sehingga pembaca menyadari bahwa kisi yang tampak seragam dapat menyembunyikan skala yang tidak seragam",
 "Cakupan": "Ciri sumbu yang skalanya tidak seragam, cara mengenalinya dari tanda-tanda yang tertulis, akibatnya pada setiap pembacaan nilai, dan tindakan yang wajib diambil sebelum memakai gambar semacam itu",
 "Kedalaman": "Kasus ini diperiksa pada tiga tanda sehingga pembaca dapat menunjukkan bahwa selisih antar-tanda tidak sama, tanpa membahas pembangunan skala logaritmik sebagai sebuah sistem",
 "Istilah dan definisi": "Skala tidak seragam berarti satu bagian kisi mewakili selisih nilai yang berbeda dari bagian kisi yang lain; sumbu patah adalah sumbu yang sebagian rentangnya dipadatkan atau direntangkan; tanda pembanding adalah dua tanda tertulis yang selisihnya dapat dihitung dan dibandingkan dengan jaraknya",
 "Notasi": "selisih antar-tanda ditulis sebagai pengurangan dua tanda yang berdekatan, ketidakseragaman dinyatakan dengan menunjukkan dua selisih yang tidak sama pada jarak kisi yang sama, dan sumbu patah ditandai dengan menyebut bagian mana yang skalanya berbeda",
 "Persamaan atau metode": "pertama baca seluruh tanda yang tertulis pada sumbu itu, lalu hitung selisih tiap pasangan tanda yang berdekatan, kemudian bandingkan selisih-selisih itu untuk memeriksa apakah selisih pertama = selisih kedua padahal jarak kisinya sama, selanjutnya bila ada dua selisih yang berbeda nyatakan skalanya tidak seragam dan tunjukkan bagian mana yang berubah, dan uji ulang dengan memilih sebuah titik di bagian yang berubah lalu hitung nilainya memakai skala bagian itu dan bukan skala bagian yang lain",
 "Asumsi dan batas": "Sumbu yang diperiksa dianggap memuat cukup tanda tertulis untuk membandingkan selisihnya, dan sifat fungsi logaritma yang menjadi dasar sebuah skala tidak seragam tidak dibahas di sini karena tuntas di: Buku 01 Bab 17",
 "Contoh penerapan": "Contoh pertama memeriksa sebuah sumbu yang bagian pertamanya mewakili selisih 1 dan bagian keduanya mewakili selisih 10 sehingga sebuah titik yang tampak berada di tengah sebenarnya bernilai 10 dan bukan 5,5 dan ketidakseragaman itu berlaku untuk seluruh bagian sumbu; contoh kedua memeriksa sumbu bertanda 1, 10, dan 100 dengan jarak kisi yang sama sehingga selisihnya 9 lalu 90 dan ketidakseragamannya terbukti dari dua selisih yang berbeda pada jarak yang sama",
 "Kesalahan umum": "menganggap kisi yang jaraknya sama pasti mewakili selisih nilai yang sama; membaca sebuah titik dengan skala bagian lain pada sumbu yang patah; memakai gambar bersumbu tidak seragam untuk membandingkan dua nilai yang berdekatan",
 "Keterkaitan": "Penentuan skala yang menjadi dasar pemeriksaan ini dikerjakan pada Subbab A di bab ini, sedangkan sifat fungsi logaritma yang menghasilkan selisih yang tampak seragam pada sumbu semacam itu dijelaskan di Buku 01 Bab 17",
},
},
3: {
"A": {
 "Tujuan": "Menetapkan bahwa domain sebuah fungsi dapat dibaca sebagai bayangan kurvanya pada sumbu masukan, sehingga pembaca dapat menyatakannya dalam notasi selang tanpa menyelesaikan pertidaksamaan apa pun",
 "Cakupan": "Bayangan sebuah kurva pada sumbu masukan, cara menyatakan bayangan itu sebagai selang atau gabungan selang, kedudukan ujung yang diikutkan dan yang tidak, dan pemeriksaan ulang domain hasil bacaan terhadap aturan fungsinya",
 "Kedalaman": "Pembacaan domain dikerjakan sampai pembaca dapat menuliskannya dalam notasi selang, tanpa menurunkan domain alami dari sebuah aturan aljabar",
 "Istilah dan definisi": "Bayangan pada sumbu masukan adalah himpunan nilai masukan yang benar-benar dipakai oleh titik-titik kurva; domain hasil bacaan adalah bayangan itu yang dinyatakan sebagai selang; ujung yang diikutkan adalah ujung selang yang titiknya ada pada kurva",
 "Notasi": "domain ditulis dalam notasi selang dengan kurung siku untuk ujung yang diikutkan dan kurung lengkung untuk ujung yang tidak, gabungan dua selang ditulis dengan kata atau, dan bayangan pada sumbu masukan ditandai dengan menyebut titik paling kiri dan paling kanan pada kurva",
 "Persamaan atau metode": "pertama cari titik paling kiri dan titik paling kanan pada kurva yang digambar, lalu baca masukan pada kedua titik itu sebagai kedua ujung domainnya, kemudian periksa apakah kedua ujung itu termasuk kurva sehingga domainnya memenuhi a ≤ x ≤ b untuk setiap titik pada kurva, selanjutnya tuliskan domainnya sebagai selang dengan jenis kurung yang sesuai yaitu [a; b] bila kedua ujungnya termasuk atau (a; b) bila keduanya tidak termasuk, dan uji ulang dengan memilih satu nilai di dalam selang lalu memastikan kurvanya memiliki titik pada nilai itu",
 "Asumsi dan batas": "Kurva yang dibaca dianggap sudah menggambarkan seluruh domain fungsinya dan tidak terpotong oleh tepi gambar, dan penentuan domain alami dari sebuah aturan aljabar beserta syarat penyebut dan akarnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 11",
 "Contoh penerapan": "Contoh pertama membaca sebuah kurva yang titik paling kirinya berada di x = −2 dan paling kanannya di x = 4 dengan kedua ujungnya termasuk sehingga domainnya [−2; 4] dan panjang rentangnya 6; contoh kedua membaca kurva f(x) = 1/x untuk x pada selang [1; 4] yang titik paling kirinya di x = 1 dengan nilai 1 dan paling kanannya di x = 4 dengan nilai 0,25 sehingga domain bacaannya [1; 4] dan bukan seluruh bilangan positif",
 "Kesalahan umum": "menyatakan domain dari tepi gambar dan bukan dari ujung kurva sehingga domainnya terlalu lebar; menuliskan ujung yang tidak termasuk dengan kurung siku karena tidak memeriksa tandanya; menerima sebuah domain hasil bacaan tanpa mengujinya pada satu nilai di dalam selang itu",
 "Keterkaitan": "Ujung selang yang jenisnya ditentukan di sini dibedakan lebih rinci pada Subbab C di bab ini, sedangkan penentuan domain alami dari sebuah aturan aljabar beserta syarat penyebut dan akarnya dijelaskan di Buku 01 Bab 11",
},
"B": {
 "Tujuan": "Menetapkan bahwa range sebuah fungsi dapat dibaca sebagai bayangan kurvanya pada sumbu keluaran, sehingga pembaca dapat menyebut nilai keluaran yang benar-benar tercapai dan yang tidak",
 "Cakupan": "Bayangan sebuah kurva pada sumbu keluaran, cara menemukannya dari titik tertinggi dan terendah, beda range dari domain pada kurva yang sama, dan pemeriksaan ulang range hasil bacaan terhadap aturan fungsinya",
 "Kedalaman": "Pembacaan range dikerjakan sampai pembaca dapat menuliskannya dalam notasi selang, tanpa menurunkan range secara aljabar dari sebuah aturan",
 "Istilah dan definisi": "Bayangan pada sumbu keluaran adalah himpunan nilai keluaran yang benar-benar dicapai oleh titik-titik kurva; titik tertinggi dan terendah adalah titik yang menentukan kedua ujung range pada sebuah kurva yang tidak memotong dirinya sendiri; range hasil bacaan adalah bayangan itu yang dinyatakan sebagai selang",
 "Notasi": "range ditulis dalam notasi selang dengan jenis kurung yang sama aturannya seperti pada domain, titik tertinggi dan terendah ditulis sebagai pasangan (x, y), dan bayangan pada sumbu keluaran ditandai dengan menyebut nilai keluaran terkecil dan terbesar",
 "Persamaan atau metode": "pertama cari titik terendah dan titik tertinggi pada kurva yang digambar, lalu baca keluaran pada kedua titik itu sebagai kedua ujung range-nya, kemudian periksa apakah kedua ujung itu benar-benar dicapai oleh sebuah titik pada kurva sehingga range-nya memenuhi keluaran terkecil ≤ f(x) ≤ keluaran terbesar, selanjutnya tuliskan range-nya sebagai selang dengan jenis kurung yang sesuai, dan uji ulang dengan memilih satu nilai di dalam selang lalu memastikan ada titik pada kurva yang keluarannya sebesar nilai itu",
 "Asumsi dan batas": "Kurva yang dibaca dianggap digambar sampai titik tertinggi dan terendahnya terlihat, dan penelaahan ujung kurva secara aljabar yang dapat memperlihatkan nilai yang tidak tampak pada gambar tidak dibahas di sini karena tuntas di: Buku 01 Bab 20",
 "Contoh penerapan": "Contoh pertama membaca kurva f(x) = x² − 1 untuk x pada selang [−2; 2] yang titik terendahnya (0, −1) dan titik tertingginya (−2, 3) serta (2, 3) sehingga range-nya [−1; 3]; contoh kedua memperlihatkan bahwa domain dan range tidak harus sama dengan membaca kurva yang sama yang domainnya [−2; 2] sedangkan range-nya [−1; 3] walaupun kedua selang itu berasal dari satu gambar",
 "Kesalahan umum": "membaca range dari titik paling kiri dan paling kanan sehingga yang diperoleh justru domainnya; menyatakan sebuah nilai sebagai anggota range padahal tidak ada titik kurva yang mencapainya; menganggap range selalu berupa satu selang padahal sebuah kurva dapat mencapainya dalam dua selang terpisah",
 "Keterkaitan": "Domain yang dibaca berdampingan dengan range ini ditentukan pada Subbab A di bab ini, sedangkan penelaahan ujung kurva yang dapat memperlihatkan nilai tidak tampak pada gambar digarap di Buku 01 Bab 20",
},
"C": {
 "Tujuan": "Membedakan ujung selang yang diikutkan dari ujung yang tidak diikutkan pada sebuah hasil bacaan, sebab beda satu titik ujung mengubah domain dan range yang dinyatakan",
 "Cakupan": "Tanda sebuah titik ujung termasuk kurva atau tidak, akibat perbedaan itu pada notasi selang, contoh dua selang yang hampir sama namun berbeda keanggotaannya, dan cara memeriksa ulang jenis kurung yang dipilih",
 "Kedalaman": "Pembedaan dikerjakan sampai pembaca dapat memilih jenis kurung yang benar untuk kedua ujung sebuah selang, tanpa membahas notasi himpunan yang lebih umum",
 "Istilah dan definisi": "Ujung yang diikutkan adalah ujung selang yang titiknya benar-benar ada pada kurva; ujung yang tidak diikutkan adalah ujung yang didekati oleh kurva namun tidak dicapai; notasi selang adalah cara menuliskan sebuah rentang dengan menyebut kedua ujungnya dan jenis keanggotaannya",
 "Notasi": "ujung yang diikutkan ditulis dengan kurung siku seperti [a; b], ujung yang tidak diikutkan ditulis dengan kurung lengkung seperti (a; b), dan selang campuran ditulis seperti (a; b] atau [a; b) sesuai ujung mana yang termasuk",
 "Persamaan atau metode": "pertama tentukan kedua ujung selang yang akan dinyatakan, lalu periksa satu per satu apakah titik pada ujung itu benar-benar ada pada kurva, kemudian pilih kurung siku untuk ujung yang titiknya ada sehingga x = a termasuk dan kurung lengkung untuk ujung yang titiknya tidak ada sehingga x = b tidak termasuk, selanjutnya tuliskan selangnya sebagai [a; b], (a; b), [a; b), atau (a; b] sesuai hasil pemeriksaan, dan uji ulang dengan memasukkan nilai ujung itu ke aturan fungsinya bila aturannya diketahui",
 "Asumsi dan batas": "Tanda keanggotaan ujung dianggap terlihat pada gambar yang dibaca, dan notasi interval beserta operasi pada interval secara aljabar tidak dibahas di sini karena tuntas di: Buku 01 Bab 2",
 "Contoh penerapan": "Contoh pertama membandingkan kurva f(x) = x² − 1 untuk x pada selang [0; 4] yang mencapai nilai −1 di x = 0 sehingga range-nya [−1; 15] dengan kurva yang sama untuk x pada selang (0; 4] yang tidak memuat x = 0 sehingga range-nya (−1; 15]; contoh kedua menunjukkan bahwa beda satu titik ujung itu mengubah jenis kurung pada kedua selang walaupun bentuk kurvanya tidak berubah sama sekali",
 "Kesalahan umum": "memakai kurung siku untuk setiap ujung karena lebih mudah ditulis tanpa memeriksa keanggotaannya; menganggap sebuah selang buka dan sebuah selang tutup menyatakan hal yang sama karena panjang keduanya sama; memeriksa keanggotaan ujung pada satu selang saja lalu menyalin hasilnya ke selang yang lain",
 "Keterkaitan": "Domain dan range yang ujungnya dibedakan di sini dibaca pada Subbab A dan Subbab B di bab ini, sedangkan notasi interval beserta operasi pada interval secara aljabar dijelaskan di Buku 01 Bab 2",
},
"D": {
 "Tujuan": "Menjelaskan mengapa sebagian nilai tidak tercapai oleh sebuah fungsi dengan menunjuk alasan geometrinya, sehingga pembaca tidak menyangka setiap nilai di dalam sebuah rentang pasti dicapai",
 "Cakupan": "Nilai yang tidak tercapai pada sebuah kurva beserta letaknya, alasan geometris berupa celah atau loncatan pada kurva, cara menyatakan nilai yang tidak tercapai itu di dalam notasi range, dan pemeriksaan ulang dengan mencoba mencapai nilai tersebut",
 "Kedalaman": "Penjelasan dikerjakan sampai pembaca dapat menyebut nilai yang tidak tercapai beserta alasan geometrinya, tanpa membahas klasifikasi keterputusan secara formal",
 "Istilah dan definisi": "Nilai yang tidak tercapai adalah sebuah bilangan yang tidak menjadi keluaran dari masukan mana pun di dalam domain; celah pada kurva adalah bagian sumbu keluaran yang tidak dipotong oleh kurva; alasan geometris adalah keterangan yang menunjuk bagian kurva yang menyebabkan celah itu",
 "Notasi": "nilai yang tidak tercapai dinyatakan dengan mengeluarkannya dari range, celah pada sumbu keluaran ditandai dengan menyebut kedua ujung celahnya, dan pemeriksaan dilakukan dengan mencoba menyelesaikan f(x) = nilai itu untuk x di dalam domain",
 "Persamaan atau metode": "pertama baca range dari kurva lalu sebut selang nilai keluaran yang tampak, kemudian telusuri sumbu keluaran untuk mencari bagian yang tidak dipotong oleh kurva, selanjutnya bila ada celah nyatakan kedua ujungnya dan keluarkan nilai-nilai di dalamnya dari range, lalu uji ulang dengan mencoba mencari masukan x sehingga f(x) sama dengan sebuah nilai di dalam celah itu, dan simpulkan nilai tersebut tidak tercapai bila pencarian itu tidak menghasilkan x di dalam domain",
 "Asumsi dan batas": "Kurva yang dibaca dianggap digambar lengkap pada rentang yang ditinjau, dan domain sebuah pecahan aljabar beserta syarat penyebutnya tidak nol tidak dibahas di sini karena tuntas di: Buku 01 Bab 7",
 "Contoh penerapan": "Contoh pertama membaca kurva f(x) = 1/x untuk x pada selang [1; 4] yang keluarannya 1 di x = 1, 0,5 di x = 2, dan 0,25 di x = 4 sehingga range-nya [0,25; 1] dan setiap nilai di luar selang itu tidak tercapai; contoh kedua menunjukkan nilai 2 yang tidak tercapai pada kurva yang sama karena persamaan 1/x = 2 memberi x = 0,5 yang berada di luar domain [1; 4] yang sedang ditinjau",
 "Kesalahan umum": "menyatakan range sebagai seluruh bilangan di antara dua ujung tanpa memeriksa apakah ada celah di antaranya; menyebut sebuah nilai tidak tercapai tanpa mencoba mencari masukan yang menghasilkannya; mengira celah pada sebuah gambar selalu berarti celah pada fungsinya padahal gambar itu mungkin terpotong tepi kertas",
 "Keterkaitan": "Range yang di dalamnya dicari celah ini dibaca pada Subbab B di bab ini, sedangkan domain sebuah pecahan aljabar beserta syarat penyebutnya tidak nol dijelaskan di Buku 01 Bab 7",
},
"E": {
 "Tujuan": "Menguji pembacaan domain dan range pada sebuah kurva yang domainnya berupa gabungan dua selang terpisah, sehingga pembaca terbiasa menyatakan dua selang sekaligus dan tidak memaksanya menjadi satu",
 "Cakupan": "Kurva dengan dua cabang yang terpisah, cara menyatakan domainnya sebagai gabungan dua selang, akibat pemisahan itu pada range-nya, dan pemeriksaan ulang tiap cabang secara terpisah",
 "Kedalaman": "Kasus ini dikerjakan sampai pembaca dapat menuliskan domain dua selang beserta range gabungannya, tanpa membahas syarat aljabar di balik bentuk akar yang menyebabkannya",
 "Istilah dan definisi": "Dua selang terpisah adalah dua rentang masukan yang tidak bersambung dan dipisahkan oleh sebuah celah; cabang kurva adalah bagian kurva yang terletak pada satu selang; gabungan dua selang dinyatakan dengan menyebut keduanya sebagai domain yang sah",
 "Notasi": "domain dua selang ditulis sebagai gabungan dengan kata atau, misalnya x ≤ −2 atau x ≥ 2, tiap cabang diperiksa terpisah, dan celah di antara kedua selang dinyatakan dengan menyebut kedua ujungnya",
 "Persamaan atau metode": "pertama periksa apakah kurvanya terdiri dari satu bagian atau lebih, lalu tentukan ujung-ujung tiap bagian secara terpisah, kemudian tuliskan domainnya sebagai gabungan selang dengan kata atau sehingga x ≤ −2 atau x ≥ 2 bila kedua bagian itu tidak bersambung, selanjutnya baca range dari seluruh cabang sekaligus karena dua cabang dapat menyumbang keluaran yang sama, dan uji ulang tiap cabang dengan memilih satu nilai di dalam selangnya lalu memastikan kurvanya memiliki titik pada nilai itu",
 "Asumsi dan batas": "Kurva pada kasus ini digambar lengkap pada kedua cabangnya, dan syarat aljabar yang membuat sebuah bentuk akar terdefinisi tidak dibahas di sini karena tuntas di: Buku 01 Bab 4",
 "Contoh penerapan": "Contoh pertama membaca kurva f(x) = √(x² − 4) yang memiliki dua cabang sehingga domainnya x ≤ −2 atau x ≥ 2 dengan nilai 0 di x = 2, nilai 0 di x = −2, dan nilai 2,23606798 di x = 3 maupun di x = −3; contoh kedua memeriksa satu titik di dalam tiap cabang untuk domain yang sama dengan menghitung f(2,5) = 1,5 pada cabang kanan dan memastikan cabang kiri memberi nilai yang sama di x = −2,5 sehingga range-nya dimulai dari 0",
 "Kesalahan umum": "memaksa dua selang yang terpisah menjadi satu selang sehingga celah di antaranya hilang dari domain; memeriksa satu cabang saja lalu menyimpulkan domainnya berlaku untuk cabang yang lain; membaca range dari satu cabang padahal cabang yang lain menyumbang keluaran yang berbeda",
 "Keterkaitan": "Pemisahan domain menjadi dua selang ini memakai jenis kurung yang dibedakan pada Subbab C di bab ini, sedangkan syarat aljabar yang membuat sebuah bentuk akar terdefinisi beserta rasionalisasi konjugatnya dijelaskan di Buku 01 Bab 4",
},
},
}

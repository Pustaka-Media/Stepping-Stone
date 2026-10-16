# -*- coding: utf-8 -*-
"""Field Brief Buku 02 Bab 11-12 - 100 field.

Judul dari INDEKS_B02_RANCANGAN_EKSEKUTOR.md Bagian 4 (blok sha256 2590c6e2...).

ANGKA dihitung python3 2026-10-17:
  Bab 11: y = 2(x - 1)^2 + 3 bertitik terendah (1, 3) dan memberi 5, 3, 5, 11 pada
    x = 0, 1, 2, 3; y = -0,5(x + 2)^2 + 4 bertitik tertinggi (-2, 4) dan memberi 2
    pada x = 0; urutan yang dapat ditukar contohnya geser tegak dengan skala tegak
    pada keluaran yang sama-sama hanya menyentuh koordinat kedua.
  Bab 12: f(x) = x + 1 dan g(x) = x^2 memberi (g sesudah f)(2) = 9 dan
    (f sesudah g)(2) = 5; pengulangan x^2 - 1 dari x = 0 memberi barisan
    0, -1, 0, -1 yang berosilasi dua nilai.

ANGGARAN R1: Bab 11 satu maju (11E ke Bab 19 buku ini, berfrasa); Bab 12 satu
maju (12D ke Bab 22 buku ini, berfrasa). K-1: tiap Keterkaitan tepat dua rujukan.
"""

BRIEF = {
11: {
"A": {
 "Tujuan": "Menetapkan urutan baku menerapkan beberapa transformasi sekaligus pada satu kurva, yaitu skala dan pencerminan lebih dulu, lalu pergeseran, sehingga dua orang yang mengerjakan rumus yang sama memperoleh gambar yang sama",
 "Cakupan": "Bentuk umum keluaran sama dengan a f(b(x kurang c)) tambah d beserta arti keempat hurufnya, urutan penerapan dari dalam kurung ke luar untuk menggambar, urutan sebaliknya untuk membaca, dan kedudukan pencerminan di dalam kelompok skala",
 "Kedalaman": "Urutan dibakukan pada gabungan tiga transformasi dengan konstanta bulat dan setengah, sedangkan pembuktian bahwa urutan lain pada umumnya berbeda diserahkan kepada subbab pembanding sesudah ini",
 "Istilah dan definisi": "Transformasi gabungan adalah penerapan beberapa pergeseran, skala, dan pencerminan pada satu kurva dasar, sedangkan urutan baku adalah kesepakatan urutan pengerjaannya yaitu skala dan pencerminan lebih dulu kemudian pergeseran",
 "Notasi": "y = 2(x − 1)² + 3 memuat skala tegak 2, pergeseran mendatar ke kanan 1, dan pergeseran tegak naik 3; titik terendah hasilnya (1, 3); nilai pada x = 0, 1, 2, 3 adalah 5, 3, 5, 11",
 "Persamaan atau metode": "pertama baca bentuknya sebagai y = 2(x − 1)² + 3 dan pisahkan hurufnya yaitu a = 2, c = 1, dan d = 3, lalu terapkan skala tegak 2 pada y = x² sehingga titik (1, 1) menjadi (1, 2), kemudian geser ke kanan 1 dan naik 3 sehingga titik terendahnya berpindah dari (0, 0) ke (1, 3), selanjutnya uji x = 3 memberi 2(4) + 3 = 11, dan simpulkan urutan baku yang dipakai",
 "Asumsi dan batas": "Fungsi dasar yang dipakai mempunyai gambar yang dikenal dan keempat konstanta berupa bilangan tetap, sedangkan pengenalan fungsi dasar yang tersamar oleh sebuah faktor sekutu tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan pada bab sketsa gabungan dari rumus ke gambar",
 "Contoh penerapan": "Contoh pertama menerapkan urutan baku pada y = 2(x − 1)² + 3 yang berlaku untuk x real dan memperoleh titik terendah (1, 3) dengan nilai 11 pada x = 3; contoh kedua menerapkan urutan baku pada y = −0,5(x + 2)² + 4 yang berlaku untuk x real dan memperoleh titik tertinggi (−2, 4) dengan nilai 2 pada x = 0",
 "Kesalahan umum": "menerapkan pergeseran lebih dulu lalu skala sehingga konstanta pergeseran ikut terkalikan tanpa disadari; membaca huruf c sebagai arah pergeseran yang searah dengan tandanya padahal pergeseran mendatar berlawanan arah; mencampurkan pencerminan ke dalam kelompok pergeseran sehingga tanda kurva hasil terbalik",
 "Keterkaitan": "Gabungan pergeseran mendatar dan pergeseran tegak pada satu kurva dikerjakan di Bab 8 buku ini, sedangkan bentuk parabola beserta titik baliknya yang menjadi fungsi dasar contoh diberikan di Buku 01 Bab 8",
},
"B": {
 "Tujuan": "Memperlihatkan bahwa dua urutan yang berbeda dapat memberi hasil yang berbeda pada transformasi yang sama, dengan menelusuri satu titik kunci yang berpindah ke dua tempat berlainan menurut urutan yang dipilih",
 "Cakupan": "Perbandingan geser lalu skala melawan skala lalu geser pada keluaran, titik kunci yang berakhir pada ketinggian berbeda, alasan konstanta pergeseran ikut terkalikan bila skala diterapkan sesudahnya, dan cara memutuskan urutan dari bentuk tertulisnya",
 "Kedalaman": "Perbandingan dikerjakan pada satu parabola dengan konstanta 2 dan 3, sedangkan pasangan urutan yang melibatkan skala mendatar hanya disimpulkan polanya tanpa digambar satu per satu",
 "Istilah dan definisi": "Dua urutan disebut setara bila keduanya memberi gambar yang sama persis untuk setiap kurva dasar, dan tidak setara bila ada satu titik saja yang berakhir pada tempat yang berbeda menurut kedua urutan itu",
 "Notasi": "urutan pertama y = x² digeser naik 3 lalu diskala 2 memberi y = 2(x² + 3) = 2x² + 6 dengan titik terendah (0, 6); urutan kedua diskala 2 lalu digeser naik 3 memberi y = 2x² + 3 dengan titik terendah (0, 3); selisih titik terendahnya 3 satuan",
 "Persamaan atau metode": "pertama kerjakan urutan geser lalu skala pada titik terendah (0, 0) sehingga titik itu menjadi (0, 3) lalu menjadi (0, 6) dan persamaannya y = 2x² + 6, lalu kerjakan urutan sebaliknya sehingga titik yang sama menjadi (0, 0) karena 2 × 0 = 0 kemudian menjadi (0, 3) dan persamaannya y = 2x² + 3, kemudian bandingkan kedua titik terendah itu yaitu (0, 6) melawan (0, 3), selanjutnya tuliskan kedua persamaan hasilnya, dan simpulkan bahwa urutan mengubah hasil",
 "Asumsi dan batas": "Kedua transformasi yang dibandingkan menyentuh koordinat yang sama, sedangkan dua transformasi yang menyentuh koordinat berbeda dan ternyata dapat ditukar tidak dibahas di sini karena tuntas di: Subbab E di bab ini",
 "Contoh penerapan": "Contoh pertama membandingkan titik terendah (0, 6) hasil urutan geser lalu skala dengan (0, 3) hasil urutan sebaliknya yang berlaku untuk x real; contoh kedua membandingkan nilai pada x = 1 yaitu 2(1 + 3) = 8 melawan 2(1) + 3 = 5 yang berlaku untuk x real dan menunjukkan selisih yang sama besar yaitu 3",
 "Kesalahan umum": "menganggap urutan pengerjaan tidak penting karena operasi hitung biasa sering dapat ditukar; menerapkan skala pada persamaan yang sudah digeser tanpa mengalikan konstanta pergeserannya; menyimpulkan dua urutan setara hanya karena titik terendahnya kebetulan sama pada satu contoh",
 "Keterkaitan": "Skala tegak sebagai perkalian keluaran yang mengalikan pula konstanta pergeseran dikerjakan di Bab 9 buku ini, sedangkan operasi aljabar pada dua fungsi yang menjadi dasar hitungan ini diberikan di Buku 01 Bab 13",
},
"C": {
 "Tujuan": "Melatih menerapkan urutan baku pada sebuah grafik dasar sampai menjadi gambar hasil yang utuh, dengan mencatat perpindahan titik kunci pada setiap langkah supaya kesalahan urutan terlihat pada langkah tempat ia terjadi",
 "Cakupan": "Lembar langkah berisi gambar antara sesudah tiap transformasi, pemindahan titik terendah dan dua titik biasa, pelukisan gambar akhir melalui titik-titik hasil, dan pemeriksaan akhir dengan satu nilai pada rumus gabungan",
 "Kedalaman": "Penerapan dikerjakan pada parabola dan kurva nilai mutlak dengan tiga transformasi, sedangkan gambar antara boleh disketsa kasar karena yang diperiksa adalah letak titik kuncinya",
 "Istilah dan definisi": "Gambar antara adalah gambar kurva sesudah satu langkah transformasi dan sebelum langkah berikutnya, dan mencatat gambar antara berarti menuliskan letak titik kunci pada tiap langkah bukan hanya pada gambar akhir",
 "Notasi": "mulai y = x² bertitik terendah (0, 0); sesudah skala 2 titik (1, 1) menjadi (1, 2); sesudah geser kanan 1 dan naik 3 titik terendah menjadi (1, 3); hasil akhir y = 2(x − 1)² + 3 memberi 5 pada x = 0",
 "Persamaan atau metode": "pertama gambar kurva dasar y = x² dengan titik terendah (0, 0) dan titik (1, 1), lalu terapkan skala tegak 2 sehingga (1, 1) menjadi (1, 2), kemudian geser seluruh gambar ke kanan 1 sehingga titik terendah menjadi (1, 0), selanjutnya naikkan 3 menjadi (1, 3) dan lukis parabola akhirnya, dan simpulkan dengan menguji y = 2(0 − 1)² + 3 = 5 pada x = 0",
 "Asumsi dan batas": "Fungsi dasar digambar dari titik yang sudah diketahui tanpa tabel baru, sedangkan memilih transformasi dari bentuk yang tampak pada sebuah gambar asing digarap tersendiri pada bab sintesis penutup dan tidak ada materi yang didelegasikan di subbab ini",
 "Contoh penerapan": "Contoh pertama menerapkan tiga langkah pada y = x² yang berlaku untuk x real sampai menjadi y = 2(x − 1)² + 3 dengan titik terendah (1, 3); contoh kedua menerapkan skala setengah, cermin, dan geser pada y = x² yang berlaku untuk x real sampai menjadi y = −0,5(x + 2)² + 4 dengan titik tertinggi (−2, 4)",
 "Kesalahan umum": "melompat langsung ke gambar akhir sehingga kesalahan urutan tidak dapat ditunjuk langkahnya; menggeser gambar antara dengan konstanta yang sudah terkalikan oleh skala langkah sebelumnya; lupa mengubah letak titik potong sumbu pada langkah pergeseran mendatar",
 "Keterkaitan": "Menggambar hasil skala tegak dan skala mendatar dari sebuah grafik dasar dikerjakan di Bab 9 dan Bab 10 buku ini, sedangkan titik balik sebuah parabola sebagai titik kunci yang dipindahkan diberikan di Buku 01 Bab 8",
},
"D": {
 "Tujuan": "Melatih menguraikan sebuah gambar menjadi urutan transformasinya, yaitu membaca fungsi dasarnya, faktor skalanya, dan kedua pergeserannya dari letak titik kunci gambar itu dibandingkan dengan titik kunci dasarnya",
 "Cakupan": "Pembandingan titik terendah gambar dengan titik terendah fungsi dasar untuk memperoleh kedua pergeseran, pembagian ketinggian satu titik untuk memperoleh skala, tanda negatif sebagai petunjuk pencerminan, dan penulisan bentuk gabungan dari hasil bacaan itu",
 "Kedalaman": "Gambar yang diuraikan berasal dari parabola dan kurva akar dengan tiga transformasi, sedangkan gambar yang fungsi dasarnya belum dikenali dikembalikan lebih dulu kepada bab pemilihan fungsi dasar",
 "Istilah dan definisi": "Menguraikan sebuah gambar berarti menentukan daftar transformasi yang mengubah fungsi dasar menjadi gambar itu, dan daftar tersebut lengkap bila menerapkan daftarnya pada fungsi dasar menghasilkan gambar yang sama",
 "Notasi": "gambar bertitik terendah (1, 3) dan melalui (0, 5) serta (3, 11); fungsi dasar y = x² bertitik terendah (0, 0); pergeserannya kanan 1 dan naik 3; skala dari titik (3, 11) adalah (11 − 3) dibagi 4 = 2",
 "Persamaan atau metode": "pertama baca titik terendah gambar yaitu (1, 3) dan bandingkan dengan (0, 0) sehingga pergeserannya kanan 1 dan naik 3, lalu ambil titik (3, 11) dan hitung ketinggiannya di atas titik terendah yaitu 11 − 3 = 8, kemudian bagi dengan nilai dasar pada masukan yang sama sesudah digeser yaitu (3 − 1)² = 4 sehingga skalanya 8 dibagi 4 = 2, selanjutnya tuliskan y = 2(x − 1)² + 3, dan simpulkan dengan menguji x = 0 memberi 5",
 "Asumsi dan batas": "Fungsi dasar gambar dapat dikenali dari bentuk keseluruhannya, sedangkan memilih fungsi dasar dari bentuk sebuah gambar yang belum dikenal digarap tersendiri pada bab pembangunan persamaan dari grafik dan tidak ada materi yang didelegasikan di subbab ini",
 "Contoh penerapan": "Contoh pertama menguraikan parabola bertitik terendah (1, 3) yang berlaku untuk x real menjadi skala 2, geser kanan 1, dan naik 3; contoh kedua menguraikan kurva bertitik tertinggi (−2, 4) yang berlaku untuk x real menjadi cermin, skala setengah, geser kiri 2, dan naik 4 lalu menuliskannya sebagai y = −0,5(x + 2)² + 4",
 "Kesalahan umum": "membaca pergeseran dari titik potong sumbu gambar dan bukan dari titik kuncinya sehingga skalanya ikut terbaca sebagai pergeseran; menentukan skala dari ketinggian mutlak sebuah titik tanpa mengurangkan ketinggian titik terendahnya; melupakan pencerminan karena gambar hasil tampak hanya lebih pipih dari fungsi dasarnya",
 "Keterkaitan": "Membaca besar pergeseran dari dua gambar yang diberikan dikerjakan di Bab 7 buku ini, sedangkan perilaku kurva polinomial di sekitar akarnya yang menjadi bahan bacaan titik kunci diberikan di Buku 01 Bab 20",
},
"E": {
 "Tujuan": "Menemukan pasangan transformasi yang ternyata dapat ditukar tanpa mengubah hasil, yaitu pasangan yang menyentuh koordinat yang berbeda, sehingga urutan baku tetap dipakai sebagai kebiasaan meskipun pada pasangan itu urutan tidak menentukan",
 "Cakupan": "Pasangan pergeseran tegak dengan pergeseran mendatar, pasangan skala tegak dengan skala mendatar, alasan keduanya tidak saling mengalikan, dan pasangan pada koordinat yang sama yang tetap tidak dapat ditukar sebagai pembanding",
 "Kedalaman": "Ketertukaran dibuktikan dengan menelusuri satu titik umum dan bukan dengan aljabar simbolik, dan pasangan yang melibatkan pencerminan dibahas hanya untuk pencerminan pada koordinat yang berbeda dari pasangannya",
 "Istilah dan definisi": "Dua transformasi disebut dapat ditukar bila menerapkannya dalam urutan mana pun memberi gambar yang sama, dan dua transformasi yang menyentuh koordinat berbeda selalu dapat ditukar karena masing-masing hanya mengubah koordinatnya sendiri",
 "Notasi": "titik (1, 1) digeser kanan 2 lalu naik 3 memberi (3, 4); dinaikkan 3 lalu digeser kanan 2 juga memberi (3, 4); skala tegak 2 dan skala mendatar 2 pada titik (2, 4) memberi (1, 8) dalam urutan mana pun; bandingannya geser naik 3 dan skala tegak 2 memberi (0, 6) melawan (0, 3)",
 "Persamaan atau metode": "pertama ambil titik umum (1, 1) pada y = x², lalu terapkan geser kanan 2 kemudian naik 3 sehingga diperoleh (3, 4), kemudian balik urutannya yaitu naik 3 menjadi (1, 4) lalu kanan 2 menjadi (3, 4), selanjutnya bandingkan hasilnya dan catat keduanya sama, dan simpulkan bahwa pasangan yang menyentuh koordinat berbeda dapat ditukar sedangkan pasangan sekoordinat tidak",
 "Asumsi dan batas": "Kedua transformasi pada pasangan hanya mengubah satu koordinat tetap masing-masing, sedangkan pasangan yang salah satu anggotanya gabungan beberapa transformasi tidak dibahas di sini karena tuntas di: Bab 19 buku ini yang didefinisikan pada bab sketsa gabungan dari rumus ke gambar",
 "Contoh penerapan": "Contoh pertama menukar urutan geser kanan 2 dan naik 3 pada y = x² yang berlaku untuk x real dan memperoleh titik (3, 4) dari titik (1, 1) pada kedua urutan; contoh kedua menukar skala tegak 2 dan skala mendatar 2 pada titik (2, 4) yang berlaku untuk aturan kuadrat dan memperoleh (1, 8) pada kedua urutan",
 "Kesalahan umum": "menyimpulkan semua pasangan transformasi dapat ditukar karena pasangan contohnya kebetulan menyentuh koordinat berbeda; menganggap pergeseran mendatar dan skala tegak pasti bertukar padahal keduanya diperiksa terhadap koordinat yang benar lebih dulu; memakai ketertukaran sebagai alasan meninggalkan urutan baku pada gabungan tiga transformasi",
 "Keterkaitan": "Sketsa gabungan dari rumus ke gambar yang didefinisikan pada Bab 19 buku ini menjadi tempat ketertukaran ini dipakai dengan sadar, sedangkan operasi aljabar pada dua fungsi yang menjadi dasar hitung pasangan sekoordinat diberikan di Buku 01 Bab 13",
},
},
12: {
"A": {
 "Tujuan": "Menetapkan komposisi sebagai penerapan dua aturan secara berurutan, yaitu keluaran aturan pertama menjadi masukan aturan kedua, beserta cara membacanya dari grafik kedua penyusunnya sebagai satu lompatan dua tahap",
 "Cakupan": "Penulisan komposisi dengan lambang lingkaran kecil, urutan pembacaan dari aturan yang dikerjakan lebih dulu, penelusuran satu masukan melewati kedua grafik, dan perbedaan komposisi dari perkalian dua fungsi pada masukan yang sama",
 "Kedalaman": "Komposisi dibahas pada dua fungsi garis dan kuadrat dengan penelusuran titik, sedangkan dekomposisi sebuah fungsi menjadi dua penyusun diserahkan kepada buku prasyarat tanpa digarap ulang",
 "Istilah dan definisi": "Komposisi dua fungsi adalah fungsi baru yang diperoleh dengan menerapkan fungsi pertama pada masukan lalu menerapkan fungsi kedua pada hasilnya, sehingga urutan penerapannya adalah bagian dari definisinya",
 "Notasi": "f(x) = x + 1 dan g(x) = x²; komposisi g sesudah f pada x = 2 adalah g(f(2)) = g(3) = 9; komposisi f sesudah g pada x = 2 adalah f(g(2)) = f(4) = 5; keduanya berbeda sebesar 4",
 "Persamaan atau metode": "pertama hitung aturan pertama pada masukan yaitu f(2) = 2 + 1 = 3, lalu jadikan hasil itu masukan aturan kedua sehingga g(3) = 3² = 9, kemudian balik urutannya yaitu g(2) = 4 lalu f(4) = 5, selanjutnya bandingkan 9 dengan 5, dan simpulkan bahwa komposisi bergantung pada urutan kedua penyusunnya",
 "Asumsi dan batas": "Keluaran aturan pertama selalu termasuk domain aturan kedua pada contoh yang dibahas, sedangkan kegagalan syarat itu sebagai penentu domain komposisi tidak dibahas di sini karena tuntas di: Subbab B di bab ini",
 "Contoh penerapan": "Contoh pertama menghitung komposisi g sesudah f pada x = 2 yang berlaku untuk x real dan memperoleh 9 melalui nilai antara 3; contoh kedua menghitung komposisi yang sama pada x = −1 yang berlaku untuk x real dan memperoleh 0 melalui nilai antara 0, sekaligus menunjukkan komposisi dapat bernilai nol tanpa masukannya nol",
 "Kesalahan umum": "membaca lambang komposisi dari kiri seperti membaca kalimat sehingga aturan yang dikerjakan lebih dulu tertukar; mengalikan kedua aturan pada masukan yang sama dan menyebut hasilnya komposisi; melupakan nilai antara sehingga kesalahan pada tahap pertama tidak dapat ditunjuk tempatnya",
 "Keterkaitan": "Operasi aljabar fungsi beserta dekomposisinya secara simbolik diberikan di Buku 01 Bab 13, sedangkan pengulangan komposisi sebuah fungsi terhadap dirinya sendiri dikerjakan di Subbab D di bab ini",
},
"B": {
 "Tujuan": "Menentukan domain sebuah komposisi dari dua syarat sekaligus, yaitu masukan termasuk domain penyusun pertama dan keluaran penyusun pertama termasuk domain penyusun kedua, dan membaca kedua syarat itu dari kedua grafiknya",
 "Cakupan": "Syarat pertama berupa domain penyusun dalam, syarat kedua berupa range penyusun dalam yang harus masuk domain penyusun luar, titik yang gugur karena keluaran antaranya tidak diterima, dan penulisan domain hasil sebagai irisan dua syarat",
 "Kedalaman": "Domain ditentukan pada pasangan yang satu penyusunnya berakar atau berpenyebut, sedangkan penyelesaian pertidaksamaan yang timbul dari syarat kedua dikerjakan dengan membaca grafik dan bukan dengan aljabar lengkap",
 "Istilah dan definisi": "Domain komposisi adalah himpunan masukan yang lolos kedua syarat berurutan yaitu diterima penyusun pertama dan hasil antaranya diterima penyusun kedua, sehingga domain itu tidak pernah lebih besar dari domain penyusun pertama",
 "Notasi": "f(x) = akar(x) berdomain x ≥ 0 dan g(x) = 1 dibagi x berdomain x ≠ 0; komposisi g sesudah f berdomain x > 0 karena f(0) = 0 tidak diterima g; nilai pada x = 4 adalah g(2) = 0,5 sedangkan x = 0 gugur",
 "Persamaan atau metode": "pertama tuliskan syarat penyusun dalam yaitu x ≥ 0 untuk f(x) = akar(x), lalu hitung keluaran antaranya pada calon masukan yaitu f(0) = 0 dan f(4) = 2, kemudian periksa penerimaan penyusun luar yaitu g menolak 0 dan menerima 2 sehingga g(2) = 0,5, selanjutnya gabungkan kedua syarat menjadi x > 0, dan simpulkan bahwa domain komposisi adalah irisan dua syarat berurutan itu",
 "Asumsi dan batas": "Range penyusun dalam terbaca dari grafiknya tanpa dibuktikan, sedangkan domain alami sebuah aturan aljabar dari syarat akar dan penyebut tidak dibahas di sini karena tuntas di: Buku 01 Bab 11",
 "Contoh penerapan": "Contoh pertama menentukan domain komposisi g sesudah f untuk f(x) = akar(x) dan g(x) = 1 dibagi x yang berlaku untuk x > 0 dan memeriksa nilai 0,5 pada x = 4; contoh kedua menentukan domain komposisi yang penyusun dalamnya y = x − 3 dan penyusun luarnya akar yang berlaku untuk x ≥ 3 sehingga masukan 2 gugur karena nilai antaranya negatif",
 "Kesalahan umum": "hanya memeriksa domain penyusun pertama dan menganggap seluruh keluarannya otomatis diterima penyusun kedua; menuliskan domain komposisi sebagai gabungan dua domain padahal syaratnya harus berlaku bersamaan; memasukkan masukan yang nilai antaranya nol ke dalam komposisi yang penyusun luarnya berpenyebut",
 "Keterkaitan": "Domain hasil operasi sebagai irisan kedua domain penyusunnya yang didefinisikan pada Bab 16 buku ini untuk operasi titik demi titik, sedangkan pengertian domain dan range sebuah pemetaan diberikan di Buku 01 Bab 11",
},
"C": {
 "Tujuan": "Melatih membaca grafik sebuah komposisi dari grafik kedua penyusunnya tanpa menurunkan rumusnya, yaitu dengan menelusuri masukan ke ketinggian kurva pertama lalu menjadikan ketinggian itu masukan pada kurva kedua",
 "Cakupan": "Penelusuran dua tahap pada sepasang gambar, pemindahan nilai antara dari sumbu keluaran gambar pertama ke sumbu masukan gambar kedua, pembacaan beberapa titik komposisi, dan penandaan masukan yang gugur di tengah jalan",
 "Kedalaman": "Pembacaan dilakukan pada tiga sampai empat masukan pilihan dengan kurva penyusun berupa garis dan parabola, sedangkan sketsa lengkap kurva komposisi dibangun hanya dari titik-titik yang sudah ditelusuri itu",
 "Istilah dan definisi": "Nilai antara adalah keluaran penyusun pertama yang menjadi masukan penyusun kedua, dan menelusuri komposisi pada sebuah gambar berarti mengikuti masukan melewati nilai antara itu sampai ketinggian akhirnya terbaca",
 "Notasi": "grafik f melalui (2, 3) untuk f(x) = x + 1; grafik g melalui (3, 9) untuk g(x) = x²; titik komposisi yang terbaca adalah (2, 9); pada masukan −1 nilai antaranya 0 dan hasil akhirnya 0",
 "Persamaan atau metode": "pertama baca ketinggian kurva pertama pada masukan yang dipilih yaitu f(2) = 3 dari grafik f, lalu pindahkan angka 3 itu ke sumbu masukan grafik kedua, kemudian baca ketinggian kurva kedua di sana yaitu g(3) = 9, selanjutnya catat pasangan hasilnya (2, 9) dan ulangi pada masukan −1 yang memberi ( −1, 0), dan simpulkan bahwa titik komposisi diperoleh tanpa rumus gabungan",
 "Asumsi dan batas": "Kedua grafik penyusun digambar pada skala yang terbaca dan nilai antaranya jatuh di dalam gambar kedua, sedangkan operasi grafik titik demi titik untuk jumlah dan hasil kali digarap tersendiri pada bab operasi grafik dan tidak ada materi yang didelegasikan di subbab ini",
 "Contoh penerapan": "Contoh pertama menelusuri masukan 2 melewati f(x) = x + 1 lalu g(x) = x² yang berlaku untuk x real dan memperoleh titik komposisi (2, 9); contoh kedua menelusuri masukan 0 dan 1 yang berlaku untuk x real dan memperoleh titik (0, 1) serta (1, 4) sehingga tiga titik komposisi dapat disketsa",
 "Kesalahan umum": "membaca ketinggian kedua kurva pada masukan yang sama lalu menjumlahkannya dan menyebutnya komposisi; memindahkan nilai antara ke sumbu keluaran gambar kedua sehingga titik yang terbaca tidak bermakna; tetap menggambar titik komposisi untuk masukan yang nilai antaranya berada di luar domain gambar kedua",
 "Keterkaitan": "Menjumlahkan dan mengalikan grafik secara titik demi titik yang didefinisikan pada Bab 16 buku ini sebagai operasi gambar yang berbeda dari komposisi, sedangkan pengertian domain dan range sebuah pemetaan yang menjadi dasar pembacaan ini diberikan di Buku 01 Bab 11",
},
"D": {
 "Tujuan": "Mengikuti pengulangan komposisi sebuah fungsi terhadap dirinya sendiri sebagai sebuah perjalanan nilai yang berpindah dari satu penerapan ke penerapan berikutnya, dan membaca perjalanan itu sebagai pola yang menetap, menjauh, atau berosilasi",
 "Cakupan": "Penulisan pengulangan kedua dan ketiga dengan menerapkan aturan yang sama berantai, penelusuran nilai dari titik awal pilihan, pola nilai yang kembali ke nilai sebelumnya, dan pembacaan perjalanan itu dari grafik dengan bantuan garis keluaran sama dengan masukan",
 "Kedalaman": "Pengulangan ditelusuri empat sampai lima langkah dari titik awal bulat, sedangkan pembuktian kekonvergenan sebuah perjalanan berulang diserahkan seluruhnya kepada buku barisan",
 "Istilah dan definisi": "Pengulangan komposisi adalah penerapan satu fungsi pada keluarannya sendiri secara berantai, dan perjalanan nilai adalah daftar keluaran yang dihasilkan mulai dari satu titik awal yang dipilih",
 "Notasi": "aturan x² − 1 dari titik awal 0 memberi 0, lalu −1, lalu 0, lalu −1 yang berosilasi dua nilai; aturan x + 2 dari titik awal 1 memberi 1, 3, 5, 7 yang menjauh; aturan setengah x dari titik awal 8 memberi 8, 4, 2, 1 yang mendekati 0",
 "Persamaan atau metode": "pertama terapkan aturan pada titik awal yaitu 0² − 1 = −1, lalu terapkan aturan yang sama pada hasil itu yaitu (−1)² − 1 = 0, kemudian lanjutkan dua langkah lagi sehingga diperoleh 0 dan −1 bergantian, selanjutnya catat polanya sebagai osilasi dua nilai, dan simpulkan bahwa pengulangan dapat berputar tanpa pernah menetap pada satu nilai",
 "Asumsi dan batas": "Titik awal yang dipilih termasuk domain aturan dan seluruh nilai antaranya tetap termasuk domain itu, sedangkan kriteria kemonotonan dan kekonvergenan sebuah barisan berulang tidak dibahas di sini karena tuntas di: Buku 03 Bab 15 pada bentuk berulang dan nilainya",
 "Contoh penerapan": "Contoh pertama menelusuri aturan x² − 1 dari titik awal 0 yang berlaku untuk x real dan memperoleh perjalanan 0, −1, 0, −1; contoh kedua menelusuri aturan setengah x ditambah 1 dari titik awal 0 yang berlaku untuk x real dan memperoleh 0, 1, 1,5, 1,75 yang mendekati 2 tanpa pernah mencapainya dalam empat langkah",
 "Kesalahan umum": "menganggap pengulangan kedua berarti aturan dikalikan dua atau dipangkatkan sebagai bilangan biasa; menghentikan penelusuran sesudah satu langkah lalu menyimpulkan pola seluruh perjalanannya; menyatakan perjalanan yang dua langkah pertamanya naik pasti menjauh selamanya tanpa memeriksa langkah berikutnya",
 "Keterkaitan": "Sintesis memilih transformasi dan menilai sebuah sketsa yang didefinisikan pada Bab 22 buku ini menjadi tempat perjalanan berulang dinilai sebagai satu gambar utuh, sedangkan bentuk berulang dan cara menemukan nilainya dari grafik digarap di Buku 03 Bab 15",
},
"E": {
 "Tujuan": "Menguji komposisi yang tidak dapat dibalik karena salah satu penyusunnya tidak satu-satu, yaitu keadaan ketika dua masukan berbeda memberi keluaran yang sama sehingga arah baliknya tidak menentukan satu masukan asal",
 "Cakupan": "Syarat satu-satu sebagai syarat adanya aturan balik yang berupa fungsi, contoh parabola yang melipat dua masukan menjadi satu keluaran, akibatnya pada komposisi yang memuat penyusun itu, dan pembatasan domain sebagai jalan keluar yang menunda pembahasan invers",
 "Kedalaman": "Ketidakmampuan membalik ditunjukkan dengan dua masukan dan bukan dengan teori fungsi invers, sedangkan syarat keabsahan pemisahan cabang sebuah akar dinyatakan sebagai milik buku prasyarat",
 "Istilah dan definisi": "Fungsi satu-satu adalah fungsi yang tidak pernah memberi keluaran yang sama untuk dua masukan yang berbeda, dan komposisi yang memuat penyusun tidak satu-satu tidak mempunyai aturan balik yang berupa fungsi pada domain penuhnya",
 "Notasi": "g(x) = x² memberi g(−2) = 4 dan g(2) = 4 dari dua masukan berbeda; komposisi g sesudah f dengan f(x) = x + 1 memberi nilai 9 pada masukan 2 dan juga pada masukan −4 karena f(−4) = −3 lalu (−3)² = 9",
 "Persamaan atau metode": "pertama cari dua masukan yang dilipat penyusun tidak satu-satu yaitu −2 dan 2 yang sama-sama memberi 4 pada x², lalu susun komposisinya dan hitung pada masukan 2 sehingga f(2) = 3 dan g(3) = 9, kemudian cari masukan kedua yang memberi hasil sama yaitu −4 dengan f(−4) = −3 dan g(−3) = 9, selanjutnya nyatakan bahwa arah baliknya mempunyai dua calon masukan, dan simpulkan bahwa komposisi itu tidak dapat dibalik pada domain penuh",
 "Asumsi dan batas": "Penyusun yang dibahas tidak satu-satu pada seluruh bilangan real, sedangkan pembatasan domain agar sebuah parabola dapat dibalik beserta cabang akarnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 12 pada syarat keabsahan pemisahan cabang",
 "Contoh penerapan": "Contoh pertama menunjukkan komposisi g sesudah f dengan f(x) = x + 1 dan g(x) = x² yang berlaku untuk x real memberi 9 pada masukan 2 dan pada masukan −4; contoh kedua menunjukkan aturan |x| sesudah dikuadratkan yang berlaku untuk x real memberi 4 pada masukan −2 dan 2 sehingga arah baliknya tidak tunggal",
 "Kesalahan umum": "menganggap setiap komposisi dapat dibalik dengan menukar urutan dan membalik tiap penyusun tanpa memeriksa sifat satu-satunya; menyatakan parabola dapat dibalik pada seluruh bilangan real karena rumusnya dapat ditulis terbalik secara simbolik; mengira dua masukan yang memberi keluaran sama adalah kesalahan hitung dan bukan sifat penyusunnya",
 "Keterkaitan": "Komposisi sebagai penerapan dua aturan secara berurutan dikerjakan di Subbab A di bab ini, sedangkan relasi yang gagal menjadi fungsi beserta uji garis tegaknya diberikan di Buku 01 Bab 12",
},
},
}

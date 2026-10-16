# SAMPEL ACAK 10 PERSEN FIELD BUKU 02 - RONDE 12

Dibangun oleh `buat_sampel_acak.py` (amar A-11 laporan audit enam lensa ronde 12).
Sampel ini untuk spot-check Q8 Auditor; isi field disalin apa adanya dari spec
produksi supaya yang diuji adalah teks yang sesungguhnya terpakai.

- Sumber populasi : `calc_b2.json`
- Populasi        : 1100 field Brief TERISI pada 22 bab
- Benih           : 20261018 (ditetapkan dari tanggal, bukan dari jam)
- Jumlah terpilih : 110 field = round(1100 x 10/100)
- Cara mengulang  : `python3 buat_sampel_acak.py 2 20261018`
- Catatan         : bab terisi 22, bab kosong 0, subbab terisi 110, subbab kosong 0

Sebaran sampel per bab: Bab 1 = 3, Bab 2 = 8, Bab 3 = 5, Bab 4 = 9, Bab 5 = 8, Bab 6 = 5, Bab 7 = 3, Bab 8 = 5, Bab 9 = 7, Bab 10 = 9, Bab 11 = 2, Bab 12 = 2, Bab 13 = 2, Bab 14 = 4, Bab 15 = 2, Bab 16 = 5, Bab 17 = 5, Bab 18 = 2, Bab 19 = 5, Bab 20 = 3, Bab 21 = 10, Bab 22 = 6

## B2/1A [Tujuan] - 187 karakter

Menetapkan bahwa sebuah titik pada bidang adalah catatan satu pasangan masukan dan keluaran, sehingga sebuah grafik tidak lain adalah kumpulan seluruh pasangan itu yang digambar bersamaan

## B2/1B [Asumsi dan batas] - 230 karakter

Aturan yang digambar berlaku untuk setiap masukan pada selang yang dipilih sehingga penyambungan titik dapat dipertanggungjawabkan, dan cara membaca kedudukan titik pada bidang tidak dibahas di sini karena tuntas di: Buku 01 Bab 8

## B2/1E [Notasi] - 241 karakter

garis tegak di masukan 3 ditulis sebagai himpunan titik (3, y) untuk setiap y yang diizinkan, tiga titik contohnya ditulis (3, −1), (3, 0), dan (3, 5), dan kegagalan menyeluruh dinyatakan dengan menyebut bahwa seluruh titik berbagi masukan 3

## B2/2B [Cakupan] - 245 karakter

Cara memperkirakan nilai di antara dua tanda dengan membandingkan kedudukannya, beda perkiraan pada kurva lurus dan pada kurva lengkung, besarnya galat yang wajar dari sebuah perkiraan baca, dan tanda bahwa sebuah perkiraan tidak dapat dipercaya

## B2/2B [Notasi] - 304 karakter

nilai perkiraan ditulis dengan menyebut skala yang dipakai dan kedudukan titik relatif terhadap dua tanda terdekat, galat baca ditulis sebagai selisih nilai perkiraan dikurangi nilai sebenarnya, dan ketelitian baca dinyatakan dengan banyaknya angka di belakang koma yang masih dapat dipertanggungjawabkan

## B2/2B [Persamaan atau metode] - 449 karakter

pertama tentukan skala sumbunya lebih dulu, lalu cari dua tanda terdekat yang mengapit titik yang akan dibaca, kemudian perkirakan kedudukan titik itu sebagai pecahan dari jarak antara kedua tanda, selanjutnya hitung nilai perkiraannya sebagai tanda bawah ditambah pecahan itu dikalikan skala, dan uji ulang dengan membandingkan hasilnya terhadap nilai hitungan bila aturannya diketahui sehingga galatnya = nilai perkiraan dikurangi nilai sebenarnya

## B2/2C [Contoh penerapan] - 440 karakter

Contoh pertama membaca sebuah grafik yang sumbu keluarnya berlabel kilometer sehingga nilai 5 dibaca sebagai 5 km dan sama dengan 5000 m dengan faktor pengali 1000 yang berlaku untuk setiap nilai pada sumbu itu; contoh kedua menunjukkan dua gambar dengan bentuk kurva yang sama namun sumbu keluarannya berlabel kilometer pada yang pertama dan meter pada yang kedua, sehingga angka 5 pada gambar kedua berarti 5 m dan seribu kali lebih kecil

## B2/2D [Asumsi dan batas] - 189 karakter

Gambar yang dibaca dianggap digambar dengan kisi yang berjarak sama, dan gagasan pendekatan terukur yang mendasari penilaian ketelitian tidak dibahas di sini karena tuntas di: Buku 03 Bab 1

## B2/2D [Contoh penerapan] - 440 karakter

Contoh pertama membaca sebuah gambar berskala satu bagian kisi mewakili 0,2 satuan sehingga batas ketelitiannya 0,1 dan sebuah bacaan 2,3 dapat berarti nilai sebenarnya 2,31 dengan galat 0,01 yang masih di dalam batas; contoh kedua menunjukkan pertanyaan yang menuntut empat angka di belakang koma sehingga batas ketelitian 0,1 jelas tidak cukup dan hitungan wajib menggantikan pembacaan gambar untuk setiap masukan pada domain yang diminta

## B2/2E [Kedalaman] - 174 karakter

Kasus ini diperiksa pada tiga tanda sehingga pembaca dapat menunjukkan bahwa selisih antar-tanda tidak sama, tanpa membahas pembangunan skala logaritmik sebagai sebuah sistem

## B2/2E [Keterkaitan] - 218 karakter

Penentuan skala yang menjadi dasar pemeriksaan ini dikerjakan pada Subbab A di bab ini, sedangkan sifat fungsi logaritma yang menghasilkan selisih yang tampak seragam pada sumbu semacam itu dijelaskan di Buku 01 Bab 17

## B2/3A [Tujuan] - 196 karakter

Menetapkan bahwa domain sebuah fungsi dapat dibaca sebagai bayangan kurvanya pada sumbu masukan, sehingga pembaca dapat menyatakannya dalam notasi selang tanpa menyelesaikan pertidaksamaan apa pun

## B2/3B [Kesalahan umum] - 297 karakter

membaca range dari titik paling kiri dan paling kanan sehingga yang diperoleh justru domainnya; menyatakan sebuah nilai sebagai anggota range padahal tidak ada titik kurva yang mencapainya; menganggap range selalu berupa satu selang padahal sebuah kurva dapat mencapainya dalam dua selang terpisah

## B2/3B [Notasi] - 251 karakter

range ditulis dalam notasi selang dengan jenis kurung yang sama aturannya seperti pada domain, titik tertinggi dan terendah ditulis sebagai pasangan (x, y), dan bayangan pada sumbu keluaran ditandai dengan menyebut nilai keluaran terkecil dan terbesar

## B2/3C [Kesalahan umum] - 299 karakter

memakai kurung siku untuk setiap ujung karena lebih mudah ditulis tanpa memeriksa keanggotaannya; menganggap sebuah selang buka dan sebuah selang tutup menyatakan hal yang sama karena panjang keduanya sama; memeriksa keanggotaan ujung pada satu selang saja lalu menyalin hasilnya ke selang yang lain

## B2/3D [Tujuan] - 188 karakter

Menjelaskan mengapa sebagian nilai tidak tercapai oleh sebuah fungsi dengan menunjuk alasan geometrinya, sehingga pembaca tidak menyangka setiap nilai di dalam sebuah rentang pasti dicapai

## B2/4A [Asumsi dan batas] - 204 karakter

Fungsi yang dipakai polinomial derajat dua dengan koefisien bulat, sedangkan keabsahan sebuah kurva sebagai grafik sebuah fungsi tidak dibahas di sini karena tuntas di: Buku 01 Bab 12 pada uji garis tegak

## B2/4A [Kesalahan umum] - 310 karakter

menganggap tabel dan rumus selalu memuat informasi yang sama padahal tabel hanya memuat contoh masukan yang terpilih; menganggap grafik sebagai satu-satunya penyajian yang sah sehingga uraian kata diperlakukan bukan sebagai fungsi; membaca nilai di antara dua baris tabel seolah-olah nilai itu tertulis padanya

## B2/4A [Keterkaitan] - 213 karakter

Penafsiran sebuah fungsi sebagai himpunan titik pada bidang dikerjakan di Bab 1 buku ini, sedangkan pengertian pemetaan beserta domain dan range sebagai bahan yang diterjemahkan di sini diberikan di Buku 01 Bab 11

## B2/4A [Persamaan atau metode] - 444 karakter

pertama tulis rumusnya sebagai f(x) = x² − 2x = x(x − 2), lalu daftar nilainya pada x = 0 yang memberi f(0) = 0, pada x = 1 yang memberi f(1) = −1, dan pada x = 2 yang memberi f(2) = 0, kemudian plot ketiga pasangan itu sebagai titik pada bidang, selanjutnya hubungkan titik-titiknya mengikuti bentuk yang dinyatakan rumusnya, dan simpulkan bahwa uraian kata tentang hasil kali masukan dengan selisih masukan dan dua menyatakan aturan yang sama

## B2/4B [Istilah dan definisi] - 237 karakter

Informasi yang hilang adalah sifat fungsi pada masukan yang tidak terdaftar di tabel, misalnya letak titik balik dan tanda fungsi di antara dua baris, sehingga sketsa yang menggambarkannya memuat dugaan pembaca dan bukan catatan tabelnya

## B2/4B [Kedalaman] - 202 karakter

Sketsa digambar dari tabel berjarak sama dengan tiga sampai lima baris dan tidak ada penurunan batas galat interpolasi di sini, karena penaksiran galat sebuah bacaan sudah dikerjakan pada bab sebelumnya

## B2/4D [Persamaan atau metode] - 524 karakter

pertama tuliskan pertanyaannya sebagai satu kalimat yang menyebut besaran yang dicari, lalu daftar penyajian yang tersedia beserta informasi yang dimuat masing-masing, kemudian pilih penyajian yang memuat besaran itu secara langsung misalnya untuk pertanyaan banyaknya akar pilih rumusnya karena x(x − 2) = 0 memberi x = 0 dan x = 2 tanpa menggambar apa pun, selanjutnya periksa apakah jawabannya masih memerlukan informasi yang tidak ada pada penyajian terpilih, dan simpulkan perpindahan penyajian apa yang perlu dilakukan

## B2/4E [Contoh penerapan] - 381 karakter

Contoh pertama memakai tabel berbaris (0, 0), (1, 1), (2, 0), dan (3, 1) yang berlaku untuk masukan bilangan bulat dan menunjukkan p(x) = (1 − cos πx)/2 serta r(x) = |sin(πx/2)| sama-sama cocok padanya; contoh kedua menghitung keduanya di x = 1,5 yang berlaku untuk x real sehingga p(1,5) = 0,5 dan r(1,5) = 0,70710678, dan perbedaan itu memperlihatkan batas informasi sebuah tabel

## B2/4E [Keterkaitan] - 239 karakter

Pembacaan grafik berosilasi yang didefinisikan pada Bab 17 buku ini menjadi tempat menilai apa yang boleh disimpulkan dari kedua rumus itu, sedangkan nilai fungsi trigonometri dalam radian yang dipakai keduanya dijelaskan di Buku 01 Bab 15

## B2/5A [Keterkaitan] - 188 karakter

Aturan yang berbeda per selang sebagai bahan dasar bentuk ini diberikan di Buku 01 Bab 18, sedangkan cara menggambar tiap bagiannya pada selangnya sendiri dikerjakan di Subbab B di bab ini

## B2/5B [Kesalahan umum] - 296 karakter

memperpanjang ruas sebuah bagian melewati titik gantinya karena kurvanya tampak belum selesai; menggambar kedua bagian sampai titik ganti yang sama tanpa memeriksa nilai mana yang benar-benar dicapai; menghubungkan ujung dua bagian dengan ruas tegak buatan yang tidak berasal dari aturan mana pun

## B2/5B [Tujuan] - 188 karakter

Melatih menggambar tiap bagian sebuah fungsi sepotong hanya pada selang tempat bagian itu berlaku, sehingga tidak ada ruas kurva yang digambar melampaui wilayah kekuasaan aturannya sendiri

## B2/5C [Contoh penerapan] - 327 karakter

Contoh pertama menentukan f(0) = 1 pada fungsi tiga bagian Bab ini yang berlaku untuk x real, bukan 3, karena baris datar memuat tanda sama dengan; contoh kedua memakai aturan y = x untuk x < 1 dan y = 5 untuk x ≥ 1 yang berlaku untuk x real, sehingga nilai pada titik ganti adalah 5 dan angka 1 hanya menjadi lingkaran terbuka

## B2/5D [Asumsi dan batas] - 249 karakter

Ruas pada gambar berupa garis lurus yang kemiringannya terbaca dari dua titik bertanda jelas, sedangkan penyusunan persamaan sebuah gelombang dari gambarnya tidak dibahas di sini karena tuntas di: Buku 02 Bab 14 pada transformasi grafik trigonometri

## B2/5D [Contoh penerapan] - 325 karakter

Contoh pertama menuliskan aturan tiga bagian dari gambar beruas x + 3, datar 1, dan 2x − 3 yang berlaku untuk x real lalu memeriksanya pada x = 3 yang memberi 3; contoh kedua membaca gambar dua ruas y = 4 − x untuk x ≤ 1 dan y = 2x untuk x > 1 yang berlaku untuk x real dan memeriksa titik sambungnya yang sama-sama memberi 3

## B2/5D [Persamaan atau metode] - 457 karakter

pertama pisahkan gambar menjadi ruas-ruas pada titik gantinya yaitu x = 0 dan x = 2, lalu baca kemiringan dan potong sumbu tiap ruas sehingga ruas kiri memberi y = x + 3 dan ruas kanan memberi y = 2x − 3, kemudian tuliskan selang tiap ruas lengkap dengan tanda sama dengan pada baris pemilik titik ganti, selanjutnya gambar kembali aturan tertulis itu dan bandingkan titik demi titik, dan simpulkan bahwa terjemahan diterima hanya bila kedua gambar berimpit

## B2/5E [Cakupan] - 214 karakter

Definisi lantai sebagai bilangan bulat terbesar yang tidak melampaui masukannya, daftar nilai pada masukan bulat dan bukan bulat, bentuk anak tangga yang dihasilkannya, dan keikutsertaan ujung kiri tiap anak tangga

## B2/6A [Kesalahan umum] - 322 karakter

menyatakan sebuah kurva simetris hanya karena bentuknya tampak seimbang tanpa memeriksa satu pasangan titik pun; membandingkan nilai pada masukan yang tidak berlawanan tanda sehingga kesimpulan simetrinya tidak berdasar; menganggap titik terendah kurva otomatis terletak pada sumbu tegak tanpa memeriksa pasangan cerminnya

## B2/6C [Istilah dan definisi] - 218 karakter

Separuh kurva adalah bagian kurva pada satu sisi sumbu simetri, dan separuh cerminnya adalah bayangan bagian itu pada sisi lain, sehingga kurva utuh adalah gabungan separuh asal, separuh cermin, dan titik pada sumbunya

## B2/6C [Notasi] - 157 karakter

separuh kanan y = x² − 4 pada 0 ≤ x ≤ 2 memuat (0, −4), (1, −3), dan (2, 0); cerminnya memuat (−1, −3) dan (−2, 0); titik (0, −4) terletak pada sumbu simetri

## B2/6D [Istilah dan definisi] - 203 karakter

Anak tangga adalah ruas datar sebuah grafik tangga yang tingginya tetap pada satu selang, sedangkan lompatan adalah kenaikan tegak yang terjadi tepat pada batas selang itu dan bukan bagian dari grafiknya

## B2/6E [Asumsi dan batas] - 191 karakter

Kurva yang dibahas mempunyai tepat satu garis lipat tegak, sedangkan simetri sebuah kurva terhadap garis miring tidak dibahas di sini karena tuntas di: Buku 01 Bab 9 pada kurva irisan kerucut

## B2/7A [Kesalahan umum] - 288 karakter

menambahkan konstanta pada masukan padahal yang dimaksud adalah pergeseran tegak sehingga kurva berpindah ke arah yang salah; mengubah bentuk kurva saat menggesernya karena titik-titiknya tidak dipindah sejarak yang sama; menyatakan titik terendah kurva hasil tetap pada ketinggian semula

## B2/7B [Contoh penerapan] - 269 karakter

Contoh pertama membaca y = x² + 5 yang berlaku untuk x real sebagai kenaikan 5 satuan dengan titik terendah (0, 5); contoh kedua membaca y = |x| − 4 yang berlaku untuk x real sebagai penurunan 4 satuan dengan titik sudut (0, −4) dan nilai 0 pada x = −4 serta pada x = 4

## B2/7E [Istilah dan definisi] - 224 karakter

Range terbatas adalah himpunan nilai yang terkurung di antara satu batas bawah dan satu batas atas, dan menggeser kurva dengan range terbatas memindahkan kedua batas itu sejauh konstanta yang sama tanpa memperlebar selangnya

## B2/8A [Tujuan] - 231 karakter

Menetapkan bahwa mengganti masukan x dengan x kurang konstanta memindahkan setiap titik kurva sejauh konstanta itu ke arah mendatar, karena masukan yang lebih besar kini diperlukan untuk memperoleh keluaran yang sama seperti semula

## B2/8B [Tujuan] - 232 karakter

Menjelaskan alasan arah pergeseran mendatar berlawanan dengan tanda yang tertulis pada masukan, yaitu karena keluaran lama hanya dapat diperoleh kembali bila masukan digeser berlawanan dari pengurangan yang dilakukan di dalam aturan

## B2/8D [Asumsi dan batas] - 276 karakter

Kedua konstanta berupa bilangan tetap dan kurva dasarnya mempunyai titik kunci yang tunggal, sedangkan urutan baku penerapan beberapa transformasi sekaligus tidak dibahas di sini karena tuntas di: Bab 11 buku ini yang didefinisikan pada bab gabungan transformasi dan urutannya

## B2/8D [Notasi] - 163 karakter

y = (x − 2)² + 3 bertitik terendah (2, 3); nilai pada x = 0, 1, 2, 3, 4 adalah 7, 4, 3, 4, 7; y = (x + 3)² − 1 bertitik terendah (−3, −1) dan memberi 3 pada x = −1

## B2/8D [Tujuan] - 218 karakter

Melatih memakai pergeseran mendatar dan pergeseran tegak bersamaan pada satu kurva, dengan membaca perpindahan titik kuncinya sebagai gabungan satu langkah menyamping dan satu langkah tegak yang tidak saling mengganggu

## B2/9A [Keterkaitan] - 201 karakter

Pergeseran tegak sebagai pemindahan kurva yang tidak mengubah tingginya dikerjakan di Bab 7 buku ini, sedangkan perkalian keluaran sebagai operasi aljabar pada sebuah fungsi diberikan di Buku 01 Bab 13

## B2/9A [Notasi] - 161 karakter

y = x² menjadi y = 2x²; titik (1, 1) berpindah ke (1, 2); titik (2, 4) berpindah ke (2, 8); titik (0, 0) tetap; y = 0,5x² memberi 0,5 pada x = 1 dan 2 pada x = 2

## B2/9B [Cakupan] - 223 karakter

Pembacaan kata meregang dan memampat pada arah tegak, pengaruh faktor pada titik tertinggi dan terendah, pembagian ketinggian dua titik padanan sebagai cara memperoleh faktor, dan faktor satu sebagai keadaan tanpa perubahan

## B2/9B [Contoh penerapan] - 303 karakter

Contoh pertama membaca faktor 3 pada y = 3x² yang berlaku untuk x real dari pasangan (1, 1) dan (1, 3); contoh kedua membaca faktor 0,25 pada kurva yang melalui (2, 1) yang berlaku untuk x real padahal kurva asalnya melalui (2, 4), sehingga bentuknya dinyatakan memampat menjadi seperempat tinggi semula

## B2/9B [Notasi] - 180 karakter

y = 3x² memberi 3 pada x = 1 dan 12 pada x = 2; y = 0,25x² memberi 1 pada x = 2; faktor dari pasangan (2, 4) dan (2, 8) adalah 8 dibagi 4 = 2; faktor 1 membuat y = x² tidak berubah

## B2/9D [Notasi] - 179 karakter

gambar asal melalui (2, 4); gambar hasil melalui (2, 12); faktornya 12 dibagi 4 = 3; gambar lain melalui (1, −2) dan (1, −1) memberi faktor 0,5; titik potong sumbu keduanya (0, 0)

## B2/9E [Persamaan atau metode] - 394 karakter

pertama ambil tiga titik pada y = x² yaitu (−1, 1), (0, 0), dan (2, 4), lalu kalikan ketinggian tiap titik dengan 0 sehingga diperoleh (−1, 0), (0, 0), dan (2, 0), kemudian nyatakan kurva hasilnya sebagai y = 0 pada seluruh domain, selanjutnya bandingkan dengan faktor 0,01 yang memberi (2, 0,04) dan tidak meratakan kurva, dan simpulkan bahwa hanya faktor nol yang menghapus seluruh ketinggian

## B2/10A [Kedalaman] - 185 karakter

Skala dibahas dengan faktor 2 dan setengah pada parabola dan gelombang, sedangkan gabungannya dengan pergeseran mendatar ditunda sampai urutan transformasi dibakukan pada bab berikutnya

## B2/10A [Kesalahan umum] - 298 karakter

mengira faktor 2 pada masukan meregangkan kurva menjadi dua kali lebih lebar padahal keluaran lama dicapai pada masukan separuhnya; mengalikan keluaran bersama masukan sehingga kurva berubah pada kedua arah sekaligus; membiarkan titik pada sumbu keluaran berpindah menyamping padahal masukannya nol

## B2/10A [Persamaan atau metode] - 372 karakter

pertama ambil titik (2, 4) pada y = x² yang berasal dari masukan 2, lalu cari masukan pada aturan baru yang memberi keluaran 4 yaitu (2x)² = 4 sehingga x = 1, kemudian catat titik padanannya (1, 4) dengan masukan separuh semula, selanjutnya nyatakan lebar kurva menyusut menjadi separuhnya untuk faktor 2, dan simpulkan bahwa faktor masukan bekerja terbalik terhadap lebar

## B2/10B [Contoh penerapan] - 288 karakter

Contoh pertama menelusuri ketinggian 9 pada y = x² dan y = (2x)² yang berlaku untuk x real dan menemukan lebar 6 menyusut menjadi 3; contoh kedua menelusuri gelombang yang puncaknya berjarak 8 pada aturan asal yang berlaku untuk x real dan menemukan jarak 4 sesudah masukannya dikalikan 2

## B2/10C [Kedalaman] - 200 karakter

Pelukisan dikerjakan pada parabola, kurva akar, dan gelombang dengan faktor 2 dan setengah, sedangkan titik kunci yang letaknya tidak bulat dibaca dari gambar asal dengan ketelitian kalibrasi bab awal

## B2/10C [Keterkaitan] - 210 karakter

Menggambar hasil skala tegak dari sebuah grafik dasar dikerjakan di Bab 9 buku ini sebagai bandingan arah perubahan bentuknya, sedangkan bentuk kurva akar yang menjadi contoh pertama diberikan di Buku 01 Bab 17

## B2/10C [Notasi] - 209 karakter

kurva asal y = akar(x) melalui (4, 2) dan (9, 3); hasil y = akar(2x) melalui (2, 2) dan (4,5, 3); parabola y = x² − 4 berakar −2 dan 2 menjadi y = (2x)² − 4 berakar −1 dan 1 dengan titik terendah tetap (0, −4)

## B2/10D [Notasi] - 215 karakter

kurva asal melalui (2, 4); hasil skala tegak melalui (2, 8); hasil skala mendatar melalui (1, 4); gabungan kedua skala melalui (1, 8); pada ketinggian 4 masukan berubah dari 2 menjadi 1 untuk skala mendatar faktor 2

## B2/10E [Tujuan] - 218 karakter

Menguji skala mendatar dengan faktor negatif yang ternyata bukan skala murni, melainkan gabungan pemapatan dengan pencerminan terhadap sumbu keluaran karena tanda masukan yang berbalik menukar sisi kiri dan kanan kurva

## B2/11C [Notasi] - 198 karakter

mulai y = x² bertitik terendah (0, 0); sesudah skala 2 titik (1, 1) menjadi (1, 2); sesudah geser kanan 1 dan naik 3 titik terendah menjadi (1, 3); hasil akhir y = 2(x − 1)² + 3 memberi 5 pada x = 0

## B2/11C [Persamaan atau metode] - 349 karakter

pertama gambar kurva dasar y = x² dengan titik terendah (0, 0) dan titik (1, 1), lalu terapkan skala tegak 2 sehingga (1, 1) menjadi (1, 2), kemudian geser seluruh gambar ke kanan 1 sehingga titik terendah menjadi (1, 0), selanjutnya naikkan 3 menjadi (1, 3) dan lukis parabola akhirnya, dan simpulkan dengan menguji y = 2(0 − 1)² + 3 = 5 pada x = 0

## B2/12A [Istilah dan definisi] - 204 karakter

Komposisi dua fungsi adalah fungsi baru yang diperoleh dengan menerapkan fungsi pertama pada masukan lalu menerapkan fungsi kedua pada hasilnya, sehingga urutan penerapannya adalah bagian dari definisinya

## B2/12A [Kesalahan umum] - 284 karakter

membaca lambang komposisi dari kiri seperti membaca kalimat sehingga aturan yang dikerjakan lebih dulu tertukar; mengalikan kedua aturan pada masukan yang sama dan menyebut hasilnya komposisi; melupakan nilai antara sehingga kesalahan pada tahap pertama tidak dapat ditunjuk tempatnya

## B2/13A [Kedalaman] - 200 karakter

Pencerminan dibahas pada parabola dan kurva akar dengan satu tanda negatif, sedangkan pencerminan gabungan terhadap kedua sumbu sekaligus dinyatakan sebagai penerapan dua langkah dan bukan aturan baru

## B2/13C [Asumsi dan batas] - 198 karakter

Akar kurva asal dapat ditemukan dari gambar atau rumusnya, sedangkan penulisan nilai mutlak sebagai aturan sepotong beserta evaluasi aljabarnya tidak dibahas di sini karena tuntas di: Buku 01 Bab 18

## B2/14A [Asumsi dan batas] - 204 karakter

Gelombang yang dibahas bergaris tengah pada ketinggian nol, sedangkan nilai fungsi sinus dan kosinus pada sudut khusus beserta satuannya dalam radian tidak dibahas di sini karena tuntas di: Buku 01 Bab 15

## B2/14A [Persamaan atau metode] - 368 karakter

pertama baca puncak dan lembah gelombang yaitu 3 dan −3 pada y = 3 sin x, lalu hitung amplitudonya sebagai setengah jarak keduanya yaitu (3 − (−3)) dibagi 2 = 3, kemudian bandingkan dengan gelombang dasar y = sin x yang beramplitudo 1, selanjutnya nyatakan faktor skala tegaknya yaitu 3, dan simpulkan bahwa letak puncak pada arah mendatar tidak berubah oleh amplitudo

## B2/14C [Notasi] - 208 karakter

y = sin(x − pi/2) bergeser ke kanan sebesar pi/2; y = sin(2x − pi) ditulis 2(x − pi/2) sehingga fasenya pi/2 ke kanan dan periodenya pi; puncak pertama y = sin x pada pi/2 berpindah ke pi pada gelombang kedua

## B2/14E [Tujuan] - 223 karakter

Menguji gelombang yang diberi pergeseran tegak sehingga garis tengahnya berpindah dari sumbu masukan, yaitu keadaan ketika puncak dan lembah tidak lagi berlawanan tanda dan amplitudo tidak dapat dibaca dari satu puncak saja

## B2/15B [Kedalaman] - 176 karakter

Titik kunci yang dibaca berkoordinat bulat atau setengah, sedangkan titik kunci yang tidak bertanda dibaca dengan kalibrasi sumbu dan ketelitiannya dinyatakan sebagai perkiraan

## B2/15D [Persamaan atau metode] - 361 karakter

pertama pilih titik pada gambar yang belum dipakai yaitu (4, 7), lalu hitung nilai aturan tersusun di sana sehingga 2(4 − 2)² − 1 = 7, kemudian bandingkan dengan ketinggian gambar pada masukan yang sama yaitu 7, selanjutnya ulangi pada titik (1, 1) sebagai penguji kedua, dan simpulkan bahwa aturan diterima karena kedua pengujian cocok tanpa mengubah konstanta

## B2/16B [Asumsi dan batas] - 221 karakter

Kedua kurva digambar pada skala yang sama dan akarnya terbaca dari titik potongnya dengan sumbu, sedangkan perkalian dua fungsi secara simbolik beserta pemfaktorannya tidak dibahas di sini karena tuntas di: Buku 01 Bab 13

## B2/16B [Persamaan atau metode] - 409 karakter

pertama baca ketinggian kedua garis pada masukan yang dipilih yaitu pada x = 3 memberi 2 dan 4, lalu kalikan dengan tandanya sehingga 2 dikali 4 = 8, kemudian cari akar kedua penyusun yaitu x = 1 dan x = −1 sebagai titik nol hasil kali, selanjutnya tentukan tanda hasil kali pada x = 0 yaitu (negatif) dikali (positif) = negatif, dan simpulkan bahwa sketsa hasil kali turun ke bawah sumbu di antara kedua akar

## B2/16C [Istilah dan definisi] - 205 karakter

Irisan dua domain adalah himpunan masukan yang termasuk kedua domain itu sekaligus, dan domain hasil operasi adalah irisan tersebut karena di luar irisan itu salah satu ketinggian yang diperlukan tidak ada

## B2/16C [Kesalahan umum] - 297 karakter

menuliskan domain hasil operasi sebagai gabungan domain kedua penyusun sehingga masukan yang hanya dilayani satu kurva ikut digambar; melupakan lubang salah satu penyusun karena kurva pasangannya menerus pada masukan itu; membaca domain dari rumus yang diingat dan bukan dari gambar yang diberikan

## B2/16D [Notasi] - 207 karakter

untuk jumlah f(x) = x dan g(x) = x² titik kuncinya (0, 0), (−1, 0), dan (2, 6); untuk hasil kali (x − 1)(x + 1) titik kuncinya (−1, 0), (0, −1), (1, 0), dan (3, 8); tanda jumlah pada x = −2 adalah −2 + 4 = 2

## B2/17B [Cakupan] - 241 karakter

Pembacaan tiga puncak berurutan beserta selisihnya, pita pengurung yang dibentuk dua garis datar untuk amplitudo tetap dan dua garis miring yang mendekat untuk amplitudo mengecil, dan gelombang yang amplitudonya membesar sebagai kasus ketiga

## B2/17B [Kesalahan umum] - 307 karakter

menyimpulkan amplitudo mengecil dari dua puncak saja padahal puncak kedua dapat terbaca rendah karena gambarnya terpotong; membandingkan puncak gelombang dengan lembah tetangganya sehingga selisihnya tampak berubah; menyatakan gelombang yang garis tengahnya naik sebagai gelombang yang amplitudonya membesar

## B2/17C [Kesalahan umum] - 292 karakter

menyatakan kekerapan sama dengan jarak antar-puncak sehingga gelombang yang rapat dinyatakan jarang; menghitung puncak pada selang yang ujungnya memotong sebuah pengulangan sehingga banyaknya kelebihan satu; mencampurkan kekerapan dengan amplitudo karena keduanya dibaca dari gambar yang sama

## B2/17D [Keterkaitan] - 205 karakter

Kesimpulan yang tidak boleh ditarik dari sebuah tabel berhingga baris dikerjakan di Bab 4 buku ini dengan alasan yang sama, sedangkan perilaku tak hingga dan osilasi tanpa redaman digarap di Buku 03 Bab 12

## B2/17D [Notasi] - 254 karakter

pada gambar terbaca puncak 3, 2, 1 yang menurun; dua aturan yang sama pada tiga puncak itu memberi nilai berbeda yaitu 0,5 dan 0,70710678 pada masukan di antara dua titik yang digambar; gambar berhenti pada x = 6 sedangkan pertanyaannya menanyakan x = 10

## B2/18C [Istilah dan definisi] - 193 karakter

Loncatan adalah terpisahnya dua ujung kurva pada satu masukan dengan ketinggian yang berbeda, dan besar loncatan adalah jarak tegak antara kedua ujung itu yang tidak pernah menjadi bagian kurva

## B2/18D [Kedalaman] - 179 karakter

Sketsa yang diperiksa memuat satu sampai dua cacat dari jenis yang sudah dibakukan, sedangkan sketsa yang fungsi dasarnya sendiri salah dinyatakan gugur sebelum cacatnya diperiksa

## B2/19B [Kedalaman] - 198 karakter

Daftar disusun untuk gabungan sampai empat transformasi dengan konstanta bulat dan setengah, sedangkan pembuktian bahwa urutan lain pada umumnya memberi hasil lain sudah dikerjakan pada bab gabungan

## B2/19B [Notasi] - 193 karakter

y = −2|x − 1| + 3 dibaca sebagai cermin terhadap sumbu mendatar, skala tegak 2, geser kanan 1, dan naik 3; titik sudutnya berpindah dari (0, 0) ke (1, 3); nilai pada x = 0 dan x = 2 sama-sama 1

## B2/19D [Asumsi dan batas] - 252 karakter

Sketsa yang diperiksa berasal dari rumus yang dinyatakan dengan jelas, sedangkan menguji aturan yang disusun dari sebuah gambar pada titik yang tidak dipakai tidak dibahas di sini karena tuntas di: Bab 15 buku ini pada pembangunan persamaan dari grafik

## B2/19D [Kedalaman] - 211 karakter

Pemeriksaan memakai dua sampai tiga titik uji yang nilainya bulat, sedangkan titik uji yang meleset karena ketelitian menggambar dibedakan dari yang meleset karena transformasi salah dengan memeriksa titik kedua

## B2/19E [Cakupan] - 228 karakter

Pemfaktoran pembilang yang memuat faktor yang sama dengan penyebut, penyederhanaan dengan mencatat masukan yang dikecualikan, pengenalan garis sebagai fungsi dasar hasil penyederhanaan, dan penandaan lubang pada sketsa garis itu

## B2/20B [Cakupan] - 247 karakter

Pembacaan kedudukan titik terhadap sumbu sebagai penentu tanda, pembandingan ketinggian dua titik sebagai penentu besaran relatif, penggunaan titik kunci sebagai patokan orde besar, dan batas ketelitian perkiraan yang hanya menuntut tanda dan orde

## B2/20B [Keterkaitan] - 211 karakter

Memeriksa sebuah sketsa dengan beberapa titik uji terpilih dikerjakan di Bab 19 buku ini, sedangkan perilaku kurva polinomial di sekitar akarnya yang menjadi patokan perkiraan besaran diberikan di Buku 01 Bab 20

## B2/20E [Istilah dan definisi] - 211 karakter

Sumbu terpotong adalah sumbu yang titik awalnya bukan nol dan tidak digambar dari nol, dan gambar dengan sumbu terpotong mengecilkan atau membesarkan kesan perbedaan ketinggian tanpa mengubah angka yang tertulis

## B2/21A [Persamaan atau metode] - 384 karakter

pertama urutkan titik menurut masukannya yaitu (0, 1), (1, 3), dan (2, 7), lalu hitung kenaikan antar-titik yang berurutan yaitu 3 − 1 = 2 dan 7 − 3 = 4, kemudian nyatakan bahwa kenaikan yang membesar menolak bentuk garis dan menunjuk parabola, selanjutnya periksa titik berikutnya pada gambar untuk memastikan tidak ada perbalikan arah, dan simpulkan bentuk dasar yang paling mungkin

## B2/21B [Contoh penerapan] - 281 karakter

Contoh pertama menentukan y = x² + x + 1 yang berlaku untuk masukan 0 sampai 2 dari titik (0, 1), (1, 3), dan (2, 7); contoh kedua menentukan garis y = 2x + 2 yang berlaku untuk masukan 0 sampai 2 dari titik (0, 2), (1, 4), dan (2, 6) lalu memeriksa titik keempat (3, 8) yang cocok

## B2/21C [Asumsi dan batas] - 275 karakter

Kurva terpilih dapat dihitung nilainya pada tiap masukan pengamatan, sedangkan menilai kecocokan dari sisa yang tampak pada sebuah gambar tidak dibahas di sini karena tuntas di: tidak ada materi yang didelegasikan karena penilaian sisa gambar ini digarap tuntas di subbab ini

## B2/21C [Istilah dan definisi] - 225 karakter

Sisa sebuah titik pengamatan adalah jarak tegak bertanda dari titik itu ke kurva terpilih pada masukan yang sama, dan kurva dinyatakan cocok secara wajar bila sisa titik-titiknya kecil dan berganti tanda tanpa pola yang jelas

## B2/21C [Kesalahan umum] - 284 karakter

menilai kecocokan hanya dari titik yang sisanya paling kecil dan mengabaikan pola sisa titik lainnya; menyatakan kurva cocok karena melewati dua titik ujung padahal titik tengahnya menyisakan jarak besar; membuang titik bersisa terbesar tanpa memeriksa apakah catatannya memang keliru

## B2/21D [Asumsi dan batas] - 198 karakter

Rentang data terbaca dari masukan pengamatan terkecil dan terbesar, sedangkan penyusunan fungsi model dari kendala yang berlaku di luar rentang tidak dibahas di sini karena tuntas di: Buku 01 Bab 24

## B2/21D [Istilah dan definisi] - 185 karakter

Rentang data adalah selang antara masukan pengamatan terkecil dan terbesar, dan aturan hasil pencocokan hanya dinyatakan berlaku pada rentang itu sampai pengamatan baru memperpanjangnya

## B2/21E [Istilah dan definisi] - 219 karakter

Sebaran yang melenceng pada rentang lain adalah sebaran yang sisa titiknya kecil pada satu bagian rentang dan membesar secara berpola pada bagian berikutnya, sehingga satu bentuk dasar tidak mewakili seluruh sebaran itu

## B2/21E [Keterkaitan] - 227 karakter

Menilai kecocokan dari sisa yang tampak pada sebuah gambar dikerjakan di Subbab C di bab ini, sedangkan penyusunan sebuah fungsi model dari kendala geometri atau fisis yang membedakan dua rentang itu diberikan di Buku 01 Bab 24

## B2/21E [Tujuan] - 211 karakter

Menghadirkan sebaran titik yang cocok dengan satu bentuk pada satu rentang dan melenceng pada rentang lain, yaitu keadaan ketika kecocokan setempat tidak boleh diperumum dan rentang keberlakuan wajib dipersempit

## B2/22A [Cakupan] - 431 karakter

Empat pertanyaan berurutan beserta jawaban yang menunjuk transformasi berikutnya, keadaan ketika satu pertanyaan tidak dapat dijawab dari gambar, dan perbedaan peta keputusan ini dengan daftar langkah menggambar yang sudah dibakukan; peta yang sama juga menampung kalibrasi sumbu dan satuan, empat representasi fungsi, simetri dan bentuk tangga, komposisi dan pengulangannya, serta grafik berosilasi sebagai bahan yang ikut dinilai

## B2/22B [Istilah dan definisi] - 223 karakter

Aturan beserta syarat keberlakuannya adalah penulisan satu fungsi bersama himpunan masukan tempat aturan itu dinyatakan berlaku, dan syarat itu adalah bagian dari jawaban dan bukan keterangan tambahan yang boleh dihilangkan

## B2/22B [Tujuan] - 216 karakter

Melatih menulis aturan sebuah grafik beserta syarat keberlakuannya dalam satu jawaban yang utuh, yaitu aturan, domain, dan satu kalimat tentang apa yang tidak diklaim oleh aturan tersebut di luar gambar yang tersedia

## B2/22C [Kedalaman] - 187 karakter

Satu fungsi yang ditelaah adalah nilai mutlak bertransformasi tiga, sedangkan fungsi kedua yang ditelaah pembaca sendiri dinyatakan mengikuti alur yang sama dan tidak dibimbing langkahnya

## B2/22E [Contoh penerapan] - 316 karakter

Contoh pertama menyederhanakan gabungan kanan 2 dan kiri 2 pada y = x² yang berlaku untuk x real menjadi aturan asal dengan titik (1, 1) yang tidak berpindah; contoh kedua menyederhanakan skala tegak 2 yang diikuti skala tegak setengah pada sebuah gelombang yang berlaku untuk x real menjadi amplitudo semula yaitu 3

## B2/22E [Istilah dan definisi] - 211 karakter

Transformasi yang saling meniadakan adalah dua transformasi yang diterapkan berurutan dan mengembalikan setiap titik ke tempatnya semula, sehingga gabungan keduanya sama dengan tidak melakukan apa pun pada kurva

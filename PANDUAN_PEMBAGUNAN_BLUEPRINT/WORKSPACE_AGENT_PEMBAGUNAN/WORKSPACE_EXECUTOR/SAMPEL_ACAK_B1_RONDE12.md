# SAMPEL ACAK 10 PERSEN FIELD BUKU 01 - RONDE 12

Dibangun oleh `buat_sampel_acak.py` (amar A-11 laporan audit enam lensa ronde 12).
Sampel ini untuk spot-check Q8 Auditor; isi field disalin apa adanya dari spec
produksi supaya yang diuji adalah teks yang sesungguhnya terpakai.

- Sumber populasi : `calc_b1.json`
- Populasi        : 1200 field Brief TERISI pada 24 bab
- Benih           : 20261018 (ditetapkan dari tanggal, bukan dari jam)
- Jumlah terpilih : 120 field = round(1200 x 10/100)
- Cara mengulang  : `python3 buat_sampel_acak.py 1 20261018`
- Catatan         : bab terisi 24, bab kosong 0, subbab terisi 120, subbab kosong 0

Sebaran sampel per bab: Bab 1 = 3, Bab 2 = 6, Bab 3 = 5, Bab 4 = 9, Bab 5 = 8, Bab 6 = 5, Bab 7 = 2, Bab 8 = 5, Bab 9 = 7, Bab 10 = 9, Bab 11 = 2, Bab 12 = 2, Bab 13 = 2, Bab 14 = 4, Bab 15 = 2, Bab 16 = 5, Bab 17 = 5, Bab 18 = 2, Bab 19 = 5, Bab 20 = 3, Bab 21 = 10, Bab 22 = 6, Bab 23 = 6, Bab 24 = 7

## B1/1A [Tujuan] - 138 karakter

Pembaca dapat menempatkan sebuah bilangan pada himpunan terkecil yang memuatnya serta menjelaskan alasan rantai keanggotaan ℕ ⊂ ℤ ⊂ ℚ ⊂ ℝ.

## B1/1B [Asumsi dan batas] - 182 karakter

Garis dianggap membentang tak terbatas ke dua arah dan setiap titiknya berkoordinat real; klaim ℝ tanpa celah diterima secara intuitif dan bukan dibuktikan secara formal di buku ini.

## B1/1E [Notasi] - 101 karakter

√(x²) = |x| untuk setiap x ∈ ℝ; syarat x < 0 sebagai kasus pembeda; pernyataan ℚ ⊂ ℝ sekaligus ℚ ≠ ℝ.

## B1/2B [Cakupan] - 148 karakter

Definisi |x| per kasus tanda; makna |x − a| sebagai jarak x ke a; bentuk |x| < r sebagai interval (−r, r); bentuk |x| > r sebagai gabungan dua ruas.

## B1/2B [Persamaan atau metode] - 137 karakter

|x − a| < r setara dengan a − r < x < a + r; |x − a| > r setara dengan x < a − r atau x > a + r; |x − a| = r memberi dua titik x = a ± r.

## B1/2C [Contoh penerapan] - 131 karakter

|2x − 1| ≤ 5 memberi −5 ≤ 2x − 1 ≤ 5, lalu −4 ≤ 2x ≤ 6, sehingga −2 ≤ x ≤ 3 dengan solusi [−2, 3]; uji x = 0 memenuhi |−1| = 1 ≤ 5.

## B1/2D [Asumsi dan batas] - 157 karakter

Pernyataan berlaku untuk bilangan real dan tetap benar di ℂ dengan modulus, tetapi bukti di ℂ memerlukan hasil kali konjugat sehingga berada di luar bab ini.

## B1/2D [Contoh penerapan] - 163 karakter

Taksir |x + 3| bila diketahui |x| ≤ 2: oleh pertidaksamaan segitiga |x + 3| ≤ |x| + 3 ≤ 5, dan batas 5 benar-benar tercapai saat x = 2 sehingga taksiran itu tajam.

## B1/2E [Kedalaman] - 148 karakter

Diagnosis langkah demi langkah disertai koreksi dan dua nilai uji; tidak mengulang seluruh prosedur penyelesaian yang sudah diberikan pada subbab A.

## B1/3A [Tujuan] - 155 karakter

Pembaca dapat menentukan seluruh titik partisi sebuah pertidaksamaan dan menjelaskan mengapa titik-titik itu membagi garis menjadi interval bertanda tetap.

## B1/3B [Kesalahan umum] - 167 karakter

Menilai tanda pada satu interval lalu menyamakannya untuk semua interval; memasukkan titik partisi penyebut ke dalam solusi; salah menghitung banyaknya faktor negatif.

## B1/3B [Notasi] - 152 karakter

Tanda + dan − untuk setiap faktor; ruas interval di antara titik partisi; ∪ untuk menggabungkan ruas solusi; kurung lengkung pada ujung yang tidak ikut.

## B1/3C [Kesalahan umum] - 169 karakter

Menulis solusi x² − 9 ≤ 0 sebagai x ≤ 3; menganggap D < 0 berarti tidak ada solusi padahal seluruh ℝ memenuhi bila a > 0; melupakan kasus kesamaan pada kuadrat sempurna.

## B1/3D [Tujuan] - 148 karakter

Pembaca dapat membedakan pembuat nol pembilang yang boleh masuk solusi dari pembuat nol penyebut yang wajib dikecualikan tanpa pengecualian apa pun.

## B1/4A [Asumsi dan batas] - 169 karakter

Basis harus positif bila penyebut eksponen genap; bentuk 0⁰ tidak terdefinisi dan pangkat negatif dari nol juga tidak terdefinisi sehingga harus dikeluarkan dari domain.

## B1/4A [Kesalahan umum] - 120 karakter

Menghitung 16^(−1/2) sebagai −4; menulis (2³)² sebagai 2⁵ padahal hasilnya 2⁶ = 64; menyebut a⁰ = 0 untuk basis tak nol.

## B1/4A [Keterkaitan] - 130 karakter

Bab 5 buku ini memakai hukum pangkat saat membagi polinomial dan antiturunan suku berpangkat rasional dikerjakan di Buku 09 Bab 1.

## B1/4A [Persamaan atau metode] - 176 karakter

Ubah semua radikal menjadi pangkat rasional, terapkan hukum penjumlahan dan perkalian eksponen pada basis yang sama, lalu kembalikan ke bentuk akar bila hasilnya lebih ringkas.

## B1/4B [Istilah dan definisi] - 203 karakter

Faktor kuadrat sempurna adalah bilangan atau ekspresi yang merupakan kuadrat dari bentuk lain, misalnya 4, 9, atau x². Bentuk akar sederhana tidak lagi memuat faktor kuadrat sempurna di dalam tanda akar.

## B1/4B [Kedalaman] - 143 karakter

Prosedur faktorisasi isi akar disertai contoh dengan peubah, termasuk penulisan hasil memakai nilai mutlak ketika tanda peubah tidak diketahui.

## B1/4D [Persamaan atau metode] - 110 karakter

Kalikan dengan trinomial yang sama pada pembilang dan penyebut: (³√a − ³√b)(³√(a²) + ³√(ab) + ³√(b²)) = a − b.

## B1/4E [Contoh penerapan] - 161 karakter

Pada x = −3 diperoleh √(x²) = √9 = 3 sedangkan x = −3, sehingga pernyataan √(x²) = x jelas salah; bentuk benar √(x²) = |x| memberi 3 dan tetap cocok untuk x = 3.

## B1/4E [Keterkaitan] - 182 karakter

Bab 1 buku ini memperkenalkan galat ini pada tingkat himpunan bilangan dan Bab 2 memakai |x| sebagai jarak, sedangkan perlakuan |x| pada kekontinuan fungsi dibahas di Buku 03 Bab 10.

## B1/5A [Keterkaitan] - 155 karakter

Bab 4 buku ini menyediakan hukum pangkat yang menjamin bentuk aₖxᵏ, dan pembagian polinomial sebagai langkah awal pecahan parsial dibahas di Buku 11 Bab 6.

## B1/5B [Kesalahan umum] - 148 karakter

Melupakan suku yang hilang sehingga seluruh kolom bergeser; memakai c = −2 untuk pembagi x − 2; menganggap angka terakhir sebagai bagian hasil bagi.

## B1/5B [Tujuan] - 146 karakter

Pembaca dapat membagi polinomial secara bersusun maupun dengan skema sintetik Horner lalu menuliskan hasil sebagai hasil tambah sisa atas pembagi.

## B1/5C [Contoh penerapan] - 174 karakter

Untuk P(x) = x³ − 4x² + x + 6 diperoleh P(2) = 8 − 16 + 2 + 6 = 0 sehingga x − 2 faktor, dan P(−1) = −1 − 4 − 1 + 6 = 0 sehingga x + 1 juga faktor dengan faktor ketiga x − 3.

## B1/5D [Asumsi dan batas] - 146 karakter

Seluruh koefisien harus bilangan bulat; bila akarnya irasional atau kompleks, semua kandidat gagal dan metode faktorisasi pada Bab 6 yang dipakai.

## B1/5D [Contoh penerapan] - 184 karakter

Untuk P(x) = 2x³ − 3x² − 8x − 3 kandidatnya ±1, ±3, ±1/2, ±3/2; P(1) = −12 sedangkan P(3) = 54 − 27 − 24 − 3 = 0 sehingga x − 3 faktor dan hasil baginya 2x² + 3x + 1 = (2x + 1)(x + 1).

## B1/5D [Persamaan atau metode] - 176 karakter

Daftarkan pembagi a₀ dan aₙ, bentuk semua rasio ±p/q yang sudah disederhanakan, uji satu per satu sampai diperoleh nilai nol, lalu bagi polinomial dengan faktor yang ditemukan.

## B1/5E [Cakupan] - 197 karakter

Banyaknya perubahan tanda pada P(x) sebagai batas akar positif; perubahan tanda pada P(−x) sebagai batas akar negatif; pengurangan dengan kelipatan dua; penafsiran kekurangan akar sebagai kompleks.

## B1/6A [Kesalahan umum] - 175 karakter

Mengeluarkan faktor persekutuan dengan tanda yang salah pada kelompok kedua; menganggap x² + 3 masih terpecah atas bilangan real; tidak memeriksa hasil dengan perkalian balik.

## B1/6C [Istilah dan definisi] - 176 karakter

Konjugat dari p + qi adalah p − qi dengan i² = −1. Faktor kuadrat tak tereduksi adalah faktor berderajat dua berdiskriminan negatif yang tidak terpecah lagi atas bilangan real.

## B1/6C [Notasi] - 108 karakter

i sebagai satuan imajiner dengan i² = −1; akar ditulis p ± qi; faktor kuadrat hasilnya x² − 2px + (p² + q²).

## B1/6D [Istilah dan definisi] - 183 karakter

Multiplisitas akar adalah banyaknya kemunculan faktor (x − c) pada faktorisasi penuh. Teorema dasar aljabar menjamin sedikitnya satu akar kompleks untuk setiap polinomial tak konstan.

## B1/6E [Asumsi dan batas] - 161 karakter

Derajat hasil sama dengan banyaknya akar yang diberikan; bila koefisien utama tidak ditentukan soal, nilai 1 dipakai dan pilihan itu dinyatakan secara eksplisit.

## B1/7A [Kesalahan umum] - 168 karakter

Menentukan domain dari bentuk yang sudah disederhanakan; memasukkan pembuat nol penyebut ke dalam domain; menganggap penyebut x² + 1 membuat ekspresi tidak terdefinisi.

## B1/7B [Contoh penerapan] - 147 karakter

Jumlahkan 1/(x − 1) + 2/(x² − 1): karena x² − 1 = (x − 1)(x + 1), KPK-nya (x − 1)(x + 1) sehingga hasilnya (x + 1 + 2)/(x² − 1) = (x + 3)/(x² − 1).

## B1/8A [Tujuan] - 139 karakter

Pembaca dapat menghitung jarak dua titik pada bidang koordinat dan menentukan koordinat titik tengah sebuah ruas garis dari kedua ujungnya.

## B1/8B [Tujuan] - 135 karakter

Pembaca memahami kemiringan sebagai rasio perubahan tegak terhadap perubahan mendatar serta dapat menafsirkan tanda dan besar nilainya.

## B1/8D [Asumsi dan batas] - 173 karakter

Syarat hasil kali −1 tidak berlaku bila salah satu garis tegak; pasangan garis tegak dan garis datar tetap saling tegak lurus walau salah satu kemiringannya tak terdefinisi.

## B1/8D [Notasi] - 121 karakter

m₁ dan m₂ untuk kemiringan dua garis; syarat sejajar m₁ = m₂ dengan b₁ ≠ b₂; syarat tegak lurus m₂ = −1/m₁ dengan m₁ ≠ 0.

## B1/8D [Tujuan] - 148 karakter

Pembaca dapat menguji kesejajaran dan ketegaklurusan dua garis dari kemiringannya serta menyusun persamaan garis baru yang memenuhi syarat tersebut.

## B1/9A [Keterkaitan] - 228 karakter

Bab 8 buku ini menyediakan rumus jarak yang menjadi asal bentuk standar ini, Bab 12 memakainya untuk memisahkan lingkaran menjadi dua cabang fungsi, dan cakram lingkaran sebagai unsur volume benda putar dibahas di Buku 13 Bab 2.

## B1/9A [Notasi] - 101 karakter

(h, k) untuk pusat; r > 0 untuk jari-jari; (x − h)² + (y − k)² = r² sebagai bentuk standar lingkaran.

## B1/9B [Cakupan] - 164 karakter

Bentuk umum x² + y² + Dx + Ey + F = 0; pengelompokan suku x dan suku y; penambahan konstanta pelengkap pada kedua ruas; pembacaan pusat dan jari-jari dari hasilnya.

## B1/9B [Contoh penerapan] - 118 karakter

x² + y² − 6x + 4y − 12 = 0 menjadi (x − 3)² + (y + 2)² = 12 + 9 + 4 = 25 sehingga pusatnya (3, −2) dan jari-jarinya 5.

## B1/9B [Notasi] - 114 karakter

Konstanta pelengkap (D/2)² dan (E/2)²; kedua ruas wajib menerima penambahan yang sama agar persamaan tetap setara.

## B1/9D [Notasi] - 130 karakter

(x − h)² = 4p(y − k) dan (y − k)² = 4p(x − h); p > 0 membuka ke atas atau ke kanan, sedangkan p < 0 membuka ke bawah atau ke kiri.

## B1/9E [Persamaan atau metode] - 188 karakter

Keluarkan koefisien pengali lebih dulu, lengkapi kuadrat di dalam kurung, kalikan kembali dengan koefisien itu, lalu pindahkan konstanta koreksi ke ruas berlawanan dengan tanda yang benar.

## B1/10A [Kedalaman] - 144 karakter

Pembacaan unsur dari persamaan dan penulisan persamaan dari unsur, disertai dua contoh lengkap untuk elips berpusat di titik asal dan di (h, k).

## B1/10A [Kesalahan umum] - 155 karakter

Mengambil penyebut pertama sebagai a² tanpa membandingkan besarnya; menulis puncak elips vertikal pada sumbu x; menganggap a atau b boleh bernilai negatif.

## B1/10A [Persamaan atau metode] - 182 karakter

Bandingkan persamaan dengan bentuk standar, tentukan penyebut yang lebih besar sebagai a², lalu tulis pusat serta puncak (h ± a, k) dan ujung minor (h, k ± b) untuk elips horizontal.

## B1/10B [Contoh penerapan] - 128 karakter

Elips x²/25 + y²/9 = 1 memberi c = √(25 − 9) = 4 sehingga fokusnya di (±4, 0) dan e = 4/5 = 0,8 yang menandai elips cukup pipih.

## B1/10C [Kedalaman] - 120 karakter

Kedua orientasi dibandingkan lewat contoh, termasuk pembacaan a dari suku positif dan penempatan fokus pada sumbu nyata.

## B1/10C [Keterkaitan] - 172 karakter

Bab 6 buku ini menyediakan faktorisasi selisih kuadrat yang mendasari bentuk hiperbola, dan cabang kurva yang mendekati garis bantu dianalisis perilakunya di Buku 06 Bab 7.

## B1/10C [Notasi] - 129 karakter

a untuk setengah panjang sumbu nyata; b untuk setengah panjang sumbu sekutu; c² = a² + b²; fokus hiperbola horizontal di (±c, 0).

## B1/10D [Notasi] - 142 karakter

y = ±(b/a)x untuk hiperbola berpusat di titik asal; y − k = ±(b/a)(x − h) untuk pusat (h, k); perbandingan b/a berperan sebagai kemiringannya.

## B1/10E [Tujuan] - 148 karakter

Pembaca dapat mendeteksi galat tertukarnya peran a² dan b² pada elips maupun hiperbola serta menjaga syarat keduanya positif saat membaca persamaan.

## B1/11C [Notasi] - 162 karakter

Setiap syarat dituliskan sebagai pertidaksamaan lalu diselesaikan; hasil akhirnya dinyatakan dengan notasi interval memakai ∪ atau sebagai ℝ tanpa titik tertentu.

## B1/11C [Persamaan atau metode] - 154 karakter

Daftarkan semua syarat, selesaikan masing-masing menjadi interval, lalu ambil irisannya; titik yang melanggar salah satu syarat dibuang dari domain akhir.

## B1/12A [Istilah dan definisi] - 203 karakter

Relasi dari A ke B adalah sebarang himpunan pasangan terurut dengan anggota pertama di A dan anggota kedua di B. Fungsi adalah relasi yang setiap anggota A muncul tepat satu kali sebagai anggota pertama.

## B1/12A [Kesalahan umum] - 162 karakter

Menganggap setiap persamaan yang dapat digambar merupakan fungsi; menolak relasi hanya karena grafiknya tidak mulus; menyimpulkan y² = x bukan relasi sama sekali.

## B1/13A [Kedalaman] - 118 karakter

Keempat operasi dikerjakan pada pasangan fungsi konkret disertai penentuan domain masing-masing dalam notasi interval.

## B1/13C [Asumsi dan batas] - 163 karakter

Penguraian tidak unik sehingga hasil berbeda tetap sah selama komposisinya memulihkan h; pemilihan diarahkan pada bentuk yang memudahkan perhitungan turunan nanti.

## B1/14A [Asumsi dan batas] - 133 karakter

Domain harus simetris terhadap titik asal; bila domainnya [0, ∞) maka pengujian tidak dapat dilakukan karena f(−x) tidak terdefinisi.

## B1/14A [Persamaan atau metode] - 167 karakter

Substitusikan −x ke aturan fungsi, sederhanakan, lalu bandingkan hasilnya dengan f(x) dan dengan −f(x); bila keduanya tidak cocok, fungsi tidak genap dan tidak ganjil.

## B1/14C [Notasi] - 135 karakter

Titik (x, y) dengan bayangan (−x, y) untuk fungsi genap dan bayangan (−x, −y) untuk fungsi ganjil; tabel nilai cukup diisi untuk x ≥ 0.

## B1/14E [Tujuan] - 160 karakter

Pembaca dapat membedakan −f(x) sebagai pencerminan terhadap sumbu x dari f(−x) sebagai pencerminan terhadap sumbu y serta menghindari galat pada uji keganjilan.

## B1/15B [Kedalaman] - 129 karakter

Definisi koordinat disertai pembacaan nilai pada empat sudut kuadran dan penjelasan tanda tiap fungsi berdasarkan letak titiknya.

## B1/15D [Persamaan atau metode] - 148 karakter

Tentukan sudut acuannya, evaluasi fungsi pada sudut acuan itu memakai nilai istimewa, lalu beri tanda sesuai kuadran tempat sisi akhir sudut berada.

## B1/16B [Asumsi dan batas] - 166 karakter

Ketiga bentuk setara tanpa syarat tambahan karena sinus dan kosinus terdefinisi untuk setiap x real, tetapi pemilihan bentuk memengaruhi kerumitan langkah berikutnya.

## B1/16B [Persamaan atau metode] - 155 karakter

Mulai dari cos 2x = cos²x − sin²x, ganti sin²x dengan 1 − cos²x untuk memperoleh 2cos²x − 1, atau ganti cos²x dengan 1 − sin²x untuk memperoleh 1 − 2sin²x.

## B1/16C [Istilah dan definisi] - 156 karakter

Identitas penurunan pangkat mengubah kuadrat fungsi trigonometri menjadi kombinasi fungsi bersudut ganda berpangkat satu sehingga pangkat ekspresinya turun.

## B1/16C [Kesalahan umum] - 152 karakter

Menukar tanda pada cos²x menjadi (1 − cos 2x)/2; melupakan pembagian seluruh suku dengan 2; berhenti pada pangkat dua ketika soal meminta pangkat empat.

## B1/16D [Notasi] - 129 karakter

sin(a + b) dan cos(a + b) dengan a, b ∈ ℝ; bentuk 2 sin a cos b = sin(a + b) + sin(a − b) sebagai identitas hasil kali ke jumlah.

## B1/17B [Cakupan] - 182 karakter

Bentuk (1 + 1/n)ⁿ yang mendekati e; nilai e ≈ 2,71828; makna pertumbuhan berkesinambungan; perbandingan majemuk diskret dengan majemuk kontinu; alasan e menjadi basis alami kalkulus.

## B1/17B [Kesalahan umum] - 163 karakter

Menyebut e bernilai tepat 2,718 sehingga perhitungan lanjutan melenceng; mengira (1 + 1/n)ⁿ tumbuh tanpa batas; menukar eˣ dengan 10ˣ pada model pertumbuhan alami.

## B1/17C [Kesalahan umum] - 122 karakter

Menulis ln(x + y) = ln x + ln y; menganggap domain ln x seluruh ℝ; menyimpulkan e^(ln x) = x berlaku juga untuk x negatif.

## B1/17D [Keterkaitan] - 155 karakter

Bab 4 buku ini menyediakan hukum pangkat yang menjadi sumber sifat logaritma, dan bentuk ln|x| muncul kembali sebagai hasil integrasi 1/x di Buku 09 Bab 4.

## B1/17D [Notasi] - 142 karakter

log_b x dengan b > 0 dan b ≠ 1; lambang log x tanpa basis sering berarti basis 10; ln untuk basis e; syarat x > 0 berlaku pada seluruh bentuk.

## B1/18C [Istilah dan definisi] - 162 karakter

Fungsi lantai ⌊x⌋ memetakan x ke bilangan bulat terbesar yang tidak lebih dari x. Fungsi atap ⌈x⌉ memetakan x ke bilangan bulat terkecil yang tidak kurang dari x.

## B1/18D [Kedalaman] - 127 karakter

Dua contoh penulisan ulang lengkap dengan penentuan titik percabangan serta evaluasi pada tiga masukan di kedua sisi titik itu.

## B1/19B [Kedalaman] - 102 karakter

Algoritma empat langkah pada tiga fungsi berbeda, masing-masing ditutup verifikasi komposisi dua arah.

## B1/19B [Notasi] - 127 karakter

f⁻¹(x) sebagai lambang invers; verifikasi f⁻¹(f(x)) = x dan f(f⁻¹(x)) = x; domain serta range dinyatakan dalam notasi interval.

## B1/19D [Asumsi dan batas] - 165 karakter

Nilai invers selalu berada di dalam interval cabang utama; solusi lain dari persamaan trigonometri yang sama bukan nilai arcsin dan harus dinyatakan secara terpisah.

## B1/19D [Kedalaman] - 143 karakter

Pernyataan interval cabang utama disertai alasan pemilihannya, lalu evaluasi tiga nilai eksak; penurunan sifat invers tidak dikerjakan di sini.

## B1/19E [Cakupan] - 169 karakter

Makna f⁻¹(x) sebagai invers dan 1/f(x) sebagai resiprokal; contoh pada f(x) = 2x; kasus kebetulan berimpit pada f(x) = 1/x; penulisan notasi yang menghindari ambiguitas.

## B1/20B [Cakupan] - 208 karakter

Akar multiplisitas ganjil yang memotong sumbu x; akar multiplisitas genap yang menyinggung dan tidak berganti tanda; pengaruh besar multiplisitas terhadap kedataran kurva; verifikasi lewat nilai uji dua sisi.

## B1/20B [Keterkaitan] - 166 karakter

Bab 3 buku ini menyediakan teknik tabel tanda yang menjadi dasar penjelasan tersebut, dan kedataran kurva di sekitar akar dikonfirmasi lewat turunan di Buku 06 Bab 4.

## B1/20E [Istilah dan definisi] - 182 karakter

Akar real adalah akar bernilai bilangan real yang menghasilkan titik potong dengan sumbu x. Kekurangan akar real diisi oleh pasangan akar kompleks konjugat yang tidak memotong sumbu.

## B1/21A [Persamaan atau metode] - 153 karakter

Faktorkan pembilang dan penyebut, cari faktor yang sama, lalu catat nilai x yang membuatnya nol sebagai calon absis lubang sebelum faktor itu dibatalkan.

## B1/21B [Contoh penerapan] - 155 karakter

Untuk f(x) = (x² − x − 6)/(x − 3) = ((x − 3)(x + 2))/(x − 3) = x + 2 dengan x ≠ 3, lubangnya terletak di (3, 5) karena substitusi x = 3 ke x + 2 memberi 5.

## B1/21C [Asumsi dan batas] - 176 karakter

Klasifikasi ini tidak menentukan perilaku grafik di sekitar titik yang tidak dapat disederhanakan; perilaku tersebut memerlukan analisis limit yang menjadi milik Buku 06 Bab 6.

## B1/21C [Istilah dan definisi] - 232 karakter

Titik lubang muncul bila pembilang dan penyebut sama-sama nol sehingga bentuk sederhananya terdefinisi. Titik penyebut nol tanpa faktor sekutu muncul bila hanya penyebut yang nol sehingga bentuk sederhananya tetap tidak terdefinisi.

## B1/21C [Kesalahan umum] - 148 karakter

Menyebut setiap titik pengecualian domain sebagai lubang; membatalkan faktor yang bukan sekutu; mengira bentuk a/0 dapat disederhanakan menjadi nol.

## B1/21D [Asumsi dan batas] - 160 karakter

Domain bentuk sederhana boleh lebih lebar secara aljabar, tetapi fungsi hasil penyederhanaan hanya setara dengan fungsi asal pada domain asal yang lebih sempit.

## B1/21D [Istilah dan definisi] - 202 karakter

Domain fungsi asal adalah himpunan nilai yang membuat penyebut asal tidak bernilai nol. Domain bentuk sederhana sering lebih lebar karena faktor sekutu sudah hilang sehingga selisihnya wajib dinyatakan.

## B1/21E [Istilah dan definisi] - 171 karakter

Dua fungsi identik bila domain dan aturannya sama pada setiap anggota domain. Penyederhanaan yang menghilangkan faktor sekutu mengubah domain sehingga identitas itu gugur.

## B1/21E [Keterkaitan] - 192 karakter

Bab 7 buku ini menetapkan syarat yang menyertai pembatalan faktor, Bab 11 memberi definisi kesamaan fungsi yang dilanggar, dan diskontinuitas terhapuskan ini diklasifikasikan di Buku 03 Bab 9.

## B1/21E [Tujuan] - 181 karakter

Pembaca dapat menunjukkan bahwa fungsi hasil penyederhanaan tidak identik dengan fungsi aslinya karena selisih domain, serta membiasakan penulisan syarat pada setiap penyederhanaan.

## B1/22A [Cakupan] - 177 karakter

Bentuk x = f(t) dan y = g(t); domain parameter; arah grafik dari nilai t yang menaik; contoh garis dan parabola parametrik; perbedaan grafik parametrik dari grafik fungsi biasa.

## B1/22B [Istilah dan definisi] - 198 karakter

Eliminasi parameter adalah penghapusan peubah t dari dua persamaan koordinat sehingga diperoleh satu persamaan dalam x dan y. Syarat wilayah adalah batasan pada x atau y yang diwarisi dari domain t.

## B1/22B [Tujuan] - 160 karakter

Pembaca dapat mengeliminasi parameter untuk memperoleh persamaan Kartesius sebuah kurva serta mempertahankan syarat wilayah yang diwarisi dari domain parameter.

## B1/22C [Kedalaman] - 155 karakter

Empat contoh konversi dua arah dengan penyederhanaan akhir, disertai penjelasan mengapa sebuah persamaan dapat tampak lebih rumit di satu sistem koordinat.

## B1/22E [Contoh penerapan] - 164 karakter

Kurva x = t² dan y = t³ dengan t ∈ [−1, 1] memberi y² = x³, tetapi bentuk itu juga memuat titik (4, 8) yang tidak pernah dibangkitkan karena x terbatas pada [0, 1].

## B1/22E [Istilah dan definisi] - 194 karakter

Pelebaran domain adalah keadaan ketika bentuk hasil eliminasi memuat titik yang tidak pernah dibangkitkan parameter. Titik dengan r negatif terletak pada arah berlawanan dari sudut θ sejauh |r|.

## B1/23A [Persamaan atau metode] - 167 karakter

Hitung nilai fungsi pada kedua ujung interval, kurangkan untuk memperoleh Δy, bagi dengan Δx, lalu tafsirkan hasilnya sebagai kemiringan garis sekan pada interval itu.

## B1/23B [Asumsi dan batas] - 162 karakter

Bentuk ini hanya berlaku untuk h ≠ 0 karena nilainya pada h = 0 tidak terdefinisi sehingga penyederhanaan harus mempertahankan syarat itu sampai langkah terakhir.

## B1/23C [Cakupan] - 165 karakter

Penyamaan penyebut untuk fungsi rasional; pengeluaran faktor h pada pembilang; perkalian konjugat untuk fungsi akar; penyederhanaan hasil akhir beserta syarat h ≠ 0.

## B1/23C [Keterkaitan] - 191 karakter

Bab 4 buku ini menyediakan teknik konjugat yang dipakai di sini, Bab 7 melatih penyamaan penyebut untuk fungsi rasional, dan bentuk sederhana ini menjadi turunan fungsi akar di Buku 04 Bab 2.

## B1/23D [Keterkaitan] - 169 karakter

Bab 24 buku ini memakai model fungsi yang sama untuk menyusun besaran dari kendala fisis, dan laju sesaat sebagai nilai batas hasil bagi ini ditetapkan di Buku 04 Bab 1.

## B1/23D [Notasi] - 139 karakter

h untuk lebar interval; Δs/Δt untuk laju perubahan jarak terhadap waktu; hasil bagi dituliskan bersama satuannya, misalnya meter per detik.

## B1/24A [Asumsi dan batas] - 144 karakter

Model dibatasi pada satu peubah bebas; bila soal memberi dua peubah bebas tanpa kendala tambahan, formulasi satu peubah tidak mungkin dilakukan.

## B1/24B [Istilah dan definisi] - 178 karakter

Kendala adalah hubungan tambahan yang diberikan soal sehingga peubah terikat dapat dinyatakan melalui peubah bebas. Eliminasi adalah substitusi hubungan itu ke dalam relasi awal.

## B1/24B [Persamaan atau metode] - 168 karakter

Selesaikan kendala terhadap peubah terikat, substitusikan ke relasi sasaran, lalu sederhanakan sehingga diperoleh fungsi satu peubah berbentuk polinomial atau rasional.

## B1/24C [Cakupan] - 192 karakter

Syarat besaran panjang dan waktu yang tidak negatif; syarat penyebut tidak nol pada model rasional; batas atas dari kendala bahan atau kapasitas; penulisan domain beserta alasan tiap ujungnya.

## B1/24C [Keterkaitan] - 208 karakter

Bab 2 buku ini menyediakan penyelesaian pertidaksamaan yang menghasilkan interval domain, Bab 11 menetapkan domain alami sebagai pembandingnya, dan optimasi pada interval tertutup dikerjakan di Buku 05 Bab 4.

## B1/24C [Persamaan atau metode] - 172 karakter

Daftarkan seluruh syarat fisis dan syarat aljabar, selesaikan masing-masing menjadi interval, lalu ambil irisannya sebagai domain model dan nyatakan alasan setiap ujungnya.

## B1/24E [Istilah dan definisi] - 177 karakter

Domain aljabar adalah himpunan nilai yang membuat ungkapan fungsi terdefinisi. Bangun degenerasi adalah bangun yang salah satu ukurannya nol sehingga luas atau volumenya hilang.

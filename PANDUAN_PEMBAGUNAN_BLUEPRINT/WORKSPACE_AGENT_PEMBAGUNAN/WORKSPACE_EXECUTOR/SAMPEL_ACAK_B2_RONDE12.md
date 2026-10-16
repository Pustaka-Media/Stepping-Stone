# SAMPEL ACAK 10 PERSEN FIELD BUKU 02 - RONDE 12

Dibangun oleh `buat_sampel_acak.py` (amar A-11 laporan audit enam lensa ronde 12).
Sampel ini untuk spot-check Q8 Auditor; isi field disalin apa adanya dari spec
produksi supaya yang diuji adalah teks yang sesungguhnya terpakai.

- Sumber populasi : `calc_b2.json`
- Populasi        : 150 field Brief TERISI pada 3 bab
- Benih           : 20261018 (ditetapkan dari tanggal, bukan dari jam)
- Jumlah terpilih : 15 field = round(150 x 10/100)
- Cara mengulang  : `python3 buat_sampel_acak.py 2 20261018`
- Catatan         : bab terisi 0, bab kosong 22, subbab terisi 0, subbab kosong 110

Sebaran sampel per bab: Bab 1 = 4, Bab 2 = 5, Bab 3 = 6

## B2/1B [Asumsi dan batas] - 230 karakter

Aturan yang digambar berlaku untuk setiap masukan pada selang yang dipilih sehingga penyambungan titik dapat dipertanggungjawabkan, dan cara membaca kedudukan titik pada bidang tidak dibahas di sini karena tuntas di: Buku 01 Bab 8

## B2/1B [Notasi] - 225 karakter

himpunan titik ditulis sebagai daftar pasangan (x, f(x)), kurva ditulis sebagai himpunan seluruh pasangan dengan x berjalan pada sebuah selang, dan penyambungan titik dinyatakan dengan menulis selang tempat aturan itu berlaku

## B2/1C [Keterkaitan] - 186 karakter

Bentuk kurva yang dibaca di sini digambar lebih dulu lewat alur pada Subbab B di bab ini, sedangkan perilaku akar, multiplisitas, dan ujung kurva secara aljabar digarap di Buku 01 Bab 20

## B2/1E [Contoh penerapan] - 435 karakter

Contoh pertama memeriksa garis tegak di masukan 3 yang memuat titik (3, −1), (3, 0), dan (3, 5) sehingga satu masukan memiliki tiga keluaran berbeda dan kegagalannya berlaku di setiap titik kurva; contoh kedua membandingkannya dengan lingkaran x² + y² = 4 untuk x pada selang [−2; 2] yang kegagalannya hanya terjadi di kedudukan mendatar yang memotong lingkaran di dua titik, misalnya di x = 1 dengan y = 1,73205081 dan y = −1,73205081

## B2/2A [Asumsi dan batas] - 204 karakter

Kisi pada sumbu dianggap berjarak sama sehingga satu skala berlaku untuk seluruh sumbu, dan pengertian bilangan serta kedudukannya pada garis bilangan tidak dibahas di sini karena tuntas di: Buku 01 Bab 1

## B2/2A [Cakupan] - 224 karakter

Pengertian skala sebagai nilai satu bagian kisi, cara menghitungnya dari dua tanda dan banyaknya bagian di antaranya, skala yang berbeda pada sumbu masukan dan sumbu keluaran, dan pemeriksaan ulang skala yang sudah diperoleh

## B2/2B [Keterkaitan] - 199 karakter

Skala yang menjadi dasar perkiraan ini ditentukan pada Subbab A di bab ini, sedangkan hasil bagi beda hingga yang menjadi ukuran laju perubahan rata-rata antara dua titik dijelaskan di Buku 01 Bab 23

## B2/2B [Persamaan atau metode] - 449 karakter

pertama tentukan skala sumbunya lebih dulu, lalu cari dua tanda terdekat yang mengapit titik yang akan dibaca, kemudian perkirakan kedudukan titik itu sebagai pecahan dari jarak antara kedua tanda, selanjutnya hitung nilai perkiraannya sebagai tanda bawah ditambah pecahan itu dikalikan skala, dan uji ulang dengan membandingkan hasilnya terhadap nilai hitungan bila aturannya diketahui sehingga galatnya = nilai perkiraan dikurangi nilai sebenarnya

## B2/2D [Notasi] - 206 karakter

batas ketelitian dinyatakan sebagai setengah skala kisi, galat baca ditulis sebagai selisih nilai terbaca dan nilai sebenarnya, dan tuntutan ketelitian dinyatakan dengan banyaknya angka desimal yang diminta

## B2/3B [Contoh penerapan] - 374 karakter

Contoh pertama membaca kurva f(x) = x² − 1 untuk x pada selang [−2; 2] yang titik terendahnya (0, −1) dan titik tertingginya (−2, 3) serta (2, 3) sehingga range-nya [−1; 3]; contoh kedua memperlihatkan bahwa domain dan range tidak harus sama dengan membaca kurva yang sama yang domainnya [−2; 2] sedangkan range-nya [−1; 3] walaupun kedua selang itu berasal dari satu gambar

## B2/3C [Kesalahan umum] - 299 karakter

memakai kurung siku untuk setiap ujung karena lebih mudah ditulis tanpa memeriksa keanggotaannya; menganggap sebuah selang buka dan sebuah selang tutup menyatakan hal yang sama karena panjang keduanya sama; memeriksa keanggotaan ujung pada satu selang saja lalu menyalin hasilnya ke selang yang lain

## B2/3D [Kesalahan umum] - 315 karakter

menyatakan range sebagai seluruh bilangan di antara dua ujung tanpa memeriksa apakah ada celah di antaranya; menyebut sebuah nilai tidak tercapai tanpa mencoba mencari masukan yang menghasilkannya; mengira celah pada sebuah gambar selalu berarti celah pada fungsinya padahal gambar itu mungkin terpotong tepi kertas

## B2/3D [Keterkaitan] - 177 karakter

Range yang di dalamnya dicari celah ini dibaca pada Subbab B di bab ini, sedangkan domain sebuah pecahan aljabar beserta syarat penyebutnya tidak nol dijelaskan di Buku 01 Bab 7

## B2/3D [Tujuan] - 188 karakter

Menjelaskan mengapa sebagian nilai tidak tercapai oleh sebuah fungsi dengan menunjuk alasan geometrinya, sehingga pembaca tidak menyangka setiap nilai di dalam sebuah rentang pasti dicapai

## B2/3E [Contoh penerapan] - 423 karakter

Contoh pertama membaca kurva f(x) = √(x² − 4) yang memiliki dua cabang sehingga domainnya x ≤ −2 atau x ≥ 2 dengan nilai 0 di x = 2, nilai 0 di x = −2, dan nilai 2,23606798 di x = 3 maupun di x = −3; contoh kedua memeriksa satu titik di dalam tiap cabang untuk domain yang sama dengan menghitung f(2,5) = 1,5 pada cabang kanan dan memastikan cabang kiri memberi nilai yang sama di x = −2,5 sehingga range-nya dimulai dari 0

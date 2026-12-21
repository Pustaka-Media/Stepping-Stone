<h1>Ukuran Pemusatan dan Penyebaran Data</h1>

<p>Cetak biru ini merancang buku <strong>Ukuran Pemusatan dan Penyebaran Data</strong> (Buku 02, Cabang 11. Statistika, Rumpun 01. Statistika Deskriptif dan Penalaran Data). Buku ini membahas secara sistematis ukuran pemusatan (rata-rata tunggal, berkelompok, berbobot, terpangkas, median, modus), ukuran letak (kuartil, persentil, ringkasan lima angka), ukuran penyebaran (rentang, IQR, simpangan kuartil, varians, simpangan baku), ukuran penyebaran relatif (CV, QCD, skor-z), pemilihan ukuran yang tepat, pengaruh pencilan, daftar kesalahan umum, latihan terpadu, serta kajian kasus gaji karyawan.</p>
<p><strong>Posisi dan batas antar-buku:</strong> Konsep dasar jenis data, pengumpulan data, dan tabel frekuensi awal berada pada Buku 01. Visualisasi eksploratif (histogram, boxplot, diagram sebar, dan aturan deteksi pencilan grafis) berada pada Buku 03. Pendugaan parameter populasi dan uji hipotesis berada pada Rumpun 03 dan Rumpun 04, sedangkan teori variabel acak berada pada cabang Probabilitas.</p>

<h2>Daftar Bab Buku 02</h2>
<ol>
<li>Bab 1: Gagasan ukuran pemusatan (6 subbab)</li>
<li>Bab 2: Rata-rata data tunggal (5 subbab)</li>
<li>Bab 3: Rata-rata data berkelompok (5 subbab)</li>
<li>Bab 4: Median data tunggal dan berkelompok (6 subbab)</li>
<li>Bab 5: Modus data tunggal dan berkelompok (5 subbab)</li>
<li>Bab 6: Kuartil dan persentil (5 subbab)</li>
<li>Bab 7: Rentang dan rentang antarkuartil (6 subbab)</li>
<li>Bab 8: Varians dan simpangan baku (5 subbab)</li>
<li>Bab 9: Ukuran penyebaran relatif (5 subbab)</li>
<li>Bab 10: Memilih ukuran yang tepat (6 subbab)</li>
<li>Bab 11: Pengaruh pencilan pada ukuran (5 subbab)</li>
<li>Bab 12: Kesalahan umum ukuran deskriptif (5 subbab)</li>
<li>Bab 13: Latihan pemusatan (6 subbab)</li>
<li>Bab 14: Latihan penyebaran (5 subbab)</li>
<li>Bab 15: Soal cerita nilai ujian dua kelas (5 subbab)</li>
<li>Bab 16: Menaksir keragaman data (6 subbab)</li>
<li>Bab 17: Tabel ukuran dan pemakaiannya (5 subbab)</li>
<li>Bab 18: Kajian kasus gaji karyawan satu divisi (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Gagasan ukuran pemusatan</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memosisikan ukuran pemusatan sebagai ringkasan satu angka yang mewakili lokasi khas sebuah gugus data kuantitatif maupun kategorik, sekaligus menekankan mengapa lokasi selalu harus dibaca bersama penyebarannya.</p>

  <details>
  <summary><h3>A. Satu angka wakil data sebagai ringkasan lokasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan fungsi statistik lokasi dalam meringkas gugus data mentah menjadi satu bilangan representatif tanpa menyembunyikan informasi penting.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep pusat sebaran pada himpunan pengamatan x_1, ..., x_n</li>
    <li>Perbedaan makna rata-rata, median, dan modus sebagai wakil data</li>
    <li>Peran satuan asli dan konteks pengukuran dalam menafsirkan pusat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran pemusatan (measure of center) adalah bilangan tunggal yang menggambarkan posisi khas gugus data {x_1, x_2, ..., x_n}. Tiga ukuran klasik yang dibahas adalah rata-rata hitung (x̄), median (Me), dan modus (Mo).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penentuan awal: (1) identifikasi skala pengukuran (nominal, ordinal, interval, rasio); (2) urutkan data jika kuantitatif; (3) pilih kandidat wakil lokasi sesuai bentuk sebaran; (4) laporkan beserta jumlah pengamatan n dan satuannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada waktu tunggu loket [4, 6, 6, 8, 10, 12, 24] menit (n = 7), rata-ratanya 10,0 menit, median 8,0 menit, dan modus 6,0 menit. Latihan: tentukan tiga ukuran wakil untuk data [5, 5, 7, 9, 14] menit.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan lokasi sampel secara deskriptif; inferensi parameter populasi μ dibahas pada Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan konseptual untuk Bab 2 hingga Bab 5 dan Bab 10. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu angka pemusatan sudah menceritakan seluruh bentuk data tanpa melaporkan keragaman atau pencilan.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan skala pengukuran dengan pilihan ukuran pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan ukuran pemusatan yang sah secara matematis berdasarkan skala nominal, ordinal, interval, dan rasio.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan aritmetika pada data nominal dan ordinal</li>
    <li>Modus untuk kategori, median untuk peringkat, rata-rata untuk interval/rasio</li>
    <li>Dampak pengodean angka sembarang pada survei Likert</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala nominal hanya membedakan kategori, skala ordinal memuat urutan tanpa jarak seragam, skala interval memiliki selisih bermakna tanpa nol mutlak, dan skala rasio memiliki nol mutlak sehingga perbandingan kelipatan sah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan pemilihan: Nominal → hanya modus; Ordinal → modus atau median; Interval/Rasio simetris → rata-rata, median, atau modus; Interval/Rasio miring → utamakan median.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kode program studi (1=Matematika, 2=Fisika, 3=Kimia) untuk 40 mahasiswa menghasilkan frekuensi [18, 12, 10]: nilai wakil sah adalah modus = Matematika, bukan rata-rata 1,80. Latihan: pilih ukuran pusat untuk tingkat kepuasan (Sangat Puas, Puas, Cukup, Kurang).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas uji hipotesis nonparametrik untuk data ordinal (wilayah Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari Bab 12A tentang kekeliruan merata-ratakan data berperingkat. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata aritmetika dari nomor kode kategori atau peringkat yang jaraknya belum tentu setara.</p>

  </details>

  <details>
  <summary><h3>C. Intuisi titik keseimbangan lawan titik tengah urutan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan interpretasi fisik rata-rata sebagai titik tumpu timbangan dari median sebagai pemisah separuh jumlah pengamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata sebagai pusat massa dari beban bernilai sama</li>
    <li>Median sebagai titik pembagi 50% bawah dan 50% atas</li>
    <li>Penyebab bergesernya titik tumpu ketika satu titik ditarik jauh</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pusat massa memenuhi Σ(x_i − x̄) = 0, sehingga setiap pengamatan memberi momen sebesar jarak bertanda (x_i − x̄). Median memenuhi minimal 50% data ≤ Me dan minimal 50% data ≥ Me.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa keseimbangan dengan menghitung jumlah simpangan positif dan negatif terhadap x̄, lalu bandingkan dengan banyaknya titik di kiri dan di kanan Me.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk [4, 6, 6, 8, 10, 12, 24] dengan x̄ = 10: simpangan negatif berjumlah (−6)+(−4)+(−4)+(−2) = −16 dan simpangan positif berjumlah 0+2+14 = +16 (seimbang). Titik 24 sendiri menyumbang +14. Latihan: ubah 24 menjadi 10 dan periksa ulang keseimbangan serta median.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan intuisi mekanis terbatas pada satu dimensi data tanpa bobot berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi ketahanan median terhadap pencilan di Bab 11. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira 50% data selalu berada di bawah rata-rata hitung pada sebaran miring.</p>

  </details>

  <details>
  <summary><h3>D. Simetri, kemencengan, dan posisi relatif x̄, Me, Mo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan urutan relatif rata-rata, median, dan modus untuk membaca indikasi awal kemencengan suatu sebaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pola x̄ ≈ Me ≈ Mo pada sebaran simetris unimodal</li>
    <li>Pola Mo < Me < x̄ pada sebaran menceng kanan</li>
    <li>Pola x̄ < Me < Mo pada sebaran menceng kiri</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemencengan (skewness) menggambarkan ketidaksimetrian ekor sebaran. Pada ekor kanan panjang, nilai ekstrem besar menarik x̄ lebih jauh ke kanan dibandingkan Me dan Mo.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selisih (x̄ − Me) terhadap simpangan baku atau rentang data untuk menilai apakah arah tarikannya nyata secara deskriptif, bukan kebetulan pembulatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada waktu tunggu [4, 6, 6, 8, 10, 12, 24], diperoleh Mo = 6 < Me = 8 < x̄ = 10, menandakan ekor kanan (menceng positif). Latihan: susun satu gugus data 7 angka yang menceng kiri sehingga x̄ < Me < Mo.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagnosis visual rinci menggunakan histogram dan boxplot dibahas mendalam di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran pemusatan Buku 02 dengan eksplorasi bentuk sebaran Buku 03. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap aturan urutan Mo < Me < x̄ berlaku mutlak pada semua sebaran bimodal atau diskrit kecil tanpa melihat grafiknya.</p>

  </details>

  <details>
  <summary><h3>E. Latihan cepat membandingkan tiga ukuran pusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan dan interpretasi awal x̄, Me, dan Mo pada dua gugus data kecil dengan kondisi bentuk berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan langsung pada data simetris kecil</li>
    <li>Perhitungan ulang setelah penambahan satu nilai ekstrem</li>
    <li>Menuliskan kalimat kesimpulan deskriptif yang lengkap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan pemusatan yang lengkap memuat nilai numerik, satuan, ukuran sampel n, dan keterangan singkat mengapa suatu ukuran dipilih sebagai wakil utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung n, jumlah Σx_i, urutkan data, tentukan x̄ = Σx_i / n, Me, dan Mo, lalu tulis satu kalimat perbandingan posisi ketiganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas P memiliki skor [70, 72, 74, 76, 78]: x̄ = Me = 74 (simetris, tanpa modus tunggal). Kelas Q memiliki skor [70, 72, 74, 76, 98]: x̄ = 78 dan Me = 74 (rata-rata naik 4 poin hanya karena satu skor 98). Latihan: hitung ulang jika skor 98 berubah menjadi 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum menggunakan rumus varians atau IQR untuk mengukur lebar sebaran.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan pengantar sebelum perhitungan sistematis Bab 2 hingga Bab 5. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis hasil akhir tanpa satuan atau melaporkan tidak ada modus sebagai modus bernilai nol.</p>

  </details>

  <details>
  <summary><h3>F. Mengapa lokasi wajib disertai ukuran penyebaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan melalui contoh kontras bahwa dua gugus data dengan lokasi identik dapat memiliki profil risiko dan keragaman yang jauh berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ilustrasi dua gugus data dengan x̄ dan Me sama tetapi lebar berbeda</li>
    <li>Keterkaitan keandalan rata-rata dengan keragaman di sekitarnya</li>
    <li>Pengantar istilah rentang, IQR, dan simpangan baku</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyebaran (spread atau variability) mengukur sejauh mana pengamatan terpencar di sekitar pusat sebaran. Nilai pemusatan yang sama tidak menjamin tingkat konsistensi yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan pasangan (lokasi, penyebaran) secara berdampingan: misal (x̄, s) untuk data simetris atau (Me, IQR) untuk data miring.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim A [49, 50, 50, 51] dan Tim B [20, 40, 60, 80] sama-sama memiliki x̄ = 50 dan Me = 50, tetapi rentang Tim A hanya 2 sedangkan rentang Tim B adalah 60. Latihan: buat dua himpunan 5 bilangan bulat dengan x̄ = 12 yang satu sangat rapat dan satu sangat lebar.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail rumus penyebaran diuraikan mulai Bab 7 hingga Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani paruh pertama buku (Bab 1–6) ke paruh kedua (Bab 7–11). Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai dua layanan atau dua kelas memiliki performa setara hanya karena rata-ratanya sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Rata-rata data tunggal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas definisi, perhitungan, sifat linearitas, serta rata-rata berbobot dan rata-rata terpangkas pada data tunggal tak berkelompok.</p>

  <details>
  <summary><h3>A. Rata-rata hitung sampel dan notasi sigma</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata aritmetika data tunggal dengan notasi penjumlahan sigma yang baku dan presisi pembulatan tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi x̄ = (1/n) Σ_{i=1}^n x_i</li>
    <li>Penggunaan notasi n untuk sampel dan N untuk populasi</li>
    <li>Aturan menyimpan presisi antara sebelum pembulatan akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk data sampel x_1, x_2, ..., x_n, rata-rata hitung didefinisikan sebagai x̄ = (Σ_{i=1}^n x_i) / n. Untuk populasi berhingga berukuran N, notasinya adalah μ = (Σ_{i=1}^N x_i) / N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan tidak ada data kosong yang disalahtafsirkan sebagai nol; (2) hitung Σx_i; (3) bagi dengan n; (4) bulatkan 1 desimal lebih halus daripada data asli bila perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suhu siang (derajat C) selama 6 hari adalah [30, 31, 32, 32, 33, 34]. Jumlah Σx_i = 192, sehingga x̄ = 192 / 6 = 32,0 °C. Latihan: hitung rata-rata dari [18, 21, 22, 24, 25, 28, 30] dengan dua desimal.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus data tunggal tak berkelompok dengan bobot seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar rata-rata data berkelompok di Bab 3 dan varians di Bab 8. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi jumlah data dengan nilai maksimum atau memasukkan sel kosong sebagai angka 0.</p>

  </details>

  <details>
  <summary><h3>B. Sifat jumlah simpangan nol dan pergeseran skala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan serta memakai sifat Σ(x_i − x̄) = 0 dan transformasi linear y_i = a·x_i + b pada rata-rata hitung.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi aljabar Σ(x_i − x̄) = 0</li>
    <li>Efek penjumlahan konstanta b terhadap rata-rata</li>
    <li>Efek perkalian konstanta a (konversi satuan) terhadap rata-rata</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika setiap pengamatan diubah melalui transformasi linear y_i = a·x_i + b dengan a, b konstanta real, maka rata-rata barunya memenuhi ȳ = a·x̄ + b.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk menghemat hitung manual, pilih titik acuan c dekat pusat data, hitung simpangan d_i = x_i − c, lalu peroleh x̄ = c + (Σd_i)/n.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data [102, 105, 107, 108, 113], pilih c = 107 sehingga d = [−5, −2, 0, +1, +6] dan Σd_i = 0, maka x̄ = 107 + 0/5 = 107,0. Jika dikonversi via y = 2x + 10, maka ȳ = 2(107) + 10 = 224,0. Latihan: konversikan x̄ = 32,0 °C ke skala Fahrenheit F = 1,8C + 32.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk transformasi nonlinear seperti logaritma atau kuadrat (ȳ ≠ f(x̄) secara umum).</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah pemahaman pembakuan skor-z dan perbandingan satuan di Bab 9. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka rata-rata dari √x_i sama dengan akar dari rata-rata x_i.</p>

  </details>

  <details>
  <summary><h3>C. Rata-rata berbobot dan rata-rata gabungan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata berbobot ketika tiap nilai memiliki kepentingan w_i berbeda serta menggabungkan rata-rata beberapa subkelompok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus x̄_w = (Σ w_i x_i) / (Σ w_i)</li>
    <li>Rata-rata gabungan dari k kelompok berukuran n_j</li>
    <li>Aplikasi pada IPK, nilai akhir kuliah, dan indeks sederhana</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata berbobot memberikan kontribusi w_i ≥ 0 (dengan Σw_i > 0) pada masing-masing nilai x_i: x̄_w = (Σ w_i x_i) / (Σ w_i). Rata-rata gabungan adalah kasus khusus dengan w_j = n_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh bobot berada pada skala konsisten (misal persen atau SKS). Jumlahkan hasil kali w_i·x_i, lalu bagi dengan total bobot Σw_i.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas P (n_1 = 20, x̄_1 = 70) digabung dengan Kelas Q (n_2 = 30, x̄_2 = 80). Rata-rata gabungan = (20·70 + 30·80)/(20+30) = (1400+2400)/50 = 76,0 (bukan 75,0). Latihan: hitung nilai akhir dengan bobot Tugas 20% (85), UTS 35% (72), UAS 45% (80).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya untuk penggabungan kelompok saling lepas tanpa pengamatan ganda.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah jebakan rata-rata dari rata-rata yang dibahas ulang di Bab 12 dan menjadi bentuk dasar Bab 3. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan dua rata-rata kelompok secara langsung padahal ukuran kelompok n_1 dan n_2 berbeda.</p>

  </details>

  <details>
  <summary><h3>D. Pengantar rata-rata terpangkas (trimmed mean)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata terpangkas p% untuk meredam pengaruh nilai ekstrem pada kedua ujung sebaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah pemangkasan k pengamatan teratas dan terbawah</li>
    <li>Perbandingan ketahanan rata-rata biasa, terpangkas, dan median</li>
    <li>Pemilihan persentase pangkas umum 5% atau 10%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata terpangkas p% menghapus k = ⌊(p/100)·n⌋ pengamatan terkecil dan k pengamatan terbesar dari data terurut, lalu merata-ratakan sisa n − 2k pengamatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data menaik, hitung k, pangkas k data di kiri dan k data di kanan, kemudian hitung rata-rata dari elemen tengah yang tersisa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data gaji (juta Rp) n = 10: [5,2; 5,5; 5,8; 6,0; 6,2; 6,5; 6,8; 7,0; 7,5; 32,0], x̄ biasa = 8,85 juta. Dengan pangkas 10% (k = 1), hapus 5,2 dan 32,0: sisa 8 data berjumlah 51,3, sehingga x̄_10% = 51,3/8 = 6,41 juta (mendekati median 6,35 juta). Latihan: hitung rata-rata terpangkas 20% untuk gugus data yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya digunakan sebagai pembanding deskriptif; tidak membahas estimator-M robust tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan rata-rata dengan analisis pencilan Bab 11. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Tukey (1977, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus nilai ekstrem hanya dari satu sisi (misalnya sisi kanan saja) sehingga menimbulkan bias ke kiri.</p>

  </details>

  <details>
  <summary><h3>E. Verifikasi kewajaran dan pencatatan hasil rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konsistensi hasil hitung rata-rata melalui batas min–maks, pengecekan Σ(x_i − x̄) = 0, dan pelaporan ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji rentang wajib min(x) ≤ x̄ ≤ max(x)</li>
    <li>Pengujian balik n·x̄ ≈ Σx_i</li>
    <li>Format catatan n, Σx_i, x̄, dan satuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap rata-rata hitung valid harus memenuhi sifat ketertutupan min(x_i) ≤ x̄ ≤ max(x_i) serta persamaan cek Σx_i = n·x̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menghitung, periksa apakah x̄ masuk di antara nilai terkecil dan terbesar, lalu kalikan balik n·x̄ untuk mendeteksi salah ketik digit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang mahasiswa melaporkan rata-rata nilai [62, 68, 70, 74, 81] adalah 85,0, uji batas langsung menolak karena 85,0 > 81. Nilai benar adalah 355/5 = 71,0. Latihan: audit tiga hasil rata-rata buatan teman menggunakan uji min–maks dan Σd_i = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Cek aritmetika deskriptif sederhana tanpa perangkat lunak statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kebiasaan kendali mutu untuk seluruh latihan Bab 13 dan Bab 18. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak pernah memeriksa apakah nilai rata-rata yang keluar dari kalkulator masuk akal terhadap data aslinya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Rata-rata data berkelompok</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menaksir rata-rata ketika data mentah telah diringkas ke dalam tabel distribusi frekuensi berkelompok serta membatasi galat pengelompokannya.</p>

  <details>
  <summary><h3>A. Titik tengah kelas dan rumus frekuensi berkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rata-rata taksiran data berkelompok menggunakan titik tengah m_j dan frekuensi f_j setiap kelas interval.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik tengah kelas m_j = (batas bawah + batas atas)/2</li>
    <li>Rumus x̄ ≈ (Σ f_j m_j) / (Σ f_j)</li>
    <li>Alasan titik tengah mewakili asumsi sebaran merata dalam kelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk k kelas interval dengan titik tengah m_j dan frekuensi f_j (total N = Σf_j), rata-rata taksiran data berkelompok dirumuskan sebagai x̄_kel = (Σ_{j=1}^k f_j m_j) / N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom kelas, f_j, m_j, dan f_j·m_j; jumlahkan kolom f_j menjadi N dan kolom f_j·m_j menjadi S; hitung x̄_kel = S / N.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel nilai ujian: 50–59 (f=4, m=54,5), 60–69 (f=8, m=64,5), 70–79 (f=14, m=74,5), 80–89 (f=10, m=84,5), 90–99 (f=4, m=94,5). Di sini N = 40 dan Σf_j·m_j = 218+516+1043+845+378 = 3000, sehingga x̄_kel = 3000/40 = 75,00. Latihan: geser 2 siswa dari 50–59 ke 90–99 dan hitung rata-rata barunya.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus kelas interval tertutup dengan batas jelas; kelas terbuka membutuhkan asumsi tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep rata-rata berbobot Bab 2C ke tabel frekuensi Buku 01. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi Σf_j·m_j dengan banyaknya kelas k (misalnya 5) alih-alih total frekuensi N (40).</p>

  </details>

  <details>
  <summary><h3>B. Metode pengodean kelas (coding) untuk hitung manual</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan transformasi titik tengah u_j = (m_j − m_0) / p untuk menyederhanakan perhitungan manual rata-rata berkelompok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan kelas acuan m_0 di dekat frekuensi terbesar</li>
    <li>Syarat panjang kelas seragam p untuk pengodean u_j</li>
    <li>Pengembalian skala melalui x̄_kel = m_0 + p·ū</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika seluruh kelas memiliki lebar p yang sama dan u_j = (m_j − m_0)/p, maka rata-rata taksiran adalah x̄_kel = m_0 + p·(Σ f_j u_j / N).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan kelas acuan (u = 0), isi u_j berturut-turut (..., −2, −1, 0, +1, +2, ...), hitung Σf_j·u_j, bagi dengan N, kalikan p, dan tambahkan m_0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel nilai ujian Bab 3A dengan p = 10 dan m_0 = 74,5: u = [−2, −1, 0, +1, +2], f·u = [−8, −8, 0, +10, +8], Σf·u = +2. Maka x̄_kel = 74,5 + 10·(2/40) = 74,5 + 0,5 = 75,00 (identik dengan hasil langsung). Latihan: uji ulang dengan m_0 = 64,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila seluruh kelas memiliki panjang interval p yang konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan aplikasi langsung transformasi linear Bab 2B. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai metode pengodean u_j dengan satu nilai p padahal ada kelas yang lebarnya berbeda.</p>

  </details>

  <details>
  <summary><h3>C. Galat pengelompokan dan pengaruh lebar kelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan sumber perbedaan antara x̄ data tunggal dan x̄_kel tabel frekuensi akibat asumsi titik tengah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi nilai terdistribusi seragam di dalam tiap kelas</li>
    <li>Perbandingan galat kelas sempit vs. kelas terlalu lebar</li>
    <li>Kasus ekstrem penumpukan nilai di tepi bawah kelas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat pengelompokan didefinisikan sebagai Δ = x̄_kel − x̄_asli, timbul karena pengamatan nyata dalam suatu kelas tidak selalu berpusat tepat di m_j.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika data asli tersedia, selalu gunakan data asli untuk perhitungan akhir. Jika hanya tabel tersedia, laporkan bahwa nilai x̄_kel adalah taksiran berkelompok.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 4 siswa di kelas 50–59 ternyata seluruhnya bernilai 50, maka titik tengah 54,5 melebihkan rata-rata kelas itu sebesar +4,5 poin, menyumbang bias total +18/40 = +0,45 pada rata-rata keseluruhan. Latihan: hitung bias maksimum yang mungkin jika semua frekuensi berada di batas bawah kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi Sheppard untuk momen varians tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar pemeriksaan kewajaran taksiran pada Bab 13B dan Bab 16. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan x̄_kel dari tabel publikasi sebagai angka eksak setara data mentah.</p>

  </details>

  <details>
  <summary><h3>D. Menangani kelas interval terbuka di ujung tabel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai risiko dan opsi pencatatan yang jujur saat tabel frekuensi memuat kelas terbuka seperti '&lt; 50' atau '≥ 100'.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa titik tengah kelas terbuka tidak terdefinisi</li>
    <li>Opsi beralih ke median dan kuartil bila kelas ujung terbuka</li>
    <li>Pentingnya menuliskan asumsi jika taksiran rata-rata dipaksa</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kelas terbuka (open-ended class) tidak memiliki batas bawah atau batas atas terhingga sehingga m_j = (bawah + atas)/2 tidak dapat dihitung tanpa asumsi eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Utamakan melaporkan median Me dan rentang antarkuartil IQR ketika kelas ujung terbuka memuat kurang dari 50% data di masing-masing ujung. Bila rata-rata terpaksa dihitung, nyatakan batas asumsi secara eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Survei pendapatan memuat kelas '≥ Rp20 juta' (f = 5 dari N = 100). Rata-rata tidak terdefinisi pasti karena 5 orang itu bisa berpenghasilan Rp21 juta atau Rp200 juta, sedangkan median pada kelas tengah tetap terhitung eksak. Latihan: jelaskan mengapa batas bawah Rp0 tidak membantu menghitung titik tengah kelas '≥ Rp20 juta'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan ekor Pareto untuk mengestimasi kelas atas terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan keunggulan praktis median yang dibahas pada Bab 4. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti batas kelas terbuka dengan angka tebakan sewenang-wenang tanpa memberi tahu pembaca.</p>

  </details>

  <details>
  <summary><h3>E. Latihan komparatif tabel frekuensi lebar berbeda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih perhitungan rata-rata berkelompok ketika kelas interval memiliki lebar yang tidak seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik tengah m_j masing-masing kelas secara individual</li>
    <li>Mengapa kolom u_j tidak boleh dipakai pada lebar tak sama</li>
    <li>Pemeriksaan kewajaran nilai rata-rata terhadap kelas bermassa terbesar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kelas tak seragam, setiap kelas tetap diwakili m_j = (tepi bawah + tepi atas)/2 dan dirata-ratakan dengan bobot f_j secara langsung tanpa kode u seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung m_j per baris sesuai batasnya masing-masing, kalikan f_j·m_j, lalu bagi jumlahnya dengan total N = Σf_j.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas 0–9 (f=10, m=4,5), 10–19 (f=15, m=14,5), 20–39 (f=25, m=29,5): total N = 50, Σf·m = 45 + 217,5 + 737,5 = 1000, sehingga x̄_kel = 20,0. Latihan: periksa apakah memakai p = 10 tetap menghasilkan angka yang sama (tidak).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembatasan hanya pada tabel satu peubah tanpa tabulasi silang.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca menghadapi tabel laporan resmi dan Bab 13B. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus coding seragam p tetap pada tabel yang salah satu kelasnya digabung menjadi dua kali lebih lebar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Median data tunggal dan berkelompok</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara menentukan median sebagai titik tengah distribusi untuk data tunggal (n ganjil maupun genap) serta interpolasi linear median pada tabel data berkelompok.</p>

  <details>
  <summary><h3>A. Pengurutan data dan posisi median tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan posisi serta nilai median secara tepat untuk data tunggal berukuran n ganjil maupun genap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat mutlak pengurutan data menaik terlebih dahulu</li>
    <li>Posisi (n+1)/2 untuk n ganjil</li>
    <li>Rata-rata dua nilai tengah posisi n/2 dan (n/2)+1 untuk n genap</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah data diurutkan menjadi x_(1) ≤ x_(2) ≤ ... ≤ x_(n), median Me didefinisikan sebagai x_((n+1)/2) jika n ganjil, dan [x_(n/2) + x_(n/2+1)] / 2 jika n genap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data secara teliti dan hitung ulang jumlah elemen sebelum dan sesudah pengurutan agar tidak ada angka yang terlewat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data ganjil [4, 6, 6, 8, 10, 12, 24] (n = 7), posisi (7+1)/2 = 4 memberi Me = 8. Jika satu data 14 ditambahkan (n = 8), nilai posisi 4 dan 5 adalah 8 dan 10, sehingga Me = (8+10)/2 = 9. Latihan: tentukan median dari [19, 7, 12, 15, 7, 22].</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus data tunggal tanpa bobot frekuensi berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat perhitungan kuartil di Bab 6 dan aturan boxplot Buku 03. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil elemen tengah tanpa mengurutkan data terlebih dahulu.</p>

  </details>

  <details>
  <summary><h3>B. Interpretasi median sebagai pemisah 50% data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan makna praktis median pada sebaran simetris, miring, dan data dengan banyak nilai kembar (ties).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna paling sedikit separuh data ≤ Me dan ≥ Me</li>
    <li>Keunggulan median terhadap data ujung terbuka dan ekstrem</li>
    <li>Kasus banyak nilai sama di sekitar posisi tengah</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Median adalah kuartil kedua (Q_2) dan persentil ke-50 (P_50), yang membagi area atau jumlah pengamatan terurut menjadi dua bagian seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah menghitung Me, hitung banyaknya data < Me, = Me, dan > Me untuk memastikan kedua sisi masing-masing memuat minimal ⌈n/2⌉ atau n/2 pengamatan saat nilai kembar ikut dihitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 10 siswa dengan nilai [60, 60, 60, 70, 70, 70, 70, 80, 90, 95], posisi ke-5 dan ke-6 sama-sama 70 sehingga Me = 70. Sebanyak 7 siswa ≤ 70 dan 7 siswa ≥ 70. Latihan: jelaskan makna 'median waktu pengiriman 2 hari' kepada pelanggan.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan algoritma estimasi densitas di titik median.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari interpretasi ukuran robust Bab 10 dan Bab 11. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira selalu terdapat tepat separuh data yang nilainya strictly kurang dari median pada data banyak angka kembar.</p>

  </details>

  <details>
  <summary><h3>C. Median data berkelompok dengan interpolasi linear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir median dari tabel distribusi frekuensi berkelompok menggunakan tepi bawah kelas median dan frekuensi kumulatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi kelas median yang memuat urutan ke-N/2</li>
    <li>Penentuan tepi bawah kelas (L), F_kum sebelum kelas, f_med, dan lebar p</li>
    <li>Rumus Me = L + ((N/2 − F_kum) / f_med) · p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel frekuensi berkelompok dengan total N, kelas median adalah kelas pertama yang memiliki frekuensi kumulatif ≥ N/2. Tepi bawah kelas adalah L = batas bawah − 0,5 (untuk data bulat).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) bangun kolom frekuensi kumulatif kurang dari; (2) hitung N/2; (3) tentukan kelas median; (4) substitusikan L, F_kum, f_med, dan p ke rumus interpolasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel nilai ujian Bab 3A (N = 40, N/2 = 20): kumulatif 50–59 adalah 4, 60–69 adalah 12, dan 70–79 adalah 26. Kelas median ialah 70–79 dengan L = 69,5, F_kum = 12, f_med = 14, p = 10. Maka Me = 69,5 + ((20 − 12)/14)·10 = 69,5 + 5,7143 = 75,21. Latihan: cek bahwa 69,5 ≤ 75,21 ≤ 79,5.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi interpolasi linear menganggap data tersebar merata di dalam kelas median.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi templat rumus umum untuk kuartil Q_1, Q_3, dan persentil di Bab 6. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai batas bawah (70) alih-alih tepi bawah (69,5) pada data bulat berjarak 1, atau memakai frekuensi kumulatif kelas median sendiri alih-alih kelas sebelumnya.</p>

  </details>

  <details>
  <summary><h3>D. Menentukan tepi kelas pada data desimal dan kontinu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan tepi bawah L secara tepat baik untuk tabel data bulat maupun interval kontinu tanpa celah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Interval bulat berjarak 1: kurangi 0,5 pada batas bawah</li>
    <li>Interval satu desimal berjarak 0,1: kurangi 0,05</li>
    <li>Interval kontinu setengah terbuka [70, 80): L langsung 70</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tepi kelas (class boundary) menutup celah di antara dua kelas bersebelahan: titik tengah antara batas atas kelas sebelumnya dan batas bawah kelas berjalan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selisih g = batas bawah kelas j − batas atas kelas j−1; maka L = batas bawah kelas j − g/2, dan lebar kelas p = tepi atas − tepi bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kelas 1,0–1,9 dan 2,0–2,9, celah g = 0,1 sehingga tepi kelas adalah 1,95 dan lebar p = 1,0. Pada interval [10, 20) dan [20, 30), g = 0 sehingga L = 20 dan p = 10. Latihan: tentukan L dan p untuk kelas 5,00–5,49 dan 5,50–5,99.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus kelas interval dengan batas yang jelas tanpa celah tak seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan aritmetika klasik pada Bab 4C, Bab 5C, dan Bab 6C. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Selalu mengurangi 0,5 secara otomatis bahkan ketika datanya dalam satuan satu desimal atau interval kontinu [a, b).</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan median tunggal dan berkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kedekatan nilai median taksiran berkelompok terhadap median data tunggal asli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung median langsung dari data mentah terurut</li>
    <li>Kelompokkan data ke dalam tabel frekuensi lalu hitung Me_kel</li>
    <li>Evaluasi selisih mutlak |Me_kel − Me_asli|</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih |Me_kel − Me_asli| menunjukkan besarnya galat akibat peringkasan data ke dalam kelas interval.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan kedua metode secara independen lalu bandingkan hasilnya dalam satu baris kesimpulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk N = 40 data nilai ujian yang rata-ratanya 75,00 dan kelas mediannya 70–79 (f = 14), interpolasi linear memberi Me_kel = 75,21. Apabila nilai asli di kelas 70–79 tersebar merata dari 70 hingga 79, median asli umumnya berada dekat 75,0–75,5. Latihan: uji dengan 12 data buatan sendiri yang dikelompokkan dalam 3 kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi deskriptif galat pengelompokan tanpa simulasi komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi hubungan antara Bab 4A dan Bab 4C sebelum masuk ke Bab 13. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira Me_kel harus selalu sama persis dengan Me_asli.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran posisi median dalam sebaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi hasil median dengan memastikan lokasinya berada di dalam kelas median serta membandingkannya terhadap x̄.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat tepi bawah ≤ Me_kel ≤ tepi atas kelas median</li>
    <li>Interpretasi cepat selisih x̄ − Me</li>
    <li>Pencatatan ringkas bersama nilai min dan maks</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada perhitungan interpolasi yang benar, rasio (N/2 − F_kum) / f_med selalu berada pada selang [0, 1], sehingga Me_kel dijamin tidak keluar dari kelas median.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah 0 ≤ (N/2 − F_kum) / f_med ≤ 1. Jika tidak, periksa kembali kolom frekuensi kumulatif dan pemilihan kelas median.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika diperoleh (N/2 − F_kum)/f_med = 1,4, berarti kelas yang dipilih terlalu rendah dan masih berada di bawah urutan N/2. Latihan: temukan kesalahan kelas median dari tabel dengan f = [5, 8, 12, 5] dan N/2 = 15 bila seseorang memilih kelas kedua.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengecekan visual pada boxplot (dibahas di Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur audit mandiri untuk Bab 13 dan kajian kasus Bab 18. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil interpolasi yang berada di luar batas kelas mediannya sendiri.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Modus data tunggal dan berkelompok</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas definisi modus, identifikasi sebaran unimodal, bimodal, multimodal, serta rumus interpolasi modus untuk tabel distribusi frekuensi berkelompok.</p>

  <details>
  <summary><h3>A. Modus data tunggal dan kategori frekuensi terbanyak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi nilai atau kategori dengan frekuensi kemunculan tertinggi pada data tunggal kuantitatif maupun nominal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi modus sebagai nilai berfrekuensi maksimum</li>
    <li>Satu-satunya ukuran pemusatan sah untuk skala nominal</li>
    <li>Kasus tidak memiliki modus jika semua frekuensi seragam</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modus (Mo) adalah nilai atau kategori yang muncul paling sering dalam gugus data. Gugus data bisa memiliki satu modus (unimodal), dua modus (bimodal), lebih dari dua (multimodal), atau tanpa modus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel frekuensi singkat per nilai unik, cari f_max, lalu laporkan seluruh nilai yang memiliki frekuensi f_max (jika lebih dari satu dan frekuensi itu > 1).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Warna helm pekerja [kuning, putih, kuning, biru, kuning, putih] (n = 6) memiliki modus = kuning (f = 3). Pada data [2, 4, 6, 8, 10] semua frekuensi bernilai 1 sehingga tidak ada modus. Latihan: tentukan modus dari [3, 5, 5, 7, 8, 8, 9].</p>

  <h4>Batas Cakupan</h4>
  <p>Data kontinu mentah tanpa pembulatan umumnya tidak memiliki modus tunggal yang bermakna.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi trio ukuran pemusatan bersama Bab 2 dan Bab 4. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis 'Mo = 0' ketika data tidak memiliki modus, padahal nol bisa dianggap sebagai pengamatan valid.</p>

  </details>

  <details>
  <summary><h3>B. Sebaran bimodal dan indikasi campuran dua kelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan munculnya dua puncak frekuensi sebagai tanda potensial adanya dua subpopulasi berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa rata-rata tunggal pada data bimodal sering menyesatkan</li>
    <li>Contoh klasik tinggi badan gabungan atau waktu antre jam sibuk vs. sepi</li>
    <li>Rekomendasi memisahkan analisis menurut kelompok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran bimodal memiliki dua puncak lokal frekuensi yang terpisah jelas, sering mengindikasikan tercampurnya dua kelompok dengan lokasi khas berbeda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika dua puncak muncul, periksa peubah pengelompokan yang relevan (shift kerja, gender, jenis produk) sebelum menyimpulkan satu angka pemusatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Durasi panggilan layanan pelanggan berkumpul di sekitar 2 menit (tanya saldo) dan 11 menit (keluhan teknis). Rata-rata gabungannya 6,5 menit justru jarang terjadi di lapangan. Latihan: berikan satu contoh data pendidikan yang berpotensi bimodal.</p>

  <h4>Batas Cakupan</h4>
  <p>Identifikasi deskriptif puncak frekuensi; pemodelan campuran Gaussian berada di luar lingkup S1 dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar pemeriksaan struktur kelompok di Buku 03. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan satu rata-rata gabungan untuk dua kelompok berbeda tanpa menyebut adanya dua puncak.</p>

  </details>

  <details>
  <summary><h3>C. Modus data berkelompok dengan rumus d_1 dan d_2</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaksir nilai modus pada tabel distribusi frekuensi berkelompok menggunakan selisih frekuensi dengan kelas tetangga.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan kelas modus (frekuensi f_mo terbesar)</li>
    <li>Perhitungan d_1 = f_mo − f_sebelum dan d_2 = f_mo − f_sesudah</li>
    <li>Rumus Mo = L + [d_1 / (d_1 + d_2)] · p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan L sebagai tepi bawah kelas modus, p lebar kelas seragam, d_1 = f_mo − f_(mo−1), dan d_2 = f_mo − f_(mo+1), taksiran modus adalah Mo = L + [d_1 / (d_1 + d_2)] · p.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari kelas dengan f terbesar; (2) hitung d_1 dan d_2 (keduanya ≥ 0); (3) pastikan tepi bawah L benar; (4) substitusikan ke rumus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel nilai ujian Bab 3A, kelas modus ialah 70–79 (f = 14, L = 69,5, p = 10) dengan tetangga f_sebelum = 8 dan f_sesudah = 10. Maka d_1 = 6, d_2 = 4, sehingga Mo = 69,5 + (6/10)·10 = 75,50. Latihan: hitung Mo bila frekuensi kelas tetangga ditukar (f_sebelum = 10, f_sesudah = 8).</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku akurat bila lebar kelas di sekitar kelas modus seragam; untuk kelas pertama/terakhir gunakan frekuensi tetangga luar = 0.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus data berkelompok Bab 3A dan Bab 4C. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar posisi d_1 dan d_2 atau memakai tepi bawah dari kelas sebelumnya.</p>

  </details>

  <details>
  <summary><h3>D. Kepekaan modus berkelompok terhadap pilihan interval</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menunjukkan bagaimana mengubah lebar kelas atau titik awal interval dapat menggeser nilai taksiran modus.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ilustrasi perubahan batas kelas menggeser lokasi puncak</li>
    <li>Perbandingan kestabilan modus vs. median berkelompok</li>
    <li>Mengapa kelas modus hanya memberikan taksiran kasar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena frekuensi kelas bergantung pada cara data dikelompokkan, nilai modus berkelompok dapat berubah saat batas interval digeser (efek binning).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu laporkan lebar kelas p bersama nilai Mo berkelompok, dan periksa apakah posisi modus konsisten ketika dibandingkan dengan x̄ dan Me.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data [11, 13, 14, 18, 19, 21, 22, 24] bila dikelompokkan 10–19 (f=5) dan 20–29 (f=3) menunjuk kelas modus pertama; jika dikelompokkan 10–14 (f=3), 15–19 (f=2), 20–24 (f=3) justru tampak bimodal. Latihan: jelaskan mengapa median lebih tahan terhadap pergeseran batas kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan lebar bin optimal statistik (aturan Freedman–Diaconis dibahas ringkas di Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi ketepatan histogram di Buku 03. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Tukey (1977, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai modus berkelompok sebagai puncak mutlak sebaran data asli.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kewajaran dan hubungan empiris Pearson</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengecek hasil modus melalui batas kelas modus serta membandingkan kecocokannya dengan pendekatan empiris Mo ≈ 3Me − 2x̄.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji rentang L ≤ Mo ≤ L + p</li>
    <li>Aturan empiris Pearson untuk sebaran sedikit menceng</li>
    <li>Menilai kecocokan hasil tabel nilai ujian Bab 3–5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sebaran unimodal sedikit menceng, hubungan empiris Pearson menyatakan x̄ − Mo ≈ 3(x̄ − Me), setara dengan Mo ≈ 3Me − 2x̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus empiris hanya sebagai uji kewajaran kasar pada sebaran unimodal, bukan sebagai pengganti rumus modus ketika data atau tabel tersedia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk tabel nilai ujian (Bab 3–5): x̄ = 75,00, Me = 75,21, Mo = 75,50. Cek empiris: 3(75,21) − 2(75,00) = 75,63 (hanya selisih 0,13 dari Mo = 75,50). Latihan: uji aturan ini pada data menceng berat dan amati kapan simpangannya membesar.</p>

  <h4>Batas Cakupan</h4>
  <p>Hampiran empiris gagal pada sebaran bimodal atau menceng ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan verifikasi hasil Bab 3, Bab 4, dan Bab 5. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus 3Me − 2x̄ sebagai definisi eksak modus padahal itu hanya hampiran empiris.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kuartil dan persentil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas ukuran letak yang membagi data terurut menjadi empat bagian (kuartil), sepuluh bagian (desil), atau seratus bagian (persentil), termasuk konvensi perhitungan yang lazim dipakai.</p>

  <details>
  <summary><h3>A. Kuartil Q_1, Q_2, Q_3 dan pembagian empat bagian</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kuartil bawah (Q_1), median (Q_2), dan kuartil atas (Q_3) pada data tunggal terurut menggunakan metode Tukey (median dua belahan).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi Q_1 sebagai median paruh bawah dan Q_3 sebagai median paruh atas</li>
    <li>Perlakuan titik median tengah saat n ganjil (eksklusif vs. inklusif)</li>
    <li>Makna setiap kuartal memuat sekitar 25% pengamatan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuartil membagi data terurut menjadi empat bagian: Q_1 (kuartil bawah, 25%), Q_2 = Me (50%), dan Q_3 (kuartil atas, 75%).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data; cari Q_2 = Me; bagi data menjadi paruh bawah dan paruh atas (pada konvensi eksklusif Tukey, median tengah tidak dimasukkan ke kedua belahan bila n ganjil); hitung Q_1 dan Q_3 sebagai median masing-masing belahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data terurut (n = 8): [4, 6, 6, 8, 10, 12, 16, 24]. Me = Q_2 = (8+10)/2 = 9. Paruh bawah [4, 6, 6, 8] memberi Q_1 = 6; paruh atas [10, 12, 16, 24] memberi Q_3 = 14. Latihan: hitung Q_1, Q_2, Q_3 untuk data n = 9: [4, 6, 6, 8, 9, 10, 12, 16, 24].</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konvensi Tukey (median eksklusif); perhatikan perbedaan kecil dengan fungsi perangkat lunak di subbab berikutnya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung perhitungan IQR pada Bab 7 dan lima angka penting Buku 03. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyebutkan konvensi kuartil ketika hasil berbeda tipis antara perhitungan tangan dan perangkat lunak.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi kuartil pada perangkat lunak dan interpolasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa rumus Q_1 dan Q_3 di buku teks, Excel, dan R bisa menghasilkan selisih tipis pada ukuran sampel kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode indeks linier p(n−1) + 1 (Excel QUARTILE.INC / R type 7)</li>
    <li>Metode inklusif vs. eksklusif pada n ganjil</li>
    <li>Menurunnya selisih antar-konvensi saat n makin besar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sampel kecil, lokasi persentil ke-p berbeda menurut fungsi pembobotan antara dua titik terurut x_(k) dan x_(k+1). Konvensi paling umum di Excel/R (tipe 7) memakai posisi r = 1 + (p/100)(n − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis r = 1 + (p/100)(n−1); pecah menjadi bagian bulat k = ⌊r⌋ dan pecahan d = r − k; hitung P_p = x_(k) + d·(x_(k+1) − x_(k)).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data [4, 6, 6, 8, 10, 12, 16, 24] (n = 8), rumus tipe 7 memberi r untuk Q_1: 1 + 0,25(7) = 2,75 → x_(2) + 0,75(x_(3)−x_(2)) = 6 + 0,75(0) = 6,0; untuk Q_3: r = 1 + 0,75(7) = 6,25 → 12 + 0,25(16−12) = 13,0 (bandingkan dengan Tukey 14,0). Latihan: hitung Q_1 dan Q_3 dengan kedua metode untuk n = 11.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas perbandingan deskriptif dua konvensi utama saja tanpa katalog 9 tipe Hyndman–Fan.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kebingungan mahasiswa saat memverifikasi PR menggunakan spreadsheet. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahkan hasil perangkat lunak sebagai salah hitung hanya karena berbeda konvensi interpolasi kuartil.</p>

  </details>

  <details>
  <summary><h3>C. Kuartil dan persentil data berkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kuartil Q_i dan persentil P_p dari tabel frekuensi berkelompok sebagai perluasan langsung rumus median.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Posisi urutan i·N/4 untuk kuartil dan p·N/100 untuk persentil</li>
    <li>Identifikasi kelas target lewat frekuensi kumulatif</li>
    <li>Rumus interpolasi umum L + ((pos − F_kum) / f) · p</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Generalisasi rumus median menghasilkan P_p = L + ((p·N/100 − F_kum) / f_p) · c, di mana c adalah lebar kelas yang memuat urutan ke-p·N/100.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan urutan target pos = p·N/100; cari kelas pertama dengan F_kum ≥ pos; substitusikan L, F_kum sebelumnya, f_p, dan c.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel nilai ujian Bab 3A (N = 40), Q_1 berada di posisi 10 (kelas 60–69: L = 59,5, F_kum = 4, f = 8, c = 10) sehingga Q_1 = 59,5 + ((10−4)/8)·10 = 67,00. Q_3 berada di posisi 30 (kelas 80–89: L = 79,5, F_kum = 26, f = 10) sehingga Q_3 = 79,5 + ((30−26)/10)·10 = 83,50. Latihan: hitung P_90 untuk tabel tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Asumsi keseragaman nilai di dalam setiap kelas interval.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan IQR berkelompok di Bab 7. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai F_kum dari kelas kuartil sendiri bukan kelas tepat di bawahnya.</p>

  </details>

  <details>
  <summary><h3>D. Menafsirkan persentil dan peringkat persentil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan antara nilai persentil (skor batas) dan peringkat persentil (persentase data di bawah suatu skor).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti 'berada di persentil ke-85' pada skor ujian nasional</li>
    <li>Perbedaan persentil dengan nilai persen jawaban benar</li>
    <li>Aplikasi kurva pertumbuhan anak dan tolok ukur gaji</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika suatu nilai x berada di persentil ke-p (P_p), artinya sekitar p% pengamatan dalam kelompok pembanding bernilai ≤ x dan (100 − p)% bernilai ≥ x.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat membaca laporan, selalu periksa dua hal: (1) siapa populasi pembandingnya; (2) berapa nilai ambang skor yang bersesuaian dengan persentil tersebut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Siswa memperoleh skor 78 dari 100 (78% benar), tetapi jika 80% peserta mendapat skor ≤ 78, maka peringkat persentilnya adalah P_80. Sebaliknya, pada tes sulit skor 60 bisa saja berada di P_90. Latihan: tafsirkan makna 'gaji lulusan baru berada di P_25 sebesar Rp5,5 juta'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas persentil berbasis kurva Normal baku (dibahas pada Rumpun 02 Statistika).</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir umum antara persen dan persentil dalam laporan publik. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan skor 75% benar dengan berada di persentil ke-75 tanpa mengetahui sebaran nilai peserta lain.</p>

  </details>

  <details>
  <summary><h3>E. Latihan lima angka penting (five-number summary)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun ringkasan lima angka (Min, Q_1, Median, Q_3, Maks) sebagai jembatan ringkas menuju visualisasi boxplot.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan wajib: Min ≤ Q_1 ≤ Q_2 ≤ Q_3 ≤ Maks</li>
    <li>Pembacaan cepat ketimpangan kiri dan kanan dari jarak kuartil</li>
    <li>Format tabel ringkasan satu baris</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan lima angka terdiri atas (Min, Q_1, Me, Q_3, Maks) yang menyajikan batas ekstrem sekaligus sebaran paruh tengah 50% data tanpa mengasumsikan simetri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data; catat Min dan Maks; hitung Q_2, Q_1, Q_3; cek ketidaksamaan berurutan; bandingkan jarak (Me − Q_1) dengan (Q_3 − Me) untuk mendeteksi arah kemencengan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data [4, 6, 6, 8, 10, 12, 16, 24] memiliki ringkasan (4, 6, 9, 14, 24). Jarak bawah Q_2 − Q_1 = 3 dan atas Q_3 − Q_2 = 5, serta ekor atas 24 − 14 = 10 jauh lebih panjang dari ekor bawah 6 − 4 = 2 → menceng kanan. Latihan: susun ringkasan lima angka dari [12, 14, 15, 18, 19, 20, 21, 22, 23].</p>

  <h4>Batas Cakupan</h4>
  <p>Penggambaran grafis boxplot dan aturan pagar 1,5·IQR dirinci penuh pada Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung utama antara Buku 02 dan Bab 3 Buku 03. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun ringkasan lima angka tanpa mengurutkan atau melaporkan nilai Q_1 > Me akibat salah indeks.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Rentang dan rentang antarkuartil</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan dua ukuran penyebaran non-kuadratik: rentang (range) yang sangat peka terhadap ekstrem dan rentang antarkuartil (IQR) yang tahan terhadap pencilan.</p>

  <details>
  <summary><h3>A. Rentang (range) dan batas kegunaannya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rentang data serta mengenali situasi ketika rentang memberikan gambaran yang terdistorsi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus R = Maks − Min</li>
    <li>Ketergantungan penuh hanya pada dua nilai paling ekstrem</li>
    <li>Kecenderungan rentang membesar saat ukuran sampel n naik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang (range) adalah selisih antara pengamatan terbesar dan terkecil: R = x_(n) − x_(1). Satuan rentang sama dengan satuan data asli.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah data diurutkan, kurangkan nilai pertama dari nilai terakhir. Selalu cantumkan nilai Min dan Maks secara eksplisit di samping R.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data [4, 6, 6, 8, 10, 12, 24] memiliki R = 24 − 4 = 20 menit. Jika satu nilai 24 berubah menjadi 60, rentang melonjak tiga kali lipat menjadi 56 menit walaupun 6 data lainnya tidak berubah. Latihan: hitung rentang dari [15, 17, 18, 20, 22, 25] dan amati dampaknya bila ditambah angka 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menguraikan distribusi rentang sampel teoritis (statistika urutan tingkat lanjut).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran penyebaran paling awal sebelum dibandingkan dengan IQR di Bab 7B dan simpangan baku di Bab 8. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis rentang sebagai pasangan '4–24' padahal dalam statistika rentang adalah satu angka selisih yaitu 20.</p>

  </details>

  <details>
  <summary><h3>B. Rentang antarkuartil (IQR) sebagai lebar paruh tengah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung IQR = Q_3 − Q_1 dan menjelaskan mengapa ukuran ini tahan terhadap pencilan pada ujung sebaran.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi IQR = Q_3 − Q_1</li>
    <li>Cakupan 50% pengamatan di sekitar median</li>
    <li>Sifat tahan (resistant) terhadap hingga 25% nilai ekstrem di masing-masing ekor</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang antarkuartil (interquartile range) didefinisikan sebagai IQR = Q_3 − Q_1. Nilainya tidak berubah selama nilai ekstrem berada di luar selang [Q_1, Q_3].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan Q_1 dan Q_3 menggunakan konvensi konsisten (Bab 6A atau 6B), lalu hitung selisihnya dengan mempertahankan satuan asli.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari Bab 6A untuk [4, 6, 6, 8, 10, 12, 16, 24]: Q_1 = 6, Q_3 = 14, sehingga IQR = 8 menit. Jika angka 24 diubah menjadi 240, IQR tetap 8 menit! Pada data berkelompok Bab 6C: Q_1 = 67,00 dan Q_3 = 83,50, maka IQR = 16,50 poin. Latihan: hitung IQR untuk [10, 12, 14, 15, 18, 20, 22, 95].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memanfaatkan informasi paruh tengah; tidak peka terhadap variasi di dalam 25% terendah maupun 25% tertinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan baku median (Me, IQR) pada Bab 10 serta dasar aturan pencilan 1,5·IQR. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tidak ada masalah risiko ekstrem hanya karena IQR kecil.</p>

  </details>

  <details>
  <summary><h3>C. Simpangan kuartil (semi-interquartile range)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan simpangan kuartil QD = IQR/2 sebagai ukuran setengah lebar tengah data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi QD = (Q_3 − Q_1) / 2</li>
    <li>Pembacaan interval khas Me ± QD pada data hampir simetris</li>
    <li>Perbandingan QD dengan simpangan baku s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpangan kuartil (semi-IQR) dirumuskan sebagai QD = (Q_3 − Q_1) / 2. Pada sebaran Normal ideal, IQR ≈ 1,349σ sehingga QD ≈ 0,6745σ.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung IQR terlebih dahulu, lalu bagi dua. Gunakan rasio perbandingan terhadap s untuk melihat apakah ekor sebaran jauh lebih berat dari sebaran Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk data berkelompok nilai ujian (Bab 6C), IQR = 16,50 sehingga QD = 8,25 poin. Bandingkan dengan s = 11,31 poin (rasio IQR/s ≈ 1,46, cukup dekat dengan angka ideal Normal 1,35). Latihan: hitung QD untuk gaji karyawan Bab 2D.</p>

  <h4>Batas Cakupan</h4>
  <p>Rasio ideal 1,349σ hanya berlaku tepat untuk kurva Normal teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi jembatan perbandingan IQR dan simpangan baku pada Bab 8. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan setengah IQR dengan simpangan baku secara langsung tanpa faktor koreksi 1,35.</p>

  </details>

  <details>
  <summary><h3>D. Perubahan linear skala pada rentang dan IQR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan bahwa pergeseran konstanta tidak mengubah ukuran penyebaran, sedangkan perkalian skala mengubahnya sebesar |a|.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti R(aX + b) = |a|·R(X)</li>
    <li>Bukti IQR(aX + b) = |a|·IQR(X)</li>
    <li>Implikasi praktis pada konversi mata uang atau suhu</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk transformasi linear y_i = a·x_i + b: nilai tambah b menggeser semua titik sama jauh sehingga selisih tidak berubah; faktor skala a meregangkan jarak sebesar |a|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tanda nilai mutlak |a| karena ukuran penyebaran tidak boleh bernilai negatif meskipun a < 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suhu kamar memiliki R = 4 °C dan IQR = 1,5 °C, konversi ke Fahrenheit (F = 1,8C + 32) menghasilkan R_F = 1,8 × 4 = 7,2 °F dan IQR_F = 1,8 × 1,5 = 2,7 °F (konstanta +32 hilang). Latihan: konversikan gaji dengan IQR = Rp1,8 juta ke satuan ribuan rupiah.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku pada transformasi nonlinear (misal logaritma atau akar kuadrat).</p>

  <h4>Keterkaitan</h4>
  <p>Sejajar dengan sifat linear rata-rata Bab 2B dan simpangan baku Bab 8D. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta b (seperti +32 pada konversi Fahrenheit) ke dalam nilai rentang atau IQR.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan R dan IQR sebagai detektor ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perbandingan rasio R/IQR untuk mengenali indikasi awal adanya ekor panjang atau pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio R/IQR kecil pada data seragam/simetris pendek</li>
    <li>Rasio R/IQR membengkak drastis saat ada satu pencilan jauh</li>
    <li>Pengantar cepat batas pagar 1,5·IQR Tukey</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan pagar Tukey menandai pengamatan di luar [Q_1 − 1,5·IQR, Q_3 + 1,5·IQR] sebagai kandidat pencilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pagar bawah = Q_1 − 1,5·IQR dan pagar atas = Q_3 + 1,5·IQR, lalu periksa apakah Min < pagar bawah atau Maks > pagar atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk [4, 6, 6, 8, 10, 12, 16, 24]: IQR = 8, pagar bawah = 6 − 12 = −6, pagar atas = 14 + 12 = 26. Nilai 24 masih tepat di dalam pagar atas sehingga belum tergolong pencilan ekstrem menurut pagar Tukey; bila 24 diganti 30 (> 26), ia menjadi kandidat pencilan. Latihan: uji data [2, 3, 4, 4, 5, 6, 15].</p>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan konteks dan keputusan penanganan pencilan diuraikan lengkap pada Bab 11 dan Buku 03 Bab 7–8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat visualisasi boxplot dan deteksi pencilan Buku 03. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus titik yang melampaui pagar 1,5·IQR secara otomatis tanpa memeriksa apakah titik itu kesalahan ketik atau fenomena nyata.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa kewajaran dan batasan R ≤ maks dan IQR ≤ R</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan secara matematis bahwa 0 ≤ IQR ≤ R serta menafsirkan kapan IQR = 0 dapat terjadi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pertidaksamaan wajib 0 ≤ IQR ≤ R</li>
    <li>Kondisi R = 0 hanya jika seluruh pengamatan identik</li>
    <li>Kondisi IQR = 0 padahal R > 0 saat >50% data menumpuk di satu nilai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena Min ≤ Q_1 ≤ Q_3 ≤ Maks, selalu berlaku 0 ≤ IQR ≤ R. Bila lebih dari separuh pengamatan bernilai sama, dapat terjadi Q_1 = Q_3 sehingga IQR = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bandingkan hasil IQR terhadap R. Jika IQR > R, pasti terjadi kesalahan urutan atau salah hitung kuartil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data jumlah keterlambatan 10 karyawan [0, 0, 0, 0, 0, 0, 0, 1, 2, 15] memiliki Q_1 = 0 dan Q_3 = 0 sehingga IQR = 0, padahal R = 15 hari. Dalam kasus ini laporkan persentase nol bersama nilai maks/rata-rata. Latihan: buat data 6 angka dengan R = 10 namun IQR = 0.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecekan batas dasar untuk variabel numerik satu dimensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian ukuran penyebaran non-kuadratik sebelum beralih ke varians di Bab 8. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap IQR = 0 otomatis membuktikan tidak ada keragaman sama sekali pada seluruh gugus data.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Varians dan simpangan baku</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan ukuran penyebaran berbasis kuadrat simpangan terhadap rata-rata: varians sampel s², varians populasi σ², simpangan baku s, serta koreksi Bessel (n − 1).</p>

  <details>
  <summary><h3>A. Varians sampel (s²), koreksi Bessel (n−1), dan s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung varians dan simpangan baku sampel dari simpangan tiap pengamatan terhadap rata-ratanya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa Σ(x_i − x̄) = 0 memaksa penggunaan kuadrat</li>
    <li>Pembagi n − 1 (derajat bebas) untuk sampel vs. N untuk populasi</li>
    <li>Akar kuadrat s = √s² untuk mengembalikan satuan asli</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Varians sampel adalah s² = [Σ(x_i − x̄)²] / (n − 1) dengan satuan kuadrat satuan asli, dan simpangan baku sampel adalah s = √s². Untuk populasi penuh berukuran N, σ² = [Σ(x_i − μ)²] / N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) hitung x̄; (2) buat kolom simpangan (x_i − x̄); (3) kuadratkan (x_i − x̄)²; (4) jumlahkan menjadi SS (sum of squares); (5) bagi dengan n − 1 untuk s²; (6) tarik akar untuk s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada waktu tunggu [4, 6, 6, 8, 10, 12, 24] (n = 7, x̄ = 10): simpangan [−6, −4, −4, −2, 0, 2, 14], kuadrat [36, 16, 16, 4, 0, 4, 196], SS = 272. Varians sampel s² = 272/6 = 45,3333 menit² dan s = √45,3333 = 6,73 menit. Latihan: hitung s² dan s untuk [2, 4, 4, 6, 9].</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal sifat tak bias E[s²] = σ² berada pada cabang Probabilitas dan Rumpun 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ukuran penyebaran utama untuk sebaran simetris dan Bab 9, Bab 14, serta Bab 15. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi varians sampel dengan n padahal data yang diolah adalah sampel, atau lupa menarik akar sehingga melapor satuan kuadrat.</p>

  </details>

  <details>
  <summary><h3>B. Rumus hitung cepat dan stabilitas numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan rumus pintas SS = Σx_i² − (Σx_i)²/n sambil mewaspadai hilangnya presisi pembulatan pada data besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan aljabar Σ(x_i − x̄)² = Σx_i² − n·x̄²</li>
    <li>Risiko catastrophic cancellation saat nilai besar dan varians kecil</li>
    <li>Trik pergeseran acuan c sebelum menggunakan rumus pintas</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara aljabar berlaku identitas SS = Σx_i² − (Σx_i)² / n. Namun pada kalkulator berpresisi terbatas, mengurangkan dua angka sangat besar dapat merusak digit signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika seluruh data bernilai besar dengan variasi kecil (misal 10001, 10002, 10003), kurangkan konstanta c = 10000 terlebih dahulu sebelum menghitung varians.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk [4, 6, 6, 8, 10, 12, 24]: Σx_i = 70, Σx_i² = 16+36+36+64+100+144+576 = 972. Maka SS = 972 − 70²/7 = 972 − 700 = 272, persis sama dengan metode definisi. Latihan: gunakan pergeseran c = 1000 untuk mencari s dari [1001, 1003, 1005, 1007].</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan presisi komputer IEEE-754 tingkat mendalam berada di bidang Ilmu Komputer.</p>

  <h4>Keterkaitan</h4>
  <p>Mempermudah pengerjaan soal ujian manual dan memverifikasi hasil Bab 8A. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membulatkan x̄ terlalu dini (misal 6,333 → 6,3) lalu memakainya dalam n·x̄² sehingga hasil SS bisa negatif.</p>

  </details>

  <details>
  <summary><h3>C. Varians dan simpangan baku data berkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung taksiran s² dan s dari tabel distribusi frekuensi berkelompok menggunakan titik tengah kelas m_j.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus s² ≈ [Σ f_j (m_j − x̄_kel)²] / (N − 1)</li>
    <li>Rumus hitung cepat berbasis Σf_j m_j²</li>
    <li>Pembandingan nilai s_kel terhadap s data tunggal</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabel berkelompok dengan total frekuensi N = Σf_j dan titik tengah m_j, varians sampel ditaksir oleh s²_kel = [Σ f_j(m_j − x̄_kel)²] / (N − 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun kolom f_j, m_j, (m_j − x̄_kel), f_j(m_j − x̄_kel)²; jumlahkan kolom terakhir dan bagi dengan N − 1; tarik akar kuadratnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel nilai ujian Bab 3A (N = 40, x̄_kel = 75,00): 4(−20,5)² + 8(−10,5)² + 14(−0,5)² + 10(9,5)² + 4(19,5)² = 1681 + 882 + 3,5 + 902,5 + 1521 = 4990. Maka s²_kel = 4990/39 = 127,95 dan s_kel = 11,31 poin. Latihan: verifikasi angka 4990 menggunakan metode coding u_j (p = 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Taksiran ini belum memakai koreksi Sheppard untuk galat pengelompokan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep data berkelompok Bab 3 dengan simpangan baku Bab 8. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi dengan k − 1 (banyak kelas dikurangi 1) alih-alih N − 1 (total frekuensi dikurangi 1).</p>

  </details>

  <details>
  <summary><h3>D. Efek transformasi linear pada varians dan simpangan baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan mengapa penambahan konstanta tidak mengubah s dan s², sedangkan perkalian a mengalikan s sebesar |a| dan s² sebesar a².</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti s²(aX + b) = a²·s²(X)</li>
    <li>Bukti s(aX + b) = |a|·s(X)</li>
    <li>Penerapan pada konversi suhu, panjang, dan mata uang</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk y_i = a·x_i + b berlaku simpangan y_i − ȳ = a(x_i − x̄), sehingga varians dikalikan a² dan simpangan baku dikalikan |a|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu kuadratkan faktor pengali saat mengubah satuan varians, dan gunakan nilai mutlak |a| untuk simpangan baku.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika data tinggi tanaman memiliki s = 5 cm (s² = 25 cm²), dalam satuan meter (y = 0,01x) diperoleh s_y = 0,05 m dan s²_y = 0,0025 m². Bila setiap tanaman diletakkan di atas pot 10 cm (z = x + 10), s_z tetap 5 cm. Latihan: hitung s dan s² dalam Fahrenheit jika s_C = 2,5 °C.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk transformasi linear satu peubah.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 2B dan Bab 7D serta menjadi fondasi pembakuan skor-z Bab 9. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan varians dengan a bukan a², atau lupa bahwa konstanta penjumlahan +b tidak memengaruhi keragaman.</p>

  </details>

  <details>
  <summary><h3>E. Aturan empiris 68–95–99,7 dan kewajaran nilai s</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan aturan empiris untuk sebaran lonceng dan batas kasar s ≈ R/4 untuk memeriksa kewajaran hasil hitung simpangan baku.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cakupan x̄ ± 1s (68%), x̄ ± 2s (95%), dan x̄ ± 3s (99,7%) pada sebaran hampir Normal</li>
    <li>Taksiran cepat rentang dibagi empat (range rule of thumb)</li>
    <li>Membedakan aturan empiris dari ketidaksamaan Chebyshev umum</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk data yang berbentuk lonceng simetris, sekitar 68% data berada dalam x̄ ± s, 95% dalam x̄ ± 2s, dan 99,7% dalam x̄ ± 3s. Sebagai cek cepat, s sering berada di kisaran R/6 hingga R/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan cek kewajaran: jika s > R/2 pada data tanpa dua kutub ekstrem, periksa ulang pembagi dan tanda kuadrat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kelas A (Bab 15): [68, 70, 72, 74, 75, 75, 76, 78, 80, 82] memiliki x̄ = 75, R = 14, s = 4,32. Di sini R/4 = 3,5 (cukup dekat). Sebanyak 6 dari 10 data (60%) berada dalam [70,68; 79,32] dan 10/10 (100%) dalam x̄ ± 2s. Latihan: uji batas x̄ ± 1s dan x̄ ± 2s pada Kelas B.</p>

  <h4>Batas Cakupan</h4>
  <p>Aturan 68–95–99,7 tidak berlaku untuk sebaran miring berat atau bimodal; ketidaksamaan Chebyshev formal berada di cabang Probabilitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 dengan taksiran keragaman cepat Bab 16. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan 68–95–99,7 secara membabi buta pada data pendapatan yang sangat menceng ke kanan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Ukuran penyebaran relatif</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas alat perbandingan keragaman lintas satuan atau lintas skala rata-rata, yaitu koefisien variasi (CV), simpangan baku relatif, serta pembakuan skor-z (z-score).</p>

  <details>
  <summary><h3>A. Koefisien variasi (CV) untuk beda satuan dan skala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung serta menafsirkan koefisien variasi CV = (s / |x̄|) × 100% untuk membandingkan keragaman relatif dua gugus data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa membandingkan s langsung pada dua skala berbeda bisa menyesatkan</li>
    <li>Rumus tak bersatuan CV = (s / x̄) × 100% untuk data rasio positif</li>
    <li>Penerapan pada harga saham, bobot produk, dan ukuran biologi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien variasi (coefficient of variation) adalah rasio simpangan baku terhadap rata-rata: CV = (s / x̄) × 100% (untuk x̄ > 0, skala rasio). CV tidak memiliki satuan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung s dan x̄ dengan satuan yang sama; bagi s dengan x̄; kalikan 100% untuk dinyatakan dalam persen. Nilai CV lebih kecil berarti data lebih homogen secara relatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran panjang baut (x̄ = 50 mm, s = 1 mm) memiliki CV = 2,0%. Pengukuran panjang balok jembatan (x̄ = 5000 mm, s = 50 mm) memiliki CV = 1,0%. Meskipun s balok 50 kali lebih besar, presisi relatif balok justru lebih baik. Latihan: bandingkan CV dari Saham X (x̄ = Rp2.000, s = Rp100) dan Saham Y (x̄ = Rp20.000, s = Rp600).</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk variabel berskala rasio dengan x̄ jauh dari nol.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas kegunaan simpangan baku Bab 8 ke perbandingan lintas skala. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung CV pada skala interval seperti suhu Celsius yang memiliki titik nol arbitrer.</p>

  </details>

  <details>
  <summary><h3>B. Kapan CV gagal: skala interval dan rata-rata dekat nol</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali situasi berbahaya di mana koefisien variasi meledak atau berubah saat satuan diganti.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan nilai CV ketika °C dikonversi ke °F atau Kelvin</li>
    <li>Ketidakstabilan CV ketika x̄ mendekati nol (misal perubahan laba)</li>
    <li>Alternatif perbandingan memakai s atau IQR/Me</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena CV tidak invarian terhadap pergeseran titik nol (y = x + b mengubah penyebut menjadi x̄ + b), penggunaan CV hanya bermakna jika nol berarti 'ketiadaan kuantitas'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung CV, uji: apakah nol bersifat mutlak dan apakah semua pengamatan bertanda konsisten positif? Jika tidak, gunakan s atau IQR absolut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suhu [18, 20, 22] °C memberi x̄ = 20, s = 2 → CV = 10%. Diubah ke Fahrenheit [64,4; 68,0; 71,6] °F: x̄ = 68, s = 3,6 → CV = 5,29% (turun hampir separuh!). Pada perubahan suhu [−2, 0, +2] °C, x̄ = 0 sehingga CV tak terdefinisi. Latihan: jelaskan mengapa CV untuk selisih suhu tidak informatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup koefisien variasi kuartil berbasis MAD untuk data sangat miring.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan langsung bagi Bab 12C dan Bab 17. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai CV untuk data yang memuat nilai negatif dan positif sehingga rata-ratanya nyaris nol.</p>

  </details>

  <details>
  <summary><h3>C. Skor baku (z-score) dan posisi relatif lintas kelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung skor-z = (x − x̄) / s untuk membandingkan dua pengamatan yang berasal dari distribusi berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti tanda positif/negatif dan besar |z|</li>
    <li>Sifat data hasil transformasi z memiliki rata-rata 0 dan simpangan baku 1</li>
    <li>Kriteria awal nilai tak biasa |z| > 2 atau |z| > 3</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor-z (standard score) mengukur jarak sebuah pengamatan x dari rata-rata x̄ dalam satuan simpangan baku s: z = (x − x̄) / s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan x̄ dari x, lalu bagi dengan s. Pengamatan dengan nilai z lebih tinggi berada lebih jauh di atas rata-rata kelompoknya masing-masing.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Siswa meraih 82 di Matematika (x̄ = 70, s = 6 → z = +2,00) dan 88 di Bahasa (x̄ = 80, s = 8 → z = +1,00). Secara relatif, capaian Matematika jauh lebih menonjol walaupun nilai mentahnya lebih kecil. Latihan: hitung skor-z untuk nilai 61 di Matematika dan 92 di Bahasa.</p>

  <h4>Batas Cakupan</h4>
  <p>Interpretasi probabilistik luas kurva Normal dari skor-z dibahas di Rumpun 02 Statistika.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran pemusatan (Bab 2) dan penyebaran (Bab 8) ke satu skala seragam. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua nilai mentah dari ujian berbeda tingkat kesulitan tanpa membakukan posisi relatifnya.</p>

  </details>

  <details>
  <summary><h3>D. Simpangan relatif nonparametrik: QCD (kuartil)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenalkan koefisien dispersi kuartil QCD = (Q_3 − Q_1) / (Q_3 + Q_1) sebagai alternatif CV bagi data menceng.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus QCD tak bersatuan dan tahan pencilan</li>
    <li>Penggunaan saat rata-rata dan s terdistorsi ekor panjang</li>
    <li>Rentang nilai 0 ≤ QCD ≤ 1 untuk data nonnegatif</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien dispersi kuartil (quartile coefficient of dispersion) dirumuskan QCD = (Q_3 − Q_1) / (Q_3 + Q_1) untuk Q_1, Q_3 ≥ 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Q_1 dan Q_3 dengan konvensi konsisten, lalu bagi selisihnya dengan jumlahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data gaji karyawan (Bab 18A, n = 12): dengan Q_1 = 5,90 dan Q_3 = 7,25, diperoleh QCD = (1,35)/(13,15) = 0,1027 (≈ 10,3%). Bandingkan dengan CV biasa s/x̄ = 7,43/8,58 = 86,6% yang membengkak tajam karena satu gaji Rp32 juta! Latihan: hitung QCD untuk data [10, 12, 14, 16, 18, 120].</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus data nonnegatif yang membutuhkan pembanding relatif tahan pencilan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat pilihan ukuran robust pada Bab 10 dan kajian kasus Bab 18. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan CV biasa pada data gaji sangat miring sehingga keragaman karyawan umum tampak jauh lebih besar dari kenyataan.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan CV, z-score, dan QCD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melatih pemilihan alat perbandingan relatif yang tepat untuk tiga skenario data yang berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skenario 1: perbandingan dua produksi beda satuan (CV)</li>
    <li>Skenario 2: pemeringkatan dua peserta beda tes (z-score)</li>
    <li>Skenario 3: keragaman pendapatan dua cabang bermuatan pencilan (QCD)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap ukuran relatif menjawab pertanyaan berbeda: CV (keragaman relatif rata-rata), z-score (posisi satu pengamatan), QCD (keragaman relatif paruh tengah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi terlebih dahulu apakah yang dibandingkan adalah satu titik (pakai z) atau sebaran utuh (pakai CV bila simetris rasio, atau QCD bila miring).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kopi A (x̄=200 g, s=4 g → CV=2%) lebih seragam dibanding Gula B (x̄=1000 g, s=25 g → CV=2,5%). Latihan: tentukan ukuran relatif terbaik untuk membandingkan waktu tempuh lari dua atlet beda nomor (100 m dan 400 m).</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan deskriptif tanpa uji kesamaan varians formal (uji F/Levene).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi sintesis praktis Bab 9 sebelum masuk ke pemilihan ukuran Bab 10. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung seluruh ukuran tanpa memilih satu ukuran utama yang sesuai konteks pertanyaan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Memilih ukuran yang tepat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan kriteria pemilihan pasangan ukuran (lokasi, penyebaran) berdasarkan bentuk sebaran, skala pengukuran, keberadaan pencilan, dan tujuan komunikasi.</p>

  <details>
  <summary><h3>A. Pasangan baku: (x̄, s) lawan (Me, IQR)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih pasangan ringkasan (x̄, s) atau (Me, IQR) secara konsisten sesuai simetri sebaran data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa x̄ selalu dipasangkan dengan s (berbasis kuadrat simpangan)</li>
    <li>Mengapa Me selalu dipasangkan dengan IQR (berbasis urutan)</li>
    <li>Bahaya mencampur pasangan seperti (Me, s) tanpa alasan kuat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua paket ringkasan standar statistika deskriptif adalah pasangan parametrik (x̄, s) untuk data simetris tanpa ekstrem berat dan pasangan tahan/robust (Me, IQR) untuk data menceng atau berpencilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa bentuk sebaran dan kehadiran nilai ekstrem terlebih dahulu, lalu tetapkan satu pasangan utama; pasangan lain boleh dicantumkan sebagai informasi tambahan berlabel jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Waktu tunggu panggilan teknis [2, 3, 3, 4, 4, 5, 28] menit memiliki x̄ = 7,0, s = 9,3 (tidak simetris: x̄ − s negatif!), sedangkan Me = 4,0 dan IQR = 2,0 menit menggambarkan situasi khas jauh lebih jujur. Latihan: pilih pasangan utama untuk tinggi badan 30 mahasiswa dewasa yang simetris.</p>

  <h4>Batas Cakupan</h4>
  <p>Belum mencakup pemilihan ukuran untuk uji inferensi parametrik vs. nonparametrik (Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum prinsip inti Bab 1–8 menjadi panduan keputusan operasional. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan median namun menyandingkannya dengan simpangan baku yang sudah rusak oleh nilai pencilan.</p>

  </details>

  <details>
  <summary><h3>B. Panduan keputusan berdasarkan skala pengukuran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pohon keputusan ringkas dari skala nominal, ordinal, interval, hingga rasio.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nominal → modus dan tabel proporsi</li>
    <li>Ordinal → median, modus, dan IQR/persentil</li>
    <li>Interval/Rasio → cek simetri lalu pilih (x̄, s) atau (Me, IQR)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keabsahan operasi aritmetika menentukan ukuran deskriptif mana yang secara logis diperbolehkan pada suatu variabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dua pertanyaan berurutan: (1) apakah angka punya jarak setara? Jika tidak → stop di modus/median. (2) Apakah sebaran simetris tanpa pencilan berat? Jika ya → (x̄, s), jika tidak → (Me, IQR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Variabel 'tingkat nyeri 1–5' bersifat ordinal → gunakan median & proporsi per kategori. Variabel 'lama rawat inap (hari)' berskala rasio namun biasanya menceng kanan → gunakan (Me, IQR), dengan rata-rata opsional bila ingin menghitung total hari tempat tidur. Latihan: tentukan pasangan ukuran sah untuk 4 variabel survei rumah tangga.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan data teks atau spasial berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Memperdalam bahasan Bab 1B ke bentuk panduan siap pakai. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan skala pengukuran hanya karena data sudah tersimpan sebagai angka di spreadsheet.</p>

  </details>

  <details>
  <summary><h3>C. Tujuan pelaporan: total anggaran vs. kondisi warga khas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kapan rata-rata tetap dibutuhkan sekalipun data miring (misal perencanaan total biaya atau kapasitas).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat aditif total = n · x̄ hanya dimiliki oleh rata-rata</li>
    <li>Keunggulan median untuk menggambarkan 'warga khas'</li>
    <li>Cara melaporkan keduanya bersama agar transparan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata memiliki sifat penjumlahan Σx_i = n·x̄ yang tidak dimiliki median. Oleh sebab itu, kebutuhan anggaran, stok, atau klaim asuransi tetap membutuhkan x̄.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat data miring dan keputusan melibatkan total biaya, laporkan median untuk menggambarkan pengalaman mayoritas sekaligus rata-rata untuk perencanaan total anggaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada divisi berisi 12 karyawan (Bab 18), median gaji Rp6,35 juta menunjukkan penghasilan khas staf, tetapi total belanja gaji bulanan tetap 12 × Rp8,5833 juta = Rp103,0 juta (bukan 12 × Rp6,35 juta = Rp76,2 juta!). Latihan: jelaskan kapan rumah sakit perlu rata-rata lama rawat alih-alih median.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus keputusan deskriptif dan estimasi total sampel.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan konteks realistis yang sering hilang pada aturan hafalan buku teks. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan median dengan n untuk menaksir total biaya pada data yang menceng kanan.</p>

  </details>

  <details>
  <summary><h3>D. Menulis laporan ringkas sesuai audiens non-teknis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan pasangan angka (x̄, s) atau (Me, IQR) menjadi satu kalimat Bahasa Indonesia baku yang langsung dipahami pengambil keputusan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hindari jargon statistik tanpa tafsir konteks</li>
    <li>Sertakan satuan, n, dan arah keragaman</li>
    <li>Contoh format laporan eksekutif 2 kalimat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kalimat ringkasan deskriptif yang baik menjawab tiga hal: lokasi khas, lebar penyebaran khas, dan ada tidaknya nilai ekstrem yang menonjol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pola: 'Dari n = [...] [objek], nilai khasnya sebesar [Me/x̄] [satuan], dengan paruh tengah/keragaman [IQR/s] [satuan]; terdapat [k] nilai ekstrem di [...]'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ubah 'Me=6,35, IQR=1,35, maks=32,0' menjadi: 'Dari 12 karyawan divisi, separuh memperoleh gaji antara Rp5,90 juta dan Rp7,25 juta dengan nilai tengah Rp6,35 juta; satu gaji ekstrem Rp32,0 juta menarik rata-rata menjadi Rp8,58 juta.' Latihan: tulis kalimat ringkas serupa untuk hasil ujian dua kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembuatan visualisasi grafik/dashboard dibahas lengkap di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar penulisan narasi hasil pada Bab 15 dan Bab 18. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan deretan simbol x̄, s, Me, IQR tanpa konteks satuan atau kesimpulan praktis.</p>

  </details>

  <details>
  <summary><h3>E. Latihan memilih ukuran pada lima skenario nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji ketepatan pemilihan ukuran deskriptif pada lima kasus lintas bidang (kesehatan, ritel, pendidikan, cuaca, industri).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi skala dan perkiraan bentuk sebaran tiap kasus</li>
    <li>Pemilihan pasangan utama dan catatan peringatan</li>
    <li>Pengecekan apakah sifat aditif total diperlukan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keputusan yang tepat selalu konsisten dengan sifat data sekaligus pertanyaan bisnis/penelitian yang ingin dijawab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 4 kolom: Kasus, Skala/Bentuk, Ukuran Utama, Alasan Pemilihan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: (1) waktu pemulihan operasi menceng kanan → (Me, IQR); (2) diameter piston mesin presisi simetris → (x̄, s); (3) kode pos pelanggan → modus/proporsi. Latihan: lengkapi dua kasus lain (harga rumah dan skor kepuasan bintang 1–5).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup uji normalitas formal (Shapiro–Wilk dibahas pada Rumpun 04).</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembaca memetakan tabel lengkap di Bab 17. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu resep kaku '(x̄, s) untuk semua masalah' tanpa meninjau bentuk dan tujuan.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa konsistensi antara ukuran dan klaim kesimpulan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menaudit apakah klaim perbandingan dua kelompok benar-benar didukung oleh pasangan ukuran yang dipilih.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesesuaian klaim 'lebih tinggi' dengan ukuran pusat yang stabil</li>
    <li>Kesesuaian klaim 'lebih konsisten' dengan ukuran sebaran yang tepat</li>
    <li>Deteksi klaim sepihak akibat menyembunyikan pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit konsistensi memastikan ukuran yang dipakai mendukung kata sifat dalam kesimpulan (khas, rata-rata, total, konsisten, ekstrem).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan setiap klaim dengan bukti numeriknya: jika mengatakan 'mayoritas lebih cepat', wajib memakai median atau proporsi, bukan rata-rata yang tertarik ekor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila laporan mengklaim 'rata-rata gaji divisi naik 20%' padahal hanya satu manajer naik gaji sementara 11 staf tetap, maka median menunjukkan perubahan 0%. Latihan: audit dua berita pendek yang hanya mengutip kata 'rata-rata' tanpa median atau sebaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penalaran deskriptif tanpa analisis kausalitas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 sebelum bedah mendalam pengaruh pencilan di Bab 11. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan perbaikan merata pada seluruh anggota kelompok dari kenaikan rata-rata semata.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Pengaruh pencilan pada ukuran</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kepekaan (sensitivity) masing-masing ukuran pemusatan dan penyebaran ketika satu pengamatan digeser ke nilai ekstrem, serta merumuskan protokol pelaporan yang jujur.</p>

  <details>
  <summary><h3>A. Uji kepekaan satu nilai ekstrem pada x̄, Me, s, dan IQR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besarnya lonjakan setiap ukuran ketika satu pengamatan berubah drastis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep perubahan linier tak terbatas pada x̄ dan s</li>
    <li>Sifat titik patah (breakdown point) 50% pada median dan 25% pada IQR</li>
    <li>Eksperimen numerik terhitung pada satu set data</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran disebut tahan (resistant) jika perubahan besar pada sebagian kecil data hampir tidak menggeser nilainya. Titik patah (breakdown point) mengukur fraksi data minimum yang bila dirusak dapat membuat statistik bernilai tak hingga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung empat ukuran (x̄, Me, s, IQR) sebelum dan sesudah mengganti nilai maksimum dengan kelipatan besar, lalu laporkan persen perubahannya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data [4, 6, 6, 8, 10, 12, 16, 24] (n = 8): x̄ = 10,75, Me = 9,0, s = 6,58, IQR = 8,0. Bila 24 diubah menjadi 80: x̄ melonjak ke 17,75 (+65,1%), s melonjak ke 25,44 (+286,4%!), sedangkan Me tetap 9,0 (0%) dan IQR tetap 8,0 (0%). Latihan: uji perubahan bila 24 diganti 40.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengenalan konseptual breakdown point tanpa teori estimasi robust asimtotik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi langsung argumen kualitatif Bab 10A. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira satu nilai pencilan hanya sedikit memengaruhi simpangan baku karena n sudah cukup besar.</p>

  </details>

  <details>
  <summary><h3>B. Membedakan salah ketik, salah ukur, dan fenomena nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan asal mula nilai ekstrem sebelum memutuskan apakah ia diperbaiki, dianalisis terpisah, atau dipertahankan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kategori 1: kesalahan input/desimal yang dapat diverifikasi</li>
    <li>Kategori 2: anomali alat ukur atau kondisi luar prosedur</li>
    <li>Kategori 3: kejadian langka yang sah secara ilmiah/bisnis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pencilan (outlier) adalah pengamatan yang jauh menyimpang dari pola umum gugus data, tetapi kata 'pencilan' tidak otomatis berarti 'data salah'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa jejak sumber asli terlebih dahulu: cek log instrumen, formulir survei, atau satuan input. Jangan pernah menghapus data hanya karena merusak keindahan hasil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai tinggi badan 1800 cm pada survei mahasiswa jelas salah satuan (seharusnya 180 cm, dapat diperbaiki). Sebaliknya, transaksi tunggal Rp450 juta pada toko ritel merupakan pembelian institusional yang sah dan wajib dianalisis tersendiri. Latihan: klasifikasikan tiga nilai ekstrem pada data suhu, berat badan, dan gaji.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail prosedur visual pemeriksaan pencilan dibahas pada Buku 03 Bab 7–8.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan etika data sebelum membahas kesalahan umum di Bab 12. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus nilai ekstrem sah hanya agar simpangan baku tampak kecil dan rapi.</p>

  </details>

  <details>
  <summary><h3>C. Pelaporan ganda: dengan dan tanpa pencilan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan praktik transparan dengan menyajikan metrik deskriptif sebelum dan sesudah pengecualian pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan transparansi analisis ganda bagi pembaca</li>
    <li>Contoh perbandingan tabel dua baris</li>
    <li>Penjelasan tertulis mengenai jumlah dan nilai titik yang dipisahkan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas sederhana (melaporkan dengan dan tanpa pencilan) membuktikan apakah kesimpulan utama bergantung pada satu pengamatan semata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan tabel berisi kolom n, x̄, s, Me, IQR untuk 'Semua Data' dan 'Tanpa Pencilan Teridentifikasi', disertai alasan teknis pemisahan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data gaji 12 karyawan (Bab 18): Semua data (n=12): x̄ = Rp8,58 jt, s = Rp7,43 jt, Me = Rp6,35 jt. Tanpa gaji manajer Rp32,0 jt (n=11): x̄ = Rp6,45 jt, s = Rp0,95 jt, Me = Rp6,20 jt. Perhatikan s turun drastis sebesar 87,2%! Latihan: hitung ulang analisis ganda untuk waktu tunggu layanan dengan satu gangguan sistem.</p>

  <h4>Batas Cakupan</h4>
  <p>Khusus analisis deskriptif satu variabel; metode regresi robust berada di Rumpun 05.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar pelaporan kajian kasus gaji pada Bab 18. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil 'tanpa pencilan' secara diam-diam tanpa menyebut bahwa ada data yang dikeluarkan.</p>

  </details>

  <details>
  <summary><h3>D. Mengukur tarikan satu titik pada rata-rata (leverage sederhana)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung secara langsung berapa besar satu nilai ekstrem x_new menggeser rata-rata sampel x̄.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus pergeseran Δx̄ = (x_baru − x_lama) / n</li>
    <li>Semakin besar n, semakin kecil tarikan satu titik pada x̄</li>
    <li>Perbandingan dengan s yang justru tetap sensitif kuadratik</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila satu pengamatan berubah sebesar δ = x_baru − x_lama pada sampel berukuran n, maka rata-rata bergeser tepat sebesar Δx̄ = δ / n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rumus Δx̄ = δ / n untuk menaksir cepat dampak kesalahan input satu baris sebelum menghitung ulang seluruh tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada n = 20, salah ketik satu gaji Rp6 juta menjadi Rp60 juta (δ = +54 juta) menaikkan rata-rata tepat 54/20 = +Rp2,70 juta. Pada n = 200, kenaikan yang sama hanya +Rp0,27 juta. Latihan: hitung berapa besar δ yang dibutuhkan untuk menggeser rata-rata sebesar +1,0 pada n = 50.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk penggantian satu titik pada rata-rata hitung tak berbobot.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas fungsi sensitivitas statistik pada tingkat intuitif S1. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira salah ketik pada sampel besar (misal n = 100) selalu tidak berdampak pada simpangan baku atau rentang.</p>

  </details>

  <details>
  <summary><h3>E. Latihan membandingkan ketahanan empat ukuran pada data nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung perubahan persentase x̄, Me, s, dan IQR pada skenario masuknya satu data ekstrem baru.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hitung ukuran awal dari data dasar</li>
    <li>Tambahkan satu pengamatan ekstrem baru (n menjadi n+1)</li>
    <li>Susun tabel selisih absolut dan persentase perubahan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penambahan satu nilai ekstrem baru sekaligus menambah n sebesar 1 dan menyisipkan jarak besar ke kuadrat simpangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan python/kalkulator untuk memastikan ketepatan akar kuadrat dan kuartil sebelum membandingkan persentase.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data awal [10, 12, 13, 14, 15, 16] (n = 6): x̄ = 13,33, Me = 13,5, s = 2,16. Jika masuk nilai 34 (n = 7): x̄ = 16,29 (+22,1%), Me = 14,0 (+3,7%), s = 8,06 (+272,9%). Latihan: hitung perubahan IQR pada kedua kondisi tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan satu variabel tanpa uji pencilan Grubbs formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pengantar langsung evaluasi risiko kesalahan umum Bab 12. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui nilai pembagi n − 1 saat satu data baru ditambahkan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan umum ukuran deskriptif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menginventarisasi empat kekeliruan teknis paling sering terjadi dalam statistika deskriptif beserta prosedur koreksinya.</p>

  <details>
  <summary><h3>A. Memakai rata-rata untuk data berperingkat dan kode kategori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi serta memperbaiki kekeliruan merata-ratakan label nominal atau skor ordinal seolah-olah jarak antar-angkanya seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh survei kode 1/2/3/4 pada kategori pekerjaan</li>
    <li>Keterbatasan jarak tak sama pada skala Likert</li>
    <li>Solusi: modus, median, dan tabel frekuensi/persentase</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi penjumlahan dan pembagian hanya bermakna jika selisih 1 unit di seluruh rentang skala mewakili besaran yang setara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti laporan 'rata-rata kepuasan = 3,4' dengan proporsi tiap kategori (misal '62% menjawab Puas atau Sangat Puas, median = Puas').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika 50% responden menilai '1 (Sangat Kurang)' dan 50% menilai '5 (Sangat Baik)', rata-rata = 3 ('Netral') menyembunyikan polarisasi penuh. Latihan: perbaiki kesimpulan laporan yang merata-ratakan nomor kode wilayah pengiriman.</p>

  <h4>Batas Cakupan</h4>
  <p>Diskusi kontroversi psikometri skala Likert multi-butir dibahas pada bidang Psikologi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengulang kembali prinsip skala pengukuran Bab 1B dalam bentuk audit kesalahan. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan 'pelanggan bersikap netral' padahal jawaban terbelah ekstrem di dua ujung skala.</p>

  </details>

  <details>
  <summary><h3>B. Salah membagi n alih-alih n − 1 pada varians sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan rumus varians sampel s² (pembagi n − 1) dari varians populasi σ² (pembagi N) serta menghitung besarnya bias kurang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan derajat bebas berkurang satu karena μ diganti x̄</li>
    <li>Besar selisih faktor n / (n − 1) pada sampel kecil vs. besar</li>
    <li>Cara memeriksa rumus yang dipakai spreadsheet (VAR.S vs. VAR.P)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena data sampel cenderung lebih dekat ke x̄ dibanding ke μ sejati, pembagi n menghasilkan taksiran varians yang terlalu kecil secara sistematis sebesar faktor (n − 1)/n.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek selalu apakah data mencakup seluruh populasi target atau hanya sampel. Bila sampel, wajib pakai pembagi n − 1 (fungsi VAR.S / STDEV.S).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sampel [10, 14, 18, 22] (n = 4, SS = 80): s² benar = 80/3 = 26,67 (s = 5,16), sedangkan jika salah dibagi 4 didapat 20,00 (terlalu kecil 25%!). Pada n = 100, selisihnya menyusut menjadi 1%. Latihan: hitung rasio galat antara pembagi n dan n − 1 untuk n = 5 dan n = 25.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya menunjukkan perbandingan faktor aljabar tanpa pembuktian ekspektasi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin ketepatan penggunaan Bab 8A pada seluruh latihan dan perangkat lunak. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tombol kalkulator σ_n saat mengerjakan soal sampel kecil tanpa sadar.</p>

  </details>

  <details>
  <summary><h3>C. Mencampur satuan dan salah tafsir satuan varians</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan dan memperbaiki kesalahan pencampuran satuan (gram vs. kilogram, rupiah vs. jutaan rupiah) serta kekeliruan membaca satuan kuadrat varians.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan konsistensi satuan tunggal sebelum menghitung</li>
    <li>Bahaya mencampur data ribuan dan jutaan rupiah dalam satu kolom</li>
    <li>Satuan s² adalah kuadrat satuan asli, sehingga selalu tafsirkan s</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran statistik hanya sah bila seluruh x_i dinyatakan dalam satu satuan identik. Varians memiliki dimensi [satuan]², bukan [satuan].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seragamkan seluruh angka di tahap pembersihan data sebelum menghitung x̄, Me, IQR, atau s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu nilai berat paket 1,5 kg salah dicatat sebagai 1,5 di antara data gram [800, 950, 1200] sehingga rata-rata anjlok dari 1112,5 g menjadi 737,9 g! Latihan: identifikasi satuan untuk rata-rata, varians, simpangan baku, dan CV dari data lama belajar dalam jam.</p>

  <h4>Batas Cakupan</h4>
  <p>Konversi satuan fisik dasar tanpa analisis dimensional lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan pentingnya prosedur verifikasi satuan dari Bab 2E dan Bab 8A. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan 'varians nilai sebesar 25 poin' (kurang kuadrat) atau menjumlahkan rata-rata + varians.</p>

  </details>

  <details>
  <summary><h3>D. Daftar periksa koreksi cepat empat langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan daftar periksa koreksi terstruktur sebelum menyerahkan laporan atau hasil perhitungan deskriptif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: cek skala pengukuran dan satuan seragam</li>
    <li>Langkah 2: cek rumus pembagi n − 1 vs. N dan konvensi kuartil</li>
    <li>Langkah 3: cek urutan data, batas min–maks, serta x̄ vs. Me</li>
    <li>Langkah 4: cek kehadiran pencilan dan kalimat kesimpulan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit diri empat langkah mencegah sebagian besar kesalahan aritmetika maupun konseptual dalam analisis deskriptif dasar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan daftar periksa berurutan setiap kali menyelesaikan latihan Bab 13–15 dan kajian kasus Bab 18.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada audit laporan 'rata-rata kelas 82, rentang 15–98, s = 55', cek langkah 3 langsung mendeteksi kejanggalan karena s = 55 > R/2 = 41,5 (pasti ada salah hitung akar atau lupa membagi n − 1). Latihan: terapkan daftar periksa pada satu pengerjaan soal data berkelompok.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu manual tingkat S1 awal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh konsep korektif sebelum blok latihan intensif Bab 13–15. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung percaya pada angka akhir dari rumus tanpa mengecek kewajaran rentang dan satuannya.</p>

  </details>

  <details>
  <summary><h3>E. Pencatatan hasil audit kesalahan dengan contoh perbaikan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menuliskan log temuan kesalahan, penyebab, dan nilai perbaikan yang terverifikasi secara ringkas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Format 3 kolom: Temuan Salah, Penyebab, Perbaikan Benar</li>
    <li>Pentingnya menjaga riwayat koreksi bagi tim penulis/analis</li>
    <li>Pencegahan berulangnya kesalahan yang sama</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catatan perbaikan yang baik menunjukkan angka lama, alasan salah, dan angka baru beserta cara memverifikasinya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menemukan ketidaksesuaian, tuliskan selisihnya dan hitung ulang dari baris pertama bukan menambal angka akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Temuan: rata-rata gabungan Kelas A (n=10, x̄=60) dan Kelas B (n=40, x̄=80) ditulis 70. Penyebab: rata-rata tak berbobot. Perbaikan: (600 + 3200)/50 = 76,0. Latihan: buat catatan perbaikan serupa untuk kesalahan tepi bawah median berkelompok.</p>

  <h4>Batas Cakupan</h4>
  <p>Dokumentasi kerja deskriptif dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Melatih kedisiplinan pelaporan sebelum kajian kasus Bab 18. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus angka salah begitu saja tanpa mencatat akar penyebab sehingga kesalahan yang sama terulang.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan pemusatan</h2></summary>

<p><strong>Catatan:</strong> Bab latihan terpadu ini melatih perhitungan x̄, Me, Mo, rata-rata berbobot, dan interpolasi berkelompok secara bertingkat lengkap dengan kunci pembahasan ringkas.</p>

  <details>
  <summary><h3>A. Paket soal pemusatan data tunggal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan soal perhitungan x̄, Me, dan Mo pada tiga gugus data tunggal berbeda ukuran dan bentuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Soal 1: data simetris n ganjil</li>
    <li>Soal 2: data menceng kanan n genap</li>
    <li>Soal 3: data dengan dua modus (bimodal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap gugus data menuntut pengurutan tepat, pembulatan konsisten dua desimal, dan komentar singkat bentuk sebaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan berurutan tanpa melihat kunci: urutkan data → hitung Σx_i → tentukan x̄, Me, Mo → bandingkan posisi ketiganya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Paket latihan: (1) [12, 15, 18, 21, 24] → x̄ = Me = 18; (2) [10, 12, 12, 14, 18, 42] → x̄ = 18,00, Me = 13,00, Mo = 12; (3) [3, 4, 4, 6, 8, 8, 9] → bimodal 4 dan 8, x̄ = 6,00, Me = 6. Latihan lanjutan: hitung rata-rata terpangkas 1 data ujung pada soal (2).</p>

  <h4>Batas Cakupan</h4>
  <p>Seluruh soal berfokus pada ukuran pemusatan tanpa perhitungan varians.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan langsung materi Bab 2, Bab 4, dan Bab 5. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurutkan data sebelum mencari median pada soal dengan urutan acak.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal pemusatan data berkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung x̄_kel, Me_kel, dan Mo_kel dari tabel distribusi frekuensi berkelompok.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan kolom titik tengah m_j dan frekuensi kumulatif F_kum</li>
    <li>Perhitungan coding u_j untuk verifikasi silang x̄_kel</li>
    <li>Interpolasi linear median dan modus dengan tepi bawah tepat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga ukuran berkelompok wajib berada di sekitar kelas pusat data dan konsisten dengan arah kemencengan tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tepi bawah L = batas bawah − 0,5 untuk data bulat; pastikan N = Σf_j benar sebelum membagi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel berat paket (kg): 1–5 (f=6), 6–10 (f=14), 11–15 (f=10), 16–20 (f=10), N = 40. Titik tengah [3, 8, 13, 18] memberi x̄_kel = (18+112+130+180)/40 = 11,00 kg; kelas median 6–10 (F_kum=6, f=14, L=5,5, p=5) memberi Me_kel = 5,5 + (14/14)·5 = 10,50 kg; kelas modus 6–10 memberi Mo_kel = 5,5 + (8/(8+4))·5 = 8,83 kg. Latihan: cek hubungan empiris Pearson.</p>

  <h4>Batas Cakupan</h4>
  <p>Lebar kelas seragam p = 5 tanpa kelas terbuka.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan gabungan Bab 3, Bab 4C, dan Bab 5C. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas bawah kelas (6) alih-alih tepi bawah (5,5) pada interpolasi median dan modus.</p>

  </details>

  <details>
  <summary><h3>C. Paket soal rata-rata gabungan dan berbobot</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah kontekstual yang melibatkan penggabungan beberapa kelompok berbeda ukuran dan pembobotan skor.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rata-rata gabungan tiga shift kerja</li>
    <li>Mencari nilai rata-rata satu kelompok yang hilang (masalah invers)</li>
    <li>Nilai akhir kuliah berbasis bobot persen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dasar penggabungan adalah Σ(n_j x̄_j) = (Σn_j) · x̄_gab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah setiap kelompok menjadi total jumlah nilai T_j = n_j·x̄_j terlebih dahulu sebelum menjumlahkan atau mencari nilai yang belum diketahui.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga shift memproduksi rata-rata 40 unit (n=10), 50 unit (n=15), dan 60 unit (n=5). Total produksi = 400+750+300 = 1450 untuk 30 hari, sehingga x̄_gab = 1450/30 = 48,33 unit. Latihan invers: jika diinginkan x̄_gab = 50, berapa rata-rata yang harus dicapai shift ketiga (n=5)?</p>

  <h4>Batas Cakupan</h4>
  <p>Penggabungan kelompok saling lepas tanpa bobot tambahan di luar ukuran n_j.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2C dalam skenario nyata operasional. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung (40+50+60)/3 = 50 tanpa memperhitungkan ukuran n masing-masing shift.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek kewajaran hasil</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kunci jawaban paket latihan Bab 13A–13C memakai uji batas, uji keseimbangan, dan perbandingan empiris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi x̄_kel Bab 13B dengan metode coding</li>
    <li>Uji keseimbangan Σ(x_i − x̄) = 0</li>
    <li>Audit ketepatan tepi kelas 5,5 vs. 10,5</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap jawaban latihan harus lulus cek balik numerik agar bebas salah ketik maupun salah rumus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua jalur perhitungan berbeda (misal rumus langsung vs. coding) untuk memastikan hasil identik hingga desimal kedua.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 13B, pilih m_0 = 8 (u = [−1, 0, +1, +2]): Σf·u = −6+0+10+20 = 24, maka x̄_kel = 8 + 5·(24/40) = 11,00 kg (cocok!). Median 10,50 jatuh tepat di batas atas kelas 6–10 karena F_kum tepat = 20 = N/2. Latihan: verifikasi jawaban invers shift ketiga (70 unit).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan manual tanpa skrip otomatis.</p>

  <h4>Keterkaitan</h4>
  <p>Menanamkan kebiasaan verifikasi diri dari Bab 2E dan Bab 4F. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Berhenti pada angka akhir pertama tanpa melakukan pengecekan silang sederhana.</p>

  </details>

  <details>
  <summary><h3>E. Latihan singkat transformasi skala pada rata-rata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi rata-rata baru setelah penyesuaian bonus tetap dan faktor skala persentase tanpa menghitung ulang data mentah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bonus tetap +b menggeser x̄ sebesar +b</li>
    <li>Kenaikan persentase r% mengalikan x̄ dengan (1 + r/100)</li>
    <li>Gabungan keduanya dalam satu transformasi linear</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika x̄_lama diketahui dan tiap nilai diubah menjadi y_i = a·x_i + b, maka ȳ = a·x̄_lama + b berlaku eksak.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan nilai a dan b sesuai urutan kebijakan (misal kenaikan persen dulu baru bonus tetap, atau sebaliknya).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gaji rata-rata awal Rp6,0 juta. Kebijakan A: naik 10% lalu bonus Rp0,5 juta → ȳ_A = 1,1(6,0) + 0,5 = Rp7,10 juta. Kebijakan B: bonus Rp0,5 juta dulu lalu naik 10% → ȳ_B = 1,1(6,5) = Rp7,15 juta. Latihan: selidiki mengapa median mengikuti transformasi yang sama persis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada transformasi seragam untuk seluruh pengamatan.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 2B dengan contoh perbandingan urutan kebijakan. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kenaikan persen diikuti bonus tetap memberi hasil sama dengan bonus tetap diikuti kenaikan persen.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa sebaran nilai dari selisih x̄, Me, dan Mo</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan perbandingan ketiga hasil pemusatan Bab 13A–13B untuk menyimpulkan arah kemencengan secara konsisten.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek arah Mo < Me < x̄ pada tabel berat paket Bab 13B</li>
    <li>Penilaian apakah perbedaan cukup besar atau sekadar kebetulan kecil</li>
    <li>Menulis kalimat simpulan arah ekor sebaran</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tabel berat paket Bab 13B diperoleh Mo = 8,83 < Me = 10,50 < x̄ = 11,00 kg, menunjukkan ekor kanan memanjang ke arah kelas 16–20 kg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan ketiga nilai berurutan bersama arah kemencengan dan rekomendasi ukuran utama (median atau rata-rata).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena data berat paket menceng kanan (x̄ − Mo = 2,17 kg), laporan operasional mengenai 'berat khas' sebaiknya mengutip median 10,50 kg, sementara perencanaan muatan truk tetap menggunakan rata-rata 11,00 kg. Latihan: tentukan pola kemencengan untuk data [2, 8, 9, 9, 10, 10, 10].</p>

  <h4>Batas Cakupan</h4>
  <p>Penilaian arah sebaran awal berbasis statistik ringkas sebelum visualisasi histogram Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan membuka blok latihan penyebaran Bab 14. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan sebaran pasti simetris hanya karena x̄ dan Me hanya berselisih tipis tanpa memeriksa bentuk histogramnya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Latihan penyebaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih perhitungan lengkap rentang, kuartil, IQR, varians sampel, simpangan baku, CV, serta skor-z dari data tunggal maupun tabel berkelompok.</p>

  <details>
  <summary><h3>A. Paket soal rentang, kuartil, dan IQR</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung R, Q_1, Q_2, Q_3, IQR, dan pagar pencilan 1,5·IQR pada data tunggal terurut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurutan teliti sebelum pemetaan kuartil</li>
    <li>Penerapan konvensi Tukey untuk Q_1 dan Q_3</li>
    <li>Pengujian ada tidaknya kandidat pencilan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkuman penyebaran robust menggabungkan (Me, IQR) dengan pemeriksaan pagar [Q_1 − 1,5·IQR, Q_3 + 1,5·IQR].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data → cari Min, Q_1, Me, Q_3, Maks → hitung R dan IQR → uji batas pagar bawah dan atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data jumlah cacat per minggu: [1, 2, 2, 3, 4, 5, 6, 18] (n = 8). Diperoleh Min=1, Q_1=2, Me=3,5, Q_3=5,5, Maks=18; R=17, IQR=3,5. Pagar atas = 5,5 + 1,5(3,5) = 10,75, sehingga nilai 18 terdeteksi sebagai kandidat pencilan. Latihan: hitung ulang tanpa nilai 18 (n=7).</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi Tukey; catat bahwa perangkat lunak tipe 7 bisa menghasilkan Q_3 sedikit berbeda.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji materi Bab 6 dan Bab 7 secara menyeluruh. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai Maks − Q_3 sebagai pengganti IQR.</p>

  </details>

  <details>
  <summary><h3>B. Paket soal varians dan simpangan baku sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung SS, s², dan s melalui metode definisi maupun rumus cepat untuk menguji ketepatan digit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tabel kerja 3 kolom: x_i, (x_i − x̄), (x_i − x̄)²</li>
    <li>Verifikasi silang memakai rumus Σx_i² − (Σx_i)²/n</li>
    <li>Pengecekan kewajaran R/4 dan satuan akhir</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penguasaan rumus definisi dan rumus cepat memastikan keandalan hitung manual tanpa ketergantungan penuh pada kalkulator statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan soal dengan dua metode dan pastikan nilai SS identik sebelum membagi dengan n − 1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data waktu reaksi (detik): [2, 3, 4, 5, 6] (n = 5, x̄ = 4). SS = 4+1+0+1+4 = 10, s² = 10/4 = 2,50 detik², s = √2,50 = 1,58 detik. Cek cepat: Σx² = 90, SS = 90 − 20²/5 = 10 (cocok). Cek R/4 = 4/4 = 1,00 (wajar). Latihan: hitung s² dan s untuk [10, 12, 15, 18, 20].</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sampel kecil untuk kejelasan kerja manual.</p>

  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 8A–8B. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan s = 2,50 karena lupa mengambil akar kuadrat dari varians s².</p>

  </details>

  <details>
  <summary><h3>C. Paket soal campuran CV, QCD, dan skor-z</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan dan menghitung ukuran perbandingan relatif yang tepat untuk membandingkan dua konteks data berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan konsistensi dua lini produksi berbeda rata-rata (CV)</li>
    <li>Pembandingan skor peserta dari dua ujian berbeda (z-score)</li>
    <li>Pengukuran dispersi relatif bermuatan pencilan (QCD)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pilih CV untuk data rasio simetris, skor-z untuk membandingkan satu titik individu, dan QCD untuk data menceng nonnegatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan perhitungan lalu tulis satu kalimat keputusan eksplisit (mana lebih stabil / mana lebih unggul relatif).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mesin P mengisi botol (x̄=500 mL, s=5 mL → CV=1,0%), Mesin Q mengisi drum (x̄=2000 mL, s=16 mL → CV=0,8%). Mesin Q lebih konsisten secara relatif. Sementara botol 512 mL dari Mesin P memiliki z = (512−500)/5 = +2,40 (mulai tak biasa). Latihan: hitung QCD untuk data [1, 2, 2, 3, 4, 5, 6, 18].</p>

  <h4>Batas Cakupan</h4>
  <p>Perbandingan deskriptif tanpa pengujian hipotesis statistik.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 9 secara terpadu. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan Mesin P lebih konsisten semata-mata karena 5 mL < 16 mL.</p>

  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur paket penyebaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa langkah penyelesaian Bab 14A–14C beserta perangkap aritmetika yang paling sering muncul.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi pertidaksamaan 0 ≤ IQR ≤ R</li>
    <li>Verifikasi hasil pembagi n − 1 bukan n</li>
    <li>Pencatatan kembali satuan akhir pada setiap jawaban</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketelitian prosedural pada pembagi, tanda kuadrat, dan akar menjaga keakuratan hasil hingga dua desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai tiga titik rawan: urutan data saat mencari kuartil, tanda minus yang hilang sebelum dikuadratkan, dan penarikan akar s = √s².</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Bab 14A, 0 ≤ 3,5 ≤ 17 (valid); bila lupa mengurutkan, IQR bisa tampak negatif atau melebihi R. Pada Bab 14B, membagi SS = 10 dengan 5 menghasilkan 2,00 (salah untuk sampel, harusnya 2,50). Latihan: audit hasil hitungan CV jika salah memakai varians alih-alih simpangan baku.</p>

  <h4>Batas Cakupan</h4>
  <p>Kunci pembahasan untuk latihan manual S1 dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengukuhkan kendali mutu dari Bab 12D. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai varians s² di dalam rumus koefisien variasi atau skor-z alih-alih simpangan baku s.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa kewajaran sebaran nilai pada data berkelompok</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung serta memvalidasi simpangan baku berkelompok dari tabel berat paket Bab 13B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan s²_kel dari titik tengah m_j dan x̄_kel = 11,00</li>
    <li>Pengecekan batas R/4 sebagai pembanding kasar</li>
    <li>Komentar keterpaduan dengan IQR berkelompok</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai s_kel harus konsisten dengan lebar total tabel dan masuk akal menurut rasio perkiraan R/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Σf_j(m_j − x̄_kel)², bagi N − 1, tarik akar, dan bandingkan dengan seperempat rentang tepi luar tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tabel berat paket Bab 13B (N=40, x̄_kel=11,00, m=[3,8,13,18], f=[6,14,10,10]): SS = 6(64)+14(9)+10(4)+10(49) = 384+126+40+490 = 1040. Maka s²_kel = 1040/39 = 26,67 dan s_kel = 5,16 kg. Rentang tepi 20,5 − 0,5 = 20 kg sehingga R/4 = 5,0 kg (sangat dekat!). Latihan: hitung Q_1, Q_3, dan IQR berkelompok untuk tabel ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan koreksi Sheppard untuk keragaman berkelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan latihan Bab 13B dan Bab 8C secara penuh. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui x̄_kel saat menghitung simpangan (m_j − x̄_kel) sehingga hasil SS membengkak.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Soal cerita nilai ujian dua kelas</h2></summary>

<p><strong>Catatan:</strong> Bab studi soal cerita ini membandingkan kinerja dua kelas yang memiliki rata-rata dan median identik tetapi sebaran jauh berbeda, guna memperlihatkan kekuatan analisis gabungan lokasi–penyebaran.</p>

  <details>
  <summary><h3>A. Membaca dan memeriksa kelengkapan data dua kelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi ukuran sampel, skala penilaian, rentang sah (0–100), dan kelengkapan catatan nilai Kelas A serta Kelas B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengecekan tidak ada nilai di luar interval [0, 100]</li>
    <li>Pemastian ukuran sampel n_A = n_B = 10</li>
    <li>Pengurutan kedua gugus data secara paralel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap pembacaan awal memastikan kedua kelompok benar-benar sebanding dalam instrumen ujian, satuan skor, dan jumlah peserta.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan kedua himpunan secara berdampingan dan periksa nilai terkecil serta terbesarnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas A (n=10): [68, 70, 72, 74, 75, 75, 76, 78, 80, 82]. Kelas B (n=10): [45, 55, 62, 70, 75, 75, 84, 90, 94, 100]. Kedua gugus valid di dalam rentang 0–100. Latihan: cek secara cepat apakah ada potensi salah ketik dari urutan nilai kedua kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Studi kasus sintetis skala kecil untuk kejelasan perhitungan tangan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tahap pembersihan dan pengenalan data dari Bab 1 dan Bab 12. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membandingkan statistik dua kelas tanpa memastikan apakah soal ujian dan skalanya sama.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung pasangan ukuran lengkap kedua kelas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung x̄, Me, R, IQR, s², dan s untuk Kelas A dan Kelas B secara akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi x̄_A = x̄_B = 75,0 dan Me_A = Me_B = 75,0</li>
    <li>Perhitungan s_A dan s_B dengan pembagi n − 1 = 9</li>
    <li>Perhitungan R dan IQR untuk memperkuat hasil</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menampilkan enam metrik berdampingan dalam satu tabel ringkas memudahkan perbandingan langsung antarkelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total Σx_i, kuadrat simpangan SS, lalu bagi 9 untuk s² dan tarik akar untuk s.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas A: x̄=75, Me=75, R=14, Q_1=72, Q_3=78 (IQR=6), SS=168, s²=18,67, s=4,32. Kelas B: x̄=75, Me=75, R=55, Q_1=62, Q_3=90 (IQR=28), SS=2786, s²=309,56, s=17,59. Latihan: hitung koefisien variasi CV kedua kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Menggunakan konvensi kuartil Tukey (median eksklusif) secara konsisten.</p>

  <h4>Keterkaitan</h4>
  <p>Memadukan seluruh rumus inti Bab 2, Bab 4, Bab 6, Bab 7, dan Bab 8. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan performa kedua kelas sama persis hanya karena angka pemusatannya identik.</p>

  </details>

  <details>
  <summary><h3>C. Membandingkan pemerataan dan risiko ketidaktuntasan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai perbedaan praktis antara homogenitas Kelas A dan polarisasi Kelas B dengan ambang KKM 70.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan rasio simpangan baku s_B / s_A ≈ 4,07 kali</li>
    <li>Hitung proporsi siswa di bawah KKM 70 di masing-masing kelas</li>
    <li>Perbandingan proporsi siswa unggul (≥ 90)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran penyebaran yang besar dapat berarti sekaligus lebih banyak siswa gagal dan lebih banyak siswa sangat unggul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Padukan metrik penyebaran (s, IQR) dengan persentase melampaui ambang batas keputusan (misal KKM 70).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di Kelas A, hanya 1/10 siswa (10%) di bawah KKM 70 dan 0% mencapai ≥ 90. Di Kelas B, 3/10 siswa (30%) di bawah KKM 70 tetapi 3/10 siswa (30%) justru meraih ≥ 90. Latihan: hitung persentase siswa dalam rentang ideal 70–85 di tiap kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Evaluasi deskriptif tanpa uji beda proporsi atau uji F varians.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan kekuatan keputusan berbasis pasangan (lokasi, penyebaran). Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan Kelas B selalu 'lebih buruk' padahal sebarannya mencerminkan kelompok yang butuh diferensiasi pengajaran.</p>

  </details>

  <details>
  <summary><h3>D. Menyimpulkan rekomendasi pembelajaran untuk pengajar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan simpulan dan saran tindak lanjut yang berbeda untuk Kelas A dan Kelas B.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rekomendasi Kelas A: pengayaan serentak bertahap</li>
    <li>Rekomendasi Kelas B: pembelajaran berdiferensiasi (remedial + pengayaan)</li>
    <li>Bahasa simpulan berbasis bukti angka</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simpulan statistik yang baik selalu diterjemahkan ke tindakan nyata yang sesuai dengan pola data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis 1 paragraf perbandingan netral diikuti 1 butir aksi spesifik untuk masing-masing kelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kelas A (x̄=75, s=4,32) siap naik ke materi lanjutan secara klasikal. Kelas B (x̄=75, s=17,59) sebaiknya dibagi dua jalur sementara: remedial dasar bagi kelompok 45–62 dan proyek pengayaan bagi kelompok 90–100. Latihan: tulis saran berbeda bila ambang KKM dinaikkan menjadi 75.</p>

  <h4>Batas Cakupan</h4>
  <p>Saran pedagogis kontekstual tingkat deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan hitung dengan komunikasi efektif Bab 10D. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Memberi rekomendasi remedial yang sama persis untuk kedua kelas hanya karena rata-ratanya sama 75.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil perbandingan dalam tabel ringkas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel perbandingan dua kelas beserta catatan metrik, konvensi kuartil, dan simpulan satu baris.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kolom Kelas A vs. Kelas B vs. Selisih/Rasio</li>
    <li>Pencantuman n, konvensi pembagi s (n−1), dan konvensi IQR</li>
    <li>Kelengkapan ambang KKM yang dipakai</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel perbandingan terstandar memungkinkan orang lain memeriksa ulang seluruh klaim tanpa membaca narasi panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cantumkan keterangan kecil di bawah tabel mengenai n, rumus kuartil, dan sumber data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Baris ringkas utama: Lokasi (x̄: 75 vs 75; Me: 75 vs 75), Sebaran (s: 4,32 vs 17,59 [4,07×]; IQR: 6 vs 28 [4,67×]), Di bawah KKM 70 (10% vs 30%). Latihan: tambahkan baris skor-z untuk siswa bernilai 82 di kedua kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Format tabel statis Markdown/HTML untuk laporan ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi latihan langsung sebelum kajian kasus Bab 18. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat tabel perbandingan tanpa menuliskan ukuran sampel n dan ambang batas yang digunakan.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Menaksir keragaman data</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih intuisi dan heuristik cepat untuk menaksir simpangan baku serta menilai kewajaran keragaman suatu gugus data sebelum maupun sesudah perhitungan formal.</p>

  <details>
  <summary><h3>A. Aturan taksiran cepat s ≈ R / 4 dan batasnya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memakai aturan rentang dibagi empat untuk memperkirakan besaran simpangan baku pada sebaran hampir simetris berukuran sedang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa R/4 sering akurat untuk n ≈ 10–30 pada data lonceng</li>
    <li>Kecenderungan R/6 lebih tepat pada n sangat besar (> 100)</li>
    <li>Kegagalan aturan R/4 pada data berpencilan ekstrem</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Heuristik rentang menyatakan bahwa pada sebaran unimodal simetris, sebagian besar data (±95%) berada dalam 4 simpangan baku (x̄ ± 2s), sehingga s ≈ R/4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan Min dari Maks lalu bagi 4 untuk memperoleh taksiran cepat; gunakan pembagi 6 bila n > 100 dan sebaran mendekati Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kelas A (n=10, R=14): R/4 = 3,50 vs. s asli = 4,32. Pada data gaji bermuatan pencilan Rp32 juta (n=12, R=26,8): R/4 = 6,70 mendekati s=7,43 tetapi sangat menyesatkan dibanding s=0,95 tanpa pencilan. Latihan: uji R/4 dan R/6 pada dua sebaran simetris buatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya alat uji kewajaran cepat, bukan pengganti perhitungan resmi s.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas aturan empiris Bab 8E menjadi alat estimasi cepat. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hasil R/4 sebagai simpangan baku resmi dalam laporan akhir.</p>

  </details>

  <details>
  <summary><h3>B. Menaksir s dari IQR pada data sedikit miring</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan hubungan s ≈ IQR / 1,35 untuk memperoleh taksiran keragaman yang tahan terhadap gangguan pencilan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal angka 1,349 dari kuartil Normal baku (±0,6745σ)</li>
    <li>Kegunaan IQR/1,35 untuk mengecek apakah s terdistorsi ekor</li>
    <li>Perbandingan s_asli vs. IQR/1,35 sebagai indikator ekor berat</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika data mendekati Normal, berlaku s ≈ IQR / 1,349 (≈ 0,74·IQR). Apabila s_asli jauh lebih besar daripada IQR/1,35, curigai adanya pencilan atau ekor berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung IQR, bagi 1,35, lalu hitung rasio s_asli / (IQR/1,35). Rasio > 1,5 menandakan ekor sebaran lebih berat dari Normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kelas A: IQR=6 → IQR/1,35 = 4,44 vs. s asli = 4,32 (rasio 0,97, sangat dekat Normal). Pada data gaji (n=12): IQR=1,35 → IQR/1,35 = 1,00 vs. s asli = 7,43 (rasio 7,43, alarm keras adanya pencilan!). Latihan: terapkan uji ini pada Kelas B (IQR=28, s=17,59).</p>

  <h4>Batas Cakupan</h4>
  <p>Konstanta 1,349 berasal dari kurva Normal baku teoretis.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7B dan Bab 8A sebagai uji diagnostik cepat. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan rasio s/(IQR/1,35) saat memeriksa keberadaan pencilan.</p>

  </details>

  <details>
  <summary><h3>C. Menguji kewajaran s pada data terikat batas [a, b]</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas atas matematis simpangan baku untuk data yang seluruhnya berada di dalam selang tertutup [a, b].</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas atas absolut Popoviciu: s ≤ (b − a) / 2</li>
    <li>Kapan s mencapai maksimum (seluruh data terbelah 50% di a dan 50% di b)</li>
    <li>Deteksi instan angka s yang mustahil secara matematis</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sembarang data di dalam selang [a, b] (misal nilai ujian 0–100), simpangan baku populasi tidak mungkin melampaui (b − a)/2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap angka s yang Anda temukan terhadap (Maks − Min)/2. Jika s > (Maks − Min)/2 (dengan koreksi sampel kecil), dipastikan terdapat kekeliruan hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada nilai ujian berskala 0–100, σ ≤ 50. Laporan yang menyebut simpangan baku nilai ujian = 62 pasti keliru (kemungkinan itu varians atau salah ketik). Latihan: tentukan batas atas varians dan simpangan baku pada survei skala 1–5.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas Popoviciu bersifat sangat longgar pada sebaran lonceng, dipakai sebagai filter salah hitung ekstrem.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi batas cek aritmetika pada Bab 12D. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima angka simpangan baku yang secara fisik melampaui separuh rentang skala maksimum data.</p>

  </details>

  <details>
  <summary><h3>D. Menaksir keragaman dari rata-rata dua gugus ekstrem</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan sebaran rapat vs. tersebar melalui visual mental penempatan titik di garis bilangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua data terkumpul di pusat → s mendekati 0</li>
    <li>Data tersebar merata di [0, L] → s ≈ L / √12 ≈ 0,289L</li>
    <li>Data terbelah dua kutub di 0 dan L → s ≈ 0,5L</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sebaran Seragam kontinu pada [a, b], simpangan baku teoretisnya tepat (b − a)/√12 ≈ 0,289(b − a).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tiga patokan cepat: rapat (≪ 0,29R), merata (≈ 0,29R), dan bipolar/dua kutub (≈ 0,50R).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila skor 0–100 tersebar benar-benar acak merata, s akan dekat 28,9. Bila s = 48, itu indikasi kuat skor terpolarisasi ekstrem di sekitar 0 dan 100. Latihan: perkirakan bentuk sebaran dari data [0, 100] jika s = 12.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai pembanding heuristik tanpa uji kebaikan suai.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi hubungan angka s dengan bentuk sebaran Buku 03. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sebaran merata pada [0, 100] memiliki simpangan baku sekitar 50.</p>

  </details>

  <details>
  <summary><h3>E. Latihan audit kewajaran lima klaim simpangan baku</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai apakah lima angka simpangan baku dari skenario berbeda wajar, terlalu kecil, atau mustahil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bandingkan dengan batas atas R/2 dan taksiran R/4</li>
    <li>Periksa kesesuaian satuan dan konteks fisik</li>
    <li>Tentukan kemungkinan kesalahan bila klaim tak wajar</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kemampuan menilai angka secara kritis sama pentingnya dengan kemampuan menghitungnya dari rumus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk setiap klaim, tulis: 'Wajar' atau 'Mencurigakan', beserta bukti batas R/4 atau R/2 dan dugaan sumber galat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Klaim: 'Tinggi 20 mahasiswa (155–185 cm) memiliki s = 45 cm' → Mustahil (batas atas 15 cm; kemungkinan salah belum ditarik akar dari varians ≈ 45–64 cm² atau salah satuan mm). Latihan: evaluasi 'Gaji 10 staf (5–8 juta) memiliki s = 0,01 juta' dan 'Skor tes (0–10) memiliki s = 4,8'.</p>

  <h4>Batas Cakupan</h4>
  <p>Latihan penalaran numerik cepat tanpa perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan ketajaman audit laporan sesuai Bab 12. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerima keluaran statistik tanpa membandingkannya dengan rentang nyata fenomena.</p>

  </details>

  <details>
  <summary><h3>F. Memeriksa keterkaitan keragaman dengan ukuran sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan sifat stabil simpangan baku s terhadap perubahan n dari rentang R yang cenderung terus membesar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa R cenderung naik saat n bertambah dari 10 ke 1000</li>
    <li>Mengapa s menaksir parameter konstan σ dan stabil seiring n naik</li>
    <li>Implikasi bagi perbandingan kelompok berbeda ukuran sampel</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang sampel R merupakan fungsi monoton tak turun terhadap penambahan pengamatan baru, sedangkan simpangan baku sampel s berpusat stabil di sekitar σ populasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan membandingkan rentang R secara langsung antara dua kelompok jika ukuran sampel n_1 jauh berbeda dari n_2; gunakan s atau IQR.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kelas kecil (n=10) dibandingkan dengan gabungan angkatan (n=300), rentang angkatan hampir pasti jauh lebih lebar meski variabilitas per individu sama. Latihan: jelaskan mengapa IQR juga jauh lebih stabil terhadap perubahan n dibanding R.</p>

  <h4>Batas Cakupan</h4>
  <p>Bukti konvergensi formal s → σ berada di cabang Probabilitas (Hukum Bilangan Besar).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penghubung halus menuju statistika inferensial Rumpun 02–03. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan angkatan besar lebih 'tidak homogen' hanya karena nilai rentangnya lebih besar dari satu kelas kecil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Tabel ukuran dan pemakaiannya</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum seluruh ukuran pemusatan, letak, penyebaran, dan perbandingan relatif dari Bab 1–16 ke dalam matriks keputusan yang ringkas dan siap cetak.</p>

  <details>
  <summary><h3>A. Kolom ukuran, notasi, rumus inti, dan satuan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun katalog baku nama ukuran, notasi standar (x̄, Me, Mo, Q_i, R, IQR, s², s, CV, QCD, z), rumus, dan dimensinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengelompokan: Pemusatan, Letak, Penyebaran, Relatif</li>
    <li>Konsistensi simbol sampel vs. populasi</li>
    <li>Kolom satuan asli, kuadrat, atau tak bersatuan</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks rujukan cepat meminimalkan salah pilih notasi maupun salah satuan saat menganalisis dataset baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel terstruktur dengan kolom: Ukuran, Notasi, Rumus Inti, Satuan, dan Fungsi Utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh baris: Varians sampel | s² | Σ(x_i−x̄)²/(n−1) | [satuan]² | Dasar hitung s; Simpangan baku | s | √s² | [satuan] | Sebaran di sekitar x̄; CV | CV | (s/x̄)×100% | % (tanpa satuan) | Beda satuan/skala. Latihan: lengkapi baris Me, IQR, dan z-score.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya memuat ukuran deskriptif satu peubah dari Buku 02.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh notasi inti Bab 2 hingga Bab 9. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur notasi populasi (μ, σ) dengan statistik sampel (x̄, s) dalam satu tabel tanpa keterangan.</p>

  </details>

  <details>
  <summary><h3>B. Kolom kepekaan pada pencilan dan titik patah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan tingkat ketahanan setiap ukuran terhadap nilai ekstrem beserta nilai titik patah (breakdown point) kualitatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelompok tahan/robust: Me, Q_i, IQR, Mo, QCD</li>
    <li>Kelompok peka/sensitif: x̄, s², s, CV, R</li>
    <li>Catatan khusus rata-rata terpangkas p%</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memahami status kepekaan memungkinkan pemilihan otomatis ukuran cadangan setiap kali terdeteksi kandidat pencilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom 'Kepekaan Pencilan' (Sangat Peka / Peka / Tahan) dan kolom 'Bentuk Sebaran Ideal'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>R dan s² berstatus Sangat Peka (1 titik ekstrem merusak total), x̄ dan s berstatus Peka, sedangkan Me dan IQR berstatus Tahan (titik patah 50% dan 25%). Latihan: tentukan status kepekaan dari rata-rata terpangkas 10%.</p>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi deskriptif tanpa penurunan fungsi pengaruh (influence function) formal.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan temuan Bab 10 dan Bab 11 ke dalam satu kolom ringkas. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap koefisien variasi CV tahan terhadap pencilan karena sudah dibagi rata-rata.</p>

  </details>

  <details>
  <summary><h3>C. Contoh pengisian matriks untuk tiga profil data</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendemonstrasikan pengisian matriks keputusan pada tiga profil dataset: simetris normal, menceng pendapatan, dan survei ordinal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil 1: diameter suku cadang (rasio, simetris)</li>
    <li>Profil 2: gaji karyawan (rasio, menceng kanan)</li>
    <li>Profil 3: tingkat kepuasan pelanggan (ordinal)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu matriks kerja dapat digunakan berulang kali untuk mendokumentasikan keputusan analisis berbagai departemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk tiap profil isi: Ukuran Lokasi Utama, Ukuran Sebaran Utama, Ukuran Pendamping, dan Larangan Utama.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Profil 2 (gaji): Lokasi=Me, Sebaran=IQR, Pendamping=x̄ (untuk total anggaran) & QCD, Larangan=jangan mengandalkan (x̄, s) tunggal tanpa catatan pencilan. Latihan: lengkapi pengisian untuk Profil 1 dan Profil 3.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh konseptual lintas disiplin tingkat pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan Bab 10 ke templat kerja yang siap dipakai di Bab 18. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kolom 'Larangan Utama' kosong sehingga analis berikutnya mengulang jebakan umum.</p>

  </details>

  <details>
  <summary><h3>D. Memeriksa kelengkapan dan konsistensi matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengaudit tabel rujukan sendiri agar tidak ada pasangan ukuran yang bertentangan atau skala yang terlewat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pastikan setiap skala (nominal, ordinal, interval, rasio) terwakili</li>
    <li>Pastikan tiap ukuran pemusatan punya pasangan sebaran yang cocok</li>
    <li>Periksa kembali setiap notasi pembagi sampel n − 1</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi internal tabel rujukan mencegah kesalahan propagasi ke naskah laporan maupun kode analisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Cek silang baris demi baris: satuan benar, pasangan tepat, dan syarat berlakunya tertulis tegas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Audit menemukan CV tertulis 'sah untuk semua data numerik' → dikoreksi menjadi 'khusus skala rasio dengan x̄ > 0 jauh dari nol'. Latihan: periksa apakah ada rumus kuartil yang tidak mencantumkan konvensi pemilihannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Kendali mutu dokumen rujukan internal.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan disiplin audit Bab 12D. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus dari dua buku berbeda yang memakai konvensi berbeda tanpa menandai perbedaannya.</p>

  </details>

  <details>
  <summary><h3>E. Memeriksa sebaran nilai rujukan lintas kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengecek bagaimana satu profil tabel yang sama membantu membaca hasil dua divisi dengan cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komparabilitas antar-laporan bila memakai struktur kolom identik</li>
    <li>Penempatan metrik tahan dan metrik peka secara berdampingan</li>
    <li>Persiapan templat laporan kajian kasus Bab 18</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Standardisasi format laporan mempercepat tinjauan eksekutif dan menekan salah tafsir antardivisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan 5 kolom wajib setiap laporan ringkas: n, Lokasi Utama, Sebaran Utama, Min–Maks, Catatan Ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan Divisi X dan Divisi Y yang sama-sama melaporkan (n, Me, IQR, x̄, Min–Maks) dapat dibandingkan seketika tanpa mengonversi format. Latihan: adaptasikan format ini untuk laporan penjualan bulanan.</p>

  <h4>Batas Cakupan</h4>
  <p>Format ringkasan satu variabel tanpa grafik papan pantau.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi transisi mulus ke kajian kasus penutup Bab 18. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Freedman, Pisani, & Purves (2007, Bab 4).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan metrik berbeda untuk dua kelompok yang seharusnya dibandingkan sejajar.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus gaji karyawan satu divisi</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menerapkan seluruh alur kerja Buku 02 secara utuh pada data gaji bulanan 12 karyawan satu divisi yang memuat satu gaji manajer puncak sebagai pencilan nyata.</p>

  <details>
  <summary><h3>A. Membaca dan memvalidasi data gaji 12 karyawan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelengkapan, satuan (juta rupiah), urutan data, dan mengidentifikasi posisi nilai ekstrem dalam struktur divisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi n = 12 dan satuan seragam juta rupiah</li>
    <li>Pemastian angka Rp32,0 juta bukan salah ketik desimal</li>
    <li>Identifikasi 11 staf dan 1 pimpinan divisi</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Validasi data nyata selalu menguji kebenaran substansi nilai ekstrem terhadap fakta organisasi sebelum perhitungan dijalankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan data menaik, cek total Σx_i, dan beri penanda kategori jabatan untuk nilai yang menyimpang jauh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Data gaji (juta Rp, n = 12): [5,2; 5,5; 5,8; 6,0; 6,0; 6,2; 6,5; 6,8; 7,0; 7,5; 8,5; 32,0]. Jumlah total Σx_i = 103,0 juta rupiah/bulan. Konfirmasi HR memastikan Rp32,0 juta adalah gaji Direktur Divisi (sah, bukan salah ketik Rp3,2 juta). Latihan: tentukan batas pagar atas 1,5·IQR untuk memverifikasi status pencilannya.</p>

  <h4>Batas Cakupan</h4>
  <p>Dataset sintetis realistis skala satu divisi kecil.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan tahap validasi dan etika pencilan dari Bab 11B dan Bab 12C. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus Rp32,0 juta tanpa mengecek apakah angka itu salah ketik atau jabatan pimpinan.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung ukuran lengkap: dengan vs. tanpa pimpinan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjalankan perhitungan ganda (n = 12 dan n = 11) untuk x̄, Me, Mo, Q_1, Q_3, IQR, R, s, CV, dan QCD.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan semua ukuran pada seluruh divisi (n = 12)</li>
    <li>Perhitungan ulang pada 11 staf tanpa pimpinan (n = 11)</li>
    <li>Pengecekan lonjakan persentase antara dua kolom</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas dua kolom memperlihatkan secara objektif seberapa besar satu gaji puncak memengaruhi setiap ukuran statistik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan seluruh metrik berdampingan dan hitung selisih persentasenya untuk x̄, Me, s, dan CV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Semua data (n=12, total Rp103,0 jt): x̄=8,58 jt, Me=6,35 jt, Mo=6,0 jt, R=26,8 jt, s=7,43 jt, CV=86,6%. Tanpa pimpinan (n=11, total Rp71,0 jt): x̄=6,45 jt (−24,8%), Me=6,20 jt (−2,4%), R=3,3 jt (−87,7%), s=0,95 jt (−87,2%!), CV=14,7%. Latihan: hitung IQR dan QCD pada n=12 serta bandingkan hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Konvensi kuartil Tukey dan pembagi sampel n − 1 (dengan catatan bila dianggap populasi penuh divisi).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan perhitungan Bab 2, 4, 5, 6, 7, 8, 9, dan 11C. Sumber: Tukey (1977, Bab 2); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan simpangan baku Rp7,43 juta seolah-olah gaji staf berfluktuasi liar dari Rp1 juta sampai Rp16 juta.</p>

  </details>

  <details>
  <summary><h3>C. Menyimpulkan kondisi gaji khas vs. anggaran divisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan simpulan berimbang yang menjawab dua pertanyaan berbeda: berapa gaji khas karyawan dan berapa total beban gaji divisi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gaji khas karyawan → gunakan Me = Rp6,35 juta (semua) atau Rp6,20 juta (staf)</li>
    <li>Total beban gaji bulanan → wajib gunakan Σx_i = 12 × Rp8,5833 = Rp103,0 juta</li>
    <li>Kesetaraan dan konsistensi struktur gaji staf (s = Rp0,95 juta, CV = 14,7%)</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebaran gaji nyata hampir selalu menceng kanan sehingga memisahkan 'pengalaman khas staf' dari 'total anggaran' adalah praktik terbaik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua kalimat simpulan utama yang masing-masing menempel pada metrik yang tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rekrutmen staf baru, angka rujukan yang jujur adalah median Rp6,20–6,35 juta (bukan rata-rata Rp8,58 juta yang menyesatkan pelamar). Untuk persetujuan anggaran keuangan bulanan, angka sah tetap Rp103,0 juta (12 × Rp8,5833 juta). Latihan: jelaskan efek bila pimpinan naik gaji 20% terhadap kedua angka rujukan tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis ketimpangan makro seperti koefisien Gini.</p>

  <h4>Keterkaitan</h4>
  <p>Menuntaskan sintesis praktis Bab 10C dan Bab 11C. Sumber: Freedman, Pisani, & Purves (2007, Bab 4); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menjanjikan rata-rata Rp8,58 juta dalam iklan lowongan staf tanpa menjelaskan bahwa itu sudah tercampur gaji direktur.</p>

  </details>

  <details>
  <summary><h3>D. Menyusun laporan ringkas satu halaman untuk manajemen</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun struktur laporan deskriptif ringkas empat bagian yang padat, akurat, dan bebas jargon berlebihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ringkasan Eksekutif 3 kalimat</li>
    <li>Tabel Analisis Ganda (n=12 vs. n=11)</li>
    <li>Catatan Metodologi & Satuan</li>
    <li>Rekomendasi Kebijakan Anggaran dan Rekrutmen</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan eksekutif menempatkan kesimpulan bisnis di awal, bukti tabel di tengah, dan catatan teknis singkat di bawah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi setiap bagian menjadi 1–3 kalimat padat; gunakan pembulatan seragam 2 desimal dalam satuan juta rupiah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh kalimat pembuka: 'Beban gaji bulanan divisi (12 orang) adalah Rp103,00 juta dengan rata-rata Rp8,58 juta, namun separuh karyawan menerima ≤ Rp6,35 juta. Perbedaan tajam disebabkan 1 gaji pimpinan Rp32,00 juta; di antara 11 staf, gaji sangat merata (x̄ = Rp6,45 juta, s = Rp0,95 juta).' Latihan: tambahkan 1 baris proyeksi bila divisi merekrut 2 staf baru di gaji median.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada format teks/tabel; pembuatan grafik distribusi dan boxplot dibahas di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan standar komunikasi profesional dari Bab 10D dan Bab 17E. Sumber: Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2); Moore, McCabe, & Craig (2021, Bab 1).</p>

  <h4>Kesalahan umum</h4>
  <p>Menenggelamkan kesimpulan utama di paragraf terakhir setelah deretan rumus teknis panjang.</p>

  </details>

  <details>
  <summary><h3>E. Mencatat hasil arsip dan verifikasi akhir kajian kasus</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendokumentasikan seluruh angka final, jejak cek ulang aritmetika, dan jembatan menuju eksplorasi grafis Buku 03.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cek balik n·x̄ = total Σx_i untuk kedua skenario</li>
    <li>Daftar periksa 4 langkah Bab 12D seluruhnya lolos</li>
    <li>Catatan transisi ke visualisasi boxplot dan deteksi pencilan Buku 03</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dokumentasi penutup menjaga ketertelusuran angka bila data gaji diperbarui pada kuartal berikutnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi 12 × 8,5833 ≈ 103,00 dan 11 × 6,4545 ≈ 71,00; pastikan tidak ada sel tanpa satuan atau pembulatan tak konsisten.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Arsip final terverifikasi: n=12 (103,00 jt; x̄=8,58; Me=6,35; s=7,43) dan n=11 (71,00 jt; x̄=6,45; Me=6,20; s=0,95). Status: siap disajikan dan dilanjutkan ke eksplorasi grafis (histogram & boxplot) di Buku 03. Latihan: simpan prosedur ini sebagai templat audit gaji tahunan.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku sebelum masuk ke Analisis Data Eksploratif (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan akhir Buku 02 langsung ke pembuka Buku 03. Sumber: Moore, McCabe, & Craig (2021, Bab 1); Diez, Çetinkaya-Rundel, & Barr (2019, Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan verifikasi total Σx_i = n·x̄ sehingga kesalahan input satu baris lolos ke rapat manajemen.</p>

  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Diez, D., Çetinkaya-Rundel, M., &amp; Barr, C. D. (2019). <em>OpenIntro Statistics</em> (Edisi ke-4). OpenIntro.</li>
<li>Freedman, D., Pisani, R., &amp; Purves, R. (2007). <em>Statistics</em> (Edisi ke-4). New York: W. W. Norton &amp; Company.</li>
<li>Moore, D. S., McCabe, G. P., &amp; Craig, B. A. (2021). <em>Introduction to the Practice of Statistics</em> (Edisi ke-10). New York: W. H. Freeman.</li>
<li>Tukey, J. W. (1977). <em>Exploratory Data Analysis</em>. Reading, MA: Addison-Wesley.</li>
</ul>

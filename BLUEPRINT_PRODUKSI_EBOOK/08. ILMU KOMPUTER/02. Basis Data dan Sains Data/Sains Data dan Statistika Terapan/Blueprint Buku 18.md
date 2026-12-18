<h1>Statistik Deskriptif: Mean, Median, dan SD</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Sains Data dan Statistika Terapan</code> &rsaquo; <code>Blueprint Buku 18.md</code>.</p>
<p><strong>Batas Cakupan:</strong> Statistik deskriptif (mean, median, mode, range, variance, std dev, skewness, kurtosis, IQR, percentile, boxplot); aplikasi (EDA, reporting, jurnal). TIDAK membahas inferensial (dibahas di Buku 19)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa sains data/statistika/ilmu komputer, analis bisnis, peneliti pemula, dan praktisi data yang ingin merangkum, memvisualisasikan, dan mengomunikasikan data secara jujur serta akurat.</p>

<h2>Daftar Bab Buku 18</h2>

<details>
<summary><h2>Bab 1: Peran Statistik Deskriptif dalam Sains Data</h2></summary>

<p><strong>Catatan:</strong> Memetakan posisi statistik deskriptif dalam alur analisis data eksploratif (EDA), pelaporan bisnis, dan penulisan ilmiah tanpa masuk ke pengujian hipotesis inferensial.</p>

  <details>
  <summary><h3>A. Pengertian, Tujuan, dan Ruang Lingkup Statistik Deskriptif</h3></summary>

  <p><strong>Brief:</strong> Pengertian, Tujuan, dan Ruang Lingkup Statistik Deskriptif — Membedakan ringkasan deskriptif atas data teramati dari generalisasi populasi pada statistik inferensial.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1A: Membedakan ringkasan deskriptif atas data teramati dari generalisasi populasi pada statistik inferensial.</p>

  <h4>Poin bahasan</h4>
  <p>Peringkasan numerik dan grafis, eksplorasi pola awal, deteksi anomali, komunikasi temuan ke pembaca non-teknis, dan batas kesimpulan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Statistik deskriptif merangkum sampel/populasi teramati tanpa menghitung p-value atau interval kepercayaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alur ringkas: 1) Kenali tipe variabel, 2) Pilih ukuran pusat, 3) Ukur sebaran, 4) Periksa bentuk distribusi, 5) Visualisasikan sebelum menarik narasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan tahunan kampus merangkum rata-rata IPK seluruh 4.200 mahasiswa aktif tanpa membuat prediksi untuk angkatan mendatang. Latihan: klasifikasikan 6 pernyataan riset sebagai deskriptif atau inferensial.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup ringkasan deskriptif dan EDA; uji hipotesis t-test/ANOVA dibahas pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Mengawali seluruh pembahasan ukuran pemusatan (Bab 3) dan penyebaran (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggeneralisasi angka deskriptif dari satu cabang toko kecil seolah berlaku pasti bagi seluruh jaringan nasional.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.nist.gov/publications/nistsematech-e-handbook-statistical-methods-chapter-1-exploratory-data-analysis">NIST/SEMATECH e-Handbook Ch. 1</a>.</p>

  </details>

  <details>
  <summary><h3>B. Populasi vs Sampel dalam Notasi Deskriptif</h3></summary>

  <p><strong>Brief:</strong> Populasi vs Sampel dalam Notasi Deskriptif — Memakai simbol matematis yang tepat untuk membedakan parameter populasi dari statistik sampel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1B: Memakai simbol matematis yang tepat untuk membedakan parameter populasi dari statistik sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi populasi target, sampel teramati, perbedaan penyebut N vs n-1, dan kejelasan pelaporan ukuran sampel (n).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Populasi: ukuran N, mean mu, varians sigma^2, SD sigma. Sampel: ukuran n, mean x-bar, varians s^2, SD s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saat menghitung standar deviasi sampel untuk 5 data [2, 4, 4, 4, 5], gunakan pembagi n-1 = 4 untuk s^2, sedangkan populasi memakai pembagi N = 5 untuk sigma^2.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laporan survei mencatat n = 1.250 responden pelanggan aktif dari populasi N = 85.000 pengguna. Latihan: koreksi penggunaan simbol mu dan x-bar pada 4 contoh paragraf laporan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan notasi deskriptif; teknik sampling inferensial berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi konvensi notasi konsisten di Bab 3–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan persentase atau rata-rata di grafik laporan tanpa pernah menuliskan jumlah pengamatan (n).</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Klasifikasi Tipe Data: Nominal, Ordinal, Interval, dan Rasio</h3></summary>

  <p><strong>Brief:</strong> Klasifikasi Tipe Data: Nominal, Ordinal, Interval, dan Rasio — Menentukan skala pengukuran Stevens agar tidak salah memilih ukuran pemusatan maupun jenis grafik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1C: Menentukan skala pengukuran Stevens agar tidak salah memilih ukuran pemusatan maupun jenis grafik.</p>

  <h4>Poin bahasan</h4>
  <p>Data kategorikal (nominal &amp; ordinal), data numerik (interval &amp; rasio), variabel diskrit vs kontinu, serta operasi matematika yang sah tiap skala.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Nominal (label setara), Ordinal (berperingkat), Interval (selisih bermakna, nol arbitrer), Rasio (nol mutlak).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung operasi yang sah: modus berlaku untuk semua skala; median mulai ordinal; mean dan rasio kelipatan bermakna penuh pada skala rasio.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung rata-rata kode pos &#x27;10110&#x27; dan &#x27;40132&#x27; tidak bermakna secara statistik meskipun tersimpan sebagai angka bulat. Latihan: petakan 10 kolom tabel HR ke 4 skala pengukuran.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas klasifikasi variabel untuk pemilihan statistik deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan apakah pembaca memakai modus, median, atau mean pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata aritmatika pada skala Likert tanpa memahami keterbatasan jarak antar kategori ordinal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Struktur Ringkasan Data yang Baik dalam EDA</h3></summary>

  <p><strong>Brief:</strong> Struktur Ringkasan Data yang Baik dalam EDA — Menyusun tabel ringkasan satu halaman yang langsung mengungkap karakteristik utama dataset sebelum pemodelan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1D: Menyusun tabel ringkasan satu halaman yang langsung mengungkap karakteristik utama dataset sebelum pemodelan.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar metrik wajib per tipe kolom: count, missing%, unique, min, Q1, median, mean, Q3, max, SD, skewness, serta top kategori.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan 5 angka (five-number summary): (Min, Q1, Median, Q3, Max).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa selisih relatif `|mean - median| / SD`: bila &gt; 0,2, segera curigai distribusi miring atau keberadaan outlier ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel ringkasan dataset transaksi langsung mengungkap 3% nilai negatif pada kolom `qty` yang ternyata merupakan baris retur. Latihan: susun template tabel EDA untuk dataset 8 kolom.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada peringkasan eksploratif; otomatisasi quality gate pipeline dibahas di Buku 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ringkasan numerik dengan teknik grafis pada Bab 9–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membangun grafik rumit tanpa lebih dulu memeriksa jumlah baris kosong, duplikat, dan nilai ekstrem.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.nist.gov/publications/nistsematech-e-handbook-statistical-methods-chapter-1-exploratory-data-analysis">NIST/SEMATECH e-Handbook Ch. 1</a>.</p>

  </details>

  <details>
  <summary><h3>E. Etika Penyajian Angka dan Bahaya Cherry-Picking</h3></summary>

  <p><strong>Brief:</strong> Etika Penyajian Angka dan Bahaya Cherry-Picking — Menjaga kejujuran penyajian statistik deskriptif agar grafik dan ringkasan tidak menyesatkan pembaca.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 1E: Menjaga kejujuran penyajian statistik deskriptif agar grafik dan ringkasan tidak menyesatkan pembaca.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan sumbu Y mulai nol pada bar chart, transparansi rentang waktu, pelaporan data hilang, serta pencegahan distorsi visual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip proporsionalitas visual: rasio tinggi batang pada diagram batang harus sebanding dengan rasio nilainya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Memotong sumbu Y pada rentang 98%–100% membuat kenaikan kecil 0,5% tampak seperti lonjakan empat kali lipat; cantumkan penanda jelas bila sumbu dipotong.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua presentasi penjualan menggunakan rentang tanggal berbeda untuk memoles pertumbuhan kuartalan. Latihan: identifikasi 3 bias penyajian pada contoh laporan ringkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada integritas komunikasi statistik deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup landasan Bab 1 sebelum masuk ke persiapan data deskriptif di Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus outlier tanpa catatan metodologis hanya supaya angka rata-rata terlihat lebih rapi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Persiapan Data dan Pemeriksaan Awal untuk Ringkasan Deskriptif</h2></summary>

<p><strong>Catatan:</strong> Memastikan dataset siap dirangkum secara akurat dengan mengenali nilai hilang, duplikat, satuan campuran, dan pengelompokan yang tepat.</p>

  <details>
  <summary><h3>A. Mengidentifikasi dan Melaporkan Nilai Hilang (Missing Values)</h3></summary>

  <p><strong>Brief:</strong> Mengidentifikasi dan Melaporkan Nilai Hilang (Missing Values) — Membedakan tidak adanya data akibat tidak diisi, tidak berlaku, atau gagal pencatatan agar tidak membiaskan mean dan SD.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2A: Membedakan tidak adanya data akibat tidak diisi, tidak berlaku, atau gagal pencatatan agar tidak membiaskan mean dan SD.</p>

  <h4>Poin bahasan</h4>
  <p>Null eksplisit vs kode sentinel (-999, 0, &#x27;&#x27;), persentase missing per kolom, dan dampaknya pada denominator perhitungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Missing rate = N_missing / N_total * 100%; complete-case vs pairwise summary.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada kolom gaji 100 karyawan dengan 20 nilai kosong, rata-rata 80 terisi berbeda jauh bila nilai kosong diam-diam diubah menjadi 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengisian nilai 0 otomatis pada kolom suhu sensor mati menurunkan rata-rata ruangan dari 24,5 C menjadi 19,2 C. Latihan: audit 3 skenario dampak nilai sentinel terhadap mean.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pelaporan transparan missing values dalam EDA; imputasi prediktif dibahas di buku ML.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan identifikasi kualitas dasar sebelum menghitung ukuran pemusatan Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti semua NULL dengan angka nol secara otomatis sebelum menghitung rata-rata atau median.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda_d.htm">NIST EDA Detailed Table of Contents</a>.</p>

  </details>

  <details>
  <summary><h3>B. Penanganan Duplikasi Baris dan Agregasi Awal</h3></summary>

  <p><strong>Brief:</strong> Penanganan Duplikasi Baris dan Agregasi Awal — Mencegah pengamatan ganda menggelembungkan frekuensi, modus, maupun bobot rata-rata.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2B: Mencegah pengamatan ganda menggelembungkan frekuensi, modus, maupun bobot rata-rata.</p>

  <h4>Poin bahasan</h4>
  <p>Duplikat eksak vs duplikat kunci bisnis, perbedaan level granularitas (baris transaksi vs pelanggan unik), dan agregasi sebelum peringkasan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah entitas unik: `n_unique = count(distinct entity_id)`; rasio duplikasi = 1 - (n_unique / n_rows).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika satu pelanggan muncul 10 kali karena 10 baris barang dalam 1 nota, hitung rata-rata umur pada tabel pelanggan unik, bukan tabel baris barang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rata-rata usia pembeli terlihat terlalu muda karena satu pengguna aktif berbelanja 40 kali sebulan dalam tabel transaksi mentah. Latihan: tentukan level granularitas tepat untuk 4 pertanyaan bisnis.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas ketepatan unit analisis untuk statistik deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung akurasi rata-rata tertimbang pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata variabel tingkat pengguna langsung dari tabel log transaksi tanpa melakukan deduplikasi per pengguna.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Konsistensi Satuan, Skala, dan Konversi Sebelum Menghitung</h3></summary>

  <p><strong>Brief:</strong> Konsistensi Satuan, Skala, dan Konversi Sebelum Menghitung — Menyeragamkan satuan panjang, berat, waktu, dan mata uang sebelum seluruh nilai digabung dalam satu ukuran deskriptif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2C: Menyeragamkan satuan panjang, berat, waktu, dan mata uang sebelum seluruh nilai digabung dalam satu ukuran deskriptif.</p>

  <h4>Poin bahasan</h4>
  <p>Deteksi pencampuran satuan (cm vs m, detik vs milidetik, IDR vs USD), pembulatan presisi akhir, dan dokumentasi faktor konversi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan presisi: simpan ketelitian penuh selama perhitungan antara; bulatkan hanya saat menampilkan hasil akhir (misal 2 desimal).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah seluruh durasi ke detik sebelum menghitung mean: [120 dtk, 2 mnt, 180 dtk] -&gt; [120, 120, 180] dengan mean = 140 detik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dataset ongkos kirim mencampur kilogram dan gram sehingga SD melonjak ribuan kali lipat secara tidak masuk akal. Latihan: temukan efek konversi skala linier terhadap mean dan SD.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penyiapan satuan untuk perhitungan statistik deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai saat memahami sifat transformasi linier pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan pembulatan angka di setiap langkah antara sehingga memicu selisih kumulatif pada varians dan SD.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Distribusi Frekuensi dan Pengelompokan Kelas (Binning)</h3></summary>

  <p><strong>Brief:</strong> Distribusi Frekuensi dan Pengelompokan Kelas (Binning) — Menyusun tabel frekuensi absolut, relatif, dan kumulatif untuk data diskrit maupun kontinu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2D: Menyusun tabel frekuensi absolut, relatif, dan kumulatif untuk data diskrit maupun kontinu.</p>

  <h4>Poin bahasan</h4>
  <p>Frekuensi (f_i), frekuensi relatif (f_i / n), frekuensi kumulatif, aturan jumlah bin (Sturges, Freedman-Diaconis, Scott), serta titik tengah kelas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan Sturges: k = ceil(1 + 3,322 * log10(n)). Freedman-Diaconis: lebar bin h = 2 * IQR / n^(1/3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk n = 100 dengan IQR = 12, lebar bin FD: h = 2 * 12 / 100^(1/3) ≈ 24 / 4,64 ≈ 5,17 (bulatkan ke 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel distribusi usia 500 pelanggan dalam 8 kelas interval mempermudah melihat konsentrasi daya beli terbesar di rentang 25–34 tahun. Latihan: buat tabel frekuensi lengkap untuk 20 nilai ujian.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembentukan tabel distribusi frekuensi dan pemilihan bin histogram.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi pembuatan histogram pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan terlalu sedikit bin (3 bin) sehingga menyembunyikan pola bimodal, atau terlalu banyak bin sehingga penuh derau.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda_d.htm">NIST EDA Detailed Table of Contents</a>.</p>

  </details>

  <details>
  <summary><h3>E. Data Terkelompok (Grouped Data) dan Estimasi Ringkasan</h3></summary>

  <p><strong>Brief:</strong> Data Terkelompok (Grouped Data) dan Estimasi Ringkasan — Menghitung pendekatan mean, median, dan modus ketika hanya tersedia tabel kelas interval tanpa data mentah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 2E: Menghitung pendekatan mean, median, dan modus ketika hanya tersedia tabel kelas interval tanpa data mentah.</p>

  <h4>Poin bahasan</h4>
  <p>Titik tengah kelas (x_m), batas bawah kelas median (L), panjang kelas (w), frekuensi kumulatif sebelum kelas median (F), dan rumus interpolasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mean terkelompok: x-bar = sum(f_i * x_{m,i}) / n. Median terkelompok: L + ((n/2 - F) / f_m) * w.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika kelas median [60, 70) memiliki f_m=15, F=18, n=50, w=10, maka Median ≈ 60 + ((25 - 18)/15)*10 = 60 + 4,67 = 64,67.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan sensus publik hanya menyediakan tabel rentang pendapatan per 5 juta; rumus interpolasi memungkinkan estimasi median nasional secara transparan. Latihan: hitung mean dan median dari tabel 5 kelas.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aproksimasi dari tabel ringkasan terkelompok.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan data mentah pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai aproksimasi dari tabel terkelompok sama persis tanpa menyebutkan asumsi sebaran merata di dalam tiap kelas.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Ukuran Pemusatan — Mean, Median, dan Modus</h2></summary>

<p><strong>Catatan:</strong> Menguasai definisi, rumus, sifat aljabar, serta kriteria pemilihan ukuran pusat yang paling jujur bagi setiap bentuk distribusi data.</p>

  <details>
  <summary><h3>A. Mean Aritmatika: Rumus, Sifat, dan Keseimbangan</h3></summary>

  <p><strong>Brief:</strong> Mean Aritmatika: Rumus, Sifat, dan Keseimbangan — Menghitung rata-rata aritmatika serta memahami perannya sebagai titik tumpu (pusat massa) distribusi data.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3A: Menghitung rata-rata aritmatika serta memahami perannya sebagai titik tumpu (pusat massa) distribusi data.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus sigma x_i / n, sifat jumlah simpangan = 0, kepekaan terhadap nilai ekstrem, dan sifat aditif penjumlahan konstanta.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x-bar = (1/n) * sum_{i=1}^{n} x_i; selalu berlaku sum(x_i - x-bar) = 0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data waktu tunggu [4, 6, 8, 10, 12]: mean = 40/5 = 8 menit. Simpangan: [-4, -2, 0, +2, +4], jumlah = 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu transaksi bernilai 500 ditambahkan ke [4, 6, 8, 10, 12], mean melonjak dari 8 menjadi 90 meski 5 dari 6 data &lt;= 12. Latihan: hitung ulang mean setelah menambah satu outlier ekstrem.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada mean aritmatika data mentah; varian tertimbang/geometrik/harmonik dibahas di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar perhitungan varians dan standar deviasi pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan &#x27;rata-rata mewakili mayoritas orang&#x27; pada data yang sangat miring seperti pendapatan atau harga rumah.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>B. Median: Ketahanan terhadap Outlier dan Prosedur Genap/Ganjil</h3></summary>

  <p><strong>Brief:</strong> Median: Ketahanan terhadap Outlier dan Prosedur Genap/Ganjil — Menentukan nilai tengah terurut serta memahami mengapa median memiliki breakdown point 50%.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3B: Menentukan nilai tengah terurut serta memahami mengapa median memiliki breakdown point 50%.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah pengurutan, posisi (n+1)/2 untuk n ganjil, rata-rata dua nilai tengah untuk n genap, dan interpretasi persentil ke-50 (Q2).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Median membagi data terurut menjadi tepat 50% &lt;= median dan 50% &gt;= median.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada [4, 6, 8, 10, 12, 500] (n=6), dua nilai tengah adalah 8 dan 10, sehingga median = (8+10)/2 = 9 (hanya bergeser 1 satuan dibanding lonjakan mean).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan harga rumah kota dan gaji insinyur secara standar memakai median agar tidak terdistorsi segelintir transaksi mewah. Latihan: cari median dari 3 himpunan data ganjil dan genap.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas median data tunggal dan interpretasi ketahanannya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan kuartil dan IQR pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurutkan data dari terkecil ke terbesar sebelum mengambil elemen di posisi tengah.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Modus: Data Kategorikal, Unimodal, Bimodal, dan Multimodal</h3></summary>

  <p><strong>Brief:</strong> Modus: Data Kategorikal, Unimodal, Bimodal, dan Multimodal — Mengidentifikasi nilai atau kategori paling sering muncul serta mengenali pola banyak puncak dalam distribusi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3C: Mengidentifikasi nilai atau kategori paling sering muncul serta mengenali pola banyak puncak dalam distribusi.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi modus, kasus tanpa modus (semua frekuensi sama), distribusi bimodal/multimodal, serta makna bisnis dua puncak.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode(X) = argmax_x count(x_i == x).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data ukuran sepatu terjual [38, 39, 40, 40, 40, 41, 42, 42, 42, 43] bersifat bimodal dengan modus 40 dan 42.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Histogram waktu kunjungan restoran memunculkan dua puncak tajam (pukul 12.00 dan 19.00); rata-rata pukul 15.30 justru saat restoran paling sepi! Latihan: identifikasi modus dari 4 kasus distribusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi modus dan interpretasi puncak frekuensi.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap wajib mean dan median untuk data nominal/ordinal (Bab 1C).</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih salah satu modus secara sembarangan saat dataset jelas memiliki dua puncak penting.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Posisi Mean, Median, dan Modus pada Distribusi Miring</h3></summary>

  <p><strong>Brief:</strong> Perbandingan Posisi Mean, Median, dan Modus pada Distribusi Miring — Membaca arah kemiringan distribusi langsung dari urutan relatif ketiga ukuran pemusatan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3D: Membaca arah kemiringan distribusi langsung dari urutan relatif ketiga ukuran pemusatan.</p>

  <h4>Poin bahasan</h4>
  <p>Distribusi simetris (mean ≈ median ≈ modus), miring kanan/positif (mean &gt; median &gt; modus), miring kiri/negatif (mean &lt; median &lt; modus), dan pengecualian langka.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola umum: Positively skewed =&gt; mean &gt; median; Negatively skewed =&gt; mean &lt; median.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Waktu respons API dengan mayoritas 80 ms namun ekor lambat hingga 5.000 ms menghasilkan modus ~70 ms, median ~95 ms, dan mean ~240 ms.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengetahui mean jauh di atas median pada kolom durasi sesi aplikasi langsung menandakan adanya tab terbuka lama yang tertinggal. Latihan: sketsakan urutan relatif mean/median/modus untuk 4 fenomena nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Panduan visual-intuitif sebelum perhitungan numerik skewness pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 3 dengan diagnosis bentuk distribusi pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap urutan mean &gt; median selalu menjamin skewness positif pada distribusi multimodal ekstrem.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Memilih Ukuran Pemusatan yang Tepat Berdasarkan Konteks</h3></summary>

  <p><strong>Brief:</strong> Memilih Ukuran Pemusatan yang Tepat Berdasarkan Konteks — Menentukan secara disiplin kapan harus melaporkan mean, median, modus, atau kombinasi keduanya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 3E: Menentukan secara disiplin kapan harus melaporkan mean, median, modus, atau kombinasi keduanya.</p>

  <h4>Poin bahasan</h4>
  <p>Pohon keputusan berbasis skala data, keberadaan outlier, tujuan bisnis (total biaya vs pengalaman khas), dan rekomendasi pelaporan ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis: laporkan Mean + SD untuk distribusi simetris; laporkan Median + IQR untuk distribusi miring/ber-outlier; Modus untuk kategorikal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk anggaran subsidi per warga (fokus total biaya = n * mean) gunakan mean; untuk menggambarkan kesejahteraan warga tipikal gunakan median.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard tim SRE menampilkan median (p50), p95, dan p99 latensi API alih-alih rata-rata semata agar gangguan segelintir pengguna tetap terpantau. Latihan: pilih ukuran pusat terbaik untuk 6 skenario bisnis.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemilihan keputusan ukuran pemusatan deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab pemusatan inti sebelum membahas varian rata-rata khusus pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus informasi mean ketika manajemen sebenarnya membutuhkan total nilai agregat (seperti total pendapatan = n * mean).</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.nist.gov/publications/nistsematech-e-handbook-statistical-methods-chapter-1-exploratory-data-analysis">NIST/SEMATECH e-Handbook Ch. 1</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Rata-Rata Khusus — Tertimbang, Trimmed, Geometrik, dan Harmonik</h2></summary>

<p><strong>Catatan:</strong> Menggunakan varian rata-rata yang tepat untuk bobot tak sama, rasio pertumbuhan majemuk, kecepatan rata-rata, dan data dengan ekor ekstrem.</p>

  <details>
  <summary><h3>A. Weighted Mean (Rata-Rata Tertimbang)</h3></summary>

  <p><strong>Brief:</strong> Weighted Mean (Rata-Rata Tertimbang) — Menghitung rata-rata gabungan ketika setiap pengamatan atau kelompok memiliki kontribusi bobot berbeda.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4A: Menghitung rata-rata gabungan ketika setiap pengamatan atau kelompok memiliki kontribusi bobot berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus pembobotan, bahaya merata-ratakan persentase dari kelompok berukuran beda (Simpson&#x27;s paradox sederhana), dan indeks nilai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x-bar_w = sum(w_i * x_i) / sum(w_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua kelas: Kelas A (n=10, mean=90) dan Kelas B (n=90, mean=70). Mean gabungan yang benar = (10*90 + 90*70)/100 = 72, bukan (90+70)/2 = 80.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung IPK mahasiswa memakai bobot SKS tiap mata kuliah agar mata kuliah 4 SKS memberi kontribusi lebih besar dari 1 SKS. Latihan: hitung rasio konversi gabungan dari 3 kanal iklan berbeda ukuran.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perhitungan rata-rata tertimbang deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan data terkelompok (Bab 2E).</p>

  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan langsung nilai rata-rata dari beberapa cabang tanpa membobotkan jumlah pengamatan di masing-masing cabang.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Trimmed Mean dan Winsorized Mean</h3></summary>

  <p><strong>Brief:</strong> Trimmed Mean dan Winsorized Mean — Mengukur pusat data secara lebih stabil dengan memangkas atau menjepit persentase tertentu dari kedua ekor distribusi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4B: Mengukur pusat data secara lebih stabil dengan memangkas atau menjepit persentase tertentu dari kedua ekor distribusi.</p>

  <h4>Poin bahasan</h4>
  <p>Persentase pemangkasan k% (misal 5% atau 10%), perbedaan trimming (buang ekor) vs winsorizing (ganti dengan batas persentil), dan keseimbangan antara mean &amp; median.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Trimmed mean 10%: buang 10% nilai terkecil dan 10% terbesar, lalu hitung rata-rata dari 80% data tersisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada 10 skor juri [2, 7, 7, 8, 8, 8, 9, 9, 9, 10], trim 10% (buang 2 dan 10) menghasilkan mean = 65/8 = 8,125 (lebih adil dibanding mean biasa 7,7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skor olahraga senam dan loncat indah memangkas nilai tertinggi dan terendah untuk mengurangi bias juri ekstrem. Latihan: hitung trimmed mean 10% dan winsorized mean 10% untuk satu dataset 10 angka.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas ukuran pusat robust praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pilihan ekstrem antara mean murni dan median (Bab 3A–3B).</p>

  <h4>Kesalahan umum</h4>
  <p>Memangkas persentase besar (misal 30%) secara diam-diam tanpa mencatat bahwa data ekor telah dikecualikan.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Geometric Mean untuk Laju Pertumbuhan Majemuk</h3></summary>

  <p><strong>Brief:</strong> Geometric Mean untuk Laju Pertumbuhan Majemuk — Menghitung rata-rata laju perubahan, rasio, atau pertumbuhan tahunan yang saling dikalikan dari waktu ke waktu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4C: Menghitung rata-rata laju perubahan, rasio, atau pertumbuhan tahunan yang saling dikalikan dari waktu ke waktu.</p>

  <h4>Poin bahasan</h4>
  <p>Hubungan dengan logaritma, rumus faktor pertumbuhan (1 + r_i), CAGR, dan syarat seluruh nilai harus positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>GM = (prod_{i=1}^{n} x_i)^(1/n) = exp((1/n) * sum(ln(x_i))).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Investasi naik +50% tahun 1 (x=1,5) lalu turun -50% tahun 2 (x=0,5): mean aritmatika = 0%, padahal kenyataannya GM = sqrt(1,5*0,5) - 1 = 0,866 - 1 = -13,4%/tahun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung pertumbuhan pendapatan tahunan majemuk (CAGR) startup selama 4 tahun agar tidak dilebih-lebihkan oleh lonjakan satu tahun pertama. Latihan: bandingkan AM dan GM untuk 3 deret imbal hasil.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi deskriptif laju pertumbuhan; teori investasi lanjutan berada di luar lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari salah tafsir persentase perubahan berurutan.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata aritmatika pada imbal hasil persen tahunan sehingga mengklaim modal utuh padahal saldo sebenarnya menyusut.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Harmonic Mean untuk Rasio dan Kecepatan Rata-Rata</h3></summary>

  <p><strong>Brief:</strong> Harmonic Mean untuk Rasio dan Kecepatan Rata-Rata — Menghitung rata-rata yang tepat untuk besaran laju (jarak/waktu, bit/detik) ketika pembilang dijaga tetap.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4D: Menghitung rata-rata yang tepat untuk besaran laju (jarak/waktu, bit/detik) ketika pembilang dijaga tetap.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus kebalikan dari rata-rata kebalikan, contoh kecepatan bolak-balik, aplikasi rasio F1-score dalam evaluasi model, dan syarat x_i &gt; 0.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>HM = n / sum_{i=1}^{n} (1 / x_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mobil menempuh 100 km pergi dengan 60 km/jam dan 100 km pulang dengan 40 km/jam: kecepatan rata-rata = 2 / (1/60 + 1/40) = 48 km/jam, bukan 50 km/jam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>F1-score adalah rata-rata harmonik antara precision dan recall sehingga menghukum model jika salah satu nilai sangat rendah. Latihan: hitung kecepatan rata-rata dan F1 untuk 3 pasangan nilai.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas aplikasi deskriptif harmonic mean pada rasio.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rangkaian keluarga rata-rata khusus (4A–4C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan mean aritmatika untuk merata-ratakan kecepatan pada dua segmen jalan dengan jarak tempuh yang sama.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Pertidaksamaan Klasik AM &gt;= GM &gt;= HM</h3></summary>

  <p><strong>Brief:</strong> Pertidaksamaan Klasik AM &gt;= GM &gt;= HM — Memahami hubungan matematis pasti antara ketiga rata-rata untuk memverifikasi kewajaran hasil perhitungan secara cepat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 4E: Memahami hubungan matematis pasti antara ketiga rata-rata untuk memverifikasi kewajaran hasil perhitungan secara cepat.</p>

  <h4>Poin bahasan</h4>
  <p>Bukti intuitif dua bilangan positif, kondisi kesamaan (hanya jika seluruh data identik), dan kegunaannya sebagai uji kewajaran hitungan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk seluruh x_i &gt; 0 selalu berlaku: HM &lt;= GM &lt;= AM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika perhitungan Anda menghasilkan GM = 12,4 padahal AM = 11,0 pada data positif, dipastikan terdapat kesalahan rumus atau entri angka.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada [4, 16]: AM = 10, GM = sqrt(64) = 8, HM = 2/(1/4+1/16) = 6,4 (memenuhi 6,4 &lt;= 8 &lt;= 10). Latihan: uji pertidaksamaan ini pada 3 dataset kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Verifikasi matematis ringkas tanpa pembuktian analisis lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keluarga ukuran pemusatan sebelum masuk ke ukuran penyebaran pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan GM atau HM langsung pada dataset yang mengandung angka nol atau negatif tanpa transformasi/filtering.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Ukuran Penyebaran — Range, Varians, dan Standar Deviasi</h2></summary>

<p><strong>Catatan:</strong> Mengukur sejauh mana data menyebar di sekitar pusatnya sehingga dua kelompok dengan rata-rata sama dapat dibedakan secara jernih.</p>

  <details>
  <summary><h3>A. Range (Rentang) dan Midrange serta Keterbatasannya</h3></summary>

  <p><strong>Brief:</strong> Range (Rentang) dan Midrange serta Keterbatasannya — Menghitung sebaran paling sederhana dan memahami mengapa satu outlier langsung merusaknya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5A: Menghitung sebaran paling sederhana dan memahami mengapa satu outlier langsung merusaknya.</p>

  <h4>Poin bahasan</h4>
  <p>Selisih nilai maksimum dan minimum, midrange sebagai titik tengah rentang, serta alasan range hanya cocok sebagai inspeksi awal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Range = x_max - x_min; Midrange = (x_max + x_min) / 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua mesin pengisi botol memiliki rata-rata 500 ml: Mesin A [498..502] (range=4) lebih konsisten dibanding Mesin B [470..530] (range=60).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengukur rentang suhu harian kota membantu pelancong memahami fluktuasi siang ke malam. Latihan: bandingkan kepekaan range terhadap 1 outlier dibanding IQR.</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran sebaran paling dasar sebelum masuk ke varians (5B).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input awal sanity check pada Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan range untuk menilai konsistensi proses karena tidak menangkap sebaran 98% data di bagian tengah.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Varians Populasi (sigma^2) dan Varians Sampel (s^2)</h3></summary>

  <p><strong>Brief:</strong> Varians Populasi (sigma^2) dan Varians Sampel (s^2) — Memahami konsep kuadrat simpangan rata-rata dan alasan koreksi Bessel (n-1) pada varians sampel.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5B: Memahami konsep kuadrat simpangan rata-rata dan alasan koreksi Bessel (n-1) pada varians sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Simpangan dari mean, alasan mengkuadratkan simpangan agar tidak saling meniadakan, rumus definisi vs komputasi, dan derajat bebas n-1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>sigma^2 = sum(x_i - mu)^2 / N; s^2 = sum(x_i - x-bar)^2 / (n - 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sampel [2, 4, 6] (x-bar=4), kuadrat simpangan = [4, 0, 4], jumlah = 8, maka varians sampel s^2 = 8 / (3-1) = 4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengukuran stabilitas waktu pengemasan gudang membandingkan varians shift pagi vs malam. Latihan: hitung s^2 langkah demi langkah untuk 5 pengamatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada definisi dan perhitungan varians deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Akar kuadrat varians menghasilkan standar deviasi pada subbab 5C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan asli (misal &#x27;rupiah&#x27;) pada nilai varians padahal satuannya telah berubah menjadi &#x27;rupiah kuadrat&#x27;.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Standar Deviasi (SD): Interpretasi dalam Satuan Asli</h3></summary>

  <p><strong>Brief:</strong> Standar Deviasi (SD): Interpretasi dalam Satuan Asli — Mengembalikan ukuran sebaran ke satuan asli data agar mudah dipahami pembaca bisnis dan peneliti.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5C: Mengembalikan ukuran sebaran ke satuan asli data agar mudah dipahami pembaca bisnis dan peneliti.</p>

  <h4>Poin bahasan</h4>
  <p>SD populasi dan sampel, makna praktis &#x27;sekitar satu simpangan baku dari rata-rata&#x27;, dan ketidaksamaan nilai SD vs MAD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SD sampel: s = sqrt(s^2). Contoh pada sampel [2, 4, 6] -&gt; s = sqrt(4) = 2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika mean skor ujian = 75 dan SD = 8, rentang 1 SD adalah [67, 83]. Jika SD = 20, variasi kemampuan peserta sangat lebar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua portofolio saham sama-sama memberi imbal hasil rata-rata 10%/tahun, tetapi SD 6% menandakan risiko jauh lebih rendah daripada SD 24%. Latihan: interpretasikan 3 pasang (mean, SD).</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada makna praktis SD; inferensi varians dibahas pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam perhitungan Z-score dan aturan empiris Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira SD = 0 berarti tidak ada data, padahal artinya seluruh pengamatan memiliki nilai identik.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>D. Coefficient of Variation (CV) untuk Membandingkan Skala Berbeda</h3></summary>

  <p><strong>Brief:</strong> Coefficient of Variation (CV) untuk Membandingkan Skala Berbeda — Membandingkan tingkat sebaran relatif antar variabel yang memiliki satuan atau orde besaran berbeda.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5D: Membandingkan tingkat sebaran relatif antar variabel yang memiliki satuan atau orde besaran berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Rasio SD terhadap mean (dalam persen), syarat mean &gt; 0 (skala rasio), dan contoh perbandingan lintas metrik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>CV = (s / x-bar) * 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tinggi badan (mean=170 cm, SD=8,5 cm -&gt; CV=5%) lebih seragam relatif dibanding berat badan (mean=65 kg, SD=9,75 kg -&gt; CV=15%).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>CV memungkinkan analis membandingkan kestabilan penjualan produk murah (Rp10.000) dan produk premium (Rp10.000.000). Latihan: hitung CV untuk 3 pasangan metrik berbeda satuan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada skala rasio dengan mean positif yang jauh dari nol.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kelemahan SD saat membandingkan dua satuan berbeda.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung CV pada suhu dalam derajat Celsius karena titik nolnya bersifat arbitrer dan nilai mean bisa mendekati nol.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Median Absolute Deviation (MAD) sebagai Sebaran Tahan Outlier</h3></summary>

  <p><strong>Brief:</strong> Median Absolute Deviation (MAD) sebagai Sebaran Tahan Outlier — Mengukur keragaman data secara robust ketika nilai ekstrem membuat standar deviasi tidak lagi mencerminkan mayoritas.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 5E: Mengukur keragaman data secara robust ketika nilai ekstrem membuat standar deviasi tidak lagi mencerminkan mayoritas.</p>

  <h4>Poin bahasan</h4>
  <p>Langkah perhitungan MAD, faktor skala 1,4826 agar setara SD pada distribusi normal, dan perbandingan stabilitas SD vs MAD.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>MAD = median(|x_i - median(x)|); SD_est ≈ 1,4826 * MAD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Data [10, 11, 12, 13, 14, 100]: median=12,5; simpangan absolut=[2,5, 1,5, 0,5, 0,5, 1,5, 87,5]; MAD=1,5 (jauh lebih stabil daripada SD=35,7).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sistem pemantauan server memakai MAD agar satu lonjakan latensi sesaat tidak memperlebar batas alarm terlalu longgar. Latihan: bandingkan SD vs MAD sebelum dan sesudah menambah 1 outlier.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada sebaran robust deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pemahaman deteksi outlier pada Bab 6 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap MAD dan mean absolute deviation adalah metrik yang sama padahal satu memakai median dan lainnya memakai mean.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Kuartil, Persentil, IQR, dan Transformasi Skala</h2></summary>

<p><strong>Catatan:</strong> Menguraikan posisi relatif suatu pengamatan di dalam dataset menggunakan kuantil dan memahami dampak perubahan skala pada statistik deskriptif.</p>

  <details>
  <summary><h3>A. Persentil, Kuartil (Q1, Q2, Q3), dan Desil</h3></summary>

  <p><strong>Brief:</strong> Persentil, Kuartil (Q1, Q2, Q3), dan Desil — Membagi data terurut ke dalam potongan proporsi yang sama untuk membaca peringkat dan ambang batas layanan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6A: Membagi data terurut ke dalam potongan proporsi yang sama untuk membaca peringkat dan ambang batas layanan.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi persentil ke-p, hubungan Q1=P25, Q2=P50, Q3=P75, perbedaan metode interpolasi (linear, inclusive, exclusive), serta arti P95/P99.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Posisi interpolasi umum: idx = (p / 100) * (n - 1) pada indeks berbasis nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika P95 latensi aplikasi = 420 ms, artinya 95% permintaan selesai &lt;= 420 ms dan hanya 5% paling lambat di atas 420 ms.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skor ujian nasional menampilkan peringkat persentil agar siswa tahu posisinya dibanding seluruh peserta lain. Latihan: hitung Q1, Q2, Q3 untuk 12 data terurut.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada perhitungan kuantil deskriptif; perhatikan beda tipis antar pustaka seperti NumPy/Excel.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi IQR (6B) dan diagram boxplot (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur persentase nilai (skor 80%) dengan persentil ke-80 (lebih baik dari 80% peserta).</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>B. Interquartile Range (IQR) dan Pagar Pencilan Tukey</h3></summary>

  <p><strong>Brief:</strong> Interquartile Range (IQR) dan Pagar Pencilan Tukey — Menghitung lebar 50% data bagian tengah sekaligus menetapkan aturan standar untuk menandai calon outlier.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6B: Menghitung lebar 50% data bagian tengah sekaligus menetapkan aturan standar untuk menandai calon outlier.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus IQR = Q3 - Q1, pagar dalam (1,5*IQR), pagar luar (3,0*IQR), dan pemisahan kandidat anomali vs kesalahan input.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lower fence = Q1 - 1,5*IQR; Upper fence = Q3 + 1,5*IQR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dataset dengan Q1=20, Q3=36 (IQR=16), pagar dalam berada di [20 - 24, 36 + 24] = [-4, 60]. Nilai 78 ditandai sebagai calon outlier atas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pagar Tukey mengungkap 6 transaksi bernilai tak wajar dalam audit biaya perjalanan dinas bulanan. Latihan: tentukan batas outlier dalam dan ekstrem untuk satu dataset 15 angka.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas deteksi kandidat outlier deskriptif; penghapusan data wajib mempertimbangkan konteks domain.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menggambar whisker dan titik pada boxplot (Bab 10).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghapus seluruh titik di luar pagar Tukey tanpa memeriksa apakah titik tersebut justru fenomena bisnis nyata paling berharga.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda_d.htm">NIST EDA Detailed Table of Contents</a>.</p>

  </details>

  <details>
  <summary><h3>C. Five-Number Summary dan Pembanding Cepat Antar Kelompok</h3></summary>

  <p><strong>Brief:</strong> Five-Number Summary dan Pembanding Cepat Antar Kelompok — Merangkum distribusi suatu kelompok hanya dengan lima angka kunci yang tahan terhadap nilai ekstrem.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6C: Merangkum distribusi suatu kelompok hanya dengan lima angka kunci yang tahan terhadap nilai ekstrem.</p>

  <h4>Poin bahasan</h4>
  <p>Komponen (Min, Q1, Median, Q3, Max), tabel perbandingan lintas kategori, dan cara membaca simetri cepat dari jarak Q2-Q1 vs Q3-Q2.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Simetri tengah: jika (Q3 - Q2) ≈ (Q2 - Q1), bagian tengah distribusi relatif simetris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua departemen: Tim A (25, 40, 50, 60, 75) simetris; Tim B (25, 30, 35, 65, 95) miring kanan tajam karena Q3-Q2 (30) &gt;&gt; Q2-Q1 (5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Laporan hasil belajar membandingkan ringkasan 5 angka dari 4 program studi dalam satu tabel ringkas. Latihan: nilai simetri dan rentang sebaran dari 3 five-number summary.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi ringkasan lima angka.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi numerik langsung dari grafik boxplot Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan rata-rata saja ketika membandingkan beberapa kelompok kecil yang sangat miring.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Efek Transformasi Linier (Tambah &amp; Kali) pada Mean, SD, dan IQR</h3></summary>

  <p><strong>Brief:</strong> Efek Transformasi Linier (Tambah &amp; Kali) pada Mean, SD, dan IQR — Memprediksi secara instan perubahan seluruh ukuran deskriptif saat data digeser atau dikonversi skala (misal Celsius ke Fahrenheit).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6D: Memprediksi secara instan perubahan seluruh ukuran deskriptif saat data digeser atau dikonversi skala (misal Celsius ke Fahrenheit).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan y = a + b*x: ukuran lokasi ikut digeser (+a) dan dikali (b); ukuran sebaran hanya dikali |b| (tidak terpengaruh geseran +a).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>mean(a + bX) = a + b*mean(X); median(a + bX) = a + b*median(X); SD(a + bX) = |b|*SD(X); Var(a + bX) = b^2*Var(X).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi Celsius ke Fahrenheit (F = 32 + 1,8*C): jika mean=20 C dan SD=5 C, maka mean=68 F dan SD=9 F (bukan 41 F).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemberian bonus tetap Rp500.000 kepada seluruh karyawan menaikkan rata-rata dan median gaji sebesar Rp500.000 tanpa mengubah SD maupun IQR. Latihan: hitung perubahan mean, var, SD, dan IQR untuk 2 transformasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada transformasi linier satu variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung proses standardisasi Z-score pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menambahkan konstanta geseran (+a) ke nilai standar deviasi atau rentang saat menghitung ulang transformasi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Transformasi Non-Linier Ringkas (Log dan Akar Kuadrat)</h3></summary>

  <p><strong>Brief:</strong> Transformasi Non-Linier Ringkas (Log dan Akar Kuadrat) — Mengenali kapan transformasi log membantu memvisualisasikan data miring kanan ekstrem dalam analisis deskriptif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 6E: Mengenali kapan transformasi log membantu memvisualisasikan data miring kanan ekstrem dalam analisis deskriptif.</p>

  <h4>Poin bahasan</h4>
  <p>Sifat kompresi skala logaritma, syarat data positif (atau log1p untuk data dengan nol), dan peringatan interpretasi kembali ke satuan asli.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>log1p(x) = ln(1 + x); memadatkan rentang orde besaran 10^1 hingga 10^6 agar pola terlihat jelas di grafik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dataset pendapatan atau ukuran berkas server yang membentang dari 1 KB hingga 10 GB jauh lebih mudah dipahami pada sumbu logaritmik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Visualisasi harga properti dengan sumbu log memisahkan tiga klaster rumah yang sebelumnya menumpuk menjadi satu batang sempit di kiri. Latihan: tentukan variabel mana yang diuntungkan transformasi log.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada kegunaan eksploratif transformasi log; regresi log-linear dibahas pada buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memahami diagnosis kemiringan pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan `log(x)` langsung pada kolom yang berisi nilai 0 atau negatif tanpa pemeriksaan terlebih dahulu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Bentuk Distribusi — Skewness dan Kurtosis</h2></summary>

<p><strong>Catatan:</strong> Mengukur derajat kemiringan (asimetri) dan keruncingan ekor distribusi secara kuantitatif untuk melengkapi mean dan standar deviasi.</p>

  <details>
  <summary><h3>A. Skewness (Kemiringan): Interpretasi Positif, Negatif, dan Nol</h3></summary>

  <p><strong>Brief:</strong> Skewness (Kemiringan): Interpretasi Positif, Negatif, dan Nol — Menghitung dan menafsirkan ukuran asimetri distribusi di sekitar nilai rata-ratanya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7A: Menghitung dan menafsirkan ukuran asimetri distribusi di sekitar nilai rata-ratanya.</p>

  <h4>Poin bahasan</h4>
  <p>Momen terpusat ketiga, rumus skewness sampel terbias/tak terbias (Fisher-Pearson), batas praktis interpretasi (|skew| &lt; 0,5 relatif simetris).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skewness = E[((X - mu) / sigma)^3]. Positif =&gt; ekor kanan panjang; Negatif =&gt; ekor kiri panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai skewness = +2,1 pada distribusi lama waktu pengiriman menunjukkan sebagian besar paket cepat namun segelintir paket sangat terlambat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Nilai ujian yang terlalu mudah menghasilkan skewness negatif (-1,4) karena mayoritas siswa menumpuk di dekat nilai 90–100. Latihan: tafsirkan 4 nilai skewness mulai -2,0 hingga +3,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tafsir deskriptif skewness.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan secara numerik pola posisi mean/median/modus dari Bab 3D.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan angka skewness = 0 sebagai bukti tunggal simetri padahal distribusi tertentu bisa tidak lazim.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Kurtosis dan Excess Kurtosis: Makna Ketebalan Ekor</h3></summary>

  <p><strong>Brief:</strong> Kurtosis dan Excess Kurtosis: Makna Ketebalan Ekor — Memahami bahwa kurtosis mengukur beratnya ekor dan frekuensi nilai ekstrem (bukan sekadar ketajaman puncak).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7B: Memahami bahwa kurtosis mengukur beratnya ekor dan frekuensi nilai ekstrem (bukan sekadar ketajaman puncak).</p>

  <h4>Poin bahasan</h4>
  <p>Momen terpusat keempat, perbedaan kurtosis Pearson (normal=3) vs excess kurtosis Fisher (normal=0), leptokurtik, mesokurtik, dan platikurtik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Excess Kurtosis = E[((X - mu) / sigma)^4] - 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Distribusi imbal hasil keuangan harian sering memiliki excess kurtosis &gt; 5 (leptokurtik/ekor gemuk), artinya kejadian ekstrem terjadi lebih sering dari perkiraan kurva normal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pemahaman ekor gemuk membantu tim risiko tidak meremehkan peluang kerugian harian ekstrem. Latihan: klasifikasikan 4 nilai excess kurtosis ke mesokurtik, leptokurtik, atau platikurtik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada makna praktis ketebalan ekor pada data nyata.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi gambaran bentuk distribusi bersama skewness (7A).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan kurtosis semata sebagai &#x27;seberapa runcing puncaknya&#x27; dan mengabaikan peran utama ekor ekstremnya.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali Pola Unimodal, Bimodal, Uniform, dan Power-Law</h3></summary>

  <p><strong>Brief:</strong> Mengenali Pola Unimodal, Bimodal, Uniform, dan Power-Law — Mengaitkan bentuk distribusi visual dengan fenomena proses bisnis atau fisik yang melahirkannya.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7C: Mengaitkan bentuk distribusi visual dengan fenomena proses bisnis atau fisik yang melahirkannya.</p>

  <h4>Poin bahasan</h4>
  <p>Ciri distribusi simetris lonceng, bimodal (dua subpopulasi tercampur), seragam/uniform, serta ekor panjang (Pareto/power-law).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Indikasi pencampuran subpopulasi: dua puncak terpisah jelas mengisyaratkan perlunya segmentasi kelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Campuran tinggi badan pemain basket dan rata-rata orang dewasa menciptakan kurva bimodal; memisahkan kelompok menghasilkan dua distribusi simetris rapi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Distribusi pengikut media sosial mengikuti pola power-law di mana sebagian kecil kreator memegang mayoritas trafik. Latihan: petakan 5 fenomena kehidupan nyata ke bentuk distribusinya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi kualitatif dan eksploratif bentuk distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi panduan segmentasi sebelum membuat perbandingan kelompok pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan satu rata-rata gabungan pada dataset bimodal yang sebenarnya berasal dari dua segmen berbeda.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Hubungan Bentuk Distribusi dengan Pemusatan &amp; Sebaran Pilihan</h3></summary>

  <p><strong>Brief:</strong> Hubungan Bentuk Distribusi dengan Pemusatan &amp; Sebaran Pilihan — Menjadikan angka skewness dan kurtosis sebagai dasar objektif dalam memilih pasangan ringkasan (Mean+SD vs Median+IQR).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7D: Menjadikan angka skewness dan kurtosis sebagai dasar objektif dalam memilih pasangan ringkasan (Mean+SD vs Median+IQR).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan praktis ambang |skew| &gt; 1, pemeriksaan kehadiran ekor tebal, dan pelaporan kombinasi pada dataset batas abu-abu.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila |skew| &lt;= 0,5 dan tidak ada outlier kuat -&gt; Mean &amp; SD; bila |skew| &gt; 1 atau kurtosis tinggi -&gt; Median &amp; IQR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dataset klaim asuransi dengan skew = +4,2, menyajikan Median + IQR beserta P95 jauh lebih jujur bagi tim aktuaria.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memeriksa skewness secara otomatis dalam skrip EDA mempercepat keputusan metrik ringkasan untuk puluhan kolom sekaligus. Latihan: tentukan pasangan statistik terbaik untuk 4 profil data.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada keputusan pelaporan deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum Bab 3, 5, 6, dan 7 dalam satu kaidah kerja terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan laporan dengan menyajikan Mean bersama IQR atau Median bersama SD tanpa alasan jelas.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Anscombe&#x27;s Quartet dan Perlunya Melihat Grafik</h3></summary>

  <p><strong>Brief:</strong> Anscombe&#x27;s Quartet dan Perlunya Melihat Grafik — Membuktikan bahwa statistik ringkasan identik tetap dapat menyembunyikan pola data yang sama sekali berbeda.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 7E: Membuktikan bahwa statistik ringkasan identik tetap dapat menyembunyikan pola data yang sama sekali berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Empat dataset terkenal Frank Anscombe dengan mean X/Y, varians X/Y, dan korelasi sama namun bentuk sebaran bertolak belakang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keempat set memiliki mean(X)=9, mean(Y)=7,50, var(X)=11, var(Y)=4,12, r=0,816.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sandingkan tabel ringkasan numerik dengan minimal satu plot distribusi (histogram/boxplot/scatter) sebelum menyimpulkan pola data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Datasaurus Dozen memperluas prinsip Anscombe dengan menunjukkan 13 bentuk gambar berbeda (termasuk siluet dinosaurus) yang memiliki ringkasan statistik serupa. Latihan: sebutkan 3 risiko jika hanya membaca tabel angka tanpa grafik.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar visualisasi sebelum mendalami grafik pada Bab 9–12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh bab numerik (Bab 3–7) ke visualisasi (Bab 9–12).</p>

  <h4>Kesalahan umum</h4>
  <p>Merasa cukup hanya dengan membaca `df.describe()` tanpa pernah memvisualisasikan distribusi kolom penting.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Standardisasi, Z-Score, dan Aturan Empiris</h2></summary>

<p><strong>Catatan:</strong> Menggunakan nilai standar (Z-score) dan aturan probabilitas deskriptif untuk membandingkan posisi relatif serta menilai kewajaran sebaran.</p>

  <details>
  <summary><h3>A. Konsep dan Rumus Z-Score (Skor Baku)</h3></summary>

  <p><strong>Brief:</strong> Konsep dan Rumus Z-Score (Skor Baku) — Mengubah nilai mentah ke skala standar tanpa satuan untuk mengukur jarak pengamatan dari mean dalam satuan standar deviasi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8A: Mengubah nilai mentah ke skala standar tanpa satuan untuk mengukur jarak pengamatan dari mean dalam satuan standar deviasi.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus z = (x - mu)/sigma, makna tanda positif/negatif, sifat mean(Z)=0 dan SD(Z)=1, serta keterbatasan jika distribusi sangat miring.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Z = (x - x-bar) / s.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai Matematika 82 (mean=70, SD=6 -&gt; Z=+2,0) secara relatif lebih tinggi dibanding Bahasa 88 (mean=80, SD=8 -&gt; Z=+1,0).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Z-score memungkinkan perbandingan langsung skor dari dua jenis tes dengan rentang penilaian berbeda. Latihan: hitung Z-score untuk 4 pasangan nilai mentah dan interpretasikan.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada standardisasi deskriptif; pembacaan p-value tabel Z inferensial dibahas di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai transformasi linier dari Bab 6D dengan a=-mean/SD dan b=1/SD.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan Z-score &gt; 2 pasti aneh secara universal padahal pada data miring kanan ekstrem hal itu bisa sering terjadi.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Aturan Empiris (68-95-99,7) untuk Distribusi Normal</h3></summary>

  <p><strong>Brief:</strong> Aturan Empiris (68-95-99,7) untuk Distribusi Normal — Memperkirakan proporsi pengamatan yang jatuh di dalam 1, 2, dan 3 standar deviasi pada distribusi berbentuk lonceng simetris.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8B: Memperkirakan proporsi pengamatan yang jatuh di dalam 1, 2, dan 3 standar deviasi pada distribusi berbentuk lonceng simetris.</p>

  <h4>Poin bahasan</h4>
  <p>Cakupan ~68,3% di ±1 SD, ~95,4% di ±2 SD, ~99,7% di ±3 SD, serta syarat ketat simetri dan unimodal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang normal: [mu - k*sigma, mu + k*sigma] untuk k = 1, 2, 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika tinggi badan pria memiliki mean=170 cm dan SD=6 cm (berbentuk lonceng), sekitar 95% populasi berada di rentang 158 cm hingga 182 cm.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Departemen kontrol kualitas memperkirakan hanya ~0,3% baut yang berada di luar batas 3 SD saat proses manufaktur stabil. Latihan: hitung rentang 68%, 95%, dan 99,7% dari 2 contoh distribusi normal.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku hampiran untuk distribusi mendekati normal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting ke konsep batas kontrol kualitas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan aturan 68-95-99,7 secara membabi buta pada data pendapatan atau jumlah klik yang sangat miring.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Pertidaksamaan Chebyshev untuk Sebarang Bentuk Distribusi</h3></summary>

  <p><strong>Brief:</strong> Pertidaksamaan Chebyshev untuk Sebarang Bentuk Distribusi — Menentukan batas bawah proporsi pengamatan dalam jarak k standar deviasi tanpa perlu asumsi distribusi normal.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8C: Menentukan batas bawah proporsi pengamatan dalam jarak k standar deviasi tanpa perlu asumsi distribusi normal.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus 1 - 1/k^2 untuk k &gt; 1, nilai untuk k=2 (&gt;=75%), k=3 (&gt;=88,9%), dan perbandingan konservatif terhadap aturan empiris.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(|X - mu| &lt; k*sigma) &gt;= 1 - 1/k^2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk sebarang dataset dengan mean=50 dan SD=10, minimal 75% data dijamin berada dalam rentang [30, 70] (k=2) dan minimal 88,9% di [20, 80] (k=3).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berguna sebagai pengaman matematis awal ketika bentuk distribusi suatu metrik operasional belum diketahui pasti. Latihan: bandingkan batas Chebyshev vs Empiris untuk k=2, 3, 4.</p>

  <h4>Batas Cakupan</h4>
  <p>Batas bawah matematis deskriptif yang berlaku universal.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterbatasan aturan empiris pada subbab 8B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira batas Chebyshev menyatakan tepat 75% data, padahal artinya &#x27;paling sedikit 75% data&#x27;.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Deteksi Outlier dengan Z-Score vs Modified Z-Score</h3></summary>

  <p><strong>Brief:</strong> Deteksi Outlier dengan Z-Score vs Modified Z-Score — Membandingkan keefektifan ambang |Z| &gt; 3 dengan versi robust berbasis median dan MAD pada dataset kecil dan miring.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8D: Membandingkan keefektifan ambang |Z| &gt; 3 dengan versi robust berbasis median dan MAD pada dataset kecil dan miring.</p>

  <h4>Poin bahasan</h4>
  <p>Masalah efek masking (outlier besar menggelembungkan SD sehingga Z terlihat kecil), rumus Modified Z = 0,6745*(x - median)/MAD, dan ambang |M| &gt; 3,5.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang klasik: |Z| &gt; 3; Ambang robust: |M_i| = |0,6745 * (x_i - median) / MAD| &gt; 3,5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada sampel kecil n=6 berisi satu nilai ekstrem, Z-score maksimum sering gagal melewati 2,0, namun Modified Z langsung menandainya &gt; 5,0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis audit pengeluaran kecil memakai Modified Z untuk menangkap klaim mencurigakan tanpa tertutupi satu transaksi proyek besar. Latihan: hitung dan bandingkan kedua skor pada satu sampel 7 angka.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi outlier deskriptif dalam EDA.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan pemantauan anomali pipeline pada Buku 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan batas |Z| &gt; 3 sebagai aturan hapus otomatis tanpa memeriksa konteks sumber data.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Normalisasi Min-Max vs Standardisasi Z-Score dalam Ringkasan</h3></summary>

  <p><strong>Brief:</strong> Normalisasi Min-Max vs Standardisasi Z-Score dalam Ringkasan — Memilih metode penskalaan yang sesuai saat menyajikan banyak variabel dengan rentang berbeda dalam satu tabel atau grafik perbandingan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 8E: Memilih metode penskalaan yang sesuai saat menyajikan banyak variabel dengan rentang berbeda dalam satu tabel atau grafik perbandingan.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus Min-Max [0, 1], kepekaan Min-Max terhadap outlier, stabilitas Z-score, dan panduan pemilihan untuk visualisasi profil multivariat.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>x_minmax = (x - x_min) / (x_max - x_min); x_z = (x - mean) / SD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada radar chart perbandingan 5 cabang toko, normalisasi Min-Max membuat setiap sumbu mudah dibaca dari 0% hingga 100%, selama tidak ada outlier tunggal ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat satu cabang memiliki nilai ekstrem 10x lipat, seluruh 4 cabang lain pada skala Min-Max berdesakan dekat angka 0. Latihan: bandingkan hasil kedua penskalaan pada 1 dataset ber-outlier.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penskalaan deskriptif dan visualisasi perbandingan.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup paruh pertama teori numerik menuju visualisasi Bab 9–12.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung kolom dengan satuan juta rupiah terhadap kolom rasio 0–1 di satu grafik tanpa penskalaan terlebih dahulu.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Visualisasi Distribusi Satu Variabel — Histogram dan Density</h2></summary>

<p><strong>Catatan:</strong> Merancang grafik distribusi satu variabel yang jujur, tajam, dan mudah dipahami tanpa distorsi parameter bin.</p>

  <details>
  <summary><h3>A. Membangun dan Membaca Histogram secara Tepat</h3></summary>

  <p><strong>Brief:</strong> Membangun dan Membaca Histogram secara Tepat — Menyajikan distribusi frekuensi variabel kontinu dengan lebar kelas jelas, label sumbu akurat, dan interpretasi puncak serta ekor.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9A: Menyajikan distribusi frekuensi variabel kontinu dengan lebar kelas jelas, label sumbu akurat, dan interpretasi puncak serta ekor.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan histogram vs bar chart (sumbu kontinu tanpa celah vs diskrit bercelah), sumbu Y frekuensi vs kepadatan (density), dan pemeriksaan bentuk.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada histogram densitas, luas batang (lebar * tinggi) merepresentasikan proporsi data sehingga total luas = 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan dua dataset berukuran berbeda (n=200 dan n=2.000) dengan sumbu `density=True` agar bentuk distribusinya dapat ditumpuk adil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Histogram waktu penyelesaian tiket dukungan langsung memperlihatkan sebagian besar selesai di bawah 2 jam dengan ekor panjang hingga 3 hari. Latihan: evaluasi 3 histogram dan deskripsikan pusat, sebaran, dan bentuknya.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi statistik histogram; pengaturan CSS/tema grafik spesifik berada di luar cakupan.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan tabel frekuensi dari Bab 2D ke bentuk visual.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan histogram untuk variabel kategorikal nominal atau menyimpulkan kepadatan dari tinggi batang pada lebar bin yang tidak seragam.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda_d.htm">NIST EDA Detailed Table of Contents</a>.</p>

  </details>

  <details>
  <summary><h3>B. Sensitivitas Lebar Bin dan Aturan Penentuan Otomatis</h3></summary>

  <p><strong>Brief:</strong> Sensitivitas Lebar Bin dan Aturan Penentuan Otomatis — Menunjukkan bagaimana mengubah jumlah bin dapat memunculkan atau menyembunyikan fitur penting dalam distribusi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9B: Menunjukkan bagaimana mengubah jumlah bin dapat memunculkan atau menyembunyikan fitur penting dalam distribusi.</p>

  <h4>Poin bahasan</h4>
  <p>Uji minimal 3 nilai bin (terlalu kasar, optimal, terlalu halus), perbandingan Sturges, Scott, dan Freedman-Diaconis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu coba `bins = 10, 25, 50` saat EDA untuk memastikan puncak bimodal bukan sekadar artefak pemotongan batas kelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada 1.000 pengamatan miring, aturan Freedman-Diaconis sering menghasilkan bin lebih tajam dibanding Sturges karena memakai IQR yang tahan outlier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti bin histogram dari 5 ke 20 mengungkap bahwa waktu login pengguna sebenarnya memiliki dua puncak terpisah. Latihan: bandingkan hasil jumlah bin dari 3 aturan untuk n=500.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas pemilihan bin eksploratif.</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti teori binning Bab 2D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercayai satu nilai default bin dari perangkat lunak grafik tanpa pernah menguji sensitivitasnya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Kernel Density Estimation (KDE) dan Risiko Over-Smoothing</h3></summary>

  <p><strong>Brief:</strong> Kernel Density Estimation (KDE) dan Risiko Over-Smoothing — Menggunakan kurva kepadatan mulus untuk membandingkan distribusi antar beberapa kelompok tanpa keramaian batang histogram.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9C: Menggunakan kurva kepadatan mulus untuk membandingkan distribusi antar beberapa kelompok tanpa keramaian batang histogram.</p>

  <h4>Poin bahasan</h4>
  <p>Konsep jendela kernel Gaussian, pengaruh parameter bandwidth, masalah kebocoran batas (misal kurva melewati nol pada data positif), dan syarat ukuran sampel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bandwidth besar -&gt; kurva terlalu halus (over-smooth, puncak menyatu); bandwidth kecil -&gt; kurva bergerigi (under-smooth).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tumpuk 3 kurva KDE untuk membandingkan distribusi waktu kirim tiga ekspedisi logistik dalam satu bingkai bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada data harga yang selalu &gt;= 0, kurva KDE tampak memanjang ke nilai negatif di sebelah kiri jika tidak dibatasi (clipped). Latihan: sebutkan 2 kelebihan dan 2 kelemahan KDE dibanding histogram.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi praktis KDE sebagai grafik deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Pelengkap visual histogram pada subbab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kurva KDE pada sampel sangat kecil (n &lt; 15) sehingga menimbulkan kesan kepadatan kontinu palsu.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Empirical Cumulative Distribution Function (ECDF)</h3></summary>

  <p><strong>Brief:</strong> Empirical Cumulative Distribution Function (ECDF) — Membaca persentil, median, dan perbandingan dominasi antar kelompok secara eksak tanpa bergantung pada pilihan bin.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9D: Membaca persentil, median, dan perbandingan dominasi antar kelompok secara eksak tanpa bergantung pada pilihan bin.</p>

  <h4>Poin bahasan</h4>
  <p>Definisi proporsi pengamatan &lt;= x, tangga vertikal pada titik data, cara membaca Q1/Q2/Q3/P95 langsung dari sumbu Y, dan keunggulan bebas hyperparameter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>F_n(x) = (1/n) * sum I(x_i &lt;= x), selalu naik monoton dari 0 menuju 1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik garis mendatar dari Y = 0,90 hingga memotong kurva ECDF lalu turun ke sumbu X untuk memperoleh nilai persentil ke-90 secara akurat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>ECDF waktu respons API memperlihatkan dengan tegas bahwa Layanan A selalu lebih cepat daripada Layanan B di setiap titik persentil dari P10 hingga P99. Latihan: baca median dan IQR dari satu sketsa ECDF.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan deskriptif ECDF.</p>

  <h4>Keterkaitan</h4>
  <p>Alternatif paling bersih untuk perbandingan kuantil lintas kelompok.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ECDF hanya karena kurang populer dibanding histogram padahal ECDF tidak menyembunyikan data akibat binning.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Visualisasi Data Kategorikal: Bar Chart dan Pareto Chart</h3></summary>

  <p><strong>Brief:</strong> Visualisasi Data Kategorikal: Bar Chart dan Pareto Chart — Menyajikan frekuensi kategori dengan rapi melalui pengurutan nilai, orientasi horizontal untuk label panjang, dan kurva kumulatif Pareto.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 9E: Menyajikan frekuensi kategori dengan rapi melalui pengurutan nilai, orientasi horizontal untuk label panjang, dan kurva kumulatif Pareto.</p>

  <h4>Poin bahasan</h4>
  <p>Kapan memakai horizontal bar chart, urutan menurun (sorted by count), prinsip 80/20 pada diagram Pareto, dan alasan menghindari pie chart banyak irisan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Diagram Pareto menggabungkan batang frekuensi menurun dengan garis persentase kumulatif menuju 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika 3 jenis keluhan pelanggan teratas menyumbang 82% dari total tiket, fokuskan perbaikan operasional pada tiga kategori tersebut terlebih dahulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah pie chart 11 irisan menjadi horizontal bar chart terurut membuat pembaca menemukan kategori teratas dalam 1 detik. Latihan: rancang rekomendasi grafik untuk 4 pertanyaan kategorikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas visualisasi deskriptif variabel kategorikal.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab grafik satu variabel menuju boxplot pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pie chart untuk &gt; 5 kategori atau menampilkan diagram batang tidak berurutan pada variabel nominal.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Boxplot, Violin Plot, dan Visualisasi Kuantil</h2></summary>

<p><strong>Catatan:</strong> Menguasai diagram kotak-garis (boxplot) sebagai sarana ringkas untuk membandingkan pusat, sebaran, simetri, dan pencilan lintas beberapa kelompok.</p>

  <details>
  <summary><h3>A. Anatomi Boxplot: Kotak IQR, Median, Whisker, dan Flier</h3></summary>

  <p><strong>Brief:</strong> Anatomi Boxplot: Kotak IQR, Median, Whisker, dan Flier — Membaca seluruh komponen boxplot secara tepat tanpa salah mengartikan ujung garis whisker sebagai nilai minimum dan maksimum mutlak.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10A: Membaca seluruh komponen boxplot secara tepat tanpa salah mengartikan ujung garis whisker sebagai nilai minimum dan maksimum mutlak.</p>

  <h4>Poin bahasan</h4>
  <p>Batas bawah kotak (Q1), garis tengah (median/Q2), batas atas kotak (Q3), whisker (titik terjauh di dalam 1,5*IQR), serta titik pencilan (fliers).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tinggi kotak = IQR = Q3 - Q1; whisker memanjang maksimal ke Q1 - 1,5*IQR dan Q3 + 1,5*IQR.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika sebuah kelompok memiliki outlier atas ekstrem, titik tersebut digambar terpisah di atas whisker sehingga skala kotak tengah tetap mudah dibandingkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Visualisasi matplotlib boxplot memungkinkan pengaktifan `showmeans=True` untuk menyandingkan posisi mean dan median sekaligus. Latihan: identifikasi Q1, median, Q3, dan jumlah outlier dari contoh boxplot.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan dan konstruksi boxplot standar Tukey.</p>

  <h4>Keterkaitan</h4>
  <p>Representasi visual dari ringkasan lima angka dan pagar Tukey Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ujung whisker selalu berarti nilai minimum dan maksimum absolut ketika terdapat titik outlier di luarnya.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Keterbatasan Boxplot: Menyembunyikan Distribusi Bimodal</h3></summary>

  <p><strong>Brief:</strong> Keterbatasan Boxplot: Menyembunyikan Distribusi Bimodal — Menyadari kapan dua kelompok dengan boxplot identik memiliki struktur data internal yang sangat berbeda.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10B: Menyadari kapan dua kelompok dengan boxplot identik memiliki struktur data internal yang sangat berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Hilangnya informasi puncak ganda dan celah kosong di dalam kotak IQR, serta solusinya menggunakan violin plot atau overlay titik strip/swarm.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi aman: Boxplot + Jitter/Strip Plot (untuk n &lt; 200) atau Violin Plot (untuk n &gt;= 200).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua dataset (satu distribusi normal, satu distribusi bimodal di kedua sisi kotak) dapat menampilkan posisi Q1, Q2, dan Q3 yang nyaris sama persis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menambahkan titik data semi-transparan di atas boxplot nilai ujian mengungkap bahwa kelas B sebenarnya terbagi dua kelompok besar (nilai sangat tinggi dan sangat rendah). Latihan: pilih perbaikan visual untuk 3 kasus dataset.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketajaman interpretasi visual distribusi.</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan pelajaran Anscombe&#x27;s Quartet pada Bab 7E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan boxplot sendirian pada data berukuran kecil (n &lt; 10) di mana satu kotak memberikan ilusi kepastian distribusi.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Violin Plot: Menggabungkan Boxplot dan Kurva KDE</h3></summary>

  <p><strong>Brief:</strong> Violin Plot: Menggabungkan Boxplot dan Kurva KDE — Menampilkan informasi kepadatan penuh sekaligus posisi kuantil saat membandingkan banyak kelompok berukuran besar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10C: Menampilkan informasi kepadatan penuh sekaligus posisi kuantil saat membandingkan banyak kelompok berukuran besar.</p>

  <h4>Poin bahasan</h4>
  <p>Lebar kurva KDE simetris, mini-boxplot di bagian tengah, risiko over-smoothing pada sampel kecil, serta parameter bandwidth.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bagian terlebar violin menunjukkan modus kepadatan tertinggi dari kelompok tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada data skor kepuasan pelanggan, violin plot langsung memperlihatkan lonjakan besar pada nilai 5 dan nilai 1 dibanding rata-rata moderat 3,4.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim produk membandingkan distribusi durasi sesi antara 4 platform perangkat menggunakan split violin plot. Latihan: bandingkan kapan boxplot lebih ringkas vs violin plot lebih informatif.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada penggunaan eksploratif violin plot.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan KDE Bab 9C dan Boxplot Bab 10A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan lebar absolut antar violin yang memiliki ukuran sampel berbeda jauh tanpa menyertakan label `n` pada tiap kategori.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan Multi-Kelompok Side-by-Side</h3></summary>

  <p><strong>Brief:</strong> Perbandingan Multi-Kelompok Side-by-Side — Menyusun urutan kelompok yang logis, sumbu Y yang seragam, dan label ukuran sampel jelas agar perbandingan antar kategori akurat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10D: Menyusun urutan kelompok yang logis, sumbu Y yang seragam, dan label ukuran sampel jelas agar perbandingan antar kategori akurat.</p>

  <h4>Poin bahasan</h4>
  <p>Pengurutan berdasarkan median kelompok, orientasi horizontal untuk nama kategori panjang, anotasi `n=...`, dan penggunaan sumbu log bila rentang timpang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Wajib `sharey=True` (atau batas sumbu identik) ketika menyandingkan dua atau lebih panel boxplot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Mengurutkan 8 cabang toko dari median waktu layanan tertinggi ke terendah langsung menonjolkan cabang mana yang paling membutuhkan intervensi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penambahan label `n` mengungkapkan bahwa kategori &#x27;Lainnya&#x27; yang tampak menyimpang ternyata hanya berisi 4 pengamatan. Latihan: perbaiki tata letak 1 grafik perbandingan 6 kelompok.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip penyajian perbandingan deskriptif antar kategori.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan ukuran deskriptif dengan narasi laporan bisnis Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyandingkan dua panel boxplot dengan rentang sumbu Y berbeda sehingga perbedaan kecil tampak besar.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Notched Boxplot untuk Perbandingan Visual Awal Median</h3></summary>

  <p><strong>Brief:</strong> Notched Boxplot untuk Perbandingan Visual Awal Median — Memahami makna lekukan (notch) di sekitar median sebagai indikator visual kasar kesamaan atau perbedaan median antar kelompok.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 10E: Memahami makna lekukan (notch) di sekitar median sebagai indikator visual kasar kesamaan atau perbedaan median antar kelompok.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus hampiran notch `median ± 1,57 * IQR / sqrt(n)`, syarat ukuran sampel memadai, dan batasan bahwa notch bukan pengganti uji inferensial formal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lebar notch berbanding terbalik dengan sqrt(n); semakin besar sampel, semakin sempit lekukannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika lekukan pada dua kotak tidak saling tumpang tindih, hal itu menjadi petunjuk awal kuat adanya perbedaan median sebelum diuji lebih lanjut secara formal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam laporan eksploratif, notched boxplot membantu tim riset memprioritaskan pasangan kelompok yang paling layak ditindaklanjuti. Latihan: tafsirkan kondisi notch yang tumpang tindih vs terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai indikator eksploratif; uji signifikansi formal (t-test/Mann-Whitney) dibahas pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Penghubung konseptual ke Buku 19 (Statistik Inferensial).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap lekukan boxplot yang terpisah sebagai bukti konklusif kausalitas atau signifikansi uji formal.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Eksplorasi Hubungan Dua Variabel secara Deskriptif</h2></summary>

<p><strong>Catatan:</strong> Mengukur dan memvisualisasikan arah serta kekuatan hubungan antara dua variabel tanpa melakukan pemodelan regresi.</p>

  <details>
  <summary><h3>A. Scatter Plot: Arah, Bentuk, Kekuatan, dan Outlier Bivariat</h3></summary>

  <p><strong>Brief:</strong> Scatter Plot: Arah, Bentuk, Kekuatan, dan Outlier Bivariat — Membaca hubungan dua variabel numerik langsung dari pola sebaran titik (linear, lengkung, berkelompok, atau acak).</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11A: Membaca hubungan dua variabel numerik langsung dari pola sebaran titik (linear, lengkung, berkelompok, atau acak).</p>

  <h4>Poin bahasan</h4>
  <p>Korelasi positif/negatif/nol, pola non-linear (kuadratik/eksponensial), efek overplotting pada dataset besar (transparansi alpha / hexbin), dan titik pengaruh.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi 4 aspek scatter plot: 1) Arah, 2) Bentuk, 3) Kekuatan, 4) Anomali/Klaster.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada dataset 50.000 titik, gunakan `alpha=0.1` atau plot hexbin agar kepadatan area tengah tidak tertutup menjadi gumpalan hitam pekat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Scatter plot antara jam belajar dan nilai ujian menunjukkan pola melengkung jenuh di atas 6 jam per hari. Latihan: gambarkan 4 bentuk hubungan yang dapat muncul pada scatter plot.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada eksplorasi grafis bivariat; pemodelan garis regresi dibahas di buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung peringatan Anscombe&#x27;s Quartet (Bab 7E).</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menghitung korelasi linear tanpa melihat scatter plot apakah polanya ternyata melengkung.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Kovarians Sampel dan Keterbatasan Satuannya</h3></summary>

  <p><strong>Brief:</strong> Kovarians Sampel dan Keterbatasan Satuannya — Memahami kovarians sebagai ukuran arah pergerakan bersama dua variabel sekaligus alasan sulitnya menilai kekuatan hubungan dari angka kovarians.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11B: Memahami kovarians sebagai ukuran arah pergerakan bersama dua variabel sekaligus alasan sulitnya menilai kekuatan hubungan dari angka kovarians.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus kovarians sampel, arti tanda positif/negatif/nol, ketergantungan terhadap skala variabel X dan Y, serta hubungan dengan matriks kovarians.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>cov(X, Y) = sum((x_i - x-bar)(y_i - y-bar)) / (n - 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika pendapatan diukur dalam rupiah (jutaan) alih-alih dolar, kovarians dengan usia langsung melonjak ribuan kali lipat meski kekuatannya sama persis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kovarians positif antara suhu harian dan penjualan es krim menunjukkan keduanya cenderung bergerak searah. Latihan: hitung kovarians sampel untuk 4 pasangan angka sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Definisi deskriptif kovarians sebelum distandardisasi menjadi korelasi (11C).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar matematis koefisien korelasi Pearson (11C).</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan nilai kovarians 500 pasti lebih kuat hubungannya daripada kovarians 2,5 tanpa memperhitungkan satuan variabelnya.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Korelasi Pearson (r) sebagai Kovarians Terstandardisasi</h3></summary>

  <p><strong>Brief:</strong> Korelasi Pearson (r) sebagai Kovarians Terstandardisasi — Mengukur kekuatan dan arah hubungan linear antara dua variabel numerik pada skala universal [-1, +1].</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11C: Mengukur kekuatan dan arah hubungan linear antara dua variabel numerik pada skala universal [-1, +1].</p>

  <h4>Poin bahasan</h4>
  <p>Rumus Pearson r = cov(X,Y)/(s_x * s_y), panduan kasar kekuatan (|r| &lt; 0,3 lemah, 0,3–0,7 sedang, &gt; 0,7 kuat), serta kepekaan terhadap outlier.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>r = cov(X, Y) / (s_x * s_y); selalu memenuhi -1 &lt;= r &lt;= +1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Nilai r = +0,85 menandakan hubungan linear positif kuat; r = 0 hanya berarti tidak ada hubungan *linear* (masih bisa ada hubungan lengkung sempurna).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu titik data ekstrem dapat menggeser korelasi Pearson dari 0,05 menjadi 0,78 secara menipu. Latihan: hitung efek 1 outlier pada nilai r dari dataset kecil.</p>

  <h4>Batas Cakupan</h4>
  <p>Deskripsi numerik hubungan linear; uji signifikansi p-value korelasi dibahas pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Solusi atas keterbatasan satuan kovarians pada subbab 11B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan korelasi tinggi berarti variabel X *menyebabkan* variabel Y (korelasi bukan kausalitas).</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Korelasi Peringkat Spearman (rho) untuk Hubungan Monoton</h3></summary>

  <p><strong>Brief:</strong> Korelasi Peringkat Spearman (rho) untuk Hubungan Monoton — Mengukur hubungan monoton yang tahan terhadap outlier maupun hubungan non-linear mulus dengan mengubah nilai menjadi peringkat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11D: Mengukur hubungan monoton yang tahan terhadap outlier maupun hubungan non-linear mulus dengan mengubah nilai menjadi peringkat.</p>

  <h4>Poin bahasan</h4>
  <p>Prosedur pemeringkatan data (ranking), perhitungan Pearson pada rank, keunggulan pada data ordinal/miring, dan perbandingan langsung r vs rho.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Spearman rho = Pearson(rank(X), rank(Y)).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika Y = X^3 untuk X &gt; 0, hubungan bersifat melengkung sehingga Pearson &lt; 1, namun Spearman rho = +1,00 karena urutannya monoton sempurna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada evaluasi peringkat kepuasan pelanggan (skala 1–5) vs waktu tunggu ber-outlier, Spearman jauh lebih stabil daripada Pearson. Latihan: hitung Spearman untuk 5 pasangan data.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ukuran deskriptif asosiasi monoton.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keterbatasan korelasi Pearson (11C).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai Spearman pada hubungan berbentuk U yang naik-lalu-turun karena nilai rho bisa mendekati nol.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Tabel Kontingensi (Crosstab) untuk Dua Variabel Kategorikal</h3></summary>

  <p><strong>Brief:</strong> Tabel Kontingensi (Crosstab) untuk Dua Variabel Kategorikal — Merangkum frekuensi bersama, proporsi baris, dan proporsi kolom guna membandingkan distribusi kategori antar kelompok.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11E: Merangkum frekuensi bersama, proporsi baris, dan proporsi kolom guna membandingkan distribusi kategori antar kelompok.</p>

  <h4>Poin bahasan</h4>
  <p>Frekuensi absolut, total marginal, normalisasi baris vs kolom, dan identifikasi perbedaan proporsi yang mencolok.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>P(B | A) = count(A dan B) / count(A) (proporsi baris saat A diletakkan di baris).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menghitung tingkat konversi per kanal iklan: bagi jumlah &#x27;Beli&#x27; dengan total pengunjung tiap kanal (persentase baris), bukan dengan grand total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tabel kontingensi antara tipe langganan dan status churn langsung mengungkap churn 3x lebih tinggi pada paket bulanan dibanding tahunan. Latihan: susun dan tafsirkan crosstab 2x3.</p>

  <h4>Batas Cakupan</h4>
  <p>Deskripsi frekuensi bersama; uji independensi chi-square dibahas pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani analisis dua variabel kategorikal dengan visualisasi stacked bar (11F).</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan angka jumlah mentah antar kategori yang memiliki total populasi sangat timpang.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>.</p>

  </details>

  <details>
  <summary><h3>F. Heatmap Korelasi dan Stacked Bar Chart 100%</h3></summary>

  <p><strong>Brief:</strong> Heatmap Korelasi dan Stacked Bar Chart 100% — Menyajikan pola hubungan multivariat dan komposisi proporsi secara ringkas untuk laporan eksploratif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 11F: Menyajikan pola hubungan multivariat dan komposisi proporsi secara ringkas untuk laporan eksploratif.</p>

  <h4>Poin bahasan</h4>
  <p>Matriks korelasi berwarna divergen (pusat nol netral), penghilangan segitiga atas duplikat, serta perbandingan 100% stacked bar chart untuk crosstab.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala warna divergen: biru tua (-1), putih (0), merah tua (+1) agar nilai netral tidak menyesatkan mata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan `stacked bar 100%` saat ingin menyoroti perubahan pangsa pasar tiap kategori dari tahun ke tahun tanpa terganggu perubahan volume total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Heatmap matriks korelasi 12 variabel dalam EDA segera menyoroti dua pasang fitur yang hampir identik (r = 0,97). Latihan: interpretasikan pola blok pada contoh matriks korelasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada visualisasi deskriptif hubungan multi-variabel.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab eksplorasi bivariat sebelum masuk ke perbandingan deret waktu dan segmentasi (Bab 12).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai palet warna pelangi (rainbow) pada heatmap korelasi sehingga urutan kekuatan angka sulit dibaca.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Paradoks Deskriptif dan Kesalahan Penafsiran Umum</h2></summary>

<p><strong>Catatan:</strong> Mengenali jebakan statistik deskriptif klasik agar analis tidak menarik kesimpulan terbalik dari data yang tampak benar.</p>

  <details>
  <summary><h3>A. Simpson&#x27;s Paradox: Tren Terbalik Saat Data Diagregasi</h3></summary>

  <p><strong>Brief:</strong> Simpson&#x27;s Paradox: Tren Terbalik Saat Data Diagregasi — Memahami bagaimana arah perbandingan dua kelompok dapat berbalik sepenuhnya ketika variabel perancu (confounding) diabaikan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12A: Memahami bagaimana arah perbandingan dua kelompok dapat berbalik sepenuhnya ketika variabel perancu (confounding) diabaikan.</p>

  <h4>Poin bahasan</h4>
  <p>Ilustrasi klasik penerimaan kampus atau tingkat keberhasilan pengobatan, peran bobot ukuran subkelompok, dan pentingnya memeriksa data terstratifikasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bisa terjadi: P(S|A, G1) &gt; P(S|B, G1) dan P(S|A, G2) &gt; P(S|B, G2), namun secara gabungan P(S|A) &lt; P(S|B).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perawatan A unggul di kasus ringan (93% vs 87%) dan kasus berat (73% vs 69%), tetapi rata-rata gabungan tampak kalah karena A jauh lebih sering menangani kasus berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tingkat konversi halaman web baru tampak turun secara total hanya karena porsi trafik ponsel meningkat tajam selama pengujian berlangsung. Latihan: hitung ulang satu contoh numerik Simpson&#x27;s Paradox.</p>

  <h4>Batas Cakupan</h4>
  <p>Penjelasan deskriptif peran pengelompokan; kausalitas formal (DAG) dibahas di buku sains data lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Mewaspadai agregasi buta yang disinggung pada Bab 4A.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempublikasikan angka rata-rata gabungan tanpa memeriksa subkelompok kunci seperti segmen, wilayah, atau tingkat keparahan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>B. Bias Survivorship dalam Ringkasan Historis</h3></summary>

  <p><strong>Brief:</strong> Bias Survivorship dalam Ringkasan Historis — Menyadari bahwa merangkum hanya entitas yang &#x27;selamat&#x27; atau masih aktif menghasilkan gambaran terlalu optimistis.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12B: Menyadari bahwa merangkum hanya entitas yang &#x27;selamat&#x27; atau masih aktif menghasilkan gambaran terlalu optimistis.</p>

  <h4>Poin bahasan</h4>
  <p>Contoh klasik pesawat perang Abraham Wald, churn pelanggan dalam laporan retensi, serta cara mengidentifikasi penyebut yang hilang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Populasi analisis harus mencakup seluruh entitas yang *masuk* pada periode awal (cohort), bukan hanya yang masih bertahan hari ini.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Menghitung rata-rata masa langganan hanya dari pelanggan aktif akan melebih-lebihkan retensi karena pelanggan yang cepat berhenti sudah tidak ada di daftar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis kesuksesan aplikasi hanya mewawancarai startup yang bertahan 5 tahun sehingga melupakan faktor kegagalan mayoritas lainnya. Latihan: temukan potensi survivorship bias pada 3 laporan bisnis.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kesadaran bias saat menafsirkan statistik deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung evaluasi kohort yang jujur pada laporan bisnis (Bab 15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyaring data hanya pada status `active = true` sebelum menghitung rata-rata pendapatan seumur hidup pelanggan.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>C. Ecological Fallacy dan Kesalahan Tingkat Agregasi</h3></summary>

  <p><strong>Brief:</strong> Ecological Fallacy dan Kesalahan Tingkat Agregasi — Menghindari penarikan kesimpulan tentang individu semata dari ringkasan rata-rata kelompok atau wilayah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12C: Menghindari penarikan kesimpulan tentang individu semata dari ringkasan rata-rata kelompok atau wilayah.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan korelasi tingkat negara/kota vs tingkat individu, contoh literasi dan pendapatan antar provinsi, serta kejelasan unit kesimpulan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hubungan antar rata-rata kelompok (X-bar_g, Y-bar_g) tidak otomatis berlaku pada pasangan individu (x_i, y_i).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kota dengan rata-rata pengeluaran restoran tinggi bisa saja berisi segelintir restoran mewah di dekat kawasan bisnis, bukan berarti semua warganya sering makan di luar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyimpulkan perilaku satu nasabah hanya dari rata-rata profil demografi kode posnya dapat menghasilkan keputusan kredit yang tidak adil. Latihan: bedakan kesimpulan agregat vs individu dari 4 contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas ketepatan cakupan klaim deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kehati-hatian unit analisis dari Bab 2B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan angka rata-rata provinsi secara langsung untuk memprediksi atau menilai karakteristik satu orang penduduk.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Base Rate Neglect dan Salah Tafsir Persentase Perubahan</h3></summary>

  <p><strong>Brief:</strong> Base Rate Neglect dan Salah Tafsir Persentase Perubahan — Membedakan kenaikan persentase relatif dari selisih poin persentase absolut agar perubahan kecil tidak dibesar-besarkan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12D: Membedakan kenaikan persentase relatif dari selisih poin persentase absolut agar perubahan kecil tidak dibesar-besarkan.</p>

  <h4>Poin bahasan</h4>
  <p>Poin persentase (%pt) vs persen relatif (%), jebakan penyebut kecil (tumbuh 200% dari 1 ke 3), dan perlunya selalu menyebut angka dasar (base count).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selisih absolut = p_2 - p_1 (poin persen); Perubahan relatif = ((p_2 - p_1) / p_1) * 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi naik dari 1,0% menjadi 1,5% adalah +0,5 poin persentase (bukan &#x27;+0,5%&#x27;), atau setara kenaikan relatif +50%.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berita menyebut &#x27;penjualan produk baru melonjak 400%&#x27; tanpa menyebutkan bahwa jumlahnya naik dari 2 unit menjadi 10 unit. Latihan: hitung keduanya (absolut &amp; relatif) untuk 4 contoh perubahan metrik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketepatan pelaporan persentase dan rasio deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menopang etika komunikasi angka dari Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan &#x27;+2% peningkatan&#x27; padahal maksudnya &#x27;naik 2 poin persentase&#x27; dari 10% menjadi 12% (yang sebenarnya relatif +20%).</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Data Dredging Ringkas dan Peringatan Eksplorasi Tanpa Hipotesis</h3></summary>

  <p><strong>Brief:</strong> Data Dredging Ringkas dan Peringatan Eksplorasi Tanpa Hipotesis — Memahami bahwa mencari pola di puluhan kombinasi segmen pasti memunculkan &#x27;anomali menarik&#x27; akibat kebetulan semata.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 12E: Memahami bahwa mencari pola di puluhan kombinasi segmen pasti memunculkan &#x27;anomali menarik&#x27; akibat kebetulan semata.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan penemuan pola eksploratif vs bukti terkonfirmasi, perlunya menandai temuan EDA sebagai hipotesis awal, dan pencatatan jumlah perbandingan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila mengamati 20 subkelompok sekaligus, secara acak selalu akan ada kelompok tampak tertinggi dan terendah meskipun semuanya seragam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan temuan mengejutkan dalam EDA sebagai &#x27;indikasi awal untuk diuji pada dataset baru atau eksperimen terkontrol&#x27;, bukan fakta final.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis menemukan hari Selasa jam 14.00 memiliki penjualan tertinggi di satu bulan tertentu; bulan berikutnya pola itu menghilang karena hanya fluktuasi acak. Latihan: susun kalimat hati-hati untuk temuan eksploratif.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup konseptual sebelum masuk ke alat komputasi praktis pada Bab 13–14.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pemahaman EDA menuju pengujian hipotesis pada Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan temuan kebetulan dari eksplorasi awal sebagai keputusan bisnis permanen tanpa verifikasi ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Praktik Statistik Deskriptif dengan Python (pandas dan SciPy)</h2></summary>

<p><strong>Catatan:</strong> Mengimplementasikan seluruh perhitungan ringkasan numerik, kuantil, skewness, kurtosis, dan tabel frekuensi secara efisien di Python.</p>

  <details>
  <summary><h3>A. Memaksimalkan `DataFrame.describe()` untuk Inspeksi Cepat</h3></summary>

  <p><strong>Brief:</strong> Memaksimalkan `DataFrame.describe()` untuk Inspeksi Cepat — Mengatur parameter `percentiles`, `include`, dan `exclude` guna memotret kolom numerik, teks, maupun waktu dalam satu perintah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13A: Mengatur parameter `percentiles`, `include`, dan `exclude` guna memotret kolom numerik, teks, maupun waktu dalam satu perintah.</p>

  <h4>Poin bahasan</h4>
  <p>Output numerik (`count, mean, std, min, 25%, 50%, 75%, max`), output objek (`count, unique, top, freq`), `include=&#x27;all&#x27;`, dan kustomisasi persentil P5/P95/P99.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh: `df.describe(percentiles=[0.01, 0.05, 0.25, 0.5, 0.75, 0.95, 0.99], include=&#x27;all&#x27;)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan perhitungan `missing_pct = df.isna().mean() * 100` di samping output `describe()` untuk langsung melihat masalah kelengkapan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu baris fungsi `describe()` pada tabel penjualan 50 kolom langsung mengidentifikasi 2 kolom konstanta (`std=0`) dan 1 kolom tanggal tidak wajar. Latihan: tulis fungsi ringkasan EDA kustom.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada fungsi bawaan pandas untuk EDA; manipulasi DataFrame lanjut dibahas pada buku pemrograman Python.</p>

  <h4>Keterkaitan</h4>
  <p>Otomatisasi tabel ringkasan satu halaman dari Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kolom non-numerik karena `describe()` secara default menyembunyikan kolom teks dan kategorikal.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Skewness, Kurtosis, MAD, dan Rata-Rata Khusus di SciPy</h3></summary>

  <p><strong>Brief:</strong> Menghitung Skewness, Kurtosis, MAD, dan Rata-Rata Khusus di SciPy — Menggunakan `scipy.stats` untuk metrik bentuk distribusi dan ukuran pusat robust yang tidak tersedia lengkap di ringkasan dasar.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13B: Menggunakan `scipy.stats` untuk metrik bentuk distribusi dan ukuran pusat robust yang tidak tersedia lengkap di ringkasan dasar.</p>

  <h4>Poin bahasan</h4>
  <p>Fungsi `skew`, `kurtosis`, `median_abs_deviation`, `trim_mean`, `gmean`, dan `hmean`; kesadaran terhadap parameter `bias` dan `nan_policy`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu periksa `ddof=1` (sampel) vs `ddof=0` (populasi) pada NumPy (`np.std` default `ddof=0`, sedangkan pandas `.std()` default `ddof=1`!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung trimmed mean 10%: `stats.trim_mean(data, proportiontocut=0.1)` dan MAD skala normal: `stats.median_abs_deviation(data, scale=&#x27;normal&#x27;)`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah skrip Python sempat menghasilkan SD berbeda dari Excel karena memakai default `np.std()` (`ddof=0`) alih-alih `ddof=1`. Latihan: bandingkan output `pandas.std()`, `np.std()`, dan `scipy.stats.describe()`.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pemakaian praktis pustaka Python ilmiah standar.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi langsung rumus Bab 4, 5, dan 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur penggunaan `ddof=0` dan `ddof=1` tanpa sadar saat berpindah antara NumPy dan pandas.</p>

  <p><strong>Sumber:</strong> <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>; <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>.</p>

  </details>

  <details>
  <summary><h3>C. Statistik Deskriptif Berkelompok dengan `groupby()` dan `agg()`</h3></summary>

  <p><strong>Brief:</strong> Statistik Deskriptif Berkelompok dengan `groupby()` dan `agg()` — Membuat tabel perbandingan multi-metrik antar cabang, kategori produk, atau periode waktu secara bersih dan terstruktur.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13C: Membuat tabel perbandingan multi-metrik antar cabang, kategori produk, atau periode waktu secara bersih dan terstruktur.</p>

  <h4>Poin bahasan</h4>
  <p>Sintaks named aggregation `.groupby(&#x27;kategori&#x27;).agg(n=(&#x27;nilai&#x27;,&#x27;count&#x27;), median=(&#x27;nilai&#x27;,&#x27;median&#x27;), iqr=...)`, serta fungsi kuantil kustom.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Definisikan fungsi bantu `iqr = lambda s: s.quantile(0.75) - s.quantile(0.25)` untuk langsung dimasukkan ke `.agg()`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan `n`, `median`, `IQR`, dan `mean` per kota dalam satu DataFrame rapi lalu urutkan berdasarkan `median` menurun.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan berkelompok mengungkap bahwa kota dengan total penjualan terbesar justru memiliki rata-rata nilai keranjang terendah. Latihan: buat tabel ringkasan 5 metrik untuk 3 kelompok kategori.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada agregasi deskriptif pandas.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis perbandingan kelompok Bab 10D dan menghindari Simpson&#x27;s Paradox (Bab 12A).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `.mean()` pada seluruh kolom tanpa memeriksa kolom ID numerik yang tidak bermakna untuk dirata-ratakan.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Matriks Korelasi dan Crosstab Ter-normalisasi</h3></summary>

  <p><strong>Brief:</strong> Menghitung Matriks Korelasi dan Crosstab Ter-normalisasi — Menghasilkan tabel korelasi Pearson/Spearman serta tabel kontingensi proporsi baris/kolom dalam hitungan milidetik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13D: Menghasilkan tabel korelasi Pearson/Spearman serta tabel kontingensi proporsi baris/kolom dalam hitungan milidetik.</p>

  <h4>Poin bahasan</h4>
  <p>Metode `df.corr(method=&#x27;pearson&#x27;|&#x27;spearman&#x27;, numeric_only=True)`, `pd.crosstab(..., normalize=&#x27;index&#x27;|&#x27;columns&#x27;, margins=True)`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Selalu gunakan `numeric_only=True` pada versi pandas modern untuk menghindari error tipe kolom teks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan selisih `r_pearson - r_spearman`: selisih besar mengindikasikan adanya outlier kuat atau hubungan non-linear monoton.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan `pd.crosstab(df[&#x27;paket&#x27;], df[&#x27;churn&#x27;], normalize=&#x27;index&#x27;)` langsung menampilkan persentase churn per jenis paket. Latihan: buat crosstab dan hitung kedua korelasi pada satu dataset contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Implementasi praktis konsep bivariat Bab 11.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan input untuk heatmap dan stacked bar Bab 11F.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan `normalize=&#x27;index&#x27;` pada crosstab sehingga hanya membandingkan jumlah mentah dari segmen berbeda ukuran.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>E. Membuat Skrip Laporan EDA Ringkas yang Dapat Dipakai Ulang</h3></summary>

  <p><strong>Brief:</strong> Membuat Skrip Laporan EDA Ringkas yang Dapat Dipakai Ulang — Membungkus seluruh pemeriksaan deskriptif ke dalam satu fungsi Python bersih yang menghasilkan tabel ringkasan dan catatan anomali.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 13E: Membungkus seluruh pemeriksaan deskriptif ke dalam satu fungsi Python bersih yang menghasilkan tabel ringkasan dan catatan anomali.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur fungsi `eda_summary(df)`, deteksi otomatis kolom bernilai konstan/missing tinggi/skewness tinggi, dan ekspor ke Markdown/CSV/HTML.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist otomatis skrip: kolom missing &gt; 20%, kolom unik == 1, kolom |skew| &gt; 1,0, kandidat outlier IQR &gt; 5%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Skrip mengembalikan dua tabel: ringkasan numerik lengkap dan ringkasan kategorikal terurut frekuensi sehingga siap ditempel ke dokumentasi riset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu utilitas EDA bersama membantu seluruh tim analis memulai setiap proyek baru dengan standar pemeriksaan yang sama dalam &lt; 1 menit. Latihan: rancang spesifikasi input/output fungsi `eda_summary`.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada produktivitas analisis deskriptif dalam Python.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab Python sebelum masuk ke alur statistik deskriptif dengan SQL (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis ulang puluhan baris perintah eksplorasi yang sama secara acak di setiap notebook tanpa fungsi bantu yang rapi.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Praktik Statistik Deskriptif dengan SQL di Gudang Data</h2></summary>

<p><strong>Catatan:</strong> Menjalankan perhitungan mean, median, persentil, standar deviasi, dan distribusi langsung di dalam mesin SQL tanpa mengunduh jutaan baris ke laptop.</p>

  <details>
  <summary><h3>A. Fungsi Agregasi Dasar dan Standar Deviasi di SQL</h3></summary>

  <p><strong>Brief:</strong> Fungsi Agregasi Dasar dan Standar Deviasi di SQL — Memakai `COUNT`, `AVG`, `MIN`, `MAX`, `STDDEV_SAMP`, dan `STDDEV_POP` dengan perilaku nilai NULL yang tepat.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14A: Memakai `COUNT`, `AVG`, `MIN`, `MAX`, `STDDEV_SAMP`, dan `STDDEV_POP` dengan perilaku nilai NULL yang tepat.</p>

  <h4>Poin bahasan</h4>
  <p>Bagaimana SQL mengabaikan NULL dalam `AVG`/`STDDEV`, beda `COUNT(*)` vs `COUNT(kolom)`, dan perbedaan nama fungsi antar dialek (PostgreSQL/BigQuery/Snowflake).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>`COUNT(*)`: total baris; `COUNT(col)`: baris non-NULL; `COUNT(DISTINCT col)`: jumlah nilai unik non-NULL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Satu scan tabel efisien: `SELECT COUNT(*) AS n, COUNT(amount) AS n_valid, AVG(amount) AS mean_val, STDDEV_SAMP(amount) AS sd_val FROM orders;`.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analis menghindari bug pembagi salah karena menyadari `AVG(diskon)` hanya membagi baris yang tidak NULL, bukan seluruh baris transaksi. Latihan: tulis kueri satu scan untuk 6 statistik dasar.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada SQL analitik standar; perbedaan minor dialek disebutkan bila relevan.</p>

  <h4>Keterkaitan</h4>
  <p>Menerjemahkan rumus Bab 3 dan 5 ke skala jutaan baris di gudang data.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan `STDDEV()` tanpa memastikan apakah dialek SQL tersebut menggunakan versi sampel (`n-1`) atau populasi (`N`).</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung Median dan Persentil dengan `PERCENTILE_CONT`</h3></summary>

  <p><strong>Brief:</strong> Menghitung Median dan Persentil dengan `PERCENTILE_CONT` — Mengekstrak Q1, median, Q3, P95, dan P99 secara akurat langsung di gudang data modern.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14B: Mengekstrak Q1, median, Q3, P95, dan P99 secara akurat langsung di gudang data modern.</p>

  <h4>Poin bahasan</h4>
  <p>Sintaks `PERCENTILE_CONT(0.5) WITHIN GROUP (ORDER BY x)`, perbedaan `PERCENTILE_DISC` vs `PERCENTILE_CONT`, dan alternatif hampiran cepat `APPROX_QUANTILES`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hitung IQR SQL: `Q3 - Q1` menggunakan `PERCENTILE_CONT(0.75)` dan `PERCENTILE_CONT(0.25)`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada BigQuery atau Snowflake bervolume miliaran baris, fungsi estimasi `APPROX_QUANTILES` memangkas waktu dan memori secara drastis dengan galat sangat kecil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dashboard SLO latensi menghitung P50, P95, dan P99 tiap jam langsung di warehouse tanpa memindahkan data mentah ke Python. Latihan: tulis kueri ringkasan 5 angka lengkap di SQL.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada perhitungan kuantil SQL deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi SQL dari Bab 6A–6C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan `PERCENTILE_CONT` eksak pada seluruh histori bertahun-tahun tanpa membatasi partisi tanggal terbaru.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Membuat Histogram dan Tabel Frekuensi dengan SQL</h3></summary>

  <p><strong>Brief:</strong> Membuat Histogram dan Tabel Frekuensi dengan SQL — Mengelompokkan kolom numerik ke dalam bin interval seragam menggunakan aritmatika sederhana atau fungsi `WIDTH_BUCKET`.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14C: Mengelompokkan kolom numerik ke dalam bin interval seragam menggunakan aritmatika sederhana atau fungsi `WIDTH_BUCKET`.</p>

  <h4>Poin bahasan</h4>
  <p>Rumus bin `FLOOR(x / lebar_bin) * lebar_bin`, fungsi standar `WIDTH_BUCKET`, penghitungan frekuensi relatif, dan persentase kumulatif dengan window function.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi kumulatif SQL: `SUM(cnt) OVER (ORDER BY bin_start) / SUM(cnt) OVER ()`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk nilai transaksi 0–1.000.000 dengan lebar bin 50.000, `FLOOR(amount / 50000) * 50000` menghasilkan label batas bawah tiap bin secara instan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Membuat histogram distribusi langsung di SQL memungkinkan alat BI ringan menampilkan grafik sebaran jutaan baris dalam 2 detik. Latihan: tulis kueri distribusi frekuensi 10 bin.</p>

  <h4>Batas Cakupan</h4>
  <p>Membahas teknik agregasi binning di dalam SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Implementasi skala besar dari Bab 2D dan Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan filter outlier ekstrem sebelum memakai `WIDTH_BUCKET` sehingga 99% data masuk ke bin pertama.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung Skewness, Z-Score, dan Pagar IQR di SQL</h3></summary>

  <p><strong>Brief:</strong> Menghitung Skewness, Z-Score, dan Pagar IQR di SQL — Memanfaatkan window function dan CTE untuk menandai kandidat outlier serta memeriksa kemiringan distribusi di tabel produksi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14D: Memanfaatkan window function dan CTE untuk menandai kandidat outlier serta memeriksa kemiringan distribusi di tabel produksi.</p>

  <h4>Poin bahasan</h4>
  <p>CTE parameter statistik (`mean_val`, `sd_val`, `q1`, `q3`), join silang 1 baris ke tabel data, perhitungan `z_score` dan flag `is_outlier_iqr`.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pola SQL: `WITH stats AS (SELECT AVG(x) mu, STDDEV_SAMP(x) sd FROM t) SELECT t.*, (t.x - s.mu)/NULLIF(s.sd,0) AS z FROM t CROSS JOIN stats s;`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu bungkus pembagi dengan `NULLIF(sd, 0)` agar kueri tidak gagal karena error division-by-zero saat seluruh nilai pada segmen bernilai konstan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Skrip audit keuangan harian di SQL menandai seluruh faktur dengan `|z_score| &gt; 3,5` ke tabel tinjauan analis. Latihan: ubah contoh Z-score SQL menjadi pagar outlier IQR.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada komputasi deskriptif dan deteksi kandidat anomali di SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6B &amp; 8A ke skala warehouse nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menggunakan `NULLIF(..., 0)` saat menghitung rasio atau Z-score pada kelompok data yang seragam.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Efisiensi Kueri Ringkasan untuk Tabel Sangat Besar</h3></summary>

  <p><strong>Brief:</strong> Efisiensi Kueri Ringkasan untuk Tabel Sangat Besar — Mengurangi biaya dan durasi eksplorasi SQL dengan memfilter partisi, memakai `TABLESAMPLE`, dan menghindari `DISTINCT` berlebih.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 14E: Mengurangi biaya dan durasi eksplorasi SQL dengan memfilter partisi, memakai `TABLESAMPLE`, dan menghindari `DISTINCT` berlebih.</p>

  <h4>Poin bahasan</h4>
  <p>Filter kolom partisi waktu, estimasi `APPROX_COUNT_DISTINCT`, penggabungan banyak metrik dalam 1 pass tabel, serta caching hasil EDA ke tabel sementara.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kueri agregasi berisi 10 metrik jauh lebih murah daripada 10 kueri terpisah yang memindai ulang seluruh tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pada tabel 5 miliar baris, gunakan sampel 1% atau partisi 7 hari terakhir untuk melihat pola distribusi awal sebelum menjalankan agregasi penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konsolidasi 8 kueri profil SQL menjadi satu CTE ringkas memangkas biaya scan bulanan tim analis secara nyata. Latihan: optimalkan 3 kueri EDA yang tidak efisien.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip efisiensi kueri deskriptif SQL.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bab teknis alat (Python &amp; SQL) menuju komunikasi laporan pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan `SELECT *` untuk menarik jutaan baris ke notebook laptop padahal cukup satu baris hasil agregasi SQL.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Menulis Laporan Statistik Deskriptif untuk Bisnis dan Jurnal</h2></summary>

<p><strong>Catatan:</strong> Mengubah angka dan grafik menjadi narasi jernih, terstandar, dan sesuai kebutuhan pembaca eksekutif maupun reviewer akademik.</p>

  <details>
  <summary><h3>A. Pelaporan Deskriptif untuk Jurnal Ilmiah (Gaya APA / Tabel 1)</h3></summary>

  <p><strong>Brief:</strong> Pelaporan Deskriptif untuk Jurnal Ilmiah (Gaya APA / Tabel 1) — Menyusun tabel karakteristik sampel (&#x27;Table 1&#x27;) yang lengkap, rapi, dan mengikuti konvensi penulisan publikasi ilmiah.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15A: Menyusun tabel karakteristik sampel (&#x27;Table 1&#x27;) yang lengkap, rapi, dan mengikuti konvensi penulisan publikasi ilmiah.</p>

  <h4>Poin bahasan</h4>
  <p>Pelaporan Mean (SD) untuk data simetris, Median [IQR] untuk data miring, n (%) untuk kategorikal, konsistensi desimal, dan penjelasan data hilang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Format ringkas standar: `Umur (tahun): 34,2 (8,5)` untuk Mean (SD); `Lama rawat (hari): 4 [2–7]` untuk Median [IQR].</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri catatan kaki tabel yang menjelaskan secara eksplisit arti simbol (misal: nilai disajikan sebagai Mean ± SD atau Median [Q1–Q3]).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Menyajikan &#x27;Table 1&#x27; yang konsisten mempercepat pemahaman reviewer jurnal terhadap karakteristik dasar responden sebelum masuk ke uji statistik. Latihan: rapikan 1 tabel deskriptif mentah ke gaya standar jurnal.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada standar pelaporan deskriptif; format kutipan bibliografi penuh berada di luar lingkup.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan aturan pemilihan statistik (Bab 7D) ke penulisan ilmiah.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis angka dengan jumlah desimal acak (misal 34,21845 untuk umur tahun) atau tidak menjelaskan apakah angka dalam kurung adalah SD atau SE.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Pelaporan Deskriptif untuk Eksekutif dan Pengambilan Keputusan</h3></summary>

  <p><strong>Brief:</strong> Pelaporan Deskriptif untuk Eksekutif dan Pengambilan Keputusan — Menyampaikan kesimpulan utama lebih dulu (answer-first), memilih metrik relevan bisnis, dan menaruh detail teknis di lampiran.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15B: Menyampaikan kesimpulan utama lebih dulu (answer-first), memilih metrik relevan bisnis, dan menaruh detail teknis di lampiran.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur piramida terbalik, penggunaan persentil P50/P90 untuk SLA layanan, kontekstualisasi terhadap target/historis, dan batasan kesimpulan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Formula kalimat ringkas: `[Temuan utama] + [Angka pendukung &amp; n] + [Pembanding/Konteks] + [Implikasi/Langkah berikut]`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Alih-alih menulis &#x27;Mean waktu kirim 3,8 hari dengan skew 2,4&#x27;, tulis &#x27;Sebagian besar paket tiba dalam 2 hari (median), tetapi 10% pengiriman terlama memakan &gt;= 7 hari (P90).&#x27;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengubah laporan teknis 10 halaman menjadi ringkasan 1 halaman bernarasi jernih mempercepat persetujuan perbaikan logistik di rapat direksi. Latihan: tulis ulang 2 kalimat statistik teknis menjadi kalimat bisnis jernih.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada komunikasi bisnis hasil statistik deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Mewujudkan tujuan pelaporan etis Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <p>Membanjiri slide direksi dengan rumus kurtosis dan tabel mentah tanpa menyoroti apa arti angka itu bagi keputusan bisnis.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Desain Grafik yang Jelas: Judul Aktif, Anotasi, dan Aksesibilitas</h3></summary>

  <p><strong>Brief:</strong> Desain Grafik yang Jelas: Judul Aktif, Anotasi, dan Aksesibilitas — Merancang visualisasi yang dapat dipahami dalam 5 detik pertama dengan memanfaatkan judul berupa pesan utama dan kontras ramah buta warna.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15C: Merancang visualisasi yang dapat dipahami dalam 5 detik pertama dengan memanfaatkan judul berupa pesan utama dan kontras ramah buta warna.</p>

  <h4>Poin bahasan</h4>
  <p>Action title vs topic title, pelabelan langsung (direct labeling), penghapusan garis grid berlebihan (decluttering), dan palet colorblind-safe.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip rasio data-ink (Tufte): minimalkan hiasan 3D, bayangan, dan border tebal agar fokus mata jatuh ke pola data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Beri anotasi langsung di atas grafik untuk menandai lonjakan promo atau perubahan kebijakan alih-alih menyembunyikannya di paragraf jauh di bawah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengganti judul &#x27;Histogram Durasi Tunggu&#x27; menjadi &#x27;75% Pelanggan Dilayani Kurang dari 10 Menit&#x27; langsung mengomunikasikan pesan utama. Latihan: perbaiki 3 elemen visual pada satu grafik sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Prinsip komunikasi visual deskriptif lintas perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan seluruh grafik Bab 9–11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai grafik batang 3D miring yang mendistorsi pembacaan tinggi sebenarnya tiap kategori.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menjaga Reprodusibilitas Laporan dan Audit Trail</h3></summary>

  <p><strong>Brief:</strong> Menjaga Reprodusibilitas Laporan dan Audit Trail — Memastikan setiap angka dalam dokumen laporan dapat ditelusuri kembali ke kueri SQL/skrip Python dan snapshot dataset tertentu.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15D: Memastikan setiap angka dalam dokumen laporan dapat ditelusuri kembali ke kueri SQL/skrip Python dan snapshot dataset tertentu.</p>

  <h4>Poin bahasan</h4>
  <p>Mencatat tanggal tarik data, filter inklusi/eksklusi, versi skrip, jumlah baris awal vs akhir (flow diagram penyaringan), serta pemeriksaan silang manual.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Header metadata internal: `Sumber tabel | Rentang tanggal | Filter | n akhir | Tanggal generate | Pembuat`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan sanity check penjumlahan: pastikan jumlah seluruh subkategori selalu sama dengan total n yang tertulis di teks narasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat direksi menanyakan perbedaan angka bulan lalu dan bulan ini, catatan filter eksplisit langsung menjelaskan apakah penyebabnya perubahan data atau definisi kueri. Latihan: susun checklist verifikasi angka sebelum rilis laporan.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada kedisiplinan audit angka deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Selaras dengan budaya dokumentasi data yang baik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin angka secara manual ke slide presentasi lalu lupa memperbarui salah satu grafik saat data sumber direvisi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Checklist Review Sebelum Mempublikasikan Laporan Deskriptif</h3></summary>

  <p><strong>Brief:</strong> Checklist Review Sebelum Mempublikasikan Laporan Deskriptif — Menyediakan daftar periksa akhir untuk menangkap salah satuan, bias agregasi, ketiadaan `n`, dan klaim berlebihan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 15E: Menyediakan daftar periksa akhir untuk menangkap salah satuan, bias agregasi, ketiadaan `n`, dan klaim berlebihan.</p>

  <h4>Poin bahasan</h4>
  <p>Cek skala pengukuran, cek missing/duplikat, cek pilihan Mean+SD vs Median+IQR, cek konsistensi sumbu grafik, dan cek tidak adanya klaim kausalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Lima pertanyaan uji cepat: 1) Berapa `n`? 2) Apakah ada outlier/skew? 3) Apakah ada subkelompok tersembunyi? 4) Apakah sumbu jujur? 5) Apakah klaim sesuai batas deskriptif?</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan checklist ini sebagai tinjauan rekan sejawat 5 menit sebelum laporan bulanan atau naskah riset dikirimkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Review cepat menangkap kesalahan penulisan &#x27;%&#x27; yang seharusnya &#x27;poin persentase&#x27; tepat sebelum rapat dewan. Latihan: audit satu laporan pendek memakai 5 pertanyaan uji cepat.</p>

  <h4>Batas Cakupan</h4>
  <p>Menutup blok pelaporan sebelum masuk ke studi kasus domain Bab 16–17.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh standar mutu Bab 1–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mempublikasikan laporan tepat setelah skrip selesai berjalan tanpa pembacaan kritis ulang.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus EDA — E-Commerce dan Analitik Produk</h2></summary>

<p><strong>Catatan:</strong> Mempraktikkan seluruh alur statistik deskriptif pada dataset transaksi ritel digital mulai dari nilai keranjang hingga retensi awal.</p>

  <details>
  <summary><h3>A. Profil Nilai Transaksi (AOV) yang Miring Kanan</h3></summary>

  <p><strong>Brief:</strong> Profil Nilai Transaksi (AOV) yang Miring Kanan — Menjelaskan mengapa rata-rata nilai belanja sering lebih tinggi daripada belanja khas pelanggan dan cara melaporkannya dengan adil.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16A: Menjelaskan mengapa rata-rata nilai belanja sering lebih tinggi daripada belanja khas pelanggan dan cara melaporkannya dengan adil.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan mean vs median vs P90, identifikasi pembelian grosir/B2B sebagai outlier atas, segmentasi ulang ritel vs grosir, dan visualisasi skala log.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporkan terpisah: `Ritel (n=9.800): Median Rp125rb [IQR Rp75rb–Rp210rb]` vs `Grosir (n=200): Median Rp4,5jt`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pemisahan dua subpopulasi menurunkan skewness dari +6,2 menjadi +0,8 sehingga ukuran pemusatan menjadi jauh lebih representatif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tim pemasaran batal menetapkan batas gratis ongkir terlalu tinggi setelah melihat median belanja sebenarnya jauh di bawah mean. Latihan: evaluasi dataset AOV campuran.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh studi kasus deskriptif e-commerce.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 3D, 6E, dan 7C pada masalah bisnis nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu nilai rata-rata gabungan untuk merancang promo konsumen ritel ketika segelintir transaksi grosir mengerek angka rata-rata.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Distribusi Waktu Pengiriman dan Kepatuhan SLA</h3></summary>

  <p><strong>Brief:</strong> Analisis Distribusi Waktu Pengiriman dan Kepatuhan SLA — Menggunakan ECDF, persentil P50/P90/P99, dan boxplot per wilayah untuk memetakan bottleneck logistik.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16B: Menggunakan ECDF, persentil P50/P90/P99, dan boxplot per wilayah untuk memetakan bottleneck logistik.</p>

  <h4>Poin bahasan</h4>
  <p>Pembandingan antar ekspedisi dan antar pulau, perhitungan % tepat waktu, serta identifikasi ekor lambat ekstrem.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>SLA Fulfillment Rate = count(durasi &lt;= target_hari) / count(total_terkirim) * 100%.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Meski rata-rata pengiriman adalah 2,5 hari, ECDF menunjukkan 15% paket ke luar Jawa memakan &gt; 5 hari dan menyumbang mayoritas keluhan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Visualisasi boxplot horizontal diurutkan berdasarkan P90 menyoroti dua rute prioritas untuk negosiasi ulang mitra logistik. Latihan: susun metrik perbandingan 3 ekspedisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Berfokus pada analisis deskriptif kinerja operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung ECDF (Bab 9D) dan Boxplot (Bab 10D).</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memantau rata-rata hari kirim nasional sehingga keluhan pelanggan di wilayah terpencil tidak pernah terlihat.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>C. Sebaran Frekuensi Belanja dan Konsentrasi Pareto</h3></summary>

  <p><strong>Brief:</strong> Sebaran Frekuensi Belanja dan Konsentrasi Pareto — Mengukur apakah pendapatan bertumpu pada sebagian kecil pelanggan setia menggunakan distribusi frekuensi dan kurva kumulatif.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16C: Mengukur apakah pendapatan bertumpu pada sebagian kecil pelanggan setia menggunakan distribusi frekuensi dan kurva kumulatif.</p>

  <h4>Poin bahasan</h4>
  <p>Persentase pelanggan yang hanya membeli 1 kali, tabel frekuensi jumlah order, dan rasio kontribusi top 20% pelanggan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio konsentrasi: `(Total revenue dari top 20% pelanggan) / (Total revenue keseluruhan) * 100%`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jika 20% pelanggan teratas menyumbang 68% pendapatan, strategi retensi bernilai jauh lebih besar dibanding akuisisi massal semata.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Histogram jumlah order per pelanggan mengungkap pola ekor sangat panjang dengan modus = 1 transaksi. Latihan: interpretasikan implikasi strategi dari kurva Pareto contoh.</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis deskriptif perilaku pembelian.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan diagram Pareto Bab 9E pada data transaksi.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang program loyalitas berbasis &#x27;rata-rata belanja 5 kali/bulan&#x27; padahal mayoritas pelanggan hanya bertransaksi 1 kali.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>D. Perilaku Rating Produk dan Distribusi Bimodal (J-Curve)</h3></summary>

  <p><strong>Brief:</strong> Perilaku Rating Produk dan Distribusi Bimodal (J-Curve) — Memahami mengapa rata-rata bintang 4,2 pada dua produk dapat menyembunyikan risiko kualitas yang sangat berbeda.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16D: Memahami mengapa rata-rata bintang 4,2 pada dua produk dapat menyembunyikan risiko kualitas yang sangat berbeda.</p>

  <h4>Poin bahasan</h4>
  <p>Distribusi skala Likert 1–5, efek polarisasi (banyak bintang 5 dan 1, sedikit 3), perbandingan SD, dan proporsi ulasan negatif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporkan tidak hanya `mean`, tetapi juga `n` ulasan, `% bintang 1–2`, dan grafik batang frekuensi 1–5.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Produk A (mean 4,1, SD 0,6) konsisten memuaskan; Produk B (mean 4,1, SD 1,5) terpolarisasi antara sangat puas dan sangat kecewa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Analisis batang frekuensi mengungkap 22% ulasan bintang 1 pada produk B berasal dari kerusakan pengiriman kemasan. Latihan: bandingkan 3 distribusi rating dengan mean identik.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada pembacaan deskriptif ulasan pengguna.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari jebakan ringkasan tunggal Bab 5C dan 10B.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan produk dengan hanya 3 ulasan bintang 5 (mean=5,0) terhadap produk dengan 2.000 ulasan (mean=4,8).</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Merangkum Temuan EDA E-Commerce dalam Satu Ringkasan Eksekutif</h3></summary>

  <p><strong>Brief:</strong> Merangkum Temuan EDA E-Commerce dalam Satu Ringkasan Eksekutif — Menyatukan temuan AOV, logistik, Pareto, dan rating ke dalam narasi setengah halaman yang langsung memandu aksi tim produk.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 16E: Menyatukan temuan AOV, logistik, Pareto, dan rating ke dalam narasi setengah halaman yang langsung memandu aksi tim produk.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan 4 metrik paling berdampak, pasangan grafik bersih, daftar batasan data, dan usulan 2 hipotesis lanjutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur ringkas: 1) Snapshot data (`n`, rentang tanggal), 2) 3 temuan deskriptif utama, 3) 2 prioritas aksi, 4) Pertanyaan untuk uji lanjut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Seluruh angka disandingkan dengan base count dan tidak memuat klaim kausalitas di luar bukti deskriptif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ringkasan satu halaman membuat tim produk, pemasaran, dan logistik sepakat pada prioritas kuartal berikutnya dalam 15 menit. Latihan: susun ringkasan eksekutif dari studi kasus A–D.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup studi kasus e-commerce.</p>

  <h4>Keterkaitan</h4>
  <p>Penerapan langsung gaya laporan bisnis Bab 15B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan rekomendasi perubahan harga permanen berdasarkan korelasi deskriptif tanpa eksperimen terkontrol.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus EDA — Riset Kesehatan, Pendidikan, dan Jurnal</h2></summary>

<p><strong>Catatan:</strong> Menerapkan disiplin statistik deskriptif pada data penelitian non-bisnis untuk memastikan transparansi ukuran sampel, sebaran, dan penyajian ilmiah.</p>

  <details>
  <summary><h3>A. Karakteristik Pasien (Table 1) dan Data Klinis Miring</h3></summary>

  <p><strong>Brief:</strong> Karakteristik Pasien (Table 1) dan Data Klinis Miring — Menyajikan ringkasan demografi dan parameter laboratorium dengan memisahkan ukuran parametrik dan non-parametrik secara konsisten.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17A: Menyajikan ringkasan demografi dan parameter laboratorium dengan memisahkan ukuran parametrik dan non-parametrik secara konsisten.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan Mean (SD) untuk tinggi badan/tekanan darah simetris vs Median [IQR] untuk lama rawat inap dan biaya perawatan yang miring.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Cantumkan `n` aktual per variabel apabila terdapat data tidak lengkap (missing values).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tabel menampilkan dua kelompok (Intervensi vs Kontrol) berdampingan lengkap dengan proporsi jenis kelamin dan kategori usia.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Penggunaan Median [IQR] pada lama rawat inap mencegah satu kasus komplikasi 90 hari menggeser gambaran umum durasi perawatan. Latihan: tentukan format ringkasan untuk 6 variabel klinis.</p>

  <h4>Batas Cakupan</h4>
  <p>Contoh edukatif penyajian statistik deskriptif riset; bukan panduan diagnosis atau terapi medis.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan format jurnal ilmiah Bab 15A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan semua variabel secara seragam sebagai Mean ± SD meskipun distribusinya sangat miring dengan SD lebih besar dari mean.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Analisis Nilai Ujian dan Standarisasi Antar Mata Pelajaran</h3></summary>

  <p><strong>Brief:</strong> Analisis Nilai Ujian dan Standarisasi Antar Mata Pelajaran — Membandingkan performa belajar lintas mata pelajaran dan mendeteksi ketimpangan kelas menggunakan Z-score, SD, dan boxplot.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17B: Membandingkan performa belajar lintas mata pelajaran dan mendeteksi ketimpangan kelas menggunakan Z-score, SD, dan boxplot.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan distribusi nilai sebelum dan sesudah perbaikan kurikulum, identifikasi nilai plafon/lantai (ceiling/floor effect), dan peringkat persentil.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skor baku siswa: `Z = (nilai - mean_kelas) / sd_kelas` untuk membandingkan posisi relatif di dua ujian berbeda kesulitan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ujian yang memiliki median 95 dan IQR 4 menunjukkan efek langit-langit sehingga gagal membedakan siswa berkemampuan sangat tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Boxplot berdampingan per kelas langsung menyoroti kelas mana yang memiliki kesenjangan kemampuan paling lebar (IQR besar) meski rata-ratanya sama. Latihan: tafsirkan 3 kelas dengan mean 75 namun SD berbeda.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada evaluasi deskriptif pendidikan.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai Z-score Bab 8A dan Boxplot Bab 10A.</p>

  <h4>Kesalahan umum</h4>
  <p>Meranking guru hanya dari rata-rata skor akhir tanpa memperhatikan nilai dasar (baseline) dan komposisi kelas.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>.</p>

  </details>

  <details>
  <summary><h3>C. Mengenali Efek Outlier Pengukuran pada Eksperimen Fisik/Sains</h3></summary>

  <p><strong>Brief:</strong> Mengenali Efek Outlier Pengukuran pada Eksperimen Fisik/Sains — Membedakan kesalahan alat ukur dari variasi alamiah dengan memeriksa deret waktu, SD, dan pagar IQR.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17C: Membedakan kesalahan alat ukur dari variasi alamiah dengan memeriksa deret waktu, SD, dan pagar IQR.</p>

  <h4>Poin bahasan</h4>
  <p>Plot run sequence (nilai vs urutan pengukuran), deteksi pergeseran lokasi/drift alat, dan dokumentasi setiap titik yang ditandai.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Periksa asumsi EDA NIST: 1) keacakan, 2) lokasi tetap, 3) variasi tetap, 4) bentuk distribusi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bila nilai pengamatan perlahan naik seiring urutan ke-1 hingga ke-100, rata-rata keseluruhan tidak menggambarkan sistem yang stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Run sequence plot pada uji laboratorium mengungkap pergeseran suhu ruang di tengah sesi pengambilan sampel. Latihan: tentukan apakah 1 titik ekstrem berasal dari alat atau proses nyata.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengantar eksplorasi pengukuran ilmiah sesuai kerangka EDA NIST.</p>

  <h4>Keterkaitan</h4>
  <p>Mengaitkan eksplorasi awal dengan verifikasi asumsi sebelum inferensi.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata dan SD dari pengukuran berurutan tanpa memeriksa adanya tren waktu atau drift alat.</p>

  <p><strong>Sumber:</strong> <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>; <a href="https://www.nist.gov/publications/nistsematech-e-handbook-statistical-methods-chapter-1-exploratory-data-analysis">NIST/SEMATECH e-Handbook Ch. 1</a>.</p>

  </details>

  <details>
  <summary><h3>D. Menyajikan Hasil Survei Skala Likert Secara Jujur</h3></summary>

  <p><strong>Brief:</strong> Menyajikan Hasil Survei Skala Likert Secara Jujur — Menghindari reduksi berlebihan skala persetujuan 1–5 menjadi satu angka rata-rata dengan menampilkan distribusi proporsi lengkap.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17D: Menghindari reduksi berlebihan skala persetujuan 1–5 menjadi satu angka rata-rata dengan menampilkan distribusi proporsi lengkap.</p>

  <h4>Poin bahasan</h4>
  <p>Stacked bar chart divergen (Sangat Tidak Setuju hingga Sangat Setuju), median, modus, serta rasio persetujuan (top-2-box).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Top-2-box score = (% Setuju + % Sangat Setuju).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dua pernyataan survei sama-sama mendapat rata-rata 3,0, tetapi satu bernilai 100% Netral sedangkan lainnya terbelah 50% Sangat Setuju dan 50% Sangat Tidak Setuju.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Visualisasi divergen horizontal membuat pembaca langsung melihat arah sentimen seluruh 10 butir pertanyaan survei dalam satu pandangan. Latihan: rancang ringkasan yang jujur untuk 3 butir Likert.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada penyajian deskriptif kuesioner dan survei.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan peringatan skala ordinal Bab 1C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memperlakukan jarak antara &#x27;Sangat Tidak Setuju&#x27; dan &#x27;Tidak Setuju&#x27; seolah pasti sama persis tanpa melihat sebaran kategorinya.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>.</p>

  </details>

  <details>
  <summary><h3>E. Menulis Paragraf Deskriptif yang Siap Diterbitkan</h3></summary>

  <p><strong>Brief:</strong> Menulis Paragraf Deskriptif yang Siap Diterbitkan — Menyusun narasi padat, akurat, dan bebas klaim berlebih yang menjembatani pembaca menuju bab analisis lanjutan.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 17E: Menyusun narasi padat, akurat, dan bebas klaim berlebih yang menjembatani pembaca menuju bab analisis lanjutan.</p>

  <h4>Poin bahasan</h4>
  <p>Penyebutan `n`, ukuran pusat dan sebaran yang selaras, rujukan jelas ke tabel/gambar, dan pemisahan tegas dari interpretasi inferensial.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Hindari kata &#x27;signifikan&#x27; dalam arti statistik pada bab deskriptif karena belum ada uji hipotesis formal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis &#x27;Perbedaan median antar kedua kelompok adalah 4,5 hari (12,0 vs 7,5)&#x27; alih-alih &#x27;Kelompok A secara signifikan lebih lambat&#x27;.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ketelitian istilah menjaga naskah dari koreksi tajam reviewer jurnal pada tahap penelaahan awal. Latihan: perbaiki 3 kalimat deskriptif yang keliru memakai kata &#x27;signifikan&#x27;.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup studi kasus ilmiah sebelum proyek akhir Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Peralihan rapi ke cakupan Buku 19 (Statistik Inferensial).</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan istilah &#x27;signifikan&#x27; atau &#x27;terbukti berpengaruh&#x27; padahal analisis hanya berisi angka deskriptif.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Proyek Akhir Terpadu — Laporan EDA Lengkap dari Data Mentah ke Presentasi</h2></summary>

<p><strong>Catatan:</strong> Merangkai seluruh keterampilan statistik deskriptif dalam satu alur kerja utuh dari pemeriksaan awal, perhitungan Python/SQL, visualisasi, hingga laporan akhir siap baca.</p>

  <details>
  <summary><h3>A. Tahap 1: Audit Data Mentah dan Perumusan Pertanyaan Deskriptif</h3></summary>

  <p><strong>Brief:</strong> Tahap 1: Audit Data Mentah dan Perumusan Pertanyaan Deskriptif — Menentukan ruang lingkup dataset, memeriksa tipe variabel, missing values, duplikat, dan menetapkan 5 pertanyaan eksploratif tajam.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18A: Menentukan ruang lingkup dataset, memeriksa tipe variabel, missing values, duplikat, dan menetapkan 5 pertanyaan eksploratif tajam.</p>

  <h4>Poin bahasan</h4>
  <p>Inventaris kolom (skala Stevens), perhitungan persentase missing/sentinel, verifikasi kunci unik, dan pembersihan satuan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Tahap 1: tabel kamus data + catatan jumlah baris awal, duplikat, dan missing per kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap pertanyaan analisis bersifat deskriptif (apa, berapa besar, bagaimana sebarannya) tanpa menjanjikan pembuktian sebab-akibat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Memeriksa kamus data lebih awal langsung menangkap satu kolom umur bernilai 0 sebagai kode tidak diketahui. Latihan: susun 5 pertanyaan deskriptif untuk dataset publik pilihan Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap awal proyek akhir terpadu Buku 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 1 dan Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membuat grafik sebelum memastikan tidak ada duplikasi baris atau pencampuran satuan.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>B. Tahap 2: Komputasi Statistik Univariat Lengkap</h3></summary>

  <p><strong>Brief:</strong> Tahap 2: Komputasi Statistik Univariat Lengkap — Menjalankan skrip Python atau kueri SQL untuk menghitung pusat, sebaran, kuantil, skewness, kurtosis, dan kandidat outlier setiap kolom.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18B: Menjalankan skrip Python atau kueri SQL untuk menghitung pusat, sebaran, kuantil, skewness, kurtosis, dan kandidat outlier setiap kolom.</p>

  <h4>Poin bahasan</h4>
  <p>Pemilihan Mean+SD vs Median+IQR berbasis distribusi, perhitungan CV dan MAD bila perlu, serta tabel frekuensi untuk semua kolom kategorikal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran Tahap 2: satu tabel ringkasan univariat terpadu yang rapi dengan pembulatan konsisten 2 desimal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai secara eksplisit setiap kolom yang memiliki `|skew| &gt; 1` atau kandidat outlier IQR &gt; 5% agar menjadi fokus visualisasi tahap berikut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengelompokan otomatis kolom miring mempermudah pemilihan grafik skala log pada tahap berikutnya. Latihan: lengkapi tabel univariat untuk minimal 4 kolom numerik dan 3 kategorikal.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap komputasi numerik proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 3–8 serta Bab 13–14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin keluaran mentah konsol `describe()` apa adanya tanpa memilih ukuran yang paling sesuai dengan bentuk data.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>; <a href="https://docs.scipy.org/doc/scipy-1.18.0/reference/stats.html">SciPy Statistical Functions Manual</a>.</p>

  </details>

  <details>
  <summary><h3>C. Tahap 3: Visualisasi Distribusi dan Hubungan Bivariat</h3></summary>

  <p><strong>Brief:</strong> Tahap 3: Visualisasi Distribusi dan Hubungan Bivariat — Membangun paket minimal 4 grafik kunci (histogram/ECDF, boxplot multi-kelompok, scatter/heatmap, bar/Pareto) yang jujur dan rapi.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18C: Membangun paket minimal 4 grafik kunci (histogram/ECDF, boxplot multi-kelompok, scatter/heatmap, bar/Pareto) yang jujur dan rapi.</p>

  <h4>Poin bahasan</h4>
  <p>Pengujian sensitivitas bin histogram, pengurutan boxplot berdasarkan median, transparansi overplotting scatter plot, dan palet ramah buta warna.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap grafik wajib memuat: judul informatif, label sumbu + satuan, keterangan `n`, dan anotasi titik menarik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap temuan numerik penting pada Tahap 2 terverifikasi secara visual guna menghindari jebakan Anscombe&#x27;s Quartet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sandingkan boxplot dan tabel korelasi Spearman agar pembaca melihat pola non-linear maupun perbedaan subkelompok sekaligus. Latihan: susun minimal 4 grafik dengan judul pesan utama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap visualisasi proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 9, 10, 11, dan 15C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat terlalu banyak grafik repetitif tanpa satu pun narasi yang menjelaskan apa yang harus diperhatikan pembaca.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/gallery/statistics/boxplot.html">Matplotlib Box Plot Documentation</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>D. Tahap 4: Pemeriksaan Bias dan Jebakan Interpretasi</h3></summary>

  <p><strong>Brief:</strong> Tahap 4: Pemeriksaan Bias dan Jebakan Interpretasi — Menguji ketangguhan kesimpulan awal terhadap Simpson&#x27;s Paradox, survivorship bias, efek outlier, dan selisih persen relatif vs absolut.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18D: Menguji ketangguhan kesimpulan awal terhadap Simpson&#x27;s Paradox, survivorship bias, efek outlier, dan selisih persen relatif vs absolut.</p>

  <h4>Poin bahasan</h4>
  <p>Stratifikasi ulang minimal 1 metrik utama berdasarkan segmen penting, bandingkan hasil dengan/tanpa outlier ekstrem, dan verifikasi base count.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Catat secara jujur apakah kesimpulan bertahan atau berubah setelah data dipecah per subkelompok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji sensitivitas mean dan r Pearson saat 1–2 outlier ekstrem dikecualikan (tetap laporkan kedua angka secara transparan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengecekan stratifikasi mengungkap perbedaan besar antar wilayah yang sempat tertutupi oleh angka gabungan nasional. Latihan: lakukan uji bias terhadap 2 kesimpulan utama proyek Anda.</p>

  <h4>Batas Cakupan</h4>
  <p>Tahap penjaminan mutu interpretasi proyek akhir.</p>

  <h4>Keterkaitan</h4>
  <p>Mengoperasionalkan seluruh kewaspadaan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap angka pertama yang keluar dari perangkat lunak sebagai kebenaran akhir tanpa pemeriksaan subkelompok.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

  <details>
  <summary><h3>E. Tahap 5: Penyusunan Laporan Akhir dan Transisi ke Buku 19</h3></summary>

  <p><strong>Brief:</strong> Tahap 5: Penyusunan Laporan Akhir dan Transisi ke Buku 19 — Mengemas seluruh temuan ke dalam laporan ringkas siap baca sekaligus merumuskan pertanyaan hipotesis yang layak diuji dengan statistik inferensial.</p>

  <h4>Tujuan</h4>
  <p>Hasil belajar 18E: Mengemas seluruh temuan ke dalam laporan ringkas siap baca sekaligus merumuskan pertanyaan hipotesis yang layak diuji dengan statistik inferensial.</p>

  <h4>Poin bahasan</h4>
  <p>Ringkasan eksekutif 1 halaman (bisnis) atau &#x27;Table 1&#x27; &amp; paragraf hasil (akademik), lampiran reprodusibilitas, serta daftar 2–3 pertanyaan uji formal untuk Buku 19.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Checklist kelulusan proyek: 1) Audit data lengkap, 2) Ringkasan numerik tepat, 3) Visualisasi jujur, 4) Uji bias dilakukan, 5) Bebas klaim kausalitas/signifikansi semu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Contoh pertanyaan transisi ke Buku 19: &#x27;Apakah selisih median waktu kirim 1,8 hari antara Kurir A dan B pada sampel n=300 bersifat signifikan secara statistik?&#x27;</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proyek akhir lengkap menjadi portofolio nyata EDA sekaligus jembatan mulus menuju pembelajaran uji-t, ANOVA, dan interval kepercayaan. Latihan: finalisasi dokumen laporan menggunakan checklist Bab 15E.</p>

  <h4>Batas Cakupan</h4>
  <p>Penutup buku *Statistik Deskriptif: Mean, Median, dan SD*. Statistik inferensial dibahas penuh di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh materi Bab 1–17 dan mengantar ke Buku 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencantumkan klaim kesimpulan inferensial (seperti p-value buatan atau kata &#x27;signifikan&#x27;) di bagian penutup laporan deskriptif.</p>

  <p><strong>Sumber:</strong> <a href="https://www.openintro.org/book/os/">OpenIntro Statistics (Official Textbook)</a>; <a href="https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.describe.html">pandas DataFrame.describe Reference</a>; <a href="https://www.itl.nist.gov/div898/handbook/eda/eda.htm">NIST Engineering Statistics Handbook — EDA</a>.</p>

  </details>

</details>

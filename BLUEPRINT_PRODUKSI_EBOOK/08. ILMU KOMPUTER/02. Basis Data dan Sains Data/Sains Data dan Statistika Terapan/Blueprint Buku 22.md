<h1>Eksplorasi Data: Pandas dan NumPy</h1>

<p><strong>Identitas Blueprint:</strong> Bidang <code>08. ILMU KOMPUTER</code> &rsaquo; Cabang <code>02. Basis Data dan Sains Data</code> &rsaquo; Rumpun <code>Sains Data dan Statistika Terapan</code> &rsaquo; <code>Blueprint Buku 22.md</code>.</p>
<p><strong>Batas Cakupan:</strong> EDA (pandas: DataFrame, groupby, merge; NumPy: array, broadcasting; Matplotlib/seaborn); aplikasi (data cleaning, analisis, visualisasi); aplikasi di industri (data analyst). TIDAK membahas statistik inferensial (dibahas di Buku 19)</p>
<p><strong>Target Pembaca &amp; Prasyarat:</strong> Analis data pemula hingga menengah, mahasiswa sains data, business analyst, dan praktisi Python yang telah memahami sintaks dasar pemrograman Python serta statistika deskriptif elementer. Contoh API mengacu pada pandas 2.2+, NumPy 1.26+/2.x, Matplotlib 3.8+, dan seaborn 0.13+.</p>

<h2>Daftar Bab Buku 22</h2>

<details>
<summary><h2>Bab 1: Peta Kerja Eksplorasi Data di Python</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka memposisikan Exploratory Data Analysis (EDA) sebagai fondasi sebelum pemodelan, memetakan peran NumPy, pandas, Matplotlib, dan seaborn dalam alur kerja analis data.</p>

  <details>
  <summary><h3>A. Mengapa eksplorasi data mendahului pemodelan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1A pada Bab 1 (Peta Kerja Eksplorasi Data di Python) adalah Mengapa eksplorasi data mendahului pemodelan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1A, pembaca mampu membedakan tujuan EDA untuk menemukan pola, anomali, dan cacat skema dari tahap uji hipotesis atau pelatihan model.</p>

  <h4>Poin bahasan</h4>
  <p>Siklus EDA Tukey, inspeksi struktur awal, deteksi nilai ekstrem, perumusan pertanyaan bisnis, dan validasi asumsi data mentah.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>EDA merujuk pada ringkasan numerik dan grafis sebelum inferensi; skema tabel menyatakan nama kolom, tipe data, dan kardinalitas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah awal standar: (1) muat tabel, (2) periksa dimensi baris-kolom, (3) audit tipe dan nilai kosong, (4) hitung ringkasan per kolom, (5) plot distribusi kunci.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dataset 12.400 transaksi ritel, audit awal menemukan 380 baris bernilai harga negatif akibat retur. Menghapusnya sebelum rata-rata menggeser mean omzet dari Rp148.500 menjadi Rp156.200. Latihan: Tulis 4 pertanyaan eksplorasi awal untuk tabel log pelanggan berisi kolom id_user, tanggal_daftar, dan nilai_belanja.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengujian hipotesis formal seperti uji-t atau ANOVA (dibahas di Buku 19).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka orientasi bagi seluruh operasi array, DataFrame, pembersihan, dan visualisasi pada Bab 2–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung melatih model prediksi tanpa memeriksa duplikasi, satuan mata uang, atau transaksi retur.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>B. Ekosistem pustaka: NumPy, pandas, Matplotlib, dan seaborn</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1B pada Bab 1 (Peta Kerja Eksplorasi Data di Python) adalah Ekosistem pustaka: NumPy, pandas, Matplotlib, dan seaborn.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1B, pembaca mampu memetakan tanggung jawab teknis masing-masing pustaka dan bagaimana objek datanya saling terhubung.</p>

  <h4>Poin bahasan</h4>
  <p>ndarray homogen di NumPy, Series dan DataFrame berlabel di pandas, Figure-Axes di Matplotlib, serta antarmuka statistik tingkat tinggi di seaborn.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>NumPy menyimpan blok memori kontinu bertipe tunggal (dtype); pandas membungkus ndarray dengan Index baris dan label kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pola konversi antar lapisan: baca CSV ke DataFrame pandas, ekstrak matriks numerik dengan df.to_numpy() untuk aljabar cepat, lalu kirim Series atau DataFrame rapi ke seaborn/Matplotlib.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah matriks fitur berukuran 5.000 baris x 8 kolom bertipe float64 memakan memori sekitar 5.000 x 8 x 8 = 320.000 byte (312,5 KiB berbasis 1.024 byte) di NumPy. Latihan: Hitung estimasi memori blok NumPy float32 untuk 100.000 baris dan 12 kolom fitur.</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada empat pustaka inti EDA; tidak membandingkan Spark, Polars, atau Dask secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani struktur kode Bab 2–4 (NumPy) ke Bab 5–13 (pandas) dan Bab 14–16 (visualisasi).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai perulangan Python murni untuk agregasi numerik besar padahal tersedia operasi vektorisasi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Lingkungan kerja notebook, skrip, dan keterulangan hasil</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1C pada Bab 1 (Peta Kerja Eksplorasi Data di Python) adalah Lingkungan kerja notebook, skrip, dan keterulangan hasil.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1C, pembaca mampu menata lingkungan virtual, penguncian versi pustaka, dan pemisahan sel eksplorasi dari skrip produksi.</p>

  <h4>Poin bahasan</h4>
  <p>Manajemen environment conda/venv, struktur folder proyek (data/raw, data/clean, notebooks), seed acak, dan pencatatan versi paket.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Seed tetap rng = np.random.default_rng(42) menjamin sampel acak atau jitter plot menghasilkan urutan identik di mesin lain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Struktur minimal proyek EDA: jalankan pip freeze atau conda env export, simpan data mentah sebagai read-only, tulis transformasi ke folder terpisah, dan reset kernel sebelum ekspor laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji pengambilan 20% sampel dari 1.000 baris menggunakan default_rng(42) menghasilkan tepat 200 baris yang sama pada tiga komputer berbeda. Latihan: Rancang daftar periksa 5 poin agar notebook EDA rekan tim dapat dijalankan ulang tanpa galat jalur berkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrasi pipeline terjadwal seperti Airflow atau CI/CD produksi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung reproduksibilitas studi kasus industri pada Bab 17 dan penyiapan artefak Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengedit berkas CSV mentah secara manual di aplikasi spreadsheet sehingga perubahan tidak terlacak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Anatomi pertanyaan analitik yang tajam</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1D pada Bab 1 (Peta Kerja Eksplorasi Data di Python) adalah Anatomi pertanyaan analitik yang tajam.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1D, pembaca mampu mengubah keluhan bisnis yang kabur menjadi pertanyaan terukur yang dapat dijawab dengan tabel dan grafik.</p>

  <h4>Poin bahasan</h4>
  <p>Operasionalisasi metrik, pembagian segmen, penentuan jendela waktu, pembanding baseline, dan pembedaan fakta dari hipotesis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metrik rasio R = pembilang / penyebut menuntut definisi cakupan yang identik pada kedua komponen (mis. pengguna aktif harian vs bulanan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Templat rumusan pertanyaan: [Metrik terukur] + [Segmen/dimensi] + [Rentang waktu] + [Pembanding]. Verifikasi ketersediaan kolom untuk setiap komponen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pertanyaan 'kenapa penjualan turun?' dipersempit menjadi 'apakah nilai transaksi rata-rata produk elektronik di Jawa Barat turun lebih dari 10% pada kuartal IV dibanding kuartal III?'. Latihan: Ubah pertanyaan kabur 'pelanggan mana yang loyal?' menjadi 2 pertanyaan analitik terukur.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerangka kausal eksperimen A/B (dibahas di Buku 21).</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pemilihan agregasi groupby (Bab 11) dan jenis grafik (Bab 14–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk puluhan grafik otomatis tanpa mengaitkannya dengan satu keputusan bisnis yang jelas.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>E. Prinsip data rapi (tidy data) untuk analisis cepat</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 1E pada Bab 1 (Peta Kerja Eksplorasi Data di Python) adalah Prinsip data rapi (tidy data) untuk analisis cepat.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 1E, pembaca mampu menilai apakah bentuk tabel memenuhi aturan satu variabel per kolom, satu observasi per baris, dan satu nilai per sel.</p>

  <h4>Poin bahasan</h4>
  <p>Format panjang (long) vs lebar (wide), header yang memuat nilai kategori, kolom gabungan yang perlu dipecah, dan kesiapan tabel untuk seaborn.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tabel rapi memiliki dimensi N observasi x P variabel sehingga setiap pemetaan x, y, hue pada grafik langsung menunjuk satu nama kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit bentuk tabel: periksa apakah nama kolom berisi angka tahun atau nama bulan; jika ya, jadwalkan transformasi melt() agar menjadi kolom waktu tunggal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel penjualan 3 cabang dengan kolom Jan, Feb, Mar (3 baris x 4 kolom) diubah menjadi format rapi berisi 9 baris x 3 kolom (cabang, bulan, penjualan). Latihan: Sebutkan ukuran baris dan kolom hasil melt() jika ada 25 cabang selama 12 bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Transformasi reshape rinci dipraktikkan penuh pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat teknis utama sebelum visualisasi multi-panel di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjaga tabel laporan lebar berisi subtotal di tengah baris sehingga merusak perhitungan rata-rata otomatis.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Fondasi Array NumPy dan Tipe Data Numerik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah struktur ndarray, tipe data numerik, pemakaian memori, dan cara membuat array terstruktur untuk komputasi cepat.</p>

  <details>
  <summary><h3>A. Struktur ndarray: dimensi, shape, size, dan strides</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2A pada Bab 2 (Fondasi Array NumPy dan Tipe Data Numerik) adalah Struktur ndarray: dimensi, shape, size, dan strides.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2A, pembaca mampu membaca metadata fisik sebuah array multidimensi untuk memahami bagaimana indeks dipetakan ke blok memori.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan ndim, shape, size, itemsize, nbytes, serta konsep strides dalam tata letak baris-utama (C-order) dan kolom-utama (F-order).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>nbytes = size x itemsize; untuk array C-order 2D berbentuk (M, N) dengan itemsize B, strides = (N*B, B) byte.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat array, cetak tuple shape dan strides, lalu bandingkan dengan hasil transpose (.T) untuk melihat bahwa transpose mengubah metadata strides tanpa menyalin blok memori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Array float64 berbentuk (4, 5) memiliki size = 20, itemsize = 8, nbytes = 160 byte, dan strides = (40, 8) pada urutan C. Latihan: Tentukan strides array int32 berbentuk (3, 6) pada C-order dan F-order.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstensi Cython atau manipulasi pointer C secara langsung.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman view vs copy pada Bab 3 dan broadcasting pada Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan transpose selalu menyalin data dan tidak sadar perubahan pada view ikut mengubah array asal.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Pembuatan array terstruktur dan pemilihan dtype</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2B pada Bab 2 (Fondasi Array NumPy dan Tipe Data Numerik) adalah Pembuatan array terstruktur dan pemilihan dtype.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2B, pembaca mampu memilih fungsi konstruksi yang tepat serta tipe numerik yang efisien tanpa kehilangan presisi.</p>

  <h4>Poin bahasan</h4>
  <p>np.array, np.zeros, np.ones, np.arange, np.linspace, np.full, keluarga int8–int64, uint, float32 vs float64, dan bool.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rentang int8 adalah [-128, 127], sedangkan uint8 mencakup [0, 255]; float32 memberi sekitar 7 digit desimal presisi, float64 sekitar 15–16 digit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan np.linspace(start, stop, num) saat jumlah titik harus pasti, dan np.arange(start, stop, step) untuk langkah bilangan bulat. Tetapkan dtype eksplisit saat memori terbatas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyimpan 1.000.000 nilai skor integer 0–100 sebagai uint8 hanya butuh 1 MB, dibandingkan 8 MB pada int64 (hemat 87,5%). Latihan: Hitung penghematan memori bila kolom umur pelanggan berisi 500.000 entri diturunkan dari int64 ke uint8.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tipe desimal finansial presisi arbitrer (module decimal Python).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung bagi efisiensi tipe kolom DataFrame pada Bab 6 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai np.arange dengan langkah pecahan (mis. 0.1) lalu terkejut karena titik akhir ikut masuk atau meleset akibat pembulatan biner.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>C. Overflow bilangan bulat, presisi titik mengambang, dan nilai khusus</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2C pada Bab 2 (Fondasi Array NumPy dan Tipe Data Numerik) adalah Overflow bilangan bulat, presisi titik mengambang, dan nilai khusus.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2C, pembaca mampu mendeteksi kesalahan diam-diam akibat overflow integer, galat pembulatan float, serta kemunculan NaN dan inf.</p>

  <h4>Poin bahasan</h4>
  <p>Wrap-around overflow integer, representasi IEEE-754, np.isclose, np.allclose, np.nan, np.inf, dan perbedaan NaN != NaN.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk membandingkan dua bilangan titik mengambang a dan b, gunakan |a - b| &lt;= atol + rtol * |b| melalui np.isclose.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kesehatan numerik matriks sebelum agregasi menggunakan np.isfinite(arr).all(), np.isnan(arr).sum(), dan hindari perbandingan kesetaraan langsung == pada float.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada uint8, operasi array np.array([250], dtype=np.uint8) + np.array([10], dtype=np.uint8) menghasilkan array([4], dtype=uint8) akibat wrap-around modulo 256 (pada NumPy 2.x, operasi skalar langsung juga dapat memicu RuntimeWarning overflow). Di sisi lain, 0.1 + 0.2 menghasilkan 0.30000000000000004 pada float64. Latihan: Tulis aturan pengecekan toleransi untuk memverifikasi total bobot portofolio sama dengan 1,0.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan detail bit-level mantissa dan eksponen IEEE-754.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah bug diam-diam saat melakukan penjumlahan besar atau deteksi data hilang di Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai operator == np.nan yang selalu mengembalikan False sehingga nilai hilang gagal terhitung.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Konversi tipe (casting) dan dampak penyalinan memori</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2D pada Bab 2 (Fondasi Array NumPy dan Tipe Data Numerik) adalah Konversi tipe (casting) dan dampak penyalinan memori.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2D, pembaca mampu melakukan konversi tipe data secara aman sambil memahami kapan astype() membuat salinan baru.</p>

  <h4>Poin bahasan</h4>
  <p>astype(), promosi tipe otomatis (upcasting), truncating saat float ke int, dan aturan unsafe vs safe casting.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada operasi aritmatika antara int64 dan float64, NumPy menaikkan tipe ke float64 agar tidak kehilangan pecahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji terlebih dahulu apakah casting aman dengan np.can_cast(from_dtype, to_dtype, casting='safe'); saat memaksa konversi float ke int, lakukan pembulatan eksplisit np.round() lebih dulu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengonversi array [1.9, 2.7, -1.8] memakai astype(int) memotong bagian desimal menjadi [1, 2, -1], bukan membulatkan ke [2, 3, -2]. Latihan: Prediksi tipe akhir dari ekspresi np.array([1, 2], dtype=np.int16) + np.array([0.5, 1.5], dtype=np.float32).</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan kategorikal dan tipe nullable pandas dibahas terpisah pada Bab 6 dan Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kemampuan optimasi skema sebelum operasi vektorisasi di Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah kolom float yang memuat NaN langsung ke int sehingga memunculkan galat nilai tak valid.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Pembangkit bilangan acak modern (Generator API)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 2E pada Bab 2 (Fondasi Array NumPy dan Tipe Data Numerik) adalah Pembangkit bilangan acak modern (Generator API).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 2E, pembaca mampu membangkitkan data sintetis, sampel acak, dan simulasi sederhana menggunakan np.random.default_rng().</p>

  <h4>Poin bahasan</h4>
  <p>Generator vs fungsi warisan np.random.seed, distribusi uniform, normal, choice (replace=True/False), dan permutation.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>rng = np.random.default_rng(seed) menciptakan objek generator independen yang aman dipakai lintas fungsi tanpa memengaruhi state global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan seed di awal skrip, panggil rng.normal(loc, scale, size) atau rng.choice(pop, size, replace=False) untuk sampling tanpa pengembalian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengambil 30 responden acak tanpa duplikasi dari daftar 200 id pelanggan memakai rng.choice(200, size=30, replace=False) menjamin 30 nilai unik. Latihan: Jelaskan mengapa fungsi choice dengan replace=True tidak cocok untuk membagi dataset latih dan uji.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori distribusi probabilitas Bayesian dan inferensi dibahas mendalam di Buku 23.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan pada uji performa dan pembuatan dataset contoh di Bab 13 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan fungsi warisan np.random.seed global di dalam modul yang dipanggil bersamaan sehingga hasil sulit direproduksi.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pengindeksan, Slicing, dan Pemfilteran Array</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas teknik mengakses subset array secara tepat sambil menghindari jebakan mutasi tak sengaja antara view dan copy.</p>

  <details>
  <summary><h3>A. Pengindeksan dasar dan slicing pada array 1D dan 2D</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3A pada Bab 3 (Pengindeksan, Slicing, dan Pemfilteran Array) adalah Pengindeksan dasar dan slicing pada array 1D dan 2D.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3A, pembaca mampu mengambil elemen tunggal, baris, kolom, dan blok submatriks dengan sintaks start:stop:step.</p>

  <h4>Poin bahasan</h4>
  <p>Indeks berbasis nol, indeks negatif dari belakang, aturan interval setengah terbuka [start, stop), dan pemilihan sumbu [baris, kolom].</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Irisan arr[i:j:k] mengakses posisi i, i+k, ... selama kurang dari j; indeks negatif -1 merujuk ke elemen terakhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan satu pasang kurung siku arr[r1:r2, c1:c2] alih-alih pengindeksan berantai arr[r1:r2][c1:c2] agar lebih jelas dan cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada matriks penjualan 12 bulan x 4 wilayah, irisan mat[9:12, 0:2] memilih kuartal IV untuk dua wilayah pertama (shape (3, 2)). Latihan: Tuliskan irisan untuk mengambil semua baris genap dari kolom terakhir matriks shape (10, 5).</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks label pandas .loc/.iloc (dibahas di Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat bagi pengindeksan berbasis posisi di pandas.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa batas stop tidak disertakan sehingga irisan 0:3 hanya mengembalikan 3 elemen, bukan 4.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Perbedaan view vs copy dan risiko mutasi tersembunyi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3B pada Bab 3 (Pengindeksan, Slicing, dan Pemfilteran Array) adalah Perbedaan view vs copy dan risiko mutasi tersembunyi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3B, pembaca mampu mengidentifikasi apakah suatu operasi pengindeksan berbagi memori dengan array asal atau membuat salinan independen.</p>

  <h4>Poin bahasan</h4>
  <p>Slicing dasar menghasilkan view, boolean dan fancy indexing menghasilkan copy, atribut .base, dan np.shares_memory().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika np.shares_memory(a, b) bernilai True, perubahan b[0] = 99 ikut mengubah elemen terkait di a.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu panggil .copy() secara eksplisit ketika berniat memodifikasi subset tanpa merusak tabel sumber, lalu verifikasi dengan np.shares_memory().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menetapkan sub = arr[:3]; sub[0] = -999 akan mengubah arr[0] menjadi -999. Dengan sub = arr[:3].copy(), arr[0] tetap utuh. Latihan: Prediksi apakah b = a[::2] dan c = a[[0, 2, 4]] berbagi memori dengan array a.</p>

  <h4>Batas Cakupan</h4>
  <p>Copy-on-Write khusus pandas dibahas pada Bab 7 dan Bab 13.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah efek samping saat membersihkan subset data pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengubah irisan sementara untuk pengujian nilai ekstrem dan tanpa sadar mengotori dataset utama.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Boolean masking dan kombinasi kondisi majemuk</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3C pada Bab 3 (Pengindeksan, Slicing, dan Pemfilteran Array) adalah Boolean masking dan kombinasi kondisi majemuk.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3C, pembaca mampu menyaring array dengan ekspresi logika bervektor menggunakan operator bitwise &amp; | ~.</p>

  <h4>Poin bahasan</h4>
  <p>Mask boolean berdimensi sama, prioritas operator Python vs bitwise, dan larangan memakai kata kunci and/or/not pada array.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk dua mask m1 dan m2, irisan ditulis (m1) &amp; (m2), gabungan (m1) | (m2), dan negasi ~m1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bungkus setiap perbandingan dalam tanda kurung agar prioritas operator bitwise tidak memicu galat ambiguitas kebenaran array.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 500 nilai transaksi, mask (nilai &gt;= 100000) &amp; (nilai &lt;= 500000) memilih hanya transaksi kelas menengah untuk perhitungan median. Latihan: Perbaiki ekspresi rusak nilai &gt; 50 and nilai &lt; 100 menjadi mask NumPy yang sah.</p>

  <h4>Batas Cakupan</h4>
  <p>Query string pandas (df.query) dibahas pada Bab 7.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti penyaringan anomali dan penentuan ambang IQR pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis kondisi tanpa tanda kurung sehingga Python mengevaluasi bitwise sebelum operator perbandingan.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>D. Fancy indexing dengan daftar indeks integer</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3D pada Bab 3 (Pengindeksan, Slicing, dan Pemfilteran Array) adalah Fancy indexing dengan daftar indeks integer.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3D, pembaca mampu mengambil dan mengurutkan ulang elemen tidak berurutan menggunakan array posisi integer.</p>

  <h4>Poin bahasan</h4>
  <p>Indeks daftar 1D, pasangan indeks baris-kolom pada 2D, pengurutan hasil argsort(), dan sifat hasil yang selalu berupa copy.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika rows = [0, 2] dan cols = [1, 3], ekspresi mat[rows, cols] mengembalikan pasangan elemen (0,1) dan (2,3), bukan submatriks 2x2.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk mengambil submatriks persegi dari daftar baris dan kolom, gunakan np.ix_(rows, cols) agar indeks diperlakukan sebagai kisi (grid).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengurutkan skor [72, 95, 68, 88] dari tertinggi memakai idx = np.argsort(skor)[::-1] menghasilkan urutan indeks [1, 3, 0, 2] dan skor [95, 88, 72, 68]. Latihan: Jelaskan beda hasil antara mat[[0, 2], [1, 3]] dan mat[np.ix_([0, 2], [1, 3])].</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengindeksan tensor multi-indeks tingkat lanjut di pustaka deep learning.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pemilihan sampel terurut dan pemeringkatan hasil agregasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan mat[[0, 2], [1, 3]] mengembalikan 4 elemen submatriks padahal hanya mengembalikan 2 elemen diagonal.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Fungsi pemilihan kondisional: np.where dan np.select</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 3E pada Bab 3 (Pengindeksan, Slicing, dan Pemfilteran Array) adalah Fungsi pemilihan kondisional: np.where dan np.select.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 3E, pembaca mampu membuat kolom atau array label baru berdasarkan satu atau banyak syarat tanpa perulangan if-else.</p>

  <h4>Poin bahasan</h4>
  <p>np.where(kondisi, nilai_benar, nilai_salah), np.select(daftar_kondisi, daftar_pilihan, default), dan pencarian indeks np.nonzero.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>np.where(cond) dengan satu argumen mengembalikan tuple indeks di mana cond bernilai True.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan np.where untuk kondisi biner dan np.select untuk 3+ kategori berjenjang agar logika tetap terbaca dan tervektorisasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengelompokkan nilai belanja menjadi 'Rendah' (&lt;100k), 'Sedang' (100k–500k), dan 'Tinggi' (&gt;500k) diselesaikan dalam satu panggilan np.select(). Latihan: Tulis aturan np.where untuk mengganti semua nilai suhu sensor di atas 100 menjadi NaN.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi map/apply berbasis objek string dibahas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat sering dipasangkan dengan pembuatan fitur baru di DataFrame pandas.</p>

  <h4>Kesalahan umum</h4>
  <p>Menumpuk np.where bersarang hingga lima lapis sehingga sulit diaudit dibanding np.select.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Vektorisasi, Broadcasting, dan Operasi Sumbu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan mesin kinerja NumPy: bagaimana operasi elemen-demi-elemen, aturan broadcasting, dan agregasi sumbu bekerja tanpa loop lambat.</p>

  <details>
  <summary><h3>A. Universal functions (ufuncs) dan eliminasi loop Python</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4A pada Bab 4 (Vektorisasi, Broadcasting, dan Operasi Sumbu) adalah Universal functions (ufuncs) dan eliminasi loop Python.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4A, pembaca mampu mengganti perulangan for berbasis Python dengan fungsi terkompilasi elemen-demi-elemen.</p>

  <h4>Poin bahasan</h4>
  <p>Ufunc unary (np.log, np.exp, np.sqrt, np.abs) dan binary (np.add, np.maximum), serta overhead tipe dinamis di loop Python.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektorisasi memindahkan perulangan dari interpreter Python ke kode C kontinu sehingga memangkas biaya pengecekan tipe per elemen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pola for x in arr yang hanya menghitung rumus seragam per elemen, lalu terjemahkan langsung ke ekspresi ufunc; ukur selisih waktu dengan time.perf_counter().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung skor transformasi log1p pada 100.000 nilai transaksi menggunakan np.log1p(arr) memproses seluruh array dalam satu operasi vektor, jauh lebih cepat dibanding list comprehension math.log1p. Latihan: Terjemahkan rumus z = (x - mu) / sigma untuk vektor x menjadi ekspresi NumPy tanpa loop.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompilasi JIT Numba atau akselerasi GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar efisiensi transformasi kolom di pandas Bab 10 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai np.vectorize dengan harapan mendapat kecepatan C, padahal ia hanya pembungkus loop Python.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Tiga aturan broadcasting dan kompatibilitas shape</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4B pada Bab 4 (Vektorisasi, Broadcasting, dan Operasi Sumbu) adalah Tiga aturan broadcasting dan kompatibilitas shape.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4B, pembaca mampu memprediksi apakah dua array berdimensi berbeda dapat dioperasikan bersama tanpa menyalin data.</p>

  <h4>Poin bahasan</h4>
  <p>Penyelarasan dimensi dari kanan ke kiri, penyisipan dimensi berukuran 1 di depan, dan syarat kesamaan atau salah satu bernilai 1.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Shape (4, 3) dan (3,) cocok karena (3,) diperluas menjadi (1, 3) lalu disiarkan ke (4, 3); shape (4, 3) dan (4,) gagal tanpa reshape menjadi (4, 1).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua tuple shape rata kanan sebelum menjalankan operasi. Jika tidak cocok, gunakan reshape(-1, 1) atau np.newaxis agar sumbu penyelarasan eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menormalisasi setiap baris matriks (100, 5) dengan rata-rata per baris ber-shape (100,), ubah rata-rata menjadi (100, 1) memakai mean[:, np.newaxis] sebelum pengurangan. Latihan: Tentukan apakah pasangan shape (8, 1, 6) dan (7, 1) kompatibel, dan hitung shape hasilnya.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi tensor Einstein summation (einsum) di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk standarisasi fitur, pembobotan matriks, dan penyelarasan indeks.</p>

  <h4>Kesalahan umum</h4>
  <p>Menulis pengurangan matriks (N, N) - vektor (N,) dan mengira pengurangan dilakukan per baris padahal disiarkan per kolom.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Agregasi berbasis sumbu (axis=0 vs axis=1)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4C pada Bab 4 (Vektorisasi, Broadcasting, dan Operasi Sumbu) adalah Agregasi berbasis sumbu (axis=0 vs axis=1).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4C, pembaca mampu menghindari kebingungan arah penyusutan array saat memanggil sum, mean, std, min, dan max.</p>

  <h4>Poin bahasan</h4>
  <p>Prinsip 'sumbu yang disebutkan adalah sumbu yang diciutkan', parameter keepdims=True, serta argmin/argmax.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada matriks (M baris, N kolom), sum(axis=0) menciutkan baris menghasilkan panjang N; sum(axis=1) menciutkan kolom menghasilkan panjang M.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan keepdims=True bila hasil agregasi akan langsung dipakai kembali dalam operasi broadcasting terhadap matriks asal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Matriks kehadiran 30 siswa x 10 sesi: mean(axis=0) memberi tingkat kehadiran per sesi (10 nilai), sedangkan mean(axis=1) memberi tingkat kehadiran per siswa (30 nilai). Latihan: Sebutkan shape hasil dari np.max(X, axis=1, keepdims=True) jika X berukuran (12, 7).</p>

  <h4>Batas Cakupan</h4>
  <p>Agregasi berkelompok berdasarkan label kategori dibahas pada Bab 11 (groupby).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual ke argumen axis di pandas DataFrame.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rata-rata baris tetapi menulis axis=0 karena keliru mengira 0 selalu berarti sepanjang baris.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>D. Mengubah bentuk array: reshape, ravel, flatten, dan stack</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4D pada Bab 4 (Vektorisasi, Broadcasting, dan Operasi Sumbu) adalah Mengubah bentuk array: reshape, ravel, flatten, dan stack.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4D, pembaca mampu menata ulang tata letak dimensi serta menggabungkan beberapa array secara vertikal atau horizontal.</p>

  <h4>Poin bahasan</h4>
  <p>reshape dengan dimensi -1 otomatis, perbedaan ravel() (umumnya view) vs flatten() (selalu copy), concatenate, vstack, hstack.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total elemen sebelum dan sesudah reshape harus identik: prod(shape_lama) == prod(shape_baru).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan reshape(-1, k) untuk membentuk kolom tetap berjumlah k, dan periksa dimensi sebelum memanggil np.concatenate([a, b], axis=...).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vektor 24 angka bulanan diubah menjadi matriks 2 tahun x 12 bulan dengan arr.reshape(2, 12) atau (-1, 12). Latihan: Jelaskan perbedaan perilaku memori antara arr.ravel() dan arr.flatten() bila hasilnya dimodifikasi.</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi pivot/melt berlabel dibahas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bentuk masukan yang disyaratkan fungsi statistik atau visualisasi heatmap.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira np.concatenate dua array 1D secara otomatis membuat matriks 2D padahal harus menggunakan np.vstack atau np.column_stack.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Penanganan NaN dalam agregasi dan fungsi nan-safe</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 4E pada Bab 4 (Vektorisasi, Broadcasting, dan Operasi Sumbu) adalah Penanganan NaN dalam agregasi dan fungsi nan-safe.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 4E, pembaca mampu menghitung ringkasan numerik dengan benar ketika sebagian elemen array bernilai hilang.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan np.mean vs np.nanmean, np.nansum, np.nanstd, np.nanmedian, dan risiko rata-rata saat seluruh irisan berisi NaN.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu saja elemen NaN pada array menyebabkan np.mean(arr) mengembalikan NaN; np.nanmean() mengecualikan NaN dari pembilang maupun penyebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Audit jumlah NaN terlebih dahulu, lalu gunakan varian nan* hanya bila pengecualian secara substantif memang sah dan catat proporsi data yang dikecualikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk array [10.0, 20.0, np.nan, 30.0], np.mean memberi nan, sedangkan np.nanmean memberi 20.0 (60 dibagi 3). Latihan: Hitung selisih penyebut antara np.nanmean dan mengganti NaN dengan 0 pada contoh di atas.</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi imputasi statistis dibahas mendalam pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kehilangan informasi ringkasan pada data sensor dan survei.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti semua NaN dengan nol secara membabi buta sehingga mendistorsi rata-rata suhu atau penghasilan ke bawah.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Struktur Inti pandas: Series, DataFrame, dan Index</h2></summary>

<p><strong>Catatan:</strong> Bab ini memindahkan fokus dari array numerik murni ke tabel berlabel heterogen yang menjadi tulang punggung analisis data sehari-hari.</p>

  <details>
  <summary><h3>A. Series: vektor berlabel dan penyelarasan indeks otomatis</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5A pada Bab 5 (Struktur Inti pandas: Series, DataFrame, dan Index) adalah Series: vektor berlabel dan penyelarasan indeks otomatis.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5A, pembaca mampu memahami Series sebagai gabungan nilai NumPy dan Index eksplisit beserta implikasi penyelarasan label.</p>

  <h4>Poin bahasan</h4>
  <p>Atribut .values/.to_numpy(), .index, .name, pengaksesan berdasarkan label, dan hasil NaN ketika dua Series dijumlahkan dengan indeks berbeda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada s1 + s2, pandas mencocokkan nilai berdasarkan label indeks yang sama, bukan urutan posisi baris.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa s1.index.equals(s2.index) sebelum aritmatika antar Series, atau gunakan metode s1.add(s2, fill_value=0) bila label hilang berarti nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: s1 = Series({'A': 10, 'B': 20}) ditambah s2 = Series({'B': 5, 'C': 15}) menghasilkan A=NaN, B=25, C=NaN. Latihan: Tentukan hasil s1.add(s2, fill_value=0) pada contoh yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas operasi deret waktu berindeks DatetimeIndex (dibahas di Bab 12).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batu loncatan untuk memahami perilaku setiap kolom tunggal di dalam DataFrame.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan penjumlahan dua Series berurutan posisi seperti NumPy sehingga menghasilkan banyak NaN tak terduga.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. DataFrame: konstruksi tabel dan inspeksi awal</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5B pada Bab 5 (Struktur Inti pandas: Series, DataFrame, dan Index) adalah DataFrame: konstruksi tabel dan inspeksi awal.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5B, pembaca mampu membangun DataFrame dari kamus, daftar, atau array serta melakukan pemeriksaan struktur awal secara disiplin.</p>

  <h4>Poin bahasan</h4>
  <p>df.head(), df.tail(), df.sample(), df.shape, df.columns, df.info(), dan df.describe(include='all').</p>

  <h4>Definisi &amp; notasi</h4>
  <p>DataFrame memetakan setiap nama kolom ke satu objek Series yang berbagi Index baris yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Rutinitas 4 baris saat menerima dataset baru: df.shape, df.info(), df.isna().sum(), dan df.describe().T untuk melihat skala numerik dan nilai hilang sekaligus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari hasil df.info() pada tabel 50.000 baris, terlihat kolom tanggal bertipe object (teks) dan kolom diskon memiliki 48.200 entri non-null (berarti 1.800 baris kosong). Latihan: Sebutkan 3 informasi berbeda yang hanya terlihat di df.info() dan tidak muncul di df.head().</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemuatan berkas skala besar secara bertahap (dibahas di Bab 6).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur pembuka standar pada setiap studi kasus analisis di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memanggil df.head(5) dan langsung menyimpulkan tidak ada data kosong atau anomali tipe di baris bawah.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>C. Objek Index, sifat immutable, dan duplikasi label</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5C pada Bab 5 (Struktur Inti pandas: Series, DataFrame, dan Index) adalah Objek Index, sifat immutable, dan duplikasi label.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5C, pembaca mampu mengatur indeks baris dan kolom dengan aman serta memahami dampak label duplikat.</p>

  <h4>Poin bahasan</h4>
  <p>set_index(), reset_index(drop=...), is_unique, duplikasi indeks, dan alasan Index tidak dapat dimutasi per elemen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>index.is_unique bernilai False menandakan pencarian .loc[label] dapat mengembalikan banyak baris (DataFrame), bukan satu baris (Series).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kunci pengenal seperti id_transaksi unik sebelum menjadikannya indeks; bila perlu mengganti satu label, gunakan df.rename() alih-alih penugasan langsung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel yang memiliki dua baris berindeks 'ID-09', pemanggilan df.loc['ID-09'] mengembalikan DataFrame 2 baris sehingga kode yang mengharapkan nilai skalar akan gagal. Latihan: Apa fungsi parameter drop=True pada df.reset_index(drop=True)?</p>

  <h4>Batas Cakupan</h4>
  <p>MultiIndex hierarkis dibahas lebih lanjut pada Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keakuratan penggabungan (merge/join) pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan indeks lama ikut menjadi kolom 'index' atau 'Unnamed: 0' saat menyimpan berkas berulang kali.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Memilih kolom, mengganti nama, dan menyusun ulang skema</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5D pada Bab 5 (Struktur Inti pandas: Series, DataFrame, dan Index) adalah Memilih kolom, mengganti nama, dan menyusun ulang skema.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5D, pembaca mampu merapikan nama kolom agar konsisten, bebas spasi aneh, dan mudah diakses dalam kode.</p>

  <h4>Poin bahasan</h4>
  <p>df['kol'] vs df[['k1','k2']], df.rename(columns=...), pembersihan string kolom, df.drop(columns=...), dan df.reindex().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Akses df['kol'] mengembalikan Series (1D), sedangkan df[['kol']] mengembalikan DataFrame (2D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Standarkan nama kolom ke lowercase_snake_case segera setelah memuat berkas menggunakan .str.strip().str.lower().str.replace(' ', '_').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom 'Total Belanja (Rp) ' dibersihkan menjadi 'total_belanja_rp' sehingga bebas dari galat spasi tersembunyi di ujung nama. Latihan: Sebutkan bahaya mengakses kolom memakai notasi titik df.data bila terdapat metode DataFrame dengan nama yang sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Pembersihan isi nilai sel (bukan nama kolom) dibahas di Bab 9–10.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah kesalahan KeyError sepanjang skrip analisis dan visualisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengakses nama kolom dengan notasi titik (df.count) sehingga bentrok dengan nama metode bawaan DataFrame.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>E. Ringkasan cepat: value_counts, nunique, dan describe</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 5E pada Bab 5 (Struktur Inti pandas: Series, DataFrame, dan Index) adalah Ringkasan cepat: value_counts, nunique, dan describe.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 5E, pembaca mampu menggali profil awal kolom kategorikal dan numerik dengan satu baris ekspresi pandas.</p>

  <h4>Poin bahasan</h4>
  <p>value_counts(normalize=True, dropna=False), nunique(), mode(), serta argumen percentiles pada describe().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan normalize=True, value_counts() menampilkan proporsi relatif f_i / N yang berjumlah 1,0 ketika NaN ikut dihitung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sertakan dropna=False saat memeriksa sebaran kategori agar proporsi nilai kosong langsung terlihat bersama kategori dominan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom kota dengan 10.000 baris menampilkan Jakarta 42%, Bandung 18%, Surabaya 15%, lain-lain 20%, dan NaN 5%. Proporsi kosong segera terdeteksi sebelum agregasi. Latihan: Mengapa kolom dengan nunique() = 1 tidak informatif untuk segmentasi pelanggan?</p>

  <h4>Batas Cakupan</h4>
  <p>Ukuran asosiasi statistik dan uji chi-square dibahas di Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah utama inspeksi univariat pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan value_counts() bawaan tanpa dropna=False sehingga 30% data hilang luput dari perhatian analis.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Membaca, Menyimpan, dan Optimasi Berkas Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali analis dengan teknik mengimpor CSV, Excel, JSON, dan Parquet secara akurat serta memangkas konsumsi memori.</p>

  <details>
  <summary><h3>A. Membaca CSV berantakan secara akurat</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6A pada Bab 6 (Membaca, Menyimpan, dan Optimasi Berkas Data) adalah Membaca CSV berantakan secara akurat.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6A, pembaca mampu mengatasi masalah umum berkas teks seperti pemisah titik koma, encoding non-UTF-8, dan format desimal lokal.</p>

  <h4>Poin bahasan</h4>
  <p>sep, encoding ('utf-8', 'latin-1'), decimal, thousands, na_values, usecols, dtype, dan parse_dates.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada berkas ekspor regional Indonesia/Eropa, pemisah kolom sering berupa ';' dan pemisah desimal berupa ','.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji 10 baris pertama berkas dengan nrows=10 untuk memastikan sep, encoding, dan dtype kolom kode pos atau nomor telepon (wajib str) agar angka nol di depan tidak hilang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membaca nomor telepon '08123456789' sebagai int64 menghilangkan nol di depan menjadi 8123456789; menambahkan dtype={'telepon': str} menjaga keasliannya. Latihan: Sebutkan kombinasi parameter read_csv() untuk berkas berpemisah tab dengan kode kosong '-'.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekstraksi data dari web scraping HTML.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk seluruh alur kerja pembersihan data pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan pandas menebak tipe kolom ID berangka nol di depan sehingga merusak kunci join pada Bab 11.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Excel multi-sheet dan JSON bersarang</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6B pada Bab 6 (Membaca, Menyimpan, dan Optimasi Berkas Data) adalah Excel multi-sheet dan JSON bersarang.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6B, pembaca mampu mengimpor buku kerja spreadsheet multi-lembar serta meratakan struktur JSON bertingkat menjadi tabel.</p>

  <h4>Poin bahasan</h4>
  <p>read_excel(sheet_name=...), skiprows, pd.json_normalize(), dan penanganan catatan kaki di akhir lembar spreadsheet.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>json_normalize mengubah kunci bertingkat {'user': {'kota': 'Medan'}} menjadi kolom datar 'user.kota'.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa daftar nama sheet menggunakan pd.ExcelFile(path).sheet_names terlebih dahulu; untuk JSON bersarang, tentukan record_path dan meta secara eksplisit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Berkas JSON berisi 150 pesanan dengan array item di dalamnya diratakan dengan json_normalize(data, record_path='items', meta=['order_id']) menjadi 420 baris item siap dianalisis. Latihan: Kapan format data JSON lebih tepat dipertahankan daripada dipaksa rata ke satu tabel CSV?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain API REST atau autentikasi web (dibahas di rumpun rekayasa data).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung data ekspor operasional dan respons API yang umum ditemui analis data.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung membaca sheet pertama Excel tanpa memeriksa apakah header sebenarnya berada di baris ke-4.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Format kolumnar Parquet dibanding CSV untuk kinerja EDA</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6C pada Bab 6 (Membaca, Menyimpan, dan Optimasi Berkas Data) adalah Format kolumnar Parquet dibanding CSV untuk kinerja EDA.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6C, pembaca mampu memilih format penyimpanan perantara yang menjaga tipe data sekaligus mempercepat waktu muat.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan CSV (teks polos, tanpa skema) vs Parquet (biner kolumnar, kompresi Snappy/Zstd, skema melekat), dan parameter index=False.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Parquet menyimpan data per kolom sehingga membaca 3 dari 50 kolom jauh lebih cepat dan hemat memori daripada mem-parsing seluruh berkas teks CSV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan hasil pembersihan sebagai berkas Parquet menggunakan df.to_parquet('clean.parquet', index=False); ekspor ke CSV hanya bila diperlukan pihak nonteknis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dataset 1 juta baris yang berukuran 180 MB di CSV dapat menyusut menjadi sekitar 32 MB di Parquet dan mempertahankan tipe category serta datetime tanpa perlu parse ulang. Latihan: Sebutkan 2 alasan mengapa tipe category hilang saat DataFrame disimpan ke CSV.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format tabel terdistribusi seperti Delta Lake atau Iceberg.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan kecepatan iterasi saat mengerjakan studi kasus besar di Bab 13 dan Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan CSV tanpa index=False sehingga setiap pembacaan ulang memunculkan kolom tambahan 'Unnamed: 0'.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>D. Membaca berkas besar dengan chunksize dan usecols</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6D pada Bab 6 (Membaca, Menyimpan, dan Optimasi Berkas Data) adalah Membaca berkas besar dengan chunksize dan usecols.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6D, pembaca mampu menghindari kehabisan memori RAM saat mengeksplorasi berkas yang melampaui kapasitas mesin lokal.</p>

  <h4>Poin bahasan</h4>
  <p>Parameter chunksize untuk iterasi bertahap, penyaringan kolom lebih awal melalui usecols, dan pola agregasi inkremental.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Total RAM puncak dengan chunksize C kira-kira sebanding dengan ukuran satu potongan C baris plus objek ringkasan akhir.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih hanya kolom yang diperlukan via usecols, iterasi potongan dengan for chunk in pd.read_csv(..., chunksize=100_000), agregasi tiap potongan, lalu gabungkan hasilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghitung total transaksi per kota dari berkas 40 juta baris pada laptop 8 GB RAM, gunakan chunksize=500_000 dan jumlahkan value_counts() tiap potongan ke satu Series akumulator. Latihan: Mengapa rata-rata global tidak boleh dihitung dengan mengambil rata-rata sederhana dari rata-rata tiap chunk?</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrosesan paralel lintas klaster tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik efisiensi memori pandas pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca seluruh berkas 5 GB ke RAM sekaligus lalu mengalami crash kernel notebook.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Penghematan memori lewat downcasting dan tipe category</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 6E pada Bab 6 (Membaca, Menyimpan, dan Optimasi Berkas Data) adalah Penghematan memori lewat downcasting dan tipe category.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 6E, pembaca mampu mengukur dan memangkas pemakaian memori DataFrame tanpa mengubah makna analisis.</p>

  <h4>Poin bahasan</h4>
  <p>df.memory_usage(deep=True), konversi string berulang menjadi dtype 'category', serta pd.to_numeric(..., downcast=...).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tipe category mengganti string berulang dengan kode integer kecil plus satu kamus kategori unik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan rasio nunique()/len(df); jika kolom teks memiliki kardinalitas rendah (mis. &lt; 5% unik), ubah ke category dan verifikasi penurunan memori dengan memory_usage(deep=True).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom 'status_pesanan' dengan 500.000 baris berisi hanya 4 nilai teks unik menyusut dari sekitar 32 MB (object) menjadi sekitar 0,5 MB (category). Latihan: Kapan konversi ke tipe category justru memperbesar ukuran memori sebuah kolom?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi indeks basis data SQL tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah perlambatan saat melakukan groupby dan merge pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai df.memory_usage() tanpa deep=True sehingga mengabaikan beban memori sebenarnya dari string Python di kolom object.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Seleksi, Pemfilteran, dan Transformasi Baris-Kolom</h2></summary>

<p><strong>Catatan:</strong> Bab ini memantapkan disiplin pengaksesan .loc/.iloc yang bebas dari peringatan SettingWithCopyWarning sekaligus rapi dibaca.</p>

  <details>
  <summary><h3>A. Seleksi eksplisit dengan .loc dan .iloc</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7A pada Bab 7 (Seleksi, Pemfilteran, dan Transformasi Baris-Kolom) adalah Seleksi eksplisit dengan .loc dan .iloc.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7A, pembaca mampu membedakan akses berbasis label inklusif (.loc) dari akses berbasis posisi integer eksklusif (.iloc).</p>

  <h4>Poin bahasan</h4>
  <p>Aturan batas akhir inklusif pada .loc['a':'c'] vs eksklusif pada .iloc[0:3], serta larangan mencampur label dan integer di satu indeks.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>.loc[baris_label, kolom_label] menggunakan label nama; .iloc[baris_pos, kolom_pos] menggunakan urutan posisi 0..N-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Biasakan menulis kedua sumbu secara eksplisit (mis. df.loc[mask, ['kol_a', 'kol_b']]) agar niat pemilihan baris dan kolom selalu jelas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika DataFrame memiliki indeks [10, 20, 30, 40], df.loc[10:30] mengembalikan 3 baris (10, 20, 30), sedangkan df.iloc[0:2] hanya mengembalikan 2 baris (10, 20). Latihan: Prediksi jumlah baris hasil df.loc[0:5] vs df.iloc[0:5] pada indeks default RangeIndex(0, 10).</p>

  <h4>Batas Cakupan</h4>
  <p>Pengindeksan multi-level dibahas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari bug baris hilang atau bergeser saat memfilter dataset di Bab 9–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai df.loc[0:5] dengan asumsi mengembalikan 5 baris padahal .loc bersifat inklusif sehingga mengembalikan 6 baris.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Pemfilteran majemuk: isin, between, dan query</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7B pada Bab 7 (Seleksi, Pemfilteran, dan Transformasi Baris-Kolom) adalah Pemfilteran majemuk: isin, between, dan query.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7B, pembaca mampu menulis syarat seleksi baris yang ringkas, mudah dibaca, dan tahan galat untuk banyak kondisi sekaligus.</p>

  <h4>Poin bahasan</h4>
  <p>Operasi &amp; | ~, .isin(daftar), .between(bawah, atas, inclusive='both'), dan sintaks ekspresi df.query().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>df.query('harga &gt;= @batas and kota in @daftar_kota') memungkinkan rujukan variabel lokal Python memakai prefiks @.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan .isin() daripada merangkai banyak syarat == dengan |, dan pakai .query() ketika filter melibatkan 3+ kolom agar tetap mudah diaudit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyaring pesanan bernilai Rp50.000 hingga Rp250.000 di 3 kota utama lebih ringkas ditulis df[df['nilai'].between(50_000, 250_000) &amp; df['kota'].isin(['Jakarta','Bandung','Surabaya'])]. Latihan: Terjemahkan filter tersebut ke dalam bentuk df.query().</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaks SQL WHERE (dibahas di rumpun basis data).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan setiap kali membandingkan segmen dalam EDA dan visualisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memberi tanda kurung pada setiap syarat ketika menggabungkan &amp; dan | dalam filter pandas.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Menghindari SettingWithCopyWarning dan chained assignment</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7C pada Bab 7 (Seleksi, Pemfilteran, dan Transformasi Baris-Kolom) adalah Menghindari SettingWithCopyWarning dan chained assignment.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7C, pembaca mampu memahami mengapa pengubahan berantai df[mask]['kol'] = x gagal atau memicu peringatan di pandas.</p>

  <h4>Poin bahasan</h4>
  <p>Chained indexing vs satu langkah .loc[mask, 'kol'] = x, salinan eksplisit .copy(), dan gambaran singkat perilaku Copy-on-Write (CoW).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi df[mask]['kol'] = nilai mengeksekusi __getitem__ lalu __setitem__, yang berisiko menulis ke salinan sementara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah selalu menjadi penugasan tunggal df.loc[mask, 'kol'] = nilai. Saat membuat DataFrame subset terpisah yang akan dimodifikasi, akhiri dengan .copy().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menulis df[df['umur'] &lt; 0]['umur'] = np.nan tidak selalu mengubah df asli. Memperbaikinya menjadi df.loc[df['umur'] &lt; 0, 'umur'] = np.nan menjamin perubahan tersimpan di df. Latihan: Perbaiki potongan kode df.dropna()['skor'] = 0 agar aman dan bebas peringatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Detail internal refcount C pandas berada di luar cakupan praktis EDA.</p>

  <h4>Keterkaitan</h4>
  <p>Memastikan langkah pembersihan Bab 9 benar-benar mengubah tabel target.</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan peringatan SettingWithCopyWarning dengan pd.options.mode.chained_assignment = None tanpa memperbaiki kodenya.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Pengurutan data dan pemeringkatan: sort_values dan rank</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7D pada Bab 7 (Seleksi, Pemfilteran, dan Transformasi Baris-Kolom) adalah Pengurutan data dan pemeringkatan: sort_values dan rank.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7D, pembaca mampu mengurutkan tabel berdasarkan banyak kolom serta memberi peringkat yang benar saat terjadi nilai kembar (ties).</p>

  <h4>Poin bahasan</h4>
  <p>sort_values(by, ascending, na_position), nlargest/nsmallest, dan metode rank ('average', 'min', 'dense', 'first').</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Metode 'min' memberi peringkat 1, 2, 2, 4 untuk nilai kembar; metode 'dense' memberi 1, 2, 2, 3.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nlargest(k, col) alih-alih mengurutkan seluruh tabel bila hanya butuh k baris teratas; selalu tentukan na_position='last' saat menampilkan ranking.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Skor empat cabang [90, 85, 85, 70] mendapat peringkat [1, 2, 2, 4] pada method='min' dan [1, 2, 2, 3] pada method='dense'. Latihan: Tuliskan kode pandas untuk menampilkan 5 produk dengan margin tertinggi dari setiap kategori.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma sorting internal seperti timsort atau quicksort.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung pembuatan diagram batang terurut pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan baris teratas tanpa menyadari posisi nilai NaN default di bagian bawah atau urutan tie yang acak.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Pembuatan kolom baru yang rapi dengan assign dan pipe</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 7E pada Bab 7 (Seleksi, Pemfilteran, dan Transformasi Baris-Kolom) adalah Pembuatan kolom baru yang rapi dengan assign dan pipe.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 7E, pembaca mampu menyusun alur transformasi tabel berantai (method chaining) yang mudah dibaca dari atas ke bawah.</p>

  <h4>Poin bahasan</h4>
  <p>df.assign(kolom_baru=lambda d: ...), df.pipe(fungsi, argumen), dan keuntungan tidak mencemari namespace dengan variabel sementara df1, df2, df3.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>df.pipe(f, k=2) ekuivalen secara fungsional dengan f(df, k=2) tetapi menjaga alur baca kiri-ke-kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan transformasi yang saling berkaitan dalam satu blok kurung (df.pipe(...).query(...).assign(...)) dengan satu operasi per baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alur pembersihan tabel pesanan menggunakan .query('qty &gt; 0').assign(omzet=lambda d: d['qty']*d['harga'], kelas=lambda d: np.where(d['omzet']&gt;=100_000,'Besar','Kecil')) menyelesaikan tiga langkah tanpa mutasi tempat. Latihan: Ubah tiga langkah penugasan bertahap menjadi satu blok method chaining.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kerangka orkestrasi DAG.</p>

  <h4>Keterkaitan</h4>
  <p>Meningkatkan keterbacaan skrip analisis menyeluruh pada Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat rantai terlalu panjang (20+ baris) tanpa komentar singkat atau pemeriksaan jumlah baris di titik kritis.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Statistika Deskriptif dan Pengukuran Sebaran</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan konsep pemusatan, penyebaran, kemencengan, dan korelasi menjadi kode EDA yang tepat sasaran dan tidak mudah tertipu outlier.</p>

  <details>
  <summary><h3>A. Ukuran pemusatan: mean, median, dan trimmed mean</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8A pada Bab 8 (Statistika Deskriptif dan Pengukuran Sebaran) adalah Ukuran pemusatan: mean, median, dan trimmed mean.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8A, pembaca mampu memilih ukuran pusat yang mewakili data berdasarkan bentuk distribusi dan keberadaan nilai ekstrem.</p>

  <h4>Poin bahasan</h4>
  <p>Sensitivitas mean terhadap outlier, ketangguhan median, perbandingan mean vs median untuk mendeteksi skew, dan rata-rata terpangkas (trimmed mean).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Mean = (sum x_i)/N; median adalah persentil ke-50; jika mean jauh lebih besar dari median, distribusi umumnya menceng kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan mean dan median secara berdampingan untuk semua metrik uang, waktu tunggu, atau ukuran sesi; periksa rasio mean/median.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lima gaji karyawan [5, 5, 6, 6, 48] juta memiliki mean Rp14 juta tetapi median Rp6 juta. Mean melebihi median lebih dari dua kali lipat karena satu outlier. Latihan: Hitung mean dan median jika satu nilai 48 juta diganti menjadi 8 juta.</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi interval kepercayaan mean dibahas pada Buku 18–19.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur utama saat memilih strategi imputasi Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan hanya rata-rata pendapatan atau waktu pengiriman tanpa median sehingga memberi gambaran menyesatkan kepada manajemen.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>B. Ukuran penyebaran: range, IQR, variansi, dan simpangan baku</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8B pada Bab 8 (Statistika Deskriptif dan Pengukuran Sebaran) adalah Ukuran penyebaran: range, IQR, variansi, dan simpangan baku.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8B, pembaca mampu mengukur seberapa jauh data menyebar di sekitar titik pusat menggunakan metrik klasik maupun tahan outlier.</p>

  <h4>Poin bahasan</h4>
  <p>Rentang (max-min), kuartil Q1/Q3, IQR = Q3 - Q1, simpangan baku sampel (ddof=1 di pandas vs ddof=0 di NumPy), dan koefisien variasi CV.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara default df.std() menggunakan pembagi N-1 (ddof=1, sampel), sedangkan np.std() menggunakan pembagi N (ddof=0, populasi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan ddof=1 secara konsisten untuk data sampel; sandingkan IQR bersama median dan std bersama mean.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk data [2, 4, 4, 4, 5, 5, 7, 9], np.std (ddof=0) memberi 2,000, sedangkan pd.Series.std (ddof=1) memberi 2,138. Latihan: Jelaskan mengapa perbedaan ddof=0 vs ddof=1 menyusut ketika N = 10.000.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kesamaan variansi seperti uji Levene dibahas di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung bagi penentuan batas pagar outlier IQR pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur hasil np.std dan pd.Series.std dalam satu tabel perbandingan tanpa menyamakan parameter ddof.</p>

  <p><strong>Sumber:</strong> <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Kemencengan (skewness), kurtosis, dan bentuk distribusi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8C pada Bab 8 (Statistika Deskriptif dan Pengukuran Sebaran) adalah Kemencengan (skewness), kurtosis, dan bentuk distribusi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8C, pembaca mampu mendeteksi ketidaksimetrian dan ketebalan ekor distribusi secara numerik sebelum memilih transformasi.</p>

  <h4>Poin bahasan</h4>
  <p>df.skew(), df.kurt(), ekor kanan/kiri, serta transformasi log1p dan akar kuadrat untuk meredam kemencengan positif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skewness = 0 menandakan distribusi simetris; skewness &gt; 1 sering mengindikasikan ekor kanan berat yang layak diperiksa dengan skala log.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung df.skew(), lalu selalu konfirmasi secara visual dengan histogram atau boxplot agar nilai skewness tunggal tidak menipu akibat data bimodal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai transaksi harian dengan skew = 4,2 menjadi 0,3 setelah ditransformasikan dengan np.log1p(transaksi), sehingga lebih terbaca pada grafik distribusi. Latihan: Mengapa np.log1p(x) lebih aman dipakai daripada np.log(x) untuk kolom jumlah pembelian?</p>

  <h4>Batas Cakupan</h4>
  <p>Uji normalitas formal seperti Shapiro-Wilk dibahas di Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemilihan sumbu skala log pada Matplotlib dan seaborn (Bab 14–15).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan distribusi berbentuk lonceng normal hanya karena nilai skewness mendekati nol padahal datanya bermodus dua.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>D. Korelasi Pearson, Spearman, dan jebakan hubungan nonlinier</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8D pada Bab 8 (Statistika Deskriptif dan Pengukuran Sebaran) adalah Korelasi Pearson, Spearman, dan jebakan hubungan nonlinier.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8D, pembaca mampu mengukur arah dan kekuatan asosiasi dua variabel numerik sekaligus mewaspadai hubungan melengkung dan kausalitas palsu.</p>

  <h4>Poin bahasan</h4>
  <p>df.corr(method='pearson'), method='spearman', korelasi nol pada pola kuadratik, dan prinsip korelasi bukan kausalitas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pearson mengukur kekuatan hubungan linear [-1, 1]; Spearman menghitung Pearson pada peringkat data sehingga tahan terhadap hubungan monoton nonlinier dan outlier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua koefisien Pearson dan Spearman untuk pasangan kunci, lalu wajib tampilkan scatter plot untuk memeriksa apakah polanya melengkung atau terpengaruh satu titik ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk x = [-3, -2, -1, 0, 1, 2, 3] dan y = x^2, korelasi Pearson bernilai tepat 0,0 meskipun hubungan x dan y bersifat deterministik sempurna. Latihan: Kapan nilai Spearman jauh lebih tinggi daripada Pearson pada data nyata?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis regresi linear berganda dibahas pada Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi matriks korelasi dan heatmap pada Bab 15–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus atau memilih variabel hanya dari nilai Pearson tanpa memvisualisasikan scatter plot (sindrom kuartet Anscombe).</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>E. Kuantil, persentil, dan tabel silang frekuensi (crosstab)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 8E pada Bab 8 (Statistika Deskriptif dan Pengukuran Sebaran) adalah Kuantil, persentil, dan tabel silang frekuensi (crosstab).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 8E, pembaca mampu meringkas posisi relatif observasi dan hubungan awal antar dua variabel kategorikal.</p>

  <h4>Poin bahasan</h4>
  <p>df.quantile([0.05, 0.25, 0.5, 0.75, 0.95]), pd.crosstab(a, b, normalize='index'), dan perbandingan proporsi antar segmen.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pd.crosstab(..., normalize='index') menghasilkan proporsi bersyarat P(kolom | baris) sehingga setiap baris berjumlah 1,0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan persentil ke-95 atau ke-99 untuk menilai SLA layanan (mis. waktu muat aplikasi), dan pakai crosstab ternormalisasi baris saat ukuran segmen tidak seimbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 80% pengguna berasal dari Android dan 20% dari iOS, crosstab hitungan mentah akan tampak didominasi Android; normalize='index' menunjukkan tingkat konversi sesungguhnya per sistem operasi. Latihan: Bedakan makna normalize='index', 'columns', dan 'all' pada pd.crosstab.</p>

  <h4>Batas Cakupan</h4>
  <p>Uji independensi Chi-Square dibahas pada Buku 19.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan kategorikal pada Bab 11 dan Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan jumlah mentah dua segmen yang berukuran sangat berbeda lalu keliru menyimpulkan segmen lebih besar punya tingkat konversi lebih baik.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Pembersihan Data: Nilai Hilang, Duplikat, dan Anomali</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu keputusan teknis dan etis saat menghadapi sel kosong, baris ganda, inkonsistensi kategori, serta outlier.</p>

  <details>
  <summary><h3>A. Mendiagnosis pola dan mekanisme nilai hilang</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9A pada Bab 9 (Pembersihan Data: Nilai Hilang, Duplikat, dan Anomali) adalah Mendiagnosis pola dan mekanisme nilai hilang.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9A, pembaca mampu mengukur proporsi data kosong per kolom dan per baris sebelum memilih strategi penanganan.</p>

  <h4>Poin bahasan</h4>
  <p>df.isna().mean(), nilai hilang tersamar ('-', 'N/A', 0, -1), serta konsep ringkas MCAR, MAR, dan MNAR.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Proporsi hilang kolom c adalah p_c = df[c].isna().sum() / len(df).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat ringkasan persentase nilai kosong per kolom, cek korelasi antar indikator kekosongan (df.isna().astype(int).corr()), dan petakan nilai placeholder teks menjadi NaN saat pembacaan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dalam tabel survei 2.000 baris, kolom gaji kosong sebanyak 35% dan kekosongannya terkonsentrasi pada kelompok berpendapatan tinggi (indikasi MNAR). Menghapus baris itu akan membiaskan rata-rata gaji ke bawah. Latihan: Sebutkan 3 contoh nilai placeholder yang sering luput dari isna().</p>

  <h4>Batas Cakupan</h4>
  <p>Imputasi berganda berbasis model (MICE) berada di luar cakupan EDA dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi langkah wajib sebelum agregasi Bab 11 atau visualisasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua sel kosong adalah kesalahan input acak dan langsung memanggil df.dropna() pada seluruh tabel.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Strategi penghapusan vs imputasi nilai kosong</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9B pada Bab 9 (Pembersihan Data: Nilai Hilang, Duplikat, dan Anomali) adalah Strategi penghapusan vs imputasi nilai kosong.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9B, pembaca mampu memilih antara menghapus baris/kolom, mengisi konstanta, mean/median, atau nilai berbasis grup.</p>

  <h4>Poin bahasan</h4>
  <p>df.dropna(subset=...), df.fillna(), imputasi median per kelompok (groupby transform), serta penambahan kolom indikator is_missing.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Imputasi median grup mempertahankan pusat lokal tiap segmen tanpa menggeser distribusi keseluruhan seserius imputasi mean global.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat jumlah baris sebelum dan sesudah dropna(); gunakan kolom flag boolean (mis. harga_was_null) jika fakta kekosongan sendiri memiliki makna bisnis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengisi 200 harga produk yang kosong dengan median kategori masing-masing (mis. Laptop Rp9.500.000, Mouse Rp150.000) jauh lebih masuk akal daripada median global Rp600.000. Latihan: Kapan forward fill (ffill) tepat dipakai dan kapan berbahaya?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas imputasi berbasis KNN atau pembelajaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan data sebelum langkah transformasi fitur Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ffill() pada tabel pelanggan yang tidak diurutkan berdasarkan waktu sehingga menyalin kota satu pelanggan ke pelanggan lain.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Mendeteksi dan menghapus baris duplikat</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9C pada Bab 9 (Pembersihan Data: Nilai Hilang, Duplikat, dan Anomali) adalah Mendeteksi dan menghapus baris duplikat.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9C, pembaca mampu membedakan duplikat persis (exact) dari duplikat parsial berdasarkan kunci bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>df.duplicated(subset=..., keep='first'|'last'|False) dan df.drop_duplicates().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>keep=False menandai seluruh anggota kelompok duplikat sehingga analis dapat memeriksa perbedaannya sebelum memutuskan mana yang dipertahankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu inspeksi contoh baris duplikat menggunakan df[df.duplicated(subset=['order_id'], keep=False)].sort_values('order_id') sebelum menghapusnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 1.000 baris log pembayaran, ditemukan 18 pasang duplikat dengan order_id sama tetapi timestamp berbeda 2 detik (double-click). Mempertahankan keep='last' setelah sort timestamp menyimpan status final. Latihan: Berapa baris tersisa jika sebuah tabel 10 baris berisi 3 baris identik dan Anda memanggil drop_duplicates(keep=False)?</p>

  <h4>Batas Cakupan</h4>
  <p>Fuzzy matching duplikat nama pelanggan lintas tabel dibahas secara ringkas di Bab 10.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah penggandaan omzet saat menghitung total atau melakukan merge di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung memanggil df.drop_duplicates() tanpa subset dan tanpa memeriksa mengapa duplikat tersebut muncul.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Deteksi outlier: metode IQR, z-score, dan validasi domain</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9D pada Bab 9 (Pembersihan Data: Nilai Hilang, Duplikat, dan Anomali) adalah Deteksi outlier: metode IQR, z-score, dan validasi domain.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9D, pembaca mampu menemukan nilai ekstrem secara statistik lalu memverifikasi apakah ia kesalahan input atau fenomena nyata.</p>

  <h4>Poin bahasan</h4>
  <p>Pagar Tukey [Q1 - 1.5*IQR, Q3 + 1.5*IQR], batas z-score |z| &gt; 3, dan perbedaan outlier kesalahan sensor vs transaksi VIP asli.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah = Q1 - 1.5 x IQR; batas atas = Q3 + 1.5 x IQR. Metode IQR lebih tahan dibanding z-score karena rata-rata dan std sendiri terpengaruh outlier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan nilai yang melewati batas pagar, periksa konteks bisnisnya, lalu putuskan salah satu dari: perbaiki salah ketik, pertahankan dengan metrik median, atau lakukan winsorizing/clip().</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data durasi pengiriman dengan Q1=2 hari dan Q3=4 hari (IQR=2), pagar atas adalah 4 + 3 = 7 hari. Pengiriman 45 hari saat libur nasional mungkin valid sebagai anomali layanan, bukan salah ketik. Latihan: Hitung pagar bawah dan atas IQR jika Q1=120 dan Q3=180.</p>

  <h4>Batas Cakupan</h4>
  <p>Deteksi anomali multivariat (Isolation Forest) tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan pembuatan boxplot dan analisis sensitivitas di Bab 16–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus otomatis semua baris di luar 1.5*IQR sehingga membuang transaksi pelanggan terbesar yang paling bernilai.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>E. Normalisasi nilai kategorikal, typo, dan pemetaan ulang</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 9E pada Bab 9 (Pembersihan Data: Nilai Hilang, Duplikat, dan Anomali) adalah Normalisasi nilai kategorikal, typo, dan pemetaan ulang.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 9E, pembaca mampu menyeragamkan variasi penulisan label yang sebenarnya merujuk ke kategori yang sama.</p>

  <h4>Poin bahasan</h4>
  <p>Spasi ganda, huruf besar/kecil, df.replace(), df.map(), dan penggabungan kategori langka ke 'Lainnya'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan antara map() (mengubah nilai tak dikenal menjadi NaN) vs replace() (mempertahankan nilai yang tidak ada di kamus).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa daftar lengkap nilai unik sorted(df[col].dropna().unique()), bersihkan spasi/kapitalisasi dulu, lalu terapkan kamus replace() untuk sinonim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Label ['Jkt', 'Jakarta', 'jakarta ', 'DKI Jakarta'] diseragamkan menjadi satu kategori 'Jakarta', memangkas kategori unik kota dari 4 menjadi 1. Latihan: Mengapa memakai Series.map(kamus) secara ceroboh dapat menciptakan nilai NaN baru secara diam-diam?</p>

  <h4>Batas Cakupan</h4>
  <p>Standarisasi alamat geospasial otomatis berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Mencegah terpecahnya satu kelompok menjadi banyak batang terpisah pada groupby dan grafik.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggambar diagram batang sebelum membersihkan variasi kapitalisasi kategori.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Manipulasi Teks (.str) dan Pengelompokan Nilai</h2></summary>

<p><strong>Catatan:</strong> Bab ini membekali analis dengan operasi string bervektor, regex dasar, serta teknik binning variabel kontinu ke dalam segmen bermakna.</p>

  <details>
  <summary><h3>A. Pembersihan string bervektor dengan aksesor .str</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10A pada Bab 10 (Manipulasi Teks (.str) dan Pengelompokan Nilai) adalah Pembersihan string bervektor dengan aksesor .str.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10A, pembaca mampu menyeragamkan teks di ratusan ribu baris secara efisien tanpa menulis perulangan Python.</p>

  <h4>Poin bahasan</h4>
  <p>.str.strip(), .str.lower(), .str.title(), .str.replace(), .str.split(expand=True), dan penanganan aman terhadap NaN.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aksesor .str menerapkan metode string elemen-demi-elemen sambil meneruskan nilai NaN tanpa melempar AttributeError.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan spasi tepi dan spasi ganda dulu sebelum melakukan pemisahan kolom atau pencocokan kunci kategori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah kolom harga teks 'Rp 1.250.000' menjadi integer 1250000 memakai .str.replace(r'[^0-9]', '', regex=True).astype('int64'). Latihan: Tulis rantai .str untuk memecah kolom 'Kota, Provinsi' menjadi dua kolom terpisah.</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrosesan bahasa alami (NLP) lanjutan tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan kolom kategori yang bersih untuk groupby Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan .str.contains() tanpa parameter na=False sehingga memunculkan galat saat memfilter baris yang memiliki nilai kosong.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Ekstraksi pola menggunakan ekspresi reguler (regex) praktis</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10B pada Bab 10 (Manipulasi Teks (.str) dan Pengelompokan Nilai) adalah Ekstraksi pola menggunakan ekspresi reguler (regex) praktis.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10B, pembaca mampu mengambil kode pos, domain email, atau kode SKU dari kolom teks tidak terstruktur.</p>

  <h4>Poin bahasan</h4>
  <p>.str.extract(pola), .str.findall(), .str.contains(), karakter kelas \d, \w, +, ?, dan parameter raw string r'...'.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Grup penangkap (...) di dalam .str.extract() menentukan substring yang diekstrak menjadi kolom DataFrame baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji pola regex pada 5–10 contoh baris nyata termasuk kasus pinggiran (edge case) sebelum menerapkannya pada seluruh tabel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari teks 'INV-2026-00412 / Cabang BDG', pola r'INV-(\d{4})-(\d+)' mengekstrak tahun '2026' dan nomor urut '00412' ke dua kolom terpisah. Latihan: Tulis regex untuk mengekstrak nama domain dari alamat email sederhana.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas fitur lookbehind kompleks atau parser tata bahasa formal.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemulihan atribut bisnis dari kolom catatan bebas atau deskripsi produk.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memakai awalan raw string r'' sehingga backslash \d ditafsirkan sebagai escape karakter Python.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Diskritisasi dan binning: pd.cut vs pd.qcut</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10C pada Bab 10 (Manipulasi Teks (.str) dan Pengelompokan Nilai) adalah Diskritisasi dan binning: pd.cut vs pd.qcut.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10C, pembaca mampu mengubah variabel kontinu seperti umur atau nilai belanja menjadi kelompok interval yang mudah dibaca.</p>

  <h4>Poin bahasan</h4>
  <p>pd.cut (lebar interval tetap / batas manual) vs pd.qcut (jumlah observasi seimbang per kuantil), serta label berurutan.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pd.cut membagi rentang nilai berdasarkan batas x_0 &lt; x_1 &lt; ... &lt; x_k; pd.qcut membagi berdasarkan persentil sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pd.cut untuk ambang bisnis tetap (mis. kelompok umur 18–24, 25–34), dan pd.qcut untuk membagi pelanggan ke kuartil/desil yang setara jumlahnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membagi 1.000 pelanggan memakai pd.qcut(belanja, q=4, labels=['Q1','Q2','Q3','Q4']) menempatkan sekitar 250 pelanggan di tiap kuartil. Latihan: Kapan pd.qcut gagal dengan ValueError 'Bin edges must be unique'?</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik optimal binning untuk credit scoring tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar segmentasi RFM pada studi kasus Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalahartikan hasil pd.qcut sebagai interval rupiah yang sama lebarnya padahal lebar tiap kuantil berbeda jauh.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>D. Variabel indikator dan encoding cepat untuk EDA</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10D pada Bab 10 (Manipulasi Teks (.str) dan Pengelompokan Nilai) adalah Variabel indikator dan encoding cepat untuk EDA.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10D, pembaca mampu mengubah kolom kategori menjadi kolom biner 0/1 guna memeriksa korelasi atau proporsi kejadian.</p>

  <h4>Poin bahasan</h4>
  <p>pd.get_dummies(drop_first=..., dtype=int), pemetaan biner, dan risiko ledakan dimensi pada kategori berkardinalitas tinggi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebuah kolom kategori dengan K nilai unik menghasilkan K kolom biner (atau K-1 bila drop_first=True).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi get_dummies pada kolom berkardinalitas rendah (mis. K &lt;= 10) saat eksplorasi korelasi agar tabel tetap ringkas dan mudah ditafsirkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kolom metode pembayaran berisi 4 nilai unik (QRIS, Transfer, Kartu, COD) dikonversi menjadi 4 kolom biner sehingga rata-rata tiap kolom langsung menunjukkan pangsa pemakaiannya (mis. QRIS = 0,48 atau 48%). Latihan: Hitung jumlah kolom hasil get_dummies untuk kolom berisi 500 kode kecamatan.</p>

  <h4>Batas Cakupan</h4>
  <p>Pipeline feature encoding scikit-learn untuk pemodelan dibahas di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan perhitungan matriks korelasi antara kategori tertentu dan variabel target numerik.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan get_dummies pada kolom ID pelanggan sehingga menghasilkan puluhan ribu kolom dan menghabiskan RAM.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Pengenalan ringkas fungsi apply, map, dan alternatif vektorisasinya</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 10E pada Bab 10 (Manipulasi Teks (.str) dan Pengelompokan Nilai) adalah Pengenalan ringkas fungsi apply, map, dan alternatif vektorisasinya.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 10E, pembaca mampu menentukan kapan transformasi berbasis fungsi Python diperlukan dan kapan harus diganti operasi bervektor.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan Series.map, DataFrame.apply(axis=0/1), biaya loop interpreter per baris, dan alternatif np.where / .str.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>apply(axis=1) berjalan pada kecepatan loop Python per baris sehingga puluhan kali lebih lambat dibanding ekspresi aritmatika kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Perlakukan apply(axis=1) sebagai pilihan terakhir untuk logika bisnis bercabang rumit yang tidak dapat dinyatakan sebagai kombinasi kolom atau np.select.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung diskon 10% bila qty &gt;= 5 lebih cepat ditulis np.where(df['qty'] &gt;= 5, df['harga']*0.9, df['harga']) daripada df.apply(lambda r: ..., axis=1). Latihan: Sebutkan 2 tanda kode yang menandakan penggunaan apply sebenarnya tidak perlu.</p>

  <h4>Batas Cakupan</h4>
  <p>Kompilasi paralel Pandarallel atau Numba berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga performa pipeline pembersihan saat ukuran tabel bertambah pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai apply(lambda x: x['a'] + x['b'], axis=1) untuk penjumlahan dua kolom sederhana.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://jakevdp.github.io/PythonDataScienceHandbook/">Python Data Science Handbook (Jake VanderPlas)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Agregasi Split-Apply-Combine dan Penggabungan Tabel</h2></summary>

<p><strong>Catatan:</strong> Bab inti rekayasa tabel pandas ini mengupas tuntas mekanisme groupby, agg, transform, filter, serta operasi merge/join/concat yang bebas duplikasi siluman.</p>

  <details>
  <summary><h3>A. Pola split-apply-combine dengan groupby dan named aggregation</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11A pada Bab 11 (Agregasi Split-Apply-Combine dan Penggabungan Tabel) adalah Pola split-apply-combine dengan groupby dan named aggregation.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11A, pembaca mampu meringkas data menurut satu atau beberapa dimensi kategori menggunakan sintaks agregasi bernama yang jelas.</p>

  <h4>Poin bahasan</h4>
  <p>df.groupby(..., observed=True), .agg(nama_baru=('kolom', 'fungsi')), dan perbedaan as_index=True vs False.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Split memecah tabel menurut kunci unik, Apply menghitung fungsi per kelompok, dan Combine merakit tabel hasil ringkasan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan named aggregation agar nama kolom hasil langsung deskriptif tanpa MultiIndex kolom berlapis; sertakan observed=True bila mengelompokkan kolom bertipe category.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: df.groupby('cabang', as_index=False).agg(total_omzet=('omzet','sum'), jumlah_trx=('order_id','nunique'), rata_omzet=('omzet','mean')) menghasilkan tabel ringkas 1 baris per cabang. Latihan: Mengapa count('kolom') bisa berbeda nilainya dengan size()?</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi jendela SQL OVER/PARTITION dibahas di rumpun basis data.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi mesin utama pembuatan tabel ringkasan bisnis pada Bab 16–17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kolom yang tidak dikelompokkan dalam ringkasan lalu lupa bahwa nilai NaN dikecualikan secara diam-diam oleh groupby().</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Transformasi per kelompok dengan transform() vs agg()</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11B pada Bab 11 (Agregasi Split-Apply-Combine dan Penggabungan Tabel) adalah Transformasi per kelompok dengan transform() vs agg().</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11B, pembaca mampu menempelkan hasil perhitungan tingkat kelompok kembali ke setiap baris asli tanpa menyusutkan jumlah baris.</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan bentuk keluaran agg (1 baris per grup) vs transform (N baris persis seperti tabel asal), serta kegunaannya untuk pangsa dan imputasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika df memiliki N baris, df.groupby(k)[v].transform('sum') selalu menghasilkan Series sepanjang N yang sejajar baris-demi-baris dengan df.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan transform() untuk menghitung kontribusi persen terhadap total cabang, selisih dari rata-rata kelompok, atau imputasi median per kategori.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk menghitung pangsa penjualan tiap produk terhadap kategorinya, tulis df['pangsa'] = df['omzet'] / df.groupby('kategori')['omzet'].transform('sum'). Pada kategori bernilai total Rp10 juta, produk Rp2,5 juta bernilai 0,25. Latihan: Tulis ekspresi transform untuk menghitung z-score harga produk di dalam masing-masing kategori.</p>

  <h4>Batas Cakupan</h4>
  <p>Fungsi window bergulir berbasis waktu dibahas di Bab 12.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk imputasi grup (Bab 9) dan deteksi anomali lokal per cabang.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mengembalikan nilai skalar hasil agg() langsung ke kolom DataFrame asal sehingga menghasilkan mayoritas NaN.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Menyaring kelompok secara utuh dengan groupby().filter()</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11C pada Bab 11 (Agregasi Split-Apply-Combine dan Penggabungan Tabel) adalah Menyaring kelompok secara utuh dengan groupby().filter().</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11C, pembaca mampu membuang seluruh kelompok yang tidak memenuhi syarat ukuran sampel atau ambang aktivitas.</p>

  <h4>Poin bahasan</h4>
  <p>Predikat boolean per grup, pengembalian DataFrame asli untuk grup yang lolos, dan penentuan ukuran sampel minimum.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>df.groupby('kota').filter(lambda g: len(g) &gt;= 30) mempertahankan semua baris milik kota yang memiliki minimal 30 observasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Saring grup terlalu kecil sebelum membandingkan metrik persentase antar cabang agar angka ekstrem dari sampel 2–3 baris tidak menyesatkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 40 toko, 7 toko baru hanya memiliki kurang dari 10 transaksi. Menyaring dengan filter(lambda g: len(g) &gt;= 10) menyisakan 33 toko mapan agar perbandingan rata-rata omzet adil. Latihan: Tuliskan alternatif filter jumlah baris per grup menggunakan transform('size') &gt;= 10.</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian signifikansi sampel kecil dibahas di Buku 19 dan Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keandalan grafik perbandingan segmen pada Bab 14–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyaring baris secara individu alih-alih kelompok ketika tujuan analisis adalah mengecualikan kelompok bervolume rendah.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Menggabungkan tabel relasional dengan pd.merge()</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11D pada Bab 11 (Agregasi Split-Apply-Combine dan Penggabungan Tabel) adalah Menggabungkan tabel relasional dengan pd.merge().</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11D, pembaca mampu memadukan dua tabel berdasarkan kunci bersama sambil mengontrol jenis join dan mencegah ledakan baris.</p>

  <h4>Poin bahasan</h4>
  <p>how='inner'|'left'|'right'|'outer', argumen on vs left_on/right_on, indicator=True, suffixes, dan parameter validate.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada relasi 1-ke-banyak (1:m), left merge mempertahankan jumlah baris tabel kiri; pada relasi banyak-ke-banyak (m:m) yang tak disengaja, jumlah baris meledak menjadi hasil kali kartu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu sertakan validate='one_to_one' atau 'many_to_one' dan cetak df_hasil.shape sebelum-sesudah merge untuk menangkap duplikasi kunci seketika.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggabungkan tabel 1.000 transaksi (kiri) dengan tabel master 50 produk (kanan) seharusnya menghasilkan tepat 1.000 baris. Jika hasilnya 1.045 baris, berarti ada duplikat kode produk di tabel kanan. Latihan: Apa kegunaan menambahkan indicator=True saat menjalankan outer merge?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi hash join dan nested loop join di mesin SQL berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tahap krusial dalam menyatukan tabel transaksi, pelanggan, dan produk pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan merge tanpa memeriksa apakah kunci memiliki tipe data identik (mis. int vs str) atau spasi tersembunyi.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>E. Menumpuk dan menyelaraskan tabel dengan pd.concat()</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11E pada Bab 11 (Agregasi Split-Apply-Combine dan Penggabungan Tabel) adalah Menumpuk dan menyelaraskan tabel dengan pd.concat().</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11E, pembaca mampu menggabungkan banyak berkas bulanan yang berskema sama secara vertikal maupun menyandingkan tabel secara horizontal.</p>

  <h4>Poin bahasan</h4>
  <p>axis=0 (vertikal) vs axis=1 (horizontal), ignore_index=True, join='outer'|'inner', dan argumen keys untuk penanda asal berkas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pd.concat([jan, feb, mar], ignore_index=True) menumpuk tiga tabel baris demi baris dan mereset indeks menjadi 0..N-1.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan daftar nama kolom seluruh tabel seragam sebelum concat(axis=0); gunakan dict atau keys=[...] bila butuh mengetahui dari berkas mana tiap baris berasal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menumpuk 12 berkas CSV bulanan berisi rata-rata 5.000 baris per bulan menghasilkan DataFrame tahunan 60.000 baris yang rapi setelah ignore_index=True. Latihan: Apa yang terjadi pada kolom 'promo' jika hanya berkas Desember yang memilikinya saat concat dengan join='outer'?</p>

  <h4>Batas Cakupan</h4>
  <p>Operasi UNION ALL berbasis SQL dibahas di rumpun basis data.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama glob untuk merakit dataset multi-periode.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan ignore_index=True sehingga indeks 0, 1, 2 muncul 12 kali dan mengacaukan operasi .loc.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kehilangan baris dan rekonsiliasi pasca-merge</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 11F pada Bab 11 (Agregasi Split-Apply-Combine dan Penggabungan Tabel) adalah Memeriksa kehilangan baris dan rekonsiliasi pasca-merge.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 11F, pembaca mampu membangun kebiasaan audit wajib setelah setiap penggabungan tabel untuk menjaga keakuratan angka bisnis.</p>

  <h4>Poin bahasan</h4>
  <p>Pengecekan baris tidak cocok (_merge == 'left_only'), rekonsiliasi total uang sebelum-sesudah merge, dan pelaporan tingkat kecocokan kunci.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kecocokan kunci = jumlah baris 'both' / total baris tabel kiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan tiga asersi singkat pasca-merge: cek total baris, cek total nilai numerik utama (sum), dan hitung proporsi baris tidak berpasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah left merge 10.000 pesanan dengan tabel pelanggan, nilai indicator menunjukkan 9.850 'both' dan 150 'left_only' (1,5% transaksi tamu tanpa akun). Nilai omzet tetap sama persis Rp1,25 miliar. Latihan: Mengapa membandingkan total omzet sebelum dan sesudah inner merge penting untuk menghindari bias laporan?</p>

  <h4>Batas Cakupan</h4>
  <p>Audit lineage pipeline terdistribusi dibahas di rumpun rekayasa data.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keandalan penggabungan sebelum menyimpulkan analisis di Bab 17–18.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyajikan laporan dari hasil inner merge tanpa sadar telah membuang 15% transaksi yang ID pelanggannya belum terdaftar.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Membentuk Ulang Tabel dan Analisis Deret Waktu</h2></summary>

<p><strong>Catatan:</strong> Bab ini memandu transformasi bentuk tabel (pivot/melt), manajemen indeks hierarkis, serta operasi penanggalan dan jendela waktu di pandas.</p>

  <details>
  <summary><h3>A. Mengubah bentuk tabel: pivot, pivot_table, dan melt</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12A pada Bab 12 (Membentuk Ulang Tabel dan Analisis Deret Waktu) adalah Mengubah bentuk tabel: pivot, pivot_table, dan melt.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12A, pembaca mampu berpindah secara mulus antara format lebar (laporan baca manusia) dan format panjang (siap plot dan agregasi).</p>

  <h4>Poin bahasan</h4>
  <p>Perbedaan pivot (wajib pasangan indeks-kolom unik) vs pivot_table (mendukung agregasi aggfunc), serta pd.melt() untuk memutar balik ke format rapi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>pivot_table(index=r, columns=c, values=v, aggfunc='sum', fill_value=0) meringkas data ke kisi 2D.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan tabel kerja dalam format panjang (tidy) memakai melt() untuk plotting seaborn, dan cetak pivot_table() hanya untuk sajian ringkasan akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel transaksi 2.400 baris diringkas menjadi pivot_table omzet bulanan (12 kolom) x 5 wilayah (5 baris) dengan total margin margins=True. Latihan: Mengapa df.pivot() melempar ValueError 'Index contains duplicate entries' pada data transaksi harian mentah?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pivot dinamis di BI tools seperti Tableau atau Looker.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan data untuk heatmap Bab 15 dan laporan ringkasan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan hasil pivot_table yang berisi banyak NaN tanpa mengisi 0 ketika memang tidak ada transaksi pada kombinasi tersebut.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. MultiIndex hierarkis, stack, dan unstack</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12B pada Bab 12 (Membentuk Ulang Tabel dan Analisis Deret Waktu) adalah MultiIndex hierarkis, stack, dan unstack.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12B, pembaca mampu membaca, mengakses, dan meratakan tabel dengan indeks baris atau kolom bertingkat dua atau lebih.</p>

  <h4>Poin bahasan</h4>
  <p>Atribut levels, akses .loc[(lvl1, lvl2)], swaplevel(), stack(), unstack(), dan meratakan kolom hasil groupby ganda.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>unstack() memutar level indeks baris terdalam menjadi label kolom; stack() melakukan kebalikannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah selesai melakukan agregasi bertingkat, pertimbangkan meratakan kembali indeks dengan reset_index() agar kolom kembali datar dan mudah dipakai di seaborn.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Series berindeks ganda (tahun, kuartal) berisi 12 baris diputar dengan .unstack() menjadi tabel 3 tahun x 4 kuartal yang mudah dibandingkan antar tahun. Latihan: Apa kegunaan metode .xs('Q4', level='kuartal') pada MultiIndex?</p>

  <h4>Batas Cakupan</h4>
  <p>Representasi kubus OLAP multidimensi berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan keluaran agregasi multi-kunci Bab 11 ke visualisasi tabel panas.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kolom MultiIndex ganda tanpa meratakannya sehingga sintaks plot df['omzet'] gagal menemukan kolom.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Parsing tanggal, DatetimeIndex, dan ekstraksi komponen waktu (.dt)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12C pada Bab 12 (Membentuk Ulang Tabel dan Analisis Deret Waktu) adalah Parsing tanggal, DatetimeIndex, dan ekstraksi komponen waktu (.dt).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12C, pembaca mampu mengubah kolom teks tanggal menjadi tipe datetime64 yang sah beserta manajemen zona waktu dasar.</p>

  <h4>Poin bahasan</h4>
  <p>pd.to_datetime(format=..., errors='coerce'), aksesor .dt (year, month, day_name, quarter, is_weekend), dan tz_localize/tz_convert.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>errors='coerce' mengubah string tanggal rusak (mis. '31-02-2026') menjadi NaT agar terdeteksi alih-alih menghentikan skrip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan format tanggal eksplisit (mis. '%d/%m/%Y') bila berhadapan dengan format lokal Indonesia agar tidak tertukar antara hari dan bulan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tanggal '04/07/2026' dapat terbaca 7 April atau 4 Juli bila format tidak ditetapkan. Menulis format='%d/%m/%Y' memastikan nilainya 4 Juli 2026. Latihan: Sebutkan jumlah baris NaT yang harus diaudit sesudah menjalankan pd.to_datetime(..., errors='coerce').</p>

  <h4>Batas Cakupan</h4>
  <p>Teori deret waktu lanjutan seperti ARIMA/SARIMA tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat utama resampling dan analisis tren di subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan kolom tanggal bertipe object string sehingga pengurutan menempatkan '10/01/2026' di depan '2/01/2026'.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>D. Resampling frekuensi dan perhitungan pertumbuhan (shift, pct_change)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12D pada Bab 12 (Membentuk Ulang Tabel dan Analisis Deret Waktu) adalah Resampling frekuensi dan perhitungan pertumbuhan (shift, pct_change).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12D, pembaca mampu mengubah granulitas waktu harian menjadi mingguan atau bulanan serta mengukur laju perubahan antar periode.</p>

  <h4>Poin bahasan</h4>
  <p>resample('ME'), resample('W-MON'), offset alias modern, diff(), shift(k), dan pct_change().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertumbuhan periode ke periode: pct_change() = (x_t - x_{t-1}) / x_{t-1}.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan DataFrame berdasarkan kolom tanggal terlebih dahulu sebelum memanggil shift() atau pct_change(), dan periksa periode parsial di awal/akhir data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika omzet Januari Rp200 juta dan Februari Rp240 juta, pct_change() menghasilkan +0,20 (+20%). Latihan: Bagaimana cara menghitung pertumbuhan tahunan (YoY) pada data bulanan menggunakan shift()?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dekomposisi musiman STL atau peramalan deret waktu.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tulang punggung visualisasi garis tren pada Bab 14–16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memanggil pct_change() pada data yang masih terurut terbalik (terbaru di atas) sehingga arah pertumbuhan berbalik tanda.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Jendela bergerak (rolling) dan akumulasi (expanding, ewm)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 12E pada Bab 12 (Membentuk Ulang Tabel dan Analisis Deret Waktu) adalah Jendela bergerak (rolling) dan akumulasi (expanding, ewm).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 12E, pembaca mampu meratakan derau harian memakai rata-rata bergerak dan menghitung metrik kumulatif sepanjang waktu.</p>

  <h4>Poin bahasan</h4>
  <p>rolling(window=7, min_periods=1), expanding().sum(), serta pemahaman awal rata-rata tertimbang eksponensial ewm().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rata-rata bergerak k-hari pada waktu t merata-ratakan nilai dari t-k+1 hingga t.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jendela kelipatan 7 untuk data harian agar menghilangkan siklus akhir pekan; gunakan min_periods sesuai toleransi terhadap celah awal deret.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada deret trafik harian 8 hari [100, 120, 110, 130, 120, 200, 220, 105] dengan lonjakan akhir pekan, nilai rolling(7).mean() pada hari ke-7 adalah 1.000/7 ≈ 142,9, dan hari ke-8 adalah 1.005/7 ≈ 143,6. Latihan: Jelaskan perbedaan output antara rolling(7).mean() dengan min_periods=7 dan min_periods=1 pada 6 hari pertama.</p>

  <h4>Batas Cakupan</h4>
  <p>Model filter Kalman dan smoothing sinyal lanjutan tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperjelas narasi tren pada grafik deret waktu di Bab 14 dan studi kasus Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rolling(7) pada data yang memiliki hari kosong (missing date) sehingga jendela 7 baris sebenarnya mencakup 12 hari kalender.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Efisiensi Kinerja, Pengujian Kualitas, dan Skalabilitas Lokal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan cara mengukur bottleneck kode EDA, menjaga kualitas data secara otomatis, dan bekerja nyaman pada ratusan ribu hingga jutaan baris di laptop.</p>

  <details>
  <summary><h3>A. Pengukuran waktu eksekusi dan identifikasi bottleneck</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13A pada Bab 13 (Efisiensi Kinerja, Pengujian Kualitas, dan Skalabilitas Lokal) adalah Pengukuran waktu eksekusi dan identifikasi bottleneck.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13A, pembaca mampu mengukur durasi setiap tahap transformasi secara objektif sebelum mengoptimalkan kode.</p>

  <h4>Poin bahasan</h4>
  <p>time.perf_counter(), %timeit di notebook, memisahkan waktu I/O baca berkas dari waktu komputasi RAM.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan praktis: ukur dulu (baseline), temukan tahap penyita waktu terbesar, baru lakukan perbaikan terarah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Catat durasi baca berkas, pembersihan, agregasi, dan plotting dalam detik agar dampak optimasi terlihat terukur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di luar efisiensi I/O (lihat Bab 6C), profiling komputasi pada 500.000 baris menunjukkan perhitungan margin lewat df.apply(axis=1) memakan 6,4 detik sedangkan operasi kolom vektorisasi hanya 4 milidetik (lebih dari 1.500x lebih cepat). Latihan: Mengapa %timeit lebih akurat daripada satu kali pengukuran time.perf_counter() untuk operasi mikrodetik?</p>

  <h4>Batas Cakupan</h4>
  <p>Profiling tingkat instruksi C atau flamegraph sistem tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan keputusan teknis antara memakai NumPy, pandas vektorisasi, atau chunking.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu mengoptimalkan baris kode yang hanya menyumbang 1% dari total durasi eksekusi.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>B. Strategi vektorisasi lanjutan dan eval() pada pandas</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13B pada Bab 13 (Efisiensi Kinerja, Pengujian Kualitas, dan Skalabilitas Lokal) adalah Strategi vektorisasi lanjutan dan eval() pada pandas.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13B, pembaca mampu mempercepat perhitungan aritmatika besar menggunakan kolom NumPy dan ekspresi pd.eval().</p>

  <h4>Poin bahasan</h4>
  <p>Akses .to_numpy() untuk perhitungan padat, pd.eval() untuk mengurangi alokasi array perantara, dan hindari iterrows().</p>

  <h4>Definisi &amp; notasi</h4>
  <p>iterrows() membungkus setiap baris menjadi objek Series baru berulang kali sehingga ratusan kali lebih lambat dibanding operasi kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti iterrows() dengan operasi kolom, np.where/np.select, atau penggabungan merge; uji pd.eval() untuk ekspresi multi-kolom pada tabel &gt; 100.000 baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel 500.000 baris, perhitungan margin = (harga - biaya) / harga berjalan sekitar puluhan milidetik secara vektorisasi dibandingkan belasan detik dengan iterrows(). Latihan: Mengapa itertuples() masih jauh lebih cepat daripada iterrows() ketika iterasi tidak terhindarkan?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kompilasi ekstensi Rust atau C++.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan pola transformasi dari Bab 4 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mempertahankan loop iterrows() dari prototipe awal pada dataset produksi yang ukurannya naik seratus kali lipat.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Penulisan assertion dan pemeriksaan kualitas data otomatis</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13C pada Bab 13 (Efisiensi Kinerja, Pengujian Kualitas, dan Skalabilitas Lokal) adalah Penulisan assertion dan pemeriksaan kualitas data otomatis.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13C, pembaca mampu membangun gerbang validasi sederhana di dalam skrip EDA agar cacat data terdeteksi lebih awal.</p>

  <h4>Poin bahasan</h4>
  <p>Pernyataan assert untuk rentang nilai, keunikan kunci primer, proporsi null maksimal, dan skema kolom wajib.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Contoh aturan: assert df['order_id'].is_unique and (df['qty'] &gt; 0).all().</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan pemeriksaan ke dalam satu fungsi cek_kualitas(df) dan jalankan segera setelah pembacaan serta sebelum menyimpan dataset bersih.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan assert df['tanggal'].notna().mean() &gt;= 0.99 langsung menghentikan pipeline ketika berkas ekspor baru mengubah format tanggal secara diam-diam. Latihan: Tulis 4 aturan assertion untuk tabel transaksi e-commerce.</p>

  <h4>Batas Cakupan</h4>
  <p>Kerangka pengujian terpadu seperti Great Expectations dibahas di rumpun rekayasa data.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin data yang masuk ke grafik Bab 14–16 bebas anomali senyap.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan inspeksi visual manual semata sehingga perubahan skema pada pembaruan data bulanan lolos tak terdeteksi.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Strategi manajemen memori dan pencegahan salinan berlebihan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13D pada Bab 13 (Efisiensi Kinerja, Pengujian Kualitas, dan Skalabilitas Lokal) adalah Strategi manajemen memori dan pencegahan salinan berlebihan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13D, pembaca mampu menekan pemakaian RAM puncak selama rantai transformasi agar notebook tetap responsif.</p>

  <h4>Poin bahasan</h4>
  <p>Membuang kolom tak terpakai lebih awal, menghapus objek antara (del), gc.collect(), dan efek downcast.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsumsi RAM puncak sering mencapai 2–3 kali ukuran DataFrame asal selama operasi merge atau pengurutan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Baca hanya kolom relevan via usecols, ubah kolom teks berulang ke category, lalu simpan hasil antara ke Parquet sebelum langkah berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah optimasi tipe awal di Bab 6E, saat menggabungkan dua tabel 1 juta baris melalui merge() diikuti sort_values(), puncak RAM dapat melonjak 2,5x lipat bila tabel perantara tetap ditahan di variabel terpisah. Menghapus salinan lama dengan del dan memanggil gc.collect() menjaga pemakaian puncak tetap terkendali. Latihan: Jelaskan mengapa merangkai transformasi via pipe() mengurangi risiko penumpukan objek DataFrame perantara dibanding membuat df1..df5.</p>

  <h4>Batas Cakupan</h4>
  <p>Manajemen memori terdistribusi lintas node berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas teknik Bab 6 ke skenario pengerjaan proyek penuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpan salinan df_temp1 sampai df_temp10 tetap hidup di memori notebook sambil mengeluhkan laptop lambat.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Mengetahui kapan harus beralih dari pandas ke alat lain</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 13E pada Bab 13 (Efisiensi Kinerja, Pengujian Kualitas, dan Skalabilitas Lokal) adalah Mengetahui kapan harus beralih dari pandas ke alat lain.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 13E, pembaca mampu mengenali batas praktis pandas lokal agar analis tahu kapan SQL, DuckDB, Polars, atau Spark lebih sesuai.</p>

  <h4>Poin bahasan</h4>
  <p>Heuristik rasio ukuran berkas terhadap RAM (aturan 3x–5x), kebutuhan pemrosesan berjuta-juta baris per menit, dan keunggulan SQL untuk filter awal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika ukuran berkas mentah melampaui sepertiga RAM tersedia, komputasi di memori penuh pandas rentan melambat atau gagal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Dorong filter dan agregasi awal ke SQL/DuckDB bila data tersimpan di gudang data, lalu tarik tabel hasil ringkas ke pandas untuk EDA dan visualisasi tajam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alih-alih menarik 80 juta baris log klik ke laptop untuk di-groupby, jalankan agregasi harian di SQL menghasilkan 730 baris lalu eksplorasi pola musiman di pandas. Latihan: Sebutkan 2 tanda teknis bahwa sebuah pekerjaan pandas sudah saatnya memindahkan agregasi awalnya ke basis data.</p>

  <h4>Batas Cakupan</h4>
  <p>Tutorial mendalam Spark, Polars, dan DuckDB dibahas di rumpun rekayasa data.</p>

  <h4>Keterkaitan</h4>
  <p>Memberi perspektif realistis saat mengakhiri alur komputasi sebelum masuk ke visualisasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan pandas memuat data puluhan gigabyte secara lokal padahal sumber aslinya sudah berada di server SQL.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Visualisasi Dasar dengan Matplotlib (API Berorientasi Objek)</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengajarkan arsitektur Figure dan Axes di Matplotlib agar setiap grafik mudah dikustomisasi, rapi, dan siap diterbitkan dalam laporan.</p>

  <details>
  <summary><h3>A. Arsitektur Figure, Axes, dan keunggulan antarmuka OOP</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14A pada Bab 14 (Visualisasi Dasar dengan Matplotlib (API Berorientasi Objek)) adalah Arsitektur Figure, Axes, dan keunggulan antarmuka OOP.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14A, pembaca mampu membedakan antarmuka negara pyplot (plt.plot) dari antarmuka berorientasi objek (fig, ax = plt.subplots()).</p>

  <h4>Poin bahasan</h4>
  <p>Hierarki Figure (kanvas), Axes (area plot tunggal), Axis (sumbu x/y), Artists, dan penataan banyak panel.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu objek Figure dapat menampung satu atau banyak objek Axes independen dalam kisi baris x kolom.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu mulai grafik dengan fig, ax = plt.subplots(figsize=(w, h)) dan panggil metode langsung pada ax (ax.set_title, ax.set_xlabel) agar mudah diubah menjadi multi-panel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuat kisi 2 baris x 2 kolom dengan fig, axes = plt.subplots(2, 2, figsize=(10, 7), constrained_layout=True) mencegah label sumbu antar panel saling menumpuk. Latihan: Mengapa metode ax.set_title() lebih disukai dibanding plt.title() pada grafik multi-panel?</p>

  <h4>Batas Cakupan</h4>
  <p>Animasi interaktif dan backend GUI desktop tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi kustomisasi bagi seluruh grafik seaborn pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur panggilan plt.* dan ax.* secara acak sehingga perubahan label jatuh pada panel yang keliru.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Grafik garis, batang, dan batang horizontal untuk perbandingan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14B pada Bab 14 (Visualisasi Dasar dengan Matplotlib (API Berorientasi Objek)) adalah Grafik garis, batang, dan batang horizontal untuk perbandingan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14B, pembaca mampu memilih dan menyusun grafik dasar guna menampilkan tren waktu dan peringkat kategori secara jujur.</p>

  <h4>Poin bahasan</h4>
  <p>ax.plot() untuk deret waktu, ax.bar() vs ax.barh() untuk kategori berlabel panjang, serta kewajiban sumbu y mulai dari nol pada diagram batang.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada diagram batang, panjang batang merepresentasikan nilai; memotong sumbu y di atas nol mendistorsi perbandingan rasio secara visual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan barh() terurut untuk kategori lebih dari 5 item agar teks terbaca horizontal tanpa diputar miring; tambahkan label nilai bila jumlah batang ringkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan omzet 6 cabang dari Rp92 juta hingga Rp105 juta dengan sumbu y dimulai dari Rp90 juta membuat perbedaan 14,1% (Rp105 juta vs Rp92 juta) tampak 7,5 kali lipat (650% lebih tinggi) karena tinggi batang di atas Rp90 juta adalah 15 vs 2. Memulai dari 0 menjaga kejujuran skala. Latihan: Kapan grafik garis boleh tidak dimulai dari nol?</p>

  <h4>Batas Cakupan</h4>
  <p>Dashboard interaktif web dibahas di Buku 24–26.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi blok bangunan utama visualisasi univariat dan tren pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai diagram lingkaran (pie chart) untuk membandingkan 10 kategori yang nilainya hampir sama.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Histogram dan scatter plot untuk melihat sebaran serta hubungan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14C pada Bab 14 (Visualisasi Dasar dengan Matplotlib (API Berorientasi Objek)) adalah Histogram dan scatter plot untuk melihat sebaran serta hubungan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14C, pembaca mampu mengungkap bentuk distribusi satu variabel dan pola pasangan dua variabel numerik.</p>

  <h4>Poin bahasan</h4>
  <p>ax.hist(bins=...), pemilihan jumlah bin, ax.scatter(alpha=..., s=...), dan penanganan overplotting pada ribuan titik.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter alpha dalam [0, 1] mengatur transparansi titik sehingga area padat tampil lebih gelap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Uji minimal 2 ukuran bin berbeda (mis. bins=20 dan bins=50) saat memeriksa histogram agar puncak sempit atau celah tidak tersembunyi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Scatter plot 20.000 titik pelanggan tanpa transparansi membentuk gumpalan hitam pekat; menurunkan alpha=0.15 dan ukuran s=10 langsung memperlihatkan dua klaster padat yang berbeda. Latihan: Mengapa satu ukuran bin saja dapat menyembunyikan distribusi bimodal?</p>

  <h4>Batas Cakupan</h4>
  <p>Plot kepadatan heksagonal dan KDE lanjutan dibahas di Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi visual bagi korelasi dan skewness dari Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Menafsirkan histogram yang terlalu sedikit binnya (mis. bins=4) sebagai distribusi seragam.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>D. Kustomisasi warna, tipografi, anotasi, dan skala log</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14D pada Bab 14 (Visualisasi Dasar dengan Matplotlib (API Berorientasi Objek)) adalah Kustomisasi warna, tipografi, anotasi, dan skala log.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14D, pembaca mampu meningkatkan kejelasan pesan grafik lewat hirarki visual, penandaan titik penting, dan format angka lokal.</p>

  <h4>Poin bahasan</h4>
  <p>Anotasi ax.annotate(), ax.axvline()/axhline() untuk garis referensi, FuncFormatter untuk satuan Rupiah/persen, dan set_yscale('log').</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Palet warna aman buta warna (mis. Viridis, Okabe-Ito) memastikan kategori tetap terbedakan bagi seluruh pembaca.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sorot satu seri utama dengan warna kontras dan redam seri pembanding ke abu-abu netral; tulis judul yang memuat temuan utama, bukan sekadar 'Grafik Penjualan'.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan garis putus-putus ax.axhline(target, linestyle='--') dan satu anotasi 'Lonjakan Harbolnas 12.12' membuat grafik tren bulanan terbaca dalam 3 detik. Latihan: Sebutkan 2 kasus data bisnis di mana sumbu skala logaritmik jauh lebih informatif daripada skala linear.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain infografis cetak dan tata letak Adobe Illustrator tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Mempersiapkan visual yang siap masuk ke laporan presentasi Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memenuhi grafik dengan warna pelangi mencolok, garis kisi tebal, dan legenda yang menutupi titik data.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Menyimpan grafik tajam untuk laporan dan presentasi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 14E pada Bab 14 (Visualisasi Dasar dengan Matplotlib (API Berorientasi Objek)) adalah Menyimpan grafik tajam untuk laporan dan presentasi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 14E, pembaca mampu mengekspor gambar dengan resolusi, rasio aspek, dan margin rapi tanpa terpotong.</p>

  <h4>Poin bahasan</h4>
  <p>fig.savefig(path, dpi=300, bbox_inches='tight'), perbedaan raster PNG vs vektor SVG/PDF, dan ukuran kanvas proporsional.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi 300 DPI pada lebar 6 inci menghasilkan gambar selebar 1.800 piksel yang tajam untuk cetak maupun slide.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu simpan dengan bbox_inches='tight' dan periksa langsung berkas gambar hasil ekspor sebelum memasukkannya ke laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menyimpan diagram tren sebagai 'tren_omzet.png' dengan dpi=300 dan transparent=False memastikan latar putih bersih saat ditempel di dokumen gelap maupun terang. Latihan: Kapan format SVG lebih unggul daripada PNG untuk publikasi web atau artikel teknis?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan PDF otomatis banyak halaman.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup siklus pembuatan grafik individual sebelum beralih ke seaborn.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil tangkapan layar grafik kecil di notebook sehingga tulisan sumbu tampak buram saat diperbesar.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Visualisasi Statistik Tingkat Tinggi dengan seaborn</h2></summary>

<p><strong>Catatan:</strong> Bab ini memanfaatkan kekuatan seaborn di atas data rapi pandas untuk menggali distribusi, hubungan kategori, matriks korelasi, dan kisi multi-panel dengan kode ringkas.</p>

  <details>
  <summary><h3>A. Filosofi data rapi dan antarmuka axes-level vs figure-level</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15A pada Bab 15 (Visualisasi Statistik Tingkat Tinggi dengan seaborn) adalah Filosofi data rapi dan antarmuka axes-level vs figure-level.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15A, pembaca mampu memahami perbedaan fungsi axes-level (histplot, boxplot) dari fungsi figure-level (displot, relplot, catplot).</p>

  <h4>Poin bahasan</h4>
  <p>Pemetaan x, y, hue, style, size ke nama kolom DataFrame; kembalian objek Axes vs FacetGrid.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi axes-level menerima argumen ax=... untuk ditempatkan di grid plt.subplots(); fungsi figure-level membuat Figure dan grid sendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi axes-level ketika ingin menyatukan beberapa jenis grafik berbeda dalam satu kanvas, dan figure-level saat butuh pemecahan panel otomatis berdasarkan col/row.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: sns.scatterplot(data=df, x='usia', y='belanja', hue='segmen', ax=ax) memetakan tiga variabel sekaligus dan tetap kompatibel penuh dengan kustomisasi ax.set_title(). Latihan: Mengapa passing parameter ax= pada sns.relplot() memunculkan peringatan atau diabaikan?</p>

  <h4>Batas Cakupan</h4>
  <p>Antarmuka baru seaborn.objects yang masih berkembang dibahas sangat ringkas sebagai wawasan.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan langsung konsep data rapi Bab 1 ke eksplorasi visual cepat.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim tabel format lebar hasil pivot mentah ke fungsi relplot/catplot sehingga sulit memetakan kategori hue.</p>

  <p><strong>Sumber:</strong> <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>B. Membandingkan distribusi: histplot, kdeplot, boxplot, dan violinplot</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15B pada Bab 15 (Visualisasi Statistik Tingkat Tinggi dengan seaborn) adalah Membandingkan distribusi: histplot, kdeplot, boxplot, dan violinplot.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15B, pembaca mampu memilih representasi distribusi yang tepat untuk melihat pemusatan, sebaran, ekor, dan multimodality.</p>

  <h4>Poin bahasan</h4>
  <p>Perbandingan kekuatan boxplot (ringkas kuartil/outlier, menyembunyikan dua puncak) vs violinplot (menampakkan kepadatan) vs histplot/ecdfplot.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi ECDF menampilkan proporsi kumulatif data &lt;= x secara eksak tanpa memerlukan pilihan bin atau bandwidth KDE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Pasangkan boxplot dengan stripplot atau gunakan violinplot ketika mencurigai sebaran memiliki dua kelompok tersembunyi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua kota sama-sama memiliki median waktu kirim 3 hari pada boxplot, namun violinplot memperlihatkan kota A terkonsentrasi di 3 hari sedangkan kota B terbelah di 1 hari dan 5 hari. Latihan: Kapan grafik KDE bisa menyesatkan pada dataset berukuran kecil (N &lt; 30)?</p>

  <h4>Batas Cakupan</h4>
  <p>Estimasi kepadatan kernel parametrik non-visual tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memperkaya pemeriksaan outlier dan skewness dari Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan barplot rata-rata untuk membandingkan distribusi miring tanpa memperlihatkan sebaran atau jumlah observasi.</p>

  <p><strong>Sumber:</strong> <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a>; <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Hubungan multivariat: scatterplot, regplot, dan pairplot</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15C pada Bab 15 (Visualisasi Statistik Tingkat Tinggi dengan seaborn) adalah Hubungan multivariat: scatterplot, regplot, dan pairplot.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15C, pembaca mampu mengeksplorasi hubungan antar beberapa variabel numerik secara serentak.</p>

  <h4>Poin bahasan</h4>
  <p>sns.scatterplot dengan hue/style/size, sns.regplot/lmplot untuk garis tren linear cepat, dan sns.pairplot(corner=True).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>corner=True pada pairplot menyembunyikan segitiga duplikat sehingga menghemat separuh ruang gambar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi pairplot pada 4–6 variabel numerik inti agar setiap panel tetap cukup besar dan waktu render cepat; gunakan sampling jika N &gt; 10.000.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada dataset 5 kolom fitur pelanggan, sns.pairplot(df[kol].sample(1000), hue='churn', corner=True) segera mengungkap pasangan kolom mana yang memisahkan pelanggan bertahan dan berhenti. Latihan: Apa tanda visual pada regplot yang menunjukkan model garis lurus tidak cocok?</p>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan regresi berganda, residual, dan regularisasi dibahas penuh di Buku 20.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat penyaringan fitur awal sebelum pemodelan.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pairplot pada 20 kolom sekaligus sehingga menghasilkan 400 grafik mikroskopis tak terbaca.</p>

  <p><strong>Sumber:</strong> <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>D. Matriks korelasi dan heatmap yang bersih</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15D pada Bab 15 (Visualisasi Statistik Tingkat Tinggi dengan seaborn) adalah Matriks korelasi dan heatmap yang bersih.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15D, pembaca mampu menyajikan pola asosiasi dan tabel silang 2D dalam format warna yang mudah dipindai.</p>

  <h4>Poin bahasan</h4>
  <p>sns.heatmap(corr, annot=True, fmt='.2f', cmap='coolwarm', center=0, mask=triu), dan pemilihan palet diverging vs sequential.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Palet diverging dengan center=0 menandai korelasi nol sebagai warna netral, positif dan negatif dengan dua rona kontras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan topeng segitiga atas np.triu() pada matriks korelasi simetris agar setiap angka hanya ditampilkan sekali; pakai palet sequential untuk tabel hitungan positif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada matriks korelasi 8 x 8 (64 sel), menerapkan mask segitiga atas dan menghapus diagonal menyisakan hanya 28 pasangan unik yang jauh lebih bersih dibaca. Latihan: Mengapa memakai palet pelangi untuk heatmap omzet dapat menipu pembaca?</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis klaster hierarkis clustermap dibahas sebagai opsi eksplorasi lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan secara visual temuan korelasi Bab 8 dan tabel pivot Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menetapkan center=0 pada palet diverging sehingga korelasi +0,1 tampak berwarna netral dan mendistorsi interpretasi.</p>

  <p><strong>Sumber:</strong> <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a>; <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Kisi multi-panel (FacetGrid) untuk perbandingan antar segmen</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 15E pada Bab 15 (Visualisasi Statistik Tingkat Tinggi dengan seaborn) adalah Kisi multi-panel (FacetGrid) untuk perbandingan antar segmen.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 15E, pembaca mampu memecah satu pertanyaan visual menjadi beberapa sub-grafik berskala sumbu seragam menurut kategori.</p>

  <h4>Poin bahasan</h4>
  <p>FacetGrid, relplot/catplot dengan parameter col, row, col_wrap, serta penyelarasan skala sumbu sharex/sharey.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Skala sumbu seragam (default sharey=True) memungkinkan perbandingan visual langsung tinggi kurva antar sub-panel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Batasi jumlah facet pada 6–12 panel; gunakan col_wrap agar grid mengalir rapi secara vertikal pada halaman laporan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memplot tren konversi harian di 6 wilayah menggunakan sns.relplot(..., col='wilayah', col_wrap=3, kind='line') segera menyorot wilayah mana yang stagnan dibanding rata-rata nasional. Latihan: Kapan sharey=False justru tepat digunakan pada kisi multi-panel?</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi interaktif berbasis Plotly atau Bokeh.</p>

  <h4>Keterkaitan</h4>
  <p>Mengungkap efek interaksi dan paradoks Simpson antar segmen (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan penyelarasan sumbu y tanpa catatan jelas sehingga pembaca mengira volume panel kecil setara panel besar.</p>

  <p><strong>Sumber:</strong> <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Alur Kerja EDA Sistematis: Univariat hingga Multivariat</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkai seluruh alat NumPy, pandas, Matplotlib, dan seaborn menjadi satu protokol analisis terstruktur untuk membongkar pola nyata sekaligus menghindari bias.</p>

  <details>
  <summary><h3>A. Audit univariat menyeluruh untuk numerik dan kategorikal</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16A pada Bab 16 (Alur Kerja EDA Sistematis: Univariat hingga Multivariat) adalah Audit univariat menyeluruh untuk numerik dan kategorikal.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16A, pembaca mampu memeriksa distribusi, kelengkapan, dan kejanggalan setiap kolom tunggal sebelum mengaitkan antar kolom.</p>

  <h4>Poin bahasan</h4>
  <p>Profil otomatis per kolom: tipe data, % null, kardinalitas, min/Q1/median/Q3/max, mean/std, dan frekuensi kategori teratas.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kolom konstan (nunique == 1) atau kolom dengan null &gt; 80% umumnya tidak informatif tanpa sumber pemulihan tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Buat fungsi ringkas profil_kolom(df) dan periksa daftar kolom yang berpotensi bermasalah terlebih dahulu sebelum menggali korelasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit univariat terhadap 18 kolom data pinjaman langsung menemukan kolom 'tgl_lunas' kosong 72% (wajar karena pinjaman aktif) dan kolom 'kode_cabang' memuat nilai '999' sebagai kode tak dikenal. Latihan: Tentukan daftar 5 metrik wajib untuk profil kolom numerik.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perkakas auto-EDA pihak ketiga yang menyembunyikan logika kode.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tahap pertama protokol lengkap yang dipraktikkan pada Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Melompati audit univariat dan langsung membuat heatmap korelasi dari data yang masih memuat kode -999.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Analisis bivariat dan perbandingan antar segmen</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16B pada Bab 16 (Alur Kerja EDA Sistematis: Univariat hingga Multivariat) adalah Analisis bivariat dan perbandingan antar segmen.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16B, pembaca mampu menguji hubungan antara variabel target dengan fitur kategorikal maupun numerik secara seimbang.</p>

  <h4>Poin bahasan</h4>
  <p>Pasangan numerik-numerik (scatter + Pearson/Spearman), numerik-kategorikal (boxplot + median/IQR), kategorikal-kategorikal (crosstab % baris).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Efek selisih relatif membandingkan (metrik_grup - metrik_baseline) / metrik_baseline.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan ukuran sampel (n) pada setiap grup di samping rata-rata/median agar pembaca dapat menilai kestabilan angkanya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan tingkat pembatalan pesanan antar 4 metode pembayaran menemukan COD memiliki pembatalan 14,2% (n=3.100), sedangkan QRIS hanya 2,1% (n=5.400). Latihan: Grafik apa yang paling cocok untuk pasangan fitur 'durasi_layanan' (numerik) dan 'status_churn' (biner)?</p>

  <h4>Batas Cakupan</h4>
  <p>Pengujian hipotesis p-value formal dibahas di Buku 19 dan Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Mengungkap kandidat pendorong utama bisnis sebelum pemeriksaan multivariat.</p>

  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan dari grup berisi n=4 yang kebetulan memiliki tingkat kegagalan 50%.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>C. Mewaspadai paradoks Simpson dan variabel perancu</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16C pada Bab 16 (Alur Kerja EDA Sistematis: Univariat hingga Multivariat) adalah Mewaspadai paradoks Simpson dan variabel perancu.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16C, pembaca mampu mendeteksi situasi ketika tren agregat berbalik arah setelah data dipecah menurut sub-kelompok.</p>

  <h4>Poin bahasan</h4>
  <p>Agregasi tidak seimbang, variabel pengacau (confounder), dan cara memeriksanya lewat crosstab serta FacetGrid.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila P(sukses|A, G) &gt; P(sukses|B, G) untuk setiap kelompok G, namun secara gabungan P(sukses|A) &lt; P(sukses|B), itulah paradoks Simpson.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Setiap kali menemukan perbedaan mengejutkan antar dua kelompok, pecah kembali analisis menurut minimal satu variabel konteks (wilayah, perangkat, waktu, atau segmen pelanggan).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aplikasi tampak mengalami penurunan tingkat konversi global dari 4,00% ke 3,38% (0,30x5,2% + 0,70x2,6% = 1,56% + 1,82%), padahal konversi di desktop naik (5,0% ke 5,2%) dan di mobile naik (2,5% ke 2,6%); penyebabnya porsi trafik mobile berkonversi rendah melonjak dari 40% ke 70%. Latihan: Jelaskan langkah pandas untuk mendeteksi perubahan komposisi trafik seperti contoh tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Diagram kausal DAG formal di luar cakupan EDA deskriptif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kemampuan crosstab (Bab 8) dan FacetGrid (Bab 15) untuk melindungi keputusan bisnis.</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka rata-rata gabungan tanpa memeriksa pergeseran bauran segmen.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>D. Analisis kohort retensi dasar dengan pandas</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16D pada Bab 16 (Alur Kerja EDA Sistematis: Univariat hingga Multivariat) adalah Analisis kohort retensi dasar dengan pandas.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16D, pembaca mampu mengukur berapa persen kelompok pengguna baru yang kembali bertransaksi pada bulan-bulan berikutnya.</p>

  <h4>Poin bahasan</h4>
  <p>Penentuan bulan akuisisi (cohort_month), indeks umur kohort (cohort_index), pivot_table nunique pengguna, dan heatmap persentase.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Retensi bulan ke-k = jumlah pengguna aktif pada bulan (t_0 + k) dibagi jumlah pengguna pada bulan akuisisi t_0.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan .dt.to_period('M') untuk mengelompokkan bulan akuisisi, hitung selisih bulan dari aktivitas pertama, pivot lalu bagi tiap baris dengan kolom indeks 0.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kohort Januari 2026 berisi 1.000 pelanggan baru; 420 berbelanja lagi pada Februari (retensi bulan ke-1 = 42%) dan 310 pada Maret (bulan ke-2 = 31%). Latihan: Mengapa kolom terakhir tiap baris kohort pada bulan berjalan harus diberi catatan 'belum penuh'?</p>

  <h4>Batas Cakupan</h4>
  <p>Model prediksi Customer Lifetime Value (CLV) probabilistik dibahas di buku lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi aplikasi nyata penggabungan groupby, tanggal, pivot_table, dan heatmap.</p>

  <h4>Kesalahan umum</h4>
  <p>Membagi seluruh kolom retensi dengan total pengguna semua bulan alih-alih ukuran awal masing-masing kohort.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>E. Mencatat temuan, batasan data, dan hipotesis tindak lanjut</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 16E pada Bab 16 (Alur Kerja EDA Sistematis: Univariat hingga Multivariat) adalah Mencatat temuan, batasan data, dan hipotesis tindak lanjut.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 16E, pembaca mampu memisahkan fakta yang terbukti di data dari dugaan sebab-akibat yang masih memerlukan eksperimen lanjutan.</p>

  <h4>Poin bahasan</h4>
  <p>Struktur log temuan: Fakta + Bukti Angka + Grafik Pendukung + Kemungkinan Bias + Rekomendasi Validasi.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Laporan EDA yang jujur mencantumkan jumlah baris yang dibuang, periode data, dan daftar pertanyaan yang belum terjawab.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satu paragraf batasan data tepat sebelum ringkasan rekomendasi agar pemangku kepentingan memahami konteks kepastian temuan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Temuan 'pengguna yang mengaktifkan notifikasi berbelanja 2x lebih sering' diberi catatan bahwa korelasi tersebut mungkin disebabkan bias seleksi pengguna setia, sehingga disarankan uji A/B pengingat. Latihan: Tulis 1 contoh pernyataan fakta dan 1 hipotesis lanjutan dari penurunan penjualan akhir bulan.</p>

  <h4>Batas Cakupan</h4>
  <p>Desain eksperimen A/B dibahas menyeluruh di Buku 21.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan kualitas menuju penulisan laporan pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan dugaan kausal sebagai kepastian bisnis tanpa catatan batasan sampel.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Industri Analis Data End-to-End</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempraktikkan seluruh alur kerja EDA dari data mentah hingga temuan bisnis konkret pada dua skenario industri nyata.</p>

  <details>
  <summary><h3>A. Studi kasus 1: persiapan dan audit dataset e-commerce multi-tabel</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17A pada Bab 17 (Studi Kasus Industri Analis Data End-to-End) adalah Studi kasus 1: persiapan dan audit dataset e-commerce multi-tabel.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17A, pembaca mampu menyatukan tabel pesanan, item transaksi, pelanggan, dan produk ke satu tabel analitik bersih.</p>

  <h4>Poin bahasan</h4>
  <p>Pemeriksaan skema 4 tabel, pembersihan duplikasi/retur, validasi tipe tanggal, dan rekonsiliasi omzet pasca-merge.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat pembatalan = pesanan batal / total pesanan; nilai rata-rata pesanan (AOV) = total omzet bersih / jumlah pesanan sukses.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bersihkan setiap tabel terpisah dulu, validasi keunikan kunci tabel dimensi (produk, pelanggan), baru lakukan left merge ke tabel fakta item pesanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 50.000 baris transaksi awal, audit menandai 1.200 transaksi batal dan 350 duplikat log; setelah rekonsiliasi tersisa 48.450 baris bersih senilai Rp7,26 miliar. Latihan: Buat daftar 3 pemeriksaan konsistensi harga yang perlu dijalankan setelah menggabungkan tabel item dan produk.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas orkestrasi ETL otomatis di server cloud.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan teknik Bab 6, Bab 9, dan Bab 11 dalam satu alur utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menggabungkan empat tabel besar lalu membersihkan duplikat setelahnya sehingga omzet melambung ganda.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a></p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 1: segmentasi RFM pelanggan menggunakan pandas</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17B pada Bab 17 (Studi Kasus Industri Analis Data End-to-End) adalah Studi kasus 1: segmentasi RFM pelanggan menggunakan pandas.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17B, pembaca mampu mengelompokkan pelanggan berdasarkan kebaruan (Recency), frekuensi (Frequency), dan nilai belanja (Monetary).</p>

  <h4>Poin bahasan</h4>
  <p>Perhitungan R, F, M via groupby, pemberian skor kuartil via qcut, dan pemetaan label segmen bisnis.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Recency = (tanggal_acuan - tanggal_belanja_terakhir).days; semakin kecil nilai R semakin aktif pelanggan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tanggal acuan 1 hari setelah transaksi maksimum pada dataset; perhatikan kemungkinan duplikasi batas kuartil pada Frequency dengan rank(method='first').</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pelanggan dengan R=4 hari (skor 4), F=9 transaksi (skor 4), dan M=Rp4,8 juta (skor 4) masuk segmen 'Juara', sedangkan R=140 hari (skor 1) masuk 'Berisiko Hilang'. Latihan: Mengapa label skor Recency perlu dibalik (4 untuk hari terkecil) dibanding Frequency dan Monetary?</p>

  <h4>Batas Cakupan</h4>
  <p>Segmentasi klaster K-Means dibahas di buku pembelajaran mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Memanfaatkan groupby, tanggal, qcut, dan visualisasi distribusi secara terpadu.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanggal komputer hari ini (today) untuk menghitung Recency pada dataset historis tahun lalu.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 1: pola musiman, produk pendorong, dan kanal akuisisi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17C pada Bab 17 (Studi Kasus Industri Analis Data End-to-End) adalah Studi kasus 1: pola musiman, produk pendorong, dan kanal akuisisi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17C, pembaca mampu mengevaluasi tren omzet bulanan, kontribusi Pareto 80/20 produk, serta performa tiap kanal pemasaran.</p>

  <h4>Poin bahasan</h4>
  <p>Resampling bulanan, persentase kontribusi kumulatif (cumsum), identifikasi kategori penyumbang margin, dan perbandingan AOV per kanal.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kontribusi kumulatif produk ke-k = cumsum(omzet_terurut) / sum(omzet_total).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan produk dari omzet tertinggi, hitung persentase kumulatifnya, lalu visualisasikan bersama rata-rata bergerak tren bulanan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari 200 SKU aktif, 34 SKU teratas (17%) menyumbang tepat 80,4% dari total pendapatan kuartalan. Latihan: Mengapa melihat omzet saja tanpa margin dapat menyesatkan rekomendasi promosi produk?</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi stok dan peramalan inventori berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyambungkan teknik Bab 12 dan Bab 14–15 ke pertanyaan bisnis nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan omzet total antar bulan tanpa menormalisasi jumlah hari kalender (Februari vs Januari).</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 2: EDA operasional layanan dan waktu respons (SLA)</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17D pada Bab 17 (Studi Kasus Industri Analis Data End-to-End) adalah Studi kasus 2: EDA operasional layanan dan waktu respons (SLA).</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17D, pembaca mampu menganalisis tiket dukungan pelanggan, waktu tunggu, serta persentase pelanggaran target layanan.</p>

  <h4>Poin bahasan</h4>
  <p>Distribusi miring waktu penyelesaian, persentil ke-50/90/95, identifikasi jam sibuk (heatmap hari x jam), dan perbandingan antar tim.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Kepatuhan SLA = jumlah tiket selesai &lt;= batas_jam / total tiket selesai.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan median dan persentil ke-95 alih-alih rata-rata untuk waktu tunggu, serta susun heatmap jam-hari dari pivot_table untuk memetakan kebutuhan staf.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rata-rata waktu respons terlihat aman (3,2 jam), namun persentil ke-95 mencapai 18,5 jam akibat antrean tiket akhir pekan tanpa staf piket. Latihan: Sebutkan 2 metrik yang perlu dipantau bersama tingkat kepatuhan SLA agar agen tidak terburu-buru menutup tiket tanpa solusi.</p>

  <h4>Batas Cakupan</h4>
  <p>Teori antrean matematis (M/M/1) tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan EDA di luar konteks penjualan ritel.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai performa tim layanan hanya dari rata-rata durasi sehingga menutupi ekor keluhan panjang.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>E. Refleksi kualitas keputusan dan penentuan metrik pantauan lanjut</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 17E pada Bab 17 (Studi Kasus Industri Analis Data End-to-End) adalah Refleksi kualitas keputusan dan penentuan metrik pantauan lanjut.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 17E, pembaca mampu menerjemahkan temuan dua studi kasus menjadi metrik pantauan berkala dan eksperimen verifikasi.</p>

  <h4>Poin bahasan</h4>
  <p>Membedakan metrik laporan sesaat dari KPI pantauan, penentuan ambang peringatan, dan pencatatan asumsi dataset.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu temuan prioritas sebaiknya berujung pada tepat satu rekomendasi terukur beserta pemilik tindakan dan indikator keberhasilan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Susun ringkasan tiga kolom: Temuan Utama, Bukti Angka/Visual, dan Langkah Uji Berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari lonjakan tiket hari Senin pukul 09.00–11.00 (42% dari total mingguan), rekomendasi konkretnya menambah 2 agen paruh waktu pada jam tersebut dan memantau persentil ke-95 selama 4 minggu. Latihan: Rumuskan satu KPI pemantauan pasca-tindakan untuk segmen 'Berisiko Hilang' pada studi kasus RFM.</p>

  <h4>Batas Cakupan</h4>
  <p>Perancangan arsitektur dashboard produksi dibahas di Buku 24–26.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan bahan inti bagi pengemasan komunikasi di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyajikan daftar 15 grafik tanpa menyimpulkan satu tindakan prioritas yang paling berdampak.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Pelaporan Analitik, dan Langkah Berikutnya</h2></summary>

<p><strong>Catatan:</strong> Bab penutup menyatukan keterampilan teknis dengan komunikasi hasil EDA yang tajam, dokumentasi reproduksibel, serta peta belajar lanjutan di rumpun sains data.</p>

  <details>
  <summary><h3>A. Merapikan notebook eksplorasi menjadi laporan yang terbaca</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18A pada Bab 18 (Sintesis, Pelaporan Analitik, dan Langkah Berikutnya) adalah Merapikan notebook eksplorasi menjadi laporan yang terbaca.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18A, pembaca mampu menyusun urutan narasi dari konteks bisnis, temuan utama, hingga lampiran teknis agar mudah dipahami pembaca nonteknis.</p>

  <h4>Poin bahasan</h4>
  <p>Pola piramida terbalik, penghapusan sel gagal atau output panjang, pemisahan kode utilitas ke file .py, dan penggunaan judul deskriptif.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur laporan efektif: Ringkasan Eksekutif (3–5 kalimat) -&gt; 3 Temuan Utama dengan Grafik -&gt; Batasan Data -&gt; Langkah Lanjut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan Kernel Restart &amp; Run All sebelum membagikan notebook, dan pastikan setiap grafik punya judul kesimpulan serta keterangan sumber periode data.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah judul sel dari 'Plot 3' menjadi 'Retensi bulan ke-2 turun dari 38% menjadi 24% pada pengguna promo' membuat pembaca langsung menangkap inti temuan. Latihan: Susun ulang 5 poin temuan mentah menjadi satu ringkasan eksekutif 4 kalimat.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan aplikasi web interaktif Streamlit atau Dash.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup alur proyek industri dari Bab 17 dengan standar siap presentasi.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim notebook berantakan sepanjang 80 sel berisi traceback error dan kode coba-coba kepada manajer.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>B. Prinsip desain grafik yang jujur dan tahan salah tafsir</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18B pada Bab 18 (Sintesis, Pelaporan Analitik, dan Langkah Berikutnya) adalah Prinsip desain grafik yang jujur dan tahan salah tafsir.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18B, pembaca mampu mengaudit visualisasi akhir dari distorsi skala, dekorasi berlebihan, dan ambiguitas label.</p>

  <h4>Poin bahasan</h4>
  <p>Daftar periksa kejujuran visual: sumbu nol pada batang, satuan jelas, periode waktu tercantum, ukuran sampel (n), dan warna konsisten.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio data-tinta (data-ink ratio) tinggi dicapai dengan menghapus bingkai ganda, efek 3D, dan garis kisi yang tidak membantu pembacaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan uji 5 detik: minta rekan membaca grafik tanpa penjelasan lisan; jika ia tidak dapat menyebutkan kesimpulan utamanya, sederhanakan teks dan warna.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambahkan teks 'n = 1.240 transaksi (Jan–Des 2026), satuan dalam jutaan Rupiah' di subjudul mencegah salah tafsir skala dan periode. Latihan: Sebutkan 3 cacat visual paling sering ditemui pada laporan bisnis yang dapat diperbaiki di Matplotlib.</p>

  <h4>Batas Cakupan</h4>
  <p>Estetika desain grafis cetak tingkat lanjut tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan keterampilan teknis dari Bab 14–15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dua sumbu y dengan skala berbeda untuk memaksa dua garis yang tidak berkaitan tampak seolah berkorelasi kuat.</p>

  <p><strong>Sumber:</strong> <a href="https://matplotlib.org/stable/users/index.html">Panduan Pengguna Resmi Matplotlib (User Guide)</a>; <a href="https://seaborn.pydata.org/tutorial.html">Tutorial Resmi seaborn</a></p>
  </details>

  <details>
  <summary><h3>C. Daftar periksa etika data, privasi, dan dokumentasi asumsi</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18C pada Bab 18 (Sintesis, Pelaporan Analitik, dan Langkah Berikutnya) adalah Daftar periksa etika data, privasi, dan dokumentasi asumsi.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18C, pembaca mampu memastikan praktik EDA menghormati kerahasiaan data pribadi dan transparansi keterbatasan sampel.</p>

  <h4>Poin bahasan</h4>
  <p>Anonimisasi ID/nama/email sebelum berbagi grafik atau sampel CSV, kepatuhan izin penggunaan data, dan pencatatan jejak filter.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>PII (Personally Identifiable Information) mencakup atribut yang dapat mengidentifikasi individu secara langsung atau gabungan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti nama/email dengan hash atau buang kolom identitas sebelum membuat tangkapan layar maupun ekspor laporan; catat semua aturan pembersihan baris.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebelum membagikan contoh baris anomali kepada tim produk, hapus kolom nomor telepon dan alamat email lalu gunakan ID internal teranonimisasi. Latihan: Sebutkan 3 contoh data yang wajib disamarkan sebelum notebook diunggah ke repositori publik.</p>

  <h4>Batas Cakupan</h4>
  <p>Kajian hukum perlindungan data pribadi secara rinci dibahas pada ranah hukum dan kepatuhan.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi disiplin validasi kualitas data dari Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengunggah berkas CSV pelanggan asli lengkap dengan nomor kontak ke repositori Git publik.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>D. Glosarium cepat pola kode pandas dan NumPy paling sering dipakai</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18D pada Bab 18 (Sintesis, Pelaporan Analitik, dan Langkah Berikutnya) adalah Glosarium cepat pola kode pandas dan NumPy paling sering dipakai.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18D, pembaca mampu merangkum perintah esensial menjadi lembar referensi satu halaman untuk mempercepat pekerjaan harian.</p>

  <h4>Poin bahasan</h4>
  <p>Pola seleksi (.loc/.iloc/query), pembersihan (isna/fillna/drop_duplicates), agregasi (groupby.agg/transform), reshape (merge/pivot_table/melt), dan plot.</p>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi pola (method chaining, tipe eksplisit, validasi merge) mengurangi kesalahan berulang antar proyek.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan potongan kode andalan ke modul helper pribadi dengan docstring singkat dan contoh uji unit sederhana.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu fungsi helper audit_df(df) yang mencetak shape, memori MB, % null, dan jumlah duplikat dapat menghemat waktu awal di setiap proyek baru. Latihan: Tuliskan 5 pola kode satu baris yang paling sering Anda gunakan ulang saat eksplorasi data.</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan dokumentasi resmi API terbaru.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat seluruh keterampilan Bab 2–16 sebagai referensi praktis jangka panjang.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin kode dari forum tanpa memahami efek default seperti inplace, dropna, atau ddof.</p>

  <p><strong>Sumber:</strong> <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

  <details>
  <summary><h3>E. Jembatan belajar ke probabilitas, visualisasi BI, dan pemodelan</h3></summary>

  <p><strong>Brief:</strong> Fokus utama Subbab 18E pada Bab 18 (Sintesis, Pelaporan Analitik, dan Langkah Berikutnya) adalah Jembatan belajar ke probabilitas, visualisasi BI, dan pemodelan.</p>

  <h4>Tujuan</h4>
  <p>Setelah menyelesaikan 18E, pembaca mampu memetakan rute pengembangan keterampilan pembaca setelah menuntaskan fondasi eksplorasi data.</p>

  <h4>Poin bahasan</h4>
  <p>Kaitan EDA menuju penalaran probabilitas/Bayes (Buku 23), visualisasi bisnis/BI (Buku 24–26), serta regresi/eksperimen (Buku 20–21).</p>

  <h4>Definisi &amp; notasi</h4>
  <p>EDA yang rapi menyuplai fitur tervalidasi, asumsi sebaran, dan hipotesis bisnis bagi tahap pemodelan statistik maupun pembelajaran mesin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun satu portofolio EDA end-to-end dengan dataset terbuka, simpan kode bersih dan laporan singkat, lalu lanjutkan ke pemodelan probabilistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pembaca yang telah menguasai manipulasi pandas siap melanjutkan ke Buku 23 untuk memodelkan ketidakpastian dengan teorema Bayes dan distribusi peluang, atau Buku 24 untuk membangun dashboard bisnis. Latihan: Pilih 1 dataset terbuka yang Anda minati dan susun rencana EDA 5 langkah menggunakan daftar periksa buku ini.</p>

  <h4>Batas Cakupan</h4>
  <p>Materi detail probabilitas dan pemodelan lanjutan dibahas di buku masing-masing.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup Buku 22 secara mulus menuju Buku 23 dan rumpun visualisasi data.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap selesai belajar sains data hanya setelah menguasai sintaks library tanpa melatih penalaran statistik.</p>

  <p><strong>Sumber:</strong> <a href="https://www.oreilly.com/library/view/python-for-data/9781098104023/">Python for Data Analysis, 3rd Edition (Wes McKinney)</a>; <a href="https://pandas.pydata.org/docs/user_guide/index.html">Panduan Pengguna Resmi pandas (User Guide)</a>; <a href="https://numpy.org/doc/stable/user/index.html">Panduan Pengguna Resmi NumPy (User Guide)</a></p>
  </details>

</details>

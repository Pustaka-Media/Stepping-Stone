<h1>Arus Kas Umum dan Persamaan Nilai</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 07. Matematika Keuangan | Rumpun 02. Anuitas dan Arus Kas Periodik | Buku 09</p>

<h2>Daftar Bab Buku 09</h2>

<p><strong>Batas Cakupan:</strong> Buku ini memfokuskan pembahasan pada arus kas tidak seragam (dalam waktu maupun nominal), penyusunan diagram dan tabel arus kas, prinsip persamaan nilai (<em>equation of value</em>) pada tanggal fokus, penentuan waktu ekivalen tunggal (<em>equated time</em>), bunga implisit 2 arus, persamaan nilai dua variabel, soal pembayaran bertahap, taksiran saldo, perbandingan skema pembayaran, kajian kasus restrukturisasi utang, serta analisis kepekaan satu arus. Arus kas level dan anuitas berpola seragam menjadi milik Buku 06 hingga Buku 08; jadwal amortisasi pinjaman dan penyusutan menjadi milik Buku 10 hingga Buku 13; valuasi obligasi dan <em>yield</em> menjadi milik Buku 14 hingga Buku 16; NPV serta IRR proyek investasi multi-periode menjadi milik Buku 19; imunisasi serta pencocokan aset-liabilitas menjadi milik Buku 24.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed.). McGraw-Hill. Bab 1 dan Bab 2 (§2.4 Persamaan Nilai dan Tanggal Fokus, §2.5 Waktu Ekivalen, §2.6 Tingkat Bunga Tak Diketahui).</li>
  <li><strong>[S2]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6. Bab 1 (§1.1–§1.5 Fungsi Akumulasi, Nilai Sekarang, dan Persamaan Nilai) serta Bab 3 (§3.1 Metode Retrospektif dan Prospektif Saldo).</li>
  <li><strong>[S3]</strong> Society of Actuaries (SOA). <em>Financial Mathematics Exam FM Syllabus</em> — topik <em>Time Value of Money</em> (<em>equation of value</em> dan arus kas umum).</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan arus kas umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan arus kas tidak seragam dalam waktu maupun besaran, cara memetakannya pada garis waktu, serta pembedaan tegas antara arus kas umum dan anuitas level. Konsep di bab ini mengacu pada Broverman (2017) Bab 1 dan Kellison (2009) Bab 1 tentang fungsi akumulasi dan faktor diskonto.</p>

  <details>
  <summary><h3>A. Waktu dan besar tak seragam</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi transaksi keuangan yang nominal dan selang waktunya tidak konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan arus kas umum tak seragam dari anuitas seragam dan menuliskan pasangan $(t_k, CF_k)$ secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik pembayaran tak berkala; pasangan waktu-nilai $(t_k, CF_k)$; pengaruh selang waktu pecahan terhadap pangkat faktor $(1+i)^{t_k}$; pengantar struktur buku (Broverman, 2017, §1.1). Sumber: [S2] Broverman (2017) §1.1–§1.3; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus kas umum adalah himpunan pasangan $\{(t_k, CF_k)\}_{k=1}^{m}$ dengan $t_k \ge 0$ (satuan tahun atau periode efektif) dan $CF_k \in \mathbb{R}$ (satuan mata uang). Tanda positif menyatakan arus masuk, negatif menyatakan arus keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi setiap peristiwa kas dari kontrak, petakan $t_k$ dari tanggal asal $t=0$, lalu verifikasi tidak ada peristiwa yang terlewat atau tercatat ganda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontrak proyek mencatat keluar Rp10.000.000 di $t=0$, masuk Rp4.000.000 di $t=1$, dan masuk Rp7.500.000 di $t=3$ pada bunga efektif $i=8\%$. Nilai sekarang bersihnya Rp-342.554. Latihan: Daftarkan pasangan $(t_k, CF_k)$ untuk pembayaran Rp2.000.000 di bulan ke-3, Rp3.500.000 di bulan ke-9, dan Rp1.500.000 di bulan ke-18 dalam satuan tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rumus deret geometri anuitas level maupun anuitas bertumbuh aritmetik/geometrik (milik Buku 06–08).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan fondasi nilai waktu uang Buku 01–05; menjadi dasar langsung bagi Subbab 1.B tentang contoh kasus.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selang waktu antar-pembayaran selalu 1 tahun sehingga memaksakan rumus anuitas standar pada arus kas yang melompat.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus arus kas bisnis dan pribadi</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan deskripsi naratif transaksi nyata menjadi daftar arus kas terstruktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi skenario utang bertahap, renovasi rumah, dan pendapatan musiman ke dalam daftar pasangan $(t_k, CF_k)$ yang bebas ambiguitas.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus biaya kuliah berjenjang; kasus pembayaran kontraktor theo termin; kasus cicilan kendaraan dengan uang muka dan pembayaran balon; pemetaan tanggal kalender ke indeks $t_k$ (Kellison, 2009, §1.5). Sumber: [S2] Broverman (2017) §1.1–§1.3; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanggal transaksi kalender dikonversi ke waktu $t_k = (\text{tanggal}_k - \text{tanggal}_0) / D$, dengan $D=365$ (exact/365) atau $D=360$ (30/360) sesuai konvensi kontrak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan tanggal asal $t=0$. 2) Pisahkan hak (arus masuk) dan kewajiban (arus keluar). 3) Hitung $t_k$ untuk setiap tanggal. 4) Susun urut dari $t$ terkecil ke terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uang muka Rp5.000.000 hari ini ($t=0$), termin kedua Rp8.000.000 pada bulan ke-4 ($t=1/3$), dan pelunasan Rp12.000.000 pada bulan ke-12 ($t=1$) membentuk tiga titik arus kas terpisah. Latihan: Ubah jadwal bayar semesteran Rp6.500.000 (awal semester 1) dan Rp7.200.000 (awal semester 2) menjadi pasangan $(t_k, CF_k)$ dengan satuan bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Konvensi hari bunga lanjutan (actual/actual pasar obligasi) tidak dibahas rinci; diserahkan ke Buku 14–16.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan notasi $(t_k, CF_k)$ dari Subbab 1.A; diteruskan ke penggambaran visual pada Subbab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan uang muka di $t=0$ atau menyatukan pembayaran bulan ke-4 dan bulan ke-12 tanpa mencatat perbedaan waktunya.</p>
  </details>

  <details>
  <summary><h3>C. Menandai diagram arus kas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun garis waktu (timeline) berstandar aktuaria untuk meminimalkan kesalahan posisi dan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar diagram arus kas lengkap dengan sumbu waktu, skala satuan, panah masuk/keluar, dan penandaan laju bunga berlaku per segmen.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi panah ke atas (masuk) dan ke bawah (keluar); penulisan laju bunga efektif per periode; penandaan titik fokus $f$ dengan garis putus-putus vertikal (Broverman, 2017, §1.3). Sumber: [S2] Broverman (2017) §1.1–§1.3; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diagram arus kas terdiri atas garis horizontal $t \in [0, T]$, tanda centang periode $0, 1, \dots, T$, panah bernilai $CF_k$ di $t_k$, dan label laju bunga $i$ di atas segmen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar sumbu waktu dari kiri ($t=0$) ke kanan ($t=T$), beri label satuan di ujung kanan, tulis besar uang tanpa mencampur ribuan/jutaan, dan beri tanda segitiga/bintang pada titik fokus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus keluar Rp10.000.000 di $t=0$ digambar panah ke bawah; masuk Rp4.000.000 di $t=1$ dan Rp7.500.000 di $t=3$ panah ke atas; label $i=8\%$ per tahun. Latihan: Gambar diagram untuk pinjaman Rp15.000.000 di $t=0$ yang dilunasi Rp6.000.000 di $t=1$ dan sisa $X$ di $t=2{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan grafik otomatis di Excel atau Python; fokus pada representasi matematis tangan dan naskah buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan daftar arus dari Subbab 1.B; menjadi alat bantu utama untuk memeriksa hasil di Subbab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar panah arus masuk dan arus keluar ke arah yang sama sehingga tanda aljabar pada persamaan nilai tertukar.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kewajaran hasil awal</h3></summary>
  <p><strong>Catatan:</strong> Melakukan sanity check nilai sekarang dan nilai masa depan terhadap batas atas dan batas bawah aritmetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa apakah hasil evaluasi arus kas berada di antara batas diskonto minimum dan maksimum tanpa menghitung ulang dari awal.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip bahwa $PV \lt  \sum CF_k$ untuk $i\gt 0$ dan $t_k\gt 0$; taksiran titik tengah; deteksi kesalahan tanda dan salah satuan waktu (bulan vs tahun). Sumber: [S2] Broverman (2017) §1.1–§1.3; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk seluruh $CF_k \gt  0$ dan $i \gt  0$ pada $0 \le t_k \le T$: $\left(\sum CF_k\right) v^T \le PV_0 \le \sum CF_k$, dengan $v = (1+i)^{-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung jumlah nominal mentah $\sum CF_k$. 2) Hitung batas bawah $(\sum CF_k)(1+i)^{-T}$. 3) Pastikan hasil terhitung jatuh dalam selang tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus Subbab 1.A (hanya arus masuk Rp4.000.000 di $t=1$ dan Rp7.500.000 di $t=3$, total nominal Rp11.500.000, $i=8\%$), batas bawah = $11.500.000 \times 1{,}08^{-3} = Rp9.129.071$, sehingga PV masuk akal (Rp9.657.446). Latihan: Uji kewajaran klaim PV Rp13.000.000 untuk dua arus masuk Rp5.000.000 di $t=1$ dan Rp7.000.000 di $t=2$ pada $i=6\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uji kewajaran statistik atau simulasi Monte Carlo tidak dibahas pada bab pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi angka yang dihasilkan dari diagram Subbab 1.C; menjadi kebiasaan wajib pada Subbab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil kalkulator yang lebih besar dari jumlah nominal ketika seluruh arus positif dan suku bunga positif.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan nilai sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengubah dua arus atau jadwal sederhana menjadi kalimat kesetaraan aljabar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis bentuk persamaan nilai awal antara satu kewajiban tunggal dan dua pembayaran tidak seragam pada tingkat bunga efektif tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Pengenalan simbol kesetaraan nilai $\sum \text{Sisi Kiri}(f) = \sum \text{Sisi Kanan}(f)$; penempatan variabel tak diketahui $X$ di sisi kanan. Sumber: [S2] Broverman (2017) §1.1–§1.3; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk jadwal lama $L_j$ di $s_j$ dan jadwal baru $R_k$ di $t_k$ dengan bunga efektif $i$, persamaan nilai di titik fokus $f$ adalah $\sum L_j (1+i)^{f-s_j} = \sum R_k (1+i)^{f-t_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan arus menjadi dua sisi setara (lama vs baru), pilih satu titik fokus $f$, geser setiap arus dengan faktor $(1+i)^{f - t}$, lalu tulis persamaan tanpa tergesa menyelesaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp10.000.000 di $t=0$ dilunasi oleh $X$ di $t=1$ dan Rp6.000.000 di $t=2$ pada $i=7\%$. Di $f=0$: $10.000.000 = X(1{,}07)^{-1} + 6.000.000(1{,}07)^{-2}$. Latihan: Tulis persamaan nilai di $f=2$ untuk utang Rp8.000.000 di $t=0$ yang dibayar $X$ di $t=1$ dan $X$ di $t=3$ pada $i=9\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas penyelesaian numerik dengan metode Newton-Raphson untuk $i$ tak diketahui (dibahas Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep diagram Subbab 1.C ke perumusan penuh Persamaan Nilai di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan arus dengan $(1+i)^{t-f}$ alih-alih $(1+i)^{f-t}$, sehingga arus masa depan justru bertambah besar saat ditarik mundur.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa konsistensi titik fokus awal</h3></summary>
  <p><strong>Catatan:</strong> Menyadari sejak awal bahwa satu tanggal perbandingan harus dipakai untuk semua suku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi suku yang masih berada di tanggal berbeda dalam sebuah persamaan nilai draf dan memperbaikinya ke satu titik fokus tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip kesatuan tanggal evaluasi (SOA Exam FM Learning Outcome 1d); pemeriksaan eksponen $(f - t_k)$ untuk setiap suku. Sumber: [S2] Broverman (2017) §1.1–§1.3; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika titik fokus adalah $f$, arus di $t_k \lt  f$ harus dikalikan $(1+i)^{f-t_k} \gt  1$ (diakumulasi), sedangkan arus di $t_k \gt  f$ dikalikan $(1+i)^{-(t_k-f)} \lt  1$ (didiskonto).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat daftar pasangan $(t_k, \text{eksponen})$ dari persamaan yang sudah ditulis, pastikan $t_k + \text{eksponen} = f$ selalu bernilai sama untuk seluruh suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada persamaan $10.000.000(1{,}07)^2 = X(1{,}07)^1 + 6.000.000(1{,}07)^0$, jumlah $t_k + \text{eksponen}$ adalah $0+2=2$, $1+1=2$, $2+0=2$ (konsisten di $f=2$). Latihan: Periksa eksponen yang salah pada $5(1{,}05)^2 = X(1{,}05)^2 + 3$ jika $X$ di $t=1$ dan $3$ di $t=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus bunga sederhana yang bergantung pada pilihan titik fokus (dijelaskan singkat di Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan langsung melandasi Bab 2 tentang perumusan formal persamaan nilai.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur suku yang sudah bernilai di $t=0$ dengan suku yang baru diakumulasi sampai $t=2$ dalam satu tanda sama dengan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Persamaan nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan persamaan nilai (equation of value) sebagai prinsip kesetaraan ekonomi pada satu titik fokus di bawah bunga majemuk. Referensi utama: Kellison (2009) §2.4 dan Broverman (2017) §1.5.</p>

  <details>
  <summary><h3>A. Menyamakan dua sisi pada satu titik</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan identitas dasar kesetaraan antara dua himpunan arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan nilai umum untuk sembarang fungsi akumulasi positif $a(t)$ dan menyederhanakannya pada bunga majemuk $a(t) = (1+i)^t$.</p>
  <h4>Poin bahasan</h4>
  <p>Himpunan arus kewajiban dan arus pelunasan; operator akumulasi $a(f)/a(t_k)$; kesetaraan dua arus kas pada titik fokus $f$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum: $\sum_j L_j \frac{a(f)}{a(s_j)} = \sum_k R_k \frac{a(f)}{a(t_k)}$. Pada bunga majemuk konstan $i$: $a(f)/a(t) = (1+i)^{f-t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi sisi debit/kewajiban ($L_j$) dan sisi kredit/pembayaran ($R_k$), tentukan $f$, lalu samakan nilai bawaan kedua sisi pada $f$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $a(t)=(1+i)^t$, memindahkan seluruh arus ke $f=0$ setara dengan membagi kedua sisi oleh $(1+i)^f$. Latihan: Turunkan bentuk persamaan nilai di $f=3$ jika $a(t)=e^{0{,}06 t}$ (bunga kontinu).</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan nilai dengan laju bunga variabel $\delta(t)$ per segmen hanya disentuh secara konseptual; pembahasan penuh di Buku 05.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan intuisi Bab 1.E; dipakai pada contoh numerik di Subbab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah nominal mentah $\sum L_j = \sum R_k$ tanpa faktor waktu $(1+i)^{f-t}$.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus penyelesaian nilai $X$</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan nilai pembayaran yang tidak diketahui dari persamaan nilai linear dalam $X$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan nilai yang memuat kelipatan $X$ (seperti $X$ dan $2X$) pada dua tanggal berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Faktorisasi koefisien $X$; pembagian nilai sisi kiri oleh jumlah koefisien waktu; pembulatan uang ke rupiah terdekat (Broverman, 2017, §1.5). Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sisi pembayaran berbentuk $\sum c_k X (1+i)^{f-t_k}$, maka $X = \dfrac{\sum L_j (1+i)^{f-s_j}}{\sum c_k (1+i)^{f-t_k}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tentukan $f$ yang membuat eksponen termudah. 2) Hitung nilai numerik sisi diketahui. 3) Hitung koefisien total $X$. 4) Bagi sisi diketahui oleh koefisien $X$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp5.000.000 di $t=0$ dan Rp3.000.000 di $t=2$ diganti pembayaran $X$ di $t=1$ dan $2X$ di $t=3$ pada $i=10\%$. Di $f=2$: sisi kiri = Rp9.050.000; koefisien $X$ = $1{,}1 + 2/1{,}1 = 2.918182$; diperoleh $X = Rp3.101.246$. Latihan: Hitung $X$ bila pembayaran kedua menjadi $3X$ di $t=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup persamaan kuadrat/kubik dalam tingkat bunga $i$ (dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan formulasi Subbab 2.A; diuji ulang pada Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan faktor $(1+i)^{f-t}$ terlalu dini hingga 2 desimal sehingga hasil $X$ meleset puluhan ribu rupiah.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil dengan substitusi balik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan nilai $X$ yang ditemukan benar-benar menyeimbangkan kedua sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi $X$ dengan memasukkannya kembali ke sisi pembayaran pada tanggal berbeda dari tanggal perhitungan awal.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi balik pada titik fokus alternatif $f' \ne f$; toleransi selisih pembulatan rupiah; verifikasi tanda arus. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih verifikasi $\varepsilon = \left|\sum L_j(1+i)^{f'-s_j} - \sum R_k(1+i)^{f'-t_k}\right|$ harus mendekati $0$ (kurang dari Rp10 untuk pembulatan rupiah penuh).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil $f'=0$ bila tadinya menghitung di $f=2$, masukkan nilai $X$ terhitung, jumlahkan kedua sisi, lalu hitung selisih absolut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $X = Rp3.101.246$ pada Subbab 2.B, cek di $f'=0$: sisi kiri $= 5.000.000 + 3.000.000/1{,}1^2 = Rp7.479.339$; sisi kanan $= X/1{,}1 + 2X/1{,}1^3 = Rp7.479.339$ (selisih < Rp1). Latihan: Verifikasi jawaban latihan Subbab 2.B di $f'=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian simbolik teorema independensi titik fokus berada di Bab 3.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi contoh Subbab 2.B; dasar penarikan kesimpulan di Subbab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang perhitungan pada titik fokus yang sama dengan cara yang sama sehingga kesalahan aljabar awal tidak terdeteksi.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan arti ekonomi hasil persamaan nilai</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan angka $X$ ke dalam keputusan kontrak dan membandingkan total kas nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa total nominal pembayaran baru dapat lebih besar atau lebih kecil daripada utang awal bergantung pada waktu rata-rata pembayaran.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan total nominal vs nilai waktu; makna perpanjangan tenor; biaya bunga implisit akibat penundaan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total nominal selisih $= \sum R_k - \sum L_j$; nilai waktu bersih $= 0$ tepat pada tingkat bunga kesepakatan $i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan $\sum R_k$ dengan $\sum L_j$, nyatakan arah pergeseran waktu (lebih cepat atau lebih lambat), lalu simpulkan implikasi likuiditas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 2.B, total nominal utang awal Rp8.000.000, sedangkan total nominal pembayaran baru $3X = Rp9.303.738$ (lebih besar karena $2X$ dibayar lebih lambat di $t=3$). Latihan: Jelaskan mengapa jika kedua pembayaran dipercepat ke $t=0$ dan $t=1$, total nominal turun di bawah Rp8.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai risiko gagal bayar atau biaya administrasi restrukturisasi bank (dibahas konseptual di Bab 18).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup kasus Subbab 2.B–C; mengarah ke disiplin titik fokus di Subbab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan jadwal baru 'merugikan' semata-mata karena total nominalnya lebih tinggi tanpa memperhitungkan nilai waktu uang.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa konsistensi titik fokus persamaan</h3></summary>
  <p><strong>Catatan:</strong> Mengaudit persamaan nilai sebelum perhitungan dimulai untuk mencegah kesalahan struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa empat poin pada setiap persamaan nilai sebelum menekan tombol kalkulator.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa: (1) satu satuan waktu, (2) satu laju bunga per periode yang sesuai, (3) eksponen $f-t_k$ benar, (4) semua arus masuk tercatat. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika bunga nominal $j_m$ dikonversi $m$ kali setahun, gunakan $i = j_m/m$ dan ubah $t_k$ ke dalam jumlah periode konversi $n_k = m \cdot t_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan satuan $i$ dan satuan $t_k$, periksa tanda eksponen tiap suku, dan pastikan arus yang tepat berada di $t=f$ memiliki faktor $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $j_2 = 8\%$ (semesteran), pakai $i=4\%$ per semester dan konversi $t=1{,}5$ tahun menjadi $n=3$ semester. Latihan: Temukan ketidaksesuaian satuan pada $5(1{,}08)^6$ untuk bunga $8\%$ per tahun selama 6 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Konversi antar-laju bunga efektif dan nominal rinci adalah milik Buku 01–04.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci standar kerja Bab 2; menjadi jembatan langsung ke Bab 3 tentang pemilihan titik fokus.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai suku bunga tahunan $i=8\%$ langsung dengan pangkat jumlah bulan $t=6$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Memilih titik fokus</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan pemilihan titik fokus di titik awal ($f=0$), titik akhir ($f=T$), atau titik tengah strategis, serta menegaskan bahwa bunga majemuk bersifat independen terhadap titik fokus (berbeda dengan bunga sederhana). Referensi: Kellison (2009) §2.4 dan Broverman (2017) §1.5.</p>

  <details>
  <summary><h3>A. Titik awal sebagai titik fokus ($f=0$)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun seluruh perhitungan sebagai nilai sekarang (*present value*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi sembarang jadwal arus kas ke tanggal $t=0$ dan mengenali kapan $f=0$ paling efisien.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor diskonto $v^t = (1+i)^{-t}$; efisiensi bila banyak arus di awal atau bila membandingkan nilai sekarang kewajiban. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $f=0$: $\sum L_j v^{s_j} = \sum R_k v^{t_k}$. Seluruh eksponen bernilai non-positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tombol pangkat negatif atau faktor $v = (1+i)^{-1}$ untuk setiap arus dengan $t_k \gt  0$; arus di $t=0$ tetap tidak berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp2.000.000 di $t=1$ dan Rp4.000.000 di $t=3$ diganti $X$ di $t=2$ dan $X$ di $t=4$ pada $i=6\%$. Di $f=0$: diperoleh $X = Rp3.118.305$. Latihan: Tulis persamaan nilai di $f=0$ untuk mengganti arus Rp5.000.000 di $t=4$ dengan pembayaran sama besar $X$ di $t=1$ dan $t=2$ pada $i=5\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diskonto komersial atau diskonto wesel (milik Buku 03).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2.A; dibandingkan dengan titik akhir pada Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memberi tanda negatif pada eksponen sehingga justru mengakumulasi arus masa depan.</p>
  </details>

  <details>
  <summary><h3>B. Titik akhir sebagai titik fokus ($f=T$)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun seluruh perhitungan sebagai nilai akumulasi (*accumulated value*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membawa semua arus kas maju ke tanggal paling akhir $T$ sehingga seluruh eksponen menjadi bilangan bulat positif.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor akumulasi $(1+i)^{T-t}$; keuntungan aritmetik tanpa pecahan negatif; kecocokan untuk target dana tabungan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $f=T$: $\sum L_j (1+i)^{T-s_j} = \sum R_k (1+i)^{T-t_k}$. Pembagian oleh $(1+i)^T$ mengembalikannya persis ke persamaan $f=0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi tanggal arus terakhir $T$, hitung selisih maju $T - t_k \ge 0$ untuk tiap arus, lalu kalikan setiap arus dengan $(1+i)^{T-t_k}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada soal Subbab 3.A dengan $f=4$: $2.000.000(1{,}06)^3 + 4.000.000(1{,}06)^1 = X(1{,}06)^2 + X$, menghasilkan $X = Rp3.118.305$ (identik dengan $f=0$). Latihan: Selesaikan latihan Subbab 3.A menggunakan $f=4$ dan bandingkan kemudahannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akumulasi dana pensiun berulang teratur (milik Buku 06–07).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Subbab 3.A; menjadi dasar bukti independensi di Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $T$ sebagai eksponen untuk semua arus alih-alih selisih $T - t_k$.</p>
  </details>

  <details>
  <summary><h3>C. Contoh kasus independensi titik fokus</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar dan numerik bahwa bunga majemuk kebal terhadap pilihan $f$, sedangkan bunga sederhana tidak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa dua titik fokus berbeda selalu menghasilkan $X$ sama pada bunga majemuk, dan menjelaskan mengapa hal itu gagal pada bunga sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat semi-grup bunga majemuk $a(t+s)=a(t)a(s)$; kegagalan sifat ini pada $a(t)=1+it$ (Kellison, 2009, §2.4). Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada bunga majemuk, mengalikan persamaan $f=0$ dengan $(1+i)^f$ menghasilkan persamaan di titik fokus $f$ secara identik. Pada bunga sederhana, $\frac{1+if}{1+it} \ne 1 + i(f-t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $X$ pada $f=0$ dan $f=T$ di bawah bunga majemuk (harus identik), lalu ulangi pada bunga sederhana untuk mengamati perbedaan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp1.000.000 di $t=0$ dibayar $X$ di $t=1$ pada bunga sederhana $10\%$: di $f=0$ memberi $X = 1.000.000(1{,}1) = 1.100.000$, tetapi di $f=2$ memberi $1.000.000(1{,}2) = X(1{,}1) \implies X = 1.090.909$. Latihan: Tunjukkan bahwa untuk bunga majemuk $10\%$, kedua titik fokus sama-sama memberi $X = 1.100.000$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penetapan tanggal fokus hukum pada kontrak pinjaman bank tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan hasil Subbab 3.A dan 3.B; diteruskan ke pemeriksaan praktis di Subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa aturan bebas memilih titik fokus juga berlaku untuk semua soal bunga sederhana.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa efisiensi titik fokus pilihan</h3></summary>
  <p><strong>Catatan:</strong> Memilih tanggal fokus yang meminimalkan jumlah perhitungan dan meniadakan variabel berpangkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik fokus yang menempatkan variabel $X$ tepat pada tanggal $t_X$ sehingga koefisien $X$ bernilai $1$.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi menempatkan $f$ di tanggal pembayaran tunggal $X$; perbandingan jumlah perkalian antara $f=0$, $f=T$, dan $f=t_X$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya ada satu pembayaran tak diketahui $X$ di $t=t_X$, pilih $f = t_X$ sehingga $X = \sum L_j (1+i)^{t_X - s_j} - \sum_{k\ne X} R_k (1+i)^{t_X - t_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berapa suku non-nol pada tiap kandidat $f$, lalu pilih $f$ yang paling banyak memunculkan eksponen $0$ atau bilangan bulat kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila ada pembayaran Rp2.000.000 di $t=1$, $X$ di $t=3$, dan Rp5.000.000 di $t=5$, memilih $f=3$ langsung mengisolasi $X$ tanpa pembagian. Latihan: Tentukan titik fokus paling praktis untuk utang di $t=0$ dan $t=2$ dengan pelunasan tunggal $X$ di $t=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi algoritmik komputer untuk ribuan arus kas berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat independensi Subbab 3.C untuk mempercepat pengerjaan; dirangkum pada Subbab 3.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $f=0$ secara mekanis padahal memilih $f=t_X$ menghemat satu langkah pembagian faktor diskonto.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dan dokumentasi pemilihan $f$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan jawaban akhir yang transparan dengan menyatakan $f$ secara eksplisit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan format jawaban standar yang mencantumkan konvensi bunga, titik fokus terpilih, serta persamaan awal sebelum substitusi angka.</p>
  <h4>Poin bahasan</h4>
  <p>Format dokumentasi empat baris: asumsi bunga, tanggal fokus $f$, bentuk simbolik persamaan nilai, dan verifikasi ringkas. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penulisan baku: 'Menggunakan bunga majemuk efektif $i$ per periode dengan titik fokus $f = t^*$, persamaan nilai adalah $\dots$'.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat laju bunga beserta periode konversinya, nyatakan $f$, tuliskan persamaan, baru tampilkan langkah numerik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Catatan lengkap 'Bunga efektif $i=6\%$ per tahun; titik fokus $f=4$; $2(1{,}06)^3+4(1{,}06)=X(1{,}06)^2+X$'. Latihan: Rapikan pengerjaan tanpa keterangan menjadi catatan empat baris berstandar aktuaria.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas format tabel laporan keuangan formal IFRS/PSAK.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3; mempersiapkan disiplin kerja pada arus kas multi-titik di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menuliskan deretan angka tanpa menyebutkan di tanggal mana persamaan tersebut disetarakan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Arus kas pada beberapa titik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan nilai ke jadwal dengan tiga atau lebih arus kas pada waktu dan besaran yang seluruhnya berbeda, menggunakan pengelompokan dan pencacahan bertahap.</p>

  <details>
  <summary><h3>A. Tiga arus berbeda dalam satu jadwal</h3></summary>
  <p><strong>Catatan:</strong> Menilai total nilai sekarang dari tiga arus berbeda tanpa kesalahan urutan waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $PV_0$ dan $FV_T$ dari tiga arus kas tak seragam secara terstruktur.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur $PV_0 = CF_1 v^{t_1} + CF_2 v^{t_2} + CF_3 v^{t_3}$; hubungan $FV_T = PV_0 (1+i)^T$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (General Cash Flows).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tiga arus $(t_1, CF_1), (t_2, CF_2), (t_3, CF_3)$: $PV_0 = \sum_{k=1}^{3} CF_k (1+i)^{-t_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung faktor diskonto $v^{t_k}$ masing-masing dengan presisi minimal 6 desimal. 2) Kalikan dengan $CF_k$. 3) Jumlahkan seluruh hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $i=5\%$, arus Rp1.200.000 ($t=1$), Rp2.500.000 ($t=2$), dan Rp3.800.000 ($t=4$) memiliki $PV_0 = Rp6.536.700$. Latihan: Hitung $FV_4 = PV_0(1{,}05)^4$ lalu cocokkan dengan akumulasi langsung masing-masing arus ke $t=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penggunaan fungsi `NPV` spreadsheet untuk deret panjang (dibahas sebagai tabel di Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 1–3 ke tiga titik waktu; diterapkan pada contoh kasus Subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan ketiga arus lalu mendiskontokannya dengan rata-rata waktu tanpa pembobotan nominal.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus penjadwalan ulang tiga kewajiban</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tiga utang berbeda menjadi satu atau dua pembayaran pengganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyederhanakan tiga kewajiban yang jatuh tempo berbeda menjadi satu kewajiban tunggal setara pada tanggal pilihan.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip konsolidasi utang; pemisahan arus awal ke satu nilai akumulasi bersama; pengaruh perubahan tanggal bayar tunggal. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (General Cash Flows).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pelunasan tunggal $X$ di $t=f$ memenuhi $X = CF_1(1+i)^{f-t_1} + CF_2(1+i)^{f-t_2} + CF_3(1+i)^{f-t_3}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $f$ sama dengan tanggal pembayaran tunggal, geser ketiga utang ke $f$, lalu jumlahkan seluruhnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga tagihan Rp2.000.000 ($t=0{,}5$), Rp3.000.000 ($t=1$), dan Rp4.000.000 ($t=2$) digabung menjadi satu pembayaran $X$ di $t=1{,}5$ pada $i=8\%$. Eksponennya $+1$, $+0{,}5$, dan $-0{,}5$. Latihan: Hitung nilai numerik $X$ pada contoh tersebut dan bandingkan dengan total nominal Rp9.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya penalti pelunasan dipercepat atau denda keterlambatan tidak dimasukkan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Subbab 4.A ke kasus nyata; diperiksa pada Subbab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membawa ketiga arus ke $t=0$ lalu lupa memajukannya ke tanggal pembayaran tunggal $t=1{,}5$.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil tiga arus dengan dua jalur hitung</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kekeliruan aritmetik pada jadwal multi-titik lewat metode rekursif bertahap (*roll-forward*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi $PV_0$ dan $FV_T$ menggunakan metode bergulir saldo dari satu titik arus ke titik berikutnya.</p>
  <h4>Poin bahasan</h4>
  <p>Metode bergulir $B_{t_k} = B_{t_{k-1}}(1+i)^{t_k - t_{k-1}} + CF_k$ sebagai pembanding independen terhadap penjumlahan tertutup. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (General Cash Flows).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada metode *roll-forward*, saldo akhir $B_T$ harus sama persis dengan $PV_0(1+i)^T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari $B_0 = 0$, tambahkan $CF_1$ di $t_1$, gulir ke $t_2$ dengan $(1+i)^{t_2-t_1}$, tambahkan $CF_2$, ulangi hingga $T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 4.A ($i=5\%$): $B_1 = 1.200.000$; $B_2 = B_1(1{,}05) + 2.500.000 = 3.760.000$; $B_4 = B_2(1{,}05)^2 + 3.800.000 = Rp7.945.400$. Cek $PV_0(1{,}05)^4 = Rp7.945.400$. Latihan: Lakukan *roll-forward* untuk kasus Subbab 4.B.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum membahas tabel amortisasi rinci pokok vs bunga (milik Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyediakan uji silang untuk Subbab 4.B; diringkas menjadi simpulan di Subbab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan saldo pada $t_2$ hanya dengan $(1+i)^1$ saat melompat ke $t_4$ (lupa selisih waktu $4-2=2$).</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan profil arus multi-titik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak waktu arus terbesar terhadap total nilai sekarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali arus dominan (*dominant cash flow*) dalam jadwal tiga atau empat titik dan memprediksi arah perubahan PV bila arus tersebut bergeser.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep bobot nilai sekarang $w_k = PV_k / PV_0$; sensitivitas kualitatif terhadap pergeseran waktu arus terbesar. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (General Cash Flows).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $CF_k \gt  0$, bobot tiap arus $w_k = \frac{CF_k v^{t_k}}{\sum CF_j v^{t_j}}$ memenuhi $\sum w_k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $PV_k$ tiap arus, bagi oleh $PV_0$ untuk memperoleh persentase kontribusi, lalu identifikasi arus terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 4.A, kontribusi $t=4$ (Rp3.126.269) menyumbang lebih dari 48% total PV (Rp6.536.700), sehingga paling menentukan. Latihan: Hitung bobot $w_1, w_2, w_3$ dan pastikan jumlahnya 100%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran durasi Macaulay formal dibahas di Buku 16 dan Buku 24; di sini hanya bobot dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Meringkas makna angka Subbab 4.A–C; diterapkan ke latihan Subbab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira arus terbesar secara nominal pasti tetap menjadi kontributor terbesar setelah didiskonto pada tenor sangat panjang.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan nilai multi-arus</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan translasi soal dengan 4–5 titik waktu ke bentuk persamaan nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan nilai lengkap untuk jadwal dua sisi yang masing-masing memuat minimal dua arus berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan bertingkat tanpa celah: sisi kiri 2–3 arus, sisi kanan 2 arus dengan satu variabel $X$ atau rasio $X$ dan $1{,}5X$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (General Cash Flows).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan umum: $\sum_{j=1}^{p} L_j (1+i)^{f-s_j} = \sum_{k=1}^{q} R_k (1+i)^{f-t_k}$ dengan $p + q \ge 4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua titik waktu unik, pisahkan kiri dan kanan, pilih $f$ paling bersih, lalu tulis persamaan dan selesaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp3.000.000 ($t=0$) dan Rp5.000.000 ($t=2$) dilunasi dengan $X$ ($t=1$), $1{,}5X$ ($t=3$), dan Rp2.000.000 ($t=4$) pada $i=7\%$. Di $f=3$, arus Rp2.000.000 didiskonto 1 periode. Latihan: Tulis dan selesaikan persamaan nilai tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus arus tak terhingga (perpetuitas di Buku 08).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan keterampilan Subbab 4.A–D; dicek ulang titik fokusnya di Subbab 4.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memisahkan pembayaran konstan Rp2.000.000 ke sisi kiri saat mengisolasi koefisien $X$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa titik fokus pada jadwal multi-arus</h3></summary>
  <p><strong>Catatan:</strong> Mencegah salah eksponen ketika jumlah titik waktu mencapai empat atau lebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit persamaan nilai multi-arus menggunakan tabel kecil $(t_k, f-t_k)$ sebelum menghitung.</p>
  <h4>Poin bahasan</h4>
  <p>Audit cepat selisih waktu bertanda; pengecekan simetri tanda untuk arus sebelum dan sesudah $f$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (General Cash Flows).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $t_k \lt  f$ maka $f-t_k \gt  0$; jika $t_k = f$ maka $f-t_k = 0$; jika $t_k \gt  f$ maka $f-t_k \lt  0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tiga kolom: Arus, Tanggal $t_k$, dan Eksponen $f - t_k$. Pastikan seluruh baris mematuhi aturan tanda di atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $f=3$ pada Subbab 4.E: $(0, +3)$, $(2, +1)$, $(1, +2)$, $(3, 0)$, $(4, -1)$. Latihan: Buat tabel audit yang sama bila dipilih $f=1$ dan pastikan tidak ada tanda yang terbalik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan makro spreadsheet untuk audit otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; siap melangkah ke arus campuran positif–negatif di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap arus di $t=4$ masih memiliki eksponen positif hanya karena angkanya lebih besar daripada $f=3$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Nilai sekarang arus campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menangani jadwal yang sekaligus berisi arus kas masuk (positif) dan arus kas keluar (negatif) pada titik waktu berbeda, dengan tetap membedakannya dari analisis NPV/IRR proyek modal di Buku 19.</p>

  <details>
  <summary><h3>A. Contoh kasus arus campuran bertanda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai sekarang bersih dari deretan arus masuk dan keluar yang bergantian tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga konsistensi tanda positif–negatif pada setiap suku arus kas saat menghitung nilai sekarang di $t=0$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi arus bertanda $CF_k \in \mathbb{R}$; efek pemotongan nilai akibat arus keluar di tengah jadwal (Broverman, 2017, §1.5). Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PV_0 = \sum_{k=1}^{m} CF_k (1+i)^{-t_k}$, dengan $CF_k \gt  0$ untuk arus masuk dan $CF_k \lt  0$ untuk arus keluar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Beri tanda $+$ untuk masuk dan $-$ untuk keluar. 2) Diskonto setiap suku sesuai $t_k$. 3) Jumlahkan secara aljabar tanpa mengubah tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $i=12\%$, arus +Rp3.000.000 ($t=1$), -Rp1.000.000 ($t=2$), +Rp5.000.000 ($t=3$), dan +Rp2.000.000 ($t=4$) memberi $PV_0 = Rp6.711.315$. Latihan: Hitung perubahan $PV_0$ bila arus keluar di $t=2$ membesar menjadi -Rp2.500.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kriteria keputusan kelayakan investasi NPV/IRR/PI/Payback (milik Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 4 dari arus searah ke arus campuran; diperiksa di Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai absolut semua arus sehingga arus keluar di $t=2$ justru memperbesar nilai sekarang.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil arus campuran secara terpisah</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan perhitungan $PV(\text{masuk})$ dan $PV(\text{keluar})$ untuk menghindari galat tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi $PV_0$ arus campuran menggunakan identitas $PV_0 = PV_{\text{masuk}} - PV_{\text{keluar}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi dua pos positif; pemeriksaan bahwa selisih harus sama dengan hasil aljabar langsung. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PV_{\text{masuk}} = \sum_{CF_k \gt  0} CF_k v^{t_k}$ dan $PV_{\text{keluar}} = \sum_{CF_k \lt  0} |CF_k| v^{t_k}$, sehingga $PV_0 = PV_{\text{masuk}} - PV_{\text{keluar}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh PV arus positif, jumlahkan magnitudo seluruh PV arus negatif, lalu kurangkan keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 5.A, $PV_{\text{masuk}} = Rp7.508.509$ dan $PV_{\text{keluar}} = Rp797.194$; selisihnya Rp6.711.315 (cocok). Latihan: Terapkan pemisahan ini untuk soal dengan dua arus keluar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perlakuan pajak atas arus kas negatif (di luar cakupan matematika keuangan dasar).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Subbab 5.A; memberi landasan interpretasi di Subbab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $PV_{\text{keluar}}$ dari arus masuk nominal sebelum mendiskonto.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan makna PV positif, nol, dan negatif</h3></summary>
  <p><strong>Catatan:</strong> Menafsirkan arti matematis tanda $PV_0$ terhadap tingkat bunga acuan $i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa $PV_0 \gt  0$ berarti nilai arus masuk melebihi nilai arus keluar pada tingkat bunga $i$, tanpa melebih-lebihkan menjadi teori investasi korporat.</p>
  <h4>Poin bahasan</h4>
  <p>Interpretasi ekonomi $PV_0 \gt  0$, $PV_0 = 0$ (titik impas nilai waktu), dan $PV_0 \lt  0$ pada tingkat bunga patokan $i$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $f=0$, kesetaraan dua sisi tercapai tepat ketika $PV_{\text{masuk}} - PV_{\text{keluar}} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati tanda $PV_0$: jika positif, arus masuk lebih besar pada $i$ tersebut; jika negatif, arus keluar mendominasi pada $i$ tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 5.A, $PV_0 = Rp6.711.315 \gt  0$ pada $i=12\%$, sehingga jadwal masuk melebihi biaya di $t=2$ setelah memperhitungkan bunga $12\%$. Latihan: Tentukan berapa tambahan arus keluar di $t=0$ agar $PV_0$ tepat menjadi $0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko pasar, WACC, atau beta CAPM untuk menentukan laju diskonto $i$.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemeriksaan Subbab 5.B; ditutup lewat dokumentasi pada Subbab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan $PV_0 = 0$ sebagai 'tidak ada uang yang bergerak' alih-alih 'arus masuk dan keluar seimbang secara nilai waktu'.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil arus campuran secara rapi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan tiga baris: PV masuk, PV keluar, dan PV bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan evaluasi arus campuran dalam format yang mudah diperiksa pihak lain.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur ringkasan standar: tanggal asal, laju bunga efektif, PV masuk, PV keluar, PV bersih, dan persentase cakupan. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio nilai masuk terhadap keluar $= PV_{\text{masuk}} / PV_{\text{keluar}}$ (hanya didefinisikan bila $PV_{\text{keluar}} \gt  0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tuliskan ketiga angka sejajar dengan pemisah ribuan konsisten dan beri tanda kurung atau minus yang tegas pada arus keluar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tanggal fokus $t=0$, $i=12\%$: PV masuk Rp7.508.133, PV keluar (Rp797.194), PV bersih Rp6.710.939.' Latihan: Tulis format ringkasan serupa untuk latihan Subbab 5.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pembuatan laporan arus kas akuntansi (PSAK 2).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterbacaan tabel arus kas di Bab 10; ditutup pemeriksaan fokus di Subbab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan hanya angka bersih akhir tanpa mencatat komponen masuk dan keluarnya.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa titik fokus arus campuran</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pergeseran titik fokus tidak mengubah tanda PV bersih selama $i \gt  -1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $FV_T = PV_0(1+i)^T$ selalu mempertahankan tanda yang sama dengan $PV_0$ untuk semua $T$ dan $i \gt  -1$.</p>
  <h4>Poin bahasan</h4>
  <p>Invarian tanda di bawah pengalian faktor positif $(1+i)^f \gt  0$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Karena $(1+i)^f \gt  0$ untuk $i \gt  -1$, maka $\operatorname{sgn}(PV_f) = \operatorname{sgn}(PV_0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $PV_f$ pada salah satu $f \gt  0$, lalu pastikan tandanya identik dengan $PV_0$ dan rasio $PV_f / PV_0 = (1+i)^f$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 5.A, membawa Rp6.711.315 maju ke $t=4$ pada $12\%$ memberi Rp10.560.384 (tetap positif). Latihan: Verifikasi langsung dengan mengakumulasi keempat arus ke $t=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kemungkinan beberapa perubahan tanda yang menghasilkan akar ganda IRR (dibahas singkat Bab 8 dan penuh di Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; menjadi dasar penyederhanaan saldo bersih pada Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahwa arus negatif di akhir periode dapat mengubah tanda nilai sekarang saat hanya tanggal fokus yang dipindahkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Arus masuk dan arus keluar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan penyederhanaan arus kas yang bertumpuk pada tanggal yang sama menjadi saldo bersih ($CF_t^{\text{net}}$) sebelum menyusun persamaan nilai.</p>

  <details>
  <summary><h3>A. Saldo bersih tiap titik waktu</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan beberapa arus yang jatuh pada tanggal sama agar persamaan lebih ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi transaksi harian/bulanan di tanggal $t$ yang sama menjadi satu arus kas bersih tunggal $CF_t^{\text{net}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $CF_t^{\text{net}} = \text{Masuk}_t - \text{Keluar}_t$; efisiensi jumlah suku persamaan nilai. Sumber: [S2] Broverman (2017) §1.3 &amp; §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_t^{\text{net}} = \sum_{a \in \text{masuk di } t} a - \sum_{b \in \text{keluar di } t} b$. Arus dengan $CF_t^{\text{net}} = 0$ dapat dihilangkan dari persamaan nilai.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan semua arus menurut $t$, jumlahkan yang masuk, kurangkan yang keluar, lalu pakai $CF_t^{\text{net}}$ untuk perhitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika di $t=0$ masuk Rp1.500.000 dan keluar Rp4.000.000, maka $CF_0^{\text{net}} = -\text{Rp}2.500.000$. Di $t=1..3$ berturut-turut +Rp2.000.000, +Rp2.000.000, +Rp3.000.000. Pada $i=9\%$, $PV_0 = Rp3.334.773$. Latihan: Hitung $CF_t^{\text{net}}$ jika di $t=2$ terdapat tambahan keluar Rp2.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak boleh menyatukan arus dari tanggal berbeda meskipun berada pada bulan yang sama bila konvensi bunga harian berlaku.</p>
  <h4>Keterkaitan</h4>
  <p>Memperhalus Bab 5 dengan menyederhanakan suku bertumpuk; diterapkan pada Subbab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan arus dari $t=1$ dan $t=2$ menjadi satu saldo bersih padahal ada bunga yang berjalan di antara kedua titik itu.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus dua arus berlawanan di tanggal sama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi hitung memakai arus kotor versus arus bersih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa mendiskonto saldo bersih $CF_t^{\text{net}}$ memberi hasil identik dengan mendiskonto tiap arus kotor secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat distributif perkalian atas penjumlahan $(A_t - B_t) v^t = A_t v^t - B_t v^t$. Sumber: [S2] Broverman (2017) §1.3 &amp; §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$(A_t - B_t)(1+i)^{f-t} = A_t(1+i)^{f-t} - B_t(1+i)^{f-t}$ untuk sembarang $f, t, i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung menggunakan arus kotor, lalu hitung ulang menggunakan saldo bersih, dan bandingkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $t=3$, masuk Rp4.500.000 dan keluar Rp1.500.000 memberi bersih Rp3.000.000. Pada $i=9\%$: $3.000.000/1{,}09^3 = 4.500.000/1{,}09^3 - 1.500.000/1{,}09^3$. Latihan: Tunjukkan kesamaan ini untuk $f=2$ pada jadwal Subbab 6.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan hukum: untuk tujuan audit pajak/kontrak, rincian kotor tetap disimpan dalam lampiran.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip Subbab 6.A; diverifikasi pada Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus transaksi yang saling meniadakan dari catatan riwayat tanpa mencatatnya pada tabel dasar.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil saldo bersih terhadap total bruto</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan identitas rekonsiliasi jumlah bruto untuk menangkap kesalahan entri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa jumlah seluruh $CF_t^{\text{net}}$ sama persis dengan total seluruh arus masuk dikurangi total seluruh arus keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas rekonsiliasi $\sum CF_t^{\text{net}} = \sum \text{Masuk} - \sum \text{Keluar}$. Sumber: [S2] Broverman (2017) §1.3 &amp; §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontrol silang: $\Delta_{\text{cek}} = \sum CF_t^{\text{net}} - (\sum A_t - \sum B_t) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan kolom Masuk, kolom Keluar, dan kolom Bersih; pastikan selisih dua kolom pertama tepat sama dengan kolom ketiga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada jadwal Subbab 6.A, total masuk = $1{,}5+3{,}2+2{,}8+4{,}5 = 12{,}0$ juta; total keluar = $4{,}0+1{,}2+0{,}8+1{,}5 = 7{,}5$ juta; selisih = $4{,}5$ juta = $(-2{,}5+2{,}0+2{,}0+3{,}0)$ juta. Latihan: Cari satu kesalahan entri bila jumlah kolom Bersih tercatat $4{,}2$ juta.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekonsiliasi bank operasional dengan cek beredar tidak termasuk bahasan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memastikan akurasi Subbab 6.A–B; diteruskan ke simpulan di Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuang baris yang bernilai nol sebelum melakukan cek total bruto.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan posisi kas per titik waktu</h3></summary>
  <p><strong>Catatan:</strong> Membaca kapan posisi bersih berubah tanda dari defisit ke surplus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menandai titik waktu terjadinya arus kas bersih negatif dan menyimpulkan kebutuhan likuiditas sementara di titik tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi defisit sementara ($CF_t^{\text{net}} \lt  0$) dan surplus ($CF_t^{\text{net}} \gt  0$) sepanjang garis waktu. Sumber: [S2] Broverman (2017) §1.3 &amp; §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik defisit adalah himpunan $D = \{t_k : CF_{t_k}^{\text{net}} \lt  0\}$; nilai $PV_{\text{defisit}} = \sum_{t \in D} |CF_t^{\text{net}}| v^t$ mengukur dana cadangan hari ini.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar semua $t$ dengan $CF_t^{\text{net}} \lt  0$ dan hitung berapa dana awal di $t=0$ untuk menutupnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 6.A, defisit hanya terjadi di $t=0$ sebesar Rp2.500.000; pada $t=1..3$ selalu surplus. Latihan: Bila di $t=2$ terdapat defisit tambahan Rp1.000.000, hitung dana cadangan tambahan yang diperlukan di $t=0$ pada $i=9\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembiayaan modal kerja jangka pendek atau fasilitas cerukan bank.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi konteks praktis pada angka bersih Subbab 6.C; didokumentasikan pada Subbab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap total nominal surplus menjamin likuiditas di setiap tanggal tanpa melihat kapan defisit muncul.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dalam format tiga kolom</h3></summary>
  <p><strong>Catatan:</strong> Membakukan penyajian arus masuk, arus keluar, dan arus bersih sebelum masuk ke Bab 7.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis ringkasan jadwal arus dengan kolom `t`, `Arus Masuk`, `Arus Keluar`, dan `Saldo Bersih`.</p>
  <h4>Poin bahasan</h4>
  <p>Persiapan menuju tabel arus kas lengkap di Bab 10; disiplin pemisahan catatan bruto dan nilai bersih. Sumber: [S2] Broverman (2017) §1.3 &amp; §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap baris memenuhi `Saldo Bersih = Arus Masuk - Arus Keluar`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun baris urut waktu naik dari $t=0$ sampai $t=T$, isi nol bila salah satu sisi kosong, lalu tambahkan baris total di bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris $t=0$: Masuk Rp1.500.000, Keluar Rp4.000.000, Bersih -Rp2.500.000. Latihan: Lengkapi keempat baris jadwal Subbab 6.A beserta baris total rekonsiliasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup visualisasi grafik batang bertumpuk atau format PDF akuntansi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; menjadi bekal langsung bagi penyederhanaan waktu ekivalen tunggal di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka negatif di kolom Arus Keluar sehingga rumus `Masuk - Keluar` malah menjadi penjumlahan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Waktu ekivalen tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas waktu ekivalen tunggal (equated time atau average due date), baik rumus eksak dengan logaritma maupun aproksimasi rata-rata tertimbang, sesuai Kellison (2009) §2.5.</p>

  <details>
  <summary><h3>A. Satu waktu setara untuk banyak arus</h3></summary>
  <p><strong>Catatan:</strong> Menentukan satu tanggal $t^*$ saat jumlah nominal seluruh pembayaran setara dengan nilai jadwal aslinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan waktu ekivalen eksak dan membandingkannya dengan pendekatan rata-rata tertimbang (*method of equated time*).</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan $\left(\sum CF_k\right) v^{t^*} = \sum CF_k v^{t_k}$; aproksimasi linier $\bar{t} = \frac{\sum t_k CF_k}{\sum CF_k}$; ketaksamaan $t^* \lt  \bar{t}$ (Kellison, 2009, §2.5). Sumber: [S1] Kellison (2009) §2.5 (Method of Equated Time).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t^* = \dfrac{\ln\left(\sum CF_k / PV_0\right)}{\ln(1+i)}$, sedangkan $\bar{t} = \dfrac{\sum t_k CF_k}{\sum CF_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $\sum CF_k$ dan $PV_0$ pada laju $i$. 2) Hitung $t^*$ dengan logaritma. 3) Hitung $\bar{t}$ sebagai pembanding cepat dan verifikasi $t^* \lt  \bar{t}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga pembayaran Rp2.000.000 ($t=1$), Rp3.000.000 ($t=3$), Rp5.000.000 ($t=5$) pada $i=8\%$ memiliki total nominal Rp10.000.000 dan $PV_0 = Rp7.636.265$. Diperoleh $t^* = 3.5041$ tahun, sedangkan $\bar{t} = 3.6000$ tahun. Latihan: Buktikan selisih $\bar{t} - t^*$ membesar bila $i$ dinaikkan ke $15\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas durasi Macaulay obligasi sebagai ukuran kepekaan harga (milik Buku 16 dan 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan penyederhanaan Bab 6; diterapkan ke kasus pelunasan gabungan di Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata tertimbang $\bar{t}$ sebagai nilai eksak tanpa menyadari bahwa $\bar{t}$ selalu terlalu tinggi dibanding $t^*$.</p>
  </details>

  <details>
  <summary><h3>B. Contoh kasus penentuan tanggal bayar tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tanggal jatuh tempo gabungan dari beberapa faktur atau utang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $t^*$ untuk menemukan satu tanggal pelunasan seluruh utang senilai total nominalnya.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi $t^*$ desimal ke bulan dan hari (misal $3{,}47$ tahun $\approx 3$ tahun 5 bulan 19 hari); dampak pembulatan ke hari kalender terdekat. Sumber: [S1] Kellison (2009) §2.5 (Method of Equated Time).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tanggal kalender ekivalen $= \text{tanggal}_0 + \lfloor 365 \cdot t^* \rceil$ hari (konvensi 365 hari/tahun).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t^*$ eksak, ubah pecahan tahun ke hari dengan mengalikan $365$, lalu tambahkan ke tanggal acuan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari Subbab 7.A, $t^* = 3.5041$ tahun setara dengan $\approx 3$ tahun 184 hari setelah $t=0$. Latihan: Hitung tanggal pelunasan tunggal jika dua faktur Rp4.000.000 (6 bulan) dan Rp6.000.000 (18 bulan) digabung pada $i=10\%$ efektif tahunan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hari libur perbankan dan aturan *modified following* tidak diperhitungkan di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Subbab 7.A; diperiksa kembali pada Subbab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan sisa desimal tahun dengan $12$ lalu memperlakukannya sebagai hari alih-alih bulan.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa hasil waktu ekivalen</h3></summary>
  <p><strong>Catatan:</strong> Menguji $t^*$ ke dalam persamaan nilai asli untuk memastikan kesetaraan tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji $t^*$ dan $\bar{t}$ dengan memasukkan keduanya kembali ke sisi kanan persamaan nilai.</p>
  <h4>Poin bahasan</h4>
  <p>Verifikasi galat nominal pada $t^*$ vs galat yang muncul bila memakai $\bar{t}$ sebagai pengganti. Sumber: [S1] Kellison (2009) §2.5 (Method of Equated Time).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila $t^*$ tepat, maka $\left(\sum CF_k\right)(1+i)^{-t^*} - PV_0 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $t^*$ ke faktor $(1+i)^{-t^*}$, kalikan dengan $\sum CF_k$, lalu bandingkan dengan $PV_0$ dan lakukan hal sama untuk $\bar{t}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $t^*=3.5041$ pada Subbab 7.A, $10.000.000(1{,}08)^{-t^*} = Rp7.636.265$ (tepat sama dengan $PV_0$). Jika memakai $\bar{t}=3.6000$, hasilnya hanya Rp7.580.092 (terlalu kecil!). Latihan: Hitung selisih rupiah antara kedua nilai tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas koreksi orde dua dengan variansi waktu pada deret Taylor.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 7.B; diringkas sebagai kaidah di Subbab 7.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji substitusi karena menganggap rumus $\bar{t}$ sudah cukup dekat untuk semua nilai bunga.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan hubungan $t^*$ dan rata-rata tertimbang</h3></summary>
  <p><strong>Catatan:</strong> Memahami secara konseptual mengapa $t^*$ selalu lebih kecil dari $\bar{t}$ untuk $i \gt  0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan intuisi matematis ketaksamaan Jensen pada fungsi eksponensial $v^t = e^{-\delta t}$ yang cembung.</p>
  <h4>Poin bahasan</h4>
  <p>Kecembungan fungsi $f(t) = v^t$; implikasi $E[v^T] \gt  v^{E[T]}$ untuk arus tak serentak (Kellison, 2009, §2.5). Sumber: [S1] Kellison (2009) §2.5 (Method of Equated Time).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $CF_k \gt  0$ tidak seluruhnya di titik waktu sama dan $i \gt  0$: $t_{\min} \lt  t^* \lt  \bar{t} \lt  t_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi sifat cembung $f''(t) = (\ln v)^2 v^t \gt  0$, lalu terapkan ketaksamaan Jensen dengan bobot $w_k = CF_k / \sum CF_j$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $t=0$ dan $t=2$ sama besar pada $i=10\%$, $\bar{t}=1$, namun $(1 + 1{,}1^{-2})/2 = 0{,}91322 \gt  1{,}1^{-1} = 0{,}90909$, sehingga $t^* = 0{,}9546 \lt  1$. Latihan: Jelaskan apa yang terjadi pada $t^*$ saat $i \to 0^+$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal analisis real tentang ketaksamaan Jensen tidak diuraikan panjang (lihat Buku Kalkulus).</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan Subbab 7.A–C; diterapkan ke latihan Subbab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bahwa $t^*$ dan $\bar{t}$ hanya berbeda karena kesalahan pembulatan kalkulator.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan waktu tak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan variasi soal waktu ekivalen ketika arus tunggalnya bukan sebesar $\sum CF_k$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan $\sum CF_k v^{t_k} = S v^{t^*}$ untuk sembarang nilai target $S \gt  0$.</p>
  <h4>Poin bahasan</h4>
  <p>Generalisasi $t^* = \frac{\ln(S / PV_0)}{\ln(1+i)}$; pemeriksaan syarat kelayakan $t^* \ge 0$ bila $S \ge PV_0$. Sumber: [S1] Kellison (2009) §2.5 (Method of Equated Time).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Solusi waktu positif ada jika dan hanya jika $S \gt  PV_0$ (untuk $i \gt  0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $PV_0$ sisi kiri, bentuk rasio $S / PV_0$, ambil logaritma natural kedua sisi, lalu bagi oleh $\ln(1+i)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika jadwal Subbab 7.A ($PV_0 = Rp7.636.265$) ingin dilunasi dengan satu pembayaran $S = $ Rp11.000.000 pada $i=8\%$, maka $t^* = \ln(11.000.000/7636264.56)/\ln(1{,}08) = 4.7425$ tahun. Latihan: Tentukan apakah $S = $ Rp7.000.000 memiliki solusi $t^* \ge 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus bunga majemuk dengan lompatan suku bunga di tengah periode.</p>
  <h4>Keterkaitan</h4>
  <p>Melatih fleksibilitas rumus Subbab 7.A; diverifikasi di Subbab 7.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil logaritma dari nilai negatif atau lupa mensyaratkan $S \ge PV_0$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa titik fokus pada waktu tak diketahui</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pemilihan titik fokus tidak mempersulit isolasi variabel $t^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa $f=0$ selalu menjadi pilihan terbaik ketika mencari waktu tak diketahui $t^*$.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan $f=0$ (mengisolasi $(1+i)^{-t^*}$) dibanding $f=T$ yang justru mengacaukan pangkat. Sumber: [S1] Kellison (2009) §2.5 (Method of Equated Time).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di $f=0$, seluruh $PV_0$ menjadi konstanta numerik tunggal sehingga $t^*$ cukup muncul di satu suku $S(1+i)^{-t^*}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $f=0$ sebelum mulai, evaluasi semua arus diketahui ke $t=0$, baru selesaikan $t^*$ dengan logaritma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memakai $f=0$ menghasilkan bentuk ringkas $PV_0 = S(1+i)^{-t^*}$ tanpa harus mendefinisikan ulang variabel selisih $T - t^*$. Latihan: Bandingkan jumlah langkah aljabar antara $f=0$ dan $f=5$ pada latihan Subbab 7.E.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus pembayaran berkala tak diketahui $n$ (milik Buku 06–07).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; menjadi transisi menuju variabel tak diketahui kedua (laju bunga $i$) di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik fokus yang masih memuat $t^*$ di dalam lebih dari satu eksponen.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Tingkat pengembalian dari persamaan nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara mencari tingkat bunga efektif implisit $i$ dari persamaan nilai sederhana (kuadratik atau interpolasi linear), tanpa mengambil alih teori IRR multi-proyek di Buku 19.</p>

  <details>
  <summary><h3>A. Contoh kasus mencari bunga implisit $i$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju bunga efektif dari dua arus pembayaran yang menyeimbangkan satu pinjaman awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan nilai dua periode menjadi persamaan kuadrat dalam $v = (1+i)^{-1}$ dan memilih akar positif yang masuk akal secara ekonomi.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi $v = (1+i)^{-1}$; rumus kuadrat $av^2 + bv + c = 0$; pemilihan akar $0 \lt  v \lt  1$ (Kellison, 2009, §2.6). Sumber: [S1] Kellison (2009) §2.6 (Unknown Interest Rate).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $L = R_1 v + R_2 v^2$, diskriminan $\Delta = R_1^2 + 4 R_2 L \gt  0$ menjamin tepat satu akar positif $v = \dfrac{-R_1 + \sqrt{R_1^2 + 4 R_2 L}}{2 R_2}$, lalu $i = v^{-1} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis persamaan nilai di $f=0$. 2) Susun dalam bentuk kuadratik $R_2 v^2 + R_1 v - L = 0$. 3) Ambil akar positif $v$. 4) Konversi $i = 1/v - 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp10.000.000 ($t=0$) dilunasi Rp5.000.000 ($t=1$) dan Rp7.000.000 ($t=2$). Persamaan $7v^2 + 5v - 10 = 0$ memberi $v = 0.890304$, sehingga $i = 12.3212\%$ per tahun. Latihan: Cari $i$ jika pembayaran kedua dinaikkan menjadi Rp8.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas solusi polinomial derajat $\ge 3$ secara umum atau aturan tanda Descartes untuk multi-IRR (dibahas di Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan konsep variabel tak diketahui Bab 7 ke laju bunga $i$; diverifikasi di Subbab 8.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan akar negatif persamaan kuadrat atau lupa mengonversi $v$ kembali menjadi $i = v^{-1} - 1$.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil bunga implisit dengan interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan interpolasi linear sebagai pembanding cepat atau metode untuk 3+ arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek akar $i$ melalui dua nilai uji yang mengapit nol (*bracketing*) dan menghitung estimasi interpolasi linear.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi fungsi $g(i) = PV_{\text{masuk}}(i) - PV_{\text{keluar}}(i)$; syarat pengapitan $g(i_1) \gt  0 \gt  g(i_2)$; rumus interpolasi linear. Sumber: [S1] Kellison (2009) §2.6 (Unknown Interest Rate).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$i \approx i_1 + (i_2 - i_1) \dfrac{g(i_1)}{g(i_1) - g(i_2)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $g(i)$ di dua titik bulat terdekat (misal $10\%$ dan $15\%$), pastikan tandanya berlawanan, lalu terapkan rumus interpolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 8.A, $g(12\%) = 5/1{,}12 + 7/1{,}12^2 - 10 = 0.044643$ dan $g(13\%) = -0.093194$. Interpolasi linear memberi $i \approx 12\% + 1\% \times \frac{g(12\%)}{g(12\%)-g(13\%)} = 12.3239\%$. Latihan: Persempit selang ke $12{,}5\%$ dan $12{,}6\%$ lalu hitung ulang.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode Newton-Raphson atau fungsi `IRR`/`RATE` spreadsheet tidak dibahas panjang pada bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 8.A; disimpulkan pada Subbab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan ekstrapolasi di luar selang pengapitan $[i_1, i_2]$ padahal kelengkungan $g(i)$ membuat galat membesar.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan keunikan dan makna bunga implisit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan satu tingkat bunga unik ada dan bagaimana membandingkannya dengan suku bunga pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa bila semua arus masuk terjadi setelah arus keluar tunggal di $t=0$ dan total nominal masuk melebihi keluar, solusi $i \gt  0$ pasti tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Kemonotonan ketat $g'(i) \lt  0$ untuk arus kas konvensional; perbandingan $i$ implisit vs bunga pinjaman bank. Sumber: [S1] Kellison (2009) §2.6 (Unknown Interest Rate).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $CF_0 \lt  0$ dan $CF_k \ge 0$ ($k \ge 1$) dengan $\sum CF_k \gt  |CF_0|$, $g(0) \gt  0$, $\lim_{i\to\infty} g(i) = CF_0 \lt  0$, dan $g'(i) \lt  0$ menjamin tepat satu akar positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh $CF_k$ ($k\ge 1$) bertanda sama; bila ya, akar $i$ yang ditemukan bersifat tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 8.A, $i = 12.3212\%$ adalah satu-satunya tingkat pengembalian positif. Bila alternatif deposito hanya $6\%$, skema ini memberikan imbal hasil tahunan lebih tinggi secara matematis. Latihan: Tentukan apakah arus $(-10, +6, +3)$ memiliki bunga implisit positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menilai risiko gagal bayar penerbit pembayaran atau likuiditas sekunder.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup interpretasi Subbab 8.A–B; dirapikan menjadi dokumentasi di Subbab 8.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan bunga implisit pasti menguntungkan secara finansial tanpa memeriksa risiko arus kas masa depan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil pencarian bunga implisit</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan laju bunga efektif implisit lengkap dengan satuan periode dan galat residu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melaporkan hasil $i$ sampai ketelitian dua hingga empat desimal persen disertai verifikasi nilai $g(i) \approx 0$.</p>
  <h4>Poin bahasan</h4>
  <p>Satuan wajib: '% efektif per tahun' atau '% efektif per periode'; pencatatan residu rupiah saat substitusi balik. Sumber: [S1] Kellison (2009) §2.6 (Unknown Interest Rate).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu $r = \left|g(i_{\text{laporan}})\right|$ dinyatakan dalam satuan rupiah untuk menunjukkan tingkat ketelitian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai $i$, periode berlakunya, metode yang digunakan (kuadratik atau interpolasi), dan residu $g(i)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Tingkat bunga efektif implisit $i = 12.3212\%$ per tahun (metode kuadratik dalam $v$, residu $g(i) \lt  $ Rp1).' Latihan: Tulis laporan lengkap untuk hasil latihan Subbab 8.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konversi wajib ke APR/APY regulasi kredit konsumen.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga konsistensi dokumentasi lintas bab; diperiksa titik fokusnya di Subbab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan $i = 12{,}5\%$ tanpa menyebutkan apakah itu per tahun, per semester, atau per bulan.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa titik fokus pada pencarian $i$</h3></summary>
  <p><strong>Catatan:</strong> Menjamin bahwa persamaan nilai untuk mencari $i$ bebas dari pangkat pecahan yang tidak perlu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggeser titik fokus ke $t=0$ atau $t=T$ agar pangkat terbesar pada $v$ atau $(1+i)$ sekecil mungkin.</p>
  <h4>Poin bahasan</h4>
  <p>Kesetaraan akar antara persamaan di $f=0$ (polinomial dalam $v$) dan $f=T$ (polinomial dalam $x = 1+i$). Sumber: [S1] Kellison (2009) §2.6 (Unknown Interest Rate).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan $\sum CF_k v^{t_k} = 0$ oleh $x^T = (1+i)^T$ memberi polinomial $\sum CF_k x^{T-t_k} = 0$ dengan himpunan akar positif yang identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $f=0$ untuk memakai $v$ atau $f=T$ untuk memakai $x=1+i$, pastikan semua eksponen bilangan bulat non-negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 8.A, $f=2$ memberi $10x^2 - 5x - 7 = 0$ yang akarnya $x = 1{,}1255$ langsung sama dengan $1+i$. Latihan: Selesaikan $10x^2 - 5x - 7 = 0$ dan pastikan nilainya sama persis dengan $i$ di Subbab 8.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan faktorisasi polinomial tingkat lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; mempersiapkan persamaan dua variabel di Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis campuran $v$ dan $(1+i)$ tanpa mengganti semuanya ke satu variabel sebelum memakai rumus kuadrat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Persamaan nilai dengan dua variabel</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan dua nilai pembayaran tak diketahui $(X, Y)$ ketika satu persamaan nilai dipasangkan dengan satu kendala tambahan (jumlah, selisih, atau rasio).</p>

  <details>
  <summary><h3>A. Contoh kasus dua variabel dengan satu kendala</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan sistem dua persamaan linear untuk dua pembayaran tak diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerjemahkan syarat tambahan seperti '$X + Y = K$' atau '$Y = 2X$' bersama persamaan nilai untuk menemukan $X$ dan $Y$ secara unik.</p>
  <h4>Poin bahasan</h4>
  <p>Sistem linear $2 \times 2$: persamaan nilai $aX + bY = C$ dan kendala tambahan $pX + qY = K$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Determinan sistem $\Delta = aq - bp \ne 0$ menjamin solusi unik $(X, Y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Tulis persamaan nilai dalam $X$ dan $Y$ di $f$ pilihan. 2) Tulis kendala tambahan. 3) Gunakan substitusi atau eliminasi untuk memperoleh $X$ dan $Y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp10.000.000 ($t=0$) dilunasi oleh $X$ ($t=1$) dan $Y$ ($t=3$) pada $i=10\%$ dengan syarat total nominal $X + Y = $ Rp12.000.000. Diperoleh $X = Rp6.238.095$ dan $Y = Rp5.761.905$. Latihan: Selesaikan ulang bila syarat berubah menjadi $Y = 1{,}5 X$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem persamaan lebih dari dua variabel atau pemrograman linear optimasi (dibahas di Buku Matematika Terapan).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas persamaan satu variabel Bab 2 ke dua variabel; diverifikasi di Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan dua variabel $(X, Y)$ hanya dari satu persamaan nilai tanpa memakai kendala kedua.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil sistem dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pasangan $(X, Y)$ memenuhi kedua persamaan sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi solusi $(X, Y)$ baik pada persamaan kendala nominal maupun pada persamaan nilai di titik fokus lain.</p>
  <h4>Poin bahasan</h4>
  <p>Uji ganda: (1) uji kendala $pX + qY = K$; (2) uji kesetaraan nilai di $f' \ne f$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedua syarat harus lolos serentak: $|pX + qY - K| \approx 0$ dan $|PV_{\text{baru}}(f') - PV_{\text{lama}}(f')| \approx 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $X$ dan $Y$ ke kendala pertama, lalu hitung nilai sekarang keduanya di $f=0$ dan bandingkan dengan utang awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Cek kendala: $Rp6.238.095 + Rp5.761.905 = Rp12.000.000$. Cek PV di $t=0$: $X/1{,}1 + Y/1{,}1^3 = Rp10.000.000$. Latihan: Periksa syarat non-negatif $X \gt  0, Y \gt  0$ pada latihan Subbab 9.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis sensitivitas terhadap perubahan koefisien kendala (lihat Bab 19).</p>
  <h4>Keterkaitan</h4>
  <p>Mengamankan keakuratan Subbab 9.A; mengarah ke simpulan di Subbab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek $X + Y = 12.000.000$ tanpa mengecek kembali nilai sekarangnya pada $i=10\%$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kelayakan dan syarat tanda solusi</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah solusi matematis $(X, Y)$ juga layak secara ekonomi ($X \ge 0, Y \ge 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi kondisi batas ketika kendala nominal terlalu kecil atau terlalu besar sehingga menghasilkan pembayaran negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang layak untuk $K = X + Y$: harus berada di antara $C(1+i)^{t_1}$ dan $C(1+i)^{t_2}$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh Subbab 9.A, untuk $X \ge 0$ dan $Y \ge 0$, nilai $K$ harus memenuhi $10.000.000(1{,}1)^1 \le K \le 10.000.000(1{,}1)^3$, yakni Rp11.000.000 $\le K \le$ Rp13.310.000.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas bawah (semua dibayar di $t_1$) dan batas atas (semua dibayar di $t_2$), lalu pastikan $K$ berada di antara keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena $K = $ Rp12.000.000 berada di antara Rp11.000.000 dan Rp13.310.000, maka pasti $X \gt  0$ dan $Y \gt  0$. Latihan: Tentukan apa yang terjadi jika kontrak meminta $K = $ Rp10.500.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas restrukturisasi dengan penghapusan utang (*haircut* pokok).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis Subbab 9.A–B; dirapikan di Subbab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima nilai $X$ negatif sebagai 'pembayaran masuk' tanpa memeriksa maksud kontrak pelunasan.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil dua variabel dengan jelas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan $(X, Y)$, tanggal bayar masing-masing, serta bukti kedua syarat terpenuhi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum hasil sistem dua variabel dalam satu blok jawaban ringkas dan lengkap.</p>
  <h4>Poin bahasan</h4>
  <p>Format ringkas: nilai $X$ di $t_1$, nilai $Y$ di $t_2$, total nominal, dan konfirmasi $PV_0 = L_0$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada keterlacakan pasangan $(t_1, X)$ dan $(t_2, Y)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan urutan pembayaran berdasarkan waktu, sertakan laju bunga efektif, dan cantumkan nilai cek kendala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Jadwal pelunasan ($i=10\%$): $X = Rp6.238.095$ di $t=1$, $Y = Rp5.761.905$ di $t=3$; total Rp12.000.000; PV = Rp10.000.000.' Latihan: Tulis ringkasan serupa untuk kasus rasio $Y = 2X$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ekspor format dokumen perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun kebiasaan pelaporan; diperluas dengan latihan pada Subbab 9.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar label $X$ dan $Y$ pada kesimpulan akhir sehingga jadwal bayar besar jatuh pada tanggal yang salah.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan nilai dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Melatih variasi kendala selisih ($Y - X = D$) dan persentase ($Y = 1{,}2X$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan minimal dua variasi kendala berbeda tanpa bingung saat memsubstitusi.</p>
  <h4>Poin bahasan</h4>
  <p>Kendala selisih tetap $Y - X = D$; kendala pertumbuhan tetap $Y = (1+g)X$; kendala batas maksimum $X \le M$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $Y - X = D$, substitusi $Y = X + D$ menghasilkan $X = \frac{C - D v^{t_2}}{v^{t_1} + v^{t_2}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi hubungan antara $X$ dan $Y$, nyatakan satu variabel dalam variabel lain, lalu selesaikan persamaan nilai tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp10.000.000 ($t=0$) dilunasi $X$ ($t=1$) dan $Y = X + 2.000.000$ ($t=2$) pada $i=8\%$. Di $f=0$: $10 = X v + (X+2) v^2$. Latihan: Selesaikan untuk $X$ dan $Y$ lalu uji hasilnya di $f=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sistem non-linear dalam $i$ dan $X$ sekaligus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; mengarah pada sistematisasi tabel di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan konstanta selisih $D$ dengan faktor diskonto $v^{t_2}$ saat memsubstitusi $Y = X + D$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Tabel arus kas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun format tabel arus kas standar untuk menghitung nilai sekarang maupun nilai akumulasi banyak arus secara rapi, auditable, dan mudah direplikasi di lembar kerja.</p>

  <details>
  <summary><h3>A. Kolom waktu dan konvensi satuan</h3></summary>
  <p><strong>Catatan:</strong> Merancang kolom indeks waktu agar siap dipakai untuk perhitungan faktor diskonto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan kolom `t` (tahun/periode) dan `f - t` (selisih menuju titik fokus) secara konsisten untuk seluruh baris jadwal.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom wajib waktu: nomor baris, tanggal kalender (opsional), waktu $t_k$, dan eksponen $f - t_k$. Sumber: [S2] Broverman (2017) §1.3–§1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika satuan $t$ dalam bulan sementara bunga efektif tahunan $i$, tambahkan kolom $t_{\text{thn}} = t_{\text{bln}} / 12$ sebelum menghitung $(1+i)^{f-t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat header kolom dengan satuan tertulis jelas di dalam kurung, misal `t (tahun)`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris 1..4 memiliki `t (tahun)`: `0`, `1`, `2`, `3`; bila $f=0$, maka `f - t` adalah `0`, `-1`, `-2`, `-3`. Latihan: Rancang kolom waktu untuk arus pada bulan ke-0, 4, 9, dan 15 dalam satuan tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembuatan fungsi tanggal otomatis VBA/Excel lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyistematiskan diagram Bab 1.C dan Bab 6.E; dilengkapi kolom nilai di Subbab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur baris bersatuan bulan dan baris bersatuan tahun di kolom `t` yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Kolom nilai dan faktor waktu</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan kolom arus nominal, faktor diskonto/akumulasi, dan nilai setara pada titik fokus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang hubungan antar-kolom sehingga setiap baris menghasilkan kontribusi nilai yang dapat langsung dijumlahkan.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: `CF_t` (Rupiah), `Faktor (1+i)^(f-t)`, `Nilai di f`, dan `Kumulatif`. Sumber: [S2] Broverman (2017) §1.3–§1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Nilai di } f = CF_t \times (1+i)^{f-t}$; $\text{Total} = \sum \text{Nilai di } f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertahankan minimal 6 digit desimal pada kolom `Faktor` agar pembulatan kolom `Nilai di f` akurat hingga rupiah terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $i=6\%$ dan $f=0$: $t=2$, `CF_2` = Rp2.500.000, `Faktor` = $1{,}06^{-2} = 0{,}889996$, `Nilai di f` = Rp2.224.991. Latihan: Lengkapi kolom `Faktor` untuk $t=0, 1, 2, 3$ pada $i=6\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel amortisasi pokok/bunga pinjaman (milik Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kolom waktu Subbab 10.A; diisi penuh pada Subbab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan faktor diskonto ke 2 desimal (`0,89`) pada tabel sehingga akumulasi galat membesar.</p>
  </details>

  <details>
  <summary><h3>C. Contoh pengisian tabel lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membangun satu tabel empat baris utuh dari input hingga jumlah akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi tabel arus kas dari jadwal campuran dan memperoleh total PV bersih yang terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengisian baris demi baris jadwal: $(-5\text{jt}, +2\text{jt}, +2{,}5\text{jt}, +1{,}8\text{jt})$ pada $i=6\%$ dengan $f=0$. Sumber: [S2] Broverman (2017) §1.3–§1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah kolom `Nilai di f` harus sama dengan $PV_0$ analitik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi `t`, isi `CF_t`, hitung `Faktor`, kalikan ke `Nilai di f`, lalu isi kolom `Kumulatif` berjalan dari baris pertama ke baris terakhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Total nominal = +Rp1.300.000; $PV_0$ bersih di $f=0$ pada $i=6\%$ = Rp623.098. Latihan: Ulangi pengisian tabel yang sama untuk $f=3$ dan pastikan baris total = $PV_0 \times 1{,}06^3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus ratusan baris berbasis kode Python (opsional pada bab lanjutan).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 10.A–B; diuji silang pada Subbab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan arus di $t=0$ ke kolom `Kumulatif` sehingga nilai akhir meleset sebesar Rp5.000.000.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil tabel dengan cek silang baris dan kolom</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan kontrol integritas aritmetik pada tabel arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan jumlah kolom `Nilai di f` selalu sama dengan nilai terakhir kolom `Kumulatif` dan tidak ada sel yang tertinggal.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga cek integritas tabel: (1) total masuk - keluar = total nominal; (2) akhir kumulatif = jumlah nilai di $f$; (3) faktor $t=f$ bernilai tepat $1{,}000000$. Sumber: [S2] Broverman (2017) §1.3–§1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rekonsiliasi: $\sum_{k=0}^{n} \text{Nilai}_k = \text{Kumulatif}_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan angka sudut kanan bawah dengan jumlah vertikal kolom `Nilai di f`, dan pastikan baris dengan $t=f$ tidak berubah nilainya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 10.C, baris terakhir `Kumulatif` = Rp623.098, cocok dengan jumlah vertikal kolom `Nilai di f`. Latihan: Temukan satu baris yang faktornya terbalik pada tabel tiruan yang diberikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup fitur *Data Validation* atau *Conditional Formatting* perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 10.C; siap dipakai untuk latihan Subbab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin nilai kolom `Faktor` tanpa mengunci sel laju bunga `$i$` ketika menggunakan lembar kerja.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan nilai dari tabel</h3></summary>
  <p><strong>Catatan:</strong> Membaca tabel berkolom `Nilai di f` untuk langsung mengisolasi variabel $X$ yang terselip di salah satu baris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi baris dengan arus tak diketahui sebagai '$1 \cdot X$' lalu membagi total diketahui oleh faktor diskonto baris $X$.</p>
  <h4>Poin bahasan</h4>
  <p>Representasi linear satu baris tak diketahui di dalam tabel; isolasi `X = -Total_diketahui / Faktor_X`. Sumber: [S2] Broverman (2017) §1.3–§1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila `Total = 0`, maka $X \cdot (1+i)^{f-t_X} + \sum_{k\ne X} CF_k(1+i)^{f-t_k} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi `Nilai di f` untuk semua baris diketahui, jumlahkan sebagai $S$, lalu hitung $X = -S / \text{Faktor}_X$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tabel Subbab 10.C, jika arus di $t=3$ diganti $X$ dan kita ingin $PV_0 = 0$, maka $X = -(-888216.45) \times 1{,}06^3 = Rp1.057.880$. Latihan: Hitung $X$ jika targetnya berada di $t=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan solver otomatis untuk mencari banyak variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan tabel dengan konsep pemecahan variabel Bab 2; dicek di Subbab 10.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa tanda minus saat memindahkan $S$ ke ruas kanan persamaan $X \cdot F_X + S = 0$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa titik fokus pada tabel multi-kolom</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi satu parameter $f$ global di seluruh rumus baris tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti satu sel parameter $f$ dan memverifikasi bahwa seluruh baris di bawahnya bergerak serempak ke tanggal baru tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan sel parameter ($i$ dan $f$) dari sel data transaksi. Sumber: [S2] Broverman (2017) §1.3–§1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio `Total(f2) / Total(f1)` harus tepat bernilai $(1+i)^{f_2 - f_1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji tabel dengan mengubah $f$ dari $0$ ke $3$, lalu cek apakah total baru tepat $(1+i)^3$ kali total lama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari $f=0$ ke $f=3$ pada $i=6\%$, total tabel Subbab 10.C berubah dari Rp623.098 menjadi Rp742.120. Latihan: Verifikasi perpindahan dari $f=3$ ke $f=1$ menghasilkan faktor $1{,}06^{-2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel arus kas dengan struktur bunga *spot rate* berjenjang (dibahas di Buku 16 dan 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; mempersiapkan pemetaan kesalahan umum di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah nilai $f$ secara manual hanya pada dua baris pertama tetapi membiarkan dua baris terakhir tetap memakai $f$ lama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum persamaan nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkatalogkan empat kelas kesalahan paling sering dalam menyusun dan menghitung persamaan nilai — arus terlewat, salah tanda, salah titik fokus, serta ketidaksesuaian satuan — lengkap dengan cara mendeteksi dan memperbaikinya.</p>

  <details>
  <summary><h3>A. Melupakan arus di satu titik waktu</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi arus kecil, uang muka di $t=0$, atau biaya penutup di $t=T$ yang tidak masuk ke persamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah penghilangan suku dengan mencocokkan cacah peristiwa di narasi soal terhadap cacah suku dalam persamaan nilai.</p>
  <h4>Poin bahasan</h4>
  <p>Teknik pencacahan satu-ke-satu antara kalimat kontrak dan suku persamaan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlu: $|\{\text{peristiwa kas unik}\}| = |\{\text{suku } CF_k\}|$ (sebelum penyederhanaan saldo bersih).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri nomor urut pada setiap angka uang di soal, coret tiap nomor hanya setelah sukunya tertulis di persamaan nilai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp10.000.000 dengan uang muka Rp1.500.000 di $t=0$ dan 2 cicilan di $t=1, 2$ harus memiliki 4 pos awal (atau bersih Rp8.500.000 di $t=0$). Latihan: Temukan arus yang hilang pada persamaan soal cerita pendek yang diberikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kesalahan pencatatan akuntansi non-kas seperti depresiasi.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum pola salah dari Bab 1–10; diikuti kesalahan tanda di Subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan hanya arus cicilan masa depan dan lupa memotong uang muka di $t=0$.</p>
  </details>

  <details>
  <summary><h3>B. Salah tanda arus masuk dan arus keluar</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pembalikan tanda $+$ dan $-$ saat memindahkan suku lintas tanda sama dengan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki kesalahan tanda dengan memisahkan sisi kiri (kewajiban) dan sisi kanan (pembayaran) secara disiplin.</p>
  <h4>Poin bahasan</h4>
  <p>Pola galat pindah ruas; pembalikan tanda saat menjumlahkan arus campuran. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan tanda satu arus sebesar $CF_k$ menimbulkan galat total sebesar $2 |CF_k| (1+i)^{f-t_k}$ (dua kali nilai arus tersebut!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji perubahan tanda dengan membandingkan hasil terhadap taksiran batas atas/bawah dari Subbab 1.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pembayaran keluar Rp1.000.000 di $t=0$ keliru ditulis $+1.000.000$, nilai PV meleset Rp2.000.000 lebih besar. Latihan: Tunjukkan berapa galat PV pada $i=8\%$ jika arus masuk Rp3.000.000 di $t=2$ salah ditulis negatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konvensi tanda positif/negatif pada kalkulator finansial BA II Plus secara spesifik (cukup disinggung prinsip umumnya).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 11.A; dilanjutkan dengan kesalahan titik fokus di Subbab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira selisih akibat salah tanda hanya sebesar satu kali nilai arus tersebut.</p>
  </details>

  <details>
  <summary><h3>C. Salah memilih atau mencampur titik fokus</h3></summary>
  <p><strong>Catatan:</strong> Mengenali persamaan 'hibrida' yang menggabungkan arus pada dua tanggal berbeda dalam satu kesetaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperbaiki eksponen yang terbalik atau tercampur agar seluruh suku mematuhi satu titik fokus $f$ tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi jumlah `t_k + eksponen` yang tidak seragam; salah arah eksponen saat mendiskonto. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku $CF_k(1+i)^e$ berada tepat di tanggal $t_k + e$; persamaan sah hanya bila seluruh nilai $t_k + e$ sama persis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $t_k + e$ untuk setiap suku di kedua ruas. Suku yang angkanya berbeda adalah sumber kesalahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada persamaan $10 = X(1{,}08)^1 + 4(1{,}08)^{-2}$ (dengan $X$ di $t=1$, $4$ di $t=2$), nilai $t_k + e$ adalah $0, 2, 0$ — jelas suku $X$ salah arah eksponen (seharusnya $(1{,}08)^{-1}$). Latihan: Audit persamaan 5 suku dan perbaiki semua eksponen keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas salah pilih metode bunga (sederhana vs majemuk) secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 11.B; dikumpulkan menjadi prosedur perbaikan di Subbab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca eksponen positif hanya dari urutan kiri ke kanan kalimat soal alih-alih posisi waktu relatif terhadap $f$.</p>
  </details>

  <details>
  <summary><h3>D. Cara sistematis memperbaiki persamaan keliru</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur diagnostik empat langkah untuk menemukan baris pertama yang salah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi pengerjaan yang gagal tanpa menghapus seluruh lembar kerja dari nol.</p>
  <h4>Poin bahasan</h4>
  <p>Alur koreksi: (1) cek satuan $i$ vs $t$; (2) cek cacah arus; (3) cek tanda; (4) cek $t_k + e = f$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila hasil keliru tidak terjawab oleh keempat langkah di atas, periksa presisi pembulatan antara dan urutan operasi hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai baris pertama yang melanggar aturan, perbaiki baris tersebut, lalu hitung ulang ke bawah secara berurutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat seorang siswa memperoleh $X$ terlalu besar 10 kali lipat, cek langkah (1) langsung mengungkap $i=0{,}8$ (80%) alih-alih $i=0{,}08$ (8%). Latihan: Diagnosa dan perbaiki tiga contoh pengerjaan keliru berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *debugging* kode skrip keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 11.A–C; ditutup audit fokus di Subbab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti-ganti titik fokus saat hasil terasa aneh padahal akar masalahnya adalah salah desimal bunga.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ulang titik fokus sesudah perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perbaikan satu suku tidak merusak konsistensi suku lainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi kembali keselarasan eksponen dan melakukan uji substitusi balik setelah melakukan revisi.</p>
  <h4>Poin bahasan</h4>
  <p>Audit pasca-revisi; pencatatan perbandingan hasil sebelum dan sesudah perbaikan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh suku hasil perbaikan wajib memenuhi $t_k + e = f$ dan lolos uji substitusi balik pada $f' \ne f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah memperbaiki, cek ulang semua eksponen dari kiri ke kanan, hitung ulang $X$, lalu uji pada $f'=0$ atau $f'=T$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah memperbaiki $X(1{,}08)^1$ menjadi $X(1{,}08)^{-1}$ pada Subbab 11.C, nilai $t_k+e$ menjadi $(0, 0, 0)$ dan $X = (10 - 4/1{,}08^2) \times 1{,}08 = 7{,}096$. Latihan: Verifikasi $X$ tersebut pada $f'=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup revisi dokumen kontrak legal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; siap masuk ke rangkaian latihan komprehensif di Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti memeriksa segera setelah satu suku diperbaiki padahal ada suku kedua yang ikut keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan persamaan nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan bank latihan bertingkat untuk menguji penguasaan penyusunan dan penyelesaian persamaan nilai dari dua arus hingga campuran multi-variabel, lengkap dengan kunci pembahasan terhitung.</p>

  <details>
  <summary><h3>A. Soal dua arus dasar</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan kecepatan dan ketepatan pada pasangan kewajiban–pelunasan paling sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal penggantian satu utang dengan satu pembayaran lain atau dua arus setara dalam waktu kurang dari tiga menit.</p>
  <h4>Poin bahasan</h4>
  <p>Lima variasi soal dua arus: pindah maju, pindah mundur, pecah dua pembayaran, ganti suku bunga nominal ke efektif, dan waktu pecahan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk dasar: $L(1+i)^{f-s} = R(1+i)^{f-t}$ atau $L = X(v^{t_1} + v^{t_2})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan, pilih $f$ tersingkat, hitung eksak, lalu periksa kewajaran batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp6.000.000 di $t=1$ dilunasi sekaligus di $t=3$ pada bunga nominal $j_2 = 8\%$ ($i=4\%$ per semester, 4 semester): $X = 6.000.000(1{,}04)^4 = $ Rp7.019.151. Latihan: Ulangi jika dibayar di $t=0$ dan $t=2$ sama besar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memuat soal anuitas lebih dari 3 pembayaran berjarak sama (milik Buku 06).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji keterampilan Bab 1–3; tingkat kesulitan dinaikkan di Subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pangkat 2 tahun alih-alih 4 semester saat bunga ditulis nominal konversi semesteran.</p>
  </details>

  <details>
  <summary><h3>B. Soal tiga arus bertahap</h3></summary>
  <p><strong>Catatan:</strong> Melatih konsistensi perhitungan pada jadwal tiga kewajiban atau tiga pembayaran tidak sama besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal rasio ($X, 2X, 3X$) maupun pembayaran sebagian konstan pada tiga tanggal berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Lima variasi soal tiga arus: rasio naik, rasio turun, satu pembayaran sudah diketahui, waktu setengah tahun, dan penggabungan saldo. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk umum: $\sum_{j=1}^{p} L_j v^{s_j} = X \sum_{k=1}^{3} c_k v^{t_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung faktor diskonto masing-masing untuk ketiga tanggal dengan 6 desimal, jumlahkan koefisien $X$, lalu bagi nilai sisi kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp12.000.000 di $t=0$ dilunasi $X$ ($t=1$), $2X$ ($t=2$), dan $3X$ ($t=3$) pada $i=7\%$. Koefisien total = $1/1{,}07 + 2/1{,}07^2 + 3/1{,}07^3 = 5{,}130226$; diperoleh $X = $ Rp2.339.078. Latihan: Hitung pembayaran terakhir $3X$ dan cek PV-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penggunaan fungsi tabel anuitas meningkat $(Ia)_n$ (milik Buku 07–08).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 12.A; diperluas ke arus campuran di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi Rp12.000.000 dengan $6$ untuk mencari $X$ tanpa memperhitungkan faktor diskonto.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran arus positif–negatif dan dua variabel</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan materi Bab 5, Bab 6, dan Bab 9 ke dalam soal sintetis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal jadwal yang berisi arus masuk, arus keluar, saldo bersih, dan satu kendala tambahan untuk $(X, Y)$.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga paket soal campuran lengkap dengan variasi laju bunga konversi bulanan dan kuartalan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan reduksi saldo bersih per titik waktu terlebih dahulu sebelum mengisolasi $X$ dan $Y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel kecil $(t_k, CF_k^{\text{net}})$, terapkan kendala kedua, selesaikan variabel, lalu cek dua syarat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jadwal masuk Rp4.000.000 ($t=0$), keluar Rp10.000.000 ($t=0$), dibayar $X$ ($t=1$) dan $Y$ ($t=2$) pada $i=8\%$ dengan syarat $Y - X = $ Rp1.000.000. Bersih awal = -Rp6.000.000; sehingga persamaan nilai menjadi $6.000.000 = X/1{,}08 + (X + 1.000.000)/1{,}08^2$ (kunci lengkap diperiksa pada Subbab 12.D). Latihan: Selesaikan secara tepat untuk $X$ dan $Y$ dari $6.000.000 = X/1{,}08 + (X+1.000.000)/1{,}08^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas soal optimasi portofolio atau obligasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 5–9; seluruh kunci dibahas sistematis pada Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan bahwa Rp4.000.000 di $t=0$ sudah mengurangi kewajiban awal menjadi Rp6.000.000.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan terstruktur dan cek balik</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan verifikasi langkah demi langkah untuk seluruh latihan Subbab 12.A–C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan tidak hanya angka akhir, melainkan alasan tiap eksponen, tanda, dan titik fokus yang dipilih.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci lengkap Subbab 12.A–C beserta toleransi pembulatan $\pm$Rp5 dan uji substitusi balik pada $f' \ne f$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Formula cek soal Subbab 12.C: $X = \dfrac{6.000.000 - 1.000.000/1{,}08^2}{1/1{,}08 + 1/1{,}08^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan setiap baris kerja pembaca dengan baris kunci; bila berbeda, terapkan alur diagnostik Subbab 11.D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada latihan Subbab 12.C, $X = 2,883,846$ (Rp2.883.846) dan $Y = $ Rp3.883.846. Verifikasi: $X/1{,}08 + Y/1{,}08^2 = $ Rp6.000.000 (tepat!). Latihan: Verifikasi kembali kunci Subbab 12.B di titik fokus $f=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyediakan soal pilihan ganda cepat tanpa uraian langkah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup validasi Subbab 12.A–C; dirapikan menjadi catatan kesalahan pribadi di Subbab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyalin angka kunci akhir tanpa memeriksa apakah eksponen di langkah tengah sudah benar.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dan pemetaan penguasaan</h3></summary>
  <p><strong>Catatan:</strong> Merekam pola kesalahan berulang untuk diperbaiki sebelum masuk ke latihan titik fokus di Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan kesalahan latihan ke empat kategori Bab 11 (arus terlewat, tanda, fokus, satuan) dan menetapkan target perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Lembar log mandiri: kode soal, jenis galat, waktu pengerjaan, dan status ulang. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target kelulusan bab: $\ge 80\%$ soal terjawab benar dengan verifikasi titik fokus independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai setiap soal yang gagal, kelompokkan menurut kategori Bab 11, lalu kerjakan ulang soal sejenis setelah jeda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika 2 dari 3 galat berada di konversi $j_2 \to i$, ulangi Subbab 2.E dan Subbab 12.A sebelum lanjut ke Bab 13. Latihan: Isi log mandiri untuk 5 soal Bab 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem penilaian otomatis LMS.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12; mengantar ke latihan fokus khusus di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melanjutkan ke bab berikutnya tanpa memperbaiki jenis kesalahan yang muncul berulang kali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan titik fokus</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penguasaan pemindahan titik fokus ($f=0$, $f=T$, dan titik antara) pada soal yang sama untuk membuktikan secara langsung kekonsistenan hasil di bawah bunga majemuk.</p>

  <details>
  <summary><h3>A. Soal titik awal ($f=0$)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan paket soal menggunakan metode nilai sekarang murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh soal paket dengan semua eksponen bernilai negatif atau nol secara cepat dan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan perhitungan faktor diskonto $v^t$; pencatatan presisi 6 digit desimal untuk mencegah galat pembulatan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PV_{\text{lama}}(0) = PV_{\text{baru}}(0) \implies \sum L_j v^{s_j} = \sum R_k v^{t_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi semua arus ke $t=0$, jumlahkan sisi kiri, jumlahkan koefisien $X$ sisi kanan, lalu bagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp4.000.000 ($t=1$) dan Rp6.000.000 ($t=3$) diganti $X$ ($t=2$) dan $X$ ($t=4$) pada $i=8\%$. Dengan $f=0$: diperoleh $X = Rp5.317.046$. Latihan: Ulangi untuk $i=10\%$ memakai $f=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bunga sederhana pada bab latihan majemuk ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti Bab 3.A dan Bab 12; dibandingkan langsung pada Subbab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $v^t$ terlalu pendek sehingga nilai $X$ pada $f=0$ tampak berbeda dengan $f=4$.</p>
  </details>

  <details>
  <summary><h3>B. Soal titik akhir ($f=T$)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan kembali paket soal Subbab 13.A menggunakan metode nilai akumulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh hasil yang identik hingga rupiah terdekat tanpa menggunakan eksponen negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan faktor akumulasi $(1+i)^{T-t}$; keuntungan aritmetik di kalkulator sederhana. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$FV_{\text{lama}}(T) = FV_{\text{baru}}(T) \implies \sum L_j (1+i)^{T-s_j} = \sum R_k (1+i)^{T-t_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil tanggal terakhir $T=4$, majukan seluruh arus dengan selisih $4 - t_k$, lalu isolasi $X$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada soal Subbab 13.A dengan $f=4$: $4.000.000(1{,}08)^3 + 6.000.000(1{,}08)^1 = X(1{,}08)^2 + X$, menghasilkan $X = Rp5.317.046$ (identik!). Latihan: Ulangi latihan Subbab 13.A ($i=10\%$) memakai $f=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas masalah dana cadangan teratur (*sinking fund*, milik Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Subbab 13.A; diteruskan ke titik fokus tengah di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa arus yang sudah berada di $t=4$ memiliki eksponen $0$, bukan $4$.</p>
  </details>

  <details>
  <summary><h3>C. Soal campuran dengan titik fokus strategis</h3></summary>
  <p><strong>Catatan:</strong> Memilih sendiri titik fokus paling hemat langkah untuk soal dengan 4–5 arus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih titik fokus $f = t_X$ atau titik tengah $f = 2$ dan membenarkan alasannya secara tertulis.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi minimalisasi operasi; perbandingan panjang hitung antar tiga pilihan $f$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada soal Subbab 13.A dengan $f=2$: $4.000.000(1{,}08) + 6.000.000(1{,}08)^{-1} = X + X(1{,}08)^{-2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung banyaknya eksponen non-nol untuk tiap opsi $f$, pilih yang paling ringkas, lalu selesaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f=2$, sisi kiri $= Rp9.875.556$, koefisien $X = 1 + 1/1{,}08^2 = 1.857339$, memberi $X = Rp5.317.046$. Latihan: Selesaikan soal dengan arus di $t=0, 1, 3, 5$ dan pembayaran tunggal $X$ di $t=3$ memakai pilihan $f$ paling efisien.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan berbantuan algoritma komputer.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Subbab 13.A dan 13.B; dievaluasi lengkap pada Subbab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $f$ di luar rentang $[t_{\min}, t_{\max}]$ tanpa alasan sehingga menambah jumlah perkalian.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan perbandingan tiga titik fokus</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kesamaan absolut hasil ketiga jalur perhitungan dan menganalisis sumber selisih pembulatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan tabel perbandingan hasil $f=0$, $f=2$, dan $f=4$ beserta selisih absolut dalam rupiah.</p>
  <h4>Poin bahasan</h4>
  <p>Toleransi pembulatan numerik; pemisahan galat pembulatan dari galat konseptual. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika selisih antar-fokus $\gt  $ Rp10 pada soal jutaan rupiah, curigai adanya kesalahan eksponen atau koefisien.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel ringkas dengan baris `f=0`, `f=2`, `f=4` dan kolom `Sisi Kiri`, `Koefisien X`, dan `Nilai X`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketiga fokus Subbab 13.A–C seluruhnya menghasilkan $X = Rp5.317.046$ (selisih Rp0 pada presisi penuh). Latihan: Buat tabel perbandingan serupa untuk latihan $i=10\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis galat *floating point* IEEE-754 tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup validasi Subbab 13.A–C; diterapkan kembali pada Subbab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap selisih Rp5.000 antar-titik fokus sebagai 'pembulatan wajar' padahal itu tanda kesalahan eksponen.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan pada titik fokus bebas</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerjemahan cepat satu soal ke dalam dua versi titik fokus berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dua persamaan nilai sah yang ekuivalen untuk satu soal baru tanpa menyelesaikannya terlebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <p>Penguatan kelancaran simbolik: ubah persamaan dari $f_1$ ke $f_2$ dengan mengalikan faktor $(1+i)^{f_2 - f_1}$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $E(f_1)$ adalah persamaan sah di $f_1$, maka $(1+i)^{f_2 - f_1} E(f_1) = E(f_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis persamaan di $f_1$, kalikan setiap suku dengan $(1+i)^{f_2 - f_1}$, lalu sederhanakan pangkatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengalikan persamaan $f=0$ ($4v + 6v^3 = Xv^2 + Xv^4$) oleh $(1+i)^4$ langsung menghasilkan persamaan $f=4$ ($4(1+i)^3 + 6(1+i) = X(1+i)^2 + X$). Latihan: Ubah persamaan $f=1$ menjadi $f=5$ untuk jadwal 4 arus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup transformasi untuk laju bunga berubah-ubah per tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dengan bukti konseptual; diperiksa ulang pada Subbab 13.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan hanya ruas kiri oleh $(1+i)^{f_2 - f_1}$ tetapi lupa mengalikan ruas kanan.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa titik fokus seluruh soal paket</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kebiasaan cek akhir sebelum beralih ke soal cerita nyata di Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada satu pun suku yang tertinggal di tanggal lama setelah transformasi titik fokus.</p>
  <h4>Poin bahasan</h4>
  <p>Audit final $t_k + e = f$ di semua baris latihan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konsistensi wajib: untuk setiap suku $j$, $t_j + e_j = f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satu per satu seluruh persamaan Subbab 13.A–E dengan aturan jumlah indeks + eksponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $4(1+i)^3 + 6(1+i)^1 = X(1+i)^2 + X(1+i)^0$, seluruh jumlah adalah $1+3=4$, $3+1=4$, $2+2=4$, $4+0=4$. Latihan: Tandai dan perbaiki satu suku yang sengaja digeser pada soal latihan teman.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perangkat lunak audit simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; menjadi bekal langsung untuk soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan cek eksponen $0$ karena mengira suku tanpa tanda pangkat selalu berarti $t=0$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita pembayaran bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan nilai pada transaksi nyata bertahap seperti pembelian mesin, biaya pendidikan, dan renovasi dengan uang muka serta cicilan tidak seragam.</p>

  <details>
  <summary><h3>A. Membaca jadwal dari narasi kontrak</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak angka uang muka, tanggal termin, dan proporsi cicilan dari paragraf soal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah paragraf kontrak pembelian bertahap menjadi daftar bersih $(t_k, CF_k)$ tanpa ada syarat tersembunyi yang terlewat.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi harga tunai, uang muka di $t=0$, masa tenggang (*grace period*), serta satuan bunga efektif/nominal. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sisa pokok yang harus dibiayai di $t=0$: $L_0 = \text{Harga Tunai} - \text{Uang Muka}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi semua frasa waktu ('hari ini', '6 bulan lagi', 'akhir tahun ke-2'), pisahkan uang muka, lalu catat proporsi tiap termin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Harga mesin Rp25.000.000, uang muka Rp5.000.000 hari ini, sisa dibayar $X$ di bulan ke-6 ($t=0{,}5$), $1{,}5X$ di bulan ke-18 ($t=1{,}5$), dan $2X$ di bulan ke-24 ($t=2$) pada bunga efektif $9\%$/tahun. Sisa pokok $L_0 = $ Rp20.000.000. Latihan: Ekstrak jadwal dari narasi renovasi rumah 4 termin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan pajak pertambahan nilai (PPN) atau biaya notaris.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan keterampilan ekstraksi Bab 1.B ke transaksi nyata; dihitung pada Subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiayai harga tunai penuh Rp25.000.000 tanpa mengurangkan uang muka Rp5.000.000 terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung cicilan bertahap tak seragam</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan besar setiap termin pembayaran dari persamaan nilai sisa pokok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai dasar $X$ dan nominal setiap termin proporsional secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan faktor diskonto berpangkat pecahan $(1+i)^{-0{,}5}$ dan $(1+i)^{-1{,}5}$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$L_0 = X v^{t_1} + c_2 X v^{t_2} + c_3 X v^{t_3} \implies X = \dfrac{L_0}{v^{t_1} + c_2 v^{t_2} + c_3 v^{t_3}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung setiap $v^{t_k}$ dengan presisi minimal 6 desimal, kalikan oleh koefisien terminnya, jumlahkan, lalu bagi $L_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus Subbab 14.A ($L_0 = $ Rp20.000.000, $i=9\%$): diperoleh $X = Rp5.051.403$, termin ke-2 ($1{,}5X$) = Rp7.577.105, dan termin ke-3 ($2X$) = Rp10.102.807. Latihan: Hitung ulang jika bunga naik menjadi $11\%$/tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas cicilan tetap bulanan KPR/KKB (milik Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan data Subbab 14.A; dirangkum artinya di Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan pangkat $0{,}5$ menjadi $1$ tahun karena enggan menghitung akar kuadrat $(1+i)^{1/2}$.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan total pembayaran dan beban bunga</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan total kas yang dibayarkan konsumen terhadap harga tunai awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan total pokok dan total bunga implisit yang muncul akibat penundaan pembayaran.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $\text{Total Bunga} = (\text{Uang Muka} + \sum \text{Termin}) - \text{Harga Tunai}$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persentase beban bunga $= \dfrac{\text{Total Bunga}}{L_0} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan seluruh termin termasuk uang muka, lalu kurangkan harga tunai untuk melihat biaya waktu total.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 14.B, total termin $= 4{,}5X = Rp22.731.315$. Ditambah uang muka Rp5.000.000 menjadi Rp27.731.315, sehingga total bunga implisit $= Rp2.731.315$. Latihan: Hitung total bunga bila seluruh sisa dilunasi di bulan ke-12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pengungkapan APR sesuai aturan perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi makna praktis pada angka Subbab 14.B; diuji di Subbab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan uang muka ke dalam penyebut beban bunga seolah-olah uang muka itu ikut dibiayai bunga.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa kembali jadwal dengan simulasi saldo</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembayaran terakhir tepat menutup sisa utang hingga menjadi Rp0.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan penelusuran saldo (*roll-forward*) dari $t=0$ sampai $t=2$ untuk memvalidasi jadwal termin.</p>
  <h4>Poin bahasan</h4>
  <p>Penelusuran saldo: $B_{t_k} = B_{t_{k-1}}(1+i)^{t_k - t_{k-1}} - R_k$, berakhir di $B_T = 0$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saldo akhir setelah termin terakhir wajib memenuhi $|B_T| \lt  $ Rp10 (toleransi pembulatan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari $B_0 = L_0$, gulirkan saldo antar-tanggal termin, kurangkan tiap pembayaran $R_k$, cek hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 14.B: $B_{0{,}5} = 20\text{jt}(1{,}09)^{0{,}5} - Rp5.051.403 = Rp15.829.210$. Lanjutkan ke $t=1{,}5$ dan $t=2$ hingga tepat nol. Latihan: Tunjukkan langkah penuh $B_{1{,}5}$ dan $B_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rincian pajak bunga atau akuntansi pendapatan bunga penjual.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi hasil Subbab 14.B–C; ditutup audit titik fokus di Subbab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakumulasi saldo hanya setahun penuh untuk selang setengah tahun ($0{,}5$ tahun).</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa titik fokus pada soal cerita</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi tanggal kontrak vs tanggal serah terima barang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa tanggal serah terima tidak selalu sama dengan tanggal pembayaran pertama.</p>
  <h4>Poin bahasan</h4>
  <p>Penetapan $t=0$ yang jelas pada tanggal transaksi/harga tunai berlaku. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika harga tunai berlaku di $t=0$, seluruh termin diukur relatif terhadap tanggal harga tunai tersebut.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Di tanggal berapa harga tunai tersebut berlaku?' Jadikan tanggal itu $t=0$ dan $f=0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila harga tunai Rp25.000.000 berlaku 1 Januari dan termin pertama 1 Juli, maka $t_1 = 0{,}5$ tahun (bukan $t_1 = 0$). Latihan: Ubah jadwal bila penjual memberi diskon jika dibayar 1 bulan lebih awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas klausa penyesuaian inflasi kontrak konstruksi panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; mengantar ke penaksiran saldo di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap tanggal termin pertama selalu $t=0$ meskipun ada jarak 6 bulan dari tanggal harga tunai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir saldo</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih keterampilan mengestimasi sisa utang atau saldo dana pada suatu titik tanggal tanpa harus menurunkan ulang semua arus ke awal, serta mengecek kewajaran angkanya secara cepat.</p>

  <details>
  <summary><h3>A. Contoh pembanding saldo prospektif vs retrospektif</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan cara menghitung saldo dari riwayat masa lalu (retrospektif) versus kewajiban tersisa (prospektif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung saldo berjalan pada $t^*$ dari arus yang sudah terjadi dan menyadarinya sebagai nilai fokus di $t^*$.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan saldo retrospektif: $B_{t^*} = L_0(1+i)^{t^*} - \sum_{t_k \le t^*} R_k(1+i)^{t^*-t_k}$ (Broverman, 2017, §3.1). Sumber: [S2] Broverman (2017) §3.1 (Retrospective &amp; Prospective Outstanding Balance).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada saat $B_{t^*}$ tepat melunasi sisa arus, $B_{t^*} = \sum_{t_k \gt  t^*} R_k(1+i)^{-(t_k-t^*)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akumulasikan seluruh kewajiban hingga $t^*$, lalu kurangkan akumulasi seluruh pembayaran yang sudah jatuh pada atau sebelum $t^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Utang Rp10.000.000 ($t=0$) pada $i=7\%$ sudah dibayar Rp3.500.000 ($t=1$) dan Rp4.000.000 ($t=2$). Sisa saldo di $t=3$ adalah $10(1{,}07)^3 - 3{,}5(1{,}07)^2 - 4(1{,}07) = Rp3.963.280$. Latihan: Hitung saldo yang sama tepat setelah pembayaran ke-2 di $t=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tabel amortisasi penuh berkolom bunga dan pokok (milik Buku 10).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan metode bergulir Bab 4.C dan Bab 14.D; diuji kewajarannya di Subbab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung saldo di $t=3$ hanya dengan mengurangkan total nominal $10 - 3{,}5 - 4 = 2{,}5$ juta tanpa bunga berjalan.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa kewajaran taksiran saldo</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan estimasi mental cepat untuk menangkap kesalahan besar sebelum menghitung presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan rentang saldo masuk akal menggunakan pendekatan bunga sederhana kasar.</p>
  <h4>Poin bahasan</h4>
  <p>Batas bawah/atas cepat: saldo nominal + perkiraan bunga periode aktif. Sumber: [S2] Broverman (2017) §3.1 (Retrospective &amp; Prospective Outstanding Balance).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $B_{t^*} \gt  0$ dengan bunga positif, saldo riil setelah akumulasi selalu melebihi selisih nominal ketika belum lunas di awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih nominal kasar, tambahkan taksiran bunga $\approx i \times \text{saldo rata-rata} \times \text{lama tahun}$, lalu bandingkan dengan hasil eksak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 15.A, pokok tersisa kasar $\approx 2{,}5$ juta; bunga berjalan selama 3 tahun pada saldo menyusut $\approx 0{,}07 \times (10+6{,}5+2{,}5) \approx 1{,}33$ juta $\implies$ taksiran $3{,}83$ juta. Nilai eksak Rp3.963.280 (masuk akal!). Latihan: Taksir cepat saldo untuk $i=12\%$ lalu bandingkan dengan hasil presisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode proyeksi statistik berbasis regresi.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan pengaman intuisi atas Subbab 15.A; disimpulkan di Subbab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan bunga dari bunga ketika selang waktu sangat panjang ($\gt  5$ tahun).</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan status pelunasan saldo</h3></summary>
  <p><strong>Catatan:</strong> Membaca tanda saldo $B_{t^*}$ sebagai kurang bayar (positif), lunas (nol), atau lebih bayar (negatif).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil kesimpulan kontraktual yang tepat dari tanda dan besar $B_{t^*}$.</p>
  <h4>Poin bahasan</h4>
  <p>Interpretasi $B_{t^*} \gt  0$ (sisa utang), $B_{t^*} = 0$ (lunas tepat), dan $B_{t^*} \lt  0$ (kelebihan bayar/piutang). Sumber: [S2] Broverman (2017) §3.1 (Retrospective &amp; Prospective Outstanding Balance).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kelebihan bayar yang harus dikembalikan di $t^*$ adalah $|B_{t^*}|$ bila $B_{t^*} \lt  0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda hasil akhir, nyatakan status dalam Bahasa Indonesia baku, dan sebutkan tanggal berlakunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena $B_3 = Rp3.963.280 \gt  0$, debitur masih memiliki sisa kewajiban Rp3.963.280 tepat di $t=3$. Latihan: Tentukan berapa pembayaran tambahan di $t=2$ agar saldo di $t=3$ tepat menjadi $0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas denda keterlambatan harian di luar suku bunga kesepakatan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan angka Subbab 15.A–B menjadi keputusan jelas; dicatat di Subbab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka saldo tanpa menyebut tanggal acuan berlakunya (padahal saldo terus berubah tiap periode akibat bunga).</p>
  </details>

  <details>
  <summary><h3>D. Mencatat hasil taksiran dan saldo eksak</h3></summary>
  <p><strong>Catatan:</strong> Membedakan secara eksplisit antara angka taksiran kasar dan angka eksak di dalam laporan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis catatan saldo dengan label tegas mana angka estimasi dan mana angka akhir.</p>
  <h4>Poin bahasan</h4>
  <p>Format pelaporan: tanggal saldo, taksiran kasar, saldo eksak, dan selisih keduanya. Sumber: [S2] Broverman (2017) §3.1 (Retrospective &amp; Prospective Outstanding Balance).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat taksiran relatif $= \dfrac{|\text{Taksiran} - \text{Eksak}|}{\text{Eksak}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kedua angka berdampingan agar pemeriksa dapat langsung melihat kewajaran hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Per $t=3$ ($i=7\%$): taksiran kasar Rp3.830.000, saldo eksak Rp3.963.280, galat taksiran $\approx 0{,}8\%$.' Latihan: Lengkapi format catatan serupa untuk latihan Subbab 15.B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup catatan kaki audit keuangan eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keterlacakan Bab 15; diperluas dengan latihan pada Subbab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan taksiran kasar sebagai angka tagihan akhir kepada pihak lain.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun persamaan saldo pada tanggal bebas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung saldo yang langsung setara dengan melunasi seluruh sisa utang di tanggal antara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun persamaan nilai dengan $f = t^*$ untuk menentukan nilai pelunasan dipercepat (*early payoff*).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep *payoff amount* pada tanggal $t^*$ di antara dua jadwal pembayaran. Sumber: [S2] Broverman (2017) §3.1 (Retrospective &amp; Prospective Outstanding Balance).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah pelunasan dipercepat di $t^*$ adalah tepat sebesar $B_{t^*}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $f = t^*$, bawa seluruh utang awal dan pembayaran yang sudah lewat ke $t^*$, lalu kurangkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila debitur Subbab 15.A ingin melunasi seluruh sisa utang pada $t=2{,}5$, maka $B_{2{,}5} = B_2(1{,}07)^{0{,}5}$. Latihan: Hitung nilai numerik $B_{2{,}5}$ dan buktikan bahwa $B_{2{,}5}(1{,}07)^{0{,}5} = B_3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya penalti pelunasan dipercepat (*prepayment penalty*).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; menjadi jembatan ke perbandingan keputusan di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung pembayaran yang belum jatuh tempo tanpa mendiskontokannya ke $t^*$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Arus kas dan keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua atau tiga alternatif skema pembayaran/penerimaan yang tidak seragam memakai dasar tanggal fokus yang sama agar keputusan adil secara ekonomi.</p>

  <details>
  <summary><h3>A. Contoh kasus membandingkan tiga skema pembayaran</h3></summary>
  <p><strong>Catatan:</strong> Menilai alternatif tunai, cicilan pendek, dan cicilan tunda pada tingkat bunga patokan yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skema pembayaran paling murah (atau skema penerimaan paling bernilai) secara objektif melalui nilai sekarang di $f=0$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan apel-dengan-apel (*apples-to-apples*): seluruh alternatif wajib dinilai pada $f$ dan $i$ yang sama. Sumber: [S1] Kellison (2009) §2.4; [S3] SOA Exam FM Syllabus (Equation of Value).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk biaya/pengeluaran: pilih skema dengan $PV_{\text{biaya}}$ **terkecil**. Untuk pendapatan/penerimaan: pilih skema dengan $PV_{\text{terima}}$ **terbesar**.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $PV_0$ tiap alternatif pada laju acuan $i$ yang sama, susun urut dari terbaik ke terburuk, lalu ukur selisihnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pemasok menawarkan tiga opsi pembayaran pada $i=10\%$: (A) tunai Rp15.000.000 (Rp15.000.000); (B) Rp5jt di $t=0$ + Rp6jt di $t=1$ + Rp6jt di $t=2$ (Rp15.413.223); (C) Rp8,5jt di $t=1$ + Rp9,5jt di $t=3$ (Rp14.864.763). Opsi termurah bagi pembeli adalah B. Latihan: Ulangi perbandingan jika bunga acuan naik menjadi $15\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas NPV proyek investasi korporat multi-faktor atau risiko arus kas (milik Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan semua keterampilan Bab 1–15 pada situasi pilihan; diperiksa di Subbab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih opsi A semata-mata karena total nominalnya Rp15.000.000 paling kecil dibanding Rp17.000.000 dan Rp18.000.000.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa hasil keputusan di titik fokus lain</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa peringkat ketiga opsi tidak berubah bila dibandingkan di $f=3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonfirmasi bahwa peringkat pilihan bersifat invarian terhadap perubahan titik fokus di bawah bunga majemuk.</p>
  <h4>Poin bahasan</h4>
  <p>Invarian urutan $PV_A \lt  PV_B \iff FV_A \lt  FV_B$ untuk semua $f$ dan $i \gt  -1$. Sumber: [S1] Kellison (2009) §2.4; [S3] SOA Exam FM Syllabus (Equation of Value).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mengalikan seluruh nilai $PV_0$ dengan konstanta positif $(1+i)^f$ mempertahankan urutan peringkat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $FV_3$ untuk opsi A, B, dan C pada $i=10\%$, lalu pastikan peringkatnya tetap sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di $f=3$: Opsi A = Rp19.965.000, Opsi B = Rp20.515.000, Opsi C = Rp19.785.000 (Opsi B tetap termurah!). Latihan: Hitung selisih penghematan Opsi B terhadap Opsi A di $f=0$ dan $f=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila setiap alternatif dikenakan suku bunga pembiayaan yang berbeda (harus dianalisis terpisah).</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 16.A; dirumuskan sebagai kesimpulan di Subbab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $f=0$ untuk opsi A namun $f=3$ untuk opsi C saat membandingkan.</p>
  </details>

  <details>
  <summary><h3>C. Menyimpulkan kepekaan pilihan terhadap suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan urutan dua opsi dapat berbalik akibat kenaikan atau penurunan bunga acuan $i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali secara intuitif bahwa suku bunga tinggi menguntungkan pihak yang membayar lebih lambat.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep titik potong (*crossover rate*) kualitatif antara skema tunai dan skema tunda. Sumber: [S1] Kellison (2009) §2.4; [S3] SOA Exam FM Syllabus (Equation of Value).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Opsi lebih lambat menjadi semakin murah relatif terhadap opsi tunai seiring meningkatnya $i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Amati apakah opsi C (paling lambat) mengejar opsi B dan A saat $i$ digeser naik dari $10\%$ ke $15\%$ atau $20\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $i=10\%$, Opsi C (Rp14.864.763) masih lebih mahal dari B (Rp15.413.223). Pada $i=15\%$, cek ulang: C = Rp13.637.709 vs B = Rp14.754.253 — kini C justru termurah! Latihan: Tentukan opsi mana terbaik pada $i=8\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan analitik *crossover rate* polinomial tinggi tidak dibahas di buku ini (lihat Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya simpulan Subbab 16.A–B; dicatat di Subbab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan satu opsi 'selamanya terbaik' tanpa menyebut pada tingkat bunga acuan berapa peringkat itu berlaku.</p>
  </details>

  <details>
  <summary><h3>D. Mencatat rekomendasi keputusan yang terukur</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan rekomendasi lengkap dengan asumsi bunga acuan, nilai setara, dan besar penghematan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis memo keputusan singkat 3–4 kalimat berbasis angka terverifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen memo wajib: pilihan terpilih, laju bunga acuan, nilai PV tiap opsi, dan selisih penghematan terhadap alternatif kedua. Sumber: [S1] Kellison (2009) §2.4; [S3] SOA Exam FM Syllabus (Equation of Value).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan saat ini $= PV_{\text{opsi lain}} - PV_{\text{opsi terpilih}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Nyatakan syarat asumsi bunga di kalimat pertama agar rekomendasi tetap akurat bila kondisi pasar berubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Pada bunga acuan $i=10\%$ efektif/tahun, Opsi B (Rp15.413.223) adalah skema termurah, menghemat Rp-413.223 dibanding tunai Opsi A (Rp15.000.000).' Latihan: Tulis memo keputusan untuk hasil latihan $i=15\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pertimbangan hukum garansi atau hubungan pemasok di luar arus kas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek pelaporan Bab 16; diikuti latihan tambahan di Subbab 16.E dan cek fokus di 16.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rekomendasi tanpa menyebutkan laju bunga acuan yang digunakan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun perbandingan dua tawaran</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan menyamakan dua tawaran dengan jadwal tak sama menjadi satu keputusan tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua skema pembayaran yang memiliki uang muka, bonus, atau potongan harga tunai berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi diskon tunai ke sisi $t=0$ dan biaya admin tambahan ke titik waktunya. Sumber: [S1] Kellison (2009) §2.4; [S3] SOA Exam FM Syllabus (Equation of Value).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan $PV_{\text{Skema 1}}(f)$ vs $PV_{\text{Skema 2}}(f)$ pada satu titik fokus bersama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua arus tiap skema secara terpisah, hitung PV keduanya, dan tentukan mana yang lebih efisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Harga Rp12.000.000 diskon tunai 5% (Rp11.400.000 di $t=0$) vs bayar Rp4.000.000 di $t=0$ dan Rp8.500.000 di $t=1$ pada $i=10\%$. Skema cicilan memiliki PV Rp11.727.273 (lebih mahal Rp327.273). Latihan: Tentukan berapa besar cicilan maksimal di $t=1$ agar kedua skema tepat setara.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan pajak penghasilan atas diskon.</p>
  <h4>Keterkaitan</h4>
  <p>Memantapkan Subbab 16.A–D; dicek titik fokusnya di Subbab 16.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan pengurangan diskon tunai 5% sehingga membandingkan Rp12.000.000 penuh.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa kesamaan titik fokus antar-opsi</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perbandingan timpang akibat perbedaan tanggal evaluasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa seluruh alternatif memiliki tanggal acuan $t=0$, satuan waktu, dan laju bunga efektif yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa kesetaraan tiga parameter: $(f, \text{satuan } t, i_{\text{eff}})$. Sumber: [S1] Kellison (2009) §2.4; [S3] SOA Exam FM Syllabus (Equation of Value).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga parameter wajib identik di seluruh opsi yang dibandingkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan header tabel tiap opsi sebelum mengambil selisih PV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila Opsi 1 memakai bunga $j_2 = 10\%$ (efektif $10{,}25\%$/thn) sedangkan Opsi 2 memakai $i=10\%$/thn, samakan dulu ke satu laju efektif yang disepakati. Latihan: Temukan ketidaksamaan parameter pada contoh dua tawaran di soal latihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan risiko kredit berbeda antar-penerbit.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; mengarah ke gabungan persamaan nilai Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan langsung $PV_0$ opsi pertama terhadap $FV_2$ opsi kedua.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan persamaan nilai</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan beberapa sub-keterampilan sekaligus — arus bertumpuk, pembayaran sebagian di $t=0$, rasio pembayaran, dan pergeseran titik fokus — dalam satu alur penyelesaian utuh.</p>

  <details>
  <summary><h3>A. Membaca soal gabungan multi-syarat</h3></summary>
  <p><strong>Catatan:</strong> Mengurai soal panjang menjadi daftar fakta terpisah sebelum menulis satu simbol pun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan kewajiban lama, pelunasan baru, suku bunga berlaku, dan syarat proporsional dari satu soal terpadu.</p>
  <h4>Poin bahasan</h4>
  <p>Teknik pemecahan blok: (1) Kewajiban Lama, (2) Pelunasan Baru, (3) Parameter Bunga, (4) Pertanyaan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada kelengkapan pemodelan informasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua kotak di kertas kerja: 'Lama' di kiri dan 'Baru' di kanan, lalu pindahkan setiap fakta dari soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua utang Rp4.000.000 ($t=1$) dan Rp8.000.000 ($t=3$) pada $i=6\%$ diganti oleh pembayaran segera Rp2.000.000 ($t=0$), $X$ ($t=2$), dan $2X$ ($t=4$). Kotak Lama berisi 2 arus; kotak Baru berisi 3 arus. Latihan: Pecah satu soal gabungan 6 arus menjadi dua kotak serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas soal gabungan yang melibatkan anuitas panjang (milik Buku 06–08).</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teknik Bab 4, 6, dan 14; disusun persamaannya pada Subbab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis rumus panjang tanpa memilah mana utang lama dan mana pembayaran baru.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun persamaan nilai gabungan</h3></summary>
  <p><strong>Catatan:</strong> Mengubah dua kotak fakta menjadi satu persamaan nilai bersih dan seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan komponen konstan sisi baru ke sisi lama agar variabel $X$ berdiri terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Penggabungan konstanta di satu sisi: $\sum L_j v^{s_j} - \sum R_{\text{konstan}} v^{t_k} = X \sum c_m v^{t_m}$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk di $f=0$ untuk contoh Subbab 17.A: $(4v + 8v^3) - 2 = X(v^2 + 2v^4)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis seluruh suku terlebih dahulu, cek $t_k + e = f$, baru kelompokkan suku tanpa $X$ di sisi kiri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memindahkan pembayaran segera Rp2.000.000 ke kiri membuat sisi kiri berisi nilai bersih yang tersisa untuk didanai oleh $X$ dan $2X$. Latihan: Tulis versi $f=4$ dari persamaan Subbab 17.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan ketidakpastian probabilistik (di luar cakupan buku).</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan kotak Subbab 17.A; dihitung numerik pada Subbab 17.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengganti tanda pembayaran Rp2.000.000 dari $+$ menjadi $-$ saat memindahkannya dari sisi kanan ke sisi kiri.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung solusi gabungan secara presisi</h3></summary>
  <p><strong>Catatan:</strong> Mengeksekusi perhitungan multi-suku tanpa kehilangan akurasi desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjaga minimal 6 desimal di langkah antara untuk menghasilkan $X$ akurat hingga rupiah terdekat.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah hitung berurutan: nilai lama, dikurangi konstanta, dibagi koefisien total $X$. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada contoh Subbab 17.A ($i=6\%$): diperoleh $X$ dengan rumus eksak tertutup.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sisi kiri penuh, simpan ke memori kalkulator, hitung koefisien $X$, lalu lakukan pembagian sekali di akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $PV_{\text{lama}} = Rp10.490.539$; dikurangi Rp2.000.000 menjadi Rp8.490.539; koefisien $X = 1/1{,}06^2 + 2/1{,}06^4 = 2.474184$; diperoleh $X = Rp3.431.653$ dan $2X = Rp6.863.305$. Latihan: Ulangi perhitungan memakai $f=4$ dan bandingkan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penggunaan perangkat lunak CAS simbolik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan persamaan Subbab 17.B; diuji ulang di Subbab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan setiap suku antara ke ribuan rupiah sehingga jawaban akhir melenceng jauh.</p>
  </details>

  <details>
  <summary><h3>D. Memeriksa hasil gabungan lewat dua cara</h3></summary>
  <p><strong>Catatan:</strong> Memastikan solusi memenuhi keseimbangan penuh baik lewat $PV_0$ maupun lewat $FV_T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi bahwa selisih antara jadwal lama dan jadwal baru bernilai nol pada kedua titik uji.</p>
  <h4>Poin bahasan</h4>
  <p>Uji ganda: `PV_lama(0) == PV_baru(0)` dan `FV_lama(T) == FV_baru(T)`. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $|PV_{\text{lama}}(0) - PV_{\text{baru}}(0)| \lt  $ Rp10.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan $X$ dan $2X$ yang diperoleh kembali ke jadwal baru, lalu jumlahkan nilai di $t=0$ dan di $t=4$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jadwal baru di $t=0$: $2.000.000 + Rp3.431.653/1{,}06^2 + Rp6.863.305/1{,}06^4 = Rp10.490.539$ (cocok dengan Rp10.490.539!). Latihan: Verifikasi pula pada $f=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas audit eksternal sistem perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan Subbab 17.C; dirapikan dengan cek fokus di Subbab 17.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek kembali pembagian terakhir tanpa menguji apakah jadwal baru benar-benar setara jadwal lama.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa titik fokus akhir pada soal gabungan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada arus terlewat atau salah posisi sebelum memasuki kajian kasus penuh di Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan daftar periksa menyeluruh (jumlah arus, tanda, satuan, fokus) dalam satu menit.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar periksa 4 langkah final dari Bab 11.D diterapkan ke soal gabungan. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh suku wajib lulus aturan $t_k + e_k = f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coret satu per satu item daftar periksa pada lembar kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 2 arus lama + 3 arus baru = 5 arus total; seluruhnya konsisten di $f=0$ (atau $f=4$) dengan bunga efektif $6\%$/tahun. Latihan: Terapkan daftar periksa pada satu soal gabungan baru pilihan sendiri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dokumentasi akuntansi lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; membuka kajian kasus dunia nyata Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan daftar periksa karena merasa sudah yakin dengan angka dari kalkulator.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus restrukturisasi utang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan satu kajian kasus menyeluruh: merancang ulang jadwal utang perusahaan yang sedang mengalami tekanan likuiditas dengan menggunakan persamaan nilai pada tingkat bunga kesepakatan baru.</p>

  <details>
  <summary><h3>A. Membaca tawaran restrukturisasi utang</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kewajiban awal yang membebani arus kas jangka pendek dan usulan jadwal pengganti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan tiga tagihan jatuh tempo lama versus satu uang muka kecil plus tiga pembayaran tunda baru.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan profil likuiditas awal vs usulan; pencatatan laju bunga kesepakatan restrukturisasi (Kellison, 2009, §2.4). Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5 &amp; §3.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jadwal lama: Rp20jt ($t=1$), Rp30jt ($t=2$), Rp50jt ($t=3$). Tawaran baru: Rp10jt ($t=0$), $X$ ($t=2$), $X$ ($t=4$), $2X$ ($t=5$) pada $i=10\%$/tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis jadwal lama dan baru berdampingan beserta alasan bisnis mengapa pembayaran digeser ke tahun ke-4 dan ke-5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penggeseran ini bertujuan menurunkan kewajiban tahun pertama dari Rp20jt menjadi Rp10jt (penghematan kas sementara Rp10jt di $t=1$). Latihan: Gambar diagram arus kas dua baris untuk jadwal lama dan jadwal baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup aspek hukum kepailitan, jaminan agunan, atau pemotongan pokok (*haircut*).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh perangkat Bab 1–17 pada kasus nyata; disusun persamaannya di Subbab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur bunga kontrak lama dengan bunga kesepakatan baru tanpa alasan yang tertulis.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun persamaan restrukturisasi</h3></summary>
  <p><strong>Catatan:</strong> Menyetarakan nilai sekarang kewajiban lama dan jadwal baru di tanggal efektif restrukturisasi ($f=0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan persamaan nilai yang menjamin tidak ada pihak yang dirugikan secara nilai waktu uang pada $i=10\%$.</p>
  <h4>Poin bahasan</h4>
  <p>Asas kesetaraan ekonomi restrukturisasi (*net present value neutrality* pada tingkat bunga kesepakatan $i$). Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5 &amp; §3.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum L_j (1+i)^{-s_j} = \text{DP} + X \left(v^2 + v^4 + 2v^5\right)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $PV_{\text{lama}}(0)$, kurangkan pembayaran segera di $t=0$, dan susun koefisien $X$ untuk tahun ke-2, ke-4, dan ke-5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $PV_{\text{lama}}(0) = 20v + 30v^2 + 50v^3 = Rp80.540.947$. Sisa yang harus ditutup oleh pembayaran tunda $= Rp70.540.947$. Latihan: Tulis persamaan setara jika disepakati pada titik fokus $f=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya administrasi restrukturisasi atau denda keterlambatan tidak dimasukkan ke persamaan dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pemetaan Subbab 18.A; diselesaikan numerik di Subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan total nominal lama Rp100jt dengan $10 + 4X$ tanpa faktor waktu.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung jadwal baru dan memverifikasi saldo</h3></summary>
  <p><strong>Catatan:</strong> Memperoleh besar pembayaran $X$ dan $2X$ serta mengecek pelunasan akhir di $t=5$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seluruh angka nominal jadwal baru dan membuktikan saldo akhir tepat nol pada $t=5$.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan koefisien $v^2 + v^4 + 2v^5$ pada $i=10\%$ dan penelusuran saldo akhir. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5 &amp; §3.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$X = \dfrac{PV_{\text{lama}}(0) - 10.000.000}{v^2 + v^4 + 2v^5}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pembilang dan penyebut dengan presisi penuh, peroleh $X$ dan $2X$, lalu verifikasi $PV_{\text{baru}}(0) = PV_{\text{lama}}(0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Koefisien $X = 2.751302$; diperoleh $X = Rp25.639.111$ dan pembayaran akhir $2X = Rp51.278.222$. Cek: $PV_{\text{baru}}(0) = Rp80.540.947$. Latihan: Hitung ulang jika pembayaran akhir dikurangi menjadi $1{,}5X$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model penjadwalan ulang berbasis anuitas tetap tahunan (lihat Buku 10–11).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan persamaan Subbab 18.B; ditafsirkan pada Subbab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membedakan koefisien $2$ pada pembayaran $t=5$ dari pembayaran $X$ di $t=2$ dan $t=4$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan dampak likuiditas dan total biaya nominal</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi *trade-off* antara kelonggaran kas jangka pendek dan kenaikan total nominal jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa total kas nominal naik di atas Rp100.000.000 meskipun transaksi tetap adil pada $i=10\%$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan total nominal baru vs lama; perbandingan beban kas tahun 1–3 vs tahun 4–5. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5 &amp; §3.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih nominal total $= (10.000.000 + 4X) - 100.000.000$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan total nominal baru, selisihnya terhadap Rp100jt, dan perubahan puncak beban kas tahunan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Total nominal baru $= Rp112.556.443$, naik Rp12.556.443 akibat perpanjangan tenor ke $t=4$ dan $t=5$, tetapi kewajiban tahun 1–3 turun drastis menjadi Rp35.639.111. Latihan: Jelaskan bagi siapa skema ini masuk akal dan risikonya di $t=5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis rasio keuangan DSCR perusahaan secara menyeluruh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan hasil Subbab 18.C; dirapikan menjadi dokumen ringkas di Subbab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai restrukturisasi gagal semata-mata karena total rupiah nominalnya naik.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil restrukturisasi dalam ringkasan formal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu lembar ringkasan eksekutif perbandingan jadwal lama vs jadwal baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel perbandingan tahun demi tahun lengkap dengan kolom selisih arus dan bukti kesetaraan PV.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel ringkas 6 baris ($t=0..5$) dengan kolom `Lama`, `Baru`, `Selisih`, dan `PV(10%)`. Sumber: [S1] Kellison (2009) §2.4; [S2] Broverman (2017) §1.5 &amp; §3.1.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kolom `PV(10%) Lama` wajib sama dengan `PV(10%) Baru`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tiap baris $t=0..5$, jumlahkan kolom nominal dan kolom PV, dan cantumkan catatan asumsi bunga $10\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris total mencatat Lama = Rp100.000.000 (PV Rp80.540.947) dan Baru = Rp112.556.443 (PV Rp80.540.947). Latihan: Buat tabel lengkap untuk kasus latihan Subbab 18.C ($1{,}5X$ di $t=5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup klausul hukum akta perjanjian utang baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18; mengantar ke analisis kepekaan satu arus pada Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan jadwal baru tanpa mencantumkan baris pembuktian kesetaraan PV.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Kepekaan persamaan nilai pada satu arus</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menganalisis bagaimana perubahan nominal atau pergeseran waktu pada satu arus tunggal memengaruhi nilai sekarang total, tanpa perlu menghitung ulang keseluruhan jadwal.</p>

  <details>
  <summary><h3>A. Mengganti satu arus dalam jadwal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus selisih cepat ketika satu arus $CF_m$ berubah sebesar $\Delta CF_m$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan kelinearan nilai sekarang untuk langsung menghitung dampak $\Delta PV_0 = \Delta CF_m \cdot v^{t_m}$.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip superposisi dan kelinearan operator nilai sekarang terhadap arus kas individual. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya arus di $t_m$ berubah dari $CF_m$ menjadi $CF_m + \Delta CF_m$, maka $\Delta PV_0 = \Delta CF_m (1+i)^{-t_m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi tanggal arus yang berubah $t_m$, hitung besar perubahannya $\Delta CF_m$, lalu diskontokan hanya suku itu ke titik fokus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah satu pembayaran sebesar Rp1.000.000 di $t=2$ pada $i=8\%$ langsung menaikkan $PV_0$ sebesar $1.000.000/1{,}08^2 = $ Rp857.339 tanpa menyentuh arus lain. Latihan: Hitung dampak jika arus Rp1.000.000 di $t=2$ justru dikurangi Rp1.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sensitivitas simultan terhadap perubahan laju bunga (durasi/konveksitas, milik Buku 16 dan 24).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan sifat aljabar Bab 2–5 sebagai jalan pintas analitis; dicontohkan penuh di Subbab 19.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang seluruh sepuluh arus dalam tabel padahal hanya satu angka yang berubah.</p>
  </details>

  <details>
  <summary><h3>B. Contoh selisih satu pembayaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dampak penambahan dan penundaan satu arus pada jadwal 3 pembayaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua jenis gangguan: perubahan nominal ($\Delta CF$) vs penundaan waktu ($\Delta t$).</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan waktu dari $t_m$ ke $t_m + \Delta t$: $\Delta PV_0 = CF_m (v^{t_m + \Delta t} - v^{t_m})$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengali penundaan: $PV_{\text{baru}}/PV_{\text{lama}}$ pada suku tersebut adalah $v^{\Delta t} = (1+i)^{-\Delta t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan gangguan nominal dan gangguan waktu, hitung $\Delta PV_0$ masing-masing, lalu bandingkan besarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jadwal dasar ($i=8\%$): Rp5jt ($t=1$), Rp7jt ($t=2$), Rp10jt ($t=4$) memiliki $PV_{\text{dasar}} = Rp17.981.300$. Menambah Rp1jt di $t=2$ memberi $PV_{\text{baru}} = Rp18.838.639$ (selisih Rp857.339). Latihan: Hitung penurunan PV jika pembayaran Rp7jt di $t=2$ ditunda 1 tahun menjadi $t=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis sensitivitas skenario makroekonomi multi-variabel.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan rumus Subbab 19.A; diverifikasi pada Subbab 19.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menunda pembayaran 1 tahun mengurangi nilainya sebesar $i \cdot CF_m$ alih-alih $CF_m v^{t_m}(1 - v)$.</p>
  </details>

  <details>
  <summary><h3>C. Memeriksa nilai sekarang baru secara langsung</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi rumus selisih cepat dengan menghitung ulang jadwal lengkap sebagai kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa $PV_{\text{dasar}} + \Delta PV_0$ tepat sama dengan $PV_{\text{lengkap baru}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Uji identitas linearitas $PV(CF + \Delta) = PV(CF) + PV(\Delta)$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $|(PV_{\text{dasar}} + \Delta PV_0) - PV_{\text{lengkap baru}}| = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang seluruh arus dengan nilai baru, kurangkan dengan $PV_{\text{dasar}}$, dan cocokkan dengan $\Delta PV_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rp17.981.300 + Rp857.339 = Rp18.838.639, tepat sama dengan Rp18.838.639. Latihan: Lakukan uji serupa untuk kasus penundaan waktu pada latihan Subbab 19.B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan fitur *Data Table* spreadsheet.</p>
  <h4>Keterkaitan</h4>
  <p>Memverifikasi Subbab 19.B; mengarah ke kesimpulan kepekaan di Subbab 19.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperhitungkan tanda minus ketika arus yang berubah adalah arus keluar.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan kepekaan relatif tiap arus</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa perubahan nominal yang sama memberi dampak PV lebih besar bila terjadi lebih awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengurutkan arus mana dalam suatu jadwal yang paling sensitif terhadap perubahan nominal Rp1.000.000.</p>
  <h4>Poin bahasan</h4>
  <p>Turunan parsial $\frac{\partial PV_0}{\partial CF_k} = v^{t_k}$ yang menurun secara eksponensial terhadap $t_k$. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $i \gt  0$ dan $t_1 \lt  t_2$, berlaku $v^{t_1} \gt  v^{t_2}$, sehingga arus lebih awal selalu lebih peka per rupiah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $v^{t_k}$ untuk setiap tanggal arus; arus dengan $t_k$ terkecil memiliki dampak PV terbesar per unit perubahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $i=8\%$, tambahan Rp1jt di $t=1$ bernilai Rp925.926, di $t=2$ bernilai Rp857.339, dan di $t=4$ hanya Rp735.030. Latihan: Tentukan rasio kepekaan arus $t=1$ dibanding arus $t=4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas turunan terhadap $i$ (durasi termodifikasi, milik Buku 16 dan 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan inti konseptual Bab 19; dirapikan di Subbab 19.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka arus yang nominalnya paling besar di akhir tenor pasti paling peka per rupiah perubahan.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat selisih nilai dan dampak ke variabel $X$</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan perubahan satu arus menjadi penyesuaian langsung pada pembayaran penyeimbang $X$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung seberapa besar $X$ bergeser bila satu arus lain berubah tanpa mengulang dari awal.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $\Delta X = \dfrac{\Delta PV_0}{\sum c_k v^{t_k}}$ (bila koefisien penyeimbang diketahui). Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format catatan: arus berubah, $\Delta CF_m$, $\Delta PV_0$, dan dampak $\Delta X$ (bila ada).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat perubahan nominal, efeknya pada PV di titik fokus, dan efeknya pada arus penyeimbang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika perubahan Rp1.000.000 di $t=2$ (Rp857.339) harus diimbangi oleh satu pembayaran tunggal di $t=4$ pada $i=8\%$, maka kompensasi di $t=4$ adalah Rp1.166.400. Latihan: Hitung kompensasi setara bila dilakukan di $t=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas negosiasi legal perubahan jadwal.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 19 dengan konsep persamaan nilai Bab 2; dicek titik fokusnya di Subbab 19.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Memindahkan $\Delta CF_m$ dari $t=2$ ke $t=4$ tanpa mengakumulasikannya dengan $(1+i)^{4-2}$.</p>
  </details>

  <details>
  <summary><h3>F. Memeriksa titik fokus pada analisis kepekaan</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan memastikan selisih nilai dapat dievaluasi di tanggal fokus mana pun secara konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi bahwa $\Delta PV_f = \Delta CF_m (1+i)^{f - t_m}$ konsisten dengan $\Delta PV_0 (1+i)^f$.</p>
  <h4>Poin bahasan</h4>
  <p>Konfirmasi akhir independensi titik fokus pada seluruh perhitungan buku. Sumber: [S2] Broverman (2017) §1.5; [S3] SOA Exam FM Syllabus (Time Value of Money).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta PV_f = \Delta PV_0 (1+i)^f = \Delta CF_m (1+i)^{f - t_m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu $f$ acak (misal $f=4$), hitung $\Delta PV_4$ langsung dari arus berubah, lalu cocokkan dengan $\Delta PV_0 (1+i)^4$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 19.A ($\Delta CF_2 = $ Rp1jt, $i=8\%$), di $f=4$: $\Delta PV_4 = 1.000.000(1{,}08)^2 = Rp1.166.400$, tepat sama dengan Rp1.166.400. Latihan: Uji konsistensi serupa di $f=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian buku lanjutan (Buku 10 amortisasi, Buku 16 obligasi, Buku 19 NPV/IRR, Buku 24 imunisasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 09 secara utuh dan menyerahkan pembaca ke Buku 10 (Pinjaman dan Amortisasi) serta kelompok lanjutan Matematika Keuangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa faktor konversi dari $f=0$ ke $f=4$ juga berlaku sama untuk selisih $\Delta PV$.</p>
  </details>

</details>

<h1>Blueprint Buku 36: Model Penggantian dan Pemeliharaan</h1>
<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 05. Model Antrean, Simulasi, dan Inventori | <strong>Berkas:</strong> <code>Blueprint Buku 36.md</code></p>
<p><strong>Sasaran pembaca:</strong> Mahasiswa sarjana matematika terapan, teknik industri, riset operasi, dan insinyur keandalan atau analis aset yang telah memahami dasar probabilitas, teori pembaruan, serta konsep dasar biaya operasi dan ingin merancang kebijakan penggantian dan pemeliharaan peralatan secara kuantitatif.</p>
<p><strong>Tujuan umum buku:</strong> Mampu memodelkan penuaan aset dan biaya kepemilikan, menentukan umur penggantian ekonomis deterministik maupun stokastik (penggantian usia, penggantian blok, perbaikan minimal, penggantian kelompok), menjadwalkan pemeliharaan pencegahan dan inspeksi optimal, menaksir parameter dari data lapangan, serta menyusun kajian kasus penggantian armada dan kompresor pabrik.</p>
<p><strong>Struktur:</strong> 19 bab dan 99 subbab (variasi jumlah subbab per bab: 5, 5, 6, 5, 5, 6, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 6). Format mengikuti standar HTML murni dengan toggle terlipat interaktif, hierarki H2/H3/H4, serta delapan label Brief berurutan.</p>
<p><strong>Peta cakupan terhadap rumpun 05:</strong> Menutup rangkaian Rumpun 05 setelah elemen antrean dan model pelayan (Buku 29 hingga 32), simulasi peristiwa diskret dan Monte Carlo (Buku 33 dan 34), serta manajemen inventori (Buku 35). Fokus Buku 36 murni pada kebijakan penggantian berdasar usia atau jam jalan beserta biaya pemeliharaan; distribusi kegagalan dan umur pakai dasarnya menjadi milik cabang Probabilitas, keandalan komponen dan sistem menjadi milik Buku 13 dan 14, serta persediaan suku cadang dibahas di Buku 35.</p>

<h2>Daftar Bab Buku 36</h2>

<details>
<summary><h2>Bab 1: Gagasan Dasar Penggantian dan Siklus Hidup Aset</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membangun kerangka konseptual keputusan penggantian peralatan industri, memetakan fase penuaan fisik dan keusangan ekonomis, serta menetapkan ruang lingkup analisis kuantitatif biaya kepemilikan.</p>
  <details>
  <summary><h3>A. Alat Menua, Penurunan Efisiensi, dan Kenaikan Biaya</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pendorong fisik dan ekonomis yang menyebabkan total biaya tahunan peralatan meningkat seiring bertambahnya usia atau jam jalan. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi pendorong fisik dan ekonomis yang menyebabkan total biaya tahunan peralatan meningkat seiring bertambahnya usia atau jam jalan. [S3]</p>
  <h4>Poin bahasan</h4><p>Membedakan degradasi mekanis, kelelahan material, dan penurunan efisiensi energi pada mesin berputar. Memetakan hubungan antara usia operasi, frekuensi gangguan mendadak, dan biaya perawatan korektif. Menjelaskan konsep keusangan teknologi ketika unit baru memiliki biaya operasi jauh lebih rendah dibanding unit lama.</p>
  <h4>Definisi &amp; notasi</h4><p>Usia kalender $t$ (tahun atau bulan), jam jalan kumulatif $h$ (jam), biaya perolehan awal $P$ (rupiah), nilai sisa $S(t)$, biaya operasi dan pemeliharaan per periode $O(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan awal: (1) catat harga beli $P$ dan taksiran masa pakai teknis; (2) himpun riwayat biaya servis per tahun $O(k)$ untuk $k=1,\dots,n$; (3) amati tren penurunan nilai jual kembali $S(k)$; (4) tandai titik ketika kenaikan $O(k)$ mulai melampaui penghematan depresiasi $P-S(k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa sentrifugal berharga $P = 120.000.000$ rupiah mengalami kenaikan biaya perawatan tahunan dari $8.000.000$ rupiah pada tahun ke-1 menjadi $24.000.000$ rupiah pada tahun ke-4 akibat keausan segel dan bantalan. Latihan: klasifikasikan tiga pendorong penggantian untuk genset diesel rumah sakit berdasarkan jam jalan, konsumsi bahan bakar, dan regulasi emisi.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas identifikasi fenomena penuaan dan pengelompokan komponen biaya; penurunan rumus umur ekonomis optimal diserahkan ke Bab 2 dan Bab 3.</p>
  <h4>Keterkaitan</h4><p>Memerlukan pemahaman dasar matematika aljabar dan konsep arus kas tahunan. Menjadi fondasi pemilihan struktur biaya pada Bab 2 dan penyusunan tabel biaya per umur pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan umur pakai teknis (batas mesin masih bisa menyala) dengan umur ekonomis (batas mesin paling murah untuk dioperasikan).</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi Kebijakan Penggantian dan Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan strategi penggantian reaktif, preventif berbasis usia, berbasis blok, berbasis kondisi, dan penggantian kelompok. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan strategi penggantian reaktif, preventif berbasis usia, berbasis blok, berbasis kondisi, dan penggantian kelompok. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Membandingkan perbaikan korektif setelah gagal dengan penggantian preventif sebelum gagal. Menjelaskan perbedaan penggantian berbasis usia (age-based) dan berbasis waktu kalender tetap (block-based). Menempatkan penggantian kelompok dan pemeliharaan berbasis kondisi dalam hierarki keputusan aset.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya penggantian preventif $c_p$, biaya penggantian akibat kegagalan mendadak $c_f$ dengan syarat lazim $c_f \gt c_p$, selang penggantian rencana $T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks klasifikasi: (1) tentukan apakah kegagalan bersifat mendadak atau degradatif; (2) bandingkan rasio biaya $c_f / c_p$; (3) cek apakah laju kegagalan meningkat terhadap usia; (4) pilih kelas kebijakan: korektif bila laju konstan, preventif bila laju meningkat dan $c_f \gt c_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Lampu jalan LED berbiaya ganti satuan tinggi saat mobil tangga dipanggil mendadak cocok memakai penggantian kelompok. Latihan: tentukan kategori kebijakan yang paling tepat untuk bantalan turbin pembangkit listrik, ban truk logistik, dan lampu indikator panel kontrol.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada taksonomi keputusan; formulasi stokastik masing-masing kebijakan dibahas secara terpisah pada Bab 6 hingga Bab 10.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemetaan komponen biaya dari Subbab 1A dan mengarahkan pembaca ke alur pemilihan model pada Bab 6, 7, 9, dan 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pemeliharaan preventif selalu lebih murah dibanding menunggu rusak padahal untuk laju kegagalan konstan penggantian dini justru memboroskan umur pakai.</p>
  </details>
  <details>
  <summary><h3>C. Variabel Indeks Usia: Waktu Kalender vs. Jam Jalan</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan metrik pemakaian yang tepat sebagai variabel bebas model penggantian agar laju degradasi terukur secara adil. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan metrik pemakaian yang tepat sebagai variabel bebas model penggantian agar laju degradasi terukur secara adil. [S3]</p>
  <h4>Poin bahasan</h4><p>Membandingkan penggunaan usia kalender, jam jalan, siklus beban, dan kilometer tempuh sebagai indeks keausan. Menganalisis bias perhitungan ketika aset berutilisasi tinggi dan rendah disatukan dalam satu basis waktu kalender. Menyusun aturan konversi jam jalan ke ekuivalen tahun operasi pada utilisasi nominal.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks pemakaian $u(t)$, laju utilisasi rata-rata $\bar{r} = \Delta u / \Delta t$, konversi ekuivalen usia $t_{\text{eq}} = u / \bar{r}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan indeks: (1) uji korelasi antara jumlah kerusakan historis dengan usia kalender versus jam jalan; (2) hitung koefisien variasi utilisasi antarunit dalam armada; (3) jika utilisasi heterogen, pakai jam jalan atau kilometer sebagai indeks utama model.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua kompresor berumur kalender 3 tahun: Unit A bekerja $2.000$ jam/tahun (total $6.000$ jam) sedangkan Unit B bekerja $6.000$ jam/tahun (total $18.000$ jam). Menjadwalkan overhaul berdasarkan tahun kalender membuat Unit A terlalu cepat diservis dan Unit B rawan rusak. Latihan: konversi interval servis $10.000$ jam menjadi interval bulan untuk lini produksi yang beroperasi $16$ jam/hari selama $25$ hari/bulan.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemilihan variabel indeks; estimasi distribusi umur pakai dari data sensor dan tersensor dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Prasyarat pemodelan armada heterogen pada Bab 16 dan pembacaan tabel biaya per jam jalan pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan usia kalender untuk peralatan yang beroperasi musiman sehingga umur pakai ekonomis tampak terlalu pendek atau terlalu panjang.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Biaya Kepemilikan, Henti Operasi, dan Nilai Sisa</h3></summary>
  <p><strong>Catatan:</strong> Merinci seluruh komponen biaya yang relevan dalam fungsi tujuan penggantian serta membedakan biaya relevan dari biaya terbenam. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merinci seluruh komponen biaya yang relevan dalam fungsi tujuan penggantian serta membedakan biaya relevan dari biaya terbenam. [S3]</p>
  <h4>Poin bahasan</h4><p>Membedakan belanja modal $P$, biaya perawatan rutin, biaya suku cadang, biaya energi, dan penalti henti operasi (downtime). Mengidentifikasi biaya terbenam (sunk cost) yang wajib dikeluarkan dari analisis penggantian prospektif. Memasukkan nilai jual kembali (salvage value) dan biaya pembongkaran ke arus kas akhir siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya modal $P$, biaya operasi dan pemeliharaan $M_k$, biaya henti produksi $D_k = d \cdot \tau_k$ (dengan $d$ tarif kehilangan produksi per jam dan $\tau_k$ durasi henti), nilai sisa bersih $S_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyusunan biaya relevan: (1) catat hanya arus kas masa depan yang berubah akibat keputusan penggantian; (2) abaikan harga beli historis unit lama dan gunakan nilai pasar saat ini $S_{\text{lama}}$ sebagai biaya peluang mempertahankan unit lama; (3) hitung biaya bersih siklus $C(n) = P - S_n + \sum_{k=1}^n (M_k + D_k)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin cetak lama dibeli 4 tahun lalu seharga $500.000.000$ rupiah dan kini nilai pasarnya $150.000.000$ rupiah. Nilai yang dipakai dalam keputusan penggantian adalah biaya peluang $150.000.000$ rupiah, bukan $500.000.000$ rupiah. Latihan: susun daftar biaya relevan dan biaya terbenam untuk kasus penggantian forklift gudang.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup definisi dan klasifikasi arus kas relevan; perlakuan pajak dan inflasi dibatasi sebagai perluasan terpisah di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama perhitungan biaya rata-rata tahunan di Bab 2 dan biaya tahunan ekuivalen di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan harga beli historis aset lama (sunk cost) ke dalam perbandingan alternatif sehingga keputusan bias untuk mempertahankan mesin boros.</p>
  </details>
  <details>
  <summary><h3>E. Batas Analisis Model Penggantian terhadap Cabang Terkait</h3></summary>
  <p><strong>Catatan:</strong> Mempertegas batas cakupan Buku 36 agar tidak tumpang tindih dengan cabang Probabilitas, Keandalan, maupun Buku 35 tentang Inventori. [S1] [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertegas batas cakupan Buku 36 agar tidak tumpang tindih dengan cabang Probabilitas, Keandalan, maupun Buku 35 tentang Inventori. [S1] [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Menjelaskan distribusi kegagalan Weibull dan eksponensial sebagai masukan eksogen dari cabang Probabilitas. Membedakan optimasi keandalan struktur seri-paralel (Buku 13 dan 14) dari penjadwalan penggantian dan pemeliharaan ekonomis. Memisahkan kebijakan pemesanan suku cadang (Buku 35) dari penentuan selang penggantian mesin utama.</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka parameter: fungsi distribusi kumulatif kegagalan $F(t)$, fungsi keandalan $R(t)=1-F(t)$, biaya kekurangan suku cadang (input dari Buku 35).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist integrasi: (1) pastikan apakah kebutuhan buku adalah merancang struktur komponen atau menentukan waktu ganti; (2) bila membutuhkan optimasi titik pesan ulang suku cadang, rujuk Buku 35; (3) bila membutuhkan uji kecocokan distribusi statistik lanjut, rujuk buku Statistika/Probabilitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pabrik kertas, tim keandalan memakai Buku 14 untuk menghitung peluang berfungsinya sistem pendingin paralel, memakai Buku 35 untuk stok segel mekanis, dan memakai Buku 36 untuk menentukan apakah pompa diganti setiap $18.000$ jam. Latihan: petakan tiga masalah operasional pabrik gula ke buku yang paling tepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ulang penurunan distribusi probabilitas dasar maupun rumus EOQ/(s,S) inventori.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 36 dengan ekosistem Rumpun 05 (khususnya Buku 35) serta prasyarat cabang Probabilitas dan Buku 13-14.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan biaya pemesanan stok suku cadang berulang dengan biaya tetap penggantian unit produksi tanpa memisahkan horizon siklusnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Biaya Rata-Rata per Tahun dan Nilai Sisa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan model penggantian deterministik paling mendasar tanpa diskonto bunga, menghitung kurva biaya rata-rata tahunan $A(n)$, serta mengidentifikasi umur ekonomis minimum.</p>
  <details>
  <summary><h3>A. Formulasi Total Biaya Siklus tanpa Nilai Waktu Uang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun persamaan total biaya kumulatif dan biaya rata-rata per tahun untuk satu siklus pemakaian selama $n$ periode diskret. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun persamaan total biaya kumulatif dan biaya rata-rata per tahun untuk satu siklus pemakaian selama $n$ periode diskret. [S3]</p>
  <h4>Poin bahasan</h4><p>Menurunkan depresiasi kumulatif $P - S_n$ dan biaya perawatan kumulatif $\sum_{k=1}^n M_k$. Menjelaskan interpretasi geometris biaya rata-rata $A(n)$ sebagai kemiringan garis dari titik asal ke kurva biaya total. Memeriksa asumsi pengulangan siklus identik tanpa inflasi dan tanpa suku bunga.</p>
  <h4>Definisi &amp; notasi</h4><p>Total biaya siklus $TC(n) = P - S_n + \sum_{k=1}^n M_k$, biaya rata-rata tahunan $A(n) = TC(n)/n$ (rupiah/tahun).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) susun tabel indeks $n=1,2,\dots,N$; (2) hitung $P-S_n$ dan kumulatif $\sum M_k$; (3) jumlahkan menjadi $TC(n)$; (4) bagi dengan $n$ untuk memperoleh $A(n)$; (5) pilih $n^*$ yang meminimalkan $A(n)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Diketahui $P=100$ juta rupiah, $S_n = [70, 50, 35, 25, 20]$ juta, dan $M_n = [10, 14, 20, 28, 38]$ juta untuk $n=1,\dots,5$. Diperoleh $TC(1)=40$, $TC(2)=74$, $TC(3)=109$, $TC(4)=147$, $TC(5)=190$ juta; sehingga $A(1)=40,00$, $A(2)=37,00$, $A(3)=36,33$, $A(4)=36,75$, $A(5)=38,00$ juta/tahun. Umur ekonomis $n^* = 3$ tahun. Latihan: hitung $n^*$ bila $P$ naik menjadi $120$ juta dengan $S_n$ dan $M_n$ tetap.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan nilai waktu uang ($i=0$); efek suku bunga diskonto ditambahkan pada Bab 3.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan struktur biaya relevan Subbab 1D dan menjadi dasar pembanding sebelum memasukkan diskonto pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $A(n)$ dengan memakai biaya perawatan tahun ke-$n$ saja ($M_n$) alih-alih jumlah kumulatif $\sum_{k=1}^n M_k$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Marjinal Umur Ekonomis Optimal</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kriteria perbandingan biaya marjinal tahun berikutnya terhadap rata-rata biaya tahun berjalan untuk menentukan titik berhenti optimal. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan kriteria perbandingan biaya marjinal tahun berikutnya terhadap rata-rata biaya tahun berjalan untuk menentukan titik berhenti optimal. [S3]</p>
  <h4>Poin bahasan</h4><p>Menurunkan biaya marjinal periode ke-$k$: $MC_k = M_k + (S_{k-1} - S_k)$ dengan $S_0 = P$. Membuktikan $A(n)$ turun jika dan hanya jika $MC_n \lt A(n-1)$. Mengidentifikasi syarat keunikan minimum global ketika $MC_k$ naik monoton.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya marjinal tahun ke-$k$: $MC_k = M_k + S_{k-1} - S_k$, syarat optimal diskret: $MC_n \le A(n-1)$ dan $MC_{n+1} \gt A(n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian aljabar: (1) tulis $A(n) = \frac{(n-1)A(n-1) + MC_n}{n}$; (2) kurangi kedua ruas dengan $A(n-1)$ sehingga $A(n) - A(n-1) = \frac{MC_n - A(n-1)}{n}$; (3) simpulkan tanda perubahan $A(n)$ dari selisih $MC_n - A(n-1)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Subbab 2A: $MC_1 = 10+30 = 40$, $MC_2 = 14+20 = 34 \lt 40$, $MC_3 = 20+15 = 35 \lt 37,00$, $MC_4 = 28+10 = 38 \gt 36,33$. Oleh karena itu berhenti tepat di akhir tahun ke-3 ($n^* = 3$). Latihan: berikan contoh numerik ketika $MC_k$ tidak monoton sehingga muncul dua titik minimum lokal.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku pada kasus deterministik tanpa diskonto dan tanpa perubahan teknologi antar siklus.</p>
  <h4>Keterkaitan</h4><p>Memperkuat prosedur tabel Bab 2A dan menjadi analog langsung aturan Challenger-Defender pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghentikan perhitungan pada titik pertama $MC_k$ mulai naik ($k=2$ ke $k=3$), padahal selama $MC_k \lt A(k-1)$ rata-rata $A(k)$ masih terus turun.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Pola Depresiasi Nilai Sisa terhadap Umur Ekonomis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sensitivitas $n^*$ terhadap pola penurunan nilai jual kembali (garis lurus, saldo menurun, atau nilai sisa nol). [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas $n^*$ terhadap pola penurunan nilai jual kembali (garis lurus, saldo menurun, atau nilai sisa nol). [S3]</p>
  <h4>Poin bahasan</h4><p>Membandingkan depresiasi garis lurus $S_k = P(1 - k/N)$ dan saldo menurun $S_k = P(1-\delta)^k$. Menjelaskan mengapa aset dengan penurunan nilai sisa tajam di awal (seperti kendaraan baru) cenderung memiliki umur ekonomis lebih panjang. Mengevaluasi kasus ekstrem $S_k = 0$ untuk peralatan khusus tanpa pasar sekunder.</p>
  <h4>Definisi &amp; notasi</h4><p>Saldo menurun: $S_k = P(1-\delta)^k$ dengan laju depresiasi $\delta \in (0,1)$, depresiasi tahunan $D_k = S_{k-1} - S_k = \delta S_{k-1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis komparatif: (1) tetapkan $P$ dan deret $M_k$ tetap; (2) hitung $A(n)$ untuk tiga profil $S_k$: garis lurus, saldo menurun cepat, dan nol; (3) bandingkan pergeseran $n^*$ dan nilai $A(n^*)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $P=100$ juta dan $M_k=[10,14,20,28,38]$ juta tetapi nilai sisa menjadi nol ($S_k=0$ untuk semua $k$), maka $TC(n)=[110,124,144,172,210]$ dan $A(n)=[110,62,48,43,42]$ juta/tahun; umur optimal bergeser dari 3 tahun menjadi 5 tahun. Latihan: uji $\delta=0,2$ dan $\delta=0,4$ pada nilai sisa saldo menurun.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan depresiasi nilai pasar aktual, bukan depresiasi akuntansi perpajakan; implikasi pajak tidak dihitung di sini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 2B dan menjadi masukan skenario sensitivitas pada Bab 12 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai buku akuntansi sebagai pengganti nilai pasar sisa $S_k$ dalam analisis penggantian operasional.</p>
  </details>
  <details>
  <summary><h3>D. Model Kontinu Biaya Rata-Rata Tanpa Diskonto</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup umur penggantian ekonomis kontinu menggunakan kalkulus diferensial untuk biaya operasi meningkat halus. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup umur penggantian ekonomis kontinu menggunakan kalkulus diferensial untuk biaya operasi meningkat halus. [S3]</p>
  <h4>Poin bahasan</h4><p>Merumuskan biaya rata-rata kontinu $A(T) = \frac{P - S(T) + \int_0^T m(t)\,dt}{T}$. Menurunkan syarat stasioner orde pertama $A'(T) = 0$. Menguji syarat kecukupan orde kedua agar $T^*$ merupakan minimum global.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju biaya operasi kontinu $m(t)$ (rupiah/tahun), fungsi nilai sisa terdiferensialkan $S(T)$, syarat optimum $m(T^*) - S'(T^*) = A(T^*)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diferensiasi: (1) tulis $T \cdot A(T) = P - S(T) + \int_0^T m(t)\,dt$; (2) turunkan kedua ruas terhadap $T$ sehingga $A(T) + T A'(T) = -S'(T) + m(T)$; (3) atur $A'(T^*)=0$ lalu selesaikan $T^*$ secara analitik atau numerik.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $P=80$ juta, $S(T)=0$, dan $m(t) = 10 + 4t$ juta/tahun, maka $A(T) = \frac{80 + 10T + 2T^2}{T} = \frac{80}{T} + 10 + 2T$. Turunan $A'(T) = -80/T^2 + 2 = 0$ memberi $T^* = \sqrt{40} \approx 6,32$ tahun dengan biaya minimum $A(T^*) = 10 + 4\sqrt{40} \approx 35,30$ juta/tahun. Latihan: turunkan $T^*$ bila $S(T) = 80 e^{-0,25 T}$ dan $m(t)=10+4t$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk model kontinu deterministik tanpa suku bunga diskonto.</p>
  <h4>Keterkaitan</h4><p>Menjembatani model tabel diskret Bab 2A-2B dengan pendekatan kalkulus pembaruan kontinu Bab 5 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku $-S'(T)$ ketika $S(T)$ tidak konstan, padahal laju penurunan nilai sisa merupakan bagian dari biaya marjinal.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Model Tanpa Diskonto dan Titik Balik Keputusan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kapan pendekatan $A(n)$ tanpa diskonto cukup memadai dan kapan distorsi nilai waktu uang mulai mengubah pilihan $n^*$. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan pendekatan $A(n)$ tanpa diskonto cukup memadai dan kapan distorsi nilai waktu uang mulai mengubah pilihan $n^*$. [S3]</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi kondisi proyek jangka pendek (kurang dari 2 tahun) dengan suku bunga rendah. Menjelaskan bias model $i=0$ yang cenderung memperpanjang atau menggeser umur ekonomis dibanding model berdiskonto. Menyusun aturan praktis untuk berpindah ke Biaya Tahunan Ekuivalen (EAC) di Bab 3.</p>
  <h4>Definisi &amp; notasi</h4><p>Horizon siklus $n$, tingkat suku bunga riil $i$, selisih hasil $n^*(i=0)$ versus $n^*(i \gt 0)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kelayakan: (1) hitung $n^*$ dengan $i=0$; (2) bila $n^* \ge 3$ tahun atau biaya modal melebihi 8% per tahun, lanjutkan wajib ke perhitungan EAC pada Bab 3; (3) dokumentasikan besaran selisih biaya rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit dengan investasi awal besar $P=200$ juta dan umur ekonomis 6 tahun tanpa diskonto akan memiliki beban biaya modal tahunan yang diremehkan cukup signifikan jika suku bunga pinjaman mencapai 12% per tahun. Latihan: jelaskan secara kualitatif mengapa kenaikan suku bunga $i$ umumnya menggeser $n^*$ menjadi lebih panjang pada mesin berbiaya awal tinggi.</p>
  <h4>Batas Cakupan</h4><p>Bersifat diagnostik dan transisional; perhitungan diskonto penuh dilaksanakan di Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan memotivasi langsung kebutuhan faktor bunga majemuk pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai $A(n)$ tanpa diskonto untuk aset bernilai miliaran rupiah dengan umur pakai lebih dari 5 tahun di lingkungan suku bunga tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Nilai Waktu Uang, Biaya Tahunan Ekuivalen, dan Pengaruh Diskonto</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model deterministik Bab 2 dengan memasukkan suku bunga diskonto $i$, menurunkan Nilai Kini Total dan Biaya Tahunan Ekuivalen (EAC), serta membandingkan aset lama dan baru melalui analisis Defender-Challenger.</p>
  <details>
  <summary><h3>A. Faktor Diskonto dan Nilai Kini Biaya Kepemilikan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai kini (Present Worth) dari seluruh arus kas pembelian, pemeliharaan, dan nilai sisa selama satu siklus pemakaian $n$ tahun. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai kini (Present Worth) dari seluruh arus kas pembelian, pemeliharaan, dan nilai sisa selama satu siklus pemakaian $n$ tahun. [S3]</p>
  <h4>Poin bahasan</h4><p>Menuliskan faktor nilai kini tunggal $(P/F, i, k) = (1+i)^{-k}$. Menjumlahkan nilai kini biaya perawatan $M_k$ dan mengurangi nilai kini nilai sisa $S_n$. Membandingkan arus kas awal tahun versus akhir tahun secara konsisten.</p>
  <h4>Definisi &amp; notasi</h4><p>Suku bunga diskonto $i \gt 0$ per periode, faktor diskonto $v = (1+i)^{-1}$, nilai kini total siklus $PW(n) = P + \sum_{k=1}^n M_k v^k - S_n v^n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur nilai kini: (1) tetapkan konvensi arus kas (pembelian $P$ di $t=0$, $M_k$ dan $S_k$ di akhir tahun $k$); (2) hitung $v^k = (1+i)^{-k}$ untuk setiap $k$; (3) kalikan dan jumlahkan seluruh arus kas terdiskonto untuk mendapatkan $PW(n)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $P=100$ juta, $i=10\%$ ($v=1/1,1$), $M_1=10$, $M_2=14$, $S_2=50$ juta: $PW(2) = 100 + 10/1,1 + 14/1,21 - 50/1,21 = 100 + 9,0909 + 11,5702 - 41,3223 = 79,3388$ juta rupiah. Latihan: hitung $PW(3)$ bila $M_3=20$ juta dan $S_3=35$ juta pada $i=10\%$.</p>
  <h4>Batas Cakupan</h4><p>Belum menyetarakan perbedaan panjang siklus $n$; perbandingan lintas $n$ dilakukan memakai EAC pada Subbab 3B.</p>
  <h4>Keterkaitan</h4><p>Memperluas persamaan $TC(n)$ Bab 2A ke lingkungan suku bunga $i \gt 0$.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan langsung $PW(2)$ dengan $PW(5)$ padahal keduanya melayani durasi waktu yang tidak sama.</p>
  </details>
  <details>
  <summary><h3>B. Biaya Tahunan Ekuivalen (EAC) dan Faktor Pemulihan Modal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah $PW(n)$ menjadi biaya tahunan seragam ekuivalen $EAC(n)$ agar berbagai alternatif umur pakai dapat dibandingkan secara adil. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengubah $PW(n)$ menjadi biaya tahunan seragam ekuivalen $EAC(n)$ agar berbagai alternatif umur pakai dapat dibandingkan secara adil. [S3]</p>
  <h4>Poin bahasan</h4><p>Menurunkan faktor pemulihan modal $(A/P, i, n) = \frac{i(1+i)^n}{(1+i)^n - 1}$. Menunjukkan sifat ekuivalensi $EAC(n)$ dengan biaya rantai pengulangan tak terhingga (capitalized cost dibagi $i$). Membuktikan $EAC(n) \to A(n)$ saat $i \to 0^+$.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor pemulihan modal $CRF(i,n) = \frac{i}{1 - v^n}$, Biaya Tahunan Ekuivalen $EAC(n) = PW(n) \cdot CRF(i,n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung $PW(n)$ dari Subbab 3A; (2) hitung $CRF(i,n) = \frac{i}{1-(1+i)^{-n}}$; (3) kalikan untuk memperoleh $EAC(n)$; (4) ulangi untuk $n=1,2,\dots,N$ dan pilih $n^*$ dengan $EAC(n^*)$ terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan Subbab 3A ($i=10\%$): untuk $n=1$ ($S_1=70, M_1=10$), $PW(1)=100+(10-70)/1,1=45,4545$ juta, $CRF(0,1,1)=1,1$, sehingga $EAC(1)=50,00$ juta/tahun. Untuk $n=2$, $PW(2)=79,3388$ juta, $CRF(0,1,2)=0,57619$, sehingga $EAC(2)=45,71$ juta/tahun. Latihan: hitung $EAC(3)$ dan tentukan apakah $n^*=3$ lebih murah daripada $n^*=2$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk pengulangan siklus aset identik (repeatable assumptions) dengan suku bunga konstan.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar penentuan umur ekonomis berdiskonto bagi Bab 12, Bab 16, dan kajian kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor anuitas biasa $(P/A, i, n)$ untuk mengalikan $PW(n)$ alih-alih faktor pemulihan modal $(A/P, i, n)$.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Tertutup Pemulihan Modal dan Nilai Sisa</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan perhitungan $EAC(n)$ dengan memisahkan biaya modal bersih $(P-S_n)(A/P,i,n) + i S_n$ dari deret perawatan. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan perhitungan $EAC(n)$ dengan memisahkan biaya modal bersih $(P-S_n)(A/P,i,n) + i S_n$ dari deret perawatan. [S3]</p>
  <h4>Poin bahasan</h4><p>Membuktikan identitas $(P - S_n v^n)(A/P,i,n) = (P-S_n)(A/P,i,n) + i S_n$. Menjelaskan makna ekonomi $i S_n$ sebagai biaya peluang tahunan dari modal yang masih tertahan di nilai sisa. Mempercepat perhitungan tangan untuk berbagai alternatif nilai sisa.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya modal ekuivalen tahunan $CR(n) = (P - S_n)CRF(i,n) + i S_n$, komponen perawatan tahunan ekuivalen $EAM(n) = \left(\sum_{k=1}^n M_k v^k\right) CRF(i,n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembuktian: (1) tulis $S_n v^n = S_n - S_n(1-v^n)$; (2) substitusi ke $P - S_n v^n$; (3) kalikan dengan $CRF(i,n) = \frac{i}{1-v^n}$ sehingga $S_n(1-v^n)CRF(i,n) = i S_n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $P=100, S_2=50, i=10\%$: $(100-50)(0,57619) + 0,10(50) = 28,8095 + 5,0 = 33,8095$ juta/tahun. Ditambah $EAM(2) = (10/1,1 + 14/1,21)(0,57619) = 11,9048$ juta/tahun, total $EAC(2) = 45,7143$ juta/tahun (persis sama dengan Subbab 3B). Latihan: verifikasi identitas ini untuk $n=3$.</p>
  <h4>Batas Cakupan</h4><p>Identitas aljabar eksak untuk suku bunga diskonto konstan.</p>
  <h4>Keterkaitan</h4><p>Mempermudah verifikasi silang perhitungan EAC pada Subbab 3B dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku $i S_n$ sehingga seolah-olah modal yang terikat pada nilai sisa tidak memiliki biaya peluang.</p>
  </details>
  <details>
  <summary><h3>D. Uji Marjinal Berdiskonto dan Aturan Defender-Challenger</h3></summary>
  <p><strong>Catatan:</strong> Memutuskan kapan aset lama (Defender) harus dipertahankan satu tahun lagi versus segera diganti oleh aset baru (Challenger). [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan aset lama (Defender) harus dipertahankan satu tahun lagi versus segera diganti oleh aset baru (Challenger). [S3]</p>
  <h4>Poin bahasan</h4><p>Merumuskan biaya marjinal mempertahankan Defender pada tahun ke-$k$: $MC_k = S_{k-1}(1+i) - S_k + M_k$. Menetapkan aturan keputusan: ganti Defender sekarang jika $MC_1(\text{Defender}) \gt EAC^*(\text{Challenger})$. Membedakan kasus ketika biaya Defender turun sesaat karena overhaul besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai pasar Defender saat ini $S_0^D$, proyeksi nilai sisa akhir tahun $S_1^D$, biaya operasi tahun depan $M_1^D$, biaya tahunan minimum Challenger $EAC^*_C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur Defender-Challenger: (1) hitung umur ekonomis dan $EAC^*_C$ untuk Challenger; (2) hitung $MC_1^D = S_0^D(1+i) - S_1^D + M_1^D$ untuk Defender (basis akhir tahun); (3) jika $MC_1^D \le EAC^*_C$, pertahankan Defender 1 tahun lagi dan ulangi uji tahun depan; jika tidak, ganti sekarang.</p>
  <h4>Contoh &amp; latihan</h4><p>Challenger memiliki $EAC^*_C = 45$ juta/tahun pada $i=10\%$. Defender saat ini bernilai pasar $S_0^D=40$ juta, akhir tahun $S_1^D=30$ juta, dan biaya perawatan tahun depan $M_1^D=34$ juta. Maka $MC_1^D = 40(1,1) - 30 + 34 = 48$ juta $\gt 45$ juta, sehingga Defender sebaiknya diganti sekarang. Latihan: berapa nilai maksimum $M_1^D$ agar Defender tetap layak dipertahankan 1 tahun lagi?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada asumsi biaya Challenger stabil untuk siklus masa depan; inovasi teknologi mendadak dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kriteria EAC Subbab 3B-3C ke masalah penggantian aset aktual yang sedang beroperasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai buku Defender alih-alih nilai pasar aktual $S_0^D$, atau lupa menambahkan bunga $(1+i)$ pada $S_0^D$.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Suku Bunga dan Inflasi terhadap Umur Ekonomis</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana perubahan suku bunga nominal, inflasi umum, dan suku bunga riil menggeser nilai $n^*$ dan $EAC(n^*)$. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana perubahan suku bunga nominal, inflasi umum, dan suku bunga riil menggeser nilai $n^*$ dan $EAC(n^*)$. [S3]</p>
  <h4>Poin bahasan</h4><p>Menerapkan persamaan Fisher $(1+i_{\text{nom}}) = (1+i_{\text{riil}})(1+f)$. Menjaga konsistensi pasangan arus kas riil dengan suku bunga riil, atau arus kas nominal dengan suku bunga nominal. Menjelaskan pergeseran $n^*$ ketika suku bunga naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Inflasi tahunan $f$, suku bunga nominal $i_{\text{nom}}$, suku bunga riil $i_{\text{riil}} = \frac{1+i_{\text{nom}}}{1+f} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyesuaian inflasi: (1) periksa apakah data proyeksi $M_k$ dan $S_k$ dinyatakan dalam rupiah tahun dasar (riil) atau rupiah berjalan (nominal); (2) bila riil, diskontokan dengan $i_{\text{riil}}$; (3) bila nominal, diskontokan dengan $i_{\text{nom}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $i_{\text{nom}} = 12\%$ dan inflasi $f = 4\%$, maka $i_{\text{riil}} = (1,12/1,04) - 1 = 7,69\%$. Memakai $i_{\text{nom}}=12\%$ pada arus kas riil akan mendiskonto terlalu berat dan menghasilkan $EAC$ yang keliru. Latihan: hitung $i_{\text{riil}}$ bila $i_{\text{nom}}=10\%$ dan $f=5\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan inflasi berbeda (eskalasi khusus) antara suku cadang dan harga beli mesin baru secara stokastik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3 sebagai jembatan ke analisis sensitivitas dan proyeksi armada multi-tahun pada Bab 12 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampur arus kas konstan (riil) dengan suku bunga nominal yang sudah memuat premi inflasi.</p>
  </details>
  <details>
  <summary><h3>F. Pemrograman Dinamis Diskret untuk Horizon Terbatas</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan masalah penggantian aset pada horizon waktu terbatas $H$ tahun dengan biaya teknologi berubah menggunakan rekursi mundur. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan masalah penggantian aset pada horizon waktu terbatas $H$ tahun dengan biaya teknologi berubah menggunakan rekursi mundur. [S3]</p>
  <h4>Poin bahasan</h4><p>Menyusun ruang keadaan (umur aset $a$ pada awal tahun $t$) dan ruang keputusan (pertahankan atau ganti). Menuliskan persamaan Bellman rekursi mundur untuk meminimalkan total biaya kini. Membandingkan solusi horizon terbatas terhadap asumsi siklus tak terhingga EAC.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi nilai $V_t(a)$: biaya minimum terdiskonto dari awal tahun $t$ sampai akhir horizon $H$ bila aset saat ini berusia $a$; keputusan $u \in \{\text{Pertahankan}, \text{Ganti}\}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan rekursi: $V_t(a) = \min \{ M(a) + v V_{t+1}(a+1),\; P_t - S(a) + M(0) + v V_{t+1}(1) \}$ dengan kondisi batas terminal $V_H(a) = -S(a)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada horizon pendek 3 tahun sebelum penutupan pabrik, mesin baru yang secara EAC lebih murah belum tentu optimal dibeli di tahun ke-2 karena nilai sisa saat dijual cepat turun drastis. Latihan: selesaikan secara manual rekursi mundur 3 periode untuk aset dengan usia maksimum 3 tahun.</p>
  <h4>Batas Cakupan</h4><p>Ruang keadaan diskret satu dimensi (umur aset saja); model probabilistik transisi kerusakan Markov tidak dibahas mendalam di bab ini.</p>
  <h4>Keterkaitan</h4><p>Memberikan alternatif horizon terbatas terhadap metode EAC tak terhingga (Subbab 3B).</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan EAC horizon tak terhingga untuk proyek konstruksi singkat yang pasti berhenti dalam 2 hingga 3 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Laju Kegagalan, Distribusi Umur Pakai, dan Sifat Monoton IFR</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum antarmuka teknis dari teori keandalan ke pemodelan penggantian stokastik: fungsi kelangsungan hidup, laju kegagalan $r(t)$, sifat IFR/DFR, dan alasan matematis kapan penggantian preventif bermanfaat.</p>
  <details>
  <summary><h3>A. Fungsi Distribusi, Keandalan, dan Waktu Gagal Rata-Rata</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fungsi kepadatan $f(t)$, fungsi distribusi $F(t)$, keandalan $R(t)$, dan Mean Time To Failure (MTTF) sebagai input model penggantian. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan fungsi kepadatan $f(t)$, fungsi distribusi $F(t)$, keandalan $R(t)$, dan Mean Time To Failure (MTTF) sebagai input model penggantian. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Menuliskan hubungan $R(t) = 1 - F(t) = \int_t^\infty f(u)\,du$. Membuktikan rumus integral $MTTF = E[T] = \int_0^\infty R(t)\,dt$ untuk variabel acak nonnegatif. Menghitung momen terbatas $\int_0^T R(t)\,dt = E[\min(T_{\text{gagal}}, T)]$ yang menjadi penyebut rumus penggantian usia.</p>
  <h4>Definisi &amp; notasi</h4><p>Peubah acak umur pakai $X \ge 0$, fungsi keandalan $R(t) = P(X \gt t)$, harapan umur terpangkas $E[\min(X, T)] = \int_0^T R(t)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) pastikan $R(0)=1$, $R(t)$ tak naik, dan $\lim_{t\to\infty} R(t)=0$; (2) gunakan integrasi parsial untuk memperoleh $E[\min(X,T)] = T R(T) + \int_0^T t f(t)\,dt = \int_0^T R(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk distribusi eksponensial $R(t) = e^{-\lambda t}$, $E[\min(X, T)] = \frac{1 - e^{-\lambda T}}{\lambda}$. Bila $\lambda = 0,2$/tahun dan $T=5$ tahun, maka $E[\min(X,5)] = 5(1-e^{-1}) \approx 3,1606$ tahun (lebih kecil dari $MTTF=5$ tahun). Latihan: hitung $E[\min(X,T)]$ untuk umur pakai seragam $U(0, 10)$.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan operasional untuk dipakai di Bab 5 hingga Bab 10; penurunan aksioma probabilitas lengkap berada di cabang Probabilitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan input keandalan dari Buku 13-14 dengan teorema pembaruan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $E[X]$ penuh sebagai panjang siklus rata-rata pada kebijakan penggantian usia padahal siklus dapat terhenti lebih awal di $T$.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Laju Kegagalan (Hazard Rate) dan Interpretasi Fisik</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan fungsi laju kegagalan sesaat $r(t)$ dan menafsirkannya sebagai risiko gagal bersyarat pada usia $t$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan fungsi laju kegagalan sesaat $r(t)$ dan menafsirkannya sebagai risiko gagal bersyarat pada usia $t$. [S1]</p>
  <h4>Poin bahasan</h4><p>Menurunkan $r(t) = f(t)/R(t)$ dari peluang bersyarat $P(t \lt X \le t+\Delta t \mid X \gt t)$. Memulihkan fungsi keandalan dari laju kegagalan kumulatif $H(t) = \int_0^t r(u)\,du$ melalui $R(t) = e^{-H(t)}$. Menjelaskan kurva bak mandi (bathtub curve): fase awal, acak konstan, dan fase aus.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju kegagalan $r(t) = \frac{f(t)}{R(t)}$, laju kegagalan kumulatif $H(t) = -\ln R(t) = \int_0^t r(u)\,du$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) turunkan $f(t)$ dari $F(t)$ atau gunakan bentuk standar; (2) bagi dengan $R(t)$; (3) cek tanda turunan $r'(t)$ untuk menilai fase penuaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk distribusi Weibull dengan parameter bentuk $\beta$ dan skala $\eta$, $R(t) = \exp(-(t/\eta)^\beta)$ dan $r(t) = \frac{\beta}{\eta}(t/\eta)^{\beta-1}$. Saat $\beta=2$, $r(t)$ naik linear terhadap usia $t$ (fase aus). Latihan: hitung $r(t)$ pada $t=500$ dan $t=1.000$ jam untuk $\beta=2,5$ dan $\eta=1.000$ jam.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk peubah acak kontinu; analisis data tersensor untuk estimasi $\beta,\eta$ dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar klasifikasi IFR/DFR pada Subbab 4C dan penentu eksistensi $T^*$ berhingga pada Bab 6 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan $r(t)$ sebagai peluang tak bersyarat sehingga mengira nilainya tidak boleh melebihi 1 (padahal $r(t)$ adalah laju per satuan waktu dan dapat lebih besar dari 1).</p>
  </details>
  <details>
  <summary><h3>C. Kelas Distribusi IFR, DFR, dan Sifat Tanpa Memori</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan distribusi umur pakai ke dalam Increasing Failure Rate (IFR) dan Decreasing Failure Rate (DFR) serta membuktikan mengapa eksponensial menolak penggantian dini. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengelompokkan distribusi umur pakai ke dalam Increasing Failure Rate (IFR) dan Decreasing Failure Rate (DFR) serta membuktikan mengapa eksponensial menolak penggantian dini. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan IFR ($r(t)$ tak turun) dan DFR ($r(t)$ tak naik) beserta perluasannya IFRA/DFRA. Membuktikan sifat tanpa memori distribusi eksponensial: $P(X \gt t+s \mid X \gt t) = P(X \gt s)$. Menunjukkan implikasi operasional bahwa penggantian preventif hanya menguntungkan bila distribusi memiliki penuaan (misalnya IFR dengan $c_f \gt c_p$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat IFR: untuk $s \gt 0$, fungsi survival bersyarat $R(s \mid t) = R(t+s)/R(t)$ tak naik terhadap $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji: (1) hitung $r(t)$ atau $r'(t)$; (2) uji tanda $r'(t)$ pada $t \gt 0$; (3) klasifikasikan: $r'(t) \gt 0$ (IFR, kandidat preventif), $r'(t) = 0$ (eksponensial, tidak perlu preventif), $r'(t) \lt 0$ (DFR, hindari penggantian dini).</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen elektronik dengan kegagalan murni acak berdistribusi eksponensial ($r(t)=\lambda$ konstan) tidak menjadi lebih awet bila diganti setiap 1.000 jam. Sebaliknya, bantalan mekanis dengan Weibull $\beta=3$ bersifat IFR ketat sehingga layak dijadwalkan penggantian preventif. Latihan: klasifikasikan distribusi Gamma($k, \lambda$) untuk $k=1$, $k=0,5$, dan $k=3$.</p>
  <h4>Batas Cakupan</h4><p>Uraian sifat distribusi terbatas pada implikasinya terhadap kebijakan penggantian.</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat cukup utama pada teorema keoptimalan penggantian usia Bab 6 dan perbaikan minimal Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan penggantian preventif berkala pada komponen berdistribusi eksponensial atau DFR yang justru meningkatkan biaya total tanpa menurunkan risiko rusak.</p>
  </details>
  <details>
  <summary><h3>D. Distribusi Weibull, Normal Terpangkas, dan Gamma dalam Pemeliharaan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan karakteristik praktis tiga keluarga distribusi umur pakai yang paling sering muncul pada model penggantian industri. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik praktis tiga keluarga distribusi umur pakai yang paling sering muncul pada model penggantian industri. [S1]</p>
  <h4>Poin bahasan</h4><p>Memetakan sifat parameter bentuk $\beta$ Weibull ($\beta \lt 1$, $\beta = 1$, $\beta \gt 1$) ke mekanisme kegagalan fisik. Menjelaskan distribusi Normal (untuk keausan sangat teratur dengan koefisien variasi kecil) dan syarat pemotongan di $t \ge 0$. Menjelaskan distribusi Gamma/Erlang sebagai jumlah beberapa tahap kerusakan independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Weibull($\beta, \eta$): $MTTF = \eta\,\Gamma(1 + 1/\beta)$. Erlang($k, \lambda$): $MTTF = k/\lambda$, variansi $k/\lambda^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan cepat: (1) keausan mekanis umum -&gt; Weibull $\beta \gt 1$; (2) degradasi bertahap melalui $k$ sub-kejadian -&gt; Erlang/Gamma; (3) dimensi aus presisi tinggi ($\mu \gt 3\sigma$) -&gt; Normal terpangkas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Weibull dengan $\eta = 1.000$ jam dan $\beta = 2$, $MTTF = 1.000\,\Gamma(1,5) = 1.000(0,8862) = 886,2$ jam (lebih kecil dari umur karakteristik $\eta$). Latihan: bandingkan koefisien variasi $CV = \sigma/\mu$ untuk Weibull $\beta=1, 2, 4$ dan jelaskan pengaruhnya terhadap efisiensi penggantian preventif.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas prosedur estimasi MLE mendalam; estimasi parameter dibahas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Memberikan perpustakaan distribusi operasional bagi perhitungan numerik Bab 6, 7, 9, dan 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap parameter skala $\eta$ Weibull sama dengan rata-rata $MTTF$ (padahal $R(\eta) = e^{-1} \approx 0,368$, bukan $0,5$).</p>
  </details>
  <details>
  <summary><h3>E. Koefisien Variasi dan Potensi Penghematan Preventif</h3></summary>
  <p><strong>Catatan:</strong> Menilai secara cepat seberapa besar penghematan maksimum yang dapat dicapai kebijakan preventif berdasarkan sebaran umur pakai komponen. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai secara cepat seberapa besar penghematan maksimum yang dapat dicapai kebijakan preventif berdasarkan sebaran umur pakai komponen. [S1]</p>
  <h4>Poin bahasan</h4><p>Menghubungkan koefisien variasi $CV = \sigma/\mu$ yang kecil dengan ketajaman kenaikan laju kegagalan. Membandingkan batas bawah biaya preventif ideal (penggantian deterministik $c_p/\mu$) terhadap biaya reaktif ($c_f/\mu$). Menghitung ambang rasio biaya $c_f/c_p$ minimum agar preventif mulai kompetitif.</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien variasi $CV = \sigma / MTTF$, rasio efisiensi ideal $\rho_{\text{biaya}} = c_f / c_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyaringan cepat: (1) hitung $CV$ dan rasio $c_f/c_p$; (2) jika $CV$ sangat mendekati 0 (kerusakan sangat dapat diprediksi) dan $c_f/c_p \gt 1,2$, penggantian preventif sangat menjanjikan; (3) jika $CV \ge 1$, verifikasi apakah laju kegagalan benar-benar meningkat sebelum menerapkan preventif.</p>
  <h4>Contoh &amp; latihan</h4><p>Komponen dengan umur rata-rata $\mu=1.000$ jam dan $\sigma=50$ jam ($CV=0,05$) memungkinkan penggantian preventif di sekitar $T=850$ jam sehingga hampir seluruh kegagalan mendadak terhindari. Sebaliknya, pada $CV=1$ (eksponensial), potensi penghematan nol. Latihan: bandingkan dua mesin dengan $MTTF$ sama tetapi $CV_A=0,1$ dan $CV_B=0,6$.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai penyaringan awal sebelum menyelesaikan optimasi integral penuh di Bab 6.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantarkan konsep siklus regeneratif di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menilai kelayakan program preventif hanya dari besarnya $c_f/c_p$ tanpa memeriksa apakah sebaran umur pakai cukup sempit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Teorema Pembaruan dan Proses Pembaruan Berimbalan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghadirkan alat probabilitas terpenting dalam teori penggantian stokastik: proses pembaruan, fungsi pembaruan $M(t)$, dan Teorema Pembaruan Berimbalan (Renewal-Reward Theorem) yang menjadi fondasi rumus biaya jangka panjang Bab 6 hingga Bab 10.</p>
  <details>
  <summary><h3>A. Definisi Proses Pembaruan dan Jumlah Kegagalan $N(t)$</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan rangkaian penggantian berulang identik sebagai proses pembaruan dengan waktu antar-kedatangan independen dan berdistribusi identik (i.i.d.). [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan rangkaian penggantian berulang identik sebagai proses pembaruan dengan waktu antar-kedatangan independen dan berdistribusi identik (i.i.d.). [S2]</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan waktu antar-pembaruan $X_1, X_2, \dots$, waktu kejadian $S_n = \sum_{i=1}^n X_i$, dan pencacah $N(t) = \sup\{n : S_n \le t\}$. Menjelaskan kondisi as-good-as-new setiap kali unit diganti baru. Memperlihatkan hubungan $P(N(t) \ge n) = P(S_n \le t) = F^{(n)}(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi konvolusi ke-$n$ $F^{(n)}(t)$, jumlah penggantian dalam $(0,t]$ adalah $N(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah formulasi: (1) pastikan setiap penggantian memulihkan kondisi komponen seperti baru; (2) periksa independensi antar-siklus; (3) nyatakan $N(t)$ dan tentukan $F(t)$ satu siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lampu memiliki distribusi umur $X_i$. Jika lampu yang putus langsung diganti lampu baru identik dengan waktu ganti dapat diabaikan, jumlah lampu yang terpakai selama $t$ jam adalah $N(t)$. Untuk eksponensial($\lambda$), $N(t)$ menjadi proses Poisson($\lambda t$). Latihan: hitung $P(N(t) = 0)$ dan $P(N(t) = 1)$ untuk distribusi Gamma(2, $\lambda$).</p>
  <h4>Batas Cakupan</h4><p>Waktu perbaikan dianggap nol atau dimasukkan ke dalam panjang siklus $X_i$; antrean perbaikan multi-mesin dengan teknisi terbatas tidak dibahas di sini.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari distribusi satu komponen Bab 4 menuju analisis multi-siklus Bab 5B-5E.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan proses pembaruan biasa tetap berlaku untuk perbaikan parsial (minimal repair) yang tidak mengembalikan unit ke kondisi baru.</p>
  </details>
  <details>
  <summary><h3>B. Fungsi Pembaruan $M(t)$ dan Persamaan Pembaruan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung harapan jumlah kegagalan dan penggantian $M(t) = E[N(t)]$ melalui deret konvolusi maupun persamaan integral pembaruan. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung harapan jumlah kegagalan dan penggantian $M(t) = E[N(t)]$ melalui deret konvolusi maupun persamaan integral pembaruan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Membuktikan $M(t) = \sum_{n=1}^\infty F^{(n)}(t)$. Menurunkan persamaan pembaruan $M(t) = F(t) + \int_0^t M(t-x)\,dF(x)$ melalui pengkondisian pada kegagalan pertama $X_1$. Mengenalkan pendekatan transformasi Laplace dan diskretisasi numerik untuk menghitung $M(t)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pembaruan $M(t) = E[N(t)]$, transformasi Laplace $\tilde{M}(s) = \frac{\tilde{f}(s)}{1 - \tilde{f}(s)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma aproksimasi numerik diskret (step $\Delta t$): (1) diskretisasi $p_k = F(k\Delta t) - F((k-1)\Delta t)$; (2) inisialisasi $M_0 = 0$; (3) hitung rekursif $M_n = F(n\Delta t) + \sum_{k=1}^n M_{n-k} p_k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk proses Poisson dengan laju $\lambda$, $M(t) = \lambda t$. Untuk Erlang(2, $\lambda$), $\tilde{f}(s) = (\lambda/(s+\lambda))^2$, sehingga $\tilde{M}(s) = \frac{\lambda^2}{s(s+2\lambda)}$ dan inversinya $M(t) = \frac{\lambda t}{2} - \frac{1}{4} + \frac{1}{4}e^{-2\lambda t}$. Latihan: hitung $M(2)$ secara eksak dan bandingkan dengan aproksimasi asimtotik $t/\mu$.</p>
  <h4>Batas Cakupan</h4><p>Metode numerik disajikan pada tingkat implementasi tabel; teori inversi Laplace kompleks penuh berada di cabang Analisis.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung sebagai penilai jumlah kegagalan diharapkan dalam periode blok $T$ pada Kebijakan Penggantian Blok (Bab 7).</p>
  <h4>Kesalahan umum</h4><p>Mengganti $M(T)$ secara sembarangan dengan $T/\mu$ pada periode pendek $T \lt \mu$ ketika efek transien awal masih sangat kuat.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Pembaruan Elementer dan Aproksimasi Jangka Panjang</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Teorema Pembaruan Elementer $\lim_{t\to\infty} M(t)/t = 1/\mu$ serta aproksimasi orde kedua yang memuat variansi umur pakai. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Teorema Pembaruan Elementer $\lim_{t\to\infty} M(t)/t = 1/\mu$ serta aproksimasi orde kedua yang memuat variansi umur pakai. [S2]</p>
  <h4>Poin bahasan</h4><p>Menyatakan batas asimtotik $M(t)/t \to 1/\mu$ saat $t \to \infty$. Menampilkan ekspansi asimtotik $M(t) \approx \frac{t}{\mu} + \frac{\sigma^2 - \mu^2}{2\mu^2}$ untuk distribusi non-lattice. Mengevaluasi kapan selisih antara $M(t)$ eksak dan $t/\mu$ signifikan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata siklus $\mu = E[X]$, variansi $\sigma^2 = \text{Var}(X)$, koreksi transien $\frac{\sigma^2 - \mu^2}{2\mu^2} = \frac{CV^2 - 1}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung $\mu$ dan $\sigma^2$; (2) evaluasi $\frac{t}{\mu} + \frac{CV^2-1}{2}$; (3) bandingkan apakah suku koreksi negatif ($CV \lt 1$, komponen aus teratur) atau positif ($CV \gt 1$, kegagalan bayi tinggi).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Erlang(2, $\lambda=1$), $\mu=2$, $\sigma^2=2$, $CV^2=0,5$, sehingga koreksi asimtotik adalah $(0,5-1)/2 = -0,25$; tepat cocok dengan suku konstan $-1/4$ pada solusi eksak Subbab 5B! Latihan: hitung koreksi asimtotik untuk Weibull $\beta=3$ dan $\eta=1.000$ jam.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi orde kedua hanya valid untuk $t$ cukup besar dan distribusi non-kisi (non-lattice).</p>
  <h4>Keterkaitan</h4><p>Mendukung perbandingan kebijakan blok vs. usia pada Bab 7 dan taksiran kebutuhan suku cadang penggantian kelompok di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa tanda $(CV^2 - 1)/2$ negatif untuk komponen IFR yang teratur sehingga nilai $M(T)$ selalu lebih rendah daripada $T/\mu$ untuk $T$ besar.</p>
  </details>
  <details>
  <summary><h3>D. Teorema Pembaruan Berimbalan (Renewal-Reward Theorem)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dan menerapkan rumus rasio biaya rata-rata jangka panjang per satuan waktu sebagai rasio harapan biaya satu siklus terhadap harapan panjang siklus. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan dan menerapkan rumus rasio biaya rata-rata jangka panjang per satuan waktu sebagai rasio harapan biaya satu siklus terhadap harapan panjang siklus. [S2]</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan pasangan i.i.d. $(X_n, R_n)$ dengan $X_n$ durasi siklus dan $R_n$ biaya/imbalan selama siklus ke-$n$. Menyatakan hasil limit hampir pasti dan harapan: $\lim_{t\to\infty} \frac{C(t)}{t} = \frac{E[R_1]}{E[X_1]}$. Memverifikasi syarat keterhinggaan $E[|R_1|] \lt \infty$ dan $0 \lt E[X_1] \lt \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya kumulatif $C(t)$, biaya satu siklus $R_1$, durasi satu siklus $X_1$, tingkat biaya jangka panjang $g = E[R_1]/E[X_1]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penerapan pada setiap kebijakan penggantian: (1) identifikasi titik regenerasi ketika mesin kembali seperti baru; (2) hitung $E[R_1]$ untuk satu siklus antar-regenerasi; (3) hitung $E[X_1]$; (4) bagi $E[R_1]/E[X_1]$ dan optimalkan parameter keputusan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit diganti bila rusak ($c_f=10$ juta) atau mencapai usia $T$ ($c_p=3$ juta). Satu siklus regenerasi berakhir di $\min(X,T)$. Maka $E[R_1] = c_f F(T) + c_p R(T)$ dan $E[X_1] = \int_0^T R(t)\,dt$. Rasio keduanya langsung menghasilkan rumus biaya penggantian usia Bab 6. Latihan: tuliskan $E[R_1]$ dan $E[X_1]$ untuk sistem dengan masa garansi penuh selama $w$ jam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kriteria biaya rata-rata jangka panjang tanpa diskonto; perluasan berdiskonto memakai transformasi Laplace.</p>
  <h4>Keterkaitan</h4><p>Merupakan mesin utama pembuktian rumus biaya di Bab 6, Bab 7, Bab 8, dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata dari rasio $E[R_1 / X_1]$ alih-alih rasio dari rata-rata $E[R_1] / E[X_1]$ yang secara umum memberikan angka berbeda akibat ketaksamaan Jensen.</p>
  </details>
  <details>
  <summary><h3>E. Paradoks Inspeksi dan Distribusi Umur Sisa Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena paradoks inspeksi ketika sebuah aset yang sedang beroperasi diamati pada waktu acak $t$ besar dan tampak lebih awet dibanding umur rata-rata populasinya. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fenomena paradoks inspeksi ketika sebuah aset yang sedang beroperasi diamati pada waktu acak $t$ besar dan tampak lebih awet dibanding umur rata-rata populasinya. [S2]</p>
  <h4>Poin bahasan</h4><p>Menurunkan densitas umur pakai siklus yang sedang diamati pada $t$ besar: $f_{\text{insp}}(x) = x f(x)/\mu$. Menghitung harapan umur total siklus teramati $E[X_{\text{insp}}] = \mu + \sigma^2/\mu$. Menjelaskan implikasinya pada survei lapangan dan penjadwalan inspeksi mendadak.</p>
  <h4>Definisi &amp; notasi</h4><p>Umur berlebih (excess/forward recurrence time) $Y(t) = S_{N(t)+1} - t$, distribusi limit $P(Y(\infty) \le y) = \frac{1}{\mu} \int_0^y R(u)\,du$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis bias: (1) bandingkan rata-rata sampel inspeksi dengan $MTTF$ sebenarnya; (2) periksa koreksi $E[X_{\text{insp}}]/\mu = 1 + CV^2$; (3) hindari menyimpulkan kinerja mesin lebih bagus hanya dari observasi komponen aktif.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk komponen dengan $\mu = 1.000$ jam dan $CV = 1$ (eksponensial), rata-rata panjang siklus yang sedang aktif saat inspeksi mendadak adalah $1.000(1+1) = 2.000$ jam, dua kali lipat dari $MTTF$ sebenarnya! Latihan: hitung rata-rata umur sisa $E[Y(\infty)] = \frac{\mu^2 + \sigma^2}{2\mu}$ untuk umur pakai seragam $U(0, 10)$.</p>
  <h4>Batas Cakupan</h4><p>Membahas fenomena sampling bias dari proses pembaruan; pengujian keandalan tersensor dibahas di Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan memberikan kewaspadaan metodologis saat menaksir parameter dari data lapangan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata usia dari komponen yang masih bekerja saat audit tanpa memperhitungkan bias seleksi siklus panjang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Kebijakan Penggantian Berdasar Usia (Age Replacement)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji secara tuntas kebijakan penggantian preventif berdasar usia $T$: unit diganti pada usia $T$ bila belum rusak dengan biaya $c_p$, atau segera saat rusak pada usia $X \lt T$ dengan biaya $c_f \gt c_p$.</p>
  <details>
  <summary><h3>A. Formulasi Fungsi Biaya Jangka Panjang $C_{\text{usia}}(T)$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi tujuan biaya per satuan waktu untuk kebijakan penggantian usia menggunakan Teorema Pembaruan Berimbalan. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi tujuan biaya per satuan waktu untuk kebijakan penggantian usia menggunakan Teorema Pembaruan Berimbalan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Menghitung biaya diharapkan per siklus $E[R_1] = c_f F(T) + c_p R(T) = c_p + (c_f - c_p) F(T)$. Menghitung panjang siklus diharapkan $E[X_1] = \int_0^T R(t)\,dt$. Memeriksa perilaku batas saat $T \to 0^+$ dan $T \to \infty$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi biaya jangka panjang: $C(T) = \frac{c_f F(T) + c_p R(T)}{\int_0^T R(t)\,dt}$, dengan $c_f \gt c_p \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) pastikan nilai $c_p$ dan $c_f$ mencakup seluruh biaya material, tenaga kerja, dan henti operasi; (2) periksa batas $C(\infty) = c_f / \mu$ (kebijakan ganti saat rusak saja); (3) evaluasi $C(T)$ pada grid $T$ untuk melihat apakah $C(T) \lt c_f/\mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah unit memiliki $c_p = 2$ juta, $c_f = 10$ juta, dan umur pakai seragam $U(0, 10)$ tahun ($\mu=5$). Kebijakan reaktif memberi $C(\infty) = 10/5 = 2,0$ juta/tahun. Pada $T=5$: $F(5)=0,5$, $E[R_1] = 2 + 8(0,5)=6$ juta, $E[X_1] = 5 - 5^2/20 = 3,75$ tahun, sehingga $C(5) = 6/3,75 = 1,60$ juta/tahun (hemat 20%!). Latihan: hitung $C(2)$ dan $C(4)$ pada data yang sama.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan waktu penggantian dapat diabaikan atau sama untuk preventif dan korektif; waktu henti berbeda dibahas di Subbab 6E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung Teorema Pembaruan Berimbalan Subbab 5D dan sifat survival Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai $c_p + c_f$ saat rusak (double counting) alih-alih mendefinisikan $c_f$ sebagai total biaya penggantian darurat.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Optimal Orde Pertama dan Teorema Eksistensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan implisit bagi $T^*$ dan membuktikan kapan solusi berhingga unik terjamin ada. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan implisit bagi $T^*$ dan membuktikan kapan solusi berhingga unik terjamin ada. [S1]</p>
  <h4>Poin bahasan</h4><p>Mendiferensialkan $C(T)$ terhadap $T$ untuk memperoleh persamaan kunci laju kegagalan $r(T)$.  Membuktikan bahwa jika $F$ berdistribusi IFR ketat dan $c_f \gt c_p$, solusi $T^*$ unik atau $T^* = \infty$. Menjelaskan makna intuitif bahwa di titik optimum, biaya marjinal risiko gagal sesaat $(c_f-c_p)r(T^*)$ sama dengan rata-rata biaya $C(T^*)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat stasioner: $r(T^*) \int_0^{T^*} R(t)\,dt - F(T^*) = \frac{c_p}{c_f - c_p}$, ekuivalen dengan $(c_f - c_p) r(T^*) = C(T^*)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) turunkan $C(T)$ memakai aturan hasil bagi; (2) bagi pembilang dengan $R(T) \gt 0$; (3) selesaikan persamaan $g(T) = r(T)\int_0^T R(t)\,dt - F(T) = \frac{c_p}{c_f - c_p}$ secara analitik atau metode bagi-dua (bisection).</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan Subbab 6A ($U(0,10)$, $c_p=2$, $c_f=10$): $\frac{c_p}{c_f-c_p} = 0,25$. Untuk $T \in (0,10)$, $r(T) = \frac{1}{10-T}$, $F(T) = T/10$, $\int_0^T R(t)\,dt = T - T^2/20$. Persamaan menjadi $\frac{T - T^2/20}{10-T} - \frac{T}{10} = \frac{T^2}{20(10-T)} = 0,25$, sehingga $T^2 + 5T - 50 = 0$ dan $T^* = 5$ tahun persis! Latihan: cari $T^*$ bila $c_p=1$ dan $c_f=10$.</p>
  <h4>Batas Cakupan</h4><p>Persamaan memerlukan $r(T)$ ada dan kontinu; untuk distribusi diskret digunakan beda maju pada grid integer.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 6A dan menjadi pembanding langsung syarat optimal perbaikan minimal pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan syarat batas bahwa bila $\lim_{T\to\infty} g(T) \le \frac{c_p}{c_f-c_p}$, maka tidak ada $T^*$ berhingga dan kebijakan terbaik adalah mengganti saat rusak ($T^*=\infty$).</p>
  </details>
  <details>
  <summary><h3>C. Solusi Numerik untuk Distribusi Weibull</h3></summary>
  <p><strong>Catatan:</strong> Menyusun algoritma numerik mencari $T^*$ dan $C(T^*)$ untuk komponen industri berdistribusi Weibull($\beta, \eta$) dengan $\beta \gt 1$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun algoritma numerik mencari $T^*$ dan $C(T^*)$ untuk komponen industri berdistribusi Weibull($\beta, \eta$) dengan $\beta \gt 1$. [S1]</p>
  <h4>Poin bahasan</h4><p>Melakukan penskalaan tak berdimensi $u = T/\eta$ sehingga solusi hanya bergantung pada $\beta$ dan rasio biaya $\kappa = c_f/c_p$. Menghitung integral parsial $\int_0^u e^{-x^\beta}\,dx$ menggunakan kuadratur Simpson atau fungsi gamma tak lengkap. Mengevaluasi kurva sensitivitas $u^*(\beta, \kappa)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Variabel terstandarisasi $u = T/\eta$, rasio biaya $\kappa = c_f / c_p$, fungsi tujuan terstandar $\tilde{C}(u) = \frac{1 + (\kappa-1)(1-e^{-u^\beta})}{\int_0^u e^{-x^\beta}\,dx}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Algoritma komputasi: (1) tetapkan $\beta \gt 1$ dan $\kappa \gt 1$; (2) hitung $H(u)=\int_0^u e^{-x^\beta}\,dx$ dengan integrasi numerik; (3) selesaikan $\beta u^{\beta-1} H(u) - (1-e^{-u^\beta}) = \frac{1}{\kappa-1}$ dengan bisection; (4) kembalikan $T^* = \eta u^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\beta = 2$ (Rayleigh) dan $\kappa = 5$: $u^* \approx 0,625$ sehingga bila $\eta = 1.000$ jam, penggantian optimal dilakukan di $T^* \approx 625$ jam. Bandingkan dengan $MTTF = 886,2$ jam. Latihan: tunjukkan mengapa $u^*$ mendekati 1 saat $\beta$ semakin besar menuju deterministik.</p>
  <h4>Batas Cakupan</h4><p>Algoritma tidak mencakup estimasi $\beta,\eta$ dari data mentah (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Menerapkan syarat optimal Subbab 6B pada distribusi yang paling dominan di industri.</p>
  <h4>Kesalahan umum</h4><p>Salah memasukkan satuan $T$ dan $\eta$ secara tidak seragam (misalnya $\eta$ dalam jam sedangkan $T$ dalam bulan).</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Rasio Biaya $c_f/c_p$ dan Penghematan Relatif</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis sensitivitas $T^*$ dan persentase penghematan terhadap perubahan rasio biaya kegagalan mendadak terhadap preventif. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis sensitivitas $T^*$ dan persentase penghematan terhadap perubahan rasio biaya kegagalan mendadak terhadap preventif. [S1]</p>
  <h4>Poin bahasan</h4><p>Membuktikan secara monoton bahwa semakin besar $c_f/c_p$, semakin pendek $T^*$ yang dipilih. Menghitung persentase penghematan relatif $\Delta = \frac{C(\infty) - C(T^*)}{C(\infty)} \times 100\%$. Menentukan ambang biaya minimum ketika preventif tidak lagi sebanding dengan biaya administrasinya.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan relatif $\Delta = 1 - \frac{\mu\,C(T^*)}{c_f}$, kurva datar (flatness) di sekitar $T^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis sensitivitas: (1) variasikan $c_f/c_p \in \{2, 5, 10, 20\}$; (2) hitung ulang $T^*$ dan $\Delta$; (3) evaluasi kenaikan biaya jika $T$ digeser $\pm 15\%$ dari $T^*$ agar mudah diselaraskan dengan jadwal shift pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada distribusi $U(0,10)$ di Subbab 6B, menggeser $T^*$ dari 5 tahun menjadi 4 atau 6 tahun hanya menaikkan biaya rata-rata sedikit dibanding penghematan 20% terhadap kebijakan reaktif. Sifat datar ini sangat berguna di lapangan. Latihan: hitung $C(4)$ dan $C(6)$ untuk $c_p=2, c_f=10$ lalu hitung selisih persentasenya terhadap $C(5)=1,60$.</p>
  <h4>Batas Cakupan</h4><p>Analisis sensitivitas satu arah; ketidakpastian bersama pada $\beta$ dan $c_f$ dibahas pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Membantu praktisi menyelaraskan hasil analitik Bab 6B-6C dengan jadwal produksi nyata.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan interval penggantian kaku (misalnya 623 jam) padahal kurva biaya sangat datar sehingga pembulatan ke 600 jam nyaris tanpa penalti.</p>
  </details>
  <details>
  <summary><h3>E. Perluasan Waktu Henti Berbeda untuk Preventif vs. Korektif</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan durasi penggantian preventif $\tau_p$ dan korektif $\tau_f$ yang tidak nol ke dalam fungsi biaya maupun ketersediaan (availability) sistem. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan durasi penggantian preventif $\tau_p$ dan korektif $\tau_f$ yang tidak nol ke dalam fungsi biaya maupun ketersediaan (availability) sistem. [S1]</p>
  <h4>Poin bahasan</h4><p>Memperbarui panjang siklus diharapkan menjadi $E[X_1] = \int_0^T R(t)\,dt + \tau_p R(T) + \tau_f F(T)$. Menurunkan rumus ketersediaan stasioner $A(T) = \frac{\int_0^T R(t)\,dt}{\int_0^T R(t)\,dt + \tau_p R(T) + \tau_f F(T)}$. Membandingkan $T^*$ yang meminimalkan biaya terhadap $T_A^*$ yang memaksimalkan ketersediaan mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi preventif $\tau_p$, durasi korektif $\tau_f$ ($\tau_f \gt \tau_p$), ketersediaan jangka panjang $A(T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah optimasi ketersediaan: (1) definisikan rasio durasi $\tau_f / \tau_p$; (2) perhatikan bahwa memaksimalkan $A(T)$ secara aljabar ekuivalen dengan meminimalkan $C(T)$ memakai bobot $\tau_p$ dan $\tau_f$ menggantikan $c_p$ dan $c_f$; (3) terapkan rumus Subbab 6B.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\tau_p = 2$ jam, $\tau_f = 10$ jam (rasio 5:1) dan umur pakai $U(0, 100)$ jam, maka $T_A^* = 50$ jam dengan $A(50) = \frac{37,5}{37,5 + 2(0,5) + 10(0,5)} = \frac{37,5}{43,5} = 86,21\%$, lebih tinggi dari ketersediaan reaktif $\frac{50}{60} = 83,33\%$. Latihan: hitung ketersediaan maksimum bila $\tau_f$ ditekan menjadi 6 jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk unit tunggal; pemodelan antrean beberapa mesin rusak menunggu satu teknisi berada di cabang Antrean (Buku 29-32).</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus biaya Subbab 6A menuju optimasi ketersediaan yang dipakai kembali di Bab 10 dan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $T^*$ minimum biaya sebagai pemaksimum ketersediaan padahal rasio $c_f/c_p$ dan $\tau_f/\tau_p$ sering kali berbeda.</p>
  </details>
  <details>
  <summary><h3>F. Penggantian Usia dengan Diskonto Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kebijakan penggantian usia bila biaya masa depan didiskontokan secara kontinu pada laju $\alpha \gt 0$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kebijakan penggantian usia bila biaya masa depan didiskontokan secara kontinu pada laju $\alpha \gt 0$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Menuliskan transformasi Laplace untuk nilai kini biaya satu siklus $E[e^{-\alpha \min(X,T)} R_1]$. Menurunkan total biaya kini tak terhingga $TC_\alpha(T) = \frac{c_p e^{-\alpha T} R(T) + c_f \int_0^T e^{-\alpha t} f(t)\,dt}{1 - e^{-\alpha T} R(T) - \int_0^T e^{-\alpha t} f(t)\,dt}$. Memverifikasi batas $\lim_{\alpha \to 0^+} \alpha TC_\alpha(T) = C(T)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju diskonto kontinu $\alpha = \ln(1+i)$, fungsi biaya kini siklus tak terhingga $TC_\alpha(T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) hitung $\alpha = \ln(1+i)$; (2) integrasikan $\int_0^T e^{-\alpha t} f(t)\,dt$ secara analitik atau kuadratur; (3) evaluasi $TC_\alpha(T)$ dan cari minimumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk komponen bernilai tinggi dengan $i=10\%$ ($\alpha \approx 0,0953$/tahun) dan umur beberapa tahun, penundaan pembayaran $c_p$ atau $c_f$ ke masa depan membuat biaya kini optimal sedikit mendorong $T^*$ lebih panjang dibanding kasus tanpa diskonto. Latihan: turunkan limit $\alpha \to 0^+$ dengan aturan L'Hospital.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan perubahan biaya $c_p, c_f$ antar siklus akibat inflasi atau teknologi baru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kerangka diskonto Bab 3 dengan model stokastik usia Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\frac{E[R_1]}{E[X_1]}$ tanpa diskonto untuk kebijakan komponen mesin bernilai miliaran dengan umur pakai 5 hingga 10 tahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Kebijakan Penggantian Blok (Block Replacement)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kebijakan penggantian blok: seluruh unit yang beroperasi diganti secara serentak pada waktu kalender tetap $T, 2T, 3T, \dots$ tanpa memandang usianya, ditambah penggantian korektif setiap kali terjadi kegagalan di dalam interval.</p>
  <details>
  <summary><h3>A. Formulasi Biaya Kebijakan Penggantian Blok</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus biaya rata-rata jangka panjang $C_{\text{blok}}(T)$ yang menggunakan fungsi pembaruan $M(T)$ dari Bab 5. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus biaya rata-rata jangka panjang $C_{\text{blok}}(T)$ yang menggunakan fungsi pembaruan $M(T)$ dari Bab 5. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi satu siklus regenerasi sepanjang tepat $T$ (bukan acak). Menghitung biaya diharapkan dalam satu blok: biaya satu penggantian preventif $c_p$ ditambah rata-rata $M(T)$ penggantian gagal berbiaya $c_f$. Membandingkan struktur matematis $C_{\text{blok}}(T)$ terhadap $C_{\text{usia}}(T)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi biaya jangka panjang blok: $C_{\text{blok}}(T) = \frac{c_p + c_f M(T)}{T}$, dengan $M(T) = E[N(T)]$ fungsi pembaruan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung atau aproksimasi $M(T)$ pada grid nilai $T$; (2) evaluasi $C_{\text{blok}}(T) = (c_p + c_f M(T))/T$; (3) bandingkan nilai minimumnya terhadap biaya reaktif $c_f / \mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada distribusi eksponensial $M(T) = \lambda T$, sehingga $C_{\text{blok}}(T) = c_p/T + c_f \lambda$, yang selalu lebih mahal daripada $c_f\lambda$ untuk setiap $T$ berhingga. Artinya $T^* = \infty$ (jangan lakukan penggantian blok). Latihan: tuliskan ekspresi $C_{\text{blok}}(T)$ untuk Erlang(2, $\lambda=1$) menggunakan hasil $M(T)$ dari Bab 5B.</p>
  <h4>Batas Cakupan</h4><p>Asumsi penggantian korektif memakai unit baru identik (as-good-as-new); kasus perbaikan minimal dibahas terpisah di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Menggunakan fungsi pembaruan $M(T)$ yang telah diturunkan di Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $F(T)$ menggantikan $M(T)$ pada rumus blok sehingga mengabaikan kemungkinan terjadinya lebih dari satu kegagalan dalam satu selang blok.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Optimal Orde Pertama dan Perilaku Fungsi Pembaruan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat stasioner bagi selang blok optimal $T^*$ dalam kaitannya dengan kerapatan pembaruan $m(T) = M'(T)$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan syarat stasioner bagi selang blok optimal $T^*$ dalam kaitannya dengan kerapatan pembaruan $m(T) = M'(T)$. [S1]</p>
  <h4>Poin bahasan</h4><p>Mendiferensialkan $C_{\text{blok}}(T)$ untuk memperoleh $T m(T) - M(T) = c_p / c_f$. Menjelaskan osilasi alami $m(T)$ pada distribusi dengan variansi sangat kecil dan kemungkinan munculnya banyak minimum lokal. Membandingkan kemudahan administrasi penggantian blok dengan pencatatan usia individual.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan pembaruan $m(T) = \frac{dM(T)}{dT}$, syarat stasioner $T m(T) - M(T) = \frac{c_p}{c_f}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencarian optimum: (1) hitung $M(T)$ dan turunan numeriknya $m(T)$ pada grid halus; (2) periksa seluruh titik ketika $C_{\text{blok}}(T)$ mencapai minimum lokal (terutama di sekitar $0,5\mu$ sampai $\mu$); (3) pilih minimum global.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila umur pakai sangat seragam di sekitar 100 jam ($\sigma=5$ jam), $m(T)$ memuncak tajam di kelipatan 100 jam ($100, 200, 300, \dots$) dan hampir nol di antaranya, sehingga $T^*$ optimal berada tepat sedikit sebelum 100 jam (misalnya $T^* \approx 88$ jam). Latihan: jelaskan mengapa persamaan $T m(T)-M(T)=c_p/c_f$ dapat memiliki lebih dari satu akar.</p>
  <h4>Batas Cakupan</h4><p>Penyelesaian eksak $m(T)$ umumnya memerlukan metode numerik kecuali untuk kasus Erlang sederhana.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7A dan menjadi alat pemilihan $T^*$ pada latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan metode Newton tunggal dari tebakan awal acak sehingga terjebak di minimum lokal pertama dan melewatkan minimum global.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Teoritis Penggantian Blok vs. Usia</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan ketaksamaan biaya antara kebijakan blok optimal dan kebijakan usia optimal serta mengidentifikasi situasi kapan blok tetap dipilih di lapangan. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan ketaksamaan biaya antara kebijakan blok optimal dan kebijakan usia optimal serta mengidentifikasi situasi kapan blok tetap dipilih di lapangan. [S1]</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa dengan biaya satuan $c_p, c_f$ yang sama, $C_{\text{usia}}(T^*_{\text{usia}}) \le C_{\text{blok}}(T^*_{\text{blok}})$. Menjelaskan mengapa pemborosan umur pakai komponen yang baru saja diganti akibat rusak menjadi sumber biaya lebih tinggi pada kebijakan blok. Mengidentifikasi keunggulan operasional blok: biaya setup bersama lebih murah, tidak perlu melacak usia tiap unit, cocok untuk jadwal tutup pabrik (shutdown).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya blok $c_{p,\text{blok}}$ (bisa lebih kecil dari $c_{p,\text{usia}}$ karena skala ekonomi), efisiensi relatif $\frac{C_{\text{blok}}^* - C_{\text{usia}}^*}{C_{\text{usia}}^*}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan pemilihan: (1) hitung $C_{\text{usia}}^*$ dengan biaya satuan individual; (2) hitung $C_{\text{blok}}^*$ dengan diskon biaya preventif massal bila ada; (3) pilih blok jika total biaya administratif dan preventifnya lebih rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lini pengemasan memiliki 120 lampu dan sensor. Melacak jam jalan tiap unit berbiaya tinggi, sehingga meskipun kebijakan blok membuang sisa umur sensor yang baru diganti kemarin, biaya tenaga kerja serentak saat libur pabrik membuat $C_{\text{blok}}$ jauh lebih murah secara riil. Latihan: berikan dua contoh peralatan di pabrik makanan yang lebih cocok memakai blok dan dua yang cocok memakai usia.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kebijakan blok modifikasi penuh dengan penundaan komponen baru secara matematis dalam (diperkenalkan ringkas di Subbab 7D).</p>
  <h4>Keterkaitan</h4><p>Membandingkan langsung hasil Bab 6 dan Bab 7 dalam satu kerangka keputusan praktis.</p>
  <h4>Kesalahan umum</h4><p>Menolak kebijakan blok semata-mata karena lebih boros di rumus teoritis dengan $c_p$ sama, tanpa memperhitungkan penghematan biaya setup dan pencatatan usia.</p>
  </details>
  <details>
  <summary><h3>D. Modifikasi Penggantian Blok dengan Ambang Usia Muda</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kebijakan blok termodifikasi (modified block replacement) untuk mengurangi pemborosan ketika komponen baru saja diganti tepat sebelum jadwal blok $T$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan kebijakan blok termodifikasi (modified block replacement) untuk mengurangi pemborosan ketika komponen baru saja diganti tepat sebelum jadwal blok $T$. [S1]</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan jendela pengecualian $(T - \delta, T]$: unit yang baru diganti pada selang ini tidak ikut diganti di $T$. Menjelaskan kompromi antara sedikit kenaikan kompleksitas pencatatan terhadap penghematan pembelian unit baru. Menentukan secara intuitif pilihan $\delta$ relatif terhadap $T$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selang blok $T$, ambang pengecualian usia muda $\delta \in (0, T)$, umur unit saat jadwal blok $a(T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan operasional: (1) catat hanya apakah unit diganti dalam $\delta$ hari terakhir sebelum $T$; (2) jika ya, lewati pada jadwal blok $T$; (3) jika tidak, ganti sesuai jadwal blok.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jadwal blok penggantian lampu gudang adalah setiap 12 bulan dengan $\delta = 2$ bulan, lampu yang baru saja putus dan diganti pada bulan ke-11 tidak perlu dibuang pada bulan ke-12. Latihan: jelaskan kasus batas ketika $\delta = 0$ dan ketika $\delta \to T$.</p>
  <h4>Batas Cakupan</h4><p>Hanya dibahas pada tingkat konsep kebijakan dan aturan praktis tanpa derivasi semi-Markov lanjut.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan penghematan antara kebijakan blok murni (Bab 7A) dan kebijakan usia penuh (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $\delta$ terlalu besar sehingga jadwal blok kehilangan kesederhanaannya dan menumpuk populasi unit tua yang memicu gangguan.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan Aproksimasi Asimtotik vs. Evaluasi Eksak $M(T)$</h3></summary>
  <p><strong>Catatan:</strong> Menilai tingkat galat bila praktisi mengganti $M(T)$ dengan $T/\mu + (CV^2-1)/2$ dalam rumus biaya blok. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai tingkat galat bila praktisi mengganti $M(T)$ dengan $T/\mu + (CV^2-1)/2$ dalam rumus biaya blok. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Menghitung besar galat relatif $M(T)$ terhadap aproksimasi asimtotik untuk Weibull $\beta=2$ dan $\beta=3$. Menunjukkan bahaya substitusi langsung $M(T) \approx T/\mu$ yang menyembunyikan sifat IFR. Menetapkan aturan verifikasi numerik sebelum mengunci interval $T^*$.</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif $\varepsilon(T) = \frac{|M_{\text{eksak}}(T) - M_{\text{aprox}}(T)|}{M_{\text{eksak}}(T)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) uji apakah $T \ge \mu$; (2) jika $T \lt \mu$ (kasus yang paling sering terjadi untuk $T^*$ optimal), wajib pakai deret konvolusi atau rekursi numerik $M(T)$, bukan aproksimasi linier $T/\mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus optimal penggantian blok, $T^*$ lazimnya lebih kecil dari $MTTF$ ($\mu$). Jika praktisi memakai $M(T) = T/\mu$, rumus $C_{\text{blok}}(T) = c_p/T + c_f/\mu$ langsung menyarankan $T^* = \infty$ dan gagal total menemukan penghematan preventif! Latihan: buktikan pernyataan tersebut secara aljabar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan kesalahan aproksimasi dalam perhitungan kebijakan blok.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori pembaruan Bab 5C dengan verifikasi algoritma Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Menyederhanakan $M(T) = T/\mu$ di dalam rumus biaya blok yang otomatis menghilangkan seluruh insentif penggantian preventif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Penggantian karena Kerusakan Mendadak dan Perbandingan Reaktif vs. Terjadwal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji secara khusus karakteristik biaya dan risiko penggantian reaktif (run-to-failure), kondisi kapan run-to-failure justru optimal, serta analisis batas keputusan terhadap strategi terjadwal.</p>
  <details>
  <summary><h3>A. Model Biaya Murni Run-to-Failure</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan biaya rata-rata jangka panjang, variansi biaya tahunan, dan frekuensi gangguan dari kebijakan penggantian hanya saat rusak. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan biaya rata-rata jangka panjang, variansi biaya tahunan, dan frekuensi gangguan dari kebijakan penggantian hanya saat rusak. [S2]</p>
  <h4>Poin bahasan</h4><p>Menghitung laju penggantian rata-rata $\lambda_{\text{eff}} = 1/\mu$ dan biaya rata-rata $C_{\text{RTF}} = c_f / \mu$. Menurunkan variansi asimtotik jumlah kegagalan dalam horizon $t$: $\text{Var}(N(t)) \approx \sigma^2 t / \mu^3$. Mengukur risiko anggaran tahunan menggunakan selang kepercayaan biaya gagal.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata biaya tahunan $C_{\text{RTF}} = c_f / \mu$, variansi biaya periode $t$: $\text{Var}(C_{\text{RTF}}(t)) \approx c_f^2 \frac{\sigma^2 t}{\mu^3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi risiko: (1) hitung $E[N(t)] \approx t/\mu$; (2) hitung $\sigma_{N(t)} \approx \sqrt{\sigma^2 t / \mu^3}$; (3) susun estimasi anggaran terburuk $c_f (E[N(t)] + 1,645\,\sigma_{N(t)})$ untuk persentil ke-95.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa dengan $\mu = 2$ tahun, $\sigma = 0,5$ tahun, dan $c_f = 15$ juta memiliki biaya rata-rata $7,5$ juta/tahun. Dalam 10 tahun, $E[N(10)]=5$ kegagalan dan $\text{Var}(N(10)) \approx (0,25)(10)/8 = 0,3125$ ($\sigma_N \approx 0,56$). Anggaran persentil ke-95 untuk 10 tahun sekitar $15(5 + 1,645 \cdot 0,56) \approx 88,8$ juta rupiah. Latihan: hitung selang 95% bila $\sigma = 2$ tahun.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan biaya $c_f$ konstan tanpa lonjakan harga suku cadang darurat.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur dasar (baseline) bagi seluruh perhitungan penghematan Bab 6, 7, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggarkan biaya pemeliharaan korektif hanya sebesar nilai rata-rata tanpa menyiapkan cadangan variansi kegagalan.</p>
  </details>
  <details>
  <summary><h3>B. Kondisi Optimal Run-to-Failure pada Aset Non-Kritis</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kriteria matematis dan operasional ketika kebijakan menunggu rusak secara obyektif mengungguli penggantian terjadwal. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kriteria matematis dan operasional ketika kebijakan menunggu rusak secara obyektif mengungguli penggantian terjadwal. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Menunjukkan tiga syarat: laju kegagalan konstan/menurun (CFR/DFR), rasio $c_f/c_p \approx 1$, atau konsekuensi henti operasi nol. Mengenalkan analisis kekritisan aset (dampak keselamatan, lingkungan, produksi, biaya). Menghitung ambang rasio biaya maksimum $\kappa_{\min}$ di mana preventif baru mulai menguntungkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio biaya $\kappa = c_f / c_p$, selisih biaya minimum $\Delta_{\min} = C_{\text{RTF}} - C_{\text{prev}}^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon keputusan cepat: (1) apakah kegagalan membahayakan keselamatan/lingkungan? Jika ya, hindari RTF; (2) apakah komponen bersifat IFR? Jika tidak, pilih RTF; (3) apakah $c_f \gt c_p$ cukup besar melampaui biaya administrasi preventif? Jika tidak, pilih RTF.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola lampu ruang arsip cadangan memiliki $c_f \approx c_p$ dan tidak mengganggu produksi saat padam. Menggantinya secara preventif setiap 6 bulan justru membuang umur pakai. Latihan: evaluasi tiga komponen kantor/pabrik memakai pohon keputusan di atas.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen non-keselamatan; aturan keselamatan kerja dan regulasi industri berada di standar rekayasa terkait.</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan perspektif Bab 6 dan Bab 7 agar tidak memaksakan preventif pada seluruh aset secara membabi buta.</p>
  <h4>Kesalahan umum</h4><p>Membuat jadwal preventif seragam untuk ratusan komponen murahan non-kritis yang justru menyedot waktu teknisi dari mesin utama.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Biaya Henti Operasi Tak Terjadwal (Downtime)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan bagaimana lonjakan penalti produksi hilang saat gangguan mendadak membalikkan keputusan dari RTF ke terjadwal. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan bagaimana lonjakan penalti produksi hilang saat gangguan mendadak membalikkan keputusan dari RTF ke terjadwal. [S3]</p>
  <h4>Poin bahasan</h4><p>Memecah $c_f = c_{\text{ganti}} + d \cdot \tau_f$ dan $c_p = c_{\text{ganti}} + d \cdot \tau_p$ (dengan $\tau_p$ bisa nol bila dilakukan saat libur produksi). Menghitung titik impas tarif penalti henti $d^*$ tempat preventif mulai lebih murah dari RTF. Membandingkan pabrik operasi 24/7 terhadap operasi satu shift.</p>
  <h4>Definisi &amp; notasi</h4><p>Tarif kehilangan kontribusi produksi $d$ (rupiah/jam), biaya ganti langsung $c_{\text{ganti}}$, durasi perbaikan darurat $\tau_f$, durasi preventif saat jam produksi $\tau_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan titik impas: (1) nyatakan $c_f - c_p = d(\tau_f - \tau_p)$; (2) substitusi ke model Bab 6; (3) cari nilai $d$ terkecil yang menghasilkan penghematan positif setelah memperhitungkan biaya inspeksi/administrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya material bantalan hanya $1$ juta rupiah ($c_{\text{ganti}}$). Jika diganti saat libur ($\tau_p=0$), $c_p = 1$ juta. Jika rusak saat jam kerja dan menghentikan lini selama 4 jam dengan $d = 5$ juta/jam, maka $c_f = 1 + 20 = 21$ juta ($c_f/c_p = 21$!). Latihan: hitung ulang rasio $c_f/c_p$ jika operasi berjalan satu shift sehingga setengah gangguan terjadi tanpa henti produksi.</p>
  <h4>Batas Cakupan</h4><p>Menganggap tarif penalti $d$ konstan terhadap durasi; penalti bertahap karena keterlambatan pengiriman dibahas pada kajian kasus.</p>
  <h4>Keterkaitan</h4><p>Memperkaya parameter biaya $c_f, c_p$ yang dipakai di Bab 6, 7, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasukkan harga beli suku cadang sebagai $c_f$ sehingga menganggap $c_f = c_p$ dan salah memilih run-to-failure pada lini bottleneck.</p>
  </details>
  <details>
  <summary><h3>D. Cadangan (Standby Redundancy) sebagai Alternatif Penggantian</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penjadwalan preventif ketat terhadap strategi menyediakan satu unit cadangan dingin (cold standby) untuk meredam biaya henti. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan penjadwalan preventif ketat terhadap strategi menyediakan satu unit cadangan dingin (cold standby) untuk meredam biaya henti. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Menghitung penghematan biaya $d \cdot \tau_f$ ketika unit cadangan langsung menggantikan unit rusak. Membandingkan biaya modal kepemilikan unit cadangan terhadap penghematan penurunan $c_f$. Mengidentifikasi kombinasi optimal antara unit cadangan dan penggantian preventif.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya modal tahunan unit cadangan $K_{\text{sb}}$, penurunan durasi henti $\Delta \tau$, penghematan tahunan dari penurunan risiko henti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung biaya optimal tanpa cadangan $C_{\text{tanpa}}$; (2) hitung ulang $C_{\text{dengan}}$ dengan $c_f$ yang sudah turun mendekati $c_p$; (3) tambah biaya tahunan unit cadangan $K_{\text{sb}}$ lalu bandingkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pompa air pendingin kritis dengan biaya henti $20$ juta/jam, memiliki satu pompa cadangan terpasang memangkas durasi henti dari 6 jam menjadi beberapa menit saat perpindahan katup, mengubah kebutuhan penggantian dari preventif agresif menjadi lebih longgar. Latihan: hitung batas maksimum $K_{\text{sb}}$ agar pengadaan cadangan lebih murah dari jadwal preventif bulanan.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan implikasi biaya penggantian; perhitungan keandalan seri-paralel sistem $k$-out-of-$n$ berada di Buku 13-14.</p>
  <h4>Keterkaitan</h4><p>Memberikan alternatif keputusan strategis di samping optimasi interval $T^*$ semata.</p>
  <h4>Kesalahan umum</h4><p>Membeli unit cadangan mahal untuk peralatan non-kritis yang sebenarnya memiliki biaya henti rendah.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Komparatif Empat Strategi Utama</h3></summary>
  <p><strong>Catatan:</strong> Merangkum perbandingan kuantitatif dan manajerial antara Run-to-Failure, Age Replacement, Block Replacement, dan Condition-Based (pengantar). [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum perbandingan kuantitatif dan manajerial antara Run-to-Failure, Age Replacement, Block Replacement, dan Condition-Based (pengantar). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel perbandingan empat strategi menurut profil laju kegagalan, kebutuhan data, biaya setup, dan risiko gangguan. Menetapkan aturan pemetaan praktis dari jenis aset ke strategi utama. Mengidentifikasi potensi kesalahan implementasi organisasi untuk masing-masing strategi.</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik pembanding: biaya rata-rata/tahun, ketersediaan, variansi anggaran, kebutuhan pencatatan usia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit strategi: (1) kelompokkan aset dalam 3 tier kekritisan; (2) periksa kesesuaian strategi eksisting dengan sifat IFR dan $c_f/c_p$; (3) tandai kandidat migrasi dari RTF ke terjadwal atau sebaliknya.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam audit pabrik minuman, lini pengisian berisiko tinggi pindah ke preventif usia/kondisi, lampu ruang gudang pindah ke blok tahunan, dan kipas angin kantor dibiarkan RTF. Latihan: petakan lima jenis mesin di bengkel manufaktur ke strategi yang paling sesuai beserta alasan kuantitatifnya.</p>
  <h4>Batas Cakupan</h4><p>Pengantar pemeliharaan berbasis kondisi dibatasi sebagai perbandingan konsep; model ambang inspeksi dirinci di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyintesis hasil Bab 6, 7, dan 8 sebelum melangkah ke perbaikan minimal pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan satu kebijakan pemeliharaan tunggal di seluruh pabrik demi kemudahan dokumen SOP.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Perbaikan Minimal dan Kebijakan Penggantian Periodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model perbaikan minimal (as-bad-as-old) yang jauh lebih realistis untuk mesin kompleks: setiap kerusakan di antara jadwal penggantian besar diperbaiki sekadar memulihkan fungsi tanpa mereset usia efektif mesin.</p>
  <details>
  <summary><h3>A. Konsep As-Bad-As-Old dan Proses Poisson Non-Homogen (NHPP)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan rangkaian kerusakan dengan perbaikan minimal menggunakan Proses Poisson Non-Homogen berintensitas $r(t)$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan rangkaian kerusakan dengan perbaikan minimal menggunakan Proses Poisson Non-Homogen berintensitas $r(t)$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Membedakan pemulihan as-good-as-new (pembaruan) dari as-bad-as-old (perbaikan minimal). Menunjukkan bahwa jumlah kerusakan dalam $(0,T]$ mengikuti distribusi Poisson dengan rata-rata $H(T) = \int_0^T r(t)\,dt$. Membandingkan $H(T)$ terhadap fungsi pembaruan $M(T)$ dari Bab 5.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi intensitas $r(t)$ (sama dengan laju kegagalan awal), laju kegagalan kumulatif $H(T) = \int_0^T r(t)\,dt = -\ln R(T)$, jumlah perbaikan minimal $N(T) \sim \text{Poisson}(H(T))$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) pastikan sistem terdiri atas banyak komponen dan kegagalan satu bagian hanya diganti bagian tersebut; (2) nyatakan $E[N(T)] = H(T)$; (3) hitung peluang $k$ kali perbaikan minimal dalam satu siklus melalui $P(N(T)=k) = e^{-H(T)} H(T)^k / k!$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk komponen Weibull($\beta=2, \eta=1.000$ jam), dalam siklus $T=1.000$ jam diperoleh $H(1.000) = (1.000/1.000)^2 = 1$ perbaikan minimal rata-rata. Jika $T=2.000$ jam, $H(2.000) = 4$ perbaikan minimal rata-rata. Latihan: hitung peluang terjadinya tepat 0 dan minimal 2 perbaikan minimal pada $T=1.500$ jam.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada asumsi perbaikan minimal instan dan tidak mengubah laju kegagalan komponen lain.</p>
  <h4>Keterkaitan</h4><p>Membedakan struktur stokastik Bab 9 dari proses pembaruan penuh Bab 5 dan Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $M(T)$ untuk sistem yang diperbaiki parsial, atau sebaliknya memakai $H(T)$ untuk lampu tunggal yang selalu diganti baru total.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Tertutup Penggantian Periodik dengan Perbaikan Minimal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi biaya jangka panjang $C_{\text{min}}(T)$ dan syarat stasioner untuk kebijakan perbaikan minimal dengan penggantian penuh setiap $T$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan fungsi biaya jangka panjang $C_{\text{min}}(T)$ dan syarat stasioner untuk kebijakan perbaikan minimal dengan penggantian penuh setiap $T$. [S1]</p>
  <h4>Poin bahasan</h4><p>Menuliskan biaya diharapkan per siklus $E[R_1] = c_p + c_m H(T)$ dengan $c_m$ biaya satu kali perbaikan minimal. Membuktikan rumus biaya rata-rata $C_{\text{min}}(T) = \frac{c_p + c_m \int_0^T r(t)\,dt}{T}$. Menurunkan syarat optimal orde pertama: $T r(T) - H(T) = c_p / c_m$.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya penggantian penuh $c_p$, biaya perbaikan minimal $c_m$, fungsi biaya $C_{\text{min}}(T) = \frac{c_p + c_m H(T)}{T}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur turunan: (1) turunkan $C_{\text{min}}(T)$ terhadap $T$: $C'_{\text{min}}(T) = \frac{c_m r(T) T - (c_p + c_m H(T))}{T^2}$; (2) atur sama dengan nol sehingga $T r(T) - H(T) = c_p / c_m$; (3) uji apakah $r(t)$ meningkat agar solusi unik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus istimewa yang sangat indah adalah Weibull $H(T) = (T/\eta)^\beta$ dengan $\beta \gt 1$: $T r(T) - H(T) = (\beta - 1)(T/\eta)^\beta = c_p/c_m$, sehingga diperoleh rumus tertutup eksak $T^* = \eta \left(\frac{c_p}{(\beta - 1)c_m}\right)^{1/\beta}$! Latihan: hitung $T^*$ untuk $\beta=2,5$, $\eta=1.000$ jam, $c_p=12$ juta, dan $c_m=3$ juta.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $c_m$ tetap selama usia $0 \le t \le T$; biaya perbaikan meningkat menurut usia dibahas di Subbab 9D.</p>
  <h4>Keterkaitan</h4><p>Memberikan pasangan analitik yang jauh lebih sederhana secara komputasi dibanding kebijakan blok Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Salah mengira $c_m$ wajib lebih besar dari $c_p$; pada model perbaikan minimal $T^*$ berhingga ada bahkan ketika $c_m \lt c_p$ selama $\beta \gt 1$!</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi Eksklusif Solusi Weibull dan Analisis Sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Mengeksplorasi rumus tertutup Weibull $T^* = \eta \left(\frac{c_p}{(\beta-1)c_m}\right)^{1/\beta}$ untuk melihat peran parameter bentuk $\beta$ dan rasio $c_p/c_m$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksplorasi rumus tertutup Weibull $T^* = \eta \left(\frac{c_p}{(\beta-1)c_m}\right)^{1/\beta}$ untuk melihat peran parameter bentuk $\beta$ dan rasio $c_p/c_m$. [S1]</p>
  <h4>Poin bahasan</h4><p>Menunjukkan bahwa saat $\beta \to 1^+$, $T^* \to \infty$ (kembali ke tidak perlu penggantian preventif). Membuktikan biaya minimum rata-rata pada $T^*$ persis sama dengan $C_{\text{min}}(T^*) = c_m r(T^*)$. Memeriksa kelipatan penghematan dibanding kebijakan tanpa penggantian.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai optimum $T^* = \eta \left(\frac{c_p}{(\beta-1)c_m}\right)^{1/\beta}$, biaya minimum $C_{\text{min}}(T^*) = \frac{\beta c_p}{(\beta-1) T^*}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan cepat: (1) substitusi $T^*$ ke dalam $C_{\text{min}}(T)$; (2) verifikasi bahwa proporsi biaya penggantian penuh dalam total biaya adalah $1 - 1/\beta$ dan proporsi biaya perbaikan minimal adalah $1/\beta$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\beta = 3$, $\eta = 1.000$ jam, $c_p = 16$ juta, $c_m = 2$ juta: $T^* = 1.000 (16/(2 \cdot 2))^{1/3} = 1.000(4)^{1/3} \approx 1.587,4$ jam. Biaya minimum $C_{\text{min}}(T^*) = \frac{3(16)}{2(1.587,4)} \approx 15.119$ rupiah/jam. Latihan: verifikasi angka tersebut dengan menghitung langsung $(c_p + c_m H(T^*))/T^*$.</p>
  <h4>Batas Cakupan</h4><p>Hanya eksak untuk fungsi intensitas hukum pangkat (Weibull NHPP).</p>
  <h4>Keterkaitan</h4><p>Memperdalam Subbab 9B dan menjadi acuan kasus praktis kompresor Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $(\beta - 1)$ pada penyebut sehingga selalu memperoleh $T^*$ terlalu kecil.</p>
  </details>
  <details>
  <summary><h3>D. Model Perbaikan Minimal dengan Biaya Bergantung Usia</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus $C_{\text{min}}(T)$ ketika biaya perbaikan minimal meningkat seiring usia mesin $c_m(t)$ atau dengan tambahan perbaikan tak sempurna. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperluas rumus $C_{\text{min}}(T)$ ketika biaya perbaikan minimal meningkat seiring usia mesin $c_m(t)$ atau dengan tambahan perbaikan tak sempurna. [S1]</p>
  <h4>Poin bahasan</h4><p>Merumuskan biaya perbaikan diharapkan $\int_0^T c_m(t) r(t)\,dt$. Menurunkan syarat optimal $T c_m(T) r(T) - \int_0^T c_m(t) r(t)\,dt = c_p$. Memperkenalkan konsep umur virtual Kijima untuk perbaikan yang sebagian meremajakan mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi biaya perbaikan bergantung usia $c_m(t)$, fungsi tujuan $C(T) = \frac{c_p + \int_0^T c_m(t) r(t)\,dt}{T}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur numerik: (1) bentuk fungsi kenaikan $c_m(t) = c_0 + c_1 t$ berdasarkan catatan bengkel; (2) hitung integral $\int_0^T c_m(t) r(t)\,dt$ secara numerik; (3) cari $T^*$ yang meminimalkan rasio biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin semakin tua memerlukan jam kerja bongkar pasang lebih lama, $c_m(t)$ naik linear terhadap $t$. Akibatnya titik $T^*$ bergeser lebih pendek dibanding model $c_m$ konstan. Latihan: selesaikan $T^*$ analitik untuk $r(t)=at$ dan $c_m(t)=c_0+c_1 t$.</p>
  <h4>Batas Cakupan</h4><p>Konsep umur virtual hanya diperkenalkan secara ringkas sebagai perluasan model.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perbaikan minimal Bab 9B dengan tren kenaikan biaya pemeliharaan deterministik Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memakai rata-rata historis $c_m$ untuk mesin berumur 10 tahun padahal biaya perbaikannya telah melonjak jauh di atas nilai rata-rata.</p>
  </details>
  <details>
  <summary><h3>E. Kombinasi Batas Jumlah Perbaikan dan Usia (Kebijakan $N, T$)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan kebijakan hibrida: mesin diganti penuh mana pun yang tercapai lebih dulu antara usia $T$ atau setelah mengalami $N$ kali perbaikan minimal. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kebijakan hibrida: mesin diganti penuh mana pun yang tercapai lebih dulu antara usia $T$ atau setelah mengalami $N$ kali perbaikan minimal. [S1]</p>
  <h4>Poin bahasan</h4><p>Menjelaskan intuisi mengapa perusahaan membatasi jumlah perbaikan darurat berulang. Merumuskan biaya dan panjang siklus berdasarkan peluang $P(N(T) \lt N)$.  Membandingkan efisiensi kebijakan $(N,T)$ terhadap kebijakan $T$ murni dan $N$ murni.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang usia $T$, ambang jumlah kerusakan $N \in \mathbb{Z}^+$, waktu kejadian kegagalan ke-$N$ ($S_N$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) tentukan aturan berhenti $\min(T, S_N)$; (2) gunakan distribusi Erlang/NHPP untuk peluang $P(S_N \le T) = P(N(T) \ge N)$; (3) evaluasi biaya per satuan waktu pada pasangan $(N,T)$ diskret.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada armada truk operasional, manajemen sering menetapkan aturan: lakukan overhaul besar saat mencapai $200.000$ km atau setelah 3 kali turun mesin darurat, mana yang lebih dulu. Latihan: identifikasi kasus khusus ketika $N \to \infty$ dan ketika $T \to \infty$.</p>
  <h4>Batas Cakupan</h4><p>Disajikan sebagai kerangka analitis terstruktur tanpa optimasi simulasi penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengaitkan konsep jumlah kegagalan ke penggantian kelompok Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $N$ terlalu kecil (misalnya $N=1$) tanpa menyadari bahwa kebijakan tersebut mereduksi model kembali menjadi penggantian usia biasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penggantian Kelompok pada Komponen Massal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi penggantian kelompok (group replacement) untuk sejumlah besar komponen identik murah (seperti lampu jalan, filter, atau segel) yang mempunyai biaya penggantian satuan jauh lebih rendah bila dikerjakan serentak.</p>
  <details>
  <summary><h3>A. Masalah Penggantian Komponen Massal dan Skala Ekonomi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan penghematan biaya setup tetap ketika ratusan komponen identik diganti sekaligus dibanding satu per satu saat rusak. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan penghematan biaya setup tetap ketika ratusan komponen identik diganti sekaligus dibanding satu per satu saat rusak. [S3]</p>
  <h4>Poin bahasan</h4><p>Memodelkan struktur biaya: $c_g$ biaya per unit saat ganti kelompok, $c_i$ biaya per unit saat ganti individual darurat ($c_i \gt c_g$). Membedakan komponen independen tanpa ketergantungan seri-paralel. Menyusun tabel distribusi umur pakai diskret $p_1, p_2, \dots, p_m$ untuk populasi $N_0$ unit.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah populasi $N_0$, peluang kegagalan tepat di akhir periode ke-$k$ ($p_k$), biaya individual $c_i$, biaya kelompok $c_g$ per unit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan data: (1) pastikan $\sum_{k=1}^m p_k = 1$; (2) hitung umur rata-rata $\mu = \sum_{k=1}^m k p_k$; (3) hitung biaya dasar kebijakan individual murni $C_{\text{ind}} = N_0 c_i / \mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gedung memiliki $N_0 = 1.000$ lampu. Ganti satu per satu saat mati memerlukan $c_i = 50.000$ rupiah/lampu (termasuk biaya mobilisasi teknisi), sedangkan ganti massal sekaligus pada akhir pekan hanya $c_g = 15.000$ rupiah/lampu. Latihan: hitung $C_{\text{ind}}$ bila umur pakai lampu 1, 2, 3, 4 bulan dengan $p = [0,1, 0,2, 0,4, 0,3]$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen identik dalam jumlah besar tanpa degradasi lingkungan berbeda antar lokasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep penggantian blok Bab 7 ke populasi diskret $N_0$ unit dengan biaya setup kolektif.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan harga beli lampu saja sebagai $c_i$ dan melupakan biaya panggil teknisi yang justru menjadi alasan utama penggantian kelompok.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma Rekursi Jumlah Kegagalan per Periode Diskret</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah penggantian darurat diharapkan $N_k$ pada setiap periode $k=1,2,\dots,T$ akibat populasi awal maupun unit pengganti baru. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah penggantian darurat diharapkan $N_k$ pada setiap periode $k=1,2,\dots,T$ akibat populasi awal maupun unit pengganti baru. [S3]</p>
  <h4>Poin bahasan</h4><p>Menurunkan persamaan rekursi pembaruan diskret $N_k = \sum_{j=1}^k N_{k-j} p_j$. Memverifikasi fenomena konvergensi $N_k \to N_0 / \mu$ untuk $k$ besar. Memakai tabel konvolusi segitiga untuk mencegah kesalahan hitung manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah unit gagal di akhir periode ke-$k$: $N_k$, populasi awal $N_0$, peluang gagal usia $j$: $p_j$ ($p_j=0$ untuk $j \gt m$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tabel: (1) $N_1 = N_0 p_1$; (2) $N_2 = N_0 p_2 + N_1 p_1$; (3) $N_3 = N_0 p_3 + N_1 p_2 + N_2 p_1$; (4) lanjutkan sampai periode $T$ yang dievaluasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $N_0 = 1.000$ dan $p = [0,1, 0,2, 0,4, 0,3]$: $N_1 = 100$, $N_2 = 200 + 100(0,1) = 210$, $N_3 = 400 + 100(0,2) + 210(0,1) = 441$, $N_4 = 300 + 100(0,4) + 210(0,2) + 441(0,1) = 426,1$. Latihan: hitung $N_5$ dan periksa arah geraknya menuju $N_0 / \mu = 1.000/2,9 \approx 344,8$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kegagalan terjadi di akhir periode diskret dan langsung diganti pada periode yang sama.</p>
  <h4>Keterkaitan</h4><p>Merupakan versi diskret dari fungsi pembaruan $M(t)$ Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan bahwa unit yang mati di periode 1 dan langsung diganti baru dapat mati kembali di periode 2 ($N_1 p_1$) dan seterusnya.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan Selang Penggantian Kelompok Optimal $T^*$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung biaya total dan biaya rata-rata per periode $TC_{\text{grup}}(T)$ untuk menentukan interval $T^*$ terbaik dan membandingkannya dengan kebijakan individual. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung biaya total dan biaya rata-rata per periode $TC_{\text{grup}}(T)$ untuk menentukan interval $T^*$ terbaik dan membandingkannya dengan kebijakan individual. [S3]</p>
  <h4>Poin bahasan</h4><p>Menuliskan $TC_{\text{grup}}(T) = \frac{N_0 c_g + c_i \sum_{k=1}^{T-1} N_k}{T}$. Menetapkan syarat marjinal: ganti kelompok pada akhir periode $T$ bila biaya penggantian gagal pada periode $T$ melebihi biaya rata-rata minimum sebelumnya. Membandingkan $TC_{\text{grup}}(T^*)$ terhadap $C_{\text{ind}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya rata-rata kelompok per periode $A_g(T) = \frac{N_0 c_g + c_i \sum_{k=1}^{T-1} N_k}{T}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) hitung $A_g(1) = N_0 c_g$ (ganti massal tiap 1 periode tanpa tunggu gagal); (2) hitung $A_g(2) = (N_0 c_g + c_i N_1)/2$; (3) lanjutkan untuk $T=3,4,\dots$; (4) pilih minimumnya dan bandingkan terhadap $C_{\text{ind}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan Subbab 10A-10B ($N_0=1.000, c_g=15$ rb, $c_i=50$ rb, $\mu=2,9$): $C_{\text{ind}} = 1.000(50)/2,9 = 17,24$ juta/bulan. Untuk kelompok: $A_g(1) = 15,00$ juta; $A_g(2) = (15+5)/2 = 10,00$ juta; $A_g(3) = (15+5+10,5)/3 = 10,17$ juta/bulan. Optimal $T^* = 2$ bulan dengan penghematan $7,24$ juta/bulan (42%)! Latihan: hitung ulang $T^*$ jika $c_g$ naik menjadi $25.000$ rupiah.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan konvensi apakah kegagalan di akhir periode ke-$T$ ikut diganti individual atau sudah tercakup dalam ganti kelompok $N_0 c_g$ (standar: tercakup).</p>
  <h4>Keterkaitan</h4><p>Menerapkan rekursi Subbab 10B untuk menemukan kebijakan paling hemat.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan biaya individual $c_i N_T$ pada akhir periode $T$ padahal seluruh $N_0$ lampu sudah termasuk dalam penggantian kelompok di waktu $T$.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Biaya Tetap Mobilisasi ($K_0$) pada Penggantian Kelompok</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan biaya mobilisasi tetap $K_0$ (misalnya sewa perancah atau penutupan jalan) yang terpisah dari harga per unit lampu. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan biaya mobilisasi tetap $K_0$ (misalnya sewa perancah atau penutupan jalan) yang terpisah dari harga per unit lampu. [S3]</p>
  <h4>Poin bahasan</h4><p>Memodifikasi biaya kelompok menjadi $K_0 + N_0 c_g$. Menjelaskan pergeseran $T^*$ menjadi lebih panjang ketika $K_0$ sangat besar. Mengevaluasi ukuran batch optimal untuk lokasi tersebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya setup tetap $K_0$, biaya marginal per unit $c_g$, fungsi tujuan $A_g(T) = \frac{K_0 + N_0 c_g + c_i \sum_{k=1}^{T-1} N_k}{T}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyesuaian: (1) pisahkan biaya tetap $K_0$ dari biaya variabel per unit; (2) bagi ulang total biaya siklus dengan $T$; (3) cari titik minimum baru dan hitung ulang penghematan terhadap $C_{\text{ind}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika ada tambahan sewa truk crane $K_0 = 5$ juta setiap kali penggantian kelompok, maka $A_g(2) = (20+5)/2 = 12,50$ juta dan $A_g(3) = (20+15,5)/3 = 11,83$ juta/bulan; interval optimal bergeser dari 2 bulan menjadi 3 bulan. Latihan: cari batas $K_0$ yang membuat kebijakan individual murni lebih murah dari kelompok.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk lokasi tunggal atau satu klaster mobilisasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 10C untuk kasus riil proyek pemeliharaan fasilitas kota dan gedung.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan biaya sewa alat sekali datang ke $c_i$ dan $c_g$ secara tidak proporsional sehingga mengganggu ukuran batch optimal.</p>
  </details>
  <details>
  <summary><h3>E. Penggantian Kelompok pada Aset dengan Variansi Rendah</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis mengapa komponen massal dengan umur sangat seragam menghasilkan penghematan jauh lebih besar dibanding komponen acak. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa komponen massal dengan umur sangat seragam menghasilkan penghematan jauh lebih besar dibanding komponen acak. [S3]</p>
  <h4>Poin bahasan</h4><p>Membandingkan profil $p_k$ tajam (misalnya $p_3=0,9$) dengan $p_k$ datar/geometrik. Menunjukkan kasus distribusi geometrik (tanpa memori diskret) di mana penggantian kelompok tidak pernah lebih murah dibanding individual kecuali ada diskon biaya setup besar. Mengukur efisiensi operasional berdasarkan ketersediaan pencahayaan/layanan minimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks keragaman $CV$, syarat biaya kelompok unggul: $A_g(T^*) \lt N_0 c_i / \mu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) periksa apakah $p_k$ membentuk puncak tajam di sekitar $\mu$; (2) jika distribusi berbentuk geometrik $p_k = p(1-p)^{k-1}$, pastikan $c_g$ jauh di bawah $c_i$ sebelum merekomendasikan kelompok.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila 90% lampu mati tepat pada bulan ke-3 ($p_3=0,9$), mengganti kelompok tepat di akhir bulan ke-2 atau awal bulan ke-3 dapat menghindari hampir seluruh panggilan darurat mahal. Latihan: hitung $A_g(1), A_g(2), A_g(3)$ untuk distribusi geometrik $p=0,3$ dan periksa kapan $A_g(T^*) \lt C_{\text{ind}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan penalti ketidaknyamanan pengguna akibat jumlah lampu padam bersamaan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantarkan konsep inspeksi serta pemeliharaan pencegahan terjadwal pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua barang dalam jumlah besar otomatis hemat bila diganti berkelompok tanpa memeriksa selisih rasio $c_i / c_g$ dan bentuk $p_k$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pemeliharaan Pencegahan, Inspeksi Berkala, dan Model Keterdeteksian</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas model inspeksi periodik dan kegagalan tersembunyi (hidden failure) pada sistem proteksi maupun mesin dengan degradasi teramati, meminimalkan total biaya inspeksi dan waktu henti tak terdeteksi.</p>
  <details>
  <summary><h3>A. Kegagalan Tersembunyi dan Biaya Waktu Deteksi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sistem yang kegagalannya baru diketahui saat dilakukan inspeksi (seperti alarm kebakaran, katup pengaman, atau genset siaga). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sistem yang kegagalannya baru diketahui saat dilakukan inspeksi (seperti alarm kebakaran, katup pengaman, atau genset siaga). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Membedakan kegagalan nyata (evident failure) dari kegagalan tersembunyi (hidden failure). Menurunkan rumus rata-rata waktu tidak aktif jika kegagalan terjadi di dalam selang inspeksi $(0, T]$ pada distribusi eksponensial. Memperkenalkan biaya inspeksi per kali $c_I$ dan biaya penalti risiko per satuan waktu tidak aktif $c_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selang inspeksi $T$, biaya inspeksi $c_I$, laju kerusakan $\lambda$, biaya risiko tak terdeteksi $c_d$ (rupiah/jam), harapan durasi tak terdeteksi $E[D(T)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah formulasi eksponensial: (1) satu siklus berakhir saat kegagalan ditemukan di akhir interval $kT$ dengan $E[X_1] = \frac{T}{1 - e^{-\lambda T}}$; (2) harapan jumlah inspeksi adalah $\frac{1}{1 - e^{-\lambda T}}$; (3) biaya per satuan waktu $C(T) = \frac{c_I}{T} + c_d \left(1 - \frac{1 - e^{-\lambda T}}{\lambda T}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\lambda T \ll 1$, ekspansi Taylor memberi $1 - \frac{1-e^{-\lambda T}}{\lambda T} \approx \frac{\lambda T}{2}$, sehingga $C(T) \approx \frac{c_I}{T} + \frac{c_d \lambda T}{2}$. Turunan pertama memberi rumus cepat klasik $T^* \approx \sqrt{\frac{2 c_I}{c_d \lambda}}$! Jika $c_I = 500.000$ rupiah, $\lambda = 0,01$/bulan, dan $c_d = 100.000.000$ rupiah/bulan, maka $T^* \approx \sqrt{\frac{1.000.000}{1.000.000}} = 1$ bulan. Latihan: uji galat rumus cepat terhadap nilai eksak pada $\lambda T = 0,2$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi inspeksi sempurna (selalu menemukan kerusakan bila ada) dan tidak merusak komponen yang masih baik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan struktur rasio pembaruan Bab 5D ke kasus kegagalan yang tidak langsung terdeteksi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $MTTF$ penuh sebagai dasar jadwal uji fungsi katup pengaman tanpa memperhitungkan eksposur risiko selama kerusakan tersembunyi.</p>
  </details>
  <details>
  <summary><h3>B. Model Inspeksi Barlow-Proschan untuk Distribusi Umum</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan biaya jadwal inspeksi berurutan $x_1 \lt x_2 \lt x_3 \lt \dots$ ketika komponen mengikuti distribusi umur pakai umum $F(t)$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan biaya jadwal inspeksi berurutan $x_1 \lt x_2 \lt x_3 \lt \dots$ ketika komponen mengikuti distribusi umur pakai umum $F(t)$. [S1]</p>
  <h4>Poin bahasan</h4><p>Menuliskan harapan biaya total sampai kegagalan terdeteksi $E[C] = \sum_{k=0}^\infty \int_{x_k}^{x_{k+1}} [c_I (k+1) + c_d (x_{k+1} - t)]\,dF(t)$. Menurunkan hubungan rekursif antara selang inspeksi berturut-turut $x_{k+1} - x_k$. Menunjukkan mengapa pada komponen IFR jarak antar-inspeksi semakin rapat seiring bertambahnya usia.</p>
  <h4>Definisi &amp; notasi</h4><p>Jadwal inspeksi $\{x_k\}$ dengan $x_0 = 0$, syarat rekursif optimal $x_{k+1} - x_k = \frac{F(x_k) - F(x_{k-1})}{f(x_k)} - \frac{c_I}{c_d}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konstruksi rekursif: (1) tebak titik inspeksi pertama $x_1$; (2) hitung $x_2, x_3, \dots$ menggunakan rumus rekursif Barlow-Proschan; (3) periksa apakah selang tetap positif dan menuju nol atau tak terhingga; (4) sesuaikan $x_1$ sampai kondisi batas terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem eksponensial, rasio $\frac{F(x_k)-F(x_{k-1})}{f(x_k)}$ membuat jarak optimal konstan ($x_{k+1}-x_k = \delta$). Pada komponen Weibull $\beta \gt 1$, selang inspeksi mula-mula lebar saat mesin baru, lalu makin pendek menjelang fase aus. Latihan: jelaskan secara fisik mengapa inspeksi awal bisa ditunda lebih lama dibanding inspeksi akhir.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kasus inspeksi berisiko memicu kerusakan (inspection-induced failure).</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 11A ke distribusi non-eksponensial.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan inspeksi dengan jarak waktu tetap seumur hidup aset IFR sehingga boros di awal dan terlalu jarang saat mesin mulai tua.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh Inspeksi Tak Sempurna (Peluang False Negative)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan peluang gagal deteksi $\beta_{\text{err}}$ (false negative) dan alarm palsu $\alpha_{\text{err}}$ ke dalam evaluasi biaya jadwal inspeksi. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memasukkan peluang gagal deteksi $\beta_{\text{err}}$ (false negative) dan alarm palsu $\alpha_{\text{err}}$ ke dalam evaluasi biaya jadwal inspeksi. [S1]</p>
  <h4>Poin bahasan</h4><p>Memodelkan peluang terdeteksi pada inspeksi ke-$k$ sebesar $(1-\beta_{\text{err}})$ setelah kerusakan terjadi. Menghitung tambahan rata-rata waktu tunda deteksi akibat peluang $\beta_{\text{err}} \gt 0$. Menilai biaya pembongkaran sia-sia akibat alarm palsu $\alpha_{\text{err}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Peluang gagal deteksi $\beta_{\text{err}}$, peluang alarm palsu $\alpha_{\text{err}}$, biaya pembongkaran cek ulang $c_{\text{fp}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penyesuaian: (1) untuk proses eksponensial dan $\lambda T$ kecil, tambah faktor penalti tunda deteksi $\approx T \frac{\beta_{\text{err}}}{1-\beta_{\text{err}}}$; (2) tambahkan biaya ekspektasi alarm palsu $c_{\text{fp}} \alpha_{\text{err}} / T$; (3) cari ulang $T^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika metode inspeksi visual memiliki peluang gagal deteksi $\beta_{\text{err}} = 0,25$, tambahan tunda deteksi rata-rata adalah $\frac{0,25}{0,75} T = 0,33 T$ di atas nilai standar $0,5T$, menaikkan risiko tak terdeteksi sebesar 67%! Latihan: hitung perbandingan $T^*$ bila $c_I$ rendah tetapi $\alpha_{\text{err}} = 0,05$ dengan $c_{\text{fp}}$ sangat mahal.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan kesalahan deteksi independen antar inspeksi berturut-turut.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan realisme model Barlow-Proschan Subbab 11A-11B untuk inspeksi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan uji manual atau sensor getaran selalu 100% akurat tanpa menimbang biaya alarm palsu maupun kerusakan yang terlewat.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Pemeliharaan Berbasis Kondisi (Condition-Based Maintenance)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan aturan ambang peringatan (threshold) untuk mengganti komponen hanya ketika indikator degradasi (getaran, suhu, keausan oli) melampaui batas kritis. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan aturan ambang peringatan (threshold) untuk mengganti komponen hanya ketika indikator degradasi (getaran, suhu, keausan oli) melampaui batas kritis. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Membedakan titik potensi gagal (P) dan titik gagal fungsional (F) serta interval P-F. Menghubungkan interval inspeksi kondisi $T_{\text{insp}}$ dengan syarat praktis $T_{\text{insp}} \le \text{interval P-F} / 2$. Membandingkan efisiensi biaya CBM terhadap penggantian berbasis usia saat variansi umur pakai besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kondisi $Y(t)$, ambang batas preventif $L_p$, ambang gagal fungsional $L_f$, interval P-F $\Delta_{PF}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dasar CBM: (1) identifikasi variabel fisik yang berkorelasi kuat dengan degradasi; (2) ukur distribusi durasi P-F dari riwayat sensor; (3) tetapkan selang pantau maksimal setengah dari batas bawah P-F; (4) terbitkan perintah ganti bila $Y(t) \ge L_p$.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan pompa menunjukkan kenaikan getaran awal (titik P) sekitar 6 minggu sebelum macet total (titik F). Inspeksi getaran setiap 2 minggu memberi minimal 2 peluang deteksi sebelum kegagalan fungsional terjadi. Latihan: jelaskan kapan CBM lebih unggul dibanding age replacement pada komponen dengan $CV = 0,7$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada logika matematika ambang dan interval P-F; arsitektur IoT/sensor digital dan machine learning berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan model inspeksi Bab 11 dengan perbandingan strategi Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan selang pantau kondisi lebih panjang dari interval P-F sehingga kegagalan mendadak tetap terjadi di antara dua pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Model Penggantian Berbasis Inspeksi dengan Rantai Markov Diskret</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan kondisi aset ke dalam state diskret (Baik, Aus Ringan, Aus Berat, Gagal) untuk menemukan kebijakan optimal per state. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan kondisi aset ke dalam state diskret (Baik, Aus Ringan, Aus Berat, Gagal) untuk menemukan kebijakan optimal per state. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Menyusun matriks probabilitas transisi $P = [p_{ij}]$ dari inspeksi periodik. Memetakan aksi keputusan: Biarkan, Servis Ringan, atau Ganti Baru pada tiap state. Mengevaluasi biaya jangka panjang menggunakan peluang stasioner $\pi = \pi P$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ruang keadaan $S = \{0, 1, 2, 3\}$, matriks transisi $P$ di bawah kebijakan $d$, vektor biaya per periode $c_d$, biaya rata-rata $g_d = \sum_{i \in S} \pi_i c_d(i)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kebijakan Markov: (1) susun matriks transisi untuk dua kandidat kebijakan (misalnya ganti di state 2 vs. ganti di state 3); (2) hitung vektor stasioner $\pi$ dengan menyelesaikan $\pi = \pi P$ dan $\sum \pi_i = 1$; (3) hitung $g_d = \pi \cdot c_d$ dan pilih yang terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin memiliki 3 state (0=Baik, 1=Aus, 2=Rusak). Ganti baru memulihkan ke state 0 dengan biaya 10 juta; kerusakan di state 2 memberi penalti 30 juta. Kebijakan A mengganti sejak state 1, sedangkan Kebijakan B menunggu state 2. Evaluasi $\pi A$ dan $\pi B$ menentukan kebijakan optimal. Latihan: hitung vektor $\pi$ dan $g_d$ untuk matriks transisi 3x3 sederhana.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan evaluasi kebijakan stasioner; algoritma Markov Decision Process skala besar berada di buku Riset Operasi lanjut.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan dari pemodelan inspeksi analitik ke analisis transisi diskret pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap probabilitas transisi antar state tidak berubah padahal aksi pemeliharaan ringan justru mengubah baris matriks transisi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Tabel Biaya per Umur dan Lembar Kerja Pengambilan Keputusan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membekali pembaca dengan format tabel kerja standar untuk menghitung umur penggantian ekonomis deterministik, EAC berdiskonto, serta perbandingan Challenger-Defender secara auditabel tanpa kesalahan indeks baris.</p>
  <details>
  <summary><h3>A. Struktur Kolom Standar Tabel Umur Ekonomis Tanpa Diskonto</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tata letak tabel 7 kolom standar agar setiap langkah perhitungan $TC(n)$ dan $A(n)$ mudah diperiksa ulang. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tata letak tabel 7 kolom standar agar setiap langkah perhitungan $TC(n)$ dan $A(n)$ mudah diperiksa ulang. [S3]</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan kolom: $n$, $S_n$, $P-S_n$, $M_n$, $\sum M_k$, $TC(n)$, dan $A(n)$. Memasukkan kolom tambahan biaya marjinal $MC_n$ sebagai verifikasi silang aturan Bab 2B. Menetapkan aturan pembulatan dan satuan konsisten (ribuan atau jutaan rupiah).</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks tahun $n$, nilai sisa $S_n$, biaya kumulatif $TC(n) = P - S_n + \sum_{k=1}^n M_k$, rata-rata $A(n) = TC(n)/n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengisian tabel: (1) tulis header dengan satuan jelas; (2) isi baris $n=1$ dengan $P-S_1$ dan $M_1$; (3) pada setiap baris $n$, pastikan $\sum M_k$ selalu menjumlahkan baris sebelumnya ditambah $M_n$; (4) tandai baris dengan nilai $A(n)$ terkecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Template tabel dapat langsung diverifikasi di lembar kerja: rumus sel <code>E2 = D2</code>, <code>E3 = E2 + D3</code>, <code>F3 = ($P - B3) + E3</code>, <code>G3 = F3 / A3</code>. Latihan: buat tabel 7 kolom lengkap untuk mesin bor dengan $P=60$ juta dan horizon 6 tahun.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada desain lembar kerja tanpa diskonto; versi berdiskonto dibahas di Subbab 12B.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan rumus Bab 2A-2B menjadi prosedur kerja tahan salah.</p>
  <h4>Kesalahan umum</h4><p>Salah mengunci referensi sel harga awal $P$ saat menyalin rumus ke baris bawah sehingga nilai $P-S_n$ berubah menjadi kosong atau nol.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Tabel Biaya Tahunan Ekuivalen (EAC) Berdiskonto</h3></summary>
  <p><strong>Catatan:</strong> Membangun lembar kerja tabular terstruktur untuk menghitung $PW(n)$, $CRF(i,n)$, dan $EAC(n)$ secara transparan. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun lembar kerja tabular terstruktur untuk menghitung $PW(n)$, $CRF(i,n)$, dan $EAC(n)$ secara transparan. [S3]</p>
  <h4>Poin bahasan</h4><p>Menambahkan kolom faktor $(1+i)^{-n}$, nilai kini $M_n(1+i)^{-n}$, kumulatif $PV(M)$, nilai kini sisa $S_n(1+i)^{-n}$. Menghitung $PW(n) = P + PV_{\text{kum}}(M_n) - S_n(1+i)^{-n}$ lalu mengalikan dengan $CRF(i,n)$. Menambahkan kolom pembanding $CR(n) + EAM(n)$ untuk memverifikasi identitas Bab 3C.</p>
  <h4>Definisi &amp; notasi</h4><p>Kolom wajib: $n$, $v^n$, $M_n v^n$, $\sum M_k v^k$, $S_n v^n$, $PW(n)$, $CRF(i,n)$, $EAC(n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit lembar kerja: (1) uji kolom pada $i=0,0001$ dan pastikan hasilnya hampir persis sama dengan tabel Subbab 12A; (2) periksa $CRF(i,n)$ selalu turun monoton menuju $i$ saat $n$ membesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $i=10\%$ dan $n=1,2,3,4,5$, nilai $CRF(0,1,n)$ berturut-turut adalah $1,10000$; $0,57619$; $0,40211$; $0,31547$; $0,26380$. Memverifikasi angka acuan ini mencegah kesalahan tanda minus pada rumus anuitas. Latihan: susun tabel EAC lengkap untuk mesin pengemas pada $i=12\%$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi seluruh biaya perawatan $M_n$ dan nilai sisa $S_n$ dicatat di akhir tahun $n$.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan rumus Bab 3A-3C ke format spreadsheet teraudit.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan fungsi bawaan spreadsheet tanpa memeriksa konvensi tanda positif/negatif antara biaya keluar dan nilai sisa masuk.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Perbandingan Defender vs. Challenger</h3></summary>
  <p><strong>Catatan:</strong> Merancang lembar perbandingan tahunan antara mempertahankan aset lama satu tahun lagi versus beralih ke aset baru pada umur ekonomis terbaiknya. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang lembar perbandingan tahunan antara mempertahankan aset lama satu tahun lagi versus beralih ke aset baru pada umur ekonomis terbaiknya. [S3]</p>
  <h4>Poin bahasan</h4><p>Menyusun blok tabel Defender (tahun $k=1,2,\dots$) dengan kolom nilai pasar awal $S_{k-1}^D$, akhir $S_k^D$, $M_k^D$, dan $MC_k^D$. Menampilkan baris tolok ukur $EAC^*_C$ milik Challenger. Menambahkan indikator teks otomatis 'Pertahankan' bila $MC_k^D \le EAC^*_C$ atau 'Ganti' bila sebaliknya.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya marjinal akhir tahun Defender $MC_k^D = S_{k-1}^D(1+i) - S_k^D + M_k^D$, tolok ukur $EAC^*_C$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) pastikan $S_0^D$ memakai taksiran nilai pasar saat ini, bukan nilai buku; (2) jika $MC_k^D$ sempat turun di tahun berikutnya akibat fluktuasi biaya, hitung pula $EAC$ sisa masa pakai Defender selama 2-3 tahun ke depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada tahun ke-1 Defender memerlukan turun mesin $M_1^D$ tinggi namun tahun ke-2 dan ke-3 sangat murah, membandingkan $MC_1^D$ saja dapat menyesatkan. Kolom $EAC$ sisa masa pakai mencegah keputusan tergesa-gesa. Latihan: susun tabel keputusan untuk skenario overhaul satu kali pada Defender.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan kendala keterbatasan anggaran modal (capital rationing) lintas proyek.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aturan Subbab 3D dalam format laporan manajemen.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan harga jual kembali Defender sama dengan nol saat nilainya sebenarnya masih signifikan di pasar mesin bekas.</p>
  </details>
  <details>
  <summary><h3>D. Tabel Grid Optimasi Numerik Stokastik ($C_{\text{usia}}(T)$, $C_{\text{blok}}(T)$, $C_{\text{min}}(T)$)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel evaluasi grid parameter $T$ untuk membandingkan tiga kebijakan stokastik utama pada satu set data komponen. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel evaluasi grid parameter $T$ untuk membandingkan tiga kebijakan stokastik utama pada satu set data komponen. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Mencantumkan kolom $T$, $F(T)$, $R(T)$, $\int_0^T R(t)\,dt$, $M(T)$ atau $H(T)$, serta biaya per jam/tahun masing-masing kebijakan. Memasukkan kolom rasio terhadap kebijakan reaktif $C(T)/C(\infty)$ untuk visualisasi penghematan. Menandai rentang $T$ datar (within 2% of optimum) guna fleksibilitas penjadwalan lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah grid $\Delta T$, indikator kelayakan $\Delta(T) = 1 - C(T)/C(\infty)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konstruksi grid: (1) gunakan minimal 20 titik antara $0,1\mu$ dan $2,0\mu$; (2) periksa konvergensi nilai $\int_0^T R(t)\,dt$ memakai aturan trapesium/Simpson; (3) persempit grid di sekitar titik minimum untuk ketelitian akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mencetak satu tabel grid untuk Weibull($\beta=2,5, \eta=1.000$ jam), manajer dapat langsung melihat bahwa usia optimal berada di sekitar $T=610$ jam dan rentang $530-710$ jam masih berada dalam toleransi 2% dari biaya minimum. Latihan: siapkan kolom grid untuk $U(0,100)$ jam dengan $\Delta T = 10$ jam.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan grid satu dimensi; optimasi dua parameter $(N,T)$ memakai matriks 2D.</p>
  <h4>Keterkaitan</h4><p>Menyatukan keluaran numerik Bab 6, 7, dan 9 dalam satu tampilan siap ambil keputusan.</p>
  <h4>Kesalahan umum</h4><p>Memakai langkah grid $\Delta T$ terlalu kasar sehingga melewatkan titik minimum tajam pada komponen ber-$\beta$ tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Analisis Sensitivitas Dua Arah</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel sensitivitas dua arah terhadap dua parameter paling tidak pasti (misalnya rasio biaya $c_f/c_p$ vs. parameter bentuk Weibull $\beta$ atau suku bunga $i$ vs. nilai sisa). [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel sensitivitas dua arah terhadap dua parameter paling tidak pasti (misalnya rasio biaya $c_f/c_p$ vs. parameter bentuk Weibull $\beta$ atau suku bunga $i$ vs. nilai sisa). [S3]</p>
  <h4>Poin bahasan</h4><p>Memilih dua parameter penggerak risiko utama dari hasil perhitungan dasar. Menghitung $n^*$ atau $T^*$ pada kombinasi rendah-sedang-tinggi ($3 \times 3$ atau $5 \times 5$). Menandai area tempat rekomendasi kebijakan berubah (decision flip zone).</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks skenario $(p_1, p_2) \mapsto (T^*, C^*, \text{kebijakan})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) hitung skenario dasar; (2) variasikan masing-masing parameter $\pm 20\%$ atau sesuai rentang historis; (3) petakan zona perubahan keputusan untuk dikomunikasikan ke manajemen.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kasus penggantian mesin diesel, matriks ($i \in \{8\%, 10\%, 12\%\}$ vs. kenaikan biaya servis $\{+5\%, +10\%, +15\%\}$) menunjukkan apakah $n^* = 4$ tahun tetap kokoh (robust) di hampir semua kombinasi. Latihan: buat matriks $3 \times 3$ untuk $U(0,10)$ dengan $c_p \in \{1, 2, 3\}$ dan $c_f \in \{8, 10, 12\}$.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas deterministik skenario; simulasi Monte Carlo penuh untuk ketidakpastian parameter merujuk ke Buku 34.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 dan menjadi alat utama pembahasan latihan Bab 13-14 serta kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan satu angka tunggal $T^*$ seolah-olah pasti tanpa menguji kepekaan terhadap ketidakpastian estimasi biaya $c_f$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Latihan Terpadu Kebijakan Penggantian Usia dan Blok</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghimpun soal latihan bertingkat mulai dari perhitungan manual tertutup hingga evaluasi numerik Weibull untuk memperkokoh penguasaan Bab 2, 3, 6, dan 7.</p>
  <details>
  <summary><h3>A. Latihan Penentuan Umur Ekonomis Tanpa dan Dengan Diskonto</h3></summary>
  <p><strong>Catatan:</strong> Melatih perbandingan langsung $n^*(i=0)$ dengan $n^*(i \gt 0)$ serta uji Defender-Challenger pada studi numerik lengkap. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perbandingan langsung $n^*(i=0)$ dengan $n^*(i \gt 0)$ serta uji Defender-Challenger pada studi numerik lengkap. [S3]</p>
  <h4>Poin bahasan</h4><p>Menyelesaikan soal aset tunggal dengan nilai sisa saldo menurun dan biaya perawatan naik kuadratik. Membandingkan $n^*$ pada $i=0\%$, $i=8\%$, dan $i=15\%$. Melakukan uji keputusan Defender-Challenger untuk tahun berjalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Data numerik $P$, deret $M_k$, deret $S_k$, suku bunga $i$, hasil $A(n)$ dan $EAC(n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan terstruktur: (1) bangun tabel Bab 12A untuk $i=0\%$; (2) bangun tabel Bab 12B untuk $i=8\%$ dan $15\%$; (3) tafsirkan arah pergeseran $n^*$ dan verifikasi dengan uji marjinal.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal utama: generator berharga $P=250$ juta rupiah memiliki $S_k = 250(0,75)^k$ dan $M_k = 15 + 10(k-1) + 4(k-1)^2$ juta untuk $k=1,\dots,6$. Hitung $n^*$ pada $i=0\%$ dan $i=12\%$, lalu uji apakah unit berumur 4 tahun saat ini sebaiknya langsung diganti. Latihan lanjutan: hitung perubahan bila inflasi 4% memengaruhi $M_k$ secara nominal.</p>
  <h4>Batas Cakupan</h4><p>Kunci jawaban menampilkan alur verifikasi tabel lengkap tanpa memaksakan derivasi kalkulus abstrak.</p>
  <h4>Keterkaitan</h4><p>Menguji kembali Bab 2, Bab 3, dan Bab 12 secara terintegrasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui nilai $S_0^D$ menjadi nilai pasar saat ini ketika berpindah ke uji Defender-Challenger.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Penggantian Usia Tertutup pada Distribusi Seragam dan Segitiga</h3></summary>
  <p><strong>Catatan:</strong> Melatih penurunan aljabar dan penyelesaian kuadratik untuk mencari $T^*$ eksak pada distribusi umur pakai kontinu sederhana. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penurunan aljabar dan penyelesaian kuadratik untuk mencari $T^*$ eksak pada distribusi umur pakai kontinu sederhana. [S1]</p>
  <h4>Poin bahasan</h4><p>Menyusun $F(T)$, $R(T)$, $r(T)$, dan $\int_0^T R(t)\,dt$ pada interval terbatas $[a, b]$. Menyelesaikan persamaan syarat optimal Bab 6B secara eksak. Membandingkan penghematan $C(T^*)$ terhadap $C(\infty)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi seragam $U(0, B)$ dan distribusi segitiga pada $[0, B]$, biaya $c_p, c_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) cek syarat $c_f \gt c_p$; (2) substitusi fungsi ke persamaan $r(T)\int_0^T R(t)\,dt - F(T) = c_p/(c_f-c_p)$; (3) pilih akar yang berada di dalam domain $(0, B)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: sebuah katup memiliki umur pakai $U(200, 1.000)$ jam (ada masa aman tanpa gagal 200 jam!). Jika $c_p=3$ juta dan $c_f=15$ juta, buktikan secara matematis bahwa $T^*$ pasti lebih besar dari 200 jam, lalu hitung $T^*$ eksak dan $C(T^*)$. Latihan: ulangi bila $c_p=1$ juta dan $c_f=15$ juta.</p>
  <h4>Batas Cakupan</h4><p>Hanya menggunakan distribusi berdomain terbatas dengan bentuk integral polinomial.</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi syarat optimal Bab 6B sebelum mengerjakan distribusi Weibull.</p>
  <h4>Kesalahan umum</h4><p>Mencari $T^*$ pada interval $[0, 200]$ jam ketika $r(T)=0$ sehingga membuang-buang biaya preventif selama masa garansi/bebas gagal.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Penggantian Usia Numerik untuk Distribusi Weibull</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan variabel tak berdimensi $u = T/\eta$ dan tabel grid untuk menemukan $T^*$ pada komponen mesin Weibull. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penggunaan variabel tak berdimensi $u = T/\eta$ dan tabel grid untuk menemukan $T^*$ pada komponen mesin Weibull. [S1]</p>
  <h4>Poin bahasan</h4><p>Menghitung $MTTF = \eta\,\Gamma(1+1/\beta)$ dan biaya reaktif $C(\infty) = c_f / MTTF$. Mengevaluasi integral $\int_0^T R(t)\,dt$ dengan aturan Simpson 6-subinterval. Menentukan $T^*$ optimal dan rentang toleransi 2%.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Weibull($\beta, \eta$), biaya $c_p, c_f$, galat numerik kuadratur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) skalakan $u = T/\eta$; (2) evaluasi tabel $C(u)$ untuk $u = 0,2; 0,4; 0,6; 0,8; 1,0; 1,2$; (3) persempit interval di sekitar titik minimum untuk ketelitian 2 desimal pada $u^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: segel mekanis mengikuti Weibull($\beta=3, \eta=2.000$ jam) dengan $c_p=4$ juta dan $c_f=24$ juta ($\kappa=6$). Hitung $MTTF$ (menggunakan $\Gamma(4/3) \approx 0,8930$), tentukan $T^*$ hingga kelipatan 50 jam terdekat, dan hitung penghematan tahunannya bila jam operasi $8.000$ jam/tahun. Latihan: bandingkan $T^*$ bila $\beta$ turun menjadi 2.</p>
  <h4>Batas Cakupan</h4><p>Diperbolehkan menggunakan kalkulator atau skrip Python untuk integrasi numerik.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan algoritma Subbab 6C.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\Gamma(1+1/3)$ sama dengan $\Gamma(1/3)$ padahal $\Gamma(4/3) = (1/3)\Gamma(1/3)$.</p>
  </details>
  <details>
  <summary><h3>D. Latihan Penggantian Blok dan Perbandingan terhadap Usia</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan $M(T)$ diskret maupun Erlang(2) untuk mencari $T^*_{\text{blok}}$ dan membandingkan efisiensinya terhadap $T^*_{\text{usia}}$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan $M(T)$ diskret maupun Erlang(2) untuk mencari $T^*_{\text{blok}}$ dan membandingkan efisiensinya terhadap $T^*_{\text{usia}}$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Menghitung $M(T)$ eksak untuk distribusi Erlang(2, $\lambda$). Mencari minimum $C_{\text{blok}}(T) = (c_p + c_f M(T))/T$ dan memverifikasi $T^* m(T^*) - M(T^*) = c_p/c_f$. Membandingkan selisih biaya $C_{\text{blok}}^*$ terhadap $C_{\text{usia}}^*$ serta menghitung ambang diskon setup yang membuat blok menang.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi $M(T)$ Erlang(2, $\lambda$), rasio $c_p/c_f$, biaya preventif blok $c_{p,\text{blok}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) substitusi $M(T) = \frac{\lambda T}{2} - \frac{1}{4} + \frac{1}{4}e^{-2\lambda T}$; (2) evaluasi $C_{\text{blok}}(T)$ pada beberapa nilai $T$; (3) cari nilai $c_{p,\text{blok}}$ maksimum agar blok setara dengan usia.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: untuk Erlang(2, $\lambda=1$/bulan) dengan $c_p=1$ juta dan $c_f=8$ juta, periksa apakah ada $T^*$ berhingga untuk kebijakan blok dan berapa biaya minimumnya dibanding $C_{\text{RTF}} = 8/2 = 4$ juta/bulan. Latihan: ulangi bila $c_f$ dinaikkan menjadi $20$ juta.</p>
  <h4>Batas Cakupan</h4><p>Dibatasi pada Erlang(2) atau konvolusi diskret 4 periode agar dapat diperiksa tanpa perangkat lunak khusus.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5B, Bab 6, dan Bab 7 dalam satu latihan perbandingan.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan syarat eksistensi blok untuk Erlang(2): periksa apakah $\lim_{T\to\infty}(Tm(T)-M(T)) = 1/4 \gt c_p/c_f$; bila $c_p/c_f \ge 0,25$, maka $T^* = \infty$!</p>
  </details>
  <details>
  <summary><h3>E. Latihan Waktu Henti dan Optimasi Ketersediaan Sistem</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan $T_A^*$ untuk memaksimalkan ketersediaan (availability) sekaligus membandingkannya terhadap $T^*$ minimum biaya. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan $T_A^*$ untuk memaksimalkan ketersediaan (availability) sekaligus membandingkannya terhadap $T^*$ minimum biaya. [S1]</p>
  <h4>Poin bahasan</h4><p>Menghitung $C(T)$ berbasis rupiah dan $A(T)$ berbasis durasi henti $\tau_p, \tau_f$ pada komponen yang sama. Mengidentifikasi trade-off Pareto antara biaya per jam dan ketersediaan mesin. Memilih titik kompromi ketika kedua optimum tidak berimpit.</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi $\tau_p, \tau_f$, biaya $c_p, c_f$, ketersediaan $A(T)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) hitung $T_C^*$ dari rasio $c_f/c_p$; (2) hitung $T_A^*$ dari rasio $\tau_f/\tau_p$; (3) evaluasi $(C(T), A(T))$ pada $T_C^*$, $T_A^*$, dan titik tengahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: jika $c_f/c_p = 4$ (memilih $T_C^*$ agak panjang) tetapi rasio waktu henti $\tau_f/\tau_p = 10$ (karena suku cadang darurat butuh pengiriman lama), maka $T_A^*$ jauh lebih pendek daripada $T_C^*$. Latihan: hitung selisih biaya dan selisih ketersediaan di kedua titik untuk distribusi $U(0, 100)$ jam.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada unit tunggal tanpa antrean kru teknisi.</p>
  <h4>Keterkaitan</h4><p>Menguji kembali Subbab 6E dan menyiapkan wawasan trade-off untuk kajian kasus Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim jadwal minimum biaya otomatis menghasilkan uptime tertinggi pada lantai pabrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Latihan Terpadu Perbaikan Minimal, Inspeksi, dan Pemeliharaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memuat rangkaian soal latihan kuantitatif untuk perbaikan minimal NHPP, penggantian kelompok komponen massal, serta jadwal inspeksi kegagalan tersembunyi.</p>
  <details>
  <summary><h3>A. Latihan Rumus Tertutup Perbaikan Minimal Weibull</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan langsung rumus tertutup $T^* = \eta\left(\frac{c_p}{(\beta-1)c_m}\right)^{1/\beta}$ dan verifikasi peluang jumlah perbaikan minimal. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penerapan langsung rumus tertutup $T^* = \eta\left(\frac{c_p}{(\beta-1)c_m}\right)^{1/\beta}$ dan verifikasi peluang jumlah perbaikan minimal. [S1]</p>
  <h4>Poin bahasan</h4><p>Menghitung $T^*$, $H(T^*)$, dan $C_{\text{min}}(T^*)$. Menghitung peluang terjadinya 0, 1, dan minimal 2 perbaikan minimal dalam satu siklus optimal memakai Poisson($H(T^*)$). Membandingkan proporsi biaya preventif dan korektif di titik optimum.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter Weibull($\beta, \eta$), $c_p$, $c_m$, distribusi Poisson($H(T^*)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) pastikan $\beta \gt 1$; (2) hitung $T^*$; (3) hitung $H(T^*) = (T^*/\eta)^\beta = \frac{c_p}{(\beta-1)c_m}$; (4) evaluasi peluang Poisson dan verifikasi total biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: sebuah mesin cetak memiliki intensitas Weibull($\beta=2,5, \eta=1.200$ jam), biaya overhaul penuh $c_p=18$ juta, dan biaya perbaikan minimal $c_m=4$ juta. Hitung $T^*$, rata-rata jumlah perbaikan minimal per siklus $H(T^*) = 18/(1,5 \cdot 4) = 3$, serta biaya minimum per jam. Latihan: hitung peluang mesin mengalami lebih dari 4 kali perbaikan darurat sebelum mencapai $T^*$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi perbaikan minimal bersifat instan dan biaya $c_m$ konstan.</p>
  <h4>Keterkaitan</h4><p>Menguji pemahaman langsung Bab 9A-9C.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $H(T^*)$ dengan membulatkan $T^*$ terlebih dahulu secara kasar lalu lupa memeriksa identitas eksak $H(T^*) = \frac{c_p}{(\beta-1)c_m}$.</p>
  </details>
  <details>
  <summary><h3>B. Latihan Penggantian Kelompok dengan Biaya Setup Tetap</h3></summary>
  <p><strong>Catatan:</strong> Melatih rekursi diskret $N_k$ dan perbandingan $A_g(T)$ terhadap kebijakan individual $C_{\text{ind}}$ ketika terdapat biaya mobilisasi tetap $K_0$. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih rekursi diskret $N_k$ dan perbandingan $A_g(T)$ terhadap kebijakan individual $C_{\text{ind}}$ ketika terdapat biaya mobilisasi tetap $K_0$. [S3]</p>
  <h4>Poin bahasan</h4><p>Menghitung deret $N_1, \dots, N_5$ dengan teliti pada populasi $N_0$ unit. Menemukan $T^*$ optimal tanpa dan dengan $K_0$. Menentukan penghematan tahunan bersih dan jadwal pemesanan stok.</p>
  <h4>Definisi &amp; notasi</h4><p>Populasi $N_0$, distribusi diskret $p_k$, biaya $c_g, c_i, K_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) hitung $\mu$ dan $C_{\text{ind}}$; (2) bangun tabel konvolusi $N_k$; (3) hitung $A_g(T)$ untuk $T=1,\dots,5$; (4) laporkan $T^*$ dan penghematannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: pabrik memiliki $N_0 = 500$ sensor suhu dengan umur pakai 1, 2, 3 bulan berpeluang $p = [0,15, 0,35, 0,50]$. Jika $c_g = 40.000$, $c_i = 120.000$, dan $K_0 = 3.000.000$ rupiah per mobilisasi, tentukan interval penggantian kelompok terbaik. Latihan: berapa nilai $K_0$ agar interval optimal bergeser naik satu bulan?</p>
  <h4>Batas Cakupan</h4><p>Asumsi penggantian darurat dilakukan segera di akhir bulan terjadinya kerusakan.</p>
  <h4>Keterkaitan</h4><p>Menguji kembali Bab 10A-10D secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan $c_g$ dengan $N_0$ ketika menghitung biaya penggantian kelompok.</p>
  </details>
  <details>
  <summary><h3>C. Latihan Jadwal Inspeksi Optimal Kegagalan Tersembunyi</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan selang inspeksi optimal $T^*$ untuk sistem proteksi darurat beserta evaluasi perbandingan terhadap rumus aproksimasi $\sqrt{2c_I/(c_d\lambda)}$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih perhitungan selang inspeksi optimal $T^*$ untuk sistem proteksi darurat beserta evaluasi perbandingan terhadap rumus aproksimasi $\sqrt{2c_I/(c_d\lambda)}$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Menghitung $C(T)$ eksak untuk proses eksponensial pada beberapa nilai $T$. Menghitung rumus cepat akar kuadrat dan persentase galatnya. Memasukkan pengaruh peluang gagal deteksi $\beta_{\text{err}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju gagal $\lambda$, biaya inspeksi $c_I$, biaya penalti risiko $c_d$, peluang gagal deteksi $\beta_{\text{err}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) hitung $T_{\text{cepat}}^* = \sqrt{2c_I/(c_d\lambda)}$; (2) periksa nilai $\lambda T_{\text{cepat}}^*$; (3) bila $\lambda T^* \gt 0,1$, lakukan koreksi numerik memakai fungsi eksponensial eksak Subbab 11A.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: sistem pemadam otomatis memiliki $\lambda = 0,04$/bulan, biaya uji $c_I = 800.000$ rupiah, dan eksposur kerugian $c_d = 400.000.000$ rupiah/bulan. Rumus cepat memberi $T^* = \sqrt{1.600.000/16.000.000} \approx 0,316$ bulan (sekitar 9,5 hari). Latihan: hitung ulang bila uji dilakukan dengan metode cepat yang memiliki $\beta_{\text{err}} = 0,15$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain perangkat keras sistem proteksi itu sendiri.</p>
  <h4>Keterkaitan</h4><p>Menguji Bab 11A dan 11C secara numerik.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan berbeda antara $\lambda$ (per tahun) dan $c_d$ (per hari) sehingga nilai $T^*$ meleset sebesar faktor 365!</p>
  </details>
  <details>
  <summary><h3>D. Latihan Model Rantai Markov Penggantian Berdasar Kondisi</h3></summary>
  <p><strong>Catatan:</strong> Melatih penyelesaian vektor stasioner $\pi$ untuk membandingkan dua ambang perbaikan pada mesin 4-keadaan (Baik, Aus Ringan, Aus Berat, Rusak). [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih penyelesaian vektor stasioner $\pi$ untuk membandingkan dua ambang perbaikan pada mesin 4-keadaan (Baik, Aus Ringan, Aus Berat, Rusak). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Menyusun matriks transisi $P_1$ (ganti saat Rusak) dan $P_2$ (ganti saat Aus Berat atau Rusak). Menyelesaikan sistem persamaan linear $\pi = \pi P$ dan $\sum \pi_i = 1$. Membandingkan biaya rata-rata per minggu $g_1$ vs. $g_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>State $0,1,2,3$, matriks $P_1, P_2$, biaya per state $c_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengerjaan: (1) pastikan setiap baris matriks $P$ berjumlah tepat 1; (2) bentuk 3 persamaan independen ditambah persamaan normalisasi; (3) selesaikan $\pi_0, \pi_1, \pi_2, \pi_3$ lalu kalikan dengan vektor biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Soal: mesin beroperasi dalam pemeriksaan mingguan. Bila dibiarkan hingga state 3, biaya perbaikan darurat adalah 40 juta; bila diganti preventif di state 2, biayanya 15 juta. Bandingkan dua matriks transisi 4x4 dan tentukan apakah mengganti di state 2 menghemat biaya mingguan. Latihan: uji sensitivitas bila biaya preventif di state 2 naik menjadi 25 juta.</p>
  <h4>Batas Cakupan</h4><p>Sistem persamaan linear kecil dapat diselesaikan manual dengan substitusi.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan Subbab 11E.</p>
  <h4>Kesalahan umum</h4><p>Salah menuliskan baris state penyerap sementara sehingga jumlah probabilitas satu baris tidak sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>E. Latihan Integrasi Pemilihan Model dari Deskripsi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan pembaca memilih model yang tepat (deterministik, usia, blok, minimal repair, kelompok, atau inspeksi) dari uraian masalah industri nyata. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melatih kemampuan pembaca memilih model yang tepat (deterministik, usia, blok, minimal repair, kelompok, atau inspeksi) dari uraian masalah industri nyata. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi ciri utama sistem: tunggal vs. massal, as-good-as-new vs. as-bad-as-old, gagal nyata vs. tersembunyi. Memeriksa kelengkapan data parameter yang tersedia dan yang masih harus ditaksir. Menuliskan persamaan fungsi tujuan yang paling sesuai tanpa langsung menghitung.</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist klasifikasi kasus 5 pertanyaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnostik: (1) apakah biaya pemeliharaan deterministik dan dipengaruhi nilai sisa? (2) apakah kerusakan bersifat acak? (3) apakah perbaikan memulihkan penuh atau parsial? (4) apakah kegagalan langsung terlihat? (5) apakah ada skala ekonomi penggantian serentak?</p>
  <h4>Contoh &amp; latihan</h4><p>Diberikan 5 skenario: (a) truk logistik dengan biaya bengkel tahunan naik; (b) 800 lampu jalan raya; (c) alarm kebocoran gas gudang; (d) bantalan turbin tunggal; (e) boiler pembangkit yang diperbaiki parsial tiap bocor pipa. Latihan: pasangkan tiap skenario ke bab model yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perumusan model yang benar sebelum perhitungan numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh latihan Bab 13 dan 14 menuju studi kasus terbuka Bab 16 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerapkan rumus age replacement ke semua jenis soal tanpa memeriksa sifat perbaikan minimal atau keterdeteksian kegagalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kesalahan Umum dalam Pemodelan Penggantian dan Pemeliharaan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum kesalahan konseptual, aljabar, maupun implementasi data paling fatal dalam pemodelan penggantian agar analis tidak menghasilkan jadwal yang tampak rapi namun menyesatkan secara finansial.</p>
  <details>
  <summary><h3>A. Kesalahan Biaya Terbenam dan Nilai Buku Akuntansi</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi dan mengoreksi jebakan memasukkan harga beli historis atau nilai buku depresiasi fiskal ke dalam keputusan penggantian. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan mengoreksi jebakan memasukkan harga beli historis atau nilai buku depresiasi fiskal ke dalam keputusan penggantian. [S3]</p>
  <h4>Poin bahasan</h4><p>Menunjukkan distorsi perbandingan saat nilai buku masih tinggi sementara nilai pasar anjlok. Menjelaskan prinsip arus kas inkremental yang murni melihat masa depan. Memberikan prosedur koreksi laporan dari tim akuntansi ke tim operasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai pasar saat ini $S_0^D$, nilai buku akuntansi $BV_0$ (tidak relevan sebagai biaya modal keputusan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist koreksi: (1) hapus harga beli lama dari tabel Defender; (2) tanyakan berapa kas bersih yang benar-benar diterima bila mesin dijual hari ini; (3) gunakan angka tersebut sebagai $S_0^D$ pada rumus Defender-Challenger.</p>
  <h4>Contoh &amp; latihan</h4><p>Manajer enggan mengganti mesin lama karena nilai bukunya masih $300$ juta rupiah meski harga jual bekasnya hanya $80$ juta rupiah. Akibatnya perusahaan memaksa memakai mesin yang boros energi $150$ juta/tahun lebih mahal dari mesin baru. Latihan: hitung selisih keputusan yang muncul ketika $BV_0$ disalahgunakan sebagai pengganti $S_0^D$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada ekonomi keputusan operasional; implikasi pajak jual-rugi aset hanya dicatat sebagai catatan tambahan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat disiplin data dari Bab 1D, Bab 2C, dan Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mencampur pertimbangan emosional ('baru beli 2 tahun lalu') ke dalam analisis biaya prospektif.</p>
  </details>
  <details>
  <summary><h3>B. Kesalahan Menjadwalkan Preventif pada Kegagalan Acak</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemborosan akibat menerapkan penggantian preventif berbasis usia pada komponen berdistribusi eksponensial atau DFR. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah pemborosan akibat menerapkan penggantian preventif berbasis usia pada komponen berdistribusi eksponensial atau DFR. [S1]</p>
  <h4>Poin bahasan</h4><p>Menguji kembali bukti bahwa $r(t)$ konstan atau menurun menyebabkan $T^* = \infty$. Menjelaskan fenomena kematian bayi (infant mortality) akibat salah pasang saat penggantian dini terlalu sering. Menyusun aturan audit data laju kegagalan sebelum memulai program preventif massal.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji parameter bentuk Weibull $\beta \le 1$, risiko kegagalan akibat pemeliharaan (maintenance-induced failure).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit: (1) buat plot laju kegagalan atau uji hipotesis $H_0: \beta = 1$; (2) jika $\beta \le 1$ tidak ditolak, hentikan penggantian preventif terjadwal dan alihkan ke run-to-failure atau desain ulang/redundansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Beberapa penelitian industri menunjukkan bahwa mengganti komponen elektronik sebelum waktunya justru menaikkan laju gangguan karena risiko salah kencang konektor oleh teknisi. Latihan: buktikan secara aljabar bahwa $C_{\text{usia}}(T) = c_p \lambda / (1-e^{-\lambda T}) + c_f \lambda$ pada eksponensial selalu turun monoton terhadap $T$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian root-cause failure analysis fisik.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ulang hasil Bab 4C dan Bab 6B dalam konteks audit industri.</p>
  <h4>Kesalahan umum</h4><p>Memperpendek interval preventif tiap kali terjadi kerusakan acak (knee-jerk reaction) yang justru meningkatkan biaya dan frekuensi salah pasang.</p>
  </details>
  <details>
  <summary><h3>C. Kesalahan Pencampuran Satuan, Periode, dan Inflasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi inkonsistensi dimensi yang paling sering merusak hasil perhitungan numerik model penggantian. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi inkonsistensi dimensi yang paling sering merusak hasil perhitungan numerik model penggantian. [S3]</p>
  <h4>Poin bahasan</h4><p>Memeriksa kesesuaian satuan waktu ($\eta, T, \lambda, r(t), c_d$ harus konsisten jam atau bulan atau tahun). Menangkap kesalahan pencampuran arus kas riil dengan suku bunga nominal. Mengecek konsistensi konvensi akhir periode vs. awal periode pada tabel arus kas.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi dimensi $[C(T)] = \text{rupiah}/\text{satuan waktu}$, kesesuaian Fisher $(i_{\text{nom}}, i_{\text{riil}}, f)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist 3 menit sebelum publikasi laporan: (1) cetak satuan di samping setiap variabel; (2) pastikan semua eksponen $\lambda T$, $\alpha T$, dan $(T/\eta)^\beta$ tak berdimensi; (3) uji arah perubahan hasil bila $c_f$ dinaikkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Memasukkan $\lambda = 0,02$/bulan dengan $c_d = 50$ juta/tahun tanpa konversi menghasilkan $T^*$ yang salah sebesar faktor $\sqrt{12} \approx 3,46$ kali lipat! Latihan: temukan dan perbaiki tiga kesalahan satuan pada cuplikan laporan pemeliharaan fiktif.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada validasi dimensional analitik.</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang kontrol kualitas untuk seluruh rumus Bab 2 hingga Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji kewajaran angka (sanity check) saat perangkat lunak mengeluarkan hasil yang janggal seperti $T^* = 0,03$ jam.</p>
  </details>
  <details>
  <summary><h3>D. Kesalahan Asumsi Pembaruan vs. Perbaikan Minimal</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dampak kesalahan menukar fungsi pembaruan $M(T)$ dengan laju kegagalan kumulatif $H(T)$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan dampak kesalahan menukar fungsi pembaruan $M(T)$ dengan laju kegagalan kumulatif $H(T)$. [S1]</p>
  <h4>Poin bahasan</h4><p>Membandingkan besar $M(T)$ dan $H(T)$ untuk Weibull $\beta = 3$ saat $T = 1,5\eta$. Menunjukkan bagaimana salah pilih model dapat meremehkan atau melebih-lebihkan jumlah kerusakan dalam satu siklus. Menyusun kriteria lapangan untuk membedakan sistem as-good-as-new dari as-bad-as-old.</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih relatif $|H(T) - M(T)| / M(T)$ untuk $T$ besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan identifikasi cepat: (1) bila seluruh unit dibuang dan diganti baru -&gt; pakai $M(T)$ (Bab 7); (2) bila hanya satu subkomponen kecil dari mesin besar yang diganti -&gt; pakai $H(T)$ (Bab 9).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Weibull($\beta=3, \eta=1$), di $T=1,5$, $H(1,5) = 3,375$ kerusakan sementara proses pembaruan penuh hanya memiliki sekitar $M(1,5) \approx 1,2-1,5$ penggantian karena tiap kegagalan mereset usia. Memakai $H(T)$ pada kasus pembaruan penuh melebih-lebihkan biaya hingga lebih dari dua kali lipat! Latihan: jelaskan mengapa pada $\beta=1$ kedua model kebetulan identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model perbaikan parsial kompleks (Kijima tipe II).</p>
  <h4>Keterkaitan</h4><p>Menjaga pemisahan tegas antara Bab 7 dan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbaikan las sementara pada pipa tua membuat sisa pipa tersebut kembali seperti baru keluar dari pabrik.</p>
  </details>
  <details>
  <summary><h3>E. Kesalahan Menekan Biaya Penggantian tanpa Risiko Henti</h3></summary>
  <p><strong>Catatan:</strong> Mengkritisi praktik optimasi yang mengabaikan biaya henti produksi, penalti keselamatan, atau keterlambatan pengiriman pelanggan. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkritisi praktik optimasi yang mengabaikan biaya henti produksi, penalti keselamatan, atau keterlambatan pengiriman pelanggan. [S3]</p>
  <h4>Poin bahasan</h4><p>Memperlihatkan bagaimana mengabaikan $d \cdot \tau_f$ menggeser $T^*$ terlalu jauh hingga mendekati run-to-failure. Membedakan efisiensi departemen pemeliharaan (anggaran bengkel sempit) dari efisiensi total perusahaan. Merancang metrik terpadu biaya pemeliharaan plus biaya kehilangan produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya total sistem $C_{\text{total}} = C_{\text{bengkel}} + C_{\text{downtime}}$, distorsi optimasi lokal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi organisasi: (1) libatkan bagian produksi saat menetapkan parameter $c_f$; (2) hitung biaya peluang lini yang berhenti saat terjadi gangguan mendadak; (3) laporkan kedua komponen biaya secara terpisah namun optimalkan jumlahnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Departemen bengkel yang hanya dinilai dari penghematan anggaran suku cadang cenderung menunda overhaul hingga mesin rusak parah dan menghentikan produksi bernilai ratusan juta rupiah. Latihan: tunjukkan pergeseran $T^*$ ketika $c_f$ naik dari biaya suku cadang murni ke biaya total termasuk produksi hilang.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keselarasan insentif kuantitatif dalam parameter model.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Subbab 8C dengan perancangan KPI pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan anggaran pemeliharaan secara terpisah (silo) sehingga menekan biaya preventif namun meledakkan biaya kerugian produksi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Penggantian Armada, Usia Heterogen, dan Anggaran Multi-Tahun</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas model satu aset ke pengelolaan armada berisi puluhan kendaraan atau mesin dengan usia beragam, jadwal penggantian bertahap, kendala anggaran tahunan, serta dampak inovasi teknologi baru.</p>
  <details>
  <summary><h3>A. Karakteristik Armada Heterogen dan Profil Usia</h3></summary>
  <p><strong>Catatan:</strong> Memetakan distribusi usia dan utilisasi pada armada operasional agar keputusan penggantian tidak menumpuk pada satu tahun anggaran. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan distribusi usia dan utilisasi pada armada operasional agar keputusan penggantian tidak menumpuk pada satu tahun anggaran. [S3]</p>
  <h4>Poin bahasan</h4><p>Menyusun histogram usia armada (age pyramid) dan distribusi jam jalan/kilometer tahunan. Mengidentifikasi fenomena gelombang penggantian (replacement wave) akibat pembelian massal di masa lalu. Menjelaskan manfaat perataan usia armada (fleet smoothing).</p>
  <h4>Definisi &amp; notasi</h4><p>Populasi armada $K$ unit, vektor usia $(a_1, \dots, a_K)$, utilisasi tahunan $u_i$, umur ekonomis nominal $n^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit armada: (1) urutkan seluruh unit berdasarkan usia dan jam jalan; (2) tandai unit yang sudah melewati $n^*$ atau biaya marjinalnya melebihi $EAC^*$ unit baru; (3) proyeksikan kebutuhan penggantian 5 tahun ke depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Perusahaan logistik membeli 20 truk sekaligus di tahun ke-0 dengan umur ekonomis 5 tahun. Pada tahun ke-5 terjadi lonjakan belanja modal sebesar 20 unit sekaligus yang memberatkan arus kas. Perataan dilakukan dengan mulai mengganti 4 unit/tahun sejak tahun ke-3. Latihan: susun jadwal perataan untuk 15 forklift dengan usia tersebar 1-6 tahun.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup perencanaan penggantian; penjadwalan rute kendaraan harian berada di bidang optimasi transportasi.</p>
  <h4>Keterkaitan</h4><p>Mengangkat model satu unit Bab 2-3 ke skala portofolio multi-aset.</p>
  <h4>Kesalahan umum</h4><p>Membeli seluruh armada baru pada satu tahun yang sama sehingga menciptakan lonjakan biaya modal berulang setiap siklus $n^*$.</p>
  </details>
  <details>
  <summary><h3>B. Pengalokasian Unit Berdasar Tingkat Utilisasi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan perbedaan intensitas kerja antar rute/shift untuk meminimalkan total biaya perawatan seluruh armada. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan perbedaan intensitas kerja antar rute/shift untuk meminimalkan total biaya perawatan seluruh armada. [S3]</p>
  <h4>Poin bahasan</h4><p>Menjelaskan prinsip menugaskan unit baru (biaya energi dan perawatan rendah) pada rute berutilisasi tinggi dan unit tua pada rute cadangan/ringan. Memodelkan kenaikan biaya perawatan per km sebagai fungsi usia kumulatif $m(x)$. Menunjukkan penghematan total biaya dengan melakukan rotasi penugasan.</p>
  <h4>Definisi &amp; notasi</h4><p>Utilisasi rute $u_1 \gt u_2 \gt \dots$, biaya operasi per km $c(a)$ meningkat terhadap usia $a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penugasan cepat: (1) urutkan rute dari beban tertinggi ke terendah; (2) urutkan unit dari usia termuda (paling efisien) ke tertua; (3) pasangkan secara monoton dan hitung penghematan biaya bahan bakar/perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Truk baru yang menghemat bahan bakar $500$ rupiah/km sebaiknya ditempatkan di rute $100.000$ km/tahun (hemat $50$ juta/tahun), bukan di rute gudang dalam kota $15.000$ km/tahun (hemat $7,5$ juta/tahun). Latihan: hitung selisih penghematan total antara penugasan acak vs. monoton untuk 2 truk dan 2 rute.</p>
  <h4>Batas Cakupan</h4><p>Asumsi seluruh unit kompatibel secara teknis pada semua rute.</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemakaian indeks jam jalan/kilometer dari Subbab 1C.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan unit tua tetap melayani rute jarak jauh berbeban berat hanya karena kebiasaan pengemudi.</p>
  </details>
  <details>
  <summary><h3>C. Optimasi Penggantian Armada di Bawah Kendala Anggaran Tahunan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan model integer linear sederhana (ILP) untuk menentukan unit mana yang diganti tiap tahun ketika dana investasi terbatas $B_t$. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan model integer linear sederhana (ILP) untuk menentukan unit mana yang diganti tiap tahun ketika dana investasi terbatas $B_t$. [S3]</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan peubah biner keputusan $x_{i,t} \in \{0,1\}$ (unit $i$ diganti pada awal tahun $t$). Menulis fungsi tujuan memaksimalkan total penghematan bersih atau meminimalkan total biaya terdiskonto. Menambahkan kendala anggaran modal $\sum_i (P_i - S_{i,t}) x_{i,t} \le B_t$ dan kendala penggantian.</p>
  <h4>Definisi &amp; notasi</h4><p>Anggaran tahunan $B_t$, biaya penggantian bersih unit $i$: $I_{i,t} = P_i - S_{i,t}$, penghematan tahunan bersih $g_{i,t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Heuristik prioritas knapsack: (1) hitung rasio manfaat per rupiah anggaran $\rho_i = (MC_i^D - EAC^*_C) / I_i$ untuk setiap kandidat unit; (2) urutkan dari rasio tertinggi ke terendah; (3) pilih penggantian hingga anggaran $B_t$ habis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika anggaran hanya cukup mengganti 2 dari 5 truk tua, truk dengan rasio selisih biaya berlebih terhadap biaya modal bersih tertinggi harus didahulukan dibanding sekadar memilih truk tertua. Latihan: pilih kombinasi optimal 2 truk dari tabel 4 kandidat dengan anggaran $B_1 = 900$ juta.</p>
  <h4>Batas Cakupan</h4><p>Heuristik peringkat cocok untuk seleksi satu tahun; optimasi multi-tahun eksak memakai solver pemrograman integer (Buku optimasi terpisah).</p>
  <h4>Keterkaitan</h4><p>Memperluas aturan Defender-Challenger Bab 3D ke situasi dana terbatas.</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan prioritas penggantian semata-mata berdasarkan tahun pembelian tertua tanpa melihat lonjakan biaya perbaikan aktual.</p>
  </details>
  <details>
  <summary><h3>D. Perubahan Teknologi dan Penurunan Biaya Aset Challenger</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana ekspektasi hadirnya teknologi baru (mesin listrik, kompresor variable speed) memengaruhi keputusan mengganti sekarang atau menunda. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana ekspektasi hadirnya teknologi baru (mesin listrik, kompresor variable speed) memengaruhi keputusan mengganti sekarang atau menunda. [S3]</p>
  <h4>Poin bahasan</h4><p>Memodelkan perbedaan biaya operasi $\Delta M$ antara unit generasi baru dan generasi sekarang. Membandingkan skenario 'beli generasi saat ini' vs. 'tahan unit lama 1-2 tahun menunggu generasi mendatang'. Menghitung ambang penghematan energi agar penggantian dini secara teknologi (economic obsolescence) langsung layak.</p>
  <h4>Definisi &amp; notasi</h4><p>Penghematan tahunan teknologi baru $\Delta E_t$, nilai sisa unit lama $S_0^D$, biaya unit baru saat ini $P_1$ vs. tahun depan $P_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) hitung $MC_1^D$ mempertahankan unit lama 1 tahun; (2) hitung $EAC^*$ teknologi saat ini dan proyeksi teknologi tahun depan; (3) tunda hanya jika penantian memberi penurunan nilai kini total yang lebih besar dari kerugian operasi satu tahun.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor lama mengonsumsi listrik $400$ juta/tahun, sementara kompresor variable speed baru hanya $280$ juta/tahun (hemat $120$ juta/tahun). Penghematan energi ini sering jauh melampaui biaya depresiasi sehingga mengganti lebih dini menjadi sangat menguntungkan. Latihan: hitung payback period sederhana bila harga beli bersih unit baru $480$ juta rupiah.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan ketidakpastian tanggal rilis teknologi secara stokastik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis siklus identik Bab 3 dengan realitas keusangan teknologi.</p>
  <h4>Kesalahan umum</h4><p>Menunggu tanpa batas waktu karena berharap harga teknologi baru akan selalu turun sementara biaya listrik terus membengkak tiap bulan.</p>
  </details>
  <details>
  <summary><h3>E. Sewa (Leasing) vs. Beli pada Manajemen Armada</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya tahunan ekuivalen kepemilikan sendiri ($EAC^*_{\text{beli}}$) terhadap skema sewa operasional tetap $L$ per tahun. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya tahunan ekuivalen kepemilikan sendiri ($EAC^*_{\text{beli}}$) terhadap skema sewa operasional tetap $L$ per tahun. [S3]</p>
  <h4>Poin bahasan</h4><p>Merinci komponen yang biasanya termasuk dalam kontrak sewa (servis rutin, unit cadangan) dan yang tetap ditanggung penyewa (bahan bakar). Menyetarakan kedua skema pada basis $EAC$ sebelum pajak. Mengidentifikasi ambang biaya sewa impas $L^* = EAC^*_{\text{beli}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya sewa tahunan $L$, penghematan risiko kerusakan tak terduga (nilai opsi pengalihan risiko).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung $EAC^*$ skema beli lengkap dengan perawatan dan nilai sisa; (2) hitung biaya tahunan setara skema sewa termasuk biaya tidak tercakup; (3) pertimbangkan variansi biaya perawatan dan fleksibilitas pengembalian unit.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika forklift memiliki $EAC^*_{\text{beli}} = 65$ juta/tahun dengan risiko perbaikan tak terduga tinggi, penawaran sewa penuh (termasuk servis dan unit pengganti) sebesar $68$ juta/tahun mungkin layak dipilih untuk proyek 2 tahun dengan beban fluktuatif. Latihan: hitung selisih biaya kini 4 tahun antara beli dan sewa pada $i=10\%$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perbandingan arus kas operasional dasar; aspek akuntansi sewa PSAK dan pajak penghasilan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memberikan alternatif akuisisi di luar pembelian tunai siklus berulang.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan cicilan pokok beli terhadap sewa penuh tanpa menyertakan biaya perawatan, risiko downtime, dan nilai sisa.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi Kinerja Armada dan KPI Penggantian</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan indikator kinerja utama (KPI) untuk memantau keberhasilan kebijakan penggantian armada sepanjang waktu. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan indikator kinerja utama (KPI) untuk memantau keberhasilan kebijakan penggantian armada sepanjang waktu. [S3]</p>
  <h4>Poin bahasan</h4><p>Merumuskan metrik MTBF armada, ketersediaan fisik (physical availability), biaya pemeliharaan per jam jalan, dan rasio biaya korektif terhadap preventif. Menentukan ambang peringatan dini bila rata-rata biaya per jam mulai menyimpang dari kurva model. Menghubungkan ulasan KPI tahunan dengan pembaruan ulang jadwal $n^*$.</p>
  <h4>Definisi &amp; notasi</h4><p>Ketersediaan fisik $PA = \frac{T_{\text{operasi}} + T_{\text{siaga}}}{T_{\text{total}}}$, rasio preventif/total $\frac{C_{\text{prev}}}{C_{\text{prev}} + C_{\text{kor}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi berkala: (1) hitung KPI tiap kuartal per kelompok usia armada; (2) bandingkan aktual terhadap proyeksi tabel Bab 12; (3) recalibrate parameter biaya atau umur pakai bila deviasi melebihi 15%.</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan berturut-turut proporsi jam kerja teknisi untuk perbaikan darurat di atas 40% pada suatu kelompok armada menandakan jadwal penggantian $n^*$ terlalu panjang atau interval preventif kurang efektif. Latihan: rumuskan 4 KPI utama untuk armada ambulans rumah sakit.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada KPI kuantitatif terkait penggantian dan keandalan dasar.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dan menjadi standar pemantauan untuk Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kinerja armada semata-mata dari anggaran servis terendah yang justru memicu penurunan ketersediaan dan kenaikan kerusakan mendadak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Penaksiran Umur Ekonomis dan Parameter Kegagalan dari Data Lapangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori model ke realitas data pabrik yang kotor, tidak lengkap, dan tersensor kanan (right-censored) agar estimasi $MTTF$, $\beta, \eta$, dan kurva biaya $M(t)$ dapat dipercaya.</p>
  <details>
  <summary><h3>A. Jenis Data Pemeliharaan dan Fenomena Data Tersensor</h3></summary>
  <p><strong>Catatan:</strong> Mengklasifikasikan catatan waktu gagal eksak versus data tersensor kanan (unit masih hidup saat pengamatan ditutup atau diganti preventif sebelum rusak). [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan catatan waktu gagal eksak versus data tersensor kanan (unit masih hidup saat pengamatan ditutup atau diganti preventif sebelum rusak). [S1]</p>
  <h4>Poin bahasan</h4><p>Membedakan kegagalan eksak ($\delta_i = 1$) dan tersensor kanan ($\delta_i = 0$). Menjelaskan mengapa membuang data tersensor membuat taksiran $MTTF$ terlalu rendah secara parah. Menyiapkan tabel input standar $(t_i, \delta_i)$ dari sistem CMMS pabrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Pasangan observasi $(t_i, \delta_i)$ untuk $i=1,\dots,n$, dengan $\delta_i = 1$ (gagal) dan $\delta_i = 0$ (tersensor).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembersihan data: (1) pisahkan penggantian preventif dari kerusakan fungsional; (2) beri kode $\delta_i=0$ pada unit yang masih berjalan atau diganti preventif; (3) pastikan satuan waktu seluruh unit seragam (jam jalan).</p>
  <h4>Contoh &amp; latihan</h4><p>Dari 10 pompa, 6 rusak di jam 1.200 hingga 3.500 dan 4 masih bekerja mulus di jam 4.000 saat audit dilakukan. Membuang 4 pompa aktif tersebut menurunkan estimasi umur rata-rata secara drastis dan mendorong jadwal penggantian terlalu cepat. Latihan: beri kode $(t_i, \delta_i)$ untuk 5 unit dengan riwayat operasi campuran.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada penyensoran kanan yang paling umum di industri; penyensoran interval kompleks hanya disinggung.</p>
  <h4>Keterkaitan</h4><p>Mengatasi bias observasi yang telah diperingatkan di Paradoks Inspeksi Bab 5E.</p>
  <h4>Kesalahan umum</h4><p>Menghitung rata-rata aritmetika langsung dari seluruh angka $t_i$ tanpa membedakan mana yang sudah gagal dan mana yang masih hidup.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Nonparametrik Keandalan Kaplan-Meier</h3></summary>
  <p><strong>Catatan:</strong> Menghitung estimasi kurva survival $\hat{R}(t)$ tanpa mengasumsikan distribusi tertentu terlebih dahulu sebagai pembanding visual. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung estimasi kurva survival $\hat{R}(t)$ tanpa mengasumsikan distribusi tertentu terlebih dahulu sebagai pembanding visual. [S1]</p>
  <h4>Poin bahasan</h4><p>Menurunkan rumus produk-batas Kaplan-Meier $\hat{R}(t) = \prod_{t_i \le t} \left(1 - \frac{d_i}{n_i}\right)$. Memperlakukan data tersensor dengan menguranginya dari populasi berisiko $n_i$ tepat setelah waktu penyensorannya. Memakai $\hat{R}(t)$ untuk mengevaluasi perkiraan $E[\min(X,T)]$ secara empiris.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah gagal pada waktu $t_i$: $d_i$, jumlah unit berisiko tepat sebelum $t_i$: $n_i$, estimator $\hat{R}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tabel: (1) urutkan waktu gagal unik $t_1 \lt t_2 \lt \dots$; (2) hitung $n_i$ (unit yang belum gagal dan belum tersensor sebelum $t_i$); (3) hitung $1 - d_i/n_i$ dan kalikan kumulatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Misal 5 unit dengan data $100$ (gagal), $150$ (tersensor), $200$ (gagal), $250$ (gagal), $300$ (tersensor): $\hat{R}(100) = 4/5 = 0,80$; di $t=200$, $n_2=3$, sehingga $\hat{R}(200) = 0,80(2/3) = 0,533$; di $t=250$, $n_3=2$, sehingga $\hat{R}(250) = 0,533(1/2) = 0,267$. Latihan: hitung luas di bawah $\hat{R}(t)$ sampai $t=250$ sebagai aproksimasi $E[\min(X, 250)]$.</p>
  <h4>Batas Cakupan</h4><p>Estimator Kaplan-Meier tidak mengekstrapolasi ekor distribusi melewati waktu pengamatan terbesar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan acuan empiris untuk menguji kecocokan kurva Weibull Subbab 17C.</p>
  <h4>Kesalahan umum</h4><p>Mengeluarkan unit tersensor dari perhitungan sejak awal ($t=0$) alih-alih tetap memasukkannya ke $n_i$ sampai waktu penyensorannya.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Parameter Weibull dengan Plot Probabilitas dan MLE</h3></summary>
  <p><strong>Catatan:</strong> Menaksir parameter bentuk $\beta$ dan skala $\eta$ Weibull menggunakan regresi linier tertransformasi maupun Maximum Likelihood Estimation (MLE). [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir parameter bentuk $\beta$ dan skala $\eta$ Weibull menggunakan regresi linier tertransformasi maupun Maximum Likelihood Estimation (MLE). [S1]</p>
  <h4>Poin bahasan</h4><p>Melakukan linearisasi $\ln(-\ln(1-F(t))) = \beta \ln t - \beta \ln \eta$. Menuliskan fungsi log-likelihood tersensor $\ell(\beta, \eta) = \sum_{\delta_i=1} \ln f(t_i) + \sum_{\delta_i=0} \ln R(t_i)$. Membandingkan kelebihan akurasi MLE untuk data tersensor banyak dibanding regresi median rank.</p>
  <h4>Definisi &amp; notasi</h4><p>Median rank Benard $F_i \approx \frac{i - 0,3}{n + 0,4}$, slope regresi $\hat{\beta}$, intersep $-\hat{\beta}\ln \hat{\eta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi cepat: (1) urutkan $k$ data gagal; (2) hitung $y_i = \ln(-\ln(1-F_i))$ dan $x_i = \ln t_i$; (3) cari kemiringan garis lurus $\hat{\beta}$ dan $\hat{\eta} = \exp(-\text{intersep}/\hat{\beta})$; (4) konfirmasi dengan MLE numerik bila ada banyak data tersensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kemiringan regresi memberi $\hat{\beta} = 2,8$ dan intersep $-19,35$, maka $\ln \hat{\eta} = 19,35 / 2,8 \approx 6,91$, sehingga $\hat{\eta} = e^{6,91} \approx 1.003$ jam. Nilai $\hat{\beta} \approx 2,8 \gt 1$ mengonfirmasi fase aus kuat sehingga preventif layak. Latihan: tafsirkan kasus bila regresi memberi $\hat{\beta} = 0,85$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi penaksiran parameter untuk input Buku 36; penurunan teori asimtotik MLE berada di buku Statistika Matematika.</p>
  <h4>Keterkaitan</h4><p>Memberikan parameter $(\hat{\beta}, \hat{\eta})$ untuk langsung dimasukkan ke Bab 6C dan Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan regresi rank biasa dengan mengabaikan data tersensor yang membuat $\hat{\eta}$ terlalu rendah.</p>
  </details>
  <details>
  <summary><h3>D. Menaksir Tren Biaya Pemeliharaan $M_k$ dari Riwayat Bengkel</h3></summary>
  <p><strong>Catatan:</strong> Membangun model regresi tren biaya tahunan $M_k$ dan kurva depresiasi $S_k$ dari data akuntansi pemeliharaan untuk input model deterministik. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun model regresi tren biaya tahunan $M_k$ dan kurva depresiasi $S_k$ dari data akuntansi pemeliharaan untuk input model deterministik. [S3]</p>
  <h4>Poin bahasan</h4><p>Menghitung biaya perawatan tahunan disesuaikan inflasi (rupiah konstan/riil). Mencocokkan kurva linear $M_k = a + bk$ atau pangkat/eksponensial terhadap data historis. Memisahkan biaya kecelakaan satu kali (outlier) dari tren degradasi normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Data riil $M_k^{\text{riil}} = M_k^{\text{nom}} / (1+f)^k$, koefisien determinasi $R^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemodelan: (1) deflasi seluruh catatan biaya masa lalu ke tahun dasar; (2) plot $M_k^{\text{riil}}$ terhadap usia $k$ (atau jam jalan); (3) cocokkan tren halus dan proyeksi 2-4 tahun ke depan.</p>
  <h4>Contoh &amp; latihan</h4><p>Biaya bengkel truk yang tidak dideflasi tampak melesat tajam padahal separuhnya disebabkan kenaikan inflasi suku cadang dan upah mekanik. Setelah dideflasi, tren sebenarnya mungkin naik moderat dari 20 juta ke 28 juta/tahun. Latihan: deflasi deret biaya 5 tahun dengan inflasi 5%/tahun.</p>
  <h4>Batas Cakupan</h4><p>Proyeksi kurva biaya tidak menjamin ketepatan di luar domain usia pengamatan bila terjadi kerusakan struktural mendadak.</p>
  <h4>Keterkaitan</h4><p>Menyuplai input $M_k$ yang bersih untuk tabel Bab 12A dan 12B.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan biaya perbaikan akibat tabrakan lalu lintas satu kali ke dalam tren keausan mesin sehingga merusak estimasi $n^*$.</p>
  </details>
  <details>
  <summary><h3>E. Uji Kecukupan Sampel dan Dampak Ketidakpastian Parameter</h3></summary>
  <p><strong>Catatan:</strong> Menilai risiko menggunakan taksiran $\hat{\beta}, \hat{\eta}$ dari sampel kecil (misalnya kurang dari 10 kegagalan) dalam menetapkan jadwal $T^*$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko menggunakan taksiran $\hat{\beta}, \hat{\eta}$ dari sampel kecil (misalnya kurang dari 10 kegagalan) dalam menetapkan jadwal $T^*$. [S1]</p>
  <h4>Poin bahasan</h4><p>Menjelaskan lebarnya selang kepercayaan $\hat{\beta}$ dan $\hat{\eta}$ pada sampel kecil. Menyusun aturan kehati-hatian: gunakan batas konservatif atau lakukan pembaruan bertahap saat data baru terkumpul. Mengevaluasi perbedaan $T^*$ antara nilai estimasi titik dengan batas bawah selang kepercayaan 90%.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kegagalan aktual $r$, ketidakpastian relatif $SE(\hat{\beta}) / \hat{\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konservatif: (1) hitung $T^*$ pada titik estimasi $(\hat{\beta}, \hat{\eta})$; (2) uji $T^*$ bila $\beta$ digeser $\pm 0,5$ atau $\eta$ turun 20%; (3) bila sampel $r \lt 5$, kombinasikan dengan data pabrikan (prior) atau prioritaskan pemantauan kondisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan hanya 4 catatan kerusakan, sangat sulit membedakan $\beta = 1,5$ dari $\beta = 3,0$ secara statistik. Menjadwalkan penggantian preventif agresif hanya dari 4 data tersebut berisiko tinggi memboroskan biaya. Latihan: bandingkan keputusan preventif pada $c_f/c_p = 5$ saat $\beta = 1,5$ vs. $\beta = 3,0$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan selang kepercayaan Bayesian lanjutan berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 dengan disiplin ketidakpastian data sebelum memasuki pemodelan gabungan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil regresi dari 3 titik data sebagai kebenaran mutlak untuk menentukan kebijakan pabrik bernilai miliaran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Gabungan Penggantian, Overhaul Terjadwal, dan Servis Berkala</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan pemeliharaan rutin (servis berkala), overhaul besar (peremajaan sebagian), dan penggantian total unit ke dalam satu kebijakan berlapis yang mendekati praktik industri berat.</p>
  <details>
  <summary><h3>A. Kebijakan Dua Tingkat: Servis Rutin dan Penggantian Total</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan sistem yang mengalami servis ringan setiap interval pendek $\tau$ dan penggantian penuh setiap kelipatan $k\tau = T$. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan sistem yang mengalami servis ringan setiap interval pendek $\tau$ dan penggantian penuh setiap kelipatan $k\tau = T$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Menghitung jumlah servis ringan sebanyak $(k-1)$ kali sebelum penggantian penuh pada siklus ke-$k$. Menyatakan pengaruh servis rutin dalam menekan laju kegagalan $r(t)$ atau memperpanjang parameter skala $\eta$. Merumuskan fungsi tujuan total biaya per satuan waktu $C(\tau, k)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval servis $\tau$, jumlah sub-siklus $k \in \mathbb{Z}^+$, biaya servis $c_s$, biaya penggantian total $c_p$, biaya perbaikan gagal $c_f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi dua dimensi: (1) tetapkan kandidat pasangan $(\tau, k)$; (2) hitung biaya servis $(k-1)c_s$, biaya penggantian $c_p$, dan ekspektasi kerusakan selama $k\tau$; (3) bagi dengan $k\tau$ dan pilih minimumnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin diesel menjalani servis ganti oli dan filter setiap $\tau = 500$ jam ($c_s=2$ juta) dan overhaul penuh setiap $k=10$ kali servis ($T=5.000$ jam, $c_p=60$ juta). Mengubah $k$ dari 10 menjadi 12 tanpa menaikkan $\tau$ akan diuji terhadap kenaikan ekspektasi gangguan antara jam 5.000-6.000. Latihan: tuliskan ekspresi biaya siklus untuk $(\tau, k)$ dengan perbaikan minimal.</p>
  <h4>Batas Cakupan</h4><p>Hanya memodelkan pengaruh diskret servis terhadap parameter biaya/intensitas tanpa simulasi fisik pelumasan.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep perbaikan minimal Bab 9 dan tabel grid Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menghitung biaya servis pada titik ke-$k$ padahal di titik tersebut unit langsung diganti penuh atau di-overhaul total.</p>
  </details>
  <details>
  <summary><h3>B. Model Overhaul Tak Sempurna (Imperfect Maintenance)</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan overhaul besar yang menurunkan umur efektif mesin sebesar faktor peremajaan $\theta \in (0, 1)$, namun tidak sepenuhnya seperti baru. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memodelkan overhaul besar yang menurunkan umur efektif mesin sebesar faktor peremajaan $\theta \in (0, 1)$, namun tidak sepenuhnya seperti baru. [S1]</p>
  <h4>Poin bahasan</h4><p>Membandingkan perbaikan sempurna ($\theta = 1$, age=0), perbaikan minimal ($\theta = 0$, age tetap), dan perbaikan tak sempurna ($0 \lt \theta \lt 1$). Menulis perkembangan umur virtual setelah overhaul ke-$j$: $v_j = (1-\theta) T + (1-\theta) v_{j-1}$. Menunjukkan bagaimana umur efektif makin cepat menua setelah beberapa kali overhaul sehingga penggantian unit baru akhirnya tak terhindarkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor peremajaan $\theta \in [0, 1]$, umur virtual $v_j$, biaya overhaul $c_{\text{ov}} \lt c_p$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pelacakan umur virtual: (1) tetapkan $v_0 = 0$; (2) setelah setiap siklus $T$ yang diikuti overhaul, hitung $v_j = (1-\theta)(v_{j-1} + T)$; (3) hitung ekspektasi kerusakan siklus ke-$j$ dari $H(v_{j-1}+T) - H(v_{j-1})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\theta = 0,8$ (overhaul memulihkan 80% keausan) dan siklus $T = 1.000$ jam: setelah overhaul ke-1, umur virtual menjadi $v_1 = 0,2(1.000) = 200$ jam; setelah overhaul ke-2, $v_2 = 0,2(1.200) = 240$ jam. Kerusakan di siklus ke-2 dan ke-3 sedikit lebih tinggi daripada siklus ke-1. Latihan: hitung $v_1, v_2, v_3$ bila $\theta = 0,6$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan model Kijima tipe I sederhana sebagai ilustrasi peremajaan parsial.</p>
  <h4>Keterkaitan</h4><p>Memperluas konsep peremajaan parsial Subbab 9D menjadi perhitungan eksplisit.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin yang sudah di-overhaul 4 kali memiliki keandalan dan biaya yang sama persis dengan unit baru beli.</p>
  </details>
  <details>
  <summary><h3>C. Keputusan Optimal: Overhaul Sekali Lagi vs. Ganti Unit Baru</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas jumlah overhaul maksimum $m^*$ sebelum membeli mesin baru lebih menguntungkan daripada terus melakukan overhaul. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas jumlah overhaul maksimum $m^*$ sebelum membeli mesin baru lebih menguntungkan daripada terus melakukan overhaul. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Membandingkan biaya marjinal per satuan waktu siklus ke-$(m+1)$ (setelah overhaul) terhadap biaya rata-rata unit baru $C_{\text{baru}}^*$. Memperlihatkan hubungan langsung antara kriteria ini dan uji Defender-Challenger Bab 3D. Memasukkan nilai sisa saat unit akhirnya dijual/dipensiunkan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah overhaul $m$, biaya siklus pasca-overhaul $C_{\text{ov}}(m+1)$, tolok ukur unit baru $C_{\text{baru}}^*$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keputusan: (1) hitung $C_{\text{ov}}(1), C_{\text{ov}}(2), \dots$ dengan umur virtual meningkat; (2) hentikan overhaul dan jadwalkan penggantian unit baru tepat ketika biaya marjinal siklus berikutnya melampaui $C_{\text{baru}}^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Overhaul pertama kompresor seharga $40\%$ harga baru memulihkan efisiensi dengan baik ($\theta=0,85$), tetapi overhaul ketiga hanya memberi $\theta=0,5$ akibat keausan rangka utama sehingga biaya per jamnya melebihi membeli unit baru. Latihan: susun tabel keputusan 4 siklus untuk menentukan $m^*$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aspek pembiayaan pinjaman pembelian unit baru.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan umur virtual Subbab 18B ke aturan keputusan ekonomis Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Terus menyetujui proposal overhaul karena biayanya selalu tampak lebih kecil dari harga beli baru tanpa menghitung pendeknya durasi aman pasca-overhaul.</p>
  </details>
  <details>
  <summary><h3>D. Koordinasi Jendela Servis (Opportunistic Maintenance)</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan berhentinya mesin karena kerusakan satu komponen untuk sekaligus melakukan servis preventif pada komponen lain yang hampir jatuh tempo. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan berhentinya mesin karena kerusakan satu komponen untuk sekaligus melakukan servis preventif pada komponen lain yang hampir jatuh tempo. [S1]</p>
  <h4>Poin bahasan</h4><p>Mendefinisikan ambang usia oportunistik $t_o \lt T^*$ untuk komponen pendamping. Menghitung penghematan biaya setup bersama $K_{\text{setup}}$ ketika dua tugas digabung dalam satu kali henti pabrik. Menyeimbangkan sisa umur yang dikorbankan terhadap penghematan biaya pembongkaran ulang.</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang usia oportunistik $t_o$, ambang penggantian wajib $T^*$, penghematan setup bersama $K_{\text{setup}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan operasional dua komponen: (1) jika Komponen 1 rusak dan usia Komponen 2 memenuhi $a_2 \ge t_o$, ganti keduanya sekaligus; (2) jika $a_2 \lt t_o$, ganti Komponen 1 saja.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat poros pompa harus dibongkar karena bantalan depan macet, jika usia segel mekanis sudah mencapai $85\%$ dari interval gantinya, mengganti segel saat itu juga menghemat biaya bongkar ulang berjuta-juta rupiah dibanding membongkar lagi sebulan kemudian. Latihan: jelaskan kasus batas ketika $t_o = T^*$ dan $t_o = 0$.</p>
  <h4>Batas Cakupan</h4><p>Dibahas sebagai aturan kebijakan praktis dua komponen tanpa derivasi pemrograman dinamis kontinu.</p>
  <h4>Keterkaitan</h4><p>Melengkapi strategi penggantian kelompok Bab 10 untuk aset multi-komponen.</p>
  <h4>Kesalahan umum</h4><p>Memasang kembali suku cadang aus yang hampir jatuh tempo saat mesin sudah terlanjur dibongkar demi mengejar jadwal cepat.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi Jadwal Pemeliharaan dengan Kebutuhan Suku Cadang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun antarmuka perencanaan antara jadwal penggantian terencana Buku 36 dengan tingkat persediaan suku cadang yang diatur oleh Buku 35. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun antarmuka perencanaan antara jadwal penggantian terencana Buku 36 dengan tingkat persediaan suku cadang yang diatur oleh Buku 35. [S3]</p>
  <h4>Poin bahasan</h4><p>Membedakan permintaan deterministik (berasal dari jadwal blok/usia/overhaul) dari permintaan acak (berasal dari perbaikan gagal). Menghitung kebutuhan suku cadang terencana menggunakan $N_0$ (kelompok) atau jadwal $T^*$ tanpa perlu menumpuk stok pengaman berlebih. Mencegah double-buffering antara jadwal preventif terlalu pendek dan stok pengaman berlebihan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebutuhan terencana $D_{\text{plan}}(t)$, rata-rata kebutuhan acak $D_{\text{acak}} = \lambda_{\text{eff}} L_t$ selama lead time $L_t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur koordinasi: (1) kirim jadwal blok/overhaul ke bagian gudang lebih awal sebesar minimal lead time $L_t$ (just-in-time); (2) gunakan model inventori Buku 35 murni untuk kebutuhan gagal mendadak (stok pengaman).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika penggantian blok 1.000 lampu dilakukan setahun sekali dengan lead time pengadaan 3 minggu, gudang cukup memesan 1.000 lampu 4 minggu sebelumnya tanpa perlu menyimpannya selama 12 bulan di rak. Latihan: pisahkan kebutuhan stok terencana vs. pengaman untuk kasus penggantian segel pompa.</p>
  <h4>Batas Cakupan</h4><p>Hanya menetapkan batas antarmuka; perhitungan titik pesan ulang $(s, S)$ dan EOQ tetap berada di Buku 35.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 36 kembali ke Buku 35 di akhir Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan lonjakan penarikan suku cadang untuk penggantian kelompok tahunan ke dalam perhitungan rata-rata permintaan acak stok pengaman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Kajian Kasus Penggantian dan Pemeliharaan Kompresor Pabrik</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menyajikan satu kajian kasus terpadu dari hulu ke hilir pada stasiun kompresor udara pabrik manufaktur: pembersihan data, estimasi parameter, evaluasi kebijakan deterministik dan stokastik, analisis sensitivitas, hingga rekomendasi manajemen.</p>
  <details>
  <summary><h3>A. Deskripsi Operasional dan Inventarisasi Data Stasiun Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konteks teknis, pola operasi, komponen biaya relevan, serta keterbatasan data pada studi kasus kompresor udara utama 150 kW. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan konteks teknis, pola operasi, komponen biaya relevan, serta keterbatasan data pada studi kasus kompresor udara utama 150 kW. [S3]</p>
  <h4>Poin bahasan</h4><p>Merinci operasi pabrik 24 jam/hari (sekitar $8.000$ jam jalan efektif/tahun) dengan beban tinggi. Mengidentifikasi biaya beli unit baru $P = 900.000.000$ rupiah, biaya overhaul penuh $c_{\text{ov}} = 120.000.000$ rupiah, biaya perbaikan minimal katup/segel $c_m = 25.000.000$ rupiah, dan penalti henti produksi $d = 15.000.000$ rupiah/jam. Menyusun tabel nilai pasar sisa $S_k$ dan riwayat biaya listrik serta perawatan tahunan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas 150 kW, utilisasi $8.000$ jam/tahun, suku bunga riil $i = 10\%$, harga baru $P$, biaya $c_{\text{ov}}, c_m, d$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah inisialisasi kasus: (1) pastikan semua biaya dinyatakan dalam rupiah konstan (riil) tahun dasar; (2) pisahkan biaya listrik dari biaya pemeliharaan mekanis; (3) identifikasi apakah unit memiliki cadangan terpasang atau berdiri tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompresor lama sudah beroperasi selama 5 tahun ($40.000$ jam) dengan nilai pasar saat ini $S_0^D = 250$ juta rupiah dan proyeksi konsumsi listrik $35$ juta/tahun lebih boros dibanding unit baru. Latihan: identifikasi tiga biaya yang tidak relevan (sunk cost) dari berkas histori pembelian awal.</p>
  <h4>Batas Cakupan</h4><p>Angka kasus bersifat ilustratif terkalibrasi secara teknis untuk keperluan pembelajaran pemodelan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan langkah definisi masalah Bab 1D dan penyiapan data Bab 17D.</p>
  <h4>Kesalahan umum</h4><p>Melupakan selisih biaya energi listrik tahunan saat membandingkan kompresor lama dan kompresor generasi baru.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Parameter Kegagalan Katup dan Segel dari Data Tersensor</h3></summary>
  <p><strong>Catatan:</strong> Mengolah catatan kerusakan katup kompresor (data gagal dan tersensor) untuk memperoleh estimasi $(\hat{\beta}, \hat{\eta})$ sebagai input model perbaikan minimal dan usia. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengolah catatan kerusakan katup kompresor (data gagal dan tersensor) untuk memperoleh estimasi $(\hat{\beta}, \hat{\eta})$ sebagai input model perbaikan minimal dan usia. [S1]</p>
  <h4>Poin bahasan</h4><p>Memetakan catatan jam jalan antara gangguan untuk 12 kejadian (8 gagal, 4 tersensor). Menghitung estimasi Kaplan-Meier dan memverifikasi kecocokan distribusi Weibull. Menyimpulkan apakah mekanisme kerusakan bersifat IFR kuat sehingga layak dijadwalkan preventif.</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter terestimasi ilustrasi: $\hat{\beta} = 2,4$ dan $\hat{\eta} = 6.000$ jam jalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) susun data $(t_i, \delta_i)$; (2) estimasi $\hat{\beta}$ dan $\hat{\eta}$ memakai metode Bab 17C; (3) hitung $MTTF = 6.000\,\Gamma(1+1/2,4) \approx 5.318$ jam.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\hat{\beta} = 2,4 \gt 1$, laju kegagalan meningkat jelas terhadap jam jalan sehingga kebijakan reaktif murni tidak optimal dan perbaikan/penggantian preventif terjadwal sangat menjanjikan. Latihan: hitung laju kegagalan $r(t)$ pada $t = 2.000$, $4.000$, dan $6.000$ jam.</p>
  <h4>Batas Cakupan</h4><p>Parameter $\hat{\beta}, \hat{\eta}$ diperlakukan sebagai masukan tetap pada tahap optimasi Subbab 19C dan diuji sensitivitasnya di Subbab 19E.</p>
  <h4>Keterkaitan</h4><p>Menerapkan langsung metodologi Bab 17B-17C pada studi kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencampur catatan kegagalan akibat pemadaman listrik eksternal dengan kegagalan aus internal katup kompresor.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi Kebijakan Penggantian Preventif dan Perbaikan Minimal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung interval overhaul/penggantian optimal $T^*$ memakai model perbaikan minimal Weibull (Bab 9) dan membandingkannya terhadap kebijakan penggantian usia (Bab 6). [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung interval overhaul/penggantian optimal $T^*$ memakai model perbaikan minimal Weibull (Bab 9) dan membandingkannya terhadap kebijakan penggantian usia (Bab 6). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Menerapkan rumus tertutup Weibull perbaikan minimal dengan $c_p = c_{\text{ov}} = 120$ juta dan $c_m = 25$ juta (ditambah dampak henti produksi bila mendadak). Menghitung biaya per jam dan total biaya tahunan pada $8.000$ jam/tahun. Membandingkan efisiensi antara menunggu rusak, age replacement, dan perbaikan minimal periodik.</p>
  <h4>Definisi &amp; notasi</h4><p>Interval optimal perbaikan minimal $T^* = \eta\left(\frac{c_p}{(\beta-1)c_m}\right)^{1/\beta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung rasio biaya $c_p / ((\beta-1)c_m) = 120 / (1,4 \cdot 25) = 3,4286$; (2) hitung $T^* = 6.000 (3,4286)^{1/2,4} \approx 6.000(1,6710) \approx 10.026$ jam (dibulatkan ke $10.000$ jam agar pas dengan jadwal shutdown tahunan); (3) hitung biaya minimum $C_{\text{min}}(T^*) = \frac{2,4(120)}{1,4(10.026)} \approx 20.519$ rupiah/jam ($164,1$ juta/tahun).</p>
  <h4>Contoh &amp; latihan</h4><p>Catatan verifikasi penting: jika setiap gangguan katup mendadak memicu henti produksi 2 jam ($d = 15$ juta/jam), maka biaya riil $c_m$ naik dari $25$ juta menjadi $25 + 30 = 55$ juta rupiah. Akibatnya $T^*$ turun drastis menjadi $6.000(120/(1,4 \cdot 55))^{1/2,4} \approx 7.218$ jam (~11 bulan)! Latihan: hitung kenaikan biaya per tahun akibat mengabaikan biaya henti produksi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Asumsi biaya perbaikan minimal tidak melonjak selama siklus $T^*$.</p>
  <h4>Keterkaitan</h4><p>Menyatukan rumus Bab 6, Bab 8C, dan Bab 9B-9C.</p>
  <h4>Kesalahan umum</h4><p>Melaksanakan overhaul tepat pada $10.000$ jam tanpa memasukkan biaya henti produksi ke dalam $c_m$ sehingga frekuensi gangguan di antara jadwal masih terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Analisis Defender-Challenger untuk Penggantian Total Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah kompresor lama berumur 5 tahun masih layak di-overhaul atau harus segera diganti dengan kompresor baru yang lebih hemat energi. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah kompresor lama berumur 5 tahun masih layak di-overhaul atau harus segera diganti dengan kompresor baru yang lebih hemat energi. [S3]</p>
  <h4>Poin bahasan</h4><p>Menghitung $EAC^*_C$ unit kompresor baru ($P = 900$ juta, $i = 10\%$, umur ekonomis 8 tahun). Menghitung biaya marjinal mempertahankan kompresor lama 1 tahun lagi ($MC_1^D = S_0^D(1+i) - S_1^D + M_1^D + \Delta E$). Mengambil keputusan tegas antara 'Pertahankan + Overhaul' versus 'Ganti Baru Sekarang'.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai pasar awal $S_0^D = 250$ juta, akhir tahun $S_1^D = 180$ juta, biaya perawatan tahun depan $M_1^D = 140$ juta, penalti listrik tambahan $\Delta E = 35$ juta/tahun.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keputusan: (1) hitung $MC_1^D = 250(1,1) - 180 + 140 + 35 = 270$ juta/tahun; (2) bandingkan terhadap $EAC^*_C$ unit baru (misalnya $245$ juta/tahun pada proyeksi hemat energi); (3) simpulkan penggantian segera karena $MC_1^D \gt EAC^*_C$.</p>
  <h4>Contoh &amp; latihan</h4><p>Keputusan mengganti unit lama menghemat sekitar $25$ juta rupiah pada tahun pertama saja, dan selisihnya akan semakin melebar pada tahun ke-6 dan ke-7 ketika biaya perawatan unit lama terus menanjak. Latihan: berapa nilai maksimum $S_0^D$ agar menahan unit lama satu tahun lagi menjadi setara dengan beli baru?</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan keterbatasan ruang instalasi atau downtime pergantian fisik selama 3 hari (harus ditambahkan jika dilakukan di luar libur pabrik).</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan aturan Defender-Challenger Bab 3D dan Tabel Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan $MC_1^D$ tanpa memasukkan biaya tambahan listrik $\Delta E = 35$ juta sehingga salah menyimpulkan unit lama masih sedikit lebih murah.</p>
  </details>
  <details>
  <summary><h3>E. Analisis Sensitivitas dan Uji Ketahanan Rekomendasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kekokohan (robustness) rekomendasi interval overhaul $T^* \approx 7.218$ jam dan keputusan ganti unit baru terhadap variasi suku bunga, harga listrik, serta ketidakpastian $\hat{\beta}$. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji kekokohan (robustness) rekomendasi interval overhaul $T^* \approx 7.218$ jam dan keputusan ganti unit baru terhadap variasi suku bunga, harga listrik, serta ketidakpastian $\hat{\beta}$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Menyusun matriks sensitivitas dua arah $(\hat{\beta} \in \{1,8; 2,4; 3,0\})$ versus biaya henti produksi $(d \in \{0; 15; 30\}$ juta/jam). Menguji keputusan ganti unit baru pada suku bunga $i = 8\%, 10\%, 14\%$. Menentukan zona keputusan aman yang tetap hemat di berbagai skenario.</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang uji parameter $\beta, d, i$; selisih biaya terhadap skenario dasar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah audit ketahanan: (1) hitung ulang $T^*$ dan $MC_1^D - EAC^*_C$ di setiap sel matriks; (2) identifikasi skenario terburuk tempat keputusan berbalik arah; (3) dokumentasikan pemicu pemantauan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suku bunga sangat tinggi ($i = 14\%$), beban modal kompresor baru naik sehingga selisih $MC_1^D - EAC^*_C$ menyempit mendekati titik impas; di sinilah nilai negosiasi harga beli atau opsi sewa/leasing (Bab 16E) menjadi relevan. Latihan: buat matriks $3 \times 3$ untuk $T^*$ perbaikan minimal pada variasi $\beta$ dan $d$.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas deterministik terstruktur; simulasi acak simultan mengacu ke Buku 34.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan matriks Bab 12E pada kasus akhir.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyajikan satu angka tunggal tanpa menunjukkan syarat asumsi mana yang dapat membalikkan rekomendasi manajemen.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan Eksekutif, Rencana Implementasi, dan Evaluasi KPI</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta jalan implementasi 12 bulan bagi manajemen pabrik: transisi unit, penjadwalan ulang shutdown, penyelarasan stok suku cadang, dan pemantauan KPI. [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun peta jalan implementasi 12 bulan bagi manajemen pabrik: transisi unit, penjadwalan ulang shutdown, penyelarasan stok suku cadang, dan pemantauan KPI. [S3]</p>
  <h4>Poin bahasan</h4><p>Merangkum rekomendasi keputusan ganda: (a) ganti kompresor lama pada jendela libur produksi; (b) terapkan jadwal servis katup terukur dengan pemantauan getaran tambahan. Menyelaraskan pemesanan paket suku cadang overhaul dengan gudang (Buku 35). Menetapkan KPI kuartalan: ketersediaan kompresor, biaya/jam jalan, dan pembaruan ulang data $\hat{\beta}, \hat{\eta}$ setelah 12 bulan.</p>
  <h4>Definisi &amp; notasi</h4><p>KPI target: $PA \ge 98\%$, deviasi anggaran $\le \pm 10\%$, pengurangan downtime tak terencana.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah serah terima: (1) tetapkan penanggung jawab produksi, pemeliharaan, dan gudang; (2) jadwalkan tinjauan parameter pasca 1 siklus penuh ($8.000$ jam); (3) perbarui model bila harga listrik atau suku bunga berubah drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Format rekomendasi satu halaman memuat total belanja modal bersih, penghematan tahunan terproyeksi, titik impas waktu, risiko utama, dan jadwal eksekusi per kuartal. Latihan: tulis ringkasan eksekutif maksimal 150 kata dari hasil Subbab 19C-19E.</p>
  <h4>Batas Cakupan</h4><p>Menutup Buku 36; tahap selanjutnya pada peta bidang Matematika Terapan berpindah ke Rumpun 06 (Analisis Keputusan dan Permainan, dimulai dari Buku 37).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Buku 36 dan Rumpun 05 secara menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Menutup kajian kasus di tabel angka tanpa menerjemahkannya ke rencana kerja, pemilik proses, dan tanggal evaluasi ulang.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini terverifikasi dan dirujuk dengan penanda <code>[S1]</code> hingga <code>[S3]</code> pada subbab terkait.</p>
<ul>
<li><strong>[S1]</strong> Barlow, R. E., &amp; Proschan, F. (1996). <em>Mathematical Theory of Reliability</em>. Classics in Applied Mathematics, Vol. 17. Society for Industrial and Applied Mathematics (SIAM). ISBN <code>978-0-89871-369-5</code>. DOI: https://doi.org/10.1137/1.9781611971194. URL: https://epubs.siam.org/doi/book/10.1137/1.9781611971194</li>
<li><strong>[S2]</strong> Ross, S. M. (2019). <em>Introduction to Probability Models</em> (ed. ke-12). Academic Press / Elsevier. ISBN <code>978-0-12-814346-9</code>. URL: https://shop.elsevier.com/books/introduction-to-probability-models/ross/978-0-12-814346-9</li>
<li><strong>[S3]</strong> Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (ed. ke-11). McGraw-Hill Education. ISBN <code>978-1-259-87299-0</code>. URL: https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf</li>
</ul>
</details>

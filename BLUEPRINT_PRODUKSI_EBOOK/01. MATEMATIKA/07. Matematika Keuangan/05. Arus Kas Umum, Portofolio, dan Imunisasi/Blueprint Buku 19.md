<h1>NPV, IRR, dan Anggaran Modal</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 07. Matematika Keuangan | Rumpun 05. Arus Kas Umum, Portofolio, dan Imunisasi | Buku 19</p>

<h2>Daftar Bab Buku 19</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas penilaian proyek investasi dan anggaran modal: nilai sekarang bersih (NPV), tingkat pengembalian internal (IRR), konflik NPV terhadap IRR dan titik potong (<em>crossover rate</em>), masa pengembalian (PB/DPB), indeks profitabilitas (PI), tabel arus kas proyek, penjatahan modal terbatas (<em>capital rationing</em>), konsistensi inflasi Fisher, pengantar MIRR, serta kajian kasus ekspansi usaha. Arus kas umum dan persamaan nilai dasar menjadi milik Buku 09; pengukuran return portofolio (<em>money-weighted</em> vs <em>time-weighted</em>) menjadi milik Buku 20; teori portofolio dan CAPM menjadi milik Buku 21; imunisasi dan pencocokan arus kas menjadi milik Buku 24.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6. Ch. 5 (§5.1.1 <em>IRR</em>, §5.1.2 <em>Uniqueness of IRR</em>, §5.1.3 <em>Project Evaluation Using NPV</em>).</li>
  <li><strong>[S2]</strong> Brealey, R. A., Myers, S. C., &amp; Allen, F. (2017). <em>Principles of Corporate Finance</em> (12th ed., Ch. 5–6). McGraw-Hill. (<em>NPV Rule, IRR, Payback, Profitability Index, Capital Rationing</em>).</li>
  <li><strong>[S3]</strong> Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed.). McGraw-Hill. Ch. 5 (<em>Yield Rates &amp; Reinvestment</em>).</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan nilai sekarang bersih</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun intuisi ekonomi nilai sekarang bersih (Net Present Value, NPV) sebagai selisih antara nilai kini manfaat masa depan dan biaya investasi awal.</p>

  <details>
  <summary><h3>A. Pengertian nilai sekarang bersih</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penambahan kekayaan riil dari sekadar selisih arus kas nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan NPV dan menjelaskan mengapa NPV mengukur penciptaan nilai di atas biaya peluang modal.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi NPV; biaya peluang modal $r$; perbandingan proyek dengan pasar modal setara risiko. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV = -CF_0 + \sum_{t=1}^{n} \frac{CF_t}{(1+r)^t}$, dengan $CF_0 \gt  0$ adalah pengeluaran awal dan $r$ adalah biaya modal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan seluruh arus kas relevan $CF_t$, tetapkan biaya modal $r$, diskontokan tiap arus ke $t=0$, lalu kurangkan $CF_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investasi Rp100.000.000 menghasilkan Rp40jt, Rp45jt, dan Rp50jt pada $t=1..3$ dengan $r=10\%$, menghasilkan $NPV = Rp11.119.459$. Latihan: Hitung NPV bila biaya awal naik menjadi Rp115.000.000.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulang dasar persamaan nilai arus kas umum (milik Buku 09).</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan fondasi arus kas Buku 09; diterapkan ke langkah hitung di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan arus kas nominal tanpa mendiskontokannya dengan $r$.</p>
  </details>

  <details>
  <summary><h3>B. Arus kas relevan dan inkremental</h3></summary>
  <p><strong>Catatan:</strong> Memilah arus kas yang benar-benar berubah akibat keputusan proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan biaya peluang dan mengabaikan biaya tertanam (<em>sunk cost</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Arus inkremental (<em>with vs without</em>); perlakuan <em>sunk cost</em>, kanibalisasi produk, dan modal kerja bersih. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_t^{\text{proyek}} = CF_t^{\text{dengan proyek}} - CF_t^{\text{tanpa proyek}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah suatu arus kas tetap terjadi bila proyek ditolak; bila ya, keluarkan dari perhitungan NPV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Riset pasar Rp50.000.000 yang sudah dibayar bulan lalu adalah <em>sunk cost</em> dan tidak dimasukkan ke $CF_0$. Latihan: Tentukan apakah sewa gudang milik sendiri yang bisa disewakan ke pihak lain termasuk biaya peluang.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian pajak korporasi lanjutan berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi syarat masukan bagi Bab 2; dicek kembali pada Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya studi kelayakan historis ke dalam pengeluaran awal proyek.</p>
  </details>

  <details>
  <summary><h3>C. Biaya peluang modal sebagai laju diskonto</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tingkat diskonto $r$ dengan imbal hasil alternatif berisiko sepadan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa $r$ naik untuk proyek yang lebih berisiko.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan risiko dan biaya modal; pengaruh kenaikan $r$ terhadap penurunan NPV. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $CF_t \ge 0$ untuk $t \ge 1$, maka $\frac{\partial NPV}{\partial r} \lt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan $r$ berdasarkan alternatif investasi setara risiko sebelum menghitung PV manfaat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek yang sama pada $r=10\%$ bernilai positif, tetapi jika risiko tinggi menuntut $r=18\%$, NPV turun di bawah nol. Latihan: Jelaskan arah perubahan NPV bila suku bunga pasar turun 2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan rumus CAPM dan Beta dibahas terpisah di Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi komponen input Bab 1.A–B; diteruskan ke Subbab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bunga deposito bebas risiko untuk menilai proyek bisnis berisiko tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Menandai garis waktu proyek investasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun diagram arus kas proyek dengan jelas sebelum perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar timeline $t=0$ hingga $t=n$ beserta arus keluar, arus masuk, dan nilai sisa.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi tanda panah proyek; penempatan nilai sisa aset di $t=n$ dan pelepasan modal kerja. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total arus tahun akhir: $CF_n = CF_n^{\text{operasi}} + \text{Nilai Sisa} + \text{Pengembalian Modal Kerja}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis waktu dari $0$ ke $n$, beri tanda negatif untuk investasi awal dan positif untuk arus operasi bersih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A, $t=0$: -Rp100jt; $t=1$: +Rp40jt; $t=2$: +Rp45jt; $t=3$: +Rp50jt; label $r=10\%$. Latihan: Tambahkan nilai sisa Rp10jt di $t=3$ dan gambar ulang diagramnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyusutan akuntansi non-kas secara mendalam (milik Buku 13).</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan input Bab 1.A–C; ditutup pada Subbab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kembali pengembalian modal kerja di akhir umur proyek.</p>
  </details>

  <details>
  <summary><h3>E. Sifat aditivitas nilai NPV</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa NPV dua proyek independen dapat langsung dijumlahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan sifat $NPV(X+Y) = NPV(X) + NPV(Y)$ untuk menggabungkan lini bisnis.</p>
  <h4>Poin bahasan</h4>
  <p>Keunggulan aditivitas NPV dibanding rasio seperti IRR atau PI. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV(P_1 \cup P_2) = NPV(P_1) + NPV(P_2)$ untuk proyek independen.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung NPV masing-masing proyek secara terpisah lalu jumlahkan langsung untuk memperoleh NPV gabungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek P1 ($NPV = +$Rp15jt) dan Proyek P2 ($NPV = +$Rp8jt) menghasilkan nilai gabungan Rp23jt. Latihan: Mengapa proyek merugi ($NPV = -$Rp4jt) tidak boleh digabung hanya karena totalnya masih positif?</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek dengan sinergi saling memengaruhi tidak lagi bersifat aditif murni.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1; langsung mendasari Bab 2 tentang perhitungan NPV lengkap.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira IRR gabungan adalah rata-rata atau jumlah dari IRR dua proyek.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Menghitung nilai sekarang bersih</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan langkah hitung NPV secara presisi dari arus kas diskret, pemeriksaan profil NPV terhadap berbagai laju diskonto, hingga nilai sisa.</p>

  <details>
  <summary><h3>A. Langkah hitung NPV bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan tabel faktor diskonto untuk menjumlahkan PV seluruh arus kas proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung NPV proyek 3–5 tahun secara manual dengan presisi rupiah terdekat.</p>
  <h4>Poin bahasan</h4>
  <p>Penggunaan faktor $v^t = (1+r)^{-t}$ minimal 6 desimal; akumulasi kolom PV. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV = \sum_{t=0}^{n} CF_t (1+r)^{-t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>1) Hitung $v^t$ untuk tiap tahun. 2) Kalikan dengan $CF_t$. 3) Jumlahkan seluruh baris termasuk $CF_0$ negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek A ($r=10\%$): PV1 = Rp36.363.636, PV2 = Rp37.190.083, PV3 = Rp37.565.740, dikurangi Rp100.000.000 = Rp11.119.459. Latihan: Hitung ulang Proyek A pada $r=12\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggunaan VBA atau simulasi Monte Carlo.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1; diperluas ke profil sensitivitas di Subbab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan faktor diskonto ke 2 desimal sehingga galat NPV membesar.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun profil NPV terhadap suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Melihat perubahan NPV ketika biaya modal bergeser dari 0% hingga 30%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat kurva/tabel $NPV(r)$ dan menemukan titik potong sumbu mendatar.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel pasangan $(r, NPV(r))$; makna $NPV(0) = \sum CF_t$ sebagai batas atas nominal. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kurva $NPV(r)$ menurun kontinu dari $NPV(0) = \sum CF_t$ menuju $CF_0$ saat $r \to \infty$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi NPV pada 4–5 titik bunga ($0\%, 5\%, 10\%, 15\%, 20\%$) lalu tandai perubahan tanda positif ke negatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A: $NPV(0\%) =$ Rp35.000.000, $NPV(10\%) = Rp11.119.459$, $NPV(20\%) = Rp-6.481.481$. Latihan: Tentukan antara selang 5% mana NPV berubah tanda.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemecahan akar eksak titik potong dibahas khusus pada Bab 5 (IRR).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkaya hasil tunggal Subbab 2.A; dipakai di Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar profil NPV sebagai garis lurus padahal sebenarnya melengkung cembung.</p>
  </details>

  <details>
  <summary><h3>C. Arus kas nilai sisa dan modal kerja</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan pemulihan aset tetap dan modal kerja pada akhir umur ekonomis proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menambahkan nilai sisa bersih (<em>salvage value</em>) tepat pada tahun terminasi $t=n$.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan arus operasi vs arus terminasi; dampak nilai sisa terhadap NPV proyek beraset mahal. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PV_{\text{terminasi}} = (S_n + WC_n)(1+r)^{-n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat arus operasi tahun ke-$n$, tambahkan nilai sisa bersih dan pengembalian modal kerja, baru diskontokan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila Proyek A di $t=3$ memiliki nilai sisa Rp12.000.000, maka NPV bertambah Rp12jt$/1{,}1^3 = $ Rp9.015.778. Latihan: Hitung NPV baru Proyek A jika modal kerja Rp15jt ditanam di $t=0$ dan kembali penuh di $t=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlakuan pajak keuntungan penjualan aset diabaikan pada model dasar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindari penghilangan arus akhir; dicek pada Subbab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mendiskontokan nilai sisa sehingga menambahkannya secara nominal ke NPV.</p>
  </details>

  <details>
  <summary><h3>D. Proyek dengan pengeluaran bertahap</h3></summary>
  <p><strong>Catatan:</strong> Menghitung NPV bila belanja modal tersebar pada $t=0$ dan $t=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiskontokan belanja investasi tahun ke-1 sebelum mengurangkannya dari PV arus masuk.</p>
  <h4>Poin bahasan</h4>
  <p>Investasi bertahap ($CF_0 \lt 0$ dan $CF_1 \lt 0$); pemisahan total PV biaya dan PV manfaat. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV = \sum_{CF_t \gt 0} CF_t v^t - \sum_{CF_t \lt 0} |CF_t| v^t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua arus investasi dengan tanda minus di masing-masing tahunnya lalu diskontokan serempak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investasi -Rp60jt ($t=0$) dan -Rp44jt ($t=1$) pada $r=10\%$ setara PV biaya Rp100jt. Latihan: Hitung NPV bila arus masuknya Rp60jt ($t=2$) dan Rp80jt ($t=3$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas opsi nyata (<em>real options</em>) untuk membatalkan tahap kedua.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan arus campuran ke kerangka NPV; divalidasi di Subbab 2.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan belanja $t=0$ dan $t=1$ tanpa mendiskonto belanja tahun ke-1.</p>
  </details>

  <details>
  <summary><h3>E. Verifikasi aritmetika NPV</h3></summary>
  <p><strong>Catatan:</strong> Mengecek ulang perhitungan NPV dengan metode saldo berjalan (<em>roll-forward</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan $FV_n = NPV \times (1+r)^n$ cocok dengan akumulasi langsung seluruh arus.</p>
  <h4>Poin bahasan</h4>
  <p>Uji silang <code>PV -> FV</code> pada tingkat bunga $r$ yang sama. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum_{t=0}^{n} CF_t (1+r)^{n-t} = NPV(r) \cdot (1+r)^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai akumulasi akhir proyek di $t=n$ lalu bagi dengan $(1+r)^n$ untuk mencocokkan NPV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Proyek A ($r=10\%$): $FV_3 = Rp14.800.000$, dibagi $1{,}1^3$ tepat kembali ke Rp11.119.459. Latihan: Verifikasi jawaban Subbab 2.C menggunakan uji silang ini.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti pemeriksaan asumsi estimasi arus kas.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; menjadi dasar kriteria keputusan di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira uji silang saldo hanya perlu dilakukan untuk pinjaman bank.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Kriteria keputusan nilai sekarang bersih</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan nilai NPV positif, nol, atau negatif ke aturan terima/tolak serta pemilihan proyek saling meniadakan (<em>mutually exclusive</em>).</p>

  <details>
  <summary><h3>A. Aturan terima atau tolak proyek independen</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan ambang batas objektif <code>NPV > 0</code> untuk menciptakan nilai pemegang saham.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil keputusan terima, netral, atau tolak beserta tafsir ekonominya.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kasus: $NPV \gt 0$ (terima), $NPV = 0$ (impas biaya modal), $NPV \lt 0$ (tolak). Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terima jika $NPV(r) \gt 0$; tolak jika $NPV(r) \lt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan NPV terhadap nol pada biaya modal $r$ yang sudah disesuaikan risiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Karena Proyek A memiliki $NPV = Rp11.119.459 \gt 0$ pada $r=10\%$, proyek layak diterima. Latihan: Apa arti ekonomi sebuah proyek dengan $NPV = 0$ tepat?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan kendala non-finansial (regulasi lingkungan, reputasi).</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan angka Bab 2; diperluas ke proyek saling meniadakan di Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menolak proyek ber-NPV $0$ dengan anggapan proyek tersebut tidak menghasilkan keuntungan sama sekali.</p>
  </details>

  <details>
  <summary><h3>B. Memilih proyek saling meniadakan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua alternatif yang hanya boleh dipilih salah satu (misal dua desain pabrik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih alternatif dengan NPV absolut tertinggi bila modal tidak dibatasi.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>mutually exclusive</em>; perbandingan NPV absolut dan arus kas selisih (<em>incremental</em>). Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih proyek $j^* = \arg\max_j NPV_j$ selama $NPV_{j^*} \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua alternatif dibandingkan pada umur sama atau gunakan pendekatan rantai ulang (<em>replacement chain</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek Kecil (Rp3.636.364) vs Proyek Besar (Rp13.636.364) pada $r=10\%$: pilih Proyek Besar karena menambah nilai Rp10.000.000 lebih banyak. Latihan: Kapan Proyek Kecil tetap tidak boleh dipilih meskipun persentase labanya lebih tinggi?</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus umur berbeda panjang dibahas ringkas di Subbab 3.C.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 3.A; menjadi landasan konflik skala Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih proyek dengan rasio pengembalian lebih besar alih-alih penambahan nilai rupiah terbesar.</p>
  </details>

  <details>
  <summary><h3>C. Proyek berumur tidak sama (EAA)</h3></summary>
  <p><strong>Catatan:</strong> Menyetarakan dua mesin dengan masa pakai berbeda memakai <em>Equivalent Annual Annuity</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung EAA untuk memilih mesin berumur 3 tahun versus 5 tahun secara adil.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $EAA = NPV / a_{\overline{n}|r}$; asumsi proyek dapat diperbarui (<em>repeatable</em>). Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$EAA = \dfrac{NPV \cdot r}{1 - (1+r)^{-n}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung NPV tiap mesin, bagi oleh faktor anuitas $a_{\overline{n}|r}$, lalu pilih EAA tertinggi (atau biaya tahunan terendah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin A (umur 3 thn, NPV Rp24jt, $r=10\%$) memberi $EAA = $ Rp9.650.755/thn; Mesin B (umur 5 thn, NPV Rp34jt) memberi $EAA = $ Rp8.969.115/thn $\implies$ pilih Mesin A. Latihan: Hitung ulang pada $r=12\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk proyek sekali jalan yang tidak bisa diulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Subbab 3.B; mengarah ke keputusan revisi di Subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan NPV 3 tahun langsung terhadap NPV 5 tahun tanpa menyamakan horizon.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir NPV minimum untuk margin pengaman</h3></summary>
  <p><strong>Catatan:</strong> Mengetahui seberapa jauh arus kas boleh turun sebelum NPV berubah menjadi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase penurunan maksimum arus masuk agar proyek tetap impas.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>margin of safety</em> pada PV arus masuk; rasio $NPV / PV_{\text{masuk}}$. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas penurunan arus masuk seragam $= \dfrac{NPV}{PV_{\text{masuk}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi NPV oleh total PV arus masuk untuk mengukur daya tahan proyek terhadap kesalahan proyeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek A memiliki $NPV = Rp11.119.459$ dan $PV_{\text{masuk}} = Rp111.119.459$, sehingga margin pengaman $\approx 10.01\%$. Latihan: Hitung ulang bila biaya modal naik ke 12%.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis skenario multi-variabel penuh berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi konteks risiko pada keputusan Subbab 3.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi NPV oleh investasi awal untuk menyatakan margin pengaman arus masuk.</p>
  </details>

  <details>
  <summary><h3>E. Mendokumentasikan keputusan NPV</h3></summary>
  <p><strong>Catatan:</strong> Menyusun memo keputusan investasi 1 paragraf berbasis angka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan keputusan, biaya modal $r$, nilai NPV, dan alasan utama dalam format ringkas.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen wajib: opsi terpilih, nilai NPV, asumsi $r$, dan catatan risiko utama. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Format baku: 'Pada biaya modal $r$, Proyek X dipilih dengan $NPV = \dots$ (margin pengaman $\dots\%$).'</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kesimpulan di kalimat pertama diikuti angka verifikasi utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Pada biaya modal 10%, Proyek A diterima dengan NPV Rp11.119.459 dan margin pengaman 10.01%.' Latihan: Tulis memo keputusan untuk perbandingan mesin Subbab 3.C.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup format presentasi direksi multi-slide.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3; membuka konsep IRR di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rekomendasi 'terima' tanpa menyebut tingkat biaya modal acuan $r$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Gagasan tingkat pengembalian internal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan tingkat pengembalian internal (Internal Rate of Return, IRR) sebagai tingkat diskonto yang membuat NPV tepat sama dengan nol.</p>

  <details>
  <summary><h3>A. Definisi matematis IRR</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan IRR sebagai akar persamaan <code>NPV(IRR) = 0</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaknai IRR sebagai laju pengembalian persentase majemuk per periode dari proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan definisi $CF_0 + \sum_{t=1}^{n} CF_t (1 + IRR)^{-t} = 0$; kaitan dengan profil NPV Bab 2.B. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV(IRR) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setel NPV ke nol dan pandang tingkat diskonto sebagai variabel yang dicari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A, $NPV(r) = 0$ tepat tercapai di $r = 15.9753\%$, sehingga $IRR = 15.98\%$. Latihan: Tulis persamaan IRR untuk proyek $(-50, +30, +30)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan <em>time-weighted</em> dan <em>money-weighted</em> return portofolio (milik Buku 20).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan profil NPV Bab 2.B; dihitung numerik di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira IRR adalah laba bersih dibagi investasi awal rata-rata per tahun.</p>
  </details>

  <details>
  <summary><h3>B. Aturan keputusan IRR</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan IRR proyek terhadap biaya peluang modal (<em>hurdle rate</em>) $r$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan aturan <code>IRR > r</code> untuk proyek investasi konvensional.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat proyek konvensional (arus negatif di awal, positif sesudahnya); perbedaan proyek pinjaman vs investasi. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk proyek investasi konvensional: terima jika $IRR \gt r$, tolak jika $IRR \lt r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda arus kas terlebih dahulu; pastikan ini proyek investasi (bukan penerimaan kas di depan) sebelum memakai aturan <code>IRR > r</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek A memiliki $IRR = 15.98\% \gt r = 10\%$ sehingga diterima. Latihan: Mengapa aturan dibalik menjadi <code>IRR < r</code> bila kita meminjam uang di $t=0$?</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus konflik dengan NPV dibahas khusus di Bab 6.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan NPV Bab 3; diperiksa keunikannya di Subbab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan <code>IRR > r</code> pada arus kas bertanda <code>(+100, -115)</code> yang sebenarnya adalah pinjaman.</p>
  </details>

  <details>
  <summary><h3>C. Keunikan IRR pada arus kas konvensional</h3></summary>
  <p><strong>Catatan:</strong> Menjamin hanya ada satu akar positif ketika tanda arus kas hanya berubah satu kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan aturan tanda Descartes untuk memeriksa potensi multi-IRR.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan tanda Descartes: jumlah akar positif maksimal sama dengan jumlah perubahan tanda $CF_t$. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1 perubahan tanda ($-, +, +, \dots, +$) $\implies$ paling banyak 1 IRR riil positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung berapa kali tanda urutan $CF_0, CF_1, \dots, CF_n$ berganti antara $+$ dan $-$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek A $(-100, +40, +45, +50)$ hanya berganti tanda sekali (antara $t=0$ dan $t=1$), sehingga IRR-nya tunggal. Latihan: Hitung perubahan tanda pada $(-100, +230, -132)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal aljabar aturan Descartes berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi pengaman teoritis sebelum menghitung IRR di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap setiap jadwal proyek selalu memiliki tepat satu nilai IRR.</p>
  </details>

  <details>
  <summary><h3>D. Asumsi implisit reinvestasi IRR</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti bahwa perhitungan IRR mengasumsikan arus kas antara diinvestasikan ulang sebesar IRR itu sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan asumsi reinvestasi NPV (pada biaya modal $r$) versus IRR (pada tingkat IRR).</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan realistisitas asumsi reinvestasi pada proyek ber-IRR sangat tinggi (misal 40%). Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada proyek berumur $n$, saldo akhir terimplikasi oleh IRR adalah $\sum CF_t (1+IRR)^{n-t} = CF_0 (1+IRR)^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah perusahaan benar-benar bisa menempatkan kembali arus kas tahunan pada tingkat sebesar IRR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek ber-IRR 45% terasa fantastis, padahal pasar hanya memberi peluang reinvestasi 12%. Latihan: Jelaskan mengapa NPV lebih konservatif dan realistis dibanding IRR.</p>
  <h4>Batas Cakupan</h4>
  <p>Rincian rumus MIRR disinggung singkat di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan perbandingan kritis NPV vs IRR di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perusahaan otomatis mencetak imbal hasil sebesar IRR atas uang yang sudah ditarik dari proyek.</p>
  </details>

  <details>
  <summary><h3>E. Kelebihan dan keterbatasan praktis IRR</h3></summary>
  <p><strong>Catatan:</strong> Merangkum mengapa IRR tetap populer di kalangan manajer meski kalah teoretis dari NPV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan komunikasi persentase IRR kepada pemangku kepentingan non-teknis.</p>
  <h4>Poin bahasan</h4>
  <p>Kemudahan komunikasi persentase vs kelemahan skala, multi-IRR, dan pemeringkatan. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada perbandingan fungsional NPV dan IRR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan IRR sebagai angka pendamping komunikasi, bukan satu-satunya dasar keputusan proyek saling meniadakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Direksi lebih cepat memahami 'proyek memberi imbal hasil 15,98%/thn vs modal 10%' daripada angka mentah NPV. Latihan: Sebutkan dua kondisi saat IRR wajib didampingi NPV.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar pelaporan kinerja reksa dana (milik Buku 20).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; siap berhitung eksak dan numerik di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Membuang NPV sepenuhnya hanya karena IRR lebih mudah dipresentasikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Menghitung tingkat pengembalian internal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan tiga metode pencarian IRR: solusi kuadratik eksak (2 periode), interpolasi linear pengapitan, dan iterasi biseksi sederhana.</p>

  <details>
  <summary><h3>A. Solusi eksak proyek 1 dan 2 periode</h3></summary>
  <p><strong>Catatan:</strong> Menemukan IRR secara aljabar tertutup tanpa tebakan numerik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan proyek 1 periode dengan akar rasio dan proyek 2 periode dengan rumus kuadrat.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi $v = (1+IRR)^{-1}$; penyelesaian polinomial derajat 1 dan 2. Sumber: [S1] Broverman (2017) §5.1.1–§5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk 2 periode: $CF_2 v^2 + CF_1 v - |CF_0| = 0$, lalu $IRR = v^{-1} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun persamaan dalam $v$, ambil akar positif $v$, lalu konversi balik ke $IRR$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek $(-100, +60, +60)$: $60v^2 + 60v - 100 = 0 \implies v = 0{,}884437 \implies IRR = 13{,}066\%$. Latihan: Hitung IRR eksak untuk $(-10, +12)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Polinomial derajat $\ge 3$ memerlukan metode numerik (Subbab 5.B–C).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan definisi Bab 4.A; dilanjutkan metode numerik di Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah kembali nilai $v$ menjadi $IRR = 1/v - 1$.</p>
  </details>

  <details>
  <summary><h3>B. Interpolasi linear dengan pengapitan</h3></summary>
  <p><strong>Catatan:</strong> Menaksir IRR untuk proyek 3–5 tahun memakai dua tingkat bunga uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih $r_1, r_2$ dengan $NPV(r_1) \gt 0 \gt NPV(r_2)$ dan menerapkan interpolasi linear.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip <em>bracketing</em>; galat kelengkungan bila selang $[r_1, r_2]$ terlalu lebar. Sumber: [S1] Broverman (2017) §5.1.1–§5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$IRR \approx r_1 + (r_2 - r_1)\dfrac{NPV(r_1)}{NPV(r_1) - NPV(r_2)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coba $r_1 = 10\%$ dan $r_2 = 20\%$; persempit ke selang 1%–2% agar taksiran akurat hingga 2 desimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A, $NPV(15\%) = Rp1.684.885$ dan $NPV(16\%) = Rp-42.027$, memberi taksiran $IRR \approx 15{,}98\%$. Latihan: Lakukan interpolasi ulang di selang $[15{,}9\%, 16{,}0\%]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode secant penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 5.A; disempurnakan dengan biseksi di Subbab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai ekstrapolasi di luar selang pengapitan yang membuat galat meledak.</p>
  </details>

  <details>
  <summary><h3>C. Metode biseksi untuk presisi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mempersempit selang pengapitan menjadi setengahnya di setiap langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan 4–5 iterasi biseksi untuk mengunci IRR sampai ketelitian 0,1%.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah titik tengah $r_m = (r_1 + r_2)/2$; jaminan konvergensi pada arus konvensional. Sumber: [S1] Broverman (2017) §5.1.1–§5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $NPV(r_m) \gt 0$, geser batas bawah $r_1 \leftarrow r_m$; jika negatif, geser $r_2 \leftarrow r_m$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat iterasi dalam tabel 4 kolom: <code>Iter</code>, <code>r_lo</code>, <code>r_hi</code>, <code>NPV(r_mid)</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Biseksi Proyek A dari $[10\%, 20\%]$ konvergen mulus menuju $IRR = 15.9753\%$. Latihan: Jalankan 4 iterasi biseksi pertama untuk proyek $(-80, +30, +35, +40)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemrograman skrip iterasi otomatis berada di buku komputasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi alternatif stabil dibanding interpolasi Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik aturan pembaruan batas ketika <code>NPV(r_mid)</code> bertanda negatif.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi akar IRR</h3></summary>
  <p><strong>Catatan:</strong> Memastikan IRR hasil hitung benar-benar membuat NPV mendekati nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung residu <code>NPV(IRR)</code> dan menilai apakah sudah cukup kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Uji substitusi balik; batas toleransi residu absolut dibanding investasi awal. Sumber: [S1] Broverman (2017) §5.1.1–§5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu relatif $= \frac{|NPV(IRR_{\text{hitung}})|}{|CF_0|}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan IRR ke rumus NPV penuh; targetkan residu relatif di bawah $0{,}01\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Substitusi $IRR = 15.9753\%$ ke Proyek A memberi residu di bawah Rp500 ($\lt 0{,}001\%$ dari Rp100jt). Latihan: Cek residu jika IRR dibulatkan menjadi 16%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis kestabilan numerik IEEE-754.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin mutu hitung Subbab 5.A–C; ditutup kasus khusus di Subbab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil interpolasi kasar tanpa memasukkan kembali ke rumus NPV.</p>
  </details>

  <details>
  <summary><h3>E. Kasus tidak ada IRR riil</h3></summary>
  <p><strong>Catatan:</strong> Mengenali proyek yang kurva NPV-nya tidak pernah memotong sumbu nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kasus diskriminan negatif di mana <code>NPV(r) > 0</code> atau <code>< 0</code> untuk semua $r$.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh kurva NPV tanpa akar riil; mengapa NPV tetap dapat langsung dipakai. Sumber: [S1] Broverman (2017) §5.1.1–§5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $CF = (+100, -300, +250)$, persamaan $250v^2 - 300v + 100 = 0$ memiliki $\Delta = 300^2 - 4(250)(100) = -10.000 \lt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung diskriminan atau cek nilai minimum fungsi $NPV(r)$ ketika tidak menemukan perubahan tanda.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus $(+100, -300, +250)$ selalu ber-NPV positif untuk semua $r \ge 0$ sehingga tidak memiliki IRR riil. Latihan: Tentukan nilai NPV proyek tersebut pada $r=10\%$ dan $r=50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penggunaan akar bilangan kompleks tidak relevan secara ekonomi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; menyiapkan konflik NPV vs IRR di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus memperluas tebakan suku bunga ketika kurva sebenarnya tidak memotong sumbu mendatar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Nilai kini dan tingkat internal bertentangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif tiga sumber konflik antara NPV dan IRR: perbedaan skala investasi, perbedaan pola waktu arus kas, dan munculnya multi-IRR.</p>

  <details>
  <summary><h3>A. Konflik skala investasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa proyek kecil ber-IRR tinggi bisa kalah nilai dari proyek besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan konflik skala dengan menghitung <code>NPV</code> proyek selisih (<em>incremental</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan proyek Kecil (-10, +15) vs Besar (-100, +125) pada $r=10\%$. Sumber: [S2] Brealey, Myers, & Allen (2017); [S1] Broverman (2017) §5.1.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$IRR_{\text{inkremental}}$ memenuhi $NPV(CF_{\text{Besar}} - CF_{\text{Kecil}}) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk arus selisih $(B - K)$, hitung NPV dan IRR arus selisih tersebut; bila $NPV(B-K) \gt 0$, pilih B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $r=10\%$, Kecil memberi IRR 50% (NPV Rp3.636.364), Besar memberi IRR 25% (NPV Rp13.636.364). Arus selisih $(-90, +110)$ punya IRR 22.22% $\gt 10\%$, jadi pilih Besar. Latihan: Apa pilihan terbaik bila $r=25\%$?</p>
  <h4>Batas Cakupan</h4>
  <p>Jika modal dibatasi ketat, gunakan PI atau optimasi anggaran (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan konflik dari Bab 3.B dan Bab 4.B; dilanjutkan ke titik potong di Subbab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih proyek ber-IRR 50% tanpa melihat besar rupiah yang diciptakan.</p>
  </details>

  <details>
  <summary><h3>B. Konflik waktu arus kas dan titik potong (crossover rate)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan tingkat bunga di mana peringkat NPV dua proyek saling berbalik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>crossover rate</em> $r^*$ sebagai IRR dari arus kas selisih dua proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Pengertian <em>crossover rate</em>; wilayah $r \lt r^*$ vs $r \gt r^*$. Sumber: [S2] Brealey, Myers, & Allen (2017); [S1] Broverman (2017) §5.1.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV_A(r^*) = NPV_B(r^*) \iff NPV_{A-B}(r^*) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan arus kas proyek B dari proyek A per tahun, lalu cari IRR arus selisih tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk Kecil vs Besar Subbab 6.A, $r^* = 110/90 - 1 = 22.22\%$. Di bawah 22,22% Besar menang; di atas 22,22% Kecil menang. Latihan: Hitung $r^*$ bila arus masuk Besar turun menjadi Rp120jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kasus dua titik potong berulang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan profil NPV Bab 2.B dengan konflik skala Subbab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari titik potong dengan merata-ratakan IRR kedua proyek.</p>
  </details>

  <details>
  <summary><h3>C. Fenomena multi-IRR pada arus non-konvensional</h3></summary>
  <p><strong>Catatan:</strong> Mengamati satu jadwal proyek yang memiliki dua akar positif sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi contoh klasik dua akar IRR dan menjelaskan mengapa keduanya membingungkan aturan <code>IRR > r</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh arus penutupan tambang/reklaimasi: $(-100, +230, -132)$. Sumber: [S2] Brealey, Myers, & Allen (2017); [S1] Broverman (2017) §5.1.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV(r) = -100 + 230v - 132v^2 = 0 \implies r_1 = 10\%, r_2 = 20\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan kedua akar ke rumus NPV untuk membuktikan keduanya menghasilkan nol, lalu gambar kurva NPV.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $(-100, +230, -132)$, $NPV \gt 0$ hanya di selang $10\% \lt r \lt 20\%$, dan negatif di luar selang itu. Latihan: Hitung NPV proyek tersebut pada $r=5\%$, $r=15\%$, dan $r=25\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi lengkap MIRR dibahas ringkas di Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan aturan tanda Descartes dari Bab 4.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti menghitung begitu menemukan IRR pertama 10% dan mengira itu satu-satunya akar.</p>
  </details>

  <details>
  <summary><h3>D. Mengutamakan NPV sebagai pemutus konflik</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan hierarki keputusan ketika NPV, IRR, dan PI berbeda suara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membenarkan mengapa NPV menjadi kriteria utama dalam memaksimalkan nilai perusahaan.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga alasan keunggulan NPV: ukuran nilai rupiah, bebas masalah skala, dan bebas multi-akar. Sumber: [S2] Brealey, Myers, & Allen (2017); [S1] Broverman (2017) §5.1.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan hierarki: bila tidak ada penjatahan modal, ikuti urutan $NPV$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan NPV sebagai pemutus akhir dan cantumkan <em>crossover rate</em> sebagai catatan kehati-hatian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ketika $r=10\%$ berada jauh di bawah $r^* = 22{,}22\%$, Proyek Besar aman dipilih dengan keunggulan NPV Rp10.000.000. Latihan: Susun alasan tertulis 3 kalimat mengapa NPV mengungguli IRR pada kasus konflik.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam situasi <em>capital rationing</em> ketat, NPV perlu dikombinasikan dengan optimasi anggaran (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan Bab 6; diperkuat dengan contoh alternatif di Subbab 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap hasil pemungutan suara mayoritas antar-metode (misal 2 lawan 1) selalu paling benar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan resolusi konflik dua proyek</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur lengkap penyelesaian konflik dari tabel arus selisih hingga keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan dua proyek yang berbenturan dalam satu lembar kerja terstruktur.</p>
  <h4>Poin bahasan</h4>
  <p>Prosedur 4 langkah: hitung NPV, hitung IRR, hitung arus selisih + $r^*$, lalu tarik kesimpulan. Sumber: [S2] Brealey, Myers, & Allen (2017); [S1] Broverman (2017) §5.1.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek wajib: $NPV(A) - NPV(B) = NPV(A-B)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi tanda setiap baris arus selisih $(A - B)$ sebelum mencari $r^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika A $(-50, +35, +35)$ dan B $(-50, +10, +70)$ pada $r=10\%$, arus selisih $(0, +25, -35)$ memiliki $r^* = 40\%$. Latihan: Tentukan proyek mana unggul di $r=10\%$ dan di $r=50\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan pajak proyek.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; berlanjut ke metode sederhana Payback di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjaga tanda minus saat menghitung selisih arus $(A - B)$.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan tanda arus dan pemetaan keputusan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan singkat hubungan jumlah perubahan tanda dengan keandalan IRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih cepat apakah IRR cukup aman dipakai atau wajib digantikan NPV dan MIRR.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan: 0 perubahan (tanpa IRR riil), 1 perubahan (IRR tunggal), >=2 perubahan (cek multi-IRR). Sumber: [S2] Brealey, Myers, & Allen (2017); [S1] Broverman (2017) §5.1.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan uji Descartes sebelum menafsirkan angka IRR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat jumlah perubahan tanda tepat di sebelah hasil IRR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus (-100, +230, -132) punya 2 perubahan tanda sehingga wajib memakai NPV/MIRR. Latihan: Tentukan kategori untuk (-50, +80, -40, +30).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti analisis kurva NPV penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; menjadi bekal pengaman di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung IRR pada proyek non-konvensional tanpa memeriksa tanda arus.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Masa pengembalian</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas Payback Period (PB) dan Discounted Payback Period (DPB) sebagai indikator likuiditas pendamping NPV, beserta keterbatasan utamanya.</p>

  <details>
  <summary><h3>A. Menghitung masa pengembalian sederhana (PB)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa tahun arus kas kumulatif membutuhkan waktu untuk menutup investasi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung PB termasuk pecahan tahunnya dari tabel arus kas kumulatif.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi kumulatif nominal; asumsi arus merata di dalam tahun pengembalian. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PB = t_{\text{penuh}} + \dfrac{\text{Sisa Belum Tertutup}}{CF_{t_{\text{penuh}}+1}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan $CF_t$ dari $t=0$ hingga berbalik positif; lakukan interpolasi pecahan di tahun peralihan tersebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A (-100, +40, +45, +50), sisa setelah tahun ke-2 adalah Rp15jt, sehingga $PB = 2 + 15/50 = 2.30$ tahun. Latihan: Hitung PB jika $CF_1 = $ Rp50jt.</p>
  <h4>Batas Cakupan</h4>
  <p>PB tidak memperhitungkan nilai waktu uang maupun arus kas sesudah titik impas.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi indikator kecepatan balik modal; disempurnakan dengan DPB di Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tahun penuh bulat tanpa menghitung pecahan sisa.</p>
  </details>

  <details>
  <summary><h3>B. Masa pengembalian terdiskonto (DPB)</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki kelemahan nilai waktu uang PB memakai PV tiap arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung DPB pada tingkat diskonto $r$ dan memahami bahwa $DPB \gt PB$ untuk $r \gt 0$.</p>
  <h4>Poin bahasan</h4>
  <p>Arus kumulatif terdiskonto; kaitan antara DPB berhingga dan <code>NPV > 0</code>. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$DPB$ tercapai saat $\sum_{t=0}^{DPB} CF_t (1+r)^{-t} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diskontokan dulu tiap arus ke $t=0$, akumulasikan dari $t=0$, lalu interpolasi tahun saat saldo menjadi nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A ($r=10\%$), PV1 = Rp36.363.636, PV2 = Rp37.190.083, sisa PV = Rp26.446.281, sehingga $DPB = 2.70$ tahun. Latihan: Buktikan bahwa jika proyek tidak pernah balik modal terdiskonto, maka $NPV \lt 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>DPB tetap mengabaikan arus kas yang terjadi sesudah periode pengembalian.</p>
  <h4>Keterkaitan</h4>
  <p>Memperbaiki Subbab 7.A; dibandingkan kelemahannya di Subbab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan nilai DPB lebih pendek daripada PB saat bunga positif.</p>
  </details>

  <details>
  <summary><h3>C. Kelemahan mengabaikan arus pasca-payback</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan contoh proyek ber-NPV besar yang ditolak bila hanya memakai batas PB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bias PB terhadap proyek berarus cepat tetapi pendek umur.</p>
  <h4>Poin bahasan</h4>
  <p>Bias jangka pendek; kasus proyek R&D dan infrastruktur. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dua proyek dengan PB sama (misal 2 tahun) dapat memiliki NPV sangat berbeda bila umur dan arus $t \gt 2$ berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan arus sesudah $t = PB$ untuk melihat nilai yang terabaikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek X (-100, +100, 0) punya PB 1 tahun tapi NPV negatif; Proyek Y (-100, +40, +40, +100) punya PB 2,2 tahun tapi NPV jauh lebih besar. Latihan: Hitung NPV kedua proyek di $r=10\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keputusan strategis non-keuangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan mengapa PB bukan pengganti NPV (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan batas PB kaku (misal wajib $\le 2$ tahun) untuk menolak proyek ber-NPV sangat tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Kapan PB tetap berguna secara praktis</h3></summary>
  <p><strong>Catatan:</strong> Memposisikan PB sebagai alat penyaring awal likuiditas dan risiko waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai PB/DPB sebagai informasi pelengkap pada usaha kecil dengan keterbatasan kas.</p>
  <h4>Poin bahasan</h4>
  <p>Indikator <em>cash recovery</em>; risiko perubahan teknologi cepat dan ketidakpastian negara. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat pelengkap: proyek lolos jika $NPV \gt 0$ <strong>dan</strong> $DPB \le T_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan PB/DPB di samping NPV dan IRR, bukan menggantikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toko ritel dengan sewa 3 tahun memerlukan $DPB \lt 3$ tahun agar tidak terpapar risiko gagal perpanjang sewa. Latihan: Tulis 2 kalimat peran DPB pada evaluasi usaha tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rasio cakupan utang perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7; ditutup latihan pada Subbab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan peringkat tunggal proyek hanya dengan mengurutkan PB terkecil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan gabungan PB, DPB, dan NPV</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan ketiga metrik pada satu paket proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel ringkas berisi PB, DPB, dan NPV untuk membandingkan dua alternatif.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan terintegrasi tanpa celah langkah. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek konsistensi wajib: untuk $r \gt 0$, selalu $PB \lt DPB$ dan $DPB \lt \infty \iff NPV \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PB, DPB, dan NPV berurutan lalu periksa kedua aturan konsistensi di atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek A memiliki $PB = 2{,}30$ thn, $DPB = 2{,}70$ thn, dan $NPV = +$Rp11,12jt (konsisten!). Latihan: Kerjakan hal sama untuk proyek $(-60, +25, +25, +25)$ pada $r=10\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan bulan kalender rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; membuka rasio profitabilitas PI di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa apakah $DPB$ masih di dalam umur proyek.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Indeks profitabilitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan Indeks Profitabilitas (Profitability Index, PI) sebagai rasio nilai kini arus masuk terhadap biaya investasi awal, yang sangat berguna saat anggaran terbatas.</p>

  <details>
  <summary><h3>A. Definisi dan rumus indeks profitabilitas</h3></summary>
  <p><strong>Catatan:</strong> Mengukur berapa rupiah nilai kini manfaat yang dihasilkan tiap Rp1 investasi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung PI dan menghubungkannya secara langsung dengan NPV.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio manfaat–biaya ($B/C$); identitas $PI = 1 + NPV / CF_0$. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PI = \dfrac{PV_{\text{masuk}}}{CF_0} = 1 + \dfrac{NPV}{CF_0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total PV seluruh arus masuk ($t \ge 1$), lalu bagi oleh pengeluaran awal $CF_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A ($r=10\%$), $PV_{\text{masuk}} = Rp111.119.459$ dan $CF_0 = $ Rp100jt, sehingga $PI = 1.1112$. Latihan: Hitung PI untuk proyek dengan $CF_0 = $ Rp50jt dan $NPV = $ Rp12jt.</p>
  <h4>Batas Cakupan</h4>
  <p>PI tidak boleh dipakai mentah bila ada biaya besar tersebar di tahun-tahun akhir tanpa pemisahan PV biaya.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi NPV Bab 2; dipakai dalam penjatahan modal Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi NPV langsung dengan $CF_0$ tanpa menambahkan angka $1$ lalu membandingkannya ke $1$.</p>
  </details>

  <details>
  <summary><h3>B. Aturan keputusan PI untuk proyek independen</h3></summary>
  <p><strong>Catatan:</strong> Menyetarakan aturan <code>PI > 1</code> dengan <code>NPV > 0</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa PI selalu memberi putusan terima/tolak yang identik dengan NPV pada proyek independen.</p>
  <h4>Poin bahasan</h4>
  <p>Ekuivalensi <code>PI > 1 <=> NPV > 0</code>; interpretasi <code>PI = 1,11</code> sebagai Rp1,11 PV per Rp1 biaya. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Terima jika $PI \gt 1$; tolak jika $PI \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai PI terhadap ambang batas $1{,}00$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $PI = 1.1112 \gt 1$ konsisten dengan $NPV = Rp11.119.459 \gt 0$. Latihan: Tentukan nilai NPV bila $PI = 0{,}92$ dan $CF_0 = $ Rp80jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk proyek saling meniadakan tanpa batas dana, gunakan NPV bukan PI.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 3.A; dibandingkan pada kasus skala di Subbab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan ambang $0$ alih-alih $1$ untuk aturan penerimaan PI.</p>
  </details>

  <details>
  <summary><h3>C. PI pada proyek berbeda skala</h3></summary>
  <p><strong>Catatan:</strong> Membedah mengapa PI tinggi pada proyek kecil bisa menyesatkan bila anggaran tidak dibatasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih NPV untuk keputusan tunggal dan menyimpan PI untuk pemeringkatan saat anggaran terbatas.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan Kecil ($PI = 1{,}36$, NPV Rp3,64jt) vs Besar ($PI = 1{,}14$, NPV Rp13,64jt). Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>PI mengabaikan ukuran modal bila masih ada sisa anggaran menganggur.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah sisa anggaran bisa diinvestasikan ke proyek lain ber-PI tinggi; bila tidak, pilih NPV terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila dana Rp100jt tersedia dan hanya ada Proyek Kecil (biaya Rp10jt) vs Besar (Rp100jt), memilih Kecil membiarkan Rp90jt menganggur. Latihan: Kapan Kecil menjadi unggul jika ada 10 replika Proyek Kecil?</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi kombinasi proyek dibahas penuh pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konflik skala Bab 6.A ke PI.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memprioritaskan PI tertinggi tanpa memeriksa apakah anggaran masih tersisa banyak.</p>
  </details>

  <details>
  <summary><h3>D. Perlakuan investasi bertahap pada PI</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penyebut PI ketika biaya modal terjadi di $t=0$ dan $t=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan total PV seluruh arus keluar investasi sebagai penyebut PI secara konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi seragam $PI = PV_{\text{masuk}} / PV_{\text{keluar}}$; perbedaan dengan arus kas bersih operasi negatif. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$PI = \dfrac{\sum_{CF_t \gt 0} CF_t v^t}{\sum_{CF_t \lt 0} |CF_t| v^t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan konvensi penyebut di awal (total PV investasi vs $CF_0$ saja) dan terapkan konsisten ke seluruh proyek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $CF_0 = -60$ dan $CF_1 = -44$ ($r=10\%$), $PV_{\text{keluar}} = 100$. Latihan: Hitung PI jika $PV_{\text{masuk}} = 120$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan konvensi <em>benefit-cost ratio</em> sektor publik.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan keterbacaan tabel Bab 9; ditutup latihan Subbab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur konvensi penyebut antar-proyek yang sedang diperingkat.</p>
  </details>

  <details>
  <summary><h3>E. Latihan pemeringkatan dengan PI</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan empat kandidat proyek berdasarkan PI dan menghitung nilai tambah per rupiah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar peringkat PI dan menandai proyek yang di bawah ambang $1{,}0$.</p>
  <h4>Poin bahasan</h4>
  <p>Urutan menurun PI; identifikasi batas potong proyek layak. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Urutkan proyek dengan $PI_1 \ge PI_2 \ge \dots \ge PI_k \gt 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung NPV dan PI tiap proyek, buang proyek ber-$PI \lt 1$, lalu urutkan sisanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P1 (biaya 60, NPV 24, PI 1,40), P2 (90, 27, PI 1,30), P3 (100, 28, PI 1,28), P4 (40, -5, PI 0,88 $\rightarrow$ tolak). Latihan: Hitung total biaya kumulatif untuk P1 + P2.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemrograman bilangan bulat (dibahas singkat Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; langsung terpakai pada anggaran terbatas Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyingkirkan proyek ber-PI di bawah 1,0 sebelum memeringkat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel arus kas proyek</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun format tabel kerja standar proyek dari estimasi pendapatan, biaya operasi, belanja modal, hingga arus kas bersih dan faktor diskonto.</p>

  <details>
  <summary><h3>A. Struktur baris dan kolom tabel proyek</h3></summary>
  <p><strong>Catatan:</strong> Merancang lembar kerja arus kas proyek yang jelas, rapi, dan mudah diaudit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan komponen investasi awal, arus kas operasi, dan arus terminasi dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom waktu $t=0..n$; baris pendapatan, biaya, CF bersih, faktor $v^t$, PV, dan PV kumulatif. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_t = \text{Arus Masuk}_t - \text{Arus Keluar}_t$; $PV_t = CF_t v^t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis semua asumsi parameter ($r$, umur proyek) di baris atas tabel agar terpisah dari angka transaksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tabel Proyek A memuat 4 kolom ($t=0..3$) dengan baris <code>CF</code>, <code>Faktor (1+10%)^-t</code>, <code>PV</code>, dan <code>PV Kumulatif</code> berakhir di +Rp11.119.459. Latihan: Tambahkan baris <code>CF Nominal Kumulatif</code> untuk membaca PB sekaligus DPB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup laporan laba rugi akuntansi dan neraca lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan kebiasaan tabel Buku 09 ke proyek modal; diisi lengkap di Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka suku bunga secara <em>hard-coded</em> di tiap sel rumus.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung arus kas bersih operasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah komponen pendapatan dan biaya tunai menjadi satu baris arus kas operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus kas operasi bersih tanpa mencampur penyusutan non-kas sebagai keluar tunai.</p>
  <h4>Poin bahasan</h4>
  <p>Arus kas = Pendapatan tunai $-$ Biaya tunai (bukan laba akuntansi). Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Secara sederhana tanpa pajak: $OCF_t = R_t - C_t$. Dengan pajak tarif $T$ dan penyusutan $D_t$: $OCF_t = (R_t - C_t)(1-T) + T \cdot D_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan biaya tunai dari beban non-kas penyusutan; bila ada pajak, tambahkan kembali penghematan pajak $T \cdot D_t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pendapatan Rp80jt, biaya tunai Rp35jt, penyusutan Rp10jt, tarif pajak 22%: $OCF = (45)(0{,}78) + 0{,}22(10) = $ Rp37,3jt. Latihan: Hitung $OCF$ bila tarif pajak 0% (harus Rp45jt).</p>
  <h4>Batas Cakupan</h4>
  <p>Jadwal penyusutan fiskal lengkap dibahas pada Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menyuplai input baris CF Subbab 9.A; diverifikasi di Subbab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan penyusutan langsung dari arus kas tunai tanpa menambahkannya kembali.</p>
  </details>

  <details>
  <summary><h3>C. Memasukkan investasi modal kerja bersih</h3></summary>
  <p><strong>Catatan:</strong> Mencatat penambahan modal kerja di awal dan pelepasannya kembali di akhir umur proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak perubahan <em>Net Working Capital</em> ($\Delta NWC$) secara tepat di baris tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Kenaikan NWC = arus keluar; penurunan/pemulihan NWC di $t=n$ = arus masuk. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_t^{\text{NWC}} = -\Delta NWC_t = -(NWC_t - NWC_{t-1})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan jumlah seluruh arus baris NWC sepanjang proyek dari $t=0$ hingga $t=n$ tepat bernilai nol bila dipulihkan penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika NWC naik dari 0 ke Rp15jt di $t=0$ (-15) dan kembali ke 0 di $t=3$ (+15), jumlah barisnya 0 namun berdampak negatif pada NPV karena faktor diskonto. Latihan: Hitung dampak PV NWC tersebut pada $r=10\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manajemen piutang dan persediaan harian.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi komponen arus Subbab 9.B; dicek integritasnya di Subbab 9.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencatat saldo total NWC setiap tahun alih-alih perubahannya ($\Delta NWC$).</p>
  </details>

  <details>
  <summary><h3>D. Kontrol integritas tabel proyek</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi akurasi tabel melalui tiga cek silang cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan sudut kanan bawah <code>PV Kumulatif</code> tepat sama dengan jumlah baris <code>PV</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga cek: (1) jumlah NWC = 0; (2) total PV = akhir PV Kumulatif; (3) faktor $t=0$ = $1{,}000000$. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum_{t=0}^{n} PV_t = PV\text{Kumulatif}_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek tiga poin setiap kali satu angka input di tabel diubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika nilai sisa ditambahkan di $t=3$, <code>PV</code> dan <code>PV Kumulatif</code> sama-sama naik sebesar nilai sisa $\times v^3$. Latihan: Temukan baris yang keliru bila kedua total berselisih Rp10jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>audit trail</em> perangkat lunak ERP.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin mutu angka Bab 9; dipakai kembali pada kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui rumus <code>SUM</code> ketika menambah satu tahun baru pada tabel.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun tabel proyek 4 tahun</h3></summary>
  <p><strong>Catatan:</strong> Merakit satu tabel utuh untuk membaca NPV, PB, DPB, dan PI dari satu sumber data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengekstrak seluruh 4 metrik utama dari satu tabel proyek terpadu.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi keluaran NPV, PB, DPB, PI dalam satu kotak ringkasan di bawah tabel. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua metrik wajib ditarik dari sel tabel yang sama agar tidak terjadi angka bertabrakan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel $t=0..4$, hitung PV dan kumulatif, lalu isi kotak ringkasan empat metrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek dengan investasi Rp100jt dan $CF_1..CF_4 = $ Rp35jt pada $r=10\%$ menghasilkan PV masuk Rp110.945.320, NPV Rp10.945.320, PI 1,1095, PB 2,86 thn. Latihan: Hitung DPB proyek tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas grafik otomatis Excel.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; langsung diterapkan ke anggaran terbatas Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka NPV yang dihitung terpisah sehingga berbeda dengan total tabel.</p>
  </details>

  <details>
  <summary><h3>F. Dokumentasi asumsi di kepala tabel proyek</h3></summary>
  <p><strong>Catatan:</strong> Membakukan blok parameter di bagian atas lembar kerja proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan seluruh angka asumsi (<code>r</code>, umur, inflasi, pajak) dari sel rumus utama.</p>
  <h4>Poin bahasan</h4>
  <p>Format blok asumsi 5 baris standar agar mudah dipakai ulang. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan satu sel asumsi wajib memperbarui seluruh kolom PV dan metrik ringkasan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan seluruh parameter di blok atas dengan warna atau penanda batas yang jelas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok asumsi Proyek A memuat <code>r=10%</code>, <code>n=3 thn</code>, <code>Inflasi=0%</code>, <code>Pajak=0%</code>, <code>CF_0=-Rp100jt</code>. Latihan: Buat blok asumsi untuk ekspansi Bab 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proteksi sel lembar kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; dipakai kembali pada kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menanam angka asumsi di dalam rumus tiap sel.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Anggaran modal terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyelesaikan masalah penjatahan modal (<em>capital rationing</em>) ketika tersedia banyak proyek ber-NPV positif tetapi total biayanya melebihi plafon anggaran $B$.</p>

  <details>
  <summary><h3>A. Pengertian penjatahan modal (soft vs hard)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan keterbatasan anggaran internal perusahaan dari keterbatasan akses pasar modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi kapan seluruh proyek ber-NPV positif tidak dapat didanai sekaligus.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>soft rationing</em> (plafon manajemen) vs <em>hard rationing</em> (kendala pasar modal). Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendala anggaran: $\sum_{j \in S} CF_{0,j} \le B$, tujuan: $\max \sum_{j \in S} NPV_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total investasi semua proyek layak ($NPV \gt 0$); bila melebihi $B$, masuk ke prosedur seleksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: P1 (60jt, NPV 24jt), P2 (90jt, NPV 27jt), P3 (100jt, NPV 28jt) total biaya 250jt, sedangkan plafon $B = $ Rp150jt. Latihan: Hitung total biaya seluruh kombinasi 2 proyek.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penerbitan saham baru untuk menaikkan plafon modal.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan PI Bab 8 dan tabel Bab 9; diselesaikan di Subbab 10.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih hanya satu proyek ber-NPV terbesar (P3 = 28jt) tanpa mengecek kombinasi dua proyek (P1+P2 = 51jt).</p>
  </details>

  <details>
  <summary><h3>B. Seleksi proyek terbagi dengan PI</h3></summary>
  <p><strong>Catatan:</strong> Mengurutkan proyek menurut PI menurun ketika proyek boleh diambil sebagian (<em>divisible</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi plafon anggaran $B$ dari PI tertinggi hingga habis.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi <em>greedy</em> optimal untuk proyek <em>divisible</em> (<em>fractional knapsack</em>). Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih proyek berurutan dari $PI$ tertinggi; proyek terakhir yang melewati plafon diambil sebesar fraksi $\alpha = B_{\text{sisa}} / CF_{0,k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan proyek layak menurut PI turun, alokasikan penuh selama sisa anggaran cukup, ambil fraksi untuk proyek potong.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan plafon Rp150jt pada data Subbab 10.A: ambil 100% P1 (60jt, PI 1,40) + 100% P2 (90jt, PI 1,30) = Rp150jt, NPV total Rp51jt. Latihan: Bagaimana jika plafon hanya Rp120jt?</p>
  <h4>Batas Cakupan</h4>
  <p>Proyek tidak terbagi dibahas terpisah di Subbab 10.C.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan peringkat PI Bab 8.E; dibandingkan kasus diskret Subbab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil fraksi proyek ber-PI rendah sebelum menghabiskan proyek ber-PI lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Seleksi proyek tidak terbagi (indivisible)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kombinasi bulat yang layak agar total NPV benar-benar maksimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar seluruh kombinasi layak (<em>feasible bundles</em>) untuk 3–5 proyek diskret.</p>
  <h4>Poin bahasan</h4>
  <p>Kelemahan <em>greedy PI</em> pada proyek utuh (<em>0-1 knapsack</em>); uji kombinasi langsung. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih himpunan bagian $S \subseteq \{1,\dots,m\}$ dengan $\sum_{j\in S} CF_{0,j} \le B$ yang memaksimalkan $\sum_{j\in S} NPV_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar setiap kombinasi yang total biayanya $\le B$, hitung total NPV-nya, lalu pilih yang tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada plafon Rp140jt, jika ada PA (100jt, NPV 30jt, PI 1,30) dan PB (70jt, NPV 20jt, PI 1,29) + PC (70jt, NPV 20jt, PI 1,29), kombinasi PB+PC (biaya 140jt, NPV 40jt) mengalahkan PA tunggal (30jt)! Latihan: Cari kombinasi terbaik untuk 4 proyek kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi integer linear skala besar menggunakan Solver dibahas di buku riset operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan kelemahan Subbab 10.B; dilanjutkan ke Subbab 10.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti pada urutan PI teratas ketika kombinasi dua proyek lain mengisi anggaran lebih penuh dan memberi NPV lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung biaya peluang anggaran menganggur</h3></summary>
  <p><strong>Catatan:</strong> Mengukur berapa banyak NPV yang hilang akibat penjatahan plafon $B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih NPV maksimum tanpa batas versus NPV maksimum dengan batas $B$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>shadow price</em> sederhana atas anggaran terbatas; keputusan menambah plafon. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya penjatahan $= \sum_{NPV_j \gt 0} NPV_j - NPV^*(B)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan total NPV semua proyek positif terhadap NPV bundel terpilih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 10.A ($B=150$jt), NPV penuh P1+P2+P3 = Rp79jt, bundel terpilih P1+P2 = Rp51jt, sehingga biaya penjatahan = Rp28jt (hilangnya P3). Latihan: Hitung biaya penjatahan jika $B$ dinaikkan ke Rp160jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas harga bayangan dual pemrograman linear penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi argumentasi bisnis ke manajemen; ditutup latihan Subbab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan proyek yang tersingkir tanpa menghitung nilai yang hilang.</p>
  </details>

  <details>
  <summary><h3>E. Latihan penjatahan modal 4 proyek</h3></summary>
  <p><strong>Catatan:</strong> Menguji pemilihan bundel terbaik di bawah plafon anggaran dan syarat proyek saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan seleksi 4 proyek dengan kombinasi layak dan mencatat sisa anggaran.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi kendala anggaran + kendala <code>P1 dan P2 tidak boleh bersama</code>. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tambahkan aturan penyaring: buang seluruh kombinasi yang melanggar syarat eksklusif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 4 kolom: <code>Bundel</code>, <code>Total Biaya</code>, <code>Total NPV</code>, <code>Status</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Anggaran $B=$ Rp150jt dengan Q1 (50jt, NPV 18jt), Q2 (70jt, NPV 22jt), Q3 (80jt, NPV 25jt), Q4 (60jt, NPV 19jt) serta Q2 dan Q3 saling meniadakan: bundel Q1+Q3 (130jt, NPV 43jt) mengalahkan Q1+Q4+lain yang melebihi $B$, sehingga Q1+Q3 dipilih. Latihan: Tentukan pilihan terbaik saat anggaran Rp200jt dan P1–P2 saling meniadakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penjatahan multi-periode (2 tahun anggaran berturut-turut).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; masuk ke katalog kesalahan umum Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah sisa anggaran lebih kecil dari biaya proyek termurah yang tersisa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum penilaian proyek</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan lima kekeliruan klasik dalam anggaran modal beserta prosedur pemeriksaan untuk mencegah kerugian akibat salah pilih proyek.</p>

  <details>
  <summary><h3>A. Memasukkan biaya tertanam (<em>sunk cost</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mencegah distorsi NPV akibat memasukkan biaya historis yang sudah tidak bisa kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji setiap item biaya dengan pertanyaan 'apakah biaya ini hilang jika proyek ditolak?'.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh biaya riset lama, konsultasi awal, dan sewa hangus. Sumber: [S1] Broverman (2017) §5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aturan: $CF_{\text{sunk}} = 0$ dalam analisis inkremental.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Coret seluruh pengeluaran yang telah terjadi sebelum tanggal keputusan $t=0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek bernilai NPV +Rp10jt bila dihitung benar akan tampak -Rp15jt bila salah memasukkan biaya riset lampau Rp25jt. Latihan: Pilah 4 biaya dalam kasus pabrik baru menjadi relevan vs <em>sunk</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Catatan historis tetap penting bagi akuntansi, hanya dikeluarkan dari keputusan investasi baru.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang prinsip Bab 1.B secara diagnostik; dilanjutkan Subbab 11.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba 'menutup biaya lama' dengan menolak proyek baru yang sebenarnya menguntungkan.</p>
  </details>

  <details>
  <summary><h3>B. Mengabaikan biaya peluang dan kanibalisasi</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan dampak proyek baru terhadap aset atau penjualan lama perusahaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus kas bersih setelah dikurangi penjualan produk lama yang berpindah.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>side effects</em>: kanibalisasi negatif dan sinergi positif. Sumber: [S1] Broverman (2017) §5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_{\text{bersih}} = CF_{\text{baru}} - CF_{\text{terkanibal}} + CF_{\text{sinergi}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah mesin/lahan proyek sebenarnya memiliki nilai jual atau nilai sewa alternatif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lahan kosong bernilai Rp500jt yang dipakai proyek baru harus dicatat sebagai biaya peluang -Rp500jt di $t=0$. Latihan: Hitung NPV proyek produk baru yang memakan Rp10jt/thn penjualan produk lama.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas eksternalitas makro di luar perusahaan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 11.A; berlanjut ke salah laju diskonto di Subbab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap aset milik sendiri 'gratis' hanya karena tidak ada pengeluaran kas hari ini.</p>
  </details>

  <details>
  <summary><h3>C. Mencampur arus nominal dengan bunga riil</h3></summary>
  <p><strong>Catatan:</strong> Menangkap ketidakcocokan inflasi antara pembilang dan penyebut rumus NPV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan arus nominal didiskonto oleh $r_{\text{nom}}$ dan arus riil oleh $r_{\text{riil}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan Fisher $(1 + r_{\text{nom}}) = (1 + r_{\text{riil}})(1 + \pi)$. Sumber: [S1] Broverman (2017) §5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil NPV identik hanya bila pasangan <code>(Nominal, r_nom)</code> atau <code>(Riil, r_riil)</code> dipakai konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah proyeksi pendapatan sudah menaikkan harga tiap tahun sebesar inflasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika inflasi 4% dan $r_{\text{nom}} = 14{,}4\%$, maka $r_{\text{riil}} = 10.00\%$. Mendiskonto arus nominal dengan $r_{\text{riil}}$ melebih-lebihkan NPV secara drastis. Latihan: Tunjukkan berapa galat PV untuk Rp100jt di $t=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan inflasi terperinci dilanjutkan pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi peringatan dini sebelum Bab 16; diikuti Subbab 11.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap inflasi otomatis tidak perlu diperhatikan karena 'saling meniadakan' meski pembilang dan penyebut tidak cocok.</p>
  </details>

  <details>
  <summary><h3>D. Salah memilih IRR tertinggi pada proyek berbeda skala</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan ulang bahaya memeringkat proyek saling meniadakan berdasarkan IRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiagnosis dan memperbaiki laporan yang salah pilih karena mengutamakan IRR.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus konflik skala Bab 6.A dan batas kas Bab 10. Sumber: [S1] Broverman (2017) §5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek wajib: pada proyek eksklusif, hitung $NPV(B - K)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah laporan berbasis IRR saja menjadi tabel berdampingan berisi NPV, IRR, dan PI.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Manajer memilih proyek ber-IRR 40% (NPV Rp4jt) dan membuang proyek ber-IRR 22% (NPV Rp18jt) padahal modal tersedia. Latihan: Tulis koreksi memo keputusan yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas insentif bonus manajer yang memicu bias IRR.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan pelajaran Bab 6 dan Bab 8; ditutup Subbab 11.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap persentase tinggi selalu sama dengan kekayaan rupiah tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit cepat sebelum presentasi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh pencegahan Bab 11.A–D ke dalam 5 pertanyaan wajib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit satu lembar evaluasi proyek secara tuntas dalam dua menit.</p>
  <h4>Poin bahasan</h4>
  <p>Lima poin audit: (1) tanpa <em>sunk cost</em>, (2) ada biaya peluang, (3) inflasi konsisten, (4) nilai sisa & NWC masuk, (5) konflik NPV–IRR terjelaskan. Sumber: [S1] Broverman (2017) §5.1.2; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan = jumlah poin lolos dari 5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri tanda centang untuk tiap poin yang sudah diverifikasi pada lembar kerja proyek.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembar evaluasi Proyek A lolos 5/5 poin sebelum diajukan ke direksi. Latihan: Audit satu ringkasan proyek fiktif dan catat minimal 2 poin yang kurang.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti audit hukum atau pajak profesional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; membuka rangkaian latihan komprehensif Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan angka NPV tanpa memeriksa kesesuaian inflasi dan modal kerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan nilai sekarang bersih</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan bank latihan bertingkat untuk memantapkan kecepatan dan ketepatan perhitungan NPV, nilai sisa, modal kerja, dan perbandingan proyek.</p>

  <details>
  <summary><h3>A. Soal NPV proyek tunggal dasar</h3></summary>
  <p><strong>Catatan:</strong> Melatih akurasi aritmetika NPV pada 3–4 arus kas positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal NPV dasar lengkap dengan penafsiran terima/tolak.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal variasi biaya modal ($8\%, 10\%, 12\%$) dan arus kas menanjak/menurun. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV = -CF_0 + \sum CF_t (1+r)^{-t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel kecil 3 kolom (<code>t</code>, <code>CF_t</code>, <code>PV_t</code>) lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A ($r=10\%$), $NPV = Rp11.119.459$ (terima). Latihan: Hitung NPV untuk $(-80, +30, +35, +40)$ pada $r=12\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memasukkan pajak penghasilan atau inflasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 1–2; kesulitan naik pada Subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan $CF_0$ di akhir penjumlahan.</p>
  </details>

  <details>
  <summary><h3>B. Soal NPV dengan nilai sisa dan modal kerja</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan memasukkan pemulihan aset dan NWC di tahun terakhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari penghilangan arus terminasi saat menghitung NPV.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi investasi NWC di $t=0$ dan penjualan mesin bekas di $t=4$. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_n = CF_n^{\text{op}} + S_n + WC_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan arus operasi dari arus terminasi pada baris tabel sebelum mendiskonto.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek 3 tahun $(-100, +35, +40, +45)$ plus nilai sisa Rp15jt di $t=3$ pada $r=10\%$: tambahan PV = Rp11.269.722. Latihan: Hitung NPV penuhnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas depresiasi fiskal atas keuntungan jual aset.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 12.A; ke proyek eksklusif di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memulihkan modal kerja di $t=n$.</p>
  </details>

  <details>
  <summary><h3>C. Soal perbandingan dua proyek saling meniadakan</h3></summary>
  <p><strong>Catatan:</strong> Melatih keputusan <code>max NPV</code> beserta cek EAA bila umurnya berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih di antara dua mesin berbeda harga maupun berbeda umur pakai.</p>
  <h4>Poin bahasan</h4>
  <p>Dua kasus: umur sama (NPV langsung) dan umur berbeda 3 vs 6 tahun (EAA). Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$EAA = NPV / a_{\overline{n}|r}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah umur kedua proyek sama; bila berbeda, lanjutkan ke langkah EAA.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mesin P (umur 3 thn, NPV Rp20jt) vs Q (umur 6 thn, NPV Rp35jt) pada $r=10\%$: EAA P = Rp8,04jt/thn vs EAA Q = Rp8,04jt/thn (hampir seri!). Latihan: Tentukan mana unggul bila NPV Q Rp38jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi pengulangan proyek berlaku untuk EAA.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.B–C; dibahas tuntas di Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan NPV 3 tahun langsung terhadap NPV 6 tahun.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci terhitung NPV</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan verifikasi langkah demi langkah untuk latihan Subbab 12.A–C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan nilai PV tiap baris dan mendeteksi sumber selisih.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci lengkap disertai residu pembulatan $\pm$Rp500. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kontrol silang: $FV_n = NPV \times (1+r)^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan PV per tahun terlebih dahulu sebelum melihat total NPV akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Latihan Subbab 12.A $(-80, +30, +35, +40)$ pada $r=12\%$: PV = $-80 + 26{,}79 + 27{,}90 + 28{,}47 = +$Rp3,16jt (terima). Latihan: Verifikasi nilai EAA Subbab 12.C.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti latihan mandiri tanpa melihat kunci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi Subbab 12.A–C; dievaluasi di Subbab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin kunci akhir tanpa memeriksa faktor $v^t$ masing-masing tahun.</p>
  </details>

  <details>
  <summary><h3>E. Mencatat hasil dan target perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Merekam jenis kesalahan perhitungan NPV untuk dituntaskan sebelum latihan IRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengisi lembar log 4 kolom (soal, jawaban, koreksi, kategori salah).</p>
  <h4>Poin bahasan</h4>
  <p>Target kelulusan: $\ge 80\%$ benar sebelum masuk Bab 13. Sumber: [S1] Broverman (2017) §5.1.3; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengelompokan galat mengikuti daftar periksa Bab 11.E.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi soal yang gagal setelah jeda 1 hari tanpa melihat kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila keliru pada EAA, tinjau ulang Subbab 3.C sebelum berpindah bab. Latihan: Catat evaluasi 3 soal tersulit dari Bab 12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ujian daring.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12; mengantar ke latihan IRR Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati soal yang salah tanpa mencatat penyebab utamanya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan tingkat pengembalian internal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan perhitungan IRR (eksak, interpolasi, biseksi), pengecekan multi-IRR, dan perhitungan crossover rate.</p>

  <details>
  <summary><h3>A. Soal IRR 2 periode eksak</h3></summary>
  <p><strong>Catatan:</strong> Menguasai penyelesaian kuadratik dalam $v$ secara cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari IRR eksak dari proyek 2 periode tanpa alat bantu solver.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal dengan variasi $CF_1$ dan $CF_2$ seimbang maupun timpang. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_2 v^2 + CF_1 v - |CF_0| = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan rumus kuadrat, ambil $v \gt 0$, ubah ke $IRR = v^{-1} - 1$, lalu cek $NPV(IRR) = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek $(-50, +30, +35)$ menghasilkan $IRR = 18{,}88\%$. Latihan: Hitung IRR eksak untuk $(-100, +40, +80)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kasus derajat $\ge 3$ dikerjakan di Subbab 13.B.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5.A; dilanjutkan ke interpolasi di Subbab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien <code>2 * CF_2</code> pada penyebut rumus kuadrat.</p>
  </details>

  <details>
  <summary><h3>B. Soal IRR 3–4 periode dengan interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Mempraktikkan pengapitan dan interpolasi linear hingga ketelitian 0,1%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan selang 1%–2% yang mengapit nol dan menginterpolasi IRR.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan 2 soal proyek 3–4 tahun dengan arus masuk berpola berbeda. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$IRR \approx r_1 + (r_2 - r_1)\frac{NPV(r_1)}{NPV(r_1)-NPV(r_2)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung NPV di $r=10\%$ dan $15\%$ terlebih dahulu, persempit, baru interpolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $(-100, +30, +40, +50)$ di $r=8\%$: NPV = Rp1,76jt; di $r=9\%$: NPV = -Rp0,20jt $\implies IRR \approx 8{,}89\%$. Latihan: Persempit ke selang $[8{,}8\%, 8{,}9\%]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggunakan solver otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5.B–C; dilanjutkan ke kasus konflik di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai selang terlalu lebar (misal 0% hingga 30%) untuk satu kali interpolasi.</p>
  </details>

  <details>
  <summary><h3>C. Soal crossover rate dan arus selisih</h3></summary>
  <p><strong>Catatan:</strong> Menghitung titik potong dua proyek saling meniadakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun arus $(A - B)$ dan menemukan laju $r^*$ pembalik peringkat.</p>
  <h4>Poin bahasan</h4>
  <p>Dua proyek dengan urutan NPV berbalik pada biaya modal berbeda. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV(CF_A - CF_B; r^*) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan arus kas per tahun, cari perubahan tanda, lalu hitung IRR arus selisih.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek P $(-100, +80, +40)$ vs Q $(-100, +40, +90)$ memberi selisih $(0, +40, -50) \implies r^* = 25\%$. Latihan: Tentukan proyek terbaik di $r=10\%$ dan di $r=30\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kasus multi-crossover kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 6.B; dibahas pada Subbab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda saat mengurangi arus proyek yang lebih besar.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi residu</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pembuktian substitusi balik untuk seluruh kunci Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa bahwa seluruh IRR kunci menghasilkan residu NPV mendekati nol.</p>
  <h4>Poin bahasan</h4>
  <p>Uji residu wajib dan pengecekan jumlah perubahan tanda. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$|NPV(IRR)| / |CF_0| \lt 0{,}1\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan IRR kunci dengan nilai uji selang yang mengapitnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 13.C ($r^* = 25\%$), $40/1{,}25 - 50/1{,}25^2 = 32 - 32 = 0$ (eksak!). Latihan: Verifikasi residu IRR latihan Subbab 13.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti pemahaman konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup validasi Subbab 13.A–C; dirapikan di Subbab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyatakan selesai tanpa pernah menguji balik nilai IRR ke persamaan NPV.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan akurasi dan kesiapan kasus</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah keterampilan IRR sudah siap dipakai bersama NPV pada soal cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat mana soal yang berkonflik dan mana yang mulus.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan kesiapan menuju Bab 14–18. Sumber: [S1] Broverman (2017) §5.1.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada sintesis kesalahan umum.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau kembali Subbab 6.D bila masih ragu memutus konflik NPV vs IRR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siswa yang lulus $\ge 80\%$ soal Bab 12–13 siap melangkah ke soal cerita pemilihan proyek Bab 14. Latihan: Tulis satu aturan emas pemutus konflik NPV vs IRR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup evaluasi ujian formal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; membuka soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji perubahan tanda Descartes.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita memilih proyek</h2></summary>
<p><strong>Catatan:</strong> Bab ini melatih penerjemahan kasus usaha nyata menjadi keputusan investasi yang objektif memakai NPV, IRR, PB, dan PI secara terpadu.</p>

  <details>
  <summary><h3>A. Membaca narasi investasi usaha kecil</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak angka modal, arus tahunan, nilai sisa, dan biaya peluang dari paragraf cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar arus kas inkremental yang bersih dari informasi pengecoh.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan biaya relevan vs <em>sunk cost</em>; pengenalan biaya modal acuan. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan pola <code>CF_0, CF_1, ..., CF_n</code> beserta catatan asumsi <code>r</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Garis bawahi semua angka waktu dan nilai rupiah, lalu pisahkan yang historis dari yang akan datang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membuka cabang kopi butuh renovasi Rp120jt, modal kerja Rp20jt, hasil bersih Rp55jt/thn selama 4 tahun, dan survei lama Rp10jt (<em>sunk cost</em>). Latihan: Susun daftar arus kas bersih cabang kopi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aspek perizinan atau kontrak sewa hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1.B dan Bab 11.A; dihitung pada Subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan survei lama Rp10jt ke dalam belanja modal cabang baru.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung keempat metrik utama</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan NPV, IRR, PB, dan PI dari kasus cerita Subbab 14.A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan satu tabel ringkasan empat metrik yang saling konsisten.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi seluruh alat Bab 2–8 pada satu kasus nyata. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada $r=12\%$, $NPV = -140 + 55 a_{\overline{4}|12\%} + 20 v^4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung NPV, lalu PI, PB, dan taksir IRR melalui interpolasi dua titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $r=12\%$: $PV_{\text{masuk}} = 55(3{,}037349) + 20(0{,}635518) = $ Rp179,76jt, sehingga $NPV = +$Rp39,76jt, $PI = 1{,}284$, $PB = 2{,}55$ thn. Latihan: Taksir IRR cabang kopi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan belum memasukkan inflasi khusus (dibahas Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan data Subbab 14.A; dibandingkan di Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan pengembalian modal kerja Rp20jt pada tahun ke-4.</p>
  </details>

  <details>
  <summary><h3>C. Membandingkan dua alternatif bisnis</h3></summary>
  <p><strong>Catatan:</strong> Memilih antara membuka cabang kopi versus membeli kendaraan distribusi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan pilihan terbaik menggunakan aturan <code>max NPV</code> dan mengecek konflik terhadap IRR.</p>
  <h4>Poin bahasan</h4>
  <p>Pembandingan proyek berbeda skala dan berbeda umur. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih proyek dengan NPV (atau EAA bila umur berbeda) tertinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kedua tabel secara berdampingan pada biaya modal yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kendaraan distribusi memberi NPV +Rp22jt (biaya Rp60jt, PI 1,37) sementara cabang kopi memberi NPV +Rp39,76jt (biaya Rp140jt, PI 1,28), pilih cabang kopi bila modal Rp140jt tersedia. Latihan: Bagaimana bila modal terbatas Rp100jt?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penggabungan portofolio saham (milik Buku 21).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 dan Bab 10; ditutup rekomendasi di Subbab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih kendaraan semata-mata karena PI 1,37 lebih tinggi meski modal cukup.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun rekomendasi manajemen</h3></summary>
  <p><strong>Catatan:</strong> Menulis memo singkat siap pakai yang jelas bagi pemilik usaha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan alasan pemilihan, besar nilai tambah, dan titik impas biaya modal.</p>
  <h4>Poin bahasan</h4>
  <p>Komunikasi angka yang jujur, ringkas, dan tidak teknis berlebihan. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cantumkan: pilihan, NPV, IRR, PB, dan asumsi risiko utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dengan keputusan, ikuti dengan tiga angka kunci, tutup dengan risiko utama yang harus diawasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Disarankan membuka cabang kopi (NPV +Rp39,76jt pada $r=12\%$, balik modal 2,55 tahun); awasi risiko penurunan omzet di atas 22%.' Latihan: Tulis memo 3 kalimat untuk alternatif kendaraan.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti rencana bisnis lengkap.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keputusan Subbab 14.C; diperiksa ulang pada Subbab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan rekomendasi tanpa menyebut risiko bila proyeksi arus meleset.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa ulang asumsi cerita</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah angka proyeksi terlalu optimistis sebelum menandatangani investasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan uji pesimistis cepat (-15% arus masuk).</p>
  <h4>Poin bahasan</h4>
  <p>Analisis skenario dasar vs pesimistis. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV_{\text{pesimistis}} = -CF_0 + 0{,}85 \cdot PV_{\text{masuk}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan PV arus masuk dengan $0{,}85$ dan lihat apakah NPV tetap positif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada cabang kopi ($PV_{\text{masuk}} = $ Rp179,76jt), penurunan 15% memberi Rp152,80jt, sehingga NPV masih +Rp12,80jt (cukup tangguh!). Latihan: Hitung penurunan persen maksimum hingga NPV = 0.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis probabilitas distribusi penuh di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; mengantar ke penaksiran kelayakan cepat Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu skenario paling optimistis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir kelayakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menguji kewajaran dan menaksir kelayakan proyek secara cepat menggunakan titik impas PV, batas biaya modal, serta sensitivitas sederhana.</p>

  <details>
  <summary><h3>A. Titik impas PV arus kas tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan arus kas tahunan minimum agar NPV proyek tepat bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $CF_{\min}$ menggunakan faktor anuitas $a_{\overline{n}|r}$.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>financial break-even</em> (bukan sekadar impas akuntansi). Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_{\min} = \dfrac{CF_0}{a_{\overline{n}|r}} = \dfrac{CF_0 \cdot r}{1 - (1+r)^{-n}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi investasi awal $CF_0$ oleh faktor anuitas pada umur $n$ dan biaya modal $r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investasi Rp100jt berumur 3 tahun pada $r=10\%$ ($a_{\overline{3}|10\%} = 2{,}486852$) butuh arus masuk minimal Rp40.211.480/thn agar impas. Latihan: Hitung $CF_{\min}$ bila umur proyek 5 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas titik impas volume unit produksi akuntansi secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji kewajaran target arus kas; dilanjutkan ke Subbab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi Rp100jt dengan 3 tahun (Rp33,3jt) dan mengira itu sudah impas secara ekonomi.</p>
  </details>

  <details>
  <summary><h3>B. Memeriksa batas maksimum investasi awal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung harga beli tertinggi sebuah aset agar NPV tidak jatuh negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menetapkan batas tawar maksimum pada negosiasi akuisisi mesin atau ruko.</p>
  <h4>Poin bahasan</h4>
  <p>Batas atas harga beli $CF_{0,\max} = PV_{\text{masuk}}$. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Proyek tetap layak selama $CF_0 \lt PV_{\text{masuk}}(r)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu PV manfaat bersih, lalu jadikan angka itu plafon harga beli.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A ($r=10\%$), $PV_{\text{masuk}} = Rp111.119.459$, sehingga harga beli mesin tidak boleh melampaui angka tersebut. Latihan: Tentukan batas harga beli bila $r$ dinaikkan ke 12%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan biaya negosiasi atau pajak balik nama.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 15.A; diteruskan ke sensitivitas di Subbab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayar di atas nilai PV manfaat karena terlalu fokus pada nilai nominal masa depan.</p>
  </details>

  <details>
  <summary><h3>C. Sensitivitas satu variabel pada NPV</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar NPV bergeser akibat perubahan 10% pada biaya modal atau arus masuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali variabel mana yang paling menentukan keberhasilan proyek.</p>
  <h4>Poin bahasan</h4>
  <p>Perubahan satu-per-satu (<em>ceteris paribus</em>): $CF_0$, $CF_t$, dan $r$. Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta NPV = \Delta CF_t \cdot v^t$ untuk perubahan satu arus; evaluasi ulang untuk perubahan $r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah satu asumsi sebesar $-10\%$ dan $+10\%$ sambil menahan variabel lain tetap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A, kenaikan $CF_0$ 10% (+Rp10jt) memangkas NPV Rp10jt; penurunan seluruh arus masuk 10% memangkas NPV Rp11,11jt (lebih peka!). Latihan: Hitung dampak kenaikan $r$ dari 10% ke 12%.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis korelasi antar-variabel menggunakan simulasi berada di luar cakupan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi peta risiko kuantitatif; disimpulkan di Subbab 15.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah dua asumsi sekaligus sehingga tidak tahu mana penyebab utama anjloknya NPV.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan kelayakan dengan kategori jelas</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan proyek ke dalam layak kuat, layak tipis (sensitif), atau tidak layak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi catatan kehati-hatian ekstra pada proyek ber-NPV tipis.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kategori: kuat (margin $\gt 15\%$), tipis ($0\%$–$15\%$), dan tolak ($\lt 0\%$). Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan rasio $PI$ dan margin pengaman Subbab 3.D sebagai dasar pelabelan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai proyek layak tipis agar mendapat kajian risiko operasional sebelum disetujui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek dengan $NPV = +$Rp1jt pada investasi Rp100jt ($PI = 1{,}01$) bersifat layak tipis dan rawan rugi bila estimasi meleset 2%. Latihan: Kelompokkan Proyek A dari Bab 2 ke dalam salah satu kategori.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas 15% adalah panduan praktis, bukan aturan hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Subbab 15.A–C; ditutup Subbab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan proyek ber-NPV +Rp500rb setara amannya dengan proyek ber-NPV +Rp30jt.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat uji kelayakan 3 menit</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah sebuah tawaran investasi masuk akal tanpa kalkulasi panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai taksiran kasar PV dan $CF_{\min}$ untuk menyaring tawaran awal.</p>
  <h4>Poin bahasan</h4>
  <p>Penyaringan cepat (<em>back-of-the-envelope check</em>). Sumber: [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan tawaran arus tahunan terhadap patokan $CF_{\min}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung cepat $CF_0 / n$ ditambah bunga kasar $r \cdot CF_0 / 2$ sebagai taksiran awal $CF_{\min}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investasi Rp100jt, 3 thn, $r=10\%$: taksiran kasar $33{,}3 + 5 = 38{,}3$ jt/thn (dekat dengan eksak Rp40,21jt). Latihan: Saring tawaran investasi Rp200jt berumur 4 tahun yang menjanjikan Rp55jt/thn pada $r=12\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Selalu lanjutkan ke perhitungan eksak sebelum keputusan final.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; membuka pembahasan inflasi di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan taksiran kasar sebagai keputusan akhir pembelian aset besar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Penilaian proyek dan inflasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memastikan konsistensi penanganan inflasi dalam NPV menggunakan persamaan Fisher sehingga proyeksi nominal dan riil menghasilkan kesimpulan identik.</p>

  <details>
  <summary><h3>A. Arus nominal vs arus riil</h3></summary>
  <p><strong>Catatan:</strong> Membedakan uang berdaya beli tahun berjalan dari uang berdaya beli tetap tahun dasar $t=0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi arus nominal ke riil menggunakan faktor $(1+\pi)^t$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi indeks inflasi $\pi$; pemisahan efek harga vs efek volume. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CF_t^{\text{riil}} = \dfrac{CF_t^{\text{nominal}}}{(1+\pi)^t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan apakah proyeksi menggunakan harga hari ini (riil) atau harga yang naik tiap tahun (nominal).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus nominal Rp50jt di $t=3$ pada inflasi $\pi = 4\%$ setara daya beli Rp50jt$/1{,}04^3 = $ Rp44.449.818 riil hari ini. Latihan: Ubah arus riil Rp30jt di $t=2$ menjadi nominal pada inflasi 5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas indeks inflasi sektoral berbeda per pos biaya secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Memperbaiki kesalahan Bab 11.C; dipasangkan dengan Fisher di Subbab 16.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan biaya berharga riil dengan pendapatan berharga nominal di satu tabel.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan Fisher untuk biaya modal</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan suku bunga nominal $r_{\text{nom}}$, riil $r_{\text{riil}}$, dan inflasi $\pi$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung secara eksak laju diskonto riil dari laju nominal pasar.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Fisher eksak vs aproksimasi kasar $r_{\text{nom}} - \pi$. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$1 + r_{\text{nom}} = (1 + r_{\text{riil}})(1 + \pi) \implies r_{\text{riil}} = \dfrac{1 + r_{\text{nom}}}{1 + \pi} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai rumus eksak (bukan pengurangan sederhana) agar kesetaraan NPV terjaga sempurna.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $r_{\text{nom}} = 14{,}4\%$ dan $\pi = 4\%$, diperoleh $r_{\text{riil}} = 1{,}144/1{,}04 - 1 = 10.00\%$ (sedangkan aproksimasi memberi $10{,}4\%$). Latihan: Hitung $r_{\text{riil}}$ untuk $r_{\text{nom}} = 12\%$ dan $\pi = 6\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas premi risiko inflasi obligasi pemerintah.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 16.A; dibuktikan ekuivalensinya di Subbab 16.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi $14{,}4\% - 4\% = 10{,}4\%$ sebagai nilai eksak.</p>
  </details>

  <details>
  <summary><h3>C. Bukti kesetaraan NPV nominal dan NPV riil</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kedua jalur memberi hasil NPV tepat sama hingga nol rupiah selisih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung proyek dari jalur nominal maupun riil dan membuktikan keduanya identik.</p>
  <h4>Poin bahasan</h4>
  <p>Pembuktian aljabar $\frac{CF_t^{\text{nom}}}{(1+r_{\text{nom}})^t} = \frac{CF_t^{\text{riil}}}{(1+r_{\text{riil}})^t}$. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV(CF^{\text{nom}}, r_{\text{nom}}) \equiv NPV(CF^{\text{riil}}, r_{\text{riil}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PV satu baris lewat jalur nominal, lalu lewat jalur riil, dan cocokkan hasilnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Arus riil Rp50jt di $t=3$ pada $r_{\text{riil}}=10\%$ memberi PV Rp37.565.740. Jalur nominalnya Rp56.243.200 dibagi $1{,}144^3$ juga tepat Rp37.565.740. Latihan: Buktikan hal sama untuk $t=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyusutan historis tetap bersifat nominal bila ada pajak (diuraikan singkat Subbab 16.D).</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi Bab 16.A–B; diteruskan ke catatan pajak di Subbab 16.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka jalur riil pasti menghasilkan NPV yang lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Catatan inflasi pada proyeksi biaya tetap</h3></summary>
  <p><strong>Catatan:</strong> Mengamati pos kontrak sewa atau penyusutan yang tidak ikut naik sebesar inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jalur nominal ketika ada kontrak tetap berdenominasi rupiah.</p>
  <h4>Poin bahasan</h4>
  <p>Kepraktisan jalur nominal untuk kontrak sewa, cicilan bunga, dan penyusutan pajak. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sebagian arus bernilai nominal tetap, selalu kerjakan di jalur <strong>nominal</strong>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi seluruh pos ke rupiah tahun berjalan lalu diskontokan dengan $r_{\text{nom}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontrak sewa gudang terkunci Rp20jt/thn selama 4 tahun akan kehilangan daya beli riil tiap tahunnya; paling aman langsung didiskonto oleh $r_{\text{nom}}$. Latihan: Jelaskan mengapa jalur nominal lebih minim risiko salah hitung.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuntansi hiperinflasi PSAK 63.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi panduan praktis; ditutup latihan Subbab 16.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan penyusutan pajak tetap di angka historis padahal memakai jalur riil.</p>
  </details>

  <details>
  <summary><h3>E. Latihan NPV dengan inflasi 5%</h3></summary>
  <p><strong>Catatan:</strong> Mengerjakan satu proyek lengkap lewat kedua jalur sebagai bukti penguasaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghindari jebakan ketidaksesuaian inflasi pada proyek 3 tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi konversi arus dan rumus Fisher. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan pasangan <code>(Nominal, r_nom)</code> dan <code>(Riil, r_riil)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa kedua NPV tepat sama hingga pembulatan rupiah terdekat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investasi Rp100jt, arus riil Rp45jt/thn selama 3 tahun, inflasi 5%, $r_{\text{riil}} = 8\% \implies r_{\text{nom}} = 13{,}4\%$. Hasil kedua jalur sama persis, yaitu $NPV = +$Rp15.969.364. Latihan: Ulangi jika inflasi naik menjadi 6% ($r_{\text{nom}} = 14{,}48\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup inflasi mata uang asing/kurs.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; mengarah ke sintesis gabungan kriteria Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan arus dengan inflasi tetapi lupa mengubah $r_{\text{riil}}$ ke $r_{\text{nom}}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan kriteria kelayakan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan NPV, IRR, MIRR (pengantar), PB, DPB, dan PI ke dalam satu kerangka evaluasi keputusan investasi yang koheren.</p>

  <details>
  <summary><h3>A. Matriks perbandingan empat kriteria utama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan NPV, IRR, PB/DPB, dan PI menurut sifat teoretis dan praktisnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi metrik tepat untuk setiap jenis keputusan investasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria: nilai waktu uang, semua arus dihitung, tahan multi-akar, tahan konflik skala, dan cocok untuk penjatahan modal. Sumber: [S1] Broverman (2017) §5.1; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada tabel sifat perbandingan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek syarat setiap keputusan: independen, saling meniadakan, atau terbatas anggaran.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hanya NPV yang lolos empat sifat teoretis sekaligus untuk proyek saling meniadakan tanpa batas dana. Latihan: Tandai sifat mana yang dipenuhi DPB dibanding PB.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kriteria <em>real options</em> tingkat pascasarjana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Bab 2–10; diperkuat pengantar MIRR di Subbab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh metrik dirancang untuk menjawab pertanyaan yang persis sama.</p>
  </details>

  <details>
  <summary><h3>B. Pengantar Modified IRR (MIRR)</h3></summary>
  <p><strong>Catatan:</strong> Memperbaiki asumsi reinvestasi IRR memakai tingkat pembiayaan dan reinvestasi realistis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MIRR dengan membawa seluruh arus positif maju ke $t=n$ pada biaya modal $r$.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $MIRR = (FV_{\text{masuk}} / PV_{\text{keluar}})^{1/n} - 1$; penghapusan masalah multi-IRR. Sumber: [S1] Broverman (2017) §5.1; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MIRR = \left(\dfrac{\sum CF_t^+ (1+r)^{n-t}}{\sum |CF_t^-| (1+r)^{-t}}\right)^{1/n} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akumulasi seluruh arus masuk ke $t=n$, diskonto seluruh arus keluar ke $t=0$, ambil akar ke-$n$, kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A ($r=10\%$): $FV_{\text{masuk}} = 40(1{,}1)^2 + 45(1{,}1) + 50 = $ Rp147,9jt; $MIRR = (147{,}9/100)^{1/3} - 1 = 13{,}93\%$ (lebih realistis dari IRR 15,98%!). Latihan: Hitung MIRR proyek multi-IRR $(-100, +230, -132)$ pada $r=10\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variasi MIRR dengan dua laju bunga berbeda secara luas.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kelemahan reinvestasi Bab 4.D dan multi-IRR Bab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengakumulasi arus positif menggunakan IRR lama alih-alih biaya modal $r$.</p>
  </details>

  <details>
  <summary><h3>C. Resolusi ketika kriteria berbeda suara</h3></summary>
  <p><strong>Catatan:</strong> Menyusun pohon keputusan saat NPV, IRR, PB, dan PI tidak sepakat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan secara terstruktur mengapa satu metrik diutamakan dalam kondisi tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan: tanpa batas modal $\rightarrow$ NPV; batas modal ketat $\rightarrow$ PI + uji kombinasi; risiko likuiditas tinggi $\rightarrow$ cek DPB. Sumber: [S1] Broverman (2017) §5.1; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; alur keputusan 3 cabang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ikuti pohon keputusan dari pertanyaan 'apakah dana terbatas?' lalu 'apakah proyek saling meniadakan?'.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Proyek ber-NPV tertinggi namun DPB melampaui masa kontrak sewa tetap memerlukan tinjauan ulang sebelum diterima. Latihan: Tentukan aturan mana dipakai untuk 3 skenario bisnis berbeda.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti persetujuan komite investasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6, 7, 8, dan 10; ditutup latihan Subbab 17.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil keputusan dengan 'voting' jumlah indikator positif.</p>
  </details>

  <details>
  <summary><h3>D. Latihan kartu skor evaluasi proyek</h3></summary>
  <p><strong>Catatan:</strong> Menyusun satu lembar <em>scorecard</em> terpadu untuk membandingkan tiga proyek kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan menampilkan NPV, IRR, MIRR, PB, DPB, dan PI dalam satu tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Format <em>scorecard</em> eksekutif 6 metrik untuk pengambilan keputusan cepat. Sumber: [S1] Broverman (2017) §5.1; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh metrik dievaluasi pada satu biaya modal $r$ yang konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tiap baris proyek secara urut, beri catatan apabila muncul konflik skala.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kartu skor Proyek A ($r=10\%$): NPV Rp11,12jt, IRR 15,98%, MIRR 13,93%, PB 2,30 thn, DPB 2,70 thn, PI 1,11. Latihan: Lengkapi kartu skor untuk Proyek B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bobot skor kualitatif ESG.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan format pelaporan kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $r$ berbeda untuk menghitung NPV dan MIRR pada proyek yang sama.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa konsistensi seluruh metrik</h3></summary>
  <p><strong>Catatan:</strong> Melakukan uji silang aljabar antar-metrik agar tidak ada kesalahan hitung yang lolos.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan hubungan <code>NPV > 0 <=> IRR > r <=> MIRR > r <=> PI > 1 <=> DPB <= n</code> pada proyek konvensional.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas lima-arah pada arus kas konvensional. Sumber: [S1] Broverman (2017) §5.1; [S2] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika satu saja arah bertentangan (misal <code>NPV > 0</code> tapi <code>PI < 1</code>), pasti terjadi salah hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa kelima tanda secara berurutan pada baris akhir <em>scorecard</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Proyek A semua searah positif (NPV > 0, IRR 15,98% > 10%, MIRR 13,93% > 10%, PI 1,11 > 1, DPB 2,70 < 3). Latihan: Identifikasi metrik mana yang salah hitung bila NPV = +Rp5jt tapi PI = 0,95.</p>
  <h4>Batas Cakupan</h4>
  <p>Aturan arah IRR tidak berlaku untuk proyek non-konvensional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; membuka kajian kasus penuh Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan angka bertentangan tanpa mengecek kembali rumus dasar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus rencana ekspansi usaha</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh perangkat NPV, IRR, MIRR, PB/DPB, PI, inflasi, dan keterbatasan modal dalam satu kajian kasus rencana ekspansi pabrik menengah.</p>

  <details>
  <summary><h3>A. Profil kasus dan data arus kas ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Mengurai rencana penambahan lini produksi 5 tahun lengkap dengan belanja mesin, modal kerja, dan nilai sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun daftar seluruh arus kas relevan dari dokumen rencana ekspansi.</p>
  <h4>Poin bahasan</h4>
  <p>Data investasi mesin, NWC, pendapatan bertumbuh, inflasi, nilai sisa, dan biaya survei historis (<em>sunk cost</em>). Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Horizon $n=5$ tahun, biaya modal nominal $r_{\text{nom}} = 12\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan pos relevan dan coret biaya survei historis sebelum membentuk tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Belanja mesin Rp300jt, NWC Rp40jt ($t=0$, kembali $t=5$), nilai sisa Rp30jt ($t=5$), arus operasi bersih Rp100jt–Rp130jt, survei lama Rp15jt diabaikan. Latihan: Gambar diagram arus kas 5 tahun ekspansi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sumber pendanaan ekuitas vs obligasi secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh konsep Bab 1–17; dihitung di Subbab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan biaya survei lama Rp15jt ke investasi awal.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel proyeksi dan NPV ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung PV tiap tahun, nilai NPV akhir, dan memverifikasi baris terminasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel arus kas ekspansi $t=0..5$ lengkap dengan kolom PV dan PV kumulatif.</p>
  <h4>Poin bahasan</h4>
  <p>Pengisian penuh tabel standar Bab 9 pada kasus ekspansi nyata. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$NPV = -340 + \sum_{t=1}^{4} CF_t v^t + (CF_5 + 70) v^5$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi setiap tahun berurutan dan periksa integritas sudut kanan bawah tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $CF = (-340, 100, 110, 120, 130, 130+70)$ pada $r=12\%$, diperoleh $PV_{\text{masuk}} =$ Rp458,49jt dan $NPV = +$Rp118,49jt. Latihan: Lakukan uji cek silang dengan menghitung $FV_5$ lalu membagi $1{,}12^5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pajak penghasilan dimodelkan sederhana sebagai arus bersih sesudah pajak.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan data Subbab 18.A; dilengkapi metrik lain di Subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan nilai sisa Rp30jt dan pemulihan NWC Rp40jt di $t=5$.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung IRR, MIRR, PB, DPB, dan PI ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Melengkapi seluruh <em>scorecard</em> evaluasi untuk komite investasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi 6 indikator sekaligus dan memeriksa kesesuaian lima arahnya.</p>
  <h4>Poin bahasan</h4>
  <p>Kartu skor lengkap kasus ekspansi; verifikasi konsistensi tanda. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek <code>NPV > 0 <=> IRR > 12% <=> MIRR > 12% <=> PI > 1</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung PI dan PB/DPB dari tabel Subbab 18.B, lalu cari IRR melalui interpolasi linear.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ekspansi menghasilkan NPV positif kuat, PI $\gt  1$, serta IRR $\gt  12\%$ (konsisten lima arah). Latihan: Bandingkan nilai MIRR pada $r=12\%$ dengan IRR yang diperoleh.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti persetujuan pembiayaan bank.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan angka kasus; diuji ketahanannya di Subbab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan IRR di atas 12% tetapi keliru menghitung nilai PI.</p>
  </details>

  <details>
  <summary><h3>D. Analisis sensitivitas dan skenario risiko</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan rencana ekspansi bila arus operasi turun 15% atau biaya modal naik ke 15%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan batas aman proyek terhadap gejolak pasar.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga skenario: dasar ($r=12\%$), bunga naik ($r=15\%$), dan omzet turun (-15%). Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi ulang $NPV$ untuk setiap skenario secara terpisah (<em>ceteris paribus</em>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan tabel skenario 3 baris berisi <code>Skenario</code>, <code>NPV</code>, dan <code>Putusan</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada bunga naik $r=15\%$, $NPV = +$Rp82,80jt; pada omzet turun $-15\%$, $NPV = +$Rp55,68jt — proyek tetap tangguh di atas nol pada kedua uji tekan. Latihan: Cari berapa persen maksimum omzet boleh turun sebelum NPV tepat nol.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi acak Monte Carlo.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengujian risiko Bab 15; dirangkum di Subbab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyajikan skenario dasar kepada direksi.</p>
  </details>

  <details>
  <summary><h3>E. Memo rekomendasi akhir ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh temuan kajian kasus menjadi rekomendasi eksekutif 1 halaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup buku dengan memo keputusan investasi yang terukur, transparan, dan dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur memo: keputusan utama, ringkasan 6 metrik, hasil uji skenario, dan syarat tindak lanjut. Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada sintesis profesional.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan setiap angka dalam memo tepat sama dengan hasil tabel Subbab 18.B–D.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memo akhir: 'Rekomendasikan ekspansi ($NPV = +$Rp118,49jt, $IRR = 23{,}79\%$, $MIRR = 18{,}90\%$, $PI = 1{,}35$, $PB = 3{,}08$ thn, $DPB = 3{,}94$ thn pada $r=12\%$); tetap layak pada $r=15\%$ (Rp82,80jt) dan penurunan omzet 15% (Rp55,68jt).' Latihan: Tulis memo rekomendasi tandingan jika ternyata plafon modal hanya Rp250jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 19; pengukuran return portofolio diserahkan ke Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri Buku 19 secara utuh dan mengarahkan pembaca ke Buku 20 (Pengukuran Return).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rekomendasi terlalu panjang tanpa menyertakan keputusan tegas di paragraf pertama.</p>
  </details>

  <details>
  <summary><h3>F. Pelajaran utama dan transisi ke Buku 20</h3></summary>
  <p><strong>Catatan:</strong> Merangkum benang merah evaluasi proyek sebelum berpindah ke pengukuran kinerja portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan evaluasi proyek tunggal (NPV/IRR) dari pengukuran kinerja dana investasi berarus masuk-keluar investor.</p>
  <h4>Poin bahasan</h4>
  <p>Jembatan konseptual: IRR proyek (Buku 19) berkembang menjadi MWRR/Dollar-Weighted Return (Buku 20). Sumber: [S2] Brealey, Myers, & Allen (2017); [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan dasar tetap sama: $\sum CF_t (1+i)^{-t} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat perbedaan tujuan: proyek menilai keputusan bisnis, MWRR/TWRR menilai kinerja portofolio investor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menjelaskan mengapa manajer dana tidak boleh dinilai hanya dari MWRR saat investor bebas menyetor/menarik uang. Latihan: Sebutkan dua perbedaan proyek pabrik vs reksa dana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh MWRR dan TWRR adalah milik Buku 20.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tuntas Buku 19 dan mengantar langsung ke Buku 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan begitu saja IRR proyek korporasi dengan kinerja manajer investasi.</p>
  </details>

</details>

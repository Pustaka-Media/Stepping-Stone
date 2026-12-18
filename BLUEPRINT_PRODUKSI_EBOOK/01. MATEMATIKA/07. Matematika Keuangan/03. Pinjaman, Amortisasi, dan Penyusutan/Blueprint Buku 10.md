<h1>Pinjaman dan Skedul Angsuran</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. MATEMATIKA | Cabang 07. Matematika Keuangan | Rumpun 03. Pinjaman, Amortisasi, dan Penyusutan | Berkas: <code>Blueprint Buku 10.md</code> | No. Tracker: 229 (Baris 236)</p>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pemodelan matematis pinjaman langsung, persamaan nilai, angsuran tetap, rekurensi skedul, dekomposisi bunga-pokok, saldo tertunggak (metode prospektif dan retrospektif), uang muka dan rasio LTV, masa tenggang, pembayaran <em>balloon</em> dan <em>drop payment</em>, pelunasan dipercepat, skema pokok tetap vs. anuitas, perubahan suku bunga (<em>repricing</em>), perhitungan APR menurut metode aktuaria Regulation Z, aturan klasik <em>Merchant's Rule</em> dan <em>U.S. Rule</em>, audit pembulatan, serta studi kasus KKB dan KPR. Analisis <em>refinancing</em> dan konsolidasi utang tingkat lanjut berada di Buku 11, sedangkan <em>sinking fund</em> dan metode penyusutan aset tetap berada di Buku 12.</p>

<p><strong>Profil Pembaca &amp; Prasyarat:</strong> Mahasiswa matematika keuangan, aktuaria, ekonomi, serta praktisi analis kredit dan perencana keuangan yang telah menguasai nilai waktu uang dasar, bunga majemuk nominal/efektif, dan anuitas dasar.</p>

<h2>Daftar Bab Buku 10</h2>

<ul>
  <li>Bab 1: Anatomi Kontrak Pinjaman, Pokok, dan Konvensi Bunga (5 subbab)</li>
  <li>Bab 2: Persamaan Nilai Pinjaman dan Suku Bunga Periodik (6 subbab)</li>
  <li>Bab 3: Angsuran Tetap (Level-Payment) dan Penentuan Cicilan (5 subbab)</li>
  <li>Bab 4: Skedul Angsuran dan Rekurensi Saldo Pinjaman (5 subbab)</li>
  <li>Bab 5: Dekomposisi Bagian Bunga dan Bagian Pokok Tiap Periode (6 subbab)</li>
  <li>Bab 6: Saldo Pinjaman Tertunggak dengan Metode Prospektif (5 subbab)</li>
  <li>Bab 7: Saldo Pinjaman Tertunggak dengan Metode Retrospektif (5 subbab)</li>
  <li>Bab 8: Kesetaraan Prospektif-Retrospektif dan Rekonsiliasi Audit (5 subbab)</li>
  <li>Bab 9: Pinjaman dengan Uang Muka (Down Payment) dan Rasio LTV (6 subbab)</li>
  <li>Bab 10: Masa Tenggang (Grace Period), Bunga Ditangguhkan, dan Kapitalisasi (5 subbab)</li>
  <li>Bab 11: Pembayaran Balloon dan Drop Payment pada Akhir Tenor (5 subbab)</li>
  <li>Bab 12: Pembayaran Dipercepat, Pelunasan Sebagian, dan Pemangkasan Tenor (5 subbab)</li>
  <li>Bab 13: Pinjaman Pokok Tetap (Equal Principal) vs. Anuitas Tetap (5 subbab)</li>
  <li>Bab 14: Perubahan Suku Bunga (Repricing) dan Suku Bunga Mengambang (5 subbab)</li>
  <li>Bab 15: Biaya Provisi, Administrasi, dan Perhitungan APR Menurut Metode Aktuaria (5 subbab)</li>
  <li>Bab 16: Aturan Merchant's Rule dan U.S. Rule pada Pembayaran Tidak Teratur (5 subbab)</li>
  <li>Bab 17: Konstruksi Tabel Skedul Pinjaman dan Audit Pembulatan Akhir (6 subbab)</li>
  <li>Bab 18: Studi Kasus Kredit Kendaraan Bermotor dan Bunga Flat vs. Efektif (5 subbab)</li>
  <li>Bab 19: Studi Kasus Kredit Pemilikan Rumah (KPR) dan Kemampuan Bayar (DTI) (5 subbab)</li>
  <li>Bab 20: Verifikasi Lintas-Metode, Sensitivitas Total Bunga, dan Panduan Implementasi (5 subbab)</li>
</ul>

<details>
<summary><h2>Bab 1: Anatomi Kontrak Pinjaman, Pokok, dan Konvensi Bunga</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan istilah kontrak, parameter pokok, konvensi tanggal jatuh tempo, dan basis suku bunga sebelum memasuki persamaan nilai.</p>

  <details>
  <summary><h3>A. Pokok pinjaman, pencairan bersih, dan tanggal nilai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan nominal pokok kontrak dari dana bersih yang diterima debitur pada tanggal pencairan serta menetapkan tanggal acuan perhitungan bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Identifikasi nominal pokok bruto ($L$) pada akad kredit.</li>
      <li>Pembedaan dana bersih diterima ($L_{\text{bersih}}$) setelah potongan biaya muka.</li>
      <li>Penetapan tanggal nilai ($t=0$) sebagai titik awal argo bunga pinjaman.</li>
      <li>Pemisahan pencairan tunggal dari pencairan bertahap pada proyek konstruksi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pokok pinjaman $L$ (satuan rupiah) menyatakan nilai awal kewajiban kontraktual pada $t=0$. Dana bersih $L_{\text{bersih}} = L - F$ dengan $F$ sebagai biaya muka yang dipotong langsung saat pencairan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun garis waktu dari $t=0$ hingga $t=n$, catat $L$ sebagai arus masuk debitur, $F$ sebagai arus keluar di $t=0$, dan cocokkan tanggal mulai bunga dengan klausul akad. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kontrak Rp120.000.000,00 dengan potongan provisi 1,5% (Rp1.800.000,00) menghasilkan $L_{\text{bersih}} = \text{Rp118.200.000,00}$, namun kewajiban dasar amortisasi tetap dihitung dari $L = \text{Rp120.000.000,00}$. Latihan: Jika pinjaman Rp85.000.000,00 dikenai potongan administrasi Rp1.275.000,00, tentukan $L_{\text{bersih}}$ dan rasio $F/L$.</p>
  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas struktur nominal awal pada $t=0$; perhitungan suku bunga efektif akibat potongan biaya muka (APR) dibahas terpisah pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi bagi persamaan nilai pinjaman di Bab 2 serta analisis biaya provisi di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung cicilan bulanan dari dana bersih $L_{\text{bersih}}$ alih-alih dari pokok kontrak $L$ ketika provisi dipotong di muka, sehingga cicilan meleset dari tabel resmi bank.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi tanggal jatuh tempo dan periode pembayaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan panjang interval antar-pembayaran ($1/m$ tahun) secara konsisten serta menangani tanggal jatuh tempo pada akhir bulan pendek.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penetapan frekuensi bayar tahunan $m$ (bulanan $m=12$, triwulanan $m=4$, semesteran $m=2$).</li>
      <li>Aturan akhir bulan untuk tanggal 29, 30, dan 31 saat melewati bulan Februari.</li>
      <li>Perbedaan interval reguler dan periode pertama yang lebih pendek atau panjang (<em>odd first period</em>).</li>
      <li>Dampak hari libur perbankan terhadap geseran tanggal setor aktual.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi pembayaran $m \in \{1,2,4,12,26,52\}$ menentukan jumlah periode dalam satu tahun. Panjang periode satuan (<em>unit-period</em>) dilambangkan $\Delta t = 1/m$ tahun sesuai konvensi Regulation Z.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan setiap jatuh tempo $t_k$ untuk $k=1,\dots,n$. Bila kontrak dimulai tanggal 31 Januari dengan pembayaran bulanan, tetapkan konvensi akhir bulan (28/29 Februari, 31 Maret, 30 April) secara seragam. [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kredit 36 bulan yang cair 30 Desember 2026 dengan angsuran tiap akhir bulan memiliki jatuh tempo kedua pada 28 Februari 2027 (bukan tahun kabisat) dan berakhir 30 Desember 2029. Latihan: Tentukan lima tanggal jatuh tempo pertama untuk pinjaman kuartalan yang cair 31 Mei 2027.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas denda keterlambatan harian atau restrukturisasi gagal bayar; fokus terbatas pada penetapan kalender kontraktual reguler.</p>
  <h4>Keterkaitan</h4>
  <p>Mengacu pada penetapan tanggal nilai Bab 1A dan digunakan langsung pada pemilihan suku bunga periodik Bab 2B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap seluruh bulan selalu tepat 30 hari pada perhitungan bunga harian aktual, sehingga terjadi selisih bunga pada Februari dan bulan 31 hari.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi sistem bunga pada kontrak kredit ritel dan korporasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme bunga efektif majemuk, bunga nominal $i^{(m)}$, bunga <em>flat</em>, dan bunga <em>add-on</em> dalam dokumen penawaran pinjaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Bunga efektif periodik $i$ yang bekerja pada sisa saldo berjalan.</li>
      <li>Konversi bunga nominal tahunan $i^{(m)}$ yang dimajemukkan $m$ kali per tahun.</li>
      <li>Struktur bunga <em>flat</em> yang selalu dikalikan pokok awal $L$.</li>
      <li>Implikasi keterbandingan biaya pinjaman lintas lembaga keuangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku bunga nominal tahunan $i^{(m)}$ menghasilkan suku bunga periodik $i = i^{(m)}/m$ dan suku bunga efektif tahunan $i_{\text{eff}} = (1 + i^{(m)}/m)^m - 1$. Suku bunga <em>flat</em> $r_f$ menetapkan beban bunga konstan $L \cdot r_f / m$ per bulan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa klausul akad untuk mengidentifikasi basis perkalian bunga: apakah dikalikan sisa saldo $B_{t-1}$ (efektif/anuitas) atau dikalikan pokok awal $L$ (<em>flat</em>). Konversikan semua penawaran ke $i_{\text{eff}}$ sebelum membandingkan. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tawaran $i^{(12)} = 12\%$ setara dengan $i = 1\%$ per bulan dan $i_{\text{eff}} = (1{,}01)^{12} - 1 \approx 12{,}6825\%$ per tahun. Latihan: Hitung $i_{\text{eff}}$ untuk kredit dengan $i^{(4)} = 10\%$ dan bandingkan dengan $i^{(12)} = 9{,}9\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan penuh kredit kendaraan berbasis bunga <em>flat</em> versus efektif beserta pencarian IRR disajikan pada Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan istilah dasar Bab 1A dengan formulasi persamaan nilai di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan begitu saja bunga nominal $i^{(12)} = 12\%$ dengan bunga efektif tahunan $12\%$, padahal pengmajemukan bulanan menaikkan biaya riil sebesar 0,6825 poin persentase.</p>
  </details>

  <details>
  <summary><h3>D. Hak dan kewajiban pembayaran dalam skema amortisasi langsung</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip dasar pelunasan amortisasi langsung di mana setiap cicilan sekaligus melunasi bunga berjalan dan mengurangi saldo pokok.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Posisi hukum debitur dan kreditur atas jadwal arus kas yang mengikat.</li>
      <li>Urutan alokasi setiap pembayaran masuk: bunga jatuh tempo lebih dahulu, lalu reduksi pokok.</li>
      <li>Syarat keberhasilan pelunasan tepat nol pada akhir tenor $t=n$.</li>
      <li>Perbedaan mendasar amortisasi langsung dari skema <em>sinking fund</em>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam amortisasi langsung, pembayaran $R_t$ pada periode $t$ dipecah menjadi bagian bunga $I_t = i B_{t-1}$ dan bagian pokok $P_t = R_t - I_t$, dengan saldo baru $B_t = B_{t-1} - P_t$ dan kondisi batas $B_n = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi setiap perjanjian pinjaman dengan tiga syarat: (1) $B_0 = L$, (2) $I_t$ dibayar tuntas tiap periode sehingga tidak menumpuk di luar kesepakatan, dan (3) $\sum_{t=1}^{n} P_t = L$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp50.000.000,00 berbunga $i=1\%$ per bulan dengan pembayaran bulan pertama Rp2.500.000,00 mengalokasikan $I_1 = \text{Rp500.000,00}$ untuk bunga dan $P_1 = \text{Rp2.000.000,00}$ untuk pokok, sehingga $B_1 = \text{Rp48.000.000,00}$. Latihan: Hitung $I_2$, $P_2$, dan $B_2$ bila $R_2 = \text{Rp2.500.000,00}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema <em>sinking fund</em> (tabungan pelunasan terpisah dengan bunga berbeda) berada di luar cakupan buku ini dan dibahas pada Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi anatomi kontrak Bab 1 dan menjadi pengantar bagi Bab 4 (skedul angsuran) serta Bab 5 (dekomposisi bunga-pokok).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi pokok lebih dahulu sebelum menghitung bunga berjalan, sehingga total bunga selama tenor menjadi terlalu kecil dan melanggar definisi amortisasi baku.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa pemodelan awal sebelum menyusun skedul pinjaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun daftar periksa input wajib agar model matematis pinjaman bebas dari ambiguitas kontrak dan siap diverifikasi ulang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Kelengkapan enam parameter utama: $L$, $i^{(m)}$, $m$, $n$, tanggal cair, dan $F$.</li>
      <li>Konfirmasi aturan pembulatan sen/rupiah serta perlakuan sisa pembulatan pada angsuran terakhir.</li>
      <li>Verifikasi keberadaan uang muka, masa tenggang, atau <em>balloon payment</em>.</li>
      <li>Pencatatan asumsi basis hari (30/360, <em>actual/365</em>, atau <em>actual/360</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Basis hari $\text{DCF} = d / D$ dengan $d$ jumlah hari dalam periode dan $D \in \{360, 365, 366\}$. Parameter wajib direkam dalam vektor kontrak $\theta = (L, i^{(m)}, m, n, F, \text{DCF})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum menghitung satu pun angka di lembar kerja, isi seluruh komponen $\theta$, tandai parameter implisit dengan sumber dokumen resminya, dan uji konsistensi satuan waktu antara $i$ dan $n$. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Vektor kontrak KPR $\theta = (\text{Rp600.000.000,00},\ 9\%,\ 12,\ 180,\ \text{Rp6.000.000,00},\ \text{bulanan reguler})$ memaksa $i = 0{{,}}75\%$ per bulan dan $n=180$ bulan. Latihan: Susun vektor $\theta$ lengkap untuk kredit usaha 4 tahun dengan pembayaran semesteran dan provisi 0,75%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penilaian risiko kredit atau skor kelayakan debitur (SLIK); cakupan dibatasi pada parameter matematis skedul.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1 dan menjadi gerbang masukan bagi perumusan persamaan nilai di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan tenor tahunan $T=5$ langsung ke dalam rumus angsuran bulanan tanpa mengalikan $n = 12T = 60$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Persamaan Nilai Pinjaman dan Suku Bunga Periodik</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan fondasi matematis persamaan nilai di $t=0$ dan $t=n$ beserta penyelarasan frekuensi bunga terhadap periode pembayaran.</p>

  <details>
  <summary><h3>A. Prinsip persamaan nilai pada titik evaluasi $t=0$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan persamaan kesetimbangan antara nilai pinjaman di $t=0$ dan jumlah nilai sekarang seluruh pembayaran masa depan.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Aksioma ekuivalensi nilai waktu uang pada satu tanggal fokal.</li>
      <li>Representasi faktor diskonto $v = (1+i)^{-1}$ untuk setiap arus kas $R_t$.</li>
      <li>Formulasi umum untuk pembayaran seragam maupun pembayaran berubah-ubah.</li>
      <li>Interpretasi ekonomis residu nol saat seluruh cicilan didiskontokan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor diskonto periodik $v = (1+i)^{-1}$. Persamaan nilai pinjaman di $t=0$ berbentuk $L = \sum_{t=1}^{n} R_t v^t$ untuk seluruh $t=1,\dots,n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan tanggal fokal $t=0$, tentukan suku bunga periodik $i$ yang selaras dengan frekuensi pembayaran, kalikan tiap $R_t$ dengan $v^t$, lalu selesaikan parameter yang belum diketahui. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp10.000.000,00 dilunasi dengan dua pembayaran: Rp5.000.000,00 di $t=1$ dan $X$ di $t=2$ pada $i=10\%$ per tahun. Persamaan $10 = 5/1{,}1 + X/1{,}21$ memberi $X = \text{Rp6.600.000,00}$. Latihan: Hitung $X$ bila $t=2$ bernilai dua kali pembayaran $t=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku ketika suku bunga $i$ tetap sepanjang tenor; kasus suku bunga berubah (<em>repricing</em>) dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Membangun di atas parameter $\theta$ Bab 1E dan mendasari rumus anuitas tetap Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan arus kas berbeda waktu secara langsung tanpa faktor diskonto $v^t$, sehingga menyamakan Rp1 juta hari ini dengan Rp1 juta dua tahun mendatang.</p>
  </details>

  <details>
  <summary><h3>B. Penyelarasan frekuensi majemuk dan frekuensi pembayaran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengonversi suku bunga nominal berfrekuensi $p$ per tahun ke suku bunga periodik efektif yang cocok dengan pembayaran berfrekuensi $m$ per tahun.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Kasus selaras $p = m$ versus kasus tidak selaras $p \neq m$.</li>
      <li>Identitas ekuivalensi $(1 + j)^m = (1 + i^{(p)}/p)^p$.</li>
      <li>Penerapan pada KPR yang memiliki bunga majemuk semesteran tetapi cicilan bulanan.</li>
      <li>Pencegahan kesalahan pembagian linear $i^{(p)}/m$ ketika $p \neq m$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku bunga efektif per periode pembayaran: $j = (1 + i^{(p)}/p)^{p/m} - 1$, di mana $p$ frekuensi majemuk tahunan dan $m$ frekuensi pembayaran tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung lebih dahulu basis efektif tahunan $i_{\text{eff}} = (1 + i^{(p)}/p)^p - 1$, kemudian tarik akar ke-$m$: $j = (1+i_{\text{eff}})^{1/m} - 1$. Gunakan $j$ di seluruh rumus anuitas. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bunga nominal semesteran $i^{(2)} = 10\%$ dengan cicilan bulanan ($m=12$) memberi $j = (1{,}05)^{2/12} - 1 \approx 0{{,}}816485\%$ per bulan (bukan $10\%/12 = 0{{,}}833333\%$). Latihan: Cari suku bunga kuartalan ekuivalen dari $i^{(12)} = 9\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konversi suku bunga kontinu ($\delta$) secara mendalam karena berada di cabang teori nilai waktu uang (Buku 01-05).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan penting dari klasifikasi bunga Bab 1C ke perhitungan cicilan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $i^{(2)} = 10\%$ langsung dengan $12$ untuk cicilan bulanan, yang mengakibatkan suku bunga efektif tahunan membengkak menjadi $10{,}471\%$ alih-alih $10{,}25\%$.</p>
  </details>

  <details>
  <summary><h3>C. Anuitas biasa (akhir periode) vs. anuitas di muka (awal periode)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan struktur arus kas pembayaran akhir periode (<em>ordinary annuity</em>) dari pembayaran awal periode (<em>annuity-due</em>) dan dampaknya terhadap nilai sekarang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi $a_{\overline{n}|i}$ untuk pembayaran di $t=1,2,\dots,n$.</li>
      <li>Definisi $\ddot{a}_{\overline{n}|i} = (1+i) a_{\overline{n}|i}$ untuk pembayaran di $t=0,1,\dots,n-1$.</li>
      <li>Pengaruh pembayaran awal di $t=0$ yang langsung memangkas saldo pokok.</li>
      <li>Contoh kontrak di dunia nyata: cicilan KPR standar vs. sewa guna usaha (<em>leasing</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai sekarang anuitas biasa: $a_{\overline{n}|i} = (1 - v^n)/i$. Nilai sekarang anuitas di muka: $\ddot{a}_{\overline{n}|i} = (1+i) a_{\overline{n}|i} = 1 + a_{\overline{n-1}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah angsuran pertama jatuh tempo pada saat serah terima ($t=0$) atau satu periode kemudian ($t=1$). Jika di $t=0$, bagi $L$ dengan $\ddot{a}_{\overline{n}|i}$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L = \text{Rp100.000.000,00}$, $i=1\%$, $n=24$: skema akhir periode memberi $R = Rp4.707.347,22$, sedangkan skema awal periode memberi $R_{\text{due}} = Rp4.660.739,82$. Latihan: Hitung selisih total kas yang dibayarkan selama 24 bulan antara keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada aplikasi pinjaman; penurunan deret geometri lengkap untuk $a_{\overline{n}|i}$ dan $\ddot{a}_{\overline{n}|i}$ telah dibahas pada Buku 06-07.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas persamaan nilai Bab 2A untuk langsung dipakai dalam Bab 3 dan studi kasus <em>leasing</em> kendaraan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $a_{\overline{n}|i}$ pada kontrak <em>in-advance</em> (pembayaran pertama saat pencairan), sehingga debitur membayar lebih mahal sebesar faktor $(1+i)$.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan sisa masa angsuran $n$ melalui logaritma</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyelesaikan jumlah periode pelunasan $n$ ketika pokok $L$, cicilan $R$, dan suku bunga $i$ telah diketahui beserta syarat kelayakan $R > iL$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penurunan bentuk tertutup $n = -\ln(1 - iL/R)/\ln(1+i)$.</li>
      <li>Syarat matematis keberadaan solusi berhingga: $R > iL$.</li>
      <li>Makna finansial bila $R = iL$ (perpetuitas bunga saja) dan $R \lt iL$ (amortisasi negatif).</li>
      <li>Penanganan nilai $n$ pecahan melalui pembayaran penutup (<em>drop payment</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $R > iL$ dan $i > 0$, persamaan $L = R (1-(1+i)^{-n})/i$ menghasilkan $n = -\ln(1 - iL/R)/\ln(1+i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertama uji apakah $R > iL$. Jika terpenuhi, hitung rasio $iL/R \in (0,1)$, evaluasi logaritma natural, lalu pisahkan bagian bulat $\lfloor n \rfloor$ dan sisa pecahan. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp50.000.000,00 pada $i=1\%$ per bulan ($iL = \text{Rp500.000,00}$) dengan kemampuan bayar $R = \text{Rp2.000.000,00}$ memberi $n = -\ln(0{{,}}75)/\ln(1{,}01) \approx 28{,}91$ bulan. Artinya 28 cicilan penuh ditambah 1 cicilan penutup di bulan ke-29. Latihan: Cari $n$ bila $R$ dinaikkan menjadi Rp2.500.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur detail penetapan <em>drop payment</em> maupun <em>balloon payment</em> dari nilai $n$ pecahan dikembangkan penuh pada Bab 11.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemecahan variabel $(L, R, n, i)$ dari persamaan nilai Bab 2A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus logaritma saat $R \le iL$, sehingga muncul argumen $\ln$ non-positif (tak terdefinisi) karena cicilan tak cukup menutup bunga bulan pertama.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan pokok maksimum pinjaman dari kapasitas angsuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung plafon pinjaman terbesar $L_{\max}$ yang dapat ditanggung debitur berdasarkan batas cicilan periodik $R_{\max}$, suku bunga $i$, dan tenor $n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pembalikan persamaan nilai menjadi $L_{\max} = R_{\max} \cdot a_{\overline{n}|i}$.</li>
      <li>Sensitivitas $L_{\max}$ terhadap perubahan suku bunga sebesar 100 bps (1%).</li>
      <li>Perbedaan dampak perpanjangan tenor pada pinjaman jangka pendek versus jangka panjang.</li>
      <li>Pemanfaatan praktis saat simulasi awal plafon KPR atau kredit modal kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan batas cicilan $R_{\max}$ per periode, plafon maksimum dinyatakan oleh $L_{\max} = R_{\max} (1 - (1+i)^{-n})/i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dahulu $R_{\max}$ bersih setelah menyisihkan kewajiban lain, masukkan $i$ dan $n$ yang sesuai, lalu evaluasi $a_{\overline{n}|i}$ dan kalikan dengan $R_{\max}$. Uji juga skenario kenaikan bunga $+1\%$ hingga $+2\%$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika debitur sanggup menyisihkan $R_{\max} = \text{Rp5.000.000,00}$ per bulan pada $i=0{{,}}75\%$ ($9\%$ p.a.) selama $n=180$ bulan, maka $a_{\overline{180}|0{,}0075} \approx 98{,}593409$ dan $L_{\max} \approx \text{Rp492.967.043,72}$. Latihan: Hitung penurunan $L_{\max}$ jika suku bunga naik menjadi $10{,}5\%$ p.a. ($i=0{{,}}875\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Batasan regulasi rasio utang terhadap pendapatan (DTI/DBR) perbankan dan uji stres rumah tangga dikaji pada Bab 19.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan rumus $a_{\overline{n}|i}$ Bab 2C untuk mengantar analisis kemampuan bayar di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan langsung $R_{\max} \times n$ sebagai plafon pinjaman, padahal hasil kali itu mencampur pokok dan total bunga yang akan dibayarkan.</p>
  </details>

  <details>
  <summary><h3>F. Menghitung nilai masa depan dan persamaan nilai di $t=n$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesetaraan antara persamaan nilai di $t=0$ dan persamaan nilai di $t=n$ sebagai alat verifikasi mandiri.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Akumulasi pokok awal menjadi $L(1+i)^n$ pada akhir tenor.</li>
      <li>Akumulasi seluruh angsuran menjadi $R s_{\overline{n}|i}$ di $t=n$.</li>
      <li>Bukti aljabar hubungan $s_{\overline{n}|i} = (1+i)^n a_{\overline{n}|i}$.</li>
      <li>Pemanfaatan nilai akhir sebagai uji konsistensi kedua terhadap perhitungan $L$ atau $R$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Nilai akumulasi anuitas biasa: $s_{\overline{n}|i} = ((1+i)^n - 1)/i$. Persamaan nilai di $t=n$ menyatakan $L(1+i)^n = R s_{\overline{n}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan kedua ruas persamaan nilai $t=0$ dengan faktor $(1+i)^n$. Evaluasi sisi kiri dan sisi kanan secara terpisah untuk memastikan selisih numeriknya berada dalam toleransi pembulatan. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L = \text{Rp100.000.000,00}$, $i=1\%$, $n=24$, dan $R = Rp4.707.347,22$: $L(1{,}01)^{24} = \text{Rp126.973.464,85}$, sedangkan $R s_{\overline{24}|0{,}01} = \text{Rp126.973.464,85}$. Selisih nol mengonfirmasi ketepatan $R$. Latihan: Verifikasi cicilan $L = \text{Rp40.000.000,00}$, $i=0{,}8\%$, $n=12$ pada titik $t=12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan rekonsiliasi saldo per periode yang akan diulas pada Bab 4 dan Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2 dengan mekanisme cek silang sebelum masuk ke teknik penentuan angsuran tetap Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan pengmajemukan pokok $L$ dengan $(1+i)^n$ di ruas kiri sehingga membandingkan $L$ secara keliru dengan $R s_{\overline{n}|i}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Angsuran Tetap (Level-Payment) dan Penentuan Cicilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas faktor pemulihan modal, pembulatan angsuran, total beban bunga, sensitivitas suku bunga, dan verifikasi lembar kerja.</p>

  <details>
  <summary><h3>A. Rumus angsuran tetap (level-payment) dan faktor pemulihan modal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan menafsirkan faktor pemulihan modal (<em>capital recovery factor</em>) untuk menentukan besaran cicilan tetap tiap periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi faktor pemulihan modal $\text{CRF}(i,n) = 1 / a_{\overline{n}|i}$.</li>
      <li>Pemecahan $\text{CRF}(i,n) = i + 1/s_{\overline{n}|i}$ sebagai bunga periodik ditambah komponen pemulihan pokok.</li>
      <li>Penggunaan praktis ketika hanya tersedia tabel faktor atau fungsi <code>PMT</code>.</li>
      <li>Perilaku batas saat $i \to 0^+$ menuju $1/n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Angsuran tetap: $R = L \cdot i/(1-(1+i)^{-n}) = L \cdot (i + 1/s_{\overline{n}|i})$. Pada $i=0$, digunakan batas limit $R = L/n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi $L, i, n$, hitung faktor diskonto $v^n = (1+i)^{-n}$, hitung $\text{CRF} = i/(1-v^n)$, lalu kalikan dengan $L$. Periksa bahwa $R > iL$ untuk setiap $i > 0$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$ memiliki $\text{CRF} = 0{,}0470734722$, sehingga $R = Rp4.707.347,22$. Nilai ini terurai menjadi bunga periodik $iL = \text{Rp1.000.000,00}$ plus komponen $L/s_{\overline{24}|0{,}01} = \text{Rp3.707.347,22}$. Latihan: Buktikan secara numerik bahwa $i + 1/s_{\overline{12}|0{,}015} = 1/a_{\overline{12}|0{,}015}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan <em>sinking fund</em> sebagai rekening tabungan terpisah berada di Buku 12; identitas $1/s_{\overline{n}|i}$ di sini murni dekomposisi aljabar.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2C ke aplikasi spesifik perhitungan cicilan konstan dan menjadi input utama skedul Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rumus penyebut sebagai $(1+i)^n - 1$ tanpa menyertakan $(1+i)^n$ di pembilang, sehingga angka cicilan keluar jauh terlalu kecil.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung angsuran dalam presisi penuh vs. dibulatkan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur dampak pembulatan angsuran ke kelipatan rupiah, ratusan, atau ribuan terhadap saldo akhir $B_n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Perbedaan cicilan eksak (floating-point) versus cicilan tertera kontrak (bulat).</li>
      <li>Arah bias kumulatif saat cicilan dibulatkan ke bawah dibanding ke atas.</li>
      <li>Korelasi antara frekuensi $n$ panjang dan besarnya penyimpangan saldo akhir.</li>
      <li>Strategi penyesuaian khusus pada angsuran terakhir $R_n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $R^* = \text{round}(R, \Delta)$ dengan selisih $\varepsilon = R^* - R$, maka saldo sisa akhir akibat pembulatan konstan sebesar $B_n = -\varepsilon \cdot s_{\overline{n}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R$ dengan presisi penuh (minimal 10 digit di belakang koma), tentukan nilai bulat $R^*$ sesuai kebijakan bank, lalu evaluasi $-\varepsilon s_{\overline{n}|i}$ untuk memprediksi penyesuaian cicilan terakhir $R_n = R^* + B_n$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $R = \text{Rp4.707.347,22}$, jika bank membulatkan ke bawah menjadi $R^* = \text{Rp4.707.347,00}$ ($\varepsilon = -0{,}22$), maka pada $n=24$ dan $i=1\%$ residu akhir adalah $0{,}22 \times 26{,}973465 = \text{Rp5,93}$. Latihan: Hitung penyesuaian $R_{120}$ jika cicilan KPR dibulatkan ke atas Rp150,00 pada $i=0{{,}}75\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail tata cara audit pembulatan baris demi baris di lembar kerja disusun lengkap pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kesadaran numerik sebelum menyusun tabel skedul Bab 4 dan Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan suku bunga periodik $i$ menjadi 2 angka desimal (misal $0{{,}}83\%$ menggantikan $0{{,}}833333\%$), yang menimbulkan kesalahan saldo jauh lebih besar daripada membulatkan $R$.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung total pembayaran dan total beban bunga selama tenor</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memformulasikan total kas keluar $nR$ serta total bunga kumulatif $I_{\text{tot}} = nR - L$ sebagai metrik biaya pinjaman makro.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Hubungan identitas antara total pembayaran, pokok awal, dan total bunga.</li>
      <li>Rasio total bunga terhadap pokok pinjaman ($I_{\text{tot}}/L$).</li>
      <li>Mengapa perpanjangan tenor menurunkan cicilan bulanan tetapi melambungkan $I_{\text{tot}}$.</li>
      <li>Evaluasi cepat menggunakan kurva biaya bunga terhadap $n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total pembayaran kumulatif: $T = nR$. Total bunga kumulatif: $I_{\text{tot}} = nR - L = L (ni/(1 - (1+i)^{-n}) - 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Setelah $R$ ditemukan, hitung $T = nR$, kurangkan $L$ untuk memperoleh $I_{\text{tot}}$, lalu hitung rasio $I_{\text{tot}}/L$ untuk membandingkan opsi tenor secara objektif. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp100.000.000,00 dengan $i=1\%$ per bulan: pada $n=24$, $R=Rp4.707.347,22$ dan $I_{\text{tot}} = Rp12.976.333,34$. Bila tenor digandakan ke $n=48$, $R=Rp2.633.383,54$ namun $I_{\text{tot}} = Rp26.402.410,07$. Latihan: Hitung persentase kenaikan $I_{\text{tot}}$ saat tenor naik dari 24 ke 48 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan faktor nilai waktu uang (NPV) atas perbedaan profil arus kas antar-tenor; perbandingan NPV dibahas pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan indikator biaya makro yang nantinya dicocokkan dengan jumlah kolom bunga pada skedul Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan tenor lebih panjang pasti lebih menguntungkan semata-mata karena angsuran bulanannya lebih ringan, tanpa meninjau lonjakan $I_{\text{tot}}$.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir perubahan cicilan akibat pergeseran suku bunga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur sensitivitas $\Delta R$ saat suku bunga bergeser sebesar beberapa <em>basis points</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Aproksimasi perubahan cicilan menggunakan selisih diskret $\Delta R = R(i+\Delta i) - R(i)$.</li>
      <li>Pengertian satuan <em>basis point</em> (1 bps = 0,01% = 0,0001).</li>
      <li>Perbandingan sensitivitas bunga antara pinjaman bertenor pendek dan panjang.</li>
      <li>Kegunaan praktis untuk pengujian stres anggaran debitur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pergeseran $\Delta i$ kecil, perubahan absolut dihitung melalui $\Delta R = L[\text{CRF}(i+\Delta i, n) - \text{CRF}(i, n)]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung cicilan dasar $R(i)$, lalu ulangi perhitungan dengan $i+0{,}001$ (atau kenaikan 100 bps tahunan, yaitu $\Delta i = 0{{,}}01/12$). Hitung selisih nominal dan persentase perubahan cicilan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $L=\text{Rp500.000.000,00}$, $n=180$ bulan, bunga $9\%$ p.a. ($i=0{,}75\%$) memberi $R=Rp5.071.332,92$. Kenaikan 100 bps ke $10\%$ p.a. menaikkan $R$ ke Rp5.373.025,59 (naik Rp301.692,67/bulan). Latihan: Ulangi perhitungan untuk $n=60$ bulan dan bandingkan sensitivitasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian ulang cicilan berdasarkan saldo tersisa di tengah tenor (<em>mid-term repricing</em>); mekanisme itu dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis uji stres yang akan diterapkan pada KPR Bab 19 dan analisis sensitivitas Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kenaikan suku bunga 1% (dari 9% ke 10%) otomatis menaikkan cicilan bulanan tepat 1%, padahal kenaikan persentasenya jauh lebih besar akibat bunga majemuk.</p>
  </details>

  <details>
  <summary><h3>E. Validasi cepat rumus cicilan melalui kalkulator finansial dan lembar kerja</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghindari kesalahan tanda arus kas dan mode <code>BEGIN</code>/<code>END</code> pada kalkulator finansial serta fungsi <code>PMT</code> di Excel/Google Sheets.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Konvensi tanda arus kas (<code>PV</code> positif vs. <code>PMT</code> negatif) pada <code>PMT(rate, nper, pv, fv, type)</code>.</li>
      <li>Pengaturan <code>type=0</code> (<code>END</code>) untuk anuitas biasa versus <code>type=1</code> (<code>BEGIN</code>) untuk anuitas di muka.</li>
      <li>Uji silang hasil lembar kerja dengan formula eksplisit manual.</li>
      <li>Pengamanan terhadap parameter <code>P/Y</code> dan <code>C/Y</code> tersembunyi pada kalkulator finansial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam lembar kerja berlaku <code>PMT(i, n, L, 0, 0) = -R</code>. Untuk anuitas di muka berlaku <code>PMT(i, n, L, 0, 1) = -R / (1+i)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu jalankan satu kasus uji baku ($L=100\text{ jt}, i=1\%, n=24$) setiap kali membuka templat baru; pastikan keluaran tepat Rp4.707.347,22 sebelum memasukkan data kontrak nyata. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memasukkan <code>=PMT(9%/12, 180, 500000000, 0, 0)</code> menghasilkan <code>-Rp5.071.332,76</code>. Mengubah argumen terakhir ke <code>1</code> menghasilkan <code>-Rp5.033.580,91</code>. Latihan: Tulis formula Excel untuk menghitung $L_{\max}$ dari cicilan Rp3.500.000,00, bunga $8{,}4\%$ p.a., tenor 10 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada validasi parameter masukan fungsi standar; tidak membangun skrip makro VBA atau otomatisasi perbankan skala penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan manual Bab 3A-3D sebelum merakit tabel baris penuh di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan kalkulator BA II Plus pada mode <code>BGN</code> dari latihan sebelumnya atau lupa mengganti <code>P/Y=12</code> sehingga hasil cicilan salah sebesar faktor $(1+i)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Skedul Angsuran dan Rekurensi Saldo Pinjaman</h2></summary>
<p><strong>Catatan:</strong> Bab ini merancang arsitektur tabel skedul angsuran baku, persamaan rekurensi maju-mundur, serta empat cek integritas tabel.</p>

  <details>
  <summary><h3>A. Struktur kolom wajib dalam tabel skedul angsuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tata letak tabel amortisasi baku yang memuat seluruh besaran rekurensi serta mudah diaudit oleh pihak ketiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Enam kolom minimal: Periode ($t$), Saldo Awal ($B_{t-1}$), Pembayaran ($R_t$), Bunga ($I_t$), Pokok ($P_t$), dan Saldo Akhir ($B_t$).</li>
      <li>Kolom tambahan opsional untuk audit: Bunga Kumulatif dan Pokok Kumulatif.</li>
      <li>Penempatan baris $t=0$ khusus untuk mencatat saldo awal $B_0 = L$.</li>
      <li>Pemisahan tegas antara sel input asumsi dan sel formula turunan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap baris $t \ge 1$ berlaku empat persamaan: $I_t = i B_{t-1}$, $P_t = R_t - I_t$, $B_t = B_{t-1} - P_t$, serta identitas cek $R_t = I_t + P_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bentuk header 6 kolom di atas baris $t=0$, isi $B_0 = L$ hanya di kolom Saldo Akhir baris $t=0$, kemudian tarik formula rekurensi ke bawah sampai baris $t=n$ dan tambahkan baris <code>TOTAL</code>. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp12.000.000,00, $i=1\%$, $n=3$ memiliki $R = \text{Rp4.080.267,20}$. Baris $t=1$: $B_0=12.000.000$, $I_1=120.000$, $P_1=3.960.267,20$, $B_1=8.039.732,80$. Latihan: Lengkapi baris $t=2$ dan $t=3$ hingga $B_3=0{,}00$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bab ini membahas konsep dan konstruksi dasar tabel; otomasi audit pembulatan dan rekonsiliasi massal dikaji pada Bab 17.</p>
  <h4>Keterkaitan</h4>
  <p>Mewujudkan keluaran $R$ dari Bab 3 menjadi deret saldo per periode yang akan dianalisis sifatnya pada Bab 5-8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan baris $t=0$ atau menimpa formula $B_t$ dengan angka manual sehingga koreksi satu parameter di atas tidak merambat ke seluruh tabel.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme rekurensi saldo pinjaman $B_t$ antar-periode</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menurunkan dan memverifikasi persamaan rekurensi maju dan mundur yang mengikat dua saldo berurutan $B_{t-1}$ dan $B_t$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Rekurensi maju: $B_t = B_{t-1}(1+i) - R_t$.</li>
      <li>Rekurensi mundur: $B_{t-1} = (B_t + R_t) v$.</li>
      <li>Kesesuaian bentuk rekurensi dengan pemisahan bunga-pokok $B_t = B_{t-1} - (R_t - iB_{t-1})$.</li>
      <li>Penerapan rekurensi mundur saat hanya saldo akhir atau cicilan penutup yang diketahui.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan beda linear orde pertama: $B_t = (1+i) B_{t-1} - R_t$, dengan kondisi awal $B_0 = L$ dan kondisi terminal $B_n = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rekurensi maju untuk membangun tabel dari atas ke bawah; gunakan rekurensi mundur untuk memeriksa satu baris tertentu atau mengembalikan nilai $B_{n-1} = R_n v$ langsung dari pembayaran terakhir. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika pembayaran terakhir pada $i=1\%$ adalah $R_{24}=\text{Rp4.707.347,22}$ dengan $B_{24}=0$, maka rekurensi mundur langsung memberi $B_{23} = 4.707.347{,}22 / 1{,}01 = \text{Rp4.660.739,82}$. Latihan: Hitung $B_{22}$ mundur satu langkah lagi dari $B_{23}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekurensi ini berlaku untuk skema bunga periodik konstan; kasus suku bunga berubah per periode membutuhkan $i_t$ bertanda waktu (Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi bukti perantara langsung menuju metode saldo prospektif (Bab 6) dan retrospektif (Bab 7).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan rekurensi sebagai $B_t = B_{t-1} - R_t$ tanpa menambahkan faktor bunga $(1+i)$ atau mengurangkan $I_t$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun baris pembuka ($t=1$) dan baris penutup ($t=n$)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memverifikasi sifat khusus baris pertama dan baris terakhir skedul amortisasi, terutama hubungan $P_n = R_n v$ dan $I_n = R_n (1-v)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pada $t=1$, beban bunga selalu mencapai titik tertinggi: $I_1 = iL$.</li>
      <li>Pada $t=n$, pokok yang dilunasi tepat sama dengan saldo awal periode terakhir: $P_n = B_{n-1}$.</li>
      <li>Identitas cepat baris akhir untuk angsuran tetap: $P_n = R v$ dan $I_n = R(1-v) = i P_n$.</li>
      <li>Verifikasi bahwa total seluruh baris $P_t$ tepat sama dengan $L$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk anuitas tetap: $I_1 = iL$, $P_1 = R - iL = R v^n$, sedangkan $P_n = B_{n-1} = R v$ dan $I_n = R(1 - v)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_1 = R v^n$ dan $P_n = R v$ secara mandiri lalu cocokkan dengan baris pertama dan baris terakhir tabel skedul. Pastikan $B_{n-1} - P_n = 0{,}00$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$, dan $R=Rp4.707.347,22$: $I_1=\text{Rp1.000.000,00}$, $P_1=\text{Rp3.707.347,22}$; di baris akhir $P_{24} = R/1{,}01 = \text{Rp4.660.739,82}$ dan $I_{24} = \text{Rp46.607,40}$. Latihan: Verifikasi rasio $P_{24} / P_1$ sama dengan $(1{,}01)^{23}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas $P_t = R v^{n-t+1}$ tidak berlaku bila terdapat <em>balloon payment</em> atau <em>drop payment</em> yang mengubah ukuran $R_n$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar pembuktian umum deret geometrik bagian pokok pada Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada bulan terakhir bunga menjadi tepat nol ($I_n=0$); padahal bunga bulan terakhir masih dibebankan atas saldo $B_{n-1}$.</p>
  </details>

  <details>
  <summary><h3>D. Membaca dinamika penurunan saldo dan titik lintas separuh pokok</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan periode $t^*$ ketika sisa saldo pinjaman tepat turun di bawah separuh pokok awal ($B_{t^*} \le L/2$).</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Bentuk kurva saldo $B_t$ yang cekung ke bawah (menurun lambat di awal, curam di akhir).</li>
      <li>Menaksir $t^*$ dengan menyamakan $a_{\overline{n-t}|i} = 0{,}5 a_{\overline{n}|i}$.</li>
      <li>Mengapa pada KPR tenor panjang separuh pokok baru lunas jauh setelah separuh waktu berjalan.</li>
      <li>Pemanfaatan informasi titik lintas bagi debitur yang merencanakan penjualan aset.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik lintas separuh pokok memenuhi $B_{t^*} = L/2$, sehingga $t^* = n + \ln((1 + v^n)/2) / \ln(1+i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $n$ dan $i$ ke formula $t^*$, lalu bulatkan ke atas ke bilangan bulat $\lceil t^* \rceil$ untuk menemukan bulan pertama di mana saldo $B_t$ sudah berada di bawah $0{,}5L$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk KPR $n=180$ bulan pada $i=0{{,}}75\%$ ($9\%$ p.a.), $v^{180} \approx 0{,}260549$, memberi $t^* = 180 + \ln(0{,}630275)/\ln(1{,}0075) \approx 118{,}21$ bulan (hampir 10 tahun, bukan 7,5 tahun). Latihan: Hitung $t^*$ jika bunga turun menjadi $6\%$ p.a. ($i=0{,}5\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas valuasi nilai pasar properti atau ekuitas bersih rumah; fokus murni pada saldo pokok kontraktual.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman visual skedul Bab 4 dan mendasari keputusan pelunasan dipercepat pada Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka pada pertengahan tenor ($t=n/2$) tepat separuh utang telah lunas; pada bunga tinggi, lebih dari separuh pokok masih tersisa di $t=n/2$.</p>
  </details>

  <details>
  <summary><h3>E. Validasi integritas baris dan jumlah kolom skedul</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan empat cek konsistensi aritmetika untuk memastikan tabel skedul bebas dari kesalahan rumus atau pembulatan liar.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Cek 1 (Konservasi pokok): $\sum_{t=1}^{n} P_t = L$.</li>
      <li>Cek 2 (Konservasi total kas): $\sum_{t=1}^{n} R_t = \sum I_t + \sum P_t$.</li>
      <li>Cek 3 (Total bunga): $\sum_{t=1}^{n} I_t = T - L$.</li>
      <li>Cek 4 (Monotonitas): untuk anuitas tetap, $B_t$ turun tegas dan $P_t$ naik tegas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat penutupan tabel: $|\sum_{t=1}^n P_t - L| = 0$, $|B_n| = 0$, dan $|\sum_{t=1}^n I_t - (\sum_{t=1}^n R_t - L)| = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Di bagian bawah tabel, buat 4 sel indikator <code>OK/CEK</code> memakai fungsi <code>SUM</code> dan toleransi $\le 10^{-2}$ rupiah. Perbaiki baris pertama yang memicu ketidaksesuaian. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika seorang analis lupa menyalin satu rumus bunga di baris $t=14$ pada skedul 60 bulan, Cek 1 dan Cek 3 langsung tidak seimbang terhadap $L$ dan $T-L$. Latihan: Terapkan keempat cek pada skedul 3 bulan dari Bab 4A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya memvalidasi konsistensi internal aritmetika; tidak menggantikan validasi klausul hukum atau kesesuaian suku bunga acuan pasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4 dengan jaminan kualitas sebelum membedah sifat geometrik bunga-pokok di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengecek apakah baris terakhir tampak mendekati nol tanpa menjumlahkan seluruh kolom $P_t$ dan $I_t$ untuk menangkap kesalahan kompensasi yang saling meniadakan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Dekomposisi Bagian Bunga dan Bagian Pokok Tiap Periode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur geometrik pelunasan pokok, rumus tertutup bunga per periode, penjumlahan rentang, dan titik balik dominasi pokok.</p>

  <details>
  <summary><h3>A. Deret geometrik pada bagian pelunasan pokok $P_t$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan dan menggunakan pola deret geometrik dengan rasio $(1+i)$ yang mengatur kenaikan pelunasan pokok dari periode ke periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pembuktian $P_t = P_{t-1}(1+i)$ pada angsuran tetap.</li>
      <li>Bentuk tertutup $P_t = R v^{n-t+1} = P_1 (1+i)^{t-1}$.</li>
      <li>Penghematan bunga periode lalu $i P_{t-1}$ dialihkan penuh untuk menambah porsi pokok.</li>
      <li>Perhitungan langsung $P_t$ tanpa menyusun baris $1$ hingga $t-1$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk angsuran tetap $R$ pada suku bunga periodik $i$: $P_t = R v^{n-t+1}$ dan rasio $P_{t+k}/P_t = (1+i)^k$ untuk $1 \le t \lt t+k \le n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika $P_t$ di suatu periode telah diketahui, cari $P_{t+k}$ dengan mengalikan $(1+i)^k$. Jika hanya $R, i, n$ yang tersedia, langsung hitung $P_t = R(1+i)^{-(n-t+1)}$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$ ($R=Rp4.707.347,22$): $P_{10} = R(1{,}01)^{-15} = \text{Rp4.054.657,62}$, sedangkan $P_{15} = P_{10}(1{,}01)^5 = \text{Rp4.261.485,68}$. Latihan: Hitung $P_5$ dan $P_{20}$ tanpa membuat tabel skedul.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat rasio geometrik murni hanya berlaku apabila pembayaran $R$ tetap dan suku bunga $i$ tidak berubah sepanjang rentang $t$ hingga $t+k$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi teorema paling sering digunakan untuk menghitung bunga/pokok langsung pada titik acak, melengkapi Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan pangkat $n-t$ alih-alih $n-t+1$ pada rumus $P_t = R v^{n-t+1}$, sehingga angka pokok meleset satu periode penuh.</p>
  </details>

  <details>
  <summary><h3>B. Rumus langsung bagian bunga $I_t$ pada periode ke-$t$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung beban bunga tepat pada periode ke-$t$ secara tertutup tanpa perlu mencari saldo $B_{t-1}$ secara bertahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penurunan identitas $I_t = R - P_t = R(1 - v^{n-t+1})$.</li>
      <li>Pemanfaatan untuk memverifikasi tagihan bunga bank di bulan tertentu.</li>
      <li>Mengapa penurunan bunga per periode semakin cepat mendekati akhir tenor.</li>
      <li>Hubungan antara selisih bunga $I_{t-1} - I_t$ dan kenaikan pokok $P_t - P_{t-1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bagian bunga periode ke-$t$: $I_t = R(1 - v^{n-t+1}) = i B_{t-1}$. Selisih antar-periode memenuhi $I_{t-1} - I_t = P_t - P_{t-1} = i P_{t-1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi eksponen $n-t+1$, hitung $v^{n-t+1}$, kurangkan dari $1$, lalu kalikan dengan $R$. Cek cepat: hasil $I_t + P_t$ wajib tepat kembali ke $R$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk kasus $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$ ($R=Rp4.707.347,22$): bunga bulan ke-10 adalah $I_{10} = R(1 - 1{,}01^{-15}) = \text{Rp652.689,60}$. Latihan: Hitung selisih $I_9 - I_{10}$ dan verifikasi nilainya tepat sama dengan $0{,}01 \times P_9$.</p>
  <h4>Batas Cakupan</h4>
  <p>Formula mengasumsikan pembayaran tepat waktu tanpa denda atau kapitalisasi bunga tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan erat dengan Bab 5A dan dipakai langsung oleh fungsi <code>IPMT</code> pada Bab 5F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $I_t$ sebagai $i B_t$ (memakai saldo akhir periode berjalan) alih-alih $i B_{t-1}$ (saldo awal periode berjalan).</p>
  </details>

  <details>
  <summary><h3>C. Menentukan total pokok terlunasi pada rentang periode $[t_1, t_2]$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjumlahkan seluruh porsi pelunasan pokok antara periode $t_1$ dan $t_2$ (inklusif) untuk keperluan laporan pajak atau akuntansi.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemanfaatan selisih saldo $\sum_{t=t_1}^{t_2} P_t = B_{t_1 - 1} - B_{t_2}$.</li>
      <li>Formulasi deret geometrik langsung $P_{t_1} s_{\overline{t_2-t_1+1}|i}$.</li>
      <li>Penerapan pada pelaporan tahunan (misal total pokok bulan 13-24).</li>
      <li>Kesesuaian dengan fungsi <code>CUMPRINC</code> pada lembar kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total pokok rentang inklusif $[t_1, t_2]$: $\sum_{t=t_1}^{t_2} P_t = B_{t_1-1} - B_{t_2} = P_{t_1} s_{\overline{t_2-t_1+1}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan batas awal $t_1$ dan batas akhir $t_2$ inklusif. Hitung $B_{t_1-1}$ dan $B_{t_2}$ menggunakan rumus saldo prospektif, lalu ambil selisihnya. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pinjaman $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$: total pokok tahun pertama ($t=1\text{--}12$) adalah $B_0 - B_{12} = Rp47.018.442,32$. Tahun kedua ($t=13\text{--}24$) sebesar Rp52.981.557,68. Latihan: Hitung total pokok yang lunas sepanjang kuartal ke-3 (bulan 7-9).</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada dekomposisi matematis; perlakuan pajak atas beban bunga korporasi atau perorangan di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan dekomposisi Bab 5 dengan rumus saldo prospektif Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $B_{t_1} - B_{t_2}$ (lupa memakai indeks $t_1-1$), sehingga porsi pokok periode $t_1$ hilang dari penjumlahan.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan total bunga terbayar pada rentang periode $[t_1, t_2]$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung akumulasi beban bunga dalam rentang waktu tertentu dengan memanfaatkan identitas $(t_2 - t_1 + 1)R - (B_{t_1-1} - B_{t_2})$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penurunan identitas total bunga rentang dari total pembayaran dikurangi total pokok.</li>
      <li>Perhitungan tahunan beban bunga tahun pertama vs. tahun terakhir KPR.</li>
      <li>Kesesuaian dengan fungsi <code>CUMIPMT</code> di Excel/Google Sheets.</li>
      <li>Estimasi penghematan bunga jika pinjaman ditutup sebelum akhir tahun buku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total bunga rentang inklusif $[t_1, t_2]$: $\sum_{t=t_1}^{t_2} I_t = (t_2 - t_1 + 1)R - (B_{t_1 - 1} - B_{t_2})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah periode $k = t_2 - t_1 + 1$, kalikan dengan $R$ untuk memperoleh total kas keluar selama rentang tersebut, lalu kurangkan total pokok terlunasi pada rentang yang sama. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$ ($R=Rp4.707.347,22$): total bunga tahun pertama ($1\text{--}12$) adalah Rp9.469.724,35. Latihan: Hitung total bunga tahun kedua ($13\text{--}24$) dan pastikan jumlah kedua tahun sama dengan $24R - L$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akrual bunga harian di antara dua tanggal bayar (<em>broken-period accrued interest</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Bab 5C dan menyediakan angka pembanding langsung untuk evaluasi pelunasan dipercepat Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menghitung jumlah periode inklusif sebagai $t_2 - t_1$ (kekurangan 1 bulan) sehingga total bunga meleset sebesar satu kali pembayaran penuh.</p>
  </details>

  <details>
  <summary><h3>E. Menentukan titik balik dominasi pokok atas bunga ($P_t > I_t$)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan periode tepat ketika porsi pelunasan pokok pertama kali melampaui beban bunga dalam satu cicilan bulanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Syarat matematis $P_t > I_t \iff v^{n-t+1} > 1/2$.</li>
      <li>Formulasi tertutup $t_c = n + 1 - \ln 2 / \ln(1+i)$.</li>
      <li>Mengapa pada pinjaman 30 tahun berbunga 9% hampir dua dekade awal didominasi bunga.</li>
      <li>Dampak penurunan suku bunga terhadap percepatan tercapainya $t_c$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik silang $P_t = I_t$ terjadi pada $n - t_c + 1 = \ln 2 / \ln(1+i)$, sehingga $t_c = n + 1 - \ln 2 / \ln(1+i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai $\ln 2 / \ln(1+i)$, kurangkan dari $n+1$, lalu bulatkan ke atas untuk menentukan periode bulat pertama dengan $P_t > I_t$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: KPR 15 tahun ($n=180$) pada $i=0{{,}}75\%$ ($9\%$ p.a.) memberi $\ln 2 / \ln(1{,}0075) \approx 92{,}76$, sehingga $t_c = 181 - 92{,}76 = 88{,}24$. Artinya mulai bulan ke-89 porsi pokok melampaui bunga. Latihan: Tentukan $t_c$ untuk pinjaman 20 tahun ($n=240$) pada bunga $10{{,}}8\%$ p.a. ($i=0{,}9\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Jika $n \lt \ln 2 / \ln(1+i)$, maka sejak bulan pertama $P_1$ sudah lebih besar daripada $I_1$ (tidak ada titik silang).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis perilaku kurva amortisasi Bab 4D dengan metrik alokasi internal per cicilan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan titik $P_t = I_t$ dengan titik separuh saldo $B_t = L/2$; kedua titik ini berada pada bulan yang berbeda.</p>
  </details>

  <details>
  <summary><h3>F. Verifikasi dekomposisi dengan PPMT, IPMT, CUMPRINC, dan CUMIPMT</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mencocokkan hasil formula tertutup manual dengan fungsi amortisasi bawaan pada Excel atau Google Sheets.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Sintaks <code>PPMT(rate, per, nper, pv)</code> dan <code>IPMT(rate, per, nper, pv)</code>.</li>
      <li>Sintaks <code>CUMPRINC</code> dan <code>CUMIPMT</code> dengan argumen wajib <code>start_period</code>, <code>end_period</code>, dan <code>type</code>.</li>
      <li>Memastikan tanda negatif konsisten dan jumlah <code>PPMT + IPMT = PMT</code>.</li>
      <li>Pembuatan lembar verifikasi silang otomatis untuk seluruh tenor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk setiap periode $t$: <code>PPMT(i, t, n, L) = -P_t</code>, <code>IPMT(i, t, n, L) = -I_t</code>, serta <code>PPMT + IPMT = PMT</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bangun satu blok pemeriksaan di lembar kerja untuk periode acak $t=1, 10, n/2, n$; bandingkan kolom manual dengan kolom fungsi bawaan dan cek bahwa selisih absolut keduanya $\le 0{{,}}01$. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>=IPMT(1%, 10, 24, 100000000)</code> menghasilkan <code>-Rp652.689,60</code> dan <code>=PPMT(1%, 10, 24, 100000000)</code> menghasilkan <code>-Rp4.054.657,62</code>, cocok dengan Bab 5A dan 5B. Latihan: Tulis formula <code>CUMIPMT</code> untuk menghitung total bunga bulan ke-13 hingga ke-24.</p>
  <h4>Batas Cakupan</h4>
  <p>Fungsi bawaan tersebut hanya akurat untuk pinjaman berbunga tetap dan angsuran seragam; untuk bunga mengambang gunakan tabel rekurensi Bab 14.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5 dan menyiapkan fondasi teknis bagi saldo prospektif Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengisi argumen <code>type=0</code> pada <code>CUMPRINC</code>/<code>CUMIPMT</code> sehingga Excel menampilkan galat argumen tidak lengkap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Saldo Pinjaman Tertunggak dengan Metode Prospektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghitungan sisa saldo utang pada waktu $t$ dengan mendiskontokan seluruh pembayaran masa depan yang belum jatuh tempo.</p>

  <details>
  <summary><h3>A. Definisi dan intuisi ekonomi metode prospektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan saldo tertunggak $B_t^{\text{prosp}}$ sebagai nilai sekarang sisa kewajiban pembayaran masa depan setelah cicilan ke-$t$ dibayar.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Konsep melihat ke depan (<em>forward-looking</em>) dari titik evaluasi $t$.</li>
      <li>Persyaratan bahwa cicilan ke-$t$ sudah tepat dibayarkan sebelum mengevaluasi $B_t$.</li>
      <li>Penerapan langsung ketika jadwal sisa pembayaran diketahui pasti.</li>
      <li>Keunggulan metode prospektif untuk pinjaman dengan perubahan pembayaran di masa depan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pembayaran masa depan $R_{t+1}, \dots, R_n$ dan suku bunga periodik $i$: $B_t^{\text{prosp}} = \sum_{k=t+1}^{n} R_k v^{k-t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan titik evaluasi tepat setelah pembayaran ke-$t$, daftar seluruh arus kas tersisa $R_{t+1}$ hingga $R_n$, lalu diskontokan masing-masing ke waktu $t$ menggunakan faktor $v^{k-t}$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila tersisa 3 pembayaran tahunan masing-masing Rp10.000.000,00 pada $i=8\%$, maka $B_{n-3}^{\text{prosp}} = 10\,(1/1{,}08 + 1/1{,}08^2 + 1/1{,}08^3) = \text{Rp25.770.969,87}$. Latihan: Hitung $B_{n-2}^{\text{prosp}}$ dengan hanya dua pembayaran tersisa.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada tanggal jatuh tempo tepat sesudah pembayaran $R_t$; saldo di antara dua tanggal bayar memerlukan penyesuaian bunga berjalan (Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Membangun langsung dari persamaan nilai Bab 2A dan dipasangkan dengan metode retrospektif di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan cicilan ke-$t$ ke dalam penjumlahan nilai sekarang, sehingga saldo menjadi lebih besar tepat sebesar $R_t$.</p>
  </details>

  <details>
  <summary><h3>B. Rumus ringkas saldo prospektif untuk angsuran tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan formula $B_t = R a_{\overline{n-t}|i}$ untuk menentukan sisa utang seketika pada pinjaman angsuran seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penurunan $B_t = R (1 - v^{n-t})/i$ untuk $0 \le t \le n$.</li>
      <li>Uji titik ujung: saat $t=0$ kembali ke $L$, saat $t=n$ menghasilkan $0$.</li>
      <li>Efisiensi hitung untuk tenor panjang seperti KPR 240 atau 360 bulan.</li>
      <li>Kesesuaian numerik terhadap fungsi <code>PV(i, n-t, -R)</code> di lembar kerja.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saldo prospektif angsuran tetap: $B_t^{\text{prosp}} = R a_{\overline{n-t}|i} = R (1 - (1+i)^{-(n-t)}) / i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sisa jumlah cicilan $k = n - t$, evaluasi faktor anuitas $a_{\overline{k}|i}$, lalu kalikan dengan cicilan tetap $R$. Pastikan $k$ bukan $t$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp100.000.000,00, $i=1\%$, $n=24$ memiliki $R = Rp4.707.347,22$. Setelah cicilan ke-12, tersisa 12 bulan sehingga $B_{12} = R a_{\overline{12}|0{,}01} = Rp52.981.557,68$. Latihan: Hitung $B_{18}$ menggunakan $k=6$ dan bandingkan dengan nilai $B_{18} = Rp27.281.320,08$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus ini tidak boleh dipakai apabila terjadi pembayaran tambahan tak terjadwal yang mengubah sisa tenor $n-t$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung pokok rentang $[t_1, t_2]$ di Bab 5C dan menentukan sisa utang sebelum <em>repricing</em> di Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengganti sisa periode $n-t$ dengan periode berlalu $t$, yang justru menghasilkan saldo yang salah pada semua titik selain $t=n/2$.</p>
  </details>

  <details>
  <summary><h3>C. Metode prospektif untuk pembayaran bertangga atau musiman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa saldo pinjaman ketika arus kas masa depan terdiri atas beberapa blok pembayaran dengan nominal berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemecahan sisa arus kas menjadi beberapa blok anuitas tertunda.</li>
      <li>Penerapan pada kredit pertanian atau usaha musiman.</li>
      <li>Penggunaan faktor diskonto berlapis $v^d$ untuk blok yang baru dimulai $d$ periode lagi.</li>
      <li>Validasi bahwa tidak ada periode yang terlewat atau terhitung ganda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sisa arus kas terdiri dari $K$ blok dengan nominal $R^{(j)}$ selama $n_j$ periode dimulai setelah jeda $d_j$, maka $B_t^{\text{prosp}} = \sum_{j=1}^K R^{(j)} v^{d_j} a_{\overline{n_j}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar garis waktu sisa dari $t$ sampai $n$, kelompokkan cicilan bernominal sama, hitung nilai sekarang tiap blok tepat satu periode sebelum cicilan pertamanya, lalu diskontokan mundur ke $t$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah $t=5$, debitur harus membayar Rp4.000.000,00 untuk 3 bulan berikutnya, lalu Rp6.000.000,00 untuk 4 bulan terakhir pada $i=1\%$. Maka $B_5 = 4 a_{\overline{3}|0{,}01} + 6 v^3 a_{\overline{4}|0{,}01} \approx \text{Rp34.596.028,95}$. Latihan: Hitung $B_8$ tepat saat blok pertama baru selesai.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas anuitas bertumbuh kontinu; hanya blok diskret berhingga.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 6B menuju kasus cicilan akhir <em>balloon</em> di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan faktor jeda $v^3$ pada blok kedua sehingga nilai sekarang blok kedua ditarik ke $t+3$ alih-alih $t$.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung nilai pelunasan seketika (payoff quote) dari saldo prospektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan jumlah uang tunai yang diperlukan untuk melunasi seluruh pinjaman pada tanggal pembayaran ke-$t$ termasuk penalti pelunasan jika disyaratkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Saldo pokok bersih tepat sesudah cicilan ke-$t$: $B_t^{\text{prosp}}$.</li>
      <li>Penambahan penalti pelunasan dini (misal $p \times B_t$) sesuai kontrak.</li>
      <li>Pembedaan nilai pelunasan sebelum cicilan ke-$t$ ($B_{t-1}(1+i) = B_t + R_t$) versus sesudah cicilan ke-$t$ ($B_t$).</li>
      <li>Rekonsiliasi dengan surat keterangan lunas dari kreditur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Biaya pelunasan tepat sesudah pembayaran $R_t$ adalah $Q_t = B_t^{\text{prosp}}(1 + p)$, di mana $p \ge 0$ adalah tarif penalti pelunasan dipercepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan apakah $Q_t$ dihitung tepat sebelum atau sesudah cicilan ke-$t$ terdebet. Hitung $B_t^{\text{prosp}}$, tambahkan bunga akrual harian bila melunasi di tengah bulan, lalu terapkan penalti $p$ jika klausul berlaku. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $B_{12} = Rp52.981.557,68$ dan kontrak menetapkan penalti 2%, maka dana pelunasan tepat sesudah angsuran ke-12 adalah $Q_{12} = 1{,}02 \times B_{12} = Rp54.041.188,84$. Latihan: Tentukan total kas jika pelunasan dilakukan tepat sebelum angsuran ke-12 jatuh tempo.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis untung-rugi apakah pelunasan dini layak secara finansial (termasuk perbandingan <em>refinancing</em>) dikaji pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil Bab 6B pada skenario nyata pelunasan penuh dan menjadi pengantar Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Membayar $Q_t = B_{t-1}$ di tengah atau akhir bulan tanpa menambahkan bunga berjalan periode ke-$t$.</p>
  </details>

  <details>
  <summary><h3>E. Penerapan metode prospektif dengan fungsi PV lembar kerja</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memvalidasi perhitungan saldo prospektif secara otomatis pada banyak titik waktu memakai fungsi <code>PV</code> di spreadsheet.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Sintaks <code>PV(rate, nper, pmt, fv, type)</code> untuk menghitung sisa saldo.</li>
      <li>Menyertakan argumen <code>fv</code> negatif apabila terdapat <em>balloon payment</em>.</li>
      <li>Pencegahan salah tanda antara <code>pmt</code> dan <code>fv</code>.</li>
      <li>Uji silang hasil <code>PV</code> terhadap kolom Saldo Akhir skedul.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pinjaman tanpa nilai residu akhir: <code>B_t = PV(i, n - t, -R, 0, 0)</code>. Dengan <em>balloon</em> tambahan $F_n$: <code>B_t = PV(i, n - t, -R, -F_n, 0)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis formula <code>PV</code> di kolom cek pada setiap baris $t$, lalu buat kolom selisih <code>B_t_tabel - B_t_PV</code> untuk memastikan seluruh nilainya nol. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $t=10$, $n=24$, $i=1\%$, <code>=PV(1%, 14, -4707347.22, 0, 0)</code> menghasilkan <code>Rp61.212.945,40</code>. Latihan: Tulis formula <code>PV</code> untuk mencari saldo pada $t=15$ bila terdapat tambahan <em>balloon</em> Rp20.000.000,00 di $t=24$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku selama suku bunga sisa tenor konstan; perubahan suku bunga per periode harus dihitung ulang per segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6 dan mempersiapkan pembandingan langsung dengan metode retrospektif pada Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan argumen <code>pmt</code> bertanda positif dan <code>fv</code> bertanda negatif sehingga keduanya saling mengurangkan alih-alih menjumlah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Saldo Pinjaman Tertunggak dengan Metode Retrospektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penghitungan sisa saldo utang dengan menengok ke belakang: membandingkan akumulasi pokok awal terhadap akumulasi pembayaran yang telah disetor.</p>

  <details>
  <summary><h3>A. Definisi dan intuisi akuntansi metode retrospektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan saldo tertunggak $B_t^{\text{retro}}$ sebagai selisih antara akumulasi nilai pinjaman awal dan akumulasi seluruh pembayaran yang sudah dilakukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Konsep melihat ke belakang (<em>backward-looking</em>) dari titik evaluasi $t$.</li>
      <li>Tafsiran $L(1+i)^t$ sebagai total utang seandainya debitur belum membayar sama sekali.</li>
      <li>Tafsiran $\sum_{k=1}^t R_k (1+i)^{t-k}$ sebagai tabungan hipotetis dari cicilan yang sudah disetor.</li>
      <li>Keunggulan metode retrospektif ketika riwayat setoran awal tidak teratur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Saldo retrospektif pada waktu $t$: $B_t^{\text{retro}} = L(1+i)^t - \sum_{k=1}^t R_k (1+i)^{t-k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bawa pokok awal $L$ maju ke waktu $t$ dengan faktor $(1+i)^t$, bawa setiap pembayaran $R_k$ yang telah terjadi maju ke $t$ dengan $(1+i)^{t-k}$, lalu ambil selisihnya. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp20.000.000,00 pada $i=1\%$, dengan pembayaran $R_1=\text{Rp5.000.000,00}$ dan $R_2=\text{Rp3.000.000,00}$ menghasilkan $B_2^{\text{retro}} = 20(1{,}01)^2 - [5(1{,}01) + 3] = \text{Rp12.352.000,00}$. Latihan: Hitung $B_3^{\text{retro}}$ bila $R_3=\text{Rp4.000.000,00}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode retrospektif tidak membutuhkan informasi sisa tenor $n$, sehingga cocok saat $n$ tidak ditentukan sejak awal (misal kartu kredit atau cicilan fleksibel).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi metode prospektif Bab 6 dan menjadi input pembuktian kesetaraan di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan jumlah nominal pembayaran $\sum R_k$ tanpa memajemukkannya dengan $(1+i)^{t-k}$, yang mengabaikan bunga atas uang yang sudah disetor.</p>
  </details>

  <details>
  <summary><h3>B. Rumus ringkas saldo retrospektif untuk angsuran tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerapkan bentuk tertutup $B_t^{\text{retro}} = L(1+i)^t - R s_{\overline{t}|i}$ ketika seluruh pembayaran terdahulu bernominal sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penurunan rumus dari deret akumulasi anuitas biasa.</li>
      <li>Uji batas pada $t=0$ ($s_{\overline{0}|i}=0 \implies B_0=L$).</li>
      <li>Penerapan langsung ketika masa lalu seragam namun sisa tenor berakhir dengan <em>drop/balloon payment</em>.</li>
      <li>Kesesuaian dengan fungsi <code>FV(i, t, -R, L, 0)</code>.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pembayaran konstan $R$ selama $t$ periode pertama: $B_t^{\text{retro}} = L(1+i)^t - R s_{\overline{t}|i} = L(1+i)^t - R ((1+i)^t - 1)/i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai akumulasi pokok $L(1+i)^t$ dan nilai akumulasi cicilan $R s_{\overline{t}|i}$ dengan ketelitian tinggi, lalu kurangkan keduanya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$, $R=Rp4.707.347,22$, setelah $t=12$: $L(1{,}01)^{12} = \text{Rp112.682.503,01}$, $R s_{\overline{12}|0{,}01} = \text{Rp59.699.786,84}$, sehingga $B_{12}^{\text{retro}} = Rp52.981.557,68$. Latihan: Hitung $B_{10}^{\text{retro}}$ dan cocokkan dengan nilai Rp61.212.945,40.</p>
  <h4>Batas Cakupan</h4>
  <p>Keakuratan numerik bisa sedikit terdegradasi akibat pembatalan angka signifikan (<em>catastrophic cancellation</em>) saat $t$ besar dan $i$ besar jika $R$ dibulatkan kasar.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan rumus prospektif Bab 6B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $(1+i)^{t-1}$ pada pokok awal alih-alih $(1+i)^t$, sehingga kehilangan satu periode bunga akumulasi.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung sisa saldo ketika terjadi pembayaran terlewat (skip payment)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan lonjakan saldo utang akibat satu atau beberapa pembayaran yang terlewat sehingga bunganya terkapitalisasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Representasi pembayaran terlewat sebagai $R_k = 0$ pada garis waktu.</li>
      <li>Dampak bunga berbunga (<em>negative amortization</em>) saat $R_k = 0$.</li>
      <li>Mengapa satu pembayaran terlewat menambah beban lebih besar dari $R$ di akhir tenor.</li>
      <li>Penghitungan tambahan cicilan agar tenor tetap selesai pada $t=n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pembayaran ke-$k$ bernilai nol, saldo retrospektif meningkat tepat sebesar $R (1+i)^{t-k}$ dibanding kondisi tanpa gagal bayar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kembali nilai akumulasi $R (1+i)^{t-k}$ pada saldo normal $B_t$, atau hitung ulang langsung dengan menetapkan $R_k=0$ dalam rumus retrospektif umum. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp100.000.000,00, $i=1\%$, $n=24$, $R=Rp4.707.347,22$. Jika cicilan ke-5 terlewat ($R_5=0$), pada $t=12$ saldo menjadi lebih tinggi sebesar $R(1{,}01)^7 = Rp5.046.913,37$. Latihan: Hitung ulang cicilan baru $R_{\text{baru}}$ mulai $t=13$ agar utang tetap lunas di $t=24$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya denda keterlambatan kontraktual atau pelaporan skor kredit; fokus hanya pada efek nilai waktu uang atas pokok tertunggak.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan keluwesan metode retrospektif Bab 7A untuk mengantar analisis masa tenggang Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pembayaran yang terlewat cukup diganti satu kali nominal $R$ di bulan berikutnya tanpa menambahkan bunga kompensasi $iR$.</p>
  </details>

  <details>
  <summary><h3>D. Metode retrospektif saat terjadi perubahan nominal pembayaran historis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung sisa saldo setelah debitur sempat melakukan pembayaran parsial, kenaikan cicilan, atau setoran ekstra di beberapa titik masa lalu.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penerapan rumus retrospektif bertahap per segmen waktu.</li>
      <li>Penggunaan $B_{t_1}$ sebagai saldo awal baru $L^*$ untuk segmen berikutnya.</li>
      <li>Kelebihan efisiensi dibanding harus mengulang dari $t=0$.</li>
      <li>Rekonsiliasi dengan mutasi rekening pinjaman bulanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika pembayaran berubah dari $R_1$ (selama $t_1$ periode) menjadi $R_2$ (selama $t_2$ periode berikutnya), maka $B_{t_1+t_2}^{\text{retro}} = [L(1+i)^{t_1} - R_1 s_{\overline{t_1}|i}](1+i)^{t_2} - R_2 s_{\overline{t_2}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan riwayat bayar menjadi segmen bernominal konstan, hitung saldo akhir segmen pertama, bawa maju sebagai saldo pembuka segmen kedua, dan ulangi sampai titik evaluasi $t$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp50.000.000,00 pada $i=1\%$ dibayar Rp2.000.000,00 selama 6 bulan, lalu Rp3.000.000,00 selama 6 bulan berikutnya. Saldo akhir bulan ke-6 sebesar Rp40.706.000-an, lalu dibawa maju 6 bulan memberi $B_{12}$. Latihan: Hitung nilai eksak $B_6$ dan $B_{12}$ dengan presisi rupiah penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan suku bunga $i$ konstan di kedua segmen; jika suku bunga ikut berganti, gunakan suku bunga masing-masing segmen (Bab 14).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi langsung bagi analisis pelunasan dipercepat parsial di Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan dua blok $s_{\overline{t_1}|i}$ dan $s_{\overline{t_2}|i}$ secara paralel tanpa membawa maju saldo akhir segmen pertama sejauh $t_2$ periode.</p>
  </details>

  <details>
  <summary><h3>E. Penerapan metode retrospektif dengan fungsi FV lembar kerja</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menggunakan fungsi <code>FV</code> di Excel/Google Sheets untuk menghitung dan mengaudit saldo retrospektif secara cepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Sintaks <code>FV(rate, nper, pmt, pv, type)</code> dengan konvensi tanda arus kas.</li>
      <li>Mengapa <code>pv = L</code> dan <code>pmt = -R</code> menghasilkan nilai <code>-B_t</code>.</li>
      <li>Penggunaan pada skenario <em>skip payment</em> secara bertahap.</li>
      <li>Deteksi perbedaan pembulatan antara metode prospektif dan retrospektif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dalam lembar kerja berlaku <code>B_t_retro = -FV(i, t, -R, L, 0)</code> atau dengan membalik tanda menjadi <code>FV(i, t, R, -L, 0)</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan <code>FV</code> sebagai kolom pembanding paralel terhadap kolom <code>PV</code> dari Bab 6E. Hitung selisih absolut keduanya pada setiap baris; nilai di atas Rp0,01 menandakan adanya parameter atau tanda yang keliru. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L=100\text{ jt}, i=1\%, t=12, R=4707347.22$: <code>=FV(1%, 12, 4707347.22, -100000000, 0)</code> menghasilkan <code>-Rp52.981.557,68</code> (tanda negatif menunjukkan sisa kewajiban debitur). Latihan: Gunakan <code>FV</code> untuk menghitung saldo $B_{18}$ setelah 18 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Terbatas pada suku bunga konstan dan pembayaran seragam sepanjang $t$ periode.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7 dan menjadi bahan bukti numerik bagi Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan tanda <code>pmt</code> dan <code>pv</code> dalam fungsi <code>FV</code> sehingga fungsi justru menjumlahkan pokok dan angsuran alih-alih mengurangkannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kesetaraan Prospektif-Retrospektif dan Rekonsiliasi Audit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuktikan secara aljabar bahwa metode prospektif dan retrospektif selalu identik bila parameter konsisten, serta menyajikan teknik rekonsiliasi selisih.</p>

  <details>
  <summary><h3>A. Bukti aljabar identitas $B_t^{\text{prosp}} = B_t^{\text{retro}}$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membuktikan kesamaan eksak antara kedua metode saldo tertunggak dengan memanfaatkan persamaan nilai awal pinjaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Titik awal pembuktian dari persamaan nilai $L = \sum_{k=1}^n R_k v^k$.</li>
      <li>Pemisahan penjumlahan menjadi dua bagian: masa lalu ($1 \le k \le t$) dan masa depan ($t+1 \le k \le n$).</li>
      <li>Perkalian kedua ruas dengan faktor $(1+i)^t$.</li>
      <li>Penarikan identitas akhir untuk pembayaran seragam $L(1+i)^t - R s_{\overline{t}|i} = R a_{\overline{n-t}|i}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $L(1+i)^t = \sum_{k=1}^t R_k (1+i)^{t-k} + \sum_{k=t+1}^n R_k v^{k-t}$, pemindahan suku pertama ke ruas kiri langsung menghasilkan $B_t^{\text{retro}} = B_t^{\text{prosp}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi syarat berlakunya bukti: (1) suku bunga $i$ konsisten di kedua arah, (2) seluruh pembayaran masa lalu telah sesuai akad, dan (3) $B_n = 0$ tepat terpenuhi. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L=100\text{ jt}, i=1\%, n=24$: $B_{12}^{\text{retro}} = Rp52.981.557,68$ dan $B_{12}^{\text{prosp}} = Rp52.981.557,68$, selisih tepat Rp0,00. Latihan: Buktikan secara aljabar bahwa $a_{\overline{n}|i}(1+i)^t - s_{\overline{t}|i} = a_{\overline{n-t}|i}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Identitas dapat tampak berbeda jika salah satu sisi memakai cicilan bulat $R^*$ tanpa mengoreksi pembayaran penutup $R_n$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 6 dan Bab 7 sebagai fondasi verifikasi silang bagi seluruh bab aplikasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kedua metode hanya serupa secara aproksimasi; padahal secara analitik keduanya tepat identik selama persamaan nilai awal terpenuhi.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan strategi pemilihan metode berdasarkan informasi yang tersedia</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memilih metode prospektif atau retrospektif yang paling cepat dan minim risiko kesalahan untuk setiap tipe soal atau data kontrak.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pilih prospektif bila sisa pembayaran masa depan lengkap dan seragam.</li>
      <li>Pilih retrospektif bila riwayat pembayaran awal diketahui namun pembayaran akhir tidak teratur (misal <em>balloon</em> atau <em>drop</em>).</li>
      <li>Kriteria stabilitas numerik untuk tenor panjang.</li>
      <li>Penggunaan keduanya sekaligus pada audit eksternal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kompleksitas: prospektif membutuhkan $n-t$ suku, sedangkan retrospektif membutuhkan $t$ suku (bila pembayaran berubah tiap periode).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa terlebih dahulu apakah pembayaran terakhir $R_n$ sama dengan cicilan reguler $R$. Jika tidak sama, gunakan retrospektif untuk menghindari kesalahan estimasi $R_n$; jika sama dan $n-t \lt t$, gunakan prospektif. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk pinjaman 30 bulan di mana 29 cicilan pertama Rp3.000.000,00 dan cicilan ke-30 tidak diketahui (<em>drop payment</em>), gunakan retrospektif untuk mencari $B_{29}$, lalu $R_{30} = B_{29}(1+i)$. Latihan: Pilih metode tercepat untuk mencari $B_3$ pada KPR 240 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk pinjaman dengan suku bunga mengambang historis yang belum diketahui di masa depan, hanya metode retrospektif yang dapat dihitung secara pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman operasional sebelum memasuki kasus pembayaran tak seragam Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan rumus prospektif $R a_{\overline{n-t}|i}$ pada pinjaman yang sebenarnya memiliki <em>balloon payment</em> di akhir tenor.</p>
  </details>

  <details>
  <summary><h3>C. Mendiagnosis sumber selisih antara saldo prospektif dan retrospektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi empat penyebab utama ketika hasil $B_t^{\text{prosp}}$ dan $B_t^{\text{retro}}$ tidak cocok saat audit.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penyebab 1: pembulatan cicilan $R$ ke rupiah bulat tanpa penyesuaian $R_n$.</li>
      <li>Penyebab 2: ketidaksesuaian frekuensi majemuk ($p \neq m$).</li>
      <li>Penyebab 3: pembayaran tambahan atau denda yang masuk ke riwayat retrospektif tetapi belum memperbarui sisa tenor.</li>
      <li>Penyebab 4: penggunaan mode <code>BEGIN</code> pada salah satu rumus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $R^* = R + \varepsilon$, maka selisih sistematis memenuhi $B_t^{\text{retro}} - B_t^{\text{prosp}} = -\varepsilon s_{\overline{t}|i} + (R_n^{\text{aktual}} - R^*) v^{n-t}$ bila hanya diuji pada $R^*$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih $\Delta_t = B_t^{\text{retro}} - B_t^{\text{prosp}}$. Jika $|\Delta_t|$ tumbuh geometrik sebesar $(1+i)$ per periode, periksa pembulatan $R$; jika lompat konstan, periksa $t$ atau mode <code>BEGIN/END</code>. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $\Delta_1 = 0{,}22$ dan $\Delta_{12} = 0{,}22 \times s_{\overline{12}|0{,}01} = \text{Rp2,79}$, sumbernya murni pembulatan cicilan ke bawah sebesar Rp0,22 per bulan. Latihan: Diagnosis selisih yang tepat sama besar dengan satu kali bunga $iL$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mendiagnosis selisih aritmetika; tidak menyelidiki selisih akibat penyesuaian administratif sepihak dari sistem bank.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantisipasi praktik audit pembulatan pada Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memaksa menyamakan angka akhir dengan menimpa sel saldo tanpa melacak penyebab struktural $\Delta_t$.</p>
  </details>

  <details>
  <summary><h3>D. Membangun bukti independen melalui rekonsiliasi saldo ke bank</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan tabel perhitungan mandiri dengan rekening koran atau lembar simulasi resmi kreditur.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemetaan tanggal efektif posting pembayaran versus tanggal setor.</li>
      <li>Penyesuaian selisih basis hari (30/360 vs. <em>actual/365</em>).</li>
      <li>Verifikasi biaya asuransi/provisi terpisah yang mungkin ditagih bersamaan dengan cicilan.</li>
      <li>Pencatatan kertas kerja rekonsiliasi yang siap ditinjau.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih bersih audit: $\Delta_{\text{bank}} = B_t^{\text{bank}} - B_t^{\text{model}} = \Delta_{\text{basis hari}} + \Delta_{\text{pembulatan}} + \Delta_{\text{biaya}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan tiga titik: saldo awal $B_0$, total bunga 6 bulan pertama, dan saldo bulan ke-12. Pisahkan biaya non-pinjaman (asuransi jiwa/kebakaran) sebelum membandingkan angka angsuran pokok-bunga. [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tagihan bulanan bank Rp5.221.332,76 sementara model menunjukkan Rp5.071.332,76; selisih tetap Rp150.000,00 teridentifikasi sebagai premi asuransi jiwa bulanan yang ditagih dalam satu paket. Latihan: Susun catatan rekonsiliasi bila bunga bank bulan Januari 31/365 lebih besar dari model bulanan reguler.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memberikan opini hukum atas sengketa kontrak perbankan; berfokus pada verifikasi kuantitatif.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori Bab 6-8 dengan kenyataan dokumen perbankan yang dibahas pada Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuduh bank melakukan kesalahan hitung bunga padahal perbedaan nominal disebabkan premi asuransi atau basis hari aktual.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan alur keputusan audit saldo pada waktu $t$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merangkum protokol empat langkah standar untuk menetapkan dan memvalidasi saldo pinjaman tertunggak pada titik evaluasi mana pun.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Langkah 1: konfirmasi tanggal evaluasi dan apakah cicilan ke-$t$ sudah dibayar.</li>
      <li>Langkah 2: hitung $B_t$ dengan metode utama paling ringkas.</li>
      <li>Langkah 3: lakukan uji silang dengan metode pasangan atau rekurensi.</li>
      <li>Langkah 4: dokumentasikan toleransi pembulatan dan asumsi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria lulus audit: $|B_t^{\text{prosp}} - B_t^{\text{retro}}| \le \text{Rp1,00}$ untuk model eksak dan $|B_t^{\text{model}} - B_t^{\text{tabel}}| \le \text{Rp1,00}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan keempat langkah secara berurutan pada minimal tiga titik uji ($t=1$, $t=\lfloor n/2 \rfloor$, dan $t=n-1$). Jika seluruh titik lulus, skedul siap dipakai untuk pengambilan keputusan. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengujian pada $L=100\text{ jt}, i=1\%, n=24$ di $t=1, 12, 23$ menunjukkan selisih nol rupiah di ketiga titik sehingga lolos audit internal. Latihan: Rancang daftar periksa 4 baris untuk mengaudit pinjaman usaha bertenor 36 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit akuntansi PSAK/IFRS menyeluruh atas penurunan nilai kredit.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup blok teori inti (Bab 1-8) sebelum memasuki modifikasi struktur pinjaman (Bab 9-14).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menguji titik $t=0$ dan $t=n$, sehingga kesalahan formula internal di tengah tenor berisiko lolos dari pemeriksaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Pinjaman dengan Uang Muka (Down Payment) dan Rasio LTV</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pemisahan harga aset dari pokok pinjaman, perhitungan rasio Loan-to-Value (LTV), biaya tutup awal, dan simulasi perubahan DP.</p>

  <details>
  <summary><h3>A. Hubungan harga aset, uang muka (DP), dan pokok pinjaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung nominal pokok pinjaman yang dibiayai setelah mengurangkan uang muka dari harga perolehan aset.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi harga perolehan $P_0$, persentase uang muka $d$, dan nominal $DP = d P_0$.</li>
      <li>Penentuan pokok terbiayai $L = P_0 - DP = P_0(1-d)$.</li>
      <li>Mengapa bunga pinjaman hanya dihitung atas $L$ dan bukan atas $P_0$.</li>
      <li>Perbedaan <em>booking fee</em> yang diperhitungkan ke dalam DP versus biaya hangus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Uang muka: $DP = d \cdot P_0$. Pokok pinjaman: $L = P_0(1 - d)$, dengan $0 \le d \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi harga aset bersih setelah diskon, pastikan apakah tanda jadi mengurangi DP atau biaya lain, lalu hitung $L = P_0 - DP$ sebagai input utama rumus angsuran. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Properti seharga Rp800.000.000,00 dibeli dengan DP 20% (Rp160.000.000,00). Pokok pinjaman adalah $L = \text{Rp640.000.000,00}$. Jika tanda jadi Rp10.000.000,00 sudah termasuk DP, sisa DP saat akad tinggal Rp150.000.000,00. Latihan: Hitung $L$ dan rasio DP jika harga mobil Rp320.000.000,00 dibeli dengan DP Rp80.000.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas insentif diskon bunga dari pengembang atau subsidi DP pemerintah.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep pokok awal Bab 1A pada pembelian aset riil yang dilanjutkan di Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung cicilan dari harga penuh properti $P_0$ tanpa mengurangkan DP, sehingga angsuran membengkak secara keliru.</p>
  </details>

  <details>
  <summary><h3>B. Rasio Loan-to-Value (LTV) awal dan evolusi LTV berjalan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio LTV saat akad maupun LTV dinamis selama masa cicilan berdasarkan penurunan saldo pokok $B_t$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi $\text{LTV}_0 = L / P_0 = 1 - d$.</li>
      <li>Definisi LTV berjalan $\text{LTV}_t = B_t / P_t$, baik dengan asumsi harga aset tetap ($P_t = P_0$) maupun terdepresiasi.</li>
      <li>Dampak penurunan nilai kendaraan bermotor terhadap risiko LTV di atas 100% (<em>underwater loan</em>).</li>
      <li>Hubungan batas LTV maksimum dengan kebijakan uang muka minimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio LTV berjalan: $\text{LTV}_t = B_t / P_t$. Jika harga aset terdepresiasi sebesar $\delta$ per periode, $P_t = P_0(1-\delta)^t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan sisa saldo pinjaman $B_t$ (dari Bab 6) dengan taksiran nilai pasar aset $P_t$ pada bulan yang sama untuk memantau keamanan ekuitas debitur. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mobil Rp300.000.000,00 dengan DP 15% ($L=\text{Rp255.000.000,00}$, $\text{LTV}_0 = 85\%$). Jika pada bulan ke-12 harga pasar turun 20% menjadi Rp240.000.000,00 sementara $B_{12}$ masih Rp215.000.000,00, maka $\text{LTV}_{12} = 89{,}58\%$ (naik meski cicilan lancar). Latihan: Hitung kapan $\text{LTV}_t$ turun di bawah 70% bila $P_t$ tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Valuasi pasar aktual menggunakan metode penilai independen (appraisal) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan penurunan saldo Bab 4D dengan profil risiko agunan kredit.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira LTV selalu menurun seiring waktu padahal pada kredit kendaraan DP tipis depresiasi aset bisa lebih cepat dari pelunasan pokok.</p>
  </details>

  <details>
  <summary><h3>C. Analisis dampak kenaikan DP terhadap total kas keluar dan bunga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur penghematan bunga seumur tenor yang diperoleh dari setiap rupiah tambahan uang muka.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Sifat linear $R$, $I_{\text{tot}}$, dan penghematan bunga terhadap ukuran $L$.</li>
      <li>Bukti bahwa tambahan DP sebesar $\Delta DP$ menghemat total bunga sebesar $\Delta DP \cdot (n \cdot \text{CRF}(i,n) - 1)$.</li>
      <li>Trade-off antara memperbesar DP dan mempertahankan dana darurat likuid.</li>
      <li>Penyusunan tabel perbandingan skenario DP 10%, 20%, dan 30%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Penghematan total bunga dari kenaikan DP sebesar $\Delta DP$: $\Delta I_{\text{hemat}} = \Delta DP \cdot (n \cdot \text{CRF}(i,n) - 1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi faktor pengali bunga $M = n \cdot \text{CRF}(i,n) - 1$ untuk parameter $(i,n)$ tetap. Kalikan langsung setiap opsi tambahan $\Delta DP$ dengan $M$ untuk melihat manfaat jangka panjangnya. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada KPR $i=0{,}75\%$, $n=180$, $\text{CRF} = 0{,}01014267$, sehingga $M = 180(0{,}01014267) - 1 = 0{,}82568$. Menambah DP sebesar Rp100.000.000,00 langsung menghemat bunga sebesar Rp82.568.000,00 selama 15 tahun. Latihan: Hitung penghematan bila tenor diperpanjang menjadi 240 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung biaya peluang (<em>opportunity cost</em>) jika tambahan DP tersebut diinvestasikan di instrumen pasar modal.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan faktor CRF dari Bab 3A untuk evaluasi keputusan uang muka.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menaikkan DP Rp100 juta hanya menghemat total kas sebesar Rp100 juta tanpa menghitung penghematan bunga majemuknya.</p>
  </details>

  <details>
  <summary><h3>D. Total dana tunai awal (total cash to close) termasuk biaya transaksi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung seluruh kebutuhan kas di muka ($t=0$) agar debitur tidak hanya menyiapkan DP nominal.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Komponen kas awal: DP, biaya provisi, administrasi, asuransi, pajak pembeli, dan biaya notaris.</li>
      <li>Pembedaan antara biaya yang dibayar tunai di muka dan biaya yang digabung ke pokok (<em>rolled into loan</em>).</li>
      <li>Dampak kapitalisasi biaya transaksi ke pokok terhadap peningkatan cicilan dan total bunga.</li>
      <li>Kesesuaian dengan praktik pelaporan TDP (Total Down Payment) pada kredit kendaraan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kas awal: $C_0 = DP + F_{\text{tunai}}$. Jika biaya sebesar $F_{\text{kredit}}$ dimasukkan ke pokok, maka $L_{\text{efektif}} = P_0 - DP + F_{\text{kredit}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar seluruh komponen biaya di luar DP, pisahkan mana yang wajib dibayar tunai di $t=0$ dan mana yang dikapitalisasi ke $L$, lalu hitung ulang cicilan dari $L_{\text{efektif}}$. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Properti Rp600 juta, DP 20% (Rp120 juta), biaya provisi/notaris/pajak Rp36 juta dibayar tunai memberi $C_0 = \text{Rp156.000.000,00}$. Bila Rp12 juta dari biaya tersebut digabung ke KPR, $L$ naik menjadi Rp492 juta. Latihan: Hitung selisih cicilan 15 tahun ($9\%$ p.a.) jika Rp12 juta dikapitalisasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Besaran tarif pajak (BPHTB) dan jasa notaris bervariasi menurut yurisdiksi daerah sehingga tidak dibakukan sebagai angka tunggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemisahan biaya di Bab 1A dengan perhitungan APR di Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan TDP (Total Down Payment) dengan DP murni saat menghitung pokok $L$, sehingga pokok $L$ tampak lebih kecil dari kenyataan.</p>
  </details>

  <details>
  <summary><h3>E. Skenario perbandingan DP rendah dengan asuransi kredit vs. DP standar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan beban total antara DP rendah yang mewajibkan premi asuransi risiko tambahan dan DP standar tanpa premi tambahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pengaruh premi asuransi kredit (PMI/asuransi gagal bayar) terhadap cicilan bulanan efektif.</li>
      <li>Cara menghitung tingkat bunga efektif implisit akibat premi tambahan.</li>
      <li>Penentuan titik impas waktu ketika tambahan DP tertutup oleh penghematan cicilan.</li>
      <li>Kesesuaian dengan praktik batas LTV perbankan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih kas bulanan: $\Delta R = R_{\text{LTV tinggi}} + \text{PMI} - R_{\text{LTV standar}}$. Periode impas sederhana: $t_{\text{impas}} = \Delta DP / \Delta R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung cicilan kedua skenario termasuk premi asuransi bulanan pada skenario DP rendah, hitung selisihnya, lalu bagi tambahan DP dengan selisih tersebut untuk memperoleh gambaran balik modal awal. [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila DP rendah menghemat kas awal Rp60.000.000,00 namun menaikkan cicilan plus premi sebesar Rp1.200.000,00/bulan, maka dalam 50 bulan tambahan kas keluar telah melampaui penghematan awal. Latihan: Tambahkan faktor diskonto 6% p.a. untuk mencari titik impas yang memperhitungkan nilai waktu uang.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema pembatalan otomatis asuransi PMI mengikuti regulasi negara tertentu dan tidak digeneralisasi ke semua bank.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas analisis Bab 9C ke skenario dengan beban premi tambahan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kedua skenario hanya dari suku bunga nominal yang tertera tanpa memasukkan biaya premi asuransi wajib.</p>
  </details>

  <details>
  <summary><h3>F. Konstruksi skedul pinjaman beruang muka dari nilai aset hingga saldo nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merakit templat lengkap mulai dari blok asumsi harga aset, DP, LTV awal, hingga skedul angsuran penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemisahan blok input aset ($P_0, d, F$) dari blok mesin amortisasi ($L, i, n, R$).</li>
      <li>Penambahan kolom $\text{LTV}_t$ pada tabel skedul.</li>
      <li>Penerapan cek integritas: $\sum P_t = P_0 - DP$.</li>
      <li>Verifikasi otomatis bahwa perubahan $d$ memperbarui seluruh kolom secara dinamis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada baris $t=0$ berlaku $B_0 = P_0(1-d)$ dan $\text{LTV}_0 = 1-d$; pada baris $t=n$ berlaku $B_n = 0$ dan $\text{LTV}_n = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan tiga baris ringkasan di atas header skedul Bab 4 untuk menampilkan $P_0$, $DP$, dan $L$, lalu tautkan sel $B_0$ langsung ke formula <code>=P0*(1-d)</code>. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skedul rumah Rp500 juta dengan DP 20%, $B_0 = \text{Rp400.000.000,00}$ dan kolom $\text{LTV}_t$ turun dari $80\%$ di $t=0$ ke $0\%$ di $t=n$. Latihan: Rancang blok input agar mampu menerima DP dalam bentuk persen maupun nominal rupiah.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada templat terintegrasi satu aset; portofolio multi-pinjaman dibahas pada buku terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9 dan memberi kerangka siap pakai untuk studi kasus KPR Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengunci nilai $B_0$ secara statis (<em>hard-coded</em>) sehingga mengubah persentase DP tidak memperbarui tabel skedul.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Masa Tenggang (Grace Period), Bunga Ditangguhkan, dan Kapitalisasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan jeda sebelum pembayaran pertama dimulai: baik bunga tetap dibayar (interest-only), bunga dikapitalisasi, maupun bunga disubsidi.</p>

  <details>
  <summary><h3>A. Tiga varian masa tenggang pada kontrak pinjaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan masa tenggang dengan pembayaran bunga saja (<em>interest-only</em>), masa tenggang penuh dengan kapitalisasi bunga, dan masa tenggang bebas bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Varian 1: <em>interest-only</em> ($R_t = iL$ sehingga saldo $B_g = L$).</li>
      <li>Varian 2: deferment penuh ($R_t = 0$ sehingga bunga terkapitalisasi $B_g = L(1+i)^g$).</li>
      <li>Varian 3: bebas bunga/bersubsidi ($R_t = 0$, bunga tidak berjalan sehingga $B_g = L$).</li>
      <li>Contoh nyata: kredit pendidikan, kredit investasi proyek, dan masa promo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah masa tenggang selama $g$ periode, saldo awal amortisasi adalah: $B_g = L$ (varian 1 dan 3), atau $B_g = L(1+i)^g$ (varian 2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan varian yang berlaku dari klausul akad sebelum menghitung cicilan pasca-tenggang. Tetapkan panjang masa tenggang $g$ dan sisa periode amortisasi $m = n - g$ (atau $n$ penuh sesuai akad). [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp100.000.000,00 pada $i=1\%$ dengan masa tenggang $g=6$ bulan: pada varian 1 debitur membayar Rp1.000.000,00/bulan lalu $B_6 = L$; pada varian 2 debitur membayar Rp0 lalu $B_6 = 100(1{,}01)^6 = \text{Rp106.152.015,06}$. Latihan: Hitung selisih saldo $B_6$ jika $g=12$ bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada permodelan matematis masa tenggang kontraktual; restrukturisasi moratorium krisis dibahas dalam konteks regulasi terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan konsep akumulasi Retrospektif Bab 7C ($R_k=0$) untuk diterapkan ke jadwal terencana.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan tidak ada pembayaran selama masa tenggang otomatis berarti bunga juga tidak berjalan.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung cicilan setelah masa tenggang bunga terkapitalisasi</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung besaran cicilan $R$ pasca-masa tenggang ketika bunga selama $g$ bulan ditambahkan ke pokok pinjaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penentuan pokok baru terkonsolidasi $L' = L(1+i)^g$.</li>
      <li>Perhitungan cicilan $R = L' / a_{\overline{n}|i}$ jika tenor pelunasan dimulai sesudah $g$.</li>
      <li>Perhitungan cicilan $R = L' / a_{\overline{n-g}|i}$ jika $g$ masuk dalam total tenor $n$.</li>
      <li>Lonjakan total bunga akibat bunga berbunga selama jeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Apabila pembayaran dimulai pada $t = g+1$ dan berlangsung sebanyak $k$ kali, maka $R = L(1+i)^g / a_{\overline{k}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bawa pokok awal $L$ maju ke titik $t=g$ (satu periode sebelum cicilan pertama) agar kembali ke bentuk anuitas biasa, lalu bagi $B_g$ dengan $a_{\overline{k}|i}$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L=\text{Rp100.000.000,00}$, $i=1\%$, jeda kapitalisasi $g=6$ bulan, lalu dilunasi dalam $k=24$ cicilan (mulai bulan ke-7): $B_6 = \text{Rp106.152.015,06}$, sehingga $R = B_6 / a_{\overline{24}|0{,}01} = \text{Rp4.996.943,92}$. Latihan: Bandingkan total bunga terhadap skema tanpa masa tenggang.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kapitalisasi bunga dihitung bulanan sama dengan frekuensi cicilan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung persamaan nilai di $t=g$ yang berakar pada Bab 2A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $R = L / a_{\overline{24}|i}$ tanpa mengalikan pokok dengan $(1+i)^6$, yang mengakibatkan saldo akhir tidak pernah lunas.</p>
  </details>

  <details>
  <summary><h3>C. Masa tenggang interest-only (membayar bunga saja di awal)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun skedul di mana debitur hanya membayar bunga $I_t = iL$ selama $g$ periode pertama sebelum masuk fase amortisasi penuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Stabilitas saldo pokok $B_t = L$ sepanjang $t=1,\dots,g$.</li>
      <li>Peralihan mulus ke cicilan penuh $R = L / a_{\overline{k}|i}$ pada $t=g+1$.</li>
      <li>Kelebihan arus kas awal dibanding beban total bunga yang lebih tinggi.</li>
      <li>Penerapan pada kredit jembatan (<em>bridging loan</em>) dan pembiayaan proyek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $1 \le t \le g$: $R_t = I_t = iL$, $P_t = 0$, $B_t = L$. Untuk $g+1 \le t \le g+k$: $R_t = L/a_{\overline{k}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua blok pada tabel skedul: blok pertama dengan rumus <code>P_t = 0</code> sehingga <code>B_t = B_{t-1}</code>; blok kedua menggunakan rumus anuitas tetap biasa dari saldo $B_g = L$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp100.000.000,00, $i=1\%$, 6 bulan <em>interest-only</em> diikuti 24 bulan amortisasi: total bunga fase awal Rp6.000.000,00 dan fase kedua Rp12.976.333,36 (total bunga Rp18.976.333,36). Latihan: Bandingkan total bunga ini dengan skema kapitalisasi pada Bab 10B.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko gagal bayar pokok (<em>refinancing risk</em>) bila seluruh pokok jatuh tempo sekaligus tanpa amortisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan arus kas terhadap skema pokok tetap di Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan fakta bahwa selama fase <em>interest-only</em> porsi pokok sama sekali tidak berkurang, sehingga sisa pokok saat jatuh tempo masih 100%.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi biaya tersembunyi akibat penundaan pembayaran pertama</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengukur kenaikan total bunga kumulatif ($\Delta I_{\text{tot}}$) antara pinjaman standar dan pinjaman dengan masa tenggang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Perbandingan langsung total kas keluar $g \cdot R_{\text{grace}} + k \cdot R_{\text{amort}} - L$.</li>
      <li>Mengapa varian kapitalisasi selalu menghasilkan total bunga paling besar.</li>
      <li>Pengukuran tingkat penghematan jika debitur memilih membayar bunga saja alih-alih kapitalisasi.</li>
      <li>Pengambilan keputusan untuk masa tenggang opsional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih total bunga antara kapitalisasi dan <em>interest-only</em> (tenor amortisasi sama $k$) adalah $\Delta I = L[(1+i)^g - 1] \cdot (k \cdot \text{CRF}(i,k) - 1) + L[(1+i)^g - 1 - gi]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel perbandingan 3 kolom (Normal, <em>Interest-Only</em>, Kapitalisasi penuh) yang mencantumkan $B_g$, $R_{\text{amort}}$, Total Kas, dan Total Bunga. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus $L=100\text{ jt}, i=1\%, g=6, k=24$: bunga normal = Rp12,98 juta; <em>interest-only</em> = Rp18,98 juta; kapitalisasi penuh = Rp19,93 juta. Kapitalisasi menambah biaya hampir Rp1 juta di atas <em>interest-only</em>. Latihan: Hitung selisihnya jika $i=1{,}5\%$ per bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan nilai waktu uang atas penundaan kas awal; analisis NPV dibahas pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan metrik biaya makro sebagaimana Bab 3C untuk membandingkan fasilitas kredit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih fitur penundaan pembayaran pertama tanpa menyadari bahwa bunga selama jeda akan digulung menjadi utang baru yang berbunga lagi.</p>
  </details>

  <details>
  <summary><h3>E. Konstruksi skedul pinjaman dengan masa tenggang di lembar kerja</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun satu templat skedul fleksibel menggunakan logika kondisional <code>IF</code> untuk menangani $g$ periode masa tenggang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penambahan parameter input <code>g</code> dan indikator jenis masa tenggang (<code>IO</code> / <code>KAP</code>).</li>
      <li>Formula <code>R_t</code> kondisional untuk $t \le g$ versus $t > g$.</li>
      <li>Penanganan baris transisi tepat di $t = g$ dan $t = g+1$.</li>
      <li>Cek integritas penutupan $B_{g+k} = 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logika pembayaran: untuk $t \le g$, $R_t = i B_{t-1}$ (bila <code>IO</code>) atau $0$ (bila <code>KAP</code>). Untuk $t > g$, $R_t = \text{PMT}(i, k, -B_g)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan referensi absolut ke sel <code>$B_g$</code> untuk mengunci pokok awal fase amortisasi. Verifikasi bahwa mengubah <code>g = 0</code> mengembalikan templat ke skedul reguler Bab 4 tanpa galat. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $t=6$ (akhir jeda <code>KAP</code>), kolom $I_6 = i B_5$, $R_6 = 0$, $P_6 = -I_6$ (negatif menandakan penambahan pokok), dan $B_6 = B_5 - P_6 = B_5 + I_6$. Latihan: Terapkan formula kondisional untuk $g=3$ dan $k=12$ serta cek $B_{15} = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan penjadwalan ulang dinamis di tengah masa tenggang.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menyiapkan struktur skedul bersyarat bagi <em>balloon/drop payment</em> di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Melarang nilai $P_t$ negatif di templat, padahal pada masa kapitalisasi $P_t = -I_t$ adalah representasi matematis yang tepat atas kenaikan saldo pokok.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Pembayaran Balloon dan Drop Payment pada Akhir Tenor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penentuan pembayaran penutup tidak seragam, baik yang lebih besar dari cicilan reguler (balloon) maupun lebih kecil (drop payment).</p>

  <details>
  <summary><h3>A. Membedakan balloon payment dan drop payment secara formal</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan definisi serta asal-usul matematis munculnya pembayaran akhir yang berbeda dari cicilan reguler $R$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi <em>balloon payment</em>: $B^* > R$ dibayarkan bersamaan atau menggantikan cicilan terakhir.</li>
      <li>Definisi <em>drop payment</em>: $D^* \lt R$ dibayarkan satu periode sesudah cicilan penuh terakhir.</li>
      <li>Kapan keduanya muncul: nilai $n$ pecahan atau kontrak memang menyisakan nilai residu.</li>
      <li>Penerapan komersial pada kredit kendaraan residual dan pembiayaan properti komersial.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pinjaman dengan cicilan tetap $R$ selama $k = \lfloor n \rfloor$ periode penuh dan residu $r = n - k \in (0,1)$, <em>drop payment</em> pada $t = k+1$ adalah $D^* = B_k (1+i) \lt R$, sedangkan <em>balloon payment</em> pada $t = k$ adalah $R_k^{\text{bal}} = R + B_k > R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $B_k$ memakai metode retrospektif $B_k = L(1+i)^k - R s_{\overline{k}|i}$. Jika $B_k > 0$, debitur dapat memilih menambahkannya ke cicilan ke-$k$ (<em>balloon</em>) atau melunasinya di $k+1$ (<em>drop</em>). [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp50.000.000,00, $i=1\%$, $R=\text{Rp2.000.000,00}$ memiliki $n \approx 28{,}91$. Pada $k=28$, $B_{28} \approx \text{Rp1.807.015,74}$. Maka <em>balloon</em> di bulan ke-28 adalah Rp3.807.015,74, sedangkan <em>drop payment</em> di bulan ke-29 adalah $B_{28}(1{,}01) = \text{Rp1.825.085,90}$. Latihan: Buktikan keduanya ekuivalen secara nilai waktu uang di $t=28$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema <em>refinancing</em> otomatis atas <em>balloon payment</em> saat jatuh tempo; hal itu dikaji di Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil logaritma $n$ pecahan dari Bab 2D dan rumus retrospektif Bab 7B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan bagian desimal $0{,}91 \times R$ sebagai tebakan <em>drop payment</em>; meskipun cukup dekat, hasil pastinya harus dihitung via $B_k(1+i)$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung cicilan reguler untuk pinjaman dengan nilai residu (balloon) tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan angsuran berkala $R$ bila akad menetapkan pembayaran <em>balloon</em> sebesar $F_n$ yang jatuh tempo di akhir tenor $n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Persamaan nilai dengan tambahan suku $F_n v^n$.</li>
      <li>Rumus tertutup $R = (L - F_n v^n) / a_{\overline{n}|i}$.</li>
      <li>Pembedaan antara nilai $F_n$ saja (menggantikan atau menambah $R$ terakhir).</li>
      <li>Pengurangan beban arus kas bulanan dibanding amortisasi penuh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk nilai residu tambahan $F_n$ di $t=n$ selain $n$ cicilan reguler $R$: $L = R a_{\overline{n}|i} + F_n v^n$, sehingga $R = (L - F_n v^n) / a_{\overline{n}|i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Diskontokan terlebih dahulu nilai <em>balloon</em> $F_n$ ke $t=0$ menjadi $F_n v^n$, kurangkan dari pokok $L$, lalu bagi sisanya dengan $a_{\overline{n}|i}$ untuk memperoleh cicilan $R$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mobil Rp300.000.000,00 dibiayai dengan $L=\text{Rp240.000.000,00}$, $i=0{,}8\%$ per bulan, $n=36$, dan residu $F_{36} = \text{Rp80.000.000,00}$. Dengan $v^{36} = 0{,}750678$, $R = (240 - 60{,}054)/31{,}165 = \text{Rp5.774.000-an}$. Latihan: Hitung nilai eksak $R$ dan bandingkan dengan cicilan tanpa residu.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus hanya berlaku jika $F_n \lt L(1+i)^n$; jika $F_n$ terlalu besar, nilai $R$ dapat bernilai negatif (tak realistis).</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi rumus angsuran tetap Bab 3A dengan menambahkan argumen <code>fv</code> non-nol.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $F_n$ langsung dari $L$ tanpa mendiskontokannya dengan $v^n$, sehingga angsuran $R$ menjadi terlalu kecil dan meleset dari pelunasan.</p>
  </details>

  <details>
  <summary><h3>C. Dekomposisi bunga dan pokok pada pinjaman balloon</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menunjukkan bahwa selama periode $t=1,\dots,n-1$, komponen bunga dari porsi residu $F_n$ selalu dibayar rutin sebesar $i F_n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemecahan cicilan $R$ menjadi komponen amortisasi $(L - F_n)/a_{\overline{n}|i}$ ditambah bunga residu $i F_n$.</li>
      <li>Fakta bahwa total bunga pada skema <em>balloon</em> selalu lebih besar daripada amortisasi penuh.</li>
      <li>Evolusi saldo $B_t$ yang melandai menuju $F_n$ alih-alih nol.</li>
      <li>Analisis baris akhir saat $R_n = R + F_n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Identitas ekuivalen: $R = (L - F_n)/a_{\overline{n}|i} + i F_n$, karena $1/a_{\overline{n}|i} - v^n/a_{\overline{n}|i} = i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan pinjaman menjadi dua lapis virtual: satu pinjaman amortisasi penuh sebesar $L - F_n$ dan satu pinjaman <em>interest-only</em> sebesar $F_n$. Tambahkan bunga $i F_n$ pada setiap baris skedul. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $L=240\text{ jt}, F_n=80\text{ jt}, i=0{,}8\%$, debitur membayar bunga residu Rp640.000,00 setiap bulan tanpa mengurangi pokok Rp80 juta itu hingga akhir tenor. Latihan: Buktikan selisih total bunga terhadap amortisasi penuh sebesar $F_n (n i - (1 - v^n) n / a_{\overline{n}|i})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada dekomposisi matematis; tidak membahas risiko kredit saat nilai aset jaminan jatuh di bawah $F_n$.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep <em>interest-only</em> Bab 10C dengan angsuran tetap Bab 3A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap porsi pokok $F_n$ bebas bunga selama masa cicilan hanya karena baru dilunasi pada akhir tenor.</p>
  </details>

  <details>
  <summary><h3>D. Menyusun skedul drop payment untuk batas angsuran tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merakit tabel lengkap untuk kasus di mana debitur membatasi cicilan tepat sebesar $R_{\text{maks}}$ dan menutup sisa utang dengan <em>drop payment</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penghitungan jumlah cicilan penuh $k = \lfloor n \rfloor$.</li>
      <li>Penentuan saldo $B_k$ tepat setelah cicilan penuh terakhir.</li>
      <li>Pembentukan baris $k+1$ dengan $I_{k+1} = i B_k$, $P_{k+1} = B_k$, dan $R_{k+1} = B_k(1+i)$.</li>
      <li>Cek integritas penutupan $B_{k+1} = 0$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $k = \lfloor -\ln(1 - iL/R_{\text{maks}})/\ln(1+i) \rfloor$, maka untuk $1 \le t \le k$ berlaku $R_t = R_{\text{maks}}$, dan pada $t=k+1$ berlaku $R_{k+1} = B_k(1+i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan rekurensi tabel biasa dengan $R_{\text{maks}}$ hingga baris pertama di mana $B_{t-1}(1+i) \le R_{\text{maks}}$; pada baris itu tetapkan $R_t = B_{t-1}(1+i)$ dan $B_t = 0$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $B_{28} = \text{Rp1.807.015,74}$ dan $i=1\%$, maka pada baris ke-29: $I_{29} = \text{Rp18.070,16}$, $P_{29} = \text{Rp1.807.015,74}$, $R_{29} = \text{Rp1.825.085,90}$, dan $B_{29} = 0{,}00$. Latihan: Terapkan prosedur yang sama bila $R_{\text{maks}} = \text{Rp3.000.000,00}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Prosedur ini mengasumsikan $R_{\text{maks}} > iL$ agar saldo pasti menurun tiap periode.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi implementasi skedul untuk kasus Bab 11A.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan rumus <code>R_t = R_maks</code> terus berjalan di baris terakhir sehingga saldo akhir $B_{k+1}$ berubah menjadi negatif.</p>
  </details>

  <details>
  <summary><h3>E. Risiko arus kas dan evaluasi kelayakan pembayaran balloon</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai kecukupan likuiditas debitur saat menghadapi lonjakan arus kas di akhir tenor serta batas rasio residu.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Rasio <em>balloon</em> terhadap pokok awal ($F_n / L$).</li>
      <li>Perhitungan cadangan bulanan yang harus ditabung sendiri agar sanggup melunasi $F_n$.</li>
      <li>Uji sensitivitas bila bunga tabungan cadangan lebih rendah dari bunga pinjaman.</li>
      <li>Penerapan praktis dalam keputusan pembelian kendaraan atau ruko.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika debitur menyisihkan dana bulanan ke instrumen berbunga $j$ per bulan, setoran cadangan wajib adalah $S = F_n / s_{\overline{n}|j}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total beban bulanan riil $R + S$ untuk membandingkan pinjaman <em>balloon</em> secara adil terhadap pinjaman amortisasi penuh tanpa residu. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $F_{36} = \text{Rp80.000.000,00}$ dan tabungan menghasilkan $j=0{,}3\%$ per bulan, debitur perlu menyisihkan $S = 80 / s_{\overline{36}|0{,}003} \approx \text{Rp2.106.000,00}$ per bulan di atas cicilan $R$. Latihan: Bandingkan $R+S$ dengan cicilan amortisasi penuh.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhitungan nilai masa depan <em>sinking fund</em> secara penuh untuk tujuan akuntansi utang berada di Buku 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dengan perspektif manajemen likuiditas sebelum memasuki topik pelunasan dipercepat Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Terpikat oleh rendahnya cicilan bulanan <em>balloon</em> tanpa memperhitungkan strategi pelunasan nilai residu di akhir masa kontrak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pembayaran Dipercepat, Pelunasan Sebagian, dan Pemangkasan Tenor</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi penghematan bunga dan pemangkasan tenor dari pembayaran ekstra baik satu kali (lump-sum) maupun rutin tiap bulan.</p>

  <details>
  <summary><h3>A. Pengaruh setoran tambahan pokok satu kali (lump-sum prepayment)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung saldo baru, sisa tenor baru, atau cicilan baru setelah debitur menyetor tambahan pokok $E$ pada periode ke-$t$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Syarat kontrak bahwa setoran $E$ langsung mengurangi pokok (<em>principal-only</em>) bukan membayar cicilan di muka.</li>
      <li>Opsi 1 (Recast cicilan): tenor tetap $n$, cicilan turun menjadi $R_{\text{baru}} = (B_t - E)/a_{\overline{n-t}|i}$.</li>
      <li>Opsi 2 (Potong tenor): cicilan tetap $R$, sisa tenor memendek menjadi $k_{\text{baru}}$.</li>
      <li>Perbandingan total penghematan bunga antara Opsi 1 dan Opsi 2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setelah setoran ekstra $E$ pada waktu $t$, saldo menjadi $B_t' = B_t - E$. Pada Opsi 2, sisa periode baru adalah $k_{\text{baru}} = -\ln(1 - i B_t' / R) / \ln(1+i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan lebih dahulu apakah bank menerapkan opsi potong tenor atau turun cicilan. Kurangkan $E$ langsung dari $B_t$, lalu hitung ulang $k_{\text{baru}}$ (atau $R_{\text{baru}}$) dan bandingkan total bunga baru terhadap bunga awal. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp100.000.000,00, $i=1\%$, $n=24$ ($R=\text{Rp4.707.347,22}$). Di $t=12$ saldo $B_{12} = \text{Rp52.982.716,17}$. Jika menyetor $E=\text{Rp15.000.000,00}$ ($B_{12}'=\text{Rp37.982.716,17}$) dengan cicilan tetap, sisa tenor turun dari 12 bulan ke $k_{\text{baru}} \approx 8{,}45$ bulan (lunas ~3,5 bulan lebih cepat). Latihan: Hitung $R_{\text{baru}}$ bila memilih opsi turun cicilan.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup potongan penalti pelunasan dini; analisis net setelah penalti dibahas pada Bab 12D.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan nilai saldo $B_t$ dari Bab 6B dan rumus logaritma tenor dari Bab 2D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetor uang ekstra tanpa konfirmasi tertulis bahwa dana langsung memotong pokok, sehingga bank justru menahannya sebagai uang muka angsuran bulan depan (tidak menghemat bunga).</p>
  </details>

  <details>
  <summary><h3>B. Strategi tambahan cicilan rutin bulanan (extra monthly payment)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung pemendekan tenor dan penghematan bunga kumulatif ketika debitur menambahkan nominal konstan $\Delta R$ pada setiap cicilan.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pembentukan pembayaran efektif baru $R' = R + \Delta R$.</li>
      <li>Penghitungan tenor baru $n' = -\ln(1 - iL / R') / \ln(1+i)$.</li>
      <li>Besarnya penghematan bunga pada KPR 15-20 tahun akibat tambahan Rp500.000,00/bulan.</li>
      <li>Aturan praktis kapan tambahan rutin lebih efektif daripada menunggu dana besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total penghematan bunga kotor: $\Delta I = (n R - L) - (n' R' - L) = nR - n'R'$, dengan $n'$ dievaluasi presisi termasuk pecahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan $\Delta R$ ke $R$ untuk memperoleh $R'$, hitung $n'$, susun baris akhir untuk <em>drop payment</em>, lalu bandingkan total kas keluar baru terhadap $nR$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada KPR Rp500.000.000,00, $i=0{,}75\%$, $n=180$, $R=\text{Rp5.071.332,76}$ ($I_{\text{tot}}=\text{Rp412.839.897,00}$). Menambah $\Delta R = \text{Rp500.000,00}$ memangkas tenor menjadi ~152,2 bulan (hemat ~28 bulan) dan memangkas puluhan juta bunga. Latihan: Hitung persentase penghematan bunga jika $\Delta R = \text{Rp1.000.000,00}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi bahwa $\Delta R$ konsisten dibayarkan tanpa jeda sepanjang sisa tenor.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan prinsip yang sama dengan Bab 11D untuk menentukan <em>drop payment</em> pada periode terakhir $n'$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan bunga hanya dengan mengalikan $R \times (n - n')$ tanpa memperhitungkan tambahan $\Delta R$ yang telah disetor selama $n'$ bulan.</p>
  </details>

  <details>
  <summary><h3>C. Metode pembayaran dwi-mingguan (biweekly payment) vs. bulanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedakan mekanisme setoran setengah cicilan setiap dua minggu (26 kali/tahun = 13 bulan penuh) dan mengukur percepatan pelunasannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Mengapa 26 pembayaran sebesar $R/2$ setara dengan 13 cicilan bulanan dalam setahun.</li>
      <li>Perbedaan <em>true biweekly</em> (bunga dihitung per 2 minggu) vs. <em>simulated biweekly</em> (1/12 cicilan ekstra per bulan).</li>
      <li>Dampak penurunan tenor pada pinjaman jangka panjang.</li>
      <li>Evaluasi biaya administrasi bila pihak ketiga menawarkan program dwi-mingguan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ekuivalensi tahunan: $26 \times (R/2) = 13 R$, sehingga terdapat tambahan pokok efektif $R/12$ per bulan pada skema simulasi bulanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alih-alih membayar biaya layanan program dwi-mingguan, uji skenario menaikkan cicilan bulanan menjadi $(13/12)R$ dan bandingkan penghematan bunganya. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $R=\text{Rp4.800.000,00}$, membayar setengahnya tiap 2 minggu memberi total Rp62.400.000,00/tahun, identik dengan membayar Rp5.200.000,00 tiap bulan (ekstra Rp400.000,00/bulan). Latihan: Hitung pemangkasan tenor pada pinjaman 180 bulan ($i=0{,}75\%$) bila menerapkan ekstra $R/12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada kesetaraan arus kas; penjadwalan gaji dwi-mingguan di luar bahasan.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan kasus khusus Bab 12B dengan $\Delta R = R/12$.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan jumlah 26 periode dwi-mingguan dengan 24 periode semi-bulanan (dua kali sebulan), sehingga melupakan satu bulan penuh cicilan ekstra.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung penghematan bersih setelah penalti pelunasan dipercepat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menilai apakah pelunasan ekstra tetap menguntungkan setelah memperhitungkan klausul penalti $p \times E$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi penalti proporsional $P_{\text{denda}} = p \cdot E$ dan penalti tetap.</li>
      <li>Penghematan bunga bersih: $\Delta I_{\text{bersih}} = \Delta I_{\text{kotor}} - p E$.</li>
      <li>Penentuan titik waktu paling optimal dalam masa tenor untuk melakukan setoran ekstra.</li>
      <li>Syarat kelayakan ekonomis: $\Delta I_{\text{kotor}} > p E$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelunasan ekstra sebesar $E$ pada waktu $t$ menguntungkan secara nominal apabila $\Delta I_{\text{kotor}}(t, E) - p E > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terlebih dahulu penghematan bunga kotor $\Delta I_{\text{kotor}}$ (Bab 12A), kurangkan nominal penalti $p E$, lalu bandingkan apakah rasio $\Delta I_{\text{bersih}}/E$ masih memadai. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika setoran $E=\text{Rp15.000.000,00}$ pada $t=12$ menghemat bunga kotor Rp1.050.000,00 sementara penalti bank 2% adalah Rp300.000,00, penghematan bersih masih positif Rp750.000,00. Latihan: Cari tarif penalti maksimum $p_{\max}$ yang membuat pelunasan menjadi impas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan terhadap imbal hasil alternatif bila dana $E$ ditaruh di deposito atau SBN (<em>opportunity cost</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan komponen penalti dari Bab 6D ke dalam analisis pelunasan sebagian Bab 12A.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengurungkan niat melunasi hanya karena mendengar kata penalti tanpa menghitung perbandingan nominal terhadap penghematan bunga.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun skedul pembanding sebelum dan sesudah prepayment</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun tabel komparasi berdampingan untuk memvisualisasikan perbedaan saldo $B_t$, tenor, dan total bunga akibat pelunasan ekstra.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penambahan kolom opsional <code>Ekstra (E_t)</code> pada tabel skedul Bab 4.</li>
      <li>Formula <code>B_t = MAX(0, B_{t-1} - P_t - E_t)</code> agar saldo tidak minus.</li>
      <li>Pembuatan ringkasan KPI: Tenor Hemat, Bunga Hemat, dan Rasio Efektivitas.</li>
      <li>Cek integritas $\sum (P_t + E_t) = L$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan kolom ekstra $E_t$: $I_t = i B_{t-1}$, $R_t = \min(R, B_{t-1}(1+i))$, $P_t = R_t - I_t$, dan $B_t = \max(0, B_{t-1} - P_t - E_t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gandakan skedul dasar menjadi dua blok sejajar (Dasar vs. Dipercepat), tautkan ke satu sel input <code>E_t</code>, dan tampilkan selisih total bunga di baris paling atas sebagai KPI. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus Bab 12A ($E_{12}=15\text{ jt}$), baris ke-21 menampilkan $B_{21}=0$ pada skedul Dipercepat, sedangkan skedul Dasar masih menyisakan saldo sekitar Rp13,8 juta. Latihan: Tambahkan baris ke-2 untuk melihat efek dua kali setoran ekstra ($E_6$ dan $E_{12}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi bahwa setiap setoran ekstra diizinkan tanpa syarat minimal atau periode kunci (<em>lock-in period</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi alat simulasi praktis pada studi kasus KPR Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $E_t$ dari kolom pembayaran $R_t$ tanpa memastikannya teralokasi penuh ke pokok (mengurangi $B_t$), sehingga bunga bulan berikutnya tidak turun maksimal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pinjaman Pokok Tetap (Equal Principal) vs. Anuitas Tetap</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan skema amortisasi pokok tetap (angsuran menurun) terhadap anuitas tetap (angsuran konstan) dari segi rumus, saldo, dan total bunga.</p>

  <details>
  <summary><h3>A. Struktur matematis pinjaman pokok tetap (equal principal)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan cicilan, bunga, dan saldo pinjaman pada skema di mana pelunasan pokok selalu sama besar sebesar $L/n$ tiap periode.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pokok konstan $P_t = L/n$ untuk semua $t=1,\dots,n$.</li>
      <li>Penurunan saldo linear $B_t = L (1 - t/n)$.</li>
      <li>Beban bunga deret aritmetika $I_t = i L (1 - (t-1)/n)$.</li>
      <li>Total angsuran menurun linear $R_t = L/n + i B_{t-1}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada skema pokok tetap: $P_t = L/n$, $B_t = L(n-t)/n$, $I_t = iL(n-t+1)/n$, dan $R_t = L/n + iL(n-t+1)/n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi $L$ dengan $n$ untuk mengisi seluruh kolom $P_t$, lalu hitung bunga tiap bulan secara linear dari $B_{t-1}$ dan jumlahkan $R_t = P_t + I_t$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman $L=\text{Rp100.000.000,00}$, $i=1\%$, $n=24$ memberi $P_t = \text{Rp4.166.666,67}$ tetap. Cicilan pertama $R_1 = 4.166.666{,}67 + 1.000.000{,}00 = \text{Rp5.166.666,67}$, lalu turun tepat Rp41.666,67 tiap bulan hingga $R_{24} = \text{Rp4.208.333,33}$. Latihan: Hitung $R_{12}$ dan $B_{12}$ secara langsung tanpa membuat tabel.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema ini lazim pada kredit korporasi/investasi jangka menengah di Indonesia; jarang dipakai pada KPR ritel karena cicilan awal tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung terhadap anuitas tetap yang dibahas di Bab 3-5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $I_t = iL(n-t)/n$ (memakai saldo akhir) alih-alih $iL(n-t+1)/n$ (memakai saldo awal).</p>
  </details>

  <details>
  <summary><h3>B. Rumus tertutup total bunga skema pokok tetap</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung total bunga selama tenor menggunakan deret aritmetika $I_{\text{tot}}^{\text{PT}} = i L (n+1)/2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penurunan rumus dari penjumlahan $1 + 2 + \dots + n = n(n+1)/2$.</li>
      <li>Perbandingan rata-rata saldo terutang yang selalu tepat setengah $L$ (plus penyesuaian awal).</li>
      <li>Mengapa total bunga selalu lebih kecil dibanding anuitas tetap pada $(L, i, n)$ yang sama.</li>
      <li>Kecepatan perhitungan tanpa membangun satu baris pun tabel.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total bunga kumulatif pokok tetap: $I_{\text{tot}}^{\text{PT}} = \frac{i L (n + 1)}{2}$. Total pembayaran: $T = L + I_{\text{tot}}^{\text{PT}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan suku bunga periodik $i$ dengan pokok $L$, lalu kalikan faktor $(n+1)/2$. Bandingkan langsung terhadap $nR - L$ dari skema anuitas. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $L=100\text{ jt}, i=1\%, n=24$, total bunga pokok tetap adalah $0{,}01 \times 100 \times 25/2 = \text{Rp12.500.000,00}$. Sebagai bandingannya, anuitas tetap menghasilkan Rp12.976.333,36 (hemat Rp476.333,36). Latihan: Hitung selisih total bunga bila tenor menjadi $n=60$ bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan total bunga nominal tidak mempertimbangkan perbedaan nilai waktu uang atas cicilan awal yang lebih berat pada pokok tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan total bunga makro Bab 3C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $n/2$ alih-alih $(n+1)/2$, yang membuat total bunga kurang sebesar $iL/2$.</p>
  </details>

  <details>
  <summary><h3>C. Titik potong angsuran dan profil arus kas kedua skema</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menemukan periode tepat ketika cicilan skema pokok tetap turun ke bawah cicilan konstan anuitas tetap.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Kondisi awal: $R_1^{\text{PT}} > R^{\text{anuitas}}$ dan kondisi akhir: $R_n^{\text{PT}} \lt R^{\text{anuitas}}$.</li>
      <li>Penentuan bulan silang $t^*$ ketika $R_{t^*}^{\text{PT}} \le R^{\text{anuitas}}$.</li>
      <li>Kaitan dengan kesamaan nilai sekarang (NPV kedua skema tetap tepat sama dengan $L$ di bunga $i$).</li>
      <li>Dampak pada kelayakan arus kas tahun pertama debitur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Titik silang terjadi saat $L/n + iL(n-t^*+1)/n = R$, yaitu $t^* = n + 1 - \frac{n}{i}\left(\frac{R}{L} - \frac{1}{n}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kolom $R_t$ kedua skema dalam satu tabel gabungan; tandai bulan pertama di mana selisih $R_t^{\text{PT}} - R$ berubah tanda dari positif ke negatif. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $L=100\text{ jt}, i=1\%, n=24$, $R=\text{Rp4.707.347,22}$ dan $R_1^{\text{PT}}=\text{Rp5.166.666,67}$ (turun Rp41.666,67/bulan). Sekitar bulan ke-12 cicilan pokok tetap mulai lebih ringan dari anuitas. Latihan: Tentukan nilai bulat $t^*$ secara eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perpotongan nominal; analisis preferensi risiko suku bunga dibahas pada Buku 11.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan tabel Bab 4 dan Bab 13A untuk membantu pemilihan struktur kontrak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan skema pokok tetap mutlak lebih menguntungkan secara NPV di tingkat bunga pinjaman $i$, padahal NPV keduanya sama persis yaitu $L$.</p>
  </details>

  <details>
  <summary><h3>D. Evolusi saldo pokok dan risiko ekuitas negatif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan kecepatan penurunan saldo $B_t$ antara pokok tetap (linear) dan anuitas tetap (cekung).</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pada setiap $0 \lt t \lt n$, saldo pokok tetap selalu lebih rendah dari anuitas tetap.</li>
      <li>Keunggulan pokok tetap bagi pembiayaan aset yang cepat menyusut nilainya (kendaraan/mesin).</li>
      <li>Perhitungan selisih saldo maksimum di sekitar pertengahan tenor.</li>
      <li>Implikasi terhadap biaya pelunasan dini (<em>payoff</em>) jika kontrak dihentikan di tengah jalan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih saldo: $\Delta B_t = B_t^{\text{anuitas}} - B_t^{\text{PT}} = R a_{\overline{n-t}|i} - L(1 - t/n) > 0$ untuk $1 \le t \lt n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta B_t$ pada kuartil $t = n/4, n/2, 3n/4$ untuk mengukur berapa besar ruang ekuitas tambahan yang terbentuk pada skema pokok tetap. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $t=12$ ($L=100\text{ jt}, i=1\%, n=24$), $B_{12}^{\text{PT}} = \text{Rp50.000.000,00}$ sedangkan $B_{12}^{\text{anuitas}} = \text{Rp52.982.716,17}$ (selisih Rp2.982.716,17). Latihan: Hitung selisih pada $t=6$ dan $t=18$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas akuntansi depresiasi fisik aset (materi tersebut berada di Buku 12).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis LTV Bab 9B dengan variasi struktur pelunasan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira pada akhir tenor kedua skema menyisakan saldo berbeda; keduanya tetap tepat berakhir di nol ($B_n = 0$).</p>
  </details>

  <details>
  <summary><h3>E. Kriteria memilih pokok tetap vs. anuitas tetap bagi debitur</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun matriks keputusan praktis berdasarkan profil pendapatan, tujuan aset, dan rencana pelunasan awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Kondisi ideal anuitas tetap: pendapatan stabil dan prioritas cicilan awal terjangkau.</li>
      <li>Kondisi ideal pokok tetap: arus kas awal kuat atau rencana pelunasan dini/pengurangan risiko depresiasi.</li>
      <li>Perbandingan kelayakan rasio utang terhadap pendapatan (DTI) pada bulan pertama.</li>
      <li>Ringkasan kelebihan dan keterbatasan kuantitatif kedua skema.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Skema dipilih dengan memeriksa kendala $R_1 \le R_{\max}$ terlebih dahulu sebelum meminimalkan $I_{\text{tot}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji apakah pendapatan debitur lolos syarat $R_1^{\text{PT}} \le R_{\max}$. Jika lolos dan tujuan utama adalah menghemat total bunga, pokok tetap unggul; jika tidak lolos, anuitas tetap wajib dipilih. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Debitur dengan batas cicilan Rp5.000.000,00/bulan pada kasus $L=100\text{ jt}, i=1\%, n=24$ lolos skema anuitas ($R=\text{Rp4.707.347,22}$) tetapi gagal uji awal skema pokok tetap ($R_1=\text{Rp5.166.666,67}$). Latihan: Tentukan berapa DP minimal agar debitur lolos syarat $R_1^{\text{PT}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mempertimbangkan perbedaan bunga promo antara produk bank karena parameter dibandingkan ceteris paribus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13 dan mengantar kasus perubahan bunga dinamis Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Merekomendasikan pokok tetap semata-mata karena total bunganya lebih kecil tanpa menguji kesanggupan membayar pada 6 bulan pertama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perubahan Suku Bunga (Repricing) dan Suku Bunga Mengambang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan ulang skedul pinjaman ketika suku bunga berubah di tengah tenor (repricing/floating rate) melalui metode re-amortisasi saldo tersisa.</p>

  <details>
  <summary><h3>A. Mekanisme reset suku bunga dan penetapan saldo transisi $B_t$</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan langkah baku saat suku bunga berubah dari $i_1$ menjadi $i_2$ tepat setelah pembayaran ke-$t$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Prinsip bahwa perubahan bunga tidak mengubah saldo pokok historis $B_t$ yang sudah tercatat.</li>
      <li>Cara menghitung $B_t$ tepat sebelum <em>reset</em> memakai metode prospektif atau tabel berjalan.</li>
      <li>Penetapan sisa tenor $k = n - t$ untuk menghitung angsuran baru.</li>
      <li>Konsep masa <em>fixed-rate</em> diikuti <em>floating-rate</em> pada KPR Indonesia.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada titik <em>repricing</em> $t$: $B_t = R_1 a_{\overline{n-t}|i_1}$, lalu cicilan baru menjadi $R_2 = B_t / a_{\overline{n-t}|i_2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung terlebih dahulu $B_t$ memakai suku bunga lama $i_1$, lalu kunci $B_t$ sebagai pokok awal baru, ganti suku bunga ke $i_2$, dan hitung ulang cicilan dengan sisa tenor $n-t$. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp500.000.000,00, $n=180$, bunga tetap 3 tahun pertama ($t=36$) sebesar $6\%$ p.a. ($i_1=0{,}5\%$, $R_1=\text{Rp4.219.284,12}$). Saldo $B_{36} = \text{Rp431.958.000-an}$. Saat bunga naik ke $9\%$ p.a. ($i_2=0{,}75\%$) untuk sisa 144 bulan, $R_2$ melonjak ke sekitar Rp4.915.000-an. Latihan: Hitung nilai eksak $B_{36}$ dan $R_2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memprediksi arah suku bunga acuan bank sentral; model menerima skenario $i_2$ sebagai input.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil saldo prospektif Bab 6B ke perubahan kondisi kontrak.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang $R_2$ menggunakan pokok awal $L$ dan tenor penuh $n$, alih-alih saldo tersisa $B_t$ dan sisa tenor $n-t$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung ulang sisa tenor bila cicilan dijaga konstan saat bunga naik</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menganalisis opsi alternatif saat <em>repricing</em>: mempertahankan nominal cicilan $R_1$ dan membiarkan sisa tenor memanjang (atau memendek).</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Syarat keberadaan solusi berhingga: $R_1 > i_2 B_t$.</li>
      <li>Terjadinya amortisasi negatif bila $R_1 \lt i_2 B_t$.</li>
      <li>Perhitungan sisa tenor baru $k_{\text{baru}} = -\ln(1 - i_2 B_t / R_1)/\ln(1+i_2)$.</li>
      <li>Trade-off antara kenyamanan arus kas bulanan dan kenaikan drastis total bunga.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selama $R_1 > i_2 B_t$, sisa periode baru adalah $k_{\text{baru}} = -\ln(1 - i_2 B_t / R_1) / \ln(1+i_2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji dulu apakah $R_1$ masih sanggup menutup bunga bulan pertama pasca-<em>reset</em> ($i_2 B_t$). Jika ya, hitung $k_{\text{baru}}$ dan selisih perpanjangan tenor $k_{\text{baru}} - (n-t)$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus Bab 14A ($B_{36} \approx 432\text{ jt}, i_2=0{,}75\%$), bunga bulan ke-37 saja sebesar Rp3.240.000,00. Karena $R_1=4.219.284$ masih lebih besar, pinjaman tetap lunas namun sisa tenor membengkak dari 144 bulan menjadi lebih dari 190 bulan. Latihan: Tentukan batas suku bunga $i_{2,\max}$ di mana $R_1$ tak lagi cukup membayar bunga.</p>
  <h4>Batas Cakupan</h4>
  <p>Banyak kontrak KPR mewajibkan penyesuaian cicilan ($R_2$) alih-alih perpanjangan tenor; pastikan memeriksa klausul akad.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan syarat $R > iL$ Bab 2D pada konteks suku bunga mengambang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menahan cicilan lama saat bunga naik tidak membawa konsekuensi apa pun bagi panjang masa utang.</p>
  </details>

  <details>
  <summary><h3>C. Skema bunga berjenjang (step-rate) dan batas kenaikan (rate cap)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memodelkan kontrak yang memuat beberapa tingkat bunga berbeda secara terjadwal serta mekanisme batas atas kenaikan bunga (<em>cap</em>).</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Representasi segmen suku bunga $[i_1, i_2, i_3]$ pada rentang periode masing-masing.</li>
      <li>Mekanisme <em>periodic cap</em> (batas kenaikan per kali reset) dan <em>lifetime cap</em> (batas maksimum seumur tenor).</li>
      <li>Perhitungan cicilan bertahap dari satu segmen ke segmen berikutnya.</li>
      <li>Pengaruh batas atas terhadap pengamanan anggaran debitur.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas suku bunga efektif pasca-<em>reset</em> ke-$s$: $i_s^{\text{berlaku}} = \min(i_s^{\text{pasar}},\ i_{s-1} + c_{\text{per}},\ i_1 + c_{\text{life}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan suku bunga berlaku tiap blok menggunakan fungsi <code>MIN</code> terhadap kedua <em>cap</em>, lalu jalankan re-amortisasi saldo bertahap dari blok pertama hingga blok terakhir. [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman 5 tahun dengan bunga 10% tahun 1-2, 12% tahun 3-4, dan 14% tahun 5 (contoh <em>step-rate</em> CFPB) harus dihitung per segmen menggunakan saldo akhir tiap blok sebagai saldo awal blok berikutnya. Latihan: Terapkan <em>periodic cap</em> 1,5% per reset pada contoh tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar pengungkapan APR tunggal untuk <em>step-rate</em> dibahas pada Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas konsep <em>repricing</em> tunggal Bab 14A menjadi multi-segmen.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan ketiga tingkat bunga secara aritmetika untuk mencari satu cicilan tetap, padahal metode itu melanggar rekurensi saldo.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung suku bunga efektif gabungan (composite yield) pada pinjaman repricing</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung satu tingkat bunga efektif gabungan (IRR) untuk mengevaluasi keseluruhan kontrak multi-bunga dari $t=0$ hingga $t=n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penyusunan garis waktu penuh berisi $L$ di $t=0$ dan deret cicilan $[R_1, R_2, \dots, R_n]$.</li>
      <li>Pemanfaatan fungsi <code>IRR</code> pada lembar kerja.</li>
      <li>Mengapa bunga gabungan lebih dekat ke bunga pada tahun-tahun awal (saat saldo masih besar).</li>
      <li>Kesesuaian dengan pedoman <em>composite APR</em> pada Regulation Z § 1026.22.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku bunga periodik gabungan $i^*$ adalah akar dari persamaan nilai $L = \sum_{t=1}^{n} R_t (1 + i^*)^{-t}$, dan bunga nominal gabungan $i^{(12)} = 12 i^*$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Masukkan arus kas lengkap mulai $t=0$ (bernilai $+L$) hingga $t=n$ (bernilai $-R_t$) ke satu kolom, lalu panggil fungsi <code>=IRR(rentang)*12</code>. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menurut CFPB § 1026.22, pinjaman USD 10.000 bertenor 5 tahun dengan bunga 10% (2 th), 12% (2 th), 14% (1 th) menghasilkan APR gabungan 10,75% (jauh di bawah rata-rata sederhana 11,6% karena saldo awal jauh lebih besar). Latihan: Hitung IRR gabungan untuk kasus Bab 14A.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengukur tingkat bunga gabungan tanpa memasukkan potongan biaya provisi awal (dibahas pada Bab 15).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan metode numerik IRR untuk perhitungan APR di Bab 15 dan bunga efektif dari <em>flat</em> di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata berbobot waktu atas tingkat bunga tiap segmen tanpa memperhitungkan bahwa saldo pokok jauh lebih besar di awal tenor.</p>
  </details>

  <details>
  <summary><h3>E. Membangun skedul pinjaman suku bunga mengambang yang fleksibel</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merakit tabel skedul yang menerima satu kolom input suku bunga $i_t$ per baris sehingga siap disimulasikan untuk segala skenario pasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penambahan kolom <code>i_t</code> (suku bunga periodik berlaku pada bulan $t$).</li>
      <li>Formula <code>R_t</code> otomatis memakai fungsi <code>PMT(i_t, n - t + 1, -B_{t-1})</code> ketika <code>i_t &lt;&gt; i_{t-1}</code>.</li>
      <li>Pengujian skenario dasar, optimis (-100 bps), dan pesimis (+200 bps).</li>
      <li>Verifikasi penutupan $B_n = 0$ di akhir seluruh skenario.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Logika re-amortisasi per baris: jika $i_t = i_{t-1}$ maka $R_t = R_{t-1}$; jika $i_t \neq i_{t-1}$ maka $R_t = \text{PMT}(i_t, n-t+1, -B_{t-1})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tambahkan kolom <code>i_t</code> tepat di sebelah kanan periode $t$, gunakan referensi dinamis pada rumus bunga $I_t = i_t B_{t-1}$, dan uji dengan mengubah satu sel $i_{37}$ untuk memastikan seluruh baris ke bawah ikut menyesuaikan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $i_1$ sampai $i_{36}$ diisi $0{,}5\%$ dan $i_{37}$ sampai $i_{180}$ diisi $0{,}75\%$, skedul otomatis mere-amortisasi di baris ke-37 dan tetap tepat nol di baris ke-180. Latihan: Simulasikan tiga kenaikan bertahap masing-masing +0,5% p.a. setiap 24 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi perubahan suku bunga hanya terjadi tepat pada tanggal jatuh tempo bulanan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan menyediakan templat adaptif untuk uji stres KPR Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu sel input bunga global absolut <code>$i$</code> sehingga tidak mampu melacak riwayat bunga yang berbeda antar-periode.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Biaya Provisi, Administrasi, dan Perhitungan APR Menurut Metode Aktuaria</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan cara memasukkan seluruh biaya muka ke dalam perhitungan Annual Percentage Rate (APR) sesuai metodologi aktuaria Regulation Z.</p>

  <details>
  <summary><h3>A. Pemisahan suku bunga kontrak dari biaya keuangan (finance charge)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi komponen biaya mana yang wajib masuk ke dalam perhitungan APR dan bagaimana biaya tersebut menurunkan dana bersih diterima.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Konsep <em>amount financed</em>: $L_{\text{bersih}} = L - F_{\text{wajib}}$.</li>
      <li>Biaya yang umumnya masuk <em>finance charge</em>: provisi, biaya administrasi kredit, biaya survei wajib.</li>
      <li>Perbedaan antara biaya muka dibayar tunai vs. dipotong langsung dari pencairan.</li>
      <li>Mengapa dua bank dengan bunga kontrak sama bisa memiliki APR berbeda jauh.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan keseimbangan APR (metode aktuaria): $L - F = \sum_{t=1}^{n} R_t (1 + i_{\text{APR}})^{-t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftarkan semua biaya wajib yang dibayar debitur demi memperoleh kredit, jumlahkan menjadi $F$, kurangkan dari $L$ untuk mendapatkan <em>amount financed</em>, sementara cicilan $R_t$ tetap dihitung dari $L$. [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp100.000.000,00, bunga kontrak $i^{(12)}=12\%$, $n=24$ ($R=\text{Rp4.707.347,22}$). Dengan potongan provisi 2% ($F=\text{Rp2.000.000,00}$), debitur hanya menerima Rp98.000.000,00 di $t=0$ namun tetap mengangsur Rp4.707.347,22/bulan. Latihan: Tentukan arus kas bersih di $t=0$ bila ditambah biaya admin Rp500.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengaturan biaya spesifik yang dikecualikan dari <em>finance charge</em> merujuk pada regulasi lokal; prinsip matematis merujuk pada CFPB Regulation Z.</p>
  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti pembedaan $L$ dan $L_{\text{bersih}}$ dari Bab 1A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung APR dengan menyertakan pokok penuh $L$ (melupakan potongan $F$), sehingga APR keluar tepat sama dengan bunga kontrak.</p>
  </details>

  <details>
  <summary><h3>B. Menyelesaikan APR bulanan dengan metode numerik dan fungsi IRR/RATE</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan tingkat bunga periodik efektif $i_{\text{APR}}$ yang menyelesaikan persamaan $L - F = R a_{\overline{n}|i_{\text{APR}}}$ beserta konversi tahunannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Ketiadaan rumus aljabar tertutup untuk mencari $i$ dari $a_{\overline{n}|i}$.</li>
      <li>Penggunaan fungsi <code>RATE(n, -R, L-F)</code> untuk pembayaran seragam.</li>
      <li>Penggunaan fungsi <code>IRR</code> untuk arus kas tidak seragam.</li>
      <li>Pembedaan antara APR nominal ($12 \cdot i_{\text{APR}}$) dan APY/EAR efektif tahunan ($(1+i_{\text{APR}})^{12}-1$).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Berdasarkan Appendix J Regulation Z: $\text{APR} = m \cdot i_{\text{APR}}$, sedangkan suku bunga efektif tahunan $\text{EAR} = (1 + i_{\text{APR}})^m - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk pinjaman seragam, gunakan <code>=RATE(n, -R, L-F)*12</code>. Selalu periksa hasil dengan mensubstitusikan kembali $i_{\text{APR}}$ ke rumus $R a_{\overline{n}|i_{\text{APR}}}$ untuk memastikan nilainya kembali ke $L-F$. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan kasus Bab 15A ($L-F=98\text{ jt}, n=24, R=\text{Rp4.707.347,22}$): <code>=RATE(24, -4707347.22, 98000000)</code> memberi $i_{\text{APR}} \approx 1{,}1705\%$/bulan, sehingga $\text{APR} = 14{,}05\%$ (naik >2 poin persentase di atas bunga kontrak 12%) dan $\text{EAR} = 14{,}99\%$. Latihan: Hitung APR bila tenor diperpanjang menjadi 48 bulan dengan provisi 2% tetap.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan seluruh interval pembayaran seragam (reguler).</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan teknik pencarian akar numerik yang juga dipakai pada Bab 14D dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan APR versi Regulation Z ($12 \times i_{\text{APR}}$) dengan EAR ($(1+i_{\text{APR}})^{12}-1$) saat membandingkan dokumen dari yurisdiksi berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Toleransi akurasi APR dan konsep unit-period dalam Regulation Z</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memahami standar ketepatan resmi $\pm 1/8\%$ (transaksi reguler) dan $\pm 1/4\%$ (transaksi tidak reguler) serta penentuan <em>unit-period</em>.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi <em>unit-period</em> sebagai interval umum tersering ($\le 1$ tahun).</li>
      <li>Aturan toleransi $\pm 0{,}125\%$ untuk transaksi reguler dan $\pm 0{,}25\%$ untuk transaksi tidak reguler menurut § 1026.22(a).</li>
      <li>Perbedaan perlakuan transaksi tunggal (<em>single advance, single payment</em>).</li>
      <li>Tujuan toleransi untuk mencegah sengketa teknis akibat pembulatan desimal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat kepatuhan: $|\text{APR}_{\text{terungkap}} - \text{APR}_{\text{eksak}}| \le 0{,}125\%$ (reguler) atau $\le 0{,}25\%$ (tidak reguler).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi dahulu apakah seluruh interval dan nominal pembayaran seragam (reguler) atau memuat jeda/<em>balloon</em> (tidak reguler) untuk menetapkan batas toleransi verifikasi. [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika APR eksak suatu KPR reguler adalah 14,05%, maka rentang pengungkapan yang dinilai akurat berada pada 13,925% hingga 14,175%. Latihan: Tentukan apakah APR 14,20% untuk pinjaman tidak reguler dengan APR eksak 14,00% memenuhi syarat toleransi.</p>
  <h4>Batas Cakupan</h4>
  <p>Merupakan standar acuan CFPB AS yang dipelajari sebagai tolok ukur matematis keterbukaan informasi kredit.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konvensi tanggal jatuh tempo Bab 1B dengan standar kepatuhan angka.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan batas toleransi tidak reguler $\pm 0{,}25\%$ pada pinjaman anuitas standar yang seharusnya mengikuti batas ketat $\pm 0{,}125\%$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan dampak provisi pada pinjaman pendek vs. jangka panjang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan secara kuantitatif mengapa potongan provisi tetap $F$ melambungkan APR secara drastis pada pinjaman bertenor pendek tetapi kecil pada tenor panjang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penyebaran beban biaya muka $F$ ke sepanjang umur tenor $n$.</li>
      <li>Aproksimasi cepat kenaikan APR: $\Delta \text{APR} \approx \frac{2 F}{L \cdot T}$ (untuk tenor $T$ tahun pendek).</li>
      <li>Risiko melunasi lebih cepat saat debitur sudah membayar provisi tinggi di muka.</li>
      <li>Pemilihan paket kredit: bunga rendah + provisi tinggi vs. bunga sedang + provisi nol.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $n \to \infty$, pengaruh biaya tetap $F/L$ terhadap $i_{\text{APR}}$ menyusut karena teramortisasi dalam lebih banyak periode.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung APR untuk tenor 6, 12, 24, dan 60 bulan dengan potongan provisi tetap 2%. Buat perbandingan agar debitur memahami bahaya biaya admin tetap pada pinjaman jangka pendek. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Provisi 2% pada bunga kontrak 12% menaikkan APR menjadi sekitar 19,2% pada tenor 6 bulan, 15,8% pada 12 bulan, 14,05% pada 24 bulan, dan hanya ~12,9% pada 60 bulan. Latihan: Cari titik impas (bulan ke berapa) antara Tawaran A (bunga 9%, provisi 2%) dan Tawaran B (bunga 9,5%, provisi 0%).</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi cepat tidak menggantikan pencarian akar eksak untuk keputusan kontrak akhir.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis biaya transaksi Bab 9D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai biaya provisi 2% selalu ringan pada semua kredit tanpa melihat seberapa pendek tenor pinjaman.</p>
  </details>

  <details>
  <summary><h3>E. Uji banding dua penawaran kredit berbeda struktur biaya</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun prosedur perbandingan adil antara dua produk kredit yang berbeda kombinasi bunga kontrak, provisi, dan administrasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Standarisasi arus kas bersih kedua opsi di $t=0$ hingga $t=n$.</li>
      <li>Pembandingan ganda melalui metrik APR dan total kas keluar bersih.</li>
      <li>Pemeriksaan kesetaraan tenor $n$ sebelum membandingkan APR.</li>
      <li>Pengambilan keputusan ketika debitur berencana melunasi lebih awal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika kedua tawaran memiliki tenor $n$ sama, opsi dengan $i_{\text{APR}}$ lebih rendah selalu mendominasi dari segi biaya efektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun dua kolom arus kas di lembar kerja (mulai $t=0$ sebesar $L-F$ hingga $t=n$ sebesar $-R$), hitung <code>IRR</code> masing-masing, lalu pilih opsi dengan APR terendah (serta cek ulang pada skenario pelunasan dipercepat di $t=n/2$). [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bank A menawarkan $L=100\text{ jt}, n=24$, bunga 11%, provisi 3% ($L-F=97\text{ jt}, R=\text{Rp4.660.784,48}$, APR 14,13%). Bank B menawarkan bunga 12,5%, provisi 0,5% ($L-F=99{,}5\text{ jt}, R=\text{Rp4.730.731,20}$, APR 13,02%). Bank B lebih murah secara efektif. Latihan: Cek apakah Bank B tetap lebih murah jika kedua pinjaman dilunasi penuh di bulan ke-12.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyertakan penilaian kualitas layanan, fleksibilitas penalti, atau syarat jaminan tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi kerangka uji perbandingan pada Bab 18 dan Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih Bank A hanya karena bunga promosinya 11% lebih kecil dari 12,5% tanpa mengonversi potongan provisi 3% menjadi APR.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Aturan Merchant's Rule dan U.S. Rule pada Pembayaran Tidak Teratur</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan dua metode klasik penyelesaian pinjaman jangka pendek dengan pembayaran parsial tidak berjadwal: Merchant's Rule dan U.S. Rule.</p>

  <details>
  <summary><h3>A. Mekanisme Merchant's Rule pada pinjaman berbunga sederhana</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan cara menghitung sisa utang menggunakan bunga sederhana di mana pokok awal dan setiap setoran parsial masing-masing diakumulasikan ke tanggal jatuh tempo.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Asumsi bunga sederhana (tidak berbunga-berbunga) hingga tanggal jatuh tempo $T$.</li>
      <li>Akumulasi pokok awal: $L(1 + r T)$.</li>
      <li>Akumulasi tiap setoran parsial $R_k$ yang dibayar pada $t_k$: $R_k(1 + r(T - t_k))$.</li>
      <li>Saldo akhir di $T$: selisih kedua akumulasi tersebut.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut <em>Merchant's Rule</em>: $B_T^{\text{MR}} = L(1 + rT) - \sum_{k=1}^{m} R_k [1 + r(T - t_k)]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversikan seluruh jarak waktu ke pecahan tahun menggunakan basis hari kontrak (misal 365 hari), majukan $L$ ke $T$, majukan setiap $R_k$ ke $T$, lalu kurangkan. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pinjaman Rp10.000.000,00 berbunga sederhana $r=12\%$ setahun jatuh tempo 180 hari ($T=180/360=0{,}5$). Debitur membayar Rp4.000.000,00 pada hari ke-60. Maka $B_T = 10(1{,}06) - 4(1 + 0{,}12 \times 120/360) = 10{,}60 - 4{,}16 = \text{Rp6.440.000,00}$. Latihan: Hitung $B_T$ jika ada setoran kedua Rp3.000.000,00 pada hari ke-120.</p>
  <h4>Batas Cakupan</h4>
  <p>Lazim hanya untuk pinjaman jangka pendek ($\le 1$ tahun); bukan standar KPR atau kredit konsumen jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkenalkan variasi non-amortisasi majemuk sesuai cakupan Broverman Bab 3.4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $(1+r)^{T-t_k}$ (bunga majemuk) alih-alih bunga sederhana $1 + r(T-t_k)$ saat menerapkan <em>Merchant's Rule</em>.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme U.S. Rule dan perlakuan bunga terakrual tak terbayar</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip <em>U.S. Rule</em> yang membebankan bunga akrual ke setiap tanggal pembayaran parsial tanpa mengapitalisasi bunga yang belum lunas.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Setiap kali pembayaran $R_k$ masuk di $t_k$, hitung bunga akrual $I_k = B_{k-1} \cdot r \cdot (t_k - t_{k-1})$.</li>
      <li>Jika $R_k \ge I_k$, bayar lunas bunga akrual lalu sisa $R_k - I_k$ mengurangi pokok $B_{k-1}$.</li>
      <li>Jika $R_k \lt I_k$, tidak terjadi kapitalisasi; bunga sisa ditampung terpisah hingga pembayaran berikutnya cukup menutupnya.</li>
      <li>Kesesuaian dengan standar hukum CFPB § 1026.22.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $R_k \ge I_k^{\text{akrual}}$: $B_k = B_{k-1} - (R_k - I_k^{\text{akrual}})$. Jika $R_k \lt I_k^{\text{akrual}}$, maka $B_k = B_{k-1}$ dan bunga tertunda $U_k = I_k^{\text{akrual}} - R_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh transaksi secara kronologis, hitung selisih hari dari transaksi sebelumnya, uji apakah $R_k$ menutup seluruh bunga tertunda plus bunga baru, lalu perbarui saldo pokok dan kantong bunga tertunda. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Melanjutkan kasus Bab 16A ($L=10\text{ jt}, r=12\%$, bayar Rp4.000.000,00 hari ke-60): bunga hari 0-60 adalah $10 \times 0{,}12 \times 60/360 = \text{Rp200.000,00}$, sehingga pokok turun menjadi $B_{60} = 10 - 3{,}8 = \text{Rp6.200.000,00}$. Di hari ke-180, $B_{180} = 6{,}2(1 + 0{,}12 \times 120/360) = \text{Rp6.448.000,00}$. Latihan: Hitung selisihnya dengan <em>Merchant's Rule</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dari metode aktuaria yang mengapitalisasi bunga tak terbayar ke dalam pokok berbunga.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan langsung aturan non-kapitalisasi terhadap metode aktuaria Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan bunga yang belum terbayar $U_k$ ke dalam pokok $B_k$ saat $R_k \lt I_k$, yang mengubah <em>U.S. Rule</em> menjadi metode aktuaria.</p>
  </details>

  <details>
  <summary><h3>C. Perbedaan hasil akhir antara U.S. Rule, Merchant's Rule, dan metode aktuaria</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan secara kuantitatif saldo akhir ketiga metode ketika pembayaran dilakukan teratur, lebih besar dari bunga, atau lebih kecil dari bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pada contoh Bab 16A-16B, <em>U.S. Rule</em> memberi saldo lebih besar Rp8.000,00 daripada <em>Merchant's Rule</em>.</li>
      <li>Penyebab selisih: pada <em>U.S. Rule</em> bunga Rp200.000,00 dipetik lebih awal dan langsung menghasilkan bunga lagi secara tersirat.</li>
      <li>Kesetaraan <em>U.S. Rule</em> dan metode aktuaria ketika setiap pembayaran selalu $\ge$ bunga terakrual.</li>
      <li>Mengapa debitur perlu mengetahui metode yang dipakai kreditur pada kontrak jangka pendek.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih klasik 1-setoran ($R_1 \ge I_1$): $B_T^{\text{USR}} - B_T^{\text{MR}} = L r^2 t_1 (T - t_1) > 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ketiga metode berdampingan pada dua kasus: (a) $R_1 > I_1$ (setoran cukup menutup bunga), dan (b) $R_1 \lt I_1$ (setoran kurang dari bunga) agar perbedaan perlakuan terlihat jelas. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Verifikasi rumus selisih pada Bab 16A-16B: $10.000.000 \times (0{,}12)^2 \times (60/360) \times (120/360) = \text{Rp8.000,00}$, tepat cocok dengan $\text{Rp6.448.000,00} - \text{Rp6.440.000,00}$. Latihan: Tentukan berapa selisihnya jika pembayaran dilakukan di hari ke-90 (titik tengah).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sengketa hukum yurisdiksi lokal mengenai metode mana yang wajib dipakai jika kontrak diam.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teori klasik Broverman Bab 3.4 dengan aturan regulasi CFPB Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira <em>Merchant's Rule</em> dan <em>U.S. Rule</em> selalu memberikan angka akhir yang persis sama.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung bunga akrual harian di antara dua tanggal jatuh tempo</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan beban bunga berjalan untuk pelunasan di tengah bulan (<em>odd-day payoff</em>) berdasarkan selisih hari aktual.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Konvensi jumlah hari: <em>actual/365</em>, <em>actual/360</em>, dan 30/360.</li>
      <li>Perhitungan <em>per diem interest</em> (bunga per hari) dari saldo pokok terakhir.</li>
      <li>Penentuan total kas pelunasan di hari ke-$d$ sesudah tanggal jatuh tempo terakhir.</li>
      <li>Mengapa surat pelunasan resmi bank selalu mencantumkan tanggal kedaluwarsa penawaran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Bunga harian (<em>per diem</em>): $I_{\text{hari}} = B_t \cdot r_{\text{tahunan}} / D$, dengan $D \in \{360, 365\}$. Total pelunasan setelah $d$ hari adalah $Q = B_t + d \cdot I_{\text{hari}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cari tanggal pembayaran terakhir dan tanggal rencana pelunasan, hitung selisih hari kalender $d$, kalikan $B_t$ dengan $r/D$ untuk memperoleh <em>per diem</em>, lalu tambahkan $d \cdot I_{\text{hari}}$ ke $B_t$. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo KPR $B_{36} = \text{Rp431.958.000,00}$, bunga 9% p.a., basis <em>actual/365</em> memberi bunga harian Rp106.510,19/hari. Jika melunasi 12 hari sesudah jatuh tempo bulan ke-36, total pokok plus bunga berjalan adalah Rp433.236.122,30. Latihan: Hitung selisihnya jika bank memakai basis <em>actual/360</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup penalti pelunasan dini atau biaya administrasi penutupan rekening.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi perhitungan <em>payoff quote</em> Bab 6D agar akurat pada tanggal acak non-jatuh tempo.</p>
  <h4>Kesalahan umum</h4>
  <p>Melunasi hanya sebesar saldo akhir bulan lalu tanpa menyediakan bunga berjalan <em>per diem</em>, sehingga rekening tetap tercatat menunggak sisa bunga.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun log transaksi tanggal acak untuk audit pinjaman jangka pendek</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merancang tabel transaksi berbasis tanggal kalender aktual (bukan periode 1, 2, 3 tetap) untuk mengaudit kontrak kredit fleksibel.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Kolom wajib: Tanggal, Deskripsi, Selisih Hari ($\Delta d$), Bunga Akrual, Kantong Bunga Tertunda, Pembayaran, dan Saldo Pokok.</li>
      <li>Penggunaan fungsi selisih tanggal di spreadsheet (<code>=A3-A2</code>).</li>
      <li>Pemisahan tegas antara logika <em>U.S. Rule</em> dan logika kapitalisasi.</li>
      <li>Pemanfaatan untuk memverifikasi pinjaman modal kerja atau rekening koran.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap baris transaksi ke-$k$: $\Delta d_k = \text{Tgl}_k - \text{Tgl}_{k-1}$ dan $I_k = B_{k-1} \cdot r \cdot \Delta d_k / D$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan fungsi <code>MIN</code> untuk menentukan berapa porsi pembayaran yang masuk ke bunga tertunda dan bunga baru, sisanya otomatis mengurangi saldo pokok. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada baris hari ke-60, <code>=A3-A2</code> menghasilkan 60 hari, bunga Rp200.000,00 terpotong lunas dari setoran Rp4.000.000,00, dan saldo turun menjadi Rp6.200.000,00. Latihan: Simulasikan setoran kecil Rp100.000,00 di hari ke-60 (kurang dari bunga) untuk memantau kantong bunga tertunda Rp100.000,00.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sistem <em>core banking</em> untuk transaksi harian berjumlah ribuan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menyiapkan keahlian perancangan tabel audit di Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih hari dengan asumsi setiap bulan 30 hari padahal tanggal pada lembar kerja berformat kalender aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Konstruksi Tabel Skedul Pinjaman dan Audit Pembulatan Akhir</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tata kelola perancangan templat skedul profesional, pengendalian pembulatan per baris, penyesuaian cicilan terakhir, dan uji ketahanan formula.</p>

  <details>
  <summary><h3>A. Arsitektur lembar kerja profesional: pemisahan input, mesin hitung, dan ringkasan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menata struktur lembar kerja amortisasi dalam tiga zona terpisah agar bebas kesalahan pengeditan dan mudah dibaca pihak lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Zona Ringkasan Eksekutif (KPI: $R$, $I_{\text{tot}}$, $T$, APR, dan status cek integritas).</li>
      <li>Zona Input Parameter yang diberi penanda warna khusus dan validasi data.</li>
      <li>Zona Mesin Skedul berisi seluruh baris $t=0$ hingga $t=n$ tanpa satu pun angka diketik manual.</li>
      <li>Penerapan nama rentang (<em>Named Ranges</em>) untuk keterbacaan formula.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sel rumus di zona skedul hanya merujuk pada zona input melalui referensi absolut (misal <code>$C$5</code>) atau baris tepat di atasnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kelompokkan 6 input inti di baris 3-8, letakkan 4 indikator cek integritas tepat di sampingnya, dan mulai header tabel skedul pada baris 12 ke bawah dengan fitur <em>freeze panes</em>. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pengguna mengubah tenor dari 180 ke 120 bulan pada satu sel input, seluruh 4 KPI di atas dan baris skedul otomatis berhenti di $B_{120}=0$. Latihan: Terapkan validasi data agar sel input bunga menolak nilai negatif atau lebih dari 100%.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada perancangan tata letak spreadsheet fungsional; tidak membahas estetika desain grafis dashboard.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan tabel dasar Bab 4 menjadi produk kerja yang siap dipakai ulang di Bab 18-20.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur angka input langsung di dalam formula baris (misal <code>=B12*0.0075</code>), sehingga saat suku bunga berubah hanya sebagian baris yang diperbarui.</p>
  </details>

  <details>
  <summary><h3>B. Kebijakan pembulatan bunga dan cicilan per baris (round-to-rupiah/sen)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan dampak pembulatan di tingkat tampilan (format angka) terhadap pembulatan nilai tersimpan memakai fungsi <code>ROUND</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Perbedaan kritis antara membulatkan tampilan sel versus membulatkan nilai komputasi dengan <code>ROUND(x, 0)</code> atau <code>ROUND(x, 2)</code>.</li>
      <li>Bagaimana pembulatan nilai tersimpan mencegah selisih '1 rupiah hantu' saat tabel dicetak dan dijumlahkan manual.</li>
      <li>Penggunaan <code>ROUND(i * B_{t-1}, 2)</code> dan <code>ROUND(R, 2)</code> secara konsisten.</li>
      <li>Pemantauan akumulasi selisih pembulatan pada baris akhir $t=n$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada kebijakan pembulatan presisi $d$ desimal: $I_t^* = \text{ROUND}(i B_{t-1}^*, d)$, $P_t^* = R_t^* - I_t^*$, dan $B_t^* = B_{t-1}^* - P_t^*$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan jumlah desimal $d$ (0 untuk rupiah penuh, 2 untuk sen) di satu sel konfigurasi, lalu bungkus rumus bunga dan cicilan reguler dalam fungsi <code>ROUND</code>. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila $I_t = \text{Rp1.234.567,44}$ dibulatkan hanya di tampilan, jumlah 12 baris dapat tampak meleset Rp3,00 dari hasil penjumlahan manual. Memakai <code>ROUND(..., 0)</code> membuat seluruh penjumlahan cetak 100% cocok. Latihan: Ukur selisih $B_{24}$ antara tanpa <code>ROUND</code> dan dengan <code>ROUND(..., 0)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembulatan khusus akuntansi perbankan berbasis <em>banker's rounding</em> (<em>round half to even</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan analisis bias pembulatan Bab 3B ke tingkat baris penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kolom tabel tercetak dengan kalkulator lalu bingung mengapa hasilnya berbeda beberapa rupiah dari baris <code>TOTAL</code> Excel.</p>
  </details>

  <details>
  <summary><h3>C. Penyesuaian otomatis angsuran terakhir $R_n$ agar saldo tepat nol</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Merumuskan logika kondisional baris penutup sehingga berapa pun residu pembulatan yang terkumpul, saldo akhir $B_n$ selalu persis 0,00.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Formula khusus baris terakhir $t=n$: $P_n = B_{n-1}$ dan $R_n = B_{n-1} + I_n$.</li>
      <li>Generalisasi ke seluruh baris memakai <code>IF(t=n, B_{t-1}+I_t, R)</code>.</li>
      <li>Pemeriksaan besaran penyesuaian $|R_n - R|$ agar tidak menyembunyikan kesalahan formula besar.</li>
      <li>Pengaturan otomatis ketika tenor $n$ diubah secara dinamis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Formula pembayaran kondisional: $R_t = \begin{cases} R^* & \text{jika } t \lt n \\ B_{t-1}^* + I_t^* & \text{jika } t = n \end{cases}$, yang menjamin $B_n^* = 0$ tepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan formula kondisional di kolom pembayaran dan pasang ambang peringatan bila $|R_n - R^*|$ melebihi Rp10.000,00 (tanda adanya kesalahan input, bukan sekadar pembulatan). [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada skedul 24 bulan dengan cicilan bulat Rp4.707.347,00, formula baris ke-24 otomatis menyesuaikan $R_{24}$ menjadi sekitar Rp4.707.353,00 (selisih ~Rp6,00) dan menghasilkan $B_{24}=0{,}00$. Latihan: Tulis formula Google Sheets yang memadukan <code>IF</code> dan <code>ROUND</code> untuk baris $t=1\dots 360$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika selisih $R_n - R^*$ sangat besar (ribuan hingga jutaan rupiah), periksa kembali pembulatan suku bunga $i$ atau mode <code>BEGIN/END</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin syarat penutupan tabel $B_n=0$ yang diminta oleh Cek Integritas Bab 4E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus sisa Rp5,93 di $B_{24}$ dengan mengetik angka 0 manual, sehingga merusak konsistensi $\sum P_t = L$.</p>
  </details>

  <details>
  <summary><h3>D. Pencegahan bug klasik spreadsheet: tanda minus, sel kosong, dan tenor melampaui batas</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengidentifikasi dan mengeliminasi empat galat teknis paling umum ketika skedul amortisasi diadaptasi untuk berbagai tenor $n$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Menyembunyikan baris $t > n$ dengan <code>IF(t > $n, "", ...)</code> agar tidak muncul saldo negatif.</li>
      <li>Penggunaan <code>IFERROR</code> hanya untuk baris kosong terencana, bukan menyembunyikan kesalahan rumus.</li>
      <li>Pencegahan referensi melingkar (<em>circular reference</em>).</li>
      <li>Uji ketahanan pada tiga kondisi ekstrem: $i=0\%$, $n=1$, dan $n=360$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Syarat perlindungan batas: untuk setiap $t > n$, keluaran baris wajib kosong/nol dan tidak ikut menambah error pada fungsi <code>SUM</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jalankan pengujian kotak hitam (<em>black-box test</em>) dengan memasukkan tiga kasus ekstrem ($i=0\%$, $n=1$, $n=360$) lalu pastikan tidak ada satu pun galat <code>#DIV/0!</code>, <code>#VALUE!</code>, atau <code>#NUM!</code> yang muncul. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $i=0\%$, rumus klasik $L i/(1-(1+i)^{-n})$ menghasilkan <code>#DIV/0!</code>; gunakan <code>IF(i=0, L/n, PMT(...))</code> untuk menanganinya dengan aman. Latihan: Modifikasi rumus skedul Anda agar tetap mulus ketika $n=1$ bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penanganan error makro atau integrasi API perbankan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi daftar cek teknis sebelum templat digunakan untuk simulasi kasus nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan <code>IFERROR(rumus, 0)</code> secara menyeluruh sehingga galat formula serius tertutupi diam-diam oleh angka nol.</p>
  </details>

  <details>
  <summary><h3>E. Membangun tabel ringkasan tahunan dari skedul bulanan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Meringkas skedul bulanan yang panjang (misal 180-360 baris) ke dalam tabel tahunan yang ringkas menggunakan fungsi <code>SUMIFS</code>.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penambahan kolom penanda tahun: <code>Tahun = ROUNDUP(t/12, 0)</code>.</li>
      <li>Agregasi pokok tahunan, bunga tahunan, dan total bayar tahunan dengan <code>SUMIFS</code>.</li>
      <li>Saldo akhir tahun diambil dari baris bulan ke-$12k$ menggunakan <code>INDEX/MATCH</code> atau <code>XLOOKUP</code>.</li>
      <li>Verifikasi bahwa jumlah seluruh tahun kembali sama dengan jumlah total skedul bulanan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total pokok tahun ke-$k$: $\sum_{t=12(k-1)+1}^{12k} P_t$; saldo akhir tahun ke-$k$: $B_{12k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat tabel 15 baris (untuk KPR 15 tahun) di sebelah kanan skedul, gunakan <code>SUMIFS</code> berbasis kolom <code>Tahun</code>, dan cek bahwa kolom Total Pokok Tahunan tepat berjumlah $L$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada KPR 15 tahun ($L=500\text{ jt}, i=0{,}75\%$), tabel ringkasan menampilkan secara jelas bahwa pada Tahun 1 debitur membayar bunga jauh lebih besar daripada pokok, sedangkan pada Tahun 15 hampir seluruh cicilan menjadi pokok. Latihan: Tambahkan kolom persentase pokok lunas kumulatif per tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tahun ke-1 dimulai tepat dari periode $t=1$ (tidak dipotong tahun kalender Januari-Desember).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan agregasi rentang Bab 5C-5D ke penyajian laporan tahunan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan kolom Saldo Akhir dalam tabel ringkasan tahunan (saldo adalah variabel stok, bukan arus kas sehingga tidak boleh dijumlahkan).</p>
  </details>

  <details>
  <summary><h3>F. Daftar periksa audit akhir sebelum distribusi templat skedul</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menetapkan protokol 6 titik audit final untuk memastikan berkas skedul bebas dari kesalahan aritmetika maupun pelanggaran asumsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Cek 1: $\sum P_t = L$ dan $B_n = 0{,}00$.</li>
      <li>Cek 2: $\sum R_t = \sum I_t + \sum P_t$.</li>
      <li>Cek 3: kecocokan 3 titik saldo dengan rumus prospektif/retrospektif.</li>
      <li>Cek 4: batas kewajaran penyesuaian cicilan terakhir $|R_n - R^*|$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek 5: uji kasus $i=0\%$ dan $n=1$. Cek 6: dokumentasi jelas atas basis hari, konvensi akhir bulan, dan satuan mata uang.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai keenam cek pada satu panel <code>STATUS AUDIT</code> di pojok kanan atas templat memakai formula otomatis yang berubah menjadi teks <code>LULUS</code> hanya bila seluruh kondisi bernilai <code>TRUE</code>. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Panel status menampilkan <code>LULUS</code> bila <code>AND(ABS(sum_P - L)&lt;0.01, ABS(B_n)&lt;0.01, ...)</code> terpenuhi. Latihan: Lakukan audit 6 titik pada skedul Bab 18 dan Bab 19.</p>
  <h4>Batas Cakupan</h4>
  <p>Audit ini berlaku untuk integritas matematis berkas; aspek kepatuhan regulasi konsumen ditinjau terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 sebagai prasyarat sebelum menyusun dua studi kasus besar (Bab 18 dan Bab 19).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan templat skedul ke pengguna akhir tanpa mengunci sel formula atau tanpa menyertakan panel cek otomatis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Kredit Kendaraan Bermotor dan Bunga Flat vs. Efektif</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh prinsip skedul pinjaman pada kasus nyata kredit kendaraan bermotor (KKB), membedah bunga flat, TDP, dan konversi ke bunga efektif.</p>

  <details>
  <summary><h3>A. Anatomi penawaran KKB: OTR, TDP, DP murni, dan pokok utang</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membedah brosur simulasi kredit kendaraan bermotor untuk mengekstrak pokok pembiayaan sebenarnya ($L$).</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi harga OTR (<em>On The Road</em>).</li>
      <li>Perbedaan DP murni dan TDP (<em>Total Down Payment</em>) yang mencakup angsuran pertama (ADDM), provisi, admin, dan asuransi.</li>
      <li>Skema ADDB (<em>Angsuran Dibayar Di Belakang</em>) vs. ADDM (<em>Angsuran Dibayar Di Muka</em>).</li>
      <li>Penghitungan nilai pokok yang benar-benar dibiayai perusahaan pembiayaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada skema ADDM, pembayaran awal di $t=0$ mencakup $DP + R + F_{\text{tunai}}$, sehingga sisa pokok yang diamortisasi sebanyak $n-1$ kali adalah $L_{\text{sisa}} = P_0 - DP - R$ (atau seluruhnya berbasis $\ddot{a}_{\overline{n}|i}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan rincian komponen TDP sebelum membandingkan dua brosur diler; pisahkan biaya asuransi kendaraan agar tidak bercampur dengan pokok atau bunga. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mobil OTR Rp300.000.000,00, DP 20% (Rp60 juta), $L = \text{Rp240.000.000,00}$. Bila skema ADDM, angsuran bulan pertama langsung masuk ke TDP sehingga sisa cicilan tinggal 35 bulan lagi setelah serah terima unit. Latihan: Hitung pokok bersih bila asuransi Rp15 juta dikapitalisasi ke pokok.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbandingan tarif premi asuransi TLO versus <em>all-risk</em> secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan Bab 2C (anuitas di muka) dan Bab 9D (total kas awal).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung suku bunga efektif dari TDP penuh tanpa memisahkan uang muka, asuransi, dan biaya admin.</p>
  </details>

  <details>
  <summary><h3>B. Rumus cicilan bunga flat dan mengapa tidak mencerminkan bunga efektif</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung angsuran bulanan dari tawaran bunga <em>flat</em> $r_f$ dan membuktikan mengapa nilainya hampir dua kali lipat bunga efektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Rumus angsuran <em>flat</em>: $R_{\text{flat}} = L/n + L \cdot r_f / 12$.</li>
      <li>Mengapa bunga <em>flat</em> selalu mengalikan pokok awal $L$ meski saldo terus berkurang.</li>
      <li>Aproksimasi cepat: $i_{\text{eff}} \approx \frac{2 n}{n + 1} r_f$.</li>
      <li>Visualisasi perbandingan bunga bulanan tetap vs. bunga efektif atas saldo menurun.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Total bunga <em>flat</em> selama $T = n/12$ tahun adalah $I_{\text{flat}} = L \cdot r_f \cdot T$, dan cicilan bulanan $R_{\text{flat}} = (L + I_{\text{flat}}) / n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_{\text{flat}}$ dari brosur, lalu hitung suku bunga efektif bulanan sebenarnya dengan <code>=RATE(n, -R_flat, L)*12</code>. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $L=\text{Rp240.000.000,00}$, $n=36$ bulan, bunga <em>flat</em> $r_f = 5\%$ p.a. memberi total bunga Rp36.000.000,00 dan $R_{\text{flat}} = \text{Rp7.666.666,67}$/bulan. Hasil <code>RATE</code> menunjukkan bunga efektif sebenarnya sebesar ~9,31% p.a. (hampir dua kali lipat angka <em>flat</em>!). Latihan: Gunakan aproksimasi $\frac{2n}{n+1}r_f$ untuk menaksir nilainya.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi $\frac{2n}{n+1}r_f$ makin meleset pada tenor sangat panjang atau bunga tinggi; selalu verifikasi dengan <code>RATE</code>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi bunga <em>flat</em> Bab 1C ke teknik numerik Bab 15B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan tawaran KKB bunga <em>flat</em> 5% secara langsung dengan KPR bunga efektif 8% dan menyimpulkan KKB jauh lebih murah.</p>
  </details>

  <details>
  <summary><h3>C. Menyusun skedul amortisasi efektif ekuivalen untuk KKB bunga flat</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menerjemahkan satu cicilan <em>flat</em> ke dalam tabel amortisasi efektif standar agar debitur tahu sisa pokok sebenarnya saat ingin melunasi dini.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Penggunaan $i_{\text{eff}}$ bulanan hasil <code>RATE</code> untuk menjalankan rekurensi $I_t = i_{\text{eff}} B_{t-1}$.</li>
      <li>Perbedaan antara saldo akuntansi efektif $B_t$ dan perhitungan sisa pokok sederhana versi konsumen.</li>
      <li>Dampak aturan <em>Rule of 78s</em> (bila masih digunakan pada sebagian kredit lama) versus metode efektif.</li>
      <li>Uji penutupan $B_n = 0$ tepat di bulan terakhir.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada metode efektif ekuivalen: $I_t = i_{\text{eff}}/12 \cdot B_{t-1}$, $P_t = R_{\text{flat}} - I_t$, dan $B_t = B_{t-1} - P_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi sel bunga periodik dengan keluaran <code>RATE(n, -R_flat, L)</code> tanpa pembulatan kasar, lalu jalankan rekurensi 6 kolom seperti Bab 4. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus Bab 18B ($L=240\text{ jt}, n=36, R=\text{Rp7.666.666,67}$), di bulan ke-1 bunga efektif adalah Rp1.862.000-an (bukan Rp1.000.000,00). Setelah 12 bulan, sisa pokok efektif lebih tinggi dibanding dugaan linear 2/3 pokok awal. Latihan: Hitung saldo efektif $B_{12}$ dan bandingkan dengan $240 \times 24/36 = 160\text{ jt}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kontrak pembiayaan konsumen aktual di Indonesia tunduk pada klausul akad masing-masing perusahaan pembiayaan.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan kepada debitur mengapa pelunasan dini KKB terasa lebih mahal dari sisa jumlah cicilan dikurangi bunga rata-rata.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sisa pokok KKB setelah separuh tenor sebagai tepat $L/2$; pada bunga efektif porsi awal didominasi bunga.</p>
  </details>

  <details>
  <summary><h3>D. Analisis skema kredit kendaraan dengan bunga promo 0% vs. diskon tunai</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menentukan secara objektif apakah lebih menguntungkan mengambil promo 'bunga 0%' atau mengambil diskon pembelian tunai plus pinjaman normal.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Mengidentifikasi biaya tersembunyi pada promo bunga 0% (kehilangan diskon tunai, admin lebih tinggi, DP lebih besar).</li>
      <li>Memperlakukan diskon tunai yang hilang sebagai <em>finance charge</em> implisit $F$.</li>
      <li>Menghitung APR implisit dari skema promo 0%.</li>
      <li>Pengambilan keputusan berdasarkan nilai sekarang arus kas.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika harga tunai setelah diskon adalah $P_{\text{tunai}}$ dan harga promo 0% adalah $P_{\text{promo}}$, maka bunga implisit tersembunyi setara dengan $F = P_{\text{promo}} - P_{\text{tunai}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung cicilan promo 0% dari $P_{\text{promo}} - DP$, lalu masukkan pokok riil $P_{\text{tunai}} - DP$ ke dalam fungsi <code>=RATE(n, -R_promo, P_tunai - DP)*12</code>. [S4] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mobil OTR Rp300 juta; beli tunai diskon Rp20 juta ($P_{\text{tunai}}=280\text{ jt}$). Promo 0% 24 bulan tanpa diskon ($DP=60\text{ jt}$) memberi cicilan Rp10.000.000,00/bulan. Pokok riil sebenarnya Rp220 juta, sehingga <code>RATE(24, -10000000, 220000000)*12</code> mengungkap bunga implisit sekitar 8,5% p.a. Latihan: Cari titik di mana diskon tunai membuat promo 0% tepat sama murahnya dengan kredit bank 7,5% p.a.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan perbedaan nilai jual kembali kendaraan atau manfaat likuiditas dana tunai.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep <em>finance charge</em> implisit dari Bab 15A ke keputusan konsumen sehari-hari.</p>
  <h4>Kesalahan umum</h4>
  <p>Percaya begitu saja bahwa label 'bunga 0%' bebas biaya tanpa menanyakan selisih harga terhadap pembelian tunai.</p>
  </details>

  <details>
  <summary><h3>E. Simulasi pelunasan dini dan perbandingan dua leasing kendaraan</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengintegrasikan perhitungan TDP, bunga efektif, APR dengan admin, dan simulasi pelunasan di bulan ke-18 pada dua penawaran leasing.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Standarisasi arus kas bersih ($t=0$ berupa harga aset riil dikurangi TDP) kedua leasing.</li>
      <li>Perhitungan total kas keluar penuh tenor dan skenario berhenti di bulan ke-18.</li>
      <li>Pembandingan metrik APR aktual setelah biaya provisi dan admin.</li>
      <li>Rekomendasi keputusan berbasis angka.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus kas efektif di $t=0$ untuk pembandingan dua leasing adalah $L_{\text{riil}} = P_0 - \text{TDP}$, di mana premi asuransi terpisah harus dikeluarkan dari kedua opsi secara simetris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun satu lembar perbandingan berdampingan untuk Leasing A dan Leasing B dengan baris parameter standar, APR, total bunga, dan estimasi saldo <em>payoff</em> bulan ke-18. [S4] [S1]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Leasing A menawarkan bunga <em>flat</em> 4,8% + admin Rp3 juta; Leasing B menawarkan bunga <em>flat</em> 5,1% + admin Rp500 ribu. Untuk pinjaman Rp200 juta tenor 36 bulan, evaluasi APR menunjukkan selisih biaya riil yang tipis namun Leasing B lebih hemat jika dilunasi dini di bulan ke-18. Latihan: Hitung kedua APR secara eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Studi kasus bersifat edukatif menggunakan angka simulasi realistis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 18 dan menunjukkan kesiapan metode untuk studi kasus berdurasi jauh lebih panjang di Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan nominal cicilan bulanan kedua leasing sambil mengabaikan perbedaan besarnya TDP yang dibayar di awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Kredit Pemilikan Rumah (KPR) dan Kemampuan Bayar (DTI)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun kajian kasus menyeluruh KPR jangka panjang: fase fixed-to-floating, uji rasio utang terhadap pendapatan (DTI), dan strategi pelunasan dipercepat.</p>

  <details>
  <summary><h3>A. Pengaturan parameter KPR: harga rumah, DP, masa fixed, dan bunga floating</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Memetakan seluruh parameter kontrak KPR standar berjangka 15-20 tahun ke dalam vektor model $\theta$.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Pemisahan fase bunga tetap promosi (misal 3 tahun) dan fase bunga mengambang (sisa 12-17 tahun).</li>
      <li>Penentuan rasio LTV awal sesuai DP 15-20%.</li>
      <li>Pencatatan biaya akad: provisi 1%, administrasi, notaris, dan asuransi jiwa/kebakaran.</li>
      <li>Penerapan arsitektur templat multi-bunga Bab 14E.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Contoh vektor KPR: $P_0 = \text{Rp800.000.000,00}$, $d=20\%$ ($L=\text{Rp640.000.000,00}$), $n=180$ bulan, $i_1^{(12)}=6{,}5\%$ (bulan 1-36), estimasi $i_2^{(12)}=10{,}5\%$ (bulan 37-180).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi blok input templat Bab 17A dengan pemisahan biaya tunai ($C_0$) dan pokok ($L$), lalu isi kolom suku bunga $i_t$ sesuai durasi masa <em>fixed</em>. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada masa <em>fixed</em> 3 tahun ($i_1=6{,}5\%/12$), cicilan awal adalah Rp5.575.087,00/bulan. Setelah bulan ke-36, saldo tersisa sekitar Rp555 juta yang kemudian dire-amortisasi selama 144 bulan pada 10,5% p.a. menjadi sekitar Rp6.803.000,00/bulan (lonjakan ~22%). Latihan: Hitung ulang lonjakan jika bunga <em>floating</em> naik menjadi 12% p.a.</p>
  <h4>Batas Cakupan</h4>
  <p>Suku bunga <em>floating</em> masa depan bersifat tidak pasti sehingga wajib dianalisis dalam beberapa skenario, bukan satu angka pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 9 (DP/LTV), Bab 14 (<em>repricing</em>), dan Bab 17 (templat skedul).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai keterjangkauan KPR hanya dari cicilan tahun pertama pada masa bunga promo tanpa menyimulasikan lonjakan saat memasuki masa <em>floating</em>.</p>
  </details>

  <details>
  <summary><h3>B. Rasio utang terhadap pendapatan (DTI/DBR) dan batas aman angsuran</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menghitung rasio beban utang terhadap penghasilan bersih bulanan baik pada fase promo maupun fase bunga mengambang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Definisi $\text{DTI} = \frac{R_{\text{KPR}} + R_{\text{utang lain}}}{\text{Pendapatan Bersih Bulanan}}$.</li>
      <li>Acuan kehati-hatian umum perbankan: batas DTI sekitar 30%-40%.</li>
      <li>Menentukan pendapatan minimal yang diperlukan agar lolos uji stres bunga naik +200 bps.</li>
      <li>Pemisahan antara angsuran KPR tunggal (<em>front-end ratio</em>) dan seluruh kewajiban (<em>back-end ratio</em>).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Pendapatan bersih minimum aman: $Y_{\min} = (R_{\text{stres}} + R_{\text{utang lain}}) / \text{DTI}_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung DTI pada tiga titik: saat masa <em>fixed</em>, saat masuk masa <em>floating</em> dasar, dan saat skenario stres (+200 bps). Pastikan ketiganya berada dalam batas aman anggaran keluarga. [S4] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila penghasilan bersih Rp18.000.000,00/bulan tanpa utang lain, cicilan promo Rp5.575.087,00 memberi DTI 31,0% (aman). Namun saat naik ke Rp6.803.000,00 pada masa <em>floating</em>, DTI naik menjadi 37,8%. Latihan: Tentukan batas penghasilan minimum bila masih ada cicilan motor Rp1.500.000,00/bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Ambang batas DTI spesifik berbeda antar-bank dan profil pekerjaan debitur.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan keluaran $R_1$ dan $R_2$ dari Bab 19A untuk pengujian kelayakan finansial pribadi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung DTI memakai penghasilan kotor sebelum pajak atau melupakan cicilan kartu kredit/kendaraan yang masih aktif.</p>
  </details>

  <details>
  <summary><h3>C. Uji stres kenaikan suku bunga (+100 bps, +200 bps, +300 bps)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyusun matriks sensitivitas untuk mengukur ketahanan arus kas rumah tangga jika suku bunga acuan naik drastis selama masa mengambang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Skenario dasar ($i_2$), moderat ($i_2 + 1\%$), tinggi ($i_2 + 2\%$), dan ekstrem ($i_2 + 3\%$).</li>
      <li>Pengukuran lonjakan cicilan bulanan, perubahan total bunga kumulatif, dan pergeseran DTI.</li>
      <li>Identifikasi cadangan dana darurat yang dibutuhkan untuk menahan guncangan bunga.</li>
      <li>Cara mengomunikasikan risiko suku bunga secara transparan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih beban tahunan akibat stres: $\Delta T_{\text{thn}} = 12 \times (R_{\text{stres}} - R_{\text{dasar}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Salin nilai saldo transisi $B_{36}$ lalu jalankan fungsi <code>PMT</code> untuk empat tingkat bunga <em>floating</em> dalam satu tabel ringkas 4 kolom. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada saldo $B_{36} = \text{Rp555 juta}$ dan sisa 144 bulan: pada 10,5% cicilan ~Rp6,80 juta; pada 11,5% ~Rp7,12 juta; pada 12,5% ~Rp7,45 juta; pada 13,5% ~Rp7,79 juta. Kenaikan +300 bps menambah beban hampir Rp1 juta/bulan. Latihan: Hitung tambahan total bunga kumulatif selama 12 tahun untuk skenario +300 bps.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menguji pergeseran satu kali di $t=37$; tidak memodelkan jalur suku bunga stokastik acak.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas uji sensitivitas Bab 3D ke dalam simulasi KPR penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan skenario ekstrem dengan anggapan suku bunga pasti selalu rendah sepanjang 15-20 tahun.</p>
  </details>

  <details>
  <summary><h3>D. Analisis skenario pelunasan dipercepat KPR (ekstra rutin vs. bonus tahunan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membandingkan efisiensi antara menambah cicilan rutin bulanan dan menyetorkan bonus tahunan sekaligus pada bulan ke-12, 24, 36, dst.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Opsi A: ekstra Rp1.000.000,00 setiap bulan sejak tahun ke-4.</li>
      <li>Opsi B: setoran ekstra Rp12.000.000,00 sekali setahun di akhir tiap tahun.</li>
      <li>Mengapa Opsi A selalu sedikit lebih hemat bunga (memotong pokok lebih awal 11 bulan di tiap tahunnya).</li>
      <li>Dampak penalti pelunasan dini jika klausul bank mengenakannya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Keunggulan waktu Opsi A atas Opsi B per tahun mendekati bunga majemuk atas uang muka angsuran sepanjang bulan ke-1 hingga ke-11.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan templat skedul fleksibel Bab 12E untuk membandingkan total bunga dan bulan lunas akhir dari Opsi A dan Opsi B secara berdampingan. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika kedua opsi menyetor total ekstra sama Rp12 juta/tahun ke pokok KPR berbunga 10,5%, Opsi A memangkas bunga lebih banyak karena setiap Rp1 juta langsung bekerja menurunkan dasar bunga sebulan lebih cepat. Latihan: Jalankan simulasi keduanya pada $B_{36}=\text{Rp555 juta}$ untuk menemukan selisih bulan lunasnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan mengasumsikan bonus tahunan benar-benar disisihkan penuh tanpa dipakai kebutuhan lain.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan teknik Bab 12A-12B ke konteks nyata KPR jangka panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Menahan uang tambahan di tabungan berbunga 2% selama 12 bulan untuk menunggu terkumpul sebelum disetor ke KPR berbunga 10,5%.</p>
  </details>

  <details>
  <summary><h3>E. Rekapitulasi kurva saldo, porsi bunga kumulatif, dan kesiapan keputusan KPR</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menyatukan seluruh hasil KPR ke dalam satu lembar ringkasan yang menampilkan kapan separuh pokok lunas, kapan $P_t > I_t$, dan total biaya bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Tiga indikator strategis: titik lintas $t^*$ ($B_t \le L/2$), titik balik $t_c$ ($P_t > I_t$), dan rasio $I_{\text{tot}}/L$.</li>
      <li>Ringkasan kebutuhan kas awal ($C_0$) vs. dana darurat tersisa.</li>
      <li>Batas perbandingan dengan opsi menyewa atau <em>refinancing</em> di masa depan.</li>
      <li>Kriteria kesiapan menandatangani akad KPR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio beban bunga jangka panjang: $I_{\text{tot}} / L$, yang pada KPR 15-20 tahun kerap mendekati atau melampaui $100\%$ pokok awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rangkum seluruh temuan Bab 19A-19D dalam satu kotak ringkasan eksekutif berisi angka eksak untuk skenario dasar dan skenario stres. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada KPR 15 tahun dengan 3 tahun <em>fixed</em> 6,5% dan 12 tahun <em>floating</em> 10,5%, total pembayaran kumulatif bisa mencapai ~Rp1,18 miliar untuk pinjaman Rp640 juta (total bunga ~Rp540 juta atau ~84% pokok). Latihan: Buat rekomendasi 3 poin untuk memangkas rasio $I_{\text{tot}}/L$ di bawah 60%.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis finansial KPR tidak menggantikan pertimbangan stabilitas karier, lokasi, atau nilai sentimental tempat tinggal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 19 dan memberi dasar bagi panduan verifikasi akhir di Bab 20.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat harga rumah dan angsuran bulan pertama tanpa mengetahui total bunga seumur kontrak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Verifikasi Lintas-Metode, Sensitivitas Total Bunga, dan Panduan Implementasi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh kerangka audit lintas-metode, analisis sensitivitas multi-variabel, serta panduan transisi ke topik lanjutan Buku 11-12.</p>

  <details>
  <summary><h3>A. Rekonsiliasi tiga jalur: tabel skedul, rumus tertutup, dan fungsi finansial</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menjalankan pengujian silang tiga arah untuk memastikan setiap angka kunci ($R, B_t, I_t, P_t$) konsisten 100% lintas metode.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Jalur 1: rekurensi baris demi baris tabel skedul (Bab 4 &amp; Bab 17).</li>
      <li>Jalur 2: rumus tertutup aljabar ($a_{\overline{n}|i}$, $s_{\overline{n}|i}$, $Rv^{n-t+1}$, prospektif/retrospektif).</li>
      <li>Jalur 3: fungsi bawaan spreadsheet (<code>PMT</code>, <code>PV</code>, <code>FV</code>, <code>PPMT</code>, <code>IPMT</code>, <code>RATE</code>).</li>
      <li>Penetapan batas toleransi selisih absolut $\le \text{Rp1,00}$.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks verifikasi: $\max(|x_{\text{tabel}} - x_{\text{rumus}}|,\ |x_{\text{rumus}} - x_{\text{fungsi}}|) \le \epsilon$, dengan $\epsilon = \text{Rp1,00}$ untuk model eksak.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih 5 titik uji representatif ($t=1, \lfloor n/4 \rfloor, \lfloor n/2 \rfloor, \lfloor 3n/4 \rfloor, n$), isi nilai dari ketiga jalur dalam satu tabel audit, lalu hitung selisih maksimum. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada pinjaman $L=100\text{ jt}, i=1\%, n=24$ di $t=12$: ketiga jalur kompak menghasilkan $B_{12}=\text{Rp52.982.716,17}$ dengan selisih Rp0,00. Latihan: Terapkan matriks 3 jalur pada pinjaman pokok $L=350\text{ jt}, i=0{,}85\%, n=60$ di titik $t=25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Khusus untuk pinjaman berbunga tetap seragam; pada bunga mengambang, Jalur 2 diganti verifikasi per segmen.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh teknik verifikasi dari Bab 3, 5, 6, 7, 8, dan 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengandalkan satu jalur komputasi (misal hanya mengcopy-paste templat orang lain) tanpa pernah memverifikasi secara independen.</p>
  </details>

  <details>
  <summary><h3>B. Matriks sensitivitas dua arah (tenor $n$ vs. suku bunga $i$) atas total bunga</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Membangun peta panas numerik (<em>data table</em>) dua dimensi untuk melihat interaksi antara tenor dan suku bunga terhadap cicilan dan total bunga.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Sumbu vertikal: opsi tenor (36, 60, 120, 180, 240 bulan).</li>
      <li>Sumbu horizontal: variasi suku bunga tahunan (6%, 8%, 10%, 12%, 14%).</li>
      <li>Mengidentifikasi wilayah di mana total bunga mulai melampaui pokok pinjaman ($I_{\text{tot}} > L$).</li>
      <li>Pemanfaatan praktis saat menegosiasikan paket kredit.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas psikologis $I_{\text{tot}} = L$ tercapai ketika $n \cdot \text{CRF}(i, n) = 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buat dua tabel matriks 5x5 berdampingan (satu menampilkan cicilan $R$ per Rp100 juta pokok, satu menampilkan total bunga $I_{\text{tot}}$ per Rp100 juta pokok) memakai fitur <code>Data Table</code> atau formula referensi campuran. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada suku bunga 10% p.a., batas $I_{\text{tot}} = L$ terlewati sekitar tenor 17-18 tahun; pada bunga 12% p.a., batas tersebut sudah terlewati sekitar tenor 14-15 tahun. Latihan: Hitung pasangan $(n, i)$ yang memberikan $I_{\text{tot}}/L = 50\%$ pada bunga 9% p.a.</p>
  <h4>Batas Cakupan</h4>
  <p>Matriks dihitung per Rp100 juta pokok sehingga berlaku skalabel linear untuk segala nominal $L$.</p>
  <h4>Keterkaitan</h4>
  <p>Menggeneralisasi analisis Bab 3C dan Bab 19C ke ruang parameter dua dimensi.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengevaluasi sensitivitas satu arah (ubah bunga saja atau tenor saja) sehingga mengabaikan efek amplifikasi ganda saat keduanya tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Katalog kesalahan kritis dalam praktik penyusunan skedul pinjaman</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mengompilasi daftar 10 kesalahan paling mahal dalam pemodelan pinjaman beserta gejala deteksi dini dan koreksinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Kesalahan satuan waktu: $i^{(12)}$ tidak dibagi 12 atau $T$ tahun tidak dikali 12.</li>
      <li>Kesalahan basis bunga: menyamakan <em>flat</em> dengan efektif atau $p \neq m$.</li>
      <li>Kesalahan struktur: mode <code>BEGIN/END</code> terbalik, lupa DP, lupa kapitalisasi masa tenggang.</li>
      <li>Kesalahan audit: menimpa saldo akhir manual atau mengabaikan provisi dalam APR.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kesalahan dipetakan sebagai triplet: <em>(Kesalahan, Gejala Numerik, Prosedur Koreksi)</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jadikan katalog ini sebagai daftar periksa praproduksi sebelum menerbitkan laporan simulasi pinjaman untuk klien, manajemen, atau buku ajar. [S1] [S4]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Gejala cicilan berbeda tepat sebesar faktor $(1+i)$ langsung menunjuk pada kesalahan mode <code>BEGIN/END</code>. Gejala bunga bulan pertama sama dengan bunga bulan terakhir menunjuk pada pemakaian rumus bunga <em>flat</em>. Latihan: Identifikasi gejala numerik bila provisi 2% lupa dimasukkan ke persamaan APR.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kesalahan hukum penyusunan perjanjian kredit di hadapan notaris.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh bagian 'Kesalahan umum' lintas Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan inspeksi visual sekilas atas ribuan baris tabel alih-alih mengenali gejala sistematis kesalahan.</p>
  </details>

  <details>
  <summary><h3>D. Peta implementasi komputasi ringkas untuk pengembang dan analis</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Mendokumentasikan pseudokode atau alur algoritma bersih untuk mengotomatisasi pembangkitan skedul pinjaman di Python atau perangkat lunak keuangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Struktur input data tervalidasi (<code>L, i_period, n, extra_payments, rounding</code>).</li>
      <li>Loop rekurensi $t=1\dots n$ dengan penanganan kondisi $i=0$ dan baris penutup $R_n$.</li>
      <li>Pencarian akar biseksi/Newton-Raphson untuk APR ketika fungsi bawaan tidak tersedia.</li>
      <li>Pengujian unit (<em>unit test</em>) otomatis berbasis kasus uji baku.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap unit test memverifikasi: <code>abs(sum(P) - L) &lt; 0.01</code>, <code>abs(B[-1]) &lt; 0.01</code>, dan <code>pmt(100e6, 0.01, 24) == 4707347.22</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis fungsi murni tanpa ketergantungan global, simpan skedul dalam struktur daftar kamus (<em>list of dicts</em>), lalu jalankan cek 3 jalur terhadap hasil spreadsheet. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Fungsi <code>bal_prosp(R, i, n, t)</code> dan <code>bal_retro(L, R, i, t)</code> pada kasus uji baku mengembalikan selisih floating-point di bawah $10^{-6}$ rupiah. Latihan: Rancang unit test untuk skema <em>grace period</em> kapitalisasi 6 bulan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berfokus pada logika algoritmik inti; tidak membahas desain antarmuka web, basis data, atau keamanan produksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani buku teks matematika keuangan dengan praktik otomasi komputasi modern.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tipe data floating-point tanpa kebijakan pembulatan eksplisit pada laporan keuangan berformat rupiah.</p>
  </details>

  <details>
  <summary><h3>E. Jembatan ke topik lanjutan: Buku 11 (Amortisasi/Refinancing) dan Buku 12 (Sinking Fund/Penyusutan)</h3></summary>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Menegaskan batas cakupan akhir Buku 10 serta memetakan keterampilan mana yang langsung menjadi prasyarat bagi buku-buku berikutnya dalam cabang.</p>
  <h4>Poin bahasan</h4>
  <ul>
      <li>Cakupan Buku 10 yang telah tuntas: skedul langsung, saldo prospektif/retrospektif, DP, grace, balloon/drop, prepayment, repricing, APR, dan aturan klasik.</li>
      <li>Materi yang dilanjutkan ke Buku 11: perbandingan metode amortisasi tingkat lanjut, analisis NPV <em>refinancing</em>, dan konsolidasi utang.</li>
      <li>Materi yang dilanjutkan ke Buku 12: tabungan pelunasan terpisah (<em>sinking fund</em>) dan metode penyusutan aset tetap.</li>
      <li>Materi yang dilanjutkan ke cabang berikutnya: valuasi obligasi dan instrumen pendapatan tetap.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Transisi prasyarat: penguasaan $B_t = R a_{\overline{n-t}|i} = L(1+i)^t - R s_{\overline{t}|i}$ dan perhitungan APR menjadi input langsung evaluasi <em>refinancing</em> di Buku 11.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebelum melangkah ke Buku 11, pastikan pembaca dapat menyelesaikan satu studi kasus KPR utuh (Bab 19) dan meloloskan seluruh 6 cek audit (Bab 17F) tanpa bantuan templat siap jadi. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat mengevaluasi apakah KPR dengan $B_{36}=\text{Rp555 jt}$ layak di-<em>refinance</em> dari bunga 10,5% ke 8,5% dengan biaya akad baru Rp15 juta, seluruh keterampilan Buku 10 (saldo $B_{36}$, cicilan baru, dan titik impas biaya) langsung dipakai sebagai titik awal Buku 11. Latihan: Tulis tiga pertanyaan riset yang harus dijawab oleh Buku 11 menggunakan keluaran Buku 10.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mulai membahas teori obligasi, durasi Macaulay, atau penyusutan garis lurus/saldo menurun ganda di dalam Buku 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 20 bab Buku 10 secara tuntas dan bebas tumpang tindih dengan buku tetangga.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan mekanisme <em>sinking fund</em> atau penyusutan aset ke dalam buku ini sehingga mengaburkan fokus utama pada skedul angsuran pinjaman.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>

<ol>
  <li><strong>[S1]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (Edisi ke-7). ACTEX Learning. ISBN 978-1-63588-221-6. Bab 3: <em>Loan Repayment</em> (hlm. 191-227).</li>
  <li><strong>[S2]</strong> Vaaler, L. J. F., Harper, S. K., &amp; Daniel, J. W. (2019). <em>Mathematical Interest Theory</em> (Edisi ke-3, AMS/MAA Textbooks Vol. 57). American Mathematical Society. Bab <em>Loan Repayment</em>.</li>
  <li><strong>[S3]</strong> Kellison, S. G. (2009). <em>The Theory of Interest</em> (Edisi ke-3). McGraw-Hill. Bab pembentukan skedul amortisasi dan saldo pinjaman tertunggak.</li>
  <li><strong>[S4]</strong> Consumer Financial Protection Bureau (CFPB). <em>Regulation Z (12 CFR Part 1026), § 1026.22 Determination of Annual Percentage Rate &amp; Appendix J</em>. <a href="https://www.consumerfinance.gov/rules-policy/regulations/1026/j/">https://www.consumerfinance.gov/rules-policy/regulations/1026/j/</a></li>
</ol>

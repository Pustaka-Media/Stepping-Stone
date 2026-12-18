<h1>Blueprint Produksi Buku 23: Yield Curve, Spot Rate, dan Forward Rate</h1>

<strong>Bidang:</strong> 01. MATEMATIKA<br>
<strong>Cabang:</strong> 07. Matematika Keuangan<br>
<strong>Rumpun:</strong> 05. Arus Kas Umum, Portofolio, dan Imunisasi<br>
<strong>Identitas Berkas:</strong> Blueprint Buku 23.md<br>
<strong>Sasaran Pembaca:</strong> Mahasiswa sarjana matematika, aktuaria, dan keuangan kuantitatif; analis pendapatan tetap, treasury bank, dan manajemen risiko suku bunga.<br>
<strong>Prasyarat Utama:</strong> Kalkulus diferensial-integral, aljabar linear matriks, nilai waktu uang, valuasi obligasi kupon tetap, serta pemahaman sensitivitas harga (Blueprint Buku 22).<br>
<strong>Ringkasan Struktur:</strong> 21 Bab, 108 Subbab (5-6 subbab per bab; bervariasi antarbab).<br>
<strong>Tanggal Penyusunan / Upgrade:</strong> 2026-12-19

<p><strong>Tujuan Umum Buku:</strong> Buku ini membangun penguasaan menyeluruh mengenai struktur jangka suku bunga mulai dari definisi kurva spot, fungsi faktor diskonto, par yield curve, metode bootstrapping rekursif dan lanjutan, suku bunga forward diskret maupun kontinu, interpolasi dan model parametrik (Nelson-Siegel, Svensson, smoothing spline), teori ekonomi penentuan bentuk kurva, strategi carry dan roll-down, kurva kredit/inflasi, kerangka multi-curve modern (OIS/SOFR), hingga implementasi komputasi dan studi kasus integratif.</p>

<p><strong>Batas Cakupan Lintas Buku dalam Rumpun 05:</strong> Pengukuran NPV/IRR proyek dibahas pada Blueprint Buku 19, pengembalian portofolio MWR/TWR pada Blueprint Buku 20, teori portofolio mean-variance/CAPM pada Blueprint Buku 21, serta derivasi penuh durasi dan konveksitas pada Blueprint Buku 22. Imunisasi liabilitas penuh (Redington, Fisher-Weil, dan pencocokan arus kas) dibahas tuntas pada Blueprint Buku 24, sedangkan instrumen derivatif suku bunga lanjutan dimulai pada Cabang 06 (Blueprint Buku 25).</p>

<p><strong>Konvensi Notasi Utama:</strong> Faktor diskonto $d(t)$, log-discount $g(t) = \ln d(t)$, suku bunga spot diskret tahunan $s_t$ atau $s(t)$, spot kontinu $r(t)$, par yield $c_{\text{par}}(n)$, forward diskret $f(t_1, t_2)$, forward kontinu $f_c(t_1, t_2)$, instantaneous forward $f(t)$, forward swap rate $S(t_1, t_2)$, faktor anuitas $A(t_1, t_2)$, dan breakeven inflation $\pi_{\text{BE}}(t)$.</p>

<h2>Daftar Bab Buku 23</h2>

<details>
<summary><h2>Bab 1: Pengantar Struktur Jangka Suku Bunga</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan konsep struktur jangka suku bunga (term structure of interest rates) dan perbedaannya dengan imbal hasil hingga jatuh tempo (YTM) tunggal.</p>
  <details>
  <summary><h3>A. Definisi struktur jangka suku bunga dan kurva imbal hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan hubungan fungsional antara tingkat bunga bebas risiko dan jatuh tempo instrumen pada tanggal valuasi tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan fungsional antara tingkat bunga bebas risiko dan jatuh tempo instrumen pada tanggal valuasi tertentu. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi term structure bebas risiko. Peran obligasi pemerintah sebagai tolok ukur. Tanggal valuasi dan efek hari libur. Perbedaan kurva spot, par, dan yield-to-maturity. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi spot $s(t)$ memetakan jatuh tempo $t > 0$ ke tingkat bunga tahunan dari instrumen zero-coupon yang bebas gagal bayar. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot pasangan titik $(t, s(t))$ untuk $t \in \{0,25; 0,5; 1; 2; 5; 10; 30\}$ tahun dan identifikasi kemiringan antar-segmen. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva acuan $s_1=4,00\%$, $s_2=4,50\%$, $s_3=5,10\%$, $s_4=5,60\%$, $s_5=6,00\%$, selisih (spread) 5y-1y sebesar +200 bps menunjukkan kurva menanjak normal. Latihan: Hitung spread 5y-2y dalam satuan basis poin.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis risiko gagal bayar obligasi korporasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi bagi seluruh Bab 2-21 pada Blueprint Buku 23.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu angka YTM cukup mewakili biaya modal seluruh tenor.</p>
  </details>
  <details>
  <summary><h3>B. Empat bentuk dasar kurva imbal hasil di pasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengklasifikasikan profil normal, datar (flat), terbalik (inverted), dan berpunuk (humped) beserta implikasi ekonominya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan profil normal, datar (flat), terbalik (inverted), dan berpunuk (humped) beserta implikasi ekonominya. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kurva normal ($s_1 \lt s_{10}$). Kurva datar ($s_t \approx \text{konstan}$). Kurva terbalik ($s_1 > s_{10}$). Kurva humped (puncak pada tenor menengah). [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kemiringan: $\text{Slope}(t_1, t_2) = s(t_2) - s(t_1)$ untuk $t_2 > t_1$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kemiringan pada tiga segmen (1y-2y, 2y-5y, 5y-10y) lalu tentukan klasifikasi bentuk kurva berdasarkan perubahan tanda. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $s_1=5,2\%$, $s_2=4,9\%$, $s_{10}=4,3\%$, kemiringan negatif (-90 bps) menandai kurva terbalik yang lazim muncul menjelang perlambatan siklus kredit. Latihan: Klasifikasikan kurva dengan $s_1=4\%, s_3=5,5\%, s_{10}=5,0\%$.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi deskriptif tidak menggantikan uji ekonometrika prediksi resesi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengamatan visual dengan teori ekspektasi pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengidentifikasi bentuk kurva hanya dari dua titik tenor tanpa memeriksa bagian tengah.</p>
  </details>
  <details>
  <summary><h3>C. Hukum satu harga dan prinsip bebas arbitrase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa setiap arus kas masa depan pada waktu $t$ wajib memiliki harga pasar tunggal yang ditentukan faktor diskonto $d(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa setiap arus kas masa depan pada waktu $t$ wajib memiliki harga pasar tunggal yang ditentukan faktor diskonto $d(t)$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Hukum satu harga (law of one price). Strategi arbitrase tanpa risiko (riskless arbitrage). Fungsi faktor diskonto $d(t) > 0$. Replika arus kas obligasi kupon dari STRIPS. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Harga obligasi: $P = \sum_{t=1}^n CF_t d(t)$; jika $P_{\text{pasar}} \neq \sum CF_t d(t)$, terdapat peluang arbitrase $\pi = |P_{\text{pasar}} - \sum CF_t d(t)| > 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan harga obligasi kupon dengan biaya membentuk portofolio replika dari obligasi zero-coupon; beli yang murah dan jual pendek yang mahal. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Faktor diskonto $d(1)=0.96154$, $d(2)=0.91573$, $d(3)=0.86137$. Obligasi 3 th kupon 5% bernilai wajar $5(d_1+d_2)+105 d_3 = 99.8306$. Latihan: Susun portofolio arbitrase jika harga pasar obligasi tersebut 101,00.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan biaya transaksi, pajak, dan batas penjualan pendek (short-selling constraints).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis bagi bootstrapping Bab 5 dan kurva forward Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengira perbedaan harga kecil akibat spread bid-ask otomatis merupakan arbitrase bebas biaya.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan YTM tunggal vs. suku bunga spot spesifik tenor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan kelemahan konseptual efek kupon (coupon effect) saat memakai ytm sebagai ukuran tingkat diskonto lintas obligasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kelemahan konseptual efek kupon (coupon effect) saat memakai YTM sebagai ukuran tingkat diskonto lintas obligasi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi YTM sebagai IRR obligasi. Coupon effect pada dua obligasi bertenor sama. Rata-rata tertimbang non-linear dari spot rate. Ketidakmampuan YTM membandingkan arus kas tunggal. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{t=1}^n CF_t (1+y)^{-t} = \sum_{t=1}^n CF_t (1+s_t)^{-t}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung harga dua obligasi 5 tahun (kupon 2% dan kupon 10%) memakai kurva spot yang sama, lalu cari YTM masing-masing untuk melihat perbedaannya. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva menanjak $s_1=4\%$ hingga $s_5=6\%$, obligasi 5 th kupon 2% memiliki YTM lebih dekat ke $s_5$ dibanding obligasi kupon 10% yang bobot kupon awalnya lebih besar. Latihan: Buktikan secara kualitatif tanda selisih $y_{2\%} - y_{10\%}$.</p>
  <h4>Batas Cakupan</h4><p>Pada kurva datar ($s_t = s$), YTM seluruh obligasi bebas opsi tepat sama dengan $s$.</p>
  <h4>Keterkaitan</h4><p>Mendorong kebutuhan ekstraksi kurva spot murni pada Bab 2 dan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan dua obligasi berkupon berbeda hanya berdasarkan peringkat YTM-nya.</p>
  </details>
  <details>
  <summary><h3>E. Sumber data pasar utama: Treasury, STRIPS, dan OIS/Swap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan instrumen acuan pasar yang umum digunakan untuk membangun kurva imbal hasil bebas risiko dan antarbank.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan instrumen acuan pasar yang umum digunakan untuk membangun kurva imbal hasil bebas risiko dan antarbank. [S2]</p>
  <h4>Poin bahasan</h4><p>Surat utang pemerintah (Treasury Bills, Notes, Bonds). Obligasi zero-coupon STRIPS. Suku bunga swap dan Overnight Indexed Swap (OIS). Likuiditas on-the-run vs. off-the-run. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Spread likuiditas: $\Delta s_{\text{liq}} = y_{\text{off-the-run}} - y_{\text{on-the-run}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Saring instrumen berdasarkan likuiditas, tidak adanya opsi tertanam, dan jadwal pembayaran reguler sebelum dimasukkan ke dalam algoritme konstruksi kurva. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seri on-the-run 10 tahun biasanya memiliki yield beberapa basis poin lebih rendah daripada seri off-the-run bertenor serupa karena likuiditas perdagangan lebih tinggi. Latihan: Jelaskan alasan analis memisahkan STRIPS kupon dan STRIPS pokok saat menguji distorsi pasar.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan teknis LIBOR vs. SOFR dibahas dalam konteks pasar modern pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input data bersih untuk metode bootstrapping Bab 5-6.</p>
  <h4>Kesalahan umum</h4><p>Mencampur obligasi callable atau obligasi pajak khusus ke dalam input kurva acuan bebas risiko.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Suku Bunga Spot (Zero-Coupon Rate)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi formal, konvensi pemajemukan, dan sifat analitik suku bunga spot untuk berbagai jadwal pembayaran.</p>
  <details>
  <summary><h3>A. Definisi spot rate dalam pemajemukan tahunan dan periodik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatakan hubungan tepat antara harga zero-coupon bond, tenor $t$, frekuensi pemajemukan $m$, dan spot rate $s_t^{(m)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan hubungan tepat antara harga zero-coupon bond, tenor $t$, frekuensi pemajemukan $m$, dan spot rate $s_t^{(m)}$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Harga zero-coupon nominal 1: $P_0(t) = d(t)$. Pemajemukan tahunan $s_t$. Pemajemukan periodik $m$ kali setahun $s_t^{(m)}$. Konversi antar-frekuensi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(t) = (1 + s_t)^{-t} = \left(1 + \frac{s_t^{(m)}}{m}\right)^{-mt}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Balikkan rumus untuk memperoleh $s_t = d(t)^{-1/t} - 1$ dan $s_t^{(m)} = m\left(d(t)^{-1/(mt)} - 1\right)$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $d(3) = 0.86137$, maka $s_3 = 5.10\%$ tahunan dan $s_3^2 = 5.0366\%$ semesteran. Latihan: Hitung $s_5^4$ bila $d(5) = 0.74726$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tidak ada gagal bayar dan tidak ada kupon antara $0$ hingga $t$.</p>
  <h4>Keterkaitan</h4><p>Menjadi basis konversi di seluruh bab konstruksi kurva.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan angka $s_t^{(2)}$ langsung dengan $s_t$ tahunan tanpa penyesuaian bunga majemuk.</p>
  </details>
  <details>
  <summary><h3>B. Spot rate pemajemukan kontinu (force of interest rata-rata)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan spot rate kontinu $r(t)$ dengan integral fungsi force of interest sesaat $\delta(u)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan spot rate kontinu $r(t)$ dengan integral fungsi force of interest sesaat $\delta(u)$. [S3]</p>
  <h4>Poin bahasan</h4><p>Spot rate kontinu $r(t)$. Fungsi logaritma natural dari faktor diskonto. Force of interest sesaat $\delta(u)$. Kelebihan aljabar linear dalam log-harga. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(t) = e^{-r(t)t} \iff r(t) = -\frac{\ln d(t)}{t} = \frac{1}{t}\int_0^t \delta(u)\,du$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi dari diskret ke kontinu menggunakan $r(t) = \ln(1 + s_t)$ dan dari kontinu ke diskret dengan $s_t = e^{r(t)} - 1$. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $s_4 = 5,60\%$, spot kontinu $r(4) = \ln(1,056) = 0,054488$ ($5,4488\%$). Latihan: Verifikasi kembali $e^{-4 \times 0,054488} = 0.80416$.</p>
  <h4>Batas Cakupan</h4><p>Pemajemukan kontinu dipakai dalam derivasi teoretis; kuotasi pasar ritel tetap memakai konvensi diskret.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kurva spot dengan fungsi instantaneous forward di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $r(t) = s_t$ untuk suku bunga tinggi sehingga menimbulkan bias konversi.</p>
  </details>
  <details>
  <summary><h3>C. Konvensi hitungan hari (Day Count Conventions) pada tenor pecahan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur pecahan tahun $t$ secara akurat ketika tanggal jatuh tempo tidak tepat berada pada kelipatan bulat tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur pecahan tahun $t$ secara akurat ketika tanggal jatuh tempo tidak tepat berada pada kelipatan bulat tahun. [S2]</p>
  <h4>Poin bahasan</h4><p>Actual/Actual (ICMA/ISDA). Actual/360 (pasar uang). Actual/365 Fixed. 30/360 (obligasi korporasi AS). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Pecahan tahun: $t = \frac{\text{Jumlah hari sesuai konvensi}}{\text{Basis tahun konvensi}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan konvensi yang berlaku pada instrumen sebelum menghitung $d(t)$ dan mengkonversi kuotasi pasar uang (discount/add-on) menjadi spot rate. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Instrumen pasar uang 91 hari pada Actual/360 memiliki $t=91/360=0,25278$, berbeda dengan Actual/365 sebesar $0,24932$. Latihan: Hitung selisih $d(t)$ pada tingkat bunga 6% antara kedua konvensi.</p>
  <h4>Batas Cakupan</h4><p>Aturan hari kerja (Modified Following, Following) memengaruhi tanggal akhir pembayaran aktual.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat implementasi pada data kurva aktual di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mencampur konvensi Actual/360 (T-Bills) dan Actual/Actual (Treasury Notes) tanpa standarisasi basis tahun.</p>
  </details>
  <details>
  <summary><h3>D. Monotonisitas dan syarat batas faktor diskonto bebas arbitrase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan kondisi matematis yang wajib dipenuhi oleh kurva faktor diskonto $d(t)$ agar bebas arbitrase statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan kondisi matematis yang wajib dipenuhi oleh kurva faktor diskonto $d(t)$ agar bebas arbitrase statis. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>$d(0) = 1$. $d(t) > 0$ untuk seluruh $t > 0$. $d(t_2) \le d(t_1)$ untuk $t_2 > t_1$ (suku bunga non-negatif). Konsekuensi suku bunga negatif di era moneter ekstrem. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi non-negatif forward: $d(t_2) \le d(t_1) \iff f(t_1, t_2) \ge 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah setiap pasangan titik diskonto berurutan memenuhi rasio $0 \lt d(t_{k+1})/d(t_k) \le 1$ (atau izinkan slightly $>1$ jika rezim suku bunga negatif berlaku). [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $d(2) = 0,920$ dan $d(3) = 0,930$, maka forward rate implisit antara tahun ke-2 dan ke-3 bernilai negatif ($-1,08\%$). Latihan: Hitung tingkat forward implisit bila $d(1)=1,005$ pada rezim suku bunga negatif.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan teknis arbitrase uang tunai (storage cost) membatasi seberapa negatif $f(t_1,t_2)$ dapat terjadi.</p>
  <h4>Keterkaitan</h4><p>Menjadi checklist validasi hasil interpolasi kurva pada Bab 9-10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan otomatis adanya kesalahan perangkat lunak tanpa memeriksa apakah pasar memang berada pada rezim suku bunga negatif.</p>
  </details>
  <details>
  <summary><h3>E. Valuasi obligasi kupon dan portofolio dengan kurva spot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung harga wajar obligasi kupon tetap, amortisasi, dan arus kas tak beraturan memakai vektor faktor diskonto.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung harga wajar obligasi kupon tetap, amortisasi, dan arus kas tak beraturan memakai vektor faktor diskonto. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Jadwal arus kas $(t_k, CF_k)$. Vektor $d(t_k)$. Clean price vs. dirty price. Evaluasi nilai par, premium, dan diskon. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$P = \sum_{k=1}^n CF_k d(t_k) = \sum_{k=1}^n CF_k (1 + s_{t_k})^{-t_k}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan setiap arus kas $CF_k$ dengan faktor diskonto $d(t_k)$ sesuai jatuh tempo eksaknya, lalu jumlahkan seluruh nilai sekarang. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 4 tahun kupon 6% tahunan pada kurva acuan bernilai $P = 6(0.96154+0.91573+0.86137) + 106(0.80416) = 101.6732$. Latihan: Hitung harga wajar obligasi kupon 4% bertenor 5 tahun pada kurva yang sama.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tidak ada opsi call/put atau fitur indeksasi inflasi.</p>
  <h4>Keterkaitan</h4><p>Menjadi uji balik (repricing test) wajib bagi setiap kurva hasil bootstrapping.</p>
  <h4>Kesalahan umum</h4><p>Mendiskonto semua kupon memakai $s_n$ (spot jatuh tempo akhir) alih-alih $s_t$ masing-masing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Faktor Diskonto (Discount Function)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji representasi alternatif struktur jangka melalui fungsi faktor diskonto $d(t)$ dan kemudahannya dalam pemodelan linear.</p>
  <details>
  <summary><h3>A. Keunggulan representasi faktor diskonto dibanding kurva yield</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa $d(t)$ membuat masalah harga obligasi bersifat linear penuh dalam parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa $d(t)$ membuat masalah harga obligasi bersifat linear penuh dalam parameter. [S2]</p>
  <h4>Poin bahasan</h4><p>Linearitas $P_i = \sum_k CF_{i,k} d(t_k)$. Sistem matriks $\mathbf{P} = \mathbf{C}\mathbf{d}$. Kemudahan uji bebas arbitrase. Transformasi satu-ke-satu antara $d(t)$ dan $s(t)$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $N$ obligasi dan $M$ tanggal arus kas unik: $\mathbf{P}_{N\times 1} = \mathbf{C}_{N\times M} \mathbf{d}_{M\times 1}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks arus kas $\mathbf{C}$ dengan baris menyatakan obligasi dan kolom menyatakan tanggal pembayaran unik. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua obligasi (1 th zero-coupon dan 2 th kupon 5%) membentuk matriks segitiga bawah $2 \times 2$: $[[100, 0], [5, 105]]$. Latihan: Tulis matriks $\mathbf{C}$ untuk 3 obligasi tahunan kupon 4%, 5%, 6%.</p>
  <h4>Batas Cakupan</h4><p>Untuk data pasar besar dengan tanggal tidak seragam, $M > N$ sehingga perlu metode estimasi parametrik atau spline.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan notasi matriks yang dipakai pada Bab 5, Bab 10, dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membentuk matriks linear langsung dalam variabel $s_t$ yang justru bersifat non-linear.</p>
  </details>
  <details>
  <summary><h3>B. Konversi bolak-balik: Discount Function, Spot, dan Log-Discount</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun tabel transformasi eksak antara $d(t)$, $s_t$, $r(t)$, dan log-discount $g(t) = \ln d(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel transformasi eksak antara $d(t)$, $s_t$, $r(t)$, dan log-discount $g(t) = \ln d(t)$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>$g(t) = \ln d(t) = -r(t)t$. Turunan $-g'(t) = \delta(t)$. Pemeliharaan kehalusan (smoothness). Keunggulan interpolasi linear pada $\ln d(t)$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(t) = e^{g(t)}$, $r(t) = -\frac{g(t)}{t}$, dan $f(t_1, t_2) = -\frac{g(t_2) - g(t_1)}{t_2 - t_1}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Transformasi data ke ruang $g(t) = \ln d(t)$ sebelum melakukan interpolasi jika ingin memastikan suku bunga forward kontinu konstan per segmen. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $g(2) = \ln(0.91573) = -0,08804$, $g(3) = \ln(0.86137) = -0,14923$; maka forward kontinu rata-rata tahun 2-3 adalah $0,14923 - 0,08804 = 6,119\%$. Latihan: Hitung $g(4)$ dan $g(5)$ serta forward kontinu tahun 4-5.</p>
  <h4>Batas Cakupan</h4><p>Interpolasi linear langsung pada $\ln d(t)$ menghasilkan lompatan (step function) pada kurva forward sesaat.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3 langsung ke evaluasi metode interpolasi di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linear pada $s_t$ tanpa memeriksa kemungkinan lonjakan tajam pada forward rate.</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi ekonomi faktor diskonto sebagai harga Arrow-Debreu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan $d(t)$ dengan harga sekuritas murni yang membayar 1 unit mata uang pada tanggal $t$ tanpa risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan $d(t)$ dengan harga sekuritas murni yang membayar 1 unit mata uang pada tanggal $t$ tanpa risiko. [S2]</p>
  <h4>Poin bahasan</h4><p>Klaim kontingen bebas risiko. Harga saat ini dari 1 rupiah di masa depan. Representasi nilai waktu uang murni. Keterkaitan dengan teori penetapan harga aset. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(t) = \mathbb{E}^{\mathbb{Q}}\left[e^{-\int_0^t r_u\,du}\right]$ pada ukuran netral risiko $\mathbb{Q}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami $d(t)$ sebagai harga pasar langsung dari uang masa depan sehingga seluruh arus kas dapat dinilai secara aditif tanpa perlu mengasumsikan reinvestasi. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $d(5)=0.74726$ berarti investor pasar sepakat membayar Rp747.26 hari ini untuk menerima tepat Rp1.000 pada akhir tahun ke-5. Latihan: Hitung harga wajar anuitas 5 tahun yang membayar Rp100 setiap akhir tahun.</p>
  <h4>Batas Cakupan</h4><p>Representasi ekspektasi stokastik $\mathbb{Q}$ diperkenalkan konseptual; model dinamika suku bunga berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperdalam intuisi ekonomi sebelum masuk ke par curve dan swap.</p>
  <h4>Kesalahan umum</h4><p>Mengira $d(t)$ bergantung pada preferensi risiko khusus masing-masing investor secara terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Harga anuitas dasar (annuity factor) dan nilai sekarang arus kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memanfaatkan penjumlahan faktor diskonto $a(n) = \sum_{t=1}^n d(t)$ untuk menyederhanakan harga obligasi dan swap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan penjumlahan faktor diskonto $A(n) = \sum_{t=1}^n d(t)$ untuk menyederhanakan harga obligasi dan swap. [S2]</p>
  <h4>Poin bahasan</h4><p>Faktor anuitas $A(n) = \sum_{t=1}^n d(t)$. Kaitan dengan PV01/DV01 swap (basis point value). Dekomposisi obligasi kupon $P = c A(n) + d(n)$. Aplikasi cepat pada penetapan par rate. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P = c A(n) + d(n) \implies c_{\text{par}}(n) = \frac{1 - d(n)}{A(n)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jumlahkan faktor diskonto dari $t=1$ sampai $n$ untuk memperoleh $A(n)$, lalu terapkan langsung untuk menghitung par rate atau sensitivitas kupon. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $A(5) = 4.29006$ dan $d(5) = 0.74726$, sehingga par rate 5 tahun tepat sebesar $(1 - 0.74726)/4.29006 = 5.8913\%$. Latihan: Hitung $A(3)$ dan $c_{\text{par}}(3)$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan jadwal pembayaran kupon dan interval tenor bernilai tepat seragam.</p>
  <h4>Keterkaitan</h4><p>Dipakai langsung pada Bab 4 untuk membangun par yield curve.</p>
  <h4>Kesalahan umum</h4><p>Melupakan penyesuaian pecahan hari $\alpha_t$ saat interval kupon tidak tepat 1 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Sifat sensitivitas harga terhadap perubahan titik faktor diskonto</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan turunan parsial harga portofolio terhadap masing-masing elemen vektor $\mathbf{d}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan turunan parsial harga portofolio terhadap masing-masing elemen vektor $\mathbf{d}$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Sensitivitas lokal $\frac{\partial P}{\partial d(t)} = CF_t$. Pemetaan arus kas (cash flow mapping). Sifat tepat linear (tidak ada galat Taylor). Beda dengan sensitivitas suku bunga $s(t)$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta P = \sum_{t=1}^n CF_t \Delta d(t)$ (berlaku eksak untuk semua besaran $\Delta d$). [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk guncangan kecil $\Delta s(t)$, substitusi $\Delta d(t) \approx -t d(t) (1+s_t)^{-1} \Delta s(t)$ guna memulihkan Fisher-Weil duration. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika arus kas pada tahun ke-3 adalah Rp50 miliar, kenaikan $d(3)$ sebesar $+0,001$ tepat menaikkan nilai portofolio sebesar Rp50 juta. Latihan: Turunkan hubungan antara $\Delta d(t)$ dan $\Delta r(t)$ kontinu.</p>
  <h4>Batas Cakupan</h4><p>Pergeseran $d(t)$ pada praktik risiko jarang dilakukan langsung tanpa konversi ke pergeseran bps suku bunga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali dengan materi durasi pada Blueprint Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek faktor pengali $t$ ketika mengubah sensitivitas $d(t)$ ke sensitivitas $s(t)$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Par Yield Curve dan Hubungannya dengan Kurva Spot</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi kurva imbal hasil par (par curve) yang paling sering dipublikasikan oleh bursa dan bank sentral.</p>
  <details>
  <summary><h3>A. Definisi par yield dan syarat obligasi diperdagangkan pada nilai nominal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan tingkat kupon yang membuat nilai sekarang obligasi tepat sama dengan nilai nominal 100 (par).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan tingkat kupon yang membuat nilai sekarang obligasi tepat sama dengan nilai nominal 100 (par). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Obligasi par ($P = 100$). Par yield $c_{\text{par}}(n)$. Kaitan dengan kuotasi swap rate tetap. Beda dengan spot rate dan YTM obligasi off-par. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{t=1}^n c_{\text{par}}(n) d(t) + d(n) = 1 \implies c_{\text{par}}(n) = \frac{1 - d(n)}{\sum_{t=1}^n d(t)}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan faktor diskonto $d(1), \dots, d(n)$ untuk menghitung tingkat kupon par pada masing-masing tenor $n$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva acuan kita, $c_{\text{par}}(1)=4.00\%$, $c_{\text{par}}(2)=4.49\%$, $c_{\text{par}}(3)=5.06\%$, $c_{\text{par}}(4)=5.53\%$, $c_{\text{par}}(5)=5.89\%$. Latihan: Verifikasi bahwa obligasi 3 tahun kupon 5.06% tepat berharga 100,00.</p>
  <h4>Batas Cakupan</h4><p>Formula sederhana di atas mengasumsikan frekuensi pembayaran tahunan tanpa bunga berjalan.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan paling umum bagi proses bootstrapping kurva spot pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap par yield sama dengan spot rate untuk tenor lebih dari satu periode kupon.</p>
  </details>
  <details>
  <summary><h3>B. Urutan relatif: Forward > Spot > Par pada kurva menanjak</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan secara matematis urutan posisi ketiga kurva ketika suku bunga menanjak maupun menurun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara matematis urutan posisi ketiga kurva ketika suku bunga menanjak maupun menurun. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kurva menanjak: $f(t) > s(t) > c_{\text{par}}(t)$. Kurva datar: $f(t) = s(t) = c_{\text{par}}(t)$. Kurva menurun: $f(t) \lt s(t) \lt c_{\text{par}}(t)$. Intuisi rata-rata tertimbang. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $c_{\text{par}}(n)$ adalah rata-rata tertimbang dari $s_1, \dots, s_n$ dengan bobot positif, jika $s_t$ menanjak maka $c_{\text{par}}(n) \lt s_n$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga angka pada tenor 2, 3, 4, dan 5 tahun untuk mengonfirmasi hubungan urutan tanpa perhitungan rumit. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $t=5$ tahun, $c_{\text{par}}(5)=5.89\% \lt s_5=6.00\% \lt f(4,5)=7.62\%$. Latihan: Buktikan bahwa ketidaksamaan berbalik saat $s_t$ menurun monoton.</p>
  <h4>Batas Cakupan</h4><p>Jika kurva berpunuk (humped), urutan dapat berpindah silang di sekitar titik puncak.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat cek kewajaran (sanity check) cepat saat membangun kurva di Bab 5-7.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kurva spot berada di bawah kurva par pada lingkungan kurva menanjak.</p>
  </details>
  <details>
  <summary><h3>C. Ekstraksi par yield untuk jadwal pembayaran semesteran</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyesuaikan rumus par yield ketika kupon dibayar dua kali setahun sebagaimana konvensi obligasi pemerintah as dan sbn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan rumus par yield ketika kupon dibayar dua kali setahun sebagaimana konvensi obligasi pemerintah AS dan SBN. [S2]</p>
  <h4>Poin bahasan</h4><p>Periode setengah tahun $k = 1, \dots, 2n$. Faktor diskonto $d(k/2)$. Par yield tahunan nominal (bond-equivalent basis). Pengali $2$ pada laju kupon per semester. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$c_{\text{par}}^{(2)}(n) = 2 \cdot \frac{1 - d(n)}{\sum_{k=1}^{2n} d(k/2)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan ketersediaan faktor diskonto setiap 6 bulan (interpolasi bila diperlukan) sebelum menghitung jumlah penyebut. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $d(0,5)=0,980$, $d(1,0)=0,958$, maka $c_{\text{par}}^{(2)}(1) = 2(1-0,958)/(0,980+0,958) = 4,3344\%$. Latihan: Bandingkan nilai efektif tahunannya terhadap $s_1$ jika $d(1,0)=0,958$.</p>
  <h4>Batas Cakupan</h4><p>Konvensi Actual/Actual atau 30/360 memengaruhi pecahan $\alpha_k$ antar-tanggal kupon.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan teori dengan kuotasi nyata pasar obligasi.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan rasio dengan $2$ sehingga melaporkan kupon par separuh dari nilai sebenarnya.</p>
  </details>
  <details>
  <summary><h3>D. Peran kuotasi par yield pada suku bunga swap (IRS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kesetaraan struktural antara fixed leg pada plain-vanilla interest rate swap dan obligasi par.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kesetaraan struktural antara fixed leg pada plain-vanilla Interest Rate Swap dan obligasi par. [S2]</p>
  <h4>Poin bahasan</h4><p>Fixed leg vs. floating leg swap. Nilai awal swap sama dengan nol. Nilai floating leg pada tanggal reset sama dengan par (1). Swap par rate sebagai proxy kurva antarbank. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{swap}}(n) = \frac{1 - d(n)}{\sum_{k=1}^n \alpha_k d(t_k)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Samakan nilai sekarang fixed leg $R_{\text{swap}} \sum \alpha_k d(t_k)$ dengan nilai floating leg $1 - d(n)$ untuk menyelesaikan $R_{\text{swap}}$. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada swap 3 tahun tahunan ($\alpha_k=1$) di kurva acuan, swap rate par sama persis dengan $c_{\text{par}}(3) = 5,06\%$. Latihan: Jelaskan mengapa perbedaan konvensi hari membedakan sedikit angka swap rate dari Treasury par yield.</p>
  <h4>Batas Cakupan</h4><p>Multi-curve bootstrapping (pemisahan kurva diskonto OIS dan proyeksi SOFR) dibahas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pasar obligasi tunai dengan pasar derivatif suku bunga.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan swap rate bebas risiko kredit sepenuhnya tanpa memperhitungkan basis kredit bank.</p>
  </details>
  <details>
  <summary><h3>E. Mengapa kurva par sintetis diperlukan sebelum bootstrapping</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan alasan praktisi sering menginterpolasi kurva par konstan-jatuh-tempo (cmt) sebelum menurunkannya menjadi kurva spot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan alasan praktisi sering menginterpolasi kurva par konstan-jatuh-tempo (CMT) sebelum menurunkannya menjadi kurva spot. [S2]</p>
  <h4>Poin bahasan</h4><p>Constant Maturity Treasury (CMT). Keterbatasan jarak tenor acuan (1, 2, 3, 5, 7, 10, 20, 30 th). Kebutuhan mengisi tenor antara (misalnya 4, 6, 8, 9 th). Trade-off kehalusan vs. akurasi pasar. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tenor acuan hanya pada $\{1, 2, 3, 5, 10\}$ th, par yield pada $t=4$ diestimasi dengan interpolasi $c_{\text{par}}(4) \approx \frac{c_{\text{par}}(3)+c_{\text{par}}(5)}{2}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi celah tenor kupon antara menggunakan interpolasi linear/spline pada par curve terlebih dahulu hanya untuk bootstrapping rekursif sederhana. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antara tenor 3 th (5,06%) dan 5 th (5,92%), par yield 4 th interpolasi linear memberi 5,49% (mendekati nilai eksak 5,54%). Latihan: Hitung dampak selisih 5 bps tersebut terhadap spot rate $s_4$ hasil bootstrapping.</p>
  <h4>Batas Cakupan</h4><p>Metode bootstrapping non-parametrik dan spline modern menghindari interpolasi par kasar sebelum ekstraksi.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan jembatan praktis ke metode bootstrapping Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap par yield hasil interpolasi linear berasal dari transaksi pasar aktual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Metode Bootstrapping Kurva Spot</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan algoritma rekursif langkah demi langkah untuk mengekstrak suku bunga spot dan faktor diskonto dari harga obligasi kupon.</p>
  <details>
  <summary><h3>A. Prinsip substitusi maju (forward substitution) pada bootstrapping</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana faktor diskonto $d(t_k)$ diselesaikan secara berurutan dari tenor terpendek ke terpanjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana faktor diskonto $d(t_k)$ diselesaikan secara berurutan dari tenor terpendek ke terpanjang. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Urutan menaik $t_1 \lt t_2 \lt \dots \lt t_n$. Substitusi nilai $d(t_1), \dots, d(t_{k-1})$ yang sudah diketahui. Penyelesaian aljabar tunggal untuk $d(t_k)$. Sistem segitiga bawah. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(t_k) = \frac{P_k - \sum_{j=1}^{k-1} C_k d(t_j)}{F + C_k}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari instrumen zero-coupon terpendek untuk memperoleh $d(t_1)$, lalu ulangi rumus rekursif secara berurutan hingga tenor terpanjang. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $d(1)=0.96154$ dan obligasi 2 th par kupon 4.49%, diperoleh $d(2) = (100 - 4.49 \times 0.96154)/(100+4.49) = 0.91573$. Latihan: Lanjutkan langkah ketiga untuk memperoleh $d(3)$ dan $s_3$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan satu instrumen tepat di setiap tanggal pembayaran kupon yang berurutan.</p>
  <h4>Keterkaitan</h4><p>Menjadi algoritma inti di seluruh analisis kurva spot.</p>
  <h4>Kesalahan umum</h4><p>Mencoba mengekstrak $d(t_k)$ secara terpisah tanpa mengurangi nilai sekarang seluruh kupon sebelumnya.</p>
  </details>
  <details>
  <summary><h3>B. Bootstrapping lengkap dari tabel obligasi par 1 hingga 5 tahun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjalankan perhitungan numerik penuh dari lima kuotasi par tahunan hingga menghasilkan kurva spot dan faktor diskonto utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan perhitungan numerik penuh dari lima kuotasi par tahunan hingga menghasilkan kurva spot dan faktor diskonto utuh. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Input 5 obligasi par tahunan. Keluaran berurutan $d(1)$ sampai $d(5)$. Konversi ke spot rate $s_1$ sampai $s_5$. Verifikasi harga ulang seluruh obligasi input. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk obligasi par ($P_k = 1$, kupon $c_k$): $d(k) = \frac{1 - c_k \sum_{j=1}^{k-1} d(j)}{1 + c_k}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat kolom kumulatif $A(k-1) = \sum_{j=1}^{k-1} d(j)$ agar setiap baris perhitungan berlangsung cepat dan bebas salah hitung. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $c_1=4,00\%, c_2=4.49\%, c_3=5.06\%, c_4=5.53\%, c_5=5.89\%$, bootstrapping memulihkan tepat $s_1=4,00\%, s_2=4,50\%, s_3=5,10\%, s_4=5,60\%, s_5=6,00\%$. Latihan: Repricing obligasi 5 th dengan hasil tersebut dan pastikan galat $< 10^-8$.</p>
  <h4>Batas Cakupan</h4><p>Untuk tabel kuotasi non-par, ganti angka 1 di pembilang dengan dirty price obligasi yang bersangkutan.</p>
  <h4>Keterkaitan</h4><p>Memberi contoh referensi penuh untuk diuji pada program di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan $d(j)$ terlalu kasar (misal 2 desimal) sehingga galat terakumulasi ke tenor panjang.</p>
  </details>
  <details>
  <summary><h3>C. Bootstrapping obligasi berdagang diskon dan premium (non-par)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan algoritma bootstrapping saat harga pasar obligasi input berada di bawah atau di atas nilai nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan algoritma bootstrapping saat harga pasar obligasi input berada di bawah atau di atas nilai nominal. [S2]</p>
  <h4>Poin bahasan</h4><p>Dirty price $P_{\text{dirty}} = P_{\text{clean}} + AI$. Pengaruh tingkat kupon berbeda antar-tenor. Risiko sensitivitas terhadap salah harga satu obligasi. Kesesuaian tanggal kupon. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(n) = \frac{P_{\text{dirty}, n} - C_n \sum_{j=1}^{n-1} d(j)}{F + C_n}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dirty price eksak setiap obligasi dan pastikan seluruh kupon jatuh tepat pada grid tanggal yang telah terpecahkan. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 2 tahun kupon 8% berharga dirty 106,50 dengan $d(1)=0,96154$ menghasilkan $d(2)=(106,50-8\times 0,96154)/108 = 0,91489$ ($s_2=4,548\%$). Latihan: Hitung $s_2$ bila harga pasar obligasi turun menjadi 105,80.</p>
  <h4>Batas Cakupan</h4><p>Jika obligasi input memiliki efek pajak atau likuiditas berbeda, kurva spot hasil dapat bergerigi (zigzag).</p>
  <h4>Keterkaitan</h4><p>Memperluas contoh par murni menuju data bursa nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan clean price saat terdapat bunga berjalan besar.</p>
  </details>
  <details>
  <summary><h3>D. Penanganan celah tanggal kupon (missing maturities)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengatasi situasi pasar ketika tidak tersedia obligasi yang jatuh tempo pada setiap titik grid 6 bulan atau 1 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatasi situasi pasar ketika tidak tersedia obligasi yang jatuh tempo pada setiap titik grid 6 bulan atau 1 tahun. [S2]</p>
  <h4>Poin bahasan</h4><p>Ketiadaan tenor 4, 6, 8, 9 tahun. Interpolasi faktor diskonto antara. Sistem persamaan linear sekaligus untuk blok tenor. Dampak asumsi interpolasi terhadap forward rate lokal. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $d(4)$ belum diketahui di antara $d(3)$ dan $d(5)$, misalkan $g(4) = \frac{g(3)+g(5)}{2}$ dengan $g(t)=\ln d(t)$, lalu selesaikan $d(5)$ secara numerik (root-finding). [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode bisection atau Newton-Raphson pada nilai $d(5)$ sehingga harga model obligasi 5 tahun tepat sama dengan harga pasar. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antara obligasi 3 th dan 5 th tanpa obligasi 4 th, asumsi log-linear menghasilkan satu persamaan satu variabel tak diketahui untuk $d(5)$. Latihan: Bandingkan hasil $s_4$ jika dipakai interpolasi linear pada $s(t)$ vs. $\ln d(t)$.</p>
  <h4>Batas Cakupan</h4><p>Bootstrapping berbasis spline global (Bab 10) menangani celah tenor secara lebih mulus.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketahanan praktis saat berhadapan dengan data obligasi pemerintah nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pembayaran kupon pada tahun yang tidak memiliki obligasi jatuh tempo.</p>
  </details>
  <details>
  <summary><h3>E. Uji propagasi galat dan efek zigzag pada bootstrapping</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis bagaimana kesalahan kecil pada satu kuotasi harga di tenor pendek menjalar dan menguat ke suku bunga forward tenor panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana kesalahan kecil pada satu kuotasi harga di tenor pendek menjalar dan menguat ke suku bunga forward tenor panjang. [S2]</p>
  <h4>Poin bahasan</h4><p>Propagasi galat berantai. Sensitivitas $\frac{\partial s_n}{\partial P_k}$. Osilasi (ringing) pada kurva forward. Mitigasi dengan pembersihan data outlier. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Galat $\delta P_k$ pada harga tenor ke-$k$ memengaruhi $d(k)$ secara langsung lalu membalik tanda efeknya pada $d(k+1)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji stabilitas dengan menggeser satu harga obligasi acuan sebesar $+5$ bps dan amati lonjakan perubahan pada seluruh spot dan forward rate setelahnya. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan $+10$ bps pada obligasi 2 tahun dapat menyebabkan lonjakan $-15$ bps pada forward rate tahun 2-3 dan osilasi berlawanan pada segmen berikutnya. Latihan: Jelaskan mengapa instrumen tenor pendek harus paling ketat disaring.</p>
  <h4>Batas Cakupan</h4><p>Efek zigzag terutama terlihat pada kurva forward sesaat daripada kurva spot.</p>
  <h4>Keterkaitan</h4><p>Menjadi motivasi utama penggunaan model kurva halus (Nelson-Siegel dan spline) pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Langsung mempercayai hasil forward rate dari bootstrapping mentah tanpa plot visual.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan bootstrapping matriks vs. rekursif berurutan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bahwa substitusi maju rekursif merupakan kasus khusus penyelesaian sistem persamaan linear $\mathbf{c}\mathbf{d} = \mathbf{p}$ pada matriks segitiga bawah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa substitusi maju rekursif merupakan kasus khusus penyelesaian sistem persamaan linear $\mathbf{C}\mathbf{d} = \mathbf{P}$ pada matriks segitiga bawah. [S2]</p>
  <h4>Poin bahasan</h4><p>Matriks arus kas $\mathbf{C}$. Solusi matriks $\mathbf{d} = \mathbf{C}^{-1}\mathbf{P}$. Stabilitas kondisi matriks (condition number). Kemudahan implementasi vektorisasi. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $n$ obligasi berurut sempurna, $\mathbf{C}$ bersifat segitiga bawah sehingga $\mathbf{d} = \mathbf{C}^{-1}\mathbf{P}$ memberi hasil eksak identik dengan substitusi maju. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk matriks $\mathbf{C}$ berdimensi $5 \times 5$ untuk obligasi par 1-5 tahun lalu bandingkan $\mathbf{C}^{-1}\mathbf{1}$ dengan hasil rekursif Bab 5B. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva acuan 1-5 tahun, kedua metode memulihkan vektor faktor diskonto $d(1)$ hingga $d(5)$ dengan selisih kurang dari $10^{-14}$. Latihan: Jelaskan mengapa kondisi matriks memburuk bila dua obligasi berjatuh tempo sangat berdekatan.</p>
  <h4>Batas Cakupan</h4><p>Metode invers matriks memerlukan $\mathbf{C}$ persegi dan non-singular.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aljabar Bab 3A langsung dengan algoritma Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menghitung invers matriks secara eksplisit pada sistem besar alih-alih menggunakan penyelesaian triangular solver.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Bootstrapping Lanjutan: Instrumen Pasar Uang dan Frekuensi Campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan instrumen jangka pendek (T-Bills, deposito, futures) dengan obligasi kupon semesteran dalam satu alur konstruksi kurva.</p>
  <details>
  <summary><h3>A. Ekstraksi ujung pendek kurva dari T-Bills dan deposito pasar uang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengkonversi kuotasi bank-discount rate dan add-on rate pasar uang menjadi faktor diskonto standar $d(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkonversi kuotasi bank-discount rate dan add-on rate pasar uang menjadi faktor diskonto standar $d(t)$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Discount yield $r_{\text{disc}}$ (T-Bills AS). Add-on yield $r_{\text{add}}$ (deposito/SOFR). Faktor diskonto $d(t)$. Tenor 1 minggu hingga 12 bulan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>T-Bill: $d(t) = 1 - r_{\text{disc}} \frac{\text{hari}}{360}$. Deposito: $d(t) = \frac{1}{1 + r_{\text{add}} \frac{\text{hari}}{360}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan membedakan jenis kuotasi sebelum menerapkan rumus konversi faktor diskonto pada segmen $t \le 1$ tahun. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: T-Bill 90 hari berkuotasi diskonto 4,00% memberi $d(90/360) = 1 - 0,04 \times 0,25 = 0,9900$, setara add-on 4,0404%. Latihan: Hitung $d(182/360)$ untuk deposito add-on 4,50%.</p>
  <h4>Batas Cakupan</h4><p>Konvensi hari lokal (misal 365 hari di beberapa yurisdiksi) wajib diverifikasi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan titik jangkar ujung pendek bagi kurva menyeluruh.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus deposito untuk kuotasi discount yield T-Bill.</p>
  </details>
  <details>
  <summary><h3>B. Integrasi instrumen suku bunga berjangka (STIR Futures)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memanfaatkan kontrak berjangka suku bunga jangka pendek untuk mengisi segmen 6 bulan hingga 2 tahun dengan likuiditas tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan kontrak berjangka suku bunga jangka pendek untuk mengisi segmen 6 bulan hingga 2 tahun dengan likuiditas tinggi. [S2]</p>
  <h4>Poin bahasan</h4><p>Harga kuotasi futures $Q = 100 - F_{\text{fut}}$. Koreksi konveksitas futures-forward (convexity adjustment). Penyambungan berantai (chaining) faktor diskonto. Basis waktu penyelesaian harian. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(t_2) = \frac{d(t_1)}{1 + f_{\text{fwd}} \alpha}$, dengan $f_{\text{fwd}} = f_{\text{fut}} - \text{CA}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil suku bunga implisit futures, kurangi penyesuaian konveksitas (kecil untuk tenor $\lt 2$ tahun), lalu rangkai faktor diskonto secara rekursif. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kontrak kuartalan menunjukkan harga 95,20 ($f_{\text{fut}} = 4,80\%$) dan $d(0,25)=0,9885$, tanpa CA diperoleh $d(0,50) = 0,9885/(1+0,048\times 0,25) = 0,97678$. Latihan: Hitung selisih $d(0,50)$ bila penyesuaian konveksitas sebesar 2 bps.</p>
  <h4>Batas Cakupan</h4><p>Rumus penyesuaian konveksitas Ho-Lee ($\frac{1}{2}\sigma^2 t_1 t_2$) memerlukan estimasi volatilitas suku bunga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pasar uang cair dengan pasar obligasi jangka menengah.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan mark-to-market harian antara futures dan forward pada tenor 2-5 tahun.</p>
  </details>
  <details>
  <summary><h3>C. Menyambungkan segmen pasar uang, obligasi, dan swap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menangani tumpang tindih dan transisi kemiringan di titik sambung (misalnya antara 1 tahun deposito dan 2 tahun obligasi/swap).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menangani tumpang tindih dan transisi kemiringan di titik sambung (misalnya antara 1 tahun deposito dan 2 tahun obligasi/swap). [S2]</p>
  <h4>Poin bahasan</h4><p>Prioritas instrumen paling likuid. Deteksi lompatan artifisial pada forward rate. Penyesuaian basis spread. Konsistensi konvensi pemajemukan. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi $f(t^-) \approx f(t^+)$ di sekitar titik batas sambung antar-kelompok instrumen. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hapus instrumen yang kurang likuid di wilayah tumpang tindih agar tidak menimbulkan dua nilai $d(t)$ bertentangan. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tenor 1 tahun, pilih salah satu antara deposito 12 bulan atau obligasi nol-kupon pemerintah 1 tahun sesuai tujuan kurva (bebas risiko vs. kurva pendanaan bank). Latihan: Identifikasi risiko bias bila menggabungkan keduanya secara rata-rata kasar.</p>
  <h4>Batas Cakupan</h4><p>Pada pasar modern pasca-2008, pemisahan kurva diskonto dan proyeksi (Bab 16) lebih tepat daripada memaksa satu kurva.</p>
  <h4>Keterkaitan</h4><p>Membangun kurva ujung-ke-ujung yang utuh untuk kebutuhan industri.</p>
  <h4>Kesalahan umum</h4><p>Menyambung kuotasi pasar uang berbasis Actual/360 langsung dengan obligasi 30/360 tanpa konversi basis.</p>
  </details>
  <details>
  <summary><h3>D. Bootstrapping untuk pembayaran kupon semesteran dengan tanggal ganjil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memproses obligasi yang tanggal penyelesaiannya berada di tengah periode kupon (stub period).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memproses obligasi yang tanggal penyelesaiannya berada di tengah periode kupon (stub period). [S2]</p>
  <h4>Poin bahasan</h4><p>Periode pendek pertama (first short stub). Tanggal pembayaran reguler setiap 6 bulan. Bunga berjalan (accrued interest). Revaluasi berbasis hari kalender. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{dirty}} = \sum_{k=1}^n CF_k d(t_k)$, dengan $t_1 = \frac{\text{hari ke kupon berikutnya}}{\text{basis}}$ dan $t_k = t_1 + (k-1)/2$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu faktor diskonto untuk seluruh tanggal pembayaran antara via interpolasi, lalu selesaikan $d(t_n)$ dari dirty price. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi yang membayar kupon dalam 90 hari ke depan dan jatuh tempo dalam 1,75 tahun memerlukan evaluasi $d(0,25), d(0,75), d(1,25)$ sebelum menyelesaikan $d(1,75)$. Latihan: Susun vektor waktu $t_k$ untuk obligasi sisa umur 2,3 tahun.</p>
  <h4>Batas Cakupan</h4><p>Menangani tanggal pembayaran yang jatuh pada akhir pekan memerlukan aturan bisnis kalender setempat.</p>
  <h4>Keterkaitan</h4><p>Menutup kesenjangan antara soal buku teks dan data perdagangan harian.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan sisa hari kupon menjadi 0,5 tahun penuh ketika tanggal penyelesaian berada di tengah semester.</p>
  </details>
  <details>
  <summary><h3>E. Checklist validasi numerik pasca-bootstrapping</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan empat uji wajib yang harus lolos sebelum kurva hasil bootstrapping digunakan untuk valuasi atau hedging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan empat uji wajib yang harus lolos sebelum kurva hasil bootstrapping digunakan untuk valuasi atau hedging. [S2]</p>
  <h4>Poin bahasan</h4><p>Uji repricing ($|\Delta P| \lt 10^{-8}$). Uji monotonisitas $d(t)$. Uji kewajaran visual forward rate (tidak ada lonjakan tak masuk akal). Uji konsistensi terhadap konversi $s(t)$ dan $r(t)$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Maksimum residu repricing: $\max_i |P_i^{\text{model}} - P_i^{\text{pasar}}| \lt \varepsilon$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan skrip verifikasi otomatis pasca-estimasi untuk mengonfirmasi keempat uji lolos secara serentak. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila harga model obligasi acuan ke-4 berselisih 0,03 dari harga pasar, pasti terjadi bug pada urutan pengurutan tenor atau interpolasi stub. Latihan: Rancang daftar uji batas untuk kasus kurva datar 5%.</p>
  <h4>Batas Cakupan</h4><p>Uji repricing sempurna tidak otomatis menjamin kurva forward terlihat mulus (over-fitting tetap mungkin).</p>
  <h4>Keterkaitan</h4><p>Menjadi gerbang mutu sebelum beralih ke suku bunga forward pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya memeriksa angka $s(t)$ tanpa mengecek profil forward implisitnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Suku Bunga Forward (Forward Rates)</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan suku bunga forward sebagai tarif terkunci hari ini untuk pinjaman atau investasi di periode masa depan.</p>
  <details>
  <summary><h3>A. Definisi ekonomi dan derivasi bebas arbitrase forward rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan hubungan tanpa arbitrase antara dua suku bunga spot berbeda tenor dan satu suku bunga forward di antaranya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hubungan tanpa arbitrase antara dua suku bunga spot berbeda tenor dan satu suku bunga forward di antaranya. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Investasi langsung tenor $t_2$ vs. rollover $t_1$ lalu forward $(t_1, t_2)$. Notasi $f(t_1, t_2)$ atau $f_{t_1, t_2}$. Sifat mengunci suku bunga hari ini (rate lock). Ketiadaan aliran kas saat kontrak ditandatangani. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$(1 + s_{t_2})^{t_2} = (1 + s_{t_1})^{t_1} \left(1 + f(t_1, t_2)\right)^{t_2 - t_1}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan untuk $f(t_1, t_2) = \left[\frac{(1+s_{t_2})^{t_2}}{(1+s_{t_1})^{t_1}}\right]^{\frac{1}{t_2-t_1}} - 1$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva acuan $s_1=4,00\%$ dan $s_2=4,50\%$, forward 1 tahun mulai tahun ke-1 adalah $f(1,2) = (1,045^2/1,04)-1 = 5.0024\%$. Latihan: Hitung $f(2,3)$ dan $f(3,4)$ pada kurva yang sama.</p>
  <h4>Batas Cakupan</h4><p>Kontrak forward diasumsikan bebas risiko gagal bayar rekanan (counterparty risk).</p>
  <h4>Keterkaitan</h4><p>Menjadi pilar utama seluruh Bab 7-8 dan teori ekspektasi Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika $s_2$ dan $s_1$ sebagai pengganti rumus perkalian bebas arbitrase.</p>
  </details>
  <details>
  <summary><h3>B. Relasi aljabar forward rate dengan fungsi faktor diskonto</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatakan suku bunga forward secara ringkas menggunakan rasio faktor diskonto $d(t_1)/d(t_2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan suku bunga forward secara ringkas menggunakan rasio faktor diskonto $d(t_1)/d(t_2)$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Rasio diskonto $\frac{d(t_1)}{d(t_2)}$. Forward sederhana pasar uang $f_{\text{simp}}(t_1, t_2)$. Forward majemuk tahunan $f(t_1, t_2)$. Forward kontinu $f_c(t_1, t_2)$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$1 + f_{\text{simp}}(t_1, t_2)(t_2 - t_1) = \frac{d(t_1)}{d(t_2)}$, dan $f_c(t_1, t_2) = \frac{\ln d(t_1) - \ln d(t_2)}{t_2 - t_1}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih rumus sesuai konvensi tenor: sederhana untuk tenor $\le 1$ tahun, majemuk tahunan/semesteran untuk tenor lebih panjang, atau kontinu untuk kalkulus. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $d(4)=0.80416$, $d(5)=0.74726$, sehingga $f(4,5) = 0.076152$ ($7.6152\%$). Latihan: Hitung forward kontinu $f_c(4,5)$ dan bandingkan selisihnya dengan $f(4,5)$.</p>
  <h4>Batas Cakupan</h4><p>Perbedaan konvensi sederhana vs. majemuk menjadi nyata untuk periode $(t_2-t_1)$ di atas 1 tahun.</p>
  <h4>Keterkaitan</h4><p>Mempermudah komputasi kurva forward langsung dari keluaran bootstrapping.</p>
  <h4>Kesalahan umum</h4><p>Membalik pembilang dan penyebut menjadi $d(t_2)/d(t_1)$ sehingga menghasilkan forward negatif.</p>
  </details>
  <details>
  <summary><h3>C. Suku bunga forward multi-tahun (contoh: 2y3y dan 5y5y)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung dan menafsirkan notasi industri $x\text{y}y\text{y}$ yang lazim digunakan analis suku bunga dan bank sentral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung dan menafsirkan notasi industri $X\text{y}Y\text{y}$ yang lazim digunakan analis suku bunga dan bank sentral. [S2]</p>
  <h4>Poin bahasan</h4><p>Notasi $t_1\text{y}(t_2-t_1)\text{y}$ (mulai tahun ke-$t_1$ selama $t_2-t_1$ tahun). Indikator ekspektasi jangka panjang (5y5y). Dekomposisi geometris dari forward 1 tahun. Pengaruh kemiringan kurva spot. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$(1 + f(2,5))^3 = (1 + f(2,3))(1 + f(3,4))(1 + f(4,5)) = \frac{(1+s_5)^5}{(1+s_2)^2}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Akar-pangkat-kan rasio faktor pertumbuhan sesuai panjang periode pinjaman masa depan $(t_2 - t_1)$. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Forward 2y3y pada kurva acuan kita adalah $f(2,5) = \left(1,06^5/1,045^2\right)^{1/3} - 1 = 7.0119\%$. Latihan: Verifikasi hasilnya dari hasil kali $(1+f_{2,3})(1+f_{3,4})(1+f_{4,5})$.</p>
  <h4>Batas Cakupan</h4><p>Forward 5y5y yang dikutip pasar kerap menggunakan konvensi swap par forward daripada zero-coupon forward.</p>
  <h4>Keterkaitan</h4><p>Memudahkan pembaca membaca laporan pasar suku bunga dan kebijakan moneter.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan '2y3y' sebagai forward yang berakhir pada tahun ke-3 alih-alih mulai tahun ke-2 selama 3 tahun (berakhir tahun ke-5).</p>
  </details>
  <details>
  <summary><h3>D. Rekonstruksi spot rate dari barisan forward 1 tahun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bahwa kurva spot merupakan rata-rata geometris dari seluruh suku bunga forward 1 tahun yang mendahuluinya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa kurva spot merupakan rata-rata geometris dari seluruh suku bunga forward 1 tahun yang mendahuluinya. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Spot rate sebagai rata-rata geometris forward. Identitas $(1+s_n)^n = \prod_{k=0}^{n-1}(1+f_{k,k+1})$. Implikasi apabila semua forward rate sama. Penerapan pada penetapan harga obligasi berurutan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$s_n = \left[\prod_{k=0}^{n-1}(1 + f_{k, k+1})\right]^{1/n} - 1$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan seluruh faktor pertumbuhan $(1 + f_{k,k+1})$ dari periode 0 hingga $n-1$, tarik akar pangkat $n$, lalu kurangi 1. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rata-rata geometris dari $f_{0,1}=4.00\%$, $f_{1,2}=5.00\%$, dan $f_{2,3}=6.31\%$ tepat mengembalikan $s_3=5,10\%$. Latihan: Hitung $s_4$ jika $f_{0,1}=3\%, f_{1,2}=4\%, f_{2,3}=5\%, f_{3,4}=6\%$.</p>
  <h4>Batas Cakupan</h4><p>Pada pemajemukan kontinu, rata-rata geometris berubah menjadi rata-rata aritmetika sederhana.</p>
  <h4>Keterkaitan</h4><p>Menegaskan ekuivalensi informasi utuh antara kurva spot, faktor diskonto, dan kurva forward.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetika pada suku bunga diskret yang berisiko menghasilkan bias orde kedua.</p>
  </details>
  <details>
  <summary><h3>E. Strategi sintetik penguncian forward rate (FRA replikasi)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan cara membuat kontrak forward sintetis hanya dengan menggabungkan posisi long dan short obligasi zero-coupon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara membuat kontrak forward sintetis hanya dengan menggabungkan posisi long dan short obligasi zero-coupon. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Replikasi Forward Rate Agreement (FRA). Long zero-coupon $t_2$, short zero-coupon $t_1$. Arus kas awal nol (zero initial cost). Penyelesaian selisih bunga di masa depan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika membeli 1 unit $d(t_2)$ dan menjual pendek $\frac{d(t_2)}{d(t_1)}$ unit $d(t_1)$, arus kas di $t=0$ tepat nol, membayar $\frac{d(t_2)}{d(t_1)}$ di $t_1$, dan menerima 1 di $t_2$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan nominal pinjaman masa depan $N$ pada $t_1$ untuk menentukan besarnya pembelian zero-coupon $t_2$ dan penjualan pendek zero-coupon $t_1$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mengunci suku bunga pinjaman Rp100 miliar dari tahun 1 ke tahun 2, jual pendek Rp100 miliar nominal $d(1)$ dan beli $d(2)/d(1)$ nominal sesuai nilai pasar setara hari ini. Latihan: Verifikasi arus kas bersih pada $t=0, 1, 2$ dalam satu tabel sederhana.</p>
  <h4>Batas Cakupan</h4><p>Di pasar nyata, biaya repo dan selisih bid-ask menyebabkan forward sintetis sedikit menyimpang dari kuotasi FRA.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung praktis ke instrumen derivatif pada Cabang 06 (Blueprint Buku 25-29).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyeimbangkan arus kas $t=0$ sehingga posisi tidak lagi bebas modal awal.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan suku bunga forward dengan realisasi spot masa depan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur kesalahan prediksi forward rate terhadap suku bunga spot aktual satu periode kemudian untuk memahami premi risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur kesalahan prediksi forward rate terhadap suku bunga spot aktual satu periode kemudian untuk memahami premi risiko. [S2]</p>
  <h4>Poin bahasan</h4><p>Forecast error $e_{t+1} = s_1(t+1) - f(t; 1, 2)$. Rata-rata error negatif sebagai bukti term premium positif. Evaluasi historis sepanjang siklus bunga. Batas guna forward sebagai ramalan. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbb{E}[s_1(t+1) - f(t; 1, 2)] = -L(t; 1, 2)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kuotasi forward 1y1y historis dengan realisasi suku bunga 1 tahun tepat dua belas bulan berikutnya. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila rata-rata historis $f(t; 1,2)$ lebih tinggi +40 bps dibanding realisasi $s_1(t+1)$, angka tersebut menggambarkan besarnya premi likuiditas rata-rata investor pada periode sampel. Latihan: Diskusikan dampak lonjakan inflasi tak terduga terhadap tanda forecast error.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan data deret waktu panjang lintas beberapa rezim kebijakan moneter.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar empiris sebelum masuk ke teori ekonomi kurva Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu kali kegagalan ramalan forward membuktikan ketidakefisienan pasar obligasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Instantaneous Forward Rate dan Kalkulus Kurva</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan laju forward sesaat $f(t)$ dengan kalkulus kontinu sebagai turunan logaritmik faktor diskonto.</p>
  <details>
  <summary><h3>A. Definisi instantaneous forward rate $f(t)$ sebagai limit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan suku bunga forward sesaat sebagai limit suku bunga forward kontinu ketika panjang interval $\delta t \to 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan suku bunga forward sesaat sebagai limit suku bunga forward kontinu ketika panjang interval $\Delta t \to 0$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Interval $(t, t + \Delta t)$. Limit $f(t) = \lim_{\Delta t \to 0} f_c(t, t+\Delta t)$. Turunan log-discount $-\frac{d}{dt} \ln d(t)$. Identitas dengan force of interest sesaat $\delta(t)$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$f(t) = -\frac{\partial \ln d(t)}{\partial t} = -\frac{d'(t)}{d(t)}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil logaritma natural dari fungsi faktor diskonto $d(t)$, turunkan terhadap $t$, lalu kalikan dengan $-1$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $d(t) = e^{-(0,04 t + 0,002 t^2)}$, maka $\ln d(t) = -0,04 t - 0,002 t^2$ sehingga $f(t) = 0,04 + 0,004 t$. Latihan: Hitung $f(5)$ dan $d(5)$ dari fungsi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Diperlukan fungsi $d(t)$ yang terdiferensialkan (smooth) untuk mendefinisikan $f(t)$ secara kontinu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori force of interest pada Cabang 01 dengan pemodelan kurva modern.</p>
  <h4>Kesalahan umum</h4><p>Mengira $f(t)$ dapat diperoleh langsung tanpa diferensiasi atau pemulusan dari kuotasi pasar diskret.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan integral antara spot kontinu $r(t)$ dan $f(t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa spot rate kontinu adalah rata-rata integral dari instantaneous forward rate dari $0$ hingga $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa spot rate kontinu adalah rata-rata integral dari instantaneous forward rate dari $0$ hingga $t$. [S3]</p>
  <h4>Poin bahasan</h4><p>Rata-rata integral $r(t) = \frac{1}{t}\int_0^t f(u)\,du$. Hubungan diferensial $f(t) = r(t) + t r'(t)$. Faktor diskonto $d(t) = \exp(-\int_0^t f(u)\,du)$. Interpretasi geometris luas di bawah kurva. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$f(t) = r(t) + t \frac{dr(t)}{dt}$ dan $r(t) = \frac{1}{t}\int_0^t f(u)\,du$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila diketahui $r(t)$, kalikan dengan $t$ lalu turunkan untuk memperoleh $f(t)$; sebaliknya, integralkan $f(u)$ dari $0$ hingga $t$ lalu bagi $t$. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $r(t) = 0,04 + 0,002 t$, maka $f(t) = (0,04 + 0,002 t) + t(0,002) = 0,04 + 0,004 t$, tepat dua kali lebih curam daripada $r(t)$. Latihan: Buktikan bahwa $f(t) > r(t)$ kapan pun $r'(t) > 0$.</p>
  <h4>Batas Cakupan</h4><p>Hubungan faktor 2 kemiringan hanya berlaku khusus untuk kurva spot linear.</p>
  <h4>Keterkaitan</h4><p>Memperjelas mengapa puncak kurva forward selalu terjadi sebelum puncak kurva spot pada kurva berpunuk.</p>
  <h4>Kesalahan umum</h4><p>Lupa suku $t r'(t)$ saat menurunkan $f(t)$ dari $r(t)$.</p>
  </details>
  <details>
  <summary><h3>C. Titik ekstrem kurva spot dan perpotongan kurva forward</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan syarat matematis bahwa kurva $f(t)$ memotong $r(t)$ tepat pada titik stasioner (puncak atau lembah) $r(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan syarat matematis bahwa kurva $f(t)$ memotong $r(t)$ tepat pada titik stasioner (puncak atau lembah) $r(t)$. [S3]</p>
  <h4>Poin bahasan</h4><p>Kondisi stasioner $r'(t^*) = 0$. Implikasi $f(t^*) = r(t^*)$. Perilaku $f(t) > r(t)$ sebelum puncak. Perilaku $f(t) \lt r(t)$ sesudah puncak. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$r'(t^*) = 0 \iff t^* r'(t^*) = 0 \iff f(t^*) = r(t^*)$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari akar persamaan $r'(t) = 0$ pada fungsi parametrik seperti Nelson-Siegel untuk mengetahui letak perpotongan kedua kurva. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $r(t) = 0,04 + 0,01 t - 0,001 t^2$, maka $r'(t)=0$ di $t^*=5$ tahun, tempat $r(5)=f(5)=6,5\%$. Latihan: Tentukan nilai $f(2)$ dan $f(8)$ untuk memverifikasi perubahan posisi relatif.</p>
  <h4>Batas Cakupan</h4><p>Titik belok (inflection point) kurva spot memiliki arti berbeda dari titik ekstremnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat inspeksi grafis wajib untuk model kurva parametrik Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Salah menyimpulkan perpotongan terjadi di titik maksimum $f(t)$ bukan $r(t)$.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas kurva forward terhadap gangguan data input</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan mengapa operator diferensiasi $f(t) = -(\ln d(t))'$ bertindak sebagai penguat derau (noise amplifier).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan mengapa operator diferensiasi $f(t) = -(\ln d(t))'$ bertindak sebagai penguat derau (noise amplifier). [S2]</p>
  <h4>Poin bahasan</h4><p>Masalah tidak sehat (ill-posedness) diferensiasi numerik. Penguatan osilasi frekuensi tinggi. Hubungan dengan kelengkungan $d(t)$. Pentingnya regularisasi pada spline. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika derau $\epsilon(t) = A \sin(\omega t)$ ditambahkan pada $\ln d(t)$, turunannya menjadi $-A \omega \cos(\omega t)$ yang membesar proporsional terhadap $\omega$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan plot $r(t)$ dan $f(t)$ dari data pasar mentah untuk melihat seberapa besar riak pada $f(t)$. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Riak halus sebesar 1 bps pada kurva spot dalam selang 3 bulan dapat menimbulkan lonjakan lebih dari 10 bps pada kurva forward sesaat. Latihan: Jelaskan alasan model Nelson-Siegel banyak dipilih bank sentral karena kehalusan $f(t)$.</p>
  <h4>Batas Cakupan</h4><p>Analisis gangguan bersifat kualitatif dan menjadi pengantar regularisasi smoothing spline Bab 10.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pentingnya kehalusan orde dua pada kurva forward.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan interpolasi polinomial derajat tinggi pada titik spot sehingga forward meledak di ujung tenor.</p>
  </details>
  <details>
  <summary><h3>E. Ekstraksi ekspektasi arah suku bunga jangka pendek dari $f(t)$</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menafsirkan bentuk awal $f(0) = r(0)$ dan kemiringan $f'(0)$ dalam membaca ekspektasi kebijakan moneter pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan bentuk awal $f(0) = r(0)$ dan kemiringan $f'(0)$ dalam membaca ekspektasi kebijakan moneter pasar. [S2]</p>
  <h4>Poin bahasan</h4><p>Suku bunga sesaat awal $f(0)$ (short rate). Kemiringan awal $f'(0)$. Asimtot jangka panjang $f(\infty)$. Pengaruh premi risiko. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\lim_{t \to 0^+} f(t) = r(0)$ dan $\lim_{t \to \infty} f(t) = \beta_0$ (pada model parametrik stabil). [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva $f(t)$ pasar saat ini dengan titik suku bunga kebijakan bank sentral guna menilai arah perubahan yang telah tercermin di harga. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika suku bunga kebijakan 5,0% sedangkan $f(0,5)=4,4\%$ dan $f(1,5)=3,8\%$, pasar memperhitungkan peluang penurunan suku bunga dalam 6-18 bulan (dengan catatan bebas premi risiko). Latihan: Diskusikan batas interpretasi ini akibat existence term premium.</p>
  <h4>Batas Cakupan</h4><p>Wajib memisahkan ekspektasi murni dari premi jangka (term premium) pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju teknik interpolasi praktis pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Membaca kurva forward secara mentah sebagai ramalan pasti kebijakan bank sentral.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Metode Interpolasi Kurva Imbal Hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan metode interpolasi diskret yang paling umum digunakan untuk mengisi tenor di antara titik-titik acuan pasar.</p>
  <details>
  <summary><h3>A. Interpolasi linear pada spot rate dan par rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun rumus interpolasi linear sederhana beserta kelemahannya pada lonjakan diskontinuitas kurva forward.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun rumus interpolasi linear sederhana beserta kelemahannya pada lonjakan diskontinuitas kurva forward. [S2]</p>
  <h4>Poin bahasan</h4><p>Rumus bobot linear $\alpha = \frac{t - t_1}{t_2 - t_1}$. Kemudahan komputasi dan interpretasi. Diskontinuitas turunan pertama di simpul (knot). Lonjakan tajam pada $f(t)$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$s(t) = (1 - \alpha) s(t_1) + \alpha s(t_2)$ dengan $\alpha = \frac{t - t_1}{t_2 - t_1}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hanya untuk taksiran cepat atau ketika jarak antar-simpul sangat rapat dan forward rate tidak menjadi keluaran utama. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antara $s_2=4,50\%$ dan $s_5=6,00\%$, interpolasi linear pada $t=3,5$ memberi $5,25\%$. Latihan: Hitung nilai $f(3,5)$ dari kemiringan garis tersebut dan periksa lompatan di $t=5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak direkomendasikan untuk penetapan harga derivatif atau hedging Key-Rate Duration.</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur dasar untuk dibandingkan dengan interpolasi log-linear dan kubik.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan garis lurus di ruang spot rate menghasilkan kurva forward yang juga lurus.</p>
  </details>
  <details>
  <summary><h3>B. Interpolasi log-linear pada faktor diskonto (piecewise constant forward)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa interpolasi linear pada $\ln d(t)$ menghasilkan suku bunga forward kontinu yang konstan di antara dua simpul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa interpolasi linear pada $\ln d(t)$ menghasilkan suku bunga forward kontinu yang konstan di antara dua simpul. [S2]</p>
  <h4>Poin bahasan</h4><p>Interpolasi $g(t) = \ln d(t)$. Eksponen $d(t) = d(t_1)^{1-\alpha} d(t_2)^{\alpha}$. Forward konstan lokal $f(t) = \frac{\ln d(t_1) - \ln d(t_2)}{t_2 - t_1}$. Kestabilan numerik dan jaminan bebas arbitrase. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$d(t) = d(t_1)^{\frac{t_2-t}{t_2-t_1}} \cdot d(t_2)^{\frac{t-t_1}{t_2-t_1}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung bobot eksponen $\alpha$ lalu kombinasikan kedua faktor diskonto tetangga secara geometris. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antara $d(2)=0.91573$ dan $d(3)=0.86137$, nilai $d(2,5) = \sqrt{0.91573 \times 0.86137} = 0.88814$. Latihan: Verifikasi bahwa forward kontinu di segmen $[2; 2,5]$ dan $[2,5; 3]$ bernilai sama.</p>
  <h4>Batas Cakupan</h4><p>Meskipun menjamin $f(t) \ge 0$ bila data monoton, kurva forward tetap berbentuk tangga (diskontinu).</p>
  <h4>Keterkaitan</h4><p>Menjadi metode default yang tangguh dalam banyak sistem manajemen risiko bank.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rata-rata aritmetika pada $d(t)$ alih-alih rata-rata geometris.</p>
  </details>
  <details>
  <summary><h3>C. Interpolasi cubic spline pada faktor diskonto dan spot rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan konstruksi polinomial derajat tiga sepotong-sepotong dengan syarat kelanjutan turunan pertama dan kedua ($c^2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konstruksi polinomial derajat tiga sepotong-sepotong dengan syarat kelanjutan turunan pertama dan kedua ($C^2$). [S2]</p>
  <h4>Poin bahasan</h4><p>Polinomial kubik $S_k(t) = a_k + b_k(t-t_k) + c_k(t-t_k)^2 + e_k(t-t_k)^3$. Syarat kontinu nilai, turunan 1, dan turunan 2 di tiap simpul. Kondisi batas natural ($S''(t_0) = S''(t_n) = 0$). Keunggulan kehalusan visual. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem tridiagonal untuk menentukan koefisien kelengkungan $c_k$ sehingga $S \in C^2[t_0, t_n]$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih syarat batas natural atau clamped lalu selesaikan sistem linear tridiagonal untuk seluruh segmen antar-tenor. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Cubic spline melalui 5 titik acuan menghasilkan kurva spot mulus dan kurva forward kontinu terdiferensialkan ($C^1$). Latihan: Bandingkan kelengkungan ujung panjang $t=20-30$ tahun dengan interpolasi linear.</p>
  <h4>Batas Cakupan</h4><p>Dapat menimbulkan overshoot/undershoot non-lokal jika satu titik data mengalami lonjakan ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan interpolasi sederhana dengan model B-spline dan smoothing spline pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan cubic spline pada himpunan titik berjarak tidak merata tanpa memeriksa kemungkinan forward negatif lokal.</p>
  </details>
  <details>
  <summary><h3>D. Monotone convex interpolation (Hagan-West) untuk kurva forward</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan metode interpolasi modern yang menjaga sifat positif, lokalitas, dan kehalusan kurva forward sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan metode interpolasi modern yang menjaga sifat positif, lokalitas, dan kehalusan kurva forward sekaligus. [S2]</p>
  <h4>Poin bahasan</h4><p>Kebutuhan sifat lokalitas (localness). Pemeliharaan monotonisitas. Forward kontinu tanpa ringing. Penerapan standar pada swap dan derivatif suku bunga. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Konstruksi fungsi forward kuadratik per segmen yang mempertahankan rata-rata integral sama tepat dengan forward diskret $\bar{f}_k$ antar-simpul. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dulu rata-rata forward kontinu tiap interval, estimasi nilai simpul dengan pembatas monotonisitas, lalu bangun polinomial lokal kuadratik. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila satu titik kuotasi di tenor 5 tahun bergeser $+10$ bps, perubahan kurva Hagan-West hanya merambat terbatas pada interval tetangga tanpa mengacaukan tenor 30 tahun. Latihan: Sebutkan 3 kriteria keunggulan monotone convex dibanding natural cubic spline.</p>
  <h4>Batas Cakupan</h4><p>Derivasi koefisien penuh bersifat panjang; fokus pada sifat struktural dan kriteria pemilihan.</p>
  <h4>Keterkaitan</h4><p>Memperkaya wawasan metode industri modern dalam buku.</p>
  <h4>Kesalahan umum</h4><p>Mengira natural cubic spline memiliki sifat lokalitas penuh.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria evaluasi dan matriks pemilihan metode interpolasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun kerangka pembandingan objektif berbasis empat kriteria: repricing, lokalitas, kehalusan forward, dan ketiadaan arbitrase.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kerangka pembandingan objektif berbasis empat kriteria: repricing, lokalitas, kehalusan forward, dan ketiadaan arbitrase. [S2]</p>
  <h4>Poin bahasan</h4><p>Ketepatan repricing pada titik acuan. Kestabilan terhadap guncangan lokal (hedge locality). Kehalusan $f(t)$. Pemeliharaan $d(t)$ monoton turun. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji lokalitas: geser satu titik simpul $s(t_k)$ sebesar $+1$ bps dan ukur $\max_{j \notin \{k-1, k, k+1\}} |\Delta f(t_j)|$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks perbandingan empat kriteria untuk memilih metode sesuai tujuan (misalnya pelaporan risiko vs. pricing derivatif). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk laporan KRD/hedging harian, lokalitas jauh lebih krusial daripada kehalusan visual belaka agar posisi 2 tahun tidak ikut bergeser saat tenor 10 tahun bergerak. Latihan: Tentukan metode terbaik untuk proyek akademik sederhana vs. sistem trading swap.</p>
  <h4>Batas Cakupan</h4><p>Tidak ada satu metode interpolasi yang secara mutlak unggul pada seluruh kriteria secara serentak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebelum beralih ke model parametrik global pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode interpolasi hanya berdasarkan keindahan grafik tanpa menguji dampak hedging lokal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Model Parametrik dan Spline: Nelson-Siegel, Svensson, dan Vasicek-Fong</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji model parametrik hemat-parameter yang menjadi standar bank sentral untuk memodelkan seluruh kurva imbal hasil dengan sedikit koefisien.</p>
  <details>
  <summary><h3>A. Model Nelson-Siegel (1987): bentuk fungsional dan interpretasi faktor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan struktur empat parameter $(\beta_0, \beta_1, \beta_2, \tau)$ untuk menghasilkan kurva forward dan spot yang mulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan struktur empat parameter $(\beta_0, \beta_1, \beta_2, \tau)$ untuk menghasilkan kurva forward dan spot yang mulus. [S2]</p>
  <h4>Poin bahasan</h4><p>Level jangka panjang $\beta_0 = \lim_{t\to\infty} f(t)$. Slope jangka pendek $\beta_1$ ($f(0) = \beta_0 + \beta_1$). Curvature/hump $\beta_2$. Parameter skala peluruhan $\tau > 0$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{NS}}(t) = \beta_0 + \beta_1 e^{-t/\tau} + \beta_2 \frac{t}{\tau} e^{-t/\tau}$, dan $r_{\text{NS}}(t) = \beta_0 + \beta_1 \frac{1 - e^{-t/\tau}}{t/\tau} + \beta_2 \left(\frac{1 - e^{-t/\tau}}{t/\tau} - e^{-t/\tau}\right)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan keempat parameter untuk mengevaluasi kurva spot pada seluruh tenor $t > 0$ secara analitik. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\beta_0=0,065$, $\beta_1=-0,025$, $\beta_2=0,010$, $\tau=2,0$, suku bunga awal $r(0)=4,0\%$ dan asimtot jangka panjang $6,5\%$. Latihan: Hitung nilai $r_{\text{NS}}(2)$ dan $f_{\text{NS}}(2)$ menggunakan parameter tersebut.</p>
  <h4>Batas Cakupan</h4><p>Untuk $\tau$ tetap, model bersifat linear dalam $(\beta_0, \beta_1, \beta_2)$; untuk $\tau$ bebas, perlu optimasi non-linear.</p>
  <h4>Keterkaitan</h4><p>Menjadi model acuan paling populer untuk bank sentral dan riset akademik.</p>
  <h4>Kesalahan umum</h4><p>Memilih $\tau \le 0$ atau mencampuradukkan tanda $\beta_1$ positif untuk kurva menanjak.</p>
  </details>
  <details>
  <summary><h3>B. Perluasan Nelson-Siegel-Svensson (NSS, 1994) dengan dua punuk</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menambahkan dua parameter $(\beta_3, \tau_2)$ untuk menangkap fleksibilitas kurva dengan bentuk s atau dua punuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan dua parameter $(\beta_3, \tau_2)$ untuk menangkap fleksibilitas kurva dengan bentuk S atau dua punuk. [S2]</p>
  <h4>Poin bahasan</h4><p>Suku punuk kedua $\beta_3 \frac{t}{\tau_2} e^{-t/\tau_2}$. Parameter skala terpisah $\tau_1, \tau_2 > 0$. Peningkatan kecocokan ujung panjang 20-30 tahun. Risiko kolinearitas saat $\tau_1 \approx \tau_2$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{\text{NSS}}(t) = \beta_0 + \beta_1 e^{-t/\tau_1} + \beta_2 \frac{t}{\tau_1} e^{-t/\tau_1} + \beta_3 \frac{t}{\tau_2} e^{-t/\tau_2}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan batasan pemisah $\tau_2 > \tau_1$ saat mengestimasi parameter agar kedua fungsi punuk tidak saling bertabrakan. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bank sentral Eropa (ECB) dan banyak otoritas statistik memublikasikan parameter harian kurva pemerintah memakai bentuk NSS enam parameter. Latihan: Jelaskan mengapa penambahan $(\beta_3, \tau_2)$ dapat menimbulkan estimasi parameter tidak stabil pada sampel obligasi sedikit.</p>
  <h4>Batas Cakupan</h4><p>Enam parameter tetap tidak dapat memaksa galat repricing nol mutlak pada setiap obligasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas jangkauan adaptasi model Nelson-Siegel pada Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan optimasi NSS tanpa batas bawah/atas parameter $\tau_1, \tau_2$.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi parameter dengan Weighted Nonlinear Least Squares</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan fungsi objektif optimasi harga obligasi menggunakan bobot invers durasi untuk mencegah bias tenor panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi objektif optimasi harga obligasi menggunakan bobot invers durasi untuk mencegah bias tenor panjang. [S2]</p>
  <h4>Poin bahasan</h4><p>Fungsi objektif $\min_{\theta} \sum w_i (P_i^{\text{model}}(\theta) - P_i^{\text{pasar}})^2$. Pilihan bobot $w_i = 1 / D_i^2$. Ekuivalensi aproksimasi terhadap minimasi galat yield. Regularisasi parameter. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\Delta P_i \approx -D_i P_i \Delta y_i$, memilih $w_i = \frac{1}{(D_i P_i)^2}$ membuat fungsi objektif harga mendekati minimasi kuadrat galat imbal hasil $\sum (\Delta y_i)^2$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan grid pencarian awal untuk $\tau$ lalu selesaikan $(\beta_0, \beta_1, \beta_2)$ secara OLS berulang (profile likelihood). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa pembobotan invers durasi, obligasi 30 tahun memiliki pergerakan harga per bps jauh lebih besar dari obligasi 1 tahun sehingga model cenderung mengorbankan kecocokan ujung pendek. Latihan: Hitung rasio bobot $w_1 / w_{10}$ jika $D_1=0,95$ dan $D_{10}=8,0$.</p>
  <h4>Batas Cakupan</h4><p>Minimasi kuadrat lokal pada fungsi non-linear dapat terjebak di minimum lokal.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori model parametrik dengan kalibrasi data pasar aktual.</p>
  <h4>Kesalahan umum</h4><p>Melakukan fit pada harga mentah tanpa pembobotan sehingga galat yield tenor pendek sangat besar.</p>
  </details>
  <details>
  <summary><h3>D. Pendekatan spline fungsi diskonto (McCulloch & Vasicek-Fong)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan estimasi fungsi faktor diskonto $d(t)$ sebagai kombinasi linear fungsi basis spline eksponensial atau kubik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan estimasi fungsi faktor diskonto $d(t)$ sebagai kombinasi linear fungsi basis spline eksponensial atau kubik. [S2]</p>
  <h4>Poin bahasan</h4><p>Fungsi basis $d(t) = 1 + \sum_{j=1}^K \alpha_j \phi_j(t)$. Linearitas penuh terhadap koefisien $\alpha_j$. Transformasi waktu eksponensial Vasicek-Fong. Solusi OLS tertutup. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{P} - \mathbf{C}\mathbf{1} = (\mathbf{C}\mathbf{\Phi})\boldsymbol{\alpha} \implies \hat{\boldsymbol{\alpha}} = (\mathbf{X}^T\mathbf{W}\mathbf{X})^{-1}\mathbf{X}^T\mathbf{W}\mathbf{y}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan titik simpul (knots) sesuai kepadatan data obligasi, bangun matriks basis $\mathbf{\Phi}$, lalu hitung $\hat{\boldsymbol{\alpha}}$ dengan regresi linear. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penambahan simpul yang lebih rapat pada tenor 0-5 tahun dan lebih jarang pada 10-30 tahun mengikuti distribusi alami likuiditas obligasi pemerintah. Latihan: Tunjukkan mengapa $d(0) = 1$ otomatis terpenuhi bila $\phi_j(0) = 0$.</p>
  <h4>Batas Cakupan</h4><p>Tanpa penalti kelengkungan, terlalu banyak simpul menyebabkan kurva forward berosilasi.</p>
  <h4>Keterkaitan</h4><p>Memberi alternatif linear yang tangguh terhadap model non-linear Nelson-Siegel.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan simpul pada segmen tenor yang tidak memiliki obligasi sama sekali.</p>
  </details>
  <details>
  <summary><h3>E. Smoothing spline dengan penalti kelengkungan (Fisher-Nychka-Zervos)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyeimbangkan kesesuaian harga terhadap kehalusan kurva forward menggunakan parameter penalti $\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyeimbangkan kesesuaian harga terhadap kehalusan kurva forward menggunakan parameter penalti $\lambda$. [S2]</p>
  <h4>Poin bahasan</h4><p>Fungsi objektif $\sum w_i (P_i - \hat{P}_i)^2 + \lambda \int_0^T [f''(t)]^2\,dt$. Peran hyperparameter $\lambda \ge 0$. Pemilihan $\lambda$ melalui Generalized Cross-Validation (GCV). Trade-off bias vs. varians. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Saat $\lambda \to 0$ kurva mengikuti data secara ketat (berisiko zigzag); saat $\lambda \to \infty$ kurva mendekati garis lurus (halus namun berbias). [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji beberapa nilai $\lambda$ secara logaritmik dan pilih nilai yang meminimalkan galat validasi silang di luar sampel. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem bank sentral mempublikasikan kurva yield harian mulus dengan penalti kekasaran tinggi sehingga grafik forward tetap rapi walau data obligasi tenor panjang jarang. Latihan: Jelaskan dampak peningkatan $\lambda$ terhadap residu harga dan varians forward.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan $\lambda$ memerlukan sampel obligasi cukup banyak (umumnya $\gt 20$ seri).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 mengenai metode estimasi modern sebelum masuk ke teori ekonomi kurva di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\lambda=0$ pada data berderau sehingga forward meledak di sekitar jatuh tempo berdekatan.</p>
  </details>
  <details>
  <summary><h3>F. Diagnostik kecocokan model: RMSE harga vs. RMSE yield dan uji autokorelasi residu</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan ukuran evaluasi kuantitatif setelah kalibrasi kurva parametrik atau spline agar bebas bias sistematis antar-segmen tenor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan ukuran evaluasi kuantitatif setelah kalibrasi kurva parametrik atau spline agar bebas bias sistematis antar-segmen tenor. [S2]</p>
  <h4>Poin bahasan</h4><p>RMSE dalam satuan basis poin yield. Max absolute error. Pola tanda residu berurutan (runs test). Over-fitting vs. under-fitting. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{RMSE}_y = \sqrt{\frac{1}{N}\sum_{i=1}^N (\hat{y}_i - y_i)^2}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot residu $e_i = \hat{y}_i - y_i$ terhadap tenor $t_i$; pastikan tidak ada pola melengkung sistematis yang menandakan kurangnya fleksibilitas model. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila seluruh obligasi tenor 3-7 tahun memiliki residu positif sementara tenor 10-20 tahun negatif, kurva mungkin memerlukan tambahan suku punuk Svensson. Latihan: Bedakan makna residu acak $\pm 2$ bps dengan residu sistematis $+8$ bps.</p>
  <h4>Batas Cakupan</h4><p>Ambang kelayakan RMSE bergantung pada likuiditas instrumen dan lebar spread bid-ask pasar.</p>
  <h4>Keterkaitan</h4><p>Melengkapi proses estimasi Bab 10 sebelum memasuki teori ekonomi kurva pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Hanya melaporkan satu angka RMSE total tanpa memeriksa pola residu per segmen tenor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Teori Ekonomi Struktur Jangka Suku Bunga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas teori klasik dan modern yang menjelaskan mengapa kurva imbal hasil memiliki kemiringan dan bentuk tertentu.</p>
  <details>
  <summary><h3>A. Pure Expectations Theory (Teori Ekspektasi Murni)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan hipotesis bahwa suku bunga forward saat ini sama tepat dengan ekspektasi suku bunga spot masa depan tanpa premi risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hipotesis bahwa suku bunga forward saat ini sama tepat dengan ekspektasi suku bunga spot masa depan tanpa premi risiko. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Hipotesis netral risiko $f(t_1, t_2) = \mathbb{E}_0[s(t_1, t_2)]$. Implikasi kurva menanjak: pasar memperkirakan kenaikan suku bunga. Implikasi kurva terbalik: pasar memperkirakan penurunan suku bunga. Kesamaan ekspektasi return holding period. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$(1 + s_2)^2 = (1 + s_1)(1 + \mathbb{E}_0[s_{1,2}])$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan forward rate hasil bootstrapping untuk membaca ramalan implisit suku bunga masa depan di bawah asumsi ekspektasi murni. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $s_1=4,0\%$ dan $s_2=4,5\%$, teori ini menafsirkan pasar berharap suku bunga 1 tahun pada tahun depan tepat $5,0024\%$. Latihan: Evaluasi konsistensi asumsi ini terhadap fakta bahwa kurva imbal hasil paling sering menanjak secara historis.</p>
  <h4>Batas Cakupan</h4><p>Secara empiris gagal menjelaskan rata-rata kemiringan positif jangka panjang (bias premi risiko).</p>
  <h4>Keterkaitan</h4><p>Menjadi titik tolak pembanding bagi teori Liquidity Preference pada Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengira kenaikan kurva spot selalu membuktikan bank sentral pasti akan menaikkan suku bunga.</p>
  </details>
  <details>
  <summary><h3>B. Liquidity Preference Theory dan konsep term premium</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan premi likuiditas positif $l_t > 0$ yang diminta investor untuk menahan obligasi jangka panjang yang lebih berisiko harga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan premi likuiditas positif $L_t > 0$ yang diminta investor untuk menahan obligasi jangka panjang yang lebih berisiko harga. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Term premium $L_t$ meningkat menurut tenor $t$. Hubungan $f(t_1, t_2) = \mathbb{E}_0[s(t_1, t_2)] + L_{t_1, t_2}$. Mengapa kurva normal tetap menanjak walau ekspektasi suku bunga datar. Risiko durasi dan preferensi likuiditas investor. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$s_n \approx \frac{1}{n}\sum_{k=0}^{n-1} \mathbb{E}_0[s_{k,k+1}] + \text{TP}_n$, dengan $\text{TP}_n > 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan komponen kemiringan menjadi dua bagian: ekspektasi arah kebijakan suku bunga dan premi risiko tenor. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ekspektasi suku bunga datar pada 4,0% tetapi investor menuntut term premium +100 bps pada obligasi 10 tahun, maka kurva tetap tampak menanjak normal ($s_{10}=5,0\%$). Latihan: Jelaskan bagaimana kurva terbalik tetap mungkin muncul meski $\text{TP}_n > 0$.</p>
  <h4>Batas Cakupan</h4><p>Term premium tidak teramati langsung dan dapat berubah tanda (menjadi negatif) saat obligasi menjadi lindung nilai deflasi.</p>
  <h4>Keterkaitan</h4><p>Memperbaiki keterbatasan teori ekspektasi murni secara realistis.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan term premium selalu bernilai konstan sepanjang siklus ekonomi.</p>
  </details>
  <details>
  <summary><h3>C. Market Segmentation dan Preferred Habitat Theory</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan peran kendala institusional (dana pensiun, bank, asuransi) dalam membentuk permintaan lokal pada segmen tenor tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan peran kendala institusional (dana pensiun, bank, asuransi) dalam membentuk permintaan lokal pada segmen tenor tertentu. [S2]</p>
  <h4>Poin bahasan</h4><p>Habitat alami investor (misalnya asuransi jiwa pada tenor 20-30 th). Segmentasi pasar ketat vs. perpindahan bersyarat premi. Dampak pasokan lelang utang pemerintah per tenor. Program pembelian aset bank sentral (QE). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan pasokan obligasi pada tenor tertentu menggeser premi lokal $L_t$ tanpa perlu mengubah ekspektasi suku bunga jangka pendek. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi siapa pembeli dominan di segmen pendek (pasar uang), menengah (bank), dan panjang (pensiun/asuransi) saat menganalisis anomali bentuk kurva. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Permintaan struktural kuat dari dana pensiun untuk mencocokkan liabilitas panjang dapat menekan yield 30 tahun di bawah yield 20 tahun sehingga membentuk punuk. Latihan: Analisis dampak kebijakan quantitative easing (QE) tenor panjang terhadap term premium.</p>
  <h4>Batas Cakupan</h4><p>Teori ini bersifat struktural-kualitatif; kuantifikasi membutuhkan model penawaran-permintaan obligasi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sudut pandang makro-institusional setelah Bab 11A-11B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran arbitrase lintas-tenor ketika mengklaim pasar sepenuhnya terpisah.</p>
  </details>
  <details>
  <summary><h3>D. Dekomposisi ekspektasi vs. term premium dalam praktik bank sentral</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengulas prinsip kerja model seperti acm (adrian-crump-moench) dalam memisahkan ekspektasi jalur kebijakan dari premi risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengulas prinsip kerja model seperti ACM (Adrian-Crump-Moench) dalam memisahkan ekspektasi jalur kebijakan dari premi risiko. [S2]</p>
  <h4>Poin bahasan</h4><p>Suku bunga netral jangka panjang ($r^*$). Ekspektasi jalur kebijakan moneter. Estimasi term premium $\text{TP}_{10y}$. Keterbatasan ketidakpastian model. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$y_{10y} = \overline{\mathbb{E}[r_{10y}]} + \text{TP}_{10y}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan yield 10 tahun pada dua periode: apakah didorong oleh revisi ekspektasi suku bunga atau perubahan selera risiko pasar (term premium). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kenaikan yield 10 tahun sebesar +50 bps saat ekspektasi suku bunga tidak berubah menunjukkan lonjakan term premium akibat tekanan fiskal atau ketidakpastian inflasi. Latihan: Diskusikan implikasi perbedaan kedua pendorong tersebut bagi strategi obligasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan estimasi ekonometrika affine term structure penuh; fokus pada interpretasi.</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori buku teks dengan analisis makroekonomi modern.</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan angka estimasi term premium satu model sebagai kebenaran pasti tanpa rentang ketidakpastian.</p>
  </details>
  <details>
  <summary><h3>E. Uji empiris klasik: kegagalan hipotesis ekspektasi (Campbell-Shiller)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan inti paradoks empiris mengapa kemiringan kurva kerap gagal memprediksi arah kenaikan suku bunga pendek secara tepat satu-ke-satu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan inti paradoks empiris mengapa kemiringan kurva kerap gagal memprediksi arah kenaikan suku bunga pendek secara tepat satu-ke-satu. [S2]</p>
  <h4>Poin bahasan</h4><p>Regresi Campbell-Shiller. Koefisien teoretis $\beta = 1$ vs. temuan empiris $\beta \lt 0$ atau jauh dari 1. Variasi premi risiko menurut waktu (time-varying risk premia). Implikasi bagi strategi carry trade. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$s_{1,2}(t+1) - s_1(t) = \alpha + \beta (f(t; 1,2) - s_1(t)) + \epsilon_{t+1}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tafsirkan arti $\beta \lt 1$: saat kurva menanjak tajam, investor obligasi jangka panjang rata-rata tetap memperoleh imbal hasil lebih tinggi dari pasar uang. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\beta = 0$, suku bunga pendek ke depan tidak bergerak sesuai forward rate sehingga strategi riding the yield curve menjadi menguntungkan secara rata-rata. Latihan: Hubungkan temuan ini langsung dengan motivasi Bab 12.</p>
  <h4>Batas Cakupan</h4><p>Hasil regresi dipengaruhi periode sampel dan rezim inflasi/kebijakan moneter.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dengan jembatan langsung menuju strategi kurva imbal hasil pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan teori ekspektasi murni tanpa uji empiris saat merancang strategi investasi aktif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Carry, Roll-Down, dan Riding the Yield Curve</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi sumber imbal hasil tambahan dari bentuk kurva yang menanjak pada kondisi kurva tidak berubah (unchanged curve).</p>
  <details>
  <summary><h3>A. Dekomposisi return total obligasi pada horizon pendek</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memecah total return pemegangan obligasi menjadi komponen carry, roll-down, pergeseran kurva, dan konveksitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memecah total return pemegangan obligasi menjadi komponen carry, roll-down, pergeseran kurva, dan konveksitas. [S2]</p>
  <h4>Poin bahasan</h4><p>Carry (imbal hasil kupon/pendanaan). Roll-down return (penurunan yield seiring berkurangnya sisa tenor). Price return dari perubahan level kurva. Konveksitas orde kedua. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{total}} \approx \text{Carry} + \text{Roll-down} - D_{\text{mod}} \Delta y + \frac{1}{2} C_{\text{mod}} (\Delta y)^2$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiap komponen secara terpisah pada horizon 3, 6, atau 12 bulan untuk memahami pendorong utama return ekspektasian. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva menanjak curam, obligasi 5 tahun dapat menghasilkan return di atas kuponnya walau kurva tidak bergerak sama sekali karena efek roll-down menuju tenor 4 tahun. Latihan: Urutkan keempat komponen dari yang paling pasti hingga paling tidak pasti.</p>
  <h4>Batas Cakupan</h4><p>Asumsi dasar roll-down mengandaikan bentuk kurva tetap statis selama horizon pemegangan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kurva Bab 1-11 dengan aplikasi manajemen portofolio aktif.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan yield to maturity dengan total return tahunan yang pasti diterima saat dijual sebelum jatuh tempo.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan eksak roll-down return pada kurva spot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung return tahunan yang dihasilkan ketika obligasi zero-coupon atau kupon berpindah menyusuri kurva spot ke tenor lebih pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung return tahunan yang dihasilkan ketika obligasi zero-coupon atau kupon berpindah menyusuri kurva spot ke tenor lebih pendek. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Harga awal $P_0(T)$ pada $s(T)$. Harga akhir setelah $\Delta t$ pada $s(T - \Delta t)$. Perbandingan terhadap suku bunga bebas risiko jangka pendek. Titik kemiringan maksimum kurva. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk zero-coupon selama 1 tahun pada kurva statis: $R_{\text{roll}} = \frac{(1+s_T)^T}{(1+s_{T-1})^{T-1}} - 1 = f(T-1, T)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $f(T-1, T)$ dengan suku bunga 1 tahun $s_1$ untuk membuktikan kapan roll-down memberi kelebihan return di atas pasar uang. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva acuan kita, membeli zero-coupon 5 tahun dan menjualnya setelah 1 tahun (sebagai obligasi 4 tahun pada $s_4=5,60\%$) memberi return tepat $f(4,5) = 7.6152\%$, lebih tinggi 362 bps dari $s_1=4,00\%$. Latihan: Hitung return serupa untuk membeli 3 tahun dan menjual di tahun ke-2.</p>
  <h4>Batas Cakupan</h4><p>Kelebihan return sebesar $f(T-1,T) - s_1$ baru terwujud jika kurva tidak naik tajam.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali hubungan fundamental antara forward rate dan keuntungan kurva statis.</p>
  <h4>Kesalahan umum</h4><p>Mengira roll-down selalu gratis tanpa risiko kerugian modal bila suku bunga naik.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi cepat roll-down memakai durasi modifikasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengestimasi return roll-down sebagai hasil kali durasi modifikasi dengan perubahan yield di sepanjang kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengestimasi return roll-down sebagai hasil kali durasi modifikasi dengan perubahan yield di sepanjang kurva. [S2]</p>
  <h4>Poin bahasan</h4><p>Kemiringan lokal $\Delta s_{\text{roll}} = s(T - h) - s(T)$. Durasi modifikasi $D_{\text{mod}}$. Carry = $y - r_{\text{funding}}$ (jika didanai repo). Satuan bps dan persen. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{roll-down}} \approx -D_{\text{mod}} \cdot [s(T - h) - s(T)]$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan penurunan yield ketika tenor berkurang sebesar $h$ (misal 1 tahun), lalu kalikan dengan durasi modifikasi obligasi. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 5 tahun ($D_{\text{mod}}=4,3$) pada kurva dengan $s_5=6,00\%$ dan $s_4=5,60\%$ menikmati roll-down sekitar $-4,3 \times (-0,40\%) = +1,72\%$. Latihan: Bandingkan aproksimasi tersebut dengan selisih harga eksak obligasi 5 th kupon par.</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat bila kelengkungan (konveksitas) kurva sangat tajam di antara $T-h$ dan $T$.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat taksiran mental cepat bagi pengelola portofolio pendapatan tetap.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda positif/negatif sehingga menganggap kurva menanjak memberi roll-down negatif.</p>
  </details>
  <details>
  <summary><h3>D. Breakeven yield shift: seberapa besar yield boleh naik sebelum rugi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung batas kenaikan suku bunga yang persis menghapus seluruh keunggulan carry dan roll-down pada suatu tenor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung batas kenaikan suku bunga yang persis menghapus seluruh keunggulan carry dan roll-down pada suatu tenor. [S2]</p>
  <h4>Poin bahasan</h4><p>Rasio $\text{BE} = \frac{\text{Carry} + \text{Roll-down}}{D_{\text{mod}}}$. Pengukuran bantalan risiko (margin of safety). Perbandingan efisiensi antar-tenor. Interpretasi dalam basis poin. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta y_{\text{BE}} = \frac{\text{Carry} + \text{Roll-down}}{D_{\text{mod}}}$ (pada aproksimasi linear). [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio bantalan bps untuk tenor 2, 5, dan 10 tahun untuk menentukan segmen kurva mana yang paling tahan terhadap kenaikan suku bunga. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tenor 5 tahun memiliki carry+roll-down 3,2% dan $D_{\text{mod}}=4,3$, breakeven kenaikan yield adalah $3,2\% / 4,3 \approx 74$ bps. Latihan: Bandingkan nilai breakeven tenor 2 tahun vs. 10 tahun pada satu kurva yang sama.</p>
  <h4>Batas Cakupan</h4><p>Breakeven mengasumsikan pergeseran paralel pada titik jatuh tempo tersebut.</p>
  <h4>Keterkaitan</h4><p>Membantu menentukan titik optimal dalam strategi alokasi kurva.</p>
  <h4>Kesalahan umum</h4><p>Memilih tenor hanya berdasarkan carry tertinggi tanpa memeriksa breakeven terhadap durasinya.</p>
  </details>
  <details>
  <summary><h3>E. Analisis risiko strategi riding the yield curve</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi skenario kapan strategi membeli obligasi lebih panjang dari horizon investasi justru berkinerja lebih buruk daripada t-bill.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi skenario kapan strategi membeli obligasi lebih panjang dari horizon investasi justru berkinerja lebih buruk daripada T-Bill. [S2]</p>
  <h4>Poin bahasan</h4><p>Skenario realisasi suku bunga melebihi forward rate. Kenaikan paralel mendadak. Biaya transaksi masuk-keluar (bid-ask spread). Kesesuaian dengan toleransi risiko investor. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi riding menang jika dan hanya jika suku bunga spot terealisasi di masa depan $s_{\text{real}}(T-h) \lt f_{\text{impl}}(h, T)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji strategi pada tiga skenario masa depan: kurva tetap, kurva naik sebesar setengah forward (partial convergence), dan kurva naik sesuai forward penuh. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada horizon 1 tahun, jika suku bunga 4 tahun nanti naik melebihi nilai forward implisitnya, total return obligasi 5 tahun jatuh di bawah $s_1=4,00\%$. Latihan: Hitung skenario kenaikan yield 1 tahun ke depan yang menghasilkan rugi absolut (return negatif).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kendala likuiditas darurat jika obligasi terpaksa dijual di saat krisis.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum mendalami par forward dan aplikasi swap pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap strategi riding the yield curve sebagai arbitrase bebas risiko.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Forward Par Yield dan Analisis Swap Rate</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan suku bunga forward par (forward swap rate) yang menjadi acuan transaksi Interest Rate Swap masa depan.</p>
  <details>
  <summary><h3>A. Definisi dan rumus forward swap rate (forward-starting swap)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan tingkat bunga tetap yang membuat nilai awal sebuah swap mulai pada $t_1$ dan berakhir pada $t_2$ tepat bernilai nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tingkat bunga tetap yang membuat nilai awal sebuah swap mulai pada $t_1$ dan berakhir pada $t_2$ tepat bernilai nol. [S2]</p>
  <h4>Poin bahasan</h4><p>Forward-starting swap $(t_1, t_2)$. Faktor anuitas forward $A(t_1, t_2) = \sum_{k} \alpha_k d(t_k)$. Selisih faktor diskonto $d(t_1) - d(t_2)$. Notasi $S(t_1, t_2)$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$S(t_1, t_2) = \frac{d(t_1) - d(t_2)}{A(t_1, t_2)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil selisih faktor diskonto pada tanggal mulai dan akhir swap, lalu bagi dengan jumlah faktor anuitas seluruh pembayaran fixed leg. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Forward swap 2y3y tahunan pada kurva acuan kita memiliki $d(2)-d(5)=0.16847$ dan $A(2,5)=2.41280$, sehingga $S(2,5) = 6.9824\%$. Latihan: Hitung forward swap rate 1y2y.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kerangka single-curve klasik; penyesuaian multi-curve dibahas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 (par swap) dengan Bab 7 (forward rate).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan forward swap rate $S(2,5)$ dengan zero-coupon forward $f(2,5)$.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan numerik forward par rate vs. zero-coupon forward rate</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan penyebab selisih kecil tetapi sistematis antara $s(t_1, t_2)$ dan $f(t_1, t_2)$ pada kurva tidak datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyebab selisih kecil tetapi sistematis antara $S(t_1, t_2)$ dan $f(t_1, t_2)$ pada kurva tidak datar. [S2]</p>
  <h4>Poin bahasan</h4><p>Efek kupon antara dalam forward swap. Kurva menanjak: $S(t_1, t_2) \lt f(t_1, t_2)$. Kurva datar: keduanya identik. Sensitivitas terhadap lebar tenor $(t_2 - t_1)$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Forward swap rate $S(t_1, t_2)$ merupakan rata-rata tertimbang dari seluruh forward 1-periode di antara $t_1$ dan $t_2$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua angka pada interval 2y3y dan 5y5y untuk melihat pengaruh lebar rentang swap. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva acuan kita, forward swap 2y3y (6.9824%) sedikit lebih rendah dibanding zero-coupon forward 2y3y (7.0119%). Latihan: Hitung selisihnya dalam basis poin.</p>
  <h4>Batas Cakupan</h4><p>Untuk periode satu kupon saja, forward par rate dan forward sederhana identik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan input ketika membandingkan kuotasi dealer swap dengan tabel zero-coupon.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai $f(5,10)$ langsung sebagai harga wajar forward swap 5y5y.</p>
  </details>
  <details>
  <summary><h3>C. Valuasi mark-to-market swap yang sedang berjalan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung nilai wajar swap berjalan sebagai selisih antara forward swap rate pasar terkini dan tarif tetap kontrak awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai wajar swap berjalan sebagai selisih antara forward swap rate pasar terkini dan tarif tetap kontrak awal. [S2]</p>
  <h4>Poin bahasan</h4><p>Tarif tetap kontrak $K$. Forward swap rate pasar saat ini $S(t_1, t_2)$. Nominal kontrak $N$. Pihak penerima tetap (receiver) vs. pembayar tetap (payer). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$V_{\text{receiver}} = N \cdot A(t_1, t_2) \cdot (K - S(t_1, t_2))$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih suku bunga kontrak terhadap pasar, kalikan dengan faktor anuitas sisa pembayaran dan nilai nominal. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Receiver swap nominal Rp100 miliar bertarif tetap $K=6,50\%$ dengan sisa 3 tahun tahunan ($A=2,50$) saat par rate pasar $6,00\%$ bernilai $+\text{Rp1,25 miliar}$. Latihan: Hitung nilai bagi pihak payer swap.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup penyesuaian risiko kredit rekanan (CVA/DVA).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kegunaan praktis langsung faktor anuitas dan par forward rate.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tenor sisa tanpa mendiskonto arus kas selisih kupon melalui $A(t_1, t_2)$.</p>
  </details>
  <details>
  <summary><h3>D. Penggunaan kurva par forward untuk menilai spread 2s10s dan 5s30s</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memanfaatkan indikator forward slope untuk mengisolasi ekspektasi bentuk kurva masa depan bebas efek ujung pendek saat ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan indikator forward slope untuk mengisolasi ekspektasi bentuk kurva masa depan bebas efek ujung pendek saat ini. [S2]</p>
  <h4>Poin bahasan</h4><p>Spot spread $2s10s = c_{\text{par}}(10) - c_{\text{par}}(2)$. Forward spread $1\text{y}2\text{y}-1\text{y}10\text{y}$. Aplikasi kurva steepener dan flattener. Pengaruh konveksitas kurva. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Forward spread mengukur kemiringan yang dikunci pasar untuk tanggal mulai $t_1 > 0$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kemiringan spot saat ini dengan kemiringan forward 1 tahun ke depan untuk mengetahui apakah pasar memperkirakan kurva akan menanjak atau mendatar. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $2s10s$ spot bernilai $+40$ bps namun forward 1y $2s10s$ hanya $+10$ bps, harga pasar telah memperhitungkan pendataran (flattening) kurva sebesar 30 bps. Latihan: Rancang penjelasan kualitatif untuk perdagangan curve flattener.</p>
  <h4>Batas Cakupan</h4><p>Perlu menyesuaikan bobot DV01 kedua kaki agar posisi slope netral terhadap pergeseran paralel.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembacaan kurva dengan strategi perdagangan suku bunga institusional.</p>
  <h4>Kesalahan umum</h4><p>Membaca selisih spot slope tanpa mengecek berapa besar perubahan yang sudah ter-price-in di forward.</p>
  </details>
  <details>
  <summary><h3>E. Kaitan forward par rate dengan harga swaption dan obligasi berjangka</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memberi gambaran singkat bagaimana $s(t_1, t_2)$ berfungsi sebagai harga aset acuan (underlying) bagi opsi swap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memberi gambaran singkat bagaimana $S(t_1, t_2)$ berfungsi sebagai harga aset acuan (underlying) bagi opsi swap. [S2]</p>
  <h4>Poin bahasan</h4><p>Forward swap rate sebagai underlying. Konsep annuity measure. Penggunaan dalam model Black-76. Kesetaraan dengan obligasi forward. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Payoff receiver swaption saat kedaluwarsa $t_1$: $N \cdot A(t_1, t_2) \cdot \max(K - S(t_1, t_2), 0)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami bahwa untuk memprice opsi suku bunga, kurva bebas arbitrase menghasilkan nilai forward $S(t_1, t_2)$ sebagai nilai ekspektasi netral risiko di bawah annuity measure. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Receiver swaption 2y3y memberi hak masuk ke swap 3 tahun bertarif $K$ dua tahun dari sekarang bila $S(2,5) \lt K$. Latihan: Identifikasi peran $A(2,5)$ dalam rumus nilai payoff tersebut.</p>
  <h4>Batas Cakupan</h4><p>Model penentuan harga opsi dan volatilitas (Black/Bachelier) berada di luar cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan konseptual ke Cabang 06 (Instrumen Derivatif).</p>
  <h4>Kesalahan umum</h4><p>Menyangka nilai ekspektasi forward swap rate bebas menggunakan faktor diskonto tunggal $d(t_1)$ saja.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kurva Kredit, Z-Spread, dan Spread Tenor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas analisis kurva dari obligasi pemerintah bebas risiko menuju kurva imbal hasil obligasi korporasi dan spread kredit.</p>
  <details>
  <summary><h3>A. Konsep spread nominal (I-spread) vs. G-spread</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan pengukuran premi risiko kredit berdasarkan tolok ukur pemerintah (g-spread) dan tolok ukur swap (i-spread).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengukuran premi risiko kredit berdasarkan tolok ukur pemerintah (G-spread) dan tolok ukur swap (I-spread). [S2]</p>
  <h4>Poin bahasan</h4><p>G-spread: selisih YTM obligasi terhadap Treasury interpolasi. I-spread: selisih YTM terhadap swap par rate. Keterbatasan pengukuran berbasis satu titik YTM. Pengaruh perbedaan kupon. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$G\text{-spread} = y_{\text{corp}} - y_{\text{gov}}(T)$, dan $I\text{-spread} = y_{\text{corp}} - R_{\text{swap}}(T)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Interpolasi yield acuan pada sisa jatuh tempo tepat sama dengan obligasi korporasi, lalu kurangkan dari YTM obligasi korporasi. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika obligasi korporasi 4 tahun memiliki YTM 7,20% dan yield pemerintah interpolasi 4 tahun 5,54%, maka G-spread = 166 bps. Latihan: Sebutkan kapan I-spread lebih disukai daripada G-spread oleh bank.</p>
  <h4>Batas Cakupan</h4><p>Spread berbasis YTM mengabaikan bentuk kurva acuan untuk kupon-kupon awal.</p>
  <h4>Keterkaitan</h4><p>Memperkenalkan ukuran spread paling sederhana sebelum Z-spread pada Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan YTM obligasi korporasi 4,3 tahun langsung dengan obligasi pemerintah 5 tahun tanpa interpolasi.</p>
  </details>
  <details>
  <summary><h3>B. Definisi dan perhitungan Zero-Volatility Spread (Z-spread)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan z-spread sebagai pergeseran paralel konstan yang ditambahkan ke seluruh titik kurva spot bebas risiko agar tepat memulihkan harga obligasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan Z-spread sebagai pergeseran paralel konstan yang ditambahkan ke seluruh titik kurva spot bebas risiko agar tepat memulihkan harga obligasi. [S2]</p>
  <h4>Poin bahasan</h4><p>Pergeseran konstan $Z$ di seluruh tenor $t_k$. Pemanfaatan penuh kurva spot $s_{t_k}$. Eliminasi efek kupon dan bentuk kurva. Pencarian nilai numerik (root-finding). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{corp}} = \sum_{k=1}^n CF_k (1 + s_{t_k} + Z)^{-t_k}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode bisection atau Newton-Raphson pada variabel $Z$ hingga nilai sekarang sisi kanan sama persis dengan harga pasar kotor obligasi korporasi. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva datar, Z-spread tepat sama dengan G-spread; pada kurva menanjak tajam dengan obligasi berkupon tinggi, Z-spread dapat berbeda beberapa bps dari G-spread. Latihan: Verifikasi tanda selisih $Z - G$ pada obligasi amortisasi tenor pendek.</p>
  <h4>Batas Cakupan</h4><p>Z-spread tetap tidak memperhitungkan nilai opsi tertanam (untuk callable gunakan OAS).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan aplikasi langsung kurva spot hasil bootstrapping dalam analisis kredit.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan YTM pemerintah sebagai pengganti vektor $s_{t_k}$ dalam persamaan Z-spread.</p>
  </details>
  <details>
  <summary><h3>C. Kurva par dan spot menurut peringkat kredit (AAA, AA, A, BBB)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun struktur jangka suku bunga bertingkat berdasarkan kelas risiko gagal bayar penerbit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun struktur jangka suku bunga bertingkat berdasarkan kelas risiko gagal bayar penerbit. [S2]</p>
  <h4>Poin bahasan</h4><p>Spread kredit yang cenderung menanjak menurut tenor. Kurva spread terbalik pada obligasi tertekan (distressed). Hierarki peringkat risiko. Likuiditas pasar korporasi. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$s_{\text{rating}}(t) = s_{\text{gov}}(t) + \text{cs}_{\text{rating}}(t)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan estimasi kurva terpisah per peringkat dengan jumlah seri memadai; hindari bootstrapping mentah pada sampel tipis. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pasar normal, spread AAA 5 tahun mungkin +50 bps sedangkan BBB 5 tahun +160 bps, dengan selisih (credit curve steepness) makin lebar pada tenor 10 tahun. Latihan: Jelaskan mengapa obligasi berperingkat sangat rendah bisa memiliki kurva spread terbalik.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan probabilitas gagal bayar (hazard rate/PD) dan recovery rate berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Memperluas pemahaman kurva dari instrumen tunggal menuju seluruh spektrum pendapatan tetap.</p>
  <h4>Kesalahan umum</h4><p>Mencampur obligasi berperingkat berbeda dan bersektor berbeda ke dalam satu kurva spot kredit tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Option-Adjusted Spread (OAS) vs. Z-spread</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara konseptual hubungan antara z-spread, nilai opsi tertanam, dan oas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual hubungan antara Z-spread, nilai opsi tertanam, dan OAS. [S2]</p>
  <h4>Poin bahasan</h4><p>Z-spread = OAS + biaya opsi (pada obligasi callable). Hubungan pada obligasi putable: Z-spread = OAS - nilai put. Ketergantungan OAS pada asumsi volatilitas suku bunga. Penggunaan OAS untuk perbandingan lintas instrumen. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{OAS} \approx Z\text{-spread} - \text{Option Cost}$ (untuk callable). [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai Z-spread obligasi lurus dan obligasi callable dari penerbit yang sama untuk memperkirakan besaran nilai opsi yang tertanam. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika obligasi callable memiliki Z-spread 180 bps dan biaya opsi call sebesar 45 bps, maka OAS murninya hanya 135 bps. Latihan: Analisis dampak kenaikan volatilitas suku bunga terhadap nilai OAS obligasi callable.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan pohon binomial/Monte Carlo untuk OAS dibahas dalam literatur derivatif suku bunga lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Effective Duration pada Blueprint Buku 22 Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan Z-spread obligasi callable secara langsung dengan Z-spread obligasi lurus seolah setara risikonya.</p>
  </details>
  <details>
  <summary><h3>E. Spread Duration (CS01) dan dekomposisi risiko kredit vs. suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memisahkan sensitivitas harga obligasi korporasi terhadap pergeseran suku bunga acuan ($dv01$) dan pergeseran spread kredit ($cs01$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan sensitivitas harga obligasi korporasi terhadap pergeseran suku bunga acuan ($DV01$) dan pergeseran spread kredit ($CS01$). [S2]</p>
  <h4>Poin bahasan</h4><p>Rate Duration (terhadap kurva acuan). Spread Duration (terhadap perubahan $Z$). CS01 (perubahan nilai per +1 bps spread). Korelasi negatif spread dan yield saat krisis. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta P}{P} \approx -D_{\text{rate}} \Delta s - D_{\text{spread}} \Delta Z$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $CS01$ dengan menggeser $Z$ sebesar $\pm 1$ bps sambil menjaga kurva bebas risiko $s(t)$ tetap konstan. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi kupon tetap korporasi, $D_{\text{rate}} \approx D_{\text{spread}}$; namun pada FRN korporasi, $D_{\text{rate}} \approx 0$ sementara $D_{\text{spread}}$ tetap sebesar sisa jatuh temponya. Latihan: Taksir P&L obligasi korporasi $D=5$ saat yield acuan turun $-30$ bps tetapi spread melebar $+40$ bps.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan risiko lonjakan gagal bayar mendadak (jump-to-default risk).</p>
  <h4>Keterkaitan</h4><p>Menutup blok kurva kredit sebelum beralih ke kurva inflasi dan riil pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Melindung nilai obligasi korporasi hanya dengan obligasi pemerintah lalu mengasumsikan seluruh risiko sudah hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Kurva Imbal Hasil Riil dan Ekspektasi Inflasi (Breakeven)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas konstruksi kurva imbal hasil riil dari obligasi terkait inflasi serta ekstraksi ekspektasi inflasi pasar melalui breakeven inflation curve.</p>
  <details>
  <summary><h3>A. Persamaan Fisher dan hubungan nominal, riil, serta inflasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyatakan hubungan tepat dan aproksimasi antara suku bunga nominal, suku bunga riil, dan laju inflasi ekspektasian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyatakan hubungan tepat dan aproksimasi antara suku bunga nominal, suku bunga riil, dan laju inflasi ekspektasian. [S2]</p>
  <h4>Poin bahasan</h4><p>Suku bunga nominal $s_{\text{nom}}(t)$. Suku bunga riil $s_{\text{real}}(t)$. Breakeven inflation $\pi_{\text{BE}}(t)$. Premi risiko inflasi. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$1 + s_{\text{nom}}(t) = (1 + s_{\text{real}}(t))(1 + \pi_{\text{BE}}(t))$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\pi_{\text{BE}}(t) = \frac{1 + s_{\text{nom}}(t)}{1 + s_{\text{real}}(t)} - 1$, dan bandingkan dengan aproksimasi cepat $s_{\text{nom}} - s_{\text{real}}$. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika nominal 5 tahun $6,00\%$ dan riil 5 tahun $2,50\%$, maka breakeven inflasi eksak adalah $1,06/1,025 - 1 = 3,4146\%$ (sedikit di bawah selisih kasar 3,50%). Latihan: Hitung breakeven pada nominal 4,8% dan riil 1,9%.</p>
  <h4>Batas Cakupan</h4><p>Breakeven inflation mencakup premi risiko inflasi dan efek perbedaan likuiditas antara TIPS dan nominal.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung antara kurva nominal Bab 1-14 dan analisis makro riil.</p>
  <h4>Kesalahan umum</h4><p>Menganggap breakeven inflation sama persis dengan ekspektasi inflasi murni tanpa premi risiko.</p>
  </details>
  <details>
  <summary><h3>B. Bootstrapping kurva riil dari instrumen berindeks inflasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan penyesuaian indeks harga konsumen (cpi) dan lantai deflasi saat membangun kurva spot riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penyesuaian indeks harga konsumen (CPI) dan lantai deflasi saat membangun kurva spot riil. [S2]</p>
  <h4>Poin bahasan</h4><p>Indeks rasio CPI. Kupon tetap atas pokok yang disesuaikan inflasi. Jeda indeksasi (indexation lag) 2-3 bulan. Lantai deflasi pada nilai pokok saat jatuh tempo. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Harga riil obligasi: $P_{\text{real}} = \sum_{t=1}^n CF_{\text{real}, t} d_{\text{real}}(t)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan metode bootstrapping yang sama seperti Bab 5 pada arus kas riil dan harga riil bersih TIPS. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TIPS 10 tahun yang berharga riil 100 dengan kupon riil 2,0% memberi par yield riil 2,0% terlepas dari jalur inflasi masa depan (mengabaikan lag dan floor). Latihan: Identifikasi mengapa lantai deflasi lebih bernilai pada TIPS yang baru diterbitkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan opsi lantai deflasi secara stokastik; dibahas pada tingkat struktural.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input untuk perhitungan forward breakeven inflation di Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur harga kotor berindeks inflasi dengan arus kas nominal tanpa penyesuaian rasio CPI.</p>
  </details>
  <details>
  <summary><h3>C. Forward breakeven inflation (contoh: 5y5y inflation)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung suku bunga inflasi implisit forward 5y5y yang sering dipantau bank sentral untuk menilai jangkar inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung suku bunga inflasi implisit forward 5y5y yang sering dipantau bank sentral untuk menilai jangkar inflasi. [S2]</p>
  <h4>Poin bahasan</h4><p>Inflasi breakeven spot 5 th dan 10 th. Rumus forward breakeven $(t_1, t_2)$. Interpretasi kredibilitas bank sentral. Sensitivitas terhadap guncangan energi jangka pendek. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$(1 + \pi_{\text{BE}, 5, 10})^5 = \frac{(1 + \pi_{\text{BE}, 10})^{10}}{(1 + \pi_{\text{BE}, 5})^5}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan metode forward rate yang identik dengan Bab 7 pada kurva breakeven inflasi untuk memisahkan inflasi jangka pendek dari jangka panjang. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika breakeven 5 th sebesar 2,8% dan 10 th sebesar 2,5%, maka forward breakeven 5y5y adalah $(1,025^{10}/1,028^5)^{1/5}-1 = 2,20\%$. Latihan: Tafsirkan jika 5y5y turun tajam dari 2,5% ke 1,8%.</p>
  <h4>Batas Cakupan</h4><p>Likuiditas pasar inflasi biasanya paling dalam pada tenor 5 hingga 10 tahun.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan umum kalkulus forward pada variabel makroekonomi.</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan lonjakan harga minyak jangka pendek dalam breakeven 2 tahun sebagai hilangnya jangkar inflasi 5y5y.</p>
  </details>
  <details>
  <summary><h3>D. Musiman inflasi (inflation seasonality) pada tenor pendek</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa kuotasi kurva inflasi di bawah 2 tahun harus memperhitungkan pola musiman bulanan cpi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa kuotasi kurva inflasi di bawah 2 tahun harus memperhitungkan pola musiman bulanan CPI. [S2]</p>
  <h4>Poin bahasan</h4><p>Efek musiman kenaikan harga pangan/energi tahunan. Inflasi NSA (Non-Seasonally Adjusted). Dampak pada harga TIPS tenor pendek. Penyesuaian faktor musiman. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>CPI model: $\text{CPI}_t = \text{CPI}_t^{\text{trend}} \cdot S_{\text{bulan}(t)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan faktor musiman historis pada proyeksi CPI jangka pendek sebelum mengonversi arus kas menjadi harga bersih. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tanpa penyesuaian musiman, breakeven inflasi 6 bulan yang jatuh di bulan ber-inflasi tinggi tampak menyimpang puluhan bps dibanding tenor 12 bulan. Latihan: Jelaskan alasan efek musiman hampir hilang pada tenor 10 tahun.</p>
  <h4>Batas Cakupan</h4><p>Pola musiman dapat bergeser antar-dekade seiring perubahan bobot keranjang konsumen.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan akurasi analisis kurva jangka pendek.</p>
  <h4>Kesalahan umum</h4><p>Menarik kesimpulan kebijakan moneter dari anomali breakeven 3-6 bulan yang belum disesuaikan musim.</p>
  </details>
  <details>
  <summary><h3>E. Penggunaan kurva inflasi untuk membandingkan obligasi nominal vs. TIPS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan aturan keputusan breakeven: kapan obligasi terkait inflasi mengungguli obligasi nominal bertenor sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan aturan keputusan breakeven: kapan obligasi terkait inflasi mengungguli obligasi nominal bertenor sama. [S2]</p>
  <h4>Poin bahasan</h4><p>Inflasi terealisasi $\pi_{\text{realized}}$ vs. $\pi_{\text{BE}}$. Aturan hold-to-maturity. Dampak pajak atas penyesuaian pokok (phantom income). Risiko mark-to-market yield riil. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pegangan hingga jatuh tempo (sebelum pajak), TIPS unggul jika dan hanya jika $\pi_{\text{realized}} > \pi_{\text{BE}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan proyeksi inflasi pribadi atau ekonom dengan angka breakeven pasar untuk menilai nilai relatif kedua kelas obligasi. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\pi_{\text{BE}}(10) = 2,40\%$ namun inflasi rata-rata 10 tahun terealisasi 3,10%, pemegang TIPS memperoleh kelebihan hasil sekitar +70 bps per tahun. Latihan: Analisis dampak bila inflasi terealisasi tepat 2,00%.</p>
  <h4>Batas Cakupan</h4><p>Perlakuan pajak lokal atas penyesuaian pokok inflasi dapat menggeser titik impas setelah pajak.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 sebelum memasuki kerangka multi-curve modern pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira TIPS selalu mengalahkan obligasi nominal setiap kali inflasi positif.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Multi-Curve Framework Pasca-2008: OIS, SOFR, dan Diskonto</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan pergeseran paradigma industri keuangan modern dari satu kurva tunggal menuju pemisahan kurva diskonto dan kurva proyeksi arus kas.</p>
  <details>
  <summary><h3>A. Latar belakang retaknya asumsi single-curve (krisis 2008)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan mengapa spread antar-tenor fra-ois yang melebar tajam saat krisis memaksa bank memisahkan kurva diskonto dan proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mengapa spread antar-tenor FRA-OIS yang melebar tajam saat krisis memaksa bank memisahkan kurva diskonto dan proyeksi. [S2]</p>
  <h4>Poin bahasan</h4><p>Spread kredit dan likuiditas antarbank (LIBOR-OIS spread). Basis swap 3M vs. 6M yang menjadi positif besar. Kegagalan hukum satu harga dalam satu kurva. Transisi menuju SOFR/ESTR/SONIA. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Tenor basis spread: $B_{3\text{M}/6\text{M}} = S_{6\text{M}} - S_{3\text{M}} > 0$ saat premi likuiditas naik. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah arus kas derivatif dijamin agunan tunai harian (collateralized) untuk memilih kurva diskonto yang tepat. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada swap beragunan tunai harian, bunga atas agunan dibayar pada tarif overnight (OIS/SOFR), sehingga faktor diskonto wajib dibangun dari kurva OIS, bukan kurva antarbank lama. Latihan: Jelaskan mengapa swap 3M dan 6M tidak lagi dapat diprice dari satu kurva tunggal saat basis spread 40 bps.</p>
  <h4>Batas Cakupan</h4><p>Konvensi reformasi acuan suku bunga berbeda antar-yurisdiksi (AS: SOFR, Euro: ESTR, Inggris: SONIA).</p>
  <h4>Keterkaitan</h4><p>Memperbarui konsep klasik Bab 1-13 ke standar pasar derivatif modern.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu kurva tunggal untuk sekaligus mendiskonto dan memproyeksikan arus kas tenor panjang pasca-2008.</p>
  </details>
  <details>
  <summary><h3>B. Pemisahan kurva diskonto (discounting) dan kurva forward (forwarding)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan alur dua tahap dalam membangun multi-curve framework untuk valuasi swap yang konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan alur dua tahap dalam membangun multi-curve framework untuk valuasi swap yang konsisten. [S2]</p>
  <h4>Poin bahasan</h4><p>Kurva diskonto $d_O(t)$ dari OIS. Kurva proyeksi $F_L(t_1, t_2)$ untuk indeks tenor tertentu. Persamaan harga swap multi-curve. Pengaruh pada bootstrapping. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{\text{swap}}(n) = \frac{\sum_{j} \alpha_j F_L(t_{j-1}, t_j) d_O(t_j)}{\sum_{k} \alpha_k d_O(t_k)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun kurva diskonto $d_O(t)$ terlebih dahulu dari kuotasi OIS, lalu kunci $d_O(t)$ saat mengekstrak forward rate proyeksi $F_L$ dari kuotasi swap dan basis swap. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $d_O(t)$ sudah tetap, pembilang persamaan swap menjadi linear penuh dalam forward proyeksi $F_L$, sehingga bootstrapping tetap mudah dipecahkan. Latihan: Bandingkan persamaan swap multi-curve dengan versi single-curve Bab 4D.</p>
  <h4>Batas Cakupan</h4><p>Pada swap berbasis SOFR in-arrears, diskonto dan proyeksi kembali menyatu secara lebih rapat.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar kerja meja derivatif dan valuasi akuntansi modern.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan $F_L(t_1, t_2) = \frac{1}{\alpha}\left(\frac{d_O(t_1)}{d_O(t_2)} - 1\right)$ tetap berlaku saat ada basis spread.</p>
  </details>
  <details>
  <summary><h3>C. Transisi dari LIBOR menuju Risk-Free Rates (SOFR/ESTR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan struktur suku bunga acuan forward-looking lama (ibor) dengan suku bunga overnight backward-looking (rfr).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan struktur suku bunga acuan forward-looking lama (IBOR) dengan suku bunga overnight backward-looking (RFR). [S2]</p>
  <h4>Poin bahasan</h4><p>SOFR (Secured Overnight Financing Rate) berbasis transaksi repo. Compounding in-arrears vs. forward-looking term rate. Penyesuaian spread fallback historis (ISDA). Penghapusan manipulasi kuotasi panel. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Bunga majemuk harian in-arrears: $R_{\text{RFR}} = \frac{1}{\Delta}\left[\prod_{d=1}^{D}\left(1 + r_d \frac{n_d}{360}\right) - 1\right]$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan membedakan tanggal observasi suku bunga pada produk backward-looking (baru pasti di akhir periode kupon) terhadap forward-looking. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada swap SOFR 3 bulan, pembayaran bunga baru diketahui tepat pada akhir kuartal dari pemajemukan suku bunga repo semalam harian selama periode tersebut. Latihan: Identifikasi risiko bagi sistem akuntansi korporasi akibat perubahan dari forward-looking ke backward-looking.</p>
  <h4>Batas Cakupan</h4><p>Tanggal efektif peralihan di tiap negara dapat berbeda; rujuk otoritas setempat (ISDA/ARRC/Bank Sentral).</p>
  <h4>Keterkaitan</h4><p>Melengkapi konteks institusional kurva modern.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan hari libur dan observation shift pada perhitungan compounding SOFR.</p>
  </details>
  <details>
  <summary><h3>D. Collateral Choice dan implikasi lintas mata uang (CSA Discounting)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan secara ringkas bagaimana perjanjian agunan (csa) menentukan kurva diskonto dalam transaksi cross-currency swap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan secara ringkas bagaimana perjanjian agunan (CSA) menentukan kurva diskonto dalam transaksi cross-currency swap. [S2]</p>
  <h4>Poin bahasan</h4><p>Credit Support Annex (CSA). Biaya pendanaan agunan mata uang asing. Cross-currency basis spread. Dual-curve CSA discounting. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Cross-currency basis spread $b_{\text{ccy}}$ menyesuaikan suku bunga pinjaman dolar implisit melalui FX swap. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi mata uang agunan pada perjanjian CSA sebelum memilih kurva diskonto $d_O(t)$ yang relevan. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika permintaan likuiditas dolar AS global meningkat, cross-currency basis EUR/USD menjadi negatif tajam sehingga peminjam dolar melalui FX swap membayar premi di atas kurva OIS domestik. Latihan: Jelaskan mengapa paritas suku bunga tertutup (CIP) tampak menyimpang pasca-2008.</p>
  <h4>Batas Cakupan</h4><p>Detail valuasi opsi pemilihan agunan (cheapest-to-deliver collateral) berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Memperluas perspektif kurva ke pasar uang global.</p>
  <h4>Kesalahan umum</h4><p>Mendiskonto arus kas mata uang asing tanpa menyesuaikan basis silang mata uang.</p>
  </details>
  <details>
  <summary><h3>E. Batas penerapan multi-curve pada analisis obligasi pemerintah dasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kapan analis masih cukup menggunakan single-curve klasik dan kapan wajib beralih ke multi-curve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan analis masih cukup menggunakan single-curve klasik dan kapan wajib beralih ke multi-curve. [S2]</p>
  <h4>Poin bahasan</h4><p>Valuasi obligasi pemerintah tunai (cukup single-curve). Pricing dan hedging derivatif OTC (wajib multi-curve). Kompleksitas pemeliharaan sistem. Sensitivitas ganda terhadap kedua kurva. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Dalam multi-curve, sebuah swap memiliki dua vektor risiko: delta terhadap kurva diskonto $d_O$ dan delta terhadap kurva proyeksi $F_L$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih tingkat kompleksitas model sebanding dengan jenis instrumen portofolio: single-curve untuk portofolio obligasi pemerintah murni, multi-curve untuk derivatif swap/basis. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk mahasiswa dan pengelola dana obligasi negara tanpa derivatif, kurva spot pemerintah tunggal (Bab 5-10) sudah akurat dan hemat biaya pemeliharaan. Latihan: Identifikasi 2 jenis transaksi yang wajib memakai kerangka multi-curve.</p>
  <h4>Batas Cakupan</h4><p>Menghindari rekayasa berlebihan (over-engineering) pada masalah sederhana.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 sebelum masuk ke dinamika perubahan kurva di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan kerumitan multi-curve yang tidak perlu pada tugas perhitungan obligasi tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Dinamika Kurva: Pergeseran Level, Slope, dan Curvature</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas bagaimana kurva imbal hasil bergerak sepanjang waktu dan cara mengukur risiko dinamika bentuk kurva secara statistik.</p>
  <details>
  <summary><h3>A. Dekomposisi perubahan harian kurva menjadi tiga faktor utama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan hasil empiris litterman dan scheinkman (1991) bahwa sebagian besar pergerakan kurva terangkum dalam tiga pola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hasil empiris Litterman dan Scheinkman (1991) bahwa sebagian besar pergerakan kurva terangkum dalam tiga pola. [S2]</p>
  <h4>Poin bahasan</h4><p>Level (pergeseran paralel naik/turun). Slope (steepening/flattening). Curvature (twist/butterfly). Proporsi varians terjelaskan (>95%). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta s(t) \approx \Delta F_1 \cdot v_1(t) + \Delta F_2 \cdot v_2(t) + \Delta F_3 \cdot v_3(t)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan harian tenor 2 th, 5 th, dan 10 th untuk mengklasifikasikan apakah hari tertentu didominasi oleh pergeseran level, slope, atau curvature. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\Delta s_2=+10$ bps, $\Delta s_5=+11$ bps, dan $\Delta s_{10}=+10$ bps, pergerakan hampir murni faktor Level. Bila $\Delta s_2=-8$ bps dan $\Delta s_{10}=+12$ bps, dominan faktor Slope (steepening). Latihan: Klasifikasikan skenario $\Delta s_2=-5, \Delta s_5=+6, \Delta s_{10}=-4$ bps.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan PCA lengkap untuk perhitungan durasi faktor disajikan pada Blueprint Buku 22 Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gambar kurva statis dengan manajemen risiko dinamis.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh pergerakan pasar obligasi selalu berbentuk pergeseran paralel murni.</p>
  </details>
  <details>
  <summary><h3>B. Rezim bear/bull steepener dan bear/bull flattener</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengklasifikasikan empat pola perubahan kemiringan kurva beserta pendorong makroekonomi yang lazim menyertainya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengklasifikasikan empat pola perubahan kemiringan kurva beserta pendorong makroekonomi yang lazim menyertainya. [S2]</p>
  <h4>Poin bahasan</h4><p>Bull steepener (ujung pendek turun lebih cepat). Bear steepener (ujung panjang naik lebih cepat). Bull flattener (ujung panjang turun lebih cepat). Bear flattener (ujung pendek naik lebih cepat). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan slope $\Delta(s_{10} - s_2) = \Delta s_{10} - \Delta s_2$, dengan tanda positif berarti steepening. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati tanda $\Delta s_2$, $\Delta s_{10}$, dan selisihnya $\Delta(s_{10}-s_2)$ untuk menetapkan jenis rezim pergerakan. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat bank sentral memangkas suku bunga kebijakan di awal resesi, tenor 2 th turun $-40$ bps sementara tenor 10 th hanya turun $-15$ bps (bull steepener, $+25$ bps). Latihan: Beri contoh situasi makro yang memicu bear flattener.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi membantu komunikasi analisis pasar; hubungan kausal tetap dapat berubah antar-siklus.</p>
  <h4>Keterkaitan</h4><p>Memperkaya pemahaman pembaca dalam membaca laporan pasar pendapatan tetap.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara istilah bull/bear (arah harga obligasi) dengan steepener/flattener (arah kemiringan kurva).</p>
  </details>
  <details>
  <summary><h3>C. Pengantar konseptual model suku bunga pendek (Vasicek & CIR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan dua model ekuilibrium klasik untuk memodelkan evolusi kurva imbal hasil secara stokastik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan dua model ekuilibrium klasik untuk memodelkan evolusi kurva imbal hasil secara stokastik. [S2]</p>
  <h4>Poin bahasan</h4><p>Mean reversion (kecenderungan kembali ke rata-rata jangka panjang $\theta$). Model Vasicek: $dr_t = \kappa(\theta - r_t)\,dt + \sigma\,dW_t$. Model Cox-Ingersoll-Ross (CIR): volatilitas $\sigma\sqrt{r_t}$ mencegah negatif. Solusi tertutup harga obligasi $P(t,T) = A(t,T)e^{-B(t,T)r_t}$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Parameter $\kappa > 0$ mengontrol kecepatan kembali ke tingkat keseimbangan $\theta$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pahami secara kualitatif bagaimana perubahan parameter $\kappa, \theta, \sigma$ dan $r_0$ menghasilkan bentuk kurva normal, datar, terbalik, atau berpunuk. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dalam model Vasicek, jika suku bunga awal $r_0$ jauh di bawah rata-rata jangka panjang $\theta$, gaya mean reversion membuat kurva spot menanjak normal. Latihan: Jelaskan perbedaan utama antara Vasicek dan CIR terkait kemungkinan suku bunga negatif.</p>
  <h4>Batas Cakupan</h4><p>Derivasi kalkulus stokastik Ito berada di luar cakupan Buku 23.</p>
  <h4>Keterkaitan</h4><p>Memberikan jembatan ke pemodelan derivatif suku bunga tingkat lanjut.</p>
  <h4>Kesalahan umum</h4><p>Mengira model 1-faktor seperti Vasicek dapat mencocokkan bentuk kurva pasar saat ini secara persis tanpa ekstensi bebas arbitrase.</p>
  </details>
  <details>
  <summary><h3>D. Uji stabilitas parameter Nelson-Siegel sepanjang waktu (Dynamic NS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengkaji bagaimana deret waktu parameter $(\beta_{0,t}, \beta_{1,t}, \beta_{2,t})$ dapat dimodelkan untuk peramalan kurva (diebold-li).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkaji bagaimana deret waktu parameter $(\beta_{0,t}, \beta_{1,t}, \beta_{2,t})$ dapat dimodelkan untuk peramalan kurva (Diebold-Li). [S2]</p>
  <h4>Poin bahasan</h4><p>Representasi dinamis $\beta_{i,t}$ sebagai proses AR(1). Interpretasi level ($\beta_{0,t}$), slope ($-\beta_{1,t}$), curvature ($\beta_{2,t}$). Fiksasi nilai $\tau$ untuk stabilitas. Keunggulan peramalan di luar sampel. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{r}_{t+h}(m) = \hat{\beta}_{0,t+h} + \hat{\beta}_{1,t+h}\frac{1-e^{-m/\tau}}{m/\tau} + \hat{\beta}_{2,t+h}\left(\frac{1-e^{-m/\tau}}{m/\tau}-e^{-m/\tau}\right)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Estimasikan seri harian parameter $(\beta_0, \beta_1, \beta_2)$ pada $\tau$ konstan, lalu modelkan evolusi ketiganya menggunakan autoregresi sederhana. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan mengunci $\tau$ tetap, kolinearitas antara $\beta_2$ dan $\tau$ hilang sehingga seri waktu ketiga faktor menjadi jauh lebih mulus dan mudah dianalisis. Latihan: Bandingkan sifat fleksibilitas vs. stabilitas saat $\tau$ dibebaskan berubah tiap hari.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup estimasi filter Kalman penuh.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10 (Nelson-Siegel statis) dengan dinamika deret waktu.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan parameter $\tau$ yang berubah-ubah tajam tiap hari untuk membandingkan tren $\beta_{2,t}$.</p>
  </details>
  <details>
  <summary><h3>E. Dampak perubahan kurva terhadap valuasi portofolio obligasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah meringkas bagaimana perubahan level, slope, dan curvature diterjemahkan menjadi untung/rugi bersih portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meringkas bagaimana perubahan level, slope, dan curvature diterjemahkan menjadi untung/rugi bersih portofolio. [S2]</p>
  <h4>Poin bahasan</h4><p>Keterkaitan langsung dengan Key-Rate Duration. Efek butterfly pada barbell vs. bullet. Kebutuhan stress testing skenario non-paralel. Rekomendasi pemantauan mingguan. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V \approx -\sum_k KR01_k \cdot \Delta s_k(\text{bps})$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks skenario 4 rezim (bull/bear steepener/flattener) lalu evaluasi perubahan nilai pasar portofolio pada setiap skenario. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio barbell cenderung diuntungkan pada peristiwa flattening yang kuat (ujung pendek naik, ujung panjang turun) dibanding portofolio bullet berdurasi sama. Latihan: Hubungkan temuan ini dengan strategi Bab 11 pada Blueprint Buku 22.</p>
  <h4>Batas Cakupan</h4><p>Pergerakan suku bunga ekstrem tetap membutuhkan suku konveksitas atau revaluasi penuh.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum membahas manajemen kurva internasional pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menguji ketahanan portofolio hanya terhadap pergeseran paralel $\pm 100$ bps.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Perbandingan Lintas Negara, Risiko Mata Uang, dan Kurva Berbeda Rezim</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggunaan kurva imbal hasil antarnegara dalam penilaian obligasi global, paritas suku bunga, dan analisis pasar negara berkembang.</p>
  <details>
  <summary><h3>A. Perbandingan kurva pasar maju (DM) vs. pasar berkembang (EM)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi perbedaan struktural likuiditas, tenor maksimum, dan premi risiko antara kurva negara maju dan berkembang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi perbedaan struktural likuiditas, tenor maksimum, dan premi risiko antara kurva negara maju dan berkembang. [S2]</p>
  <h4>Poin bahasan</h4><p>Ketersediaan obligasi bertenor 30-50 tahun. Pengaruh inflasi dan stabilitas nilai tukar. Likuiditas pasar sekunder dan STRIPS. Risiko kedaulatan (sovereign risk). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih kurva lintas negara: $\Delta s(t) = s_{\text{EM}}(t) - s_{\text{DM}}(t)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selaraskan mata uang denominasi dan konvensi pemajemukan terlebih dahulu sebelum membandingkan dua kurva negara yang berbeda. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi pemerintah AS 10 tahun memiliki likuiditas tinggi dan kurva hingga 30 tahun, sementara sebagian pasar berkembang masih menghadapi celah likuiditas di atas tenor 15-20 tahun. Latihan: Sebutkan 2 risiko utama membandingkan langsung yield nominal dua negara berinflasi berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup peringkat kredit spesifik satu negara tertentu.</p>
  <h4>Keterkaitan</h4><p>Memperluas wawasan pembaca ke konteks global.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan obligasi ber-yield lebih tinggi antarnegara otomatis lebih murah tanpa penyesuaian inflasi/valuta.</p>
  </details>
  <details>
  <summary><h3>B. Paritas Suku Bunga Tertutup (CIP) dan kurva forward valuta asing</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan hubungan tanpa arbitrase antara kurva spot dua mata uang dan kurs forward nilai tukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hubungan tanpa arbitrase antara kurva spot dua mata uang dan kurs forward nilai tukar. [S2]</p>
  <h4>Poin bahasan</h4><p>Kurs spot valas $S_0$. Kurs forward $F(0, t)$. Faktor diskonto domestik $d_d(t)$ dan asing $d_f(t)$. FX swap points. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$F(0, t) = S_0 \cdot \frac{d_f(t)}{d_d(t)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kedua kurva faktor diskonto bebas risiko mata uang masing-masing untuk menghitung kurs forward wajar pada tenor $t$. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $S_0 = 16.000$ IDR/USD, $d_{\text{USD}}(1)=0,9524$ (5%), dan $d_{\text{IDR}}(1)=0,9346$ (7%), maka $F(0,1) = 16.000 \times 0,9524/0,9346 = 16.304,72$ IDR/USD. Latihan: Hitung kurs forward 2 tahun bila selisih suku bunga tetap 2%.</p>
  <h4>Batas Cakupan</h4><p>Deviasi kecil CIP (cross-currency basis) muncul akibat biaya neraca bank pasca-2008.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori kurva spot langsung dengan pasar valuta asing.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kurs forward dapat diramalkan sebagai prediksi tepat kurs spot masa depan tanpa premi risiko.</p>
  </details>
  <details>
  <summary><h3>C. Hedged yield dan perbandingan daya tarik lintas mata uang</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung imbal hasil efektif obligasi mata uang asing setelah seluruh eksposur nilai tukar dilindung nilai kembali ke mata uang dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung imbal hasil efektif obligasi mata uang asing setelah seluruh eksposur nilai tukar dilindung nilai kembali ke mata uang dasar. [S2]</p>
  <h4>Poin bahasan</h4><p>Hedged yield ke mata uang lokal. Peran kemiringan kurva kedua negara. Biaya lindung nilai jangka pendek (hedging cost). Bandingkan langsung dengan obligasi domestik. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$y_{\text{hedged}} \approx y_{\text{asing}} - (r_{\text{asing}, 3m} - r_{\text{domestik}, 3m})$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurangkan selisih suku bunga jangka pendek sebagai biaya hedge valas dari yield obligasi asing yang hendak dibeli. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketika kurva AS terbalik curam, investor berbasis mata uang berbunga rendah mungkin mendapati yield obligasi AS 10 tahun setelah di-hedge 3 bulanan menjadi lebih rendah daripada obligasi lokalnya sendiri. Latihan: Hitung hedged yield jika $y_{\text{asing}}=4,5\%$, $r_{\text{asing}, 3m}=5,2\%$, dan $r_{\text{dom}, 3m}=2,0\%$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi di atas mengasumsikan biaya hedge bergulir 3 bulanan konstan.</p>
  <h4>Keterkaitan</h4><p>Memberikan kerangka analitis bagi investor global institusional.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan yield nominal lintas negara tanpa memperhitungkan biaya lindung nilai valuta.</p>
  </details>
  <details>
  <summary><h3>D. Kurva imbal hasil pada rezim suku bunga nol atau negatif (ZLB)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengkaji tantangan pemodelan dan interpretasi kurva ketika suku bunga kebijakan mendekati atau di bawah nol persen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkaji tantangan pemodelan dan interpretasi kurva ketika suku bunga kebijakan mendekati atau di bawah nol persen. [S2]</p>
  <h4>Poin bahasan</h4><p>Zero Lower Bound (ZLB) dan batas efektif negatif. Keterbatasan model CIR yang melarang nilai negatif. Penggunaan model shifted log-normal atau Gaussian. Dampak pada durasi dan konveksitas ekstrem. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Pada suku bunga mendekati nol, durasi modifikasi obligasi jangka panjang mencapai rekor maksimum dan konveksitas meningkat tajam. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah algoritma bootstrapping dan konversi logaritma tetap aman saat $d(t) > 1$ (faktor diskonto di atas satu). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $s_1 = -0,50\%$, maka $d(1) = 1/0,995 = 1,00503 > 1$, yang sah secara matematis selama tidak melebihi batas biaya penyimpanan uang tunai. Latihan: Verifikasi apakah rumus $r(t) = -\ln d(t)/t$ tetap terdefinisi baik untuk $d(t) > 1$.</p>
  <h4>Batas Cakupan</h4><p>Penerapan model volatilitas suku bunga negatif berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjamin ketahanan konseptual terhadap berbagai rezim moneter global.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan batasan paksa $s(t) \ge 0$ pada skrip validasi tanpa memeriksa kondisi pasar.</p>
  </details>
  <details>
  <summary><h3>E. Standarisasi konvensi saat mengagregasi data lintas sumber</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan daftar periksa teknis sebelum menggabungkan data yield curve dari bloomberg, bank sentral, dan lembaga statistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan daftar periksa teknis sebelum menggabungkan data yield curve dari Bloomberg, bank sentral, dan lembaga statistik. [S2]</p>
  <h4>Poin bahasan</h4><p>Basis pemajemukan (tahunan vs. semesteran vs. kontinu). Konvensi hari (Act/Act vs. 30/360 vs. Act/365). Zona waktu dan jam penutupan pasar (cut-off time). Jenis kurva (par vs. spot vs. forward). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi metadata wajib: `(Source, Date, Currency, CurveType, Compounding, DayCount)`. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi seluruh data eksternal ke format internal tunggal (misalnya faktor diskonto $d(t)$ berbasis Actual/365F) sebelum digabung atau diuji. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyatukan kuotasi T-Bill Act/360 dengan Treasury Bond Act/Act tanpa penyesuaian menimbulkan diskontinuitas palsu di titik tenor 1 tahun. Latihan: Tulis skema validasi metadata 5 bidang untuk dataset riset.</p>
  <h4>Batas Cakupan</h4><p>Kesalahan zona waktu penutupan pasar dapat menciptakan sinyal arbitrase semu antar-bursa.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan disiplin data sebelum masuk ke implementasi komputasi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung memplot dua seri yield dari sumber berbeda tanpa memeriksa apakah satu par dan satu spot.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Implementasi Komputasi Kurva Spot, Forward, dan Nelson-Siegel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan alur komputasi modular untuk membangun, menginterpolasi, dan memvalidasi kurva imbal hasil secara reproducible.</p>
  <details>
  <summary><h3>A. Arsitektur modul objek kurva imbal hasil (YieldCurve class)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang antarmuka komputasi bersih yang memisahkan penyimpanan faktor diskonto dari metode kueri spot, forward, dan par.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang antarmuka komputasi bersih yang memisahkan penyimpanan faktor diskonto dari metode kueri spot, forward, dan par. [S2]</p>
  <h4>Poin bahasan</h4><p>Representasi internal tunggal: array `(times, log_discounts)`. Metode `df(t)`, `spot(t)`, `forward(t1, t2)`, `par(t)`. Interpolasi internal log-linear atau monotone convex. Dukungan ekstensi Nelson-Siegel. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Seluruh keluaran diturunkan dari satu sumber kebenaran $g(t) = \ln d(t)$ agar konsistensi matematis terjamin mutlak. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan fungsi `spot(t)` dan `forward(t1, t2)` selalu memanggil `df(t)` internal sehingga tidak ada dua rumus yang saling bertentangan. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Panggilan `curve.forward(2, 5)` menghitung `(curve.df(2)/curve.df(5))**(1/3) - 1`, menjamin ekuivalensi penuh dengan keluaran `curve.spot(2)` dan `curve.spot(5)`. Latihan: Definisikan signature fungsi untuk `par_rate(T, freq=2)`.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada desain logis agnostik bahasa pemrograman.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh persamaan Bab 2-10 ke satu antarmuka perangkat lunak rapi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan tabel spot, forward, dan par secara terpisah tanpa sinkronisasi otomatis.</p>
  </details>
  <details>
  <summary><h3>B. Algoritma bootstrapping iteratif dengan penanganan stub period</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menulis pseudocode terstruktur untuk ekstraksi faktor diskonto dari daftar obligasi terurut jatuh tempo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menulis pseudocode terstruktur untuk ekstraksi faktor diskonto dari daftar obligasi terurut jatuh tempo. [S2]</p>
  <h4>Poin bahasan</h4><p>Pengurutan instrumen berdasarkan tenor akhir. Validasi tidak adanya duplikat jatuh tempo. Akumulasi kupon sebelumnya melalui fungsi `curve.df(t_j)`. Penyelesaian akhir $d(T_k)$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk tiap obligasi $k$: $PV_{\text{kupon awal}} = \sum_{t_j \lt T_k} CF_{k,j} \cdot d(t_j)$, lalu $d(T_k) = \frac{P_k - PV_{\text{kupon awal}}}{F_k + C_{k,\text{akhir}}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tangani kasus di mana beberapa kupon berada di antara titik terakhir kurva dan $T_k$ memakai pencarian akar 1D (Brent/Bisection). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menggunakan kurva acuan 5 obligasi par Bab 5B, algoritma menyelesaikan seluruh vektor faktor diskonto dalam satu lintasan berurutan tanpa iterasi ulang. Latihan: Identifikasi kondisi error yang wajib dilempar bila $d(T_k) \le 0$.</p>
  <h4>Batas Cakupan</h4><p>Untuk data pasar besar dengan tanggal bertumpuk, beralih ke estimasi global spline (Bab 10).</p>
  <h4>Keterkaitan</h4><p>Mempermudah reproduksi contoh perhitungan di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurutkan obligasi input dari tenor terpendek ke terpanjang sebelum menjalankan loop.</p>
  </details>
  <details>
  <summary><h3>C. Kalibrasi numerik model Nelson-Siegel dengan profile OLS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyederhanakan optimasi 4-dimensi nelson-siegel menjadi pencarian 1-dimensi pada $\tau$ diikuti regresi linear tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyederhanakan optimasi 4-dimensi Nelson-Siegel menjadi pencarian 1-dimensi pada $\tau$ diikuti regresi linear tertutup. [S2]</p>
  <h4>Poin bahasan</h4><p>Faktor muatan $L_1(t, \tau)$ dan $L_2(t, \tau)$. Solusi OLS tertutup untuk $(\beta_0, \beta_1, \beta_2)$ given $\tau$. Pencarian grid/golden-section untuk $\tau \in [0,2; 10]$. Pengurangan drastis risiko minimum lokal. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $\tau$ kandidat: $\hat{\boldsymbol{\beta}}(\tau) = (\mathbf{X}(\tau)^T \mathbf{W} \mathbf{X}(\tau))^{-1} \mathbf{X}(\tau)^T \mathbf{W} \mathbf{r}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi residual kuadrat pada 100 nilai grid $\tau$, pilih yang terkecil, lalu sempurnakan dengan optimasi lokal 1D. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemisahan variabel linear dan non-linear mempercepat waktu kalibrasi dan menjamin konvergensi stabil dibanding optimasi 4 variabel sekaligus. Latihan: Tulis vektor kolom matriks $\mathbf{X}(\tau)$ untuk 5 titik tenor.</p>
  <h4>Batas Cakupan</h4><p>Untuk model NSS 6 parameter, lakukan pencarian grid 2D $(\tau_1, \tau_2)$ dengan kendala $\tau_2 > \tau_1$.</p>
  <h4>Keterkaitan</h4><p>Menjadikan model Bab 10 langsung dapat diimplementasikan tanpa kotak hitam.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan solver non-linear bebas tanpa batasan $\tau > 0$ sehingga $\tau$ menuju nol atau negatif.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian unit otomatis (unit testing) untuk bebas arbitrase</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang empat uji perangkat lunak wajib: repricing eksak, par-spot-forward identity, monotonisitas, dan invarians frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang empat uji perangkat lunak wajib: repricing eksak, par-spot-forward identity, monotonisitas, dan invarians frekuensi. [S2]</p>
  <h4>Poin bahasan</h4><p>Uji repricing ($|\Delta P| \lt 10^{-8}$). Uji identitas $(1+s_2)^2 = (1+s_1)(1+f_{1,2})$. Uji invarians hasil harga saat mengubah basis pemajemukan. Uji batas ekstrem kurva datar. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji identitas universal: `abs((1+s(t2))**t2 / (1+s(t1))**t1 - (1+f(t1,t2))**(t2-t1)) < 1e-10`. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan seluruh suite unit test setiap kali mengubah fungsi interpolasi atau konvensi hari. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva datar 5,00%, `spot(t)`, `par(t)`, dan `forward(t1, t2)` wajib mengembalikan tepat 0,05 untuk semua $t > 0$. Latihan: Tambahkan satu uji regresi untuk kasus `curve.df(0) == 1.0`.</p>
  <h4>Batas Cakupan</h4><p>Toleransi floating point dapat disesuaikan sedikit untuk kalibrasi non-parametrik atau smoothing spline.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat senyap yang berpotensi merugikan pada valuasi skala besar.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengandalkan inspeksi visual grafik tanpa assertion numerik.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi dan reproduksibilitas laporan kurva harian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun format penyimpanan keluaran tabel kurva harian yang siap diaudit dan direproduksi ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun format penyimpanan keluaran tabel kurva harian yang siap diaudit dan direproduksi ulang. [S2]</p>
  <h4>Poin bahasan</h4><p>Tabel keluaran standar: `tenor, df, spot_ann, spot_cont, fwd_1y, par_ann`. Catatan parameter model dan tanggal cut-off. Ringkasan RMSE/MAE residu repricing. Grafik overlay spot vs. forward. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Indikator kecocokan: $\text{RMSE}_y = \sqrt{\frac{1}{N}\sum_{i=1}^N (y_i^{\text{model}} - y_i^{\text{pasar}})^2}$ (dalam bps). [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Arsipkan input harga mentah bersama keluaran kurva agar setiap valuasi historis dapat diulang secara identik. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laporan akhir menunjukkan RMSE repricing sebesar 0,4 bps pada kurva Nelson-Siegel dan 0,0 bps pada bootstrapping penuh. Latihan: Tentukan tiga metrik diagnostik utama yang wajib tertera di header laporan kurva harian.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur basis data produksi skala enterprise.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19 menuju studi kasus utuh pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menimpa keluaran kurva kemarin tanpa arsip historis untuk keperluan audit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Studi Kasus Integratif: Dari Kuotasi Pasar ke Harga Obligasi dan Sinyal Forward</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkai seluruh proses analisis dari data mentah obligasi pemerintah hingga penafsiran sinyal ekonomi dan valuasi instrumen baru.</p>
  <details>
  <summary><h3>A. Penyiapan dataset kuotasi dan pembersihan outlier</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan penyaringan awal pada himpunan instrumen acuan tenor 0,5 hingga 10 tahun sebelum konstruksi kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penyaringan awal pada himpunan instrumen acuan tenor 0,5 hingga 10 tahun sebelum konstruksi kurva. [S2]</p>
  <h4>Poin bahasan</h4><p>Penyaringan obligasi beropsi dan pajak khusus. Penanganan seri off-the-run tidak likuid. Konversi seluruh harga menjadi dirty price. Pemeriksaan konsistensi tanggal penyelesaian. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi $\text{Yield} \in [y_{\min}, y_{\max}]$ dan selisih bid-ask di bawah ambang likuiditas. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel status seleksi berisi kolom instrumen, tenor, status masuk/dikeluarkan, dan alasan teknis. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari 12 seri obligasi pasar, 1 seri callable dan 1 seri off-the-run ber-spread lebar dikeluarkan agar kurva bebas distorsi. Latihan: Jelaskan dampak membiarkan seri callable murah masuk ke dalam bootstrapping.</p>
  <h4>Batas Cakupan</h4><p>Data studi kasus bersifat ilustratif terstruktur untuk keperluan pembelajaran.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kaidah seleksi Bab 1E dengan prosedur Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh seri yang tersedia ke solver tanpa memedulikan fitur opsi tertanam.</p>
  </details>
  <details>
  <summary><h3>B. Bootstrapping lengkap dan penyusunan tabel kurva spot-forward-par</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghasilkan tabel terpadu memuat faktor diskonto, spot rate, par rate, dan forward rate 1 tahun untuk seluruh tenor studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghasilkan tabel terpadu memuat faktor diskonto, spot rate, par rate, dan forward rate 1 tahun untuk seluruh tenor studi kasus. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Hasil bootstrapping tenor 1-5 tahun. Verifikasi urutan $f > s > c_{\text{par}}$. Pengecekan residu repricing. Plot kurva gabungan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Rekonsiliasi penuh: $P_{\text{model}, i} = P_{\text{pasar}, i}$ untuk seluruh seri input. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sajikan satu tabel utama berkolom `t, d(t), s(t), r(t), c_par(t), f(t-1, t)` agar pembaca dapat memeriksa seluruh hubungan secara serentak. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kurva acuan kita, tenor 1-5 th memiliki $d(t)=[0.96154, 0.91573, 0.86137, 0.80416, 0.74726]$ dan $f_{t-1,t}=[4.00\%, 5.00\%, 6.31\%, 7.11\%, 7.62\%]$. Latihan: Periksa nilai forward 2y3y dan bandingkan terhadap spot 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Untuk tenor antara 5-10 tahun digunakan interpolasi log-linear jika tenor tengah kosong.</p>
  <h4>Keterkaitan</h4><p>Menjadi keluaran numerik sentral pada studi kasus.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan kolom $d(t)$ terlalu sedikit sebelum menghitung kolom forward.</p>
  </details>
  <details>
  <summary><h3>C. Fit model Nelson-Siegel dan evaluasi residu terhadap kurva bootstrap</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan hasil kurva halus nelson-siegel terhadap kurva bootstrap eksak guna menilai selisih harga dan kehalusan forward.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil kurva halus Nelson-Siegel terhadap kurva bootstrap eksak guna menilai selisih harga dan kehalusan forward. [S2]</p>
  <h4>Poin bahasan</h4><p>Estimasi parameter $(\beta_0, \beta_1, \beta_2, \tau)$. Tabel residu $s_{\text{NS}}(t) - s_{\text{boot}}(t)$ dalam bps. Evaluasi kehalusan grafik forward. Interpretasi ekonomi $\beta_0, \beta_1, \beta_2$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Residu model: $e_t = s_{\text{NS}}(t) - s_{\text{boot}}(t)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji apakah seluruh residu berada dalam batas spread bid-ask pasar (misalnya $|e_t| \le 3$ bps). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model Nelson-Siegel yang halus dapat memiliki selisih rata-rata hanya 1-2 bps dari data mentah sambil menghilangkan riak zigzag pada forward rate. Latihan: Tentukan kapan selisih 8 bps menandakan perlunya perluasan Svensson (NSS).</p>
  <h4>Batas Cakupan</h4><p>Kecocokan terlalu ketat dengan mengorbankan kehalusan justru mengurangi daya guna diagnostik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 10 langsung dengan studi kasus nyata.</p>
  <h4>Kesalahan umum</h4><p>Menolak model parametrik hanya karena residu repricingnya tidak tepat nol.</p>
  </details>
  <details>
  <summary><h3>D. Valuasi obligasi baru, perhitungan Z-spread, dan carry/roll-down</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menggunakan kurva hasil konstruksi untuk menilai obligasi korporasi di luar sampel dan menganalisis profil carry/roll-down 1 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kurva hasil konstruksi untuk menilai obligasi korporasi di luar sampel dan menganalisis profil carry/roll-down 1 tahun. [S2]</p>
  <h4>Poin bahasan</h4><p>Penetapan harga wajar obligasi pemerintah 4 tahun kupon baru. Ekstraksi Z-spread obligasi korporasi. Perhitungan carry dan roll-down tenor 5 tahun. Breakeven yield shift. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$P_{\text{corp}} = \sum CF_k (1 + s_{t_k} + Z)^{-t_k}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan kurva spot sebagai tolok ukur untuk memisahkan nilai waktu uang murni dari premi kredit obligasi korporasi. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi korporasi 4 tahun kupon 7% yang berharga par memiliki Z-spread positif di atas kurva acuan kita sekitar 140-150 bps sebagai kompensasi risiko kredit. Latihan: Hitung breakeven kenaikan yield dalam bps untuk menahan obligasi 5 tahun selama 1 tahun.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tidak ada opsi call/put pada obligasi korporasi uji.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan aplikasi Bab 2, Bab 12, dan Bab 14 dalam satu alur.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan YTM pemerintah 5 tahun sebagai patokan Z-spread obligasi korporasi 4 tahun.</p>
  </details>
  <details>
  <summary><h3>E. Memo analisis sinyal ekonomi kurva dan rekomendasi kehati-hatian</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun ringkasan satu halaman yang menerjemahkan hasil kurva menjadi wawasan makroekonomi sekaligus membatasi klaim ramalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan satu halaman yang menerjemahkan hasil kurva menjadi wawasan makroekonomi sekaligus membatasi klaim ramalan. [S2]</p>
  <h4>Poin bahasan</h4><p>Spread 2s5s dan forward 2y3y. Pemisahan hipotesis ekspektasi vs. term premium. Catatan risiko model dan keterbatasan data. Tautan ke manajemen durasi dan imunisasi. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Struktur memo: Kondisi Bentuk Kurva, Sinyal Forward Implisit, Residu Model, dan Implikasi Risiko. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Sertakan peringatan eksplisit bahwa forward rate mengandung term premium sehingga bukan ramalan deterministik bank sentral. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kurva acuan menanjak +200 bps (5y-1y) mencerminkan gabungan ekspektasi suku bunga stabil/naik ringan dan term premium positif. Latihan: Tulis tiga kalimat ringkasan eksekutif objektif tanpa membuat klaim spekulatif.</p>
  <h4>Batas Cakupan</h4><p>Memo analisis bersifat edukatif, bukan saran perdagangan atau nasihat investasi.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Bab 20 secara utuh.</p>
  <h4>Kesalahan umum</h4><p>Menulis rekomendasi pembelian agresif hanya berdasarkan bentuk kurva statis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 21: Sintesis Teoretis dan Jembatan ke Imunisasi serta Derivatif</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum arsitektur konseptual struktur jangka suku bunga dan mengarahkan pembaca menuju dua topik lanjutan Rumpun 05 dan Cabang 06.</p>
  <details>
  <summary><h3>A. Rangkuman peta identitas matematis kurva suku bunga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun satu tabel ringkas seluruh rumus konversi dua arah antara $d(t), s(t), r(t), f(t_1,t_2), f(t)$, dan $c_{\text{par}}(t)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun satu tabel ringkas seluruh rumus konversi dua arah antara $d(t), s(t), r(t), f(t_1,t_2), f(t)$, dan $c_{\text{par}}(t)$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Transformasi $d(t) \leftrightarrow s(t) \leftrightarrow r(t)$. Transformasi $d(t) \leftrightarrow f(t_1, t_2) \leftrightarrow f(t)$. Transformasi $d(t) \leftrightarrow c_{\text{par}}(t)$. Urutan ketidaksamaan pada kurva menanjak dan menurun. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Inti ekuivalensi: mengetahui satu fungsi utuh di antara $\{d, s, r, f, c_{\text{par}}\}$ untuk seluruh $t > 0$ secara unik menentukan keempat fungsi lainnya. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta identitas ini sebagai lembar rujukan cepat ketika beralih antar-konvensi di literatur maupun sistem risiko. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari $d(t)$ saja, $s(t)=d(t)^{-1/t}-1$, $r(t)=-\ln d(t)/t$, $f(t)=-d'(t)/d(t)$, dan $c_{\text{par}}(n)=(1-d(n))/\sum d(k)$. Latihan: Buktikan kembali identitas tersebut pada kasus khusus kurva datar.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kerangka single-curve bebas risiko; pada multi-curve diperlukan sepasang kurva.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh Bab 1-20 dalam satu sintesis matematis rapi.</p>
  <h4>Kesalahan umum</h4><p>Menghafal puluhan rumus terpisah tanpa memahami poros sentral $d(t)$.</p>
  </details>
  <details>
  <summary><h3>B. Daftar kesalahan konseptual tersering dalam analisis kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengumpulkan dan mengoreksi kesalahan praktis yang paling kerap muncul di lingkungan akademik maupun industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan dan mengoreksi kesalahan praktis yang paling kerap muncul di lingkungan akademik maupun industri. [S2]</p>
  <h4>Poin bahasan</h4><p>Mencampur YTM dan spot rate. Salah konversi frekuensi pemajemukan dan day count. Mengabaikan zigzag forward akibat over-fitting. Menafsirkan forward rate sebagai ramalan pasti tanpa term premium. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji cepat: setiap kali hasil tidak masuk akal, periksa urutan `day count -> dirty price -> d(t) -> forward plot`. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan daftar ini sebagai checklist pra-rilis untuk setiap laporan riset atau proyek komputasi kurva. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lompatan 100 bps pada kurva forward tepat di tahun ke-1 hampir selalu menandakan kesalahan penyambungan basis Act/360 (T-Bills) dan Act/Act (Notes). Latihan: Identifikasi 2 kesalahan tersering saat menghitung forward swap rate.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesalahan struktural fundamental, bukan bug sintaks bahasa pemrograman.</p>
  <h4>Keterkaitan</h4><p>Memperkuat ketelitian teknis pembaca sebelum melangkah ke buku berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan plot forward rate sebagai bagian dari kendali mutu wajib.</p>
  </details>
  <details>
  <summary><h3>C. Jembatan ke Blueprint Buku 22: Duration dan Key-Rate Duration</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan keterkaitan timbal balik antara sensitivitas harga (buku 22) dan struktur kurva spot/forward (buku 23).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keterkaitan timbal balik antara sensitivitas harga (Buku 22) dan struktur kurva spot/forward (Buku 23). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Fisher-Weil duration pada kurva spot non-datar. Key-Rate Duration pada titik kunci kurva. Perbedaan pergeseran paralel vs. non-paralel. Aplikasi praktis pemetaan risiko. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{FW}} = -\frac{1}{P}\frac{\partial P(\Delta r)}{\partial \Delta r}$ memerlukan vektor kurva spot $r(t)$ dari Buku 23. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva hasil bootstrapping Bab 5-10 sebagai input langsung untuk menghitung $D_{\text{FW}}$ dan profil KRD portofolio. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pemisahan guncangan paralel vs. steepening hanya akurat bila kurva spot awal dibangun secara bersih tanpa osilasi artifisial. Latihan: Tinjau ulang Bab 13 dan 15 Blueprint Buku 22 dengan memakai tabel kurva Buku 23.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang derivasi durasi dan konveksitas yang sudah dibahas tuntas pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi lintas buku dalam Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Memakai YTM tunggal untuk menghitung sensitivitas obligasi saat kurva spot sangat curam.</p>
  </details>
  <details>
  <summary><h3>D. Jembatan ke Blueprint Buku 24: Imunisasi dan Pencocokan Arus Kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan peran kurva spot dan forward dalam menyusun strategi imunisasi fisher-weil dan cash-flow matching.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan peran kurva spot dan forward dalam menyusun strategi imunisasi Fisher-Weil dan cash-flow matching. [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Nilai sekarang liabilitas memakai $d(t)$ spesifik tenor. Imunisasi Redington vs. imunisasi Fisher-Weil. Linear programming pencocokan arus kas. Risiko pergeseran kurva non-paralel. [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat imunisasi nilai sekarang: $\sum A_t d(t) = \sum L_t d(t)$. [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Siapkan vektor faktor diskonto $d(t)$ yang konsisten sebelum menyelesaikan masalah alokasi portofolio aset-liabilitas pada Buku 24. [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ketidakcocokan kurva diskonto antara aset dan liabilitas menghasilkan ilusi surplus yang sebenarnya hanyalah artefak pemodelan. Latihan: Sebutkan mengapa durasi Fisher-Weil lebih tepat dibanding Macaulay saat kurva spot sangat menanjak.</p>
  <h4>Batas Cakupan</h4><p>Derivasi penuh dan optimasi imunisasi menjadi fokus utama Blueprint Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung menuju ronde buku berikutnya dalam Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan pencocokan durasi tunggal melindungi liabilitas dari segala pergeseran bentuk kurva.</p>
  </details>
  <details>
  <summary><h3>E. Jembatan ke Cabang 06: Pengantar Instrumen Derivatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan bagaimana kurva bebas arbitrase dan forward rate menjadi tulang punggung penetapan harga kontrak derivatif keuangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan bagaimana kurva bebas arbitrase dan forward rate menjadi tulang punggung penetapan harga kontrak derivatif keuangan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kontrak forward, futures, dan FRA. Interest Rate Swap dan swaption. Cost-of-carry pada forward saham/komoditas. Faktor diskonto bebas risiko dalam Black-Scholes. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Harga forward aset tanpa dividen: $F(0, T) = S_0 / d(T) = S_0 e^{r(T)T}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan kurva bebas risiko $d(T)$ selaras dengan jatuh tempo kontrak derivatif yang hendak dinilai. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kontrak opsi Eropa 6 bulan, tingkat bebas risiko $r$ dalam rumus Black-Scholes diambil langsung dari titik spot kontinu $r(0,5)$ kurva pasar uang. Latihan: Identifikasi 3 derivatif suku bunga yang bergantung langsung pada kurva forward Bab 7 dan Bab 13.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam derivatif dan payoff opsi dimulai pada Blueprint Buku 25 di Cabang 06.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Blueprint Buku 23 sekaligus memetakan jalur belajar pembaca ke cabang berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan suku bunga kupon par 10 tahun sebagai tingkat bebas risiko opsi bertenor 3 bulan.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Primer dan Otoritatif</h2></summary>
<p>Seluruh teori, definisi, rumus, dan prosedur dalam blueprint ini merujuk pada sumber primer dan buku rujukan akademik berikut:</p>
<ul>
  <li><strong>[S1]</strong> Macaulay, F. R. (1938). <em>Some Theoretical Problems Suggested by the Movements of Interest Rates, Bond Yields and Stock Prices in the United States since 1856</em>. National Bureau of Economic Research (NBER). URL: https://www.nber.org/books-and-chapters/some-theoretical-problems-suggested-movements-interest-rates-bond-yields-and-stock-prices-united</li>
  <li><strong>[S2]</strong> Tuckman, B., &amp; Serrat, A. (2022). <em>Fixed Income Securities: Tools for Today's Markets</em> (4th ed.). Wiley Finance. ISBN 978-1-119-83555-4 (Bab 2: Swap, Spot, and Forward Rates; Bab 4: DV01, Duration, and Convexity; Bab 5: Key-Rate Durations).</li>
  <li><strong>[S3]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6 (Bab 6: The Term Structure of Interest Rates; Bab 7: Interest Rate Sensitivity, hlm. 413-436).</li>
  <li><strong>[S4]</strong> Redington, F. M. (1952). Review of the Principles of Life-Office Valuations. <em>Journal of the Institute of Actuaries</em>, 78(3), 286-340. DOI: https://doi.org/10.1017/S0020268100052811</li>
</ul>
</details>

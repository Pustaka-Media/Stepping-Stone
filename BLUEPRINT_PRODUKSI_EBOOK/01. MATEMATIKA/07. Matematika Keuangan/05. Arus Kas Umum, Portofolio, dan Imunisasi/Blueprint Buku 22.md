<h1>Blueprint Produksi Buku 22: Duration dan Convexity</h1>

<strong>Bidang:</strong> 01. MATEMATIKA<br>
<strong>Cabang:</strong> 07. Matematika Keuangan<br>
<strong>Rumpun:</strong> 05. Arus Kas Umum, Portofolio, dan Imunisasi<br>
<strong>Identitas Berkas:</strong> Blueprint Buku 22.md<br>
<strong>Sasaran Pembaca:</strong> Mahasiswa sarjana matematika, aktuaria, dan keuangan kuantitatif; analis pendapatan tetap dan manajemen risiko tingkat pemula hingga menengah.<br>
<strong>Prasyarat Utama:</strong> Kalkulus diferensial-integral satu peubah, aljabar linear dasar, nilai waktu uang, valuasi obligasi kupon tetap dan imbal hasil (YTM), serta dasar struktur jangka suku bunga.<br>
<strong>Ringkasan Struktur:</strong> 19 Bab, 98 Subbab (5-6 subbab per bab; bervariasi antarbab).<br>
<strong>Tanggal Penyusunan / Upgrade:</strong> 2026-12-19

<p><strong>Tujuan Umum Buku:</strong> Buku ini membangun penguasaan komprehensif mengenai pengukuran sensitivitas harga instrumen pendapatan tetap terhadap perubahan suku bunga melalui durasi (Macaulay, Modified, Dollar Duration/DV01, Fisher-Weil, Effective, dan Key-Rate Duration) serta konveksitas orde kedua. Pembaca dibimbing dari derivasi kalkulus formal, perhitungan numerik terverifikasi, strategi portofolio (bullet, barbell, ladder), lindung nilai satu dan multi-faktor, hingga pemodelan komputasi dan studi kasus dekomposisi risiko multi-instrumen.</p>

<p><strong>Batas Cakupan Lintas Buku dalam Rumpun 05:</strong> Pengukuran pengembalian proyek (NPV/IRR) dibahas pada Blueprint Buku 19, pengembalian portofolio (MWR/TWR) pada Blueprint Buku 20, dan teori portofolio mean-variance/CAPM pada Blueprint Buku 21. Konstruksi dan bootstrapping kurva spot/forward secara mendalam menjadi fokus Blueprint Buku 23, sedangkan imunisasi liabilitas Redington penuh dan pencocokan arus kas (asset-liability dedication) dibahas tuntas pada Blueprint Buku 24.</p>

<p><strong>Konvensi Notasi Utama:</strong> Harga obligasi $P(y)$, kupon periodik $C$ atau tingkat kupon tahunan $c$, nilai nominal $F$, tenor $T$ tahun, frekuensi kupon $m$ kali per tahun, imbal hasil efektif tahunan $y$, imbal hasil nominal per periode $y_m = y^{(m)}/m$, arus kas waktu $t$ sebagai $CF_t$, nilai sekarang $PV_t$, bobot nilai sekarang $w_t = PV_t/P$, durasi Macaulay $D_{\text{Mac}}$, durasi modifikasi $D_{\text{mod}}$, Dollar Duration $DD$, DV01, konveksitas modifikasi $C_{\text{mod}}$, durasi Fisher-Weil $D_{\text{FW}}$, durasi efektif $D_{\text{eff}}$, dan Key-Rate Duration $KRD_k$.</p>

<h2>Daftar Bab Buku 22</h2>

<details>
<summary><h2>Bab 1: Sensitivitas Harga Obligasi terhadap Suku Bunga</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengantar alasan matematis dan ekonomis mengapa harga aset pendapatan tetap berubah berlawanan arah terhadap imbal hasil.</p>
  <details>
  <summary><h3>A. Hubungan terbalik harga-imbal hasil dan sifat kurva cekung</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan secara kualitatif dan kuantitatif hubungan fungsi harga $p(y)$ terhadap imbal hasil $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif dan kuantitatif hubungan fungsi harga $P(y)$ terhadap imbal hasil $y$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Sifat turunan pertama $P'(y) \lt 0$ untuk arus kas positif. Sifat turunan kedua $P''(y) > 0$ yang menghasilkan kurva harga-yield cembung (<em>convex</em>). Asimetri perubahan harga saat yield turun vs. naik sebesar $|\Delta y|$ sama. Implikasi bagi investor obligasi tenor panjang. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi harga: $P(y) = \sum_{t=1}^n CF_t (1+y)^{-t}$, dengan $CF_t > 0$ dan $y > -1$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi $P(y_0)$, $P(y_0 + \Delta y)$, dan $P(y_0 - \Delta y)$ secara eksak, lalu bandingkan $|\Delta P_-|$ dengan $|\Delta P_+|$ untuk melihat efek asimetri. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi nominal 1.000, kupon 8% tahunan, 5 tahun pada $y=6\%$ berharga $P_0 = 1084.25$. Saat $y=5\%$ harga naik ke 1129.88, sedangkan saat $y=7\%$ harga turun ke 1041.00. Latihan: Hitung selisih asimetri kenaikan vs. penurunan harga tersebut.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup obligasi berarus kas tetap tanpa opsi tertanam (<em>option-free bonds</em>).</p>
  <h4>Keterkaitan</h4><p>Membangun di atas valuasi obligasi Buku 14-18 dan menjadi pintu masuk definisi durasi di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan garis singgung linear selalu akurat pada guncangan suku bunga besar di atas 100 bps.</p>
  </details>
  <details>
  <summary><h3>B. Jatuh tempo nominal vs. waktu rata-rata tertimbang arus kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan mengapa tanggal jatuh tempo $t$ gagal mencerminkan risiko suku bunga sesungguhnya bagi obligasi berkupon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan mengapa tanggal jatuh tempo $T$ gagal mencerminkan risiko suku bunga sesungguhnya bagi obligasi berkupon. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbedaan obligasi <em>zero-coupon</em> dan obligasi berkupon dengan tenor $T$ sama. Kupon mempercepat pengembalian nilai sehingga memendekkan eksposur waktu efektif. Definisi bobot nilai sekarang $w_t = PV(CF_t) / P$. Syarat $\sum w_t = 1$ dan $w_t \ge 0$. [S1] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot arus kas: $w_t = CF_t (1+y)^{-t} / P(y)$, dengan $0 \le w_t \le 1$ dan $\sum_{t=1}^n w_t = 1$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai sekarang tiap arus kas, bagi masing-masing dengan harga total $P$, lalu periksa bahwa seluruh bobot berjumlah tepat 1. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi 5 tahun kupon 8% ($y=6\%$, $P=1084.25$), pokok plus kupon terakhir menyumbang bobot terbesar sedangkan 4 kupon awal masing-masing menyumbang sekitar 6-7%. Latihan: Bandingkan bobot tersebut dengan <em>zero-coupon</em> 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku apabila terdapat arus kas negatif di tengah tenor yang melanggar syarat $w_t \ge 0$.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan definisi formal durasi Macaulay pada Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua obligasi berjatuh tempo 10 tahun memiliki kepekaan bunga yang sama tanpa memperhatikan besaran kupon.</p>
  </details>
  <details>
  <summary><h3>C. Kebutuhan metrik risiko orde pertama dan orde kedua</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan posisi durasi (orde pertama), dv01 (skala rupiah), dan konveksitas (orde kedua) dalam ekspansi deret taylor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan posisi durasi (orde pertama), DV01 (skala rupiah), dan konveksitas (orde kedua) dalam ekspansi deret Taylor. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Deret Taylor orde dua untuk $\Delta P / P$ terhadap $\Delta y$. Peran durasi sebagai kemiringan lokal pada titik $y_0$. Peran konveksitas sebagai koreksi kelengkungan. Kapan aproksimasi orde satu cukup vs. kapan wajib orde dua. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Ekspansi Taylor: $\Delta P / P \approx -D_{\text{mod}} \Delta y + 0{,}5 C (\Delta y)^2$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan ukuran perubahan $\Delta y$ yang diuji. Untuk $|\Delta y| \le 25$ bps suku orde pertama biasanya memadai; untuk guncangan besar sertakan suku konveksitas. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $P_0=1084.25$, $D_{\text{mod}}=4.0964$, $C=22.0500$, perubahan $\Delta y=+0{,}01$ memberi prediksi orde satu -4.10% dan orde dua -3.99%. Latihan: Hitung galat terhadap perubahan harga eksak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran paralel kurva imbal hasil; pergeseran non-paralel dikaji pada Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta jalan konseptual bagi seluruh Bab 2 sampai Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi suku konveksitas dengan faktor 2 pada rumus ekspansi Taylor orde dua.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan risiko harga (price risk) dan risiko reinvestasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan mekanisme saling meniadakan antara penurunan harga obligasi dan peningkatan hasil reinvestasi kupon saat suku bunga naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme saling meniadakan antara penurunan harga obligasi dan peningkatan hasil reinvestasi kupon saat suku bunga naik. [S4] [S3]</p>
  <h4>Poin bahasan</h4><p>Skenario bunga naik: rugi modal di depan, untung bunga kupon di belakang. Skenario bunga turun: untung modal di depan, rugi reinvestasi kupon di belakang. Pengertian titik impas horizon investasi $H = D_{\text{Mac}}$. Kaitannya dengan konsep imunisasi klasik Redington. [S4] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Total kekayaan akhir di horizon $H$: $W_H(y) = P(y)(1+y)^H$. Nilai minimum terjadi saat $W_H'(y)=0 \iff H = D_{\text{Mac}}$. [S4] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kekayaan akhir obligasi di akhir tahun ke-$H$ untuk tiga skenario yield ($y_0-1\%, y_0, y_0+1\%$) guna melihat konvergensi di sekitar $H=D_{\text{Mac}}$. [S4] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk obligasi 5 tahun kupon 8% ($D_{\text{Mac}}=4.3422$ th), investor berhorizon sekitar 4.34 tahun terlindungi dari pergeseran kecil paralel di sekitar $y=6\%$. Latihan: Hitung $W_4(5\%)$ dan $W_4(7\%)$ untuk membandingkan selisihnya.</p>
  <h4>Batas Cakupan</h4><p>Teori imunisasi penuh multi-liabilitas dan *cash flow matching* dikaji terpisah pada Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep sensitivitas Bab 1 dengan jembatan ke imunisasi di Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mengira durasi hanya mengukur risiko penurunan harga jangka pendek tanpa relevansi terhadap kestabilan nilai akumulasi jangka menengah.</p>
  </details>
  <details>
  <summary><h3>E. Konvensi satuan tahun dan basis pengmajemukan yield</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan satuan waktu seragam (tahun) serta membedakan yield efektif tahunan $y$ dari yield nominal semesteran $y^{(2)}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan satuan waktu seragam (tahun) serta membedakan yield efektif tahunan $y$ dari yield nominal semesteran $y^{(2)}$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Durasi Macaulay selalu bersatuan waktu (tahun atau periode). Konversi wajib: $D_{\text{tahun}} = D_{\text{periode}} / m$. Hubungan $D_{\text{mod}}$ terhadap basis majemuk: $D_{\text{Mac}} / (1 + y^{(m)}/m)$. Penulisan konsisten satuan <em>years</em> vs. <em>semiannual periods</em>. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pembayaran $m$ kali/tahun dengan yield nominal $y^{(m)}$: $D_{\text{Mac}}^{\text{(tahun)}} = (1/m) \sum_{k=1}^{n} k w_k$ dan $D_{\text{mod}} = D_{\text{Mac}}^{\text{(tahun)}} / (1 + y^{(m)}/m)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung dahulu durasi dalam satuan periode pembayaran ($k$), lalu bagi dengan $m$ agar kembali ke satuan tahun. Periksa bahwa $D_{\text{Mac}} \le T$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 10 tahun kupon 6% semesteran pada $y^{(2)}=6\%$ ($y_m=3\%$) memiliki $D_{\text{Mac}} = 7.6619$ tahun dan $D_{\text{mod}} = 7.4387$ tahun. Latihan: Nyatakan durasi Macaulay tersebut dalam satuan semester.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konversi basis hari aktual (*ACT/ACT* vs. *30/360*) untuk obligasi di antara tanggal kupon.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar notasi wajib di seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Membagi $D_{\text{Mac}}$ dengan $(1 + y^{(2)})$ alih-alih $(1 + y^{(2)}/2)$ saat obligasi membayar kupon dua kali setahun.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Durasi Macaulay: Definisi Formal dan Interpretasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas definisi asli Macaulay (1938), sifat matematis bobot nilai sekarang, serta perhitungannya untuk berbagai jenis arus kas.</p>
  <details>
  <summary><h3>A. Definisi dan rumus umum durasi Macaulay</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan durasi macaulay sebagai rata-rata tertimbang waktu penerimaan arus kas dengan bobot nilai sekarang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan durasi Macaulay sebagai rata-rata tertimbang waktu penerimaan arus kas dengan bobot nilai sekarang. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Latar belakang historis karya Frederick Macaulay (1938). Notasi baku $D_{\text{Mac}}(y)$ dan bentuk penjumlahan eksak. Interpretasi sebagai pusat massa garis waktu nilai sekarang. Sifat batas bawah $D_{\text{Mac}} \ge t_{\text{awal}}$ dan batas atas $D_{\text{Mac}} \le T$. [S1] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi Macaulay: $D_{\text{Mac}} = \sum t CF_t (1+y)^{-t} / \sum CF_t (1+y)^{-t} = -(1+y) P'(y)/P(y)$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat tabel 4 kolom ($t$, $CF_t$, $PV_t$, $t \cdot PV_t$), jumlahkan kolom ketiga untuk memperoleh $P$ dan kolom keempat untuk pembilang, lalu bagi pembilang dengan $P$. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi nominal 1.000, kupon 8% tahunan, 5 tahun pada $y=6\%$ menghasilkan $D_{\text{Mac}} = 4.3422$ tahun. Latihan: Hitung $D_{\text{Mac}}$ bila kupon dinaikkan menjadi 10% pada $y=6\%$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya tepat untuk arus kas diskret deterministik; opsi pelunasan dini dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan konsep bobot Bab 1B ke dalam bentuk matematis baku.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai nominal $CF_t$ tanpa didiskontokan sebagai bobot rata-rata waktu.</p>
  </details>
  <details>
  <summary><h3>B. Durasi Macaulay untuk obligasi zero-coupon dan pembayaran tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa untuk instrumen berarus kas tunggal pada waktu $t$, durasi macaulay selalu tepat sama dengan $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa untuk instrumen berarus kas tunggal pada waktu $T$, durasi Macaulay selalu tepat sama dengan $T$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Penghapusan faktor $F(1+y)^{-T}$ pada pembilang dan penyebut. Ketidakbergantungan $D_{\text{Mac}}$ terhadap suku bunga $y$ pada <em>zero-coupon</em>. Contoh instrumen: Treasury Bills, STRIPS, dan deposito diskonto. Implikasi sebagai batas atas durasi obligasi tenor $T$. [S1] [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk arus kas tunggal $F$ di waktu $T$: $D_{\text{Mac}} = T$ dan $D_{\text{mod}} = T / (1+y)$. [S1] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Langsung tetapkan $D_{\text{Mac}} = T$ tanpa perlu membuat tabel penjumlahan, lalu bagi dengan $(1+y^{(m)}/m)$ untuk durasi modifikasi. [S1] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi <em>zero-coupon</em> 10 tahun pada $y=6\%$ efektif memiliki $D_{\text{Mac}} = 10{,}0000$ tahun dan $D_{\text{mod}} = 10/1{,}06 = 9{,}4340$. Latihan: Tentukan $D_{\text{mod}}$ jika $y^{(2)}=6\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup obligasi dengan indeksasi inflasi di mana nominal $F$ berubah.</p>
  <h4>Keterkaitan</h4><p>Menjadi kasus jangkar paling sederhana bagi teorema batas Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mengira durasi modifikasi <em>zero-coupon</em> juga sama dengan $T$; padahal $D_{\text{mod}} = T/(1+y) \lt T$ selama $y > 0$.</p>
  </details>
  <details>
  <summary><h3>C. Durasi Macaulay untuk perpetuitas dan konsol</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan bentuk tertutup $d_{\text{mac}} = (1+y)/y$ bagi arus kas tak terhingga seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan bentuk tertutup $D_{\text{Mac}} = (1+y)/y$ bagi arus kas tak terhingga seragam. [S3] [S1]</p>
  <h4>Poin bahasan</h4><p>Penurunan melalui turunan pertama rumus $P = C/y$. Durasi perpetuitas bernilai berhingga meski tenornya tak terhingga. Perbandingan perpetuitas biasa ($1+1/y$) vs. perpetuitas di muka ($1/y$). Dampak penurunan suku bunga menuju nol terhadap lonjakan durasi konsol. [S3] [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk perpetuitas biasa ($CF_t = C$ untuk $t=1,2,\dots$): $D_{\text{Mac}} = (1+y)/y$ dan $D_{\text{mod}} = 1/y$. [S3] [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan langsung $1/y + 1$ untuk perpetuitas akhir periode dan $1/y$ untuk awal periode. Pastikan $y$ per periode pembayaran sebelum dibagi $m$. [S3] [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Perpetuitas tahunan pada $y=5\%$ memiliki $D_{\text{Mac}} = 21$ tahun dan $D_{\text{mod}} = 20$ tahun. Bila $y$ turun ke 2,5%, durasi Macaulay melonjak menjadi 41 tahun. Latihan: Hitung $D_{\text{Mac}}$ (tahun) untuk perpetuitas kuartalan pada $y^{(4)}=8\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk perpetuitas bernominal konstan tanpa pertumbuhan.</p>
  <h4>Keterkaitan</h4><p>Memperlihatkan batas asimtotik durasi obligasi sangat panjang saat $n \to \infty$.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan durasi perpetuitas bernilai tak terhingga hanya karena waktu jatuh temponya tak terhingga.</p>
  </details>
  <details>
  <summary><h3>D. Durasi Macaulay untuk anuitas tetap (level annuity)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan identitas $(ia)_{\overline{n}|i} / a_{\overline{n}|i}$ untuk menghitung durasi anuitas biasa dan cicilan pinjaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan identitas $(Ia)_{\overline{n}|i} / a_{\overline{n}|i}$ untuk menghitung durasi anuitas biasa dan cicilan pinjaman. [S3] [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi anuitas meningkat $(Ia)_{\overline{n}|i} = (\ddot{a}_{\overline{n}|i} - n v^n)/i$. Rumus tertutup durasi anuitas biasa berjangka $n$. Perbedaan profil durasi pinjaman amortisasi dan obligasi <em>bullet</em>. Aplikasi pada penilaian kewajiban pensiun berjangka pasti. [S3] [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi Macaulay anuitas biasa $n$ periode: $D_{\text{Mac}} = (\ddot{a}_{\overline{n}|i} - n v^n) / (i \cdot a_{\overline{n}|i})$. [S3] [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $a_{\overline{n}|i}$, kalikan $(1+i)$ untuk $\ddot{a}_{\overline{n}|i}$, kurangkan $n v^n$, lalu bagi dengan $i \cdot a_{\overline{n}|i}$. [S3] [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Anuitas tahunan 5 tahun pada $i=6\%$ memiliki $a_{\overline{5}}=4{,}21236$, $\ddot{a}_{\overline{5}}=4{,}46511$, $5v^5=3{,}73629$, sehingga $D_{\text{Mac}} = 2{,}8838$ tahun. Latihan: Hitung durasi anuitas 10 tahun pada $i=6\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas anuitas bertumbuh aritmetika penuh selain kasus dasar $(Ia)$.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori anuitas Buku 06-07 dengan sensitivitas suku bunga.</p>
  <h4>Kesalahan umum</h4><p>Menaksir durasi anuitas 5 tahun sebagai $2{,}5$ tahun tanpa memperhitungkan faktor diskonto yang menarik bobot ke awal.</p>
  </details>
  <details>
  <summary><h3>E. Rumus tertutup durasi Macaulay untuk obligasi par dan berkupon umum</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan formula ringkas untuk obligasi yang diperdagangkan tepat pada nilai par ($p = f$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan formula ringkas untuk obligasi yang diperdagangkan tepat pada nilai par ($P = F$). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penyederhanaan drastis saat kupon tepat sama dengan yield ($c = y$): $D_{\text{Mac}} = \ddot{a}_{\overline{n}|y}$. Rumus tertutup umum untuk obligasi kupon non-par. Kecepatan hitung saat membandingkan puluhan seri obligasi pemerintah. Validasi silang dengan penjumlahan manual Bab 2A. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk obligasi par ($c = y$) berfrekuensi $m$: $D_{\text{Mac}}^{\text{(tahun)}} = \ddot{a}_{\overline{n}|y_m} / m$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji dulu apakah $c = y$. Jika ya, langsung pakai rumus $\ddot{a}_{\overline{n}|y_m}/m$ tanpa menyusun tabel arus kas. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi par 10 tahun kupon 6% semesteran ($y^{(2)}=6\%, y_m=3\%, n=20$) memberi $D_{\text{Mac}} = 7.6619$ tahun. Latihan: Buktikan nilainya mendekati 17,1686 tahun saat $n \to \infty$.</p>
  <h4>Batas Cakupan</h4><p>Formula par hanya berlaku tepat pada tanggal pembayaran kupon (tanpa bunga akrual).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dengan alat hitung kilat sebelum membahas durasi modifikasi di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $a_{\overline{n}|y_m}$ (anuitas biasa) alih-alih $\ddot{a}_{\overline{n}|y_m}$ (anuitas di muka) pada rumus cepat obligasi par.</p>
  </details>
  <details>
  <summary><h3>F. Interpretasi horizon impas (break-even holding period) durasi Macaulay</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa pada horizon investasi sama dengan $d_{\text{mac}}$, perubahan harga dan perubahan nilai reinvestasi kupon saling meniadakan secara orde pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa pada horizon investasi sama dengan $D_{\text{Mac}}$, perubahan harga dan perubahan nilai reinvestasi kupon saling meniadakan secara orde pertama. [S1] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Nilai masa depan kumulatif $FV(H) = P(y)(1+y)^H$. Keseimbangan price risk dan reinvestment risk. Pergeseran sekali $\Delta y$ tepat setelah pembelian. Kaitan langsung dengan teorema imunisasi lokal. [S1] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Turunan $FV(H)$ terhadap $y$: $\frac{d FV(H)}{dy} = P'(y)(1+y)^H + H P(y)(1+y)^{H-1} = P(y)(1+y)^{H-1}(H - D_{\text{Mac}}) = 0$ saat $H = D_{\text{Mac}}$. [S1] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai akhir akumulasi kupon reinvestasi ditambah harga jual obligasi 5 tahun pada $H = D_{\text{Mac}}$ untuk skenario $y-50$ bps, $y$, dan $y+50$ bps. [S1] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi 5 tahun kupon 8% ($y=6\%$, $D_{\text{Mac}}=4,3212$ th), total kekayaan akhir pada $H=4,3212$ th hampir tidak berubah untuk guncangan $\pm 50$ bps. Latihan: Verifikasi besarnya selisih terhadap $y=6\%$ pada $H=3$ th dibanding $H=D_{\text{Mac}}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk satu kali pergeseran paralel kecil di awal periode; perubahan berulang memerlukan rebalancing.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual utama dari Bab 2 menuju imunisasi Redington pada Blueprint Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa $H = D_{\text{Mac}}$ menjamin kekebalan total pada perubahan suku bunga berulang tanpa penyesuaian ulang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Durasi Modifikasi dan Aproksimasi Harga Orde Pertama</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan durasi modifikasi sebagai elastisitas harga terhadap perubahan imbal hasil absolut.</p>
  <details>
  <summary><h3>A. Definisi dan penurunan durasi modifikasi dari turunan pertama</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan hubungan $d_{\text{mod}} = -p'(y)/p(y) = d_{\text{mac}}/(1+y_m)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hubungan $D_{\text{mod}} = -P'(y)/P(y) = D_{\text{Mac}}/(1+y_m)$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penurunan kalkulus langsung atas $P(y) = \sum CF_t (1+y)^{-t}$. Tafsiran $D_{\text{mod}}$ sebagai persentase perubahan harga per kenaikan 100 bps yield. Tanda minus dipasang agar $D_{\text{mod}} > 0$ untuk obligasi biasa. Penerapan fungsi <code>MDURATION</code> di Excel/Google Sheets. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi modifikasi: $D_{\text{mod}} = -P'(y)/P(y) = D_{\text{Mac}} / (1 + y_m)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $D_{\text{Mac}}$ (dalam tahun), lalu bagi dengan $(1 + y/m)$. Kalikan dengan $-\Delta y$ untuk taksiran persentase perubahan harga. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari Bab 2A ($D_{\text{Mac}}=4.3422$, $y=6\%$ tahunan), diperoleh $D_{\text{mod}}=4.0964$. Setiap kenaikan yield +100 bps menurunkan harga sekitar 4.10%. Latihan: Taksir persentase kenaikan harga jika yield turun 50 bps.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku tepat pada obligasi beropsi karena arus kas ikut berubah saat $y$ bergerak (lihat Bab 14).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan langsung Bab 2 ke ukuran kepekaan harga utama pasar obligasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $D_{\text{Mac}}$ langsung tanpa dibagi $(1+y_m)$ di dalam rumus $\Delta P/P \approx -D \Delta y$.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi linier perubahan harga dan batas galatnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur seberapa jauh aproksimasi orde pertama meleset dari perubahan harga eksak untuk berbagai besarnya $\delta y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur seberapa jauh aproksimasi orde pertama meleset dari perubahan harga eksak untuk berbagai besarnya $\Delta y$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Rumus $\Delta P \approx -D_{\text{mod}} \cdot P \cdot \Delta y$. Garis singgung selalu berada di bawah kurva harga-yield. Besaran galat relatif untuk $\Delta y = 10, 50, 100, 200$ bps. Kriteria kapan wajib naik ke koreksi konveksitas. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Galat linear: $e_1(\Delta y) = P_{\text{eksak}}(y_0+\Delta y) - P_0(1 - D_{\text{mod}} \Delta y) > 0$ untuk kurva cembung. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung harga eksak baru dan taksiran linear pada $\Delta y = +0{,}001, +0{,}01, +0{,}02$, lalu catat selisih absolut maupun persentase galatnya. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $P_0=1084.25$ dan $\Delta y=+0{,}01$, taksiran linear memprediksi 1039.83, sedangkan harga eksak 1041.00. Latihan: Ulangi untuk $\Delta y=+0{,}02$.</p>
  <h4>Batas Cakupan</h4><p>Arah tanda galat selalu positif hanya bagi obligasi non-opsi dengan seluruh arus kas positif.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan motivasi matematis langsung untuk bab konveksitas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hasil aproksimasi linear sebagai harga pasar eksak tanpa mengecek galat saat suku bunga bergerak >100 bps.</p>
  </details>
  <details>
  <summary><h3>C. Elastisitas harga terhadap perubahan faktor diskonto</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghubungkan durasi macaulay dengan elastisitas terhadap $(1+y)$ dibanding durasi modifikasi terhadap $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan durasi Macaulay dengan elastisitas terhadap $(1+y)$ dibanding durasi modifikasi terhadap $y$. [S3] [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi elastisitas logaritmik $-d\ln P / d\ln(1+y)$. Kesetaraan eksak durasi Macaulay dan elastisitas terhadap $1+y$. Hubungan dengan pengmajemukan kontinu ($D_{\text{Mac}} = D_{\text{mod}}$). Penggunaan praktis pada permodelan ekonomi makro. [S3] [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Pada pengmajemukan kontinu ($\delta = \ln(1+y)$), berlaku $-P'(\delta)/P = D_{\text{Mac}}$. [S3] [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $D_{\text{Mac}}$ saat pergeseran suku bunga dinyatakan dalam perubahan relatif faktor $(1+y)$ atau laju bunga kontinu $\Delta \delta$. [S3] [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika faktor $1+y$ naik 1% (dari 1,06 menjadi 1,0706), taksiran penurunan harga adalah $-D_{\text{Mac}} \times 1\%$. Latihan: Verifikasi kesesuaiannya terhadap rumus modifikasi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi diferensial; aplikasi stokastik tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Memperdalam intuisi kalkulus di balik Bab 2 dan Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan perubahan $\Delta y$ absolut dengan perubahan relatif $\Delta y / y$.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi DURATION dan MDURATION pada lembar kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memvalidasi perhitungan manual durasi menggunakan fungsi bawaan excel/google sheets beserta syarat argumennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi perhitungan manual durasi menggunakan fungsi bawaan Excel/Google Sheets beserta syarat argumennya. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Sintaks <code>DURATION(settlement, maturity, coupon, yld, frequency, basis)</code>. Sintaks <code>MDURATION(settlement, maturity, coupon, yld, frequency, basis)</code>. Fungsi mensyaratkan tanggal kalender nyata. Pilihan argumen <code>basis=0</code> (30/360) vs. <code>basis=1</code> (ACT/ACT). [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio identitas: <code>MDURATION = DURATION / (1 + yld / frequency)</code>. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tanggal <code>settlement</code> tepat pada tanggal kupon agar hasil fungsi cocok tepat dengan rumus integer $n=5$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: <code>=MDURATION(DATE(2026,1,1), DATE(2031,1,1), 0.08, 0.06, 1, 0)</code> menghasilkan <code>4.0964</code>. Latihan: Jalankan untuk obligasi semesteran 10 tahun Bab 1E.</p>
  <h4>Batas Cakupan</h4><p>Fungsi bawaan hanya akurat untuk obligasi kupon tetap reguler tanpa opsi.</p>
  <h4>Keterkaitan</h4><p>Memberikan alat cek silang praktis sebelum merakit skedul besar.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai nominal kupon (80) ke argumen <code>coupon</code> yang seharusnya berbentuk rasio desimal (0,08).</p>
  </details>
  <details>
  <summary><h3>E. Perbedaan durasi pada tanggal kupon vs. di antara tanggal kupon</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menguraikan efek <em>clean price</em> vs. <em>dirty price</em> terhadap nilai durasi tepat sesudah kupon dibayar dibanding beberapa bulan kemudian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan efek <em>clean price</em> vs. <em>dirty price</em> terhadap nilai durasi tepat sesudah kupon dibayar dibanding beberapa bulan kemudian. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penurunan durasi secara bertahap (<em>sawtooth pattern</em>) di antara tanggal kupon. Lonjakan kecil durasi tepat saat kupon dibayarkan. Kewajiban selalu memakai <em>dirty price</em> sebagai penyebut durasi. Koreksi waktu pecahan $t_k = k - \alpha$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk pecahan $\alpha \in [0,1)$ sesudah kupon terakhir: $P_{\text{kotor}} = P_{\text{bersih}} + AI$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan bunga akrual $AI$ ke harga pasar bersih sebelum menghitung bobot $w_k$, dan kurangi seluruh indeks waktu dengan pecahan $\alpha$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tepat sesudah kupon terbayar, arus kas terpendek melompat ke $t=1$ periode sehingga durasi naik sedikit. Latihan: Hitung $D_{\text{Mac}}$ obligasi 5 tahun ketika tersisa 4,5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbedaan konvensi bunga akrual antar pasar obligasi negara.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dengan pemahaman detail waktu nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <em>clean price</em> sebagai penyebut dalam rumus durasi sehingga membesar-besarkan angka durasi secara keliru.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Dollar Duration, DV01, dan Risiko Moneter Absolut</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan durasi persentase menjadi sensitivitas moneter absolut per basis point (DV01/PVBP) untuk keperluan hedging.</p>
  <details>
  <summary><h3>A. Definisi dollar duration dan DV01 (PVBP)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung perubahan harga dalam satuan moneter untuk setiap perubahan imbal hasil sebesar 1 bps (0,01%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan harga dalam satuan moneter untuk setiap perubahan imbal hasil sebesar 1 bps (0,01%). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi <em>dollar duration</em> $DD = -P'(y) = D_{\text{mod}} \cdot P$. Definisi <em>DV01</em> $= DD \times 0{,}0001$. Bentuk selisih tengah simetris: $(P_- - P_+)/2$. Penggunaan praktis pada meja perdagangan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Analitik: $DV01 = D_{\text{mod}} \cdot P \cdot 10^{-4}$. Numerik: $DV01 = (P(y - 1\text{ bps}) - P(y + 1\text{ bps}))/2$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan durasi modifikasi dengan harga penuh posisi (bukan par!), lalu kalikan $0{,}0001$. Cocokkan terhadap beda harga simetris $\pm 1$ bps. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Posisi nominal 1.000 pada Bab 1A ($P=1084.25, D_{\text{mod}}=4.0964$) memiliki $DV01=0.4442$. Latihan: Hitung DV01 numerik menggunakan selisih harga $\pm 1$ bps.</p>
  <h4>Batas Cakupan</h4><p>Mencakup obligasi tunggal dan skala posisi; penjumlahan DV01 portofolio dibahas di Bab 9.</p>
  <h4>Keterkaitan</h4><p>Mengubah ukuran relatif Bab 3 menjadi unit moneter yang siap dipakai dalam lindung nilai Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $D_{\text{mod}}$ dengan nilai par alih-alih nilai pasar kotor ($P$) ketika menghitung DV01.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan aditif DV01 dibanding durasi dalam lindung nilai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan bahwa dv01 dapat langsung dijumlahkan atau dikurangkan lintas posisi termasuk posisi <em>short</em> dan <em>swap</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa DV01 dapat langsung dijumlahkan atau dikurangkan lintas posisi termasuk posisi <em>short</em> dan <em>swap</em>. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Durasi tidak terdefinisi pada instrumen dengan $P = 0$. Sifat linear penuh: $DV01_{\text{port}} = \sum N_j DV01_j$. Penentuan rasio lindung nilai: $N_H = -DV01_{\text{aset}} / DV01_H$. Penerapan pada portofolio <em>long-short</em>. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi netral durasi moneter: $DV01_{\text{aset}} + N_H \cdot DV01_H = 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung DV01 masing-masing instrumen per unit kontrak, lalu tentukan jumlah unit $N_H$ yang menetralkan total DV01 menjadi nol. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila aset memiliki DV01 Rp50 juta dan instrumen hedge Rp2,5 juta per unit, posisi <em>short</em> tepat 20 unit membuat DV01 bersih menjadi nol. Latihan: Hitung unit hedge bila DV01 aset Rp35 juta dan hedge Rp4 juta.</p>
  <h4>Batas Cakupan</h4><p>Rasio ini hanya melindungi dari pergeseran paralel kecil; risiko kelengkungan dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan teknik konstruksi <em>hedge ratio</em> penuh pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan perbandingan nominal par ($L_1/L_2$) untuk lindung nilai tanpa menyamakan DV01 kedua instrumen.</p>
  </details>
  <details>
  <summary><h3>C. BPV (Basis Point Value) per nominal standar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menstandarkan pelaporan risiko suku bunga ke basis ukuran tiket pasar agar mudah dibandingkan antar seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menstandarkan pelaporan risiko suku bunga ke basis ukuran tiket pasar agar mudah dibandingkan antar seri. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Konvensi kuotasi DV01 per 100 par, per 1.000 par, atau per 1 juta par. Obligasi premium tampak memiliki DV01 per par lebih tinggi. Penerapan tabel risiko harian per seri SUN/Treasury. Konversi cepat antar skala posisi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$DV01_{\text{per } M} = (M/F) \cdot D_{\text{mod}} \cdot P \cdot 10^{-4}$, dengan $M$ nominal standar. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Normalisasikan harga dan DV01 ke basis 100 atau 1 juta par sebelum menampilkan tabel komparasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika DV01 per 1.000 par adalah 0.4442, maka per 1.000.000 par nilainya 444.16. Latihan: Bandingkan DV01 per 1 juta par Kasus A vs. Kasus B.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran paralel seragam di semua tenor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi definisi Bab 4A dengan konvensi pelaporan profesional.</p>
  <h4>Kesalahan umum</h4><p>Salah membaca kuotasi DV01 per 100 par sebagai per 1.000 par.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas harga bersih vs. kotor terhadap yield</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa perubahan moneter harga bersih dan harga kotor tepat sama pada tanggal tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa perubahan moneter harga bersih dan harga kotor tepat sama pada tanggal tetap. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Identitas $P_{\text{kotor}} = P_{\text{bersih}} + AI$. Bunga akrual $AI$ tidak bergantung pada imbal hasil $y$, sehingga $d(AI)/dy = 0$. Kesamaan eksak $DV01_{\text{bersih}} = DV01_{\text{kotor}}$. Durasi relatif berbeda sedikit antara pembagi bersih dan kotor. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Karena $\partial AI / \partial y = 0$, maka $\partial P_{\text{bersih}} / \partial y = \partial P_{\text{kotor}} / \partial y$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi bahwa menggunakan harga bersih atau kotor tidak mengubah nominal DV01 selama harga kotor menjadi dasar turunan nilai sekarang. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi bernilai bersih 980 dan $AI=20$ turun 5 saat yield naik, memotong harga bersih ke 975 dan kotor ke 995. Latihan: Tunjukkan pengaruhnya terhadap $D_{\text{mod}}$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi tanggal evaluasi tetap.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3E ke pengukuran moneter Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung turunan bunga akrual terhadap perubahan yield.</p>
  </details>
  <details>
  <summary><h3>E. Membuat kalkulator DV01 dinamis di lembar kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun blok perhitungan otomatis yang menampilkan $p$, $d_{\text{mac}}$, $d_{\text{mod}}$, $dd$, dan $dv01$ baik analitik maupun beda hingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun blok perhitungan otomatis yang menampilkan $P$, $D_{\text{Mac}}$, $D_{\text{mod}}$, $DD$, dan $DV01$ baik analitik maupun beda hingga. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kolom selisih <code>(P_down - P_up) / 2</code> untuk cek silang. Input parameter guncangan $\Delta y$ dinamis. Peringatan bila selisih analitik dan numerik $>0{,}1\%$. Pemanfaatan untuk memantau limit risiko harian. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konsistensi: $|DV01_{\text{analitik}} - DV01_{\text{numerik}}| / DV01_{\text{numerik}} \le 10^{-3}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $P(y_0 - 0{,}0001)$ dan $P(y_0 + 0{,}0001)$ memakai fungsi <code>PV</code>, lalu bandingkan dengan <code>MDURATION * P * 0.0001</code>. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi 5 tahun kupon 8% ($y=6\%$), kedua metode cocok hingga 4 desimal. Latihan: Tambahkan baris untuk guncangan +50 bps dan -50 bps.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk instrumen tanpa opsi tertanam.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 sebelum membahas faktor penentu durasi di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan beda maju satu arah alih-alih beda tengah simetris sehingga memasukkan bias konveksitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Faktor Penentu Besarnya Durasi Obligasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji secara sistematis bagaimana tenor $T$, kupon $c$, yield $y$, dan frekuensi $m$ menggerakkan durasi.</p>
  <details>
  <summary><h3>A. Pengaruh jatuh tempo $T$ dan anomali deep-discount</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan kapan perpanjangan tenor menaikkan durasi dan mengungkap kasus khusus obligasi diskon dalam berumur sangat panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kapan perpanjangan tenor menaikkan durasi dan mengungkap kasus khusus obligasi diskon dalam berumur sangat panjang. [S3] [S2]</p>
  <h4>Poin bahasan</h4><p>Kecenderungan umum: $T$ lebih panjang menaikkan durasi. Anomali: pada obligasi diskon dalam ($c \ll y$) tenor sangat panjang, durasi sempat melampaui $1+1/y$ lalu turun kembali. Perbandingan kurva $D_{\text{Mac}}(T)$ untuk par, premium, dan diskon. Muncul pada tenor sangat panjang (>30-50 tahun). [S3] [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk obligasi par/premium ($c \ge y$), $\partial D_{\text{Mac}} / \partial T > 0$ selalu berlaku. [S3] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva durasi untuk $T=5, 10, 20, 30, 50, 100$ tahun pada tiga kupon berbeda ($c=2\%, 6\%, 10\%$ pada $y=6\%$). [S3] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi kupon 2% pada $y=10\%$ memiliki batas asimtotik 11 tahun namun sempat melewatinya di sekitar $T=30\text{--}50$ tahun. Latihan: Hitung durasi pada $T=20, 40, 80$ tahun untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Anomali ini jarang terjadi pada obligasi ritel standar bertenor $\le 15$ tahun.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman batas atas durasi Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan secara mutlak bahwa semakin panjang tenor maka durasi pasti selalu semakin tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh tingkat kupon $c$ terhadap durasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan hubungan terbalik antara besaran kupon dan durasi pada tenor serta imbal hasil tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan hubungan terbalik antara besaran kupon dan durasi pada tenor serta imbal hasil tetap. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Kupon besar menarik lebih banyak arus kas ke periode awal. Kupon 0% memberi durasi tertinggi ($D_{\text{Mac}} = T$). Obligasi kupon tinggi lebih kebal terhadap kenaikan suku bunga. Dampak pemilihan seri di masa kenaikan suku bunga. [S1] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $T$ dan $y$ tetap berlaku $\partial D_{\text{Mac}} / \partial c \lt 0$ pada setiap $y > 0$. [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tiga obligasi bertenor sama (10 tahun, $y=6\%$) dengan kupon 0%, 4%, dan 10%. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $T=10, y=6\%$, kupon 0% memberi 10,00 tahun; kupon 6% memberi 7,69 tahun; kupon 10% turun di bawah 7 tahun. Latihan: Cari kupon minimum agar durasi di bawah 7 tahun.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku saat dibandingkan <em>ceteris paribus</em> ($T$ dan $y$ sama).</p>
  <h4>Keterkaitan</h4><p>Menerapkan bobot nilai sekarang Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Mengira obligasi kupon tinggi lebih berisiko karena nilai nominal kuponnya lebih besar.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh tingkat imbal hasil $y$ terhadap durasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa kenaikan suku bunga $y$ selalu menurunkan durasi macaulay obligasi arus kas positif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa kenaikan suku bunga $y$ selalu menurunkan durasi Macaulay obligasi arus kas positif. [S3] [S2]</p>
  <h4>Poin bahasan</h4><p>Pendiskontoan kuat menggeser bobot ke arus kas awal. Hubungan turunan durasi terhadap yield dengan varians waktu. Kepekaan harga relatif berkurang saat yield melonjak tinggi. Pengecualian pada <em>zero-coupon</em> di mana $D_{\text{Mac}} = T$ konstan. [S3] [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Identitas diferensial: $d D_{\text{Mac}} / dy = -\text{Var}_w(t) / (1 + y) \le 0$. [S3] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $D_{\text{Mac}}$ untuk satu obligasi kupon tetap pada $y=3\%, 6\%, 9\%, 12\%$ untuk melihat penurunan monotonnya. [S3] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 10 tahun kupon 6% berdurasi lebih panjang pada yield 3% dibanding yield 9%. Latihan: Hitung selisih $D_{\text{Mac}}$ antara $y=4\%$ dan $y=8\%$ untuk obligasi Bab 1A.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk obligasi beropsi di mana efek konveksitas negatif bisa mendominasi (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sifat turunan durasi dengan varians waktu di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengira durasi adalah konstanta tetap yang tidak berubah saat yield pasar bergerak.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh frekuensi pembayaran kupon $m$ terhadap durasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis mengapa mempercepat frekuensi kupon sedikit menurunkan durasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mengapa mempercepat frekuensi kupon sedikit menurunkan durasi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pembayaran setengah kupon 6 bulan lebih awal menurunkan rata-rata waktu arus kas. Efek perubahan $m$ jauh lebih kecil daripada $T$ atau $c$. Perbandingan $m=1, 2, 4$ pada tingkat bunga efektif tahunan yang sama. Kesesuaian dengan konversi Bab 1E. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $y_{\text{eff}}$ sama berlaku $D_{\text{Mac}}(m=2) \lt D_{\text{Mac}}(m=1)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan membandingkan kedua obligasi pada tingkat bunga efektif tahunan setara ($y_{\text{eff}}$ sama). [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 5 tahun kupon 8% pada bunga efektif 6% berdurasi sedikit lebih pendek saat dibayar semesteran dibanding tahunan. Latihan: Verifikasi besarnya selisih dalam hitungan hari.</p>
  <h4>Batas Cakupan</h4><p>Efek frekuensi kecil untuk obligasi bertenor pendek atau kupon rendah.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis empat variabel utama $(T, c, y, m)$.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan obligasi tahunan vs. semesteran memakai angka yield nominal yang sama tanpa menyamakan efektifnya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan efek komparatif dan peringkat risiko cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun matriks peringkat sensitivitas harga yang memadukan $(t, c, y, m)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun matriks peringkat sensitivitas harga yang memadukan $(T, c, y, m)$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Durasi terbesar dimiliki oleh tenor terpanjang, kupon terendah, dan yield terendah. Prioritas pengaruh: $T$, diikuti $c$, lalu $y$, dan terkecil $m$. Latihan mengurutkan 5 seri obligasi tanpa menghitung rumus penuh. Penerapan penyaringan cepat portofolio. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Urutan magnitudo parsial pada rentang wajar: $|\Delta D(T)| \gg |\Delta D(c)| > |\Delta D(y)| > |\Delta D(m)|$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pasangan seri bertahap dimulai dari selisih tenor, lalu kupon, lalu yield. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Di antara (A: 10 th, 0%), (B: 10 th, 8%), dan (C: 3 th, 0%) pada yield sama, urutan durasi menurun pasti A > B > C. Latihan: Urutkan 4 seri obligasi berbeda kupon dan tenor.</p>
  <h4>Batas Cakupan</h4><p>Tetap wajib menghitung angka eksak sebelum melakukan lindung nilai nyata.</p>
  <h4>Keterkaitan</h4><p>Menutup blok durasi (Bab 1-5) sebelum memasuki konveksitas (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengurutkan obligasi hanya berdasarkan jatuh tempo tanpa memperhatikan adanya kupon nol atau tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Konveksitas Macaulay dan Konveksitas Modifikasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan ukuran kelengkungan orde kedua dari kurva harga-imbal hasil untuk menyempurnakan aproksimasi perubahan harga.</p>
  <details>
  <summary><h3>A. Definisi konveksitas modifikasi dari turunan kedua harga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan rumus $c_{\text{mod}} = p''(y)/p(y)$ untuk mengukur laju perubahan durasi saat yield bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus $C_{\text{mod}} = P''(y)/P(y)$ untuk mengukur laju perubahan durasi saat yield bergerak. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Turunan kedua $P''(y) = \sum t(t+1) CF_t (1+y)^{-(t+2)}$. Satuan konveksitas modifikasi: tahun kuadrat. $C_{\text{mod}} > 0$ untuk seluruh obligasi non-opsi berarus kas positif. Konveksitas sebagai pengukur manfaat asimetri kurva. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Konveksitas modifikasi: $C_{\text{mod}} = P''(y)/P(y) = \frac{1}{P(1+y_m)^2} \sum_{k=1}^n \frac{k(k+1)}{m^2} CF_k (1+y_m)^{-k}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan kolom $\frac{k(k+1)}{m^2} PV_k$ pada tabel durasi, jumlahkan seluruhnya, lalu bagi dengan $P(1+y_m)^2$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi Bab 1A (5 th, kupon 8%, $y=6\%$, $P=1084.25$), diperoleh $C_{\text{mod}} = 22.0500$ tahun$^2$. Latihan: Hitung $C_{\text{mod}}$ untuk <em>zero-coupon</em> 5 tahun pada $y=6\%$.</p>
  <h4>Batas Cakupan</h4><p>Konveksitas negatif pada obligasi callable dan MBS dibahas terpisah pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Melengkapi turunan pertama Bab 3A untuk membentuk ekspansi Taylor orde dua Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan $(1+y_m)^2$ atau lupa membagi dengan $m^2$ pada obligasi semesteran.</p>
  </details>
  <details>
  <summary><h3>B. Konveksitas Macaulay dan varians waktu arus kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa konveksitas macaulay sama dengan kuadrat durasi macaulay ditambah varians waktu arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa konveksitas Macaulay sama dengan kuadrat durasi Macaulay ditambah varians waktu arus kas. [S4] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi $C_{\text{Mac}} = \sum t^2 w_t$. Identitas statistik: $C_{\text{Mac}} = D_{\text{Mac}}^2 + \text{Var}_w(t)$. Dua obligasi berdurasi sama dapat memiliki konveksitas sangat berbeda (bullet vs. barbell). Kaitan dengan aturan kedua imunisasi Redington. [S4] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan dasar: $C_{\text{Mac}} = D_{\text{Mac}}^2 + \sum (t - D_{\text{Mac}})^2 w_t$. [S4] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung simpangan $(t - D_{\text{Mac}})^2$ tiap baris, kalikan bobot $w_t$, lalu jumlahkan untuk memperoleh varians dispersi arus kas. [S4] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Zero-coupon memiliki varians waktu nol ($C_{\text{Mac}} = T^2$), sedangkan barbell berdurasi rata-rata $T$ memiliki varians positif sehingga konveksitasnya lebih tinggi. Latihan: Buktikan selisih konveksitas bullet 5 th vs. barbell 2 &amp; 8 th.</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat untuk satu tingkat yield evaluasi paralel.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar matematis perbandingan bullet vs. barbell di Bab 11 dan imunisasi di Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua portofolio dengan durasi sama otomatis memiliki konveksitas sama.</p>
  </details>
  <details>
  <summary><h3>C. Konveksitas obligasi zero-coupon dan perpetuitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan rumus tertutup cepat untuk menghitung konveksitas arus kas tunggal dan konsol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup cepat untuk menghitung konveksitas arus kas tunggal dan konsol. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Zero-coupon: $C_{\text{mod}} = T(T + 1/m)/(1+y_m)^2$. Perpetuitas tahunan: $C_{\text{mod}} = 2/y^2$. Pengaruh kuadrat tenor $T^2$ terhadap besarnya konveksitas. Perbandingan cepat risiko kelengkungan tenor pendek vs. sangat panjang. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk <em>zero-coupon</em> tahunan: $C_{\text{mod}} = T(T+1)(1+y)^{-2}$. Untuk perpetuitas tahunan: $C_{\text{mod}} = 2/y^2$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi langsung rumus tertutup tanpa membangun tabel; pastikan satuan $T$ dan $m$ konsisten. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Zero-coupon 10 tahun pada $y=6\%$ tahunan memiliki $C_{\text{mod}} = 110/1{,}06^2 = 97{,}90$. Perpetuitas pada $y=6\%$ memiliki $C_{\text{mod}} = 555{,}56$. Latihan: Hitung konveksitas zero-coupon 10 tahun semesteran.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup instrumen kupon mengambang.</p>
  <h4>Keterkaitan</h4><p>Memperluas rumus jangkar Bab 2B-2C ke orde kedua.</p>
  <h4>Kesalahan umum</h4><p>Menulis rumus konveksitas zero-coupon sebagai $T^2/(1+y)^2$ dengan menghilangkan faktor $(T+1)$.</p>
  </details>
  <details>
  <summary><h3>D. Dollar convexity dan estimasi konveksitas numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung konveksitas memakai beda pusat kedua agar berlaku umum bagi instrumen tanpa rumus tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung konveksitas memakai beda pusat kedua agar berlaku umum bagi instrumen tanpa rumus tertutup. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi <em>dollar convexity</em> $DC = P''(y) = C_{\text{mod}} \cdot P$. Rumus numerik: $C_{\text{eff}} = (P_+ + P_- - 2 P_0) / (P_0 (\Delta y)^2)$. Pemilihan langkah $\Delta y$ yang tepat (10-50 bps). Validasi silang terhadap konveksitas analitik. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Konveksitas efektif: $C_{\text{eff}} = (P(y_0 + \Delta y) + P(y_0 - \Delta y) - 2 P(y_0)) / (P(y_0) (\Delta y)^2)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi harga pada $y_0+\Delta y$ dan $y_0-\Delta y$ memakai fungsi <code>PV</code> presisi penuh, lalu substitusi ke rumus beda pusat. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi Bab 1A ($P_0=1084.25$) dengan $\Delta y = 0{,}001$, beda pusat memberi $C_{\text{eff}} \approx 22.0500$. Latihan: Ulangi memakai $\Delta y = 0{,}01$ dan catat pergeserannya.</p>
  <h4>Batas Cakupan</h4><p>Jika $\Delta y$ terlalu kecil ($10^{-8}$), galat floating-point komputer akan merusak hasil.</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk konveksitas efektif obligasi beropsi di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memakai $\Delta y$ dalam satuan persen (1) alih-alih desimal (0,01) pada penyebut $(\Delta y)^2$.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi nilai konveksitas sebagai bonus asimetri harga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menilai mengapa pasar obligasi menghargai konveksitas positif lebih tinggi terutama di lingkungan volatilitas suku bunga tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai mengapa pasar obligasi menghargai konveksitas positif lebih tinggi terutama di lingkungan volatilitas suku bunga tinggi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kontribusi positif $0{,}5 C_{\text{mod}} (\Delta y)^2$ selalu positif saat yield naik maupun turun. Nilai ekonomi konveksitas dalam skenario volatilitas $\sigma_y^2$. Obligasi berkonveksitas tinggi sering ber-yield sedikit lebih rendah. Istilah <em>convexity bias</em>. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Harapan kenaikan nilai: $E[0{,}5 C_{\text{mod}} (\Delta y)^2] = 0{,}5 C_{\text{mod}} \sigma_y^2$ (untuk $E[\Delta y]=0$). [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan $0{,}5 C_{\text{mod}}$ dengan perkiraan varians pergerakan suku bunga tahunan untuk menaksir nilai ekonomi kelengkungan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $C_{\text{mod}} = 100$ dan $\sigma_y = 1\%$, nilai konveksitas kira-kira $0{,}5 \times 100 \times 0{,}0001 = 0{,}5\%$ (50 bps). Latihan: Bandingkan pada $\sigma_y = 2\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup model volatilitas stokastik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mempersiapkan penggabungan orde 1+2 pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menganggap konveksitas selalu gratis tanpa menyadari pasar sudah memasukkannya ke dalam harga.</p>
  </details>
  <details>
  <summary><h3>F. Statika komparatif konveksitas terhadap tenor, kupon, dan imbal hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menganalisis bagaimana perubahan $(t, c, y)$ memengaruhi besarnya $c_{\text{mod}}$ obligasi bebas opsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana perubahan $(T, c, y)$ memengaruhi besarnya $C_{\text{mod}}$ obligasi bebas opsi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Konveksitas meningkat kuadratik terhadap $T$. Konveksitas lebih tinggi pada kupon $c$ lebih rendah. Konveksitas naik tajam saat $y$ turun. Perbandingan zero-coupon vs. par bond. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk obligasi zero-coupon berdiskonto tahunan: $C_{\text{mod}} = \frac{T(T+1)}{(1+y)^2}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai $C_{\text{mod}}$ untuk pasangan $(T=5, 10, 20)$ tahun dan $(y=3\%, 6\%, 9\%)$ lalu susun matriks perbandingan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Zero-coupon 20 tahun pada $y=4\%$ memiliki $C_{\text{mod}} = 420 / 1,04^2 = 388,31$ th$^2$, sedangkan pada $T=5$ th hanya $27,74$ th$^2$. Latihan: Tentukan rasio konveksitas dua zero-coupon 10 dan 20 tahun pada yield sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi obligasi berarus kas positif tetap tanpa opsi tertanam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman faktor penentu durasi pada Bab 5 dengan versi orde kedua untuk konveksitas.</p>
  <h4>Kesalahan umum</h4><p>Mengira konveksitas tumbuh linear terhadap jatuh tempo seperti halnya durasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Aproksimasi Perubahan Harga Orde Kedua (Durasi + Konveksitas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan durasi modifikasi dan konveksitas dalam ekspansi Taylor orde dua serta memetakan akurasinya pada guncangan besar.</p>
  <details>
  <summary><h3>A. Rumus gabungan perubahan harga relatif dan absolut</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan formula taylor orde dua secara konsisten untuk menaksir perubahan harga obligasi pada kenaikan maupun penurunan yield.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan formula Taylor orde dua secara konsisten untuk menaksir perubahan harga obligasi pada kenaikan maupun penurunan yield. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Bentuk relatif: $\Delta P / P \approx -D_{\text{mod}} \Delta y + 0{,}5 C_{\text{mod}} (\Delta y)^2$. Bentuk absolut: $\Delta P \approx -DD \cdot \Delta y + 0{,}5 DC \cdot (\Delta y)^2$. Suku kedua selalu positif baik saat $\Delta y$ positif maupun negatif. Contoh numerik lengkap untuk $\Delta y = \pm 200$ bps. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Harga taksiran orde dua: $P_{\text{est}} = P_0 [1 - D_{\text{mod}} \Delta y + 0{,}5 C_{\text{mod}} (\Delta y)^2]$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung komponen durasi dan konveksitas terpisah sebelum menjumlahkannya agar besarnya koreksi kelengkungan terlihat transparan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi Bab 1A ($P_0=1084.25, D_{\text{mod}}=4.0964, C=22.0500$). Pada $\Delta y = +0{,}02$: suku durasi -8.19%, konveksitas +0.44%, total -7.75%. Latihan: Bandingkan harga taksiran dengan harga eksak di $y=8\%$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pergeseran paralel $\Delta y$ yang seragam.</p>
  <h4>Keterkaitan</h4><p>Menyatukan hasil Bab 3 dan Bab 6 ke satu formula aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tanda minus pada suku konveksitas saat $\Delta y$ negatif.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Macaulay (log-linier) sebagai alternatif Taylor</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengenalkan pendekatan alternatif berbasis rasio $((1+y_0)/(1+y_1))^{d_{\text{mac}}}$ yang akurat pada perubahan suku bunga besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenalkan pendekatan alternatif berbasis rasio $((1+y_0)/(1+y_1))^{D_{\text{Mac}}}$ yang akurat pada perubahan suku bunga besar. [S3] [S2]</p>
  <h4>Poin bahasan</h4><p>Bentuk perkalian: $P_1 \approx P_0 ((1+y_0)/(1+y_1))^{D_{\text{Mac}}}$. Selalu eksak untuk obligasi <em>zero-coupon</em>. Penggunaan pada <em>stress test</em> krisis suku bunga (+400 bps). Perbandingan galat terhadap Taylor orde dua. [S3] [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi Macaulay: $P_1 / P_0 \approx ((1 + y_0)/(1 + y_1))^{D_{\text{Mac}}}$. [S3] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio faktor pengmajemukan lama dibagi baru, pangkatkan dengan $D_{\text{Mac}}$, lalu kalikan $P_0$. [S3] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi Bab 1A ($y_0=6\%, D_{\text{Mac}}=4.3422$) saat $y_1=8\%$, rasio $(1{,}06/1{,}08)^{4.3422}$ mendekati harga eksak. Latihan: Uji akurasinya pada lonjakan ke $y_1=12\%$.</p>
  <h4>Batas Cakupan</h4><p>Paling akurat untuk obligasi berkupon rendah.</p>
  <h4>Keterkaitan</h4><p>Memberikan alternatif non-linear di samping Taylor orde dua.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan $D_{\text{mod}}$ alih-alih $D_{\text{Mac}}$ sebagai eksponen pada rumus rasio.</p>
  </details>
  <details>
  <summary><h3>C. Besarnya galat sisa dan batas signifikansi suku ketiga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi kapan selisih antara taksiran orde dua dan harga eksak cukup besar sehingga memerlukan repricing penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kapan selisih antara taksiran orde dua dan harga eksak cukup besar sehingga memerlukan repricing penuh. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Orde galat Taylor: $O((\Delta y)^3)$. Perbandingan galat orde 1 vs. orde 2 untuk $\Delta y \in [-300, +300]$ bps. Pada tenor 30 tahun galat orde 2 masih berarti pada $\pm 300$ bps. Standar industri: repricing penuh untuk stres ekstrem. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif orde dua: $e_2(\Delta y) \approx (1/6)(P'''(y_0)/P_0)(\Delta y)^3$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun tabel 5 kolom ($\Delta y$, Eksak, Orde 1, Orde 2, Galat Orde 2) untuk mengukur lonjakan kualitas prediksi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi 5 tahun, memasukkan konveksitas memangkas galat guncangan +200 bps menjadi hitungan sen. Latihan: Buat tabel yang sama untuk obligasi 10 tahun Bab 1E.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ekspansi orde ketiga.</p>
  <h4>Keterkaitan</h4><p>Menguji ketahanan formula Bab 7A sebelum dipakai pada manajemen risiko portofolio.</p>
  <h4>Kesalahan umum</h4><p>Mengira Taylor orde dua tepat eksak untuk segala besarnya perubahan suku bunga.</p>
  </details>
  <details>
  <summary><h3>D. Rasio manfaat konveksitas terhadap koreksi total</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung persentase sumbangan suku konveksitas terhadap total perubahan harga pada berbagai ukuran guncangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase sumbangan suku konveksitas terhadap total perubahan harga pada berbagai ukuran guncangan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Rasio $r_C = (C / (2 D_{\text{mod}})) |\Delta y|$. Jika $|\Delta y|$ naik dua kali lipat, peran relatif konveksitas naik dua kali lipat. Perbandingan rasio $r_C$ untuk obligasi 2 th vs. 30 th. Kriteria apakah pemodelan cepat boleh mengabaikan konveksitas. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Proporsi koreksi konveksitas relatif terhadap efek durasi: $r_C = (C_{\text{mod}} / (2 D_{\text{mod}})) |\Delta y|$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi faktor $C_{\text{mod}} / (2 D_{\text{mod}})$ sebagai indeks sensitivitas kelengkungan relatif suatu obligasi. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi Bab 1A, $C/(2D_{\text{mod}}) = 2.69$. Untuk $\Delta y = 1\%$, konveksitas menyumbang 2.69% relatif terhadap efek durasi. Latihan: Hitung untuk <em>zero-coupon</em> 20 tahun.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk instrumen berkonveksitas positif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria pemilihan orde 1 vs. orde 2 dari Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan konveksitas pada portofolio 30 tahun saat volatilitas pasar tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Validasi kurva harga-yield dan parabola di lembar kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membangun tabel kurva tiga seri (harga eksak, linear, kuadratik) siap divisualisasikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membangun tabel kurva tiga seri (Harga Eksak, Linear, Kuadratik) siap divisualisasikan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Rentang sumbu yield dari $y_0 - 3\%$ hingga $y_0 + 3\%$ langkah $0{,}25\%$. Penempatan formula eksak, linear, dan kuadratik berdampingan. Indikator titik di mana galat linear melewati 1%. Ketiga kurva tepat bersinggungan di $y_0$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $y = y_0$ berlaku: $P_{\text{eksak}} = P_{\text{lin}} = P_{\text{kuad}} = P_0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan satu blok 25 baris di lembar kerja yang merujuk pada sel $P_0, D_{\text{mod}}, C_{\text{mod}}$ secara dinamis. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y=6\%$, ketiga nilai sama persis 1084.25; di $y=3\%$ dan $y=9\%$ kurva kuadratik menempel rapat pada kurva eksak. Latihan: Tambahkan kolom galat absolut.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi tabel angka siap grafik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 sebelum melangkah ke kasus multi-obligasi (Bab 8-11).</p>
  <h4>Kesalahan umum</h4><p>Menggambar rentang $\Delta y$ terlalu sempit sehingga perbedaan kelengkungan tidak tampak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Durasi dan Konveksitas untuk Arus Kas Tidak Seragam</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep durasi dan konveksitas ke pinjaman amortisasi, obligasi step-up coupon, dan arus kas proyek.</p>
  <details>
  <summary><h3>A. Obligasi step-up coupon dan jadwal arus kas berubah</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung durasi ketika nilai kupon naik bertahap sesuai jadwal kontrak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi ketika nilai kupon naik bertahap sesuai jadwal kontrak. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pemetaan vektor arus kas tahunan tidak seragam. Bobot nilai sekarang lebih terkonsentrasi di tahun akhir. Perbandingan terhadap obligasi kupon tetap rata-rata. Kesesuaian dengan kurva risiko. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Formula umum: $D_{\text{Mac}} = \sum t CF_t v^t / \sum CF_t v^t$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun jadwal arus kas eksplisit tiap periode dan terapkan tabel 4 kolom Bab 2A. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 4 tahun nominal 1.000 dengan kupon 4%, 6%, 8%, 10% pada $y=7\%$ berdurasi sedikit lebih panjang daripada kupon tetap 7%. Latihan: Hitung selisihnya dalam desimal tahun.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan jadwal kupon deterministik tanpa opsi.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Bab 2A ke arus kas tak seragam.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata aritmetika kupon untuk menaksir durasi.</p>
  </details>
  <details>
  <summary><h3>B. Arus kas pinjaman amortisasi tanpa pelunasan dini</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung durasi dan konveksitas pinjaman kpr/kredit yang mencicil pokok tiap bulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi dan konveksitas pinjaman KPR/kredit yang mencicil pokok tiap bulan. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pembayaran pokok bertahap memangkas durasi jauh di bawah tenor. Perbedaan profil amortisasi penuh vs. obligasi bullet. Dampak suku bunga terhadap pergeseran bobot arus kas. Penerapan pada analisis neraca bank. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Dengan angsuran tetap $R_t = R$ selama $n$ bulan, durasi identik dengan durasi anuitas Bab 2D. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus tertutup durasi anuitas atau tabel arus kas bulanan untuk mengevaluasi $D_{\text{Mac}}$ dan $C_{\text{mod}}$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pinjaman amortisasi 5 tahun pada $i=6\%$ memiliki $D_{\text{Mac}} \approx 2{,}88$ tahun, hampir separuh durasi zero-coupon 5 tahun. Latihan: Hitung durasi pinjaman 15 tahun pada $i=9\%$.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup risiko pelunasan dini pada MBS.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke Buku 10 (skedul angsuran).</p>
  <h4>Kesalahan umum</h4><p>Menganggap tenor KPR 15 tahun memiliki risiko bunga sama dengan obligasi 15 tahun.</p>
  </details>
  <details>
  <summary><h3>C. Durasi instrumen dengan arus kas tertunda</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur durasi aset atau kewajiban yang baru menghasilkan kas setelah jeda $g$ periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur durasi aset atau kewajiban yang baru menghasilkan kas setelah jeda $g$ periode. [S3] [S1]</p>
  <h4>Poin bahasan</h4><p>Identitas pergeseran: $D_{\text{Mac}}^{\text{tunda}} = g + D_{\text{Mac}}^{\text{inti}}$. Jeda $g$ tahun menambah tepat $g$ tahun ke durasi. Efek masa tenggang terhadap lonjakan risiko suku bunga. Perhitungan konveksitas tertunda. [S3] [S1]</p>
  <h4>Definisi &amp; notasi</h4><p>Jika arus kas bergeser sejauh $g$ periode: $D_{\text{Mac}}' = g + D_{\text{Mac}}$ dan $C_{\text{Mac}}' = C_{\text{Mac}} + 2g D_{\text{Mac}} + g^2$. [S3] [S1]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung durasi dan konveksitas inti mulai saat pembayaran pertama, lalu tambahkan konstanta pergeseran $g$. [S3] [S1]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Anuitas 5 tahun yang tertunda 3 tahun pada $y=6\%$ memiliki $D_{\text{Mac}} = 3 + 2{,}8838 = 5{,}8838$ tahun. Latihan: Hitung konveksitas Macaulay barunya.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada jeda deterministik bebas opsi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan masa tenggang Buku 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira masa tenggang hanya menaikkan saldo tetapi tidak menaikkan durasi.</p>
  </details>
  <details>
  <summary><h3>D. Durasi proyek dengan arus kas negatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan anomali matematis ketika deret arus kas memuat tanda negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan anomali matematis ketika deret arus kas memuat tanda negatif. [S3] [S2]</p>
  <h4>Poin bahasan</h4><p>Bobot $w_t$ bisa negatif sehingga durasi dapat melampaui $T$ atau bernilai negatif. Interpretasi pusat massa fisik tidak berlaku bila bobot berubah tanda. DV01 tetap sah secara matematis. Contoh pada kontrak pemeliharaan jangka panjang. [S3] [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi tetap terdefinisi sebagai $-P'(y)/P(y)$ selama $P(y) \neq 0$. [S3] [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan turunan pertama/kedua atau beda pusat numerik (Bab 4A dan 6D) alih-alih intuisi batas $0 \le D \le T$. [S3] [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Arus kas [-100 di $t=1$, +200 di $t=2$] pada $y=5\%$ memberi $P=86{,}17$ dan durasi >2 tahun. Latihan: Hitung $D_{\text{Mac}}$ eksaknya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas NPV/IRR secara menyeluruh (topik Buku 19).</p>
  <h4>Keterkaitan</h4><p>Memberi batas kehati-hatian terhadap teorema Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Memaksa menganggap durasi selalu di bawah tenor akhir pada proyek multi-arus kas.</p>
  </details>
  <details>
  <summary><h3>E. Durasi arus kas bersih (surplus) aset dikurangi kewajiban</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan sensitivitas nilai bersih $s(y) = a(y) - l(y)$ terhadap perubahan suku bunga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan sensitivitas nilai bersih $S(y) = A(y) - L(y)$ terhadap perubahan suku bunga. [S4] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi <em>dollar duration surplus</em>: $DD_S = DD_A - DD_L$. Efek pengungkit: $D_S = (A D_A - L D_L)/(A - L)$. Selisih kecil $A - L$ dapat menghasilkan durasi surplus sangat besar. Persiapan konsep <em>gap management</em>. [S4] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas surplus: $DD_S = A \cdot D_{\text{mod}, A} - L \cdot D_{\text{mod}, L}$. [S4] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $DD_A$ dan $DD_L$ secara terpisah lalu ambil selisihnya; jangan mengurangkan $D_A - D_L$ tanpa bobot nilai pasar. [S4] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $A=105, D_A=6$ dan $L=100, D_L=5$, maka $DD_S = 130$ dan $D_S = 26$ tahun. Latihan: Hitung $DD_S$ bila $D_L=6{,}3$.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar pengukuran; strategi imunisasi penuh dibahas di Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep DV01 Bab 4B ke manajemen aset-liabilitas.</p>
  <h4>Kesalahan umum</h4><p>Mengira bila $A > L$ dan $D_A = D_L$ maka ekuitas sepenuhnya kebal dari risiko perubahan bunga.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Durasi dan Konveksitas Portofolio Obligasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan aturan agregasi durasi dan konveksitas lintas beberapa obligasi dengan bobot nilai pasar.</p>
  <details>
  <summary><h3>A. Aturan rata-rata tertimbang nilai pasar untuk durasi portofolio</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa durasi portofolio adalah rata-rata tertimbang nilai pasar seluruh obligasi penyusunnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa durasi portofolio adalah rata-rata tertimbang nilai pasar seluruh obligasi penyusunnya. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi bobot nilai pasar $W_j = P_j / \sum P_k$. Bukti linearitas dari $P_{\text{port}} = \sum P_j$ dan $P'_{\text{port}} = \sum P'_j$. Bobot menggunakan nilai pasar kotor, bukan nominal par. Asumsi pergeseran paralel seragam. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Durasi modifikasi portofolio: $D_{\text{mod, port}} = \sum W_j D_{\text{mod}, j}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai pasar kotor tiap posisi, cari bobot $W_j$, lalu kalikan dan jumlahkan dengan durasi masing-masing. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Rp40 miliar berdurasi 3 th dan Rp60 miliar berdurasi 8 th memberi $D_{\text{port}} = 0{,}4(3) + 0{,}6(8) = 6{,}0$ th. Latihan: Cari bobot agar target durasi tepat 5 th.</p>
  <h4>Batas Cakupan</h4><p>Asumsi pergeseran paralel; pelonggaran asumsi dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat utama konstruksi portofolio Bab 10-12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan bobot nilai nominal par alih-alih nilai pasar kotor.</p>
  </details>
  <details>
  <summary><h3>B. Aturan rata-rata tertimbang untuk konveksitas portofolio</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan sifat aditif linear yang sama berlaku bagi konveksitas modifikasi portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan sifat aditif linear yang sama berlaku bagi konveksitas modifikasi portofolio. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Bukti $C_{\text{port}} = \sum W_j C_j$ dari turunan kedua. Agregasi <em>dollar convexity</em> $DC_{\text{port}} = \sum DC_j$. Obligasi tenor panjang berkonveksitas tinggi mengangkat konveksitas total. Verifikasi terhadap arus kas gabungan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Konveksitas portofolio: $C_{\text{mod, port}} = \sum W_j C_{\text{mod}, j}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan bobot nilai pasar $W_j$ yang sama dengan Bab 9A terhadap $C_j$ tiap obligasi lalu jumlahkan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi A ($W=0{,}4, C=12$) dan B ($W=0{,}6, C=80$) memberi $C_{\text{port}} = 52{,}8$. Latihan: Verifikasi kesamaan dengan arus kas gabungan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat untuk pergeseran paralel seragam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9A dengan orde kedua.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan konveksitas modifikasi dengan rata-rata geometrik.</p>
  </details>
  <details>
  <summary><h3>C. Durasi portofolio dengan posisi kas dan FRN</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan cara memasukkan kas ($d=0, c=0$) dan obligasi mengambang (frn) ke bobot portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan cara memasukkan kas ($D=0, C=0$) dan obligasi mengambang (FRN) ke bobot portofolio. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kas memiliki durasi efektif mendekati nol. Efek pengenceran durasi saat menahan 20% kas. FRN berdurasi mendekati waktu hingga reset kupon berikutnya. Pemantauan target durasi terhadap benchmark. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Menambah porsi kas sebesar $\alpha$ memberi $D_{\text{baru}} = (1 - \alpha) D_{\text{lama}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Masukkan kas sebagai satu baris tambahan dengan nilai pasar positif dan $D=0, C=0$, lalu hitung ulang bobot. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio berdurasi 6 th senilai Rp80 miliar ditambah kas Rp20 miliar menurunkan durasi ke $4{,}8$ th. Latihan: Cari porsi kas untuk menurunkan durasi 7,5 th ke 5 th.</p>
  <h4>Batas Cakupan</h4><p>Hanya memperhitungkan risiko suku bunga, bukan risiko kredit FRN.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan aturan aditif Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan saldo kas dari penyebut nilai pasar saat menghitung durasi total.</p>
  </details>
  <details>
  <summary><h3>D. Contribution to Duration (CTD) untuk atribusi risiko</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur seberapa besar tiap seri obligasi menyumbang ke total durasi portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur seberapa besar tiap seri obligasi menyumbang ke total durasi portofolio. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Definisi $CTD_j = W_j D_{\text{mod}, j}$. Identitas $\sum CTD_j = D_{\text{mod, port}}$. Identifikasi konsentrasi risiko pada seri tenor panjang. Penggunaan dalam laporan risiko bulanan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi relatif obligasi ke-$j$: $CTD_j / D_{\text{port}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan kolom $CTD_j$ dan persentase kontribusinya di samping kolom bobot $W_j$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Posisi 10% di obligasi 30 th ($D=18$) menyumbang $CTD=1{,}8$ th, setara posisi 60% di obligasi 3 th ($D=3$). Latihan: Hitung % kontribusi kedua posisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pergeseran paralel.</p>
  <h4>Keterkaitan</h4><p>Membantu pengawasan risiko aktif portofolio.</p>
  <h4>Kesalahan umum</h4><p>Mengira bobot nilai pasar kecil otomatis berarti kontribusi risikonya kecil.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian stres portofolio dengan durasi dan konveksitas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur taksiran laba/rugi portofolio pada guncangan yield paralel $\pm 50, \pm 100, \pm 200$ bps.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur taksiran laba/rugi portofolio pada guncangan yield paralel $\pm 50, \pm 100, \pm 200$ bps. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penerapan Taylor orde dua pada $V_{\text{port}}, D_{\text{port}}, C_{\text{port}}$. Perbandingan terhadap valuasi ulang penuh tiap seri. Penghematan waktu hitung pada portofolio puluhan obligasi. Penyusunan ringkasan eksekutif. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_{\text{port}} \approx V_{\text{port}} [-D_{\text{port}} \Delta y + 0{,}5 C_{\text{port}} (\Delta y)^2]$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan blok simulasi skenario untuk membandingkan prediksi orde dua dengan jumlah perubahan eksak. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio Rp100 miliar ($D=6, C=52{,}8$) saat yield +100 bps turun sekitar Rp5,736 miliar. Latihan: Hitung perubahan saat yield -100 bps.</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat selama semua seri bergeser sebesar $\Delta y$ sama.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 sebagai pengantar manajemen durasi aktif.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan spread kredit antar obligasi saat guncangan nyata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pengaruh Perubahan Waktu (Duration Drift) dan Rebalancing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menganalisis pergeseran durasi seiring waktu serta prosedur penyeimbangan ulang portofolio.</p>
  <details>
  <summary><h3>A. Pengurangan durasi otomatis (duration aging)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana durasi terus memendek seiring waktu namun tidak selalu tepat 1 tahun per tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana durasi terus memendek seiring waktu namun tidak selalu tepat 1 tahun per tahun. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pada zero-coupon, durasi turun tepat 1 tahun per tahun. Pada obligasi berkupon, laju penurunan sedikit lebih lambat dari 1 tahun per tahun. Portofolio pasif otomatis memendek durasinya. Implikasi bagi target durasi konstan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk zero-coupon berlaku $d D_{\text{Mac}}/dt = -1$; untuk obligasi berkupon umumnya $-1 \lt d D_{\text{Mac}}/dt \lt 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau ulang durasi tiap kuartal atau bulan; bandingkan dengan target benchmark. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi kupon 6% 10 th berdurasi 7,69 th; setahun kemudian turun ke ~7,11 th (turun 0,58 th). Latihan: Hitung penurunan durasi obligasi 5 th Bab 1A setelah 1 tahun.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan yield pasar konstan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dinamika waktu Bab 3E ke manajemen portofolio.</p>
  <h4>Kesalahan umum</h4><p>Mengira durasi pasti turun tepat 1 tahun tiap tahun kalender.</p>
  </details>
  <details>
  <summary><h3>B. Rebalancing berkala menjaga target durasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan besar perpindahan dana dari obligasi pendek ke panjang untuk memulihkan target durasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besar perpindahan dana dari obligasi pendek ke panjang untuk memulihkan target durasi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Ambang batas toleransi (e.g., $|D_{\text{port}} - D_{\text{target}}| > 0{,}25$ th). Trade-off ketepatan pelacakan dan biaya transaksi. Penggunaan kupon jatuh tempo untuk membeli seri panjang. Kebijakan tahunan dana indeks. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Perpindahan bobot $\Delta w$ dari $D_S$ ke $D_L$ mengubah durasi sebesar $\Delta D = \Delta w (D_L - D_S)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kekurangan durasi dengan selisih $(D_L - D_S)$ untuk memperoleh porsi $\Delta w$ yang harus digeser. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menaikkan durasi 4,7 ke 5,0 th dengan menggeser dari obligasi 2 th ke 8 th membutuhkan $\Delta w = 0{,}3/6 = 5\%$. Latihan: Hitung nominalnya pada portofolio Rp200 miliar.</p>
  <h4>Batas Cakupan</h4><p>Belum mencakup pajak capital gain.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9A ke pemeliharaan dinamis.</p>
  <h4>Kesalahan umum</h4><p>Rebalancing terlalu sering tanpa memperhitungkan spread jual-beli.</p>
  </details>
  <details>
  <summary><h3>C. Efek pergeseran yield terhadap durasi (convexity rebalancing)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana kenaikan suku bunga menurunkan durasi portofolio sehingga memperlebar gap target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana kenaikan suku bunga menurunkan durasi portofolio sehingga memperlebar gap target. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Penurunan yield menaikkan durasi dan kenaikan yield menurunkannya. Portofolio berkonveksitas tinggi mengalami perubahan durasi lebih besar. Penyesuaian ulang memakai rasio DV01. Pengendalian risiko operasional. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan durasi akibat $\Delta y$: $\Delta D_{\text{mod}} \approx -(C_{\text{mod}} - D_{\text{mod}}^2) \Delta y$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan durasi akibat kombinasi waktu berlalu dan pergeseran suku bunga secara simultan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat suku bunga melonjak +150 bps, durasi obligasi 20 tahun dapat menyusut >1 tahun tanpa perubahan kalender. Latihan: Taksir perubahan durasi menggunakan rumus selisih konveksitas.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi orde pertama untuk pergeseran durasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5C dan Bab 6B ke rebalancing.</p>
  <h4>Kesalahan umum</h4><p>Rebalancing hanya berdasarkan kalender tahunan sambil mengabaikan lonjakan suku bunga.</p>
  </details>
  <details>
  <summary><h3>D. Rebalancing memakai derivatif suku bunga secara ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan konsep penyesuaian durasi tanpa menjual obligasi fisik melalui kontrak berjangka atau swap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep penyesuaian durasi tanpa menjual obligasi fisik melalui kontrak berjangka atau swap. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Efisiensi biaya transaksi dibanding jual-beli fisik. Menambah durasi (posisi long) vs. memangkas durasi (posisi short). Penetapan harga derivatif penuh dibahas di Buku 25-30. Prinsip menjaga total $DV01_{\text{fisik}} + DV01_{\text{overlay}} = DV01_{\text{target}}$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah kontrak penyesuai: $N = (DV01_{\text{target}} - DV01_{\text{fisik}}) / DV01_{\text{kontrak}}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih DV01 target terhadap posisi fisik lalu bagi dengan DV01 per kontrak. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kekurangan DV01 Rp10 juta dengan kontrak bernilai DV01 Rp1 juta cukup diatasi dengan long 10 kontrak. Latihan: Tentukan posisi bila kelebihan DV01 Rp6 juta.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas margin call atau basis risk.</p>
  <h4>Keterkaitan</h4><p>Melengkapi opsi rebalancing fisik Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Mengira overlay derivatif bebas dari seluruh risiko basis.</p>
  </details>
  <details>
  <summary><h3>E. Jadwal pantau dan log rebalancing portofolio</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang tabel pemantauan untuk mencatat durasi aktual, target, gap, dan tindakan rebalancing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang tabel pemantauan untuk mencatat durasi aktual, target, gap, dan tindakan rebalancing. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kolom: Tanggal, Nilai Pasar, $D_{\text{aktual}}$, $D_{\text{target}}$, Gap, $C_{\text{port}}$, Tindakan. Peringatan otomatis bila gap melewati ambang $\pm 0{,}25$. Evaluasi biaya rebalancing. Dokumentasi audit keputusan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan tindakan: rebalance jika $|D_{\text{aktual}} - D_{\text{target}}| > \tau$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbarui nilai pasar dan durasi pada akhir bulan lalu tinjau kolom Gap. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada batas $\tau = 0{,}25$, gap $-0{,}18$ dicatat sebagai pantau, sedangkan $-0{,}31$ memicu geser bobot. Latihan: Buat aturan untuk batas $\tau = 0{,}15$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada pencatatan tata kelola risiko.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 sebelum perbandingan bullet vs. barbell Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghapus riwayat durasi bulan lalu sehingga tren drift hilang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Strategi Bullet, Barbell, dan Ladder Berbasis Durasi & Konveksitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan tiga arsitektur klasik portofolio obligasi berdurasi sama tetapi berbeda konveksitas dan risiko kurva.</p>
  <details>
  <summary><h3>A. Struktur tiga strategi: bullet, barbell, dan ladder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan distribusi jatuh tempo terpusat (bullet), dua ujung (barbell), dan merata (ladder).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan distribusi jatuh tempo terpusat (bullet), dua ujung (barbell), dan merata (ladder). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Bullet: seluruh dana di satu titik jatuh tempo menengah. Barbell: gabungan jatuh tempo pendek dan panjang. Ladder: pembagian rata di tiap tahun berurutan. Ketiganya dapat disetarakan nilai pasar dan durasinya. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Bobot barbell ($D_S, D_L$) menyamai bullet ($D_B$): $w_L = (D_B - D_S)/(D_L - D_S)$, $w_S = 1 - w_L$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan target durasi $D_B$, lalu hitung bobot $w_S$ dan $w_L$ untuk membentuk barbell berdurasi identik. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Meniru bullet 5 th dengan obligasi 2 th dan 10 th memberi $w_L = 37{,}5\%$ dan $w_S = 62{,}5\%$. Latihan: Hitung bobot barbell bila $D_L=12$ th.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada konstruksi matematis obligasi bebas risiko.</p>
  <h4>Keterkaitan</h4><p>Menerapkan identitas dispersi waktu Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan bullet vs. barbell tanpa menyamakan durasinya terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan konveksitas barbell atas bullet</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membuktikan bahwa barbell selalu memiliki konveksitas lebih tinggi daripada bullet untuk durasi setara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa barbell selalu memiliki konveksitas lebih tinggi daripada bullet untuk durasi setara. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Aplikasi identitas $C_{\text{Mac}} = D^2 + \text{Var}_w(t)$. Penyebaran jatuh tempo memperbesar varians bobot waktu. Selisih konveksitas $\Delta C = C_{\text{barbell}} - C_{\text{bullet}} > 0$. Keunggulan pada pergeseran paralel besar. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih kinerja paralel: $0{,}5(C_{\text{barbell}} - C_{\text{bullet}})(\Delta y)^2 > 0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung konveksitas kedua portofolio memakai Bab 9B lalu evaluasi kelebihannya pada $\Delta y = \pm 100$ dan $\pm 200$ bps. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Zero-coupon barbell 2 &amp; 10 th vs. bullet 5 th memiliki varians 15 vs. 0 sehingga selalu menang saat pergeseran paralel besar. Latihan: Hitung keunggulan dalam bps untuk $\Delta y = 2\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup biaya yield awal konveksitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6B dengan struktur portofolio nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengira barbell pasti selalu menang di segala bentuk pergeseran kurva.</p>
  </details>
  <details>
  <summary><h3>C. Risiko pergeseran non-paralel: steepening dan flattening</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menunjukkan kondisi saat bullet mengalahkan barbell (steepening) dan saat barbell unggul (flattening).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan kondisi saat bullet mengalahkan barbell (steepening) dan saat barbell unggul (flattening). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Steepening: yield panjang naik lebih cepat dari pendek. Flattening: yield pendek naik lebih cepat dari panjang. Dampak valuasi relatif bullet vs. barbell. Penggunaan skenario twist sebagai uji kelengkapan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Keunggulan barbell berbalik menjadi rugi jika kenaikan yield panjang melampaui bonus konveksitas. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kedua portofolio pada paralel +100 bps, steepening (+20/+100), dan flattening (+100/+20). [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat kurva steepening tajam, bobot 37,5% di ujung 10 th membuat barbell merugi lebih besar dari bullet. Latihan: Hitung laba/rugi relatif saat flattening.</p>
  <h4>Batas Cakupan</h4><p>Detail kurva spot dan forward dibahas di Buku 23.</p>
  <h4>Keterkaitan</h4><p>Memberi penyeimbang terhadap Bab 11B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan risiko bentuk kurva saat memuji barbell.</p>
  </details>
  <details>
  <summary><h3>D. Peran strategi ladder dalam stabilitas arus kas</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan keunggulan praktis strategi tangga untuk investor yang membutuhkan likuiditas rutin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan keunggulan praktis strategi tangga untuk investor yang membutuhkan likuiditas rutin. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Pembagian rata di jatuh tempo $1, 2, \dots, N$ tahun. Mitigasi risiko waktu reinvestasi. Kemudahan pemeliharaan tahunan. Posisi konveksitas ladder di antara bullet dan barbell. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk ladder $N$ tahun berbobot rata dari zero-coupon, durasinya adalah $(N+1)/2$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan profil likuiditas tahunan ladder terhadap kebutuhan kas berkala investor. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ladder 10 tahun memiliki durasi 5,5 tahun dan menyediakan 10% dana segar jatuh tempo tiap tahun. Latihan: Bandingkan varians waktunya dengan bullet 5,5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perbedaan pajak kupon tiap strategi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan tiga strategi klasik.</p>
  <h4>Kesalahan umum</h4><p>Menilai ladder semata dari maksimasi return tanpa memperhatikan likuiditas.</p>
  </details>
  <details>
  <summary><h3>E. Matriks keputusan bullet vs. barbell vs. ladder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merangkum kondisi pasar dan profil investor yang sesuai untuk masing-masing strategi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum kondisi pasar dan profil investor yang sesuai untuk masing-masing strategi. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Bullet: unggul bila prediksi steepening dan target liabilitas tunggal. Barbell: unggul bila volatilitas tinggi atau prediksi flattening. Ladder: unggul untuk likuiditas rutin dan operasi sederhana. Peringatan biaya transaksi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria menggabungkan pandangan kurva (level/slope/curvature) dan kendala likuiditas. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan matriks 3x4 (Strategi vs. Durasi, Konveksitas, Risiko Twist, Kemudahan) sebagai panduan. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dana pendidikan jatuh tempo tunggal 5 th cocok memakai bullet dibanding ladder 10 th. Latihan: Pilih strategi untuk dana pensiun berarus kas bulanan.</p>
  <h4>Batas Cakupan</h4><p>Panduan alokasi konseptual lintas skenario.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 sebelum lindung nilai Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu strategi favorit secara kaku tanpa memandang tujuan jatuh tempo dana.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Lindung Nilai (Hedging) Menggunakan Durasi dan Konveksitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan teknik penentuan rasio lindung nilai satu instrumen (D) maupun dua instrumen (D+C).</p>
  <details>
  <summary><h3>A. Duration hedging satu instrumen untuk menetralkan DV01</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung ukuran posisi lindung nilai $n_h$ yang mengenolkan sensitivitas orde pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran posisi lindung nilai $N_H$ yang mengenolkan sensitivitas orde pertama. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Persamaan $DD_{\text{aset}} + N_H DD_H = 0$. Arah posisi short untuk mengimbangi long. Efisiensi tinggi pada pergeseran kecil $\pm 10$ bps. Sisa risiko kelengkungan pada $\pm 150$ bps. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio lindung nilai: $N_H = -DV01_{\text{aset}} / DV01_H$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung DV01 aset dan hedge, bagi dengan tanda negatif, lalu uji gabungan pada $\Delta y = \pm 50$ bps. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aset Rp50 miliar ($D=7, DD=350$) dilindungi dengan hedge ber-DD 5 per unit memerlukan short 70 unit. Latihan: Hitung sisa laba/rugi bila $C_A > C_H$ saat yield +100 bps.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan korelasi perubahan yield sempurna (=1).</p>
  <h4>Keterkaitan</h4><p>Menerapkan sifat aditif DV01 Bab 4B.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan kasar jumlah unit tanpa mengecek sisa DV01 residual.</p>
  </details>
  <details>
  <summary><h3>B. Duration + convexity hedging menggunakan dua instrumen</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun sistem dua persamaan linear untuk sekaligus menetralkan dv01 dan dollar convexity.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sistem dua persamaan linear untuk sekaligus menetralkan DV01 dan dollar convexity. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Persamaan 1: $N_1 DD_1 + N_2 DD_2 = -DD_A$. Persamaan 2: $N_1 DC_1 + N_2 DC_2 = -DC_A$. Syarat determinan tak nol. Kedua instrumen hedge wajib berbeda rasio konveksitas/durasi. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Solusi Cramer untuk $(N_1, N_2)$ memakai determinan matriks koefisien $2 \times 2$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun matriks koefisien $(DD, DC)$ lalu selesaikan memakai determinan atau <code>MINVERSE</code>. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kewajiban $D=6, C=60$ dilindungi kombinasi obligasi 2 th dan 10 th menghasilkan tepat satu solusi unik. Latihan: Periksa nilai determinan sebelum membagi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghilangkan risiko pergeseran non-paralel.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Bab 4 dan Bab 6 ke sistem aljabar linear.</p>
  <h4>Kesalahan umum</h4><p>Memilih dua obligasi hedge bertenor terlalu mirip sehingga determinan nyaris nol.</p>
  </details>
  <details>
  <summary><h3>C. Risiko basis dan penyesuaian beta regresi</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana perbedaan spread kredit atau basis tenor merusak kinerja duration hedge.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana perbedaan spread kredit atau basis tenor merusak kinerja duration hedge. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbedaan gerak yield korporasi vs. pemerintah. Rasio disesuaikan beta: $h^* = h \cdot \beta$. Pelebaran spread kredit saat krisis. Pemantauan efektivitas eks-post. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio disesuaikan beta: $N_H^* = -\beta (DV01_A / DV01_H)$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur beta historis antara perubahan yield aset dan hedge sebelum menetapkan rasio final. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\beta = 0{,}8$, cukup ambil 80% ukuran hedge teoritis. Latihan: Taksir risiko sisa jika yield korporasi +100 bps sementara yield pemerintah -20 bps.</p>
  <h4>Batas Cakupan</h4><p>Regresi multi-faktor PCA di luar ruang lingkup pengantar ini.</p>
  <h4>Keterkaitan</h4><p>Memberi realisme pasar terhadap model ideal Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan duration hedge bebas risiko meski penerbit berbeda.</p>
  </details>
  <details>
  <summary><h3>D. Biaya pembiayaan (carry) posisi lindung nilai</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi selisih kupon dan biaya pinjaman repo yang menyertai posisi short.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi selisih kupon dan biaya pinjaman repo yang menyertai posisi short. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Konsep <em>negative carry</em> bila kupon posisi short lebih tinggi. Memasukkan biaya pendanaan ke P&amp;L bersih. Dampak horizon penahanan. Keseimbangan proteksi risiko dan imbal hasil. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Total P&amp;L posisi ter-hedge: $\Delta V_{\text{bersih}} = \Delta V_{\text{harga}} + \text{Net Carry}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih arus bunga harian antara posisi long dan short di samping efektivitas harga. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Posisi netral harga bisa tetap merugi bersih bila biaya bunga posisi short melebihi kupon aset. Latihan: Hitung net carry tahunan untuk spread -50 bps.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknis pasar repo secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi sudut pandang biaya Bab 12A.</p>
  <h4>Kesalahan umum</h4><p>Menilai kinerja hedge hanya dari selisih harga modal tanpa biaya bunga.</p>
  </details>
  <details>
  <summary><h3>E. Studi simulasi lindung nilai paralel dan non-paralel</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjalankan pengujian lengkap satu posisi ter-hedge pada lima skenario pergeseran kurva.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjalankan pengujian lengkap satu posisi ter-hedge pada lima skenario pergeseran kurva. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Paralel $\pm 50$ bps, paralel $\pm 150$ bps, dan steepening. Perbandingan tanpa hedge vs. 1-instrumen vs. 2-instrumen. Identifikasi skenario di mana hedge D+C unggul jelas. Pencatatan residual galat. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan risiko: $1 - |\Delta V_{\text{ter-hedge}}| / |\Delta V_{\text{tanpa hedge}}|$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan 4 kolom (Skenario, Tanpa Hedge, Hedge D, Hedge D+C). [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada paralel $\pm 150$ bps, Hedge D+C memangkas risiko >95%. Latihan: Isi baris skenario steepening.</p>
  <h4>Batas Cakupan</h4><p>Simulasi edukatif tanpa biaya komisi.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12 sebelum risiko non-paralel Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengecek efektivitas hedge hanya pada satu skenario kecil $\pm 10$ bps.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Fisher-Weil Duration dan Pergeseran Kurva Spot</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas konsep durasi dari imbal hasil tunggal (YTM) menuju struktur jangka suku bunga spot melalui formulasi Fisher-Weil.</p>
  <details>
  <summary><h3>A. Keterbatasan durasi Macaulay pada kurva spot non-datar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa asumsi pergeseran paralel pada ytm gagal akurat ketika kurva spot memiliki kemiringan tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa asumsi pergeseran paralel pada YTM gagal akurat ketika kurva spot memiliki kemiringan tajam. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kurva spot $s(t)$ bervariasi menurut jatuh tempo $t$. YTM merupakan rata-rata tertimbang implisit dari spot rate. Diskonto tunggal mengabaikan efek bentuk kurva terhadap bobot arus kas. Kebutuhan ukuran sensitivitas terhadap pergeseran paralel $\Delta s$. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Harga obligasi berbasis spot rate: $P(\Delta s) = \sum_{t=1}^n CF_t (1 + s_t + \Delta s)^{-t}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan perubahan harga akibat pergeseran seragam $\Delta s = +10$ bps pada setiap spot rate $s_t$ dengan aproksimasi durasi YTM biasa. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 10 tahun pada kurva menanjak curam (spot 1 th 3%, spot 10 th 8%) memiliki bobot PV awal yang lebih besar dibanding hitungan YTM datar 7,5%. Latihan: Hitung selisih harga terhadap $\Delta s = +50$ bps pada dua kupon berbeda.</p>
  <h4>Batas Cakupan</h4><p>Konstruksi dan bootstrapping kurva spot dibahas lengkap pada Blueprint Buku 23.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ukuran klasik Bab 2 dengan pendekatan berbasis spot rate pada Bab 13B-13E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan YTM selalu ekuivalen dengan pergeseran paralel seluruh kurva spot.</p>
  </details>
  <details>
  <summary><h3>B. Definisi formal dan derivasi Fisher-Weil duration</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan fisher-weil duration sebagai elastisitas harga terhadap pergeseran paralel aditif pada kurva spot kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan Fisher-Weil duration sebagai elastisitas harga terhadap pergeseran paralel aditif pada kurva spot kontinu. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Spot rate kontinu $r(t)$ dengan faktor diskonto $e^{-r(t)t}$. Pergeseran paralel $\Delta r$ untuk seluruh $t > 0$. Notasi $D_{\text{FW}}$. Kondisi khusus saat $r(t) = r$ konstan. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{FW}} = -\frac{1}{P} \left.\frac{\partial P(\Delta r)}{\partial \Delta r}\right|_{\Delta r=0} = \frac{\sum_{t} t \cdot CF_t e^{-r(t)t}}{P}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Substitusikan $r(t) + \Delta r$ ke dalam persamaan harga, turunkan terhadap $\Delta r$ di $\Delta r=0$, lalu bagi dengan $-P$. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $CF = [5, 5, 105]$ pada $t=1, 2, 3$ dengan $r(t) = [4\%, 5\%, 6\%]$, hitung $PV_t = CF_t e^{-r(t)t}$ dan rata-rata tertimbang waktunya. Latihan: Buktikan bahwa $D_{\text{FW}} = D_{\text{Mac}}$ bila $r(t)$ datar.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pergeseran paralel aditif; tidak menangani twist atau butterfly.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar teoretis imunisasi Fisher-Weil yang dilanjutkan pada Blueprint Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan faktor diskonto majemuk diskret tanpa menyesuaikan turunan terhadap $1+s_t$.</p>
  </details>
  <details>
  <summary><h3>C. Versi diskret Fisher-Weil duration dan konveksitas spot</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan fisher-weil duration dan konveksitas ketika suku bunga spot dinyatakan dalam pemajemukan diskret tahunan atau semesteran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan Fisher-Weil duration dan konveksitas ketika suku bunga spot dinyatakan dalam pemajemukan diskret tahunan atau semesteran. [S3]</p>
  <h4>Poin bahasan</h4><p>Faktor diskonto diskret $(1 + s_t)^{-t}$. Rasio bobot $\frac{t}{1+s_t}$ di dalam penjumlahan. Konveksitas Fisher-Weil $C_{\text{FW}}$. Satuan tahun dan tahun kuadrat. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{FW}}^{\text{disk}} = \frac{1}{P} \sum_{t=1}^n \frac{t}{1+s_t} CF_t (1+s_t)^{-t}$, dan $C_{\text{FW}}^{\text{disk}} = \frac{1}{P} \sum_{t=1}^n \frac{t(t+1)}{(1+s_t)^2} CF_t (1+s_t)^{-t}$. [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung nilai sekarang tiap arus kas dengan $s_t$ masing-masing, kalikan dengan faktor $t/(1+s_t)$ untuk durasi dan $t(t+1)/(1+s_t)^2$ untuk konveksitas, lalu bagi $P$. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi 3 tahun kupon 6% dengan $s_1=4\%, s_2=5\%, s_3=6\%$, hitung $D_{\text{FW}}^{\text{disk}}$ dan bandingkan terhadap $D_{\text{mod}}$ pada YTM. Latihan: Ulangi untuk pergeseran $\Delta s = -25$ bps.</p>
  <h4>Batas Cakupan</h4><p>Asumsi frekuensi pembayaran sama dengan periode pemajemukan $s_t$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13B untuk aplikasi data kuotasi spot diskret.</p>
  <h4>Kesalahan umum</h4><p>Menarik faktor $(1+s_t)^{-1}$ ke luar tanda sigma padahal $s_t$ berbeda-beda tiap $t$.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan numerik Macaulay, Modified, dan Fisher-Weil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengukur besarnya penyimpangan antara ketiga metrik durasi pada berbagai bentuk kurva spot (normal, datar, terbalik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur besarnya penyimpangan antara ketiga metrik durasi pada berbagai bentuk kurva spot (normal, datar, terbalik). [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Kurva normal menanjak (steep upward). Kurva datar (flat). Kurva terbalik (inverted). Deviasi relatif dalam persen dan hari. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih sensitivitas $\epsilon = D_{\text{FW}} - D_{\text{mod}}$ diuji pada kurva spot sintetis untuk tenor 2, 10, dan 30 tahun. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel perbandingan untuk tiga tingkat kemiringan kurva dan dua tingkat kupon (rendah 2% dan tinggi 9%), lalu evaluasi galat aproksimasi terhadap perubahan harga eksak. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi 20 tahun kupon rendah dalam kurva terbalik curam, perbedaan $D_{\text{FW}}$ dan $D_{\text{mod}}$ menjadi paling terlihat. Latihan: Hitung galat estimasi harga $\Delta s = +100$ bps memakai $D_{\text{mod}}$ vs. $D_{\text{FW}}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis difokuskan pada obligasi bebas opsi dengan arus kas pasti.</p>
  <h4>Keterkaitan</h4><p>Memperkuat keputusan pemilihan model sebelum melangkah ke Effective Duration di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan selisih keduanya selalu bisa diabaikan untuk obligasi tenor sangat panjang.</p>
  </details>
  <details>
  <summary><h3>E. Batas asumsi pergeseran paralel pada analisis Fisher-Weil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi kondisi pasar ketika pergeseran paralel gagal menjelaskan variasi imbal hasil obligasi secara empiris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi pasar ketika pergeseran paralel gagal menjelaskan variasi imbal hasil obligasi secara empiris. [S2] [S4]</p>
  <h4>Poin bahasan</h4><p>Perubahan kemiringan (slope/steepening/flattening). Perubahan kelengkungan (twist/butterfly). Risiko imunisasi non-paralel. Keterbatasan historis kurva pemerintah. [S2] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Dekomposisi perubahan suku bunga: $\Delta s(t) = \Delta s_0 + \Delta s_1 f_1(t) + \Delta s_2 f_2(t) + \epsilon(t)$. [S2] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Simulasikan guncangan steepening ($\Delta s(2)=-20$ bps, $\Delta s(10)=+20$ bps) pada portofolio ber-$D_{\text{FW}}=5$ dan ukur sisa perubahan nilai bersih. [S2] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Strategi barbell dan bullet dengan $D_{\text{FW}}$ identik tetap memberi imbal hasil berbeda saat terjadi twist kurva. Latihan: Hitung untung/rugi relatif barbell vs. bullet saat kurva mendatar.</p>
  <h4>Batas Cakupan</h4><p>Model statistik faktor utama (PCA) dirinci lebih lanjut pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung dari Bab 13 ke Key-Rate Duration (Bab 15) dan imunisasi lanjut (Blueprint Buku 24).</p>
  <h4>Kesalahan umum</h4><p>Mengira durasi Fisher-Weil kebal terhadap segala jenis perubahan suku bunga pasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Effective Duration dan Effective Convexity untuk Obligasi Beropsi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran sensitivitas harga dengan beda hingga (finite difference) untuk instrumen berarus kas bergantung suku bunga.</p>
  <details>
  <summary><h3>A. Mengapa rumus analitik gagal pada obligasi callable dan putable</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerangkan bagaimana opsi tertanam (embedded options) mengubah jadwal arus kas ketika suku bunga bergerak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan bagaimana opsi tertanam (embedded options) mengubah jadwal arus kas ketika suku bunga bergerak. [S2]</p>
  <h4>Poin bahasan</h4><p>Obligasi callable (dapat ditarik penerbit). Obligasi putable (dapat dijual kembali pemegang). Harga puncak (price cap) dan harga lantai (price floor). Ketergantungan jalur (path dependence) pada MBS. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Harga obligasi callable: $P_{\text{callable}} = P_{\text{straight}} - V_{\text{call}}$, sehingga $\frac{\partial P}{\partial y} = \frac{\partial P_{\text{straight}}}{\partial y} - \frac{\partial V_{\text{call}}}{\partial y}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi wilayah suku bunga ketika opsi berada in-the-money, at-the-money, dan out-of-the-money, lalu analisis perubahan durasi di tiap wilayah. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat suku bunga turun di bawah kupon obligasi callable, kemungkinan penarikan dini meningkat tajam sehingga kenaikan harga tertahan mendekati harga call. Latihan: Gambarkan sketsa kurva harga-yield untuk callable vs. straight bond.</p>
  <h4>Batas Cakupan</h4><p>Model pohon binomial suku bunga dan OAS hanya digunakan sebagai input harga, bukan diturunkan lengkap di sini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas cakupan Bab 6A dengan metode numerik beda hingga pada Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Tetap memakai rumus Macaulay atau Modified Duration untuk mengestimasi risiko obligasi callable.</p>
  </details>
  <details>
  <summary><h3>B. Rumus Effective Duration dengan metode beda hingga sentral</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan estimasi numerik effective duration menggunakan revaluasi harga penuh pada pergeseran naik dan turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan estimasi numerik Effective Duration menggunakan revaluasi harga penuh pada pergeseran naik dan turun. [S2]</p>
  <h4>Poin bahasan</h4><p>Harga awal $P_0$, harga naik $P_+$, harga turun $P_-$. Ukuran langkah pergeseran paralel $\Delta y$ (lazim 10-50 bps). Effective Duration $D_{\text{eff}}$. Kekuatan metode sentral dibanding selisih maju. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{eff}} = \frac{P_- - P_+}{2 P_0 \Delta y}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Geser seluruh kurva suku bunga naik $+\Delta y$ untuk memperoleh $P_+$, geser turun $-\Delta y$ untuk memperoleh $P_-$, lalu substitusi ke rumus sentral. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $P_0 = 100$, $P_- = 102,40$ ($-50$ bps), dan $P_+ = 97,80$ ($+50$ bps), maka $D_{\text{eff}} = (102,40 - 97,80)/(2 \times 100 \times 0,005) = 4,60$ tahun. Latihan: Hitung $D_{\text{eff}}$ jika $P_-=101,10$ akibat plafon call.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan model valuasi bebas arbitrase yang konsisten dengan harga pasar awal $P_0$.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar praktik untuk MBS, ABS, dan obligasi korporasi beropsi.</p>
  <h4>Kesalahan umum</h4><p>Salah menempatkan urutan $P_+$ dan $P_-$ sehingga tanda durasi menjadi negatif untuk obligasi normal.</p>
  </details>
  <details>
  <summary><h3>C. Rumus Effective Convexity dan fenomena konveksitas negatif</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan beda hingga orde kedua untuk mengukur effective convexity dan mengenali risiko kelengkungan negatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan beda hingga orde kedua untuk mengukur Effective Convexity dan mengenali risiko kelengkungan negatif. [S2]</p>
  <h4>Poin bahasan</h4><p>Effective Convexity $C_{\text{eff}}$. Konveksitas negatif ($C_{\text{eff}} \lt 0$). Efek prepayment pada Mortgage-Backed Securities (MBS). Biaya re-hedging dinamis (gamma risk). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$C_{\text{eff}} = \frac{P_- + P_+ - 2 P_0}{P_0 (\Delta y)^2}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih kedua harga ekstrem terhadap dua kali harga awal, lalu bagi dengan $P_0 (\Delta y)^2$ (hati-hati satuan desimal $\Delta y$). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $P_0=100$, $P_-=101,10$, $P_+=97,80$, dan $\Delta y = 0,005$, diperoleh $C_{\text{eff}} = (101,10+97,80-200)/(100 \times 0,000025) = -440$. Latihan: Evaluasi apakah efek konveksitas negatif menguntungkan atau merugikan investor saat volatilitas naik.</p>
  <h4>Batas Cakupan</h4><p>Hati-hati terhadap konvensi pembagi $2$ pada beberapa literatur praktisi (pastikan konsisten dengan koefisien $1/2$ Taylor).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14B untuk analisis lengkap obligasi beropsi.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan bps langsung untuk $\Delta y$ di penyebut tanpa konversi ke desimal.</p>
  </details>
  <details>
  <summary><h3>D. Pemilihan ukuran langkah Δy dan stabilitas numerik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menentukan besaran guncangan $\delta y$ yang optimal agar galat pemotongan dan galat pembulatan seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan besaran guncangan $\Delta y$ yang optimal agar galat pemotongan dan galat pembulatan seimbang. [S2]</p>
  <h4>Poin bahasan</h4><p>Galat pemotongan (truncation error) proporsional terhadap $(\Delta y)^2$. Galat pembulatan mesin (rounding error). Ambang batas strike opsi. Uji konvergensi grid. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Bandingkan nilai $D_{\text{eff}}(\Delta y)$ dan $C_{\text{eff}}(\Delta y)$ untuk $\Delta y \in \{1, 5, 10, 25, 50, 100\}$ bps. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji sensitivitas dengan mengecilkan $\Delta y$ bertahap hingga hasil stabil pada dua atau tiga angka desimal bermakna. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi callable dekat harga par, $\Delta y = 100$ bps terlalu lebar karena melompati titik eksekusi call secara kasar; $\Delta y = 10$ hingga $25$ bps lebih informatif. Latihan: Identifikasi anomali angka saat $\Delta y = 0,1$ bps pada data berpembulatan dua desimal.</p>
  <h4>Batas Cakupan</h4><p>Bergantung pada ketelitian (presisi) model valuasi yang mendasarinya.</p>
  <h4>Keterkaitan</h4><p>Meningkatkan keandalan numerik sebelum komputasi skala portofolio di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih $\Delta y$ terlalu kecil pada harga pasar yang dibulatkan sehingga menghasilkan noise ekstrem.</p>
  </details>
  <details>
  <summary><h3>E. Interpretasi praktis untuk obligasi callable, putable, dan MBS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan effective duration dan convexity untuk mengevaluasi profil risiko lintas tiga kelas instrumen beropsi utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Effective Duration dan Convexity untuk mengevaluasi profil risiko lintas tiga kelas instrumen beropsi utama. [S2]</p>
  <h4>Poin bahasan</h4><p>Callable: durasi memendek saat yield turun, konveksitas negatif. Putable: durasi memendek saat yield naik, konveksitas positif kuat. MBS pass-through: contraction risk dan extension risk. Option-Adjusted Spread (OAS) konstan saat pergeseran. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan harga pada OAS tetap: $\frac{\Delta P}{P_0} \approx -D_{\text{eff}} \Delta y + \frac{1}{2} C_{\text{eff}} (\Delta y)^2$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan ketiga instrumen pada skenario penurunan yield $-100$ bps dan kenaikan yield $+100$ bps menggunakan tabel profil risiko. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi putable mempertahankan batas bawah harga saat suku bunga melonjak, sehingga konveksitas efektifnya lebih tinggi daripada obligasi lurus. Latihan: Tentukan instrumen mana yang paling diuntungkan jika volatilitas suku bunga turun.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis kredit spread duration yang berbeda dari suku bunga acuan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14 sebelum beralih ke guncangan kurva non-paralel pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan Effective Duration (OAS konstan) dengan Empirical Duration dari regresi pasar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Key-Rate Duration dan Risiko Non-Paralel Kurva Imbal Hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan metode Ho (1992) untuk memetakan sensitivitas harga terhadap titik-titik tenor kunci pada kurva imbal hasil.</p>
  <details>
  <summary><h3>A. Konsep pergeseran lokal berbasis fungsi segitiga (tent shifts)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan konstruksi pergeseran kurva terisolasi di sekitar satu tenor kunci $t_k$ dengan interpolasi linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konstruksi pergeseran kurva terisolasi di sekitar satu tenor kunci $t_k$ dengan interpolasi linear. [S2]</p>
  <h4>Poin bahasan</h4><p>Himpunan titik tenor kunci $\{t_1, t_2, \dots, t_K\}$ (misalnya 3 bln, 1, 2, 5, 10, 30 th). Fungsi pergeseran segitiga $\phi_k(t)$. Sifat partisi kesatuan $\sum_{k=1}^K \phi_k(t) = 1$. Linearitas guncangan lokal. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\phi_k(t) = \frac{t - t_{k-1}}{t_k - t_{k-1}}$ untuk $t \in [t_{k-1}, t_k]$, dan $\frac{t_{k+1} - t}{t_{k+1} - t_k}$ untuk $t \in [t_k, t_{k+1}]$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambarkan profil fungsi tent pada tenor kunci 5 tahun di antara tetangga 2 tahun dan 10 tahun, lalu periksa nilainya di tiap titik tenor. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $t=3,5$ tahun antara kunci 2 dan 5 tahun, $\phi_5(3,5) = (3,5-2)/(5-2) = 0,50$ dan $\phi_2(3,5)=0,50$. Latihan: Hitung bobot interpolasi pada $t=7$ tahun antara kunci 5 dan 10 tahun.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan Ho (1992) merupakan konstruksi linear; kurva berbasis spline dapat menghasilkan bobot sedikit berbeda.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi matematis bagi definisi Key-Rate Duration di Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Membuat fungsi tent yang tumpang tindih tidak berjumlah 1 di antara dua titik kunci.</p>
  </details>
  <details>
  <summary><h3>B. Definisi dan sifat penjumlahan Key-Rate Duration (KRD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan key-rate duration pada titik kunci $k$ dan membuktikan bahwa jumlah seluruh krd sama dengan durasi efektif total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan Key-Rate Duration pada titik kunci $k$ dan membuktikan bahwa jumlah seluruh KRD sama dengan durasi efektif total. [S2]</p>
  <h4>Poin bahasan</h4><p>Notasi $KRD_k$ atau $D_k$. Revaluasi lokal $P_{k,-}$ dan $P_{k,+}$. Identitas aditivitas $\sum_{k=1}^K KRD_k = D_{\text{eff}}$. Sensitivitas terhadap guncangan kurva terpisah. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$KRD_k = \frac{P_{k,-} - P_{k,+}}{2 P_0 \Delta y_k}$, dengan $\sum_{k=1}^K KRD_k \approx D_{\text{eff}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan guncangan $\pm \Delta y_k$ secara terisolasi pada tiap tenor kunci $k$, hitung $KRD_k$, lalu verifikasi jumlahnya terhadap $D_{\text{eff}}$ paralel. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi zero-coupon 5 tahun memiliki $KRD_5 \approx D_{\text{eff}}$ dan semua KRD lainnya nol. Latihan: Tentukan profil KRD untuk obligasi kupon 10 tahun yang jatuh tepat di titik kunci.</p>
  <h4>Batas Cakupan</h4><p>Untuk obligasi beropsi, identitas penjumlahan hanya bersifat aproksimasi akibat interaksi non-linear opsi.</p>
  <h4>Keterkaitan</h4><p>Memungkinkan pemetaan risiko per segmen jatuh tempo untuk portofolio Bab 15C.</p>
  <h4>Kesalahan umum</h4><p>Menguji perubahan harga pada pergeseran paralel dengan menjumlahkan KRD yang memakai basis tenor tidak lengkap.</p>
  </details>
  <details>
  <summary><h3>C. Profil KRD pada strategi Bullet, Barbell, dan Ladder</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan distribusi key-rate duration dari tiga struktur portofolio meskipun ketiganya memiliki durasi total identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan distribusi Key-Rate Duration dari tiga struktur portofolio meskipun ketiganya memiliki durasi total identik. [S2]</p>
  <h4>Poin bahasan</h4><p>Bullet: konsentrasi KRD di satu tenor menengah. Barbell: konsentrasi KRD di ujung pendek dan ujung panjang. Ladder: distribusi KRD relatif merata. Risiko lokal terhadap perubahan bentuk kurva. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Estimasi perubahan nilai portofolio: $\frac{\Delta P}{P_0} \approx -\sum_{k=1}^K KRD_k \Delta y_k$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel profil KRD (2 th, 5 th, 10 th, 30 th) untuk ketiga portofolio berdurasi 7 tahun, lalu uji terhadap skenario flattening dan steepening. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pergeseran steepening ($\Delta y_2 = -20$ bps, $\Delta y_{10} = +20$ bps), bullet dan barbell dengan durasi sama mencatat untung/rugi berbeda jauh. Latihan: Hitung estimasi P&L masing-masing portofolio pada skenario butterfly positif.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan konveksitas parsial untuk pergerakan suku bunga ekstrem.</p>
  <h4>Keterkaitan</h4><p>Memperluas analisis Bab 11 dengan presisi per tenor kunci.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua portofolio berdurasi total sama memiliki risiko suku bunga yang setara.</p>
  </details>
  <details>
  <summary><h3>D. Lindung nilai non-paralel dengan beberapa instrumen hedging</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun sistem persamaan linear untuk menetralkan beberapa krd sekaligus menggunakan portofolio instrumen lindung nilai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun sistem persamaan linear untuk menetralkan beberapa KRD sekaligus menggunakan portofolio instrumen lindung nilai. [S2]</p>
  <h4>Poin bahasan</h4><p>Vektor eksposur portofolio $\mathbf{k}_P$. Matriks sensitivitas instrumen hedging $\mathbf{K}_H$. Posisi lindung nilai $\mathbf{w}_H$. Hedging penuh vs. partial bucket hedging. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{k}_P + \mathbf{K}_H \mathbf{w}_H = \mathbf{0} \implies \mathbf{w}_H = -\mathbf{K}_H^{-1} \mathbf{k}_P$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih $K$ obligasi acuan cair (misalnya obligasi pemerintah tenor 2, 5, 10 tahun) dengan matriks $\mathbf{K}_H$ invertible, lalu selesaikan bobot posisi dolar masing-masing. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio dengan $KRD_2 = 1,2$, $KRD_5 = 2,5$, $KRD_{10} = 1,8$ dilindung nilai menggunakan tiga seri acuan cair hingga ketiga KRD bersih mendekati nol. Latihan: Pecahkan sistem $2 \times 2$ untuk tenor 2 dan 10 tahun.</p>
  <h4>Batas Cakupan</h4><p>Biaya transaksi dan likuiditas membatasi jumlah titik kunci yang ekonomis untuk di-hedge.</p>
  <h4>Keterkaitan</h4><p>Melengkapi hedging satu faktor Bab 12 dengan manajemen risiko multi-titik.</p>
  <h4>Kesalahan umum</h4><p>Memilih instrumen hedging yang terlalu berkorelasi sehingga matriks $\mathbf{K}_H$ mendekati singular.</p>
  </details>
  <details>
  <summary><h3>E. KR01 dan pelaporan risiko per bucket jatuh tempo</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerjemahkan key-rate duration ke dalam satuan mata uang (kr01) agar mudah dikelola oleh meja perdagangan dan komite risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan Key-Rate Duration ke dalam satuan mata uang (KR01) agar mudah dikelola oleh meja perdagangan dan komite risiko. [S2]</p>
  <h4>Poin bahasan</h4><p>Key-Rate DV01 ($KR01_k$). Bucket jatuh tempo (0-2 th, 2-5 th, 5-10 th, 10+ th). Limit risiko per bucket. Rekonsiliasi total $\sum KR01_k = DV01$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$KR01_k = P_0 \times KRD_k \times 0,0001$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan nilai pasar tiap posisi dengan vektor KRD dan 1 basis poin, lalu agregasikan menurut bucket jatuh tempo. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada portofolio Rp100 miliar dengan $KRD_5 = 2,40$, maka $KR01_5 = \text{Rp24 juta}$ per bps. Latihan: Hitung total DV01 dan persentase kontribusi bucket 5 tahun dari suatu tabel eksposur.</p>
  <h4>Batas Cakupan</h4><p>Perlu pembaruan berkala saat tenor obligasi bergeser melintasi batas bucket (roll-down).</p>
  <h4>Keterkaitan</h4><p>Menjadi format standar laporan risiko meja obligasi dan manajemen aset-liabilitas.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan KR01 berbasis tenor par dengan KR01 berbasis tenor spot tanpa penyesuaian definisi.</p>
  </details>
  <details>
  <summary><h3>F. Keterbatasan Key-Rate Duration pada instrumen beropsi dan MBS</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengidentifikasi alasan numerik mengapa penjumlahan krd dapat menyimpang dari $d_{\text{eff}}$ pada obligasi callable dan sekuritas berbasis hipotek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi alasan numerik mengapa penjumlahan KRD dapat menyimpang dari $D_{\text{eff}}$ pada obligasi callable dan sekuritas berbasis hipotek. [S2]</p>
  <h4>Poin bahasan</h4><p>Interaksi silang (cross-gamma) antar-tenor kunci. Ketergantungan jalur (path dependence) prepayment MBS. Pergeseran lokal memicu eksekusi opsi berbeda dari pergeseran paralel. Evaluasi akurasi hedge berbasis KRD. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Selisih aditivitas: $\delta = D_{\text{eff}} - \sum_{k=1}^K KRD_k$ yang diukur terhadap volatilitas model suku bunga. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\sum KRD_k$ terhadap $D_{\text{eff}}$ paralel pada obligasi pemerintah lurus (mendekati nol) vs. obligasi callable dekat harga par. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada MBS dengan risiko prepayment aktif, pergeseran lokal tenor 5 dan 10 tahun mengubah laju refinancing secara non-linear sehingga menghasilkan residual $\delta \neq 0$. Latihan: Jelaskan mengapa ukuran langkah $\Delta y_k$ yang terlalu lebar memperburuk galat ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model simulasi Monte Carlo penuh untuk MBS.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15 dengan peringatan praktis sebelum masuk ke dekomposisi PCA pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan skala ulang (rescaling) KRD secara mekanis tanpa memeriksa sumber non-linearitas opsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Durasi Parsial, Principal Component Analysis (PCA), dan Faktor Kurva</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan analisis sensitivitas deterministik dengan dekomposisi statistik pergerakan kurva imbal hasil melalui PCA.</p>
  <details>
  <summary><h3>A. Konsep durasi parsial (partial duration) pada kurva par dan forward</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan sensitivitas harga terhadap pergeseran titik spot, titik par, dan titik forward yang berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan sensitivitas harga terhadap pergeseran titik spot, titik par, dan titik forward yang berbeda. [S2]</p>
  <h4>Poin bahasan</h4><p>Spot-rate duration. Par-rate duration (umum dipakai pada swap). Forward-rate duration (bucketed forward). Kesesuaian pilihan basis dengan instrumen hedging. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Partial duration untuk vektor titik $\mathbf{z}$: $D_j^{(z)} = -\frac{1}{P} \frac{\partial P}{\partial z_j}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih basis kurva yang paling dekat dengan instrumen pasar cair yang digunakan untuk lindung nilai (misalnya swap par rate untuk meja derivatif). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada swap suku bunga, pergeseran pada tenor par 10 tahun sedikit berbeda dampaknya dibanding pergeseran pada tenor spot 10 tahun akibat efek bootstrapping kupon antara. Latihan: Jelaskan perbedaan kualitatif efeknya pada obligasi kupon tinggi vs. zero-coupon.</p>
  <h4>Batas Cakupan</h4><p>Transformasi antar-basis memerlukan matriks Jacobian kurva yang dihitung numerik.</p>
  <h4>Keterkaitan</h4><p>Memperjelas ragam terminologi industri setelah Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap KRD spot dan KRD par selalu memberikan angka identik untuk instrumen berkupon.</p>
  </details>
  <details>
  <summary><h3>B. Dekomposisi PCA pada pergerakan harian kurva imbal hasil</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan bagaimana principal component analysis merangkum puluhan perubahan tenor ke dalam tiga faktor ortogonal utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana Principal Component Analysis merangkum puluhan perubahan tenor ke dalam tiga faktor ortogonal utama. [S2]</p>
  <h4>Poin bahasan</h4><p>Matriks kovarians perubahan harian imbal hasil $\mathbf{\Sigma}$. Nilai eigen $\lambda_i$ dan vektor eigen $\mathbf{v}_i$. Proporsi varians terjelaskan. Tiga faktor utama: Level, Slope, dan Curvature. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\mathbf{\Sigma} = \mathbf{V} \mathbf{\Lambda} \mathbf{V}^T$, dengan varians faktor ke-$i$ sebesar $\lambda_i$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung perubahan harian (first difference) imbal hasil pada beberapa tenor acuan, bentuk matriks kovarians, lalu ekstrak tiga vektor eigen terbesar. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Secara empiris pada pasar obligasi pemerintah, Level kerap menjelaskan sekitar 85%-90% varians, Slope 5%-10%, dan Curvature 2%-4%. Latihan: Hitung persentase varians kumulatif dari vektor nilai eigen $[88, 8, 3, 1]$.</p>
  <h4>Batas Cakupan</h4><p>Pemuatan faktor (factor loadings) bergantung pada periode sampel dan rezim suku bunga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data empiris pasar dengan ukuran sensitivitas Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan PCA pada tingkat suku bunga (levels) alih-alih perubahan suku bunga (changes) yang stasioner.</p>
  </details>
  <details>
  <summary><h3>C. Level Duration, Slope Duration, dan Curvature Duration</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memetakan eksposur portofolio ke dalam tiga sumbu faktor utama pca untuk mengukur risiko bentuk kurva secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan eksposur portofolio ke dalam tiga sumbu faktor utama PCA untuk mengukur risiko bentuk kurva secara ringkas. [S2]</p>
  <h4>Poin bahasan</h4><p>Factor loadings $\beta_{k,m}$ untuk $m \in \{\text{Level}, \text{Slope}, \text{Curvature}\}$. Durasi faktor $D_{\text{PCA}, m}$. Interpretasi praktis terhadap fluktuasi kurva. Kelebihan dibanding terlalu banyak bucket KRD. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{PCA}, m} = \sum_{k=1}^K KRD_k \cdot \beta_{k,m}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambil produk titik (dot product) antara vektor Key-Rate Duration portofolio dan vektor eigen faktor ke-$m$. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio dengan KRD positif seimbang di ujung pendek dan negatif di ujung panjang memiliki Level Duration mendekati nol tetapi Slope Duration besar. Latihan: Hitung $D_{\text{PCA}}$ untuk tiga faktor dari vektor KRD sederhana.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan hubungan linear lokal dan kestabilan struktur korelasi antar-tenor.</p>
  <h4>Keterkaitan</h4><p>Menyederhanakan manajemen risiko portofolio multi-tenor menjadi tiga angka inti.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tanda positif/negatif relatif vektor eigen ketika menafsirkan arah eksposur steepening.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan kinerja lindung nilai: 1-faktor, 2-faktor, dan PCA</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengevaluasi efektivitas pengurangan varians p&l saat menambah jumlah faktor lindung nilai dari durasi tunggal ke model multi-faktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi efektivitas pengurangan varians P&L saat menambah jumlah faktor lindung nilai dari durasi tunggal ke model multi-faktor. [S2]</p>
  <h4>Poin bahasan</h4><p>Varians P&L residual. Rasio pengurangan varians (hedging effectiveness $R^2$). Trade-off biaya transaksi vs. akurasi hedge. Risiko over-fitting faktor minor. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$R^2 = 1 - \frac{\text{Var}(\Delta P_{\text{hedged}})}{\text{Var}(\Delta P_{\text{unhedged}})}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji historis (backtest) tiga strategi hedge (durasi saja, 2-titik KRD, 3-faktor PCA) pada sampel perubahan imbal hasil aktual. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menambah faktor kedua (Slope) sering kali menurunkan sebagian besar sisa varians risiko yang tidak tertangkap oleh durasi paralel. Latihan: Hitung $R^2$ bila varians awal 100 dan varians sisa 9.</p>
  <h4>Batas Cakupan</h4><p>Hasil backtest sangat peka terhadap krisis likuiditas ketika korelasi normal berubah tajam.</p>
  <h4>Keterkaitan</h4><p>Memberi landasan kuantitatif dalam memilih kompleksitas sistem risiko.</p>
  <h4>Kesalahan umum</h4><p>Mengejar 10 faktor lindung nilai yang justru memperbesar biaya dan kesalahan estimasi di luar sampel.</p>
  </details>
  <details>
  <summary><h3>E. Regresi durasi empiris (Empirical Duration) vs. analitik</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan durasi teoretis berbasis model harga dengan durasi empiris yang diestimasi dari regresi return obligasi terhadap yield acuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan durasi teoretis berbasis model harga dengan durasi empiris yang diestimasi dari regresi return obligasi terhadap yield acuan. [S2]</p>
  <h4>Poin bahasan</h4><p>Empirical Duration $\hat{D}_{\text{emp}}$. Koefisien regresi $\frac{\Delta P}{P} = \alpha - \hat{D}_{\text{emp}} \Delta y + \epsilon$. Efek korelasi spread kredit terhadap suku bunga acuan. Keterbatasan sampel data tidak likuid. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{D}_{\text{emp}} = -\frac{\text{Cov}(R_P, \Delta y)}{\text{Var}(\Delta y)}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan deret waktu return harga obligasi dan perubahan yield pemerintah acuan, lalu estimasi kemiringan regresi linear sederhana. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada obligasi korporasi imbal hasil tinggi (high-yield), spread kredit sering menyempit saat yield acuan naik sehingga durasi empirisnya lebih kecil daripada durasi efektif analitik. Latihan: Interpretasikan nilai $\hat{D}_{\text{emp}} = 2,1$ saat $D_{\text{eff}} = 4,5$.</p>
  <h4>Batas Cakupan</h4><p>Durasi empiris peka terhadap periode rezim pasar dan dapat berubah tanda selama flight-to-quality.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16 dengan menghubungkan teori deterministik ke data pasar nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengganti durasi analitik obligasi pemerintah secara sembarangan dengan angka regresi bersampel kecil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Durasi pada Instrumen Khusus: Floating-Rate, Inflasi, dan Perpetuitas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan konsep durasi dan konveksitas pada instrumen dengan struktur pembayaran non-standar.</p>
  <details>
  <summary><h3>A. Obligasi suku bunga mengambang (Floating-Rate Notes / FRN)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjelaskan mengapa durasi suku bunga acuan obligasi frn mendekati waktu hingga tanggal penetapan ulang kupon berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa durasi suku bunga acuan obligasi FRN mendekati waktu hingga tanggal penetapan ulang kupon berikutnya. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Reset date (tanggal reset kupon). Harga kembali ke par pada setiap reset date (tanpa risiko kredit berubah). Durasi efektif kecil ($\approx$ sisa waktu ke reset). Spread duration untuk perubahan margin kredit. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk FRN bebas risiko kredit: $D_{\text{Mac}} \approx \tau_{\text{reset}}$ (waktu hingga pembayaran/reset berikutnya). [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi harga FRN di antara dua tanggal reset menggunakan nilai sekarang dari kupon berikutnya yang sudah terkunci ditambah nilai par pada tanggal reset. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: FRN 5 tahun dengan reset kupon setiap 6 bulan yang baru saja membayar kupon memiliki durasi mendekati 0,5 tahun, bukan 5 tahun. Latihan: Hitung durasi FRN yang memiliki sisa 2 bulan menuju reset berikutnya.</p>
  <h4>Batas Cakupan</h4><p>Jika spread kredit berubah, eksposur risiko spread tetap proporsional terhadap jatuh tempo akhir (spread duration).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kontras tajam antara tenor jatuh tempo dan durasi suku bunga.</p>
  <h4>Kesalahan umum</h4><p>Mengira FRN bertenor 10 tahun sama berisikonya dengan obligasi kupon tetap 10 tahun terhadap kenaikan suku bunga acuan.</p>
  </details>
  <details>
  <summary><h3>B. Obligasi terkait inflasi (Inflation-Linked Bonds / TIPS)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membedakan antara real duration (sensitivitas terhadap imbal hasil riil) dan nominal duration pada obligasi berindeks inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan antara real duration (sensitivitas terhadap imbal hasil riil) dan nominal duration pada obligasi berindeks inflasi. [S2]</p>
  <h4>Poin bahasan</h4><p>Imbal hasil riil $y_r$ dan ekspektasi inflasi $i_e$. Persamaan Fisher aproksimasi $y_n \approx y_r + i_e$. Real duration $D_{\text{real}}$. Empirical beta inflasi terhadap yield nominal. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\Delta P}{P} \approx -D_{\text{real}} \Delta y_r = -D_{\text{real}} (\Delta y_n - \Delta i_e)$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus durasi standar pada arus kas riil dan yield riil untuk memperoleh $D_{\text{real}}$, lalu perhitungkan korelasi $\Delta y_r$ terhadap $\Delta y_n$ untuk estimasi nominal. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: TIPS 10 tahun memiliki real duration tinggi terhadap perubahan suku bunga riil, namun dapat bergerak stabil terhadap inflasi ekspektasian bila yield riil tetap. Latihan: Evaluasi perubahan harga bila yield riil naik $+20$ bps sementara inflasi ekspektasian naik $+30$ bps.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme jeda indeksasi (indexation lag) dan lantai deflasi (deflation floor) memengaruhi presisi estimasi.</p>
  <h4>Keterkaitan</h4><p>Memperluas pemahaman lintas aset pada instrumen lindung nilai inflasi.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nominal duration obligasi konvensional langsung dengan real duration TIPS seolah risikonya identik.</p>
  </details>
  <details>
  <summary><h3>C. Obligasi perpetuitas (Consol) dan anuitas tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menurunkan rumus tertutup durasi dan konveksitas yang elegan untuk obligasi tanpa tanggal jatuh tempo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup durasi dan konveksitas yang elegan untuk obligasi tanpa tanggal jatuh tempo. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Harga perpetuitas $P = \frac{C}{y}$. Durasi Macaulay perpetuitas $D_{\text{Mac}} = \frac{1+y}{y}$. Durasi modifikasi $D_{\text{mod}} = \frac{1}{y}$. Konveksitas modifikasi $C_{\text{mod}} = \frac{2}{y^2}$. [S1] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{Mac}} = \frac{1+y}{y}$, $D_{\text{mod}} = \frac{1}{y}$, dan $C_{\text{mod}} = \frac{2}{y^2}$ (untuk pembayaran tahunan). [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan $P(y) = C y^{-1}$ sekali dan dua kali terhadap $y$, lalu bagi dengan $-P$ dan $P$ masing-masing. [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $y = 5\%$, obligasi perpetuitas memiliki $D_{\text{Mac}} = 21$ tahun, $D_{\text{mod}} = 20$ tahun, dan $C_{\text{mod}} = 800$ tahun$^2$. Latihan: Hitung ketiga metrik tersebut bila $y = 8\%$ dan buktikan batas durasi obligasi berkupon par saat $T \to \infty$.</p>
  <h4>Batas Cakupan</h4><p>Untuk pembayaran $m$ kali setahun, $D_{\text{Mac}} = \frac{1 + y/m}{y}$ dan $D_{\text{mod}} = \frac{1}{y}$ tetap berlaku.</p>
  <h4>Keterkaitan</h4><p>Menutup teka-teki konvergensi durasi pada batas tenor tak hingga di Bab 5A.</p>
  <h4>Kesalahan umum</h4><p>Mengira durasi obligasi perpetuitas bernilai tak hingga padahal konvergen ke $(1+y)/y$.</p>
  </details>
  <details>
  <summary><h3>D. Obligasi kupon bertahap (Step-up) dan amortisasi (Sinking Fund)</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menghitung durasi dan konveksitas untuk obligasi yang arus kas kupon atau pokoknya berubah secara terjadwal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung durasi dan konveksitas untuk obligasi yang arus kas kupon atau pokoknya berubah secara terjadwal. [S3]</p>
  <h4>Poin bahasan</h4><p>Kupon bertingkat $c_t$. Jadwal pelunasan pokok bertahap (sinking fund). Weighted Average Life (WAL). Perbedaan WAL dengan Macaulay Duration. [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{WAL} = \frac{\sum_{t=1}^n t \cdot \text{Pokok}_t}{\sum_{t=1}^n \text{Pokok}_t}$, sementara $D_{\text{Mac}}$ mendiskonto seluruh arus kas (kupon dan pokok). [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun jadwal arus kas eksplisit dari awal hingga jatuh tempo, lalu terapkan rumus umum tabel durasi dan konveksitas dari Bab 8. [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Obligasi 10 tahun dengan pembayaran pokok 20% per tahun mulai tahun ke-6 memiliki WAL 8 tahun, jauh lebih pendek dari tenor akhir 10 tahun. Latihan: Bandingkan $D_{\text{Mac}}$ obligasi tersebut dengan obligasi bullet 10 tahun berkupon sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup opsi pelunasan dini berbasis harga pasar yang memicu call.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung metode tabel umum pada struktur korporasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jatuh tempo akhir (stated maturity) sebagai pengganti WAL atau durasi.</p>
  </details>
  <details>
  <summary><h3>E. Durasi ekuitas (Equity Duration) sebagai perluasan konseptual</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah memperkenalkan aplikasi konsep durasi pada penilaian saham berbasis model pertumbuhan dividen gordon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkenalkan aplikasi konsep durasi pada penilaian saham berbasis model pertumbuhan dividen Gordon. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Model Gordon $P = \frac{D_1}{k - g}$. Sensitivitas terhadap biaya ekuitas $k$. Durasi saham tumbuh tinggi (growth) vs. nilai (value). Keterbatasan asumsi pertumbuhan $g$ konstan. [S1] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_{\text{eq}} = -\frac{1}{P}\frac{\partial P}{\partial k} = \frac{1}{k - g}$ (pada model Gordon kontinu/modifikasi). [S1] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan rumus harga Gordon terhadap $k$, lalu bandingkan sensitivitas saham berdividen tinggi ($g$ kecil) dengan saham teknologi ($g$ besar mendekati $k$). [S1] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $k=10\%$ dan $g=3\%$, durasi ekuitas teoretis $\approx 14,3$ tahun; bila $g=7\%$, melonjak ke $33,3$ tahun. Latihan: Analisis mengapa saham pertumbuhan lebih rentan terhadap kenaikan suku bunga.</p>
  <h4>Batas Cakupan</h4><p>Bersifat konseptual; pertumbuhan laba perusahaan sebenarnya tidak konstan dan ikut berkorelasi dengan inflasi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan daya guna lintas-aset dari teori durasi Macaulay.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan durasi ekuitas teoretis secara langsung dengan durasi obligasi bebas risiko dalam alokasi aset.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengukuran Risiko Portofolio Pendapatan Tetap dalam Praktik Komputasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan prosedur komputasi terstruktur untuk menghitung, menguji, dan memvalidasi metrik durasi dan konveksitas secara algoritmik.</p>
  <details>
  <summary><h3>A. Alur data dan konstruksi jadwal arus kas bebas galat</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang skema data terstandar untuk tanggal pembayaran, konvensi hitungan hari, dan kalender hari libur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang skema data terstandar untuk tanggal pembayaran, konvensi hitungan hari, dan kalender hari libur. [S2]</p>
  <h4>Poin bahasan</h4><p>Konvensi day count: Actual/Actual, 30/360, Actual/360. Clean price vs. dirty price (accrued interest). Tanggal penyelesaian (settlement date). Validasi arus kas masa depan ($t_k > 0$). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Dirty price: $P_{\text{dirty}} = P_{\text{clean}} + AI$, dengan $AI$ adalah bunga berjalan. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan dirty price sebagai penyebut dalam perhitungan durasi dan konveksitas agar bobot nilai sekarang tepat berjumlah satu. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kesalahan menggunakan clean price sebagai pembagi pada obligasi yang hampir membayar kupon menyebabkan penyimpangan durasi yang nyata. Latihan: Tulis langkah validasi apakah $\sum w_k = 1$ hingga toleransi $10^{-10}$.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada ketepatan alur kalkulasi; detail library bahasa pemrograman tertentu tidak dibakukan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan input bersih bagi mesin kalkulasi Bab 18B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan bunga berjalan (accrued interest) saat menghitung durasi di antara tanggal kupon.</p>
  </details>
  <details>
  <summary><h3>B. Implementasi numerik durasi, konveksitas, dan DV01</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun algoritma deterministik untuk menghitung empat metrik dasar secara efisien dari array waktu dan arus kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun algoritma deterministik untuk menghitung empat metrik dasar secara efisien dari array waktu dan arus kas. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Vektor waktu $t_k$ dalam satuan tahun. Vektor arus kas $CF_k$. Vektor faktor diskonto $DF_k$. Penjumlahan terindeks tunggal (single-pass summation). [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Akumulasi $P = \sum PV_k$, $M_1 = \sum t_k PV_k$, $M_2 = \sum t_k(t_k+1/m) PV_k$ dalam satu putaran komputasi. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Implementasikan fungsi modular yang menerima `(times, cashflows, y, m)` dan mengembalikan `(P, D_mac, D_mod, C_mod, DV01)` secara konsisten. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk obligasi Bab 1A (5 th, kupon 8%, $y=6\%$, tahunan), algoritma menghasilkan $P = 108,4247$, $D_{\text{Mac}} = 4,3212$, $D_{\text{mod}} = 4,0766$, $C_{\text{mod}} = 20,7626$, dan $DV01 = 0,0442$. Latihan: Tambahkan pengujian otomatis untuk kasus zero-coupon.</p>
  <h4>Batas Cakupan</h4><p>Pastikan penanganan eksplisit untuk kasus khusus $t_k = 0$ atau $y = 0$.</p>
  <h4>Keterkaitan</h4><p>Menjamin kesesuaian numerik seluruh contoh sebelumnya pada buku ini.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pembulatan perantara pada $PV_k$ sebelum dijumlahkan yang menurunkan akurasi.</p>
  </details>
  <details>
  <summary><h3>C. Uji verifikasi silang antara rumus analitik dan beda hingga</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menerapkan pengujian otomatis (unit test) yang membandingkan turunan tertutup dengan aproksimasi sentral $\delta y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pengujian otomatis (unit test) yang membandingkan turunan tertutup dengan aproksimasi sentral $\Delta y$. [S2]</p>
  <h4>Poin bahasan</h4><p>Toleransi relatif ($\le 10^{-5}$ untuk durasi). Revaluasi penuh $P(y + \Delta y)$ dan $P(y - \Delta y)$. Deteksi bug pemajemukan atau faktor $m$. Uji batas ekstrem ($y$ sangat kecil atau tenor sangat panjang). [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\left| D_{\text{mod}}^{\text{analitik}} - \frac{P_- - P_+}{2 P_0 \Delta y} \right| \lt \varepsilon$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan pengujian silang menggunakan $\Delta y = 10^{-4}$ (1 bps) untuk setiap tipe obligasi yang baru ditambahkan ke sistem. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika salah lupa membagi dengan $m^2$ pada rumus konveksitas semesteran, uji beda hingga akan langsung mendeteksi galat faktor 4 kali lipat. Latihan: Rancang 4 kasus uji batas (par, premium, diskon, zero-coupon).</p>
  <h4>Batas Cakupan</h4><p>Untuk instrumen beropsi, hanya uji beda hingga yang berlaku sebagai acuan utama.</p>
  <h4>Keterkaitan</h4><p>Mencegah galat implementasi diam-diam sebelum angka dipakai pada keputusan portofolio.</p>
  <h4>Kesalahan umum</h4><p>Menguji kode hanya pada obligasi tahunan sehingga bug frekuensi $m$ tersembunyi.</p>
  </details>
  <details>
  <summary><h3>D. Agregasi tingkat portofolio dan rekonsiliasi bobot nilai pasar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun prosedur agregasi yang bebas dari bias bobot dengan memastikan total nilai pasar bersih konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun prosedur agregasi yang bebas dari bias bobot dengan memastikan total nilai pasar bersih konsisten. [S2]</p>
  <h4>Poin bahasan</h4><p>Bobot nilai pasar kotor $w_i = \frac{MV_i}{\sum MV_j}$. Dukungan posisi short ($w_i \lt 0$). Rekonsiliasi $\sum DV01_i = DV01_P$. Validasi terhadap perubahan suku bunga serentak pada seluruh posisi. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$D_P = \sum_{i=1}^N w_i D_i$, $C_P = \sum_{i=1}^N w_i C_i$, dan $DV01_P = \sum_{i=1}^N DV01_i$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Agregasikan $DV01$ absolut terlebih dahulu untuk keamanan saat terdapat posisi short (ketika total $MV$ bisa mendekati nol). [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika portofolio terdiri atas posisi long Rp100 miliar dan short Rp90 miliar, $MV$ bersih hanya Rp10 miliar sehingga $D_P$ menjadi sangat besar (efek leverage). Latihan: Verifikasi konsistensi antara $D_P$ dan $DV01_P / (MV_{\text{bersih}} \times 0,0001)$.</p>
  <h4>Batas Cakupan</h4><p>Penjumlahan langsung $D_P$ mengasumsikan seluruh obligasi mengalami pergeseran yield paralel yang sama.</p>
  <h4>Keterkaitan</h4><p>Menyelaraskan teori Bab 9 dengan praktik buku besar portofolio.</p>
  <h4>Kesalahan umum</h4><p>Membagi dengan nilai nominal (face value) alih-alih nilai pasar kotor (dirty market value).</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi profil sensitivitas dan stress testing skenario</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merancang keluaran laporan sensitivitas berbasis tabel skenario dan kurva laba/rugi (p&l profile).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang keluaran laporan sensitivitas berbasis tabel skenario dan kurva laba/rugi (P&L profile). [S2]</p>
  <h4>Poin bahasan</h4><p>Grid guncangan suku bunga ($-300$ hingga $+300$ bps). Perbandingan P&L eksak vs. linear vs. kuadratik. Skenario non-paralel (steepening, flattening, twist). Identifikasi titik batas kerugian. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Error relatif Taylor = $\frac{\Delta P_{\text{eksak}} - \Delta P_{\text{aproksimasi}}}{P_0}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun tabel stress test 7 titik guncangan untuk menampilkan efektivitas penambahan suku konveksitas pada guncangan besar. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pergerakan $+200$ bps, aproksimasi linear melebih-lebihkan kerugian dibanding hasil revaluasi penuh, sedangkan aproksimasi kuadratik menutup sebagian besar selisih tersebut. Latihan: Tentukan ambang bps di mana galat orde satu melewati 0,5% dari harga obligasi.</p>
  <h4>Batas Cakupan</h4><p>Stress testing deterministik tidak mencantumkan probabilitas statistik kejadian seperti VaR.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18 menuju studi kasus integratif di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan hanya satu angka durasi tanpa konteks besarnya guncangan yang relevan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Integratif: Dekomposisi Sensitivitas Portofolio Multi-Instrumen</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkai seluruh alat ukur dari Bab 1 hingga Bab 18 dalam satu studi kasus portofolio pendapatan tetap lengkap.</p>
  <details>
  <summary><h3>A. Profil portofolio kasus dan struktur arus kas gabungan</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menetapkan komposisi portofolio nyata berisi obligasi pemerintah kupon tetap, zero-coupon, obligasi berjangka pendek, dan posisi hedging.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan komposisi portofolio nyata berisi obligasi pemerintah kupon tetap, zero-coupon, obligasi berjangka pendek, dan posisi hedging. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Komposisi nilai pasar tiap seri. Tingkat kupon, jatuh tempo, dan frekuensi $m$. Yield pasar awal dan total nilai pasar. Benchmark pembanding. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai pasar total $V_0 = \sum_{i=1}^M MV_i$, dengan bobot $w_i = MV_i / V_0$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel ringkasan karakteristik instrumen (nominal, clean price, accrued interest, dirty price, jumlah lembar, nilai pasar total). [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Portofolio Rp500 miliar menggabungkan seri 2 th (20%), seri 5 th (35%), seri 10 th (30%), dan seri 20 th zero-coupon (15%) untuk merepresentasikan variasi durasi dan konveksitas. Latihan: Hitung total nilai pasar dan verifikasi $\sum w_i = 100\%$.</p>
  <h4>Batas Cakupan</h4><p>Data bersifat ilustratif terstruktur untuk latihan integratif, bukan rekomendasi investasi.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan prasyarat dari Bab 1-5, 6-9, dan 15-18.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan bobot nominal dengan bobot nilai pasar dalam ringkasan portofolio.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan metrik terpadu: Durasi, Konveksitas, dan DV01</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah mengeksekusi perhitungan lengkap macaulay, modified, convexity, dan dv01 untuk setiap aset dan agregat portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengeksekusi perhitungan lengkap Macaulay, Modified, Convexity, dan DV01 untuk setiap aset dan agregat portofolio. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Tabel kontribusi aset terhadap $D_P$, $C_P$, dan $DV01_P$. Rekonsiliasi silang. Identifikasi penyumbang risiko terbesar. Konversi ke satuan dolar/rupiah per bps. [S2] [S3]</p>
  <h4>Definisi &amp; notasi</h4><p>Kontribusi risiko aset ke-$i$: $\text{RiskShare}_i = \frac{DV01_i}{DV01_P}$. [S2] [S3]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung seluruh metrik per seri, kalikan dengan bobot nilai pasar $w_i$, lalu jumlahkan untuk memperoleh angka portofolio. [S2] [S3]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seri 20 tahun zero-coupon meski berbobot nilai pasar hanya 15% dapat menyumbang porsi DV01 jauh lebih besar dibanding seri 2 tahun berbobot 20%. Latihan: Identifikasi aset dengan rasio konveksitas per durasi tertinggi.</p>
  <h4>Batas Cakupan</h4><p>Belum memperhitungkan korelasi perubahan yield antar-tenor pada tahap ini.</p>
  <h4>Keterkaitan</h4><p>Memberi gambaran lengkap eksposur orde satu dan orde dua.</p>
  <h4>Kesalahan umum</h4><p>Mengira porsi risiko suku bunga selalu sebanding dengan porsi nilai pasar aset.</p>
  </details>
  <details>
  <summary><h3>C. Pemetaan Key-Rate Duration dan evaluasi risiko bentuk kurva</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menjabarkan eksposur portofolio ke titik tenor kunci (2, 5, 10, 20 th) untuk mendeteksi konsentrasi risiko non-paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjabarkan eksposur portofolio ke titik tenor kunci (2, 5, 10, 20 th) untuk mendeteksi konsentrasi risiko non-paralel. [S2]</p>
  <h4>Poin bahasan</h4><p>Matriks KRD per instrumen. Vektor $KRD_P$ dan $KR01_P$ portofolio. Uji skenario steepening, flattening, dan twist. Rekonsiliasi $\sum KRD_{P,k} = D_{\text{eff}, P}$. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_{\text{non-paralel}} \approx -\sum_{k} KR01_{P,k} \cdot (\Delta y_k \text{ dalam bps})$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan vektor $KR01_P$ dengan perubahan bps pada tiga skenario bentuk kurva untuk mengukur untung/rugi relatif terhadap pergeseran paralel. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika kurva mendatar (ujung 2 th naik $+30$ bps, ujung 20 th turun $-20$ bps), portofolio tetap mengalami pergeseran nilai walaupun perubahan rata-rata kecil. Latihan: Rancang skenario twist yang menghasilkan kerugian terbesar pada portofolio studi kasus.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas kurva didasarkan pada definisi pergeseran linear Ho (1992).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Bab 15 langsung dengan studi kasus portofolio.</p>
  <h4>Kesalahan umum</h4><p>Hanya melihat durasi total sehingga buta terhadap risiko konsentrasi tenor 20 tahun.</p>
  </details>
  <details>
  <summary><h3>D. Rancangan lindung nilai (hedging) dan uji stres pasca-hedge</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah merumuskan strategi lindung nilai dua tahap: penetralan dv01 paralel dan penyesuaian eksposur krd kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan strategi lindung nilai dua tahap: penetralan DV01 paralel dan penyesuaian eksposur KRD kunci. [S2]</p>
  <h4>Poin bahasan</h4><p>Pilihan instrumen hedging cair. Ukuran posisi nominal short/long. Residual duration dan residual convexity. Uji perbandingan P&L sebelum vs. sesudah hedge. [S2]</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk hedge durasi paralel: $V_H = -\frac{DV01_P}{DV01_H^{\text{per unit}}}$. [S2]</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ukuran hedge satu faktor terlebih dahulu, lalu bandingkan residual risikonya dengan hedge dua faktor pada skenario steepening. [S2]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hedge menggunakan seri 5 tahun saja menetralkan pergeseran paralel tetapi meninggalkan risiko twist signifikan; kombinasi seri 2 dan 10 tahun meredam keduanya. Latihan: Verifikasi besarnya sisa kerugian pada skenario $\pm 150$ bps pasca-hedge.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya pinjaman repo, margin awal, atau selisih bid-ask pasar.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian aplikasi dari Bab 12 dan Bab 15D.</p>
  <h4>Kesalahan umum</h4><p>Melakukan over-hedging pada titik kunci yang jarang bergerak namun mahal biaya likuiditasnya.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan eksekutif risiko dan jembatan ke Buku 23 dan 24</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah menyusun memo ringkas hasil dekomposisi risiko sekaligus memetakan langkah lanjutan dalam rumpun manajemen portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun memo ringkas hasil dekomposisi risiko sekaligus memetakan langkah lanjutan dalam rumpun manajemen portofolio. [S1] [S2] [S3] [S4]</p>
  <h4>Poin bahasan</h4><p>Indikator kunci KPI risiko suku bunga. Rekomendasi pemantauan rebalancing (duration drift). Peta keterkaitan dengan kurva spot/forward (Buku 23). Peta keterkaitan dengan imunisasi liabilitas (Buku 24). [S1] [S2] [S3] [S4]</p>
  <h4>Definisi &amp; notasi</h4><p>Checklist verifikasi akhir: konsistensi dirty price, penjumlahan bobot, kesesuaian KRD, dan uji batas skenario. [S1] [S2] [S3] [S4]</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun satu halaman ringkasan risiko yang memadukan angka durasi, konveksitas, KR01, dan skenario stres utama untuk dibaca pengambil keputusan. [S1] [S2] [S3] [S4]</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memo risiko menyatakan profil durasi 6,8 th, konveksitas 72,5 th$^2$, eksposur terbesar di bucket 10 th, serta batas kerugian skenario $+100$ bps. Latihan: Tulis daftar pertanyaan kritis yang wajib diajukan sebelum mempercayai angka durasi portofolio.</p>
  <h4>Batas Cakupan</h4><p>Imunisasi eksplisit terhadap kewajiban finansial dan pencocokan arus kas dibahas tuntas pada Blueprint Buku 24.</p>
  <h4>Keterkaitan</h4><p>Menutup keseluruhan Blueprint Buku 22 secara utuh dan mengarah ke lanjutan Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada angka metrik tanpa mengaitkannya dengan struktur kurva atau tujuan kewajiban portofolio.</p>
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

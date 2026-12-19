<h1>Pengukuran Return: Money-Weighted, Time-Weighted, dan Indeks Pasar</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 07. Matematika Keuangan | Rumpun 05. Arus Kas Umum, Portofolio, dan Imunisasi | Buku 20</p>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pengukuran kinerja investasi: return periode kepemilikan (HPR), rata-rata aritmetika vs geometrik, <em>money-weighted rate of return</em> (MWRR/Dietz), <em>time-weighted rate of return</em> (TWRR/NAB), perbandingan dua ukuran dan <em>behavior gap</em>, return portofolio multi-aset dan <em>drift</em>, indeks pasar (harga, kapitalisasi, bobot sama), return nominal vs riil (Fisher), pengantar risiko/Sharpe Ratio, serta kajian kasus laporan kinerja reksa dana. Evaluasi proyek NPV/IRR menjadi milik Buku 19; estimasi statistik variansi/korelasi milik cabang Statistika; teori portofolio <em>mean-variance</em> dan CAPM menjadi milik Buku 21; imunisasi menjadi milik Buku 24.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Broverman, S. A. (2017). <em>Mathematics of Investment and Credit</em> (7th ed.). ACTEX Learning. ISBN 978-1-63588-221-6. Ch. 5 (§5.2.1 <em>Dollar-Weighted Rate of Return</em>, §5.2.2 <em>Time-Weighted Rate of Return</em>, §5.3).</li>
  <li><strong>[S2]</strong> Bodie, Z., Kane, A., &amp; Marcus, A. J. (2018). <em>Investments</em> (11th ed., Ch. 2, Ch. 5, &amp; Ch. 24). McGraw-Hill. (<em>Portfolio Returns, Arithmetic vs. Geometric Average, Real vs. Nominal Returns, Market Indexes</em>).</li>
  <li><strong>[S3]</strong> Kellison, S. G. (2009). <em>The Theory of Interest</em> (3rd ed.). McGraw-Hill. Ch. 5 (<em>Dollar-Weighted &amp; Time-Weighted Yield Rates</em>).</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan pengukuran hasil investasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan return periode tunggal (HPR), total return dengan dividen, serta mengapa arus masuk-keluar investor menuntut ukuran kinerja khusus.</p>

  <details>
  <summary><h3>A. Return periode kepemilikan (HPR)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persentase perubahan kekayaan dari satu investasi tanpa arus kas antara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung HPR dengan memasukkan perubahan harga sekaligus pendapatan tunai.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen <em>capital gain/loss</em> dan <em>income yield</em>; rumus dasar HPR. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$HPR = \dfrac{P_1 - P_0 + D_1}{P_0}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan harga awal dari harga akhir, tambahkan dividen/kupon, lalu bagi dengan harga awal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Beli saham Rp10.000, terima dividen Rp500, jual Rp11.000 $\implies HPR = (11.000 - 10.000 + 500)/10.000 = 15\%$. Latihan: Hitung HPR bila harga jual Rp9.500 dengan dividen Rp500.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak dividen dan komisi pialang.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan nilai waktu uang Buku 09 & 19; dasar untuk Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan dividen $D_1$ ke pembilang rumus HPR.</p>
  </details>

  <details>
  <summary><h3>B. Return aritmetika vs geometrik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rata-rata aritmetika selalu terlalu optimistis untuk pertumbuhan majemuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keduanya dan memahami ketaksamaan $R_G \le R_A$.</p>
  <h4>Poin bahasan</h4>
  <p>Tautan majemuk $(1+R_G)^n = \prod (1+r_t)$; volatilitas menggerus return geometrik. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_A = \frac{1}{n}\sum r_t$, sedangkan $R_G = \left[\prod_{t=1}^{n}(1+r_t)\right]^{1/n} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pakai $R_G$ untuk kinerja historis aktual dan $R_A$ untuk ekspektasi satu periode mendatang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Return +50% lalu -50% memberi $R_A = 0{,}0\%$, namun $R_G = -13{,}40\%$ (modal Rp100jt jadi Rp75jt!). Latihan: Hitung $R_A$ dan $R_G$ untuk +20% dan -10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi statistik variansi sampel penuh milik cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi HPR Subbab 1.A; dipakai sepanjang Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan modal kembali utuh 0% setelah untung 50% lalu rugi 50%.</p>
  </details>

  <details>
  <summary><h3>C. Dampak setoran dan penarikan eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa <code>B/A - 1</code> gagal ketika investor menambah atau menarik dana di tengah tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan pertumbuhan hasil investasi dari penambahan modal segar.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>external cash flow</em> $C_t$; total bunga diperoleh $I = B - A - \sum C_t$. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I = B_{\text{akhir}} - A_{\text{awal}} - \sum C_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat saldo awal, seluruh arus eksternal bertanda (+ setoran, - penarikan), dan saldo akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo awal Rp100jt, setor Rp100jt di tengah tahun, saldo akhir Rp200jt $\implies$ laba investasi $I = 0$ (bukan +100%!). Latihan: Hitung $I$ bila saldo akhir Rp215jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya manajemen reksa dana harian.</p>
  <h4>Keterkaitan</h4>
  <p>Membuka kebutuhan atas MWRR (Bab 2) dan TWRR (Bab 3).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kenaikan saldo akibat setoran baru sebagai keuntungan investasi.</p>
  </details>

  <details>
  <summary><h3>D. Menandai garis waktu portofolio</h3></summary>
  <p><strong>Catatan:</strong> Menggambar diagram saldo sebelum (<em>pre-cashflow</em>) dan sesudah (<em>post-cashflow</em>) arus eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menata tanggal valuasi tepat sebelum setiap setoran atau penarikan.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi $B_{t}^-$ (sebelum arus) dan $B_{t}^+$ (sesudah arus). Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$B_t^+ = B_t^- + C_t$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis dua angka di tanggal yang sama setiap kali terjadi setoran atau penarikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $t=0{,}5$, $B_{0{,}5}^- = 120$jt, $C_{0{,}5} = +100$jt, sehingga $B_{0{,}5}^+ = 220$jt. Latihan: Gambar garis waktu untuk penarikan Rp30jt di $t=0{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti buku besar akuntansi portofolio.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah perhitungan Bab 2 dan Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur saldo sebelum setoran dengan saldo sesudah setoran pada perhitungan sub-periode.</p>
  </details>

  <details>
  <summary><h3>E. Prinsip memilih ukuran kinerja yang adil</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan pembedaan tujuan: menilai investor (MWRR) vs menilai manajer dana (TWRR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan metrik mana yang relevan bagi suatu laporan kinerja.</p>
  <h4>Poin bahasan</h4>
  <p>Kendali atas arus kas eksternal sebagai penentu pilihan metrik. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada konteks evaluasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Apakah pihak yang dinilai menentukan kapan uang masuk/keluar?'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investor ritel bebas memilih waktu setor sehingga cocok memakai MWRR; manajer reksa dana tidak mengendalikan waktu setor nasabah sehingga wajib dinilai lewat TWRR. Latihan: Tentukan metrik tepat untuk tabungan pensiun pribadi.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar audit penuh GIPS berada di luar buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1; membuka MWRR di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai manajer reksa dana memakai MWRR ketika nasabah ramai-ramai masuk tepat sebelum pasar turun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Ukuran berbobot uang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan Money-Weighted Rate of Return (MWRR / Dollar-Weighted Return) baik persamaan nilai eksak maupun pendekatan Dietz sederhana.</p>

  <details>
  <summary><h3>A. Definisi eksak MWRR sebagai IRR portofolio</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan MWRR sebagai tingkat bunga efektif $i$ yang menyeimbangkan arus masuk dan keluar dana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan nilai MWRR di $t=1$ untuk sembarang jadwal setoran/penarikan.</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan langsung dengan IRR (Buku 19); bobot dolar yang terpapar waktu. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A(1+i) + \sum C_k (1+i)^{1-t_k} = B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Akumulasikan saldo awal dan semua arus eksternal ke akhir periode, lalu selesaikan untuk $i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo awal 100jt, setor +100jt di $t=0{,}5$, akhir 200jt $\implies 100(1+i)+100(1+i)^{0{,}5} = 200 \implies i = 0{,}00\%$. Latihan: Ubah saldo akhir menjadi 230jt dan tulis persamaannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi numerik lebih dari 2 arus mengikuti metode Buku 19 Bab 5.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 19 ke kinerja dana; dilanjutkan aproksimasi Dietz di Subbab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pangkat pecahan $(1-t_k)$ pada setoran tengah tahun.</p>
  </details>

  <details>
  <summary><h3>B. Pendekatan bunga sederhana (Metode Dietz)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir MWRR secara cepat memakai aproksimasi linear penyebut modal tertimbang waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MWRR aproksimasi menggunakan rumus klasik Broverman §5.2.1.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $i \approx \dfrac{I}{A + \sum C_k(1 - t_k)}$; pengurangan galat untuk return moderat. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$i_{\text{MW}} \approx \dfrac{B - A - \sum C_k}{A + \sum C_k(1 - t_k)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total bunga $I$ di pembilang, lalu hitung modal efektif rata-rata di penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Awal 100jt, setor +40jt di $t=0{,}25$, tarik -20jt di $t=0{,}75$, akhir 132jt: $I = 12$jt, penyebut $= 100 + 40(0{,}75) - 20(0{,}25) = 125$jt $\implies i \approx 9{,}60\%$. Latihan: Ulangi bila setoran +40jt digeser ke $t=0{,}75$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode <em>Modified Dietz</em> harian lanjutan cukup disinggung konsepnya.</p>
  <h4>Keterkaitan</h4>
  <p>Mempercepat perhitungan Subbab 2.A; diuji ketepatannya di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai bobot $t_k$ alih-alih sisa waktu $(1 - t_k)$ pada penyebut rumus.</p>
  </details>

  <details>
  <summary><h3>C. Membandingkan MWRR aproksimasi vs eksak</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi seberapa dekat pendekatan Dietz terhadap solusi persamaan nilai penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa residu persamaan eksak saat memasukkan taksiran $i_{\text{MW}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Batas keakuratan aproksimasi Dietz (paling tepat saat $|i| \lt 15\%$ dan arus kecil). Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Galat absolut $= |i_{\text{eksak}} - i_{\text{Dietz}}|$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan $i_{\text{Dietz}}$ ke persamaan eksak; jika selisih $\gt  0{,}2\%$, lakukan satu langkah interpolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 2.A ($I=0$), baik eksak maupun Dietz sama-sama memberi tepat $0{,}00\%$. Latihan: Uji $i_{\text{Dietz}} = 9{,}60\%$ pada contoh Subbab 2.B ke persamaan majemuk eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma Brent/Newton otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin akurasi Bab 2; diikuti tafsir timing di Subbab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus aproksimasi selalu eksak pada volatilitas ekstrem +80%.</p>
  </details>

  <details>
  <summary><h3>D. Kepekaan MWRR terhadap waktu arus dana</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua investor di reksa dana yang sama bisa punya MWRR sangat berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan efek <em>market timing</em> investor pada angka MWRR.</p>
  <h4>Poin bahasan</h4>
  <p>Kasus masuk saat puncak vs masuk saat dasar pasar. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila setoran besar masuk tepat sebelum periode rugi, maka $MWRR \lt TWRR$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ukuran saldo pada sub-periode untung vs sub-periode rugi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investor yang setor Rp100jt tepat sebelum rugi -9,09% memiliki MWRR 0% meski kinerja dana sebenarnya +9,09%. Latihan: Jelaskan arah MWRR jika setoran masuk tepat sebelum lonjakan +20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan ukuran keterampilan seleksi saham manajer.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke perbandingan dengan TWRR di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan manajer reksa dana atas MWRR rendah akibat salah waktu setor investor.</p>
  </details>

  <details>
  <summary><h3>E. Latihan dan pencatatan MWRR tahunan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun laporan ringkas MWRR lengkap dengan daftar arus bertanggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dan melaporkan MWRR 1 tahun untuk minimal 3 arus eksternal.</p>
  <h4>Poin bahasan</h4>
  <p>Format pelaporan: saldo awal, arus $(t_k, C_k)$, saldo akhir, total laba $I$, metode hitung, dan MWRR. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek wajib: $I = B - A - \sum C_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel arus bertanggal terlebih dahulu sebelum menghitung pembilang dan penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Awal 200jt, setor +50jt ($t=0{,}5$), akhir 272jt: $I = 22$jt, penyebut 225jt $\implies MWRR \approx 9{,}78\%$. Latihan: Hitung ulang bila saldo akhir 280jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tahun kabisat 366 hari.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; membuka TWRR di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis penarikan sebagai angka positif pada rumus <code>B - A - C</code>.</p>
  </details>

  <details>
  <summary><h3>F. Perbedaan Dietz sederhana dan Modified Dietz</h3></summary>
  <p><strong>Catatan:</strong> Mengenal penyempurnaan bobot hari eksak pada penyebut MWRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengganti <code>0,5</code> atau pecahan kasar dengan proporsi hari tepat <code>(T - d_k) / T</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi $w_k = (T - d_k)/T$ dalam kalender aktual. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$i_{\text{MD}} = \dfrac{B - A - \sum C_k}{A + \sum w_k C_k}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih hari tersisa dari tanggal arus hingga akhir periode, lalu bagi oleh total hari periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setoran pada hari ke-90 dari 365 hari memiliki bobot $w_k = 275/365 = 0{,}7534$. Latihan: Hitung bobot untuk hari ke-200 dari 365 hari.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>linked Modified Dietz</em> harian otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Memperhalus rumus Bab 2.B; mengarah ke TWRR Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $d_k/T$ (hari berlalu) alih-alih $(T-d_k)/T$ (hari tersisa).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Ukuran berbobot waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan Time-Weighted Rate of Return (TWRR) dengan menautkan secara geometrik return sub-periode untuk menghilangkan distorsi arus dana eksternal.</p>

  <details>
  <summary><h3>A. Membagi periode pada tiap arus eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menyusun sub-periode bersih yang bebas dari setoran atau penarikan di tengahnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah 1 tahun menjadi $k$ sub-periode berdasarkan tanggal arus kas eksternal.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip valuasi pra-arus $B_j^-$ dan pasca-arus $B_j^+$ (Broverman, 2017, §5.2.2). Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Return sub-periode ke-$j$: $r_j = \dfrac{B_j^- - B_{j-1}^+}{B_{j-1}^+}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat saldo tepat sebelum arus baru sebagai akhir sub-periode lama, dan setelah arus baru sebagai awal sub-periode baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sub-periode 1: $100 \to 120$ ($r_1 = 20{,}00\%$); setelah setor +100 menjadi 220; Sub-periode 2: $220 \to 200$ ($r_2 = -9{,}09\%$). Latihan: Hitung $r_1, r_2$ bila saldo akhir 231jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Membutuhkan nilai pasar portofolio di setiap tanggal arus kas.</p>
  <h4>Keterkaitan</h4>
  <p>Menghilangkan kelemahan MWRR Bab 2; ditautkan di Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi saldo akhir 200jt langsung dengan 120jt tanpa menambahkan setoran 100jt ke penyebut.</p>
  </details>

  <details>
  <summary><h3>B. Menautkan return secara geometrik (chaining)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh faktor pertumbuhan sub-periode menjadi satu TWRR utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung TWRR menggunakan perkalian faktor $(1 + r_j)$.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus <em>geometric linking</em> standar industri reksa dana dan GIPS. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TWRR = \prod_{j=1}^{m} (1 + r_j) - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan semua $(1+r_j)$ secara berurutan, lalu kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Subbab 3.A: $TWRR = (1{,}20)(0{,}909091) - 1 = 9{,}09\%$. Latihan: Tautkan tiga sub-periode dengan return +10%, -5%, dan +8%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengizinkan penjumlahan langsung $r_1 + r_2$ sebagai pengganti perkalian.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 3.A; disetahunkan di Subbab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $20\% + (-9{,}09\%) = 10{,}91\%$ alih-alih mengalikan faktor.</p>
  </details>

  <details>
  <summary><h3>C. Menyetahunkan TWRR multi-periode</h3></summary>
  <p><strong>Catatan:</strong> Mengubah TWRR kumulatif 6 bulan atau 3 tahun menjadi laju tahunan efektif (CAGR).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan <em>annualizing</em> memakai pangkat $1/T$ (untuk $T \ge 1$ tahun).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus CAGR; peringatan kehati-hatian bila menyetahunkan periode sangat pendek ($\lt 1$ tahun). Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TWRR_{\text{tahunan}} = (1 + TWRR_{\text{kumulatif}})^{1/T} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil faktor akumulasi total, pangkatkan dengan $1/T$ (dalam tahun), kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TWRR kumulatif 3 tahun sebesar +33,1% memberi $TWRR_{\text{tahunan}} = 1{,}331^{1/3} - 1 = 10{,}00\%$/thn. Latihan: Setahunkan return 2 tahun +21%.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar GIPS melarang menyetahunkan kinerja historis kurang dari 1 tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Membuat kinerja multi-tahun dapat dibandingkan; diverifikasi di Subbab 3.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi return kumulatif 3 tahun +33,1% langsung dengan 3 (menjadi 11,03%).</p>
  </details>

  <details>
  <summary><h3>D. Bukti invariansi TWRR terhadap arus investor</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa besar kecilnya setoran di tengah tahun tidak mengubah nilai TWRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa menggandakan setoran $C_{0{,}5}$ tidak menggeser angka TWRR sedikit pun.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat kebal terhadap arus eksternal; alasan TWRR menjadi standar evaluasi manajer. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio $B_2 / B_1^+$ tetap sama selama aset tetap berinvestasi di portofolio yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah setoran +100jt pada Subbab 3.A menjadi +500jt lalu hitung ulang $r_1, r_2$, dan TWRR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika setor +500jt ($B_1^+ = 620$jt) lalu turun 9,09% ke 563,64jt, $TWRR$ tetap tepat 9,09%. Latihan: Jelaskan perbedaan dampak perubahan itu pada MWRR.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam praktik, biaya transaksi pembelian aset baru dapat sedikit memengaruhi hasil.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan utama menuju perbandingan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira setoran besar otomatis menaikkan TWRR reksa dana.</p>
  </details>

  <details>
  <summary><h3>E. Reksa dana dan metode Nilai Aktiva Bersih per Unit</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan TWRR secara langsung dengan perubahan harga NAB/UP harian reksa dana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung TWRR langsung dari <code>NAB_akhir / NAB_awal - 1</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Mekanisme unit penyertaan (<em>unitization</em>); setoran baru hanya menambah jumlah unit. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TWRR = \dfrac{NAB_T}{NAB_0} - 1$ (bila seluruh dividen diinvestasikan kembali ke unit).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagilah harga NAB per unit akhir oleh harga NAB per unit awal lalu kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: NAB/UP naik dari Rp1.000 menjadi Rp1.125 $\implies TWRR = 12{,}5\%$ berapa pun jumlah nasabah yang masuk/keluar. Latihan: Hitung TWRR jika NAB/UP bergerak dari Rp1.500 ke Rp1.620.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan <em>subscription/redemption fee</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3; mengantar langsung ke Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan perubahan NAB dengan total aset kelolaan (AUM) saat mencari return persentase.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Perbandingan dua ukuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara berdampingan MWRR dan TWRR untuk membaca efek waktu keputusan investor (<em>investor behavior gap</em>).</p>

  <details>
  <summary><h3>A. Kapan MWRR tepat sama dengan TWRR</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kondisi tanpa arus kas eksternal atau return konstan tiap sub-periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan kesamaan kedua ukuran ketika $C_k = 0$ sepanjang tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Kondisi ekuivalensi: $C_k = 0$ atau $r_1 = r_2 = \dots = r_m$. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $C_k = 0$, maka $MWRR = TWRR = B/A - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ada tidaknya arus eksternal sebelum memutuskan memakai keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio Rp100jt tanpa setoran tumbuh jadi Rp112jt: keduanya tepat 12,00%. Latihan: Tunjukkan keduanya juga sama bila return kedua semester sama-sama +6% meski ada setoran di tengah tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila arus eksternal diikuti perubahan return antar-subperiode.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2 dan Bab 3; dilanjutkan arah perbedaan di Subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap menghitung dua rumus panjang saat tidak ada setoran/penarikan.</p>
  </details>

  <details>
  <summary><h3>B. Menafsirkan MWRR &lt; TWRR dan MWRR &gt; TWRR</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan selisih <code>MWRR - TWRR</code> sebagai indikator keberhasilan <em>timing</em> investor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan apakah investor menambah dana tepat sebelum pasar naik atau sebelum pasar turun.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>behavior gap</em> (<code>MWRR - TWRR</code>). Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Timing Gap} = MWRR - TWRR$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih <code>MWRR - TWRR</code>; positif berarti <em>timing</em> baik, negatif berarti <em>timing</em> buruk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada kasus Bab 2–3, $MWRR = 0\%$ dan $TWRR = 9{,}09\% \implies \text{Gap} = -9{,}09\%$ (investor terlalu besar masuk sebelum penurunan). Latihan: Buat satu contoh sederhana saat $MWRR \gt TWRR$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menafsirkan niat psikologis investor di luar bukti angka.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi makna praktis pada perbedaan dua ukuran.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap angka terbesar di antara MWRR dan TWRR adalah yang 'paling benar'.</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan metrik untuk dua audiens berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan standar kapan memakai TWRR (manajer/benchmark) dan MWRR (tujuan keuangan pribadi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membenarkan pemilihan metrik pada laporan reksa dana vs laporan penasihat kekayaan.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks audiens: Manajer Dana $\rightarrow$ TWRR; Investor Individu $\rightarrow$ MWRR (+ TWRR). Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; panduan komunikasi kinerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sesuaikan metrik utama dengan pihak yang bertanggung jawab atas keputusan arus kas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Perbandingan dua manajer saham wajib memakai TWRR agar adil terhadap arus masuk nasabah. Latihan: Tentukan metrik untuk menilai keberhasilan tabungan pendidikan anak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar hukum OJK secara terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 4.B; diuji pada tabel kasus di Subbab 4.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan MWRR satu dana terhadap TWRR indeks IHSG.</p>
  </details>

  <details>
  <summary><h3>D. Tabel pembanding berdampingan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan input saldo, arus kas, MWRR, TWRR, dan <em>gap</em> dalam satu tabel ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca selisih kinerja secara sekilas dari satu tampilan.</p>
  <h4>Poin bahasan</h4>
  <p>Format 5 kolom untuk laporan evaluasi tahunan. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua return dinyatakan dalam satuan persen efektif per tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua metrik dari sumber data tanggal dan saldo yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris ringkasan mencatat TWRR +9,09%, MWRR 0,00%, Gap -9,09%. Latihan: Susun tabel serupa untuk data penarikan dana sebelum pasar naik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas visualisasi grafik kinerja.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan dasar; disempurnakan dengan cek konsistensi di Subbab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai periode tanggal berbeda untuk menghitung MWRR dan TWRR.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat mendeteksi efek timing</h3></summary>
  <p><strong>Catatan:</strong> Melatih intuisi menebak tanda <code>MWRR - TWRR</code> tanpa menghitung eksak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi apakah MWRR lebih tinggi atau lebih rendah dari TWRR hanya dari arah pasar dan tanggal setoran.</p>
  <h4>Poin bahasan</h4>
  <p>Uji arah cepat untuk 3 skenario arus kas. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setoran sebelum rally $\implies MWRR \gt TWRR$; penarikan sebelum rally $\implies MWRR \lt TWRR$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi sub-periode ber-return tertinggi lalu cek apakah modal yang bekerja di situ lebih besar atau lebih kecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menarik 50% dana sebelum pasar melonjak +30% membuat MWRR jatuh di bawah TWRR. Latihan: Prediksi tanda gap jika investor menyetor saat harga turun di semester 1 lalu naik tajam di semester 2.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya menentukan tanda, bukan besar angka.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; mengarah ke return portofolio multi-aset Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penarikan dana selalu menurunkan TWRR.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Hasil portofolio sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung return gabungan portofolio multi-aset sebagai rata-rata tertimbang bobot modal awal, serta mencatat efek <em>rebalancing</em>.</p>

  <details>
  <summary><h3>A. Bobot awal dan return portofolio 2–3 aset</h3></summary>
  <p><strong>Catatan:</strong> Menghitung return total portofolio dari bobot nilai pasar awal tiap aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan jumlah bobot $\sum w_k = 1$ lalu menghitung $r_p = \sum w_k r_k$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi bobot $w_k = V_{k,0} / \sum V_{j,0}$; rumus linear return portofolio. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_p = \sum_{k=1}^{m} w_k r_k$, dengan $\sum_{k=1}^{m} w_k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bobot awal masing-masing aset, kalikan dengan return periodenya, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio 60% saham (+15%) dan 40% obligasi (+5%) memberi $r_p = 0{,}6(15\%) + 0{,}4(5\%) = 11{,}0\%$. Latihan: Hitung $r_p$ bila bobot berubah 40% saham / 60% obligasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas variansi dan korelasi portofolio (milik Buku 21).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas return satu aset Bab 1 ke multi-aset; diikuti pergeseran bobot di Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan return semua aset tanpa pembobotan nilai rupiahnya.</p>
  </details>

  <details>
  <summary><h3>B. Pergeseran bobot alami (drift)</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana aset yang tumbuh lebih cepat otomatis memperbesar porsi portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bobot akhir $w_{k,1}$ sesudah satu periode tanpa transaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $w_{k,1} = w_{k,0}(1+r_k)/(1+r_p)$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum w_{k,1} = 1$ selalu terjaga secara otomatis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan nilai awal tiap aset dengan $(1+r_k)$ lalu bagi oleh nilai total akhir portofolio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dari Subbab 5.A (Rp100jt $\to$ Rp111jt), saham naik Rp60jt $\to$ Rp69jt sehingga bobot barunya $69/111 = 62{,}16\%$. Latihan: Hitung bobot akhir obligasi dan pastikan jumlahnya 100%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya transaksi <em>rebalancing</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan dinamika dua periode; diterapkan di Subbab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kembali bobot awal 60/40 pada tahun kedua tanpa <em>rebalancing</em>.</p>
  </details>

  <details>
  <summary><h3>C. Return portofolio dua periode dengan dan tanpa rebalancing</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil portofolio yang dibiarkan mengalir vs dikembalikan ke bobot target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung return dua periode untuk kedua strategi tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Strategi <em>buy-and-hold</em> vs <em>rebalancing</em> tahunan. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <em>rebalancing</em>, return periode ke-2 kembali memakai $w_0$; tanpa <em>rebalancing</em>, memakai $w_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai akhir tiap aset setelah 2 periode untuk kedua skenario lalu bandingkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila tahun ke-2 saham -10% dan obligasi +6%, tanpa <em>rebalancing</em> $r_2 = 0{,}6216(-10\%) + 0{,}3784(6\%) = -3{,}95\%$; dengan <em>rebalancing</em> $r_2 = -3{,}60\%$. Latihan: Bandingkan nilai akhir Rp100jt pada kedua strategi.</p>
  <h4>Batas Cakupan</h4>
  <p>Aspek pajak jual beli diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 5.B; ditutup latihan di Subbab 5.D–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bobot portofolio otomatis tetap konstan sepanjang tahun.</p>
  </details>

  <details>
  <summary><h3>D. Kontribusi return tiap kelas aset (atribusi dasar)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan berapa persen poin dari total $r_p$ yang disumbangkan saham vs obligasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjumlahkan kontribusi $c_k = w_k r_k$ hingga tepat sama dengan $r_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Atribusi kontribusi sederhana; pembedaan aset penyumbang terbesar vs peredam. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$c_k = w_k r_k$ dengan $\sum c_k = r_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan kolom <code>Bobot</code>, <code>Return</code>, dan <code>Kontribusi</code> sejajar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 5.A, saham menyumbang +9,0% poin dan obligasi +2,0% poin (total +11,0%). Latihan: Hitung kontribusi pada tahun ke-2 Subbab 5.C.</p>
  <h4>Batas Cakupan</h4>
  <p>Atribusi Brinson-Fachler penuh di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis benchmark Bab 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan kontribusi yang tidak berjumlah sama dengan return total portofolio.</p>
  </details>

  <details>
  <summary><h3>E. Latihan portofolio 3 aset</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan bobot, return, drift, dan kontribusi pada campuran saham, obligasi, dan kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan satu siklus 1 tahun penuh secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi tiga aset dengan bobot 50/35/15. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek $\sum w_0 = 1$, $\sum w_1 = 1$, dan $\sum c_k = r_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi ketiga jumlah tersebut sebelum menyimpulkan kinerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 50% saham (+12%), 35% obligasi (+6%), 15% kas (+3%) memberi $r_p = 8{,}55\%$. Latihan: Hitung bobot akhir ketiga aset tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung deviasi standar portofolio (milik Buku 21).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; membuka gagasan indeks pasar Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah ketiga bobot awal berjumlah tepat 100%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Gagasan indeks pasar</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan fungsi indeks pasar sebagai tolok ukur (<em>benchmark</em>) serta membedakan tiga skema pembobotan: harga, kapitalisasi pasar, dan bobot sama.</p>

  <details>
  <summary><h3>A. Fungsi indeks sebagai tolok ukur</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kinerja portofolio selalu harus dibandingkan terhadap indeks yang sebanding.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung selisih kinerja aktif (<em>excess return</em>) terhadap <em>benchmark</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>benchmark</em> relevan; return relatif <code>r_p - r_b</code>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{aktif}} = r_p - r_{\text{benchmark}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih indeks berkelas aset sama (misal IHSG/LQ45 untuk saham domestik), lalu kurangkan returnnya dari $r_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Reksa dana saham +11% vs indeks +8% menghasilkan kinerja aktif +3,0%. Latihan: Mengapa membandingkan reksa dana pasar uang ke indeks saham tidak adil?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko beta/alpha CAPM (milik Buku 21).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan portofolio Bab 5; dibandingkan jenis indeks di Subbab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim kinerja +8% 'hebat' padahal indeks acuannya naik +15%.</p>
  </details>

  <details>
  <summary><h3>B. Indeks tertimbang harga (<em>price-weighted</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kerja indeks seperti Dow Jones yang bobotnya mengikuti nominal harga per saham.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung return indeks harga dan mengenali biasnya terhadap saham berharga mahal.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus rata-rata harga; kebutuhan penyesuaian divisor saat <em>stock split</em>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_t = \dfrac{\sum P_{k,t}}{d_t}$, dengan $d_t$ divisor indeks.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan harga saham anggota dan bagi oleh divisor aktif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saham A (10.000$\to$12.000) dan B (2.000$\to$2.000) memberi return indeks harga 16,67% meski kapitalisasi B jauh lebih besar! Latihan: Apa efek <em>stock split</em> 1:2 pada saham A?</p>
  <h4>Batas Cakupan</h4>
  <p>Detail teknis perhitungan divisor bursa berada di luar buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan langsung dengan indeks kapitalisasi di Subbab 6.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perusahaan berharga saham tinggi pasti bernilai perusahaan terbesar.</p>
  </details>

  <details>
  <summary><h3>C. Indeks tertimbang nilai pasar (<em>market-cap weighted</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kerja IHSG dan S&P 500 yang menimbang setiap saham berdasarkan total kapitalisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung return indeks kapitalisasi dan melihat ketahanannya terhadap <em>stock split</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus kapitalisasi $P_k \times Q_k$; konsep <em>free-float</em>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{VW}} = \dfrac{\sum P_{k,1} Q_{k,0}}{\sum P_{k,0} Q_{k,0}} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung total nilai pasar awal dan akhir seluruh anggota, lalu hitung persentase perubahannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A (10.000×1jt$\to$12.000×1jt) dan B (2.000×10jt$\to$2.000×10jt): total naik 30M$\to$32M $\implies$ return 6,67%. Latihan: Tunjukkan <em>stock split</em> A tidak mengubah kapitalisasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan <em>rebalancing</em> kuartalan indeks BEI.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Subbab 6.B; dilengkapi <em>equal-weighted</em> di Subbab 6.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah jumlah saham tanpa menyesuaikan tanggal dasar saat menghitung return harian.</p>
  </details>

  <details>
  <summary><h3>D. Indeks bobot sama (<em>equal-weighted</em>)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali indeks yang memberi bobot seragam $1/N$ kepada seluruh anggotanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung return indeks bobot sama sebagai rata-rata aritmetika return anggota.</p>
  <h4>Poin bahasan</h4>
  <p>Bobot $1/N$; bias lebih besar ke saham berkapitalisasi kecil. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{EW}} = \frac{1}{N} \sum_{k=1}^{N} r_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung return masing-masing saham terlebih dahulu lalu rata-ratakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Subbab 6.B–C, A (+20%) dan B (0%) memberi $r_{\text{EW}} = +10{,}00\%$. Latihan: Bandingkan ketiga return indeks (16,67%, 6,67%, 10,00%).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya <em>rebalancing</em> berkala indeks bobot sama.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan tiga metode pembobotan indeks.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan harga saham mentah saat berniat menghitung indeks bobot sama.</p>
  </details>

  <details>
  <summary><h3>E. Indeks harga vs indeks total return</h3></summary>
  <p><strong>Catatan:</strong> Membedakan indeks yang mengabaikan dividen dari indeks yang menginvestasikan kembali dividen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bias perbandingan bila portofolio berdividen diuji ke <em>price index</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih <em>dividend yield</em> antara indeks harga dan <em>total return index</em>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{TR}} \approx r_{\text{harga}} + \text{Dividend Yield}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan konsistensi: portofolio total return dibandingkan ke <em>total return index</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika saham naik 8% dan dividen 3%, <em>price index</em> hanya mencatat +8% sementara <em>total return index</em> mencatat +11%. Latihan: Mengapa reksa dana saham terlihat 'mudah mengalahkan' indeks harga murni?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak dividen indeks internasional.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; membuka latihan hitung indeks di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan kinerja reksa dana total return secara tidak adil ke indeks harga saja.</p>
  </details>

  <details>
  <summary><h3>F. Perbandingan indeks lokal dan global</h3></summary>
  <p><strong>Catatan:</strong> Mengenali perbedaan mata uang dan bobot sektoral saat memakai indeks sebagai tolok ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan perbandingan return indeks asing dengan perubahan kurs.</p>
  <h4>Poin bahasan</h4>
  <p>Efek kurs pada indeks luar negeri: $(1+r_{\text{lokal}})(1+r_{\text{kurs}})-1$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{IDR}} = (1 + r_{\text{USD}})(1 + \Delta\text{USD/IDR}) - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi return indeks asing ke rupiah sebelum dibandingkan terhadap reksa dana rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks AS +10% dalam USD saat USD menguat +5% terhadap IDR memberi return rupiah $+15{,}5\%$. Latihan: Hitung jika USD melemah $-4\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi <em>hedging</em> nilai tukar derivatif.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman benchmark Bab 6.A–E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan return rupiah langsung terhadap return dolar AS.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menghitung indeks sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini mempraktikkan perhitungan numerik indeks 2–3 saham termasuk penyesuaian divisor saat terjadi pemecahan saham (<em>stock split</em>).</p>

  <details>
  <summary><h3>A. Indeks dasar 100 pada tahun acuan</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi nilai pasar menjadi angka indeks yang mudah dibaca mulai dari level 100.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung level indeks baru dari rasio total nilai pasar terhadap nilai dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>base value</em> dan <em>base index</em> = 100 (atau 1000). Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_t = \dfrac{\sum P_{k,t} Q_{k,t}}{\sum P_{k,0} Q_{k,0}} \times 100$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan tahun dasar $t=0$, tetapkan $I_0 = 100$, lalu skalakan nilai pasar tahun berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai dasar Rp30M ($I_0 = 100$); jika nilai pasar naik ke Rp36M, $I_1 = 120$. Latihan: Hitung $I_2$ bila nilai pasar turun ke Rp27M.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penggabungan beberapa bursa negara.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6; dilanjutkan penyesuaian divisor di Subbab 7.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap level indeks 120 ke 108 adalah turun 12% (padahal turun $12/120 = 10\%$).</p>
  </details>

  <details>
  <summary><h3>B. Penyesuaian divisor akibat stock split</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar indeks tertimbang harga tidak anjlok secara artifisial setelah <em>stock split</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung divisor baru $d_{\text{baru}}$ tepat pada hari pemecahan saham.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat kontinuitas: $I_{\text{sebelum split}} = I_{\text{sesudah split}}$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$d_{\text{baru}} = \dfrac{\sum P_{\text{sesudah split}}}{I_{\text{sebelum split}}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung level indeks sebelum split, turunkan harga saham yang di-split, lalu cari divisor baru.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua saham harga 10.000 dan 2.000 ($d=2, I=6.000$). Jika saham 10.000 split 1:2 menjadi 5.000, maka $d_{\text{baru}} = (5.000 + 2.000)/6.000 = 1{,}1667$. Latihan: Hitung divisor baru bila split 1:5.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>rights issue</em> atau <em>spin-off</em> kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan Subbab 6.B secara eksak.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan divisor tetap 2 sehingga indeks tampak jatuh drastis padahal tidak ada kerugian ekonomi.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung return dari deret level indeks</h3></summary>
  <p><strong>Catatan:</strong> Mengubah tabel level indeks harian/tahunan menjadi persentase return periode.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung return sub-periode dan kumulatif dari level indeks.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $r_t = I_t / I_{t-1} - 1$; kesamaan hasil tautan dengan $I_T/I_0 - 1$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\prod (1+r_t) = I_T / I_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi level akhir dengan level awal lalu kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks bergerak $100 \to 120 \to 108$: $r_1 = +20\%$, $r_2 = -10\%$, kumulatif $= 108/100 - 1 = +8\%$. Latihan: Hitung CAGR 2 tahunnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian kurs mata uang.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan indeks ke TWRR Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung selisih poin indeks (<code>108 - 100 = 8</code>) sebagai persentase pada periode mulai selain 100.</p>
  </details>

  <details>
  <summary><h3>D. Membandingkan tiga indeks dari satu paket data</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan return harga, kapitalisasi, dan bobot sama berdampingan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ketiga metode menghasilkan angka berbeda untuk pasar yang sama.</p>
  <h4>Poin bahasan</h4>
  <p>Sensitivitas terhadap saham berharga tinggi, berkapitalisasi besar, dan berkapitalisasi kecil. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel 3 kolom return indeks dari data identik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiap indeks terpisah, cek tidak ada salah satuan lembar vs rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Bab 6, return berkisar 6,67% (cap-weighted) hingga 16,67% (price-weighted). Latihan: Buat data 3 saham di mana <em>equal-weighted</em> paling tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan rekomendasi investasi ETF tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 7.A–C; ditutup latihan di Subbab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur jumlah lembar saham dalam satuan lot vs lembar tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Latihan mini konstruksi indeks 3 saham</h3></summary>
  <p><strong>Catatan:</strong> Menyusun level indeks 2 tahun beserta penyesuaian divisor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun satu tabel indeks utuh dari nol.</p>
  <h4>Poin bahasan</h4>
  <p>Data 3 saham, 2 periode, 1 peristiwa <em>stock split</em>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan kontinuitas indeks tepat di hari split.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai dasar, tetapkan 100, sesuaikan divisor jika perlu, lalu hitung return.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga saham berkapitalisasi 10M, 20M, 30M naik menjadi 12M, 22M, 33M $\implies I_1 = 67/60 \times 100 = 111{,}67$. Latihan: Tambahkan 1 peristiwa split dan hitung indeks harga barunya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>capping</em> bobot indeks.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; membuka return nominal vs riil di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan rasio nilai pasar dengan level dasar 100.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Hasil nominal dan hasil real</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan return nominal tertulis dari return riil (daya beli sesudah inflasi) memakai persamaan Fisher eksak.</p>

  <details>
  <summary><h3>A. Rumus Fisher untuk return riil</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi return investasi oleh inflasi periode yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung return riil eksak dan menghindari aproksimasi kasar.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $(1+r_{\text{nom}}) = (1+r_{\text{riil}})(1+\pi)$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{riil}} = \dfrac{1 + r_{\text{nom}}}{1 + \pi} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagilah faktor pertumbuhan nominal oleh faktor inflasi lalu kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Return nominal 11% pada inflasi 4% memberi $r_{\text{riil}} = 1{,}11/1{,}04 - 1 = 6{,}73\%$. Latihan: Hitung return riil bila nominal 6% dan inflasi 7%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan keranjang IHK BPS secara rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pengukuran return Bab 2–3; dipakai lagi di Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan return riil positif saat return nominal lebih kecil dari inflasi.</p>
  </details>

  <details>
  <summary><h3>B. Aproksimasi vs eksak saat inflasi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengamati melebarnya galat rumus <code>r_nom - pi</code> ketika inflasi mencapai dua digit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih rumus eksak bila inflasi di atas 5%.</p>
  <h4>Poin bahasan</h4>
  <p>Galat aproksimasi sebesar $-\pi \cdot r_{\text{riil}}$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih $= (r_{\text{nom}} - \pi) - r_{\text{riil}} = \pi \cdot r_{\text{riil}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keduanya pada inflasi 2% dan 20% untuk membandingkan galatnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada nominal 30% dan inflasi 20%, aproksimasi memberi 10,00%, sedangkan eksak hanya $1{,}3/1{,}2 - 1 = 8{,}33\%$. Latihan: Hitung galatnya bila inflasi 10% dan nominal 21%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mata uang hiperinflasi ekstrem.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Subbab 8.A; dilanjutkan pajak di Subbab 8.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Tetap memakai pengurangan sederhana ketika inflasi sudah dua digit.</p>
  </details>

  <details>
  <summary><h3>C. Return sesudah pajak dan sesudah inflasi</h3></summary>
  <p><strong>Catatan:</strong> Mengukur daya beli akhir bersih setelah dikurangi pajak bunga/dividen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $r_{\text{nom, net}} = r_{\text{nom}}(1-T)$ lalu menyesuaikannya dengan inflasi.</p>
  <h4>Poin bahasan</h4>
  <p>Pajak dikenakan pada return <strong>nominal</strong>, bukan return riil. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{riil, net}} = \dfrac{1 + r_{\text{nom}}(1 - T)}{1 + \pi} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Potong pajak dari return nominal terlebih dahulu, baru dibagi $(1+\pi)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Deposito 8%, pajak bunga 20% $\implies$ bersih nominal 6,4%. Dengan inflasi 4%, $r_{\text{riil, net}} = 1{,}064/1{,}04 - 1 = 2{,}31\%$. Latihan: Hitung bila inflasi 6%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlakuan pajak capital gain final saham dibahas singkat.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi gambaran realistis daya beli investor.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi inflasi terlebih dahulu baru memotong pajak dari sisanya.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung daya beli akhir multi-tahun</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan erosi nilai uang riil dalam horizon 5–10 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung nilai akhir portofolio dalam rupiah hari ini.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi $FV_{\text{riil}} = FV_{\text{nom}} / (1+\pi)^n$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$FV_{\text{riil}} = PV_0 (1 + r_{\text{riil}})^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi saldo nominal akhir dengan $(1+\pi)^n$ untuk melihat daya beli setara hari ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uang Rp100jt yang tumbuh menjadi Rp168,5jt dalam 5 tahun (nom 11%/thn) pada inflasi 4% hanya berdaya beli Rp138,5jt hari ini. Latihan: Hitung untuk 10 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko ketidakpastian inflasi masa depan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup aspek angka Bab 8; diikuti latihan di Subbab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Merencanakan dana pensiun hanya dengan angka nominal tanpa memotong inflasi.</p>
  </details>

  <details>
  <summary><h3>E. Latihan daya beli tabungan</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah imbal hasil deposito benar-benar meningkatkan daya beli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan surplus atau defisit daya beli dari tabel 3 tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan return nominal bersih pajak terhadap inflasi tahunan. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Surplus daya beli terjadi jika dan hanya jika $r_{\text{riil, net}} \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <code>r_riil, net</code> per tahun lalu tautkan secara geometrik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika tahun 1–3 inflasi 3%, 4%, 5% dan deposito bersih 4,8%/thn, tautkan ketiganya untuk melihat hasil bersih. Latihan: Tentukan rata-rata geometrik daya beli 3 tahun tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rekomendasi instrumen tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; mengarah ke tabel perbandingan ukuran Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan selisih daya beli tiga tahun tanpa menautkan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel perbandingan ukuran hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun format tabel terpadu yang menampilkan HPR, MWRR, TWRR, return indeks, dan return riil dalam satu lembar evaluasi.</p>

  <details>
  <summary><h3>A. Kolom wajib tabel evaluasi kinerja</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur kolom agar seluruh ukuran hasil terhubung ke data sumber yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel standar dari tanggal, saldo pra/pasca-arus, hingga return sub-periode.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: <code>Tanggal</code>, <code>Saldo Pra-Arus</code>, <code>Arus Eksternal</code>, <code>Saldo Pasca-Arus</code>, <code>r_j</code>, <code>Faktor Kumulatif</code>. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek baris: <code>Pasca = Pra + Arus</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan format persen 2 desimal dan pisahkan blok asumsi inflasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris $t=0{,}5$ menampilkan <code>Pra 120</code>, <code>Arus +100</code>, <code>Pasca 220</code>, <code>r_1 = +20,00%</code>. Latihan: Rancang tabel untuk 4 tanggal transaksi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ekspor PDF otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan tabel Bab 2–8; diisi penuh pada Subbab 9.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom <code>Saldo Pra-Arus</code> sehingga TWRR tidak bisa dihitung ulang.</p>
  </details>

  <details>
  <summary><h3>B. Menampilkan MWRR, TWRR, dan return riil sejajar</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perbandingan seluruh metrik dalam blok ringkasan bawah tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca sekaligus kinerja manajer (TWRR), pengalaman investor (MWRR), dan daya beli (Riil).</p>
  <h4>Poin bahasan</h4>
  <p>Blok ringkasan 5 metrik: TWRR, MWRR, Gap, Benchmark, dan TWRR Riil. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TWRR_{\text{riil}} = (1 + TWRR)/(1 + \pi) - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tarik seluruh angka ringkasan langsung dari kolom tabel utama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: TWRR +9,09%, MWRR 0,00%, Gap -9,09%, IHSG +6,00%, TWRR Riil +4,89% (inflasi 4%). Latihan: Tambahkan baris <code>Excess Return vs IHSG</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan rasio Sharpe (dibahas Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 9.A; diaudit di Subbab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangi inflasi dari return nominal sebelum menyetahunkannya.</p>
  </details>

  <details>
  <summary><h3>C. Kontrol integritas tabel kinerja</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa konsistensi saldo dan tautan geometrik di seluruh baris tabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap kesalahan entri arus kas dalam satu menit.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga cek: (1) <code>Pra + Arus = Pasca</code>; (2) <code>Laba = Akhir - Awal - Total Arus</code>; (3) <code>Faktor akhir - 1 = TWRR</code>. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua ketiga cek wajib bernilai benar tanpa selisih.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tiap cek secara berurutan sebelum merilis laporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Bab 2–3, <code>Laba = 200 - 100 - 100 = 0</code>, <code>Faktor = 1,2 × 0,9091 = 1,0909</code>. Latihan: Cari satu baris salah pada tabel latihan.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti audit akuntansi eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan angka sebelum dibahas ke publik.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek tanda penarikan dana di kolom <code>Arus Eksternal</code>.</p>
  </details>

  <details>
  <summary><h3>D. Menambahkan baris pembanding inflasi dan benchmark</h3></summary>
  <p><strong>Catatan:</strong> Mengubah return absolut menjadi informasi relatif terhadap inflasi dan pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai apakah portofolio benar-benar memberi nilai tambah.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom <em>excess return</em> nominal dan <em>real return</em>. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Excess} = TWRR - r_{\text{benchmark}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan nama resmi indeks acuan beserta periode waktunya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio +11% vs benchmark +8% vs inflasi +4% $\implies$ mengalahkan pasar 3% dan mengalahkan inflasi 6,73% riil. Latihan: Tulis tafsir jika portofolio +5%, benchmark +8%, inflasi 4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penyesuaian risiko benchmark.</p>
  <h4>Keterkaitan</h4>
  <p>Meningkatkan keterbacaan tabel Subbab 9.A–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan portofolio tahunan terhadap benchmark 6 bulanan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun tabel kinerja 1 tahun penuh</h3></summary>
  <p><strong>Catatan:</strong> Merakit seluruh 5 metrik dari data 4 triwulan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan satu tabel lengkap tanpa kesalahan tautan.</p>
  <h4>Poin bahasan</h4>
  <p>Data 4 triwulan dengan 1 setoran dan 1 penarikan. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek seluruh 3 kontrol integritas Subbab 9.C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung sub-periode satu per satu, tautkan ke TWRR, hitung Dietz MWRR, dan koreksi inflasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Empat triwulan +4%, -2%, +5%, +3% menghasilkan TWRR $+10{,}23\%$. Latihan: Tambahkan setoran Q2 dan penarikan Q3 lalu hitung MWRR-nya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perhitungan harian 252 hari bursa.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; membuka hubungan hasil dan risiko Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan return 4 triwulan menjadi $4 - 2 + 5 + 3 = 10\%$ tanpa perkalian.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Hasil dan risiko</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan hubungan dasar antara return dan risiko volatilitas serta pengantar rasio <em>risk-adjusted return</em> (Sharpe Ratio sederhana).</p>

  <details>
  <summary><h3>A. Volatilitas sebagai pengukur naik-turun return</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa dua dana ber-return rata-rata sama tidak selalu sama nyamannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaknai deviasi standar return sebagai sebaran hasil di sekitar rata-rata.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep volatilitas $\sigma$; pengantar <em>drawdown</em> maksimum. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semakin besar $\sigma$, semakin lebar rentang ketidakpastian hasil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu baca return berdampingan dengan volatilitas atau <em>drawdown</em> terburuknya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dana A (+10%, +10%, +10%) dan Dana B (+30%, -10%, +10%) punya rata-rata aritmetika sama (10%), tetapi B memiliki $\sigma$ tinggi dan $R_G$ lebih rendah (8,77%). Latihan: Mana yang lebih unggul secara geometrik?</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi kovarian/korelasi statistik rinci berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 1.B; pengantar sebelum portofolio Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai dana hanya dari angka return tanpa melihat gejolak penurunannya.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan maksimum (Maximum Drawdown)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kerugian terbesar dari puncak ke lembah sebelum pulih kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>max drawdown</em> dari deret level nilai portofolio.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>peak-to-trough decline</em>; persentase kenaikan yang dibutuhkan untuk pulih. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MDD = \dfrac{\text{Lembah} - \text{Puncak}}{\text{Puncak}}$; pemulihan butuh $\dfrac{1}{1 - |MDD|} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lacak puncak tertinggi berjalan, hitung persen jatuh ke titik rendah berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Turun dari Rp100jt ke Rp60jt adalah MDD $-40\%$; untuk kembali ke Rp100jt butuh kenaikan $+66{,}67\%$! Latihan: Berapa persen naik yang dibutuhkan untuk pulih dari MDD $-20\%$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi <em>Value at Risk</em> (VaR).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi ukuran risiko intuitif bagi investor ritel.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira jatuh 40% cukup dibalas naik 40% untuk kembali impas.</p>
  </details>

  <details>
  <summary><h3>C. Pengantar Rasio Sharpe</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kelebihan return di atas bunga bebas risiko per satu unit volatilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung <em>Sharpe Ratio</em> sederhana untuk membandingkan dua reksa dana.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $S = (r_p - r_f) / \sigma_p$; tafsir nilai positif lebih tinggi lebih efisien. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$S = \dfrac{r_p - r_f}{\sigma_p}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kurangkan return bebas risiko $r_f$ dari return portofolio, lalu bagi oleh deviasi standar $\sigma_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $r_f = 5\%$, Dana X ($r=13\%, \sigma=8\%$) punya $S = 1{,}00$, sedangkan Dana Y ($r=15\%, \sigma=15\%$) hanya $S = 0{,}67$. Latihan: Hitung $S$ bila $r_p = 4\%$ dan $r_f = 5\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan <em>Capital Allocation Line</em> penuh adalah milik Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke Teori Portofolio Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $r_p$ langsung oleh $\sigma_p$ tanpa mengurangkan $r_f$.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan trade-off hasil dan risiko</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tidak ada return tinggi bebas risiko yang bertahan lama di pasar efisien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua dana menggunakan pasangan $(r_p, \sigma_p)$ dan Sharpe.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep kompensasi risiko (<em>risk premium</em> = $r_p - r_f$). Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Premi risiko positif menuntut kesediaan menanggung fluktuasi $\sigma_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Waspadai produk yang menjanjikan return sangat tinggi dengan klaim volatilitas nol.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dana X lebih efisien secara risiko dibanding Dana Y meskipun return mentahnya 2% lebih rendah. Latihan: Tulis 2 kalimat menjelaskan mengapa <em>risk-adjusted return</em> lebih adil.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas manipulasi likuiditas aset tidak tercatat.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 10; ditutup latihan Subbab 10.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap volatilitas negatif pasti buruk tanpa menghitung rasio terhadap $r_p$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan dua reksa dana</h3></summary>
  <p><strong>Catatan:</strong> Menilai dua produk menggunakan return, MDD, dan Sharpe Ratio sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun rekomendasi objektif berdasarkan profil risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel 4 kolom: <code>Produk</code>, <code>Return</code>, <code>MDD</code>, <code>Sharpe</code>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek semua satuan sudah tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung premi risiko dan rasio Sharpe masing-masing lalu tarik kesimpulan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dana Pasar Uang ($6\%, \sigma=0{,}5\%$) vs Dana Campuran ($11\%, \sigma=6\%$) pada $r_f = 5\%$: Sharpe 2,00 vs 1,00. Latihan: Jelaskan mengapa investor jangka panjang tetap dapat memilih Dana Campuran.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penasihatan investasi pribadi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; masuk ke katalog kesalahan umum Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan Sharpe bulanan satu produk terhadap Sharpe tahunan produk lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum pengukuran hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan lima jebakan paling sering dalam pelaporan kinerja investasi beserta cara mendeteksinya.</p>

  <details>
  <summary><h3>A. Menjumlahkan return sub-periode secara langsung</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kesalahan <code>r_1 + r_2</code> alih-alih tautan geometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan selisih galat saat return sub-periode besar.</p>
  <h4>Poin bahasan</h4>
  <p>Galat penjumlahan = suku silang $r_1 \cdot r_2$. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$(1+r_1)(1+r_2) - 1 = r_1 + r_2 + r_1 r_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu gunakan perkalian faktor $(1+r_j)$ ketika menggabungkan sub-periode.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada +20% dan +20%, penjumlahan memberi 40%, sedangkan geometrik benar adalah <strong>44%</strong>. Latihan: Hitung suku silang untuk -10% dan +10%.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjumlahan hanya berlaku untuk <em>log return</em> kontinu.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang prinsip Bab 3.B secara diagnostik.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengklaim dua tahun +20% menghasilkan return 40%.</p>
  </details>

  <details>
  <summary><h3>B. Menyamakan setoran baru sebagai keuntungan</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap pelaporan pertumbuhan AUM seolah-olah pertumbuhan investasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan arus masuk dana baru dari imbal hasil aset.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan <code>Pertumbuhan Saldo</code> vs <code>Return Investasi</code>. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta B = I + \sum C_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah kenaikan saldo sudah bersih dari setoran eksternal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saldo naik Rp100jt $\to$ Rp150jt dengan setoran Rp40jt berarti keuntungan riil hanya Rp10jt (+10% bila di awal). Latihan: Identifikasi manipulasi jika laporan hanya menyebut 'dana berkembang 50%'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aturan hukum pemasaran OJK.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari salah baca laporan kinerja.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi laba oleh saldo akhir alih-alih saldo awal tertimbang waktu.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan benchmark yang tidak sepadan</h3></summary>
  <p><strong>Catatan:</strong> Mencegah perbandingan portofolio berisiko tinggi terhadap tolok ukur terlalu mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi <em>benchmark mismatch</em> (misal saham vs deposito, total return vs harga).</p>
  <h4>Poin bahasan</h4>
  <p>Tiga kecocokan: kelas aset, mata uang, dan perlakuan dividen. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tolok ukur sah harus mencerminkan risiko dan semesta aset yang serupa.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah indeks acuan sudah memasukkan dividen (<em>total return</em>).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengukur dana saham Indonesia dalam rupiah terhadap deposito dolar AS menyesatkan karena mencampur risiko kurs. Latihan: Tentukan benchmark tepat untuk reksa dana obligasi pemerintah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas strategi <em>factor tilting</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 6.A & 6.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih indeks yang paling lemah agar kinerja tampak unggul.</p>
  </details>

  <details>
  <summary><h3>D. Menyetahunkan kinerja periode terlalu singkat</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap bias menyesatkan saat return 1 bulan (+5%) diproyeksikan menjadi tahunan (+79,6%).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya mengekstrapolasi volatilitas jangka pendek.</p>
  <h4>Poin bahasan</h4>
  <p>Larangan praktik GIPS untuk <em>annualizing</em> di bawah 1 tahun. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$(1{,}05)^{12} - 1 = 79{,}59\%$ (tidak realistis sebagai proyeksi!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Laporkan kinerja di bawah 1 tahun sebagai return kumulatif periode itu saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu minggu bursa naik +3% tidak berarti tahun itu akan naik +365%. Latihan: Tulis cara pelaporan benar untuk kinerja 3 bulan +4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian berlaku untuk instrumen pasar uang berbunga tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan catatan Bab 3.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempromosikan imbal hasil 1 bulan yang disetahunkan sebagai 'rata-rata tahunan'.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit laporan kinerja</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pencegahan Bab 11.A–D ke dalam 5 langkah pemeriksaan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa kredibilitas satu brosur reksa dana dalam dua menit.</p>
  <h4>Poin bahasan</h4>
  <p>Lima poin: (1) TWRR vs MWRR jelas, (2) tautan geometrik, (3) bersih dari setoran, (4) benchmark sepadan, (5) tidak disetahunkan $\lt 1$ thn. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kredibilitas = jumlah poin terpenuhi dari 5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang tiap syarat saat membaca <em>fund fact sheet</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Laporan yang lolos 5/5 poin layak dipakai sebagai dasar evaluasi objektif. Latihan: Audit satu ringkasan kinerja contoh di Bab 18.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan nasihat hukum atau perpajakan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; membuka bank latihan Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat angka return paling besar di halaman depan brosur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan ukuran berbobot uang</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi bank latihan terhitung untuk MWRR eksak dan aproksimasi Dietz dengan berbagai pola setoran dan penarikan.</p>

  <details>
  <summary><h3>A. Soal MWRR dengan satu setoran tengah tahun</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan perhitungan MWRR eksak maupun Dietz pada satu arus eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan persamaan nilai kuadratik dalam $x = (1+i)^{0{,}5}$.</p>
  <h4>Poin bahasan</h4>
  <p>Dua soal variasi setoran di $t=0{,}5$ dengan saldo akhir untung dan rugi. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$A x^2 + C x - B = 0$, lalu $i = x^2 - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan untuk $x \gt 0$ lalu kuadratkan dan kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A=100, C=+50 (t=0{,}5), B=170$: Dietz memberi $20/125 = 16{,}00\%$; eksak memberi $16{,}12\%$. Latihan: Ulangi jika $B=140$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup arus harian tak beraturan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2; kesulitan naik di Subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengkuadratkan $x$ kembali menjadi $(1+i)$.</p>
  </details>

  <details>
  <summary><h3>B. Soal MWRR dengan dua arus berlawanan</h3></summary>
  <p><strong>Catatan:</strong> Melatih ketepatan tanda positif (setoran) dan negatif (penarikan) di rumus Dietz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total bunga dan modal tertimbang waktu secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi setoran kuartal 1 dan penarikan kuartal 3. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$i \approx (B - A - C_1 - C_2)/(A + C_1(1-t_1) + C_2(1-t_2))$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa tanda tiap arus di pembilang dan penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $A=200, C_1=+60 (t=0{,}25), C_2=-40 (t=0{,}75), B=240$: $I=20$, penyebut $= 200+45-10 = 235 \implies 8{,}51\%$. Latihan: Geser penarikan ke $t=0{,}25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode <em>Modified Dietz</em> harian otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Subbab 12.A; ke verifikasi di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan penarikan sebagai positif di penyebut.</p>
  </details>

  <details>
  <summary><h3>C. Soal cek galat Dietz terhadap solusi eksak</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kapan pendekatan Dietz sudah cukup akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi residu persamaan eksak memakai nilai Dietz.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan galat pada return 5% vs return 35%. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Residu $= A(1+i) + \sum C_k(1+i)^{1-t_k} - B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung residu persen terhadap $B$ untuk menilai perlu tidaknya iterasi tambahan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 12.B ($8{,}51\%$), galat Dietz di bawah $0{,}05\%$ (sangat akurat). Latihan: Hitung residu bila $B=290$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma solver.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 12.A–B; kunci penuh di Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan Dietz tanpa cek saat $B$ melonjak sangat ekstrem.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci terhitung MWRR</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan verifikasi baris demi baris untuk latihan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak sumber perbedaan angka di pembilang atau penyebut.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci lengkap toleransi $\pm 0{,}05\%$. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek ulang $I = B - A - \sum C_k$ di setiap jawaban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $I$ dan nilai penyebut terlebih dahulu sebelum rasio akhirnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Latihan Subbab 12.A ($B=140$): $I = -10$, penyebut $= 125 \implies MWRR \approx -8{,}00\%$. Latihan: Cek ulang terhadap solusi eksak.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi Bab 12; dievaluasi di Subbab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melihat hasil akhir tanpa mengecek bobot waktu $(1-t_k)$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan penguasaan MWRR</h3></summary>
  <p><strong>Catatan:</strong> Merekam ketepatan hitungan sebelum berpindah ke bank latihan TWRR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada lagi salah tanda setoran/penarikan.</p>
  <h4>Poin bahasan</h4>
  <p>Target ketuntasan: $\ge 80\%$ benar. Sumber: [S1] Broverman (2017) §5.2.1; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi soal yang keliru tanda sebelum lanjut ke Bab 13.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika selalu tertukar $t_k$ vs $1-t_k$, ulangi Subbab 2.B. Latihan: Tulis satu contoh sendiri dan selesaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sistem penilaian otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12; membuka latihan TWRR Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati verifikasi tanda penarikan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan ukuran berbobot waktu</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan perhitungan TWRR multi-subperiode, penyetahunan CAGR, dan konversi NAB/UP reksa dana.</p>

  <details>
  <summary><h3>A. Soal TWRR 2 dan 3 sub-periode</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemecahan periode dan tautan geometrik tanpa salah pakai saldo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung TWRR dari tabel saldo pra/pasca-arus.</p>
  <h4>Poin bahasan</h4>
  <p>Dua soal dengan 2 dan 3 sub-periode. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TWRR = \prod (B_j^- / B_{j-1}^+) - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek setiap rasio menggunakan saldo pra-arus di pembilang dan pasca-arus sebelumnya di penyebut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $(110/100) \times (180/160) \times (200/200) - 1 = 1{,}10 \times 1{,}125 - 1 = 23{,}75\%$. Latihan: Ulangi jika akhir 190jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas dividen terpisah di luar saldo.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.A–B; dilanjutkan ke CAGR di Subbab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan saldo pasca-arus pada pembilang.</p>
  </details>

  <details>
  <summary><h3>B. Soal menyetahunkan TWRR multi-tahun</h3></summary>
  <p><strong>Catatan:</strong> Menguasai konversi return kumulatif 2–5 tahun ke laju tahunan efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung CAGR dari tautan beberapa tahun berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal variasi 2, 3, dan 5 tahun. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CAGR = (\prod (1+r_t))^{1/n} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan return sudah ditautkan dulu baru diakarpangkatkan $1/n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga tahun +15%, -10%, +20% memberi faktor $1{,}242 \implies CAGR = 1{,}242^{1/3} - 1 = 7{,}49\%$. Latihan: Hitung CAGR untuk 2 tahun +25% dan -20%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menyetahunkan data di bawah 1 tahun.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.C; dilanjutkan NAB/UP di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil rata-rata aritmetika tiga tahun sebagai CAGR.</p>
  </details>

  <details>
  <summary><h3>C. Soal TWRR berbasis NAB/UP reksa dana</h3></summary>
  <p><strong>Catatan:</strong> Menghitung return dan jumlah unit dari data transaksi nasabah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melacak unit yang dibeli saat setoran dan memastikan TWRR tetap murni dari rasio NAB.</p>
  <h4>Poin bahasan</h4>
  <p>Unit baru = Setoran / NAB saat transaksi. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TWRR = NAB_{\text{akhir}} / NAB_{\text{awal}} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan hitungan jumlah unit (untuk saldo rupiah) dari hitungan rasio NAB (untuk TWRR).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: NAB 1.000 $\to$ 1.200 (+20%); berapa pun unit dibeli pada harga 1.100, TWRR tetap tepat 20,00%. Latihan: Hitung saldo rupiah nasabah yang membeli 10.000 unit awal dan 5.000 unit di harga 1.100.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya pembelian (<em>subscription fee</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.E; kunci dibahas pada Subbab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi saldo akhir rupiah nasabah dengan saldo awal untuk mencari TWRR.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci terhitung TWRR</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi langkah rasio sub-periode dan perkalian kumulatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek setiap faktor $(1+r_j)$ secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci lengkap toleransi $\pm 0{,}01\%$. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek ulang $TWRR \gt -100\%$ dan perbandingkan dengan $R_A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan tiap faktor $(1+r_j)$ sebelum dikalikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Latihan Subbab 13.B (+25%, -20%): $1{,}25 \times 0{,}80 = 1{,}00 \implies CAGR = 0{,}00\%$ (tepat!). Latihan: Verifikasi soal Subbab 13.A.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup validasi Bab 13; dievaluasi di Subbab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangkan angka $1$ di akhir perkalian faktor.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan MWRR–TWRR latihan</h3></summary>
  <p><strong>Catatan:</strong> Menutup blok latihan dengan membandingkan hasil Bab 12 dan Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa kedua hasil bisa jauh berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Cek konsistensi arah timing gap. Sumber: [S1] Broverman (2017) §5.2.2; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan langsung apakah arah <em>gap</em> sesuai intuisi Bab 4.E.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila dana makin besar di periode rugi, verifikasi bahwa hasil MWRR benar-benar di bawah TWRR. Latihan: Tulis simpulan 2 kalimat perbedaan hasil kedua bab.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup ujian daring.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; membuka soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur hasil latihan dua soal yang arus eksternalnya berbeda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita menilai kinerja dana</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skenario nyata investor dan manajer reksa dana menjadi evaluasi objektif menggunakan TWRR, MWRR, benchmark, dan inflasi.</p>

  <details>
  <summary><h3>A. Membaca riwayat transaksi akun investor</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak tanggal setor, tarik, dan valuasi dari paragraf cerita.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel <code>Pra / Arus / Pasca</code> bersih dari cerita.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi tanggal asal, transaksi, dan nilai akhir. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek <code>Pasca = Pra + Arus</code> di tiap baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan seluruh peristiwa kronologis dari awal hingga akhir tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rina memulai tahun dengan Rp50jt, pada bulan ke-6 (saldo Rp56jt) ia menyetor Rp44jt, dan akhir tahun saldonya Rp95jt. Latihan: Susun tabel 3 baris akun Rina.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti potong pajak.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 1.D & Bab 9.A; dihitung di Subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewatkan angka saldo sebelum setoran Rp56jt.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung TWRR, MWRR, dan gap akun cerita</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan metrik kinerja untuk akun Rina Subbab 14.A.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh TWRR, MWRR, dan selisih <em>timing</em> secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan penuh satu kasus utuh. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sub-periode 1: $56/50$; Sub-periode 2: $95/100$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung TWRR terlebih dahulu, lalu hitung MWRR dengan metode Dietz.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rina: $TWRR = 1{,}12 \times 0{,}95 - 1 = +6{,}40\%$; $I = 95-50-44 = +1$jt, penyebut $= 50+22 = 72$jt $\implies MWRR \approx +1{,}39\%$. Gap $-5{,}01\%$. Latihan: Taksir MWRR eksaknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya transaksi harian.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan Subbab 14.A; dibandingkan di Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Rina rugi karena semester kedua turun dari 100jt ke 95jt.</p>
  </details>

  <details>
  <summary><h3>C. Membandingkan terhadap benchmark dan inflasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah manajer dana Rina bekerja baik dan apakah daya beli Rina naik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan evaluasi manajer dari evaluasi keputusan waktu Rina.</p>
  <h4>Poin bahasan</h4>
  <p>Uji <em>excess return</em> dan <em>real return</em>. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{riil}} = (1+r_{\text{nom}})/(1+\pi) - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan TWRR ke benchmark; bandingkan MWRR ke inflasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika indeks acuan +5% dan inflasi 4%: manajer unggul (+1,40% di atas indeks), tetapi daya beli Rina turun ($1{,}0139/1{,}04 - 1 = -2{,}51\%$). Latihan: Jelaskan paradoks ini dalam 2 kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan saran mengganti reksa dana spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis Subbab 14.B; dirangkum di Subbab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan MWRR Rina terhadap indeks acuan untuk menyalahkan manajer.</p>
  </details>

  <details>
  <summary><h3>D. Menulis laporan evaluasi singkat bagi nasabah</h3></summary>
  <p><strong>Catatan:</strong> Mengkomunikasikan angka TWRR, MWRR, dan gap dengan bahasa jernih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis memo 4 kalimat yang adil bagi manajer sekaligus informatif bagi nasabah.</p>
  <h4>Poin bahasan</h4>
  <p>Komunikasi dua sisi: kinerja produk vs pengalaman akun pribadi. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cantumkan angka TWRR, benchmark, MWRR, dan inflasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan kalimat penilaian manajer dari kalimat penilaian waktu setor nasabah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Produk mengalahkan indeks (+6,40% vs +5,00%), namun imbal hasil akun Anda +1,39% tertekan oleh waktu setoran bulan ke-6.' Latihan: Tulis versi 1 paragraf lengkapnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan laporan legal prospektus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keputusan Subbab 14.C; dicek di Subbab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan angka gap negatif dari nasabah.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa skenario bila setoran diratakan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan manfaat sederhana menyetor berkala (<em>dollar-cost averaging</em>) terhadap gap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efek setoran sekaligus di puncak vs dipecah bertahap.</p>
  <h4>Poin bahasan</h4>
  <p>Pembandingan konseptual dua pola setoran. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi ulang MWRR jika Rp44jt dipecah menjadi dua setoran Rp22jt.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang penyebut modal tertimbang untuk melihat pergeseran MWRR.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengurangi porsi dana masuk sebelum penurunan mempersempit <em>negative timing gap</em>. Latihan: Hitung MWRR jika seluruh Rp44jt baru disetor di $t=0{,}9$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengklaim DCA selalu mengalahkan <em>lump sum</em> di pasar naik terus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; membuka penaksiran hasil tahunan Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan memecah setoran pasti selalu menghasilkan return lebih tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir hasil tahunan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menaksir laju pertumbuhan tahunan (CAGR) dengan cepat serta memeriksa kewajaran proyeksi return jangka panjang.</p>

  <details>
  <summary><h3>A. Aturan 72 untuk menaksir waktu penggandaan</h3></summary>
  <p><strong>Catatan:</strong> Mengestimasi cepat berapa tahun modal berlipat ganda pada laju return $r\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai aturan 72 dan membandingkannya dengan rumus eksak logaritma.</p>
  <h4>Poin bahasan</h4>
  <p>Aproksimasi $t \approx 72 / r(\%)$ vs eksak $\ln 2 / \ln(1+r)$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$t_{\text{eksak}} = \dfrac{\ln(2)}{\ln(1+r)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi 72 dengan angka persen bulat return tahunan untuk estimasi instan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada return 8%/thn, aturan 72 memberi 9,00 tahun (eksak 9,01 tahun!). Latihan: Bandingkan aturan 72 vs eksak untuk 12%/thn.</p>
  <h4>Batas Cakupan</h4>
  <p>Mulai agak meleset di atas return 20%.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi alat cepat CAGR; dilanjutkan Subbab 15.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai aturan 72 untuk return nominal lalu mengira daya beli riil ikut berlipat dua.</p>
  </details>

  <details>
  <summary><h3>B. Menaksir return dari kelipatan modal</h3></summary>
  <p><strong>Catatan:</strong> Mengubah klaim 'modal naik 2 kali dalam 10 tahun' menjadi persen tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $r = M^{1/n} - 1$ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi kelipatan $M = FV / PV$ ke CAGR. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$CAGR = M^{1/n} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pangkatkan kelipatan dengan $1/n$ lalu kurangkan $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Naik 2 kali ($M=2$) dalam 10 tahun memberi $2^{0{,}1} - 1 = 7{,}18\%$/thn. Latihan: Hitung CAGR untuk klaim modal 3 kali dalam 15 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan arus setoran tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Memeriksa klaim pemasaran produk investasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi kenaikan 100% langsung dengan 10 tahun menjadi 10%/thn.</p>
  </details>

  <details>
  <summary><h3>C. Uji kewajaran klaim return jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengecek apakah proyeksi return di brosur realistis dibanding tolok ukur historis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan klaim moderat dari klaim tidak masuk akal.</p>
  <h4>Poin bahasan</h4>
  <p>Peringatan terhadap ekstrapolasi linear return tinggi. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan CAGR klaim terhadap inflasi + premi wajar pasar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji berapa kelipatan modal dalam 20 tahun jika klaim tersebut benar-benar terjadi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim 30%/thn selama 20 tahun melipatgandakan Rp100jt menjadi Rp19 miliar (patut dicurigai risiko tinggi atau penipuan!). Latihan: Cek kelipatan 20 tahun untuk 10%/thn.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan prediksi arah pasar saham.</p>
  <h4>Keterkaitan</h4>
  <p>Melindungi pembaca dari jebakan <em>compound illusion</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima janji return bulanan tetap tinggi tanpa menghitung ekuivalen tahunannya.</p>
  </details>

  <details>
  <summary><h3>D. Menyajikan rentang hasil tahunan (pesimis–optimis)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari proyeksi satu angka kaku dengan menampilkan tiga skenario CAGR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun proyeksi 10 tahun dalam rentang konservatif, dasar, dan optimis.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang skenario (misal 6%, 9%, 12%). Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$FV(r) = PV_0 (1+r)^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai akhir ketiga skenario untuk memperlihatkan ketidakpastian majemuk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rp100jt selama 10 tahun menjadi Rp179jt (6%), Rp237jt (9%), atau Rp311jt (12%). Latihan: Hitung nilai riilnya bila inflasi 4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan simulasi probabilistik penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup taksiran Bab 15; diikuti latihan Subbab 15.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Merencanakan kebutuhan wajib dengan asumsi skenario paling optimis saja.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat aturan 72 dan CAGR</h3></summary>
  <p><strong>Catatan:</strong> Mengasah kemampuan mengecek angka return secara mental dalam 1 menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai tiga klaim investasi beruntun tanpa kalkulator rumit.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga soal mental cek kelipatan dan waktu ganda. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S1] Broverman (2017) §5.2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $72/r$ untuk waktu dan $M^{1/n}-1$ untuk CAGR.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi salah satu jawaban mental dengan kalkulator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Modal berlipat ganda dalam 6 tahun $\implies$ return sekitar $72/6 = 12\%$/thn. Latihan: Taksir waktu untuk uang menjadi 4 kali lipat (dua kali ganda!) pada 9%/thn.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya untuk estimasi awal.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; membuka sintesis inflasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa 4 kali lipat adalah dua kali penggandaan ($2 \times t_{72}$), bukan empat kali.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Hasil investasi dan inflasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguji dampak jangka panjang inflasi terhadap kinerja reksa dana, indeks pasar, dan strategi perlindungan daya beli.</p>

  <details>
  <summary><h3>A. Indeks pasar nominal vs indeks pasar riil</h3></summary>
  <p><strong>Catatan:</strong> Mengoreksi deret level IHSG/indeks dengan Indeks Harga Konsumen (IHK).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung level indeks riil dan membedakannya dari rekor nominal.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $I_t^{\text{riil}} = I_t^{\text{nom}} / (IHK_t / IHK_0)$. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{indeks, riil}} = \dfrac{1 + r_{\text{indeks, nom}}}{1 + \pi} - 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi level indeks tiap tahun oleh faktor inflasi kumulatif sejak tahun dasar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks naik 100$\to$130 (+30%) selama 5 tahun sementara IHK naik 25%: indeks riil hanya $130/1{,}25 = 104$ (+4% riil!). Latihan: Hitung indeks riil bila IHK naik 30%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbedaan metodologi basket IHK.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 8 pada indeks Bab 6–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Merayakan rekor indeks nominal tanpa mengecek apakah daya belinya sudah melampaui rekor lama.</p>
  </details>

  <details>
  <summary><h3>B. Return riil lintas kelas aset</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kas, obligasi, dan saham menurut kemampuan historisnya mengalahkan inflasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel return nominal vs riil untuk tiga kelas aset utama.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>real wealth preservation</em>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kas sering mendekati inflasi; obligasi memberi premi moderat; saham memberi premi tertinggi dengan volatilitas tertinggi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung return riil bersih pajak tiap kelas aset pada satu asumsi inflasi sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inflasi 4%: kas (nom 5%, pajak 20%) = 0,00% riil; obligasi (nom 7%, pajak 10%) = 2,21% riil; saham (nom 11%) = 6,73% riil. Latihan: Ulangi jika inflasi melonjak ke 7%.</p>
  <h4>Batas Cakupan</h4>
  <p>Data adalah ilustrasi konseptual, bukan jaminan kinerja masa depan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8 dan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menaruh seluruh uang di kas adalah strategi 'paling aman' dari erosi daya beli.</p>
  </details>

  <details>
  <summary><h3>C. Inflasi kumulatif pada horizon panjang</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa daya beli uang tunai yang dibiarkan menganggur 10–20 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor penggerusan $(1+\pi)^{-n}$.</p>
  <h4>Poin bahasan</h4>
  <p>Efek majemuk inflasi 4%–6% per tahun. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Daya Beli} = \dfrac{1}{(1+\pi)^n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $(1+\pi)^{-n}$ untuk melihat berapa nilai Rp100jt di tahun ke-$n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada inflasi 4%/thn selama 20 tahun, Rp100jt hanya menyisakan daya beli Rp45,64jt hari ini (tergerus 54%!). Latihan: Hitung sisa daya beli pada inflasi 6% selama 15 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko deflasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat urgensi pengukuran return riil.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira inflasi 4% setahun selama 20 tahun hanya memotong nilai sekitar 40%.</p>
  </details>

  <details>
  <summary><h3>D. Menjaga konsistensi laporan riil dan nominal</h3></summary>
  <p><strong>Catatan:</strong> Memastikan pembaca laporan tidak pernah tertukar antara angka nominal dan riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memberi label satuan tegas pada setiap baris tabel kinerja.</p>
  <h4>Poin bahasan</h4>
  <p>Label wajib: <code>(nominal)</code> vs <code>(riil, tahun dasar t=0)</code>. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jangan pernah membandingkan return riil satu dana dengan return nominal dana lain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris keliru menulis hanya '+11,00%' tanpa label; baris benar menulis '+11,00% (nominal) vs +6,73% (riil, inflasi 4%/tahun)'. Latihan: Perbaiki tabel campuran yang tidak mencantumkan label.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pedoman akuntansi PSAK 63.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga disiplin penyajian lintas bab.</p>
  <h4>Kesalahan umum</h4>
  <p>Menampilkan grafik nominal di atas tabel riil tanpa keterangan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan membandingkan dua dana saat inflasi naik</h3></summary>
  <p><strong>Catatan:</strong> Menguji ketahanan dua portofolio pada lonjakan inflasi dari 3% ke 7%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan dana mana yang masih memberi pertumbuhan riil positif.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan <em>real return</em> pada dua skenario inflasi. Sumber: [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 5; [S3] Kellison (2009) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek tanda $r_{\text{riil}} \gt 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang memakai Fisher eksak pada kedua tingkat inflasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dana X (nom 6%) berubah dari +2,91% riil (inflasi 3%) menjadi -0,93% riil (inflasi 7%). Latihan: Cari berapa return nominal minimum agar tetap impas daya beli saat inflasi 7%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lindung nilai komoditas/emas secara khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; mengarah ke sintesis Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengubah rumus saat inflasi berubah menjadi dua digit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan ukuran hasil</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan seluruh perangkat pengukuran return ke dalam satu lembar kerja sintesis sebelum memasuki kajian kasus penuh reksa dana di Bab 18.</p>

  <details>
  <summary><h3>A. Matriks kegunaan enam ukuran hasil</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kapan menggunakan HPR, $R_A$, $R_G$/CAGR, MWRR, TWRR, dan Return Riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih satu ukuran utama beserta dua pendamping untuk tiap kebutuhan evaluasi.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan tujuan, rumus, keunggulan, dan kelemahan 6 ukuran. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; tabel keputusan praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari pertanyaan evaluasi, baru pilih ukuran yang tepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Evaluasi manajer dana multi-tahun $\rightarrow$ TWRR tahunan ($R_G$) + Excess vs Benchmark + Sharpe. Latihan: Tentukan ukuran tepat untuk evaluasi hasil tabungan pribadi 3 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rasio Treynor/Jensen penuh (milik Buku 21).</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Bab 1–16; dilanjutkan alur kerja di Subbab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu ukuran tunggal untuk menjawab seluruh jenis pertanyaan.</p>
  </details>

  <details>
  <summary><h3>B. Alur kerja 5 langkah evaluasi kinerja lengkap</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan baku dari data transaksi mentah hingga memo rekomendasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan lima langkah terstruktur tanpa ada tahap verifikasi yang terlewat.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah: (1) bersihkan data & arus, (2) hitung TWRR, (3) hitung MWRR & gap, (4) bandingkan benchmark & inflasi, (5) cek risiko & tulis kesimpulan. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor lengkap mencakup seluruh 5 langkah.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang tiap langkah berurutan dalam satu lembar kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menerapkan 5 langkah pada data reksa dana sebelum membuat kesimpulan akhir. Latihan: Sebutkan risiko jika langkah (4) dilewati.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan standar audit eksternal CPA/CFA penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prosedur untuk kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke kesimpulan sebelum memeriksa integritas data transaksi.</p>
  </details>

  <details>
  <summary><h3>C. Mengenali ketidakkonsistenan antar-ukuran</h3></summary>
  <p><strong>Catatan:</strong> Menangkap galat hitung ketika hubungan wajar antar-metrik saling bertabrakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi misalnya <code>R_G > R_A</code> atau <code>r_riil > r_nom</code> (pada inflasi positif).</p>
  <h4>Poin bahasan</h4>
  <p>Tiga aturan cek logis universal. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>1) $R_G \le R_A$; 2) jika $\pi \gt 0$, maka $r_{\text{riil}} \lt r_{\text{nom}}$; 3) jika $C_k=0$, maka $MWRR = TWRR$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji ketiga aturan tersebut pada baris akhir setiap laporan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika laporan menulis $R_A = 8\%$ namun $R_G = 9\%$, pasti ada kesalahan rumus. Latihan: Periksa tiga klaim angka untuk menemukan mana yang mustahil.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian untuk deflasi ($\pi \lt  0$) tetap dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan angka akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengirimkan laporan berisi angka kontradiktif tanpa cek kewajaran.</p>
  </details>

  <details>
  <summary><h3>D. Latihan integrasi multi-metrik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keenam ukuran sekaligus dari satu dataset 1 tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan evaluasi utuh dalam satu lembar kerja rapi.</p>
  <h4>Poin bahasan</h4>
  <p>Dataset 2 sub-periode + benchmark + inflasi + volatilitas. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek seluruh tiga aturan logis Subbab 17.C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel ringkas berdampingan beserta catatan satu paragraf.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengintegrasikan TWRR, MWRR, Gap, Excess, Real Return, dan Sharpe dari satu portofolio. Latihan: Tambahkan skenario inflasi naik 2% dan amati perubahan metrik mana yang ikut bergerak.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kelancaran penuh di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menjaga kesatuan periode data antar-metrik.</p>
  </details>

  <details>
  <summary><h3>E. Persiapan kajian kasus reksa dana</h3></summary>
  <p><strong>Catatan:</strong> Menentukan daftar data yang dibutuhkan untuk mengaudit laporan kinerja tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun checklist data minimum: NAB, arus kas bertanggal, benchmark, inflasi, dan biaya.</p>
  <h4>Poin bahasan</h4>
  <p>Keterlacakan data primer sebelum analisis kasus. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan sumber benchmark dan IHK berasal dari institusi resmi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kumpulkan semua data ke satu blok parameter sebelum mulai berhitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Blok parameter mini terisi: periode 1 Jan–31 Des 2026, NAB awal Rp1.000, NAB akhir Rp1.143,30, arus Q3 +Rp40M, benchmark +11,00%, IHK +4,00% (<em>net of fees</em>). Latihan: Tandai data apa yang hilang bila brosur hanya menampilkan return 1 tahun tanpa benchmark.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup data kepemilikan saham tersembunyi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; membuka kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur return <em>gross of fees</em> dengan return <em>net of fees</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus laporan kinerja reksa dana</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh perangkat pengukuran return — TWRR, MWRR, indeks acuan, inflasi, dan Sharpe — pada satu kajian kasus laporan kinerja reksa dana saham selama 1 tahun.</p>

  <details>
  <summary><h3>A. Profil kasus dan data transaksi reksa dana</h3></summary>
  <p><strong>Catatan:</strong> Mengurai data NAB/UP, arus masuk-keluar nasabah, indeks acuan, dan inflasi selama 4 kuartal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan seluruh data menjadi tabel bersih pra/pasca-arus.</p>
  <h4>Poin bahasan</h4>
  <p>Data 4 kuartal dengan lonjakan setoran tepat sebelum koreksi kuartal ke-3. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Awal Q1 Rp100M, koreksi Q3, akhir Q4 Rp155M (setelah arus eksternal bersih +Rp40M).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel kronologis 4 kuartal lengkap beserta kolom arus dan NAB/UP.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memisahkan kinerja dana (berbasis NAB) dari arus masuk dana besar Rp40M di awal Q3. Latihan: Tandai kuartal mana yang menjadi penentu selisih MWRR vs TWRR.</p>
  <h4>Batas Cakupan</h4>
  <p>Data adalah ilustrasi edukatif, bukan produk tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh konsep Bab 1–17; dihitung di Subbab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kenaikan AUM Rp100M$\to$Rp155M sebagai keuntungan +55%.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung TWRR dan kinerja terhadap indeks</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keterampilan manajer dana bersih dari gangguan arus nasabah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menautkan return keempat kuartal dan membandingkannya dengan <em>total return index</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan <code>TWRR = prod(1+r_q) - 1</code> dan <code>Excess = TWRR - r_b</code>. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tautan geometrik 4 kuartal + cek terhadap rasio NAB akhir/awal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan return kumulatif identik dengan <code>NAB_4 / NAB_0 - 1</code>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kuartal 1–4 (+6%, +5%, -4%, +7%) memberi $TWRR = 14{,}33\%$; dibanding indeks +11,00% menghasilkan <em>excess return</em> +3,33%. Latihan: Cek ulang perkalian keempat faktor kuartal tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas atribusi sektor saham individu.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan evaluasi manajer; dilanjutkan pengalaman investor di Subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan empat kuartal menjadi +14,00% alih-alih mengalikan faktor.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung MWRR dan timing gap investor</h3></summary>
  <p><strong>Catatan:</strong> Mengukur return rata-rata aktual yang dirasakan seluruh rupiah investor di reksa dana tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung MWRR Dietz dan mengukur besar <em>behavior gap</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas <code>I = B - A - sum C_k</code> dan bobot waktu $(1-t_k)$. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$i_{\text{MW}} = \dfrac{155 - 100 - 40}{100 + 40(1 - 0{,}5)} = \dfrac{15}{120} = 12{,}50\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan MWRR 12,50% terhadap TWRR 14,33% untuk memperoleh <em>gap</em> -1,83%.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <em>Negative gap</em> -1,83% membuktikan arus masuk Rp40M di awal Q3 mengalami koreksi -4% sebelum pulih di Q4. Latihan: Hitung ulang jika setoran terjadi di awal Q1.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup data transaksi tiap nasabah individu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi dua sisi; diuji inflasi dan risiko di Subbab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan MWRR 12,50% sebagai alasan menyebut manajer gagal mengalahkan pasar.</p>
  </details>

  <details>
  <summary><h3>D. Koreksi inflasi dan evaluasi rasio Sharpe</h3></summary>
  <p><strong>Catatan:</strong> Mengubah seluruh return ke basis riil dan mengukur efisiensi risiko portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi laporan dengan daya beli riil dan Sharpe Ratio.</p>
  <h4>Poin bahasan</h4>
  <p>Inflasi 4%, bunga bebas risiko $r_f = 5\%$, volatilitas $\sigma = 10\%$. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TWRR_{\text{riil}} = 1{,}1433/1{,}04 - 1 = 9{,}93\%$; $S = (14{,}33\% - 5\%)/10\% = 0{,}93$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung <em>real return</em> dan Sharpe baik untuk dana maupun untuk indeks pembanding.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Indeks (+11%, $\sigma=9\%$) memiliki Sharpe $0{,}67$, sehingga dana lebih unggul baik absolut maupun <em>risk-adjusted</em>. Latihan: Hitung <em>real return</em> MWRR investor pada inflasi 4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis <em>downside deviation</em> (Sortino Ratio).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis risiko kasus; dirangkum di Subbab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi return riil oleh volatilitas saat menghitung Sharpe standar.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan laporan kinerja akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun <em>one-page performance summary</em> yang jujur, transparan, dan lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menutup laporan dengan memisahkan kinerja manajer, pengalaman investor, dan risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel 6 baris metrik utama + 1 paragraf simpulan. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek ulang seluruh 3 aturan logis Bab 17.C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan kesimpulan utama pada kalimat pertama diikuti angka kunci.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Manajer mengungguli indeks (+14,33% vs +11,00%, Sharpe 0,93 vs 0,67); MWRR investor lebih rendah (+12,50%) akibat waktu setoran Q3; daya beli riil dana tumbuh +9,93%.' Latihan: Tulis versi laporan bila dana gagal mengalahkan indeks.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 20; pembahasan optimasi risiko-return portofolio diserahkan ke Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri Buku 20 dan membuka transisi ke Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis satu angka return besar tanpa keterangan TWRR atau MWRR.</p>
  </details>

  <details>
  <summary><h3>F. Transisi ke Buku 21: dari evaluasi ke konstruksi portofolio</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran return historis menuju pembentukan portofolio optimal masa depan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan analisis kinerja masa lalu (Buku 20) dari alokasi optimal <em>mean-variance</em> (Buku 21).</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran fokus: $r_p, \sigma_p$ historis $\to E[r_p], \sigma_p$ ekspektasi, korelasi $\rho$, dan CAPM. Sumber: [S1] Broverman (2017) §5.2; [S2] Bodie, Kane, &amp; Marcus (2018) Ch. 24.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Return ekspektasi portofolio: $E[r_p] = \sum w_k E[r_k]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat input yang diwariskan ke Buku 21: return bebas risiko $r_f$, premi risiko, dan deviasi standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Setelah mampu mengukur kinerja portofolio secara adil, langkah berikutnya adalah merancang komposisi terbaiknya di Buku 21. Latihan: Sebutkan dua pertanyaan baru yang dijawab Buku 21.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh Markowitz dan CAPM adalah milik Buku 21.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tuntas Buku 20 dan mengantar langsung ke Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira return historis otomatis terulang identik sebagai return ekspektasi masa depan.</p>
  </details>

</details>

<h1>Teori Portofolio Dasar: Mean-Variance dan CAPM</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 07. Matematika Keuangan | Rumpun 05. Arus Kas Umum, Portofolio, dan Imunisasi | Buku 21</p>

<h2>Daftar Bab Buku 21</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas teori portofolio dasar *mean-variance* (Markowitz): diversifikasi dua aset, hasil harapan $E[r_p]$, variansi dan deviasi standar $\sigma_p$, korelasi dan *minimum-variance portfolio* (MVP), *Capital Allocation Line* (CAL) dan Rasio Sharpe, *Efficient Frontier*, serta *Capital Asset Pricing Model* (CAPM), beta portofolio, *Security Market Line* (SML), Jensen's Alpha, dan kajian kasus alokasi dana pensiun. Pengukuran return historis menjadi milik Buku 20; estimasi statistik kovariansi/korelasi menjadi milik cabang Statistika; teori probabilitas sebaran menjadi milik cabang Probabilitas; imunisasi dan pencocokan arus kas menjadi milik Buku 24.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Bodie, Z., Kane, A., &amp; Marcus, A. J. <em>Investments</em>. McGraw-Hill. Ch. 7 (<em>Optimal Risky Portfolios, Efficient Frontier, CAL, Sharpe Ratio</em>) &amp; Ch. 9 (<em>CAPM &amp; Security Market Line</em>).</li>
  <li><strong>[S2]</strong> Markowitz, H. (1952). <em>Portfolio Selection</em>. <em>The Journal of Finance</em>, 7(1), 77–91.</li>
  <li><strong>[S3]</strong> Brealey, R. A., Myers, S. C., &amp; Allen, F. (2017). <em>Principles of Corporate Finance</em>. McGraw-Hill. (<em>Risk and Return, Beta, Systematic vs. Unsystematic Risk, CAPM</em>).</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan portofolio</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan prinsip diversifikasi Markowitz (1952): menggabungkan beberapa aset untuk memperoleh profil risiko-return lebih baik daripada memegang satu aset tunggal.</p>

  <details>
  <summary><h3>A. Tujuan diversifikasi mean-variance</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa investor rasional mengevaluasi pasangan $(E[r_p], \sigma_p)$ bersama-sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan prinsip dominasi *mean-variance* antara dua portofolio.</p>
  <h4>Poin bahasan</h4>
  <p>Aversi risiko; hubungan imbal hasil harapan vs deviasi standar. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Portofolio A mendominasi B jika $E[r_A] \ge E[r_B]$ dan $\sigma_A \le \sigma_B$ dengan minimal satu ketaksamaan ketat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot pasangan $(\sigma, E[r])$ pada bidang koordinat lalu bandingkan posisi relatif keduanya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio X ($11\%, \sigma=12\%$) mendominasi Y ($10\%, \sigma=14\%$). Latihan: Tentukan apakah ($12\%, \sigma=15\%$) mendominasi ($10\%, \sigma=12\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi kovarian dari sampel data mentah adalah milik cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan pengukuran return Buku 20 ke konstruksi portofolio; dasar untuk Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih aset hanya berdasarkan return harapan tertinggi tanpa membandingkan risikonya.</p>
  </details>

  <details>
  <summary><h3>B. Risiko sistematis vs tidak sistematis</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan risiko spesifik perusahaan yang dapat dihapus dari risiko pasar yang tak terhapus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan contoh peristiwa ke risiko unik (*idiosyncratic*) atau risiko pasar (*systematic*).</p>
  <h4>Poin bahasan</h4>
  <p>Contoh mogok kerja/kegagalan produk vs inflasi/suku bunga/resesi; kurva penurunan risiko saat $N$ naik. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_{\text{total}}^2 = \sigma_{\text{sistematis}}^2 + \sigma_{\text{tidak sistematis}}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah suatu peristiwa memukul seluruh pasar atau hanya satu emiten/sektor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kenaikan suku bunga acuan adalah risiko sistematis; kebakaran gudang satu emiten adalah risiko tidak sistematis. Latihan: Klasifikasikan 4 berita ekonomi nyata ke dua kategori tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti statistik hukum bilangan besar dibahas di cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 1.A; mendasari CAPM di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira diversifikasi 30 saham mampu menghapus risiko resesi pasar.</p>
  </details>

  <details>
  <summary><h3>C. Bobot portofolio dan batasan anggaran</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat $\sum w_k = 1$ termasuk arti bobot negatif (*short selling*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bobot modal rupiah tiap aset dan memeriksa jumlahnya tepat 100%.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $w_k = V_k / V_{\text{total}}$; *long-only* ($w_k \ge 0$) vs *short selling*. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sum_{k=1}^{N} w_k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi nilai rupiah tiap posisi oleh total kekayaan portofolio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rp60jt di saham A dan Rp40jt di obligasi B memberi $w_A = 0{,}6$ dan $w_B = 0{,}4$. Latihan: Hitung bobot bila ada posisi Rp25jt di kas.</p>
  <h4>Batas Cakupan</h4>
  <p>Persyaratan margin *short selling* dibahas di luar buku pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Sama seperti notasi Buku 20 Bab 5; dipakai di seluruh perhitungan Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan bobot 0,6 dan 0,5 sekaligus (jumlah 110%) tanpa meminjam dana.</p>
  </details>

  <details>
  <summary><h3>D. Asumsi dasar kerangka Markowitz</h3></summary>
  <p><strong>Catatan:</strong> Mencatat batas berlakunya teori *mean-variance* agar tidak diterapkan membabi buta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan tiga asumsi utama: horizon satu periode, preferensi pada mean-variansi, dan pasar tanpa biaya transaksi.</p>
  <h4>Poin bahasan</h4>
  <p>Keterbatasan asumsi distribusi normal/ekor tebal (*fat tails*). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada batas konseptual model.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah data aset nyata memiliki risiko ekstrem yang tidak tertangkap oleh $\sigma$ saja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Strategi opsi memiliki *skewness* ekstrem sehingga $\sigma$ saja tidak cukup menggambarkan risikonya. Latihan: Sebutkan satu dampak biaya transaksi terhadap *rebalancing*.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengukuran *Value at Risk* lanjutan berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup fondasi konseptual Bab 1; langsung berhitung di Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Memperlakukan model Markowitz sebagai kepastian bebas asumsi.</p>
  </details>

  <details>
  <summary><h3>E. Peta isi buku dari 2 aset hingga CAPM</h3></summary>
  <p><strong>Catatan:</strong> Memberi pembaca peta alur menuju *Efficient Frontier*, CAL, dan *Security Market Line*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan portofolio optimal *mean-variance* (Bab 2–5) dari model harga keseimbangan CAPM (Bab 6–8).</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan linear Bab 1–5 (konstruksi) $\to$ Bab 6–8 (penetapan harga) $\to$ Bab 18 (studi kasus pensiun). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan peta alur ini saat menavigasi konsep *alpha*, *beta*, dan *Sharpe Ratio*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bab 2–4 membentuk kurva aset berisiko; Bab 5 menarik garis lurus dari $r_f$. Latihan: Identifikasi bab mana yang menjawab 'berapa return wajar saham ber-beta 1,2?'.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup model multi-faktor Fama-French lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1; membuka Bab 2 tentang hasil harapan portofolio.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur persamaan CAL (sumbu $\sigma$) dengan SML (sumbu $\beta$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Hasil harapan portofolio</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghitung return ekspektasi $E[r_p]$ untuk portofolio 2–3 aset sebagai rata-rata tertimbang linear dari $E[r_k]$.</p>

  <details>
  <summary><h3>A. Rumus linear $E[r_p]$ dua aset</h3></summary>
  <p><strong>Catatan:</strong> Menghitung return ekspektasi portofolio dari bobot dan ekspektasi tiap aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $E[r_p] = w_A E[r_A] + w_B E[r_B]$ secara cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat linear nilai harap (tidak bergantung pada korelasi $\rho$!). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_p] = w_A E[r_A] + (1 - w_A) E[r_B]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan bobot tiap aset dengan return ekspektasinya lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A ($E[r]=14\%$) dan B ($E[r]=8\%$) dengan bobot 50/50 memberi $E[r_p] = 11.00\%$. Latihan: Hitung $E[r_p]$ untuk bobot 70/30.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian formal linearitas nilai harap milik cabang Probabilitas.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan Bab 1.C; berpasangan dengan risiko Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira korelasi rendah dapat menaikkan $E[r_p]$ di atas rata-rata tertimbangnya.</p>
  </details>

  <details>
  <summary><h3>B. Menentukan bobot dari target $E[r_p]$</h3></summary>
  <p><strong>Catatan:</strong> Membalik rumus linear untuk mencari porsi saham yang dibutuhkan demi target return tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan $w_A = (E[r_p] - E[r_B])/(E[r_A] - E[r_B])$.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat tanpa *short selling*: $E[r_B] \le E[r_p] \le E[r_A]$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$w_A = \dfrac{E[r_{\text{target}}] - E[r_B]}{E[r_A] - E[r_B]}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio jarak target ke aset rendah terhadap total rentang kedua aset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk target 12,5% dari A (14%) dan B (8%), $w_A = (12{,}5-8)/(14-8) = 75\%$, $w_B = 25\%$. Latihan: Cari bobot untuk target 10,4%.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila target melebihi 14%, diperlukan *leverage* (dibahas Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Membalik Subbab 2.A; diuji dengan aset bebas risiko di Subbab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Meminta target 16% tanpa menyadari tidak ada kombinasi *long-only* yang mampu mencapainya.</p>
  </details>

  <details>
  <summary><h3>C. Portofolio tiga aset (saham, obligasi, kas)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus linear ke tiga kelas aset berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[r_p]$ dan premi risiko $(E[r_p] - r_f)$.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan tiga suku $w_1 E[r_1] + w_2 E[r_2] + w_3 E[r_3]$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_p] = \sum_{k=1}^{3} w_k E[r_k]$ dengan $\sum w_k = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi jumlah bobot 100% terlebih dahulu sebelum menghitung ekspektasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 50% saham (14%), 35% obligasi (8%), 15% kas (5%) memberi $E[r_p] = 7{,}00 + 2{,}80 + 0{,}75 = 10{,}55\%$. Latihan: Ulangi jika porsi saham naik ke 60% dan kas turun ke 5%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas risiko tiga aset penuh (disebut konsepnya di Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 2.A; dipakai lagi di Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan aset kas saat menormalisasi jumlah bobot.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung return ekspektasi dari skenario ekonomi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan $E[r_A]$ dari tiga skenario (lesu, normal, tumbuh) beserta peluangnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\sum p_s r_s$ sebelum memasukkannya ke portofolio.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi peluang skenario $p_s$ dengan $\sum p_s = 1$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r] = \sum_{s} p_s r_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan tiap return skenario dengan peluangnya lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Peluang 25% (-10%), 50% (+12%), 25% (+30%) memberi $E[r] = -2{,}5 + 6 + 7{,}5 = 11{,}0\%$. Latihan: Hitung $E[r]$ bila peluang lesu naik menjadi 40%.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi Monte Carlo ribuan skenario.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan input skenario ke rumus Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan tiga skenario begitu saja tanpa mengalikan dengan peluangnya.</p>
  </details>

  <details>
  <summary><h3>E. Latihan dan cek batas hasil harapan</h3></summary>
  <p><strong>Catatan:</strong> Memastikan $E[r_p]$ *long-only* selalu terapit di antara aset terendah dan tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung menangkap galat aritmetika saat $E[r_p]$ keluar dari rentang input.</p>
  <h4>Poin bahasan</h4>
  <p>Uji batas $\min E[r_k] \le E[r_p] \le \max E[r_k]$ (bila $w_k \ge 0$). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $w_k \ge 0$: $\min_k E[r_k] \le E[r_p] \le \max_k E[r_k]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil hitungan terhadap nilai aset terendah dan tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kombinasi 14% dan 8% tanpa *leverage* wajib jatuh di antara 8% dan 14%. Latihan: Temukan kesalahan bila hitungan 60/40 memberi 15,2%.</p>
  <h4>Batas Cakupan</h4>
  <p>Batas atas tidak berlaku bila memakai pinjaman (*leverage* Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; membuka variansi dan risiko portofolio di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil di luar rentang aset penyusun pada portofolio *long-only*.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Risiko portofolio</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menghitung variansi $\sigma_p^2$ serta deviasi standar $\sigma_p$ dua aset, menegaskan bahwa risiko portofolio bersifat **tidak linear** terhadap bobot.</p>

  <details>
  <summary><h3>A. Variansi dan deviasi standar portofolio dua aset</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\sigma_p^2$ memakai suku variansi masing-masing ditambah suku kovariansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memakai rumus lengkap dua aset tanpa menghilangkan suku silang.</p>
  <h4>Poin bahasan</h4>
  <p>Notasi kovariansi $\text{Cov}(r_A, r_B) = \rho_{AB} \sigma_A \sigma_B$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_p^2 = w_A^2 \sigma_A^2 + w_B^2 \sigma_B^2 + 2 w_A w_B \rho_{AB} \sigma_A \sigma_B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiga suku dalam satuan desimal (jangan persen bulat!), jumlahkan, baru tarik akar kuadrat untuk $\sigma_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A ($\sigma=20\%$), B ($\sigma=10\%$), $\rho=0{,}20$, bobot 50/50: $\sigma_p^2 = 0{,}01 + 0{,}0025 + 0{,}002 = 0{,}0145 \implies \sigma_p = 12.04\%$ (lebih kecil dari rata-rata 15%!). Latihan: Hitung ulang bila $\rho = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi $\sigma$ dan $\rho$ dari deret historis berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 2; dianalisis lebih dalam pada Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rata-rata linear $0{,}5(20\%) + 0{,}5(10\%) = 15\%$ sebagai risiko portofolio.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung risiko bila bobot berubah</h3></summary>
  <p><strong>Catatan:</strong> Mengamati bentuk kurva $(\sigma_p, E[r_p])$ saat $w_A$ digeser dari 0% ke 100%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel 5 titik bobot ($0\%, 25\%, 50\%, 75\%, 100\%$).</p>
  <h4>Poin bahasan</h4>
  <p>Pembentukan kurva *opportunity set* dua aset. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi berulang $(E[r_p](w), \sigma_p(w))$ untuk $w \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E[r_p]$ dan $\sigma_p$ di lima bobot merata lalu amati lekukan ke kiri kurva.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Subbab 3.A, menggeser bobot B dari 100% ke 80% + 20% A justru dapat menurunkan $\sigma_p$ di bawah 10%! Latihan: Hitung $\sigma_p$ pada $w_A = 0{,}20$ dan $w_B = 0{,}80$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode matriks kovariansi $N$-aset penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan visualisasi *efficient frontier* di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap menambah aset berisiko tinggi (20%) ke aset lebih aman (10%) pasti menaikkan risiko total.</p>
  </details>

  <details>
  <summary><h3>C. Portofolio variansi minimum (MVP)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan bobot eksak yang menghasilkan risiko serendah mungkin di antara dua aset berisiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghitung $w_A^{\text{MVP}}$ serta $\sigma_{\text{MVP}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Turunan pertama $\frac{d\sigma_p^2}{dw_A} = 0$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$w_A^{\text{MVP}} = \dfrac{\sigma_B^2 - \rho \sigma_A \sigma_B}{\sigma_A^2 + \sigma_B^2 - 2\rho \sigma_A \sigma_B}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $\sigma_A, \sigma_B, \rho$ dalam desimal, lalu hitung $\sigma_{\text{MVP}}$ dan $E[r_{\text{MVP}}]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Subbab 3.A ($\sigma_A=20\%, \sigma_B=10\%, \rho=0{,}20$): $w_A^{\text{MVP}} = 14.29\%$, $\sigma_{\text{MVP}} = 9.56\%$ ($\lt 10\%$!), $E[r_{\text{MVP}}] = 8.86\%$. Latihan: Hitung $w_A^{\text{MVP}}$ bila $\rho = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika hasil $w_A \lt 0$ pada *long-only*, batasi $w_A = 0$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi titik pangkal *efficient frontier* Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor `2` pada suku silang penyebut rumus MVP.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan satuan persen vs desimal</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hasil variansi meledak 10.000 kali lipat akibat mencampur persen bulat dan desimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan selalu mengkuadratkan desimal ($0{,}20^2 = 0{,}04$) bukan persen bulat ($20^2 = 400$).</p>
  <h4>Poin bahasan</h4>
  <p>Konsistensi satuan dalam $\sigma_p^2$ dan $\text{Cov}$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Cov}(r_A, r_B) = \rho \cdot 0{,}20 \cdot 0{,}10 = 0{,}004$ (bukan $40$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah semua input persen menjadi desimal sebelum masuk rumus, lalu ubah kembali ke persen setelah tarik akar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\sqrt{0{,}0145} = 0{,}1204 = 12{,}04\%$. Latihan: Cek hasil keliru jika seseorang lupa menarik akar dari $0{,}0145$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada pengecualian untuk satuan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keakuratan Bab 3–4 dan latihan Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan variansi $0{,}0145$ ($1{,}45\%$) sebagai deviasi standar tanpa menarik akar.</p>
  </details>

  <details>
  <summary><h3>E. Latihan risiko dua aset dengan 3 nilai korelasi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan langsung perubahan $\sigma_p$ saat $\rho$ digeser dari $+1$ ke $0$ lalu $-1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketiga nilai $\sigma_p$ untuk satu pasangan bobot tetap.</p>
  <h4>Poin bahasan</h4>
  <p>Penguatan intuisi sebelum bahasan mendalam Bab 4. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas: $|w_A\sigma_A - w_B\sigma_B| \le \sigma_p \le w_A\sigma_A + w_B\sigma_B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung pada $\rho = +1, 0, -1$ dan verifikasi hasil selalu berada dalam batas di atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 50/50 ($\sigma_A=20\%, \sigma_B=10\%$): $\rho=+1 \to 15{,}00\%$; $\rho=0 \to 11{,}18\%$; $\rho=-1 \to 5{,}00\%$. Latihan: Cek bobot $1/3$ A dan $2/3$ B pada $\rho=-1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi dinamis saat krisis pasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3; membuka analisis korelasi Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menarik kesimpulan risiko nol selalu bisa dicapai pada korelasi positif.</p>
  </details>

  <details>
  <summary><h3>F. Gambaran risiko tiga aset secara konseptual</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mengapa jumlah suku kovariansi bertumbuh cepat dari 1 menjadi 3 pasangan pada tiga aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan rumus lengkap 6 suku untuk portofolio tiga aset tanpa menghitung matriks penuh.</p>
  <h4>Poin bahasan</h4>
  <p>Suku variansi (3) + suku pasangan kovariansi (3). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_p^2 = \sum_{i=1}^{3} w_i^2 \sigma_i^2 + 2 \sum_{i\lt j} w_i w_j \rho_{ij} \sigma_i \sigma_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi ketiga pasangan unik `(1,2)`, `(1,3)`, dan `(2,3)` sebelum mengisi angka.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 3 aset ada 3 pasangan; untuk 10 aset melonjak menjadi 45 pasangan kovariansi! Latihan: Hitung jumlah pasangan unik untuk 5 aset ($5\times 4/2 = 10$).</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi kuadratik $N$-aset besar dibahas di mata kuliah riset operasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Bab 3.A secara konseptual.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira 3 aset hanya memiliki 1 suku korelasi gabungan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Korelasi dan manfaat penyebaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara khusus peran koefisien korelasi $\rho \in [-1, +1]$ sebagai kunci penurunan risiko portofolio tanpa mengorbankan return harapan.</p>

  <details>
  <summary><h3>A. Arti rentang korelasi $\rho = +1, 0, -1$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan gerak searah, saling bebas, dan berlawanan arah antara dua aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menafsirkan nilai $\rho$ terhadap besar manfaat diversifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\rho = \text{Cov}(A,B) / (\sigma_A \sigma_B) \in [-1, 1]$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Makin kecil $\rho$, makin besar penurunan $\sigma_p$ untuk bobot positif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi pasangan aset ber-$ho$ rendah (misal saham vs obligasi pemerintah).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hanya saat $\rho = +1$ tidak ada manfaat diversifikasi sama sekali ($\sigma_p = w_A\sigma_A + w_B\sigma_B$). Latihan: Jelaskan makna $\rho = -0{,}5$ secara kualitatif.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi korelasi sampel dibahas di cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 3.E; diteruskan ke *zero-variance* di Subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\rho = 0$ berarti tidak ada manfaat diversifikasi.</p>
  </details>

  <details>
  <summary><h3>B. Portofolio tanpa risiko pada $\rho = -1$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bobot eksak yang menghapus 100% volatilitas ketika dua aset bergerak berlawanan sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bobot $w_A = \sigma_B / (\sigma_A + \sigma_B)$ untuk memperoleh $\sigma_p = 0$.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas $\sigma_p = |w_A\sigma_A - w_B\sigma_B| = 0$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$w_A = \dfrac{\sigma_B}{\sigma_A + \sigma_B}$, $w_B = \dfrac{\sigma_A}{\sigma_A + \sigma_B}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rasio terbalik deviasi standar kedua aset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: A ($\sigma=20\%$) dan B ($\sigma=10\%$) pada $\rho=-1$: $w_A = 10/30 = 1/3$, $w_B = 2/3$ menghasilkan $\sigma_p = 0.00\%$. Latihan: Hitung $E[r_p]$ portofolio bebas risiko tersebut!</p>
  <h4>Batas Cakupan</h4>
  <p>Hampir tidak ada dua aset pasar riil yang berkorelasi tepat $-1$.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan batas teoritis diversifikasi penuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Memberi bobot lebih besar ke aset yang lebih volatil saat ingin meniadakan risiko.</p>
  </details>

  <details>
  <summary><h3>C. Mengukur penghematan risiko diversifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih $\bar{\sigma} - \sigma_p$ sebagai manfaat nyata penyebaran aset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan keuntungan diversifikasi dalam persen poin volatilitas.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\text{Diversification Benefit} = (w_A\sigma_A + w_B\sigma_B) - \sigma_p$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta\sigma_{\text{div}} = (w_A\sigma_A + w_B\sigma_B) - \sigma_p \ge 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rata-rata tertimbang $\sigma$ terlebih dahulu lalu kurangkan $\sigma_p$ aktual.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Bab 3.A (50/50, $\rho=0{,}20$), $\bar{\sigma} = 15{,}00\%$, $\sigma_p = 12.04\%$, sehingga penghematan risiko = 2.96% poin! Latihan: Hitung ulang untuk $\rho = -0{,}20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup penghematan risiko *downside* ekor kiri.</p>
  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi nilai tambah diversifikasi Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung penghematan risiko memakai perbedaan variansi alih-alih deviasi standar.</p>
  </details>

  <details>
  <summary><h3>D. Mengapa korelasi naik saat krisis</h3></summary>
  <p><strong>Catatan:</strong> Mengingatkan batas praktis bahwa aset berisiko cenderung jatuh bersamaan ketika pasar panik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji ulang $\sigma_p$ ketika $\rho$ melompat dari $+0{,}20$ menjadi $+0{,}80$.</p>
  <h4>Poin bahasan</h4>
  <p>Uji *stress test* korelasi. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan $\sigma_p(\rho_{\text{normal}})$ vs $\sigma_p(\rho_{\text{krisis}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ganti $\rho$ menjadi $0{,}8$ dalam rumus Subbab 3.A untuk melihat lonjakan risiko darurat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 50/50 ($\sigma_A=20\%, \sigma_B=10\%$), jika $\rho$ melonjak dari 0,20 ke 0,80, $\sigma_p$ naik dari 12,04% menjadi 14,21%. Latihan: Hitung lonjakan untuk $\rho = 0{,}90$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemodelan kopula krisis lanjutan berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kehati-hatian nyata atas model Bab 3–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan korelasi masa tenang sebagai jaminan perlindungan saat krisis.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih pasangan aset terbaik</h3></summary>
  <p><strong>Catatan:</strong> Memilih satu dari tiga kandidat aset tambahan yang paling kuat meredam risiko portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa korelasi rendah kadang lebih berharga daripada $\sigma$ sendiri.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan dampak penambahan aset X, Y, atau Z. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Evaluasi $\sigma_p$ untuk tiap kombinasi pasangan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\sigma_p$ setelah penambahan masing-masing kandidat pada bobot yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Aset ber-$\sigma=15\%$ dengan $ho=0$ bisa memberi $\sigma_p$ lebih rendah dibanding aset ber-$\sigma=12\%$ dengan $ho=0{,}9$. Latihan: Buktikan secara angka bersama aset A ($\sigma=20\%$, 50/50).</p>
  <h4>Batas Cakupan</h4>
  <p>Tetap periksa $E[r_p]$ setelah penambahan aset.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; membuka Garis Alokasi Modal (CAL) di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih aset diversifikasi hanya dari deviasi standar terkecilnya tanpa mengecek $\rho$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Garis alokasi modal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan satu portofolio berisiko $P$ dengan aset bebas risiko $r_f$ membentuk Garis Alokasi Modal (*Capital Allocation Line*, CAL) yang lurus.</p>

  <details>
  <summary><h3>A. Menggabungkan aset bebas risiko dan aset berisiko</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan linear $E[r_C]$ dan $\sigma_C$ untuk kombinasi bobot $y$ pada portofolio $P$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pasangan $(E[r_C], \sigma_C)$ untuk $y \in [0, 1]$ maupun $y \gt 1$.</p>
  <h4>Poin bahasan</h4>
  <p>Aset bebas risiko: $\sigma_f = 0$ dan $\text{Cov}(r_f, r_P) = 0$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 6–7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_C] = r_f + y(E[r_P] - r_f)$; $\sigma_C = y \cdot \sigma_P$ (untuk $y \ge 0$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bobot $y$ pada portofolio berisiko dan $(1-y)$ pada aset bebas risiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $r_f = 5\%$, $P$ ($11\%, \sigma=12\%$), $y=0{,}6$: $E[r_C] = 5 + 0{,}6(6) = 8{,}6\%$, $\sigma_C = 7{,}2\%$. Latihan: Hitung untuk $y=1{,}2$ (pinjam 20% di $r_f$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bunga pinjaman nyata biasanya lebih tinggi daripada bunga bebas risiko.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Buku 20 Bab 10.C; membentuk garis lurus menuju CAPM.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan suku kovariansi antara aset bebas risiko dan aset berisiko.</p>
  </details>

  <details>
  <summary><h3>B. Persamaan garis CAL dan kemiringan Sharpe</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa kemiringan (*slope*) garis CAL tepat sama dengan *Sharpe Ratio* portofolio $P$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis persamaan CAL dan menafsirkan kemiringannya sebagai harga risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Eliminasi $y = \sigma_C / \sigma_P$ ke persamaan $E[r_C]$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 6–7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_C] = r_f + \left(\dfrac{E[r_P] - r_f}{\sigma_P}\right) \sigma_C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Rasio Sharpe $S_P = (E[r_P]-r_f)/\sigma_P$, lalu gunakan sebagai gradien dari titik potong $(0, r_f)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $r_f=5\%$ dan $P$ ($11\%, \sigma=12\%$), gradien $S_P = 6/12 = 0{,}50$. Latihan: Berapa return target bila investor sanggup menanggung $\sigma_C = 9\%$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kurva utilitas kuadratik lanjutan secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 20.10.C secara geometris; diperluas ke CML di Subbab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $E[r_P]/\sigma_P$ sebagai gradien CAL tanpa mengurangkan $r_f$.</p>
  </details>

  <details>
  <summary><h3>C. Meminjam dana (*leverage*) di atas $y = 1$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan dampak memperbesar return dan risiko sekaligus ketika $y \gt 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[r_C]$ dan $\sigma_C$ saat investor meminjam pada $r_f$ (misal $y=1{,}5$).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep *buying on margin*; kenaikan risiko proporsional dengan *leverage*. Sumber: [S1] Bodie, Kane, & Marcus Ch. 6–7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y = 1{,}5$: $1 - y = -0{,}5$ (meminjam 50% modal).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan premi risiko dan volatilitas oleh faktor $y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $y=1{,}5$ dari data Subbab 5.A: $E[r_C] = 5 + 1{,}5(6) = 14\%$, $\sigma_C = 1{,}5(12) = 18\%$. Latihan: Bandingkan Sharpe Ratio pada $y=0{,}5$, $1{,}0$, dan $1{,}5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup risiko *margin call* saat pasar jatuh tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab pertanyaan bobot di atas 100% dari Bab 2.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira *leverage* menaikkan Rasio Sharpe (padahal tetap konstan!).</p>
  </details>

  <details>
  <summary><h3>D. Portofolio tangen dan Capital Market Line (CML)</h3></summary>
  <p><strong>Catatan:</strong> Memilih CAL paling curam yang menyinggung *efficient frontier*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahwa portofolio tangen memaksimalkan Rasio Sharpe bagi seluruh investor.</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan CAL terbaik dengan CML (ketika seluruh investor sepakat pada portofolio pasar $M$). Sumber: [S1] Bodie, Kane, & Marcus Ch. 6–7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Optimasi: $\max_P \dfrac{E[r_P] - r_f}{\sigma_P}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan Rasio Sharpe dua kandidat portofolio berisiko; pilih yang lebih tinggi sebagai landasan alokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio P1 (Sharpe 0,50) dikalahkan P2 (Sharpe 0,60) di setiap tingkat risiko $\sigma_C$. Latihan: Berapa kelebihan return P2 dibanding P1 pada $\sigma_C = 10\%$?</p>
  <h4>Batas Cakupan</h4>
  <p>Derivasi kalkulus tangen $N$-aset berada di luar cakupan pengantar.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5 langsung ke model keseimbangan CAPM di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih portofolio ber-return lebih tinggi meski Rasio Sharpe-nya lebih rendah.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menentukan alokasi $y$ sesuai target risiko</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komposisi saham dan kas untuk batas risiko $\sigma_{\max}$ investor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang alokasi konkret $y = \sigma_{\max} / \sigma_P$.</p>
  <h4>Poin bahasan</h4>
  <p>Penerjemahan toleransi risiko menjadi persentase alokasi rupiah. Sumber: [S1] Bodie, Kane, & Marcus Ch. 6–7.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$y = \sigma_{\max} / \sigma_P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi batas risiko investor dengan volatilitas portofolio berisiko, lalu alokasikan sisanya ke aset bebas risiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk batas $\sigma_{\max} = 8\%$ dan $P$ ($\sigma=16\%$), alokasikan $y=50\%$ ke $P$ dan 50% ke bebas risiko. Latihan: Ulangi jika modal Rp200jt dan $\sigma_{\max} = 10\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan proses asesmen profil risiko regulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; membuka CAPM di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaruh $y$ lebih dari 1 saat target risiko di bawah $\sigma_P$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Model penetapan harga aset modal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan *Capital Asset Pricing Model* (CAPM) sebagai model keseimbangan yang mengaitkan return harapan suatu aset semata-mata dengan risiko sistematisnya ($\beta$).</p>

  <details>
  <summary><h3>A. Rumus inti CAPM dan premi risiko pasar</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tingkat pengembalian wajar (*required return*) berdasarkan $r_f$, $\beta$, dan $E[r_m] - r_f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus CAPM untuk menilai apakah suatu return wajar bagi risikonya.</p>
  <h4>Poin bahasan</h4>
  <p>Komponen: bunga bebas risiko $r_f$, *equity risk premium* ($E[r_m]-r_f$), dan beta $\beta_i$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_i] = r_f + \beta_i \left(E[r_m] - r_f\right)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung premi risiko pasar terlebih dahulu, kalikan oleh $\beta_i$, baru tambahkan ke $r_f$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $r_f=5\%$, $E[r_m]=12\%$ (ERP 7%), dan $\beta_A=1{,}2$: $E[r_A] = 5 + 1{,}2(7) = 13.40\%$. Latihan: Hitung untuk $\beta = 0{,}8$ dan $\beta = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi CAPM murni mencakup pasar tanpa pajak dan biaya transaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan CML Bab 5; dipakai menilai beta Bab 7 dan SML Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $\beta$ langsung dengan $E[r_m]$ tanpa mengurangkan $r_f$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Menafsirkan nilai Beta ($eta = 1, >1, <1, 0$)</h3></summary>
  <p><strong>Catatan:</strong> Memahami arti sensitivitas pergerakan saham terhadap pasar secara keseluruhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan saham agresif, defensif, netral pasar, dan bebas risiko dari nilai beta.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $\beta_i = \text{Cov}(r_i, r_m) / \sigma_m^2$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta = 1$ (sejalan pasar), $\beta \gt 1$ (agresif), $\beta \lt 1$ (defensif), $\beta = 0$ (tidak berkorelasi pasar).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan perubahan pasar (+10% atau -10%) dengan $\beta$ untuk taksiran reaksi ekspektasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat pasar turun -10%, saham agresif $\beta=1{,}5$ cenderung turun sekitar -15%, sedangkan saham defensif $\beta=0{,}6$ hanya sekitar -6%. Latihan: Beri contoh sektor yang lazim ber-beta rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Beta historis tidak dijamin konstan di masa depan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus Subbab 6.A; dipakai pada portofolio Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan beta dengan volatilitas total $\sigma_i$.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa hanya risiko sistematis yang dibayar pasar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan logika ekonomi bahwa risiko unik tidak memperoleh premi karena dapat didiversifikasi gratis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan mengapa dua saham ber-$\sigma$ sama dapat memiliki $E[r]$ CAPM berbeda.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $\beta$ vs $\sigma$: risiko unik tidak meningkatkan $\beta$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CAPM memberi kompensasi hanya atas $\beta_i$, bukan $\sigma_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa porsi risiko yang berkorelasi dengan pasar ($\rho_{i,m}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saham tambang eksplorasi dengan $\sigma$ tinggi namun tidak berkorelasi pasar ($eta=0{,}3$) hanya menuntut premi rendah di CAPM. Latihan: Jelaskan alasannya dalam 2 kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam praktik, investor kurang terdiversifikasi tetap menanggung risiko unik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali Bab 1.B ke CAPM.</p>
  <h4>Kesalahan umum</h4>
  <p>Menuntut return tinggi di CAPM hanya karena deviasi standar suatu saham tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Asumsi dan keterbatasan praktis CAPM</h3></summary>
  <p><strong>Catatan:</strong> Mencatat batas model satu faktor CAPM agar dipakai secara kritis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan minimal dua keterbatasan CAPM (kesulitan mengamati portofolio pasar sejati, estimasi beta historis).</p>
  <h4>Poin bahasan</h4>
  <p>Kritik Roll (portofolio pasar tak teramati) dan munculnya model multi-faktor. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; kajian kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan rentang beta (misal $\pm 0{,}2$) saat memakai CAPM untuk valuasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menguji biaya ekuitas pada $\beta = 1{,}0$ dan $1{,}2$ memberi rentang return wajar 12,0%–13,4%. Latihan: Mengapa IHSG hanyalah *proxy* portofolio pasar?</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan model Fama-French 3/5 faktor berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; membuka perhitungan beta portofolio di Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai beta satu angka dari internet sebagai kebenaran mutlak.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat biaya ekuitas CAPM</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan perhitungan $E[r_i]$ untuk berbagai tingkat $r_f$ dan ERP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan 4 soal variasi termasuk nilai beta negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi $\beta \in \{-0{,}2, 0, 0{,}7, 1{,}4\}$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_i] = r_f + \beta_i \cdot ERP$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perhatikan tanda minus bila $\beta \lt 0$ (return wajar lebih rendah dari $r_f$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $r_f=5\%, ERP=7\%, \beta=-0{,}2$: $E[r] = 5 - 1{,}4 = 3{,}6\%$ (aset pelindung krisis!). Latihan: Hitung untuk $\beta = 0{,}7$ dan $1{,}4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak dividen dalam CAPM.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; masuk ke Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $E[r_i]$ tidak mungkin berada di bawah $r_f$.</p>
  </details>

  <details>
  <summary><h3>F. Hubungan beta dengan korelasi pasar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa $\beta_i$ merupakan gabungan dari korelasi pasar $\rho_{i,m}$ dan rasio volatilitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\beta_i = \rho_{i,m} (\sigma_i / \sigma_m)$.</p>
  <h4>Poin bahasan</h4>
  <p>Dekomposisi $\beta_i$ dari definisi kovariansi. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta_i = \dfrac{\text{Cov}(r_i, r_m)}{\sigma_m^2} = \rho_{i,m} \dfrac{\sigma_i}{\sigma_m}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan korelasi saham terhadap pasar dengan rasio $\sigma_i / \sigma_m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\sigma_i = 30\%$, $\sigma_m = 15\%$, dan $\rho_{i,m} = 0{,}60$, maka $\beta_i = 0{,}60 \times (30/15) = 1{,}20$. Latihan: Hitung $\beta_i$ bila $\rho_{i,m} = 0{,}40$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup regresi beta empiris.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam definisi Bab 6.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $\sigma_i / \sigma_m$ tanpa mengalikan oleh $\rho_{i,m}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Menghitung beta portofolio</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan sifat aditif linear beta: beta portofolio selalu tepat sama dengan rata-rata tertimbang beta seluruh aset penyusunnya.</p>

  <details>
  <summary><h3>A. Rumus linear beta portofolio</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\beta_p$ tanpa perlu mencari matriks korelasi antar-saham.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\beta_p = \sum w_k \beta_k$ untuk portofolio 2–5 aset.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dengan $\sigma_p$ yang non-linear, $\beta_p$ bersifat **linear**. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta_p = \sum_{k=1}^{N} w_k \beta_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan bobot awal masing-masing aset dengan betanya lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 60% saham A ($\beta=1{,}4$) dan 40% saham B ($\beta=0{,}7$) memberi $\beta_p = 0{,}84 + 0{,}28 = 1{,}12$. Latihan: Tambahkan 20% kas ($eta=0$) dengan mengurangi porsi A dan B proporsional.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regresi OLS estimasi beta individu.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 6 ke portofolio multi-aset; dipakai di Subbab 7.B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba memasukkan korelasi $\rho_{AB}$ ke dalam rumus beta portofolio.</p>
  </details>

  <details>
  <summary><h3>B. Menurunkan beta portofolio dengan aset bebas risiko</h3></summary>
  <p><strong>Catatan:</strong> Mengatur porsi kas untuk mencapai target beta tertentu (misal $\beta_{\text{target}} = 0{,}8$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi $w_p = \beta_{\text{target}} / \beta_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Beta aset bebas risiko selalu tepat $0$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta_C = y \cdot \beta_P + (1 - y)(0) = y \cdot \beta_P$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi beta target dengan beta portofolio berisiko.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\beta_P = 1{,}25$ dan investor menginginkan $\beta_C = 0{,}75$, maka $y = 0{,}75/1{,}25 = 60\%$ saham dan 40% kas. Latihan: Hitung porsi untuk target $\beta_C = 1{,}00$.</p>
  <h4>Batas Cakupan</h4>
  <p>Jika $\beta_{\text{target}} \gt \beta_P$, perlu *leverage*.</p>
  <h4>Keterkaitan</h4>
  <p>Sejalan dengan Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kas memiliki beta sebesar $1$.</p>
  </details>

  <details>
  <summary><h3>C. Mengganti satu saham untuk menyesuaikan beta</h3></summary>
  <p><strong>Catatan:</strong> Mengukur perubahan $\Delta\beta_p$ saat satu posisi ditukar ke saham lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung cepat $\Delta\beta_p = w_k (\beta_{\text{baru}} - \beta_{\text{lama}})$.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip penyesuaian inkremental beta. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta_{p,\text{baru}} = \beta_{p,\text{lama}} + w_k(\beta_{\text{baru}} - \beta_{\text{lama}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung selisih beta saham pengganti dan lama lalu kalikan dengan bobot yang dipindahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menukar 20% portofolio dari $\beta=1{,}5$ ke $\beta=0{,}5$ langsung menurunkan $\beta_p$ sebesar $0{,}2(0{,}5 - 1{,}5) = -0{,}20$. Latihan: Berapa bobot yang perlu ditukar agar $\beta_p$ turun $0{,}30$?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya transaksi dan pajak penjualan.</p>
  <h4>Keterkaitan</h4>
  <p>Praktik langsung pengelolaan risiko sistematis.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung ulang seluruh sepuluh saham ketika hanya satu yang ditukar.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung return CAPM portofolio dari $\beta_p$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan konsistensi antara `CAPM(beta_p)` dan rata-rata tertimbang `CAPM(beta_k)`.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kedua jalur menghasilkan angka identik.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat aditivitas model CAPM. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_f + \beta_p ERP \equiv \sum w_k (r_f + \beta_k ERP)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung melalui $\beta_p$ lalu cocokkan dengan rata-rata tertimbang return CAPM tiap aset.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 7.A ($eta_p=1{,}12$, $r_f=5\%, ERP=7\%$): $5 + 1{,}12(7) = 12{,}84\%$. Latihan: Verifikasi dengan menghitung $E[r_A]$ dan $E[r_B]$ dulu lalu bobot 60/40.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila portofolio memiliki *alpha* non-nol tanpa menambahkannya.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi Subbab 7.A; ditutup latihan Subbab 7.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan kembali $r_f$ pada salah satu jalur.</p>
  </details>

  <details>
  <summary><h3>E. Latihan beta portofolio 4 aset</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan beta gabungan dan penyesuaian kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\beta_p$ untuk campuran 3 saham dan 1 deposito.</p>
  <h4>Poin bahasan</h4>
  <p>Cek $\sum w_k = 1$ dan kisaran hasil $\min\beta \le \beta_p \le \max\beta$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Target ketepatan 2 desimal untuk beta.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis tabel `Aset`, `Bobot`, `Beta`, `Kontribusi Beta`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 30% (1,5), 25% (1,1), 25% (0,8), 20% (0,0) memberi $\beta_p = 0{,}925$. Latihan: Hitung return CAPM portofolio tersebut pada $r_f=5\%, ERP=7\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi beta *real-time*.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; membuka Garis Pasar Sekuritas (SML) di Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah total bobot sama dengan 100%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Garis pasar sekuritas</h2></summary>
<p><strong>Catatan:</strong> Bab ini memvisualisasikan CAPM sebagai Garis Pasar Sekuritas (*Security Market Line*, SML) untuk mendeteksi saham murah (*undervalued*), mahal (*overvalued*), dan menghitung Jensen's Alpha.</p>

  <details>
  <summary><h3>A. Persamaan dan sumbu Garis Pasar Sekuritas (SML)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan SML (sumbu mendatar $\beta$) dari CML (sumbu mendatar $\sigma$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar garis SML mulai dari titik $(0, r_f)$ melewati $(1, E[r_m])$.</p>
  <h4>Poin bahasan</h4>
  <p>Gradien SML adalah premi risiko pasar $ERP = E[r_m] - r_f$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r] = r_f + \beta (E[r_m] - r_f)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai dua titik utama $(0, r_f)$ dan $(1, E[r_m])$, lalu hubungkan lurus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $r_f=5\%$ dan $E[r_m]=12\%$, SML memotong sumbu tegak di 5% dengan kemiringan 7% per unit beta. Latihan: Tentukan posisi titik $(\beta=1{,}2, E[r]=13{,}4\%)$ di garis SML.</p>
  <h4>Batas Cakupan</h4>
  <p>Berbeda dengan CML yang hanya berlaku untuk portofolio efisien penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 5.B dan Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memplot saham individu pada CML lalu mengiranya gagal bila berada di bawah CML.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Jensen's Alpha ($\alpha$)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur selisih antara return harapan/aktual suatu aset terhadap prediksi SML.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\alpha_i = E[r_i] - [r_f + \beta_i(E[r_m] - r_f)]$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi *alpha* positif (di atas SML) dan negatif (di bawah SML). Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha_i = r_i - \left[r_f + \beta_i(r_m - r_f)\right]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dulu return wajar CAPM, lalu kurangkan dari return aktual/proyeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saham A ($\beta=1{,}2$) memberi return 15,0%, sementara CAPM menuntut 13.40%, sehingga $\alpha_A = +1.60\%$. Latihan: Hitung $\alpha$ jika return aktual hanya 12,0%.</p>
  <h4>Batas Cakupan</h4>
  <p>Alpha positif historis belum tentu terulang di masa depan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerjemahkan posisi titik terhadap SML menjadi angka terukur.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurangkan $r_m$ langsung dari $r_i$ tanpa menyesuaikan oleh $\beta_i$.</p>
  </details>

  <details>
  <summary><h3>C. Membaca saham undervalued vs overvalued</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan tanda $\alpha$ menjadi indikasi valuasi relatif terhadap pasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan apakah saham berada di atas SML (*undervalued*) atau di bawah SML (*overvalued*).</p>
  <h4>Poin bahasan</h4>
  <p>Aturan: $\alpha \gt 0$ (murah/menarik); $\alpha \lt 0$ (mahal/hindari); $\alpha = 0$ (harga wajar). Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bandingkan `E[r_proyeksi]` terhadap `E[r_CAPM]`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot titik saham pada grafik SML dan amati apakah di atas atau di bawah garis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saham A ($lpha = +1{,}6\%$) berada di atas SML sehingga tergolong *undervalued* relatif terhadap risikonya. Latihan: Tentukan status saham dengan $\beta=0{,}8$ dan proyeksi return 9% (pada $r_f=5\%, ERP=7\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan rekomendasi jual/beli saham spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kegunaan praktis pada SML Subbab 8.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut saham ber-return tinggi pasti *undervalued* meski betanya jauh lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan kunci CML vs SML dalam satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Menghapus kerancuan paling umum antara kedua garis lurus dalam teori portofolio.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keduanya pada sumbu X, gradien, dan objek yang diplot.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel 4 baris: Sumbu X, Gradien, Objek, dan Kondisi Keseimbangan. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>CML gradien Sharpe; SML gradien ERP.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek dulu apakah soal memberi $\sigma$ (pakai CML) atau $\beta$ (pakai SML).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah saham tunggal hampir selalu berada di bawah CML namun tetap bisa tepat berada di garis SML. Latihan: Isi alasan singkatnya dalam 1 kalimat.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *Security Characteristic Line* (SCL) regresi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci pembedaan Bab 5 dan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memplot beta di sumbu horizontal CML.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menilai tiga saham pada SML</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai wajar, alpha, dan status valuasi tiga saham berbeda beta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi tabel 5 kolom untuk tiga kandidat saham.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi Subbab 8.A–C pada satu pasar acuan. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek apakah $\alpha = 0$ saat titik tepat di garis SML.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung `CAPM`, `Alpha`, dan beri label `Undervalued/Fair/Overvalued`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saham X ($eta=0{,}5$, $r=9\%$, $lpha=+0{,}5\%$); Y ($eta=1{,}0$, $r=12\%$, $lpha=0\%$); Z ($eta=1{,}5$, $r=14\%$, $lpha=-1{,}5\%$). Latihan: Urutkan saham dari paling menarik secara alpha.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya transaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; membuka tabel aset Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan daya tarik hanya dari return nominal (Z=14%) padahal alpha Z negatif.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel hasil dan risiko aset</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan format tabel kerja parameter aset ($E[r]$, $\sigma$, $\beta$, dan $\rho$) sebelum melakukan optimasi *efficient frontier*.</p>

  <details>
  <summary><h3>A. Kolom dasar tabel profil aset</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh angka masukan portofolio dalam satu sumber tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuat tabel berisi `Aset`, `E[r]`, `Sigma`, `Beta`, `Sharpe`, dan `Alpha`.</p>
  <h4>Poin bahasan</h4>
  <p>Format input terstruktur bebas duplikasi. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek konsistensi seluruh angka dalam basis tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Letakkan parameter pasar ($r_f$, $E[r_m]$) di blok kepala tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris Aset A menampilkan `E[r]=14%`, `Sigma=20%`, `Beta=1,2`, `Sharpe=0,45`, `Alpha=+0,6%`. Latihan: Lengkapi baris untuk Aset B dan Kas.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengunduhan data harga otomatis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan data rapi untuk Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur return bulanan dengan volatilitas tahunan di satu baris.</p>
  </details>

  <details>
  <summary><h3>B. Menyusun tabel korelasi mini 3×3</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan hubungan antar-tiga kelas aset dalam matriks simetris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi diagonal utama bernilai `1,00` dan matriks simetris ($ho_{ij} = ho_{ji}$).</p>
  <h4>Poin bahasan</h4>
  <p>Representasi tabel korelasi `Saham`, `Obligasi`, `Kas`. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\rho_{ii} = 1$ dan $-1 \le \rho_{ij} = \rho_{ji} \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi segitiga atas tabel, cerminkan ke segitiga bawah, dan tetapkan diagonal utama `1,00`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Korelasi Saham–Obligasi `0,20`, Saham–Kas `0,00`, Obligasi–Kas `0,00`. Latihan: Temukan galat jika ditulis $\rho_{AB} = 0{,}20$ tapi $\rho_{BA} = 0{,}50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Estimasi sampel korelasi berada di cabang Statistika.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input utama risiko multi-aset.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka selain 1 pada diagonal utama matriks korelasi.</p>
  </details>

  <details>
  <summary><h3>C. Kontrol integritas tabel portofolio</h3></summary>
  <p><strong>Catatan:</strong> Mengecek bobot, satuan persen/desimal, dan kelayakan tanda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan 3 cek cepat sebelum menghitung $\sigma_p$ atau $\beta_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Cek: (1) $\sum w = 1$; (2) $-1 \le \rho \le 1$; (3) $\sigma \ge 0$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh 3 cek wajib lolos tanpa pengecualian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai galat data lebih awal sebelum mengorbankan waktu perhitungan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Nilai $\rho = 1{,}2$ langsung ditolak karena mustahil secara matematis. Latihan: Periksa tabel contoh 3 aset untuk mencari satu kesalahan entri.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup audit data vendor Bloomberg/IDX.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan Bab 10 dan Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melewati pemeriksaan $\rho$ di luar rentang $[-1, 1]$.</p>
  </details>

  <details>
  <summary><h3>D. Menampilkan tabel perbandingan kandidat portofolio</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan 4 komposisi bobot (Konservatif, Moderat, Seimbang, Agresif) sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca *trade-off* kenaikan $E[r_p]$ vs kenaikan $\sigma_p$ dari tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Format 5 kolom: `Profil`, `Bobot A/B`, `E[r]`, `Sigma`, `Sharpe`. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua baris dievaluasi pada $\rho$ dan $r_f$ sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiap profil lalu sorot profil dengan Sharpe tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menggeser porsi A dari 0% ke 100% menaikkan $E[r]$ dari 8% ke 14% namun menaikkan $\sigma$ dari 10% ke 20%. Latihan: Tentukan profil mana ber-Sharpe tertinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas profil psikologis nasabah rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke *efficient frontier* Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan dua profil memakai asumsi korelasi berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun lembar data 3 aset</h3></summary>
  <p><strong>Catatan:</strong> Membangun satu lembar kerja rapi berisi profil aset, korelasi, dan 3 skenario bobot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan seluruh blok input dengan lolos 3 cek integritas.</p>
  <h4>Poin bahasan</h4>
  <p>Dataset: Saham, Obligasi, Kas. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan seluruh angka tahunan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi tabel profil, matriks korelasi, dan ringkasan 3 alokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung $E[r_p]$ dan $\beta_p$ untuk alokasi 60/30/10. Latihan: Hitung Rasio Sharpe ketiga alokasi tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman Python/Excel Solver.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; membuka portofolio efisien Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah jumlah bobot setiap skenario tepat 100%.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Portofolio efisien sederhana</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan bagian kurva *efficient frontier* (di atas MVP) dari bagian tidak efisien (di bawah MVP) serta cara memilih portofolio optimal.</p>

  <details>
  <summary><h3>A. Mengenal batas efisien (Efficient Frontier)</h3></summary>
  <p><strong>Catatan:</strong> Memahami kurva melengkung yang memberi return tertinggi untuk setiap tingkat risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan titik di atas MVP (efisien) dari titik di bawah MVP (tidak efisien).</p>
  <h4>Poin bahasan</h4>
  <p>Pembagian kurva dua aset menjadi lengan atas dan lengan bawah. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Portofolio efisien memiliki $E[r_p] \ge E[r_{\text{MVP}}]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Temukan titik MVP terlebih dahulu; seluruh titik di bawahnya selalu didominasi titik di atasnya pada $\sigma$ yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Bab 3.C ($E[r_{\text{MVP}}] = 8.86\%$, $\sigma_{\text{MVP}} = 9.56\%$), kombinasi 100% B ($8\%, \sigma=10\%$) berada di bawah MVP sehingga tidak efisien! Latihan: Buktikan mengapa 100% B didominasi oleh kombinasi lain.</p>
  <h4>Batas Cakupan</h4>
  <p>Optimasi kuadratik $N$-aset penuh dibahas di mata kuliah lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Memakai hasil MVP Bab 3.C; disambungkan ke CAL Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih titik di lengan bawah kurva dengan anggapan 'aman' padahal ada titik di atasnya ber-return lebih tinggi pada risiko sama.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung titik tangen dua aset (Sharpe maksimal)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan komposisi dua aset berisiko yang memaksimalkan Rasio Sharpe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji beberapa titik bobot di lengan atas untuk mengidentifikasi Sharpe tertinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pencarian maksimum $S(w) = (E[r_p](w) - r_f)/\sigma_p(w)$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Portofolio optimal berisiko $P^*$ memaksimalkan kemiringan garis dari $(0, r_f)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi Rasio Sharpe pada bobot 20%, 40%, 60%, 80%, 100% di sekitar puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $r_f=5\%$, $A(14\%, 20\%)$, $B(8\%, 10\%)$, $\rho=0{,}2$: Sharpe memuncak di sekitar $w_A \approx 45\%$. Latihan: Bandingkan Sharpe pada $w_A = 40\%, 50\%, 60\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus matriks analitik tangen $N$-aset di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 5.D dan Bab 10.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira MVP otomatis sama dengan portofolio ber-Sharpe maksimal.</p>
  </details>

  <details>
  <summary><h3>C. Teorema pemisahan dua dana (Two-Fund Separation)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa semua investor cukup menggabungkan dua instrumen: kas bebas risiko dan portofolio tangen $P^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan langkah alokasi teknis ($P^*$) dari langkah penyesuaian preferensi risiko ($y$).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep klasik Tobin/Sharpe. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap investor memilih kombinasi $y P^* + (1-y) r_f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan dulu $P^*$ terbaik, baru atur $y$ sesuai toleransi risiko tiap investor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Investor konservatif cukup memegang 30% $P^*$ + 70% kas; investor agresif 90% $P^*$ + 10% kas. Latihan: Mengapa investor konservatif tidak perlu mengubah isi saham di dalam $P^*$?</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam praktik, pajak dan larangan pinjaman memodifikasi aturan ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori portofolio Bab 1–10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengubah-ubah komposisi saham di dalam $P^*$ tanpa mengecek apakah Sharpe-nya justru turun.</p>
  </details>

  <details>
  <summary><h3>D. Menilai efisiensi portofolio aktual</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan portofolio yang dimiliki pembaca terhadap titik di *efficient frontier*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali apakah portofolio saat ini memiliki potensi perbaikan return atau penurunan risiko.</p>
  <h4>Poin bahasan</h4>
  <p>Cek posisi terhadap MVP dan $P^*$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Selisih efisiensi diukur lewat peningkatan Sharpe `S_target - S_saat_ini`.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot portofolio saat ini di atas kurva dua aset lalu ukur jarak vertikal atau horizontal ke garis batas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio 100% B (8%, 10%, Sharpe 0,30) dapat ditingkatkan ke kombinasi 20% A / 80% B (return lebih tinggi, risiko lebih rendah!). Latihan: Jelaskan peningkatan tersebut secara tertulis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup biaya transaksi pengalihan portofolio.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kegunaan diagnostik nyata pada teori Markowitz.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan portofolio berada di bawah MVP hanya karena tidak nyaman menambah sedikit saham.</p>
  </details>

  <details>
  <summary><h3>E. Latihan singkat memetakan 5 titik frontier</h3></summary>
  <p><strong>Catatan:</strong> Menggambar sketsa kurva dari 5 pasangan $(\sigma_p, E[r_p])$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi MVP, lengan efisien, dan titik ber-Sharpe tertinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel 5 bobot ($0\%, 25\%, 50\%, 75\%, 100\%$). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek apakah $\sigma_{\text{MVP}} \lt \min(\sigma_A, \sigma_B)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Plot kelima titik pada sumbu $(\sigma, E[r])$ lalu tandai titik paling kiri dan paling curam dari $r_f$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\rho=0{,}2$, titik paling kiri berada di sekitar $w_A = 17{,}65\%$ ($\sigma = 9{,}69\%$). Latihan: Ulangi pemetaan dengan $\rho = 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memerlukan perangkat lunak grafik khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; masuk ke katalog kesalahan umum Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan titik secara garis lurus alih-alih lengkungan halus ke kiri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum portofolio</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengumpulkan lima jebakan paling sering dalam teori portofolio dan CAPM agar pembaca terhindar dari salah alokasi maupun salah hitung.</p>

  <details>
  <summary><h3>A. Merata-ratakan risiko secara linear</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan fatal $\sigma_p = w_A\sigma_A + w_B\sigma_B$ ketika $\rho \lt 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi dan memperbaiki angka $\sigma_p$ yang terlalu tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Pengingat bahwa linearitas hanya berlaku untuk $E[r_p]$ dan $\beta_p$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_p \le w_A\sigma_A + w_B\sigma_B$ (kesamaan hanya bila $\rho = +1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu periksa adanya suku kovariansi $2 w_A w_B \rho \sigma_A \sigma_B$ dan akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 50/50 ($\sigma=20\%, 10\%, ho=0{,}2$), rumus linear keliru memberi 15,00% (padahal 12,04%). Latihan: Tunjukkan koreksi langkah per langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada bobot non-negatif.</p>
  <h4>Keterkaitan</h4>
  <p>Mengulang peringatan Bab 3 secara diagnostik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sifat linear berlaku seragam untuk semua parameter portofolio.</p>
  </details>

  <details>
  <summary><h3>B. Mencampur CML dan SML</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ketika harus memakai deviasi standar total $\sigma$ versus beta sistematis $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi salah pilih rumus ketika menilai saham individu vs portofolio efisien.</p>
  <h4>Poin bahasan</h4>
  <p>CML $\leftrightarrow$ $\sigma$ (portofolio terdiversifikasi); SML $\leftrightarrow$ $\beta$ (semua aset). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jangan memasukkan $\sigma$ ke rumus CAPM atau $\beta$ ke rumus Sharpe.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek label sumbu horizontal dan parameter yang tersedia di soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menghitung return wajar saham tunggal menggunakan $r_f + \sigma_i(ERP)$ adalah salah kaprah karena memakai $\sigma$, bukan $\beta$. Latihan: Perbaiki dua contoh pernyataan keliru serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Rasio Treynor memakai $\beta$, berbeda dari Sharpe yang memakai $\sigma$.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci Bab 5 & Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyebut saham ber-volatilitas tinggi otomatis wajib memberi return tinggi.</p>
  </details>

  <details>
  <summary><h3>C. Mengira banyak saham = pasti terdiversifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menangkap *false diversification* ketika seluruh saham berasal dari satu sektor sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan bahwa 20 saham ber-$ho = 0{,}85$ tetap menyimpan risiko sangat tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Kualitas diversifikasi ditentukan oleh korelasi, bukan sekadar jumlah emiten. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah variansi portofolio bobot sama saat $N\to\infty$ adalah rata-rata kovariansi $\bar{\text{Cov}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa sebaran sektor, negara, dan kelas aset di dalam portofolio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memegang 10 saham bank berbeda memiliki risiko sistematis dan sektoral hampir serupa saat suku bunga melonjak. Latihan: Sebutkan 3 kelas aset ber-korelasi rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas korelasi antar-reksa dana spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat Bab 1.B dan Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk puluhan saham sektor serupa dan menganggap risiko sudah hilang.</p>
  </details>

  <details>
  <summary><h3>D. Lupa mengurangkan $r_f$ pada premi risiko</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa rumus CAPM dan Sharpe agar premi risiko selalu bersih dari $r_f$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi lonjakan angka return wajar atau Sharpe yang terlalu besar.</p>
  <h4>Poin bahasan</h4>
  <p>Cek: `ERP = E[r_m] - r_f` (bukan `E[r_m]` saja). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_i] = r_f + \beta_i(E[r_m] - r_f)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan apakah hasil untuk $\beta = 1$ tepat sama dengan $E[r_m]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika salah menulis $5 + 1(12) = 17\%$ (seharusnya 12%), uji $\beta=1$ langsung mengungkap kesalahan! Latihan: Uji kesalahan serupa pada Rasio Sharpe.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada pengecualian.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keakuratan Bab 5–8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima return CAPM 17% untuk $\beta=1$ saat return pasar hanya 12%.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit portofolio 5 poin</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pencegahan Bab 11.A–D ke dalam satu audit cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa satu rancangan portofolio dalam dua menit.</p>
  <h4>Poin bahasan</h4>
  <p>Lima poin: (1) $\sum w=1$, (2) $\sigma_p$ pakai $\rho$ & akar, (3) CML vs SML tepat, (4) $r_f$ terkurang, (5) diversifikasi lintas sektor. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor audit = jumlah poin lolos dari 5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang tiap poin sebelum mengambil keputusan alokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembar kerja yang lolos 5/5 siap dipakai pada studi kasus dana pensiun Bab 18. Latihan: Audit satu rancangan portofolio contoh.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan nasihat investasi berlisensi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; membuka latihan Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyetujui alokasi tanpa mengecek jumlah bobot dan korelasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan hasil portofolio</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan perhitungan $E[r_p]$, $\sigma_p$, MVP, dan bobot target dari berbagai nilai korelasi.</p>

  <details>
  <summary><h3>A. Soal $E[r_p]$ dan $\sigma_p$ dua aset</h3></summary>
  <p><strong>Catatan:</strong> Melatih kecepatan dan ketepatan satuan desimal pada rumus inti Markowitz.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $E[r_p]$ dan $\sigma_p$ untuk tiga variasi bobot.</p>
  <h4>Poin bahasan</h4>
  <p>Data: A ($16\%, \sigma=24\%$) dan B ($9\%, \sigma=12\%$), $\rho=0{,}25$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_p] = \sum w_k E[r_k]$; $\sigma_p = \sqrt{w_A^2\sigma_A^2 + w_B^2\sigma_B^2 + 2w_Aw_B\rho\sigma_A\sigma_B}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kerjakan dalam desimal 4–6 digit, baru konversi ke persen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada 50/50: $E[r_p] = 12{,}50\%$, $\sigma_p = \sqrt{0{,}0144+0{,}0036+0{,}0036} = \sqrt{0{,}0216} = 14{,}70\%$. Latihan: Hitung ulang untuk 30/70.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum melibatkan aset bebas risiko.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2–3; dilanjutkan MVP di Subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menarik akar kuadrat dari $0{,}0216$.</p>
  </details>

  <details>
  <summary><h3>B. Soal mencari bobot MVP</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan rumus $w_A^{\text{MVP}}$ dan pembuktian $\sigma_{\text{MVP}} \lt \min(\sigma_A, \sigma_B)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan bobot risiko minimum secara eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Dua kasus: $\rho = 0$ dan $\rho = 0{,}25$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$w_A^{\text{MVP}} = (\sigma_B^2 - \rho\sigma_A\sigma_B)/(\sigma_A^2+\sigma_B^2-2\rho\sigma_A\sigma_B)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah bobot jatuh dalam $[0, 1]$ sebelum menghitung $\sigma_{\text{MVP}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk data Subbab 12.A ($ho=0{,}25$): $w_A = (0{,}0144-0{,}0072)/(0{,}0576+0{,}0144-0{,}0144) = 0{,}0072/0{,}0576 = 12{,}50\%$. Latihan: Hitung $\sigma_{\text{MVP}}$ dan $E[r_{\text{MVP}}]$ pada bobot itu.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas bobot maksimum per emiten.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.C; dilanjutkan CAL di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah tanda minus pada pembilang rumus MVP.</p>
  </details>

  <details>
  <summary><h3>C. Soal alokasi CAL dengan $r_f$</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan portofolio berisiko dengan kas untuk target risiko tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $y$, $E[r_C]$, dan Rasio Sharpe gabungan.</p>
  <h4>Poin bahasan</h4>
  <p>Penentuan porsi kas dan *leverage* ringan. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$y = \sigma_{\text{target}} / \sigma_P$; $E[r_C] = r_f + y(E[r_P]-r_f)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi bahwa Sharpe portofolio gabungan sama persis dengan Sharpe $P$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $P$ ($12{,}5\%, \sigma=14{,}7\%$), $r_f=5\%$, target $\sigma=10\%$: $y=68{,}03\%$, $E[r_C]=10{,}10\%$, Sharpe $=0{,}510$. Latihan: Ulangi untuk target $\sigma=18\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan bunga pinjaman sama dengan $r_f$.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 5; kunci dibahas di Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira Sharpe ikut naik saat memakai *leverage*.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan kunci terhitung</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan verifikasi angka tiap langkah untuk seluruh latihan Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencocokkan nilai suku variansi dan suku kovariansi satu per satu.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci toleransi $\pm 0{,}05\%$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek batas $|w_A\sigma_A - w_B\sigma_B| \le \sigma_p \le w_A\sigma_A + w_B\sigma_B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan ketiga suku di dalam akar terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada latihan Subbab 12.A (30/70): $E[r_p]=11{,}10\%$, $\sigma_p = \sqrt{0{,}005184+0{,}007056+0{,}003024} = 12{,}35\%$. Latihan: Verifikasi nilai MVP Subbab 12.B.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi Bab 12; dirangkum di Subbab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Melihat hasil akhir tanpa mengecek apakah tiga suku dalam akar sudah benar.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi penguasaan mean-variance</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kesiapan masuk ke bank latihan CAPM & SML Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali galat satuan atau korelasi sebelum lanjut.</p>
  <h4>Poin bahasan</h4>
  <p>Target ketuntasan $\ge 80\%$ benar. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang Bab 3.D bila masih terjadi galat persen vs desimal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Siap masuk Bab 13 bila seluruh 3 jenis soal Bab 12 lulus dengan cek batas. Latihan: Tulis satu contoh korelasi negatif dan selesaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penilaian daring.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12; membuka latihan CAPM Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Lanjut ke Bab 13 saat masih ragu membedakan $\sigma^2$ dan $\sigma$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan model aset modal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan perhitungan CAPM, $\beta_p$, Jensen's Alpha, dan klasifikasi valuasi pada garis SML.</p>

  <details>
  <summary><h3>A. Soal CAPM return wajar</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan $E[r_i]$ untuk 4 nilai beta berbeda termasuk beta defensif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal CAPM dengan cepat tanpa lupa mengurangkan $r_f$.</p>
  <h4>Poin bahasan</h4>
  <p>Pasar: $r_f = 5{,}5\%$, $E[r_m] = 12{,}5\%$ ($ERP = 7{,}0\%$). Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E[r_i] = 5{,}5\% + \beta_i(7{,}0\%)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji hasil pada $\beta=1$ harus tepat $12{,}5\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\beta=1{,}3 \to 14{,}6\%$; $\beta=0{,}6 \to 9{,}7\%$. Latihan: Hitung untuk $\beta=0{,}0$ dan $\beta=1{,}8$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak dividen.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 6; dilanjutkan beta portofolio di Subbab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $12{,}5\%$ alih-alih $7{,}0\%$ sebagai pengali beta.</p>
  </details>

  <details>
  <summary><h3>B. Soal beta portofolio dan target beta</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\beta_p$ gabungan 3 saham + kas serta mengatur porsi kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal penyesuaian beta secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi *long-only* 4 posisi. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta_p = \sum w_k \beta_k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek $\sum w_k = 1$ dan pastikan kas diberi beta `0,0`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 40% (1,5) + 30% (1,0) + 20% (0,5) + 10% kas (0) $= 1{,}00$. Latihan: Berapa porsi kas yang dibutuhkan untuk menurunkan $\beta_p$ menjadi 0,80?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas *hedging* futures indeks.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 7; dilanjutkan alpha di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menormalkan ulang bobot saham saat menambah porsi kas.</p>
  </details>

  <details>
  <summary><h3>C. Soal Jensen's Alpha dan status SML</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai alpha dan label *undervalued/overvalued* tiga saham.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeringkat daya tarik aset berdasarkan alpha bukan return mentah.</p>
  <h4>Poin bahasan</h4>
  <p>Data: $r_f=5{,}5\%, ERP=7\%$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha_i = r_i - E[r_{\text{CAPM}}]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung `CAPM` terlebih dahulu, baru cari selisihnya terhadap return proyeksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saham P ($eta=0{,}8$, $r=12\%$): CAPM = 11,1%, $\alpha = +0{,}9\%$ (*undervalued*). Latihan: Tentukan alpha untuk Q ($eta=1{,}4$, $r=14\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan jaminan return aktual masa depan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 8; kunci penuh di Subbab 13.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap return Q (14%) lebih baik daripada P (12%) padahal alpha Q negatif.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi kunci CAPM</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa langkah hitung seluruh soal Bab 13 termasuk uji $\beta=1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada kesalahan tanda pada alpha positif vs negatif.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci lengkap toleransi $\pm 0{,}05\%$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek: bila $\alpha \gt 0$, maka titik berada di atas garis SML.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan return proyeksi vs return CAPM secara berdampingan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Latihan Q Subbab 13.C: CAPM $= 5{,}5 + 1{,}4(7) = 15{,}3\%$, sehingga $\alpha = 14 - 15{,}3 = -1{,}3\%$ (*overvalued*). Latihan: Verifikasi $\beta_p$ Subbab 13.B terhadap CAPM.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup verifikasi Bab 13; dirangkum di Subbab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik pengurangan menjadi `CAPM - aktual` sehingga tanda alpha terbalik.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan penguasaan CAPM & SML</h3></summary>
  <p><strong>Catatan:</strong> Menyimpulkan pembedaan peran $\sigma$, $\beta$, Sharpe, dan Alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum kapan menggunakan masing-masing indikator.</p>
  <h4>Poin bahasan</h4>
  <p>Sintesis singkat 4 indikator utama. Sumber: [S1] Bodie, Kane, & Marcus Ch. 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada kerancuan antara CML dan SML sebelum masuk soal cerita Bab 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sharpe menilai total portofolio; Alpha menilai keunggulan di atas risiko sistematis CAPM. Latihan: Tulis 1 kalimat perbedaan keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ujian daring.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; membuka soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai beta untuk menilai risiko total portofolio satu saham.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita memilih komposisi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan tujuan dan batas risiko investor nyata ke dalam pilihan komposisi portofolio yang dapat dipertanggungjawabkan.</p>

  <details>
  <summary><h3>A. Membaca profil risiko investor dari cerita</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak target return, batas risiko $\sigma_{\max}$, dan horizon waktu dari narasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah kebutuhan kualitatif menjadi kendala kuantitatif.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga profil: konservatif ($\sigma \le 7\%$), moderat ($\sigma \le 12\%$), agresif ($\sigma \le 18\%$). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tulis syarat $E[r_C] \ge r_{\text{target}}$ dan $\sigma_C \le \sigma_{\max}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pisahkan keinginan (target return) dari batas tahan rugi ($\sigma_{\max}$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dana kuliah anak 4 tahun lagi hanya tahan $\sigma \le 7\%$ dengan $P$ ($11\%, \sigma=12\%$) dan kas $5\%$. Latihan: Hitung bobot maksimum $y$ pada $P$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan asesmen penasihat keuangan bersertifikat.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 5.E ke kasus nyata; dihitung di Subbab 14.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa target return tinggi tanpa melihat batas risiko $\sigma_{\max}$.</p>
  </details>

  <details>
  <summary><h3>B. Memilih komposisi saham, obligasi, dan kas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $E[r_C]$, $\sigma_C$, dan Sharpe untuk dua kandidat alokasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua usulan komposisi secara objektif.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kesesuaian terhadap kendala Subbab 14.A. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan $\sigma_C \le \sigma_{\max}$ sebelum membandingkan return.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tolak kandidat yang melewati batas risiko meskipun returnnya paling tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas $\sigma \le 7\%$, $y = 7/12 = 58{,}3\%$ $P$ + 41,7% kas memberi $E[r_C] = 8{,}5\%$. Latihan: Bandingkan dengan opsi 100% obligasi ($8\%, \sigma=6\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan pajak kupon obligasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan Subbab 14.A; dirangkum pada Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alokasi yang melebihi batas risiko hanya demi tambahan 0,5% return.</p>
  </details>

  <details>
  <summary><h3>C. Menilai kesesuaian terhadap ekspektasi CAPM</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah portofolio terpilih memberi premi sepadan terhadap risikonya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek $\beta_p$ dan membandingkan return ekspektasi terhadap SML.</p>
  <h4>Poin bahasan</h4>
  <p>Uji kewajaran imbal hasil vs risiko sistematis. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hitung $\alpha_p = E[r_p] - [r_f + \beta_p ERP]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tidak ada aset ber-alpha sangat negatif yang membebani portofolio.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\beta_p = 0{,}6$ dengan $r_f=5\%, ERP=7\%$, return wajar minimal $9{,}2\%$. Latihan: Hitung apakah proyeksi $8{,}5\%$ pada Subbab 14.B punya alpha negatif atau perlu revisi.</p>
  <h4>Batas Cakupan</h4>
  <p>Bergantung pada asumsi ERP yang digunakan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan sudut pandang Mean-Variance dan CAPM.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melihat $\sigma_p$ tanpa memeriksa return wajarnya di SML.</p>
  </details>

  <details>
  <summary><h3>D. Menulis memo rekomendasi alokasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan 1 paragraf yang jelas untuk investor awam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyampaikan komposisi, ekspektasi return, batas risiko, dan disiplin *rebalancing*.</p>
  <h4>Poin bahasan</h4>
  <p>Komunikasi tanpa jargon berlebihan. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cantumkan: bobot akhir, $E[r_C]$, $\sigma_C$, Sharpe, dan pesan risiko.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sebutkan secara jujur bahwa hasil aktual bisa naik atau turun di sekitar $E[r_C]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Alokasi 58% portofolio berisiko dan 42% instrumen kas memenuhi batas risiko 7% dengan ekspektasi return 8,5%/thn.' Latihan: Tulis memo serupa untuk investor agresif.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan kontrak penasihatan hukum.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keputusan Bab 14; dicek ulang di Subbab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjanjikan angka $E[r_C]$ sebagai hasil pasti setiap tahun.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa skenario penurunan pasar (-2 sigma)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan $\sigma_C = 7\%$ menjadi perkiraan kerugian tahunan buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kisaran $E[r_C] - 2\sigma_C$ untuk menguji kesiapan psikologis investor.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi kasar rentang 95% (asumsi normal). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\text{buruk}} \approx E[r_C] - 2\sigma_C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung dalam persen maupun dalam rupiah agar investor benar-benar memahami risikonya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $E[r]=8{,}5\%$ dan $\sigma=7\%$, tahun buruk $-2\sigma$ berarti $8{,}5 - 14 = -5{,}5\%$ (Rp5,5jt per Rp100jt). Latihan: Hitung untuk portofolio agresif ($13\%, \sigma=18\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi nyata memiliki risiko ekor ekstrem di luar $2\sigma$.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; membuka taksiran risiko cepat Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyembunyikan angka kerugian skenario buruk dalam presentasi alokasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir risiko portofolio</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menaksir cepat rentang $\sigma_p$ dan memeriksa kewajaran risiko portofolio tanpa selalu menghitung dari nol.</p>

  <details>
  <summary><h3>A. Batas atas dan batas bawah cepat $\sigma_p$</h3></summary>
  <p><strong>Catatan:</strong> Menjepit nilai $\sigma_p$ di antara selisih dan jumlah bobot risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan hasil hitung $\sigma_p$ selalu logis.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas batas $|w_A\sigma_A - w_B\sigma_B| \le \sigma_p \le w_A\sigma_A + w_B\sigma_B$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas bawah dicapai pada $\rho=-1$; batas atas pada $\rho=+1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua batas secara mental sebelum memakai kalkulator.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk 50/50 ($\sigma=20\%, 10\%$), $\sigma_p$ wajib berada di antara 5% dan 15%. Latihan: Tentukan rentang untuk 80/20.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti perhitungan eksak bila $\rho$ diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pengaman aritmetika Bab 3 & Bab 12.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil $\sigma_p = 18\%$ untuk data 50/50 di atas.</p>
  </details>

  <details>
  <summary><h3>B. Taksiran cepat pada korelasi nol</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rumus Pythagoras sederhana $\sqrt{(w_A\sigma_A)^2 + (w_B\sigma_B)^2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung risiko dua aset tak berkorelasi secara instan.</p>
  <h4>Poin bahasan</h4>
  <p>Suku silang hilang saat $\rho = 0$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_p(\rho=0) = \sqrt{(w_A\sigma_A)^2 + (w_B\sigma_B)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tripel Pythagoras bila angkanya cocok (misal 6, 8 $\to$ 10).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $w_A\sigma_A = 6\%$ dan $w_B\sigma_B = 8\%$ pada $\rho=0$, maka $\sigma_p = 10\%$ tepat! Latihan: Taksir risiko bila $w_A\sigma_A = 12\%$ dan $w_B\sigma_B = 5\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya eksak saat $\rho = 0$.</p>
  <h4>Keterkaitan</h4>
  <p>Alat estimasi cepat bagi analisis awal.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa $\rho = 0$ tidak berarti $\sigma_p = 0$.</p>
  </details>

  <details>
  <summary><h3>C. Uji dampak penambahan $N$ saham setara</h3></summary>
  <p><strong>Catatan:</strong> Mengamati rumus sederhana $\sigma_p = \sigma / \sqrt{N}$ saat aset saling bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menunjukkan hasil cepat penyebaran modal ke 4, 9, dan 16 saham independen.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan risiko tidak linear ($1/\sqrt{N}$). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $\rho=0$ dan bobot sama: $\sigma_p = \sigma / \sqrt{N}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan penurunan dari $N=1\to 4$ (turun 50%) vs $N=16\to 25$ (hanya turun sedikit).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 4 saham bebas ber-$\sigma=20\%$ memiliki $\sigma_p = 20/2 = 10\%$; 16 saham memiliki $5\%$. Latihan: Hitung untuk 9 saham.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada pasar nyata dengan $\rho \gt 0$, batas bawah tidak turun ke nol.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan intuisi Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan jumlah saham selalu memotong risiko menjadi setengahnya.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir kerugian terburuk 1 tahun ($-2\sigma$)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah persen volatilitas menjadi angka rupiah nyata yang bisa dirasakan investor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengkomunikasikan risiko secara konkret dalam rupiah.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi $\sigma_p(\%)$ ke rupiah pada modal $V_0$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Fluktuasi } 1\sigma = V_0 \cdot \sigma_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan total modal dengan $2\sigma_p$ untuk taksiran tekanan pasar buruk.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada modal Rp500jt dan $\sigma_p = 12\%$, rentang $1\sigma$ adalah $\pm$Rp60jt dan $2\sigma$ sekitar $\pm$Rp120jt. Latihan: Hitung untuk modal Rp1 miliar dan $\sigma_p = 15\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan jaminan batas rugi maksimum absolut.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 14.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menyebut 'risiko moderat' tanpa menerjemahkannya ke nilai rupiah.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat cek kewajaran risiko</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah klaim volatilitas suatu produk realistis dibanding aset penyusunnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak angka risiko yang secara matematis mustahil.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga uji cepat batas bawah/atas. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan batas Subbab 15.A.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan klaim laporan terhadap rentang matematis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim portofolio 50% saham ($\sigma=20\%$) + 50% kas ($\sigma=0\%$) hanya berisiko 5% adalah salah (seharusnya tepat 10%!). Latihan: Periksa dua klaim risiko serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan audit data produk.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; membuka kajian mendalam korelasi Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Percaya bahwa mencampur kas bisa memotong risiko lebih rendah dari proporsi bobot aset berisikonya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Penyebaran dan korelasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara komparatif efek korelasi pada diversifikasi lintas kelas aset (saham, obligasi, emas/komoditas) dan lintas negara.</p>

  <details>
  <summary><h3>A. Diversifikasi lintas kelas aset utama</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hubungan historis saham terhadap obligasi pemerintah dan instrumen kas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa campuran saham–obligasi menjadi tulang punggung portofolio modern.</p>
  <h4>Poin bahasan</h4>
  <p>Karakteristik $\rho$ rendah atau negatif moderat antar kelas aset utama. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; fokus pada struktur korelasi antar-kelas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek korelasi antar kelas aset sebelum merancang alokasi strategis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penurunan suku bunga saat resesi sering mengangkat harga obligasi ketika saham jatuh, membantu meredam $\sigma_p$. Latihan: Sebutkan kapan korelasi saham–obligasi dapat berubah positif.</p>
  <h4>Batas Cakupan</h4>
  <p>Korelasi tidak bersifat permanen sepanjang seluruh rezim inflasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4 ke kelas aset nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh aset keuangan selalu berkorelasi konstan sepanjang waktu.</p>
  </details>

  <details>
  <summary><h3>B. Diversifikasi internasional dan risiko kurs</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan manfaat korelasi rendah lintas negara dengan dampak fluktuasi nilai tukar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyebutkan bahwa volatilitas kurs menambah suku risiko baru pada aset asing.</p>
  <h4>Poin bahasan</h4>
  <p>Aset asing memiliki dua sumber gerak: harga lokal + kurs. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan return IDR dari Buku 20 Bab 6.F: $(1+r_{\text{USD}})(1+\Delta\text{USD/IDR})-1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pertimbangkan korelasi aset asing *dan* korelasi mata uangnya terhadap rupiah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat krisis global, penguatan USD terhadap IDR sering justru menjadi peredam kerugian bagi investor berbasis rupiah. Latihan: Jelaskan dampak sebaliknya jika rupiah menguat tajam.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas instrumen derivatif lindung nilai kurs (milik Buku Derivatif).</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas cakupan diversifikasi Bab 16.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan risiko mata uang saat menghitung $\sigma_p$ saham global.</p>
  </details>

  <details>
  <summary><h3>C. Batas bawah risiko akibat korelasi rata-rata $\bar{\rho}$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan rumus aproksimasi risiko portofolio besar saat $N \to \infty$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa risiko tidak pernah menyentuh nol di pasar saham.</p>
  <h4>Poin bahasan</h4>
  <p>Limit $N \to \infty$ pada portofolio bobot sama: $\sigma_p \to \sigma \sqrt{\bar{\rho}}$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\sigma_p^2 = \dfrac{\bar{\sigma}^2}{N} + \dfrac{N-1}{N} \bar{\rho} \bar{\sigma}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $N=1, 10, 100$ untuk melihat dominasi suku korelasi $\bar{\rho}\bar{\sigma}^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $\bar{\sigma}=20\%$ dan $\bar{\rho}=0{,}25$, bahkan dengan 1000 saham pun $\sigma_p$ tidak akan turun di bawah $20\sqrt{0{,}25} = 10\%$! Latihan: Hitung batas bawah bila $\bar{\rho} = 0{,}36$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi bobot sama dan rata-rata variansi seragam.</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan secara matematis Bab 1.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira memperbanyak saham menjadi 100 emiten menghapus seluruh risiko pasar.</p>
  </details>

  <details>
  <summary><h3>D. Menyeimbangkan ulang (*rebalancing*) menjaga korelasi manfaat</h3></summary>
  <p><strong>Catatan:</strong> Menjaga agar *drift* saham tidak merusak proporsi diversifikasi awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali dampak *drift* terhadap lonjakan $\sigma_p$ dan $\beta_p$.</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan antara *drift* Buku 20 Bab 5.B dengan risiko portofolio. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila bobot saham naik dari 60% ke 75% akibat reli, $\sigma_p$ ikut naik melampaui rencana.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan jadwal *rebalancing* (tahunan atau ambang $\pm 5\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengembalikan 75/25 kembali ke 60/40 memaksa investor menjual sebagian aset mahal dan membeli aset yang tertinggal. Latihan: Hitung kenaikan $\beta_p$ bila saham ($eta=1{,}2$) bergeser dari 50% ke 70%.</p>
  <h4>Batas Cakupan</h4>
  <p>Perlu mempertimbangkan biaya transaksi dan pajak.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 20 ke disiplin pengelolaan risiko Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan portofolio konservatif berubah diam-diam menjadi agresif karena *drift*.</p>
  </details>

  <details>
  <summary><h3>E. Latihan dampak perubahan $\bar{\rho}$ pada 10 saham</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $\sigma_p$ dari rumus aproksimasi Subbab 16.C pada kondisi tenang vs krisis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan lonjakan risiko portofolio saat korelasi melompat.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $\bar{\rho} = 0{,}20$ vs $\bar{\rho} = 0{,}70$ untuk $N=10, \bar{\sigma}=20\%$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7; [S2] Markowitz (1952).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gunakan $\sigma_p = \sqrt{\bar{\sigma}^2/N + ((N-1)/N)\bar{\rho}\bar{\sigma}^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua nilai dan nyatakan persen lonjakan risikonya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada tenang ($ar{ho}=0{,}20$): $\sigma_p = 9{,}38\%$; saat krisis ($ar{ho}=0{,}70$): $\sigma_p = 16{,}37\%$! Latihan: Hitung ulang untuk $N=20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi konseptual.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; mengarah ke sintesis Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan korelasi saat menghitung cadangan risiko.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan hasil dan risiko</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh metrik buku — $E[r_p]$, $\sigma_p$, MVP, Sharpe, $\beta_p$, CAPM, dan Alpha — ke dalam satu lembar evaluasi komprehensif.</p>

  <details>
  <summary><h3>A. Matriks lima indikator utama portofolio</h3></summary>
  <p><strong>Catatan:</strong> Memetakan fungsi $E[r_p]$, $\sigma_p$, Sharpe, $\beta_p$, dan Jensen's Alpha.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan apa yang diukur masing-masing indikator dan kapan dipakai.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan risiko total ($\sigma$, Sharpe) vs risiko sistematis ($\beta$, Alpha). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; tabel sintesis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan pasangan Sharpe + Alpha untuk evaluasi paling menyeluruh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Portofolio terdiversifikasi penuh dievaluasi terbaik dengan Sharpe; satu saham/strategi satelit dievaluasi dengan Alpha. Latihan: Pilih dua indikator utama untuk dana pensiun.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rasio Sortino atau *Information Ratio*.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Bab 1–16; diterapkan di Subbab 17.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap Alpha dan Sharpe selalu memberikan peringkat yang sama persis.</p>
  </details>

  <details>
  <summary><h3>B. Alur kerja 6 langkah merancang portofolio dasar</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis langkah demi langkah dari tujuan hingga alokasi akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan seluruh proses perancangan tanpa melewatkan satu pun uji kelayakan.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah: (1) profil & batas $\sigma_{\max}$, (2) data aset & $\rho$, (3) cek MVP & frontier, (4) pilih $P^*$ (Sharpe), (5) campur kas $y$, (6) cek $\beta_p$ & skenario $-2\sigma$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Semua 6 langkah terdokumentasi di satu lembar kerja.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang tiap langkah berurutan sebelum mengeksekusi alokasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Alur 6 langkah memastikan portofolio bukan hanya tinggi return, tetapi juga tahan uji skenario buruk. Latihan: Tandai risiko bila langkah (6) dilewati.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti jasa perencana keuangan berizin.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prosedur langsung untuk kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memilih bobot dari perasaan lalu mencari pembenaran angka belakangan.</p>
  </details>

  <details>
  <summary><h3>C. Uji konsistensi antar-indikator</h3></summary>
  <p><strong>Catatan:</strong> Menangkap kesalahan hitung lewat empat aturan logis universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa hasil akhir portofolio dalam 30 detik.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan: (1) $\sum w=1$, (2) batas $\sigma_p$, (3) Sharpe konstan sepanjang CAL, (4) $\alpha=0$ di SML. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pelanggaran satu aturan saja menandakan adanya salah hitung.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan empat uji ini sebelum mempresentasikan hasil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika menambah porsi kas mengubah Rasio Sharpe portofolio gabungan, pasti ada galat rumus $E[r_C]$ atau $\sigma_C$. Latihan: Temukan kesalahan pada 2 klaim metrik buatan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian untuk biaya pinjaman lebih tinggi dari $r_f$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga mutu hitungan akhir.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan tabel metrik tanpa cek konsistensi.</p>
  </details>

  <details>
  <summary><h3>D. Latihan kartu skor gabungan dua portofolio</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kelima indikator sekaligus untuk dua portofolio kandidat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keduanya secara objektif pada satu tabel.</p>
  <h4>Poin bahasan</h4>
  <p>Format *scorecard* 5 metrik berdampingan. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan kedua kandidat dievaluasi dengan $r_f$ dan $E[r_m]$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri simpulan 2 kalimat yang menyebut keunggulan masing-masing kandidat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Membandingkan 60/40 vs 80/20 pada data aset A dan B lengkap dengan $E[r], \sigma$, Sharpe, $\beta$, dan Alpha. Latihan: Tentukan mana yang terbaik untuk batas $\sigma \le 13\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pajak dividen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan format kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $r_f$ berbeda antar kandidat.</p>
  </details>

  <details>
  <summary><h3>E. Persiapan input kajian kasus dana pensiun</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan asumsi akhir ($r_f$, $E[r_m]$, profil aset, dan batas risiko) untuk Bab 18.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan data sebelum eksekusi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Blok parameter standar dana pensiun 20 tahun. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan seluruh asumsi berada dalam basis tahunan efektif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Simpan seluruh angka pada satu blok parameter referensi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $r_f=5\%$, $E[r_m]=12\%$, Saham ($14\%, 20\%, \beta=1{,}2$), Obligasi ($8\%, 10\%, \beta=0{,}3$), $\rho=0{,}20$. Latihan: Cek apakah kedua aset tepat di garis SML.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup kewajiban liabilitas aktuaria pensiun (dibahas di Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; membuka kajian kasus Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan asumsi return historis jangka pendek 1 tahun untuk rencana 20 tahun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus alokasi dana pensiun</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh perangkat Buku 21 — mean-variance, MVP, CAL, Sharpe, beta portofolio, SML, dan uji $-2\sigma$ — pada rancangan alokasi dana pensiun jangka panjang.</p>

  <details>
  <summary><h3>A. Profil kasus dan batasan dana pensiun</h3></summary>
  <p><strong>Catatan:</strong> Mengurai data modal awal Rp500 juta, horizon 15 tahun, dan batas risiko peserta.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum seluruh kendala ke dalam satu blok input bersih.</p>
  <h4>Poin bahasan</h4>
  <p>Data saham domestik, obligasi pemerintah, dan instrumen pasar uang bebas risiko. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Modal Rp500jt, target $\sigma_C \le 10\%$, $r_f = 5\%$, $E[r_m] = 12\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis seluruh asumsi dan pastikan $\sum w = 1$ serta $-1 \le \rho \le 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memisahkan kebutuhan profil risiko peserta usia 45 tahun (sedang, menuju pensiun 60 tahun). Latihan: Buat tabel parameter lengkap untuk 3 aset kasus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perhitungan aktuaria manfaat pasti (lihat Buku 24).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh konsep Bab 1–17; dihitung di Subbab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih alokasi 100% saham hanya karena horizon 15 tahun tanpa memperhatikan $\sigma_{\max}$.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung opsi alokasi dan MVP kasus</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan 3 skenario bobot saham/obligasi (30/70, 50/50, 70/30) beserta titik MVP.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghasilkan tabel $E[r_p]$, $\sigma_p$, dan Sharpe ketiga opsi.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi langsung memakai $\rho = 0{,}20$. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hitung ulang $E[r_p]$ dan $\sigma_p$ dari rumus Bab 2–3.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah seluruh opsi berada di atas titik MVP (lengan efisien).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Opsi 50/50 memberi $E[r_p] = 11.00\%$, $\sigma_p = 12.04\%$, Sharpe $= 0.50$. Latihan: Hitung ketiga metrik untuk opsi 30/70 dan 70/30.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya manajemen tahunan reksa dana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan perhitungan inti kasus; dilanjutkan integrasi kas di Subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek apakah opsi 30/70 berada di bawah atau di atas titik MVP.</p>
  </details>

  <details>
  <summary><h3>C. Menyesuaikan risiko dengan kas pada CAL</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan portofolio 50/50 dengan kas bebas risiko agar tepat memenuhi batas $\sigma_C \le 10\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung porsi $y$ optimal dan proyeksi nilai rupiah 15 tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Aplikasi langsung Bab 5.E. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$y = 10\% / 12{,}04\% = 83{,}06\%$; $1-y = 16{,}94\%$ kas.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung bobot akhir bersih untuk Saham, Obligasi, dan Kas sekaligus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bobot akhir menjadi 41,5% Saham, 41,5% Obligasi, 17,0% Kas; $E[r_C] = 5 + 0{,}8306(6) = 9{,}98\%$/thn, $\sigma_C = 10{,}00\%$. Latihan: Hitung taksiran saldo Rp500jt setelah 15 tahun pada 9,98%/thn.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penarikan bertahap saat masa pensiun.</p>
  <h4>Keterkaitan</h4>
  <p>Menghasilkan alokasi final yang mematuhi batas risiko peserta.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai porsi 50/50 penuh meski risikonya 12,04% melewati batas 10%.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung $\beta_p$, return CAPM, dan stress test $-2\sigma$</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi kelayakan portofolio akhir dari sudut pandang SML dan skenario pasar buruk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melengkapi laporan dengan risiko sistematis serta potensi rugi rupiah.</p>
  <h4>Poin bahasan</h4>
  <p>Saham ($eta=1{,}2$), Obligasi ($eta=0{,}3$), Kas ($eta=0$). Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\beta_C = 0{,}415(1{,}2) + 0{,}415(0{,}3) = 0{,}6225$; CAPM $= 5 + 0{,}6225(7) = 9{,}36\%$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung Alpha portofolio dan kerugian rupiah pada skenario $-2\sigma$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Return proyeksi 9,98% vs CAPM 9,36% ($lpha = +0{,}62\%$); skenario $-2\sigma$ ($-10{,}02\%$) setara penurunan Rp50,1jt dari Rp500jt. Latihan: Hitung ulang $\sigma_C$ bila korelasi naik menjadi 0,80 saat krisis.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan jaminan perlindungan penuh terhadap *black swan*.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pengujian kuantitatif kasus; dirangkum di Subbab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya melaporkan ekspektasi Rp2 miliar akhir tanpa menampilkan skenario penurunan.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan rekomendasi alokasi pensiun</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan memo keputusan final 1 halaman lengkap dengan jadwal *rebalancing* tahunan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum bobot, metrik kunci, risiko krisis, dan disiplin pemantauan.</p>
  <h4>Poin bahasan</h4>
  <p>Format memo profesional 1 tabel + 1 paragraf. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh angka tepat merujuk Subbab 18.B–D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis keputusan utama di kalimat pertama beserta disiplin *rebalancing*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Alokasi 41,5% Saham / 41,5% Obligasi / 17,0% Kas memenuhi batas risiko 10% dengan proyeksi return 9,98%/thn ($eta=0{,}62$, Alpha $+0{,}62\%$); lakukan *rebalancing* tahunan.' Latihan: Tulis penyesuaian alokasi 5 tahun menjelang pensiun.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 21; topik lanjutan diserahkan ke Buku 22–24.</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri Buku 21 dan mengantar pembaca menuju analisis lanjutan (Buku 22–24).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan rekomendasi jadwal *rebalancing* sehingga risiko perlahan bergeser.</p>
  </details>

  <details>
  <summary><h3>F. Transisi ke Buku 22–24: dari aset ekuitas ke pencocokan arus kas</h3></summary>
  <p><strong>Catatan:</strong> Membedakan optimasi *mean-variance* (Buku 21) dari pengelolaan liabilitas tetap dan imunisasi (Buku 24).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan harus memakai model CAPM/Markowitz vs durasi/imunisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Jembatan konseptual menuju penutupan rumpun 05. Sumber: [S1] Bodie, Kane, & Marcus Ch. 7 & 9; [S3] Brealey, Myers, & Allen (2017).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Mean-variance memaksimalkan *risk-adjusted return*; imunisasi melindungi nilai liabilitas dari pergeseran suku bunga.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat pertanyaan baru yang dijawab pada bagian akhir rumpun 05.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dana pensiun ber-manfaat pasti dengan jadwal pembayaran tetap membutuhkan imunisasi durasi (Buku 24). Latihan: Sebutkan satu perbedaan utama tujuan Buku 21 dan Buku 24.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh imunisasi dan pencocokan arus kas adalah milik Buku 24.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tuntas Buku 21.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan strategi ekuitas agresif untuk menutup liabilitas jatuh tempo 1 tahun lagi.</p>
  </details>

</details>

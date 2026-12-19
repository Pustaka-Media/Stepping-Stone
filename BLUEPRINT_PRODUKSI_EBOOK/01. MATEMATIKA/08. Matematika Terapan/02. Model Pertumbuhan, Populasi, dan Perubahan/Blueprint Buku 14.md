<h1>Model Keandalan Sistem dan Ketahanan</h1>

<p><strong>Identitas Buku:</strong> Bidang 01. Matematika | Cabang 08. Matematika Terapan | Rumpun 02. Model Pertumbuhan, Populasi, dan Perubahan | Buku 14</p>

<h2>Daftar Bab Buku 14</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas pemodelan keandalan sistem multi-komponen dan ketahanan jaringan: diagram blok keandalan (RBD), susunan seri, susunan paralel aktif, susunan campuran seri-paralel dan dekomposisi jembatan, cadangan dingin (<em>cold standby</em>) beserta sakelar pemindah, sistem <em>k</em>-dari-<em>n</em>, ukuran kepentingan Birnbaum dan kritis relatif, kegagalan penyebab bersama (CCF faktor-$\beta$), evaluasi biaya cadangan <code>TC(n)</code>, jaringan listrik rumah, serta kajian kasus sistem pendingin <em>data center</em>. Model laju gagal komponen tunggal menjadi milik Buku 13; dasar probabilitas murni menjadi milik cabang Probabilitas; optimasi linear dimulai pada Buku 15.</p>

<p><strong>Rujukan Utama:</strong></p>
<ul>
  <li><strong>[S1]</strong> Ebeling, C. E. (2019). <em>An Introduction to Reliability and Maintainability Engineering</em> (3rd ed., Ch. 5, Ch. 6, &amp; Ch. 8). Waveland Press.</li>
  <li><strong>[S2]</strong> Rausand, M., Barros, A., &amp; Høyland, A. (2021). <em>System Reliability Theory: Models, Statistical Methods, and Applications</em> (3rd ed.). Wiley. ISBN 978-1-119-37352-0.</li>
  <li><strong>[S3]</strong> Birnbaum, Z. W. (1969). <em>On the Importance of Different Components in a Multicomponent System</em>. Academic Press.</li>
</ul>

<details>
<summary><h2>Bab 1: Gagasan sistem tersusun</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan keandalan komponen tunggal dari keandalan sistem multi-komponen, memperkenalkan diagram blok keandalan (<em>Reliability Block Diagram</em>, RBD), dan asumsi kebebasan kegagalan.</p>

  <details>
  <summary><h3>A. Dari komponen tunggal ke sistem multi-komponen</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa sistem yang terdiri atas banyak komponen andal bisa tetap rapuh bila tersusun tanpa cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan fungsi struktur sistem $X_S = \phi(X_1, \dots, X_n)$ untuk kondisi biner berfungsi ($1$) atau gagal ($0$).</p>
  <h4>Poin bahasan</h4>
  <p>Variabel indikator biner $X_i \in \{0, 1\}$; keandalan komponen $R_i = P(X_i = 1)$ dan peluang gagal $F_i = 1 - R_i$. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_S = P(\phi(X_1, \dots, X_n) = 1)$, dengan $0 \le R_i \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Petakan tiap komponen fisik ke satu blok logis, tetapkan aturan kapan sistem dianggap berhasil, lalu identifikasi hubungan antar-blok.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga komponen berkeandalan 0,95; 0,90; dan 0,92 yang semuanya wajib bekerja hanya menghasilkan $R_S = 0,7866$ (turun di bawah 80%!). Latihan: Hitung peluang gagal $F_S = 1 - R_S$ sistem tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Model laju gagal komponen tunggal ($R(t)=e^{-\lambda t}$) adalah milik Buku 13.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan komponen tunggal Buku 13; menjadi fondasi langsung bagi Bab 2 (seri) dan Bab 3 (paralel).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira keandalan sistem selalu sama dengan rata-rata keandalan komponen penyusunnya.</p>
  </details>

  <details>
  <summary><h3>B. Diagram blok keandalan (RBD)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan fungsional komponen sebagai jalur arus logis dari titik masuk ke titik keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar RBD untuk susunan seri, paralel, dan campuran sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Konvensi RBD: jalur utuh dari kiri ke kanan berarti sistem sukses; blok gagal memutus jalur. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem berfungsi jika dan hanya jika minimal terdapat satu jalur utuh dari sumber (<code>IN</code>) ke tujuan (<code>OUT</code>).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bedakan susunan logis fungsional dari tata letak kabel fisik di lapangan sebelum menggambar RBD.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua pompa air paralel digambar berdampingan atas–bawah karena cukup satu pompa hidup untuk mengalirkan air. Latihan: Gambar RBD untuk senter (baterai, sakelar, lampu).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>Fault Tree Analysis</em> (FTA) lanjutan penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memvisualisasikan definisi Subbab 1.A; dipakai di seluruh Bab 2–18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar RBD mengikuti posisi fisik kabel alih-alih ketergantungan fungsional gagal/hidup.</p>
  </details>

  <details>
  <summary><h3>C. Asumsi kegagalan saling bebas (<em>independent</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan syarat kapan perkalian langsung peluang $R_1 R_2$ sah digunakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi di mana asumsi saling bebas berlaku dan kapan dilanggar oleh gangguan bersama.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat $P(X_1=1, X_2=1) = R_1 R_2$; pengantar awal bahaya kegagalan penyebab bersama. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_1 R_2$ hanya sah bila kegagalan komponen 1 tidak mengubah peluang gagal komponen 2.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah kedua komponen berbagi sumber listrik, suhu ekstrem, atau pemeliharaan yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua server dari pemasok berbeda di dua kota memiliki asumsi independensi lebih kuat dibanding dua server di satu rak listrik. Latihan: Sebutkan satu sumber ketergantungan dua rem sepeda motor.</p>
  <h4>Batas Cakupan</h4>
  <p>Model kuantitatif kegagalan bersama dibahas penuh pada Bab 8.</p>
  <h4>Keterkaitan</h4>
  <p>Mengawal seluruh rumus Bab 2–6; diingatkan ulang di Bab 8 dan Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan peluang gagal dua komponen seolah bebas padahal memakai satu sekring yang sama.</p>
  </details>

  <details>
  <summary><h3>D. Keandalan ($R$) vs ketidakandalan ($F$)</h3></summary>
  <p><strong>Catatan:</strong> Membakukan pasangan komplementer $R + F = 1$ untuk mempermudah perhitungan paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu beralih cepat antara $R_i$ dan $F_i = 1 - R_i$ tanpa kesalahan desimal.</p>
  <h4>Poin bahasan</h4>
  <p>Identitas komplementer; penyederhanaan hitung saat $R_i$ sangat dekat dengan $1$ (misal $0{,}999$). Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$F_i = 1 - R_i \iff R_i = 1 - F_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $R_i$ untuk blok seri dan $F_i$ untuk blok paralel agar perhitungan lebih ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komponen berkeandalan $0{,}99$ memiliki $F = 0{,}01$; dua komponen paralel gagal bersama dengan peluang $0{,}01^2 = 0{,}0001$ ($R_p = 0{,}9999$). Latihan: Konversi $R=0{,}975$ ke $F$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas distribusi statistik waktu gagal Weibull/Gamma.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah seluruh aljabar Bab 2–4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar angka $0{,}99$ langsung ke tempat $F_i$ pada rumus paralel.</p>
  </details>

  <details>
  <summary><h3>E. Peta arsitektur keandalan dalam buku ini</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur dari susunan dasar (Bab 2–4) menuju cadangan, kepentingan komponen, biaya, dan kasus nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih bab yang tepat sesuai arsitektur sistem yang sedang dianalisis.</p>
  <h4>Poin bahasan</h4>
  <p>Alur: Dasar (Bab 1–3) → Campuran & Cadangan (Bab 4–6) → Birnbaum & CCF (Bab 7–8) → Kasus (Bab 14 & 18). Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan RBD Subbab 1.B sebagai langkah pertama sebelum membuka rumus bab lanjutan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk sistem 2-dari-3 pompa air pilih Bab 6; untuk cadangan genset <em>standby</em> pilih Bab 5. Latihan: Tentukan bab rujukan untuk mengevaluasi mana komponen paling kritis.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan sistem (<em>maintainability/availability</em> MTTR).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1; membuka susunan seri Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memakai rumus paralel padahal sistemnya berjenis <em>standby</em> dingin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Susunan seri</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan model seri (<em>chain model</em>) di mana seluruh komponen wajib berfungsi agar sistem berhasil.</p>

  <details>
  <summary><h3>A. Rumus keandalan susunan seri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $R_S$ sebagai hasil kali seluruh keandalan komponen penyusunnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_S = \prod R_i$ dan membuktikan bahwa $R_S \le \min_i R_i$.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip rantai terlemah (<em>weakest link</em>); efek multiplikasi pada komponen banyak. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1 Serial Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_S = \prod_{i=1}^{n} R_i = R_1 R_2 \cdots R_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan semua $R_i$ dalam bentuk desimal dan pastikan hasil akhir selalu lebih kecil dari komponen terlemah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga komponen seri (0,95; 0,90; 0,92) memberi $R_S = 0,7866$ (jauh di bawah komponen terlemah 0,90!). Latihan: Hitung $R_S$ untuk 4 komponen seri masing-masing 0,95.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk komponen independen.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 1; berpasangan dengan susunan paralel di Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem dengan 10 komponen berkeandalan 0,95 tetap berkeandalan ~0,95 (padahal turun ke $0{,}95^{10} = 0{,}5987$!).</p>
  </details>

  <details>
  <summary><h3>B. Susunan seri dengan laju gagal konstan ($\lambda$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa dalam sistem seri eksponensial, laju gagal total adalah jumlah seluruh $\lambda_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\lambda_S = \sum \lambda_i$ dan $MTTF_S = 1 / \lambda_S$.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat aditif laju gagal seri; hubungan $R_S(t) = e^{-(\sum \lambda_i) t}$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1 Serial Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_S = \sum_{i=1}^{n} \lambda_i$; $MTTF_S = \dfrac{1}{\sum_{i=1}^{n} \lambda_i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan semua $\lambda_i$ pada satuan waktu yang sama, lalu ambil kebalikannya untuk MTTF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua komponen seri dengan $\lambda_1 = 0{,}002$/jam dan $\lambda_2 = 0{,}003$/jam memberi $\lambda_S = 0{,}005$/jam dan $MTTF_S = 200$ jam (lebih pendek dari 500 jam dan 333 jam). Latihan: Hitung $R_S(100)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila komponen memiliki laju gagal meningkat (Weibull $\beta \gt 1$).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 13 ke model seri sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Merata-ratakan MTTF komponen ($416{,}5$ jam) alih-alih menjumlahkan laju gagalnya.</p>
  </details>

  <details>
  <summary><h3>C. Dampak penambahan komponen seri (efek kerumitan)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur penalti keandalan saat desain menambahkan satu blok seri baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan $\Delta R_S = R_S(1 - R_{\text{baru}})$.</p>
  <h4>Poin bahasan</h4>
  <p>Bahaya <em>over-engineering</em> komponen non-esensial. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1 Serial Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_S^{\text{baru}} = R_S^{\text{lama}} \cdot R_{\text{tambah}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan keandalan sebelum dan sesudah penambahan satu blok seri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah satu konektor seri $R=0{,}98$ ke sistem Subbab 2.A menurunkan $R_S$ dari 0,7866 menjadi 0,7709. Latihan: Berapa $R_S$ bila 20 komponen identik $R=0{,}99$ dirangkai seri?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas keandalan perangkat lunak.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi alasan teknis penyederhanaan desain.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan komponen kecil murah (sekring/konektor) yang justru sering menjadi titik gagal seri.</p>
  </details>

  <details>
  <summary><h3>D. Alokasi keandalan seri sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menentukan target keandalan seragam per komponen agar sistem seri mencapai target $R^*$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_i = (R^*)^{1/n}$ untuk $n$ komponen identik.</p>
  <h4>Poin bahasan</h4>
  <p>Akar ke-$n$ dari target sistem seri. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1 Serial Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{komponen}} = (R^*)^{1/n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil akar ke-$n$ target keandalan sistem $R^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar 4 komponen seri mencapai $R^* = 0{,}90$, tiap komponen harus mencapai $0{,}90^{1/4} = 0{,}9740$ (97,40%). Latihan: Hitung target per komponen untuk 10 komponen seri agar $R^* = 0{,}95$.</p>
  <h4>Batas Cakupan</h4>
  <p>Alokasi optimal berbasis biaya tidak seragam berada di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Membalik rumus Subbab 2.A untuk kebutuhan desain.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi 0,90 oleh 4 atau mengira tiap komponen cukup 0,90.</p>
  </details>

  <details>
  <summary><h3>E. Latihan singkat dan cek batas susunan seri</h3></summary>
  <p><strong>Catatan:</strong> Mengunci aturan cek cepat $R_S \le \min_i R_i$ dan $F_S \le \sum F_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil hitung seri menggunakan batas Bonferroni $F_S \approx \sum F_i$ saat $F_i$ kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Aproksimasi cepat $R_S \approx 1 - \sum F_i$ untuk $F_i \ll 1$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1 Serial Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$1 - \sum F_i \le R_S \le \min_i R_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung jumlah $F_i$ sebagai taksiran cepat ketidakandalan sistem seri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga komponen seri (0,99; 0,99; 0,98) memberi taksiran $1 - (0{,}01+0{,}01+0{,}02) = 0{,}96$ (eksak 0,9605). Latihan: Bandingkan taksiran vs eksak untuk lima komponen 0,99.</p>
  <h4>Batas Cakupan</h4>
  <p>Aproksimasi meleset bila $F_i$ besar ($\gt 0{,}10$).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 2; membuka susunan paralel Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima hasil seri yang lebih tinggi dari salah satu komponennya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Susunan paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan redundansi paralel aktif di mana sistem tetap berfungsi selama minimal satu komponen bekerja.</p>

  <details>
  <summary><h3>A. Rumus keandalan susunan paralel aktif</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $R_P$ melalui peluang komplemen bahwa seluruh komponen gagal serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_P = 1 - \prod (1 - R_i)$ dan membuktikan $R_P \ge \max_i R_i$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi gagal total = semua jalur gagal serentak ($F_P = \prod F_i$). Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2 Parallel Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_P = 1 - \prod_{i=1}^{n} (1 - R_i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah tiap $R_i$ ke $F_i = 1 - R_i$, kalikan seluruh $F_i$, lalu kurangkan dari $1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua komponen paralel (0,90 dan 0,85) memiliki $F_P = 0{,}10 \times 0{,}15 = 0{,}015$, sehingga $R_P = 0,9850$ (jauh melampaui keduanya!). Latihan: Hitung $R_P$ bila ditambah satu cadangan 0,80.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila kegagalan bersifat bergantung (Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan langsung dengan Bab 2; digabung menjadi campuran di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $R_1 R_2$ langsung pada sistem paralel.</p>
  </details>

  <details>
  <summary><h3>B. Paralel komponen identik dan hasil yang kian menurun</h3></summary>
  <p><strong>Catatan:</strong> Mengamati <em>diminishing returns</em> saat menambah cadangan ke-2, ke-3, dan ke-4.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_P = 1 - (1 - R)^n$ untuk $n = 1..4$.</p>
  <h4>Poin bahasan</h4>
  <p>Lonjakan terbesar terjadi saat beralih dari $n=1$ ke $n=2$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2 Parallel Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_P(n) = 1 - (1 - R)^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kenaikan $\Delta R_P = R_P(n) - R_P(n-1)$ tiap kali menambah satu cadangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $R=0{,}90$: $n=1 \to 0{,}90$; $n=2 \to 0{,}99$ (+0,09); $n=3 \to 0{,}999$ (+0,009); $n=4 \to 0{,}9999$ (+0,0009). Latihan: Berapa $n$ minimum agar $R_P \ge 0{,}9995$?</p>
  <h4>Batas Cakupan</h4>
  <p>Biaya cadangan dibahas lengkap pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis biaya-keandalan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah cadangan ke-4 dan ke-5 tanpa melihat betapa kecil tambahan keandalannya.</p>
  </details>

  <details>
  <summary><h3>C. MTTF sistem paralel aktif 2 komponen identik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa MTTF paralel aktif 2 komponen bukan $2 \times MTTF$, melainkan $1{,}5 \times MTTF$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $MTTF_P = \frac{3}{2\lambda}$ untuk dua komponen eksponensial identik.</p>
  <h4>Poin bahasan</h4>
  <p>Integrasi $R_P(t) = 2e^{-\lambda t} - e^{-2\lambda t}$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2 Parallel Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MTTF_P = \int_0^\infty (2e^{-\lambda t} - e^{-2\lambda t})\,dt = \dfrac{2}{\lambda} - \dfrac{1}{2\lambda} = \dfrac{3}{2\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan faktor $\frac{3}{2} = 1{,}5$ kali MTTF tunggal untuk paralel aktif identik 2 unit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua server identik ber-MTTF 1.000 jam secara paralel aktif menghasilkan $MTTF_P = 1.500$ jam (bukan 2.000 jam!). Latihan: Hitung untuk 3 unit identik ($\frac{11}{6} \times MTTF$).</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $2 \times MTTF$ hanya tercapai pada <em>standby</em> dingin ideal (Bab 5).</p>
  <h4>Keterkaitan</h4>
  <p>Membedakan paralel aktif dari <em>standby</em> dingin di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua komponen paralel aktif menggandakan MTTF tepat 2 kali lipat.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan jumlah cadangan $n$ dari target $R^*$</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan ketaksamaan $1 - (1 - R)^n \ge R^*$ menggunakan logaritma.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $n = \lceil \ln(1 - R^*) / \ln(1 - R) \rceil$.</p>
  <h4>Poin bahasan</h4>
  <p>Pembulatan ke atas wajib (<em>ceiling function</em> $\lceil \cdot \rceil$). Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2 Parallel Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n \ge \dfrac{\ln(1 - R^*)}{\ln(1 - R)}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ambil logaritma natural $(1-R^*)$ dan $(1-R)$, bagi (keduanya negatif sehingga hasil positif), lalu bulatkan ke atas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Agar komponen $R=0{,}80$ mencapai $R^* = 0{,}995$: $n \ge \ln(0{,}005)/\ln(0{,}20) = 3{,}29 \implies n = 4$ unit. Latihan: Cari $n$ bila $R=0{,}75$ dan $R^* = 0{,}99$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi unit cadangan identik dan bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Kebalikan rumus Subbab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $3{,}29$ ke bawah menjadi $3$ sehingga keandalan hanya $0{,}992 \lt 0{,}995$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan dan cek batas susunan paralel</h3></summary>
  <p><strong>Catatan:</strong> Mengunci cek cepat $R_P \ge \max_i R_i$ dan $F_P \le \min_i F_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung menolak angka paralel yang lebih rendah dari komponen terbaiknya.</p>
  <h4>Poin bahasan</h4>
  <p>Uji batas logis dua komponen berbeda. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2 Parallel Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\max_i R_i \le R_P \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan tiap hasil paralel berada di antara komponen terkuat dan angka $1{,}00$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paralel 0,90 dan 0,70 wajib menghasilkan nilai di atas 0,90 (tepatnya 0,97). Latihan: Cek ulang jika hasil tertulis 0,63.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku tanpa <em>common-cause failure</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 3; membuka susunan campuran Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis hasil $0{,}90 \times 0{,}70 = 0{,}63$ untuk blok paralel.</p>
  </details>

  <details>
  <summary><h3>F. Paralel tidak identik dengan laju gagal berbeda</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $R_P(t)$ ketika dua komponen paralel memiliki $\lambda_1 \ne \lambda_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $R_P(t) = e^{-\lambda_1 t} + e^{-\lambda_2 t} - e^{-(\lambda_1+\lambda_2)t}$.</p>
  <h4>Poin bahasan</h4>
  <p>Generalisasi rumus paralel aktif eksponensial. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2 Parallel Configuration).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MTTF_P = \dfrac{1}{\lambda_1} + \dfrac{1}{\lambda_2} - \dfrac{1}{\lambda_1 + \lambda_2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusikan kedua $\lambda_i$ ke rumus lalu cek bahwa hasilnya selalu lebih besar dari $\max(1/\lambda_1, 1/\lambda_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lambda_1 = 0{,}001$ dan $\lambda_2 = 0{,}002$ memberi $MTTF_P = 1.000 + 500 - 333{,}3 = 1.166{,}7$ jam. Latihan: Hitung $R_P(100)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas Subbab 3.C ke komponen tidak identik.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $1{,}5$ saat kedua komponen berbeda laju gagal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Susunan campuran</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan blok seri dan paralel secara bertahap (reduksi RBD) untuk menghitung keandalan sistem kompleks sehari-hari.</p>

  <details>
  <summary><h3>A. Metode reduksi blok seri-paralel</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan RBD bertingkat dari dalam ke luar menjadi satu blok ekuivalen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan reduksi bertahap tanpa mengubah hubungan logis jaringan.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi sub-blok paralel murni dan sub-blok seri murni. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3 Combined Series-Parallel Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ganti sub-blok paralel oleh $R_p$, lalu seri oleh $R_s$, ulangi hingga tersisa 1 blok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri label nama (<code>P1</code>, <code>S1</code>, dll.) pada setiap sub-blok yang digabung agar mudah diaudit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seri dari komponen 0,95 dengan paralel (0,90; 0,85): gabung paralel menjadi $R_p = 0,9850$, lalu seri $0{,}95 \times 0,9850 = 0,9357$. Latihan: Hitung bila komponen 0,95 juga digandakan paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak langsung berlaku untuk jaringan jembatan (<em>bridge</em>) non-seri-paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2 dan Bab 3; diperluas ke perbandingan arsitektur di Subbab 4.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua blok lintas cabang yang sebenarnya tidak murni paralel maupun seri.</p>
  </details>

  <details>
  <summary><h3>B. Membandingkan paralel-level-sistem vs paralel-level-komponen</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan prinsip klasik rekayasa: <strong>cadangan di level komponen selalu lebih andal daripada cadangan di level sistem</strong>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan dua arsitektur 4 komponen identik ($2\times$A, $2\times$B).</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $R_{\text{level-komponen}} = (1 - F_A^2)(1 - F_B^2)$ vs $R_{\text{level-sistem}} = 1 - (1 - R_A R_B)^2$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3 Combined Series-Parallel Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{komp}} \ge R_{\text{sistem}}$ untuk semua $0 \lt R_A, R_B \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua arsitektur memakai pasangan $(R_A, R_B)$ sama dan catat selisihnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $R_A = R_B = 0{,}90$: level-sistem $= 1 - (1 - 0{,}81)^2 = 0{,}9639$; level-komponen $= 0{,}99 \times 0{,}99 = 0{,}9801$ (jauh lebih unggul!). Latihan: Hitung selisihnya bila $R_A = 0{,}90$ dan $R_B = 0{,}80$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam praktik, arsitektur level-komponen bisa memerlukan sambungan silang tambahan.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi pelajaran desain paling berharga dalam keandalan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menduplikasi dua mesin utuh selalu sama amannya dengan menduplikasi tiap sub-komponen.</p>
  </details>

  <details>
  <summary><h3>C. Pengantar jalur minimal (<em>minimal path</em>) dan potongan minimal (<em>minimal cut</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara kerja sistem jembatan sederhana lewat <em>path set</em> dan <em>cut set</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendaftar jalur sukses minimal dan himpunan gagal minimal dari diagram kecil.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>minimal path set</em> dan <em>minimal cut set</em> (Rausand dkk., 2021). Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3 Combined Series-Parallel Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem sukses jika minimal 1 <em>path set</em> utuh; gagal jika minimal 1 <em>cut set</em> gagal seluruhnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Telusuri semua jalur dari kiri ke kanan tanpa mengulang simpul.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada seri(1, paralel(2,3)), <em>minimal path sets</em> adalah $\{1,2\}$ dan $\{1,3\}$; <em>minimal cut sets</em> adalah $\{1\}$ dan $\{2,3\}$. Latihan: Tentukan <em>cut sets</em> untuk 2-dari-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Aljabar inklusi-eksklusi penuh jaringan besar berada di luar buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis kepentingan komponen Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencantumkan himpunan yang masih memuat komponen berlebih (bukan <em>minimal</em>).</p>
  </details>

  <details>
  <summary><h3>D. Pengkondisian pada komponen kunci (<em>key-component decomposition</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung keandalan jaringan jembatan non-seri-paralel dengan hukum peluang total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memecah jaringan jembatan 5 komponen menjadi dua kasus mudah ($X_K=1$ dan $X_K=0$).</p>
  <h4>Poin bahasan</h4>
  <p>Rumus $R_S = R_K \cdot R_{S|X_K=1} + (1 - R_K) \cdot R_{S|X_K=0}$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3 Combined Series-Parallel Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_S = R_K P(S=1 \mid K\text{ hidup}) + (1-R_K) P(S=1 \mid K\text{ gagal})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih satu komponen penghubung tengah $K$, gambar dua RBD tersederhana, lalu gabungkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jembatan 5 komponen identik $R=0{,}90$: jika $K$ hidup (0,90) jadi 2 paralel-seri $= 0{,}99^2 = 0{,}9801$; jika $K$ gagal (0,10) jadi 2 seri-paralel $= 1 - 0{,}19^2 = 0{,}9639$; total $R_S = 0{,}9785$. Latihan: Ulangi untuk $R=0{,}80$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya dicontohkan untuk 1 komponen kunci.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan batas Subbab 4.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan kedua kasus bersyarat dengan $R_K$ dan $(1-R_K)$.</p>
  </details>

  <details>
  <summary><h3>E. Latihan reduksi RBD 5 komponen</h3></summary>
  <p><strong>Catatan:</strong> Memantapkan ketepatan pengelompokan dan pengecekan batas pada diagram campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi RBD 5 komponen dan memverifikasi hasilnya.</p>
  <h4>Poin bahasan</h4>
  <p>Diagram campuran bertingkat 3 lapis. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3 Combined Series-Parallel Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lakukan cek batas terhadap komponen seri pengapit (selalu $\le R_{\text{seri}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis nilai tiap blok sementara sebelum mengalikan hasil akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seri(0,98; paralel(seri(0,90, 0,90), 0,85); 0,98): sub-seri 0,81, paralel 0,9715, total $0{,}98^2 \times 0{,}9715 = 0{,}9330$. Latihan: Identifikasi blok mana paling lemah.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen berlaku penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 4; membuka cadangan aktif vs pasif di Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggabungkan blok luar sebelum menyelesaikan blok dalam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Cadangan aktif dan pasif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan cadangan aktif (<em>hot standby</em>) yang ikut bekerja sejak awal dari cadangan pasif (<em>cold standby</em>) yang baru dinyalakan ketika unit utama gagal.</p>

  <details>
  <summary><h3>A. Perbedaan fisik aktif vs pasif (<em>cold standby</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa unit cadangan dingin tidak menua selama menunggu giliran bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan model paralel aktif (Bab 3) dari <em>cold standby</em> (proses Poisson).</p>
  <h4>Poin bahasan</h4>
  <p>Konsep <em>sensing switch</em> dan asumsi laju gagal nol selama <em>standby</em>. Sumber: [S1] Ebeling (2019) Ch. 6 (§6.3 Standby Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Unit cadangan aktif: $\lambda_{\text{siaga}} = \lambda$. Unit dingin: $\lambda_{\text{siaga}} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah unit cadangan menyala terus (misal 2 server <em>load-sharing</em>) atau mati menunggu sakelar (misal genset cadangan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Genset rumah sakit adalah contoh klasik <em>cold standby</em>, sedangkan dua <em>power supply</em> server yang berbagi beban adalah paralel aktif. Latihan: Tentukan jenis cadangan ban serep mobil.</p>
  <h4>Batas Cakupan</h4>
  <p>Cadangan hangat (<em>warm standby</em>) dibahas singkat sebagai catatan.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 3; menurunkan rumus di Subbab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus paralel aktif untuk genset cadangan dingin sehingga meremehkan keandalannya.</p>
  </details>

  <details>
  <summary><h3>B. Rumus keandalan cold standby 2 unit identik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $R_{\text{stby}}(t)$ menggunakan distribusi Poisson (maksimal 1 gagal dalam selang $t$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan rumus $R_{\text{stby}}(t) = e^{-\lambda t}(1 + \lambda t)$ dan membuktikan lebih tinggi dari paralel aktif.</p>
  <h4>Poin bahasan</h4>
  <p>Kaitan langsung dengan proses Poisson laju $\lambda$ (Ebeling, 2019, §6.3). Sumber: [S1] Ebeling (2019) Ch. 6 (§6.3 Standby Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{stby}}(t) = e^{-\lambda t}(1 + \lambda t)$; $MTTF_{\text{stby}} = \dfrac{2}{\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung nilai tak berdimensi $\lambda t$, lalu evaluasi $e^{-\lambda t}(1 + \lambda t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\lambda=0{,}001$/jam dan $t=100$ jam ($\lambda t = 0{,}1$): tunggal $= 0,9048$, aktif $= 0,9909$, dingin $= 0,9953$ (paling tinggi!). Latihan: Hitung untuk $t=500$ jam.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi sakelar pemindah sempurna ($R_{\text{sw}} = 1$).</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab perbandingan MTTF Bab 3.C ($2/\lambda$ vs $1{,}5/\lambda$).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menambahkan suku $+\lambda t$ pada rumus <em>cold standby</em>.</p>
  </details>

  <details>
  <summary><h3>C. Dampak sakelar pemindah tak sempurna ($R_{\text{sw}} \lt 1$)</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan risiko sakelar gagal menyalakan unit cadangan saat unit utama mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_{\text{stby}}(t) = e^{-\lambda t}(1 + R_{\text{sw}} \cdot \lambda t)$.</p>
  <h4>Poin bahasan</h4>
  <p>Keandalan <em>transfer switch</em> sebagai titik lemah tunggal. Sumber: [S1] Ebeling (2019) Ch. 6 (§6.3 Standby Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{stby, sw}}(t) = e^{-\lambda t}(1 + R_{\text{sw}} \lambda t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan suku kedua (sukses pindah ke cadangan) oleh $R_{\text{sw}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Subbab 5.B bila $R_{\text{sw}} = 0{,}90$: $R_{\text{stby}} = e^{-0{,}1}(1 + 0{,}09) = 0{,}9863$ (turun dari 0,9953!). Latihan: Berapa $R_{\text{sw}}$ minimum agar <em>cold standby</em> masih mengalahkan paralel aktif?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mode gagal <em>spurious activation</em> sakelar.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi realisme rekayasa pada model Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keandalan sakelar otomatis (ATS) pada genset darurat.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan MTTF tunggal, aktif, dan standby dingin</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel perbandingan kuantitatif ketiga mode operasi dua unit identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arsitektur yang paling memaksimalkan MTTF bila sakelar andal.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio MTTF: $1/\lambda$ (tunggal), $1{,}5/\lambda$ (aktif), $2/\lambda$ (dingin ideal). Sumber: [S1] Ebeling (2019) Ch. 6 (§6.3 Standby Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MTTF_{\text{stby, sw}} = \dfrac{1 + R_{\text{sw}}}{\lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan ketiga nilai pada nilai $\lambda$ yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $MTTF = 1.000$ jam: tunggal 1.000 jam, aktif 1.500 jam, dingin ideal 2.000 jam, dingin dengan $R_{\text{sw}}=0{,}8$ = 1.800 jam. Latihan: Tentukan nilai $R_{\text{sw}}$ di mana dingin sama dengan aktif ($0{,}50$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan waktu jeda pemanasan unit dingin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup perbandingan arsitektur 2 unit.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih <em>cold standby</em> untuk sistem yang tidak boleh putus walau 1 detik (seperti jantung buatan).</p>
  </details>

  <details>
  <summary><h3>E. Latihan singkat cold standby 3 unit identik</h3></summary>
  <p><strong>Catatan:</strong> Memperluas rumus Poisson ke 1 unit utama + 2 unit cadangan dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan $e^{-\lambda t}(1 + \lambda t + (\lambda t)^2/2)$.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga suku pertama deret Poisson ($0, 1,$ atau $2$ gagal). Sumber: [S1] Ebeling (2019) Ch. 6 (§6.3 Standby Systems).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{1+2}(t) = e^{-\lambda t}\left(1 + \lambda t + \dfrac{(\lambda t)^2}{2}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jumlahkan tiga suku Poisson lalu kalikan $e^{-\lambda t}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $\lambda t = 0{,}2$: $R = e^{-0{,}2}(1 + 0{,}2 + 0{,}02) = 0{,}9989$. Latihan: Hitung MTTF sistem tersebut ($3/\lambda$).</p>
  <h4>Batas Cakupan</h4>
  <p>Sakelar diasumsikan sempurna.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 5; membuka sistem $k$-dari-$n$ Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi suku ketiga oleh $2! = 2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Keandalan sistem dan jumlah komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas seri ($n$-dari-$n$) dan paralel ($1$-dari-$n$) ke sistem umum **$k$-dari-$n$** (voting system).</p>

  <details>
  <summary><h3>A. Pengertian sistem $k$-dari-$n$ ($k$-out-of-$n$:G)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sistem yang bekerja selama minimal $k$ dari $n$ komponen berfungsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahwa seri adalah $n$-dari-$n$ dan paralel adalah $1$-dari-$n$.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: mesin pesawat 2-dari-4, pemungutan suara sensor 2-dari-3 (<em>triple modular redundancy</em>). Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{k/n} = \sum_{j=k}^{n} \binom{n}{j} R^j (1 - R)^{n-j}$ (untuk komponen identik).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $k$ (jumlah minimum hidup) dan $n$ (total unit), lalu jumlahkan peluang binomial dari $j=k$ sampai $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem 2-dari-3 dengan $R=0{,}90$: $R_{2/3} = 3(0{,}90)^2(0{,}10) + 0{,}90^3 = 0,9720$. Latihan: Hitung untuk $R=0{,}80$ dan bandingkan terhadap unit tunggal.</p>
  <h4>Batas Cakupan</h4>
  <p>Komponen diasumsikan identik dan independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 2 dan Bab 3 ke dalam satu kerangka umum.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung suku tepat $j=k$ dan lupa menambahkan suku $j \gt k$.</p>
  </details>

  <details>
  <summary><h3>B. Efek ambang batas $R = 0{,}50$ pada sistem 2-dari-3</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa redundansi voting 2-dari-3 justru <strong>memperburuk</strong> keandalan bila komponen tunggal di bawah 0,50.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan titik impas $R = 0{,}50$ antara 2-dari-3 dan 1 unit tunggal.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi $3R^2 - 2R^3 = R \implies R = 0; 0{,}5; 1$. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $R \gt 0{,}5$, $R_{2/3} \gt R$; jika $R \lt 0{,}5$, $R_{2/3} \lt R$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji nilai $R=0{,}4$ dan $R=0{,}6$ pada rumus Subbab 6.A.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $R=0{,}40$, $R_{2/3} = 0{,}352 \lt 0{,}40$ (lebih buruk!); pada $R=0{,}60$, $R_{2/3} = 0{,}648 \gt 0{,}60$. Latihan: Tentukan berapa $R_{2/3}$ pada $R=0{,}50$ ($0{,}50$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku simetris untuk $n$ ganjil $k=(n+1)/2$.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi kehati-hatian kuantitatif pada desain <em>voting</em>.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah voting 2-dari-3 selalu menaikkan keandalan berapa pun kualitas sensornya.</p>
  </details>

  <details>
  <summary><h3>C. Mengamati perubahan $n$ pada kapasitas tetap $k$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan manfaat menambah cadangan menjadi $k$-dari-$(k+1)$ atau $k$-dari-$(k+2)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan keandalan saat $n$ dinaikkan dari 3 ke 4 pada $k=2$.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep redundansi $(n - k)$ unit cadangan ($N+1$, $N+2$). Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{2/4} = 6R^2(1-R)^2 + 4R^3(1-R) + R^4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan komplemen $1 - P(X \lt k)$ bila lebih sedikit suku.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $R=0{,}90$, beralih dari 2-dari-2 (0,8100) ke 2-dari-3 (0,9720) lalu 2-dari-4 (0,9963). Latihan: Bandingkan lonjakan pertama (+0,1620) vs kedua (+0,0243).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biaya tambahan unit ke-4 (dibahas Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari standar <code>N+1</code> dan <code>N+2</code> di <em>data center</em> Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan koefisien binomial $\binom{4}{2} = 6$.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan $k$-dari-$n$ untuk kebutuhan daya</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan spesifikasi teknis ('minimal 2 chiller aktif dari 3 terpasang') ke model matematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca skema <code>N+1</code> industri sebagai <code>N</code>-dari-<code>(N+1)</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Arsitektur <code>N+1</code> standar fasilitas kritis. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>N+1</code> $\equiv$ sistem $N$-dari-$(N+1)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi beban kerja minimum $N$ sebagai $k$, dan total unit terpasang sebagai $n$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Tiga generator masing-masing 50 kW untuk beban 100 kW adalah sistem 2-dari-3. Latihan: Tentukan nilai $(k, n)$ jika beban 150 kW dan tersedia 5 generator 50 kW.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penurunan daya akibat suhu lingkungan (<em>derating</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan kajian kasus pendingin <em>data center</em> Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira sistem <code>2+1</code> cukup dihitung sebagai 1-dari-3.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat memilih $n$ pada $k=2$</h3></summary>
  <p><strong>Catatan:</strong> Menentukan jumlah unit minimum agar sistem berkapasitas 2 mencapai target $R^* = 0{,}99$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji $n=2, 3, 4$ secara berurutan hingga melampaui $R^*$.</p>
  <h4>Poin bahasan</h4>
  <p>Target desain praktis. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Berhenti di nilai $n$ terkecil yang memenuhi $R_{k/n} \ge R^*$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Mulai dari $n=k$, naikkan satu per satu sambil menghitung komplemen gagal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $k=2, R=0{,}90$, $n=3$ memberi 0,9720 (belum cukup); $n=4$ memberi 0,9963 (lolos!). Latihan: Ulangi jika $R=0{,}95$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 6; membuka kepentingan komponen Birnbaum Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus paralel murni $1 - (1-R)^n$ saat beban butuh $k=2$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pentingnya tiap komponen</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggunakan ukuran kepentingan Birnbaum ($I_B$) untuk menentukan komponen mana yang paling efektif ditingkatkan demi menaikkan keandalan sistem.</p>

  <details>
  <summary><h3>A. Ukuran kepentingan Birnbaum ($I_B$)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kepekaan keandalan sistem terhadap perubahan satu unit keandalan komponen $i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $I_B(i) = \partial R_S / \partial R_i = R_S(1_i) - R_S(0_i)$.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi klasik Birnbaum (1969) dan Rausand dkk. (2021). Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S3] Birnbaum (1969).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_B(i) = \dfrac{\partial R_S}{\partial R_i} = R_S(R_i=1) - R_S(R_i=0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keandalan sistem saat komponen $i$ dianggap sempurna ($1$) lalu kurangkan saat komponen $i$ dianggap mati ($0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada seri dua komponen ($R_1=0{,}95, R_2=0{,}80$), $I_B(1) = 0{,}80$ dan $I_B(2) = 0{,}95$ — tingkatkan komponen 2 (yang <strong>terlemah</strong>!). Latihan: Hitung $I_B$ untuk paralel dua komponen yang sama.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk komponen independen.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan turunan parsial pada fungsi Bab 2–4; diterapkan ke keputusan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira komponen terkuat selalu menjadi yang paling penting di semua struktur.</p>
  </details>

  <details>
  <summary><h3>B. Aturan emas seri vs paralel</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan kontras menakjubkan: perbaiki yang <strong>terlemah</strong> di seri, perbaiki yang <strong>terkuat</strong> di paralel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan secara aljabar kedua aturan tersebut.</p>
  <h4>Poin bahasan</h4>
  <p>Seri: $I_B(i) = \prod_{j\ne i} R_j$; Paralel: $I_B(i) = \prod_{j\ne i} (1 - R_j)$. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S3] Birnbaum (1969).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Di seri, $R$ kecil $\implies I_B$ besar; di paralel, $R$ besar $\implies I_B$ besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $I_B$ seluruh komponen dalam satu daftar terurut.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada paralel ($R_1=0{,}95, R_2=0{,}80$), $I_B(1) = 0{,}20$ vs $I_B(2) = 0{,}05$ — menaikkan $R_1$ dari 0,95 ke 0,99 memberi efek 4 kali lebih besar daripada menaikkan $R_2$! Latihan: Hitung kenaikan $\Delta R_S$ keduanya.</p>
  <h4>Batas Cakupan</h4>
  <p>Dalam praktik, biaya peningkatan $R_1$ dari 0,95 ke 0,99 mungkin lebih mahal.</p>
  <h4>Keterkaitan</h4>
  <p>Memberi wawasan strategis desain sistem.</p>
  <h4>Kesalahan umum</h4>
  <p>Selalu memprioritaskan komponen terlemah tanpa melihat apakah bloknya paralel atau seri.</p>
  </details>

  <details>
  <summary><h3>C. Kepentingan komponen pada sistem campuran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $I_B$ untuk blok seri-paralel 3 komponen (1 pengapit + 2 cadangan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bahwa komponen tunggal seri jauh lebih kritis daripada salah satu komponen paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Identifikasi <em>single point of failure</em> (SPOF) lewat nilai $I_B$ tertinggi. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S3] Birnbaum (1969).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <code>Seri(1, Paralel(2,3))</code>: $I_B(1) = R_2+R_3-R_2R_3$, sedangkan $I_B(2) = R_1(1-R_3)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $R_S(1_i) - R_S(0_i)$ untuk setiap blok lalu urutkan menurun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $R_1=0{,}95, R_2=0{,}90, R_3=0{,}85$: $I_B(1)=0{,}985$, $I_B(2)=0{,}1425$, $I_B(3)=0{,}095$. Komponen 1 hampir 7× lebih penting! Latihan: Hitung $I_B$ bila komponen 1 digandakan paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ukuran Fussell-Vesely penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 4.A dan Bab 7.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan anggaran untuk menambah cadangan ke-3 padahal SPOF di blok 1 dibiarkan.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir dampak peningkatan $\Delta R_S$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan $I_B(i)$ sebagai pengali cepat untuk $\Delta R_S = I_B(i) \cdot \Delta R_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efek peningkatan satu komponen tanpa menghitung ulang seluruh sistem.</p>
  <h4>Poin bahasan</h4>
  <p>Kelinearan eksak $R_S$ terhadap masing-masing $R_i$ secara terpisah (bila independen). Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S3] Birnbaum (1969).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta R_S = I_B(i) \cdot \Delta R_i$ (tepat, bukan aproksimasi, untuk perubahan 1 komponen!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan $I_B(i)$ dengan kenaikan $\Delta R_i$ yang diusulkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 7.C, menaikkan $R_1$ sebesar $+0{,}04$ langsung menaikkan $R_S$ sebesar $0{,}985 \times 0{,}04 = +0{,}0394$. Latihan: Hitung dampak menaikkan $R_2$ sebesar $+0{,}04$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila dua komponen diubah bersamaan, ada suku silang interaksi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kepentingan ke analisis biaya Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rumus $\Delta R_S$ masih akurat tanpa suku silang bila 2 komponen diubah serentak.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeringkat 4 komponen</h3></summary>
  <p><strong>Catatan:</strong> Membuat tabel peringkat kepentingan Birnbaum untuk sistem campuran 4 komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi komponen mana yang menjadi prioritas pertama pemeliharaan.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel 4 baris: <code>Komponen</code>, <code>R_i</code>, <code>I_B(i)</code>, <code>Peringkat</code>. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S3] Birnbaum (1969).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa apakah seluruh $I_B(i) \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $R_S(1_i) - R_S(0_i)$ satu per satu lalu urutkan dari terbesar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada sistem <code>Seri(1, Paralel(2,3), 4)</code>, kedua komponen seri (1 dan 4) selalu mendominasi peringkat 1–2. Latihan: Tentukan peringkat tepat untuk $R_1=0{,}98, R_2=0{,}90, R_3=0{,}90, R_4=0{,}92$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen wajib dicatat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 7; membuka gangguan beruntun/CCF Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan $I_B$ di luar rentang $[0, 1]$.</p>
  </details>

  <details>
  <summary><h3>F. Kepentingan kritis relatif (<em>criticality importance</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan penyempurnaan Birnbaum yang ikut mempertimbangkan peluang gagal komponen $F_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $I_C(i) = I_B(i) \cdot F_i / F_S$ untuk memprioritaskan komponen yang sekaligus kritis dan sering rusak.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio sumbangan komponen terhadap total ketidakandalan sistem. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S3] Birnbaum (1969).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_C(i) = I_B(i) \cdot \dfrac{F_i}{F_S}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Kalikan nilai Birnbaum $I_B(i)$ dengan rasio $F_i / F_S$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada seri(0,99; 0,90) dengan $F_S = 0{,}1090$: komponen 1 ($I_B=0{,}90, F=0{,}01$) punya $I_C = 0{,}0826$; komponen 2 ($I_B=0{,}99, F=0{,}10$) punya $I_C = 0{,}9083$ (mendominasi!). Latihan: Bandingkan kedua nilai $I_C$ pada paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Ukuran <em>Fussell-Vesely</em> penuh dibahas pada buku rekayasa lanjut.</p>
  <h4>Keterkaitan</h4>
  <p>Memperdalam Bab 7.A untuk keputusan lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu memperbaiki komponen ber-$I_B$ besar meski peluang gagalnya sudah hampir nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Ketahanan terhadap gangguan beruntun</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan kegagalan penyebab bersama (<em>Common-Cause Failure</em>, CCF) dan model faktor-$\beta$ untuk menunjukkan mengapa redundansi tidak kebal terhadap bencana tunggal.</p>

  <details>
  <summary><h3>A. Pengertian kegagalan penyebab bersama (CCF)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peristiwa tunggal (gempa, pemadaman PLN, <em>bug</em> perangkat lunak) yang menjatuhkan banyak unit sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan kegagalan independen dari CCF pada fasilitas nyata.</p>
  <h4>Poin bahasan</h4>
  <p>RBD konseptual: satu blok seri bersama $C$ ditambahkan ke blok paralel. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.5 Common-Mode Failures); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{sistem, CCF}} = R_{\text{paralel indep}} \cdot R_C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Identifikasi potensi sumber gagal bersama sebelum mempercayai angka $0{,}9999$ dari model paralel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua server paralel di satu ruang berpendingin akan gagal bersamaan saat AC ruang tersebut mati. Latihan: Sebutkan 2 mitigasi fisik untuk menekan CCF.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar penuh IEC 61508 berada di luar cakupan pengantar ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab keterbatasan asumsi Bab 1.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dua komponen identik selalu memiliki keandalan gagal bersama $F^2$.</p>
  </details>

  <details>
  <summary><h3>B. Model faktor-$\beta$ sederhana</h3></summary>
  <p><strong>Catatan:</strong> Memecah laju gagal total $\lambda$ menjadi porsi independen $(1-\beta)\lambda$ dan porsi CCF $\beta\lambda$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung keandalan paralel 2 unit dengan faktor-$\beta$.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter $\beta \in [0, 1]$ (lazim 0,05–0,20 pada industri). Sumber: [S1] Ebeling (2019) Ch. 5 (§5.5 Common-Mode Failures); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_{\text{indep}} = (1 - \beta)\lambda$; $\lambda_C = \beta\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keandalan paralel untuk laju $(1-\beta)\lambda$, lalu kalikan oleh $e^{-\beta\lambda t}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua unit paralel identik ($R=0{,}90$, $\lambda t = 0{,}1054$) tanpa CCF memberi $R=0{,}9900$. Dengan $\beta=0{,}10$, $R_{\text{CCF}}$ jatuh menjadi 0,9814! Latihan: Hitung ulang untuk $\beta = 0{,}20$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model Multiple Greek Letter (MGL) lanjutan.</p>
  <h4>Keterkaitan</h4>
  <p>Mengkuantifikasi peringatan Bab 8.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $\beta = 0{,}10$ hanya mengurangi keandalan sebesar 0,001 padahal melompatkan peluang gagal $F$ berlipat-lipat!</p>
  </details>

  <details>
  <summary><h3>C. Batas plafon keandalan akibat CCF</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa berapa pun unit cadangan paralel ditambahkan ($n=2, 5, 10$), CCF menciptakan langit-langit keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas atas $R_{\max} = e^{-\beta\lambda t}$.</p>
  <h4>Poin bahasan</h4>
  <p>Saat $n \to \infty$, komponen independen menjadi sempurna tetapi blok $C$ tetap membatasi. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.5 Common-Mode Failures); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lim_{n\to\infty} R_{\text{CCF}}(n) = R_C = e^{-\beta\lambda t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan nilai $R_C$ terhadap target $R^*$ perusahaan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 8.B ($\beta=0{,}10, \lambda t=0{,}1054$), $R_C = 0{,}9895$ — bahkan 100 cadangan pun tak bisa menembus 0,99! Latihan: Berapa $\beta$ maksimum agar target 0,995 mungkin dicapai?</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian berlaku bila unit cadangan dibuat beragam (<em>diverse redundancy</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi batasan keras terhadap strategi paralel Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Terus membeli unit cadangan sejenis tanpa mengurangi faktor $\beta$.</p>
  </details>

  <details>
  <summary><h3>D. Strategi ketahanan: keragaman dan pemisahan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan dua cara utama menurunkan $\beta$: pemisahan fisik (<em>separation</em>) dan keragaman teknologi (<em>diversity</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang solusi untuk menekan CCF pada sistem kritis.</p>
  <h4>Poin bahasan</h4>
  <p>Contoh: dua jalur listrik dari gardu berbeda; dua merek perangkat berbeda. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.5 Common-Mode Failures); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; prinsip desain ketahanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek apakah tiap cadangan berbagi ruang, daya, pemasok, atau kode program yang sama.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem pengereman pesawat dan kendali penerbangan memakai pemasok/komputer berbeda untuk menurunkan $\beta$. Latihan: Terapkan prinsip pemisahan pada <em>router</em> cadangan kantor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar konstruksi tahan gempa teknik sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup teori CCF Bab 8; diikuti latihan di Subbab 8.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira cadangan 'bermerek sama dalam satu lemari' sudah tahan bencana.</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat mengukur lonjakan peluang gagal akibat CCF</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rasio $F_{\text{CCF}} / F_{\text{indep}}$ untuk melihat betapa besar dampak $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor perburukan risiko akibat CCF.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio perbandingan peluang gagal. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.5 Common-Mode Failures); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\text{Rasio} = F_{\text{CCF}} / F_{\text{indep}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua $F = 1 - R$ lalu bagi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 8.B, $F_{\text{indep}} = 0{,}0100$ sedangkan $F_{\text{CCF}} = 0,0186$ (naik lebih dari 1.9×!). Latihan: Tunjukkan bahwa dampak relatif CCF makin parah saat $R$ komponen mendekati 1.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi $\beta$ konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 8; masuk ke tabel susunan sistem Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya membandingkan 0,990 vs 0,980 tanpa melihat bahwa peluang gagal berlipat ganda.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Tabel susunan sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan format tabel evaluasi komponen dan sub-blok agar perhitungan RBD mudah diaudit.</p>

  <details>
  <summary><h3>A. Kolom wajib tabel inventaris komponen</h3></summary>
  <p><strong>Catatan:</strong> Merancang tabel induk berisi ID, fungsi, susunan, $R_i$, $F_i$, dan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel komponen lengkap bebas duplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: <code>ID</code>, <code>Komponen</code>, <code>Blok</code>, <code>R_i</code>, <code>F_i</code>, <code>Biaya</code>. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek baris: <code>R_i + F_i = 1,0000</code>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan desimal 4 digit untuk $R_i$ dan $F_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris <code>K1</code> menampilkan <code>Pompa A</code>, <code>Blok P1</code>, <code>R=0,9000</code>, <code>F=0,1000</code>, <code>Rp5jt</code>. Latihan: Lengkapi tabel 4 komponen seri-paralel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup nomor seri aset gudang.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan input rapi untuk Bab 10 & Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus kolom <code>F_i</code> sehingga rawan salah tanda saat menghitung paralel.</p>
  </details>

  <details>
  <summary><h3>B. Tabel reduksi bertahap blok RBD</h3></summary>
  <p><strong>Catatan:</strong> Mencatat setiap langkah penggabungan sub-blok beserta rumus yang dipakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendokumentasikan langkah reduksi dari lapis terdalam hingga total $R_S$.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: <code>Langkah</code>, <code>Blok Gabung</code>, <code>Tipe</code>, <code>Rumus</code>, <code>Hasil R</code>, <code>Hasil F</code>. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Baris terakhir adalah <code>R_S</code> sistem total.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Beri nama unik (<code>P1</code>, <code>S1</code>, <code>TOTAL</code>) di setiap baris reduksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Baris 1 <code>P1 = Paralel(K2, K3) = 0,9850</code>; Baris 2 <code>TOTAL = Seri(K1, P1) = 0,9358</code>. Latihan: Susun tabel 3 langkah untuk RBD Bab 4.E.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas diagram grafis CAD.</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah audit pihak kedua.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menulis satu angka akhir tanpa rincian blok antara.</p>
  </details>

  <details>
  <summary><h3>C. Kontrol integritas tabel keandalan</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa seluruh syarat matematis tabel dalam 30 detik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menangkap galat input seperti $R_i \gt 1$ atau seri $\gt \min R_i$.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga cek: (1) $0 \le R_i \le 1$; (2) <code>R_i + F_i = 1</code>; (3) hasil seri $\le \min$ dan paralel $\ge \max$. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh 3 cek wajib lolos tanpa pengecualian.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan pengecekan tiap kali satu baris tabel diubah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika baris <code>Seri(0,95; 0,90)</code> menampilkan hasil <code>0,98</code>, langsung tertangkap sebagai galat. Latihan: Audit satu tabel tiruan dengan 1 angka keliru.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti inspeksi fisik lapangan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keandalan seluruh hasil.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji batas setelah menyalin rumus antar-baris.</p>
  </details>

  <details>
  <summary><h3>D. Menyandingkan 3 opsi rancangan dalam satu tabel</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rancangan Dasar, Redundan <code>N+1</code>, dan Redundan <code>N+2</code> secara sejajar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu melihat <em>trade-off</em> keandalan, peluang gagal, dan biaya total.</p>
  <h4>Poin bahasan</h4>
  <p>Kolom: <code>Opsi</code>, <code>R_S</code>, <code>F_S</code>, <code>Downtime/thn</code>, <code>Biaya</code>. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Estimasi waktu henti kasar $= F_S \times 8.760$ jam/tahun.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tampilkan selisih <code>F_S</code> dan biaya tambahan tiap peningkatan opsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Opsi <code>R=0,99</code> menyisakan 87,6 jam henti/thn; <code>R=0,999</code> hanya 8,76 jam/thn. Latihan: Hitung jam henti untuk <code>R=0,9999</code> (0,88 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Downtime adalah taksiran proporsional sederhana.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan pemilihan rancangan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menampilkan kolom <code>R_S</code> tanpa menerjemahkannya ke jam henti atau biaya.</p>
  </details>

  <details>
  <summary><h3>E. Latihan menyusun lembar kerja lengkap 5 komponen</h3></summary>
  <p><strong>Catatan:</strong> Merakit tabel inventaris, tabel reduksi, dan kontrol integritas untuk satu sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan seluruh blok tabel tanpa galat.</p>
  <h4>Poin bahasan</h4>
  <p>Dataset 5 komponen campuran. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek seluruh 3 aturan Subbab 9.C.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan nilai <code>I_B</code> komponen paling kritis di baris catatan bawah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Lembar kerja lengkap sistem suplai air gedung 5 komponen berakhir di <code>R_S = 0,9620</code>. Latihan: Tambahkan satu opsi cadangan baru dan ukur perubahannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas makro spreadsheet.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 9; membuka pemilihan rancangan Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memperbarui total biaya saat menambah cadangan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Memilih rancangan sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini memadukan keandalan, kepentingan Birnbaum, dan ketahanan CCF untuk memilih rancangan paling tepat guna.</p>

  <details>
  <summary><h3>A. Menyusun kriteria keputusan desain</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan target minimum $R^*$, plafon anggaran, dan batas CCF sebelum memilih desain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyaring kandidat desain berdasarkan syarat wajib (<em>must-have</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Kriteria: target $R^*$, anggaran $B$, ruang fisik, dan kemudahan pemeliharaan. Sumber: [S1] Ebeling (2019) Ch. 5 &amp; Ch. 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kandidat layak jika $R_S \ge R^*$ dan $\text{Biaya} \le B$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Buang opsi yang gagal memenuhi target $R^*$ sebelum membandingkan harga.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk target $R^* = 0{,}99$, opsi seri tunggal $0{,}95$ langsung gugur walau paling murah. Latihan: Tetapkan tiga kriteria untuk pompa air rumah sakit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas regulasi perizinan keselamatan nuklir.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan seluruh alat Bab 2–9.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih opsi termurah tanpa memverifikasi apakah melampaui target minimum $R^*$.</p>
  </details>

  <details>
  <summary><h3>B. Memilih antara meningkatkan kualitas vs menambah cadangan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua jalan: membeli komponen lebih mahal ($R$ tinggi) atau menduplikasi komponen standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung opsi mana memberi $R_S$ lebih tinggi per rupiah.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan satu unit $R=0{,}99$ vs dua unit paralel $R=0{,}90$. Sumber: [S1] Ebeling (2019) Ch. 5 &amp; Ch. 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keduanya memiliki $R_S = 0{,}99$ (independen), tetapi ketahanan fisik dan CCF-nya berbeda.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan biaya total, dampak CCF, dan kemudahan perawatan kedua opsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua pompa $R=0{,}90$ seharga Rp4jt/unit (total Rp8jt) memberi $R_P=0{,}99$ dan tetap bisa dirawat tanpa mematikan sistem, mengalahkan satu pompa Rp10jt ber-$R=0{,}99$. Latihan: Kapan satu unit lebih mahal tetap lebih baik?</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan biaya listrik operasional.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan Bab 3 dan Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan dua opsi ber-$R_S$ sama tanpa mengecek kemudahan perawatan dan CCF.</p>
  </details>

  <details>
  <summary><h3>C. Mengatasi Single Point of Failure (SPOF)</h3></summary>
  <p><strong>Catatan:</strong> Memprioritaskan anggaran untuk menghilangkan blok seri yang tidak memiliki cadangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi SPOF dari diagram RBD dan menghitung dampak penggandaannya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi <em>Single Point of Failure</em> ($R_S(0_i) = 0$). Sumber: [S1] Ebeling (2019) Ch. 5 &amp; Ch. 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen $i$ adalah SPOF jika dan hanya jika $R_S(X_i=0) = 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai semua blok seri tunggal yang melintasi seluruh jalur diagram.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>Seri(UPS, Paralel(Server1, Server2))</code>, satu unit UPS adalah SPOF. Menggandakan UPS menaikkan $R_S$ jauh lebih tinggi dibanding menambah Server3. Latihan: Temukan SPOF pada RBD rumah Anda.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup redundansi jaringan BGP internet.</p>
  <h4>Keterkaitan</h4>
  <p>Penerapan langsung Birnbaum Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan SPOF tetap tunggal karena merasa 'servernya sudah punya cadangan'.</p>
  </details>

  <details>
  <summary><h3>D. Menyeimbangkan ketahanan dan kesederhanaan</h3></summary>
  <p><strong>Catatan:</strong> Menghindari desain terlalu rumit yang justru sulit dirawat dan rawan salah operasi manusia.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai titik berhenti rasional sebelum menambah lapisan cadangan baru.</p>
  <h4>Poin bahasan</h4>
  <p>Efek kompleksitas dan <em>human error</em>. Sumber: [S1] Ebeling (2019) Ch. 5 &amp; Ch. 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika tambahan cadangan hanya menaikkan $R_S$ di bawah $0{,}001$ namun melipatgandakan kerumitan, hentikan penambahan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan perbandingan biaya-keandalan Bab 16 sebagai pemutus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah cadangan ke-3 pada pompa yang sudah $R=0{,}999$ jarang sebanding dengan biaya katup dan pipa tambahan. Latihan: Tulis 2 kalimat alasan menghentikan penambahan di $n=2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengecualian berlaku untuk sistem keselamatan jiwa (penerbangan/medis).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keputusan desain Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semakin banyak sakelar dan cadangan otomatis semakin aman.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memilih 1 dari 3 rancangan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan pemenang di antara tiga alternatif desain lengkap dengan alasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis memo rekomendasi 3 kalimat berbasis angka $R_S$, SPOF, dan biaya.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga opsi dengan biaya dan keandalan berjenjang. Sumber: [S1] Ebeling (2019) Ch. 5 &amp; Ch. 6.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pilih opsi termurah yang memenuhi $R_S \ge R^*$ dan bebas SPOF kritis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Susun tabel perbandingan ringkas sebelum menulis rekomendasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Opsi A ($0{,}95$, Rp10jt — gugur), Opsi B ($0{,}992$, Rp18jt — lulus!), Opsi C ($0{,}994$, Rp32jt — terlalu mahal) $\implies$ pilih B. Latihan: Evaluasi ulang bila target naik menjadi $R^* = 0{,}993$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses tender vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10; masuk ke katalog kesalahan umum Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih Opsi C semata-mata karena angka $R_S$ paling tinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Kesalahan umum keandalan sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkatalogkan lima kesalahan paling sering saat memodelkan keandalan sistem beserta cara mendeteksinya.</p>

  <details>
  <summary><h3>A. Tertukar rumus seri dan paralel</h3></summary>
  <p><strong>Catatan:</strong> Mencegah pemakaian $R_1 R_2$ untuk cadangan atau $1-(1-R_1)(1-R_2)$ untuk rantai seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu langsung menangkap salah rumus lewat uji batas $\min R_i$ dan $\max R_i$.</p>
  <h4>Poin bahasan</h4>
  <p>Uji batas wajib pada setiap perhitungan. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seri $\le \min R_i$; Paralel $\ge \max R_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil langsung terhadap input komponen.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika hasil paralel (0,90; 0,80) keluar <code>0,72</code>, pasti salah memakai rumus seri. Latihan: Perbaiki menjadi <code>0,98</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak ada pengecualian.</p>
  <h4>Keterkaitan</h4>
  <p>Mengunci Bab 2–3.</p>
  <h4>Kesalahan umum</h4>
  <p>Meneruskan hasil ke tahap laporan tanpa mengecek batas atas/bawah.</p>
  </details>

  <details>
  <summary><h3>B. Mengabaikan kegagalan bersama (CCF)</h3></summary>
  <p><strong>Catatan:</strong> Menyadari ilusi 'enam sembilan' (0,999999) dari rumus paralel independen murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa ada tidaknya ketergantungan daya, ruang, atau perangkat lunak.</p>
  <h4>Poin bahasan</h4>
  <p>Uji realisme $\beta \gt 0$. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada CCF $\beta=0{,}10$, keandalan paralel tak pernah menembus $e^{-\beta\lambda t}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan: 'Peristiwa apa yang bisa menjatuhkan kedua unit sekaligus?'</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua <em>router</em> yang dicolok ke satu stopkontak sama gagal bersama saat sekring putus. Latihan: Perbaiki desain itu agar tidak memiliki CCF listrik.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas model kopula kompleks.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjual janji <code>uptime 99,999%</code> di atas satu sumber listrik PLN.</p>
  </details>

  <details>
  <summary><h3>C. Melupakan keandalan sakelar/penghubung</h3></summary>
  <p><strong>Catatan:</strong> Menangkap titik gagal tunggal tersembunyi pada sistem <em>cold standby</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memasukkan blok seri $R_{\text{sw}}$ ke dalam RBD cadangan.</p>
  <h4>Poin bahasan</h4>
  <p>Sakelar ATS, relai, dan detektor sebagai SPOF. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{stby, sw}} = e^{-\lambda t}(1 + R_{\text{sw}} \lambda t)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gambar blok sakelar eksplisit pada setiap diagram cadangan dingin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Genset 0,99 dengan sakelar ATS 0,90 hanya menghasilkan keandalan di sekitar 0,90! Latihan: Hitung dampak menaikkan $R_{\text{sw}}$ ke 0,99.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas protokol jaringan <em>failover</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menguatkan Bab 5.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggambar blok cadangan tanpa memasukkan mekanisme pemindahnya.</p>
  </details>

  <details>
  <summary><h3>D. Mencampur satuan waktu laju gagal $\lambda$ dan $t$</h3></summary>
  <p><strong>Catatan:</strong> Mencegah hasil <code>exp(-0.001 * 5)</code> saat $\lambda$ per jam dan $t$ dalam hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyamakan satuan $\lambda$ dan $t$ sebelum menghitung $\lambda t$.</p>
  <h4>Poin bahasan</h4>
  <p>Cek besaran tak berdimensi $\lambda \cdot t$. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\lambda$ dalam <code>/jam</code> dan $t$ dalam <code>hari</code>, konversi $t_{\text{jam}} = 24 \cdot t_{\text{hari}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis satuan eksplisit di sebelah setiap angka $\lambda$ dan $t$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lambda = 0{,}001$/jam selama 5 hari (120 jam) memberi $\lambda t = 0{,}12$ (bukan $0{,}005$!). Latihan: Hitung untuk 1 tahun (8.760 jam).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas tahun kabisat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin keakuratan Bab 2.B dan Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengalikan laju gagal tahunan dengan jumlah hari.</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit RBD 5 poin</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan pencegahan Bab 11.A–D ke dalam 5 langkah audit cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit satu diagram dan hasil hitung keandalan dalam dua menit.</p>
  <h4>Poin bahasan</h4>
  <p>Lima poin: (1) uji batas seri/paralel, (2) cek CCF, (3) cek sakelar/SPOF, (4) cek satuan $\lambda t$, (5) cek <code>R+F=1</code>. Sumber: [S1] Ebeling (2019) Ch. 5; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor audit = jumlah poin lolos dari 5.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Centang tiap poin sebelum menyetujui rancangan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Desain yang lolos 5/5 siap dipakai di laporan kasus <em>data center</em> Bab 18. Latihan: Audit satu rancangan fiktif dan catat 2 perbaikan.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti sertifikasi keamanan industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11; membuka bank latihan Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menerima angka simulasi tanpa audit logis.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Latihan susunan seri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan kecepatan dan ketepatan perhitungan $R_S$, $\lambda_S$, $MTTF_S$, serta alokasi target seri.</p>

  <details>
  <summary><h3>A. Soal seri 3 hingga 5 komponen</h3></summary>
  <p><strong>Catatan:</strong> Melatih perkalian presisi $R_S = \prod R_i$ dengan verifikasi batas bawah Bonferroni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_S$ dan $F_S$ secara akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Dua soal variasi 3 dan 5 komponen. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_S = \prod R_i$; $F_S = 1 - R_S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Verifikasi $R_S \le \min_i R_i$ di setiap soal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 5 komponen seri identik $R=0{,}98$ memberi $R_S = 0{,}98^5 = 0{,}9039$ ($F_S = 0{,}0961$). Latihan: Hitung untuk 8 komponen identik $R=0{,}99$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum melibatkan cadangan paralel.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2.A; dilanjutkan $\lambda$ di Subbab 12.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan hasil antara terlalu dini.</p>
  </details>

  <details>
  <summary><h3>B. Soal laju gagal $\lambda_S$ dan MTTF seri</h3></summary>
  <p><strong>Catatan:</strong> Melatih penjumlahan laju gagal dan konversi satuan jam vs tahun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\lambda_S$, $MTTF_S$, dan $R_S(t)$.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga komponen berbeda satuan (per jam dan per 1.000 jam). Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\lambda_S = \sum \lambda_i$; $MTTF_S = 1/\lambda_S$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Seragamkan seluruh $\lambda_i$ ke <code>/jam</code> terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $\lambda = 0{,}001; 0{,}002; 0{,}002$/jam memberi $\lambda_S = 0{,}005$/jam, $MTTF_S = 200$ jam, $R_S(100) = e^{-0{,}5} = 0{,}6065$. Latihan: Hitung $R_S(50)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model laju gagal konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2.B; dilanjutkan alokasi di Subbab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan angka MTTF alih-alih angka $\lambda_i$.</p>
  </details>

  <details>
  <summary><h3>C. Soal alokasi target komponen seri</h3></summary>
  <p><strong>Catatan:</strong> Menentukan nilai $R_i$ minimum yang seragam agar sistem seri mencapai target.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $(R^*)^{1/n}$.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi $n=4, 6, 10$ untuk target $R^* = 0{,}95$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_i = (R^*)^{1/n}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek balik dengan memangkatkan $R_i^n$ agar tepat kembali ke $R^*$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=6$ dan $R^*=0{,}95$, diperoleh $R_i = 0{,}95^{1/6} = 0{,}9915$. Latihan: Hitung untuk $n=12$.</p>
  <h4>Batas Cakupan</h4>
  <p>Alokasi berbiaya tidak merata di luar lingkup bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 2.D; kunci penuh di Subbab 12.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi $0{,}95$ oleh $6$.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi kunci seri</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan verifikasi langkah demi langkah seluruh soal Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengecek setiap hasil dengan batas Bonferroni $1 - \sum F_i$.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci lengkap toleransi $\pm 0{,}0005$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$1 - \sum F_i \le R_S \le \min_i R_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hasil hitung terhadap batas bawah cepat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Latihan Subbab 12.A ($0{,}99^8 = 0{,}9227$) berada sedikit di atas taksiran $1 - 0{,}08 = 0{,}9200$ (valid!). Latihan: Verifikasi Subbab 12.C.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup validasi Bab 12; dirangkum di Subbab 12.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengecek konsistensi satuan jam/hari.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan penguasaan susunan seri</h3></summary>
  <p><strong>Catatan:</strong> Merekam kesiapan sebelum masuk bank latihan paralel Bab 13.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa sistem seri banyak komponen menuntut kualitas sangat tinggi.</p>
  <h4>Poin bahasan</h4>
  <p>Target ketuntasan $\ge 80\%$ benar. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ulangi Subbab 2.B bila masih keliru antara $\lambda$ dan MTTF.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memahami bahwa 100 komponen seri $R=0{,}99$ hanya memiliki $R_S = 0{,}99^{100} = 0{,}3660$. Latihan: Hitung $R_i$ agar 100 komponen seri mencapai 0,90 ($0{,}9989$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penilaian daring.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12; membuka latihan paralel Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan efek penurunan eksponensial seri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan susunan paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memantapkan perhitungan $R_P$, $F_P$, jumlah cadangan $n$, dan perbandingan $MTTF$ paralel aktif.</p>

  <details>
  <summary><h3>A. Soal paralel 2 dan 3 komponen berbeda</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan lewat $1 - \prod F_i$ tanpa tertukar $R_i$ dan $F_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan soal paralel berbeda keandalan secara cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Dua soal variasi 2 dan 3 unit paralel. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_P = 1 - \prod (1 - R_i)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ubah semua $R_i$ ke $F_i$ terlebih dahulu di baris terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Paralel (0,80; 0,85; 0,90) memberi $F_P = 0{,}20 \times 0{,}15 \times 0{,}10 = 0{,}0030 \implies R_P = 0{,}9970$. Latihan: Hitung bila unit 0,90 dilepas.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen tanpa CCF.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.A; dilanjutkan jumlah cadangan di Subbab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $0{,}80 \times 0{,}85 \times 0{,}90 = 0{,}612$.</p>
  </details>

  <details>
  <summary><h3>B. Soal menentukan jumlah cadangan $n$</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan logaritma dan pembulatan ke atas (<em>ceiling</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan $n$ minimum agar melampaui target $R^*$.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi komponen $R=0{,}70$ dan $R=0{,}85$ menuju $R^* = 0{,}999$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$n = \lceil \ln(1 - R^*) / \ln(1 - R) \rceil$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selalu uji $n$ dan $n-1$ untuk memastikan $n$ adalah nilai minimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $R=0{,}70, R^*=0{,}999$: $\ln(0{,}001)/\ln(0{,}30) = 5{,}74 \implies n = 6$ ($R_6 = 0{,}9993$). Latihan: Ulangi untuk $R=0{,}85$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memasukkan batas anggaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.D; dilanjutkan MTTF di Subbab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan $5{,}74$ ke bawah bila salah paham.</p>
  </details>

  <details>
  <summary><h3>C. Soal MTTF paralel aktif vs standby dingin</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua mode operasi untuk laju gagal $\lambda$ yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan faktor $1{,}5/\lambda$ vs $2/\lambda$ untuk 2 unit identik.</p>
  <h4>Poin bahasan</h4>
  <p>Variasi $\lambda = 0{,}0005$/jam. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aktif: $1{,}5/\lambda$; Dingin ideal: $2/\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua nilai MTTF lalu cari persentase keunggulannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $\lambda=0{,}0005$/jam ($MTTF_1 = 2.000$ jam): aktif = 3.000 jam, dingin ideal = 4.000 jam (+33,3%). Latihan: Hitung untuk 2 unit aktif dengan $R_{\text{sw}}=0{,}8$ dingin.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi laju gagal konstan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji Bab 3.C & Bab 5.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap keduanya menghasilkan MTTF sama.</p>
  </details>

  <details>
  <summary><h3>D. Pembahasan dan verifikasi kunci paralel</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa langkah hitung seluruh soal Bab 13 lewat uji batas $R_P \ge \max R_i$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menemukan galat perkalian $F_i$ secara cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Kunci toleransi $\pm 0{,}0005$. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji batas wajib pada setiap kunci.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa ulang konversi $F = 1 - R$ sebelum perkalian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Latihan Subbab 13.B ($R=0{,}85, R^*=0{,}999$): $n = \lceil \ln(0{,}001)/\ln(0{,}15) \rceil = \lceil 3{,}64 \rceil = 4$ ($R_4 = 0{,}9995$). Latihan: Cek nilai $R_3$ ($0{,}9966$).</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti latihan mandiri.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup validasi Bab 13; dirangkum di Subbab 13.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di angka desimal $n=3{,}64$ tanpa pembulatan ke atas.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan penguasaan paralel</h3></summary>
  <p><strong>Catatan:</strong> Memastikan kelancaran penuh sebelum masuk soal cerita nyata Bab 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum perbedaan paralel aktif, <em>cold standby</em>, dan <em>k-dari-n</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Target ketuntasan $\ge 80\%$ benar. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tinjau ulang Bab 3.B jika ragu soal <em>diminishing returns</em>.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menambah cadangan ke-2 jauh lebih bernilai daripada cadangan ke-5 pada komponen $R=0{,}90$. Latihan: Tulis 1 kalimat kapan memilih <em>standby</em> dingin.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas penilaian daring.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 13; membuka soal cerita Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan sakelar pada <em>standby</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Soal cerita jaringan listrik rumah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan skema listrik rumah sederhana (PLN, genset cadangan, panel/MCB utama, dan sakelar ATS) menjadi RBD dan angka keandalan nyata.</p>

  <details>
  <summary><h3>A. Memetakan instalasi listrik rumah ke RBD</h3></summary>
  <p><strong>Catatan:</strong> Mengenali mana komponen paralel (PLN + genset) dan mana yang seri (panel utama, MCB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar RBD listrik rumah tanpa keliru meletakkan panel utama di cabang paralel.</p>
  <h4>Poin bahasan</h4>
  <p>Model: <code>Paralel(PLN, Genset) → Seri(ATS, Panel MCB)</code>. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1–§5.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan sumber $= 1 - (1 - R_{\text{PLN}})(1 - R_{\text{Genset}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai mana komponen yang jika rusak mematikan seluruh rumah (SPOF).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $R_{\text{PLN}}=0{,}96$, $R_{\text{Genset}}=0{,}92$, $R_{\text{ATS}}=0{,}97$, $R_{\text{MCB}}=0{,}99$, sumber paralel bernilai $1 - 0{,}04(0{,}08) = 0{,}9968$. Latihan: Gambar ulang RBD jika genset dihidupkan manual tanpa ATS.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan panduan pemasangan listrik fisik (ikuti standar PUIL).</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4.A dan Bab 5.C ke objek akrab.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira punya genset membuat listrik rumah tidak pernah padam meski MCB rusak.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung keandalan total jaringan rumah</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan sumber paralel dengan blok seri ATS dan MCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperoleh angka keandalan total dan taksiran jam padam per tahun.</p>
  <h4>Poin bahasan</h4>
  <p>Hitung <code>R_total = R_sumber × R_ATS × R_MCB</code>. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1–§5.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{total}} = 0{,}9968 \times 0{,}97 \times 0{,}99 = 0{,}9572$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Konversi ketidakandalan $F$ ke perkiraan jam padam setahun ($F \times 8.760$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada data Subbab 14.A, $R_{\text{total}} = 0{,}9572$ (turun di bawah PLN tunggal 0,96 karena ATS hanya 0,97!). Latihan: Hitung $R_{\text{total}}$ jika ATS dinaikkan ke 0,998.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan waktu perbaikan (<em>MTTR</em>).</p>
  <h4>Keterkaitan</h4>
  <p>Membuktikan dampak SPOF sakelar Bab 11.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah genset tanpa mengecek kualitas sakelar pemindah ATS.</p>
  </details>

  <details>
  <summary><h3>C. Menganalisis mana komponen paling kritis (Birnbaum)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $I_B$ untuk PLN, genset, ATS, dan MCB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprioritaskan perbaikan pada ATS dibanding membeli genset kedua.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan langsung Bab 7.C. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1–§5.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$I_B(\text{ATS}) = R_{\text{sumber}} \times R_{\text{MCB}} = 0{,}9868$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan nilai $I_B$ keempat komponen dari terbesar ke terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $I_B(\text{ATS}) = 0{,}9868$, $I_B(\text{MCB}) = 0{,}9669$, $I_B(\text{PLN}) = 0{,}0768$, $I_B(\text{Genset}) = 0{,}0384$. Jelas ATS paling kritis! Latihan: Buktikan menaikkan ATS $+0{,}02$ jauh melampaui efek menambah genset baru.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen antar komponen.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan teori Birnbaum dengan kasus rumah tangga.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli genset cadangan kedua saat masalah sebenarnya berada di ATS murah.</p>
  </details>

  <details>
  <summary><h3>D. Menghitung dampak perbaikan bertahap</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan opsi peningkatan kualitas ATS vs penambahan UPS lokal untuk komputer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kenaikan $R_S$ untuk tiap opsi perbaikan.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi sebelum vs sesudah perbaikan. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1–§5.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta R_S = I_B(i) \cdot \Delta R_i$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung ulang $R_{\text{total}}$ setelah mengganti ATS ke 0,998.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Meningkatkan ATS dari 0,970 ke 0,998 ($\Delta = +0{,}028$) menaikkan $R_{\text{total}}$ dari 0,9572 menjadi <strong>0,9849</strong> (lompatan +2,77%!). Latihan: Hitung keandalan bila MCB juga ditingkatkan ke 0,998.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas harga tukang listrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup keputusan perbaikan Subbab 14.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira biaya terbesar selalu memberi dampak keandalan terbesar.</p>
  </details>

  <details>
  <summary><h3>E. Cek bahaya CCF pada instalasi rumah</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bencana tunggal yang melumpuhkan PLN sekaligus genset.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencatat risiko banjir atau korsleting panel utama sebagai CCF.</p>
  <h4>Poin bahasan</h4>
  <p>Evaluasi pemisahan fisik ruang genset dan panel. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.1–§5.3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; checklist ketahanan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan genset diletakkan lebih tinggi dan memiliki proteksi arus lebih terpisah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Banjir setinggi 1 meter yang merendam panel utama adalah CCF yang memutus seluruh jalur. Latihan: Tulis 2 tindakan pencegahan CCF rumah tangga.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukan pengganti inspeksi keselamatan resmi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14; membuka taksiran cepat Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung angka independen tanpa melihat lokasi fisik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Menaksir keandalan sistem</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan cara menaksir cepat batas bawah dan batas atas keandalan sistem kompleks menggunakan pendekatan <em>rare event</em> dan batas potongan minimal.</p>

  <details>
  <summary><h3>A. Aproksimasi kejadian jarang (<em>rare-event</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menaksir $R_S \approx 1 - \sum F_{\text{cut}}$ saat seluruh peluang gagal komponen sangat kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung cepat ketidakandalan sistem dari daftar <em>minimal cut sets</em>.</p>
  <h4>Poin bahasan</h4>
  <p>Prinsip batas atas ketidakandalan $\sum P(C_j)$ (Rausand dkk., 2021). Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S1] Ebeling (2019) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$F_S \le \sum_{j=1}^{m} P(C_j) \implies R_S \ge 1 - \sum_{j=1}^{m} P(C_j)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung peluang gagal tiap <em>minimal cut set</em>, lalu jumlahkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada <code>Seri(1, Paralel(2,3))</code> dengan $F_1=0{,}01, F_2=0{,}02, F_3=0{,}02$: cut set $\{1\} = 0{,}0100$, $\{2,3\} = 0{,}0004 \implies F_S \le 0{,}0104$ (eksak 0,010396!). Latihan: Terapkan pada sistem dengan dua SPOF.</p>
  <h4>Batas Cakupan</h4>
  <p>Meleset bila peluang gagal komponen besar ($\gt 0{,}1$).</p>
  <h4>Keterkaitan</h4>
  <p>Mempermudah analisis RBD besar tanpa ekspansi panjang.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira aproksimasi selalu lebih tinggi dari nilai eksak $F_S$ (padahal selalu batas atas!).</p>
  </details>

  <details>
  <summary><h3>B. Menaksir batas atas dari <em>minimal path sets</em></h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas atas $R_S$ memakai peluang seluruh jalur gagal bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjepit nilai eksak $R_S$ di antara batas bawah (<em>cut</em>) dan batas atas (<em>path</em>).</p>
  <h4>Poin bahasan</h4>
  <p>Batas Esary-Proschan: $\prod (1 - P(C_j)) \le R_S \le 1 - \prod (1 - P(P_k))$. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S1] Ebeling (2019) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_{\text{bawah}} \le R_S \le R_{\text{atas}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung kedua batas untuk menjepit keandalan jaringan jembatan tanpa dekomposisi penuh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Bila batas bawah 0,975 dan batas atas 0,982, nilai eksak pasti jatuh dalam selang <code>[0,975; 0,982]</code>. Latihan: Hitung batas bawah <em>cut set</em> untuk <code>Seri(0,99; 0,99)</code>.</p>
  <h4>Batas Cakupan</h4>
  <p>Bukti teorema Esary-Proschan berada di luar lingkup buku.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Subbab 15.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar mana batas bawah (<em>cut sets</em>) dan mana batas atas (<em>path sets</em>).</p>
  </details>

  <details>
  <summary><h3>C. Mengenali suku dominan (<em>order-1 vs order-2</em>)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahwa satu <em>cut set</em> orde-1 (SPOF) langsung mendominasi ratusan <em>cut set</em> orde-2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memangkas waktu hitung dengan menyaring <em>cut set</em> orde-1 terlebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan skala $F = 10^{-2}$ vs $F^2 = 10^{-4}$. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S1] Ebeling (2019) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>SPOF orde-1 menyumbang $100\times$ lebih besar daripada pasangan paralel orde-2 pada $F=0{,}01$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutkan <em>cut sets</em> menurut jumlah komponennya (orde 1, orde 2, orde 3).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Satu konektor $F=0{,}01$ ($10^{-2}$) setara risikonya dengan <strong>100</strong> pasang cadangan paralel $F^2 = 10^{-4}$. Latihan: Tunjukkan berapa kali lebih kecil <em>cut set</em> orde-3.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila komponen orde-2 sangat rapuh ($F=0{,}5$).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan <em>cut sets</em> ke prioritas SPOF Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghabiskan waktu menghitung <em>cut set</em> orde-3 sementara SPOF diabaikan.</p>
  </details>

  <details>
  <summary><h3>D. Menyimpulkan status keandalan dalam notasi 'sembilan' (<em>nines</em>)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan $R_S$ desimal ke istilah industri <code>two nines</code> hingga <code>five nines</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi $R_S = 0{,}999$ menjadi <code>three nines</code> (8,76 jam/tahun).</p>
  <h4>Poin bahasan</h4>
  <p>Tabel standar <code>99%</code>, <code>99,9%</code>, <code>99,99%</code>, <code>99,999%</code>. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S1] Ebeling (2019) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah 'sembilan' $= -\log_{10}(1 - R_S)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek jumlah digit <code>9</code> berurutan sesudah koma.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>99,99%</code> (<em>four nines</em>) berarti peluang gagal $10^{-4}$ ($pprox 52{,}6$ menit/tahun). Latihan: Hitung menit henti/tahun untuk <code>five nines</code> (5,26 menit).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka jam adalah rata-rata jangka panjang.</p>
  <h4>Keterkaitan</h4>
  <p>Bahasa komunikasi umum di <em>data center</em> Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira perbedaan 99,9% dan 99,99% itu sepele (padahal 10 kali lipat!).</p>
  </details>

  <details>
  <summary><h3>E. Latihan cepat uji kewajaran angka keandalan</h3></summary>
  <p><strong>Catatan:</strong> Menyaring tiga klaim desain menggunakan batas <em>rare-event</em> dan <em>nines</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menolak klaim tidak realistis secara cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga skenario cek cepat. Sumber: [S2] Rausand, Barros, &amp; Høyland (2021); [S1] Ebeling (2019) Ch. 5.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Periksa apakah masih ada SPOF orde-1 yang menghalangi target <em>nines</em>.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan jumlah sembilan klaim terhadap SPOF terlemah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Klaim <code>99,999%</code> pada sistem yang memiliki satu sakelar <code>99,9%</code> langsung ditolak karena batas atas maksimalnya hanya <code>99,9%</code>. Latihan: Audit dua klaim serupa.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan perhitungan eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15; membuka biaya cadangan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Percaya klaim <code>five nines</code> tanpa memeriksa SPOF seri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Keandalan dan biaya cadangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan <em>trade-off</em> ekonomi antara biaya pembelian cadangan dan penghematan biaya kerugian akibat kegagalan sistem (<em>expected failure cost</em>).</p>

  <details>
  <summary><h3>A. Total biaya harapan = biaya cadangan + biaya gagal</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi biaya total agar keputusan jumlah cadangan $n$ objektif secara ekonomi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $TC(n) = n \cdot c_u + (1 - R_P(n)) \cdot C_{\text{gagal}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Biaya per unit $c_u$; penalti sekali gagal/downtime $C_{\text{gagal}}$. Sumber: [S1] Ebeling (2019) Ch. 8 (§8.1.2 Economic Analysis &amp; Redundancy).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TC(n) = n \cdot c_u + F_S(n) \cdot C_{\text{gagal}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi $TC(n)$ untuk $n = 1, 2, 3, 4$ dan pilih nilai $n$ dengan total biaya terendah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika $c_u =$ Rp10jt, $C_{\text{gagal}} =$ Rp500jt, dan $R=0{,}90$: $n=1 \to 10 + 50 = 60$jt; $n=2 \to 20 + 5 = 25$jt (OPTIMAL!); $n=3 \to 30 + 0{,}5 = 30{,}5$jt. Latihan: Cari $n$ optimal jika $C_{\text{gagal}} =$ Rp2 miliar.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup nilai waktu uang multi-tahun (lihat Buku 19).</p>
  <h4>Keterkaitan</h4>
  <p>Memberi jawaban ekonomi atas <em>diminishing returns</em> Bab 3.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah cadangan terus sampai $R_S$ setinggi mungkin tanpa membandingkan biaya vs kerugian.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung biaya per tambahan keandalan ($\Delta C / \Delta R$)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur rasio efisiensi tiap rupiah yang dibelanjakan untuk menaikkan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih urutan peningkatan paling hemat menggunakan rasio biaya marginal.</p>
  <h4>Poin bahasan</h4>
  <p>Rasio <em>marginal cost of reliability</em>. Sumber: [S1] Ebeling (2019) Ch. 8 (§8.1.2 Economic Analysis &amp; Redundancy).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$MCR = \dfrac{\Delta \text{Biaya}}{\Delta R_S}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung rasio untuk setiap opsi peningkatan dan ambil opsi dengan $MCR$ terkecil terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 16.A, beralih $n=1\to 2$ berbiaya Rp10jt/$0{,}09 = $ Rp111jt per 1,0 keandalan; beralih $n=2\to 3$ melonjak ke Rp10jt/$0{,}009 = $ Rp1,11 miliar! Latihan: Hitung MCR untuk $n=3\to 4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perhatikan satuan rupiah per unit $R$ atau per jam <em>downtime</em>.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 7.D dan keputusan anggaran.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira biaya cadangan ke-3 sama murahnya dalam efisiensi dengan cadangan ke-2.</p>
  </details>

  <details>
  <summary><h3>C. Menggunakan $I_B$ untuk alokasi anggaran perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Memilih komponen terbaik untuk ditingkatkan bila anggaran perbaikan terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memaksimalkan $\Delta R_S / \text{Biaya}_i = I_B(i) \Delta R_i / \text{Biaya}_i$.</p>
  <h4>Poin bahasan</h4>
  <p>Indeks efisiensi perbaikan berbasis Birnbaum. Sumber: [S1] Ebeling (2019) Ch. 8 (§8.1.2 Economic Analysis &amp; Redundancy).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$E_i = \dfrac{I_B(i) \cdot \Delta R_i}{\text{Biaya}_i}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $E_i$ untuk setiap kandidat peningkatan dan prioritaskan yang tertinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Komponen A ($I_B=0{,}95, \Delta R=0{,}02$, biaya Rp5jt $\to E=0{,}0038$/jt) mengalahkan Komponen B ($I_B=0{,}10, \Delta R=0{,}05$, biaya Rp2jt $\to E=0{,}0025$/jt). Latihan: Ulangi jika biaya A naik menjadi Rp10jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan <em>greedy</em> untuk perubahan kecil.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan Birnbaum Bab 7 dengan ekonomi biaya.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih perbaikan termurah tanpa memperhitungkan nilai $I_B$-nya.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan nilai tambah cadangan dengan nilai impas kerugian</h3></summary>
  <p><strong>Catatan:</strong> Mencari seberapa besar $C_{\text{gagal}}$ agar penambahan 1 unit cadangan layak secara biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan $c_u \le \Delta R_S \cdot C_{\text{gagal}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Titik impas kerugian <em>downtime</em>. Sumber: [S1] Ebeling (2019) Ch. 8 (§8.1.2 Economic Analysis &amp; Redundancy).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$C_{\text{gagal}}^{\min} = \dfrac{c_u}{\Delta R_S}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi harga unit cadangan oleh kenaikan keandalan yang diberikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk $n=2\to 3$ pada $R=0{,}90, c_u=10$jt: cadangan ke-3 baru layak bila kerugian sekali gagal $\ge 10/0{,}009 = $ Rp1,11 miliar. Latihan: Hitung untuk $n=1\to 2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan risiko reputasi jangka panjang yang sulit dirupiahkan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyederhanakan komunikasi ke manajemen keuangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli cadangan mahal untuk sistem yang kerugian gagalnya jauh di bawah harga cadangan.</p>
  </details>

  <details>
  <summary><h3>E. Latihan optimasi biaya $n$ optimal</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan tabel <code>TC(n)</code> untuk memilih jumlah cadangan ideal 1 sampai 4 unit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan tabel lengkap dan menandai biaya minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Dataset $R=0{,}85, c_u=$ Rp15jt, $C_{\text{gagal}} =$ Rp800jt. Sumber: [S1] Ebeling (2019) Ch. 8 (§8.1.2 Economic Analysis &amp; Redundancy).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$TC(n) = 15n + 800(0{,}15)^n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keempat baris $n=1..4$ lalu pilih nilai terkecil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $n=1$: 135jt; $n=2$: 48jt (optimal!); $n=3$: 47,7jt (tipis sekali di bawah $n=2$!); $n=4$: 60,4jt. Latihan: Tentukan $n$ optimal jika $c_u =$ Rp20jt.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen tanpa CCF.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16; mengarah ke gabungan seri-paralel Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Berhenti di $n=2$ tanpa mengecek apakah $n=3$ sedikit lebih rendah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Gabungan seri dan paralel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesiskan seluruh metode — reduksi RBD, <em>k</em>-dari-<em>n</em>, Birnbaum, CCF, dan biaya — ke dalam satu alur kerja evaluasi sistem terpadu.</p>

  <details>
  <summary><h3>A. Alur kerja 5 langkah analisis keandalan lengkap</h3></summary>
  <p><strong>Catatan:</strong> Membakukan urutan dari spesifikasi fungsional hingga rekomendasi anggaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan seluruh 5 langkah pada sembarang RBD menengah.</p>
  <h4>Poin bahasan</h4>
  <p>Langkah: (1) gambar RBD & tandai SPOF, (2) hitung $R_S$ & $F_S$, (3) hitung $I_B$, (4) cek CCF faktor-$\beta$, (5) evaluasi biaya <code>TC(n)</code>. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3–§5.4); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada rumus baru; prosedur integratif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dokumentasikan hasil tiap langkah dalam satu halaman kerja terstruktur.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Menerapkan 5 langkah pada sistem pompa gedung sebelum membeli cadangan baru. Latihan: Sebutkan risiko bila langkah (4) dilewati.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemeliharaan prediktif berbasis sensor IoT.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prosedur untuk kajian kasus <em>data center</em> Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke rumus sebelum menggambar RBD lengkap.</p>
  </details>

  <details>
  <summary><h3>B. Matriks pemilihan model (seri, paralel, k/n, standby, jembatan)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan lima arsitektur utama berdasarkan cara kerja fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih model matematis yang tepat dalam 10 detik.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan syarat sukses, rumus utama, dan contoh fisik. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3–§5.4); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tabel ringkas 5 baris.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tanyakan apakah semua unit wajib hidup, cukup 1, cukup $k$, menunggu mati (<em>cold</em>), atau bercabang silang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem 2 AC aktif dari 3 terpasang → model 2-dari-3; genset darurat mati → <em>cold standby</em>. Latihan: Tentukan model untuk 3 server beban penuh dengan 1 cadangan dingin.</p>
  <h4>Batas Cakupan</h4>
  <p>Model hibrida kompleks dipecah menjadi beberapa sub-blok.</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan Bab 2–6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksa seluruh sistem ke rumus seri atau paralel sederhana saja.</p>
  </details>

  <details>
  <summary><h3>C. Menggabungkan <em>k</em>-dari-<em>n</em> di dalam rantai seri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sistem multi-lapis yang memiliki blok <code>N+1</code> di tengah rantai seri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mereduksi blok $k$-dari-$n$ terlebih dahulu baru mengalikannya ke blok seri.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk khas infrastruktur industri: <code>Seri(Blok A, Blok 2/3, Blok C)</code>. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3–§5.4); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$R_S = R_A \cdot R_{2/3} \cdot R_C$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan $R_{2/3}$ secara terpisah lalu masukkan ke perkalian seri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: $R_A=0{,}99$, blok 2-dari-3 ($R=0{,}90 \to 0{,}9720$), $R_C=0{,}99$ memberi $R_S = 0{,}9527$. Latihan: Hitung kenaikan $R_S$ bila blok tengah diubah ke 2-dari-4.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen antar lapis.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan langsung arsitektur <em>data center</em> Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $R_{2/3}$ dengan 3 atau lupa menyertakan blok pengapit.</p>
  </details>

  <details>
  <summary><h3>D. Cek konsistensi hasil antar-metode</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil reduksi RBD terhadap batas <em>cut set</em> dan dekomposisi komponen kunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi hasil tidak meleset akibat salah kelompok blok.</p>
  <h4>Poin bahasan</h4>
  <p>Uji silang: <code>R_bawah <= R_eksak <= R_atas</code>. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3–§5.4); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pastikan selisih terhadap taksiran <em>rare-event</em> kecil saat $F_i$ kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan cek silang minimal pada sistem bernilai investasi besar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada Subbab 17.C ($R_S=0{,}9527$), batas <em>rare-event</em> $1 - (0{,}01 + 0{,}028 + 0{,}01) = 0{,}9520$ (sangat dekat!). Latihan: Cek bila $R_A=R_C=0{,}995$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai uji kewajaran.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin mutu hitungan sebelum Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyajikan angka akhir tanpa uji batas <em>cut set</em>.</p>
  </details>

  <details>
  <summary><h3>E. Latihan integrasi 6 komponen multi-lapis</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan RBD 3 lapis lengkap dengan identifikasi SPOF dan efek CCF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuntaskan satu analisis menyeluruh sebelum memasuki kajian kasus penuh Bab 18.</p>
  <h4>Poin bahasan</h4>
  <p>Dataset 6 komponen. Sumber: [S1] Ebeling (2019) Ch. 5 (§5.3–§5.4); [S2] Rausand dkk. (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cek <code>R_S</code>, <code>I_B</code>, dan 1 uji skenario CCF.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tutup latihan dengan 1 rekomendasi perbaikan paling hemat biaya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengidentifikasi blok seri pengapit $R=0{,}98$ sebagai penghambat utama meski blok paralelnya sudah $0{,}999$. Latihan: Hitung target baru bila blok pengapit digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen kecuali saat cek CCF.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17; membuka kajian kasus <em>data center</em> Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan uji SPOF pada blok pengapit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Kajian kasus sistem pendingin data center</h2></summary>
<p><strong>Catatan:</strong> Bab penutup menerapkan seluruh 5 langkah evaluasi keandalan pada rancangan sistem pendingin <em>data center</em> (konfigurasi <code>N+1</code> dan <code>N+2</code> chiller dengan header pipa tunggal, daya, dan CCF).</p>

  <details>
  <summary><h3>A. Arsitektur dan data komponen pendingin data center</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kebutuhan beban 2 chiller aktif dari 3 atau 4 terpasang beserta jalur daya dan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar RBD 3 blok: <code>Suplai Daya → Blok Chiller (2/3) → Header Pipa</code>.</p>
  <h4>Poin bahasan</h4>
  <p>Data: Chiller $R=0{,}92$ (Rp200jt/unit), Daya $R=0{,}995$, Header Pipa $R=0{,}998$ (SPOF), kerugian <em>downtime</em> Rp5 miliar. Sumber: [S1] Ebeling (2019) Ch. 5–6; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Opsi <code>N+1</code> = 2-dari-3; Opsi <code>N+2</code> = 2-dari-4.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tandai header pipa tunggal dan daya tunggal sebagai komponen seri kritis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $R_{\text{chiller}}=0{,}92$, blok <code>N+1</code> (2-dari-3) memiliki $R_{2/3} = 3(0{,}92)^2(0{,}08) + 0{,}92^3 = 0{,}9818$. Latihan: Hitung $R_{2/4}$ untuk opsi <code>N+2</code> (0,9985).</p>
  <h4>Batas Cakupan</h4>
  <p>Model tidak mencakup waktu perbaikan fisik (<em>availability</em> MTTR).</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan seluruh konsep Bab 1–17; dihitung penuh di Subbab 18.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan blok daya dan pipa seri sehingga mengklaim keandalan <em>data center</em> sama dengan $R_{2/3}$ saja.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung keandalan sistem N+1 vs N+2</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan blok chiller dengan blok daya dan pipa seri untuk kedua opsi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan $R_S$ akhir dan perkiraan jam henti tahunan kedua rancangan.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan lengkap <code>R_S = R_daya × R_chiller_blok × R_pipa</code>. Sumber: [S1] Ebeling (2019) Ch. 5–6; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p><code>N+1</code>: $0{,}995 \times 0{,}9818 \times 0{,}998 = 0{,}9749$; <code>N+2</code>: $0{,}995 \times 0{,}9985 \times 0{,}998 = 0{,}9915$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sajikan berdampingan dengan <code>F_S</code> dan perkiraan jam henti per tahun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: <code>N+1</code> menyisakan $F=0{,}0251$ (220 jam/thn), sedangkan <code>N+2</code> menurunkan ke $F=0{,}0085$ (74 jam/thn — batasnya kini didominasi daya & pipa!). Latihan: Cek ulang perkalian kedua opsi.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi independen antar ketiga blok.</p>
  <h4>Keterkaitan</h4>
  <p>Menyelesaikan metrik dasar kasus; dilanjutkan Birnbaum & CCF di Subbab 18.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan <code>N+2</code> otomatis mencapai <em>four nines</em> padahal blok daya masih 0,995.</p>
  </details>

  <details>
  <summary><h3>C. Analisis Birnbaum dan risiko CCF ruang chiller</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa setelah memakai <code>N+2</code>, prioritas terbesar berpindah ke blok daya dan pipa (SPOF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $I_B$ daya/pipa vs chiller dan menguji CCF faktor-$\beta = 0{,}10$.</p>
  <h4>Poin bahasan</h4>
  <p>Penerapan Bab 7 dan Bab 8 pada <em>data center</em> nyata. Sumber: [S1] Ebeling (2019) Ch. 5–6; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada <code>N+2</code>: $I_B(\text{Daya}) = 0{,}9965$, $I_B(\text{Pipa}) = 0{,}9935$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunjukkan bahwa menggandakan jalur daya/pipa memberi lompatan jauh lebih besar daripada membeli chiller ke-5.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika suplai daya digandakan paralel ($R_{\text{daya}} = 1 - 0{,}005^2 = 0{,}999975$) dan header pipa dibuat ganda (<em>looped</em>, $R = 0{,}999996$), <code>N+2</code> langsung melompat dari 0,9915 ke <strong>0,9985</strong>! Latihan: Uji dampak bila $\beta = 0{,}10$ pada chiller.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar Uptime Institute Tier III/IV dirujuk secara konseptual saja.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis teknis ke efisiensi anggaran di Subbab 18.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membeli chiller ke-5 seharga Rp200jt padahal <em>bottleneck</em> berada di daya & pipa.</p>
  </details>

  <details>
  <summary><h3>D. Evaluasi biaya total TC(n) dan perbandingan opsi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tambahan biaya Rp200jt chiller ke-4 terhadap penghematan kerugian <em>downtime</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih opsi paling ekonomis dengan rumus Bab 16.A.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih biaya chiller Rp200jt vs penghematan risiko gagal $\Delta R_S \times$ Rp5 miliar. Sumber: [S1] Ebeling (2019) Ch. 5–6; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta R_S = 0{,}9915 - 0{,}9749 = 0{,}0166$; manfaat risiko $= 0{,}0166 \times 5$M = Rp83jt (vs biaya Rp200jt — <em>tunggu</em>, periksa!).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan manfaat risiko terhadap biaya modal dan nilai aset kritis jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada satu kejadian gagal Rp5M, biaya Rp200jt perlu dievaluasi pada horizon multi-tahun atau bila <em>downtime</em> merugikan lebih dari Rp12,05 miliar! Latihan: Hitung nilai impas kerugian agar chiller ke-4 impas dalam 1 tahun.</p>
  <h4>Batas Cakupan</h4>
  <p>Keputusan akhir juga mempertimbangkan SLA kontrak pelanggan.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup evaluasi kuantitatif kasus; dirangkum di Subbab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui biaya Rp200jt secara otomatis tanpa menghitung manfaat risikonya.</p>
  </details>

  <details>
  <summary><h3>E. Memo rekomendasi desain pendingin data center</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ringkasan eksekutif 1 halaman lengkap dengan urutan prioritas belanja modal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyampaikan urutan prioritas: (1) hilangkan SPOF daya/pipa, (2) tekan CCF dengan pemisahan fisik, (3) pilih <code>N+1</code> atau <code>N+2</code> sesuai nilai SLA.</p>
  <h4>Poin bahasan</h4>
  <p>Format memo profesional 1 tabel + 1 paragraf. Sumber: [S1] Ebeling (2019) Ch. 5–6; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh angka merujuk Subbab 18.A–D secara konsisten.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis kesimpulan utama di kalimat pertama beserta angka pembandingnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: 'Prioritaskan redundansi daya dan header pipa (<em>looped</em>) sebelum menambah chiller ke-4; langkah ini menghilangkan SPOF bernilai $I_B \gt 0{,}99$ dan menekan risiko gagal jauh lebih efisien.' Latihan: Tulis memo tandingan jika SLA menuntut <em>four nines</em>.</p>
  <h4>Batas Cakupan</h4>
  <p>Menutup cakupan Buku 14; optimasi program linear dimulai pada rumpun 03 (Buku 15).</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri Buku 14 secara utuh dan menutup rumpun 02 menuju Buku 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis rekomendasi akhir tanpa menyebut urutan prioritas anggaran.</p>
  </details>

  <details>
  <summary><h3>F. Transisi ke rumpun 03: dari pemodelan keandalan ke optimasi linear</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani pembaca menuju <em>Program Linear dan Optimasi Alokasi</em> (Buku 15).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali perbedaan model stokastik/probabilistik (Buku 14) dari optimasi deterministik kendala linear (Buku 15).</p>
  <h4>Poin bahasan</h4>
  <p>Jembatan konseptual antar-rumpun Matematika Terapan. Sumber: [S1] Ebeling (2019) Ch. 5–6; [S2] Rausand, Barros, &amp; Høyland (2021).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keandalan memodelkan peluang fungsi sistem; Program Linear mengoptimalkan fungsi tujuan di bawah kendala linear.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Catat satu pertanyaan optimasi alokasi yang muncul dari Bab 16 sebagai pengantar Buku 15.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memilih kombinasi jumlah cadangan dan peningkatan kualitas di bawah plafon anggaran adalah cikal bakal pemrograman bilangan bulat di rumpun 03. Latihan: Sebutkan 2 contoh variabel keputusan dalam alokasi sumber daya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penuh Program Linear dimulai pada Buku 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup tuntas Buku 14 dan rumpun 02 Matematika Terapan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh model Matematika Terapan harus berbentuk probabilistik.</p>
  </details>

</details>

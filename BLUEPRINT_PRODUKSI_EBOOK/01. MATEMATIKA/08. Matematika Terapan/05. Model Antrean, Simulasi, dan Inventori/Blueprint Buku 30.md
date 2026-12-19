<h1>Blueprint Buku 30: Model M/M/1 dan Ukuran Kinerja</h1>
<p><strong>Bidang:</strong> 01. MATEMATIKA | <strong>Cabang:</strong> 08. Matematika Terapan | <strong>Rumpun:</strong> 05. Model Antrean, Simulasi, dan Inventori | <strong>Berkas:</strong> <code>Blueprint Buku 30.md</code></p>
<p><strong>Sasaran pembaca:</strong> Mahasiswa sarjana matematika terapan, teknik industri, riset operasi, sains komputer, dan analis operasional yang telah memahami elemen antrean serta notasi Kendall (Buku 29) dan ingin menguasai analisis eksak model pelayan tunggal <em>M/M/1</em>.</p>
<p><strong>Tujuan umum buku:</strong> Mampu menurunkan dan menerapkan distribusi keadaan stasioner <em>M/M/1</em>, ukuran kinerja rata-rata dan variansi, distribusi waktu tunggu untuk SLA, analisis biaya kapasitas, sensitivitas dekat batas kestabilan, periode sibuk, antrean seri, perencanaan ruang tunggu, estimasi empiris, hingga studi kasus terpadu.</p>
<p><strong>Struktur:</strong> 19 bab dan 99 subbab (variasi jumlah subbab per bab: 5, 5, 5, 5, 5, 5, 5, 5, 5, 5, 6, 5, 5, 6, 5, 6, 5, 5, 6). Format mengikuti standar HTML murni dengan toggle terlipat interaktif, hierarki H2/H3/H4, serta delapan label Brief berurutan.</p>
<p><strong>Peta cakupan terhadap rumpun 05:</strong> Melanjutkan taksonomi dan notasi Kendall dari Buku 29. Fokus Buku 30 murni pada <em>M/M/1</em> (satu pelayan tunggal, kapasitas dan populasi tak terbatas). Model multi-pelayan <em>M/M/c</em> beserta Erlang-C dibahas di Buku 31; sistem berkapasitas terbatas dan populasi hingga di Buku 32; simulasi peristiwa diskret di Buku 33; Monte Carlo di Buku 34; inventori di Buku 35; serta penggantian dan pemeliharaan di Buku 36.</p>

<h2>Daftar Bab Buku 30</h2>

<details>
<summary><h2>Bab 1: Asumsi Dasar Model M/M/1 dan Posisi dalam Rumpun Antrean</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengunci keenam asumsi model M/M/1 serta menjelaskan posisinya setelah taksonomi Kendall pada Buku 29 tanpa memasuki derivasi multi-pelayan M/M/c.</p>
  <details>
  <summary><h3>A. Enam asumsi kanonik M/M/1/infinity/infinity/FIFO</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan keenam asumsi struktural model M/M/1 agar setiap penerapannya memiliki landasan validitas yang eksplisit. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan keenam asumsi struktural model M/M/1 agar setiap penerapannya memiliki landasan validitas yang eksplisit. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Kedatangan Poisson homogen dengan laju tetap. Waktu layanan eksponensial dan saling bebas. Satu pelayan tunggal dengan kapasitas ruang tunggu tak terbatas. Populasi sumber tak terbatas dan disiplin FIFO.</p>
  <h4>Definisi &amp; notasi</h4><p>Model dituliskan sebagai $M/M/1/\infty/\infty/\text{FIFO}$ dengan parameter laju kedatangan $\lambda > 0$, laju layanan $\mu > 0$, dan intensitas lalu lintas $\rho = \lambda / \mu$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa satu per satu keenam asumsi terhadap data lapangan sebelum menerapkan rumus keadaan tunak; catat pelanggaran terbesar sebagai sumber galat model.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket informasi tunggal dengan kedatangan acak $\lambda = 10$ orang/jam dan waktu layanan eksponensial rata-rata 4 menit ($\mu = 15$ orang/jam) memiliki $\rho = 10/15 = 0,667 \lt 1$. Latihan: Periksa apakah loket kasir tunggal dengan waktu pindai tetap 2 menit tepat memenuhi asumsi $M/M/1$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus multi-pelayan $M/M/c$ (diserahkan ke Blueprint Buku 31) maupun batas kapasitas $K$ (diserahkan ke Blueprint Buku 32).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pemetaan notasi Kendall dari Blueprint Buku 29 ke model analitik tertutup pertama.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus $M/M/1$ pada sistem dengan waktu layanan deterministik ($M/D/1$), yang melebih-lebihkan antrean sebesar faktor 2.</p>
  </details>
  <details>
  <summary><h3>B. Syarat kestabilan ergodik dan makna fisis utilisasi</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan peran syarat $\rho \lt 1$ untuk menjamin keberadaan distribusi stasioner pada model $M/M/1$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan peran syarat $\rho \lt 1$ untuk menjamin keberadaan distribusi stasioner pada model $M/M/1$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi intensitas lalu lintas $\rho$. Kaitan ergodisitas dengan peluang sistem kosong $P_0 > 0$. Perilaku sistem saat $\rho = 1$ (nol-rekuren) dan $\rho > 1$ (transien). Interpretasi $\rho$ sebagai fraksi waktu server sibuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat kestabilan tunak: $\rho = \lambda / \mu \lt 1$, sehingga $P_0 = 1 - \rho > 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\rho$ terlebih dahulu dengan menyamakan satuan waktu $\lambda$ dan $\mu$; bila $\rho \ge 1$, hentikan pemakaian rumus tunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Server web menerima $\lambda = 45$ permintaan/detik dengan kapasitas $\mu = 60$ permintaan/detik, maka $\rho = 45/60 = 0,75$ (server sibuk 75% waktu dan menganggur 25% waktu). Latihan: Tentukan batas atas $\lambda$ bila $\mu = 20$ pelanggan/jam dan pengelola mewajibkan $\rho \le 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis transien saat $\rho \ge 1$ secara numerik (dibahas pada Bab 16 sebagai pengantar batas model).</p>
  <h4>Keterkaitan</h4><p>Menjadi syarat mutlak sebelum menurunkan distribusi $P_n$ pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $L = \rho / (1 - \rho)$ ketika $\rho = 1,05$ dan menghasilkan angka negatif yang tidak bermakna.</p>
  </details>
  <details>
  <summary><h3>C. Sifat tanpa memori pada kedatangan dan layanan M/M/1</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sifat tanpa memori distribusi eksponensial memungkinkan jumlah pelanggan $N(t)$ menjadi rantai Markov waktu kontinu. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana sifat tanpa memori distribusi eksponensial memungkinkan jumlah pelanggan $N(t)$ menjadi rantai Markov waktu kontinu. [S1]</p>
  <h4>Poin bahasan</h4><p>Persamaan tanpa memori untuk antar-kedatangan $T_a$. Persamaan tanpa memori untuk waktu layanan sisa $T_s$. Implikasi pada kejadian berikutnya (kompetisi dua jam eksponensial). Konsep peluang kedatangan sebelum keberangkatan.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(T > s + t \mid T > s) = P(T > t) = e^{-\alpha t}$. Dalam keadaan sibuk, peluang kedatangan terjadi sebelum layanan selesai adalah $\lambda / (\lambda + \mu)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kompetisi dua peubah acak eksponensial independen dengan laju total $\lambda + \mu$ untuk menurunkan laju transisi naik dan turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bila $\lambda = 6$/jam dan $\mu = 10$/jam serta server sedang sibuk, peluang pelanggan baru tiba lebih dulu sebelum layanan selesai adalah $6/(6 + 10) = 0,375$ dan peluang layanan selesai lebih dulu adalah $10/16 = 0,625$. Latihan: Hitung peluang dua kedatangan beruntun terjadi sebelum satu layanan selesai.</p>
  <h4>Batas Cakupan</h4><p>Tidak membuktikan teorema Markovisasi untuk distribusi Erlang atau fase-tipe.</p>
  <h4>Keterkaitan</h4><p>Mendasari konstruksi matriks generator $Q$ proses kelahiran-kematian di Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Mengira sifat tanpa memori berarti rata-rata waktu layanan sisa menjadi lebih kecil setelah pelanggan dilayani lama.</p>
  </details>
  <details>
  <summary><h3>D. Posisi M/M/1 sebagai tolok ukur terburuk yang analitik</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa $M/M/1$ dipakai sebagai batas atas konservatif untuk sistem satu pelayan dengan variabilitas moderat ($C_s \le 1$). [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami mengapa $M/M/1$ dipakai sebagai batas atas konservatif untuk sistem satu pelayan dengan variabilitas moderat ($C_s \le 1$). [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbandingan koefisien variasi $C_s = 1$ (eksponensial) vs. $C_s = 0$ (deterministik). Konsep batas cepat perencanaan kapasitas. Kapan $M/M/1$ justru meremehkan antrean ($C_s > 1$). Posisi terhadap $M/G/1$ dan $M/M/c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $M/G/1$, rasio antrean terhadap $M/M/1$ adalah $(1 + C_s^2)/2$: bernilai $1$ bila $C_s = 1$, $0,5$ bila $C_s = 0$, dan $2,5$ bila $C_s = 2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $C_s = \sigma_S / E[S]$ dari data empiris; bila $C_s \approx 1$, $M/M/1$ akurat, bila $C_s \gg 1$, hasil $M/M/1$ terlalu optimistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data layanan memiliki rata-rata 5 menit dan simpangan baku 5 menit ($C_s = 1$), faktor koreksi adalah $(1 + 1^2)/2 = 1,00$. Jika simpangan baku hanya 1 menit ($C_s = 0,2$), faktor koreksi turun menjadi $(1 + 0,04)/2 = 0,52$. Latihan: Hitung faktor koreksi untuk $C_s = 1,5$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus Pollaczek-Khinchine secara formal (hanya digunakan sebagai pembanding praktis).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil uji kesesuaian data di Buku 29 Bab 13 dengan keputusan memakai $M/M/1$.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $M/M/1$ selalu konservatif padahal untuk layanan bervariansi ekstrem ($C_s > 1$) ia justru terlalu optimistis.</p>
  </details>
  <details>
  <summary><h3>E. Peta alur penurunan dari proses kelahiran-kematian ke SLA</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta jalan Buku 30 dari model stokastik, distribusi $P_n$, metrik rata-rata, distribusi waktu tunggu, hingga analisis sensitivitas. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan peta jalan Buku 30 dari model stokastik, distribusi $P_n$, metrik rata-rata, distribusi waktu tunggu, hingga analisis sensitivitas. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Tahap 1: Persamaan keseimbangan kelahiran-kematian. Tahap 2: Distribusi stasioner $P_n$ dan metrik $L, L_q, W, W_q$. Tahap 3: Distribusi eksponensial $W$ dan $W_q$ untuk SLA. Tahap 4: Periode sibuk, sensitivitas, dan studi kasus.</p>
  <h4>Definisi &amp; notasi</h4><p>Rantai konseptual: $(\lambda, \mu) \to \rho \to P_n \to (L, L_q, W, W_q) \to (F_W, F_{W_q}) \to \text{SLA}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti alur ini secara berurutan pada setiap studi kasus agar tidak melompat langsung ke rumus jadi tanpa memeriksa syarat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kasus loket dengan $\lambda = 12$/jam dan $\mu = 16$/jam, $\rho = 0,75$, $P_0 = 0,25$, $L = 3$ orang, $W = 0,25$ jam (15 menit), dan $P(W > 30\,\text{menit}) = e^{-4(0,5)} = e^{-2} = 0,1353$. Latihan: Verifikasi satuan pada setiap panah rantai dari laju ke probabilitas SLA.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kajian simulasi peristiwa diskret pada Buku 33.</p>
  <h4>Keterkaitan</h4><p>Menjadi navigasi utama seluruh Bab 2-19 di Buku 30.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai rata-rata $W$ untuk menjawab target persentil SLA seperti 90% pelanggan selesai dalam 15 menit.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Proses Kelahiran-Kematian dan Persamaan Keseimbangan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan diagram laju transisi, persamaan Kolmogorov maju, dan persamaan keseimbangan lokal serta global khusus untuk M/M/1.</p>
  <details>
  <summary><h3>A. Diagram transisi keadaan dan laju kelahiran-kematian konstan</h3></summary>
  <p><strong>Catatan:</strong> Menggambar diagram transisi keadaan $n \in \{0, 1, 2, \dots\}$ dengan laju kelahiran $\lambda_n = \lambda$ dan kematian $\mu_n = \mu$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggambar diagram transisi keadaan $n \in \{0, 1, 2, \dots\}$ dengan laju kelahiran $\lambda_n = \lambda$ dan kematian $\mu_n = \mu$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Ruang keadaan diskret tak terhingga $n \ge 0$. Transisi maju $n \to n+1$ berlaju $\lambda$. Transisi mundur $n \to n-1$ berlaju $\mu$ untuk $n \ge 1$. Kondisi batas di $n = 0$ (tidak ada transisi keluar kiri).</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $M/M/1$: $\lambda_n = \lambda$ ($n \ge 0$) dan $\mu_n = \mu$ ($n \ge 1$), dengan $\mu_0 = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gambar simpul keadaan berurutan dari 0 ke kanan, beri panah atas untuk kedatangan ($\lambda$) dan panah bawah untuk keberangkatan ($\mu$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Antrean apotek dengan $\lambda = 18$ resep/jam dan $\mu = 24$ resep/jam memiliki panah kanan berlaju 18 dari setiap simpul $n \ge 0$ dan panah kiri berlaju 24 dari setiap simpul $n \ge 1$. Latihan: Tuliskan laju total keluar dari simpul $n = 0$ dan simpul $n = 3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas transisi lompatan ganda (batch arrival/service).</p>
  <h4>Keterkaitan</h4><p>Menyediakan diagram visual bagi persamaan Kolmogorov di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menulis laju keluar kiri $\mu$ dari keadaan kosong $n = 0$.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan diferensial Kolmogorov maju untuk P_n(t)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan diferensial-selisih (Kolmogorov maju) bagi peluang keadaan $P_n(t)$ pada waktu $t$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan diferensial-selisih (Kolmogorov maju) bagi peluang keadaan $P_n(t)$ pada waktu $t$. [S1]</p>
  <h4>Poin bahasan</h4><p>Ekspansi dalam selang waktu kecil $\Delta t$. Kasus batas $n = 0$. Kasus umum $n \ge 1$. Syarat batas derivatif nol pada keadaan tunak.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_0'(t) = -\lambda P_0(t) + \mu P_1(t)$; untuk $n \ge 1$, $P_n'(t) = \lambda P_{n-1}(t) - (\lambda + \mu)P_n(t) + \mu P_{n+1}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kumpulkan semua suku masuk (bertanda positif) dan keluar (bertanda negatif) pada simpul $n$, lalu bagi dengan $\Delta t$ saat $\Delta t \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $P_0(0) = 1$, $P_1(0) = 0$, $\lambda = 2$/jam, $\mu = 5$/jam, maka laju perubahan awal adalah $P_0'(0) = -2$/jam dan $P_1'(0) = +2$/jam. Latihan: Hitung $P_1'(0)$ jika awalnya terdapat tepat 1 pelanggan ($P_1(0) = 1$).</p>
  <h4>Batas Cakupan</h4><p>Solusi analitik transien penuh menggunakan fungsi Bessel modifikasi hanya diperkenalkan sekilas pada Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan kalkulus menuju persamaan keseimbangan global di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku orde $o(\Delta t)$ tanpa mencatat asumsi proses Poisson sederhana.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan keseimbangan global (fluks masuk = fluks keluar)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan sistem persamaan aljabar linier tak hingga dengan menetapkan $P_n'(t) = 0$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan sistem persamaan aljabar linier tak hingga dengan menetapkan $P_n'(t) = 0$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Batas di $n = 0$: $\lambda P_0 = \mu P_1$. Batas di $n \ge 1$: $(\lambda + \mu)P_n = \lambda P_{n-1} + \mu P_{n+1}$. Penyelesaian rekursif dari $n = 0$ ke $n = 1, 2, 3$. Peran kondisi normalisasi $\sum P_n = 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_1 = (\lambda/\mu)P_0 = \rho P_0$; untuk $n = 1$, $(\lambda + \mu)(\rho P_0) = \lambda P_0 + \mu P_2 \implies P_2 = \rho^2 P_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan secara berurutan mulai dari $n = 0$ dengan menyatakan semua $P_n$ sebagai fungsi dari $P_0$, lalu normalisasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\rho = 0,6$, substitusi ke $n = 1$ menghasilkan $\mu P_2 = (\lambda + \mu)(0,6 P_0) - \lambda P_0 = 0,6 \mu P_0 - 0,4 \lambda P_0$; karena $\lambda = 0,6\mu$, diperoleh $\mu P_2 = (0,6 - 0,24)\mu P_0 = 0,36\mu P_0 \implies P_2 = 0,36 P_0 = \rho^2 P_0$. Latihan: Verifikasi untuk $n = 2$ sehingga diperoleh $P_3 = \rho^3 P_0$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk keadaan tunak saat $\rho \lt 1$.</p>
  <h4>Keterkaitan</h4><p>Disimplifikasi oleh metode potongan (detailed balance) pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan $P_0 = 1$ alih-alih menyelesaikannya dari syarat jumlah peluang sama dengan 1.</p>
  </details>
  <details>
  <summary><h3>D. Persamaan keseimbangan detail dan metode potongan (cut)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan prinsip keseimbangan detail pada rantai kelahiran-kematian melalui garis potong antara $\{0, \dots, n\}$ dan $\{n+1, \dots\}$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan prinsip keseimbangan detail pada rantai kelahiran-kematian melalui garis potong antara $\{0, \dots, n\}$ dan $\{n+1, \dots\}$. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi potongan pemisah ruang keadaan. Kesamaan fluks melintasi potongan dalam jangka panjang. Persamaan $\lambda P_n = \mu P_{n+1}$. Bukti cepat relasi rekursif $P_n = \rho^n P_0$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $n \ge 0$, $\lambda P_n = \mu P_{n+1} \implies P_{n+1} = \rho P_n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis vertikal tepat di antara simpul $n$ dan $n+1$; samakan laju panah kanan dengan laju panah kiri yang melintasi garis tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\lambda = 8$/jam, $\mu = 10$/jam ($\rho = 0,8$), dan diketahui $P_0 = 0,20$, maka fluks melintasi potongan antara 0 dan 1 adalah $8(0,20) = 1,6$/jam, sehingga $P_1 = 1,6/10 = 0,16$ dan $P_2 = 0,8(0,16) = 0,128$. Latihan: Hitung $P_3$ dan $P_4$ menggunakan metode potongan.</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan detail tidak berlaku untuk semua rantai Markov umum (misalnya antrean dengan umpan balik non-reversibel).</p>
  <h4>Keterkaitan</h4><p>Menjadi jalan tercepat memperoleh distribusi geometrik pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan keseimbangan detail pada diagram yang memiliki siklus terarah satu arah.</p>
  </details>
  <details>
  <summary><h3>E. Validasi konvergensi deret geometri untuk normalisasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan syarat konvergensi deret $\sum_{n=0}^{\infty} \rho^n = 1/(1 - \rho)$ sebagai dasar perhitungan $P_0$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan syarat konvergensi deret $\sum_{n=0}^{\infty} \rho^n = 1/(1 - \rho)$ sebagai dasar perhitungan $P_0$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Syarat deret geometri tak hingga $|\rho| \lt 1$. Faktor normalisasi $C = \sum \rho^n$. Penurunan $P_0 = 1 - \rho$. Makna divergen saat $\rho \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum_{n=0}^{\infty} P_n = P_0 \sum_{n=0}^{\infty} \rho^n = P_0 / (1 - \rho) = 1 \implies P_0 = 1 - \rho$ (syarat $\rho \lt 1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah rasio $\rho$ berada di $(0, 1)$; bila ya, hitung $P_0 = 1 - \rho$ dan verifikasi $\sum_{n=0}^{M} P_n$ mendekati 1 saat $M$ membesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,5$, $P_0 = 0,5$, jumlah 5 suku pertama adalah $0,5 + 0,25 + 0,125 + 0,0625 + 0,03125 = 0,96875$ (sisa ekor $P(N \ge 5) = 0,5^5 = 0,03125$). Latihan: Hitung berapa suku yang diperlukan agar jumlah kumulatif melebihi $0,99$ ketika $\rho = 0,8$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup normalisasi terbatas hingga $K$ (milik Buku 32).</p>
  <h4>Keterkaitan</h4><p>Menghasilkan rumus utama distribusi $P_n$ pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Lupa memeriksa apakah ekor deret yang dipotong di Excel/Python masih besar saat $\rho$ mendekati 1.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Distribusi Probabilitas Keadaan Stasioner P_n</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji distribusi geometrik jumlah pelanggan dalam sistem dan dalam antrean, beserta probabilitas ekor untuk perencanaan ruang tunggu.</p>
  <details>
  <summary><h3>A. Rumus distribusi geometrik P_n = (1 - rho) rho^n</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan distribusi probabilitas stasioner $P_n$ untuk menghitung peluang menemukan tepat $n$ pelanggan di sistem. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan distribusi probabilitas stasioner $P_n$ untuk menghitung peluang menemukan tepat $n$ pelanggan di sistem. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Konvensi distribusi geometrik mulai dari $n = 0$. Nilai modus selalu berada di $n = 0$. Penurunan eksponensial $P_n$ terhadap $n$. Hubungan $P_n$ dengan rasio beban $\rho$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P_n = (1 - \rho)\rho^n$ untuk $n = 0, 1, 2, \dots$ dengan $0 \lt \rho \lt 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $P_0 = 1 - \rho$, lalu kalikan secara iteratif dengan $\rho$ untuk memperoleh $P_1, P_2, \dots$ guna menghindari galat pembulatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\rho = 0,70$, $P_0 = 0,30$, $P_1 = 0,21$, $P_2 = 0,147$, $P_3 = 0,1029$. Latihan: Hitung $P_0$ hingga $P_4$ untuk sistem dengan $\lambda = 9$/jam dan $\mu = 15$/jam.</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada keadaan tunak dengan kapasitas tak terbatas.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan $L$, $P(N \ge k)$, dan distribusi panjang antrean $N_q$.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara konvensi geometrik mulai dari $0$ dengan mulai dari $1$ (yang menggeser indeks $n$).</p>
  </details>
  <details>
  <summary><h3>B. Peluang kumulatif P(N >= k) dan P(N <= k)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup peluang ekor untuk mengevaluasi risiko kepenuhan ruang tunggu fisik. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup peluang ekor untuk mengevaluasi risiko kepenuhan ruang tunggu fisik. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Jumlah ekor atas $\sum_{n=k}^{\infty} (1 - \rho)\rho^n$. Rumus komplemen $P(N \le k) = 1 - \rho^{k+1}$. Peluang pelanggan harus menunggu $P(N \ge 1) = \rho$. Peluang ada antrean menunggu $P(N \ge 2) = \rho^2$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(N \ge k) = \rho^k$ untuk $k \ge 0$; $P(N \le k) = 1 - \rho^{k+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan ambang $k$ total pelanggan (termasuk yang sedang dilayani); lalu hitung pangkat $\rho^k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\rho = 0,80$, peluang pelanggan tiba langsung dilayani adalah $P_0 = 0,20$, peluang harus menunggu adalah $P(N \ge 1) = 0,80$, dan peluang terdapat minimal 10 pelanggan di sistem adalah $P(N \ge 10) = 0,80^{10} = 0,1074$ (10,74%). Latihan: Jika klinik ingin $P(N > 6) \le 0,05$, hitung batas maksimum $\rho$.</p>
  <h4>Batas Cakupan</h4><p>Bukan rumus pemblokiran exact untuk sistem $M/M/1/K$ (itu di Buku 32), melainkan pendekatan risiko overflow.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 14 untuk menentukan kapasitas kursi tunggu berbasis risiko.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan $P(N \ge k)$ dengan $P(N_q \ge k)$ padahal keduanya berselisih 1 pelanggan saat sistem tidak kosong.</p>
  </details>
  <details>
  <summary><h3>C. Distribusi jumlah pelanggan dalam antrean N_q</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan peluang keadaan antrean kosong ($N_q = 0$) dari peluang $N_q = j \ge 1$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan peluang keadaan antrean kosong ($N_q = 0$) dari peluang $N_q = j \ge 1$. [S1]</p>
  <h4>Poin bahasan</h4><p>Kondisi $N_q = 0$ terjadi saat $N = 0$ atau $N = 1$. Kondisi $N_q = j$ ($j \ge 1$) terjadi saat $N = j + 1$. Rumus peluang massa $P(N_q = j)$. Ekor antrean $P(N_q \ge j) = \rho^{j+1}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(N_q = 0) = P_0 + P_1 = 1 - \rho^2$; untuk $j \ge 1$, $P(N_q = j) = (1 - \rho)\rho^{j+1}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan lupa menggabungkan keadaan kosong ($n=0$) dan sedang dilayani tanpa antrean ($n=1$) ke dalam $P(N_q = 0)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\rho = 0,60$, $P(N_q = 0) = 1 - 0,36 = 0,64$, $P(N_q = 1) = (0,40)(0,36) = 0,144$, dan $P(N_q \ge 3) = 0,60^4 = 0,1296$. Latihan: Verifikasi bahwa $\sum_{j=0}^{\infty} j P(N_q = j) = 0,36/0,40 = 0,90$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada satu pelayan tunggal ($c = 1$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan distribusi $P_n$ ke perhitungan $L_q$ pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $P(N_q = 0) = P_0$ sehingga melupakan kasus 1 pelanggan sedang dilayani.</p>
  </details>
  <details>
  <summary><h3>D. Kuartil, persentil, dan nilai maksimum praktis N</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran posisi jumlah pelanggan $N$ sebagai pelengkap nilai rata-rata $L$ yang miring kanan. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung ukuran posisi jumlah pelanggan $N$ sebagai pelengkap nilai rata-rata $L$ yang miring kanan. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Kemiringan kanan distribusi geometrik. Rumus persentil ke-$p$ dari $1 - \rho^{k+1} \ge p$. Median $N$ untuk berbagai $\rho$. Ambang desain ruang tunggu pada persentil ke-95 dan ke-99.</p>
  <h4>Definisi &amp; notasi</h4><p>$k_p = \lceil \ln(1 - p) / \ln(\rho) \rceil - 1$ (untuk $k_p \ge 0$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan logaritma natural untuk menyelesaikan $\rho^{k+1} \le 1 - p$, lalu bulatkan $k$ ke atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\rho = 0,80$ dan $p = 0,95$, $\ln(0,05)/\ln(0,80) = (-2,9957)/(-0,2231) = 13,43$, sehingga $k_{95} = 14 - 1 = 13$ pelanggan di sistem (12 kursi tunggu + 1 dilayani). Latihan: Hitung persentil ke-99 untuk $\rho = 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Pembulatan bilangan bulat selalu menghasilkan cakupan sedikit di atas target $p$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis variansi $N$ di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Merancang ruang tunggu hanya sebesar $\lceil L \rceil$, yang sebenarnya hanya menampung sekitar 63% keadaan saat $\rho$ tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Visualisasi perubahan bentuk P_n terhadap rho</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan profil distribusi $P_n$ pada beban rendah ($\rho = 0,3$), sedang ($\rho = 0,6$), dan tinggi ($\rho = 0,9$). [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan profil distribusi $P_n$ pada beban rendah ($\rho = 0,3$), sedang ($\rho = 0,6$), dan tinggi ($\rho = 0,9$). [S1]</p>
  <h4>Poin bahasan</h4><p>Tinggi puncak selalu di $n = 0$. Peluruhan cepat vs. ekor panjang. Implikasi visual terhadap kestabilan operasional. Cara membaca grafik probabilitas kumulatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio antar-batang berturutan $P_{n+1} / P_n = \rho$ konstan di seluruh sumbu $n$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot $P_n$ untuk $n = 0..15$ pada tiga kurva $\rho$ berbeda untuk memperlihatkan perpindahan massa probabilitas ke kanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $n = 5$, $P_5 = (0,7)(0,3)^5 = 0,0017$ untuk $\rho = 0,3$, sedangkan untuk $\rho = 0,9$, $P_5 = (0,1)(0,9)^5 = 0,0590$ (35 kali lebih besar). Latihan: Hitung rasio $P_{10}(\rho=0,9) / P_{10}(\rho=0,5)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memplot distribusi waktu tunggu kontinu (disajikan di Bab 7).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan intuitif menuju sensitivitas nonlinier Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira distribusi $P_n$ berubah menjadi lonceng simetris saat $\rho$ tinggi; untuk $M/M/1$ modusnya selalu 0.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ukuran Kinerja Rata-Rata: L, L_q, L_s</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan nilai ekspektasi jumlah pelanggan di sistem, di antrean, dan di fasilitas layanan beserta verifikasi aljabar.</p>
  <details>
  <summary><h3>A. Penurunan L = rho / (1 - rho) melalui deret tak hingga</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus rata-rata jumlah pelanggan dalam sistem $L = E[N]$ secara eksak dari distribusi $P_n$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus rata-rata jumlah pelanggan dalam sistem $L = E[N]$ secara eksak dari distribusi $P_n$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi $L = \sum_{n=0}^{\infty} n P_n$. Turunan deret geometri $\sum n \rho^n = \rho / (1 - \rho)^2$. Substitusi $P_0 = 1 - \rho$. Interpretasi bentuk ekivalen $L = \lambda / (\mu - \lambda)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L = (1 - \rho) \sum_{n=1}^{\infty} n \rho^n = (1 - \rho) \frac{\rho}{(1 - \rho)^2} = \frac{\rho}{1 - \rho} = \frac{\lambda}{\mu - \lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $\lambda \lt \mu$; gunakan bentuk $\rho/(1-\rho)$ untuk melihat skala beban atau $\lambda/(\mu-\lambda)$ untuk melihat sisa kapasitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\lambda = 12$/jam dan $\mu = 16$/jam ($\rho = 0,75$), maka $L = 0,75 / 0,25 = 3,0$ pelanggan. Bentuk kedua memberi $12 / (16 - 12) = 3,0$. Latihan: Hitung $L$ saat $\lambda = 14$/jam dan $\mu = 16$/jam.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid untuk rata-rata jangka panjang, bukan proyeksi jam sibuk sesaat.</p>
  <h4>Keterkaitan</h4><p>Menurunkan $L_q$ di subbab B dan $W$ di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\mu - \lambda$ dalam satuan berbeda (misalnya $\lambda$ per menit dan $\mu$ per jam).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan L_q = rho^2 / (1 - rho) dan L_s = rho</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan rata-rata pelanggan yang sedang menunggu ($L_q$) dari rata-rata yang sedang dilayani ($L_s$). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan rata-rata pelanggan yang sedang menunggu ($L_q$) dari rata-rata yang sedang dilayani ($L_s$). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Relasi dekomposisi $L = L_q + L_s$. Nilai $L_s = 1 - P_0 = \rho$ untuk satu pelayan. Pengurangan $L_q = L - \rho$. Bentuk alternatif $L_q = \lambda^2 / [\mu(\mu - \lambda)]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$L_s = \rho$; $L_q = \frac{\rho}{1 - \rho} - \rho = \frac{\rho^2}{1 - \rho} = \frac{\lambda^2}{\mu(\mu - \lambda)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $L$ dan $L_s = \rho$ lebih dulu, lalu kurangkan untuk memperoleh $L_q$; verifikasi dengan rumus kuadrat $\rho^2/(1-\rho)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,75$, $L_s = 0,75$ orang sedang dilayani dan $L_q = 0,75^2 / 0,25 = 2,25$ orang menunggu. Jumlahnya $0,75 + 2,25 = 3,00 = L$. Latihan: Hitung $L_q$ dan $L_s$ saat $\rho = 0,90$.</p>
  <h4>Batas Cakupan</h4><p>Pada multi-pelayan $M/M/c$, $L_s = \lambda/\mu$ tetap sama tetapi $L_q$ berbeda (Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk Hukum Little $W_q = L_q / \lambda$ di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $L_q$ dengan $L - 1$ padahal server tidak selalu sibuk (menganggur sebesar $P_0$).</p>
  </details>
  <details>
  <summary><h3>C. Rasio L_q / L dan dominasi antrean saat rho tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa proporsi pelanggan yang menunggu di dalam sistem tepat sama dengan $\rho$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa proporsi pelanggan yang menunggu di dalam sistem tepat sama dengan $\rho$. [S1]</p>
  <h4>Poin bahasan</h4><p>Pembuktian $L_q / L = \rho$. Implikasi saat $\rho$ rendah vs. tinggi. Arti fisik ketika 90% pelanggan berada di antrean. Perbandingan terhadap nilai $L_s / L = 1 - \rho$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{L_q}{L} = \frac{\rho^2 / (1 - \rho)}{\rho / (1 - \rho)} = \rho$, dan $\frac{L_s}{L} = 1 - \rho$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan identitas cepat ini untuk mengecek kewajaran angka $L$ dan $L_q$ hasil perhitungan manual atau perangkat lunak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Saat $\rho = 0,20$, hanya 20% pelanggan rata-rata berada di baris tunggu; saat $\rho = 0,95$, sebanyak 95% pelanggan ($L_q = 18,05$ dari $L = 19,00$) berada di baris tunggu. Latihan: Jika $L_q / L = 0,80$, tentukan nilai $L$ dan $L_q$.</p>
  <h4>Batas Cakupan</h4><p>Identitas $L_q / L = \rho$ khusus untuk $M/M/1$ dan tidak berlaku pada $M/M/c$ atau $M/D/1$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara intuitif ledakan waktu tunggu pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira jika server sibuk 80% waktu maka 80% kapasitas masih terasa longgar.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan L_q bersyarat saat ada antrean (E[N_q | N_q >= 1])</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang antrean rata-rata <em>khusus pada saat antrean benar-benar terbentuk</em> ($N_q \ge 1$). [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang antrean rata-rata <em>khusus pada saat antrean benar-benar terbentuk</em> ($N_q \ge 1$). [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi ekspektasi bersyarat. Peluang terbentuknya antrean $P(N_q \ge 1) = \rho^2$. Hasil mengejutkan $E[N_q \mid N_q \ge 1] = 1/(1 - \rho)$. Perbandingan dengan $E[N \mid N \ge 1]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[N_q \mid N_q \ge 1] = \frac{L_q}{P(N_q \ge 1)} = \frac{\rho^2 / (1 - \rho)}{\rho^2} = \frac{1}{1 - \rho}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi $L_q$ dengan $\rho^2$ (bukan $\rho$) karena antrean baru bernilai positif saat $N \ge 2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,50$, $L_q = 0,50$ orang tampak kecil, tetapi saat antrean benar-benar ada ($P = 0,25$), rata-rata panjangnya adalah $1 / 0,50 = 2,0$ orang. Latihan: Hitung $E[N_q \mid N_q \ge 1]$ untuk $\rho = 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan $L_q$ tak bersyarat dalam perhitungan biaya tunggu total per jam.</p>
  <h4>Keterkaitan</h4><p>Melengkapi persepsi pelanggan atas panjang baris di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menjelaskan keluhan pelanggan memakai $L_q$ rata-rata yang terencerkan oleh saat-saat sepi.</p>
  </details>
  <details>
  <summary><h3>E. Contoh terpadu tabel metrik M/M/1 untuk rentang rho 0,10-0,95</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel referensi lengkap $P_0, L_s, L_q, L$, dan $E[N_q \mid N_q \ge 1]$ untuk memantau pola pertumbuhan. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel referensi lengkap $P_0, L_s, L_q, L$, dan $E[N_q \mid N_q \ge 1]$ untuk memantau pola pertumbuhan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perhitungan terstruktur untuk 10 nilai $\rho$. Pola pertumbuhan eksponensial-hiperbolik. Verifikasi silang $L = L_q + L_s$. Titik infleksi operasional di sekitar $\rho = 0,80$.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap $\rho$: cek $P_0 = 1 - \rho$, $L = \rho/(1-\rho)$, $L_q = \rho L$, dan $L_q + \rho = L$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bangun tabel pada lembar kerja dengan kolom rumus dinamis agar dapat langsung dipakai mengecek kasus lapangan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$, $P_0 = 0,20$, $L_s = 0,80$, $L_q = 3,20$, $L = 4,00$, dan $E[N_q \mid N_q \ge 1] = 5,00$. Ketika $\rho$ naik ke $0,90$, $L$ berlipat lebih dari dua kali menjadi $9,00$. Latihan: Lengkapi baris untuk $\rho = 0,95$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan nilai $W$ dan $W_q$ (dibahas setelah Hukum Little di Bab 6).</p>
  <h4>Keterkaitan</h4><p>Menjadi rujukan cepat bagi Bab 10 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linier antar-baris tabel saat $\rho > 0,80$ karena kurva sangat melengkung.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Variansi dan Simpangan Baku Jumlah Pelanggan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas ukuran sebaran $N$ dan $N_q$ agar pembaca tidak terjebak hanya pada nilai rata-rata saat merancang ruang antre.</p>
  <details>
  <summary><h3>A. Penurunan Var(N) = rho / (1 - rho)^2</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan variansi dan simpangan baku jumlah pelanggan dalam sistem $N$ dari momen kedua distribusi geometrik. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan variansi dan simpangan baku jumlah pelanggan dalam sistem $N$ dari momen kedua distribusi geometrik. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi momen faktorial $E[N(N-1)]$. Identitas $Var(N) = E[N(N-1)] + E[N] - (E[N])^2$. Bentuk kompak $Var(N) = \rho / (1 - \rho)^2$. Simpangan baku $\sigma_N = \sqrt{\rho} / (1 - \rho)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Var(N) = \frac{\rho}{(1 - \rho)^2}$, $\sigma_N = \frac{\sqrt{\rho}}{1 - \rho}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $L$ dan bagi dengan $(1 - \rho)$ untuk memperoleh $Var(N) = L / (1 - \rho)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$, $L = 4,00$, $Var(N) = 4,00 / 0,20 = 20,0$, sehingga $\sigma_N = \sqrt{20} = 4,47$ pelanggan (lebih besar dari rata-ratanya sendiri!). Latihan: Hitung $Var(N)$ dan $\sigma_N$ untuk $\rho = 0,50$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi distribusi non-geometrik seperti $M/M/c$ atau $M/D/1$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi ukuran pusat $L$ dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $Var(N) = L$ seperti pada distribusi Poisson.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien variasi jumlah pelanggan CV(N) = 1 / sqrt(rho)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi ketidakpastian relatif panjang sistem melalui rasio $\sigma_N / L$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi ketidakpastian relatif panjang sistem melalui rasio $\sigma_N / L$. [S1]</p>
  <h4>Poin bahasan</h4><p>Rumus $CV(N) = \sigma_N / L$. Mengapa $CV(N)$ selalu lebih besar dari 1. Batas $CV(N) \to 1$ saat $\rho \to 1$. Beda antara ketidakpastian relatif dan absolut.</p>
  <h4>Definisi &amp; notasi</h4><p>$CV(N) = \frac{\sqrt{\rho}/(1-\rho)}{\rho/(1-\rho)} = \frac{1}{\sqrt{\rho}} > 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $CV(N)$ absolut ($\sigma_N$) dan relatif: saat $\rho$ naik, $\sigma_N$ melonjak tajam meskipun $CV(N)$ mendekati 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,25$, $CV(N) = 1 / 0,5 = 2,0$ tetapi $\sigma_N = 0,67$ orang; pada $\rho = 0,90$, $CV(N) = 1,054$ tetapi $\sigma_N = 9,49$ orang. Latihan: Hitung $CV(N)$ saat $\rho = 0,64$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memakai $CV(N)$ untuk uji normalitas karena $N$ selalu miring kanan.</p>
  <h4>Keterkaitan</h4><p>Membantu menjelaskan alasan selang prediksi yang lebar pada studi kasus Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan sistem lebih stabil saat $\rho$ naik hanya karena $CV(N)$ menurun menuju 1.</p>
  </details>
  <details>
  <summary><h3>C. Variansi dan simpangan baku panjang antrean N_q</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $Var(N_q)$ secara eksak dengan mempertimbangkan massa probabilitas di $N_q = 0$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $Var(N_q)$ secara eksak dengan mempertimbangkan massa probabilitas di $N_q = 0$. [S1]</p>
  <h4>Poin bahasan</h4><p>Ekspektasi $E[N_q^2]$. Substitusi $E[N_q] = L_q$. Rumus tertutup $Var(N_q)$. Perbandingan $\sigma_{N_q}$ terhadap $\sigma_N$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Var(N_q) = \frac{\rho^2(1 + \rho - \rho^2)}{(1 - \rho)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pembilang $\rho^2(1 + \rho - \rho^2)$ dahulu, lalu bagi dengan $(1 - \rho)^2$; periksa bahwa $\sigma_{N_q} \lt \sigma_N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$, $1 + 0,8 - 0,64 = 1,16$, sehingga $Var(N_q) = 0,64(1,16)/0,04 = 18,56$ dan $\sigma_{N_q} = 4,31$ pelanggan (dibanding $\sigma_N = 4,47$). Latihan: Hitung $Var(N_q)$ pada $\rho = 0,50$.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya untuk satu pelayan tunggal $M/M/1$.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung risiko antrean meluap ke koridor.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $Var(N_q) = Var(N)$ karena mengabaikan variabilitas server saat berpindah antara 0 dan 1.</p>
  </details>
  <details>
  <summary><h3>D. Implikasi variansi tinggi pada ukuran sampel pengamatan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menaksir $L$ dari pengamatan singkat menghasilkan galat baku besar karena variansi dan autokorelasi $N(t)$. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa menaksir $L$ dari pengamatan singkat menghasilkan galat baku besar karena variansi dan autokorelasi $N(t)$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Hubungan variansi $N$ dengan panjang periode pengamatan. Efek autokorelasi positif pada rantai $M/M/1$. Konsekuensi menaksir $L$ hanya dari 1 jam operasi. Kebutuhan observasi beberapa periode sibuk independen.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk estimator rata-rata sampel $\bar{N}$ dengan waktu relaksasi $\tau_r$, variansi efektif membesar sebanding dengan $(1 - \rho)^{-2}$ (korelasi antar-waktu semakin kuat).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perpanjang durasi observasi atau gunakan beberapa hari terpisah saat $\rho \ge 0,75$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$, sebuah simulasi pendek 2 jam dapat menghasilkan rata-rata teramati antara 1,5 hingga 8,0 orang meskipun nilai teoritisnya tepat 4,00. Latihan: Jelaskan secara kualitatif mengapa galat baku melonjak drastis saat $\rho$ naik dari $0,5$ ke $0,9$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung selang kepercayaan batch-means secara penuh (topik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kesesuaian data empiris di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan model $M/M/1$ salah hanya karena rata-rata 1 hari melenceng jauh dari $L$ teoritis.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan aturan 2-sigma vs. persentil eksak geometrik</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi keakuratan pendekatan normal $L + 1,645\sigma_N$ dibandingkan persentil eksak ke-95 geometrik. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keakuratan pendekatan normal $L + 1,645\sigma_N$ dibandingkan persentil eksak ke-95 geometrik. [S1]</p>
  <h4>Poin bahasan</h4><p>Keterbatasan pendekatan simetris normal. Evaluasi nilai pada $\rho = 0,50$ dan $\rho = 0,80$. Arah bias (meremehkan ekor panjang). Rekomendasi pemakaian rumus persentil eksak.</p>
  <h4>Definisi &amp; notasi</h4><p>Pendekatan normal $L + z_p \sigma_N$ vs. eksak $k_p = \lceil \ln(1 - p)/\ln(\rho) \rceil - 1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan rumus eksak geometrik untuk $M/M/1$; hindari pendekatan normal pada batas bawah/atas ruang tunggu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$ ($p = 0,95$), pendekatan normal memberi $4,00 + 1,645(4,47) = 11,35$ (dibulatkan 12), sedangkan nilai eksaknya adalah $k_{95} = 13$ pelanggan. Latihan: Bandingkan kedua metode untuk $p = 0,99$ pada $\rho = 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan normal hanya mulai layak untuk jumlah sistem yang sangat teragregasi.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan distribusi diskret sebelum beralih ke waktu tunggu di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memakai $L - 2\sigma_N$ dan memperoleh batas bawah negatif pelanggan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Waktu Tunggu Rata-Rata: W, W_q, dan Hukum Little</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rata-rata waktu di sistem dan waktu di antrean melalui Hukum Little dan konversi satuan yang disiplin.</p>
  <details>
  <summary><h3>A. Penurunan W = 1 / (mu - lambda) dan W_q = rho / (mu - lambda)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan Hukum Little pada hasil $L$ dan $L_q$ untuk memperoleh waktu rata-rata $W$ dan $W_q$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan Hukum Little pada hasil $L$ dan $L_q$ untuk memperoleh waktu rata-rata $W$ dan $W_q$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Hukum Little: $L = \lambda W$ dan $L_q = \lambda W_q$. Dekomposisi waktu total $W = W_q + 1/\mu$. Bentuk $W = 1/(\mu - \lambda)$. Bentuk $W_q = \lambda / [\mu(\mu - \lambda)]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$W = \frac{L}{\lambda} = \frac{1}{\mu - \lambda}$; $W_q = \frac{L_q}{\lambda} = \frac{\rho}{\mu - \lambda} = \frac{\lambda}{\mu(\mu - \lambda)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $W_q$ dahulu atau $W$ dahulu, lalu verifikasi silang bahwa selisih $W - W_q$ tepat sama dengan $1/\mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\lambda = 12$/jam dan $\mu = 16$/jam ($\rho = 0,75$), $W = 1/(16 - 12) = 0,25$ jam = 15 menit, $W_q = 0,75/4 = 0,1875$ jam = 11,25 menit, dan $1/\mu = 3,75$ menit ($11,25 + 3,75 = 15,00$). Latihan: Hitung $W$ dan $W_q$ dalam menit bila $\lambda = 20$/jam dan $\mu = 25$/jam.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi stasioner $\rho \lt 1$ tanpa pembatalan (reneging).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 4 ke distribusi eksponensial waktu tunggu Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa $W$ sudah mencakup waktu layanan ($1/\mu$), bukan hanya waktu mengantre.</p>
  </details>
  <details>
  <summary><h3>B. Disiplin konversi satuan waktu (jam, menit, detik)</h3></summary>
  <p><strong>Catatan:</strong> Menghilangkan galat skala satuan saat mencampur laju per jam dengan waktu layanan per menit atau detik. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghilangkan galat skala satuan saat mencampur laju per jam dengan waktu layanan per menit atau detik. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Aturan konsistensi dimensi $L$ (tak berdimensi/pelanggan). Konversi $\mu = 60 / E[S_{\text{menit}}]$. Konversi $W_{\text{menit}} = 60 W_{\text{jam}}$. Tabel pemeriksaan satuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $E[S]$ dalam detik, $\mu_{\text{jam}} = 3.600 / E[S_{\text{detik}}]$ dan $W_{\text{detik}} = 3.600 W_{\text{jam}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh laju ke satu satuan dasar (biasanya per jam) di baris pertama perhitungan, dan baru konversikan keluaran $W, W_q$ ke menit/detik di akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kedatangan 0,4 orang/menit sama dengan $\lambda = 24$/jam; waktu layanan rata-rata 120 detik sama dengan $\mu = 30$/jam ($\rho = 0,80$). Diperoleh $W = 1/6$ jam = 10 menit dan $W_q = 8$ menit. Latihan: Ulangi perhitungan dalam satuan menit langsung dan pastikan hasilnya identik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyesuaian laju musiman antar-jam (dibahas di Bab 17).</p>
  <h4>Keterkaitan</h4><p>Wajib diterapkan pada semua studi kasus Bab 17-19.</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan $\mu$ (pelanggan/menit) dari $\lambda$ (pelanggan/jam).</p>
  </details>
  <details>
  <summary><h3>C. Interpretasi PASTA dan waktu tunggu rata-rata pelanggan tiba</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa rata-rata waktu yang dialami pelanggan yang baru tiba tepat sama dengan rata-rata keadaan sistem pada waktu acak. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa rata-rata waktu yang dialami pelanggan yang baru tiba tepat sama dengan rata-rata keadaan sistem pada waktu acak. [S1]</p>
  <h4>Poin bahasan</h4><p>Prinsip PASTA (Poisson Arrivals See Time Averages). Rata-rata jumlah pelanggan dilihat saat tiba = $L$. Penurunan intuitif $W = (L + 1)/\mu$. Verifikasi aljabar $(L + 1)/\mu = 1/(\mu - \lambda)$.</p>
  <h4>Definisi &amp; notasi</h4><p>$W = \frac{L + 1}{\mu} = \frac{\rho/(1-\rho) + 1}{\mu} = \frac{1}{\mu(1 - \rho)} = \frac{1}{\mu - \lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan argumen $(L + 1)/\mu$ sebagai cek cepat: tiap pelanggan yang tiba harus menunggu $L$ orang di depannya plus layanan dirinya sendiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 12$/jam dan $\mu = 16$/jam ($L = 3$, $1/\mu = 3,75$ menit), $(3 + 1) \times 3,75 = 15,0$ menit $= W$. Latihan: Jelaskan mengapa rumus $(L + 1)/\mu$ hanya berlaku untuk kedatangan Poisson.</p>
  <h4>Batas Cakupan</h4><p>PASTA gagal pada kedatangan deterministik ($D/M/1$) atau berkelompok.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pembuktian distribusi waktu tunggu $W$ di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan PASTA untuk menilai rata-rata sistem dari mata pelayan saat kedatangan bersifat terjadwal.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan waktu tunggu bersyarat E[W_q | W_q > 0]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata waktu tunggu khusus bagi pelanggan yang tidak langsung dilayani. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata waktu tunggu khusus bagi pelanggan yang tidak langsung dilayani. [S1]</p>
  <h4>Poin bahasan</h4><p>Peluang menunggu $P(W_q > 0) = \rho$. Hasil simetris $E[W_q \mid W_q > 0] = W = 1/(\mu - \lambda)$. Makna intuitif akibat sifat tanpa memori. Penggunaan dalam evaluasi keluhan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[W_q \mid W_q > 0] = \frac{W_q}{\rho} = \frac{1}{\mu - \lambda} = W$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laporkan selalu dua angka berdampingan: $W_q$ untuk semua pelanggan dan $W$ untuk pelanggan yang harus mengantre.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,25$ dan $\mu = 12$/jam ($1/\mu = 5$ menit), $W_q = 1,67$ menit tampak sangat cepat, tetapi 25% pelanggan yang kebetulan mendapati loket sibuk harus menunggu rata-rata $W = 6,67$ menit. Latihan: Hitung $E[W_q \mid W_q > 0]$ saat $\lambda = 18$/jam dan $\mu = 20$/jam.</p>
  <h4>Batas Cakupan</h4><p>Identitas $E[W_q \mid W_q > 0] = W$ khusus bagi $M/M/1$ dengan sifat tanpa memori.</p>
  <h4>Keterkaitan</h4><p>Diperluas ke distribusi penuh bersyarat pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Menjanjikan kepada pelanggan yang mengantre bahwa mereka cukup menunggu $W_q$.</p>
  </details>
  <details>
  <summary><h3>E. Peluang pelanggan menunggu nol dan kontras terhadap M/D/1</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi waktu tunggu $M/M/1$ terhadap sistem deterministik $M/D/1$ pada nilai $\rho$ yang sama. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan efisiensi waktu tunggu $M/M/1$ terhadap sistem deterministik $M/D/1$ pada nilai $\rho$ yang sama. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Rasio $W_q(M/D/1) = 0,5 \cdot W_q(M/M/1)$. Pengaruh pengurangan variabilitas layanan tanpa menambah server. Nilai $W(M/D/1) = W_q(M/D/1) + 1/\mu$. Aplikasi pada otomatisasi layanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\lambda, \mu$ sama: $W_q(M/D/1) = \frac{\rho}{2(\mu - \lambda)}$ dan $W(M/D/1) = W_q(M/D/1) + \frac{1}{\mu}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung potensi penghematan waktu tunggu dari standarisasi proses layanan sebelum mengusulkan penambahan server.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\lambda = 12$/jam dan $\mu = 15$/jam ($\rho = 0,80$), $M/M/1$ menghasilkan $W_q = 16$ menit ($W = 20$ menit), sedangkan standarisasi penuh menjadi $M/D/1$ memangkas $W_q$ menjadi 8 menit ($W = 12$ menit, hemat 40% total waktu). Latihan: Hitung penghematan waktu pada $\rho = 0,60$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya perangkat standarisasi layanan.</p>
  <h4>Keterkaitan</h4><p>Memberi alternatif manajerial sebelum melompat ke $M/M/c$ (Buku 31).</p>
  <h4>Kesalahan umum</h4><p>Mengira menghilangkan variasi layanan dapat memangkas waktu total $W$ menjadi nol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Distribusi Waktu Tunggu W dan W_q serta Persentil SLA</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan fungsi distribusi kumulatif eksponensial dari $W$ dan distribusi campuran dari $W_q$ untuk menjawab target SLA.</p>
  <details>
  <summary><h3>A. Distribusi eksponensial waktu dalam sistem W</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa waktu total dalam sistem $W$ berdistribusi eksponensial dengan laju $\mu - \lambda$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan bahwa waktu total dalam sistem $W$ berdistribusi eksponensial dengan laju $\mu - \lambda$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Konvolusi jumlah geometrik peubah eksponensial. Rumus fungsi densitas $f_W(t)$. Rumus ekor $P(W > t) = e^{-(\mu - \lambda)t}$. Kesamaan rata-rata dan simpangan baku $\sigma_W = W$.</p>
  <h4>Definisi &amp; notasi</h4><p>$F_W(t) = 1 - e^{-(\mu - \lambda)t}$, $P(W > t) = e^{-(\mu - \lambda)t}$ untuk $t \ge 0$; $\sigma_W = 1/(\mu - \lambda)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selisih kapasitas $\mu - \lambda$ dalam satuan yang sama dengan $t$ saat mengevaluasi eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\lambda = 12$/jam dan $\mu = 16$/jam ($\mu - \lambda = 4$/jam), maka peluang pelanggan berada di sistem lebih dari 30 menit ($0,5$ jam) adalah $e^{-4(0,5)} = e^{-2} = 0,1353$ (13,53%). Latihan: Hitung $P(W > 15\,\text{menit})$ untuk kasus yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi disiplin FIFO pada model $M/M/1$.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti perencanaan SLA waktu total pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai laju $\mu$ bukan $\mu - \lambda$ pada eksponen $e^{-(\mu - \lambda)t}$.</p>
  </details>
  <details>
  <summary><h3>B. Distribusi campuran waktu dalam antrean W_q</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan distribusi $W_q$ yang memiliki titik massa di $t = 0$ sebesar $1 - \rho$ dan ekor eksponensial untuk $t > 0$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan distribusi $W_q$ yang memiliki titik massa di $t = 0$ sebesar $1 - \rho$ dan ekor eksponensial untuk $t > 0$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Peluang tidak menunggu $P(W_q = 0) = 1 - \rho$. Ekor $P(W_q > t) = \rho e^{-(\mu - \lambda)t}$ untuk $t \ge 0$. Bentuk CDF $F_{W_q}(t) = 1 - \rho e^{-(\mu - \lambda)t}$. Verifikasi diskontinuitas loncat di $t = 0$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(W_q > t) = \rho e^{-(\mu - \lambda)t}$ untuk $t \ge 0$; $P(W_q \le t) = 1 - \rho e^{-(\mu - \lambda)t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah SLA mengukur waktu tunggu <em>antre saja</em> ($W_q$) atau <em>total sampai selesai</em> ($W$); selisihnya adalah faktor pengali $\rho$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\lambda = 12$/jam dan $\mu = 16$/jam ($\rho = 0,75$, $\mu - \lambda = 4$/jam), peluang menunggu antre lebih dari 30 menit adalah $0,75 e^{-2} = 0,1015$ (10,15%), dibanding $13,53\%$ untuk waktu total $W$. Latihan: Hitung $P(W_q \le 10\,\text{menit})$.</p>
  <h4>Batas Cakupan</h4><p>Bukan distribusi eksponensial murni karena memiliki atom probabilitas di nol.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menaksir metrik SLA layanan telepon/loket.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali $\rho$ saat menghitung $P(W_q > t)$.</p>
  </details>
  <details>
  <summary><h3>C. Persentil SLA t_p untuk W dan W_q</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan batas waktu $t_p$ agar minimal fraksi $p$ pelanggan terlayani dalam batas tersebut. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan batas waktu $t_p$ agar minimal fraksi $p$ pelanggan terlayani dalam batas tersebut. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Persentil waktu sistem $t_p(W)$. Persentil waktu antre $t_p(W_q)$. Kasus khusus $t_p(W_q) = 0$ bila $p \le 1 - \rho$. Perbandingan $t_{90}$ dan $t_{95}$ terhadap rata-rata.</p>
  <h4>Definisi &amp; notasi</h4><p>$t_p(W) = \frac{-\ln(1 - p)}{\mu - \lambda}$; $t_p(W_q) = \max\!\left(0, \frac{\ln(\rho / (1 - p))}{\mu - \lambda}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek apakah $1 - p \ge \rho$; bila ya, persentil antre $t_p(W_q)$ adalah 0 karena sebagian besar pelanggan langsung dilayani.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 12$/jam, $\mu = 16$/jam ($\rho = 0,75$, $\mu - \lambda = 4$/jam), persentil ke-90 waktu antre adalah $\ln(0,75/0,10)/4 = \ln(7,5)/4 = 2,0149/4 = 0,5037$ jam = 30,2 menit (jauh lebih besar dari $W_q = 11,25$ menit!). Latihan: Hitung $t_{95}(W)$ dalam menit.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini hanya berlaku di bawah asumsi FIFO; disiplin prioritas mengubah ekor distribusi.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat hitung target kapasitas pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira target 90% pelanggan terlayani dalam 15 menit terpenuhi cukup dengan membuat $W_q = 15$ menit.</p>
  </details>
  <details>
  <summary><h3>D. Simpangan baku W_q dan perbandingan ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan variansi dan simpangan baku waktu antre $W_q$ untuk memperlihatkan besarnya dispersi pengalaman antre. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan variansi dan simpangan baku waktu antre $W_q$ untuk memperlihatkan besarnya dispersi pengalaman antre. [S1]</p>
  <h4>Poin bahasan</h4><p>Momen kedua $E[W_q^2] = 2\rho / (\mu - \lambda)^2$. Variansi $Var(W_q) = \rho(2 - \rho) / (\mu - \lambda)^2$. Rasio $\sigma_{W_q} / W_q = \sqrt{(2 - \rho)/\rho}$. Konsekuensi bagi kepuasan pengguna.</p>
  <h4>Definisi &amp; notasi</h4><p>$Var(W_q) = \frac{\rho(2 - \rho)}{(\mu - \lambda)^2}$, sehingga $\sigma_{W_q} = \frac{\sqrt{\rho(2 - \rho)}}{\mu - \lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $Var(W_q)$ untuk melihat bahwa bahkan saat rata-rata tampak pendek, sebagian pelanggan mengalami tunggu beberapa kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,75$ dan $\mu - \lambda = 4$/jam ($W_q = 11,25$ menit), $\sigma_{W_q} = 60 \times \sqrt{0,75(1,25)}/4 = 15\sqrt{0,9375} = 14,52$ menit (lebih besar dari rata-rata 11,25 menit). Latihan: Verifikasi $\sigma_{W_q} \to \sigma_W$ saat $\rho \to 1$.</p>
  <h4>Batas Cakupan</h4><p>Dispersi ekstrem ini dapat ditekan dengan penjadwalan atau disiplin selain FIFO.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis pengalaman ekstrem pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $Var(W_q) = W_q^2$ seolah $W_q$ eksponensial murni.</p>
  </details>
  <details>
  <summary><h3>E. Efek perubahan disiplin terhadap distribusi W (FIFO vs. LIFO vs. SIRO)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif dan kuantitatif bahwa rata-rata $W$ tidak berubah, tetapi variansi dan ekor $W$ berubah tajam antar-disiplin. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara kualitatif dan kuantitatif bahwa rata-rata $W$ tidak berubah, tetapi variansi dan ekor $W$ berubah tajam antar-disiplin. [S1]</p>
  <h4>Poin bahasan</h4><p>Invariansi rata-rata $W$ pada disiplin work-conserving. Urutan variansi: $Var(W_{\text{FIFO}}) \lt Var(W_{\text{SIRO}}) \lt Var(W_{\text{LIFO}})$. Implikasi keadilan layanan. Penggunaan kembali teori dasar Buku 29 Bab 4.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk seluruh disiplin non-preemptif yang tidak bergantung waktu layanan: $E[W]$ tetap $1/(\mu - \lambda)$, sedangkan $Var(W_q)$ membesar pada LIFO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pertahankan FIFO bila target SLA berbasis persentil ekor (seperti $P(W_q > 15\,\text{menit})$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$, $W_q$ tetap sama untuk FIFO dan LIFO, tetapi pada LIFO sebagian kecil pelanggan yang tertahan di bawah tumpukan mengalami waktu tunggu ekstrem jauh di atas $t_{95}(\text{FIFO})$. Latihan: Jelaskan mengapa layanan kasir tidak boleh memakai LIFO.</p>
  <h4>Batas Cakupan</h4><p>Penurunan eksplisit variansi LIFO dan SIRO memerlukan transformasi Laplace di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 29 Bab 4 ke metrik SLA Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengganti FIFO ke LIFO akan menurunkan waktu tunggu rata-rata $W_q$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Perancangan Kapasitas M/M/1 Berbasis Target SLA</h2></summary>
<p><strong>Catatan:</strong> Bab ini membalik rumus kinerja M/M/1 untuk menentukan laju layanan minimum $\mu^*$ atau batas kedatangan maksimum $\lambda^*$ agar target SLA terpenuhi.</p>
  <details>
  <summary><h3>A. Menentukan kapasitas minimum mu* dari target W dan W_q</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan persamaan kuadrat/linier untuk memperoleh laju layanan minimum $\mu^*$ dari target rata-rata $W_{\max}$ atau $W_{q,\max}$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyelesaikan persamaan kuadrat/linier untuk memperoleh laju layanan minimum $\mu^*$ dari target rata-rata $W_{\max}$ atau $W_{q,\max}$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Inversi rumus $W$: $\mu^* = \lambda + 1/W_{\max}$. Persamaan kuadrat dari $W_q = \lambda/[\mu(\mu-\lambda)]$. Solusi akar positif $\mu^*$. Batas aman $\mu^* > \lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>Dari $W \le W_{\max}$: $\mu^* = \lambda + \frac{1}{W_{\max}}$. Dari $W_q \le W_{q,\max}$: $\mu^* = \frac{\lambda + \sqrt{\lambda^2 + 4\lambda / W_{q,\max}}}{2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $W_{\max}$ dan $\lambda$ berada dalam satuan yang sama sebelum memasukkan ke akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\lambda = 12$/jam dan target $W_q \le 10$ menit ($1/6$ jam), diperoleh $\mu^* = (12 + \sqrt{144 + 4(12)(6)})/2 = (12 + \sqrt{432})/2 = (12 + 20,785)/2 = 16,39$/jam (waktu layanan rata-rata maksimal 3,66 menit). Latihan: Hitung $\mu^*$ untuk target $W \le 15$ menit pada $\lambda = 12$/jam.</p>
  <h4>Batas Cakupan</h4><p>Jika kecepatan fisik satu server tidak mampu mencapai $\mu^*$, diperlukan penambahan server $M/M/c$ (Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menjadi langkah terbalik dari Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $\mu = \lambda$ dengan mengira kapasitas tepat sama dengan kedatangan sudah cukup.</p>
  </details>
  <details>
  <summary><h3>B. Menentukan kapasitas minimum mu* dari target persentil SLA</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan inversi rumus ekor $P(W > t) \le \alpha$ dan $P(W_q > t) \le \alpha$ untuk menetapkan $\mu^*$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan inversi rumus ekor $P(W > t) \le \alpha$ dan $P(W_q > t) \le \alpha$ untuk menetapkan $\mu^*$. [S1]</p>
  <h4>Poin bahasan</h4><p>Dari $P(W > t) \le \alpha$: $\mu^* = \lambda - \ln(\alpha)/t$. Dari $P(W_q > t) \le \alpha$: solusi numerik $\rho e^{-(\mu-\lambda)t} = \alpha$. Metode bagi-dua (bisection) cepat. Perbandingan $\mu^*$ rata-rata vs. SLA persentil.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $W$: $\mu^* = \lambda + \frac{\ln(1/\alpha)}{t}$. Untuk $W_q$: cari $\mu > \lambda$ sehingga $\frac{\lambda}{\mu} e^{-(\mu-\lambda)t} = \alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $\mu^*$ dari rumus $W$ sebagai batas atas pencarian awal metode bagi-dua untuk $W_q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Agar 90% pelanggan selesai dalam 20 menit ($t = 1/3$ jam, $\alpha = 0,10$) dengan $\lambda = 12$/jam, $\mu^* = 12 + \ln(10)/(1/3) = 12 + 6,908 = 18,91$/jam (waktu layanan $\le 3,17$ menit, $\rho = 0,635$). Latihan: Verifikasi bahwa $P(W_q > 1/3) \le 0,10$ pada $\mu = 18,0$/jam.</p>
  <h4>Batas Cakupan</h4><p>Asumsi waktu layanan tetap eksponensial selama kecepatan ditingkatkan.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan biaya kecepatan server pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghapus syarat $\rho$ di depan eksponensial untuk target SLA $W_q$.</p>
  </details>
  <details>
  <summary><h3>C. Menentukan laju kedatangan maksimum lambda* (batas beban)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas penerimaan pelanggan maksimum $\lambda^*$ pada server tetap $\mu$ agar SLA tidak terlampaui. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas penerimaan pelanggan maksimum $\lambda^*$ pada server tetap $\mu$ agar SLA tidak terlampaui. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Inversi terhadap $\lambda$ dari $W_{\max}$: $\lambda^* = \mu - 1/W_{\max}$. Dari $W_{q,\max}$: $\lambda^* = \mu^2 W_{q,\max} / (1 + \mu W_{q,\max})$. Dari $P(W > t) \le \alpha$. Aplikasi pada pembatasan janji temu (admission control).</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda^* = \mu - \frac{1}{W_{\max}}$ (dari $W$); $\lambda^* = \frac{\mu^2 W_{q,\max}}{1 + \mu W_{q,\max}}$ (dari $W_q$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah $\lambda^*$ positif; jika $1/\mu > W_{\max}$, tidak ada $\lambda > 0$ yang memenuhi target.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang dokter melayani $\mu = 6$ pasien/jam (10 menit/pasien). Jika target waktu antre rata-rata maksimal $W_q = 15$ menit ($0,25$ jam), maka $\lambda^* = (36 \times 0,25)/(1 + 6 \times 0,25) = 9/2,5 = 3,6$ pasien/jam ($\rho = 0,60$). Latihan: Hitung $\lambda^*$ jika target waktu total $W \le 20$ menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan kedatangan tak terduga (walk-in) di luar kuota janji temu.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan desain sistem kuota pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membuka kuota sebesar $\mu$ penuh dengan harapan nol waktu tunggu.</p>
  </details>
  <details>
  <summary><h3>D. Aturan utilisasi aman (headroom) untuk M/M/1</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan pedoman praktis cadangan kapasitas $(1 - \rho)$ untuk menahan fluktuasi acak dan ketidakpastian taksiran $\lambda$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan pedoman praktis cadangan kapasitas $(1 - \rho)$ untuk menahan fluktuasi acak dan ketidakpastian taksiran $\lambda$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Mengapa $\rho = 0,80$ sering dipakai sebagai batas kuning. Mengapa $\rho \le 0,70$ dibutuhkan pada layanan sensitif waktu. Dampak selisih 10% galat taksiran $\lambda$ terhadap $W$. Hubungan headroom dengan $1/(\mu - \lambda)$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\lambda$ meningkat sebesar $\delta$, kenaikan relatif $W$ adalah $\frac{\delta}{1 - \rho - \delta}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sediakan cadangan kapasitas minimal 20-30% pada satu pelayan tunggal agar lonjakan kecil tidak memicu ledakan antrean.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$ ($1 - \rho = 0,20$), lonjakan permintaan 10% ($\delta = 0,08$ menjadi $\rho = 0,88$) menaikkan $W$ sebesar $0,08 / 0,12 = 66,7\%$. Pada $\rho = 0,60$, lonjakan 10% ($\delta = 0,06$) hanya menaikkan $W$ sebesar $0,06 / 0,34 = 17,6\%$. Latihan: Hitung dampak lonjakan 5% pada $\rho = 0,90$.</p>
  <h4>Batas Cakupan</h4><p>Aturan headroom lebih ketat pada satu server dibanding server paralel (Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan ke analisis sensitivitas penuh di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap utilisasi 95% sebagai tanda efisiensi tinggi padahal sistem hampir runtuh.</p>
  </details>
  <details>
  <summary><h3>E. Prosedur memilih antara percepat server vs. tambah server</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan ambang keputusan kapan mempercepat satu server $M/M/1$ masih layak dan kapan harus pindah ke $M/M/2$ (Buku 31). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan ambang keputusan kapan mempercepat satu server $M/M/1$ masih layak dan kapan harus pindah ke $M/M/2$ (Buku 31). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Batas fisik percepatan satu pekerja/mesin. Keuntungan kecepatan vs. paralelisme. Kelemahan titik kegagalan tunggal (single point of failure). Tanda kapan evaluasi dilanjutkan ke Buku 31.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu server berlaju $2\mu$ selalu memiliki $W$ lebih kecil dari dua server masing-masing berlaju $\mu$, tetapi kurang tahan terhadap kerusakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kelayakan teknis dan risiko downtime antara memperbesar $\mu$ dan menambah server $c$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Server tunggal $\mu = 20$/jam dengan $\lambda = 16$/jam ($W = 15$ menit). Jika digandakan kecepatannya menjadi $40$/jam ($M/M/1$), $W = 1/24$ jam = 2,5 menit. Namun jika mesin tunggal rusak, seluruh layanan mati 100%. Latihan: Susun tiga kriteria non-kecepatan yang mendukung peralihan ke $M/M/2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus Erlang-C atau $W_q$ untuk $M/M/2$ (milik Blueprint Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan batas cakupan alami Buku 30 terhadap Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Memilih satu server supercepat semata-mata karena rata-rata $W$ kecil tanpa mengevaluasi risiko kegagalan tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Analisis Biaya Sistem M/M/1</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengintegrasikan ukuran kinerja $L$ dan $L_q$ dengan biaya tunggu pelanggan serta biaya kecepatan layanan untuk memperoleh $\mu^*$ optimal.</p>
  <details>
  <summary><h3>A. Fungsi biaya total TC(mu) = c_s mu + c_w L</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi biaya total per satuan waktu sebagai jumlah biaya kapasitas layanan dan biaya tunggu pelanggan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan fungsi biaya total per satuan waktu sebagai jumlah biaya kapasitas layanan dan biaya tunggu pelanggan. [S2]</p>
  <h4>Poin bahasan</h4><p>Biaya kapasitas linier $c_s \mu$. Biaya tunggu per pelanggan per satuan waktu $c_w$. Konversi satuan biaya (misalnya Rp/jam). Syarat domain $\mu > \lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>$TC(\mu) = c_s \mu + c_w \frac{\lambda}{\mu - \lambda}$, dengan $\mu > \lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa $c_s \mu$ dan $c_w L$ keduanya bersatuan uang per satuan waktu (misalnya Rp/jam).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $c_s = \text{Rp}20.000$/unit kapasitas/jam, $c_w = \text{Rp}45.000$/pelanggan/jam, $\lambda = 8$/jam, dan $\mu = 12$/jam, maka $TC(12) = 20.000(12) + 45.000(8/4) = 240.000 + 90.000 = \text{Rp}330.000$/jam. Latihan: Hitung $TC(10)$ dan $TC(16)$ untuk kasus ini.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup optimasi biaya diskret $c$ server (dibahas pada Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menggunakan rumus $L$ dari Bab 4 untuk pengambilan keputusan ekonomi.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $c_w$ dengan $W$ bukan $L$, sehingga kehilangan faktor frekuensi kedatangan $\lambda$.</p>
  </details>
  <details>
  <summary><h3>B. Turunan pertama dan laju layanan optimal mu*</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup laju layanan optimal $\mu^*$ menggunakan kalkulus diferensial dan memeriksa konveksitas. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan rumus tertutup laju layanan optimal $\mu^*$ menggunakan kalkulus diferensial dan memeriksa konveksitas. [S2]</p>
  <h4>Poin bahasan</h4><p>Turunan pertama $TC'(\mu) = 0$. Turunan kedua $TC''(\mu) > 0$ (jaminan minimum global). Rumus tertutup $\mu^* = \lambda + \sqrt{\lambda c_w / c_s}$. Makna suku cadangan kapasitas $\sqrt{\lambda c_w / c_s}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu^* = \lambda + \sqrt{\frac{\lambda c_w}{c_s}}$; biaya minimum $TC(\mu^*) = c_s \lambda + 2\sqrt{\lambda c_s c_w}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung cadangan kapasitas optimal $\Delta = \sqrt{\lambda c_w / c_s}$ dahulu, lalu tambahkan ke $\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan contoh subbab A ($\lambda = 8$, $c_s = 20.000$, $c_w = 45.000$), $\Delta = \sqrt{8 \times 45.000 / 20.000} = \sqrt{18} = 4,24$/jam, sehingga $\mu^* = 12,24$/jam dan $TC(\mu^*) = 160.000 + 2\sqrt{8 \times 20.000 \times 45.000} = 160.000 + 169.706 = \text{Rp}329.706$/jam. Latihan: Hitung $\mu^*$ jika biaya tunggu $c_w$ berlipat dua menjadi Rp90.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $\mu$ dapat dipilih kontinu (bukan paket diskret).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar analisis biaya tunggu antre saja di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji turunan kedua atau lupa menambah suku $\lambda$ di depan akar.</p>
  </details>
  <details>
  <summary><h3>C. Variasi biaya tunggu antrean saja (c_w L_q)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan hasil optimasi bila biaya tunggu hanya dibebankan saat pelanggan mengantre ($L_q$), bukan saat sedang dilayani ($L$). [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan hasil optimasi bila biaya tunggu hanya dibebankan saat pelanggan mengantre ($L_q$), bukan saat sedang dilayani ($L$). [S2]</p>
  <h4>Poin bahasan</h4><p>Alasan ekonomi memisahkan waktu antre dari waktu layanan. Fungsi $TC_q(\mu) = c_s \mu + c_w L_q$. Selisih $TC(\mu) - TC_q(\mu) = c_w \rho$. Evaluasi numerik terhadap $\mu^*$.</p>
  <h4>Definisi &amp; notasi</h4><p>$TC_q(\mu) = c_s \mu + c_w \frac{\lambda^2}{\mu(\mu - \lambda)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $TC_q'(\mu) = 0$ secara numerik; karena biaya layanan $c_w \rho$ juga turun saat $\mu$ naik, nilai $\mu_q^*$ sedikit lebih kecil dari $\mu^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 8, c_s = 20.000, c_w = 45.000$, di $\mu = 12$/jam: $L_q = 8^2/(12 \times 4) = 1,333$, sehingga $TC_q(12) = 240.000 + 60.000 = \text{Rp}300.000$/jam (selisih Rp30.000 tepat sama dengan $45.000 \times 8/12$). Latihan: Bandingkan $TC_q(11,5)$ dan $TC_q(12,5)$.</p>
  <h4>Batas Cakupan</h4><p>Pada layanan yang tidak menghasilkan nilai saat menunggu (seperti parkir truk), $L_q$ adalah basis biaya utama.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keputusan ekonomi ke perbedaan $W$ vs. $W_q$.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\mu^*$ dari $L$ dan $L_q$ selalu sama persis.</p>
  </details>
  <details>
  <summary><h3>D. Perbandingan paket kapasitas diskret dan biaya tetap</h3></summary>
  <p><strong>Catatan:</strong> Memilih alternatif terbaik dari beberapa paket mesin/kecepatan diskret yang memiliki biaya tetap per jam. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih alternatif terbaik dari beberapa paket mesin/kecepatan diskret yang memiliki biaya tetap per jam. [S2]</p>
  <h4>Poin bahasan</h4><p>Daftar alternatif $(\mu_i, C_i)$. Evaluasi $TC_i = C_i + c_w L(\lambda, \mu_i)$. Pengabaian paket yang melanggar $\mu_i \le \lambda$. Tabel keputusan ekonomi.</p>
  <h4>Definisi &amp; notasi</h4><p>$i^* = \arg\min_{\mu_i > \lambda} \left(C_i + c_w \frac{\lambda}{\mu_i - \lambda}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun tabel berisi 3-5 paket kecepatan riil, singkirkan yang tidak stabil, dan pilih total biaya terendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\lambda = 10$/jam dan $c_w = \text{Rp}50.000$/jam: Paket A ($\mu = 12$, $C = \text{Rp}100.000$) memberi $TC = 100.000 + 250.000 = \text{Rp}350.000$; Paket B ($\mu = 15$, $C = \text{Rp}180.000$) memberi $TC = 180.000 + 100.000 = \text{Rp}280.000$; Paket C ($\mu = 20$, $C = \text{Rp}300.000$) memberi $TC = 300.000 + 50.000 = \text{Rp}350.000$. Pilihan optimal: Paket B. Latihan: Evaluasi jika $c_w$ naik menjadi Rp80.000/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan biaya modal awal terdiskonto selain yang sudah dikonversi ke biaya per jam.</p>
  <h4>Keterkaitan</h4><p>Format ini menjadi jembatan langsung ke analisis biaya $M/M/c$ pada Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Memilih paket termurah ($C_i$ terendah) tanpa memperhitungkan biaya tunggu pelanggan.</p>
  </details>
  <details>
  <summary><h3>E. Sensitivitas mu* terhadap estimasi biaya tunggu c_w</h3></summary>
  <p><strong>Catatan:</strong> Menilai ketahanan keputusan $\mu^*$ ketika biaya tunggu $c_w$ sulit diukur secara eksak. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai ketahanan keputusan $\mu^*$ ketika biaya tunggu $c_w$ sulit diukur secara eksak. [S2]</p>
  <h4>Poin bahasan</h4><p>Elastisitas cadangan kapasitas $\Delta$ terhadap $c_w$ adalah $0,5$. Sifat datar kurva $TC(\mu)$ di sekitar optimum. Analisis titik impas $c_w$ antar-dua paket. Rekomendasi pelaporan rentang $c_w$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $c_w$ salah ditaksir sebesar faktor $r$, rasio cadangan kapasitas berubah sebesar $\sqrt{r}$. Titik impas antara paket A dan B: $c_w^* = (C_B - C_A) / (L_A - L_B)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung titik impas $c_w^*$ alih-alih berdebat mengenai satu angka pasti $c_w$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada kasus Paket A ($\mu=12, L=5, C=100.000$) dan Paket B ($\mu=15, L=2, C=180.000$), titik impasnya adalah $c_w^* = (180.000 - 100.000)/(5 - 2) = \text{Rp}26.667$/jam. Selama manajemen menilai biaya tunggu di atas Rp26.667/jam, Paket B selalu lebih hemat. Latihan: Hitung titik impas antara Paket B dan Paket C.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini tidak menggantikan survei kesediaan membayar (willingness-to-pay) bila diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan ketangguhan keputusan ekonomi di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menunda keputusan kapasitas semata-mata karena angka $c_w$ belum pasti 100%.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Sensitivitas Nonlinier Dekat Batas Kestabilan (rho Mendekati 1)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi efek hiperbolik (hockey-stick curve) saat utilisasi mendekati 1 beserta implikasinya terhadap manajemen antrean.</p>
  <details>
  <summary><h3>A. Turunan pertama L dan W terhadap lambda dan rho</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan laju perubahan seketika dari $L$ dan $W$ terhadap perubahan kecil $\lambda$ atau $\rho$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan laju perubahan seketika dari $L$ dan $W$ terhadap perubahan kecil $\lambda$ atau $\rho$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Turunan $dL/d\rho = 1/(1 - \rho)^2$. Turunan $\partial W / \partial \lambda = 1/(\mu - \lambda)^2$. Rasio kenaikan di $\rho = 0,90$ vs. $\rho = 0,50$. Interpretasi geometris kemiringan kurva.</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{dL}{d\rho} = \frac{1}{(1 - \rho)^2}$; $\frac{\partial W}{\partial \lambda} = \frac{1}{(\mu - \lambda)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan turunan ini untuk memperkirakan sensitivitas lokal saat $\lambda$ bergerak beberapa persen di sekitar titik operasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,50$, $dL/d\rho = 1/0,25 = 4$; pada $\rho = 0,90$, $dL/d\rho = 1/0,01 = 100$ (25 kali lebih sensitif!). Latihan: Hitung nilai $dL/d\rho$ pada $\rho = 0,80$ dan $\rho = 0,95$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi linier lokal tidak akurat untuk lonjakan $\Delta\rho$ besar di dekat 1.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis perilaku ekstrem Bab 4 dan Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan proyeksi linier dari kenaikan masa lalu pada saat $\rho$ sudah di atas 0,85.</p>
  </details>
  <details>
  <summary><h3>B. Elastisitas beban L terhadap rho</h3></summary>
  <p><strong>Catatan:</strong> Menghitung persentase kenaikan jumlah antrean untuk setiap 1% kenaikan kedatangan. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung persentase kenaikan jumlah antrean untuk setiap 1% kenaikan kedatangan. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi elastisitas $E_{L,\rho} = (\rho / L)(dL/d\rho)$. Rumus ringkas $E_{L,\rho} = 1 / (1 - \rho)$. Nilai elastisitas pada $\rho = 0,50; 0,80; 0,90; 0,95$. Makna operasional elastisitas 20.</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{L,\rho} = \frac{1}{1 - \rho}$ dan $E_{W,\rho} = \frac{\rho}{1 - \rho}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sampaikan angka elastisitas kepada pimpinan operasional agar dampak kenaikan kecil permintaan 1% langsung terasa konkret.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,95$, elastisitas $L$ adalah $1/0,05 = 20$ (kenaikan 1% permintaan memicu lonjakan ~20% panjang sistem!). Latihan: Hitung $E_{W,\rho}$ saat $\rho = 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada perubahan infinitesimal di sekitar keadaan tunak.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam komunikasi risiko kapasitas pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan 10% volume penjualan hanya akan menambah 10% waktu tunggu.</p>
  </details>
  <details>
  <summary><h3>C. Efek penurunan kapasitas (degradasi mu)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dampak penurunan kecil kecepatan layanan $\mu$ (misalnya gangguan teknis atau kelelahan staf) terhadap antrean. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak penurunan kecil kecepatan layanan $\mu$ (misalnya gangguan teknis atau kelelahan staf) terhadap antrean. [S1]</p>
  <h4>Poin bahasan</h4><p>Turunan $\partial W / \partial \mu = -1/(\mu - \lambda)^2$. Simetri dampak $+\Delta\lambda$ dan $-\Delta\mu$. Skenario degradasi 5% saat beban normal. Langkah mitigasi cepat pemulihan $\mu$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan $\mu$ sebesar $\Delta$ berdampak identik terhadap $W$ dengan kenaikan $\lambda$ sebesar $\Delta$, yaitu mengubah selisih kapasitas $(\mu - \lambda)$ menjadi $(\mu - \lambda - \Delta)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa sensitivitas terhadap penurunan $\mu$ sama seriusnya dengan lonjakan $\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem memiliki $\lambda = 18$/jam dan $\mu = 20$/jam ($W = 30$ menit). Jika kecepatan turun hanya 5% (menjadi 19/jam), $W$ berlipat dua menjadi 60 menit! Latihan: Hitung kenaikan $W$ bila $\mu$ turun 10% dari kondisi awal tersebut.</p>
  <h4>Batas Cakupan</h4><p>Jika penurunan membuat $\mu \le \lambda$, sistem langsung menjadi tak stabil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemeliharaan peralatan dengan kinerja layanan.</p>
  <h4>Kesalahan umum</h4><p>Hanya memantau volume pelanggan masuk tanpa memantau penurunan kecepatan layanan aktual.</p>
  </details>
  <details>
  <summary><h3>D. Batas validitas aproksimasi keadaan tunak saat rho -> 1</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan waktu relaksasi sistem agar pembaca memahami bahwa kondisi tunak hampir tidak pernah tercapai selama satu shift saat $\rho \ge 0,95$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan waktu relaksasi sistem agar pembaca memahami bahwa kondisi tunak hampir tidak pernah tercapai selama satu shift saat $\rho \ge 0,95$. [S1]</p>
  <h4>Poin bahasan</h4><p>Konsep waktu relaksasi $\tau_r$. Proporsionalitas $\tau_r \propto 1 / (\sqrt{\mu} - \sqrt{\lambda})^2$. Perbandingan $\tau_r$ pada $\rho = 0,50$ vs. $\rho = 0,95$. Alasan beralih ke analisis transien atau simulasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu relaksasi karakteristik: $\tau_r = \frac{1}{(\sqrt{\mu} - \sqrt{\lambda})^2}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\tau_r$ terhadap panjang jam sibuk operasi; bila $\tau_r$ lebih panjang dari shift, rumus tunak $M/M/1$ hanya merupakan batas atas jangka panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\mu = 16$/jam ($\sqrt{\mu} = 4$), pada $\lambda = 4$/jam ($\rho = 0,25$), $\tau_r = 1/(4 - 2)^2 = 0,25$ jam = 15 menit (cepat stabil). Pada $\lambda = 14,44$/jam ($\rho = 0,9025, \sqrt{\lambda} = 3,8$), $\tau_r = 1/(4 - 3,8)^2 = 25$ jam (tak mungkin stabil dalam 1 shift 8 jam!). Latihan: Hitung $\tau_r$ untuk $\mu = 16$ dan $\lambda = 9$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $\tau_r$ ini merupakan indikator orde besaran (skala eksponensial transien), bukan batas eksak kaku.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan bahasan transien di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan sistem pulih seketika setelah jam sibuk berakhir saat $\rho$ tetap tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman grafik kurva tongkat hoki (hockey-stick curve)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan membaca grafik $L, W_q$, dan $t_{95}$ terhadap $\rho$ untuk presentasi manajerial. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun panduan membaca grafik $L, W_q$, dan $t_{95}$ terhadap $\rho$ untuk presentasi manajerial. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Tiga zona operasi: hijau ($\rho \lt 0,70$), kuning ($0,70 \le \rho \le 0,85$), merah ($\rho > 0,85$). Penanda titik operasi saat ini. Visualisasi ruang cadangan. Menghindari skala sumbu y yang memotong puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Nilai acuan zona pada $M/M/1$: di $\rho = 0,70$, $L = 2,33$; di $\rho = 0,85$, $L = 5,67$; di $\rho = 0,95$, $L = 19,00$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu tampilkan satu titik perbandingan sebelum dan sesudah intervensi pada kurva yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menurunkan $\rho$ dari $0,90$ ke $0,80$ (hanya menambah kapasitas 12,5%) memangkas rata-rata antrean $L_q$ dari $8,10$ menjadi $3,20$ (turun 60,5%). Latihan: Hitung persentase penurunan $L_q$ saat $\rho$ turun dari $0,95$ ke $0,90$.</p>
  <h4>Batas Cakupan</h4><p>Angka zona warna khusus untuk $M/M/1$ (untuk $M/M/c$ besar, zona hijau dapat lebih tinggi).</p>
  <h4>Keterkaitan</h4><p>Menjadi bahan presentasi pada studi kasus Bab 18 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target KPI utilisasi 95% tanpa menampilkan efeknya pada kurva waktu tunggu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Periode Sibuk, Periode Menganggur, dan Siklus Operasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas lama waktu pelayan bekerja terus-menerus tanpa henti (periode sibuk) dan periode istirahatnya (periode menganggur) pada M/M/1.</p>
  <details>
  <summary><h3>A. Distribusi eksponensial periode menganggur I</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa lama periode menganggur $I$ mengikuti distribusi eksponensial berparameter $\lambda$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bahwa lama periode menganggur $I$ mengikuti distribusi eksponensial berparameter $\lambda$. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi periode menganggur $I$ sejak sistem menjadi kosong. Sifat tanpa memori kedatangan Poisson. Nilai ekspektasi $E[I] = 1/\lambda$. Simpangan baku $\sigma_I = 1/\lambda$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[I] = \frac{1}{\lambda}$, $Var(I) = \frac{1}{\lambda^2}$, dan $P(I > t) = e^{-\lambda t}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan fakta bahwa periode menganggur berakhir tepat saat kedatangan berikutnya tiba.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\lambda = 12$/jam, rata-rata waktu istirahat server sebelum pelanggan berikutnya tiba adalah $1/12$ jam = 5 menit, dan peluang jeda kosong bertahan lebih dari 10 menit adalah $e^{-2} = 0,1353$. Latihan: Hitung $E[I]$ bila $\lambda = 15$/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sistem dengan kedatangan berpola jadwal tetap.</p>
  <h4>Keterkaitan</h4><p>Menjadi pasangan siklus bagi periode sibuk $B$ di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira rata-rata periode menganggur bergantung pada kecepatan layanan $\mu$.</p>
  </details>
  <details>
  <summary><h3>B. Ekspektasi periode sibuk E[B] dan panjang siklus E[C]</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan ekspektasi periode sibuk $E[B]$ menggunakan argumen proporsi waktu sibuk $E[B]/(E[B]+E[I]) = \rho$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan ekspektasi periode sibuk $E[B]$ menggunakan argumen proporsi waktu sibuk $E[B]/(E[B]+E[I]) = \rho$. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi periode sibuk $B$ (dari $n: 0 \to 1$ sampai kembali ke $n = 0$). Persamaan pembaruan $E[B]/(E[B] + E[I]) = \rho$. Hasil $E[B] = 1/(\mu - \lambda)$. Panjang satu siklus penuh $E[C] = E[I] + E[B]$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[B] = \frac{1}{\mu - \lambda}$; $E[C] = \frac{1}{\lambda} + \frac{1}{\mu - \lambda} = \frac{\mu}{\lambda(\mu - \lambda)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan kesamaan mengejutkan $E[B] = W = 1/(\mu - \lambda)$, meskipun distribusi $B$ jauh lebih miring kanan dibanding $W$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 12$/jam dan $\mu = 16$/jam ($\rho = 0,75$), $E[I] = 5$ menit, $E[B] = 1/4$ jam = 15 menit, dan panjang satu siklus penuh $E[C] = 20$ menit. Cek proporsi sibuk: $15/20 = 0,75 = \rho$. Latihan: Hitung $E[B]$ dan $E[C]$ saat $\lambda = 15$/jam dan $\mu = 16$/jam.</p>
  <h4>Batas Cakupan</h4><p>Penurunan PDF eksak $B$ menggunakan fungsi Bessel modifikasi $I_1$ tidak diwajibkan pada tingkat ini.</p>
  <h4>Keterkaitan</h4><p>Mendasari analisis kelelahan pelayan tunggal di subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menyangka $B$ berdistribusi eksponensial seperti $W$ hanya karena rata-ratanya sama.</p>
  </details>
  <details>
  <summary><h3>C. Variansi dan ekor panjang periode sibuk B</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $Var(B)$ untuk menunjukkan bahwa satu periode sibuk dapat membentang sangat lama saat $\rho$ tinggi. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung $Var(B)$ untuk menunjukkan bahwa satu periode sibuk dapat membentang sangat lama saat $\rho$ tinggi. [S1]</p>
  <h4>Poin bahasan</h4><p>Momen kedua $E[B^2] = 2 / [\mu^2 (1 - \rho)^3]$. Rumus variansi $Var(B)$. Simpangan baku $\sigma_B$ terhadap $E[B]$. Rasio $CV(B) = \sqrt{(1 + \rho)/(1 - \rho)}$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Var(B) = \frac{1 + \rho}{\mu^2 (1 - \rho)^3}$, sehingga $CV(B) = \sqrt{\frac{1 + \rho}{1 - \rho}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan penyebut $(1 - \rho)^3$: variansi periode sibuk meledak jauh lebih cepat daripada $L$ maupun $W$!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 12$/jam, $\mu = 16$/jam ($\rho = 0,75$), $E[B] = 15$ menit, sedangkan $Var(B) = 1,75 / (256 \times 0,015625) = 1,75/4 = 0,4375\,\text{jam}^2$, sehingga $\sigma_B = 0,6614$ jam = 39,7 menit ($CV(B) = 2,65$). Latihan: Hitung $CV(B)$ saat $\rho = 0,90$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan jeda istirahat terjadwal (server vacation).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa operator loket sering merasa kewalahan tanpa henti pada beban sedang-tinggi.</p>
  <h4>Kesalahan umum</h4><p>Mengira $\sigma_B = E[B]$ seperti pada distribusi eksponensial.</p>
  </details>
  <details>
  <summary><h3>D. Jumlah pelanggan terlayani dalam satu periode sibuk E[M]</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata berapa banyak pelanggan $M$ yang terlayani dalam satu periode sibuk tunggal. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata berapa banyak pelanggan $M$ yang terlayani dalam satu periode sibuk tunggal. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi $M$ (jumlah layanan beruntun hingga server kembali kosong). Bukti cepat $E[M] = E[B] \cdot \mu = 1/(1 - \rho)$. Variansi jumlah pelanggan $Var(M)$. Perbandingan $\rho = 0,50$ vs. $\rho = 0,90$.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[M] = \frac{1}{1 - \rho}$; $Var(M) = \frac{\rho(1 + \rho)}{(1 - \rho)^3}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalikan $E[B]$ dengan $\mu$ untuk memperoleh rata-rata pelanggan per gelombang sibuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,75$, rata-rata $E[M] = 1/0,25 = 4$ pelanggan dilayani dalam satu gelombang sebelum loket kembali kosong. Pada $\rho = 0,90$, angkanya melonjak menjadi $10$ pelanggan. Latihan: Hitung $E[M]$ saat $\rho = 0,80$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk satu server tanpa interupsi.</p>
  <h4>Keterkaitan</h4><p>Bermanfaat untuk perencanaan rotasi tugas operator tunggal.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $E[M]$ sebagai $\lambda E[B]$ (yang hanya memberi $\rho/(1-\rho)$ karena lupa menghitung pelanggan pertama yang memulai periode sibuk).</p>
  </details>
  <details>
  <summary><h3>E. Frekuensi sistem kembali kosong per jam</h3></summary>
  <p><strong>Catatan:</strong> Menghitung berapa kali dalam sejam sistem mulai dari kosong dan kembali menjadi kosong. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung berapa kali dalam sejam sistem mulai dari kosong dan kembali menjadi kosong. [S1]</p>
  <h4>Poin bahasan</h4><p>Definisi laju siklus $\nu_C = 1 / E[C]$. Rumus ringkas $\nu_C = \lambda(1 - \rho)$. Nilai maksimum $\nu_C$ tepat di $\rho = 0,50$. Interpretasi beban rendah vs. beban tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>$\nu_C = \frac{1}{E[C]} = \lambda(1 - \rho) = \mu \rho(1 - \rho)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan fungsi kuadrat $\rho(1 - \rho)$: frekuensi transisi kosong-sibuk tertinggi terjadi saat $\rho = 0,50$, bukan saat sistem sangat ramai atau sepi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\mu = 16$/jam, pada $\rho = 0,50$ ($\lambda = 8$/jam), loket memasuki keadaan kosong sebanyak $8(0,5) = 4$ kali/jam. Pada $\rho = 0,90$ ($\lambda = 14,4$/jam), hanya $14,4(0,1) = 1,44$ kali/jam karena sekali sibuk bertahan sangat lama. Latihan: Hitung $\nu_C$ untuk $\lambda = 12$/jam dan $\mu = 16$/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung waktu setup ulang ketika server berpindah dari idle ke sibuk.</p>
  <h4>Keterkaitan</h4><p>Membantu menilai kerugian biaya warm-up mesin yang sering berhenti-mulai.</p>
  <h4>Kesalahan umum</h4><p>Mengira semakin sering server menganggur berarti frekuensi start-stop selalu makin besar.</p>
  </details>
  <details>
  <summary><h3>F. Penerapan periode sibuk pada penjadwalan jeda operator</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan metrik $E[I]$, $E[B]$, dan $\sigma_B$ untuk mengevaluasi kelayakan jeda kerja alamiah bagi staf loket tunggal. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan metrik $E[I]$, $E[B]$, dan $\sigma_B$ untuk mengevaluasi kelayakan jeda kerja alamiah bagi staf loket tunggal. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perbandingan jeda alamiah $E[I]$ terhadap standar ergonomi. Risiko kelelahan akibat ekor $B$ panjang. Kebutuhan mekanisme pergantian shift sementara (relief). Keterkaitan dengan keputusan menambah server (Buku 31).</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang praktis ergonomi: bila $\rho \ge 0,80$ (sehingga $\sigma_B \ge 2,8 E[B]$), jeda alamiah tidak dapat diandalkan dan wajib ada jadwal istirahat eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tiga angka sekaligus ($E[I], E[B], \sigma_B$) sebelum membiarkan satu staf menjaga loket tanpa pengganti.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 16$/jam dan $\mu = 20$/jam ($\rho = 0,80$), jeda rata-rata hanya $E[I] = 3,75$ menit sementara satu gelombang sibuk rata-rata $E[B] = 15$ menit dengan simpangan baku $\sigma_B = 45$ menit. Latihan: Tentukan berapa kali dalam shift 8 jam sistem diharapkan kembali kosong.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan aspek regulasi ketenagakerjaan spesifik suatu negara.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan studi kasus loket layanan publik Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim pekerja punya waktu istirahat 20% shift secara merata setiap jam tanpa mempertimbangkan pengelompokan periode sibuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Output Process, Teorema Burke, dan Jaringan Seri M/M/1</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan teorema Burke untuk proses keluaran M/M/1 dan aplikasinya pada sistem dua stasiun seri (tandem).</p>
  <details>
  <summary><h3>A. Teorema Burke: keluaran M/M/1 tetap Poisson berlaju lambda</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara intuitif mengapa selang antar-keberangkatan dari sistem $M/M/1$ tunak tetap berdistribusi eksponensial berlaju $\lambda$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara intuitif mengapa selang antar-keberangkatan dari sistem $M/M/1$ tunak tetap berdistribusi eksponensial berlaju $\lambda$. [S1]</p>
  <h4>Poin bahasan</h4><p>Pernyataan teorema Burke (1956). Kondisi batas: kedatangan Poisson, layanan eksponensial, tunak ($\rho \lt 1$). Mengapa laju keluaran adalah $\lambda$ (bukan $\mu$). Independensi proses keluaran masa lalu terhadap keadaan sistem saat ini.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $M/M/1$ stasioner dengan $\lambda \lt \mu$, proses keberangkatan $D(t)$ adalah proses Poisson homogen dengan laju $\lambda_D = \lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ingat bahwa dalam keadaan tunak, setiap pelanggan yang masuk pasti keluar sehingga laju keluaran jangka panjang sama dengan $\lambda$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket pendaftaran menerima $\lambda = 15$ pasien/jam dan melayani $\mu = 20$ pasien/jam. Keluaran pasien menuju meja dokter tetap membentuk proses Poisson dengan laju tepat $15$ pasien/jam (bukan 20). Latihan: Jelaskan apakah keluaran tetap Poisson ketika $\lambda = 25$/jam dan $\mu = 20$/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bagi sistem $M/M/1/K$ berkapasitas terbatas (ada blocking) maupun $M/D/1$.</p>
  <h4>Keterkaitan</h4><p>Menjadi kunci dekomposisi antrean seri di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira keluaran server berlaju $\mu$ sehingga memberi beban kedatangan terlalu besar ke stasiun berikutnya.</p>
  </details>
  <details>
  <summary><h3>B. Dua stasiun M/M/1 seri (tandem) tanpa batas penyangga</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dua stasiun kerja $M/M/1$ berurutan menggunakan teorema Burke dan teorema Jackson sederhana. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dua stasiun kerja $M/M/1$ berurutan menggunakan teorema Burke dan teorema Jackson sederhana. [S1]</p>
  <h4>Poin bahasan</h4><p>Independensi keadaan stasioner $(N_1, N_2)$. Peluang gabungan $P(n_1, n_2) = (1-\rho_1)\rho_1^{n_1} (1-\rho_2)\rho_2^{n_2}$. Jumlah pelanggan total $L_{\text{tot}} = L_1 + L_2$. Waktu total sistem $W_{\text{tot}} = W_1 + W_2$.</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat stabilitas: $\lambda \lt \min(\mu_1, \mu_2)$. $L_{\text{tot}} = \frac{\rho_1}{1 - \rho_1} + \frac{\rho_2}{1 - \rho_2}$ dan $W_{\text{tot}} = \frac{1}{\mu_1 - \lambda} + \frac{1}{\mu_2 - \lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kinerja tiap stasiun secara terpisah menggunakan laju $\lambda$ yang sama, lalu jumlahkan $L$ dan $W$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pasien tiba $\lambda = 12$/jam menuju pendaftaran ($\mu_1 = 16$/jam, $\rho_1 = 0,75$) lalu pemeriksaan ($\mu_2 = 15$/jam, $\rho_2 = 0,80$). Diperoleh $L_1 = 3$, $L_2 = 4$ ($L_{\text{tot}} = 7$ orang) dan $W_1 = 15$ menit, $W_2 = 20$ menit ($W_{\text{tot}} = 35$ menit). Latihan: Hitung peluang kedua stasiun kosong bersamaan ($n_1=0, n_2=0$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika ruang tunggu di antara stasiun 1 dan 2 tak terbatas.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan modular model $M/M/1$ tanpa harus membangun rantai Markov 2D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan beban stasiun kedua dengan $\mu_1$ alih-alih $\lambda$.</p>
  </details>
  <details>
  <summary><h3>C. Identifikasi bottleneck pada rangkaian M/M/1 seri</h3></summary>
  <p><strong>Catatan:</strong> Menentukan stasiun paling lambat (bottleneck) dan membandingkan dampak peningkatan kapasitas di bottleneck vs. non-bottleneck. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan stasiun paling lambat (bottleneck) dan membandingkan dampak peningkatan kapasitas di bottleneck vs. non-bottleneck. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Definisi bottleneck: stasiun dengan $\mu_i$ terkecil ($\rho_i$ terbesar). Kontribusi dominan bottleneck terhadap $W_{\text{tot}}$. Dampak menambah $+\Delta\mu$ di bottleneck vs. stasiun cepat. Strategi penyeimbangan lini.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengurangan waktu terbesar per unit tambahan kapasitas $\Delta\mu$ selalu diperoleh di stasiun dengan $(\mu_i - \lambda)$ terkecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutkan stasiun berdasarkan selisih kapasitas $(\mu_i - \lambda)$ dari yang terkecil ke terbesar; alokasikan investasi pertama di urutan paling atas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Melanjutkan subbab B ($\lambda = 12, \mu_1 = 16, \mu_2 = 15, W_{\text{tot}} = 35$ menit), jika $\Delta\mu = 2$/jam ditambahkan ke stasiun 1 ($\mu_1=18$), $W_{\text{tot}}$ turun menjadi $10 + 20 = 30$ menit (hemat 5 menit). Jika ditambahkan ke bottleneck stasiun 2 ($\mu_2=17$), $W_{\text{tot}}$ turun menjadi $15 + 12 = 27$ menit (hemat 8 menit). Latihan: Hitung penghematan jika kedua stasiun dinaikkan $+2$/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan biaya per unit peningkatan kapasitas yang berbeda antar-stasiun.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam audit alur layanan pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan kecepatan stasiun depan padahal hanya menumpuk antrean di depan bottleneck.</p>
  </details>
  <details>
  <summary><h3>D. Efek penggabungan vs. pemisahan tugas (seri vs. satu tahap)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan satu stasiun terpadu $M/M/1$ dengan dua stasiun spesialis seri pada total waktu kerja rata-rata yang sama. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan satu stasiun terpadu $M/M/1$ dengan dua stasiun spesialis seri pada total waktu kerja rata-rata yang sama. [S1]</p>
  <h4>Poin bahasan</h4><p>Total waktu kerja $E[S_{\text{tot}}] = E[S_1] + E[S_2]$. Satu stasiun terpadu memiliki $\mu_{\text{gab}} = 1 / E[S_{\text{tot}}]$. Penghematan waktu tunggu dari penggabungan. Perbandingan dengan keuntungan spesialisasi kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua tahap sama rata $\mu_1 = \mu_2 = 2\mu$: seri memberi $W_{\text{seri}} = 2/(2\mu - \lambda)$, sedangkan satu server tunggal berlaju $\mu$ memberi $W_{\text{satu}} = 1/(\mu - \lambda)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kedua rumus secara aljabar: pada laju kerja total yang sama, dua tahap spesialis sebenarnya memiliki total waktu tunggu lebih kecil bila layanan masing-masing dapat diselesaikan setengah waktu!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\lambda = 8$/jam, satu loket terpadu ($\mu = 10$/jam, $E[S] = 6$ menit) memberi $W = 1/(10 - 8) = 30$ menit. Jika dipecah menjadi dua tahap seri identik masing-masing 3 menit ($\mu_1 = \mu_2 = 20$/jam), masing-masing memberi $W_i = 1/(20 - 8) = 5$ menit, sehingga $W_{\text{seri}} = 10$ menit (hemat 66,7%!). Latihan: Jelaskan asumsi kritis variabilitas yang membuat efek ini muncul.</p>
  <h4>Batas Cakupan</h4><p>Pada kenyataannya pemisahan tahap sering menambah waktu pindah (hand-off) dan memperbesar variansi $C_s$ menjadi mendekati eksponensial atau lebih kecil.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain proses kerja dengan rumus $M/M/1$.</p>
  <h4>Kesalahan umum</h4><p>Melupakan waktu perpindahan antar-meja saat membandingkan desain seri dan terpadu.</p>
  </details>
  <details>
  <summary><h3>E. Pemisahan aliran (probabilistic splitting) dan penggabungan Poisson</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat penipisan (thinning) dan penjumlahan (superposition) proses Poisson pada jaringan $M/M/1$ bercabang. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sifat penipisan (thinning) dan penjumlahan (superposition) proses Poisson pada jaringan $M/M/1$ bercabang. [S1]</p>
  <h4>Poin bahasan</h4><p>Penipisan aliran dengan peluang $p_i$. Laju cabang $\lambda_i = p_i \lambda$. Penjumlahan aliran independen $\lambda = \sum \lambda_i$. Kasus dua loket paralel terpisah vs. bercabang.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika aliran Poisson $\lambda$ dipecah secara acak independen dengan peluang $p$ dan $1 - p$, tiap cabang menjadi $M/M/1$ independen berlaju $p\lambda$ dan $(1-p)\lambda$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi syarat stabilitas di setiap cabang ($p_i \lambda \lt \mu_i$) sebelum menghitung $L_i$ dan $W_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Aliran $\lambda = 20$/jam dibagi 60% ke loket A ($\lambda_A = 12, \mu_A = 15$) dan 40% ke loket B ($\lambda_B = 8, \mu_B = 12$). Diperoleh $W_A = 20$ menit, $W_B = 15$ menit, dan rata-rata waktu tunggu tertimbang sistem adalah $0,6(20) + 0,4(15) = 18$ menit. Latihan: Cari proporsi pembagian $p^*$ optimal agar $W_A = W_B$.</p>
  <h4>Batas Cakupan</h4><p>Berbeda dengan satu antrean terpusat $M/M/2$ (yang dibahas lengkap di Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menjadi batu loncatan sebelum perbandingan pooling di Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika biasa $(W_A + W_B)/2$ alih-alih rata-rata tertimbang $\sum p_i W_i$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Perbandingan Kritis: M/M/1 vs. c x M/M/1 Terpisah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas strategi penggabungan server paralel secara terbatas sebagai jembatan konseptual ke Buku 31 tanpa menurunkan rumus Erlang-C.</p>
  <details>
  <summary><h3>A. Konfigurasi c loket terpisah (c x M/M/1) vs. satu server cepat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan satu server berlaju $c\mu$ terhadap $c$ server terpisah masing-masing berlaju $\mu$ dan menerima $\lambda/c$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan satu server berlaju $c\mu$ terhadap $c$ server terpisah masing-masing berlaju $\mu$ dan menerima $\lambda/c$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Konfigurasi A: satu $M/M/1$ dengan $(\lambda, c\mu)$. Konfigurasi B: $c$ buah $M/M/1$ terpisah dengan $(\lambda/c, \mu)$. Rasio waktu tunggu $W_B / W_A = c$. Rasio jumlah pelanggan $L_B / L_A = c$.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada utilisasi $\rho = \lambda / (c\mu)$ yang sama: $W(c \times M/M/1) = c \cdot W(M/M/1_{\text{cepat}})$ dan $L_{\text{tot}}(c \times M/M/1) = c \cdot L(M/M/1_{\text{cepat}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan faktor $c$ ini untuk menjelaskan efisiensi skala server berkecepatan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $\lambda = 24$/jam, 3 loket terpisah masing-masing $\lambda_i = 8$/jam, $\mu = 10$/jam ($\rho = 0,80$) memberi $W = 1/(10 - 8) = 30$ menit dan $L_{\text{tot}} = 3 \times 4 = 12$ orang. Satu server supercepat $\mu = 30$/jam ($\rho = 0,80$) memberi $W = 1/(30 - 24) = 10$ menit dan $L = 4$ orang (3 kali lebih cepat!). Latihan: Hitung perbandingan untuk $c = 4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kinerja $M/M/c$ gabungan penuh (itu milik Blueprint Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menjadi argumen kuantitatif utama untuk otomatisasi atau konsolidasi kapasitas.</p>
  <h4>Kesalahan umum</h4><p>Mengira 3 server berlaju 10/jam memiliki waktu tunggu sama dengan 1 server berlaju 30/jam.</p>
  </details>
  <details>
  <summary><h3>B. Dampak ketidakseimbangan beban antar-loket terpisah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pembagian aliran yang tidak merata ($p_1 \ne p_2$) memperburuk waktu tunggu rata-rata secara tajam. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana pembagian aliran yang tidak merata ($p_1 \ne p_2$) memperburuk waktu tunggu rata-rata secara tajam. [S1]</p>
  <h4>Poin bahasan</h4><p>Perbandingan pembagian 50/50 vs. 60/40 vs. 70/30. Sifat konveks $W(\lambda)$. Ketidaksetaraan Jensen pada waktu tunggu. Implikasi manajemen arus pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rata-rata waktu tunggu tertimbang $W_{\text{tot}}(p) = \frac{p}{\mu - p\lambda} + \frac{1 - p}{\mu - (1-p)\lambda}$ selalu minimum di $p = 0,5$ untuk dua server identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi beban aktual per kasir; jika ada perbedaan $\gt 10\%$ antar-loket identik, penyeimbangan beban manual dapat langsung memangkas antrean tanpa biaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 16$/jam dan dua loket masing-masing $\mu = 10$/jam: pembagian 50/50 memberi $W_{\text{tot}} = 30$ menit. Pembagian 60/40 ($\lambda_1 = 9,6, \lambda_2 = 6,4$) memberi $W_{\text{tot}} = 0,6(150) + 0,4(16,67) = 90 + 6,67 = 96,67$ menit (lebih dari 3 kali lipat!). Latihan: Hitung $W_{\text{tot}}$ jika pembagian menjadi 55/45.</p>
  <h4>Batas Cakupan</h4><p>Hanya untuk dua loket independen tanpa perpindahan jalur (jockeying).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan motivasi ekonomi penggabungan antrean (pooling) di Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Memantau rata-rata utilisasi gabungan semua loket sehingga menyembunyikan satu loket yang hampir jenuh.</p>
  </details>
  <details>
  <summary><h3>C. Dampak keandalan: satu server cepat vs. dua server paralel</h3></summary>
  <p><strong>Catatan:</strong> Menimbang keunggulan kecepatan satu server $c\mu$ terhadap risiko lumpuh total saat terjadi gangguan. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menimbang keunggulan kecepatan satu server $c\mu$ terhadap risiko lumpuh total saat terjadi gangguan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Konsep titik kegagalan tunggal (SPOF). Ketersediaan sistem saat salah satu unit rusak. Penerapan redundansi aktif. Kriteria risiko di fasilitas layanan kritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika tiap unit memiliki probabilitas tersedia $a$, maka 1 server tersedia dengan peluang $a$, sedangkan 2 server terpisah menyediakan minimal setengah kapasitas dengan peluang $1 - (1 - a)^2 = 2a - a^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan analisis risiko gangguan di samping perhitungan $W$ sebelum merekomendasikan konsolidasi ke satu mesin tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika ketersediaan satu mesin $a = 0,95$ (5% downtime), 1 mesin cepat lumpuh total 5% waktu. Dua mesin terpisah mengalami lumpuh total kedua-duanya hanya $0,05^2 = 0,0025$ (0,25% waktu). Latihan: Hitung peluang minimal 1 mesin tersedia bila $a = 0,90$ dan $c = 3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan rantai Markov perbaikan mesin (machine repairman).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pertimbangan strategis Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Hanya membandingkan waktu tunggu rata-rata saat semua mesin dalam kondisi sehat 100%.</p>
  </details>
  <details>
  <summary><h3>D. Batas analisis Buku 30 dan transisi ke M/M/c (Buku 31)</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan jelas kapan model $M/M/1$ dan $c \times M/M/1$ sudah memadai serta kapan wajib membuka Buku 31. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyajikan panduan jelas kapan model $M/M/1$ dan $c \times M/M/1$ sudah memadai serta kapan wajib membuka Buku 31. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Indikator kebutuhan multi-pelayan bersama ($M/M/c$). Konsep pooling antrean satu baris ular. Mengapa $c \times M/M/1$ dapat menjadi batas atas kasar bagi $M/M/c$. Peta lanjutan ke Erlang-C.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum berlaku urutan: $W(M/M/1_{\text{cepat}}) \lt W(M/M/c) \le W(c \times M/M/1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kedua model Buku 30 sebagai batas bawah dan batas atas cepat sebelum menghitung Erlang-C eksak di Buku 31.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 24, \mu = 10, c = 3$ ($\rho = 0,80$), waktu tunggu eksak $M/M/3$ pasti terjepit di antara $W(M/M/1_{\text{cepat}}) = 10$ menit dan $W(3 \times M/M/1) = 30$ menit. Latihan: Tentukan rentang batas $W$ untuk $\lambda = 16, \mu = 10, c = 2$.</p>
  <h4>Batas Cakupan</h4><p>Nilai eksak $M/M/c$ dan rumus Erlang-C sepenuhnya berada di Blueprint Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menjaga disiplin batas cakupan antara Buku 30 dan Buku 31.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai tengah aritmetika $(10 + 30)/2$ seolah-olah rumus eksak $M/M/3$.</p>
  </details>
  <details>
  <summary><h3>E. Studi mini: satu kasir ekspres vs. reguler (konsep pemisahan)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi akibat memisahkan pelanggan bertransaksi cepat ke satu loket $M/M/1$ khusus. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi akibat memisahkan pelanggan bertransaksi cepat ke satu loket $M/M/1$ khusus. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Pengaruh variabilitas waktu layanan campuran. Pengurangan $C_s$ di masing-masing jalur. Risiko ketidakseimbangan saat aliran cepat/lambat bergeser. Evaluasi awal berbasis $M/M/1$.</p>
  <h4>Definisi &amp; notasi</h4><p>Total pelanggan yang ditangani tetap $\lambda = \lambda_{\text{cepat}} + \lambda_{\text{lambat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan estimasi $W_{\text{tot}}$ terpisah terhadap satu jalur gabungan menggunakan faktor koreksi $(1 + C_s^2)/2$ dari Bab 1D.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jalur cepat memiliki $\lambda_1 = 20$/jam, $\mu_1 = 30$/jam ($W_1 = 6$ menit); jalur lambat $\lambda_2 = 5$/jam, $\mu_2 = 8$/jam ($W_2 = 20$ menit). Rata-rata tertimbang adalah $(20 \times 6 + 5 \times 20)/25 = 8,8$ menit. Latihan: Evaluasi jika 2 pelanggan lambat berpindah ke jalur cepat tanpa mengubah $\mu_1$.</p>
  <h4>Batas Cakupan</h4><p>Analisis prioritas non-preemptif penuh dibahas dalam literatur lanjutan di luar cakupan inti Buku 30.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pemisahan aliran Bab 12E dengan keputusan operasional ritel.</p>
  <h4>Kesalahan umum</h4><p>Membuka jalur ekspres tanpa memantau apakah pelanggan lambat ikut menyusup dan merusak laju $\mu_1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perencanaan Ruang Tunggu dan Risiko Overflow</h2></summary>
<p><strong>Catatan:</strong> Bab ini memanfaatkan distribusi geometrik $P_n$ untuk menentukan ukuran ruang tunggu fisik, buffer memori, dan risiko penolakan pada sistem nyata.</p>
  <details>
  <summary><h3>A. Menentukan kapasitas kursi tunggu K_q untuk batas risiko overflow</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jumlah kursi tunggu $K_q$ agar peluang ruang tunggu penuh $P(N > K_q + 1)$ tidak melampaui ambang $\alpha$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jumlah kursi tunggu $K_q$ agar peluang ruang tunggu penuh $P(N > K_q + 1)$ tidak melampaui ambang $\alpha$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Relasi $K = K_q + 1$ untuk satu pelayan. Rumus $P(N > K) = \rho^{K+1}$. Penyelesaian logaritmik untuk $K_q$. Evaluasi risiko $\alpha = 5\%$ dan $\alpha = 1\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>$P(N > K) = \rho^{K+1} \le \alpha \implies K = \lceil \ln(\alpha) / \ln(\rho) \rceil - 1$, lalu $K_q = \max(0, K - 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan lupa mengurangkan 1 pelanggan yang sedang dilayani saat mengubah $K$ total menjadi jumlah kursi tunggu $K_q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\rho = 0,80$ dan pengelola menghendaki risiko overflow $\alpha \le 0,05$, maka $\ln(0,05)/\ln(0,80) = 13,43 \implies K = 14 - 1 = 13$, sehingga dibutuhkan $K_q = 12$ kursi tunggu. Latihan: Hitung $K_q$ jika $\alpha$ diperketat menjadi $0,01$.</p>
  <h4>Batas Cakupan</h4><p>Ini adalah pendekatan overflow tak terbatas; untuk sistem yang benar-benar menolak pelanggan saat penuh ($M/M/1/K$), gunakan Buku 32.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus ekor Bab 3B ke perencanaan fisik.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $K = 13$ lalu menyediakan 13 kursi tunggu plus 1 ruang dilayani (berlebih 1) atau menyediakan $K_q = L_q$.</p>
  </details>
  <details>
  <summary><h3>B. Ukuran buffer paket data di router tunggal</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan konsep overflow $M/M/1$ pada perancangan awal kapasitas antrean memori (buffer) perangkat jaringan. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan konsep overflow $M/M/1$ pada perancangan awal kapasitas antrean memori (buffer) perangkat jaringan. [S1]</p>
  <h4>Poin bahasan</h4><p>Konversi ukuran paket dan bandwidth ke laju paket/detik $\mu$. Target peluang packet loss $\alpha = 10^{-3}$ atau $10^{-6}$. Pertumbuhan logaritmik buffer terhadap $\alpha$. Kepekaan buffer terhadap $\rho$.</p>
  <h4>Definisi &amp; notasi</h4><p>$K = \lceil \ln(\alpha) / \ln(\rho) \rceil - 1$ paket.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan $\lambda$ (paket/detik) dan $\mu$ (bandwidth/ukuran paket rata-rata) memakai basis bit/detik yang konsisten.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Link memiliki $\rho = 0,70$ dan target loss $\alpha = 10^{-3}$ ($0,001$). Diperoleh $\ln(0,001)/\ln(0,70) = (-6,9078)/(-0,3567) = 19,37$, sehingga $K = 20 - 1 = 19$ slot paket (buffer $K_q = 18$ paket). Latihan: Hitung $K$ jika $\rho$ naik ke $0,90$ pada target $\alpha$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Model lalu lintas internet nyata bersifat self-similar/bursty sehingga buffer $M/M/1$ hanya menjadi batas bawah optimis.</p>
  <h4>Keterkaitan</h4><p>Memberikan contoh lintas disiplin TI bagi pemodelan antrean.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rata-rata $L$ sebagai ukuran buffer sehingga menyebabkan packet loss di atas 30%.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan biaya ruang tunggu vs. kapasitas layanan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pilihan antara memperbesar ruang tunggu $K_q$ dan mempercepat server $\mu$ untuk menurunkan keluhan. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pilihan antara memperbesar ruang tunggu $K_q$ dan mempercepat server $\mu$ untuk menurunkan keluhan. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Menambah kursi tidak menurunkan waktu tunggu $W_q$. Dampak mempercepat $\mu$ terhadap $K_q$ yang dibutuhkan. Keterbatasan lahan fisik. Analisis perbandingan numerik.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\rho$ diturunkan dari $\rho_1$ ke $\rho_2$, rasio kebutuhan ruang tunggu berubah sebanding dengan $\ln(\rho_1) / \ln(\rho_2)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan biaya sewa/renovasi ruang tunggu ekstra terhadap biaya penambahan kapasitas layanan $\mu$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $\alpha = 0,05$, pada $\rho = 0,90$ dibutuhkan $K = 28$ ($K_q = 27$ kursi); jika kecepatan server dinaikkan 12,5% sehingga $\rho = 0,80$, kebutuhan kursi turun menjadi $K_q = 12$ kursi (hemat 15 kursi!). Latihan: Hitung penghematan kursi jika $\rho$ turun dari $0,80$ ke $0,60$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan nilai estetika ruang tunggu bagi pelanggan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan perencanaan ruang dengan optimasi biaya Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Terus menambah kursi tunggu sebagai solusi utama padahal akar masalahnya adalah $\rho$ yang mendekati 1.</p>
  </details>
  <details>
  <summary><h3>D. Beda overflow M/M/1 vs. blocking M/M/1/K</h3></summary>
  <p><strong>Catatan:</strong> Memahami secara konseptual perbedaan antara peluang ekor $P(N > K)$ pada $M/M/1$ dan peluang blokir eksak $P_K$ pada $M/M/1/K$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami secara konseptual perbedaan antara peluang ekor $P(N > K)$ pada $M/M/1$ dan peluang blokir eksak $P_K$ pada $M/M/1/K$. [S1]</p>
  <h4>Poin bahasan</h4><p>Pada $M/M/1$, pelanggan ke-$(K+1)$ tetap masuk dan dilayani. Pada $M/M/1/K$, pelanggan ke-$(K+1)$ ditolak sehingga beban efektif turun. Pertidaksamaan $P_K(M/M/1/K) \le P(N \ge K)(M/M/1)$. Penggunaan $P(N > K)$ sebagai batas atas konservatif.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena sistem berbatas menolak sebagian kedatangan, laju efektifnya $\lambda_{\text{ef}} = \lambda(1 - P_K) \lt \lambda$, sehingga antreannya lebih pendek dari $M/M/1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan $P(N > K)$ sebagai pemeriksaan cepat konservatif; lanjutkan ke Blueprint Buku 32 bila $P(N > K) > 5\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\rho = 0,80$ dan $K = 5$, peluang overflow $M/M/1$ adalah $0,80^6 = 0,2621$ (26,21%). Angka ini cukup tinggi sehingga pendekatan $M/M/1$ tidak lagi akurat dan wajib memakai $M/M/1/5$ (Buku 32). Latihan: Tentukan nilai $K$ minimum agar galat pendekatan overflow di bawah 5%.</p>
  <h4>Batas Cakupan</h4><p>Rumus eksak $P_K$ untuk $M/M/1/K$ dibahas penuh pada Blueprint Buku 32.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas cakupan Buku 30 terhadap Buku 32.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $P(N > K)$ sebagai tingkat penolakan pelanggan eksak untuk desain kapasitas kecil.</p>
  </details>
  <details>
  <summary><h3>E. Rasio panjang fisik ruang tunggu dan keamanan jalur evakuasi</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi jumlah kursi/orang $K_q$ menjadi luas lantai atau panjang antrean meter dengan mempertimbangkan standar aksesibilitas. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi jumlah kursi/orang $K_q$ menjadi luas lantai atau panjang antrean meter dengan mempertimbangkan standar aksesibilitas. [S2]</p>
  <h4>Poin bahasan</h4><p>Luas per orang duduk vs. berdiri. Ruang sirkulasi dan jalur akses. Kasus kendaraan (meter per mobil/truk). Pemeriksaan batas fisik lokasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang jalur minimum: $D_{\min} = K_q \cdot d_{\text{unit}}$, luas lantai $A_{\min} = K_q \cdot a_{\text{kursi}} + A_{\text{sirkulasi}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sisakan margin 20-30% untuk jalur sirkulasi dan kebutuhan aksesibilitas sebelum mengunci denah ruang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan kebutuhan $K_q = 12$ kursi, bila tiap kursi membutuhkan $1,5\,\text{m}^2$ termasuk ruang kaki dan ditambah sirkulasi 25%, luas minimum ruang tunggu adalah $12 \times 1,5 \times 1,25 = 22,5\,\text{m}^2$. Latihan: Hitung panjang antrean jalan yang diperlukan untuk $K_q = 8$ truk dengan jarak aman 15 m/truk.</p>
  <h4>Batas Cakupan</h4><p>Standar keselamatan bangunan rinci mengacu pada peraturan setempat di luar cakupan buku matematika ini.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan data kapasitas fisik bagi studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung luas ruang tunggu hanya dari dimensi kursi tanpa menyisakan koridor bergerak.</p>
  </details>
  <details>
  <summary><h3>F. Audit cepat risiko overflow pada dokumen operasional</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist empat langkah untuk memverifikasi kelayakan ukuran ruang tunggu dari laporan antrean. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist empat langkah untuk memverifikasi kelayakan ukuran ruang tunggu dari laporan antrean. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Verifikasi satuan dan parameter $\rho$. Verifikasi target risiko $\alpha$ tertulis eksplisit. Periksa perbedaan $K$ total vs. $K_q$ kursi. Periksa apakah sistem menolak atau meluap ke koridor.</p>
  <h4>Definisi &amp; notasi</h4><p>Empat cek: (1) $\rho \lt 1$, (2) $\alpha$ jelas, (3) $K_q = K - 1$, (4) tandai perlu Buku 32 bila $\alpha > 0,05$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan checklist pada setiap rekomendasi penambahan kursi atau buffer jaringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah proposal menyarankan 5 kursi untuk loket dengan $\rho = 0,85$. Cek cepat memberi $P(N > 6) = 0,85^7 = 0,3206$ (32,1% waktu meluap!), sehingga proposal wajib ditolak atau kapasitas diperbaiki. Latihan: Nilai apakah 15 kursi cukup untuk $\rho = 0,85$ dengan target $\alpha = 0,05$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan perilaku balking psikologis.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan perencanaan ruang fisik sebelum beralih ke estimasi parameter Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menerima rekomendasi ruang tunggu tanpa mencantumkan berapa persen waktu ruang tersebut diperbolehkan penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Estimasi Parameter dan Uji Validitas Model M/M/1</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur menaksir $\lambda$, $\mu$, dan $\rho$ dari data lapangan serta memverifikasi apakah asumsi M/M/1 benar-benar terpenuhi.</p>
  <details>
  <summary><h3>A. Penaksir maksimum likelihood (MLE) untuk lambda dan mu</h3></summary>
  <p><strong>Catatan:</strong> Menghitung taksiran terbaik $\hat{\lambda}$ dan $\hat{\mu}$ beserta selang kepercayaannya dari data selang antar-kedatangan dan waktu layanan. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung taksiran terbaik $\hat{\lambda}$ dan $\hat{\mu}$ beserta selang kepercayaannya dari data selang antar-kedatangan dan waktu layanan. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>MLE $\hat{\lambda} = 1 / \bar{T}_a$ (total kedatangan / waktu pengamatan). MLE $\hat{\mu} = 1 / \bar{S}$ (total layanan / waktu sibuk server). Pentingnya memisahkan waktu sibuk dari total waktu pengamatan untuk $\hat{\mu}$. Selang kepercayaan 95% berbasis distribusi chi-kuadrat.</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{\lambda} = \frac{n_a}{T_{\text{obs}}}$, $\hat{\mu} = \frac{n_s}{T_{\text{sibuk}}}$, dan $\hat{\rho} = \frac{\hat{\lambda}}{\hat{\mu}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan membagi jumlah pelanggan terlayani dengan total jam buka toko untuk menaksir $\mu$  -  gunakan hanya total durasi server benar-benar melayani!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama 4 jam buka ($T_{\text{obs}} = 4$), datang 48 pelanggan ($\hat{\lambda} = 12$/jam) dan server sibuk selama 3 jam ($T_{\text{sibuk}} = 3$), maka $\hat{\mu} = 48/3 = 16$/jam dan $\hat{\rho} = 0,75$. Jika keliru memakai $T_{\text{obs}} = 4$, diperoleh $\hat{\mu} = 12$ dan $\hat{\rho} = 1,00$! Latihan: Hitung $\hat{\mu}$ jika 60 pelanggan dilayani dalam 2,5 jam waktu sibuk.</p>
  <h4>Batas Cakupan</h4><p>Asumsi pengamatan mencakup satu blok homogen stasioner.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pengumpulan data empiris Buku 29 Bab 13 ke model $M/M/1$.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $\hat{\mu}$ menggunakan total jam operasi bukan total waktu sibuk server.</p>
  </details>
  <details>
  <summary><h3>B. Ketidakpastian estimasi rho-topi dan propagasinya ke L dan W</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana selang kepercayaan kecil pada $\hat{\rho}$ dapat menghasilkan rentang sangat lebar pada $L$ dan $W$. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menunjukkan bagaimana selang kepercayaan kecil pada $\hat{\rho}$ dapat menghasilkan rentang sangat lebar pada $L$ dan $W$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Selang kepercayaan untuk $\rho$ menggunakan distribusi F. Propagasi $\rho_{\text{bawah}}$ dan $\rho_{\text{atas}}$ ke $L$ dan $W$. Asimetri rentang kepercayaan $L$ (ekor atas jauh lebih panjang). Kebutuhan sampel besar saat $\rho > 0,80$.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\hat{\rho} \in [\rho_L, \rho_U]$ dengan $\rho_U \lt 1$, maka selang prediksi bagi $L$ adalah $[\rho_L/(1-\rho_L), \rho_U/(1-\rho_U)]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu laporkan rentang $L$ dan $W$ dari batas bawah dan batas atas $\hat{\rho}$, jangan hanya satu estimasi titik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika $\hat{\rho} = 0,80$ memiliki selang kepercayaan 95% $[0,72; 0,88]$, maka $L$ berkisar antara $0,72/0,28 = 2,57$ hingga $0,88/0,12 = 7,33$ pelanggan (batas atas hampir 3 kali lipat batas bawah!). Latihan: Hitung rentang $L$ untuk $\hat{\rho} \in [0,50; 0,60]$.</p>
  <h4>Batas Cakupan</h4><p>Jika batas atas $\rho_U \ge 1$, sistem memiliki risiko tak stabil secara statistik.</p>
  <h4>Keterkaitan</h4><p>Mencegah kepercayaan berlebih pada satu angka $W$ dari sampel kecil.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan rata-rata $W = 15,2$ menit dengan dua desimal padahal rentang kepercayaannya 8 hingga 40 menit.</p>
  </details>
  <details>
  <summary><h3>C. Pemeriksaan cepat eksponensial melalui koefisien variasi C_s</h3></summary>
  <p><strong>Catatan:</strong> Memakai koefisien variasi sampel $C_a$ dan $C_s$ sebagai saringan cepat kelayakan asumsi Poisson dan eksponensial. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memakai koefisien variasi sampel $C_a$ dan $C_s$ sebagai saringan cepat kelayakan asumsi Poisson dan eksponensial. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Nilai teoritis eksponensial $C_v = 1,00$. Rentang toleransi praktis $0,85 \le C_v \le 1,15$. Makna $C_s \ll 1$ (lebih teratur, dekat $M/D/1$). Makna $C_s \gg 1$ (sangat bervariasi, campur aduk/hyperexponential).</p>
  <h4>Definisi &amp; notasi</h4><p>$\hat{C}_s = s_S / \bar{S}$ dan $\hat{C}_a = s_{T_a} / \bar{T}_a$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\hat{C}_a$ dan $\hat{C}_s$ di baris pertama audit data sebelum menjalankan uji Kolmogorov-Smirnov atau chi-kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data waktu layanan klinik memiliki rata-rata $\bar{S} = 8,0$ menit dan simpangan baku $s_S = 3,2$ menit, maka $\hat{C}_s = 3,2/8,0 = 0,40$. Karena jauh di bawah 1, model $M/M/1$ akan melebih-lebihkan antrean; gunakan faktor koreksi $(1 + 0,16)/2 = 0,58$. Latihan: Tentukan interpretasi bila $\hat{C}_s = 1,80$.</p>
  <h4>Batas Cakupan</h4><p>Uji $C_v \approx 1$ perlu dilengkapi plot Q-Q dan uji kesesuaian formal (tidak cukup sendirian).</p>
  <h4>Keterkaitan</h4><p>Melengkapi uji goodness-of-fit pada Buku 29 Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung memakai $M/M/1$ tanpa pernah menghitung simpangan baku waktu layanan.</p>
  </details>
  <details>
  <summary><h3>D. Validasi silang empiris: membandingkan L_obs dan W_obs dengan teori</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesesuaian model $M/M/1$ dengan membandingkan $L_{\text{obs}}, W_{\text{obs}}$, dan $P_{0,\text{obs}}$ terhadap prediksi teoritis. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kesesuaian model $M/M/1$ dengan membandingkan $L_{\text{obs}}, W_{\text{obs}}$, dan $P_{0,\text{obs}}$ terhadap prediksi teoritis. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Checklist 4 pembanding: $P_0, L, W_q, W$. Ambang deviasi wajar pada pengamatan panjang. Pola gejala pelanggaran (misalnya $W_{\text{obs}} \ll W_{\text{teori}}$). Diagnosis penyebab deviasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung galat relatif $\varepsilon_W = |W_{\text{obs}} - W_{\text{teori}}| / W_{\text{teori}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $W_{\text{obs}}$ jauh lebih kecil dari $W_{\text{teori}}$, periksa apakah ada balking, reneging, $C_s \lt 1$, atau bantuan server tersembunyi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dari data $\hat{\rho} = 0,75$, teori memprediksi $W = 15$ menit dan $P_0 = 0,25$, sedangkan pengamatan menunjukkan $W_{\text{obs}} = 9,5$ menit ($\varepsilon_W = 36,7\%$) dan $P_{0,\text{obs}} = 0,26$. Selisih besar pada $W$ dengan $P_0$ akurat mengindikasikan variabilitas layanan lebih rendah dari eksponensial ($C_s \lt 1$). Latihan: Tafsirkan jika $P_{0,\text{obs}} = 0,40$ saat $\hat{\rho} = 0,75$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan penggabungan data antar-hari secara hierarkis.</p>
  <h4>Keterkaitan</h4><p>Mengikat erat teori Bab 3-7 dengan realitas lapangan.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan kalibrasi $\mu$ buatan hanya agar $W_{\text{teori}}$ cocok dengan $W_{\text{obs}}$.</p>
  </details>
  <details>
  <summary><h3>E. Protokol pelaporan galat dan keputusan fallback</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tindakan saat asumsi $M/M/1$ gagal lulus uji validitas data. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tindakan saat asumsi $M/M/1$ gagal lulus uji validitas data. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Opsi 1: Gunakan koreksi Pollaczek-Khinchine ($M/G/1$) untuk rata-rata $W_q$. Opsi 2: Pindah ke $M/M/c$ (Buku 31) bila ada bantuan paralel. Opsi 3: Pindah ke $M/M/1/K$ (Buku 32) bila ruang penuh menolak pelanggan. Opsi 4: Bangun simulasi peristiwa diskret (Buku 33).</p>
  <h4>Definisi &amp; notasi</h4><p>Pohon keputusan berdasar hasil cek $(c, K, C_a, C_s, \text{stasioneritas})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dokumentasikan asumsi yang dilanggar dan alasan memilih model koreksi atau fallback agar analisis tetap dapat diaudit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika data layanan menunjukkan $c = 1$, kapasitas tak terbatas, kedatangan Poisson ($C_a = 1,02$), tetapi layanan sangat teratur ($C_s = 0,30$), maka fallback paling ringan adalah rumus $M/G/1$ (bukan langsung membangun simulasi rumit). Latihan: Tentukan model fallback untuk sistem dengan $\lambda(t)$ berubah tajam setiap 30 menit.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi perangkat lunak simulasi (milik Buku 33).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 30 ke seluruh sisa buku di Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Tetap melaporkan prediksi SLA eksponensial $M/M/1$ meski uji data menolak keras asumsi eksponensial.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Perilaku Transien, Jam Sibuk, dan Batas Model Tunak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas secara terukur bagaimana M/M/1 berperilaku saat mulai dari kosong atau ketika beban sementara melebihi kapasitas ($\rho > 1$).</p>
  <details>
  <summary><h3>A. Pendekatan fluida untuk jam sibuk dengan rho > 1 sementara</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan pertumbuhan panjang antrean selama periode puncak berdurasi $T$ ketika $\lambda_{\text{puncak}} > \mu$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memperkirakan pertumbuhan panjang antrean selama periode puncak berdurasi $T$ ketika $\lambda_{\text{puncak}} > \mu$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Asumsi akumulasi linier bersih $(\lambda - \mu)$. Pertumbuhan antrean $Q(t) \approx (\lambda - \mu)t$. Puncak antrean di akhir periode sibuk $Q_{\max}$. Waktu pembersihan antrean setelah laju turun kembali ke $\lambda_{\text{normal}} \lt \mu$.</p>
  <h4>Definisi &amp; notasi</h4><p>$Q_{\max} = (\lambda_{\text{puncak}} - \mu) T_{\text{puncak}}$; waktu pengosongan $T_{\text{pulih}} = \frac{Q_{\max}}{\mu - \lambda_{\text{normal}}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan model fluida sebagai taksiran cepat orde pertama saat sistem mengalami lonjakan melampaui kapasitas sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Loket ($\mu = 20$/jam) mengalami jam sibuk 2 jam dengan $\lambda_{\text{puncak}} = 26$/jam, lalu kembali normal $\lambda_{\text{normal}} = 14$/jam. Di akhir jam sibuk menumpuk $Q_{\max} = (26 - 20)(2) = 12$ pelanggan dan butuh $T_{\text{pulih}} = 12/(20 - 14) = 2$ jam untuk mengosongkan tumpukan. Latihan: Hitung $Q_{\max}$ dan $T_{\text{pulih}}$ jika jam sibuk hanya 1 jam.</p>
  <h4>Batas Cakupan</h4><p>Model fluida mengabaikan fluktuasi stokastik sehingga selalu lebih rendah dari rata-rata simulasi tepat di sekitar $\rho \approx 1$.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan fenomena backlog yang bertahan lama setelah jam sibuk berakhir.</p>
  <h4>Kesalahan umum</h4><p>Mengira begitu $\lambda$ kembali di bawah $\mu$ maka antrean langsung hilang seketika.</p>
  </details>
  <details>
  <summary><h3>B. Fase pemanasan (warm-up) dari sistem kosong N(0) = 0</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana rata-rata $E[N(t)]$ dan $P_0(t)$ bergerak dari kondisi awal kosong menuju nilai stasioner. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memahami bagaimana rata-rata $E[N(t)]$ dan $P_0(t)$ bergerak dari kondisi awal kosong menuju nilai stasioner. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Nilai awal $E[N(0)] = 0$ dan $P_0(0) = 1$. Konvergensi monoton menuju $L$ dan $1 - \rho$. Peran waktu relaksasi $\tau_r$ dari Bab 10D. Implikasi pada jam buka pagi toko/klinik.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $t \ll \tau_r$, $E[N(t)] \lt L_{\text{tunak}}$; untuk $t \ge 4\tau_r$, perbedaan terhadap keadaan tunak biasanya sudah kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan langsung memakai rumus tunak untuk memprediksi 30 menit pertama setelah loket baru dibuka dari kondisi kosong.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 12$/jam dan $\mu = 16$/jam ($\sqrt{\mu} - \sqrt{\lambda} = 4 - 3,464 = 0,536$), waktu relaksasi $\tau_r = 1/0,536^2 = 3,48$ jam. Selama 1 jam pertama setelah buka pagi, antrean rata-rata masih lebih pendek dari $L = 3,0$. Latihan: Bandingkan $\tau_r$ bila $\lambda = 9$/jam dan $\mu = 16$/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan solusi fungsi Bessel untuk $P_n(t)$ eksak.</p>
  <h4>Keterkaitan</h4><p>Membantu menetapkan panjang periode warm-up pada simulasi (Buku 33).</p>
  <h4>Kesalahan umum</h4><p>Menguji model tunak memakai data 1 jam pertama sesudah loket dibuka.</p>
  </details>
  <details>
  <summary><h3>C. Pendekatan stasioner per potongan waktu (piecewise stationary)</h3></summary>
  <p><strong>Catatan:</strong> Membagi hari kerja menjadi blok-blok jam dengan laju $\lambda_j$ konstan dan menganalisis syarat kelayakan penerapan $M/M/1$ di tiap blok. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membagi hari kerja menjadi blok-blok jam dengan laju $\lambda_j$ konstan dan menganalisis syarat kelayakan penerapan $M/M/1$ di tiap blok. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Segmentasi jam sepi, sedang, puncak. Syarat $\tau_{r,j} \ll T_{\text{blok}}$. Tanda kegagalan bila satu blok meluap ke blok berikutnya. Pemetaan visual profil harian.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk setiap blok $j$ berdurasi $T_j$, hitung $\rho_j = \lambda_j / \mu$ dan cek apakah $\rho_j \lt 1$ serta $T_j \ge 2\tau_{r,j}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila blok $j$ tidak stabil ($\rho_j \ge 1$), sambungkan ke analisis fluida subbab A alih-alih menulis $L = \infty$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bank memiliki blok pagi 08.00-10.00 ($\lambda = 8, \mu = 16, \rho = 0,50, \tau_r = 0,73$ jam) yang memenuhi syarat blok stabil, dan blok siang 11.00-13.00 ($\lambda = 18, \mu = 16, \rho = 1,125$) yang wajib memakai model fluida ($Q_{\max} = 4$ orang). Latihan: Cek kelayakan blok sore 14.00-16.00 bila $\lambda = 12$/jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma SIPP (Stationary Independent Period by Period) versi multi-pelayan (Buku 31/33).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis data shift pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Merata-ratakan seluruh 8 jam kerja menjadi satu $\bar{\lambda}$ tunggal sehingga menyembunyikan jam puncak.</p>
  </details>
  <details>
  <summary><h3>D. Konsekuensi jika menggunakan satu rata-rata harian lambda</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi galat besar akibat menggabungkan jam sepi dan jam sibuk menjadi satu angka rata-rata harian. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengkuantifikasi galat besar akibat menggabungkan jam sepi dan jam sibuk menjadi satu angka rata-rata harian. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Paradoks rata-rata harian yang tampak aman ($\bar{\rho} = 0,65$). Perbandingan rata-rata tertimbang $W_{\text{blok}}$ terhadap $W(\bar{\lambda})$. Bukti dari sifat konveks $W(\lambda)$. Langkah perbaikan pelaporan KPI.</p>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan ketidaksamaan Jensen untuk fungsi konveks $W(\lambda)$: $\sum w_j W(\lambda_j) > W(\sum w_j \lambda_j)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu laporkan minimal dua kondisi: rata-rata jam normal dan puncak jam sibuk (peak hour).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Selama 2 jam sepi $\lambda = 6$/jam dan 2 jam sibuk $\lambda = 14$/jam dengan $\mu = 16$/jam: rata-rata harian $\bar{\lambda} = 10$/jam memprediksi $W = 10$ menit. Kenyataannya, blok sepi $W = 6$ menit dan blok sibuk $W = 30$ menit, sehingga rata-rata tertimbang per pelanggan adalah $(12 \times 6 + 28 \times 30)/40 = 22,8$ menit (lebih dari 2 kali lipat prediksi!). Latihan: Hitung galat relatif akibat merata-ratakan.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fungsi cembung $W(\lambda)$ di seluruh domain stabil.</p>
  <h4>Keterkaitan</h4><p>Menjadi pelajaran metodologis wajib di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan fasilitas tidak bermasalah karena utilisasi rata-rata seharian hanya 62,5%.</p>
  </details>
  <details>
  <summary><h3>E. Perhitungan waktu penyelesaian backlog dari antrean awal n_0</h3></summary>
  <p><strong>Catatan:</strong> Menaksir waktu rata-rata untuk mengosongkan antrean awal $n_0$ pelanggan ketika server berjalan normal dengan $\lambda \lt \mu$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaksir waktu rata-rata untuk mengosongkan antrean awal $n_0$ pelanggan ketika server berjalan normal dengan $\lambda \lt \mu$. [S1]</p>
  <h4>Poin bahasan</h4><p>Relasi linier terhadap jumlah awal $n_0$. Bukti melalui penjumlahan $n_0$ periode sibuk independen. Rumus $E[T_{\text{kosong}} \mid N(0) = n_0] = n_0 / (\mu - \lambda)$. Perbandingan dengan waktu fluida.</p>
  <h4>Definisi &amp; notasi</h4><p>$E[T_{\text{kosong}} \mid N(0) = n_0] = \frac{n_0}{\mu - \lambda} = n_0 E[B]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus ini untuk memberi estimasi waktu tunggu realistis kepada manajer saat terjadi gangguan sistem sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Setelah pemadaman listrik selesai, terdapat $n_0 = 10$ pelanggan menunggu di loket dengan $\lambda = 12$/jam dan $\mu = 16$/jam. Rata-rata waktu yang dibutuhkan hingga antrean benar-benar kosong kembali adalah $10/(16 - 12) = 2,5$ jam (bukan $10/16 = 0,625$ jam, karena pelanggan baru terus datang selama pemulihan!). Latihan: Hitung waktu pemulihan jika $n_0 = 6$.</p>
  <h4>Batas Cakupan</h4><p>Variansi waktu pengosongan juga membesar sebanding $n_0 Var(B)$.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis pemulihan fluida pada subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menghitung waktu pembersihan 10 antrean sebagai $10 / \mu$ dengan melupakan kedatangan baru yang terus masuk.</p>
  </details>
  <details>
  <summary><h3>F. Tanda kapan wajib beralih ke simulasi peristiwa diskret</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria objektif untuk menghentikan analisis analitik $M/M/1$ dan menyerahkan masalah ke simulasi (Buku 33). [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kriteria objektif untuk menghentikan analisis analitik $M/M/1$ dan menyerahkan masalah ke simulasi (Buku 33). [S3]</p>
  <h4>Poin bahasan</h4><p>Lima pemicu simulasi: $\lambda(t)$ berubah drastis, $C_s$ tinggi/non-eksponensial, perilaku balking/reneging dominan, jaringan bercabang rumit, dan target transien penuh. Biaya vs. ketelitian simulasi. Penggunaan $M/M/1$ sebagai pemvalidasi awal model simulasi. Dokumentasi transisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi awal simulasi: setel waktu layanan ke eksponensial dan $\lambda$ konstan pada simulasi, lalu pastikan outputnya cocok dengan rumus eksak $M/M/1$ (galat $\lt 2\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu gunakan rumus eksak Buku 30 untuk memverifikasi kode simulasi Buku 33 sebelum memasukkan distribusi rumit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika hasil simulasi $M/M/1$ pada $\rho = 0,75$ dan 10.000 pelanggan menghasilkan $L = 2,98$ dibanding teori $3,00$ (selisih $0,67\%$), logika dasar program simulasi terverifikasi benar. Latihan: Sebutkan 3 pelanggaran asumsi yang membuat rumus transien analitik tak praktis.</p>
  <h4>Batas Cakupan</h4><p>Tidak menuliskan kode program simulasi lengkap (fokus Blueprint Buku 33).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 30 ke Buku 33 dan Buku 34.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai hasil simulasi rumit tanpa lebih dulu mengujinya pada kasus sederhana $M/M/1$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Studi Kasus 1: Antrean Server Web dan SLA Latensi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu satu studi kasus lengkap di bidang komputasi (single-threaded worker/server) dari parameterisasi hingga keputusan upgrade kapasitas.</p>
  <details>
  <summary><h3>A. Profil beban dan konversi satuan permintaan/detik</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan metrik teknis trafik API menjadi parameter $\lambda$ dan $\mu$ yang konsisten. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan metrik teknis trafik API menjadi parameter $\lambda$ dan $\mu$ yang konsisten. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Laju permintaan masuk (RPS). Ukuran waktu eksekusi rata-rata (ms). Pengecekan koefisien variasi $C_s$ dari log. Pengecekan $\rho$ beban normal dan beban puncak.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika waktu eksekusi rata-rata $E[S]$ dalam milidetik, maka $\mu = 1.000 / E[S_{\text{ms}}]$ permintaan/detik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan seluruh angka ke detik atau milidetik secara konsisten sebelum menghitung $W$ dan $W_q$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: API worker tunggal menerima $\lambda = 40$ RPS dengan waktu eksekusi rata-rata $20$ ms ($\mu = 50$ RPS, $C_s = 0,98$), sehingga $\rho = 40/50 = 0,80$. Latihan: Hitung $\rho$ jika trafik naik 15% saat kampanye promosi.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan overhead sistem operasi dan garbage collection.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konversi satuan Bab 6B pada domain sistem komputer.</p>
  <h4>Kesalahan umum</h4><p>Mencampur milidetik dan detik saat menghitung selisih $\mu - \lambda$.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi metrik tunak: L, W, dan persentil P95/P99 latensi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rata-rata latensi dan ekor latensi ($t_{95}, t_{99}$) untuk dibandingkan dengan SLA. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung rata-rata latensi dan ekor latensi ($t_{95}, t_{99}$) untuk dibandingkan dengan SLA. [S1]</p>
  <h4>Poin bahasan</h4><p>Perhitungan $L$ dan $L_q$. Latensi rata-rata $W$ dalam ms. Latensi ekor $t_{95}(W)$ dan $t_{99}(W)$. Analisis selisih antara rata-rata dan P99.</p>
  <h4>Definisi &amp; notasi</h4><p>$W = 1/(\mu - \lambda)$ detik; $t_{95}(W) = 2,996 W$; $t_{99}(W) = 4,605 W$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tampilkan metrik P95 dan P99 berdampingan karena SLA API umumnya ditetapkan pada persentil ekor, bukan rata-rata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada $\lambda = 40, \mu = 50$ RPS, $L = 4$ permintaan, $W = 1/10 = 0,100$ detik = 100 ms, $t_{95}(W) = 300$ ms, dan $t_{99}(W) = 461$ ms. Latihan: Hitung $t_{99}(W_q)$ untuk antrean saja dalam ms.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada antrean tak terbatas tanpa timeout klien.</p>
  <h4>Keterkaitan</h4><p>Menerapkan rumus persentil SLA Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan API sehat karena rata-rata latensi 100 ms padahal P99 hampir setengah detik.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan kapasitas mu* agar P99 latensi <= 200 ms</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan inversi rumus SLA untuk menentukan kapasitas pemrosesan minimum $\mu^*$ atau batas rate-limit $\lambda^*$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan inversi rumus SLA untuk menentukan kapasitas pemrosesan minimum $\mu^*$ atau batas rate-limit $\lambda^*$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Inversi $t_{99}(W) \le 0,200$ detik. Perhitungan $\mu^*$ minimum. Alternatif rate-limiting $\lambda^*$ bila hardware tetap. Perhitungan headroom yang dihasilkan.</p>
  <h4>Definisi &amp; notasi</h4><p>$\mu^* = \lambda + \frac{\ln(100)}{0,200} = 40 + 23,03 = 63,03$ RPS (waktu proses $\le 15,87$ ms).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan dua tuas kendali: optimasi kode (menaikkan $\mu$) atau pembatasan trafik (menurunkan $\lambda$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika optimasi kode menaikkan $\mu$ ke 64 RPS, utilisasi turun menjadi $40/64 = 0,625$ dan P99 turun ke $4,605/24 = 192$ ms (memenuhi SLA). Bila $\mu$ tetap 50 RPS, rate-limit harus dipasang di $\lambda^* = 50 - 23,03 = 26,97$ RPS. Latihan: Hitung $\mu^*$ agar P95 $\le 150$ ms.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup arsitektur auto-scaling multi-container ($M/M/c$, Buku 31).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 8B dan 8C pada studi kasus riil.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target $\mu = 45$ RPS karena mengira 10% di atas beban sudah cukup untuk SLA P99.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi risiko timeout dan panjang buffer antrean</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kapasitas buffer permintaan agar peluang penolakan karena antrean penuh berada di bawah $0,1\%$. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kapasitas buffer permintaan agar peluang penolakan karena antrean penuh berada di bawah $0,1\%$. [S1]</p>
  <h4>Poin bahasan</h4><p>Rumus overflow $K = \lceil \ln(0,001)/\ln(\rho) \rceil - 1$. Perbandingan $\rho = 0,80$ vs. $\rho = 0,625$. Estimasi konsumsi memori per permintaan. Pencegahan kegagalan memori habis.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $\rho = 0,80$: $K = \lceil -6,9078 / -0,2231 \rceil - 1 = 30$ permintaan. Pada $\rho = 0,625$: $K = \lceil -6,9078 / -0,4700 \rceil - 1 = 14$ permintaan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan buffer lebih kecil ditambah mekanisme fail-fast saat beban puncak agar memori tidak meledak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika tiap permintaan yang antre memakai 2 MB RAM, penurunan $\rho$ dari $0,80$ ke $0,625$ memangkas puncak RAM buffer dari $60$ MB menjadi $28$ MB (hemat 53%). Latihan: Hitung $K$ pada $\rho = 0,90$ untuk target loss $0,1\%$.</p>
  <h4>Batas Cakupan</h4><p>Bukan rumus penolakan eksak $M/M/1/K$ (diserahkan ke Buku 32).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 14B pada kasus perangkat lunak.</p>
  <h4>Kesalahan umum</h4><p>Memasang buffer tak terbatas di memori sehingga menaikkan latensi hingga semua klien timeout.</p>
  </details>
  <details>
  <summary><h3>E. Ringkasan keputusan teknis dan batas model</h3></summary>
  <p><strong>Catatan:</strong> Merangkum rekomendasi kapasitas API beserta batasan yang harus diaudit ulang saat traffic berubah. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkum rekomendasi kapasitas API beserta batasan yang harus diaudit ulang saat traffic berubah. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Perbandingan kondisi awal vs. setelah optimasi. Rekomendasi pemantauan $C_s$ dan $\rho$ harian. Syarat beralih ke load balancer multi-node ($M/M/c$). Daftar asumsi kunci.</p>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan metrik sebelum/sesudah: $(\rho, W, t_{95}, t_{99}, K_{99,9\%})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tulis rekomendasi dalam satu tabel keputusan ringkas yang dapat langsung dieksekusi tim rekayasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Optimasi kode dari 20 ms ke 15,6 ms ($\mu = 64$ RPS) menurunkan $\rho$ dari $0,80$ ke $0,625$, memangkas rata-rata $W$ dari 100 ms ke 41,7 ms (hemat 58,3%), dan memenuhi SLA P99 $\le 200$ ms. Latihan: Susun skenario jika permintaan naik menjadi 80 RPS sehingga wajib pindah ke $M/M/2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas antrean terdistribusi asinkron.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh format laporan teknis bagi studi kasus Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menyajikan rekomendasi upgrade tanpa menyertakan batas beban $\lambda$ tempat SLA kembali jebol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus 2: Loket Layanan Publik dan Dokumen Operasional</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu satu studi kasus lengkap sektor jasa (loket verifikasi berkas tunggal) dengan fokus pada biaya, periode sibuk, dan keluhan pelanggan.</p>
  <details>
  <summary><h3>A. Pemetaan data empiris shift pagi dan siang</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan data kedatangan dan waktu layanan menjadi blok homogen serta memeriksa kelayakan $M/M/1$. [S1] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memisahkan data kedatangan dan waktu layanan menjadi blok homogen serta memeriksa kelayakan $M/M/1$. [S1] [S3]</p>
  <h4>Poin bahasan</h4><p>Data $\lambda$ dan $T_{\text{sibuk}}$ per blok shift. Perhitungan $\hat{\lambda}, \hat{\mu}, \hat{\rho}$. Cek $\hat{C}_s$ dari sampel waktu layanan. Identifikasi blok aman vs. rawan.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok pagi (08.00-11.00): 36 warga datang, $T_{\text{sibuk}} = 2,25$ jam ($\hat{\lambda} = 12$/jam, $\hat{\mu} = 16$/jam, $\hat{\rho} = 0,75$). Blok siang (11.00-13.00): 30 warga datang, $T_{\text{sibuk}} = 1,875$ jam ($\hat{\lambda} = 15$/jam, $\hat{\mu} = 16$/jam, $\hat{\rho} = 0,9375$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu sajikan analisis terpisah untuk blok pagi dan blok puncak siang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran rata-rata harian akan menghasilkan $\bar{\lambda} = 66/5 = 13,2$/jam ($\bar{\rho} = 0,825$), yang menyamarkan krisis blok siang ($\rho = 0,9375$, di mana $L = 15$ orang!). Latihan: Verifikasi nilai $L$ dan $W$ blok pagi vs. blok siang.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup hari libur atau penumpukan akhir bulan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode estimasi Bab 15A dan segmentasi Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan shift pagi dan siang ke satu rata-rata harian tunggal.</p>
  </details>
  <details>
  <summary><h3>B. Evaluasi antrean, waktu tunggu, dan ruang tunggu kursi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung panjang antrean, waktu tunggu $W_q$, persentil $t_{90}$, dan kebutuhan kursi pada blok pagi dan siang. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung panjang antrean, waktu tunggu $W_q$, persentil $t_{90}$, dan kebutuhan kursi pada blok pagi dan siang. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Perhitungan $L_q, W_q, t_{90}(W_q)$. Kebutuhan kursi tunggu pada risiko overflow 5%. Perbandingan dengan kursi tersedia (misalnya 8 kursi). Diagnosis keluhan pelanggan.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok pagi ($\rho = 0,75$): $L_q = 2,25$, $W_q = 11,25$ menit, $K_{95} = 10$ ($K_q = 9$ kursi). Blok siang ($\rho = 0,9375$): $L_q = 14,06$, $W_q = 56,25$ menit, $K_{95} = 46$ ($K_q = 45$ kursi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan langsung $K_q$ kebutuhan dengan jumlah kursi fisik agar keluhan pelanggan terbukti secara kuantitatif.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan hanya 8 kursi tunggu tersedia, pada blok pagi risiko berdiri hanyalah $0,75^{10} = 5,6\%$, namun pada blok siang peluang meluap mencapai $0,9375^{10} = 52,4\%$ (lebih dari separuh waktu!). Latihan: Hitung persentase waktu meluap pada blok siang bila ditambah menjadi 12 kursi.</p>
  <h4>Batas Cakupan</h4><p>Angka blok siang adalah batas atas tunak (perlu cek $\tau_r$ karena blok hanya 2 jam).</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 4, 6, 7, dan 14 secara terpadu.</p>
  <h4>Kesalahan umum</h4><p>Menambah 4 kursi lagi pada blok siang dan mengira masalah sudah tuntas.</p>
  </details>
  <details>
  <summary><h3>C. Analisis periode sibuk dan kebutuhan jeda staf</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi lama gelombang kerja tak terputus ($E[B]$ dan $\sigma_B$) untuk operator tunggal pada blok pagi dan siang. [S1]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi lama gelombang kerja tak terputus ($E[B]$ dan $\sigma_B$) untuk operator tunggal pada blok pagi dan siang. [S1]</p>
  <h4>Poin bahasan</h4><p>Perhitungan $E[I], E[B], \sigma_B$. Perbandingan beban psikologis operator. Rekomendasi sistem pergantian sementara (relief). Keterkaitan dengan keakuratan verifikasi berkas.</p>
  <h4>Definisi &amp; notasi</h4><p>Blok pagi: $E[I] = 5$ menit, $E[B] = 15$ menit, $\sigma_B = 39,7$ menit. Blok siang: $E[I] = 4$ menit, $E[B] = 60$ menit, $\sigma_B = 334,1$ menit ($CV = 5,57$!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka $E[B]$ untuk mendukung permintaan tenaga pengganti saat istirahat makan siang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada blok siang ($\rho = 0,9375$), sekali operator mulai melayani ia rata-rata bekerja nonstop 1 jam tanpa ada warga kosong. Latihan: Hitung frekuensi kembali kosong per jam ($\nu_C$) pada kedua blok.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan aspek ergonomi atau aturan lembur spesifik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 11 pada evaluasi beban kerja manusia.</p>
  <h4>Kesalahan umum</h4><p>Menganggap operator punya waktu istirahat cukup karena loket tidak selalu penuh di pagi hari.</p>
  </details>
  <details>
  <summary><h3>D. Optimasi biaya: percepatan proses vs. buka loket ke-2</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan biaya mengotomasi/mempercepat loket tunggal ($\mu = 20$/jam) terhadap biaya membuka satu loket tambahan. [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan biaya mengotomasi/mempercepat loket tunggal ($\mu = 20$/jam) terhadap biaya membuka satu loket tambahan. [S2]</p>
  <h4>Poin bahasan</h4><p>Paket A: status quo ($\mu = 16$). Paket B: otomasi pemindai/formulir ($\mu = 20$, biaya ekstra Rp60.000/jam). Biaya tunggu warga $c_w = \text{Rp}25.000$/jam. Titik impas biaya tunggu $c_w^*$.</p>
  <h4>Definisi &amp; notasi</h4><p>Di blok siang ($\lambda = 15$): Paket A ($L = 15$, $c_w L = \text{Rp}375.000$/jam); Paket B ($L = 3$, $c_w L = \text{Rp}75.000$/jam, total ekstra + tunggu = Rp135.000/jam).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan selisih biaya tunggu terhadap biaya perbaikan proses menggunakan titik impas $c_w^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Penghematan antrean di blok siang sebesar $15 - 3 = 12$ warga-jam/jam. Titik impas investasi otomasi adalah $c_w^* = 60.000 / 12 = \text{Rp}5.000$/jam (sangat menguntungkan selama nilai waktu warga di atas Rp5.000/jam!). Latihan: Hitung penghematan yang sama pada blok pagi ($\lambda = 12$).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan eksak dua loket bersama ($M/M/2$) dilanjutkan di Blueprint Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menerapkan Bab 9D dan 9E pada keputusan sektor publik.</p>
  <h4>Kesalahan umum</h4><p>Menilai proyek percepatan loket hanya dari anggaran internal tanpa menghitung nilai waktu warga.</p>
  </details>
  <details>
  <summary><h3>E. Dokumen ringkasan audit dan daftar periksa perbaikan</h3></summary>
  <p><strong>Catatan:</strong> Menyusun struktur memo rekomendasi satu halaman berisi diagnosis, angka kunci, opsi solusi, dan jadwal pemantauan pasca-implementasi. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun struktur memo rekomendasi satu halaman berisi diagnosis, angka kunci, opsi solusi, dan jadwal pemantauan pasca-implementasi. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Executive summary 3 angka utama. Tabel perbandingan sebelum/sesudah. Rencana pengukuran ulang 30 hari. Ambang pemicu evaluasi ke Buku 31.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga angka utama: utilisasi puncak ($\rho = 0,94 \to 0,75$), tunggu antre ($W_q = 56,3 \to 15,0$ menit), peluang meluap ($52,4\% \to 5,6\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan setiap angka di memo dapat ditelusuri kembali ke rumus dan data mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pasca-otomasi ($\mu = 20$/jam), blok siang ($\lambda = 15$/jam) turun menjadi $\rho = 0,75$, $W_q = 15$ menit, dan ruang tunggu 8 kursi kembali cukup untuk 94,4% waktu operasi. Latihan: Tentukan nilai $\lambda$ puncak yang menjadi pemicu wajib membuka loket kedua ($M/M/2$).</p>
  <h4>Batas Cakupan</h4><p>Format memo dapat disesuaikan dengan gaya birokrasi instansi terkait.</p>
  <h4>Keterkaitan</h4><p>Menjadi penutup operasional sebelum evaluasi kesiapan Blueprint di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan rumus turunan panjang kepada pengambil keputusan tanpa tabel perbandingan dampak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Sintesis, Lembar Contekan Rumus, dan Kesiapan ke M/M/c</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum seluruh rumus kunci M/M/1 dalam satu tabel referensi terverifikasi, panduan audit kesalahan umum, dan daftar periksa kesiapan produksi.</p>
  <details>
  <summary><h3>A. Tabel master rumus kinerja dan syarat domain M/M/1</h3></summary>
  <p><strong>Catatan:</strong> Mengumpulkan seluruh rumus utama Buku 30 dalam satu tabel referensi cepat yang bebas dari ambiguitas notasi. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengumpulkan seluruh rumus utama Buku 30 dalam satu tabel referensi cepat yang bebas dari ambiguitas notasi. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Syarat $\rho = \lambda/\mu \lt 1$. Metrik jumlah: $P_0, P_n, L, L_q, Var(N)$. Metrik waktu: $W, W_q, F_W(t), F_{W_q}(t), t_p$. Metrik siklus: $E[I], E[B], Var(B), E[M]$.</p>
  <h4>Definisi &amp; notasi</h4><p>Cek identitas utama: $L = L_q + \rho$, $L = \lambda W$, $L_q = \lambda W_q$, $W = W_q + 1/\mu$, $E[B] = W$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel ini sebagai kartu uji cepat setiap kali memeriksa hasil perhitungan manual atau spreadsheet.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik uji standar $\lambda = 12, \mu = 16$ ($\rho = 0,75$): $P_0 = 0,25$, $L = 3,00$, $L_q = 2,25$, $W = 15$ menit, $W_q = 11,25$ menit, $E[I] = 5$ menit, $E[B] = 15$ menit. Latihan: Verifikasi semua 7 angka yang sama untuk titik uji $\lambda = 8, \mu = 10$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk $M/M/1/\infty/\infty/\text{FIFO}$.</p>
  <h4>Keterkaitan</h4><p>Menjadi lembar rangkuman seluruh Bab 2-11.</p>
  <h4>Kesalahan umum</h4><p>Menyalin rumus ke lembar kerja tanpa menulis syarat $\rho \lt 1$ di sampingnya.</p>
  </details>
  <details>
  <summary><h3>B. Daftar kesalahan perhitungan paling sering pada M/M/1</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist sepuluh kesalahan umum yang paling sering muncul pada tugas dan proyek pemodelan $M/M/1$. [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist sepuluh kesalahan umum yang paling sering muncul pada tugas dan proyek pemodelan $M/M/1$. [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Salah satuan $\lambda$ vs. $\mu$. Memakai rumus tunak saat $\rho \ge 1$. Tertukar $L$ vs. $L_q$ dan $W$ vs. $W_q$. Lupa faktor $\rho$ pada $P(W_q > t)$ dan salah menaksir $\hat{\mu}$ pakai $T_{\text{obs}}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur audit 10 titik: periksa dimensi, domain, batas nol, dan identitas Hukum Little sebelum menerbitkan hasil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan hasil hitungan dengan titik batas intuitif: jika $\lambda \to 0$, harus diperoleh $L \to 0$, $W \to 1/\mu$, dan $W_q \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Uji batas $\lambda \to 0$ pada $P(W_q > t) = \rho e^{-(\mu-\lambda)t}$ memberi $0$ (masuk akal); uji yang sama pada rumus salah $e^{-(\mu-\lambda)t}$ memberi $e^{-\mu t} \ne 0$ (langsung ketahuan salah!). Latihan: Terapkan uji batas $\lambda \to 0$ pada rumus $t_p(W_q)$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji statistik data lapangan.</p>
  <h4>Keterkaitan</h4><p>Menyaring kesalahan umum yang tersebar di Bab 1-18.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu kali hitungan kalkulator tanpa uji kewajaran batas.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar singkat implementasi kalkulator M/M/1 di spreadsheet</h3></summary>
  <p><strong>Catatan:</strong> Memetakan arsitektur lembar kerja sederhana untuk menghitung otomatis semua metrik, grafik kurva, dan uji sensitivitas $M/M/1$. [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan arsitektur lembar kerja sederhana untuk menghitung otomatis semua metrik, grafik kurva, dan uji sensitivitas $M/M/1$. [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Sel input: $\lambda, \mu, t_{\text{SLA}}, p, \alpha, c_s, c_w$. Validasi otomatis peringatan jika $\lambda \ge \mu$. Blok keluaran metrik utama dan persentil. Blok tabel sensitivitas $\rho = 0,1..0,95$.</p>
  <h4>Definisi &amp; notasi</h4><p>Rumus inti spreadsheet: <code>rho = lambda/mu</code>, <code>L = IF(rho&lt;1, rho/(1-rho), "TAK STABIL")</code>, <code>W = IF(rho&lt;1, 1/(mu-lambda), "TAK STABIL")</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kunci sel input dengan warna berbeda dan proteksi rumus untuk mencegah pengubahan tak sengaja oleh pengguna operasional.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan input $\lambda = 12, \mu = 16, t_{\text{SLA}} = 0,5$ jam, sel otomatis menampilkan $\rho = 0,75$, status <code>STABIL</code>, $L = 3,00$, $W = 15,0$ menit, dan $P(W > 30\,\text{menit}) = 13,53\%$. Latihan: Tambahkan sel otomatis untuk <code>K_q</code> pada batas risiko $\alpha = 0,05$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemrograman antarmuka web kompleks.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alat hitung siap pakai bagi pembaca praktisi.</p>
  <h4>Kesalahan umum</h4><p>Tidak memasang fungsi penjaga <code>IF(rho&lt;1, ...)</code> sehingga muncul angka negatif yang membingungkan.</p>
  </details>
  <details>
  <summary><h3>D. Peta prasyarat dari Buku 30 menuju Buku 31 (M/M/c)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep dari Buku 30 yang langsung dipakai ulang dan bagian mana yang berubah saat masuk ke model multi-pelayan $M/M/c$ (Buku 31). [S1] [S2]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konsep dari Buku 30 yang langsung dipakai ulang dan bagian mana yang berubah saat masuk ke model multi-pelayan $M/M/c$ (Buku 31). [S1] [S2]</p>
  <h4>Poin bahasan</h4><p>Yang tetap: $\lambda, \mu$, proses kelahiran-kematian, Hukum Little, PASTA. Yang berubah: laju kematian $\mu_n = \min(n, c)\mu$, syarat stabilitas $\rho = \lambda/(c\mu) \lt 1$. Munculnya $P_0$ deret terpotong dan rumus Erlang-C. Pentingnya analisis pooling.</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi kunci: dari $P_n = (1-\rho)\rho^n$ menjadi model dengan $c$ server paralel pada Buku 31.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan pembaca menguasai Bab 2 (keseimbangan detail) dan Bab 6 (Hukum Little) sebelum membuka Blueprint Buku 31.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $c = 2, \lambda = 16, \mu = 10$, utilisasi per pelayan menjadi $\rho = 16/(2 \times 10) = 0,80$ (bukan $16/10 = 1,60$). Latihan: Sebutkan 3 rumus Buku 30 yang tidak berubah sama sekali bentuknya di Buku 31.</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap Erlang-C dan optimasi $TC(c)$ dikaji penuh di Blueprint Buku 31.</p>
  <h4>Keterkaitan</h4><p>Menutup jembatan transisi menuju buku berikutnya dalam Rumpun 05.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memakai rumus $L = \rho/(1-\rho)$ dengan mengganti $\rho = \lambda/(c\mu)$ untuk sistem $M/M/c$.</p>
  </details>
  <details>
  <summary><h3>E. Peta batas terhadap Buku 32 (kapasitas terbatas) dan Buku 33-34 (simulasi)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas cakupan akhir agar pembaca tahu persis buku mana yang harus dibuka untuk kasus di luar asumsi $M/M/1$. [S1] [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menegaskan batas cakupan akhir agar pembaca tahu persis buku mana yang harus dibuka untuk kasus di luar asumsi $M/M/1$. [S1] [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Buku 32: $M/M/1/K$, $M/M/c/K$, dan populasi terbatas. Buku 33: simulasi peristiwa diskret untuk sistem kompleks. Buku 34: simulasi Monte Carlo. Buku 35-36: inventori dan pemeliharaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks pemilihan buku berdasarkan pelanggaran asumsi $(c > 1, K \lt \infty, N \lt \infty, C_s \ne 1)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan matriks ini sebagai panduan navigasi seri Rumpun 05.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sistem satu tukang cukur dengan hanya 4 kursi tunggu ($K = 5$) diarahkan ke Buku 32; sistem panggilan bank dengan 20 agen diarahkan ke Buku 31; sistem IGD dengan triase dan dokter berpindah shift diarahkan ke Buku 33. Latihan: Tentukan buku tujuan yang tepat untuk bengkel kecil dengan 1 mekanik dan 6 armada tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak memaparkan isi rinci buku-buku tetangga tersebut.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta cakupan Rumpun 05 yang dimulai di Buku 29.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan $M/M/1$ pada seluruh masalah antrean karena enggan beralih model.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa penutup kesiapan produksi Blueprint Buku 30</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi kelengkapan struktur 19 bab, 99 subbab, keakuratan seluruh perhitungan contoh, keterlacakan referensi <code>[S1]</code>-<code>[S3]</code>, dan kesiapan menuju penulisan naskah. [S1] [S2] [S3]</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi kelengkapan struktur 19 bab, 99 subbab, keakuratan seluruh perhitungan contoh, keterlacakan referensi <code>[S1]</code>-<code>[S3]</code>, dan kesiapan menuju penulisan naskah. [S1] [S2] [S3]</p>
  <h4>Poin bahasan</h4><p>Verifikasi struktur 19 bab dan 5-6 subbab per bab. Verifikasi 8 label Brief berurutan lengkap. Verifikasi konsistensi notasi ($\lambda, \mu, \rho, L, L_q, W, W_q$). Verifikasi keterlacakan referensi <code>[S1]</code>-<code>[S3]</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria lulus: 0 ERROR dan 0 WARN pada <code>audit_blueprint.py --gerbang</code>, serta lulus seluruh tiga lensa Auditor AI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit otomatis dan periksa ulang seluruh contoh numerik sebelum mengunci status Siap Produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Titik periksa acak pada Bab 4B ($\rho = 0,75 \implies L_q = 2,25$), Bab 6A ($W = 15$ menit, $W_q = 11,25$ menit), dan Bab 7C ($t_{90}(W_q) = 30,2$ menit) konsisten lintas bab. Latihan: Verifikasi ulang konsistensi satuan pada seluruh studi kasus Bab 17 dan Bab 18.</p>
  <h4>Batas Cakupan</h4><p>Daftar periksa ini tidak menggantikan penyuntingan bahasa dan tata letak naskah akhir.</p>
  <h4>Keterkaitan</h4><p>Menutup Blueprint Buku 30 secara tuntas dan siap diproduksi.</p>
  <h4>Kesalahan umum</h4><p>Menutup blueprint tanpa memverifikasi keselarasan daftar pustaka <code>[S1]</code>-<code>[S3]</code> dengan isi subbab.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini terverifikasi dan dirujuk dengan penanda <code>[S1]</code> hingga <code>[S3]</code> pada subbab terkait.</p>
<ul>
  <li><strong>[S1]</strong> Shortle, J. F., Thompson, J. M., Gross, D., &amp; Harris, C. M. (2018). <em>Fundamentals of Queueing Theory</em> (ed. ke-5). John Wiley &amp; Sons. ISBN <code>978-1-118-94352-6</code>. URL: https://www.wiley.com/en-us/shop/general-introductory-statistics/fundamentals-of-queueing-theory-5th-edition-p-9781118943526</li>
  <li><strong>[S2]</strong> Hillier, F. S., &amp; Lieberman, G. J. (2021). <em>Introduction to Operations Research</em> (ed. ke-11). McGraw-Hill Education. ISBN <code>978-1-259-87299-0</code>. URL: https://info.mheducation.com/rs/128-SJW-347/images/Preface_Hillier_Intro_Operations_Research_11e.pdf</li>
  <li><strong>[S3]</strong> Law, A. M. (2015). <em>Simulation Modeling and Analysis</em> (ed. ke-5). McGraw-Hill Education. ISBN <code>978-0-07-340132-4</code>. URL: https://www.mheducation.com/highered/product/simulation-modeling-and-analysis-law.html</li>
</ul>
</details>

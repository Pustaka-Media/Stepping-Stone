<h1>Physics of Failure: Ketika Data Lapangan Tidak Mencukupi</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas mekanisme degradasi dan kegagalan fisik (fatik HCF/LCF, retak, creep, keausan, galling, korosi, embrittlement), model stresor (Arrhenius, Eyring, IPL), jalur degradasi, derating, ketidakpastian, dan pengantar HALT dari sudut pandang fisika. Prosedur pengujian ALT/HALT dibahas pada Buku 06 dan RAM/availability pada Buku 07.</p>

<details>
<summary><h2>Bab 1: Fondasi Physics of Failure (PoF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan pendekatan berbasis mekanisme fisik dari analisis statistik murni untuk produk baru yang belum memiliki data kegagalan lapangan.</p>
  <details>
  <summary><h3>A. Keterbatasan data lapangan pada produk baru</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa analisis Weibull klasik tidak cukup saat riwayat kegagalan nol atau sangat minim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi kondisi di mana model statistik harus dilengkapi model PoF.</p>
  <h4>Poin bahasan</h4><p>Model statistik membutuhkan kegagalan nyata, sedangkan desain baru dengan umur rencana 10 tahun belum memiliki data lapangan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>PoF (Physics of Failure): pemodelan degradasi material berbasis fisika/kimia; MTBF: waktu rata-rata antar kegagalan (jam); censoring tipe I: penghentian uji pada waktu T.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Evaluasi apakah jumlah kegagalan teramati r &gt;= 5. 2. Jika r di bawah 3 pada waktu uji T, identifikasi mekanisme stres dominan. 3. Pilih persamaan laju degradasi yang relevan.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: 10 prototipe diuji 1.000 jam (total 10.000 jam-unit) tanpa kegagalan; pada kepercayaan 63,2% batas bawah MTTF = 10.000 / 1 = 10.000 jam. Hitung batas bawah MTTF jika diuji 2.000 jam tanpa gagal.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas metode statistik awal; prosedur pengujian umur dipercepat diserahkan ke Buku 06.</p>
  <h4>Keterkaitan</h4><p>Membuka Bab 1 dan menjadi landasan menuju taksonomi mekanisme kegagalan pada Bab 1B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nol kegagalan dalam uji singkat sebagai bukti keandalan tak terbatas.</p>
  </details>
  <details>
  <summary><h3>B. Hierarki situs, mekanisme, dan mode kegagalan</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gejala luar (mode), proses fisik internal (mekanisme), dan lokasi fisik (situs).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan 1 gejala kerusakan ke situs dan mekanisme fisik yang tepat.</p>
  <h4>Poin bahasan</h4><p>Mode adalah apa yang terlihat (poros patah), mekanisme adalah prosesnya (fatik lentur), dan situs adalah lokasinya (fillet bahu poros). (Elsayed, 2021, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Failure mode: gejala teramati; failure mechanism: proses fisika-kimia pemicu; failure site: koordinat geometri/mikrostruktur.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Catat mode kegagalan fungsional. 2. Inspeksi permukaan patahan untuk menentukan situs awal retak. 3. Klasifikasikan mekanisme ke overstress atau wear-out.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: poros berdiameter 40 mm mengalami retak pada fillet radius r = 1 mm; rasio r/d = 1/40 = 0,025 memicu faktor konsentrasi tegangan K_t sekitar 2,4. Hitung r/d bila fillet diperbesar ke r = 4 mm.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada klasifikasi fisik; matriks skor RPN/FMEA tidak diuraikan ulang di sini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1A dan menjadi input analisis overstress versus wear-out pada Bab 1C.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan akar masalah fisik dengan gejala seperti &#x27;mesin berhenti&#x27;.</p>
  </details>
  <details>
  <summary><h3>C. Kegagalan overstress versus wear-out</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan akibat beban puncak tunggal dari akumulasi kerusakan berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan desain untuk beban ekstrem dari desain untuk umur lelah.</p>
  <h4>Poin bahasan</h4><p>Overstress terjadi saat tegangan sesaat melebihi kekuatan material (S di bawah L), sedangkan wear-out terjadi saat degradasi menurunkan kekuatan hingga di bawah beban operasi. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>L (load/stress): beban kerja (MPa); S (strength): kekuatan material (MPa); FS = S / L (faktor keamanan, tanpa dimensi).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan beban puncak L_max. 2. Bandingkan dengan kekuatan luluh S_y untuk cek overstress. 3. Jika L_max di bawah S_y, evaluasi akumulasi degradasi siklik.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: pelat baja memiliki S_y = 250 MPa dan menerima beban puncak L = 180 MPa, sehingga FS = 250 / 180 = 1,39 (aman terhadap luluh statis). Hitung FS bila beban naik ke 220 MPa.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemisahan mekanisme mekanik dasar; analisis kurva bathtub dibahas pada Bab 1D.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hierarki Bab 1B ke kerangka kerja stres-kekuatan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan ketebalan secara acak tanpa tahu apakah kegagalan bersifat overstress atau wear-out.</p>
  </details>
  <details>
  <summary><h3>D. Peran PoF dalam kurva bathtub</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan fase kegagalan dini, laju konstan, dan keausan dengan mekanisme fisiknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mekanisme fisik dominan di tiap fase kurva bathtub.</p>
  <h4>Poin bahasan</h4><p>Fase dini dipicu cacat manufaktur, fase tengah dipicu beban acak ekstrem, dan fase akhir dipicu keausan/fatik/korosi kumulatif. (Elsayed, 2021, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>h(t): laju kegagalan sesaat (kegagalan/jam); beta: parameter bentuk Weibull (beta di bawah 1 dini, beta = 1 acak, beta &gt; 1 wear-out).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Identifikasi fase dominan dari profil laju gagal. 2. Petakan cacat manufaktur untuk fase dini. 3. Gunakan model PoF deterministik untuk memprediksi awal fase wear-out.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: komponen memiliki laju gagal konstan lambda = 2 x 10^-5/jam selama 10.000 jam; keandalan R(10.000) = exp(-0,2) = 0,819 (81,9%). Hitung R(t) pada t = 20.000 jam.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas estimasi parameter Weibull penuh; fokus pada interpretasi fisik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1C dan mengantar ke arsitektur stress-strength Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh komponen mekanik selalu memiliki laju gagal konstan sepanjang umur.</p>
  </details>
  <details>
  <summary><h3>E. Alur kerja PoF dalam siklus desain produk</h3></summary>
  <p><strong>Catatan:</strong> Merangkai enam langkah metodologi PoF mulai dari profil misi hingga verifikasi uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun rencana kerja PoF awal untuk subsistem mekanik.</p>
  <h4>Poin bahasan</h4><p>Alur PoF meliputi profil lingkungan, identifikasi mode potensial, pemodelan beban-stres, prediksi umur, derating, dan verifikasi uji terarah. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>LCC (life cycle conditions): profil suhu, getaran, beban, kelembapan selama umur pakai.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Susun profil misi kuantitatif. 2. Bangun model stres elemen kritis. 3. Hitung margin umur dan pilih uji verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: mesin beroperasi 8 jam/hari selama 250 hari/tahun selama 5 tahun, sehingga total umur misi = 8 x 250 x 5 = 10.000 jam operasi. Hitung jam misi jika beban kerja 12 jam/hari.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 1; rincian uji ALT dan HALT menjadi cakupan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Merangkum Bab 1A-1D dan membuka model interferensi stres-kekuatan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan simulasi elemen hingga tanpa mendefinisikan profil beban misi terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>F. Matriks prioritas mode kegagalan untuk alokasi sumber daya PoF</h3></summary>
  <p><strong>Catatan:</strong> Menyaring puluhan mekanisme potensial agar analisis mendalam difokuskan pada 3-5 mode risiko tertinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan urutan prioritas pemodelan PoF berdasarkan keparahan dan ketidakpastian model.</p>
  <h4>Poin bahasan</h4><p>Tidak semua komponen memerlukan pemodelan elemen hingga mahal; penyaringan awal menghemat hingga 70% waktu rekayasa. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Skor prioritas P = keparahan S x peluang kejadian O x ketidakpastian U (skala 1-10 masing-masing).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar seluruh komponen kritis. 2) Nilai S, O, U secara konsisten. 3) Urutkan dari skor tertinggi untuk dikaji pada Bab 2-10.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: bantalan poros memiliki S=8, O=6, U=5 -&gt; skor 240, sedangkan braket statis S=3, O=2, U=2 -&gt; skor 12. Hitung rasio prioritas bantalan terhadap braket (20 kali).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada penyaringan pra-PoF; matriks RPN FMEA penuh berada pada buku rumpun Analisis Kegagalan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1E sebagai gerbang efisiensi menuju perhitungan stres-kekuatan Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memodelkan komponen non-kritis secara rumit sambil melewatkan sambungan lasan berisiko tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Interferensi Stres-Kekuatan (Stress-Strength)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memodelkan keandalan secara probabilistik dari tumpang tindih distribusi beban (stress) dan kekuatan (strength).</p>
  <details>
  <summary><h3>A. Konsep distribusi beban dan kekuatan</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan mengapa nilai rata-rata saja gagal memprediksi keandalan komponen nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung peluang kegagalan dari dua distribusi normal sederhana.</p>
  <h4>Poin bahasan</h4><p>Baik beban L maupun kekuatan S memiliki variasi manufaktur dan lingkungan; kegagalan terjadi pada ekor tumpang tindih saat S - L di bawah 0. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>mu_S, sigma_S: rata-rata dan simpangan baku kekuatan (MPa); mu_L, sigma_L: rata-rata dan simpangan baku beban (MPa).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung margin M = mu_S - mu_L. 2. Hitung sigma_M = akar(sigma_S^2 + sigma_L^2). 3. Cari indeks keandalan z = M / sigma_M.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: mu_S = 300 MPa, sigma_S = 20 MPa; mu_L = 220 MPa, sigma_L = 15 MPa. Margin M = 80 MPa, sigma_M = akar(400+225) = 25 MPa, sehingga z = 80/25 = 3,2 (R = 99,93%). Hitung z jika mu_L naik ke 250 MPa.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk variabel acak normal independen; distribusi Weibull dibahas pada Bab 2D.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep overstress Bab 1C menuju indeks keamanan dan margin Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan komponen 100% aman hanya karena rata-rata kekuatan lebih besar dari beban.</p>
  </details>
  <details>
  <summary><h3>B. Indeks keamanan dan design margin</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan safety factor deterministik terhadap safety margin probabilistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan nilai FS tinggi dengan keandalan rendah akibat variansi besar.</p>
  <h4>Poin bahasan</h4><p>Safety margin SM = (mu_S - mu_L) / akar(sigma_S^2 + sigma_L^2) menangkap pengaruh sebaran data yang tidak terlihat oleh FS klasik. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>FS = mu_S / mu_L; SM = indeks z tak berdimensi; p_f = Phi(-SM) peluang gagal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Bandingkan dua desain dengan FS sama. 2. Hitung SM masing-masing. 3. Pilih desain dengan variansi lebih terkendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Desain A memiliki FS = 1,5 (mu_S = 300, mu_L = 200) dengan sigma_M = 50 MPa -&gt; SM = 2,0 (p_f = 2,28%). Desain B dengan FS sama tetapi sigma_M = 25 MPa -&gt; SM = 4,0 (p_f = 0,003%). Hitung rasio penurunan p_f.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada interpretasi desain; pengendalian variansi proses di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Memperdalam Bab 2A dan menjadi dasar konsep derating pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengejar angka safety factor tinggi tanpa memperketat toleransi material.</p>
  </details>
  <details>
  <summary><h3>C. Variasi beban puncak dan efek konsentrasi tegangan</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan faktor konsentrasi tegangan K_t ke dalam distribusi beban efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyesuaikan distribusi beban nominal akibat fitur geometri.</p>
  <h4>Poin bahasan</h4><p>Takik, lubang, dan bahu poros melipatgandakan tegangan lokal sehingga ekor atas distribusi beban membesar drastis. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_lokal = K_t x sigma_nom; K_f = 1 + q(K_t - 1) untuk sensitivitas takik q.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan sigma_nom. 2. Ambil K_t dari geometri takik. 3. Hitung K_f menggunakan sensitivitas takik material.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: sigma_nom = 80 MPa, K_t = 2,5, dan sensitivitas takik q = 0,8 menghasilkan K_f = 1 + 0,8(1,5) = 2,2, sehingga tegangan efektif lokal = 2,2 x 80 = 176 MPa. Hitung bila q = 0,5.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada beban elastis linear; plastisitas lokal di ujung takik dibahas pada Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan situs kegagalan Bab 1B ke model interferensi Bab 2A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan K_t penuh untuk kelelahan baja lunak tanpa koreksi sensitivitas takik q.</p>
  </details>
  <details>
  <summary><h3>D. Interferensi non-normal (lognormal dan Weibull)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan asumsi normal meleset dan perlu diganti lognormal atau Weibull.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih metode evaluasi probabilitas gagal untuk distribusi miring.</p>
  <h4>Poin bahasan</h4><p>Kekuatan material getas seperti keramik mengikuti Weibull karena prinsip rantai terlemah, bukan kurva lonceng simetris. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>R = int_0^inf f_L(x) [1 - F_S(x)] dx; beta: modulus Weibull.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Uji bentuk distribusi data historis. 2. Gunakan lognormal untuk margin berbasis rasio ln(S/L). 3. Terapkan integrasi numerik atau Monte Carlo untuk Weibull.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: jika ln(S) ~ N(5,70; 0,08^2) dan ln(L) ~ N(5,30; 0,10^2), margin logaritmik = 0,40 dan sigma = akar(0,0064+0,0100) = 0,128, sehingga z = 3,12. Hitung z bila sigma_ln(L) turun ke 0,06.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan bukti matematis MLE; fokus pada pemilihan model fisik.</p>
  <h4>Keterkaitan</h4><p>Memperluas Bab 2A dan membuka verifikasi ketidakpastian Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memakai distribusi normal untuk kekuatan keramik yang sangat miring ke kiri.</p>
  </details>
  <details>
  <summary><h3>E. Analisis sensitivitas terhadap parameter desain</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar perubahan mu_S, mu_L, dan sigma meningkatkan keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprioritaskan tuas desain paling efisien berdasarkan gradien z.</p>
  <h4>Poin bahasan</h4><p>Menurunkan simpangan baku beban atau kekuatan sering lebih murah dibanding menaikkan rata-rata kekuatan material. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>S_i = dz / dtheta_i: sensitivitas indeks keandalan terhadap parameter theta_i.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung z awal. 2. Ubah satu parameter sebesar 10%. 3. Bandingkan persentase kenaikan z untuk tiap tuas.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: dari mu_S = 300, mu_L = 220, sigma_M = 25 (z = 3,20), menaikkan mu_S sebesar 10% (+30 MPa) menaikkan z ke 4,40 (+37,5%). Hitung z baru jika mu_L diturunkan 10% (-22 MPa).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 2 dan mengantar ke mekanisme degradasi fatik Bab 3.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2A-2D ke bab mekanisme kelelahan material.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti baja ke paduan mahal tanpa memeriksa apakah penurunan sigma sudah cukup.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Mekanisme Fatik Siklus Tinggi (HCF)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah akumulasi kerusakan elastis akibat jutaan siklus beban berulang dan kurva S-N.</p>
  <details>
  <summary><h3>A. Kurva S-N dan persamaan Basquin</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan hubungan amplitudo tegangan terhadap jumlah siklus hingga patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perkiraan umur fatik dari persamaan Basquin.</p>
  <h4>Poin bahasan</h4><p>Pada siklus tinggi (N &gt; 10^4), hubungan tegangan dan umur membentuk garis lurus pada skala log-log yang dirumuskan oleh Basquin. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_a = sigma_f&#x27; (2N_f)^b; sigma_a: amplitudo tegangan (MPa); N_f: siklus hingga patah; b: eksponen Basquin.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Tentukan sigma_a dari riwayat beban. 2. Substitusi konstanta material sigma_f&#x27; dan b. 3. Pecahkan untuk N_f.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: jika sigma_a = 200 MPa menghasilkan umur 10^6 siklus dan kemiringan log-log b = -0,10, kenaikan tegangan 10% ke 220 MPa menurunkan umur menjadi 10^6 x (1,1)^(-10) = 385.543 siklus (-61,4%). Hitung umur jika tegangan turun 10% ke 180 MPa.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada beban elastis siklus tinggi; regangan plastis dibahas di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Membuka Bab 3 dan melandasi faktor koreksi Marin pada Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi batas ketahanan baja paduan secara buta pada lingkungan korosif.</p>
  </details>
  <details>
  <summary><h3>B. Faktor koreksi batas ketahanan (Marin factors)</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan batas fatik spesimen laboratorium ke kondisi komponen nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas ketahanan terkoreksi S_e untuk komponen lapangan.</p>
  <h4>Poin bahasan</h4><p>Kekasaran permukaan, ukuran penampang, jenis beban, suhu, dan target keandalan seluruhnya menurunkan S_e dari nilai spesimen uji mulus. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>S_e = k_a k_b k_c k_d k_e S_e&#x27;; k_i &lt;= 1 adalah faktor koreksi tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Ambil S_e&#x27; dari uji spesimen. 2. Tentukan tiap faktor k_a sampai k_e sesuai kondisi kerja. 3. Kalikan seluruh faktor untuk memperoleh S_e.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: baja memiliki S_e&#x27; = 350 MPa dengan k_a = 0,80, k_b = 0,85, k_c = 1,00, k_d = 0,95, k_e = 0,814 (keandalan 99%), sehingga S_e = 350 x 0,80 x 0,85 x 1,00 x 0,95 x 0,814 = 184,0 MPa. Hitung S_e jika k_a naik ke 0,92 akibat poles.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada komponen baja; logam non-ferro seperti aluminium tidak memiliki endurance limit sejati.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 3A menuju efek tegangan rata-rata pada Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai S_e&#x27; katalog spesimen poles cermin untuk menghitung umur poros hasil bubut kasar.</p>
  </details>
  <details>
  <summary><h3>C. Efek tegangan rata-rata (kriteria Goodman dan Gerber)</h3></summary>
  <p><strong>Catatan:</strong> Menilai pengaruh tegangan tarik statis terhadap penurunan ketahanan fatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi batas aman kombinasi tegangan rata-rata dan amplitudo.</p>
  <h4>Poin bahasan</h4><p>Tegangan rata-rata tarik mempercepat pembukaan retak mikro sehingga amplitudo tegangan yang diizinkan berkurang. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Goodman: (sigma_a / S_e) + (sigma_m / S_ut) = 1 / n_f; sigma_m: tegangan rata-rata (MPa); S_ut: kekuatan tarik ultimit.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Hitung sigma_a dan sigma_m dari siklus maksimum dan minimum. 2. Substitusi ke persamaan Goodman termodifikasi. 3. Cek apakah n_f &gt;= target.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: S_e = 184 MPa, S_ut = 700 MPa, sigma_a = 90 MPa, sigma_m = 140 MPa. Rasio kiri = 90/184 + 140/700 = 0,489 + 0,200 = 0,689, sehingga n_f = 1/0,689 = 1,45. Hitung n_f bila sigma_m naik ke 210 MPa.</p>
  <h4>Batas Cakupan</h4><p>Goodman bersifat konservatif untuk material ulet; Gerber non-linear cocok untuk data rata-rata.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3B ke aturan kerusakan kumulatif Miner Bab 3D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan tegangan sisa tarik hasil pengelasan sebagai komponen sigma_m.</p>
  </details>
  <details>
  <summary><h3>D. Akumulasi kerusakan Palmgren-Miner</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi umur fatik di bawah spektrum beban berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung fraksi kerusakan total D dari beberapa blok beban.</p>
  <h4>Poin bahasan</h4><p>Setiap blok n_i siklus pada level tegangan i menghabiskan fraksi umur n_i / N_i; kegagalan diperkirakan terjadi saat jumlah D mendekati 1. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>D = sum(n_i / N_i); D_kritis umumnya 0,7 hingga 1,0 tergantung urutan beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Kelompokkan spektrum beban menjadi blok konstan. 2. Cari umur N_i tiap blok dari kurva S-N. 3. Jumlahkan n_i/N_i.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: blok 1 memiliki n_1 = 2x10^5 dari N_1 = 10^6 (D_1 = 0,20) dan blok 2 memiliki n_2 = 3x10^5 dari N_2 = 6x10^5 (D_2 = 0,50). Total D = 0,70; sisa umur pada blok 1 adalah 0,30 x 10^6 = 3x10^5 siklus. Hitung sisa siklus bila D kritis = 0,8.</p>
  <h4>Batas Cakupan</h4><p>Aturan linear ini mengabaikan efek urutan beban tinggi-ke-rendah.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3C ke pengujian blok spektrum pada Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan D = 1,0 selalu pasti padahal variansi aktual berkisar 0,3 sampai 3,0.</p>
  </details>
  <details>
  <summary><h3>E. Rainflow counting untuk sinyal beban acak</h3></summary>
  <p><strong>Catatan:</strong> Mengubah rekaman regangan acak lapangan menjadi histogram siklus amplitudo dan rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan prosedur ekstraksi siklus tertutup untuk input Miner.</p>
  <h4>Poin bahasan</h4><p>Algoritma rainflow mengidentifikasi loop histeresis tertutup sehingga kerusakan energi dari sinyal acak dapat dihitung konsisten. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Matriks rainflow: tabel frekuensi siklus terhadap (sigma_a, sigma_m).</p>
  <h4>Rumus &amp; prosedur</h4><p>1. Saring derau kecil dengan batas ambang. 2. Ekstrak puncak dan lembah lokal. 3. Terapkan pasangan rainflow untuk membangun matriks siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: sinyal 10 menit menghasilkan 120 siklus pada 100 MPa (N = 10^7) dan 15 siklus pada 180 MPa (N = 10^5). Kerusakan 10 menit = 120/10^7 + 15/10^5 = 0,000162, sehingga umur proyeksi = 10 menit / 0,000162 = 61.728 menit (1.029 jam). Hitung ulang jika siklus 180 MPa berlipat dua.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 3; implementasi perangkat lunak rainflow tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menyediakan data input bagi aturan Miner Bab 3D dan uji fatik Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Menghitung siklus hanya dari jumlah perpotongan nol yang meremehkan puncak kecil bermakna.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Fatik Siklus Rendah (LCF) dan Mekanika Retak</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas regangan plastis siklus rendah serta laju perambatan retak Paris.</p>
  <details>
  <summary><h3>A. Hubungan Coffin-Manson untuk LCF</h3></summary>
  <p><strong>Catatan:</strong> Deformasi plastis dominan pada N di bawah 10^4 siklus akibat beban termal atau kejut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis hubungan coffin-manson untuk lcf menggunakan besaran Hubungan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Deformasi plastis dominan pada N di bawah 10^4 siklus akibat beban termal atau kejut. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>epsilon_p/2 = epsilon_f&#x27; (2N_f)^c; c berkisar -0,5 sampai -0,7.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji hubungan coffin-manson untuk lcf: identifikasi kondisi kerja, ukur besaran Coffin, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika epsilon_p/2 = 0,004 menghasilkan 1.000 siklus dengan c = -0,6, menaikkan regangan ke 0,006 memangkas umur menjadi 1.000 x (1,5)^(-1/0,6) = 509 siklus. Hitung pada 0,003.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 4A: mekanisme tunggal dominan pada hubungan coffin-manson untuk lcf tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep Coffin dari &#x27;Bab 3&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Faktor intensitas tegangan K_I&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Hubungan melampaui rentang eksperimen sehingga prediksi Coffin meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Faktor intensitas tegangan K_I</h3></summary>
  <p><strong>Catatan:</strong> Mengukur tingkat konsentrasi medan tegangan di ujung retak tajam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator faktor intensitas tegangan k_i berdasarkan hubungan intensitas dan tegangan.</p>
  <h4>Poin bahasan</h4><p>Mengukur tingkat konsentrasi medan tegangan di ujung retak tajam. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>K_I = Y sigma akar(pi a); satuan MPa*akar(m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Faktor serta intensitas, jalankan kalkulasi tegangan, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pelat Y = 1,0, sigma = 150 MPa, retak a = 2 mm (0,002 m): K_I = 150 x akar(pi x 0,002) = 11,9 MPa*akar(m). Hitung K_I jika retak tumbuh ke 8 mm.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 4B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika intensitas.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Hubungan Coffin-Manson untuk LCF&#x27; (Bab 4) menuju penerapan &#x27;C. Hukum perambatan retak Paris&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Faktor saat mensubstitusi nilai faktor intensitas tegangan k_i ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Hukum perambatan retak Paris</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan laju tumbuh retak per siklus da/dN di wilayah stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak hukum perambatan retak paris terhadap keandalan komponen lewat parameter Hukum.</p>
  <h4>Poin bahasan</h4><p>Memodelkan laju tumbuh retak per siklus da/dN di wilayah stabil. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>da/dN = C (Delta K)^m; C dan m konstanta material.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data perambatan lapangan, transformasikan ke skala rumus hukum perambatan retak paris, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan C = 1x10^-11, m = 3, dan Delta K = 20 MPa*akar(m), da/dN = 1x10^-11 x 8.000 = 8x10^-8 m/siklus (0,08 mm per 1.000 siklus). Hitung laju saat Delta K naik ke 30.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 4C berhenti pada pemodelan hukum perambatan retak paris; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Faktor intensitas tegangan K_I&#x27; dan memasok parameter Hukum untuk &#x27;D. Ukuran retak kritis dan ketangguhan retak K_Ic&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta perambatan generik tanpa menguji apakah kondisi kerja cocok dengan hukum perambatan retak paris.</p>
  </details>
  <details>
  <summary><h3>D. Ukuran retak kritis dan ketangguhan retak K_Ic</h3></summary>
  <p><strong>Catatan:</strong> Menentukan batas panjang retak sebelum patahan getas seketika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi ukuran retak kritis dan ketangguhan retak k_ic untuk mendukung keputusan desain berbasis retak.</p>
  <h4>Poin bahasan</h4><p>Menentukan batas panjang retak sebelum patahan getas seketika. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>a_c = (1/pi) (K_Ic / (Y sigma))^2.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Ukuran, hitung koreksi faktor kritis, dan dokumentasikan deviasi ukuran retak kritis dan ketangguhan retak k_ic bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk K_Ic = 50 MPa*akar(m), Y = 1,12, sigma = 200 MPa: a_c = (1/3,1416)(50/224)^2 = 0,0159 m (15,9 mm). Hitung a_c jika sigma turun ke 150 MPa.</p>
  <h4>Batas Cakupan</h4><p>Bab 4D membatasi bahasan pada ukuran retak kritis dan ketangguhan retak k_ic; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Hukum perambatan retak Paris&#x27;, hasil ukuran retak kritis dan ketangguhan retak k_ic diteruskan langsung guna memodelkan &#x27;E. Filosofi damage tolerance dan interval inspeksi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas kritis untuk semua paduan logam saat mengevaluasi ukuran retak kritis dan ketangguhan retak k_ic.</p>
  </details>
  <details>
  <summary><h3>E. Filosofi damage tolerance dan interval inspeksi</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan jadwal NDT agar retak terdeteksi sebelum mencapai a_c.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman filosofi damage tolerance dan interval inspeksi memakai kriteria tolerance sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menetapkan jadwal NDT agar retak terdeteksi sebelum mencapai a_c. (Smith, 2021, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Interval aman &lt;= N_tumbuh / faktor keamanan (biasanya 2 sampai 4).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Filosofi. 2) Masukkan ke persamaan pada Filosofi damage tolerance dan interval inspeksi. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika retak tumbuh dari batas deteksi NDT 2 mm ke a_c = 16 mm dalam 120.000 siklus, interval inspeksi aman dengan FS = 3 adalah 40.000 siklus. Hitung jika batas NDT 4 mm.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 4E khusus fenomena Filosofi dan damage; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Ukuran retak kritis dan ketangguhan retak K_Ic&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 5&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi filosofi damage tolerance dan interval inspeksi secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Creep dan Deformasi Termal Waktu-Panjang</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan degradasi lambat material di bawah beban tetap pada suhu tinggi.</p>
  <details>
  <summary><h3>A. Kurva creep primer, sekunder, dan tersier</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi laju regangan minimum pada tahap tunak (steady-state).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis kurva creep primer, sekunder, dan tersier menggunakan besaran Kurva secara terukur.</p>
  <h4>Poin bahasan</h4><p>Mengidentifikasi laju regangan minimum pada tahap tunak (steady-state). (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>T_h = T / T_m (suhu homolog, Kelvin); creep signifikan saat T_h &gt; 0,4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji kurva creep primer, sekunder, dan tersier: identifikasi kondisi kerja, ukur besaran creep, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Baja dengan T_m = 1.800 K mengalami creep nyata di atas 0,4 x 1.800 = 720 K (447 C). Hitung ambang T_h untuk aluminium T_m = 933 K.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 5A: mekanisme tunggal dominan pada kurva creep primer, sekunder, dan tersier tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep creep dari &#x27;Bab 4&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Hukum creep Norton (power-law)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Kurva melampaui rentang eksperimen sehingga prediksi creep meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Hukum creep Norton (power-law)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju regangan sekunder terhadap tegangan dan suhu Arrhenius.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator hukum creep norton (power-law) berdasarkan hubungan creep dan Norton.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan laju regangan sekunder terhadap tegangan dan suhu Arrhenius. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>eps_dot = A sigma^n exp(-Q/(R T)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Hukum serta creep, jalankan kalkulasi Norton, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bila n = 5, kenaikan tegangan 20% (1,2^5) mempercepat laju creep sebesar 2,49 kali lipat. Hitung faktor percepatan bila tegangan naik 10%.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 5B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika creep.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Kurva creep primer, sekunder, dan tersier&#x27; (Bab 5) menuju penerapan &#x27;C. Parameter Larson-Miller (LMP)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Hukum saat mensubstitusi nilai hukum creep norton (power-law) ke rumus Elsayed.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Larson-Miller (LMP)</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrapolasi umur creep-rupture jangka panjang dari uji suhu tinggi singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak parameter larson-miller (lmp) terhadap keandalan komponen lewat parameter Parameter.</p>
  <h4>Poin bahasan</h4><p>Mengekstrapolasi umur creep-rupture jangka panjang dari uji suhu tinggi singkat. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>LMP = T (C + log10 t_r) x 10^-3; T dalam Kelvin, t_r jam, C umumnya 20.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Larson lapangan, transformasikan ke skala rumus parameter larson-miller (lmp), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pada T = 900 K dan t_r = 10.000 jam (log = 4), LMP = 900 x 24 x 10^-3 = 21,6. Hitung t_r pada T = 950 K untuk LMP yang sama.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 5C berhenti pada pemodelan parameter larson-miller (lmp); eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Hukum creep Norton (power-law)&#x27; dan memasok parameter Parameter untuk &#x27;D. Relaksasi tegangan pada baut suhu tinggi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Larson generik tanpa menguji apakah kondisi kerja cocok dengan parameter larson-miller (lmp).</p>
  </details>
  <details>
  <summary><h3>D. Relaksasi tegangan pada baut suhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan hilangnya gaya jepit gasket akibat konversi regangan elastis ke creep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi relaksasi tegangan pada baut suhu tinggi untuk mendukung keputusan desain berbasis tegangan.</p>
  <h4>Poin bahasan</h4><p>Memodelkan hilangnya gaya jepit gasket akibat konversi regangan elastis ke creep. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Delta sigma = E x eps_creep.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Relaksasi, hitung koreksi faktor pada, dan dokumentasikan deviasi relaksasi tegangan pada baut suhu tinggi bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Baut baja E = 200 GPa mengalami regangan creep 0,0005, sehingga kehilangan tegangan = 200.000 x 0,0005 = 100 MPa. Hitung sisa preload jika awal 350 MPa.</p>
  <h4>Batas Cakupan</h4><p>Bab 5D membatasi bahasan pada relaksasi tegangan pada baut suhu tinggi; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Parameter Larson-Miller (LMP)&#x27;, hasil relaksasi tegangan pada baut suhu tinggi diteruskan langsung guna memodelkan &#x27;E. Interaksi creep-fatigue pada turbin dan boiler&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas pada untuk semua paduan logam saat mengevaluasi relaksasi tegangan pada baut suhu tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Interaksi creep-fatigue pada turbin dan boiler</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kerusakan fraksi siklus N_i dan fraksi waktu t_j.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman interaksi creep-fatigue pada turbin dan boiler memakai kriteria fatigue sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan kerusakan fraksi siklus N_i dan fraksi waktu t_j. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>D_total = sum(n_i/N_i) + sum(t_j/t_rj) &lt;= D_batas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Interaksi. 2) Masukkan ke persamaan pada Interaksi creep-fatigue pada turbin dan boiler. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika D_fatik = 0,45 dan D_creep = 0,40, total kerusakan 0,85 telah mendekati batas aman 1,0. Hitung sisa fraksi waktu bila D_batas = 0,90.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 5E khusus fenomena Interaksi dan creep; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Relaksasi tegangan pada baut suhu tinggi&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 6&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi interaksi creep-fatigue pada turbin dan boiler secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Keausan Mekanik (Wear-Out) dan Galling</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan hukum Archard, keausan abrasif, adhesif, serta fenomena galling pada kontak logam.</p>
  <details>
  <summary><h3>A. Hukum keausan Archard</h3></summary>
  <p><strong>Catatan:</strong> Menghitung volume material tergerus terhadap beban normal dan jarak luncur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis hukum keausan archard menggunakan besaran Hukum secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menghitung volume material tergerus terhadap beban normal dan jarak luncur. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>V = K (W s) / H; K koefisien aus, W beban (N), s jarak (m), H kekerasan (Pa).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji hukum keausan archard: identifikasi kondisi kerja, ukur besaran keausan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan K = 1x10^-5, W = 100 N, s = 10.000 m, H = 2x10^9 Pa, volume aus V = 5x10^-6 m^3 (5.000 mm^3). Hitung V jika kekerasan H digandakan.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 6A: mekanisme tunggal dominan pada hukum keausan archard tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep keausan dari &#x27;Bab 5&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Keausan abrasif dua-benda dan tiga-benda&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Hukum melampaui rentang eksperimen sehingga prediksi keausan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Keausan abrasif dua-benda dan tiga-benda</h3></summary>
  <p><strong>Catatan:</strong> Membedakan goresan asperitas keras dari partikel kontaminan bebas di pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator keausan abrasif dua-benda dan tiga-benda berdasarkan hubungan abrasif dan benda.</p>
  <h4>Poin bahasan</h4><p>Membedakan goresan asperitas keras dari partikel kontaminan bebas di pelumas. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio kekerasan H_partikel / H_permukaan &gt; 1,2 memicu pemotongan mikro.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Keausan serta abrasif, jalankan kalkulasi benda, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Silika (H ~ 1.100 HV) terhadap baja lunak (H ~ 250 HV) memiliki rasio 4,4 sehingga sangat abrasif. Hitung rasio terhadap baja keras 700 HV.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 6B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika abrasif.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Hukum keausan Archard&#x27; (Bab 6) menuju penerapan &#x27;C. Keausan adhesif dan galling&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Keausan saat mensubstitusi nilai keausan abrasif dua-benda dan tiga-benda ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Keausan adhesif dan galling</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengelasan mikro permukaan logam akibat rusaknya lapisan oksida/pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak keausan adhesif dan galling terhadap keandalan komponen lewat parameter Keausan.</p>
  <h4>Poin bahasan</h4><p>Menjelaskan pengelasan mikro permukaan logam akibat rusaknya lapisan oksida/pelumas. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Indeks PV = tekanan kontak P (MPa) x kecepatan luncur v (m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data adhesif lapangan, transformasikan ke skala rumus keausan adhesif dan galling, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bantalan geser dengan P = 2 MPa dan v = 0,5 m/s memiliki PV = 1,0 MPa*m/s; jika batas material 1,5, margin = 33%. Hitung PV jika kecepatan naik ke 0,9 m/s.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 6C berhenti pada pemodelan keausan adhesif dan galling; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Keausan abrasif dua-benda dan tiga-benda&#x27; dan memasok parameter Keausan untuk &#x27;D. Fretting wear dan fretting fatigue&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta adhesif generik tanpa menguji apakah kondisi kerja cocok dengan keausan adhesif dan galling.</p>
  </details>
  <details>
  <summary><h3>D. Fretting wear dan fretting fatigue</h3></summary>
  <p><strong>Catatan:</strong> Kerusakan akibat gerak osilasi mikro (5 sampai 100 mikrometer) pada sambungan tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi fretting wear dan fretting fatigue untuk mendukung keputusan desain berbasis wear.</p>
  <h4>Poin bahasan</h4><p>Kerusakan akibat gerak osilasi mikro (5 sampai 100 mikrometer) pada sambungan tekan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Energi disipasi kumulatif E_d = sum(mu W delta).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Fretting, hitung koreksi faktor fretting, dan dokumentasikan deviasi fretting wear dan fretting fatigue bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan mu = 0,5, W = 500 N, amplitudo gerak delta = 20 mikrometer per langkah (40 um/siklus), energi per siklus = 0,01 J. Hitung energi untuk 10^6 siklus.</p>
  <h4>Batas Cakupan</h4><p>Bab 6D membatasi bahasan pada fretting wear dan fretting fatigue; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Keausan adhesif dan galling&#x27;, hasil fretting wear dan fretting fatigue diteruskan langsung guna memodelkan &#x27;E. Analisis laju aus untuk prediksi umur&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas fretting untuk semua paduan logam saat mengevaluasi fretting wear dan fretting fatigue.</p>
  </details>
  <details>
  <summary><h3>E. Analisis laju aus untuk prediksi umur</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan batas kelonggaran geometri maksimum menjadi jam operasi hingga overhaul.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman analisis laju aus untuk prediksi umur memakai kriteria untuk sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menerjemahkan batas kelonggaran geometri maksimum menjadi jam operasi hingga overhaul. (Smith, 2021, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>t_umur = Delta h_max / (dh/dt).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Analisis. 2) Masukkan ke persamaan pada Analisis laju aus untuk prediksi umur. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika ketebalan lapisan aus izin 2,0 mm dan laju aus terukur 0,0004 mm/jam, umur komponen = 5.000 jam. Hitung umur jika filtrasi menurunkan laju aus 40%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 6E khusus fenomena Analisis dan laju; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Fretting wear dan fretting fatigue&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 7&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi analisis laju aus untuk prediksi umur secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Korosi dan Penggetasan (Embrittlement)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan mekanisme kimia-elektrokimia sebagai pengurang penampang dan pemicu retak dini.</p>
  <details>
  <summary><h3>A. Korosi seragam dan laju penipisan dinding</h3></summary>
  <p><strong>Catatan:</strong> Menghitung laju korosi dalam mm/tahun dari kehilangan massa kupon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis korosi seragam dan laju penipisan dinding menggunakan besaran Korosi secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menghitung laju korosi dalam mm/tahun dari kehilangan massa kupon. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>CR (mm/yr) = (87,6 W) / (D A T); W mg, D g/cm^3, A cm^2, T jam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji korosi seragam dan laju penipisan dinding: identifikasi kondisi kerja, ukur besaran seragam, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: W = 200 mg, D = 7,85 g/cm^3, A = 10 cm^2, T = 720 jam -&gt; CR = 17.520 / 56.520 = 0,31 mm/tahun. Hitung sisa tebal pipa 6 mm setelah 10 tahun.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 7A: mekanisme tunggal dominan pada korosi seragam dan laju penipisan dinding tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep seragam dari &#x27;Bab 6&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Korosi sumuran (pitting) dan faktor penetrasi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Korosi melampaui rentang eksperimen sehingga prediksi seragam meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Korosi sumuran (pitting) dan faktor penetrasi</h3></summary>
  <p><strong>Catatan:</strong> Bahaya korosi lokal yang menembus dinding jauh sebelum kehilangan massa rata-rata berarti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator korosi sumuran (pitting) dan faktor penetrasi berdasarkan hubungan sumuran dan pitting.</p>
  <h4>Poin bahasan</h4><p>Bahaya korosi lokal yang menembus dinding jauh sebelum kehilangan massa rata-rata berarti. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Pitting factor PF = kedalaman sumur maksimum / rata-rata penipisan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Korosi serta sumuran, jalankan kalkulasi pitting, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika penipisan rata-rata 0,2 mm tetapi sumur terdalam 1,2 mm, PF = 6,0. Hitung waktu tembus dinding 4 mm pada laju lokal tersebut bila laju konstan 5 tahun.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 7B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika sumuran.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Korosi seragam dan laju penipisan dinding&#x27; (Bab 7) menuju penerapan &#x27;C. Stress Corrosion Cracking (SCC)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Korosi saat mensubstitusi nilai korosi sumuran (pitting) dan faktor penetrasi ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Stress Corrosion Cracking (SCC)</h3></summary>
  <p><strong>Catatan:</strong> Sinergi tegangan tarik, lingkungan spesifik, dan material rentan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak stress corrosion cracking (scc) terhadap keandalan komponen lewat parameter Stress.</p>
  <h4>Poin bahasan</h4><p>Sinergi tegangan tarik, lingkungan spesifik, dan material rentan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Ambang K_ISCC adalah intensitas tegangan minimum pemicu retak korosi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Corrosion lapangan, transformasikan ke skala rumus stress corrosion cracking (scc), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Komponen dengan K_ISCC = 12 MPa*akar(m) yang beroperasi pada K_I = 18 MPa*akar(m) akan mengalami perambatan SCC aktif. Hitung persen pengurangan tegangan untuk turun ke 10.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 7C berhenti pada pemodelan stress corrosion cracking (scc); eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Korosi sumuran (pitting) dan faktor penetrasi&#x27; dan memasok parameter Stress untuk &#x27;D. Penggetasan hidrogen (hydrogen embrittlement)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Corrosion generik tanpa menguji apakah kondisi kerja cocok dengan stress corrosion cracking (scc).</p>
  </details>
  <details>
  <summary><h3>D. Penggetasan hidrogen (hydrogen embrittlement)</h3></summary>
  <p><strong>Catatan:</strong> Masuknya atom hidrogen ke kisi baja kekuatan tinggi (&gt; 1.000 MPa) dari pelapisan atau H2S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi penggetasan hidrogen (hydrogen embrittlement) untuk mendukung keputusan desain berbasis hidrogen.</p>
  <h4>Poin bahasan</h4><p>Masuknya atom hidrogen ke kisi baja kekuatan tinggi (&gt; 1.000 MPa) dari pelapisan atau H2S. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Baut kelas 10.9/12.9 memerlukan baking 190-220 C segera pasca electroplating.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Penggetasan, hitung koreksi faktor hydrogen, dan dokumentasikan deviasi penggetasan hidrogen (hydrogen embrittlement) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Baut 12.9 (S_ut = 1.220 MPa) yang tidak dibaking dapat patah tunda pada beban statis 70% S_ut (854 MPa) dalam 24-72 jam. Hitung selisih beban kerja terhadap 854 MPa jika preload 650 MPa.</p>
  <h4>Batas Cakupan</h4><p>Bab 7D membatasi bahasan pada penggetasan hidrogen (hydrogen embrittlement); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Stress Corrosion Cracking (SCC)&#x27;, hasil penggetasan hidrogen (hydrogen embrittlement) diteruskan langsung guna memodelkan &#x27;E. Korosi-fatik gabungan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas hydrogen untuk semua paduan logam saat mengevaluasi penggetasan hidrogen (hydrogen embrittlement).</p>
  </details>
  <details>
  <summary><h3>E. Korosi-fatik gabungan</h3></summary>
  <p><strong>Catatan:</strong> Penurunan drastis umur fatik akibat hilangnya endurance limit baja dalam media garam/air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman korosi-fatik gabungan memakai kriteria gabungan sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Penurunan drastis umur fatik akibat hilangnya endurance limit baja dalam media garam/air. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor degradasi lingkungan k_env menurunkan S_e hingga 50-70%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Korosi. 2) Masukkan ke persamaan pada Korosi-fatik gabungan. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Baja dengan S_e udara = 250 MPa dalam air laut (k_env = 0,4) turun menjadi 100 MPa. Hitung ulang safety factor bila sigma_a = 120 MPa.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 7E khusus fenomena Korosi dan fatik; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Penggetasan hidrogen (hydrogen embrittlement)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 8&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi korosi-fatik gabungan secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Model Stresor Fisika: Arrhenius dan Eyring</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas persamaan akselerasi termal dan multi-stresor sebagai landasan kuantitatif PoF.</p>
  <details>
  <summary><h3>A. Model Arrhenius untuk degradasi termal</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan laju reaksi kimia/oksidasi/penuaan polimer sebagai fungsi suhu absolut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis model arrhenius untuk degradasi termal menggunakan besaran Model secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memodelkan laju reaksi kimia/oksidasi/penuaan polimer sebagai fungsi suhu absolut. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>r(T) = A exp(-E_a / (k_B T)); k_B = 8,617x10^-5 eV/K.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji model arrhenius untuk degradasi termal: identifikasi kondisi kerja, ukur besaran Arrhenius, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan E_a = 0,7 eV, kenaikan suhu dari 300 K (27 C) ke 350 K (77 C) memberi faktor akselerasi AF = exp(0,7/8,617e-5 x (1/300 - 1/350)) = exp(3,87) = 47,8x. Hitung AF ke 330 K.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 8A: mekanisme tunggal dominan pada model arrhenius untuk degradasi termal tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep Arrhenius dari &#x27;Bab 7&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Estimasi energi aktivasi E_a dari data uji&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Model melampaui rentang eksperimen sehingga prediksi Arrhenius meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi energi aktivasi E_a dari data uji</h3></summary>
  <p><strong>Catatan:</strong> Menentukan E_a melalui regresi linear plot Arrhenius ln(umur) versus 1/T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator estimasi energi aktivasi e_a dari data uji berdasarkan hubungan energi dan aktivasi.</p>
  <h4>Poin bahasan</h4><p>Menentukan E_a melalui regresi linear plot Arrhenius ln(umur) versus 1/T. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>E_a = k_B x slope(ln(L) vs 1/T).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Estimasi serta energi, jalankan kalkulasi aktivasi, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika umur pada 100 C (373 K) = 1.000 jam dan pada 125 C (398 K) = 250 jam, E_a = 8,617e-5 x ln(4) / (1/373 - 1/398) = 0,71 eV. Hitung proyeksi umur pada 60 C (333 K).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 8B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika energi.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Model Arrhenius untuk degradasi termal&#x27; (Bab 8) menuju penerapan &#x27;C. Model Eyring untuk dua stresor (suhu dan kelembapan)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Estimasi saat mensubstitusi nilai estimasi energi aktivasi e_a dari data uji ke rumus Nelson.</p>
  </details>
  <details>
  <summary><h3>C. Model Eyring untuk dua stresor (suhu dan kelembapan)</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan termal dengan stresor non-termal seperti kelembapan relatif atau tegangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak model eyring untuk dua stresor (suhu dan kelembapan) terhadap keandalan komponen lewat parameter Model.</p>
  <h4>Poin bahasan</h4><p>Menggabungkan termal dengan stresor non-termal seperti kelembapan relatif atau tegangan. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>L(T, S) = A T^-n exp(E_a/(k_B T)) exp(b S).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Eyring lapangan, transformasikan ke skala rumus model eyring untuk dua stresor (suhu dan kelembapan), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika koefisien kelembapan b = -0,04 per %RH, kenaikan dari 50% RH ke 85% RH memangkas umur sebesar exp(-0,04 x 35) = 0,247 (sekitar seperempat umur). Hitung pada 70% RH.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 8C berhenti pada pemodelan model eyring untuk dua stresor (suhu dan kelembapan); eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Estimasi energi aktivasi E_a dari data uji&#x27; dan memasok parameter Model untuk &#x27;D. Model Inverse Power Law (IPL)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Eyring generik tanpa menguji apakah kondisi kerja cocok dengan model eyring untuk dua stresor (suhu dan kelembapan).</p>
  </details>
  <details>
  <summary><h3>D. Model Inverse Power Law (IPL)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan umur terhadap beban mekanik, tegangan listrik, atau getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi model inverse power law (ipl) untuk mendukung keputusan desain berbasis Inverse.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan umur terhadap beban mekanik, tegangan listrik, atau getaran. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>L(V) = A / V^n; AF = (V_uji / V_pakai)^n.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Model, hitung koreksi faktor Power, dan dokumentasikan deviasi model inverse power law (ipl) bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan eksponen n = 3,5 dan rasio tegangan V_uji / V_pakai = 1,5, faktor akselerasi AF = 1,5^3,5 = 4,13x. Hitung AF jika rasio dinaikkan ke 2,0.</p>
  <h4>Batas Cakupan</h4><p>Bab 8D membatasi bahasan pada model inverse power law (ipl); uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Model Eyring untuk dua stresor (suhu dan kelembapan)&#x27;, hasil model inverse power law (ipl) diteruskan langsung guna memodelkan &#x27;E. Batas validitas ekstrapolasi model stresor&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas Power untuk semua paduan logam saat mengevaluasi model inverse power law (ipl).</p>
  </details>
  <details>
  <summary><h3>E. Batas validitas ekstrapolasi model stresor</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan memaksa suhu di atas titik transisi gelas atau leleh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman batas validitas ekstrapolasi model stresor memakai kriteria ekstrapolasi sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mencegah kesalahan memaksa suhu di atas titik transisi gelas atau leleh. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Hanya valid selama mekanisme kegagalan fisik tetap sama (tidak berubah fase).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Batas. 2) Masukkan ke persamaan pada Batas validitas ekstrapolasi model stresor. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Polimer dengan T_g = 90 C tidak boleh dimodelkan dengan satu E_a tunggal dari 40 C ke 120 C. Hitung selisih suhu aman jika margin T_max &lt;= T_g - 15 C = 75 C.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 8E khusus fenomena Batas dan validitas; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Model Inverse Power Law (IPL)&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 9&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi batas validitas ekstrapolasi model stresor secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Model Jalur Degradasi (Degradation Modeling)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memprediksi umur sebelum kegagalan fungsional terjadi dengan melacak pergeseran parameter kinerja.</p>
  <details>
  <summary><h3>A. Jalur degradasi linear dan eksponensial</h3></summary>
  <p><strong>Catatan:</strong> Menentukan waktu tembus ambang D_crit dari pengukuran berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis jalur degradasi linear dan eksponensial menggunakan besaran Jalur secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menentukan waktu tembus ambang D_crit dari pengukuran berkala. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>D(t) = D_0 + k t (linear); t_f = (D_crit - D_0) / k.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji jalur degradasi linear dan eksponensial: identifikasi kondisi kerja, ukur besaran degradasi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Ketebalan kampas rem D_0 = 12 mm, batas D_crit = 3 mm, laju aus k = 0,0002 mm/km -&gt; t_f = 9 / 0,0002 = 45.000 km. Hitung t_f jika k naik 25%.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 9A: mekanisme tunggal dominan pada jalur degradasi linear dan eksponensial tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep degradasi dari &#x27;Bab 8&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Model Wiener process untuk degradasi stokastik&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Jalur melampaui rentang eksperimen sehingga prediksi degradasi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Model Wiener process untuk degradasi stokastik</h3></summary>
  <p><strong>Catatan:</strong> Menangkap fluktuasi acak drift degradasi dengan gerak Brown.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator model wiener process untuk degradasi stokastik berdasarkan hubungan Wiener dan process.</p>
  <h4>Poin bahasan</h4><p>Menangkap fluktuasi acak drift degradasi dengan gerak Brown. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>D(t) = mu t + sigma B(t); distribusi waktu gagal adalah Inverse Gaussian.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Model serta Wiener, jalankan kalkulasi process, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Drift mu = 0,01 mm/jam, ambang = 10 mm -&gt; MTTF rata-rata = 10 / 0,01 = 1.000 jam. Hitung MTTF bila drift ditekan ke 0,008 mm/jam.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 9B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika Wiener.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Jalur degradasi linear dan eksponensial&#x27; (Bab 9) menuju penerapan &#x27;C. Penentuan ambang kegagalan lunak (soft failure)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Model saat mensubstitusi nilai model wiener process untuk degradasi stokastik ke rumus Elsayed.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan ambang kegagalan lunak (soft failure)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas penurunan efisiensi/output sebagai definisi gagal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penentuan ambang kegagalan lunak (soft failure) terhadap keandalan komponen lewat parameter Penentuan.</p>
  <h4>Poin bahasan</h4><p>Menetapkan batas penurunan efisiensi/output sebagai definisi gagal. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Soft failure terjadi saat kinerja turun di bawah spesifikasi (misal efisiensi di bawah 85%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data ambang lapangan, transformasikan ke skala rumus penentuan ambang kegagalan lunak (soft failure), periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pompa dengan head awal 50 m dinyatakan gagal lunak saat head &lt;= 45 m (-10%). Jika laju drop 0,001 m/jam, umur hingga gagal lunak = 5.000 jam. Hitung pada ambang -15%.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 9C berhenti pada pemodelan penentuan ambang kegagalan lunak (soft failure); eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Model Wiener process untuk degradasi stokastik&#x27; dan memasok parameter Penentuan untuk &#x27;D. Integrasi data degradasi ke kurva keandalan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta ambang generik tanpa menguji apakah kondisi kerja cocok dengan penentuan ambang kegagalan lunak (soft failure).</p>
  </details>
  <details>
  <summary><h3>D. Integrasi data degradasi ke kurva keandalan</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi variasi laju degradasi populasi menjadi estimasi R(t).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi integrasi data degradasi ke kurva keandalan untuk mendukung keputusan desain berbasis data.</p>
  <h4>Poin bahasan</h4><p>Mengonversi variasi laju degradasi populasi menjadi estimasi R(t). (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika k ~ N(mu_k, sigma_k^2), R(t) = Phi((D_crit - D_0 - mu_k t) / (sigma_k t)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Integrasi, hitung koreksi faktor degradasi, dan dokumentasikan deviasi integrasi data degradasi ke kurva keandalan bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Pada t = 40.000 km, D_crit - D_0 = 9 mm, mu_k t = 8 mm, sigma_k t = 0,5 mm -&gt; z = 2,0 (R = 97,7%). Hitung z pada t = 42.000 km.</p>
  <h4>Batas Cakupan</h4><p>Bab 9D membatasi bahasan pada integrasi data degradasi ke kurva keandalan; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Penentuan ambang kegagalan lunak (soft failure)&#x27;, hasil integrasi data degradasi ke kurva keandalan diteruskan langsung guna memodelkan &#x27;E. Keunggulan model degradasi dibanding time-to-failure&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas degradasi untuk semua paduan logam saat mengevaluasi integrasi data degradasi ke kurva keandalan.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan model degradasi dibanding time-to-failure</h3></summary>
  <p><strong>Catatan:</strong> Menghemat waktu dan biaya uji saat produk sangat andal dan minim gagal total.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman keunggulan model degradasi dibanding time-to-failure memakai kriteria degradasi sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menghemat waktu dan biaya uji saat produk sangat andal dan minim gagal total. (Nelson, 2004, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Informasi diperoleh terus-menerus tanpa menunggu unit patah total.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Keunggulan. 2) Masukkan ke persamaan pada Keunggulan model degradasi dibanding time-to-failure. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Uji 500 jam pada 10 unit dapat memprediksi umur 20.000 jam melalui regresi jalur degradasi. Hitung penghematan waktu dibanding uji life-test penuh 20.000 jam (97,5%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 9E khusus fenomena Keunggulan dan model; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Integrasi data degradasi ke kurva keandalan&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 10&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi keunggulan model degradasi dibanding time-to-failure secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mekanisme Kegagalan Berkelanjutan pada Sistem Termomekanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas siklus termal, kejut termal, dan ketidakcocokan ekspansi (CTE mismatch).</p>
  <details>
  <summary><h3>A. Ketidakcocokan koefisien ekspansi termal (CTE mismatch)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung regangan geser pada sambungan dua material berbeda saat suhu berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis ketidakcocokan koefisien ekspansi termal (cte mismatch) menggunakan besaran Ketidakcocokan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menghitung regangan geser pada sambungan dua material berbeda saat suhu berubah. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Delta eps = (alpha_1 - alpha_2) Delta T.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji ketidakcocokan koefisien ekspansi termal (cte mismatch): identifikasi kondisi kerja, ukur besaran koefisien, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Aluminium (23 ppm/C) dan baja (12 ppm/C) dengan Delta T = 100 C menghasilkan Delta eps = 11 x 10^-6 x 100 = 0,0011 (0,11%). Hitung untuk tembaga (17 ppm/C) dan baja.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 10A: mekanisme tunggal dominan pada ketidakcocokan koefisien ekspansi termal (cte mismatch) tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep koefisien dari &#x27;Bab 9&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Fatik termal sambungan solder dan lasan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Ketidakcocokan melampaui rentang eksperimen sehingga prediksi koefisien meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Fatik termal sambungan solder dan lasan</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi umur sambungan menggunakan model Norris-Landzberg termodifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator fatik termal sambungan solder dan lasan berdasarkan hubungan termal dan sambungan.</p>
  <h4>Poin bahasan</h4><p>Memprediksi umur sambungan menggunakan model Norris-Landzberg termodifikasi. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>N_f proportional to (Delta T)^(-1,9) f^(1/3) exp(1414/T_max).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Fatik serta termal, jalankan kalkulasi sambungan, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika Delta T naik dari 60 C ke 90 C (1,5x), faktor umur turun ke (1,5)^(-1,9) = 0,463 (-53,7%). Hitung dampak jika Delta T turun ke 45 C.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 10B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika termal.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Ketidakcocokan koefisien ekspansi termal (CTE mismatch)&#x27; (Bab 10) menuju penerapan &#x27;C. Kejut termal (thermal shock) pada material getas&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Fatik saat mensubstitusi nilai fatik termal sambungan solder dan lasan ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Kejut termal (thermal shock) pada material getas</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi tegangan transien akibat pendinginan mendadak permukaan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak kejut termal (thermal shock) pada material getas terhadap keandalan komponen lewat parameter Kejut.</p>
  <h4>Poin bahasan</h4><p>Evaluasi tegangan transien akibat pendinginan mendadak permukaan panas. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_shock = E alpha Delta T / (1 - nu).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data termal lapangan, transformasikan ke skala rumus kejut termal (thermal shock) pada material getas, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Keramik alumina E = 370 GPa, alpha = 8 ppm/C, nu = 0,22, Delta T = 150 C -&gt; sigma = 569 MPa. Hitung tegangan jika Delta T = 80 C.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 10C berhenti pada pemodelan kejut termal (thermal shock) pada material getas; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Fatik termal sambungan solder dan lasan&#x27; dan memasok parameter Kejut untuk &#x27;D. Delaminasi lapisan pelindung dan coating&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta termal generik tanpa menguji apakah kondisi kerja cocok dengan kejut termal (thermal shock) pada material getas.</p>
  </details>
  <details>
  <summary><h3>D. Delaminasi lapisan pelindung dan coating</h3></summary>
  <p><strong>Catatan:</strong> Tegangan geser antarmuka akibat gradien suhu dan oksidasi termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi delaminasi lapisan pelindung dan coating untuk mendukung keputusan desain berbasis lapisan.</p>
  <h4>Poin bahasan</h4><p>Tegangan geser antarmuka akibat gradien suhu dan oksidasi termal. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Energi pelepasan regangan G meningkat sebanding dengan tebal lapisan h.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Delaminasi, hitung koreksi faktor pelindung, dan dokumentasikan deviasi delaminasi lapisan pelindung dan coating bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menggandakan ketebalan coating dari 0,1 mm ke 0,2 mm menggandakan energi pemicu delaminasi G. Hitung batas tebal aman bila G_crit terlampaui di 0,18 mm.</p>
  <h4>Batas Cakupan</h4><p>Bab 10D membatasi bahasan pada delaminasi lapisan pelindung dan coating; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Kejut termal (thermal shock) pada material getas&#x27;, hasil delaminasi lapisan pelindung dan coating diteruskan langsung guna memodelkan &#x27;E. Pengendalian siklus termal lewat manajemen panas&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas pelindung untuk semua paduan logam saat mengevaluasi delaminasi lapisan pelindung dan coating.</p>
  </details>
  <details>
  <summary><h3>E. Pengendalian siklus termal lewat manajemen panas</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan amplitudo Delta T untuk memperpanjang umur komponen elektronik/mekanik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman pengendalian siklus termal lewat manajemen panas memakai kriteria termal sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menurunkan amplitudo Delta T untuk memperpanjang umur komponen elektronik/mekanik. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Menurunkan Delta T sebesar 20% dapat menggandakan umur fatik termal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Pengendalian. 2) Masukkan ke persamaan pada Pengendalian siklus termal lewat manajemen panas. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Komponen dengan umur 10.000 siklus pada Delta T = 80 C; reduksi ke 64 C (-20%) meningkatkan umur menjadi 10.000 x (0,8)^(-1,9) = 15.280 siklus. Hitung pada Delta T = 50 C.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 10E khusus fenomena Pengendalian dan siklus; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Delaminasi lapisan pelindung dan coating&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 11&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi pengendalian siklus termal lewat manajemen panas secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Derating dan Design Margin</h2></summary>
<p><strong>Catatan:</strong> Bab ini menetapkan aturan praktis pengurangan rasio beban operasi terhadap rating katalog demi keandalan.</p>
  <details>
  <summary><h3>A. Prinsip dasar derating mekanik dan termal</h3></summary>
  <p><strong>Catatan:</strong> Mengoperasikan komponen di bawah 60-80% rating maksimum guna menurunkan laju degradasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis prinsip dasar derating mekanik dan termal menggunakan besaran Prinsip secara terukur.</p>
  <h4>Poin bahasan</h4><p>Mengoperasikan komponen di bawah 60-80% rating maksimum guna menurunkan laju degradasi. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor derating DF = beban operasi / rating katalog.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji prinsip dasar derating mekanik dan termal: identifikasi kondisi kerja, ukur besaran dasar, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bantalan dengan rating beban dinamis C = 20 kN dioperasikan pada 10 kN (DF = 0,5) memiliki umur relatif lebih panjang dibanding DF = 0,8. Hitung rasio beban 0,8 terhadap 0,5.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 11A: mekanisme tunggal dominan pada prinsip dasar derating mekanik dan termal tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep dasar dari &#x27;Bab 10&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Derating suhu pada komponen elastomer dan elektronik&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Prinsip melampaui rentang eksperimen sehingga prediksi dasar meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Derating suhu pada komponen elastomer dan elektronik</h3></summary>
  <p><strong>Catatan:</strong> Aturan penurunan rating daya seiring kenaikan suhu lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator derating suhu pada komponen elastomer dan elektronik berdasarkan hubungan suhu dan pada.</p>
  <h4>Poin bahasan</h4><p>Aturan penurunan rating daya seiring kenaikan suhu lingkungan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu kerja maksimum T_derated = T_max - margin (biasanya 15-25 C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Derating serta suhu, jalankan kalkulasi pada, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Kapasitor berating 105 C dioperasikan di 80 C memiliki margin 25 C; menurut aturan 10 C Arrhenius, umur meningkat 2^2,5 = 5,66 kali lipat. Hitung pada suhu 65 C.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 11B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika suhu.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Prinsip dasar derating mekanik dan termal&#x27; (Bab 11) menuju penerapan &#x27;C. Derating daya dan kecepatan pada sistem transmisi&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Derating saat mensubstitusi nilai derating suhu pada komponen elastomer dan elektronik ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Derating daya dan kecepatan pada sistem transmisi</h3></summary>
  <p><strong>Catatan:</strong> Memperhitungkan beban kejut tak terduga dengan faktor layanan (service factor).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak derating daya dan kecepatan pada sistem transmisi terhadap keandalan komponen lewat parameter Derating.</p>
  <h4>Poin bahasan</h4><p>Memperhitungkan beban kejut tak terduga dengan faktor layanan (service factor). (O&#x27;Connor &amp; Kleyner, 2025, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Rating dipilih &gt;= daya nominal x SF (SF = 1,25 sampai 2,0).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data daya lapangan, transformasikan ke skala rumus derating daya dan kecepatan pada sistem transmisi, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Motor 15 kW menggerakkan crusher berbeban kejut (SF = 1,75) membutuhkan gearbox rating minimal 26,25 kW (pilih standar 30 kW). Hitung untuk konveyor mulus SF = 1,25.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 11C berhenti pada pemodelan derating daya dan kecepatan pada sistem transmisi; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Derating suhu pada komponen elastomer dan elektronik&#x27; dan memasok parameter Derating untuk &#x27;D. Optimalisasi biaya versus margin derating&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta daya generik tanpa menguji apakah kondisi kerja cocok dengan derating daya dan kecepatan pada sistem transmisi.</p>
  </details>
  <details>
  <summary><h3>D. Optimalisasi biaya versus margin derating</h3></summary>
  <p><strong>Catatan:</strong> Menghindari over-engineering berlebihan yang menaikkan bobot dan harga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi optimalisasi biaya versus margin derating untuk mendukung keputusan desain berbasis biaya.</p>
  <h4>Poin bahasan</h4><p>Menghindari over-engineering berlebihan yang menaikkan bobot dan harga. (Smith, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Titik optimum meminimalkan biaya awal + biaya garansi/kegagalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Optimalisasi, hitung koreksi faktor versus, dan dokumentasikan deviasi optimalisasi biaya versus margin derating bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika menaikkan DF margin menurunkan risiko gagal dari 5% ke 1% pada biaya garansi Rp10 juta/unit, penghematan harapan = Rp400 ribu/unit. Hitung titik impas biaya tambahan.</p>
  <h4>Batas Cakupan</h4><p>Bab 11D membatasi bahasan pada optimalisasi biaya versus margin derating; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Derating daya dan kecepatan pada sistem transmisi&#x27;, hasil optimalisasi biaya versus margin derating diteruskan langsung guna memodelkan &#x27;E. Dokumentasi matriks derating dalam tinjauan desain&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas versus untuk semua paduan logam saat mengevaluasi optimalisasi biaya versus margin derating.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi matriks derating dalam tinjauan desain</h3></summary>
  <p><strong>Catatan:</strong> Menjadikan kepatuhan derating sebagai gerbang wajib design review.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman dokumentasi matriks derating dalam tinjauan desain memakai kriteria derating sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menjadikan kepatuhan derating sebagai gerbang wajib design review. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap deviasi DF &gt; batas wajib memiliki analisis justifikasi tertulis.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Dokumentasi. 2) Masukkan ke persamaan pada Dokumentasi matriks derating dalam tinjauan desain. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 20 komponen kritis, jika 18 memenuhi DF &lt;= 0,75 dan 2 berada di 0,85, tingkat kepatuhan awal = 90%. Hitung berapa komponen tambahan harus diperbaiki untuk mencapai 100%.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 11E khusus fenomena Dokumentasi dan matriks; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Optimalisasi biaya versus margin derating&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 12&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi dokumentasi matriks derating dalam tinjauan desain secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Pengantar HALT dari Sudut Mekanisme Fisika</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas dasar fisika batas kerusakan untuk HALT tanpa mengambil alih prosedur uji milik Buku 06.</p>
  <details>
  <summary><h3>A. Konsep margin operasi vs batas kerusakan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan batas spesifikasi, batas operasi (OL), dan batas destruksi (DL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis konsep margin operasi vs batas kerusakan menggunakan besaran Konsep secara terukur.</p>
  <h4>Poin bahasan</h4><p>Membedakan batas spesifikasi, batas operasi (OL), dan batas destruksi (DL). (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>OL (operating limit): kinerja gagal reversibel; DL (destruct limit): rusak permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji konsep margin operasi vs batas kerusakan: identifikasi kondisi kerja, ukur besaran margin, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Produk spesifikasinya 0-50 C, mengalami error sementara di 75 C (OL), dan solder meleleh di 120 C (DL), sehingga margin termal atas = 25 C ke OL. Hitung margin ke DL.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 12A: mekanisme tunggal dominan pada konsep margin operasi vs batas kerusakan tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep margin dari &#x27;Bab 11&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Rasionalisasi stres bertahap (step-stress)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Konsep melampaui rentang eksperimen sehingga prediksi margin meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Rasionalisasi stres bertahap (step-stress)</h3></summary>
  <p><strong>Catatan:</strong> Menemukan titik terlemah desain lebih cepat dengan menaikkan stres melampaui batas spek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator rasionalisasi stres bertahap (step-stress) berdasarkan hubungan stres dan bertahap.</p>
  <h4>Poin bahasan</h4><p>Menemukan titik terlemah desain lebih cepat dengan menaikkan stres melampaui batas spek. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Bukan untuk menghitung MTBF, melainkan memicu kegagalan tersembunyi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Rasionalisasi serta stres, jalankan kalkulasi bertahap, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Tangga suhu 60, 70, 80, 90, 100 C menghemat waktu hingga 80% dibanding menunggu gagal di 50 C. Hitung jumlah jam jika tiap tahap berlangsung 4 jam (20 jam total).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 12B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika stres.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Konsep margin operasi vs batas kerusakan&#x27; (Bab 12) menuju penerapan &#x27;C. Pemisahan cacat desain vs kelemahan intrinsik material&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Rasionalisasi saat mensubstitusi nilai rasionalisasi stres bertahap (step-stress) ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan cacat desain vs kelemahan intrinsik material</h3></summary>
  <p><strong>Catatan:</strong> Menilai apakah kegagalan di atas spek merupakan peluang peningkatan mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak pemisahan cacat desain vs kelemahan intrinsik material terhadap keandalan komponen lewat parameter Pemisahan.</p>
  <h4>Poin bahasan</h4><p>Menilai apakah kegagalan di atas spek merupakan peluang peningkatan mudah. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Jika retak terjadi akibat fillet terlalu tajam, perbesar radius sebelum produksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data cacat lapangan, transformasikan ke skala rumus pemisahan cacat desain vs kelemahan intrinsik material, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Memperbaiki satu titik lemah menaikkan DL getaran dari 20 Grms ke 35 Grms (+75%). Hitung margin baru jika batas spek getaran 5 Grms.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 12C berhenti pada pemodelan pemisahan cacat desain vs kelemahan intrinsik material; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Rasionalisasi stres bertahap (step-stress)&#x27; dan memasok parameter Pemisahan untuk &#x27;D. Integrasi temuan PoF ke rencana uji Buku 06&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta cacat generik tanpa menguji apakah kondisi kerja cocok dengan pemisahan cacat desain vs kelemahan intrinsik material.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi temuan PoF ke rencana uji Buku 06</h3></summary>
  <p><strong>Catatan:</strong> Menyalurkan hipotesis mekanisme fisik agar profil chamber ALT/HALT tepat sasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi integrasi temuan pof ke rencana uji buku 06 untuk mendukung keputusan desain berbasis temuan.</p>
  <h4>Poin bahasan</h4><p>Menyalurkan hipotesis mekanisme fisik agar profil chamber ALT/HALT tepat sasaran. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Korelasi antara stresor dominan dan respons komponen kritis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Integrasi, hitung koreksi faktor rencana, dan dokumentasikan deviasi integrasi temuan pof ke rencana uji buku 06 bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika analisis PoF menunjukkan fatik termal dominan, uji difokuskan pada laju ramp suhu 40 C/menit. Hitung waktu tempuh perubahan -40 C ke +120 C (4 menit).</p>
  <h4>Batas Cakupan</h4><p>Bab 12D membatasi bahasan pada integrasi temuan pof ke rencana uji buku 06; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Pemisahan cacat desain vs kelemahan intrinsik material&#x27;, hasil integrasi temuan pof ke rencana uji buku 06 diteruskan langsung guna memodelkan &#x27;E. Batas cakupan PoF terhadap eksekusi HALT/HASS&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas rencana untuk semua paduan logam saat mengevaluasi integrasi temuan pof ke rencana uji buku 06.</p>
  </details>
  <details>
  <summary><h3>E. Batas cakupan PoF terhadap eksekusi HALT/HASS</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa jadwal produksi, screening, dan ukuran sampel ada di Buku 06.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman batas cakupan pof terhadap eksekusi halt/hass memakai kriteria terhadap sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menegaskan bahwa jadwal produksi, screening, dan ukuran sampel ada di Buku 06. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>PoF menyediakan model sebab-akibat fisik; Buku 06 mengeksekusi rencana uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Batas. 2) Masukkan ke persamaan pada Batas cakupan PoF terhadap eksekusi HALT/HASS. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Daftar periksa 5 parameter fisik (E_a, n, S_e, K_Ic, T_g) diserahkan ke tim uji. Hitung persentase kesiapan jika 4 parameter sudah terverifikasi (80%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 12E khusus fenomena Batas dan cakupan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Integrasi temuan PoF ke rencana uji Buku 06&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 13&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi batas cakupan pof terhadap eksekusi halt/hass secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Analisis Ketidakpastian dalam Model PoF</h2></summary>
<p><strong>Catatan:</strong> Bab ini kuantifikasi ketidakpastian parameter material, beban, dan penyederhanaan model fisik.</p>
  <details>
  <summary><h3>A. Ketidakpastian aleatorik versus epistemik</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan variasi acak intrinsik dari kurangnya pengetahuan atau data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis ketidakpastian aleatorik versus epistemik menggunakan besaran Ketidakpastian secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memisahkan variasi acak intrinsik dari kurangnya pengetahuan atau data. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Aleatorik tak dapat dihapus oleh tambahan data; epistemik berkurang lewat uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji ketidakpastian aleatorik versus epistemik: identifikasi kondisi kerja, ukur besaran aleatorik, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Sebaran kekuatan baja +/- 5% bersifat aleatorik, sedangkan ketidakpastian nilai eksponen Paris m antara 2,8 dan 3,2 bersifat epistemik. Hitung rentang da/dN pada Delta K = 10 untuk m = 2,8 vs 3,2.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 13A: mekanisme tunggal dominan pada ketidakpastian aleatorik versus epistemik tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep aleatorik dari &#x27;Bab 12&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Propagasi galat melalui ekspansi Taylor&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Ketidakpastian melampaui rentang eksperimen sehingga prediksi aleatorik meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Propagasi galat melalui ekspansi Taylor</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan variansi keluaran umur dari variansi variabel masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator propagasi galat melalui ekspansi taylor berdasarkan hubungan galat dan melalui.</p>
  <h4>Poin bahasan</h4><p>Memperkirakan variansi keluaran umur dari variansi variabel masukan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>sigma_y^2 = sum((dy/dx_i)^2 sigma_xi^2).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Propagasi serta galat, jalankan kalkulasi melalui, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika umur L = A / V^n dengan sigma_V/V = 5% dan n = 3, simpangan relatif umur = 3 x 5% = 15%. Hitung jika n = 4.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 13B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika galat.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Ketidakpastian aleatorik versus epistemik&#x27; (Bab 13) menuju penerapan &#x27;C. Simulasi Monte Carlo untuk prediksi umur&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Propagasi saat mensubstitusi nilai propagasi galat melalui ekspansi taylor ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Simulasi Monte Carlo untuk prediksi umur</h3></summary>
  <p><strong>Catatan:</strong> Mengacak ribuan sampel input untuk memperoleh distribusi probabilistik umur komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak simulasi monte carlo untuk prediksi umur terhadap keandalan komponen lewat parameter Simulasi.</p>
  <h4>Poin bahasan</h4><p>Mengacak ribuan sampel input untuk memperoleh distribusi probabilistik umur komponen. (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>N_sim &gt;= 10.000 iterasi untuk kestabilan persentil B10.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data Monte lapangan, transformasikan ke skala rumus simulasi monte carlo untuk prediksi umur, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 10.000 simulasi, bila kegagalan ke-1.000 terjadi di 8.400 jam, maka estimasi B10 = 8.400 jam. Hitung posisi indeks untuk persentil B1.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 13C berhenti pada pemodelan simulasi monte carlo untuk prediksi umur; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Propagasi galat melalui ekspansi Taylor&#x27; dan memasok parameter Simulasi untuk &#x27;D. Validasi model terhadap hasil uji fisik terbatas&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta Monte generik tanpa menguji apakah kondisi kerja cocok dengan simulasi monte carlo untuk prediksi umur.</p>
  </details>
  <details>
  <summary><h3>D. Validasi model terhadap hasil uji fisik terbatas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan pita prediksi model PoF terhadap titik data prototipe nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi validasi model terhadap hasil uji fisik terbatas untuk mendukung keputusan desain berbasis model.</p>
  <h4>Poin bahasan</h4><p>Membandingkan pita prediksi model PoF terhadap titik data prototipe nyata. (Nelson, 2004, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Model valid bila &gt; 90% data uji berada dalam interval prediksi 95%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Validasi, hitung koreksi faktor terhadap, dan dokumentasikan deviasi validasi model terhadap hasil uji fisik terbatas bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 12 spesimen uji, 11 titik jatuh dalam pita prediksi (91,7%). Hitung berapa persen jika hanya 9 titik yang masuk.</p>
  <h4>Batas Cakupan</h4><p>Bab 13D membatasi bahasan pada validasi model terhadap hasil uji fisik terbatas; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Simulasi Monte Carlo untuk prediksi umur&#x27;, hasil validasi model terhadap hasil uji fisik terbatas diteruskan langsung guna memodelkan &#x27;E. Pelaporan rentang umur B10 dan interval kepercayaan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas terhadap untuk semua paduan logam saat mengevaluasi validasi model terhadap hasil uji fisik terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Pelaporan rentang umur B10 dan interval kepercayaan</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan hasil prediksi sebagai rentang probabilistik, bukan angka tunggal pasti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman pelaporan rentang umur b10 dan interval kepercayaan memakai kriteria umur sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menyajikan hasil prediksi sebagai rentang probabilistik, bukan angka tunggal pasti. (Elsayed, 2021, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Hindari klaim &#x27;umur tepat 10.000 jam&#x27;; gunakan &#x27;B10 = 8.500 jam pada CI 90%&#x27;.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Pelaporan. 2) Masukkan ke persamaan pada Pelaporan rentang umur B10 dan interval kepercayaan. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Rasio B50/B10 untuk Weibull beta = 3 adalah (ln 2 / -ln 0,9)^(1/3) = 1,87. Hitung B50 jika B10 = 5.000 jam (9.350 jam).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 13E khusus fenomena Pelaporan dan rentang; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Validasi model terhadap hasil uji fisik terbatas&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 14&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi pelaporan rentang umur b10 dan interval kepercayaan secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Studi Kasus PoF 1: Poros dan Bantalan Mesin Rotasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan rangkaian PoF secara utuh pada sistem poros penggerak industri.</p>
  <details>
  <summary><h3>A. Profil beban dan identifikasi situs kritis poros</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kombinasi torsi dan lentur putar pada bahu poros roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis profil beban dan identifikasi situs kritis poros menggunakan besaran Profil secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memetakan kombinasi torsi dan lentur putar pada bahu poros roda gigi. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan ekuivalen von Mises menggabungkan lentur dan torsi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji profil beban dan identifikasi situs kritis poros: identifikasi kondisi kerja, ukur besaran beban, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: sigma_a = 120 MPa (lentur), tau_m = 60 MPa (torsi) -&gt; sigma_m = akar(3) x 60 = 103,9 MPa. Hitung rasio Goodman jika S_e = 200, S_ut = 700.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 14A: mekanisme tunggal dominan pada profil beban dan identifikasi situs kritis poros tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep beban dari &#x27;Bab 13&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Prediksi umur lelah bantalan gelinding (ISO 281)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Profil melampaui rentang eksperimen sehingga prediksi beban meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Prediksi umur lelah bantalan gelinding (ISO 281)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung umur L10 akibat kelelahan kontak Hertzian bawah permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator prediksi umur lelah bantalan gelinding (iso 281) berdasarkan hubungan umur dan lelah.</p>
  <h4>Poin bahasan</h4><p>Menghitung umur L10 akibat kelelahan kontak Hertzian bawah permukaan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>L10 = (C / P)^p juta putaran; p = 3 untuk bola, 10/3 untuk rol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Prediksi serta umur, jalankan kalkulasi lelah, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bantalan bola C = 30 kN, beban P = 6 kN -&gt; L10 = 5^3 = 125 juta putaran (pada 1.000 rpm = 2.083 jam). Hitung L10 jika P turun ke 5 kN.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 14B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika umur.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Profil beban dan identifikasi situs kritis poros&#x27; (Bab 14) menuju penerapan &#x27;C. Evaluasi fillet dan tegangan sisa shot peening&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Prediksi saat mensubstitusi nilai prediksi umur lelah bantalan gelinding (iso 281) ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Evaluasi fillet dan tegangan sisa shot peening</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan risiko retak fatik dengan memperbesar radius dan memberi tegangan sisa tekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak evaluasi fillet dan tegangan sisa shot peening terhadap keandalan komponen lewat parameter Evaluasi.</p>
  <h4>Poin bahasan</h4><p>Menurunkan risiko retak fatik dengan memperbesar radius dan memberi tegangan sisa tekan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan tekan permukaan mengurangi sigma_m efektif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data fillet lapangan, transformasikan ke skala rumus evaluasi fillet dan tegangan sisa shot peening, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Memperbesar radius fillet dari 1 mm ke 3 mm menurunkan K_t dari 2,5 ke 1,7 (-32%). Hitung penurunan tegangan lokal dari 250 MPa.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 14C berhenti pada pemodelan evaluasi fillet dan tegangan sisa shot peening; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Prediksi umur lelah bantalan gelinding (ISO 281)&#x27; dan memasok parameter Evaluasi untuk &#x27;D. Dampak kontaminasi oli terhadap umur bantalan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta fillet generik tanpa menguji apakah kondisi kerja cocok dengan evaluasi fillet dan tegangan sisa shot peening.</p>
  </details>
  <details>
  <summary><h3>D. Dampak kontaminasi oli terhadap umur bantalan</h3></summary>
  <p><strong>Catatan:</strong> Faktor penyesuaian kebersihan oli eta_c pada persamaan umur termodifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi dampak kontaminasi oli terhadap umur bantalan untuk mendukung keputusan desain berbasis kontaminasi.</p>
  <h4>Poin bahasan</h4><p>Faktor penyesuaian kebersihan oli eta_c pada persamaan umur termodifikasi. (Smith, 2021, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Partikel padat di atas 5 mikrometer memicu lekukan dan fatik permukaan dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Dampak, hitung koreksi faktor terhadap, dan dokumentasikan deviasi dampak kontaminasi oli terhadap umur bantalan bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika eta_c turun dari 0,8 menjadi 0,3 akibat filter tersumbat, umur bantalan anjlok 62,5%. Hitung umur baru dari 4.000 jam.</p>
  <h4>Batas Cakupan</h4><p>Bab 14D membatasi bahasan pada dampak kontaminasi oli terhadap umur bantalan; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Evaluasi fillet dan tegangan sisa shot peening&#x27;, hasil dampak kontaminasi oli terhadap umur bantalan diteruskan langsung guna memodelkan &#x27;E. Rekomendasi modifikasi desain berbasis PoF&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas terhadap untuk semua paduan logam saat mengevaluasi dampak kontaminasi oli terhadap umur bantalan.</p>
  </details>
  <details>
  <summary><h3>E. Rekomendasi modifikasi desain berbasis PoF</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar perubahan prioritas berdasarkan dampak umur per satuan biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman rekomendasi modifikasi desain berbasis pof memakai kriteria desain sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menyusun daftar perubahan prioritas berdasarkan dampak umur per satuan biaya. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan geometri ringan sering mengalahkan penggantian material mahal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Rekomendasi. 2) Masukkan ke persamaan pada Rekomendasi modifikasi desain berbasis PoF. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Menambah shot peening menaikkan B10 dari 2.000 ke 3.600 jam (+80%) dengan biaya hanya +5%. Hitung rasio biaya terhadap kenaikan umur.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 14E khusus fenomena Rekomendasi dan modifikasi; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Dampak kontaminasi oli terhadap umur bantalan&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 15&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi rekomendasi modifikasi desain berbasis pof secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Studi Kasus PoF 2: Modul Elektronik Daya dan Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan analisis degradasi termomekanik pada IGBT/PCB kendaraan listrik dan mesin industri.</p>
  <details>
  <summary><h3>A. Profil misi siklus daya dan suhu junction</h3></summary>
  <p><strong>Catatan:</strong> Merekam lonjakan arus kerja dan kenaikan suhu T_j selama akselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis profil misi siklus daya dan suhu junction menggunakan besaran Profil secara terukur.</p>
  <h4>Poin bahasan</h4><p>Merekam lonjakan arus kerja dan kenaikan suhu T_j selama akselerasi. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Delta T_j = P_loss x R_th(j-c).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji profil misi siklus daya dan suhu junction: identifikasi kondisi kerja, ukur besaran misi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: P_loss = 50 W, R_th = 0,8 C/W -&gt; kenaikan Delta T_j = 40 C di atas suhu casing 60 C (T_j = 100 C). Hitung T_j jika pasta termal mengering sehingga R_th menjadi 1,2 C/W.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 15A: mekanisme tunggal dominan pada profil misi siklus daya dan suhu junction tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep misi dari &#x27;Bab 14&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Fatik kawat ikat (bond wire lift-off)&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Profil melampaui rentang eksperimen sehingga prediksi misi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Fatik kawat ikat (bond wire lift-off)</h3></summary>
  <p><strong>Catatan:</strong> Akibat siklus daya tinggi yang memicu geseran berulang antara kawat aluminium dan die silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator fatik kawat ikat (bond wire lift-off) berdasarkan hubungan kawat dan ikat.</p>
  <h4>Poin bahasan</h4><p>Akibat siklus daya tinggi yang memicu geseran berulang antara kawat aluminium dan die silikon. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Bayerer menghubungkan N_f terhadap Delta T_j dan suhu minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Fatik serta kawat, jalankan kalkulasi ikat, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Penurunan Delta T_j dari 80 C ke 60 C meningkatkan umur siklus bond wire kira-kira 3 sampai 4 kali lipat. Hitung penghematan penggantian modul selama 10 tahun jika siklus 100.000/tahun.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 15B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika kawat.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Profil misi siklus daya dan suhu junction&#x27; (Bab 15) menuju penerapan &#x27;C. Delaminasi solder baseplate akibat penuaan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Fatik saat mensubstitusi nilai fatik kawat ikat (bond wire lift-off) ke rumus O&#x27;Connor &amp; Kleyner.</p>
  </details>
  <details>
  <summary><h3>C. Delaminasi solder baseplate akibat penuaan</h3></summary>
  <p><strong>Catatan:</strong> Peningkatan resistansi termal secara bertahap menaikkan T_j semakin cepat (feedback loop).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak delaminasi solder baseplate akibat penuaan terhadap keandalan komponen lewat parameter Delaminasi.</p>
  <h4>Poin bahasan</h4><p>Peningkatan resistansi termal secara bertahap menaikkan T_j semakin cepat (feedback loop). (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria gagal umum: kenaikan R_th &gt;= 20% atau V_ce(sat) &gt;= 5%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data solder lapangan, transformasikan ke skala rumus delaminasi solder baseplate akibat penuaan, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika R_th awal 0,50 C/W, ambang gagal adalah 0,60 C/W. Bila laju naik 0,00002 C/W per siklus, umur = 5.000 siklus. Hitung pada ambang 25%.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 15C berhenti pada pemodelan delaminasi solder baseplate akibat penuaan; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Fatik kawat ikat (bond wire lift-off)&#x27; dan memasok parameter Delaminasi untuk &#x27;D. Elektromigrasi dan kegagalan korosi jalur PCB&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta solder generik tanpa menguji apakah kondisi kerja cocok dengan delaminasi solder baseplate akibat penuaan.</p>
  </details>
  <details>
  <summary><h3>D. Elektromigrasi dan kegagalan korosi jalur PCB</h3></summary>
  <p><strong>Catatan:</strong> Model Black untuk kerapatan arus tinggi pada konduktor mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi elektromigrasi dan kegagalan korosi jalur pcb untuk mendukung keputusan desain berbasis kegagalan.</p>
  <h4>Poin bahasan</h4><p>Model Black untuk kerapatan arus tinggi pada konduktor mikro. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>MTTF = A J^(-n) exp(E_a / (k_B T)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Elektromigrasi, hitung koreksi faktor korosi, dan dokumentasikan deviasi elektromigrasi dan kegagalan korosi jalur pcb bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dengan n = 2, menaikkan kerapatan arus J sebesar 50% (1,5x) memangkas umur elektromigrasi ke 1/2,25 = 44%. Hitung bila J diturunkan 20%.</p>
  <h4>Batas Cakupan</h4><p>Bab 15D membatasi bahasan pada elektromigrasi dan kegagalan korosi jalur pcb; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Delaminasi solder baseplate akibat penuaan&#x27;, hasil elektromigrasi dan kegagalan korosi jalur pcb diteruskan langsung guna memodelkan &#x27;E. Strategi mitigasi termal terukur&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas korosi untuk semua paduan logam saat mengevaluasi elektromigrasi dan kegagalan korosi jalur pcb.</p>
  </details>
  <details>
  <summary><h3>E. Strategi mitigasi termal terukur</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan material antarmuka dan heatsink untuk mempertahankan T_j di bawah ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman strategi mitigasi termal terukur memakai kriteria termal sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Pemilihan material antarmuka dan heatsink untuk mempertahankan T_j di bawah ambang. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Batas target derating T_j &lt;= 0,8 x T_j,max.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Strategi. 2) Masukkan ke persamaan pada Strategi mitigasi termal terukur. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk T_j,max = 150 C, target desain = 120 C. Jika saat ini 132 C, perlu penurunan R_th minimal 12/50 = 0,24 C/W pada P_loss = 50 W. Hitung pada P_loss = 60 W.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 15E khusus fenomena Strategi dan mitigasi; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Elektromigrasi dan kegagalan korosi jalur PCB&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 16&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi strategi mitigasi termal terukur secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Penerapan Physics of Failure</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum jebakan analisis PoF agar insinyur tidak tersesat oleh model terlalu rumit atau asumsi keliru.</p>
  <details>
  <summary><h3>A. Mengabaikan variasi manufaktur dan cacat produksi</h3></summary>
  <p><strong>Catatan:</strong> Model PoF mengasumsikan geometri nominal mulus padahal cacat pabrik sering dominan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis mengabaikan variasi manufaktur dan cacat produksi menggunakan besaran Mengabaikan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Model PoF mengasumsikan geometri nominal mulus padahal cacat pabrik sering dominan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu sertakan sebaran toleransi dimensi dalam analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji mengabaikan variasi manufaktur dan cacat produksi: identifikasi kondisi kerja, ukur besaran variasi, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Cacat goresan 0,2 mm pada poros dapat memangkas umur fatik hingga 40% dari prediksi mulus. Hitung umur aktual jika prediksi nominal 100.000 jam.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 16A: mekanisme tunggal dominan pada mengabaikan variasi manufaktur dan cacat produksi tanpa efek interaksi di luar data O&#x27;Connor &amp; Kleyner.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep variasi dari &#x27;Bab 15&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Memakai konstanta literatur tanpa kalibrasi material lokal&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Mengabaikan melampaui rentang eksperimen sehingga prediksi variasi meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Memakai konstanta literatur tanpa kalibrasi material lokal</h3></summary>
  <p><strong>Catatan:</strong> Konstanta E_a, C, m, dan S_e berbeda tajam antar pemasok dan perlakuan panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator memakai konstanta literatur tanpa kalibrasi material lokal berdasarkan hubungan konstanta dan literatur.</p>
  <h4>Poin bahasan</h4><p>Konstanta E_a, C, m, dan S_e berbeda tajam antar pemasok dan perlakuan panas. (Nelson, 2004, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Kalibrasi dengan minimal 3-6 spesimen uji bila margin desain sempit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Memakai serta konstanta, jalankan kalkulasi literatur, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Variasi nilai C hukum Paris sebesar 2x langsung mengubah prediksi umur menjadi setengah atau dua kali lipat. Hitung rentang umur dari 10.000 jam.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 16B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika konstanta.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Mengabaikan variasi manufaktur dan cacat produksi&#x27; (Bab 16) menuju penerapan &#x27;C. Menjumlahkan kegagalan tak independen sebagai seri sederhana&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Memakai saat mensubstitusi nilai memakai konstanta literatur tanpa kalibrasi material lokal ke rumus Nelson.</p>
  </details>
  <details>
  <summary><h3>C. Menjumlahkan kegagalan tak independen sebagai seri sederhana</h3></summary>
  <p><strong>Catatan:</strong> Mengabaikan mode kegagalan bersaing (competing risks) yang saling mempercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak menjumlahkan kegagalan tak independen sebagai seri sederhana terhadap keandalan komponen lewat parameter Menjumlahkan.</p>
  <h4>Poin bahasan</h4><p>Mengabaikan mode kegagalan bersaing (competing risks) yang saling mempercepat. (Elsayed, 2021, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Korosi meningkatkan K_t yang mempercepat fatik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data kegagalan lapangan, transformasikan ke skala rumus menjumlahkan kegagalan tak independen sebagai seri sederhana, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika R_fatik = 0,95 dan R_korosi = 0,95 dianggap independen, R_sistem = 0,9025; interaksi sinergis menurunkan lebih jauh. Hitung beda jika R aktual 0,85.</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 16C berhenti pada pemodelan menjumlahkan kegagalan tak independen sebagai seri sederhana; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Memakai konstanta literatur tanpa kalibrasi material lokal&#x27; dan memasok parameter Menjumlahkan untuk &#x27;D. Terlalu mengandalkan FEA tanpa verifikasi tangan&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta kegagalan generik tanpa menguji apakah kondisi kerja cocok dengan menjumlahkan kegagalan tak independen sebagai seri sederhana.</p>
  </details>
  <details>
  <summary><h3>D. Terlalu mengandalkan FEA tanpa verifikasi tangan</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan kondisi batas atau ukuran mesh menghasilkan tegangan puncak fiktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi terlalu mengandalkan fea tanpa verifikasi tangan untuk mendukung keputusan desain berbasis mengandalkan.</p>
  <h4>Poin bahasan</h4><p>Kesalahan kondisi batas atau ukuran mesh menghasilkan tegangan puncak fiktif. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 4)</p>
  <h4>Definisi &amp; notasi</h4><p>Lakukan selalu perhitungan estimasi kasar analitik (hand calc) sebagai pembanding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Terlalu, hitung koreksi faktor tanpa, dan dokumentasikan deviasi terlalu mengandalkan fea tanpa verifikasi tangan bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika hand calc memberi sigma = 150 MPa tetapi FEA memberi 1.500 MPa (10x), periksa singularitas ujung sudut tajam. Hitung rasio galat tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bab 16D membatasi bahasan pada terlalu mengandalkan fea tanpa verifikasi tangan; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Menjumlahkan kegagalan tak independen sebagai seri sederhana&#x27;, hasil terlalu mengandalkan fea tanpa verifikasi tangan diteruskan langsung guna memodelkan &#x27;E. Ekstrapolasi lintas rezim fisika&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas tanpa untuk semua paduan logam saat mengevaluasi terlalu mengandalkan fea tanpa verifikasi tangan.</p>
  </details>
  <details>
  <summary><h3>E. Ekstrapolasi lintas rezim fisika</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan satu kurva Arrhenius atau S-N melampaui suhu transisi atau tegangan luluh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman ekstrapolasi lintas rezim fisika memakai kriteria rezim sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menggunakan satu kurva Arrhenius atau S-N melampaui suhu transisi atau tegangan luluh. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Pecah model sesuai rezim elastis, plastis, dan suhu kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Ekstrapolasi. 2) Masukkan ke persamaan pada Ekstrapolasi lintas rezim fisika. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Memakai persamaan Basquin pada tegangan melebihi S_y (misal 400 MPa &gt; 350 MPa) memberikan umur fatik berlebih yang menyesatkan. Hitung selisih 400 terhadap 350 MPa (+14,3%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 16E khusus fenomena Ekstrapolasi dan lintas; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Terlalu mengandalkan FEA tanpa verifikasi tangan&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 17&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi ekstrapolasi lintas rezim fisika secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Ringkasan Model, Persamaan, dan Referensi Cepat PoF</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan komparasi cepat antar model mekanisme tanpa mengulang penurunan rumus bab sebelumnya.</p>
  <details>
  <summary><h3>A. Matriks pemilihan model berdasarkan stresor</h3></summary>
  <p><strong>Catatan:</strong> Memetakan suhu, beban siklik, beban statis, kelembapan, dan arus listrik ke persamaan baku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis matriks pemilihan model berdasarkan stresor menggunakan besaran Matriks secara terukur.</p>
  <h4>Poin bahasan</h4><p>Memetakan suhu, beban siklik, beban statis, kelembapan, dan arus listrik ke persamaan baku. (Elsayed, 2021, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Tabel referensi cepat PoF: Arrhenius, Eyring, IPL, Basquin, Paris, Archard, LMP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji matriks pemilihan model berdasarkan stresor: identifikasi kondisi kerja, ukur besaran pemilihan, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 7 model utama, jika proyek memiliki 2 stresor dominan (suhu dan getaran), gunakan Eyring atau IPL termal. Hitung rasio kombinasi stresor.</p>
  <h4>Batas Cakupan</h4><p>Asumsi 17A: mekanisme tunggal dominan pada matriks pemilihan model berdasarkan stresor tanpa efek interaksi di luar data Elsayed.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep pemilihan dari &#x27;Bab 16&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Tabel konstanta dan rentang tipikal material&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Matriks melampaui rentang eksperimen sehingga prediksi pemilihan meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Tabel konstanta dan rentang tipikal material</h3></summary>
  <p><strong>Catatan:</strong> Rujukan cepat E_a, b, m, C, dan T_g untuk verifikasi kewajaran (sanity check).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator tabel konstanta dan rentang tipikal material berdasarkan hubungan konstanta dan rentang.</p>
  <h4>Poin bahasan</h4><p>Rujukan cepat E_a, b, m, C, dan T_g untuk verifikasi kewajaran (sanity check). (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>Energi aktivasi E_a semikonduktor umumnya 0,5-1,1 eV; eksponen Paris baja 2,5-3,5.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Tabel serta konstanta, jalankan kalkulasi rentang, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Bila hasil regresi memberi E_a = 3,5 eV untuk silikon, periksa kemungkinan kesalahan satuan Kelvin vs Celsius. Hitung rasio 3,5 terhadap batas atas 1,1 eV.</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 17B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika konstanta.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Matriks pemilihan model berdasarkan stresor&#x27; (Bab 17) menuju penerapan &#x27;C. Daftar periksa pra-tinjauan desain PoF&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Tabel saat mensubstitusi nilai tabel konstanta dan rentang tipikal material ke rumus Nelson.</p>
  </details>
  <details>
  <summary><h3>C. Daftar periksa pra-tinjauan desain PoF</h3></summary>
  <p><strong>Catatan:</strong> 10 pertanyaan verifikasi wajib sebelum desain dirilis ke tahap pembuatan prototipe.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak daftar periksa pra-tinjauan desain pof terhadap keandalan komponen lewat parameter Daftar.</p>
  <h4>Poin bahasan</h4><p>10 pertanyaan verifikasi wajib sebelum desain dirilis ke tahap pembuatan prototipe. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 5)</p>
  <h4>Definisi &amp; notasi</h4><p>Cakupan profil misi, margin SM, K_t, derating, dan strategi uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data periksa lapangan, transformasikan ke skala rumus daftar periksa pra-tinjauan desain pof, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 8 dari 10 item terpenuhi, kesiapan desain = 80% (status belum rilis sampai 100%). Hitung jumlah item tersisa (2).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 17C berhenti pada pemodelan daftar periksa pra-tinjauan desain pof; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Tabel konstanta dan rentang tipikal material&#x27; dan memasok parameter Daftar untuk &#x27;D. Alur integrasi hasil PoF ke FMEA dan FTA&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta periksa generik tanpa menguji apakah kondisi kerja cocok dengan daftar periksa pra-tinjauan desain pof.</p>
  </details>
  <details>
  <summary><h3>D. Alur integrasi hasil PoF ke FMEA dan FTA</h3></summary>
  <p><strong>Catatan:</strong> Memastikan mekanisme fisik teridentifikasi masuk ke tabel prioritas risiko.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi alur integrasi hasil pof ke fmea dan fta untuk mendukung keputusan desain berbasis integrasi.</p>
  <h4>Poin bahasan</h4><p>Memastikan mekanisme fisik teridentifikasi masuk ke tabel prioritas risiko. (Smith, 2021, Ch. 8)</p>
  <h4>Definisi &amp; notasi</h4><p>Menghubungkan situs dan mekanisme PoF ke kolom failure cause di FMEA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Alur, hitung koreksi faktor hasil, dan dokumentasikan deviasi alur integrasi hasil pof ke fmea dan fta bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Dari 15 mekanisme kritis, seluruhnya harus memiliki minimal 1 kontrol deteksi atau pencegahan (target 100%). Hitung jika baru 12 terpetakan (80%).</p>
  <h4>Batas Cakupan</h4><p>Bab 17D membatasi bahasan pada alur integrasi hasil pof ke fmea dan fta; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Daftar periksa pra-tinjauan desain PoF&#x27;, hasil alur integrasi hasil pof ke fmea dan fta diteruskan langsung guna memodelkan &#x27;E. Konversi satuan dan verifikasi dimensi cepat&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas hasil untuk semua paduan logam saat mengevaluasi alur integrasi hasil pof ke fmea dan fta.</p>
  </details>
  <details>
  <summary><h3>E. Konversi satuan dan verifikasi dimensi cepat</h3></summary>
  <p><strong>Catatan:</strong> Mencegah kesalahan klasik MPa vs Pa, mm vs m, serta Celsius vs Kelvin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman konversi satuan dan verifikasi dimensi cepat memakai kriteria verifikasi sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Mencegah kesalahan klasik MPa vs Pa, mm vs m, serta Celsius vs Kelvin. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>T(K) = T(C) + 273,15; 1 MPa = 1 N/mm^2 = 10^6 Pa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Konversi. 2) Masukkan ke persamaan pada Konversi satuan dan verifikasi dimensi cepat. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Kesalahan memakai 100 C alih-alih 373,15 K pada rumus Arrhenius memicu galat eksponensial ribuan kali lipat. Hitung selisih 1/100 vs 1/373,15.</p>
  <h4>Batas Cakupan</h4><p>Cakupan 17E khusus fenomena Konversi dan satuan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Alur integrasi hasil PoF ke FMEA dan FTA&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Bab 18&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi konversi satuan dan verifikasi dimensi cepat secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Transisi Menuju Pengujian Umur Dipercepat (Buku 06)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani model fisika kegagalan menuju perencanaan eksperimen ALT dan HALT pada Buku 06.</p>
  <details>
  <summary><h3>A. Menerjemahkan model PoF ke faktor akselerasi uji</h3></summary>
  <p><strong>Catatan:</strong> Menghitung durasi uji minimum berdasarkan rasio stres uji terhadap stres pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis menerjemahkan model pof ke faktor akselerasi uji menggunakan besaran Menerjemahkan secara terukur.</p>
  <h4>Poin bahasan</h4><p>Menghitung durasi uji minimum berdasarkan rasio stres uji terhadap stres pakai. (Nelson, 2004, Ch. 2)</p>
  <h4>Definisi &amp; notasi</h4><p>t_uji = t_misi / AF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji menerjemahkan model pof ke faktor akselerasi uji: identifikasi kondisi kerja, ukur besaran model, hitung proyeksi umur, lalu validasi toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Untuk umur misi 50.000 jam dan faktor akselerasi AF = 50x, durasi uji ekivalen = 1.000 jam. Hitung jika AF diturunkan ke 25x (2.000 jam).</p>
  <h4>Batas Cakupan</h4><p>Asumsi 18A: mekanisme tunggal dominan pada menerjemahkan model pof ke faktor akselerasi uji tanpa efek interaksi di luar data Nelson.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan konsep model dari &#x27;Bab 17&#x27; sekaligus menjadi masukan kritis bagi &#x27;B. Memilih stresor uji agar tetap realistis secara fisik&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengekstrapolasi kurva Menerjemahkan melampaui rentang eksperimen sehingga prediksi model meleset jauh.</p>
  </details>
  <details>
  <summary><h3>B. Memilih stresor uji agar tetap realistis secara fisik</h3></summary>
  <p><strong>Catatan:</strong> Menjaga level stres uji di bawah batas perubahan mekanisme (T_g, S_y, titik didih).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator memilih stresor uji agar tetap realistis secara fisik berdasarkan hubungan stresor dan agar.</p>
  <h4>Poin bahasan</h4><p>Menjaga level stres uji di bawah batas perubahan mekanisme (T_g, S_y, titik didih). (Nelson, 2004, Ch. 3)</p>
  <h4>Definisi &amp; notasi</h4><p>Gunakan batas fisik Bab 8E sebagai plafon atas uji.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: tentukan parameter Memilih serta stresor, jalankan kalkulasi agar, kemudian audit kewajaran fisik hasilnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika T_pakai = 50 C dan T_g = 110 C, suhu uji aman maksimal 95 C (memberi margin 15 C). Hitung delta T uji terhadap pakai (45 C).</p>
  <h4>Batas Cakupan</h4><p>Eksklusi 18B: prosedur kalibrasi instrumen laboratorium tidak dirinci karena fokus pada fisika stresor.</p>
  <h4>Keterkaitan</h4><p>Jembatan logika antara &#x27;A. Menerjemahkan model PoF ke faktor akselerasi uji&#x27; (Bab 18) menuju penerapan &#x27;C. Penentuan mode kegagalan dominan pasca uji&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan satuan Memilih saat mensubstitusi nilai memilih stresor uji agar tetap realistis secara fisik ke rumus Nelson.</p>
  </details>
  <details>
  <summary><h3>C. Penentuan mode kegagalan dominan pasca uji</h3></summary>
  <p><strong>Catatan:</strong> Melakukan analisis kegagalan (FA) untuk memastikan patahan uji sama dengan patahan lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai dampak penentuan mode kegagalan dominan pasca uji terhadap keandalan komponen lewat parameter Penentuan.</p>
  <h4>Poin bahasan</h4><p>Melakukan analisis kegagalan (FA) untuk memastikan patahan uji sama dengan patahan lapangan. (O&#x27;Connor &amp; Kleyner, 2025, Ch. 11)</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi SEM/fraktografi memvalidasi tidak adanya perubahan mekanisme.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ekstrak data mode lapangan, transformasikan ke skala rumus penentuan mode kegagalan dominan pasca uji, periksa margin keselamatan terhadap ambang kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Jika 5 dari 5 sampel gagal menunjukkan striasi fatik yang sama, kesesuaian mekanisme = 100%. Hitung jika 1 sampel meleleh akibat overheat (80%).</p>
  <h4>Batas Cakupan</h4><p>Ruang lingkup 18C berhenti pada pemodelan penentuan mode kegagalan dominan pasca uji; eksekusi perawatan lapangan diserahkan ke Buku 07.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan keluaran &#x27;B. Memilih stresor uji agar tetap realistis secara fisik&#x27; dan memasok parameter Penentuan untuk &#x27;D. Paket serah terima data PoF ke tim keandalan uji&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta mode generik tanpa menguji apakah kondisi kerja cocok dengan penentuan mode kegagalan dominan pasca uji.</p>
  </details>
  <details>
  <summary><h3>D. Paket serah terima data PoF ke tim keandalan uji</h3></summary>
  <p><strong>Catatan:</strong> Menyusun berkas input berisi daftar stresor, rumus model, dan nilai parameter awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan evaluasi paket serah terima data pof ke tim keandalan uji untuk mendukung keputusan desain berbasis serah.</p>
  <h4>Poin bahasan</h4><p>Menyusun berkas input berisi daftar stresor, rumus model, dan nilai parameter awal. (Smith, 2021, Ch. 12)</p>
  <h4>Definisi &amp; notasi</h4><p>Mencegah tim laboratorium menjalankan profil uji generik tanpa dasar fisika.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari spesifikasi nominal Paket, hitung koreksi faktor terima, dan dokumentasikan deviasi paket serah terima data pof ke tim keandalan uji bila ada.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Paket mencakup 6 item: profil misi, situs kritis, model, AF awal, batas fisik, dan kriteria gagal. Hitung kelengkapan bila 6/6 lengkap (100%).</p>
  <h4>Batas Cakupan</h4><p>Bab 18D membatasi bahasan pada paket serah terima data pof ke tim keandalan uji; uji fisik chamber dikerjakan terpisah pada Buku 06.</p>
  <h4>Keterkaitan</h4><p>Berawal dari &#x27;C. Penentuan mode kegagalan dominan pasca uji&#x27;, hasil paket serah terima data pof ke tim keandalan uji diteruskan langsung guna memodelkan &#x27;E. Peta jalan belajar menuju Buku 06 dan Buku 07&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Menyamaratakan batas terima untuk semua paduan logam saat mengevaluasi paket serah terima data pof ke tim keandalan uji.</p>
  </details>
  <details>
  <summary><h3>E. Peta jalan belajar menuju Buku 06 dan Buku 07</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan Buku 05 (PoF) dalam rangkaian utuh Teknik Keandalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memverifikasi batas aman peta jalan belajar menuju buku 06 dan buku 07 memakai kriteria belajar sesuai standar.</p>
  <h4>Poin bahasan</h4><p>Menempatkan Buku 05 (PoF) dalam rangkaian utuh Teknik Keandalan. (Elsayed, 2021, Ch. 1)</p>
  <h4>Definisi &amp; notasi</h4><p>Buku 05 memprediksi mekanisme; Buku 06 memvalidasi lewat uji; Buku 07 memodelkan RAM sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat nilai input Peta. 2) Masukkan ke persamaan pada Peta jalan belajar menuju Buku 06 dan Buku 07. 3) Bandingkan keluaran dengan batas izin.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus terhitung: Selesaikan seluruh latihan terhitung di Bab 1-18 untuk memperkuat dasar perhitungan ALT/HALT Buku 06. Hitung progres penyelesaian 18 bab (100%).</p>
  <h4>Batas Cakupan</h4><p>Cakupan 18E khusus fenomena Peta dan jalan; analisis RAM tingkat pabrik ada di Buku 07.</p>
  <h4>Keterkaitan</h4><p>Tersambung ke belakang dengan &#x27;D. Paket serah terima data PoF ke tim keandalan uji&#x27; dan menyiapkan landasan kuantitatif menuju &#x27;Buku 06 ALT/HALT&#x27;.</p>
  <h4>Kesalahan umum</h4><p>Melupakan efek variansi manufaktur yang memperburuk hasil estimasi peta jalan belajar menuju buku 06 dan buku 07 secara signifikan.</p>
  </details>
</details>

<h2>Daftar Pustaka</h2>
<ul>
<li>O&#x27;Connor, P. D. T., &amp; Kleyner, A. V. (2025). Practical Reliability Engineering (6th ed.). John Wiley &amp; Sons. ISBN 978-1-394-19996-9.</li>
<li>Elsayed, A. E. (2021). Reliability Engineering (3rd ed.). John Wiley &amp; Sons. ISBN 978-1-119-66592-2.</li>
<li>Nelson, W. B. (2004). Accelerated Testing: Statistical Models, Test Plans, and Data Analysis. Wiley-Interscience. ISBN 978-0-471-69736-7.</li>
<li>Smith, D. J. (2021). Reliability, Maintainability and Risk: Practical Methods for Engineers (10th ed.). Butterworth-Heinemann. ISBN 978-0-323-91261-7.</li>
</ul>
<h1>Pemodelan dengan Kalkulus</h1>

<p><strong>Catatan:</strong> Batas: siklus pemodelan matematika dan studi kasus terapan yang menggunakan alat kalkulus satu variabel hingga pengantar multivariabel; teori lengkap persamaan diferensial dasar, orde tinggi, sistem multivariabel, kalkulus variasi, dan analisis real masing-masing menjadi cakupan Buku 35 hingga Buku 39, sedangkan riset operasi lanjutan menjadi cakupan cabang Matematika Terapan.</p>

<h2>Daftar Bab Buku 40</h2>

<p><strong>Batas Cakupan:</strong> Buku ini menutup rangkaian <em>Kalkulus Terapan dan Lanjutan</em> dengan menyajikan siklus pemodelan lengkap: perumusan masalah dan asumsi, analisis dimensional dan penskalaan, model proporsionalitas dan aproksimasi linear, kinematika proyektil berhambat udara, fungsi penggal dan gejala periodik, laju terkait dan model kompartemen neraca massa, pertumbuhan eksponensial hingga logistik, kalkulus marjinal ekonomi, optimasi terkendala, kalibrasi kuadrat terkecil, evaluasi residual dan metode numerik, analisis sensitivitas, kesalahan umum formulasi, iterasi perbaikan dan komunikasi keputusan, serta studi kasus neraca energi termal bangunan secara terpadu.</p>

<details>
<summary><h2>Bab 1: Siklus Pemodelan Matematika dengan Kalkulus</h2></summary>

<p><strong>Batas bab:</strong> Bab ini membatasi pembahasan pada kerangka metodologis siklus pemodelan kalkulus dan identifikasi struktur model; penurunan teknik diferensiasi atau integrasi murni diserahkan ke buku kalkulus dasar.</p>
<p><strong>Catatan:</strong> Siklus pemodelan menghubungkan masalah dunia nyata dengan formulasi kalkulus, penyelesaian matematis, validasi empiris, dan iterasi perbaikan.</p>

  <details>
  <summary><h3>A. Enam tahap siklus pemodelan</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan urutan kerja dari observasi fenomena hingga iterasi perbaikan model kalkulus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun enam tahap siklus pemodelan kalkulus (observasi, asumsi, formulasi, penyelesaian, validasi, dan iterasi) beserta alur umpan baliknya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi fenomena fisik atau operasional dan pertanyaan kuantitatifnya</li>
    <li>Perumusan asumsi penyederhanaan dan pemilihan alat kalkulus</li>
    <li>Penyelesaian model, validasi terhadap data, dan kriteria iterasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Siklus pemodelan adalah proses berulang enam tahap: (1) observasi gejala dan pengumpulan data awal, (2) penetapan asumsi serta variabel, (3) formulasi persamaan menggunakan turunan atau integral, (4) penyelesaian analitik atau numerik, (5) validasi keluaran terhadap data uji, dan (6) iterasi revisi bila galat melampaui toleransi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kerja: (1) Rumuskan pertanyaan keputusan; (2) Nyatakan peubah bebas $t$ atau $x$ dan peubah terikat $y(t)$; (3) Pilih operator kalkulus (laju $dy/dt$ atau akumulasi $\int y\,dt$); (4) Selesaikan untuk bentuk tertutup atau hampiran; (5) Hitung selisih prediksi terhadap data nyata; (6) Kembali ke tahap asumsi jika galat melewati ambang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk memodelkan pengisian tangki air $1.000\text{ L}$ dengan debit masuk $25\text{ L/menit}$ dan kebocoran $0{,}02V$, tahap formulasi menghasilkan $dV/dt = 25 - 0{,}02V$ dengan $V(0)=0$, yang memberi prediksi $V(10) = 1.250(1 - e^{-0{,}2}) \approx 226{,}6\text{ L}$. Latihan: Susun enam tahap siklus untuk memprediksi suhu kopi panas $85^\circ\text{C}$ di ruang $24^\circ\text{C}$ jika laju pendinginan terukur $-2{,}4^\circ\text{C/menit}$ pada $t=0$. Kunci jawaban: Observasi suhu $T(t)$; asumsi suhu ruang konstan $T_s=24^\circ\text{C}$; formulasi $dT/dt = -k(T-24)$ dengan $k = 2{,}4/(85-24) \approx 0{,}0393\text{ menit}^{-1}$; solusi $T(t)=24+61e^{-0{,}0393t}$; validasi terhadap data $t=15\text{ menit}$; iterasi bila ada aliran udara tambahan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi diri pada struktur umum siklus enam tahap; teknik penyelesaian PDB terperinci dibahas pada Buku 35.</p>
  <h4>Keterkaitan</h4><p>Membuka seluruh rangkaian buku sebagai peta kerja bab-bab berikutnya. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1); Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1).</p>
  <h4>Kesalahan umum</h4><p>Langsung menulis rumus sebelum menetapkan pertanyaan keputusan dan asumsi batas sehingga model sulit divalidasi.</p>
  </details>

  <details>
  <summary><h3>B. Keluaran terverifikasi tiap tahap</h3></summary>
  <p><strong>Catatan:</strong> Penetapan artefak atau bukti kerja yang wajib tersedia sebelum berpindah ke tahap pemodelan berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan keluaran tertulis dan kuantitatif yang harus ada pada setiap tahap siklus pemodelan sebelum melangkah ke tahap selanjutnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar data observasi beserta satuan pengukuran</li>
    <li>Pernyataan asumsi tertulis dan persamaan berdimensi konsisten</li>
    <li>Laporan hasil penyelesaian, residual validasi, dan keputusan iterasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Keluaran terverifikasi adalah bukti kerja konkret di akhir setiap tahap: tabel data bersatuan (tahap 1), daftar asumsi dan peubah (tahap 2), persamaan kalkulus lengkap dengan syarat awal (tahap 3), fungsi solusi atau tabel numerik (tahap 4), metrik galat seperti RMSE (tahap 5), dan catatan revisi (tahap 6).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur gerbang tahap: (1) Periksa kelengkapan satuan pada data masukan; (2) Pastikan jumlah syarat awal sama dengan orde turunan; (3) Hitung metrik penyimpangan $e_i = y_{\text{data},i} - y_{\text{model},i}$; (4) Tentukan status lolos jika $\max |e_i| \le \epsilon_{\text{izin}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pemodelan jarak pengereman mobil dengan perlambatan konstan $a = -6\text{ m/s}^2$ dari kecepatan awal $v_0 = 20\text{ m/s}$, keluaran tahap 3 wajib memuat $dv/dt = -6$, $v(0)=20$, dan $s(0)=0$; keluaran tahap 4 memberi $s_{\text{henti}} = 20^2/(2\cdot 6) = 33{,}33\text{ m}$. Latihan: Tentukan keluaran tahap 3 dan 4 untuk biaya marjinal $C'(q) = 0{,}4q + 12$ (ribu rupiah/unit) dengan biaya tetap $C(0) = 500$ ribu rupiah untuk memproduksi $q=25$ unit. Kunci jawaban: Tahap 3 memuat $C'(q)=0{,}4q+12$ dan $C(0)=500$; tahap 4 menghasilkan $C(q)=0{,}2q^2+12q+500$ dan $C(25)=0{,}2(625)+300+500=925$ ribu rupiah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas standar pelaporan grafik eksekutif yang menjadi cakupan Bab 17.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Subbab 1A dan menjadi standar kerja untuk Bab 12 hingga Bab 18. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Melanjutkan ke perhitungan integral atau numerik tanpa menuliskan syarat awal sehingga konstanta integrasi $C$ tetap tidak tertentukan.</p>
  </details>

  <details>
  <summary><h3>C. Identifikasi variabel keadaan, parameter, dan peubah bebas</h3></summary>
  <p><strong>Catatan:</strong> Klasifikasi besaran dalam model kalkulus menjadi peubah bebas, variabel keadaan, dan parameter tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan peubah bebas, variabel keadaan (terikat), dan parameter konstan dalam suatu persamaan model kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran peubah bebas sebagai pengindeks perubahan (waktu atau ruang)</li>
    <li>Variabel keadaan yang laju atau akumulasinya dihitung</li>
    <li>Parameter fisik atau ekonomi yang nilainya dikalibrasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peubah bebas (misalnya waktu $t$ atau posisi $x$) adalah besaran yang berubah secara independen; variabel keadaan $y(t)$ adalah besaran yang nilainya berevolusi mengikuti persamaan kalkulus; parameter (misalnya konstanta laju $k$ atau kapasitas $K$) adalah besaran tetap selama satu simulasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam persamaan $dP/dt = rP(1 - P/K)$: (1) $t$ adalah peubah bebas; (2) $P(t)$ adalah variabel keadaan; (3) $r$ dan $K$ adalah parameter. Jumlah syarat awal yang dibutuhkan ditentukan oleh banyaknya variabel keadaan dan orde turunannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model peluruhan obat dalam darah $C'(t) = -k C(t) + D_0$, $t$ (jam) adalah peubah bebas, $C(t)$ (mg/L) variabel keadaan, sedangkan $k$ ($\text{jam}^{-1}$) dan laju infus $D_0$ ($\text{mg/(L}\cdot\text{jam)}$) adalah parameter. Jika $k=0{,}2\text{ jam}^{-1}$ dan $D_0=4\text{ mg/(L}\cdot\text{jam)}$, keadaan tunak $C'(t)=0$ memberi $C_{\text{tunak}} = 4/0{,}2 = 20\text{ mg/L}$. Latihan: Identifikasi peubah bebas, variabel keadaan, dan parameter pada model ketebalan es $h(t)$ dengan persamaan $dh/dt = a/(h+h_0) - b$ dan tentukan ketebalan tunak jika $a=12\text{ cm}^2/\text{hari}$, $h_0=2\text{ cm}$, dan $b=1{,}5\text{ cm/hari}$. Kunci jawaban: Peubah bebas $t$ (hari), variabel keadaan $h$ (cm), parameter $a, h_0, b$; saat $dh/dt=0$ diperoleh $h_{\text{tunak}} = 12/1{,}5 - 2 = 6\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada model berparameter konstan; parameter bergantung waktu dibahas sekilas pada Bab 17.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat langsung bagi analisis dimensional pada Bab 2 dan kalibrasi parameter pada Bab 12. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.1–4.2).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan parameter yang harus dikalibrasi sebagai variabel keadaan atau mengira peubah integrasi dummy sebagai variabel keadaan.</p>
  </details>

  <details>
  <summary><h3>D. Penyusunan asumsi eksplisit dan domain keberlakuan</h3></summary>
  <p><strong>Catatan:</strong> Perumusan asumsi penyederhanaan yang terukur beserta batas domain nilai peubah tempat model tetap sahih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan asumsi penyederhanaan secara eksplisit dan menetapkan domain matematis serta fisik dari model kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi pengabaian faktor sekunder (gesekan, variasi suhu, jeda waktu)</li>
    <li>Penetapan domain fisik non-negatif dan batas atas kapasitas</li>
    <li>Kaitan langsung antara setiap asumsi dan bentuk suku persamaan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Asumsi eksplisit adalah pernyataan penyederhanaan yang membenarkan bentuk fungsi atau pengabaian suku tertentu dalam persamaan diferensial/integral. Domain keberlakuan adalah selang nilai peubah bebas dan variabel keadaan tempat asumsi tersebut tetap realistis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dokumentasi asumsi: (1) Daftarkan faktor yang diabaikan; (2) Nyatakan domain fisik, misalnya $t \ge 0$ dan $0 \le P \le K$; (3) Catat syarat kapan asumsi gagal (misalnya saat bilangan Reynolds tinggi atau kapasitas gudang penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model pertumbuhan eksponensial $P(t) = 500 e^{0{,}08t}$ (dalam jam) mengasumsikan nutrien tak terbatas dan laju kelahiran konstan $0{,}08\text{ jam}^{-1}$; domain keberlakuannya hanya berlaku sebelum koloni mencapai batas cawan petri $P \le 8.000$ sel, yaitu untuk $t \le \ln(16)/0{,}08 \approx 34{,}66\text{ jam}$. Latihan: Untuk model ketinggian air tangki silinder berjari-jari $2\text{ m}$ dan tinggi $5\text{ m}$ dengan rumus $V(h) = 4\pi h$, nyatakan asumsi bentuk geometri serta domain $h$ dan $V$. Kunci jawaban: Asumsi dinding tegak lurus dan penampang seragam; domain $0 \le h \le 5\text{ m}$ dan $0 \le V \le 20\pi \approx 62{,}83\text{ m}^3$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pembuktian formal eksistensi dan ketunggalan solusi yang dibahas di Buku 35 dan Buku 39.</p>
  <h4>Keterkaitan</h4><p>Berkaitan erat dengan Subbab 3E tentang batas model linear dan Bab 16 tentang kesalahan ekstrapolasi. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hasil perhitungan model di luar domain fisiknya, misalnya menghasilkan massa, populasi, atau waktu bernilai negatif.</p>
  </details>

  <details>
  <summary><h3>E. Penempatan turunan, integral, dan aproksimasi dalam siklus</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan alat kalkulus yang tepat (laju sesaat, akumulasi integral, atau deret hampiran) sesuai pertanyaan masalah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih penggunaan turunan, integral tentu, atau aproksimasi lokal sesuai jenis besaran yang ingin dimodelkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan untuk memodelkan laju perubahan, sensitivitas, dan optimasi</li>
    <li>Integral tentu untuk memodelkan total akumulasi, luas, dan nilai rata-rata</li>
    <li>Aproksimasi linear dan kuadratik untuk sistem tanpa solusi tertutup</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam pemodelan, turunan $f'(x)$ merepresentasikan laju perubahan sesaat atau kecenderungan lokal; integral tentu $\int_a^b r(t)\,dt$ merepresentasikan akumulasi bersih dari laju $r(t)$ pada selang $[a,b]$; aproksimasi lokal menggantikan fungsi rumit dengan polinomial derajat rendah di sekitar titik acuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan alat: (1) Diketahui jumlah $Q(t)$, dicari kecepatan perubahan $\Rightarrow r(t)=Q'(t)$; (2) Diketahui laju $r(t)$, dicari perubahan total pada $[a,b]$ $\Rightarrow \Delta Q = \int_a^b r(t)\,dt$; (3) Diketahui ekstremum $\Rightarrow$ selesaikan $f'(x)=0$ dan periksa tanda $f''(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika laju konsumsi daya pabrik adalah $P(t) = 120 + 30\sin(\pi t/12)$ kW untuk $0 \le t \le 24$ jam, energi total harian dihitung dengan integral tentu $E = \int_0^{24} (120 + 30\sin(\pi t/12))\,dt = 120(24) + 0 = 2.880\text{ kWh}$, sedangkan laju perubahan beban tercepat terjadi saat $P'(t) = (30\pi/12)\cos(\pi t/12)$ maksimum di $t=0$ dan $t=24$, sebesar $2{,}5\pi \approx 7{,}85\text{ kW/jam}$. Latihan: Diketahui laju aliran massa pasir ke konveyor $m'(t) = 4 + 0{,}6t$ kg/detik pada $0 \le t \le 10$ detik. Tentukan total massa pasir yang terkumpul dan laju pada $t=5$ detik. Kunci jawaban: $M = \int_0^{10} (4+0{,}6t)\,dt = [4t+0{,}3t^2]_0^{10} = 40+30 = 70\text{ kg}$; laju di $t=5$ adalah $4+0{,}6(5)=7\text{ kg/detik}$.</p>
  <h4>Batas Cakupan</h4><p>Teknik komputasi integral lanjut dan metode numerik khusus dibahas terpisah pada Bab 13 dan Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kerangka siklus Bab 1 dengan seluruh bab aplikasi (Bab 3 hingga Bab 11). Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4 & Bab 6); Jerison (2010), MIT OCW 18.01SC.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai laju sesaat dikalikan selang waktu ($r(b)\cdot(b-a)$) padahal laju berubah terhadap waktu sehingga seharusnya diintegralkan.</p>
  </details>

  <details>
  <summary><h3>F. Klasifikasi model deterministik vs. stokastik dan empiris vs. mekanistik</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan jenis model berdasarkan asal hukum pembentukannya dan keberadaan komponen acak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan model kalkulus ke dalam kategori deterministik/stokastik serta mekanistik/empiris beserta konsekuensinya pada validasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model mekanistik (berbasis hukum kekekalan/laju) versus model empiris (pencocokan data)</li>
    <li>Model deterministik (satu masukan memberi satu lintasan) versus stokastik</li>
    <li>Posisi buku ini: model deterministik mekanistik dan kalibrasi empirisnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model mekanistik menurunkan persamaan dari prinsip dasar (seperti kekekalan massa atau hukum Newton), sedangkan model empiris murni mencocokkan kurva ke data tanpa asumsi mekanisme. Model deterministik menghasilkan keluaran tunggal dari syarat awal dan parameter tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria pemilihan: jika diperlukan prediksi di luar kondisi historis (ekstrapolasi atau intervensi desain), utamakan model mekanistik $\frac{dy}{dt} = f_{\text{mekanisme}}(t, y; \theta)$ daripada regresi empiris semata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan gerak proyektil $y(t) = y_0 + v_{y0}t - \frac{1}{2}gt^2$ adalah model mekanistik deterministik; jika kita hanya mencocokkan parabola ke data tembakan tanpa mengetahui $g$, itu model empiris. Latihan: Klasifikasikan model pertumbuhan bakteri $dP/dt = 0{,}4P$ dengan $P(0)=1.000$ dalam dua sumbu tersebut. Kunci jawaban: Mekanistik (berbasis laju pembelahan sel per kapita) dan deterministik (setiap $t$ menghasilkan satu nilai $P(t)$ eksak tanpa peubah acak).</p>
  <h4>Batas Cakupan</h4><p>Model stokastik berbasis proses acak berada di luar cakupan buku kalkulus deterministik ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi peta siklus Subbab 1A–1E dan menegaskan mengapa Bab 16C mengkritisi model korelatif murni. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1 & Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan persamaan regresi polinomial empiris seolah-olah memiliki makna hukum fisika di luar rentang kalibrasinya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Analisis Dimensional, Penskalaan, dan Konsistensi Satuan</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada analisis dimensi dan penskalaan persamaan kalkulus; konversi satuan dasar aritmatika menjadi milik bidang Aritmatika.</p>
<p><strong>Catatan:</strong> Analisis dimensional memastikan setiap turunan, integral, dan parameter dalam model memiliki konsistensi fisik sebelum diselesaikan.</p>

  <details>
  <summary><h3>A. Dimensi besaran pokok dan turunan dalam persamaan laju</h3></summary>
  <p><strong>Catatan:</strong> Penentuan dimensi simbol turunan serta koefisien laju dalam persamaan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan dimensi turunan orde pertama dan kedua serta dimensi setiap parameter pengali dalam model kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Notasi dimensi dasar $[L]$, $[M]$, $[T]$, dan besaran non-fisik</li>
    <li>Aturan dimensi turunan $[dy/dx] = [y]/[x]$</li>
    <li>Penurunan satuan parameter laju agar kedua ruas persamaan seimbang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dimensi besaran menyatakan jenis fisik besaran tersebut terlepas dari skala satuannya, misalnya panjang $[L]$, massa $[M]$, waktu $[T]$, dan jumlah zat/populasi $[N]$. Untuk fungsi $y(x)$, dimensi turunan pertama adalah $[dy/dx] = [y]/[x]$ dan turunan kedua adalah $[d^2y/dx^2] = [y]/[x]^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Keseimbangan dimensi: pada persamaan $a_1 \frac{d^2y}{dt^2} + a_2 \frac{dy}{dt} + a_3 y = f(t)$, syarat konsistensi mewajibkan $[a_1]\frac{[y]}{[T]^2} = [a_2]\frac{[y]}{[T]} = [a_3][y] = [f(t)]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada persamaan gerak berhambat $m\frac{dv}{dt} = mg - bv^2$ dengan $[m]=\text{M}$, $[v]=\text{L T}^{-1}$, dan $[t]=\text{T}$, ruas kiri berdimensi $\text{M L T}^{-2}$. Maka $[b] = [m\,dv/dt]/[v^2] = (\text{M L T}^{-2})/(\text{L}^2 \text{T}^{-2}) = \text{M L}^{-1}$ (satuan SI: $\text{kg/m}$). Latihan: Tentukan satuan SI konstanta $k$ pada model pertumbuhan sel $dN/dt = rN - kN^2$ jika $N$ dalam sel dan $t$ dalam jam. Kunci jawaban: $[dN/dt] = \text{sel/jam}$, maka $[r] = \text{jam}^{-1}$ dan $[k] = (\text{sel/jam})/\text{sel}^2 = \text{sel}^{-1}\text{jam}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas homogenitas dimensi pada persamaan diferensial/aljabar; teorema Pi Buckingham lengkap dibahas di mekanika fluida.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti identifikasi parameter pada Subbab 1C dan mendasari pemeriksaan kesalahan pada Subbab 2E. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengira turunan $dy/dt$ memiliki satuan yang sama dengan $y$ karena mengabaikan pembagian terhadap dimensi $t$.</p>
  </details>

  <details>
  <summary><h3>B. Pemeriksaan konsistensi satuan pada integral dan turunan</h3></summary>
  <p><strong>Catatan:</strong> Penentuan dimensi hasil integral tentu, fungsi transenden, dan argumen fungsi eksponensial maupun trigonometrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi dimensi hasil integral tentu serta memastikan argumen fungsi eksponensial, logaritmik, dan trigonometrik tidak berdimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dimensi integral tentu $[\int_a^b f(x)\,dx] = [f(x)]\cdot [x]$</li>
    <li>Syarat argumen tak-berdimensi pada $\exp(u)$, $\ln(u)$, dan $\sin(u)$</li>
    <li>Pemeriksaan konsistensi konstanta integrasi terhadap nilai awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Integral tentu $\int_a^b f(x)\,dx$ adalah limit penjumlahan Riemann $f(x_i)\Delta x$, sehingga dimensinya selalu hasil kali dimensi integran $[f]$ dengan dimensi diferensial $[x]$. Fungsi transenden $\exp(u)$, $\ln(u)$, dan $\sin(u)$ mewajibkan argumen $u$ tak-berdimensi ($[1]$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan transenden: jika muncul suku $A e^{kt}$ atau $A\sin(\omega t)$, maka $[k][t]=1 \Rightarrow [k]=[T]^{-1}$ dan $[\omega][t]=1 \Rightarrow [\omega]=\text{rad}\cdot[T]^{-1}$, sedangkan $[A]$ mengikuti dimensi variabel keluaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika laju aliran kalor $q(t)$ bersatuan Watt ($\text{J/s}$) dan waktu $t$ dalam detik ($	ext{s}$), maka $\int_0^{600} q(t)\,dt$ bersatuan $\text{(J/s)}\cdot\text{s} = \text{Joule}$. Jika $q(t) = 500 e^{-0{,}002t}$, maka $0{,}002$ wajib bersatuan $\text{s}^{-1}$ agar $-0{,}002t$ tak-berdimensi. Latihan: Periksa dimensi suku $\int_0^{L} \rho(x)\,A(x)\,dx$ dengan $\rho$ densitas ($\text{kg/m}^3$), $A$ luas penampang ($\text{m}^2$), dan $x$ posisi ($\text{m}$), lalu tentukan hasil jika $\rho=2.700\text{ kg/m}^3$, $A=0{,}01\text{ m}^2$, dan $L=4\text{ m}$. Kunci jawaban: Dimensi $(\text{kg/m}^3)(\text{m}^2)(\text{m}) = \text{kg}$ (massa batang); hasilnya $2.700 \times 0{,}01 \times 4 = 108\text{ kg}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan satuan di tengah integral tanpa substitusi variabel yang sah.</p>
  <h4>Keterkaitan</h4><p>Mendasari integrasi fungsi penggal pada Bab 5 dan fungsi periodik pada Bab 6. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 5.2 & 6.1).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan waktu dalam menit ke dalam eksponen $e^{-kt}$ ketika konstanta $k$ dikalibrasi dalam satuan $\text{jam}^{-1}$ tanpa mengonversi salah satunya.</p>
  </details>

  <details>
  <summary><h3>C. Penskalaan variabel dan pengurangan parameter tak-berdimensi</h3></summary>
  <p><strong>Catatan:</strong> Penyederhanaan model berparameter banyak menjadi bentuk tak-berdimensi dengan jumlah parameter minimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan penskalaan variabel pada persamaan model untuk mereduksi jumlah parameter bebas menjadi gugus tak-berdimensi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan skala acuan $y_c$ dan $t_c$</li>
    <li>Substitusi variabel baru $u = y/y_c$ dan $\tau = t/t_c$ menggunakan aturan rantai</li>
    <li>Interpretasi gugus parameter tak-berdimensi yang tersisa</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penskalaan (nondimensionalisasi) adalah penggantian variabel berdimensi $y$ dan $t$ menjadi variabel tak-berdimensi $u = y/y_c$ dan $\tau = t/t_c$ melalui konstanta skala positif $y_c$ dan $t_c$. Teknik ini menyingkap parameter kunci yang benar-benar menentukan bentuk perilaku sistem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengan $y = y_c u$ dan $t = t_c \tau$, aturan rantai memberi $\frac{dy}{dt} = \frac{y_c}{t_c}\frac{du}{d\tau}$ dan $\frac{d^2y}{dt^2} = \frac{y_c}{t_c^2}\frac{d^2u}{d\tau^2}$. Pilih $y_c$ dan $t_c$ agar koefisien utama bernilai $1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Persamaan logistik $dP/dt = rP(1 - P/K)$ memiliki dua parameter ($r, K$). Dengan substitusi $u = P/K$ dan $\tau = rt$, diperoleh $\frac{du}{d\tau} = u(1-u)$ yang bebas parameter sama sekali. Artinya seluruh kurva logistik memiliki bentuk geometris identik setelah diskalakan. Latihan: Skalakan model pendinginan $dT/dt = -k(T - T_s)$ dengan $T(0)=T_0 > T_s$ menggunakan $u = (T - T_s)/(T_0 - T_s)$ dan $\tau = kt$. Tuliskan persamaan dan syarat awal barunya. Kunci jawaban: $du/d\tau = -u$ dengan $u(0) = 1$, sehingga solusi universalnya $u(\tau) = e^{-\tau}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model dengan satu variabel keadaan atau satu persamaan skalar; sistem multivariabel dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengelompokan perilaku model pertumbuhan pada Bab 9 dan analisis sensitivitas Bab 15. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 4 & Bab 6); Giordano, Fox, & Horton (2014), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengganti $t$ dengan $\tau = t/t_c$ pada sisi kanan persamaan tanpa mengalikan turunan di sisi kiri dengan faktor $1/t_c$.</p>
  </details>

  <details>
  <summary><h3>D. Penentuan skala waktu dan skala panjang karakteristik</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan konstanta waktu karakteristik untuk mengetahui seberapa cepat sistem bereaksi atau meluruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan skala waktu karakteristik dari konstanta laju dalam persamaan model serta memaknainya secara fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi konstanta waktu $\tau_c = 1/k$ pada model orde satu</li>
    <li>Makna $t = \tau_c$ (peluruhan tersisa $36{,}8\%$) dan $t = 5\tau_c$ (mencapai $>99\%$ keadaan tunak)</li>
    <li>Perbandingan skala waktu antar-proses untuk menyederhanakan model</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Skala waktu karakteristik $\tau_c$ adalah kombinasi parameter yang berdimensi waktu dan menandai rentang waktu terjadinya perubahan bermakna pada variabel keadaan. Pada sistem eksponensial $dy/dt = -k(y - y_{\infty})$, $\tau_c = 1/k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y(t) = y_{\infty} + (y_0 - y_{\infty})e^{-t/\tau_c}$: saat $t = \tau_c$, simpangan tersisa $e^{-1} \approx 0{,}3679$ ($36{,}79\%$); saat $t = 3\tau_c$, simpangan tersisa $4{,}98\%$; dan saat $t = 5\tau_c$, simpangan tersisa $0{,}67\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah tangki pengenceran bervolume $V = 2.000\text{ L}$ dialiri air bersih $Q = 40\text{ L/menit}$ memiliki konstanta laju $k = Q/V = 0{,}02\text{ menit}^{-1}$. Skala waktu karakteristiknya adalah $\tau_c = 1/0{,}02 = 50\text{ menit}$; konsentrasi zat pencemar turun hingga di bawah $1\%$ nilai awal setelah $5\tau_c = 250\text{ menit}$. Latihan: Kapasitor $C = 200\,\mu\text{F}$ dihubungkan dengan resistor $R = 50\text{ k}\Omega$ mengikuti $dV/dt = -V/(RC)$. Hitung konstanta waktu $\tau_c$ dan waktu agar tegangan turun dari $12\text{ V}$ menjadi $1{,}2\text{ V}$. Kunci jawaban: $\tau_c = RC = (50\times 10^3)(200\times 10^{-6}) = 10\text{ detik}$; waktu mencapai $10\%$ adalah $t = 10\ln(10) \approx 23{,}03\text{ detik}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem berosilasi teredam orde dua yang memiliki skala waktu dan frekuensi ganda (cakupan Buku 36).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2 dengan model aliran kompartemen Bab 8 dan model peluruhan Bab 9. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu paruh $t_{1/2} = \ln(2)/k$ dan konstanta waktu $\tau_c = 1/k$ secara tertukar dalam perhitungan.</p>
  </details>

  <details>
  <summary><h3>E. Deteksi kesalahan formulasi melalui analisis dimensional</h3></summary>
  <p><strong>Catatan:</strong> Audit cepat persamaan model untuk menemukan suku yang hilang, pangkat keliru, atau tanda konstanta yang tidak konsisten.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi kesalahan aljabar atau formulasi model dengan memeriksa homogenitas dimensi setiap suku persamaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan dua besaran berbeda dimensi sebagai indikator galat fatal</li>
    <li>Verifikasi rumus hasil integrasi atau penurunan sebelum uji numerik</li>
    <li>Pengujian kasus batas untuk memperkuat pemeriksaan dimensi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan homogenitas dimensi adalah metode verifikasi formal bahwa setiap suku yang dijumlahkan atau disamakan dalam suatu persamaan memiliki dimensi identik. Ketidakcocokan dimensi membuktikan pasti adanya kesalahan formulasi atau penurunan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji tiga langkah: (1) Ganti setiap simbol dalam rumus akhir dengan dimensinya; (2) Sederhanakan aljabar pangkat dimensi; (3) Tolak rumus jika ruas kiri $\ne$ ruas kanan atau jika dua suku berpenjumlahan berbeda dimensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Seorang pemodel menuliskan jarak jangkauan proyektil $R = v_0^2 \sin(2\theta) / g^2$. Pemeriksaan dimensi memberi $[v_0^2]/[g^2] = (\text{L}^2\text{T}^{-2})/(\text{L}^2\text{T}^{-4}) = \text{T}^2$, padahal $R$ berdimensi $\text{L}$; pangkat $g$ pasti keliru (seharusnya $g^1$). Latihan: Periksa apakah rumus kecepatan terminal $v_t = \sqrt{mg / (b\rho A)}$ konsisten secara dimensi jika $m$ (kg), $g$ ($\text{m/s}^2$), $\rho$ ($\text{kg/m}^3$), $A$ ($\text{m}^2$), dan $b$ koefisien hambat tak-berdimensi. Kunci jawaban: $[mg/(\rho A)] = (\text{kg}\cdot\text{m/s}^2)/((\text{kg/m}^3)\cdot\text{m}^2) = \text{m}^2/\text{s}^2$, sehingga akarnya berdimensi $\text{m/s}$ (konsisten).</p>
  <h4>Batas Cakupan</h4><p>Analisis dimensi tidak dapat mendeteksi kesalahan konstanta pengali tak-berdimensi (misalnya faktor $1/2$ yang tertinggal).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat skrining wajib sebelum validasi data pada Bab 13 dan daftar periksa kesalahan Bab 16. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 9.1).</p>
  <h4>Kesalahan umum</h4><p>Berhenti memeriksa rumus hanya karena dimensinya sudah cocok, padahal faktor tak-berdimensi atau tanda positif/negatif masih keliru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Model Proporsionalitas, Laju Sesaat, dan Aproksimasi Linear</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada pemodelan relasi proporsional, penaksiran laju sesaat dari data, dan aproksimasi linear lokal; teori limit formal dibahas di buku kalkulus dasar.</p>
<p><strong>Catatan:</strong> Banyak model awal berangkat dari relasi proporsionalitas atau linierisasi lokal di sekitar titik operasi yang diketahui.</p>

  <details>
  <summary><h3>A. Proporsionalitas langsung dan kebalikan sebagai relasi laju</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan pernyataan proporsionalitas antar-besaran menjadi persamaan fungsi dan persamaan laju.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan hubungan proporsional langsung maupun kebalikan serta menyatakan konsekuensinya pada laju perubahan relatif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk $y = kx$ dan $y = k/x$ beserta konstanta kesebandingan</li>
    <li>Hubungan laju relatif $y'/y = x'/x$ pada proporsionalitas langsung</li>
    <li>Uji rasio $y/x$ atau hasil kali $x\cdot y$ pada data observasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Besaran $y$ berbanding lurus dengan $x$ jika $y = kx$ untuk suatu konstanta $k \ne 0$, dan berbanding terbalik jika $y = k/x$. Dalam kalkulus, diferensiasi implisit menghasilkan laju perubahan terkait $dy/dt = k\,dx/dt$ atau $dy/dt = -(k/x^2)\,dx/dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y = kx^n$: $\frac{dy/dt}{y} = n\frac{dx/dt}{x}$. Jika data $(x_i, y_i)$ berbanding lurus, maka $y_i/x_i \approx k$ konstan; jika berbanding terbalik, maka $x_i y_i \approx k$ konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Hukum Boyle pada suhu tetap menyatakan tekanan gas $P$ berbanding terbalik dengan volume $V$, $P = k/V$. Jika $P = 200\text{ kPa}$ saat $V = 0{,}5\text{ m}^3$, maka $k = 100\text{ kPa}\cdot\text{m}^3$. Saat volume dikompresi dengan laju $dV/dt = -0{,}02\text{ m}^3/\text{s}$ pada $V=0{,}5\text{ m}^3$, laju kenaikan tekanan adalah $dP/dt = -(100/0{,}5^2)(-0{,}02) = +8\text{ kPa/s}$. Latihan: Gaya hambat aerodinamika $F_d$ sebanding dengan kuadrat kecepatan $v^2$. Jika $F_d = 180\text{ N}$ pada $v = 20\text{ m/s}$, hitung $dF_d/dt$ saat $v=25\text{ m/s}$ dan percepatan $dv/dt = 1{,}5\text{ m/s}^2$. Kunci jawaban: $k = 180/400 = 0{,}45\text{ N}\cdot\text{s}^2/\text{m}^2$; $dF_d/dt = 2kv(dv/dt) = 2(0{,}45)(25)(1{,}5) = 33{,}75\text{ N/s}$.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada proporsionalitas pangkat tunggal; model alometrik umum dan regresi logaritmik dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menggunakan analisis satuan Bab 2 dan menjadi pintu masuk ke laju terkait Bab 7. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan hubungan linear $y = ax + b$ ($b \ne 0$) sebagai proporsionalitas murni sehingga keliru menguji rasio $y/x$.</p>
  </details>

  <details>
  <summary><h3>B. Laju perubahan rata-rata versus laju sesaat pada data empiris</h3></summary>
  <p><strong>Catatan:</strong> Penafsiran kemiringan garis sekan versus garis singgung saat memodelkan data perubahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan laju perubahan rata-rata pada suatu selang dan laju sesaat di satu titik, serta menaksir laju sesaat dari tabel data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Laju rata-rata $[f(b)-f(a)]/(b-a)$ pada selang pengamatan</li>
    <li>Penaksiran laju sesaat dengan selisih simetris $[f(t+h)-f(t-h)]/(2h)$</li>
    <li>Interpretasi fisik perbedaan kedua laju saat fungsi cekung</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju perubahan rata-rata $f$ pada $[a,b]$ adalah $\frac{f(b)-f(a)}{b-a}$, sedangkan laju sesaat di $t=a$ adalah $\lim_{h\to 0}\frac{f(a+h)-f(a)}{h} = f'(a)$. Pada tabel data diskret berjarak $h$, hampiran selisih terpusat $\frac{f(t+h)-f(t-h)}{2h}$ memberi taksiran orde lebih akurat daripada selisih maju.</p>
  <h4>Rumus &amp; prosedur</h4><p>Taksiran laju di titik dalam: $f'(t_i) \approx \frac{f(t_{i+1}) - f(t_{i-1})}{t_{i+1} - t_{i-1}}$ untuk jarak seragam. Untuk ujung selang kiri: $f'(t_0) \approx \frac{f(t_1)-f(t_0)}{t_1-t_0}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jumlah pengguna aktif aplikasi tercatat $12{,}4$ ribu (hari ke-2), $15{,}8$ ribu (hari ke-4), dan $20{,}6$ ribu (hari ke-6). Laju rata-rata pada $[2,6]$ adalah $(20{,}6-12{,}4)/4 = 2{,}05\text{ ribu/hari}$, dan taksiran laju sesaat pada hari ke-4 dengan selisih terpusat adalah $(20{,}6-12{,}4)/(6-2) = 2{,}05\text{ ribu/hari}$ (karena selang simetris); bandingkan dengan selisih maju pada $[4,6]$ yaitu $(20{,}6-15{,}8)/2 = 2{,}40\text{ ribu/hari}$. Latihan: Volume air waduk tercatat $V(0)=400$, $V(3)=436$, $V(6)=484$ ribu $\text{m}^3$ ($t$ dalam jam). Taksir laju pengisian sesaat pada $t=3$ jam. Kunci jawaban: $V'(3) \approx (484-400)/(6-0) = 14\text{ ribu m}^3/\text{jam}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penghalusan derau frekuensi tinggi yang dibahas pada Subbab 13D.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi pemodelan data empiris Bab 13 dan metode beda hingga Bab 14. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 3.1 & 3.4).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan laju rata-rata selama selang panjang sebagai laju sesaat di titik akhir ketika proses mengalami percepatan.</p>
  </details>

  <details>
  <summary><h3>C. Aproksimasi linear lokal di sekitar titik operasi</h3></summary>
  <p><strong>Catatan:</strong> Penggantian fungsi tak-linear yang rumit dengan garis singgungnya di sekitar titik kerja tertentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun model aproksimasi linear $L(x)$ di sekitar titik $x=a$ dan menghitung taksiran perubahan keluaran akibat perubahan kecil masukan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus linearisasi $L(x) = f(a) + f'(a)(x-a)$</li>
    <li>Notasi diferensial $\Delta y \approx dy = f'(a)\,dx$</li>
    <li>Penerapan pada kalibrasi sensor dan titik operasi sistem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aproksimasi linear dari fungsi terdiferensialkan $f$ di sekitar $x=a$ adalah fungsi linear $L(x) = f(a) + f'(a)(x-a)$. Untuk simpangan kecil $\Delta x = x - a$, perubahan nilai fungsi dihampiri oleh diferensial $dy = f'(a)\Delta x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur linearisasi: (1) Tentukan titik operasi $a$ dan hitung $f(a)$; (2) Hitung turunan pertama $f'(a)$; (3) Susun $L(x) = f(a) + f'(a)(x-a)$; (4) Hitung taksiran $f(a+\Delta x) \approx L(a+\Delta x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Daya dorong turbin angin kecil $P(v) = 0{,}5 v^3$ (kW) di sekitar kecepatan angin acuan $v=10\text{ m/s}$ memiliki $P(10)=500\text{ kW}$ dan $P'(v) = 1{,}5v^2 \Rightarrow P'(10)=150\text{ kW/(m/s)}$. Model linear lokalnya adalah $L(v) = 500 + 150(v-10)$. Untuk $v=10{,}4\text{ m/s}$, taksiran linear memberi $500 + 150(0{,}4) = 560\text{ kW}$ (nilai eksak $0{,}5(10{,}4)^3 = 562{,}43\text{ kW}$, selisih $0{,}43\%$). Latihan: Buat aproksimasi linear untuk $f(x) = \sqrt{1 + 0{,}5x}$ di sekitar $x=0$, lalu taksir $f(0{,}12)$. Kunci jawaban: $f(0)=1$, $f'(0)=0{,}25$, $L(x)=1+0{,}25x$; $L(0{,}12)=1{,}03$ (eksak $\sqrt{1{,}06}\approx 1{,}02956$).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk fungsi terdiferensialkan pada selang sempit di sekitar titik $a$.</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi analisis sensitivitas lokal pada Bab 15 dan perambatan galat pada Subbab 15B. Rujukan: Jerison (2010), 18.01SC Single Variable Calculus, MIT OpenCourseWare (Unit 2 Part A); Strang & Herman (2016), Vol. 1 (Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Memakai model aproksimasi linear di sekitar $x=a$ untuk memprediksi nilai saat $\Delta x$ besar tanpa mengevaluasi kelengkungan fungsi.</p>
  </details>

  <details>
  <summary><h3>D. Penaksiran galat aproksimasi dengan turunan kedua</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran batas atas galat linearisasi menggunakan sisa Taylor orde kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung batas atas galat aproksimasi linear $|f(x)-L(x)|$ menggunakan nilai maksimum $|f''|$ pada selang yang ditinjau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peran turunan kedua $f''$ sebagai ukuran kelengkungan</li>
    <li>Rumus batas galat $|E(x)| \le \frac{1}{2}M|x-a|^2$</li>
    <li>Penentuan lebar selang aman $|x-a|$ agar galat di bawah toleransi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Galat aproksimasi linear adalah $E(x) = f(x) - L(x)$. Menurut Teorema Taylor, untuk suatu $c$ di antara $a$ dan $x$, berlaku $E(x) = \frac{1}{2}f''(c)(x-a)^2$. Jika $|f''(t)| \le M$ pada selang $[a-d, a+d]$, maka $|E(x)| \le \frac{1}{2}Md^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk membatasi galat $|E(x)| \le \epsilon$, lebar simpangan maksimum dari titik operasi $a$ memenuhi $d_{\text{maks}} = \sqrt{2\epsilon / M}$ dengan $M = \max_{t \in [a-d,a+d]} |f''(t)|$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada fungsi $f(x) = \sin(x)$ di sekitar $a=0$, $L(x)=x$ dan $|f''(t)| = |\sin(t)| \le 1$ ($M=1$). Agar galat $|\sin(x) - x| \le 0{,}005$, batas simpangan $d \le \sqrt{2(0{,}005)/1} = 0{,}1\text{ rad}$ ($\approx 5{,}73^\circ$). Faktanya $\sin(0{,}1) \approx 0{,}09983$, galatnya $0{,}00017 < 0{,}005$ (lebih ketat lagi dengan $|\sin t| \le 0{,}1$). Latihan: Untuk $f(x)=e^x$ di sekitar $a=0$ ($L(x)=1+x$) pada selang $[0, 0{,}2]$ dengan $e^{0{,}2} < 1{,}23$, hitung batas atas galat menggunakan $M=1{,}23$. Kunci jawaban: $|E(x)| \le \frac{1}{2}(1{,}23)(0{,}2)^2 = 0{,}0246$ (galat aktual $e^{0{,}2}-1{,}2 \approx 0{,}0214$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas deret Taylor tak hingga atau uji kekonvergenan deret pangkat (cakupan kalkulus deret).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Subbab 3C dan menjadi dasar peringatan ekstrapolasi pada Bab 16. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 6.3); Jerison (2010), MIT OCW 18.01SC (Unit 5 Part B).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai $f''(a)$ di titik pusat sebagai $M$ tanpa mengecek apakah $|f''(t)|$ membesar di ujung selang $[a-d, a+d]$.</p>
  </details>

  <details>
  <summary><h3>E. Batas keberlakuan model linear terhadap perilaku tak-linear</h3></summary>
  <p><strong>Catatan:</strong> Pengenalan fenomena kejenuhan, ambang batas, dan umpan balik kuadratik yang tidak tertangkap oleh model linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala fisik atau ekonomi yang menolak pemodelan linear dan menentukan kapan model tak-linear wajib dipakai.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan pertumbuhan linear versus eksponensial dan logistik</li>
    <li>Tanda-tanda kegagalan linearitas pada data (lengkungan sistematis)</li>
    <li>Transisi dari model linear lokal ke model mekanistik tak-linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model linear global mengasumsikan laju perubahan konstan ($f''(x)=0$). Model ini gagal ketika sistem mengalami kejenuhan kapasitas, hambatan yang meningkat terhadap kecepatan (seperti $v^2$), atau umpan balik pengali terhadap ukuran sistem sendiri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria penolakan model linear: jika selisih relatif antara dua laju berurutan $\frac{|f'(x_2)-f'(x_1)|}{|f'(x_1)|}$ melebihi ambang toleransi aplikasi (misalnya $>10\%$), atau plot residual menunjukkan pola lengkung kuadratik sistematis, gunakan model tak-linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pegas baja yang ditarik gaya $F$, hukum Hooke linear $F = 200 x$ (N, $x$ dalam m) akurat hingga $x=0{,}05\text{ m}$ ($F=10\text{ N}$). Ketika data pada $x=0{,}08\text{ m}$ terukur $19{,}2\text{ N}$ (bukan $16\text{ N}$), penyimpangan $+20\%$ menandakan wilayah pengerasan tak-linear $F = 200x + k_3 x^3$ dengan $k_3 = (19{,}2-16)/0{,}08^3 = 6.250\text{ N/m}^3$. Latihan: Suatu model linear memprediksi produksi $Y(t) = 100 + 20t$ unit/hari, namun data menunjukkan $Y(0)=100$, $Y(2)=144$, dan $Y(4)=207$. Hitung persentase galat pada $t=4$ dan simpulkan apakah model linear memadai. Kunci jawaban: Prediksi linear $Y(4)=180$; galat $(207-180)/207 \approx 13{,}0\%$ dengan laju makin cepat, sehingga model eksponensial atau kuadratik lebih sesuai.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan metode regresi polinomial penuh yang dibahas pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 3 dengan model proyektil berhambat udara Bab 4 dan pertumbuhan logistik Bab 9. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 3–4).</p>
  <h4>Kesalahan umum</h4><p>Mempertahankan model linear hanya karena koefisien korelasi $R^2$ tampak tinggi pada rentang sempit, lalu mengekstrapolasinya ke rentang lebar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Pemodelan Kinematika Proyektil dengan dan tanpa Hambatan Udara</h2></summary>

<p><strong>Batas bab:</strong> Bab ini memodelkan gerak dua dimensi melalui integrasi percepatan dan perbandingan model ideal versus berhambat udara; sistem PDB terkopel non-linear penuh dibahas di Buku 37.</p>
<p><strong>Catatan:</strong> Gerak proyektil adalah studi kasus klasik bagaimana penambahan satu asumsi realistis (hambatan udara) mengubah formulasi dan hasil keputusan.</p>

  <details>
  <summary><h3>A. Persamaan gerak parabola ideal dari integrasi percepatan konstan</h3></summary>
  <p><strong>Catatan:</strong> Penurunan persamaan posisi dan kecepatan proyektil dari integrasi vektor percepatan gravitasi konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan parametrik lintasan proyektil $x(t)$ dan $y(t)$ beserta persamaan trajektori $y(x)$ melalui integrasi langsung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi percepatan horizontal nol dan gravitasi vertikal konstan $-g$</li>
    <li>Integrasi dua kali untuk memperoleh $v_x(t), v_y(t), x(t), y(t)$</li>
    <li>Eliminasi parameter $t$ menjadi bentuk kuadratik $y(x)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada model proyektil ideal, hambatan udara dan kelengkungan bumi diabaikan sehingga $a_x(t)=0$ dan $a_y(t)=-g$ ($g \approx 9{,}8\text{ m/s}^2$). Dengan kecepatan awal $v_0$ pada sudut elevasi $\theta$ dari titik $(0, y_0)$, integrasi menghasilkan posisi sebagai fungsi waktu $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$v_x(t) = v_0\cos\theta$, $v_y(t) = v_0\sin\theta - gt$; $x(t) = (v_0\cos\theta)t$, $y(t) = y_0 + (v_0\sin\theta)t - \frac{1}{2}gt^2$. Eliminasi $t = x/(v_0\cos\theta)$ memberi $y(x) = y_0 + x\tan\theta - \frac{g}{2v_0^2\cos^2\theta}x^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bola diluncurkan dari $y_0=0$ dengan $v_0 = 20\text{ m/s}$ pada $\theta = 45^\circ$ ($g=9{,}8\text{ m/s}^2$). Maka $x(t)=10\sqrt{2}\,t$ dan $y(t)=10\sqrt{2}\,t - 4{,}9t^2$. Pada $t=1\text{ s}$, posisi bola $(14{,}14\text{ m}; 9{,}24\text{ m})$. Latihan: Sebuah proyektil ditembakkan dari tebing $y_0 = 15\text{ m}$ dengan $v_0=30\text{ m/s}$ mendatar ($\theta=0^\circ$, $g=9{,}8\text{ m/s}^2$). Hitung waktu jatuh ke dasar dan jarak mendatarnya. Kunci jawaban: $15 - 4{,}9t^2 = 0 \Rightarrow t = \sqrt{15/4{,}9} \approx 1{,}75\text{ s}$; $x = 30(1{,}75) \approx 52{,}49\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada percepatan gravitasi konstan dekat permukaan bumi dan mengabaikan gaya angkat (Magnus).</p>
  <h4>Keterkaitan</h4><p>Menggunakan integrasi dasar dari Subbab 1E dan menjadi baseline untuk perbandingan dengan Subbab 4C. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 7.1–7.2); Giordano, Fox, & Horton (2014), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kecepatan total $v_0$ langsung ke persamaan vertikal $y(t)$ tanpa mengalikan dengan $\sin\theta$.</p>
  </details>

  <details>
  <summary><h3>B. Jarak jangkauan maksimum, waktu terbang, dan tinggi puncak</h3></summary>
  <p><strong>Catatan:</strong> Penentuan titik ekstremum dan akar lintasan menggunakan syarat turunan pertama $dy/dt = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung waktu puncak, tinggi maksimum, waktu terbang total, dan sudut jangkauan maksimum pada bidang datar menggunakan kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan tinggi puncak saat $v_y(t) = dy/dt = 0$</li>
    <li>Penentuan sudut optimal $dR/d\theta = 0$ untuk jangkauan terjauh</li>
    <li>Modifikasi kondisi ketika titik jatuh tidak sejajar dengan titik luncur ($y_0 \ne 0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi puncak $y_{\text{maks}}$ dicapai ketika komponen kecepatan vertikal bernilai nol ($dy/dt=0$). Jangkauan mendatar $R(\theta)$ adalah nilai $x(t_{\text{jatuh}})$ saat $y(t_{\text{jatuh}})=0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y_0=0$: $t_{\text{puncak}} = \frac{v_0\sin\theta}{g}$, $y_{\text{maks}} = \frac{v_0^2\sin^2\theta}{2g}$, $t_{\text{total}} = 2t_{\text{puncak}}$, dan $R(\theta) = \frac{v_0^2\sin(2\theta)}{g}$. Turunan $R'(\theta) = \frac{2v_0^2\cos(2\theta)}{g} = 0$ memberi $\theta_{\text{opt}} = 45^\circ$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $v_0=40\text{ m/s}$, $\theta=30^\circ$, dan $g=9{,}8\text{ m/s}^2$ dari tanah ($y_0=0$): $t_{\text{puncak}} = 40(0{,}5)/9{,}8 \approx 2{,}04\text{ s}$, $y_{\text{maks}} = 400/19{,}6 \approx 20{,}41\text{ m}$, dan $R = 1.600\sin(60^\circ)/9{,}8 \approx 141{,}39\text{ m}$. Latihan: Untuk $v_0=25\text{ m/s}$ dari $y_0=0$ ($g=9{,}8\text{ m/s}^2$), hitung jangkauan pada $\theta=45^\circ$ dan $\theta=60^\circ$. Kunci jawaban: $R(45^\circ)=625/9{,}8 \approx 63{,}78\text{ m}$; $R(60^\circ)=625\sin(120^\circ)/9{,}8 \approx 55{,}23\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Rumus $\theta_{\text{opt}}=45^\circ$ hanya berlaku jika $y_{\text{awal}} = y_{\text{akhir}}$ dan tanpa hambatan udara.</p>
  <h4>Keterkaitan</h4><p>Menerapkan optimasi turunan pertama yang diperluas pada Bab 11 dan dibandingkan dengan hasil berhambat udara pada Subbab 4E. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $t_{\text{total}} = 2 t_{\text{puncak}}$ ketika proyektil diluncurkan dari atas gedung ($y_0 > 0$) menuju permukaan tanah.</p>
  </details>

  <details>
  <summary><h3>C. Penambahan gaya hambat linear pada arah vertikal dan horizontal</h3></summary>
  <p><strong>Catatan:</strong> Formulasi model gerak proyektil ketika gaya hambat udara sebanding dengan kecepatan ($F_d = -bv$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun persamaan diferensial gerak berhambat linear pada komponen $x$ dan $y$ serta menghitung posisi pada waktu tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan suku redaman $-kv_x$ dan $-kv_y$ dengan $k=b/m$</li>
    <li>Solusi analitik $x(t)$ dan $y(t)$ untuk hambatan linear</li>
    <li>Konsep kecepatan terminal $v_{\text{term}} = g/k$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada rezim aliran lambat atau partikel kecil, hambatan udara dapat dimodelkan linear terhadap kecepatan: $dv_x/dt = -kv_x$ dan $dv_y/dt = -g - kv_y$, dengan $k = b/m$ ($\text{s}^{-1}$). Kecepatan terminal vertikal terjadi saat $dv_y/dt=0$, yaitu $v_{\text{term}} = -g/k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasi memberi $x(t) = \frac{v_{x0}}{k}(1 - e^{-kt})$ dan $y(t) = y_0 - \frac{g}{k}t + \frac{1}{k}\left(v_{y0} + \frac{g}{k}\right)(1 - e^{-kt})$. Perhatikan $x(t)$ memiliki asimtot vertikal $x_{\text{maks}} = v_{x0}/k$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah bola ringan ditembakkan dengan $v_{x0}=20\text{ m/s}$, $v_{y0}=20\text{ m/s}$, $y_0=0$, $g=9{,}8\text{ m/s}^2$, dan $k=0{,}2\text{ s}^{-1}$. Jarak horizontal asimtotiknya $x_{\text{maks}} = 20/0{,}2 = 100\text{ m}$. Pada $t=2\text{ s}$, $x(2) = 100(1-e^{-0{,}4}) \approx 32{,}97\text{ m}$ (tanpa hambatan: $40\text{ m}$), sedangkan $y(2) = -98 + 5(69)(1-e^{-0{,}4}) \approx 15{,}74\text{ m}$. Latihan: Untuk $k=0{,}25\text{ s}^{-1}$ dan $g=9{,}8\text{ m/s}^2$, tentukan kecepatan terminal ke bawah dan $x(4)$ jika $v_{x0}=15\text{ m/s}$. Kunci jawaban: $|v_{\text{term}}| = 9{,}8/0{,}25 = 39{,}2\text{ m/s}$; $x(4) = 60(1 - e^{-1}) \approx 37{,}93\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Hambatan linear hanya merupakan hampiran untuk kecepatan rendah; pada kecepatan tinggi hambatan sebanding $v^2$ (memerlukan metode numerik Bab 14).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan dampak langsung revisi asumsi Bab 1 dan menggunakan skala waktu $\tau_c=1/k$ dari Subbab 2D. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa dengan hambatan linear, lintasan tetap simetris antara fase naik dan fase turun.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan lintasan ideal versus lintasan berhambat udara</h3></summary>
  <p><strong>Catatan:</strong> Analisis kuantitatif asimetri lintasan, pemendekan jangkauan, dan pergeseran titik puncak akibat hambatan udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan lintasan ideal dan lintasan berhambat linear menggunakan ukuran selisih jangkauan, tinggi puncak, dan sudut jatuh.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asimetri lintasan: waktu turun lebih lama atau lintasan menukik lebih curam</li>
    <li>Penurunan tinggi puncak dan jangkauan mendatar relatif terhadap model ideal</li>
    <li>Deret Taylor kecil $kt \ll 1$ untuk menaksir koreksi orde pertama hambatan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dibandingkan lintasan parabola simetris, lintasan berhambat linear memiliki $x_{\text{puncak}}$ yang bergeser lebih dekat ke titik luncur dan bagian menurun yang lebih curam daripada bagian menaik. Untuk $kt \ll 1$, ekspansi $1 - e^{-kt} \approx kt - \frac{1}{2}k^2 t^2$ mengembalikan suku parabola plus koreksi orde pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $kt \ll 1$: $x(t) \approx v_{x0}t - \frac{1}{2}k v_{x0}t^2$, memperlihatkan perlambatan horizontal konstan semu $-kv_{x0}$. Selisih jangkauan relatif didefinisikan sebagai $\delta R = (R_{\text{ideal}} - R_{\text{hambat}})/R_{\text{ideal}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $v_0=28{,}28\text{ m/s}$, $\theta=45^\circ$ ($v_{x0}=v_{y0}=20\text{ m/s}$), jangkauan idealnya $R_{\text{ideal}} = 2(20)(20)/9{,}8 \approx 81{,}63\text{ m}$. Dengan $k=0{,}2\text{ s}^{-1}$, pada $t=3{,}58\text{ s}$ proyektil mencapai tanah ($y\approx 0$) dengan $x \approx 100(1-e^{-0{,}716}) \approx 51{,}13\text{ m}$, sehingga hambatan mengurangi jangkauan sebesar $37{,}4\%$. Latihan: Gunakan hampiran $x(t) \approx v_{x0}(t - \frac{1}{2}kt^2)$ untuk menaksir $x(1)$ jika $v_{x0}=20\text{ m/s}$ dan $k=0{,}1\text{ s}^{-1}$, lalu bandingkan dengan nilai eksak $200(1-e^{-0{,}1})$. Kunci jawaban: Hampiran $20(1-0{,}05)=19{,}00\text{ m}$; eksak $200(1-0{,}904837)=19{,}03\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis pergeseran $t_{\text{jatuh}}$ untuk hambatan linear memerlukan pemecahan persamaan transenden secara numerik (Newton/bisection).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan peran aproksimasi Taylor dari Subbab 3D dalam menyederhanakan model dinamis. Rujukan: Giordano, Fox, & Horton (2014), Bab 11; Strang & Herman (2016), Calculus Volume 2 (Bab 6.3).</p>
  <h4>Kesalahan umum</h4><p>Memakai waktu terbang model ideal untuk menghitung posisi horizontal pada model berhambat udara.</p>
  </details>

  <details>
  <summary><h3>E. Kalibrasi sudut luncur optimal di bawah keterbatasan ruang</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian sudut elevasi agar proyektil melewati rintangan atau memaksimalkan jangkauan dalam ruang terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan sudut luncur yang memenuhi syarat batas ruang (seperti tinggi atap maksimum atau tembok penghalang) menggunakan persamaan trajektori.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kendala tinggi atap $y_{\text{maks}} \le H_{\text{atap}}$ membatasi $\sin\theta$</li>
    <li>Syarat lintasan melewati titik sasaran atau penghalang $(x_p, y_p)$</li>
    <li>Pergeseran sudut jangkauan optimal menjadi $< 45^\circ$ saat ada hambatan udara</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam desain sistem penyemprotan atau peluncuran dalam ruangan, sudut $\theta$ harus dipilih di dalam domain layak $\{\theta : y_{\text{maks}}(\theta) \le H_{\text{atap}}\}$ sambil tetap mencapai jangkauan target $x_{\text{target}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kendala atap: $\frac{v_0^2\sin^2\theta}{2g} \le H_{\text{atap}} \Rightarrow \sin\theta \le \frac{\sqrt{2gH_{\text{atap}}}}{v_0}$. Pada model trajektori $y(x)$, syarat mengenai titik $(x_t, y_t)$ menghasilkan persamaan kuadrat terhadap $u = \tan\theta$: $\frac{gx_t^2}{2v_0^2}(1+u^2) - x_t u + (y_t - y_0) = 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Nosel pemadam menyemprotkan air dengan $v_0 = 20\text{ m/s}$ ($g=9{,}8\text{ m/s}^2$) di dalam gudang berplafon $H_{\text{atap}} = 8\text{ m}$ ($y_0=0$). Batas sudutnya $\sin\theta \le \sqrt{2(9{,}8)(8)}/20 = 12{,}52/20 = 0{,}626 \Rightarrow \theta \le 38{,}77^\circ$. Pada $\theta=38{,}77^\circ$, jangkauan ideal mencapai $R = 400\sin(77{,}54^\circ)/9{,}8 \approx 39{,}85\text{ m}$. Latihan: Untuk $v_0=14\text{ m/s}$ dan $H_{\text{atap}}=5\text{ m}$ ($g=9{,}8\text{ m/s}^2$), tentukan sudut elevasi maksimum yang diizinkan. Kunci jawaban: $\sin\theta \le \sqrt{2(9{,}8)(5)}/14 = \sqrt{98}/14 \approx 0{,}7071 \Rightarrow \theta \le 45^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan persamaan trajektori ideal untuk perhitungan analitik tertutup; dengan hambatan udara, penentuan sudut optimal dilakukan secara numerik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan gerak proyektil dengan optimasi terkendala pada Bab 11. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7); Giordano, Fox, & Horton (2014), Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memilih sudut $45^\circ$ secara otomatis tanpa memeriksa apakah tinggi puncak $v_0^2\sin^2(45^\circ)/(2g)$ menabrak langit-langit atau melebihi batas ruang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pemodelan Fungsi Penggal (Piecewise) dan Biaya Berjenjang</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada pemodelan, kekontinuan, dan integrasi fungsi penggal dalam aplikasi tarif, dosis, dan energi; teori ruang fungsi umum menjadi cakupan Buku 39.</p>
<p><strong>Catatan:</strong> Banyak sistem tarif, pajak, dan beban teknik berubah aturan pada ambang nilai tertentu sehingga harus dimodelkan secara penggal.</p>

  <details>
  <summary><h3>A. Formulasi fungsi penggal untuk tarif dan pajak progresif</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan aturan tarif bertingkat atau batas kapasitas menjadi fungsi penggal yang kontinu maupun diskret.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan model fungsi penggal $f(x)$ yang tepat untuk tarif progresif, biaya pengiriman berjenjang, atau aturan ambang fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik ambang (*breakpoint*) dan selang domain masing-masing cabang</li>
    <li>Pencegahan lompatan tak-diinginkan pada tarif marjinal berjenjang</li>
    <li>Evaluasi nilai fungsi dan laju marjinal di setiap cabang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi penggal (*piecewise function*) mendefinisikan ekspresi berbeda pada selang domain yang saling lepas. Pada tarif progresif murni (seperti pajak penghasilan atau tarif listrik per blok), tarif baru hanya dikenakan pada selisih di atas ambang $x_k$, sehingga fungsi total tetap kontinu di $x_k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk dua blok tarif ($r_1$ pada $[0, x_1]$ dan $r_2$ di atas $x_1$): $C(x) = r_1 x$ jika $0 \le x \le x_1$, dan $C(x) = r_1 x_1 + r_2(x - x_1)$ jika $x > x_1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tarif air bersih menetapkan Rp4.000/$\text{m}^3$ untuk $0 \le x \le 10\text{ m}^3$ dan Rp6.500/$\text{m}^3$ untuk pemakaian di atas $10\text{ m}^3$. Model kontinu-nya adalah $C(x) = 4.000x$ ($0\le x\le 10$) dan $C(x) = 40.000 + 6.500(x-10)$ ($x>10$). Untuk $x=18\text{ m}^3$, biaya total adalah $40.000 + 6.500(8) = \text{Rp}92.000$. Latihan: Susun fungsi biaya listrik $B(E)$ jika $0\le E\le 100$ kWh dikenakan Rp1.200/kWh dan kelebihan di atas $100$ kWh dikenakan Rp1.500/kWh, lalu hitung $B(160)$. Kunci jawaban: $B(E)=1.200E$ ($0\le E\le 100$) dan $B(E)=120.000+1.500(E-100)$ ($E>100$); $B(160)=120.000+90.000=\text{Rp}210.000$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada variabel tunggal dengan jumlah cabang berhingga.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi analisis kekontinuan pada Subbab 5B dan fungsi biaya Bab 10. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 1.1 & 2.4).</p>
  <h4>Kesalahan umum</h4><p>Mengalikan seluruh volume $x$ dengan tarif blok tertinggi ($6.500x$) alih-alih hanya kelebihannya $(x - 10)$, yang menimbulkan lonjakan diskontinu di titik ambang.</p>
  </details>

  <details>
  <summary><h3>B. Kekontinuan fungsi dan titik patah (kink) pada biaya marjinal</h3></summary>
  <p><strong>Catatan:</strong> Pemeriksaan kekontinuan serta ketak-terdiferensialkan di titik sambung fungsi penggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji kekontinuan dan keberadaan turunan pada titik ambang $x_k$ menggunakan limit kiri dan limit kanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kontinu $\lim_{x\to x_k^-} f(x) = \lim_{x\to x_k^+} f(x) = f(x_k)$</li>
    <li>Titik patah (*corner/kink*) ketika turunan kiri $\ne$ turunan kanan</li>
    <li>Dampak titik patah terhadap metode optimasi berbasis $f'(x)=0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi penggal kontinu di $x_k$ jika cabang kiri dan cabang kanan bertemu pada nilai yang sama. Namun, apabila kemiringan cabang kiri $f'_-(x_k)$ berbeda dari kemiringan cabang kanan $f'_+(x_k)$, $x_k$ merupakan titik patah di mana $f'(x_k)$ tidak ada.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji sambungan di $x_k$: (1) Cek $\lim_{x\to x_k^-} f(x) = f_{\text{kanan}}(x_k)$; (2) Bandingkan $f'_-(x_k)$ dengan $f'_+(x_k)$. Bila $f'_-(x_k) \ne f'_+(x_k)$, titik $x_k$ harus diperiksa terpisah sebagai kandidat ekstremum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tarif air Subbab 5A di $x_1=10$, $\lim_{x\to 10^-} C(x) = 40.000 = \lim_{x\to 10^+} C(x)$, sehingga $C(x)$ kontinu. Tetapi $C'_-(10) = 4.000$ sedangkan $C'_+(10) = 6.500$, sehingga $x=10$ adalah titik patah (tarif marjinal melompat). Latihan: Tentukan nilai konstanta $a$ agar fungsi beban $g(t) = 3t^2$ ($t \le 2$) dan $g(t) = at + 4$ ($t > 2$) kontinu di $t=2$, lalu periksa apakah $g'(2)$ ada. Kunci jawaban: $3(2)^2 = 12 = 2a + 4 \Rightarrow a = 4$; turunan kiri $g'_-(2)=6(2)=12$ sedangkan $g'_+(2)=4$, sehingga $g'(2)$ tidak ada (titik patah).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fungsi tergeneralisasi atau distribusi Dirac untuk turunan fungsi tangga.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kekontinuan kalkulus dengan optimasi titik sudut pada Subbab 5D dan peringatan Bab 16. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 2.4 & 3.2).</p>
  <h4>Kesalahan umum</h4><p>Mencari ekstremum fungsi penggal hanya dengan menyelesaikan $f'(x)=0$ dan melupakan titik sambung $x_k$ di mana turunan tidak terdefinisi.</p>
  </details>

  <details>
  <summary><h3>C. Integrasi fungsi penggal untuk total akumulasi biaya dan energi</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan integral tentu dari laju yang berubah secara penggal dengan memecah selang integrasi di setiap titik ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung total akumulasi dari laju penggal dengan menerapkan sifat aditif selang integral tentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan integral $\int_a^b f(x)\,dx = \int_a^{x_1} f_1(x)\,dx + \int_{x_1}^b f_2(x)\,dx$</li>
    <li>Interpretasi fisik fungsi akumulasi $F(t) = \int_0^t r(s)\,ds$ yang kontinu meski $r(s)$ melompat</li>
    <li>Penerapan pada profil daya beban listrik dan kurva laju aliran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika laju $r(t)$ berbentuk fungsi penggal dengan titik lompat atau patah pada $t_1, t_2, \dots, t_m$ di dalam $[a,b]$, integral tentu dihitung dengan menjumlahkan integral pada setiap subselang di mana aturan $r(t)$ tunggal. Fungsi akumulasi $R(t)=\int_a^t r(s)\,ds$ tetap kontinu pada titik lompat $r(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\int_a^b r(t)\,dt = \int_a^{t_1} r_1(t)\,dt + \int_{t_1}^{t_2} r_2(t)\,dt + \dots + \int_{t_m}^b r_{m+1}(t)\,dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Laju konsumsi air pompa adalah $r(t) = 10t$ L/menit untuk $0\le t \le 4$ dan konstan $r(t) = 40$ L/menit untuk $4 < t \le 10$. Total volume yang dipompa dalam $10$ menit adalah $\int_0^4 10t\,dt + \int_4^{10} 40\,dt = [5t^2]_0^4 + 40(10-4) = 80 + 240 = 320\text{ L}$. Latihan: Laju aliran daya panel surya dimodelkan $P(t) = 2t$ kW ($0\le t\le 3$) dan $P(t) = 6 - 1{,}5(t-3)$ kW ($3 < t \le 7$). Hitung total energi (kWh) dari $t=0$ sampai $t=7$. Kunci jawaban: $\int_0^3 2t\,dt + \int_3^7 (10{,}5 - 1{,}5t)\,dt = [t^2]_0^3 + [10{,}5t - 0{,}75t^2]_3^7 = 9 + (73{,}5 - 36{,}75) - (31{,}5 - 6{,}75) = 9 + 12 = 21\text{ kWh}$.</p>
  <h4>Batas Cakupan</h4><p>Fungsi penggal harus terbatas dan kontinu penggal agar terintegralkan secara Riemann.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan surplus konsumen/produsen pada Bab 10 dan aturan integrasi numerik komposit Bab 13. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 5.2).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh batas $[a,b]$ ke salah satu rumus cabang tanpa memecah selang integrasi di titik ambang.</p>
  </details>

  <details>
  <summary><h3>D. Optimasi pada batas selang dan titik sudut fungsi penggal</h3></summary>
  <p><strong>Catatan:</strong> Pencarian nilai minimum atau maksimum global ketika model biaya atau laba memiliki titik patah atau lompatan diskon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan nilai optimal fungsi penggal dengan mengevaluasi titik stasioner tiap cabang, titik patah, serta titik ujung selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daftar lengkap titik kritis: $f'(x)=0$ di tiap interior, titik patah/diskontinu, dan ujung selang</li>
    <li>Studi kasus diskon kuantitas atau penalti lembur</li>
    <li>Perbandingan nilai objektif untuk memilih cabang terbaik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada fungsi penggal $f(x)$ di selang $[a,b]$, nilai ekstremum global dapat muncul bukan hanya di titik dalam yang memenuhi $f'(x)=0$, melainkan juga di titik sambung $x_k$ (titik patah atau diskontinuitas) maupun ujung selang $a$ dan $b$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur optimasi penggal: (1) Cari $x$ pada tiap selang terbuka $(x_{k-1}, x_k)$ di mana $f_k'(x)=0$; (2) Kumpulkan semua titik sambung $x_k$ (cek limit kiri dan kanan bila diskontinu) serta ujung $a, b$; (3) Bandingkan semua nilai fungsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Biaya produksi per unit $c(q) = 50 + 200/q$ ($1\le q < 20$) dan $c(q) = 42 + 240/q$ ($20\le q \le 40$) karena diskon bahan baku mulai $q=20$. Pada cabang 1, $c(q)$ turun hingga batas $q\to 20^-$ dengan nilai mendekati $50+10=60$; pada cabang 2, $c(q)$ turun hingga $q=40$ dengan $c(40)=42+6=48$. Jadi biaya rata-rata minimum adalah $48$ di $q=40$. Latihan: Fungsi laba penggal adalah $\Pi(x) = -x^2 + 10x$ ($0\le x\le 4$) dan $\Pi(x) = -2x + 32$ ($4 < x \le 10$). Tentukan nilai maksimum $\Pi(x)$ beserta nilai $x$-nya. Kunci jawaban: Cabang 1 punya $f'(x)=-2x+10=0$ di $x=5$ (di luar $[0,4]$!), sehingga pada $[0,4]$ nilai maksimum di $x=4$ adalah $\Pi(4)=24$. Cabang 2 turun dari $\lim_{x\to 4^+} \Pi(x) = 24$ ke $\Pi(10)=12$. Jadi maksimum globalnya adalah $24$ pada $x=4$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman bilangan bulat campuran (cakupan Riset Operasi).</p>
  <h4>Keterkaitan</h4><p>Memperluas teori optimasi menuju kasus non-mulus di Bab 11 dan Bab 16. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.3).</p>
  <h4>Kesalahan umum</h4><p>Menerima akar $f_k'(x)=0$ sebagai solusi optimal tanpa mengecek apakah akar tersebut berada di dalam domain cabang ke-$k$.</p>
  </details>

  <details>
  <summary><h3>E. Penghalusan (smoothing) fungsi penggal untuk pemodelan diferensiabel</h3></summary>
  <p><strong>Catatan:</strong> Penggantian fungsi tangga atau sudut tajam dengan fungsi halus (sigmoid atau polinomial kubik) ketika sistem fisik membutuhkan turunan kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghaluskan transisi fungsi penggal menggunakan fungsi sigmoid terparameter agar model menjadi terdiferensialkan untuk analisis numerik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan perlunya fungsi halus pada metode berbasis gradien atau PDB</li>
    <li>Penggunaan fungsi transisi sigmoid $\sigma_\alpha(x-x_0) = \frac{1}{1+e^{-\alpha(x-x_0)}}$</li>
    <li>Trade-off antara ketajaman transisi (nilai $\alpha$) dan kestabilan turunan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Penghalusan (*smoothing*) menggantikan fungsi loncatan bertangga $H(x-x_0)$ dengan fungsi transisi mulus $\sigma_\alpha(x-x_0) = \frac{1}{1 + e^{-\alpha(x-x_0)}}$ di mana parameter ketajaman $\alpha > 0$ mengendalikan lebar zona transisi sekitar $4/\alpha$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk transisi dari tingkat $A$ ($x < x_0$) ke tingkat $B$ ($x > x_0$): $f_\alpha(x) = A + \frac{B - A}{1 + e^{-\alpha(x - x_0)}}$. Nilai tengah di $x=x_0$ tepat $(A+B)/2$, dan kemiringan maksimumnya $\frac{\alpha(B-A)}{4}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah katup pengatur beralih dari bukaan $A=20\text{ L/s}$ ($p < 5\text{ bar}$) ke $B=60\text{ L/s}$ ($p > 5\text{ bar}$). Dengan $\alpha = 10\text{ bar}^{-1}$, fungsi halus $f_{10}(p) = 20 + \frac{40}{1+e^{-10(p-5)}}$ bernilai $40\text{ L/s}$ di $p=5$, dan pada $p=5{,}3\text{ bar}$ bernilai $20 + 40/(1+e^{-3}) \approx 58{,}10\text{ L/s}$ (sudah $95{,}3\%$ menuju $B$). Latihan: Hitung kemiringan maksimum kurva halus di $p=5\text{ bar}$ pada contoh di atas. Kunci jawaban: $f'_{10}(5) = \frac{10(60-20)}{4} = 100\text{ (L/s)/bar}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyambungan spline kubik umum untuk interpolasi titik data banyak.</p>
  <h4>Keterkaitan</h4><p>Membantu metode berbasis turunan pada Bab 14 dan perbaikan model pada Bab 17. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 3 & Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memilih nilai $\alpha$ terlalu besar sehingga secara numerik tetap menimbulkan turunan sangat curam (*stiffness*) atau *overflow* pada komputasi $e^{-\alpha(x-x_0)}$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Pemodelan Gejala Periodik dan Osilasi Terapan</h2></summary>

<p><strong>Batas bab:</strong> Bab ini memodelkan fungsi periodik berbasis data teramati menggunakan kalkulus satu variabel; persamaan osilator pegas harmonik orde dua menjadi cakupan Buku 36.</p>
<p><strong>Catatan:</strong> Fenomena musiman, siklus harian, dan beban berkala memerlukan pemodelan trigonometrik beserta kalkulus laju dan nilai rata-ratanya.</p>

  <details>
  <summary><h3>A. Parameter amplitudo, periode, frekuensi, dan pergeseran fase</h3></summary>
  <p><strong>Catatan:</strong> Penentuan keempat parameter model sinusoidal $y(t) = D + A\sin(\omega(t - t_0))$ dari informasi puncak dan lembah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengekstrak garis tengah $D$, amplitudo $A$, frekuensi sudut $\omega$, dan pergeseran waktu $t_0$ dari data maksimum dan minimum gejala periodik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $D = (y_{\text{maks}}+y_{\text{min}})/2$ dan $A = (y_{\text{maks}}-y_{\text{min}})/2$</li>
    <li>Konversi periode $T$ ke frekuensi sudut $\omega = 2\pi/T$</li>
    <li>Pemilihan model kosinus untuk puncak pada $t_p$ versus sinus untuk titik tengah naik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fungsi sinusoidal $y(t) = D + A\cos(\omega(t - t_p))$ memiliki nilai rata-rata/garis tengah $D$, simpangan maksimum $A > 0$, periode $T = 2\pi/\omega$, dan puncak yang terjadi pada $t = t_p + kT$ ($k \in \mathbb{Z}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kalibrasi dari dua ekstremum: (1) $D = \frac{y_{\text{maks}}+y_{\text{min}}}{2}$; (2) $A = \frac{y_{\text{maks}}-y_{\text{min}}}{2}$; (3) $\omega = \frac{2\pi}{T}$; (4) Jika puncak terjadi di $t_p$, gunakan $y(t) = D + A\cos\left(\frac{2\pi}{T}(t - t_p)\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu harian kota berosilasi periodik ($T=24$ jam) antara minimum $22^\circ\text{C}$ (pukul $04.00$) dan maksimum $32^\circ\text{C}$ (pukul $16.00$). Maka $D = (32+22)/2 = 27^\circ\text{C}$, $A = (32-22)/2 = 5^\circ\text{C}$, $\omega = 2\pi/24 = \pi/12\text{ rad/jam}$, dan puncak di $t_p=16$, sehingga $T(t) = 27 + 5\cos\left(\frac{\pi}{12}(t-16)\right)$. Pada $t=10$ (pukul $10.00$), $T(10) = 27 + 5\cos(-\pi/2) = 27^\circ\text{C}$. Latihan: Ketinggian pasang surut air laut memiliki periode $12{,}4$ jam dengan minimum $0{,}8\text{ m}$ dan maksimum $3{,}2\text{ m}$ pada $t=3{,}1$ jam. Tuliskan model $h(t)$ dan hitung $h(9{,}3)$. Kunci jawaban: $D=2{,}0\text{ m}$, $A=1{,}2\text{ m}$, $h(t)=2{,}0 + 1{,}2\cos\left(\frac{2\pi}{12{,}4}(t-3{,}1)\right)$; pada $t=9{,}3$, sudutnya $\pi$ sehingga $h(9{,}3)=2{,}0-1{,}2=0{,}8\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan bentuk simetris antara selang naik dan selang turun ($t_{\text{min}} - t_{\text{maks}} = T/2$).</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsistensi satuan sudut $\omega t$ dari Subbab 2B dan menjadi dasar analisis laju pada Subbab 6C. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 1.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satuan derajat pada kalkulator saat menghitung turunan atau integral fungsi trigonometrik yang diturunkan dalam radian.</p>
  </details>

  <details>
  <summary><h3>B. Pemodelan suhu harian, pasang surut, dan beban listrik musiman</h3></summary>
  <p><strong>Catatan:</strong> Penerapan model periodik untuk memprediksi jendela waktu aman dan durasi pemenuhan ambang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan selang waktu ketika suatu besaran periodik berada di atas atau di bawah ambang tertentu menggunakan invers trigonometri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemecahan pertidaksamaan $D + A\cos(\omega(t-t_p)) \ge y_{\text{ambang}}$</li>
    <li>Penghitungan durasi total pelanggaran ambang dalam satu siklus</li>
    <li>Contoh aplikasi irigasi, pelayaran, dan kapasitas gardu listrik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Durasi ambang dalam satu periode $T$ adalah panjang selang waktu ketika $y(t) \ge y_{\text{ambang}}$ (atau $\le y_{\text{ambang}}$). Karena simetri kosinus di sekitar puncak $t_p$, jika $y(t_p \pm \Delta t) = y_{\text{ambang}}$, maka total durasinya adalah $2\Delta t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $\cos(\omega\Delta t) = \frac{y_{\text{ambang}} - D}{A}$ untuk $\omega\Delta t \in [0, \pi]$, sehingga $\Delta t = \frac{1}{\omega}\arccos\left(\frac{y_{\text{ambang}}-D}{A}\right)$ dan durasi di atas ambang adalah $2\Delta t$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model suhu $T(t) = 27 + 5\cos\left(\frac{\pi}{12}(t-16)\right)$, pendingin tambahan dibutuhkan saat $T(t) \ge 29{,}5^\circ\text{C}$. Maka $\cos\left(\frac{\pi}{12}\Delta t\right) = (29{,}5-27)/5 = 0{,}5 \Rightarrow \frac{\pi}{12}\Delta t = \pi/3 \Rightarrow \Delta t = 4\text{ jam}$. Jadi pendingin menyala pukul $16-4 = 12.00$ hingga $16+4 = 20.00$ (total $8$ jam/hari). Latihan: Untuk pasang surut $h(t) = 2{,}0 + 1{,}2\cos\left(\frac{2\pi}{12{,}4}(t-3{,}1)\right)$, kapal hanya boleh bersandar bila $h(t) \ge 2{,}6\text{ m}$. Hitung total durasi bersandar per siklus. Kunci jawaban: $\cos(\omega\Delta t) = 0{,}6/1{,}2 = 0{,}5 \Rightarrow \omega\Delta t = \pi/3 \Rightarrow \Delta t = 12{,}4/6 \approx 2{,}07\text{ jam}$; durasi total $2\Delta t \approx 4{,}13\text{ jam}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk ambang di dalam rentang $[D-A, D+A]$.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penghitungan biaya atau energi pada selang ambang di Subbab 6D. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 1.3–1.4).</p>
  <h4>Kesalahan umum</h4><p>Mengambil hanya satu akar $\arccos$ dan melupakan akar simetris di sisi lain puncak sehingga durasi terhitung separuhnya.</p>
  </details>

  <details>
  <summary><h3>C. Laju perubahan maksimum dan titik belok pada kurva sinusoidal</h3></summary>
  <p><strong>Catatan:</strong> Penentuan waktu terjadinya laju kenaikan/penurunan tercepat menggunakan turunan pertama dan kedua.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan besar dan waktu terjadinya laju perubahan maksimum pada model sinusoidal serta hubungannya dengan titik belok.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan pertama $y'(t) = -A\omega\sin(\omega(t-t_p))$</li>
    <li>Laju maksimum $|y'|_{\text{maks}} = A\omega$ terjadi saat $y(t) = D$ (titik belok)</li>
    <li>Aplikasi pada laju ramp pembangkit listrik dan kecepatan arus pasang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada kurva sinusoidal $y(t) = D + A\cos(\omega(t-t_p))$, laju perubahan sesaat adalah $y'(t) = -A\omega\sin(\omega(t-t_p))$ dan percepatan perubahan adalah $y''(t) = -A\omega^2\cos(\omega(t-t_p))$. Titik belok ($y''(t)=0$) tepat berada pada garis tengah $y=D$, di mana $|y'(t)|$ mencapai nilai maksimum $A\omega$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju kenaikan maksimum $+A\omega$ terjadi seperempat periode sebelum puncak ($t = t_p - T/4$), sedangkan laju penurunan maksimum $-A\omega$ terjadi seperempat periode sesudah puncak ($t = t_p + T/4$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Beban listrik kota dimodelkan $P(t) = 400 + 120\cos\left(\frac{\pi}{12}(t-19)\right)$ MW ($T=24$ jam). Laju kenaikan beban paling curam terjadi pada $t = 19 - 6 = 13$ (pukul $13.00$) sebesar $A\omega = 120(\pi/12) = 10\pi \approx 31{,}42\text{ MW/jam}$. Informasi ini menentukan kapasitas *ramp rate* minimum pembangkit cadangan. Latihan: Tentukan laju perubahan maksimum ketinggian pasang surut $h(t) = 2{,}0 + 1{,}2\cos\left(\frac{2\pi}{12{,}4}(t-3{,}1)\right)$ dalam $\text{m/jam}$ dan kapan laju naik tercepatnya terjadi. Kunci jawaban: $A\omega = 1{,}2(2\pi/12{,}4) \approx 0{,}608\text{ m/jam}$; terjadi pada $t = 3{,}1 - 3{,}1 = 0$ jam.</p>
  <h4>Batas Cakupan</h4><p>Jika periode memendek atau terdapat harmonik tinggi, laju maksimum dapat melampaui taksiran satu komponen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri titik belok turunan kedua dengan kebutuhan desain teknik pada Bab 11. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 3.5 & 4.5).</p>
  <h4>Kesalahan umum</h4><p>Mengira laju perubahan tertinggi terjadi di dekat puncak kurva, padahal di puncak $y'(t)=0$ dan laju tertinggi justru terjadi di garis tengah $y=D$.</p>
  </details>

  <details>
  <summary><h3>D. Nilai rata-rata integral fungsi periodik dalam satu siklus</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan nilai rata-rata sebenarnya dari fungsi periodik dan nilai efektif (RMS) menggunakan integral tentu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai rata-rata integral fungsi periodik pada satu siklus maupun sebagian siklus serta nilai *root-mean-square* (RMS).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi nilai rata-rata $\bar{y} = \frac{1}{b-a}\int_a^b y(t)\,dt$</li>
    <li>Pembuktian bahwa rata-rata satu siklus penuh tepat sama dengan $D$</li>
    <li>Rata-rata parsial pada jendela waktu tertentu dan nilai RMS</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Nilai rata-rata fungsi $y(t)$ pada selang $[a,b]$ adalah $\bar{y} = \frac{1}{b-a}\int_a^b y(t)\,dt$. Untuk satu periode penuh $[t_0, t_0+T]$, integral komponen $\cos(\omega(t-t_p))$ atau $\sin(\omega(t-t_p))$ bernilai nol sehingga $\bar{y} = D$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk selang parsial $[a,b]$: $\bar{y} = D + \frac{A}{\omega(b-a)}\left[\sin(\omega(b-t_p)) - \sin(\omega(a-t_p))\right]$. Untuk arus/tegangan murni $i(t) = I_m\sin(\omega t)$, nilai RMS-nya $I_{\text{rms}} = \sqrt{\frac{1}{T}\int_0^T I_m^2\sin^2(\omega t)\,dt} = \frac{I_m}{\sqrt{2}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model beban $P(t) = 400 + 120\cos\left(\frac{\pi}{12}(t-19)\right)$ MW, rata-rata 24 jam adalah $400\text{ MW}$ ($E_{\text{harian}}=9.600\text{ MWh}$). Namun rata-rata jam puncak siang-malam pada $[13, 25]$ ($12$ jam, dari $t=13$ ke $t=25$, sudut $-\pi/2$ ke $+\pi/2$) adalah $400 + \frac{120}{(\pi/12)(12)}[\sin(\pi/2)-\sin(-\pi/2)] = 400 + \frac{240}{\pi} \approx 476{,}39\text{ MW}$. Latihan: Hitung nilai RMS dari sinyal tegangan AC $V(t) = 311\sin(100\pi t)$ volt. Kunci jawaban: $V_{\text{rms}} = 311/\sqrt{2} \approx 219{,}9\text{ V}$ ($\approx 220\text{ V}$).</p>
  <h4>Batas Cakupan</h4><p>Rumus $I_m/\sqrt{2}$ hanya berlaku untuk sinyal sinusoidal murni tanpa offset DC ($D=0$).</p>
  <h4>Keterkaitan</h4><p>Menerapkan integrasi trigonometri dan menjadi dasar evaluasi biaya rata-rata energi Bab 10. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 5.2 & 5.3).</p>
  <h4>Kesalahan umum</h4><p>Mengambil rata-rata aritmetika hanya di dua titik ujung $(y(a)+y(b))/2$ untuk menaksir nilai rata-rata pada setengah periode sinusoidal.</p>
  </details>

  <details>
  <summary><h3>E. Superposisi dua komponen periodik untuk pola multi-frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Penggabungan dua fungsi sinusoidal berfrekuensi berbeda untuk memodelkan pola musiman ganda atau gangguan harmonik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membangun model superposisi dua komponen periodik (misalnya siklus harian ditambah siklus mingguan/tahunan) serta menganalisis total integral dan ekstremumnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan komponen lambat (tahunan) dan cepat (harian)</li>
    <li>Dampak superposisi terhadap pergeseran nilai puncak harian</li>
    <li>Sifat linearitas turunan dan integral pada model superposisi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model multi-frekuensi menjumlahkan dua atau lebih fungsi periodik: $y(t) = D + A_1\cos(\omega_1(t-t_1)) + A_2\cos(\omega_2(t-t_2))$. Karena sifat linearitas kalkulus, laju perubahan total dan integral total merupakan jumlah langsung dari masing-masing komponen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju sesaat: $y'(t) = -A_1\omega_1\sin(\omega_1(t-t_1)) - A_2\omega_2\sin(\omega_2(t-t_2))$. Batas atas simpangan global adalah $D \pm (A_1 + A_2)$, sedangkan laju maksimum tidak melebihi $A_1\omega_1 + A_2\omega_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu permukaan kolam dimodelkan dengan variasi tahunan ($A_1=4^\circ\text{C}, \omega_1=2\pi/365\text{ rad/hari}$) dan harian ($A_2=2^\circ\text{C}, \omega_2=2\pi\text{ rad/hari}$) di sekitar $D=26^\circ\text{C}$. Komponen tahunan menyumbang laju maksimum hanya $4(2\pi/365) \approx 0{,}069^\circ\text{C/hari}$, sedangkan komponen harian menyumbang $2(2\pi) \approx 12{,}57^\circ\text{C/hari}$. Jadi laju perubahan jam-ke-jam didominasi siklus harian. Latihan: Untuk $y(t) = 10 + 3\cos(t) + 2\cos(2t)$ ($t$ dalam detik), hitung nilai fungsi pada $t=0$ dan batas atas laju perubahan $|y'(t)|$. Kunci jawaban: $y(0) = 10 + 3 + 2 = 15$; $|y'(t)| \le 3(1) + 2(2) = 7\text{ satuan/detik}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis deret Fourier untuk ratusan komponen frekuensi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembaca untuk kalibrasi multi-komponen pada Bab 12 dan pemisahan skala waktu Bab 2. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 6.1–6.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira puncak maksimum $D + A_1 + A_2$ selalu tercapai padahal kedua komponen belum tentu sefase pada waktu yang sama.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Pemodelan Laju Terkait (Related Rates) dalam Sistem Fisik dan Industri</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada penurunan dan penerapan relasi laju terkopel satu waktu melalui diferensiasi implisit; sistem PDB multivariabel dibahas di Buku 37.</p>
<p><strong>Catatan:</strong> Dalam sistem nyata, perubahan satu besaran geometris atau fisik secara langsung menggerakkan laju perubahan besaran lain yang terikat oleh persamaan kendala.</p>

  <details>
  <summary><h3>A. Penurunan relasi laju antar-variabel melalui aturan rantai</h3></summary>
  <p><strong>Catatan:</strong> Prosedur sistematis diferensiasi implisit terhadap waktu $t$ pada persamaan kendala geometris maupun fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan laju terkait dari relasi antar-variabel dan mensubstitusikan data sesaat secara tertib.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan besaran konstan dari variabel yang berubah terhadap $t$</li>
    <li>Diferensiasi kedua ruas terhadap $t$ menggunakan aturan rantai</li>
    <li>Substitusi nilai sesaat dilakukan setelah diferensiasi, bukan sebelumnya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Masalah laju terkait menghubungkan laju perubahan $dx/dt$ dan $dy/dt$ melalui persamaan kendala $F(x, y) = 0$ yang berlaku untuk setiap $t$. Diferensiasi terhadap $t$ memberi $\frac{\partial F}{\partial x}\frac{dx}{dt} + \frac{\partial F}{\partial y}\frac{dy}{dt} = 0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur lima langkah: (1) Gambar sketsa dan beri label variabel; (2) Tulis persamaan kendala yang berlaku untuk semua $t$; (3) Bedakan konstanta tetap dan peubah; (4) Diferensiasikan kedua ruas terhadap $t$; (5) Masukkan nilai sesaat dan pecahkan laju yang ditanyakan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah balon udara mengembang berbentuk bola sehingga jari-jarinya bertambah $dr/dt = 0{,}2\text{ m/menit}$. Saat $r = 3\text{ m}$, volume $V = \frac{4}{3}\pi r^3$ memiliki laju pertambahan $dV/dt = 4\pi r^2 (dr/dt) = 4\pi (9)(0{,}2) = 7{,}2\pi \approx 22{,}62\text{ m}^3/\text{menit}$. Latihan: Luas lingkaran $A = \pi r^2$ bertambah dengan laju tetap $dA/dt = 10\text{ cm}^2/\text{s}$. Tentukan laju pertambahan jari-jari $dr/dt$ saat $r=5\text{ cm}$. Kunci jawaban: $10 = 2\pi(5)(dr/dt) \Rightarrow dr/dt = 1/\pi \approx 0{,}318\text{ cm/s}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada relasi aljabar atau trigonometri yang dapat didiferensialkan secara implisit terhadap satu peubah waktu $t$.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep laju sesaat Bab 3 dan menjadi pola kerja bagi Subbab 7B hingga 7E. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.1); Jerison (2010), MIT OCW 18.01SC (Unit 2 Part B).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai angka sesaat (seperti $r=3$) ke dalam persamaan sebelum melakukan diferensiasi, sehingga turunannya menjadi nol.</p>
  </details>

  <details>
  <summary><h3>B. Model pengisian dan pengosongan tangki berpenampang berubah</h3></summary>
  <p><strong>Catatan:</strong> Penentuan laju perubahan tinggi permukaan cairan $dh/dt$ pada tangki kerucut, bola, atau trapesium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan hubungan antara debit masuk-keluar $dV/dt$ dan kecepatan naik/turunnya permukaan $dh/dt$ pada tangki berpenampang tidak seragam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Eliminasi variabel jari-jari $r(h)$ menggunakan kesebangunan segitiga atau geometri penampang</li>
    <li>Persamaan umum $dV/dt = A(h)\cdot (dh/dt)$</li>
    <li>Analisis mengapa $dh/dt$ semakin melambat saat penampang melebar</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk tangki dengan luas penampang horizontal $A(h)$ pada ketinggian $h$, perubahan volume mengikuti $dV = A(h)\,dh$, sehingga laju perubahan tinggi permukaan memenuhi $dh/dt = \frac{1}{A(h)}\frac{dV}{dt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada tangki kerucut terbalik berjari-jari atas $R$ dan tinggi $H$: kesebangunan memberi $r/h = R/H$, maka $V = \frac{1}{3}\pi (R/H)^2 h^3$ dan $dV/dt = \pi (R/H)^2 h^2 (dh/dt)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangki kerucut terbalik memiliki $R=2\text{ m}$ dan $H=6\text{ m}$ ($r=h/3$), diisi air dengan debit bersih $dV/dt = 0{,}5\text{ m}^3/\text{menit}$. Saat $h=3\text{ m}$, $A(3) = \pi(1)^2 = \pi\text{ m}^2$, sehingga $dh/dt = 0{,}5/\pi \approx 0{,}159\text{ m/menit}$. Saat $h=1{,}5\text{ m}$, $dh/dt$ menjadi $4$ kali lebih cepat ($0{,}637\text{ m/menit}$). Latihan: Tangki setengah bola berjari-jari $R=5\text{ m}$ mempunyai luas penampang $A(h)=\pi(2Rh-h^2)$. Jika air dikuras dengan laju $dV/dt = -2\text{ m}^3/\text{menit}$, hitung $dh/dt$ saat $h=2\text{ m}$. Kunci jawaban: $A(2) = \pi(20-4) = 16\pi\text{ m}^2$; $dh/dt = -2/(16\pi) = -1/(8\pi) \approx -0{,}0398\text{ m/menit}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan hukum Torricelli ($Q_{\text{keluar}} \propto \sqrt{h}$) yang menjadi contoh PDB terpisah di Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman geometri volume untuk model keseimbangan massa pada Bab 8. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.1).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan jari-jari permukaan air $r$ sebagai konstanta tetap $R$ pada tangki kerucut atau bola.</p>
  </details>

  <details>
  <summary><h3>C. Laju perubahan jarak dan sudut pada sistem bergerak</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan laju pemisahan posisi dua kendaraan atau laju pelacakan sudut kamera dan radar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan laju perubahan jarak serta laju perubahan sudut $\theta'(t)$ pada dua objek bergerak atau mekanisme penghubung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan Pythagoras $s^2 = x^2 + y^2$ dan aturan kosinus untuk lintasan bersudut</li>
    <li>Hubungan tangen $\tan\theta = y/x$ dengan turunan $\sec^2\theta\,(d\theta/dt)$</li>
    <li>Penentuan arah tanda negatif/positif sesuai arah gerak mendekat atau menjauh</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk dua objek bergerak tegak lurus dengan jarak $x(t)$ dan $y(t)$ dari titik potong, jarak pisah $s(t) = \sqrt{x^2 + y^2}$ memiliki laju $ds/dt = (x\,dx/dt + y\,dy/dt)/s$. Untuk pengamatan sudut, $\tan\theta = y/x$ memberi $d\theta/dt$ dalam radian per satuan waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $\tan\theta = y(t)/D$ ($D$ jarak tegak lurus tetap): $\sec^2\theta\frac{d\theta}{dt} = \frac{1}{D}\frac{dy}{dt} \Rightarrow \frac{d\theta}{dt} = \frac{D}{D^2 + y^2}\frac{dy}{dt}$ (karena $\cos^2\theta = \frac{D^2}{D^2+y^2}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kamera pemantau berjarak tegak lurus $D = 50\text{ m}$ dari jalan lurus merekam mobil yang melaju $dy/dt = 25\text{ m/s}$. Saat $y = 50\text{ m}$ ($\theta = 45^\circ$), laju putar kamera adalah $d\theta/dt = \frac{50}{50^2+50^2}(25) = 0{,}25\text{ rad/s}$ ($\approx 14{,}32^\circ/\text{s}$). Latihan: Kapal A berlayar ke timur $20\text{ km/jam}$ dan kapal B ke utara $15\text{ km/jam}$ dari pelabuhan yang sama secara bersamaan. Berapa laju perubahan jarak pisah kedua kapal setelah $2$ jam? Kunci jawaban: Pada $t=2$, $x=40\text{ km}$, $y=30\text{ km}$, $s=50\text{ km}$; $ds/dt = (40\cdot 20 + 30\cdot 15)/50 = 1.250/50 = 25\text{ km/jam}$ (konstan).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan lintasan lurus dengan kecepatan tetap atau diketahui pada saat pengamatan.</p>
  <h4>Keterkaitan</h4><p>Memperkuat penggunaan aturan rantai trigonometri yang dipakai pada model sudut optimal Bab 11. Rujukan: Jerison (2010), MIT OCW 18.01SC (Unit 2 Part B); Strang & Herman (2016), Vol. 1 (Bab 4.1).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan turunan $\tan\theta$ dengan faktor $\sec^2\theta$ atau melaporkan $d\theta/dt$ sebagai derajat padahal rumus menghasilkan radian.</p>
  </details>

  <details>
  <summary><h3>D. Model laju perubahan luas dan volume pada proses manufaktur</h3></summary>
  <p><strong>Catatan:</strong> Penerapan laju terkait pada proses pemuaian termal, pengikisan lapisan, dan penggulungan lembaran industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan laju perubahan dimensi produk manufaktur dari laju perubahan luas, ketebalan, atau volume material.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Relasi volume pelapisan konstan $V = A\cdot h$ dan perubahan ketebalan</li>
    <li>Laju perubahan jari-jari gulungan kertas atau baja terhadap panjang yang ditarik</li>
    <li>Hubungan laju pemuaian linear, luas, dan volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada proses pelapisan atau penggulungan, volume bahan terpakai $V(t)$ terkait erat dengan luas permukaan $A(t)$ dan ketebalan $h(t)$. Jika gulungan berketebalan kertas $h$ ditarik dengan kecepatan linear $v$, laju pengurangan volume gulungan silinder lebar $W$ adalah $dV/dt = -W\cdot h\cdot v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk gulungan silinder berjari-jari luar $R(t)$ dan inti $R_0$, $V(t) = \pi W(R^2 - R_0^2)$, sehingga $\frac{dV}{dt} = 2\pi W R \frac{dR}{dt} = -W h v \Rightarrow \frac{dR}{dt} = -\frac{hv}{2\pi R}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gulungan baja tipis berketebalan $h = 0{,}5\text{ mm} = 5\times 10^{-4}\text{ m}$ ditarik ke mesin cetak dengan kecepatan $v = 2\text{ m/s}$. Saat jari-jari gulungan $R = 0{,}4\text{ m}$, laju penyusutan jari-jari adalah $dR/dt = -(5\times 10^{-4} \cdot 2)/(2\pi\cdot 0{,}4) \approx -3{,}98\times 10^{-4}\text{ m/s} = -0{,}398\text{ mm/s}$. Latihan: Sebuah pelat logam persegi bersisi $s(t)$ memuai secara merata dengan $ds/dt = 0{,}002\text{ cm/menit}$. Hitung laju pertambahan luas $dA/dt$ saat $s = 40\text{ cm}$. Kunci jawaban: $A = s^2 \Rightarrow dA/dt = 2s(ds/dt) = 2(40)(0{,}002) = 0{,}16\text{ cm}^2/\text{menit}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan bentuk geometri tetap terjaga tanpa deformasi tak-seragam.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan antara diferensiasi implisit dan perambatan ketidakpastian pada Bab 15. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.1–4.2).</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan milimeter untuk ketebalan $h$ dengan meter untuk jari-jari $R$ dan kecepatan $v$ tanpa menyamakan satuannya terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi sensitivitas laju keluaran terhadap laju masukan</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran seberapa besar perubahan laju masukan memengaruhi laju keluaran pada berbagai titik keadaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor penguatan (rasio sensitivitas) antara laju keluaran dan laju masukan serta mengidentifikasi titik paling sensitif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi rasio laju $S = (dy/dt)/(dx/dt) = dy/dx$</li>
    <li>Perubahan penguatan seiring bergesernya posisi variabel keadaan</li>
    <li>Identifikasi zona operasi dengan lonjakan laju keluaran yang ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio penguatan laju pada model laju terkait adalah turunan $dy/dx = \frac{dy/dt}{dx/dt}$, yang menunjukkan seberapa sensitif kecepatan keluaran $dy/dt$ terhadap perubahan kecepatan masukan $dx/dt$ pada keadaan $x$ tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika $F(x,y)=0$, maka faktor penguatan sesaat adalah $S(x,y) = -\frac{\partial F/\partial x}{\partial F/\partial y}$. Sistem menjadi sangat sensitif (berisiko tak-stabil) ketika $\partial F/\partial y \to 0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada tangki kerucut Subbab 7B ($R=2, H=6$), rasio sensitivitas $dh/dV = 9/(\pi h^2)$. Pada $h=0{,}5\text{ m}$, rasio ini bernilai $36/\pi \approx 11{,}46\text{ m}^{-2}$, jauh lebih besar daripada pada $h=5\text{ m}$ ($0{,}115\text{ m}^{-2}$). Jadi kendali katup harus sangat halus saat tangki hampir kosong agar tidak meluap atau kering mendadak. Latihan: Tangga sepanjang $5\text{ m}$ bersandar di dinding dengan ujung bawah ditarik menjauh pada $dx/dt = 0{,}5\text{ m/s}$ ($x^2+y^2=25$). Hitung rasio $|dy/dx|$ saat $x=3\text{ m}$ dan saat $x=4{,}8\text{ m}$. Kunci jawaban: $|dy/dx| = x/\sqrt{25-x^2}$; saat $x=3$ nilainya $3/4=0{,}75$, saat $x=4{,}8$ ($y=1{,}4$) nilainya $4{,}8/1{,}4 \approx 3{,}43$ ($4{,}6$ kali lebih sensitif).</p>
  <h4>Batas Cakupan</h4><p>Merupakan analisis sensitivitas lokal sesaat sebelum membahas elastisitas parameter penuh di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 7 dengan analisis sensitivitas parameter Bab 15 dan kendali kesalahan Bab 16. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1.3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio penguatan pada titik awal untuk seluruh proses padahal $dy/dx$ berubah tajam mendekati batas geometri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Model Aliran, Kompartemen, dan Keseimbangan Massa</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada formulasi model kompartemen tunggal dan pencampuran; sistem banyak kompartemen terkopel dibahas di Buku 37.</p>
<p><strong>Catatan:</strong> Prinsip kekekalan massa 'laju akumulasi sama dengan laju masuk dikurangi laju keluar' menghasilkan persamaan pemodelan paling serbaguna di sains dan teknik.</p>

  <details>
  <summary><h3>A. Prinsip neraca laju masuk dikurangi laju keluar</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan persamaan neraca untuk volume, massa zat terlarut, inventaris barang, atau polutan dalam satu kompartemen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan diferensial neraca $dQ/dt = R_{\text{masuk}} - R_{\text{keluar}}$ dengan satuan yang konsisten pada setiap suku.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi batas sistem (volume kontrol)</li>
    <li>Pernyataan $R_{\text{masuk}} = Q_{\text{in}} \cdot c_{\text{in}}$ dan $R_{\text{keluar}} = Q_{\text{out}} \cdot c(t)$</li>
    <li>Penambahan suku sumber internal atau peluruhan kimia bila relevan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model kompartemen tunggal memandang suatu wadah atau wilayah dengan isi homogen $Q(t)$ yang berubah menurut hukum kekekalan: $\frac{dQ}{dt} = R_{\text{masuk}}(t) - R_{\text{keluar}}(t, Q) + S_{\text{internal}}(t, Q)$, di mana $c(t) = Q(t)/V(t)$ adalah konsentrasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk tangki bervolume $V(t)$ dengan debit masuk $Q_{\text{in}}$ (konsentrasi $c_{\text{in}}$) dan debit keluar $Q_{\text{out}}$: $\frac{dV}{dt} = Q_{\text{in}} - Q_{\text{out}}$ dan $\frac{dM}{dt} = Q_{\text{in}}c_{\text{in}} - Q_{\text{out}}\frac{M}{V(t)}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Danau bervolume tetap $V = 10^6\text{ m}^3$ menerima aliran sungai $Q = 2\times 10^4\text{ m}^3/\text{hari}$ yang mengandung limbah $c_{\text{in}} = 5\text{ g/m}^3$, serta keluar dengan debit sama. Persamaan neraca massa limbah $M(t)$ (dalam gram) adalah $dM/dt = (2\times 10^4)(5) - (2\times 10^4)(M/10^6) = 10^5 - 0{,}02M$. Latihan: Sebuah ruangan $200\text{ m}^3$ dialiri udara segar $40\text{ m}^3/\text{menit}$ (konsentrasi $\text{CO}_2$ $0{,}4\text{ g/m}^3$) dan di dalamnya ada penghuni menghasilkan $\text{CO}_2$ sebesar $30\text{ g/menit}$, sementara udara ruangan keluar $40\text{ m}^3/\text{menit}$. Susun PDB untuk massa $\text{CO}_2$ $M(t)$ dalam gram. Kunci jawaban: $dM/dt = 40(0{,}4) + 30 - 40(M/200) = 46 - 0{,}2M$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan pencampuran seketika dan seragam di seluruh ruang kompartemen.</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsistensi dimensi Bab 2 dan melandasi Subbab 8B–8E. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.5); Giordano, Fox, & Horton (2014), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menuliskan $R_{\text{keluar}}$ hanya sebagai konsentrasi $M/V$ tanpa mengalikannya dengan debit keluar $Q_{\text{out}}$, sehingga satuannya tidak cocok dengan $dM/dt$.</p>
  </details>

  <details>
  <summary><h3>B. Model pencampuran larutan dengan debit masuk dan keluar sama</h3></summary>
  <p><strong>Catatan:</strong> Penyelesaian analitik dan interpretasi model pencampuran bervolume konstan $V_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyelesaikan persamaan neraca massa bervolume konstan dan menghitung konsentrasi pada waktu $t$ tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk PDB linear orde satu $dM/dt + (Q/V_0)M = Q c_{\text{in}}$</li>
    <li>Solusi eksponensial menuju nilai setimbang $M_{\infty} = V_0 c_{\text{in}}$</li>
    <li>Penghitungan waktu untuk mencapai persentase pembersihan target</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketika $Q_{\text{in}} = Q_{\text{out}} = Q$, volume $V(t) = V_0$ konstan dan persamaan $dM/dt + kM = Qc_{\text{in}}$ (dengan $k = Q/V_0$) memiliki faktor integrasi $e^{kt}$. Solusinya bergerak secara monoton dari $M_0$ menuju $V_0 c_{\text{in}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$M(t) = V_0 c_{\text{in}} + (M_0 - V_0 c_{\text{in}})e^{-(Q/V_0)t}$, atau dalam konsentrasi $c(t) = c_{\text{in}} + (c_0 - c_{\text{in}})e^{-(Q/V_0)t}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada danau Subbab 8A ($V_0=10^6\text{ m}^3$, $Q=2\times 10^4\text{ m}^3/\text{hari}$, $c_{\text{in}}=5\text{ g/m}^3$), jika awalnya air bersih ($c_0=0$), maka $c(t) = 5(1 - e^{-0{,}02t})$. Waktu agar konsentrasi mencapai $4\text{ g/m}^3$ ($80\%$ dari $c_{\text{in}}$) adalah $1 - e^{-0{,}02t} = 0{,}8 \Rightarrow t = \ln(5)/0{,}02 \approx 80{,}47\text{ hari}$. Latihan: Tangki $500\text{ L}$ awalnya berisi $100\text{ kg}$ garam terlarut. Air tawar murni ($c_{\text{in}}=0$) masuk $10\text{ L/menit}$ dan larutan teraduk keluar $10\text{ L/menit}$. Hitung sisa garam setelah $35$ menit. Kunci jawaban: $k = 10/500 = 0{,}02\text{ menit}^{-1}$; $M(35) = 100 e^{-0{,}7} \approx 49{,}66\text{ kg}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada $Q$ dan $c_{\text{in}}$ konstan; masukan bergantung waktu diselesaikan dengan faktor integrasi umum atau metode numerik Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menerapkan skala waktu karakteristik $\tau_c = V_0/Q$ dari Subbab 2D. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.5).</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor integrasi $e^{kt}$ di ruas kiri tetapi lupa mengalikan suku konstan $Q c_{\text{in}}$ di ruas kanan sebelum mengintegralkan.</p>
  </details>

  <details>
  <summary><h3>C. Model pencampuran dengan volume berubah</h3></summary>
  <p><strong>Catatan:</strong> Formulasi dan penyelesaian neraca massa saat $Q_{\text{in}} \ne Q_{\text{out}}$ sehingga volume $V(t)$ berubah linear terhadap waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dan menyelesaikan persamaan diferensial pencampuran ketika volume wadah bertambah atau berkurang pada selang sebelum penuh atau kosong.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Volume sebagai fungsi waktu $V(t) = V_0 + (Q_{\text{in}} - Q_{\text{out}})t$</li>
    <li>Faktor integrasi berkoefisien tidak konstan $Q_{\text{out}}/V(t)$</li>
    <li>Penentuan domain waktu sebelum tangki meluap ($V=V_{\text{maks}}$) atau habis ($V=0$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Apabila $Q_{\text{in}} \ne Q_{\text{out}}$, volume berubah menurut $V(t) = V_0 + \Delta Q\cdot t$ ($\Delta Q = Q_{\text{in}} - Q_{\text{out}}$). Persamaan neracanya menjadi $\frac{dM}{dt} + \frac{Q_{\text{out}}}{V_0 + \Delta Q\cdot t}M = Q_{\text{in}} c_{\text{in}}$, dengan faktor integrasi $\mu(t) = (V_0 + \Delta Q\cdot t)^{Q_{\text{out}}/\Delta Q}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $0 \le t \le t_{\text{batas}}$: hitung terlebih dahulu $t_{\text{batas}}$ saat $V(t)=V_{\text{maks}}$ (jika $\Delta Q>0$) atau $V(t)=0$ (jika $\Delta Q<0$), kemudian integralkan $\frac{d}{dt}[\mu(t)M(t)] = \mu(t) Q_{\text{in}} c_{\text{in}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Tangki berkapasitas $1.000\text{ L}$ awalnya berisi $200\text{ L}$ air murni ($M_0=0$). Larutan garam $c_{\text{in}} = 0{,}5\text{ kg/L}$ masuk $Q_{\text{in}}=12\text{ L/menit}$ dan keluar $Q_{\text{out}}=4\text{ L/menit}$. Maka $\Delta Q = 8$, $V(t) = 200 + 8t$, dan tangki penuh saat $t_{\text{penuh}} = 800/8 = 100\text{ menit}$. Persamaan $dM/dt + \frac{4}{200+8t}M = 6$ memiliki faktor integrasi $(200+8t)^{1/2}$. Integrasi memberi $M(t) = 0{,}5(200+8t) - \frac{100\sqrt{200}}{(200+8t)^{1/2}}$? Cek: $\frac{d}{dt}[(200+8t)^{1/2}M] = 6(200+8t)^{1/2} \Rightarrow (200+8t)^{1/2}M = \frac{1}{2}(200+8t)^{3/2} + C$. Dengan $M(0)=0$, $C = -\frac{1}{2}(200)^{3/2}$, jadi $M(100) = 0{,}5(1.000) - 0{,}5(200)^{3/2}/\sqrt{1.000} \approx 500 - 44{,}72 = 455{,}28\text{ kg}$. Latihan: Untuk tangki yang sama dengan $Q_{\text{in}}=6$, $Q_{\text{out}}=2$, dan $V_0=100\text{ L}$, tentukan waktu tangki penuh $1.000\text{ L}$ dan bentuk faktor integrasinya. Kunci jawaban: $V(t)=100+4t$, penuh di $t=225\text{ menit}$; pangkat faktor integrasi $Q_{\text{out}}/\Delta Q = 2/4 = 1/2$, yakni $\mu(t)=(100+4t)^{1/2}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku hingga batas fisik penuh atau kosong; setelah meluap, model berubah ke mode volume konstan.</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi Subbab 8B dan menegaskan perlunya domain waktu Bab 1D. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.5).</p>
  <h4>Kesalahan umum</h4><p>Memakai faktor integrasi eksponensial $e^{kt}$ padahal $V(t)$ berubah terhadap waktu.</p>
  </details>

  <details>
  <summary><h3>D. Keadaan tunak (steady state) dan waktu tinggal rata-rata</h3></summary>
  <p><strong>Catatan:</strong> Penentuan titik keseimbangan jangka panjang tanpa harus menyelesaikan persamaan diferensial secara penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung nilai keadaan tunak $M^*$ beserta waktu tinggal rata-rata $\tau_{\text{tinggal}}$ dan menguji kestabilannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keadaan tunak $dQ/dt = 0$</li>
    <li>Definisi waktu tinggal (*residence time*) $\tau = V/Q$</li>
    <li>Uji tanda $dQ/dt$ di sekitar titik tunak untuk memastikan kestabilan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Keadaan tunak (*steady state*) adalah kondisi saat laju perubahan nol ($dM/dt=0$), artinya laju masuk tepat mengimbangi laju keluar. Waktu tinggal rata-rata $\tau = V_0/Q$ mengukur berapa lama rata-rata satu satuan fluida atau zat berada di dalam kompartemen sebelum keluar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $dM/dt = R_{\text{in}} - (Q/V_0 + \lambda)M$: setel $dM/dt = 0$ untuk memperoleh $M^* = \frac{R_{\text{in}}}{Q/V_0 + \lambda}$ dan $c^* = \frac{M^*}{V_0}$. Karena koefisien $- (Q/V_0 + \lambda) < 0$, setiap simpangan akan meluruh menuju $M^*$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model $\text{CO}_2$ ruangan Subbab 8A ($dM/dt = 46 - 0{,}2M$ pada $V_0=200\text{ m}^3$, $Q=40\text{ m}^3/\text{menit}$), keadaan tunak memberi $M^* = 46/0{,}2 = 230\text{ g}$, atau konsentrasi setimbang $c^* = 230/200 = 1{,}15\text{ g/m}^3$. Waktu tinggal udara rata-rata $\tau = 200/40 = 5\text{ menit}$. Latihan: Jika standar kenyamanan ruangan mewajibkan $c^* \le 0{,}9\text{ g/m}^3$ ($M^* \le 180\text{ g}$) dengan emisi tetap $30\text{ g/menit}$ dan $c_{\text{in}}=0{,}4\text{ g/m}^3$, berapa debit ventilasi minimum $Q$ yang diperlukan? Kunci jawaban: $Q(0{,}4) + 30 - Q(0{,}9) = 0 \Rightarrow 0{,}5Q = 30 \Rightarrow Q = 60\text{ m}^3/\text{menit}$.</p>
  <h4>Batas Cakupan</h4><p>Analisis tunak hanya memberi informasi target akhir, bukan berapa lama waktu yang dibutuhkan untuk mencapainya (kecuali dipadukan dengan $\tau$).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keseimbangan massa dengan optimasi desain ventilasi atau pengolahan limbah Bab 11. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 4–5).</p>
  <h4>Kesalahan umum</h4><p>Mengira keadaan tunak tercapai seketika pada $t=0$ atau menyamakan waktu tinggal $\tau$ dengan waktu tercapainya $100\%$ keadaan tunak.</p>
  </details>

  <details>
  <summary><h3>E. Batas asumsi pencampuran sempurna (well-mixed) dalam praktik</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kapan model kompartemen tunggal gagal karena adanya zona mati, gradien ruang, atau aliran sumbat (*plug flow*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi pelanggaran asumsi pencampuran sempurna dan menentukan langkah perbaikan model (pembagian kompartemen atau jeda waktu).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan waktu pencampuran internal $\tau_{\text{aduk}}$ versus waktu tinggal $\tau$</li>
    <li>Gejala kegagalan: aliran pintas (*short-circuiting*) dan zona mati</li>
    <li>Solusi bertahap: rantai dua atau lebih kompartemen seri</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Asumsi pencampuran sempurna (*well-mixed*) sah bila waktu yang diperlukan untuk mengaduk isi wadah jauh lebih kecil daripada waktu tinggal rata-rata ($\tau_{\text{aduk}} \ll \tau$). Bila sebaliknya, konsentrasi di pintu keluar tidak sama dengan konsentrasi rata-rata di dalam wadah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kriteria kualitatif: jika $\tau_{\text{aduk}} / \tau > 0{,}1$ atau rasio aspek panjang-terhadap-lebar saluran $L/D \gg 1$, ganti model satu kompartemen menjadi $N$ kompartemen seri masing-masing bervolume $V_0/N$, dengan $\tau_i = \tau/N$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kanal air sepanjang $200\text{ m}$ dan lebar $2\text{ m}$ ($L/D = 100$) mengalirkan air dengan kecepatan $0{,}5\text{ m/s}$. Waktu tinggalnya $\tau = 200/0{,}5 = 400\text{ s}$, namun polutan di hulu tidak langsung tercampur merata ke hilir saat $t=1\text{ s}$. Model 1-kompartemen akan salah memprediksi polutan langsung keluar di $t>0$, padahal secara fisik polutan baru tiba di hilir sekitar $t \approx 400\text{ s}$. Latihan: Tangki pengaduk $1.000\text{ L}$ memiliki waktu tinggal $\tau = 50\text{ menit}$ dan pengaduk mekanis meratakan pewarna dalam $30\text{ detik}$ ($0{,}5\text{ menit}$). Hitung rasio $\tau_{\text{aduk}}/\tau$ dan nilai apakah asumsi *well-mixed* valid. Kunci jawaban: $0{,}5/50 = 0{,}01 \ll 0{,}1$, sehingga asumsi *well-mixed* sangat valid.</p>
  <h4>Batas Cakupan</h4><p>Model adveksi-difusi kontinu (PDP) berada di luar cakupan buku kalkulus ini.</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh utama diagnosis kegagalan asumsi untuk Bab 16 dan iterasi perbaikan Bab 17. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan model tangki teraduk sempurna pada pipa panjang atau sungai deras tanpa memeriksa jeda waktu tempuh.</p>
  </details>

  <details>
  <summary><h3>F. Model rantai dua kompartemen seri tanpa umpan balik</h3></summary>
  <p><strong>Catatan:</strong> Pelacakan aliran zat dari kompartemen pertama ke kompartemen kedua ketika debit keluar kompartemen 1 menjadi masukan kompartemen 2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun sistem neraca massa berurutan untuk dua tangki seri dan menghitung waktu puncak konsentrasi pada tangki kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan tangki 1: $dM_1/dt = -k_1 M_1$ untuk pelepasan pulsa awal</li>
    <li>Persamaan tangki 2: $dM_2/dt = k_1 M_1 - k_2 M_2$</li>
    <li>Penentuan waktu puncak $t_{\text{maks}}$ pada tangki hilir menggunakan $dM_2/dt = 0$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada rantai dua kompartemen seri tanpa aliran balik, seluruh zat yang keluar dari kompartemen 1 dengan laju $k_1 M_1(t)$ langsung masuk ke kompartemen 2 yang juga membilas ke luar dengan laju $k_2 M_2(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $M_1(0) = M_0$, $M_2(0) = 0$, dan $k_1 \ne k_2$: $M_1(t) = M_0 e^{-k_1 t}$ dan $M_2(t) = \frac{k_1 M_0}{k_2 - k_1}(e^{-k_1 t} - e^{-k_2 t})$. Puncak $M_2$ terjadi saat $M_2'(t) = 0 \Rightarrow t_{\text{maks}} = \frac{\ln(k_2/k_1)}{k_2 - k_1}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua kolam pengolahan limbah bervolume sama dihubungkan seri dengan $k_1 = 0{,}2\text{ hari}^{-1}$ dan $k_2 = 0{,}5\text{ hari}^{-1}$. Jika $M_0 = 100\text{ kg}$ tumpah di kolam 1 ($M_2(0)=0$), maka $M_2(t) = \frac{20}{0{,}3}(e^{-0{,}2t} - e^{-0{,}5t})$. Konsentrasi puncak di kolam 2 terjadi pada $t_{\text{maks}} = \frac{\ln(0{,}5/0{,}2)}{0{,}5-0{,}2} = \frac{\ln(2{,}5)}{0{,}3} \approx 3{,}05\text{ hari}$, dengan massa puncak $M_2(3{,}05) \approx 66{,}67(0{,}543 - 0{,}218) \approx 21{,}67\text{ kg}$. Latihan: Untuk $k_1 = 0{,}1\text{ jam}^{-1}$ dan $k_2 = 0{,}3\text{ jam}^{-1}$ ($M_0=60\text{ mg}$, $M_2(0)=0$), hitung $t_{\text{maks}}$ di kompartemen kedua. Kunci jawaban: $t_{\text{maks}} = \frac{\ln(3)}{0{,}3 - 0{,}1} = 5\ln(3) \approx 5{,}49\text{ jam}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada dua kompartemen searah (*feed-forward*) yang dapat dipecahkan berurutan dengan faktor integrasi orde satu; sistem dengan aliran balik dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Menyediakan solusi bertahap bagi masalah kegagalan asumsi *well-mixed* pada Subbab 8E. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.5).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $M_2$ yang sama untuk kasus $k_1 = k_2$ yang menyebabkan pembagian dengan nol (seharusnya menghasilkan $M_2(t) = k_1 M_0 t e^{-k_1 t}$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Model Pertumbuhan Eksponensial, Peluruhan, dan Logistik</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada pemodelan, kalibrasi, dan batas penerapan model pertumbuhan/peluruhan orde satu dalam konteks terapan; teori PDB lanjut dibahas di Buku 35.</p>
<p><strong>Catatan:</strong> Model eksponensial menggambarkan pertumbuhan tak terbatas, sedangkan model logistik memasukkan batasan daya dukung lingkungan atau pasar.</p>

  <details>
  <summary><h3>A. Formulasi laju pertumbuhan proporsional terhadap populasi</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan laju pertumbuhan per kapita konstan menjadi persamaan eksponensial $P(t) = P_0 e^{rt}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan pertumbuhan atau penyusutan dengan laju relatif konstan serta menghitung nilai dan laju sesaat pada waktu tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi laju relatif $(1/P)(dP/dt) = r$</li>
    <li>Solusi $P(t) = P_0 e^{rt}$ dan arti tanda $r > 0$ versus $r < 0$</li>
    <li>Perhitungan perubahan persen per satuan waktu versus laju kontinu $r$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pertumbuhan eksponensial terjadi ketika laju perubahan suatu kuantitas $P(t)$ berbanding lurus dengan ukuran kuantitas itu sendiri: $dP/dt = rP$, dengan $r$ adalah konstanta laju pertumbuhan kontinu ($\text{waktu}^{-1}$). Jika pertumbuhan diskret per periode adalah $p$, maka $1 + p = e^r \Rightarrow r = \ln(1+p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$P(t) = P_0 e^{rt}$, dan laju sesaat di waktu $t$ adalah $P'(t) = r P(t)$. Untuk pertumbuhan majemuk tahunan $p$, $r = \ln(1+p)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suatu kota berpenduduk $P_0 = 250.000$ jiwa tumbuh dengan laju tahunan diskret $p = 3\%$ ($1+p = 1{,}03$). Dalam model kontinu, $r = \ln(1{,}03) \approx 0{,}02956\text{ tahun}^{-1}$, sehingga $P(t) = 250.000 e^{0{,}02956t}$. Pada $t=10$ tahun, $P(10) = 250.000(1{,}03)^{10} \approx 335.979$ jiwa dan laju pertambahan sesaatnya $P'(10) = 0{,}02956(335.979) \approx 9.932\text{ jiwa/tahun}$. Latihan: Koloni bakteri berawal dari $1.200$ sel dengan laju kontinu $r = 0{,}4\text{ jam}^{-1}$. Hitung jumlah sel dan laju pertumbuhannya pada $t=5$ jam. Kunci jawaban: $P(5) = 1.200 e^2 \approx 8.867$ sel; $P'(5) = 0{,}4(8.867) \approx 3.547\text{ sel/jam}$.</p>
  <h4>Batas Cakupan</h4><p>Model eksponensial hanya berlaku pada fase awal ketika sumber daya atau ruang belum membatasi pertumbuhan.</p>
  <h4>Keterkaitan</h4><p>Menggunakan skala eksponensial Bab 2 dan menjadi pembanding bagi model logistik Subbab 9D. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan langsung persentase pertumbuhan tahunan $p=3\%$ dengan konstanta kontinu $r=0{,}03$ tanpa konversi $r=\ln(1+p)$, yang memunculkan galat akumulatif pada jangka panjang.</p>
  </details>

  <details>
  <summary><h3>B. Waktu penggandaan, waktu paruh, dan kalibrasi konstanta laju</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan konstanta $r$ atau $k$ dari dua titik pengamatan serta interpretasi waktu penggandaan dan waktu paruh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengkalibrasi parameter laju $r$ dari dua data waktu dan menentukan waktu penggandaan ($T_2$) atau waktu paruh ($t_{1/2}$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kalibrasi $r = \frac{1}{t_2 - t_1}\ln\left(\frac{P_2}{P_1}\right)$</li>
    <li>Invariansi waktu penggandaan $T_2 = \ln(2)/r$ dan waktu paruh $t_{1/2} = \ln(2)/k$</li>
    <li>Aturan aproksimasi cepat $T_2 \approx 70 / (100r)$ untuk laju kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu penggandaan $T_2$ adalah selang waktu konstan yang diperlukan agar ukuran eksponensial menjadi dua kali lipat ($P(t+T_2) = 2P(t)$). Pada peluruhan, waktu paruh $t_{1/2}$ adalah waktu agar ukuran tersisa setengahnya. Keduanya tidak bergantung pada nilai awal $P_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$r = \frac{\ln(P(t_2)/P(t_1))}{t_2 - t_1}$; $T_2 = \frac{\ln 2}{r} \approx \frac{0{,}6931}{r}$; $t_{1/2} = \frac{\ln 2}{k}$. Setelah $n$ kali waktu paruh, jumlah tersisa adalah $P_0 (1/2)^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jumlah pengguna layanan *cloud* naik dari $40.000$ pada $t=2$ bulan menjadi $100.000$ pada $t=7$ bulan. Konstanta laju kalibrasinya $r = \frac{\ln(100.000/40.000)}{7-2} = \frac{\ln(2{,}5)}{5} \approx 0{,}18326\text{ bulan}^{-1}$. Waktu penggandaannya $T_2 = \ln(2)/0{,}18326 \approx 3{,}78\text{ bulan}$. Latihan: Isotop medis teknesium-99m memiliki waktu paruh $t_{1/2} = 6$ jam. Jika dosis awal $800\text{ MBq}$, hitung konstanta peluruhan $k$ dan aktivitas tersisa setelah $15$ jam. Kunci jawaban: $k = \ln(2)/6 \approx 0{,}11552\text{ jam}^{-1}$; $A(15) = 800 e^{-15\ln(2)/6} = 800(2^{-2{,}5}) \approx 141{,}42\text{ MBq}$.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi dua titik tidak mengukur derau; jika ada lebih dari dua titik, gunakan regresi logaritmik pada Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi prosedur dasar kalibrasi cepat sebelum regresi kuadrat terkecil di Bab 12. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan logaritma basis 10 ($\log_{10}$) alih-alih logaritma natural ($\ln$) saat mencari $r$ dari $e^{rt}$.</p>
  </details>

  <details>
  <summary><h3>C. Model peluruhan radioaktif dan pendinginan termal terhadap lingkungan</h3></summary>
  <p><strong>Catatan:</strong> Penerapan Hukum Pendinginan Newton untuk pemodelan suhu benda yang mendekati suhu lingkungan $T_s$ secara asimtotik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memodelkan proses peluruhan menuju ambang non-nol $T_s$ dan mengkalibrasi konstanta laju termal dari data suhu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk persamaan $dT/dt = -k(T - T_s)$ dengan suhu lingkungan $T_s$</li>
    <li>Transformasi simpangan suhu $\Delta T(t) = T(t) - T_s$</li>
    <li>Aplikasi pada proses pendinginan industri dan penentuan waktu kejadian termal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Hukum Pendinginan Newton menyatakan bahwa laju perubahan suhu benda berbanding lurus dengan selisih suhunya terhadap suhu lingkungan konstan $T_s$: $dT/dt = -k(T - T_s)$, $k > 0$. Dengan mendefinisikan $\Delta T = T - T_s$, diperoleh model peluruhan eksponensial $\Delta T(t) = (T_0 - T_s)e^{-kt}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$T(t) = T_s + (T_0 - T_s)e^{-kt}$, sehingga $k = -\frac{1}{t_1}\ln\left(\frac{T(t_1) - T_s}{T_0 - T_s}\right)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Batang baja bersuhu $T_0 = 180^\circ\text{C}$ didinginkan di ruang $T_s = 25^\circ\text{C}$. Setelah $t_1 = 10$ menit, suhunya turun menjadi $118^\circ\text{C}$. Maka $k = -\frac{1}{10}\ln\left(\frac{118-25}{180-25}\right) = -0{,}1\ln(93/155) = -0{,}1\ln(0{,}6) \approx 0{,}05108\text{ menit}^{-1}$. Suhu mencapai $40^\circ\text{C}$ pada $t = -\frac{1}{0{,}05108}\ln\left(\frac{15}{155}\right) \approx 45{,}72\text{ menit}$. Latihan: Larutan kimia dihangatkan dari $T_0 = 15^\circ\text{C}$ di dalam inkubator bersuhu $T_s = 40^\circ\text{C}$. Jika $k = 0{,}08\text{ menit}^{-1}$, hitung suhu larutan setelah $15$ menit. Kunci jawaban: $T(15) = 40 + (15-40)e^{-1{,}2} = 40 - 25(0{,}30119) \approx 32{,}47^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan suhu di dalam benda seragam (bilangan Biot kecil) dan suhu lingkungan $T_s$ konstan.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kesamaan matematis antara model termal dan model pencampuran Bab 8B. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.2–4.3).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan rasio suhu absolut $T(t_1)/T_0$ ke dalam logaritma tanpa mengurangkan suhu lingkungan $T_s$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>D. Model pertumbuhan logistik dengan daya dukung (carrying capacity)</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan pertumbuhan terbatas $dP/dt = rP(1 - P/K)$ dan penafsiran kurva-S.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan model logistik dengan daya dukung $K$, menentukan solusi tertutupnya, dan memprediksi ukuran populasi maupun pangsa pasar.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna faktor penghambat $(1 - P/K)$ saat $P$ mendekati $K$</li>
    <li>Solusi logistik $P(t) = \frac{K}{1 + A e^{-rt}}$ dengan $A = (K - P_0)/P_0$</li>
    <li>Perilaku jangka panjang $\lim_{t\to\infty} P(t) = K$ dan kasus $P_0 > K$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Persamaan logistik memodifikasi model eksponensial dengan mengalikan laju relatif dengan faktor sisa ruang $(1 - P/K)$, menghasilkan $dP/dt = rP(1 - P/K)$, di mana $r$ adalah laju pertumbuhan intrinsik dan $K > 0$ adalah daya dukung (*carrying capacity*).</p>
  <h4>Rumus &amp; prosedur</h4><p>Solusi eksplisit melalui fraksi parsial: $P(t) = \frac{K}{1 + \left(\frac{K - P_0}{P_0}\right)e^{-rt}}$. Saat $P \ll K$, laju mendekati $rP$ (eksponensial); saat $P = K$, $dP/dt = 0$ (keseimbangan stabil).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Adopsi perangkat lunak di suatu industri berkapasitas pasar $K = 10.000$ perusahaan dimulai dengan $P_0 = 500$ pada $t=0$ dan $r = 0{,}5\text{ tahun}^{-1}$. Maka $A = (10.000-500)/500 = 19$, sehingga $P(t) = \frac{10.000}{1 + 19e^{-0{,}5t}}$. Pada $t=6$ tahun, $P(6) = \frac{10.000}{1 + 19e^{-3}} \approx \frac{10.000}{1{,}946} \approx 5.139$ perusahaan. Latihan: Untuk model logistik dengan $K=800$, $P_0=100$, dan $r=0{,}3\text{ hari}^{-1}$, hitung $P(5)$. Kunci jawaban: $A = (800-100)/100 = 7$; $P(5) = 800/(1 + 7e^{-1{,}5}) \approx 800/2{,}5619 \approx 312{,}3$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan daya dukung $K$ konstan tanpa efek panen atau jeda waktu reproduksi.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti penskalaan logistik pada Subbab 2C dan menjadi dasar penentuan titik belok di Subbab 9E. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.4); Giordano, Fox, & Horton (2014), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi parameter $r$ hanya dari satu data saat $P$ sudah mendekati $K$ dengan rumus eksponensial, sehingga nilai $r$ terhitung terlalu kecil.</p>
  </details>

  <details>
  <summary><h3>E. Titik belok laju pertumbuhan maksimum dan batas model populasi</h3></summary>
  <p><strong>Catatan:</strong> Penentuan titik $P = K/2$ tempat laju pertumbuhan $dP/dt$ mencapai puncaknya dan evaluasi batasan model logistik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa laju pertumbuhan logistik maksimum terjadi di $P = K/2$ serta mengenali kondisi saat model logistik perlu dimodifikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan kedua $d^2P/dt^2 = r^2 P(1 - P/K)(1 - 2P/K)$</li>
    <li>Nilai laju maksimum $(dP/dt)_{\text{maks}} = rK/4$ pada $P = K/2$</li>
    <li>Penerapan pada panen lestari maksimum (*maximum sustainable yield*) dan batas asumsi $K$ tetap</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju pertumbuhan $G(P) = rP(1 - P/K)$ adalah fungsi kuadrat cekung ke bawah terhadap $P$ yang mencapai maksimum ketika $G'(P) = r(1 - 2P/K) = 0$, yaitu tepat pada $P = K/2$. Titik ini merupakan titik belok kurva $P(t)$ di mana pertumbuhan beralih dari percepatan menjadi perlambatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu terjadinya titik belok: $t_{\text{belok}} = \frac{\ln A}{r} = \frac{1}{r}\ln\left(\frac{K - P_0}{P_0}\right)$ (untuk $P_0 < K/2$), dengan laju puncak $G(K/2) = \frac{rK}{4}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada adopsi perangkat lunak Subbab 9D ($K=10.000, P_0=500, r=0{,}5, A=19$), penjualan tahunan paling cepat terjadi saat $P = 5.000$, yaitu pada $t_{\text{belok}} = \ln(19)/0{,}5 \approx 5{,}89\text{ tahun}$, dengan laju puncak $rK/4 = 0{,}5(10.000)/4 = 1.250\text{ perusahaan/tahun}$. Latihan: Stok ikan di danau memiliki $K = 20.000$ ekor dan $r = 0{,}4\text{ tahun}^{-1}$. Tentukan ukuran populasi dan laju pertumbuhan maksimum yang dapat dipanen secara lestari setiap tahun. Kunci jawaban: Populasi optimal $P = K/2 = 10.000$ ekor dengan laju pertumbuhan maksimum $rK/4 = 0{,}4(20.000)/4 = 2.000\text{ ekor/tahun}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model panen konstan dengan risiko kepunahan bifurkasi (cakupan Buku 35).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis kurva-S dengan model manajemen sumber daya dan ekonomi pada Bab 10. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.4); Meerschaert (2013), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memanen populasi melebihi $rK/4$ atau menafsirkan $t_{\text{belok}}$ sebagai waktu tercapainya kejenuhan pasar penuh $K$.</p>
  </details>

  <details>
  <summary><h3>F. Model logistik dengan pemanenan proporsional</h3></summary>
  <p><strong>Catatan:</strong> Analisis perubahan keseimbangan dan laju panen berkelanjutan saat laju panen sebanding dengan populasi ($hP$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan titik keseimbangan baru dan laju panen lestari maksimum pada model logistik dengan upaya panen proporsional.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Modifikasi persamaan $dP/dt = rP(1 - P/K) - hP$</li>
    <li>Keseimbangan positif baru $P^* = K(1 - h/r)$ untuk $h < r$</li>
    <li>Maksimisasi hasil panen tunak $Y(h) = h P^*(h)$ terhadap upaya panen $h$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada pemanenan proporsional (misalnya upaya penangkapan konstan $h$ per satuan waktu), laju panen adalah $hP$ sehingga $\frac{dP}{dt} = rP\left(1 - \frac{P}{K}\right) - hP$. Selama $h < r$, populasi menuju keseimbangan positif $P^* = K\left(1 - \frac{h}{r}\right)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hasil panen tunak tahunan $Y(h) = h P^*(h) = K\left(h - \frac{h^2}{r}\right)$. Turunan $Y'(h) = K(1 - 2h/r) = 0$ memberi upaya panen optimal $h^* = r/2$, keseimbangan $P^* = K/2$, dan hasil maksimum $Y_{\text{maks}} = rK/4$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Populasi ikan memiliki $r = 0{,}6\text{ tahun}^{-1}$ dan $K = 10.000$ ekor. Jika laju panen proporsional ditetapkan $h = 0{,}2\text{ tahun}^{-1}$, maka keseimbangan barunya $P^* = 10.000(1 - 0{,}2/0{,}6) \approx 6.667$ ekor dengan hasil panen tunak $Y = 0{,}2(6.667) \approx 1.333$ ekor/tahun. Hasil panen maksimum $1.500$ ekor/tahun dicapai jika $h^* = 0{,}3\text{ tahun}^{-1}$ ($P^* = 5.000$). Latihan: Dengan $r = 0{,}5\text{ tahun}^{-1}$ dan $K = 8.000$, apa yang terjadi pada populasi jangka panjang jika upaya panen dinaikkan menjadi $h = 0{,}55\text{ tahun}^{-1}$? Kunci jawaban: Karena $h > r$, suku $(r - h) = -0{,}05 < 0$ sehingga $dP/dt < 0$ untuk semua $P > 0$; populasi akan punah ($P(t) \to 0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanenan konstan ($-H$) yang memiliki dua titik keseimbangan dan ambang kepunahan mendadak.</p>
  <h4>Keterkaitan</h4><p>Melengkapi titik belok Subbab 9E dengan optimasi turunan pertama dari Bab 10–11. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.4); Meerschaert (2013), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan upaya panen $h$ melampaui $r/2$ dengan harapan hasil panen ikut naik, padahal setelah $h > r/2$ hasil panen jangka panjang justru menurun hingga punah di $h \ge r$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Pemodelan Ekonomi dengan Kalkulus Marjinal</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada pemodelan fungsi biaya, pendapatan, elastisitas, dan surplus ekonomi satu variabel menggunakan kalkulus; optimasi riset operasi multivariabel menjadi cakupan Matematika Terapan.</p>
<p><strong>Catatan:</strong> Kalkulus marjinal memodelkan keputusan produksi dan penetapan harga melalui turunan biaya dan pendapatan serta integral surplus pasar.</p>

  <details>
  <summary><h3>A. Fungsi biaya total, biaya rata-rata, dan biaya marjinal</h3></summary>
  <p><strong>Catatan:</strong> Hubungan kalkulus antara biaya total $C(q)$, biaya rata-rata $\bar{C}(q)$, dan biaya marjinal $C'(q)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung biaya marjinal dan membuktikan kapan biaya rata-rata mencapai minimum pada titik perpotongan $C'(q) = \bar{C}(q)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Biaya tetap $C(0)$ versus biaya variabel</li>
    <li>Biaya marjinal $C'(q)$ sebagai hampiran biaya unit ke-$(q+1)$</li>
    <li>Syarat minimum biaya rata-rata $\bar{C}'(q) = 0 \iff C'(q) = \bar{C}(q)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk fungsi biaya total terdiferensialkan $C(q)$ pada kuantitas produksi $q > 0$, biaya rata-rata adalah $\bar{C}(q) = C(q)/q$ dan biaya marjinal adalah $MC(q) = C'(q)$. Turunan biaya rata-rata $\bar{C}'(q) = \frac{qC'(q) - C(q)}{q^2}$ bernilai nol tepat saat $C'(q) = \bar{C}(q)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $C(q) = F + aq + bq^2$ ($F, a, b > 0$): $\bar{C}(q) = \frac{F}{q} + a + bq$, minimum terjadi di $q^* = \sqrt{F/b}$ dengan $\bar{C}(q^*) = a + 2\sqrt{Fb}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pabrik memiliki biaya total $C(q) = 10.000 + 40q + 0{,}1q^2$ (ribu rupiah). Biaya marjinal $C'(q) = 40 + 0{,}2q$. Pada $q=100$, $C'(100) = 60$ ribu rupiah (hampiran biaya unit ke-101; nilai eksak $C(101)-C(100) = 60{,}1$). Biaya rata-rata minimum tercapai saat $\bar{C}(q) = C'(q) \Rightarrow \frac{10.000}{q} + 40 + 0{,}1q = 40 + 0{,}2q \Rightarrow q^* = \sqrt{100.000} \approx 316{,}23$ unit, dengan $\bar{C}_{\text{min}} \approx 103{,}25$ ribu rupiah/unit. Latihan: Diketahui $C(q) = 4.500 + 25q + 0{,}05q^2$. Tentukan kuantitas $q^*$ yang meminimumkan biaya rata-rata dan hitung $\bar{C}(q^*)$. Kunci jawaban: $q^* = \sqrt{4.500/0{,}05} = \sqrt{90.000} = 300$ unit; $\bar{C}(300) = 25 + 2\sqrt{225} = 55$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan produksi $q$ dapat diperlakukan kontinu dan mengabaikan diskon bahan baku bertingkat.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti model biaya penggal pada Bab 5 dan mendasari maksimisasi laba pada Subbab 10C. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Meminimumkan biaya total $C(q)$ (yang monoton naik di $q>0$) alih-alih meminimumkan biaya rata-rata $\bar{C}(q)$.</p>
  </details>

  <details>
  <summary><h3>B. Pendapatan marjinal, fungsi permintaan, dan elastisitas harga</h3></summary>
  <p><strong>Catatan:</strong> Pemodelan hubungan harga-kuantitas $p(q)$, pendapatan $R(q)=q\cdot p(q)$, dan elastisitas permintaan $E(p)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan pendapatan marjinal dari fungsi permintaan serta menghitung elastisitas harga permintaan untuk keputusan kenaikan atau penurunan harga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pendapatan marjinal $R'(q) = p(q) + q p'(q)$</li>
    <li>Definisi elastisitas harga $E(p) = -\frac{p}{q}\frac{dq}{dp}$ (konvensi positif)</li>
    <li>Hubungan tanda $dR/dp$ dengan status elastis ($E > 1$) versus inelastis ($E < 1$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika kuantitas terjual bergantung pada harga sebagai $q = D(p)$, pendapatan total adalah $R(p) = p\cdot D(p)$. Elastisitas harga permintaan $E(p) = -\frac{p}{D(p)}D'(p)$ mengukur rasio perubahan persen permintaan terhadap perubahan persen harga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan hasil kali memberi $\frac{dR}{dp} = D(p) + p D'(p) = D(p)\left(1 - E(p)\right)$. Maka jika $E(p) < 1$ (inelastis), menaikkan harga akan menaikkan pendapatan; jika $E(p) > 1$ (elastis), menurunkan harga akan menaikkan pendapatan; pendapatan maksimum tercapai pada $E(p)=1$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Permintaan harian produk adalah $q = 600 - 4p$ (dengan $p$ dalam ribu rupiah, $0 \le p \le 150$). Pada harga $p = 50$, $q = 400$ dan $D'(p) = -4$, sehingga $E(50) = -\frac{50}{400}(-4) = 0{,}5 < 1$ (inelastis). Karena $E < 1$, menaikkan harga meningkatkan pendapatan. Pendapatan maksimum terjadi saat $E(p)=1 \Rightarrow \frac{4p}{600-4p} = 1 \Rightarrow p^* = 75$ ribu rupiah ($R_{\text{maks}} = 75 \times 300 = 22.500$ ribu rupiah). Latihan: Untuk fungsi permintaan $q = 1.000 e^{-0{,}02p}$, hitung elastisitas $E(p)$ dan tentukan harga yang memaksimumkan pendapatan. Kunci jawaban: $D'(p) = -20 e^{-0{,}02p} = -0{,}02q$, sehingga $E(p) = -\frac{p}{q}(-0{,}02q) = 0{,}02p$; pendapatan maksimum saat $E(p)=1 \Rightarrow p^* = 1/0{,}02 = 50$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fungsi permintaan deterministik dan mengabaikan reaksi harga kompetitor.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pendapatan untuk optimasi laba pada Subbab 10C dan analisis sensitivitas elastis pada Bab 15. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Mengira pendapatan marjinal sama dengan harga $p$, padahal untuk menjual unit tambahan pada kurva permintaan menurun, harga seluruh unit ikut turun sehingga $R'(q) < p(q)$.</p>
  </details>

  <details>
  <summary><h3>C. Maksimisasi laba pada syarat turunan pertama dan kedua</h3></summary>
  <p><strong>Catatan:</strong> Penentuan tingkat output optimal yang memaksimumkan fungsi laba $\Pi(q) = R(q) - C(q)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan kuantitas dan harga optimal untuk memaksimumkan laba dengan menerapkan syarat $MR = MC$ serta uji turunan kedua.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat orde pertama $\Pi'(q) = R'(q) - C'(q) = 0$</li>
    <li>Syarat orde kedua $\Pi''(q) = R''(q) - C''(q) < 0$</li>
    <li>Pemeriksaan kendala kapasitas produksi $0 \le q \le q_{\text{maks}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laba total $\Pi(q) = R(q) - C(q)$ mencapai maksimum lokal di titik dalam $q^*$ apabila pendapatan marjinal tepat sama dengan biaya marjinal ($R'(q^*) = C'(q^*)$) dan kemiringan $R'$ lebih kecil daripada kemiringan $C'$ ($R''(q^*) < C''(q^*)$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah optimasi: (1) Susun $R(q) = q\cdot p(q)$ dan $C(q)$; (2) Selesaikan $R'(q) = C'(q)$ di dalam $[0, q_{\text{maks}}]$; (3) Uji $\Pi''(q^*) < 0$; (4) Bandingkan $\Pi(q^*)$ dengan $\Pi(0) = -F$ dan $\Pi(q_{\text{maks}})$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan fungsi permintaan $p(q) = 150 - 0{,}25q$ ($R(q) = 150q - 0{,}25q^2$) dan biaya $C(q) = 10.000 + 40q + 0{,}1q^2$: $R'(q) = 150 - 0{,}5q$ dan $C'(q) = 40 + 0{,}2q$. Syarat $R'(q)=C'(q)$ memberi $150 - 0{,}5q = 40 + 0{,}2q \Rightarrow 0{,}7q = 110 \Rightarrow q^* \approx 157{,}14$ unit. Uji $\Pi''(q) = -0{,}5 - 0{,}2 = -0{,}7 < 0$ (maksimum). Harga optimal $p(157{,}14) \approx 110{,}71$. Latihan: Jika $R(q) = 200q - q^2$ dan $C(q) = 1.200 + 20q + 0{,}5q^2$ dengan kapasitas pabrik maksimum $50$ unit, tentukan produksi optimal yang memaksimumkan laba. Kunci jawaban: $R'(q)=200-2q = C'(q)=20+q \Rightarrow 3q=180 \Rightarrow q=60$ (melampaui kapasitas $50$!). Karena $\Pi'(q) = 180 - 3q > 0$ pada seluruh $[0,50]$, laba maksimum dicapai di batas kapasitas $q^*=50$ dengan $\Pi(50) = 7.500 - 3.450 = 4.050$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada pasar produk tunggal tanpa kendala persediaan multi-periode.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan Subbab 10A dan 10B serta melatih pemeriksaan batas kapasitas untuk Bab 11. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Langsung menerima solusi $R'(q)=C'(q)$ tanpa memeriksa apakah titik tersebut memenuhi $\Pi''(q) < 0$, bernilai positif, atau berada di dalam kapasitas pabrik.</p>
  </details>

  <details>
  <summary><h3>D. Surplus konsumen dan surplus produsen melalui integral tentu</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan kesejahteraan ekonomi pasar di titik keseimbangan menggunakan luas daerah di antara kurva permintaan, penawaran, dan garis harga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan dan menghitung surplus konsumen serta surplus produsen pada titik keseimbangan $(q_e, p_e)$ dengan integral tentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan titik keseimbangan $D^{-1}(q_e) = S^{-1}(q_e)$</li>
    <li>Rumus surplus konsumen $\text{CS} = \int_0^{q_e} (p_D(q) - p_e)\,dq$</li>
    <li>Rumus surplus produsen $\text{PS} = \int_0^{q_e} (p_e - p_S(q))\,dq$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Surplus konsumen ($\text{CS}$) adalah total penghematan pembeli yang bersedia membayar lebih tinggi daripada harga pasar $p_e$. Surplus produsen ($\text{PS}$) adalah total kelebihan penerimaan penjual di atas harga minimum kesediaan menjual $p_S(q)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{CS} = \int_0^{q_e} p_D(q)\,dq - p_e q_e$; $\text{PS} = p_e q_e - \int_0^{q_e} p_S(q)\,dq$, dengan $(q_e, p_e)$ memenuhi $p_D(q_e) = p_S(q_e)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kurva permintaan $p_D(q) = 120 - 0{,}2q^2$ dan penawaran $p_S(q) = 20 + 0{,}8q^2$. Keseimbangan terjadi saat $120 - 0{,}2q^2 = 20 + 0{,}8q^2 \Rightarrow q^2 = 100 \Rightarrow q_e = 10$ dan $p_e = 100$. Maka $\text{CS} = \int_0^{10} (120 - 0{,}2q^2 - 100)\,dq = [20q - \frac{0{,}2}{3}q^3]_0^{10} = 200 - 66{,}67 = 133{,}33$; dan $\text{PS} = \int_0^{10} (100 - 20 - 0{,}8q^2)\,dq = [80q - \frac{0{,}8}{3}q^3]_0^{10} = 800 - 266{,}67 = 533{,}33$. Latihan: Hitung surplus konsumen jika $p_D(q) = 50 e^{-0{,}05q}$ pada kuantitas keseimbangan $q_e = 20$ ($p_e = 50 e^{-1}$). Kunci jawaban: $\text{CS} = \int_0^{20} 50 e^{-0{,}05q}\,dq - 20(50e^{-1}) = [-1.000 e^{-0{,}05q}]_0^{20} - 1.000e^{-1} = 1.000(1 - 2e^{-1}) \approx 264{,}24$.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan hilangnya bobot mati (*deadweight loss*) akibat pajak atau kuota secara terpisah, meski metodenya identik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan integral tentu dari Subbab 1E pada domain ekonomi mikro. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 6.1).</p>
  <h4>Kesalahan umum</h4><p>Tertukar mengintegralkan terhadap $p$ dengan batas $[0, q_e]$ atau lupa mengurangkan luas persegi panjang $p_e q_e$.</p>
  </details>

  <details>
  <summary><h3>E. Analisis titik impas dan batas asumsi fungsi biaya mulus</h3></summary>
  <p><strong>Catatan:</strong> Penentuan volume produksi impas ($\Pi(q)=0$) dengan metode analitik maupun Newton, serta evaluasi batas kehalusan kurva biaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan titik impas (*break-even*) pada model laba tak-linear dan menilai keterbatasan asumsi fungsi biaya terdiferensialkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan impas $R(q) = C(q)$ pada fungsi kuadratik atau transenden</li>
    <li>Pemakaian metode Newton $q_{n+1} = q_n - \Pi(q_n)/\Pi'(q_n)$ saat $R(q)=C(q)$ tak-linear</li>
    <li>Kesenjangan antara kurva mulus dan biaya lompatan kapasitas mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Titik impas adalah tingkat kuantitas $q_{\text{BE}}$ tempat laba bernilai nol ($R(q_{\text{BE}}) = C(q_{\text{BE}})$). Untuk model tak-linear, terdapat dua titik impas: batas bawah operasi layak dan batas atas sebelum biaya marjinal melonjak melampaui pendapatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selesaikan $\Pi(q) = 0$. Jika tidak berbentuk polinomial derajat $\le 2$, iterasi Newton $q_{n+1} = q_n - \frac{\Pi(q_n)}{\Pi'(q_n)}$ mengonvergensikan akar asal $q_0$ tidak terlalu dekat dengan titik puncak $\Pi'(q)=0$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada fungsi laba $\Pi(q) = -0{,}35q^2 + 110q - 10.000$, akar $\Pi(q)=0$ memenuhi $0{,}35q^2 - 110q + 10.000 = 0$, sehingga $q = \frac{110 \pm \sqrt{12.100 - 14.000}}{0{,}7}$. Karena diskriminan $-1.900 < 0$, proyek ini tidak pernah impas pada struktur harga saat ini (laba maksimum pun bernilai negatif: $\Pi(157{,}14) \approx -1.357$). Keputusan bisnisnya: hentikan atau naikkan harga. Latihan: Jika biaya tetap diturunkan menjadi $F = 6.000$ sehingga $\Pi(q) = -0{,}35q^2 + 110q - 6.000$, tentukan rentang $q$ yang menghasilkan laba positif (dibulatkan ke bilangan bulat terdekat). Kunci jawaban: Akar $\frac{110 \pm \sqrt{12.100 - 8.400}}{0{,}7} = \frac{110 \pm 60{,}83}{0{,}7} \approx 70{,}2$ dan $244{,}0$; laba positif pada $71 \le q \le 244$ unit.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan nilai waktu uang (diskonto) untuk proyek multi-tahun.</p>
  <h4>Keterkaitan</h4><p>Menjembatani pemodelan ekonomi dengan peringatan tentang biaya lompatan Bab 5 dan kesalahan model Bab 16. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan setiap proyek yang memiliki titik $MR=MC$ pasti menguntungkan tanpa memeriksa nilai $\Pi(q^*)$ terhadap nol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Optimasi Terkendala dan Desain Geometris Terapan</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada masalah optimasi terapan satu variabel setelah eliminasi kendala kesamaan; optimasi multivariabel dengan pengali Lagrange dibahas di kalkulus multivariabel.</p>
<p><strong>Catatan:</strong> Pemodelan desain wadah, rute lintasan, dan alokasi sumber daya selalu memadukan fungsi tujuan dan persamaan kendala.</p>

  <details>
  <summary><h3>A. Perumusan fungsi objektif dan kendala kesamaan satu variabel</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan deskripsi desain fisik menjadi fungsi objektif satu peubah beserta domain tertutup atau terbukanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan besaran yang dioptimalkan (objektif) dari besaran yang dibatasi (kendala), lalu mereduksinya menjadi fungsi satu variabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi fungsi tujuan $f(x, y)$ dan persamaan kendala $g(x, y) = c$</li>
    <li>Eliminasi satu peubah untuk memperoleh $F(x)$</li>
    <li>Penentuan domain fisik $x \in [a, b]$ atau $(a, b)$ sebelum mendiferensialkan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Masalah optimasi terkendala memiliki dua komponen: fungsi objektif yang diminimumkan atau dimaksimumkan, dan persamaan kendala yang mengikat hubungan antar-variabel desain. Substitusi kendala ke objektif menghasilkan fungsi satu variabel $F(x)$ pada domain fisik $I$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur lima langkah: (1) Nyatakan objektif $Q$ dan kendala $g=c$; (2) Nyatakan $y$ sebagai fungsi $x$ dari kendala; (3) Substitusi ke $Q(x)$; (4) Tentukan selang layak $I$; (5) Cari $Q'(x)=0$ di $I$ dan uji ekstremum.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Peternak memiliki $120\text{ m}$ pagar untuk memagari lahan persegi panjang bersebelahan dengan tembok lurus (hanya 3 sisi dipagar). Objektif: luas $A = x y$; kendala: $2x + y = 120 \Rightarrow y = 120 - 2x$. Substitusi memberi $A(x) = x(120 - 2x) = 120x - 2x^2$ dengan domain $0 < x < 60$. Turunan $A'(x) = 120 - 4x = 0 \Rightarrow x = 30\text{ m}$, $y = 60\text{ m}$, dan $A_{\text{maks}} = 1.800\text{ m}^2$. Latihan: Jumlah dua bilangan positif $x$ dan $y$ adalah $30$. Tentukan nilai $x$ dan $y$ yang memaksimumkan hasil kali $P = x^2 y$. Kunci jawaban: $y = 30 - x$, $P(x) = 30x^2 - x^3$ pada $(0,30)$; $P'(x) = 60x - 3x^2 = 0 \Rightarrow x = 20$, $y = 10$, $P_{\text{maks}} = 4.000$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada dua variabel desain dengan satu kendala kesamaan yang dapat dipecahkan secara eksplisit.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola umum bagi Subbab 11B hingga 11E. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7); Jerison (2010), MIT OCW 18.01SC (Unit 2 Part B).</p>
  <h4>Kesalahan umum</h4><p>Menurunkan fungsi objektif $A(x,y)$ secara langsung tanpa memasukkan kendala $g(x,y)=c$ terlebih dahulu.</p>
  </details>

  <details>
  <summary><h3>B. Optimasi luas dan volume kemasan dengan kendala bahan</h3></summary>
  <p><strong>Catatan:</strong> Desain dimensi silinder, kotak tanpa tutup, atau wadah dengan biaya bahan berbeda antara alas, dinding, dan tutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang dimensi kemasan optimal untuk meminimumkan biaya material atau memaksimumkan volume simpan dengan memperhitungkan perbedaan harga bahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model silinder tertutup: rasio optimal $h = 2r$ saat harga bahan seragam</li>
    <li>Perubahan rasio optimal ketika harga tutup/alas berbeda dari harga dinding</li>
    <li>Evaluasi dimensi optimal untuk kelayakan manufaktur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada desain kaleng silinder bervolume tetap $V_0 = \pi r^2 h$, luas permukaan total adalah $L = 2\pi r^2 + 2\pi r h$. Jika biaya per $\text{cm}^2$ alas/tutup adalah $c_1$ dan dinding $c_2$, maka biaya total adalah $B(r) = 2c_1\pi r^2 + \frac{2c_2 V_0}{r}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$B'(r) = 4c_1\pi r - \frac{2c_2 V_0}{r^2} = 0 \Rightarrow r^3 = \frac{c_2 V_0}{2c_1\pi}$. Karena $V_0 = \pi r^2 h$, rasio tinggi terhadap jari-jari optimalnya adalah $\frac{h}{r} = 2\frac{c_1}{c_2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Kaleng silinder bervolume $V_0 = 1.000\text{ cm}^3$ dibuat dari bahan dinding seharga Rp10/$\text{cm}^2$ ($c_2=10$) dan bahan alas-tutup lebih tebal seharga Rp20/$\text{cm}^2$ ($c_1=20$). Rasio optimalnya $\frac{h}{r} = 2(20/10) = 4$. Maka $r = \left(\frac{1.000}{4\pi}\right)^{1/3} \approx 4{,}30\text{ cm}$ dan $h = 4r \approx 17{,}20\text{ cm}$. Latihan: Kotak balok beralas persegi tanpa tutup harus memiliki volume $32\text{ m}^3$. Tentukan panjang sisi alas $x$ dan tinggi $h$ agar luas permukaan total $L = x^2 + 4xh$ minimum. Kunci jawaban: $h = 32/x^2$, $L(x) = x^2 + 128/x$; $L'(x) = 2x - 128/x^2 = 0 \Rightarrow x^3 = 64 \Rightarrow x = 4\text{ m}$ dan $h = 2\text{ m}$ ($L_{\text{min}} = 48\text{ m}^2$).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan lebar lipatan sambungan (*seam allowance*) pada pemotongan lembaran logam.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metode eliminasi kendala Subbab 11A dan memberi contoh konkret sensitivitas terhadap rasio harga $c_1/c_2$ pada Bab 15. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio $h = 2r$ secara baku padahal wadah tidak memiliki tutup atau harga bahan alas berbeda dengan dinding.</p>
  </details>

  <details>
  <summary><h3>C. Optimasi biaya jaringan pipa atau kabel dengan lintasan terpisah</h3></summary>
  <p><strong>Catatan:</strong> Penentuan titik belok lintasan optimal ketika biaya pemasangan per meter berbeda di dua medium (darat versus air/bawah tanah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi titik pendaratan optimal pada masalah lintasan dua medium serta memeriksa apakah titik optimal jatuh di ujung selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perumusan panjang miring $\sqrt{d^2 + x^2}$ di medium mahal dan $(L-x)$ di medium murah</li>
    <li>Penurunan syarat $\frac{x}{\sqrt{d^2+x^2}} = \frac{c_{\text{murah}}}{c_{\text{mahal}}}$ (Hukum Snell)</li>
    <li>Penanganan kasus ketika titik kritis berada di luar $[0, L]$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk menghubungkan titik di seberang sungai berlebar $d$ menuju titik berjarak hilir $L$ di darat, kabel melintasi air sejauh $\sqrt{d^2+x^2}$ (biaya $c_1$/m) lalu menyusuri darat sejauh $L - x$ (biaya $c_2$/m, $c_1 > c_2$). Total biaya adalah $B(x) = c_1\sqrt{d^2+x^2} + c_2(L-x)$ pada $x \in [0, L]$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$B'(x) = \frac{c_1 x}{\sqrt{d^2+x^2}} - c_2 = 0 \Rightarrow x^* = \frac{c_2 d}{\sqrt{c_1^2 - c_2^2}}$. Jika $x^* \ge L$, maka solusi optimal adalah garis lurus langsung $x = L$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pipa menyeberangi sungai selebar $d = 300\text{ m}$ menuju kilang sejauh $L = 1.000\text{ m}$ di hilir, dengan biaya bawah air $c_1 = 500$ ribu/m dan biaya darat $c_2 = 300$ ribu/m. Maka $x^* = \frac{300(300)}{\sqrt{500^2 - 300^2}} = \frac{90.000}{400} = 225\text{ m}$ ($\le 1.000\text{ m}$). Biaya minimumnya $500\sqrt{300^2+225^2} + 300(1.000-225) = 500(375) + 232.500 = 420.000$ ribu rupiah. Latihan: Gunakan data yang sama kecuali jarak hilir $L = 150\text{ m}$. Di mana titik pendaratan optimalnya? Kunci jawaban: Karena $x^* = 225\text{ m} > L = 150\text{ m}$, $B'(x) < 0$ pada seluruh $[0, 150]$, sehingga biaya minimum terjadi di ujung $x = 150\text{ m}$ (pipa langsung lurus melintasi sungai menuju kilang).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan garis pantai lurus dan biaya per meter konstan di masing-masing medium.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan pentingnya pemeriksaan ujung selang yang dibahas lebih formal di Subbab 11D. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $x^*$ hasil $B'(x)=0$ meskipun nilainya lebih besar daripada jarak $L$ yang tersedia.</p>
  </details>

  <details>
  <summary><h3>D. Uji turunan pertama, turunan kedua, dan nilai ujung selang tertutup</h3></summary>
  <p><strong>Catatan:</strong> Verifikasi ketat bahwa titik kritis yang ditemukan benar-benar minimum atau maksimum global pada domainnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi jenis ekstremum menggunakan uji turunan kedua atau perubahan tanda turunan pertama serta membandingkannya dengan nilai di titik ujung selang.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan ekstremum lokal dan ekstremum global pada selang tertutup $[a,b]$</li>
    <li>Uji tanda $F''(x^*) > 0$ (minimum) atau $< 0$ (maksimum)</li>
    <li>Penanganan domain terbuka $(0, \infty)$ dengan analisis perilaku batas asimtotik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Berdasarkan Teorema Nilai Ekstrem, fungsi kontinu pada selang tertutup $[a,b]$ pasti mencapai nilai maksimum dan minimum globalnya di titik stasioner interior ($F'(x)=0$), titik singular ($F'(x)$ tidak ada), atau titik ujung $a$ dan $b$. Pada domain terbuka $(a,b)$, satu-satunya titik stasioner dengan $F''(x) > 0$ di seluruh $(a,b)$ menjamin minimum global.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: (1) Hitung $F''(x^*)$; (2) Bila $F''(x^*)=0$, periksa tanda $F'(x)$ di kiri dan kanan $x^*$; (3) Hitung $F(a)$ dan $F(b)$ jika domain tertutup; (4) Jika domain terbuka, periksa $\lim_{x\to a^+} F(x)$ dan $\lim_{x\to b^-} F(x)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah kawat sepanjang $20\text{ cm}$ dipotong menjadi dua bagian: satu dibentuk persegi (keliling $x$, luas $(x/4)^2$) dan sisanya lingkaran (keliling $20-x$, luas $(20-x)^2/(4\pi)$) dengan $x \in [0, 20]$. Total luas $L(x) = \frac{x^2}{16} + \frac{(20-x)^2}{4\pi}$. Turunan $L'(x) = \frac{x}{8} - \frac{20-x}{2\pi} = 0 \Rightarrow x^* = \frac{160}{2\pi + 8} \approx 11{,}20\text{ cm}$. Karena $L''(x) = \frac{1}{8} + \frac{1}{2\pi} > 0$, $x^*$ adalah minimum global ($L(11{,}20) \approx 14{,}00\text{ cm}^2$). Untuk maksimum global, periksa ujung selang: $L(0) = 400/(4\pi) \approx 31{,}83\text{ cm}^2$ dan $L(20) = 400/16 = 25\text{ cm}^2$. Jadi luas maksimum dicapai di $x=0$ (seluruh kawat jadi lingkaran). Latihan: Tentukan nilai maksimum dan minimum fungsi $f(x) = x^3 - 12x + 5$ pada selang tertutup $[0, 3]$. Kunci jawaban: $f'(x)=3x^2-12=0 \Rightarrow x=2 \in [0,3]$. Nilai kandidat: $f(0)=5$, $f(2)=8-24+5=-11$ (minimum global), $f(3)=27-36+5=-4$ (maksimum global di $x=0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode numerik optimasi tak-terdiferensialkan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi optimasi penggal Bab 5D dan mencegah kesalahan klasik di Bab 16D. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.3 & 4.5).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan $x^*$ dari $F'(x)=0$ sebagai maksimum global padahal $F''(x^*) > 0$ (justru minimum) atau kalah oleh nilai ujung selang.</p>
  </details>

  <details>
  <summary><h3>E. Interpretasi fisik solusi optimal dan kendala aktif</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan hasil matematis $x^*$ ke keputusan desain praktis, termasuk pemaknaan kelonggaran kendala dan pembulatan ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menginterpretasikan arti fisik solusi optimal, membedakan kendala aktif versus tidak aktif, serta menguji dampak pembulatan dimensi ke ukuran standar pabrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arti kendala aktif (solusi berada tepat di batas selang layak)</li>
    <li>Evaluasi kedataran kurva tujuan di sekitar $x^*$ ($F(x^* \pm \delta)$)</li>
    <li>Dampak pembulatan dimensi optimal ke kelipatan manufaktur terdekat</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Suatu kendala disebut aktif pada solusi optimal jika ketidaksetaraan terpenuhi sebagai kesamaan (misalnya seluruh anggaran atau kapasitas ruang habis terpakai). Karena $F'(x^*)=0$ di titik optimal interior, penyimpangan kecil $\delta$ di sekitar $x^*$ hanya mengubah nilai objektif sebesar orde kuadratik $\frac{1}{2}F''(x^*)\delta^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penalti biaya akibat pembulatan dari $x^*$ ke ukuran standar $x_{\text{std}}$ dihitung melalui $\Delta F = F(x_{\text{std}}) - F(x^*) \approx \frac{1}{2}F''(x^*)(x_{\text{std}} - x^*)^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada desain kaleng Subbab 11B ($V_0 = 1.000\text{ cm}^3$), dimensi optimal teoritis adalah $r^* = 4{,}30\text{ cm}$ dan $h^* = 17{,}20\text{ cm}$ dengan biaya Rp$13.949$? Mari hitung eksak: $B(4{,}30) = 2(20)\pi(4{,}30)^2 + 2(10)(1.000)/4{,}30 \approx 2.323{,}5 + 4.651{,}2 = \text{Rp}6.974{,}7$. Jika mesin hanya mencetak kelipatan $0{,}5\text{ cm}$ sehingga dipilih $r_{\text{std}} = 4{,}5\text{ cm}$ ($h = 15{,}72\text{ cm}$), maka $B(4{,}5) = 40\pi(20{,}25) + 20.000/4{,}5 \approx 2.544{,}7 + 4.444{,}4 = \text{Rp}6.989{,}1$ (selisih hanya $+0{,}21\%$). Kurva biaya yang landai di sekitar minimum membuat pembulatan sangat aman. Latihan: Untuk kotak tanpa tutup Subbab 11B ($L(x) = x^2 + 128/x$, optimal di $x^*=4\text{ m}$ dengan $L(4)=48\text{ m}^2$), hitung persentase kenaikan luas permukaan jika $x$ dibulatkan menjadi $x_{\text{std}}=4{,}2\text{ m}$. Kunci jawaban: $L(4{,}2) = 17{,}64 + 128/4{,}2 \approx 48{,}116\text{ m}^2$; kenaikan $(48{,}116-48)/48 \approx 0{,}24\%$.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi sensitivitas lokal sekitar satu solusi optimal tanpa memodelkan ketidakpastian stokastik.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan hasil optimasi Bab 11 dengan analisis sensitivitas Bab 15 dan komunikasi keputusan Bab 17. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1.3 & Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan fabrikasi presisi tinggi hingga desimal keempat padahal kurva objektif di sekitar titik optimal sangat landai.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kalibrasi Parameter dari Data dan Kuadrat Terkecil</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada penurunan dan penerapan metode kuadrat terkecil menggunakan turunan parsial untuk kalibrasi parameter model kalkulus; statistika inferensial lanjutan menjadi cakupan bidang Statistika.</p>
<p><strong>Catatan:</strong> Model mekanistik membutuhkan nilai parameter yang dikalibrasi dari data observasi agar prediksi selaras dengan kenyataan.</p>

  <details>
  <summary><h3>A. Perbedaan parameter teoretis dan parameter hasil kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Pembedaan antara konstanta alam/fisika baku dan parameter empiris efektif yang harus diestimasi dari data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan parameter yang nilainya diambil dari literatur fisika/standar dan parameter efektif yang harus dikalibrasi dari data lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konstanta universal ($g$, $R$) versus koefisien efektif ($k$, $r$, $b$)</li>
    <li>Mengapa koefisien efektif merangkum faktor geometri dan lingkungan yang disederhanakan</li>
    <li>Ketergantungan hasil kalibrasi pada satuan dan kondisi pengukuran</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Parameter teoretis memiliki nilai baku terukur secara terpisah (misalnya percepatan gravitasi $g = 9{,}80665\text{ m/s}^2$), sedangkan parameter kalibrasi (misalnya konstanta pendinginan $k$ atau daya dukung $K$) bergantung pada sistem spesifik dan harus dicocokkan dari data observasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi parameter bebas: tuliskan persamaan model $y = f(t; \theta_1, \dots, \theta_m)$, pisahkan $\theta_{\text{baku}}$ yang sudah diketahui, dan sisakan $\theta_{\text{kalibrasi}}$ yang akan diestimasi dari $n \ge m$ pasang data $(t_i, y_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model tangki bocor $dh/dt = -c\sqrt{2gh}$, $g = 9{,}8\text{ m/s}^2$ adalah parameter teoretis, sedangkan koefisien kontraksi lubang efektif $c \in (0, 1]$ adalah parameter kalibrasi yang nilainya bergantung pada kekasaran tepi lubang dan diestimasi dari data penurunan tinggi air. Latihan: Pada model pertumbuhan logistik $P(t) = \frac{K}{1 + A e^{-rt}}$ yang dipasang pada data adopsi kendaraan listrik di sebuah kota, kelompokkan mana yang merupakan parameter kalibrasi dan jelaskan mengapa $K$ perlu dikalibrasi ulang untuk kota berbeda. Kunci jawaban: $r$, $K$, dan $A$ (jika $P_0$ berderau) adalah parameter kalibrasi; $K$ bergantung pada jumlah rumah tangga dan infrastruktur kota tersebut sehingga tidak universal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi Bayesian dengan distribusi prior.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti identifikasi parameter pada Subbab 1C dan mendasari metode kuadrat terkecil pada Subbab 12B. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai parameter efektif $k$ yang dikalibrasi di laboratorium untuk memprediksi skala lapangan tanpa memeriksa perbedaan geometri atau lingkungan.</p>
  </details>

  <details>
  <summary><h3>B. Regresi linear kuadrat terkecil melalui turunan parsial fungsi galat</h3></summary>
  <p><strong>Catatan:</strong> Penurunan rumus kemiringan $m$ dan intersep $c$ dengan meminimumkan jumlah kuadrat residual $S(m, c)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menerapkan rumus kuadrat terkecil untuk mencocokkan garis lurus $y = mx + c$ maupun model proporsional $y = kx$ terhadap data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fungsi jumlah kuadrat galat $S(m,c) = \sum (y_i - (mx_i + c))^2$</li>
    <li>Syarat stasioner $\partial S/\partial m = 0$ dan $\partial S/\partial c = 0$</li>
    <li>Kasus khusus proporsional tanpa intersep $y = kx$ dengan $k = \frac{\sum x_i y_i}{\sum x_i^2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Metode kuadrat terkecil (*ordinary least squares*) memilih parameter model yang meminimumkan jumlah kuadrat selisih vertikal antara data teramati $y_i$ dan prediksi model $\hat{y}_i$: $S = \sum_{i=1}^n (y_i - \hat{y}_i)^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $y = kx$: $S'(k) = -2\sum x_i(y_i - kx_i) = 0 \Rightarrow k = \frac{\sum x_i y_i}{\sum x_i^2}$. Untuk $y = mx + c$: $m = \frac{n\sum x_i y_i - (\sum x_i)(\sum y_i)}{n\sum x_i^2 - (\sum x_i)^2}$ dan $c = \bar{y} - m\bar{x}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pengukuran gaya pegas $F_i$ (N) pada simpangan $x_i$ (m) memberi data $(0{,}1; 19)$, $(0{,}2; 41)$, $(0{,}3; 59)$, $(0{,}4; 81)$. Untuk model proporsional $F = kx$: $\sum x_i F_i = 0{,}1(19)+0{,}2(41)+0{,}3(59)+0{,}4(81) = 1{,}9+8{,}2+17{,}7+32{,}4 = 60{,}2$; $\sum x_i^2 = 0{,}01+0{,}04+0{,}09+0{,}16 = 0{,}30$. Jadi $k = 60{,}2/0{,}30 \approx 200{,}67\text{ N/m}$. Latihan: Hitung gradien $m$ dan intersep $c$ regresi linear kuadrat terkecil untuk data $(1, 3)$, $(2, 5)$, $(3, 8)$ menggunakan rumus di atas. Kunci jawaban: $n=3$, $\sum x=6$, $\sum y=16$, $\sum x^2=14$, $\sum xy=37$; $m = (3\cdot 37 - 6\cdot 16)/(3\cdot 14 - 36) = (111-96)/6 = 2{,}5$; $c = 16/3 - 2{,}5(2) = 1/3 \approx 0{,}333$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan galat hanya berada pada variabel terikat $y$ dan bervariansi seragam.</p>
  <h4>Keterkaitan</h4><p>Menjembatani kalkulus optimasi dengan transformasi data pada Subbab 12C. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4.3); Strang & Herman (2016), Vol. 1 (Bab 4.7).</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus regresi berintersep $y = mx + c$ padahal teori fisik mewajibkan $y(0)=0$, atau sebaliknya memaksakan $c=0$ saat ada offset kalibrasi sensor.</p>
  </details>

  <details>
  <summary><h3>C. Transformasi logaritmik untuk kalibrasi model eksponensial dan pangkat</h3></summary>
  <p><strong>Catatan:</strong> Linearisasi model $y = a e^{bx}$ dan $y = a x^b$ menjadi regresi linear melalui transformasi logaritma natural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengubah model eksponensial dan model pangkat ke bentuk linear semilog atau log-log, mengkalibrasi parameternya, lalu mengembalikannya ke skala asli.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi semilog: $\ln y = \ln a + b x$ untuk $y = a e^{bx}$</li>
    <li>Transformasi log-log: $\ln y = \ln a + b \ln x$ untuk $y = a x^b$</li>
    <li>Perbedaan residual pada ruang logaritma versus residual pada ruang asli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model eksponensial $y = a e^{bx}$ ($a>0$) menjadi linear dalam $x$ dan $Y = \ln y$ karena $\ln y = \ln a + bx$. Model pangkat $y = a x^b$ ($a, x > 0$) menjadi linear dalam $X = \ln x$ dan $Y = \ln y$ karena $\ln y = \ln a + b\ln x$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah kalibrasi: (1) Hitung $Y_i = \ln y_i$ (dan $X_i = \ln x_i$ untuk model pangkat); (2) Terapkan regresi linear kuadrat terkecil untuk memperoleh kemiringan $m$ dan intersep $c$; (3) Kembalikan $b = m$ dan $a = e^c$; (4) Hitung galat prediksi pada skala asli $y_i - \hat{y}_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data peluruhan intensitas cahaya pada kedalaman air $x$ (m) tercatat $(0, 100)$, $(2, 55)$, $(4, 30)$. Nilai $Y_i = \ln y_i$ berturut-turut $4{,}605$, $4{,}007$, $3{,}401$. Dengan $x_i \in \{0, 2, 4\}$ ($ar{x}=2, \bar{Y}=4{,}004$), $\sum (x_i-\bar{x})(Y_i-\bar{Y}) = (-2)(0{,}601) + 0 + (2)(-0{,}603) = -2{,}408$ dan $\sum (x_i-\bar{x})^2 = 8$, maka $b = -2{,}408/8 = -0{,}301\text{ m}^{-1}$ dan $c = 4{,}004 - (-0{,}301)(2) = 4{,}606 \Rightarrow a = e^{4{,}606} \approx 100{,}1$. Modelnya $y(x) = 100{,}1 e^{-0{,}301x}$. Latihan: Untuk model pangkat $y = a x^b$ dengan data tertransformasi $(\ln x_i, \ln y_i)$ yaitu $(0, 1{,}10)$ dan $(1{,}386; 3{,}872)$ (untuk $x=1$ dan $x=4$), tentukan $a$ dan $b$. Kunci jawaban: $b = (3{,}872 - 1{,}10)/1{,}386 = 2{,}00$; $a = e^{1{,}10} \approx 3{,}00$, sehingga $y = 3x^2$.</p>
  <h4>Batas Cakupan</h4><p>Transformasi $\ln y_i$ tidak dapat dilakukan jika ada data $y_i \le 0$; model dengan offset seperti $T_s + (T_0-T_s)e^{-kt}$ mewajibkan pengurangan $T_s$ terlebih dahulu.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan kalibrasi dua titik Bab 9B menjadi kalibrasi multi-titik yang lebih tahan derau. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4.4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan RMSE pada ruang $\ln y$ untuk membandingkan kinerja model log-linear terhadap model linear yang dihitung pada ruang $y$ asli.</p>
  </details>

  <details>
  <summary><h3>D. Pemisahan data latih (in-sample) dan data uji (out-of-sample)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kemampuan generalisasi model dengan menahan sebagian data observasi untuk pengujian validasi independen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membagi data empiris menjadi himpunan kalibrasi (latih) dan himpunan validasi (uji) serta menafsirkan selisih galat di antara keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tujuan pemisahan data latih versus data uji</li>
    <li>Pembagian kronologis untuk data deret waktu versus acak untuk data lintang</li>
    <li>Perbandingan $\text{RMSE}_{\text{latih}}$ terhadap $\text{RMSE}_{\text{uji}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Data latih (*in-sample*) adalah subkumpulan data yang digunakan untuk mengkalibrasi parameter model, sedangkan data uji (*out-of-sample*) adalah data yang sengaja disisihkan dan baru dipakai setelah kalibrasi selesai untuk mengukur daya prediksi sejati.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur validasi: (1) Pisahkan data (misalnya $70\%\text{–}80\%$ awal untuk latih, $20\%\text{–}30\%$ akhir untuk uji pada deret waktu); (2) Kalibrasi parameter hanya pada data latih; (3) Hitung $\text{RMSE}_{\text{latih}}$ dan $\text{RMSE}_{\text{uji}}$; (4) Jika $\text{RMSE}_{\text{uji}} \gg \text{RMSE}_{\text{latih}}$, indikasi *overfitting* atau pergeseran rezim.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data pertumbuhan bakteri selama $10$ jam dipisah: jam $0\text{–}6$ untuk kalibrasi ($\text{RMSE}_{\text{latih}} = 18$ sel), dan jam $7\text{–}10$ untuk uji. Model eksponensial memberi $\text{RMSE}_{\text{uji}} = 1.450$ sel (melonjak tajam karena koloni mulai jenuh), sedangkan model logistik yang dikalibrasi pada jam $0\text{–}6$ memberi $\text{RMSE}_{\text{uji}} = 24$ sel. Latihan: Mengapa pada data deret waktu suhu harian selama 30 hari, pemisahan latih-uji sebaiknya memakai hari 1–21 sebagai latih dan hari 22–30 sebagai uji, bukan memilih hari secara acak? Kunci jawaban: Karena tujuan model deret waktu adalah memprediksi ke masa depan; pemisahan acak membocorkan informasi masa depan ke kalibrasi sehingga meremehkan galat prediksi nyata.</p>
  <h4>Batas Cakupan</h4><p>Pada sampel sangat kecil ($n < 8$), validasi silang *leave-one-out* lebih disarankan daripada pemisahan tunggal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pengujian model pada Bab 13 dan pencegahan kesalahan validasi Bab 16E. Rujukan: Giordano, Fox, & Horton (2014), Bab 4; Meerschaert (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengkalibrasi parameter pada seluruh 100% data lalu mengklaim model akurat hanya berdasarkan kecocokan di dalam data latih.</p>
  </details>

  <details>
  <summary><h3>E. Risiko overfitting dan ketidakidentifikasian parameter</h3></summary>
  <p><strong>Catatan:</strong> Pencegahan penambahan parameter berlebih yang hanya menghafal derau data dan pengenalan parameter yang tidak dapat dipisahkan secara unik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala *overfitting* polinomial derajat tinggi dan kondisi ketidakidentifikasian parameter (*non-identifiability*) dari data yang terbatas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Polinomial derajat $n-1$ yang selalu melewati $n$ titik namun berosilasi liar di antaranya</li>
    <li>Kompensasi antar-parameter (misalnya hanya produk $a\cdot b$ yang teridentifikasi, bukan $a$ dan $b$ terpisah)</li>
    <li>Prinsip parsimoni (Ockham): pilih model paling sederhana dengan galat uji memadai</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>*Overfitting* terjadi saat model memiliki terlalu banyak parameter bebas relatif terhadap jumlah data, sehingga mengikuti derau pengukuran dan gagal pada data baru. Ketidakidentifikasian parameter berarti lebih dari satu kombinasi nilai parameter menghasilkan kurva keluaran yang identik pada domain data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh ketidakidentifikasian struktural: pada $y(t) = \frac{k_1 k_2}{k_1 + k_2} t$, data hanya menentukan konstanta gabungan $k_{\text{ef}} = \frac{k_1 k_2}{k_1 + k_2}$; tanpa data tambahan, $k_1$ dan $k_2$ tidak dapat ditentukan secara unik. Prinsip parsimoni menjaga rasio jumlah data terhadap jumlah parameter $n/p \ge 5$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Lima titik data $(1, 2{,}1), (2, 3{,}9), (3, 6{,}2), (4, 7{,}8), (5, 10{,}1)$ dapat dicocokkan tepat ($\text{RMSE}_{\text{latih}}=0$) oleh polinomial derajat 4, tetapi pada $x=5{,}5$ polinomial tersebut melesat atau berayun jauh dari garis tren $y \approx 2x$, sementara model 1-parameter $y = 2{,}01x$ memberi prediksi konsisten. Latihan: Pada model $f(t) = A e^{r(t - t_0)}$, apakah ketiga parameter $A, r, t_0$ dapat diidentifikasi secara unik dari data $(t_i, y_i)$ saja? Jelaskan alasannya. Kunci jawaban: Tidak; karena $A e^{r(t-t_0)} = (A e^{-rt_0}) e^{rt} = C e^{rt}$, tak hingga pasangan $(A, t_0)$ menghasilkan nilai $C = A e^{-rt_0}$ yang sama persis, sehingga hanya dua parameter efektif ($C$ dan $r$) yang dapat diidentifikasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kriteria informasi statistik formal (AIC/BIC) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kalibrasi Bab 12 dengan evaluasi trade-off kompleksitas model pada Bab 17C. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4.2 & 4.5).</p>
  <h4>Kesalahan umum</h4><p>Terus menaikkan derajat polinomial hingga galat data latih mendekati nol tanpa menguji perilaku interpolasi dan ekstrapolasi.</p>
  </details>

  <details>
  <summary><h3>F. Kalibrasi parameter model logistik dengan transformasi log-rasio</h3></summary>
  <p><strong>Catatan:</strong> Penaksiran laju pertumbuhan intrinsik $r$ dari data deret waktu ketika daya dukung $K$ diketahui atau diestimasi terlebih dahulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melinierkan persamaan logistik menjadi $\ln\left(\frac{K - P}{P}\right) = \ln A - rt$ untuk mengkalibrasi parameter $r$ dan $P_0$ secara kuadrat terkecil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Transformasi $\frac{K - P(t)}{P(t)} = A e^{-rt}$</li>
    <li>Regresi linear $Z_i = \ln\left(\frac{K - P_i}{P_i}\right)$ terhadap $t_i$</li>
    <li>Syarat domain data $0 < P_i < K$ sebelum transformasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dari solusi logistik $P(t) = \frac{K}{1 + A e^{-rt}}$, penataan ulang aljabar memberi $\frac{K - P(t)}{P(t)} = A e^{-rt}$. Pengambilan logaritma natural menghasilkan persamaan linear $Z(t) = \ln\left(\frac{K - P(t)}{P(t)}\right) = \ln A - rt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $K$ yang diketahui dan data $0 < P_i < K$: hitung $Z_i = \ln((K - P_i)/P_i)$, lalu jalankan regresi linear $Z = c + m t$; diperoleh $r = -m$, $A = e^c$, dan $\hat{P}_0 = K/(1+A)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk pasar berkapasitas $K = 1.000$, data adopsi pada $t = 0, 2, 4$ tahun tercatat $P = 100, 250, 500$. Nilai rasio $(K-P)/P$ adalah $9, 3, 1$, sehingga $Z_i = \ln(9) \approx 2{,}197$, $\ln(3) \approx 1{,}099$, dan $\ln(1) = 0$. Kemiringan tepat $-1{,}099/2 = -0{,}5493$, sehingga $r = 0{,}5493\text{ tahun}^{-1}$ dan $A = e^{2{,}197} = 9$. Latihan: Jika $K = 500$ dan pada $t = 1$ dan $t = 3$ terukur $P(1) = 100$ dan $P(3) = 250$, hitung laju $r$ dengan transformasi log-rasio. Kunci jawaban: $Z(1) = \ln(400/100) = \ln 4 \approx 1{,}3863$; $Z(3) = \ln(250/250) = 0$. Jadi $r = -(0 - 1{,}3863)/(3-1) \approx 0{,}6931\text{ tahun}^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Memerlukan nilai $K$ terlebih dahulu dan tidak dapat memproses titik pengamatan di mana $P_i \ge K$.</p>
  <h4>Keterkaitan</h4><p>Memperluas kalibrasi semilog Subbab 12C ke model logistik Bab 9D. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4 & Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai tebakan $K$ yang lebih kecil daripada data observasi $P_i$ terbesar sehingga $(K - P_i)/P_i \le 0$ dan $\ln$ tidak terdefinisi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pembacaan Data Empiris, Galat Pengukuran, dan Residual</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada evaluasi kuantitatif kecocokan model terhadap data empiris serta operasi diferensiasi dan integrasi numerik langsung pada data diskret.</p>
<p><strong>Catatan:</strong> Data nyata selalu mengandung derau pengukuran; pemodel harus mampu membaca residual dan mengekstrak laju maupun integral dari data tabel.</p>

  <details>
  <summary><h3>A. Pembedaan galat acak, galat sistematik, dan outlier</h3></summary>
  <p><strong>Catatan:</strong> Diagnosis sumber penyimpangan data sebelum melakukan kalibrasi atau revisi persamaan model.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan galat acak, bias sistematik alat ukur, dan pencilan (*outlier*) pada kumpulan data pengamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat acak berpusat di nol versus bias sistematik dengan pergeseran konstan/proporsional</li>
    <li>Identifikasi pencilan berdasarkan konteks fisik dan penyimpangan ekstrem</li>
    <li>Keputusan mempertahankan, mengoreksi offset, atau menandai data</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Galat acak adalah fluktuasi pengukuran tak-terduga di sekitar nilai sebenarnya dengan rata-rata mendekati nol. Galat sistematik adalah pergeseran konsisten akibat kalibrasi alat atau asumsi yang kurang. Pencilan (*outlier*) adalah titik pengamatan tunggal yang menyimpang jauh dari pola keseluruhan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk selisih $e_i = y_i - \hat{y}_i$: jika rata-rata $\bar{e} = \frac{1}{n}\sum e_i$ jauh dari nol secara konsisten, terdapat bias sistematik; titik dengan $|e_i| > 3\cdot \text{RMSE}$ layak diperiksa apakah terjadi kesalahan pencatatan atau fenomena fisik nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Termometer digital selalu membaca $1{,}2^\circ\text{C}$ lebih tinggi dari titik didih dan titik beku air; ini galat sistematik yang dikoreksi dengan mengurangkan $1{,}2^\circ\text{C}$ dari semua data sebelum kalibrasi Hukum Pendinginan Newton. Sebaliknya, jika satu pembacaan pada $t=12$ menit melonjak dari $55^\circ\text{C}$ ke $550^\circ\text{C}$ lalu kembali ke $52^\circ\text{C}$, itu adalah pencilan kesalahan ketik. Latihan: Lima pengukuran berulang debit pipa menghasilkan $10{,}1$; $9{,}9$; $10{,}2$; $9{,}8$; dan $24{,}5\text{ L/s}$. Identifikasi mana pencilan dan hitung rata-rata tanpa pencilan tersebut. Kunci jawaban: $24{,}5\text{ L/s}$ adalah pencilan; rata-rata empat pengukuran lainnya adalah $(10{,}1+9{,}9+10{,}2+9{,}8)/4 = 10{,}0\text{ L/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji hipotesis statistika formal untuk deteksi *outlier* (seperti uji Grubbs).</p>
  <h4>Keterkaitan</h4><p>Menjadi tahap penyaringan data sebelum kalibrasi Bab 12 dan perhitungan residual Subbab 13B. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menghapus titik data yang sebenarnya merupakan sinyal fisik penting (misalnya lonjakan beban puncak) hanya karena dianggap mengganggu garis tren.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan residual, RMSE, dan R^2 pada prediksi model</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran akurasi model menggunakan metrik galat absolut, akar rata-rata kuadrat galat (RMSE), dan koefisien determinasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung residual tiap titik, galat maksimum, RMSE, dan $R^2$ untuk membandingkan kinerja dua kandidat model pada data yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi residual $e_i = y_i - \hat{y}_i$</li>
    <li>Rumus $\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^n e_i^2}$ dan satuannya yang sama dengan $y$</li>
    <li>Rumus $R^2 = 1 - \frac{\sum e_i^2}{\sum (y_i - \bar{y})^2}$ dan batas tafsirannya</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Residual pada titik ke-$i$ adalah $e_i = y_{\text{data},i} - \hat{y}_i$. *Root Mean Square Error* ($\text{RMSE}$) mengukur simpangan baku rata-rata prediksi dalam satuan asli variabel $y$. Koefisien determinasi $R^2$ mengukur proporsi keragaman data di sekitar rata-rata $\bar{y}$ yang berhasil dijelaskan oleh model.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\text{MAE} = \frac{1}{n}\sum_{i=1}^n |e_i|$; $\text{RMSE} = \sqrt{\frac{1}{n}\sum_{i=1}^n (y_i - \hat{y}_i)^2}$; $R^2 = 1 - \frac{\text{SSE}}{\text{SST}}$ dengan $\text{SSE}=\sum (y_i-\hat{y}_i)^2$ dan $\text{SST}=\sum (y_i-\bar{y})^2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data terukur $y = [10, 14, 19, 25]$ ($ar{y}=17$, $\text{SST}=49+9+4+64=126$). Model A memprediksi $\hat{y} = [9{,}5; 14{,}5; 19{,}5; 24{,}5]$, memberi residual $[+0{,}5; -0{,}5; -0{,}5; +0{,}5]$, $\text{SSE} = 4(0{,}25) = 1{,}0$, $\text{RMSE} = \sqrt{1/4} = 0{,}5$, dan $R^2 = 1 - 1/126 \approx 0{,}9921$. Latihan: Jika Model B memprediksi $\hat{y} = [11, 14, 18, 25]$ pada data yang sama ($y=[10,14,19,25]$, $\text{SST}=126$), hitung residual, RMSE, dan $R^2$ Model B. Kunci jawaban: Residual $[-1, 0, +1, 0]$; $\text{SSE}=2$; $\text{RMSE} = \sqrt{2/4} \approx 0{,}707$; $R^2 = 1 - 2/126 \approx 0{,}9841$.</p>
  <h4>Batas Cakupan</h4><p>Metrik tunggal seperti $R^2$ tinggi tidak menjamin ketiadaan bias pola lengkung pada residual.</p>
  <h4>Keterkaitan</h4><p>Menjadi ukuran kuantitatif untuk membandingkan model pada Subbab 13C dan iterasi Bab 17. Rujukan: Giordano, Fox, & Horton (2014), Bab 4.2–4.3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $R^2$ tinggi sebagai satu-satunya bukti validitas model tanpa memeriksa plot residual atau satuan RMSE terhadap toleransi aplikasi.</p>
  </details>

  <details>
  <summary><h3>C. Analisis pola plot residual untuk mendeteksi bias struktural</h3></summary>
  <p><strong>Catatan:</strong> Pembacaan pola tanda dan tren pada barisan residual $e_i$ guna mengetahui apakah bentuk fungsi model sudah tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis kekurangan struktural model (seperti suku kuadratik yang hilang atau periode keliru) dari pola tanda dan besaran residual.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri model valid: residual tersebar acak di atas dan bawah nol tanpa pola</li>
    <li>Pola tanda $+, -, +$ atau $-, +, -$ sebagai indikator kelengkungan yang belum termodelkan</li>
    <li>Pola melebar (heteroskedastisitas) sebagai tanda galat proporsional</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Plot residual memetakan $e_i = y_i - \hat{y}_i$ terhadap peubah bebas $t_i$ atau nilai prediksi $\hat{y}_i$. Jika model mekanistik sudah menangkap struktur utama fenomena, residual hanya mencerminkan derau acak dengan perubahan tanda yang sering dan tanpa tren lengkung.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji diagnostik sederhana: (1) Hitung jumlah pergantian tanda berurutan pada $e_i$; (2) Periksa apakah tanda berkelompok panjang (misalnya $++++----++++$); (3) Periksa apakah $|e_i|$ membesar seiring membesarnya $\hat{y}_i$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah model linear memprediksi posisi jatuh benda menghasilkan barisan residual pada $t = 1, 2, 3, 4, 5$ detik sebesar $[+3{,}2; -1{,}5; -3{,}8; -1{,}4; +3{,}5]$. Walaupun $\bar{e}=0$, pola tanda $+, -, -, -, +$ membentuk lengkungan parabola jelas, menandakan model kehilangan suku kuadratik $\frac{1}{2}gt^2$. Latihan: Jika residual model pertumbuhan populasi terhadap waktu bertanda $-, -, -, +, +, +, -, -, -$ secara berurutan pada 9 titik pengamatan, apakah model tersebut sudah menangkap bentuk kurva dengan baik? Jelaskan perbaikan yang diperlukan. Kunci jawaban: Belum; pengelompokan tanda yang panjang menunjukkan bias struktural sistematis (model mungkin terlalu kaku atau keliru bentuk fungsi pertumbuhannya, misal memakai linear untuk data kurva-S).</p>
  <h4>Batas Cakupan</h4><p>Diagnosis visual atau pola tanda membutuhkan minimal $6\text{–}8$ titik pengamatan yang berurutan.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metrik galat Subbab 13B dengan keputusan revisi persamaan pada Bab 17A. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Berhenti pada nilai $\bar{e} \approx 0$ tanpa melihat bahwa residual positif dan negatif terkumpul pada selang waktu yang berbeda.</p>
  </details>

  <details>
  <summary><h3>D. Penaksiran turunan numerik pada data berderau menggunakan selisih terpusat</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan laju perubahan dari data tabel dan pencegahan amplifikasi derau saat langkah $\Delta t$ terlalu kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir turunan pertama dan kedua dari data diskret menggunakan selisih terpusat serta memahami risiko penguatan derau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus selisih terpusat orde dua: $f'(t_i) \approx \frac{f(t_{i+1}) - f(t_{i-1})}{2h}$</li>
    <li>Rumus turunan kedua diskret: $f''(t_i) \approx \frac{f(t_{i+1}) - 2f(t_i) + f(t_{i-1})}{h^2}$</li>
    <li>Amplifikasi galat pengukuran $\epsilon / h$ ketika $h$ diperkecil pada data berderau</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk data pada jarak waktu seragam $h$, hampiran selisih terpusat memiliki galat pemotongan $O(h^2)$, lebih akurat daripada selisih maju $O(h)$. Namun, jika data mengandung galat ukur $\pm \epsilon$, pembagian oleh $2h$ (atau $h^2$ pada turunan kedua) memperbesar derau menjadi $\sim \epsilon/h$ (atau $\sim \epsilon/h^2$).</p>
  <h4>Rumus &amp; prosedur</h4><p>$f'(t_i) \approx \frac{y_{i+1} - y_{i-1}}{2h}$; $f''(t_i) \approx \frac{y_{i+1} - 2y_i + y_{i-1}}{h^2}$. Jika derau ukur sebesar $\epsilon$, batas atas galat derau pada $f'$ adalah $\epsilon/h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Posisi kendaraan tercatat tiap $h = 2\text{ s}$: $s(0)=0$, $s(2)=12$, $s(4)=32$, $s(6)=60$ m. Kecepatan pada $t=2$ ditaksir $s'(2) \approx (32-0)/(2\cdot 2) = 8\text{ m/s}$, dan percepatan pada $t=2$ adalah $s''(2) \approx (32 - 2(12) + 0)/2^2 = 8/4 = 2\text{ m/s}^2$. Jika terdapat galat sensor $\epsilon = \pm 0{,}2\text{ m}$ dan $h$ diperkecil menjadi $0{,}1\text{ s}$, galat kecepatan bisa mencapai $0{,}2/0{,}1 = \pm 2\text{ m/s}$! Latihan: Diketahui suhu pada $t = 10, 15, 20$ menit ($h=5$) adalah $72{,}0^\circ\text{C}$, $64{,}5^\circ\text{C}$, dan $58{,}0^\circ\text{C}$. Taksir $T'(15)$ dan $T''(15)$. Kunci jawaban: $T'(15) \approx (58{,}0 - 72{,}0)/10 = -1{,}4^\circ\text{C/menit}$; $T''(15) \approx (58{,}0 - 2(64{,}5) + 72{,}0)/25 = 1{,}0/25 = +0{,}04^\circ\text{C/menit}^2$.</p>
  <h4>Batas Cakupan</h4><p>Jika data berjarak tidak seragam, koefisien selisih harus diturunkan dari interpolasi Lagrange tiga titik.</p>
  <h4>Keterkaitan</h4><p>Memperluas Subbab 3B dan menjadi prasyarat bagi metode beda hingga Bab 14. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 3.1); Jerison (2010), MIT OCW 18.01SC.</p>
  <h4>Kesalahan umum</h4><p>Mendiferensialkan data mentah yang rapat dan berderau tanpa penghalusan terlebih dahulu, sehingga kurva turunan berosilasi liar.</p>
  </details>

  <details>
  <summary><h3>E. Aturan trapesium dan Simpson untuk mengintegrasikan data diskret</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan total akumulasi dari tabel pengukuran laju tanpa memiliki rumus fungsi tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan data laju diskret menggunakan aturan trapesium komposit dan aturan Simpson $1/3$ serta menentukan syarat jumlah subselangnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan trapesium komposit untuk sebarang $n$ subselang</li>
    <li>Aturan Simpson $1/3$ untuk $n$ genap dan jarak $h$ seragam</li>
    <li>Mengapa integrasi numerik meredam derau (berkebalikan dengan diferensiasi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Aturan trapesium menghampiri fungsi pada tiap subselang $[t_{i-1}, t_i]$ dengan garis lurus, sedangkan aturan Simpson menghampiri setiap pasang subselang dengan parabola. Untuk jarak seragam $h = (b-a)/n$, aturan trapesium memiliki galat $O(h^2)$ dan Simpson $O(h^4)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Trapesium ($h$ seragam): $T_n = \frac{h}{2}\left[y_0 + 2(y_1 + y_2 + \dots + y_{n-1}) + y_n\right]$. Simpson ($n$ genap): $S_n = \frac{h}{3}\left[y_0 + 4y_1 + 2y_2 + 4y_3 + \dots + 4y_{n-1} + y_n\right]$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Debit sungai $Q(t)$ ($	ext{m}^3/\text{s}$) diukur setiap $h = 2\text{ jam} = 7.200\text{ s}$ pada $t=0,2,4,6,8$ jam ($n=4$): $[10, 18, 24, 16, 12]$. Dengan trapesium: $T_4 = \frac{2}{2}[10 + 2(18+24+16) + 12]\cdot 3.600 = 138 \times 3.600 = 496.800\text{ m}^3$. Dengan Simpson ($n=4$ genap): $S_4 = \frac{2}{3}[10 + 4(18) + 2(24) + 4(16) + 12]\cdot 3.600 = \frac{2}{3}(206)\cdot 3.600 = 494.400\text{ m}^3$. Latihan: Kecepatan mobil $v(t)$ (m/s) pada $t=0, 5, 10$ detik ($h=5$) adalah $0, 12, 18$ m/s. Hitung jarak tempuh pada $[0, 10]$ dengan aturan trapesium dan Simpson ($n=2$). Kunci jawaban: Trapesium: $\frac{5}{2}[0 + 2(12) + 18] = 105\text{ m}$; Simpson: $\frac{5}{3}[0 + 4(12) + 18] = 110\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Aturan Simpson standar mewajibkan jumlah subselang $n$ genap dan lebar langkah $h$ seragam; jika $h$ tidak seragam, gunakan trapesium per segmen.</p>
  <h4>Keterkaitan</h4><p>Menyediakan alat hitung akumulasi empiris untuk validasi model energi pada Bab 18. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 3.6); Jerison (2010), MIT OCW 18.01SC (Unit 3 Part C).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan koefisien bobot $1, 4, 2, 4, \dots$ milik aturan Simpson pada jumlah subselang $n$ ganjil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pemilihan Bentuk Model: Diskret, Kontinu, atau Numerik</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada keputusan pemodelan antara persamaan beda diskret, model kalkulus kontinu, dan skema numerik Euler eksplisit; analisis kestabilan metode Runge-Kutta lanjut dibahas di metode numerik.</p>
<p><strong>Catatan:</strong> Tidak semua masalah dapat atau perlu diselesaikan dengan rumus kalkulus tertutup; pemodel harus tahu kapan beralih ke bentuk diskret atau metode numerik.</p>

  <details>
  <summary><h3>A. Kapan gejala dimodelkan secara diskret versus kontinu</h3></summary>
  <p><strong>Catatan:</strong> Penilaian struktur waktu, ukuran populasi, dan mekanisme pembaruan untuk memilih model diskret atau kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah suatu fenomena lebih tepat dimodelkan dengan persamaan beda diskret $y_{n+1} = f(y_n)$ atau persamaan diferensial kontinu $dy/dt = g(y)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gejala bertahap periodik (siklus panen tahunan, bunga bulanan, angsuran)</li>
    <li>Gejala serempak dan berkelanjutan (aliran fluida, peluruhan, pendinginan)</li>
    <li>Efek jumlah satuan kecil (diskret) versus jumlah sangat besar (hampiran kontinu)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Model diskret memperbarui keadaan pada titik waktu terpisah $t_0, t_1, t_2, \dots$ menggunakan persamaan beda (*difference equation*), cocok untuk proses dengan periode pembaruan tetap atau jumlah individu sangat kecil. Model kontinu memakai turunan $dy/dt$ ketika proses berlangsung terus-menerus atau melibatkan ukuran populasi besar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemetaan dasar: pembaruan periodik $\Delta y_n = y_{n+1} - y_n = r y_n \Rightarrow y_n = y_0(1+r)^n$ (diskret), sedangkan pembaruan seketika $dy/dt = r_{\text{kont}} y \Rightarrow y(t) = y_0 e^{r_{\text{kont}} t}$ (kontinu).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Bunga tabungan yang dihitung tepat setiap akhir bulan sebesar $0{,}5\%$ wajib dimodelkan secara diskret $B_{n+1} = 1{,}005 B_n$ jika penarikan antar-bulan tidak diberi bunga harian; sebaliknya, pendinginan air radiator berlangsung setiap saat sehingga dimodelkan kontinu dengan $dT/dt = -k(T-T_s)$. Latihan: Spesies serangga bertelur serentak hanya sekali setahun setiap musim semi lalu induknya mati. Apakah model diskret atau kontinu yang lebih tepat? Jelaskan. Kunci jawaban: Model diskret ($P_{n+1} = f(P_n)$ per generasi tahunan), karena reproduksi terjadi dalam pulsa terpisah tahunan, bukan terus-menerus sepanjang tahun.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model stokastik diskret seperti rantai Markov.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemetaan keputusan di Subbab 14E dan pencegahan kesalahan kategori di Bab 16. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1 & Bab 11); Meerschaert (2013), Bab 4–5.</p>
  <h4>Kesalahan umum</h4><p>Memakai model kontinu pada sistem dengan jeda generasi tahunan yang berpotensi memunculkan osilasi atau kekacauan diskret pada laju pertumbuhan besar.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan beda hingga dengan turunan pada langkah waktu kecil</h3></summary>
  <p><strong>Catatan:</strong> Penurunan persamaan beda dari persamaan diferensial dan konvergensi solusi diskret ke solusi kontinu saat $\Delta t \to 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjembatani model diskret dan kontinu dengan mengonversi laju perubahan per langkah $\Delta t$ menjadi turunan saat $\Delta t \to 0$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengubahan $dy/dt = f(t,y)$ menjadi $\frac{y_{n+1}-y_n}{\Delta t} \approx f(t_n, y_n)$</li>
    <li>Konvergensi $(1 + r\Delta t)^{t/\Delta t} \to e^{rt}$ saat $\Delta t \to 0$</li>
    <li>Interpretasi fisik perbedaan hasil antara langkah waktu besar dan kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dari definisi turunan $dy/dt = \lim_{\Delta t \to 0} \frac{y(t+\Delta t) - y(t)}{\Delta t}$, setiap model kontinu dapat dihampiri sebagai model beda hingga dengan langkah waktu $\Delta t$ kecil, dan sebaliknya model diskret dengan perubahan kecil per langkah mendekati model kontinu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika pertumbuhan per sub-periode $\Delta t$ adalah $r\Delta t$, maka pada waktu $t = n\Delta t$ berlaku $y_n = y_0(1 + r\Delta t)^{t/\Delta t}$, yang memenuhi $\lim_{\Delta t\to 0} y_0(1+r\Delta t)^{t/\Delta t} = y_0 e^{rt}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $y_0=1.000$ dan laju nominal $r = 12\%/\text{tahun}$ selama $t=1$ tahun: pembaruan tahunan ($\Delta t=1$) memberi $1.000(1{,}12)=1.120$; bulanan ($\Delta t=1/12$) memberi $1.000(1{,}01)^{12} \approx 1.126{,}83$; harian ($\Delta t=1/365$) memberi $1.127{,}47$; dan kontinu ($\Delta t\to 0$) memberi $1.000 e^{0{,}12} \approx 1.127{,}50$. Latihan: Tuliskan persamaan beda hingga untuk model pendinginan $dT/dt = -0{,}05(T - 20)$ dengan langkah waktu $\Delta t = 2$ menit. Kunci jawaban: $(T_{n+1} - T_n)/2 = -0{,}05(T_n - 20) \Rightarrow T_{n+1} = T_n - 0{,}1(T_n - 20) = 0{,}9T_n + 2$.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas diskretisasi beda maju sederhana untuk persamaan orde satu.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan teoretis langsung bagi metode Euler pada Subbab 14C. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.1–4.2).</p>
  <h4>Kesalahan umum</h4><p>Memperlakukan selisih diskret $y_{n+1} - y_n$ sama dengan turunan $dy/dt$ ketika $\Delta t \ne 1$ (lupa membagi atau mengalikan dengan $\Delta t$).</p>
  </details>

  <details>
  <summary><h3>C. Metode Euler eksplisit untuk model laju tanpa solusi analitik</h3></summary>
  <p><strong>Catatan:</strong> Implementasi langkah demi langkah metode Euler $y_{n+1} = y_n + h f(t_n, y_n)$ untuk menyimulasikan model tak-linear atau masukan berbasis data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan iterasi metode Euler untuk persamaan diferensial orde satu yang tidak memiliki solusi tertutup atau memiliki laju masukan berbentuk tabel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus iterasi $t_{n+1} = t_n + h$ dan $y_{n+1} = y_n + h f(t_n, y_n)$</li>
    <li>Penyusunan tabel perhitungan berkolom ($n, t_n, y_n, f(t_n,y_n), h f, y_{n+1}$)</li>
    <li>Penerapan pada proyektil berhambat kuadratik $-bv^2$ atau tangki Torricelli</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Metode Euler eksplisit menghampiri solusi masalah nilai awal $dy/dt = f(t,y), y(t_0)=y_0$ dengan bergerak sepanjang garis singgung di setiap titik berjarak langkah $h$: $y_{n+1} = y_n + h\,f(t_n, y_n)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk $n = 0, 1, 2, \dots$: hitung kemiringan $m_n = f(t_n, y_n)$, perbarui $y_{n+1} = y_n + h\,m_n$, dan $t_{n+1} = t_n + h$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Suhu pelat mengikuti model radiasi tak-linear $dT/dt = -10^{-8}(T^4 - 300^4)$ dengan $T(0) = 500\text{ K}$ dan $h = 10\text{ s}$. Pada $n=0$: $f(0, 500) = -10^{-8}(6{,}25\times 10^{10} - 0{,}81\times 10^{10}) = -544\text{ K/s}$? Cek skala: $10^{-8}\times 5{,}44\times 10^{10} = 544$ terlalu cepat, gunakan $k = 10^{-11}$ agar realistis: $f(0,500) = -0{,}544\text{ K/s}$, sehingga $T_1 = 500 + 10(-0{,}544) = 494{,}56\text{ K}$. Pada $n=1$ ($t=10\text{ s}$): $f(10, 494{,}56) = -10^{-11}(494{,}56^4 - 300^4) \approx -0{,}517\text{ K/s}$, maka $T_2 = 494{,}56 - 5{,}17 = 489{,}39\text{ K}$. Latihan: Terapkan 2 langkah metode Euler dengan $h = 0{,}5$ untuk PDB $dy/dt = t + 0{,}2y$ dengan $y(0) = 2$ guna menaksir $y(1)$. Kunci jawaban: Langkah 1 ($t_0=0, y_0=2$): $m_0 = 0 + 0{,}4 = 0{,}4 \Rightarrow y_1 = 2 + 0{,}5(0{,}4) = 2{,}20$. Langkah 2 ($t_1=0{,}5, y_1=2{,}20$): $m_1 = 0{,}5 + 0{,}2(2{,}20) = 0{,}94 \Rightarrow y_2 = 2{,}20 + 0{,}5(0{,}94) = 2{,}67$.</p>
  <h4>Batas Cakupan</h4><p>Metode Euler adalah orde satu ($O(h)$); untuk akurasi tinggi pada simulasi panjang diperlukan metode orde lebih tinggi (seperti RK4) yang dirujuk pada analisis numerik.</p>
  <h4>Keterkaitan</h4><p>Menyediakan jalur penyelesaian tahap 4 siklus pemodelan ketika integral analitik buntu. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.1); Giordano, Fox, & Horton (2014), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan $t_{n+1}$ atau $y_{n+1}$ saat menghitung kemiringan $f(t_n, y_n)$ di metode Euler eksplisit, atau memilih $h$ terlalu besar.</p>
  </details>

  <details>
  <summary><h3>D. Efek ukuran langkah terhadap kestabilan dan galat numerik</h3></summary>
  <p><strong>Catatan:</strong> Pengujian konvergensi dengan memperkecil $h$ serta pengenalan batas kestabilan agar solusi numerik tidak berosilasi palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji ketepatan hasil Euler melalui pembandingan $h$ dan $h/2$, serta menentukan batas ukuran langkah $h$ agar skema tetap stabil.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Galat pemotongan global metode Euler berbanding lurus dengan $h$</li>
    <li>Uji konvergensi praktis: membandingkan $y(T; h)$ dan $y(T; h/2)$</li>
    <li>Batas kestabilan $0 < hk < 2$ pada peluruhan $dy/dt = -ky$ (dan $hk < 1$ agar monoton)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pada metode Euler, memperkecil ukuran langkah menjadi $h/2$ kira-kira membagi dua galat global pada waktu akhir $T$. Selain akurasi, terdapat syarat kestabilan: untuk PDB uji $dy/dt = -ky$ ($k>0$), iterasi $y_{n+1} = (1 - hk)y_n$ hanya stabil jika $|1 - hk| < 1$ (yakni $h < 2/k$), dan hanya bebas osilasi jika $h < 1/k$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat kestabilan peluruhan: $h < \frac{2}{k}$ (stabil) dan $h \le \frac{1}{k}$ (monoton tanpa osilasi tanda palsu). Uji praktis: ulangi simulasi dengan $h_{\text{baru}} = h/2$ hingga $|y(T; h_{\text{baru}}) - y(T; h)|$ berada di bawah toleransi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Untuk $dy/dt = -2y$ dengan $y(0) = 10$ ($k=2$), batas bebas osilasi adalah $h \le 1/2 = 0{,}5$ dan batas kestabilan mutlak adalah $h < 2/2 = 1{,}0$. Jika dipilih $h = 1{,}2$, maka $1 - hk = -1{,}4$, sehingga $y_n$ menjadi $10, -14, +19{,}6, -27{,}44$ (meledak dan berosilasi palsu!). Dengan $h = 0{,}2$, $y_1 = 6$, $y_2 = 3{,}6$, $y_5 = 10(0{,}6)^5 \approx 0{,}778$ (mendekati eksak $10e^{-2} \approx 1{,}353$, dan membaik dengan $h=0{,}05$ menjadi $10(0{,}9)^{20} \approx 1{,}216$). Latihan: Diketahui model $dT/dt = -0{,}25(T - 25)$. Tentukan ukuran langkah maksimum $h$ pada metode Euler agar tidak terjadi osilasi palsu maupun ledakan numerik. Kunci jawaban: Bebas osilasi: $h \le 1/0{,}25 = 4$; batas kestabilan: $h < 2/0{,}25 = 8$.</p>
  <h4>Batas Cakupan</h4><p>Analisis kestabilan penuh untuk sistem kaku (*stiff*) memerlukan metode implisit yang dibahas pada komputasi numerik.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pentingnya skala waktu karakteristik $\tau_c = 1/k$ (Subbab 2D) sebagai penentu ukuran langkah $h \ll \tau_c$. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Menerima keluaran simulasi Euler berosilasi sebagai perilaku nyata sistem padahal osilasi muncul murni karena $h > 1/k$.</p>
  </details>

  <details>
  <summary><h3>E. Peta keputusan pemilihan metode analitik, aproksimasi, atau numerik</h3></summary>
  <p><strong>Catatan:</strong> Kerangka kerja terstruktur untuk memilih strategi penyelesaian model yang paling efisien dan aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih secara tepat antara solusi analitik tertutup, aproksimasi deret/linear, dan simulasi numerik berdasarkan struktur persamaan model.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapan solusi analitik wajib diutamakan (transparansi ketergantungan parameter)</li>
    <li>Kapan aproksimasi lokal memadai (simpangan kecil, taksiran cepat)</li>
    <li>Kapan simulasi numerik menjadi pilihan terbaik (suku tak-linear, data tabel, fungsi penggal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Peta keputusan penyelesaian memprioritaskan metode yang mempertahankan wawasan analitik sambil menjamin ketelitian: (1) solusi analitik tertutup jika tersedia dan ringkas; (2) aproksimasi Taylor/linearisasi bila peubah bergerak di sekitar titik acuan dengan galat terukur; (3) metode numerik jika persamaan tak-terintegralkan atau masukan berbentuk data diskret.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan 3-tingkat: Cek keterpisahan/kelinearan $\xrightarrow{\text{ya}}$ Solusi Analitik; $\xrightarrow{\text{tidak}}$ Cek simpangan kecil $\xrightarrow{\text{ya}}$ Aproksimasi Taylor + batas galat; $\xrightarrow{\text{tidak}}$ Skema Numerik (Euler / Trapesium / Newton) dengan uji konvergensi $h \to h/2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Memodelkan suhu tangki dengan pemanas berjadwal penggal dan suhu luar dari tabel jam-jaman tidak memiliki integral tertutup praktis, sehingga jalur terbaik adalah metode Euler/numerik dengan $h=0{,}1\text{ jam}$ dan integrasi trapesium untuk total energi; sebaliknya, model pendinginan sederhana $dT/dt = -k(T-T_s)$ diselesaikan analitik agar konstanta waktu $1/k$ langsung terbaca. Latihan: Tentukan pilihan metode terbaik untuk masing-masing kasus: (a) Menentukan waktu paruh peluruhan isotop $dN/dt = -kN$; (b) Menghitung total energi dari tabel daya terukur tiap 15 menit; (c) Menyelesaikan lintasan peluru dengan hambatan kuadratik $-bv^2$. Kunci jawaban: (a) Analitik; (b) Integrasi numerik (Trapesium/Simpson); (c) Simulasi numerik (Euler/RK).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemecahan simbolik berbantuan sistem aljabar komputer (CAS) secara khusus.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan perangkat penyelesaian sebelum masuk ke analisis sensitivitas Bab 15 dan studi kasus Bab 18. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1–5); Strang & Herman (2016), Vol. 2.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan simulasi numerik untuk persamaan sederhana yang punya solusi analitik eksak, atau sebaliknya membuang waktu mencari solusi tertutup untuk persamaan transenden tak-elementer.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Analisis Sensitivitas dan Ketahanan (Robustness) Model</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada analisis sensitivitas lokal berbasis turunan dan diferensial pada model deterministik; analisis sensitivitas global Monte Carlo dibahas di pemodelan stokastik.</p>
<p><strong>Catatan:</strong> Sebuah model baru layak dipakai mengambil keputusan apabila pemodel mengetahui seberapa besar hasil berubah ketika parameter atau asumsi bergeser.</p>

  <details>
  <summary><h3>A. Definisi sensitivitas absolut dan sensitivitas relatif (elastisitas parameter)</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran kepekaan keluaran model $Y$ terhadap perubahan satu parameter $\theta$ menggunakan turunan parsial dan bentuk tak-berdimensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas absolut $\partial Y/\partial \theta$ dan sensitivitas relatif (elastisitas) $S(Y, \theta)$ untuk membandingkan pengaruh parameter bersatuan berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sensitivitas absolut $\partial Y / \partial \theta$ dan ketergantungannya pada satuan</li>
    <li>Sensitivitas relatif tak-berdimensi $S(Y, \theta) = \frac{\partial Y}{\partial \theta} \cdot \frac{\theta}{Y}$</li>
    <li>Tafsiran praktis: perubahan $1\%$ pada $\theta$ mengubah $Y$ sebesar $S\%$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas absolut keluaran $Y$ terhadap parameter $\theta$ adalah $\partial Y / \partial \theta$. Karena parameter memiliki satuan berbeda (misalnya rupiah vs detik), perbandingan adil menggunakan sensitivitas relatif (elastisitas): $S(Y, \theta) = \frac{\theta}{Y}\frac{\partial Y}{\partial \theta}$, yang tidak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>$\frac{\Delta Y}{Y} \approx S(Y, \theta)\frac{\Delta \theta}{\theta}$, dengan $S(Y, \theta) = \frac{\partial Y}{\partial \theta}\frac{\theta}{Y}$. Untuk model berbentuk pangkat $Y = c\,\theta_1^a \theta_2^b$, berlaku langsung $S(Y, \theta_1) = a$ dan $S(Y, \theta_2) = b$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada jarak jangkauan proyektil ideal $R = v_0^2 \sin(2\theta)/g$, sensitivitas relatif terhadap $v_0$ adalah $S(R, v_0) = \frac{v_0}{R}\frac{2v_0\sin(2\theta)}{g} = 2$, sedangkan terhadap $g$ adalah $S(R, g) = -1$. Artinya kesalahan $3\%$ dalam mengukur kecepatan awal $v_0$ menyebabkan galat jangkauan $2(3\%) = 6\%$. Latihan: Pada model biaya rata-rata minimum kaleng (Subbab 10A) $C^* = a + 2\sqrt{Fb}$ dengan $a=40$, $F=10.000$, dan $b=0{,}1$ ($2\sqrt{Fb} = 63{,}25$, $C^*=103{,}25$), hitung sensitivitas relatif $S(C^*, F)$. Kunci jawaban: $\partial C^*/\partial F = \sqrt{b/F}$; maka $S(C^*, F) = \frac{\sqrt{Fb}}{a + 2\sqrt{Fb}} = \frac{31{,}625}{103{,}25} \approx 0{,}306$ (kenaikan biaya tetap $10\%$ hanya menaikkan biaya rata-rata minimum sebesar $3{,}06\%$).</p>
  <h4>Batas Cakupan</h4><p>Merupakan analisis lokal yang akurat untuk perubahan parameter kecil (umumnya $\le 10\%\text{–}15\%$).</p>
  <h4>Keterkaitan</h4><p>Menggeneralisasi elastisitas permintaan Subbab 10B dan rasio sensitivitas laju Subbab 7E ke seluruh parameter model. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1.3 & Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan nilai sensitivitas absolut $\partial Y/\partial \theta_1$ dan $\partial Y/\partial \theta_2$ secara langsung padahal satuan $\theta_1$ dan $\theta_2$ berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Perambatan ketidakpastian pengukuran ke keluaran model menggunakan diferensial</h3></summary>
  <p><strong>Catatan:</strong> Penaksiran batas maksimum ketidakpastian keluaran $\Delta Y$ akibat toleransi ukur pada satu atau beberapa masukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menaksir ketidakpastian maksimum $\Delta Y$ dari toleransi pengukuran $\Delta x_i$ menggunakan diferensial total.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Diferensial total $dY = \sum \frac{\partial Y}{\partial x_i} dx_i$</li>
    <li>Penjumlahan nilai mutlak $|\Delta Y| \le \sum |\partial Y/\partial x_i|\,\Delta x_i$ untuk batas terburuk</li>
    <li>Gabungan kuadrat akar (*RSS*) untuk galat acak saling bebas</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jika suatu keluaran $Y = f(x_1, \dots, x_k)$ bergantung pada pengukuran $x_i \pm \Delta x_i$, diferensial total menaksir simpangan keluaran sebagai $\Delta Y \approx \sum_{i=1}^k \frac{\partial f}{\partial x_i}\Delta x_i$. Batas atas terburuk (*worst-case*) menjumlahkan kontribusi mutlak semua suku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Batas maksimum: $\Delta Y_{\text{maks}} \approx \sum_{i=1}^k \left|\frac{\partial f}{\partial x_i}\right| \Delta x_i$. Untuk ketidakpastian acak independen: $\Delta Y_{\text{RSS}} \approx \sqrt{\sum_{i=1}^k \left(\frac{\partial f}{\partial x_i}\Delta x_i\right)^2}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Volume silinder $V = \pi r^2 h$ diukur dengan $r = 10{,}0 \pm 0{,}1\text{ cm}$ dan $h = 20{,}0 \pm 0{,}2\text{ cm}$ ($V = 2.000\pi \approx 6.283{,}2\text{ cm}^3$). Turunan parsial: $\partial V/\partial r = 2\pi r h = 400\pi$, $\partial V/\partial h = \pi r^2 = 100\pi$. Maka $\Delta V_{\text{maks}} \approx 400\pi(0{,}1) + 100\pi(0{,}2) = 60\pi \approx 188{,}5\text{ cm}^3$ ($\pm 3{,}0\%$). Latihan: Daya listrik dihitung dari $P = I^2 R$ dengan $I = 5{,}0 \pm 0{,}1\text{ A}$ dan $R = 12{,}0 \pm 0{,}3\,\Omega$. Hitung daya nominal dan batas atas ketidakpastian $\Delta P_{\text{maks}}$ menggunakan diferensial. Kunci jawaban: $P = 25(12) = 300\text{ W}$; $\partial P/\partial I = 2IR = 120$, $\partial P/\partial R = I^2 = 25$; $\Delta P_{\text{maks}} \approx 120(0{,}1) + 25(0{,}3) = 12 + 7{,}5 = 19{,}5\text{ W}$ ($\pm 6{,}5\%$).</p>
  <h4>Batas Cakupan</h4><p>Hanya sahih apabila simpangan relatif $\Delta x_i/x_i$ cukup kecil sehingga suku orde kedua dapat diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menerapkan aproksimasi linear Subbab 3C pada kasus banyak masukan. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Mengurangkan kontribusi suku bertanda negatif saat menghitung batas atas terburuk $\Delta Y_{\text{maks}}$, alih-alih mengambil nilai mutlak tiap turunan parsial.</p>
  </details>

  <details>
  <summary><h3>C. Identifikasi parameter paling berpengaruh dalam model multi-parameter</h3></summary>
  <p><strong>Catatan:</strong> Pemeringkatan parameter berdasarkan elastisitas $|S(Y, \theta_j)|$ atau kontribusi terhadap ketidakpastian keluaran untuk memprioritaskan pengumpulan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun peringkat sensitivitas parameter pada model multi-parameter serta menentukan parameter mana yang harus diukur paling presisi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan vektor sensitivitas relatif untuk semua parameter</li>
    <li>Pemeringkatan nilai mutlak $|S(Y, \theta_j)|$ (diagram tornado konseptual)</li>
    <li>Alokasi anggaran pengukuran dan penyederhanaan parameter tak-sensitif</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeringkatan sensitivitas mengurutkan seluruh parameter $\theta_1, \dots, \theta_m$ menurut besarnya $|S(Y, \theta_j)|$ atau kontribusi persentase $|S(Y, \theta_j)|\cdot (\Delta\theta_j/\theta_j)$. Parameter dengan skor tertinggi menjadi prioritas kalibrasi, sedangkan parameter berelastisitas sangat kecil dapat ditetapkan konstan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kontribusi relatif parameter $j$ terhadap variasi total: $C_j = \left|S(Y, \theta_j) \frac{\Delta\theta_j}{\theta_j}\right|$. Urutkan $C_1 \ge C_2 \ge \dots \ge C_m$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model waktu tempuh pipa dan darat atau daya turbin angin $P = \frac{1}{2}\rho A v^3 C_p$, elastisitasnya adalah $S(P,\rho)=1$, $S(P, A)=1$, $S(P, C_p)=1$, dan $S(P, v)=3$. Jika kecepatan angin memiliki ketidakpastian $\pm 5\%$ sedangkan massa jenis udara $\rho$ $\pm 2\%$, maka kontribusi $v$ terhadap galat $P$ adalah $3(5\%) = 15\%$, jauh mendominasi kontribusi $\rho$ sebesar $1(2\%) = 2\%$. Maka investasi anemometer presisi jauh lebih efektif daripada sensor tekanan udara. Latihan: Pada model jumlah ikan $N = \frac{rK}{4h}$ yang dipanen dengan parameter nominal dan toleransi sama $\pm 4\%$ untuk $r, K, h$, apakah peningkatan presisi pengukuran salah satu parameter lebih menguntungkan? Jelaskan. Kunci jawaban: Karena $S(N,r)=1$, $S(N,K)=1$, dan $S(N,h)=-1$, ketiga parameter memiliki pengaruh relatif identik ($\pm 4\%$ masing-masing); perbaikan presisi harus memprioritaskan parameter yang paling murah diperbaiki atau yang toleransi awalnya paling besar.</p>
  <h4>Batas Cakupan</h4><p>Sensitivitas lokal di satu titik acuan dapat berubah urutannya bila sistem bergeser ke rezim operasi lain.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Subbab 15A–15B dan membantu penentuan prioritas revisi pada Bab 17. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1.3 & Bab 2.2).</p>
  <h4>Kesalahan umum</h4><p>Menghabiskan biaya besar untuk mengukur parameter berelastisitas $0{,}05$ secara presisi sambil membiarkan parameter berelastisitas $2{,}5$ ditaksir kasar.</p>
  </details>

  <details>
  <summary><h3>D. Uji skenario ekstrem (worst-case dan best-case)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi perilaku model di luar wilayah linear lokal ketika parameter dapat bervariasi dalam rentang lebar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun skenario *worst-case* dan *best-case* secara tepat dengan memperhatikan arah tanda pengaruh setiap parameter pada fungsi tujuan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penentuan arah pergeseran parameter yang memperburuk atau memperbaiki objektif</li>
    <li>Mengapa uji skenario penuh diperlukan saat variasi parameter $> 15\%$</li>
    <li>Perhitungan rentang nilai keputusan di bawah dua skenario ekstrem</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Uji skenario ekstrem mengevaluasi model langsung pada ujung-ujung rentang masuk akal $[	heta_{j,\text{min}}, 	heta_{j,\text{maks}}]$ tanpa mengandalkan aproksimasi diferensial linear. Skenario *worst-case* memilih kombinasi ujung parameter yang paling merugikan tujuan, sedangkan *best-case* memilih kombinasi paling menguntungkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk fungsi tujuan $Y(\theta_1, \dots, \theta_m)$ yang ingin dimaksimumkan: jika $\partial Y/\partial \theta_j > 0$, *worst-case* memakai $\theta_{j,\text{min}}$ dan *best-case* memakai $\theta_{j,\text{maks}}$; jika $\partial Y/\partial \theta_j < 0$, arahnya dibalik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Sebuah proyek produksi memiliki proyeksi laba $\Pi = (p - c)q - F$, dengan $p \in [90, 110]$, biaya variabel $c \in [55, 65]$, permintaan $q \in [400, 600]$, dan biaya tetap $F \in [12.000, 15.000]$ (semua positif). Untuk skenario terburuk: pilih $p_{\text{min}}=90$, $c_{\text{maks}}=65$, $q_{\text{min}}=400$, dan $F_{\text{maks}}=15.000$, memberi $\Pi_{\text{worst}} = (90-65)(400) - 15.000 = -5.000$ (rugi). Untuk skenario terbaik: $(110-55)(600) - 12.000 = +21.000$. Latihan: Pada model waktu tinggal tangki $\tau = V / Q$, diketahui $V \in [950, 1.050]\text{ L}$ dan debit $Q \in [18, 22]\text{ L/menit}$. Hitung $\tau$ terpendek (*worst-case* untuk pencampuran) dan $\tau$ terpanjang. Kunci jawaban: $\tau_{\text{min}} = 950/22 \approx 43{,}18\text{ menit}$; $\tau_{\text{maks}} = 1.050/18 \approx 58{,}33\text{ menit}$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan parameter dapat bergerak bebas ke ujung masing-masing; jika parameter berkorelasi kuat, gabungan ekstrem simultan mungkin terlalu pesimistis.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diferensial lokal Subbab 15B dan menyiapkan rentang keputusan pada Subbab 15E. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan seluruh nilai maksimum $\theta_{\text{maks}}$ ke skenario *best-case* tanpa memperhatikan parameter biaya atau penyebut yang berdampak negatif.</p>
  </details>

  <details>
  <summary><h3>E. Perumusan rentang kepercayaan keputusan berdasarkan sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Penentuan apakah keputusan optimal tetap kokoh (tidak berubah tindakan) di seluruh rentang ketidakpastian parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menilai ketahanan (*robustness*) suatu keputusan berbasis model dengan menguji apakah ambang keputusan terbalik di dalam rentang sensitivitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan sensitivitas nilai keluaran versus sensitivitas keputusan</li>
    <li>Penentuan titik impas parameter tempat rekomendasi berbalik arah</li>
    <li>Strategi perancangan keputusan yang tahan terhadap ketidakpastian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sebuah keputusan disebut tahan (*robust*) apabila tindakan yang direkomendasikan tidak berubah meskipun parameter model bervariasi di dalam seluruh rentang ketidakpastiannya. Sebaliknya, jika pergeseran kecil parameter membalikkan pilihan terbaik, model membutuhkan kalibrasi lebih tajam sebelum diputuskan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cari nilai batas $\theta_{\text{kritis}}$ tempat dua opsi memberi hasil sama: $Y_{\text{opsi A}}(\theta_{\text{kritis}}) = Y_{\text{opsi B}}(\theta_{\text{kritis}})$. Hitung margin keamanan $|\theta_{\text{kritis}} - \theta_{\text{nominal}}| / \theta_{\text{nominal}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dua desain pompa dibandingkan: Pompa A (biaya awal Rp10 juta, biaya operasi $2.000\,t$ per jam) dan Pompa B (biaya awal Rp16 juta, biaya operasi $1.200\,t$ per jam). Titik impasnya $10.000.000 + 2.000t = 16.000.000 + 1.200t \Rightarrow t_{\text{kritis}} = 7.500\text{ jam}$. Jika estimasi jam operasi proyek adalah $10.000 \pm 1.500\text{ jam}$ ($8.500\text{–}11.500\text{ jam}$), maka di seluruh rentang tersebut $t > 7.500\text{ jam}$ sehingga pilihan Pompa B bersifat *robust*. Latihan: Dengan data pompa yang sama, bagaimana jika estimasi jam operasi adalah $7.200 \pm 1.000\text{ jam}$? Apakah keputusan masih *robust*? Kunci jawaban: Rentangnya $[6.200, 8.200]$ jam melintasi titik kritis $7.500$ jam (Pompa A menang di bawah $7.500$, Pompa B menang di atas $7.500$), sehingga keputusan tidak *robust*.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada analisis titik kritis satu parameter utama dalam satu waktu.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan analisis sensitivitas dengan komunikasi keputusan Bab 17E dan studi kasus akhir Bab 18E. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1.3).</p>
  <h4>Kesalahan umum</h4><p>Melaporkan satu angka tunggal sebagai keputusan mutlak ketika rentang ketidakpastian parameter sebenarnya melintasi titik pembalikan keputusan.</p>
  </details>

  <details>
  <summary><h3>F. Sensitivitas kondisi awal dan kestabilan lintasan solusi terhadap gangguan kecil</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran seberapa cepat perbedaan kecil pada syarat awal $y(0)$ membesar atau mengecil seiring berjalannya waktu $t$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas lintasan solusi $\partial y(t)/\partial y_0$ dan membedakan model stabil (gangguan menyusut) dari model tak-stabil (gangguan tumbuh).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Turunan solusi terhadap syarat awal $\partial y(t)/\partial y_0$</li>
    <li>Pada peluruhan $dy/dt=-ky$: gangguan menyusut sebagai $e^{-kt}$</li>
    <li>Pada pertumbuhan $dy/dt=+rt$: gangguan awal ikut membesar sebagai $e^{rt}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas kondisi awal $\Phi(t) = \frac{\partial y(t)}{\partial y_0}$ mengukur berapa besar simpangan pada waktu $t$ akibat kesalahan pengukuran syarat awal $\Delta y_0$ pada $t=0$: $\Delta y(t) \approx \Phi(t)\Delta y_0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model linear $dy/dt = a y + b$: $y(t) = y_0 e^{at} + \frac{b}{a}(e^{at}-1)$, sehingga $\frac{\partial y(t)}{\partial y_0} = e^{at}$. Jika $a < 0$, gangguan awal meluruh menuju nol; jika $a > 0$, gangguan awal tumbuh eksponensial.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada model pertumbuhan $dP/dt = 0{,}2P$ selama $t=10$ hari, kesalahan hitung awal $\Delta P_0 = 5$ sel membesar menjadi $\Delta P(10) = 5 e^{0{,}2(10)} = 5 e^2 \approx 36{,}95$ sel. Sebaliknya, pada model pendinginan $dT/dt = -0{,}2(T - 25)$, kesalahan pembacaan suhu awal $\Delta T_0 = 5^\circ\text{C}$ menyusut menjadi $5 e^{-2} \approx 0{,}68^\circ\text{C}$ pada $t=10$. Latihan: Pada model pencampuran tangki $dM/dt = 20 - 0{,}05M$, hitung simpangan massa di $t=40$ menit jika pengukuran massa awal $M(0)$ meleset $\pm 8\text{ kg}$. Kunci jawaban: $\Delta M(40) = 8 e^{-0{,}05(40)} = 8 e^{-2} \approx \pm 1{,}08\text{ kg}$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada model skalar orde satu; kestabilan sistem multidimensi dan fenomena chaos dibahas di Buku 37.</p>
  <h4>Keterkaitan</h4><p>Melengkapi analisis sensitivitas parameter Subbab 15A–15B dengan sensitivitas terhadap syarat awal. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 5–6); Strang & Herman (2016), Vol. 2 (Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Mengira kesalahan pengukuran syarat awal tetap konstan sepanjang simulasi atau selalu mengecil pada model pertumbuhan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Kesalahan Umum dalam Formulasi dan Validasi Model</h2></summary>

<p><strong>Batas bab:</strong> Bab ini mengulas lima kesalahan metodologis paling sering dalam pemodelan kalkulus sebagai daftar periksa audit sebelum iterasi atau publikasi.</p>
<p><strong>Catatan:</strong> Memahami pola kegagalan pemodelan mencegah keputusan yang menyesatkan meskipun perhitungan kalkulusnya tampak rapi.</p>

  <details>
  <summary><h3>A. Mengabaikan ketidakkonsistenan satuan dan dimensi</h3></summary>
  <p><strong>Catatan:</strong> Audit kesalahan pencampuran satuan waktu, sudut, dan skala dalam persamaan laju dan fungsi transenden.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi dan memperbaiki kesalahan pencampuran satuan (seperti menit vs jam, derajat vs radian, persen vs desimal) dalam model kalkulus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencampuran satuan waktu pada konstanta laju dan batas integral</li>
    <li>Penggunaan derajat pada rumus turunan $\sin x$ atau integral $\cos(\omega t)$</li>
    <li>Pemasukan persen (misal $5$) alih-alih desimal ($0{,}05$) ke dalam $e^{rt}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketidakkonsistenan satuan terjadi ketika peubah dan parameter dimasukkan ke rumus dalam satuan yang tidak sepadan, atau ketika rumus turunan trigonometrik yang hanya sah dalam radian dievaluasi memakai derajat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi wajib: $\theta_{\text{rad}} = \theta_{\text{deg}} \cdot \frac{\pi}{180}$; laju per menit ke per jam dikalikan $60$; persentase $p\%$ diubah menjadi $p/100$ sebelum masuk ke $e^{rt}$ atau $(1+r)^n$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Jika laju peluruhan $k = 0{,}02\text{ menit}^{-1}$ dan waktu diukur $t = 2\text{ jam}$, memasukkan $e^{-0{,}02(2)} = 0{,}961$ adalah salah fatal; seharusnya $t = 120\text{ menit}$ sehingga $e^{-0{,}02(120)} = e^{-2{,}4} \approx 0{,}0907$. Demikian pula, $\frac{d}{d\theta}\sin(\theta^\circ) = \frac{\pi}{180}\cos(\theta^\circ)$, bukan $\cos(\theta^\circ)$. Latihan: Seorang analis menghitung pertumbuhan $5\%$ dengan menulis $P(t) = 1.000 e^{5t}$ untuk $t=2$ tahun. Identifikasi kesalahan dan hitung nilai yang benar. Kunci jawaban: Persen $5\%$ harus ditulis $0{,}05$ (atau $r=\ln(1{,}05)\approx 0{,}04879$ jika tahunan diskret), bukan $5$; nilai yang benar $1.000 e^{0{,}05(2)} \approx 1.105{,}17$ (atau $1.000(1{,}05)^2 = 1.102{,}50$), bukan $1.000 e^{10} \approx 2{,}2\times 10^7$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang daftar satuan SI dasar dari Bab 2, melainkan fokus pada kesalahan implementasi dalam rumus.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali kendali mutu Bab 2 dan menjadi pemeriksaan pertama sebelum validasi data. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kalkulator dalam mode derajat (`DEG`) saat mengevaluasi model osilasi $\cos(\omega t)$ dengan $\omega = 2\pi/T$ dalam radian.</p>
  </details>

  <details>
  <summary><h3>B. Ekstrapolasi model lokal di luar domain data kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Risiko memprediksi jauh di luar rentang data tempat model linear, polinomial, atau eksponensial dikalibrasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan bahaya ekstrapolasi jauh di luar domain kalibrasi dan menentukan batas peringatan domain prediksi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kegagalan model linear saat sistem memasuki rezim jenuh atau patah</li>
    <li>Ledakan polinomial kalibrasi di luar selang data</li>
    <li>Pembedaan interpolasi (di dalam rentang data) versus ekstrapolasi (di luar rentang)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ekstrapolasi adalah penggunaan model untuk memprediksi nilai peubah bebas di luar rentang data kalibrasi $[x_{\text{min}}, x_{\text{maks}}]$. Model empiris atau aproksimasi lokal tidak memiliki jaminan teoretis bahwa bentuk fungsinya tetap berlaku di luar rentang tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan domain aman: nyatakan prediksi $\hat{y}(x)$ sebagai tervalidasi hanya untuk $x \in [x_{\text{min}}, x_{\text{maks}}]$; untuk $x$ di luar selang, prediksi wajib disertai pemeriksaan mekanistik asumsi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Regresi polinomial kuadratik pada data suhu air dingin dari $t=0$ hingga $t=20$ menit menghasilkan $T(t) = 80 - 3{,}2t + 0{,}04t^2$, yang cocok sangat baik ($R^2=0{,}998$) pada $[0,20]$. Namun jika diekstrapolasi ke $t=60$ menit, model memprediksi $T(60) = 80 - 192 + 144 = 32^\circ\text{C}$ dan di $t=80$ naik lagi ke $80^\circ\text{C}$ (mustahil secara termodinamika!). Model pendinginan mekanistik Newton $T_s + (T_0-T_s)e^{-kt}$ tidak mengalami pembalikan palsu tersebut. Latihan: Suatu model linear jumlah penjualan $S(t) = 100 + 25t$ dikalibrasi untuk $t \in [0, 6]$ bulan. Berapa prediksi pada $t=120$ bulan jika pasar total hanya $2.000$ pelanggan, dan mengapa prediksi itu gagal? Kunci jawaban: Prediksi linear memberi $3.100 > 2.000$ pelanggan; gagal karena ekstrapolasi mengabaikan kejenuhan kapasitas pasar $K=2.000$.</p>
  <h4>Batas Cakupan</h4><p>Tidak melarang ekstrapolasi mekanistik yang didasari hukum kekekalan yang valid, namun tetap mewajibkan verifikasi batas domain.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas aproksimasi Bab 3D–3E dan overfitting Bab 12E. Rujukan: Giordano, Fox, & Horton (2014), Bab 4; Strang & Herman (2016), Vol. 1 (Bab 4.2).</p>
  <h4>Kesalahan umum</h4><p>Menampilkan kurva proyeksi jangka panjang dari regresi polinomial tanpa menguji perilaku ujung asimtotiknya.</p>
  </details>

  <details>
  <summary><h3>C. Menganggap korelasi statistik sebagai hukum sebab-akibat mekanistik</h3></summary>
  <p><strong>Catatan:</strong> Kritik terhadap model regresi murni yang memiliki $R^2$ tinggi tetapi tidak memiliki dasar mekanisme atau justru menyimpang saat kondisi berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan hubungan korelatif antar-data dari model kausal berbasis laju/neraca, serta mengenali variabel pembaur (*confounder*).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengapa $R^2$ tinggi pada deret waktu yang sama-sama naik bukan bukti kausalitas</li>
    <li>Peran variabel ketiga (pembaur) yang menggerakkan kedua peubah</li>
    <li>Keunggulan model neraca/laju mekanistik ketika ada intervensi kebijakan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Korelasi tinggi menunjukkan dua variabel bergerak bersamaan pada data historis, tetapi tidak membuktikan bahwa mengubah satu variabel akan menggerakkan variabel lainnya sesuai persamaan regresi. Model mekanistik menurunkan hubungan dari hukum konservasi atau mekanisme fisik sehingga tetap berlaku saat sistem diintervensi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji kausalitas pemodel: tanyakan apakah turunan $\frac{dy}{dx}$ masih masuk akal jika $x$ diubah secara paksa melalui intervensi eksternal, sementara faktor lingkungan lain konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data historis menunjukkan korelasi sangat tinggi ($R^2=0{,}94$) antara penjualan es krim harian dan beban listrik AC kota. Memodelkan beban listrik sebagai fungsi jumlah es krim terjual $P = a + b(\text{es krim})$ keliru karena keduanya digerakkan oleh variabel pembaur suhu udara $T(t)$. Jika toko es krim tutup, beban AC tidak turun. Latihan: Mengapa regresi linear antara konsumsi bahan bakar pesawat dan jumlah penumpang pada data tahun 2010–2019 tidak boleh dipakai untuk menyimpulkan bahwa mengurangi 1 penumpang akan menghemat bahan bakar sebesar kemiringan regresi? Kunci jawaban: Ukuran pesawat dan rute menjadi pembaur; berat 1 penumpang hanya bagian sangat kecil dari berat lepas landas pesawat, sehingga intervensi pengurangan penumpang tidak memberi penghematan sebesar regresi lintas-ukuran pesawat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode inferensi kausal ekonometrika (seperti variabel instrumen).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa seluruh buku ini menekankan formulasi mekanistik (Bab 4, 7, 8, 9) dibanding sekadar pencocokan kurva. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan koefisien kemiringan regresi korelatif sebagai laju respons kebijakan ($\Delta Y / \Delta X$).</p>
  </details>

  <details>
  <summary><h3>D. Mengabaikan kondisi batas, titik tak-terdiferensialkan, dan kendala fisik</h3></summary>
  <p><strong>Catatan:</strong> Audit kesalahan matematis ketika rumus kalkulus dijalankan secara mekanis tanpa memeriksa syarat batas dan non-negativitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi solusi kalkulus yang melanggar kondisi batas fisik, domain definisi, atau titik patah fungsi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Solusi negatif untuk besaran non-negatif (massa, panjang, konsentrasi, waktu)</li>
    <li>Mengabaikan titik patah $f'_-(x_0) \ne f'_+(x_0)$ pada fungsi biaya atau nilai mutlak</li>
    <li>Lupa memeriksa nilai ujung selang $[a, b]$ pada optimasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kesalahan kendala fisik terjadi saat hasil aljabar persamaan kalkulus menghasilkan nilai di luar domain realitas (misal $r < 0$, $V > V_{\text{maks}}$, atau $t < 0$), atau saat aturan turunan diterapkan pada titik tempat fungsi sebenarnya tidak terdiferensialkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek tiga syarat: (1) Apakah $x^* \in \text{domain fisik}$? (2) Apakah fungsi kontinu dan terdiferensialkan pada seluruh interior selang? (3) Sudahkah titik ujung selang dan titik patah dibandingkan?</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Menyelesaikan $V(t) = 100 - 5t = 0$ memberi tangki kosong pada $t=20$ menit. Memakai rumus yang sama untuk $t=25$ menit menghasilkan volume $-25\text{ L}$ yang mustahil. Demikian pula, mengoptimalkan biaya $B(x) = 10|x - 5| + 2x$ hanya dengan mencari $B'(x)=0$ akan gagal karena $B'(x)$ tidak pernah nol (bernilai $-8$ untuk $x<5$ dan $+12$ untuk $x>5$); minimumnya justru terjadi di titik patah $x=5$ ($B(5)=10$). Latihan: Tentukan nilai minimum fungsi $f(x) = |x - 3| + 0{,}5x$ pada selang $[0, 6]$ dan jelaskan mengapa metode $f'(x)=0$ gagal menemukannya. Kunci jawaban: Untuk $x<3$, $f'(x)=-0{,}5 < 0$; untuk $x>3$, $f'(x)=+1{,}5 > 0$. Jadi $f'(x)$ tidak pernah nol; minimum global ada di titik patah $x=3$ dengan $f(3)=1{,}5$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada fungsi satu variabel dengan kendala domain eksplisit.</p>
  <h4>Keterkaitan</h4><p>Menyimpulkan peringatan dari Bab 5B, Bab 8C, dan Bab 11D. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 4.3).</p>
  <h4>Kesalahan umum</h4><p>Menolak keberadaan minimum atau maksimum hanya karena persamaan $f'(x)=0$ tidak memiliki akar.</p>
  </details>

  <details>
  <summary><h3>E. Menguji model hanya pada data yang dipakai untuk kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Kesalahan sirkular dalam validasi yang menyebabkan model *overfit* tampak akurat sebelum digunakan di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali validasi sirkular (*in-sample only*) dan merancang protokol pengujian independen sebelum model disetujui.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ilusi akurasi tinggi ketika $p$ parameter dicocokkan ke $n$ titik yang sama</li>
    <li>Ketidakmampuan uji *in-sample* mendeteksi pergeseran parameter seiring waktu</li>
    <li>Protokol wajib: uji *out-of-sample* dan uji kesesuaian fisik pada skenario baru</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Validasi sirkular terjadi apabila seseorang menilai kualitas model hanya menggunakan residual pada himpunan data yang sama dengan yang dipakai untuk mengestimasi parameternya. Karena parameter memang dipilih untuk meminimumkan galat pada data tersebut, galat *in-sample* selalu bias terlalu optimis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selisih generalisasi: $\Delta_{\text{gen}} = \text{RMSE}_{\text{uji}} - \text{RMSE}_{\text{latih}}$. Model hanya dinyatakan tervalidasi jika $\text{RMSE}_{\text{uji}}$ memenuhi batas toleransi aplikasi dan tidak melonjak jauh di atas $\text{RMSE}_{\text{latih}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model polinomial derajat 5 dicocokkan pada 6 data penjualan bulanan (Jan–Jun) dan menghasilkan $\text{RMSE}_{\text{latih}} = 0$. Saat dipakai memprediksi bulan Jul–Agu (data uji), galatnya melonjak menjadi $\text{RMSE}_{\text{uji}} = 420$ unit karena osilasi polinomial. Model linear sederhana dengan $\text{RMSE}_{\text{latih}} = 18$ justru memberi $\text{RMSE}_{\text{uji}} = 21$. Latihan: Sebuah model memiliki 4 parameter dan dikalibrasi pada 5 titik data menghasilkan $R^2 = 0{,}999$. Mengapa angka $R^2$ ini belum membuktikan keandalan prediksi model? Kunci jawaban: Derajat kebebasan tersisa sangat kecil ($n-p=1$), sehingga model sangat mungkin mengalami *overfitting* terhadap derau; keandalan prediksi baru terbukti setelah diuji pada data *out-of-sample* yang terpisah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik *bootstrap* lanjutan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan kembali protokol pemisahan data pada Subbab 12D dan mendasari diagnosis iterasi Bab 17A. Rujukan: Giordano, Fox, & Horton (2014), Bab 4; Meerschaert (2013), Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan $R^2$ kalibrasi sebagai jaminan akurasi peramalan masa depan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Iterasi Perbaikan dan Komunikasi Hasil Pemodelan</h2></summary>

<p><strong>Batas bab:</strong> Bab ini fokus pada tahap keenam siklus pemodelan: revisi terarah setelah gagal validasi serta penyajian hasil yang transparan bagi pengambil keputusan.</p>
<p><strong>Catatan:</strong> Siklus pemodelan tidak berhenti pada hasil pertama yang kurang akurat; iterasi terstruktur dan komunikasi jujur menentukan nilai praktis sebuah model.</p>

  <details>
  <summary><h3>A. Diagnosis penyebab kegagalan validasi dan pemilihan revisi asumsi</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan jenis penyimpangan residual atau gagal uji ke asumsi spesifik yang harus direvisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis akar masalah dari pola penyimpangan validasi dan menentukan revisi asumsi yang tepat tanpa mengubah model secara acak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan gejala: bias konstan $\to$ periksa offset/syarat awal; meleset di nilai besar $\to$ periksa kejenuhan/hambatan</li>
    <li>Pelacakan kembali ke daftar asumsi tertulis tahap 2</li>
    <li>Uji dampak revisi tunggal secara terisolasi agar perbaikan dapat diatribusikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Diagnosis revisi adalah proses mengaitkan pola kesalahan pada tahap validasi (seperti prediksi selalu terlalu tinggi di $t$ besar, atau terlalu lambat merespons) kembali ke daftar asumsi awal untuk menentukan tepat satu asumsi yang paling bertanggung jawab untuk diperbaiki.</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks diagnosis: (1) Prediksi tumbuh tanpa batas dibanding data melandai $\Rightarrow$ ganti $rP$ menjadi $rP(1-P/K)$; (2) Prediksi proyektil terlalu jauh $\Rightarrow$ tambah suku hambatan $-kv$; (3) Suhu mendekati $0$ padahal berhenti di $T_s$ $\Rightarrow$ tambah offset $T_s$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model pencampuran tangki memprediksi konsentrasi mencapai keseimbangan dalam $20$ menit, tetapi data pengamatan menunjukkan butuh $35$ menit dan ada jeda $4$ menit di awal. Diagnosis: asumsi pencampuran seketika (*well-mixed*) meleset karena ada zona mati dan jeda pipa; revisi asumsi mengganti model 1-kompartemen menjadi 2-kompartemen seri atau mengkalibrasi volume efektif $V_{\text{ef}}$. Latihan: Model populasi eksponensial memprediksi $15.000$ individu pada $t=10$, sementara data terukur melandai di $4.800$, $4.950$, $5.010$ pada $t=8, 9, 10$. Asumsi apa yang gagal dan bagaimana revisi persamaannya? Kunci jawaban: Asumsi sumber daya tak terbatas gagal; revisi persamaan menjadi model logistik $dP/dt = rP(1 - P/K)$ dengan $K \approx 5.050$.</p>
  <h4>Batas Cakupan</h4><p>Setiap iterasi sebaiknya mengubah satu mekanisme utama agar efek perbaikannya terukur jelas.</p>
  <h4>Keterkaitan</h4><p>Menutup lingkaran umpan balik siklus pemodelan dari Bab 1A melalui bukti residual Bab 13C. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1 & Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Mengubah parameter secara paksa agar cocok dengan data uji tanpa memperbaiki asumsi struktural yang keliru.</p>
  </details>

  <details>
  <summary><h3>B. Penambahan suku koreksi orde kedua atau faktor redaman</h3></summary>
  <p><strong>Catatan:</strong> Teknik memperkaya model sederhana dengan suku koreksi terukur ketika model orde pertama menyimpang secara sistematis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan suku koreksi tak-linear atau faktor redaman pada persamaan model dan menguji apakah penurunannya memperbaiki prediksi *out-of-sample*.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan suku kuadratik $\alpha y^2$ atau kubik $\beta x^3$ pada hukum fisik ideal</li>
    <li>Penambahan suku redaman kecepatan $-bv$ atau $-bv|v|$</li>
    <li>Pemeriksaan apakah parameter koreksi baru dapat diidentifikasi secara stabil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Perbaikan model mekanistik sering dilakukan secara bertahap dengan menambahkan suku koreksi orde berikutnya pada persamaan laju atau konstitutif: misalnya dari $F=kx$ menjadi $F=kx+k_3 x^3$, atau dari $dP/dt=rP$ menjadi $dP/dt=rP-\beta P^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Model diperkaya $M_1$: tambah 1 suku koreksi berparameter $\beta$ ke model dasar $M_0$. Terima $M_1$ hanya jika $\text{RMSE}_{\text{uji}}(M_1)$ turun bermakna dibanding $\text{RMSE}_{\text{uji}}(M_0)$ dan nilai $\beta$ konsisten secara fisik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada pegas karet, model linear $F = 150x$ memiliki $\text{RMSE}_{\text{uji}} = 2{,}4\text{ N}$ untuk $x \in [0{,}05; 0{,}12]\text{ m}$. Penambahan satu suku koreksi tak-linear $F = 150x + k_2 x^2$ (atau $k_3 x^3$) dengan $k_3 = 4.000\text{ N/m}^3$ menurunkan $\text{RMSE}_{\text{uji}}$ menjadi $0{,}25\text{ N}$ ($\approx 90\%$ pengurangan galat). Latihan: Model pendinginan $dT/dt = -k(T-T_s)$ akurat pada beda suhu kecil, namun pada suhu sangat tinggi kehilangan panas radiasi ikut berperan. Suku koreksi fisik apa yang dapat ditambahkan? Kunci jawaban: Tambahkan suku radiasi Stefan-Boltzmann $-k_r(T^4 - T_s^4)$ (dengan $T$ dalam Kelvin) sehingga $dT/dt = -k(T-T_s) - k_r(T^4 - T_s^4)$.</p>
  <h4>Batas Cakupan</h4><p>Penambahan suku koreksi harus selalu disertai pemeriksaan konsistensi dimensi (Bab 2E).</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip perbaikan bertahap dan diuji terhadap risiko *overfitting* pada Subbab 17C. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 4–5); Giordano, Fox, & Horton (2014), Bab 3–4.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan tiga atau empat suku koreksi sekaligus sehingga tidak jelas suku mana yang bekerja dan memicu ketidakidentifikasian parameter.</p>
  </details>

  <details>
  <summary><h3>C. Pengukuran trade-off antara kompleksitas model dan kemudahan kalibrasi</h3></summary>
  <p><strong>Catatan:</strong> Penyeimbangan antara akurasi prediksi, jumlah parameter yang harus dikalibrasi, dan biaya pengumpulan data.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off antara model sederhana (sedikit parameter) dan model kompleks (banyak parameter) menggunakan metrik galat uji serta kebutuhan data.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva biaya kompleksitas: galat latih selalu turun, galat uji berbentuk huruf-U</li>
    <li>Biaya pengadaan data dan risiko gagal kalibrasi pada model berparameter banyak</li>
    <li>Pemilihan model terbaik di titik keseimbangan akurasi dan parsimoni</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Trade-off kompleksitas menyatakan bahwa menambah parameter selalu memperkecil galat pada data latih, tetapi meningkatkan kebutuhan jumlah data, kerumitan komputasi, dan risiko ketidakstabilan parameter. Model yang lebih sederhana dan hanya sedikit kalah akurat pada data uji sering lebih unggul secara operasional.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dua kandidat model $M_A$ ($p_A$ parameter) dan $M_B$ ($p_B > p_A$ parameter): bandingkan penurunan relatif galat uji $\frac{\text{RMSE}_{\text{uji},A} - \text{RMSE}_{\text{uji},B}}{\text{RMSE}_{\text{uji},A}}$ terhadap tambahan biaya ukur dan risiko sensitivitas parameter baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Model A (pendinginan 1-parameter $k$) memiliki $\text{RMSE}_{\text{uji}} = 1{,}2^\circ\text{C}$. Model B (menambah koefisien konveksi bervariasi waktu dan radiasi, 4 parameter) hanya menurunkan $\text{RMSE}_{\text{uji}}$ menjadi $1{,}1^\circ\text{C}$ ($8\%$ perbaikan), namun membutuhkan sensor kecepatan angin tambahan dan $20$ data kalibrasi. Untuk pengawasan suhu ruangan berakurasi $\pm 2^\circ\text{C}$, Model A jauh lebih efisien. Latihan: Dua model memprediksi konsumsi energi gedung: Model 1 (2 parameter) punya $\text{RMSE}_{\text{uji}} = 15\text{ kWh}$, Model 2 (7 parameter) punya $\text{RMSE}_{\text{uji}} = 14{,}5\text{ kWh}$ dengan $n=12$ data harian. Model mana yang lebih layak dipilih? Kunci jawaban: Model 1; dengan $n=12$, model 7-parameter memiliki rasio $n/p < 2$ (sangat rentan *overfitting*) sedangkan perbaikan galat ujinya hanya $3{,}3\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus kriteria penalti statistik (AIC/BIC) yang dibahas pada statistika.</p>
  <h4>Keterkaitan</h4><p>Menjembatani risiko *overfitting* Bab 12E dengan pilihan model operasional di Bab 18. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1 & Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Memilih model yang paling rumit hanya karena terlihat lebih canggih tanpa membuktikan keunggulan bermakna pada data uji.</p>
  </details>

  <details>
  <summary><h3>D. Penyajian grafik prediksi versus data beserta pita ketidakpastian</h3></summary>
  <p><strong>Catatan:</strong> Standar visualisasi hasil pemodelan yang jujur dengan menampilkan data observasi, kurva model, dan rentang sensitivitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang penyajian visual yang memuat titik data teramati, kurva prediksi model, batas domain kalibrasi, serta pita ketidakpastian dari analisis sensitivitas.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan simbol titik data latih, titik data uji, dan garis kontinu model</li>
    <li>Penambahan pita atas-bawah dari skenario *worst-case* / *best-case*</li>
    <li>Penandaan garis vertikal batas akhir data kalibrasi sebelum wilayah ekstrapolasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Grafik pemodelan yang dapat dipertanggungjawabkan selalu membedakan antara fakta terukur (titik diskret), hasil model (kurva kontinu), wilayah tervalidasi vs ekstrapolasi, serta rentang ketidakpastian (pita berbayang antara batas bawah dan batas atas sensitivitas).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap $t$, plot tiga kurva: prediksi nominal $\hat{y}(t)$, batas bawah $\hat{y}_{\text{min}}(t) = \hat{y}(t) - \Delta y(t)$, dan batas atas $\hat{y}_{\text{maks}}(t) = \hat{y}(t) + \Delta y(t)$, disertai label satuan pada kedua sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Grafik proyeksi debit sungai 24 jam ke depan menampilkan data sensor jam $0\text{–}12$ sebagai lingkaran penuh, kurva prediksi $Q(t)$ pada jam $12\text{–}24$ sebagai garis solid, pita arsir dari ketidakpastian curah hujan $\pm 15\%$, dan garis putus-putus horizontal kapasitas tanggul banjir $500\text{ m}^3/\text{s}$ agar pengambil keputusan langsung melihat apakah pita atas menyentuh batas bahaya. Latihan: Sebutkan tiga elemen wajib pada grafik hasil kalibrasi model pertumbuhan logistik agar pembaca tidak tertipu oleh kesesuaian semu. Kunci jawaban: (1) Titik data latih dan titik data uji dibedakan secara visual; (2) Label sumbu lengkap dengan satuan; (3) Pita ketidakpastian parameter atau batas domain validasi dicantumkan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip isi informasi grafik matematis, bukan desain perangkat lunak plotting tertentu.</p>
  <h4>Keterkaitan</h4><p>Mengubah hasil numerik Bab 13 dan pita sensitivitas Bab 15 menjadi bahan komunikasi untuk Subbab 17E. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1 & Bab 2).</p>
  <h4>Kesalahan umum</h4><p>Menampilkan kurva prediksi sebagai garis tipis tunggal tanpa pita ketidakpastian sehingga memberi kesan kepastian mutlak.</p>
  </details>

  <details>
  <summary><h3>E. Penyusunan ringkasan eksekutif untuk pengambil keputusan non-teknis</h3></summary>
  <p><strong>Catatan:</strong> Penerjemahan hasil persamaan diferensial, optimasi, dan sensitivitas menjadi rekomendasi keputusan yang ringkas, terukur, dan berbatas jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan hasil pemodelan yang menerjemahkan keluaran teknis menjadi rekomendasi tindakan, angka kunci, syarat keberlakuan, dan risiko utama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan struktur: pertanyaan keputusan $\to$ rekomendasi utama $\to$ angka & rentang $\to$ asumsi kunci & batas</li>
    <li>Penggantian jargon turunan/integral menjadi dampak biaya, waktu, atau risiko</li>
    <li>Pernyataan eksplisit kondisi kapan model harus dikalibrasi ulang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan eksekutif pemodelan menyajikan jawaban atas pertanyaan awal dalam bahasa operasional pengambil keputusan: tindakan yang disarankan, nilai nominal beserta rentang toleransi, asumsi kritis yang menopang hasil, dan pemicu kapan rekomendasi tidak lagi berlaku.</p>
  <h4>Rumus &amp; prosedur</h4><p>Format 4-komponen ringkasan: (1) Keputusan & margin keunggulan; (2) Rentang hasil ($\hat{Y}_{\text{min}}$ s.d. $\hat{Y}_{\text{maks}}$) serta $\text{RMSE}_{\text{uji}}$; (3) Dua asumsi paling sensitif; (4) Kondisi batas (misalnya 'berlaku selama debit $\le 50\text{ L/s}$').</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Alih-alih menulis 'Dari $\Pi'(q)=0$ diperoleh $q^*=157{,}14$ dengan $S(\Pi,p)=3{,}2$', ringkasan eksekutif menyatakan: 'Disarankan menetapkan produksi pada 157 unit/hari (harga Rp110.700/unit) yang memproyeksikan laba harian Rp4,2 juta (rentang Rp3,6–Rp4,8 juta pada fluktuasi permintaan $\pm 10\%$). Rekomendasi ini sensitif terhadap harga jual dan hanya berlaku selama biaya bahan baku tidak naik melebihi 8%.' Latihan: Ubah temuan teknis 'Titik kritis jam operasi pompa $t_{\text{kritis}} = 7.500$ jam, proyeksi $10.000 \pm 1.500$ jam, Pompa B hemat Rp800/jam' menjadi ringkasan keputusan 2 kalimat untuk manajer pabrik. Kunci jawaban: 'Pilih Pompa B karena tetap lebih hemat sepanjang rentang operasi proyek $8.500\text{–}11.500$ jam, melampaui titik impas $7.500$ jam dibandingkan Pompa A. Keputusan ini menghasilkan penghematan operasional sekitar Rp2 juta pada $10.000$ jam dan tetap unggul selama jam pakai tidak turun di bawah $7.500$ jam.'</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik presentasi bisnis umum di luar pelaporan hasil model kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Menyelesaikan tahap akhir siklus pemodelan dan menjadi templat pelaporan untuk Bab 18E. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1); Meerschaert (2013), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan daftar persamaan diferensial tanpa menjelaskan arti angka optimal, batas asumsi, dan risiko kegagalannya kepada pengambil keputusan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Pemodelan Masalah Nyata dari Formulasi hingga Keputusan</h2></summary>

<p><strong>Batas bab:</strong> Bab penutup ini mensintesis seluruh siklus 6 tahap pada satu studi kasus lengkap neraca energi termal bangunan secara berurutan dari A hingga E.</p>
<p><strong>Catatan:</strong> Studi kasus terpadu memperlihatkan bagaimana setiap alat kalkulus, kalibrasi, validasi, dan analisis sensitivitas bekerja bersama pada satu masalah nyata.</p>

  <details>
  <summary><h3>A. Studi kasus 1: Perumusan model neraca energi termal bangunan dan asumsi</h3></summary>
  <p><strong>Catatan:</strong> Identifikasi variabel, parameter termal, konsistensi dimensi, dan penurunan PDB neraca kalor ruang pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan diferensial neraca suhu ruang gudang berpendingin beserta asumsi eksplisit dan pemeriksaan dimensinya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi kapasitas panas ruang $C_{\text{th}}$ (kJ/K) dan konduktansi termal dinding $U A$ (kW/K)</li>
    <li>Penurunan PDB $C_{\text{th}}\frac{dT}{dt} = UA(T_{\text{luar}}(t) - T(t)) + Q_{\text{internal}} - Q_{\text{AC}}$</li>
    <li>Pemeriksaan dimensi tiap suku dalam kW ($\text{kJ/s}$) atau kWh/jam</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dalam pemodelan termal satu zona (kompartemen), perubahan energi termal dalam ruangan per jam sebanding dengan aliran panas konduksi melewati dinding ditambah beban internal dikurangi kapasitas pendinginan mesin AC.</p>
  <h4>Rumus &amp; prosedur</h4><p>$C_{\text{th}}\frac{dT}{dt} = k_{\text{dinding}}(T_{\text{luar}}(t) - T) + Q_{\text{int}} - Q_{\text{AC}}(t)$, dengan konstanta waktu termal ruangan $\tau_{\text{th}} = C_{\text{th}}/k_{\text{dinding}}$ (jam). Asumsi: udara ruang tercampur merata (*well-mixed*) dan $C_{\text{th}}$ konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Gudang farmasi memiliki $C_{\text{th}} = 50\text{ kWh}/^\circ\text{C}$ dan $k_{\text{dinding}} = 2{,}5\text{ kWh/(jam}\cdot^\circ\text{C)}$, sehingga $\tau_{\text{th}} = 50/2{,}5 = 20\text{ jam}$. Dengan beban lampu/peralatan $Q_{\text{int}} = 5\text{ kW}$ dan tanpa AC ($Q_{\text{AC}}=0$), PDB-nya adalah $50\frac{dT}{dt} = 2{,}5(T_{\text{luar}}(t) - T) + 5$, atau $\frac{dT}{dt} = 0{,}05(T_{\text{luar}}(t) - T) + 0{,}1$. Latihan: Periksa dimensi suku $0{,}05(T_{\text{luar}} - T)$ dan $0{,}1$ pada persamaan terakhir jika $t$ dalam jam dan $T$ dalam $^\circ\text{C}$. Kunci jawaban: Keduanya berdimensi $^\circ\text{C/jam}$ karena $0{,}05 = k_{\text{dinding}}/C_{\text{th}}$ bersatuan $\text{jam}^{-1}$ dan $0{,}1 = Q_{\text{int}}/C_{\text{th}}$ bersatuan $^\circ\text{C/jam}$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan model satu zona tanpa memisahkan massa termal dinding dan udara secara terpisah.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 1, Bab 2, dan konsep kompartemen Bab 8 dalam satu kasus nyata. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.5); Giordano, Fox, & Horton (2014), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan kJ untuk $C_{\text{th}}$ dengan kW ($\text{kJ/s}$) untuk $Q$ tanpa menyamakan basis waktu (detik vs jam).</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 2: Kalibrasi parameter model dari data pengukuran harian</h3></summary>
  <p><strong>Catatan:</strong> Estimasi parameter konduktansi efektif dari data kenaikan suhu saat AC dimatikan di akhir pekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan data latih dan data uji serta mengkalibrasi konstanta laju termal $\lambda = k_{\text{dinding}}/C_{\text{th}}$ menggunakan transformasi logaritmik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran respons bebas saat AC mati dan $T_{\text{luar}} \approx 32^\circ\text{C}$ konstan</li>
    <li>Transformasi $Y(t) = \ln(T_{\infty} - T(t))$ untuk kalibrasi $\lambda$</li>
    <li>Verifikasi nilai $\lambda$ hasil kalibrasi pada data uji</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Saat AC mati dan $T_{\text{luar}}$ konstan di siang hari stabil serta $Q_{\text{int}} = 0$, suhu ruang bergerak menuju $T_{\infty} = T_{\text{luar}}$ mengikuti $T(t) = T_{\infty} - (T_{\infty} - T_0)e^{-\lambda t}$. Nilai $\lambda$ diestimasi dari kemiringan regresi linear $\ln(T_{\infty} - T(t))$ terhadap $t$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Suhu keseimbangan tanpa AC dengan $Q_{\text{int}}$ konstan adalah $T_{\infty} = T_{\text{luar}} + Q_{\text{int}}/k_{\text{dinding}}$. Maka $\lambda = -\text{kemiringan}(\ln(T_{\infty} - T_i)\text{ vs }t_i)$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Pada uji matikan AC ($T_{\infty} = 34^\circ\text{C}$, $T_0 = 20^\circ\text{C}$), data latih pada $t = 0, 2, 4, 6\text{ jam}$ terukur $20{,}0$; $21{,}33$; $22{,}54$; $23{,}63^\circ\text{C}$. Selisih $(34 - T_i)$ adalah $14{,}00$; $12{,}67$; $11{,}46$; $10{,}37$, dan $\ln(34-T_i)$ adalah $2{,}639$; $2{,}539$; $2{,}439$; $2{,}339$. Kemiringannya tepat $-0{,}100/2 = -0{,}050\text{ jam}^{-1}$, sehingga $\lambda_{\text{kalibrasi}} = 0{,}050\text{ jam}^{-1}$. Latihan: Menggunakan $\lambda = 0{,}050\text{ jam}^{-1}$, prediksi $T(10)$ dan hitung residualnya jika data uji pada $t=10\text{ jam}$ terukur $25{,}65^\circ\text{C}$. Kunci jawaban: $\hat{T}(10) = 34 - 14 e^{-0{,}5} = 34 - 14(0{,}60653) \approx 25{,}51^\circ\text{C}$; residual $e = 25{,}65 - 25{,}51 = +0{,}14^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi dilakukan pada jendela waktu dengan $T_{\text{luar}}$ relatif stabil sebelum memasukkan profil suhu sinusoidal.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik kalibrasi Bab 12C–12D dan hukum pendinginan Bab 9C. Rujukan: Strang & Herman (2016), Calculus Volume 2, OpenStax (Bab 4.2); Giordano, Fox, & Horton (2014), Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai seluruh data 24 jam termasuk saat suhu luar berubah drastis ke dalam rumus eksponensial bersuhu lingkungan konstan.</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 3: Penyelesaian analitik dan integrasi beban energi total</h3></summary>
  <p><strong>Catatan:</strong> Penghitungan beban pendinginan harian dan total konsumsi listrik saat suhu luar dimodelkan sinusoidal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegralkan beban panas harian untuk menghitung kebutuhan energi listrik pendingin ($\text{kWh}$) selama 24 jam.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model suhu luar periodik $T_{\text{luar}}(t) = 28 + 4\cos(\frac{\pi}{12}(t-15))$ $^\circ\text{C}$</li>
    <li>Penetapan suhu ruang terjaga konstan $T = 20^\circ\text{C}$ ($dT/dt = 0$)</li>
    <li>Integrasi tentu $Q_{\text{AC}}(t)$ selama 24 jam dan konversi dengan COP mesin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ketika sistem kontrol AC menjaga suhu gudang konstan di $T_{\text{set}} = 20^\circ\text{C}$ ($dT/dt = 0$), neraca energi menuntut $Q_{\text{AC}}(t) = k_{\text{dinding}}(T_{\text{luar}}(t) - 20) + Q_{\text{int}}$. Total kalor yang harus dibuang dalam 24 jam adalah $H_{\text{total}} = \int_0^{24} Q_{\text{AC}}(t)\,dt$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi listrik AC harian adalah $E_{\text{listrik}} = \frac{H_{\text{total}}}{\text{COP}} = \frac{1}{\text{COP}}\int_0^{24} \left[k_{\text{dinding}}(T_{\text{luar}}(t) - T_{\text{set}}) + Q_{\text{int}}\right]dt$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Dengan $k_{\text{dinding}} = 2{,}5\text{ kW}/^\circ\text{C}$, $Q_{\text{int}} = 5\text{ kW}$, $T_{\text{set}} = 20^\circ\text{C}$, dan $T_{\text{luar}}(t) = 28 + 4\cos(\frac{\pi}{12}(t-15))$: beban sesaatnya $Q_{\text{AC}}(t) = 2{,}5(8 + 4\cos(\frac{\pi}{12}(t-15))) + 5 = 25 + 10\cos(\frac{\pi}{12}(t-15))$ kW. Integral 24 jam: komponen kosinus satu siklus bernilai nol, sehingga $H_{\text{total}} = 25(24) = 600\text{ kWh}$ termal/hari. Dengan $\text{COP} = 3{,}0$, listrik yang dikonsumsi adalah $600/3{,}0 = 200\text{ kWh/hari}$. Puncak daya pendinginan terjadi pukul $15.00$ sebesar $25 + 10 = 35\text{ kW}$ termal ($11{,}67\text{ kW}$ listrik). Latihan: Jika suhu gudang dinaikkan ke $T_{\text{set}} = 22^\circ\text{C}$, hitung penghematan listrik harian (kWh) dan persentase penurunannya. Kunci jawaban: $Q_{\text{AC}}$ rata-rata turun menjadi $2{,}5(28-22)+5 = 20\text{ kW}$, sehingga $H_{\text{total}} = 480\text{ kWh}$ dan $E_{\text{listrik}} = 160\text{ kWh/hari}$; penghematan $40\text{ kWh/hari}$ atau $20\%$.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan $T_{\text{luar}}(t) > T_{\text{set}}$ sepanjang 24 jam sehingga $Q_{\text{AC}}(t) \ge 0$ selalu terpenuhi.</p>
  <h4>Keterkaitan</h4><p>Memadukan model periodik Bab 6D dengan neraca massa/energi Bab 8. Rujukan: Strang & Herman (2016), Calculus Volume 1, OpenStax (Bab 5.2 & 6.1).</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi beban termal $H_{\text{total}}$ dengan faktor kinerja $\text{COP}$ ketika menghitung tagihan energi listrik.</p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 4: Validasi residual dan analisis sensitivitas terhadap tarif energi</h3></summary>
  <p><strong>Catatan:</strong> Pengujian akurasi model energi terhadap meteran listrik mingguan serta perhitungan elastisitas biaya terhadap $T_{\text{set}}$, insulasi, dan tarif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvalidasi prediksi energi harian terhadap data meteran nyata dan menghitung sensitivitas biaya tahunan terhadap parameter insulasi maupun tarif listrik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan prediksi $200\text{ kWh/hari}$ dengan 7 hari data meteran listrik</li>
    <li>Sensitivitas relatif biaya terhadap $k_{\text{dinding}}$, $T_{\text{set}}$, dan COP</li>
    <li>Uji skenario ekstrem gelombang panas ($\bar{T}_{\text{luar}} + 3^\circ\text{C}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Tahap ini memverifikasi apakah model energi harian cocok dengan tagihan listrik riil menggunakan RMSE, lalu mengevaluasi seberapa besar biaya tahunan berubah akibat variasi parameter operasional dan cuaca ekstrem.</p>
  <h4>Rumus &amp; prosedur</h4><p>Biaya tahunan $B = 365 \cdot p_{\text{kWh}} \cdot \frac{24}{\text{COP}}\left[k_{\text{dinding}}(\bar{T}_{\text{luar}} - T_{\text{set}}) + Q_{\text{int}}\right]$. Sensitivitas terhadap $k_{\text{dinding}}$ adalah $S(B, k_{\text{dinding}}) = \frac{k_{\text{dinding}}(\bar{T}_{\text{luar}}-T_{\text{set}})}{k_{\text{dinding}}(\bar{T}_{\text{luar}}-T_{\text{set}})+Q_{\text{int}}}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Data meteran 5 hari mencatat $[198, 205, 202, 195, 204]\text{ kWh}$ terhadap prediksi $200\text{ kWh}$, memberi residual $[-2, +5, +2, -5, +4]$ dan $\text{RMSE} = \sqrt{(4+25+4+25+16)/5} = \sqrt{14{,}8} \approx 3{,}85\text{ kWh}$ ($1{,}9\%$ dari rata-rata). Dengan $p_{\text{kWh}} = \text{Rp}1.500$, biaya tahunan $365(200)(1.500) = \text{Rp}109{,}5\text{ juta/tahun}$. Elastisitas terhadap $k_{\text{dinding}}$ adalah $20/25 = 0{,}80$ (menambah insulasi hingga $k_{\text{dinding}}$ turun $25\%$ menghemat biaya listrik $0{,}80\times 25\% = 20\%$, atau Rp$21{,}9\text{ juta/tahun}$). Latihan: Hitung biaya tahunan pada skenario ekstrem gelombang panas di mana $\bar{T}_{\text{luar}}$ naik dari $28^\circ\text{C}$ menjadi $31^\circ\text{C}$ (parameter lain tetap: $k=2{,}5$, $T_{\text{set}}=20$, $Q_{\text{int}}=5$, $\text{COP}=3$, tarif Rp1.500/kWh). Kunci jawaban: Beban rata-rata naik ke $2{,}5(11)+5 = 32{,}5\text{ kW}$, listrik $260\text{ kWh/hari}$, biaya tahunan $365(260)(1.500) = \text{Rp}142{,}35\text{ juta/tahun}$ (naik $30\%$).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan COP mesin pendingin konstan dan tidak menurun saat suhu luar meningkat ekstrem.</p>
  <h4>Keterkaitan</h4><p>Menerapkan metrik validasi Bab 13B dan sensitivitas Bab 15A/15D secara terpadu. Rujukan: Meerschaert (2013), Mathematical Modeling (ed. ke-4, Bab 1–2).</p>
  <h4>Kesalahan umum</h4><p>Menghitung elastisitas biaya terhadap $k_{\text{dinding}}$ sama dengan $1{,}0$ tanpa memperhitungkan porsi beban internal konstan $Q_{\text{int}}$ yang tidak berkurang oleh insulasi dinding.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus 5: Evaluasi keputusan desain dan rekomendasi operasional akhir</h3></summary>
  <p><strong>Catatan:</strong> Penilaian kelayakan investasi insulasi dinding versus peningkatan efisiensi mesin berdasarkan hasil model dan batas ketahanannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan opsi rekayasa menggunakan analisis nilai impas dan sensitivitas keputusan, lalu merumuskan rekomendasi akhir yang tervalidasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan opsi: tambah insulasi (turunkan $k_{\text{dinding}}$ $25\%$, biaya Rp45 juta) versus ganti unit AC ($	ext{COP}$ naik $3\to 3{,}6$, biaya Rp60 juta)</li>
    <li>Penghitungan penghematan tahunan dan periode balik modal masing-masing opsi</li>
    <li>Uji ketahanan keputusan terhadap variasi tarif listrik dan penyusunan ringkasan akhir</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Keputusan desain akhir mengevaluasi opsi perbaikan berdasarkan penghematan yang diprediksi model tervalidasi, biaya modal, serta margin ketahanan keputusan terhadap ketidakpastian tarif atau cuaca.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan tahunan $\Delta B = B_{\text{awal}} - B_{\text{baru}}$; waktu balik modal sederhana $T_{\text{impas}} = \text{Investasi} / \Delta B$. Bandingkan $T_{\text{impas}}$ di bawah tarif dasar maupun skenario tarif rendah/tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Opsi 1 (insulasi, modal Rp45 juta) menurunkan biaya sebesar $20\%\times 109{,}5 = \text{Rp}21{,}9\text{ juta/tahun}$, memberi $T_{\text{impas}} = 45/21{,}9 \approx 2{,}05\text{ tahun}$. Opsi 2 (upgrade COP $3{,}0 \to 3{,}6$, modal Rp60 juta) menurunkan biaya sebesar $1 - 3/3{,}6 = 16{,}67\%$, menghemat $\text{Rp}18{,}25\text{ juta/tahun}$, memberi $T_{\text{impas}} = 60/18{,}25 \approx 3{,}29\text{ tahun}$. Meskipun tarif listrik turun $15\%$, Opsi 1 tetap balik modal di bawah $2{,}5$ tahun dan tetap mengungguli Opsi 2. Rekomendasi: pilih Opsi 1 (insulasi dinding) sekaligus tetapkan pemeriksaan ulang apabila beban peralatan internal $Q_{\text{int}}$ bertambah $> 30\%$. Latihan: Jika biaya modal Opsi 1 naik menjadi Rp65 juta akibat harga bahan bangunan, opsi mana yang balik modalnya lebih cepat? Kunci jawaban: Opsi 1 menjadi $65/21{,}9 \approx 2{,}97\text{ tahun}$, masih lebih cepat daripada Opsi 2 ($3{,}29\text{ tahun}$), namun selisihnya menipis menjadi $0{,}32$ tahun sehingga sensitif terhadap akurasi estimasi penurunan $k_{\text{dinding}}$.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan waktu balik modal sederhana; evaluasi nilai kini bersih (NPV) dengan suku bunga diskonto menjadi ranah Matematika Keuangan.</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian Pemodelan dengan Kalkulus melalui penerapan Subbab 15E dan 17E. Rujukan: Giordano, Fox, & Horton (2014), Bab 1; Meerschaert (2013), Bab 1–2.</p>
  <h4>Kesalahan umum</h4><p>Merekomendasikan opsi teknis tanpa membandingkan biaya investasi terhadap penghematan operasional atau tanpa menyebutkan syarat batas berlakunya rekomendasi.</p>
  </details>

  <details>
  <summary><h3>F. Studi kasus 6: Ringkasan eksekutif dan protokol pemantauan berkala</h3></summary>
  <p><strong>Catatan:</strong> Penyusunan dokumen keputusan akhir untuk manajemen gudang serta penetapan pemicu kalibrasi ulang model energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun ringkasan eksekutif final yang merangkum hasil model termal tervalidasi, rekomendasi investasi, dan indikator pemantauan berkala.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sintesis angka tervalidasi ($200\text{ kWh/hari}$, $\text{RMSE}=3{,}85\text{ kWh}$)</li>
    <li>Rekomendasi aksi (Opsi 1 insulasi dinding, balik modal $2{,}05$ tahun)</li>
    <li>Ambang pemicu kalibrasi ulang jika $Q_{\text{int}}$ atau tarif bergeser signifikan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Protokol pemantauan berkala adalah aturan operasional yang menetapkan kapan model yang sudah berjalan harus dikalibrasi ulang karena perubahan kondisi fisik (seperti penambahan mesin baru di gudang) atau pergeseran parameter eksternal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemicu iterasi ulang: pantau residual mingguan $e_w = E_{\text{meteran}} - \hat{E}$; apabila $|e_w| > 2\cdot\text{RMSE}_{\text{validasi}}$ (yaitu $> 7{,}7\text{ kWh/hari}$) selama dua minggu berturut-turut, jalankan ulang tahap kalibrasi Bab 18B.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: Ringkasan eksekutif final menetapkan: 'Pemasangan insulasi tambahan pada dinding gudang (investasi Rp45 juta) direkomendasikan karena menurunkan konsumsi listrik tervalidasi sebesar $20\%$ ($40\text{ kWh/hari}$ atau Rp$21{,}9\text{ juta/tahun}$) dengan waktu balik modal $2{,}05$ tahun, tetap unggul atas penggantian unit AC di berbagai skenario tarif. Setelah pemasangan, operator memantau meteran harian terhadap target baru $160 \pm 7{,}7\text{ kWh/hari}$ untuk mendeteksi kebocoran segel pintu atau lonjakan beban internal.' Latihan: Jika dalam tiga minggu berturut-turut setelah pemasangan insulasi, meteran mencatat rata-rata $178\text{ kWh/hari}$ (target baru $160\text{ kWh/hari}$, batas $2\cdot\text{RMSE} = 7{,}7\text{ kWh}$), tindakan apa yang harus diambil sesuai protokol? Kunci jawaban: Karena residual $+18\text{ kWh/hari} > 7{,}7\text{ kWh/hari}$ selama tiga minggu berturut-turut, protokol memicu pemeriksaan fisik (segel pintu/beban internal baru) dan kalibrasi ulang parameter model.</p>
  <h4>Batas Cakupan</h4><p>Menutup siklus pemodelan di tingkat operasional gudang; audit energi standar industri penuh mengacu pada standar bangunan terkait.</p>
  <h4>Keterkaitan</h4><p>Menuntaskan seluruh siklus pemodelan dari Bab 1 hingga Bab 18 secara konsisten. Rujukan: Giordano, Fox, & Horton (2014), A First Course in Mathematical Modeling (ed. ke-5, Bab 1); Meerschaert (2013), Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap model selesai selamanya setelah implementasi keputusan tanpa menetapkan ambang batas pemantauan residual di lapangan.</p>
  </details>

</details>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li>Giordano, F. R., Fox, W. P., &amp; Horton, S. B. (2014). <em>A First Course in Mathematical Modeling</em> (ed. ke-5). Boston: Cengage Learning.</li>
  <li>Jerison, D. (2010). <em>18.01SC Single Variable Calculus</em>. MIT OpenCourseWare. <a href="https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/">https://ocw.mit.edu/courses/18-01sc-single-variable-calculus-fall-2010/</a></li>
  <li>Meerschaert, M. M. (2013). <em>Mathematical Modeling</em> (ed. ke-4). San Diego: Academic Press.</li>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 1</em>. Houston: OpenStax. <a href="https://openstax.org/books/calculus-volume-1/pages/preface">https://openstax.org/books/calculus-volume-1/pages/preface</a></li>
  <li>Strang, G., &amp; Herman, E. (2016). <em>Calculus Volume 2</em>. Houston: OpenStax. <a href="https://openstax.org/books/calculus-volume-2/pages/preface">https://openstax.org/books/calculus-volume-2/pages/preface</a></li>
</ul>
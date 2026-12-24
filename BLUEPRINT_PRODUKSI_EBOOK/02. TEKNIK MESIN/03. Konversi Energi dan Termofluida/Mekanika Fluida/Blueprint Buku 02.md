<h1>Tekanan dan Gaya: Hidrostatika dan Manometer</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas prinsip hidrostatika dan pengukuran tekanan statis dalam mekanika fluida teknik mesin: sifat isotropik tekanan pada fluida diam, skala tekanan absolut/gauge/vakum dan head tekanan, persamaan dasar hidrostatika untuk fluida tak termampatkan maupun atmosfer standar ISA, barometer dan manometer (piezometer, U-tube, diferensial, miring, dan multi-fluida), gaya hidrostatik serta pusat tekanan pada bidang datar dan melengkung, hukum Archimedes dan gaya apung, pengantar stabilitas benda terendam dan terapung (tinggi metasentris GM), fluida diam dalam percepatan linier dan rotasi benda tegar, serta koreksi suhu dan akurasi manometer. Buku ini TIDAK membahas dinamika aliran fluida bergerak dan persamaan Bernoulli/Navier-Stokes (milik Buku 03 dan seterusnya), TIDAK membahas transmisi daya hidrolik dan katup pompa (milik rumpun Hidrolik, Pneumatik, dan Daya Fluida), dan TIDAK membahas instrumen transmiter tekanan industri elektronik maupun pemrosesan sinyal 4–20 mA (milik rumpun Sensor dan Aktuator pada cabang Kontrol Mekatronika dan Robotika).</p>

<p><strong>Daftar Pustaka Kunci:</strong></p>
<ul>
<li><strong>[S1]</strong> Çengel, Y. A., &amp; Cimbala, J. M. (2018). <em>Fluid Mechanics: Fundamentals and Applications</em> (4th ed.). McGraw-Hill Education. ISBN 978-1-259-69653-4.</li>
<li><strong>[S2]</strong> White, F. M. (2021). <em>Fluid Mechanics</em> (9th ed.). McGraw-Hill Education. ISBN 978-1-260-57554-5.</li>
<li><strong>[S3]</strong> Fox, R. W., McDonald, A. T., &amp; Mitchell, J. W. (2020). <em>Fox and McDonald's Introduction to Fluid Mechanics</em> (10th ed.). John Wiley &amp; Sons. ISBN 978-1-119-60376-4.</li>
<li><strong>[S4]</strong> Munson, B. R., Okiishi, T. H., Huebsch, W. W., &amp; Rothmayer, A. P. (2013). <em>Fundamentals of Fluid Mechanics</em> (7th ed.). John Wiley &amp; Sons. ISBN 978-1-118-11613-5.</li>
</ul>

<details>
<summary><h2>Bab 1: Konsep Dasar Tekanan dan Sifat Isotropik Fluida Diam</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun pengertian fisik tekanan sebagai tegangan normal pada fluida diam tanpa tegangan geser dan membuktikan sifat skalarnya melalui hukum Pascal.</p>
  <details>
  <summary><h3>A. Tekanan sebagai gaya normal per satuan luas pada fluida</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tekanan fluida dari tegangan normal pada benda padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendefinisikan tekanan titik dalam fluida diam beserta satuan SI dan konversi umum rekayasa [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Definisi limit $p = \lim_{\Delta A \to 0} (\Delta F_n / \Delta A)$; ketiadaan tegangan geser saat fluida diam ($\tau = 0$); satuan pascal (Pa), kPa, MPa, bar, dan atm [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan $p$ ($\text{N/m}^2 = \text{Pa}$), gaya normal $F_n$ (N), luas permukaan $A$ ($\text{m}^2$); $1\text{ bar} = 10^5\text{ Pa}$, $1\text{ atm} = 101{,}325\text{ kPa}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan dasar: (1) identifikasi gaya normal tegak lurus bidang; (2) nyatakan luas dalam $\text{m}^2$; (3) hitung $p = F_n / A$; (4) konversi ke satuan target [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya normal $F_n = 4000\text{ N}$ yang menekan piston seluas $0{,}02\text{ m}^2$ menghasilkan tekanan $p = 4000/0{,}02 = 200\text{ kPa} = 2{,}0\text{ bar}$. Latihan: konversikan tekanan $3{,}5\text{ bar}$ ke satuan kPa dan Pa.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas fluida dalam kesetimbangan statis; tegangan geser viskos pada aliran dibahas pada Buku 03 [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat bagi seluruh analisis distribusi tekanan dan gaya bidang pada Bab 3–13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tekanan sebagai besaran vektor yang memiliki arah tetap di dalam ruang, padahal tekanan adalah besaran skalar [S2].</p>
  </details>

  <details>
  <summary><h3>B. Hukum Pascal dan pembuktian sifat isotropik tekanan titik</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan melalui keseimbangan baji fluida mengapa tekanan di satu titik sama ke segala arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan $p_x = p_y = p_s$ pada elemen baji segitiga infinitesimal yang diam [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Diagram benda bebas elemen baji fluida berukuran $(\Delta x, \Delta y, \Delta z, \Delta s)$; keseimbangan gaya arah $x$ dan $y$; hilangnya suku berat $\rho g \Delta x \Delta y \Delta z/2$ saat dimensi mendekati nol [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan arah mendatar $p_x$, vertikal $p_y$, dan miring $p_s$ pada sudut kemiringan baji $\theta$ [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) tulis $\sum F_x = p_x \Delta y \Delta z - p_s \Delta s \Delta z \sin\theta = 0$ dengan $\Delta s \sin\theta = \Delta y$; (2) sederhanakan menjadi $p_x = p_s$; (3) lakukan hal serupa pada arah $y$ saat $\Delta y \to 0$ sehingga diperoleh $p_y = p_s$ [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu titik di kedalaman $5\text{ m}$ dalam air, tekanan yang dirasakan permukaan horizontal, vertikal, maupun miring $45^\circ$ adalah sama persis. Latihan: sebutkan syarat gerak yang membuat suku tegangan geser hilang pada pembuktian ini.</p>
  <h4>Batas Cakupan</h4><p>Sifat isotropik berlaku tepat hanya ketika fluida bebas dari tegangan geser ($\tau = 0$) [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan mengapa arah gaya hidrostatik pada Bab 8–13 selalu tegak lurus permukaan wadah.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor $\Delta s \sin\theta = \Delta y$ saat memproyeksikan gaya bidang miring pada pembuktian baji [S3].</p>
  </details>

  <details>
  <summary><h3>C. Tekanan sebagai besaran skalar vs gaya tekanan sebagai vektor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan matematis antara medan tekanan $p(x,y,z)$ dan gaya permukaan $\mathbf{F} = -p \mathbf{n}\,dA$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan arah vektor gaya fluida yang selalu menekan masuk tegak lurus terhadap permukaan batas padat [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Vektor satuan normal keluar $\mathbf{n}$ pada permukaan padat; tanda negatif menunjukkan sifat tekan fluida (bukan tarik); penjumlahan vektor pada permukaan tertutup [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya elemen $d\mathbf{F} = -p\,\mathbf{n}\,dA$ (N) dengan $\mathbf{n}$ menghadap keluar dari dinding batas [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur menentukan arah gaya: (1) tentukan sisi fluida dan sisi udara/struktur; (2) tarik vektor normal mengarah *masuk* ke dalam dinding padat dari sisi fluida; (3) kalikan dengan $p\,dA$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sisi dalam dinding silinder vertikal, gaya tekanan menekan ke arah radial keluar di sekeliling dinding sehingga jumlah vektor seluruh keliling sama dengan nol. Latihan: jelaskan arah gaya pada dasar tangki terbuka dan pada permukaan atas balok yang terendam.</p>
  <h4>Batas Cakupan</h4><p>Gaya gesek dinding akibat aliran fluida diabaikan pada kondisi hidrostatika [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung saat memproyeksikan gaya pada bidang miring (Bab 9) dan melengkung (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan nilai magnitudo gaya tekanan di sekeliling kurva tertutup tanpa memperhitungkan arah vektornya [S4].</p>
  </details>

  <details>
  <summary><h3>D. Konsep penguatan gaya pada dongkrak hidrolik sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum Pascal dalam bentuk tertutup tak termampatkan sebagai ilustrasi rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya angkat dan perbandingan perpindahan langkah pada dua piston terhubung menurut hukum Pascal [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kesamaan tekanan $p_1 = p_2$ pada elevasi sama; penguatan gaya sebanding dengan rasio luas $A_2/A_1$; kekekalan volume fluida memaksa perpindahan langkah berbanding terbalik $s_2/s_1 = A_1/A_2$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya masukan $F_1$, gaya keluaran $F_2$, luas piston $A_1, A_2$, dan rasio gaya mekanis ideal $IMA = A_2/A_1 = (D_2/D_1)^2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan kedua piston berada pada elevasi yang sama (atau koreksi $\rho g \Delta z$); (2) hitung $F_2 = F_1 (D_2/D_1)^2$; (3) periksa perpindahan $s_2 = s_1 (A_1/A_2)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan diameter piston kecil $D_1 = 2\text{ cm}$ dan besar $D_2 = 10\text{ cm}$, rasio gaya ideal adalah $(10/2)^2 = 25$; gaya $200\text{ N}$ mampu menahan beban $5000\text{ N}$. Latihan: hitung jarak tekan piston kecil yang dibutuhkan untuk mengangkat piston besar $2\text{ cm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian pompa, katup pengarah, atau rugi-rugi gesekan silinder daya hidrolik (milik rumpun Daya Fluida) [S1].</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan buku terhadap transmisi daya hidrolik industri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap hukum Pascal menciptakan energi gratis, padahal usaha mekanis $F_1 s_1 = F_2 s_2$ tetap kekal [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan sifat massa jenis, berat spesifik, dan gravitasi spesifik</h3></summary>
  <p><strong>Catatan:</strong> Menyegarkan kembali sifat fluida utama yang muncul di setiap persamaan hidrostatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung massa jenis $\rho$, berat spesifik $\gamma$, dan gravitasi spesifik $SG$ untuk fluida kerja umum [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Definisi $\rho = m/V$, $\gamma = \rho g$, dan $SG = \rho / \rho_{\text{air},4^\circ\text{C}}$; nilai acuan air ($1000\text{ kg/m}^3$), raksa ($13\,600\text{ kg/m}^3$), dan minyak ($SG \approx 0{,}85$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Massa jenis $\rho$ ($\text{kg/m}^3$), berat spesifik $\gamma$ ($\text{N/m}^3$), percepatan gravitasi $g = 9{,}81\text{ m/s}^2$, dan $SG$ (tanpa dimensi) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konversi sifat: (1) bila hanya diketahui $SG$, hitung $\rho = SG \times 1000\text{ kg/m}^3$; (2) hitung berat spesifik $\gamma = \rho g$; (3) perhatikan perubahan suhu bila diperlukan presisi tinggi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak pelumas dengan $SG = 0{,}85$ memiliki $\rho = 850\text{ kg/m}^3$ dan $\gamma = 850 \times 9{,}81 = 8338{,}5\text{ N/m}^3$. Latihan: hitung berat spesifik raksa jika $SG = 13{,}6$.</p>
  <h4>Batas Cakupan</h4><p>Sifat viskositas dan tegangan permukaan dibahas terperinci pada Buku 01 (Pengantar Sifat Fluida) [S1].</p>
  <h4>Keterkaitan</h4><p>Menyediakan konstanta fisik yang digunakan seragam pada seluruh bab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan $SG$ langsung dengan $g$ tanpa mengalikannya dengan $\rho_{\text{air}} = 1000\text{ kg/m}^3$ sehingga satuan menjadi salah $1000\times$ [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Skala Tekanan: Absolut, Gauge, Vakum, dan Head</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan hubungan antara berbagai titik nol acuan pengukuran tekanan dan konversi tekanan menjadi tinggi kolom fluida (head).</p>
  <details>
  <summary><h3>A. Tekanan absolut versus tekanan gauge (ukur)</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan fatal akibat mencampur titik acuan nol vakum mutlak dengan atmosfer lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi antara tekanan absolut $p_{\text{abs}}$ dan tekanan *gauge* $p_{\text{gauge}}$ dengan mempertimbangkan tekanan atmosfer lokal $p_{\text{atm}}$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Definisi titik nol mutlak ($p_{\text{abs}} = 0$); tekanan atmosfer standar permukaan laut ($101{,}325\text{ kPa}$); variasi $p_{\text{atm}}$ terhadap ketinggian geografis; contoh pemakaian masing-masing skala di termodinamika vs hidrolika [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{gauge}} = p_{\text{abs}} - p_{\text{atm}}$ (dalam satuan konsisten Pa atau kPa) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) periksa satuan dan akhiran skala (`kPa abs` vs `kPa g`); (2) pastikan nilai $p_{\text{atm}}$ lokal yang digunakan; (3) jumlahkan atau kurangkan sesuai definisi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kedalaman $10\text{ m}$ di dalam air ($\rho = 1000\text{ kg/m}^3$, $g = 9{,}81\text{ m/s}^2$), tekanan *gauge* adalah $p_g = 98{,}10\text{ kPa}$ dan tekanan absolut $p_{\text{abs}} = 101{,}325 + 98{,}10 = 199{,}43\text{ kPa}$. Latihan: jika ban mobil terbaca $220\text{ kPa g}$ di dataran tinggi dengan $p_{\text{atm}} = 90\text{ kPa}$, hitung $p_{\text{abs}}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel properti gas ideal maupun hukum termodinamika yang membutuhkan skala absolut [S1].</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 3, Bab 5 (barometer), dan Bab 6–7 (manometer).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan tekanan *gauge* ke dalam rumus gas ideal $pV = mRT$ atau lupa membedakan `bar a` dari `bar g` [S1].</p>
  </details>

  <details>
  <summary><h3>B. Tekanan vakum dan batas fisiknya</h3></summary>
  <p><strong>Catatan:</strong> Memahami cara menyatakan tekanan di bawah tekanan atmosfer lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan absolut dari nilai pembacaan vakum ($p_{\text{vac}}$) dan mengenali nilai vakum maksimum fisik [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Tekanan vakum selalu dinyatakan positif sebagai selisih di bawah atmosfer; hubungan $p_{\text{vac}} = p_{\text{atm}} - p_{\text{abs}}$; batas teoritis $p_{\text{vac}} \le p_{\text{atm}}$ (vakum sempurna = $p_{\text{abs}} = 0$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan vakum $p_{\text{vac}} = p_{\text{atm}} - p_{\text{abs}} \ge 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) pastikan apakah alat menunjukkan *negative gauge* ($-30\text{ kPa}$) atau *vacuum* ($+30\text{ kPa vac}$); (2) hitung $p_{\text{abs}} = p_{\text{atm}} - p_{\text{vac}}$; (3) periksa hasil tidak negatif [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah ruang pengering terbaca memiliki vakum $35\text{ kPa}$ pada $p_{\text{atm}} = 101{,}325\text{ kPa}$. Maka tekanan absolutnya adalah $66{,}325\text{ kPa}$ (setara $-35\text{ kPa g}$). Latihan: berapa tekanan absolut jika pengukur vakum membaca $760\text{ mmHg}$ di permukaan laut?</p>
  <h4>Batas Cakupan</h4><p>Teknik pembuatan vakum tinggi (*turbo/diffusion pump*) berada di luar cakupan buku ini [S1].</p>
  <h4>Keterkaitan</h4><p>Relevan untuk analisis kondensor uap dan batas kavitasi pada buku dinamika fluida berikutnya [S1].</p>
  <h4>Kesalahan umum</h4><p>Menuliskan tekanan vakum negatif sehingga tanpa sengaja menjumlahkannya dengan $p_{\text{atm}}$ dan menghasilkan angka di atas atmosfer [S1].</p>
  </details>

  <details>
  <summary><h3>C. Konsep head tekanan (tinggi kolom fluida ekuivalen)</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan tekanan dalam satuan panjang kolom fluida ($\text{m H}_2\text{O}$, $\text{mmHg}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi tekanan ke satuan *pressure head* $h = p/(\rho g)$ dan mengubah antar-kolom fluida berbeda massa jenis [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Makna fisik *head* sebagai tinggi kolom fluida statis yang dibutuhkan untuk menghasilkan tekanan $p$; konversi antar-fluida melalui $SG_1 h_1 = SG_2 h_2$; alasan penggunaan satuan *head* dalam pompa dan sistem perpipaan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>*Pressure head* $h_p = \frac{p}{\rho g} = \frac{p}{\gamma}$ (m) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah konversi: (1) ubah tekanan $p$ ke pascal (Pa); (2) tentukan fluida acuan ($\rho$ dalam $\text{kg/m}^3$); (3) bagi $p$ dengan $\rho g$; (4) untuk membandingkan dua fluida, gunakan $h_2 = h_1 (\rho_1 / \rho_2)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan $p_g = 98{,}10\text{ kPa}$ setara dengan *head* air $h = 98\,100 / (1000 \times 9{,}81) = 10{,}00\text{ m H}_2\text{O}$, atau *head* raksa $h_{\text{Hg}} = 10{,}00 / 13{,}6 = 0{,}7353\text{ m Hg}$. Latihan: hitung *head* minyak ($SG = 0{,}85$) yang setara dengan $50\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Energi kecepatan ($v^2/2g$) dan *head loss* gesekan aliran tidak dibahas di sini karena masuk Buku 03 [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke pembacaan kolom barometer (Bab 5) dan manometer (Bab 6–7).</p>
  <h4>Kesalahan umum</h4><p>Lupa menyatakan fluida acuan saat menyebut angka *head* (misalnya menulis "tekanan $10\text{ m}$" tanpa menyebutkan air atau minyak) [S2].</p>
  </details>

  <details>
  <summary><h3>D. Konversi satuan tekanan teknik lintas sistem (SI dan Imperial)</h3></summary>
  <p><strong>Catatan:</strong> Memudahkan pembaca menelaah spesifikasi katalog peralatan internasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi satuan tekanan antara Pa/kPa/bar, atm, mmHg (torr), dan psi (psia/psig) secara tepat [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Faktor konversi penting: $1\text{ atm} = 101{,}325\text{ kPa} = 1{,}01325\text{ bar} = 14{,}696\text{ psi} = 760\text{ mmHg}$; perbedaan `psia` vs `psig` [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$1\text{ psi} \approx 6{,}89476\text{ kPa}$, $1\text{ bar} = 100\text{ kPa} \approx 14{,}5038\text{ psi}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur konversi bertahap: (1) pastikan apakah nilai asal adalah absolut atau *gauge*; (2) ubah selalu melalui satuan dasar SI (kPa) untuk mengurangi kesalahan berantai; (3) bulatkan sesuai angka penting data awal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tekanan $30\text{ psig}$ setara dengan $30 \times 6{,}89476 = 206{,}84\text{ kPa g}$, atau $206{,}84 + 101{,}325 = 308{,}17\text{ kPa abs}$. Latihan: konversikan $14{,}696\text{ psia}$ ke satuan `bar` dan `mmHg`.</p>
  <h4>Batas Cakupan</h4><p>Konversi satuan teknis khusus seperti `inH2O` pada suhu $60\,^\circ\text{F}$ hanya dicatat sebagai varian referensi katalog [S1].</p>
  <h4>Keterkaitan</h4><p>Dipakai pada verifikasi pembacaan barometer dan manometer di Bab 5–7.</p>
  <h4>Kesalahan umum</h4><p>Menghitung konversi `psig` ke `kPa abs` dengan mengalikan langsung tanpa menambahkan tekanan atmosfer [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas cakupan terhadap sensor tekanan elektronik</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pengukuran tekanan hidrostatik mekanis dengan instrumen elektronik industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan jenis alat ukur tekanan dasar (barometer, manometer kolom, tabung Bourdon konseptual) terhadap transmiter elektronik industri [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Prinsip keseimbangan kolom fluida vs deformasi elastis diafragma/Bourdon; batas jangkauan tekanan rendah–sedang pada manometer cair; pengalihan pembahasan transmiter $4\text{–}20\text{ mA}$ ke rumpun Sensor dan Aktuator [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pengukur tekanan mekanis vs elektronik (*strain gauge*, piezoresistif, kapasitif secara konseptual) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemilihan awal: (1) tentukan apakah dibutuhkan referensi laboratorium statis atau sinyal transmisi kontinu; (2) periksa kisaran tekanan dan kompatibilitas fluida; (3) rujuk buku instrumentasi bila membutuhkan pemrosesan sinyal listrik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Manometer U-tube sangat akurat untuk mengukur beda tekanan kecil $0{,}5\text{–}50\text{ kPa}$ di laboratorium, tetapi transmiter diferensial dipakai pada pipa proses bersuhu dan bertekanan tinggi. Latihan: sebutkan dua kelemahan manometer raksa di lingkungan pabrik modern.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian jembatan Wheatstone maupun protokol komunikasi transmiter pintar [S1].</p>
  <h4>Keterkaitan</h4><p>Menegaskan batas cakupan buku terhadap cabang Kontrol Mekatronika dan Robotika.</p>
  <h4>Kesalahan umum</h4><p>Memilih manometer kaca terbuka untuk mengukur uap bertekanan $20\text{ bar}$ yang berbahaya bagi keselamatan [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Persamaan Dasar Hidrostatika dan Distribusi Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan diferensial kesetimbangan fluida diam dan mengintegrasikannya untuk fluida tak termampatkan yang homogen maupun berlapis.</p>
  <details>
  <summary><h3>A. Persamaan diferensial kesetimbangan fluida diam</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk vektor $\nabla p = \rho \mathbf{g}$ dari elemen kubus fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan gradien tekanan $\partial p/\partial x = 0$, $\partial p/\partial y = 0$, dan $\partial p/\partial z = -\rho g$ (sumbu $z$ ke atas) [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya permukaan dan gaya badan (gravitasi) pada elemen $\Delta x \Delta y \Delta z$; ekspansi deret Taylor orde pertama; bentuk vektor umum $\nabla p = \rho \mathbf{g}$ [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu $z$ positif mengarah ke atas, percepatan gravitasi $\mathbf{g} = -g\,\mathbf{k}$, dan gradien tekanan $\nabla p = (\frac{\partial p}{\partial x}, \frac{\partial p}{\partial y}, \frac{\partial p}{\partial z})$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan: (1) tulis gaya tekanan pada kedua sisi elemen searah $z$: $[p - (p + \frac{\partial p}{\partial z}\Delta z)]\Delta x \Delta y$; (2) kurangi gaya berat $\rho g \Delta x \Delta y \Delta z$; (3) bagi volume elemen dan tetapkan nol [S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada fluida diam di medan gravitasi bumi, tekanan hanya berubah terhadap ketinggian vertikal $z$ dan tetap konstan pada setiap bidang horizontal kontinu. Latihan: tuliskan hasil $\partial p/\partial h$ jika sumbu kedalaman $h = -z$ dipilih positif ke bawah.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fluida diam relatif terhadap kerangka inersia; kasus percepatan diperluas pada Bab 16 [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi persamaan induk bagi Bab 4 (gas) dan subbab B–D (cairan).</p>
  <h4>Kesalahan umum</h4><p>Terbalik memakai tanda positif/negatif saat berganti konvensi sumbu $z$ (ke atas) dengan kedalaman $h$ (ke bawah) [S3].</p>
  </details>

  <details>
  <summary><h3>B. Integrasi untuk fluida tak termampatkan homogen</h3></summary>
  <p><strong>Catatan:</strong> Menghasilkan rumus fundamental $p = p_0 + \rho g h$ yang menjadi tulang punggung hidrostatika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan pada kedalaman sembarang $h$ di dalam cairan homogen yang diam [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Asumsi $\rho$ konstan dan $g$ konstan; integrasi dari permukaan bebas ($z_0, p_0$) menuju kedalaman ($z, p$); definisi kedalaman $h = z_0 - z$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p = p_0 + \rho g h = p_0 + \gamma h$, dengan $p_0$ adalah tekanan permukaan bebas [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) tentukan titik acuan permukaan bebas dan tekanan $p_0$; (2) ukur jarak vertikal murni $h$ (bukan panjang miring); (3) hitung $p = p_0 + \rho g h$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kolam renang sedalam $3{,}0\text{ m}$ dengan permukaan terbuka ke atmosfer ($p_0 = 101{,}325\text{ kPa}$), tekanan *gauge* dasar adalah $1000 \times 9{,}81 \times 3{,}0 = 29{,}43\text{ kPa}$ dan tekanan absolut $130{,}76\text{ kPa}$. Latihan: hitung tekanan *gauge* pada kedalaman $8\text{ m}$ di air laut ($\rho = 1025\text{ kg/m}^3$).</p>
  <h4>Batas Cakupan</h4><p>Untuk kedalaman samudra ekstrem (ribuan meter), kompresibilitas air sedikit menaikkan massa jenis sehingga asumsi $\rho$ konstan hanya pendekatan [S2].</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada perhitungan tekanan gaya bidang Bab 8–13.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak sepanjang pipa miring sebagai pengganti kedalaman vertikal $h$ [S1].</p>
  </details>

  <details>
  <summary><h3>C. Paradoks hidrostatik dan independensi bentuk wadah</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gaya di dasar wadah bisa lebih besar atau kecil daripada berat total cairan di dalamnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa tekanan pada kedalaman sama hanya bergantung pada $h$ dan $\rho$, tidak bergantung pada bentuk wadah atau volume fluida total [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Perbandingan wadah silinder, kerucut melebar, kerucut menyempit, dan pipa sempit yang semuanya memiliki luas dasar $A$ dan tinggi air $h$ sama; peran gaya reaksi miring dinding wadah dalam menahan/menambah berat [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan dasar $p_{\text{dasar}} = \rho g h$ (identik untuk semua bentuk); gaya dasar $F_{\text{dasar}} = \rho g h A$ (bisa $\neq W_{\text{cairan}}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) hitung $p_{\text{dasar}}$ murni dari tinggi kolom vertikal $h$; (2) kalikan dengan luas alas $A$ untuk gaya fluida pada alas; (3) perhatikan komponen vertikal gaya dinding bila menghitung gaya reaksi total pada timbangan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah corong menyempit ke atas dengan luas alas $0{,}1\text{ m}^2$ berisi air setinggi $1{,}0\text{ m}$ hanya memiliki sedikit volume air, namun gaya air pada alas tetap $981\text{ N}$ karena tekanan alas tetap $9{,}81\text{ kPa}$. Latihan: ke arah mana komponen vertikal gaya air menekan dinding miring corong tersebut?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan tegangan permukaan kapiler pada pipa kapiler sangat sempit ($d < 5\text{ mm}$) [S4].</p>
  <h4>Keterkaitan</h4><p>Mendasari pemahaman gaya vertikal pada permukaan melengkung di Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gaya pada alas tangki berbentuk kerucut dengan rumus berat total cairan $W = m g$ [S1].</p>
  </details>

  <details>
  <summary><h3>D. Fluida berlapis (multi-layer immiscible fluids)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung tekanan melalui penjumlahan berurutan antar-lapisan cairan yang tidak saling bercampur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan di dasar tangki atau pipa yang berisi beberapa lapisan cairan berbeda massa jenis [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kontinuitas tekanan di setiap antarmuka cairan ($p_{\text{atas}} = p_{\text{bawah}}$); syarat fluida harus kontinu dan terhubung; aturan penjumlahan $\Delta p = \sum \rho_i g h_i$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_B = p_A + \sum_{i=1}^n \rho_i g h_i$ (saat bergerak vertikal ke bawah melalui lapisan ke-$i$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan berlapis: (1) mulai dari titik bertekanan diketahui; (2) bergerak ke bawah (tambahkan $+\rho_i g h_i$) atau ke atas (kurangkan $-\rho_i g h_i$) tiap lapisan; (3) pastikan tanda sesuai arah vertikal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki terbuka berisi lapisan minyak setinggi $0{,}5\text{ m}$ ($SG = 0{,}85$) di atas air setinggi $1{,}2\text{ m}$ ($SG = 1{,}0$). Tekanan *gauge* dasar adalah $(850 \times 0{,}5 + 1000 \times 1{,}2) \times 9{,}81 = 15\,941\text{ Pa} = 15{,}94\text{ kPa}$. Latihan: tambahkan lapisan gliserin $0{,}3\text{ m}$ ($SG = 1{,}26$) di bawah air dan hitung ulang tekanan dasar.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kedua fluida tidak bercampur (*immiscible*) dan antarmuka mendatar sempurna [S2].</p>
  <h4>Keterkaitan</h4><p>Prosedur serupa digunakan untuk membaca manometer multi-fluida pada Bab 7C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai massa jenis rata-rata aritmatika tanpa pembobotan ketebalan lapisan $h_i$ [S1].</p>
  </details>

  <details>
  <summary><h3>E. Tekanan fluida konstan di sepanjang bidang horizontal kontinu</h3></summary>
  <p><strong>Catatan:</strong> Memformalkan syarat keberlakuan aturan garis isobarik pada pipa dan tangki terhubung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menguji apakah dua titik pada ketinggian sama benar-benar memiliki tekanan identik dalam suatu rangkaian tangki/manometer [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tiga syarat wajib garis isobarik: (1) fluida diam, (2) fluida homogen (jenis sama), dan (3) terhubung secara kontinu tanpa terputus oleh fluida lain atau katup tertutup [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jika syarat terpenuhi pada elevasi $z_1 = z_2$, maka $p(z_1) = p(z_2)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan: (1) tarik garis horizontal antara dua titik uji; (2) periksa apakah jalur di dalam fluida yang *sama* menghubungkan kedua titik tanpa melewati gelembung gas atau batas raksa; (3) hanya jika ya, samakan tekanan [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pipa U berisi raksa di bawah dan air di kedua kaki, dua titik setinggi permukaan air-raksa terendah memiliki tekanan sama karena keduanya terhubung lewat raksa kontinu. Latihan: berikan contoh kasus di mana dua titik pada elevasi sama *tidak* bertekanan sama.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fluida diam; saat fluida mengalir cepat ada beda tekanan akibat kecepatan dan gesekan [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi trik utama penyederhanaan analisis manometer U-tube pada Bab 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan tekanan dua titik di ketinggian sama yang terpisah oleh lapisan cairan berbeda massa jenis [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Hidrostatika Gas dan Atmosfer Standar Internasional (ISA)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan hidrostatika ke fluida termampatkan (gas) dengan fokus pada variasi tekanan udara terhadap ketinggian.</p>
  <details>
  <summary><h3>A. Persamaan hidrostatika fluida termampatkan dan gas ideal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk diferensial ketika massa jenis $\rho$ bergantung pada tekanan dan suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggabungkan $dp/dz = -\rho g$ dengan hukum gas ideal $p = \rho R T$ menjadi persamaan terpisah $dp/p = -(g/RT)\,dz$ [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Perbedaan mendasar cairan vs gas (gas dapat dimampatkan sehingga $\rho$ berubah drastis terhadap ketinggian); definisi konstanta gas spesifik udara $R = 287{,}05\text{ J/(kg}\cdot\text{K)}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{dp}{p} = -\frac{g}{R T(z)}\,dz$ dengan $T(z)$ wajib dalam satuan kelvin (K) [S2][S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perumusan: (1) nyatakan $\rho = p/(RT)$; (2) substitusi ke $dp/dz = -\rho g$; (3) pisahkan variabel $p$ dan $z$ sebelum diintegrasikan menurut model suhu $T(z)$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk perubahan ketinggian kecil di gedung (mis. $\Delta z = 10\text{ m}$), variasi $\rho$ udara sangat kecil ($<0{,}2\%$) sehingga pendekatan $\rho$ konstan masih sangat akurat. Latihan: hitung beda tekanan udara untuk ketinggian $10\text{ m}$ pada $\rho = 1{,}2\text{ kg/m}^3$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kelembapan udara (asumsi udara kering ideal) [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan model isotermal (subbab B) dan troposfer linier (subbab C).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan suhu dalam derajat Celsius ($^\circ\text{C}$) alih-alih kelvin (K) ke dalam persamaan gas ideal [S2].</p>
  </details>

  <details>
  <summary><h3>B. Model atmosfer isotermal sederhana</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peluruhan tekanan eksponensial pada lapisan udara bersuhu konstan (seperti stratosfer bawah).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menggunakan rumus tekanan isotermal $p = p_0 \exp[-g(z-z_0)/(RT)]$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Asumsi $T = T_0$ konstan; integrasi logaritma natural $\ln(p/p_0)$; penerapan praktis pada lapisan stratosfer bawah ($11\text{–}20\text{ km}$) pada suhu $-56{,}5\,^\circ\text{C}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$p(z) = p_0 \exp\left(-\frac{g(z - z_0)}{R T_0}\right)$ dengan $R = 287{,}05\text{ J/(kg}\cdot\text{K)}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perhitungan: (1) konversi $T_0$ ke kelvin; (2) hitung eksponen tak berdimensi $-g(z-z_0)/(RT_0)$; (3) hitung $p(z)$ dan verifikasi $p < p_0$ bila $z > z_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Di dasar stratosfer ($z_0 = 11\,000\text{ m}$, $T_0 = 216{,}65\text{ K}$, $p_0 = 22{,}63\text{ kPa}$), naik ke $15\,000\text{ m}$ menurunkan tekanan menjadi $22{,}63 \times e^{-9{,}81\times 4000/(287{,}05\times 216{,}65)} \approx 12{,}04\text{ kPa}$. Latihan: hitung rasio $p/p_0$ pada $\Delta z = 1000\text{ m}$ jika $T_0 = 288{,}15\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Kurang akurat untuk seluruh troposfer karena suhu sebenarnya turun terhadap ketinggian [S2].</p>
  <h4>Keterkaitan</h4><p>Dilengkapi oleh model *lapse rate* linier ISA pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Lupa memisahkan suhu troposfer yang berubah dari suhu stratosfer bawah yang konstan [S2].</p>
  </details>

  <details>
  <summary><h3>C. Atmosfer Standar Internasional (ISA) — lapisan troposfer</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu dan tekanan udara standar hingga ketinggian $11\,000\text{ m}$ menggunakan gradien suhu linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan model *lapse rate* linier $T(z) = T_0 - L z$ untuk menghitung tekanan atmosfer pada ketinggian penerbangan dan pegunungan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Nilai baku ISA permukaan laut: $T_0 = 288{,}15\text{ K}$ ($15\,^\circ\text{C}$), $p_0 = 101{,}325\text{ kPa}$, *lapse rate* $L = 0{,}0065\text{ K/m}$, $g_0 = 9{,}80665\text{ m/s}^2$; rentang troposfer $0\text{–}11\text{ km}$ [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$p(z) = p_0 \left(1 - \frac{L z}{T_0}\right)^{\frac{g_0}{R L}}$ dengan eksponen $\frac{g_0}{RL} \approx 5{,}2558$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan ISA: (1) periksa ketinggian $z \le 11\,000\text{ m}$; (2) hitung $T(z) = T_0 - L z$; (3) hitung rasio $(T/T_0)^{5{,}2558}$ lalu kalikan $p_0$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ketinggian $z = 3000\text{ m}$, suhu standar ISA adalah $T = 288{,}15 - 0{,}0065(3000) = 268{,}65\text{ K}$ ($-4{,}50\,^\circ\text{C}$), dan tekanan adalah $p = 101{,}325 \times (268{,}65/288{,}15)^{5{,}2558} = 70{,}108\text{ kPa}$. Latihan: hitung $T$ dan $p$ pada puncak gunung setinggi $2000\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Model ISA adalah nilai standar rata-rata tahunan; kondisi cuaca lokal aktual dapat berbeda cukup besar [S2].</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk mengestimasi $p_{\text{atm}}$ lokal saat mengubah skala absolut–gauge (Bab 2A).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rumus troposfer linier untuk ketinggian di atas $11\,000\text{ m}$ (padahal sudah masuk stratosfer) [S2].</p>
  </details>

  <details>
  <summary><h3>D. Altimeter barometrik dan kesalahan akibat cuaca</h3></summary>
  <p><strong>Catatan:</strong> Memahami prinsip dasar pengukuran ketinggian dari tekanan udara statis beserta keterbatasannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung ketinggian kira-kira dari selisih tekanan udara dan menjelaskan dampak perubahan tekanan permukaan laut cuaca (*QNH*) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Sensitivitas sekitar $1\text{ kPa} \approx 80\text{–}90\text{ m}$ dekat permukaan laut; perbedaan ketinggian terukur bila front tekanan rendah/badai melintas; kebutuhan kalibrasi acuan altimeter [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pembalikan rumus ISA: $z = \frac{T_0}{L}\left[1 - (p/p_0)^{RL/g_0}\right]$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi tinggi: (1) ukur tekanan $p$ di titik lokasi; (2) periksa tekanan referensi permukaan laut lokal $p_0$; (3) substitusi ke rumus inversi ISA [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan udara turun dari $101{,}3\text{ kPa}$ ke $99{,}3\text{ kPa}$ akibat badai tanpa perpindahan fisik, altimeter tanpa kalibrasi akan membaca kenaikan ketinggian semu sekitar $165\text{–}170\text{ m}$. Latihan: jelaskan mengapa pilot wajib menyetel ulang referensi altimeter saat mendarat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instrumen elektronik altimeter radar atau koreksi pitot-statis pesawat terbang [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan barometer raksa pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pembacaan altimeter barometrik sebagai ketinggian absolut di atas tanah (*AGL*) tanpa memperhitungkan elevasi medan [S2].</p>
  </details>

  <details>
  <summary><h3>E. Kapan berat kolom gas dapat diabaikan dalam manometer</h3></summary>
  <p><strong>Catatan:</strong> Memberikan aturan praktis untuk menyederhanakan kolom udara/gas dalam perhitungan manometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan $\rho_{\text{gas}} g h$ terhadap $\rho_{\text{cair}} g h$ dan membenarkan pengabaian berat kolom gas pada manometer laboratorium [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Rasio massa jenis $\rho_{\text{udara}} / \rho_{\text{air}} \approx 1{,}2/1000 = 0{,}0012$ ($0{,}12\%$); kasus pengecualian ketika gas bertekanan sangat tinggi (mis. gas alam ratusan bar di pipa transmisi atau sumur dalam) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Galat relatif pengabaian gas $\varepsilon \approx \rho_{\text{gas}} / \rho_{\text{cair}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pengecekan: (1) hitung rasio $\rho_{\text{gas}}/\rho_{\text{cair}}$; (2) jika $< 1\%$, abaikan tekanan kolom gas dalam pipa penghubung pendek; (3) jika gas bertekanan tinggi atau kolom sangat tinggi ($> 10\text{ m}$), masukkan suku $\rho_{\text{gas}} g h$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada manometer air yang mengukur beda tekanan udara setinggi $1\text{ m}$, kontribusi kolom udara hanya $\approx 11{,}8\text{ Pa}$ dibanding kolom air $9810\text{ Pa}$ ($0{,}12\%$), sehingga aman diabaikan. Latihan: kapan kolom gas metana tidak boleh diabaikan pada pengukuran tekanan sumur?</p>
  <h4>Batas Cakupan</h4><p>Asumsi gas dalam pipa penghubung berada pada suhu seragam dan diam [S1].</p>
  <h4>Keterkaitan</h4><p>Langsung diterapkan dalam penyederhanaan rumus manometer Bab 6–7.</p>
  <h4>Kesalahan umum</h4><p>Tetap mengabaikan berat kolom gas pada manometer tekanan tinggi di mana $\rho_{\text{gas}}$ bisa mencapai $100\text{ kg/m}^3$ [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Barometer dan Pengukuran Tekanan Atmosfer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas prinsip kerja barometer kolom fluida (Torricelli), alasan penggunaan raksa dibanding air, dan koreksi praktis pembacaan barometer.</p>
  <details>
  <summary><h3>A. Prinsip barometer Torricelli dan ruang vakum atas</h3></summary>
  <p><strong>Catatan:</strong> Memahami keseimbangan kolom raksa yang menopang tekanan atmosfer lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan $p_{\text{atm}} = p_v + \rho g h$ dan memverifikasi tinggi kolom raksa standar permukaan laut [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tabung kaca terbalik berisi raksa di dalam bak terbuka; ruang di atas kolom raksa berisi uap raksa bertekanan sangat kecil ($p_v \approx 0{,}16\text{ Pa}$ pada $20\,^\circ\text{C}$); independensi tinggi $h$ terhadap diameter dan kemiringan tabung (jarak vertikal) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{atm}} = p_v + \rho_{\text{Hg}} g h \approx \rho_{\text{Hg}} g h$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan tinggi $h$ diukur vertikal dari permukaan raksa bak terbuka hingga puncak meniskus; (2) periksa satuan $\rho_{\text{Hg}}$ dan $g$; (3) hitung $p_{\text{atm}} = \rho_{\text{Hg}} g h$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $p_{\text{atm}} = 101\,325\text{ Pa}$, $\rho_{\text{Hg}} = 13\,600\text{ kg/m}^3$, dan $g = 9{,}81\text{ m/s}^2$, tinggi kolom raksa adalah $h = 101\,325 / (13\,600 \times 9{,}81) = 0{,}7595\text{ m} = 759{,}5\text{ mm}$. Latihan: hitung tinggi kolom jika dipakai $\rho_{\text{Hg}} = 13\,595\text{ kg/m}^3$ dan $g = 9{,}80665\text{ m/s}^2$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas barometer aneroid elektronik modern secara mendalam [S1].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep *pressure head* Bab 2C ke alat ukur fisik pertama.</p>
  <h4>Kesalahan umum</h4><p>Menganggap adanya gelembung udara terjebak di puncak tabung tidak memengaruhi tinggi pembacaan $h$ (padahal ia menekan turun kolom) [S1].</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan barometer raksa versus air dan fluida lain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kuantitatif mengapa air tidak praktis sebagai fluida barometer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan tinggi kolom dan tekanan uap jenuh antara raksa, air, dan minyak silikon pada kondisi atmosfer standar [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tinggi kolom air sekitar $10{,}33\text{ m}$ (tidak praktis untuk laboratorium dalam ruangan); tekanan uap jenuh air yang besar ($2{,}34\text{ kPa}$ pada $20\,^\circ\text{C}$) menurunkan pembacaan sebesar $\approx 24\text{ cm}$; toksisitas raksa modern [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi tinggi akibat tekanan uap: $\Delta h_v = p_v / (\rho g)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) hitung $h = (p_{\text{atm}} - p_v)/(\rho g)$ untuk tiap fluida; (2) bandingkan kepraktisan panjang tabung dan besar galat uap $p_v/p_{\text{atm}}$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada barometer air suhu $20\,^\circ\text{C}$ ($p_v = 2{,}34\text{ kPa}$), kolom air hanya mencapai $(101{,}325 - 2{,}34)/9{,}81 = 10{,}09\text{ m}$ (turun $0{,}24\text{ m}$ akibat uap air!). Latihan: mengapa raksa tetap unggul dari segi tekanan uap meski berbahaya jika tumpah?</p>
  <h4>Batas Cakupan</h4><p>Aspek regulasi lingkungan pembatasan penggunaan merkuri hanya disinggung singkat sebagai konteks keselamatan [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi pengantar bagi pemilihan fluida kerja manometer pada Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku tekanan uap $p_v$ ketika menganalisis barometer yang menggunakan cairan mudah menguap seperti air atau etanol [S1].</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh suhu dan gravitasi lokal terhadap pembacaan barometer</h3></summary>
  <p><strong>Catatan:</strong> Mengkoreksi hasil pembacaan tinggi kolom agar setara kondisi standar ($0\,^\circ\text{C}$, $g_0 = 9{,}80665\text{ m/s}^2$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung efek ekspansi termal massa jenis raksa terhadap pembacaan tinggi kolom barometer [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Massa jenis raksa turun saat suhu naik ($\rho(T) \approx \rho_0 / [1 + \beta(T - T_0)]$ dengan $\beta_{\text{Hg}} \approx 1{,}82 \times 10^{-4}\text{ K}^{-1}$); perbedaan gravitasi lintang/ketinggian; ekspansi skala kuningan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi massa jenis: $\rho(T) = \frac{\rho_0}{1 + \beta \Delta T}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi sederhana: (1) catat suhu ruangan $T$ dekat tabung; (2) hitung $\rho_{\text{Hg}}(T)$; (3) hitung tekanan sebenarnya $p = \rho_{\text{Hg}}(T) g_{\text{lokal}} h_{\text{terbaca}}$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suhu ruang naik $20\,^\circ\text{C}$ dari $0\,^\circ\text{C}$, massa jenis raksa turun sekitar $0{,}36\%$, sehingga pembacaan $760\text{ mmHg}$ tampak $2{,}8\text{ mm}$ lebih tinggi daripada kondisi standar $0\,^\circ\text{C}$. Latihan: hitung tekanan sesungguhnya bila $h = 762{,}0\text{ mm}$ pada $\rho = 13\,546\text{ kg/m}^3$ dan $g = 9{,}81\text{ m/s}^2$.</p>
  <h4>Batas Cakupan</h4><p>Detail tabel koreksi skala kuningan WMO tidak dirinci baris demi baris [S2].</p>
  <h4>Keterkaitan</h4><p>Diperluas untuk ketidakpastian umum manometer pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hasil $760\text{ mmHg}$ presisi tinggi tanpa mencatat apakah angka tersebut sudah dikoreksi ke $0\,^\circ\text{C}$ [S2].</p>
  </details>

  <details>
  <summary><h3>D. Efek kapilaritas dan bentuk meniskus pada tabung barometer</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa permukaan raksa melengkung cembung sementara air cekung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arah galat kapilaritas (depresi raksa vs kenaikan air) dan aturan pembacaan titik meniskus yang benar [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Gaya kohesi vs adhesi; sudut kontak $\theta > 90^\circ$ pada raksa-kaca (menekan turun kolom) vs $\theta < 90^\circ$ pada air-kaca (menarik naik kolom); rumus kenaikan kapiler $\Delta h = 4\sigma\cos\theta/(\rho g d)$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Depresi/kenaikan kapiler $\Delta h = \frac{4\sigma \cos\theta}{\rho g d}$ (m), diameter tabung $d$ (m), tegangan permukaan $\sigma$ (N/m) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengurangan galat: (1) gunakan diameter tabung cukup besar (minimal $d \ge 10\text{–}12\text{ mm}$ untuk raksa) agar efek kapilaritas kecil; (2) baca raksa tepat di **puncak** meniskus cembung dan air tepat di **dasar** meniskus cekung [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tabung kaca sempit $d = 2\text{ mm}$, raksa mengalami depresi kapiler beberapa milimeter sehingga barometer membaca terlalu rendah jika tidak dikoreksi. Latihan: di bagian mana skala dibaca jika fluida manometer adalah air?</p>
  <h4>Batas Cakupan</h4><p>Pengukuran tegangan permukaan antarmuka secara mendalam termasuk cakupan Buku 01 [S1].</p>
  <h4>Keterkaitan</h4><p>Diterapkan kembali saat membaca skala manometer kaca pada Bab 6–7 dan Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Membaca raksa pada garis singgung dinding kaca alih-alih di puncak cembung tengah tabung [S1].</p>
  </details>

  <details>
  <summary><h3>E. Barometer sebagai referensi kalibrasi tekanan absolut</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan pengukuran tekanan lokal dengan ketertelusuran standar laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi barometer laboratorium saat mengonversi pembacaan manometer *gauge* ke tekanan absolut [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pentingnya mencatat $p_{\text{atm}}$ harian saat eksperimen termodinamika atau uji pompa; variasi harian tekanan akibat cuaca ($\pm 1\text{–}2\text{ kPa}$); posisi vertikal barometer sama dengan alat uji [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{abs}} = p_{\text{barometer}} + p_{\text{manometer,gauge}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencatatan uji: (1) baca barometer di awal dan akhir sesi uji; (2) terapkan koreksi suhu; (3) tambahkan ke nilai *gauge* masing-masing data pengukuran [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji kinerja ruang vakum mencatat bacaan *gauge* $-70{,}0\text{ kPa}$, sedangkan barometer lab menunjukkan $99{,}5\text{ kPa}$ (bukan $101{,}3\text{ kPa}$). Tekanan absolut yang benar adalah $29{,}5\text{ kPa}$. Latihan: berapa persen galat bila teknisi tetap memakai angka default $101{,}3\text{ kPa}$?</p>
  <h4>Batas Cakupan</h4><p>Standar kalibrasi metrologi ISO/IEC 17025 dibahas di luar lingkup pengantar ini [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup bagian barometer dan membuka pembahasan manometer kolom pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan tekanan atmosfer di dalam laboratorium selalu tepat $101{,}325\text{ kPa}$ sepanjang tahun [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Manometer Kolom Fluida: Piezometer dan U-Tube</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bentuk manometer paling dasar untuk mengukur tekanan gauge statis pada tangki dan pipa.</p>
  <details>
  <summary><h3>A. Piezometer tabung tunggal dan batas pemakaiannya</h3></summary>
  <p><strong>Catatan:</strong> Memahami bentuk manometer paling sederhana berupa tabung vertikal terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan *gauge* dari tinggi kenaikan cairan pada tabung piezometer serta menyebutkan tiga keterbatasan utamanya [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Konstruksi pipa vertikal langsung dari dinding tangki/pipa; prinsip $p_A = \rho g h_1$; keterbatasan: tidak bisa untuk gas, tidak bisa untuk tekanan negatif/vakum (udara masuk), dan tinggi tabung tidak praktis untuk tekanan cairan besar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{A,\text{gauge}} = \rho g h_1$ (diukur vertikal dari pusat titik A ke permukaan bebas cairan) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) pastikan fluida adalah cairan bertekanan *gauge* positif; (2) ukur ketinggian $h_1$ tepat dari garis pusat pipa A; (3) kalikan dengan $\rho g$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika air dalam tangki naik setinggi $1{,}8\text{ m}$ di atas garis pusat pipa di dalam tabung piezometer, maka $p_{A,g} = 1000 \times 9{,}81 \times 1{,}8 = 17{,}66\text{ kPa}$. Latihan: mengapa piezometer tidak dapat digunakan untuk mengukur tekanan pipa gas?</p>
  <h4>Batas Cakupan</h4><p>Untuk cairan mengalir cepat di pipa, lubang *tap* harus tepat tegak lurus dinding agar tidak terpengaruh tekanan stagnasi [S1][S2].</p>
  <h4>Keterkaitan</h4><p>Mengarahkan kebutuhan penggunaan manometer U-tube pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasang piezometer terlalu sempit sehingga efek kapilaritas mendistorsi nilai tinggi cairan [S4].</p>
  </details>

  <details>
  <summary><h3>B. Manometer U-tube terbuka dan aturan loncat kolom</h3></summary>
  <p><strong>Catatan:</strong> Menguasai teknik sistematis membaca perbedaan tekanan pada tabung berbentuk huruf U.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan persamaan kesetimbangan tekanan langkah demi langkah dari titik ukur A menuju ujung terbuka [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Manometer U-tube berisi fluida penunjuk (*manometric fluid*) bermassa jenis lebih besar (mis. raksa atau minyak berat) yang tidak bercampur dengan fluida proses; kemampuan mengukur tekanan positif, vakum, maupun gas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan dasar: $p_A + \rho_1 g h_1 - \rho_2 g h_2 = p_{\text{atm}}$, sehingga $p_{A,\text{gauge}} = \rho_2 g h_2 - \rho_1 g h_1$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *Start-to-End*: (1) mulai dari titik A ($p_A$); (2) turun menambah $+\rho g h$, naik mengurang $-\rho g h$; (3) melompat horizontal hanya dalam fluida yang sama dan kontinu; (4) samakan dengan $p_{\text{atm}}$ di ujung terbuka [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>U-tube berisi raksa ($\rho_2 = 13\,600\text{ kg/m}^3$) terhubung ke pipa air ($\rho_1 = 1000\text{ kg/m}^3$). Jika pusat pipa berada $h_1 = 0{,}15\text{ m}$ di atas antarmuka air–raksa kiri dan tinggi raksa kanan $h_2 = 0{,}35\text{ m}$ di atas antarmuka itu, maka $p_{A,g} = (13\,600 \times 0{,}35 - 1000 \times 0{,}15) \times 9{,}81 = 45{,}22\text{ kPa}$. Latihan: hitung $p_{A,g}$ jika tinggi raksa kiri justru lebih tinggi dari kanan.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan penampang seragam di kedua kaki saat menghitung kesetimbangan statis [S1].</p>
  <h4>Keterkaitan</h4><p>Diperluas ke konfigurasi diferensial dan miring pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Melupakan suku kolom fluida proses $\rho_1 g h_1$ pada kaki kiri saat pipa berisi cairan (bukan gas) [S1].</p>
  </details>

  <details>
  <summary><h3>C. Pemilihan fluida manometer dan syarat ketercampuran</h3></summary>
  <p><strong>Catatan:</strong> Memilih cairan penunjuk yang aman, kontras secara visual, dan sesuai rentang tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih fluida manometer yang tepat (air berwarna, minyak $SG = 0{,}85$, atau raksa $SG = 13{,}6$) berdasarkan tekanan dan sifat kimia fluida proses [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Syarat utama: tidak bercampur (*immiscible*) dan tidak bereaksi dengan fluida proses, tekanan uap rendah, viskositas rendah agar respons cepat, serta meniskus mudah dibaca; rasio sensitivitas pembacaan [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tinggi kolom defleksi $h = \Delta p / (\rho_m g)$ berbanding terbalik dengan $\rho_m$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemilihan: (1) periksa batas maksimum $\Delta p$ dan panjang maksimum tabung yang tersedia; (2) hitung tinggi kolom untuk beberapa pilihan $\rho_m$; (3) pastikan tidak ada reaksi kimia/kelarutan dengan fluida kerja [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengukur beda tekanan udara kecil $500\text{ Pa}$, raksa hanya bergerak $3{,}7\text{ mm}$ (sulit dibaca akurat), sedangkan air bergerak $51\text{ mm}$ (jauh lebih sensitif!). Latihan: sebutkan fluida alternatif aman pengganti raksa di fasilitas pendidikan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tabel kompatibilitas kimia elastomer segel [S2].</p>
  <h4>Keterkaitan</h4><p>Menentukan kepekaan alat yang dianalisis lebih lanjut pada Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan minyak mineral untuk mengukur sistem air yang mengandung deterjen sehingga keduanya membentuk emulsi [S2].</p>
  </details>

  <details>
  <summary><h3>D. Pengukuran tekanan negatif (vakum) dengan manometer U-tube</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan *Start-to-End* saat level fluida di kaki terhubung lebih tinggi daripada kaki terbuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tanda vakum pada manometer U-tube terbuka tanpa tertukar positif-negatif [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pola visual vakum: tekanan di ruang A lebih kecil daripada $p_{\text{atm}}$, sehingga udara luar mendorong fluida manometer naik ke arah kaki A; penggunaan definisi $p_{\text{vac}} = p_{\text{atm}} - p_A$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk gas ringan di A dengan raksa naik setinggi $h$ di sisi A: $p_A + \rho_{\text{Hg}} g h = p_{\text{atm}} \Rightarrow p_{A,\text{gauge}} = -\rho_{\text{Hg}} g h$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan: (1) pastikan kaki mana yang terbuka ke atmosfer; (2) lakukan penelusuran tekanan seperti biasa dari A ke ujung terbuka; (3) hasil negatif menandakan vakum [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ruang vakum gas, raksa di sisi yang terhubung ke tangki naik $0{,}25\text{ m}$ di atas sisi terbuka. Maka $p_{A,g} = -13\,600 \times 9{,}81 \times 0{,}25 = -33{,}35\text{ kPa}$ (vakum $33{,}35\text{ kPa}$). Latihan: hitung $p_{A,\text{abs}}$ jika $p_{\text{atm}} = 101{,}3\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Perlu perangkap cairan (*trap*) agar fluida manometer tidak terhisap masuk ke dalam tangki jika vakum terlalu kuat [S2].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan definisi tekanan vakum pada Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang tabung naik sebagai tekanan positif hanya karena mengacu pada skala penggaris dari bawah [S1].</p>
  </details>

  <details>
  <summary><h3>E. Manometer tipe sumur (well-type manometer)</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan pembacaan menjadi satu skala tunggal dengan memperbesar luas salah satu kaki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor koreksi rasio luas ($A_2/A_1$) pada manometer *well-type* agar pembacaan tetap akurat [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Struktur: satu tabung berpenampang besar (*well*, luas $A_1$) terhubung ke satu tabung sempit (luas $A_2$); saat permukaan *well* turun sedikit ($h_1$), kolom sempit naik jauh ($h_2$); syarat kekekalan volume $A_1 h_1 = A_2 h_2$ [S4].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_A - p_{\text{atm}} = \rho_m g (h_1 + h_2) = \rho_m g h_2 \left(1 + \frac{A_2}{A_1}\right)$ [S4].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) catat rasio luas penampang $A_2/A_1$; (2) baca kenaikan tunggal $h_2$ pada tabung sempit; (3) kalikan dengan faktor $(1 + A_2/A_1)$ untuk memperoleh tinggi total sebenarnya [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $A_1/A_2 = 100$ dan pembacaan $h_2 = 0{,}20\text{ m}$, maka penurunan permukaan *well* adalah $h_1 = 0{,}002\text{ m}$ ($1\%$ galat jika diabaikan); tinggi total efektif adalah $0{,}202\text{ m}$. Latihan: berapa rasio $A_1/A_2$ minimum agar galat tanpa koreksi di bawah $0{,}5\%$?</p>
  <h4>Batas Cakupan</h4><p>Peralatan komersial biasanya sudah mencetak skala terkompensasi agar pembaca dapat membaca langsung [S4].</p>
  <h4>Keterkaitan</h4><p>Menjadi bentuk transisi menuju manometer tabung miring pada Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perubahan tinggi permukaan *well* ($h_1 = 0$) ketika rasio $A_1/A_2$ ternyata hanya $10$ (galat mencapai $10\%$) [S4].</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Manometer Diferensial, Miring, dan Multi-Fluida</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas prinsip keseimbangan kolom ke pengukuran beda tekanan antara dua titik pipa serta teknik perbesaran sensitivitas dengan tabung miring.</p>
  <details>
  <summary><h3>A. Manometer diferensial U-tube untuk dua titik bertekanan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih tekanan $p_A - p_B$ di antara dua titik pipa atau melintasi penyempitan aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan beda tekanan untuk dua titik pada elevasi sama maupun berbeda [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Kedua ujung manometer terhubung ke dua titik proses (A dan B); persamaan sederhana ketika $z_A = z_B$: $p_A - p_B = (\rho_m - \rho_1) g h$; penerapan pada *orifice plate/Venturi meter* (secara statis) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_A - p_B = (\rho_m - \rho_1) g h$ (untuk $z_A = z_B$ dan fluida atas identik $\rho_1$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur *Start-to-End* A ke B: (1) mulai dari $p_A$; (2) ikuti tiap segmen vertikal naik/turun sesuai fluida aktual; (3) akhiri pada $= p_B$; (4) susun ulang untuk memperoleh $p_A - p_B$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk manometer U-tube diferensial raksa ($\rho_m = 13\,600\text{ kg/m}^3$) yang terhubung ke dua titik pipa air ($\rho_1 = 1000\text{ kg/m}^3$) pada elevasi sama dengan beda tinggi raksa $h = 0{,}20\text{ m}$, diperoleh $\Delta p = (13\,600 - 1000) \times 9{,}81 \times 0{,}20 = 24{,}721\text{ kPa}$. Latihan: hitung ulang jika raksa diganti minyak berat dengan $SG = 1{,}6$.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran laju alir dari $\Delta p$ (*orifice/Venturi*) dibahas pada Buku 03 (Persamaan Bernoulli) [S1].</p>
  <h4>Keterkaitan</h4><p>Menggunakan prinsip loncat kolom horizontal dari Bab 3E dan Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $\rho_m g h$ saja dan melupakan suku pengurang $-\rho_1 g h$ ketika fluida proses berupa cairan [S1].</p>
  </details>

  <details>
  <summary><h3>B. Manometer tabung miring (inclined manometer)</h3></summary>
  <p><strong>Catatan:</strong> Memperbesar panjang bacaan pada skala untuk mengukur beda tekanan sangat kecil secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor perbesaran sensitivitas $1/\sin\theta$ dan menurunkan rumus beda tekanan tabung miring [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Sudut kemiringan $\theta$ terhadap bidang horizontal (umumnya $10^\circ$–$30^\circ$); hubungan tinggi vertikal $h = L \sin\theta$ terhadap panjang bacaan $L$ di sepanjang pipa miring; pengurangan galat baca mata [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p = \rho_m g L \sin\theta$ (jika penampang sumur besar sehingga $h_{\text{well}} \approx 0$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) ukur panjang perpindahan fluida $L$ di sepanjang tabung miring; (2) konversi ke tinggi vertikal $h = L \sin\theta$; (3) kalikan dengan $\rho_m g$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Manometer miring bersudut $\theta = 30^\circ$ menggunakan minyak ($\rho = 850\text{ kg/m}^3$). Saat panjang bacaan $L = 0{,}25\text{ m}$, beda tekanannya adalah $\Delta p = 850 \times 9{,}81 \times (0{,}25 \sin 30^\circ) = 1042{,}31\text{ Pa}$. Latihan: hitung panjang bacaan $L$ untuk $\Delta p$ yang sama bila sudut diperkecil menjadi $15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Sudut kemiringan terlalu kecil ($< 10^\circ$) memperpanjang meniskus sehingga titik baca justru sulit ditentukan secara presisi [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi metode peningkatan resolusi pada Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai sudut $\theta$ dalam derajat langsung ke fungsi sinus kalkulator dalam mode radian [S1].</p>
  </details>

  <details>
  <summary><h3>C. Manometer multi-fluida (lebih dari dua cairan)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan rangkaian kolom berseri yang melibatkan air, minyak, udara, dan raksa sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun dan menyelesaikan persamaan tekanan titik awal hingga titik akhir pada manometer tiga fluida atau lebih [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Identifikasi batas antarmuka tiap fluida; tanda positif/negatif yang konsisten pada setiap perpindahan elevasi; penanganan kantong udara terjebak yang menghemat ketinggian vertikal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_A + \sum (\pm \rho_i g h_i) = p_B$ dengan tanda `+` saat turun dan `-` saat naik [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur anti-keliru: (1) beri nomor berurutan pada setiap antarmuka cairan ($1, 2, 3, \dots$); (2) tulis satu suku per perubahan elevasi antar-antarmuka; (3) periksa satuan seluruh suku dalam Pa; (4) jumlahkan secara aljabar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dari titik A (air) turun $0{,}2\text{ m}$ ke batas minyak ($SG = 0{,}85$), naik $0{,}3\text{ m}$ melalui minyak ke udara ($\rho \approx 0$), lalu turun $0{,}4\text{ m}$ melalui raksa ke B: $p_A + 1000g(0{,}2) - 850g(0{,}3) + 13600g(0{,}4) = p_B$. Latihan: hitung nilai numerik $p_B - p_A$ dalam kPa.</p>
  <h4>Batas Cakupan</h4><p>Asumsi suhu seragam dan antarmuka tajam tanpa pencampuran [S1].</p>
  <h4>Keterkaitan</h4><p>Memperluas aturan fluida berlapis Bab 3D ke jaringan pipa bengkok.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui tanda menjadi negatif ketika jalur penelusuran berbelok naik ke atas [S1].</p>
  </details>

  <details>
  <summary><h3>D. Manometer U-tube terbalik (inverted U-tube)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur beda tekanan kecil antara dua pipa cairan dengan menempatkan fluida ringan di puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan keunggulan *inverted U-tube* berisi udara atau minyak ringan di bagian atas untuk mengukur beda tekanan kecil antar-pipa air [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Konstruksi huruf U terbalik di atas kedua pipa; cairan proses mengisi kaki bawah, udara/minyak ringan mengisi lengkungan atas; sensitivitas tinggi karena selisih $(\rho_{\text{air}} - \rho_{\text{ringan}})$ kecil [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk $z_A = z_B$ dan fluida ringan $\rho_u$ di atas: $p_A - p_B = (\rho_w - \rho_u) g h$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) pastikan tidak ada udara terlarut yang lolos keluar; (2) ukur perbedaan tinggi $h$ kedua meniskus cairan bawah; (3) gunakan persamaan selisih massa jenis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah *inverted U-tube* berisi udara ($\rho_u \approx 1{,}2\text{ kg/m}^3$) menghubungkan dua pipa air dengan $h = 0{,}15\text{ m}$, beda tekanannya hanya $\approx 1470\text{ Pa}$ ($1{,}47\text{ kPa}$). Latihan: apa yang terjadi jika digunakan minyak $SG = 0{,}85$ di bagian puncak?</p>
  <h4>Batas Cakupan</h4><p>Membutuhkan katup pembuangan udara (*vent valve*) di puncak untuk mengatur tinggi antarmuka saat pemasangan awal [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi perbandingan pemilihan fluida manometer pada Bab 6C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fluida di puncak yang bermassa jenis lebih kecil tetap bekerja bila diletakkan pada U-tube biasa menghadap ke bawah [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan akurasi dan batas tekanan jenis manometer</h3></summary>
  <p><strong>Catatan:</strong> Membantu insinyur memilih konfigurasi manometer yang paling ekonomis dan tepat guna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun tabel pemilihan cepat antara piezometer, U-tube, diferensial, miring, dan *well-type* berdasarkan rentang tekanan dan jenis fluida [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbandingan sensitivitas, kemampuan mengukur gas/vakum, ruang pemasangan, serta kemudahan pembacaan; batasan umum manometer kolom kaca terhadap guncangan dan tekanan berlebih [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria desain: jenis fluida (gas/cair), skala tekanan (gauge/vakum/$\Delta p$), dan resolusi target (Pa) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keputusan cepat: (1) gas bertekanan kecil $\Delta p < 1\text{ kPa}$ $\to$ miring atau *inverted*; (2) $\Delta p$ sedang $1\text{–}100\text{ kPa}$ $\to$ U-tube diferensial; (3) beda tekanan tinggi $> 200\text{ kPa}$ $\to$ pertimbangkan alat mekanis/elektronik [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memantau beda tekanan saringan udara HVAC ($\Delta p \approx 250\text{ Pa}$), manometer tabung miring minyak ringan jauh lebih terbaca dibanding U-tube air vertikal. Latihan: pilih jenis manometer paling tepat untuk mengukur tekanan vakum kondensor sekitar $-40\text{ kPa g}$.</p>
  <h4>Batas Cakupan</h4><p>Instrumen digital pengukur diferensial dibahas di rumpun Sensor dan Aktuator [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup bagian alat ukur manometer dan membuka analisis gaya hidrostatik Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai tabung miring panjang untuk mengukur beda tekanan besar yang membuat fluida terdorong habis keluar tabung [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Gaya Hidrostatik pada Bidang Datar Horizontal dan Vertikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan resultan gaya hidrostatik total yang bekerja pada dinding tangki dan dasar datar yang terendam cairan.</p>
  <details>
  <summary><h3>A. Gaya hidrostatik pada bidang datar horizontal</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus paling sederhana di mana tekanan seragam di seluruh permukaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar dan titik kerja gaya hidrostatik pada pelat datar horizontal di kedalaman $h$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Distribusi tekanan seragam $p = \rho g h$; resultan gaya $F_R = p A$; titik kerja tepat berada di titik berat (*centroid*) luas bidang datar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Resultan gaya $F_R = (p_0 + \rho g h) A$ (atau $\rho g h A$ bila tekanan atmosfer bekerja di kedua sisi) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) periksa apakah tekanan permukaan luar atmosfer saling meniadakan; (2) hitung tekanan pada elevasi bidang datar; (3) kalikan dengan luas $A$; (4) letakkan garis kerja di *centroid* [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada dasar tangki bundar berdiameter $4\text{ m}$ berisi air sedalam $5\text{ m}$, luas $A = 4\pi \approx 12{,}57\text{ m}^2$ dan tekanan *gauge* $= 49{,}05\text{ kPa}$, sehingga gaya total ke bawah adalah $616{,}4\text{ kN}$. Latihan: mengapa pintu alas datar sering kali dapat dianalisis menggunakan tekanan *gauge* saja?</p>
  <h4>Batas Cakupan</h4><p>Berlaku hanya pada permukaan datar yang seluruh titiknya berada di elevasi vertikal sama [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi titik awal sebelum bidang vertikal (subbab B–E) dan bidang miring (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan $p_{\text{atm}}$ di sisi fluida padahal sisi udara di balik dasar tangki juga terkena $p_{\text{atm}}$ [S1].</p>
  </details>

  <details>
  <summary><h3>B. Integrasi distribusi tekanan linear pada dinding vertikal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa gaya total pada dinding vertikal ditentukan oleh tekanan di titik beratnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan rumus $F_R = \rho g h_c A$ melalui integrasi strip horizontal $dA = b(y)\,dy$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Tekanan bertambah linear terhadap kedalaman $p(y) = \rho g y$; integrasi $\int y\,dA = y_c A$ mendefinisikan kedalaman titik berat $h_c$; independensi rumus terhadap bentuk poligon bidang datar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_R = (p_0 + \rho g h_c) A = p_c A$ dengan $h_c$ sebagai kedalaman vertikal *centroid* bidang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) cari lokasi *centroid* $C$ dari geometri bidang; (2) ukur kedalaman vertikal $h_c$ dari permukaan bebas fluida; (3) hitung $p_c = \rho g h_c$; (4) hitung $F_R = p_c A$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pintu air persegi panjang vertikal lebar $b = 2{,}0\text{ m}$, tinggi $h = 3{,}0\text{ m}$, dengan tepi atas $s = 1{,}0\text{ m}$ di bawah permukaan air: $A = 6{,}00\text{ m}^2$, $h_c = 1{,}0 + 1{,}5 = 2{,}50\text{ m}$, sehingga $F_R = 1000 \times 9{,}81 \times 2{,}50 \times 6{,}00 = 147{,}150\text{ kN}$. Latihan: hitung ulang jika tepi atas pintu tepat menyentuh permukaan air ($s = 0$).</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan lendutan elastis dinding atau tegangan lentur pelat baja [S2].</p>
  <h4>Keterkaitan</h4><p>Nilai $F_R = 147{,}150\text{ kN}$ dipakai kembali pada perhitungan pusat tekanan di Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kedalaman titik paling bawah dinding sebagai pengganti $h_c$, sehingga gaya terhitung dua kali lipat pada dinding dari permukaan [S1].</p>
  </details>

  <details>
  <summary><h3>C. Gaya hidrostatik pada bidang vertikal berbentuk segitiga dan lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rumus $p_c A$ pada penampang non-persegi panjang yang umum dijumpai di teknik mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan $h_c$ dan $F_R$ untuk pelat vertikal berbentuk segitiga, lingkaran, dan setengah lingkaran [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Lokasi *centroid* segitiga ($1/3$ tinggi dari alas, $2/3$ tinggi dari puncak); *centroid* lingkaran di pusat $R$; *centroid* setengah lingkaran ($4R/3\pi$ dari diameter) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Segitiga: $A = \frac{1}{2}bh$, $y_c = h/3$ dari alas. Lingkaran: $A = \pi R^2$, pusat di $R$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) pastikan orientasi alas segitiga (di atas atau di bawah); (2) hitung $h_c$ tepat dari permukaan bebas; (3) kalikan $\rho g h_c A$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu tutup saluran air berbentuk lingkaran vertikal berdiameter $2{,}0\text{ m}$ ($A = \pi\text{ m}^2$) memiliki pusat di kedalaman $4{,}0\text{ m}$. Gaya total adalah $F_R = 1000 \times 9{,}81 \times 4{,}0 \times \pi \approx 123{,}28\text{ kN}$. Latihan: hitung $F_R$ untuk pintu segitiga ($b = 2\text{ m}, h = 3\text{ m}$) yang puncaknya berada di permukaan air.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila fluida di depan pintu homogen dan diam [S1].</p>
  <h4>Keterkaitan</h4><p>Momen inersia bentuk-bentuk ini dibahas di Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara jarak $1/3$ dan $2/3$ tinggi dari permukaan bebas ketika segitiga terbalik (puncak menghadap ke bawah) [S1].</p>
  </details>

  <details>
  <summary><h3>D. Dinding vertikal yang memisahkan dua fluida berbeda sisi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya resultan bersih dan momen guling pada sekat pembatas dua tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung masing-masing gaya $F_1$ (sisi kiri) dan $F_2$ (sisi kanan) beserta titik kerjanya lalu mengurangkannya secara vektor [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Prinsip superposisi gaya dan momen terhadap dasar atau engsel; arah resultan bersih mengikuti gaya lebih besar; hati-hati: titik kerja gaya resultan bersih **bukan** rata-rata kedua titik kerja [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{bersih}} = F_1 - F_2$ dan momen bersih terhadap engsel $O$: $M_O = F_1 d_1 - F_2 d_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) perlakukan sisi kiri dan sisi kanan secara terpisah untuk memperoleh $(F_1, y_{p1})$ dan $(F_2, y_{p2})$; (2) jumlahkan gaya secara aljabar; (3) cari garis kerja efektif dari $d_{\text{eff}} = (F_1 d_1 - F_2 d_2) / (F_1 - F_2)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sekat vertikal menahan air sedalam $3\text{ m}$ di kiri dan minyak ($SG = 0{,}85$) sedalam $2\text{ m}$ di kanan. Gaya total per meter lebar adalah $F_1 = 44{,}145\text{ kN/m}$ dan $F_2 = 16{,}677\text{ kN/m}$, menghasilkan gaya bersih $27{,}468\text{ kN/m}$ ke kanan. Latihan: tentukan posisi tinggi resultan bersih di atas dasar tangki.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas gaya tekan tanah di sisi kering dinding penahan bendungan [S2].</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk menghitung gaya bukaan pintu air berengsel pada Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengurangkan tinggi muka air $h_1 - h_2$ untuk fluida berbeda jenis atau pada perhitungan pusat tekanan [S1].</p>
  </details>

  <details>
  <summary><h3>E. Efek tekanan udara bertekanan (pressurized tank) pada permukaan bebas</h3></summary>
  <p><strong>Catatan:</strong> Menangani tangki tertutup yang ruang gas atasnya memiliki tekanan gauge tidak nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan suku $p_{0,\text{gauge}}$ dengan mengonversinya menjadi *kedalaman permukaan bebas ekuivalen* $h_{\text{eq}} = p_{0,g}/(\rho g)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pengaruh $p_{0,g}$ menambah tekanan merata di seluruh dinding; metode kedalaman ekuivalen yang memudahkan pemakaian rumus standar tanpa mengulang integrasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_{\text{eq}} = \frac{p_{0,\text{gauge}}}{\rho g}$, sehingga kedalaman efektif total $h_{c,\text{eff}} = h_c + h_{\text{eq}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) konversi tekanan ruang udara $p_{0,g}$ ke Pa; (2) bagi dengan $\rho g$ untuk memperoleh $h_{\text{eq}}$; (3) anggap permukaan bebas virtual naik setinggi $h_{\text{eq}}$; (4) hitung $F_R$ dan $y_p$ dari permukaan virtual tersebut [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki air tertutup bertekanan udara $p_{0,g} = 19{,}62\text{ kPa}$ memiliki permukaan air virtual naik setinggi $h_{\text{eq}} = 19\,620 / 9810 = 2{,}0\text{ m}$ di atas muka air nyata. Latihan: bagaimana pengaruh kenaikan $h_{\text{eq}}$ terhadap perpindahan pusat tekanan $y_p$?</p>
  <h4>Batas Cakupan</h4><p>Berlaku jika gas bertekanan berada di atas permukaan bebas dan luar dinding berada di tekanan atmosfer [S1].</p>
  <h4>Keterkaitan</h4><p>Dipakai pada perhitungan gaya pintu tangki bertekanan di Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap $p_{0,g}$ hanya menambah besar gaya $F_R$ tetapi lupa bahwa ia menggeser titik kerja $y_p$ semakin mendekati *centroid* [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Gaya Hidrostatik pada Bidang Datar Miring</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas perhitungan gaya hidrostatik ke permukaan datar yang membentuk sudut $\theta$ terhadap permukaan bebas fluida.</p>
  <details>
  <summary><h3>A. Geometri koordinat miring (y) versus kedalaman vertikal (h)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan jarak sepanjang bidang miring ($y$) dari kedalaman vertikal ($h = y \sin\theta$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan lokasi *centroid* ($y_c, h_c$) dan tepi bidang datar miring pada sistem koordinat sumbu-$y$ miring [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Sumbu-$y$ ditarik sepanjang perpanjangan bidang miring dimulai dari titik potong $O$ dengan permukaan bebas; hubungan trigonometri $h = y \sin\theta$; perhatikan sudut $\theta$ diukur terhadap bidang horizontal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$h_c = y_c \sin\theta$ dengan $0^\circ < \theta \le 90^\circ$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemetaan: (1) perpanjang bidang datar hingga memotong permukaan bebas di titik asal $O$; (2) ukur jarak miring tepi atas ke $O$ ($y_1 = s/\sin\theta$); (3) tambahkan jarak dari tepi atas ke *centroid* ($L/2$ untuk persegi panjang) untuk mendapat $y_c$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu persegi panjang sepanjang $L = 3{,}0\text{ m}$ miring $\theta = 60^\circ$ dengan tepi atas di kedalaman vertikal $s = 1{,}0\text{ m}$ memiliki $y_c = 1{,}0/\sin 60^\circ + 1{,}5 = 2{,}6547\text{ m}$ dan $h_c = 2{,}6547 \sin 60^\circ = 2{,}2990\text{ m}$. Latihan: hitung $y_c$ dan $h_c$ jika sudut diubah menjadi $30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Pastikan sudut $\theta$ adalah sudut terhadap horizontal (bila soal memberi sudut terhadap vertikal $\phi$, maka $\theta = 90^\circ - \phi$) [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada subbab B–D dan perhitungan pusat tekanan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai jarak miring $y_c$ langsung ke dalam rumus $\rho g y_c A$ tanpa mengalikan $\sin\theta$ [S1].</p>
  </details>

  <details>
  <summary><h3>B. Resultan gaya hidrostatik pada bidang datar miring</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan bahwa besar gaya total tetap mengikuti $p_c A$ tanpa dipengaruhi kemiringan selama $h_c$ sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar gaya hidrostatik $F_R$ dan menyatakan arahnya tegak lurus bidang miring [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Penurunan $\int \rho g (y \sin\theta)\,dA = \rho g \sin\theta (y_c A) = \rho g h_c A$; arah gaya selalu normal terhadap permukaan pelat miring [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_R = (p_0 + \rho g y_c \sin\theta) A = (p_0 + \rho g h_c) A$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung $h_c = y_c \sin\theta$; (2) hitung $F_R = \rho g h_c A$; (3) bila diperlukan komponen horizontal/vertikal, uraikan $F_x = F_R \sin\theta$ dan $F_y = F_R \cos\theta$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh subbab A ($b = 2{,}0\text{ m}$, $L = 3{,}0\text{ m}$, $A = 6{,}0\text{ m}^2$, $h_c = 2{,}2990\text{ m}$): $F_R = 1000 \times 9{,}81 \times 2{,}2990 \times 6{,}0 = 135{,}321\text{ kN}$. Latihan: hitung komponen gaya horizontal dan vertikalnya.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fluida tak termampatkan homogen dalam kesetimbangan statis [S1].</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan proyeksi gaya melengkung pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Salah menguraikan komponen gaya (menukar $\sin\theta$ dan $\cos\theta$ antara komponen horizontal dan vertikal) [S1].</p>
  </details>

  <details>
  <summary><h3>C. Distribusi momen terhadap engsel pintu miring</h3></summary>
  <p><strong>Catatan:</strong> Menghitung momen gaya yang dibutuhkan mekanisme pengangkat atau pemberat untuk membuka pintu air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan persamaan keseimbangan momen $\sum M_{\text{engsel}} = 0$ untuk pintu air miring berengsel di atas atau di bawah [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Lokasi pusat tekanan $y_p$ sepanjang bidang miring ($y_p = y_c + I_c/(y_c A)$); penentuan lengan momen tegak lurus terhadap engsel; pengaruh berat sendiri pintu jika miring [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Momen terhadap engsel: $M_O = F_R |y_p - y_{\text{engsel}}| \pm W_{\text{pintu}} d_W$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis engsel: (1) gambar diagram benda bebas pintu miring lengkap dengan $F_R$, $W_{\text{pintu}}$, dan gaya reaksi engsel; (2) hitung $y_p$; (3) ambil jumlah momen terhadap titik engsel agar gaya reaksi engsel hilang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh subbab A–B ($I_c = 2 \times 3^3/12 = 4{,}5\text{ m}^4$), diperoleh $y_p = 2{,}6547 + 4{,}5/(2{,}6547 \times 6{,}0) = 2{,}9372\text{ m}$. Jika engsel berada di tepi atas ($y_1 = 1{,}1547\text{ m}$), lengan momen gaya air adalah $2{,}9372 - 1{,}1547 = 1{,}7825\text{ m}$. Latihan: hitung momen air terhadap engsel atas tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan gesekan bantalan engsel dan gaya angkat karet segel [S2].</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh pintu bendung Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan jarak vertikal $h_p - h_{\text{engsel}}$ sebagai lengan momen terhadap $F_R$, padahal $F_R$ tegak lurus bidang miring sehingga lengan momennya adalah $y_p - y_{\text{engsel}}$ [S1].</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh sudut kemiringan terhadap pergeseran pusat tekanan</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa pintu landai memiliki momen lebih seimbang dibanding pintu curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan nilai $y_p - y_c$ pada berbagai sudut $\theta$ untuk ukuran pintu dan kedalaman tepi atas tetap [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Saat sudut $\theta$ diperkecil, $y_c$ membesar tajam sehingga jarak eksentrisitas $y_p - y_c = I_c/(y_c A)$ mengecil; arti fisis: tekanan makin seragam di sepanjang bidang saat mendekati horizontal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$e = y_p - y_c = \frac{I_c}{y_c A}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perbandingan: (1) tetapkan luas $A$ dan momen inersia $I_c$ tetap; (2) hitung $y_c$ pada $\theta = 90^\circ, 60^\circ, 30^\circ$; (3) amati bahwa semakin kecil $\theta$, semakin kecil $e$ mendekati nol [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pintu subbab A ($s = 1{,}0\text{ m}$), pada $\theta = 90^\circ$ ($y_c = 2{,}50\text{ m}$) diperoleh $e = 0{,}300\text{ m}$; pada $\theta = 60^\circ$ ($y_c = 2{,}655\text{ m}$) diperoleh $e = 0{,}282\text{ m}$; saat $\theta \to 0^\circ$ (horizontal), $e \to 0$. Latihan: buktikan nilai $e$ pada $\theta = 30^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila permukaan pintu sebagian muncul di atas permukaan bebas air [S1].</p>
  <h4>Keterkaitan</h4><p>Membantu intuisi mekanik sebelum pendalaman Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa semakin miring sebuah pintu semakin jauh titik kerja gaya bergeser ke tepi bawah [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan kasus pintu air sebagian terendam</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan menghitung luas pintu kering sebagai bagian terbebani fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membatasi batas integrasi $A$ dan $I_c$ hanya pada *bagian bidang yang basah/terendam fluida* [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Identifikasi garis air di atas pintu; penentuan panjang terendam $L_{\text{basah}}$; untuk persegi panjang yang menyentuh permukaan bebas, $y_c = L_{\text{basah}}/2$ dan $y_p = \frac{2}{3} L_{\text{basah}}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$A_{\text{basah}} = b \cdot L_{\text{basah}}$, $y_p = \frac{2}{3} L_{\text{basah}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) tandai segmen pintu yang berada di bawah muka air; (2) abaikan segmen kering di atas air; (3) hitung $A, h_c, I_c$ eksklusif dari geometri basah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu miring $45^\circ$ sepanjang $5\text{ m}$ hanya terendam sejauh $L_{\text{basah}} = 3{,}0\text{ m}$ dari dasar. Gaya air hanya bekerja pada panjang $3{,}0\text{ m}$ tersebut dengan titik kerja $2{,}0\text{ m}$ dari permukaan air sepanjang bidang miring. Latihan: sebutkan jarak $y_p$ dari tepi bawah pintu.</p>
  <h4>Batas Cakupan</h4><p>Asumsi permukaan air tenang tanpa riak gelombang dinamis [S2].</p>
  <h4>Keterkaitan</h4><p>Mengantar langsung ke bahasan khusus pusat tekanan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang pintu kering ke dalam perhitungan luas $A$ sehingga $F_R$ menjadi terlalu besar [S1].</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Pusat Tekanan dan Momen Inersia Bidang Datar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perhitungan eksak titik kerja gaya resultan hidrostatik (pusat tekanan) menggunakan momen inersia bidang dan teorema sumbu sejajar.</p>
  <details>
  <summary><h3>A. Penurunan lokasi pusat tekanan (y_p) dengan momen pertama & kedua</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa pusat tekanan selalu berada di bawah titik berat (*centroid*) bidang datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan dan menggunakan rumus $y_p = y_c + \frac{I_{xx,c}}{y_c A}$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Syarat kesamaan momen: $y_p F_R = \int y\,p\,dA = \rho g \sin\theta \int y^2\,dA$; penerapan teorema sumbu sejajar $I_{xx,O} = I_{xx,c} + y_c^2 A$; pembuktian bahwa $I_{xx,c}/(y_c A) > 0$ selalu [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Koordinat pusat tekanan $y_p$ sepanjang sumbu miring, momen inersia sentroidal $I_{xx,c}$ ($\text{m}^4$), dan jarak eksentrisitas $e = y_p - y_c$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung $A$ dan $y_c$; (2) ambil rumus $I_{xx,c}$ terhadap sumbu horizontal yang melewati *centroid*; (3) substitusi ke $y_p = y_c + I_{xx,c}/(y_c A)$; (4) verifikasi $y_p > y_c$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pintu vertikal Bab 8B ($b = 2\text{ m}, h = 3\text{ m}, A = 6\text{ m}^2, h_c = 2{,}50\text{ m}$): $I_{xx,c} = 2 \times 3^3/12 = 4{,}50\text{ m}^4$, sehingga $y_p = 2{,}50 + 4{,}50/(2{,}50 \times 6{,}00) = 2{,}8000\text{ m}$ ($0{,}30\text{ m}$ di bawah *centroid*). Latihan: hitung $y_p$ jika tepi atas menyentuh permukaan air ($h_c = 1{,}50\text{ m}$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada fluida tak termampatkan homogen dengan tekanan permukaan bebas seragam [S1].</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada perhitungan pintu bendung Bab 11C dan pengantar stabilitas Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung $I_{xx,c}$ menggunakan lebar dan tinggi yang tertukar ($h b^3/12$ alih-alih $b h^3/12$) [S1].</p>
  </details>

  <details>
  <summary><h3>B. Momen inersia sentroidal untuk geometri standar</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan cepat bentuk penampang pintu dan dinding yang paling umum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dan menghitung $I_{xx,c}$ untuk persegi panjang, segitiga, lingkaran, dan setengah lingkaran [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Persegi panjang: $bh^3/12$; segitiga: $bh^3/36$; lingkaran: $\pi R^4/4 = \pi D^4/64$; setengah lingkaran terhadap sumbu sentroidal horizontal: $0{,}1098 R^4$; perbandingan sensitivitas terhadap pangkat 3/4 dimensi vertikal [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$I_{xx,c}$ ($\text{m}^4$) selalu diambil terhadap sumbu horizontal melalui *centroid* penampang [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemilihan: (1) identifikasi bentuk bidang datar basah; (2) pastikan dimensi yang dipangkatkan 3 adalah tinggi sejajar sumbu-$y$ miring; (3) periksa satuan akhir $\text{m}^4$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu tutup lingkaran berdiameter $D = 2{,}0\text{ m}$ ($R = 1{,}0\text{ m}$) memiliki $I_{xx,c} = \pi(1)^4/4 = 0{,}7854\text{ m}^4$. Bila pusatnya di kedalaman $4{,}0\text{ m}$, eksentrisitasnya adalah $e = 0{,}7854/(4{,}0 \times \pi) = 0{,}0625\text{ m}$. Latihan: hitung $I_{xx,c}$ segitiga dengan alas $b = 2\text{ m}$ dan tinggi $h = 3\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Untuk bentuk komposit gabungan (mis. persegi + setengah lingkaran), gunakan penjumlahan teorema sumbu sejajar [S2].</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung pada perhitungan pusat tekanan di Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus $\pi R^4/8$ (momen inersia terhadap diameter) alih-alih $0{,}1098 R^4$ (terhadap *centroid*) untuk setengah lingkaran [S1].</p>
  </details>

  <details>
  <summary><h3>C. Pergeseran pusat tekanan pada tangki tertutup bertekanan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis efek penambahan tekanan udara $p_{0,g}$ terhadap posisi titik kerja gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $y_p$ pada dinding tangki bertekanan menggunakan metode kedalaman ekuivalen $h_{\text{eq}}$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Saat tekanan gas $p_{0,g}$ naik sangat besar, komponen seragam mendominasi distribusi segitiga sehingga pusat tekanan bergerak naik mendekati *centroid* ($y_p \to y_c$); integrasi ulang vs metode permukaan virtual [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$y_p = y_{c,\text{eff}} + \frac{I_{xx,c}}{y_{c,\text{eff}} A} - y_{\text{eq}}$ (diukur kembali dari permukaan air nyata) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung $y_{\text{eq}} = p_{0,g}/(\rho g \sin\theta)$; (2) hitung $y_{c,\text{eff}} = y_c + y_{\text{eq}}$; (3) cari $y_{p,\text{eff}}$; (4) kurangi $y_{\text{eq}}$ untuk mengembalikan koordinat ke muka air nyata [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tangki tertutup vertikal Bab 8B dengan tambahan $p_{0,g} = 19{,}62\text{ kPa}$ ($h_{\text{eq}} = 2{,}0\text{ m}$): $h_{c,\text{eff}} = 4{,}50\text{ m}$, eksentrisitas menyusut dari $0{,}300\text{ m}$ menjadi $4{,}50/(4{,}50 \times 6{,}0) = 0{,}1667\text{ m}$. Latihan: hitung besar gaya $F_R$ baru pada kondisi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika sisi luar tangki juga terpapar tekanan luar non-atmosfer (gunakan $\Delta p_0$) [S1].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode *virtual surface* dari Bab 8E.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengurangkan $y_{\text{eq}}$ kembali saat melaporkan kedalaman pusat tekanan relatif terhadap permukaan air nyata [S1].</p>
  </details>

  <details>
  <summary><h3>D. Koordinat lateral pusat tekanan (x_p) untuk bidang asimetris</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi mendatar titik kerja gaya pada bidang yang tidak simetris kiri–kanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat $x_p$ menggunakan *product of inertia* $I_{xy,c}$ pada bidang asimetris [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Untuk bidang yang memiliki sumbu simetri vertikal (persegi, lingkaran, segitiga sama kaki), $I_{xy,c} = 0$ sehingga $x_p = x_c$; untuk segitiga siku-siku atau trapesium miring, $x_p$ bergeser menjauhi sisi dangkal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$x_p = x_c + \frac{I_{xy,c}}{y_c A}$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan: (1) uji apakah bidang simetris terhadap sumbu-$y$ vertikal; (2) jika simetris, langsung tetapkan $x_p = x_c$; (3) jika asimetris, cari $I_{xy,c}$ dari tabel teknik dan hitung $x_p$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pintu segitiga siku-siku alas di bawah dengan puncak di sebelah kiri, tekanan di sisi bawah rata-rata tetap sama kiri-kanan tetapi karena luas di bawah lebih condong ke kanan, *centroid* dan $x_p$ terletak di kanan sumbu tengah. Latihan: sebutkan dua bentuk bidang yang selalu memiliki $I_{xy,c} = 0$.</p>
  <h4>Batas Cakupan</h4><p>Kasus asimetris kompleks biasanya diselesaikan melalui integrasi numerik CAD/FEA [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi penentuan titik kerja vektor gaya dua dimensi $(x_p, y_p)$.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perhitungan $x_p$ pada pintu segitiga siku-siku miring saat menentukan beban torsi batang pengangkat [S2].</p>
  </details>

  <details>
  <summary><h3>E. Implikasi teknik eksentrisitas pada perancangan penyangga dinding</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan posisi pusat tekanan ke penempatan tulang penguat (*stiffener*) tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa penguat horizontal tangki air selalu dipasang lebih rapat di bagian bawah dibanding bagian atas [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Hubungan gaya per satuan lebar dan momen lentur maksimum pada dinding penahan; penempatan *tie-rod* atau pengaku tepat di dekat pusat tekanan ($2/3$ kedalaman dari atas untuk dinding penuh) untuk meminimalkan momen guling [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk dinding vertikal penuh dari permukaan hingga $H$: $F_R/b = \frac{1}{2}\rho g H^2$ bekerja pada $y_p = \frac{2}{3} H$ dari permukaan ($\frac{1}{3} H$ dari dasar) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur desain cepat: (1) hitung tinggi air maksimum $H$; (2) tentukan pusat tekanan $H/3$ di atas dasar; (3) tempatkan sabuk penahan utama atau evaluasi ketebalan dinding bertingkat sesuai tekanan lokal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silo cairan setinggi $6\text{ m}$, tekanan di dasar adalah $58{,}9\text{ kPa}$, sedangkan di kedalaman $2\text{ m}$ hanya $19{,}6\text{ kPa}$. Oleh karena itu, ketebalan pelat baja dan jarak baut flensa dibuat jauh lebih rapat di sepertiga terbawah. Latihan: hitung momen guling di dasar dinding per meter lebar bila $H = 4\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan izin baja dan las mengacu pada standar API 650 / mekanika bahan di luar buku ini [S2].</p>
  <h4>Keterkaitan</h4><p>Membuka pendekatan grafis prisma tekanan pada Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memasang satu balok penyangga di tengah ketinggian dinding ($H/2$) dengan harapan menahan beban tanpa momen guling [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Prisma Tekanan dan Aplikasi Pintu Air Bendung</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan metode visual-geometris prisma tekanan untuk bidang persegi panjang dan menerapkannya pada perancangan pintu air serta bendung.</p>
  <details>
  <summary><h3>A. Konsep prisma tekanan untuk bidang persegi panjang</h3></summary>
  <p><strong>Catatan:</strong> Mengganti perhitungan integral dan momen inersia dengan volume dan titik berat bangun ruang sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar gaya $F_R$ sebagai volume prisma tekanan dan letak garis kerjanya sebagai *centroid* volume prisma tersebut [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Prisma segitiga (ketika tepi atas bidang berada di permukaan air) vs prisma trapesium (ketika terendam penuh, dipecah menjadi balok + prisma segitiga); kesamaan hasil eksak dengan rumus $p_c A$ dan $y_p$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Volume prisma segitiga: $F_R = \frac{1}{2}(\rho g H)(b H)$; prisma trapesium: $F_R = F_{\text{balok}} + F_{\text{segitiga}} = (p_1 b h) + \frac{1}{2}(p_2 - p_1) b h$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian grafis: (1) gambar profil tekanan $p_1$ di tepi atas dan $p_2$ di tepi bawah; (2) pecah trapesium menjadi persegi panjang ($F_1$ di tengah $h/2$) dan segitiga ($F_2$ di $2h/3$ dari atas); (3) jumlahkan gaya dan momen terhadap tepi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pintu vertikal Bab 8B ($b = 2\text{ m}, h = 3\text{ m}, s = 1\text{ m}$): $p_1 = 9{,}81\text{ kPa}$, $p_2 = 39{,}24\text{ kPa}$. Maka $F_1 = 9{,}81 \times 6 = 58{,}86\text{ kN}$ (di $1{,}5\text{ m}$ dari tepi atas) dan $F_2 = 0{,}5(29{,}43)(6) = 88{,}29\text{ kN}$ (di $2{,}0\text{ m}$ dari tepi atas). Total $= 147{,}15\text{ kN}$ — tepat sama dengan Bab 8B! Latihan: hitung $y_p$ dari rasio momen kedua komponen.</p>
  <h4>Batas Cakupan</h4><p>Metode prisma tekanan praktis hanya untuk bidang persegi panjang berlebar konstan $b$ [S1][S4].</p>
  <h4>Keterkaitan</h4><p>Memverifikasi hasil rumus analitik Bab 8B dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Memaksa memakai volume prisma sederhana pada pintu berbentuk lingkaran atau segitiga [S1].</p>
  </details>

  <details>
  <summary><h3>B. Analisis stabilitas guling dan geser dinding bendung gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan gaya hidrostatik pada pemeriksaan keamanan bendung beton penahan air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung faktor keamanan terhadap guling (*overturning*) dan geser (*sliding*) pada bendung gravitasi sederhana [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Gaya yang bekerja: gaya air horizontal $F_H$, gaya angkat bawah (*uplift pressure*) konseptual, berat beton $W$, dan gaya gesek dasar $\mu N$; rasio momen penahan terhadap momen guling [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$FS_{\text{guling}} = \frac{\sum M_{\text{penahan}}}{\sum M_{\text{guling}}}$, $FS_{\text{geser}} = \frac{\mu (W - F_{\text{uplift}})}{F_H}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pemeriksaan bendung: (1) hitung $F_H$ dan titik kerjanya ($H/3$ dari dasar); (2) hitung berat penampang beton per meter lebar beserta pusat massanya; (3) periksa momen terhadap ujung kaki depan (*toe*); (4) hitung kedua faktor keamanan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bendung beton dengan berat $W = 400\text{ kN/m}$ (pusat massa $2{,}0\text{ m}$ dari *toe*) menahan air yang memberi $F_H = 120\text{ kN/m}$ (tinggi $2{,}0\text{ m}$ dari *toe*). Tanpa *uplift* dan $\mu = 0{,}5$, diperoleh $FS_{\text{guling}} = 800/240 = 3{,}33$ dan $FS_{\text{geser}} = 200/120 = 1{,}67$. Latihan: apa dampak masuknya tekanan rembesan *uplift* $100\text{ kN/m}$ di dasar bendung?</p>
  <h4>Batas Cakupan</h4><p>Analisis geoteknik stabilitas lereng dan rembesan Darcy dibahas pada rumpun Teknik Sipil [S2].</p>
  <h4>Keterkaitan</h4><p>Menerapkan momen prisma segitiga langsung pada struktur penahan air nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gaya *uplift* bawah bendung beton di atas tanah berpori saat mengevaluasi faktor keamanan [S1].</p>
  </details>

  <details>
  <summary><h3>C. Desain pintu air berengsel dan gaya aktuator pembuka</h3></summary>
  <p><strong>Catatan:</strong> Menentukan gaya tarik kabel atau dorong batang untuk membuka pintu air berengsel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya minimum $P$ yang diperlukan untuk mulai membuka pintu air saat muka air mencapai batas desain [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Keseimbangan statis tepat saat pintu lepas dari tumpuan (*impending motion*, gaya reaksi tumpuan $R_{\text{stop}} = 0$); perbandingan keuntungan letak engsel di atas vs di tengah/bawah (*automatic tilting gate*) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\sum M_{\text{engsel}} = F_R d_R - P d_P = 0$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) gambar DBB pintu dengan tumpuan yang baru lepas ($R = 0$); (2) hitung $F_R$ dan $y_p$; (3) ambil momen terhadap engsel untuk mendapatkan $P$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu air vertikal tinggi $2\text{ m}$, lebar $1\text{ m}$, berengsel di atas ($s = 0$). Gaya air $F_R = 19{,}62\text{ kN}$ bekerja di $y_p = 1{,}333\text{ m}$ dari engsel. Gaya horizontal minimum di tepi bawah ($2\text{ m}$ dari engsel) agar pintu tertutup adalah $P = 19{,}62 \times 1{,}333 / 2 = 13{,}08\text{ kN}$. Latihan: jika pintu dipasang engsel di *bawah*, di mana tumpuan penghenti sebaiknya diletakkan?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung torsi poros motor listrik atau silinder hidrolik penggerak pintu [S2].</p>
  <h4>Keterkaitan</h4><p>Menyatukan analisis momen Bab 9C dan prisma tekanan subbab A.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan gaya reaksi tumpuan saat pintu mulai terangkat, padahal secara definisi saat mulai membuka gaya kontaknya nol [S1].</p>
  </details>

  <details>
  <summary><h3>D. Pintu air otomatis pelepas banjir (tipping/tilt gate)</h3></summary>
  <p><strong>Catatan:</strong> Merancang pintu yang membuka sendiri ketika tinggi muka air melampaui ambang aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan posisi engsel kritis agar pintu terbuka otomatis tepat pada tinggi muka air target $H_{\text{kritis}}$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Prinsip engsel di $H/3$ dari dasar: ketika muka air $< H$, pusat tekanan di bawah engsel (momen menutup); saat muka air $> H$, pusat tekanan naik di atas engsel (momen membuka otomatis tanpa daya listrik) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat ambang kritis: $y_{\text{engsel}} = y_p(H_{\text{kritis}})$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan letak engsel: (1) tetapkan tinggi muka air puncak yang diizinkan $H_{\text{kritis}}$; (2) hitung pusat tekanan $y_p$ pada kondisi tersebut; (3) tempatkan sumbu engsel tepat di posisi $y_p$ (atau sedikit di atas untuk margin) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pintu bendung persegi panjang setinggi $3{,}0\text{ m}$, agar pintu mulai terbuka sendiri saat air tepat mencapai tepi atasnya, engsel ditempatkan tepat $1{,}0\text{ m}$ dari dasar pintu. Latihan: mengapa pintu *tilt gate* tidak membuka saat tinggi air baru $2{,}0\text{ m}$?</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan momen gesekan poros dan berat tak simetris daun pintu [S2].</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung pergeseran lokasi pusat tekanan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Memasang engsel tepat di titik berat pintu ($H/2 = 1{,}5\text{ m}$) yang membuat pintu terus membuka meski air masih rendah [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan metode analitik versus prisma tekanan</h3></summary>
  <p><strong>Catatan:</strong> Memandu pemilihan metode penyelesaian tercepat pada soal maupun rekayasa lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memutuskan kapan memakai rumus $y_p = y_c + I_c/(y_c A)$ dan kapan memakai pemecahan volume prisma tekanan [S1].</p>
  <h4>Poin bahasan</h4><p>Kelebihan prisma tekanan (intuitif, minim risiko salah rumus $I_c$ untuk persegi panjang); keunggulan rumus analitik (berlaku universal untuk segala bentuk bidang datar dan miring) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Pemetaan: persegi panjang $\to$ keduanya ekuivalen; lingkaran/segitiga/poligon $\to$ wajib analitik [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi silang: pada perhitungan desain kritis pintu persegi panjang, hitung $F_R$ dengan rumus analitik lalu cek ulang dengan volume prisma tekanan untuk memastikan konsistensi angka [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Bab 11A, kedua metode menghasilkan angka identik $147{,}150\text{ kN}$ hingga tiga angka desimal. Latihan: sebutkan satu kasus di mana prisma tekanan jauh lebih cepat digunakan di lapangan.</p>
  <h4>Batas Cakupan</h4><p>Berakhir pada bidang datar; permukaan lengkung dibahas mulai Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian Bab 8–11 tentang gaya pada permukaan datar.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan tinggi prisma tekanan dengan luas permukaan saat mengerjakan pintu berbentuk miring [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Gaya Hidrostatik pada Permukaan Melengkung — Komponen Horizontal & Vertikal</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode pemisahan komponen gaya hidrostatik pada dinding tangki melengkung, pintu radial (Tainter), dan kubah terendam.</p>
  <details>
  <summary><h3>A. Komponen horizontal gaya pada permukaan melengkung</h3></summary>
  <p><strong>Catatan:</strong> Menyederhanakan lengkungan rumit menjadi proyeksi bidang datar vertikal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung magnitudo dan garis kerja komponen horizontal $F_H$ pada permukaan melengkung sembarang [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Metode volume kontrol fluida: keseimbangan gaya horizontal memaksa $F_H$ sama persis dengan gaya hidrostatik pada **proyeksi vertikal** permukaan melengkung tersebut; garis kerja berada di pusat tekanan proyeksi vertikalnya [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_H = \rho g h_{c,\text{proj}} A_{\text{proj}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) proyeksikan dinding melengkung ke bidang datar vertikal imajiner; (2) hitung luas $A_{\text{proj}}$ dan kedalaman titik beratnya; (3) hitung $F_H$ dan $y_p$ tepat seperti Bab 8B & 10A [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pintu seperempat lingkaran berjari-jari $R = 2{,}0\text{ m}$ dan lebar $b = 3{,}0\text{ m}$ dengan tepi atas tepat di permukaan air, proyeksi vertikalnya adalah persegi panjang $2{,}0 \times 3{,}0\text{ m}^2$ ($h_c = 1{,}0\text{ m}$), sehingga $F_H = 1000 \times 9{,}81 \times 1{,}0 \times 6{,}0 = 58{,}860\text{ kN}$. Latihan: di kedalaman berapa garis kerja $F_H$ bekerja?</p>
  <h4>Batas Cakupan</h4><p>Berlaku bila fluida diam di salah satu sisi dan sisi lain bertekanan atmosfer seragam [S1].</p>
  <h4>Keterkaitan</h4><p>Dipasangkan dengan komponen vertikal $F_V$ pada subbab B untuk mencari resultan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan panjang busur lengkung ($\frac{\pi}{2} R$) alih-alih proyeksi tinggi vertikal ($R$) saat menghitung $A_{\text{proj}}$ [S1].</p>
  </details>

  <details>
  <summary><h3>B. Komponen vertikal gaya: berat kolom fluida di atas permukaan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $F_V$ sebagai berat volume fluida nyata atau imajiner hingga permukaan bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan besar dan arah (ke bawah atau ke atas) komponen vertikal $F_V$ pada permukaan melengkung [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Aturan fluida di atas permukaan (menekan **ke bawah** sebesar berat fluida nyata di antara kurva dan permukaan bebas); aturan fluida di bawah permukaan (mendorong **ke atas** sebesar berat volume fluida *imajiner* sampai elevasi permukaan bebas) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_V = \rho g V_{\text{fluida}}$ bekerja tepat melalui titik berat volume ($\bar{x}$) fluida tersebut [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) arsir daerah vertikal tepat di antara kurva lengkung dan garis permukaan bebas; (2) pisahkan ke bentuk geometri standar (persegi panjang + seperempat lingkaran); (3) hitung volume total $V$ dan kalikan dengan $\rho g$; (4) tentukan arah dorong (atas vs bawah) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan seperempat lingkaran subbab A ($R = 2{,}0\text{ m}, b = 3{,}0\text{ m}$), bila air mengisi ruang di atas kurva: $V = (\pi R^2/4) b = 3\pi \approx 9{,}4248\text{ m}^3$, sehingga $F_V = 1000 \times 9{,}81 \times 9{,}4248 = 92{,}457\text{ kN}$ menekan ke bawah. Latihan: bagaimana besar dan arah $F_V$ bila air justru berada di *bawah* kurva?</p>
  <h4>Batas Cakupan</h4><p>Jika terdapat tekanan gas $p_{0,g}$ di atas permukaan bebas, naikkan batas atas volume hingga permukaan virtual $h_{\text{eq}}$ [S1].</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung mengapa kapal atau benda terendam menerima gaya angkat (Bab 14A).</p>
  <h4>Kesalahan umum</h4><p>Salah menetapkan tanda arah $F_V$ ke bawah ketika fluida sebenarnya mendorong kurva dari sisi bawah [S1].</p>
  </details>

  <details>
  <summary><h3>C. Garis kerja komponen vertikal (centroid volume komposit)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan posisi horizontal gaya $F_V$ untuk menghitung momen guling dan reaksi tumpuan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koordinat titik berat gabungan $\bar{x}$ dari volume fluida yang terdiri atas beberapa sub-bangun [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rumus rata-rata berbobot volume: $\bar{x} = (\sum x_i V_i) / (\sum V_i)$; koordinat sentroid seperempat lingkaran $4R/(3\pi)$ dari tepi siku [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\bar{x} = \frac{x_1 V_1 + x_2 V_2}{V_1 + V_2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) tetapkan sumbu acuan $x = 0$ di tepi vertikal kurva; (2) hitung luas penampang $A_i$ dan jarak sentroid $x_i$ tiap sub-bangun; (3) terapkan rumus rata-rata berbobot [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada seperempat lingkaran subbab B ($R = 2{,}0\text{ m}$), posisi sentroid volume terhadap tepi pusat lingkaran adalah $\bar{x} = 4(2{,}0)/(3\pi) \approx 0{,}8488\text{ m}$. Latihan: hitung $\bar{x}$ bila kurva terletak $1{,}5\text{ m}$ di bawah permukaan air sehingga terdapat tambahan persegi panjang di atasnya.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku jika massa jenis fluida homogen di seluruh volume tersebut [S1].</p>
  <h4>Keterkaitan</h4><p>Digunakan saat menghitung momen terhadap baut atau poros pintu radial pada Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengambil titik tengah rentang horizontal ($R/2$) alih-alih $4R/(3\pi)$ untuk seperempat lingkaran [S1].</p>
  </details>

  <details>
  <summary><h3>D. Kasus permukaan melengkung tertutup (silinder & bola penuh)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan pembatalan komponen horizontal dan munculnya gaya apung bersih dari selisih $F_{V,\text{atas}}$ dan $F_{V,\text{bawah}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa selisih gaya vertikal pada permukaan atas dan bawah silinder terendam sama dengan berat fluida yang dipindahkan [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Simetri kiri–kanan membatalkan $F_H$; $F_V$ bawah (ke atas) dikurangi $F_V$ atas (ke bawah) menyisakan tepat berat volume silinder fluida $= \rho g V_{\text{benda}}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{bersih,V}} = F_{V,\text{bawah}} - F_{V,\text{atas}} = \rho g V_{\text{terendam}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis: (1) tinjau setengah bagian atas dan setengah bagian bawah secara terpisah; (2) hitung volume masing-masing hingga permukaan bebas; (3) kurangkan volume bawah dengan volume atas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bola baja terendam penuh di air, volume di bawah permukaan bawah dikurangi volume di atas permukaan atas tepat sama dengan volume bola ($\frac{4}{3}\pi R^3$). Latihan: bagaimana jika bagian bawah bola bertumpu rapat di dasar tangki berlumpur tanpa celah air?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada benda yang seluruh bagian bawahnya bersentuhan dengan fluida bebas [S4].</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti langsung bagi hukum Archimedes pada Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Melupakan kontak rapat di dasar wadah sehingga tetap menghitung gaya apung penuh pada benda yang melekat kedap di dasar [S4].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan aturan fluida imajiner saat kurva menghadap ke bawah</h3></summary>
  <p><strong>Catatan:</strong> Menghindari keraguan ketika tidak ada air nyata tepat di atas kurva lengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung $F_V$ pada atap tangki melengkung atau pintu radial dengan metode penggantian fluida imajiner [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Prinsip bahwa distribusi tekanan sepanjang kurva bergantung hanya pada posisi dan kedalaman, bukan apakah sisi atas diisi udara atau air; mengganti sisi bawah dengan volume imajiner ke atas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{V,\text{atas}} = \rho g V_{\text{imajiner}}$ mengarah **ke atas** [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan: (1) bayangkan kurva ditempati air di atasnya pada tekanan sama; (2) hitung berat volume itu; (3) balik arah panah menjadi **ke atas** karena fluida nyata menekan dari bawah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Atap kubah tangki minyak yang terisi penuh mendorong kubah ke atas sebesar berat minyak imajiner yang mengisi ruang antara permukaan kubah dan elevasi pipa *vent*. Latihan: gambarkan daerah arsir imajiner untuk pintu gerbang berbentuk busur melengkung ke atas.</p>
  <h4>Batas Cakupan</h4><p>Asumsi gas di balik kubah berada pada tekanan atmosfer luar [S1].</p>
  <h4>Keterkaitan</h4><p>Membuka sintesis resultan gaya dan garis kerja Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira $F_V = 0$ hanya karena tidak terdapat fluida cair secara fisik di atas permukaan lengkung tersebut [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Resultan Gaya dan Garis Kerja pada Dinding Melengkung</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan komponen $F_H$ dan $F_V$ menjadi satu vektor resultan $F_R$ serta memanfaatkan sifat geometri lingkaran pada pintu radial (Tainter).</p>
  <details>
  <summary><h3>A. Magnitudo dan sudut vektor resultan (F_R dan alpha)</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan kedua komponen ortogonal menjadi satu vektor gaya tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung besar resultan $F_R = \sqrt{F_H^2 + F_V^2}$ dan sudut kemiringan $\alpha = \arctan(F_V/F_H)$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rumus Pythagoras dan trigonometri; penentuan kuadran arah vektor berdasarkan tanda fisik $F_H$ (kiri/kanan) dan $F_V$ (atas/bawah) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_R = \sqrt{F_H^2 + F_V^2}$, $\alpha = \arctan\left(\frac{|F_V|}{|F_H|}\right)$ terhadap horizontal [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) pastikan kedua komponen $F_H$ dan $F_V$ sudah benar satuan dan arahnya; (2) hitung $F_R$; (3) hitung sudut $\alpha$ terhadap garis horizontal dan gambar panah pada kuadran yang benar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan seperempat lingkaran Bab 12A–B ($F_H = 58{,}860\text{ kN}$ ke kanan, $F_V = 92{,}457\text{ kN}$ ke bawah): $F_R = \sqrt{58{,}860^2 + 92{,}457^2} = 109{,}603\text{ kN}$ pada sudut $\alpha = \arctan(92{,}457/58{,}860) = 57{,}52^\circ$ di bawah horizontal. Latihan: tentukan kuadran vektor jika air menekan dari sisi kanan-bawah.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk gaya pada kurva dua dimensi berlebar konstan $b$ [S1].</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung hasil Bab 12A dan 12B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan $F_H + F_V$ secara skalar alih-alih menggunakan akar jumlah kuadrat [S1].</p>
  </details>

  <details>
  <summary><h3>B. Sifat istimewa garis kerja pada permukaan berbentuk busur lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan geometri radial untuk menyederhanakan analisis momen pintu lengkung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa garis kerja resultan $F_R$ pada busur lingkaran **selalu melewati titik pusat lingkaran** [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Setiap elemen gaya tekanan $d\mathbf{F}$ selalu tegak lurus dinding, sehingga seluruhnya berarah radial menuju pusat kelengkungan $O$; akibatnya momen total gaya tekanan hidrostatik terhadap titik pusat $O$ selalu **nol** [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_O = \int (\mathbf{r} \times d\mathbf{F}) = 0$ untuk seluruh permukaan busur berpusat di $O$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi: (1) gunakan sifat ini untuk langsung membuang perhitungan $y_p$ dan $\bar{x}$ ketika engsel pintu berada tepat di pusat busur; (2) hitung momen gaya penahan pintu hanya terhadap berat sendiri daun pintu [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pintu seperempat lingkaran subbab A ($R = 2{,}0\text{ m}$), bila engsel berada di pusat lingkaran $O$, gaya air $109{,}603\text{ kN}$ menghasilkan momen **nol** terhadap engsel — keuntungan besar desain pintu air bendung! Latihan: periksa dengan menghitung $F_H(2R/3) - F_V(4R/3\pi)$ untuk membuktikan hasilnya nol.</p>
  <h4>Batas Cakupan</h4><p>Berlaku khusus pada bentuk busur lingkaran penuh/sebagian, tidak pada parabola atau elips [S1].</p>
  <h4>Keterkaitan</h4><p>Menjelaskan prinsip efisiensi hidrolik pintu *Tainter* pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Tetap menghitung momen air sebesar $F_R \cdot R$ terhadap engsel pusat busur lingkaran [S1].</p>
  </details>

  <details>
  <summary><h3>C. Pintu radial (Tainter gate) pada bendung modern</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan sifat momen nol untuk merancang pintu bendung berkapasitas besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis gaya angkat yang dibutuhkan pada pintu *Tainter* beserta keunggulan strukturalnya dibanding pintu datar geser [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Konstruksi daun pintu melengkung dengan lengan penyangga menuju satu poros (*trunnion pin*) di pusat busur; hampir tidak ada beban gesekan air terhadap momen putar poros; gaya pengangkat cukup melawan berat pintu dan gesekan *pin/seal* [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{angkat}} \cdot d_{\text{angkat}} = W_{\text{pintu}} \cdot d_W + M_{\text{gesek,pin}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perancangan konseptual: (1) letakkan poros *trunnion* tepat di titik pusat jari-jari daun pintu; (2) hitung beban aksial pada lengan penyangga sebesar $F_R$; (3) ukuran mekanisme pengangkat ditentukan terutama oleh berat sendiri pintu [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pintu datar memerlukan gaya ribuan kN untuk melawan gesekan air saat dibuka, pintu *Tainter* hanya membutuhkan daya motor pengangkat beberapa kali lebih kecil karena resultan air diteruskan murni sebagai beban tekan ke poros *trunnion*. Latihan: sebutkan komponen pintu *Tainter* yang wajib menahan seluruh $109{,}6\text{ kN}$ pada contoh subbab A.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain tekuk (*buckling*) lengan baja atau getaran aliran di bawah pintu [S2].</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan sifat momen nol subbab B pada sistem mekanik nyata.</p>
  <h4>Kesalahan umum</h4><p>Melupakan gaya beban tekan aksial total $F_R$ saat merancang kekuatan poros dan jangkar beton *trunnion* [S1].</p>
  </details>

  <details>
  <summary><h3>D. Gaya pengikat pada tangki bertekanan silinder dan bola</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gaya hidrostatik dinding lengkung dengan tegangan melingkar (*hoop stress*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya total yang mencoba membelah belahan dinding silinder melengkung oleh tekanan statis seragam [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Proyeksi vertikal/diametral sebuah setengah silinder adalah persegi panjang $D \times L$; gaya pembelah $F_H = p D L$; pembagian rata ke dua ketebalan dinding ($2 t L$) menghasilkan tegangan keliling $p r / t$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{belah}} = p D L$ dan tegangan keliling dinding tipis $\sigma_h = \frac{p r}{t}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penurunan cepat: (1) potong silinder memanjang melewati sumbu; (2) hitung gaya proyeksi $F_H = p (2r L)$; (3) seimbangkan dengan gaya tarik dua dinding $2 \sigma_h t L$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pipa baja berdiameter $D = 0{,}5\text{ m}$ tebal $t = 5\text{ mm}$ yang menahan air bertekanan $1{,}0\text{ MPa}$ memikul gaya belah $500\text{ kN}$ per meter panjang dan tegangan keliling $\sigma_h = 1{,}0 \times 0{,}25 / 0{,}005 = 50\text{ MPa}$. Latihan: mengapa tangki bertekanan tinggi selalu berbentuk silinder atau bola?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada bejana dinding tipis ($r/t \ge 10$); analisis bejana dinding tebal mengikuti elastisitas Lamé [S2].</p>
  <h4>Keterkaitan</h4><p>Menautkan hidrostatika fluida ke mekanika kekuatan material.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan keliling setengah lingkaran ($\pi r$) alih-alih diameter ($2r$) saat menghitung gaya pembelah silinder [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan verifikasi silang pada permukaan lengkung</h3></summary>
  <p><strong>Catatan:</strong> Menjaga ketelitian saat menganalisis dinding kurva berlapis atau berbentuk gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan audit mandiri empat langkah pada setiap soal dinding melengkung [S1].</p>
  <h4>Poin bahasan</h4><p>Pengecekan konsistensi: (1) proyeksi vertikal $F_H$ benar; (2) arsir volume $F_V$ mencapai permukaan bebas/virtual; (3) arah kuadran $F_R$ logis secara fisik; (4) momen terhadap pusat busur lingkaran sama dengan nol [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar periksa: $F_H$, $F_V$, $(y_p, \bar{x})$, dan $F_R(\alpha)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: periksa apakah arah panah resultan masuk tegak lurus menembus dinding dari sisi fluida menuju sisi udara [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kurva berbentuk seperempat lingkaran dengan fluida di atas-kiri, panah $F_R$ wajib menunjuk ke bawah-kanan ($57{,}52^\circ$) melewati titik pusat lengkung. Latihan: sebutkan penyebab tersering ketidaksesuaian nilai $F_H(y_p - y_O) \neq F_V(\bar{x} - x_O)$.</p>
  <h4>Batas Cakupan</h4><p>Berakhir pada struktur dinding lengkung statis.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian gaya dinding dan membuka bagian gaya apung pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi kuadran arah panah saat menyelesaikan soal yang memiliki fluida di sisi dalam kurva cekung [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Hukum Archimedes dan Gaya Apung (Buoyancy)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas gaya dorong ke atas pada benda terendam maupun terapung beserta syarat keseimbangan berat benda terhadap fluida yang dipindahkan.</p>
  <details>
  <summary><h3>A. Pernyataan hukum Archimedes dan pusat apung (center of buoyancy)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sumber gaya apung sebagai resultan bersih tekanan hidrostatik di sekeliling benda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyatakan hukum Archimedes secara matematis dan menentukan lokasi pusat apung $B$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Bukti dari perbedaan tekanan sisi atas dan sisi bawah benda terendam; gaya apung $F_B = \rho_f g V_{\text{disp}}$; titik kerja tepat di **titik berat volume fluida yang dipindahkan** (*center of buoyancy*, $B$) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_B = \rho_f g V_{\text{disp}}$ (N), dengan $\rho_f$ massa jenis fluida dan $V_{\text{disp}}$ volume terendam [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) tentukan apakah benda terendam penuh atau sebagian; (2) hitung volume terendam $V_{\text{disp}}$; (3) kalikan dengan berat spesifik fluida $\rho_f g$ (bukan $\rho_{\text{benda}}$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Balok kayu berukuran $0{,}6 \times 0{,}4 \times 0{,}5\text{ m}$ ($V = 0{,}120\text{ m}^3$) dengan $SG = 0{,}65$ memiliki berat $W = 650 \times 9{,}81 \times 0{,}120 = 765{,}18\text{ N}$. Saat terapung di air, volume terendamnya adalah $0{,}65 \times 0{,}120 = 0{,}078\text{ m}^3$ (kedalaman terendam $d = 0{,}325\text{ m}$). Latihan: hitung gaya tekan ke bawah yang dibutuhkan agar seluruh balok tepat terendam penuh.</p>
  <h4>Batas Cakupan</h4><p>Asumsi fluida diam dan homogen; tidak membahas efek gaya angkat dinamik (*lift*) sayap pesawat [S1].</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembuktian silinder tertutup dari Bab 12D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan massa jenis benda alih-alih massa jenis fluida saat menghitung besar $F_B$ [S1].</p>
  </details>

  <details>
  <summary><h3>B. Syarat terapung, melayang, dan tenggelam</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi nasib benda homogen maupun berongga berdasarkan perbandingan berat jenis rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan $\rho_{\text{rata-rata}}$ benda terhadap $\rho_f$ untuk menentukan fraksi volume terendam [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Tenggelam jika $W > F_{B,\max}$ ($\rho_b > \rho_f$); melayang netral jika $\rho_b = \rho_f$; terapung jika $\rho_b < \rho_f$ dengan fraksi terendam $V_{\text{disp}}/V_b = \rho_b / \rho_f$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi volume terendam: $\frac{V_{\text{disp}}}{V_b} = \frac{\rho_b}{\rho_f} = \frac{SG_b}{SG_f}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penentuan kondisi: (1) hitung massa jenis rata-rata benda (total massa dibagi total volume luar); (2) bandingkan dengan massa jenis fluida; (3) jika terapung, selesaikan $V_{\text{disp}}$ dari $F_B = W$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Es ($SG \approx 0{,}92$) yang mengapung di air laut ($SG \approx 1{,}025$) memiliki fraksi volume terendam sebesar $0{,}92 / 1{,}025 \approx 89{,}8\%$ — hanya sekitar $10\%$ yang muncul di atas permukaan. Latihan: mengapa kapal baja yang memiliki $SG_{\text{baja}} \approx 7{,}85$ tetap dapat terapung?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada benda kaku; tidak mencakup balon gas yang mengembang akibat perubahan tekanan ketinggian [S1].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan sarat air (*draft* $T$) kapal pada Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sebuah kapal tenggelam begitu saja bila terbuat dari bahan bermassa jenis lebih besar dari air tanpa menghitung volume rongga udaranya [S1].</p>
  </details>

  <details>
  <summary><h3>C. Gaya apung pada benda berlapis dua fluida</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus pelampung atau hidrometer yang melayang di batas antarmuka minyak–air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merumuskan keseimbangan berat benda terhadap jumlah dua gaya apung dari masing-masing lapisan fluida [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Volume terendam di fluida atas $V_1$ dan di fluida bawah $V_2$ dengan $V_1 + V_2 = V_b$; keseimbangan $W = (\rho_1 V_1 + \rho_2 V_2) g$; prinsip kerja hidrometer [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho_b V_b = \rho_1 V_1 + \rho_2 V_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) tentukan apakah benda terendam penuh dalam gabungan dua fluida; (2) substitusi $V_2 = V_b - V_1$; (3) selesaikan fraksi $V_1/V_b$ secara aljabar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pelampung ($SG = 0{,}95$) melayang tepat di antarmuka minyak ($SG = 0{,}85$) dan air ($SG = 1{,}00$). Dari $0{,}95 = 0{,}85 f_1 + 1{,}00(1-f_1)$, diperoleh $f_1 = 0{,}333$ ($33{,}3\%$ terendam di minyak dan $66{,}7\%$ di air). Latihan: hitung posisi jika $SG_{\text{pelampung}} = 0{,}90$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi kedua fluida tidak saling larut dan batas antarmuka rata [S1].</p>
  <h4>Keterkaitan</h4><p>Menggabungkan konsep fluida berlapis Bab 3D dengan hukum Archimedes.</p>
  <h4>Kesalahan umum</h4><p>Menghitung gaya apung hanya dari fluida bawah padahal sebagian benda berada di fluida atas yang bermassa jenis signifikan [S1].</p>
  </details>

  <details>
  <summary><h3>D. Pengukuran berat jenis benda padat dengan penimbangan terendam</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan hukum Archimedes untuk laboratorium penentuan massa jenis padatan tak beraturan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung massa jenis benda dari selisih berat di udara ($W_u$) dan berat terendam di air ($W_a$) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Prinsip tegangan tali $T = W_u - F_B$; tidak perlu mengukur volume benda bergeometri rumit secara manual; ketelitian timbangan [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$SG_b = \frac{W_u}{W_u - W_a}$ (bila diuji di air murni) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji laboratorium: (1) timbang benda kering di udara ($W_u$); (2) gantung benda terendam penuh dalam air tanpa menyentuh dinding/dasar ($W_a$); (3) hitung $SG_b = W_u/(W_u - W_a)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah komponen logam cor memiliki berat di udara $50{,}0\text{ N}$ dan terbaca $43{,}6\text{ N}$ saat terendam penuh di air. Maka $SG = 50{,}0 / (50{,}0 - 43{,}6) = 7{,}81$ (indikasi baja). Latihan: jika muncul gelembung udara menempel pada benda saat ditimbang terendam, apakah $SG$ terhitung lebih besar atau lebih kecil?</p>
  <h4>Batas Cakupan</h4><p>Hanya akurat bila benda kedap air (tidak menyerap air ke pori-pori) [S2].</p>
  <h4>Keterkaitan</h4><p>Menjadi contoh terapan praktis sebelum stabilitas benda Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan benda menyentuh dasar wadah saat penimbangan terendam sehingga $W_a$ terbaca nol [S1].</p>
  </details>

  <details>
  <summary><h3>E. Gaya apung pada atmosfer (balon udara dan gas ringan)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa hukum Archimedes berlaku sama persis untuk benda ringan dalam gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya angkat bersih (*net lift*) balon berisi helium atau udara panas di atmosfer sekitar [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Berat udara sekitar yang dipindahkan $\rho_{\text{udara}} g V$ dikurangi berat gas pengisi $\rho_{\text{gas}} g V$ dan berat kulit/muatan; pengaruh suhu terhadap $\rho_{\text{udara panas}}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_{\text{bersih}} = (\rho_{\text{udara}} - \rho_{\text{gas}}) g V_{\text{balon}} - W_{\text{struktur+muatan}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) hitung $\rho_{\text{udara}}$ pada suhu dan tekanan atmosfer setempat (Bab 4); (2) hitung $\rho_{\text{gas}}$ dalam balon; (3) kalikan selisih dengan $g V_{\text{balon}}$ lalu kurangi berat struktur [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Balon helium bervolume $10\text{ m}^3$ di udara ($\rho = 1{,}2\text{ kg/m}^3$, $\rho_{\text{He}} = 0{,}17\text{ kg/m}^3$) menghasilkan gaya angkat gas bersih sebesar $(1{,}2 - 0{,}17) \times 9{,}81 \times 10 = 101{,}0\text{ N}$ ($\approx 10{,}3\text{ kg}$). Latihan: jelaskan mengapa balon udara panas terus naik hingga mencapai ketinggian setimbang tertentu.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan hambatan aerodinamik saat balon bergerak naik [S2].</p>
  <h4>Keterkaitan</h4><p>Memadukan hidrostatika gas Bab 4 dengan gaya apung Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melupakan pengurangan berat gas pengisi di dalam balon saat menghitung daya angkat muatan maksimum [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Stabilitas Benda Terendam dan Terapung — Pengantar Metasentris</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan syarat agar benda yang miring sedikit oleh gangguan dapat kembali tegak secara stabil, bukan terguling.</p>
  <details>
  <summary><h3>A. Stabilitas benda terendam penuh: posisi G versus B</h3></summary>
  <p><strong>Catatan:</strong> Memahami kriteria sederhana stabilitas pada kapal selam atau pelampung bawah air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kondisi stabil, netral, dan tidak stabil pada benda terendam berdasarkan letak relatif pusat massa ($G$) dan pusat apung ($B$) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Karena benda terendam penuh, bentuk volume yang dipindahkan $V_{\text{disp}}$ tidak berubah saat miring (posisi $B$ tetap); momen pemulih terbentuk hanya bila **$G$ berada di bawah $B$**; tidak stabil bila $G$ di atas $B$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria benda terendam: **stabil** jika $z_G < z_B$, **netral** jika $z_G = z_B$, **tidak stabil** jika $z_G > z_B$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan: (1) hitung koordinat pusat apung $B$ (sentroid geometri luar); (2) hitung pusat massa $G$ (rata-rata berbobot massa tiap komponen termasuk pemberat/*ballast*); (3) bandingkan elevasi keduanya [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kapal selam yang menyelam penuh, pemberat baterai berat dipasang di lambung paling bawah agar pusat massa $G$ selalu berada di bawah pusat apung $B$ sehingga muncul momen pemulih saat miring. Latihan: mengapa kotak kayu homogen yang dipaksa terendam penuh berada pada kondisi stabilitas netral?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada benda kaku tanpa pergeseran beban cair internal (*free surface effect*) [S1].</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan benda terapung pada subbab B–D.</p>
  <h4>Kesalahan umum</h4><p>Mengira benda terapung juga wajib memiliki $G$ di bawah $B$ agar stabil (padahal kapal kargo stabil walau $G$ di atas $B$) [S1].</p>
  </details>

  <details>
  <summary><h3>B. Konsep metasenter (M) dan tinggi metasentris (GM)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa kapal dapat stabil meski pusat massa $G$ berada di atas pusat apung $B$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tinggi metasentris $GM = KB + BM - KG$ untuk benda terapung berpenampang persegi panjang [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Ketika kapal miring sudut kecil $\theta$, bentuk volume air yang dipindahkan bergeser sehingga pusat apung $B$ berpindah ke $B'$; titik potong garis kerja gaya apung baru dengan sumbu simetri disebut **metasenter** ($M$); rumus $BM = I_{\text{wp}} / V_{\text{disp}}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$BM = \frac{I_{\text{wp}}}{V_{\text{disp}}}$ dan $GM = KB + BM - KG$ (m), dengan $I_{\text{wp}}$ momen inersia bidang garis air (*waterplane*) terhadap sumbu oleng [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan GM: (1) tentukan sarat air $T$ dan $KB = T/2$ (untuk ponton persegi panjang); (2) hitung $V_{\text{disp}} = L B T$; (3) hitung $I_{\text{wp}} = L B^3 / 12$ (oleng ke samping); (4) hitung $BM$ lalu $GM = KB + BM - KG$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tongkang persegi panjang berlebar $B = 4{,}0\text{ m}$, panjang $L = 10{,}0\text{ m}$, sarat air $T = 1{,}5\text{ m}$, dan $KG = 1{,}2\text{ m}$ memiliki $KB = 0{,}750\text{ m}$, $I_{\text{wp}} = 10 \times 4^3 / 12 = 53{,}33\text{ m}^4$, $V_{\text{disp}} = 60{,}0\text{ m}^3$, $BM = 0{,}8889\text{ m}$, sehingga $GM = 0{,}750 + 0{,}8889 - 1{,}20 = +0{,}4389\text{ m}$ (stabil!). Latihan: hitung $GM$ untuk oleng memanjang (sumbu lebar $B$).</p>
  <h4>Batas Cakupan</h4><p>Rumus $BM = I/V$ hanya akurat untuk sudut oleng kecil ($\theta \le 10^\circ\text{–}15^\circ$) [S1][S4].</p>
  <h4>Keterkaitan</h4><p>Menjadi tolok ukur analisis momen pemulih pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menukar posisi $L$ dan $B$ pada rumus $I_{\text{wp}} = L B^3/12$ sehingga mengira kapal lebih mudah terbalik memanjang daripada ke samping [S1].</p>
  </details>

  <details>
  <summary><h3>C. Kriteria stabilitas dan momen pemulih sudut kecil</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda nilai $GM$ dengan perilaku kapal saat diterpa ombak kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung lengan pemulih $GZ = GM \sin\theta$ dan momen pemulih $M_R = W \cdot GZ$ serta membedakan kapal kaku vs lembut [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kondisi **stabil** ($GM > 0$, $M$ di atas $G$); **netral** ($GM = 0$); **tidak stabil** ($GM < 0$, terguling); *trade-off* $GM$ besar (sangat stabil tapi oleng cepat dan kasar/*stiff*) vs $GM$ sedang (nyaman/*tender*) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$M_R = W \cdot GM \sin\theta$ (N·m) untuk sudut kecil $\theta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) periksa tanda $GM$; (2) jika positif, hitung momen pemulih pada sudut oleng uji (mis. $\theta = 5^\circ$); (3) tinjau apakah nilai $GM$ berada pada kisaran nyaman dan aman [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tongkang subbab B memiliki berat $W = 60 \times 1000 \times 9{,}81 = 588{,}6\text{ kN}$. Pada sudut oleng $5^\circ$, momen pemulihnya adalah $M_R = 588{,}6 \times 0{,}4389 \sin 5^\circ \approx 22{,}51\text{ kN}\cdot\text{m}$. Latihan: hitung $KG$ maksimum agar tongkang tetap stabil ($GM \ge 0$).</p>
  <h4>Batas Cakupan</h4><p>Stabilitas sudut besar (kurva $GZ$ penuh hingga sudut tenggelam) dibahas pada bidang teknik perkapalan [S2].</p>
  <h4>Keterkaitan</h4><p>Menginterpretasikan nilai numerik $GM$ dari subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semakin besar $GM$ selalu semakin baik bagi kenyamanan penumpang kapal [S1].</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh permukaan bebas cairan dalam tangki (free surface effect)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bahaya kargo cair yang bebas bergerak di dalam lambung kapal atau truk tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara kualitatif dan menghitung penurunan $GM$ akibat pergeseran cairan internal saat benda miring [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Cairan yang mengisi sebagian tangki ikut bergeser ke sisi rendah saat miring sehingga menggeser pusat massa $G$ ke arah miring dan menurunkan $GM_{\text{eff}}$; solusi rekayasa: sekat pemisah memanjang (*longitudinal bulkhead/baffle*) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Koreksi penurunan metasentris: $\Delta GM = \frac{\rho_{\text{cair}} i_{\text{tangki}}}{\rho_{\text{air}} V_{\text{disp}}}$ (dengan $i_{\text{tangki}}$ momen inersia permukaan bebas internal) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi mitigasi: (1) identifikasi tangki yang terisi sebagian (*slack tank*); (2) hitung $\Delta GM$; (3) bagi lebar tangki menjadi $n$ kompartemen bersekat memanjang sehingga total $i$ turun menjadi $1/n^2$ kali semula! [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memasang satu sekat pemisah memanjang di tengah tangki ($n = 2$), koreksi penurunan $GM$ turun drastis menjadi hanya $1/4$ ($25\%$) dari nilai semula! Latihan: berapa penurunan relatif $i_{\text{tangki}}$ jika dipasang dua sekat menjadi 3 kompartemen lebar sama?</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada oleng statis lambat; efek guncangan *sloshing* dinamis berada di luar cakupan hidrostatika [S2].</p>
  <h4>Keterkaitan</h4><p>Menunjukkan mengapa tangki bahan bakar selalu diberi *baffle* internal.</p>
  <h4>Kesalahan umum</h4><p>Memasang sekat *melintang* alih-alih *memanjang* untuk menahan efek permukaan bebas terhadap oleng samping [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas pengantar stabilitas dan rujukan lanjut</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan buku terhadap dinamika kapal dan arsitektur angkatan laut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum perbedaan pengujian stabilitas benda terendam vs terapung serta hal yang diserahkan ke ilmu perkapalan lanjut [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Daftar periksa stabilitas statis: lokasi $G$, lokasi $B$, tinggi $GM$, dan *free surface effect*; hal di luar cakupan: *roll period*, beban gelombang, kurva *righting arm* sudut besar [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Peta keputusan: terendam $\to$ bandingkan $z_G$ vs $z_B$; terapung $\to$ hitung tanda $GM$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi akhir: (1) periksa konsistensi titik referensi (biasanya lunas kapal *Keel*, $K$); (2) pastikan semua satuan panjang dalam meter; (3) periksa keberadaan cairan bebas internal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada balok subbab 14A ($0{,}6 \times 0{,}4 \times 0{,}5\text{ m}$), bila tinggi $0{,}5\text{ m}$ menghadap ke atas dengan lebar $0{,}4\text{ m}$, ia mudah terguling dibanding jika direbahkan pada sisi lebar $0{,}6\text{ m}$. Latihan: hitung perbandingan $I_{\text{wp}}$ antara kedua orientasi balok tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain lambung kapal atau analisis dinamis gelombang laut [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan gaya apung dan membuka fluida dalam percepatan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan titik referensi pengukuran $KG$ dari lunas dengan $KB$ dari permukaan air [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Fluida Diam dalam Percepatan Linier dan Rotasi Benda Tegar</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kasus khusus di mana fluida bergerak bersama wadahnya tanpa ada gerak relatif antar-lapisan fluida (tegangan geser tetap nol).</p>
  <details>
  <summary><h3>A. Konsep gerak benda tegar fluida (tanpa tegangan geser)</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa hukum hidrostatika isotropik tetap berlaku pada tangki yang dipercepat seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menurunkan persamaan umum $\nabla p = \rho(\mathbf{g} - \mathbf{a})$ dari hukum Newton kedua pada elemen fluida [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ketiadaan deformasi relatif antar-partikel fluida membuat $\tau = 0$; percepatan $\mathbf{a}$ bekerja seolah menciptakan medan gravitasi efektif $\mathbf{g}_{\text{eff}} = \mathbf{g} - \mathbf{a}$; bentuk permukaan bebas selalu tegak lurus $\mathbf{g}_{\text{eff}}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\frac{\partial p}{\partial x} = -\rho a_x$, $\frac{\partial p}{\partial y} = -\rho a_y$, $\frac{\partial p}{\partial z} = -\rho(g + a_z)$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) pastikan fluida sudah stabil tanpa riak relatif terhadap wadah; (2) nyatakan komponen percepatan $(a_x, a_y, a_z)$; (3) masukkan ke persamaan gradien tekanan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lift yang dipercepat ke atas dengan $a_z = 2\text{ m/s}^2$, tekanan di dasar gelas air meningkat seolah gravitasi bertambah menjadi $g + a_z = 11{,}81\text{ m/s}^2$. Latihan: apa yang terjadi pada tekanan air di dalam gelas saat lift jatuh bebas ($a_z = -g$)?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fase transien awal ketika fluida bergelombang (*sloshing*) tepat saat tangki mulai dipercepat [S1].</p>
  <h4>Keterkaitan</h4><p>Memperluas persamaan dasar hidrostatika Bab 3A.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat memasukkan percepatan ke bawah ($a_z < 0$) ke dalam suku $(g + a_z)$ [S1].</p>
  </details>

  <details>
  <summary><h3>B. Percepatan linier mendatar dan kemiringan permukaan bebas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut kemiringan cairan di dalam truk tangki atau wadah yang direm/dipercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sudut kemiringan permukaan bebas $\tan\theta = a_x / (g + a_z)$ dan menguji risiko tumpahnya cairan [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Pada garis isobarik ($dp = 0$), $\frac{dz}{dx} = -\frac{a_x}{g + a_z}$; cairan naik di sisi belakang saat dipercepat ke depan dan naik di sisi depan saat direm; titik tumpu kemiringan melewati *centroid* permukaan bebas awal (jika tidak tumpah) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\tan\theta = \frac{a_x}{g + a_z}$, kenaikan/penurunan maksimum tepi $\Delta z = \frac{L}{2}\tan\theta$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) hitung $\tan\theta = a_x/(g+a_z)$; (2) ukur panjang wadah $L$ searah percepatan; (3) periksa apakah tinggi ruang bebas (*freeboard*) lebih besar dari $\Delta z = (L/2)\tan\theta$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki terbuka sepanjang $L = 4\text{ m}$ dipercepat mendatar $a_x = 3{,}0\text{ m/s}^2$ ($a_z = 0$). Sudut permukaan bebas adalah $\theta = \arctan(3{,}0/9{,}81) = 17{,}00^\circ$, sehingga sisi belakang naik $\Delta z = 2{,}0 \times (3{,}0/9{,}81) = 0{,}612\text{ m}$. Latihan: hitung percepatan maksimum jika ruang bebas tangki hanya $0{,}40\text{ m}$.</p>
  <h4>Batas Cakupan</h4><p>Jika cairan tumpah atau menyentuh atap tangki tertutup, garis isobarik tidak lagi berputar di tengah panjang $L$ [S1].</p>
  <h4>Keterkaitan</h4><p>Menghitung distribusi tekanan dasar untuk tangki bergerak di industri transportasi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap permukaan cairan miring ke depan saat kendaraan dipercepat ke depan (padahal cairan terlempar/naik ke belakang) [S1].</p>
  </details>

  <details>
  <summary><h3>C. Distribusi tekanan dalam tangki tertutup saat dipercepat</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi tekanan tertinggi dan terendah pada tangki penuh tertutup yang dipercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beda tekanan antara dinding belakang dan dinding depan tangki tertutup yang bergerak dipercepat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Meskipun permukaan cairan tidak dapat miring bebas, garis *isobar* tetap miring bersudut $\theta = \arctan(a_x/g)$; tekanan maksimum terjadi di sudut belakang-bawah dan minimum di sudut depan-atas [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_{\text{horizontal}} = \rho a_x L$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah perhitungan: (1) identifikasi titik referensi bertekanan diketahui (mis. lubang *vent* atmosfer di depan-atas); (2) tambahkan $+\rho a_x \Delta x$ saat bergerak berlawanan arah percepatan; (3) tambahkan $+\rho g \Delta z$ saat bergerak turun [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Truk tangki air penuh sepanjang $L = 6\text{ m}$ mengalami pengereman $a_x = -4\text{ m/s}^2$ (berarti melambat). Tekanan di dinding depan naik sebesar $\Delta p = 1000 \times 4 \times 6 = 24{,}0\text{ kPa}$ di atas tekanan dinding belakang pada elevasi yang sama. Latihan: sebutkan di sudut mana tekanan paling tinggi saat truk direm mendadak.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung gelombang kejut dinamik saat *sloshing* pada tangki setengah kosong [S2].</p>
  <h4>Keterkaitan</h4><p>Relevan untuk perancangan dinding sekat (*baffle*) tangki pengangkut [S1].</p>
  <h4>Kesalahan umum</h4><p>Menganggap karena tangki tertutup penuh, percepatan tidak menimbulkan perbedaan tekanan mendatar antara ujung depan dan belakang [S1].</p>
  </details>

  <details>
  <summary><h3>D. Rotasi benda tegar dalam silinder dan permukaan paraboloida</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk cekungan paraboloida cairan di dalam tangki silinder yang berputar konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kenaikan permukaan cairan dari sumbu pusat ke dinding luar pada kecepatan sudut $\omega$ [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Percepatan sentripetal $\mathbf{a} = -\omega^2 r\,\mathbf{e}_r$; gradien tekanan $\partial p/\partial r = \rho r \omega^2$ dan $\partial p/\partial z = -\rho g$; persamaan paraboloida $z(r) = z_0 + \frac{\omega^2 r^2}{2g}$; volume di bawah paraboloida tepat setengah silinder pembungkusnya [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta z = z(R) - z(0) = \frac{\omega^2 R^2}{2g}$ (m), dengan $z_0 = z_{\text{awal}} - \frac{\Delta z}{2}$ (bila tidak tumpah) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) konversi rpm ke $\omega = 2\pi N/60$ (rad/s); (2) hitung $\Delta z = \omega^2 R^2/(2g)$; (3) periksa apakah puncak tepi melewati bibir silinder atau dasar paraboloida menyentuh alas tangki [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder terbuka berjari-jari $R = 0{,}3\text{ m}$ diputar pada $\omega = 10\text{ rad/s}$. Selisih tinggi antara dinding luar dan pusat adalah $\Delta z = (10^2 \times 0{,}3^2)/(2 \times 9{,}81) = 0{,}4587\text{ m} = 45{,}87\text{ cm}$. Jika tidak tumpah, dinding naik $22{,}94\text{ cm}$ dan pusat turun $22{,}94\text{ cm}$. Latihan: hitung kecepatan sudut dalam rpm jika $N$ diminta untuk $\omega = 10\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada kondisi tunak saat seluruh fluida telah berputar sinkron dengan dinding silinder [S1].</p>
  <h4>Keterkaitan</h4><p>Mendasari konsep sentrifus pemisah dan pengecoran sentrifugal konseptual.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengonversi satuan rpm ke rad/s sebelum mengkuadratkan $\omega$ [S1].</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas berlakunya asumsi gerak benda tegar</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kasus rotasi benda tegar dari aliran pusaran bebas (*free vortex*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan *forced vortex* ($\omega$ konstan, gaya sentripetal benda tegar) dari *free vortex* (aliran berputar di lubang pembuangan) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Pada *forced vortex* (Buku 02), fluida digerakkan wadah tanpa geser internal; pada *free vortex* (Buku 03), momentum sudut konstan dan kecepatan berbanding terbalik $1/r$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Distribusi kecepatan: *forced* $v_\theta = \omega r$ vs *free* $v_\theta = C/r$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan cepat: tanyakan apakah ada energi mekanis eksternal (dinding berputar/pengaduk) yang memaksa fluida berputar sebagai satu kesatuan kaku [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Air di dalam gelas di atas piringan pemutar rekaman adalah *forced vortex* (paraboloida cembung di pinggir), sedangkan pusaran bak mandi yang mengalir ke lubang pembuangan adalah *free vortex*. Latihan: jenis mana yang dapat dianalisis menggunakan persamaan hidrostatika Bab 16?</p>
  <h4>Batas Cakupan</h4><p>Aliran *free vortex* dan kehilangan energi turbulen masuk cakupan Buku 03 [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh teori hidrostatika sebelum masuk ke akurasi pengukuran Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus $\Delta z = \omega^2 R^2 / (2g)$ pada pusaran air alami di sekitar pipa hisap pompa [S1].</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Akurasi, Koreksi Suhu, dan Batas Pengukuran Manometer</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas sumber galat praktis dalam pengukuran manometer dan barometer laboratorium agar hasil bacaan memiliki ketertelusuran ilmiah.</p>
  <details>
  <summary><h3>A. Resolusi pembacaan dan batas sensitivitas kolom fluida</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketidakpastian tekanan minimum akibat batas skala penggaris ($\pm 0{,}5\text{ mm}$ atau $\pm 1\text{ mm}$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung resolusi tekanan terkecil $\delta p = \rho g\,\delta h$ untuk berbagai fluida manometer dan sudut kemiringan [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Hubungan ketelitian penggaris terhadap $\delta p$; perbandingan raksa vs air vs minyak miring; mengapa galat relatif membesar tajam saat membaca kolom sangat pendek [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\delta p = \rho g\,\delta h\,\sin\theta$ dan galat relatif $\delta p / \Delta p = \delta L / L$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi ketelitian: (1) tentukan batas terkecil skala penggaris (mis. $\delta L = 0{,}5\text{ mm}$); (2) hitung $\delta p$; (3) pastikan panjang bacaan $L$ cukup besar agar galat relatif $\delta L / L \le 1\%$ [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan ketelitian baca $\delta h = 0{,}5\text{ mm}$ pada manometer U-tube raksa, resolusi terkecilnya adalah $13\,600 \times 9{,}81 \times 0{,}0005 = 66{,}7\text{ Pa}$. Pada beda tekanan kecil $500\text{ Pa}$, galatnya mencapai $13{,}3\%$! Pada manometer miring minyak $30^\circ$, resolusi meningkat drastis menjadi $2{,}08\text{ Pa}$. Latihan: hitung panjang bacaan minimum agar galat relatif $\le 1\%$ bila $\delta L = 0{,}5\text{ mm}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas statistik propagasi ketidakpastian lanjutan metode GUM penuh [S2].</p>
  <h4>Keterkaitan</h4><p>Mengkuantifikasi alasan pemilihan fluida pada Bab 6C dan Bab 7B.</p>
  <h4>Kesalahan umum</h4><p>Membaca manometer raksa pada tekanan sangat rendah dengan keyakinan angka di belakang koma tanpa mengecek resolusi penggaris [S2].</p>
  </details>

  <details>
  <summary><h3>B. Koreksi ekspansi termal fluida manometer</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran massa jenis fluida ketika suhu ruang laboratorium berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengoreksi hasil beda tekanan menggunakan nilai $\rho(T)$ sesuai suhu aktual pengukuran [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Koefisien ekspansi volume $\beta$ cairan (air $\approx 2{,}1 \times 10^{-4}\text{ K}^{-1}$ pada $20\,^\circ\text{C}$, minyak mineral $\approx 7\times 10^{-4}\text{ K}^{-1}$, raksa $\approx 1{,}82\times 10^{-4}\text{ K}^{-1}$); sensitivitas lebih besar pada minyak dibandingkan air/raksa [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$\rho(T) \approx \frac{\rho_0}{1 + \beta(T - T_0)}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah koreksi: (1) catat suhu cairan manometer; (2) perbarui $\rho(T)$ dari tabel properti atau koefisien $\beta$; (3) hitung ulang $\Delta p = \rho(T) g h$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak manometer ($\rho_0 = 850\text{ kg/m}^3$ pada $20\,^\circ\text{C}$) yang digunakan di ruang bersuhu $35\,^\circ\text{C}$ ($\Delta T = 15\text{ K}$) turun massa jenisnya menjadi $\approx 841{,}2\text{ kg/m}^3$ (koreksi $1{,}04\%$). Latihan: bandingkan besar perubahan persennya terhadap air pada $\Delta T = 15\text{ K}$.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bila seluruh panjang kedua kaki manometer berada pada suhu seragam [S2].</p>
  <h4>Keterkaitan</h4><p>Melengkapi koreksi barometer raksa pada Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suhu lingkungan saat melakukan kalibrasi presisi dengan manometer minyak ringan [S1].</p>
  </details>

  <details>
  <summary><h3>C. Galat paralaks, sudut kontak, dan kebersihan tabung kaca</h3></summary>
  <p><strong>Catatan:</strong> Menjaga akurasi optik pembacaan meniskus pada penggunaan sehari-hari.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi dan mencegah tiga sumber galat manusia dan permukaan paling umum pada manometer kaca [S1][S4].</p>
  <h4>Poin bahasan</h4><p>Galat paralaks (mata tidak sejajar dengan garis meniskus); kotoran/lapisan lemak pada dinding kaca yang merusak bentuk meniskus dan sudut kontak; teknik cermin latar (*mirrored scale*) untuk meniadakan paralaks [S1][S4].</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan posisi baca: garis pandang tegak lurus skala; dasar meniskus cekung untuk air/minyak, puncak meniskus cembung untuk raksa [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan presisi: (1) pastikan tabung terpasang benar-benar vertikal (*plumb line/waterpass*); (2) sejajarkan mata dengan bayangan pada cermin skala; (3) ketuk pelan tabung kaca sebelum membaca agar meniskus tidak tersangkut gesekan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan tabung miring tanpa disadari sebesar $3^\circ$ dari vertikal menimbulkan galat sistematik panjang kolom sebesar $1 - \cos 3^\circ \approx 0{,}14\%$, namun pada manometer *miring* $15^\circ$, kesalahan sudut $3^\circ$ melompat menjadi galat $\approx 20\%$! Latihan: hitung rasio $\sin 18^\circ / \sin 15^\circ$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kamera pengukur level optik otomatis [S4].</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan efek kapilaritas pada Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Membaca skala dari sudut berdiri di atas atau di bawah tinggi cairan secara konsisten (*parallax bias*) [S1].</p>
  </details>

  <details>
  <summary><h3>D. Perangkap udara (air bubbles) dan penyumbatan saluran tap</h3></summary>
  <p><strong>Catatan:</strong> Mendiagnosis anomali pembacaan akibat pemasangan dan pengisian cairan yang kurang baik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan akibat munculnya gelembung udara di pipa penghubung cairan serta prosedur *bleeding/purging* awal [S2].</p>
  <h4>Poin bahasan</h4><p>Gelembung udara memutus kontinuitas kolom cairan sehingga tekanan tidak lagi diteruskan tepat; respons lambat (*sluggish*) sebagai gejala penyumbatan kerak/kotoran pada lubang *tap*; verifikasi *zero reading* saat kedua kaki disambungkan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Uji titik nol: saat $p_A = p_B$, wajib terbaca $h = 0$ [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) lakukan *purging* udara hingga semua gelembung hilang dari selang penghubung cairan; (2) periksa kebocoran pada sambungan *fitting*; (3) lakukan uji nol sebelum pengambilan data [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah manometer diferensial pada pipa air tampak membaca beda tekanan $8\text{ cm}$ padahal pompa sudah mati. Pemeriksaan menemukan gelembung udara sepanjang $10\text{ cm}$ terjebak di salah satu kaki selang. Latihan: sebutkan dampak jika katup *bypass* penyeimbang lupa ditutup saat pengukuran berlangsung.</p>
  <h4>Batas Cakupan</h4><p>Pemeliharaan katup *manifold* transmiter industri berada di rumpun Instrumentasi [S2].</p>
  <h4>Keterkaitan</h4><p>Menghubungkan syarat kontinuitas fluida Bab 3E ke praktik perawatan alat.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencatat data pengukuran manometer tanpa pernah mengecek titik nol ketika sistem dimatikan [S2].</p>
  </details>

  <details>
  <summary><h3>E. Batas keselamatan operasi dan penanganan kebocoran manometer</h3></summary>
  <p><strong>Catatan:</strong> Melindungi personel dan peralatan saat menggunakan kolom fluida kaca bertekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan perlindungan dasar terhadap *over-range blowout* cairan manometer serta penanganan tumpahan raksa [S2].</p>
  <h4>Poin bahasan</h4><p>Risiko cairan manometer terdorong habis keluar (*blowout*) akibat lonjakan tekanan mendadak (*water hammer*/buka katup terlalu cepat); penggunaan *catch pot/trap*; pelindung akrilik pada kaca bertekanan; pembatasan raksa dan alternatif ramah lingkungan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur aman pembukaan katup *3-valve manifold*: buka *equalizer* dulu, buka sisi tekanan perlahan, baru tutup *equalizer* [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah keselamatan: (1) pasang pelindung *shatter shield* pada tabung kaca; (2) batasi tekanan operasi jauh di bawah batas pecah tabung; (3) sediakan *spill kit* raksa bila masih memakai barometer raksa lama [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Membuka katup sisi bertekanan tinggi mendadak saat katup *bypass* tertutup membuat seluruh kolom raksa terlempar ke saluran proses atau lantai. Dengan membuka *bypass* terlebih dahulu, kedua sisi naik bersama secara seimbang. Latihan: sebutkan dua keunggulan manometer berbasis air/minyak dibanding raksa dari sisi K3.</p>
  <h4>Batas Cakupan</h4><p>Protokol pengelolaan limbah bahan berbahaya dan beracun (B3) mengikuti regulasi keselamatan nasional [S2].</p>
  <h4>Keterkaitan</h4><p>Menutup aspek praktis manometer sebelum masuk ke studi kasus terpadu Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan selang plastik tipis tak bertulang untuk pengukuran tekanan di atas batas desainnya [S2].</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu dan Sintesis Hidrostatika</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini memadukan seluruh konsep Buku 02 ke dalam studi kasus desain terpadu dan menegaskan batas transisi ke buku dinamika fluida berikutnya.</p>
  <details>
  <summary><h3>A. Studi kasus 1: sistem tangki penyimpanan minyak bertingkat</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan fluida berlapis, tekanan atmosfer lokal, dan gaya dinding datar dalam satu perhitungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan dasar, gaya pada pintu inspeksi bawah, dan posisi pusat tekanan untuk tangki bertingkat yang memuat minyak dan lapisan air endapan [S1].</p>
  <h4>Poin bahasan</h4><p>Kombinasi lapisan minyak ($SG = 0{,}85$, tinggi $3{,}0\text{ m}$) di atas air endapan ($SG = 1{,}00$, tinggi $1{,}0\text{ m}$); pintu inspeksi persegi panjang di dinding air; perbandingan metode prisma tekanan dan integrasi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{antarmuka}} = \rho_{\text{oil}} g h_1$, $p_{\text{dasar}} = p_{\text{antarmuka}} + \rho_w g h_2$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah analisis: (1) hitung $p_{\text{antarmuka}}$; (2) hitung tinggi air ekuivalen lapisan minyak $h_{\text{eq}} = SG_{\text{oil}} h_1$; (3) hitung $F_R$ dan $y_p$ pintu air menggunakan permukaan virtual tersebut [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tinggi air ekuivalen lapisan minyak adalah $0{,}85 \times 3{,}0 = 2{,}55\text{ m}$, sehingga pintu air seluas $0{,}8 \times 0{,}6\text{ m}$ di dasar tangki ($h_c = 0{,}7\text{ m}$ dari antarmuka) memiliki $h_{c,\text{eff}} = 3{,}25\text{ m}$ dan gaya $F_R = 1000 \times 9{,}81 \times 3{,}25 \times 0{,}48 \approx 15{,}30\text{ kN}$. Latihan: hitung posisi $y_p$ di atas dasar tangki.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan antarmuka minyak–air mendatar dan tenang [S1].</p>
  <h4>Keterkaitan</h4><p>Menyatukan materi Bab 3D, Bab 8B/E, dan Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambahkan $3{,}0 + 1{,}0 = 4{,}0\text{ m}$ sebagai tinggi air homogen tanpa mengalikan $SG = 0{,}85$ [S1].</p>
  </details>

  <details>
  <summary><h3>B. Studi kasus 2: verifikasi tekanan ruang uji vakum dengan manometer</h3></summary>
  <p><strong>Catatan:</strong> Mengintegrasikan barometer koreksi suhu dan manometer U-tube pada ruang uji laboratorium.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan absolut ruang uji vakum dari pembacaan gabungan barometer lokal dan manometer U-tube raksa [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Koreksi suhu barometer; pembacaan vakum U-tube; pemeriksaan galat resolusi penggaris $\pm 0{,}5\text{ mm}$; konversi akhir ke kPa dan psi [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$p_{\text{abs}} = p_{\text{bar}} - \rho_{\text{Hg}} g h_{\text{vac}}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah penyelesaian: (1) hitung $p_{\text{bar}}$ terkoreksi dari barometer; (2) hitung $p_{\text{vac}}$ dari U-tube; (3) kurangkan untuk mendapat $p_{\text{abs}}$ beserta ketidakpastian resolusinya [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan barometer membaca $755\text{ mmHg}$ ($\approx 100{,}66\text{ kPa}$) dan U-tube vakum $250\text{ mmHg}$ ($\approx 33{,}33\text{ kPa}$), tekanan absolut ruang uji adalah $67{,}33\text{ kPa}$ ($\approx 9{,}77\text{ psia}$). Latihan: hitung galat jika tekanan ruang langsung ditulis sebagai $101{,}33 - 33{,}33 = 68{,}00\text{ kPa}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pompa vakum dan laju kebocoran dinamis [S1].</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2B/D, Bab 5C, Bab 6D, dan Bab 17A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beda lokasi ketinggian signifikan jika barometer tidak berada di ruang uji yang sama [S1].</p>
  </details>

  <details>
  <summary><h3>C. Studi kasus 3: pintu air bendung berbentuk busur lingkaran</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan komponen gaya dinding lengkung dan sifat momen nol pada poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung beban total pada bantalan *trunnion* dan ukuran penopang pintu radial bendung sederhana [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perhitungan $F_H$ dari proyeksi vertikal, $F_V$ dari berat volume busur, $F_R$ beserta sudut $\alpha$, serta verifikasi momen nol terhadap sumbu poros pusat [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$F_R = \sqrt{F_H^2 + F_V^2}$ diteruskan seluruhnya sebagai gaya radial pada poros *trunnion* [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi desain: (1) hitung $F_H$ dan $F_V$ per meter lebar pintu; (2) kalikan lebar bentang total bendung; (3) cek kuadran sudut $\alpha$; (4) catat arah beban pada angkur beton [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pintu seperempat lingkaran Bab 12–13 ($R = 2{,}0\text{ m}, b = 3{,}0\text{ m}$) mentransfer gaya total $109{,}603\text{ kN}$ tepat melewati sumbu poros pada sudut $57{,}52^\circ$ ke bawah-kanan. Latihan: sebutkan dampak jika tinggi air meluap $0{,}5\text{ m}$ di atas tepi atas pintu.</p>
  <h4>Batas Cakupan</h4><p>Beban dinamis aliran saat pintu sebagian dibuka (*submerged sluice gate*) masuk cakupan Buku 03 [S2].</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi Bab 12 dan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghitung momen buka pintu dengan mengalikan $F_R$ dengan $R$ meski poros berada di pusat busur [S1].</p>
  </details>

  <details>
  <summary><h3>D. Studi kasus 4: stabilitas tongkang pengangkut pompa</h3></summary>
  <p><strong>Catatan:</strong> Menghitung perubahan sarat air dan tinggi metasentris akibat penambahan beban di geladak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah penambahan satu unit pompa berat di atas geladak menjaga nilai $GM > 0$ [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Sarat air baru $T_2 = (W_{\text{lama}} + W_{\text{pompa}})/(\rho g L B)$; pergeseran pusat massa gabungan $KG_{\text{baru}}$ ke atas; perhitungan ulang $KB$, $BM$, dan $GM_{\text{baru}}$ [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>$KG_{\text{baru}} = \frac{W_1 KG_1 + W_2 z_2}{W_1 + W_2}$ [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi keselamatan: (1) hitung total berat dan sarat air baru; (2) hitung $KG_{\text{baru}}$ terhadap lunas; (3) hitung $KB = T_2/2$ dan $BM = I_{\text{wp}}/V_2$; (4) pastikan $GM_{\text{baru}} > 0$ dengan margin aman [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tongkang Bab 15B ($W_1 = 588{,}6\text{ kN}$, $KG_1 = 1{,}2\text{ m}$), bila ditambah pompa $100\text{ kN}$ pada ketinggian $z_2 = 2{,}5\text{ m}$, pusat massa naik menjadi $KG_{\text{baru}} = 1{,}389\text{ m}$, sarat air naik ke $1{,}755\text{ m}$ ($KB = 0{,}877\text{ m}$, $BM = 0{,}760\text{ m}$), sehingga $GM_{\text{baru}} = +0{,}248\text{ m}$ (masih stabil tetapi margin menyempit drastis!). Latihan: berapa beban pompa maksimum di $z_2 = 2{,}5\text{ m}$ sebelum $GM$ jatuh ke nol?</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung *free surface effect* tangki bahan bakar internal pompa [S1].</p>
  <h4>Keterkaitan</h4><p>Menyatukan hukum Archimedes Bab 14 dan stabilitas Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sarat air $T$ dan $BM$ tetap memakai nilai lama sebelum beban pompa diletakkan [S1].</p>
  </details>

  <details>
  <summary><h3>E. Daftar periksa audit perhitungan hidrostatika mandiri</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat verifikasi cepat untuk meminimalkan kesalahan satuan dan tanda dalam ujian maupun proyek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjalankan lima pemeriksaan konsistensi dasar (satuan SI, skala absolut/gauge, kedalaman vertikal, sumbu $I_c$, dan arah vektor) sebelum menetapkan hasil akhir [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kesalahan paling umum sepanjang buku: `SG` lupa kali $1000$, `mm` vs `m`, `gauge` vs `abs`, jarak miring vs vertikal, dan tanda *Start-to-End* manometer [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Lima titik periksa wajib: `Units`, `Scale`, `Datum`, `Geometry/Axes`, `Direction` [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pengecekan 60 detik: (1) periksa satuan $\rho$ ($\text{kg/m}^3$) dan $g$ ($9{,}81\text{ m/s}^2$); (2) pastikan semua panjang dalam meter; (3) periksa konsistensi $p_{\text{abs}}$ vs $p_{\text{gauge}}$; (4) verifikasi $y_p > y_c$; (5) uji logika magnitudo angka akhir [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada perhitungan tekanan air $10\text{ m}$, aturan cepat ingatan $\approx 1\text{ bar}$ ($98{,}1\text{ kPa}$) langsung mendeteksi jika kalkulator menghasilkan $981\text{ kPa}$ atau $9{,}81\text{ kPa}$ akibat salah koma desimal. Latihan: sebutkan aturan cepat serupa untuk tekanan $1\text{ m}$ raksa.</p>
  <h4>Batas Cakupan</h4><p>Menjadi daftar periksa akhir buku sebelum beralih ke dinamika fluida [S1].</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh bagian *Kesalahan umum* dari Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyalin angka kalkulator ke laporan desain tanpa uji kewajaran orde magnitudo [S1].</p>
  </details>

  <details>
  <summary><h3>F. Transisi konseptual dari hidrostatika menuju dinamika fluida (Buku 03)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas akhir fluida diam dengan pengenalan fluida mengalir pada buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan konsep Buku 02 yang tetap dipakai dan asumsi baru yang mulai dibuka pada Buku 03 (kinematika dan persamaan Bernoulli) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Mengapa ketika fluida mulai bergerak ($v > 0$), tekanan statis berubah menjadi tekanan statis + dinamis ($\frac{1}{2}\rho v^2$); hilangnya kesamaan tekanan horizontal bila terdapat kelengkungan garis arus atau gesekan pipa; batas tegas ke rumpun Daya Fluida dan Sensor/Aktuator [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jembatan konsep: *Hidrostatika* ($p + \rho g z = \text{konstan}$) $\to$ *Bernoulli* ($p + \frac{1}{2}\rho v^2 + \rho g z = \text{konstan}$) [S1].</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah persiapan ke Buku 03: (1) pastikan konsep tekanan *head* ($p/\rho g$) sudah dikuasai; (2) periksa kembali pemahaman volume kontrol; (3) lanjutkan ke analisis laju alir, kontinuitas, dan persamaan energi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Manometer diferensial pada Bab 7A yang awalnya hanya membaca $\Delta p$ statis kini dapat dihubungkan langsung ke pengukuran kecepatan aliran pada *Venturi meter* di Buku 03. Latihan: jelaskan mengapa rumus $p = p_0 + \rho g h$ tidak lagi berlaku persis di dasar sungai yang mengalir deras di atas batu.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Bernoulli, momentum, dan Navier-Stokes dibahas tuntas mulai Buku 03 [S1].</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 02 dan mengantar langsung ke *Blueprint Buku 03.md* (*Dinamika Fluida*).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan rumus tekanan hidrostatik statis langsung pada saluran berkecepatan tinggi atau di dalam nosel pancaran air [S1].</p>
  </details>
</details>

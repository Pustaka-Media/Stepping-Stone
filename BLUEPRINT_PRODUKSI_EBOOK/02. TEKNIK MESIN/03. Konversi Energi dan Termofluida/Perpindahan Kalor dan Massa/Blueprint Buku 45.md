<h1>Analisis Transien: Kapasitansi Terpusat (<em>Lumped Capacitance</em>) dan Respons Termal</h1>

<h2>Daftar Bab Buku 45</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas analisis perpindahan kalor konduksi dan respons termal tak tunak (transien) tingkat sarjana dan insinyur terapan, mencakup: formulasi persamaan energi transien dan bilangan tak berdimensi (Biot, Fourier, difusivitas, dan efusivitas termal); metode kapasitansi terpusat (<em>lumped capacitance</em>) dan kriteria keabsahannya ($\mathrm{Bi} \lt 0{,}1$) beserta perluasan untuk radiasi simultan, pembangkitan kalor internal, dan temperatur fluida berubah waktu; penyelesaian dinding semi-infinit (pengantar fungsi galat / <em>error function</em>) untuk kondisi batas temperatur konstan, fluks kalor konstan, konveksi permukaan, serta kontak termal dua benda; pendinginan dan pemanasan benda padat panas dalam fluida; aproksimasi satu suku dan peta Heisler–Gröber untuk pelat datar, silinder panjang, dan bola; metode solusi perkalian (<em>product solution</em>) dua dan tiga dimensi; penetrasi termal dan siklus pendinginan pada logam (pengelasan dan pencelupan / <em>quenching</em>); serta akumulasi panas dan respons harmonik harian pada selubung gedung mengacu ISO 13786:2017. Buku ini <strong>TIDAK</strong> membahas penurunan solusi deret Fourier lengkap multi-suku, fungsi Green, teorema Duhamel, maupun transformasi integral lanjutan (di luar cakupan seri ini), <strong>TIDAK</strong> membahas rekayasa termal proses skala pabrik (di luar cakupan seri ini), <strong>TIDAK</strong> membahas pendinginan dan manajemen termal peralatan elektronik (milik <strong>Buku 47</strong> pada rumpun Konversi Energi dan Termofluida), serta <strong>TIDAK</strong> membahas karakteristik dinamik dan kalibrasi sensor suhu secara rinci (rumpun Sensor dan Aktuator pada cabang <strong>Kontrol Mekatronika dan Robotika</strong>).</p>

<p><strong>Standar Rujukan Utama:</strong> Seluruh satuan menggunakan Sistem Internasional (SI). Formulasi dasar mengacu pada Bergman, Lavine, Incropera &amp; DeWitt (2018, ed. ke-8, ISBN 978-1-119-35388-1), Çengel &amp; Ghajar (2020, ed. ke-6 SI, ISBN 978-1-260-57000-7), Hahn &amp; Özışık (2012, ed. ke-3, ISBN 978-0-470-90293-6), Carslaw &amp; Jaeger (1986, ed. ke-2, ISBN 978-0-19-853368-9), Heisler (1947, <em>Trans. ASME</em> 69(3): 227–236), serta ISO 13786:2017 untuk karakteristik termal dinamik komponen gedung. Seluruh nilai numerik pada contoh terhitung telah diverifikasi menggunakan skrip perhitungan numerik Python.</p>

<details>
<summary><h2>Bab 1: Formulasi Persamaan Energi Transien dan Skala Tak Berdimensi</h2></summary>

<p><strong>Catatan:</strong> Bab pembuka ini memetakan kedudukan analisis perpindahan kalor tak tunak (transien) dalam termofluida teknik mesin, menurunkan persamaan difusi kalor bergantung waktu beserta syarat awal dan syarat batasnya, serta menetapkan bilangan tak berdimensi penentu seperti Biot dan Fourier sebagai peta pemilihan model sepanjang buku.</p>

  <details>
  <summary><h3>A. Perbedaan regim tunak dan transien serta peta pemilihan model</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan persoalan konduksi tunak dari transien serta memilih model awal berdasarkan geometri dan waktu pengamatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Makna fisis penyimpanan energi dalam ($\rho c_p \partial T/\partial t$) yang muncul saat medan temperatur berubah terhadap waktu.</li>
    <li>Pengelompokan persoalan transien ke tiga wilayah utama: kapasitansi terpusat, dinding semi-infinit, dan konduksi spasial terhingga (peta Heisler–Gröber).</li>
    <li>Kriteria pemilihan model cepat berdasarkan pasangan nilai bilangan Biot ($\mathrm{Bi}$) dan bilangan Fourier ($\mathrm{Fo}$).</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.1; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduksi tunak memenuhi $\partial T/\partial t = 0$, sedangkan konduksi transien memiliki $\partial T/\partial t \neq 0$. Laju perubahan energi dalam per satuan volume disimbolkan $\dot{e}_{\mathrm{st}} = \rho c_p (\partial T/\partial t)$ dalam $\mathrm{W/m^3}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan neraca energi pada volume kendali: $\dot{E}_{\mathrm{masuk}} - \dot{E}_{\mathrm{keluar}} + \dot{E}_{\mathrm{g}} = \dot{E}_{\mathrm{st}}$.</li>
    <li>Evaluasi awal: hitung $\mathrm{Bi} = h L_c / k$ dan $\mathrm{Fo} = \alpha t / L_c^2$.</li>
    <li>Jika $\mathrm{Bi} \lt 0{,}1$, gunakan metode kapasitansi terpusat; jika $\mathrm{Fo} \lt 0{,}2$ pada daerah dekat permukaan, pertimbangkan model semi-infinit; jika $\mathrm{Bi} \ge 0{,}1$ dan $\mathrm{Fo} \gt 0{,}2$, gunakan aproksimasi satu suku Heisler.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh klasifikasi: bola baja $D = 0{,}050\text{ m}$ ($k = 45\text{ W/(m}\cdot\text{K)}$) dalam udara paksa $h = 80\text{ W/(m}^2\cdot\text{K)}$ menghasilkan $L_c = r/3 = 0{,}008333\text{ m}$ dan $\mathrm{Bi} = 0{,}0148 \lt 0{,}1$ sehingga sah dimodelkan dengan kapasitansi terpusat.</li>
    <li>Latihan: tentukan wilayah model untuk pelat baja tebal $2L = 0{,}08\text{ m}$ pada $h = 250\text{ W/(m}^2\cdot\text{K)}$ dan $t = 300\text{ s}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memetakan model analitik satu hingga tiga dimensi sederhana; tidak membahas metode beda hingga maupun volume hingga numerik lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemilihan metode pada Bab 2 (kapasitansi terpusat), Bab 5 (semi-infinit), dan Bab 8–10 (Heisler–Gröber).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap benda bersuhu tinggi selalu tidak bisa dimodelkan transien sederhana tanpa menghitung $\mathrm{Bi}$ terlebih dahulu.</li>
    <li>Memilih model semi-infinit untuk pelat tipis pada waktu pengamatan yang sangat panjang.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Persamaan difusi kalor transien dalam koordinat Kartesius, silinder, dan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan difusi kalor transien satu dimensi lengkap dengan suku pembangkitan kalor dan mengidentifikasi asumsi penyederhanaannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk umum persamaan difusi kalor Fourier–Biot untuk sifat termal konstan dan bahan isotropik.</li>
    <li>Bentuk radial satu dimensi pada koordinat silinder ($r$) dan bola ($r$).</li>
    <li>Asal suku $\alpha = k/(\rho c_p)$ sebagai ukuran kecepatan rambat gangguan termal relatif terhadap kapasitas simpan panas.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 1.4; Bergman dkk. (2018), Bab 2.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Difusivitas termal $\alpha = k/(\rho c_p)$ bersatuan $\mathrm{m^2/s}$. Laju pembangkitan kalor volumetrik $\dot{q}$ bersatuan $\mathrm{W/m^3}$. Operator suhu $T(x,t)$ diukur dalam $\mathrm{^\circ C}$ atau $\mathrm{K}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kartesius 1-D: $\frac{\partial^2 T}{\partial x^2} + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}$.</li>
    <li>Silinder 1-D radial: $\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial T}{\partial r}\right) + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}$.</li>
    <li>Bola 1-D radial: $\frac{1}{r^2}\frac{\partial}{\partial r}\left(r^2\frac{\partial T}{\partial r}\right) + \frac{\dot{q}}{k} = \frac{1}{\alpha}\frac{\partial T}{\partial t}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perhitungan $\alpha$: baja karbon dengan $k = 45\text{ W/(m}\cdot\text{K)}$, $\rho = 7850\text{ kg/m}^3$, dan $c_p = 490\text{ J/(kg}\cdot\text{K)}$ memiliki $\alpha = 45/(7850 \times 490) = 1{,}170 \times 10^{-5}\text{ m}^2/\text{s}$.</li>
    <li>Latihan: hitung $\alpha$ untuk beton ($k = 1{,}4\text{ W/(m}\cdot\text{K)}$, $\rho = 2300\text{ kg/m}^3$, $c_p = 880\text{ J/(kg}\cdot\text{K)}$) dan bandingkan rasio terhadap baja.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk konduktivitas termal seragam dan isotropik; tidak mencakup konduksi mikro/nanoskala hiperbolik maupun bahan anisotropik.</p>

  <h4>Keterkaitan</h4>
  <p>Persamaan ini menjadi titik berangkat semua penurunan analitik pada Bab 5, 6, 8, dan 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghilangkan faktor $r$ atau $r^2$ di dalam turunan radial saat menyederhanakan koordinat silinder atau bola.</li>
    <li>Mencampuradukkan konduktivitas $k$ (laju aliran) dengan difusivitas $\alpha$ (laju penjalaran temperatur).</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Syarat awal dan jenis syarat batas termal (Dirichlet, Neumann, Robin)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merumuskan syarat awal serta membedakan ketiga jenis syarat batas klasik pada permukaan benda padat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat awal seragam $T(x,0) = T_i$ maupun distribusi awal tak seragam pada saat $t = 0$.</li>
    <li>Syarat batas jenis pertama (Dirichlet: temperatur konstan), kedua (Neumann: fluks kalor atau adiabatik), dan ketiga (Robin: konveksi permukaan).</li>
    <li>Peran syarat simetri $\partial T/\partial x|_{x=0} = 0$ pada bidang tengah pelat atau sumbu silinder/bola.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 1.5; Carslaw &amp; Jaeger (1986), Bab 1.9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada syarat batas Robin, $-k\,\partial T/\partial x|_{x=L} = h[T(L,t) - T_\infty]$, tanda negatif memastikan fluks kalor positif mengalir ke arah penurunan temperatur.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jenis pertama (Dirichlet): $T(0,t) = T_s$.</li>
    <li>Jenis kedua (Neumann): $-k\,\partial T/\partial x|_{x=0} = q_s''$ (untuk dinding adiabatik/simetri, $q_s'' = 0$).</li>
    <li>Jenis ketiga (Robin): $-k\,\partial T/\partial x|_{x=L} = h[T(L,t) - T_\infty]$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pelat tebal $2L$ yang didinginkan simetris di kedua sisi memiliki syarat batas adiabatik $\partial T/\partial x|_{x=0} = 0$ di bidang tengah dan syarat batas Robin di $x = L$.</li>
    <li>Latihan: tuliskan syarat batas lengkap untuk dinding ruang pendingin yang sisi dalamnya terisolasi sempurna dan sisi luarnya terekspos udara konvektif.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas syarat batas linear; syarat batas radiasi non-linear dibahas khusus melalui linearisasi pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Terpakai langsung pada kondisi batas dinding semi-infinit (Bab 5–6) dan penentuan nilai eigen pada Bab 8–9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menaruh tanda minus pada hukum Fourier saat memasangkan fluks konduksi dengan konveksi di permukaan $x = L$ vs $x = 0$.</li>
    <li>Melupakan syarat awal karena persamaan diferensial bersifat orde satu dalam waktu.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Normalisasi variabel dan bilangan tak berdimensi (Biot, Fourier, temperatur)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan difusi kalor ke bentuk tak berdimensi untuk menyingkap kelompok parameter $\mathrm{Bi}$ dan $\mathrm{Fo}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi temperatur tak berdimensi $\theta^* = (T - T_\infty)/(T_i - T_\infty)$ dan koordinat tak berdimensi $x^* = x/L_c$.</li>
    <li>Interpretasi fisik bilangan Biot sebagai rasio resistansi konduksi internal terhadap resistansi konveksi eksternal.</li>
    <li>Interpretasi fisik bilangan Fourier sebagai rasio laju konduksi kalor terhadap laju penyimpanan energi termal.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.4; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Biot $\mathrm{Bi} = h L_c / k = (L_c/k)/(1/h)$ dan bilangan Fourier $\mathrm{Fo} = \alpha t / L_c^2$ keduanya tidak bersatuan. Pemilihan $L_c$ bergantung pada jenis model: $V/A_s$ untuk kapasitansi terpusat, sedangkan setengah tebal $L$ atau jari-jari $r_0$ untuk peta Heisler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk tak berdimensi persamaan difusi 1-D tanpa pembangkitan kalor: $\frac{\partial^2 \theta^*}{\partial x^{*2}} = \frac{\partial \theta^*}{\partial \mathrm{Fo}}$.</li>
    <li>Syarat batas Robin tak berdimensi pada $x^* = 1$: $\left.\frac{\partial \theta^*}{\partial x^*}\right|_{x^*=1} = -\mathrm{Bi}\,\theta^*(1,\mathrm{Fo})$.</li>
    <li>Dengan normalisasi ini, solusi umum hanya bergantung pada empat kelompok: $\theta^* = f(x^*, \mathrm{Fo}, \mathrm{Bi})$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk bola baja $D = 0{,}050\text{ m}$ dalam oli ($h = 500\text{ W/(m}^2\cdot\text{K)}$), $L_c = V/A_s = r/3 = 0{,}008333\text{ m}$ menghasilkan $\mathrm{Bi} = 0{,}0926$. Jika digunakan $r_0 = 0{,}025\text{ m}$ untuk peta Heisler, $\mathrm{Bi}_{\mathrm{H}} = 0{,}2778$.</li>
    <li>Latihan: buktikan secara dimensional bahwa $\alpha t / L_c^2$ tidak memiliki dimensi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup bilangan tak berdimensi konveksi paksa/alami (Reynolds, Prandtl, Grashof) kecuali sebagai masukan penentu $h$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bahasa universal seluruh bab dari Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan panjang karakteristik $L_c$ yang salah (misalnya diameter penuh $D$ bukan $r/3$ untuk bola pada metode kapasitansi terpusat).</li>
    <li>Menyamakan bilangan Biot dengan bilangan Nusselt ($\mathrm{Nu} = h L/k_{\mathrm{fluida}}$) padahal konduktivitas yang dipakai berbeda fasa.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Efusivitas termal, skala penetrasi, dan estimasi orde besar waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala waktu karakteristik difusi dan efusivitas termal untuk menaksir kecepatan respons termal bahan sebelum perhitungan rinci.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsep kedalaman penetrasi difusi $\delta_p \sim 2\sqrt{\alpha t}$ untuk memperkirakan jarak rambat gangguan panas.</li>
    <li>Definisi efusivitas termal $e = \sqrt{k\rho c_p}$ sebagai ukuran kemampuan bahan bertukar energi termal pada kontak singkat.</li>
    <li>Perbandingan orde besar waktu pendinginan logam terhadap beton, batu bata, dan isolator.</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.4; Bergman dkk. (2018), Bab 5.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efusivitas termal $e = \sqrt{k\rho c_p}$ memiliki satuan $\mathrm{J/(m^2\cdot K\cdot s^{1/2})}$ atau $\mathrm{W\cdot s^{1/2}/(m^2\cdot K)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Skala waktu difusi internal: $t_{\mathrm{dif}} \sim L_c^2 / \alpha$.</li>
    <li>Skala waktu konveksi eksternal (kapasitansi terpusat): $\tau = \rho c_p L_c / h = t_{\mathrm{dif}} / \mathrm{Bi}$.</li>
    <li>Hitung rasio $e_1/e_2$ untuk memprediksi bahan mana yang mengendalikan temperatur antarmuka saat kontak termal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan efusivitas: baja karbon ($k=45, \rho=7850, c_p=490$) memiliki $e = 13156{,}5\text{ W\cdot s}^{1/2}/(\text{m}^2\cdot\text{K})$, sedangkan beton ($k=1{,}4, \rho=2300, c_p=880$) memiliki $e = 1683{,}3\text{ W\cdot s}^{1/2}/(\text{m}^2\cdot\text{K})$ (rasio $7{,}82\times$).</li>
    <li>Latihan: hitung kedalaman penetrasi difusi pada beton setelah 12 jam dan bandingkan terhadap pelat baja dengan durasi yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memberikan taksiran orde besar; nilai eksak temperatur pada posisi tertentu harus menggunakan rumus analitik Bab 5–9.</p>

  <h4>Keterkaitan</h4>
  <p>Membekali intuisi fisik untuk Bab 7 (kontak termal), Bab 12 (pengelasan), dan Bab 15–16 (massa termal gedung).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap bahan berkonduktivitas tinggi selalu lambat dingin; justru $\alpha$ tinggi mempercepat pemerataan temperatur internal.</li>
    <li>Mengabaikan sifat $c_p$ dan $\rho$ saat menilai sensasi dingin/panas pada permukaan sentuhan.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 2: Prinsip Dasar dan Kriteria Keabsahan Metode Kapasitansi Terpusat</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan metode kapasitansi terpusat (lumped capacitance) secara lengkap mulai dari asumsi keseragaman temperatur spasial, penurunan solusi eksponensial, analogi rangkaian RC termal, hingga pembuktian batas Biot kurang dari 0,1 dan galat aproksimasinya.</p>

  <details>
  <summary><h3>A. Asumsi temperatur spasial seragam dan penurunan persamaan eksponensial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan temperatur terhadap waktu dan laju perpindahan kalor total menggunakan metode kapasitansi terpusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Asumsi utama bahwa gradien temperatur di dalam benda padat dapat diabaikan dibandingkan selisih temperatur permukaan terhadap fluida.</li>
    <li>Integrasi persamaan diferensial orde satu linear dari kondisi awal $T(0) = T_i$ hingga waktu $t$.</li>
    <li>Perhitungan energi kalor kumulatif $Q(t)$ yang dilepas atau diserap hingga waktu $t$ dan energi maksimum $Q_0$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi termal $C_t = \rho V c_p$ ($\mathrm{J/K}$), resistansi konveksi $R_t = 1/(h A_s)$ ($\mathrm{K/W}$), dan konstanta waktu termal $\tau_t = R_t C_t = \rho V c_p / (h A_s)$ ($\mathrm{s}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Neraca energi: $-h A_s (T - T_\infty) = \rho V c_p \frac{dT}{dt}$.</li>
    <li>Solusi eksponensial: $\frac{T(t) - T_\infty}{T_i - T_\infty} = \exp\left(-\frac{t}{\tau_t}\right) = \exp(-\mathrm{Bi}\,\mathrm{Fo})$.</li>
    <li>Kalor total sampai waktu $t$: $Q(t) = \rho V c_p (T_i - T_\infty)\left[1 - \exp(-t/\tau_t)\right]$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung (bola baja $r = 0{,}025\text{ m}$ dalam udara paksa $h = 80\text{ W/(m}^2\cdot\text{K)}$, $T_i = 300^\circ\text{C}$, $T_\infty = 40^\circ\text{C}$): $\tau_t = 400{,}68\text{ s}$, temperatur pada $t = 60\text{ s}$ adalah $T(60) = 263{,}84^\circ\text{C}$, dan waktu mencapai $100^\circ\text{C}$ adalah $587{,}53\text{ s}$.</li>
    <li>Latihan: hitung persentase energi maksimum yang telah dilepas bola tersebut pada $t = \tau_t$ dan $t = 3\tau_t$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila sifat $k, \rho, c_p, h$ konstan dan temperatur fluida $T_\infty$ tetap.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas untuk pembangkitan kalor dan radiasi pada Bab 3 serta dibandingkan terhadap solusi satu suku pada Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan temperatur dalam satuan Celsius untuk perhitungan yang melibatkan radiasi, atau keliru menulis tanda positif di eksponen sehingga suhu menjauhi $T_\infty$.</li>
    <li>Lupa menghitung luas permukaan $A_s$ yang benar-benar kontak dengan fluida (misalnya sisi yang terisolasi tidak boleh dimasukkan).</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penentuan panjang karakteristik $L_c = V/A_s$ untuk berbagai geometri</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang karakteristik $L_c$ dengan tepat untuk pelat, silinder, bola, kubus, dan komponen industri tak beraturan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus baku $L_c = V/A_s$ untuk benda dengan seluruh permukaan terekspos seragam.</li>
    <li>Kasus khusus pelat datar tebal $2L$ yang terekspos dua sisi ($L_c = L$) versus satu sisi terisolasi ($L_c = 2L$).</li>
    <li>Kasus benda berongga, sirip pendek, dan komponen cor dengan rasio volume terhadap luas permukaan tinggi.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.1; Bergman dkk. (2018), Bab 5.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk benda padat simetris dengan luas penampang seragam: pelat tebal $2L$ memiliki $L_c = L$, silinder panjang berjari-jari $r_0$ memiliki $L_c = r_0/2$, bola berjari-jari $r_0$ memiliki $L_c = r_0/3$, dan kubus bersisi $s$ memiliki $L_c = s/6$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung volume total $V$ benda padat (tidak termasuk rongga kosong yang tidak terisi bahan).</li>
    <li>Hitung total luas permukaan basah $A_s$ yang mengalami perpindahan kalor dengan fluida.</li>
    <li>Tentukan $L_c = V/A_s$, lalu evaluasi $\mathrm{Bi} = h L_c / k$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: pada ukuran setengah tebal/jari-jari sama $0{,}025\text{ m}$, pelat dua sisi memiliki $L_c = 0{,}025\text{ m}$, silinder panjang $L_c = 0{,}0125\text{ m}$, dan bola $L_c = 0{,}008333\text{ m}$ — sehingga bola mendingin $3\times$ lebih cepat daripada pelat pada nilai $h$ yang sama.</li>
    <li>Latihan: hitung $L_c$ untuk balok aluminium $0{,}10\text{ m} \times 0{,}08\text{ m} \times 0{,}02\text{ m}$ yang satu muka terbesarnya menempel pada isolator sempurna.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk benda sangat pipih yang disambungkan dengan flens masif atau kontak tak seragam, diperlukan analisis distribusi spasial.</p>

  <h4>Keterkaitan</h4>
  <p>Panjang karakteristik $L_c$ ini berbeda konvensinya dari panjang Heisler pada Bab 8–10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan luas permukaan terisolasi ke dalam $A_s$ sehingga nilai $\mathrm{Bi}$ tampak lebih kecil dari sebenarnya.</li>
    <li>Menggunakan $L_c = D$ (diameter) untuk silinder atau bola.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Batas kriteria Biot $\mathrm{Bi} \lt 0{,}1$ dan analisis galat aproksimasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan asal batas praktis $\mathrm{Bi} \lt 0{,}1$ dan menaksir besar selisih temperatur pusat terhadap permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan rasio selisih temperatur pusat–permukaan terhadap permukaan–fluida sebagai proporsi nilai $\mathrm{Bi}$.</li>
    <li>Evaluasi galat relatif prediksi waktu pendinginan saat $\mathrm{Bi}$ bernilai $0{,}05$, $0{,}1$, $0{,}2$, dan $0{,}5$.</li>
    <li>Rekomendasi batas lebih ketat ($\mathrm{Bi} \lt 0{,}05$) bila akurasi desain memerlukan deviasi di bawah $2{,}5\\%$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.3; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kriteria keabsahan klasik: $\mathrm{Bi} = \frac{h L_c}{k} \lt 0{,}1$. Pada batas $\mathrm{Bi} = 0{,}1$, perbedaan temperatur internal maksimum di dalam benda kira-kira kurang dari $5\\%$ dari perbedaan temperatur antara permukaan dan fluida.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Taksir rasio gradien internal pada pelat datar: $\frac{T_0 - T_s}{T_s - T_\infty} \approx \frac{\mathrm{Bi}}{2}$.</li>
    <li>Pada bola baja $r = 0{,}025\text{ m}$ dalam oli ($h = 500\text{ W/(m}^2\cdot\text{K)}$), $\mathrm{Bi} = 0{,}0926 \lt 0{,}1$ (masih sah di ambang batas).</li>
    <li>Dalam air teragitasi ($h = 3000\text{ W/(m}^2\cdot\text{K)}$), $\mathrm{Bi} = 0{,}5556 \gg 0{,}1$ (tidak sah; wajib menggunakan solusi spasial Bab 9).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh audit kriteria: pelat aluminium $2L = 0{,}010\text{ m}$ ($L_c = 0{,}005\text{ m}$, $k = 177\text{ W/(m}\cdot\text{K)}$) dalam udara/fluida $h = 250\text{ W/(m}^2\cdot\text{K)}$ memiliki $\mathrm{Bi} = 0{,}00706 \ll 0{,}1$ sehingga galat aproksimasi sangat kecil.</li>
    <li>Latihan: hitung nilai $h$ maksimum agar metode kapasitansi terpusat tetap sah untuk bola tembaga ($k = 400\text{ W/(m}\cdot\text{K)}$) berdiameter $0{,}04\text{ m}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kriteria $\mathrm{Bi} \lt 0{,}1$ merupakan pedoman praktis untuk kasus konveksi linier; pada kasus pemanasan sangat singkat atau radiasi kuat, periksa pula $\mathrm{Bi}_{\mathrm{eff}}$.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi gerbang keputusan sebelum melangkah ke Bab 8–10 bila kriteria dilanggar.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memaksakan rumus kapasitansi terpusat saat pencelupan air ($\mathrm{Bi} \approx 0{,}5$–$2$) hanya karena rumusnya singkat.</li>
    <li>Mengabaikan penurunan nilai $k$ pada baja tahan karat ($k \approx 15\text{ W/(m}\cdot\text{K)}$) dibandingkan baja karbon ($k \approx 45\text{ W/(m}\cdot\text{K)}$).</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Analogi rangkaian RC termal dan konstanta waktu $\tau_t$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan respons termal benda menggunakan analogi listrik rangkaian resistor–kapasitor (RC) dan menafsirkan waktu tinggal respons.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Padanan besaran: temperatur $\leftrightarrow$ tegangan, laju kalor $\leftrightarrow$ arus listrik, $R_t = 1/(hA_s)$ $\leftrightarrow$ hambatan, $C_t = \rho V c_p$ $\leftrightarrow$ kapasitansi.</li>
    <li>Makna praktis $1\tau_t$ ($63{,}2\\%$), $2\tau_t$ ($86{,}5\\%$), $3\tau_t$ ($95{,}0\\%$), dan $5\tau_t$ ($99{,}3\\%$) dari respons total.</li>
    <li>Penggunaan $\tau_t$ untuk merancang waktu tunggu tungku, kamar uji, dan sistem pendinginan komponen.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu termal $\tau_t = R_t C_t = \frac{\rho c_p L_c}{h}$ bersatuan detik ($\mathrm{s}$). Nilai waktu mencapai $90\\%$ perubahan adalah $t_{90} = \tau_t \ln(10) \approx 2{,}303\,\tau_t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada $t = \tau_t$, $(T - T_\infty)/(T_i - T_\infty) = e^{-1} = 0{,}3679$ (perubahan tercapai $63{,}2\\%$).</li>
    <li>Pada pelat aluminium dengan $\tau_t = 48{,}48\text{ s}$, waktu mencapai $90\\%$ respons adalah $t_{90} = 48{,}48 \times \ln(10) = 111{,}62\text{ s}$.</li>
    <li>Untuk mempercepat respons (memperkecil $\tau_t$): perkecil $L_c$, turunkan $\rho c_p$, atau naikkan $h$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh desain: mengganti pendinginan udara paksa ($h = 80$, $\tau = 400{,}68\text{ s}$) ke oli teragitasi ($h = 500$, $\tau = 64{,}11\text{ s}$) memangkas waktu pendinginan bola baja sebesar faktor $6{,}25\times$.</li>
    <li>Latihan: berapa kali lipat luas sirip $A_s$ harus dinaikkan agar $\tau_t$ turun menjadi setengahnya pada massa yang sama?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analogi RC berlaku murni untuk satu simpul terpusat; jaringan multi-simpul gedung dibahas secara ringkas pada Bab 16. Kalibrasi dinamik sensor suhu tidak dibahas di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep konstanta waktu ruang pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $t_{95}$ sebagai $2\tau_t$ alih-alih $3\tau_t$.</li>
    <li>Menganggap $\tau_t$ bergantung pada selisih suhu awal $(T_i - T_\infty)$ pada sistem linear konstan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Sensitivitas parameter dan ketidakpastian dalam metode kapasitansi terpusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi sensitivitas waktu pendinginan terhadap ketidakpastian koefisien konveksi $h$, sifat material, dan geometri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh langsung kesalahan estimasi $h$ ($\pm 20\\%$ dalam korelasi konveksi) terhadap $\tau_t$ dan waktu target $t$.</li>
    <li>Propagasi ketidakpastian melalui turunan logaritmik $\Delta t / t = -\Delta h / h$.</li>
    <li>Strategi desain konservatif untuk proses pendinginan aman atau batas suhu kerja komponen.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2–5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensitivitas relatif didefinisikan sebagai $S_p = \frac{\partial t / t}{\partial p / p}$, dengan $p \in \{\rho, c_p, L_c, h\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Dari $t = \frac{\rho c_p L_c}{h}\ln\frac{T_i - T_\infty}{T - T_\infty}$, diperoleh $S_\rho = S_{c_p} = S_{L_c} = +1$ dan $S_h = -1$.</li>
    <li>Evaluasi batas terburuk: gunakan nilai batas bawah $h_{\min}$ untuk menaksir waktu pendinginan terlama dan $h_{\max}$ untuk memeriksa apakah $\mathrm{Bi}$ melampaui $0{,}1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jika $h = 500 \pm 100\text{ W/(m}^2\cdot\text{K)}$ ($\pm 20\\%$) pada bola baja ($t_{\mathrm{nom}} = 94{,}00\text{ s}$ menuju $100^\circ\text{C}$), maka waktu pendinginan dapat merentang dari $78{,}3\text{ s}$ hingga $117{,}5\text{ s}$.</li>
    <li>Latihan: hitung sensitivitas $t$ terhadap kesalahan pembacaan suhu target $T$ ketika $T$ mendekati $T_\infty$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji propagasi analitik parameter tunggal dan ganda; tidak membahas simulasi Monte Carlo lanjutan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 17 mengenai verifikasi eksperimental dan pengukuran transien.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan nilai $h$ tunggal hasil rata-rata tanpa menyertakan rentang ketidakpastian korelasi.</li>
    <li>Melupakan bahwa $T$ yang sangat dekat dengan $T_\infty$ membuat $\ln[(T_i-T_\infty)/(T-T_\infty)]$ sangat sensitif terhadap derau suhu.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 3: Respons Termal Kapasitansi Terpusat dengan Pembangkitan Kalor dan Radiasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas metode kapasitansi terpusat klasik untuk kondisi industri yang lebih realistis: pemanasan internal akibat arus listrik atau reaksi, pertukaran radiasi termal simultan dengan konveksi, serta temperatur fluida sekitar yang berubah terhadap waktu.</p>

  <details>
  <summary><h3>A. Kapasitansi terpusat dengan pembangkitan kalor internal konstan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan solusi temperatur transien bagi benda padat yang memiliki sumber kalor internal konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Formulasi neraca energi dengan tambahan suku $\dot{E}_g = \dot{q} V$ (misalnya pemanasan Joule atau reaksi eksotermik ringan).</li>
    <li>Penentuan temperatur tunak asimtotik $T_{\mathrm{ss}} = T_\infty + \dot{q} V / (h A_s)$.</li>
    <li>Identifikasi kondisi beban berlebih termal saat $T_{\mathrm{ss}}$ melampaui batas material.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.3; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur tunak akhir $T_{\mathrm{ss}} = T_\infty + \frac{\dot{q} L_c}{h}$, dengan konstanta waktu $\tau_t = \frac{\rho c_p L_c}{h}$ yang tidak berubah oleh adanya sumber kalor konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan diferensial: $\rho V c_p \frac{dT}{dt} = \dot{q} V - h A_s (T - T_\infty)$.</li>
    <li>Solusi: $T(t) = T_{\mathrm{ss}} + (T_i - T_{\mathrm{ss}})\exp(-t/\tau_t)$.</li>
    <li>Kasus khusus adiabatik ($h = 0$): kenaikan temperatur linear $T(t) = T_i + \frac{\dot{q}}{\rho c_p} t$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: elemen pemanas pelat baja ($L_c = 0{,}005\text{ m}$, $h = 80\text{ W/(m}^2\cdot\text{K)}$) berdaya volumetrik $\dot{q} = 1{,}6\times 10^6\text{ W/m}^3$ dalam udara $25^\circ\text{C}$ menuju $T_{\mathrm{ss}} = 25 + (1{,}6\times 10^6 \times 0{,}005)/80 = 125^\circ\text{C}$.</li>
    <li>Latihan: hitung laju kenaikan awal $(dT/dt)_{t=0}$ bila sistem awalnya berada pada $T_i = 25^\circ\text{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mencakup pembangkitan kalor internal seragam dan tidak berubah oleh suhu; kasus termal elektronik spesifik menjadi milik Buku 47.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis suhu tunak dasar serta memicu analisis keselamatan suhu berlebih.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap $\tau_t$ bertambah besar karena ada pembangkitan kalor konstan.</li>
    <li>Melupakan suku konduksi/kehilangan panas saat menghitung $T_{\mathrm{ss}}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Konveksi dan radiasi termal simultan (linearisasi $h_r$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengintegrasikan perpindahan kalor radiasi ke dalam metode kapasitansi terpusat melalui koefisien radiasi terlinearisasi $h_r$ dan solusi numerik sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus koefisien perpindahan kalor radiasi terlinearisasi $h_r = \varepsilon\sigma(T_s + T_{\mathrm{sur}})(T_s^2 + T_{\mathrm{sur}}^2)$ dalam satuan Kelvin.</li>
    <li>Pengecekan bilangan Biot efektif $\mathrm{Bi}_{\mathrm{eff}} = (h_c + h_r) L_c / k$ sebelum memakai model terpusat.</li>
    <li>Prosedur evaluasi bertahap (Euler/Runge–Kutta sederhana) ketika $T$ berayun sangat lebar sehingga $h_r$ berubah tajam.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta Stefan–Boltzmann $\sigma = 5{,}670374\times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$, emisivitas permukaan $\varepsilon$ ($0 \le \varepsilon \le 1$), dan temperatur absolut $T, T_{\mathrm{sur}}$ wajib dalam $\mathrm{K}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Neraca energi umum: $\rho V c_p \frac{dT}{dt} = -h_c A_s (T - T_\infty) - \varepsilon \sigma A_s (T^4 - T_{\mathrm{sur}}^4)$.</li>
    <li>Bila $T_\infty = T_{\mathrm{sur}}$, definisikan $h_{\mathrm{eff}} = h_c + h_r$ sehingga $\tau_{\mathrm{eff}} = \rho V c_p / (h_{\mathrm{eff}} A_s)$.</li>
    <li>Periksa kembali $\mathrm{Bi}_{\mathrm{eff}} = h_{\mathrm{eff}} L_c / k \lt 0{,}1$ pada awal dan akhir selang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: bola baja ($\varepsilon = 0{,}80$, $L_c = 0{,}008333\text{ m}$, $k = 45\text{ W/(m}\cdot\text{K)}$) pada $300^\circ\text{C}$ ($573{,}15\text{ K}$) menghadap lingkungan $40^\circ\text{C}$ ($313{,}15\text{ K}$) memiliki $h_r = 17{,}15\text{ W/(m}^2\cdot\text{K)}$. Bersama $h_c = 80$, diperoleh $h_{\mathrm{eff}} = 97{,}15\text{ W/(m}^2\cdot\text{K)}$ dan $\mathrm{Bi}_{\mathrm{eff}} = 0{,}0180 \lt 0{,}1$.</li>
    <li>Latihan: hitung persentase kontribusi radiasi terhadap total koefisien perpindahan kalor pada contoh di atas ($17{,}65\\%$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pertukaran radiasi antar-banyak permukaan berfaktor pandang kompleks maupun gas berpartisipasi.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat relevan pada pendinginan logam tempa/quenching suhu tinggi di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan temperatur dalam derajat Celsius ke suku $T^4 - T_{\mathrm{sur}}^4$ yang menghasilkan galat fatal.</li>
    <li>Mengabaikan radiasi pada suhu tinggi ($\gt 300^\circ\text{C}$) dalam udara tenang di mana $h_r$ dapat menyaingi bahkan melampaui $h_c$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Kapasitansi terpusat dalam ruang hampa (radiasi murni)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menyelesaikan waktu pendinginan eksak untuk benda yang hanya memancarkan radiasi termal di ruang vakum.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan diferensial tak linear orde satu untuk pendinginan radiasi murni menuju temperatur latar $T_{\mathrm{sur}}$.</li>
    <li>Solusi tertutup analitik untuk kasus $T_{\mathrm{sur}} = 0\text{ K}$ (ruang sangat dingin) sebagai taksiran cepat.</li>
    <li>Perbandingan laju peluruhan pangkat ($t \propto T^{-3}$) terhadap peluruhan eksponensial konveksi.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.3; Hahn &amp; Özışık (2012), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk radiasi murni dengan $T_{\mathrm{sur}} \approx 0\text{ K}$, $\rho V c_p \frac{dT}{dt} = -\varepsilon \sigma A_s T^4$, dengan $T$ wajib dalam Kelvin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Integrasi untuk $T_{\mathrm{sur}} \approx 0$: $t = \frac{\rho V c_p}{3 \varepsilon \sigma A_s}\left(\frac{1}{T^3} - \frac{1}{T_i^3}\right)$.</li>
    <li>Untuk $T_{\mathrm{sur}} \gt 0$, lakukan integrasi numerik sederhana (aturan Simpson atau trapesium) pada $\int_{T_i}^T \frac{dT'}{T'^4 - T_{\mathrm{sur}}^4}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: saat $T$ turun dari $600\text{ K}$ ke $300\text{ K}$ dengan $T_{\mathrm{sur}} \approx 0$, suku $(1/T^3 - 1/T_i^3)$ menunjukkan tahap akhir pendinginan berlangsung jauh lebih lambat dibanding awal.</li>
    <li>Latihan: bandingkan hasil solusi $T_{\mathrm{sur}} = 0$ dengan integrasi numerik untuk $T_{\mathrm{sur}} = 250\text{ K}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada lingkungan vakum bersih; adanya konveksi sisa pada vakum rendah memerlukan penambahan suku $h_c$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep radiasi simultan pada Subbab 3B dan relevan untuk perlakuan panas vakum.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan konstanta waktu eksponensial $\tau$ untuk radiasi murni saat rentang temperatur sangat besar.</li>
    <li>Mengasumsikan emisivitas permukaan tidak berubah ketika terjadi oksidasi pada temperatur tinggi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Temperatur fluida sekitar berubah terhadap waktu (tangga, tanjakan, harmonik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan respons benda berkapasitansi terpusat terhadap gangguan temperatur fluida sekitar yang berbentuk fungsi tanjakan (ramp) atau sinusoidal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Respons terhadap fungsi tanjakan $T_\infty(t) = T_i + \beta t$ dan munculnya keterlambatan suhu tunak (lag) sebesar $\beta\tau_t$.</li>
    <li>Respons terhadap gelombang sinusoidal $T_\infty(t) = T_m + A_\infty \sin(\omega t)$: peredaman amplitudo dan pergeseran fase.</li>
    <li>Penerapan praktis pada pemanasan bertahap tungku perlakuan panas dan variasi suhu udara harian.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.1; Bergman dkk. (2018), Bab 5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor redaman amplitudo $M = \frac{1}{\sqrt{1 + (\omega \tau_t)^2}}$ dan sudut fase keterlambatan $\phi = \arctan(\omega \tau_t)$ dengan $\omega = 2\pi/P$ ($\mathrm{rad/s}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan umum: $\tau_t \frac{dT}{dt} + T = T_\infty(t)$.</li>
    <li>Respons tanjakan: $T(t) = T_i + \beta(t - \tau_t) + \beta\tau_t e^{-t/\tau_t}$ (untuk $t \gg \tau_t$, keterlambatan tetap $\Delta T = \beta \tau_t$).</li>
    <li>Respons periodik tunak: $T(t) = T_m + \frac{A_\infty}{\sqrt{1+(\omega\tau_t)^2}}\sin(\omega t - \phi)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: komponen baja berkonstanta waktu $\tau_t = 400{,}68\text{ s}$ dalam udara bervariasi periodik ($P = 3600\text{ s}$, $\omega = 0{,}001745\text{ rad/s}$) memiliki $\omega\tau_t = 0{,}699$ sehingga amplitudo suhunya teredam menjadi $M = 0{,}819$ ($81{,}9\\%$).</li>
    <li>Latihan: hitung keterlambatan temperatur bila laju pemanasan tungku adalah $\beta = 5\text{ K/menit}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup teori sistem kendali maupun kalibrasi sensor termometer secara khusus (rumpun Sensor dan Aktuator).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan konseptual menuju propagasi gelombang termal dinding gedung pada Bab 15–16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira temperatur benda mengikuti puncak temperatur udara seketika tanpa pergeseran fase.</li>
    <li>Lupa mengonversi periode dari jam atau menit ke detik sebelum mengalikan dengan $\tau_t$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Sifat termal bergantung temperatur dan metode langkah-demi-langkah (Euler)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan skema diskritisasi waktu eksplisit sederhana ketika $c_p(T)$, $k(T)$, atau $h(T)$ berubah signifikan sepanjang rentang operasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi tajam panas jenis $c_p(T)$ di dekat titik transformasi fasa (misalnya titik Curie baja).</li>
    <li>Skema Euler maju untuk persamaan diferensial biasa kapasitansi terpusat dan syarat kestabilan $\Delta t \le \tau_{\min}$.</li>
    <li>Validasi konvergensi dengan memperkecil langkah waktu $\Delta t$ hingga separuhnya.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.9; Hahn &amp; Özışık (2012), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan diskrit Euler maju: $T^{n+1} = T^n + \frac{\Delta t}{\rho V c_p(T^n)}\left[\dot{q}V - h(T^n)A_s(T^n - T_\infty^n)\right]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan langkah waktu awal $\Delta t \le 0{,}05\,\tau_t$ agar galat pemotongan lokal tetap kecil.</li>
    <li>Perbarui nilai $h(T^n)$ dan $c_p(T^n)$ di setiap langkah waktu.</li>
    <li>Uji ulang dengan $\Delta t / 2$ dan pastikan perubahan temperatur target kurang dari $0{,}5\\%$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pemodelan pendinginan bola baja dengan $\tau_t = 64{,}11\text{ s}$ pada langkah $\Delta t = 2\text{ s}$ ($\Delta t/\tau_t = 0{,}031$) memberikan kestabilan tinggi dan deviasi kurang dari $1{,}6\\%$ dibanding solusi eksak eksponensial.</li>
    <li>Latihan: tunjukkan apa yang terjadi secara matematis jika dipilih $\Delta t = 2{,}5\,\tau_t$ pada metode Euler maju (osilasi divergen).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas integrasi numerik ODE satu simpul; tidak mencakup CFD ataupun FEM transien 3-D.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna langsung pada simulasi *quenching* dengan kurva didih $h(T_s)$ di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih langkah waktu terlalu besar sehingga larutan berosilasi melampaui $T_\infty$.</li>
    <li>Menggunakan sifat termal pada temperatur ruang untuk proses perlakuan panas $800^\circ\text{C}$.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 4: Pendinginan dan Pemanasan Benda Padat dalam Fluida Berbagai Regim</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengaitkan koefisien konveksi eksternal $h$ dari fluida pendingin/pemanas (udara tenang, udara paksa, oli, dan air) terhadap performa respons termal benda padat panas, termasuk pertimbangan keselamatan uap, agitasi, dan penentuan waktu siklus.</p>

  <details>
  <summary><h3>A. Pengaruh regim fluida terhadap bilangan Biot dan konstanta waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan efek udara tenang, udara paksa, oli, dan air terhadap nilai $h$, $\mathrm{Bi}$, dan laju pendinginan benda padat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Orde besar khas $h$: konveksi alami gas ($5$–$25$), udara paksa ($25$–$250$), cairan paksa/oli ($50$–$1000$), dan air teragitasi/didih ($1000$–$10000\text{ W/(m}^2\cdot\text{K)}$).</li>
    <li>Transisi model dari kapasitansi terpusat ke model spasial saat medium pendingin berganti dari udara ke air.</li>
    <li>Dampak koefisien konveksi tinggi terhadap gradien tegangan termal internal benda.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 1.2 &amp; Bab 5.2; Çengel &amp; Ghajar (2020), Bab 1.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio laju pendinginan awal antara dua media bernilai $q_1''/q_2'' = h_1/h_2$ pada selisih suhu awal yang sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi rentang $h$ sesuai media dan kecepatan aliran.</li>
    <li>Hitung $\mathrm{Bi} = h L_c / k$ untuk setiap kandidat fluida.</li>
    <li>Tentukan apakah pendinginan dikendalikan oleh resistansi eksternal ($\mathrm{Bi} \ll 1$) atau konduksi internal ($\mathrm{Bi} \gg 1$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung (bola baja $r = 0{,}025\text{ m}$): pada udara paksa ($h = 80$) diperoleh $\mathrm{Bi} = 0{,}0148$, $\tau = 400{,}68\text{ s}$; pada oli ($h = 500$) diperoleh $\mathrm{Bi} = 0{,}0926$, $\tau = 64{,}11\text{ s}$; pada air teragitasi ($h = 3000$) diperoleh $\mathrm{Bi} = 0{,}5556$ (kapasitansi terpusat tidak lagi sah).</li>
    <li>Latihan: hitung penurunan persentase $\tau$ jika udara tenang ($h = 20$) diganti kipas berkecepatan tinggi ($h = 100$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Nilai $h$ diberikan sebagai data masukan atau korelasi standar; penurunan rinci korelasi konveksi eksternal tidak diulang di buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan media pencelupan baja pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap menaikkan kecepatan fluida tanpa batas akan terus mempercepat pendinginan pusat benda besar (padahal dibatasi konduksi internal saat $\mathrm{Bi} \gg 1$).</li>
    <li>Menggunakan nilai $h$ konveksi alami saat ada kipas atau agitator aktif.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Konveksi alami sekitar benda padat panas selama pendinginan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu pendinginan secara bertahap ketika $h$ berubah mengikuti penurunan temperatur permukaan pada konveksi alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketergantungan koefisien konveksi alami $h \propto (\Delta T)^{n}$ dengan $n \approx 1/4$ (laminar) hingga $1/3$ (turbulen).</li>
    <li>Efek perlambatan laju pendinginan di tahap akhir akibat melemahnya gaya apung termal.</li>
    <li>Peran simultan radiasi permukaan pada konveksi alami udara tenang.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 9.6; Çengel &amp; Ghajar (2020), Bab 9.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk konveksi alami laminar pada pelat atau bola, $h_c(T) = C_0 (T - T_\infty)^{1/4}$ dengan konstanta $C_0$ ditentukan dari geometri dan sifat udara pada temperatur film $T_f = (T + T_\infty)/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Substitusikan $h_c(T)$ ke neraca energi: $\frac{d\theta}{dt} = -K_0 \theta^{5/4}$ di mana $\theta = T - T_\infty$.</li>
    <li>Integrasi eksak: $t = \frac{4}{K_0}\left(\theta^{-1/4} - \theta_i^{-1/4}\right)$.</li>
    <li>Bila radiasi signifikan, tambahkan suku $-\varepsilon\sigma A_s (T^4 - T_{\mathrm{sur}}^4)$ dan selesaikan dengan langkah waktu kecil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: dibanding $h$ konstan, konveksi alami murni meluruh lebih lambat secara asimtotik karena saat $\theta \to 0$, nilai $h_c \to 0$.</li>
    <li>Latihan: hitung perbandingan waktu pendinginan dari $200^\circ\text{C}$ ke $60^\circ\text{C}$ antara model $h$ konstan ($T_f$ rata-rata) dan model $h_c \propto \theta^{1/4}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas geometri sederhana di udara terbuka; penutup ruang sempit memerlukan korelasi selubung.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi kasus pendinginan lambat (*normalizing*/udara tenang) pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai $h_c$ dari awal suhu tinggi sebagai nilai tetap sepanjang pendinginan hingga mendekati suhu ruang.</li>
    <li>Mengabaikan radiasi pada udara tenang.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Konveksi paksa aliran melintang pada bola dan silinder</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan waktu pendinginan benda berbentuk bola atau silinder dalam aliran udara/cairan paksa.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Korelasi ringkas Whitaker untuk bola dan Churchill–Bernstein atau Hilpert untuk silinder melintang.</li>
    <li>Penentuan temperatur film $T_f$ dan bilangan Reynolds $\mathrm{Re}_D = U_\infty D / \nu$.</li>
    <li>Dampak perubahan kecepatan aliran terhadap konstanta waktu $\tau_t \propto U_\infty^{-m}$ ($m \approx 0{,}5$–$0{,}6$).</li>
    <li>Sumber: Bergman dkk. (2018), Bab 7.4–7.5; Çengel &amp; Ghajar (2020), Bab 7.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bilangan Nusselt $\mathrm{Nu}_D = h D / k_f$ memakai konduktivitas termal **fluida** $k_f$, berbeda dengan $\mathrm{Bi}$ yang memakai konduktivitas **padatan** $k_s$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\mathrm{Re}_D$ dan $\mathrm{Pr}$ pada $T_f$.</li>
    <li>Tentukan $\mathrm{Nu}_D$, lalu $h = \mathrm{Nu}_D k_f / D$.</li>
    <li>Hitung $\mathrm{Bi} = h L_c / k_s$ dan pilih metode kapasitansi terpusat atau Heisler.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh skala kecepatan: menaikkan kecepatan udara $4\times$ pada aliran luar silinder ($\mathrm{Nu} \propto \mathrm{Re}^{0{,}5}$) menaikkan $h$ sekitar $2\times$ dan memangkas $\tau_t$ separuhnya.</li>
    <li>Latihan: verifikasi apakah peningkatan $h$ tersebut menaikkan $\mathrm{Bi}$ melewati batas $0{,}1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup konfigurasi susunan tabung (bank of tubes) karena telah dibahas khusus pada buku penukar kalor (Buku 42).</p>

  <h4>Keterkaitan</h4>
  <p>Terpakai untuk perancangan terowongan pendingin dan kamar pengering industri.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar antara konduktivitas fluida $k_f$ dan konduktivitas padatan $k_s$ saat menghitung $\mathrm{Bi}$ dari $\mathrm{Nu}$.</li>
    <li>Mengabaikan efek suhu terhadap viskositas kinematik $\nu$ cairan (terutama oli).</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Pendinginan dalam bath fluida terbatas (perubahan $T_\infty$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung temperatur kesetimbangan akhir dan respons waktu saat benda padat panas dicelupkan ke dalam tangki fluida bervolume terbatas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Neraca energi gabungan antara benda padat ($C_1 = m_1 c_{p,1}$) dan bath fluida ($C_2 = m_2 c_{p,2}$).</li>
    <li>Temperatur kesetimbangan termal akhir $T_{\mathrm{eq}} = (C_1 T_{1,i} + C_2 T_{2,i})/(C_1 + C_2)$.</li>
    <li>Konstanta waktu sistem terkopel $\tau_{\mathrm{sys}} = \frac{1}{h A_s (1/C_1 + 1/C_2)}$.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.1; Bergman dkk. (2018), Bab 5.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem dua simpul terkopel dengan kapasitas termal $C_1$ dan $C_2$ ($\mathrm{J/K}$) memiliki laju perubahan beda suhu $\Delta T(t) = T_1(t) - T_2(t) = (T_{1,i} - T_{2,i}) e^{-t/\tau_{\mathrm{sys}}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $C_1$, $C_2$, dan $T_{\mathrm{eq}}$.</li>
    <li>Hitung $\tau_{\mathrm{sys}} = \frac{C_1 C_2}{h A_s (C_1 + C_2)}$.</li>
    <li>Temperatur masing-masing komponen: $T_1(t) = T_{\mathrm{eq}} + (T_{1,i} - T_{\mathrm{eq}})e^{-t/\tau_{\mathrm{sys}}}$ dan $T_2(t) = T_{\mathrm{eq}} - (T_{\mathrm{eq}} - T_{2,i})e^{-t/\tau_{\mathrm{sys}}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh desain tangki oli: bila $C_2 = 10 C_1$, maka kenaikan suhu oli maksimum hanya $\sim 9{,}1\\%$ dari selisih suhu awal dan $\tau_{\mathrm{sys}}$ lebih cepat $\sim 9{,}1\\%$ dibanding bath tak terhingga.</li>
    <li>Latihan: tentukan massa oli minimum agar suhu oli tidak naik lebih dari $15^\circ\text{C}$ saat mencelupkan $50\text{ kg}$ baja dari $850^\circ\text{C}$ ke oli $40^\circ\text{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan fluida dalam tangki tercampur sempurna dan tangki terisolasi sempurna terhadap lingkungan luar.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai untuk penentuan kapasitas tangki pada fasilitas *quenching* (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap suhu fluida tangki selalu tetap seperti $T_\infty$ konstan padahal massa fluida terlalu kecil.</li>
    <li>Melupakan risiko nyala api (*flash point*) jika kenaikan suhu oli melampaui batas aman.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Pemanasan benda padat dalam tungku bertemperatur tetap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan simetri matematis pemanasan dan pendinginan serta menghitung kebutuhan energi tungku selama siklus pemanasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat simetri persamaan energi linear: pemanasan ($T_i \lt T_\infty$) memakai rumus eksponensial identik dengan pendinginan ($T_i \gt T_\infty$).</li>
    <li>Energi total yang masuk ke benda selama waktu pemanasan $t$ beserta laju puncak di saat awal.</li>
    <li>Peran waktu tahan (*soaking time*) untuk menjamin temperatur pusat benda seragam.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2; Heisler (1947), <em>Trans. ASME</em> 69(3).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur tak berdimensi $\theta^*(t) = \frac{T(t) - T_\infty}{T_i - T_\infty}$ selalu bernilai antara $0$ dan $1$, baik saat pemanasan maupun pendinginan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung energi tersimpan: $Q_{\mathrm{masuk}}(t) = m c_p [T(t) - T_i]$.</li>
    <li>Daya pemanasan awal sesaat: $q(0) = h A_s (T_\infty - T_i)$.</li>
    <li>Pastikan efisiensi tungku diperhitungkan saat menentukan daya listrik/bahan bakar terpasang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memanaskan pelat aluminium $10\text{ mm}$ ($L_c = 0{,}005\text{ m}$, $\tau_t = 48{,}48\text{ s}$) dari $25^\circ\text{C}$ dalam tungku $225^\circ\text{C}$ mencapai $205^\circ\text{C}$ ($90\\%$ respons) dalam $111{,}62\text{ s}$.</li>
    <li>Latihan: tentukan waktu *soaking* tambahan jika benda adalah silinder baja berdiameter besar yang memiliki $\mathrm{Bi} = 0{,}4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemanasan induksi elektromagnetik frekuensi tinggi secara rinci maupun perpindahan kalor tungku radiasi multi-zona.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke Bab 8–10 untuk kasus benda berpenampang tebal di tungku.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan waktu tercapainya temperatur permukaan dengan temperatur inti benda tebal.</li>
    <li>Mengabaikan kehilangan panas lewat pintu dan dinding tungku saat menghitung daya pemanas.</li>
  </ul>

  </details>

  <details>
  <summary><h3>F. Pertimbangan keselamatan termal, kejutan termal, dan penguapan media</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali batas keselamatan praktis saat pendinginan cepat, meliputi selimut uap (*vapor blanket*), kejutan termal, dan titik nyala oli.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fenomena selimut uap Leidenfrost pada pencelupan air atau oli bersuhu jauh di atas titik didih fluida.</li>
    <li>Tegangan termal permukaan–inti akibat perbedaan suhu sesaat $\Delta T = |T_0 - T_s|$.</li>
    <li>Prosedur keselamatan dasar: ventilasi uap, batas temperatur kerja maksimum media oli, dan alat pelindung panas.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 10.2; Bergman dkk. (2018), Bab 10.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perkiraan kasar tegangan termal permukaan akibat penahanan pemuaian bebas: $\sigma_{\mathrm{th}} \approx \frac{E \alpha_L \Delta T}{1 - \nu_P}$, dengan $E$ modulus elastisitas ($\mathrm{Pa}$), $\alpha_L$ koefisien muai panjang ($\mathrm{K^{-1}}$), dan $\nu_P$ rasio Poisson.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pantau $\Delta T = |T_0 - T_s|$ selama fase pendinginan awal.</li>
    <li>Bila media pendingin berupa oli, pastikan suhu curah berada jauh di bawah *flash point* dengan agitasi cukup.</li>
    <li>Untuk material getas (keramik/kaca), batasi laju pendinginan agar $\sigma_{\mathrm{th}}$ tetap di bawah kekuatan tarik izin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh risiko kejutan termal: perbedaan suhu $150\text{ K}$ pada baja ($E = 200\text{ GPa}$, $\alpha_L = 12\times 10^{-6}\text{ K}^{-1}$, $\nu_P = 0{,}3$) menghasilkan potensi tegangan $\sim 514\text{ MPa}$ bila tertahan penuh.</li>
    <li>Latihan: jelaskan mengapa agitasi cairan mengurangi ketebalan selimut uap dan mempercepat pendinginan di zona didih film.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis tegangan mekanis elastis-plastis rinci berada di luar cakupan buku perpindahan kalor ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari strategi pemilihan media *quenching* di Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap semua fluida berkapasitas panas tinggi aman dipakai langsung pada baja $850^\circ\text{C}$ tanpa memperhatikan titik nyala atau uap bertekanan.</li>
    <li>Menghitung $\sigma_{\mathrm{th}}$ menggunakan model kapasitansi terpusat yang justru mengasumsikan $\Delta T = 0$.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 5: Penyelesaian Analitik Dinding Semi-Infinit: Kondisi Batas Temperatur Konstan</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan model dinding semi-infinit beserta fungsi galat Gauss (error function) untuk menyelesaikan persoalan konduksi transien berdurasi singkat ketika gangguan panas belum menembus batas belakang benda.</p>

  <details>
  <summary><h3>A. Konsep benda semi-infinit dan kriteria kedalaman penetrasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kapan suatu benda nyata dapat dimodelkan sebagai dinding semi-infinit dengan tingkat ketelitian teknik yang memadai.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi fisis benda semi-infinit: daerah $0 \le x \lt \infty$ yang hanya memiliki satu permukaan aktif di $x = 0$.</li>
    <li>Syarat waktu pendek agar temperatur sisi belakang tetap mendekati $T_i$.</li>
    <li>Kriteria praktis ketebalan minimum $L_{\mathrm{min}} \ge 2\text{–}3\sqrt{4\alpha t}$ atau bilangan Fourier $\mathrm{Fo} \lt 0{,}05$–$0{,}2$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Carslaw &amp; Jaeger (1986), Bab 2.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variabel keserupaan (*similarity variable*) $\eta = \frac{x}{2\sqrt{\alpha t}}$ adalah koordinat tak berdimensi gabungan ruang dan waktu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bandingkan ketebalan pelat aktual $L$ terhadap kedalaman penetrasi $\delta_{99} \approx 3{,}64\sqrt{\alpha t}$ (pada $\eta \approx 1{,}82$, $\mathrm{erfc}(\eta) \approx 0{,}01$).</li>
    <li>Jika $L \ge \delta_{99}$, pengaruh dinding belakang di bawah $1\\%$ sehingga model semi-infinit sangat akurat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung pada beton ($\alpha = 7{,}0\times 10^{-7}\text{ m}^2/\text{s}$) selama $12\text{ jam}$ ($43200\text{ s}$): skala difusi $\delta_p = 2\sqrt{\alpha t} = 34{,}78\text{ cm}$ dan kedalaman penetrasi $90\\%$ ($\eta = 1{,}1631$) adalah $\delta_{90} = 40{,}45\text{ cm}$.</li>
    <li>Latihan: hitung berapa lama pelat beton tebal $0{,}20\text{ m}$ tetap boleh dimodelkan sebagai semi-infinit.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk dimensi satu arah dan waktu pengamatan pendek sebelum gelombang termal memantul dari sisi belakang.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari Bab 6 (fluks konstan dan konveksi) serta Bab 12 (pemanasan lokal pengelasan).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai rumus semi-infinit untuk pelat logam tipis setelah beberapa detik pemanasan.</li>
    <li>Menyamakan batas $\mathrm{Fo} \lt 0{,}2$ untuk semua kondisi batas tanpa memeriksa posisi $x$ yang ditinjau.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Transformasi keserupaan dan fungsi galat Gauss (erf dan erfc)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan diferensial biasa keserupaan serta menghitung nilai fungsi galat $\mathrm{erf}(\eta)$ dan $\mathrm{erfc}(\eta)$ secara tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Substitusi variabel $\eta = x/(2\sqrt{\alpha t})$ yang mereduksi PDE difusi menjadi ODE orde dua $d^2\theta^*/d\eta^2 + 2\eta\,d\theta^*/d\eta = 0$.</li>
    <li>Definisi integral fungsi galat $\mathrm{erf}(\eta) = \frac{2}{\sqrt{\pi}}\int_0^\eta e^{-u^2}\,du$ dan komplemennya $\mathrm{erfc}(\eta) = 1 - \mathrm{erf}(\eta)$.</li>
    <li>Nilai batas penting: $\mathrm{erf}(0) = 0$, $\mathrm{erf}(1) \approx 0{,}8427$, $\mathrm{erf}(\infty) = 1$.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 6.2; Carslaw &amp; Jaeger (1986), Bab 2.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi galat $\mathrm{erf}(\eta)$ bersifat ganjil ($\mathrm{erf}(-\eta) = -\mathrm{erf}(\eta)$) dan turunannya $\frac{d}{d\eta}\mathrm{erf}(\eta) = \frac{2}{\sqrt{\pi}}e^{-\eta^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selesaikan ODE dengan dua kali integrasi dan terapkan syarat batas $\eta = 0$ serta $\eta \to \infty$.</li>
    <li>Gunakan fungsi `math.erf` di Python, kalkulator ilmiah, atau tabel standar dengan interpolasi linear.</li>
    <li>Hitung fluks kalor dengan menurunkannya terhadap $x$ menggunakan aturan rantai $\partial\eta/\partial x = 1/(2\sqrt{\alpha t})$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh evaluasi: pada $\eta = 0{,}4313$, diperoleh $\mathrm{erf}(0{,}4313) = 0{,}4581$ dan $\mathrm{erfc}(0{,}4313) = 0{,}5419$.</li>
    <li>Latihan: buktikan bahwa turunan kedua dari $\mathrm{erf}(\eta)$ memenuhi $f''(\eta) + 2\eta f'(\eta) = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan tabel seri asimtotik lanjutan untuk $\eta \gg 1$ maupun fungsi galat kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Fungsi $\mathrm{erf}$ dan $\mathrm{erfc}$ dipakai ulang pada seluruh subbab Bab 5, 6, 7, dan 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menaruh konstanta $2$ di dalam akar pada definisi $\eta = x/(2\sqrt{\alpha t})$.</li>
    <li>Tertukar antara nilai $\mathrm{erf}(\eta)$ dan $\mathrm{erfc}(\eta)$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Profil temperatur untuk kondisi batas permukaan konstan $T_s$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung temperatur di setiap kedalaman $x$ dan waktu $t$ ketika permukaan $x = 0$ diubah seketika ke $T_s$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penulisan solusi eksak $\frac{T(x,t) - T_s}{T_i - T_s} = \mathrm{erf}\!\left(\frac{x}{2\sqrt{\alpha t}}\right)$.</li>
    <li>Bentuk ekivalen $\frac{T(x,t) - T_i}{T_s - T_i} = \mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right)$.</li>
    <li>Penentuan waktu mencapai temperatur kritis tertentu di kedalaman $x$ dengan inversi tabel/numerik $\mathrm{erf}$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Çengel &amp; Ghajar (2020), Bab 4.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur awal $T_i$ seragam untuk semua $x \gt 0$; pada $t \gt 0$, permukaan langsung dikunci pada $T_s$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\eta = x/(2\sqrt{\alpha t})$.</li>
    <li>Evaluasi $\mathrm{erf}(\eta)$, lalu hitung $T(x,t) = T_s + (T_i - T_s)\,\mathrm{erf}(\eta)$.</li>
    <li>Untuk mencari waktu $t$ pada suhu target $T$, cari $\eta$ dari $\mathrm{erf}(\eta) = (T - T_s)/(T_i - T_s)$, lalu $t = x^2/(4\alpha\eta^2)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: blok beton ($T_i = 25^\circ\text{C}$, $\alpha = 7{,}0\times 10^{-7}\text{ m}^2/\text{s}$) permukaannya dijaga pada $T_s = -10^\circ\text{C}$. Setelah $12\text{ jam}$ di kedalaman $x = 0{,}15\text{ m}$, $\eta = 0{,}4313$, $\mathrm{erf} = 0{,}4581$, sehingga $T(0{,}15\text{ m}, 12\text{ jam}) = 6{,}03^\circ\text{C}$.</li>
    <li>Latihan: hitung kedalaman garis beku $T = 0^\circ\text{C}$ pada kasus yang sama (tanpa memperhitungkan kalor laten es).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan perubahan fasa/kalor laten pembekuan air di dalam tanah (persoalan Stefan berada di luar cakupan buku ini).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada penanaman pipa air bawah tanah dan kedalaman penetrasi panas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan rumus ini ketika permukaan sebenarnya terpapar udara konvektif berkoefisien $h$ kecil.</li>
    <li>Mengabaikan konversi satuan waktu dari jam ke detik.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Fluks kalor permukaan $q_s''(t)$ dan energi total terserap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks kalor sesaat dan energi kalor kumulatif per satuan luas yang menembus permukaan benda semi-infinit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan fluks permukaan $q_s''(t) = -k(\partial T/\partial x)_{x=0} = \frac{k(T_s - T_i)}{\sqrt{\pi \alpha t}}$.</li>
    <li>Sifat singularitas matematis $q_s'' \to \infty$ saat $t \to 0^+$ akibat lonjakan suhu ideal seketika.</li>
    <li>Integrasi energi kumulatif $Q''(t) = \int_0^t q_s''(t')\,dt' = \frac{2k(T_s - T_i)}{\sqrt{\pi\alpha}}\sqrt{t}$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Carslaw &amp; Jaeger (1986), Bab 2.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluks $q_s''(t)$ bersatuan $\mathrm{W/m^2}$ dan dapat ditulis memakai efusivitas termal: $q_s''(t) = \frac{e(T_s - T_i)}{\sqrt{\pi t}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $e = \sqrt{k\rho c_p}$ atau $\sqrt{\pi\alpha t}$.</li>
    <li>Evaluasi $q_s''(t) = k(T_s - T_i)/\sqrt{\pi\alpha t}$; tanda negatif berarti panas mengalir keluar benda ($T_s \lt T_i$).</li>
    <li>Hitung energi total kumulatif $Q''(t) = 2 q_s''(t) \cdot t$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung pada beton ($k = 1{,}4\text{ W/(m}\cdot\text{K)}$, $\alpha = 7{,}0\times 10^{-7}\text{ m}^2/\text{s}$, $T_s = -10^\circ\text{C}$, $T_i = 25^\circ\text{C}$) pada $t = 12\text{ jam}$: $q_s'' = -158{,}98\text{ W/m}^2$ (tanda minus menunjukkan pelepasan kalor ke permukaan dingin).</li>
    <li>Latihan: hitung energi total per $\mathrm{m}^2$ yang dilepas beton tersebut selama $12\text{ jam}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fluks tak terhingga di $t = 0$ merupakan idealisasi matematis; kondisi riil dibatasi resistansi konveksi atau kontak permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi tolok ukur banding terhadap kasus fluks konstan dan konveksi pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira total energi kumulatif sebanding dengan $t$ seperti pada kondisi tunak, padahal sebanding dengan $\sqrt{t}$.</li>
    <li>Salah membaca tanda arah fluks kalor.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Solusi superposisi untuk pulsa temperatur permukaan singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip superposisi linear untuk menghitung respons dinding semi-infinit akibat pemanasan sementara yang kemudian dikembalikan ke suhu awal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linearitas persamaan difusi kalor memungkinkan penjumlahan dua solusi tangga temperatur yang bergeser waktu $t_0$.</li>
    <li>Bentuk respons untuk $t \gt t_0$: perbedaan dua fungsi $\mathrm{erfc}$ dengan waktu $t$ dan $t - t_0$.</li>
    <li>Perilaku puncak temperatur di kedalaman $x \gt 0$ yang tiba setelah sumber di permukaan dipadamkan.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 6.2; Carslaw &amp; Jaeger (1986), Bab 2.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pulsa dari $0$ ke $t_0$ bersuhu $T_s$, pada $t \gt t_0$ berlaku $T(x,t) - T_i = (T_s - T_i)\left[\mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right) - \mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha(t - t_0)}}\right)\right]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk $t \le t_0$, gunakan solusi tangga tunggal Subbab 5C.</li>
    <li>Untuk $t \gt t_0$, kurangkan efek pemadaman yang dimulai pada waktu $t - t_0$.</li>
    <li>Periksa secara fisis bahwa $T(x,t) \to T_i$ saat $t \to \infty$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh kualitatif: gelombang panas permukaan $t_0 = 60\text{ s}$ dapat terus menaikkan suhu pada kedalaman tertentu beberapa saat setelah permukaan sendiri kembali dingin.</li>
    <li>Latihan: buktikan bahwa rumus superposisi menghasilkan $T(0, t) = T_i$ tepat untuk semua $t \gt t_0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah untuk persamaan linear dengan sifat termal konstan; teorema Duhamel integral umum tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Memberikan gambaran awal siklus termal pengelasan pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengurangkan dua nilai waktu sebelum dimasukkan ke dalam fungsi $\mathrm{erfc}$ alih-alih mengurangkan kedua nilai $\mathrm{erfc}$-nya.</li>
    <li>Menerapkan rumus untuk $t \lt t_0$.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 6: Dinding Semi-Infinit: Fluks Kalor Konstan dan Kondisi Batas Konveksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyelesaikan dua kondisi batas industri terpenting pada model semi-infinit: fluks kalor permukaan konstan (relevan untuk laser, las, dan radiasi surya) serta konveksi permukaan (relevan untuk pendinginan/pemanasan singkat benda masif).</p>

  <details>
  <summary><h3>A. Solusi dinding semi-infinit dengan fluks kalor permukaan konstan $q_0''$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung distribusi temperatur dan kenaikan temperatur permukaan benda akibat fluks kalor konstan yang diterapkan sejak $t = 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi batas Neumann $-k(\partial T/\partial x)_{x=0} = q_0''$ yang bersifat tetap sepanjang waktu.</li>
    <li>Solusi tertutup yang melibatkan gabungan suku eksponensial $\exp(-\eta^2)$ dan komplemen fungsi galat $\mathrm{erfc}(\eta)$.</li>
    <li>Rumus khusus temperatur permukaan $x = 0$ yang naik sebanding dengan $\sqrt{t}$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Carslaw &amp; Jaeger (1986), Bab 2.9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fluks kalor permukaan konstan $q_0''$ ($\mathrm{W/m^2}$) positif bila panas masuk ke dalam benda dari $x = 0$ menuju $x \gt 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Distribusi temperatur umum: $T(x,t) - T_i = \frac{2 q_0'' \sqrt{\alpha t / \pi}}{k}\exp\!\left(-\frac{x^2}{4\alpha t}\right) - \frac{q_0'' x}{k}\mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right)$.</li>
    <li>Temperatur permukaan ($x = 0$): $T(0,t) = T_i + \frac{2 q_0''}{k}\sqrt{\frac{\alpha t}{\pi}} = T_i + \frac{2 q_0''}{e}\sqrt{\frac{t}{\pi}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung pada baja karbon ($k = 45\text{ W/(m}\cdot\text{K)}$, $\alpha = 1{,}170\times 10^{-5}\text{ m}^2/\text{s}$, $T_i = 25^\circ\text{C}$) dengan $q_0'' = 500\text{ kW/m}^2$ selama $t = 2\text{ s}$: suhu permukaan naik ke $T_s = 85{,}65^\circ\text{C}$, dan pada kedalaman $x = 5\text{ mm}$ ($\eta = 0{,}5168$) diperoleh $T(5\text{ mm}, 2\text{ s}) = 45{,}61^\circ\text{C}$.</li>
    <li>Latihan: hitung fluks $q_0''$ yang diperlukan agar permukaan baja tersebut mencapai $150^\circ\text{C}$ tepat dalam $2\text{ s}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kehilangan radiasi/konveksi dari permukaan yang memanas dan menganggap tidak ada pelelehan.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada analisis penetrasi pemanasan laser dan pengelasan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira temperatur permukaan naik secara linear terhadap $t$ (padahal $\propto \sqrt{t}$).</li>
    <li>Melupakan suku kedua $-\frac{q_0'' x}{k}\mathrm{erfc}(\eta)$ saat menghitung suhu di kedalaman $x \gt 0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Solusi dinding semi-infinit dengan kondisi batas konveksi permukaan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung profil temperatur dan laju perpindahan kalor benda semi-infinit yang permukaannya terpapar fluida konvektif $h, T_\infty$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi batas Robin $-k(\partial T/\partial x)_{x=0} = h[T_\infty - T(0,t)]$.</li>
    <li>Munculnya parameter gabungan baru $\frac{h\sqrt{\alpha t}}{k}$ sebagai indikator kedekatan suhu permukaan terhadap $T_\infty$.</li>
    <li>Perilaku asimtotik menuju solusi $T_s = T_\infty$ saat $\frac{h\sqrt{\alpha t}}{k} \gg 1$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Çengel &amp; Ghajar (2020), Bab 4.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter konveksi semi-infinit didefinisikan $\gamma = \frac{h\sqrt{\alpha t}}{k}$ (tidak bersatuan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Solusi umum: $\frac{T(x,t) - T_i}{T_\infty - T_i} = \mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}}\right) - \exp\!\left(\frac{hx}{k} + \frac{h^2\alpha t}{k^2}\right)\mathrm{erfc}\!\left(\frac{x}{2\sqrt{\alpha t}} + \frac{h\sqrt{\alpha t}}{k}\right)$.</li>
    <li>Kasus khusus permukaan ($x = 0$): $\frac{T(0,t) - T_i}{T_\infty - T_i} = 1 - \exp(\gamma^2)\,\mathrm{erfc}(\gamma)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: blok baja ($T_i = 25^\circ\text{C}$, $k = 45$, $\alpha = 1{,}170\times 10^{-5}\text{ m}^2/\text{s}$) dipanaskan fluida $T_\infty = 800^\circ\text{C}$ dengan $h = 1000\text{ W/(m}^2\cdot\text{K)}$ selama $t = 10\text{ s}$. Parameter $\gamma = 0{,}2404$, rasio suhu permukaan $0{,}2224$, sehingga $T(0, 10\text{ s}) = 197{,}39^\circ\text{C}$.</li>
    <li>Latihan: jelaskan mengapa nilai $T(0, 10\text{ s})$ masih jauh di bawah $800^\circ\text{C}$ meski $h$ cukup tinggi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Waspadai luapan numerik (*overflow*) saat menghitung $\exp(u^2)\,\mathrm{erfc}(u)$ untuk argumen besar $u \gt 25$; gunakan fungsi terenskala `erfcx(u)` pada perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan awal sebelum beralih ke peta Heisler (Bab 8–10) saat waktu memanjang.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $\exp(\gamma^2)$ dan $\mathrm{erfc}(\gamma)$ terpisah ketika $\gamma$ besar sehingga komputer menampilkan `inf * 0 = nan`.</li>
    <li>Menukar tanda $T_\infty - T_i$ sehingga diperoleh temperatur yang melampaui suhu fluida.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Stabilitas komputasi fungsi $\mathrm{erfcx}(u) = e^{u^2}\mathrm{erfc}(u)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah galat luapan numerik ketika mengevaluasi solusi semi-infinit konveksi menggunakan fungsi galat terenskala $\mathrm{erfcx}$ atau aproksimasi asimtotik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab *overflow* pada aritmetika *floating-point* IEEE 754 (nilai $\exp(710) = \infty$).</li>
    <li>Identitas $\exp(a + b^2)\,\mathrm{erfc}(c + b) = \exp(a - c^2 - 2bc)\,\mathrm{erfcx}(c + b)$ dengan argumen eksponen selalu negatif atau nol.</li>
    <li>Aproksimasi asimtotik sederhana untuk $u \gg 1$: $\mathrm{erfcx}(u) \approx \frac{1}{\sqrt{\pi} u}\left(1 - \frac{1}{2u^2}\right)$.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 6; Bergman dkk. (2018), Bab 5.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fungsi `scipy.special.erfcx(u)` mengembalikan nilai berhingga dan sangat akurat untuk seluruh $u \ge 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Misalkan $c = x/(2\sqrt{\alpha t})$ dan $b = h\sqrt{\alpha t}/k$, sehingga $a = hx/k = 2bc$.</li>
    <li>Substitusi eksponensial: $\exp(2bc + b^2)\,\mathrm{erfc}(c+b) = \exp(-c^2)\,\mathrm{erfcx}(c+b)$.</li>
    <li>Rumus stabil penuh: $\frac{T(x,t)-T_i}{T_\infty - T_i} = \mathrm{erfc}(c) - \exp(-c^2)\,\mathrm{erfcx}(c+b)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $c = 0$ dan $b = 30$, ekspresi klasik `exp(900)*erfc(30)` gagal (*overflow*), sementara `erfcx(30)` langsung menghasilkan $\approx 0{,}01880$.</li>
    <li>Latihan: bandingkan hasil aproksimasi asimtotik $1/(\sqrt{\pi}\cdot 30)$ terhadap nilai `erfcx(30)`.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada ketahanan komputasi rumus analitik; tidak membahas pustaka numerik PDE.</p>

  <h4>Keterkaitan</h4>
  <p>Penting saat memprogram kurva pendinginan *quenching* dan verifikasi Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencoba menyelesaikan `NaN` dengan membulatkan nilai $h$ atau $t$ secara sembarangan.</li>
    <li>Lupa suku $\exp(-c^2)$ pada bagian $x \gt 0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Perbandingan ketiga kondisi batas semi-infinit (Dirichlet, Neumann, Robin)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kondisi batas semi-infinit paling representatif bagi persoalan lapangan dan membandingkan profil suhunya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil permukaan: konstan seketika (Dirichlet), naik $\propto \sqrt{t}$ (Neumann), atau naik asimtotik menuju $T_\infty$ (Robin).</li>
    <li>Perbandingan fluks permukaan awal: tak terhingga (Dirichlet), konstan (Neumann), dan terbatas $h(T_\infty - T_i)$ (Robin).</li>
    <li>Daftar periksa diagnostik penentuan model dari deskripsi eksperimen atau proses industri.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Çengel &amp; Ghajar (2020), Bab 4.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada waktu sangat pendek ($t \to 0^+$), solusi Robin mendekati perilaku Neumann dengan $q_0'' \approx h(T_\infty - T_i)$, sedangkan pada waktu panjang ($h\sqrt{\alpha t}/k \gg 1$) mendekati perilaku Dirichlet $T_s = T_\infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung parameter $\gamma = h\sqrt{\alpha t}/k$.</li>
    <li>Jika $\gamma \lt 0{,}05$, suhu permukaan hampir belum bergerak sehingga fluks mendekati konstan.</li>
    <li>Jika $\gamma \gt 10$, suhu permukaan sudah mendekati $T_\infty$ sehingga solusi Dirichlet dapat dipakai sebagai penyederhanaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh sintesis: baja dengan $h = 1000\text{ W/(m}^2\cdot\text{K)}$ pada $t = 10\text{ s}$ memiliki $\gamma = 0{,}2404$ sehingga berada tepat di wilayah transisi — wajib menggunakan solusi Robin lengkap.</li>
    <li>Latihan: tentukan waktu $t$ saat kasus baja tersebut mencapai $\gamma = 10$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada kondisi media semi-infinit satu dimensi tanpa kehilangan radiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 5–6 sebelum memasuki kontak dua benda pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan profil temperatur Robin dengan Dirichlet saat nilai $h$ kecil.</li>
    <li>Menggunakan solusi Neumann untuk pemanas bertemperatur terkendali (bukan berdaya tetap).</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Superposisi fluks permukaan berubah bertahap (stepped flux)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung respons temperatur benda semi-infinit terhadap profil daya/fluks kalor yang menyala lalu padam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembentukan pulsa fluks $q_0''$ berdurasi $t_p$ melalui pengurangan dua fungsi tangga fluks yang bergeser waktu $t_p$.</li>
    <li>Analisis peluruhan temperatur permukaan setelah pemanasan dihentikan ($t \gt t_p$): $T_s(t) - T_i = \frac{2q_0''}{e\sqrt{\pi}}(\sqrt{t} - \sqrt{t - t_p})$.</li>
    <li>Relevansi praktis pada pemanasan pulsa laser dan siklus kerja pengelasan titik.</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.9; Hahn &amp; Özışık (2012), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi pulsa $t_p$ ($\mathrm{s}$) menghasilkan puncak temperatur permukaan $T_{s,\max} = T_i + \frac{2q_0''}{e}\sqrt{\frac{t_p}{\pi}}$ tepat saat $t = t_p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk $0 \le t \le t_p$: gunakan solusi Neumann Subbab 6A.</li>
    <li>Untuk $t \gt t_p$: kurangkan kontribusi fluks negatif $-q_0''$ yang dimulai pada $t - t_p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh baja $q_0'' = 500\text{ kW/m}^2$ ($t_p = 2\text{ s}$): saat pulsa dimatikan ($t = 2\text{ s}$), $T_s = 85{,}65^\circ\text{C}$. Pada $t = 4\text{ s}$, suhu permukaan turun menjadi $25 + (85{,}65 - 25)(\sqrt{2} - 1) = 50{,}12^\circ\text{C}$.</li>
    <li>Latihan: hitung sisa kenaikan suhu permukaan pada $t = 10\text{ s}$ setelah pulsa berakhir.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memperhitungkan pendinginan balik melalui konduksi ke dalam benda; rugi konveksi/radiasi ke udara diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan siklus pendinginan las pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap suhu permukaan turun kembali menjadi $T_i$ tepat seketika saat sumber panas dimatikan.</li>
    <li>Lupa bahwa peluruhan temperatur permukaan mengikuti $\sqrt{t} - \sqrt{t-t_p}$ bukan eksponensial.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kontak Termal Dua Benda Semi-Infinit dan Efusivitas Termal</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas apa yang terjadi seketika dua benda padat bersuhu awal berbeda disentuhkan secara rapat, menjelaskan peran efusivitas termal dalam menentukan temperatur antarmuka, serta membahas implikasi praktis pada sentuhan kulit, cetakan pengecoran, dan resistansi kontak.</p>

  <details>
  <summary><h3>A. Penurunan temperatur antarmuka saat kontak sempurna dua benda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghitung temperatur antarmuka konstan $T_s$ yang terbentuk saat dua benda semi-infinit disentuhkan sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kontinuitas temperatur ($T_{1}(0,t) = T_{2}(0,t) = T_s$) dan kontinuitas fluks kalor ($q_{1}''(0,t) = -q_{2}''(0,t)$) di bidang kontak.</li>
    <li>Bukti bahwa $T_s$ tidak bergantung waktu selama kedua benda berperilaku semi-infinit.</li>
    <li>Interpretasi $T_s$ sebagai rata-rata terbobot oleh efusivitas termal $e = \sqrt{k\rho c_p}$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Carslaw &amp; Jaeger (1986), Bab 2.15.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efusivitas termal $e_1 = \sqrt{k_1\rho_1 c_{p,1}}$ dan $e_2 = \sqrt{k_2\rho_2 c_{p,2}}$ keduanya bersatuan $\mathrm{W\cdot s^{1/2}/(m^2\cdot K)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Samakan fluks permukaan: $\frac{e_1(T_{1,i} - T_s)}{\sqrt{\pi t}} = \frac{e_2(T_s - T_{2,i})}{\sqrt{\pi t}}$.</li>
    <li>Coret $\sqrt{\pi t}$, sehingga diperoleh $T_s = \frac{e_1 T_{1,i} + e_2 T_{2,i}}{e_1 + e_2}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: blok baja panas ($T_{1,i} = 300^\circ\text{C}$, $e_1 = 13156{,}5$) disentuhkan dengan beton ruang ($T_{2,i} = 25^\circ\text{C}$, $e_2 = 1683{,}3$). Temperatur kontak seketika menjadi $T_s = 268{,}81^\circ\text{C}$ — jauh lebih dekat ke temperatur baja daripada beton.</li>
    <li>Latihan: hitung $T_s$ apabila blok baja tersebut diganti isolator busa ($e \approx 40\text{ W\cdot s}^{1/2}/(\text{m}^2\cdot\text{K})$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan resistansi kontak termal antarmuka serta menganggap kedua benda tidak mengalami pelelehan maupun reaksi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis bahaya luka bakar kontak (Subbab 7C) dan pengecoran logam awal.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung $T_s$ sebagai rata-rata aritmetika $(T_{1,i} + T_{2,i})/2$ tanpa bobot efusivitas.</li>
    <li>Membobot $T_s$ menggunakan konduktivitas $k$ saja atau kapasitas panas $c_p$ saja.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Profil temperatur dan fluks kalor di dalam kedua benda setelah kontak</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung distribusi temperatur $T_1(x,t)$ dan $T_2(x,t)$ serta laju perpindahan kalor antarmuka pada waktu $t \gt 0$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan $T_s$ hasil Subbab 7A sebagai syarat batas Dirichlet untuk masing-masing benda semi-infinit.</li>
    <li>Perbedaan kedalaman penetrasi kedua benda yang berbanding lurus dengan $\sqrt{\alpha_1/\alpha_2}$.</li>
    <li>Perhitungan energi kalor total yang berpindah menyeberangi bidang kontak dalam selang waktu $t$.</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.15; Hahn &amp; Özışık (2012), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Koordinat lokal $x_1 \ge 0$ mengarah ke dalam benda 1, dan $x_2 \ge 0$ mengarah ke dalam benda 2 dari bidang kontak $x = 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Profil benda 1: $T_1(x_1,t) = T_s + (T_{1,i} - T_s)\,\mathrm{erf}\!\left(\frac{x_1}{2\sqrt{\alpha_1 t}}\right)$.</li>
    <li>Profil benda 2: $T_2(x_2,t) = T_s + (T_{2,i} - T_s)\,\mathrm{erf}\!\left(\frac{x_2}{2\sqrt{\alpha_2 t}}\right)$.</li>
    <li>Fluks kontak: $q''(t) = \frac{e_1 e_2}{e_1 + e_2}\cdot\frac{T_{1,i} - T_{2,i}}{\sqrt{\pi t}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan penetrasi baja–beton ($\alpha_1 = 1{,}170\times 10^{-5}$, $\alpha_2 = 6{,}917\times 10^{-7}\text{ m}^2/\text{s}$): pada durasi kontak yang sama, panas menembus baja $\sqrt{16{,}91} = 4{,}11\times$ lebih dalam dibandingkan ke dalam beton.</li>
    <li>Latihan: hitung fluks kalor kontak baja–beton pada $t = 1\text{ s}$ dan $t = 10\text{ s}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sah hingga gangguan termal menyentuh batas belakang salah satu benda.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan metode komposit berlapis pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar menggunakan $\alpha_1$ saat menghitung profil suhu di dalam benda 2.</li>
    <li>Lupa bahwa fluks kontak bersifat sama besar dan berlawanan arah di kedua sisi bidang kontak.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Aplikasi keselamatan sentuhan permukaan dan sensasi termal material</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan teori kontak dua benda semi-infinit untuk menilai risiko luka bakar kontak dan menjelaskan mengapa logam terasa lebih dingin daripada kayu pada suhu sama.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Nilai efusivitas khas bahan: logam ($e \approx 10^4$–$3\times 10^4$), batu/beton ($1500$–$2500$), kulit manusia ($\approx 1100$–$1400$), dan kayu/busa ($40$–$500\text{ W\cdot s}^{1/2}/(\text{m}^2\cdot\text{K})$).</li>
    <li>Analisis suhu kontak sesaat pada kulit ketika menyentuh pipa panas berisolasi vs logam telanjang.</li>
    <li>Penggunaan lapisan pelindung tipis ber-efusivitas rendah untuk menurunkan $T_s$ secara drastis.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Çengel &amp; Ghajar (2020), Bab 4.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang batas nyeri dan risiko luka bakar kontak meningkat tajam bila temperatur antarmuka kulit melampaui kisaran $\sim 45$–$55^\circ\text{C}$ bergantung pada durasi sentuhan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $T_s$ dengan mengambil sifat kulit rata-rata $T_{\mathrm{kulit},i} \approx 35^\circ\text{C}$ dan $e_{\mathrm{kulit}} \approx 1300\text{ W\cdot s}^{1/2}/(\text{m}^2\cdot\text{K})$.</li>
    <li>Bandingkan nilai $T_s$ pada material telanjang terhadap permukaan berlapis isolator/kayu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: benda bersuhu $60^\circ\text{C}$ yang disentuh kulit ($35^\circ\text{C}$, $e=1300$) menghasilkan $T_s = 57{,}8^\circ\text{C}$ bila berbahan baja ($e=13156$), tetapi hanya $T_s \approx 41{,}9^\circ\text{C}$ bila berbahan kayu ringan ($e \approx 500$).</li>
    <li>Latihan: jelaskan mengapa lantai keramik terasa lebih dingin di telapak kaki dibanding karpet meski keduanya berada pada suhu ruang $24^\circ\text{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya memberi estimasi fisika perpindahan kalor permukaan; tidak menggantikan standar keselamatan ergonomis/medis resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan bahan pegangan alat dan lapisan pelindung permukaan panas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengukur potensi bahaya luka bakar kontak hanya dari suhu permukaan benda tanpa mempertimbangkan efusivitasnya.</li>
    <li>Mengabaikan durasi kontak ketika mengevaluasi kerusakan jaringan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Pengaruh resistansi kontak termal ($R_t''$) terhadap kontak transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana celah udara mikro dan kekasaran permukaan memperlambat kesetimbangan antarmuka dibandingkan kontak sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketidaksambungan temperatur $\Delta T_{\mathrm{kontak}} = q''(t)\,R_{t,c}''$ tepat di bidang kontak.</li>
    <li>Pada $t \to 0^+$, resistansi kontak membuat fluks awal terbatas di nilai $(T_{1,i} - T_{2,i})/R_{t,c}''$ alih-alih tak terhingga.</li>
    <li>Peran pasta termal dan tekanan jepit untuk memperkecil $R_{t,c}''$.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 10; Bergman dkk. (2018), Bab 3.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi kontak termal per satuan luas $R_{t,c}''$ bersatuan $\mathrm{m^2\cdot K/W}$, sedangkan kebalikannya adalah konduktansi kontak $h_c = 1/R_{t,c}''$ ($\mathrm{W/(m^2\cdot K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pada $t = 0^+$, fluks awal maksimum dibatasi oleh $q''_{\max} = h_c (T_{1,i} - T_{2,i})$.</li>
    <li>Ketika waktu cukup panjang sehingga $1/h_c \ll \sqrt{\pi t}/e_{\mathrm{eff}}$, solusi mendekati kasus kontak sempurna Subbab 7A.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: dengan $h_c = 5000\text{ W/(m}^2\cdot\text{K)}$ ($R_{t,c}'' = 2\times 10^{-4}\text{ m}^2\cdot\text{K/W}$) pada kontak baja–beton ($\Delta T_i = 275\text{ K}$), fluks awal terbatas pada $1{,}375\text{ MW/m}^2$ alih-alih tak terhingga.</li>
    <li>Latihan: jelaskan efek celah oksida tipis pada permukaan baja terhadap laju perpindahan kalor ke cetakan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penurunan solusi analitik eksak dengan $R_{t,c}''$ menggunakan transformasi Laplace berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan analisis komposit berlapis pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap semua kontak logam-ke-logam memiliki resistansi kontak nol.</li>
    <li>Lupa satuan luas pada $R_{t,c}''$ sehingga mencampurnya dengan $R_t$ ($\mathrm{K/W}$).</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Pendekatan estimasi untuk kontak benda berketebalan hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan batas waktu validitas teori kontak semi-infinit ketika salah satu benda merupakan pelat tipis atau lapisan permukaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang termal yang memantul lebih dulu di batas belakang benda yang lebih tipis atau memiliki $\alpha$ lebih tinggi.</li>
    <li>Perubahan temperatur antarmuka dari $T_s$ menuju $T_{\mathrm{eq}}$ kapasitas terpusat seiring bertambahnya waktu.</li>
    <li>Daftar periksa praktis transisi dari model kontak semi-infinit ke neraca massa-kapasitas gabungan.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.7; Carslaw &amp; Jaeger (1986), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas waktu sah $t_{\mathrm{maks}} = \min\!\left(\frac{L_1^2}{16\alpha_1}, \frac{L_2^2}{16\alpha_2}\right)$ menjamin kriteria $\mathrm{Fo} \le 0{,}0625$ di kedua benda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung waktu pantul awal $t_1 = L_1^2/(16\alpha_1)$ dan $t_2 = L_2^2/(16\alpha_2)$.</li>
    <li>Selama $t \le t_{\mathrm{maks}}$, gunakan rumus Subbab 7A–7B.</li>
    <li>Untuk $t \gg t_{\mathrm{maks}}$, gunakan model kesetimbangan terkopel Subbab 4D.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila pelat baja $L_1 = 0{,}01\text{ m}$ ($\alpha_1 = 1{,}170\times 10^{-5}\text{ m}^2/\text{s}$) disentuhkan ke blok beton tebal, maka $t_1 = 0{,}01^2/(16\times 1{,}170\times 10^{-5}) = 0{,}53\text{ s}$ — kontak semi-infinit hanya akurat kurang dari setengah detik!</li>
    <li>Latihan: hitung berapa tebal pelat baja minimum agar asumsi kontak semi-infinit tetap sah selama $10\text{ s}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menetapkan ambang validitas model analitik sederhana.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca ke Bab 8–9 untuk benda berdimensi hingga pada waktu menengah/panjang.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan rumus $T_s$ semi-infinit selama menit-menit penuh untuk lapisan cat atau lembaran logam tipis.</li>
    <li>Menguji kriteria waktu hanya pada salah satu benda saja.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 8: Aproksimasi Satu Suku pada Pelat Datar Simetris</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjembatani kasus benda tipis (kapasitansi terpusat) dan waktu sangat singkat (semi-infinit) dengan menyajikan aproksimasi satu suku untuk pelat datar berketebalan hingga 2L yang berlaku akurat untuk bilangan Fourier lebih besar dari 0,2.</p>

  <details>
  <summary><h3>A. Bentuk solusi satu suku untuk temperatur pusat dan spasial</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan dan menggunakan aproksimasi satu suku untuk menentukan sejarah temperatur pada bidang tengah dan sebarang posisi $x^*$ pelat datar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan solusi deret eksak menjadi satu suku dominan ketika $\mathrm{Fo} = \alpha t / L^2 \gt 0{,}2$.</li>
    <li>Pemisahan faktor fungsi waktu $\theta_0^* = C_1 \exp(-\zeta_1^2 \mathrm{Fo})$ dan faktor distribusi ruang $\cos(\zeta_1 x^*)$.</li>
    <li>Penurunan rasio temperatur permukaan terhadap bidang tengah $\cos(\zeta_1)$ yang tidak bergantung waktu pada regim satu suku.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang karakteristik pelat datar adalah **setengah tebal** $L$ (sehingga tebal total $2L$ untuk pemanasan simetris kedua sisi, atau tebal penuh untuk satu sisi terisolasi). Koordinat tak berdimensi $x^* = x/L$ diukur dari bidang tengah ($x^* = 0$) ke permukaan ($x^* = 1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Temperatur bidang tengah: $\theta_0^* = \frac{T_0 - T_\infty}{T_i - T_\infty} \approx C_1 \exp(-\zeta_1^2 \mathrm{Fo})$.</li>
    <li>Temperatur pada posisi $x^*$: $\theta^*(x^*, \mathrm{Fo}) \approx \theta_0^* \cos(\zeta_1 x^*)$.</li>
    <li>Konstanta amplitudo: $C_1 = \frac{4\sin\zeta_1}{2\zeta_1 + \sin(2\zeta_1)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung: pelat baja tebal $2L = 0{,}08\text{ m}$ ($L = 0{,}04\text{ m}$, $k = 45$, $\alpha = 1{,}170\times 10^{-5}\text{ m}^2/\text{s}$, $T_i = 500^\circ\text{C}$) dalam fluida $T_\infty = 30^\circ\text{C}$ ($h = 250\text{ W/(m}^2\cdot\text{K)}$) pada $t = 300\text{ s}$. Didapat $\mathrm{Bi} = 0{,}2222$, $\zeta_1 = 0{,}4546\text{ rad}$, $C_1 = 1{,}0343$, $\mathrm{Fo} = 2{,}1936$, $\theta_0^* = 0{,}6572$, sehingga $T_0 = 338{,}91^\circ\text{C}$ dan $T_s = 307{,}53^\circ\text{C}$.</li>
    <li>Latihan: hitung temperatur pada posisi seperempat tebal ($x^* = 0{,}5$) untuk pelat tersebut.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penurunan deret Fourier tak hingga penuh dan pembuktian ortogonalitas berada di luar cakupan seri ini.</p>

  <h4>Keterkaitan</h4>
  <p>Format yang sama diadaptasi untuk silinder dan bola pada Bab 9 serta disajikan secara grafis pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan tebal total $2L$ alih-alih setengah tebal $L$ ke dalam perhitungan $\mathrm{Bi}$ dan $\mathrm{Fo}$.</li>
    <li>Mengubah kalkulator ke mode derajat saat menghitung $\cos(\zeta_1)$ padahal $\zeta_1$ bersatuan radian.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penentuan nilai eigen $\zeta_1$ dari persamaan transendental</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari akar pertama $\zeta_1$ dari persamaan karakteristik $\zeta_1 \tan\zeta_1 = \mathrm{Bi}$ menggunakan tabel, interpolasi, atau metode biseksi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rentang matematis nilai eigen pertama $0 \lt \zeta_1 \lt \pi/2$ untuk semua $\mathrm{Bi} \gt 0$.</li>
    <li>Perilaku batas: $\zeta_1 \approx \sqrt{\mathrm{Bi}}$ untuk $\mathrm{Bi} \ll 1$ dan $\zeta_1 \to \pi/2$ untuk $\mathrm{Bi} \to \infty$.</li>
    <li>Pencarian akar cepat melalui metode biseksi atau Newton–Raphson di Python/kalkulator.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5 &amp; Tabel 5.1; Çengel &amp; Ghajar (2020), Tabel 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan eigen pelat datar: $\zeta_1 \tan\zeta_1 = \mathrm{Bi}$, dengan $\zeta_1$ dalam **radian**.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\mathrm{Bi} = h L / k$.</li>
    <li>Cari $\zeta_1 \in (0, \pi/2)$ sehingga $f(\zeta_1) = \zeta_1\tan\zeta_1 - \mathrm{Bi} = 0$.</li>
    <li>Hitung $C_1 = \frac{4\sin\zeta_1}{2\zeta_1 + \sin(2\zeta_1)}$ dan periksa nilainya berada di rentang $1{,}000 \le C_1 \le 1{,}273$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada $\mathrm{Bi} = 0{,}2222$, aproksimasi $\sqrt{\mathrm{Bi}} = 0{,}4714$ sudah cukup dekat sebagai tebakan awal, dan hasil biseksi eksak menghasilkan $\zeta_1 = 0{,}4546\text{ rad}$ serta $C_1 = 1{,}0343$.</li>
    <li>Latihan: buktikan bahwa pada $\mathrm{Bi} \to \infty$ ($\zeta_1 = \pi/2$), diperoleh $C_1 = 4/\pi \approx 1{,}2732$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya fokus pada akar pertama $\zeta_1$; akar-akar orde tinggi ($\zeta_2, \zeta_3, \dots$) tidak diperlukan pada regim $\mathrm{Fo} \gt 0{,}2$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan koefisien untuk perhitungan kalor total pada Subbab 8C dan studi kasus Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menggunakan satuan derajat pada $\tan(\zeta_1)$.</li>
    <li>Melakukan ekstrapolasi linear kasar ketika $\mathrm{Bi}$ berada di antara dua nilai tabel yang jauh berbeda.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Perhitungan perpindahan kalor total tak berdimensi $Q/Q_0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi energi termal maksimum yang telah dilepas atau diserap pelat datar pada bilangan Fourier tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi energi maksimum teoretis $Q_0 = \rho c_p V (T_i - T_\infty)$ yang sesuai kondisi kesetimbangan akhir.</li>
    <li>Integrasi profil temperatur spasial satu suku untuk menghasilkan rumus $Q/Q_0$.</li>
    <li>Pemakaian praktis untuk mengukur beban panas masuk/keluar tungku atau ruang pendingin.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi kalor tak berdimensi $Q/Q_0$ bernilai antara $0$ ($t = 0$) dan $1$ ($t \to \infty$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rumus satu suku pelat datar: $\frac{Q}{Q_0} = 1 - \frac{\sin\zeta_1}{\zeta_1}\theta_0^*$.</li>
    <li>Kalor aktual (J): $Q = (Q/Q_0) \cdot \rho c_p (A \cdot 2L) (T_i - T_\infty)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung pada pelat baja Bab 8A ($\zeta_1 = 0{,}4546$, $\theta_0^* = 0{,}6572$): diperoleh $\sin\zeta_1 / \zeta_1 = 0{,}9659$, sehingga $Q/Q_0 = 1 - 0{,}9659 \times 0{,}6572 = 0{,}3652$ ($36{,}52\\%$ energi termal telah dilepas dalam $300\text{ s}$).</li>
    <li>Latihan: hitung energi total dalam megajoule untuk luas permukaan satu sisi pelat $1{,}0\text{ m}^2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku akurat saat $\mathrm{Fo} \lt 0{,}2$; pada waktu sangat awal $Q$ harus dihitung dari integrasi fluks atau solusi semi-infinit.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan peta Gröber pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengasumsikan $Q/Q_0 = 1 - \theta_0^*$ (melupakan faktor $\sin\zeta_1 / \zeta_1$ yang mencerminkan gradien suhu spasial).</li>
    <li>Lupa menggunakan volume penuh pelat ($2LA$) saat menghitung $Q_0$ untuk pemanasan simetris dua sisi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Batas keabsahan $\mathrm{Fo} \gt 0{,}2$ dan rekonsiliasi dengan kapasitansi terpusat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kesalahan aproksimasi satu suku di sekitar $\mathrm{Fo} = 0{,}2$ serta menunjukkan bagaimana rumus satu suku mereduksi tepat menjadi kapasitansi terpusat saat $\mathrm{Bi} \lt 0{,}1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bukti asimtotik saat $\mathrm{Bi} \to 0$: $\zeta_1^2 \to \mathrm{Bi}$, $C_1 \to 1$, $\cos(\zeta_1 x^*) \to 1$, dan $\theta_0^* \to \exp(-\mathrm{Bi}\,\mathrm{Fo})$.</li>
    <li>Mengapa galat aproksimasi satu suku di $\mathrm{Fo} = 0{,}2$ berada di bawah $2\\%$ untuk seluruh rentang $\mathrm{Bi}$.</li>
    <li>Strategi peralihan waktu pendek ke waktu panjang ketika menganalisis kurva pendinginan lengkap.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\mathrm{Fo} = 0{,}2$ adalah batas bawah klasik di mana suku kedua deret telah meluruh lebih dari $98\\%$ dibanding suku pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi $\mathrm{Fo} = \alpha t / L^2$.</li>
    <li>Jika $\mathrm{Fo} \gt 0{,}2$, gunakan langsung aproksimasi satu suku.</li>
    <li>Jika $\mathrm{Fo} \lt 0{,}2$ dan $\mathrm{Bi} \ge 0{,}1$, gunakan model semi-infinit (Bab 5–6) sebagai taksiran awal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh batas reduksi: pada $\mathrm{Bi} = 0{,}01$, $\zeta_1 = 0{,}09983$, $\zeta_1^2 = 0{,}009967 \approx \mathrm{Bi}$, dan $C_1 = 1{,}0017$ — hampir identik dengan kapasitansi terpusat.</li>
    <li>Latihan: hitung nilai waktu $t$ minimum (dalam detik) agar $\mathrm{Fo} = 0{,}2$ pada pelat baja $2L = 0{,}08\text{ m}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas suku koreksi kedua maupun ketiga pada deret Fourier.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan secara koheren Bab 2, Bab 5–6, dan Bab 8–9 dalam satu kerangka waktu menyeluruh.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan aproksimasi satu suku untuk menghitung suhu permukaan pada $t = 1\text{ s}$ saat $\mathrm{Fo} \approx 0{,}007$.</li>
    <li>Membandingkan $\theta_0^*$ dan $\theta_s^*$ tanpa menyadari $\mathrm{Bi}$ tinggi menyebabkan keduanya berbeda tajam.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Pelat satu sisi terisolasi dan kasus asimetris sederhana</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodifikasi panjang karakteristik untuk pelat yang satu permukaannya terisolasi sempurna atau menempel pada dinding adiabatik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan matematis antara bidang tengah simetri pelat tebal $2L$ dengan permukaan belakang adiabatik pelat tebal $L$.</li>
    <li>Prosedur penggunaan langsung rumus Subbab 8A–8C dengan mengganti $L$ menjadi ketebalan penuh pelat.</li>
    <li>Contoh kasus lapisan pelindung termal tungku dan pelat pemanas satu muka.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pelat tebal $L_{\mathrm{penuh}}$ dengan sisi $x = 0$ terisolasi, gunakan $L = L_{\mathrm{penuh}}$ untuk menghitung $\mathrm{Bi}$, $\mathrm{Fo}$, dan koordinat $x^* = x / L_{\mathrm{penuh}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tandai bidang adiabatik sebagai $x = 0$.</li>
    <li>Tandai permukaan aktif konveksi sebagai $x = L$.</li>
    <li>Terapkan seluruh persamaan Subbab 8A–8C tanpa mengubah bentuk konstanta.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pelat baja tebal $4\text{ cm}$ yang sisi bawahnya diletakkan di atas bata isolator tebal identik secara matematis dengan pelat $8\text{ cm}$ ($L = 0{,}04\text{ m}$) yang didinginkan simetris di kedua sisi — sehingga hasil $T_0 = 338{,}91^\circ\text{C}$ menjadi suhu sisi terisolasi.</li>
    <li>Latihan: hitung apakah waktu pendinginan pelat $4\text{ cm}$ dua sisi lebih cepat atau lebih lambat $4\times$ dibanding satu sisi terisolasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk kondisi asimetris dengan dua fluida berbeda suhu/koefisien $h_1 \neq h_2$ di kedua sisi.</p>

  <h4>Keterkaitan</h4>
  <p>Sering dipakai pada analisis dinding gedung berinsulasi (Bab 16).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membagi dua ketebalan pelat pada kasus satu sisi terisolasi seolah-olah pelat dipanaskan simetris.</li>
    <li>Lupa bahwa sisi terisolasi mencapai perubahan suhu paling lambat.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 9: Aproksimasi Satu Suku pada Silinder Panjang dan Bola</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengadaptasi metode aproksimasi satu suku ke geometri radial yang paling umum pada industri — poros silinder panjang, pipa padat, batang baja, dan bola bantalan atau pelet material — dengan fungsi Bessel serta fungsi sinus-kosinus radial.</p>

  <details>
  <summary><h3>A. Solusi satu suku untuk silinder tak hingga panjang (fungsi Bessel)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung temperatur sumbu, distribusi radial, dan nilai eigen pada silinder panjang menggunakan fungsi Bessel orde nol dan satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggunaan fungsi Bessel jenis pertama orde nol $J_0$ dan orde satu $J_1$ untuk koordinat radial $r^* = r/r_0$.</li>
    <li>Persamaan eigen karakteristik silinder $\zeta_1 J_1(\zeta_1) / J_0(\zeta_1) = \mathrm{Bi}$.</li>
    <li>Rumus konstanta $C_1$ dan batas keabsahan $\mathrm{Fo} = \alpha t / r_0^2 \gt 0{,}2$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.6; Hahn &amp; Özışık (2012), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari luar $r_0$ adalah panjang karakteristik silinder panjang ($\mathrm{Bi} = h r_0 / k$ dan $\mathrm{Fo} = \alpha t / r_0^2$). Pada $r^* = 0$ (sumbu), $J_0(0) = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Temperatur sumbu: $\theta_0^* = C_1 \exp(-\zeta_1^2 \mathrm{Fo})$.</li>
    <li>Distribusi radial: $\theta^*(r^*, \mathrm{Fo}) = \theta_0^* J_0(\zeta_1 r^*)$.</li>
    <li>Konstanta amplitudo: $C_1 = \frac{2}{\zeta_1}\frac{J_1(\zeta_1)}{J_0^2(\zeta_1) + J_1^2(\zeta_1)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung (silinder baja $r_0 = 0{,}03\text{ m}$, $h = 200\text{ W/(m}^2\cdot\text{K)}$, $k = 45$, $t = 120\text{ s}$): didapat $\mathrm{Bi} = 0{,}1333$, $\zeta_1 = 0{,}5079$, $C_1 = 1{,}0326$, $\mathrm{Fo} = 1{,}5599$, sehingga $\theta_0^* = 0{,}6905$.</li>
    <li>Latihan: hitung temperatur permukaan pada $r^* = 1$ memakai nilai $J_0(0{,}5079) \approx 0{,}9366$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan silinder sangat panjang ($L/r_0 \gg 1$) sehingga efek perpindahan panas dari kedua ujung datar dapat diabaikan.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama pelat datar Bab 8 untuk membentuk solusi silinder pendek di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai diameter $D$ alih-alih jari-jari $r_0$ pada definisi $\mathrm{Bi}$ dan $\mathrm{Fo}$.</li>
    <li>Menggunakan fungsi $\cos(\zeta_1 r^*)$ milik pelat datar untuk geometri silinder.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Solusi satu suku untuk bola pejal (fungsi sinus/tangen)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sejarah temperatur pusat dan profil radial bola pejal menggunakan aproksimasi satu suku trigonometrik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keunggulan bola: solusi radialnya murni trigonometrik ($\sin(\zeta_1 r^*)/(\zeta_1 r^*)$) tanpa memerlukan fungsi Bessel.</li>
    <li>Persamaan eigen bola: $1 - \zeta_1 \cot\zeta_1 = \mathrm{Bi}$ dengan rentang $0 \lt \zeta_1 \lt \pi$.</li>
    <li>Penggunaan aturan L'Hôpital di pusat $r^* = 0$ sehingga limit $\frac{\sin(\zeta_1 r^*)}{\zeta_1 r^*} \to 1$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.6; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari luar $r_0$ adalah panjang karakteristik bola pada metode satu suku ($\mathrm{Bi} = h r_0 / k$ dan $\mathrm{Fo} = \alpha t / r_0^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Temperatur pusat: $\theta_0^* = C_1 \exp(-\zeta_1^2 \mathrm{Fo})$.</li>
    <li>Distribusi radial: $\theta^*(r^*, \mathrm{Fo}) = \theta_0^* \frac{1}{\zeta_1 r^*}\sin(\zeta_1 r^*)$.</li>
    <li>Konstanta amplitudo: $C_1 = \frac{4(\sin\zeta_1 - \zeta_1\cos\zeta_1)}{2\zeta_1 - \sin(2\zeta_1)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: pada bola baja $r_0 = 0{,}025\text{ m}$ dalam air teragitasi ($h = 3000\text{ W/(m}^2\cdot\text{K)}$, $k = 45$), $\mathrm{Bi}_{\mathrm{H}} = 1{,}667$ sehingga solusi satu suku wajib dipakai untuk menggantikan kapasitansi terpusat yang gagal ($\mathrm{Bi} = 0{,}5556 \gt 0{,}1$).</li>
    <li>Latihan: selesaikan $1 - \zeta_1\cot\zeta_1 = 1{,}667$ secara numerik untuk memperoleh $\zeta_1$ dan $C_1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk bola padat homogen isotropik tanpa pembangkitan kalor internal.</p>

  <h4>Keterkaitan</h4>
  <p>Sering dipakai untuk pemodelan pelet bahan bakar, buah/makanan beku, dan bola baja *quenching*.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membagi dengan nol saat mensubstitusikan $r^* = 0$ langsung ke $\sin(\zeta_1 r^*)/(\zeta_1 r^*)$.</li>
    <li>Menggunakan $\mathrm{Bi} = h(r_0/3)/k$ milik kapasitansi terpusat pada persamaan eigen bola.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Perpindahan kalor total $Q/Q_0$ untuk silinder panjang dan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi energi termal kumulatif yang dilepas atau diserap oleh silinder panjang dan bola pejal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk integral volume radial: $2\int_0^1 \theta^* r^*\,dr^*$ (silinder) dan $3\int_0^1 \theta^* r^{*2}\,dr^*$ (bola).</li>
    <li>Rumus tertutup $Q/Q_0$ untuk kedua geometri.</li>
    <li>Evaluasi energi aktual untuk perencanaan beban panas sistem pendingin batch.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.6; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi referensi maksimum $Q_0 = \rho c_p (\pi r_0^2 L_{\mathrm{sil}})(T_i - T_\infty)$ untuk silinder dan $Q_0 = \rho c_p (\frac{4}{3}\pi r_0^3)(T_i - T_\infty)$ untuk bola.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Silinder panjang: $\frac{Q}{Q_0} = 1 - \frac{2\theta_0^*}{\zeta_1} J_1(\zeta_1)$.</li>
    <li>Bola pejal: $\frac{Q}{Q_0} = 1 - \frac{3\theta_0^*}{\zeta_1^3}(\sin\zeta_1 - \zeta_1\cos\zeta_1)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh pada silinder baja Subbab 9A ($\zeta_1 = 0{,}5079$, $J_1(0{,}5079) = 0{,}2459$, $\theta_0^* = 0{,}6905$): diperoleh $Q/Q_0 = 1 - \frac{2(0{,}6905)}{0{,}5079}(0{,}2459) = 0{,}3314$ ($33{,}14\\%$).</li>
    <li>Latihan: buktikan secara kualitatif bahwa untuk radius dan $\mathrm{Fo}$ sama, bola memiliki $Q/Q_0$ lebih besar dibanding silinder panjang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku akurat saat $\mathrm{Fo} \lt 0{,}2$.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi grafik Gröber yang disajikan pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan faktor $\sin\zeta_1/\zeta_1$ milik pelat datar untuk silinder atau bola.</li>
    <li>Salah menaruh pangkat $\zeta_1^3$ pada rumus bola.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Perbandingan laju pendinginan pelat, silinder, dan bola</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara kuantitatif kecepatan pendinginan ketiga geometri dasar pada ukuran karakteristik dan kondisi fluida setara.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio luas permukaan terhadap volume $A_s/V$: $1/L$ (pelat), $2/r_0$ (silinder), dan $3/r_0$ (bola).</li>
    <li>Perbandingan nilai eigen $\zeta_1$ dan eksponen peluruhan $\zeta_1^2$ pada bilangan Biot sama.</li>
    <li>Panduan desain bentuk komponen untuk mengendalikan laju pendinginan atau penyimpanan panas.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.2; Bergman dkk. (2018), Bab 5.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada limit $\mathrm{Bi} \ll 1$, nilai $\zeta_1^2$ masing-masing mendekati $\mathrm{Bi}$ (pelat), $2\mathrm{Bi}$ (silinder), dan $3\mathrm{Bi}$ (bola).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan nilai $L = r_0$ dan sifat material/fluida identik.</li>
    <li>Bandingkan nilai $\zeta_1^2 \mathrm{Fo}$ sebagai penentu kemiringan kurva pendinginan logaritmik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh sintesis: bola membutuhkan sekitar sepertiga waktu pendinginan pelat datar untuk mencapai fraksi suhu yang sama pada $\mathrm{Bi}$ kecil, dan keunggulannya tetap bertahan pada $\mathrm{Bi}$ sedang hingga tinggi.</li>
    <li>Latihan: jelaskan mengapa pelet bahan baku industri umumnya dicetak mendekati bentuk bola atau silinder pendek saat membutuhkan pemanasan seragam cepat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada geometri homogen ideal tanpa sirip maupun rongga internal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan bentuk benda pada studi kasus desain Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membandingkan ketiga geometri menggunakan diameter penuh $D$ untuk silinder/bola tetapi setengah tebal $L$ untuk pelat.</li>
    <li>Mengira geometri yang paling cepat dingin selalu memiliki tegangan termal paling rendah.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Ringkasan tabel parameter dan verifikasi balik numerik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prosedur verifikasi mandiri hasil perhitungan satu suku dengan memeriksa kekekalan energi dan konsistensi batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemeriksaan rentang wajib: $0 \lt \theta_0^* \le 1$, $0 \le \theta_s^* \le \theta_0^*$, dan $0 \le Q/Q_0 \le 1$.</li>
    <li>Verifikasi balik dari $\theta_0^*$ dan distribusi spasial terhadap laju kalor permukaan sesaat.</li>
    <li>Ringkasan satu halaman untuk ketiga geometri dasar (persamaan eigen, $C_1$, profil spasial, dan $Q/Q_0$).</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5–5.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh verifikasi wajib menggunakan satuan SI konsisten ($\mathrm{m, kg, s, K, W, J}$) serta sudut dalam radian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah $T_s$ selalu berada di antara $T_0$ dan $T_\infty$.</li>
    <li>Periksa apakah $(1 - \theta_0^*) \le Q/Q_0 \le (1 - \theta_s^*)$ sebagai uji kewajaran integral.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh audit pelat Bab 8A: $\theta_0^* = 0{,}6572$, $\theta_s^* = 0{,}5904$, sehingga $1 - \theta_0^* = 0{,}3428$ dan $1 - \theta_s^* = 0{,}4096$. Nilai $Q/Q_0 = 0{,}3652$ berada tepat di antara keduanya — terverifikasi wajar.</li>
    <li>Latihan: lakukan audit kewajaran yang sama pada silinder Subbab 9A dan 9C.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pemeriksaan kewajaran tidak menggantikan verifikasi angka desimal dengan kalkulator/skrip.</p>

  <h4>Keterkaitan</h4>
  <p>Membekali disiplin verifikasi sebelum masuk ke pembacaan grafik Heisler–Gröber pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerima hasil $Q/Q_0 \gt 1$ atau $T_s \lt T_\infty$ (pada pendinginan) akibat kesalahan tanda.</li>
    <li>Tidak memeriksa apakah $\mathrm{Fo} \gt 0{,}2$ sebelum mempercayai hasil.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 10: Peta Heisler dan Peta Gröber untuk Penentuan Cepat Temperatur dan Kalor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan prosedur sistematis membaca peta grafis Heisler (1947) dan peta Gröber untuk pelat datar, silinder panjang, dan bola, sekaligus membahas batas akurasi pembacaan grafik dibandingkan solusi komputasi satu suku.</p>

  <details>
  <summary><h3>A. Arsitektur peta Heisler temperatur pusat terhadap bilangan Fourier</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca temperatur tak berdimensi pusat $\theta_0^*$ dari peta Heisler pertama untuk pelat datar, silinder panjang, dan bola.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sejarah dan kontribusi M. P. Heisler (1947) dalam mereduksi persoalan konduksi transien menjadi diagram tak berdimensi universal.</li>
    <li>Sumbu mendatar: $\mathrm{Fo} = \alpha t / L^2$ (atau $\alpha t / r_0^2$); kurva parameter: $\mathrm{Bi}^{-1} = k / (h L)$ (atau $k / (h r_0)$).</li>
    <li>Skala logaritmik sumbu vertikal $\theta_0^*$ yang mengubah peluruhan eksponensial menjadi garis lurus untuk $\mathrm{Fo} \gt 0{,}2$.</li>
    <li>Sumber: Heisler (1947), <em>Trans. ASME</em> 69(3): 227–236; Bergman dkk. (2018), Bab 5.5–5.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konvensi penting: pada sebagian besar buku teks klasik, parameter kurva ditulis sebagai kebalikan Biot ($\mathrm{Bi}^{-1} = k/(hL)$), sehingga kurva $\mathrm{Bi}^{-1} = 0$ melambangkan $h \to \infty$ ($T_s = T_\infty$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\mathrm{Bi}^{-1} = k / (h L)$ dan $\mathrm{Fo} = \alpha t / L^2$.</li>
    <li>Pastikan $\mathrm{Fo} \ge 0{,}2$ sebelum membaca garis lurus.</li>
    <li>Baca $\theta_0^*$ di sumbu vertikal logaritmik dengan interpolasi visual yang cermat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada pelat baja Bab 8A ($\mathrm{Bi} = 0{,}2222 \Rightarrow \mathrm{Bi}^{-1} = 4{,}50$, $\mathrm{Fo} = 2{,}1936$), pembacaan peta Heisler antara kurva $\mathrm{Bi}^{-1} = 4$ dan $5$ menghasilkan $\theta_0^* \approx 0{,}66$ (cocok dengan nilai eksak $0{,}6572$).</li>
    <li>Latihan: jelaskan arti fisik dari kurva $\mathrm{Bi}^{-1} \to \infty$ yang hampir mendatar di $\theta_0^* = 1$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembacaan grafik memiliki ketidakpastian tipikal $\pm 5$–$10\\%$; untuk perhitungan desain presisi tinggi, gunakan metode analitik Bab 8–9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyajikan representasi visual langsung dari persamaan $\theta_0^*$ Bab 8 dan 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Membaca nilai $\mathrm{Bi}$ langsung sebagai label kurva padahal labelnya adalah $\mathrm{Bi}^{-1}$.</li>
    <li>Membaca skala logaritmik secara linear saat menginterpolasi di antara $0{,}1$ dan $1{,}0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Peta posisi spasial $\theta/\theta_0$ untuk temperatur permukaan dan dalam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan peta Heisler kedua untuk menentukan rasio temperatur pada permukaan atau posisi dalam terhadap temperatur pusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumbu mendatar pada peta kedua adalah $\mathrm{Bi}^{-1} = k/(hL)$ dan kurva parameter adalah koordinat relatif $x/L$ atau $r/r_0$.</li>
    <li>Sifat bebas-waktu dari rasio $\theta/\theta_0$ sepanjang regim aproksimasi satu suku ($\mathrm{Fo} \gt 0{,}2$).</li>
    <li>Perkalian berantai $\theta^*(x^*, \mathrm{Fo}) = \theta_0^* \times (\theta/\theta_0)$.</li>
    <li>Sumber: Heisler (1947), <em>Trans. ASME</em> 69(3); Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur di sebarang lokasi dihitung melalui $T(x,t) = T_\infty + \theta_0^* \cdot (\theta/\theta_0) \cdot (T_i - T_\infty)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ambil $\mathrm{Bi}^{-1}$ yang sama dari Subbab 10A.</li>
    <li>Pilih kurva $x/L$ (misalnya $1{,}0$ untuk permukaan, $0{,}5$ untuk tengah-antara).</li>
    <li>Kalikan nilai $\theta/\theta_0$ yang terbaca dengan $\theta_0^*$ dari peta pertama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh pelat baja ($\mathrm{Bi}^{-1} = 4{,}50$, $x/L = 1{,}0$): nilai analitik eksak $\cos(0{,}4546) = 0{,}8984$, sehingga $\theta_s^* = 0{,}6572 \times 0{,}8984 = 0{,}5904$ dan $T_s = 307{,}53^\circ\text{C}$.</li>
    <li>Latihan: mengapa semua kurva posisi $x/L$ berkumpul menuju $\theta/\theta_0 = 1$ ketika $\mathrm{Bi}^{-1}$ membesar?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku hanya pada $\mathrm{Fo} \gt 0{,}2$ dan geometri simetris 1-D.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke solusi dua dan tiga dimensi pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan $\theta/\theta_0$ dengan $T_0$ langsung dalam Celsius alih-alih selisih $(T_0 - T_\infty)$.</li>
    <li>Menggunakan peta posisi pelat datar untuk silinder atau bola.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Peta Gröber untuk penentuan fraksi kalor total $Q/Q_0$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membaca energi kalor kumulatif tak berdimensi $Q/Q_0$ menggunakan peta Gröber tanpa harus melakukan integrasi analitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Susunan sumbu peta Gröber: sumbu mendatar $\mathrm{Bi}^2 \mathrm{Fo}$, kurva parameter $\mathrm{Bi}$, dan sumbu vertikal $Q/Q_0$.</li>
    <li>Keunggulan pengelompokan $\mathrm{Bi}^2 \mathrm{Fo} = h^2 \alpha t / k^2$ yang tidak bergantung pada tebal/jari-jari $L$ pada kondisi tertentu.</li>
    <li>Kovergensi seluruh kurva menuju $Q/Q_0 = 1$ saat $\mathrm{Bi}^2 \mathrm{Fo}$ membesar.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.2; Bergman dkk. (2018), Bab 5.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi termal maksimum yang dapat dilepas atau diserap adalah $Q_0 = m c_p (T_i - T_\infty)$ dalam Joule ($\mathrm{J}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\mathrm{Bi} = h L / k$ (bukan $\mathrm{Bi}^{-1}$!) dan $\mathrm{Fo} = \alpha t / L^2$.</li>
    <li>Hitung produk $\mathrm{Bi}^2 \mathrm{Fo}$.</li>
    <li>Baca $Q/Q_0$ pada perpotongan dengan kurva $\mathrm{Bi}$, lalu hitung $Q = (Q/Q_0) Q_0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh pelat baja Bab 8C ($\mathrm{Bi} = 0{,}2222$, $\mathrm{Fo} = 2{,}1936$): diperoleh $\mathrm{Bi}^2 \mathrm{Fo} = 0{,}1083$. Pada peta Gröber, nilai ini menghasilkan $Q/Q_0 \approx 0{,}365$.</li>
    <li>Latihan: jelaskan mengapa mudah terjadi kekeliruan membaca sumbu bila berpindah cepat dari peta Heisler ($\mathrm{Bi}^{-1}$) ke peta Gröber ($\mathrm{Bi}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk nilai $\mathrm{Bi}^2 \mathrm{Fo}$ sangat kecil, grafik sulit dibaca secara akurat; gunakan rumus semi-infinit atau persamaan Bab 8C/9C.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alat verifikasi cepat bagi perhitungan neraca energi tungku dan bak pendingin.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan $\mathrm{Bi}^{-1}$ ke sumbu $\mathrm{Bi}^2\mathrm{Fo}$ atau memilih kurva $\mathrm{Bi}^{-1}$ pada peta Gröber.</li>
    <li>Lupa bahwa $\mathrm{Bi}^2 \mathrm{Fo}$ memakai pangkat dua pada $\mathrm{Bi}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Prosedur pencarian balik waktu $t$ dari target temperatur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membalik prosedur peta Heisler dan rumus satu suku untuk mencari durasi waktu pemanasan atau pendinginan yang diperlukan mencapai temperatur target.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus paling umum di industri: diketahui $T_{\mathrm{target}}$ di pusat atau permukaan, dicari waktu $t$.</li>
    <li>Kelebihan metode satu suku dibanding pembacaan grafik: tidak memerlukan iterasi bila $\mathrm{Bi}$ diketahui.</li>
    <li>Langkah penyelesaian analitik langsung $t = -\frac{L^2}{\alpha \zeta_1^2}\ln\!\left(\frac{\theta_0^*}{C_1}\right)$.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.2; Bergman dkk. (2018), Bab 5.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika temperatur target berada pada permukaan ($x^* = 1$), terlebih dahulu bagi $\theta_s^*$ dengan $\cos(\zeta_1)$ (pelat), $J_0(\zeta_1)$ (silinder), atau $\sin\zeta_1/\zeta_1$ (bola) untuk memperoleh $\theta_0^*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\theta_{\mathrm{target}}^* = (T_{\mathrm{target}} - T_\infty)/(T_i - T_\infty)$.</li>
    <li>Konversikan ke $\theta_0^*$ menggunakan faktor posisi spasial.</li>
    <li>Hitung $\mathrm{Fo} = -\frac{1}{\zeta_1^2}\ln(\theta_0^*/C_1)$, lalu periksa $\mathrm{Fo} \ge 0{,}2$, dan hitung $t = \mathrm{Fo} L^2 / \alpha$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila pelat baja Bab 8A diminta dingin hingga suhu pusat $T_0 = 200^\circ\text{C}$ ($\theta_0^* = 170/470 = 0{,}3617$), maka $\mathrm{Fo} = -\frac{1}{0{,}4546^2}\ln(0{,}3617/1{,}0343) = 5{,}084$ sehingga $t = 695{,}3\text{ s}$ ($11{,}6\text{ menit}$).</li>
    <li>Latihan: verifikasi apakah waktu tersebut cukup jika target $200^\circ\text{C}$ justru diukur di permukaan ($T_s$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Apabila hasil $\mathrm{Fo} \lt 0{,}2$, solusi satu suku tidak valid dan perhitungan waktu harus diulang memakai model semi-infinit.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai intensif dalam perancangan siklus waktu perlakuan panas (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan nilai $T_s$ langsung ke rumus $\theta_0^*$ tanpa dibagi faktor posisi spasial.</li>
    <li>Mengabaikan uji balik $\mathrm{Fo} \ge 0{,}2$ setelah mendapatkan $t$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Audit kesalahan pembacaan grafik versus verifikasi komputasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi sumber galat tipikal pembacaan peta cetak Heisler–Gröber dan memvalidasinya dengan skrip komputasi sederhana.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan galat: pembacaan grafik ($\pm 5$–$10\\%$), interpolasi tabel ($\pm 1$–$2\\%$), dan akar eigen Python ($\lt 0{,}01\\%$).</li>
    <li>Dampak galat baca kecil pada $\theta_0^*$ terhadap selisih temperatur aktual saat $(T_i - T_\infty)$ sangat besar (misalnya $800\text{ K}$).</li>
    <li>Rekomendasi alur kerja hibrida: gunakan peta untuk intuisi awal dan skrip analitik untuk laporan desain final.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5–5.6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat absolut temperatur $\Delta T = |\Delta \theta_0^*| \cdot |T_i - T_\infty|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Taksir batas baca peta grafis minimal $\pm 0{,}02$ pada $\theta_0^*$.</li>
    <li>Kalikan dengan $|T_i - T_\infty|$ untuk menilai signifikansi teknisnya (dalam $\mathrm{K}$ atau $^\circ\text{C}$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada pencelupan baja dari $850^\circ\text{C}$ ke $50^\circ\text{C}$ ($|T_i - T_\infty| = 800\text{ K}$), galat baca $\pm 0{,}02$ pada $\theta_0^*$ berujung pada kesalahan prediksi suhu sebesar $\pm 16\text{ K}$ — cukup bermakna bagi batas transformasi metalurgi!</li>
    <li>Latihan: hitung dampak kesalahan baca $\pm 5\\%$ pada $\mathrm{Fo}$ terhadap durasi siklus tungku 2 jam.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis ketidakpastian instrumen pengukuran lapangan (dibahas pada Bab 17).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok satu dimensi sebelum beralih ke multi-dimensi pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melaporkan hasil pembacaan grafik kasar hingga tiga angka di belakang koma seolah-olah eksak.</li>
    <li>Menyamakan akurasi peta dengan akurasi rumus transendental.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 11: Solusi Perkalian (Product Solution) untuk Benda Dua dan Tiga Dimensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menunjukkan cara elegan memperluas solusi satu dimensi (semi-infinit dan aproksimasi satu suku) menjadi solusi dua dan tiga dimensi untuk silinder pendek, balok panjang, kubus, dan blok paralelopiped tanpa menyelesaikan PDE multidimensi secara langsung.</p>

  <details>
  <summary><h3>A. Teorema solusi perkalian (product solution) dan syarat berlakunya</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat fisis dan matematis agar solusi konduksi transien multidimensi dapat ditulis sebagai hasil kali solusi satu dimensi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemisahan variabel untuk geometri ortogonal yang merupakan irisan dua atau tiga geometri satu dimensi sederhana.</li>
    <li>Syarat mutlak: temperatur awal $T_i$ seragam, sifat termal konstan, tidak ada pembangkitan kalor internal, dan semua permukaan aktif menghadapi $T_\infty$ serta $h$ seragam pada masing-masing arah.</li>
    <li>Rumus umum 2-D: $\theta_{2\mathrm{D}}^* = \theta_1^* \cdot \theta_2^*$; dan 3-D: $\theta_{3\mathrm{D}}^* = \theta_1^* \cdot \theta_2^* \cdot \theta_3^*$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.8; Çengel &amp; Ghajar (2020), Bab 4.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsep irisan geometri: balok 3-D = pelat-$x$ $\cap$ pelat-$y$ $\cap$ pelat-$z$; silinder pendek 2-D = silinder panjang-$r$ $\cap$ pelat datar-$x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pecah geometri nyata menjadi komponen 1-D penyusunnya.</li>
    <li>Evaluasi $\theta_i^*$ masing-masing arah secara terpisah dengan panjang karakteristik, $\mathrm{Bi}$, dan $\mathrm{Fo}$ arah tersebut.</li>
    <li>Kalikan seluruh faktor $\theta_i^*$ untuk memperoleh temperatur tak berdimensi gabungan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh kualitatif: sebuah sudut kotak balok panas mendingin lebih cepat dari mukanya karena mengalami kehilangan kalor simultan dari tiga arah ortogonal ($\theta_x^* \theta_y^* \theta_z^*$).</li>
    <li>Latihan: sebutkan dua kondisi fisik nyata yang menyebabkan metode solusi perkalian menjadi tidak sah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk geometri non-ortogonal (kerucut, torus, flens rumit) ataupun kondisi batas berbeda temperatur $T_{\infty,1} \neq T_{\infty,2}$.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai langsung hasil Bab 5–6 dan Bab 8–10 sebagai blok penyusun.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menjumlahkan solusi 1-D alih-alih mengalikannya.</li>
    <li>Menerapkan solusi perkalian pada benda dengan pembangkitan kalor volumetrik internal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Silinder pendek sebagai irisan silinder panjang dan pelat datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung temperatur pusat, permukaan samping, permukaan ujung, dan sudut tepi pada silinder pendek berjari-jari $r_0$ dan tinggi $H = 2L$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Identifikasi dua arah independen: arah radial (silinder panjang berjari-jari $r_0$) dan arah aksial (pelat datar tebal $2L = H$).</li>
    <li>Posisi sudut tepi ($r^* = 1, x^* = 1$) mengalami penurunan temperatur paling cepat dibanding seluruh titik lainnya.</li>
    <li>Penggunaan $\mathrm{Fo}$ terpisah untuk masing-masing arah karena $r_0$ dan $L$ umumnya tidak sama.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.8; Çengel &amp; Ghajar (2020), Bab 4.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk silinder pendek: $\theta_{\mathrm{sp}}^*(r, x, t) = \theta_{\mathrm{sil}}^*(r, t) \cdot \theta_{\mathrm{pelat}}^*(x, t)$, di mana $x$ diukur dari bidang tengah ketinggian ($x \in [-L, L]$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung komponen pelat datar dengan $L = H/2$, $\mathrm{Bi}_p = hL/k$, $\mathrm{Fo}_p = \alpha t/L^2$.</li>
    <li>Hitung komponen silinder panjang dengan $r_0 = D/2$, $\mathrm{Bi}_c = h r_0/k$, $\mathrm{Fo}_c = \alpha t/r_0^2$.</li>
    <li>Kalikan kedua faktor pada koordinat $(r, x)$ yang diinginkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung (silinder baja $D = 0{,}06\text{ m} \Rightarrow r_0 = 0{,}03\text{ m}$, $H = 0{,}08\text{ m} \Rightarrow L = 0{,}04\text{ m}$, $h = 200\text{ W/(m}^2\cdot\text{K)}$, $k = 45$, $t = 120\text{ s}$): komponen pelat $\mathrm{Bi}_p = 0{,}1778, \mathrm{Fo}_p = 0{,}8774 \Rightarrow \theta_p^* = 0{,}8872$; komponen silinder $\mathrm{Bi}_c = 0{,}1333, \mathrm{Fo}_c = 1{,}5599 \Rightarrow \theta_c^* = 0{,}6905$; maka di titik pusat diperoleh $\theta_{\mathrm{tot}}^* = 0{,}8872 \times 0{,}6905 = 0{,}6126$.</li>
    <li>Latihan: jelaskan mengapa komponen pelat $\theta_p^*$ lebih dekat ke $1$ daripada komponen silinder $\theta_c^*$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Walaupun $h$ sisi samping dan ujung di sini diasumsikan sama, metode tetap sah secara matematis bila $h_{\mathrm{aksial}} \neq h_{\mathrm{radial}}$ selama masing-masing konstan dan $T_\infty$ sama.</p>

  <h4>Keterkaitan</h4>
  <p>Sering diterapkan pada analisis billet tempa, piston, dan rol baja pendek.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan tinggi penuh $H$ alih-alih setengah tinggi $L = H/2$ pada komponen pelat.</li>
    <li>Memakai nilai $\mathrm{Fo}$ yang sama untuk kedua arah ketika $L \neq r_0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Balok panjang (2-D) dan blok persegi panjang/kubus (3-D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sejarah temperatur pada balok berpenampang persegi panjang serta kubus/blok 3-D di titik pusat, muka, rusuk, dan sudut.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemodelan balok panjang ($2L_1 \times 2L_2$) sebagai irisan dua pelat datar ortogonal.</li>
    <li>Pemodelan blok 3-D ($2L_1 \times 2L_2 \times 2L_3$) sebagai irisan tiga pelat datar ortogonal.</li>
    <li>Kasus khusus kubus ($L_1 = L_2 = L_3 = L$): di pusat $\theta_{\mathrm{kubus}}^* = (\theta_{\mathrm{pelat}}^*)^3$.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.4; Bergman dkk. (2018), Bab 5.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kubus dengan sisi $s = 2L$, seluruh permukaan terluar memiliki lokasi: pusat muka ($x^*=1, y^*=0, z^*=0$), tengah rusuk ($1,1,0$), dan titik sudut ($1,1,1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan setengah tebal pada masing-masing sumbu: $L_1, L_2, L_3$.</li>
    <li>Hitung $\theta_1^*, \theta_2^*, \theta_3^*$ pada koordinat lokal yang ditinjau.</li>
    <li>Kalikan ketiga faktor tersebut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh kubus: apabila satu pelat datar memberikan $\theta_0^* = 0{,}8$ dan $\theta_s/\theta_0 = 0{,}9$, maka pada kubus ber-setengah tebal sama diperoleh $\theta_{\mathrm{pusat}}^* = 0{,}8^3 = 0{,}512$, pusat muka $0{,}512\times 0{,}9 = 0{,}461$, dan sudut $0{,}512\times 0{,}9^3 = 0{,}373$.</li>
    <li>Latihan: hitung perbedaan suhu antara pusat dan sudut kubus jika $T_i = 500^\circ\text{C}$ dan $T_\infty = 30^\circ\text{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku bila salah satu muka dipanaskan dengan sumber temperatur berbeda dari muka lainnya.</p>

  <h4>Keterkaitan</h4>
  <p>Penting untuk penentuan daerah rawan retak tegangan termal pada sudut ingot dan cetakan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan $\theta_0^*$ tiga kali tanpa memperhitungkan faktor $\cos(\zeta_1)$ saat meninjau titik sudut.</li>
    <li>Mengira suhu sudut sama dengan suhu pusat muka.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Perpindahan kalor total multidimensi $Q/Q_0$ untuk 2-D dan 3-D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi kalor total $Q/Q_0$ pada silinder pendek, balok panjang, dan blok 3-D dengan rumus kombinasi yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembuktian matematis bahwa $(Q/Q_0)_{2\mathrm{D}} \neq (Q/Q_0)_1 \cdot (Q/Q_0)_2$ karena yang dikalikan adalah fraksi sisa energi $(1 - Q/Q_0)$.</li>
    <li>Rumus tepat 2-D: $(Q/Q_0)_{2\mathrm{D}} = (Q/Q_0)_1 + (Q/Q_0)_2[1 - (Q/Q_0)_1]$.</li>
    <li>Rumus tepat 3-D: $1 - (Q/Q_0)_{3\mathrm{D}} = [1 - (Q/Q_0)_1][1 - (Q/Q_0)_2][1 - (Q/Q_0)_3]$.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.4; Bergman dkk. (2018), Bab 5.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kompak simetris: fraksi energi sisa $1 - \frac{Q}{Q_0} = \prod_{i=1}^{d}\left(1 - \left(\frac{Q}{Q_0}\right)_i\right)$, dengan $d \in \{2, 3\}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $(Q/Q_0)_i$ tiap arah 1-D menggunakan rumus Bab 8C/9C atau peta Gröber Bab 10C.</li>
    <li>Hitung fraksi sisa $(1 - (Q/Q_0)_i)$ untuk setiap arah.</li>
    <li>Kalikan seluruh fraksi sisa, lalu kurangkan dari $1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $(Q/Q_0)_p = 0{,}20$ dan $(Q/Q_0)_c = 0{,}33$, maka fraksi sisa adalah $0{,}80 \times 0{,}67 = 0{,}536$, sehingga total fraksi kalor yang dilepas silinder pendek adalah $(Q/Q_0)_{2\mathrm{D}} = 1 - 0{,}536 = 0{,}464$ ($46{,}4\\%$).</li>
    <li>Latihan: buktikan secara aljabar kesetaraan kedua bentuk rumus 2-D di atas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak akurat apabila salah satu arah memiliki $\mathrm{Fo} \lt 0{,}2$ kecuali arah tersebut memakai perhitungan energi semi-infinit.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna untuk estimasi beban pendinginan total balok dan billet di jalur perlakuan panas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan $(Q/Q_0)_1$ dengan $(Q/Q_0)_2$ secara langsung — menghasilkan nilai terlalu kecil dan keliru secara fisik.</li>
    <li>Menjumlahkan $(Q/Q_0)_1 + (Q/Q_0)_2$ tanpa suku koreksi sehingga hasilnya bisa melampaui $1{,}0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Kombinasi benda semi-infinit dengan pelat atau silinder pada waktu singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan solusi perkalian untuk sudut benda masif pada waktu singkat ketika satu atau lebih arah masih berperilaku semi-infinit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kasus batang tebal semi-infinit ($\theta_{\mathrm{pelat}}^* \cdot \theta_{\mathrm{si}}^*$) dan sudut seperdelapan ruang ($\theta_{\mathrm{si},x}^* \cdot \theta_{\mathrm{si},y}^* \cdot \theta_{\mathrm{si},z}^*$).</li>
    <li>Syarat pemilihan komponen semi-infinit vs satu suku berdasarkan nilai $\mathrm{Fo}$ masing-masing arah.</li>
    <li>Penggunaan praktis pada pendinginan ujung poros sangat panjang.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap arah diuji sendiri: jika $\mathrm{Fo}_i \lt 0{,}2$ (dan lokasi dekat permukaan), gunakan faktor semi-infinit (Bab 5–6); jika $\mathrm{Fo}_i \ge 0{,}2$, gunakan faktor satu suku (Bab 8–9).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tetapkan koordinat lokal dihitung dari permukaan terdekat untuk arah semi-infinit dan dari bidang tengah untuk arah satu suku.</li>
    <li>Pastikan kedua solusi dinyatakan sebagai rasio $(T - T_\infty)/(T_i - T_\infty)$ sebelum dikalikan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: sudut pelat logam tebal pada waktu sangat singkat $t = 5\text{ s}$ dapat dimodelkan sebagai hasil kali tiga faktor $\mathrm{erfc}$/Robin semi-infinit.</li>
    <li>Latihan: perhatikan konsistensi definisi $\theta^*$ — untuk semi-infinit Bab 6, rumus menghasilkan $(T - T_i)/(T_\infty - T_i)$, sehingga wajib diubah ke $1 - [\cdots]$ sebelum dikalikan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Memerlukan kewaspadaan tinggi terhadap definisi temperatur tak berdimensi tiap referensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 5–6 dan Bab 8–9 dalam satu skenario gabungan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengalikan $(T-T_i)/(T_\infty-T_i)$ langsung dengan $(T-T_\infty)/(T_i-T_\infty)$ tanpa menyeragamkan definisi.</li>
    <li>Mengukur $x$ dari bidang tengah padahal rumus semi-infinit diukur dari permukaan luar.</li>
  </ul>

  </details>

  <details>
  <summary><h3>F. Kriteria pengabaian efek ujung (kapan benda 2-D/3-D cukup dimodelkan 1-D)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan secara kuantitatif kapan dimensi panjang suatu silinder atau balok cukup besar untuk diabaikan efek ujungnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji kuantitatif: efek ujung di pusat boleh diabaikan bila $\theta_{\mathrm{ujung}}^* \ge 0{,}98$ (deviasi di bawah $2\\%$).</li>
    <li>Hubungan rasio aspek $H/D$ terhadap bilangan Fourier $\mathrm{Fo}_c$ dan $\mathrm{Bi}$.</li>
    <li>Evaluasi penghematan usaha komputasi tanpa mengorbankan akurasi rekayasa.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.4; Bergman dkk. (2018), Bab 5.8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Apabila faktor arah panjang $\theta_{\mathrm{ujung}}^* \approx 1$, maka $\theta_{2\mathrm{D}}^* \approx \theta_{\mathrm{radial}}^*$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\mathrm{Fo}_p = \alpha t / (H/2)^2$ pada arah panjang.</li>
    <li>Periksa apakah $\theta_{\mathrm{ujung}}^* \ge 0{,}98$ (umumnya terpenuhi bila $H/D \ge 4$ untuk waktu singkat–menengah).</li>
    <li>Jika tidak terpenuhi, pertahankan kedua faktor dalam perhitungan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh pada silinder pendek Subbab 11B ($H/D = 0{,}08/0{,}06 = 1{,}33$): didapat $\theta_p^* = 0{,}8872 \lt 0{,}98$, sehingga efek kedua ujung menurunkan suhu pusat sebesar $11{,}3\\%$ tambahan — wajib memakai model 2-D.</li>
    <li>Latihan: hitung berapa tinggi minimum $H$ agar silinder baja Subbab 11B boleh diperlakukan sebagai silinder tak hingga panjang pada $t = 120\text{ s}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Kriteria ini hanya berlaku di daerah pusat; dekat permukaan ujung sendiri efek aksial selalu dominan.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan model cepat pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap rasio $H/D = 3$ selalu cukup panjang untuk semua waktu pengamatan termasuk $t$ yang sangat besar.</li>
    <li>Mengabaikan efek ujung saat menghitung temperatur dekat muka datar silinder.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 12: Penetrasi Termal dan Siklus Pemanasan pada Pengelasan Logam</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep difusi termal transien, kedalaman penetrasi, dan sumber kalor lokal ke dalam proses pengelasan logam untuk menaksir lebar zona terpengaruh panas (HAZ), laju pendinginan kritis, serta strategi pemanasan awal (preheating).</p>

  <details>
  <summary><h3>A. Pemasukan panas pengelasan (heat input) dan efisiensi busur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung masukan panas bersih per satuan panjang las dari parameter kelistrikan dan kecepatan pengelasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus baku masukan panas $q' = \eta_{\mathrm{las}} \frac{V I}{v}$ dalam satuan $\mathrm{J/m}$.</li>
    <li>Rentang tipikal efisiensi termal $\eta_{\mathrm{las}}$: GTAW/TIG ($0{,}6$–$0{,}7$), SMAW ($0{,}75$–$0{,}85$), GMAW/MIG ($0{,}80$–$0{,}85$), dan SAW ($0{,}90$–$0{,}95$).</li>
    <li>Pengaruh kecepatan gerak obor $v$ terhadap energi terdeposisi dan lebar HAZ.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 11; Bergman dkk. (2018), Bab 5.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Masukan panas linear bersih $H_{\mathrm{net}} = \eta_{\mathrm{las}} V I / v$ bersatuan $\mathrm{J/m}$, dengan tegangan $V$ ($\mathrm{V}$), arus $I$ ($\mathrm{A}$), dan kecepatan las $v$ ($\mathrm{m/s}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ubah kecepatan gerak dari $\mathrm{mm/s}$ atau $\mathrm{cm/menit}$ menjadi $\mathrm{m/s}$.</li>
    <li>Kalikan daya listrik $V \cdot I$ dengan efisiensi proses $\eta_{\mathrm{las}}$, lalu bagi dengan $v$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: las GMAW ($\eta = 0{,}80$) dengan $V = 24\text{ V}$, $I = 200\text{ A}$, dan $v = 4\text{ mm/s}$ ($0{,}004\text{ m/s}$) menghasilkan masukan panas bersih $H_{\mathrm{net}} = 0{,}80 \times 4800 / 0{,}004 = 960\text{ kJ/m}$.</li>
    <li>Latihan: hitung dampak penurunan kecepatan gerak las menjadi $2\text{ mm/s}$ terhadap $H_{\mathrm{net}}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memodelkan aliran logam cair di kolam las (*weld pool convection*) maupun gaya elektromagnetik busur.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan utama pada estimasi kedalaman penetrasi dan siklus pendinginan Subbab 12B–12D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memasukkan efisiensi termal $\eta_{\mathrm{las}}$ sehingga masukan panas terlalu tinggi $15$–$40\\%$.</li>
    <li>Mencampur satuan $\mathrm{mm/s}$ dan $\mathrm{kJ/mm}$ tanpa konversi yang konsisten.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penetrasi termal permukaan dari sumber fluks singkat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menaksir kedalaman penetrasi panas dan gradien temperatur di bawah permukaan logam menggunakan model pulsa fluks semi-infinit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterkaitan antara durasi tinggal obor las $t_p \sim d_{\mathrm{busur}}/v$ dan kedalaman difusi $\delta_p \sim 2\sqrt{\alpha t_p}$.</li>
    <li>Perbandingan penetrasi panas baja karbon ($\alpha \approx 1{,}17\times 10^{-5}\text{ m}^2/\text{s}$) terhadap baja tahan karat ($\alpha \approx 4\times 10^{-6}\text{ m}^2/\text{s}$) dan aluminium ($\alpha \approx 7\times 10^{-5}\text{ m}^2/\text{s}$).</li>
    <li>Alasan mengapa aluminium membutuhkan masukan daya jauh lebih tinggi untuk membentuk penetrasi stabil.</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 10.7; Bergman dkk. (2018), Bab 5.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi pemanasan lokal efektif $t_p$ ($\mathrm{s}$) didekati sebagai perbandingan lebar bintik panas terhadap kecepatan gerak las.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $t_p$ dari kecepatan gerak obor.</li>
    <li>Gunakan persamaan fluks konstan Bab 6A untuk menaksir profil suhu kedalaman hingga batas pelunakan/transformasi.</li>
    <li>Perhatikan batas pelelehan material sebagai akhir validitas model padatan murni.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: pada $t_p = 2\text{ s}$, kedalaman difusi termal $\delta_p = 2\sqrt{\alpha t_p}$ mencapai $\approx 9{,}7\text{ mm}$ pada baja karbon, dibandingkan $\approx 5{,}7\text{ mm}$ pada baja tahan karat — menunjukkan gradien suhu jauh lebih curam pada baja tahan karat.</li>
    <li>Latihan: hitung $\delta_p$ pada paduan aluminium ($\alpha = 7{,}0\times 10^{-5}\text{ m}^2/\text{s}$) untuk durasi yang sama.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model konduksi padat murni mengabaikan panas laten pelelehan/pembekuan logam las.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari analisis lebar zona terpengaruh panas (HAZ) di Subbab 12C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan perbedaan difusivitas $\alpha$ antar-jenis logam saat merancang parameter las.</li>
    <li>Menganggap seluruh energi busur langsung dipakai melelehkan logam tanpa hilang lewat konduksi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Konsep zona terpengaruh panas (HAZ) dan waktu pendinginan $t_{8/5}$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan konsep *heat-affected zone* (HAZ) dan menggunakan model pendinginan sederhana (Rosenthal pelat tebal vs tipis) untuk menaksir parameter $t_{8/5}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi HAZ sebagai zona logam induk yang tidak meleleh tetapi mengalami perubahan mikrostruktur akibat temperatur puncak melewati suhu transformasi kritis.</li>
    <li>Arti parameter $t_{8/5}$: waktu pendinginan dari $800^\circ\text{C}$ menuju $500^\circ\text{C}$ yang menentukan terbentuknya martensit getas vs ferit/perlit ulet pada baja.</li>
    <li>Perbedaan penskalaan: pelat tebal 3-D ($t_{8/5} \propto H_{\mathrm{net}}$) versus pelat tipis 2-D ($t_{8/5} \propto (H_{\mathrm{net}}/d)^2$).</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 11; Carslaw &amp; Jaeger (1986), Bab 10.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pelat tebal (aliran kalor 3-D), $t_{8/5} \approx \frac{H_{\mathrm{net}}}{2\pi k}\left(\frac{1}{500 - T_0} - \frac{1}{800 - T_0}\right)$, dengan $T_0$ temperatur awal/*preheat* ($^\circ\text{C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan apakah pelat tergolong tebal (3-D) atau tipis (2-D) berdasarkan ketebalan pelat $d$ relatif terhadap kedalaman penetrasi.</li>
    <li>Hitung $t_{8/5}$ dan bandingkan terhadap diagram CCT baja terkait.</li>
    <li>Bila $t_{8/5}$ terlalu singkat (pendinginan terlalu cepat), naikkan $H_{\mathrm{net}}$ atau terapkan *preheating* $T_0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung pada pelat baja tebal ($k = 45\text{ W/(m}\cdot\text{K)}$, $H_{\mathrm{net}} = 960\text{ kJ/m}$, tanpa *preheat* $T_0 = 25^\circ\text{C}$): faktor suhu $(1/475 - 1/775) = 8{,}15\times 10^{-4}\text{ K}^{-1}$, sehingga $t_{8/5} \approx 2{,}77\text{ s}$.</li>
    <li>Latihan: hitung kenaikan $t_{8/5}$ jika dilakukan pemanasan awal *preheating* ke $T_0 = 150^\circ\text{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus Rosenthal mengasumsikan sifat $k, \rho, c_p$ konstan dan sumber titik ideal; digunakan sebagai taksiran rekayasa awal bukan pengganti prosedur kualifikasi las (WPS).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan pengendalian struktur mikro pendinginan cepat pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai rumus pelat tebal 3-D untuk lembaran baja tipis $2\text{ mm}$ sehingga $t_{8/5}$ meleset sangat jauh.</li>
    <li>Mengabaikan efek temperatur awal $T_0$ (*preheat*) dalam memperlambat laju pendinginan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Peran pemanasan awal (*preheating*) dan pendinginan terkendali</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi dampak kuantitatif *preheating* terhadap penurunan laju pendinginan dan pengurangan risiko retak dingin akibat hidrogen.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mekanisme termal: menaikkan $T_0$ memperkecil perbedaan $(T - T_0)$ sehingga menurunkan gradien suhu dan laju pelepasan panas ke logam induk.</li>
    <li>Dampak terhadap ketebalan zona HAZ dan waktu difusi keluar bagi hidrogen terlarut.</li>
    <li>Keseimbangan desain antara menghindari retak dingin vs mencegah pertumbuhan butir akibat masukan panas berlebih.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 11.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio perpanjangan waktu pendinginan akibat *preheat* dari $T_{0,a}$ ke $T_{0,b}$ (pelat tebal 3-D): $\frac{t_{8/5,b}}{t_{8/5,a}} = \frac{(500 - T_{0,b})^{-1} - (800 - T_{0,b})^{-1}}{(500 - T_{0,a})^{-1} - (800 - T_{0,a})^{-1}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan suhu *preheat* sesuai ketebalan dan ekuivalen karbon baja.</li>
    <li>Pastikan suhu antar-lapisan (*interpass temperature*) tetap dipantau agar tidak memanaskan logam secara berlebihan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menaikkan $T_0$ dari $25^\circ\text{C}$ ke $150^\circ\text{C}$ memperbesar faktor suhu dari $8{,}15\times 10^{-4}$ menjadi $1{,}32\times 10^{-3}$ — memperpanjang $t_{8/5}$ sebesar $62\\%$ (dari $2{,}77\text{ s}$ menjadi $\approx 4{,}49\text{ s}$).</li>
    <li>Latihan: jelaskan efek bila $T_0$ ditingkatkan menjadi $250^\circ\text{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Standar prosedur las rinci (seperti AWS D1.1 / ASME IX) tidak dirinci dalam buku perpindahan kalor ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sejalan dengan konsep penghindaran kejutan termal pada Bab 4F.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap *preheating* menghilangkan kebutuhan mengendalikan kecepatan gerak las.</li>
    <li>Mengira *preheating* menurunkan suhu puncak di kolam las secara drastis.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Distribusi temperatur sisa dan waktu mencapai kesetimbangan ruang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan waktu pendinginan pasca-pengelasan menuju suhu aman sentuh menggunakan model pelat/kapasitansi terpusat setelah gradien lokal merata.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap pasca-las: setelah panas merata ke seluruh pelat (bilangan Fourier besar), pendinginan akhir dikendalikan konveksi alami dan radiasi permukaan.</li>
    <li>Estimasi suhu rata-rata kesetimbangan pelat $T_{\mathrm{eq}} = T_0 + H_{\mathrm{net}} / (\rho c_p A_{\mathrm{penampang}})$.</li>
    <li>Penilaian keselamatan penanganan pasca-las sebelum komponen disentuh atau dirakit ulang.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2–5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Temperatur kesetimbangan rata-rata sesaat $T_{\mathrm{eq}}$ ($\mathrm{^\circ C}$) dihitung dari konservasi energi total las pada penampang pelat terisolasi sementara.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung energi las total $Q_{\mathrm{las}} = H_{\mathrm{net}} \cdot L_{\mathrm{jalur}}$.</li>
    <li>Hitung $T_{\mathrm{eq}}$ pelat untuk memperkirakan suhu kerja awal lapisan las berikutnya.</li>
    <li>Terapkan rumus pendinginan udara (Bab 2–3) menuju suhu ruang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: jalur las $H_{\mathrm{net}} = 960\text{ kJ/m}$ pada pelat baja lebar $0{,}20\text{ m}$ dan tebal $0{,}01\text{ m}$ ($A = 0{,}002\text{ m}^2$, $\rho c_p = 3{,}847\text{ MJ/(m}^3\cdot\text{K)}$) menyebabkan kenaikan suhu rata-rata adiabatik $\Delta T \approx 960/(3847\times 0{,}002) = 124{,}8\text{ K}$.</li>
    <li>Latihan: jelaskan mengapa pelat yang sangat kecil cepat memanas berlebih pada pengelasan multi-lapisan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan panas yang hilang ke meja kerja/fixture baja selama proses berlangsung.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemanasan lokal ke metode kapasitansi terpusat Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyentuh benda las hanya karena nyala busur sudah padam dan warna merah memudar.</li>
    <li>Melupakan luas penampang pelat ketika mengestimasi kenaikan suhu antar-lapisan.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 13: Pendinginan Cepat (Quenching) Logam dan Media Pendingin Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas analisis transien pada proses perlakuan panas quenching baja: tiga tahap pendidihan pada permukaan panas, evaluasi laju pendinginan di inti versus permukaan, pemilihan media (air, oli, polimer, gas), serta kontrol distorsi dan retak.</p>

  <details>
  <summary><h3>A. Tiga tahap perpindahan kalor saat pencelupan cairan (kurva didih)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tiga regim perpindahan kalor selama *quenching* dalam cairan dingin dan dampaknya terhadap koefisien konveksi $h(T_s)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap A (selimut uap / *film boiling*): lapisan uap isolatif menekan $h$ rendah ($100$–$500\text{ W/(m}^2\cdot\text{K)}$).</li>
    <li>Tahap B (didih nukleat / *nucleate boiling*): pecahnya selimut uap memicu lonjakan $h$ ekstrem ($3000$–$20000\text{ W/(m}^2\cdot\text{K)}$).</li>
    <li>Tahap C (konveksi cair satu fasa): saat $T_s \lt T_{\mathrm{didih}}$, pendinginan melambat kembali ke $h$ sedang ($200$–$1000\text{ W/(m}^2\cdot\text{K)}$).</li>
    <li>Sumber: Bergman dkk. (2018), Bab 10.2–10.3; Çengel &amp; Ghajar (2020), Bab 10.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kurva pendinginan tipikal $T(t)$ memperlihatkan titik infleksi curam di transisi Tahap A ke Tahap B di mana laju pendinginan $|dT/dt|$ mencapai maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Identifikasi zona temperatur kritis transformasi baja (misalnya hidung perlit $\sim 550^\circ\text{C}$ dan $M_s \sim 200$–$350^\circ\text{C}$).</li>
    <li>Rancang media pendingin agar Tahap B (laju cepat) melintasi hidung perlit dan Tahap C (laju lambat) mengendalikan daerah $M_s$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: bila nilai $h$ di Tahap B mencapai $5000\text{ W/(m}^2\cdot\text{K)}$ pada bola baja $r = 0{,}025\text{ m}$, maka $\mathrm{Bi}_{\mathrm{kap}} = 0{,}926 \gg 0{,}1$ — gradien suhu dalam bola sangat tajam dan wajib dievaluasi dengan model spasial.</li>
    <li>Latihan: jelaskan mengapa agitasi tangki memperpendek durasi Tahap A (selimut uap).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya menjelaskan fisika perpindahan kalor antarmuka; perancangan kimiawi aditif polimer/oli di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa asumsi $h$ konstan pada Bab 4 dan 9 hanya merupakan pendekatan rata-rata untuk *quenching*.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap nilai $h$ konstan dari $850^\circ\text{C}$ sampai $40^\circ\text{C}$ saat memprediksi kurva pendinginan nyata dalam air.</li>
    <li>Mengabaikan efek penurunan suhu kritis terhadap kekerasan baja.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Perbedaan kurva pendinginan permukaan dan inti (dampak Biot tinggi)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan laju pendinginan antara permukaan dan pusat komponen tebal menggunakan solusi satu suku maupun langkah waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan rasio $\theta_s/\theta_0$ dengan bilangan Biot: saat $\mathrm{Bi}$ tinggi, permukaan jatuh sangat cepat sedangkan inti tertahan panas.</li>
    <li>Implikasi ketidaksamaan laju pendinginan: pengerasan hanya di kulit (*case depth* terbatas) pada baja dengan *hardenability* rendah.</li>
    <li>Munculnya tegangan sisa tarik/tekan akibat ketidaksinkronan kontraksi termal dan transformasi fasa.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.5–5.6; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju pendinginan sesaat pada titik mana pun adalah $\left|\frac{dT}{dt}\right| = \frac{\alpha \zeta_1^2}{L^2} [T(x,t) - T_\infty]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\mathrm{Bi}$ dan $\zeta_1$ untuk media yang dipakai.</li>
    <li>Evaluasi perbedaan temperatur $\Delta T_{\mathrm{int}}(t) = T_0(t) - T_s(t)$ sepanjang rentang waktu kritis.</li>
    <li>Bandingkan laju pendinginan pusat terhadap laju kritis baja.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: pada bola baja $r = 0{,}025\text{ m}$, mengganti media dari oli tenang ($h = 500$, $\mathrm{Bi}_{\mathrm{kap}} = 0{,}0926$) ke air teragitasi ($h = 3000$, $\mathrm{Bi}_{\mathrm{kap}} = 0{,}5556$) menaikkan drastis perbedaan suhu pusat terhadap permukaan.</li>
    <li>Latihan: hitung $\Delta T_{\mathrm{int}}$ untuk pelat baja Bab 8A pada $t = 300\text{ s}$ ($338{,}91 - 307{,}53 = 31{,}38^\circ\text{C}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemodelan transformasi metalurgi fasa (JMAK) ataupun simulasi tegangan elastis-plastis.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 8–10 pada kasus perlakuan panas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai waktu pendinginan permukaan untuk menyimpulkan bahwa seluruh inti poros telah mengeras sempurna.</li>
    <li>Memilih media sekeras mungkin tanpa mempertimbangkan distorsi komponen tipis.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Klasifikasi media pendingin industri dan indeks keparahan (severity of quench)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan tingkat keparahan pendinginan (*H-value* Grossmann) antara udara, oli, larutan polimer, air, dan air garam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan keparahan dari ringan ke berat: udara tenang $\lt$ udara paksa $\lt$ oli hangat $\lt$ oli cepat $\lt$ larutan polimer $\lt$ air $\lt$ air garam (*brine*).</li>
    <li>Definisi faktor keparahan Grossmann $H_{\mathrm{G}} = h / (2k)$ (atau setara proporsional dengan $\mathrm{Bi}/L$).</li>
    <li>Trade-off antara kekerasan maksimum versus risiko distorsi dan retak *quench*.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 1.2 &amp; Bab 5.2; Çengel &amp; Ghajar (2020), Bab 4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam kerangka perpindahan kalor SI, peningkatan agitasi menaikkan $h$ efektif dan secara langsung memperbesar nilai $\mathrm{Bi}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cocokkan kebutuhan kecepatan pendinginan baja terhadap rentang $h$ media.</li>
    <li>Pilih media paling ringan yang masih sanggup menghindari hidung perlit untuk meminimalkan distorsi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: larutan garam (*brine*) mempercepat pecahnya selimut uap dibandingkan air murni sehingga cocok bagi baja karbon polos berpenampang besar, namun meningkatkan korosi dan risiko retak pada komponen berlekuk tajam.</li>
    <li>Latihan: jelaskan mengapa oli umumnya dipanaskan awal ke $40$–$60^\circ\text{C}$ (menurunkan viskositas sehingga menaikkan konveksi dan menurunkan selimut uap awal).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Klasifikasi nilai $H_{\mathrm{G}}$ praktis bersifat empiris; uji eksperimen *quench probe* tetap disarankan untuk verifikasi pabrik.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Subbab 4A dan 4F mengenai keselamatan media oli dan uap.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap oli bersuhu ruang selalu mendinginkan lebih cepat daripada oli hangat $50^\circ\text{C}$.</li>
    <li>Mencelupkan komponen dengan variasi ketebalan tajam langsung ke air garam.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Simulasi sederhana kurva pendinginan dengan $h(T_s)$ bertahap</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun perhitungan bertahap (Euler maju) untuk menggabungkan ketiga regim $h(T_s)$ dalam satu kurva pendinginan kapasitansi terpusat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Representasi *piecewise* koefisien perpindahan kalor $h(T_s)$ untuk Tahap A, B, dan C.</li>
    <li>Penyesuaian langkah waktu $\Delta t$ secara adaptif (langkah kecil di Tahap B saat $h$ melonjak drastis).</li>
    <li>Verifikasi bahwa $\tau_{\min}$ di Tahap B masih memenuhi syarat kestabilan $\Delta t \le 0{,}05\,\tau_{\min}$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.9.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap langkah waktu ke-$n$: $T^{n+1} = T^n - \frac{h(T^n)\Delta t}{\rho c_p L_c}(T^n - T_\infty)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan fungsi $h(T_s)$ tiga tahap dari data uji atau referensi media.</li>
    <li>Gunakan langkah waktu kecil $\Delta t$ sehingga perubahan temperatur per langkah tidak melebihi $5$–$10\text{ K}$.</li>
    <li>Catat nilai laju pendinginan maksimum $|dT/dt|_{\max}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh desain langkah waktu: jika pada Tahap B bola baja $r = 0{,}025\text{ m}$ memiliki $h = 3000\text{ W/(m}^2\cdot\text{K)}$ ($\tau = 10{,}68\text{ s}$), maka langkah waktu wajib diperkecil ke $\Delta t \le 0{,}5\text{ s}$ agar perhitungan tetap stabil dan akurat.</li>
    <li>Latihan: jelaskan konsekuensi numerik jika tetap memakai $\Delta t = 5\text{ s}$ selama Tahap B.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Model satu simpul ini hanya memadai bila $\mathrm{Bi} \lt 0{,}1$; untuk $\mathrm{Bi}$ tinggi diperlukan diskritisasi spasial (metode beda hingga 1-D).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung teknik Euler Bab 3E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai satu nilai $\Delta t$ besar yang stabil di Tahap A tetapi tidak stabil di Tahap B.</li>
    <li>Lupa memperbarui sifat $c_p(T)$ saat baja melewati suhu transformasi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Pengendalian distorsi, pemilihan arah pencelupan, dan kapasitas tangki</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan prinsip perpindahan kalor transien untuk menentukan arah pencelupan komponen memanjang dan kapasitas tangki pendingin.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pencelupan poros atau pelat panjang secara vertikal untuk menjaga simetri gradien suhu radial dan meminimalkan lengkungan.</li>
    <li>Penentuan massa minimum fluida tangki memakai neraca energi gabungan Subbab 4D agar suhu curah tangki tidak melonjak melewati batas aman.</li>
    <li>Penggunaan sistem sirkulasi dan penukar kalor pendingin tangki untuk produksi kontinu.</li>
    <li>Sumber: Çengel &amp; Ghajar (2020), Bab 4.1; Bergman dkk. (2018), Bab 5.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan suhu tangki maksimum untuk satu batch adalah $\Delta T_{\mathrm{tangki}} \approx \frac{m_s c_{p,s}(T_{s,i} - T_{f,i})}{m_f c_{p,f}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung beban energi batch $Q_b = m_s c_{p,s} (T_{s,i} - T_{f,i})$.</li>
    <li>Tetapkan kenaikan suhu maksimum yang diizinkan (misalnya $\Delta T_{\mathrm{tangki}} \le 15\text{ K}$ untuk oli).</li>
    <li>Tentukan volume minimum tangki dan laju sirkulasi pendingin.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mencelupkan $50\text{ kg}$ baja ($c_p = 490\text{ J/(kg}\cdot\text{K)}$) dari $850^\circ\text{C}$ ke oli $40^\circ\text{C}$ ($c_p = 2000\text{ J/(kg}\cdot\text{K)}$) melepaskan $19{,}85\text{ MJ}$. Untuk membatasi $\Delta T_{\mathrm{oli}} \le 15\text{ K}$, dibutuhkan minimal $662\text{ kg}$ oli.</li>
    <li>Latihan: jelaskan mengapa mencelupkan poros panjang secara horizontal berisiko tinggi menimbulkan kebengkokan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk rancangan penukar kalor pendingin oli eksternal, rujuk **Buku 42** (Alat Penukar Kalor).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok aplikasi metalurgi sebelum beralih ke komposit dan gedung.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan akumulasi panas tangki pada pencelupan batch berulang.</li>
    <li>Menempatkan komponen berdempetan rapat di keranjang sehingga aliran fluida terhalang.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 14: Respons Termal Komposit Berlapis dan Efek Resistansi Kontak Transien</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas analisis transien ke struktur dinding dan pelat yang tersusun dari beberapa lapisan bahan berbeda (seperti dinding berinsulasi, pelapis termal, dan sambungan berlapis), dengan menyoroti peran urutan lapisan serta resistansi kontak.</p>

  <details>
  <summary><h3>A. Pengaruh urutan lapisan isolator dan massa termal pada respons transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan perilaku transien dinding dua lapis ketika posisi lapisan isolator dan lapisan masif ditukar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan fundamental dari kondisi tunak: pada kondisi tunak urutan lapisan tidak mengubah total $R$, sedangkan pada kondisi transien urutan lapisan sangat menentukan kecepatan respons sisi dalam.</li>
    <li>Konfigurasi isolasi di sisi luar: lapisan masif terhubung dengan ruang dalam sehingga menyimpan panas dan menstabilkan suhu ruang.</li>
    <li>Konfigurasi isolasi di sisi dalam: ruang dalam cepat memanas/mendingin karena hanya berinteraksi dengan lapisan ringan berkapasitas kecil.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 10; ISO 13786:2017.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi termal per satuan luas $R'' = L/k$ ($\mathrm{m^2\cdot K/W}$), kapasitas panas per satuan luas $C'' = \rho c_p L$ ($\mathrm{J/(m^2\cdot K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $R_i''$ dan $C_i''$ untuk masing-masing lapisan.</li>
    <li>Tentukan sisi mana yang menghadap gangguan suhu cepat dan sisi mana yang perlu dijaga kestabilannya.</li>
    <li>Untuk stabilitas ruang hunian/gudang, tempatkan isolator di sisi luar dan massa termal di sisi dalam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan: dinding bata/beton berinsulasi eksternal (EIFS) memberikan waktu redaman fluktuasi suhu dalam yang jauh lebih panjang dibanding dinding beton dengan pelapis busa tipis di sisi interior.</li>
    <li>Latihan: jelaskan kapan justru lapisan isolator di sisi dalam lebih menguntungkan (misalnya ruang uji/oven yang harus cepat dipanaskan ke suhu kerja).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan analitik penuh sistem komposit berlapis (metode eigen ortogonal terkopel) berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep massa termal gedung pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan performa dinamis dua dinding sama persis hanya karena nilai $U$-value tunaknya sama.</li>
    <li>Memilih penempatan isolator semata-mata dari harga tanpa meninjau pola operasi ruang.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Model jaringan RC dua-simpul untuk pelat berlapis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan sistem dua lapis sederhana menggunakan rangkaian dua simpul termal ($C_1, C_2$) dan menghitung karakteristik waktu responsnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyederhanaan masing-masing lapisan menjadi satu kapasitansi terpusat yang dihubungkan resistansi konduksi antarlapisan.</li>
    <li>Matriks sistem ODE linier orde dua dan dua konstanta waktu karakteristik (cepat dan lambat).</li>
    <li>Syarat praktis agar satu lapisan dianggap cukup murni resistif (kapasitas panas diabaikan) dibanding lapisan masif.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Suatu lapisan isolator tipis dapat diperlakukan sebagai resistansi murni bila $C_{\mathrm{isol}} \lt 0{,}05\,C_{\mathrm{masif}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Susun neraca energi simpul 1 (benda utama) dan simpul 2 (lapisan kedua).</li>
    <li>Jika $C_{\mathrm{isol}}$ kecil, gabungkan resistansi isolator $L_{\mathrm{isol}}/k_{\mathrm{isol}}$ langsung dengan resistansi konveksi $1/h$ menjadi $U_{\mathrm{eff}}^{-1} = L_{\mathrm{isol}}/k_{\mathrm{isol}} + 1/h$.</li>
    <li>Evaluasi bilangan Biot efektif $\mathrm{Bi}_{\mathrm{eff}} = U_{\mathrm{eff}} L_c / k_{\mathrm{inti}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: melapisi bola baja dengan lapisan cat/isolator tipis $1\text{ mm}$ ($k = 0{,}2\text{ W/(m}\cdot\text{K)}$) menambahkan resistansi $R'' = 0{,}005\text{ m}^2\cdot\text{K/W}$, menurunkan $U_{\mathrm{eff}}$ dari $h = 500$ ($R'' = 0{,}002$) menjadi $142{,}9\text{ W/(m}^2\cdot\text{K)}$ — memperlambat pendinginan sebesar $3{,}5\times$.</li>
    <li>Latihan: periksa rasio kapasitas termal lapisan isolator tersebut terhadap bola baja.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya akurat untuk pelapis yang kapasitas termalnya jauh lebih kecil daripada inti.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 2D (analogi RC) dan Bab 16B (jaringan RC gedung).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan resistansi isolator ke $U_{\mathrm{eff}}$ lalu tetap menganggap suhu lapisan isolator berubah seketika bila ketebalannya besar.</li>
    <li>Melupakan luas permukaan efektif ketika pelapis melengkung pada silinder atau bola.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Dampak pelapis termal tipis (*thermal barrier coating*) pada kejutan termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung bagaimana pelapis keramik tipis berkonduktivitas rendah meredam lonjakan fluks kalor transien ke logam induk.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi pelapis TBC (misalnya *zirconia*) sebagai penahan sementara pada pemanasan singkat atau siklus start–stop.</li>
    <li>Pengurangan bilangan Biot efektif $\mathrm{Bi}_{\mathrm{eff}}$ di logam induk sehingga gradien suhu internal logam menurun.</li>
    <li>Trade-off antara penurunan laju panas ke substrat versus kenaikan suhu permukaan luar pelapis.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 3.1 &amp; Bab 5.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konduktansi permukaan efektif dengan pelapis tebal $\delta_c$ dan konduktivitas $k_c$: $U_{\mathrm{eff}} = \left(\frac{1}{h} + \frac{\delta_c}{k_c}\right)^{-1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $R_c'' = \delta_c / k_c$ dan bandingkan terhadap $1/h$.</li>
    <li>Evaluasi $\mathrm{Bi}_{\mathrm{eff}}$ substrat logam.</li>
    <li>Hitung estimasi suhu permukaan luar pelapis saat puncak fluks.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pelapis tipis $\delta_c = 0{,}3\text{ mm}$ ($k_c = 1{,}5\text{ W/(m}\cdot\text{K)}$) memiliki $R_c'' = 2\times 10^{-4}\text{ m}^2\cdot\text{K/W}$, yang pada lingkungan $h = 5000\text{ W/(m}^2\cdot\text{K)}$ ($1/h = 2\times 10^{-4}$) memangkas perpindahan kalor sesaat hingga separuhnya.</li>
    <li>Latihan: hitung apakah pelapis yang sama signifikan saat digunakan di udara tenang ($h = 20\text{ W/(m}^2\cdot\text{K)}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas mekanisme kegagalan termomekanis/pengelupasan (*spallation*) pelapis.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman peran resistansi seri dalam dinamika transien.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap pelapis tipis $0{,}3\text{ mm}$ selalu efektif menahan panas pada lingkungan udara tenang di mana $1/h \gg \delta_c/k_c$.</li>
    <li>Mengabaikan kenaikan suhu permukaan pelapis itu sendiri.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Resistansi kontak termal antarlapisan dan deteksi delaminasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana celah udara atau delaminasi mengubah kurva peluruhan temperatur transien dan dimanfaatkan untuk inspeksi termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kenaikan tiba-tiba $R_{t,c}''$ akibat pelepasan ikatan/korosi antarlapisan memperlambat laju perpindahan kalor ke lapisan belakang.</li>
    <li>Gejala di permukaan depan: daerah berdelaminasi mendingin lebih lambat (tampak sebagai *hot spot* sementara pada uji pemanasan singkat).</li>
    <li>Keterkaitan konsep terhadap inspeksi tak merusak (*active thermography*) pada struktur komposit.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 10; Bergman dkk. (2018), Bab 5.7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perubahan waktu kemunculan kontras termal permukaan berskala $t \sim L_{\mathrm{cacat}}^2 / \alpha$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Ukur perbedaan temperatur permukaan di atas cacat terhadap daerah sehat selama fase transien.</li>
    <li>Taksir kedalaman delaminasi dari skala waktu mulai munculnya penyimpangan kurva pendinginan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh skala waktu: delaminasi di kedalaman $L = 2\text{ mm}$ pada komposit berdifusivitas $\alpha = 5\times 10^{-7}\text{ m}^2/\text{s}$ mulai tampak pada skala waktu $t \sim 0{,}002^2/(5\times 10^{-7}) = 8\text{ s}$.</li>
    <li>Latihan: mengapa cacat yang sama tidak terdeteksi jika hanya menunggu sistem mencapai kesetimbangan termal tunak seragam?</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pengolahan citra kamera termal inframerah secara rinci berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 17 mengenai pengukuran transien.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira uji termal tunak mampu mendeteksi delaminasi tipis tanpa adanya aliran kalor melewati bidang cacat.</li>
    <li>Mengabaikan variasi emisivitas permukaan saat membaca suhu relatif.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Kriteria penyederhanaan dinding berlapis ke satu lapisan efektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kapan sifat termal beberapa lapisan boleh dirata-ratakan menjadi satu media homogen efektif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan resistansi total $R_{\mathrm{tot}}'' = \sum L_i/k_i$ dan kapasitas panas total $C_{\mathrm{tot}}'' = \sum \rho_i c_{p,i} L_i$.</li>
    <li>Batas keabsahan homogenisasi: hanya akurat bila rasio kontras difusivitas antar-lapisan kecil atau periode gangguan sangat panjang.</li>
    <li>Kegagalan homogenisasi pada pulsa sangat singkat di mana lapisan terluar sepenuhnya mendominasi respons.</li>
    <li>Sumber: ISO 13786:2017; Hahn &amp; Özışık (2012), Bab 10.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai efektif: $k_{\mathrm{eff}} = L_{\mathrm{tot}}/R_{\mathrm{tot}}''$, $(\rho c_p)_{\mathrm{eff}} = C_{\mathrm{tot}}''/L_{\mathrm{tot}}$, dan $\alpha_{\mathrm{eff}} = k_{\mathrm{eff}}/(\rho c_p)_{\mathrm{eff}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jumlahkan resistansi seri dan kapasitas panas paralel seluruh lapisan.</li>
    <li>Bandingkan waktu difusi tiap lapisan $L_i^2/\alpha_i$ terhadap periode gangguan $P$.</li>
    <li>Homogenisasi hanya sah bila semua lapisan memiliki $L_i \ll \delta_{\mathrm{skin},i}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: panel sandwich tipis ($L_i$ kecil) pada siklus harian $24\text{ jam}$ dapat dirata-ratakan cukup baik, tetapi pada pengujian pulsa laser $1\text{ s}$ hanya sifat kulit terluar yang menentukan.</li>
    <li>Latihan: hitung $k_{\mathrm{eff}}$ dan $(\rho c_p)_{\mathrm{eff}}$ untuk dinding beton $15\text{ cm}$ plus plesteran semen $2\text{ cm}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Untuk perhitungan karakteristik dinamik bangunan resmi, gunakan metode matriks ISO 13786:2017 (Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani struktur berlapis menuju gelombang harmonik Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Merata-ratakan konduktivitas secara aritmetika alih-alih penjumlahan resistansi seri.</li>
    <li>Menggunakan sifat homogen efektif untuk menghitung suhu permukaan saat durasi kontak singkat.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 15: Propagasi Gelombang Termal Harmonik pada Dinding dan Tanah</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan respons semi-infinit terhadap gangguan temperatur permukaan periodik (sinusoidal), menurunkan kedalaman penetrasi kulit termal (skin depth), peredaman amplitudo, serta pergeseran fase harian dan musiman.</p>

  <details>
  <summary><h3>A. Solusi gelombang termal sinusoidal pada media semi-infinit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan solusi tunak-periodik untuk temperatur di kedalaman $x$ akibat variasi permukaan harmonik $T(0,t) = T_m + A_0 \cos(\omega t)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ciri khas gelombang termal: meluruh secara eksponensial terhadap kedalaman sekaligus mengalami keterlambatan fase linear.</li>
    <li>Definisi frekuensi sudut $\omega = 2\pi / P$ dengan periode $P$ (harian $86400\text{ s}$ atau tahunan $3{,}154\times 10^7\text{ s}$).</li>
    <li>Perbandingan terhadap gelombang mekanis: gelombang termal sangat teredam (*heavily damped*).</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.6; Hahn &amp; Özışık (2012), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman penetrasi gelombang (*thermal skin depth*) didefinisikan $\delta_{\mathrm{skin}} = \sqrt{\frac{2\alpha}{\omega}} = \sqrt{\frac{\alpha P}{\pi}}$ ($\mathrm{m}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Solusi tunak-periodik: $T(x,t) = T_m + A_0 \exp\!\left(-\frac{x}{\delta_{\mathrm{skin}}}\right)\cos\!\left(\omega t - \frac{x}{\delta_{\mathrm{skin}}}\right)$.</li>
    <li>Rasio amplitudo: $A(x)/A_0 = \exp(-x/\delta_{\mathrm{skin}})$.</li>
    <li>Pergeseran fase: $\Delta\phi = x/\delta_{\mathrm{skin}}$ ($\mathrm{rad}$), atau keterlambatan waktu $\Delta t = \frac{x}{\omega\delta_{\mathrm{skin}}}$ ($\mathrm{s}$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung dinding bata ($k = 0{,}72, \rho = 1800, c_p = 840 \Rightarrow \alpha = 4{,}762\times 10^{-7}\text{ m}^2/\text{s}$) pada siklus harian $P = 24\text{ jam}$: $\delta_{\mathrm{skin}} = 11{,}44\text{ cm}$. Pada kedalaman $x = 20\text{ cm}$, amplitudo teredam menjadi $17{,}42\\%$ dan keterlambatan waktu $\Delta t = 6{,}68\text{ jam}$.</li>
    <li>Latihan: hitung $\delta_{\mathrm{skin}}$ untuk dinding bata tersebut bila siklusnya diubah ke $P = 1\text{ jam}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kondisi periodik tunak setelah transien awal meluruh.</p>

  <h4>Keterkaitan</h4>
  <p>Mendasari konsep *decrement factor* dan *time lag* dinding gedung pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa faktor $2$ di dalam akar $\delta_{\mathrm{skin}} = \sqrt{2\alpha/\omega}$.</li>
    <li>Mengukur keterlambatan waktu $\Delta t$ menggunakan periode dalam jam tetapi $\omega$ dalam $\mathrm{rad/s}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Perbandingan penetrasi gelombang harian pada bata, beton, dan tanah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan secara kuantitatif daya redam dan pergeseran fase berbagai material konstruksi dan tanah terhadap siklus $24\text{ jam}$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $\delta_{\mathrm{skin}} \propto \sqrt{\alpha}$: material berdifusivitas lebih tinggi meneruskan gelombang lebih dalam dengan jeda waktu lebih singkat.</li>
    <li>Perbandingan dinding bata tebal $20\text{ cm}$ terhadap dinding beton tebal $20\text{ cm}$.</li>
    <li>Pengaruh kadar air tanah yang menaikkan $\alpha$ dan $\delta_{\mathrm{skin}}$.</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.6; ISO 13786:2017.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai $\lambda_{\mathrm{term}} = 2\pi\delta_{\mathrm{skin}}$ adalah panjang gelombang termal tempat fase tertinggal tepat satu siklus penuh ($360^\circ$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\alpha = k/(\rho c_p)$ tiap material.</li>
    <li>Bandingkan nilai $A/A_0 = \exp(-x/\delta_{\mathrm{skin}})$ dan $\Delta t = x / \sqrt{2\alpha\omega}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung perbandingan $x = 20\text{ cm}$ ($P = 24\text{ jam}$): dinding **bata** ($\alpha = 4{,}762\times 10^{-7}\text{ m}^2/\text{s}$) memiliki $\delta_{\mathrm{skin}} = 11{,}44\text{ cm}$, $A/A_0 = 0{,}1742$, dan $\Delta t = 6{,}68\text{ jam}$; dinding **beton** ($\alpha = 6{,}917\times 10^{-7}\text{ m}^2/\text{s}$) memiliki $\delta_{\mathrm{skin}} = 13{,}79\text{ cm}$, $A/A_0 = 0{,}2346$, dan $\Delta t = 5{,}54\text{ jam}$.</li>
    <li>Latihan: hitung tebal beton yang dibutuhkan agar menghasilkan keterlambatan fase $8\text{ jam}$ pada siklus harian.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek pantulan gelombang dari permukaan dalam dinding (dibahas secara utuh pada ISO 13786 Bab 16).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan perilaku pasif bangunan tradisional berbahan batu/bata tebal.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap beton selalu memberikan *time lag* lebih panjang daripada bata pada tebal sama (padahal $\alpha_{\mathrm{beton}} \gt \alpha_{\mathrm{bata}}$).</li>
    <li>Mengira *skin depth* bergantung pada amplitudo suhu luar $A_0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Siklus termal tahunan di dalam tanah dan kedalaman bebas fluktuasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan penskalaan $\delta_{\mathrm{skin}} \propto \sqrt{P}$ untuk menghitung penetrasi panas musiman di bawah tanah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio penetrasi tahunan terhadap harian: $\sqrt{365} \approx 19{,}1\times$ lebih dalam.</li>
    <li>Pemilihan kedalaman penanaman pipa air, kabel, dan penukar kalor tanah (*earth-to-air / geothermal loop*).</li>
    <li>Sifat keterlambatan setengah tahun (musim dingin terasa hangat di kedalaman tertentu dan sebaliknya).</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.6; Çengel &amp; Ghajar (2020), Bab 4.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman di mana amplitudo suhu tanah turun ke $e^{-3} \approx 5\\%$ adalah $x_{5\\%} = 3\,\delta_{\mathrm{skin}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\delta_{\mathrm{skin}}$ untuk $P = 365\text{ hari} = 3{,}154\times 10^7\text{ s}$.</li>
    <li>Tentukan kedalaman $x$ sesuai target redaman amplitudo yang diinginkan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh tanah lembab ($\alpha \approx 5\times 10^{-7}\text{ m}^2/\text{s}$): $\delta_{\mathrm{skin,harian}} \approx 11{,}7\text{ cm}$, sedangkan $\delta_{\mathrm{skin,tahunan}} \approx 2{,}24\text{ m}$ — sehingga pada kedalaman $6{,}7\text{ m}$ fluktuasi musiman tinggal $\sim 5\\%$ dari permukaan.</li>
    <li>Latihan: hitung kedalaman di mana puncak suhu musim panas baru tiba $3\text{ bulan}$ terlambat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan aliran air tanah maupun kalor laten pembekuan permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Aplikasi langsung bagi rekayasa termal pasif dan utilitas bawah tanah.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan nilai $\delta_{\mathrm{skin}}$ harian untuk merancang kedalaman pipa anti-beku musiman.</li>
    <li>Menganggap temperatur tanah selalu konstan persis di kedalaman $1\text{ m}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Fluks kalor permukaan pada eksitasi harmonik (pergeseran fase $45^\circ$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung amplitudo dan pergeseran fase fluks kalor permukaan akibat gelombang temperatur sinusoidal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $q_s''(t) = -k(\partial T/\partial x)_{x=0}$ dari solusi Subbab 15A.</li>
    <li>Ciri khas penting: fluks kalor permukaan **mendahului** puncak temperatur permukaan sebesar $\pi/4$ radian ($45^\circ$, atau $3\text{ jam}$ pada siklus $24\text{ jam}$).</li>
    <li>Peran efusivitas termal $e = \sqrt{k\rho c_p}$ sebagai penentu besar amplitudo fluks: $q_{s,\max}'' = A_0 e \sqrt{\omega}$.</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.6; ISO 13786:2017.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rumus fluks permukaan harmonik: $q_s''(t) = A_0 e \sqrt{\omega}\cos\!\left(\omega t + \frac{\pi}{4}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung efusivitas $e = \sqrt{k\rho c_p}$ dan frekuensi sudut $\omega$.</li>
    <li>Hitung amplitudo fluks $A_0 e \sqrt{\omega}$ dan identifikasi keterdahuluan waktu $\Delta t_{\mathrm{lead}} = P/8$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada dinding bata ($e = 1043{,}5\text{ W\cdot s}^{1/2}/(\text{m}^2\cdot\text{K)}$) dengan ayunan suhu permukaan $A_0 = 10\text{ K}$ ($P = 24\text{ jam}$, $\omega = 7{,}272\times 10^{-5}\text{ rad/s}$), puncak fluks mencapai $89{,}0\text{ W/m}^2$ dan terjadi $3\text{ jam}$ **sebelum** puncak suhu permukaan.</li>
    <li>Latihan: jelaskan secara fisik mengapa fluks mencapai maksimum sebelum suhu puncak (saat laju kenaikan $dT/dt$ terbesar).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada media semi-infinit tebal ($L \gg \delta_{\mathrm{skin}}$).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan fisis konsep *thermal admittance* pada ISO 13786 Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira puncak fluks kalor masuk terjadi bersamaan tepat saat temperatur permukaan mencapai puncak.</li>
    <li>Mengabaikan tanda positif $+\pi/4$ pada fasa fluks.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Superposisi harmonik dan keterbatasan gelombang non-sinusoidal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana sinyal temperatur harian yang tidak murni sinusoidal (seperti iradiasi surya) diuraikan menjadi komponen frekuensi dasar dan harmoniknya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip bahwa harmonik frekuensi lebih tinggi ($2\omega, 3\omega, \dots$) memiliki $\delta_{\mathrm{skin}}$ lebih kecil sehingga lebih cepat teredam oleh dinding.</li>
    <li>Konsekuensi praktis: profil temperatur sisi dalam dinding cenderung tampak lebih halus/mendekati sinus murni dibanding sisi luar.</li>
    <li>Penyederhanaan awal dengan hanya mengambil komponen fundamental $24\text{ jam}$.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 2 &amp; Bab 6; ISO 13786:2017.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk harmonik ke-$n$ ($\omega_n = n\omega_1$), kedalaman penetrasi menyusut menjadi $\delta_n = \delta_1 / \sqrt{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa apakah lapisan dinding cukup tebal untuk meredam harmonik tinggi ($n \ge 2$).</li>
    <li>Jika $x/\delta_1 \gt 1{,}5$, komponen fundamental sudah mendominasi profil temperatur dalam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: harmonik ke-4 ($P = 6\text{ jam}$) memiliki $\delta_4 = \delta_1/2$ sehingga teredam secara eksponensial jauh lebih cepat — pada dinding bata $20\text{ cm}$, rasio amplitudonya turun menjadi $\exp(-20/5{,}72) = 0{,}030$ ($3\\%$).</li>
    <li>Latihan: jelaskan efek efek penyaringan *low-pass* dinding tebal terhadap fluktuasi cuaca tajam.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Uraian deret Fourier penuh dari data cuaca per jam berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan pembaca menuju standar ISO 13786:2017 pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan amplitudo puncak-ke-puncak radiasi surya siang hari langsung sebagai $A_0$ harmonik murni tanpa faktor rata-rata.</li>
    <li>Lupa sifat eksponensial peredaman frekuensi tinggi.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 16: Akumulasi Panas, Massa Termal, dan Respons Dinamik Gedung (ISO 13786:2017)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerapkan konsep kapasitansi terpusat dan gelombang harmonik pada efisiensi termal bangunan: faktor peredaman (decrement factor), keterlambatan fase (time lag), admitansi termal, serta konstanta waktu ruang berdasarkan kerangka ISO 13786:2017.</p>

  <details>
  <summary><h3>A. Karakteristik dinamik selubung gedung: *decrement factor* dan *time lag*</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendefinisikan dan menafsirkan *decrement factor* ($f$) dan *time lag* ($\Delta t$) sebagai indikator utama kenyamanan termal pasif bangunan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi *decrement factor* $f$: rasio amplitudo transmitansi termal periodik terhadap nilai $U$-value tunak ($0 \lt f \le 1$).</li>
    <li>Definisi *time lag* $\Delta t$: jeda waktu (jam) antara puncak panas di permukaan luar dan tibanya puncak aliran panas ke dalam ruangan.</li>
    <li>Sasaran desain iklim tropis/panas: nilai $f$ sekecil mungkin dengan *time lag* sekitar $8$–$12\text{ jam}$ agar panas siang dilepas kembali saat malam sejuk.</li>
    <li>Sumber: ISO 13786:2017, Klausul 6; Çengel &amp; Ghajar (2020), Bab 4.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Secara umum, $f = |Y_{12}| / U$ dan $\Delta t = \frac{P}{2\pi}\arg(Y_{12})$ (dalam satuan waktu sesuai $P = 24\text{ jam}$), dengan $Y_{12}$ transmitansi termal periodik ($\mathrm{W/(m^2\cdot K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Evaluasi tebal lapisan terhadap $\delta_{\mathrm{skin}}$ material penyusun.</li>
    <li>Untuk dinding homogen tebal, tren $f$ turun dan $\Delta t$ naik seiring pertambahan ketebalan dan kapasitas panas.</li>
    <li>Untuk dinding sangat ringan, $f \approx 1$ dan $\Delta t \approx 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh perbandingan kualitatif: dinding kaca atau lembaran metal ringan meneruskan puncak panas matahari hampir seketika ($f \approx 0{,}9$–$1{,}0$), sementara dinding bata/beton tebal $20$–$30\text{ cm}$ dapat meredamnya hingga di bawah $25\\%$ dengan jeda $5$–$8\text{ jam}$.</li>
    <li>Latihan: jelaskan mengapa *time lag* $12\text{ jam}$ sangat ideal bagi bangunan tanpa pendingin aktif di iklim berayun suhu siang–malam besar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengulas konsep dan definisi standar ISO 13786:2017; perhitungan matriks transfer kompleks multi-lapis penuh dilakukan dengan perangkat lunak/skrip EPB.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 14 dan 15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengevaluasi kinerja termal bangunan iklim panas hanya dari nilai $U$-value tunak tanpa memeriksa $f$ dan $\Delta t$.</li>
    <li>Mengira *time lag* yang sangat panjang selalu lebih baik di semua jenis iklim (padahal pada malam lembab tropis panas tersimpan bisa memanaskan ruang tidur).</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Konstanta waktu termal ruangan ($\tau_{\mathrm{ruang}}$) dan kapasitas panas efektif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan satu ruangan menggunakan metode kapasitansi terpusat untuk menghitung konstanta waktu penurunan suhu saat sistem pendingin/pemanas dimatikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kapasitas termal efektif ruang $C_{\mathrm{eff}}$ yang didominasi oleh lapisan permukaan masif (ketebalan efektif $\approx 5$–$10\text{ cm}$), bukan sekadar kapasitas udara ruang.</li>
    <li>Koefisien kehilangan panas total $H_{\mathrm{tot}} = \sum U_i A_i + \dot{m}_{\mathrm{inf}} c_{p,\mathrm{udara}}$ ($\mathrm{W/K}$).</li>
    <li>Perhitungan konstanta waktu bangunan $\tau_{\mathrm{ruang}} = C_{\mathrm{eff}} / H_{\mathrm{tot}}$.</li>
    <li>Sumber: ISO 13786:2017, Lampiran C; Bergman dkk. (2018), Bab 5.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu gedung $\tau_{\mathrm{ruang}} = \frac{C_{\mathrm{eff}}}{H_{\mathrm{tot}}}$ umumnya dinyatakan dalam satuan **jam** ($\mathrm{h}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $C_{\mathrm{eff}} = \sum (\rho c_p d_{\mathrm{eff}} A)_j$ untuk seluruh permukaan dalam masif (lantai, dinding dalam, plafon beton).</li>
    <li>Hitung $H_{\mathrm{tot}}$ gabungan konduksi selubung dan ventilasi/infiltrasi udara.</li>
    <li>Evaluasi peluruhan suhu bebas: $T_{\mathrm{dalam}}(t) = T_{\mathrm{luar}} + (T_i - T_{\mathrm{luar}})\exp(-t/\tau_{\mathrm{ruang}})$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terhitung (ruang $6\times 5\times 3\text{ m}$ dengan permukaan beton efektif $80\text{ m}^2$ setebal $0{,}05\text{ m}$ dan $H_{\mathrm{tot}} = 60\text{ W/K}$): $C_{\mathrm{eff}} = 8{,}10\text{ MJ/K}$, $\tau_{\mathrm{ruang}} = 37{,}48\text{ jam}$. Saat AC/pemanas mati dari $26^\circ\text{C}$ menuju suhu luar $16^\circ\text{C}$, butuh $34{,}34\text{ jam}$ untuk turun ke $20^\circ\text{C}$.</li>
    <li>Latihan: hitung kapasitas panas udara ruang itu sendiri ($90\text{ m}^3 \times 1{,}2 \times 1005 = 0{,}108\text{ MJ/K}$) dan bandingkan terhadap $C_{\mathrm{eff}}$ beton ($75\times$ lebih kecil!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pertukaran radiasi surya langsung melalui jendela maupun beban laten kelembaban ruang.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung persamaan RC Bab 2 ke skala bangunan.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan kapasitas panas udara ruang saja untuk memodelkan peluruhan suhu ruangan sehingga $\tau_{\mathrm{ruang}}$ keluar kurang dari 1 jam.</li>
    <li>Memasukkan seluruh ketebalan dinding luar $30\text{ cm}$ ke $C_{\mathrm{eff}}$ untuk siklus harian padahal hanya lapisan efektif terdalam yang berayun penuh.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Admitansi termal dan kapasitas panas areal ($\kappa$) menurut ISO 13786</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami perbedaan antara nilai $U$ (aliran menembus dinding) dan admitansi termal $Y_{11}$ (kemampuan permukaan dalam menyerap/melepas panas ruang).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi admitansi termal $Y_{11}$ sebagai rasio amplitudo fluks panas ke perubahan suhu pada **sisi permukaan yang sama**.</li>
    <li>Kapasitas panas areal internal $\kappa_1 = \frac{P}{2\pi}|Y_{11} - Y_{12}|$ ($\mathrm{J/(m^2\cdot K)}$) sebagai ukuran daya serap panas permukaan dalam.</li>
    <li>Pengaruh karpet atau plafon gantung tipis yang secara drastis menurunkan $\kappa_1$ meskipun dinding struktural di baliknya berbahan beton masif.</li>
    <li>Sumber: ISO 13786:2017, Klausul 5–6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satuan admitansi termal $Y_{11}$ adalah $\mathrm{W/(m^2\cdot K)}$, identik dengan $U$-value tetapi mewakili respons siklik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk menjaga massa termal tetap aktif, hindari menutup lantai/dinding beton dengan karpet tebal atau insulasi interior.</li>
    <li>Gunakan nilai $\kappa_1$ sebagai perbandingan kuantitatif efektivitas permukaan antar-desain interior.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh konsep: pelat lantai beton telanjang memiliki $\kappa_1$ tinggi sehingga efektif menyerap panas siang hari; menutupi pelat yang sama dengan lapisan karpet isolatif mengurangi peran penyimpan panas ruangan secara tajam.</li>
    <li>Latihan: jelaskan mengapa *thermal admittance* memuncak pada ketebalan dinding mendekati $\sim 10$–$15\text{ cm}$ beton lalu mendatar pada ketebalan lebih besar untuk siklus $24\text{ jam}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan eksak komponen imajiner matriks admitansi ISO 13786 dilakukan via perangkat lunak EPB.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Subbab 14A mengenai urutan lapisan dinding.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap lantai beton yang dilapisi karpet tebal tetap memberikan manfaat massa termal penuh ke udara ruangan.</li>
    <li>Menyamakan $Y_{11}$ dengan nilai $U$ tunak.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Strategi ventilasi malam (*night purging*) untuk penghematan energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan model konstanta waktu untuk merancang siklus pembuangan panas tersimpan pada malam hari.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kerja: saat suhu udara luar malam turun di bawah suhu massa termal dalam, laju ventilasi ditingkatkan agar $H_{\mathrm{tot}}$ membesar dan $\tau_{\mathrm{ruang}}$ menyusut sementara.</li>
    <li>Peralihan ke ventilasi minimum pada siang hari panas agar massa termal dingin menyerap beban panas ruang.</li>
    <li>Batasan praktis di iklim lembab: risiko kondensasi permukaan dan beban kelembaban.</li>
    <li>Sumber: ISO 13786:2017; Bergman dkk. (2018), Bab 5.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju kehilangan panas ventilasi $H_{\mathrm{vent}} = \rho_{\mathrm{u}} c_{p,\mathrm{u}} \dot{V}$ ($\mathrm{W/K}$), dengan $\dot{V}$ debit udara ($\mathrm{m^3/s}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\tau_{\mathrm{malam}} = C_{\mathrm{eff}} / (H_{\mathrm{selubung}} + H_{\mathrm{vent,malam}})$.</li>
    <li>Pastikan selisih suhu luar–dalam memadai dan kelembaban relatif terjaga.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada ruang Subbab 16B ($C_{\mathrm{eff}} = 8{,}10\text{ MJ/K}$), menaikkan laju ventilasi malam menambah $H_{\mathrm{vent}} = 150\text{ W/K}$ sehingga $H_{\mathrm{tot}} = 210\text{ W/K}$ dan memangkas $\tau_{\mathrm{ruang}}$ dari $37{,}48\text{ jam}$ menjadi $10{,}71\text{ jam}$ — membuang panas tersimpan $3{,}5\times$ lebih cepat.</li>
    <li>Latihan: hitung suhu ruang pagi hari setelah $8\text{ jam}$ *night purging* dari $26^\circ\text{C}$ dengan udara malam $18^\circ\text{C}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sistem tata udara/HVAC aktif secara penuh dibahas pada rumpun Refrigerasi dan Tata Udara.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep dua-mode operasi pada model RC ruang.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menjalankan *night purging* ketika udara malam justru lebih panas atau sangat lembab.</li>
    <li>Mengabaikan efek penyimpanan panas permukaan dalam saat mengestimasi kebutuhan pendinginan pagi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Evaluasi batas model sederhana vs simulasi energi gedung dinamis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kapan model analitik RC satu-simpul cukup memadai dan kapan simulasi energi dinamis multi-zona diperlukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan model satu-simpul: transparan, cepat, cocok untuk tahap prarancangan dan analisis sensitivitas awal.</li>
    <li>Keterbatasan: tidak menangkap gradien stratifikasi vertikal, pertukaran radiasi permukaan ke permukaan, serta perolehan surya lewat bukaan kaca secara rinci.</li>
    <li>Daftar periksa keputusan eskalasi ke perangkat lunak simulasi energi bangunan.</li>
    <li>Sumber: ISO 13786:2017, Klausul 1; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model analitik sederhana direkomendasikan untuk tahap konsep dan pengecekan kewajaran (*sanity check*) hasil simulasi numerik besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Periksa jumlah zona ruang, proporsi bukaan kaca, dan jadwal hunian.</li>
    <li>Bila hasil simulasi dinamis berbeda sangat jauh dari taksiran $\tau_{\mathrm{ruang}}$ analitik, audit masukan $C_{\mathrm{eff}}$ dan $H_{\mathrm{tot}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: ruangan dengan bukaan kaca menghadap barat sebesar $60\\%$ luas dinding memiliki beban radiasi transien dominan sehingga memerlukan simulasi multi-zona penuh.</li>
    <li>Latihan: susun daftar empat parameter input minimum untuk memeriksa kewajaran laporan simulasi termal gedung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar simulasi ASHRAE 90.1 maupun sertifikasi bangunan hijau.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup kelompok aplikasi bangunan sebelum masuk ke verifikasi eksperimental Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mempercayai keluaran simulasi komputer secara membabi buta tanpa uji kewajaran orde besar analitik.</li>
    <li>Menggunakan model satu-simpul untuk memprediksi kenyamanan termal lokal dekat jendela.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 17: Verifikasi Eksperimental, Pengukuran Transien, dan Analisis Ketidakpastian</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prosedur eksperimental dan analisis data untuk mengekstrak parameter termal transien — seperti konstanta waktu $\tau_t$, koefisien konveksi $h$, dan difusivitas termal $\alpha$ — dari rekaman temperatur terhadap waktu, lengkap dengan verifikasi ketidakpastiannya.</p>

  <details>
  <summary><h3>A. Ekstraksi konstanta waktu $\tau_t$ dan koefisien konveksi $h$ dengan regresi logaritmik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan nilai eksperimental $\tau_t$ dan $h$ dari deret data suhu transien menggunakan plot semi-logaritmik linear.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Linearisasi persamaan eksponensial: $\ln\!\left(\frac{T(t) - T_\infty}{T_i - T_\infty}\right) = -\frac{t}{\tau_t}$.</li>
    <li>Penggunaan kemiringan garis regresi linear $m = -1/\tau_t$ untuk mendapatkan $h = \frac{\rho V c_p}{A_s \tau_t}$.</li>
    <li>Uji linearitas ($R^2 \ge 0{,}99$) sebagai indikator apakah asumsi kapasitansi terpusat dan $h$ konstan benar-benar terpenuhi.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2; Çengel &amp; Ghajar (2020), Bab 4.1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu vertikal plot adalah $\ln(\theta^*)$ tanpa satuan dan sumbu mendatar adalah waktu $t$ ($\mathrm{s}$). Kemiringan garis $m$ bersatuan $\mathrm{s^{-1}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Koreksi *offset* suhu awal dan catat $T_\infty$ konstan.</li>
    <li>Hitung $\ln(\theta^*)$ pada daerah di mana $0{,}15 \le \theta^* \le 0{,}95$ (hindari ekor data dekat $T_\infty$ yang berderau).</li>
    <li>Lakukan regresi linear, hitung $\tau_t = -1/m$, lalu hitung $h$ dan verifikasi kembali $\mathrm{Bi} \lt 0{,}1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila regresi data pendinginan bola baja menghasilkan kemiringan $m = -0{,}01560\text{ s}^{-1}$, maka $\tau_t = 64{,}10\text{ s}$, yang mengonfirmasi nilai $h = 500\text{ W/(m}^2\cdot\text{K)}$ pada oli uji.</li>
    <li>Latihan: jelaskan makna fisik bila plot $\ln(\theta^*)$ terhadap $t$ melengkung cekung di bagian akhir pendinginan.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Karakteristik dinamik internal dan kalibrasi metrologi sensor suhu dibahas terpisah pada rumpun Sensor dan Aktuator (Kontrol Mekatronika dan Robotika).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan verifikasi bagi parameter $h$ pada Bab 2, 4, dan 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan data suhu saat $T(t) - T_\infty \lt 0{,}5\text{ K}$ ke dalam logaritma sehingga derau instrumen mendistorsi kemiringan.</li>
    <li>Tidak memeriksa ulang apakah nilai $h$ hasil regresi memenuhi $\mathrm{Bi} \lt 0{,}1$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penentuan difusivitas termal $\alpha$ dengan metode satu suku waktu panjang</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung difusivitas termal $\alpha$ benda padat menggunakan kemiringan kurva pendinginan $\ln(\theta_0^*)$ pada regim $\mathrm{Fo} \gt 0{,}2$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada waktu panjang ($\mathrm{Fo} \gt 0{,}2$), persamaan satu suku menghasilkan garis lurus: $\ln\theta_0^* = \ln C_1 - \frac{\zeta_1^2 \alpha}{L^2} t$.</li>
    <li>Keunggulan metode ketika $\mathrm{Bi} \to \infty$ (pencelupan dalam cairan mendidih/beragitasi kuat): $\zeta_1$ menjadi konstanta geometri murni ($\pi/2$ untuk pelat, $2{,}4048$ untuk silinder, $\pi$ untuk bola).</li>
    <li>Pemisahan data awal transien ($\mathrm{Fo} \lt 0{,}2$) dari rentang regresi linear.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 3–5; Bergman dkk. (2018), Bab 5.5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada regim $\mathrm{Bi} \to \infty$, $\alpha = -\frac{m L^2}{\zeta_1^2}$ dengan $m$ kemiringan $\ln(\theta_0^*)$ terhadap waktu $t$ ($\mathrm{s^{-1}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Buang data awal hingga kurva $\ln(\theta_0^*)$ terhadap $t$ menjadi lurus.</li>
    <li>Hitung kemiringan $m$, lalu hitung $\alpha$ memakai nilai $\zeta_1$ sesuai kondisi batas.</li>
    <li>Verifikasi balik bahwa titik potong regresi mendekati $\ln C_1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh konsep: pelat tebal $2L = 0{,}04\text{ m}$ ($L = 0{,}02\text{ m}$) yang permukaannya dikunci di suhu air es ($\zeta_1 = \pi/2$) menghasilkan $\alpha = -m(0{,}02)^2 / (\pi/2)^2$.</li>
    <li>Latihan: jelaskan sumber galat apabila suhu permukaan aktual tidak benar-benar sama dengan suhu bath ($T_s \neq T_\infty$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup metode *laser flash* (ASTM E1461) maupun standar laboratorium metrologi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung persamaan Bab 8–9 secara terbalik (masalah invers sederhana).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan data waktu terlalu awal di mana suku orde tinggi masih mempengaruhi kurva.</li>
    <li>Lupa mengkuadratkan setengah tebal $L$ dan nilai eigen $\zeta_1$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Pencegahan gangguan pemasangan sensor dan bias laju sampel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali kesalahan sistematis paling umum pada pengambilan data transien: gangguan konduksi kabel, kontak termal buruk, dan aliasing/kelambatan pencuplikan data.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Efek *heat conduction error* di sepanjang kawat pengukur yang menempel pada permukaan kecil.</li>
    <li>Prinsip laju pencuplikan minimum: minimal $10$–$20$ sampel per konstanta waktu $\tau_t$ (yakni $\Delta t_{\mathrm{sampel}} \le \tau_t / 10$).</li>
    <li>Pentingnya menyelaraskan titik nol waktu ($t = 0$) dengan saat kontak termal pertama terjadi.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Syarat pencuplikan praktis $\Delta t_{\mathrm{sampel}} \le \tau_t / 10$ memastikan perubahan suhu antar-sampel berturutan tidak lebih dari $\approx 9{,}5\\%$ dari rentang sisa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Taksir $\tau_t$ teoritis terlebih dahulu sebelum eksperimen.</li>
    <li>Atur laju pencatatan pencatat data (*data logger*) lebih cepat dari $\tau_t/10$.</li>
    <li>Tambahkan isolasi ringan di dekat sambungan untuk menekan kebocoran kalor lokal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk bola baja dalam air teragitasi ($\tau_t = 10{,}68\text{ s}$), pencatat data wajib diatur minimal $1\text{ Hz}$ ($\Delta t \le 1\text{ s}$), bukan $1$ data tiap $10\text{ detik}$.</li>
    <li>Latihan: hitung laju pencuplikan minimum untuk menguji pendinginan oli ($\tau_t = 64{,}11\text{ s}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian pengkondisi sinyal listrik, kompensasi sambungan dingin, ataupun prosedur kalibrasi sensor suhu.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman eksperimen bagi Bab 2 dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Merekam proses *quenching* cepat dengan frekuensi sampel terlalu rendah sehingga kehilangan puncak laju pendinginan.</li>
    <li>Memulai pencatatan waktu beberapa detik sebelum/sesudah pencelupan aktual tanpa menandai $t = 0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Analisis propagasi ketidakpastian (metode RSS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketidakpastian gabungan dari besaran turunan seperti $\mathrm{Bi}$, $\mathrm{Fo}$, dan $h$ menggunakan metode akar jumlah kuadrat (RSS).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus propagasi ketidakpastian relatif untuk perkalian/pembagian: $(u_y/y)^2 = \sum (p_i u_{x_i}/x_i)^2$.</li>
    <li>Identifikasi penyumbang ketidakpastian terbesar pada pengukuran $h$ transien (biasanya geometri $L_c$, massa/volume, dan kemiringan regresi).</li>
    <li>Penyajian hasil eksperimen secara ilmiah beserta selang ketidakpastian $\pm u_y$.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2–5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $h = \frac{\rho c_p L_c}{\tau_t}$, ketidakpastian relatif gabungan memenuhi $\frac{u_h}{h} = \sqrt{\left(\frac{u_\rho}{\rho}\right)^2 + \left(\frac{u_{c_p}}{c_p}\right)^2 + \left(\frac{u_{L_c}}{L_c}\right)^2 + \left(\frac{u_{\tau_t}}{\tau_t}\right)^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tentukan ketidakpastian relatif masing-masing besaran masukan.</li>
    <li>Kuadratkan, jumlahkan, dan tarik akar untuk memperoleh $u_h/h$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila $u_\rho/\rho = 1\\%$, $u_{c_p}/c_p = 3\\%$, $u_{L_c}/L_c = 1\\%$, dan $u_{\tau_t}/\tau_t = 2\\%$, maka $u_h/h = \sqrt{1 + 9 + 1 + 4} = 3{,}87\\%$ — sehingga $h = 500 \pm 19{,}4\text{ W/(m}^2\cdot\text{K)}$.</li>
    <li>Latihan: hitung apakah penurunan $u_\rho$ dari $1\\%$ ke $0{,}1\\%$ berpengaruh besar pada $u_h/h$ (nyaris tidak berpengaruh karena didominasi $u_{c_p}$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada propagasi ketidakpastian independen sederhana tanpa kovariansi.</p>

  <h4>Keterkaitan</h4>
  <p>Mengevaluasi kembali sensitivitas parameter yang diperkenalkan di Bab 2E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menjumlahkan seluruh persentase ketidakpastian secara linear langsung alih-alih akar jumlah kuadrat.</li>
    <li>Melupakan ketidakpastian sifat material $c_p$ dan menganggap hanya pengukuran waktu yang berpotensi galat.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Validasi model analitik terhadap data uji dan kriteria penolakan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur selisih model terhadap data eksperimen menggunakan RMSE atau deviasi relatif maksimum serta mendiagnosis penyebab penyimpangan fisik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perhitungan *root-mean-square error* $\mathrm{RMSE} = \sqrt{\frac{1}{N}\sum (T_{\mathrm{model},i} - T_{\mathrm{uji},i})^2}$ dalam satuan $\mathrm{K}$.</li>
    <li>Diagnosis sistematis dari bentuk kurva residu: apakah melengkung akibat $\mathrm{Bi} \ge 0{,}1$, $h$ berubah terhadap suhu, atau sifat material tidak konstan.</li>
    <li>Prosedur dokumentasi verifikasi agar model dapat dipertanggungjawabkan secara rekayasa.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2–5.3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai residu sesaat $r_i = T_{\mathrm{model},i} - T_{\mathrm{uji},i}$ idealnya tersebar acak di sekitar nol tanpa pola lengkung sistematis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Plot $r_i$ terhadap waktu $t$ selain membandingkan kurva $T(t)$ langsung.</li>
    <li>Jika residu menunjukkan pola lengkung jelas, periksa asumsi dasar: apakah radiasi diabaikan, $T_\infty$ bergeser, atau model perlu dinaikkan ke solusi satu suku/multidimensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh diagnosis: deviasi besar pada $10\text{ s}$ pertama kemudian menyatu di akhir umumnya menandakan nilai $\mathrm{Bi}$ tinggi (gradien suhu internal diabaikan oleh model kapasitansi terpusat).</li>
    <li>Latihan: jelaskan pola residu yang muncul bila ada kehilangan panas radiasi yang tidak dimasukkan ke dalam model pada suhu tinggi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup optimasi parameter non-linear kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi keseluruhan siklus analisis → eksperimen → verifikasi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya mengandalkan nilai $R^2$ tinggi tanpa memeriksa plot residu.</li>
    <li>Memaksakan kecocokan data dengan mengubah sifat material fisik di luar rentang wajarnya.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 18: Integrasi Desain, Pemilihan Model, dan Studi Kasus Sintesis Transien</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta metodologi perpindahan kalor transien dalam satu alur kerja keputusan yang siap pakai, diikuti studi kasus sintesis lintas-geometri, lintas-skala waktu, dan daftar periksa verifikasi desain akhir.</p>

  <details>
  <summary><h3>A. Diagram alur keputusan pemilihan metode analisis transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih secara tepat dan cepat antara kapasitansi terpusat, dinding semi-infinit, aproksimasi satu suku, solusi perkalian, dan simulasi bertahap.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: periksa geometri (sederhana 1-D, gabungan ortogonal 2-D/3-D, atau sangat kompleks) serta keseragaman syarat awal.</li>
    <li>Langkah 2: periksa apakah ada sumber kalor internal, radiasi kuat, atau $h(T)$ berubah tajam (menentukan perlu tidaknya Euler/numerik).</li>
    <li>Langkah 3: hitung $\mathrm{Bi}$ (dengan $L_c = V/A_s$) dan $\mathrm{Fo}$ (dengan $L$ atau $r_0$) untuk mengunci cabang metode.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.1–5.8; Çengel &amp; Ghajar (2020), Bab 4.1–4.4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan inti: (1) $\mathrm{Bi}_{\mathrm{kap}} \lt 0{,}1 \Rightarrow$ kapasitansi terpusat; (2) $\mathrm{Fo} \lt 0{,}2$ dan tebal memadai $\Rightarrow$ semi-infinit; (3) $\mathrm{Bi}_{\mathrm{kap}} \ge 0{,}1$ dan $\mathrm{Fo} \ge 0{,}2 \Rightarrow$ satu suku / Heisler–Gröber; (4) geometri majemuk ortogonal $\Rightarrow$ solusi perkalian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Dokumentasikan setiap uji kriteria beserta angka $\mathrm{Bi}$ dan $\mathrm{Fo}$-nya sebelum menampilkan rumus akhir.</li>
    <li>Catat pula batasan asumsi yang belum terakomodasi agar analisis lanjutan mudah diteruskan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh sintesis: sebuah poros silinder pendek baja dalam air teragitasi memiliki $\mathrm{Bi}_{\mathrm{kap}} \gt 0{,}1$, sehingga langsung diarahkan ke kombinasi solusi perkalian 2-D (Bab 11B) — bukan kapasitansi terpusat.</li>
    <li>Latihan: petakan jalur keputusan untuk proses pemanasan awal dinding beton $30\text{ cm}$ selama $2\text{ jam}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bila geometri sangat kompleks, sifat sangat non-linear, atau ada aliran fluida terkopel, eskalasikan ke simulasi numerik CFD/FEA di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh Bab 1–17 menjadi satu prosedur operasional baku.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menghafal satu rumus dan menerapkannya pada semua soal tanpa melalui tahap uji kriteria.</li>
    <li>Tidak memeriksa apakah kondisi batas sebenarnya berupa radiasi atau konveksi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Studi kasus sintesis 1: optimasi pendinginan komponen logam batch</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan studi kasus perbandingan tiga strategi pendinginan (udara paksa, oli, dan air teragitasi) dengan mempertimbangkan waktu, gradien suhu, dan ukuran tangki.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi simultan waktu pendinginan menuju target, nilai $\mathrm{Bi}$, potensi kejutan termal $\Delta T_{\mathrm{int}}$, dan kapasitas tangki.</li>
    <li>Perhitungan ulang dengan verifikasi konsistensi energi total $Q/Q_0$.</li>
    <li>Pengambilan keputusan rekayasa berdasarkan trade-off kecepatan siklus versus risiko distorsi.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5.2–5.6; Çengel &amp; Ghajar (2020), Bab 4.1–4.2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data acuan bola baja karbon ($r = 0{,}025\text{ m}$, $k = 45\text{ W/(m}\cdot\text{K)}$, $T_i = 300^\circ\text{C}$, $T_\infty = 40^\circ\text{C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\mathrm{Bi}_{\mathrm{kap}}$, $\tau_t$, dan $t_{100^\circ\text{C}}$ untuk udara paksa ($h = 80$) dan oli ($h = 500$).</li>
    <li>Tandai air teragitasi ($h = 3000$) sebagai luar wilayah kapasitansi terpusat ($\mathrm{Bi}_{\mathrm{kap}} = 0{,}5556$) sehingga wajib dihitung dengan model satu suku Bab 9B.</li>
    <li>Hitung massa minimum oli bila memproses $50\text{ kg}$ baja per batch.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Ringkasan hasil terverifikasi Python: udara paksa ($\mathrm{Bi} = 0{,}0148$, $\tau = 400{,}68\text{ s}$, $t_{100} = 587{,}53\text{ s}$); oli ($\mathrm{Bi} = 0{,}0926$, $\tau = 64{,}11\text{ s}$, $t_{100} = 94{,}00\text{ s}$); air teragitasi ($\mathrm{Bi} = 0{,}5556$, wajib satu suku).</li>
    <li>Latihan: susun rekomendasi media terbaik bila target waktu siklus pabrik adalah di bawah $120\text{ s}$ dengan risiko distorsi minimum (oli teragitasi!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat fluida dan baja diasumsikan konstan rata-rata untuk tahap seleksi awal.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2, Bab 4, Bab 9, dan Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih air teragitasi semata-mata karena tercepat tanpa menghitung kenaikan tajam risiko tegangan termal.</li>
    <li>Mengabaikan persyaratan kapasitas tangki oli.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Studi kasus sintesis 2: keselamatan permukaan dan penetrasi gelombang dinding</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi performa dinding beton $20\text{ cm}$ secara bersamaan terhadap penetrasi panas 12 jam, gelombang harian 24 jam, dan suhu kontak sentuhan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi analisis tangga Dirichlet (Bab 5), gelombang harmonik (Bab 15), dan kontak dua benda (Bab 7) pada satu struktur dinding beton yang sama.</li>
    <li>Perbandingan hasil terhadap dinding bata untuk menjelaskan kelebihan/kekurangan masing-masing bahan.</li>
    <li>Rekomendasi praktis penempatan lapisan pelindung atau insulasi eksternal.</li>
    <li>Sumber: Carslaw &amp; Jaeger (1986), Bab 2.4, 2.6, 2.15; ISO 13786:2017.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beton: $k = 1{,}4\text{ W/(m}\cdot\text{K)}$, $\rho = 2300\text{ kg/m}^3$, $c_p = 880\text{ J/(kg}\cdot\text{K)}$, $\alpha = 6{,}917\times 10^{-7}\text{ m}^2/\text{s}$, $e = 1683{,}3\text{ W\cdot s}^{1/2}/(\text{m}^2\cdot\text{K})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Hitung $\delta_{\mathrm{skin}}$ dan $A/A_0$ pada $x = 0{,}20\text{ m}$ ($P = 24\text{ jam}$).</li>
    <li>Evaluasi suhu kontak seketika bila baja panas $300^\circ\text{C}$ menempel pada dinding beton $25^\circ\text{C}$.</li>
    <li>Bandingkan efisiensi peredaman dengan bata tebal sama.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Hasil terverifikasi Python: pada siklus harian, beton $20\text{ cm}$ memberi $A/A_0 = 0{,}2346$ dan jeda $5{,}54\text{ jam}$ (dibanding bata $0{,}1742$ dan $6{,}68\text{ jam}$). Pada kontak baja $300^\circ\text{C}$–beton $25^\circ\text{C}$, $T_s = 268{,}81^\circ\text{C}$.</li>
    <li>Latihan: usulkan tebal tambahan insulasi eksternal untuk menekan $A/A_0$ di bawah $0{,}10$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perpindahan massa uap air (higrotermal) di dalam pori beton atau bata.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5, Bab 7, Bab 15, dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan nilai $\alpha$ tunggal berbeda-beda antar subbagian perhitungan untuk material yang sama.</li>
    <li>Lupa mencantumkan perbedaan asumsi kondisi batas (tangga vs harmonik).</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Daftar periksa audit mandiri sebelum menyerahkan perhitungan transien</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melakukan audit kualitas teknis mandiri terhadap seluruh laporan analisis termal transien untuk menghilangkan galat konseptual, satuan, dan pembulatan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi satuan SI konsisten ($\mathrm{K}$ wajib untuk radiasi $T^4$; radian wajib untuk fungsi trigonometrik/Bessel).</li>
    <li>Verifikasi konvensi panjang karakteristik: $L_c = V/A_s$ untuk kapasitansi terpusat vs $L, r_0$ untuk Heisler–Gröber.</li>
    <li>Verifikasi batas fisik: $0 \le \theta^* \le 1$, $0 \le Q/Q_0 \le 1$, arah tanda fluks sesuai gradien suhu, dan uji konvergensi $\Delta t$ bila numerik.</li>
    <li>Sumber: Bergman dkk. (2018), Bab 5; Çengel &amp; Ghajar (2020), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Audit mandiri dilakukan menggunakan 8 butir periksa: (1) Batas model, (2) Satuan SI, (3) Definisi $L_c$, (4) Nilai $\mathrm{Bi}$ &amp; $\mathrm{Fo}$, (5) Sudut radian, (6) Uji batas $\theta^*$, (7) Konservasi energi $Q/Q_0$, dan (8) Ketidakpastian $h$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jalankan pengerjaan balik (*back-check*) dari hasil akhir suhu ke persamaan energi asal.</li>
    <li>Verifikasi seluruh hasil numerik penting menggunakan skrip Python atau lembar hitung terpisah.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh audit: pada silinder pendek Subbab 11B, $\theta_p^* = 0{,}8872$ dan $\theta_c^* = 0{,}6905$ menghasilkan $\theta_{\mathrm{tot}}^* = 0{,}6126$ yang lebih rendah dari kedua komponennya — konsisten secara fisis karena pendinginan terjadi dari dua arah simultan.</li>
    <li>Latihan: audit ulang salah satu contoh soal pilihan Anda memakai kedelapan butir periksa di atas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Audit mandiri tidak menggantikan peninjauan rekan sejawat pada desain berisiko keselamatan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar kendali mutu seluruh perhitungan dalam buku ini.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyerahkan laporan angka mentah tanpa memeriksa apakah $\mathrm{Fo} \ge 0{,}2$ atau $\mathrm{Bi} \lt 0{,}1$.</li>
    <li>Menulis temperatur hasil perhitungan hingga terlalu banyak desimal yang melebihi ketidakpastian $h$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Peta lanjutan ke topik perpindahan kalor dan termofluida terkait</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan buku atau bidang rujukan lanjutan yang tepat apabila menghadapi persoalan di luar Batas Cakupan buku ini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk pendinginan komponen dan manajemen termal perangkat elektronik (heatsink, junction-to-ambient, PCB) $\rightarrow$ rujuk **Buku 47** (rumpun Perpindahan Kalor dan Massa).</li>
    <li>Untuk perancangan dan evaluasi alat penukar kalor industri (LMTD, $\varepsilon$-NTU, *fouling*, penurunan tekanan) $\rightarrow$ rujuk **Buku 42** (rumpun Perpindahan Kalor dan Massa).</li>
    <li>Untuk karakteristik dinamik, konstanta waktu pengukuran, dan kalibrasi sensor suhu $\rightarrow$ rujuk rumpun Sensor dan Aktuator pada cabang **Kontrol Mekatronika dan Robotika**.</li>
    <li>Sumber: Hahn &amp; Özışık (2012), Bab 2–8; Bergman dkk. (2018), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk metode analitik lanjutan (deret Fourier multi-suku lengkap, fungsi Green, teorema Duhamel, transformasi Laplace, dan persoalan perubahan fasa Stefan), rujuk langsung buku teks Hahn &amp; Özışık (2012) atau Carslaw &amp; Jaeger (1986).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Cocokkan kebutuhan persoalan Anda dengan cakupan buku rujukan sebelum memulai pemodelan baru.</li>
    <li>Pertahankan konsistensi satuan SI dan asumsi fisik saat berpindah antar-metode.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh pemetaan: bila Anda harus menghitung kenaikan suhu transien chip prosesor berdaya fluks tinggi dengan heatsink bersirip, lanjutkan ke Buku 47 agar korelasi tahanan termal paket elektronik tercakup tepat.</li>
    <li>Latihan: identifikasi topik lanjutan yang paling relevan bagi proyek atau pekerjaan Anda saat ini.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Menutup seluruh rangkaian 18 bab sesuai Batas Cakupan yang ditetapkan di awal dokumen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga keterpaduan seri buku rumpun Perpindahan Kalor dan Massa tanpa tumpang tindih.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mencari prosedur desain rinci alat penukar kalor atau pendinginan elektronik di dalam buku analisis transien dasar ini.</li>
    <li>Menggunakan solusi satu suku untuk persoalan yang sesungguhnya menuntut simulasi numerik multi-fasa.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2018). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-35388-1.</li>
  <li>Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals &amp; Applications</em> (ed. ke-6, SI Units). New York: McGraw-Hill Education. ISBN 978-1-260-57000-7 (edisi Asia SI: ISBN 978-981-315-896-2).</li>
  <li>Hahn, D. W., &amp; Özışık, M. N. (2012). <em>Heat Conduction</em> (ed. ke-3). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-0-470-90293-6 (e-book: ISBN 978-1-118-41128-5).</li>
  <li>Carslaw, H. S., &amp; Jaeger, J. C. (1986; cetakan asli ed. ke-2 1959). <em>Conduction of Heat in Solids</em> (ed. ke-2). Oxford: Clarendon Press / Oxford University Press. ISBN 978-0-19-853368-9.</li>
  <li>Heisler, M. P. (1947). Temperature Charts for Induction and Constant-Temperature Heating. <em>Transactions of the American Society of Mechanical Engineers (Trans. ASME)</em>, 69(3), 227–236. DOI: 10.1115/1.4017360.</li>
  <li>ISO 13786:2017. <em>Thermal performance of building components — Dynamic thermal characteristics — Calculation methods</em>. Geneva: International Organization for Standardization (ISO/TC 163/SC 2).</li>
</ul>
</details>

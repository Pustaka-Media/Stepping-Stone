<h1>Angka untuk Panas: Metode Numerik Konduksi Pengantar</h1>

<h2>Daftar Bab Buku 46</h2>

<p><strong>Batas Cakupan:</strong> Buku ini membahas solusi numerik perpindahan kalor konduksi tingkat sarjana dan insinyur terapan, mencakup: transisi dari persamaan diferensial parsial ke persamaan aljabar diskret; pembuatan grid (<em>meshing</em>) seragam dan tak seragam; metode beda hingga (<em>finite difference method</em> / FDM) untuk konduksi 1-D dan 2-D tunak; perlakuan node batas Dirichlet, Neumann, konveksi (Robin), sudut, dan simetri; metode penyelesaian sistem persamaan linear (eliminasi langsung, Gauss-Seidel, SOR, dan TDMA); metode volume hingga (<em>finite volume method</em> / FVM) pengantar untuk konservasi energi; formulasi transien eksplisit (FTCS), implisit penuh (BTCS), dan Crank-Nicolson beserta syarat kestabilan Fourier dan analisis von Neumann; studi kasus desain isolasi konduksi 2-D tunak; pengantar metode elemen hingga (FEM) dalam perangkat lunak komersial; verifikasi solusi numerik terhadap solusi analitik dan estimasi ketidakpastian grid (GCI mengacu ASME V&amp;V 20-2009); serta keterbatasan perangkat lunak simulasi. Buku ini <strong>TIDAK</strong> membahas analisis elemen hingga (FEA) terstruktur (milik rumpun Gambar Teknik, CAD, dan Simulasi di cabang Konstruksi dan Perancangan Mekanikal), <strong>TIDAK</strong> membahas CFD dan pemodelan turbulensi (milik <strong>Buku 12</strong> pada cabang Konversi Energi dan Termofluida), serta <strong>TIDAK</strong> membahas optimasi mesh otomatis dan <em>adaptive mesh refinement</em> lanjutan (di luar cakupan seri ini).</p>

<p><strong>Standar Rujukan Utama:</strong> Seluruh satuan menggunakan Sistem Internasional (SI). Formulasi dasar mengacu pada Bergman, Lavine, Incropera &amp; DeWitt (2018, ed. ke-8, ISBN 978-1-119-35388-1), Çengel &amp; Ghajar (2020, ed. ke-6 SI, ISBN 978-1-260-57000-7), Patankar (1980, ISBN 978-0-89116-522-4), Özişik, Orlande, Colaço &amp; Cotta (2017, ed. ke-2, ISBN 978-1-4822-4345-1), serta standar verifikasi dan validasi ASME V&amp;V 20-2009. Seluruh nilai numerik pada contoh terhitung telah diverifikasi menggunakan skrip perhitungan numerik Python.</p>

<details>
<summary><h2>Bab 1: Mengapa Metode Numerik Dibutuhkan dalam Konduksi Panas</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan peran solusi numerik melengkapi solusi analitik pada persoalan konduksi panas nyata, memetakan rantai pemodelan fisis-matematis-komputasional, serta menetapkan kerangka kerja verifikasi dasar.</p>

  <details>
  <summary><h3>A. Keterbatasan Solusi Analitik pada Geometri dan Kondisi Batas Nyata</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara terukur kapan solusi analitik tertutup tidak lagi praktis dan mengapa diskretisasi numerik diperlukan pada sistem konduksi teknik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat keberadaan solusi analitik tertutup: geometri sederhana, sifat termal konstan, dan kondisi batas linear. Sumber: Bergman, Lavine, Incropera &amp; DeWitt (2018), Bab 4.</li>
    <li>Kompleksitas rekayasa nyata: geometri sudut tak beraturan, komposit multi-lapis, konduktivitas bergantung temperatur $k(T)$, dan radiasi permukaan nonlinear. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Keunggulan metode numerik: menggantikan persamaan diferensial parsial (PDP) kontinu dengan sistem persamaan aljabar di titik-titik diskret (node). Sumber: Özişik et al. (2017), Bab 1.</li>
    <li>Biaya komputasi versus akurasi: kompromi antara ukuran langkah grid, jumlah node, dan toleransi iterasi. Sumber: Patankar (1980), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T(x,y,z,t)$ menyatakan medan temperatur kontinu dalam satuan $\mathrm{K}$ atau $^\circ\mathrm{C}$; $N$ menyatakan jumlah total node diskret; $k(T)$ adalah konduktivitas termal bergantung temperatur ($\mathrm{W/(m\cdot K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan konduksi umum 3-D: $\nabla \cdot (k \nabla T) + \dot{q} = \rho c_p \frac{\partial T}{\partial t}$.</li>
    <li>Pemetaan kontinu ke diskret: $T(x,y,t) \approx T_{i,j}^{p}$ pada koordinat $(x_i, y_j)$ dan tingkat waktu $t^p = p\,\Delta t$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh konseptual: membandingkan analisis dinding datar 1-D ($k$ konstan) yang memiliki solusi analitik linear terhadap sambungan sudut isolasi tangki bersirip 2-D yang memerlukan diskretisasi beda hingga.</li>
    <li>Latihan: identifikasi tiga fitur fisis pada blok silinder mesin yang mencegah penggunaan solusi pemisahan variabel sederhana.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas motivasi dan klasifikasi umum konduksi numerik; penurunan skema diskretisasi dimulai pada Bab 2 dan Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Berlandaskan teori dasar konduksi pada buku pengantar perpindahan kalor dan menjadi fondasi pemilihan metode pada seluruh bab selanjutnya.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap metode numerik selalu menghasilkan jawaban eksak tanpa memeriksa galat pemotongan dan galat pembulatan.</li>
    <li>Mengabaikan solusi analitik sederhana yang tetap penting sebagai tolok ukur verifikasi kode.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Rantai Pemodelan: Fisis, Matematis, Diskret, dan Komputasional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur kerja terstruktur dari sistem fisis hingga interpretasi hasil simulasi konduksi numerik secara bertanggung jawab.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tahap 1 (Model Fisis): penyederhanaan geometri, penetapan dimensi (1-D/2-D/3-D), dan identifikasi mekanisme batas. Sumber: Patankar (1980), Bab 1.</li>
    <li>Tahap 2 (Model Matematis): perumusan PDP pengatur, syarat awal (IC), dan syarat batas (BC). Sumber: Özişik et al. (2017), Bab 1.</li>
    <li>Tahap 3 (Model Diskret): pemilihan metode FDM/FVM/FEM, pembangkitan mesh, dan formulasi persamaan node. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Tahap 4 (Solusi dan Verifikasi): penyelesaian matriks, uji konvergensi grid, dan pemeriksaan neraca energi global. Sumber: ASME V&amp;V 20-2009.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IC adalah kondisi awal ($t=0$); BC adalah kondisi batas pada $\partial\Omega$; galat pemodelan adalah selisih antara model matematis dan realitas fisis; galat numerik adalah selisih antara solusi diskret dan solusi eksak PDP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Neraca energi global tunak: $\sum Q_{\mathrm{masuk}} + \dot{q}\,V - \sum Q_{\mathrm{keluar}} = 0$ (target residu relatif $\lt 10^{-3}$ atau lebih ketat).</li>
    <li>Hierarki galat: $e_{\mathrm{total}} = e_{\mathrm{pemodelan}} + e_{\mathrm{diskretisasi}} + e_{\mathrm{iterasi}} + e_{\mathrm{pembulatan}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: merumuskan rantai empat tahap untuk dinding tungku berlapis refraktori dan isolasi wol mineral dengan panas hilang konveksi ke udara ruang.</li>
    <li>Latihan: bedakan galat pemodelan dari galat diskretisasi pada kasus pelat tipis yang diasumsikan adiabatik pada tepi atasnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas validasi eksperimen berbasis instrumen laboratorium secara rinci; fokus pada disiplin verifikasi numerik.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung erat dengan Bab 16 tentang verifikasi solusi numerik vs analitik dan Bab 18 tentang keterbatasan perangkat lunak.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung memasukkan geometri CAD kompleks ke perangkat lunak tanpa menyusun perkiraan tangan (<em>back-of-the-envelope</em>) terlebih dahulu.</li>
    <li>Mencampuradukkan konvergensi iterasi dengan kebenaran fisis model.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Klasifikasi PDP Perpindahan Kalor: Eliptik, Parabolik, dan Hiperbolik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan persamaan konduksi tunak dan transien untuk menentukan sifat propagasi informasi serta pemilihan metode numerik yang tepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan eliptik (konduksi tunak Laplace/Poisson): setiap node dipengaruhi oleh seluruh batas secara serentak. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Persamaan parabolik (konduksi transien difusi Fourier): solusi maju dalam waktu (<em>marching</em>) dari kondisi awal tertentu. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Implikasi pada syarat batas: masalah eliptik menuntut BC tertutup pada seluruh keliling domain; masalah parabolik menuntut IC plus BC. Sumber: Patankar (1980), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk bentuk umum $A u_{xx} + B u_{xy} + C u_{yy} = F$: diskriminan $\Delta = B^2 - 4AC$. Eliptik jika $\Delta \lt 0$; parabolik jika $\Delta = 0$; hiperbolik jika $\Delta \gt 0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Konduksi 2-D tunak (eliptik): $\frac{\partial^2 T}{\partial x^2} + \frac{\partial^2 T}{\partial y^2} + \frac{\dot{q}}{k} = 0$ ($A=1, B=0, C=1 \Rightarrow \Delta = -4 \lt 0$).</li>
    <li>Konduksi 1-D transien (parabolik): $\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}$ ($A=\alpha, B=0, C=0 \Rightarrow \Delta = 0$).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mengklasifikasikan persamaan difusi panas transien 2-D sebagai parabolik dalam waktu dan eliptik pada bidang ruang $(x,y)$.</li>
    <li>Latihan: jelaskan mengapa perubahan suhu pada satu sisi dinding tunak langsung memengaruhi seluruh domain interior dalam sistem aljabar eliptik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Persamaan hiperbolik (konduksi non-Fourier / gelombang panas Cattaneo) tidak menjadi fokus buku pengantar ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan pemisahan struktur buku: Bab 4–8 membahas masalah eliptik (tunak) dan Bab 10–13 membahas masalah parabolik (transien).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa menetapkan kondisi batas pada salah satu sisi domain tertutup untuk persoalan konduksi tunak eliptik sehingga matriks menjadi singular.</li>
    <li>Mencoba menyelesaikan persamaan parabolik mundur dalam waktu tanpa teknik regularisasi inversi khusus.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Perbandingan Ringkas FDM, FVM, dan FEM</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan prinsip dasar, kelebihan, dan keterbatasan metode beda hingga (FDM), volume hingga (FVM), dan elemen hingga (FEM) untuk konduksi panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>FDM: aproksimasi turunan langsung dari deret Taylor pada grid terstruktur; paling mudah diturunkan untuk pemula. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>FVM: integrasi hukum konservasi energi pada setiap volume kontrol (CV); menjamin konservasi fluks lokal dan global secara alami. Sumber: Patankar (1980), Bab 3.</li>
    <li>FEM: aproksimasi variational/residu berbobot pada elemen segitiga/segiempat tak terstruktur; unggul pada geometri lengkung rumit. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FDM bekerja pada bentuk diferensial kuat; FVM pada bentuk integral konservasi; FEM pada bentuk lemah (<em>weak form</em>) menggunakan fungsi bentuk $N_k(x,y)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk integral FVM pada volume kontrol $\Delta V$: $\int_{\partial(\Delta V)} (-k \nabla T)\cdot \mathbf{n}\,dA = \int_{\Delta V} \dot{q}\,dV$.</li>
    <li>Pemilihan praktis: gunakan FDM untuk studi konsep grid terstruktur; FVM untuk kode konservasi panas multi-material; FEM pada paket CAD/CAE industri.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan penerapan metode FDM dan FVM pada dinding komposit dua lapis dengan perbedaan konduktivitas termal besar ($k_1 = 45\ \mathrm{W/(m\cdot K)}$, $k_2 = 0{,}04\ \mathrm{W/(m\cdot K)}$).</li>
    <li>Latihan: jelaskan mengapa FVM tetap mempertahankan kekekalan energi bahkan pada mesh yang relatif kasar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumusan matriks kekakuan FEM struktural maupun algoritma CFD turbulensi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca memahami FVM pada Bab 9 dan pengantar FEM di perangkat lunak pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap perangkat lunak FEM selalu lebih akurat daripada FDM tanpa memedulikan kualitas mesh atau konvergensi.</li>
    <li>Menggunakan FDM langsung pada antarmuka dua material berbeda tanpa merata-ratakan konduktivitas secara harmonik atau memakai neraca energi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Satuan SI, Notasi Indeks, dan Disiplin Komputasi Rekayasa</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan konvensi satuan SI konsisten, notasi indeks ruang-waktu standar, dan kebiasaan verifikasi angka dalam perhitungan numerik konduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi satuan SI: panjang ($\mathrm{m}$), waktu ($\mathrm{s}$), temperatur ($\mathrm{K}$ atau $^\circ\mathrm{C}$ untuk beda), kalor ($W$), fluks ($\mathrm{W/m^2}$), konduktivitas ($\mathrm{W/(m\cdot K)}$), difusivitas ($\mathrm{m^2/s}$). Sumber: Bergman et al. (2018), Bab 1.</li>
    <li>Notasi indeks node: indeks $i$ pada sumbu-$x$, $j$ pada sumbu-$y$, serta superskrip $p$ untuk tingkat waktu ($t^p = p\,\Delta t$). Sumber: Bergman et al. (2018), Bab 4 &amp; 5.</li>
    <li>Presisi bilangan floating-point: gunakan presisi ganda (IEEE 754 <em>float64</em>, ~15–17 digit signifikan) untuk menghindari galat pembulatan akumulatif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Difusivitas termal $\alpha = \frac{k}{\rho c_p}$ ($\mathrm{m^2/s}$); laju pembangkitan kalor volumetrik $\dot{q}$ ($\mathrm{W/m^3}$); koefisien konveksi $h$ ($\mathrm{W/(m^2\cdot K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Konversi suhu aman: selisih $\Delta T\ (\mathrm{K}) = \Delta T\ (^\circ\mathrm{C})$; untuk radiasi wajib pakai Kelvin mutlak ($T[\mathrm{K}] = T[^\circ\mathrm{C}] + 273{,}15$).</li>
    <li>Pengecekan dimensi suku diskret: satuan $\frac{k\,\Delta T}{\Delta x^2}$ harus sama dengan $\dot{q}$ dan $\rho c_p \frac{\Delta T}{\Delta t}$, yaitu $\mathrm{W/m^3}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh verifikasi: untuk baja karbon ($k=45\ \mathrm{W/(m\cdot K)}$, $\rho=7850\ \mathrm{kg/m^3}$, $c_p=460\ \mathrm{J/(kg\cdot K)}$), diperoleh $\alpha = \frac{45}{7850 \times 460} = 1{,}246192\times 10^{-5}\ \mathrm{m^2/s}$.</li>
    <li>Latihan: periksa apakah pencampuran tebal dinding dalam $\mathrm{cm}$ dengan $k$ dalam $\mathrm{W/(m\cdot K)}$ mengacaukan bilangan Biot dan Fourier.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman paralel GPU maupun optimasi kompiler tingkat lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar notasi seragam bagi Bab 2 hingga Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan temperatur dalam Celsius ke dalam hukum radiasi Stefan-Boltzmann $\sigma T^4$.</li>
    <li>Lupa mengonversi $\Delta x$ dari $\mathrm{mm}$ atau $\mathrm{cm}$ ke $\mathrm{m}$ sebelum menghitung bilangan Fourier $\mathrm{Fo} = \alpha\Delta t / \Delta x^2$.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 2: Aproksimasi Beda Hingga dari Deret Taylor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan rumus beda maju, beda mundur, beda pusat orde dua untuk turunan pertama dan kedua, serta memperkenalkan analisis orde galat pemotongan lokal.</p>

  <details>
  <summary><h3>A. Ekspansi Deret Taylor dan Galat Pemotongan Lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan ekspansi Taylor di sekitar node $i$ untuk mengukur ketelitian aproksimasi turunan diskret secara analitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspansi Taylor maju dan mundur untuk fungsi mulus $T(x)$ dengan langkah seragam $\Delta x$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Makna notasi Big-O: $\mathcal{O}(\Delta x^n)$ menyatakan bahwa galat pemotongan menyusut sebanding dengan pangkat $n$ ukuran grid. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Hubungan kehalusan fungsi dengan keabsahan deret Taylor pada bidang batas atau antarmuka material.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_{i+1} = T(x_i + \Delta x)$, $T_{i-1} = T(x_i - \Delta x)$, dan $\tau$ adalah galat pemotongan lokal (<em>local truncation error</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Deret Taylor maju: $T_{i+1} = T_i + \Delta x\,T'_i + \frac{\Delta x^2}{2!}T''_i + \frac{\Delta x^3}{3!}T'''_i + \frac{\Delta x^4}{4!}T^{(4)}_i + \cdots$.</li>
    <li>Deret Taylor mundur: $T_{i-1} = T_i - \Delta x\,T'_i + \frac{\Delta x^2}{2!}T''_i - \frac{\Delta x^3}{3!}T'''_i + \frac{\Delta x^4}{4!}T^{(4)}_i - \cdots$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mengestimasi suku dominan galat jika deret dipotong pada suku $\Delta x^2$ ketika grid diperhalus separuh ($\Delta x \to \Delta x/2$ membuat galat turun faktor $4$).</li>
    <li>Latihan: tuliskan ekspansi Taylor untuk $T_{i+2}$ hingga suku orde empat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengasumsikan fungsi temperatur terdiferensialkan secukupnya di dalam domain homogen.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar matematis bagi penurunan beda hingga turunan pertama (Subbab B) dan turunan kedua (Subbab C).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghilangkan suku sisa tanpa memverifikasi pangkat terendah $\Delta x$ yang tersisa.</li>
    <li>Menganggap galat kecil pada satu titik berarti seluruh domain bebas galat.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Beda Maju, Beda Mundur, dan Beda Pusat untuk Turunan Pertama</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung aproksimasi gradien temperatur $\frac{\partial T}{\partial x}$ menggunakan tiga skema dasar dan membandingkan orde akurasinya.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Beda maju (<em>forward difference</em>) dan beda mundur (<em>backward difference</em>) berorde akurasi satu $\mathcal{O}(\Delta x)$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Beda pusat (<em>central difference</em>) meniadakan suku genap sehingga mencapai orde akurasi dua $\mathcal{O}(\Delta x^2)$. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Pemakaian praktis: beda maju/mundur lazim dipakai untuk menghitung fluks di permukaan batas $q''_s = -k(\partial T/\partial x)_s$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T'_i = \left(\frac{\partial T}{\partial x}\right)_i$ ($\mathrm{K/m}$). Indeks $i$ berada pada node evaluasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Beda maju: $T'_i = \frac{T_{i+1} - T_i}{\Delta x} + \mathcal{O}(\Delta x)$.</li>
    <li>Beda mundur: $T'_i = \frac{T_i - T_{i-1}}{\Delta x} + \mathcal{O}(\Delta x)$.</li>
    <li>Beda pusat: $T'_i = \frac{T_{i+1} - T_{i-1}}{2\Delta x} + \mathcal{O}(\Delta x^2)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: menguji $T(x)=100+400x-2000x^2$ di $x=0{,}05\ \mathrm{m}$ dengan $\Delta x=0{,}025\ \mathrm{m}$ ($T(0{,}025)=108{,}75$, $T(0{,}05)=115{,}00$, $T(0{,}075)=118{,}75$) menghasilkan beda maju $150{,}00\ \mathrm{K/m}$, beda pusat $200{,}00\ \mathrm{K/m}$, dan turunan eksak $200{,}00\ \mathrm{K/m}$ (galat beda pusat $0{,}00\ \mathrm{K/m}$ karena $T'''=0$).</li>
    <li>Latihan: hitung galat relatif beda maju versus beda pusat pada profil temperatur eksponensial.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Skema satu-sisi orde dua (tiga titik) dijelaskan terpisah pada Subbab D.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk mengevaluasi fluks kalor pasca-pemrosesan dan syarat batas Neumann/Robin pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai pembagi $\Delta x$ bukannya $2\Delta x$ pada rumus beda pusat.</li>
    <li>Salah tanda saat menghitung fluks masuk/keluar menurut hukum Fourier $q'' = -k\nabla T$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Aproksimasi Beda Pusat untuk Turunan Kedua</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tiga titik orde dua bagi turunan kedua $\frac{\partial^2 T}{\partial x^2}$ yang menjadi inti persamaan difusi konduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan deret Taylor maju dan mundur meniadakan suku ganjil $T'_i$ dan $T'''_i$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Interpretasi fisis: selisih rata-rata tetangga terhadap node pusat mencerminkan kelengkungan profil temperatur lokal. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Orde pemotongan adalah $\mathcal{O}(\Delta x^2)$ pada grid seragam.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T''_i = \left(\frac{\partial^2 T}{\partial x^2}\right)_i$ ($\mathrm{K/m^2}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Turunan kedua beda pusat: $T''_i = \frac{T_{i+1} - 2T_i + T_{i-1}}{\Delta x^2} - \frac{\Delta x^2}{12}T^{(4)}_i + \cdots = \frac{T_{i+1} - 2T_i + T_{i-1}}{\Delta x^2} + \mathcal{O}(\Delta x^2)$.</li>
    <li>Uji tanda fisis: tanpa pembangkitan kalor tunak 1-D ($T''=0$), diperoleh $T_i = \frac{T_{i+1}+T_{i-1}}{2}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk konduksi 1-D dengan $\dot{q}=10^6\ \mathrm{W/m^3}$, $k=20\ \mathrm{W/(m\cdot K)}$, $\Delta x=0{,}025\ \mathrm{m}$, suku $\dot{q}\Delta x^2/k = 31{,}25\ \mathrm{K}$.</li>
    <li>Latihan: buktikan secara aljabar bahwa kombinasi linear $(T_{i+1}-2T_i+T_{i-1})/\Delta x^2$ eksak untuk semua polinomial hingga derajat 3.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada grid seragam; grid tak seragam dibahas pada Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung membentuk molekul lima titik 2-D pada Bab 4 dan persamaan transien pada Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan $\Delta x$ bukannya $\Delta x^2$ di penyebut turunan kedua.</li>
    <li>Lupa faktor koefisien $-2$ pada node pusat $T_i$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Beda Satu-Sisi Orde Dua untuk Evaluasi Gradien Batas</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus tiga titik satu-sisi guna mempertahankan akurasi orde dua $\mathcal{O}(\Delta x^2)$ di dinding batas domain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelemahan beda maju/mundur dua titik di batas: menurunkan akurasi global gradien batas ke $\mathcal{O}(\Delta x)$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Kombinasi node $i$, $i+1$, $i+2$ mengeliminasi suku orde kedua dalam ekspansi Taylor. Sumber: Özişik et al. (2017), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Node $i=0$ adalah batas kiri domain; node $i=N$ adalah batas kanan domain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Beda maju orde dua (batas kiri): $T'_0 = \frac{-3T_0 + 4T_1 - T_2}{2\Delta x} + \mathcal{O}(\Delta x^2)$.</li>
    <li>Beda mundur orde dua (batas kanan): $T'_N = \frac{3T_N - 4T_{N-1} + T_{N-2}}{2\Delta x} + \mathcal{O}(\Delta x^2)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada profil parabola $T(x)=100+400x-2000x^2$ dengan $\Delta x=0{,}025\ \mathrm{m}$ ($T_0=100{,}00$, $T_1=108{,}75$, $T_2=115{,}00$), skema tiga titik orde kedua menghasilkan $T'_0 = (-300+435-115)/0{,}05 = 400{,}00\ \mathrm{K/m}$, identik dengan turunan analitik di $x=0$.</li>
    <li>Latihan: turunkan koefisien $(-3, 4, -1)$ dari sistem persamaan linear dua ekspansi Taylor untuk $T_1$ dan $T_2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila ukuran dua interval terdekat seragam ($\Delta x$).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perlakuan syarat batas fluks (Neumann) dan konveksi (Robin) pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar tanda antara batas kiri dan batas kanan sehingga fluks kalor berbalik arah.</li>
    <li>Menerapkan rumus ini melintasi batas antarmuka dua material dengan konduktivitas berbeda.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Konsistensi, Galat Pembulatan, dan Batas Minimum Ukuran Langkah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis interaksi antara galat pemotongan yang turun saat $\Delta x \to 0$ dan galat pembulatan yang naik pada langkah grid ekstrem kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat konsistensi skema: galat pemotongan lokal $\tau \to 0$ ketika $\Delta x \to 0$ (dan $\Delta t \to 0$ untuk transien). Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Fenomena pembatalan angka (<em>catastrophic cancellation</em>): pengurangan $T_{i+1}-T_i$ yang sangat berdekatan memperbesar galat mesin $\varepsilon_m \approx 2{,}22\times 10^{-16}$. Sumber: Özişik et al. (2017), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\varepsilon_m$ adalah epsilon mesin IEEE 754 presisi ganda; $h_{\mathrm{opt}}$ adalah ukuran langkah optimal yang meminimalkan jumlah galat pemotongan dan pembulatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Model total galat beda pusat orde dua: $E_{\mathrm{tot}}(\Delta x) \approx C_1 \Delta x^2 + \frac{C_2 \varepsilon_m}{\Delta x}$.</li>
    <li>Skala optimum teoretis: $\Delta x_{\mathrm{opt}} \sim \varepsilon_m^{1/3} \approx 6\times 10^{-6}$ (dalam variabel tak berdimensi orde satu).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan grafik galat log-log untuk mengidentifikasi rezim dominasi galat pemotongan (kemiringan $+2$) versus rezim pembulatan.</li>
    <li>Latihan: jelaskan mengapa dalam praktik rekayasa konduksi ukuran mesh jarang perlu lebih kecil dari $10^{-4}\ \mathrm{m}$ kecuali pada lapisan tipis mikro.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas aritmetika presisi kuadrupel atau simbolik.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan studi independensi grid dan metode Richardson/GCI pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memaksa $\Delta x = 10^{-12}\ \mathrm{m}$ dengan asumsi selalu lebih akurat.</li>
    <li>Mengabaikan verifikasi kemiringan orde konvergensi pada grafik galat.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 3: Konstruksi Grid (Meshing) dan Geometri Diskretisasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menjelaskan cara membagi domain konduksi menjadi jaringan titik node, merawat grid tak seragam, serta memetakan material komposit dan geometri simetris.</p>

  <details>
  <summary><h3>A. Grid Seragam, Rasio Aspek, dan Orientasi Koordinat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jaringan node seragam 1-D dan 2-D dengan rasio aspek terkendali agar matriks persamaan tetap berkondisi baik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi grid terstruktur $(i,j)$ dengan jarak $\Delta x$ dan $\Delta y$. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Pengaruh rasio aspek $AR = \Delta x / \Delta y$: rasio mendekati $1$ meminimalkan anisotropi galat dan mempercepat konvergensi iteratif. Sumber: Patankar (1980), Bab 4.</li>
    <li>Penyelarasan sumbu grid dengan permukaan batas datar untuk menghindari aproksimasi tangga (<em>stair-stepping</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$N_x, N_y$ adalah jumlah node sepanjang sumbu-$x$ dan $y$; $M = (N_x-2)(N_y-2)$ adalah jumlah node interior pada batas Dirichlet penuh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jumlah node dari ukuran langkah: $N_x = \frac{L_x}{\Delta x} + 1$, $N_y = \frac{L_y}{\Delta y} + 1$.</li>
    <li>Rasio aspek sel: $AR = \max(\Delta x/\Delta y,\, \Delta y/\Delta x)$ (idealnya $AR \le 3$ pada daerah gradien tinggi).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pelat $0{,}2\ \mathrm{m} \times 0{,}2\ \mathrm{m}$ dengan $\Delta x = \Delta y = 0{,}05\ \mathrm{m}$ memiliki $N_x = N_y = 5$ (25 node total, 9 node interior).</li>
    <li>Latihan: hitung jumlah node interior jika grid diperhalus dua kali lipat menjadi $\Delta x = \Delta y = 0{,}025\ \mathrm{m}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas grid Kartesius terstruktur; mesh segitiga tak terstruktur diulas secara konseptual pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan tata letak node untuk persamaan 2-D Bab 4 dan kasus isolasi Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyamakan jumlah segmen ($L/\Delta x$) dengan jumlah titik node ($L/\Delta x + 1$).</li>
    <li>Menggunakan sel sangat pipih ($AR \gt 10$) tanpa alasan fisis gradien satu arah.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Grid Tak Seragam dan Strategi Pemadatan Lokal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus beda hingga untuk jarak node tak seragam $\Delta x_W \ne \Delta x_E$ guna menghemat node di daerah gradien rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan pemadatan mesh dekat permukaan konveksi kuat, sudut tajam, atau sumber panas lokal. Sumber: Patankar (1980), Bab 4.</li>
    <li>Ekspansi Taylor pada dua interval berbeda $\Delta x_+$ dan $\Delta x_-$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Batas rasio ekspansi antar sel bertetangga ($r_e = \Delta x_{i+1}/\Delta x_i \le 1{,}2\text{--}1{,}3$) untuk menjaga akurasi orde efektif.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta x_+ = x_{i+1}-x_i$ dan $\Delta x_- = x_i - x_{i-1}$; $r_e$ adalah faktor pertumbuhan (<em>expansion ratio</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Turunan kedua grid tak seragam: $T''_i \approx \frac{2}{\Delta x_+ + \Delta x_-}\left(\frac{T_{i+1}-T_i}{\Delta x_+} - \frac{T_i - T_{i-1}}{\Delta x_-}\right)$.</li>
    <li>Uji reduksi: jika $\Delta x_+ = \Delta x_- = \Delta x$, rumus kembali tepat menjadi $\frac{T_{i+1}-2T_i+T_{i-1}}{\Delta x^2}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada sambungan $\Delta x_- = 0{,}01\ \mathrm{m}$ dan $\Delta x_+ = 0{,}02\ \mathrm{m}$, diskretisasi $\frac{2}{0{,}03}\left(\frac{T_{i+1}-T_i}{0{,}02} - \frac{T_i-T_{i-1}}{0{,}01}\right)$ menghasilkan bobot koefisien $3333{,}33\,T_{i+1} - 10000{,}00\,T_i + 6666{,}67\,T_{i-1}$ (jumlah bobot tetangga $10000{,}00$ tepat sama dengan $|a_i|$).</li>
    <li>Latihan: rancang deret geometrik 6 interval untuk tebal dinding $0{,}1\ \mathrm{m}$ dengan pemadatan di dinding kiri.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pembangkitan grid kurvilinier eliptik maupun pemetaan konformal.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk analisis antarmuka material pada Subbab C dan FVM Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai rasio pertumbuhan sel terlalu besar ($r_e \gt 2$) sehingga memicu osilasi dan penurunan orde akurasi.</li>
    <li>Menggunakan rumus grid seragam secara keliru pada tabel node tak seragam.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Antarmuka Material Komposit dan Konduktivitas Harmonik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani lompatan konduktivitas termal $k_1 \ne k_2$ di antara dua lapisan material dengan benar agar fluks kalor kekal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat fisis di antarmuka kontak sempurna: kontinuitas temperatur $T_1 = T_2$ dan kontinuitas fluks $-k_1 \partial T_1/\partial x = -k_2 \partial T_2/\partial x$. Sumber: Bergman et al. (2018), Bab 3.</li>
    <li>Mengapa rata-rata harmonik wajib digunakan untuk hambatan konduksi seri antar node melintasi antarmuka. Sumber: Patankar (1980), Bab 4.</li>
    <li>Perlakuan resistansi kontak termal $R''_{t,c}$ ($\mathrm{m^2\cdot K/W}$) sebagai node/tahanan tambahan di antara permukaan.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$k_e$ adalah konduktivitas efektif antarmuka timur ($e$); $f_e = \delta x_{e+}/\Delta x_e$ adalah faktor interpolasi jarak antarmuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rata-rata harmonik (jarak sama): $k_e = \frac{2 k_P k_E}{k_P + k_E}$.</li>
    <li>Bentuk umum jarak tak sama: $k_e = \left(\frac{1-f_e}{k_P} + \frac{f_e}{k_E}\right)^{-1}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: baja ($k_P = 45\ \mathrm{W/(m\cdot K)}$) bertemu isolasi ($k_E = 0{,}04\ \mathrm{W/(m\cdot K)}$): rata-rata aritmetika memberi $22{,}52$ (salah fatal!), sedangkan harmonik memberi $0{,}0799\ \mathrm{W/(m\cdot K)}$ yang mencerminkan dominasi hambatan isolasi.</li>
    <li>Latihan: hitung fluks tunak dua lapis menggunakan $k_e$ harmonik dan bandingkan dengan rangkaian hambatan termal seri analitik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan kontak sempurna kecuali dinyatakan terdapat resistansi kontak $R''_{t,c}$.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada desain isolasi multi-lapis Bab 14 dan konservasi volume hingga Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai rata-rata aritmetika $(k_P + k_E)/2$ melintasi batas logam–isolasi sehingga melebih-lebihkan laju panas ratusan kali lipat.</li>
    <li>Menempatkan lompatan material tanpa menempelkan batas sel tepat pada permukaan antarmuka.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Eksploitasi Bidang Simetri untuk Efisiensi Komputasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengurangi ukuran domain dan jumlah node secara drastis dengan memanfaatkan simetri geometri, material, dan kondisi batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip simetri termal: pada bidang simetri tidak ada perpindahan kalor melintang sehingga berlaku kondisi adiabatik $\partial T/\partial n = 0$. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Penghematan biaya: membelah pelat persegi bersimetri dua sumbu menjadi seperempat memangkas node hingga 75% dan waktu iterasi jauh lebih banyak. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbf{n}$ adalah vektor satuan normal luar pada bidang simetri; kondisi simetri ekuivalen dengan fluks nol ($q''_n = 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Syarat batas simetri: $\left.\frac{\partial T}{\partial n}\right|_{\mathrm{sim}} = 0 \Rightarrow T_{\mathrm{bayangan}} = T_{\mathrm{tetangga\ dalam}}$.</li>
    <li>Pemulihan laju kalor total: $Q_{\mathrm{total}} = m \cdot Q_{\mathrm{domain\ reduksi}}$ dengan $m$ faktor kelipatan simetri (2, 4, atau 8).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada pelat $5\times 5$ Bab 4 dengan sisi atas $200^\circ\mathrm{C}$ dan tiga sisi lain $20^\circ\mathrm{C}$, simetri kiri-kanan membuat $T_{1,1}=T_{1,3}$, $T_{2,1}=T_{2,3}$, $T_{3,1}=T_{3,3}$, memangkas variabel dari 9 menjadi 6.</li>
    <li>Latihan: identifikasi faktor reduksi simetri pada potongan melintang cerobong persegi berinsulasi seragam.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Simetri hanya sah bila geometri, sifat material, sumber panas, dan kondisi batas seluruhnya simetris.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan perlakuan node batas Neumann pada Bab 5 dan penghematan solusi linear Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai simetri geometri padahal temperatur batas kiri dan kanan berbeda.</li>
    <li>Lupa mengalikan laju kalor hasil domain reduksi dengan faktor kelipatan $m$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Penomoran Node dan Struktur Pita Matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan koordinat 2-D $(i,j)$ ke vektor indeks 1-D $k$ secara sistematis untuk meminimalkan lebar pita (<em>bandwidth</em>) matriks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemetaan leksikografis baris-per-baris: $k(i,j) = (j-1)N_x^{\mathrm{int}} + i$. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Pengaruh arah penomoran terhadap lebar pita matriks $b_w$: selalu nomori sepanjang sumbu dengan jumlah node interior lebih sedikit. Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$[A]\{T\} = \{b\}$ adalah bentuk matriks global; $b_w$ adalah setengah lebar pita matriks yang menampung entri tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Lebar pita maksimum (penomoran baris): $b_w \approx \min(N_x^{\mathrm{int}}, N_y^{\mathrm{int}})$.</li>
    <li>Jumlah entri matriks penuh $M^2$ vs matriks pita $M(2b_w + 1)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: domain memanjang $100 \times 10$ node interior memiliki $M=1000$. Penomoran sepanjang sisi pendek memberi $b_w=10$ (jauh lebih hemat memori dibanding $b_w=100$).</li>
    <li>Latihan: susun tabel pemetaan $(i,j) \mapsto k$ untuk grid interior $3\times 3$ pada pelat persegi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Penomoran tak terstruktur seperti algoritma Cuthill-McKee hanya disinggung sebagai catatan pengayaan.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung mendukung implementasi penyelesai matriks langsung dan pita pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpan matriks besar sebagai larik padat (<em>dense</em>) padahal 95%+ entrinya adalah nol.</li>
    <li>Salah indeks batas antara penomoran berbasis-0 (Python/C) dan berbasis-1 (MATLAB/buku teks).</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 4: Konduksi 1-D dan 2-D Tunak dengan Metode Beda Hingga</h2></summary>

<p><strong>Catatan:</strong> Bab ini merumuskan persamaan diskret untuk konduksi 1-D (dengan dan tanpa pembangkitan kalor) serta persamaan Laplace dan Poisson 2-D tunak pada grid Kartesius seragam.</p>

  <details>
  <summary><h3>A. Konduksi 1-D Tunak tanpa Pembangkitan Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan beda hingga untuk dinding datar 1-D tunak dan memverifikasi bahwa solusi numeriknya mereproduksi profil linear eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan pengatur: $d^2T/dx^2 = 0$ pada $k$ konstan. Sumber: Bergman et al. (2018), Bab 3.</li>
    <li>Sifat nilai rata-rata: temperatur tiap node interior adalah rata-rata aritmetika kedua tetangganya. Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_i$ temperatur node ke-$i$ ($^\circ\mathrm{C}$); $T_0$ dan $T_N$ temperatur batas kiri dan kanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan node interior: $T_{i-1} - 2T_i + T_{i+1} = 0 \iff T_i = \frac{T_{i-1}+T_{i+1}}{2}$.</li>
    <li>Sistem tridiagonal simetris dominan diagonal untuk $i = 1, \dots, N-1$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dinding tebal $0{,}2\ \mathrm{m}$ dengan $T_0 = 200^\circ\mathrm{C}$, $T_4 = 40^\circ\mathrm{C}$ ($\Delta x = 0{,}05\ \mathrm{m}$) menghasilkan tepat $T_1 = 160^\circ\mathrm{C}$, $T_2 = 120^\circ\mathrm{C}$, $T_3 = 80^\circ\mathrm{C}$.</li>
    <li>Latihan: hitung fluks kalor tiap segmen bila $k=15\ \mathrm{W/(m\cdot K)}$ dan pastikan bernilai sama di seluruh segmen.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada geometri dinding datar 1-D dengan $k$ konstan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi uji tolok ukur dasar sebelum menambahkan suku sumber kalor pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa ketiadaan selisih antara solusi numerik dan analitik terjadi karena turunan ke-4 fungsi linear bernilai nol.</li>
    <li>Salah memasang nilai batas di ruas kanan vektor $\{b\}$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Konduksi 1-D Tunak dengan Pembangkitan Kalor Seragam</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan suku sumber panas volumetrik $\dot{q}$ ke dalam persamaan diskret 1-D dan membandingkannya dengan solusi parabola analitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sumber fisis $\dot{q}$: pemanasan Joule listrik, reaksi kimia eksotermik, atau peluruhan panas nuklir. Sumber: Çengel &amp; Ghajar (2020), Bab 2.</li>
    <li>Pengaruh terhadap vektor sumber $\{b\}$ tanpa mengubah matriks koefisien $[A]$. Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\dot{q}$ laju pembangkitan kalor volumetrik ($\mathrm{W/m^3}$); $L$ tebal dinding ($\mathrm{m}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan diskret node interior: $T_{i-1} - 2T_i + T_{i+1} + \frac{\dot{q}\,\Delta x^2}{k} = 0$.</li>
    <li>Solusi analitik batas simetris $T(0)=T(L)=T_s$: $T(x) = T_s + \frac{\dot{q}L^2}{2k}\frac{x}{L}\left(1 - \frac{x}{L}\right)$, maksimum di $x=L/2$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: untuk $L=0{,}1\ \mathrm{m}$, $k=20\ \mathrm{W/(m\cdot K)}$, $\dot{q}=10^6\ \mathrm{W/m^3}$, $T_s=100^\circ\mathrm{C}$, dan $\Delta x=0{,}025\ \mathrm{m}$ (3 node interior), diperoleh $T_1 = T_3 = 146{,}8750^\circ\mathrm{C}$ dan $T_2 = 162{,}5000^\circ\mathrm{C}$ dengan galat $0{,}000000^\circ\mathrm{C}$ terhadap analitik.</li>
    <li>Latihan: hitung kenaikan temperatur puncak jika konduktivitas $k$ turun separuh menjadi $10\ \mathrm{W/(m\cdot K)}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas $\dot{q}$ konstan dan seragam di dalam domain.</p>

  <h4>Keterkaitan</h4>
  <p>Berlanjut ke metode matriks tridiagonal (TDMA) pada Bab 7 dan konservasi volume hingga Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah tanda memindahkan suku $\dot{q}\Delta x^2/k$ ke ruas kanan persamaan matriks.</li>
    <li>Menghilangkan faktor $2$ dalam rumus kenaikan temperatur maksimum $\Delta T_{\max} = \dot{q}(L/2)^2/(2k)$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Persamaan Laplace 2-D Tunak dan Molekul Lima Titik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan beda hingga 2-D untuk konduksi tunak tanpa pembangkitan kalor pada grid persegi seragam ($\Delta x = \Delta y$).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penjumlahan aproksimasi turunan kedua arah-$x$ dan arah-$y$ menghasilkan stensil lima titik (<em>five-point stencil</em>). Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Interpretasi rata-rata: temperatur node pusat tepat sama dengan rata-rata empat tetangga terdekat (utara, selatan, timur, barat). Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Notasi kompas: $T_{i,j}$ (pusat), $T_{i+1,j}$ (timur), $T_{i-1,j}$ (barat), $T_{i,j+1}$ (utara/bawah sesuai orientasi indeks), $T_{i,j-1}$ (selatan/atas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Grid tak sama: $\frac{T_{i+1,j}-2T_{i,j}+T_{i-1,j}}{\Delta x^2} + \frac{T_{i,j+1}-2T_{i,j}+T_{i,j-1}}{\Delta y^2} = 0$.</li>
    <li>Grid persegi ($\Delta x = \Delta y$): $T_{i+1,j} + T_{i-1,j} + T_{i,j+1} + T_{i,j-1} - 4T_{i,j} = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi (konvensi indeks matriks: pada subbab ini $(i,j)$ menyatakan (baris dari atas, kolom dari kiri) pada kisi 3×3 interior, berbeda dari indeks Kartesius $(x,y)$ Bab 1E): pelat persegi $0{,}2\times 0{,}2\ \mathrm{m}$ ($\Delta x=\Delta y=0{,}05\ \mathrm{m}$, grid $5\times 5$, 9 node interior) dengan sisi atas $200^\circ\mathrm{C}$ dan tiga sisi lain $20^\circ\mathrm{C}$ menghasilkan: $T_{1,1}=T_{1,3}=97{,}1429^\circ\mathrm{C}$, $T_{1,2}=114{,}8214^\circ\mathrm{C}$, $T_{2,1}=T_{2,3}=53{,}7500^\circ\mathrm{C}$, $T_{2,2}=65{,}0000^\circ\mathrm{C}$, $T_{3,1}=T_{3,3}=32{,}8571^\circ\mathrm{C}$, dan $T_{3,2}=37{,}6786^\circ\mathrm{C}$.</li>
    <li>Latihan: periksa apakah node tengah $T_{2,2} = 65{,}0000^\circ\mathrm{C}$ tepat merupakan rata-rata dari $(T_{1,2}+T_{3,2}+T_{2,1}+T_{2,3})/4$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada media homogen isotropik tanpa sumber kalor.</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke persamaan Poisson (Subbab D) dan solusi iteratif Gauss-Seidel/SOR (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar indeks baris-kolom antara sumbu-$y$ (j) dan sumbu-$x$ (i) saat mengisi matriks batas.</li>
    <li>Menganggap nilai temperatur maksimum boleh muncul di interior pada persamaan Laplace (melanggar prinsip maksimum harmonik).</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Persamaan Poisson 2-D dengan Pembangkitan Kalor</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperluas molekul lima titik Laplace untuk memasukkan sumber panas volumetrik $\dot{q}$ pada pelat 2-D tunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk aljabar node interior dengan $\dot{q}$ konstan atau fungsi posisi $\dot{q}(x,y)$. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Pendekatan neraca energi pada sel seluas $\Delta x \Delta y$ per satuan kedalaman untuk memudahkan generalisasi batas. Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta x = \Delta y$ menghasilkan suku sumber $\dot{q}\,\Delta x^2/k$ ($\mathrm{K}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan Poisson diskret ($\Delta x = \Delta y$): $T_{i+1,j} + T_{i-1,j} + T_{i,j+1} + T_{i,j-1} - 4T_{i,j} + \frac{\dot{q}\,\Delta x^2}{k} = 0$.</li>
    <li>Bentuk iteratif Gauss-Seidel: $T_{i,j} = \frac{1}{4}\left(T_{i+1,j} + T_{i-1,j} + T_{i,j+1} + T_{i,j-1} + \frac{\dot{q}\,\Delta x^2}{k}\right)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada grid $3\times 3$ (1 node pusat) dengan semua sisi batas $20^\circ\mathrm{C}$, pembangkitan kalor merata $\dot{q}=5\times 10^4\ \mathrm{W/m^3}$, $k=10\ \mathrm{W/(m\cdot K)}$, dan $\Delta x = 0{,}05\ \mathrm{m}$ memberi $\dot{q}\Delta x^2/k = 12{,}5\ \mathrm{K}$, sehingga temperatur node pusat naik menjadi $T_{\mathrm{pusat}} = 20 + 12{,}5/4 = 23{,}125^\circ\mathrm{C}$.</li>
    <li>Latihan: modifikasi persamaan node jika pembangkitan panas hanya aktif di setengah area kiri pelat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sumber panas nonlinear bergantung suhu $\dot{q}(T)$ dibahas melalui linearisasi pada Bab 9.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perlakuan node batas dengan pembangkitan kalor pada Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa membagi suku sumber dengan $4$ saat menulis ulang rumus iteratif eksplisit $T_{i,j}$.</li>
    <li>Salah satuan ketika mengonversi daya total $P$ ($\mathrm{W}$) menjadi $\dot{q}$ ($\mathrm{W/m^3}$) untuk pelat setebal $w$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Perhitungan Laju Kalor dan Fluks Lokal dari Medan Temperatur</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung fluks kalor lokal dan laju perpindahan kalor total dari distribusi temperatur diskret yang telah diperoleh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Fourier diskret untuk fluks di antara dua node dan di permukaan batas. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Aturan trapesium untuk mengintegrasikan fluks sepanjang batas domain menjadi laju kalor per satuan panjang $Q/L$ ($\mathrm{W/m}$). Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$q''_x, q''_y$ adalah komponen fluks kalor ($\mathrm{W/m^2}$); $Q'$ adalah laju kalor per satuan kedalaman ($\mathrm{W/m}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Fluks segmen batas kiri: $q''_{x,0} \approx -k \frac{T_{1,j} - T_{0,j}}{\Delta x}$ (atau gunakan beda satu-sisi orde dua untuk akurasi lebih tinggi).</li>
    <li>Total laju kalor sepanjang sisi batas: $Q' = \sum_{j} q''_j\,\Delta y_j$ dengan bobot $\Delta y/2$ pada node sudut.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: untuk pelat $5\times 5$ Subbab C dengan $k=10\ \mathrm{W/(m\cdot K)}$ (penjumlahan beda hingga terhadap tiga node interior tepi), diperoleh $Q'_{\mathrm{atas}} = 2908{,}93\ \mathrm{W/m}$, $Q'_{\mathrm{kiri}} = Q'_{\mathrm{kanan}} = 1237{,}50\ \mathrm{W/m}$, dan $Q'_{\mathrm{bawah}} = 433{,}93\ \mathrm{W/m}$, sehingga $Q'_{\mathrm{keluar}} = 2908{,}93\ \mathrm{W/m}$ tepat seimbang dengan $Q'_{\mathrm{masuk}}$ (residu $0{,}00\%$).</li>
    <li>Latihan: bandingkan hasil laju kalor batas atas menggunakan beda maju orde satu versus beda maju orde dua.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk pasca-pemrosesan medan temperatur tunak 2-D.</p>

  <h4>Keterkaitan</h4>
  <p>Alat utama verifikasi neraca energi global pada Bab 14 dan Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memberi bobot penuh $\Delta y$ pada node sudut alih-alih $\Delta y/2$ saat menghitung integral kalor.</li>
    <li>Mengabaikan uji keseimbangan energi total ($Q'_{\mathrm{masuk}} \approx Q'_{\mathrm{keluar}}$) setelah solusi konvergen.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 5: Perlakuan Node Batas: Dirichlet, Neumann, Robin, dan Sudut</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan metode neraca energi dan titik bayangan untuk menurunkan persamaan node di seluruh jenis batas domain konduksi 2-D tanpa kehilangan sifat konservasi.</p>

  <details>
  <summary><h3>A. Kondisi Batas Dirichlet (Temperatur Diketahui)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan batas isotermal secara akurat ke dalam matriks sistem linear tanpa mengubah simetri sistem persamaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi batas jenis pertama (Dirichlet): $T(x_s, y_s) = T_s$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Teknik eliminasi ke ruas kanan $\{b\}$ versus teknik modifikasi baris identitas matriks. Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T_s$ temperatur permukaan yang ditetapkan ($\mathrm{K}$ atau $^\circ\mathrm{C}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Eliminasi untuk node interior tetangga batas kiri ($T_{0,j}=T_s$): $-4T_{1,j} + T_{2,j} + T_{1,j+1} + T_{1,j-1} = -T_s$.</li>
    <li>Keuntungan eliminasi: mempertahankan matriks koefisien tetap simetris dan definit positif.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menyusun vektor $\{b\}$ untuk 9 node interior pelat $5\times 5$ di mana sisi atas $T_s=200^\circ\mathrm{C}$ masuk dengan bobot $-200$ ke tiga node baris teratas.</li>
    <li>Latihan: modifikasi baris matriks identitas jika node batas tetap dipertahankan sebagai variabel dalam vektor $\{T\}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk batas isotermal tetap maupun fungsi posisi $T_s(x)$ yang diketahui.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi referensi perbandingan terhadap kondisi batas turunan pada Subbab B–E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memindahkan konstanta $T_s$ yang sudah diketahui ke ruas kanan sehingga nilai $T_s$ ikut dihitung sebagai variabel nol.</li>
    <li>Mengabaikan node sudut batas atas ketika menuliskan tetangga bagi node $(1,1)$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Kondisi Batas Neumann (Fluks Kalor dan Adiabatik)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan node batas fluks konstan dan dinding terisolasi (adiabatik) menggunakan volume kontrol setengah sel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi batas jenis kedua (Neumann): $-k\,\partial T/\partial n = q''_s$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Kasus khusus adiabatik/simetri: $q''_s = 0$. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Kesetaraan antara pendekatan neraca energi setengah sel dan metode node bayangan (<em>ghost node</em>).</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$q''_s$ adalah fluks kalor masuk ke permukaan ($\mathrm{W/m^2}$, positif bila panas masuk ke benda).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Neraca energi setengah sel (batas kiri rata, $\Delta x = \Delta y$): $2T_{1,j} + T_{0,j+1} + T_{0,j-1} - 4T_{0,j} + \frac{2q''_s\Delta x}{k} + \frac{\dot{q}\Delta x^2}{k} = 0$.</li>
    <li>Kasus adiabatik ($q''_s=0, \dot{q}=0$): $T_{0,j} = \frac{1}{4}(2T_{1,j} + T_{0,j+1} + T_{0,j-1})$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menghitung suku batas untuk fluks masuk pemanas $q''_s = 2000\ \mathrm{W/m^2}$ pada dinding baja ($k=40\ \mathrm{W/(m\cdot K)}$, $\Delta x=0{,}01\ \mathrm{m}$): $2q''_s\Delta x/k = 1{,}0\ \mathrm{K}$.</li>
    <li>Latihan: buktikan bahwa metode node bayangan $T_{-1,j} = T_{1,j} + 2q''_s\Delta x/k$ memberi persamaan identik dengan neraca energi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bila seluruh batas domain berupa Neumann murni, masalah tunak memerlukan setidaknya satu nilai acuan agar solusi unik.</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk bidang simetri (Bab 3) dan permukaan pemanas elektrik (Bab 14).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah arah tanda $q''_s$ (menganggap panas masuk sebagai negatif pada persamaan neraca energi).</li>
    <li>Lupa membagi luas perpindahan arah sejajar permukaan menjadi $\Delta x/2$ saat menurunkan persamaan setengah sel.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Kondisi Batas Konveksi (Robin) pada Permukaan Datar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan node permukaan konveksi dengan bilangan Biot mesh dan memeriksa pengaruhnya terhadap stabilitas diagonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi batas jenis ketiga (Robin/konveksi): $-k\,\partial T/\partial n = h(T_s - T_\infty)$. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Munculnya bilangan Biot mesh $\mathrm{Bi}_m = h\Delta x / k$ dalam koefisien node permukaan. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$h$ koefisien konveksi ($\mathrm{W/(m^2\cdot K)}$); $T_\infty$ temperatur fluida lingkungan ($^\circ\mathrm{C}$); $\mathrm{Bi}_m = \frac{h\Delta x}{k}$ tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan node permukaan kiri datar ($\Delta x = \Delta y$): $2T_{1,j} + T_{0,j+1} + T_{0,j-1} + 2\,\mathrm{Bi}_m\,T_\infty - 2(2+\mathrm{Bi}_m)T_{0,j} = 0$ (tanpa $\dot{q}$).</li>
    <li>Jika ada pembangkitan kalor $\dot{q}$, tambahkan $+\frac{\dot{q}\Delta x^2}{k}$ di sisi kiri persamaan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dinding baja ($k=45\ \mathrm{W/(m\cdot K)}$, $\Delta x=0{,}01\ \mathrm{m}$) terekspos konveksi $h=250\ \mathrm{W/(m^2\cdot K)}$ memberi $\mathrm{Bi}_m = 0{,}055556$.</li>
    <li>Latihan: tunjukkan bahwa untuk $\mathrm{Bi}_m \to 0$ persamaan mereduksi ke batas adiabatik, dan untuk $\mathrm{Bi}_m \to \infty$ mereduksi ke Dirichlet $T_{0,j} \to T_\infty$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Koefisien $h$ diasumsikan diketahui dan konstan sepanjang permukaan node.</p>

  <h4>Keterkaitan</h4>
  <p>Batas konveksi ini langsung muncul pula pada formulasi transien eksplisit Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa faktor $2$ di depan suku $\mathrm{Bi}_m\,T_\infty$ maupun di koefisien node pusat $2(2+\mathrm{Bi}_m)$.</li>
    <li>Menggunakan bilangan Biot benda penuh $h L_c / k$ alih-alih Biot mesh $h\Delta x / k$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Node Sudut Eksterior dengan Konveksi Dua Sisi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan neraca energi untuk volume kontrol seperempat sel pada sudut luar yang terpapar konveksi pada dua muka.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri seperempat sel: luas penampang konduksi setengah ($\Delta x/2$), luas konveksi dua sisi masing-masing $\Delta x/2$, dan volume pembangkitan panas seperempat ($\Delta x^2/4$). Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Peningkatan sensitivitas temperatur sudut terhadap lingkungan dibanding permukaan datar. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Node sudut $(0,0)$ memiliki dua tetangga konduksi dalam: $T_{1,0}$ dan $T_{0,1}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Neraca energi sudut eksterior ($\Delta x = \Delta y$): $T_{1,0} + T_{0,1} + 2\,\mathrm{Bi}_m\,T_\infty - 2(1+\mathrm{Bi}_m)T_{0,0} + \frac{\dot{q}\Delta x^2}{2k} = 0$.</li>
    <li>Bentuk eksplisit untuk Gauss-Seidel: $T_{0,0} = \frac{T_{1,0} + T_{0,1} + 2\,\mathrm{Bi}_m\,T_\infty + \dot{q}\Delta x^2/(2k)}{2(1+\mathrm{Bi}_m)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: node sudut luar dengan $h=250\ \mathrm{W/(m^2\cdot K)}$, $k=45\ \mathrm{W/(m\cdot K)}$, $\Delta x=0{,}01\ \mathrm{m}$ ($\mathrm{Bi}_m = 0{,}055556$), serta $T_{1,0}=120^\circ\mathrm{C}$, $T_{0,1}=110^\circ\mathrm{C}$, dan $T_\infty=25^\circ\mathrm{C}$ menghasilkan $T_{0,0} = (120 + 110 + 2\times 0{,}055556\times 25)/(2\times 1{,}055556) = 110{,}2632^\circ\mathrm{C}$ (jumlah koefisien pembilang $2+2\mathrm{Bi}_m$ tepat sama dengan penyebut).</li>
    <li>Latihan: turunkan persamaan sudut eksterior bila satu sisi adiabatik dan satu sisi lain berkonveksi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk sudut siku $90^\circ$ pada grid persegi seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Esensial dalam pemodelan sudut isolasi kotak atau saluran udara pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai volume penuh $\Delta x^2$ untuk suku sumber panas $\dot{q}$ pada sudut eksterior (seharusnya $\Delta x^2/4$ sebelum dikali $4/k$).</li>
    <li>Salah menjumlahkan koefisien konveksi pada dua muka sudut.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Node Sudut Interior (Re-entrant Corner)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan neraca energi untuk volume kontrol tiga-perempat sel pada sudut cekung dalam seperti sambungan berbentuk L.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Geometri tiga-perempat sel: dua tetangga interior penuh ($\Delta x$) dan dua tetangga tepi setengah ($\Delta x/2$). Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Konsentrasi fluks kalor di sudut tajam dalam menuntut ukuran mesh lebih halus di sekitarnya. Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Node sudut interior berbatasan dengan fluida konveksi pada dua muka setengah-panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Neraca energi sudut interior ($\Delta x = \Delta y$): $2(T_{\mathrm{int},1} + T_{\mathrm{int},2}) + (T_{\mathrm{tepi},1} + T_{\mathrm{tepi},2}) + 2\,\mathrm{Bi}_m\,T_\infty - 2(3+\mathrm{Bi}_m)T_c + \frac{3\dot{q}\Delta x^2}{2k} = 0$.</li>
    <li>Uji dominasi diagonal: $2+2+1+1+2\,\mathrm{Bi}_m = 2(3+\mathrm{Bi}_m)$ — tepat seimbang!</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memodelkan siku dalam cerobong atau dinding ruangan berbentuk L yang terpapar udara ruang bersuhu $T_\infty$ pada sisi dalam.</li>
    <li>Latihan: modifikasi persamaan sudut interior apabila salah satu dinding cekung tersebut adiabatik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk sudut dalam $270^\circ$ pada grid Kartesius terstruktur.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel persamaan batas pada desain isolasi 2-D Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap node sudut dalam memiliki bobot konduksi sama untuk keempat tetangganya.</li>
    <li>Mengabaikan singularitas fluks di sudut dalam saat mengevaluasi gradien lokal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>F. Batas Radiasi Nonlinear dan Linearisasi Iteratif</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani syarat batas radiasi Stefan-Boltzmann di permukaan luar menggunakan koefisien perpindahan kalor radiasi efektif iteratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk nonlinear batas radiasi: $-k\,\partial T/\partial n = \varepsilon\sigma(T_s^4 - T_{\mathrm{sur}}^4)$. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Linearisasi semu menggunakan $h_{\mathrm{rad}}(T_s)$ agar tetap dapat diselesaikan bersama konveksi dalam matriks linear. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\varepsilon$ emisivitas permukaan ($0 \le \varepsilon \le 1$); $\sigma = 5{,}670374\times 10^{-8}\ \mathrm{W/(m^2\cdot K^4)}$; $T_s, T_{\mathrm{sur}}$ wajib dalam $\mathrm{K}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Koefisien radiasi linearisasi: $h_{\mathrm{rad}} = \varepsilon\sigma(T_s + T_{\mathrm{sur}})(T_s^2 + T_{\mathrm{sur}}^2)$.</li>
    <li>Koefisien total gabungan: $h_{\mathrm{tot}} = h_{\mathrm{konv}} + h_{\mathrm{rad}}$, sehingga $\mathrm{Bi}_{m,\mathrm{tot}} = h_{\mathrm{tot}}\Delta x / k$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: permukaan logam teroksidasi ($\varepsilon=0{,}8$) pada $T_s=500\ \mathrm{K}$ terhadap lingkungan $T_{\mathrm{sur}}=300\ \mathrm{K}$ menghasilkan $h_{\mathrm{rad}} = 0{,}8\times 5{,}670374\times 10^{-8}\times 800\times 340000 = 12{,}34\ \mathrm{W/(m^2\cdot K)}$.</li>
    <li>Latihan: rancang skema pembaruan terluar (<em>outer loop</em>) untuk memperbarui $h_{\mathrm{rad}}$ hingga perubahan $T_s$ antar iterasi $\lt 0{,}01\ \mathrm{K}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan permukaan abu-abu difus dalam ruang tertutup besar (faktor pandang $F=1$).</p>

  <h4>Keterkaitan</h4>
  <p>Memperlihatkan teknik linearisasi sumber yang juga dibahas pada FVM Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan temperatur dalam Celsius ke dalam persamaan $T_s^4 - T_{\mathrm{sur}}^4$.</li>
    <li>Melakukan satu kali evaluasi $h_{\mathrm{rad}}$ saja menggunakan tebakan awal yang meleset jauh tanpa iterasi ulang.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 6: Sifat Aljabar Sistem Persamaan Linear Konduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menghubungkan persamaan diskret dengan sifat matriksnya (jarang, simetris, dominan diagonal) sebagai jaminan keberadaan dan kestabilan solusi numerik.</p>

  <details>
  <summary><h3>A. Sparsitas Matriks dan Efisiensi Memori</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kepadatan entri tak nol pada matriks beda hingga 2-D dan merencanakan struktur penyimpanan yang hemat memori.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada stensil lima titik, setiap baris hanya memiliki paling banyak $5$ entri tak nol dari $M$ kolom. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Format penyimpanan jarang: CSR (<em>Compressed Sparse Row</em>) atau penyimpanan pita (<em>banded storage</em>). Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sparsitas $= 1 - \frac{\mathrm{nnz}}{M^2}$ dengan $\mathrm{nnz}$ jumlah elemen tak nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Untuk grid interior $n \times n$ ($M = n^2$): $\mathrm{nnz} \le 5n^2 - 4n$.</li>
    <li>Rasio penyimpanan jarang dibanding padat: $\approx \frac{5}{n^2}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk $n=100$ ($M=10{,}000$), matriks padat membutuhkan $800\ \mathrm{MB}$ (<em>float64</em>), sedangkan format jarang 5-diagonal hanya membutuhkan kurang dari $1\ \mathrm{MB}$.</li>
    <li>Latihan: hitung jumlah elemen tak nol eksak untuk pelat $5\times 5$ (9 node interior).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas estimasi memori dasar untuk kode riset/rekayasa skala kecil–menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi alasan pemilihan metode iteratif (Bab 7) dibanding inversi matriks penuh.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung inversi eksplisit $[A]^{-1}$ untuk sistem besar alih-alih menyelesaikan $[A]\{T\}=\{b\}$.</li>
    <li>Mengabaikan batas RAM saat memperhalus mesh 2-D/3-D secara agresif.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Dominasi Diagonal dan Syarat Cukup Konvergensi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kriteria dominasi diagonal baris sebagai jaminan konvergensi metode iteratif Jacobi dan Gauss-Seidel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat dominasi diagonal lemah/kuat (<em>irreducibly diagonally dominant</em>). Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Mengapa seluruh persamaan neraca energi konduksi dengan koefisien positif otomatis memenuhi kriteria ini. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Matriks $[A]$ dominan diagonal secara kuat jika $|a_{ii}| \gt \sum_{j \ne i} |a_{ij}|$ pada setiap baris (atau $\ge$ dengan minimal satu baris $\gt$ pada matriks tak tereduksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan interior Laplace: $|{-4}| = |1|+|1|+|1|+|1| = 4$ (kesetaraan, tetapi baris dekat batas Dirichlet memiliki $\sum |a_{ij}| \lt 4$).</li>
    <li>Persamaan konveksi Robin: $|{-2(2+\mathrm{Bi}_m)}| = 4 + 2\mathrm{Bi}_m \gt 4$ (ketidaksamaan ketat!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memeriksa seluruh 9 baris matriks pelat $5\times 5$ Bab 4 dan membuktikan dominasi diagonal ketat pada baris-baris bersebelahan batas Dirichlet.</li>
    <li>Latihan: jelaskan mengapa persamaan diskret tanpa syarat batas Dirichlet kehilangan dominasi diagonal ketat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas bukti spektral penuh jari-jari spektral umum di luar matriks M-matrix.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat cukup konvergensi Gauss-Seidel dan SOR pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah tanda koefisien batas sehingga merusak dominasi diagonal matriks.</li>
    <li>Mengharapkan konvergensi iteratif mulus ketika matriks mengalami ketidakstabilan akibat suku sumber negatif besar.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Simetri, Definit Positif, dan Interpretasi Energi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterkaitan antara simetri matriks koefisien konduksi dan minimisasi prinsip fungsional energi disipasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sifat matriks SPD (<em>symmetric positive definite</em>) pada masalah Dirichlet murni grid seragam. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Implikasi praktis: nilai eigen real positif dan jaminan faktorisasi Cholesky tanpa pivoting. Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$[A] = [A]^T$ (simetris) dan $\{x\}^T [A] \{x\} \gt 0$ untuk semua $\{x\} \ne 0$ (definit positif).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Tulis ulang sistem Laplace interior dengan mengalikan $-1$: $4T_{i,j} - T_{i+1,j} - T_{i-1,j} - T_{i,j+1} - T_{i,j-1} = b_{i,j}$.</li>
    <li>Bentuk yang dikalikan $-1$ memastikan diagonal bernilai positif dan matriks bersifat SPD.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: verifikasi bahwa matriks $3\times 3$ untuk konduksi 1-D dengan 3 node interior Bab 4B bersifat simetris dan seluruh nilai eigennya positif.</li>
    <li>Latihan: periksa apakah syarat batas Neumann setengah sel merusak simetri matriks mentah sebelum penskalaan ulang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi struktural untuk panduan pemilihan solver.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung penggunaan metode konjugat gradien (pengayaan) dan faktorisasi langsung Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan faktorisasi Cholesky pada matriks tak simetris.</li>
    <li>Lupa menskalakan baris batas Neumann saat menggabungkannya dengan baris interior dalam sistem terpadu.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Bilangan Kondisi dan Kepekaan Terhadap Pembulatan</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa penghalusan grid menaikkan bilangan kondisi matriks $\kappa(A)$ dan memperlambat laju konvergensi iteratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi bilangan kondisi matriks $\kappa(A) = \|A\|\|A^{-1}\|$ dan hubungannya dengan amplifikasi galat. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Pertumbuhan $\kappa(A) \sim \mathcal{O}(1/\Delta x^2)$ untuk operator Laplace 2-D. Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\kappa(A) = \lambda_{\max}/\lambda_{\min}$ untuk matriks SPD; besarnya $\kappa$ mengukur kerentanan sistem terhadap gangguan data.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Batas galat relatif solusi: $\frac{\|\delta T\|}{\|T\|} \le \kappa(A)\frac{\|\delta b\|}{\|b\|}$.</li>
    <li>Implikasi grid: memperhalus $\Delta x$ dua kali lipat menaikkan $\kappa(A)$ sekitar $4$ kali lipat.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bilangan kondisi matriks tridiagonal 1-D $\kappa(A) = \frac{1+\cos(\pi/(N+1))}{1-\cos(\pi/(N+1))}$ meningkat tajam dari $\kappa = 13{,}93$ ($N=5$) menjadi $\kappa = 48{,}37$ ($N=10$) dan $\kappa = 178{,}06$ ($N=20$), menunjukkan pertumbuhan asimtotik kuadratik terhadap $N$.</li>
    <li>Latihan: jelaskan mengapa masalah dengan lompatan $k$ sebesar $10^4$ memiliki bilangan kondisi sangat tinggi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas prekondisioner aljabar multigrid (AMG).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan lambatnya konvergensi Gauss-Seidel pada grid halus pada Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap residu sangat kecil otomatis berarti galat solusi kecil tanpa memperhatikan bilangan kondisi matriks.</li>
    <li>Mencampuradukkan toleransi iterasi absolut dengan toleransi relatif.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Kriteria Berhenti Iterasi dan Pengukuran Residu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kriteria berhenti iterasi yang andal agar iterasi tidak berhenti prematur saat laju perubahan lambat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbedaan antara kriteria perubahan langkah $\|T^{(k+1)} - T^{(k)}\|$ dan kriteria residu sejati $\|b - AT^{(k)}\|$. Sumber: Patankar (1980), Bab 7.</li>
    <li>Bahaya berhenti palsu pada konvergensi lambat ketika perubahan per iterasi kecil tetapi galat kumulatif masih besar. Sumber: Patankar (1980), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor residu $\{r^{(k)}\} = \{b\} - [A]\{T^{(k)}\}$; norma residu relatif $\|r^{(k)}\|_2 / \|b\|_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kriteria berhenti disarankan (norma perubahan): $\max_{i,j} |T_{i,j}^{(k+1)} - T_{i,j}^{(k)}| \lt \varepsilon_T$ (mis. $10^{-6}\ \mathrm{K}$).</li>
    <li>Kriteria konfirmasi residu relatif: $\frac{\|b - AT^{(k)}\|_2}{\|b\|_2} \lt 10^{-8}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada kasus pelat $5\times 5$ Bab 4C, Gauss-Seidel dengan toleransi $10^{-8}\ \mathrm{K}$ konvergen tepat dalam $33$ iterasi.</li>
    <li>Latihan: jalankan eksperimen perbandingan jumlah iterasi pada toleransi $10^{-2}$ versus $10^{-8}$ dan catat pergeseran nilai node tengah.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas estimasi galat a-posteriori berbasis dualitas.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada seluruh algoritma iteratif Bab 7 dan uji verifikasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Berhenti iterasi hanya karena nilai perubahan antar iterasi $\lt 0{,}1\ ^\circ\mathrm{C}$ pada grid besar.</li>
    <li>Tidak mencetak atau memantau riwayat norma residu terhadap nomor iterasi.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 7: Metode Penyelesaian Sistem Linear: Langsung dan Iteratif</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan algoritma praktis untuk menyelesaikan sistem persamaan linear konduksi: eliminasi tridiagonal TDMA, Jacobi, Gauss-Seidel, serta percepatan over-relaxation (SOR).</p>

  <details>
  <summary><h3>A. Algoritma Thomas (TDMA) untuk Sistem Tridiagonal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan algoritma Thomas berbiaya $\mathcal{O}(N)$ untuk menyelesaikan konduksi 1-D dan metode sapuan garis (<em>line-by-line</em>) 2-D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur tridiagonal sistem 1-D: diagonal utama $b_i$, subdiagonal $a_i$, superdiagonal $c_i$. Sumber: Patankar (1980), Bab 4.</li>
    <li>Dua fase algoritma: eliminasi maju dan substitusi mundur tanpa perlu menyimpan matriks $N\times N$. Sumber: Özişik et al. (2017), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$a_i T_{i-1} + b_i T_i + c_i T_{i+1} = d_i$ untuk $i=1,\dots,n$ dengan $a_1=0$ dan $c_n=0$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Eliminasi maju: $m_i = a_i / b'_{i-1}$, $b'_i = b_i - m_i c_{i-1}$, $d'_i = d_i - m_i d'_{i-1}$.</li>
    <li>Substitusi mundur: $T_n = d'_n/b'_n$, $T_i = (d'_i - c_i T_{i+1})/b'_i$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menyelesaikan sistem 3 node interior Bab 4B dengan TDMA menghasilkan persis $T=[146{,}8750,\ 162{,}5000,\ 146{,}8750]^\circ\mathrm{C}$ dalam satu sapuan.</li>
    <li>Latihan: hitung kompleksitas operasi TDMA versus eliminasi Gauss penuh untuk $N=1000$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku langsung untuk matriks tridiagonal; membutuhkan pengulangan garis untuk 2-D.</p>

  <h4>Keterkaitan</h4>
  <p>Merupakan penyelesai utama bagi skema implisit penuh (BTCS) dan Crank-Nicolson pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa mengecek stabilitas diagonal ($|b_i| \ge |a_i|+|c_i|$) sehingga berpotensi terjadi pembagian nol.</li>
    <li>Tertukar indeks batas awal/akhir antara subdiagonal dan superdiagonal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Metode Iteratif Jacobi dan Gauss-Seidel</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengimplementasikan pembaruan node titik-demi-titik pada grid 2-D dan membandingkan kecepatan konvergensi Jacobi terhadap Gauss-Seidel.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jacobi menyimpan seluruh nilai iterasi lama $T^{(k)}$; Gauss-Seidel langsung memakai nilai terbaru $T^{(k+1)}$ begitu tersedia. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Penghematan memori dan percepatan dua kali lipat pada Gauss-Seidel dibanding Jacobi. Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Superskip $(k)$ menyatakan nomor iterasi; pembaruan menyapu baris $j$ dan kolom $i$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jacobi 2-D Laplace: $T_{i,j}^{(k+1)} = \frac{1}{4}(T_{i+1,j}^{(k)} + T_{i-1,j}^{(k)} + T_{i,j+1}^{(k)} + T_{i,j-1}^{(k)})$.</li>
    <li>Gauss-Seidel 2-D Laplace: $T_{i,j}^{(k+1)} = \frac{1}{4}(T_{i+1,j}^{(k)} + T_{i-1,j}^{(k+1)} + T_{i,j+1}^{(k)} + T_{i,j-1}^{(k+1)})$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada pelat $5\times 5$ Bab 4C, Gauss-Seidel konvergen dalam $33$ iterasi (toleransi $10^{-8}\ \mathrm{K}$), kira-kira separuh dari jumlah iterasi Jacobi.</li>
    <li>Latihan: amati pengaruh tebakan awal ($T^{(0)}=20^\circ\mathrm{C}$ vs $T^{(0)}=100^\circ\mathrm{C}$) terhadap jumlah iterasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas urutan sapuan leksikografis dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung ditingkatkan dengan parameter relaksasi pada Subbab C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menimpa larik lama secara tidak sengaja saat ingin mengimplementasikan metode Jacobi murni.</li>
    <li>Mencampur nilai batas yang seharusnya tetap ke dalam loop pembaruan interior.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Successive Over-Relaxation (SOR) dan Faktor Relaksasi Optimal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mempercepat konvergensi Gauss-Seidel secara signifikan dengan menambahkan bobot relaksasi $\omega \in (1, 2)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus kombinasi linear antara nilai lama dan prediksi Gauss-Seidel. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Peran $\omega$: $\omega \lt 1$ untuk under-relaxation (stabilisasi masalah nonlinear); $\omega = 1$ kembali ke Gauss-Seidel; $1 \lt \omega \lt 2$ untuk over-relaxation. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\omega$ adalah faktor relaksasi; $\omega_{\mathrm{opt}}$ meminimalkan jari-jari spektral iterasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pembaruan SOR: $T_{i,j}^{(k+1)} = (1 - \omega)T_{i,j}^{(k)} + \omega\,T_{i,j}^{\mathrm{GS}}$.</li>
    <li>Estimasi $\omega_{\mathrm{opt}}$ untuk Laplace pada persegi $N\times N$ (Dirichlet penuh): $\omega_{\mathrm{opt}} = \frac{2}{1 + \sin(\pi / N)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk grid interior $N=20$, $\omega_{\mathrm{opt}} \approx 1{,}73$ memangkas jumlah iterasi secara dramatis dibanding $\omega=1{,}0$.</li>
    <li>Latihan: uji sensitivitas jumlah iterasi terhadap $\omega = 1{,}0,\ 1{,}3,\ 1{,}6,\ 1{,}9,\ 2{,}0$ dan amati divergensi saat $\omega \ge 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus tertutup $\omega_{\mathrm{opt}}$ eksak hanya untuk geometri persegi dengan batas Dirichlet seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemecahan grid 2-D halus untuk studi independensi mesh Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan $\omega \ge 2$ yang pasti menyebabkan divergensi numerik.</li>
    <li>Memakai over-relaxation agresif ($\omega \approx 1{,}9$) pada masalah batas radiasi sangat nonlinear (seharusnya under-relaxation).</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Metode Sapuan Garis (Line-by-Line TDMA / ADI Tunak)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan kecepatan TDMA pada satu arah dengan iterasi garis pada arah tegak lurus untuk mempercepat transmisi informasi batas 2-D.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Menganggap node tetangga arah vertikal sementara diketahui dan menyelesaikan satu baris penuh secara simultan dengan TDMA. Sumber: Patankar (1980), Bab 4.</li>
    <li>Pembaruan bergantian baris (horizontal) dan kolom (vertikal) menyebarkan pengaruh batas ke seluruh domain jauh lebih cepat daripada titik-demi-titik. Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu sapuan terdiri atas penyelesaian $N_y^{\mathrm{int}}$ sistem tridiagonal berukuran $N_x^{\mathrm{int}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan garis ke-$j$: $T_{i-1,j}^{(k+1)} - 4T_{i,j}^{(k+1)} + T_{i+1,j}^{(k+1)} = -(T_{i,j-1}^{(k+1)} + T_{i,j+1}^{(k)})$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menjelaskan mengapa metode sapuan garis jauh lebih tangguh pada domain persegi panjang ramping berasio aspek tinggi (mis. pelat sirip panjang).</li>
    <li>Latihan: bandingkan jumlah iterasi Gauss-Seidel titik dengan sapuan garis pada pelat $40\times 10$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode multigrid geometris maupun Krylov (GMRES/BiCGSTAB).</p>

  <h4>Keterkaitan</h4>
  <p>Beririsan erat dengan metode ADI transien pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyapu hanya sepanjang sumbu panjang dan mengabaikan arah pendek yang berkopling kuat.</li>
    <li>Lupa memperbarui batas akhir baris ketika memasukkan suku ruas kanan TDMA.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Kriteria Pemilihan Solver Berdasarkan Ukuran Masalah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun pedoman keputusan rekayasa dalam memilih eliminasi langsung, TDMA, atau metode iteratif berdasarkan jumlah node dan struktur matriks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Masalah 1-D tunak/transien: selalu gunakan TDMA ($\mathcal{O}(N)$). Sumber: Patankar (1980), Bab 4.</li>
    <li>Masalah 2-D kecil ($M \le 2000$): solver langsung sparse (LU) sangat cepat dan bebas isu konvergensi iterasi. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Masalah 2-D besar atau nonlinear: gunakan Gauss-Seidel/SOR/sapuan garis dengan under-relaxation pada koefisien nonlinear. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$M$ adalah total jumlah variabel tak diketahui; biaya LU pita sekitar $\mathcal{O}(M b_w^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Skala perbandingan operasi: Gauss penuh $\mathcal{O}(M^3)$, LU pita $\mathcal{O}(M b_w^2)$, TDMA $\mathcal{O}(M)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan waktu penyelesaian antara `numpy.linalg.solve` (padat) dan SOR untuk pelat $100\times 100$ ($M=10{,}000$).</li>
    <li>Latihan: pilih solver paling rasional untuk masalah isolasi pipa 2-D dengan 500 node dan satu batas radiasi nonlinear.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada komputasi CPU desktop/skrip Python rekayasa pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bekal praktis sebelum memasuki formulasi FVM (Bab 9) dan transien (Bab 10–13).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan solver langsung padat untuk masalah 3-D berukuran puluhan ribu node.</li>
    <li>Lupa bahwa masalah nonlinear tetap membutuhkan iterasi luar meskipun solver linear dalamnya bersifat langsung.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 8: Bentuk Diskret Silindris dan Polar untuk Pipa serta Poros</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperluas metode beda hingga ke koordinat silindris 1-D radial ($r$) dan 2-D ($r,z$) untuk menganalisis pipa berisolasi, dinding silinder tebal, dan poros berpendingin.</p>

  <details>
  <summary><h3>A. Persamaan Konduksi Radial Silindris 1-D</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan beda hingga untuk konduksi radial tunak dalam dinding pipa dan memeriksa penanganan faktor geometri $1/r$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk diferensial silindris 1-D: $\frac{1}{r}\frac{d}{dr}\left(k r \frac{dT}{dr}\right) + \dot{q} = 0$. Sumber: Bergman et al. (2018), Bab 3.</li>
    <li>Konservasi luas permukaan melingkar: luas aliran kalor meningkat sebanding dengan jari-jari $r$. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$r_i$ jari-jari node ke-$i$ ($\mathrm{m}$); $r_{i+1/2} = r_i + \Delta r/2$; $r_{i-1/2} = r_i - \Delta r/2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk konservatif node interior ($k$ konstan): $\frac{1}{r_i \Delta r}\left[r_{i+1/2}\frac{T_{i+1}-T_i}{\Delta r} - r_{i-1/2}\frac{T_i-T_{i-1}}{\Delta r}\right] + \frac{\dot{q}}{k} = 0$.</li>
    <li>Solusi analitik batas Dirichlet ($r_1, r_2$, $\dot{q}=0$): $T(r) = T_1 + (T_2 - T_1)\frac{\ln(r/r_1)}{\ln(r_2/r_1)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pipa silindris ($r_1=0{,}05\ \mathrm{m}$, $r_2=0{,}10\ \mathrm{m}$, $\Delta r=0{,}0125\ \mathrm{m}$, $T(r_1)=150^\circ\mathrm{C}$, $T(r_2)=30^\circ\mathrm{C}$) menghasilkan node interior numerik $T(0{,}0625)=111{,}4209^\circ\mathrm{C}$, $T(0{,}0750)=79{,}8561^\circ\mathrm{C}$, dan $T(0{,}0875)=53{,}1475^\circ\mathrm{C}$ (analitik logaritmik: $111{,}3686$, $79{,}8045$, dan $53{,}1174^\circ\mathrm{C}$; galat maksimum $0{,}0522^\circ\mathrm{C}$).</li>
    <li>Latihan: bandingkan hasil skema konservatif di atas terhadap bentuk non-konservatif $\frac{d^2T}{dr^2} + \frac{1}{r}\frac{dT}{dr} = 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk domain simetri sumbu penuh tanpa variasi sudut $\theta$ maupun aksial $z$.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung ke prinsip konservasi FVM pada Bab 9 dan isolasi pipa industri pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menggunakan rumus Kartesius linear pada silinder berdinding tebal ($r_2/r_1 \gt 1{,}2$).</li>
    <li>Salah menulis suku $r$ di luar dan di dalam turunan sehingga tidak mengonservasi laju kalor total.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penanganan Node Pusat Sumbu ($r = 0$) pada Silinder Pejal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari pembagian dengan nol di sumbu tengah ($r=0$) dengan menggunakan aturan L'Hôpital dan neraca energi sel silinder kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Singularitas semu $1/r \to \infty$ di pusat silinder pejal atau poros. Sumber: Özişik et al. (2017), Bab 4.</li>
    <li>Kondisi simetri radial $\left.\frac{\partial T}{\partial r}\right|_{r=0} = 0$ memastikan gradien hilang dan temperatur berhingga. Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sel pusat berbentuk silinder pejal berjari-jari $\Delta r/2$ dengan luas keliling $2\pi(\Delta r/2)L$ dan volume $\pi(\Delta r/2)^2 L$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk L'Hôpital (1-D radial): $\lim_{r\to 0}\frac{1}{r}\frac{d}{dr}\left(r\frac{dT}{dr}\right) = 2\frac{d^2T}{dr^2}$.</li>
    <li>Persamaan node pusat $i=0$ (dengan pembangkitan panas $\dot{q}$): $4(T_1 - T_0) + \frac{\dot{q}\,\Delta r^2}{k} = 0 \Rightarrow T_0 = T_1 + \frac{\dot{q}\,\Delta r^2}{4k}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memverifikasi persamaan node pusat terhadap solusi analitik silinder pejal $T(r) = T_s + \frac{\dot{q}R^2}{4k}(1 - r^2/R^2)$: untuk $r=\Delta r$, tepat $T_0 - T_1 = \frac{\dot{q}\Delta r^2}{4k}$!</li>
    <li>Latihan: turunkan persamaan serupa untuk bola pejal di $r=0$ (faktor $6$ menggantikan $4$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila sumbu $r=0$ merupakan bagian dari domain pejal (bukan pipa berongga).</p>

  <h4>Keterkaitan</h4>
  <p>Penting untuk pemodelan batang bahan bakar silindris dan poros panas.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan $r_0 = 0$ ke rumus node interior sehingga program gagal akibat <em>ZeroDivisionError</em>.</li>
    <li>Menggunakan faktor $2$ Kartesius alih-alih faktor $4$ silindris di pusat $r=0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Konduksi Aksisimetris 2-D ($r, z$)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun molekul lima titik untuk silinder berhingga atau sirip melingkar dengan variasi temperatur arah radial dan aksial.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk diferensial aksisimetris: $\frac{1}{r}\frac{\partial}{\partial r}\left(r\frac{\partial T}{\partial r}\right) + \frac{\partial^2 T}{\partial z^2} + \frac{\dot{q}}{k} = 0$. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Asimetri bobot tetangga dalam arah radial ($r_+$ lebih besar dari $r_-$) dan simetri dalam arah aksial ($z$). Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Node $(i,j)$ berada pada koordinat $(r_i, z_j)$ dengan langkah $\Delta r$ dan $\Delta z$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan interior ($r_i \gt 0$, $\Delta r = \Delta z$): $\left(1 + \frac{\Delta r}{2r_i}\right)T_{i+1,j} + \left(1 - \frac{\Delta r}{2r_i}\right)T_{i-1,j} + T_{i,j+1} + T_{i,j-1} - 4T_{i,j} + \frac{\dot{q}\Delta r^2}{k} = 0$.</li>
    <li>Di sumbu tengah ($r_0 = 0$): $4T_{1,j} + T_{0,j+1} + T_{0,j-1} - 6T_{0,j} + \frac{\dot{q}\Delta r^2}{k} = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menguji reduksi persamaan interior saat $r_i \to \infty$ ($\Delta r / (2r_i) \to 0$) kembali tepat menjadi molekul lima titik Kartesius.</li>
    <li>Latihan: susun persamaan node permukaan luar ($r=R$) yang terpapar konveksi $h$ ke udara sekitar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk geometri aksisimetris penuh tanpa ketergantungan sudut $\theta$.</p>

  <h4>Keterkaitan</h4>
  <p>Membantu pemodelan botol/tangki silindris berinsulasi dan flens sambungan pipa.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melupakan bobot tak sama $(1 \pm \Delta r/(2r_i))$ pada tetangga radial luar dan dalam.</li>
    <li>Salah menulis faktor $4$ menjadi $2$ pada suku radial di sumbu tengah $r=0$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Jari-Jari Kritis Isolasi pada Pipa Silindris</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dan memverifikasi secara numerik bahwa penambahan isolasi pada pipa kecil di bawah $r_{\mathrm{cr}}$ justru meningkatkan kehilangan panas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompetisi fisik antara kenaikan hambatan konduksi dinding dan kenaikan luas permukaan konveksi luar. Sumber: Bergman et al. (2018), Bab 3.</li>
    <li>Rumus jari-jari kritis silinder: $r_{\mathrm{cr}} = k_{\mathrm{ins}} / h$. Sumber: Bergman et al. (2018), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$r_{\mathrm{cr}}$ adalah jari-jari luar optimal maksimum laju panas ($\mathrm{m}$); $k_{\mathrm{ins}}$ konduktivitas isolasi ($\mathrm{W/(m\cdot K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laju panas per satuan panjang: $Q' = \frac{2\pi(T_i - T_\infty)}{\frac{\ln(r_o/r_i)}{k_{\mathrm{ins}}} + \frac{1}{h r_o}}$.</li>
    <li>Kondisi ekstrem: $\frac{dQ'}{dr_o} = 0 \iff r_o = r_{\mathrm{cr}} = \frac{k_{\mathrm{ins}}}{h}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: isolasi $k_{\mathrm{ins}}=0{,}04\ \mathrm{W/(m\cdot K)}$ dengan konveksi bebas $h=8\ \mathrm{W/(m^2\cdot K)}$ menghasilkan $r_{\mathrm{cr}} = 0{,}005\ \mathrm{m}$ ($5\ \mathrm{mm}$), sehingga pipa berjari-jari $r_i \ge 10\ \mathrm{mm}$ selalu diuntungkan oleh isolasi.</li>
    <li>Latihan: simulasikan kurva $Q'(r_o)$ untuk kabel listrik berdiameter $2\ \mathrm{mm}$ dengan isolasi karet $k=0{,}15\ \mathrm{W/(m\cdot K)}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan koefisien konveksi luar $h$ konstan (efek radiasi diabaikan atau digabung dalam $h_{\mathrm{tot}}$).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar verifikasi simulasi isolasi pipa pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap isolasi selalu menurunkan rugi panas tanpa mengecek $r_i$ terhadap $r_{\mathrm{cr}}$ pada kabel/tabung sangat kecil.</li>
    <li>Melupakan perbedaan jari-jari kritis silinder ($k/h$) dibanding bola ($2k/h$).</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Validasi Laju Kalor Total terhadap Solusi Logaritmik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa konservasi energi radial dengan memastikan laju kalor $Q'$ yang dihitung dari setiap lapisan konsentris bernilai konstan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kondisi tunak tanpa pembangkitan panas, $Q' = -k(2\pi r)\frac{dT}{dr}$ bersifat invarian terhadap jari-jari $r$. Sumber: Çengel &amp; Ghajar (2020), Bab 3.</li>
    <li>Uji akurasi: membandingkan $Q'_{\mathrm{num}}$ dari gradien beda hingga terhadap $Q'_{\mathrm{analitik}}$ untuk berbagai jumlah node $N$. Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat relatif laju kalor: $\varepsilon_Q = \frac{|Q'_{\mathrm{num}} - Q'_{\mathrm{an}}|}{Q'_{\mathrm{an}}} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Laju kalor segmen: $Q'_{i+1/2} = -2\pi k r_{i+1/2} \frac{T_{i+1} - T_i}{\Delta r}$.</li>
    <li>Target rekayasa: selisih $Q'_{i+1/2}$ antar semua segmen $\lt 0{,}1\%$ setelah solusi konvergen.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menghitung $Q'_{i+1/2}$ untuk pipa 5 node radial dan membuktikan formulasi konservatif menghasilkan laju kalor identik pada setiap jari-jari antara.</li>
    <li>Latihan: amati penyimpangan $Q'$ antar segmen bila memakai formulasi non-konservatif kasar.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk konduksi radial tunak 1-D tanpa pembangkitan kalor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani metode beda hingga klasik menuju metode volume hingga (FVM) pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengevaluasi fluks radial tanpa mengalikan faktor keliling $2\pi r$.</li>
    <li>Hanya membandingkan temperatur di satu titik tanpa memeriksa laju perpindahan kalor total.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 9: Pengantar Metode Volume Hingga (FVM) untuk Konduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan pendekatan volume kontrol Patankar yang menjamin kekekalan energi lokal dan global pada domain konduksi homogen maupun komposit.</p>

  <details>
  <summary><h3>A. Filosofi Volume Kontrol dan Hukum Konservasi Integral</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan perumusan integral FVM dari perumusan diferensial FDM dan menjelaskan mengapa FVM menjamin konservasi energi eksak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain dibagi menjadi volume kontrol (CV) tak tumpang tindih di sekitar setiap titik node $P$. Sumber: Patankar (1980), Bab 3.</li>
    <li>Integrasi PDP langsung melintasi setiap CV memastikan fluks yang meninggalkan muka timur CV $P$ tepat sama dengan fluks yang memasuki muka barat CV $E$. Sumber: Patankar (1980), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$P$ node pusat CV; $E, W, N, S$ tetangga; $e, w, n, s$ muka antarmuka antar CV; $\Delta V$ volume CV.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Integrasi 1-D tunak: $\int_w^e \frac{d}{dx}\left(k\frac{dT}{dx}\right)dx + \int_w^e \dot{q}\,dx = 0 \iff \left(k\frac{dT}{dx}\right)_e - \left(k\frac{dT}{dx}\right)_w + \bar{q}\,\Delta x = 0$.</li>
    <li>Bentuk umum aljabar Patankar: $a_P T_P = a_E T_E + a_W T_W + b$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membuktikan bahwa penjumlahan seluruh persamaan diskret CV dalam 1-D menyebabkan semua fluks internal saling meniadakan secara teleskopik sehingga hanya tersisa fluks batas dan total sumber.</li>
    <li>Latihan: gambarkan tata letak node $P, E, W$ beserta muka batas $w, e$ untuk grid tak seragam.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada difusi murni (konduksi); suku adveksi/aliran fluida tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan konsep neraca energi yang digunakan pada Bab 3, Bab 5, dan Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap nilai $\dot{q}$ tidak perlu dikalikan volume CV saat merumuskan suku sumber $b$.</li>
    <li>Menghitung konduktivitas muka $k_e$ dengan rata-rata aritmetika alih-alih harmonik.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Koefisien Tetangga, Positivitas, dan Aturan Dasar Patankar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan empat aturan dasar Patankar untuk menjamin bahwa persamaan diskret FVM selalu berperilaku masuk akal secara fisis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan 1: konsistensi fluks pada muka bersama ($q''_{e,P} = q''_{w,E}$). Sumber: Patankar (1980), Bab 3.</li>
    <li>Aturan 2: seluruh koefisien tetangga $a_{\mathrm{nb}}$ dan $a_P$ wajib positif ($a_P \ge \sum a_{\mathrm{nb}}$). Sumber: Patankar (1980), Bab 3.</li>
    <li>Aturan 3 &amp; 4: linearisasi suku sumber dengan kemiringan negatif ($S_P \le 0$) dan jumlah koefisien bernilai nol untuk solusi konstan. Sumber: Patankar (1980), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$a_E = k_e A_e / \delta x_e$, $a_W = k_w A_w / \delta x_w$; sumber terlinearisasi $S = S_C + S_P T_P$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan 1-D konduksi murni: $a_P T_P = a_E T_E + a_W T_W + b$, dengan $a_P = a_E + a_W - S_P \Delta V$ dan $b = S_C \Delta V$.</li>
    <li>Uji solusi seragam: jika $S=0$ dan semua tetangga sama dengan $T_0$, maka $T_P = T_0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menghitung koefisien $a_E, a_W, a_P, b$ untuk CV pada dinding datar $k=20\ \mathrm{W/(m\cdot K)}$, $\Delta x = 0{,}025\ \mathrm{m}$, $A=1\ \mathrm{m^2}$, dan $\dot{q}=10^6\ \mathrm{W/m^3}$: $a_E=a_W=800\ \mathrm{W/K}$, $a_P=1600\ \mathrm{W/K}$, $b=25{,}000\ \mathrm{W}$.</li>
    <li>Latihan: periksa apakah kemiringan sumber negatif $S_P \lt 0$ pada pendinginan sirip memperkuat dominasi diagonal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada konduksi tunak dengan suku sumber linearisasi dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Landasan bagi pemahaman cara kerja perangkat lunak perpindahan kalor industri.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan linearisasi sumber $S_P \gt 0$ yang menghasilkan koefisien $a_P$ negatif atau tak fisis.</li>
    <li>Lupa bahwa koefisien $a_E, a_W$ bersatuan konduktansi termal ($\mathrm{W/K}$).</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Konduksi 2-D dalam Formulasi Volume Hingga</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun persamaan lima-koefisien FVM untuk domain 2-D Kartesius termasuk perlakuan ketebalan dan jarak antar node tak seragam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Integrasi PDP konduksi 2-D pada CV persegi panjang berukuran $\Delta x \times \Delta y$ (kedalaman satuan $1\ \mathrm{m}$). Sumber: Patankar (1980), Bab 4.</li>
    <li>Fleksibilitas menangani geometri berlapis dengan konduktivitas berbeda pada setiap sel. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$a_E, a_W, a_N, a_S$ masing-masing adalah konduktansi ke empat CV tetangga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan 2-D FVM: $a_P T_P = a_E T_E + a_W T_W + a_N T_N + a_S T_S + b$.</li>
    <li>Koefisien: $a_E = \frac{k_e \Delta y}{\delta x_e}$, $a_W = \frac{k_w \Delta y}{\delta x_w}$, $a_N = \frac{k_n \Delta x}{\delta y_n}$, $a_S = \frac{k_s \Delta x}{\delta y_s}$, $a_P = a_E + a_W + a_N + a_S - S_P \Delta x\Delta y$, $b = S_C \Delta x\Delta y$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: saat $\Delta x = \Delta y$ dan $k$ seragam, FVM 2-D identik dengan stensil lima titik FDM Bab 4C. Untuk antarmuka baja ($k_1=45\ \mathrm{W/(m\cdot K)}$) dan wol mineral ($k_2=0{,}04\ \mathrm{W/(m\cdot K)}$) berjarak $\Delta x=0{,}02\ \mathrm{m}$, konduktivitas harmonik $k_e=0{,}079929\ \mathrm{W/(m\cdot K)}$ memberi koefisien $a_E = k_e/\Delta x = 3{,}9964\ \mathrm{W/(m^2\cdot K)}$.</li>
    <li>Latihan: hitung nilai $a_E$ bila CV $P$ adalah baja dan CV $E$ adalah wol mineral dengan $\Delta x = \Delta y = 0{,}02\ \mathrm{m}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas CV terstruktur orthogonal Kartesius.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menganalisis dinding komposit dan isolasi sudut Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Tertukar penggunaan panjang muka ($\Delta y$ untuk muka timur/barat, $\Delta x$ untuk muka utara/selatan).</li>
    <li>Menghilangkan faktor jarak antar pusat node $\delta x_e$ yang berbeda dari lebar sel $\Delta x$ pada grid tak seragam.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Linearisasi Suku Sumber Nonlinear $S(T)$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan linearisasi garis singgung (Newton-like) terhadap suku sumber yang bergantung temperatur tanpa melanggar stabilitas iteratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Contoh sumber nonlinear: radiasi ke lingkungan $S = -h_{\mathrm{rad}}(T_P^4 - T_{\mathrm{sur}}^4)$ atau reaksi eksotermik. Sumber: Patankar (1980), Bab 4.</li>
    <li>Syarat $S_P \le 0$ mencegah osilasi divergen saat iterasi pembaruan temperatur. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$S^* = S(T_P^*)$ nilai pada iterasi sebelumnya; $(dS/dT)^*$ turunan lokal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Linearisasi deret Taylor orde satu: $S \approx S^* + \left(\frac{dS}{dT}\right)^*(T_P - T_P^*) = S_C + S_P T_P$.</li>
    <li>Identifikasi koefisien: $S_P = \min\!\left(0,\, (dS/dT)^*\right)$ dan $S_C = S^* - S_P T_P^*$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: pada disipasi radiasi $S(T) = -C(T^4 - T_\infty^4)$, turunan $dS/dT = -4CT^3 \lt 0$ otomatis memenuhi syarat $S_P \lt 0$ Patankar.</li>
    <li>Latihan: linearisasi suku rugi konveksi sirip 1-D $S = -\frac{hP}{A_c}(T_P - T_\infty)$ dan pastikan $S_P = -hP/A_c \lt 0$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan reaksi kimia pembakaran terkopel.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik linearisasi radiasi yang dibahas pada Bab 5F.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memasukkan kemiringan positif $S_P \gt 0$ ke dalam diagonal $a_P$ hingga $a_P$ berubah tanda menjadi negatif.</li>
    <li>Lupa memperbarui $S_C$ dan $S_P$ di setiap iterasi luar.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Ringkasan Perbandingan Implementasi FDM vs FVM pada Kasus Komposit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum situasi kapan FVM lebih diunggulkan dibanding FDM dalam penyusunan skrip simulasi konduksi panas mandiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesetaraan pada grid seragam homogen isotropik ($k$ konstan). Sumber: Patankar (1980), Bab 3.</li>
    <li>Keunggulan FVM pada antarmuka lompatan konduktivitas tinggi dan jaminan konservasi fluks total bahkan pada grid kasar. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Neraca residu global $\epsilon_E = \frac{|Q_{\mathrm{masuk}} + Q_{\mathrm{gen}} - Q_{\mathrm{keluar}}|}{\max(|Q_{\mathrm{masuk}}|, |Q_{\mathrm{gen}}|, |Q_{\mathrm{keluar}}|)}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Target neraca energi FVM pada konvergensi penuh: $\epsilon_E \le 10^{-8}$ (dalam presisi <em>float64</em>).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dinding berlapis baja–isolasi–beton menunjukkan FVM tetap memenuhi konservasi fluks antar lapisan secara eksak sejak iterasi konvergen pertama.</li>
    <li>Latihan: buat daftar periksa keputusan pemilihan metode FDM vs FVM untuk proyek konduksi 2-D multi-material.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi FVM untuk persamaan Navier-Stokes/SIMPLE.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok konduksi tunak (Bab 4–9) sebelum memasuki konduksi transien (Bab 10–13).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap FDM dan FVM selalu memberi hasil berbeda pada pelat homogen sederhana.</li>
    <li>Mengabaikan uji konservasi energi global pada program buatan sendiri.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 10: Konduksi Transien 1-D: Skema Eksplisit (FTCS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perumusan maju-waktu pusat-ruang (FTCS) yang sederhana untuk konduksi tak tunak, menurunkan batas bilangan Fourier untuk mencegah ketidakstabilan, serta menangani batas konveksi eksplisit.</p>

  <details>
  <summary><h3>A. Formulasi Maju-Waktu Pusat-Ruang (FTCS) Node Interior</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan rumus eksplisit $T_i^{p+1}$ dari turunan waktu maju dan turunan ruang beda pusat serta menafsirkan bilangan Fourier diskret.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskretisasi waktu orde satu maju $\mathcal{O}(\Delta t)$ dan ruang orde dua pusat $\mathcal{O}(\Delta x^2)$. Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Keunggulan utama: setiap temperatur baru $T_i^{p+1}$ dihitung langsung dari nilai waktu sebelumnya tanpa menyelesaikan matriks. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Peran bilangan Fourier mesh $\mathrm{Fo} = \alpha\Delta t / \Delta x^2$. Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$p$ adalah indeks waktu ($t^p = p\,\Delta t$); $\mathrm{Fo} = \frac{\alpha\Delta t}{\Delta x^2}$ adalah bilangan Fourier diskret tak berdimensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan FTCS 1-D interior: $\frac{T_i^{p+1} - T_i^p}{\Delta t} = \alpha \frac{T_{i+1}^p - 2T_i^p + T_{i-1}^p}{\Delta x^2} + \frac{\dot{q}}{\rho c_p}$.</li>
    <li>Bentuk eksplisit siap hitung: $T_i^{p+1} = \mathrm{Fo}(T_{i+1}^p + T_{i-1}^p) + (1 - 2\mathrm{Fo})T_i^p + \frac{\dot{q}\Delta t}{\rho c_p}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: bila $\mathrm{Fo} = 0{,}20$ dan $\dot{q}=0$ pada kondisi awal $T^0 = [100, 20, 20, 20, 20]^\circ\mathrm{C}$, satu langkah FTCS menghasilkan $T_1^1 = 0{,}20(100+20) + 0{,}60(20) = 36{,}00^\circ\mathrm{C}$ (terikat ketat dalam rentang batas $20\text{--}100^\circ\mathrm{C}$).</li>
    <li>Latihan: hitung langkah pertama pada pelat baja seragam $20^\circ\mathrm{C}$ yang sisi kirinya tiba-tiba dinaikkan ke $120^\circ\mathrm{C}$ dengan $\mathrm{Fo}=0{,}2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk masalah difusi 1-D homogen dengan langkah waktu seragam $\Delta t$.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan syarat batas kestabilan pada Subbab B dan perbandingan dengan skema implisit Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira koefisien $(1 - 2\mathrm{Fo})$ boleh bernilai negatif tanpa memicu osilasi tak fisis.</li>
    <li>Lupa memperbarui seluruh larik baru $T^{p+1}$ terpisah dari larik lama $T^p$ dalam satu langkah waktu.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Syarat Kestabilan Termodinamika (Positivitas Koefisien)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan batas atas langkah waktu $\Delta t_{\max}$ untuk konduksi transien eksplisit 1-D dan 2-D berdasarkan syarat koefisien positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip hukum kedua termodinamika: koefisien $T_i^p$ tidak boleh negatif agar temperatur node tidak berosilasi melampaui suhu tetangganya. Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Batas keras 1-D interior: $\mathrm{Fo} \le \frac{1}{2}$. Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Batas keras 2-D interior ($\Delta x = \Delta y$): $\mathrm{Fo} \le \frac{1}{4}$. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta t_{\max}$ adalah langkah waktu terbesar yang masih menjaga stabilitas skema eksplisit ($\mathrm{s}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Syarat 1-D: $1 - 2\mathrm{Fo} \ge 0 \iff \mathrm{Fo} \le 0{,}5 \iff \Delta t \le \frac{\Delta x^2}{2\alpha}$.</li>
    <li>Syarat 2-D: $1 - 4\mathrm{Fo} \ge 0 \iff \mathrm{Fo} \le 0{,}25 \iff \Delta t \le \frac{\Delta x^2}{4\alpha}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: dinding baja karbon ($k=45\ \mathrm{W/(m\cdot K)}$, $\rho=7850\ \mathrm{kg/m^3}$, $c_p=460\ \mathrm{J/(kg\cdot K)}$, $\alpha = 1{,}246192\times 10^{-5}\ \mathrm{m^2/s}$) dengan $\Delta x = 0{,}01\ \mathrm{m}$ memiliki $\Delta t_{\max,1\mathrm{D}} = 4{,}0122\ \mathrm{s}$ dan $\Delta t_{\max,2\mathrm{D}} = 2{,}0061\ \mathrm{s}$.</li>
    <li>Latihan: hitung $\Delta t_{\max,1\mathrm{D}}$ jika mesh diperhalus menjadi $\Delta x = 0{,}005\ \mathrm{m}$ (turun menjadi seperempatnya!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Syarat batas konveksi/sudut memperketat batas $\mathrm{Fo}_{\max}$ lebih jauh sebagaimana dibahas pada Subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Dibuktikan secara formal melalui analisis stabilitas von Neumann pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan penalti kuadratik $\Delta x^2$: memperhalus grid $10\times$ memaksa langkah waktu diperkecil $100\times$!</li>
    <li>Memakai batas $\mathrm{Fo} \le 0{,}5$ pada persoalan 2-D yang seharusnya $\mathrm{Fo} \le 0{,}25$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Node Batas Konveksi Eksplisit dan Bilangan Biot Mesh</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan eksplisit untuk permukaan datar berkonveksi dan menentukan batas kestabilan paling ketat di seluruh domain.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penggabungan volume kontrol setengah sel dengan kapasitas panas $\rho c_p (\Delta x/2)$. Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Kehadiran $\mathrm{Bi}_m = h\Delta x/k$ memperketat syarat kestabilan permukaan dibanding interior. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{Fo}_{\max,\mathrm{konv}}$ adalah bilangan Fourier maksimum pada node permukaan konveksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan eksplisit node kiri 1-D (konveksi): $T_0^{p+1} = 2\mathrm{Fo}(T_1^p + \mathrm{Bi}_m T_\infty) + [1 - 2\mathrm{Fo}(1 + \mathrm{Bi}_m)]T_0^p$.</li>
    <li>Syarat kestabilan permukaan 1-D: $\mathrm{Fo} \le \frac{1}{2(1 + \mathrm{Bi}_m)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada baja karbon ($\Delta x = 0{,}01\ \mathrm{m}$, $k=45\ \mathrm{W/(m\cdot K)}$) dengan $h=250\ \mathrm{W/(m^2\cdot K)}$, diperoleh $\mathrm{Bi}_m = 0{,}055556$, sehingga $\mathrm{Fo}_{\max,\mathrm{konv}} = 0{,}473684$ dan $\Delta t_{\max,\mathrm{konv}} = 3{,}8011\ \mathrm{s}$ (lebih ketat daripada $4{,}0122\ \mathrm{s}$ di interior).</li>
    <li>Latihan: hitung $\mathrm{Fo}_{\max}$ bila terjadi pencelupan kuat dengan $h=5000\ \mathrm{W/(m^2\cdot K)}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pada sudut eksterior 2-D, batas kestabilan menjadi $\mathrm{Fo} \le \frac{1}{4(1 + \mathrm{Bi}_m)}$ (harus selalu diperiksa).</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan batas Robin tunak (Bab 5C) dengan pembatasan langkah waktu transien.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya mengecek kestabilan node interior dan melupakan node permukaan atau sudut konveksi yang paling membatasi $\Delta t$.</li>
    <li>Lupa bahwa node permukaan hanya memiliki separuh kapasitas termal sel interior.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Simulasi Pendinginan Pelat 1-D dengan Skema Eksplisit</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan algoritma langkah waktu FTCS secara lengkap dari $t=0$ hingga mendekati kondisi tunak dengan pelacakan energi tersimpan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Struktur perulangan waktu (<em>time-stepping loop</em>): inisialisasi IC, hitung $T^{p+1}$, terapkan BC, simpan riwayat. Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Pemeriksaan pengosongan energi terhadap selisih entalpi total $\Delta U = \sum \rho c_p \Delta V_i (T_i^p - T_i^0)$. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$U(t)$ adalah energi internal termal tersimpan per satuan luas ($\mathrm{J/m^2}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pendekatan perubahan energi total: $\Delta U^p = \rho c_p \Delta x \left[\frac{1}{2}(T_0^p - T_0^0) + \sum_{i=1}^{N-1}(T_i^p - T_i^0) + \frac{1}{2}(T_N^p - T_N^0)\right]$.</li>
    <li>Pilihan langkah waktu aman praktik: gunakan $\mathrm{Fo} = 0{,}2\text{--}0{,}4$ (di bawah batas kritis) agar profil halus tanpa osilasi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: merancang skema pembaruan waktu dengan $\mathrm{Fo}=0{,}25$ pada dinding baja $0{,}1\ \mathrm{m}$ ($N=11$, $\Delta t = 2{,}006\ \mathrm{s}$) untuk mengamati penurunan suhu tengah selama $600\ \mathrm{s}$.</li>
    <li>Latihan: bandingkan hasil pada $t=600\ \mathrm{s}$ terhadap nilai $\mathrm{Fo}=0{,}48$ (masih stabil) dan $\mathrm{Fo}=0{,}55$ (meledak berosilasi).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Sifat material ($\rho, c_p, k$) diasumsikan konstan sepanjang transien.</p>

  <h4>Keterkaitan</h4>
  <p>Hasil simulasi ini menjadi tolok ukur pembanding untuk metode implisit pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memilih $\mathrm{Fo}$ tepat di angka batas $0{,}5$ tanpa memperhatikan suku pembulatan atau batas konveksi.</li>
    <li>Tidak memverifikasi konvergensi waktu dengan membandingkan hasil pada $\Delta t$ dan $\Delta t/2$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Kapan Skema Eksplisit Tetap Menarik vs Tidak Praktis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai trade-off komputasi skema eksplisit agar insinyur tahu kapan harus beralih ke metode implisit.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kelebihan: implementasi sangat ringkas, mudah diparalelkan, dan murah per langkah waktu. Sumber: Özişik et al. (2017), Bab 4.</li>
    <li>Kelemahan fatal: kekakuan numerik (<em>stiffness</em>) pada grid halus atau material berdifusivitas tinggi (tembaga/aluminium) memaksa jutaan langkah waktu. Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah langkah waktu $N_t = t_{\mathrm{akhir}} / \Delta t \ge 2\alpha t_{\mathrm{akhir}} / \Delta x^2$ (1-D).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Estimasi jumlah langkah untuk pelat tembaga ($\alpha \approx 1{,}1\times 10^{-4}\ \mathrm{m^2/s}$, $\Delta x = 1\ \mathrm{mm}$, $t_{\mathrm{akhir}}=100\ \mathrm{s}$): $N_t \ge 22{,}000$ langkah hanya untuk 1-D.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan $N_t$ antara pelat wol mineral ($\alpha \approx 10^{-6}\ \mathrm{m^2/s}$) vs tembaga ($\alpha \approx 10^{-4}\ \mathrm{m^2/s}$) pada ukuran grid identik.</li>
    <li>Latihan: tentukan apakah skema eksplisit praktis untuk simulasi 2-D pendinginan cetakan aluminium selama $10\ \mathrm{menit}$ dengan $\Delta x = 0{,}5\ \mathrm{mm}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada komputasi serial CPU desktop.</p>

  <h4>Keterkaitan</h4>
  <p>Mendorong perlunya formulasi implisit tak bersyarat stabil pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memaksa skema eksplisit berjalan semalaman padahal skema implisit menyelesaikannya dalam hitungan milidetik.</li>
    <li>Menaikkan ukuran $\Delta x$ terlalu kasar hanya demi memperbesar $\Delta t$ hingga merusak akurasi ruang.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 11: Konduksi Transien 1-D: Skema Implisit (BTCS) dan Crank-Nicolson</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan skema implisit penuh (BTCS) dan Crank-Nicolson yang stabil tanpa syarat, beserta penyelesaiannya menggunakan algoritma Thomas (TDMA).</p>

  <details>
  <summary><h3>A. Formulasi Implisit Penuh (Backward-Time Central-Space / BTCS)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan persamaan diskret implisit penuh yang mengevaluasi turunan ruang pada waktu baru $p+1$ sehingga menghasilkan matriks tridiagonal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Semua tetangga ruang dievaluasi pada tingkat waktu $p+1$. Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Kestabilan tak bersyarat: tidak ada batasan $\mathrm{Fo}_{\max}$ sehingga $\Delta t$ dipilih murni berdasarkan target akurasi waktu. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\mathrm{Fo} = \alpha\Delta t / \Delta x^2$ dapat bernilai sembarang positif ($\mathrm{Fo} \gt 0$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan BTCS interior: $\frac{T_i^{p+1}-T_i^p}{\Delta t} = \alpha \frac{T_{i+1}^{p+1} - 2T_i^{p+1} + T_{i-1}^{p+1}}{\Delta x^2} + \frac{\dot{q}}{\rho c_p}$.</li>
    <li>Bentuk tridiagonal: $-\mathrm{Fo}\,T_{i-1}^{p+1} + (1 + 2\mathrm{Fo})T_i^{p+1} - \mathrm{Fo}\,T_{i+1}^{p+1} = T_i^p + \frac{\dot{q}\Delta t}{\rho c_p}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: matriks tridiagonal BTCS selalu dominan diagonal ketat karena $|1+2\mathrm{Fo}| \gt 2\mathrm{Fo}$ untuk semua $\mathrm{Fo}\gt 0$. Untuk $\mathrm{Fo}=1{,}0$ pada 3 node interior ($T^0=[100,20,20,20,20]^\circ\mathrm{C}$), satu langkah waktu BTCS memberi $T^1 = [50{,}4762,\ 31{,}4286,\ 23{,}8095]^\circ\mathrm{C}$ tanpa osilasi.</li>
    <li>Latihan: tuliskan persamaan BTCS pada node batas kiri yang terpapar konveksi $h, T_\infty$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas orde pertama dalam waktu $\mathcal{O}(\Delta t, \Delta x^2)$.</p>

  <h4>Keterkaitan</h4>
  <p>Diselesaikan langsung dengan TDMA Bab 7A dan dibandingkan dengan Crank-Nicolson pada Subbab B.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa bahwa stabilitas tak bersyarat tidak berarti akurat tak bersyarat: $\Delta t$ terlalu besar tetap menghasilkan galat pemotongan waktu besar.</li>
    <li>Salah tanda koefisien $-\mathrm{Fo}$ saat memindahkan suku $p+1$ ke ruas kiri.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Skema Crank-Nicolson (Orde Dua Waktu dan Ruang)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan skema rata-rata bobot setengah antara FTCS dan BTCS guna mencapai akurasi orde dua baik dalam waktu maupun ruang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi turunan ruang sebagai rata-rata waktu $p$ dan $p+1$ (pembobotan $\theta = 0{,}5$). Sumber: Özişik et al. (2017), Bab 4.</li>
    <li>Keunggulan akurasi: orde pemotongan $\mathcal{O}(\Delta t^2, \Delta x^2)$ jauh lebih akurat daripada FTCS maupun BTCS pada langkah waktu sama. Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\theta$ adalah parameter pembobotan waktu ($\theta=0$: FTCS; $\theta=0{,}5$: Crank-Nicolson; $\theta=1$: BTCS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan Crank-Nicolson interior: $-\frac{\mathrm{Fo}}{2}T_{i-1}^{p+1} + (1 + \mathrm{Fo})T_i^{p+1} - \frac{\mathrm{Fo}}{2}T_{i+1}^{p+1} = \frac{\mathrm{Fo}}{2}T_{i-1}^p + (1 - \mathrm{Fo})T_i^p + \frac{\mathrm{Fo}}{2}T_{i+1}^p$.</li>
    <li>Catatan non-osilasi: meski stabil tanpa syarat, $\mathrm{Fo} \gt 1$ dapat memunculkan osilasi teredam kecil di awal transien tajam.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada $\mathrm{Fo}=2{,}0$, mode frekuensi tinggi memberi $G_{\mathrm{CN}} = -0{,}6000$ (berosilasi tanda tetapi meluruh), sementara $G_{\mathrm{BTCS}} = +0{,}1111$ (monoton tanpa osilasi).</li>
    <li>Latihan: turunkan bentuk tridiagonal skema umum $\theta$-method untuk sembarang $\theta \in [0, 1]$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Khusus untuk masalah linear 1-D homogen dengan langkah waktu seragam.</p>

  <h4>Keterkaitan</h4>
  <p>Diulas lebih dalam melalui kurva faktor amplifikasi pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengira Crank-Nicolson bebas dari segala osilasi awal saat langkah waktu sangat besar di dekat perubahan batas mendadak.</li>
    <li>Lupa membagi $\mathrm{Fo}$ dengan $2$ pada kedua ruas persamaan Crank-Nicolson.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Skema Theta ($\theta$-Method) Terpadu dalam Implementasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggabungkan FTCS, Crank-Nicolson, dan BTCS ke dalam satu kerangka kode tunggal berparameter $\theta$ untuk memudahkan pengujian perbandingan.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Parameterisasi terpadu: satu nilai $\theta \in [0, 1]$ mengendalikan transisi eksplisit ke implisit. Sumber: Özişik et al. (2017), Bab 4.</li>
    <li>Kestabilan tak bersyarat tercapai untuk seluruh $\theta \in [0{,}5,\, 1]$. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\theta$ parameter implisitas tak berdimensi ($0 \le \theta \le 1$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk umum interior: $-\theta\mathrm{Fo}\,T_{i-1}^{p+1} + (1 + 2\theta\mathrm{Fo})T_i^{p+1} - \theta\mathrm{Fo}\,T_{i+1}^{p+1} = (1-\theta)\mathrm{Fo}(T_{i-1}^p + T_{i+1}^p) + [1 - 2(1-\theta)\mathrm{Fo}]T_i^p$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: menjalankan solver terpadu yang sama dengan $\mathrm{Fo}=1{,}0$ pada 3 node interior ($T^0=[100,20,20,20,20]^\circ\mathrm{C}$) memberi $\theta=1{,}0$ (BTCS) $T^1=[50{,}4762,\ 31{,}4286,\ 23{,}8095]^\circ\mathrm{C}$ dan $\theta=0{,}5$ (Crank-Nicolson) $T^1=[62{,}8571,\ 31{,}4286,\ 22{,}8571]^\circ\mathrm{C}$, sementara $\theta=0$ (FTCS) tidak stabil karena $\mathrm{Fo}\gt 0{,}5$.</li>
    <li>Latihan: verifikasi secara aljabar bahwa batas stabilitas untuk $\theta \lt 0{,}5$ adalah $\mathrm{Fo} \le \frac{1}{2(1-2\theta)}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk masalah difusi parabolik linear.</p>

  <h4>Keterkaitan</h4>
  <p>Memudahkan pembuatan skrip verifikasi Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai $\theta = 0{,}4$ dengan asumsi hampir sama dengan Crank-Nicolson padahal kehilangan stabilitas tak bersyarat.</li>
    <li>Menukar penempatan $(1-\theta)$ dan $\theta$ antara ruas kiri dan ruas kanan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Penyelesaian Sistem Tridiagonal pada Setiap Langkah Waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengintegrasikan algoritma Thomas (TDMA) ke dalam perulangan waktu BTCS/Crank-Nicolson dan mengoptimalkan praperhitungan matriks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika $\Delta t, \Delta x, k, \rho, c_p, h$ konstan, koefisien tridiagonal $[A]$ tidak berubah antar langkah waktu. Sumber: Patankar (1980), Bab 4.</li>
    <li>Hanya vektor ruas kanan $\{d\}$ yang perlu diperbarui di setiap langkah waktu. Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$[A]\{T^{p+1}\} = \{d^p\}$ dengan $[A]$ matriks pita tridiagonal konstan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Alur efisien: rakit $[A]$ di luar loop waktu $\to$ untuk tiap $p$, hitung $\{d^p\}$ $\to$ panggil TDMA $\to$ simpan $\{T^{p+1}\}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menghitung bahwa biaya komputasi 100 langkah BTCS dengan TDMA untuk $N=100$ jauh lebih rendah dibanding 10.000 langkah FTCS.</li>
    <li>Latihan: modifikasi alur untuk menangani kasus sifat material $k(T)$ yang bergantung suhu (memerlukan pembaruan matriks tiap langkah).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Optimal untuk konduksi 1-D linear.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan algoritma TDMA Bab 7A pada persoalan waktu nyata.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menimpa larik koefisien diagonal asli saat menjalankan eliminasi maju TDMA di dalam loop waktu.</li>
    <li>Menghitung ulang inversi penuh $[A]^{-1}$ di dalam loop waktu.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Strategi Memilih Langkah Waktu Akurat untuk BTCS dan CN</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan pedoman praktis pemilihan $\Delta t$ berdasarkan konstanta waktu fisis dan uji pengurangan separuh langkah waktu.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Skala waktu fisis difusi: $\tau_d = L^2 / \alpha$. Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Langkah waktu awal kecil di dekat $t=0$ (bila ada lonjakan batas) dan pelebaran bertahap saat mendekati tunak. Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\tau_d = L^2/\alpha$ adalah waktu karakteristik difusi konduksi ($\mathrm{s}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Aturan praktis uji konvergensi waktu: bandingkan $T(t^*)$ pada $\Delta t$ dan $\Delta t/2$; terima $\Delta t$ bila selisih maksimum $\lt 0{,}5\%$ dari rentang suhu total.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: untuk dinding baja $L=0{,}1\ \mathrm{m}$ ($\alpha=1{,}246192\times 10^{-5}\ \mathrm{m^2/s}$), $\tau_d \approx 802\ \mathrm{s}$; memilih $\Delta t \approx 5\text{--}10\ \mathrm{s}$ pada BTCS/CN sudah menangkap dinamika utama secara halus.</li>
    <li>Latihan: rancang strategi <em>double-step</em> BTCS pada 2 langkah awal lalu beralih ke Crank-Nicolson untuk meredam osilasi lonjakan awal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol langkah waktu adaptif otomatis berbasis galat Runge-Kutta.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar verifikasi temporal pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengambil $\Delta t = 100\ \mathrm{s}$ sejak $t=0$ pada kasus perubahan suhu permukaan mendadak sehingga kehilangan dinamika penetrasi awal.</li>
    <li>Hanya menguji independensi grid ruang tanpa menguji independensi langkah waktu.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 12: Konvergensi, Stabilitas von Neumann, dan Konsistensi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan landasan teoretis utama metode numerik: teorema ekuivalensi Lax, analisis faktor amplifikasi von Neumann, dan perbedaan stabilitas vs akurasi.</p>

  <details>
  <summary><h3>A. Tiga Pilar Teorema Ekuivalensi Lax</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keterkaitan logis antara konsistensi, stabilitas, dan konvergensi pada skema beda hingga linear.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Konsistensi: persamaan diskret mendekati PDP eksak saat $\Delta x, \Delta t \to 0$. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Stabilitas: galat pembulatan/awal tidak tumbuh tak terbatas selama proses komputasi. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Teorema Lax: untuk masalah nilai awal linear yang terdefinisi baik (<em>well-posed</em>), skema konsisten bersifat konvergen jika dan hanya jika stabil. Sumber: Özişik et al. (2017), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Konsisten $+$ Stabil $\iff$ Konvergen.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kondisi konvergensi: $\lim_{\Delta x,\Delta t \to 0} \|T_{\mathrm{num}} - T_{\mathrm{eksak}}\| = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: skema eksplisit FTCS konsisten secara matematis, namun menjadi tidak konvergen bila $\mathrm{Fo} \gt 0{,}5$ karena gagal memenuhi syarat stabilitas.</li>
    <li>Latihan: berikan contoh skema yang stabil tanpa syarat namun tidak konsisten terhadap persamaan difusi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku ketat untuk masalah linear; masalah nonlinear memerlukan perhatian tambahan.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum seluruh temuan stabilitas Bab 10 dan Bab 11 ke dalam satu prinsip formal.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap skema yang stabil otomatis akurat dan konvergen (mengabaikan konsistensi).</li>
    <li>Menguji konvergensi dengan memperhalus $\Delta x$ sambil membiarkan $\Delta t$ melanggar batas stabilitas.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Analisis Stabilitas von Neumann dan Faktor Amplifikasi $G$</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menurunkan faktor amplifikasi Fourier $G(\theta)$ untuk FTCS, BTCS, dan Crank-Nicolson dan menguji syarat $|G| \le 1$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penguraian galat pembulatan ke dalam mode harmonik Fourier $\epsilon_j^p = \xi^p e^{\mathrm{i} k_m j \Delta x}$. Sumber: Özişik et al. (2017), Bab 4.</li>
    <li>Faktor amplifikasi $G = \xi^{p+1}/\xi^p$: galat tidak tumbuh bila $|G| \le 1$ untuk seluruh bilangan gelombang $\beta = k_m\Delta x \in [0,\pi]$. Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\beta = k_m \Delta x$ adalah sudut fase mode spasial; $\sin^2(\beta/2) \in [0, 1]$ mencapai puncak di mode paling kasar/gergaji ($\beta = \pi$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>FTCS: $G_{\mathrm{FTCS}} = 1 - 4\mathrm{Fo}\sin^2(\beta/2) \implies |G| \le 1 \iff \mathrm{Fo} \le 0{,}5$.</li>
    <li>BTCS: $G_{\mathrm{BTCS}} = \frac{1}{1 + 4\mathrm{Fo}\sin^2(\beta/2)} \implies 0 \lt G \le 1$ (stabil tanpa syarat, monoton).</li>
    <li>Crank-Nicolson: $G_{\mathrm{CN}} = \frac{1 - 2\mathrm{Fo}\sin^2(\beta/2)}{1 + 2\mathrm{Fo}\sin^2(\beta/2)} \implies |G| \le 1$ (stabil tanpa syarat).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi pada mode tertinggi ($\beta=\pi$, $\sin^2=1$): untuk $\mathrm{Fo}=0{,}25$ ($|G_{\mathrm{FTCS}}|=0$, $|G_{\mathrm{BTCS}}|=0{,}5$, $G_{\mathrm{CN}}=0{,}3333$); $\mathrm{Fo}=0{,}50$ ($|G_{\mathrm{FTCS}}|=1$, $|G_{\mathrm{BTCS}}|=0{,}3333$, $G_{\mathrm{CN}}=0$); $\mathrm{Fo}=0{,}60$ ($|G_{\mathrm{FTCS}}|=1{,}4000$ tidak stabil!, $|G_{\mathrm{BTCS}}|=0{,}2941$, $G_{\mathrm{CN}}=-0{,}0909$); $\mathrm{Fo}=1{,}00$ ($|G_{\mathrm{FTCS}}|=3{,}0000$, $|G_{\mathrm{BTCS}}|=0{,}2000$, $G_{\mathrm{CN}}=-0{,}3333$).</li>
    <li>Latihan: buktikan bahwa BTCS tidak pernah menghasilkan nilai $G$ negatif berapa pun besarnya $\mathrm{Fo}$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Analisis von Neumann secara ketat mengasumsikan domain periodik tanpa batas; batas fisik diperiksa tambahan dengan metode matriks.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara kuantitatif temuan osilasi pada Bab 10 dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya mengecek $\beta = 0$ (mode konstan yang selalu memberi $G=1$) alih-alih mode gergaji $\beta = \pi$.</li>
    <li>Tertukar antara syarat $|G| \le 1$ (stabil) dan $0 \le G \le 1$ (bebas osilasi).</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Fenomena Dispersi, Disipasi Numerik, dan Osilasi Tanda</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan peluruhan amplitudo berlebih (difusi/damping numerik) dari osilasi tanda ($G \lt 0$) di sekitar perubahan temperatur tajam.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Peluruhan monoton BTCS cenderung menghaluskan gradien tajam secara berlebih pada $\mathrm{Fo}$ besar. Sumber: Özişik et al. (2017), Bab 4.</li>
    <li>Osilasi tanda Crank-Nicolson muncul pada mode frekuensi tinggi ketika $\mathrm{Fo} \gt 0{,}5$ (berubah tanda setiap langkah waktu). Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode gergaji memiliki panjang gelombang $2\Delta x$ ($\beta = \pi$) yang paling mudah muncul pada lonjakan kondisi awal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Nilai amplifikasi eksak mode difusi: $G_{\mathrm{eksak}} = e^{-\mathrm{Fo}\,\beta^2} \gt 0$ (selalu positif dan meluruh).</li>
    <li>Kriteria bebas osilasi Crank-Nicolson pada mode $\beta=\pi$: $1 - 2\mathrm{Fo} \ge 0 \iff \mathrm{Fo} \le 0{,}5$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada $\mathrm{Fo}=5{,}0$, faktor amplifikasi mode frekuensi tinggi Crank-Nicolson adalah $G_{\mathrm{CN}} = (1-10)/(1+10) = -9/11 = -0{,}8182$ (membalik tanda terus-menerus dan hanya meluruh $18{,}18\%$ per langkah, jauh dari peluruhan eksak $G_{\mathrm{eksak}} = e^{-5\pi^2} \approx 3{,}70 \times 10^{-22}$).</li>
    <li>Latihan: jelaskan mengapa inisialisasi dua langkah BTCS sebelum Crank-Nicolson efektif mematikan osilasi lonjakan awal.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas skema TVD atau limiter fluks untuk persamaan adveksi.</p>

  <h4>Keterkaitan</h4>
  <p>Menyempurnakan panduan praktis pemilihan $\Delta t$ Bab 11E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Salah menafsirkan osilasi Crank-Nicolson yang teredam sebagai ketidakstabilan tak terkendali.</li>
    <li>Mengabaikan redaman fisis berlebih ketika memakai BTCS dengan langkah waktu raksasa.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Peran Kondisi Batas terhadap Stabilitas Matriks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa analisis von Neumann saja kadang belum cukup dan perlu dilengkapi pengecekan spektrum/baris matriks untuk batas konveksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi batas Dirichlet membantu stabilitas karena mengikat galat menjadi nol di tepi. Sumber: Özişik et al. (2017), Bab 4.</li>
    <li>Batas konveksi/radiasi kuat dan geometri sudut dapat menurunkan batas stabilitas eksplisit di bawah analisis interior. Sumber: Bergman et al. (2018), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\rho(M)$ adalah jari-jari spektral matriks amplifikasi langkah waktu $T^{p+1} = M T^p + c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Syarat stabilitas matriks: $\rho(M) \le 1$ (untuk sistem linear dengan batas tetap).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menunjukkan bahwa untuk konduksi eksplisit baja Bab 10C, batas von Neumann interior $\mathrm{Fo}\le 0{,}5$ masih gagal jika batas konveksi memiliki $\mathrm{Fo} = 0{,}49 \gt 0{,}4737$.</li>
    <li>Latihan: bandingkan jari-jari spektral matriks amplifikasi FTCS untuk $\mathrm{Bi}_m = 0$ versus $\mathrm{Bi}_m = 2$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan tingkat pengantar tanpa perhitungan eigen numerik penuh pada domain besar.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemeriksaan node batas konveksi dan sudut pada Bab 5 dan Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengabaikan kondisi batas saat menentukan $\Delta t_{\max}$ untuk simulasi pencelupan (<em>quenching</em>) dengan $h$ sangat besar.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Pengantar Skema Transien 2-D: Eksplisit vs ADI</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan konsep metode <em>Alternating Direction Implicit</em> (ADI) sebagai cara efisien menyelesaikan konduksi transien 2-D tanpa membentuk matriks pita lebar penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Tantangan BTCS/CN 2-D penuh: menghasilkan matriks pita lebar berbiaya tinggi. Sumber: Özişik et al. (2017), Bab 6.</li>
    <li>Ide Peaceman-Rachford ADI: membagi satu langkah waktu $\Delta t$ menjadi dua setengah-langkah ($\Delta t/2$), implisit di-$x$ lalu implisit di-$y$. Sumber: Özişik et al. (2017), Bab 6.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingkat antara $T^{p+1/2}$ menjembatani sapuan baris arah-$x$ dan sapuan kolom arah-$y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Setengah-langkah 1 (implisit-$x$, eksplisit-$y$): $\frac{T_{i,j}^{p+1/2}-T_{i,j}^p}{\Delta t/2} = \alpha\left(\delta_x^2 T^{p+1/2} + \delta_y^2 T^p\right)$.</li>
    <li>Setengah-langkah 2 (eksplisit-$x$, implisit-$y$): $\frac{T_{i,j}^{p+1}-T_{i,j}^{p+1/2}}{\Delta t/2} = \alpha\left(\delta_x^2 T^{p+1/2} + \delta_y^2 T^{p+1}\right)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan biaya ADI (dua sapuan TDMA $\mathcal{O}(M)$) versus eliminasi langsung 2-D pada grid $100\times 100$.</li>
    <li>Latihan: jelaskan mengapa metode ADI Peaceman-Rachford tetap stabil tanpa syarat untuk difusi 2-D linear.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya disajikan sebagai pengantar konseptual; implementasi penuh ADI 3-D (Douglas-Gunn) di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan TDMA 1-D (Bab 7A, 11D) ke simulasi transien 2-D praktis.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Lupa memperbarui nilai batas perantara di $t^{p+1/2}$ secara konsisten.</li>
  </ul>

  </details>

  <details>
  <summary><h3>F. Uji Konvergensi Empiris Orde Ruang dan Waktu</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur secara langsung orde akurasi empiris $p_{\mathrm{obs}}$ dari hasil kode simulasi melalui grafik galat log-log terhadap ukuran langkah.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi kode: membandingkan slope kurva log(galat) vs log($\Delta x$) terhadap nilai teoretis ($2$ untuk beda pusat). Sumber: ASME V&amp;V 20-2009.</li>
    <li>Pemisahan galat ruang dan waktu: gunakan $\Delta t$ sangat kecil saat menguji orde ruang, dan $\Delta x$ sangat halus saat menguji orde waktu. Sumber: Özişik et al. (2017), Bab 2.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$E(\Delta x) \approx C \Delta x^{p_{\mathrm{obs}}} \implies \log E = \log C + p_{\mathrm{obs}}\log\Delta x$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Orde empiris dua grid ($r = \Delta x_2 / \Delta x_1 = 2$): $p_{\mathrm{obs}} = \frac{\ln(E_2 / E_1)}{\ln r}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila galat berkurang dari $0{,}24\ \mathrm{K}$ menjadi $0{,}06\ \mathrm{K}$ ketika grid diperhalus separuh ($r=2$), maka $p_{\mathrm{obs}} = \ln(4)/\ln(2) = 2{,}00$ — mengonfirmasi kode benar-benar berorde dua!</li>
    <li>Latihan: rancang matriks eksperimen pengujian untuk membedakan kode BTCS ($\mathcal{O}(\Delta t)$) dari Crank-Nicolson ($\mathcal{O}(\Delta t^2)$).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya sah bila ukuran grid berada di daerah asimtotik sebelum batas pembulatan mesin.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan sebagai landasan perhitungan GCI pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyimpulkan kode bebas bug hanya karena grafik profil temperatur terlihat masuk akal secara visual tanpa mengecek kemiringan orde galat.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 13: Nonlinearity Dasar: Sifat Termal Bergantung Temperatur</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan penanganan konduktivitas termal $k(T)$ dan kapasitas panas $c_p(T)$ yang berubah terhadap suhu menggunakan metode iterasi Picard.</p>

  <details>
  <summary><h3>A. Pengaruh $k(T)$ terhadap Persamaan Konduksi Diskret</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan ulang persamaan diskret 1-D dan 2-D ketika konduktivitas termal merupakan fungsi temperatur.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Material teknik nyata (isolasi wol mineral, refraktori, baja tahan karat) mengalami variasi $k(T)$ signifikan pada rentang temperatur lebar. Sumber: Bergman et al. (2018), Bab 2.</li>
    <li>Mengapa $k(T)$ tidak boleh dikeluarkan begitu saja dari operator turunan $\frac{\partial}{\partial x}\left(k(T)\frac{\partial T}{\partial x}\right)$. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$k_e = k(T_e)$ adalah konduktivitas efektif di antarmuka sel timur, dihitung melalui rata-rata harmonik antara $k(T_P)$ dan $k(T_E)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bentuk konservatif 1-D: $\frac{1}{\Delta x}\left[k_{i+1/2}\frac{T_{i+1}-T_i}{\Delta x} - k_{i-1/2}\frac{T_i-T_{i-1}}{\Delta x}\right] + \dot{q} = 0$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dinding refraktori dengan $k(T) = 1{,}0 + 0{,}001\,T\ (\mathrm{W/(m\cdot K)})$ memiliki profil temperatur melengkung cembung, berbeda dari garis lurus pada $k$ konstan.</li>
    <li>Latihan: jelaskan mengapa mengabaikan kenaikan $k(T)$ pada isolasi panas suhu tinggi menghasilkan estimasi rugi panas terlalu rendah (tidak konservatif).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perubahan fasa laten (Stefan/entalpi).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan aturan konduktivitas harmonik Bab 3C dan FVM Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengeluarkan $k(T)$ dari dalam turunan spasial dan mengabaikan suku $(dk/dT)(\partial T/\partial x)^2$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Iterasi Titik Tetap (Picard / Lagging Properties)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan algoritma Picard untuk menyelesaikan sistem konduksi nonlinear melalui rangkaian sistem linear iteratif.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Mengevaluasi sifat $k(T^{(m)})$ menggunakan tebakan temperatur iterasi sebelumnya, menyelesaikan matriks linear untuk $T^*$, lalu memperbarui dengan under-relaxation. Sumber: Özişik et al. (2017), Bab 8.</li>
    <li>Syarat konvergensi terukur berdasarkan perubahan suhu maksimum dan residu fluks. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Indeks $(m)$ menyatakan iterasi luar nonlinear; $\omega_T \in (0, 1]$ faktor under-relaxation.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pembaruan teredam: $T^{(m+1)} = (1 - \omega_T)T^{(m)} + \omega_T T^*$.</li>
    <li>Kriteria konvergensi nonlinear: $\max_i |T_i^{(m+1)} - T_i^{(m)}| \lt 10^{-5}\ \mathrm{K}$ dan sifat $k$ stabil.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: dinding 1-D 3-node ($T_0=200^\circ\mathrm{C}$, $T_2=20^\circ\mathrm{C}$, $k(T)=10(1+0{,}005T)\ \mathrm{W/(m\cdot K)}$, tebakan awal $T_1^{(0)}=110^\circ\mathrm{C}$) konvergen cepat melalui iterasi Picard: iterasi 1 $T_1^{(1)}=123{,}0645^\circ\mathrm{C}$, iterasi 2 $T_1^{(2)}=122{,}7949^\circ\mathrm{C}$, iterasi 3 $T_1^{(3)}=122{,}8004^\circ\mathrm{C}$ (solusi analitik eksak Kirchhoff: $122{,}8002^\circ\mathrm{C}$).</li>
    <li>Latihan: uji apakah konvergensi berubah bila $\omega_T$ dinaikkan menjadi $1{,}0$ pada masalah radiasi suhu tinggi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya membahas iterasi Picard; metode Newton-Raphson penuh dengan Jacobian diulas sekilas pada Subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Memakai pola pembaruan luar yang sama dengan batas radiasi Bab 5F.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya melakukan satu pembaruan sifat material menggunakan suhu awal tebakan.</li>
    <li>Lupa mengecek rentang keabsahan kurva korelasi polinomial $k(T)$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Under-Relaxation Sifat dan Pengantar Konsep Newton</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menstabilkan iterasi nonlinear kuat menggunakan under-relaxation sifat dan membandingkannya dengan kecepatan konvergensi kuadratik Newton.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Under-relaxation dapat diterapkan pada variabel $T$ maupun pada sifat $k$ itu sendiri. Sumber: Patankar (1980), Bab 4.</li>
    <li>Trade-off Picard (lambat tetapi mudah dikodekan dan tangguh) versus Newton-Raphson (cepat mendekati solusi tetapi membutuhkan Jacobian dan tebakan awal baik). Sumber: Özişik et al. (2017), Bab 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha_k \in (0, 1]$ faktor under-relaxation sifat: $k^{(m+1)} = (1-\alpha_k)k^{(m)} + \alpha_k k(T^{(m+1)})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan skalar Newton untuk 1 node batas radiasi: $T_{\mathrm{baru}} = T - \frac{f(T)}{f'(T)}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan jumlah iterasi penentuan temperatur permukaan radiasi $h(T_s - T_\infty) + \varepsilon\sigma(T_s^4 - T_{\mathrm{sur}}^4) = q''$ dengan Picard vs Newton.</li>
    <li>Latihan: identifikasi tanda bahaya divergensi osilatif ketika tebakan awal suhu terlalu dekat nol Kelvin.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas metode Jacobian-Free Newton-Krylov (JFNK).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teknik stabilisasi solver iteratif pada Bab 7C.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai under-relaxation terlalu kecil ($\omega_T = 0{,}01$) sehingga iterasi tampak berhenti padahal belum konvergen.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Kapasitas Panas $c_p(T)$ dan Transien Nonlinear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menangani sifat $\rho c_p(T)$ yang bergantung temperatur dalam skema transien implisit dengan menjaga kekekalan energi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Cara sederhana: mengevaluasi $\rho c_p(T_i^p)$ pada awal langkah waktu (<em>lagging</em> satu langkah). Sumber: Özişik et al. (2017), Bab 8.</li>
    <li>Cara konservatif: melakukan iterasi Picard dalam tiap langkah waktu menggunakan nilai tengah $(T^p + T^{p+1})/2$. Sumber: Özişik et al. (2017), Bab 8.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\Delta t$ kecil menjaga selisih antara skema lagging dan iterasi dalam sangat kecil kecuali di dekat lonjakan kalor spesifik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan transien nonlinear implisit (FVM 1-D): $\rho c_p(T_P^{m}) \frac{\Delta x}{\Delta t}(T_P^{p+1} - T_P^p) = a_E^m(T_E^{p+1}-T_P^{p+1}) - a_W^m(T_P^{p+1}-T_W^{p+1})$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memperkirakan galat jika mengabaikan variasi $c_p$ sebesar 20% selama pemanasan baja dari suhu ruang ke $700^\circ\mathrm{C}$.</li>
    <li>Latihan: rancang kriteria pembaruan iterasi dalam tiap langkah waktu untuk transien nonlinear.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas lonjakan panas laten peleburan/pembekuan murni (metode entalpi).</p>

  <h4>Keterkaitan</h4>
  <p>Mengembangkan skema BTCS Bab 11 menuju persoalan material suhu tinggi.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai formulasi transien non-konservatif tanpa mengecek total energi tersimpan di akhir simulasi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Verifikasi Transformasi Kirchhoff untuk Validasi Nonlinear</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan solusi analitik transformasi Kirchhoff untuk memverifikasi kebenaran kode konduksi nonlinear $k(T)$.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi variabel transformasi Kirchhoff $U(T) = \int_{T_0}^T k(\xi)\,d\xi$. Sumber: Özişik et al. (2017), Bab 8.</li>
    <li>Untuk konduksi tunak tanpa ketergantungan sifat lain, $\nabla^2 U = 0$ kembali linear secara eksak! Sumber: Özişik et al. (2017), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$U$ adalah potensial panas ($\mathrm{W/m}$) dalam transformasi Kirchhoff.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Fluks tunak 1-D pada $k(T) = k_0(1 + \beta(T-T_0))$: $q'' = \frac{k_{\mathrm{rata}}}{L}(T_1 - T_2)$ dengan $k_{\mathrm{rata}} = k\!\left(\frac{T_1+T_2}{2}\right)$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memverifikasi kode Picard 1-D dengan $k(T) = 1 + 0{,}001\,T$ antara $T_1=600^\circ\mathrm{C}$ dan $T_2=100^\circ\mathrm{C}$ menghasilkan fluks eksak $k(350^\circ\mathrm{C})\cdot 500/L = 1{,}35\times 500/L$.</li>
    <li>Latihan: turunkan profil temperatur analitik $T(x)$ untuk $k(T)$ linear guna memvalidasi setiap node interior kode Anda.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk kondisi batas temperatur Dirichlet/Neumann sederhana tanpa konveksi nonlinear terkopel.</p>

  <h4>Keterkaitan</h4>
  <p>Menambah metode verifikasi analitik pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap tidak ada solusi pembanding analitik sama sekali untuk uji kode $k(T)$.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus: Desain Isolasi Konduksi 2-D Tunak</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan seluruh teknik FDM/FVM 2-D ke dalam satu proyek terapan desain isolasi sudut dinding dan jembatan termal (thermal bridge) berstandar teknik.</p>

  <details>
  <summary><h3>A. Definisi Kasus, Geometri Sudut, dan Target Desain</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merumuskan spesifikasi rekayasa untuk menganalisis kehilangan panas dan temperatur permukaan luar pada sambungan sudut dinding berisolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan pentingnya analisis 2-D: rugi panas di sudut dan sambungan logam jauh melampaui prediksi dinding datar 1-D (efek jembatan termal). Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Target desain dan keselamatan: membatasi temperatur permukaan luar (pencegahan luka bakar/kondensasi) dan menekan fluks kehilangan energi. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$Q'_{\mathrm{2D}}$ adalah laju rugi panas total per meter panjang sudut ($\mathrm{W/m}$); $S$ adalah faktor bentuk konduksi ($\mathrm{m}$ per meter panjang).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Fluks 1-D acuan isolasi ($k=0{,}04\ \mathrm{W/(m\cdot K)}$, tebal $t=0{,}05\ \mathrm{m}$, $T_i=180^\circ\mathrm{C}$, $T_o=30^\circ\mathrm{C}$): $q''_{1\mathrm{D}} = \frac{0{,}04 \times 150}{0{,}05} = 120{,}00\ \mathrm{W/m^2}$.</li>
    <li>Faktor bentuk sudut eksterior (Incropera, $D/L \ll 1$): $S_{\mathrm{sudut}} = 0{,}54\,L \implies Q'_{\mathrm{sudut}} = 0{,}54 \times 0{,}04 \times 150 = 3{,}24\ \mathrm{W/m}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: menggabungkan dua sisi datar dan satu sudut luar untuk memperkirakan total rugi panas awal sebelum menjalankan simulasi 2-D.</li>
    <li>Latihan: identifikasi potensi risiko kondensasi permukaan pada sudut dalam ruang pendingin bila suhu permukaan turun di bawah titik embun.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada konduksi 2-D tunak; kelembapan dan difusi uap air tidak dimodelkan.</p>

  <h4>Keterkaitan</h4>
  <p>Menggabungkan Bab 3 (mesh), Bab 4 (2-D tunak), Bab 5 (batas), dan Bab 8 (faktor bentuk).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghitung kehilangan panas sudut dinding hanya dengan mengalikan luas permukaan luar terhadap fluks 1-D.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Penyusunan Model Grid, Simetri, dan Antarmuka Material</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih domain komputasi minimum menggunakan simetri diagonal sudut dan memetakan lapisan dinding struktur plus isolasi secara rapi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Garis diagonal sudut persegi bersimetri identik berlaku sebagai batas adiabatik ($\partial T/\partial n = 0$). Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Penempatan antarmuka sel tepat di batas antara pelat baja/beton dan lapisan isolasi. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ukuran grid dasar $\Delta x = \Delta y = 0{,}01\ \mathrm{m}$ dan grid halus $\Delta x = \Delta y = 0{,}005\ \mathrm{m}$ untuk uji konvergensi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Konduktivitas antarmuka baja–isolasi dihitung menggunakan rata-rata harmonik: $k_e = \frac{2 k_{\mathrm{baja}} k_{\mathrm{ins}}}{k_{\mathrm{baja}} + k_{\mathrm{ins}}}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memotong domain siku berbentuk L yang simetris sepanjang diagonal $45^\circ$ mengurangi jumlah node menjadi separuh.</li>
    <li>Latihan: rancang peta penomoran material (kode 1 = baja, kode 2 = isolasi) pada matriks grid $20\times 20$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada geometri siku 2-D konstan sepanjang arah kedalaman.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin meshing Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memotong domain pada jarak terlalu pendek dari sudut sehingga gradien arah sejajar dinding belum mendatar ke profil 1-D.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Penerapan Batas Konveksi dan Evaluasi Jembatan Termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengkuantifikasi lonjakan fluks lokal akibat baut/rusuk penguat logam yang menembus lapisan isolasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas dalam: konveksi fluida proses ($T_{\infty,i}, h_i$); batas luar: konveksi udara ruang ($T_{\infty,o}, h_o$). Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Indeks jembatan termal $\psi$ ($\mathrm{W/(m\cdot K)}$) mengukur tambahan rugi panas 2-D per unit panjang di atas perhitungan 1-D murni.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\psi = \frac{Q'_{\mathrm{2D}} - Q'_{\mathrm{1D}}}{\Delta T}$ ($\mathrm{W/(m\cdot K)}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Bila penahan baja menembus isolasi, konduktansi paralel menciptakan titik panas (<em>hot spot</em>) di kulit luar yang wajib dicek terhadap batas suhu sentuh aman.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan $T_{\mathrm{luar,maks}}$ dan $Q'_{\mathrm{2D}}$ antara sudut tanpa penguat baja versus dengan pelat pengaku menembus isolasi.</li>
    <li>Latihan: hitung tebal isolasi minimum pada kulit luar pengaku agar $T_{\mathrm{luar}} \le 55^\circ\mathrm{C}$ (batas sentuh aman).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perpindahan kalor melalui baut 3-D penuh; disederhanakan menjadi rusuk 2-D konservatif.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan simulasi numerik dengan keputusan desain teknik nyata.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyajikan temperatur rata-rata dinding saja tanpa mengecek temperatur puncak lokal (<em>hot spot</em>) di atas jembatan termal.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Perbandingan Solusi Numerik vs Faktor Bentuk Konduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memvalidasi hasil simulasi sudut 2-D terhadap korelasi faktor bentuk standar ($S = 0{,}54L$ dan korelasi pelat berongga) dari buku teks.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Faktor bentuk sebagai tolok ukur independen untuk geometri sudut persegi dan silinder tertanam. Sumber: Bergman et al. (2018), Bab 4.</li>
    <li>Penyimpangan hasil simulasi dari faktor bentuk dapat mengungkapkan kesalahan batas, konduktivitas, atau panjang domain. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$S_{\mathrm{num}} = \frac{Q'_{\mathrm{num}}}{k(T_1 - T_2)}$ untuk media homogen isotropik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Selisih validasi: $\delta_S = \frac{|S_{\mathrm{num}} - S_{\mathrm{tabel}}|}{S_{\mathrm{tabel}}}\times 100\%$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan hasil grid halus $S_{\mathrm{num}}$ sudut luar persegi terhadap nilai analitik/empiris $0{,}54$ dari tabel Bergman et al. (2018).</li>
    <li>Latihan: jelaskan mengapa faktor bentuk $S=0{,}54L$ mensyaratkan panjang lengan $D \gg t$ (jauh dari pengaruh sudut berikutnya).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Faktor bentuk standar hanya berlaku ketat untuk media homogen isotropik dengan batas isotermal.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju metodologi verifikasi formal pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai faktor bentuk media homogen langsung untuk sistem dua material dengan rasio $k$ besar tanpa penyesuaian.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Optimasi Sederhana Tebal Isolasi dan Interpretasi Ekonomi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melakukan sapuan parametrik (<em>parametric sweep</em>) ketebalan isolasi $t$ untuk menemukan kompromi terbaik antara penurunan rugi panas dan biaya material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum hasil yang semakin menurun (<em>diminishing returns</em>): penggandaan tebal isolasi kedua menurunkan rugi panas jauh lebih sedikit daripada lapisan pertama. Sumber: Çengel &amp; Ghajar (2020), Bab 3.</li>
    <li>Dokumentasi kurva rugi panas $Q'(t)$ dan suhu permukaan $T_{\mathrm{luar}}(t)$ untuk tinjauan desain. Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persentase penghematan energi: $\eta_{\mathrm{ins}} = \frac{Q'_{\mathrm{tanpa}} - Q'(t)}{Q'_{\mathrm{tanpa}}} \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji batas ruang: pastikan tambahan tebal isolasi tidak mengganggu akses perawatan maupun batas beban struktur penopang.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: untuk $k=10\ \mathrm{W/(m\cdot K)}$ dan $\Delta T=100\ \mathrm{K}$, sapuan tebal menghasilkan fluks analitik $q''_{1\mathrm{D}} = 50000{,}0$ ($t=0{,}02\ \mathrm{m}$), $25000{,}0$ ($0{,}04\ \mathrm{m}$), $16666{,}7$ ($0{,}06\ \mathrm{m}$), $12500{,}0$ ($0{,}08\ \mathrm{m}$), dan $10000{,}0\ \mathrm{W/m^2}$ ($0{,}10\ \mathrm{m}$).</li>
    <li>Latihan: tentukan tebal optimal bila tambahan isolasi di atas $0{,}08\ \mathrm{m}$ hanya menurunkan rugi panas kurang dari $5\%$.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan finansial NPV/payback mendalam; fokus pada kurva kinerja termal hasil simulasi.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup blok studi kasus FDM/FVM sebelum memasuki pengantar FEM pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengubah ketebalan isolasi dalam model tanpa memperpanjang jarak batas luar/konveksi sesuai ketebalan baru.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 15: Pengantar Metode Elemen Hingga (FEM) dalam Perangkat Lunak</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan cara kerja konseptual FEM untuk konduksi panas di dalam perangkat lunak CAE komersial/terbuka agar pengguna tidak memperlakukannya sebagai kotak hitam.</p>

  <details>
  <summary><h3>A. Konsep Dasar: Elemen, Fungsi Bentuk, dan Bentuk Lemah</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara intuitif bagaimana FEM membagi geometri lengkung menjadi elemen segitiga/segiempat dan merakit sistem persamaan global.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Diskretisasi geometri menjadi elemen terbatas yang dihubungkan oleh simpul (node). Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Interpolasi temperatur di dalam elemen menggunakan fungsi bentuk (<em>shape functions</em>) linear atau kuadratik. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Perumusan bentuk lemah (Galerkin/variasional) menurunkan syarat orde turunan kedua menjadi orde pertama. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$T(x,y) \approx \sum_{k=1}^{n_e} N_k(x,y) T_k$ dengan $N_k$ fungsi bentuk lokal elemen dan $\sum N_k = 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Persamaan global elemen hingga tunak: $[K]\{T\} = \{F\}$, dengan $[K]$ matriks konduktansi termal global dan $\{F\}$ vektor beban kalor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: elemen segitiga linear 3-node (T3) menghasilkan gradien temperatur konstan di dalam tiap elemen, sedangkan elemen kuadratik 6-node (T6) menangkap profil melengkung jauh lebih akurat.</li>
    <li>Latihan: jelaskan mengapa elemen kuadratik membutuhkan lebih sedikit elemen dibanding elemen linear pada geometri berlubang lengkung.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan matriks kekakuan elemen struktural maupun formulasi tensor mekanika benda padat (milik rumpun Gambar Teknik, CAD, dan Simulasi).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perbandingan FDM/FVM/FEM dari Bab 1D.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap peningkatan orde elemen otomatis menghilangkan kesalahan definisi syarat batas.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Kualitas Mesh Tidak Terstruktur dan Daerah Kritis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai metrik kualitas elemen (<em>skewness</em>, <em>aspect ratio</em>, Jacobian) yang krusial dalam perangkat lunak FEM termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pemilihan ukuran elemen berdasarkan gradien temperatur: rapatkan elemen di sudut dalam, antarmuka tipis, dan sekitar sumber panas kecil. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Elemen sangat tipis atau sudut terlalu lancip/tumpul memperburuk kondisi matriks $[K]$.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Aspect ratio</em> ideal mendekati $1$; kualitas elemen terdistorsi parah menurunkan akurasi interpolasi fluks.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Aturan praktis perangkat lunak: minimal $3\text{--}4$ lapisan elemen melintasi ketebalan dinding tipis agar profil melengkung terwakili.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan tampilan kontur fluks halus vs terpotong-potong pada daerah sudut dalam L ketika hanya dipakai 1 elemen kasar melintasi tebal dinding.</li>
    <li>Latihan: susun daftar pemeriksaan kualitas mesh sebelum menekan tombol <em>Solve</em> di perangkat lunak FEM.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma optimasi mesh otomatis (<em>adaptive mesh refinement</em> lanjutan).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip kontrol diskretisasi Bab 3 ke mesh tak terstruktur.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menekan tombol <em>default auto-mesh</em> tanpa memeriksa apakah lapisan isolasi tipis hanya diberi satu lapis elemen.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Pemetaan Kondisi Batas pada Model FEM Termal</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan kondisi batas suhu, fluks, konveksi, radiasi, dan resistansi kontak secara tepat di antarmuka perangkat lunak.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada bentuk lemah FEM, batas fluks nol (adiabatik/simetri) muncul sebagai kondisi batas alami (<em>natural BC</em>) secara otomatis bila permukaan tidak diberi batas apa pun. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Batas konveksi menambahkan kontribusi matriks dan vektor beban pada sisi elemen tepi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Essential BC</em> (Dirichlet/suhu ditetapkan) vs <em>Natural BC</em> (Neumann/fluks dan Robin/konveksi).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pengecekan unit sistem wajib: banyak paket CAD/CAE menggunakan $\mathrm{mm}$ untuk geometri namun $\mathrm{W/(m\cdot K)}$ untuk sifat material—pastikan konsistensi konversi internal.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memeriksa keseimbangan total beban panas (<em>heat flow reaction probe</em>) di seluruh permukaan berkonveksi dan isotermal setelah solusi selesai.</li>
    <li>Latihan: identifikasi akibat yang terjadi bila pengguna lupa memberi batas apa pun pada permukaan luar yang seharusnya terpapar udara ruang (menjadi adiabatik!).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfokus pada batas perpindahan kalor konduksi murni, bukan antarmuka FSI/CFD.</p>

  <h4>Keterkaitan</h4>
  <p>Setara secara fisis dengan Bab 5 (Dirichlet, Neumann, Robin) pada FDM.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyalin nilai fluks dalam $\mathrm{W}$ ke kotak masukan fluks spesifik ($\mathrm{W/m^2}$) tanpa membagi luas permukaan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Pasca-Pemrosesan: Kontur Temperatur vs Diskontinuitas Fluks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami mengapa kontur temperatur FEM selalu kontinu sementara fluks kalor antar elemen dapat tampak berundak jika mesh terlalu kasar.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Temperatur kontinu di simpul elemen, namun turunannya ($\nabla T$) bersifat diskontinu melintasi batas elemen pada elemen linear. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Perangkat lunak melakukan <em>nodal averaging</em> (perataan) agar tampilan grafik fluks terlihat halus — selalu periksa nilai tanpa perataan untuk menilai kecukupan mesh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lompatan fluks antar elemen bertetangga merupakan indikator visual langsung daerah yang membutuhkan penghalusan mesh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Uji kewajaran: integralkan fluks total pada seluruh batas masuk dan batas keluar; pastikan selisihnya $\lt 0{,}5\%$ dari total kalor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: memeriksa peta warna fluks tanpa perataan (<em>unaveraged</em>) pada sudut dalam untuk menemukan daerah yang masih kurang halus.</li>
    <li>Latihan: bandingkan hasil probe suhu di titik tunggal (sensitif terhadap mesh) terhadap suhu rata-rata permukaan atau total laju kalor.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrosesan visualisasi ilmiah lanjutan seperti <em>streamline</em> vektor 3-D.</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan Bab 16 tentang verifikasi solusi dan Bab 18 tentang keterbatasan perangkat lunak.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Hanya mengandalkan gambar kontur warna indah (<em>rainbow plot</em>) tanpa memeriksa angka reaksi kalor total.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Kaitan Konduksi FEM dengan Analisis Termomekanik</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas peran konduksi termal sebagai masukan beban temperatur menuju analisis tegangan termal pada cabang Perancangan Mekanikal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Alur kopling satu arah (<em>one-way coupled</em>): simulasi termal menghasilkan medan $T(x,y,z)$ yang kemudian diekspor sebagai beban regangan termal $\alpha_T(T - T_{\mathrm{ref}})$ pada FEA struktur. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
    <li>Perbedaan batas disiplin: buku ini berhenti pada keakuratan medan temperatur dan laju kalor; perhitungan tegangan/deformasi milik rumpun Gambar Teknik, CAD, dan Simulasi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$\alpha_T$ koefisien muai termal linear ($\mathrm{K^{-1}}$); $T_{\mathrm{ref}}$ temperatur bebas tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kesalahan pada medan temperatur langsung terbawa ke tegangan termal; verifikasi termal wajib tuntas sebelum mengekspor ke solver mekanik.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menunjukkan bagaimana ketidakakuratan temperatur $20^\circ\mathrm{C}$ di flens pipa panas dapat mengubah estimasi tegangan termal secara berarti.</li>
    <li>Latihan: sebutkan dua persyaratan kualitas yang wajib dipenuhi berkas hasil simulasi termal sebelum diserahkan ke tim tegangan struktur.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis tegangan, regangan, maupun kriteria luluh von Mises.</p>

  <h4>Keterkaitan</h4>
  <p>Menegaskan batas cakupan yang ditetapkan di awal buku terhadap rumpun FEA terstruktur.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melakukan ekspor temperatur dari mesh kasar tanpa memverifikasi konvergensi termal terlebih dahulu.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 16: Verifikasi Solusi Numerik vs Analitik dan Estimasi GCI</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan protokol profesional verifikasi kode dan verifikasi solusi mengacu ASME V&V 20-2009, termasuk perhitungan Grid Convergence Index (GCI) untuk mengkuantifikasi ketidakpastian numerik.</p>

  <details>
  <summary><h3>A. Membedakan Verifikasi Kode, Verifikasi Solusi, dan Validasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendefinisikan ketiga konsep kunci V&V secara tepat sesuai terminologi standar ASME V&V 20-2009.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Verifikasi Kode: memastikan kode menyelesaikan persamaan matematis tanpa bug (dibandingkan terhadap solusi analitik atau MMS). Sumber: ASME V&amp;V 20-2009.</li>
    <li>Verifikasi Solusi: mengestimasi ketidakpastian numerik (galat diskretisasi dan iterasi) pada kasus aplikasi tertentu. Sumber: ASME V&amp;V 20-2009.</li>
    <li>Validasi: memastikan seberapa akurat model matematis merepresentasikan realitas fisis eksperimen. Sumber: ASME V&amp;V 20-2009.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pertanyaan kunci — Verifikasi: <em>Are we solving the equations right?</em> Validasi: <em>Are we solving the right equations?</em></p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Urutan kerja wajib: Verifikasi Kode $\to$ Verifikasi Solusi $\to$ Validasi Model terhadap data uji.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mencocokkan kode konduksi 1-D dengan pembangkitan panas (Bab 4B) terhadap solusi parabola eksak merupakan Verifikasi Kode.</li>
    <li>Latihan: klasifikasikan tiga aktivitas berikut ke dalam verifikasi kode, verifikasi solusi, atau validasi: membandingkan hasil simulasi dengan termokopel, menguji 3 tingkat kerapatan mesh, memeriksa orde konvergensi pada solusi Bessel.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Pembahasan fokus pada verifikasi numerik; perancangan eksperimen laboratorium dan ketidakpastian sensor tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi payung penjaminan mutu bagi seluruh perhitungan numerik di Bab 1–15.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengklaim simulasi telah tervalidasi padahal hanya membandingkan dua hasil perangkat lunak tanpa data fisis.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Protokol Tolok Ukur Analitik dan Pengujian Kode</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang paket uji (<em>benchmark suite</em>) berurutan dari kasus sederhana hingga kompleks untuk menemukan kesalahan pemrograman sejak dini.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji 1 (solusi konstan/isotermal): semua batas bernilai $T_0$ harus menghasilkan $T=T_0$ hingga presisi mesin. Sumber: Patankar (1980), Bab 7.</li>
    <li>Uji 2 (solusi linear 1-D) dan Uji 3 (solusi parabola dengan $\dot{q}$): mengonfirmasi suku sumber dan indeks batas. Sumber: Özişik et al. (2017), Bab 2.</li>
    <li>Uji 4 (pemisahan variabel 2-D Laplace atau silinder logaritmik) dan Uji 5 (konservasi energi global). Sumber: Bergman et al. (2018), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Galat norma maksimum $L_\infty = \max_{i,j}|T_{\mathrm{num}}-T_{\mathrm{eksak}}|$ dan galat norma $L_2 = \sqrt{\frac{1}{N}\sum(T_{\mathrm{num}}-T_{\mathrm{eksak}})^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Target uji solusi konstan (presisi <em>float64</em>): $L_\infty \lt 10^{-12}\ \mathrm{K}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: bila kode konduksi 1-D dengan $\dot{q}=10^6\ \mathrm{W/m^3}$ (Bab 4B) tidak menghasilkan $T_{\mathrm{tengah}} = 162{,}5000^\circ\mathrm{C}$ dengan galat mendekati nol, segera periksa tanda ruas kanan atau pembagi $\Delta x^2$.</li>
    <li>Latihan: tambahkan pengujian simetri cermin (membalik batas kiri dan kanan harus menghasilkan profil cermin yang identik).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas <em>Method of Manufactured Solutions</em> (MMS) simbolik multivariat secara mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menyediakan mekanisme pengendalian mutu bagi skrip mandiri maupun simulasi perangkat lunak.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung mensimulasikan geometri multi-material rumit tanpa lulus uji konstan dan uji 1-D terlebih dahulu.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Ekstrapolasi Richardson dan Grid Convergence Index (GCI)</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung orde konvergensi teramati $p_{\mathrm{obs}}$, nilai ekstrapolasi Richardson $f_{\mathrm{ext}}$, dan ketidakpastian diskretisasi $\mathrm{GCI}_{\mathrm{fine}}$ dari tiga tingkat grid.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prosedur standar tiga grid berurutan (halus $f_1$, sedang $f_2$, kasar $f_3$) dengan rasio penghalusan seragam $r \ge 1{,}3$. Sumber: ASME V&amp;V 20-2009.</li>
    <li>Faktor keamanan $F_s = 1{,}25$ untuk perbandingan tiga grid dan $F_s = 3{,}0$ bila hanya dua grid. Sumber: ASME V&amp;V 20-2009.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>$f_1$ solusi grid halus, $f_2$ sedang, $f_3$ kasar; $\varepsilon_{21} = f_2 - f_1$; $\varepsilon_{32} = f_3 - f_2$; $r = h_2/h_1 = h_3/h_2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Orde konvergensi teramati: $p_{\mathrm{obs}} = \frac{\ln|\varepsilon_{32}/\varepsilon_{21}|}{\ln r}$.</li>
    <li>Ekstrapolasi Richardson: $f_{\mathrm{ext}} = f_1 + \frac{f_1 - f_2}{r^{p_{\mathrm{obs}}} - 1}$.</li>
    <li>Galat relatif hampiran dan GCI halus: $e_a^{21} = \left|\frac{f_1 - f_2}{f_1}\right|$, $\mathrm{GCI}_{\mathrm{fine}}^{21} = \frac{F_s\,e_a^{21}}{r^{p_{\mathrm{obs}}} - 1}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi (ASME V&amp;V 20-2009): dengan rasio $r = 2{,}0$ pada kuantitas titik tengah ($f_1 = 64{,}980^\circ\mathrm{C}$, $f_2 = 64{,}920^\circ\mathrm{C}$, $f_3 = 64{,}680^\circ\mathrm{C}$), diperoleh $\varepsilon_{21} = -0{,}060$, $\varepsilon_{32} = -0{,}240$, $p_{\mathrm{obs}} = 2{,}0000$, $f_{\mathrm{ext}} = 65{,}0000^\circ\mathrm{C}$, $e_a^{21} = 0{,}0923\%$, dan $\mathrm{GCI}_{\mathrm{fine}} = 0{,}0385\%$.</li>
    <li>Latihan: hitung ulang $\mathrm{GCI}_{\mathrm{fine}}$ jika faktor keamanan dinaikkan ke $F_s = 3{,}0$ karena hanya memiliki dua grid.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Rumus orde tertutup berlaku bila rasio penghalusan seragam $r_{21} = r_{32} = r$ dan solusi berada di rentang asimtotik monoton.</p>

  <h4>Keterkaitan</h4>
  <p>Kuantifikasi formal dari studi independensi grid yang diperkenalkan sejak Bab 1B dan Bab 12F.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menerapkan GCI ketika $\varepsilon_{32}/\varepsilon_{21} \lt 0$ (konvergensi osilatif) tanpa menyelidiki penyebab ketidakmonotonan.</li>
    <li>Menganggap selisih $f_1 - f_2$ kecil saja sudah cukup tanpa memperhitungkan faktor pembagi $r^p - 1$ (yang bisa besar bila $r$ terlalu dekat $1$).</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan Neraca Energi Global sebagai Uji Kewajaran</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa hukum pertama termodinamika pada domain simulasi sebagai pengujian cepat yang independen dari solusi analitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kondisi tunak, total kalor masuk ditambah pembangkitan internal wajib tepat sama dengan total kalor keluar. Sumber: Patankar (1980), Bab 7.</li>
    <li>Pada kondisi transien, integral fluks batas sepanjang waktu wajib sama dengan perubahan energi internal tersimpan. Sumber: Bergman et al. (2018), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakseimbangan energi relatif $\epsilon_{\mathrm{energi}} = \frac{|Q_{\mathrm{masuk}} + Q_{\mathrm{gen}} - Q_{\mathrm{keluar}}|}{\max(|Q_{\mathrm{masuk}}|, |Q_{\mathrm{gen}}|, |Q_{\mathrm{keluar}}|) } \times 100\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Kriteria penerimaan praktis: $\epsilon_{\mathrm{energi}} \lt 1\%$ untuk hasil FEM/FDM rekayasa awal dan $\lt 0{,}01\%$ untuk kode FVM terkonvergensi penuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menghitung $Q_{\mathrm{masuk}}$ dan $Q_{\mathrm{keluar}}$ dari empat sisi pelat 2-D setelah iterasi Gauss-Seidel selesai; bila selisih masih $8\%$, kemungkinan iterasi berhenti terlalu cepat atau salah rumus node sudut.</li>
    <li>Latihan: buat fungsi Python pasca-proses yang otomatis mencetak tabel neraca energi per sisi batas.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bila neraca energi nol, masih mungkin terjadi salah sifat material ($k$); uji ini merupakan syarat perlu bukan syarat cukup.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi fluks Bab 4E dan FVM Bab 9E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Melewatkan pengecekan neraca energi karena terlalu percaya pada hasil solver iteratif.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Pelaporan Hasil Numerik yang Transparan dan Dapat Direproduksi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun tabel metadata verifikasi ringkas agar setiap hasil simulasi dapat diaudit, ditinjau sejawat, dan direproduksi ulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen laporan minimum: geometri, asumsi penyederhanaan, sifat material + sumbernya, jenis BC, ukuran grid/elemen, kriteria berhenti iterasi, neraca energi, dan nilai GCI. Sumber: ASME V&amp;V 20-2009.</li>
    <li>Pencantuman angka signifikan yang selaras dengan tingkat ketidakpastian GCI (hindari melaporkan $64{,}9817293^\circ\mathrm{C}$ ketika ketidakpastian $\pm 0{,}5^\circ\mathrm{C}$). Sumber: ASME V&amp;V 20-2009.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelaporan ketidakpastian numerik: $f_1 \pm U_{\mathrm{num}}$ dengan $U_{\mathrm{num}} = \mathrm{GCI}_{\mathrm{fine}} \cdot |f_1|$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Contoh pelaporan tepat: untuk $f_1 = 64{,}980^\circ\mathrm{C}$ dan $\mathrm{GCI}_{\mathrm{fine}} = 0{,}0385\%$, $U_{\mathrm{num}} = \pm 0{,}025^\circ\mathrm{C}$, sehingga suhu node tengah dilaporkan sebagai $64{,}98 \pm 0{,}03^\circ\mathrm{C}$.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: merangkum semua informasi verifikasi kode dan simulasi sudut isolasi Bab 14 ke dalam satu lembar dokumentasi teknik.</li>
    <li>Latihan: audit sebuah laporan simulasi singkat dan tandai informasi verifikasi yang hilang.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada dokumentasi teknis internal tim rekayasa.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup disiplin V&V sebelum membahas studi galat (Bab 17) dan batas perangkat lunak (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyajikan angka suhu dengan 6 angka di belakang koma tanpa menyertakan ketidakpastian grid ataupun toleransi iterasi.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 17: Diagnosis Kesalahan dan Anomali dalam Simulasi Konduksi</h2></summary>

<p><strong>Catatan:</strong> Bab ini bertindak sebagai buku panduan pemecahan masalah (troubleshooting) untuk mendeteksi akar penyebab divergensi, osilasi, hasil tak fisis, atau salah fluks pada program maupun perangkat lunak.</p>

  <details>
  <summary><h3>A. Gejala Divergensi (NaN / Inf) dan Solusi Cepat</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi akar penyebab munculnya nilai `NaN` atau `Inf` dalam skrip numerik dan menerapkan langkah perbaikan sistematis.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab umum transien eksplisit: pelanggaran batas kestabilan $\mathrm{Fo}$ (termasuk di node konveksi/sudut). Sumber: Bergman et al. (2018), Bab 5.</li>
    <li>Penyebab umum tunak iteratif: tanda koefisien salah (merusak dominasi diagonal), pembagian nol di $r=0$, atau $\omega \ge 2$ pada SOR. Sumber: Özişik et al. (2017), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Divergensi terdeteksi saat $\|T^{(k)}\|_\infty$ tumbuh eksponensial atau muncul `NaN`/`Inf`.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Daftar periksa 4 langkah: (1) cetak nilai $\mathrm{Fo}$ dan $\mathrm{Bi}_m$ semua node; (2) periksa pembagi nol ($r=0$, $\Delta x=0$); (3) periksa tanda diagonal utama; (4) turunkan $\omega$ ke $0{,}8$ atau $\Delta t$ separuh.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: melacak penyebab ledakan suhu pada langkah ke-12 simulasi transien pelat baja berkonveksi kuat yang ternyata memiliki $\mathrm{Fo} = 0{,}49$ melebihi batas batas konveksi $0{,}4737$.</li>
    <li>Latihan: simulasikan sengaja kesalahan $\omega = 2{,}05$ pada SOR dan amati profil pertumbuhan galat.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada debugging skrip Python/MATLAB konduksi pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan kriteria kestabilan dari Bab 6, 7, 8, 10, dan 12.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Langsung menyalahkan ketidakcukupan memori komputer saat penyebab sebenarnya adalah satu kesalahan tanda di node batas.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Osilasi Non-Fisis dan Pelanggaran Prinsip Maksimum</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendeteksi kapan medan temperatur menunjukkan puncak/lembah palsu (<em>overshoot/undershoot</em>) di luar rentang suhu batas.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip maksimum untuk Laplace tanpa pembangkitan panas: temperatur interior tidak boleh melebihi $T_{\max}$ batas maupun turun di bawah $T_{\min}$ batas. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Penyebab transien: langkah waktu Crank-Nicolson terlalu besar ($\mathrm{Fo} \gt 0{,}5$) saat lonjakan batas awal. Sumber: Özişik et al. (2017), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Undershoot</em>: $T_{\mathrm{num}} \lt \min(T_{\mathrm{batas}}, T_{\mathrm{awal}})$ tanpa adanya pendinginan internal negatif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pengujian cepat: jalankan `assert T.min() >= T_batas_min - 1e-9` dan `assert T.max() <= T_batas_max + 1e-9` untuk kasus tanpa sumber kalor.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: dinding $100^\circ\mathrm{C}$ dicelup ke fluida $20^\circ\mathrm{C}$ namun node ke-2 sempat terbaca $18{,}4^\circ\mathrm{C}$ pada langkah pertama Crank-Nicolson dengan $\mathrm{Fo}=4$ — perbaiki dengan memperkecil $\Delta t$ atau 2 langkah awal BTCS.</li>
    <li>Latihan: jelaskan mengapa kemunculan suhu negatif palsu saat radiasi aktif bisa langsung membunuh solver dengan `NaN`.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Bila terdapat pembangkitan panas ($\dot{q} \gt 0$), maksimum memang boleh berada di interior.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan analisis faktor amplifikasi Bab 12C ke gejala praktis.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memotong nilai suhu ekstrem menggunakan `np.clip` secara paksa untuk menyembunyikan masalah diskretisasi.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Galat Akibat Konduktivitas Rata-Rata Aritmetika di Antarmuka</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mendiagnosis lompatan suhu tak masuk akal pada dinding komposit dua lapis akibat salah perataan sifat material.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada dinding baja–isolasi, profil temperatur seharusnya hampir datar di baja dan turun curam di isolasi. Sumber: Patankar (1980), Bab 4.</li>
    <li>Bila penurunan suhu di sisi isolasi tampak terlalu landai dan rugi panas melambung jauh di atas hitung tangan, periksa rumus $k_e$ antarmuka. Sumber: Patankar (1980), Bab 4.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kontras konduktivitas $\gamma = k_{\mathrm{tinggi}} / k_{\mathrm{rendah}}$ (baja/isolasi $\approx 1125$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Perbandingan ekstrem: aritmetika memberi $k_e \approx k_{\mathrm{tinggi}}/2$, sedangkan harmonik memberi $k_e \approx 2 k_{\mathrm{rendah}}$ (berbeda ratusan kali!).</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh terverifikasi: pada antarmuka tembaga ($k_1=400\ \mathrm{W/(m\cdot K)}$) dan beton ($k_2=1{,}4\ \mathrm{W/(m\cdot K)}$), rata-rata aritmetika memberi $200{,}70\ \mathrm{W/(m\cdot K)}$ sedangkan rata-rata harmonik yang benar adalah $2{,}7902\ \mathrm{W/(m\cdot K)}$ (kesalahan melebih-lebihkan konduktansi sebesar $\approx 71{,}9\times$).</li>
    <li>Latihan: audit potongan kode antarmuka material dan ganti `(k[i]+k[i+1])/2` menjadi rata-rata harmonik.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Fokus pada arah aliran tegak lurus antarmuka (susunan seri).</p>

  <h4>Keterkaitan</h4>
  <p>Menguji ulang penerapan Bab 3C dan Bab 9A.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap rata-rata aritmetika cukup dekat ketika dua material memiliki beda konduktivitas lebih dari faktor $5$.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Perangkap Satuan, Tanda, dan Pemrograman Indeks</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali empat kesalahan implementasi klasik paling sering muncul dalam kode numerik perpindahan kalor buatan sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Kesalahan satuan: $\mathrm{mm}$ vs $\mathrm{m}$, $\mathrm{kW}$ vs $\mathrm{W}$, dan Celsius vs Kelvin pada radiasi. Sumber: Bergman et al. (2018), Bab 1.</li>
    <li>Kesalahan indeks: <em>off-by-one error</em>, tertukar baris-kolom $(i,j)$ vs $(j,i)$, atau referensi larik yang sama (<em>aliasing</em> `T_new = T_old` tanpa `.copy()`). Sumber: Patankar (1980), Bab 7.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Aliasing</em> di Python: penugasan `T_new = T_old` hanya menyalin pointer memori, bukan nilai elemen larik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Praktik pencegahan: selalu gunakan `.copy()` pada larik waktu baru, sertakan komentar satuan SI pada setiap variabel fisika, dan buat unit test dimensi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan kesalahan fatal `T_new = T_old` yang secara tak sengaja mengubah skema FTCS menjadi Gauss-Seidel semu bergantung arah sapuan.</li>
    <li>Latihan: periksa cuplikan kode 15 baris yang memuat 3 bug sengaja (satuan $\mathrm{cm}$, tanda konveksi, dan aliasing) dan perbaiki seluruhnya.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Berlaku pada bahasa pemrograman numerik populer (Python/NumPy, MATLAB, Julia).</p>

  <h4>Keterkaitan</h4>
  <p>Mengingat standar disiplin Bab 1E.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menguji kode hanya pada grid persegi simetris di mana bug tertukar indeks `nx` dan `ny` tidak terlihat!</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Tabel Diagnostik Cepat Berdasarkan Gejala</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur diagnostik cepat untuk memetakan gejala numerik langsung ke dugaan penyebab dan tindakan koreksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistematika pemetaan: Gejala $\to$ Uji Cepat $\to$ Akar Masalah $\to$ Perbaikan. Sumber: Özişik et al. (2017), Bab 5.</li>
    <li>Pengujian grid tak persegi ($N_x \ne N_y$) dan sifat tak simetris sengaja mengungkap bug tersembunyi.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Uji stres diagnostik: jalankan kode pada kasus asimetris ($L_x \ne L_y$, $T_{\mathrm{kiri}} \ne T_{\mathrm{kanan}}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Pola umum: hasil nol semua $\to$ lupa syarat batas; naik tak hingga $\to$ melanggar $\mathrm{Fo}_{\max}$ atau salah tanda; fluks meleset faktor 2 $\to$ lupa faktor setengah sel batas; simetri patah $\to$ bug urutan indeks.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menggunakan tabel diagnostik untuk memisahkan masalah toleransi iterasi terlalu longgar dari kesalahan perumusan node sudut.</li>
    <li>Latihan: buat alur diagnostik untuk kasus temperatur tunak yang tidak pernah mencapai kondisi konvergen setelah 50.000 iterasi.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Panduan ringkas tingkat pemula–menengah.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 16 sebelum bab penutup keterbatasan perangkat lunak (Bab 18).</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Mengubah lima parameter sekaligus saat debugging sehingga tidak pernah tahu perubahan mana yang memperbaiki masalah.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Bab 18: Keterbatasan Perangkat Lunak dan Etika Keputusan Teknik</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini mengulas secara jujur apa yang tidak dapat diselesaikan oleh solver konduksi murni, kapan harus melompat ke CFD atau pengujian eksperimen, serta etika pelaporan rekayasa.</p>

  <details>
  <summary><h3>A. Batas Fisik Konduksi Murni vs Konveksi dan CFD</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan kapan asumsi koefisien konveksi konstan $h$ gagal dan insinyur wajib beralih ke pemodelan aliran fluida terkopel (CFD).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perangkat lunak konduksi mengasumsikan nilai $h$ dan $T_\infty$ pada batas diketahui di muka. Sumber: Bergman et al. (2018), Bab 1.</li>
    <li>Pada geometri rongga sempit, sirip rapat, atau aliran turbulen kompleks, $h$ berubah drastis terhadap posisi dan hanya dapat ditentukan dari korelasi empiris atau CFD. Sumber: Çengel &amp; Ghajar (2020), Bab 5.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas disiplin seri: pemodelan CFD dan turbulensi dibahas pada <strong>Buku 12</strong> (cabang Konversi Energi dan Termofluida).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Aturan kepekaan batas: bila perubahan $h$ sebesar $\pm 30\%$ mengubah suhu puncak desain melampaui batas aman, evaluasi $h$ lebih teliti (korelasi lanjutan/CFD/uji fisik) mutlak diperlukan.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menganalisis pendinginan kotak elektronik tertutup di mana menebak $h=10\ \mathrm{W/(m^2\cdot K)}$ seragam menghasilkan galat suhu puluhan derajat dibanding simulasi konveksi alami terkopel.</li>
    <li>Latihan: identifikasi dua kasus nyata di industri yang memerlukan perpindahan dari model konduksi murni ke CHT (<em>Conjugate Heat Transfer</em>).</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perumusan persamaan Navier-Stokes maupun model turbulensi $k$-$\varepsilon$/$k$-$\omega$.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan secara jelas batas cakupan buku ini dengan Buku 12 (CFD) dan buku manajemen termal elektronik.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memoles mesh konduksi hingga jutaan elemen sementara nilai $h$ yang dimasukkan hanyalah tebakan kasar.</li>
  </ul>

  </details>

  <details>
  <summary><h3>B. Ketidakpastian Data Masukan Material dan Kondisi Operasi</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyadari bahwa ketelitian simulasi numerik tidak pernah melampaui ketelitian data masukan sifat termal dan kondisi batas (<em>garbage in, garbage out</em>).</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi data buku pegangan: nilai $k$ isolasi komersial berubah akibat kepadatan, penuaan, dan penyerapan kelembapan ($\pm 10\text{--}20\%$). Sumber: Bergman et al. (2018), Lampiran A.</li>
    <li>Ketidakpastian resistansi kontak termal $R''_{t,c}$ bergantung pada tekanan jepit dan kekasaran permukaan. Sumber: Çengel &amp; Ghajar (2020), Bab 3.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Analisis sensitivitas lokal: $S_p = \frac{\partial T}{\partial p}\cdot \frac{p}{T}$ mengukur seberapa peka keluaran terhadap parameter masukan $p$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Rentang kasus ekstrem (<em>bounding analysis</em>): jalankan skenario terbaik ($k_{\min}, h_{\max}$) dan terburuk ($k_{\max}, h_{\min}$) untuk mengapit hasil desain.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menunjukkan bahwa ketidakpastian GCI numerik sebesar $0{,}04\%$ jauh lebih kecil dibandingkan ketidakpastian suhu lingkungan maupun nilai $h$ ($\sim 15\%$).</li>
    <li>Latihan: lakukan analisis sensitivitas dua titik ($\pm 20\%$) terhadap konduktivitas isolasi pada studi kasus Bab 14.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas simulasi stokastik Monte Carlo penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menempatkan ketidakpastian numerik Bab 16 dalam proporsi yang tepat terhadap ketidakpastian fisis.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menganggap galat simulasi sudah $0\%$ hanya karena $\mathrm{GCI} \lt 0{,}1\%$ padahal resistansi kontak antarmuka diabaikan.</li>
  </ul>

  </details>

  <details>
  <summary><h3>C. Fenomena Fisik di Luar Cakupan Model Konduksi Dasar</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali gejala fisis seperti perubahan fasa laten, radiasi dalam media tembus cahaya, dan panas non-Fourier pada pulsa ultrasingkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Perubahan fasa (peleburan/pembekuan logam): membutuhkan formulasi entalpi atau pelacakan batas bergerak Stefan. Sumber: Özişik et al. (2017), Bab 10.</li>
    <li>Radiasi internal pada kaca/keramik suhu tinggi serta efek non-Fourier pada skala waktu pikodetik/nanodetik. Sumber: Özişik et al. (2017), Bab 1.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas Fourier klasik: sah pada skala ruang jauh di atas lintasan bebas rata-rata pembawa panas ($\gg \mathrm{nm}$) dan waktu jauh di atas waktu relaksasi termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Jika muncul dataran suhu konstan akibat panas laten (mis. pembekuan air pada $0^\circ\mathrm{C}$), hentikan model $c_p$ konstan dan beralih ke pemodelan perubahan fasa.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: mengapa simulasi pembekuan beton/air dengan model konduksi linear biasa sangat keliru memprediksi waktu pembekuan inti.</li>
    <li>Latihan: sebutkan tiga aplikasi rekayasa yang mewajibkan fitur model melampaui buku pengantar ini.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya mengidentifikasi batas berlakunya model konduksi Fourier pengantar.</p>

  <h4>Keterkaitan</h4>
  <p>Menjaga kejujuran ilmiah dan batas cakupan seri buku.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Memakai model konduksi padat sederhana untuk memprediksi titik leleh pada proses pengelasan tanpa memasukkan panas laten maupun aliran kolam cair.</li>
  </ul>

  </details>

  <details>
  <summary><h3>D. Bahaya Kotak Hitam dan Keterbatasan Optimasi Mesh Otomatis</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa ketergantungan penuh pada otomatisasi perangkat lunak tanpa pemahaman fundamental berisiko memicu kesalahan desain serius.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Solver otomatis tetap membutuhkan penilaian insinyur untuk mengecek apakah asumsi dimensi, simetri, batas, dan konvergensi sudah benar. Sumber: ASME V&amp;V 20-2009.</li>
    <li>Keterbatasan optimasi mesh otomatis: algoritma adaptif sering hanya menghaluskan area sesuai indikator matematis lokal sambil mengabaikan kuantitas desain yang sebenarnya diinginkan insinyur.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Engineering judgment</em>: kemampuan memvalidasi hasil komputer menggunakan estimasi tangan (<em>order-of-magnitude check</em>) dan intuisi fisis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Prinsip emas insinyur komputasi: jangan pernah mempercayai hasil simulasi yang belum Anda perkirakan kisaran jawabannya secara analitik terlebih dahulu.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: membandingkan kasus di mana seorang insinyur langsung mendeteksi salah satuan $1000\times$ pada laporan CAE karena fluks panas keluarnya jauh melampaui estimasi 1-D sederhana.</li>
    <li>Latihan: tuliskan 5 pertanyaan audit kritis yang harus diajukan seorang peninjau sebelum menyetujui hasil simulasi termal tim lain.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemrograman algoritma optimasi mesh otomatis maupun kecerdasan buatan surrogat.</p>

  <h4>Keterkaitan</h4>
  <p>Merangkum tujuan akhir buku: mencetak pengguna simulasi yang kritis dan paham prinsip dasar.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menyalin keluaran perangkat lunak langsung ke spesifikasi pabrik tanpa verifikasi silang terhadap model analitik sederhana.</li>
  </ul>

  </details>

  <details>
  <summary><h3>E. Peta Lanjut Belajar dan Tanggung Jawab Profesional</h3></summary>

  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun peta jalan pengembangan kompetensi pembaca ke topik lanjutan serta menegaskan tanggung jawab keselamatan dalam desain termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah lanjut terstruktur: (1) FVM multi-fisika dan CFD (Buku 12); (2) FEA termomekanik (rumpun Gambar Teknik, CAD, dan Simulasi); (3) masalah inversi dan estimasi sifat; (4) perpindahan kalor radiasi partisipatif &amp; perubahan fasa. Sumber: Özişik et al. (2017), Bab 10–13.</li>
    <li>Etika keselamatan desain: margin keamanan konservatif pada batas suhu material, pencegahan kebakaran, dan perlindungan luka bakar sentuh.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Margin keselamatan termal: selisih terencana antara suhu operasi prediksi maksimum ($T_{\max,\mathrm{pred}} + U_{\mathrm{total}}$) dan suhu izin material.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ul>
    <li>Dokumentasi akhir proyek harus mencakup asumsi batas, verifikasi GCI, neraca energi, ketidakpastian parameter, dan rekomendasi pengujian fisik bila risiko tinggi.</li>
  </ul>

  <h4>Contoh &amp; latihan</h4>
  <ul>
    <li>Contoh: menyusun peta transisi belajar dari skrip Python FDM 1-D/2-D di buku ini menuju penggunaan paket simulasi terbuka/komersial secara bertanggung jawab.</li>
    <li>Latihan: susun daftar periksa penutupan proyek analisis konduksi numerik untuk keperluan arsip mutu rekayasa.</li>
  </ul>

  <h4>Batas Cakupan</h4>
  <p>Hanya berfungsi sebagai peta jalan konseptual dan penutup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh rangkaian 18 bab dengan sintesis kompetensi dan tanggung jawab profesional.</p>

  <h4>Kesalahan umum</h4>
  <ul>
    <li>Menghilangkan margin keselamatan hanya karena hasil simulasi komputer tampak memiliki angka desimal yang sangat presisi.</li>
  </ul>

  </details>

</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<ul>
  <li>Bergman, T. L., Lavine, A. S., Incropera, F. P., &amp; DeWitt, D. P. (2018). <em>Fundamentals of Heat and Mass Transfer</em> (ed. ke-8). Hoboken, NJ: John Wiley &amp; Sons. ISBN 978-1-119-35388-1.</li>
  <li>Çengel, Y. A., &amp; Ghajar, A. J. (2020). <em>Heat and Mass Transfer: Fundamentals &amp; Applications</em> (ed. ke-6, SI Units). New York: McGraw-Hill Education. ISBN 978-1-260-57000-7 (edisi Asia SI: ISBN 978-981-315-896-2).</li>
  <li>Patankar, S. V. (1980). <em>Numerical Heat Transfer and Fluid Flow</em>. Washington, DC / Boca Raton, FL: Hemisphere Publishing Corporation / CRC Press (Taylor &amp; Francis). ISBN 978-0-89116-522-4 (e-book: ISBN 978-1-315-27513-0).</li>
  <li>Özişik, M. N., Orlande, H. R. B., Colaço, M. J., &amp; Cotta, R. M. (2017). <em>Finite Difference Methods in Heat Transfer</em> (ed. ke-2). Boca Raton, FL: CRC Press (Taylor &amp; Francis). ISBN 978-1-4822-4345-1.</li>
  <li>ASME V&amp;V 20-2009. <em>Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer</em>. New York: American Society of Mechanical Engineers.</li>
</ul>
</details>

<h1>Penyimpanan Energi: Induktor Inti dan Transformator</h1>

<p><strong>Bidang:</strong> 03. FISIKA | <strong>Cabang:</strong> 02. Elektromagnetisme | <strong>Rumpun:</strong> Elektromagnetisme dalam Bahan Dielektrik dan Magnetik | <strong>Nomor / Berkas:</strong> No. 71 (Blueprint Buku 16.md)</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa sarjana fisika, teknik fisika, dan teknik elektro tingkat menengah–lanjut, serta praktisi rekayasa elektromagnetik dan elektronika daya yang menganalisis penyimpanan energi magnetik dalam induktor berinti dan transformator.</p>
<p><strong>Prasyarat:</strong> Persamaan Maxwell dan hukum Faraday (Buku 02), teorema Poynting dan energi medan elektromagnetik (Buku 08), klasifikasi bahan magnetik (Buku 13), serta kurva B–H dan rugi inti (Buku 14).</p>
<p><strong>Batas Cakupan:</strong> Energi di induktor ($\frac{1}{2}LI^2$, rapat energi $\int \mathbf{H}\cdot d\mathbf{B}$, dan ko-energi); rangkaian magnetik, reluktansi, dan peran celah udara (<em>air gap</em>); inti ferit versus laminasi baja silikon, inti serbuk, dan paduan amorf/nanokristalin; induktansi mutual, konvensi titik, dan fluks bocor; transformator ideal dan praktis; efek kulit, efek kedekatan Dowell, dan kawat Litz; efisiensi transformator daya; autotransformator versus isolasi; transien ($v = L\,di/dt$, <em>kickback</em>, dan <em>inrush current</em>); aplikasi <em>switching power supply</em> (buck, boost, flyback); konsep produk luas ($A_p$); serta pengukuran karakterisasi. TIDAK membahas ulang penurunan mikroskopis domain/histeresis dan pengujian Epstein (Buku 14), TIDAK membahas superkonduktor (Buku 15), TIDAK membahas studi kasus komparatif vendor penuh (Buku 17), TIDAK membahas analisis rangkaian AC fasor penuh (Buku 46 Elektromagnetisme), dan TIDAK membahas desain listrik/mekanik transformator jaringan lengkap (Bidang 04 KELISTRIKAN).</p>

<h2>Daftar Bab Buku 16</h2>
<ol>
  <li>Bab 1: Peta Penyimpanan Energi Magnetik dan Kedudukan Induktor (5 subbab)</li>
  <li>Bab 2: Energi Medan Magnetik dan Ko-energi pada Bahan Nonlinier (5 subbab)</li>
  <li>Bab 3: Rangkaian Magnetik, Reluktansi, dan Induktansi Diri (5 subbab)</li>
  <li>Bab 4: Celah Udara (Air Gap), Fluks Tepi (Fringing), dan Penyimpanan Energi (6 subbab)</li>
  <li>Bab 5: Perbandingan Inti Ferit, Baja Silikon, dan Inti Serbuk (Powder Core) (5 subbab)</li>
  <li>Bab 6: Induktansi Mutual, Koefisien Kopling, dan Rumus Neumann (5 subbab)</li>
  <li>Bab 7: Konvensi Titik (Dot Convention) dan Induktor Terkopel (5 subbab)</li>
  <li>Bab 8: Fluks Bocor (Leakage Flux) dan Induktansi Bocor pada Belitan (5 subbab)</li>
  <li>Bab 9: Transformator Ideal: Transfer Fluks dan Impedansi Pantulan (5 subbab)</li>
  <li>Bab 10: Transformator Praktis dan Rangkaian Ekuivalen (5 subbab)</li>
  <li>Bab 11: Efek Kulit, Efek Kedekatan Dowell, dan Kawat Litz (6 subbab)</li>
  <li>Bab 12: Neraca Rugi dan Efisiensi Induktor serta Transformator Daya (5 subbab)</li>
  <li>Bab 13: Autotransformator versus Transformator Isolasi Galvanik (5 subbab)</li>
  <li>Bab 14: Respons Transien (v = L di/dt), Kickback, dan Inrush Current (5 subbab)</li>
  <li>Bab 15: Induktor dalam Konverter Buck dan Boost (Volt-Second Balance) (5 subbab)</li>
  <li>Bab 16: Induktor Terkopel pada Konverter Flyback dan Snubber (5 subbab)</li>
  <li>Bab 17: Konsep Produk Luas (Ap) dan Batas Saturasi–Termal (5 subbab)</li>
  <li>Bab 18: Pengukuran Induktansi, Audit Energi, dan Batas Cakupan Lintas Buku (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Peta Penyimpanan Energi Magnetik dan Kedudukan Induktor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan bagaimana energi elektromagnetik disimpan di dalam medan magnetik induktor berinti dan ditransfer melalui transformator, sekaligus menegaskan batas cakupan terhadap Buku 13, 14, 15, 17, Buku 46, dan Bidang 04 KELISTRIKAN.</p>
  <details>
  <summary><h3>A. Mekanisme Penyimpanan Energi dalam Medan Magnetik Induktor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan asal fisis energi magnetik yang dikumpulkan sumber saat arus dinaikkan melawan ggl induksi diri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan ungkapan kerja sumber untuk membangun arus $I$ pada induktor linear hingga memperoleh $W = \frac{1}{2}LI^2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kerja listrik melawan ggl induksi Faraday $v = L\,di/dt$</li>
    <li>Integrasi daya sesaat $p(t) = v(t)i(t)$ dari $i=0$ ke $i=I$</li>
    <li>Lokasi penyimpanan energi pada ruang medan magnetik, bukan di dalam elektron kawat</li>
    <li>Analogi energi mekanik kinetik $\frac{1}{2}mv^2$ terhadap $\frac{1}{2}LI^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi diri $L$ ($\mathrm{H}$); arus $i(t)$ ($\mathrm{A}$); tegangan induksi $v(t)$ ($\mathrm{V}$); energi magnetik tersimpan $W_m$ ($\mathrm{J}$); tautan fluks $\lambda = N\Phi$ ($\mathrm{Wb\cdot lilit}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk induktor linear dengan $L$ konstan: $dW_m = p\,dt = i\,L\,di$, sehingga $W_m = \int_0^I L i\,di = \frac{1}{2}LI^2 = \frac{\lambda^2}{2L} = \frac{1}{2}\lambda I$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor linear $L = 2{,}0\,\mathrm{mH}$ dialiri arus tunak $I = 5{,}0\,\mathrm{A}$. Energinya $W_m = \frac{1}{2}(2{,}0\times 10^{-3})(5{,}0)^2 = 25\,\mathrm{mJ}$. Latihan: Berapa arus yang dibutuhkan agar induktor $L = 500\,\mu\mathrm{H}$ menyimpan $W_m = 10\,\mathrm{mJ}$? Jawaban: $I = \sqrt{2W_m/L} = \sqrt{0{,}020/(5\times 10^{-4})} = 6{,}32\,\mathrm{A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku untuk media linear (tanpa saturasi dan histeresis) serta mengabaikan rugi ohmik kawat.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: hukum Faraday dan persamaan Maxwell dari Buku 02 dan Buku 08. Berlanjut ke rapat energi lokal pada Bab 2. Sumber: Griffiths (2023); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi tersimpan secara fisik sebagai panas di dalam kawat tembaga atau pada muatan diam.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan Fungsi Induktor Penyimpan Energi dan Transformator</h3></summary>
  <p><strong>Catatan:</strong> Membedakan komponen yang menyimpan energi bersih per siklus (induktor) dari komponen yang mentransfer energi seketika (transformator).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan apakah suatu komponen magnetik berperan sebagai penyimpan energi, pengalih daya seketika, atau keduanya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induktor murni: fluks sefase dengan arus penggerak dan menyimpan $\frac{1}{2}LI^2$</li>
    <li>Transformator ideal: keseimbangan ampere-lilit ($N_1 i_1 = N_2 i_2$) sehingga energi bersih tersimpan nol</li>
    <li>Komponen hibrida seperti induktor terkopel pada konverter flyback</li>
    <li>Implikasi kebutuhan celah udara pada penyimpan energi dibanding inti tertutup pada transformator</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus magnetisasi $i_m$ ($\mathrm{A}$); jumlah lilitan primer $N_1$ dan sekunder $N_2$; energi transfer per siklus $E_{\text{tr}}$ ($\mathrm{J}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi dua langkah: (1) Periksa apakah arus mengalir serentak di primer dan sekunder dengan keseimbangan mmf $N_1 i_1 - N_2 i_2 \approx 0$; (2) Jika ya, inti bertindak sebagai transformator; jika mmf bersih disimpan saat salah satu belitan terputus, inti bertindak sebagai induktor penyimpan energi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator daya 50 Hz meneruskan $100\,\mathrm{W}$ terus-menerus ($2{,}0\,\mathrm{J}$ per siklus) namun energi magnetisasi intinya hanya $\sim 0{,}02\,\mathrm{J}$. Latihan: Pada konverter flyback yang mentransfer $50\,\mathrm{W}$ pada $f_s = 100\,\mathrm{kHz}$, berapa energi yang wajib disimpan inti per siklus? Jawaban: $W = P/f_s = 50/(10^5) = 0{,}50\,\mathrm{mJ}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kontrol umpan balik konverter daya secara elektronik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka pemilah antara Bab 3–5 (induktor) dan Bab 9–10 (transformator). Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ukuran inti transformator dengan kemampuan menyimpan energi DC, padahal transformator ideal dirancang tanpa penyimpanan energi besar.</p>
  </details>
  <details>
  <summary><h3>C. Besaran Makroskopis Fluks, Kerapatan Fluks, dan Tautan Fluks</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan notasi fluks magnetik $\Phi$, rapat fluks $B$, kuat medan $H$, dan tautan fluks $\lambda$ yang konsisten di seluruh buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi satuan SI antarbesaran fluks dan menghitung tegangan induksi rata-rata dari perubahan tautan fluks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\Phi = \iint \mathbf{B}\cdot d\mathbf{A}$ dalam satuan weber</li>
    <li>Hubungan $\lambda = N\Phi = Li$ untuk kumparan seragam</li>
    <li>Hukum Faraday $v = d\lambda/dt = N\,d\Phi/dt$</li>
    <li>Asumsi penampang inti efektif $A_e$ dan panjang lintasan magnetik efektif $l_e$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks magnetik $\Phi$ ($\mathrm{Wb}$); rapat fluks $B$ ($\mathrm{T}$); luas efektif inti $A_e$ ($\mathrm{m^2}$); panjang efektif lintasan $l_e$ ($\mathrm{m}$); kuat medan $H$ ($\mathrm{A/m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk medan seragam pada penampang $A_e$: $\Phi = B A_e$, $\lambda = N B A_e$, dan $L = \lambda / i = N B A_e / i$. Gunakan $N\Delta\Phi = \int v\,dt$ untuk memeriksa batas fluks.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti memiliki $A_e = 1{,}2\times 10^{-4}\,\mathrm{m^2}$, $N = 40$ lilit, dan $B$ naik dari $0$ ke $0{,}25\,\mathrm{T}$ dalam $5{,}0\,\mu\mathrm{s}$. Fluks $\Phi = 30\,\mu\mathrm{Wb}$, $\lambda = 1{,}2\,\mathrm{mWb\cdot lilit}$, tegangan induksi $v = 1{,}2\times 10^{-3}/(5{,}0\times 10^{-6}) = 240\,\mathrm{V}$. Latihan: Jika $N$ digandakan menjadi 80 dengan $\Delta B$ dan $\Delta t$ tetap, berapa $v$? Jawaban: $480\,\mathrm{V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk $B A_e$ mengabaikan ketidakseragaman sudut inti dan kebocoran fluks (dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan berulang kali pada Bab 3, 4, 9, dan 15. Sumber: Griffiths (2023); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan cgs (gauss, maxwell, oersted) ke dalam rumus SI tanpa faktor konversi ($1\,\mathrm{T} = 10^4\,\mathrm{G}$).</p>
  </details>
  <details>
  <summary><h3>D. Energi Spesifik Volumetrik dan Perbandingan Kapasitor vs Induktor</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kerapatan energi medan magnetik dengan kerapatan energi medan listrik untuk memahami mengapa induktor cenderung lebih berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rapat energi magnetik $w_m$ dan elektrik $w_e$ pada nilai medan praktis dan menafsirkan batas bahan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat energi magnetik udara $w_m = B^2/(2\mu_0)$</li>
    <li>Rapat energi elektrik dielektrik $w_e = \frac{1}{2}\varepsilon_0\varepsilon_r E^2$</li>
    <li>Batas praktis udara: tembus listrik vs saturasi magnetik bahan feromagnetik</li>
    <li>Alasan elektronika daya mengandalkan penyimpanan magnetik frekuensi tinggi untuk mengecilkan volume</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas vakum $\mu_0 = 4\pi\times 10^{-7}\,\mathrm{H/m}$; permitivitas vakum $\varepsilon_0 = 8{,}854\times 10^{-12}\,\mathrm{F/m}$; rapat energi $w_m, w_e$ ($\mathrm{J/m^3}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $w_m = \frac{B^2}{2\mu_0}$ untuk ruang hampa/celah udara dan $w_e = \frac{1}{2}\varepsilon_0\varepsilon_r E^2$ untuk kapasitor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Di celah udara dengan $B = 0{,}30\,\mathrm{T}$, $w_m = (0{,}30)^2/(2\times 4\pi\times 10^{-7}) \approx 3{,}58\times 10^4\,\mathrm{J/m^3}$. Pada kapasitor udara $E = 3\times 10^6\,\mathrm{V/m}$, $w_e = 0{,}5(8{,}854\times 10^{-12})(9\times 10^{12}) \approx 39{,}8\,\mathrm{J/m^3}$. Latihan: Hitung $w_m$ pada $B = 1{,}0\,\mathrm{T}$ di udara. Jawaban: $3{,}98\times 10^5\,\mathrm{J/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bandingkan dengan kapasitor dielektrik film/elektrolitik yang menggunakan $\varepsilon_r$ tinggi dan $E$ ratusan $\mathrm{MV/m}$ (di luar cakupan Buku 16; lihat Buku 11).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi mengapa penyimpanan energi magnetik sangat efektif di celah udara (Bab 4). Sumber: Griffiths (2023); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira bahan ber-$\mu_r$ tinggi selalu menyimpan energi volumetrik lebih besar dibanding udara pada $B$ yang sama (sebenarnya pada $B$ sama, $w_m = B^2/(2\mu_0\mu_r)$ lebih kecil di dalam besi!).</p>
  </details>
  <details>
  <summary><h3>E. Batas Cakupan terhadap Buku 13, 14, 15, 17, Buku 46, dan Bidang 04</h3></summary>
  <p><strong>Catatan:</strong> Memetakan secara eksplisit batas materi yang dimiliki Buku 16 agar tidak tumpang tindih dengan buku tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali topik yang diselesaikan di Buku 16 versus topik yang dirujuk ke buku atau bidang lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan ke Buku 13: klasifikasi atomik diamagnetik, paramagnetik, feromagnetik</li>
    <li>Hubungan ke Buku 14: kurva B–H, rugi histeresis/eddy inti, Steinmetz/Bertotti, laminasi</li>
    <li>Hubungan ke Buku 15: superkonduktor dan efek Meissner</li>
    <li>Hubungan ke Buku 17 (studi kasus komparatif penuh), Buku 46 (rangkaian AC fasor), dan Bidang 04 (desain transformator penuh)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak menggunakan notasi baru; merujuk silang nomor buku sesuai struktur repository 03. FISIKA.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan aturan batas: bila bahasan menuntut penurunan mikroskopis domain/histeresis inti, rujuk Buku 14; bila menuntut analisis fasor RLC sinusoidal penuh, rujuk Buku 46; bila menuntut desain mekanik/isolasi tegangan tinggi jaringan, rujuk Bidang 04.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Saat menghitung efisiensi transformator di Bab 12, rugi inti $P_c$ diambil sebagai masukan dari rumus Steinmetz/katalog Buku 14 lalu digabungkan dengan rugi belitan. Latihan: Tentukan ke buku mana topik (a) pengujian rangka Epstein dan (b) tegangan induksi flyback harus ditempatkan. Jawaban: (a) Buku 14; (b) Buku 16.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memaparkan ulang detail isi buku tetangga di luar ringkasan antarmuka.</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga keutuhan batas disiplin rumpun Elektromagnetisme dalam Bahan Dielektrik dan Magnetik. Sumber: Cullity &amp; Graham (2009); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengulang seluruh penurunan loop B–H dan model Bertotti dari Buku 14 di dalam buku penyimpanan energi induktor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Energi Medan Magnetik dan Ko-energi pada Bahan Nonlinier</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rapat energi dan ko-energi magnetik dari persamaan Maxwell pada bahan linear maupun nonlinier tanpa histeresis, serta membedakan keduanya untuk analisis gaya dan saturasi.</p>
  <details>
  <summary><h3>A. Penurunan Rapat Energi Magnetik dari Teorema Poynting</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kerja listrik sumber dengan integral $\mathbf{H}\cdot d\mathbf{B}$ di seluruh volume ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $w_m = \int_0^B H\,dB'$ dari persamaan Faraday, Ampère–Maxwell, dan vektor Poynting.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Faraday $\nabla\times\mathbf{E} = -\partial\mathbf{B}/\partial t$ dan Ampère $\nabla\times\mathbf{H} = \mathbf{J}_f$</li>
    <li>Identitas vektor untuk divergensi $\mathbf{E}\times\mathbf{H}$</li>
    <li>Kerja medan per satuan volume $\mathbf{E}\cdot\mathbf{J}_f$ dan suku penyimpanan $\mathbf{H}\cdot\partial\mathbf{B}/\partial t$</li>
    <li>Kondisi kuasistatik magnetik (mengabaikan arus perpindahan)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kuat medan listrik $\mathbf{E}$ ($\mathrm{V/m}$); rapat arus bebas $\mathbf{J}_f$ ($\mathrm{A/m^2}$); vektor Poynting $\mathbf{S} = \mathbf{E}\times\mathbf{H}$ ($\mathrm{W/m^2}$); rapat energi magnetik $w_m$ ($\mathrm{J/m^3}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari $-\nabla\cdot(\mathbf{E}\times\mathbf{H}) = \mathbf{E}\cdot\mathbf{J}_f + \mathbf{H}\cdot\frac{\partial\mathbf{B}}{\partial t}$, suku perubahan energi dalam volume $V$ adalah $dW_m = \iiint_V (\mathbf{H}\cdot d\mathbf{B})\,dV$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk media isotropik linear $\mathbf{B} = \mu\mathbf{H}$, integral menghasilkan $w_m = \int_0^B \frac{B'}{\mu}\,dB' = \frac{B^2}{2\mu} = \frac{1}{2}\mathbf{B}\cdot\mathbf{H}$. Latihan: Hitung $w_m$ jika $\mu_r = 1000$ dan $B = 0{,}50\,\mathrm{T}$. Jawaban: $w_m = 0{,}25/(2\times 1000\times 4\pi\times 10^{-7}) = 99{,}5\,\mathrm{J/m^3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan suku arus perpindahan $\mathbf{E}\cdot\partial\mathbf{D}/\partial t$ (rezim kuasistatik).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: teorema Poynting pada Buku 08. Menjadi fondasi Bab 2B–2E. Sumber: Griffiths (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Menuliskan $w_m = \frac{1}{2}\mathbf{B}\cdot\mathbf{H}$ pada bahan feromagnetik jenuh tanpa menyadari bentuk itu hanya sah bila $B$ sebanding dengan $H$.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Energi Magnetik vs Ko-energi pada Kurva B–H Nonlinier</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan luas daerah antara kurva $B(H)$ dan sumbu $B$ (energi) dari daerah antara kurva dan sumbu $H$ (ko-energi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi $W_m$ dan ko-energi $W_m'$ dari hubungan nonlinier $B(H)$ atau $\lambda(i)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interpretasi geometris bidang $B$–$H$ dan bidang $\lambda$–$i$</li>
    <li>Energi sebagai fungsi $\lambda$: $W_m(\lambda) = \int_0^\lambda i(\lambda')\,d\lambda'$</li>
    <li>Ko-energi sebagai fungsi $i$: $W_m'(i) = \int_0^i \lambda(i')\,di'$</li>
    <li>Identitas Legendre: $W_m + W_m' = \lambda i$ (atau $w_m + w_m' = BH$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi magnetik $W_m$ ($\mathrm{J}$); ko-energi magnetik $W_m'$ ($\mathrm{J}$); tautan fluks $\lambda$ ($\mathrm{Wb\cdot lilit}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung keduanya secara eksak: $W_m = \int_0^\lambda i\,d\lambda'$ dan $W_m' = \int_0^i \lambda\,di'$. Cek jumlahnya harus sama dengan luas persegi panjang $\lambda I$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah induktor nonlinier mengikuti $\lambda(i) = 0{,}04\,\sqrt{i}$ ($\mathrm{Wb\cdot lilit}$) untuk $i\ge 0$. Pada $I = 4{,}0\,\mathrm{A}$, $\lambda = 0{,}08\,\mathrm{Wb\cdot lilit}$. Ko-energi $W_m' = \int_0^4 0{,}04 i^{1/2}\,di = 0{,}04\times\frac{2}{3}(8) = 0{,}213\,\mathrm{J}$. Energi $W_m = \lambda I - W_m' = 0{,}320 - 0{,}213 = 0{,}107\,\mathrm{J}$. Latihan: Verifikasi $W_m$ langsung dengan mengintegralkan $i(\lambda) = 625\lambda^2$ dari $0$ ke $0{,}08$. Jawaban: $625\times (0{,}08)^3/3 = 0{,}107\,\mathrm{J}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk kurva magnetisasi satu nilai (mengabaikan cabang naik–turun histeresis; lihat Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk memahami gaya elektromagnetik pada celah udara di Bab 2D dan efek saturasi di Bab 2C. Sumber: Griffiths (2023); Cullity &amp; Graham (2009).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan ko-energi dengan energi sejati saat inti mulai jenuh, padahal pada bahan jenuh $W_m' &gt; W_m$.</p>
  </details>
  <details>
  <summary><h3>C. Induktansi Statis ($L$) versus Induktansi Diferensial ($L_d$) saat Saturasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rasio $\lambda/i$ dari kemiringan lokal $d\lambda/di$ yang menentukan tegangan induksi $v = L_d\,di/dt$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $L$ statis dan $L_d$ inkremental ketika induktor beroperasi mendekati daerah saturasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Induktansi statis (chord) $L(i) = \lambda(i)/i$</li>
    <li>Induktansi diferensial (incremental) $L_d(i) = d\lambda/di$</li>
    <li>Dampak saturasi terhadap lonjakan arus saat $L_d$ anjlok</li>
    <li>Aturan praktis penurunan induktansi (roll-off) 10–30% pada arus puncak terukur</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi statis $L$ ($\mathrm{H}$); induktansi diferensial/inkremental $L_d$ ($\mathrm{H}$); arus bias $I_{\text{dc}}$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk $\lambda(i)$ tertentu, hitung $L(I) = \lambda(I)/I$ dan $L_d(I) = \left.\frac{d\lambda}{di}\right|_{i=I}$. Tegangan dinamis mengikuti $v = L_d(i)\frac{di}{dt}$, bukan $L\frac{di}{dt}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan model $\lambda(i) = 0{,}04\sqrt{i}$ pada $I = 4{,}0\,\mathrm{A}$: $L = 0{,}08/4 = 20\,\mathrm{mH}$, sedangkan $L_d = 0{,}02/\sqrt{4} = 10\,\mathrm{mH}$. Latihan: Pada $I = 9{,}0\,\mathrm{A}$, hitung $L$ dan $L_d$. Jawaban: $L = 13{,}3\,\mathrm{mH}$, $L_d = 6{,}67\,\mathrm{mH}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pemodelan numerik kurva Jiles–Atherton (dibahas di Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting saat menganalisis lonjakan arus inrush (Bab 14) dan pemilihan arus saturasi (Bab 17). Sumber: Hurley &amp; Wölfle (2013); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $L$ pada arus nol untuk menghitung riak arus induktor ketika inti sudah membawa arus bias DC tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Gaya Magnetik dari Gradien Energi dan Ko-energi pada Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan gaya tarik pada celah udara inti magnetik dari prinsip kerja virtual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung gaya mekanik penarik antar-kutub inti magnetik berdasarkan energi celah udara.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kerja virtual $F = -\partial W_m/\partial x$ (fluks tetap) dan $F = +\partial W_m'/\partial x$ (arus tetap)</li>
    <li>Gaya tarik per satuan luas permukaan kutub (tekanan Maxwell) $P_m = B^2/(2\mu_0)$</li>
    <li>Implikasi mekanis: dengung akustik 100/120 Hz dan kebutuhan penjepitan laminasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya magnetik $F$ ($\mathrm{N}$); panjang celah udara $x$ atau $l_g$ ($\mathrm{m}$); tekanan magnetik $P_m$ ($\mathrm{Pa}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada celah udara berluas $A_g$ dengan medan seragam $B$: $W_m = \frac{B^2 A_g x}{2\mu_0}$. Dengan $B$ dijaga konstan, besar gaya tarik adalah $|F| = \frac{B^2 A_g}{2\mu_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti memiliki luas celah $A_g = 4{,}0\,\mathrm{cm^2}$ ($4\times 10^{-4}\,\mathrm{m^2}$) dengan $B = 0{,}40\,\mathrm{T}$. Gaya tarik $F = (0{,}16)(4\times 10^{-4})/(2\times 4\pi\times 10^{-7}) \approx 25{,}5\,\mathrm{N}$. Latihan: Berapa gaya jika $B$ dinaikkan menjadi $0{,}80\,\mathrm{T}$? Jawaban: $4\times 25{,}5 \approx 102\,\mathrm{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan fluks tepi (fringing) yang memperbesar luas efektif gaya sedikit.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep energi Bab 2 dengan desain mekanis penjepitan celah udara Bab 4. Sumber: Griffiths (2023); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda minus pada $F = -\partial W_m/\partial x$ ketika $\lambda$ konstan sehingga arah gaya tampak mendorong bukan menarik.</p>
  </details>
  <details>
  <summary><h3>E. Sifat Konservatif Model Nonlinier Tunggal vs Disipasi Siklik</h3></summary>
  <p><strong>Catatan:</strong> Memastikan batas fisik kapan energi yang tersimpan dapat dikembalikan penuh ke sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi siklus pengisian–pengosongan magnetik dengan memisahkan energi reversibel dan rugi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kurva tunggal (tanh/Fröhlich) bersifat konservatif pada satu siklus tertutup</li>
    <li>Energi disipasi per siklus dari luas loop histeresis (merujuk Buku 14)</li>
    <li>Perbedaan definisi faktor kualitas $Q = \omega L/R$ pada induktor AC</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi tersimpan puncak $W_m$ ($\mathrm{J}$); energi hilang per siklus $W_{\text{loss}}$ ($\mathrm{J}$); faktor kualitas $Q$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada satu siklus periodik, fraksi energi yang hilang terhadap energi puncak menentukan faktor kualitas: $Q = 2\pi \frac{W_{m,\max}}{W_{\text{loss/siklus}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor menyimpan energi puncak $W_{m,\max} = 0{,}50\,\mathrm{mJ}$ pada $f = 100\,\mathrm{kHz}$ dan mengalami rugi total $P_{\text{loss}} = 0{,}50\,\mathrm{W}$ ($W_{\text{loss/siklus}} = 5{,}0\,\mu\mathrm{J}$). Maka $Q = 2\pi(500)/5 = 628$. Latihan: Hitung $Q$ jika $P_{\text{loss}}$ meningkat menjadi $2{,}0\,\mathrm{W}$. Jawaban: $Q = 157$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung ulang mekanisme kerugian inti maupun belitan secara rinci (masing-masing di Buku 14 dan Bab 11–12).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan menuju analisis efisiensi dan rugi pada Bab 12. Sumber: Kazimierczuk (2014); Snelling (1988).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap energi $W_m = \frac{1}{2}LI^2$ habis terpakai menjadi panas setiap siklus meskipun arus dikembalikan ke nol melalui sumber atau beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rangkaian Magnetik, Reluktansi, dan Induktansi Diri</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan analogi rangkaian magnetik (hukum Hopkinson) untuk menghitung fluks, reluktansi, dan induktansi diri $L$ pada geometri inti tertutup.</p>
  <details>
  <summary><h3>A. Hukum Ampère Terintegrasi dan Gaya Gerak Magnetik (MMF)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan arus kumparan dan jumlah lilitan dengan integral lintasan kuat medan magnetik di sepanjang inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan MMF untuk satu maupun beberapa kumparan pada inti tertutup.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk integral $\oint \mathbf{H}\cdot d\mathbf{l} = \sum N_k I_k$</li>
    <li>Definisi gaya gerak magnetik $\mathcal{F} = NI$ dalam satuan $\mathrm{A\cdot lilit}$ (atau $\mathrm{A}$)</li>
    <li>Aturan tangan kanan untuk tanda penjumlahan MMF beberapa belitan</li>
    <li>Asumsi medan $H$ seragam sepanjang setiap segmen inti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>MMF $\mathcal{F}$ ($\mathrm{A\cdot lilit}$); panjang lintasan segmen $l_k$ ($\mathrm{m}$); kuat medan segmen $H_k$ ($\mathrm{A/m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bagi inti menjadi segmen berpenampang/permeabilitas seragam: $\sum_k H_k l_k = \sum_j N_j I_j$. Pastikan arah positif fluks $\Phi$ dipilih terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti toroid dengan $l_e = 10\,\mathrm{cm}$, $N = 50$ lilit, dan $I = 2{,}0\,\mathrm{A}$ menghasilkan $\mathcal{F} = 100\,\mathrm{A\cdot lilit}$ dan $H = 100/0{,}10 = 1000\,\mathrm{A/m}$. Latihan: Jika ada belitan kedua $N_2 = 20$ lilit berlawanan arah dengan $I_2 = 1{,}5\,\mathrm{A}$, berapa $H$ bersih? Jawaban: $\mathcal{F} = 100 - 30 = 70\,\mathrm{A\cdot lilit}$, $H = 700\,\mathrm{A/m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rezim kuasistatik tanpa arus perpindahan dan mengasumsikan seluruh fluks terkungkung di dalam inti.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: hukum Ampère dari Buku 02. Menjadi dasar reluktansi pada Bab 3B. Sumber: Hurley &amp; Wölfle (2013); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda relatif arus belitan kedua saat menjumlahkan MMF.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Reluktansi, Permeansi, dan Hukum Hopkinson</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan analogi rangkaian magnetik seri dan paralel untuk menyelesaikan distribusi fluks inti bercabang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung reluktansi tiap segmen inti dan menyederhanakan rangkaian magnetik seri–paralel.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi reluktansi $\mathcal{R} = \frac{l}{\mu_0\mu_r A}$ ($\mathrm{H^{-1}}$ atau $\mathrm{A/Wb}$)</li>
    <li>Permeansi $\mathcal{P} = 1/\mathcal{R}$ ($\mathrm{H}$)</li>
    <li>Hukum Hopkinson $\mathcal{F} = \Phi\mathcal{R}$</li>
    <li>Analogi KVL/KCL untuk inti tipe E, EE, dan EI bercabang simetris</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Reluktansi $\mathcal{R}$ ($\mathrm{A\cdot lilit/Wb}$ atau $\mathrm{H^{-1}}$); permeansi $\mathcal{P}$ ($\mathrm{H}$); permeabilitas relatif $\mu_r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sama seperti resistor: reluktansi seri dijumlahkan ($\mathcal{R}_{\text{tot}} = \sum \mathcal{R}_k$), dan reluktansi paralel digabung melalui $\frac{1}{\mathcal{R}_{\text{eq}}} = \sum \frac{1}{\mathcal{R}_k}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti baja silikon memiliki $l_e = 0{,}20\,\mathrm{m}$, $A_e = 5{,}0\times 10^{-4}\,\mathrm{m^2}$, $\mu_r = 2000$. Reluktansinya $\mathcal{R} = 0{,}20/(4\pi\times 10^{-7}\times 2000\times 5\times 10^{-4}) = 1{,}59\times 10^5\,\mathrm{H^{-1}}$. Latihan: Dua kaki luar paralel masing-masing memiliki $\mathcal{R}_1 = 2{,}0\times 10^5\,\mathrm{H^{-1}}$, tersambung seri dengan kaki tengah $\mathcal{R}_c = 1{,}0\times 10^5\,\mathrm{H^{-1}}$. Hitung $\mathcal{R}_{\text{tot}}$. Jawaban: $1{,}0\times 10^5 + 1{,}0\times 10^5 = 2{,}0\times 10^5\,\mathrm{H^{-1}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analogi ini memiliki batas: tidak seperti elektron yang terisolasi kawat, garis fluks dapat bocor ke udara (dibahas di Bab 8).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai langsung untuk menganalisis celah udara di Bab 4. Sumber: Hurley &amp; Wölfle (2013); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fluks magnetik mengalir seperti arus listrik yang mengalami rugi panas $I^2 R$ akibat reluktansi $\mathcal{R}$; reluktansi tidak mendisipasikan daya!</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Induktansi Diri dengan Reluktansi dan Faktor $A_L$</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus praktis $L = N^2/\mathcal{R}$ dan parameter katalog $A_L$ dalam $\mathrm{nH/lilit^2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah lilitan $N$ yang dibutuhkan dari nilai induktansi target dan parameter $A_L$ inti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $L = \frac{N\Phi}{I} = \frac{N(\mathcal{F}/\mathcal{R})}{I} = \frac{N^2}{\mathcal{R}}$</li>
    <li>Definisi indeks induktansi $A_L = \frac{\mu_0\mu_r A_e}{l_e} = \frac{1}{\mathcal{R}}$</li>
    <li>Hubungan kuadratik $L \propto N^2$ dan batas jendela belitan</li>
    <li>Konversi satuan $A_L$ dari $\mathrm{nH/lilit^2}$ ke $\mathrm{H/lilit^2}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Indeks induktansi $A_L$ ($\mathrm{nH/lilit^2}$ atau $\mathrm{H}$); jumlah lilitan $N$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari katalog inti, baca $A_L$ (misal dalam $\mathrm{nH/lilit^2}$). Gunakan $L = A_L N^2$ atau $N = \sqrt{L / A_L}$ dengan memastikan satuan $L$ dan $A_L$ selaras.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti ferit toroid memiliki $A_L = 1600\,\mathrm{nH/lilit^2}$. Untuk membuat induktor $L = 1{,}0\,\mathrm{mH} = 10^6\,\mathrm{nH}$, dibutuhkan $N = \sqrt{10^6 / 1600} = 25$ lilit. Latihan: Jika digunakan $N = 30$ lilit pada inti yang sama, berapa $L$? Jawaban: $1600\times 900 = 1{,}44\times 10^6\,\mathrm{nH} = 1{,}44\,\mathrm{mH}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $A_L$ katalog biasanya diukur pada eksitasi kecil ($B$ sangat rendah) tanpa bias DC.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada pemilihan jumlah lilitan di Bab 4, 15, dan 17. Sumber: McLyman (2011); Snelling (1988).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengonversi $A_L$ dari $\mathrm{nH/lilit^2}$ ke $\mathrm{H/lilit^2}$ sehingga jumlah lilitan meleset faktor $10^{4{,}5}$.</p>
  </details>
  <details>
  <summary><h3>D. Energi Induktor Dinyatakan dalam Fluks, MMF, dan Reluktansi</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan energi magnetik tersimpan secara eksplisit dalam besaran rangkaian magnetik untuk membandingkan segmen inti dan celah udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi energi yang tersimpan di tiap segmen rangkaian magnetik seri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ekspresi $W_m = \frac{1}{2}\Phi^2 \mathcal{R} = \frac{1}{2}\mathcal{F}^2 \mathcal{P}$</li>
    <li>Pembagian energi pada segmen seri sebanding dengan reluktansi tiap segmen</li>
    <li>Implikasi: segmen dengan $\mu_r$ terkecil menyimpan energi terbesar pada fluks yang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks bersama $\Phi$ ($\mathrm{Wb}$); energi segmen $W_{m,k} = \frac{1}{2}\Phi^2\mathcal{R}_k$ ($\mathrm{J}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\mathcal{R}_k$ setiap segmen seri. Fraksi energi yang tersimpan di segmen ke-$k$ adalah $\frac{W_{m,k}}{W_{m,\text{tot}}} = \frac{\mathcal{R}_k}{\sum \mathcal{R}_j}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Rangkaian magnetik seri memiliki inti besi $\mathcal{R}_c = 5{,}0\times 10^4\,\mathrm{H^{-1}}$ dan celah udara $\mathcal{R}_g = 9{,}5\times 10^5\,\mathrm{H^{-1}}$. Pada fluks apa pun, celah udara menyimpan $9{,}5/10{,}0 = 95\%$ energi total! Latihan: Jika $\Phi = 1{,}0\times 10^{-4}\,\mathrm{Wb}$, hitung energi di inti dan di celah udara. Jawaban: $W_c = 0{,}25\,\mathrm{mJ}$, $W_g = 4{,}75\,\mathrm{mJ}$, total $5{,}0\,\mathrm{mJ}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada rezim linear ketika $\mathcal{R}_c$ konstan (di bawah saturasi).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke desain celah udara pada Bab 4. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira energi terkonsentrasi di dalam logam inti hanya karena logam tersebut memiliki permeabilitas ribuan kali lipat udara.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Ketidakseragaman Panjang Jalur pada Toroid Tebal</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan perbedaan kuat medan $H(r)$ antara jari-jari dalam dan luar inti toroid tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung induktansi eksak toroid penampang persegi panjang dan membandingkannya dengan pendekatan $l_e$ rata-rata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Ampère pada toroid: $H(r) = \frac{NI}{2\pi r}$</li>
    <li>Integrasi fluks total $\Phi = \int_{r_i}^{r_o} \mu H(r) h\,dr$</li>
    <li>Rumus logaritmik $L = \frac{\mu_0\mu_r N^2 h}{2\pi}\ln\left(\frac{r_o}{r_i}\right)$</li>
    <li>Dampak kejenuhan dini pada sisi jari-jari dalam $r_i$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari dalam $r_i$ ($\mathrm{m}$); jari-jari luar $r_o$ ($\mathrm{m}$); tinggi inti $h$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $L$ eksak menggunakan $\ln(r_o/r_i)$. Bandingkan dengan pendekatan $r_{\text{avg}} = (r_i+r_o)/2$ yakni $L_{\text{avg}} = \frac{\mu_0\mu_r N^2 h (r_o-r_i)}{\pi(r_i+r_o)}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Toroid dengan $r_i = 10\,\mathrm{mm}$, $r_o = 20\,\mathrm{mm}$, $h = 10\,\mathrm{mm}$, $N = 100$, $\mu_r = 1000$. $L_{\text{eksak}} = 2\times 10^{-3}\ln(2) = 1{,}386\,\mathrm{mH}$. Pendekatan rata-rata: $L_{\text{avg}} = 2\times 10^{-3}(10/30)\times 2 = 1{,}333\,\mathrm{mH}$ (galat $-3{,}8\%$). Latihan: Hitung rasio $B(r_i)/B(r_o)$. Jawaban: $r_o/r_i = 2{,}0$ (sisi dalam dua kali lebih dekat ke saturasi!).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi belitan rapat merata di seluruh keliling toroid.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk evaluasi toroid inti serbuk dan ferit pada Bab 5 dan Bab 18. Sumber: Griffiths (2023); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $B$ rata-rata untuk memeriksa saturasi toroid tebal sehingga melupakan bahwa bagian dalam telah jenuh lebih dulu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Celah Udara (Air Gap), Fluks Tepi (Fringing), dan Penyimpanan Energi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas alasan fisis penambahan celah udara pada induktor penyimpan energi, permeabilitas efektif, dan koreksi fluks tepi (fringing flux).</p>
  <details>
  <summary><h3>A. Mengapa Induktor Penyimpan Energi Membutuhkan Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara kuantitatif bagaimana celah udara kecil menaikkan arus saturasi $I_{\text{sat}}$ secara drastis tanpa merusak batas $B_{\text{sat}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan $I_{\text{sat}}$ dan energi maksimum tersimpan terhadap panjang celah udara $l_g$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan seri $\mathcal{R}_{\text{tot}} = \frac{l_e}{\mu_0\mu_r A_e} + \frac{l_g}{\mu_0 A_e}$</li>
    <li>Peningkatan arus saturasi $I_{\text{sat}} = \frac{B_{\text{sat}}}{N} A_e \mathcal{R}_{\text{tot}}$</li>
    <li>Energi maksimum $W_{m,\max} \approx \frac{B_{\text{sat}}^2}{2\mu_0} A_e l_g$</li>
    <li>Kompromi: $L$ turun, tetapi $I_{\text{sat}}$ naik dan $W_{m,\max}$ meningkat proporsional dengan $l_g$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang celah udara $l_g$ ($\mathrm{m}$); rapat fluks saturasi $B_{\text{sat}}$ ($\mathrm{T}$); arus saturasi $I_{\text{sat}}$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bila $l_g \gg l_e/\mu_r$, panjang celah udara yang diperlukan untuk energi puncak $W_m$ pada batas $B_{\max}$ adalah $l_g \approx \frac{2\mu_0 W_m}{A_e B_{\max}^2}$, lalu $N \approx \frac{L I_{\max}}{B_{\max} A_e}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor memiliki $A_e = 1{,}0\times 10^{-4}\,\mathrm{m^2}$, $l_e = 0{,}05\,\mathrm{m}$, $\mu_r = 2500$, $B_{\text{sat}} = 0{,}30\,\mathrm{T}$. Tanpa celah, energi maksimumnya $W_{m,\max,0} = \frac{B_{\text{sat}}^2 A_e l_e}{2\mu_0\mu_r} = 71{,}6\,\mu\mathrm{J}$. Dengan celah $l_g = 0{,}50\,\mathrm{mm}$, energi celah udara mencapai $W_{m,\max,g} \approx 1{,}79\,\mathrm{mJ}$ ($25\times$ lebih besar!). Latihan: Hitung $l_g$ agar energi maksimumnya $3{,}58\,\mathrm{mJ}$ dengan $A_e$ dan $B_{\text{sat}}$ sama. Jawaban: $l_g = 1{,}0\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan $l_g \gg l_e/\mu_r$ mengabaikan energi kecil di dalam inti dan mengabaikan fluks tepi.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung desain induktor buck/boost/flyback pada Bab 15–16. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah celah udara memperbesar $B_{\text{sat}}$ bahan; sebenarnya $B_{\text{sat}}$ sifat intrinsik bahan, yang diperbesar adalah $I_{\text{sat}}$ dan kapasitas energi $W_{m,\max}$.</p>
  </details>
  <details>
  <summary><h3>B. Permeabilitas Efektif ($\mu_e$) dan Stabilitas Termal Induktansi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana celah udara meredam sensitivitas induktansi terhadap perubahan $\mu_r$ akibat suhu atau toleransi manufaktur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung permeabilitas efektif $\mu_e$ dan penurunan sensitivitas induktansi $\Delta L/L$ terhadap perubahan $\mu_r$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $\mu_e = \frac{\mu_r}{1 + \mu_r (l_g / l_e)}$</li>
    <li>Batas dominasi celah: $\mu_e \approx l_e / l_g$</li>
    <li>Analisis sensitivitas $\frac{dL/L}{d\mu_r/\mu_r} = \frac{1}{1 + \mu_r(l_g/l_e)}$</li>
    <li>Keuntungan linearitas kurva $B$–$H$ efektif (sheared loop)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas efektif $\mu_e$ (tak berdimensi); faktor celah $l_g/l_e$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\mu_e = \frac{\mu_r}{1 + \mu_r l_g/l_e}$. Untuk menilai kekebalan terhadap variasi $\mu_r$ sebesar $\Delta\mu_r/\mu_r$, kalikan dengan faktor sensitivitas $S = \mu_e / \mu_r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti memiliki $\mu_r = 3000$, $l_e = 60\,\mathrm{mm}$, dan diberi celah $l_g = 0{,}60\,\mathrm{mm}$ ($l_g/l_e = 0{,}01$). Maka $\mu_e = 3000/(1 + 30) = 96{,}8$. Jika $\mu_r$ bergeser $+20\%$ akibat suhu, $L$ hanya bergeser $20\% \times (1/31) = +0{,}65\%$. Latihan: Hitung $\mu_e$ bila $l_g = 1{,}2\,\mathrm{mm}$. Jawaban: $\mu_e = 3000/61 = 49{,}2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku selama inti belum mendekati saturasi (saat $\mu_r$ masih tinggi).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi komparasi stabilitas inti serbuk (distributed gap) pada Bab 5. Sumber: Snelling (1988); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai $\mu_r$ murni bahan pada persamaan $L$ untuk inti bercelah sehingga nilai $L$ meleset puluhan kali lipat.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Fluks Tepi (Fringing Flux) dan Faktor Koreksi $F$</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi pembengkakan luas efektif penampang celah udara akibat garis medan yang melengkung ke luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor koreksi fringing $F$ (pendekatan McLyman) untuk mengoreksi nilai induktansi dan jumlah lilitan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penyebab fisis fringing: kelengkungan garis medan di sekitar celah udara</li>
    <li>Dampak ganda: memperbesar $A_g$ efektif → menurunkan $\mathcal{R}_g$ → menaikkan $L$ di atas prediksi sederhana</li>
    <li>Rumus empiris McLyman: $F = 1 + \frac{l_g}{\sqrt{A_c}}\ln\left(\frac{2G}{l_g}\right)$</li>
    <li>Kapan fringing menjadi signifikan ($l_g$ mulai mendekati ukuran penampang inti)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor fringing $F$ (tak berdimensi, $F \ge 1$); tinggi jendela inti $G$ ($\mathrm{m}$); luas penampang inti $A_c$ ($\mathrm{m^2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $F = 1 + \frac{l_g}{\sqrt{A_c}}\ln\left(\frac{2G}{l_g}\right)$ (syarat $l_g &lt; 2G$). Reluktansi celah terkoreksi adalah $\mathcal{R}_g = \frac{l_g}{\mu_0 F A_c}$, sehingga induktansi naik sebesar faktor $F$ terhadap nilai tanpa koreksi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti EE memiliki $A_c = 1{,}0\,\mathrm{cm^2}$, tinggi jendela $G = 2{,}0\,\mathrm{cm}$, dan $l_g = 1{,}0\,\mathrm{mm}$ ($0{,}10\,\mathrm{cm}$). $F = 1 + 0{,}10\ln(4{,}0/0{,}10) = 1 + 0{,}10\ln(40) = 1{,}37$. Tanpa koreksi fringing, $L$ akan dihitung terlalu rendah sekitar $27\%$. Latihan: Hitung $F$ jika $l_g = 0{,}25\,\mathrm{mm}$ pada inti yang sama. Jawaban: $F = 1 + 0{,}025\ln(160) = 1{,}13$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus McLyman merupakan pendekatan empiris 1D–2D; untuk celah sangat besar ($l_g &gt; 0{,}2\sqrt{A_c}$) gunakan FEA.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis rugi arus eddy belitan di sekitar celah udara pada Bab 4D. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang lilitan tepat menempel di atas celah udara lebar sehingga tembaga terbakar oleh fluks tepi.</p>
  </details>
  <details>
  <summary><h3>D. Dampak Fluks Tepi pada Rugi Eddy Belitan di Dekat Celah Udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya titik panas lokal (hot spot) pada kawat tembaga yang memotong garis fluks tepi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih strategi penempatan belitan dan celah terdistribusi untuk menekan pemanasan lokal akibat fringing.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Komponen medan magnetik tegak lurus permukaan konduktor di dekat celah</li>
    <li>Arus eddy lokal yang berbanding lurus dengan $B_{\perp}^2 f^2$</li>
    <li>Jarak bebas aman (keep-out zone) belitan sekitar $2\text{–}3\,l_g$ dari celah</li>
    <li>Penggunaan beberapa celah kecil seri (multi-gap / distributed gap)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat fluks bocor/tepi tegak lurus kawat $B_{\perp}$ ($\mathrm{T}$); jarak celah-ke-belitan $d_g$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi rasio $l_g / \sqrt{A_c}$. Jika besar dan frekuensi kerja tinggi ($&gt;20\,\mathrm{kHz}$), pecah satu celah $l_g$ menjadi $n$ celah masing-masing $l_g/n$ sepanjang kaki inti, dan sisakan ruang bebas belitan di sekitar tiap celah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Memecah celah $l_g = 2{,}0\,\mathrm{mm}$ menjadi $n = 4$ celah masing-masing $0{,}50\,\mathrm{mm}$ memangkas jangkauan medan fringing secara drastis dan menurunkan faktor koreksi $F$. Latihan: Mengapa mengganti inti EE bercelah $2\,\mathrm{mm}$ dengan inti serbuk ber-$\mu_e$ setara menghilangkan masalah titik panas celah? Jawaban: Karena celah terbagi sangat halus di antara jutaan butiran serbuk (distributed gap).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus Bessel 2D arus eddy kawat tunggal (lihat Bab 11).</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan efek kedekatan Bab 11 dan analisis termal Bab 17. Sumber: Van den Bossche &amp; Valchev (2005); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh panas di dekat celah udara berasal dari inti ferit, padahal penyebab utamanya sering kali rugi arus eddy di kawat tembaga.</p>
  </details>
  <details>
  <summary><h3>E. Celah Terpusat versus Celah Terdistribusi (Distributed Gap)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kinerja inti ferit bercelah terpusat dengan inti serbuk magnetik (MPP, Sendust, iron powder).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih arsitektur celah berdasarkan frekuensi, toleransi EMI, dan karakteristik saturasi lembut (soft saturation).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Celah terpusat (ferit EE/PQ): saturasi tajam (hard saturation), fringing lokal, biaya rendah</li>
    <li>Celah terdistribusi (powder core): saturasi lembut (soft saturation), fringing minim, EMI rendah</li>
    <li>Kurva penurunan permeabilitas $\mu_r(H)$ terhadap bias DC</li>
    <li>Kriteria pemilihan untuk induktor filter keluaran vs transformator flyback</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas awal $\mu_i$; permeabilitas efektif pada bias DC $\mu_e(H_{\text{dc}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan kurva roll-off permeabilitas terhadap $H_{\text{dc}}$ ($\%\,\mu_i$): untuk aplikasi yang rentan lonjakan arus puncak sesaat, prioritaskan soft saturation; untuk flyback yang butuh isolasi belitan dan $L$ terkontrol presisi, prioritaskan ferit bercelah.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah inti powder core dengan $\mu_i = 60$ memiliki $\mu_e \approx 45$ ($75\%$) pada $H_{\text{dc}} = 50\,\mathrm{Oe}$ ($\approx 4000\,\mathrm{A/m}$), sehingga induktansi turun bertahap tanpa langsung anjlok ke $\mu_0$. Latihan: Apa konsekuensi jika sebuah induktor ferit bercelah terpusat melebihi $I_{\text{sat}}$ sebesar $20\%$? Jawaban: Induktansi anjlok tajam (hard saturation) sehingga arus melonjak cepat dan berisiko merusak saklar semikonduktor.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membandingkan merek dagang spesifik secara komersial (ranah katalog vendor/Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar langsung ke klasifikasi detail bahan inti pada Bab 5. Sumber: McLyman (2011); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan inti powder core dengan permeabilitas rendah sebagai transformator isolasi frekuensi tinggi murni, padahal arus magnetisasinya akan sangat besar.</p>
  </details>
  <details>
  <summary><h3>F. Celah Udara Majemuk (Multi-Gap) dan Stabilitas Mekanis Spacer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat membagi satu celah lebar menjadi beberapa celah kecil seri beserta pilihan bahan spacer non-magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan celah tunggal vs multi-gap untuk menekan fluks tepi dan menjaga presisi toleransi mekanis.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pembagian $l_g$ menjadi $n$ celah masing-masing $l_g/n$</li>
    <li>Penurunan jangkauan medan <em>fringing</em> sekitar faktor $1/n$ pada tiap celah</li>
    <li>Bahan spacer non-magnetik tahan suhu (mika, FR4, keramik, kertas Nomex) dan kontrol tebal</li>
    <li>Penjepitan kuat untuk menekan getaran magnetostriksi dan gaya tarik Maxwell (Bab 2D)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah celah seri $n$; tebal tiap celah $l_{g,i} = l_g/n$ ($\mathrm{m}$); batas toleransi mekanis $\Delta l_g$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk total celah target $l_g$, evaluasi apakah $l_g / \sqrt{A_c} &gt; 0{,}05$. Bila ya, bagi ke $n = 2\text{–}4$ celah terpisah memakai spacer non-magnetik kaku agar tidak mengempis akibat gaya tarik $F = B^2 A_g / (2\mu_0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti EE dengan $l_g = 1{,}6\,\mathrm{mm}$ pada kaki tengah dapat dipecah menjadi 4 celah masing-masing $0{,}40\,\mathrm{mm}$ (misal spacer FR4 $0{,}40\,\mathrm{mm}$). Pada setiap celah, zona bebas belitan cukup $\sim 0{,}8\text{–}1{,}2\,\mathrm{mm}$ alih-alih $4\,\mathrm{mm}$. Latihan: Bila satu inti E hanya diberi spacer pada dua kaki luar sebesar $0{,}50\,\mathrm{mm}$, berapa panjang celah total pada jalur magnetik seri? Jawaban: $2 \times 0{,}50 = 1{,}00\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penjelasan sifat akustik bising transformator penuh berada di Bidang 04 KELISTRIKAN.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan Bab 4C–4D ke praktik perakitan induktor daya Bab 15–16. Sumber: McLyman (2011); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang spacer plastik lunak yang memuai/menyusut saat panas sehingga nilai induktansi $L$ bergeser tajam selama operasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Perbandingan Inti Ferit, Baja Silikon, dan Inti Serbuk (Powder Core)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan parameter fisis utama (B_sat, permeabilitas, resistivitas, rentang frekuensi) dari kelas bahan inti utama khusus dari sudut pandang penyimpanan energi dan transformator.</p>
  <details>
  <summary><h3>A. Baja Silikon Laminasi (GOES/NGOES) untuk Daya 50/60 Hz</h3></summary>
  <p><strong>Catatan:</strong> Meninjau keunggulan $B_{\text{sat}}$ tinggi dan batasan frekuensi rendah pada inti laminasi baja silikon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi mengapa baja silikon mendominasi transformator daya 50/60 Hz tetapi tidak efisien di puluhan kHz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rapat fluks saturasi tinggi ($B_{\text{sat}} \approx 1{,}7\text{–}2{,}0\,\mathrm{T}$)</li>
    <li>Resistivitas listrik rendah ($\rho \approx 0{,}45\text{–}0{,}60\,\mu\Omega\cdot\mathrm{m}$) sehingga rentan rugi eddy pada frekuensi tinggi</li>
    <li>Perbandingan energi volumetrik maksimum terhadap ferit pada 50/60 Hz</li>
    <li>Keterbatasan ketebalan laminasi standar ($0{,}23\text{–}0{,}35\,\mathrm{mm}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rapat fluks saturasi $B_{\text{sat}}$ ($\mathrm{T}$); resistivitas listrik $\rho$ ($\Omega\cdot\mathrm{m}$); ketebalan laminasi $d$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas energi celah udara pada $B_{\max}$ khas baja silikon ($1{,}5\,\mathrm{T}$) dan bandingkan dengan ferit ($0{,}30\,\mathrm{T}$) menggunakan rasio $(B_1/B_2)^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada batas operasi $B_{\max} = 1{,}5\,\mathrm{T}$ (baja silikon) dibanding $0{,}30\,\mathrm{T}$ (ferit), rasio rapat energi celah udaranya $(1{,}5/0{,}30)^2 = 25\times$ lebih besar untuk ukuran penampang yang sama! Latihan: Hitung volume inti minimum baja silikon dibanding ferit untuk menyimpan energi yang sama bila panjang celah sama. Jawaban: Luas penampang inti baja silikon cukup $1/25$ ($4\%$) dari luas ferit.</p>
  <h4>Batas Cakupan</h4>
  <p>Detail metalurgi GOES/NGOES dan rugi Bertotti telah dibahas di Buku 14 dan tidak diulang di sini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding utama bagi ferit lunak pada Bab 5B. Sumber: Cullity &amp; Graham (2009); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih baja silikon untuk transformator switching 100 kHz hanya karena $B_{\text{sat}}$-nya tinggi, tanpa memperhitungkan lonjakan rugi eddy yang sebanding dengan $f^2$.</p>
  </details>
  <details>
  <summary><h3>B. Ferit Lunak (MnZn dan NiZn) untuk Frekuensi Menengah–Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan karakter resistivitas sangat tinggi dan $B_{\text{sat}}$ moderat pada inti ferit MnZn serta NiZn.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara ferit MnZn dan NiZn berdasarkan rentang frekuensi kerja dan batas temperatur Curie.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ferit MnZn: $\rho \sim 1\text{–}10\,\Omega\cdot\mathrm{m}$, $\mu_i \sim 1000\text{–}10000$, $B_{\text{sat}} \sim 0{,}35\text{–}0{,}50\,\mathrm{T}$ (umum 20 kHz–1 MHz)</li>
    <li>Ferit NiZn: $\rho \sim 10^5\,\Omega\cdot\mathrm{m}$, $\mu_i \sim 10\text{–}1000$, cocok $&gt;1\,\mathrm{MHz}$/EMI</li>
    <li>Penurunan $B_{\text{sat}}$ tajam saat suhu mendekati titik Curie ($T_C \approx 150\text{–}250\,^\circ\mathrm{C}$)</li>
    <li>Kerapuhan mekanis keramik dan kepekaan terhadap tekanan jepit</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas awal $\mu_i$; suhu Curie $T_C$ ($^\circ\mathrm{C}$); kerapatan fluks puncak operasi $B_{\max}$ ($\mathrm{T}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada suhu operasi inti $100\,^\circ\mathrm{C}$, pastikan menggunakan nilai $B_{\text{sat}}(100\,^\circ\mathrm{C})$ (biasanya $20\text{–}30\%$ lebih rendah dari $25\,^\circ\mathrm{C}$) dan berikan margin keamanan minimal $20\%$ di bawah $B_{\text{sat}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Ferit daya MnZn memiliki $B_{\text{sat}}(25\,^\circ\mathrm{C}) = 0{,}49\,\mathrm{T}$ namun $B_{\text{sat}}(100\,^\circ\mathrm{C}) = 0{,}39\,\mathrm{T}$. Dengan margin $20\%$, batas operasi aman $B_{\max} = 0{,}80\times 0{,}39 = 0{,}31\,\mathrm{T}$. Latihan: Jika desainer mengabaikan suhu dan memakai $B_{\max} = 0{,}42\,\mathrm{T}$, apa yang terjadi saat inti memanas ke $100\,^\circ\mathrm{C}$? Jawaban: Inti mengalami saturasi termal karena $0{,}42\,\mathrm{T} &gt; 0{,}39\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan struktur kristal spinel ferit (lihat Fisika Zat Padat / Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Berperan langsung dalam desain induktor buck/boost/flyback frekuensi tinggi di Bab 15–16. Sumber: Snelling (1988); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain batas saturasi induktor ferit berdasarkan angka $B_{\text{sat}}$ suhu ruang ($25\,^\circ\mathrm{C}$) padahal suhu kerja nyata sekitar $80\text{–}100\,^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>C. Inti Serbuk Magnetik (Iron Powder, Sendust, MPP, High Flux)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konstruksi partikel feromagnetik berinsulasi yang bertindak sebagai celah udara terdistribusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan karakteristik bias DC, $B_{\text{sat}}$, dan rugi inti relatif antar-jenis inti serbuk.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Iron powder: biaya rendah, $B_{\text{sat}} \sim 1{,}0\text{–}1{,}5\,\mathrm{T}$, rugi inti relatif tinggi</li>
    <li>Sendust (Fe-Si-Al): kompromi biaya dan rugi rendah, $B_{\text{sat}} \sim 1{,}0\,\mathrm{T}$</li>
    <li>High Flux (Ni-Fe 50/50): kapasitas bias DC sangat tinggi ($B_{\text{sat}} \sim 1{,}5\,\mathrm{T}$)</li>
    <li>MPP (Ni-Fe-Mo): rugi paling rendah dan stabilitas suhu terbaik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Permeabilitas nominal $\mu_i \in [14, 160]$; persentase permeabilitas tersisa pada $H_{\text{dc}}$ tertentu.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk induktor DC dengan riak AC kecil (output filter), periksa kurva energi $LI^2$ vs volume dan pastikan penurunan permeabilitas pada $I_{\text{pk}}$ masih memenuhi syarat riak arus maksimum.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti High Flux ($B_{\text{sat}} = 1{,}5\,\mathrm{T}$) mampu menahan kerapatan fluks DC $3\times$ lebih tinggi dibanding ferit MnZn ($0{,}45\,\mathrm{T}$) dalam volume yang sebanding. Latihan: Mengapa MPP atau Sendust lebih disukai daripada iron powder pada frekuensi $100\,\mathrm{kHz}$ dengan riak arus besar? Jawaban: Karena rugi inti AC iron powder jauh lebih tinggi sehingga memicu panas berlebih (thermal aging).</p>
  <h4>Batas Cakupan</h4>
  <p>Angka nominal tiap keluarga bahan bersifat rentang tipikal; rujuk lembar data pabrikan untuk nilai pasti.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alternatif utama untuk induktor buck di Bab 15. Sumber: McLyman (2011); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fenomena penuaan termal (thermal aging) pada pengikat organik iron powder saat beroperasi lama di atas $100\,^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>D. Paduan Amorf dan Nanokristalin sebagai Alternatif Hibrida</h3></summary>
  <p><strong>Catatan:</strong> Menyoroti posisi paduan amorf dan nanokristalin yang memadukan $B_{\text{sat}}$ tinggi dengan rugi inti rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali situasi di mana inti amorf atau nanokristalin menggantikan baja silikon maupun ferit.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Paduan amorf berbasis Fe: $B_{\text{sat}} \approx 1{,}56\,\mathrm{T}$, rugi jauh lebih rendah dari GOES</li>
    <li>Paduan nanokristalin: $B_{\text{sat}} \approx 1{,}2\,\mathrm{T}$, permeabilitas sangat tinggi ($\mu_i &gt; 10^4$), ideal untuk common-mode choke</li>
    <li>Kesesuaian pada frekuensi menengah ($1\text{–}100\,\mathrm{kHz}$) dan transformator daya padat energi</li>
    <li>Tantangan kerapuhan mekanis pita tipis ($15\text{–}25\,\mu\mathrm{m}$) dan faktor tumpuk lebih rendah ($0{,}75\text{–}0{,}85$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor tumpuk $k_s$ ($0{,}75\text{–}0{,}85$); ketebalan pita $t$ ($\mu\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan daya tersimpan/tertransfer per volume efektif menggunakan $k_s B_{\max} f$: di rentang $5\text{–}50\,\mathrm{kHz}$, amorf/nanokristalin sering menawarkan ukuran paling ringkas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti nanokristalin memiliki $B_{\text{sat}} = 1{,}2\,\mathrm{T}$ dengan $k_s = 0{,}80$, memberikan $B_{\text{eff}} = 0{,}96\,\mathrm{T}$, lebih dari $2{,}5\times$ ferit MnZn ($0{,}35\,\mathrm{T}$). Latihan: Sebutkan satu aplikasi di mana permeabilitas tinggi nanokristalin sangat menguntungkan. Jawaban: Common-mode choke (filter EMI) untuk mencapai induktansi besar dengan sedikit lilitan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas proses pendinginan cepat (melt-spinning) maupun komposisi kimia presisi (lihat Buku 14).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi tabel perbandingan bahan inti pada Bab 5E. Sumber: Cullity &amp; Graham (2009); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $k_s = 0{,}97$ (milik baja silikon) untuk pita nanokristalin/amorf sehingga melebih-lebihkan luas penampang magnetik efektif.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Seleksi Awal Material Inti Berdasarkan Frekuensi dan Bias DC</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan seluruh kelas bahan ke dalam pohon keputusan praktis berdasarkan frekuensi kerja, $B_{\max}$, dan keberadaan bias DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kandidat kelas bahan inti paling rasional untuk sebuah spesifikasi induktor atau transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Domain frekuensi: $&lt;1\,\mathrm{kHz}$ (baja silikon/amorf), $1\text{–}50\,\mathrm{kHz}$ (amorf/nanokristalin/ferit), $50\,\mathrm{kHz}\text{–}1\,\mathrm{MHz}$ (ferit MnZn/serbuk), $&gt;1\,\mathrm{MHz}$ (ferit NiZn/inti udara)</li>
    <li>Domain arus: AC murni vs AC + bias DC besar</li>
    <li>Keterkaitan antara $B_{\max}$ yang dibatasi saturasi (frekuensi rendah) vs dibatasi rugi inti (frekuensi tinggi)</li>
    <li>Ringkasan batas disiplin terhadap studi kasus mendalam Buku 17</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi operasi $f$ ($\mathrm{Hz}$); kerapatan fluks puncak $B_{\text{pk}}$ ($\mathrm{T}$); komponen arus searah $I_{\text{dc}}$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan seleksi: (1) Tentukan $f$ operasi dan apakah ada $I_{\text{dc}}$; (2) Saring bahan berdasarkan rentang frekuensi rugi wajar; (3) Pilih celah terpusat atau terdistribusi bila ada $I_{\text{dc}}$ besar; (4) Verifikasi batas $B_{\max}$ terhadap suhu puncak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk induktor buck 200 kHz dengan $I_{\text{dc}} = 10\,\mathrm{A}$ dan riak $\Delta I = 2\,\mathrm{A}$, kandidat terbaik adalah inti serbuk Sendust/High Flux atau ferit MnZn bercelah. Untuk transformator distribusi 50 Hz, kandidat terbaik adalah GOES. Latihan: Tentukan kandidat bahan untuk filter EMI common-mode 150 kHz–30 MHz. Jawaban: Inti nanokristalin (pita rendah–menengah) atau ferit MnZn/NiZn permeabilitas tinggi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak melakukan optimasi biaya total kepemilikan (TCO) atau pemilihan merek dagang spesifik (ranah Buku 17).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian bahan inti dan membuka pembahasan kopling magnetik pada Bab 6. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih bahan inti hanya berdasarkan permeabilitas awal $\mu_i$ tertinggi tanpa memeriksa frekuensi operasi dan arus bias DC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Induktansi Mutual, Koefisien Kopling, dan Rumus Neumann</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan interaksi magnetik antara dua atau lebih kumparan melalui induktansi mutual $M$, koefisien kopling $k$, rumus Neumann, serta batas energi positif.</p>
  <details>
  <summary><h3>A. Definisi Induktansi Mutual dan Simetri $M_{12} = M_{21}$</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan arus pada kumparan pertama dengan fluks yang menaut kumparan kedua dan membuktikan sifat timbal baliknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan kesetaraan $M_{12} = M_{21} = M$ dari fluks bersama maupun rumus Neumann.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\lambda_{21} = N_2\Phi_{21} = M_{21} I_1$</li>
    <li>Tegangan induksi mutual $v_2 = M\,di_1/dt$</li>
    <li>Rumus Neumann: $M_{12} = \frac{\mu_0}{4\pi}\oint_{C_1}\oint_{C_2}\frac{d\mathbf{l}_1\cdot d\mathbf{l}_2}{r_{12}}$</li>
    <li>Simetri timbal balik (reciprocity) pada media linear isotropik</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi mutual $M$ ($\mathrm{H}$); tautan fluks bersama $\lambda_{21}$ ($\mathrm{Wb\cdot lilit}$); jarak elemen $r_{12}$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk dua kumparan di dalam inti berreluktansi bersama $\mathcal{R}_m$ tanpa bocor, $M = \frac{N_1 N_2}{\mathcal{R}_m}$. Pada udara bebas, gunakan integral ganda Neumann.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua kumparan pada inti toroid dengan $\mathcal{R}_m = 2{,}0\times 10^5\,\mathrm{H^{-1}}$ memiliki $N_1 = 50$ dan $N_2 = 100$. Maka $M = (50\times 100)/(2{,}0\times 10^5) = 25\,\mathrm{mH}$. Latihan: Jika $i_1$ naik dengan laju $40\,\mathrm{A/s}$, berapa tegangan terbuka $v_2$? Jawaban: $v_2 = M\,di_1/dt = 0{,}025\times 40 = 1{,}0\,\mathrm{V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Neumann hanya berlaku eksak untuk kawat tipis pada media linear seragam (tanpa inti feromagnetik nonlinier).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: hukum Biot–Savart (Buku 02). Berlanjut ke batas kopling pada Bab 6B. Sumber: Griffiths (2023).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira $M_{12} \neq M_{21}$ hanya karena $N_1 \neq N_2$; pada media linear, kedua nilai selalu identik.</p>
  </details>
  <details>
  <summary><h3>B. Koefisien Kopling ($k$) dan Bukti Batas $|M| \le \sqrt{L_1 L_2}$</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dari syarat non-negatif energi magnetik bahwa koefisien kopling selalu memenuhi $0 \le k \le 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $k$ dari $L_1, L_2, M$ serta membuktikan batas fisik $|M| \le \sqrt{L_1 L_2}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi total dua kumparan: $W_m = \frac{1}{2}L_1 i_1^2 + \frac{1}{2}L_2 i_2^2 + M i_1 i_2$</li>
    <li>Syarat definit positif matriks induktansi ($W_m \ge 0$ untuk semua $i_1, i_2$)</li>
    <li>Definisi $k = \frac{|M|}{\sqrt{L_1 L_2}}$</li>
    <li>Rentang nilai praktis: transformator daya inti baja ($k \approx 0{,}99$), flyback ($0{,}95\text{–}0{,}99$), wireless power ($0{,}1\text{–}0{,}5$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kopling $k$ (tak berdimensi); matriks induktansi $\mathbf{L}$ ($\mathrm{H}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Syarat $W_m \ge 0$ menuntut determinan matriks induktansi $\det(\mathbf{L}) = L_1 L_2 - M^2 \ge 0$, sehingga $|M| \le \sqrt{L_1 L_2}$ atau $k \le 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua kumparan memiliki $L_1 = 4{,}0\,\mathrm{mH}$, $L_2 = 9{,}0\,\mathrm{mH}$, dan $M = 5{,}7\,\mathrm{mH}$. Maka $k = 5{,}7/\sqrt{36} = 0{,}95$. Latihan: Jika ada klaim $M = 7{,}0\,\mathrm{mH}$ untuk $L_1, L_2$ yang sama, apakah sah secara fisika? Jawaban: Tidak sah, karena $\sqrt{L_1 L_2} = 6{,}0\,\mathrm{mH} &lt; 7{,}0\,\mathrm{mH}$ melanggar $W_m \ge 0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai $k$ tidak boleh berubah tanda; tanda arah kopling diatur melalui konvensi titik di Bab 7.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menghitung induktansi bocor pada Bab 8. Sumber: Griffiths (2023); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan suku silang $+M i_1 i_2$ saat menghitung energi total sistem dua kumparan berarus serentak.</p>
  </details>
  <details>
  <summary><h3>C. Induktansi Mutual Solenoid Koaksial Panjang</h3></summary>
  <p><strong>Catatan:</strong> Memberikan contoh analitis lengkap perhitungan $M$ pada dua kumparan koaksial untuk melatih geometri fluks.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $M$ dan $k$ dari dua solenoid koaksial dengan jari-jari dan panjang berbeda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Medan seragam solenoid luar $B_1 = \mu_0 (N_1/l_1) I_1$</li>
    <li>Fluks yang menaut solenoid dalam berjari-jari $r_2 &lt; r_1$</li>
    <li>Ekspresi $M = \frac{\mu_0 N_1 N_2 \pi r_2^2}{l_1}$</li>
    <li>Perbandingan $k = r_2/r_1$ saat panjang sama</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari solenoid luar $r_1$ dan dalam $r_2$ ($\mathrm{m}$); panjang solenoid luar $l_1$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Asumsikan solenoid luar panjang ($l_1 \gg r_1$) sehingga $B_1$ seragam di tengah. Kalikan $B_1$ dengan luas penampang dalam $A_2 = \pi r_2^2$ dan $N_2$, lalu bagi dengan $I_1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Solenoid luar ($l_1 = 0{,}20\,\mathrm{m}$, $N_1 = 400$, $r_1 = 2{,}0\,\mathrm{cm}$) melingkupi solenoid dalam ($N_2 = 100$, $r_2 = 1{,}0\,\mathrm{cm}$, $l_2 = l_1$). Maka $M = (4\pi\times 10^{-7})(400)(100)\pi(0{,}01)^2 / 0{,}20 \approx 79{,}0\,\mu\mathrm{H}$. Latihan: Berapa koefisien kopling $k$ bila kedua solenoid memiliki panjang sama? Jawaban: $k = r_2/r_1 = 0{,}50$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan efek ujung (end effect) solenoid pendek. Sumber: Griffiths (2023); Hurley &amp; Wölfle (2013).</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi geometri tentang bagaimana fluks yang tidak tertaut menghasilkan $k &lt; 1$ (Bab 8). Sumber: Griffiths (2023); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan luas penampang solenoid luar $A_1$ alih-alih penampang solenoid dalam $A_2$ ketika menghitung fluks bersama.</p>
  </details>
  <details>
  <summary><h3>D. Energi Sistem Tiga Kumparan atau Lebih (Bentuk Matriks)</h3></summary>
  <p><strong>Catatan:</strong> Memperluas konsep energi magnetik dan kopling ke transformator multi-belitan ($n$ port).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menulis dan mengevaluasi energi magnetik total sistem $n$-belitan dalam bentuk kuadratik matriks.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan tegangan vektor $\mathbf{v} = \mathbf{L}\,d\mathbf{i}/dt$</li>
    <li>Energi total $W_m = \frac{1}{2}\mathbf{i}^T \mathbf{L} \mathbf{i} = \frac{1}{2}\sum_p L_p i_p^2 + \sum_{p&lt;q} M_{pq} i_p i_q$</li>
    <li>Syarat fisis matriks $\mathbf{L}$ simetris dan semi-definit positif</li>
    <li>Aplikasi pada transformator push-pull dan belitan bantu (auxiliary winding)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor arus $\mathbf{i} \in \mathbb{R}^n$; matriks induktansi $\mathbf{L} \in \mathbb{R}^{n\times n}$ ($\mathrm{H}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Isi diagonal utama dengan induktansi diri $L_p$, dan elemen luar diagonal dengan $M_{pq} = M_{qp}$ (positif jika searah titik, negatif jika berlawanan). Periksa semua nilai eigen $\lambda_i \ge 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sistem tiga belitan identik dengan $L = 1{,}0\,\mathrm{mH}$ dan $M_{pq} = 0{,}90\,\mathrm{mH}$ untuk semua $p\neq q$. Bila $i_1 = i_2 = i_3 = 1{,}0\,\mathrm{A}$ (searah semua), energi total $W_m = \frac{1}{2}(3\times 1{,}0 + 2\times 3\times 0{,}90) = 4{,}2\,\mathrm{mJ}$. Latihan: Hitung energi jika arus hanya mengalir di belitan 1 ($1{,}0\,\mathrm{A}$) dan belitan 2 ($-1{,}0\,\mathrm{A}$). Jawaban: $W_m = \frac{1}{2}(1 + 1 - 2\times 0{,}90) = 0{,}10\,\mathrm{mJ}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi seluruh belitan beroperasi di bawah batas saturasi inti.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan analisis interleaving dan belitan terkopel multi-output pada Bab 16. Sumber: Erickson &amp; Maksimović (2020); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan suku luar diagonal $M_{pq} i_p i_q$ dua kali lipat saat indeks $(p,q)$ sudah dijumlahkan untuk seluruh $p\neq q$.</p>
  </details>
  <details>
  <summary><h3>E. Metode Pengukuran Laboratorium Induktansi Mutual $M$</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur cepat mengukur $M$ dan $k$ di laboratorium menggunakan LCR meter standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan besar dan polaritas $M$ melalui uji seri-membantu dan seri-melawan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Koneksi seri membantu (series-aiding): $L_a = L_1 + L_2 + 2M$</li>
    <li>Koneksi seri melawan (series-opposing): $L_o = L_1 + L_2 - 2M$</li>
    <li>Rumus diferensial $M = (L_a - L_o)/4$</li>
    <li>Alternatif pengukuran rasio tegangan terbuka $v_2/v_1 = M/L_1$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi seri membantu $L_a$ ($\mathrm{H}$); induktansi seri melawan $L_o$ ($\mathrm{H}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur $L_1$, $L_2$, lalu hubungkan satu ujung kumparan 1 dan 2 secara seri untuk membaca $L_a$. Balik sambungan salah satu kumparan untuk membaca $L_o$. Hitung $M = |L_a - L_o|/4$ dan $k = M/\sqrt{L_1 L_2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Hasil ukur LCR meter pada 10 kHz menunjukkan $L_1 = 200\,\mu\mathrm{H}$, $L_2 = 800\,\mu\mathrm{H}$, $L_a = 1760\,\mu\mathrm{H}$, $L_o = 240\,\mu\mathrm{H}$. Maka $M = (1760 - 240)/4 = 380\,\mu\mathrm{H}$ dan $k = 380/\sqrt{160000} = 0{,}95$. Latihan: Jika salah membalik polaritas tanpa disadari dan $L_a &lt; L_o$, apakah nilainya salah? Jawaban: Tidak, ambil nilai mutlak $|L_a - L_o|/4$ dan konfigurasi yang lebih besar adalah posisi membantu.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan frekuensi ukur jauh di bawah frekuensi resonansi mandiri (self-resonant frequency) kumparan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke konvensi titik Bab 7 dan uji hubung singkat Bab 8/Bab 18. Sumber: Hurley &amp; Wölfle (2013); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi selisih $L_a - L_o$ dengan 2 alih-alih 4 sehingga nilai $M$ meleset dua kali lipat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Konvensi Titik (Dot Convention) dan Induktor Terkopel</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengatur penentuan tanda polaritas tegangan dan fluks pada kumparan terkopel melalui konvensi titik serta menganalisis sambungan seri dan paralelnya.</p>
  <details>
  <summary><h3>A. Aturan Fisis Konvensi Titik dan Arah Fluks</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan konvensi titik dari aturan tangan kanan arah lilitan di sekitar inti bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan tanda suku $M\,di/dt$ dengan tepat berdasarkan posisi titik dan arah referensi arus.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus masuk ke terminal bertitik pada kumparan 1 menghasilkan fluks searah dengan arus masuk ke terminal bertitik pada kumparan 2</li>
    <li>Aturan tegangan: $v_1 = L_1\frac{di_1}{dt} + M\frac{di_2}{dt}$ bila $i_1, i_2$ keduanya masuk ke titik</li>
    <li>Pembalikan tanda menjadi $-M$ bila salah satu arus keluar dari titik</li>
    <li>Penentuan titik fisik melalui arah gulungan pada bobin inti</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Terminal bertitik; arus primer $i_1$ dan sekunder $i_2$ ($\mathrm{A}$); polaritas ggl mutual $\pm M\,di/dt$ ($\mathrm{V}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tetapkan arah arus dan polaritas tegangan pasif pada tiap kumparan terlebih dahulu. Jika kedua arus sama-sama masuk (atau sama-sama keluar) titik, gunakan $+M$; jika satu masuk dan satu keluar, gunakan $-M$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan 1 ($L_1 = 2\,\mathrm{mH}$) dan kumparan 2 ($L_2 = 8\,\mathrm{mH}$, $M = 3{,}6\,\mathrm{mH}$) memiliki $i_1$ masuk titik dan $i_2$ keluar titik. Jika $di_1/dt = 100\,\mathrm{A/s}$ dan $di_2/dt = 20\,\mathrm{A/s}$, maka $v_1 = 2(0{,}1) - 3{,}6(0{,}02) = 0{,}128\,\mathrm{V}$ (positif di titik). Latihan: Hitung $v_2$ (positif di titik) dengan kondisi sama. Jawaban: $v_2 = -L_2\,di_2/dt + M\,di_1/dt = -0{,}16 + 0{,}36 = +0{,}20\,\mathrm{V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak bergantung pada apakah kumparan disusun pada satu kaki atau dua kaki terpisah selama fluks bersama ditandai.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: definisi $M$ di Bab 6. Menjadi landasan transformator Bab 9 dan flyback Bab 16. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis kedua persamaan selalu bertanda $+M$ tanpa memeriksa apakah arus sekunder memasuki atau meninggalkan terminal bertitik.</p>
  </details>
  <details>
  <summary><h3>B. Sambungan Seri Membantu dan Seri Melawan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan induktansi ekuivalen dua kumparan terkopel yang dirangkai seri pada kedua kemungkinan polaritas titik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $L_{\text{eq}}$ dan distribusi tegangan pada masing-masing kumparan terkopel seri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Seri membantu: $L_{\text{eq}} = L_1 + L_2 + 2M$</li>
    <li>Seri melawan: $L_{\text{eq}} = L_1 + L_2 - 2M$</li>
    <li>Contoh ekstrem $L_1 = L_2 = L$, $k=1$: $L_a = 4L$ vs $L_o = 0$</li>
    <li>Aplikasi pada common-mode choke (memperbesar $L_{\text{CM}}$, meniadakan $L_{\text{DM}}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi ekuivalen seri $L_{\text{eq}}$ ($\mathrm{H}$); arus bersama $i(t)$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $i_1 = i_2 = i$ untuk sambungan membantu (titik-ke-non-titik) atau $i_1 = -i_2 = i$ untuk melawan (titik-ke-titik). Jumlahkan $v_{\text{tot}} = v_1 + v_2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Common-mode choke memiliki dua belitan identik $L_1 = L_2 = 10\,\mathrm{mH}$ dengan $k = 0{,}995$ ($M = 9{,}95\,\mathrm{mH}$). Untuk arus diferensial (berlawanan titik), $L_{\text{DM}} = 10 + 10 - 19{,}9 = 0{,}10\,\mathrm{mH}$ (fluks saling meniadakan). Untuk arus common-mode (searah titik), $L_{\text{CM}} = 39{,}9\,\mathrm{mH}$. Latihan: Berapa impedansi fluks total per lilit pada arus diferensial jika $k = 0{,}999$? Jawaban: $L_{\text{DM}} = 20 - 19{,}98 = 0{,}02\,\mathrm{mH}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada arus diferensial sangat besar, induktansi sisa $L_{\text{DM}}$ ditentukan oleh fluks bocor.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terhubung ke pembahasan fluks bocor Bab 8. Sumber: Kazimierczuk (2014); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira common-mode choke mudah jenuh oleh arus beban DC besar; padahal MMF arus beban diferensial saling meniadakan di dalam inti.</p>
  </details>
  <details>
  <summary><h3>C. Sambungan Paralel Kumparan Terkopel</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan induktansi ekuivalen dua kumparan terkopel yang dirangkai paralel dan memeriksa syarat pembagian arus seimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $L_{\text{eq}}$ paralel serta menjelaskan bahaya arus sirkulasi jika $L_1 \neq L_2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan paralel membantu: $L_{\text{eq}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 - 2M}$</li>
    <li>Persamaan paralel melawan: $L_{\text{eq}} = \frac{L_1 L_2 - M^2}{L_1 + L_2 + 2M}$</li>
    <li>Kasus simetris $L_1 = L_2 = L$: $L_{\text{eq,aid}} = \frac{L+M}{2}$ dan $L_{\text{eq,opp}} = \frac{L-M}{2}$</li>
    <li>Konsekuensi ketidakcocokan lilitan paralel (arus sirkulasi besar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi ekuivalen paralel $L_{\text{eq}}$ ($\mathrm{H}$); tegangan bersama $v(t)$ ($\mathrm{V}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Selesaikan sistem $\begin{bmatrix} L_1 &amp; \pm M \\ \pm M &amp; L_2 \end{bmatrix} \begin{bmatrix} di_1/dt \\ di_2/dt \end{bmatrix} = \begin{bmatrix} v \\ v \end{bmatrix}$ lalu jumlahkan $di/dt = di_1/dt + di_2/dt$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dua belitan identik $L_1 = L_2 = 100\,\mu\mathrm{H}$ dengan $M = 98\,\mu\mathrm{H}$ dirangkai paralel membantu (titik digabung). Maka $L_{\text{eq}} = (100 + 98)/2 = 99\,\mu\mathrm{H}$ (hampir sama dengan $L_1$, bukan $50\,\mu\mathrm{H}$!). Latihan: Hitung $L_{\text{eq}}$ jika kedua belitan terbalik polaritasnya (melawan). Jawaban: $(100 - 98)/2 = 1{,}0\,\mu\mathrm{H}$ (hampir hubung singkat!).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi resistansi DC kedua belitan diabaikan dalam perhitungan induktansi murni.</p>
  <h4>Keterkaitan</h4>
  <p>Penting untuk belitan paralel arus besar pada transformator frekuensi tinggi di Bab 11. Sumber: Hurley &amp; Wölfle (2013); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus paralel biasa $L_1 L_2/(L_1+L_2)$ untuk dua kumparan yang tergulung di inti yang sama tanpa memperhitungkan $M$.</p>
  </details>
  <details>
  <summary><h3>D. Model T (Tee) Tanpa Kopling Magnetik dari Dua Kumparan Terkopel</h3></summary>
  <p><strong>Catatan:</strong> Mengubah pasangan induktor terkopel tiga-terminal menjadi rangkaian ekivalen T dari tiga induktor terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan elemen cabang $L_1 - M$, $L_2 - M$, dan $M$ pada analisis rangkaian.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat kesetaraan terminal saat salah satu ujung terhubung bersama</li>
    <li>Induktor seri primer $L_1 - M$, seri sekunder $L_2 - M$, dan cabang shunt $M$</li>
    <li>Munculnya nilai induktansi negatif matematis bila $M &gt; L_1$ (misal $N_2 \gg N_1$)</li>
    <li>Penerapan langsung untuk simulasi SPICE dan pemodelan rangkaian</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Elemen T: $L_a = L_1 - M$, $L_b = L_2 - M$, $L_m = M$ ($\mathrm{H}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan kedua kumparan memiliki satu titik simpul bersama. Jika sambungan searah titik (titik di ujung bebas), cabang shunt bernilai $+M$; jika titik di simpul bersama, balik tanda menjadi $-M$ di cabang shunt dan $+M$ di lengan seri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan $L_1 = 5\,\mathrm{mH}$, $L_2 = 5\,\mathrm{mH}$, $M = 4{,}8\,\mathrm{mH}$ memiliki model T: $L_a = L_b = 0{,}20\,\mathrm{mH}$, $L_m = 4{,}8\,\mathrm{mH}$. Latihan: Untuk $L_1 = 1\,\mathrm{mH}$, $L_2 = 16\,\mathrm{mH}$, $M = 3{,}8\,\mathrm{mH}$, hitung elemen T. Jawaban: $L_a = -2{,}8\,\mathrm{mH}$, $L_b = 12{,}2\,\mathrm{mH}$, $L_m = 3{,}8\,\mathrm{mH}$ (nilai negatif sah sebagai model ekuivalen matematis selama matriks $\mathbf{L}$ tetap definit positif).</p>
  <h4>Batas Cakupan</h4>
  <p>Model T asli hanya berlaku secara langsung untuk sistem tiga-terminal tanpa isolasi galvanik; untuk isolasi penuh gunakan model dengan transformator ideal (Bab 10).</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual menuju model ekuivalen transformator praktis Bab 10. Sumber: Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira induktor negatif pada model T berarti komponen fisis mustahil dibuat; itu hanyalah artefak pilihan referensi rasio lilitan $1:1$.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan Polaritas Titik Secara Eksperimental di Laboratorium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode aman memverifikasi letak titik fisik pada transformator atau induktor terkopel yang belum berlabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan posisi terminal bertitik dengan osiloskop dua kanal atau uji tegangan rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode osiloskop AC tegangan rendah dan perbandingan fase (sefase vs $180^\circ$)</li>
    <li>Metode baterai DC sesaat (tendangan jarum voltmeter analog saat saklar ditutup)</li>
    <li>Pengamanan batas tegangan dan arus agar inti tidak jenuh saat uji</li>
    <li>Tanda bahaya jika memasang polaritas terbalik pada penyearah atau belitan paralel</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Beda fase tegangan primer–sekunder $\Delta\phi$ ($0^\circ$ atau $180^\circ$); tegangan uji $V_{\text{test}}$ ($\mathrm{V}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tegangan sinus amplitudo kecil pada kumparan 1 (frekuensi di atas batas saturasi inti). Amati $v_1$ dan $v_2$ secara simultan pada osiloskop dengan referensi ground terpisah/probe diferensial. Ujung yang sefase positif dengan ujung bertitik primer adalah ujung bertitik sekunder.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sinyal sinus $1{,}0\,\mathrm{V_{pp}}$ frekuensi $10\,\mathrm{kHz}$ diberikan ke primer. Jika tegangan di pin 3 relatif terhadap pin 4 sefase dengan pin 1 relatif terhadap pin 2, maka pasangan $(1,3)$ memiliki tanda titik sama. Latihan: Mengapa uji baterai DC hanya menunjukkan tegangan sesaat saat saklar ditutup dan dibuka? Jawaban: Karena menurut hukum Faraday $v_2 = M\,di_1/dt$, tegangan induksi hanya muncul ketika arus berubah.</p>
  <h4>Batas Cakupan</h4>
  <p>Jangan menggunakan ground osiloskop yang terhubung bumi secara langsung pada kedua sisi transformator bertegangan jala-jala.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan prosedur karakterisasi dan audit energi pada Bab 18. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kedua klip ground osiloskop ke primer dan sekunder saat primer masih terhubung ke sumber tanpa isolasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Fluks Bocor (Leakage Flux) dan Induktansi Bocor pada Belitan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan fluks bersama dan fluks bocor, menghitung induktansi bocor dari koefisien kopling maupun geometri jendela belitan, serta menjelaskan teknik interleaving.</p>
  <details>
  <summary><h3>A. Pemisahan Fluks Bersama ($\Phi_m$) dan Fluks Bocor ($\Phi_{\ell 1}, \Phi_{\ell 2}$)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan fluks total setiap kumparan menjadi bagian yang menaut kedua belitan dan bagian yang hanya menaut belitannya sendiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan antara induktansi magnetisasi $L_m$, induktansi bocor $L_{\ell}$, dan koefisien kopling $k$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dekomposisi $\Phi_1 = \Phi_{\ell 1} + \Phi_m$ dan $\Phi_2 = \Phi_{\ell 2} + \Phi_m$</li>
    <li>Induktansi bocor primer $L_{\ell 1} = (1-k)L_1$ bila rasio bocor simetris</li>
    <li>Bentuk umum $L_{\ell 1} = L_1 - \frac{N_1}{N_2}M$ dan $L_{\ell 2} = L_2 - \frac{N_2}{N_1}M$</li>
    <li>Alasan induktansi bocor selalu memicu lonjakan tegangan saat arus diputus mendadak</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks bocor $\Phi_{\ell 1}, \Phi_{\ell 2}$ ($\mathrm{Wb}$); induktansi magnetisasi $L_m$ ($\mathrm{H}$); induktansi bocor $L_{\ell 1}, L_{\ell 2}$ ($\mathrm{H}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada model transformator dengan rasio $a = N_1/N_2$, hitung $L_{m1} = a M$, lalu $L_{\ell 1} = L_1 - L_{m1}$ dan $L_{\ell 2} = L_2 - M/a$. Periksa hubungan $L_{\text{sc1}} = L_1(1 - k^2)$ saat sekunder dihubung singkat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator memiliki $L_1 = 1{,}0\,\mathrm{mH}$, $L_2 = 0{,}25\,\mathrm{mH}$ ($a = 2$), dan $k = 0{,}98$. Maka $M = 0{,}98\sqrt{0{,}25} = 0{,}49\,\mathrm{mH}$. $L_{m1} = 2(0{,}49) = 0{,}98\,\mathrm{mH}$, $L_{\ell 1} = 0{,}020\,\mathrm{mH} = 20\,\mu\mathrm{H}$, dan $L_{\ell 2} = 0{,}25 - 0{,}245 = 5{,}0\,\mu\mathrm{H}$. Latihan: Hitung induktansi hubung singkat dari sisi primer $L_{\text{sc1}} = L_1(1-k^2)$. Jawaban: $1{,}0(1 - 0{,}9604) = 39{,}6\,\mu\mathrm{H} \approx L_{\ell 1} + a^2 L_{\ell 2}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi $k$ diukur pada frekuensi kerja jauh di bawah resonansi kapasitansi belitan.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 6 (kopling) dengan rangkaian ekuivalen Bab 10 dan snubber Bab 16. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $L_{\ell 1}$ hasil uji hubung singkat dengan total $L_{\ell 1} + a^2 L_{\ell 2}$ tanpa menyadari uji hubung singkat mengukur keduanya secara seri.</p>
  </details>
  <details>
  <summary><h3>B. Energi Fluks Bocor di dalam Jendela Belitan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik energi medan magnetik bocor di ruang celah antar-belitan primer dan sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung induktansi bocor terujuk ke primer dari geometri lebar jendela, panjang belitan rata-rata, dan tebal lapisan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Distribusi MMF linear di dalam jendela belitan dari $0$ hingga $N_1 I_1$</li>
    <li>Integral energi $W_{\ell} = \frac{\mu_0}{2}\iiint H(x)^2\,dV$</li>
    <li>Rumus klasik belitan konsentris non-interleaved: $L_{\ell 1} = \frac{\mu_0 N_1^2 \cdot \text{MLT}}{b_w}\left(d_i + \frac{t_p + t_s}{3}\right)$</li>
    <li>Faktor $1/3$ dari integral $\int_0^1 u^2\,du$ pada distribusi medan linear</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Panjang lilitan rata-rata $\text{MLT}$ ($\mathrm{m}$); lebar jendela bobin $b_w$ ($\mathrm{m}$); tebal lapisan primer/sekunder $t_p, t_s$ ($\mathrm{m}$); tebal isolasi antar-belitan $d_i$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $L_{\ell 1} = \frac{2 W_{\ell}}{I_1^2}$. Pastikan semua dimensi dalam meter agar satuan $L_{\ell 1}$ langsung dalam henry.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Belitan konsentris memiliki $N_1 = 40$, $\text{MLT} = 0{,}06\,\mathrm{m}$, $b_w = 0{,}02\,\mathrm{m}$, $t_p = 2\,\mathrm{mm}$, $t_s = 2\,\mathrm{mm}$, dan isolasi $d_i = 0{,}5\,\mathrm{mm}$. Faktor tebal efektif $= 0{,}5 + 4/3 = 1{,}833\,\mathrm{mm}$. Maka $L_{\ell 1} = \frac{(4\pi\times 10^{-7})(1600)(0{,}06)}{0{,}02}(1{,}833\times 10^{-3}) \approx 11{,}1\,\mu\mathrm{H}$. Latihan: Jika $N_1$ dipangkas separuh menjadi 20, berapa $L_{\ell 1}$ baru (dimensi jendela tetap)? Jawaban: $11{,}1/4 \approx 2{,}77\,\mu\mathrm{H}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kelengkungan 3D ujung kepala kumparan dan efek arus eddy pada frekuensi sangat tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan langsung mengapa mengurangi $N_1$ atau memperlebar $b_w$ menekan $L_{\ell 1}$. Sumber: Hurley &amp; Wölfle (2013); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira fluks bocor disimpan di dalam inti feromagnetik; sebenarnya sebagian besar energi bocor berada di ruang udara/isolasi jendela belitan.</p>
  </details>
  <details>
  <summary><h3>C. Teknik Interleaving Belitan untuk Menekan Induktansi Bocor</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif bagaimana membagi belitan menjadi beberapa lapis berselang-seling (P–S–P) memotong puncak MMF dan energi bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengurangan faktor $L_{\ell}$ akibat interleaving $p$ antarmuka primer–sekunder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Profil MMF untuk susunan P–S (puncak $NI$) vs P/2–S–P/2 (puncak $NI/2$)</li>
    <li>Hukum penskalaan kasar $L_{\ell} \propto 1/p^2$ saat jumlah antarmuka $p$ dinaikkan</li>
    <li>Kompromi: kapasitansi parasitik antar-belitan naik (isu EMI mode-umum)</li>
    <li>Kompromi isolasi keselamatan (creeping &amp; clearance)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah antarmuka belitan primer–sekunder $p$ (misal $p=1$ untuk P–S, $p=2$ untuk P/2–S–P/2).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan puncak MMF di jendela: pada susunan $p$ lapis berselang-seling yang simetris, energi medan bocor turun mendekati faktor $1/p^2$ (dengan catatan tambahan isolasi $d_i$ antar-antarmuka tetap menambah sedikit volume).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah belitan P–S ($L_{\ell 1} = 12\,\mu\mathrm{H}$) menjadi susunan sandwich P/2–S–P/2 ($p=2$, mengabaikan tebal isolasi tambahan) memangkas $L_{\ell 1}$ menjadi sekitar $12/2^2 = 3{,}0\,\mu\mathrm{H}$! Latihan: Kira-kira berapa penurunan faktor bila digunakan 4 antarmuka simetris ($p=4$)? Jawaban: Sekitar $1/16$ ($6{,}25\%$) dari nilai non-interleaved.</p>
  <h4>Batas Cakupan</h4>
  <p>Nilai pasti dipengaruhi oleh tebal pita isolasi tambahan pada setiap antarmuka P–S.</p>
  <h4>Keterkaitan</h4>
  <p>Juga langsung mengurangi rugi efek kedekatan Dowell di Bab 11. Sumber: Dowell (1966); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan interleaving berlebihan tanpa memperhatikan syarat tegangan isolasi pengaman dan lonjakan arus kapasitif EMI.</p>
  </details>
  <details>
  <summary><h3>D. Induktansi Bocor sebagai Parameter yang Diinginkan vs Dihindari</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konteks aplikasi di mana $L_{\ell}$ wajib diminimalkan dan kapan justru sengaja dimanfaatkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi konsekuensi sistem dari nilai $L_{\ell}$ pada flyback, transformator daya, dan konverter resonan LLC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada flyback/forward: $L_{\ell}$ memicu lonjakan tegangan saklar $V_{\text{spike}}$ dan rugi snubber</li>
    <li>Pada transformator distribusi: $L_{\ell}$ membatasi arus hubung singkat tetapi menurunkan regulasi tegangan</li>
    <li>Pada konverter resonan (LLC): $L_{\ell}$ dapat diintegrasikan sebagai induktor resonan $L_r$</li>
    <li>Pengukuran cepat $L_{\ell}$ pada prototipe</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi bocor tersimpan per siklus $E_{\ell} = \frac{1}{2}L_{\ell 1} I_{\text{pk}}^2$ ($\mathrm{J}$); daya rugi klem $P_{\text{snub}} \ge E_{\ell} f_s$ ($\mathrm{W}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pada konverter flyback, hitung minimal disipasi energi bocor per detik: $P_{\text{leak}} = \frac{1}{2}L_{\ell 1} I_{\text{pk}}^2 f_s$ (bila tidak menggunakan rangkaian klem regeneratif).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flyback $f_s = 100\,\mathrm{kHz}$ dengan $I_{\text{pk}} = 3{,}0\,\mathrm{A}$ dan $L_{\ell 1} = 10\,\mu\mathrm{H}$. Energi bocor $E_{\ell} = 0{,}5(10\times 10^{-6})(9) = 45\,\mu\mathrm{J}$, sehingga daya yang dibuang di snubber minimal $4{,}5\,\mathrm{W}$! Latihan: Jika interleaving menekan $L_{\ell 1}$ menjadi $2{,}5\,\mu\mathrm{H}$, berapa daya rugi bocornya? Jawaban: $1{,}125\,\mathrm{W}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang nilai komponen kapasitor/resistor snubber secara penuh (dibahas ringkas di Bab 16).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis efisiensi transformator Bab 12 dan klem flyback Bab 16. Sumber: Erickson &amp; Maksimović (2020); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan $L_{\ell 1} = 10\,\mu\mathrm{H}$ karena tampak kecil dibanding $L_m = 500\,\mu\mathrm{H}$, padahal pada $f_s$ tinggi energi bocornya mendominasi panas snubber.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Induktansi Bocor melalui Uji Hubung Singkat</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan prosedur pengukuran $L_{\text{sc}}$ untuk memisahkan induktansi bocor dari induktansi magnetisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $L_{\text{sc}}$ dan koefisien kopling $k$ dari pasangan uji hubung terbuka dan hubung singkat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji hubung terbuka (open-circuit): mengukur $L_{\text{oc1}} = L_1$</li>
    <li>Uji hubung singkat (short-circuit): menghubung singkat sekunder untuk mengukur $L_{\text{sc1}} = L_1(1 - k^2)$</li>
    <li>Penurunan $k = \sqrt{1 - L_{\text{sc1}}/L_{\text{oc1}}}$</li>
    <li>Sumber galat: resistansi kawat jumper hubung singkat dan induktansi kabel probe</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi hubung terbuka $L_{\text{oc1}}$ ($\mathrm{H}$); induktansi hubung singkat $L_{\text{sc1}}$ ($\mathrm{H}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur $L_{\text{oc1}}$ dengan LCR meter pada frekuensi kerja. Hubung singkat terminal sekunder dengan kawat sangat pendek dan tebal, lalu ukur $L_{\text{sc1}}$. Hitung $k = \sqrt{1 - L_{\text{sc1}}/L_{\text{oc1}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengukuran memberikan $L_{\text{oc1}} = 500\,\mu\mathrm{H}$ dan $L_{\text{sc1}} = 10\,\mu\mathrm{H}$. Maka $k = \sqrt{1 - 10/500} = \sqrt{0{,}98} = 0{,}9899$. Latihan: Bila $L_{\text{oc1}} = 800\,\mu\mathrm{H}$ dan $k = 0{,}95$, berapa $L_{\text{sc1}}$ yang diharapkan? Jawaban: $800(1 - 0{,}9025) = 78\,\mu\mathrm{H}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan arus uji kecil sehingga inti tidak jenuh saat uji terbuka; gunakan frekuensi cukup tinggi sehingga $\omega L_{\text{sc1}} \gg R_{\text{sc}}$.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipraktikkan dalam audit parameter induktor dan transformator di Bab 18. Sumber: Hurley &amp; Wölfle (2013); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur $L_{\text{sc}}$ memakai kabel jepit buaya panjang sehingga induktansi kabel ($\sim 0{,}5\,\mu\mathrm{H}$) mencemari hasil pembacaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Transformator Ideal: Transfer Fluks dan Impedansi Pantulan</h2></summary>
<p><strong>Catatan:</strong> Bab ini merumuskan model transformator ideal sebagai batas teoretis ($\mu_r \to \infty$, $k = 1$, rugi nol) untuk memahami transformasi tegangan, arus, dan impedansi.</p>
  <details>
  <summary><h3>A. Asumsi Dasar dan Persamaan Tegangan–Arus Transformator Ideal</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan perbandingan tegangan dan arus dari hukum Faraday dan keseimbangan MMF saat reluktansi nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan rasio lilitan $a = N_1/N_2$ untuk menghitung tegangan, arus, dan daya seketika pada kedua port.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Empat syarat ideal: $\mu_r \to \infty$ ($\mathcal{R} = 0$), $k = 1$ (bocor nol), $R_w = 0$, rugi inti nol</li>
    <li>Hukum Faraday bersama: $v_1/v_2 = N_1/N_2 = a$</li>
    <li>Keseimbangan MMF: $N_1 i_1 = N_2 i_2$ sehingga $i_1/i_2 = 1/a$</li>
    <li>Kekekalan daya seketika: $v_1 i_1 = v_2 i_2$ (energi tersimpan bersih nol)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio lilitan $a = N_1/N_2$ (tak berdimensi); tegangan primer/sekunder $v_1, v_2$ ($\mathrm{V}$); arus $i_1, i_2$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan rasio $a = N_1/N_2$. Jika $a &gt; 1$, transformator bersifat penurun tegangan (step-down); jika $a &lt; 1$, bersifat penaik tegangan (step-up). Pastikan konvensi tanda arus sekunder keluar dari titik bila primer masuk titik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator ideal step-down $a = 10:1$ mendapat masukan $v_1 = 220\,\mathrm{V_{rms}}$ dan mencatu beban $i_2 = 5{,}0\,\mathrm{A_{rms}}$. Maka $v_2 = 22\,\mathrm{V_{rms}}$ dan $i_1 = 0{,}50\,\mathrm{A_{rms}}$, dengan daya semu $110\,\mathrm{VA}$ di kedua sisi. Latihan: Hitung $v_2$ dan $i_1$ jika beban meminta $10\,\mathrm{A_{rms}}$ pada rasio $a = 1:4$. Jawaban: $v_2 = 880\,\mathrm{V_{rms}}$, $i_1 = 40\,\mathrm{A_{rms}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal tidak memiliki arus magnetisasi maupun batas saturasi fluks; keduanya ditambahkan pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti dari model rangkaian ekuivalen Bab 10 dan perbandingan autotransformator Bab 13. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transformator ideal dapat mentransfer tegangan DC tunak; pada DC, $d\Phi/dt = 0$ sehingga tidak ada ggl induksi sekunder.</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Rapat Fluks Puncak dan Hukum Faraday Sinusoidal maupun Kotak</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tegangan eksitasi, frekuensi, luas inti $A_e$, dan jumlah lilitan $N$ untuk mencegah saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah lilitan minimum transformator pada gelombang sinusoidal ($4{,}44$) maupun gelombang kotak ($4{,}00$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gelombang sinusoidal: $V_{\text{rms}} = 4{,}44\,f N A_e B_{\text{pk}}$</li>
    <li>Gelombang kotak simetris (50% duty): $V_{\text{pk}} = 4{,}00\,f N A_e B_{\text{pk}}$</li>
    <li>Bentuk umum berbasis volt-detik: $B_{\text{pk}} = \frac{\int_0^{t_{\text{on}}} v\,dt}{2 N A_e}$ (eksitasi bipolar)</li>
    <li>Alasan menaikkan frekuensi $f$ mengecilkan ukuran fisik $N A_e$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi $f$ ($\mathrm{Hz}$); faktor bentuk gelombang ($k_f = 4{,}44$ sinus, $4{,}00$ kotak); luas efektif inti $A_e$ ($\mathrm{m^2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk gelombang sinus, gunakan $N = \frac{V_{\text{rms}}}{4{,}44 f A_e B_{\text{pk}}}$. Untuk gelombang kotak simetris, ganti $4{,}44$ dengan $4{,}00$ dan pakai $V_{\text{pk}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator daya sinus $220\,\mathrm{V_{rms}}$, $50\,\mathrm{Hz}$, $A_e = 10\,\mathrm{cm^2}$ ($10^{-3}\,\mathrm{m^2}$), dan $B_{\text{pk}} = 1{,}4\,\mathrm{T}$. Jumlah lilitan primer $N_1 = 220/(4{,}44\times 50\times 10^{-3}\times 1{,}4) = 708$ lilit. Latihan: Pada $f = 50\,\mathrm{kHz}$ (gelombang kotak $220\,\mathrm{V_{pk}}$, $A_e = 1{,}0\,\mathrm{cm^2}$, $B_{\text{pk}} = 0{,}20\,\mathrm{T}$), berapa $N_1$? Jawaban: $220/(4\times 5\times 10^4\times 10^{-4}\times 0{,}20) = 55$ lilit.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta $4{,}44 = \pi\sqrt{2}$ hanya berlaku eksak untuk sinus murni.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada analisis area product Bab 17. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai faktor $4{,}44$ untuk konverter gelombang kotak atau memakai $B_{\text{pk}} = 1{,}4\,\mathrm{T}$ pada ferit frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Transformasi Impedansi Pantulan (Reflected Impedance)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bagaimana impedansi beban di sekunder terlihat dari port primer melalui kuadrat rasio lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memindahkan resistor, induktor, atau kapasitor melintasi transformator ideal ke sisi primer maupun sekunder.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penurunan $Z_1 = \frac{V_1}{I_1} = \frac{a V_2}{I_2/a} = a^2 Z_2$</li>
    <li>Pemindahan dari primer ke sekunder: $Z_2' = Z_1/a^2$</li>
    <li>Pencocokan impedansi (maximum power transfer) pada audio dan RF</li>
    <li>Implikasi pada penyederhanaan rangkaian multi-lilitan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Impedansi beban sekunder $Z_2$ ($\Omega$); impedansi pantulan ke primer $Z_1'$ ($\Omega$); rasio $a = N_1/N_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Saat memindahkan elemen dari sekunder ke primer: kalikan $R, L$ dengan $a^2$, dan bagi $C$ dengan $a^2$. Saat memindahkan dari primer ke sekunder, lakukan kebalikannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Penguat audio memiliki impedansi keluaran $R_s = 800\,\Omega$ dan ingin mencatu speaker $R_L = 8\,\Omega$. Rasio lilitan pencocok impedansi adalah $a = \sqrt{R_s/R_L} = \sqrt{100} = 10:1$. Latihan: Jika kapasitor $C_2 = 100\,\mu\mathrm{F}$ dipasang di sekunder dengan $a = 10:1$, berapa kapasitansi pantulannya di sisi primer? Jawaban: $C_1' = C_2/a^2 = 1{,}0\,\mu\mathrm{F}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada komponen linear dalam batas frekuensi kerja transformator.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menyederhanakan rangkaian ekuivalen Bab 10. Sumber: Hurley &amp; Wölfle (2013); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan kapasitor dengan $a^2$ alih-alih membaginya dengan $a^2$ saat memantulkan dari sekunder ke primer.</p>
  </details>
  <details>
  <summary><h3>D. Isolasi Galvanik dan Keselamatan Tegangan Sentuh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat pemisahan lintasan arus DC/bumi antara sisi primer dan sekunder transformator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan isolasi fungsional, dasar, dan diperkuat (reinforced) serta peran kopling kapasitif parasitik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Putusnya lintasan konduksi galvanik antara primer dan sekunder</li>
    <li>Kapasitansi parasitik antar-belitan $C_{ps}$ sebagai jalur arus bocor AC</li>
    <li>Pencegahan ground loop dalam instrumentasi dan catu daya</li>
    <li>Batas standar keselamatan tegangan jala-jala (ringkasan konseptual; desain penuh di Bidang 04)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi antar-belitan $C_{ps}$ ($\mathrm{pF}$); tegangan isolasi uji $V_{\text{hipot}}$ ($\mathrm{kV}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi arus bocor kapasitif pada frekuensi $f$ dengan $I_{\text{leak}} = 2\pi f C_{ps} V_{\text{cm}}$. Pasang perisai Faraday (layar tembaga terbuka satu ujung) di antara P dan S bila arus bocor perlu diredam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kapasitansi parasitik $C_{ps} = 50\,\mathrm{pF}$ pada transformator 50 Hz ($220\,\mathrm{V_{rms}}$) memicu arus bocor $\sim 3{,}5\,\mu\mathrm{A}$. Namun pada tegangan common-mode switching 100 kHz sebesar $100\,\mathrm{V}$, arus bocor melonjak ke $3{,}1\,\mathrm{mA}$. Latihan: Mengapa layar Faraday tidak boleh membentuk satu lilitan tertutup di sekitar inti? Jawaban: Karena akan menjadi sekunder terhubung singkat yang membakar arus besar!</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan sertifikasi standar keselamatan IEC 60950/62368 atau desain isolasi tegangan tinggi (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda utama saat membandingkan transformator isolasi vs autotransformator pada Bab 13. Sumber: McLyman (2011); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira transformator isolasi memblokir seluruh gangguan frekuensi tinggi; gangguan common-mode tetap dapat menyeberang lewat $C_{ps}$.</p>
  </details>
  <details>
  <summary><h3>E. Transformator Multi-Belitan dan Penjumlahan Daya Ideal</h3></summary>
  <p><strong>Catatan:</strong> Memperluas model transformator ideal untuk satu primer yang mencatu beberapa sekunder secara serentak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus primer total dari sekumpulan beban sekunder yang berbeda tegangan dan rasio lilitannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hukum Faraday bersama untuk $m$ belitan: $v_1/N_1 = v_2/N_2 = \dots = v_m/N_m$</li>
    <li>Keseimbangan MMF umum: $N_1 i_1 = \sum_{k=2}^m N_k i_k$</li>
    <li>Transformator titik tengah (center-tapped) dengan dua setengah belitan sekunder</li>
    <li>Transfer daya total tanpa interaksi arus beban ideal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tiap sekunder $a_k = N_1/N_k$; arus sekunder $i_k$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung arus pantulan masing-masing sekunder $i_k' = i_k / a_k$, lalu jumlahkan secara vektor (atau skalar jika sefase) untuk mendapatkan $i_1 = \sum i_k'$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator ideal dengan $N_1 = 200$ lilit ($200\,\mathrm{V}$) memiliki sekunder $N_2 = 20$ lilit ($20\,\mathrm{V}$, $I_2 = 2{,}0\,\mathrm{A}$) dan $N_3 = 10$ lilit ($10\,\mathrm{V}$, $I_3 = 4{,}0\,\mathrm{A}$). Maka $I_1 = (20/200)(2) + (10/200)(4) = 0{,}20 + 0{,}20 = 0{,}40\,\mathrm{A}$ (daya input $80\,\mathrm{W}$ = daya output $40+40\,\mathrm{W}$). Latihan: Jika ada beban ketiga $N_4 = 40$ lilit dengan $I_4 = 1{,}0\,\mathrm{A}$, berapa $I_1$ total? Jawaban: $0{,}40 + 0{,}20 = 0{,}60\,\mathrm{A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada transformator praktis, regulasi silang (cross-regulation) dipengaruhi oleh induktansi bocor masing-masing sekunder.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman keluaran multi-rail konverter flyback pada Bab 16. Sumber: Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan arus sekunder secara langsung tanpa membagi dengan rasio lilitan masing-masing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transformator Praktis dan Rangkaian Ekuivalen</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi transformator ideal dengan arus magnetisasi, rugi inti, resistansi belitan, dan induktansi bocor dalam model ekuivalen T serta metode uji identifikasi parameternya.</p>
  <details>
  <summary><h3>A. Arus Magnetisasi ($i_m$) dan Komponen Rugi Inti ($i_c$)</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan cabang eksitasi paralel ($L_m \parallel R_c$) untuk memodelkan kebutuhan fluks inti dan rugi inti tanpa beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan arus tanpa beban $I_0$ menjadi komponen magnetisasi reaktif $I_m$ dan komponen rugi inti aktif $I_c$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus tanpa beban $I_0 = I_c + I_m$ (secara fasor $I_0 = \sqrt{I_c^2 + I_m^2}$)</li>
    <li>Resistansi rugi inti $R_c = V_1^2/P_c$ (dengan $P_c$ dari Buku 14)</li>
    <li>Induktansi magnetisasi $L_m = N_1^2 / \mathcal{R}_m$ dan arus $I_m = V_1/(\omega L_m)$</li>
    <li>Faktor daya sangat rendah pada kondisi tanpa beban</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus tanpa beban $I_0$ ($\mathrm{A}$); resistansi rugi inti $R_c$ ($\Omega$); induktansi magnetisasi $L_m$ ($\mathrm{H}$); rugi inti $P_c$ ($\mathrm{W}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dari uji tanpa beban ($V_1, I_0, P_0$), hitung $R_c = V_1^2 / P_0$, $I_c = P_0 / V_1$, $I_m = \sqrt{I_0^2 - I_c^2}$, dan $X_m = V_1 / I_m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $220\,\mathrm{V}$, $50\,\mathrm{Hz}$ pada uji tanpa beban menarik $I_0 = 0{,}20\,\mathrm{A}$ dan $P_0 = 11\,\mathrm{W}$. Maka $I_c = 11/220 = 0{,}050\,\mathrm{A}$, $R_c = 48400/11 = 4400\,\Omega$, $I_m = \sqrt{0{,}04 - 0{,}0025} = 0{,}194\,\mathrm{A}$, dan $X_m = 220/0{,}194 = 1136\,\Omega$ ($L_m = 3{,}62\,\mathrm{H}$). Latihan: Berapa faktor daya tanpa beban transformator ini? Jawaban: $\cos\phi_0 = 0{,}050/0{,}20 = 0{,}25$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan distorsi harmonik ke-3 arus magnetisasi akibat nonlinieritas B–H.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan nilai $P_c$ yang metode hitung intinya diselesaikan di Buku 14. Sumber: Hurley &amp; Wölfle (2013); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan $I_c$ dan $I_m$ secara skalar alih-alih secara kuadratur (vektor).</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Ekuivalen Lengkap (Model T) dan Pendekatan L</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan $R_1, L_{\ell 1}, R_c, L_m, R_2, L_{\ell 2}$ bersama transformator ideal dalam satu diagram model T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk seluruh parameter sekunder ke sisi primer untuk memperoleh rangkaian ekuivalen T dan pendekatan L.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Elemen seri primer ($R_1, j\omega L_{\ell 1}$) dan sekunder ($R_2, j\omega L_{\ell 2}$)</li>
    <li>Pemantulan ke primer: $R_2' = a^2 R_2$, $X_{\ell 2}' = a^2 X_{\ell 2}$</li>
    <li>Pendekatan kantilever (L): $R_{\text{eq}} = R_1 + R_2'$, $X_{\text{eq}} = X_{\ell 1} + X_{\ell 2}'$</li>
    <li>Validitas pendekatan L saat $I_0 \ll I_{1,\text{rated}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistansi seri ekuivalen $R_{\text{eq}}$ ($\Omega$); reaktansi bocor ekuivalen $X_{\text{eq}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk beban penuh, geser cabang eksitasi $(R_c \parallel X_m)$ ke terminal input sehingga elemen seri primer dan pantulan sekunder dapat langsung digabung menjadi $Z_{\text{eq}} = R_{\text{eq}} + j X_{\text{eq}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $a = 10$ memiliki $R_1 = 2{,}0\,\Omega$, $R_2 = 0{,}015\,\Omega$, $X_{\ell 1} = 4{,}0\,\Omega$, $X_{\ell 2} = 0{,}035\,\Omega$. Maka $R_{\text{eq}} = 2{,}0 + 100(0{,}015) = 3{,}5\,\Omega$ dan $X_{\text{eq}} = 4{,}0 + 100(0{,}035) = 7{,}5\,\Omega$. Latihan: Hitung besar impedansi seri $|Z_{\text{eq}}|$ pada sisi primer. Jawaban: $\sqrt{3{,}5^2 + 7{,}5^2} = 8{,}28\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan L kurang akurat jika arus magnetisasi mencapai $&gt;10\%$ arus beban penuh (misal pada inti bercelah).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan regulasi tegangan Bab 10C dan efisiensi Bab 12. Sumber: Hurley &amp; Wölfle (2013); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $R_2$ dan $X_{\ell 2}$ dengan $a^2$ saat memasukkannya ke satu rangkaian bersama $R_1$.</p>
  </details>
  <details>
  <summary><h3>C. Uji Hubung Terbuka dan Hubung Singkat untuk Identifikasi Parameter</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan langkah ekstraksi lengkap parameter model ekuivalen dari dua pengujian standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_c, X_m, R_{\text{eq}}, X_{\text{eq}}$ dari data terukur tegangan, arus, dan daya aktif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji hubung terbuka (OC): dilakukan pada tegangan nominal (biasanya di sisi tegangan rendah demi keselamatan)</li>
    <li>Uji hubung singkat (SC): tegangan diturunkan hingga arus mencapai nominal</li>
    <li>Ekstraksi $R_{\text{eq}} = P_{\text{sc}}/I_{\text{sc}}^2$ dan $Z_{\text{eq}} = V_{\text{sc}}/I_{\text{sc}}$</li>
    <li>Alasan rugi inti pada uji SC dapat diabaikan ($V_{\text{sc}} \ll V_{\text{nom}}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Data uji SC: $V_{\text{sc}}, I_{\text{sc}}, P_{\text{sc}}$; data uji OC: $V_{\text{oc}}, I_{\text{oc}}, P_{\text{oc}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $Z_{\text{eq}} = V_{\text{sc}}/I_{\text{sc}}$, $R_{\text{eq}} = P_{\text{sc}}/I_{\text{sc}}^2$, dan $X_{\text{eq}} = \sqrt{Z_{\text{eq}}^2 - R_{\text{eq}}^2}$. Asumsikan pembagian simetris $X_{\ell 1} = X_{\ell 2}' = X_{\text{eq}}/2$ jika tidak ada data geometri.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji SC di sisi primer menghasilkan $V_{\text{sc}} = 15\,\mathrm{V}$, $I_{\text{sc}} = 2{,}0\,\mathrm{A}$, $P_{\text{sc}} = 16\,\mathrm{W}$. Maka $Z_{\text{eq}} = 7{,}5\,\Omega$, $R_{\text{eq}} = 16/4 = 4{,}0\,\Omega$, dan $X_{\text{eq}} = \sqrt{56{,}25 - 16} = 6{,}34\,\Omega$. Latihan: Jika $V_{\text{nom}} = 220\,\mathrm{V}$, berapa persen tegangan impedansi hubung singkatnya? Jawaban: $(15/220)\times 100\% = 6{,}82\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hasil $R_{\text{eq}}$ uji SC sudah mencakup efek AC pada frekuensi uji, berbeda dari pengukuran ohmmeter DC.</p>
  <h4>Keterkaitan</h4>
  <p>Terhubung langsung dengan audit rugi tembaga Bab 11–12. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan uji hubung singkat dengan tegangan nominal penuh sehingga merusak belitan.</p>
  </details>
  <details>
  <summary><h3>D. Regulasi Tegangan Akibat Impedansi Seri</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan tegangan sekunder dari kondisi tanpa beban ke beban penuh untuk berbagai faktor daya beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase regulasi tegangan (VR) menggunakan pendekatan fasor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Definisi $\text{VR} = \frac{V_{2,\text{nl}} - V_{2,\text{fl}}}{V_{2,\text{fl}}} \times 100\%$</li>
    <li>Pendekatan linier: $\text{VR} \approx \frac{I_1(R_{\text{eq}}\cos\theta + X_{\text{eq}}\sin\theta)}{V_1}\times 100\%$</li>
    <li>Efek beban induktif (lagging: VR positif besar) vs beban kapasitif (leading: tegangan bisa naik!)</li>
    <li>Upaya menjaga VR kecil ($&lt;5\%$ pada transformator kecil, $&lt;2\%$ pada daya besar)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut beban $\theta$ (positif untuk lagging); tegangan tanpa beban $V_{2,\text{nl}}$ dan beban penuh $V_{2,\text{fl}}$ ($\mathrm{V}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan nilai $R_{\text{eq}}, X_{\text{eq}}$ dari uji SC pada arus beban penuh $I_1$. Substitusi $\cos\theta$ dan $\sin\theta$ dengan tanda sesuai jenis beban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $220\,\mathrm{V}$, $I_1 = 2{,}0\,\mathrm{A}$, $R_{\text{eq}} = 4{,}0\,\Omega$, $X_{\text{eq}} = 6{,}0\,\Omega$ mencatu beban lagging $\cos\theta = 0{,}80$ ($\sin\theta = 0{,}60$). $\text{VR} \approx \frac{2(4\times 0{,}8 + 6\times 0{,}6)}{220}\times 100\% = 6{,}18\%$. Latihan: Hitung VR bila beban resistif murni ($\cos\theta = 1, \sin\theta = 0$). Jawaban: $\frac{8}{220}\times 100\% = 3{,}64\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk fasor sinusoidal ini cukup sebagai antarmuka; analisis rangkaian AC lanjutan berada di Buku 46.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi performa praktis transformator sebelum masuk ke analisis rugi AC belitan di Bab 11. Sumber: Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tanda $+$ untuk $\sin\theta$ pada beban kapasitif (leading) sehingga salah memprediksi penurunan tegangan.</p>
  </details>
  <details>
  <summary><h3>E. Kapasitansi Parasitik Belitan dan Frekuensi Resonansi Mandiri (SRF)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas frekuensi atas operasi induktor dan transformator akibat kapasitansi antar-lilitan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi resonansi mandiri $f_{\text{SRF}}$ dan menentukan rentang frekuensi kerja aman komponen magnetik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Asal kapasitansi parasitik $C_p$: antar-lilitan se-lapis, antar-lapis, dan belitan-ke-inti</li>
    <li>Model RLC paralel sederhana dan $f_{\text{SRF}} = \frac{1}{2\pi\sqrt{L C_p}}$</li>
    <li>Perilaku berubah dari induktif ($f &lt; f_{\text{SRF}}$) menjadi kapasitif ($f &gt; f_{\text{SRF}}$)</li>
    <li>Cara menurunkan $C_p$: lilitan satu lapis, slot terpisah, atau sectioned bobbin</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitansi parasitik total $C_p$ ($\mathrm{pF}$); frekuensi resonansi mandiri $f_{\text{SRF}}$ ($\mathrm{Hz}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Ukur puncak impedansi $|Z(f)|$ menggunakan penganalisis impedansi untuk mendapatkan $f_{\text{SRF}}$, lalu hitung $C_p = \frac{1}{(2\pi f_{\text{SRF}})^2 L}$. Operasikan induktor pada $f \le 0{,}2\text{–}0{,}3\,f_{\text{SRF}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor $L = 100\,\mu\mathrm{H}$ memiliki kapasitansi parasitik $C_p = 25\,\mathrm{pF}$. Maka $f_{\text{SRF}} = \frac{1}{2\pi\sqrt{10^{-4}\times 25\times 10^{-12}}} = 3{,}18\,\mathrm{MHz}$. Latihan: Jika frekuensi switching dinaikkan ke $1{,}0\,\mathrm{MHz}$, apakah harmonik ke-3 sudah berisiko beresonansi? Jawaban: Ya, harmonik ke-3 ($3{,}0\,\mathrm{MHz}$) sangat dekat dengan $f_{\text{SRF}} = 3{,}18\,\mathrm{MHz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan model matriks kapasitansi multi-lapis yang sangat rinci.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan batas atas frekuensi pengukuran LCR pada Bab 18. Sumber: Kazimierczuk (2014); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk banyak lapis kawat bolak-balik tanpa pita isolasi sehingga $C_p$ membengkak dan menjatuhkan $f_{\text{SRF}}$.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Efek Kulit, Efek Kedekatan Dowell, dan Kawat Litz</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa resistansi AC belitan ($R_{\text{ac}}$) melonjak drastis di atas resistansi DC ($R_{\text{dc}}$) pada frekuensi tinggi serta cara menekannya melalui kawat Litz dan foil.</p>
  <details>
  <summary><h3>A. Resistansi DC Belitan dan Pengaruh Suhu Tembaga</h3></summary>
  <p><strong>Catatan:</strong> Menghitung $R_{\text{dc}}$ dari panjang total kawat, penampang konduktor, dan kenaikan resistivitas terhadap suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $R_{\text{dc}}$ pada suhu ruang maupun suhu operasi panas ($100\,^\circ\mathrm{C}$) secara akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $R_{\text{dc}} = \rho(T)\frac{N\cdot\text{MLT}}{A_{\text{cu}}}$</li>
    <li>Resistivitas tembaga pada $20\,^\circ\mathrm{C}$: $\rho_{20} = 1{,}72\times 10^{-8}\,\Omega\cdot\mathrm{m}$</li>
    <li>Koefisien suhu tembaga $\alpha_{\text{cu}} = 0{,}00393\,\mathrm{K^{-1}}$</li>
    <li>Kenaikan $R_{\text{dc}}$ sekitar $+31{,}4\%$ dari $20\,^\circ\mathrm{C}$ ke $100\,^\circ\mathrm{C}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Resistivitas $\rho(T)$ ($\Omega\cdot\mathrm{m}$); luas penampang tembaga $A_{\text{cu}}$ ($\mathrm{m^2}$); koefisien suhu $\alpha_{\text{cu}}$ ($\mathrm{K^{-1}}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\rho(T) = \rho_{20}[1 + \alpha_{\text{cu}}(T - 20)]$, lalu kalikan dengan $(N\cdot\text{MLT})/A_{\text{cu}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan $N = 50$, $\text{MLT} = 0{,}08\,\mathrm{m}$ ($l = 4{,}0\,\mathrm{m}$), diameter kawat $d = 1{,}0\,\mathrm{mm}$ ($A_{\text{cu}} = 7{,}85\times 10^{-7}\,\mathrm{m^2}$). Pada $20\,^\circ\mathrm{C}$, $R_{\text{dc}} = 0{,}0876\,\Omega$. Pada $100\,^\circ\mathrm{C}$, $R_{\text{dc}} = 0{,}0876\times [1 + 0{,}00393(80)] = 0{,}115\,\Omega$. Latihan: Hitung $R_{\text{dc}}$ pada $120\,^\circ\mathrm{C}$. Jawaban: $0{,}0876\times 1{,}393 = 0{,}122\,\Omega$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan kenaikan arus eddy akibat medan AC (dibahas di Bab 11B–11E).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi basis faktor $F_R = R_{\text{ac}}/R_{\text{dc}}$ sepanjang Bab 11. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung rugi tembaga operasi panas memakai nilai $\rho$ pada $20\,^\circ\mathrm{C}$, sehingga rugi $I^2 R$ terhitung terlalu rendah sekitar $25\text{–}30\%$.</p>
  </details>
  <details>
  <summary><h3>B. Efek Kulit (Skin Effect) pada Konduktor Silinder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemadatan arus AC ke permukaan konduktor dan menurunkan kedalaman kulit $\delta$ untuk tembaga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\delta$ pada berbagai frekuensi dan memperkirakan batas diameter kawat optimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan difusi medan magnetik di dalam konduktor</li>
    <li>Rumus kedalaman kulit $\delta = \sqrt{\frac{\rho}{\pi f \mu_0}}$</li>
    <li>Nilai patokan tembaga hangat ($100\,^\circ\mathrm{C}$): $\delta \approx \frac{75\,\mathrm{mm}}{\sqrt{f\,(\mathrm{Hz})}}$ ($0{,}24\,\mathrm{mm}$ pada $100\,\mathrm{kHz}$)</li>
    <li>Aturan praktis: pilih diameter kawat $d \le 2\delta$ bila hanya efek kulit yang dominan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman kulit $\delta$ ($\mathrm{m}$); frekuensi $f$ ($\mathrm{Hz}$); diameter kawat $d$ ($\mathrm{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\delta = \sqrt{\frac{\rho}{\pi f \mu_0}}$. Untuk kawat silinder terisolasi bila $d \gg 2\delta$, pendekatan resistansi AC adalah $R_{\text{ac}}/R_{\text{dc}} \approx \frac{d}{4\delta} + \frac{1}{4}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada $f = 100\,\mathrm{kHz}$ dengan tembaga suhu $100\,^\circ\mathrm{C}$ ($\rho = 2{,}26\times 10^{-8}\,\Omega\cdot\mathrm{m}$), $\delta = \sqrt{2{,}26\times 10^{-8}/(\pi\times 10^5\times 4\pi\times 10^{-7})} = 0{,}240\,\mathrm{mm}$. Bila memakai kawat padat $d = 2{,}0\,\mathrm{mm}$, $R_{\text{ac}}/R_{\text{dc}} \approx 2{,}0/(4\times 0{,}24) + 0{,}25 = 2{,}33$. Latihan: Hitung $\delta$ tembaga pada $f = 50\,\mathrm{Hz}$ ($20\,^\circ\mathrm{C}$). Jawaban: $\delta \approx 9{,}3\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya akurat untuk kawat tunggal terisolasi; pada belitan multi-lapis, efek kedekatan jauh lebih parah (Bab 11C).</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis Dowell pada Bab 11C. Sumber: Dowell (1966); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan diameter kawat tebal ($d = 2\,\mathrm{mm}$) pada 100 kHz dengan harapan $R_{\text{ac}}$ kecil, padahal bagian tengah kawat nyaris tidak dilewati arus.</p>
  </details>
  <details>
  <summary><h3>C. Efek Kedekatan (Proximity Effect) dan Persamaan Dowell (1966)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa jumlah lapis belitan $m$ menyebabkan lonjakan $R_{\text{ac}}/R_{\text{dc}}$ yang berbanding kuadrat dengan $m^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan faktor AC Dowell $F_R$ untuk belitan multi-lapis (foil maupun kawat ter-ekivalen).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Interaksi medan magnetik dari lapis tetangga memicu arus eddy besar</li>
    <li>Parameter ter-normalisasi $\Delta = h/\delta$ (atau $\sqrt{\eta}\,d/\delta$ untuk kawat bulat)</li>
    <li>Rumus asimtotik Dowell pada $\Delta$ kecil: $F_R \approx 1 + \frac{5m^2 - 1}{45}\Delta^4$</li>
    <li>Manfaat interleaving memangkas jumlah lapis efektif $m$ dari 6 menjadi 3 atau 1</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah lapis efektif $m$ (di antara nol-MMF dan puncak-MMF); ketebalan lapis konduktor $h$ ($\mathrm{m}$); faktor porositas $\eta$; faktor resistansi AC $F_R = R_{\text{ac}}/R_{\text{dc}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $m$ untuk tiap porsi belitan. Hitung $\Delta = h/\delta$ (atau untuk kawat bulat $\Delta = (\sqrt{\pi}/2)\sqrt{\eta}\,d/\delta$). Untuk $\Delta &lt; 1$, gunakan pendekatan Taylor $F_R \approx 1 + \frac{5m^2-1}{45}\Delta^4$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Belitan foil memiliki $\Delta = 0{,}50$ ($\Delta^4 = 0{,}0625$). Untuk $m = 1$ lapis: $F_R \approx 1 + (4/45)(0{,}0625) = 1{,}006$. Untuk $m = 5$ lapis tanpa interleaving: $F_R \approx 1 + (124/45)(0{,}0625) = 1{,}172$ (dan jika $\Delta = 1{,}0$, $F_R$ melonjak ke $\approx 3{,}76$!). Latihan: Jika belitan 6 lapis ($m=6$) di-interleave sehingga $m=3$, kira-kira berapa kali lipat pengurangan suku rugi kedekatan $\propto (5m^2-1)$? Jawaban: $(179)/(44) \approx 4{,}1\times$ lebih kecil.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus Dowell adalah model 1D yang mengasumsikan lebar belitan memenuhi seluruh lebar jendela.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan kuat digunakannya interleaving (Bab 8C) dan kawat Litz (Bab 11D). Sumber: Dowell (1966), doi:10.1049/piee.1966.0236; Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa syarat efek kulit $d &lt; 2\delta$ dan melupakan efek kedekatan $m^2\Delta^4$ pada belitan berlapis banyak.</p>
  </details>
  <details>
  <summary><h3>D. Kawat Litz dan Pemilihan Jumlah Untai Optimal (Sullivan, 1999)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme transposisi untai halus pada kawat Litz untuk menekan efek kulit maupun efek kedekatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah untai minimum $n$ dan memilih diameter untai optimal berdasarkan frekuensi kerja.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Prinsip kawat Litz: banyak untai tipis berinsulasi yang dipilin/ditransposisi merata</li>
    <li>Keunggulan terhadap kawat padat paralel biasa (menyamakan tautan fluks tiap untai)</li>
    <li>Pengaruh penurunan faktor pengisian tembaga ($k_u$) oleh isolasi tiap untai</li>
    <li>Batas keekonomian dan frekuensi efektif (umumnya $20\,\mathrm{kHz}\text{–}2\,\mathrm{MHz}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter untai tunggal $d_s$ ($\mathrm{m}$); jumlah untai $n$; luas tembaga total $A_{\text{cu}} = n\pi d_s^2/4$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $d_s$ yang jauh lebih kecil dari $\delta$ (misal $\sim 0{,}25\text{–}0{,}5\,\delta$ sesuai aturan Sullivan 1999), lalu hitung $n = \lceil 4 I_{\text{rms}} / (J \pi d_s^2) \rceil$ dengan memastikan muat di jendela bobin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Untuk arus $I_{\text{rms}} = 5{,}0\,\mathrm{A}$ pada $J = 5{,}0\,\mathrm{A/mm^2}$, dibutuhkan $A_{\text{cu}} = 1{,}0\,\mathrm{mm^2}$. Pada $f = 100\,\mathrm{kHz}$ ($\delta = 0{,}24\,\mathrm{mm}$), pilih untai $d_s = 0{,}10\,\mathrm{mm}$ ($A_s = 0{,}00785\,\mathrm{mm^2}$). Jumlah untai $n = 1{,}0/0{,}00785 \approx 128$ untai (pilih standar terdekat seperti 125–140 untai). Latihan: Mengapa kawat serabut biasa tanpa insulasi tiap untai tidak berfungsi seperti kawat Litz? Jawaban: Karena untai saling bersentuhan secara listrik sehingga arus tetap terkonsentrasi di permukaan bundel.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus optimasi biaya-untai numerik lengkap (lihat Sullivan 1999).</p>
  <h4>Keterkaitan</h4>
  <p>Pelengkap utama desain induktor/transformator frekuensi tinggi di Bab 15–16. Sumber: Sullivan (1999), doi:10.1109/63.750181; Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai untai sangat halus ($d_s = 0{,}02\,\mathrm{mm}$) pada 50 kHz sehingga faktor isi tembaga anjlok dan $R_{\text{dc}}$ malah naik tajam.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Belitan pada Gelombang Non-Sinusoidal (Superposisi Harmonik)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rugi tembaga total akibat arus beriak segitiga atau persegi menggunakan dekomposisi Fourier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $P_{\text{cu}} = R_{\text{dc}} I_{\text{dc}}^2 + \sum_{h=1}^\infty R_{\text{ac}}(h f_s) I_{h,\text{rms}}^2$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus DC hanya melihat $R_{\text{dc}}$</li>
    <li>Setiap harmonik ke-$h$ memiliki kedalaman kulit lebih kecil ($\delta_h = \delta_1/\sqrt{h}$) dan $F_R(h)$ lebih tinggi</li>
    <li>Pemisahan komponen $I_{\text{dc}}$ dan $I_{\text{ac,rms}}$ pada induktor buck/boost</li>
    <li>Pengaruh riak tinggi pada peningkatan panas belitan</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Arus DC $I_{\text{dc}}$ ($\mathrm{A}$); harmonik RMS $I_{h,\text{rms}}$ ($\mathrm{A}$); resistansi pada harmonik ke-$h$, $R_{\text{ac}}(h)$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan teorema Parseval: hitung $P_{\text{dc}} = I_{\text{dc}}^2 R_{\text{dc}}$, lalu jumlahkan rugi tiap harmonik dominan $P_{\text{ac}} = \sum_h I_{h,\text{rms}}^2 R_{\text{ac}}(h f_s)$. Total $P_{\text{cu}} = P_{\text{dc}} + P_{\text{ac}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor membawa $I_{\text{dc}} = 5{,}0\,\mathrm{A}$ ($R_{\text{dc}} = 0{,}05\,\Omega$) ditambah harmonik AC dasar $I_{1,\text{rms}} = 1{,}0\,\mathrm{A}$ ($F_R(1) = 2{,}0$) dan harmonik ke-3 $I_{3,\text{rms}} = 0{,}30\,\mathrm{A}$ ($F_R(3) = 4{,}0$). Maka $P_{\text{cu}} = (25)(0{,}05) + (1)(0{,}10) + (0{,}09)(0{,}20) = 1{,}25 + 0{,}10 + 0{,}018 = 1{,}368\,\mathrm{W}$. Latihan: Jika $I_{\text{dc}} = 0$ dan arus berubah menjadi AC murni $I_{1,\text{rms}} = 5{,}0\,\mathrm{A}$ dengan $F_R(1) = 2{,}0$, berapa $P_{\text{cu}}$? Jawaban: $25\times 0{,}10 = 2{,}50\,\mathrm{W}$ (dua kali lipat kasus DC!).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi sistem linear untuk superposisi masing-masing harmonik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan langsung bagi neraca rugi dan efisiensi Bab 12. Sumber: Erickson &amp; Maksimović (2020); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan seluruh $I_{\text{rms}}^2 = I_{\text{dc}}^2 + I_{\text{ac,rms}}^2$ dengan $R_{\text{ac}}$ frekuensi tinggi sehingga melebih-lebihkan rugi komponen DC.</p>
  </details>
  <details>
  <summary><h3>F. Belitan Foil Tembaga versus Kawat Bulat pada Arus Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi pengisian jendela dan rugi efek kedekatan antara belitan foil lebar tipis dan kawat bulat padat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih antara foil tembaga dan kawat Litz/bulat berdasarkan ketebalan optimal relatif terhadap kedalaman kulit $\delta$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Foil tembaga memanfaatkan seluruh lebar jendela $b_w$ sehingga porositas $\eta \approx 1$</li>
    <li>Ketebalan foil optimal sering berada di kisaran $0{,}5\delta\text{–}1{,}5\delta$ sesuai jumlah lapis $m$</li>
    <li>Keunggulan manajemen termal foil dan kemudahan terminasi arus besar</li>
    <li>Kekurangan foil: biaya potong/lipat ujung dan kerentanan terhadap medan tepi celah udara ($B_{\perp}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tebal foil $h_f$ ($\mathrm{m}$); lebar foil $b_f$ ($\mathrm{m}$); rasio $\Delta = h_f / \delta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung luas penampang yang dibutuhkan $A_{\text{cu}} = I_{\text{rms}}/J$. Untuk lebar jendela $b_f$, tebal foil adalah $h_f = A_{\text{cu}}/b_f$. Periksa apakah $h_f / \delta \le 1{,}0$ dan evaluasi $F_R$ Dowell (Bab 11C).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Belitan sekunder arus besar membutuhkan $A_{\text{cu}} = 4{,}0\,\mathrm{mm^2}$ pada lebar bobin $b_f = 20\,\mathrm{mm}$, menghasilkan foil tipis $h_f = 0{,}20\,\mathrm{mm}$. Pada $f = 100\,\mathrm{kHz}$ ($\delta = 0{,}24\,\mathrm{mm}$), $\Delta = 0{,}83$, jauh lebih efisien dibanding kawat padat bulat tunggal $d = 2{,}26\,\mathrm{mm}$ ($d/\delta = 9{,}4$). Latihan: Bila jumlah lilitan sekunder 2 lilit ($m=2$), hitung $F_R$ pendekatan Dowell saat $\Delta = 0{,}50$. Jawaban: $1 + \frac{5(4)-1}{45}(0{,}5)^4 = 1 + 0{,}026 = 1{,}026$.</p>
  <h4>Batas Cakupan</h4>
  <p>Foil yang melewati tepat di atas celah udara lebar akan mengalami rugi $B_{\perp}$ besar kecuali diberi jarak bebas.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi opsi kawat Litz Bab 11D untuk desain transformator switching arus besar. Sumber: Dowell (1966), doi:10.1049/piee.1966.0236; Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menumpuk 10 lapis foil tebal ($h_f &gt; 2\delta$) tanpa interleaving sehingga rugi kedekatan melebihi keuntungan luas penampang DC.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Neraca Rugi dan Efisiensi Induktor serta Transformator Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan rugi tembaga (Bab 11) dan rugi inti (dirujuk dari Buku 14) untuk menurunkan kondisi efisiensi maksimum serta optimasi pembagian rugi.</p>
  <details>
  <summary><h3>A. Definisi Efisiensi dan Ketergantungan terhadap Faktor Beban ($x$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan efisiensi $\eta(x)$ transformator daya terhadap fraksi beban $x = S/S_{\text{rated}}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi pada beban penuh, beban sebagian (50%), dan beban puncak menggunakan $P_c$ dan $P_{\text{cu,fl}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rugi tetap (no-load/core loss) $P_c$ dan rugi variabel (load/copper loss) $x^2 P_{\text{cu,fl}}$</li>
    <li>Rumus efisiensi $\eta = \frac{x S_{\text{rated}} \cos\theta}{x S_{\text{rated}} \cos\theta + P_c + x^2 P_{\text{cu,fl}}}$</li>
    <li>Alasan efisiensi turun tajam pada beban sangat ringan ($x \to 0$)</li>
    <li>Konsep efisiensi sepanjang hari (all-day efficiency) pada transformator distribusi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi beban $x = I/I_{\text{fl}}$; rugi inti $P_c$ ($\mathrm{W}$); rugi tembaga beban penuh $P_{\text{cu,fl}}$ ($\mathrm{W}$); faktor daya beban $\cos\theta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Substitusi $x, P_c, P_{\text{cu,fl}}$ dan daya keluaran nyata $P_{\text{out}} = x S_{\text{rated}}\cos\theta$ ke dalam rumus $\eta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $S = 10\,\mathrm{kVA}$ ($\cos\theta = 1$) memiliki $P_c = 100\,\mathrm{W}$ dan $P_{\text{cu,fl}} = 160\,\mathrm{W}$. Pada beban penuh ($x=1$): $\eta = 10000/10260 = 97{,}47\%$. Pada beban $x=0{,}5$: $P_{\text{cu}} = 40\,\mathrm{W}$, $\eta = 5000/5140 = 97{,}28\%$. Latihan: Hitung efisiensi pada beban sangat ringan $x = 0{,}10$. Jawaban: $P_{\text{out}} = 1000$, rugi total $= 101{,}6\,\mathrm{W}$, $\eta = 90{,}78\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan ketergantungan kecil resistansi belitan terhadap kenaikan suhu di berbagai fraksi beban.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan rugi inti Buku 14 dan rugi belitan Bab 11. Sumber: Hurley &amp; Wölfle (2013); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi inti $P_c$ ikut turun sebanding dengan kuadrat arus beban $x^2$; pada tegangan tetap, $P_c$ hampir konstan.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Efisiensi Maksimum ($P_c = P_{\text{cu}}$)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan dari turunan $d\eta/dx = 0$ bahwa efisiensi puncak tercapai tepat ketika rugi tetap sama dengan rugi variabel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fraksi beban efisiensi maksimum $x_{\text{opt}}$ dan nilai $\eta_{\max}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Derivasi $d\eta/dx = 0 \implies x^2 P_{\text{cu,fl}} = P_c$</li>
    <li>Rumus $x_{\text{opt}} = \sqrt{P_c / P_{\text{cu,fl}}}$</li>
    <li>Optimasi desain transformator daya (sering $x_{\text{opt}} \approx 0{,}5\text{–}0{,}7$)</li>
    <li>Optimasi serupa terhadap $B_{\text{pk}}$ pada frekuensi tinggi: rugi inti $\approx \frac{2}{\beta} P_{\text{cu}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi beban optimal $x_{\text{opt}}$; eksponen fluks Steinmetz $\beta$ (dirujuk dari Buku 14).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk beban tetap, tentukan $x_{\text{opt}} = \sqrt{P_c / P_{\text{cu,fl}}}$. Untuk mencari rapat fluks optimal pada ukuran inti tetap, gunakan turunan $\frac{d(P_c + P_{\text{cu}})}{dB_{\text{pk}}} = 0$ dengan $P_c \propto B_{\text{pk}}^\beta$ dan $P_{\text{cu}} \propto B_{\text{pk}}^{-2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Dengan $P_c = 100\,\mathrm{W}$ dan $P_{\text{cu,fl}} = 160\,\mathrm{W}$, efisiensi maksimum terjadi pada $x_{\text{opt}} = \sqrt{100/160} = 0{,}791$ ($7{,}91\,\mathrm{kVA}$), di mana $P_{\text{cu}} = 100\,\mathrm{W}$ sehingga rugi total $200\,\mathrm{W}$ dan $\eta_{\max} = 7910/8110 = 97{,}53\%$. Latihan: Jika eksponen Steinmetz $\beta = 2{,}5$, berapa rasio optimal $P_c/P_{\text{cu}}$ pada inti frekuensi tinggi? Jawaban: $P_c/P_{\text{cu}} = 2/\beta = 2/2{,}5 = 0{,}80$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kondisi $P_c = P_{\text{cu}}$ berlaku untuk optimasi titik beban pada komponen yang sudah jadi; untuk variasi $B_{\text{pk}}$, rasionya bergantung pada $\beta$.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam penentuan rapat fluks optimal Bab 17. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memaksakan $P_c = P_{\text{cu}}$ secara kaku ketika memilih $B_{\text{pk}}$ optimal pada bahan ferit ber-$\beta = 2{,}6\text{–}3{,}0$.</p>
  </details>
  <details>
  <summary><h3>C. Efisiensi All-Day (Energi 24 Jam) untuk Profil Beban Bervariasi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi efisiensi energi total selama satu siklus harian untuk beban yang tidak selalu penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\eta_{\text{all-day}} = \frac{\sum P_{\text{out},i} t_i}{\sum P_{\text{out},i} t_i + 24 P_c + \sum x_i^2 P_{\text{cu,fl}} t_i}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan transformator distribusi selalu dirancang memiliki $P_c$ sangat kecil dibanding $P_{\text{cu,fl}}$</li>
    <li>Integrasi energi keluaran dan rugi selama 24 jam</li>
    <li>Perbandingan baja silikon vs paduan amorf dari sudut energi harian</li>
    <li>Implikasi pada biaya kehilangan energi tahunan (ringkasan konseptual)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Energi keluaran harian $E_{\text{out}}$ ($\mathrm{kWh}$); energi rugi harian $E_{\text{loss}}$ ($\mathrm{kWh}$); durasi segmen beban $t_i$ ($\mathrm{jam}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tabulasi setiap segmen durasi $t_i$ dengan $\sum t_i = 24\,\mathrm{jam}$. Hitung energi output dan energi rugi tembaga per segmen, tambahkan $24 P_c$ untuk rugi inti sepanjang hari.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $10\,\mathrm{kVA}$ ($P_c = 50\,\mathrm{W}$, $P_{\text{cu,fl}} = 200\,\mathrm{W}$) melayani beban penuh $10\,\mathrm{kW}$ selama 4 jam, $5\,\mathrm{kW}$ selama 8 jam, dan tanpa beban selama 12 jam. $E_{\text{out}} = 40 + 40 = 80\,\mathrm{kWh}$. Rugi inti $= 24\times 0{,}05 = 1{,}20\,\mathrm{kWh}$. Rugi tembaga $= 4(0{,}20) + 8(0{,}05) = 1{,}20\,\mathrm{kWh}$. Maka $\eta_{\text{all-day}} = 80/82{,}4 = 97{,}09\%$. Latihan: Jika $P_c$ naik menjadi $150\,\mathrm{W}$ dan $P_{\text{cu,fl}}$ turun menjadi $100\,\mathrm{W}$, mana yang lebih hemat? Jawaban: Rugi inti jadi $3{,}6\,\mathrm{kWh}$ + tembaga $0{,}6\,\mathrm{kWh}$ = $4{,}2\,\mathrm{kWh}$ (jauh lebih boros!).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung tarif listrik dan analisis TCO finansial penuh (ditempatkan di Buku 17 / Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa pemilihan bahan inti rugi rendah sangat penting untuk aplikasi siaga lama. Sumber: McLyman (2011); Cullity &amp; Graham (2009).</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai efisiensi transformator perumahan hanya dari angka beban penuh $x = 1$ padahal sebagian besar waktunya berada di beban ringan.</p>
  </details>
  <details>
  <summary><h3>D. Neraca Rugi Induktor Daya (DC + AC Riak)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun anggaran rugi total pada induktor filter daya dengan menggabungkan $P_{\text{cu,dc}}$, $P_{\text{cu,ac}}$, dan $P_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung efisiensi induktor dan mengidentifikasi mekanisme rugi yang paling dominan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga komponen rugi utama: $P_{\text{cu,dc}}$, $P_{\text{cu,ac}}$ (kulit+kedekatan+fringing), dan $P_c$ (histeresis+eddy inti)</li>
    <li>Korelasi antara kenaikan riak arus $\Delta I$ dengan rugi inti dan rugi tembaga AC</li>
    <li>Trade-off ukuran induktansi $L$ besar (rugi inti kecil, $R_{\text{dc}}$ besar) vs $L$ kecil</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rugi total induktor $P_{\text{tot}} = P_{\text{cu,dc}} + P_{\text{cu,ac}} + P_c$ ($\mathrm{W}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung tiap komponen secara terpisah, lalu susun persentase kontribusinya. Jika satu komponen menyumbang $&gt;60\%$ total panas, prioritaskan perbaikan pada komponen tersebut (misal kawat Litz bila $P_{\text{cu,ac}}$ dominan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor konverter buck $12\,\mathrm{V}/5\,\mathrm{V}$ ($P_{\text{out}} = 50\,\mathrm{W}$) memiliki $P_{\text{cu,dc}} = 0{,}60\,\mathrm{W}$, $P_{\text{cu,ac}} = 0{,}15\,\mathrm{W}$, dan $P_c = 0{,}25\,\mathrm{W}$. Total rugi $= 1{,}00\,\mathrm{W}$, kontribusi efisiensi induktor $\eta_L = 50/51 = 98{,}0\%$. Latihan: Jika frekuensi dinaikkan dan $P_c$ melonjak ke $1{,}0\,\mathrm{W}$ (rugi tembaga tetap), berapa $\eta_L$? Jawaban: $50/51{,}75 = 96{,}6\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup rugi saklar MOSFET atau dioda dalam konverter.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi input langsung pada analisis termal Bab 17. Sumber: Erickson &amp; Maksimović (2020); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menambah jumlah lilitan untuk mengecilkan $B$ (rugi inti) tanpa menyadari $R_{\text{dc}}$ dan $P_{\text{cu,dc}}$ naik sehingga total panas justru membesar.</p>
  </details>
  <details>
  <summary><h3>E. Rugi Tambahan: Rugi Pengikat, Penjepit, dan Stray Loss</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sumber rugi sekunder di luar perhitungan ideal belitan dan inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi potensi stray loss akibat medan bocor yang menembus baut, rangka logam, atau pelindung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Arus eddy pada baut, klem baja, dan dinding sasis akibat fluks bocor</li>
    <li>Pemanasan dielektrik pada isolasi (kecil di $&lt;1\,\mathrm{MHz}$, relevan di tegangan tinggi/HF)</li>
    <li>Strategi mitigasi: baut non-magnetik/baja tahan karat austenitik atau penggeseran posisi klem</li>
    <li>Margin keamanan praktis $5\text{–}15\%$ pada estimasi rugi awal</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor rugi tambahan (stray loss factor) $k_{\text{stray}}$ (tak berdimensi, lazim $1{,}05\text{–}1{,}15$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa apakah terdapat loop konduktif tertutup (rangka/baut logam) yang melingkari fluks utama atau fluks bocor besar. Jika iya, pisahkan secara elektrik dengan washer isolasi atau ganti ke bahan non-feromagnetik.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika perhitungan analitis menghasilkan $P_{\text{tot}} = 2{,}0\,\mathrm{W}$ namun hasil uji termal menunjukkan disipasi setara $2{,}25\,\mathrm{W}$, selisih $0{,}25\,\mathrm{W}$ ($12{,}5\%$) lazim berasal dari stray loss, efek fringing, dan suhu kawat aktual. Latihan: Mengapa baut pengencang inti E tidak boleh membentuk loop tertutup yang mengapit kaki tengah? Jawaban: Loop tersebut akan bertindak seperti belitan sekunder 1-lilit yang terhubung singkat.</p>
  <h4>Batas Cakupan</h4>
  <p>Kuantifikasi tepat stray loss 3D memerlukan simulasi FEA atau uji kalorimetri.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi persiapan pemodelan termal di Bab 17. Sumber: Van den Bossche &amp; Valchev (2005); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan rumus Steinmetz saat suhu inti tinggi, padahal penyebab panas berlebih adalah baut baja atau pelindung logam yang dipanaskan fluks bocor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Autotransformator versus Transformator Isolasi Galvanik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan cara kerja, pembagian daya konduktif versus induktif, penghematan tembaga, dan risiko keselamatan antara autotransformator dan transformator dua-belitan terisolasi.</p>
  <details>
  <summary><h3>A. Prinsip Kerja dan Rasio Tegangan Autotransformator</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan sambungan seri belitan bersama (common winding) dan belitan seri (series winding) dalam satu inti tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rasio tegangan, arus, dan keseimbangan MMF pada autotransformator step-down maupun step-up.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bagian belitan bersama ($N_2$) dan bagian belitan seri ($N_1 - N_2$)</li>
    <li>Persamaan tegangan $V_1/V_2 = N_1/N_2 = a$</li>
    <li>Arus pada belitan bersama $I_c = I_2 - I_1$ (jauh lebih kecil dari $I_2$ bila $a \approx 1$)</li>
    <li>Keseimbangan MMF inti: $(N_1 - N_2)I_1 = N_2(I_2 - I_1)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio tegangan autotransformator $a = V_H/V_L &gt; 1$; arus belitan seri $I_s = I_H$; arus belitan bersama $I_c = I_L - I_H$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan sisi tegangan tinggi ($V_H, I_H$) dan sisi tegangan rendah ($V_L, I_L$) dengan $V_H I_H = V_L I_L$ (ideal). Hitung arus belitan bersama $I_c = I_L - I_H$ dan periksa ukuran penampang kawat masing-masing bagian.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Autotransformator ideal $220\,\mathrm{V}/110\,\mathrm{V}$ ($a=2$) mencatu beban $I_L = 10\,\mathrm{A}$ ($1100\,\mathrm{VA}$). Arus input $I_H = 5{,}0\,\mathrm{A}$ mengalir di belitan seri, dan arus belitan bersama $I_c = 10 - 5 = 5{,}0\,\mathrm{A}$. Latihan: Untuk $220\,\mathrm{V}/200\,\mathrm{V}$ pada beban $10\,\mathrm{A}$ ($2000\,\mathrm{VA}$), berapa $I_H$ dan $I_c$? Jawaban: $I_H = 9{,}09\,\mathrm{A}$, $I_c = 0{,}91\,\mathrm{A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis mengabaikan rugi inti dan rugi tembaga (model ideal).</p>
  <h4>Keterkaitan</h4>
  <p>Kontras langsung dengan transformator isolasi dua-belitan pada Bab 9. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang penampang kawat belitan bersama untuk arus beban penuh $I_L$ padahal arus aktualnya hanya $I_L - I_H$.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian Daya Konduktif vs Daya Induktif</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan fraksi daya yang langsung mengalir secara elektrik tanpa melalui transformasi fluks inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung besar daya konduktif $P_{\text{cond}}$ dan daya induktif $P_{\text{ind}}$ untuk menilai penghematan ukuran inti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya konduktif (langsung): $P_{\text{cond}} = \frac{1}{a} P_{\text{out}}$ (dengan $a = V_H/V_L &gt; 1$)</li>
    <li>Daya induktif (lewat inti magnetik): $P_{\text{ind}} = \left(1 - \frac{1}{a}\right) P_{\text{out}}$</li>
    <li>Alasan ukuran inti autotransformator hanya perlu menangani $P_{\text{ind}}$, bukan $P_{\text{out}}$</li>
    <li>Peningkatan efisiensi dan penurunan regulasi tegangan dibanding transformator isolasi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya konduktif $P_{\text{cond}}$ ($\mathrm{W}$); daya induktif $P_{\text{ind}}$ ($\mathrm{W}$); faktor ko-rasio $1 - 1/a$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $a = V_H/V_L &gt; 1$. Daya yang ditransfer melalui medan magnetik hanyalah $P_{\text{ind}} = (1 - 1/a) S_{\text{load}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Autotransformator $240\,\mathrm{V}/200\,\mathrm{V}$ ($a = 1{,}2$) menyalurkan $12\,\mathrm{kVA}$. Daya induktifnya hanya $P_{\text{ind}} = (1 - 1/1{,}2)\times 12 = 2{,}0\,\mathrm{kVA}$, sedangkan $10\,\mathrm{kVA}$ mengalir langsung secara konduktif! Latihan: Hitung $P_{\text{ind}}$ bila $a = 2{,}0$ dan $S_{\text{load}} = 10\,\mathrm{kVA}$. Jawaban: $(1 - 0{,}5)\times 10 = 5{,}0\,\mathrm{kVA}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Keunggulan ukuran inti memudar drastis ketika rasio $a$ besar (misal $a = 10$, $P_{\text{ind}} = 90\%$).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan penghematan tembaga pada Bab 13C. Sumber: McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira ukuran inti autotransformator sama besarnya dengan transformator dua-belitan pada daya beban dan rasio dekat 1.</p>
  </details>
  <details>
  <summary><h3>C. Penghematan Massa Tembaga dan Kenaikan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan faktor rasio berat tembaga autotransformator terhadap transformator dua-belitan berdaya sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penghematan tembaga ($1/a$) dan penurunan rugi $I^2 R$ ketika rasio tegangan dekat 1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan berat tembaga: $\frac{W_{\text{cu,auto}}}{W_{\text{cu,iso}}} = 1 - \frac{1}{a}$</li>
    <li>Kasus $a = 1{,}25$: hemat tembaga $80\%$; kasus $a = 2$: hemat $50\%$</li>
    <li>Kenaikan efisiensi akibat penurunan rugi tembaga maupun rugi inti</li>
    <li>Batas keekonomian praktis (biasanya dipakai pada $a \le 3$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio massa tembaga $W_{\text{cu,auto}} / W_{\text{cu,iso}}$ (tak berdimensi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk rapat arus $J$ sama, massa tembaga sebanding dengan daya semu internal $\sum V_k I_k$. Jadi rasio tembaga autotransformator terhadap isolasi adalah $1 - 1/a$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Mengubah transformator isolasi $220\,\mathrm{V}/110\,\mathrm{V}$ ($a=2$) menjadi autotransformator memangkas massa tembaga sekitar $50\%$ (karena $1 - 1/2 = 0{,}50$). Untuk $220\,\mathrm{V}/180\,\mathrm{V}$ ($a = 1{,}22$), hemat tembaganya mencapai $82\%$! Latihan: Jika $a = 5{,}0$, berapa persen penghematan tembaganya? Jawaban: $1/a = 20\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan rapat arus dan panjang rata-rata lilitan sebanding secara ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat perbandingan praktis dengan transformator isolasi pada Bab 13D. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan autotransformator pada rasio $220\,\mathrm{V}/12\,\mathrm{V}$ ($a = 18{,}3$): penghematan tembaga hanya $5{,}5\%$ tetapi kehilangan seluruh proteksi isolasi.</p>
  </details>
  <details>
  <summary><h3>D. Risiko Keselamatan Autotransformator dan Ketiadaan Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi bahaya tegangan tinggi langsung muncul di sisi tegangan rendah bila belitan bersama terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan situasi yang melarang penggunaan autotransformator demi keselamatan pengguna.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ketiadaan isolasi galvanik: sisi sekunder tetap terhubung ke potensi jala-jala primer</li>
    <li>Risiko putusnya belitan bersama: seluruh $V_H$ muncul melintasi beban tegangan rendah</li>
    <li>Arus hubung singkat lebih besar akibat impedansi bocor yang lebih kecil</li>
    <li>Aturan umum: wajib isolasi galvanik untuk catu daya sentuh manusia, medis, dan laboratorium</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan ke tanah $V_{L-G}$ ($\mathrm{V}$); tegangan puncak gangguan $V_{\text{fault}} = V_H$ ($\mathrm{V}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi risiko dengan dua pertanyaan: (1) Dapatkah pengguna menyentuh sisi tegangan rendah? (2) Apakah kegagalan belitan bersama akan merusak beban? Jika ya pada salah satunya, wajib gunakan transformator isolasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada autotransformator $220\,\mathrm{V}/110\,\mathrm{V}$ yang tidak memakai netral terhubung tanah dengan benar, jika titik bawah terbuka saat terhubung ke fase $220\,\mathrm{V}$, seluruh peralatan $110\,\mathrm{V}$ menerima $220\,\mathrm{V}$. Latihan: Mengapa autotransformator (Variac) tetap populer di meja uji laboratorium? Jawaban: Untuk mengatur tegangan AC secara kontinu dengan efisiensi tinggi, tetapi tetap wajib dilengkapi isolasi eksternal saat menguji rangkaian non-terisolasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas standar proteksi kelistrikan gedung/jaringan secara penuh (Bidang 04 KELISTRIKAN).</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan kembali peran isolasi galvanik Bab 9D. Sumber: McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sisi output $12\,\mathrm{V}$ atau $110\,\mathrm{V}$ dari autotransformator aman disentuh tangan hanya karena tegangan bedanya kecil.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria Pembandingan Cepat: Autotransformator vs Isolasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keputusan pemilihan antara kedua topologi untuk spesifikasi tegangan, keselamatan, dan ukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih autotransformator atau transformator isolasi beserta justifikasi teknisnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio tegangan ($a \le 3$ menguntungkan autotransformator; $a &gt; 5$ hampir tak berbeda)</li>
    <li>Kebutuhan isolasi keselamatan dan pemutusan ground loop</li>
    <li>Batas arus hubung singkat dan impedansi seri</li>
    <li>Aplikasi tipikal: interkoneksi grid 150/275 kV atau stabilizer (auto) vs adaptor/catu medis (isolasi)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks keputusan berdasarkan $a$, syarat keselamatan, $P_{\text{ind}}/P_{\text{out}}$, dan estimasi rugi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan seleksi berurutan: (1) Cek syarat isolasi keselamatan; jika wajib → pilih isolasi; (2) Jika tidak wajib, hitung $a = V_H/V_L$ dan $P_{\text{ind}}/P_{\text{out}}$; (3) Bila $a \le 3$, autotransformator lebih ringkas dan efisien.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pengubah tegangan kecil untuk motor pompa 220 V ke 240 V ($a = 1{,}09$) dengan sasis terbumikan sangat ideal menggunakan autotransformator ($P_{\text{ind}}$ hanya $8{,}3\%$ daya beban). Latihan: Tentukan topologi untuk pengisi daya ponsel 220 V AC ke 5 V DC. Jawaban: Transformator isolasi (karena sisi 5 V disentuh manusia dan $a$ besar).</p>
  <h4>Batas Cakupan</h4>
  <p>Evaluasi biaya industri terperinci berada di luar cakupan fisika buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian transformator tunak dan membuka pembahasan dinamika transien di Bab 14. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih topologi semata dari penghematan ukuran tanpa meninjau syarat keselamatan isolasi listrik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Respons Transien (v = L di/dt), Kickback, dan Inrush Current</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas dinamika induktor dan transformator saat arus atau tegangan berubah mendadak, meliputi lonjakan tegangan inductive kickback, konstanta waktu RL, serta arus kejut inrush.</p>
  <details>
  <summary><h3>A. Pengisian dan Pengosongan Arus pada Rangkaian RL</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan respons eksponensial arus dan energi induktor ketika saklar dihubungkan ke sumber DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus $i(t)$, tegangan $v_L(t)$, dan waktu transien hingga kondisi tunak.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan diferensial $L\frac{di}{dt} + R i = V_s$</li>
    <li>Solusi pengisian: $i(t) = \frac{V_s}{R}(1 - e^{-t/\tau})$ dengan $\tau = L/R$</li>
    <li>Kondisi awal $i(0^+) = i(0^-)$ (kontinuitas fluks/arus induktor)</li>
    <li>Waktu tunak praktis sekitar $5\tau$ ($99{,}3\%$ nilai akhir)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu induktif $\tau = L/R$ ($\mathrm{s}$); arus akhir $I_\infty = V_s/R$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan arus awal $i(0^-)$, arus tunak akhir $I_\infty$, dan $\tau = L/R_{\text{th}}$ dilihat dari terminal induktor. Tulis solusi $i(t) = I_\infty + [i(0^-) - I_\infty]e^{-t/\tau}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan relay memiliki $L = 100\,\mathrm{mH}$, $R = 50\,\Omega$, dan diberi tegangan $V_s = 12\,\mathrm{V}$. Maka $\tau = 0{,}10/50 = 2{,}0\,\mathrm{ms}$, $I_\infty = 0{,}24\,\mathrm{A}$. Pada $t = 2{,}0\,\mathrm{ms}$, $i = 0{,}24(1 - e^{-1}) = 0{,}152\,\mathrm{A}$. Latihan: Berapa waktu yang dibutuhkan agar arus mencapai $99{,}3\%$ ($5\tau$)? Jawaban: $10\,\mathrm{ms}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi induktansi $L$ konstan (tidak jenuh selama transien).</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat: hukum Faraday (Bab 1). Berlanjut ke pemutusan arus mendadak di Bab 14B. Sumber: Griffiths (2023); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira arus di dalam induktor dapat melonjak seketika dari nol ke $V_s/R$ tepat saat saklar ditutup.</p>
  </details>
  <details>
  <summary><h3>B. Inductive Kickback saat Arus Diputus Mendadak</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan timbulnya tegangan balik sangat tinggi ketika saklar mencoba memutus arus induktor dalam waktu sangat singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan besar tegangan puncak kickback dari $L$, $I_0$, dan waktu mati $t_{\text{off}}$ (atau kapasitansi parasitik $C_p$).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan $v_L = -L\frac{di}{dt}$ dengan pembalikan polaritas saat arus turun</li>
    <li>Konservasi energi ke kapasitansi parasitik: $\frac{1}{2}L I_0^2 = \frac{1}{2}C_p V_{\text{pk}}^2$</li>
    <li>Rumus lonjakan puncak $V_{\text{pk}} = I_0\sqrt{L/C_p}$ (bila tanpa dioda freewheeling)</li>
    <li>Risiko busur api pada kontak saklar mekanis dan tembus tegangan pada transistor</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan puncak kickback $V_{\text{pk}}$ ($\mathrm{V}$); kapasitansi parasitik $C_p$ ($\mathrm{F}$); waktu jatuh arus $t_{\text{off}}$ ($\mathrm{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika diketahui $t_{\text{off}}$ linear, estimasi $|v_L| \approx L I_0 / t_{\text{off}}$. Jika saklar terbuka cepat tanpa jalur klem, gunakan $V_{\text{pk}} = I_0\sqrt{L/C_p}$ sebagai batas atas tak teredam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Kumparan $L = 10\,\mathrm{mH}$ membawa $I_0 = 2{,}0\,\mathrm{A}$ dan diputus dalam $t_{\text{off}} = 10\,\mu\mathrm{s}$. Tegangan induksi mencapai $|v_L| \approx (0{,}010)(2{,}0)/(10^{-5}) = 2000\,\mathrm{V}$! Jika dibuang ke kapasitansi parasitik $C_p = 100\,\mathrm{pF}$, batas atasnya bahkan $V_{\text{pk}} = 2\sqrt{0{,}01/10^{-10}} = 20\,\mathrm{kV}$. Latihan: Berapa energi yang wajib diserap per pemutusan? Jawaban: $\frac{1}{2}(0{,}01)(4) = 20\,\mathrm{mJ}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Di udara nyata, tegangan puncak akan terpotong lebih dulu oleh busur listrik atau tembus semikonduktor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alasan wajib digunakannya dioda freewheeling dan snubber di Bab 14C dan Bab 16. Sumber: Hurley &amp; Wölfle (2013); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang transistor $60\,\mathrm{V}$ langsung untuk memutus relay atau induktor tanpa jalur arus balik sehingga transistor langsung rusak saat mati.</p>
  </details>
  <details>
  <summary><h3>C. Dioda Freewheeling, Zener Clamp, dan Rangkaian Snubber RC/RCD</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip penyediaan jalur pelepasan energi $\frac{1}{2}LI^2$ secara terkendali saat saklar dibuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu pelepasan energi arus induktor melalui dioda freewheeling versus klem tegangan dioda Zener.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dioda freewheeling: mengunci $v_L \approx -V_D \approx -0{,}7\,\mathrm{V}$, waktu jatuh lama ($t_f \approx L I_0 / (V_D + I_0 R)$)</li>
    <li>Klem Zener/TVS: mengunci $v_L \approx -V_Z$, mempercepat peluruhan arus dengan kompromi stres tegangan saklar</li>
    <li>Energi disipasi pada elemen klem: $W_{\text{clamp}} \ge \frac{1}{2}L I_0^2$</li>
    <li>Pengaruh konstanta waktu RC snubber untuk meredam osilasi $L$–$C_p$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan klem $V_{\text{clamp}}$ ($\mathrm{V}$); waktu jatuh arus $t_f$ ($\mathrm{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan tegangan klem tetap $V_{\text{clamp}} &gt; 0$ (mengabaikan $R$ kecil), arus meluruh hampir linear dengan laju $di/dt = -V_{\text{clamp}}/L$, sehingga waktu jatuh $t_f \approx L I_0 / V_{\text{clamp}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Relay $L = 100\,\mathrm{mH}$, $I_0 = 0{,}20\,\mathrm{A}$ diberi dioda freewheeling $V_D = 0{,}7\,\mathrm{V}$ (abaikan $R$). Waktu jatuh arus sangat lambat: $t_f \approx 0{,}10\times 0{,}20/0{,}7 = 28{,}6\,\mathrm{ms}$. Jika ditambah Zener $12\,\mathrm{V}$ seri ($V_{\text{clamp}} = 12{,}7\,\mathrm{V}$), waktu jatuh turun menjadi $1{,}57\,\mathrm{ms}$! Latihan: Berapa energi magnetik yang diserap di tiap pemutusan? Jawaban: $0{,}5(0{,}10)(0{,}04) = 2{,}0\,\mathrm{mJ}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang PCB layout snubber atau pemilihan termal paket TVS secara penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai kembali pada klem induktansi bocor flyback Bab 16. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah dioda freewheeling pada relay tidak memengaruhi kecepatan lepas kontak (release time); justru waktu lepas melambat signifikan.</p>
  </details>
  <details>
  <summary><h3>D. Arus Kejut Magnetisasi (Inrush Current) pada Transformator Daya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa menutup saklar jala-jala saat tegangan melintasi nol dapat melipatgandakan fluks hingga saturasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung fluks puncak kasus terburuk $\Phi_{\text{pk,worst}} = 2\Phi_m + \Phi_r$ saat penyalaan transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kondisi awal terburuk: tegangan masuk pada $t=0$ saat $v(t) = V_{\text{pk}}\sin(\omega t)$ (zero-crossing)</li>
    <li>Integrasi Faraday menghasilkan offset DC fluks: $\Phi(t) = \Phi_r + \Phi_m(1 - \cos\omega t)$</li>
    <li>Puncak teoretis $\Phi_{\max} = 2\Phi_m + \Phi_r$ (jauh melampaui $\Phi_{\text{sat}}$!)</li>
    <li>Penurunan mendadak $L_d$ saat jenuh memicu lonjakan arus hingga $5\text{–}20\times I_{\text{rated}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Fluks sisa remanensi $\Phi_r$ ($\mathrm{Wb}$); amplitudo fluks tunak $\Phi_m = V_{\text{pk}}/(\omega N)$ ($\mathrm{Wb}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk penyalaan pada sudut fasa $\alpha$ terhadap sinus $v(t) = V_{\text{pk}}\sin(\omega t + \alpha)$, puncak fluks awal adalah $\Phi_{\max} = \Phi_r + \Phi_m(1 + \cos\alpha)$. Kasus terburuk terjadi pada $\alpha = 0$, sedangkan penyalaan optimal terjadi pada puncak tegangan $\alpha = 90^\circ$ (bila $\Phi_r = 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $B_m = 1{,}4\,\mathrm{T}$ memiliki remanensi $B_r = 0{,}8\,\mathrm{T}$ dan $B_{\text{sat}} = 1{,}9\,\mathrm{T}$. Jika dinyalakan saat zero-crossing tegangan ($\alpha = 0$), fluks mencoba naik ke $2(1{,}4) + 0{,}8 = 3{,}6\,\mathrm{T}$! Karena $3{,}6\,\mathrm{T} \gg 1{,}9\,\mathrm{T}$, inti jenuh berat dan arus inrush dibatasi oleh resistansi/reaktansi bocor saja. Latihan: Berapa fluks puncak bila dinyalakan pada puncak tegangan ($\alpha = 90^\circ$) dengan $B_r = 0$? Jawaban: $B_m = 1{,}4\,\mathrm{T}$ (tanpa overshoot!).</p>
  <h4>Batas Cakupan</h4>
  <p>Peluruhan offset DC dikendalikan oleh konstanta waktu $L/R$ belitan sehingga berlangsung beberapa siklus hingga detik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan konsep remanensi (Buku 14) dan induktansi diferensial (Bab 2C) ke proteksi daya nyata. Sumber: Cullity &amp; Graham (2009); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka menyalakan transformator saat tegangan zero-crossing adalah momen paling aman; kenyataannya itu justru kondisi inrush terburuk.</p>
  </details>
  <details>
  <summary><h3>E. Strategi Mitigasi Inrush Current dan Proteksi Transien</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan metode fisik praktis untuk membatasi arus kejut dan melindungi komponen magnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih mekanisme pembatasan inrush yang tepat sesuai daya transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Termistor NTC (ringkas untuk catu daya kecil–menengah)</li>
    <li>Resistor pre-charge dengan relay bypass (daya menengah–besar)</li>
    <li>Penyalaan sinkron sudut fasa (controlled switching pada puncak tegangan)</li>
    <li>Pemakaian soft-start durasi pulsa PWM pada konverter frekuensi tinggi</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya energi kejut $E_{\text{inrush}}$ ($\mathrm{J}$); resistansi pembatas awal $R_{\text{lim}}$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung batas arus kejut awal $I_{\text{inrush,pk}} \approx V_{\text{pk}} / (R_{\text{lim}} + R_{\text{eq}})$. Pastikan nilai $I^2 t$ sekring tahan terhadap energi kejut tanpa putus palsu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $220\,\mathrm{V_{rms}}$ ($V_{\text{pk}} = 311\,\mathrm{V}$) diberi termistor NTC awal $R_{\text{lim}} = 10\,\Omega$. Arus puncak awal terbatas ke $\le 31{,}1\,\mathrm{A}$ bahkan saat inti jenuh total. Latihan: Mengapa resistor pre-charge harus di-bypass setelah beberapa ratus milidetik? Jawaban: Untuk menghilangkan rugi panas $I^2 R_{\text{lim}}$ terus-menerus selama operasi normal.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak merancang skema relay kontrol atau proteksi jaringan tegangan tinggi penuh (Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan praktis menuju penyalaan konverter switching di Bab 15–16. Sumber: Erickson &amp; Maksimović (2020); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan termistor NTC untuk alat yang sering dimatikan–dinyalakan cepat (hot restart), saat NTC masih panas dan resistansinya rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Induktor dalam Konverter Buck dan Boost (Volt-Second Balance)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan hukum Faraday dan prinsip keseimbangan volt-detik pada induktor penyimpan energi dalam topologi switching DC–DC buck dan boost.</p>
  <details>
  <summary><h3>A. Prinsip Keseimbangan Volt-Detik (Volt-Second Balance)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan syarat tunak periodik bahwa integral tegangan induktor selama satu periode switching harus nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan $\langle v_L \rangle = 0$ untuk menurunkan rasio konversi tegangan konverter dan riak arus $\Delta I_L$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Dari $i_L(T_s) - i_L(0) = \frac{1}{L}\int_0^{T_s} v_L(t)\,dt = 0$</li>
    <li>Tegangan positif saat $t_{\text{on}}$ harus seimbang dengan tegangan negatif saat $t_{\text{off}}$</li>
    <li>Pencegahan <em>flux walking</em> (saturasi bertahap siklus demi siklus)</li>
    <li>Definisi riak arus puncak-ke-puncak $\Delta I_L$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Periode switching $T_s = 1/f_s$ ($\mathrm{s}$); siklus kerja $D = t_{\text{on}}/T_s$; riak arus $\Delta I_L$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tulis $v_{L,\text{on}} D + v_{L,\text{off}}(1-D) = 0$ untuk mencari relasi tegangan, lalu hitung riak puncak-ke-puncak $\Delta I_L = \frac{v_{L,\text{on}} D T_s}{L}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor menerima $+10\,\mathrm{V}$ selama $D = 0{,}40$ ($T_s = 10\,\mu\mathrm{s}$). Agar seimbang, tegangan saat $1-D = 0{,}60$ wajib bernilai $-10(0{,}40/0{,}60) = -6{,}67\,\mathrm{V}$. Latihan: Bila $L = 20\,\mu\mathrm{H}$, berapa $\Delta I_L$? Jawaban: $(10\times 4\times 10^{-6})/(20\times 10^{-6}) = 2{,}0\,\mathrm{A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi riak tegangan keluaran kecil (small-ripple approximation) sehingga $v_L$ hampir datar pada tiap sub-interval.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk Bab 15B–15D dan Bab 16. Sumber: Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan syarat $\langle v_L \rangle = 0$ sehingga inti perlahan mengalami offset fluks hingga jenuh dalam beberapa siklus.</p>
  </details>
  <details>
  <summary><h3>B. Induktor pada Konverter Buck (Penurun Tegangan)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan nilai induktansi $L$, arus puncak $I_{\text{pk}}$, dan energi maksimum tersimpan pada konverter buck dalam mode CCM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih nilai $L$ minimum berdasarkan target riak arus $r = \Delta I_L / I_o$ (lazim 20–40%).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio konversi ideal $V_o = D V_{\text{in}}$</li>
    <li>Riak arus $\Delta I_L = \frac{(V_{\text{in}} - V_o) D}{f_s L} = \frac{V_o (1 - D)}{f_s L}$</li>
    <li>Arus rata-rata induktor $I_L = I_o$ dan arus puncak $I_{\text{pk}} = I_o + \Delta I_L/2$</li>
    <li>Energi maksimum $W_{m,\max} = \frac{1}{2} L I_{\text{pk}}^2$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan masukan $V_{\text{in}}$ dan keluaran $V_o$ ($\mathrm{V}$); rasio riak $r = \Delta I_L / I_o$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $r \in [0{,}2, 0{,}4]$. Hitung $L = \frac{V_o(1 - D)}{f_s \cdot r I_o}$, lalu periksa $I_{\text{pk}} = I_o(1 + r/2)$ sebagai batas arus saturasi inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konverter buck $V_{\text{in}} = 12\,\mathrm{V}$, $V_o = 5\,\mathrm{V}$ ($D = 0{,}417$), $I_o = 4{,}0\,\mathrm{A}$, $f_s = 250\,\mathrm{kHz}$, dan target $r = 0{,}30$ ($\Delta I_L = 1{,}2\,\mathrm{A}$). Maka $L = \frac{5(1 - 0{,}417)}{(2{,}5\times 10^5)(1{,}2)} = 9{,}72\,\mu\mathrm{H}$ (pilih $10\,\mu\mathrm{H}$). $I_{\text{pk}} = 4{,}6\,\mathrm{A}$ dan $W_{m,\max} = 0{,}5(10\times 10^{-6})(4{,}6^2) = 105{,}8\,\mu\mathrm{J}$. Latihan: Hitung riak $\Delta I_L$ aktual dengan $L = 10\,\mu\mathrm{H}$. Jawaban: $1{,}17\,\mathrm{A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perancangan loop kompensasi PID maupun pemilihan kapasitor keluaran.</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan model inti bercelah Bab 4 dan inti serbuk Bab 5. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan arus saturasi induktor $I_{\text{sat}}$ hanya sebesar arus beban rata-rata $I_o$ tanpa menambahkan $\Delta I_L/2$ dan margin.</p>
  </details>
  <details>
  <summary><h3>C. Induktor pada Konverter Boost (Penaik Tegangan)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung arus rata-rata, arus puncak, dan tegangan pada induktor boost yang jauh lebih berat daripada buck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $L$, $I_{\text{in}}$, $I_{\text{pk}}$, dan energi tersimpan pada konverter boost.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rasio konversi ideal $V_o = \frac{V_{\text{in}}}{1 - D}$</li>
    <li>Arus rata-rata induktor $I_L = I_{\text{in}} = \frac{I_o}{1 - D}$ (jauh lebih besar dari $I_o$!)</li>
    <li>Riak arus $\Delta I_L = \frac{V_{\text{in}} D}{f_s L}$</li>
    <li>Stres energi $W_{m,\max} = \frac{1}{2}L I_{\text{pk}}^2$ pada input tegangan minimum ($D_{\max}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Siklus kerja maksimum $D_{\max} = 1 - V_{\text{in,min}}/V_o$; arus beban $I_o$ ($\mathrm{A}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi kasus terburuk pada $V_{\text{in,min}}$: hitung $D_{\max}$, $I_L = I_o/(1 - D_{\max})$, $L = \frac{V_{\text{in,min}} D_{\max}}{f_s \Delta I_L}$, lalu $I_{\text{pk}} = I_L + \Delta I_L/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Konverter boost $V_{\text{in}} = 12\,\mathrm{V}$, $V_o = 24\,\mathrm{V}$ ($D = 0{,}50$), $I_o = 2{,}0\,\mathrm{A}$, $f_s = 100\,\mathrm{kHz}$, target $\Delta I_L = 1{,}0\,\mathrm{A}$. Arus rata-rata induktor $I_L = 2/(1-0{,}5) = 4{,}0\,\mathrm{A}$. Maka $L = (12\times 0{,}5)/(10^5\times 1{,}0) = 60\,\mu\mathrm{H}$, $I_{\text{pk}} = 4{,}5\,\mathrm{A}$, dan $W_{m,\max} = 0{,}5(60\times 10^{-6})(20{,}25) = 0{,}608\,\mathrm{mJ}$. Latihan: Jika $V_{\text{in}}$ turun ke $6\,\mathrm{V}$ ($D = 0{,}75$), berapa $I_L$ rata-rata? Jawaban: $2/(0{,}25) = 8{,}0\,\mathrm{A}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal mengabaikan rugi dioda dan $R_{\text{dc}}$ yang membatasi penguatan praktis saat $D &gt; 0{,}85$.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan alasan mengapa induktor boost membutuhkan energi tersimpan lebih besar daripada buck. Sumber: Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $I_{\text{pk}}$ memakai $I_o$ alih-alih $I_{\text{in}} = I_o/(1-D)$ sehingga induktor langsung jenuh.</p>
  </details>
  <details>
  <summary><h3>D. Mode Konduksi Kontinu (CCM) vs Diskontinu (DCM)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan operasi ketika arus induktor selalu positif (CCM) dari operasi ketika energi inti dikosongkan penuh setiap siklus (DCM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas induktansi kritis $L_{\text{crit}}$ antara CCM dan DCM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat batas CCM/DCM: $\Delta I_L / 2 = I_L$</li>
    <li>Pada buck: $L_{\text{crit}} = \frac{(1 - D) R_{\text{load}}}{2 f_s}$</li>
    <li>Implikasi pada rugi inti: DCM memiliki $\Delta B$ jauh lebih besar (rugi inti tinggi) namun dioda bebas <em>reverse recovery</em></li>
    <li>Energi per siklus DCM: $P_o = \frac{1}{2} L I_{\text{pk}}^2 f_s$ (untuk buck-boost/flyback)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi kritis $L_{\text{crit}}$ ($\mathrm{H}$); beban resistif $R_{\text{load}} = V_o/I_o$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk buck, hitung $L_{\text{crit}} = \frac{(1-D)R_{\text{load}}}{2f_s}$. Bila $L &gt; L_{\text{crit}}$, konverter bekerja di CCM; bila $L &lt; L_{\text{crit}}$, konverter masuk ke DCM.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Buck $V_o = 5\,\mathrm{V}$, $D = 0{,}40$, $f_s = 250\,\mathrm{kHz}$, beban ringan $I_o = 0{,}50\,\mathrm{A}$ ($R_{\text{load}} = 10\,\Omega$). Maka $L_{\text{crit}} = (0{,}60\times 10)/(5\times 10^5) = 12\,\mu\mathrm{H}$. Jika induktor bernilai $10\,\mu\mathrm{H}$, konverter otomatis masuk DCM. Latihan: Apa yang terjadi pada $L_{\text{crit}}$ bila beban bertambah besar ($I_o = 5\,\mathrm{A}$, $R_{\text{load}} = 1\,\Omega$)? Jawaban: $L_{\text{crit}} = 1{,}2\,\mu\mathrm{H}$ (beroperasi dalam di CCM).</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis perbandingan kendali loop tegangan DCM vs CCM berada di luar cakupan buku fisika ini.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung terpakai untuk analisis flyback DCM di Bab 16. Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira nilai induktansi riak $L$ yang sama menjamin mode CCM di semua beban; saat beban ringan arus selalu turun ke DCM.</p>
  </details>
  <details>
  <summary><h3>E. Riak Kerapatan Fluks ($\Delta B$) dari Tegangan Induktor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan parameter listrik $\Delta I_L$ langsung dengan ayunan fluks magnetik $\Delta B$ di dalam inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\Delta B$ puncak-ke-puncak untuk memeriksa rugi inti AC (dengan rumus Steinmetz/iGSE dari Buku 14).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan $\Delta B = \frac{L \Delta I_L}{N A_e} = \frac{v_{L,\text{on}} D}{f_s N A_e}$</li>
    <li>Komponen DC $B_{\text{dc}} = \frac{L I_L}{N A_e}$ dan puncak $B_{\text{pk}} = B_{\text{dc}} + \Delta B/2$</li>
    <li>Pengecekan ganda: $B_{\text{pk}} &lt; B_{\text{sat}}(T)$ (saturasi) dan $\Delta B/2$ wajar (rugi inti)</li>
    <li>Peran riak tinggi terhadap pemanasan inti meskipun $B_{\text{dc}}$ sedang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Ayunan rapat fluks puncak-ke-puncak $\Delta B$ ($\mathrm{T}$); komponen searah $B_{\text{dc}}$ ($\mathrm{T}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $\Delta B = \frac{L\Delta I_L}{N A_e}$ dan $B_{\text{pk}} = \frac{L I_{\text{pk}}}{N A_e}$. Gunakan $\Delta B/2$ sebagai amplitudo AC saat memperkirakan rugi inti menggunakan data Buku 14.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor buck $L = 10\,\mu\mathrm{H}$, $N = 10$ lilit, $A_e = 50\,\mathrm{mm^2}$ ($5\times 10^{-5}\,\mathrm{m^2}$), $I_{\text{dc}} = 4{,}0\,\mathrm{A}$, $\Delta I_L = 1{,}2\,\mathrm{A}$. Maka $B_{\text{dc}} = 40\times 10^{-6}/(5\times 10^{-4}) = 0{,}080\,\mathrm{T}$, $\Delta B = 12\times 10^{-6}/(5\times 10^{-4}) = 0{,}024\,\mathrm{T}$, dan $B_{\text{pk}} = 0{,}092\,\mathrm{T}$. Latihan: Bila $N$ dikurangi separuh menjadi 5 lilit (dengan $L$ dijaga sama lewat pengecilan celah), berapa $B_{\text{pk}}$ baru? Jawaban: Berlipat dua menjadi $0{,}184\,\mathrm{T}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada saturasi lokal dan celah udara terdistribusi/terpusat linear.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan utama dari analisis rangkaian Bab 15 ke perhitungan produk luas Bab 17. Sumber: McLyman (2011); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan $B_{\text{pk}}$ total (termasuk bias DC) sebagai amplitudo AC pada rumus Steinmetz sehingga rugi inti meleset sangat besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Induktor Terkopel pada Konverter Flyback dan Snubber</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah konverter flyback sebagai contoh utama komponen hibrida yang menyimpan energi seperti induktor namun menyediakan isolasi galvanik seperti transformator.</p>
  <details>
  <summary><h3>A. Mengapa Komponen Flyback Sebenarnya Induktor Terkopel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis pemisahan waktu pengisian fluks (saat saklar primer ON) dan pelepasan fluks (saat saklar OFF).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan aliran arus primer, sekunder, dan arah titik pada kedua fase kerja konverter flyback.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fase ON (primer aktif, dioda sekunder terbalik): energi $\frac{1}{2}L_p I_{\text{pk}}^2$ disimpan di celah udara</li>
    <li>Fase OFF (primer terbuka, dioda sekunder menghantar): energi dikirim ke beban melalui belitan sekunder</li>
    <li>Arah titik berlawanan (inverse polarity) agar sekunder menghantar saat $v_p$ berbalik</li>
    <li>Kebutuhan wajib celah udara (berbeda dari transformator forward/daya murni)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Induktansi primer magnetisasi $L_p$ ($\mathrm{H}$); rasio lilitan $n = N_p/N_s$; tegangan pantulan $V_{\text{RO}} = n(V_o + V_D)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa polaritas titik: arus masuk titik di primer saat ON membuat sisi bertitik positif, sehingga dioda sekunder harus menghantar ketika sisi bertitik sekunder menjadi negatif (fase OFF).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flyback $N_p/N_s = 10:1$ mencatu output $V_o = 12\,\mathrm{V}$ ($V_D = 0{,}7\,\mathrm{V}$). Saat saklar primer mati, tegangan pantulan ke primer adalah $V_{\text{RO}} = 10(12{,}7) = 127\,\mathrm{V}$. Bila $V_{\text{in}} = 310\,\mathrm{V}$, tegangan saklar minimum (sebelum spike bocor) adalah $310 + 127 = 437\,\mathrm{V}$. Latihan: Hitung $V_{\text{RO}}$ bila $N_p/N_s = 8:1$. Jawaban: $101{,}6\,\mathrm{V}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain pengendali PWM atau umpan balik optokopler.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan konsep celah udara (Bab 4), konvensi titik (Bab 7), dan volt-second (Bab 15). Sumber: Erickson &amp; Maksimović (2020); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang inti ferit tertutup tanpa celah udara pada flyback sehingga inti langsung jenuh pada arus beban kecil.</p>
  </details>
  <details>
  <summary><h3>B. Hubungan Daya Keluaran dan Energi Tersimpan (DCM Flyback)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan daya transfer flyback DCM langsung dari laju pengosongan energi magnetik $P = \frac{1}{2} L_p I_{\text{pk}}^2 f_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $L_p$ maksimum dan $I_{\text{pk}}$ yang diperlukan untuk spesifikasi daya $P_o$, efisiensi $\eta$, dan frekuensi $f_s$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Daya input rata-rata $P_{\text{in}} = P_o / \eta$</li>
    <li>Energi per siklus $W_m = \frac{P_o}{\eta f_s} = \frac{1}{2} L_p I_{\text{pk}}^2$</li>
    <li>Hubungan $I_{\text{pk}} = \frac{V_{\text{in,min}} D_{\max}}{L_p f_s}$</li>
    <li>Gabungan rumus: $L_p = \frac{\eta (V_{\text{in,min}} D_{\max})^2}{2 P_o f_s}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya keluaran $P_o$ ($\mathrm{W}$); efisiensi konverter $\eta$; tegangan input minimum $V_{\text{in,min}}$ ($\mathrm{V}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tentukan $D_{\max}$ (biasanya $0{,}45\text{–}0{,}50$ pada $V_{\text{in,min}}$). Hitung $L_p$ dari rumus energi DCM dan verifikasi $I_{\text{pk}}$ serta margin waktu mati (dead time).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flyback DCM $P_o = 30\,\mathrm{W}$, $\eta = 0{,}85$ ($P_{\text{in}} = 35{,}3\,\mathrm{W}$), $f_s = 65\,\mathrm{kHz}$, $V_{\text{in,min}} = 120\,\mathrm{V}$, $D_{\max} = 0{,}45$. Maka $L_p = \frac{0{,}85(120\times 0{,}45)^2}{2(30)(65000)} = 635\,\mu\mathrm{H}$, dan $I_{\text{pk}} = \frac{54}{635\times 10^{-6}\times 65000} = 1{,}31\,\mathrm{A}$. Latihan: Periksa daya $\frac{1}{2}L_p I_{\text{pk}}^2 f_s$. Jawaban: $0{,}5(635\times 10^{-6})(1{,}716)(65000) \approx 35{,}4\,\mathrm{W}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada mode CCM, $L_p$ lebih besar dan perhitungan melibatkan komponen DC ditambah riak.</p>
  <h4>Keterkaitan</h4>
  <p>Langsung dipakai pada penentuan $A_p$ inti flyback di Bab 17. Sumber: Hurley &amp; Wölfle (2013); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membagi daya output dengan efisiensi $\eta$ saat menghitung energi input yang wajib disimpan inti.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Induktansi Bocor ($L_{\ell p}$) dan Klem RCD</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lonjakan tegangan dan daya panas pada rangkaian klem RCD akibat energi bocor yang tidak tertaut ke sekunder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya disipasi klem RCD berdasarkan $L_{\ell p}$, $I_{\text{pk}}$, $V_{\text{clamp}}$, dan $V_{\text{RO}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Alasan $L_{\ell p}$ tidak dapat mentransfer energinya ke sekunder saat saklar mati</li>
    <li>Energi yang dibuang ke klem: $P_{\text{clamp}} = \frac{1}{2} L_{\ell p} I_{\text{pk}}^2 f_s \cdot \frac{V_{\text{clamp}}}{V_{\text{clamp}} - V_{\text{RO}}}$</li>
    <li>Trade-off pemilihan $V_{\text{clamp}}$: makin dekat ke $V_{\text{RO}}$, makin besar rugi klem; makin tinggi, makin besar stres saklar</li>
    <li>Resistor klem $R_{\text{clamp}} = V_{\text{clamp}}^2 / P_{\text{clamp}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan klem RCD $V_{\text{clamp}}$ ($\mathrm{V}$); induktansi bocor primer $L_{\ell p}$ ($\mathrm{H}$); rasio faktor $V_{\text{clamp}}/(V_{\text{clamp}} - V_{\text{RO}})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih $V_{\text{clamp}} \approx 1{,}3\text{–}1{,}5\,V_{\text{RO}}$ (sambil memastikan $V_{\text{in,max}} + V_{\text{clamp}} &lt; 0{,}85\,V_{\text{DS,max}}$ saklar). Hitung $P_{\text{clamp}}$ dan $R_{\text{clamp}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flyback $I_{\text{pk}} = 1{,}3\,\mathrm{A}$, $f_s = 65\,\mathrm{kHz}$, $L_{\ell p} = 15\,\mu\mathrm{H}$ ($2{,}4\%$ dari $L_p$), $V_{\text{RO}} = 100\,\mathrm{V}$, dan dipilih $V_{\text{clamp}} = 150\,\mathrm{V}$. Daya klem $P_{\text{clamp}} = 0{,}5(15\times 10^{-6})(1{,}69)(65000)\times(150/50) = 2{,}47\,\mathrm{W}$, sehingga $R_{\text{clamp}} = 150^2/2{,}47 = 9{,}1\,\mathrm{k}\Omega$. Latihan: Jika interleaving memangkas $L_{\ell p}$ menjadi $5\,\mu\mathrm{H}$, berapa $P_{\text{clamp}}$ baru? Jawaban: $0{,}82\,\mathrm{W}$ (menghemat $1{,}65\,\mathrm{W}$!).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus berlaku pada klem RCD standar non-regeneratif.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat urgensi teknik interleaving belitan Bab 8C. Sumber: Erickson &amp; Maksimović (2020); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira rugi snubber hanya sama dengan $\frac{1}{2}L_{\ell p} I_{\text{pk}}^2 f_s$ tanpa faktor pengali $V_{\text{clamp}}/(V_{\text{clamp}}-V_{\text{RO}})$.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Rasio Lilitan dan Celah Udara Inti Flyback</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur lengkap penentuan $N_p, N_s$, dan $l_g$ pada inti ferit bercelah untuk induktor terkopel flyback.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $N_p$, $N_s$, dan $l_g$ terkoreksi fringing dari target $L_p$, $I_{\text{pk}}$, $A_e$, dan $B_{\max}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jumlah lilitan primer minimum $N_p = \frac{L_p I_{\text{pk}}}{B_{\max} A_e}$</li>
    <li>Pembulatan bilangan bulat $N_s$ dan penyesuaian ulang $N_p = \text{round}(n N_s)$</li>
    <li>Estimasi awal celah udara $l_g \approx \frac{\mu_0 N_p^2 A_e}{L_p}$</li>
    <li>Koreksi balik faktor fringing $F$ (Bab 4C) agar $L_p$ tidak berlebih</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas efektif inti $A_e$ ($\mathrm{m^2}$); batas fluks puncak $B_{\max}$ ($\mathrm{T}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan: (1) Hitung $N_p \ge L_p I_{\text{pk}}/(B_{\max} A_e)$; (2) Tentukan $N_s$ bulat lalu bulatkan ulang $N_p$; (3) Hitung $l_g = \mu_0 N_p^2 A_e / L_p$; (4) Verifikasi fringing $F$ dan periksa $B_{\max}$ akhir.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Target $L_p = 600\,\mu\mathrm{H}$, $I_{\text{pk}} = 1{,}3\,\mathrm{A}$, inti ferit $A_e = 1{,}0\,\mathrm{cm^2}$, $B_{\max} = 0{,}28\,\mathrm{T}$. Maka $N_p \ge (6\times 10^{-4}\times 1{,}3)/(0{,}28\times 10^{-4}) = 27{,}9 \to 28$ lilit. Estimasi celah awal: $l_g \approx (4\pi\times 10^{-7})(28^2)(10^{-4})/(6\times 10^{-4}) = 0{,}164\,\mathrm{mm}$. Latihan: Jika $N_p$ dinaikkan ke 32 lilit, berapa $l_g$ awal? Jawaban: $0{,}164\times (32/28)^2 = 0{,}214\,\mathrm{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pabrikan inti biasanya menjual celah terukur standar ($A_L$ tertentu), sehingga $l_g$ disesuaikan atau digerinda khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung hasil Bab 4 ke kasus komponen nyata. Sumber: Hurley &amp; Wölfle (2013); McLyman (2011).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pembulatan $N_s$ dan $N_p$ tanpa memeriksa ulang apakah rasio $V_{\text{RO}}$ dan $B_{\max}$ berubah signifikan.</p>
  </details>
  <details>
  <summary><h3>E. Regulasi Silang (Cross-Regulation) pada Flyback Multi-Output</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa output sekunder tambahan sering menyimpang tegangannya bila induktansi bocor tidak seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi faktor yang memengaruhi akurasi tegangan pada rel sekunder tak teregulasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kopling tidak sempurna antar-belitan sekunder menghasilkan lonjakan berbeda</li>
    <li>Efek jatuh tegangan dioda dan resistansi belitan sekunder</li>
    <li>Strategi interleaving sekunder utama terhadap sekunder bantu</li>
    <li>Kebutuhan post-regulator linear atau mag-amp bila toleransi ketat ($&lt;\pm 2\%$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kopling antar-sekunder $k_{s1,s2}$; simpangan tegangan silang $\Delta V_o / V_o$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pastikan seluruh sekunder digulung berdekatan (bahkan bifilar bila memungkinkan) dengan primer di-interleave simetris di sekitar mereka, agar rasio fluks bocor tiap sekunder serendah mungkin.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Flyback dengan output utama $5\,\mathrm{V}$ teregulasi dan output bantu $12\,\mathrm{V}$ tanpa umpan balik: saat beban $5\,\mathrm{V}$ penuh dan $12\,\mathrm{V}$ ringan, tegangan $12\,\mathrm{V}$ sering melonjak ke $13{,}5\text{–}15\,\mathrm{V}$ akibat lonjakan energi bocor primer–sekunder. Latihan: Sebutkan dua cara sederhana meredam lonjakan tersebut. Jawaban: Interleaving belitan yang lebih ketat dan pemasangan beban minimum (<em>preload resistor</em>) pada rel bantu.</p>
  <h4>Batas Cakupan</h4>
  <p>Kuantifikasi tepat memerlukan model matriks induktansi bocor $3\times 3$ atau simulasi rangkaian.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan model multi-belitan Bab 6D dan Bab 9E ke praktik konverter daya. Sumber: Erickson &amp; Maksimović (2020); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira menambah lilitan sekunder bantu menyelesaikan masalah lonjakan tegangan beban ringan; justru hanya menggeser rata-rata tanpa meredam puncak bocor.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Konsep Produk Luas (Ap) dan Batas Saturasi–Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan metode klasik area product ($A_p = W_a A_e$) McLyman untuk menaksir ukuran fisik minimum inti induktor maupun transformator dari kebutuhan energi dan daya.</p>
  <details>
  <summary><h3>A. Penurunan Produk Luas ($A_p$) untuk Induktor Penyimpan Energi</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan syarat batas fluks saturasi dan syarat ruang jendela belitan untuk menghasilkan indikator ukuran inti $A_p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan rumus $A_p = W_a A_e \ge \frac{L I_{\text{pk}} I_{\text{rms}}}{K_u J B_{\max}}$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas magnetik: $N A_e \ge \frac{L I_{\text{pk}}}{B_{\max}}$</li>
    <li>Batas jendela tembaga: $K_u W_a \ge \frac{N I_{\text{rms}}}{J}$</li>
    <li>Perkalian kedua syarat menghilangkan variabel $N$</li>
    <li>Ketergantungan kuat pada faktor isi jendela $K_u$ (0,3–0,5) dan rapat arus $J$ ($3\text{–}6\,\mathrm{A/mm^2}$)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Produk luas $A_p = W_a A_e$ ($\mathrm{m^4}$ atau $\mathrm{cm^4}$); luas jendela $W_a$ ($\mathrm{m^2}$); faktor isi jendela $K_u$; rapat arus $J$ ($\mathrm{A/m^2}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $A_p = \frac{L I_{\text{pk}} I_{\text{rms}}}{K_u J B_{\max}}$ dalam satuan SI ($\mathrm{m^4}$), lalu konversi ke $\mathrm{cm^4}$ dengan mengalikan $10^8$ untuk dicocokkan ke katalog inti.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Induktor memiliki $L = 100\,\mu\mathrm{H}$, $I_{\text{pk}} = 6{,}0\,\mathrm{A}$, $I_{\text{rms}} = 5{,}0\,\mathrm{A}$, $K_u = 0{,}40$, $J = 4\times 10^6\,\mathrm{A/m^2}$ ($4\,\mathrm{A/mm^2}$), dan $B_{\max} = 0{,}30\,\mathrm{T}$. Maka $A_p = \frac{(10^{-4})(6)(5)}{(0{,}4)(4\times 10^6)(0{,}30)} = 6{,}25\times 10^{-9}\,\mathrm{m^4} = 0{,}625\,\mathrm{cm^4}$. Latihan: Jika $J$ diturunkan menjadi $2\,\mathrm{A/mm^2}$ agar lebih dingin, berapa $A_p$ baru? Jawaban: $1{,}25\,\mathrm{cm^4}$ (ukuran inti membesar dua kali lipat!).</p>
  <h4>Batas Cakupan</h4>
  <p>Metode $A_p$ adalah alat penaksiran awal (first-pass sizing); desain akhir tetap memerlukan verifikasi rugi dan suhu.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar langsung untuk membandingkan ukuran fisik transformator di Bab 17B. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan $A_e$ dalam $\mathrm{cm^2}$, $J$ dalam $\mathrm{A/mm^2}$, dan $L$ dalam $\mu\mathrm{H}$ tanpa mengonversi semuanya ke SI.</p>
  </details>
  <details>
  <summary><h3>B. Penurunan Produk Luas ($A_p$) untuk Transformator Daya</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus $A_p$ transformator dari daya semu total $P_t$, frekuensi $f$, dan bentuk gelombang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ukuran inti minimum transformator daya 50 Hz maupun transformator switching 100 kHz.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus $A_p = \frac{P_t}{K_f K_u J B_{\max} f}$</li>
    <li>Konstanta bentuk gelombang $K_f = 4{,}44$ (sinus) atau $4{,}00$ (kotak)</li>
    <li>Definisi daya semu total belitan $P_t = P_{\text{in}} + P_{\text{out}}$ (setara $P_o(1 + 1/\eta)$)</li>
    <li>Pembuktian hukum penskalaan: ukuran inti menyusut drastis seiring kenaikan frekuensi $f$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya semu total belitan $P_t$ ($\mathrm{VA}$ atau $\mathrm{W}$); faktor bentuk gelombang $K_f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan $A_p = \frac{P_o(1 + 1/\eta)}{K_f K_u J B_{\max} f}$ (untuk transformator dua-belitan sederhana, atau pakai $P_t = \sum V_k I_k$ untuk multi-belitan). Pastikan $B_{\max}$ dibatasi rugi inti pada frekuensi tinggi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Transformator $P_o = 100\,\mathrm{W}$ ($\eta = 0{,}95$, $P_t = 205\,\mathrm{W}$), $K_u = 0{,}40$, $J = 4\times 10^6\,\mathrm{A/m^2}$. Pada $50\,\mathrm{Hz}$ ($K_f = 4{,}44$, $B_{\max} = 1{,}4\,\mathrm{T}$): $A_p = 4{,}12\times 10^{-7}\,\mathrm{m^4} = 41{,}2\,\mathrm{cm^4}$. Pada $50\,\mathrm{kHz}$ ($K_f = 4{,}00$, $B_{\max} = 0{,}15\,\mathrm{T}$): $A_p = 4{,}27\times 10^{-9}\,\mathrm{m^4} = 0{,}427\,\mathrm{cm^4}$ (hampir $100\times$ lebih kecil!). Latihan: Hitung $A_p$ pada $100\,\mathrm{kHz}$ bila $B_{\max}$ diturunkan ke $0{,}10\,\mathrm{T}$. Jawaban: $0{,}320\,\mathrm{cm^4}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pada frekuensi sangat tinggi ($&gt;500\,\mathrm{kHz}$), kenaikan rugi AC dan syarat isolasi membuat penyusutan melambat.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat intuisi utama Bab 1 dan Bab 9B tentang keuntungan switching frekuensi tinggi. Sumber: McLyman (2011); Kazimierczuk (2014).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $P_t = P_o$ (hanya output) alih-alih $P_{\text{in}} + P_{\text{out}}$ sehingga jendela inti tidak cukup memuat kedua belitan.</p>
  </details>
  <details>
  <summary><h3>C. Faktor Pengisian Jendela ($K_u$) dan Realitas Konstruksi Belitan</h3></summary>
  <p><strong>Catatan:</strong> Merinci semua komponen yang memakan ruang jendela inti selain tembaga murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memperkirakan nilai $K_u$ realistis berdasarkan jenis kawat, bobin, dan syarat isolasi keselamatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengurangan luas jendela oleh bobin plastik ($10\text{–}20\%$)</li>
    <li>Ruang antar-lingkaran kawat bulat ($\pi/4 \approx 0{,}785$ ideal, aktual lebih kecil)</li>
    <li>Ketebalan enamel kawat, pita isolasi antar-lapis, dan margin tepi (creepage)</li>
    <li>Nilai $K_u$ tipikal: $0{,}4\text{–}0{,}5$ (lilitan rapat daya rendah), $0{,}25\text{–}0{,}35$ (terisolasi tinggi/Litz)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Faktor pengisian tembaga total $K_u = A_{\text{cu,tot}} / W_a$ (tak berdimensi, $0 &lt; K_u &lt; 1$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Perkirakan $K_u = k_{\text{bobin}} \times k_{\text{packing}} \times k_{\text{insul}} \times k_{\text{margin}}$. Setelah memilih diameter kawat, selalu hitung ulang luas penampang total seluruh kawat dan isolasi agar benar-benar muat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Jika bobin memakan $15\%$ ($0{,}85$), susunan kawat bulat ($0{,}70$), isolasi antar-lapis ($0{,}80$), dan margin pita tepi ($0{,}85$), maka $K_u = 0{,}85\times 0{,}70\times 0{,}80\times 0{,}85 = 0{,}40$. Latihan: Bila dipakai kawat Litz dengan lapisan isolasi sutra ekstra sehingga $k_{\text{packing}}$ turun ke $0{,}45$, berapa $K_u$? Jawaban: $0{,}26$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan nilai katalog $W_a$ penuh tanpa mengurangi tebal dinding bobin adalah kesalahan paling sering.</p>
  <h4>Keterkaitan</h4>
  <p>Menghindarkan kegagalan perakitan fisik saat beralih dari hitungan teori ke gulungan nyata. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $K_u = 0{,}70$ untuk transformator terisolasi jala-jala sehingga lilitan sekunder meluap keluar dari jendela inti.</p>
  </details>
  <details>
  <summary><h3>D. Estimasi Kenaikan Suhu Tunak ($\Delta T$) dan Rapat Arus Aman</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan rugi total komponen ($P_c + P_{\text{cu}}$) dengan luas permukaan disipasi panas untuk menaksir $\Delta T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung estimasi kenaikan suhu komponen magnetik dengan korelasi resistansi termal empiris.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model konveksi–radiasi sederhana: $\Delta T = R_{\text{th}} P_{\text{tot}}$</li>
    <li>Korelasi empiris McLyman: $\Delta T = 450 \left(\frac{P_{\text{tot}}}{A_t}\right)^{0{,}826}$ ($A_t$ dalam $\mathrm{cm^2}$, $\Delta T$ dalam $^\circ\mathrm{C}$)</li>
    <li>Batas kelas isolasi kawat (Kelas B $130\,^\circ\mathrm{C}$, Kelas F $155\,^\circ\mathrm{C}$, Kelas H $180\,^\circ\mathrm{C}$)</li>
    <li>Ketergantungan balik: suhu naik → $R_{\text{dc}}$ naik → $P_{\text{cu}}$ naik (iterasi termal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas permukaan total pembuang panas $A_t$ ($\mathrm{cm^2}$); resistansi termal $R_{\text{th}}$ ($\mathrm{K/W}$); kenaikan suhu $\Delta T$ ($^\circ\mathrm{C}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Hitung $P_{\text{tot}} = P_c + P_{\text{cu}}(T_{\text{est}})$ lalu estimasi $\Delta T = 450(P_{\text{tot}}/A_t)^{0{,}826}$. Pastikan $T_{\text{amb}} + \Delta T$ berada minimal $15\text{–}20\,^\circ\mathrm{C}$ di bawah batas kelas isolasi maupun suhu Curie.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Inti+belitan memiliki luas permukaan $A_t = 40\,\mathrm{cm^2}$ dan rugi total $P_{\text{tot}} = 2{,}0\,\mathrm{W}$ ($P_{\text{tot}}/A_t = 0{,}050\,\mathrm{W/cm^2}$). Maka $\Delta T = 450(0{,}050)^{0{,}826} = 450(0{,}0842) \approx 37{,}9\,^\circ\mathrm{C}$. Pada $T_{\text{amb}} = 40\,^\circ\mathrm{C}$, suhu kerja sekitar $78\,^\circ\mathrm{C}$. Latihan: Bila $P_{\text{tot}}$ naik menjadi $4{,}0\,\mathrm{W}$ pada $A_t$ sama, berapa $\Delta T$? Jawaban: $37{,}9\times 2^{0{,}826} \approx 67{,}2\,^\circ\mathrm{C}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Korelasi McLyman berlaku untuk konveksi udara diam alami; pendinginan kipas atau potting resin mengubah koefisien secara signifikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung langsung ke bahasan keamanan termal inti di Buku 14 dan validasi prototipe Bab 18. Sumber: McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung $\Delta T$ memakai suhu lingkungan ruang $25\,^\circ\mathrm{C}$ padahal komponen berada di dalam kotak tertutup ber-suhu $50\,^\circ\mathrm{C}$.</p>
  </details>
  <details>
  <summary><h3>E. Iterasi Desain Terpadu: Saturasi vs Rugi vs Suhu</h3></summary>
  <p><strong>Catatan:</strong> Menyusun diagram alir iterasi realistis antara pilihan $A_p$, jumlah lilitan $N$, $B_{\max}$, dan kenaikan suhu $\Delta T$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan apakah ukuran inti harus diperbesar, frekuensi diubah, atau bahan inti diganti ketika batas gagal terpenuhi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Langkah 1: Tentukan target elektrik ($L$ atau $P_t$, $f$, $I_{\text{pk}}$, $I_{\text{rms}}$)</li>
    <li>Langkah 2: Pilih kelas bahan dan taksir $A_p$</li>
    <li>Langkah 3: Hitung $N$, celah $l_g$, ukuran kawat, dan verifikasi isi jendela $K_u$</li>
    <li>Langkah 4: Hitung $P_c$, $P_{\text{cu}}(T)$, dan $\Delta T$; iterasi bila $\Delta T &gt; \Delta T_{\max}$ atau $B_{\text{pk}} &gt; B_{\text{sat}}(T)$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada notasi baru; merangkum seluruh besaran Bab 3–17.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika gagal pada batas saturasi: tambah $A_e$, tambah $l_g$, atau naikkan $N$. Jika gagal pada batas suhu: turunkan $B_{\max}$ (bila $P_c$ dominan), pakai kawat Litz/lebih besar (bila $P_{\text{cu}}$ dominan), atau naikkan satu ukuran inti $A_p$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Sebuah induktor memenuhi $B_{\text{pk}} &lt; B_{\text{sat}}$ tetapi memanas hingga $\Delta T = 85\,^\circ\mathrm{C}$ dengan $70\%$ rugi berasal dari tembaga AC. Langkah perbaikan paling efektif bukan memperbesar $A_e$, melainkan mengganti kawat padat menjadi kawat Litz atau melakukan interleaving. Latihan: Apa perbaikan utama bila $75\%$ rugi berasal dari inti ferit? Jawaban: Turunkan $\Delta B$ (tambah lilitan atau perbesar $A_e$) atau pindah ke grade ferit rugi lebih rendah.</p>
  <h4>Batas Cakupan</h4>
  <p>Menyiapkan dasar sebelum melakukan studi kasus komparatif vendor menyeluruh di Buku 17.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi rangkuman sintesis desain sebelum masuk ke pengujian akhir Bab 18. Sumber: McLyman (2011); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan satu putaran hitung linear tanpa iterasi ulang ketika suhu akhir jauh berbeda dari tebakan awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengukuran Induktansi, Audit Energi, dan Batas Cakupan Lintas Buku</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan prosedur pengukuran karakterisasi induktor/transformator berinti, daftar periksa audit energi, glosarium kunci, dan jembatan menuju Buku 17, Buku 46, serta Bidang 04.</p>
  <details>
  <summary><h3>A. Pengukuran Induktansi dan Saturasi Arus Bias DC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode memverifikasi induktansi diferensial $L_d(I_{\text{dc}})$ menggunakan uji pulsa tegangan atau LCR meter ber-bias.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan arus saturasi praktis ($I_{\text{sat,20\%}}$) dari kemiringan kurva arus osiloskop pada uji pulsa persegi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Keterbatasan LCR meter standar sinyal kecil (tidak mendeteksi saturasi!)</li>
    <li>Uji pulsa tegangan (voltage-pulse tester): $L_d(i) = \frac{V_{\text{dc}}}{di/dt}$</li>
    <li>Tanda jenuh pada osiloskop: kurva $i(t)$ berubah dari garis lurus menjadi melengkung tajam ke atas</li>
    <li>Definisi industri $I_{\text{sat}}$ (penurunan $L_d$ sebesar 10%, 20%, atau 30% dari nilai awal)</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan pulsa uji $V_{\text{dc}}$ ($\mathrm{V}$); kemiringan arus $di/dt$ ($\mathrm{A/s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Terapkan tegangan DC bersih melintasi induktor melalui saklar cepat terkendali dan rekam $i(t)$ dengan probe arus. Saat kemiringan awal $di/dt$ meningkat sebesar $25\%$, $L_d$ telah turun $20\%$; arus pada titik tersebut adalah $I_{\text{sat,20\%}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Uji pulsa $V_{\text{dc}} = 20\,\mathrm{V}$ pada induktor menunjukkan kemiringan awal $di/dt = 0{,}20\,\mathrm{A/\mu s}$ sehingga $L_0 = 20/0{,}20 = 100\,\mu\mathrm{H}$. Pada arus $I = 5{,}5\,\mathrm{A}$, kemiringan meningkat menjadi $0{,}25\,\mathrm{A/\mu s}$ ($L_d = 80\,\mu\mathrm{H}$, turun $20\%$), maka $I_{\text{sat,20\%}} = 5{,}5\,\mathrm{A}$. Latihan: Pada $I = 6{,}5\,\mathrm{A}$, jika $di/dt = 0{,}40\,\mathrm{A/\mu s}$, berapa $L_d$? Jawaban: $50\,\mu\mathrm{H}$ (turun $50\%$, inti sudah jenuh berat!).</p>
  <h4>Batas Cakupan</h4>
  <p>Pastikan durasi pulsa sangat pendek agar tidak memanaskan atau merusak resistor shunt/saklar.</p>
  <h4>Keterkaitan</h4>
  <p>Memvalidasi teori induktansi diferensial Bab 2C secara eksperimental. Sumber: Hurley &amp; Wölfle (2013); Van den Bossche &amp; Valchev (2005).</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap induktor lulus uji hanya karena pembacaan LCR meter 1 mA sesuai nilai target tanpa pernah mengujinya pada arus puncak.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi Laboratorium $R_{\text{ac}}(f)$ dan $f_{\text{SRF}}$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur ekstraksi resistansi AC efektif dan frekuensi resonansi mandiri dari sapuan impedansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memisahkan komponen induktif, resistif, dan kapasitif dari kurva $|Z(f)|$ dan sudut fase $\phi(f)$.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengukuran kurva impedansi menggunakan impedance analyzer / VNA</li>
    <li>Identifikasi $f_{\text{SRF}}$ pada puncak $|Z(f)|$ dan perlintasan nol fase ($\phi = 0^\circ$)</li>
    <li>Ekstraksi $R_{\text{ac}} = |Z|\cos\phi$ jauh di bawah $f_{\text{SRF}}$</li>
    <li>Hati-hati pemisahan rugi inti vs rugi belitan saat mengukur $R_{\text{ac}}$ dengan inti terpasang</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Impedansi terukur $|Z|$ ($\Omega$); sudut fase $\phi$ (derajat); resistansi seri ekuivalen $\text{ESR} = |Z|\cos\phi$ ($\Omega$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sapukan frekuensi dari di bawah frekuensi kerja hingga melewati $f_{\text{SRF}}$. Catat $f_{\text{SRF}}$, hitung $C_p = \frac{1}{(2\pi f_{\text{SRF}})^2 L}$, lalu catat ESR pada frekuensi kerja.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Pada frekuensi $100\,\mathrm{kHz}$, induktor $L = 100\,\mu\mathrm{H}$ memiliki $|Z| = 62{,}9\,\Omega$ dan $\phi = 89{,}0^\circ$. Maka $R_{\text{ac}} = 62{,}9\cos(89^\circ) = 1{,}10\,\Omega$ dan $Q = \tan(89^\circ) = 57{,}3$. Latihan: Jika $R_{\text{dc}}$ kawat hanya $0{,}20\,\Omega$, faktor apa saja yang menyumbang selisih $0{,}90\,\Omega$? Jawaban: Rugi efek kulit, efek kedekatan, fluks tepi celah, dan rugi inti AC.</p>
  <h4>Batas Cakupan</h4>
  <p>Ketelitian pengukuran sudut fase mendekati $90^\circ$ sangat sensitif terhadap kalibrasi perlengkapan uji (fixture compensation).</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi validasi teori efek kulit–kedekatan Bab 11 dan SRF Bab 10E. Sumber: Kazimierczuk (2014); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan pengukuran ESR pada frekuensi mendekati $f_{\text{SRF}}$ dan mengiranya sebagai resistansi AC tembaga murni.</p>
  </details>
  <details>
  <summary><h3>C. Daftar Periksa Audit Energi dan Keselamatan Komponen Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan checklist sistematis untuk memverifikasi kelayakan desain induktor atau transformator sebelum produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaudit spesifikasi magnetik, elektrik, termal, dan keselamatan secara menyeluruh dalam satu daftar periksa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Audit energi &amp; saturasi: cek $W_m = \frac{1}{2}LI_{\text{pk}}^2$, $B_{\text{pk}} &lt; B_{\text{sat}}(T_{\max})$, dan margin $20\%$</li>
    <li>Audit kopling &amp; bocor: cek $k$, $L_{\ell}$, dan daya disipasi klem/snubber</li>
    <li>Audit rugi &amp; termal: cek $P_{\text{cu,dc}}$, $P_{\text{cu,ac}}$ (kulit+kedekatan+fringing), $P_c$ (dari Buku 14), dan $\Delta T$ pada $T_{\text{amb,max}}$</li>
    <li>Audit isolasi &amp; keselamatan: cek isolasi galvanik vs autotransformator, creepage/clearance, dan proteksi inrush/kickback</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Status lolos/revisi pada tiap kategori audit (magnetik, elektrik, termal, keselamatan).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Periksa satu per satu parameter batas kritis. Jika salah satu syarat gagal (misal $T_{\text{core}} &gt; 110\,^\circ\mathrm{C}$ atau $B_{\text{pk}} &gt; 0{,}85\,B_{\text{sat}}(100\,^\circ\mathrm{C})$), tandai sebagai revisi wajib.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Audit menemukan induktor buck memiliki $B_{\text{pk}} = 0{,}36\,\mathrm{T}$ pada ferit $B_{\text{sat}}(100\,^\circ\mathrm{C}) = 0{,}39\,\mathrm{T}$ (margin hanya $7{,}7\%$). Audit menandai revisi: naikkan $l_g$ atau $N$ agar margin mencapai $\ge 20\%$. Latihan: Mengapa audit isolasi wajib memeriksa celah fisik <em>creepage</em> di permukaan bobin? Jawaban: Untuk mencegah tembus tegangan permukaan akibat debu dan kelembapan.</p>
  <h4>Batas Cakupan</h4>
  <p>Daftar periksa fisika ini tidak menggantikan uji sertifikasi standar keselamatan industri (UL/IEC).</p>
  <h4>Keterkaitan</h4>
  <p>Menyintesiskan seluruh isi Bab 1–17 ke dalam protokol verifikasi ringkas. Sumber: McLyman (2011); Erickson &amp; Maksimović (2020).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyetujui prototipe hanya berdasarkan simulasi tanpa menguji kenaikan suhu tunak kondisi tertutup.</p>
  </details>
  <details>
  <summary><h3>D. Glosarium Parameter dan Rumus Kunci Buku 16</h3></summary>
  <p><strong>Catatan:</strong> Mengompilasi simbol, satuan SI, dan persamaan inti yang dipakai sepanjang buku sebagai referensi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mencari dan mengonfirmasi satuan SI serta domain berlaku rumus utama penyimpanan energi induktor dan transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Energi &amp; ko-energi: $W_m = \frac{1}{2}LI^2$, $w_m = \int H\,dB$, $W_m + W_m' = \lambda i$</li>
    <li>Rangkaian magnetik &amp; celah: $\mathcal{R} = l/(\mu A)$, $\mu_e = \mu_r/(1 + \mu_r l_g/l_e)$, $F = 1 + \frac{l_g}{\sqrt{A_c}}\ln(2G/l_g)$</li>
    <li>Kopling &amp; transformator: $M = k\sqrt{L_1 L_2}$, $Z_1' = a^2 Z_2$, $V_{\text{rms}} = 4{,}44 f N A_e B_{\text{pk}}$</li>
    <li>Rugi belitan &amp; sizing: $\delta = \sqrt{\rho/(\pi f\mu_0)}$, $F_R \approx 1 + \frac{5m^2-1}{45}\Delta^4$, $A_p = \frac{L I_{\text{pk}} I_{\text{rms}}}{K_u J B_{\max}}$</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh notasi memakai satuan SI dasar ($\mathrm{m, kg, s, A, V, W, J, T, Wb, H, \Omega}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan tabel glosarium sebagai pemeriksaan akhir konsistensi dimensi sebelum menjalankan perhitungan numerik apa pun.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Periksa dimensi $A_p = \frac{L I_{\text{pk}} I_{\text{rms}}}{K_u J B_{\max}}$: $\frac{(\mathrm{Wb/A})(\mathrm{A})(\mathrm{A})}{(\mathrm{A/m^2})(\mathrm{T})} = \frac{\mathrm{T\cdot m^2 \cdot A}}{\mathrm{A\cdot T/m^2}} = \mathrm{m^4}$ (terbukti konsisten!). Latihan: Buktikan dimensi $W_m = \frac{1}{2}\Phi^2\mathcal{R}$ adalah joule. Jawaban: $\mathrm{Wb^2 \cdot (A/Wb) = Wb\cdot A = V\cdot s\cdot A = J}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk singkat glosarium tidak menggantikan asumsi dan syarat batas masing-masing bab asal.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung pembaca saat menelaah kembali bab-bab sebelumnya maupun saat melanjutkan ke Buku 17. Sumber: Griffiths (2023); McLyman (2011); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin rumus cepat tanpa membaca syarat domain (misal memakai $F_R$ Taylor pada $\Delta \gg 1$).</p>
  </details>
  <details>
  <summary><h3>E. Jembatan Menuju Buku 17, Buku 46, dan Bidang 04 KELISTRIKAN</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke buku lanjutan yang tepat sesuai kebutuhan studi kasus bahan, analisis rangkaian AC, atau desain listrik penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan langkah belajar berikutnya setelah menuntaskan konsep penyimpanan energi induktor dan transformator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Ke Buku 17 (Studi Kasus Bahan Magnetik: Memilih Inti Transformator): optimasi multi-kriteria, katalog pabrikan, dan perbandingan komparatif penuh</li>
    <li>Ke Buku 46 (Elektromagnetisme): analisis fasor AC lanjutan, diagram impedansi, dan resonansi RLC</li>
    <li>Ke Bidang 04 KELISTRIKAN: perancangan transformator daya jaringan (pendinginan minyak, bushing, proteksi Buchholz, standar IEC 60076)</li>
    <li>Keterkaitan ke belakang dengan Buku 13, 14, dan 15</li>
  </ul>
  <h4>Definisi &amp; notasi</h4>
  <p>Tidak memperkenalkan notasi atau rumus baru.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pilih jalur lanjutan sesuai tujuan: (1) Studi kasus perbandingan inti nyata → Buku 17; (2) Teori rangkaian AC lanjutan → Buku 46; (3) Desain mekanik/jaringan transformator besar → Bidang 04.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh: Seorang mahasiswa yang sudah merancang ukuran $A_p$ induktor flyback di Buku 16 dan ingin membandingkan tiga seri ferit vendor beserta analisis biaya menyeluruh diarahkan ke Buku 17. Latihan: Ke mana seorang insinyur yang ingin menghitung kapasitas radiator minyak transformator 20 MVA harus merujuk? Jawaban: Bidang 04 KELISTRIKAN.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mengulas isi mendalam dari ketiga arah rujukan tersebut.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Buku 16 sekaligus menjaga keutuhan arsitektur kurikulum rumpun Elektromagnetisme dalam Bahan Dielektrik dan Magnetik. Sumber: Cullity &amp; Graham (2009); Hurley &amp; Wölfle (2013).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyelesaikan studi kasus desain transformator jaringan lengkap hanya dengan rumus ideal/menengah dari buku fisika dasar.</p>
  </details>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Seluruh rujukan berikut telah diverifikasi dari literatur ilmiah primer dan buku teks otoritatif yang relevan langsung dengan cakupan Buku 16.</p>
<ol>
  <li><strong>Cullity, B. D., &amp; Graham, C. D. (2009).</strong> Introduction to Magnetic Materials (ed. ke-2). <em>John Wiley &amp; Sons.</em> ISBN 978-0-471-47741-9.</li>
  <li><strong>Dowell, P. L. (1966).</strong> Effects of eddy currents in transformer windings. <em>Proceedings of the Institution of Electrical Engineers</em> 113(8), 1387–1394. doi:10.1049/piee.1966.0236.</li>
  <li><strong>Erickson, R. W., &amp; Maksimović, D. (2020).</strong> Fundamentals of Power Electronics (ed. ke-3). <em>Springer Nature.</em> ISBN 978-3-030-43879-1.</li>
  <li><strong>Griffiths, D. J. (2023).</strong> Introduction to Electrodynamics (ed. ke-5). <em>Cambridge University Press.</em> ISBN 978-1-009-39775-9.</li>
  <li><strong>Hurley, W. G., &amp; Wölfle, W. H. (2013).</strong> Transformers and Inductors for Power Electronics: Theory, Design and Applications. <em>John Wiley &amp; Sons.</em> ISBN 978-1-119-95057-8.</li>
  <li><strong>Kazimierczuk, M. K. (2014).</strong> High-Frequency Magnetic Components (ed. ke-2). <em>John Wiley &amp; Sons.</em> ISBN 978-1-118-71778-3.</li>
  <li><strong>McLyman, C. W. T. (2011).</strong> Transformer and Inductor Design Handbook (ed. ke-4). <em>CRC Press.</em> ISBN 978-1-4398-3687-3.</li>
  <li><strong>Snelling, E. C. (1988).</strong> Soft Ferrites: Properties and Applications (ed. ke-2). <em>Butterworths.</em> ISBN 978-0-408-02760-1.</li>
  <li><strong>Sullivan, C. R. (1999).</strong> Optimal choice for number of strands in a litz-wire transformer winding. <em>IEEE Transactions on Power Electronics</em> 14(2), 283–291. doi:10.1109/63.750181.</li>
  <li><strong>Van den Bossche, A., &amp; Valchev, V. (2005).</strong> Inductors and Transformers for Power Electronics. <em>CRC Press.</em> ISBN 1-57444-679-7.</li>
</ol>
</details>

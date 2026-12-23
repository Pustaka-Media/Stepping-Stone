<h1>Kendali Digital: Dari Sinyal Kontinu ke Diskrit</h1>

<p><strong>Identitas Buku:</strong> Blueprint Buku 77 · Bidang 02 (Teknik Mesin) · Cabang 02 (Kontrol Mekatronika dan Robotika) · Rumpun Teori Sistem Kendali.</p>
<p><strong>Sasaran Pembaca:</strong> Mahasiswa tingkat akhir teknik mesin, mekatronika, atau otomasi industri serta praktisi rekayasa yang telah menguasai pemodelan Laplace, respons domain waktu, analisis frekuensi, dan PID kontinu (Buku 69–76).</p>
<p><strong>Tujuan Buku:</strong> Memberikan peta utuh dan terukur untuk mengubah sistem kendali kontinu menjadi pengendali waktu-diskrit yang stabil, bebas <em>aliasing</em>, tahan terhadap tunda dan kejenuhan aktuator, serta siap diterapkan secara konseptual pada mikrokontroler maupun PLC.</p>
<p><strong>Batas Cakupan:</strong> Buku ini mencakup pencuplikan dan <em>aliasing</em> (teorema Nyquist–Shannon), penahan orde nol (ZOH) dan pemodelan diskrit, transformasi-Z dan sifat dasarnya, kestabilan lingkaran satuan (kriteria Jury dan transformasi bilinear), pemetaan bidang-<em>s</em> ke bidang-<em>z</em> serta metode emulasi, PID diskrit posisional dan kecepatan beserta filter derivatif dan <em>anti-windup</em>, tunda waktu dan <em>Smith Predictor</em>, pemilihan periode sampling <em>T<sub>s</sub></em>, desain langsung dan <em>root locus</em> di bidang-<em>z</em>, efek kuantisasi dan panjang kata (mengacu pada IEEE Std 754-2019), serta antarmuka konseptual mikrokontroler/PLC. Buku ini <strong>tidak</strong> membahas pemrograman <em>firmware</em>/RTOS dan register periferal (rumpun Sistem Tertanam dan Mikrokontroler), pemrosesan sinyal digital (DSP) atau FFT penuh (Bidang 01 &amp; 04), maupun pemrograman <em>ladder logic</em> dan SCADA (rumpun PLC, SCADA, dan Otomasi Pabrik).</p>
<p><strong>Daftar Pustaka Utama (Terverifikasi):</strong></p>
<ol>
<li>Franklin, G. F., Powell, J. D., &amp; Workman, M. (1998; eEdition-2 2022). <em>Digital Control of Dynamic Systems</em> (ed. ke-3). Addison-Wesley / Ellis-Kagle Press. ISBN 978-0-201-82054-6 (cetak) / 978-0-9791226-3-7 (eEdition-2). <a href="https://www.textbookrush.com/browse/books/9780201820546">https://www.textbookrush.com/browse/books/9780201820546</a></li>
<li>Ogata, K. (1995). <em>Discrete-Time Control Systems</em> (ed. ke-2). Pearson Education. ISBN 978-0-13-034281-2. <a href="https://www.pearson.com/en-us/subject-catalog/p/discrete-time-control-systems/P200000003545/9780130342812">https://www.pearson.com/en-us/subject-catalog/p/discrete-time-control-systems/P200000003545/9780130342812</a></li>
<li>Åström, K. J., &amp; Wittenmark, B. (1997; cetak ulang 2011). <em>Computer-Controlled Systems: Theory and Design</em> (ed. ke-3). Prentice-Hall / Dover Publications. ISBN 978-0-486-48613-0. <a href="https://find.shef.ac.uk/discovery/fulldisplay?vid=44SFD_INST%3ASP&amp;tab=Everything&amp;docid=alma9982616905601441">https://find.shef.ac.uk/discovery/fulldisplay?vid=44SFD_INST%3ASP&amp;tab=Everything&amp;docid=alma9982616905601441</a></li>
<li>Fadali, M. S., &amp; Visioli, A. (2020). <em>Digital Control Engineering: Analysis and Design</em> (ed. ke-3). Academic Press. ISBN 978-0-12-814433-6. <a href="https://shop.elsevier.com/books/digital-control-engineering/fadali/978-0-12-814433-6">https://shop.elsevier.com/books/digital-control-engineering/fadali/978-0-12-814433-6</a></li>
<li>Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2020). <em>Feedback Control of Dynamic Systems</em> (ed. ke-8). Pearson. ISBN 978-1-292-27452-2. <a href="https://www.pearson.com/en-us/pearsonplus/p/9780137516834">https://www.pearson.com/en-us/pearsonplus/p/9780137516834</a></li>
<li>Åström, K. J., &amp; Hägglund, T. (2006). <em>Advanced PID Control</em>. ISA (The Instrumentation, Systems and Automation Society). ISBN 978-1-55617-942-6. <a href="https://portal.research.lu.se/en/publications/advanced-pid-control/">https://portal.research.lu.se/en/publications/advanced-pid-control/</a></li>
<li>Nise, N. S. (2019). <em>Control Systems Engineering</em> (ed. ke-8). John Wiley &amp; Sons. ISBN 978-1-119-47422-7. <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/control-systems-engineering-8th-edition-p-9781119474227">https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/control-systems-engineering-8th-edition-p-9781119474227</a></li>
<li>IEEE Std 754-2019. (2019). <em>IEEE Standard for Floating-Point Arithmetic</em>. Institute of Electrical and Electronics Engineers. <a href="https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/">https://grouper.ieee.org/groups/msc/ANSI_IEEE-Std-754-2019/background/</a></li>
</ol>
<hr />
<h2>Daftar Bab Buku 77</h2>


<details>
<summary><h2>Bab 1: Orientasi Kendali Digital dan Arsitektur Loop Tersampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan peran sistem kendali digital dalam menjembatani plant fisik kontinu dan algoritma diskrit pada komputer kendali, sekaligus mengunci batas cakupan terhadap buku tetangga.</p>
  <details>
  <summary><h3>A. Perbandingan Loop Kendali Kontinu dan Loop Digital</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur sinyal, blok fungsional, dan keunggulan fleksibilitas algoritma pada loop kendali digital dibandingkan analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan jalur sinyal kontinu dan waktu-diskrit pada loop tertutup serta mengidentifikasi kondisi ketika kendali digital lebih menguntungkan dibanding rangkaian analog.</p>
  <h4>Poin bahasan</h4>
  <p>Alur sinyal kontinu pada sensor dan aktuator; blok pencuplik (sampler) dan penahan (holder); kemampuan modifikasi parameter lewat perangkat lunak; implikasi latensi dan resolusi terbatas.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal waktu-kontinu $x(t)$ terdefinisi untuk setiap $t \in \mathbb{R}$; sinyal waktu-diskrit $x[k] = x(kT_s)$ hanya terdefinisi pada indeks bulat $k \in \mathbb{Z}$ dengan periode sampling $T_s$ (s) dan frekuensi sampling $f_s = 1/T_s$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemetaan loop digital: (1) identifikasi variabel proses fisik kontinu $y(t)$ dan referensi $r(t)$; (2) tentukan lokasi ADC sebagai pencuplik dan kuantizer; (3) nyatakan algoritma kendali $D(z)$ dalam waktu-diskrit; (4) tentukan DAC dan ZOH sebagai rekonstruktor sinyal kontinu $u(t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk oven pemanas dengan konstanta waktu $\tau = 20\text{ s}$, pengendali analog memakai penguat operasional dan jaringan RC tetap, sedangkan pengendali digital membaca sensor suhu tiap $T_s = 1\text{ s}$ ($f_s = 1\text{ Hz}$) dan menghitung daya pemanas secara rekursif. Latihan: sebutkan dua keuntungan operasional dan dua risiko baru yang muncul saat PID analog diganti PID digital pada tungku tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian penguat operasional terperinci maupun arsitektur perangkat keras mikrokontroler yang dikaji pada rumpun Sistem Tertanam dan Mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan konsep umpan balik dasar dari Buku 69 dan menjadi landasan bagi seluruh bab Buku 77; merujuk Franklin, Powell, & Workman (1998) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap pengendali digital selalu menghasilkan respons lebih cepat daripada analog tanpa memperhitungkan periode sampling $T_s$ dan tunda komputasi.</p>
  </details>
  <details>
  <summary><h3>B. Blok Fungsional ADC, Prosesor Kendali, dan DAC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan konversi sinyal dari besaran fisik analog menuju data biner dan kembali menjadi sinyal aktuasi analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun diagram blok fungsional loop kendali digital lengkap beserta satuan sinyal pada setiap antarmuka.</p>
  <h4>Poin bahasan</h4>
  <p>Transduser dan pengkondisi sinyal; filter anti-aliasing analog; ADC (pencuplikan dan kuantisasi); unit komputasi diskrit; DAC dengan penahan orde nol (ZOH); aktuator fisik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>ADC mengubah tegangan masukan analog $v_a(t)$ (V) menjadi kata biner $n$-bit $y[k]$; DAC mengubah nilai diskrit $u[k]$ menjadi tegangan tangga $u_a(t)$ (V); waktu konversi $t_{\text{conv}}$ (s) dan waktu komputasi $t_c$ (s) wajib memenuhi $t_{\text{conv}} + t_c < T_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur anggaran waktu satu siklus: hitung $t_{\text{total}} = t_{\text{ADC}} + t_c + t_{\text{DAC}}$, lalu pastikan margin waktu tersisa $t_{\text{margin}} = T_s - t_{\text{total}} > 0$ (lazimnya minimal $20\%$ dari $T_s$ untuk menampung beban interupsi tambahan).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah loop servo berperiode $T_s = 1,0\text{ ms}$ memakai ADC dengan $t_{\text{ADC}} = 15\,\mu\text{s}$, komputasi $t_c = 180\,\mu\text{s}$, dan DAC $t_{\text{DAC}} = 5\,\mu\text{s}$. Total waktu eksekusi $t_{\text{total}} = 200\,\mu\text{s}$, sehingga margin waktu $t_{\text{margin}} = 800\,\mu\text{s}$ ($80\%$ dari $T_s$). Latihan: hitung margin waktu bila komputasi bertambah menjadi $850\,\mu\text{s}$ dan simpulkan apakah batas aman $20\%$ terpenuhi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi register ADC/DAC, protokol SPI/I2C, atau pemrograman driver perangkat keras yang berada pada rumpun Sistem Tertanam dan Mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan Bab 2 (filter anti-aliasing), Bab 3 (ZOH), Bab 16 (kuantisasi), dan Bab 17 (urutan sample-compute-output); merujuk Ogata (1995) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan keberadaan filter anti-aliasing sebelum ADC atau lupa menghitung waktu konversi dan komputasi dalam anggaran periode $T_s$.</p>
  </details>
  <details>
  <summary><h3>C. Klasifikasi Sinyal dalam Sistem Data Tersampel</h3></summary>
  <p><strong>Catatan:</strong> Memilah empat kelas sinyal berdasarkan kekontinuan domain waktu dan amplitudo agar analisis tidak mencampuradukkan istilah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengklasifikasikan sinyal analog, tersampel, terkuantisasi, dan digital secara tepat berdasarkan sumbu waktu dan amplitudo.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal kontinu-waktu kontinu-amplitudo (analog); diskrit-waktu kontinu-amplitudo (sampled-data); kontinu-waktu diskrit-amplitudo; diskrit-waktu diskrit-amplitudo (digital murni).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal digital memiliki dua diskretisasi sekaligus: waktu terindeks $kT_s$ dan amplitudo terbatas pada tingkat kuantisasi kelipatan $\Delta = V_{\text{FS}}/2^b$ dengan $b$ adalah jumlah bit resolusi ADC/DAC.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah klasifikasi: (1) periksa apakah variabel bebas $t$ kontinu atau diskrit ($k$); (2) periksa apakah nilai fungsi dapat mengambil bilangan riil kontinu atau hanya himpunan tingkat berhingga; (3) tentukan alat analisis (Laplace untuk analog, transformasi-Z untuk waktu-diskrit linier).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keluaran sakelar termo-mekanis (on/off) kontinu dalam waktu namun bernilai diskrit $\{0, 1\}$. Keluaran pencuplik ideal dengan $T_s = 0{',01'}\text{ s}$ tanpa kuantisasi bernilai kontinu namun diskrit dalam waktu. Latihan: klasifikasikan sinyal encoder kuadratur yang dibaca tiap $5\text{ ms}$ dan jelaskan sumber diskretisasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan analisis derau kuantisasi stokastik ditunda hingga Bab 16; pemrosesan sinyal audio atau citra tidak termasuk cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemilihan model transformasi-Z pada Bab 5–7 sebelum efek kuantisasi ditambahkan pada Bab 16; merujuk Fadali & Visioli (2020) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan sinyal waktu-diskrit dengan sinyal digital sehingga lupa bahwa efek kuantisasi merupakan sumber nonlinieritas tersendiri.</p>
  </details>
  <details>
  <summary><h3>D. Peta Posisi Buku 77 dan Batas terhadap Buku Tetangga</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas antara materi kendali digital di buku ini dengan teori kendali kontinu, modern, PLC, serta mikrokontroler.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan prasyarat dari Buku 69–76 dan mengetahui materi lanjutan yang dialihkan ke Buku 78–80 maupun rumpun lain.</p>
  <h4>Poin bahasan</h4>
  <p>Prasyarat domain kontinu (fungsi alih, respons waktu, kestabilan, Bode, PID); posisi Buku 77 pada transisi s → z dan implementasi konseptual; pengecualian tegas terhadap DSP penuh, RTOS, dan ladder logic PLC.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem waktu-diskrit linier tak-ubah waktu (DLTI) menjadi objek utama buku ini; istilah lintas bidang seperti RTOS (real-time operating system) dan FFT hanya disebut sebatas konteks batas cakupan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur orientasi pembaca: (1) pastikan penguasaan fungsi alih $G(s)$ (Buku 70) dan kestabilan dasar (Buku 72); (2) ikuti alur Bab 2→10 untuk fondasi teori; (3) gunakan Bab 11→19 untuk perancangan PID diskrit, pemilihan $T_s$, kuantisasi, dan studi kasus.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika seorang pembaca ingin merancang jaringan komunikasi Modbus TCP atau memprogram timer STM32 dalam bahasa C, materi tersebut tidak dibahas di Buku 77 melainkan pada rumpun PLC/SCADA dan Sistem Tertanam. Latihan: petakan tiga masalah nyata (penentuan $T_s$ servo, konfigurasi DMA ADC, dan desain filter audio FIR) ke buku atau rumpun yang tepat.</p>
  <h4>Batas Cakupan</h4>
  <p>Buku ini tidak membahas kendali LQR/MPC diskrit lanjutan (dialihkan ke Buku 78 dan Buku 80) serta tidak mengulang derivasi Laplace kontinu (Buku 70).</p>
  <h4>Keterkaitan</h4>
  <p>Menjaga bebas tumpang tindih dengan Buku 69–76, Buku 78–80, rumpun Sistem Tertanam, rumpun PLC/SCADA, serta Bidang 01 dan 04; merujuk pemetaan cakupan dalam Franklin, Powell, & Workman (1998) Bab 1 dan Nise (2019) Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencari contoh kode firmware spesifik vendor atau diagram tangga PLC di dalam buku teori kendali digital.</p>
  </details>
  <details>
  <summary><h3>E. Alur Kerja Perancangan Kendali Digital End-to-End</h3></summary>
  <p><strong>Catatan:</strong> Memberikan peta jalan lima tahap dari spesifikasi kinerja fisik hingga pengujian loop tertutup diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merinci urutan tahap desain sistem kendali digital beserta kriteria verifikasi pada tiap tahap.</p>
  <h4>Poin bahasan</h4>
  <p>Pemodelan plant kontinu dan tunda; pemilihan periode sampling awal; perancangan pengendali (emulasi s → z atau desain langsung di bidang-z); verifikasi kestabilan dan margin; uji kuantisasi serta commissioning.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Desain secara emulasi merancang $C(s)$ di bidang-$s$ lalu mendiskretkannya menjadi $D(z)$; desain langsung merancang $D(z)$ langsung di bidang-$z$ setelah plant didiskretkan dengan ZOH menjadi $G(z)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur lima tahap: (1) turunkan $G(s)$ beserta tunda fisik $\theta$; (2) pilih $T_s$ awal dari bandwidth atau waktu naik; (3) hitung $G(z)$ dengan ZOH atau rancang $C(s)$ lalu petakan ke $D(z)$; (4) uji kutub loop tertutup $|z_i| < 1$ dan margin fasa; (5) evaluasi kuantisasi dan beban komputasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem posisi motor DC dengan waktu naik target $t_r = 0{',2'}\text{ s}$, pemilihan awal $T_s \approx t_r / 20 = 0{',01'}\text{ s}$ ($f_s = 100\text{ Hz}$) memberikan titik awal yang aman untuk simulasi sebelum verifikasi efek tunda ZOH. Latihan: urutkan kembali tahapan desain bila terjadi osilasi tak terduga saat pengujian perangkat keras dan sebutkan parameter pertama yang harus diaudit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tahapan ini bersifat kerangka metodologis tingkat buku; derivasi matematis tiap tahap diuraikan pada Bab 2 sampai Bab 18.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi kerangka pemersatu menuju Bab 18 (studi kasus terpadu) dan Bab 19 (commissioning); merujuk Åström & Wittenmark (1997) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mendiskretkan PID analog ke kode tanpa menetapkan target waktu naik, memeriksa margin fasa terhadap tunda ZOH, atau menguji saturasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pencuplikan Sinyal, Spektrum, dan Aliasing</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan model pencuplikan ideal, replikasi spektrum frekuensi, teorema Nyquist–Shannon, mekanisme aliasing, serta desain dasar filter anti-aliasing analog.</p>
  <details>
  <summary><h3>A. Model Pencuplikan Impuls Ideal dalam Domain Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan representasi matematis pencuplikan sebagai perkalian sinyal kontinu dengan deret impuls Dirac periodik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan model pencuplik impuls ideal $x^*(t)$ dan menghubungkan cuplikan $x(kT_s)$ dengan deret impuls berbobot.</p>
  <h4>Poin bahasan</h4>
  <p>Deret impuls Dirac (comb function); perkalian sinyal $x(t)$ dengan $\delta_{T_s}(t)$; makna fisik bobot impuls; perbedaan model ideal dan pencuplikan lebar-pulsa nyata.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sinyal tercacah ideal $x^*(t) = x(t)\sum_{k=0}^{\infty}\delta(t-kT_s) = \sum_{k=0}^{\infty}x(kT_s)\delta(t-kT_s)$, dengan $T_s$ periode sampling (s), $\omega_s = 2\pi/T_s$ (rad/s), dan $f_s = 1/T_s$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) pastikan sinyal $x(t)$ kontinu pada setiap titik $t=kT_s$; (2) kalikan dengan deret impuls periodik $T_s$; (3) ambil transformasi Laplace satu sisi $X^*(s) = \sum_{k=0}^{\infty}x(kT_s)e^{-kT_s s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sinyal sinus $x(t) = 2\sin(2\pi \cdot 5 t)$ yang dicuplik pada $f_s = 50\text{ Hz}$ ($T_s = 0{',02'}\text{ s}$), empat cuplikan pertama ($k=0,1,2,3$) adalah $x[0]=0$, $x[1]=2\sin(0{',2'}\pi) \approx 1{',176'}$, $x[2]=2\sin(0{',4'}\pi) \approx 1{',902'}$, dan $x[3]=2\sin(0{',6'}\pi) \approx 1{',902'}$. Latihan: hitung $x[4]$ dan $x[5]$ serta tentukan jumlah cuplikan per satu periode penuh sinus.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas rangkaian sakelar sampel-dan-tahan (track-and-hold) tingkat transistor yang menjadi ranah elektronika analog.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat analisis spektrum (Bab 2B) dan penghubung ke transformasi-Z (Bab 5); merujuk Franklin, Powell, & Workman (1998) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan bobot impuls $x(kT_s)$ sebagai amplitudo tegangan tak berhingga; secara fisis tegangan tetap berhingga dan baru ditahan oleh ZOH.</p>
  </details>
  <details>
  <summary><h3>B. Replikasi Spektrum Periodik Sinyal Tersampel</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana pencuplikan di domain waktu menimbulkan pengulangan spektrum setiap kelipatan frekuensi sampling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambarkan lokasi replika spektrum $X^*(j\omega)$ dan mengidentifikasi kondisi tumpang tindih spektrum secara grafis.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus jumlah Poisson untuk spektrum tersampel; faktor skala $1/T_s$; pita dasar (baseband) $(-f_s/2, +f_s/2)$; efek jarak antar-replika saat $f_s$ diperbesar atau diperkecil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi Nyquist $f_N = f_s/2$ (Hz) atau $\omega_N = \omega_s/2$ (rad/s) adalah batas atas pita dasar tempat spektrum asli harus terkandung tanpa terpotong.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hubungan $X^*(j\omega) = \frac{1}{T_s}\sum_{n=-\infty}^{\infty}X(j(\omega - n\omega_s))$. Prosedur analisis: (1) gambar spektrum kontinu $X(j\omega)$ dengan batas $f_{\text{maks}}$; (2) geser salinan spektrum ke pusat $\pm f_s, \pm 2f_s, \ldots$; (3) periksa apakah $f_{\text{maks}} < f_s - f_{\text{maks}}$ atau $f_s > 2f_{\text{maks}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal getaran mesin memiliki pita frekuensi $0$–$40\text{ Hz}$. Jika dicuplik pada $f_s = 120\text{ Hz}$, replika pertama berpusat di $120\text{ Hz}$ dan membentang dari $80\text{ Hz}$ hingga $160\text{ Hz}$, meninggalkan celah aman $40\text{ Hz}$ antara $40\text{ Hz}$ dan $80\text{ Hz}$. Latihan: tentukan batas bawah dan atas replika pertama bila $f_s$ diturunkan menjadi $60\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi kendali; penurunan lengkap integral Fourier dan teorema konvolusi mendalam berada di Bidang 01 dan 04.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 2A dan menjadi bukti intuitif bagi teorema Nyquist–Shannon pada Bab 2C; merujuk Åström & Wittenmark (1997) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor skala $1/T_s$ atau salah menempatkan replika pertama di $f_s/2$ alih-alih di $f_s$.</p>
  </details>
  <details>
  <summary><h3>C. Teorema Pencuplikan Nyquist–Shannon</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat batas minimum laju pencuplikan agar sinyal terbatas-pita dapat direkonstruksi sempurna secara teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan syarat Nyquist untuk menetapkan frekuensi sampling minimum pada sinyal sensor mekanis.</p>
  <h4>Poin bahasan</h4>
  <p>Syarat terbatas-pita (band-limited); perbedaan batas teoretis $f_s > 2f_{\text{maks}}$ dan aturan praktis kendali $f_s \ge 10f_b$ hingga $30f_b$; kasus khusus tepat di $f_s = 2f_{\text{maks}}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju Nyquist $f_{\text{Nyq}} = 2f_{\text{maks}}$ (Hz) menyatakan batas teoretis rekonstruksi; pada sistem kendali, bandwidth loop tertutup $f_b$ (Hz) menjadi acuan praktis.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan frekuensi komponen tertinggi yang bermakna $f_{\text{maks}}$ (termasuk harmonik gangguan penting); (2) hitung batas bawah mutlak $f_s > 2f_{\text{maks}}$; (3) pada kasus tepat $f_s = 2f_{\text{maks}}$, perhatikan risiko cuplikan nol jika fasa awal $0$ rad pada $\sin(\omega t)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal sinus $f = 50\text{ Hz}$ dicuplik tepat pada $f_s = 100\text{ Hz}$ dengan fasa nol, seluruh cuplikan bernilai $\sin(k\pi) = 0$ sehingga sinyal tampak hilang. Untuk sinyal getaran maksimum $120\text{ Hz}$, syarat Nyquist ketat menuntut $f_s > 240\text{ Hz}$ (mis. dipilih $f_s = 1000\text{ Hz}$ untuk desain kendali). Latihan: tentukan laju Nyquist dan rentang $f_s$ praktis untuk loop suhu dengan bandwidth $0{',05'}\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rekonstruksi sinc ideal bersifat non-kausal sehingga hanya menjadi acuan teoretis; sistem nyata memakai ZOH (Bab 3).</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani Bab 2B dengan pemilihan $T_s$ praktis pada Bab 14; merujuk Franklin, Powell, & Workman (1998) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap $f_s = 2f_{\text{maks}}$ sudah cukup untuk kendali waktu-nyata padahal rasio tersebut hanya batas rekonstruksi ideal dan menghasilkan kontrol sangat kasar.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Aliasing dan Frekuensi Lipat (Folding Frequency)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi semu akibat pencuplikan komponen di atas frekuensi Nyquist.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung frekuensi alias $f_a$ dari komponen sinyal atau derau berfrekuensi tinggi yang masuk ke ADC.</p>
  <h4>Poin bahasan</h4>
  <p>Fenomena pelipatan spektrum di sekitar $f_s/2$; rumus frekuensi alias; bahaya derau jala listrik $50\text{ Hz}/60\text{ Hz}$ atau derau PWM yang terlipat ke pita rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Frekuensi lipat (folding frequency) adalah $f_N = f_s/2$ (Hz); frekuensi alias $f_a \in [0, f_s/2]$ (Hz) adalah frekuensi tampak setelah pencuplikan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Rumus pelipatan: untuk sinyal berfrekuensi $f$, cari bilangan bulat $m \ge 0$ terdekat sehingga $f_a = |f - m f_s| \le f_s/2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor akselerometer dicuplik pada $f_s = 100\text{ Hz}$ ($f_N = 50\text{ Hz}$). Gangguan getaran bantalan di $f = 75\text{ Hz}$ terlipat menjadi $f_a = |75 - 1\cdot 100| = 25\text{ Hz}$, sedangkan gangguan $f = 120\text{ Hz}$ tampak sebagai $f_a = |120 - 1\cdot 100| = 20\text{ Hz}$. Latihan: hitung frekuensi alias bagi gangguan $185\text{ Hz}$ dan $240\text{ Hz}$ pada $f_s = 100\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan penghapusan aliasing lewat filter digital tidak mungkin dilakukan setelah pencuplikan selesai karena informasi asli telah tercampur.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari kebutuhan filter anti-aliasing analog pada Bab 2E dan diagnosa osilasi semu pada Bab 19; merujuk Ogata (1995) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyaring sinyal alias dengan perangkat lunak rata-rata bergerak setelah ADC tanpa memasang filter analog di depan ADC.</p>
  </details>
  <details>
  <summary><h3>E. Desain Dasar Filter Anti-Aliasing Analog</h3></summary>
  <p><strong>Catatan:</strong> Menentukan frekuensi potong dan orde filter lolos-rendah analog untuk meredam komponen di atas frekuensi Nyquist sebelum pencuplikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih frekuensi potong $f_c$ dan mengevaluasi redaman filter anti-aliasing RC orde-1 atau Butterworth orde-2 terhadap tunda fasa yang ditimbulkan.</p>
  <h4>Poin bahasan</h4>
  <p>Peletakan wajib di depan ADC; spesifikasi redaman pada $f_N = f_s/2$; tunda fasa tambahan pada pita kendali $\omega_b$; pertukaran antara orde filter dan stabilitas loop.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter lolos-rendah orde-1 memiliki fungsi alih $H_{aa}(s) = \frac{1}{\tau_f s + 1}$ dengan frekuensi potong $f_c = \frac{1}{2\pi\tau_f}$ (Hz); magnitudo $|H_{aa}(j\omega)| = 1/\sqrt{1+(f/f_c)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan target redaman $A$ (dB) pada $f \ge f_s/2$ (atau frekuensi derau dominan); (2) hitung $f_c$ orde-1 atau orde-2 Butterworth $|H(jf)| = 1/\sqrt{1+(f/f_c)^{2n}}$; (3) periksa lag fasa $\phi = -\arctan(f_b/f_c)$ pada bandwidth loop tertutup $f_b$ agar margin fasa tidak terkuras berlebihan (lazimnya $< 5^\circ$–$10^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $f_s = 200\text{ Hz}$ ($f_N = 100\text{ Hz}$) dan filter orde-1 berfrekuensi potong $f_c = 15\text{ Hz}$, redaman di $f_N$ adalah $20\log_{10}(1/\sqrt{1+(100/15)^2}) \approx -16,6\text{ dB}$, dan pada $f_c$ nilai $\tau_f = 1/(2\pi \cdot 15) \approx 10,61\text{ ms}$. Pada bandwidth loop $f_b = 2\text{ Hz}$, lag fasa adalah $-\arctan(2/15) \approx -7,6^\circ$. Latihan: hitung redaman pada $f_N = 100\text{ Hz}$ bila diganti filter Butterworth orde-2 dengan $f_c = 15\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintesis topologi Sallen-Key tingkat lanjut atau desain filter aktif analog terperinci (ranah Bidang 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menutup analisis pencuplikan Bab 2 dan terhubung langsung ke perhitungan tunda fasa total bersama ZOH pada Bab 3 dan Bab 14; merujuk Franklin, Powell, & Workman (1998) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang $f_c$ tepat di $f_s/2$ pada filter orde-1 sehingga redaman di frekuensi Nyquist hanya $-3\text{ dB}$ (terlalu lemah mencegah aliasing).</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Rekonstruksi Sinyal dan Penahan Orde Nol (ZOH)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas proses konversi balik dari deret angka diskrit menjadi sinyal kontinu menggunakan ZOH, beserta efek pergeseran fasa dan riak antar-cuplikan.</p>
  <details>
  <summary><h3>A. Fungsi Alih Penahan Orde Nol (ZOH)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi alih Laplace dari rangkaian penahan yang menjaga nilai cuplikan tetap konstan selama satu periode $T_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menggunakan fungsi alih $G_{\text{ZOH}}(s)$ untuk memodelkan keluaran tangga DAC.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi penahan orde nol sebagai pulsa persegi berdurasi $T_s$; penurunan dari selisih dua fungsi tangga; interpretasi kausalitas pada sistem fisik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran ZOH memenuhi $u_a(t) = u(kT_s)$ untuk $kT_s \le t < (k+1)T_s$; fungsi alihnya adalah $G_{\text{ZOH}}(s) = \frac{1 - e^{-sT_s}}{s}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah derivasi: (1) respons impuls ZOH adalah $h(t) = 1(t) - 1(t - T_s)$; (2) ambil transformasi Laplace untuk memperoleh $G_{\text{ZOH}}(s) = \frac{1}{s} - \frac{e^{-sT_s}}{s} = \frac{1 - e^{-sT_s}}{s}$; (3) kalikan dengan plant $G_p(s)$ dalam pemodelan ekuivalen diskrit.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T_s = 0{',05'}\text{ s}$, jika urutan perintah DAC adalah $u[0]=1{',0'}\text{ V}$, $u[1]=2{',5'}\text{ V}$, dan $u[2]=2{',0'}\text{ V}$, maka $u_a(t)$ bernilai konstan $1{',0'}\text{ V}$ pada $[0; 0{',05'})$ s, $2{',5'}\text{ V}$ pada $[0{',05'}; 0{',10'})$ s, dan $2{',0'}\text{ V}$ pada $[0{',10'}; 0{',15'})$ s. Latihan: tuliskan ekspresi domain waktu $u_a(t)$ memakai kombinasi fungsi tangga satuan $1(t - kT_s)$.</p>
  <h4>Batas Cakupan</h4>
  <p>ZOH dimodelkan tanpa waktu naik (*slew rate*) maupun lonjakan transien (*glitch*) DAC analog.</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 2 dan menjadi komponen inti pemodelan diskrit pada Bab 7; merujuk Ogata (1995) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $G_{\text{ZOH}}(s)$ sebagai penguatan konstan $1$ tanpa menyertakan faktor tunda $(1 - e^{-sT_s})/s$ dalam pemodelan ekuivalen diskrit.</p>
  </details>
  <details>
  <summary><h3>B. Respons Frekuensi ZOH dan Tunda Fasa Efektif</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis magnitudo sinc dan pergeseran fasa linier ZOH untuk menilai pengaruhnya terhadap margin fasa loop tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung magnitudo dan lag fasa ZOH pada frekuensi crossover $\omega_c$ serta memperkirakan tunda ekuivalen $T_s/2$.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi $s = j\omega$ ke $G_{\text{ZOH}}(s)$; bentuk sinc; karakteristik nol transmisi di kelipatan $\omega_s$; pendekatan tunda murni $e^{-sT_s/2}$ pada frekuensi rendah.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Respons frekuensi ZOH: $G_{\text{ZOH}}(j\omega) = T_s\,\text{sinc}\!\left(\frac{\omega T_s}{2}\right)e^{-j\omega T_s/2}$ dengan $\text{sinc}(x) = \frac{\sin x}{x}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur hitung lag fasa: (1) hitung $\omega_c T_s$ dalam radian; (2) lag fasa ZOH murni adalah $\phi_{\text{ZOH}}(\omega_c) = -\frac{\omega_c T_s}{2}$ rad atau $-\frac{\omega_c T_s}{2}\cdot\frac{180^\circ}{\pi}$ derajat; (3) periksa apakah $|\phi_{\text{ZOH}}| \le 5^\circ$–$15^\circ$ sesuai anggaran margin fasa.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk loop dengan frekuensi crossover $\omega_c = 10\text{ rad/s}$ dan $T_s = 0{',02'}\text{ s}$, $\omega_c T_s = 0{',2'}\text{ rad}$, sehingga lag fasa ZOH adalah $-0{',1'}\text{ rad} = -5{',73'}^\circ$. Nilai magnitudo ternormalisasi $\sin(0{',1'})/0{',1'} \approx 0{',9983'}$. Latihan: hitung lag fasa ZOH dan rasio magnitudo bila $T_s$ diperbesar lima kali menjadi $0{',10'}\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pendekatan $e^{-sT_s/2}$ akurat untuk $\omega \ll \omega_s$ (lazimnya $\omega T_s < 0{',5'}\text{ rad}$); di dekat $\omega_s$, redaman magnitudo sinc wajib dihitung eksak.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar anggaran margin fasa pada Bab 13 dan aturan pemilihan $T_s$ pada Bab 14; merujuk Franklin, Powell, & Workman (1998) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tunda setengah periode $T_s/2$ saat menghitung margin fasa sistem kendali digital yang berasal dari emulasi desain analog.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan Singkat ZOH dan Penahan Orde Satu (FOH)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kualitas rekonstruksi dan kompleksitas kausal antara penahan konstan (ZOH) dan ekstrapolator linier (FOH).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ZOH menjadi standar industri pada hampir semua aplikasi kendali digital dibandingkan FOH.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi FOH kausal; karakteristik kemiringan linier antar-cuplikan; tambahan lag fasa akibat ekstrapolasi; perbandingan kompleksitas perangkat keras/lunak.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>FOH kausal membentuk segmen garis menggunakan selisih mundur: $u_a(t) = u[k] + \frac{u[k]-u[k-1]}{T_s}(t-kT_s)$ untuk $kT_s \le t < (k+1)T_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi komparatif: (1) bandingkan fungsi alih $G_{\text{FOH}}(s) = \frac{1+T_s s}{T_s s^2}(1-e^{-sT_s})^2$ terhadap $G_{\text{ZOH}}(s)$; (2) amati efek lonjakan saat terjadi perubahan tangga tajam (overshoot rekonstruksi pada FOH); (3) periksa lag fasa total di pita kendali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ketika sinyal perintah melonjak dari $0$ ke $1$ pada $k=1$, ZOH tetap di $1{',0'}$ sepanjang $[T_s, 2T_s)$, sedangkan FOH kausal merambat linier dari $1{',0'}$ menuju $2{',0'}$ sehingga memperbesar *overshoot* aktuator sebelum dikoreksi di $k=2$. Latihan: hitung nilai keluaran FOH pada $t = 1{',5'}T_s$ untuk urutan $u[0]=0$, $u[1]=1$, $u[2]=1$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya sebagai pembanding konseptual; seluruh pemodelan diskrit pada Bab 7–18 menggunakan ZOH.</p>
  <h4>Keterkaitan</h4>
  <p>Menegaskan pilihan ZOH pada Bab 3A sebelum analisis galat antar-cuplikan pada Bab 3D; merujuk Fadali & Visioli (2020) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap FOH selalu lebih halus dan lebih stabil tanpa menyadari risiko *overshoot* ekstrapolasi ketika sinyal perintah mengandung lompatan mendadak.</p>
  </details>
  <details>
  <summary><h3>D. Riak Antar-Cuplikan (Intersample Ripple)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi fenomena ketika keluaran fisik kontinu berosilasi di antara titik cuplikan meski nilai tersampel tampak tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali penyebab riak antar-cuplikan dan mengecek sinyal fisik di antara saat sampling agar tidak tertipu pembacaan diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi intersample ripple; perbedaan respons pada $t=kT_s$ vs kontinu $t \in (kT_s, (k+1)T_s)$; contoh kasus pengendali agresif (deadbeat) atau resonansi tersembunyi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran diskrit $y[k]$ hanya mengamati nilai plant pada $t=kT_s$; getaran tersembunyi (*hidden oscillation*) terjadi bila komponen osilasi bernilai nol tepat pada setiap kelipatan $T_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi: (1) periksa apakah pole plant berresonansi dekat $f_s/2$ atau kelipatan $f_s$; (2) evaluasi keluaran $y(t)$ pada grid waktu lebih rapat (mis. $T_s/10$) dalam simulasi; (3) periksa besarnya ayunan sinyal kontrol $u[k]$ akibat ZOH.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika komponen gangguan berbentuk $\sin(2\pi f_s t)$, nilai pada titik sampling selalu $\sin(2\pi k) = 0$ sehingga grafik diskrit terlihat rata $0$, sementara aktuator mengalami beban bolak-balik penuh. Latihan: berikan contoh frekuensi osilasi tak teramati jika $T_s = 0{',02'}\text{ s}$ dan jelaskan cara mendeteksinya di laboratorium.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis analitik *modified Z-transform* lengkap tidak diturunkan di subbab ini; pengantar singkatnya muncul di Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat pencuplikan (Bab 2) dengan validasi simulasi kontinu-diskrit pada Bab 18 dan pengujian Bab 19; merujuk Åström & Wittenmark (1997) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menilai mutu sistem kendali hanya dari plot titik-titik cuplikan $y[k]$ tanpa memeriksa respons kontinu $y(t)$ dan upaya aktuator $u_a(t)$.</p>
  </details>
  <details>
  <summary><h3>E. Anggaran Fasa Terpadu: Filter Anti-Aliasing dan ZOH</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan tunda fasa filter anti-aliasing dan ZOH untuk menilai batas stabilitas awal sebelum pengendali didesain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung total lag fasa antarmuka analog-digital pada frekuensi crossover target $\omega_c$.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan lag fasa filter + ZOH; batas praktis total lag antarmuka ($\le 15^\circ$); dampak penurunan $T_s$ terhadap pemulihan margin fasa.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total lag fasa antarmuka: $\phi_{\text{int}}(\omega_c) = \phi_{aa}(\omega_c) + \phi_{\text{ZOH}}(\omega_c)$ (derajat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan $\omega_c$ target (rad/s); (2) hitung $\phi_{aa}(\omega_c) = -\arctan(\omega_c/\omega_{aa})$ untuk filter orde-1; (3) hitung $\phi_{\text{ZOH}}(\omega_c) = -\frac{\omega_c T_s}{2}\cdot\frac{180^\circ}{\pi}$; (4) jumlahkan dan bandingkan terhadap cadangan margin fasa desain.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $\omega_c = 10\text{ rad/s}$, $T_s = 0{',02'}\text{ s}$, dan filter orde-1 berfrekuensi potong $f_{aa} = 15\text{ Hz}$ ($\omega_{aa} \approx 94{',25'}\text{ rad/s}$), didapat $\phi_{\text{ZOH}} \approx -5{',73'}^\circ$ dan $\phi_{aa} \approx -6{',06'}^\circ$, sehingga total lag antarmuka $\phi_{\text{int}} \approx -11{',79'}^\circ$. Latihan: hitung ulang total lag bila $T_s$ dipangkas menjadi $0{',01'}\text{ s}$ tanpa mengubah filter.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum menyertakan tunda komputasi perangkat lunak $z^{-1}$ yang akan dihitung tersendiri pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan antara Bab 2–3 dengan analisis margin kestabilan pada Bab 13 dan pemilihan $T_s$ pada Bab 14; merujuk Franklin, Powell, & Workman (1998) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung margin fasa sistem digital hanya dari fungsi alih analog lalu mengasumsikan antarmuka ADC–DAC tidak menyumbang lag fasa.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Persamaan Beda Linier dan Sinyal Waktu-Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membangun bahasa domain waktu diskrit melalui deret dasar dan persamaan beda linier koefisien konstan (LCCDE) yang menjadi bentuk implementasi nyata algoritma kendali.</p>
  <details>
  <summary><h3>A. Sinyal Waktu-Diskrit Dasar</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan impuls satuan, tangga satuan, landai satuan, dan deret eksponensial sebagai blok penyusun analisis waktu-diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan definisi matematis dan menghitung nilai sampel dari empat sinyal waktu-diskrit dasar.</p>
  <h4>Poin bahasan</h4>
  <p>Impuls satuan $\delta[k]$; tangga satuan $1[k]$; landai satuan $kT_s 1[k]$; deret eksponensial $a^k 1[k]$ (kasus $0<a<1$, $a>1$, dan $a<0$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Impuls satuan $\delta[k] = 1$ untuk $k=0$ dan $0$ untuk $k\ne 0$; tangga satuan $1[k] = 1$ untuk $k\ge 0$ dan $0$ untuk $k<0$; rasio peluruhan $a \in \mathbb{R}$ tanpa dimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) substitusi $k = 0,1,2,\ldots,5$; (2) amati perilaku magnitudo $|a^k|$: meluruh menuju $0$ bila $|a|<1$, konstan bila $a=1$, berosilasi berganti tanda bila $a<0$, dan tumbuh tanpa batas bila $|a|>1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x[k] = (0{',8'})^k 1[k]$, lima sampel pertama adalah $1{',000'}$, $0{',800'}$, $0{',640'}$, $0{',512'}$, dan $0{',410'}$. Untuk $y[k] = (-0{',8'})^k 1[k]$, tandanya bergantian positif-negatif dengan amplop peluruhan sama. Latihan: hitung $x[k]$ untuk $k=0..4$ jika $x[k] = (0{',5'})^{k-1}1[k-1]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sinyal stokastik derau putih Gaussian terperinci; hanya sinyal deterministik untuk analisis kendali dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi masukan uji dasar bagi LCCDE (Bab 4B) dan pasangan transformasi-Z (Bab 5); merujuk Ogata (1995) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengacaukan impuls satuan diskrit $\delta[k]$ (bernilai $1$) dengan impuls Dirac kontinu $\delta(t)$ (bernilai tak berhingga di $t=0$).</p>
  </details>
  <details>
  <summary><h3>B. Persamaan Beda Linier Koefisien Konstan (LCCDE)</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan model kausal input-output dalam bentuk persamaan rekursif yang langsung dijalankan di prosesor kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan LCCDE orde-$n$ dalam bentuk standar serta mengonversinya menjadi algoritma pembaruan setiap cuplikan.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk umum LCCDE kausal; koefisien $a_i$ (umpan balik keluaran) dan $b_j$ (bobot masukan); syarat kausalitas ($m \le n$); urutan memori status lampau.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk standar: $y[k] + a_1 y[k-1] + \cdots + a_n y[k-n] = b_0 u[k] + b_1 u[k-1] + \cdots + b_m u[k-m]$ dengan $u[k]$ masukan dan $y[k]$ keluaran saat cuplikan $k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur penyelesaian rekursif: (1) isolasi $y[k] = -\sum_{i=1}^n a_i y[k-i] + \sum_{j=0}^m b_j u[k-j]$; (2) tetapkan kondisi awal $y[-1],\ldots,y[-n]$ dan $u[-1],\ldots,u[-m]$; (3) hitung bertahap untuk $k=0,1,2,\ldots$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem orde-1 $y[k] = 0{',7'}y[k-1] + 0{',3'}u[k]$ dengan $y[-1]=0$ dan masukan tangga $u[k]=1[k]$ menghasilkan: $y[0]=0{',300'}$, $y[1]=0{',510'}$, $y[2]=0{',657'}$, $y[3]=0{',760'}$, dan nilai tunak $y(\infty) = 0{',3'}/(1-0{',7'}) = 1{',000'}$. Latihan: hitung $y[0..3]$ jika $u[k] = 2\cdot 1[k]$ dan $y[-1] = 0{',5'}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membahas LCCDE linier tak-ubah waktu; persamaan beda nonlinier atau adaptif berada di luar cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar bentuk implementasi filter dan PID diskrit pada Bab 11–12 serta diubah ke fungsi alih $G(z)$ di Bab 5; merujuk Fadali & Visioli (2020) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah memindahkan tanda koefisien $a_i$ saat memisahkan $y[k]$ ke ruas kiri atau lupa memperbarui variabel memori $y[k-1]$ setelah setiap iterasi.</p>
  </details>
  <details>
  <summary><h3>C. Respons Alami dan Respons Paksa Orde Satu dan Dua</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan respons total persamaan beda menjadi komponen homogen (transien akibat kondisi awal/kutub) dan partikular (akibat masukan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan persamaan karakteristik, akar homogen, dan respons total LCCDE orde-1 sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Solusi homogen $y_h[k] = C r^k$; solusi partikular $y_p[k]$ mengikuti bentuk masukan; penentuan konstanta $C$ dari kondisi awal $y[0]$; kestabilan akar $|r|<1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $y[k] + a_1 y[k-1] = b_0 u[k]$, persamaan karakteristiknya adalah $r + a_1 = 0$ sehingga akar homogen $r = -a_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari akar $r_i$ dari persamaan karakteristik; (2) susun $y_h[k] = \sum C_i r_i^k$; (3) tebak bentuk $y_p[k]$ sesuai jenis masukan ($u[k]$ konstan $\Rightarrow$ $y_p$ konstan); (4) jumlahkan $y[k]=y_h[k]+y_p[k]$ dan selesaikan $C_i$ menggunakan $y[0]$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $y[k] - 0{',7'}y[k-1] = 0{',3'}\cdot 1[k]$ dengan $y[-1]=0$: akar $r=0{',7'}$, sehingga $y_h[k]=C(0{',7'})^k$. Nilai partikular $y_p - 0{',7'}y_p = 0{',3'} \Rightarrow y_p = 1$. Dari $y[0]=0{',3'}=C+1$, didapat $C=-0{',7'}$, maka $y[k] = 1 - (0{',7'})^{k+1}$ untuk $k\ge 0$. Latihan: verifikasi rumus tertutup tersebut pada $k=2$ dan $k=3$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penyelesaian orde tinggi secara manual cepat menjadi rumit; untuk orde $\ge 2$ gunakan transformasi-Z pada Bab 5–6.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi respons transien sebelum metode transformasi-Z di Bab 5–6; merujuk Ogata (1995) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan konstanta $C$ menggunakan $y_h[0]=y[0]$ tanpa menambahkan $y_p[0]$ ke dalam persamaan syarat awal.</p>
  </details>
  <details>
  <summary><h3>D. Konsep Konvolusi Diskrit dan Respons Impuls</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran sistem DLTI dengan jumlahan konvolusi terhadap respons impuls sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung beberapa sampel pertama keluaran sistem DLTI melalui jumlahan konvolusi diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi respons impuls $g[k]$; sifat komutatif dan linier konvolusi; perbedaan sistem FIR (panjang berhingga) dan IIR (panjang tak berhingga).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran nol-keadaan awal: $y[k] = (g * u)[k] = \sum_{i=0}^{k} g[i]u[k-i]$ untuk sistem kausal dengan $u[k]=0$ pada $k<0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur tabel: (1) tulis deret $g[0], g[1], g[2], \ldots$; (2) untuk tiap $k$, balik urutan $u$ dan kalikan pasangan berindeks jumlah $k$; (3) jumlahkan hasil kali.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $g = [1, 0{',5'}, 0{',25'}]$ dan masukan $u = [2, 1, 0]$, maka $y[0] = 1\cdot 2 = 2{',0'}$, $y[1] = 1\cdot 1 + 0{',5'}\cdot 2 = 2{',0'}$, dan $y[2] = 1\cdot 0 + 0{',5'}\cdot 1 + 0{',25'}\cdot 2 = 1{',0'}$. Latihan: hitung $y[3]$ dan $y[4]$ untuk deret tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas algoritma konvolusi cepat FFT (ranah DSP pada Bidang 01 dan 04).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa perkalian aljabar di domain-$z$ (Bab 5) jauh lebih efisien dibanding konvolusi langsung di domain waktu; merujuk Franklin, Powell, & Workman (1998) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa membalik urutan indeks pada $u[k-i]$ sehingga malah menghitung korelasi alih-alih konvolusi.</p>
  </details>
  <details>
  <summary><h3>E. Representasi Diagram Blok Sinyal Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan persamaan beda menjadi diagram blok dengan elemen tunda satuan, pengali konstanta, dan penjumlah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar diagram blok bentuk langsung dari sebuah LCCDE dan menentukan jumlah memori status yang diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Elemen dasar: blok tunda $z^{-1}$ (atau $q^{-1}$), penguat $a_i, b_j$, dan titik jumlah; identifikasi jumlah register status minimum; hubungan langsung dengan memori prosesor.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Operator tunda $z^{-1}$ memetakan $x[k] \mapsto x[k-1]$; orde dinamika minimum sama dengan jumlah elemen tunda independen dalam diagram blok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tempatkan simpul penjumlah untuk $y[k]$; (2) tarik cabang mundur melalui rantai tunda $z^{-1}$ dengan pengali $-a_i$; (3) tarik cabang umpan maju dari $u[k]$ melalui tunda $z^{-1}$ dengan pengali $b_j$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Filter orde-1 $y[k] = 0{',8'}y[k-1] + 0{',2'}u[k-1]$ membutuhkan dua register tunda terpisah pada bentuk langsung I (satu untuk $u[k-1]$, satu untuk $y[k-1]$), tetapi dapat disederhanakan menjadi satu register status pada bentuk kanonik. Latihan: gambar struktur aliran data bentuk langsung untuk PID diskrit orde-1.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis sensitivitas kuantisasi topologi paralel/kaskade hanya disentuh ringkas di Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan visual dari LCCDE (Bab 4B) menuju aljabar fungsi alih $G(z)$ pada Bab 7 dan struktur kode Bab 17; merujuk Åström & Wittenmark (1997) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menukar tanda umpan balik $-a_i$ pada titik penjumlah sehingga sistem berubah menjadi tak stabil.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Transformasi-Z Pengantar dan Sifat Aljabar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan transformasi-Z satu sisi sebagai padanan diskrit transformasi Laplace untuk mengubah persamaan beda menjadi persamaan aljabar.</p>
  <details>
  <summary><h3>A. Definisi Deret Transformasi-Z Satu Sisi</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan transformasi-Z sebagai deret pangkat variabel kompleks $z$ dari deret sinyal kausal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung transformasi-Z dari deret berhingga maupun deret geometri tak berhingga beserta syarat konvergensinya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi satu sisi untuk sinyal kausal ($k \ge 0$); kaitan $z = e^{sT_s}$; makna $z^{-1}$ sebagai operator tunda satu cuplikan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$X(z) = \mathcal{Z}\{x[k]\} = \sum_{k=0}^{\infty} x[k] z^{-k}$ dengan $z \in \mathbb{C}$ merupakan variabel kompleks tak berdimensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) substitusi rumus $x[k]$ ke dalam deret; (2) bila berbentuk deret geometri $\sum_{k=0}^{\infty}(az^{-1})^k$, gunakan rumus jumlah tertutup $\frac{1}{1-az^{-1}} = \frac{z}{z-a}$ dengan syarat $|az^{-1}|<1$ atau $|z|>|a|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x[k] = (0{',6'})^k 1[k]$, diperoleh $X(z) = \sum_{k=0}^{\infty} (0{',6'}z^{-1})^k = \frac{1}{1 - 0{',6'}z^{-1}} = \frac{z}{z - 0{',6'}}$ dengan $|z| > 0{',6'}$. Latihan: hitung $X(z)$ untuk deret berhingga $x = [3, 0, -1, 2]$ dan tentukan lokasi kutubnya.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada transformasi-Z satu sisi (kausal); transformasi-Z dua sisi untuk sinyal non-kausal tidak diperlukan dalam kendali waktu-nyata.</p>
  <h4>Keterkaitan</h4>
  <p>Menggantikan konvolusi Bab 4D dengan perkalian aljabar dan menyiapkan inversi Bab 6; merujuk Ogata (1995) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyertakan pangkat negatif $z^{-k}$ atau mengabaikan syarat konvergensi deret geometri.</p>
  </details>
  <details>
  <summary><h3>B. Wilayah Konvergensi (ROC) dan Arti Fisisnya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan wilayah di bidang-$z$ tempat deret transformasi-Z konvergen secara mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan ROC sinyal kausal dan mengaitkannya dengan syarat lingkaran satuan untuk kestabilan.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi ROC sebagai daerah luar lingkaran $|z|>R$; contoh sinyal konvergen yang mencakup $|z|=1$; alasan sinyal tak stabil tetap memiliki ROC untuk $|z|>|a|$ dengan $|a|>1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk sinyal kausal berorde rasional, ROC adalah himpunan $\{z \in \mathbb{C} : |z| > |p_{\text{maks}}|\}$, tempat $p_{\text{maks}}$ merupakan kutub bermagnitudo terbesar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) cari semua kutub $p_i$ (akar penyebut $X(z)$); (2) tentukan $R = \max_i |p_i|$; (3) nyatakan ROC $|z| > R$; (4) periksa apakah lingkaran satuan $|z|=1$ terletak di dalam ROC (ya jika dan hanya jika $R < 1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $X(z) = \frac{z}{z - 0{',8'}}$, ROC adalah $|z| > 0{',8'}$ sehingga mencakup $|z|=1$ (stabil). Untuk $X(z) = \frac{z}{z - 1{',2'}}$, ROC adalah $|z| > 1{',2'}$ sehingga tidak mencakup $|z|=1$ (tumbuh tanpa batas). Latihan: tentukan ROC dari $X(z) = \frac{z}{(z-0{',5'})(z+0{',9'})}$ dan simpulkan kestabilannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas ROC berbentuk cincin (*annulus*) yang hanya muncul pada sinyal dua sisi non-kausal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung bagi definisi kestabilan lingkaran satuan di Bab 8; merujuk Fadali & Visioli (2020) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sinyal dengan kutub di luar lingkaran satuan tidak memiliki transformasi-Z sama sekali; sebenarnya tetap ada untuk $|z|>|p_{\text{maks}}|$.</p>
  </details>
  <details>
  <summary><h3>C. Tabel Pasangan Transformasi-Z Dasar</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pasangan standar yang paling sering digunakan dalam perancangan kendali digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi sinyal tangga, landai, eksponensial, serta sinus/kosinus teredam ke domain-$z$ secara langsung.</p>
  <h4>Poin bahasan</h4>
  <p>Pasangan $\delta[k]$, $1[k]$, $kT_s$, $a^k$, $e^{-\alpha kT_s}$, $\sin(\omega kT_s)$, dan $\cos(\omega kT_s)$; hubungan ekuivalen $a = e^{-\alpha T_s}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa pasangan kunci: $\mathcal{Z}\{1[k]\} = \frac{z}{z-1}$; $\mathcal{Z}\{kT_s\} = \frac{T_s z}{(z-1)^2}$; $\mathcal{Z}\{e^{-\alpha kT_s}\} = \frac{z}{z-e^{-\alpha T_s}}$; $\mathcal{Z}\{\sin(\omega kT_s)\} = \frac{z\sin(\omega T_s)}{z^2 - 2z\cos(\omega T_s)+1}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) identifikasi parameter fisik ($\alpha$, $\omega$, $T_s$); (2) hitung konstanta numerik $e^{-\alpha T_s}$, $\sin(\omega T_s)$, atau $\cos(\omega T_s)$ terlebih dahulu dengan kalkulator/Python; (3) substitusi ke bentuk standar.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $x(t) = e^{-2t}$ yang dicuplik pada $T_s = 0{',1'}\text{ s}$, $e^{-\alpha T_s} = e^{-0{',2'}} \approx 0{',8187'}$, sehingga $X(z) = \frac{z}{z - 0{',8187'}}$. Untuk $\sin(10t)$ pada $T_s = 0{',1'}\text{ s}$, $\omega T_s = 1\text{ rad}$ sehingga $X(z) = \frac{0{',8415'}z}{z^2 - 1{',0806'}z + 1}$. Latihan: tuliskan $X(z)$ bagi $x(t) = 3e^{-5t}$ dengan $T_s = 0{',05'}\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembuktian penurunan setiap pasangan sinus/kosinus dari identitas Euler disajikan ringkas; daftar penuh pasangan lanjutan merujuk buku referensi.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai berulang kali saat menurunkan $G(z)$ di Bab 7 dan melakukan inversi di Bab 6; merujuk Ogata (1995) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur derajat dan radian saat menghitung $\sin(\omega T_s)$ dan $\cos(\omega T_s)$ di kalkulator.</p>
  </details>
  <details>
  <summary><h3>D. Sifat Linieritas, Pergeseran Waktu, dan Konvolusi</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat aljabar transformasi-Z untuk mengubah LCCDE berkondisi awal menjadi persamaan aljabar dalam $z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan sifat pergeseran mundur (tunda) dan pergeseran maju beserta suku kondisi awal untuk menyelesaikan LCCDE.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat linieritas; pergeseran mundur $\mathcal{Z}\{x[k-1]\} = z^{-1}X(z) + x[-1]$; pergeseran maju $\mathcal{Z}\{x[k+1]\} = zX(z) - zx[0]$; sifat konvolusi $Y(z) = G(z)U(z)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada sistem kendali dengan kondisi awal nol ($x[-1]=0$), operator tunda satu cuplikan setara dengan perkalian $z^{-1}$ di domain-$z$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mengubah LCCDE ke fungsi alih: (1) terapkan $\mathcal{Z}\{\cdot\}$ pada setiap suku; (2) bila kondisi awal nol, ganti $y[k-i]$ dengan $z^{-i}Y(z)$ dan $u[k-j]$ dengan $z^{-j}U(z)$; (3) faktorkan dan bagi $G(z) = Y(z)/U(z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Persamaan $y[k] - 0{',5'}y[k-1] = u[k] + 0{',2'}u[k-1]$ dengan kondisi awal nol berubah menjadi $(1 - 0{',5'}z^{-1})Y(z) = (1 + 0{',2'}z^{-1})U(z)$, sehingga $G(z) = \frac{1 + 0{',2'}z^{-1}}{1 - 0{',5'}z^{-1}} = \frac{z + 0{',2'}}{z - 0{',5'}}$. Latihan: selesaikan $Y(z)$ bila $y[-1]=2$ dan $u[k]=0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sifat skala frekuensi dan diferensiasi kompleks dalam $z$ hanya dibahas seperlunya untuk pasangan landai.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi alat utama untuk membentuk $G(z)$ di Bab 7 dan menurunkan fungsi alih PID diskrit di Bab 11; merujuk Franklin, Powell, & Workman (1998) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda minus pada suku kondisi awal $-zx[0]$ saat menggunakan sifat pergeseran maju.</p>
  </details>
  <details>
  <summary><h3>E. Teorema Nilai Awal dan Nilai Akhir Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai sampel awal $x[0]$ dan nilai tunak $x[\infty]$ langsung dari $X(z)$ tanpa perlu melakukan inversi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi syarat keberlakuan teorema nilai akhir sebelum menghitung nilai tunak sistem diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Teorema nilai awal $x[0] = \lim_{z\to\infty} X(z)$; teorema nilai akhir $x[\infty] = \lim_{z\to 1}(z-1)X(z)$; syarat mutlak semua kutub $(z-1)X(z)$ berada di dalam $|z|<1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Teorema nilai akhir hanya sah bila fungsi $(z-1)X(z)$ tidak memiliki kutub di luar maupun pada lingkaran satuan $|z|=1$ (kecuali kutub $z=1$ yang sudah dicoret).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) periksa seluruh kutub $(z-1)X(z)$; (2) jika ada kutub $|p_i| \ge 1$, hentikan dan nyatakan nilai tunak tidak ada/berosilasi; (3) jika semua $|p_i| < 1$, evaluasi limit saat $z \to 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $X(z) = \frac{0{',3'}z}{(z-1)(z-0{',7'})}$, maka $(z-1)X(z) = \frac{0{',3'}z}{z-0{',7'}}$ yang hanya memiliki kutub di $z=0{',7'}$ ($|0{',7'}|<1$). Nilai awal $x[0] = \lim_{z\to\infty} X(z) = 0$ dan nilai akhir $x[\infty] = \frac{0{',3'}\cdot 1}{1 - 0{',7'}} = 1{',0'}$. Latihan: uji mengapa teorema nilai akhir tidak boleh diterapkan pada $X(z) = \frac{z}{z+1}$ meski substitusi $z=1$ memberi angka $0{',5'}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk sinyal periodik murni (sinus tak teredam) yang terus berosilasi.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai secara luas untuk menghitung galat tunak $K_p, K_v, K_a$ diskrit pada Bab 9; merujuk Ogata (1995) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus $\lim_{z\to 1}(z-1)X(z)$ pada sistem tak stabil atau berosilasi sehingga memperoleh angka palsu yang keliru secara fisis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Inversi Transformasi-Z dan Respons Waktu-Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode mengembalikan $X(z)$ ke deret waktu $x[k]$ serta mengaitkan lokasi kutub bidang-$z$ dengan bentuk respons dinamis.</p>
  <details>
  <summary><h3>A. Inversi dengan Ekspansi Pecahan Parsial (Kutub Riil)</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan bentuk baku $X(z)/z$ untuk memecah fungsi rasional berkutub riil menjadi suku-suku tabel standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung solusi tertutup $x[k]$ untuk $X(z)$ dengan kutub riil sederhana maupun berulang.</p>
  <h4>Poin bahasan</h4>
  <p>Alasan mengekspansi $X(z)/z$ (bukan langsung $X(z)$); perhitungan residu kutub sederhana; penanganan kutub ganda berulang di $z=p$ atau $z=1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $X(z)/z = \sum_i \frac{A_i}{z - p_i}$, maka $X(z) = \sum_i A_i \frac{z}{z - p_i}$ sehingga inversinya langsung menjadi $x[k] = \sum_i A_i p_i^k 1[k]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan derajat pembilang $\le$ penyebut; (2) bagi kedua ruas dengan $z$ untuk membentuk $X(z)/z$; (3) cari residu $A_i = \left[(z-p_i)\frac{X(z)}{z}\right]_{z=p_i}$; (4) kalikan kembali dengan $z$ lalu transformasi balik memakai tabel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $X(z) = \frac{0{',3'}z}{(z-1)(z-0{',7'})}$: $\frac{X(z)}{z} = \frac{0{',3'}}{(z-1)(z-0{',7'})} = \frac{1}{z-1} - \frac{1}{z-0{',7'}}$. Dengan mengalikan $z$ diperoleh $x[k] = 1 - (0{',7'})^k$ untuk $k\ge 0$. Latihan: lakukan inversi untuk $X(z) = \frac{0{',5'}z}{(z-1)(z-0{',5'})}$ dan periksa $x[0], x[1], x[2]$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk sistem orde $\ge 4$, perhitungan manual residu berisiko salah; disarankan verifikasi dengan perangkat komputasi (mis. Python/MATLAB).</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan tabel Bab 5C dan dipakai untuk memvalidasi respons langkah Bab 9; merujuk Ogata (1995) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung melakukan pecahan parsial terhadap $X(z)$ tanpa membaginya dengan $z$ terlebih dahulu sehingga suku hasil sulit dicocokkan ke tabel $\frac{z}{z-p}$.</p>
  </details>
  <details>
  <summary><h3>B. Ekspansi Pecahan Parsial untuk Kutub Konjugat Kompleks</h3></summary>
  <p><strong>Catatan:</strong> Menangani pasangan kutub kompleks $r e^{\pm j\theta}$ agar respons dapat dinyatakan sebagai sinusoida teredam bernilai riil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan inversi pasangan kutub konjugat kompleks dalam bentuk $2|A_1| r^k \cos(k\theta + \angle A_1)$.</p>
  <h4>Poin bahasan</h4>
  <p>Konversi kutub kartesian $a \pm jb$ ke bentuk polar $(r, \theta)$; perhitungan magnitudo dan sudut residu kompleks; makna fisis $r$ (redaman) dan $\theta$ (frekuensi osilasi).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kutub $p_1 = re^{j\theta}$ dan $p_2 = re^{-j\theta}$, residu $A_2 = A_1^*$ (konjugat kompleks), sehingga responsnya selalu bernilai riil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis kutub sebagai $r = \sqrt{a^2+b^2}$ dan $\theta = \text{atan2}(b, a)$ (rad); (2) hitung satu residu kompleks $A_1$; (3) susun $x[k] = 2|A_1| r^k \cos(k\theta + \angle A_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sepasang kutub berada di $z = 0{',6'} \pm j0{',6'}$, maka $r = \sqrt{0{',36'}+0{',36'}} \approx 0{',8485'}$ dan $\theta = \pi/4\text{ rad}$ ($45^\circ$). Artinya respons meluruh sebesar $0{',8485'}$ tiap cuplikan dan menyelesaikan satu siklus osilasi penuh tiap $2\pi/(\pi/4) = 8$ cuplikan. Latihan: tentukan $r$, $\theta$, dan jumlah cuplikan per siklus untuk kutub $z = 0{',5'} \pm j0{',5'}\sqrt{3}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik optimasi numerik akar polinomial orde tinggi.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemetaan spesifikasi $\zeta$ dan $\omega_n$ di bidang-$z$ pada Bab 9A; merujuk Franklin, Powell, & Workman (1998) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung sudut $\theta = \arctan(b/a)$ tanpa memperhatikan kuadran ($a < 0$), sehingga keliru menempatkan kutub di sebelah kanan alih-alih kiri sumbu imajiner.</p>
  </details>
  <details>
  <summary><h3>C. Inversi dengan Pembagian Panjang (Long Division)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan beberapa nilai cuplikan awal secara cepat langsung dari rasio polinomial $X(z)$ tanpa mencari akar penyebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung empat hingga lima cuplikan pertama $x[0..4]$ dari $X(z)$ dengan metode pembagian panjang menurun.</p>
  <h4>Poin bahasan</h4>
  <p>Penyusunan pembilang dan penyebut dalam pangkat $z^{-1}$ menaik (atau $z$ menurun); koefisien $z^{-k}$ sama dengan $x[k]$; keunggulan untuk verifikasi cepat nilai awal.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Hasil pembagian: $X(z) = x[0] + x[1]z^{-1} + x[2]z^{-2} + x[3]z^{-3} + \cdots$, berlaku untuk sinyal kausal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bagi pembilang dengan penyebut berurutan dari suku pangkat tertinggi $z$ (atau terendah $z^{-1}$); (2) catat tiap koefisien hasil bagi sebagai $x[k]$; (3) berhenti setelah jumlah sampel yang diinginkan tercapai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $X(z) = \frac{0{',3'}z^{-1}}{1 - 1{',7'}z^{-1} + 0{',7'}z^{-2}}$, pembagian panjang menghasilkan $0 + 0{',3'}z^{-1} + 0{',51'}z^{-2} + 0{',657'}z^{-3} + \cdots$, sehingga $x[0]=0$, $x[1]=0{',30'}$, $x[2]=0{',51'}$, $x[3]=0{',657'}$. Latihan: hitung sampai $x[4]$ dan bandingkan dengan nilai dari rumus tertutup pada Bab 6A.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menghasilkan rumus bentuk tertutup sehingga tidak bisa dipakai langsung untuk analisis tunak $k\to\infty$.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pecahan parsial (Bab 6A–B) sebagai alat uji cepat konsistensi hasil simulasi; merujuk Fadali & Visioli (2020) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengurutkan suku polinomial secara tidak konsisten saat membagi sehingga koefisien yang didapat terbalik.</p>
  </details>
  <details>
  <summary><h3>D. Peta Letak Kutub Bidang-$z$ dan Bentuk Respons Alami</h3></summary>
  <p><strong>Catatan:</strong> Mengkorelasikan secara visual setiap daerah di bidang-$z$ dengan bentuk respons impuls sistem waktu-diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memprediksi secara kualitatif apakah respons alami suatu sistem meluruh halus, berosilasi, bolak-balik tanda, atau divergen hanya dari posisi kutubnya.</p>
  <h4>Poin bahasan</h4>
  <p>Kutub riil positif ($0<p<1$); kutub riil negatif ($-1<p<0$); kutub di $z=0$ (deadbeat); kutub di $z=1$ (integrator); kutub di $|z|>1$; pasangan kompleks di dalam/luar lingkaran satuan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Lingkaran satuan $|z|=1$ merupakan batas stabilitas; sumbu riil positif mewakili perilaku tanpa osilasi; sumbu riil negatif mewakili osilasi tercepat (frekuensi Nyquist $f_s/2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur baca cepat: (1) periksa radius $r = |p|$ ($<1$ meluruh, $=1$ bertahan, $>1$ tumbuh); (2) periksa sudut $\theta = \angle p$ ($0^\circ$ monoton, $180^\circ$ berganti tanda tiap cuplikan, $0<|\theta|<180^\circ$ sinusoida).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kutub di $z = -0{',8'}$ tetap stabil karena $|-0{',8'}|<1$, tetapi responsnya berosilasi bolak-balik di frekuensi $f_s/2$ (*ringing*) sehingga umumnya dihindari pada pengendali aktuator mekanis. Sebaliknya, kutub di $z = +0{',8'}$ meluruh halus tanpa osilasi. Latihan: sketsakan bentuk respons untuk kutub di $z=0{',5'}$, $z=1{',0'}$, $z=-0{',5'}$, dan $z=1{',1'}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji pengaruh lokasi kutub; efek lokasi nol (zero) terhadap lonjakan awal diulas pada konteks desain kompensator Bab 15.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi intuisi geometris untuk uji kestabilan Bab 8 dan perancangan *root locus* diskrit Bab 15; merujuk Åström & Wittenmark (1997) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap semua kutub di sebelah kiri sumbu imajiner bidang-$z$ bersifat stabil; kriteria stabil diskrit ditentukan oleh lingkaran $|z|<1$, bukan setengah-bidang kiri.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Nol (Zero) dan Respons Awal Sistem Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana letak nol terhadap lingkaran satuan memengaruhi *overshoot* dan respons terbalik (*undershoot*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan perilaku sistem fase-minimum dan non-fase-minimum diskrit akibat nol di luar lingkaran satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Nol di dalam vs di luar $|z|=1$; fenomena *initial undershoot* untuk nol riil positif di luar $|z|=1$; efek nol *sampling* akibat diskretisasi ZOH pada plant orde tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Nol diskrit $z_0$ adalah akar pembilang $G(z)$; jika $|z_0| > 1$, sistem disebut non-fase-minimum waktu-diskrit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur identifikasi: (1) faktorkan pembilang $G(z)$; (2) cek apakah ada akar dengan $|z_0| \ge 1$; (3) bila ya, jangan membatalkan nol tersebut dengan kutub pengendali karena akan menimbulkan kutub tak stabil pada loop dalam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diskretisasi ZOH dari plant orde-2 $1/s^2$ menghasilkan nol sampling di $z = -1$ yang terletak tepat pada lingkaran satuan. Jika pengendali mencoba membatalkan nol di $z=-1$, timbul osilasi *ringing* yang tak teredam. Latihan: periksa apakah $G(z) = \frac{z - 1{',2'}}{(z-0{',5'})(z-0{',8'})}$ termasuk fase-minimum atau bukan.</p>
  <h4>Batas Cakupan</h4>
  <p>Teknik perancangan kontrol invers *non-minimum phase* tingkat lanjut berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman kutub (Bab 6D) dan memperingatkan tentang pembatalan kutub-nol pada desain langsung Bab 15; merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan nol di luar lingkaran satuan ($|z_0|>1$) dengan kutub pengendali yang mengakibatkan ketidakstabilan internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Fungsi Alih Diskrit dan Diagram Blok Tersampel</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan model fisik kontinu $G_p(s)$ dengan fungsi alih pulsa diskrit $G(z)$ melalui ZOH serta aturan penyederhanaan diagram blok loop tersampel.</p>
  <details>
  <summary><h3>A. Definisi Fungsi Alih Pulsa $G(z)$</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan fungsi alih sistem waktu-diskrit dari rasio transformasi-Z keluaran dan masukan pada kondisi awal nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $G(z)$ dari persamaan beda atau respons impuls serta menentukan derajat relatif dan kausalitasnya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi $G(z) = Y(z)/U(z)$ pada kondisi awal nol; bentuk rasional polinomial $B(z)/A(z)$; syarat kausalitas (derajat $B \le$ derajat $A$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$G(z) = \frac{Y(z)}{U(z)} = \frac{b_0 z^m + b_1 z^{m-1} + \cdots + b_m}{z^n + a_1 z^{n-1} + \cdots + a_n}$ dengan $m \le n$ untuk sistem kausal.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah: (1) pastikan semua kondisi awal $y[-i]=0, u[-j]=0$; (2) transformasi-Z setiap suku; (3) nyatakan dalam pangkat positif $z$ untuk melihat kutub/nol atau pangkat negatif $z^{-1}$ untuk implementasi rekursif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Fungsi alih $G(z) = \frac{0{',2'}z + 0{',1'}}{z^2 - 1{',3'}z + 0{',4'}}$ memiliki orde $n=2$, derajat pembilang $m=1$ (kausal murni), nol di $z = -0{',5'}$, dan kutub di $z = 0{',5'}$ serta $z = 0{',8'}$. Latihan: ubah $G(z)$ tersebut menjadi persamaan beda rekursif.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ruang keadaan diskrit $(A_d, B_d, C_d, D_d)$ dibahas terpisah pada Buku 75 dan Buku 78.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 4B dan Bab 5D menjadi blok bangunan sistem tertutup pada Bab 7D; merujuk Ogata (1995) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan pembilang dan penyebut dengan pangkat $z$ yang salah saat mengonversi bentuk $z^{-1}$ ke bentuk polinomial $z$.</p>
  </details>
  <details>
  <summary><h3>B. Ekuivalen Diskrit ZOH untuk Plant Orde Satu</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus tertutup $G(z)$ untuk rangkaian seri ZOH dan plant orde-1 kontinu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan dan menghitung fungsi alih pulsa $G(z) = (1-z^{-1})\mathcal{Z}\{\frac{G_p(s)}{s}\}$ untuk plant termal atau motor DC orde-1.</p>
  <h4>Poin bahasan</h4>
  <p>Faktorisasi $(1 - e^{-sT_s}) \leftrightarrow (1 - z^{-1})$; aplikasi pada $G_p(s) = \frac{K}{\tau s + 1}$; hubungan kutub diskrit $a = e^{-T_s/\tau}$ dan penguatan DC tetap sama.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk $G_p(s) = \frac{K}{\tau s + 1}$ dengan ZOH berperiode $T_s$, $G(z) = \frac{K(1 - e^{-T_s/\tau})}{z - e^{-T_s/\tau}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) bagi $G_p(s)$ dengan $s$; (2) pecahkan secara parsial menjadi $\frac{K}{s} - \frac{K}{s+1/\tau}$; (3) ambil transformasi-Z tiap suku; (4) kalikan dengan $(1 - z^{-1}) = \frac{z-1}{z}$; (5) verifikasi penguatan DC: $G(1) = G_p(0) = K$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Plant motor DC orde-1 $G_p(s) = \frac{2}{0,5s + 1}$ dicuplik pada $T_s = 0,1\text{ s}$. Maka $e^{-T_s/\tau} = e^{-0,2} \approx 0.8187$, dan $b_0 = 2(1 - e^{-0,2}) \approx 0.3625$. Jadi $G(z) = \frac{0.3625}{z - 0.8187}$. Cek penguatan DC: $G(1) = 2,000$. Latihan: hitung $G(z)$ bila $T_s$ digandakan menjadi $0,2\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan tidak ada tunda transportasi fisik $\theta$ (ditambahkan di Bab 13).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada studi kasus motor DC dan aktuator termal Bab 18; merujuk Franklin, Powell, & Workman (1998) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil transformasi-Z langsung dari $G_p(s)$ tanpa memasukkan faktor integrator $1/s$ dari ZOH sehingga penguatan DC menjadi keliru.</p>
  </details>
  <details>
  <summary><h3>C. Ekuivalen Diskrit ZOH untuk Plant Integrator dan Orde Dua</h3></summary>
  <p><strong>Catatan:</strong> Memperluas diskretisasi ZOH ke plant berintegrator murni ($1/s$, $1/s^2$) dan sistem massa-pegas-peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $G(z)$ dari $G_p(s) = 1/s$ serta $G_p(s) = 1/s^2$ dan mengidentifikasi munculnya nol di $z = -1$.</p>
  <h4>Poin bahasan</h4>
  <p>Diskretisasi $1/s$ menjadi $\frac{T_s}{z-1}$; diskretisasi $1/s^2$ menjadi $\frac{T_s^2(z+1)}{2(z-1)^2}$; interpretasi geometris kecepatan dan posisi pada cuplikan ZOH.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk plant massa murni $\ddot{y} = u$ ($G_p(s) = 1/s^2$), fungsi alih diskrit ZOH adalah $G(z) = \frac{T_s^2}{2}\frac{z+1}{(z-1)^2}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) untuk $1/s$, hitung $(1-z^{-1})\mathcal{Z}\{1/s^2\} = \frac{z-1}{z}\cdot\frac{T_s z}{(z-1)^2} = \frac{T_s}{z-1}$; (2) untuk $1/s^2$, gunakan pasangan $\mathcal{Z}\{t^2/2\} = \frac{T_s^2 z(z+1)}{2(z-1)^3}$ lalu kalikan $(z-1)/z$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aktuator posisi linear tanpa gesekan $G_p(s) = \frac{10}{s^2}$ dengan $T_s = 0{',05'}\text{ s}$, maka $T_s^2/2 = 0{',00125'}$ sehingga $G(z) = \frac{0{',0125'}(z+1)}{(z-1)^2}$. Perhatikan bahwa nol $z = -1$ muncul secara alami akibat sifat ZOH. Latihan: hitung $G(z)$ untuk plant $G_p(s) = \frac{4}{s(s+2)}$ dengan $T_s = 0{',1'}\text{ s}$ melalui pecahan parsial.</p>
  <h4>Batas Cakupan</h4>
  <p>Plant orde dua teredam kurang (*underdamped*) diselesaikan dengan pola pecahan parsial pasangan sinus/kosinus teredam Bab 5C.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 7B untuk pemodelan aktuator posisi mekanis; merujuk Åström & Wittenmark (1997) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan suku $(z+1)$ pada pembilang diskretisasi $1/s^2$ karena keliru meniru pola orde-1.</p>
  </details>
  <details>
  <summary><h3>D. Aturan Kaskade Pencuplik dan Reduksi Diagram Blok</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua blok kontinu yang dipisahkan pencuplik ($G_1(z)G_2(z)$) dengan yang terhubung langsung ($\overline{G_1 G_2}(z)$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan fungsi alih loop tertutup diskrit $T(z) = Y(z)/R(z)$ dari berbagai konfigurasi diagram blok tersampel.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan fundamental $\mathcal{Z}\{G_1(s)G_2(s)\} \ne G_1(z)G_2(z)$; penurunan $T(z) = \frac{D(z)G(z)}{1+D(z)G(z)}$ untuk umpan balik satuan; kasus sensor kontinu $H(s)$ di jalur umpan balik.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Notasi $G_1G_2(z)$ berarti $\mathcal{Z}\{G_1(s)G_2(s)\}$ (dikalikan dulu di domain-$s$, baru didiskretkan), sedangkan $G_1(z)G_2(z)$ berlaku hanya bila ada pencuplik di antara kedua blok.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur reduksi: (1) tandai semua lokasi pencuplik; (2) tuliskan persamaan sinyal pada tiap titik jumlah dan setiap simpul pencuplik; (3) ambil transformasi-Z tiap sinyal; (4) eliminasi variabel antara untuk mendapatkan $Y(z)/R(z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk pengendali digital $D(z)$ yang menggerakkan ZOH + plant $G_p(s)$ dengan umpan balik satuan melalui pencuplik ADC, $Y(z) = \frac{D(z)G(z)}{1 + D(z)G(z)}R(z)$, di mana $G(z) = \mathcal{Z}\{G_{\text{ZOH}}(s)G_p(s)\}$. Bila terdapat sensor kontinu $H(s)$ tanpa pencuplik terpisah di antara $G_p$ dan $H$, penyebut berubah menjadi $1 + D(z)\overline{G_{\text{ZOH}}G_p H}(z)$. Latihan: buktikan bahwa untuk $G_1(s)=1/s$ dan $G_2(s)=1/(s+1)$, $G_1G_2(z) \ne G_1(z)G_2(z)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sistem *multirate* (banyak periode sampling berbeda dalam satu loop) berada di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi persamaan karakteristik $1 + D(z)G(z) = 0$ untuk Bab 8 dan Bab 9; merujuk Ogata (1995) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis $\overline{G_{\text{ZOH}}G_p H}(z) = G(z)H(z)$ ketika tidak ada pencuplik di antara keluaran plant $G_p(s)$ dan sensor $H(s)$.</p>
  </details>
  <details>
  <summary><h3>E. Transformasi $z = e^{sT_s}$ dan Pemetaan Bidang-$s$ ke Bidang-$z$</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan bagaimana garis penting pada bidang-$s$ (sumbu imajiner, garis redaman konstan, garis frekuensi alami) terpetakan ke bidang-$z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lokasi kutub kontinu $s = -\sigma \pm j\omega_d$ ke koordinat polar bidang-$z$ dan memahami mengapa setengah-bidang kiri menjadi bagian dalam lingkaran satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan $|z| = e^{-\sigma T_s}$ dan $\angle z = \omega_d T_s$; pemetaan sumbu imajiner ($\sigma = 0$) ke $|z| = 1$; daerah pita utama $-\omega_s/2 \le \omega_d \le \omega_s/2$; lipatan pita frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi eksak: $z = e^{sT_s} = e^{\sigma_r T_s}(\cos\omega_d T_s + j\sin\omega_d T_s)$ dengan $\sigma_r = \text{Re}(s)$ (rad/s) dan $\omega_d = \text{Im}(s)$ (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) substitusi $s = -\zeta\omega_n + j\omega_n\sqrt{1-\zeta^2}$; (2) hitung magnitudo $r = e^{-\zeta\omega_n T_s}$; (3) hitung sudut $\theta = \omega_n\sqrt{1-\zeta^2}\,T_s$ (rad); (4) ubah ke kartesian $r\cos\theta \pm jr\sin\theta$ bila diperlukan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kutub kontinu $s = -2 \pm j4$ dengan $T_s = 0,1\text{ s}$ terpetakan ke $r = e^{-0,2} \approx 0.8187$ dan $\theta = 0,4\text{ rad} \approx 22.92^\circ$. Karena $r < 1$, kutub terletak di dalam lingkaran satuan. Latihan: hitung lokasi $z$ untuk kutub kontinu $s = -5 \pm j10$ pada $T_s = 0,05\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan aproksimasi rasional (Euler, Tustin, MPZ) dibahas tuntas secara terpisah pada Bab 10.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar langsung bagi spesifikasi transien di Bab 9 dan *root locus* diskrit di Bab 15; merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa pemetaan $z = e^{sT_s}$ bersifat banyak-ke-satu (*many-to-one*): setiap kelipatan $j\omega_s$ pada bidang-$s$ jatuh pada titik $z$ yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kestabilan di Bidang-$z$ dan Kriteria Jury</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkaji metode menentukan kestabilan loop tertutup sistem waktu-diskrit baik secara langsung di bidang-$z$ melalui uji Jury maupun melalui transformasi bilinear ke bidang-$w$.</p>
  <details>
  <summary><h3>A. Definisi Kestabilan BIBO di Dalam Lingkaran Satuan</h3></summary>
  <p><strong>Catatan:</strong> Merumuskan syarat perlu dan cukup kestabilan *bounded-input bounded-output* (BIBO) untuk sistem DLTI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatakan syarat kestabilan BIBO dalam domain waktu (respons impuls) dan dalam domain-$z$ (lokasi kutub).</p>
  <h4>Poin bahasan</h4>
  <p>Syarat $\sum_{k=0}^{\infty} |g[k]| < \infty$; lokasi seluruh kutub $|z_i| < 1$; pembedaan stabil asimtotik, stabil marginal (kutub sederhana di $|z|=1$), dan tak stabil.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem DLTI dengan fungsi alih $T(z)$ stabil BIBO jika dan hanya jika seluruh akar persamaan karakteristik $A(z) = 0$ memenuhi $|z_i| < 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemeriksaan: (1) pastikan tidak ada pembatalan kutub-nol tak stabil (yang menyembunyikan ketidakstabilan internal); (2) cari seluruh akar $A(z)=0$; (3) verifikasi $\max_i |z_i| < 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem $T(z) = \frac{0{',5'}z}{(z-0{',9'})(z+0{',6'})}$ stabil karena $|0{',9'}|<1$ dan $|-0{',6'}|<1$. Sebaliknya $T(z) = \frac{z}{(z-1)^2}$ tak stabil karena memiliki kutub berulang di $|z|=1$ sehingga respons impulsnya tumbuh linier $k$. Latihan: klasifikasikan kestabilan $T(z) = \frac{z}{z^2+1}$ (kutub sederhana di $\pm j$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas kestabilan Lyapunov untuk sistem nonlinier (dibahas pada Buku 80).</p>
  <h4>Keterkaitan</h4>
  <p>Mengikuti Bab 6D dan menjadi prasyarat uji aljabar Jury (Bab 8B–C); merujuk Ogata (1995) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menguji kestabilan sistem loop tertutup dengan memeriksa kutub plant terbuka $G(z)$ alih-alih akar persamaan karakteristik $1+D(z)G(z)=0$.</p>
  </details>
  <details>
  <summary><h3>B. Syarat Perlu Cepat Uji Kestabilan Jury</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tiga syarat uji cepat untuk langsung menggugurkan polinomial karakteristik tak stabil sebelum membangun tabel Jury.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memeriksa $P(1)>0$ dan $(-1)^n P(-1)>0$ serta $|a_0|<a_n$ untuk mendeteksi ketidakstabilan dalam hitungan detik.</p>
  <h4>Poin bahasan</h4>
  <p>Normalisasi koefisien terdepan $a_n > 0$; syarat perlu $P(1)>0$, $(-1)^n P(-1)>0$, dan $|a_0| < a_n$; kecukupan penuh ketiga syarat untuk orde $n=2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polinomial $P(z) = a_n z^n + a_{n-1}z^{n-1} + \cdots + a_1 z + a_0$ dengan $a_n > 0$, ketiga syarat di atas bersifat perlu untuk semua $n \ge 1$, serta perlu dan cukup untuk $n = 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur uji cepat: (1) pastikan $a_n > 0$ (jika negatif, kalikan $-1$ seluruh polinomial); (2) hitung $P(1)$ dan cek $>0$; (3) hitung $(-1)^n P(-1)$ dan cek $>0$; (4) cek $|a_0| < a_n$. Jika salah satu gagal, sistem pasti tidak stabil.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $P(z) = z^2 - 1{',2'}z + 0{',5'}$ ($n=2$): $a_2 = 1 > 0$; $P(1) = 1 - 1{',2'} + 0{',5'} = 0{',3'} > 0$; $(-1)^2 P(-1) = 1 + 1{',2'} + 0{',5'} = 2{',7'} > 0$; $|a_0| = 0{',5'} < 1$. Karena $n=2$, sistem pasti stabil. Latihan: uji kestabilan $P(z) = z^2 - 0{',8'}z - 1{',1'}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk orde $n \ge 3$, lulus syarat perlu cepat belum menjamin stabilitas sehingga wajib dilanjutkan dengan tabel Jury (Bab 8C).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pintu masuk efisien sebelum menyusun tabel Jury penuh pada Bab 8C; merujuk Fadali & Visioli (2020) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan tanda $(-1)^n$ pada uji $P(-1)$ untuk polinomial berderajat ganjil ($n=3, 5, \ldots$).</p>
  </details>
  <details>
  <summary><h3>C. Tabel Uji Kestabilan Jury untuk Orde Tiga</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel Jury dan menghitung syarat batas tambahan untuk polinomial karakteristik berderajat $n=3$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membangun tabel Jury orde-3 dan menentukan apakah seluruh akar berada di dalam lingkaran satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Struktur dua baris berpasangan pada tabel Jury; rumus determinan $2\times 2$ untuk $b_k$; syarat tambahan $|b_0| > |b_2|$ (dengan konvensi indeks koefisien konstan di kolom pertama).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan konvensi $P(z) = a_3 z^3 + a_2 z^2 + a_1 z + a_0$ ($a_3>0$): baris-1 ditulis $[a_0, a_1, a_2, a_3]$; baris-2 kebalikannya $[a_3, a_2, a_1, a_0]$; maka $b_0 = a_0^2 - a_3^2$ dan $b_2 = a_0 a_2 - a_3 a_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur orde-3: (1) uji $P(1)>0$; (2) uji $-P(-1)>0$; (3) uji $|a_0| < a_3$; (4) hitung $b_0 = a_0^2 - a_3^2$ dan $b_2 = a_0 a_2 - a_3 a_1$, lalu uji $|b_0| > |b_2|$. Sistem stabil jika dan hanya jika keempat syarat terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji $P(z) = z^3 - 0{',5'}z^2 + 0{',2'}z - 0{',05'}$: $P(1) = 0{',65'}>0$; $-P(-1) = -(-1 - 0{',5'} - 0{',2'} - 0{',05'}) = 1{',75'}>0$; $|-0{',05'}|<1$; $b_0 = (-0{',05'})^2 - 1^2 = -0{',9975'}$; $b_2 = (-0{',05'})(0{',2'}) - (1)(-0{',5'}) = 0{',49'}$. Karena $|b_0|=0{',9975'} > |b_2|=0{',49'}$, seluruh akar berada di dalam $|z|<1$ (stabil). Latihan: uji $P(z) = z^3 + 0{',5'}z^2 + 0{',8'}z + 0{',6'}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk orde $n \ge 5$, jumlah baris tabel Jury membesar; dalam praktik rekayasa disarankan memakai uji transformasi bilinear (Bab 8D) atau komputasi akar langsung.</p>
  <h4>Keterkaitan</h4>
  <p>Melanjutkan Bab 8B dan menjadi alat hitung batas penguatan $K_{\text{maks}}$ pada Bab 8E; merujuk Ogata (1995) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Tertukar urutan tanda determinan pada $b_2$ sehingga menghasilkan angka stabilitas yang berlawanan.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi Bilinear ke Bidang-$w$ dan Uji Routh–Hurwitz</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagian dalam lingkaran satuan $|z|<1$ ke setengah-bidang kiri bidang-$w$ agar kriteria Routh–Hurwitz yang telah dikenal dapat dipakai kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan substitusi $z = \frac{1+w}{1-w}$ dan menyusun tabel Routh untuk menguji kestabilan sistem diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Sifat pemetaan conformal $z = (1+w)/(1-w)$; perubahan derajat polinomial $Q(w) = (1-w)^n P(\frac{1+w}{1-w})$; hubungan frekuensi bidang-$w$ dengan bidang-$z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi bilinear: $z = \frac{1 + w}{1 - w}$ atau $w = \frac{z - 1}{z + 1}$; daerah $|z|<1$ terpetakan tepat ke $\text{Re}(w) < 0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) substitusi $z = (1+w)/(1-w)$ ke $P(z)=0$; (2) kalikan seluruh persamaan dengan $(1-w)^n$ untuk mendapatkan polinomial $Q(w)$ dalam $w$; (3) susun tabel Routh–Hurwitz biasa; (4) sistem stabil jika tidak ada perubahan tanda pada kolom pertama tabel Routh.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $P(z) = z^2 - 0{',5'}z + 0{',2'}$: substitusi memberi $(1+w)^2 - 0{',5'}(1+w)(1-w) + 0{',2'}(1-w)^2 = 1{',7'}w^2 + 1{',6'}w + 0{',7'} = 0$. Semua koefisien orde-2 bertanda positif, sehingga seluruh akar di $\text{Re}(w)<0$ (stabil). Latihan: uji $P(z) = z^2 - 1{',5'}z + 0{',8'}$ memakai bidang-$w$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis detail respons frekuensi Bode di bidang-$w'$ hanya disinggung ringkas sebagai variasi konvensi $w = \frac{2}{T_s}\frac{z-1}{z+1}$.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kembali ke kriteria Routh–Hurwitz dari Buku 72; merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap akar imajiner di bidang-$w$ berfrekuensi sama persis dengan $\omega$ kontinu tanpa memperhitungkan faktor *warping* $\tan(\omega T_s/2)$.</p>
  </details>
  <details>
  <summary><h3>E. Penentuan Penguatan Kritis $K_{\text{maks}}$ dan Efek Periode Sampling</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan uji Jury untuk menentukan batas penguatan proporsional maksimum $K_{\text{maks}}$ sebelum sistem diskrit mulai berosilasi divergen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan rentang kestabilan $0 < K < K_{\text{maks}}$ dan menjelaskan mengapa memperbesar $T_s$ selalu mempersempit margin penguatan.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan karakteristik $1 + KG(z) = 0$; pemecahan pertidaksamaan linear dari syarat Jury; hubungan penurunan $K_{\text{maks}}$ terhadap kenaikan periode $T_s$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penguatan kritis $K_{\text{maks}}$ adalah nilai positif terkecil tempat salah satu akar $1+KG(z)=0$ tepat menyentuh lingkaran satuan $|z|=1$ (umumnya di $z=-1$ untuk plant orde-1).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tulis $P(z) = D_G(z) + K N_G(z) = 0$; (2) terapkan seluruh syarat Jury terhadap parameter $K$; (3) ambil irisan seluruh pertidaksamaan untuk mendapatkan rentang kestabilan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Plant orde-1 $G(z) = \frac{b_0}{z - a}$ dengan kendali proporsional $K$ memiliki $P(z) = z + (Kb_0 - a)$. Syarat stabil $|Kb_0 - a| < 1$ memberi $0 < K < (1+a)/b_0$. Untuk $G_p(s) = \frac{1}{s+1}$: pada $T_s = 0,1\text{ s}$ ($a \approx 0,9048, b_0 \approx 0,0952$), $K_{\text{maks}} \approx 20.02$; bila $T_s = 1,0\text{ s}$ ($a \approx 0,3679, b_0 \approx 0,6321$), $K_{\text{maks}}$ merosot menjadi $\approx 2.16$! Latihan: hitung $K_{\text{maks}}$ pada $T_s = 0,5\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menunjukkan fenomena penting: plant orde-1 kontinu stabil untuk semua $K > 0$, namun versi digitalnya memiliki batas $K_{\text{maks}}$ berhingga akibat ZOH.</p>
  <h4>Keterkaitan</h4>
  <p>Mempersiapkan intuisi desain *root locus* Bab 15 dan pemilihan $T_s$ Bab 14; merujuk Åström & Wittenmark (1997) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil kesimpulan keliru bahwa batas $K_{\text{maks}}$ hanya ditentukan oleh penguatan statis plant tanpa mengaitkannya dengan $T_s$.</p>
  </details>
  <details>
  <summary><h3>F. Kestabilan Relatif dan Kasus Akar di Batas Lingkaran Satuan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kestabilan absolut ($|z|<1$) dari kestabilan relatif (jarak aman ke lingkaran satuan).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi margin jarak radial $1 - r_{\text{maks}}$ dan memodifikasi uji Jury dengan substitusi $z = \rho \tilde{z}$ untuk menjamin laju peluruhan minimum.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep lingkaran berjari-jari $\rho < 1$; pergeseran skala $z = \rho \tilde{z}$; interpretasi konstanta waktu peluruhan diskrit terhadap $\rho$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika semua kutub memenuhi $|z_i| < \rho$ dengan $0 < \rho < 1$, maka respons alami meluruh setidaknya secepat $\rho^k = e^{-(kT_s)/\tau_{\text{maks}}}$ dengan $\tau_{\text{maks}} = -T_s / \ln\rho$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tetapkan batas peluruhan $\tau_{\text{maks}}$ lalu hitung $\rho = e^{-T_s/\tau_{\text{maks}}}$; (2) substitusi $z = \rho\tilde{z}$ ke dalam $P(z)$; (3) uji apakah semua akar $\tilde{z}$ berada di dalam lingkaran satuan menggunakan kriteria Jury.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $T_s = 0{',1'}\text{ s}$, untuk menjamin semua modus meluruh dengan konstanta waktu $\tau \le 0{',5'}\text{ s}$, dibutuhkan $\rho = e^{-0{',1'}/0{',5'}} = e^{-0{',2'}} \approx 0{',8187'}$. Untuk $P(z) = z - 0{',75'}$, karena $0{',75'} < 0{',8187'}$, syarat kestabilan relatif terpenuhi. Latihan: substitusi $z = 0{',8'}\tilde{z}$ ke $P(z) = z^2 - 0{',9'}z + 0{',2'}$ dan uji kestabilannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas analisis *structured singular value* $\mu$ atau *robust stability* $H_\infty$ (dialihkan ke Buku 78).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan kestabilan aljabar Bab 8 dengan spesifikasi *settling time* di Bab 9; merujuk Fadali & Visioli (2020) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerima sistem dengan kutub di $z = 0{',99'}$ sebagai desain layak hanya karena lulus uji $|z|<1$, padahal responsnya sangat lambat dan rentan terhadap kesalahan pembulatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Kinerja Transien dan Galat Tunak Sistem Diskrit</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengkuantifikasi kualitas respons loop tertutup diskrit melalui spesifikasi domain waktu ($\%OS, t_s, t_r$) dan konstanta galat tunak ($K_p, K_v, K_a$).</p>
  <details>
  <summary><h3>A. Spesifikasi Transien dan Lokasi Kutub Dominan Bidang-$z$</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan target *overshoot* maksimum dan waktu penetapan (*settling time*) menjadi target radius $r$ dan sudut $\theta$ di bidang-$z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lokasi kutub dominan diskrit yang diperlukan untuk memenuhi batas $\%OS$ dan $t_s$ yang diberikan.</p>
  <h4>Poin bahasan</h4>
  <p>Hubungan $\%OS = e^{-\pi\zeta/\sqrt{1-\zeta^2}}$; kriteria $t_s(2\%) \approx 4/(\zeta\omega_n)$; konversi ke $r = e^{-\zeta\omega_n T_s}$ dan $\theta = \omega_n\sqrt{1-\zeta^2}\,T_s$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pasangan kutub kompleks dominan $z_{1,2} = r e^{\pm j\theta}$: $\ln(r) = -\zeta\omega_n T_s$ dan $\theta = \omega_d T_s$ (rad), sehingga rasio redaman $\zeta = \frac{-\ln r}{\sqrt{(\ln r)^2 + \theta^2}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung $\zeta$ dari target $\%OS$; (2) hitung $\sigma = \zeta\omega_n = 4/t_s$ (kriteria $2\%$); (3) hitung $\omega_n = \sigma/\zeta$ dan $\omega_d = \omega_n\sqrt{1-\zeta^2}$; (4) hitung $r = e^{-\sigma T_s}$ dan $\theta = \omega_d T_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Target: $\%OS \le 10\%$ ($\zeta \approx 0,591$) dan $t_s(2\%) \le 2,0\text{ s}$ dengan $T_s = 0,1\text{ s}$. Didapat $\sigma = 4/2,0 = 2,0\text{ rad/s}$, $\omega_n \approx 3,384\text{ rad/s}$, $\omega_d \approx 2,729\text{ rad/s}$. Maka $r = e^{-0,2} \approx 0.8187$ dan $\theta \approx 0,2729\text{ rad} \approx 15.64^\circ$. Latihan: hitung ulang $(r, \theta)$ bila $t_s$ dipercepat menjadi $1,0\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus pendekatan orde-2 berlaku tepat apabila tidak ada nol dekat kutub dominan maupun kutub tambahan yang jauh lebih lambat.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi spesifikasi desain langsung pada *root locus* Bab 15; merujuk Nise (2019) Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai $t_s \approx 4/(\zeta\omega_n)$ tanpa memverifikasi ulang apakah nilai $T_s$ cukup kecil agar respons antar-cuplikan juga memenuhi $\%OS$.</p>
  </details>
  <details>
  <summary><h3>B. Estimasi Waktu Naik dan Jumlah Cuplikan per Siklus</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bandwidth serta waktu naik dengan kerapatan cuplikan agar transien tidak terasa kasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah cuplikan selama satu waktu naik $t_r$ dan satu periode osilasi teredam $T_d$.</p>
  <h4>Poin bahasan</h4>
  <p>Estimasi $t_r \approx 1{',8'}/\omega_n$; periode osilasi $T_d = 2\pi/\omega_d$; jumlah cuplikan per siklus osilasi $N_d = 2\pi/\theta$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kerapatan cuplikan $N_r = t_r / T_s$ menyatakan berapa kali pengendali memperbarui sinyal kontrol selama transien utama.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung $\omega_n$ dan $\omega_d$ dari target desain; (2) hitung $N_d = 2\pi/(\omega_d T_s)$; (3) pastikan $N_d \ge 10$–$20$ cuplikan/siklus (atau $\theta \le 18^\circ$–$36^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem pada Bab 9A ($\omega_n \approx 3{',384'}\text{ rad/s}$, $\omega_d \approx 2{',729'}\text{ rad/s}$, $T_s = 0{',1'}\text{ s}$), waktu naik $t_r \approx 1{',8'}/3{',384'} \approx 0{',532'}\text{ s}$ ($N_r \approx 5{',3}$ cuplikan) dan $N_d = 2\pi/0{',2729'} \approx 23{',0}$ cuplikan per siklus osilasi. Latihan: evaluasi apakah $T_s = 0{',05'}\text{ s}$ lebih baik untuk kehalusan $N_r$.</p>
  <h4>Batas Cakupan</h4>
  <p>Konstanta $1{',8'}/\omega_n$ merupakan pendekatan baku untuk $\zeta \approx 0{',5}$–$0{',7}$; untuk redaman sangat kecil gunakan kurva akurat orde-2.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 9A dan memberi justifikasi kuantitatif aturan pemilihan $T_s$ di Bab 14; merujuk Franklin, Powell, & Workman (1998) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap sudut $\theta = 90^\circ$ ($4$ cuplikan per siklus) masih menghasilkan respons halus bagi aktuator mekanis.</p>
  </details>
  <details>
  <summary><h3>C. Tipe Sistem Diskrit dan Konstanta Galat Posisi ($K_p$)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan galat tunak terhadap masukan tangga satuan berdasarkan keberadaan kutub di $z = 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung konstanta galat posisi $K_p$ dan galat tunak tangga $e_{ss}$ untuk sistem umpan balik satuan diskrit.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi tipe sistem diskrit (jumlah kutub loop terbuka $L(z)$ tepat di $z=1$); penerapan teorema nilai akhir pada $E(z) = \frac{R(z)}{1+L(z)}$; galat nol untuk Tipe $\ge 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta galat posisi: $K_p = \lim_{z\to 1} L(z)$ (tanpa dimensi); galat tunak tangga satuan: $e_{ss,\text{step}} = \frac{1}{1+K_p}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan sistem loop tertutup stabil ($|z_i|<1$); (2) hitung $K_p = \lim_{z\to 1} D(z)G(z)$; (3) hitung $e_{ss} = 1/(1+K_p)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem Tipe 0 dengan $L(z) = \frac{0{',8'}}{z - 0{',6'}}$ (kutub loop tertutup $z = -0{',2'}$, stabil), $K_p = \frac{0{',8'}}{1 - 0{',6'}} = 2{',0}$, sehingga $e_{ss,\text{step}} = \frac{1}{1+2} = 0{',333}$ ($33{',3}\%$). Latihan: hitung $K_p$ dan $e_{ss}$ bila penguatan digandakan menjadi $L(z) = \frac{1{',6'}}{z - 0{',6'}}$ (periksa kestabilan dulu!).</p>
  <h4>Batas Cakupan</h4>
  <p>Rumus $e_{ss} = 1/(1+K_p)$ mengasumsikan umpan balik satuan ($H=1$) dan kestabilan loop tertutup sudah diverifikasi.</p>
  <h4>Keterkaitan</h4>
  <p>Meneruskan teorema nilai akhir Bab 5E dan menjadi dasar kebutuhan aksi integral pada Bab 11; merujuk Ogata (1995) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kestabilan loop tertutup sebelum menghitung $e_{ss}$ atau menganggap sistem Tipe 0 dapat memberi galat tangga nol.</p>
  </details>
  <details>
  <summary><h3>D. Konstanta Galat Kecepatan ($K_v$) dan Percepatan ($K_a$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung galat tunak terhadap masukan landai (ramp) dan parabolik pada sistem pelacak kecepatan dan posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $K_v$ dan $K_a$ dengan memasukkan faktor periode sampling $T_s$ secara tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi masukan landai $r[k] = kT_s \Rightarrow R(z) = \frac{T_s z}{(z-1)^2}$; kemunculan faktor $1/T_s$ pada $K_v$ dan $1/T_s^2$ pada $K_a$; perbandingan Tipe 0, 1, dan 2.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$K_v = \frac{1}{T_s}\lim_{z\to 1}(z-1)L(z)$ ($\text{s}^{-1}$), sehingga $e_{ss,\text{ramp}} = \frac{1}{K_v}$ (s); $K_a = \frac{1}{T_s^2}\lim_{z\to 1}(z-1)^2 L(z)$ ($\text{s}^{-2}$), sehingga $e_{ss,\text{parab}} = \frac{1}{K_a}$ ($\text{s}^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) pastikan loop tertutup stabil; (2) tentukan tipe sistem; (3) kalikan $L(z)$ dengan $(z-1)/T_s$ untuk $K_v$ atau $(z-1)^2/T_s^2$ untuk $K_a$; (4) evaluasi limit saat $z \to 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Plant Tipe 1 $L(z) = \frac{0{',2'}}{z-1} \cdot \frac{0{',5'}}{z-0{',8'}}$ pada $T_s = 0{',1'}\text{ s}$ memberi $K_v = \frac{1}{0{',1'}}\cdot\frac{0{',1'}}{1-0{',8'}} = 5{',0'}\text{ s}^{-1}$, sehingga galat tunak terhadap landai satuan adalah $e_{ss,\text{ramp}} = 0{',20'}$. Latihan: hitung $K_v$ dan $e_{ss,\text{ramp}}$ jika $T_s = 0{',05'}\text{ s}$ dan koefisien pembilang berubah proporsional.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan gangguan beban (*load disturbance*) terpisah; prinsip serupa diterapkan pada fungsi alih $E(z)/W(z)$.</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan mengapa pengendali PI atau kompensator *lag* diperlukan untuk menurunkan galat tunak pelacakan; merujuk Nise (2019) Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $1/T_s$ pada definisi $K_v$ diskrit sehingga menghasilkan nilai galat tunak yang meleset sebesar faktor $10\times$ hingga $100\times$.</p>
  </details>
  <details>
  <summary><h3>E. Dampak Penurunan Kinerja akibat Diskretisasi dan Tunda</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan secara ringkas respons transien loop kontinu dan loop digital pada parameter pengendali yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kenaikan *overshoot* saat $T_s$ diperbesar dan memutuskan kapan parameter pengendali harus ditala ulang.</p>
  <h4>Poin bahasan</h4>
  <p>Penurunan margin fasa proporsional terhadap $\omega_c T_s/2$; kenaikan *overshoot* dan *settling time*; tanda perlunya redesign langsung di bidang-$z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator degradasi: $\Delta\phi_m \approx -\frac{\omega_c T_s}{2}\cdot\frac{180^\circ}{\pi}$ (derajat) jika hanya ZOH yang ditambahkan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) bandingkan $\%OS$ dan $t_s$ simulasi diskrit terhadap target kontinu; (2) jika $\Delta\phi_m$ melebihi $10^\circ$–$15^\circ$, perkecil $T_s$ atau beralih ke desain langsung bidang-$z$ (Bab 15).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah loop analog dengan margin fasa $50^\circ$ dan $\omega_c = 12\text{ rad/s}$ akan kehilangan sekitar $17{',2'}^\circ$ margin fasa jika dicuplik terlalu lambat pada $T_s = 0{',05'}\text{ s}$ (sisa $32{',8'}^\circ$, menyebabkan *overshoot* melonjak). Dengan menurunkan $T_s$ ke $0{',01'}\text{ s}$, kehilangan margin fasa turun menjadi hanya $3{',4'}^\circ$. Latihan: tentukan $T_s$ maksimum agar kehilangan margin fasa akibat ZOH tidak melampaui $6^\circ$ pada $\omega_c = 25\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis tunda komputasi penuh ($z^{-1}$) dan *deadtime* proses ($z^{-d}$) dikaji lengkap pada Bab 13.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan evaluatif menuju Bab 10 (pemetaan $s \to z$) dan Bab 14 (pemilihan $T_s$); merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalahkan kode perangkat lunak ketika hasil uji fisik lebih berosilasi dari simulasi kontinu padahal penyebab utamanya adalah $T_s$ terlalu besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Pemetaan Bidang-$s$ ke Bidang-$z$ (Emulasi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas metode mengonversi pengendali kontinu $C(s)$ yang telah dirancang dengan baik menjadi filter diskrit $D(z)$ yang dapat dieksekusi prosesor.</p>
  <details>
  <summary><h3>A. Metode Forward Euler dan Risiko Ketidakstabilan</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pendekatan turunan maju untuk mengganti variabel Laplace $s$ menjadi fungsi rasional dalam $z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan substitusi $s = \frac{z-1}{T_s}$ dan menjelaskan secara geometris mengapa metode ini dapat mengubah pengendali stabil menjadi tak stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi $s = (z-1)/T_s$; pemetaan setengah-bidang kiri bidang-$s$ ke daerah $\text{Re}(z) < 1$ (meluber keluar lingkaran satuan!); syarat kestabilan $T_s < -2\text{Re}(p)/|p|^2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Approksimasi *forward Euler*: $s \approx \frac{z - 1}{T_s}$, diturunkan dari $\dot{x}(kT_s) \approx \frac{x[k+1]-x[k]}{T_s}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) substitusi $s = (z-1)/T_s$ ke dalam $C(s)$; (2) sederhanakan menjadi rasio polinomial $D(z)$; (3) periksa seluruh kutub $z_i = 1 + T_s p_i$ apakah memenuhi $|z_i| < 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Filter stabil $C(s) = \frac{10}{s + 10}$ (kutub $p = -10$) didiskretkan dengan *forward Euler*: $D(z) = \frac{10T_s}{z - (1 - 10T_s)}$. Kutub tetap di dalam $|z|<1$ hanya jika $|1 - 10T_s| < 1$, yakni $T_s < 0{',2'}\text{ s}$. Pada $T_s = 0{',25'}\text{ s}$, kutub jatuh di $z = -1{',5'}$ (tak stabil!). Latihan: cari batas maksimum $T_s$ agar $C(s) = \frac{20}{s+20}$ tetap stabil dengan *forward Euler*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak disarankan untuk mendiskretkan kutub cepat pada sistem kendali industri karena rentan tidak stabil bila $T_s$ agak besar.</p>
  <h4>Keterkaitan</h4>
  <p>Berlawanan dengan *backward Euler* pada Bab 10B; merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih *forward Euler* untuk mengonversi filter *low-pass* cepat pada periode sampling moderat tanpa memeriksa syarat $|1 + T_s p| < 1$.</p>
  </details>
  <details>
  <summary><h3>B. Metode Backward Euler</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan pendekatan turunan mundur yang selalu menjaga kestabilan pengendali analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $D(z)$ menggunakan $s = \frac{z-1}{T_s z}$ dan membuktikan sifat pemetaan stabil tanpa syarat.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi $s = (z-1)/(T_s z)$; pemetaan setengah-bidang kiri ke lingkaran berpusat di $(0{',5'}, 0)$ berjari-jari $0{',5'}$ di dalam $|z|<1$; sifat teredam berlebih pada frekuensi tinggi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Aproksimasi *backward Euler*: $s \approx \frac{z - 1}{T_s z} = \frac{1 - z^{-1}}{T_s}$, berasal dari $\dot{x}(kT_s) \approx \frac{x[k]-x[k-1]}{T_s}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) substitusi $s = (1-z^{-1})/T_s$ ke dalam $C(s)$; (2) kalikan pembilang dan penyebut dengan $T_s$ hingga rapi; (3) periksa kutub $z_i = \frac{1}{1 - T_s p_i}$ yang selalu berada di dalam lingkaran satuan untuk $\text{Re}(p_i)<0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Filter $C(s) = \frac{10}{s + 10}$ dengan $T_s = 0{',1'}\text{ s}$ menjadi $D(z) = \frac{10}{\frac{1-z^{-1}}{0{',1'}} + 10} = \frac{1}{2 - z^{-1}} = \frac{0{',5'}z}{z - 0{',5'}}$. Bahkan pada $T_s = 0{',25'}\text{ s}$, kutub tetap aman di $z = 1/(1+2{',5'}) \approx 0{',286'}$. Latihan: diskretkan $C(s) = \frac{1}{s+5}$ untuk $T_s = 0{',05'}\text{ s}$ dengan *backward Euler*.</p>
  <h4>Batas Cakupan</h4>
  <p>Meski selalu stabil, akurasi frekuensi pada mendekati $\omega_s/4$ lebih rendah daripada metode Tustin (Bab 10C).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode standar untuk suku integral dan derivatif PID diskrit di Bab 11; merujuk Åström & Wittenmark (1997) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengharapkan *backward Euler* mempertahankan posisi frekuensi potong filter secara presisi ketika $f_c$ mendekati $f_s/4$.</p>
  </details>
  <details>
  <summary><h3>C. Metode Tustin (Transformasi Bilinear)</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan aturan integrasi trapesium untuk memperoleh pemetaan stabil eksak dan akurasi frekuensi terbaik tanpa *prewarping*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mendiskretkan filter atau kompensator $C(s)$ dengan substitusi Tustin dan memahami distorsi *frequency warping*.</p>
  <h4>Poin bahasan</h4>
  <p>Substitusi $s = \frac{2}{T_s}\frac{z-1}{z+1}$; pemetaan tepat seluruh setengah-bidang kiri ke dalam $|z|<1$; hubungan *frequency warping* $\omega_a = \frac{2}{T_s}\tan\!\left(\frac{\omega_d T_s}{2}\right)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Tustin: $s \approx \frac{2}{T_s}\frac{z-1}{z+1} = \frac{2}{T_s}\frac{1-z^{-1}}{1+z^{-1}}$; semua kutub di $s=\infty$ dipetakan ke nol di $z=-1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) hitung konstanta $c = 2/T_s$; (2) substitusi $s = c\frac{z-1}{z+1}$ ke dalam $C(s)$; (3) sederhanakan menjadi bentuk rasional standar $D(z)$; (4) verifikasi penguatan DC $D(1) = C(0)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Filter $C(s) = \frac{10}{s + 10}$ dengan $T_s = 0,1\text{ s}$ ($c = 20$): $D(z) = \frac{10}{20\frac{z-1}{z+1} + 10} = \frac{z+1}{3z - 1}$. Cek DC: $D(1) = 2/2 = 1,0$. Namun frekuensi potong analog $10\text{ rad/s}$ tergeser (*warped*) ke $\omega_d = \frac{2}{0,1}\arctan(10\cdot 0,05) \approx 9.273\text{ rad/s}$. Latihan: diskretkan kompensator lead $C(s) = \frac{s+2}{s+10}$ pada $T_s = 0,05\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Bila frekuensi kritis $\omega_1$ tinggi terhadap $\omega_s$, wajib ditambahkan teknik *prewarping* (Bab 10D).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi metode acuan utama untuk emulasi kompensator lead/lag (Buku 76); merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan nol di $z = -1$ yang dapat memicu osilasi *ringing* jika sinyal input mengandung energi tinggi dekat frekuensi Nyquist.</p>
  </details>
  <details>
  <summary><h3>D. Tustin dengan Frequency Prewarping</h3></summary>
  <p><strong>Catatan:</strong> Mengompensasi efek distorsi skala frekuensi metode Tustin agar respons tepat cocok pada satu frekuensi kritis $\omega_1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor skala pra-distorsi $c_{\text{pw}}$ sehingga $|D(e^{j\omega_1 T_s})| = |C(j\omega_1)|$ dan fasanya identik.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan frekuensi kritis $\omega_1$ (frekuensi potong filter, frekuensi notch, atau $\omega_c$ crossover); rumus $s = \frac{\omega_1}{\tan(\omega_1 T_s/2)}\frac{z-1}{z+1}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta *prewarping*: $c_{\text{pw}} = \frac{\omega_1}{\tan(\omega_1 T_s / 2)}$ ($\text{s}^{-1}$); untuk $\omega_1 T_s \to 0$, $c_{\text{pw}} \to 2/T_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur: (1) tentukan satu frekuensi kritis $\omega_1$ (rad/s); (2) hitung $c_{\text{pw}}$; (3) substitusi $s = c_{\text{pw}}\frac{z-1}{z+1}$ ke dalam $C(s)$; (4) verifikasi respons magnitudo dan fasa tepat pada $z = e^{j\omega_1 T_s}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk filter *notch* atau *low-pass* dengan $\omega_1 = 10\text{ rad/s}$ dan $T_s = 0,1\text{ s}$, $\omega_1 T_s / 2 = 0,5\text{ rad}$. Nilai $c_{\text{pw}} = \frac{10}{\tan(0,5)} \approx 18.305\text{ s}^{-1}$ (berbeda dari $2/T_s = 20$!). Dengan substitusi ini, respons di $\omega_1 = 10\text{ rad/s}$ tepat sama dengan filter analog aslinya. Latihan: hitung $c_{\text{pw}}$ untuk $\omega_1 = 50\text{ rad/s}$ pada $T_s = 0,02\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mampu menyamakan secara eksak pada satu frekuensi kritis $\omega_1$ (selain DC $0\text{ rad/s}$).</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan metode Tustin Bab 10C untuk filter *notch* resonansi mekanis atau kompensator lead presisi; merujuk Åström & Wittenmark (1997) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Melakukan *prewarping* dengan sudut $\omega_1 T_s/2$ dalam mode derajat alih-alih radian.</p>
  </details>
  <details>
  <summary><h3>E. Metode Matched Pole-Zero (MPZ)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan setiap kutub dan nol bidang-$s$ secara eksak dengan $z = e^{sT_s}$, lalu mencocokkan penguatan DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun $D(z)$ menggunakan prosedur lima langkah MPZ secara cepat untuk kompensator sederhana.</p>
  <h4>Poin bahasan</h4>
  <p>Pemetaan eksak kutub dan nol berhingga; penanganan nol di tak hingga menjadi $(z+1)$ (atau tidak); penyamaan penguatan DC $D(1) = C(0)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap faktor $(s+a)$ di bidang-$s$ dipetakan langsung menjadi $(z - e^{-aT_s})$ di bidang-$z$; gain skalar $K_d$ dicari dari $D(1) = C(0)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur lima langkah: (1) petakan semua kutub $p_i \to e^{p_i T_s}$; (2) petakan semua nol berhingga $z_i \to e^{z_i T_s}$; (3) untuk menjaga *strictly/biproper*, tambahkan faktor $(z+1)$ bila perlu sesuai selisih derajat; (4) cari konstanta $K_d$ sehingga $D(1)=C(0)$ (atau pada frekuensi tinggi bila ada integrator di $s=0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk kompensator lead $C(s) = 5\frac{s+2}{s+10}$ pada $T_s = 0,05\text{ s}$: nol $e^{-0,1} \approx 0.9048$, kutub $e^{-0,5} \approx 0.6065$, sehingga $D(z) = K_d \frac{z - 0.9048}{z - 0.6065}$. Dari $C(0) = 5(2/10) = 1,0$ diperoleh $K_d = \frac{1 - 0.6065}{1 - 0.9048} \approx 4.135$. Latihan: terapkan MPZ pada $C(s) = \frac{10}{s+10}$ dengan $T_s = 0,05\text{ s}$ (gunakan bentuk *modified MPZ* tanpa $(z+1)$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak cocok untuk *high-order* nonlinier; lebih efektif untuk kompensator orde-1 dan orde-2.</p>
  <h4>Keterkaitan</h4>
  <p>Alternatif ringan selain Tustin (Bab 10C) sebelum dibandingkan di Bab 10F; merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa mencocokkan penguatan DC $K_d$ setelah memetakan kutub dan nol sehingga respons tunak meleset jauh.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Kesetiaan Frekuensi Antar-Metode Emulasi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kriteria pemilihan metode emulasi yang paling sesuai berdasarkan tipe pengendali dan rasio $f_s/f_c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih metode diskretisasi paling tepat antara *forward Euler*, *backward Euler*, Tustin/*prewarping*, MPZ, dan ZOH.</p>
  <h4>Poin bahasan</h4>
  <p>Matriks keputusan berdasarkan kestabilan, akurasi fasa/magnitudo, beban hitung, dan risiko *ringing* di $z=-1$; kapan emulasi harus ditinggalkan untuk desain langsung.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sebagai aturan praktis, metode emulasi memberikan kesetiaan tinggi ketika rasio $\omega_s / \omega_c \ge 20$–$30$ (kurang dari $18^\circ$ per cuplikan di frekuensi crossover).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur seleksi: (1) untuk filter *notch*/resonansi presisi $\rightarrow$ Tustin + *prewarping*; (2) untuk kompensator lead/lag umum $\rightarrow$ Tustin atau MPZ; (3) untuk PID dasar sederhana dengan $f_s$ tinggi $\rightarrow$ *backward Euler* (atau trapesium untuk integral); (4) hindari *forward Euler* kecuali $T_s$ sangat kecil dan sudah dicek kestabilannya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada frekuensi crossover $\omega_c = 15\text{ rad/s}$ dengan $f_s = 20\text{ Hz}$ ($\omega_s \approx 125{',7'}\text{ rad/s}$), rasio $\omega_s/\omega_c \approx 8{',4}$ berada di zona rendah sehingga emulasi kehilangan keakuratan; tindakan tepat adalah menaikkan $f_s$ minimal ke $50$–$100\text{ Hz}$ atau memakai desain langsung bidang-$z$ (Bab 15). Latihan: pilih metode emulasi terbaik untuk (a) filter *notch* $40\text{ Hz}$ pada $f_s = 200\text{ Hz}$, dan (b) integrator PID murni pada $f_s = 100\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Perbandingan numerik terperinci menggunakan kurva Bode digital penuh ditunda pada tahap penulisan naskah atau perangkat simulasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 10 dan menyiapkan penerapan diskretisasi langsung pada PID diskrit (Bab 11–12); merujuk Fadali & Visioli (2020) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai satu metode emulasi secara seragam tanpa memeriksa apakah ada kutub cepat atau frekuensi *notch* kritis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: PID Diskrit Bentuk Posisional</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan algoritma PID diskrit bentuk posisional (penuh) dari bentuk kontinu, membandingkan metode aproksimasi integral dan derivatif, serta menganalisis implikasi numeriknya sebelum masuk ke bentuk kecepatan dan anti-windup.</p>
  <details>
  <summary><h3>A. Penurunan Persamaan PID Diskrit Posisional dari Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menjembatani bentuk paralel PID kontinu ke persamaan beda waktu-diskrit siap hitung pada setiap periode sampling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan PID diskrit posisional $u[k]$ dari $u(t)$ kontinu dan mengidentifikasi setiap suku proporsional, integral, dan derivatifnya.</p>
  <h4>Poin bahasan</h4>
  <p>Bentuk paralel ideal $K_p$, $K_i$, $K_d$ serta bentuk standar $K_p$, $T_i$, $T_d$; substitusi penjumlahan Riemann dan beda mundur; pemetaan ke koefisien rekursif $q_0, q_1, q_2$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bentuk kontinu paralel adalah $u(t) = K_p e(t) + K_i \int_0^t e(\tau)\,d\tau + K_d \frac{de(t)}{dt}$ dengan galat $e(t) = r(t) - y(t)$; pada bentuk standar berlaku $K_i = K_p/T_i$ dan $K_d = K_p T_d$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Dengan pendekatan integral mundur dan beda mundur pada periode $T_s$: $u[k] = K_p e[k] + K_i T_s \sum_{j=0}^{k} e[j] + K_d \frac{e[k] - e[k-1]}{T_s}$, atau dengan variabel akumulator $S[k] = S[k-1] + e[k]$ sehingga $u[k] = K_p e[k] + K_i T_s S[k] + \frac{K_d}{T_s}(e[k] - e[k-1])$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Diberikan $K_p = 2,0$, $K_i = 4,0\text{ s}^{-1}$, $K_d = 0,05\text{ s}$, $T_s = 0,02\text{ s}$, dengan $e[-1] = 0$, $e[0] = 1,0$, $e[1] = 0,6$, dan $e[2] = 0,2$. Pada $k=0$: $P=2,00$, $I=0,08$, $D=2,50$, sehingga $u[0]=4,58$. Pada $k=1$: $P=1,20$, $I=0,13$, $D=-1,00$, sehingga $u[1]=0,33$. Pada $k=2$: $P=0,40$, $I=0,14$, $D=-1,00$, sehingga $u[2]=-0,46$. Latihan: hitung $u[3]$ bila $e[3] = 0{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas teknik penalaan PID kontinu (seperti Ziegler–Nichols atau Cohen–Coon) yang sudah dibahas tuntas pada Buku 74.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil diskretisasi Bab 10 ke pengendali PID dari Buku 74 dan menjadi prasyarat bentuk kecepatan pada Bab 12; merujuk Åström & Hägglund (2006) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengalikan $K_d$ dengan $T_s$ alih-alih membaginya, atau melupakan inisialisasi $S[-1] = 0$ dan $e[-1] = 0$ saat pengendali mulai aktif.</p>
  </details>
  <details>
  <summary><h3>B. Aproksimasi Suku Integral: Mundur, Maju, dan Trapesium</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan akurasi, kestabilan, dan risiko akumulasi galat numerik dari tiga skema integrasi diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih skema integrasi diskrit yang sesuai dengan rasio $f_s/f_c$ dan menuliskan rumus rekursif suku integralnya.</p>
  <h4>Poin bahasan</h4>
  <p>Penjumlahan Riemann maju (*forward rectangular*), mundur (*backward rectangular*), dan aturan trapesium (*Tustin*); perbandingan galat pemotongan lokal dan global.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Suku integral diskrit $I[k]$ menghampiri $K_i \int_0^{kT_s} e(\tau)\,d\tau$ dalam satuan sinyal kendali; *forward* memakai $e[k-1]$, *backward* memakai $e[k]$, sedangkan trapesium memakai rata-rata $(e[k]+e[k-1])/2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tiga bentuk rekursif: (1) maju: $I[k] = I[k-1] + K_i T_s e[k-1]$; (2) mundur: $I[k] = I[k-1] + K_i T_s e[k]$; (3) trapesium: $I[k] = I[k-1] + \frac{K_i T_s}{2}(e[k] + e[k-1])$. Untuk kendali waktu-nyata, aturan trapesium memberikan orde akurasi $O(T_s^2)$ tanpa mengorbankan kestabilan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan parameter $K_i = 4,0\text{ s}^{-1}$, $T_s = 0,02\text{ s}$, $e[0]=1,0$, $e[1]=0,6$, $e[2]=0,2$, dan $I[0] = 0$ pada skema trapesium awal: diperoleh $I_{\text{trap}}[1] = 0,064$ dan $I_{\text{trap}}[2] = 0,096$, dibanding *backward* $I_{\text{back}}[1] = 0,128$ dan $I_{\text{back}}[2] = 0,144$. Latihan: bandingkan ketiga nilai bila $e[k]$ berubah linear dari $1{,}0$ menjadi $0{,}0$ dalam empat langkah.</p>
  <h4>Batas Cakupan</h4>
  <p>Integrasi numerik orde tinggi seperti Runge–Kutta tidak umum untuk PID waktu-nyata dan tidak dibahas dalam bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan metode emulasi Bab 10A–C langsung pada blok integral; merujuk Fadali & Visioli (2020) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai integrasi maju pada $T_s$ besar sehingga menimbulkan tambahan keterlambatan fasa sebesar satu periode sampling penuh.</p>
  </details>
  <details>
  <summary><h3>C. Aproksimasi Suku Derivatif dan Lonjakan Derivatif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak diferensiasi diskrit terhadap perubahan mendadak setpoint serta metode memindahkan aksi derivatif ke sinyal pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung suku derivatif diskrit dan memodifikasinya menjadi *derivative on measurement* guna mencegah *derivative kick*.</p>
  <h4>Poin bahasan</h4>
  <p>Beda mundur dua titik; fenomena *derivative kick* saat setpoint $r[k]$ berubah melompat; penguatan derau frekuensi tinggi sebanding dengan $1/T_s$; formulasi $-\frac{K_d}{T_s}(y[k]-y[k-1])$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada *derivative kick*, lonjakan $\Delta r$ sebesar $1$ unit dalam satu siklus $T_s$ memicu pulsa kendali sebesar $K_d \Delta r / T_s$ yang dapat menjenuhkan aktuator seketika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur eliminasi *derivative kick*: (1) ganti $e[k]-e[k-1]$ dengan $-(y[k]-y[k-1])$ bila $r[k]$ mengalami perubahan tangga; (2) nyatakan suku derivatif murni sebagai $D[k] = -\frac{K_d}{T_s}(y[k] - y[k-1])$; (3) catat bahwa untuk $r[k]$ konstan, responsnya identik dengan diferensiasi galat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan $K_d = 0,05\text{ s}$, $T_s = 0,02\text{ s}$, pengukuran awal $y[k-1] = y[k] = 10{,}0$, lalu setpoint melompat dari $10{,}0$ ke $15{,}0$. Diferensiasi galat menghasilkan lonjakan $D_{\text{err}} = 12,5$ unit, sedangkan *derivative on measurement* menghasilkan $D_{\text{meas}} = 0{,}0$ unit. Latihan: hitung besar lonjakan bila $T_s$ dipercepat dua kali lipat menjadi $0{,}01\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Filter *low-pass* orde-1 untuk meredam derau sensor pada suku derivatif dibahas terperinci pada Bab 12B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan sifat penguatan frekuensi tinggi pada Bab 10B dengan implementasi praktis PID di Bab 12B; merujuk Åström & Wittenmark (1997) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengaktifkan suku derivatif pada galat $e[k]$ saat pengujian tangga setpoint sehingga katup atau motor menerima hentakan arus yang tidak perlu.</p>
  </details>
  <details>
  <summary><h3>D. Representasi Fungsi Alih $D(z)$ untuk PID Posisional</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan PID diskrit dalam bentuk fungsi alih rasional bidang-$z$ agar dapat dianalisis menggunakan root locus dan kriteria kestabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengubah persamaan PID diskrit posisional menjadi fungsi alih $D(z) = U(z)/E(z)$ beserta lokasi kutub dan nolnya.</p>
  <h4>Poin bahasan</h4>
  <p>Transformasi-Z dari suku proporsional, integral mundur, dan derivatif mundur; bentuk polinomial kuadrat $q_0 + q_1 z^{-1} + q_2 z^{-2}$; interpretasi kutub di $z = 1$ dan $z = 0$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk PID dengan integral mundur dan beda mundur: $D(z) = K_p + K_i T_s \frac{1}{1 - z^{-1}} + \frac{K_d}{T_s}(1 - z^{-1}) = \frac{q_0 + q_1 z^{-1} + q_2 z^{-2}}{1 - z^{-1}}$, dengan $q_0 = K_p + K_i T_s + K_d/T_s$, $q_1 = -K_p - 2K_d/T_s$, dan $q_2 = K_d/T_s$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penurunan: (1) terapkan transformasi-Z pada masing-masing suku P, I, dan D; (2) samakan penyebut menjadi $(1 - z^{-1})$; (3) kumpulkan koefisien $z^0$, $z^{-1}$, dan $z^{-2}$; (4) kalikan pembilang dan penyebut dengan $z^2$ untuk menemukan dua nol dan dua kutub ($z=0$ dan $z=1$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $K_p=2,0$, $K_i=4,0$, $K_d=0,05$, dan $T_s=0,02\text{ s}$: $q_0 = 4,58$, $q_1 = -7,00$, dan $q_2 = 2,50$. Periksa jumlah koefisien: $q_0 + q_1 + q_2 = 0,08 = K_i T_s$. Latihan: hitung lokasi kedua nol $D(z)$ menggunakan rumus kuadrat.</p>
  <h4>Batas Cakupan</h4>
  <p>Bentuk dengan filter derivatif menghasilkan penyebut $(1 - z^{-1})(1 - p_f z^{-1})$ dan dibahas pada Bab 12B.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan langsung ke analisis kestabilan bidang-$z$ (Bab 8) dan desain root locus diskrit (Bab 15); merujuk Ogata (1995) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kutub tambahan di $z = 0$ saat memetakan diagram kutub-nol PID diskrit murni tanpa filter.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan, Keterbatasan, dan Risiko Penyimpanan Akumulator</h3></summary>
  <p><strong>Catatan:</strong> Menilai kesesuaian bentuk posisional pada aplikasi aktual sekaligus mengungkap kerentanannya terhadap *overflow* dan *windup*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi kapan PID posisional memadai dan kapan peralihan ke bentuk kecepatan mutlak diperlukan.</p>
  <h4>Poin bahasan</h4>
  <p>Kebutuhan penyimpanan akumulator $S[k]$; potensi *numerical overflow* atau kehilangan presisi pada bilangan *fixed-point*; transisi *manual-ke-otomatis* (*bumpless transfer*); ketergantungan pada saturasi aktuator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PID posisional, galat yang bertahan lama menyebabkan $|S[k]|$ tumbuh tanpa batas kecuali dibatasi secara eksplisit; hilangnya ketelitian terjadi saat nilai $e[k]$ sangat kecil dibanding $S[k]$ besar.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa kelayakan bentuk posisional: (1) pastikan tipe data memiliki rentang dinamis memadai (Bab 16); (2) terapkan *clamping* pada $S[k]$ atau beralih ke bentuk kecepatan; (3) sediakan logika inisialisasi $S[k_0] = (u_{\text{man}} - K_p e[k_0])/(K_i T_s)$ agar perpindahan manual ke otomatis bebas lonjakan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada aktuator katup $0\text{--}100\%$ dengan $K_i T_s = 0,08$, jika katup macet terbuka penuh dan galat $e[k] = +5$ bertahan selama $1000$ siklus, akumulator mencapai $S = 5000$ sehingga suku integral mencapai $I = 400$ (empat kali lipat kapasitas aktuator). Latihan: tentukan nilai inisialisasi $S[k_0]$ untuk *bumpless transfer* saat $u_{\text{man}} = 40\%$, $e[k_0] = 2$, $K_p = 2$, dan $K_i T_s = 0{,}08$.</p>
  <h4>Batas Cakupan</h4>
  <p>Solusi lengkap bentuk kecepatan, *back-calculation*, dan *clamping* anti-windup dikaji mendalam pada Bab 12.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 11 dan memotivasi langsung perancangan bentuk kecepatan di Bab 12A; merujuk Franklin, Powell, & Workman (1998) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghidupkan ulang PID posisional dari mode manual dengan mereset $S[k]$ ke nol pada titik kerja bukan nol sehingga terjadi lonjakan keluaran sesaat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: PID Diskrit Bentuk Kecepatan, Filter Derivatif, dan Anti-Windup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan bentuk inkremental (kecepatan) PID diskrit, perancangan filter *low-pass* pada suku derivatif, mekanisme anti-windup untuk mengatasi saturasi aktuator, serta prosedur *bumpless transfer*.</p>
  <details>
  <summary><h3>A. PID Diskrit Bentuk Kecepatan (Inkremental)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan perubahan sinyal kendali $\Delta u[k]$ guna menghilangkan akumulator tak terbatas dan memudahkan pembatasan laju aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan PID kecepatan dari bentuk posisional serta menghitung keluaran kumulatif $u[k]$ secara bertahap.</p>
  <h4>Poin bahasan</h4>
  <p>Selisih mundur $\Delta u[k] = u[k] - u[k-1]$; koefisien $q_0, q_1, q_2$; kesesuaian dengan aktuator inkremental (katup motoris, motor *stepper*); sifat *anti-windup* alami saat $u[k]$ dipotong.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan kecepatan: $\Delta u[k] = u[k] - u[k-1] = q_0 e[k] + q_1 e[k-1] + q_2 e[k-2]$, sehingga sinyal kendali aktual diperbarui dengan $u[k] = \text{sat}(u[k-1] + \Delta u[k], u_{\min}, u_{\max})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur implementasi: (1) hitung $\Delta u[k]$ dari tiga galat terakhir; (2) tambahkan ke nilai aktual aktuator $u[k-1]$; (3) batasi hasil di antara $[u_{\min}, u_{\max}]$; (4) simpan nilai tersaturasi tersebut sebagai $u[k-1]$ untuk siklus berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan parameter Bab 11A ($q_0=4,58$, $q_1=-7,00$, $q_2=2,50$) dengan $e[0]=1,0$, $e[1]=0,6$, $e[2]=0,2$, dan $u[1]=0,33$. Diperoleh $\Delta u[2] = 4,58(0,2) + (-7,00)(0,6) + (2,50)(1,0) = -0,78$, sehingga $u[2] = 0,33 + (-0,78) = -0,46$ (identik dengan hasil posisional Bab 11A). Latihan: hitung $\Delta u[3]$ dan $u[3]$ bila $e[3] = 0{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Apabila digunakan tanpa suku integral ($K_i = 0$), bentuk kecepatan tidak memiliki referensi absolut sehingga membutuhkan kehati-hatian terhadap *offset* titik kerja.</p>
  <h4>Keterkaitan</h4>
  <p>Memecahkan kelemahan akumulator pada Bab 11E dan menjadi dasar algoritma PLC/mikrokontroler pada Bab 17; merujuk Åström & Hägglund (2006) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa menyimpan nilai $u[k]$ setelah saturasi ke variabel $u[k-1]$, sehingga windup tetap terjadi secara terselubung.</p>
  </details>
  <details>
  <summary><h3>B. Filter Low-Pass pada Suku Derivatif</h3></summary>
  <p><strong>Catatan:</strong> Merancang filter orde-1 agar suku derivatif tidak menguatkan derau pengukuran frekuensi tinggi pada aplikasi mekanik dan proses nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan persamaan rekursif suku derivatif terfilter dengan parameter $N$ serta memeriksa kestabilan koefisien filternya.</p>
  <h4>Poin bahasan</h4>
  <p>Faktor filter derivatif $N$ (lazimnya $N = 8\text{--}20$); bentuk kontinu $D(s) = \frac{K_p T_d s}{1 + (T_d/N)s}$; diskretisasi *backward Euler* pada *derivative on measurement*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Konstanta waktu filter adalah $T_f = T_d / N$ (s). Dengan diskretisasi *backward Euler* pada pengukuran $y[k]$, suku derivatif terfilter bernilai $D[k] = \frac{T_d}{T_d + N T_s} D[k-1] - \frac{K_p T_d N}{T_d + N T_s}(y[k] - y[k-1])$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain: (1) tentukan $T_d$ dari penalaan; (2) pilih $N$ antara $8$ dan $20$ (semakin kecil $N$, semakin kuat peredaman derau namun semakin besar kelambatan fasa); (3) hitung $\alpha = T_d / (T_d + N T_s)$ dan pastikan $0 < \alpha < 1$; (4) evaluasi penguatan maksimum derivatif sebesar $K_p N$ terhadap batas derau ADC.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $K_p = 2,0$, $T_d = 0,20\text{ s}$, $N = 10$, dan $T_s = 0,02\text{ s}$: diperoleh $T_f = 0,020\text{ s}$, koefisien rekursif $\alpha = 0,500$, dan pengali beda pengukuran $\beta = 10,00$. Jika pengukuran $y[k]$ naik $0{,}1$ unit dari $y[k-1]$ saat $D[k-1]=0$, maka $D[k] = -1,000$. Latihan: hitung nilai $\alpha$ baru bila $N$ diturunkan menjadi $5$.</p>
  <h4>Batas Cakupan</h4>
  <p>Filter *moving average* atau Butterworth multi-orde untuk pra-pemrosesan sinyal sensor berada di luar fokus bab ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menyempurnakan Bab 11C dan menurunkan beban amplifikasi derau sebelum dibahas pada kuantisasi Bab 16; merujuk Åström & Wittenmark (1997) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $N$ terlalu besar (misalnya $N = 100$) pada sinyal sensor berderau sehingga arus motor atau posisi katup bergetar terus-menerus.</p>
  </details>
  <details>
  <summary><h3>C. Fenomena Integrator Windup dan Skema Clamping</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak kejenuhan aktuator terhadap akumulator integral dan menerapkan *conditional integration* (*clamping*) sebagai mitigasi pertama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali gejala *integrator windup* pada kurva respons langkah dan merancang logika *clamping* bersyarat.</p>
  <h4>Poin bahasan</h4>
  <p>Saturasi aktuator $[u_{\min}, u_{\max}]$; *overshoot* ekstrem dan pemulihan lambat; aturan *conditional integration* (bekukan integrasi saat keluaran jenuh dan galat mendorong makin jenuh).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Saat $u_{\text{raw}}[k] \neq u_{\text{sat}}[k]$ dan tanda galat sama dengan tanda kejenuhan ($e[k] \cdot (u_{\text{raw}}[k] - u_{\text{sat}}[k]) > 0$), integrasi dihentikan sementara ($I[k] = I[k-1]$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur *clamping*: (1) hitung $u_{\text{raw}} = P[k] + I[k-1] + K_i T_s e[k] + D[k]$; (2) tentukan $u_{\text{sat}} = \text{sat}(u_{\text{raw}}, u_{\min}, u_{\max})$; (3) perbarui $I[k]$ hanya jika tidak jenuh atau jika tanda $e[k]$ berlawanan arah dengan kejenuhan sehingga membantu keluar dari saturasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pemanas berdaya $0\text{--}100\%$ mengalami $u_{\text{raw}} = 120\%$ saat galat $e[k] = +15\,^\circ\text{C}$. Karena $u_{\text{raw}} > u_{\max}$ dan $e[k] > 0$, *clamping* membekukan $I[k]$. Begitu suhu melewati setpoint sehingga $e[k] = -1\,^\circ\text{C}$, integrasi langsung diaktifkan kembali untuk menurunkan daya secara halus. Latihan: tuliskan pseudokode kondisi *clamping* untuk batas bawah $u_{\min} = 0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema ini berlaku untuk saturasi amplitudo; saturasi laju perubahan (*rate limiter*) ditangani serupa dengan memeriksa selisih $|\Delta u[k]|$ terhadap batas $\Delta u_{\max}$.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan langsung dengan metode *back-calculation* pada Bab 12D; merujuk Åström & Hägglund (2006) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghentikan integrasi hanya berdasarkan syarat $u_{\text{raw}} > u_{\max}$ tanpa memeriksa tanda $e[k]$, sehingga pengendali terkunci di saturasi ketika galat sudah berbalik arah.</p>
  </details>
  <details>
  <summary><h3>D. Anti-Windup Back-Calculation (Tracking)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan umpan balik selisih saturasi $u_{\text{sat}} - u_{\text{raw}}$ untuk menjaga akumulator integral selalu selaras dengan kondisi fisik aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koreksi *back-calculation* dan memilih konstanta waktu pelacakan $T_t$ sesuai konstanta waktu integral dan derivatif.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal pelacakan $e_s[k] = u_{\text{sat}}[k] - u_{\text{raw}}[k]$; penguatan pelacakan $K_b = 1/T_t$; perbandingan kehalusan transisi dengan *clamping*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan pembaruan integral *back-calculation*: $I[k] = I[k-1] + K_i T_s e[k] + K_b T_s (u_{\text{sat}}[k] - u_{\text{raw}}[k])$, dengan aturan praktis Åström & Hägglund $T_t \approx \sqrt{T_i T_d}$ untuk PID atau $T_t \approx T_i$ untuk PI.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) hitung $u_{\text{raw}}[k]$; (2) potong ke $[u_{\min}, u_{\max}]$ menjadi $u_{\text{sat}}[k]$; (3) hitung selisih $e_s[k] = u_{\text{sat}}[k] - u_{\text{raw}}[k]$; (4) tambahkan suku koreksi $K_b T_s e_s[k]$ ke akumulator integral untuk siklus berikutnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $u_{\text{raw}} = 125\%$, $u_{\max} = 100\%$, $K_b = 2,0\text{ s}^{-1}$ ($T_t = 0{,}5\text{ s}$), dan $T_s = 0,02\text{ s}$, koreksi anti-windup per siklus adalah $K_b T_s (u_{\max} - u_{\text{raw}}) = -1,00\%$. Koreksi negatif ini langsung menekan pertumbuhan berlebih akumulator integral selama aktuator jenuh. Latihan: hitung nilai $T_t$ rekomendasi untuk pengendali PID dengan $T_i = 4{,}0\text{ s}$ dan $T_d = 0{,}25\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan $T_t$ terlalu kecil (mendekati $T_s$) dapat menimbulkan osilasi numerik pada akumulator; batas aman $T_t \ge 5 T_s$ wajib dipenuhi.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi Bab 12C dan diterapkan pada studi kasus motor DC (Bab 18B) serta katup termal (Bab 18D); merujuk Franklin, Powell, & Emami-Naeini (2020) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tanda negatif pada $(u_{\text{sat}} - u_{\text{raw}})$ sehingga koreksi justru memperparah windup.</p>
  </details>
  <details>
  <summary><h3>E. Bumpless Transfer dan Pembobotan Setpoint</h3></summary>
  <p><strong>Catatan:</strong> Menjamin perpindahan mulus antara mode manual–otomatis maupun pergantian parameter PID tanpa kejutan mekanik pada aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan mode *tracking* untuk *bumpless transfer* serta formula pembobotan setpoint $b$ pada suku proporsional.</p>
  <h4>Poin bahasan</h4>
  <p>Perpindahan mode manual ke otomatis; pelacakan keluaran manual oleh akumulator integral; bobot setpoint $b \in [0, 1]$ pada $P[k] = K_p(b\,r[k] - y[k])$ (struktur 2-DOF sederhana).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada PID dua derajat kebebasan (2-DOF), suku proporsional ditulis $P[k] = K_p(b\,r[k] - y[k])$ dan derivatif $D[k]$ menggunakan $-y[k]$; pada mode manual, akumulator disetel ke $I[k] = u_{\text{man}}[k] - K_p(b\,r[k] - y[k])$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah *bumpless transfer*: (1) saat mode manual aktif, perbarui $I[k]$ setiap siklus agar $P[k] + I[k] = u_{\text{man}}[k]$ dan setel $D[k] = 0$; (2) ketika operator beralih ke otomatis, sinyal kendali awal tepat sama dengan $u_{\text{man}}[k]$ tanpa lompatan; (3) terapkan $b < 1$ (misalnya $b = 0{',5'}$) untuk meredam *overshoot* akibat perubahan setpoint.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat mode manual, keluaran $u_{\text{man}} = 35\%$, $r = 50\,^\circ\text{C}$, $y = 48\,^\circ\text{C}$, $K_p = 3\,\%/^\circ\text{C}$, dan $b = 0{,}5$. Suku proporsional bernilai $P = 3(0{,}5 \cdot 50 - 48) = -69\%$, sehingga pelacakan menyetel $I = 35 - (-69) = 104\%$. Pada saat perpindahan ke otomatis, $u = P + I = 35\%$ secara persis. Latihan: hitung nilai $I$ saat $b = 1{,}0$ dan bandingkan risiko kejutannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Skema *gain scheduling* kompleks multi-titik operasi berada di luar fokus buku ini dan disinggung singkat pada Buku 78 dan Buku 80.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 12 dan menjadi prosedur standar saat *commissioning* di Bab 19A; merujuk Åström & Hägglund (2006) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan akumulator bernilai usang dari sesi otomatis sebelumnya ketika kembali dari mode manual.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Penanganan Tunda Waktu (Time Delay) dan Deadtime</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pemodelan tunda waktu murni (bulat maupun pecahan periode sampling) di bidang-$z$, dampaknya terhadap margin fasa, serta prinsip kompensasi *Smith Predictor* diskrit.</p>
  <details>
  <summary><h3>A. Tunda Waktu Bulat sebagai Faktor $z^{-d}$</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan waktu mati transportasi atau latensi komputasi kelipatan bulat periode sampling dalam fungsi alih diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan model diskrit plant bertunda bulat $\theta = dT_s$ dan mengidentifikasi tambahan kutub di titik asal bidang-$z$.</p>
  <h4>Poin bahasan</h4>
  <p>Tunda murni $e^{-\theta s}$; pemetaan eksak $e^{-dT_s s} \to z^{-d}$; penambahan $d$ kutub di $z = 0$; keterbatasan tunda komputasi satu siklus $z^{-1}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Bila tunda waktu kontinu memenuhi $\theta = dT_s$ dengan $d \in \mathbb{Z}^+$, transformasi-Z dari plant tertunda adalah $G_d(z) = z^{-d} G(z)$, yang berarti persamaan beda memiliki pergeseran masukan $u[k-d]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) identifikasi total tunda fisik transportasi $\theta_p$ dan tunda komputasi $t_c$; (2) hitung $d = \theta / T_s$; (3) kalikan fungsi alih ZOH plant tanpa tunda $G(z)$ dengan faktor $z^{-d}$; (4) evaluasi dampak penurunan margin fasa pada frekuensi *crossover* $\omega_c$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ban berjalan memiliki tunda transportasi $\theta = 0,25\text{ s}$ dan dicuplik pada $T_s = 0,05\text{ s}$, sehingga $d = 4$. Fungsi alih diskrit menjadi $G_d(z) = z^{-4} G(z)$, menambahkan $5$ kutub di $z=0$. Pada $\omega_c = 1,5\text{ rad/s}$, tunda ini mengurangi margin fasa sebesar $\Delta\phi = \omega_c \theta = 21,5^\circ$. Latihan: hitung besar kehilangan margin fasa bila panjang ban berjalan digandakan.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku eksak untuk tunda konstan kelipatan bulat $T_s$; tunda pecahan dibahas pada Bab 13B.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemodelan ZOH (Bab 3) dengan analisis margin fasa (Bab 14); merujuk Ogata (1995) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus faktor $z^{-d}$ saat mendesain pengendali atau melupakan tunda komputasi $t_c$ yang hampir setara satu periode $T_s$.</p>
  </details>
  <details>
  <summary><h3>B. Tunda Pecahan Periode Sampling (Modified Z-Transform)</h3></summary>
  <p><strong>Catatan:</strong> Menangani kasus umum ketika tunda fisik bukan kelipatan bulat $T_s$ melalui konsep transformasi-Z termodifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menguraikan tunda pecahan $\theta = dT_s + \varepsilon$ dan menuliskan fungsi alih diskrit ZOH orde-1 yang eksak.</p>
  <h4>Poin bahasan</h4>
  <p>Pemisahan bagian bulat $d$ dan sisa pecahan $\varepsilon = (1-m)T_s$ dengan $m \in (0, 1)$; respons langkah ZOH tergeser; penambahan satu nol di bidang-$z$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika $\theta = dT_s + (1 - m)T_s$ dengan $0 < m < 1$, maka untuk plant orde-1 $G_p(s) = \frac{K}{\tau s + 1}$ berlaku $G(z) = K z^{-(d+1)} \frac{(1 - e^{-mT_s/\tau})z + (e^{-mT_s/\tau} - e^{-T_s/\tau})}{z - e^{-T_s/\tau}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pemetaan: (1) hitung $d = \lfloor \theta / T_s \rfloor$; (2) hitung $m = 1 - (\theta - dT_s)/T_s$; (3) substitusi nilai $m$ ke rumus respons ZOH termodifikasi; (4) verifikasi bahwa ketika $m \to 1$, nol berada di $z=0$ dan kembali ke kasus tunda bulat.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $\theta = 0,27\text{ s}$ dan $T_s = 0,05\text{ s}$: diperoleh $d = 5$ dan $m = 1 - (0,02/0,05) = 0,6$. Dengan $\tau = 0{,}5\text{ s}$ dan $K = 1$, $e^{-mT_s/\tau} = 0,9418$ dan $e^{-T_s/\tau} = 0,9048$. Latihan: tuliskan pembilang eksak $G(z)$ dan periksa penguatan DC $G(1) = 1{,}0$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan tabel lengkap *modified Z-transform* untuk orde tinggi dihindari agar fokus tetap pada penerapan sistem mekanik/proses orde-1 dan orde-2.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas hasil ZOH Bab 3C–D dan menjadi dasar kompensasi akurat pada Bab 13D; merujuk Franklin, Powell, & Workman (1998) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Membulatkan paksa $\theta$ ke kelipatan $T_s$ terdekat saat $\theta/T_s$ kecil (misalnya $1{',4'}$ dibulatkan menjadi $1$), yang menyebabkan galat fasa besar di dekat $\omega_c$.</p>
  </details>
  <details>
  <summary><h3>C. Dampak Tunda terhadap Kestabilan dan Batas Margin Fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan margin fasa dan batas penguatan maksimum akibat tunda fisik, tunda ZOH, dan tunda komputasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan margin fasa total dari ketiga sumber tunda serta menentukan batas atas $\omega_c$ yang aman.</p>
  <h4>Poin bahasan</h4>
  <p>Tunda murni $\theta_p$; tunda efektif ZOH sebesar $T_s/2$; tunda eksekusi komputasi $t_c \le T_s$; batas praktik rasio $\theta/\tau$ terhadap penurunan performa PID.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Total kehilangan fasa pada frekuensi *crossover* $\omega_c$ (rad/s) adalah $\Delta\phi_{\text{tot}} \approx \omega_c (\theta_p + T_s/2 + t_c)$ dalam radian, atau dikalikan $180/\pi$ dalam derajat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah evaluasi batas aman: (1) tetapkan cadangan margin fasa target $PM_{\text{des}} \ge 45^\circ$; (2) hitung $\Delta\phi_{\text{tot}}$ pada $\omega_c$ rencana; (3) pastikan $PM_{\text{kontinu}} - \Delta\phi_{\text{tot}} \ge PM_{\text{des}}$; (4) jika gagal, turunkan $\omega_c$, percepat $T_s$, atau terapkan *Smith Predictor*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem memiliki $\omega_c = 1,5\text{ rad/s}$, tunda transportasi $\theta_p = 0,25\text{ s}$, $T_s = 0,05\text{ s}$, dan tunda komputasi $t_c = 0{,}01\text{ s}$. Kehilangan fasa: tunda fisik $21,5^\circ$, ZOH $2,1^\circ$, dan komputasi $0,9^\circ$, sehingga total $\Delta\phi_{\text{tot}} = 24,5^\circ$. Latihan: tentukan $\omega_c$ maksimum agar total kehilangan fasa tidak melampaui $15^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas batas analitik *Bode sensitivity integral* untuk sistem non-minimum fasa secara mendalam.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari pemilihan $T_s$ pada Bab 14B–C dan kriteria *commissioning* Bab 19; merujuk Åström & Wittenmark (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya memperhitungkan tunda transportasi sensor dan lupa menjumlahkan tunda ZOH $T_s/2$ serta waktu komputasi $t_c$.</p>
  </details>
  <details>
  <summary><h3>D. Pengantar Smith Predictor Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep menghilangkan faktor tunda $z^{-d}$ dari persamaan karakteristik loop tertutup menggunakan model internal plant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menggambar diagram blok *Smith Predictor* diskrit dan menurunkan fungsi alih loop tertutup idealnya.</p>
  <h4>Poin bahasan</h4>
  <p>Model plant tanpa tunda $\hat{G}(z)$ dan model tunda $z^{-\hat{d}}$; struktur umpan balik dalam dan luar; syarat akurasi model terhadap gangguan beban.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika model eksak ($\hat{G}(z) = G(z)$ dan $\hat{d} = d$), fungsi alih loop tertutup menjadi $T(z) = \frac{D(z)G(z)}{1 + D(z)G(z)} z^{-d}$, sehingga akar persamaan karakteristik bebas dari faktor $z^{-d}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan konseptual: (1) rancang pengendali $D(z)$ seolah-olah tidak ada tunda; (2) bentuk cabang koreksi internal $\hat{G}(z)(1 - z^{-\hat{d}})$ paralel terhadap pengendali; (3) uji ketahanan (*robustness*) ketika $\hat{d}$ bergeser $\pm 1$ siklus dari $d$ sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada proses pencampuran cairan dengan $\tau = 2{,}0\text{ s}$, $\theta = 5{,}0\text{ s}$, dan $T_s = 0{,}5\text{ s}$ ($d = 10$), pengendali PID biasa terpaksa sangat lambat karena rasio $\theta/\tau = 2{,}5$. Dengan *Smith Predictor* diskrit, pengendali dapat dirancang menggunakan model $\hat{G}(z)$ tanpa $z^{-10}$ sehingga respons terhadap perubahan setpoint tetap cepat sementara keluaran hanya bergeser $10$ siklus. Latihan: tuliskan sinyal galat umpan balik ke $D(z)$ saat $\hat{d} \neq d$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengembangan *Smith Predictor* adaptif atau kendali prediktif berbasis model (MPC) untuk plant tak stabil dialihkan ke Buku 80.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas teori kompensasi untuk plant bertunda dominan yang sulit diselesaikan PID biasa (Bab 12); merujuk Fadali & Visioli (2020) Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan *Smith Predictor* pada plant berintegrator atau tak stabil tanpa modifikasi struktur sehingga galat model memicu ketidakstabilan.</p>
  </details>
  <details>
  <summary><h3>E. Tunda Bervariasi (Jitter) dan Penyangga Waktu Deterministik</h3></summary>
  <p><strong>Catatan:</strong> Membahas efek variasi waktu pencuplikan atau komunikasi (*jitter*) terhadap kestabilan serta cara meredamnya di level sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tunda tetap dan *jitter* serta menerapkan pola penyangga keluaran berbasis timer perangkat keras.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi *jitter* pencuplikan dan aktuasi; degradasi konsistensi koefisien diskrit ketika $T_s$ berfluktuasi; teknik *double-buffering* / pembaruan keluaran sinkron di awal siklus berikutnya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika periode aktual $T_k = T_s + \delta_k$, variasi acak $\delta_k$ menimbulkan kesalahan pemetaan kutub; dengan pembaruan keluaran sinkron, tunda dikunci konstan menjadi tepat satu periode $T_s$ ($z^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur mitigasi: (1) ukur waktu eksekusi terburuk (*worst-case execution time*, WCET) algoritma; (2) tahan nilai $u[k]$ di register penyangga lalu kirim ke DAC tepat pada tepi timer siklus berikutnya; (3) perhitungkan tambahan tunda konstan $z^{-1}$ tersebut secara eksplisit dalam desain $D(z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika waktu komputasi bervariasi antara $0{',1'}\text{ ms}$ hingga $0{',6'}\text{ ms}$ pada loop $T_s = 1{',0'}\text{ ms}$, pengiriman langsung ke DAC menimbulkan *jitter* $0{',5'}\text{ ms}$. Dengan menahan keluaran hingga tepat $t = (k+1)T_s$, *jitter* turun mendekati nol dengan konsekuensi tunda tetap $1{',0'}\text{ ms}$ yang sudah diketahui sejak awal desain. Latihan: hitung tambahan kehilangan fasa akibat tunda $1{',0'}\text{ ms}$ tersebut pada $\omega_c = 10\text{ rad/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Implementasi teknis interupsi timer atau RTOS berada pada rumpun Sistem Tertanam dan Mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 13A dengan disiplin *sample–compute–output* pada Bab 17A; merujuk Åström & Wittenmark (1997) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan *jitter* komunikasi jaringan lapangan (misalnya pada kontrol jarak jauh) lalu mengasumsikan $T_s$ benar-benar tetap.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pemilihan Periode Sampling $T_s$ dan Kompromi Rekayasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyintesis berbagai aturan praktis dan kendala fisik dalam menetapkan periode sampling $T_s$—menyeimbangkan kesetiaan respons dinamis terhadap risiko sensitivitas numerik dan beban komputasi.</p>
  <details>
  <summary><h3>A. Pemilihan $T_s$ Berdasarkan Waktu Naik dan Konstanta Waktu</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan target waktu naik $t_r$ atau konstanta waktu dominan $\tau$ sebagai patokan awal pemilihan periode sampling.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan rentang awal $T_s$ yang rasional untuk sistem orde-1 dan orde-2 langsung dari spesifikasi domain waktu.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan praktis $\tau/10 \le T_s \le \tau/5$ untuk orde-1; aturan $t_r/20 \le T_s \le t_r/10$ untuk sistem berosilasi atau orde-2; konsistensi terhadap jumlah cuplikan selama fase transien.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rentang awal berbasis waktu naik target $t_r$ (s) adalah $N_r = t_r / T_s \in [10, 20]$ cuplikan; untuk plant orde-1 dengan konstanta waktu $\tau$ (s), lazimnya dipakai $5 \le \tau / T_s \le 10$ (atau lebih rapat bila gangguan cepat).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi: (1) identifikasi spesifikasi target $t_r$ (waktu naik $10\%\text{--}90\%$) atau $\tau$ dominan plant; (2) hitung rentang $T_s$ dari kedua aturan; (3) bulatkan ke nilai standar kelipatan timer (misalnya $1, 2, 5, 10, 20, 50, 100\text{ ms}$); (4) lanjutkan verifikasi dengan kriteria frekuensi pada Bab 14B.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aktuator dengan waktu naik target $t_r = 0,2\text{ s}$ dan konstanta waktu plant $\tau = 0,5\text{ s}$: aturan waktu naik menyarankan $T_s \in [0,010, 0,020]\text{ s}$ ($10\text{--}20\text{ ms}$), sedangkan aturan $\tau$ memberi $T_s \in [0,05, 0,10]\text{ s}$ ($50\text{--}100\text{ ms}$). Pilihan konservatif diambil dari nilai lebih kecil, yakni $T_s = 10\text{ ms}$ atau $20\text{ ms}$. Latihan: tentukan rentang $T_s$ untuk oven termal dengan $\tau = 120\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan frekuensi resonansi struktural atau batas beban prosesor yang dibahas pada Bab 14B–D.</p>
  <h4>Keterkaitan</h4>
  <p>Memformalkan estimasi awal Bab 1E dan menjadi input bagi Bab 14B–E; merujuk Franklin, Powell, & Workman (1998) Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih $T_s$ berdasarkan $\tau$ loop terbuka yang lambat padahal spesifikasi loop tertutup menuntut respons $5$ kali lebih cepat.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan $T_s$ Berdasarkan Bandwidth Loop Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan frekuensi sampling minimum dari bandwidth loop tertutup $\omega_b$ agar kehilangan margin fasa akibat ZOH tetap kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $f_s$ dan $T_s$ dari $\omega_b$ maupun frekuensi *crossover* $\omega_c$ menggunakan aturan faktor $20\text{--}40$.</p>
  <h4>Poin bahasan</h4>
  <p>Perbedaan ambang Nyquist ($2 f_{\max}$) versus ambang kendali ($20\text{--}40 \times f_b$); hubungan $\omega_s/\omega_b$ terhadap kelambatan fasa ZOH sebesar $180^\circ (\omega_c/\omega_s)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menjaga penurunan margin fasa ZOH di bawah $5^\circ\text{--}18^\circ$, aturan industri menetapkan $\omega_s = (20\text{--}40)\,\omega_b$ atau $f_s = (20\text{--}40)\,f_b$ dengan $f_b = \omega_b/(2\pi)$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur perhitungan: (1) tentukan bandwidth loop tertutup target $\omega_b$ (rad/s); (2) hitung $f_b = \omega_b/(2\pi)$; (3) kalikan dengan faktor $20$ (batas bawah) dan $40$ (batas nyaman) untuk memperoleh rentang $f_s$; (4) periksa kehilangan fasa ZOH $\Delta\phi_{\text{ZOH}} = \frac{\omega_c T_s}{2}\cdot\frac{180^\circ}{\pi}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sistem servo memiliki target bandwidth $\omega_b = 5,0\text{ rad/s}$ ($f_b \approx 0,80\text{ Hz}$). Aturan faktor $20\text{--}40$ menghasilkan $f_s \in [15,9, 31,8]\text{ Hz}$, yaitu $T_s \in [31,4, 62,8]\text{ ms}$. Jika dipilih $T_s = 50\text{ ms}$ ($f_s = 20\text{ Hz}$), kehilangan fasa ZOH pada $\omega_c = 5\text{ rad/s}$ adalah $7,2^\circ$. Latihan: hitung batas atas $T_s$ jika penurunan fasa ZOH dibatasi maksimum $5^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak berlaku untuk sinyal referensi acak dengan spektrum sangat lebar di atas $\omega_b$; diperlukan penyesuaian filter anti-aliasing.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi teorema Nyquist (Bab 2C) dan analisis tunda ZOH (Bab 13C); merujuk Åström & Wittenmark (1997) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencuplik tepat pada $2 f_b$ (batas Nyquist teori informasi) sehingga kendali kehilangan margin fasa sebesar $90^\circ$ dan menjadi tidak stabil.</p>
  </details>
  <details>
  <summary><h3>C. Mengapa Terlalu Cepat Juga Merugikan</h3></summary>
  <p><strong>Catatan:</strong> Mengungkap biaya teknis dari pemilihan $T_s$ yang terlalu kecil terhadap pengelompokan kutub di sekitar $z=1$, sensitivitas kuantisasi, dan beban CPU.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan empat risiko *oversampling* ekstrem pada implementasi kendali digital dan mengenali gejalanya.</p>
  <h4>Poin bahasan</h4>
  <p>Penumpukan kutub $e^{-aT_s} \to 1$ saat $T_s \to 0$; pembengkakan suku derivatif $K_d/T_s$; hilangnya resolusi perbedaan kecil $y[k]-y[k-1]$ di ADC; kenaikan beban CPU dan konsumsi daya.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketika $a T_s \ll 1$, nilai kutub $z = e^{-aT_s} \approx 1 - aT_s$ berada sangat dekat dengan lingkaran satuan $|z|=1$, sehingga galat pembulatan kecil pada koefisien berpotensi mendorong kutub keluar lingkaran satuan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji kewajaran batas bawah $T_s$: (1) periksa apakah $a T_s \ge 0{',01'}$ untuk kutub paling lambat plant; (2) periksa rasio derau kuantisasi terhadap resolusi diferensial $K_d \Delta_y / T_s$; (3) verifikasi bahwa beban eksekusi $t_c / T_s$ tidak melebihi anggaran CPU (lazimnya $\le 50\text{--}70\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan kutub lambat plant termal $a = 0{,}01\text{ s}^{-1}$ ($	au = 100\text{ s}$). Jika dicuplik terlalu cepat pada $T_s = 0{,}001\text{ s}$ ($1\text{ kHz}$), maka $z = e^{-0{,}00001} \approx 0{,}999990$, membutuhkan presisi koefisien melampaui format *single-precision* bila dikombinasikan dengan kutub cepat. Sementara jika $T_s = 1\text{ s}$, $z \approx 0{,}9900$ jauh lebih aman secara numerik. Latihan: hitung besar lonjakan akibat $1\text{ LSB}$ derau ADC sebesar $0{,}01\,^\circ\text{C}$ pada $K_d = 5$ bila $T_s = 0{,}01\text{ s}$ vs $T_s = 1{,}0\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis panjang kata *fixed-point* dan standar *floating-point* dibahas lengkap pada Bab 16.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan keputusan pemilihan $T_s$ dengan Bab 16B–D (sensitivitas koefisien dan *limit cycle*); merujuk Fadali & Visioli (2020) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Beranggapan bahwa semakin tinggi $f_s$ (misalnya $10\text{ kHz}$ untuk sistem suhu), kualitas kendali otomatis selalu semakin baik.</p>
  </details>
  <details>
  <summary><h3>D. Pengaruh Sensor, Filter Anti-Aliasing, dan Aktuator terhadap $T_s$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana kendala fisik perangkat keras membatasi pemilihan periode sampling dari sisi bawah maupun atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun batas fisik $T_s$ dari *update rate* sensor, *cutoff* filter anti-aliasing, serta kecepatan aktuator.</p>
  <h4>Poin bahasan</h4>
  <p>Laju pembaruan maksimum sensor digital (misalnya sensor suhu lambat $1\text{ Hz}$); kesesuaian *cutoff* filter anti-aliasing $f_{\text{aa}} \le f_s/5\text{--}f_s/10$; batas *slew rate* dan frekuensi PWM aktuator.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Filter anti-aliasing analog orde-1 atau orde-2 umumnya dipilih dengan frekuensi potong $f_{\text{aa}} \approx f_s / 10$ agar redaman di frekuensi Nyquist $f_s/2$ memadai tanpa menambah keterlambatan fasa berlebihan di $\omega_b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pengecekan perangkat keras: (1) pastikan $T_s \ge T_{\text{sensor}}$ (waktu konversi/pembaruan sensor); (2) pastikan frekuensi potong filter anti-aliasing tidak terlalu dekat dengan $\omega_b$ (jaga $f_{\text{aa}} \ge 5 f_b$); (3) cocokkan $T_s$ terhadap kemampuan respons aktuator mekanik atau periode *cycle* pemanas.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor suhu digital memiliki waktu konversi internal $T_{\text{sensor}} = 750\text{ ms}$. Menjalankan loop PID pada $T_s = 100\text{ ms}$ hanya membaca nilai basi tujuh kali berturut-turut sehingga derivatif berdenyut tidak teratur setiap $8$ siklus. Solusinya adalah menyelaraskan $T_s \ge 1{',0'}\text{ s}$. Latihan: tentukan rentang $f_{\text{aa}}$ yang cocok jika $f_b = 2\text{ Hz}$ dan $f_s = 50\text{ Hz}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemilihan komponen sensor dan filter aktif spesifik tidak dibahas di buku ini (lihat rumpun Instrumentasi / Elektronika).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 2E (filter anti-aliasing) ke dalam batasan nyata pemilihan $T_s$; merujuk Franklin, Powell, & Workman (1998) Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Membaca sensor lambat jauh lebih cepat dari laju pembaruannya sehingga muncul pola tangga pada sinyal pengukuran.</p>
  </details>
  <details>
  <summary><h3>E. Matriks Keputusan Pemilihan $T_s$ Lintas Kelas Plant</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan acuan praktis pemilihan periode sampling untuk beragam aplikasi teknik mesin dan proses industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan matriks komparasi $T_s$ pada sistem termal, aliran/tekanan, posisi motor, dan kendali arus/torsi cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang tipikal $T_s$ untuk kendali suhu, level/aliran, pneumatik/hidraulik, posisi servo mekanik, dan arus motor; prosedur iterasi penentuan akhir.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Matriks klasifikasi memakai hubungan antara waktu naik dominan $t_r$, bandwidth target $f_b$, dan batas eksekusi perangkat keras (PLC vs mikrokontroler/DSP).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur iterasi akhir: (1) tentukan kelas aplikasi pada matriks; (2) periksa batas $f_s = (20\text{--}40)f_b$; (3) periksa rasio $\theta/T_s$, $aT_s$, dan anggaran waktu CPU; (4) dokumentasikan alasan teknis pemilihan $T_s$ final sebelum masuk ke tahap desain $D(z)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Rentang acuan tipikal: suhu/termal $T_s = 0{',5'}\text{--}10\text{ s}$ ($f_s = 0{',1'}\text{--}2\text{ Hz}$); level/aliran/tekanan $T_s = 0{',1'}\text{--}1{',0'}\text{ s}$; posisi servo mekanik $T_s = 1\text{--}10\text{ ms}$; arus/torsi motor listrik $T_s = 50\text{--}200\,\mu\text{s}$. Latihan: petakan dua sistem baru—kendali kelembapan ruang uji dan suspensi aktif kendaraan—ke rentang $T_s$ dan jenis pengendali yang sesuai.</p>
  <h4>Batas Cakupan</h4>
  <p>Rentang ini bersifat pedoman awal rekayasa dan wajib divalidasi kembali lewat model plant spesifik.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 14 dan langsung dipakai dalam pemilihan $T_s$ pada studi kasus Bab 18; merujuk Åström & Hägglund (2006) Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyalin mentah nilai $T_s$ dari satu jenis mesin ke mesin lain tanpa memeriksa ulang waktu naik dan *bandwidth* masing-masing.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Desain Langsung dan Root Locus di Bidang-$z$</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan perancangan pengendali secara langsung di bidang-$z$—tanpa melalui emulasi bidang-$s$—untuk kasus ketika rasio $f_s/f_b$ rendah atau respons spesifik waktu-diskrit diperlukan.</p>
  <details>
  <summary><h3>A. Kapan Desain Langsung Mengungguli Emulasi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off antara emulasi $s \to z$ dan desain langsung menggunakan model plant terdiskretisasi $G(z)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kondisi spesifik ketika desain langsung bidang-$z$ wajib dipilih daripada emulasi PID/lead-lag.</p>
  <h4>Poin bahasan</h4>
  <p>Batas rasio $\omega_s / \omega_c < 15\text{--}20$; kehadiran tunda murni $z^{-d}$ yang dominan; pemanfaatan respons *deadbeat* khas waktu-diskrit.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Desain langsung menggunakan fungsi alih plant ZOH eksak $G(z)$ untuk membentuk $T(z) = \frac{D(z)G(z)}{1 + D(z)G(z)}$ langsung di dalam lingkaran satuan $|z| < 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur keputusan: (1) periksa rasio $\omega_s/\omega_c$; (2) jika $\omega_s/\omega_c \ge 25$ dan tanpa tunda besar, emulasi umumnya memadai; (3) jika $\omega_s/\omega_c < 15$ atau terdapat target penetapan waktu berhingga (*deadbeat*), gunakan desain langsung bidang-$z$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem optik memiliki $\omega_c = 10\text{ rad/s}$ namun kamera sensor hanya bekerja pada $f_s = 15\text{ Hz}$ ($\omega_s \approx 94{',2'}\text{ rad/s}$), sehingga rasio $\omega_s/\omega_c \approx 9{',4}$. Emulasi Tustin mengalami distorsi fasa signifikan; desain langsung memakai model $G(z)$ eksak mempertahankan margin kestabilan yang diinginkan. Latihan: sebutkan satu keunggulan dan satu kelemahan desain langsung ketika $T_s$ harus diubah di lapangan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan sintesis LQR/pole-placement ruang keadaan diskrit dialihkan ke Buku 75 dan Buku 78.</p>
  <h4>Keterkaitan</h4>
  <p>Membandingkan secara langsung pendekatan emulasi Bab 10F dengan metode bidang-$z$ penuh; merujuk Franklin, Powell, & Workman (1998) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap desain langsung selalu bebas dari efek antarsampel (*intersample ripple*) hanya karena nilai di titik cuplikan terlihat ideal.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Root Locus di Bidang-$z$ dan Wilayah Kinerja</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan aturan *root locus* kontinu (Buku 72) ke bidang-$z$ beserta pemetaan batas $\zeta$, $\omega_n$, dan waktu penetapan $t_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan spesifikasi peredaman $\zeta$, frekuensi alami $\omega_n$, dan waktu penetapan $t_s$ ke dalam lingkaran satuan $|z| < 1$.</p>
  <h4>Poin bahasan</h4>
  <p>Aturan sudut dan magnitudo sama dengan bidang-$s$ ($1 + K G(z) H(z) = 0$); kurva konstan $\zeta$ (spiral logaritmik), konstan $\omega_n$ (kurva ortogonal), dan lingkaran $|z| = e^{-\sigma T_s}$ untuk batas waktu penetapan.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kutub kompleks konjugat di bidang-$z$ memenuhi $r = |z| = e^{-\zeta\omega_n T_s}$ dan sudut $\theta = \omega_n T_s \sqrt{1 - \zeta^2}$ (rad). Batas $t_s$ ($2\%$) menuntut $|z| \le e^{-4T_s/t_s}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah membaca spesifikasi di bidang-$z$: (1) hitung radius maksimum $r_{\max} = e^{-4T_s/t_s}$ untuk target $t_s$; (2) hitung sudut $\theta = \omega_d T_s$ untuk target peredaman $\zeta$; (3) cari titik perpotongan pada *root locus* di dalam irisan wilayah tersebut; (4) hitung penguatan $K = 1/|G(z_d)|$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $T_s = 0{,}1\text{ s}$, $\zeta = 0{,}6$, dan $\omega_n = 5\text{ rad/s}$: radius kutub sasaran $r = e^{-0{,}6 \cdot 5 \cdot 0{,}1} = e^{-0{,}3} \approx 0,7408$ dan sudut $\theta = 5 \cdot 0{,}1 \cdot \sqrt{1 - 0{,}36} = 0{,}4\text{ rad} \approx 22,9^\circ$. Latihan: hitung lokasi kutub sasaran $(r, \theta)$ bila $\zeta = 0{,}707$ dan $\omega_n = 4\text{ rad/s}$ pada $T_s = 0{,}05\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya mengkaji perancangan *gain* dan kompensator orde-1 di bidang-$z$; teknik sketsa *root locus* dasar tidak diulang dari Buku 72.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan $s \to z$ pada Bab 7 dengan desain kompensator di Bab 15C; merujuk Nise (2019) Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menafsirkan sumbu imajiner bidang-$s$ sebagai batas kestabilan di bidang-$z$, padahal batas kestabilan bidang-$z$ adalah lingkaran satuan $|z|=1$.</p>
  </details>
  <details>
  <summary><h3>C. Perancangan Kompensator Lead Diskrit di Bidang-$z$</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur penempatan nol dan kutub kompensator lead langsung pada bidang-$z$ untuk memenuhi syarat sudut di kutub sasaran $z_d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung lokasi kutub, nol, dan penguatan kompensator $D(z) = K_c \frac{z - z_0}{z - p_0}$ agar *root locus* melewati $z_d$.</p>
  <h4>Poin bahasan</h4>
  <p>Kekurangan sudut $\phi_d$; penempatan nol $z_0$ di bawah/dekat kutub plant untuk menarik lokus ke dalam lingkaran satuan; penentuan $p_0$ dari syarat sudut $\sum\angle(z_d - z_i) - \sum\angle(z_d - p_i) = \pm 180^\circ$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kompensator lead diskrit memenuhi $z_0 > p_0$ pada sumbu riil positif di dalam lingkaran satuan ($0 < p_0 < z_0 < 1$); penguatan dicari dengan syarat magnitudo $|D(z_d) G(z_d)| = 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur empat langkah: (1) tentukan kutub sasaran $z_d$ dari Bab 15B; (2) hitung sudut defisit $\phi_c = 180^\circ - \angle G(z_d)$; (3) pilih nol $z_0$ (misalnya meniadakan kutub lambat plant $z_0 = p_1$) lalu hitung kutub $p_0$ sehingga $\angle(z_d - z_0) - \angle(z_d - p_0) = \phi_c$; (4) hitung $K_c = \frac{|z_d - p_0|}{|z_d - z_0||G(z_d)|}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Misalkan $G(z) = \frac{0{,}2}{z - 0{,}8}$ dengan $z_d = 0{,}4 + j0{,}2$. Dari sudut plant $\angle(z_d - 0{,}8) = \angle(-0{,}4 + j0{,}2) \approx 153,4^\circ$, defisit sudut menuju $180^\circ$ adalah $\phi_c \approx -26,6^\circ$ (lead positif bila $z_0$ di kanan $p_0$). Jika dipilih $z_0 = 0{,}8$ untuk membatalkan kutub plant dan kutub kompensator di $p_0 = 0{,}4$, maka $\angle(z_d - p_0) = 90^\circ$ tidak mencapai $180^\circ$; oleh sebab itu untuk $G(z)$ orde-1 ini gunakan $p_0$ lebih kiri dari $\text{Re}(z_d)$ dan verifikasi syarat sudut $180^\circ$ beserta $|D(z_d)G(z_d)|=1$. Latihan: untuk $G(z) = \frac{0{,}2}{z(z-0{,}8)}$, pilih $z_0 = 0{,}8$ dan tentukan lokasi $p_0$ agar *root locus* melewati $z_d = 0{,}4 + j0{,}4$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk kompensator lag diskrit, desain dilakukan dengan pendekatan serupa namun menempatkan $p_0$ dan $z_0$ sangat dekat dengan $z = 1$ (lihat Buku 76).</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan desain domain-$z$ bagi kompensator lead kontinu pada Buku 76; merujuk Ogata (1995) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan kutub kompensator di luar lingkaran satuan ($|p_0| > 1$) yang membuat pengendali sendiri tidak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Desain Analitik (Ragazzini) dan Kendala Kausalitas</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan metode sintesis langsung pengendali dari spesifikasi fungsi alih loop tertutup $T(z)$ yang diinginkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan $D(z)$ dari $T(z)$ sasaran serta memeriksa syarat kausalitas fisik dan pembatalan kutub/nol tak stabil.</p>
  <h4>Poin bahasan</h4>
  <p>Rumus Ragazzini $D(z) = \frac{1}{G(z)}\frac{T(z)}{1 - T(z)}$; syarat kausalitas (*excess of poles* $T(z) \ge$ *excess of poles* $G(z)$); larangan membatalkan nol di luar atau pada lingkaran satuan $|z| \ge 1$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dari $T(z) = \frac{D(z)G(z)}{1 + D(z)G(z)}$ diperoleh $D(z) = \frac{1}{G(z)} \frac{T(z)}{1 - T(z)}$. Agar galat posisi tunak nol, wajib berlaku $T(1) = 1$, sehingga $1 - T(z)$ mengandung faktor $(1 - z^{-1})$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur desain aman: (1) periksa derajat lebih dan nol tak stabil $G(z)$ (termasuk nol ZOH di dekat $z=-1$); (2) pastikan $T(z)$ memuat semua faktor tunda $z^{-d}$ dan semua nol tak stabil $G(z)$; (3) pastikan derajat lebih $T(z) \ge$ derajat lebih $G(z)$; (4) hitung dan sederhanakan $D(z)$ lalu periksa kestabilan internal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $G(z) = \frac{0,2}{z - 0,8}$, pilih sasaran orde-1 $T(z) = \frac{0{,}5}{z - 0{,}5}$ yang memenuhi $T(1) = 1{,}0$. Maka $1 - T(z) = \frac{z - 1}{z - 0{,}5}$, sehingga $D(z) = \frac{z - 0,8}{0,2} \cdot \frac{0{,}5}{z - 1} = 2,5\frac{z - 0,8}{z - 1}$ (pengendali PI diskrit kausal dan stabil secara internal). Latihan: uji apa yang terjadi bila dipilih $T(z) = \frac{0{,}5}{z - 0{,}5}$ pada plant bertunda $G_d(z) = z^{-1}G(z)$.</p>
  <h4>Batas Cakupan</h4>
  <p>Metode analitik tingkat lanjut seperti *Dahlin* untuk proses bertunda besar disinggung sekilas sebagai perluasan *Smith Predictor*.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi landasan langsung pembahasan pengendali *deadbeat* pada Bab 15E; merujuk Franklin, Powell, & Workman (1998) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Membatalkan nol ZOH yang berada di luar lingkaran satuan (misalnya $z = -2{',3'}$) dengan kutub $D(z)$, yang memicu osilasi internal tak terbatas.</p>
  </details>
  <details>
  <summary><h3>E. Kendali Deadbeat dan Risiko Osilasi Antarsampel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep kendali *deadbeat* yang mencapai setpoint dalam jumlah langkah hingga sekaligus memperingatkan risikonya pada aktuator nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan pengendali *deadbeat* orde rendah dan mengidentifikasi potensi *ringing* maupun *intersample ripple*.</p>
  <h4>Poin bahasan</h4>
  <p>Spesifikasi $T(z) = z^{-n}$; respon langkah tunak eksak dalam $n$ periode sampling; energi aktuasi puncak sangat besar; fenomena *ringing* di sekitar $z = -1$ dan riak antarsampel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengendali *deadbeat* menetapkan seluruh kutub loop tertutup di titik asal $z = 0$, sehingga untuk $G(z)$ berderajat relatif $n$, dipilih $T(z) = z^{-n}$ dan galat langkah nol tepat untuk semua $k \ge n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi risiko *deadbeat*: (1) turunkan $D(z)$ untuk $T(z) = z^{-n}$; (2) hitung sinyal kendali awal $u[0]$ dan bandingkan dengan batas saturasi aktuator; (3) periksa keberadaan kutub $D(z)$ di dekat $z = -1$ (*ringing pole*) yang menyebabkan osilasi bolak-balik pada $u[k]$ meskipun $y[k]$ tampak rata di titik cuplikan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $G(z) = \frac{0,2}{z - 0,8}$, spesifikasi *deadbeat* $T(z) = z^{-1}$ menghasilkan $D(z) = \frac{z - 0,8}{0,2(z - 1)}$. Saat setpoint berubah langkah $r[k] = 1$, sinyal kendali awal melonjak ke $u[0] = 1/0,2 = 5,0$ unit agar $y[1] = 1{,}0$ dalam satu periode, kemudian turun ke $u[1] = 1{,}0$ untuk menahannya. Latihan: hitung $u[0]$ bila $T_s$ diperkecil sehingga $b_p$ turun menjadi $0{,}05$ dan simpulkan dampak saturasinya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak disarankan untuk aktuator mekanik nyata tanpa batas saturasi; umumnya dipakai sebagai tolok ukur teoritis respons tercepat.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 15 dan menjadi pembanding ekstrem terhadap kinerja halus pada studi kasus Bab 18; merujuk Fadali & Visioli (2020) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengagumi grafik $y[k]$ *deadbeat* di titik cuplikan tanpa memeriksa apakah $u[k]$ mengalami saturasi ekstrem atau berosilasi liar di antara cuplikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Efek Kuantisasi, Panjang Kata, dan Aritmetika Terbatas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas batasan numerik nyata dalam implementasi digital—kuantisasi ADC/DAC, galat pembulatan koefisien, *overflow*, *limit cycle*, serta perbedaan aritmetika *fixed-point* dan *floating-point* menurut standar IEEE Std 754-2019.</p>
  <details>
  <summary><h3>A. Kuantisasi ADC/DAC dan Model Derau Seragam</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lebar langkah kuantisasi $\Delta$ dan memodelkan galat pembulatan ADC/DAC sebagai sumber derau aditif berdaya terhingga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resolusi tegangan, variansi derau kuantisasi, dan *signal-to-quantization-noise ratio* (SQNR) dari ADC $b$-bit.</p>
  <h4>Poin bahasan</h4>
  <p>Rentang skala penuh $V_{\text{FS}}$; langkah kuantisasi $\Delta = V_{\text{FS}}/2^b$; distribusi galat seragam $[-\Delta/2, \Delta/2]$; variansi $\sigma_q^2 = \Delta^2/12$ dan aproksimasi SQNR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk ADC/DAC $b$-bit dengan rentang $V_{\text{FS}}$ (V), lebar satu LSB adalah $\Delta = V_{\text{FS}}/2^b$ (V). Model derau aditif memiliki variansi $\sigma_q^2 = \Delta^2/12$ (V$^2$) dan SQNR sinus skala penuh $\text{SQNR} \approx 6{',02'}\,b + 1{',76'}$ (dB).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi kuantisasi sensor: (1) tentukan $V_{\text{FS}}$ dan jumlah bit efektif (ENOB atau $b$) ADC; (2) hitung $\Delta$ dalam satuan fisik proses (misalnya $^\circ\text{C}$ atau rad); (3) bandingkan $\Delta$ terhadap target akurasi kendali; (4) pastikan $\Delta$ minimal $10$ kali lebih kecil dari toleransi tunak yang diinginkan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>ADC $12$-bit dengan rentang $V_{\text{FS}} = 10,0\text{ V}$ memiliki langkah kuantisasi $\Delta = 10,0 / 4096 \approx 2,44\text{ mV}$, variansi derau $\sigma_q^2 \approx 0,497\,\text{mV}^2$, dan $\text{SQNR} \approx 74,0\text{ dB}$. Meningkatkan resolusi ke $16$-bit menaikkan SQNR menjadi $98,1\text{ dB}$. Latihan: hitung resolusi sudut (dalam derajat) encoder absolut $10$-bit untuk putaran penuh $360^\circ$.</p>
  <h4>Batas Cakupan</h4>
  <p>Nonlinieritas statis perangkat keras ADC (INL/DNL) hanya disinggung sebatas pengurang bit efektif tanpa analisis rangkaian elektronika.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi klasifikasi sinyal diskrit Bab 1C dan mendasari pemilihan sensor Bab 14D; merujuk Franklin, Powell, & Workman (1998) Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rentang tegangan penuh ADC $0\text{--}10\text{ V}$ untuk sinyal sensor yang hanya bergerak pada $0\text{--}1\text{ V}$, sehingga kehilangan lebih dari $3$ bit resolusi efektif.</p>
  </details>
  <details>
  <summary><h3>B. Sensitivitas Kuantisasi Koefisien terhadap Lokasi Kutub</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa pembulatan koefisien filter atau pengendali orde tinggi dapat menggeser kutub dan bahkan memicu ketidakstabilan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bahaya bentuk langsung (*direct form*) orde tinggi pada panjang kata pendek dan memilih struktur kaskade/paralel yang lebih tahan.</p>
  <h4>Poin bahasan</h4>
  <p>Pergeseran kutub akibat pembulatan koefisien polinomial; sensitivitas ekstrem saat kutub berdekatan di sekitar $z=1$; perbandingan struktur *direct form*, kaskade orde-2, dan paralel.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Untuk polinomial karakteristik orde tinggi, gangguan kecil $\delta a_i$ pada koefisien terkuantisasi dapat memicu pergeseran akar jauh lebih besar daripada $\delta a_i$, terutama bila $a_i$ berakar kembar atau rapat dekat $z=1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah mitigasi struktur realisasi: (1) hindari realisasi *direct form* untuk pengendali orde $\ge 3$; (2) faktorkan $D(z)$ menjadi blok seri (kaskade) orde-1 dan orde-2 (*biquad*); (3) uji lokasi kutub hasil pembulatan koefisien ke resolusi target sebelum implementasi; (4) jika masih bergeser keluar lingkaran satuan, tingkatkan panjang kata atau perbesar $T_s$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebagai ilustrasi orde-2, polinomial $(z - 0{,}9)^2 = z^2 - 1{,}8z + 0{,}81$ memiliki akar kembar di $0{,}9$. Jika koefisien konstan $0{,}81$ dibulatkan menjadi $0{,}80$, akar bergeser menjadi $0{,}9 \pm \sqrt{0{,}81 - 0{,}80} = 0{,}9 \pm 0{,}1 = 1{,}0$ dan $0{,}8$—tepat menyentuh batas kestabilan $|z|=1$. Latihan: hitung pergeseran akar bila $0{,}81$ dibulatkan menjadi $0{,}82$ (kompleks konjugat).</p>
  <h4>Batas Cakupan</h4>
  <p>Formulasi sensitivitas matriks ruang keadaan optimal tidak dikaji di buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan risiko $T_s$ terlalu kecil pada Bab 14C dengan realisasi struktur diskrit; merujuk Ogata (1995) Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memfaktorkan pengendali PID terfilter menjadi persamaan beda satu baris tanpa memeriksa presisi koefisien ketika $T_s$ sangat kecil.</p>
  </details>
  <details>
  <summary><h3>C. Aritmetika Fixed-Point versus Floating-Point (IEEE Std 754-2019)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan trade-off kecepatan, jangkauan dinamis, dan presisi relatif antara bilangan *fixed-point* dan *floating-point* standar industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih format representasi bilangan yang tepat berdasarkan spesifikasi prosesor kendali dan kebutuhan rentang dinamis.</p>
  <h4>Poin bahasan</h4>
  <p>Format *fixed-point* Q-notation (contoh Q15, Q31); format *floating-point* `binary32` (*single*, $24$-bit *significand*) dan `binary64` (*double*, $53$-bit *significand*) sesuai IEEE Std 754-2019; *epsilon* mesin.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Menurut IEEE Std 754-2019, `binary32` menyediakan rentang dinamis sangat lebar ($\sim 10^{\pm 38}$) dengan presisi relatif $\approx 2^{-24} \approx 5{',96'} \times 10^{-8}$, sedangkan `binary64` memiliki presisi $\approx 2^{-53} \approx 1{',11'} \times 10^{-16}$. Format Q15 bertanda memiliki resolusi tetap $2^{-15} \approx 3{',05'} \times 10^{-5}$ pada rentang $[-1, 1 - 2^{-15}]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah seleksi format: (1) jika prosesor memiliki FPU (*floating-point unit*), utamakan `binary32` untuk algoritma umum dan `binary64` untuk akumulator integral berdurasi panjang atau $aT_s < 0{',01'}$; (2) jika memakai MCU tanpa FPU pada $f_s$ tinggi (misalnya kendali arus $20\text{ kHz}$), gunakan *fixed-point* dengan penskalaan ketat agar terhindar dari *overflow*.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada format *fixed-point* Q15, perkalian dua bilangan menghasilkan Q30 yang wajib digeser kanan $15$ bit dan ditampung pada akumulator $32$-bit atau $64$-bit. Bila akumulator hanya $16$-bit, nilai $0{,}8 + 0{,}5 = 1{,}3$ mengalami *wrap-around* menjadi negatif dan membalik arah kendali seketika. Pada `binary32` IEEE Std 754-2019, risiko *wrap-around* ini hilang karena eksponen dinamis. Latihan: tentukan apakah `binary32` cukup untuk menjumlahkan $10^7$ cuplikan galat sebesar $10^{-4}$ tanpa kehilangan akurasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas implementasi pustaka perangkat lunak DSP/CMSIS-DSP secara spesifik vendor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjawab kebutuhan penyimpanan akumulator Bab 11E dan menjadi dasar pemilihan tipe data Bab 17; merujuk IEEE Std 754-2019 dan Fadali & Visioli (2020) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan pembulatan *wrap-around* (*overflow* dua komplemen) dengan saturasi aman, sehingga sinyal kendali maksimum tiba-tiba melompat ke nilai minimum negatif.</p>
  </details>
  <details>
  <summary><h3>D. Limit Cycle, Deadband, dan Overflow Oscillation</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan osilasi amplitudo kecil akibat pembulatan berulang pada bagian integral/filter serta cara mendeteksi dan memutusnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan *limit cycle* pembulatan dari ketidakstabilan linier serta merancang *deadband* kecil untuk menghentikannya.</p>
  <h4>Poin bahasan</h4>
  <p>Definisi *limit cycle* (osilasi mandiri stasioner beramplitudo kecil); perbedaan terhadap *overflow oscillation* beramplitudo besar; *deadband* galat kecil; *dithering* konseptual.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Limit cycle* kuantisasi muncul ketika keluaran pengendali tetap terjebak melompat di antara dua tingkat diskrit akibat galat pembulatan akumulator (pita mati *granular limit cycle*), meskipun teori linier menyatakan sistem stabil asimtotik.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnosis dan mitigasi: (1) amati apakah osilasi terjadi hanya saat galat sangat kecil ($\pm 1\text{--}2\text{ LSB}$) dan tidak membesar; (2) periksa apakah peningkatan bit pecahan pada akumulator internal menghentikannya; (3) terapkan *deadband* kecil pada galat ($e = 0$ bila $|e| < e_{\text{db}}$) jika aktuator mekanik sensitif terhadap keausan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem katup bermotor dengan resolusi umpan balik $0{',1'}$ unit dan toleransi mekanik $0{',2'}$ unit, galat kecil $\pm 0{',1'}$ memicu gerakan bolak-balik motor setiap beberapa siklus (*hunting*). Penambahan *deadband* $e_{\text{db}} = 0{',25'}$ unit mematikan osilasi dan memperpanjang umur aktuator. Latihan: jelaskan mengapa *deadband* yang terlalu lebar justru memperbesar galat tunak sistem.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis fungsi pendeskripsi (*describing function*) untuk sistem nonlinier umum dialihkan ke Buku 80.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan sifat nonlinier kuantisasi Bab 16A dengan pengujian kestabilan jangka panjang Bab 19; merujuk Åström & Wittenmark (1997) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menaikkan penguatan proporsional atau menyalahkan penalaan PID padahal osilasi amplitudo kecil bersumber dari pembulatan kuantisasi dan *hunting* katup.</p>
  </details>
  <details>
  <summary><h3>E. Prinsip Mitigasi: Saturasi Aritmetika dan Guard Bits</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan aturan rekayasa dasar untuk menjaga keandalan perhitungan numerik pada pengendali waktu-nyata tanpa memperlambat siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah *guard bits* untuk penjumlahan rekursif dan merancang operasi *saturating arithmetic* pada jalur keluaran.</p>
  <h4>Poin bahasan</h4>
  <p>*Guard bits* untuk akumulator; *saturating addition* (menjepit ke batas atas/bawah alih-alih *wrap-around*); pemantauan status *NaN/Inf* pada *floating-point* IEEE Std 754-2019.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Penjumlahan $M$ sinyal dengan rentang penuh membutuhkan minimal $g = \lceil \log_2 M \rceil$ *guard bits* di atas bit utama agar tidak terjadi *overflow* perantara.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Daftar periksa ketahanan numerik: (1) tambahkan minimal $2\text{--}4$ *guard bits* pada akumulator *fixed-point*; (2) ganti operasi penjumlahan keluaran dengan aritmetika saturasi $[u_{\min}, u_{\max}]$; (3) pada `binary32`/`binary64`, selalu periksa *finite check* (`isfinite`) sebelum mengirim nilai ke DAC agar kondisi *NaN/Inf* langsung mengaktifkan nilai aman (*fail-safe*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika sinyal galat berasal dari ADC $12$-bit dan dihitung dalam struktur PID tiga suku ditambah penjumlahan riwayat, menyediakan $4$ *guard bits* di atas $12$ bit memberi rentang aman hingga $16$ kali skala penuh sebelum penyempitan ke DAC. Latihan: sebutkan tindakan *fail-safe* yang harus terjadi saat pembacaan sensor rusak menghasilkan nilai `NaN`.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sertifikasi perangkat lunak keselamatan fungsional (seperti IEC 61508 atau ISO 26262) secara terperinci.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 16 dan menjadi prasyarat implementasi perangkat keras pada Bab 17; merujuk IEEE Std 754-2019 dan Fadali & Visioli (2020) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan pengecualian pembagian nol atau nilai `NaN` mengalir langsung ke keluaran DAC tanpa mekanisme penjagaan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Antarmuka Konseptual Mikrokontroler dan PLC</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani teori kendali digital menuju lingkungan eksekusi waktu-nyata pada mikrokontroler dan PLC secara konseptual—tanpa mengulang pemrograman firmware RTOS atau *ladder logic* yang berada di rumpun buku lain.</p>
  <details>
  <summary><h3>A. Urutan Eksekusi Sample–Compute–Output yang Benar</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan disiplin waktu eksekusi loop kendali agar tunda komputasi tetap deterministik dan seminimal mungkin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan dua pola urutan eksekusi (*immediate output* vs *buffered next-cycle output*) beserta kompromi *jitter* dan tundanya.</p>
  <h4>Poin bahasan</h4>
  <p>Alur: baca ADC → hitung hukum kendali → tulis DAC → perbarui variabel riwayat; pemisahan bagian kritis waktu (*pre-compute* vs *post-compute*); determinisme tunda.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pada pola *buffered output*, tunda komputasi selalu tepat sebesar $T_s$ (satu periode), sedangkan pada pola *immediate output*, tunda bernilai $t_{\text{conv}} + t_c$ namun rentan terhadap *jitter* jika $t_c$ berubah antar-siklus.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah optimasi urutan: (1) lakukan pembacaan sensor dan segera hitung bagian yang bergantung langsung pada $y[k]$; (2) kirim $u[k]$ ke aktuator sesegera mungkin (atau lewat penyangga timer sinkron); (3) pindahkan pembaruan riwayat ($e[k-1] \leftarrow e[k]$), diagnostik, dan komunikasi tampilan ke sisa waktu setelah sinyal kendali dikirim.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dalam loop berperiode $T_s = 1{,}0\text{ ms}$, waktu konversi ADC adalah $15\,\mu\text{s}$, perhitungan keluaran $u[k]$ memakan $40\,\mu\text{s}$, dan pengiriman log serial membutuhkan $300\,\mu\text{s}$. Dengan menaruh log serial di luar jalur kritis (setelah penulisan DAC), tunda aktuasi efektif turun dari $355\,\mu\text{s}$ menjadi hanya $55\,\mu\text{s}$. Latihan: gambar garis waktu dua skenario tersebut untuk dua siklus berurutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas konfigurasi register timer, DMA, atau API spesifik RTOS yang dikaji pada rumpun Sistem Tertanam dan Mikrokontroler.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil anggaran waktu Bab 1B dan mitigasi *jitter* Bab 13E; merujuk Åström & Wittenmark (1997) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan pencetakan log diagnostik atau komunikasi jaringan sebelum penulisan nilai ke DAC sehingga menambah tunda dan *jitter* loop tertutup.</p>
  </details>
  <details>
  <summary><h3>B. Penskalaan Satuan Fisik, Normalisasi, dan Antarmuka Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menjaga konsistensi dimensi dan penguatan loop ketika sinyal melewati konverter tegangan/arus standar industri menuju algoritma diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor penguatan total $K_{\text{loop}}$ yang mencakup pengkondisi sinyal sensor, ADC, algoritma, DAC, dan penguat daya aktuator.</p>
  <h4>Poin bahasan</h4>
  <p>Sinyal standar industri $4\text{--}20\text{ mA}$ dan $0\text{--}10\text{ V}$; konversi *raw count* ADC ke satuan SI; implikasi perubahan skala terhadap nilai numerik $K_p, K_i, K_d$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jika sensor memiliki sensitivitas $K_{\text{sens}}$ (V/satuan fisik) dan ADC memiliki resolusi $2^b/V_{\text{FS}}$ (*count*/V), faktor konversi adalah $K_{\text{in}} = \frac{V_{\text{FS}}}{2^b K_{\text{sens}}}$ (satuan fisik/*count*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur normalisasi yang direkomendasikan: (1) ubah segera *count* mentah ADC menjadi satuan SI nyata (misalnya $^\circ\text{C}$, rad, bar) atau nilai ternormalisasi $[0, 1]$ ($0\text{--}100\%$); (2) nyatakan setpoint dan keluaran pengendali dalam rentang konsisten; (3) dokumentasikan satuan setiap konstanta penguatan ($K_p$ dalam $\%/^\circ\text{C}$, bukan *count* tanpa dimensi).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sensor tekanan $0\text{--}10\text{ bar}$ menghasilkan arus $4\text{--}20\text{ mA}$, diubah menjadi tegangan $0{,}8\text{--}4{,}0\text{ V}$ pada resistor presisi $200\,\Omega$, lalu dibaca ADC $12$-bit ($0\text{--}5\text{ V}$). Skala $0\text{ bar}$ berada pada *count* $\approx 655$ dan $10\text{ bar}$ pada *count* $\approx 3276$, dengan rentang efektif $2621$ *count*. Latihan: hitung resolusi tekanan (mbar/*count*) dan sebutkan cara mendeteksi putusnya kabel sensor melalui arus $< 4\text{ mA}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkaian *op-amp*, isolasi galvanis, dan pengkabelan EMC dibahas pada bidang Kelistrikan/Instrumentasi.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan pemetaan ADC/DAC Bab 1B dengan pemodelan kuantisasi Bab 16A; merujuk Fadali & Visioli (2020) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menala PID langsung dalam satuan *count* mentah sehingga seluruh parameter rusak setiap kali tipe sensor atau rentang ADC diganti.</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan Eksekusi PLC Siklik vs Interupsi Timer Mikrokontroler</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan arsitektur pemanggilan blok kendali diskrit pada dua platform industri paling umum untuk membantu penetapan $T_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih platform dan mekanisme penjadwalan (interupsi periodik vs *cyclic task*) sesuai kebutuhan periode sampling aplikasi.</p>
  <h4>Poin bahasan</h4>
  <p>PLC *scan cycle* bervariasi vs *cyclic interrupt OB/task* tetap; mikrokontroler dengan *hardware timer interrupt*; batasan praktis minimum $T_s$ di PLC (umumnya $\ge 10\text{--}100\text{ ms}$) dibanding MCU ($\le 1\text{ ms}$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keakuratan persamaan beda mensyaratkan $T_s$ konstan; pada PLC, algoritma PID tidak boleh diletakkan pada tugas pemindaian utama bebas (*free-running scan*) yang durasinya berubah mengikuti jumlah baris logika.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Panduan pemilihan konseptual: (1) untuk loop termal/proses ($T_s \ge 100\text{ ms}$) di lingkungan pabrik, gunakan blok PID bawaan PLC di dalam tugas interupsi periodik; (2) untuk loop servo cepat atau kendali arus ($T_s \le 5\text{ ms}$), gunakan mikrokontroler/DSP dengan timer perangkat keras deterministik; (3) selalu baca parameter aktual *delta time* dari konfigurasi tugas interupsi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PLC memiliki waktu pindai utama yang berfluktuasi antara $8\text{ ms}$ hingga $32\text{ ms}$ akibat pemuatan resep SCADA. Memasang PID diskrit dengan konstanta $T_s = 10\text{ ms}$ di dalam program utama membuat laju integrasi melenceng hingga tiga kali lipat. Memindahkannya ke tugas interupsi siklik $50\text{ ms}$ memulihkan determinisme penuh. Latihan: sebutkan dua keuntungan teknis menempatkan PID pada *cyclic interrupt* dibandingkan *main scan*.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas sintaksis *ladder logic*, *structured text*, atau konfigurasi HMI/SCADA yang menjadi cakupan penuh rumpun PLC, SCADA, dan Otomasi Pabrik.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan batas platform dari matriks $T_s$ Bab 14E tanpa tumpang tindih ke buku pemrograman PLC/SCADA; merujuk Åström & Hägglund (2006) Bab 7 dan Fadali & Visioli (2020) Bab 1.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan waktu pindai utama PLC rata-rata dengan periode sampling tetap $T_s$.</p>
  </details>
  <details>
  <summary><h3>D. Struktur Pseudokode Standar Pengendali PID Diskrit</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan kerangka logika bebas-bahasa (*language-agnostic*) yang mengintegrasikan seluruh perlindungan yang dibangun pada Bab 11–16.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memverifikasi kelengkapan algoritma PID diskrit siap-pakai berdasarkan pseudokode yang mencakup filter, *anti-windup*, saturasi, dan *bumpless transfer*.</p>
  <h4>Poin bahasan</h4>
  <p>Inisialisasi parameter dan variabel status; pengecekan mode manual/otomatis; pembacaan sensor dan *sanity check*; perhitungan P, I, dan D terfilter; *back-calculation* anti-windup; pembaruan riwayat.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Algoritma hanya bergantung pada status internal minimal: `y_prev`, `I_acc`, `D_prev`, dan `u_out`, ditambah pemeriksaan batas keluaran $[u_{\min}, u_{\max}]$ dan penanda status validitas sensor.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur pseudokode per siklus `Ts`: (1) baca `r, y` dan cek validitas; jika galat sensor, aktifkan mode aman; (2) jika mode manual, setel `u_out = u_man`, `I_acc = u_man - Kp*(b*r - y)`, `D_prev = 0`, selesai; (3) hitung `P = Kp*(b*r - y)` dan `D = alpha*D_prev - beta*(y - y_prev)`; (4) hitung `u_raw = P + I_acc + Ki*Ts*e + D`; (5) hitung `u_out = sat(u_raw, u_min, u_max)`; (6) perbarui `I_acc` dengan koreksi `Kb*Ts*(u_out - u_raw)`; (7) simpan `y_prev = y`, `D_prev = D`.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada inisialisasi awal sistem (sebelum siklus pertama aktif), `y_prev` wajib diisi pembacaan sensor aktual `y[0]` (bukan nol) agar langkah pertama suku derivatif tidak melonjak tajam sebesar `-beta * y[0]`. Latihan: telusuri nilai setiap variabel pada dua siklus pertama ketika sistem baru menyala di suhu ruang `y[0] = 28 C` dan `r = 60 C`.</p>
  <h4>Batas Cakupan</h4>
  <p>Sengaja ditulis sebagai pseudokode konseptual (bukan kode C/C++ atau *firmware* spesifik prosesor) untuk menjaga batas cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 11, 12, dan 16 menjadi satu spesifikasi utuh siap diterapkan pada studi kasus Bab 18 dan diuji di Bab 19; merujuk Åström & Hägglund (2006) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menginisialisasi `y_prev = 0` pada sistem berskala suhu atau tekanan bukan nol, atau lupa melakukan pembaruan `D_prev = D` di akhir siklus.</p>
  </details>
  <details>
  <summary><h3>E. Mode Gagal, Watchdog, dan Keselamatan Fungsional Dasar</h3></summary>
  <p><strong>Catatan:</strong> Memetakan skenario kegagalan antarmuka fisik yang paling sering terjadi dan respons aman yang wajib dirancang di tingkat loop kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun tabel respons *fail-safe* untuk putusnya kabel sensor, kejenuhan aktuator berkepanjangan, dan macetnya komputasi (*watchdog timeout*).</p>
  <h4>Poin bahasan</h4>
  <p>Deteksi *out-of-range* sensor ($< 3{',6'}\text{ mA}$ atau $> 21\text{ mA}$ pada $4\text{--}20\text{ mA}$); deteksi *stuck sensor*; *watchdog timer* perangkat keras; status keluaran aman (*fail-open* / *fail-closed*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Keadaan aman (*safe state*) berbeda menurut proses fisik: pada pemanas listrik adalah daya $0\%$ (*fail-off*), sedangkan pada katup pendingin reaktor eksotermis umumnya terbuka penuh (*fail-open*).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengamanan dasar: (1) tetapkan *safe state* fisik sistem sebelum menulis algoritma; (2) pasang pemeriksaan rentang fisik sensor pada setiap siklus; (3) deteksi *stuck sensor* bila nilai tak berubah wajar saat keluaran berubah besar; (4) terapkan *watchdog* yang memutus daya atau mengembalikan keluaran ke posisi aman bila loop berhenti memperbarui.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kabel termokopel pemanas listrik putus dan sistem membacanya sebagai $0\,^\circ\text{C}$ tanpa deteksi *open-circuit*, pengendali PID akan menganggap tungku sangat dingin lalu memacu pemanas ke $100\%$ secara terus-menerus hingga memicu bahaya kebakaran. Latihan: tentukan *safe state* dan mekanisme deteksi untuk (a) kendali posisi aktuator pintu otomatis dan (b) kendali level tangki air bertekanan.</p>
  <h4>Batas Cakupan</h4>
  <p>Analisis formal HAZOP, SIL, dan perancangan sirkuit *safety relay* perangkat keras tidak menjadi cakupan buku ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 17 dan menjadi daftar periksa wajib sebelum pengujian fisik pada Bab 19A; merujuk Åström & Hägglund (2006) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pembatasan perangkat lunak semata untuk keselamatan sistem berdaya tinggi tanpa *interlock* atau sakelar batas perangkat keras.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Terpadu: Motor DC dan Aktuator Termal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyatukan seluruh tahapan dari Bab 1 sampai Bab 17 ke dalam dua studi kasus rekayasa nyata yang kontras: loop kecepatan motor DC yang cepat dan loop suhu ruang uji termal yang lambat serta bertunda.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pemodelan Diskrit Motor DC</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan model waktu-diskrit ZOH eksak untuk kecepatan sudut motor DC beserta spesifikasi target dan pemilihan $T_s$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memodelkan plant kecepatan motor DC orde-1 dalam bentuk $G(z)$ dan menetapkan periode sampling yang sesuai.</p>
  <h4>Poin bahasan</h4>
  <p>Parameter motor DC $K_m$ ((rad/s)/V) dan konstanta waktu elektromekanik $\tau_m$ (s); pemilihan $T_s$ dari $\tau_m/10$; perhitungan fungsi alih ZOH eksak $G(z)$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model kecepatan kontinu: $G_m(s) = \frac{2,0}{0,1s + 1}$ ((rad/s)/V); model ZOH diskrit: $G_m(z) = \frac{b_m}{z - p_m}$ dengan $p_m = e^{-T_s/\tau_m}$ dan $b_m = K_m(1 - p_m)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) tetapkan target waktu naik loop tertutup (misalnya $t_r \le 0{',1'}\text{ s}$); (2) pilih $T_s = 0{',01'}\text{ s}$ ($f_s = 100\text{ Hz}$, memenuhi $\tau_m/10$); (3) hitung $p_m$ dan $b_m$; (4) periksa penguatan DC $G_m(1) = b_m/(1 - p_m) = K_m$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $K_m = 2,0\text{ (rad/s)/V}$, $\tau_m = 0,1\text{ s}$, dan $T_s = 0,01\text{ s}$: $p_m = e^{-0{,}1} \approx 0,9048$ dan $b_m = 2,0(1 - 0,9048) \approx 0,1903$. Jadi $G_m(z) = \frac{0,1903}{z - 0,9048}$, dan penguatan DC $G_m(1) = 2,00$. Latihan: hitung ulang $p_m$ dan $b_m$ apabila $T_s$ diperbesar menjadi $0{,}02\text{ s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan saturasi arus puncak dan *back-EMF* nonlinier di luar titik operasi nominal (diperiksa sebagai batas saturasi tegangan pada Bab 18B).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaplikasikan pemodelan ZOH Bab 3C dan pemilihan $T_s$ Bab 14A; merujuk Franklin, Powell, & Workman (1998) Bab 2.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memeriksa kesamaan penguatan DC $G_m(1) = G_m(0)$ setelah mendiskretkan plant.</p>
  </details>
  <details>
  <summary><h3>B. Studi Kasus 1: Desain PI Diskrit, Anti-Windup, dan Uji Batas</h3></summary>
  <p><strong>Catatan:</strong> Merancang pengendali PI diskrit untuk motor DC, menghitung kutub loop tertutup, dan membatasi tegangan jangkar $\pm 24\text{ V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien PI diskrit, memverifikasi kestabilan kutub loop tertutup di dalam lingkaran satuan, serta menguji saturasi tegangan.</p>
  <h4>Poin bahasan</h4>
  <p>Pemilihan $K_p$ dan $K_i$ untuk meniadakan galat kecepatan tunak; uji akar persamaan karakteristik; verifikasi *back-calculation* saat tegangan jangkar jenuh pada $\pm 24\text{ V}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Pengendali proporsional awal $u[k] = K_p e[k]$ menempatkan kutub di $z = p_m - K_p b_m$; penambahan suku integral $K_i T_s / (1 - z^{-1})$ menjamin galat kecepatan tunak nol pada beban konstan.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah desain: (1) uji penguatan proporsional awal $K_p = 2{',5'}$ untuk melihat perpindahan kutub; (2) tambahkan suku integral dengan $T_i \approx \tau_m = 0{',1'}\text{ s}$ ($K_i = K_p / T_i = 25\text{ s}^{-1}$) untuk membatalkan kutub lambat; (3) periksa batas tegangan jangkar $\pm 24\text{ V}$ dan terapkan *back-calculation* dengan $T_t = T_i$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan pengendali P saja sebesar $K_p = 2,5$, kutub loop tertutup berpindah dari $z = 0,9048$ ke $z = 0,9048 - 2,5(0,1903) \approx 0,4290$ (stabil dan lebih cepat). Jika ditambah integral $K_i = 25\text{ s}^{-1}$ ($K_i T_s = 0{,}25$), perubahan mendadak referensi $+10\text{ rad/s}$ menghasilkan lonjakan awal $u[0] = (2{,}5 + 0{,}25)(10) = 27{,}5\text{ V}$, yang melampaui batas $+24\text{ V}$ sehingga anti-windup langsung aktif. Latihan: hitung besar koreksi *back-calculation* pada $k=0$ bila $K_b = 10\text{ s}^{-1}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aksi derivatif sengaja dihilangkan karena sinyal kecepatan dari *encoder* pada $T_s = 10\text{ ms}$ cenderung mengandung derau kuantisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 11, Bab 12D, dan Bab 15A; merujuk Åström & Hägglund (2006) Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Menentukan penguatan tinggi hanya berdasarkan respon linier tanpa menyadari bahwa tegangan catu terbatas $\pm 24\text{ V}$.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus 2: Pemodelan Ruang Uji Termal dengan Tunda</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan ruang uji suhu (lambat dan memiliki tunda transportasi) menjadi fungsi alih diskrit bertunda $G_{\text{th}}(z)$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih periode sampling yang sesuai untuk proses termal dan menyusun model $G_{\text{th}}(z)$ lengkap dengan faktor tunda $z^{-d}$.</p>
  <h4>Poin bahasan</h4>
  <p>Konstanta waktu termal $\tau_{\text{th}} = 20\text{ s}$, tunda $\theta = 2\text{ s}$, penguatan $K_{\text{th}} = 1{',5'}\,^\circ\text{C}/\%$; pemilihan $T_s = 1{',0'}\text{ s}$ ($d = 2$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Model termal kontinu: $G_{\text{th}}(s) = \frac{1,5 e^{-2s}}{20s + 1}$ ($^\circ\text{C}/\%$); model diskrit: $G_{\text{th}}(z) = z^{-2} \frac{b_{\text{th}}}{z - p_{\text{th}}}$ dengan $d = 2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah pemodelan: (1) pastikan $T_s = 1{',0'}\text{ s}$ memenuhi aturan $\tau/20 \le T_s \le \tau/10$ serta cukup lambat untuk menghindari derau diferensial; (2) hitung $p_{\text{th}} = e^{-T_s/\tau_{\text{th}}}$ dan $b_{\text{th}} = K_{\text{th}}(1 - p_{\text{th}})$; (3) sertakan faktor tunda $z^{-2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk $T_s = 1,0\text{ s}$, diperoleh $p_{\text{th}} = e^{-1/20} \approx 0,9512$ dan $b_{\text{th}} = 1,5(1 - 0,9512) \approx 0,0732$. Fungsi alih diskrit menjadi $G_{\text{th}}(z) = z^{-2}\frac{0,0732}{z - 0,9512}$. Latihan: hitung galat model bila tunda ternyata bertambah $0{,}5\text{ s}$ akibat pergeseran posisi sensor (gunakan konsep Bab 13B).</p>
  <h4>Batas Cakupan</h4>
  <p>Perbedaan konstanta waktu pemanasan (aktif) dan pendinginan (pasif) diabaikan pada model linier titik operasi nominal.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan pemodelan tunda Bab 13A dan matriks $T_s$ Bab 14E; merujuk Åström & Wittenmark (1997) Bab 3.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang periode sampling $10\text{ ms}$ untuk sistem ruang uji suhu $20\text{ s}$, yang memicu kepekaan numerik dan lonjakan derivatif akibat derau termokopel.</p>
  </details>
  <details>
  <summary><h3>D. Studi Kasus 2: Pengendali PID Diskrit + Anti-Windup Pemanas</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan pengendali PID diskrit dengan *derivative on measurement*, filter derivatif $N = 10$, dan *anti-windup* pada rentang daya pemanas $0\text{--}100\%$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung koefisien rekursif PID termal dan memverifikasi tidak terjadinya *windup* saat fase pemanasan awal (*ramp-up*).</p>
  <h4>Poin bahasan</h4>
  <p>Pembatasan asimetris aktuator pemanas $u \in [0\%, 100\%]$ (tidak bisa mendinginkan aktif); filter derivatif $N = 10$; *back-calculation* dengan $T_t = \sqrt{T_i T_d}$.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Dengan batas bawah $u_{\min} = 0\%$ dan atas $u_{\max} = 100\%$, *heating-only* tidak dapat menyerap kalor sehingga *overshoot* sangat lama pulih; oleh sebab itu bobot setpoint $b < 1$ dan *anti-windup* sangat vital.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah penerapan: (1) tetapkan parameter awal (misalnya $K_p = 4{',0'}\,\%/^\circ\text{C}$, $T_i = 16\text{ s}$, $T_d = 1{',0'}\text{ s}$, $N = 10$); (2) hitung $T_t = \sqrt{T_i T_d} = 4{',0'}\text{ s}$ ($K_b = 0{',25'}\text{ s}^{-1}$); (3) terapkan *derivative on measurement* agar lonjakan setpoint $+30\,^\circ\text{C}$ tidak menghentak daya; (4) verifikasi respons terhadap batas $0\text{--}100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $K_p = 4{,}0$, $T_i = 16\text{ s}$, $T_d = 1{,}0\text{ s}$, $N = 10$, dan $T_s = 1{,}0\text{ s}$: koefisien filter derivatif $\alpha = 1/(1 + 10) \approx 0,091$ dan pengali $\beta = (4 \cdot 1 \cdot 10)/11 \approx 3,64$. Pada suhu awal $25\,^\circ\text{C}$ menuju $80\,^\circ\text{C}$, galat $+55\,^\circ\text{C}$ mendorong $u_{\text{raw}} > 100\%$, sehingga *back-calculation* segera menahan akumulator integral. Latihan: hitung nilai $K_i T_s$ dan bandingkan pengaruh $b = 0{,}5$ terhadap $u_{\text{raw}}$ awal.</p>
  <h4>Batas Cakupan</h4>
  <p>Modul driver SSR (*solid-state relay*) atau *time-proportioning PWM* dibahas hanya sebagai antarmuka konseptual di luar rincian elektronika daya.</p>
  <h4>Keterkaitan</h4>
  <p>Menggabungkan materi Bab 12B–E dan Bab 17D dalam satu kasus proses termal industri; merujuk Åström & Hägglund (2006) Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Membiarkan *overshoot* pemanas tanpa membatasi windup pada aktuator satu arah (*heating-only*), yang menyebabkan suhu tertahan di atas setpoint sangat lama.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Kritis Kedua Studi Kasus</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan parameter desain, platform target, serta risiko dominan antara sistem cepat (motor DC) dan lambat bertunda (termal).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengambil keputusan desain sistem kendali baru dengan membandingkan karakteristik dinamis terhadap kedua studi kasus acuan.</p>
  <h4>Poin bahasan</h4>
  <p>Perbandingan $\tau$, $\theta$, $T_s$, $f_s$, struktur pengendali (PI vs PID), risiko derau vs windup, serta pemilihan platform (mikrokontroler vs PLC).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Indikator pembanding utama meliputi rasio tunda terhadap konstanta waktu ($\theta/\tau$), laju sampling ($f_s$), dan simetri batas aktuator ($[-24, +24]\text{ V}$ vs $[0, 100]\%$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah sintesis komparatif: (1) bandingkan $\theta/\tau$ (motor $\approx 0$, termal $= 0{',1'}$); (2) bandingkan $T_s$ (motor $10\text{ ms}$ vs termal $1\text{ s}$, berbeda faktor $100\times$); (3) sesuaikan pilihan platform dan teknik perlindungan (*anti-windup*, *safe state*).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Motor DC: $T_s = 10\text{ ms}$, platform MCU ber-FPU, risiko utama saturasi arus dan derau kecepatan. Ruang termal: $T_s = 1{',0'}\text{ s}$, platform PLC (*cyclic interrupt*), risiko utama *windup* satu arah dan kabel sensor putus (*fail-off*). Latihan: klasifikasikan sistem kendali tekanan pompa hidraulik ($	au = 0{',3'}\text{ s}$, $	heta = 0{',05'}\text{ s}$) di antara kedua kasus tersebut.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya membandingkan dua arsitektur SISO linier dasar; sistem MIMO terkopel dialihkan ke Buku 78.</p>
  <h4>Keterkaitan</h4>
  <p>Menyimpulkan seluruh pelajaran desain Bab 1–17 sebelum masuk ke tahap pengujian fisik dan evaluasi Bab 19; merujuk Franklin, Powell, & Workman (1998) Bab 11 dan Åström & Wittenmark (1997) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap satu templat parameter PID dan satu nilai $T_s$ cocok dipakai silang antara sistem gerak cepat dan proses termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Verifikasi, Commissioning, dan Bank Evaluasi Terpadu</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menyajikan daftar periksa *commissioning* perangkat keras secara aman, panduan diagnosis gangguan di lapangan, matriks keterlacakan sumber, serta bank soal evaluasi lintas bab untuk menguji penguasaan seluruh materi Buku 77.</p>
  <details>
  <summary><h3>A. Daftar Periksa Commissioning dan Uji Loop Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan aktivasi aman mulai dari inspeksi pengkabelan, polaritas umpan balik, hingga verifikasi laju sampling sebelum menutup loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menjalankan prosedur *commissioning* bertahap yang meminimalkan risiko kerusakan aktuator saat sistem pertama kali dinyalakan.</p>
  <h4>Poin bahasan</h4>
  <p>Uji *safe state* saat daya/sensor diputus; verifikasi tanda/polaritas sensor dan aktuator di mode manual (*open-loop*); uji konsistensi periode $T_s$; uji langkah kecil ($5\text{--}10\%$).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Uji polaritas benar apabila kenaikan perintah manual positif $+\Delta u$ menggerakkan keluaran proses $+\Delta y$ (untuk *direct-acting plant*), sehingga galat $e = r - y$ menghasilkan umpan balik negatif.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan enam langkah aman: (1) uji sakelar batas dan *emergency stop* tanpa daya penuh; (2) ukur dan pastikan polaritas sensor/aktuator di mode manual; (3) ukur waktu eksekusi $t_c$ serta konfirmasi $t_c < 0{',7'} T_s$; (4) jalankan uji langkah kecil untuk memvalidasi model $K$, $\tau$, $\theta$; (5) aktifkan mode otomatis mulai dari $K_p$ rendah tanpa D/I; (6) tambahkan I lalu D secara bertahap.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada komisioning pemanas baru, kenaikan daya manual $10\%$ yang justru diikuti penurunan bacaan suhu menandakan kabel polaritas sensor terbalik. Menutup loop otomatis pada kondisi ini menciptakan umpan balik positif yang langsung memacu pemanas ke $100\%$. Latihan: susun daftar empat parameter yang wajib dicatat selama uji langkah terbuka.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak menggantikan prosedur keselamatan listrik tegangan tinggi atau standar penguncian energi (*lockout/tagout*) di fasilitas industri.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan disiplin keselamatan Bab 17E dan validasi model Bab 18 sebelum sistem dioperasikan penuh; merujuk Åström & Hägglund (2006) Bab 7.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menutup loop otomatis pada daya penuh dengan parameter hasil simulasi tanpa uji polaritas di mode manual.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Gejala Gangguan Kendali Digital di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan gejala respons aktual yang menyimpang ke akar penyebab khas waktu-diskrit beserta tindakan perbaikannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan akar masalah antara tunda/aliasing, *windup*, *jitter*, *derivative kick*, dan *limit cycle* kuantisasi dari bentuk gelombang respons.</p>
  <h4>Poin bahasan</h4>
  <p>Tabel gejala vs akar masalah: osilasi periodik frekuensi rendah (*aliasing*/tunda), osilasi amplitudo kecil di sekitar setpoint (*limit cycle*/*hunting*), *overshoot* lambat pulih (*windup*), getaran tajam sesaat setelah setpoint berubah (*derivative kick*).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap gejala menyisakan jejak spesifik pada kurva $(r[k], y[k], u[k])$: *aliasing* menampakkan frekuensi rendah semu yang tidak ada di referensi, sedangkan derau derivatif tampak sebagai paku tajam pada $u[k]$ tepat saat $y[k]$ bergetar kecil.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur diagnosis sistematis: (1) catat kurva $r[k]$, $y[k]$, dan $u[k]$ secara serentak pada resolusi $1\times T_s$; (2) periksa apakah $u[k]$ jenuh saat *overshoot* terjadi (*windup*); (3) uji apakah pengurangan $K_d$ atau penambahan filter $N$ langsung menenangkan $u[k]$; (4) ukur fluktuasi aktual $T_s$ jika osilasi bersifat tak beraturan.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah motor berosilasi pada frekuensi stabil $2\text{ Hz}$ sementara sensor mengalami getaran mekanik $48\text{ Hz}$ pada pencuplikan $f_s = 50\text{ Hz}$. Gejala $2\text{ Hz}$ tersebut adalah hasil *aliasing* ($|48 - 50| = 2\text{ Hz}$); menaikkan/menurunkan PID tidak akan menyembuhkannya sampai filter anti-aliasing analog diperbaiki. Latihan: sebutkan tes cepat $10$ detik untuk membedakan osilasi akibat *windup* dari osilasi akibat penguatan $K_p$ berlebih.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas perbaikan gangguan mekanik fisik seperti *backlash* roda gigi besar atau kavitasi pompa selain dampaknya pada sinyal umpan balik.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan seluruh daftar *kesalahan umum* dari Bab 2 hingga Bab 18 menjadi panduan pemecahan masalah cepat; merujuk Åström & Hägglund (2006) Bab 7 dan Fadali & Visioli (2020) Bab 9.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mengubah parameter PID secara acak di lapangan tanpa memisahkan lebih dulu apakah gangguan berasal dari *aliasing*, saturasi, atau *jitter*.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan Formula Kunci dan Peta Notasi Terpadu</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan persamaan utama lintas bab dan mengunci konsistensi simbol agar pembaca memiliki rujukan cepat bebas ambiguitas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu merujuk seluruh rumus pokok dari pencuplikan hingga PID diskrit dan kuantisasi dengan notasi SI yang seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Daftar simbol ($T_s, f_s, \omega_s, \omega_N, z, G(z), D(z), q_0, q_1, q_2, N, T_t, \Delta$); persamaan Nyquist, ZOH, pemetaan $s \leftrightarrow z$, Tustin, Jury, PID kecepatan, dan SQNR.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Seluruh buku menjaga pemisahan ketat antara variabel kontinu $x(t), X(s), G(s)$ dan variabel diskrit $x[k], X(z), G(z)$, dengan periode sampling $T_s$ (s) dan frekuensi sampling $f_s = 1/T_s$ (Hz).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur verifikasi notasi saat memodelkan proyek baru: (1) tuliskan dimensi setiap variabel dalam SI; (2) pastikan setiap eksponensial $e^{pT_s}$ memiliki argumen tak berdimensi; (3) verifikasi bahwa $D(1)$ dan $G(1)$ cocok terhadap penguatan DC kontinu yang sesuai.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Uji dimensi cepat: dalam suku integral $K_i T_s e[k]$, jika $u$ dalam $\%$, $e$ dalam $^\circ\text{C}$, dan $T_s$ dalam s, maka $K_i$ wajib berdimensi $\%/(^\circ\text{C}\cdot\text{s})$; pada suku derivatif $\frac{K_d}{T_s}(e[k]-e[k-1])$, $K_d$ wajib berdimensi $(\%\cdot\text{s})/^\circ\text{C}$. Latihan: periksa kesesuaian dimensi konstanta *back-calculation* $K_b T_s (u_{\text{sat}} - u_{\text{raw}})$.</p>
  <h4>Batas Cakupan</h4>
  <p>Rangkuman ini hanya memuat formula yang telah diturunkan di Bab 1–18 tanpa menambah metode baru.</p>
  <h4>Keterkaitan</h4>
  <p>Menjamin konsistensi simbol lintas bab dan menjadi lampiran siap pakai bagi pembaca proyek industri; merujuk Ogata (1995) Bab 1–4 dan Franklin, Powell, & Emami-Naeini (2020) Bab 8.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampurkan satuan milidetik untuk $T_s$ dengan detik untuk $\tau$ atau $T_i$ pada perhitungan eksponensial $e^{-T_s/\tau}$.</p>
  </details>
  <details>
  <summary><h3>D. Bank Soal Evaluasi: Teori Pencuplikan hingga Kestabilan Bidang-$z$</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan paket soal terstruktur dengan tingkat kesulitan bertahap untuk menguji pemahaman Bab 1 sampai Bab 10.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur penguasaan fondasi konseptual dan hitungan numerik pencuplikan, ZOH, transformasi-Z, kestabilan, dan emulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Enam tipe soal representatif: frekuensi alias, transformasi-Z & ROC, ZOH orde-1, uji Jury orde-2, pemetaan $s \to z$, dan Tustin *prewarping*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Setiap soal mencantumkan besaran masukan berdimensi lengkap serta target jawaban numerik maupun interpretasi fisisnya.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur pengerjaan mandiri: (1) selesaikan tanpa melihat catatan untuk mengidentifikasi celah konsep; (2) periksa langkah aljabar dan tanda eksponen; (3) verifikasi setiap nilai akhir menggunakan kalkulator atau skrip Python.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh paket soal ringkas: (1) hitung frekuensi alias untuk sinyal $65\text{ Hz}$ yang dicuplik pada $f_s = 100\text{ Hz}$ (target: $35\text{ Hz}$); (2) hitung $G(z)$ ZOH dari $G(s) = 4/(s+2)$ pada $T_s = 0{',1'}\text{ s}$; (3) uji kestabilan $P(z) = z^2 - 1{',2'}z + 0{',5'} = 0$ memakai kriteria Jury; (4) terapkan Tustin pada $C(s) = 1/(s+4)$ dengan $T_s = 0{',1'}\text{ s}$. Latihan: kerjakan keempat soal dan tuliskan interpretasi kestabilannya.</p>
  <h4>Batas Cakupan</h4>
  <p>Kunci jawaban penuh dan pembahasan bertahap panjang disiapkan pada tahap penulisan naskah akhir buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji cakupan Bab 1–10 secara komprehensif sebelum beralih ke evaluasi perancangan Bab 19E; merujuk Ogata (1995) Bab 2–4 dan Nise (2019) Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya menghafal langkah substitusi aljabar tanpa memeriksa apakah jawaban memenuhi batas fisis (misalnya $|z| < 1$ dan $G(1) = G(0)$).</p>
  </details>
  <details>
  <summary><h3>E. Bank Soal Evaluasi: Desain PID Diskrit, Tunda, dan Kuantisasi</h3></summary>
  <p><strong>Catatan:</strong> Menguji kemampuan pembaca menerapkan algoritma PID diskrit, penanganan tunda, pemilihan $T_s$, serta batasan numerik IEEE Std 754-2019.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelesaikan masalah rekayasa terpadu yang menggabungkan penentuan $T_s$, koefisien PID kecepatan, anti-windup, dan analisis kuantisasi.</p>
  <h4>Poin bahasan</h4>
  <p>Soal penentuan $T_s$ dari $\omega_b$; perhitungan koefisien $q_0, q_1, q_2$; perancangan filter derivatif $N$; perhitungan *back-calculation*; estimasi SQNR dan risiko *limit cycle*.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Soal dirancang mendekati kasus rekayasa nyata dengan batas aktuator, tunda transportasi, dan resolusi sensor yang ditentukan eksplisit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Prosedur evaluasi: (1) periksa satuan setiap parameter terlebih dahulu; (2) pastikan semua batasan praktis (saturasi, tunda, bit ADC) ikut dihitung; (3) cantumkan satu rekomendasi rekayasa konkret beserta alasannya di akhir setiap jawaban.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Contoh paket soal terapan: (1) sebuah plant berbandwidth $\omega_b = 4\text{ rad/s}$ memiliki tunda $\theta = 0{',15'}\text{ s}$; tentukan rentang $T_s$ dan kehilangan margin fasa pada $\omega_c = 4\text{ rad/s}$; (2) hitung $q_0, q_1, q_2$ untuk $K_p = 3$, $K_i = 6$, $K_d = 0{',15'}$, $T_s = 0{',05'}\text{ s}$; (3) hitung resolusi dan SQNR ideal ADC $14$-bit pada rentang $0\text{--}10\text{ V}$. Latihan: selesaikan ketiga soal dan validasi hasil numeriknya.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup soal pemrograman bahasa C/Python maupun diagram tangga PLC demi mempertahankan batas cakupan Buku 77.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 11–18 secara menyeluruh dan menutup asesmen pembaca; merujuk Åström & Wittenmark (1997) Bab 8–9 dan IEEE Std 754-2019.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan batas kejenuhan aktuator saat menghitung respons awal PID atau salah memakai faktor $\sqrt{12}$ pada variansi kuantisasi.</p>
  </details>
  <details>
  <summary><h3>F. Jembatan ke Kendali Modern, Cerdas, dan Rujukan Utama</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jalur belajar selanjutnya setelah menguasai kendali digital klasik SISO serta mengunci keterlacakan sumber primer buku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan langkah studi lanjutan menuju kendali modern (Buku 78), kendali proses (Buku 79), dan kendali cerdas/MPC (Buku 80).</p>
  <h4>Poin bahasan</h4>
  <p>Perluasan ruang keadaan diskrit menuju LQR/Kalman *filter* (Buku 78); aplikasi proses industri multi-loop (Buku 79); kendali adaptif dan prediktif MPC (Buku 80); ringkasan delapan rujukan utama terverifikasi.</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kendali digital klasik yang dituntaskan di Buku 77 merupakan prasyarat operasional bagi hampir seluruh skema kendali berbasis komputer modern (MIMO, optimal, maupun prediktif).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Langkah transisi belajar: (1) kuasai model ruang keadaan diskrit (Bab 75 & Buku 77 Bab 3) sebelum mempelajari LQR diskrit di Buku 78; (2) kombinasikan PID diskrit + anti-windup (Bab 12) dengan kaskade dan *feedforward* di Buku 79; (3) terapkan pengetahuan tunda waktu dan batasan numerik (Bab 13 & 16) saat mempelajari optimasi horizon terbatas MPC di Buku 80.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Seluruh isi Buku 77 berdiri di atas delapan sumber primer terverifikasi: Franklin, Powell, & Workman (1998; eEdition-2 2022), Ogata (1995), Åström & Wittenmark (1997; cetak ulang 2011), Fadali & Visioli (2020), Franklin, Powell, & Emami-Naeini (2020), Åström & Hägglund (2006), Nise (2019), serta IEEE Std 754-2019. Latihan: pilih satu topik proyek Anda dan identifikasi satu bab dari rujukan utama tersebut untuk pendalaman lanjutan.</p>
  <h4>Batas Cakupan</h4>
  <p>Buku 77 tidak mengklaim kelengkapan teori kendali optimal, stokastik, maupun pembelajaran mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup rangkaian Buku 77 secara utuh dan menghubungkan pembaca dengan Buku 78, 79, dan 80 pada rumpun Teori Sistem Kendali.</p>
  <h4>Kesalahan umum</h4>
  <p>Melompat langsung ke perancangan MPC atau *observer* Kalman digital tanpa menguasai pencuplikan, tunda ZOH, dan batasan numerik dasar.</p>
  </details>
</details>

<h1>Kompensasi dan Desain: Lead, Lag, dan Lag–Lead</h1>

<p><strong>Identitas Berkas:</strong> Bidang 02. TEKNIK MESIN | Cabang 02. Kontrol Mekatronika dan Robotika | Rumpun Teori Sistem Kendali | Blueprint Buku 76</p>

<p><strong>Batas Cakupan:</strong> Desain kompensator terstruktur: compensator lead (percepatan respons, penambahan phase margin), lag (perbaikan steady-state error tanpa mengorbankan stabilitas), lag–lead (keduanya); desain via root locus dan via Bode; pemilihan spesifikasi (phase margin, gain crossover, error konstanta); perbandingan dengan PID — kapan masing-masing dipakai; penguat umpan balik sederhana; noise amplification trade-off; contoh desain lengkap dengan verifikasi. TIDAK membahas kompensator feedforward (milik Buku 79 (Kontrol Mekatronika dan Robotika)), tidak membahas kendali diskrit (milik Buku 77 (Kontrol Mekatronika dan Robotika)), dan tidak membahas LQR/optimal (milik Buku 78 (Kontrol Mekatronika dan Robotika)).</p>

<details>
<summary><h2>Daftar Sumber Primer &amp; Rujukan Utama</h2></summary>
<ol>
  <li><strong>Ogata, K. (2010).</strong> <em>Modern Control Engineering</em> (5th ed.). Pearson. ISBN-13: 978-0-13-615673-4. URL: <a href="https://www.pearson.com/en-us/subject-catalog/p/modern-control-engineering/P200000003521/9780136156734">https://www.pearson.com/en-us/subject-catalog/p/modern-control-engineering/P200000003521/9780136156734</a></li>
  <li><strong>Nise, N. S. (2019).</strong> <em>Control Systems Engineering</em> (8th ed.). John Wiley &amp; Sons. ISBN-13: 978-1-119-47422-7. URL: <a href="https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/control-systems-engineering-8th-edition-p-9781119474227">https://www.wiley.com/en-us/shop/general-introductory-electrical-electronics-engineering/control-systems-engineering-8th-edition-p-9781119474227</a></li>
  <li><strong>Dorf, R. C., &amp; Bishop, R. H. (2022).</strong> <em>Modern Control Systems</em> (14th ed.). Pearson. ISBN-13: 978-0-13-730709-8. URL: <a href="https://www.pearson.com/en-us/subject-catalog/p/modern-control-systems/P200000003484/9780137307098">https://www.pearson.com/en-us/subject-catalog/p/modern-control-systems/P200000003484/9780137307098</a></li>
  <li><strong>Franklin, G. F., Powell, J. D., &amp; Emami-Naeini, A. (2019).</strong> <em>Feedback Control of Dynamic Systems</em> (8th ed.). Pearson. ISBN-13: 978-0-13-468571-7. URL: <a href="https://www.pearson.com/en-us/pearsonplus/p/9780137516834">https://www.pearson.com/en-us/pearsonplus/p/9780137516834</a></li>
  <li><strong>Golnaraghi, F., &amp; Kuo, B. C. (2017).</strong> <em>Automatic Control Systems</em> (10th ed.). McGraw-Hill Education. ISBN-13: 978-1-259-64383-5. URL: <a href="https://www.mheducation.com/highered/mhp/product/automatic-control-systems-tenth-edition.html">https://www.mheducation.com/highered/mhp/product/automatic-control-systems-tenth-edition.html</a></li>
  <li><strong>Åström, K. J., &amp; Murray, R. M. (2020).</strong> <em>Feedback Systems: An Introduction for Scientists and Engineers</em> (2nd ed., v3.1.5). Princeton University Press. URL: <a href="https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf">https://www.cds.caltech.edu/~murray/books/AM08/pdf/fbs-public_24Jul2020.pdf</a></li>
</ol>
</details>

<h2>Daftar Bab Buku 76</h2>
<details>
<summary><h2>Bab 1: Kedudukan Kompensasi Klasik dalam Rekayasa Kendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan posisi kompensator lead, lag, dan lag–lead di antara analisis domain waktu/frekuensi serta pengendali PID dan kendali modern.</p>
  <details>
  <summary><h3>A. Keterbatasan penguat proporsional tunggal pada lup tertutup</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sekadar menaikkan penguatan K tidak dapat memenuhi spesifikasi transien dan galat keadaan tunak secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan konflik mendasar antara galat keadaan tunak, kecepatan respons, dan margin kestabilan pada sistem umpan balik satu derajat kebebasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pengaruh kenaikan penguatan K terhadap konstanta galat Kp/Kv/Ka</li>
    <li>pergeseran kutub lup tertutup pada bidang-s</li>
    <li>penurunan margin fasa (PM) akibat pergeseran frekuensi persilangan penguatan ωgc.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>G(s) fungsi alih plant; K penguatan proporsional skalar; Kv = lim(s→0) s·K·G(s) konstanta galat kecepatan (s⁻¹); PM = 180° + ∠L(jωgc) margin fasa (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan fungsi alih lup terbuka L(s)=K·G(s). 2) Hitung K minimum untuk memenuhi batas e_ss. 3) Evaluasi PM dan rasio redaman ζ pada nilai K tersebut. 4) Identifikasi pelanggaran spesifikasi transien.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk plant G(s)=1/[s(s+2)], syarat e_ss ≤ 0,1 pada masukan ramp menuntut Kv = K/2 ≥ 10, sehingga K ≥ 20. Pada K=20, ωn = √20 ≈ 4,47 rad/s dan ζ = 2/(2·4,47) ≈ 0,224 (overshoot ≈ 48,7%). Latihan: hitung ζ bila syarat e_ss diperketat menjadi 0,05.</p>
  <h4>Batas Cakupan</h4><p>Hanya menganalisis sistem linear tak-ubah waktu (LTI) umpan balik satuan; tidak membahas saturasi aktuator maupun dinamika tak-linear.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan analisis domain waktu (Buku 71) dan kestabilan (Buku 72), serta menjadi dasar mengapa kompensator dinamis dibutuhkan pada Bab 2. Rujukan: Ogata (2010), Bab 6–7; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan K selalu mempercepat waktu penetapan (settling time) tanpa memperhitungkan penurunan ζ yang justru memperpanjang osilasi.</p>
  </details>
  <details>
  <summary><h3>B. Taksonomi kompensator: seri, umpan balik, dan paralel</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konfigurasi pemasangan kompensator Gc(s) terhadap plant Gp(s) dan sensor H(s).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih topologi kompensasi seri (kaskade), umpan balik minor, atau paralel sesuai akses sinyal dan kendala fisik aktuator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kompensasi seri L(s)=Gc(s)Gp(s)H(s)</li>
    <li>kompensasi umpan balik minor untuk meredam resonansi lokal</li>
    <li>konsekuensi impedansi dan pembebanan pada jaringan pasif vs aktif.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gc(s) fungsi alih kompensator; Gp(s) plant; H(s) sensor; Gcl(s) fungsi alih lup tertutup.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi titik injeksi sinyal yang tersedia. 2) Turunkan Gcl(s) untuk topologi seri vs umpan balik minor. 3) Bandingkan sensitivitas S(s)=1/(1+L(s)) terhadap gangguan plant.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penggerak motor DC dengan penguat tegangan, kompensasi seri dipasang sebelum penguat daya (daya rendah), sedangkan umpan balik takometer (minor loop) membentuk H_minor(s)=Kt·s untuk menambah redaman sebelum lup posisi ditutup. Latihan: turunkan Gcl(s) jika Gc(s)=K(s+z)/(s+p) dipasang di jalur umpan balik.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kompensasi seri dan umpan balik minor; kompensator feedforward dibahas terpisah di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan topologi untuk seluruh prosedur desain Bab 4–13. Rujukan: Dorf &amp; Bishop (2022), Bab 10; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memasang kompensator aktif berdaya rendah langsung setelah penguat daya tinggi tanpa memisahkan kebutuhan level sinyal dan impedansi.</p>
  </details>
  <details>
  <summary><h3>C. Ringkasan kompensator lead, lag, dan lag–lead</h3></summary>
  <p><strong>Catatan:</strong> Peta cepat fungsi masing-masing jaringan kompensator dalam domain s dan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan masalah kinerja tertentu (transien lambat, PM kecil, e_ss besar, atau keduanya) ke pilihan jaringan kompensator yang tepat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lead (zc &lt; pc) menambah fasa positif dan memperlebar bandwidth</li>
    <li>lag (pc &lt; zc) menaikkan penguatan DC relatif terhadap frekuensi tinggi</li>
    <li>lag–lead menggabungkan kedua efek secara terpisah pada pita frekuensi berbeda.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>zc = 1/τ nol kompensator; pc = 1/(ατ) kutub lead (0&lt;α&lt;1); pc = 1/(βτ) kutub lag (β&gt;1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan nilai e_ss aktual vs target. 2) Bandingkan PM dan ωgc aktual vs target. 3) Pilih lag jika transien sudah baik tetapi e_ss buruk; pilih lead jika e_ss baik tetapi PM/kecepatan kurang; pilih lag–lead jika keduanya gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem posisi yang memiliki PM = 22° dan Kv = 2 s⁻¹ (target PM ≥ 50°, Kv ≥ 20 s⁻¹) memerlukan kompensator lag–lead karena lag saja menurunkan ωgc dan memperburuk kecepatan, sementara lead saja menaikkan bandwidth terlalu jauh. Latihan: tentukan pilihan jaringan untuk sistem dengan PM = 58°, ts = 1,2 s, dan e_ss ramp = 0,25 (target 0,025).</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan jaringan orde satu dan orde dua dasar; jaringan notch atau kompensator orde tinggi tidak dibahas di buku ini.</p>
  <h4>Keterkaitan</h4><p>Rangkuman ini dirinci secara matematis pada Bab 2 (lead), Bab 3 (lag), dan Bab 12–13 (lag–lead). Rujukan: Ogata (2010), Bab 6; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Tertukar antara posisi relatif kutub dan nol: mengira kutub lebih dekat ke sumbu imajiner menghasilkan efek lead padahal itu adalah lag.</p>
  </details>
  <details>
  <summary><h3>D. Keterkaitan kompensator dengan fungsi alih lup dan sensitivitas</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk L(jω) terhadap kinerja pelacakan, penolakan gangguan, dan kepekaan derau sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menafsirkan trade-off fundamental S(jω) + T(jω) = 1 saat membentuk respons frekuensi dengan kompensator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fungsi sensitivitas S(s)=1/(1+L(s)) dan sensitivitas komplementer T(s)=L(s)/(1+L(s))</li>
    <li>kebutuhan |L| besar di frekuensi rendah dan |L| kecil di frekuensi tinggi (roll-off).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S(s) sensitivitas gangguan; T(s) sensitivitas komplementer; d gangguan beban; n derau pengukuran sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis Y(s)=T(s)R(s)+S(s)D(s)-T(s)N(s). 2) Periksa pita frekuensi dominan masing-masing sinyal r, d, dan n. 3) Tetapkan batas minimum |L| di ω &lt; ω_d dan batas maksimum |L| di ω &gt; ω_n.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gangguan getaran mesin berada di ω ≤ 2 rad/s dan derau enkoder dominan di ω ≥ 200 rad/s, kompensator harus menjaga |L(j2)| ≥ 20 dB (S ≤ 0,1) dan |L(j200)| ≤ -26 dB (T ≤ 0,05). Latihan: hitung |S(jω)| jika |L(jω)| = 1 dan ∠L(jω) = -135°.</p>
  <h4>Batas Cakupan</h4><p>Analisis bersifat SISO linear; sistem MIMO dengan interaksi kanal lintas-frekuensi berada di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Konsep S dan T menjadi dasar pembahasan penguatan derau (noise amplification) di Bab 15 dan verifikasi di Bab 18. Rujukan: Åström &amp; Murray (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menekan |S(jω)| di seluruh pita frekuensi secara bersamaan tanpa menyadari bahwa identitas S+T=1 memaksa T(jω) membesar atau beresonansi.</p>
  </details>
  <details>
  <summary><h3>E. Batas antara kompensasi klasik, PID, dan kendali lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan buku ini secara tepat di dalam rumpun Teori Sistem Kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kapan kompensasi lead/lag/lag–lead lebih tepat dibandingkan PID, feedforward, kendali diskrit, atau LQR.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan struktural Lead ≈ PD terfilter, Lag ≈ PI ber-gain DC berhingga, Lag–Lead ≈ PID terfilter</li>
    <li>prasyarat model fungsi alih LTI kontinu.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PD/PI/PID pengendali tiga-aksi; LQR regulator kuadratik linear; T_s periode pencuplikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa ketersediaan model kontinu G(s). 2) Evaluasi apakah batas derau frekuensi tinggi menuntut filter kutub nyata. 3) Pilih metode sesuai arsitektur perangkat keras (analog op-amp/RC atau digital emulasi kontinu).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengontrol servo analog dengan keterbatasan tegangan catu, lead RC teredam memiliki batas penguatan frekuensi tinggi 1/α yang pasti, berbeda dari aksi D ideal tak-terbatas. Latihan: tuliskan korespondensi parameter antara Gc(s)=Kc(τs+1)/(ατs+1) dan PD terfilter Kp(1 + Td·s/(1 + Td·s/N)).</p>
  <h4>Batas Cakupan</h4><p>Buku ini tidak membahas perancangan feedforward (Buku 79), implementasi diskrit/transformasi-z (Buku 77), maupun LQR/optimal (Buku 78).</p>
  <h4>Keterkaitan</h4><p>Mengacu pada Buku 71–75 sebagai prasyarat, serta menyiapkan transisi ke perbandingan mendalam kompensator vs PID di Bab 14. Rujukan: Franklin, Powell, &amp; Emami-Naeini (2019), Bab 6; Åström &amp; Murray (2020), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kompensator lag–lead selalu usang karena adanya PID digital, padahal struktur pole-zero eksplisitnya tetap menjadi dasar filterisasi PID industri.</p>
  </details>
  <details>
  <summary><h3>F. Alur kerja iteratif desain kompensator dari spesifikasi hingga verifikasi</h3></summary>
  <p><strong>Catatan:</strong> Prosedur baku tujuh langkah untuk menyelesaikan setiap soal desain kompensator secara auditable.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan alur kerja desain yang sistematis: spesifikasi, evaluasi plant, sintesis, analisis frekuensi/bidang-s, simulasi transien, cek usaha kendali, dan iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penerjemahan kebutuhan mekanis (%OS, ts, tr, e_ss) menjadi spesifikasi desain (ζ, ωn, PM, ωgc, Kp/Kv/Ka)</li>
    <li>siklus iterasi ketika spesifikasi saling bertentangan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>%OS persentase overshoot; ts waktu penetapan (kriteria 2% atau 5%); tr waktu naik; u_max usaha kendali puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan spesifikasi kinerja dan batas aktuator. 2) Evaluasi L_0(s) tanpa kompensasi. 3) Hitung kebutuhan fasa/penguatan. 4) Rancang Gc(s). 5) Verifikasi PM, GM, ωgc, dan e_ss. 6) Uji respons langkah/ramp dan u(t). 7) Iterasi bila gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aktuator katup hidrolik dengan batas buka maksimum 100%, desain lead yang lulus PM = 55° tetapi memicu u(0+) = 240% pada langkah satuan harus direvisi dengan menurunkan ωgc target atau membatasi 1/α. Latihan: susun daftar periksa verifikasi 7 langkah untuk motor servo posisi.</p>
  <h4>Batas Cakupan</h4><p>Verifikasi difokuskan pada simulasi kontinu dan perhitungan analitis; pengujian HIL/firmware tertanam berada di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjadi kerangka kerja induk bagi seluruh contoh desain lengkap pada Bab 16–19. Rujukan: Dorf &amp; Bishop (2022), Bab 10; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Berhenti segera setelah syarat sudut atau margin fasa terpenuhi tanpa memverifikasi respons langkah tertutup dan usaha kendali awal u(0+).</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Anatomi Jaringan Kompensator Lead dan Respons Fasa</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan struktur kutub–nol, respons frekuensi, dan realisasi fisik dasar dari jaringan kompensator lead.</p>
  <details>
  <summary><h3>A. Fungsi alih kanonik lead dan syarat 0 &lt; α &lt; 1</h3></summary>
  <p><strong>Catatan:</strong> Dua bentuk penulisan standar kompensator lead (bentuk konstanta waktu dan bentuk kutub–nol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi antara bentuk konstanta waktu Kc·α·(τs+1)/(ατs+1) dan bentuk pole–zero Kc·(s+zc)/(s+pc) tanpa kehilangan faktor penguatan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Hubungan zc = 1/τ, pc = 1/(ατ), dan rasio α = zc/pc ∈ (0,1)</li>
    <li>penguatan DC sebesar Kc·α dan penguatan frekuensi tinggi sebesar Kc.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>α parameter atenuasi (0&lt;α&lt;1); τ konstanta waktu nol (s); Kc penguatan frekuensi tinggi; zc, pc besaran nol dan kutub (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis Gc(s) dalam bentuk yang diberikan. 2) Faktorkan zc dan pc sehingga koefisien s bernilai 1. 3) Hitung α = zc/pc dan pastikan α &lt; 1. 4) Periksa penguatan DC Gc(0) = Kc·α.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompensator Gc(s) = 5(s+2)/(s+10) memiliki zc=2 rad/s, pc=10 rad/s, α=0,2, τ=0,5 s, Kc=5, penguatan DC = 5×0,2 = 1 (0 dB), dan penguatan frekuensi tinggi = 5 (+13,98 dB). Latihan: ubah Gc(s) = 2(0,25s+1)/(0,05s+1) ke bentuk pole–zero dan hitung Gc(0).</p>
  <h4>Batas Cakupan</h4><p>Membahas jaringan lead satu-tahap (orde satu); kaskade lead multi-tahap dibahas pada Bab 8.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penurunan sudut fasa maksimum pada subbab 2B dan desain Bode di Bab 7–8. Rujukan: Ogata (2010), Bab 6-6 &amp; 7-11.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung penguatan DC karena mengabaikan faktor α saat beralih dari bentuk konstanta waktu ke bentuk monik (s+zc)/(s+pc).</p>
  </details>
  <details>
  <summary><h3>B. Penurunan frekuensi dan sudut fasa maksimum φm</h3></summary>
  <p><strong>Catatan:</strong> Derivasi analitis lokasi puncak fasa ωm dan hubungan eksak antara α dan φm.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sudut fasa maksimum φm yang diberikan oleh jaringan lead serta frekuensi geometrik tengah ωm di mana puncak fasa terjadi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Fasa ∠Gc(jω) = arctan(ωτ) − arctan(αωτ)</li>
    <li>titik stasioner ωm = 1/(τ√α) = √(zc·pc)</li>
    <li>hubungan sin(φm) = (1−α)/(1+α).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>φm sudut fasa lead maksimum (°); ωm frekuensi puncak fasa (rad/s); |Gc(jωm)|/Gc(0) = 1/√α.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Turunkan d∠Gc(jω)/dω = 0 untuk membuktikan ωm = 1/(τ√α). 2) Substitusi ωm ke persamaan sin(φm). 3) Balik rumus menjadi α = (1−sin φm)/(1+sin φm). 4) Hitung lonjakan magnitudo 20·log10(1/√α) dB pada ωm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target φm = 45°, α = (1 − 0,7071)/(1 + 0,7071) = 0,1716. Jika ωm = 6 rad/s, maka zc = ωm√α = 2,485 rad/s dan pc = ωm/√α = 14,485 rad/s; lonjakan magnitudo di ωm sebesar 20·log10(1/√0,1716) = 7,66 dB. Latihan: hitung α dan lonjakan magnitudo untuk φm = 30° dan φm = 50°.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk jaringan lead standar satu-tahap dengan satu nol dan satu kutub nyata negatif.</p>
  <h4>Keterkaitan</h4><p>Rumus ini dipakai langsung pada prosedur desain Bode lead di Bab 7 dan evaluasi batas penguatan derau di Bab 15. Rujukan: Nise (2019), Bab 11; Ogata (2010), Bab 7-11.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan ωm pada frekuensi rata-rata aritmetika (zc+pc)/2 alih-alih rata-rata geometrik √(zc·pc).</p>
  </details>
  <details>
  <summary><h3>C. Kurva magnitudo dan fasa Bode jaringan lead</h3></summary>
  <p><strong>Catatan:</strong> Sketsa asimtotik dan koreksi galat pada frekuensi sudut zc, ωm, dan pc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca karakteristik penyaring lolos-tinggi (high-pass shelf) jaringan lead pada diagram Bode secara cepat dan akurat.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kemiringan asimtotik 0 dB/dekade (ω &lt; zc), +20 dB/dekade (zc &lt; ω &lt; pc), 0 dB/dekade (ω &gt; pc)</li>
    <li>koreksi +3 dB di zc dan −3 dB di pc</li>
    <li>simetri fasa terhadap sumbu log(ω) di sekitar ωm.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>M_dB = 20·log10|Gc(jω)| magnitudo desibel (dB); dec dekade (rasio frekuensi 10:1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot garis dasar DC pada 20·log10(Kc·α) dB. 2) Naikkan +20 dB/dekade mulai dari zc hingga pc. 3) Ratakan di 20·log10(Kc) dB. 4) Plot puncak fasa φm di ωm dan titik tengah sekitar setengah dekade dari masing-masing sudut.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan Kc·α = 1, zc = 2 rad/s, pc = 20 rad/s (α = 0,1), penguatan naik 20 dB tepat dalam 1 dekade (2 ke 20 rad/s), dengan puncak fasa φm = arcsin(9/11) = 54,9° pada ωm = √40 ≈ 6,32 rad/s. Latihan: sketsa Bode magnitudo dan fasa untuk zc = 1 rad/s, pc = 5 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis jaringan non-minimum phase (zero di RHP).</p>
  <h4>Keterkaitan</h4><p>Menjadi blok penyusun penjumlahan grafis pada desain Bode Bab 7 dan Bab 13. Rujukan: Dorf &amp; Bishop (2022), Bab 10; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fakta bahwa kenaikan +20 dB/dekade antara zc dan pc ikut menggeser frekuensi persilangan penguatan ωgc ke kanan.</p>
  </details>
  <details>
  <summary><h3>D. Efek jaringan lead terhadap respons langkah dan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penambahan fasa positif memperkecil overshoot sekaligus memperpendek waktu naik dan waktu penetapan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan parameter lead (φm, ωm) dengan perbaikan metrik domain waktu (tr, ts, %OS).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Peningkatan ωgc meningkatkan bandwidth sistem tertutup ωBW ≈ 1,3–1,8·ωgc (tergantung PM)</li>
    <li>penurunan overshoot mengikuti korelasi ζ ≈ PM/100 (untuk PM &lt; 70°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ωBW bandwidth tertutup −3 dB (rad/s); tr waktu naik; ts waktu penetapan 2%.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung estimasi ζ sebelum dan sesudah kompensasi dari perubahan PM. 2) Perkirakan perubahan ts ≈ 4/(ζ·ωn) akibat naiknya ωgc. 3) Konfirmasi apakah nol kompensator zc dekat dengan kutub tertutup sehingga menimbulkan overshoot tambahan (zero effect).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika PM meningkat dari 25° ke 50° dan ωgc naik dari 3 rad/s menjadi 6 rad/s, maka ζ naik kira-kira dari 0,25 ke 0,50 dan produk ζωn naik sekitar 4 kali lipat, memangkas ts secara drastis. Latihan: periksa apakah penempatan zc terlalu dekat ke sumbu imajiner memunculkan lonjakan awal respons langkah.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi ζ ≈ PM/100 hanya sah untuk sistem dominan orde dua tanpa pengaruh zero dekat origin.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan parameter frekuensi ke spesifikasi domain waktu Buku 71 dan menjadi dasar pemilihan target PM di Bab 11. Rujukan: Åström &amp; Murray (2020), Bab 10; Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan rumus pendekatan orde dua ketika zero kompensator berada dekat pasangan kutub kompleks dominan sehingga %OS aktual jauh lebih tinggi dari prediksi.</p>
  </details>
  <details>
  <summary><h3>E. Realisasi rangkaian pasif RC dan aktif op-amp jaringan lead</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan fungsi alih lead dari jaringan resistor–kapasitor serta penguat operasional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang nilai komponen R dan C realistis dengan memperhatikan efek pembebanan (loading effect) antar-tahap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jaringan RC pasif: Eo/Ei = α(R1Cs+1)/(αR1Cs+1) dengan α = R2/(R1+R2) dan τ = R1C</li>
    <li>kelemahan: atenuasi DC α yang memerlukan penguat kompensasi Kc = 1/α.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R1, R2 hambatan (Ω); C kapasitansi (F); Zo impedansi keluaran; Zin impedansi masukan tahap berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih nilai C standar (mis. 0,1 µF–10 µF) agar R berada di rentang 1 kΩ–100 kΩ. 2) Hitung R1 = τ/C. 3) Hitung R2 = R1·α/(1−α). 4) Sisipkan penyangga (voltage follower) op-amp bila tahap berikutnya berimpedansi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk τ = 0,2 s dan α = 0,2, pilih C = 10 µF sehingga R1 = 20 kΩ dan R2 = 20 kΩ × (0,2/0,8) = 5 kΩ. Tambahkan penguat non-inverting sebesar 1/α = 5 untuk mempertahankan penguatan DC 1. Latihan: hitung ulang R1 dan R2 untuk C = 2,2 µF agar tidak terlalu besar secara fisik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemilihan toleransi komponen termal, kebocoran kapasitor elektrolitik, atau desain PCB (Buku 66).</p>
  <h4>Keterkaitan</h4><p>Realisasi fisik ini membandingkan keterbatasan perangkat keras terhadap implementasi kompensator lag pada Bab 3E dan lag–lead pada Bab 12. Rujukan: Ogata (2010), Bab 6-6; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan dua jaringan RC pasif secara seri tanpa buffer sehingga rasio transfer tidak lagi sama dengan hasil kali masing-masing jaringan akibat pembebanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Anatomi Jaringan Kompensator Lag dan Penguatan Statik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah struktur kompensator lag untuk memperbaiki galat keadaan tunak tanpa mendorong frekuensi persilangan penguatan ke daerah tak stabil.</p>
  <details>
  <summary><h3>A. Fungsi alih kanonik lag dan syarat β &gt; 1</h3></summary>
  <p><strong>Catatan:</strong> Bentuk standar kompensator lag dengan kutub lebih dekat ke origin dibandingkan nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jaringan lag dari letak pole–zero serta menghitung rasio penguatan DC terhadap frekuensi tinggi β.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gc(s) = Kc·β·(τs+1)/(βτs+1) = Kc·(s+zc)/(s+pc) dengan β = zc/pc &gt; 1, zc = 1/τ, pc = 1/(βτ).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>β faktor atenuasi frekuensi tinggi (&gt;1); zc nol lag (rad/s); pc kutub lag (rad/s); Kc penguatan frekuensi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan pc &lt; zc sehingga sistem bersifat lag. 2) Hitung β = zc/pc. 3) Verifikasi bahwa penguatan DC adalah Kc·β dan penguatan di ω ≫ zc adalah Kc.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompensator Gc(s) = (s+0,2)/(s+0,02) memiliki zc=0,2 rad/s, pc=0,02 rad/s, β = 10, Kc = 1, sehingga penguatan DC = 10 (+20 dB) dan penguatan frekuensi tinggi = 1 (0 dB). Latihan: tentukan β dan penguatan DC untuk Gc(s) = 4(s+0,5)/(s+0,05).</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas jaringan lag orde satu; kompensator integrator murni (PI) dibahas sebagai kasus batas β→∞ pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Kebalikan struktural dari jaringan lead pada Bab 2A dan menjadi bahan baku desain lag Bab 5 serta Bab 9. Rujukan: Ogata (2010), Bab 6-7 &amp; 7-12.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompensator lag bekerja dengan menaikkan penguatan di frekuensi crossover, padahal strategi standarnya justru mempertahankan atau menurunkan penguatan di frekuensi tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Aturan penempatan nol lag satu dekade di bawah ωgc</h3></summary>
  <p><strong>Catatan:</strong> Mengapa frekuensi sudut nol zc ditempatkan jauh di bawah frekuensi persilangan baru ωgc' agar kontribusi fasa negatif tetap kecil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas atas penempatan zc untuk menjaga kehilangan fasa akibat lag tidak melampaui 5°–12°.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut lag ∠Gc(jω) = arctan(ω/zc) − arctan(ω/pc)</li>
    <li>pada ω = 10·zc dan β = 10, fasa lag = arctan(10) − arctan(100) = −5,14°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ωgc' frekuensi persilangan penguatan baru (rad/s); Δφ_lag kehilangan fasa negatif akibat jaringan lag (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari ωgc' di mana fasa plant memenuhi PM target + cadangan (5°–12°). 2) Pilih zc = ωgc'/10 (atau ωgc'/5 untuk respons lebih cepat). 3) Hitung pc = zc/β. 4) Cek ∠Gc(jωgc') eksak untuk memastikan margin fasa terpenuhi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ωgc' = 1,5 rad/s dan β = 10, letakkan zc = 0,15 rad/s dan pc = 0,015 rad/s. Sudut fasa pada ωgc' adalah arctan(10) − arctan(100) = −5,14°, yang dapat dikompensasi dengan mudah oleh cadangan 5°–6°. Latihan: hitung fasa lag di ωgc' jika zc dipilih sebesar ωgc'/5.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku jika kutub lag yang sangat lambat menimbulkan ekor transien lambat yang tidak dapat diterima aplikasi presisi tinggi.</p>
  <h4>Keterkaitan</h4><p>Merupakan inti prosedur desain Bode lag pada Bab 9 dan penjelasan ekor lambat pada subbab 3D. Rujukan: Nise (2019), Bab 11; Ogata (2010), Bab 7-12.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan nol lag terlalu dekat ke ωgc' sehingga fasa negatif sebesar −20° hingga −35° mengikis margin fasa dan memicu osilasi.</p>
  </details>
  <details>
  <summary><h3>C. Atenuasi frekuensi tinggi dan pemeliharaan kestabilan relatif</h3></summary>
  <p><strong>Catatan:</strong> Mekanisme penurunan magnitudo sebesar −20·log10(β) dB pada frekuensi tinggi untuk menggeser ωgc ke kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana jaringan lag menurunkan ωgc ke wilayah fasa plant yang lebih aman tanpa mengurangi konstanta galat DC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika penguatan DC telah dinaikkan oleh K agar Kv memenuhi spesifikasi, jaringan lag dengan Kc = 1/β mengembalikan penguatan frekuensi tinggi ke tingkat semula (−20·log10 β dB).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A_hf = −20·log10(β) atenuasi frekuensi tinggi (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Naikkan K sehingga Kv terpenuhi. 2) Plot Bode K·G(jω). 3) Temukan ωgc' baru yang memenuhi PM target + cadangan fasa. 4) Baca magnitudo dB di ωgc' dan tetapkan β = 10^(|L(jωgc')|_dB / 20).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika K·G(jω) memiliki magnitudo +16 dB di ωgc' = 0,8 rad/s tempat PM mencukupi, maka diperlukan β = 10^(16/20) ≈ 6,31 agar magnitudo turun tepat menjadi 0 dB di 0,8 rad/s. Latihan: hitung β yang dibutuhkan untuk atenuasi 24 dB.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan fasa plant monoton turun di sekitar ωgc'; plant dengan fasa non-monoton atau resonansi tajam memerlukan evaluasi grafik penuh.</p>
  <h4>Keterkaitan</h4><p>Prinsip atenuasi ini juga menjadi langkah kedua pada desain lag–lead di Bab 13. Rujukan: Dorf &amp; Bishop (2022), Bab 10; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menyertakan faktor Kc = 1/β saat menuliskan Gc(s) setelah menentukan β dari grafik Bode.</p>
  </details>
  <details>
  <summary><h3>D. Efek samping kutub–nol dekat origin: ekor transien lambat</h3></summary>
  <p><strong>Catatan:</strong> Mengapa pasangan pole–zero dekat sumbu imajiner menghasilkan residu eksponensial lambat pada respons waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi dan membatasi durasi ekor lambat (slow tail) agar tidak memperpanjang settling time aktual melebihi target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena pc &lt; zc sangat kecil, residu respons langkah mengandung suku A·e^(−pc·t) dengan konstanta waktu besar τ_tail = 1/pc.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>τ_tail = 1/pc konstanta waktu ekor lambat (s); ts_tail ≈ 4/pc.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung residu parsial pada kutub tertutup dekat pc. 2) Bandingkan magnitudo residu terhadap batas toleransi settling time (2% atau 5%). 3) Jika ekor terlalu panjang, geser zc sedikit menjauhi origin (dengan kompensasi cadangan PM).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kompensator (s+0,1)/(s+0,01), meskipun pole dominan memberi ts ≈ 2 s, keberadaan kutub di −0,01 dapat menyisakan selisih 3% yang baru meluruh dalam beberapa puluh detik bila rasio jarak pc–zc terlalu lebar. Latihan: analisis apakah rasio β kecil mengurangi amplitudo residu ekor lambat.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi sistem linear kontinu; pada aktuator dengan gesekan statik (stiction), ekor kecil juga berisiko tidak pernah mencapai nol.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterbatasan lag dibanding lag–lead (Bab 12) dan PI murni (Bab 14). Rujukan: Franklin et al. (2019), Bab 5–6; Åström &amp; Murray (2020), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap waktu penetapan 2% pasti sama dengan prediksi kutub kompleks dominan 4/(ζωn) tanpa memeriksa simulasi penuh selama 50–100 detik untuk ekor lag.</p>
  </details>
  <details>
  <summary><h3>E. Realisasi rangkaian pasif RC dan aktif op-amp jaringan lag</h3></summary>
  <p><strong>Catatan:</strong> Struktur rangkaian R1, R2, dan C untuk menghasilkan fungsi alih lag secara analog.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai komponen R1, R2, dan C yang memenuhi nilai β dan τ tertentu dengan rasio impedansi aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada jaringan lag pasif, C dipasang seri dengan R2 pada cabang shunt: Eo/Ei = (R2Cs+1)/[(R1+R2)Cs+1], sehingga β = (R1+R2)/R2 dan τ = R2C.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R1, R2 hambatan (Ω); C kapasitansi (F); τ = R2C konstanta waktu nol (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih β &gt; 1 dan τ = 1/zc. 2) Pilih kapasitor C standar. 3) Hitung R2 = τ/C. 4) Hitung R1 = (β−1)·R2. 5) Evaluasi apakah R1 terlalu besar (rentan derau termal/arus bias op-amp).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk β = 10 dan zc = 0,2 rad/s (τ = 5 s), pilih C = 10 µF maka R2 = 500 kΩ dan R1 = 4,5 MΩ. Nilai MΩ rawan derau arus bias, sehingga dalam praktik dipilih op-amp FET atau kapasitor film lebih besar (mis. 47 µF). Latihan: hitung R1 dan R2 jika C dinaikkan menjadi 47 µF.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis derau termal Johnson maupun kompensasi arus bias masukan op-amp.</p>
  <h4>Keterkaitan</h4><p>Melengkapi realisasi lead (Bab 2E) dan menjadi landasan rangkaian jembatan lag–lead pada Bab 12E. Rujukan: Ogata (2010), Bab 6-7; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai resistor puluhan megaohm di lingkungan industri lembap tanpa menyadari arus bocor PCB akan menggeser kutub lag secara signifikan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Desain Kompensator Lead melalui Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu perancangan letak nol, kutub, dan penguatan lead pada bidang-s memakai kriteria sudut dan magnitudo tempat kedudukan akar.</p>
  <details>
  <summary><h3>A. Penerjemahan spesifikasi domain waktu ke kutub dominan sd</h3></summary>
  <p><strong>Catatan:</strong> Mengubah target %OS dan ts atau tp menjadi koordinat kompleks sd = −σ ± jωd pada bidang-s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan wilayah target kutub tertutup dominan yang memenuhi spesifikasi transien secara simultan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>ζ = −ln(%OS/100) / √[π² + ln²(%OS/100)]</li>
    <li>σ = 4/ts (kriteria 2%) atau 3/ts (5%)</li>
    <li>ωn = σ/ζ</li>
    <li>ωd = ωn√(1−ζ²).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sd kutub tertutup dominan target; σ laju peluruhan (rad/s); ωd frekuensi osilasi teredam (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ζ minimum dari %OS maksimum. 2) Hitung σ minimum dari ts maksimum. 3) Tentukan ωd minimum dari tp atau ωn. 4) Plot sd = −σ + jωd pada bidang-s.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk %OS ≤ 10% dan ts(2%) ≤ 2 s: ζ ≥ 0,5912, σ ≥ 2,0 rad/s, sehingga ωn = 2/0,5912 = 3,383 rad/s dan ωd = 3,383√(1−0,5912²) = 2,728 rad/s, memberi sd = −2,0 + j2,728. Latihan: hitung sd untuk %OS ≤ 16% dan ts(2%) ≤ 1,5 s.</p>
  <h4>Batas Cakupan</h4><p>Korelasi eksak hanya berlaku bagi sistem orde dua murni tanpa zero dekat origin.</p>
  <h4>Keterkaitan</h4><p>Menggunakan konsep domain waktu Buku 71 dan menjadi input wajib bagi perhitungan defisiensi sudut di subbab 4B. Rujukan: Nise (2019), Bab 9; Ogata (2010), Bab 6-6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menerima sd hasil hitungan orde dua tanpa menyadari bahwa nol kompensator lead akan menambah sedikit overshoot pada respons akhir.</p>
  </details>
  <details>
  <summary><h3>B. Kriteria sudut dan perhitungan defisiensi sudut φ</h3></summary>
  <p><strong>Catatan:</strong> Mengukur kekurangan sudut fasa agar sd benar-benar berada pada cabang tempat kedudukan akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kontribusi sudut positif φ yang wajib disumbangkan oleh pasangan nol–kutub lead pada titik sd.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>∠Gc(sd) + ∠G(sd)H(sd) = ±180°(2k+1)</li>
    <li>defisiensi sudut φ = −180° − ∠G(sd)H(sd) (dinormalisasi ke rentang 0°–180°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>φ defisiensi sudut fasa (°); ∠Gc(sd) = θz − θp selisih sudut nol dan kutub kompensator terhadap sd.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Substitusi sd = −σ + jωd ke setiap faktor (s+zi) dan (s+pi) pada G(s)H(s). 2) Jumlahkan seluruh sudut nol dikurangi sudut kutub. 3) Hitung φ = 180° − (∠nol − ∠kutub) mod 360°.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(s) = K/[s(s+2)] dan sd = −2 + j2,728: sudut kutub di 0 adalah 180°−arctan(2,728/2) = 126,25°; sudut kutub di −2 adalah 90°. Total ∠G(sd) = −216,25°, sehingga φ = 216,25° − 180° = 36,25°. Latihan: hitung φ jika sd digeser ke −3 + j3.</p>
  <h4>Batas Cakupan</h4><p>Jika φ &gt; 65°–70°, desain lead satu-tahap cenderung menghasilkan kutub pc terlalu jauh ke kiri; pertimbangkan dua tahap lead.</p>
  <h4>Keterkaitan</h4><p>Hasil φ digunakan langsung pada strategi penempatan zc dan pc di subbab 4C. Rujukan: Ogata (2010), Bab 6-6; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Salah tanda saat menghitung sudut kutub di sebelah kiri titik sd (sudut diukur dari sumbu nyata positif, bukan dari sumbu nyata negatif).</p>
  </details>
  <details>
  <summary><h3>C. Strategi penempatan nol zc dan kutub pc lead</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan metode bisektris sudut, pembatalan kutub (pole–zero cancellation), dan penempatan zc tepat di bawah sd.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih pasangan (zc, pc) yang memenuhi sudut φ dengan penguatan Kc moderat dan efek zero minimal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Metode bisektris memaksimalkan jarak pc ke origin (memperkecil rasio pc/zc)</li>
    <li>metode pembatalan meniadakan satu kutub lambat plant tetapi terbatas bila kutub terlalu dekat origin.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>θz, θp sudut vektor dari −zc dan −pc menuju sd (°); garis horizontal melalui sd sebagai referensi bisektris.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tarik garis dari origin ke sd (sudut ψ). 2) Bagi sudut 180°−ψ menjadi dua sama besar (bisektris). 3) Tentukan θz = bisektris + φ/2 dan θp = bisektris − φ/2. 4) Cari perpotongan kedua sinar dengan sumbu nyata negatif untuk memperoleh −zc dan −pc.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sd = −2 + j2,728 (ψ = 126,25°, 180°−ψ = 53,75°, φ = 36,25°): sebagai langkah praktis, letakkan zc = 2 (membatalkan kutub −2) sehingga θz = 90° dan θp = 90°−36,25° = 53,75°, memberi pc = 2 + 2,728/tan(53,75°) = 4,00 rad/s. Latihan: bandingkan nilai α antara zc = 2 dan zc = 1,5.</p>
  <h4>Batas Cakupan</h4><p>Jangan membatalkan kutub yang tidak stabil (RHP) atau kutub tepat di s = 0.</p>
  <h4>Keterkaitan</h4><p>Nilai (zc, pc) kemudian dipakai untuk menghitung Kc melalui kriteria magnitudo pada subbab 4D. Rujukan: Ogata (2010), Bab 6-6; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih zc terlalu jauh di sebelah kiri sd sehingga sudut yang dibutuhkan gagal dicapai atau pc berpindah ke tak hingga.</p>
  </details>
  <details>
  <summary><h3>D. Kriteria magnitudo dan evaluasi penguatan Kc serta Kv baru</h3></summary>
  <p><strong>Catatan:</strong> Menentukan penguatan Kc agar kutub tertutup tepat berada di sd dan menghitung konstanta galat kecepatan baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung Kc secara akurat dari rasio panjang vektor dan mengevaluasi apakah perbaikan Kv sudah mencukupi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kc = 1 / [|Gc_unit(sd)| · |G(sd)H(sd)|]</li>
    <li>Kv_baru = lim(s→0) s·Kc·[(s+zc)/(s+pc)]·G(s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Gc_unit(s) = (s+zc)/(s+pc); Kc penguatan proporsional kompensator.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jarak |(sd+zc)|, |(sd+pc)|, dan tiap faktor G(sd). 2) Hitung Kc = (|sd+pc|·|penyebut G(sd)|)/(|sd+zc|·|pembilang G(sd)|). 3) Hitung Kv_baru = Kc·(zc/pc)·Kv_awal/K_awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan G(s)=1/[s(s+2)], zc=2, pc=4, sd=−2+j2,728: karena (s+2) saling batal, L(s)=Kc/[s(s+4)]. Maka Kc = |sd|·|sd+4| = √(4+7,442)·√(4+7,442) = 11,442. Kv_baru = 11,442/4 = 2,86 s⁻¹. Latihan: hitung galat ramp steady-state untuk Kv_baru tersebut.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi mengasumsikan seluruh kutub tambahan selain pasangan dominan terletak jauh di kiri s = −σ.</p>
  <h4>Keterkaitan</h4><p>Menjadi verifikasi akhir sebelum memeriksa kutub orde lebih tinggi pada subbab 4E. Rujukan: Nise (2019), Bab 9; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan penguatan plant bawaan saat menghitung Kc sehingga nilai Kv_baru meleset satu faktor konstan.</p>
  </details>
  <details>
  <summary><h3>E. Pemeriksaan kutub tertutup non-dominan dan efek zero</h3></summary>
  <p><strong>Catatan:</strong> Validasi bahwa asumsi dominansi orde dua tetap sah setelah jaringan lead dipasang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan kutub ketiga dan zero tertutup yang mungkin merusak prediksi %OS dan ts dari titik sd.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Syarat dominansi praktis: |Re(p_ketiga)| ≥ 5·|Re(sd)| dan tidak ada zero tertutup dekat −σ tanpa pasangan pembatal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_3 kutub non-dominan; K_res residu kutub tambahan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis persamaan karakteristik 1 + L(s) = 0. 2) Faktorkan seluruh akar tertutup selain sd dan sd*. 3) Periksa jarak relatif akar ketiga serta lokasi zc terhadap σ. 4) Uji respons langkah penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh pembatalan kutub L(s) = 11,442/[s(s+4)], fungsi alih tertutup tepat orde dua 11,442/(s²+4s+11,442) sehingga tidak ada zero tertutup dan respons %OS tepat 10,0% (ζ = 2/√11,442 = 0,591). Latihan: uji jika zc digeser ke 1,8 (tidak batal sempurna) dan temukan dipole kutub–nol dekat −2.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koreksi otomatis berbasis optimasi numerik (LQR/H-inf).</p>
  <h4>Keterkaitan</h4><p>Menutup desain lead root locus dan menjadi bahan perbandingan langsung dengan desain lag root locus di Bab 5. Rujukan: Franklin et al. (2019), Bab 5; Åström &amp; Murray (2020), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menghitung desain selesai hanya dari titik sd tanpa memfaktorkan persamaan karakteristik penuh untuk mengecek potensi kutub lambat tersembunyi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Desain Kompensator Lag melalui Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan teknik peningkatan konstanta galat keadaan tunak menggunakan dipole pole–zero dekat origin pada bidang-s tanpa mengubah lokasi kutub dominan secara berarti.</p>
  <details>
  <summary><h3>A. Prinsip dasar perbaikan Kv tanpa menggeser kutub dominan</h3></summary>
  <p><strong>Catatan:</strong> Bagaimana pasangan pole–zero yang saling berdekatan di dekat origin menaikkan rasio zc/pc tanpa mengganggu kriteria sudut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merumuskan syarat matematis agar kompensator lag menaikkan Kp/Kv/Ka sebesar faktor β dengan gangguan sudut di sd &lt; 5°.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sudut tambahan ∠Gc(sd) = ∠((sd+zc)/(sd+pc)) ≈ −5° hingga 0°</li>
    <li>panjang vektor |(sd+zc)/(sd+pc)| ≈ 1</li>
    <li>rasio DC zc/pc = β &gt; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>β = Kv_target / Kv_uncomp faktor peningkatan konstanta galat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan titik sd dari kurva root locus tanpa kompensasi. 2) Hitung K_awal dan Kv_awal pada sd. 3) Hitung rasio β = Kv_target / Kv_awal. 4) Pastikan β ≥ 1 (jika β ≤ 1, lag tidak diperlukan).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(s)=1/[s(s+1)(s+4)] pada ζ=0,5, root locus memotong ζ=0,5 di sd = −0,400 + j0,693 (|sd| = 0,800) dengan K_awal = 2,688 dan Kv_awal = 2,688/4 = 0,672 s⁻¹. Untuk target Kv = 4,5 s⁻¹, dibutuhkan β = 4,5/0,672 = 6,70. Latihan: hitung β jika target Kv adalah 6,72 s⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Syarat utama: respons transien tanpa kompensasi (ζ dan ωn) sudah memenuhi spesifikasi; jika belum, gunakan lag–lead.</p>
  <h4>Keterkaitan</h4><p>Berpasangan langsung dengan Bab 4 (lead root locus) dan menyiapkan sintesis lag–lead pada Bab 12. Rujukan: Ogata (2010), Bab 6-7; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan kompensator lag pada plant yang sudah tidak stabil atau terlalu lambat dengan harapan respons transien ikut membaik.</p>
  </details>
  <details>
  <summary><h3>B. Penempatan dipole pole–zero dekat origin</h3></summary>
  <p><strong>Catatan:</strong> Memilih lokasi zc dan pc secara numerik agar selisih sudut |θz − θp| tetap kecil terhadap sd.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan koordinat zc dan pc yang seimbang antara akurasi sudut di sd dan kecepatan peluruhan ekor transien.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pedoman klasik: zc ≤ 0,1·|sd| (atau 0,05–0,1·Re(sd))</li>
    <li>pc = zc/β</li>
    <li>verifikasi −5° ≤ ∠Gc(sd) ≤ 0°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>dipole pasangan kutub–nol berjarak dekat pada sumbu nyata negatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih percobaan awal zc ≈ 0,1·|sd|. 2) Hitung pc = zc/β. 3) Evaluasi sudut ∠((sd+zc)/(sd+pc)). 4) Bila sudut lebih negatif dari −5°, geser zc lebih dekat ke origin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan sd = −0,400 + j0,693 (|sd| = 0,800) dan β = 6,70: pilih zc = 0,05 rad/s dan pc = 0,05/6,70 = 0,0075 rad/s. Sudut (sd+0,05)/(sd+0,0075) = −2,73° (di bawah batas 5°). Latihan: hitung sudut jika zc dipilih 0,10 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Resolusi angka penempatan harus mempertimbangkan batas ketelitian komponen analog atau kuantisasi koefisien digital.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri bidang-s dengan analisis ekor transien pada Bab 3D dan subbab 5D. Rujukan: Nise (2019), Bab 9; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan pc dan zc pada 10⁻⁶ rad/s demi sudut nyaris 0° tanpa menyadari realisasi fisiknya mustahil dan ekor transien menjadi sangat panjang.</p>
  </details>
  <details>
  <summary><h3>C. Penyesuaian ulang penguatan Kc dan verifikasi galat baru</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ulang titik potong baru root locus setelah penambahan fasa kecil −3° hingga −5° dan memastikan Kv tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengoreksi posisi sd' akibat pergeseran sudut minor dari dipole lag dan memverifikasi nilai eksak Kc dan e_ss.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kc = 1 / [|Gc_unit(sd')|·|G(sd')|]</li>
    <li>biasanya Kc ≈ K_awal karena |(sd'+zc)/(sd'+pc)| ≈ 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sd' kutub dominan baru setelah kompensasi lag; e_ss_baru galat keadaan tunak akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Geser sedikit titik sepanjang garis ζ konstan sehingga sudut total kembali −180°. 2) Hitung ulang Kc dengan kriteria magnitudo. 3) Hitung Kv_baru = Kc·β·lim(s→0) s·G(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena |sd+0,05|/|sd+0,0075| = 0,975, nilai Kc koreksi menjadi K_awal/0,975 = 2,76, sehingga Kv_baru = 2,76×6,70/4 = 4,62 s⁻¹ (melampaui target 4,5 s⁻¹). Latihan: hitung e_ss ramp untuk Kv_baru = 4,62 s⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hanya sah untuk umpan balik satuan (H(s) = 1); untuk H(s) ≠ 1, galat tunak harus dihitung dari definisi e(∞).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan verifikasi respons transien pada subbab 5D. Rujukan: Ogata (2010), Bab 6-7; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap Kv_baru selalu tepat sama dengan β·Kv_awal tanpa menghitung ulang faktor koreksi magnitudo dan sedikit pergeseran Kc.</p>
  </details>
  <details>
  <summary><h3>D. Analisis kutub tertutup dekat origin dan toleransi settling time</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kutub tertutup baru yang terjebak di antara −pc dan −zc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah keberadaan kutub dekat origin masih mematuhi batas settling time pada aplikasi tertentu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Cabang root locus menghubungkan kutub lag −pc ke nol lag −zc</li>
    <li>semakin besar penguatan, kutub tertutup mendekati −zc.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_lag kutub tertutup nyata yang berada di interval (−zc, −pc).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari akar nyata di antara −pc dan −zc. 2) Hitung residu suku e^(p_lag·t) pada respons langkah menggunakan ekspansi pecahan parsial. 3) Jika residu &gt; 2%, perkecil β atau pertimbangkan kompensator lag–lead.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem dengan zc=0,05 dan pc=0,0075, kutub tertutup berada sangat dekat dengan −0,047 sehingga residu eksponensial lambatnya hampir ternetralkan oleh nol −0,05, tetapi tetap menghasilkan peluruhan sisa sekitar 1–3% dalam 40–60 detik. Latihan: bandingkan amplitudo residu jika jarak |zc − pc| dipersempit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan teknik eliminasi residu berbasis filter pra-kompensasi referensi (dibahas singkat di Bab 14/Buku 79).</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar evaluasi waktu penetapan di contoh desain lengkap Bab 16–17. Rujukan: Franklin et al. (2019), Bab 5; Åström &amp; Murray (2020), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi simulasi jendela waktu panjang karena mengira pembatalan dekat origin membuat residu persis nol.</p>
  </details>
  <details>
  <summary><h3>E. Studi kasus kegagalan lag root locus saat plant memiliki nol RHP atau kutub majemuk</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi di mana penambahan lag justru memperburuk kestabilan atau gagal memenuhi spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendiagnosis kondisi batas ketika metode root locus lag harus ditinggalkan demi lead, lag–lead, atau arsitektur lain.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plant dengan zero non-minimum phase (RHP) membatasi bandwidth</li>
    <li>plant tipe 0 dengan target Kp sangat tinggi memerlukan β ekstrem yang memicu masalah numerik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>z_RHP zero di bidang kanan (Re(s) &gt; 0); β_max batas praktis rasio lag tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa keberadaan zero di RHP atau tunda waktu murni e^(−sT). 2) Evaluasi batas β (praktis ≤ 15–20 per tahap). 3) Jika tidak terpenuhi, alihkan ke kompensasi bertahap atau desain frekuensi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem tipe 0 dengan Kp awal = 0,5 yang menuntut e_ss langkah ≤ 0,01 memerlukan Kp ≥ 99, sehingga β ≥ 198. Nilai β tunggal sebesar ini tidak praktis; gunakan aksi integral murni (PI) atau dua tahap lag. Latihan: tentukan batas rasio β jika toleransi komponen resistor hanya ±1%.</p>
  <h4>Batas Cakupan</h4><p>Hanya mendiagnosis kegagalan metode lag; perancangan pengendali untuk sistem tunda murni (Smith predictor) di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Membuka transisi menuju pendekatan domain frekuensi pada Bab 6. Rujukan: Åström &amp; Murray (2020), Bab 12; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan jaringan lag tunggal dengan β &gt; 100 pada sistem tipe 0 padahal pengendali PI menghasilkan e_ss = 0 secara eksak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Spesifikasi Domain Frekuensi: PM, GM, ωgc, dan Konstanta Galat</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani persyaratan desain domain waktu dan keadaan tunak ke dalam target numerik pada diagram Bode sebelum merancang kompensator.</p>
  <details>
  <summary><h3>A. Hubungan margin fasa (PM) dengan rasio redaman ζ</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan dan membatasi keabsahan aproksimasi PM terhadap overshoot respons langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi batas %OS menjadi target margin fasa (PM) dengan menyertakan faktor keamanan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Rumus eksak orde dua satuan: PM = arctan[2ζ / √(−2ζ² + √(1+4ζ⁴))]</li>
    <li>aproksimasi praktis ζ ≈ PM/100 (untuk PM ≤ 65°–70°).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PM margin fasa (°); ζ rasio redaman; %OS overshoot persen.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ζ target dari %OS. 2) Gunakan rumus eksak orde dua untuk memperoleh PM minimum. 3) Tambahkan cadangan 5°–10° untuk mengantisipasi dinamika orde lebih tinggi dan zero kompensator.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ζ = 0,5 (%OS = 16,3%), rumus eksak memberi PM = arctan[1 / √(−0,5 + √1,25)] = arctan(1/0,786) = 51,8° (aproksimasi ζ ≈ PM/100 memberi 50°). Untuk ζ = 0,707 (%OS = 4,3%), PM eksak adalah 65,5°. Latihan: hitung PM eksak untuk ζ = 0,4.</p>
  <h4>Batas Cakupan</h4><p>Rumus eksak hanya berlaku bagi sistem terbuka L(s) = ωn²/[s(s+2ζωn)].</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan PM target pada seluruh bab desain Bode (Bab 7–10, 13). Rujukan: Ogata (2010), Bab 7-7; Nise (2019), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan aproksimasi linear ζ ≈ PM/100 untuk PM = 85°–90° yang melampaui wilayah validitasnya.</p>
  </details>
  <details>
  <summary><h3>B. Margin penguatan (GM) dan margin modulus vektor (Ms)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa PM saja tidak cukup untuk menjamin ketahanan terhadap variasi penguatan atau resonansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan GM dan puncak sensitivitas Ms sebagai indikator kestabilan relatif pelengkap PM.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>GM = 1/|L(jωpc)| (dB: −20·log10|L(jωpc)|) pada ∠L = −180°</li>
    <li>Ms = max|S(jω)| (jarak minimum kurva Nyquist ke titik −1+j0 adalah 1/Ms).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>GM margin penguatan (dB); ωpc frekuensi persilangan fasa (rad/s); Ms puncak sensitivitas.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Temukan ωpc saat fasa melewati −180°. 2) Hitung GM dalam dB (target industri umum ≥ 6–10 dB). 3) Evaluasi Ms (target umum 1,4–2,0) untuk memastikan tidak ada tonjolan Nyquist dekat −1.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem dapat memiliki PM = 55° namun GM hanya 2 dB apabila fasa turun tajam tepat setelah ωgc. Kasus ini sering terjadi pada sistem berresonansi mekanis atau berwaktu tunda. Latihan: hitung Ms maksimum jika jarak terdekat kurva Nyquist ke titik (−1, 0) adalah 0,6.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis μ-structured singular value untuk ketidakpastian terstruktur MIMO.</p>
  <h4>Keterkaitan</h4><p>Menjadi kriteria wajib dalam verifikasi desain lengkap di Bab 18. Rujukan: Åström &amp; Murray (2020), Bab 10 &amp; 13; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Merasa aman hanya karena PM = 60° tanpa mengecek apakah GM kritis atau Ms melonjak di atas 2,5.</p>
  </details>
  <details>
  <summary><h3>C. Frekuensi persilangan penguatan ωgc, bandwidth ωBW, dan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan kecepatan respons domain waktu (tr, ts) dengan frekuensi persilangan penguatan ωgc.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jendela ωgc target yang cukup cepat namun tidak melanggar batas aktuator atau pita derau sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk sistem orde dua: ωBW ≈ ωn·√[(1−2ζ²)+√(4ζ⁴−4ζ²+2)]</li>
    <li>secara praktis ωgc &lt; ωBW &lt; 2·ωgc dan ts(2%) ≈ 4/(ζ·ωn).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ωgc frekuensi di mana |L(jωgc)| = 1 (0 dB); ωBW frekuensi −3 dB pada |T(jω)|.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Dari ts maksimum dan ζ target, hitung ωn minimum. 2) Perkirakan ωBW yang diperlukan (sekitar 1,0–1,6·ωn). 3) Terapkan batas atas ωgc ≤ ω_derau/10 dan ωgc ≤ ω_resonansi/5.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ts ≤ 1 s dan ζ = 0,6, diperoleh ωn ≥ 4/0,6 = 6,67 rad/s. Maka ωgc target berada di kisaran 5–8 rad/s. Jika ada mode getar tak dimodelkan di 25 rad/s, ωgc di atas 8 rad/s mulai berisiko mengeksitasi resonansi tersebut. Latihan: hitung ωn dan estimasi rentang ωgc untuk ts ≤ 2 s dan ζ = 0,7.</p>
  <h4>Batas Cakupan</h4><p>Korelasi tidak memperhitungkan keterbatasan laju perubahan (rate limit) aktuator yang dibahas terpisah di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan penetapan ωgc pada desain lead (Bab 7) dan lag–lead (Bab 13). Rujukan: Dorf &amp; Bishop (2022), Bab 10; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memilih ωgc setinggi mungkin tanpa memeriksa apakah aktuator dan frekuensi pencuplikan/filter sensor mampu mengikutinya.</p>
  </details>
  <details>
  <summary><h3>D. Pembacaan konstanta galat Kp, Kv, Ka pada kemiringan rendah Bode</h3></summary>
  <p><strong>Catatan:</strong> Membaca langsung performa keadaan tunak dari segmen frekuensi rendah diagram Bode magnitudo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan tipe sistem (0, 1, atau 2) serta mengekstrak Kp, Kv, atau Ka secara grafis dari asimtot ω → 0.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tipe 0: asimtot 0 dB/dekade di level 20·log10(Kp)</li>
    <li>Tipe 1: asimtot −20 dB/dekade memotong 0 dB di ω = Kv</li>
    <li>Tipe 2: asimtot −40 dB/dekade memotong 0 dB di ω = √Ka.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Kp (tanpa satuan), Kv (s⁻¹), Ka (s⁻²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Identifikasi kemiringan asimtot frekuensi rendah (0, −20, atau −40 dB/dekade). 2) Ekstrapolasi garis asimtot hingga ω = 1 rad/s atau 0 dB. 3) Baca konstanta galat langsung dari titik potong tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika segmen kemiringan −20 dB/dekade memiliki nilai +26 dB pada ω = 1 rad/s, maka Kv = 10^(26/20) ≈ 20 s⁻¹, dan asimtot tersebut akan memotong sumbu 0 dB pada ω = 20 rad/s. Latihan: hitung Ka bila asimtot −40 dB/dekade bernilai +12 dB di ω = 1 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku bagi sistem umpan balik satuan linear L(s) tanpa elemen tunda di suku gain DC.</p>
  <h4>Keterkaitan</h4><p>Merupakan langkah pembuka setiap desain Bode lag (Bab 9) dan lag–lead (Bab 13). Rujukan: Nise (2019), Bab 10; Ogata (2010), Bab 7-11.</p>
  <h4>Kesalahan umum</h4><p>Membaca nilai magnitudo kurva sebenarnya (bukan ekstrapolasi asimtot frekuensi rendah) saat menentukan Kv ketika ada kutub dekat ω = 1 rad/s.</p>
  </details>
  <details>
  <summary><h3>E. Loop shaping terstruktur dan keterbatasan fisik (Bode waterbed)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali batasan fundamental saat membentuk kurva |L(jω)| dengan kompensator linear.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghindari spesifikasi mustahil dengan memahami efek waterbed dari integral sensitivitas Bode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Aturan kemiringan di ωgc: kemiringan sekitar −20 dB/dekade selama ±0,5–1 dekade di sekitar ωgc menjamin PM ≈ 45°–70°</li>
    <li>peningkatan penolakan di satu pita frekuensi memicu amplifikasi di pita lain.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>∫₀^∞ ln|S(jω)| dω = 0 (untuk sistem stabil dengan derajat relatif ≥ 2, tanpa kutub RHP).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan |L| tinggi di ω &lt; ω_d. 2) Bentuk kemiringan transisi −20 dB/dekade melewati ωgc. 3) Turunkan |L| cepat (−40 dB/dekade atau lebih) di ω &gt; ω_n. 4) Pastikan spesifikasi tidak memaksa penurunan S di seluruh spektrum.</p>
  <h4>Contoh &amp; latihan</h4><p>Memaksa PM = 70° sekaligus menurunkan S sebesar 20 dB tepat sampai frekuensi 0,8·ωgc bertentangan dengan hubungan magnitudo–fasa Bode karena fasa jatuh melewati −150° sebelum ωgc tercapai. Latihan: jelaskan secara kualitatif mengapa memperlebar pita gangguan pada plant berderajat relatif 2 menaikkan puncak Ms.</p>
  <h4>Batas Cakupan</h4><p>Uraian integral Bode dibatasi pada tingkat intuitif dan praktis; pembuktian kompleks Cauchy berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Bab 7 (lead Bode) dan Bab 15 (trade-off amplifikasi derau). Rujukan: Åström &amp; Murray (2020), Bab 12 &amp; 14.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merancang kurva Bode yang memiliki kemiringan −60 dB/dekade tepat di sekitar ωgc dan tetap mengharapkan PM positif besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Desain Kompensator Lead melalui Diagram Bode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur langkah demi langkah perancangan jaringan lead satu-tahap menggunakan respons frekuensi Bode.</p>
  <details>
  <summary><h3>A. Langkah 1: Penyesuaian penguatan K untuk memenuhi konstanta galat</h3></summary>
  <p><strong>Catatan:</strong> Mengunci syarat keadaan tunak terlebih dahulu sebelum menentukan defisiensi fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung penguatan awal K dan memplot diagram Bode sistem tak-terkompensasi L1(jω) = K·G(jω).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L1(s) = K·G(s) dengan K ditetapkan agar Kp, Kv, atau Ka sama persis dengan target</li>
    <li>penguatan DC kompensator Gc(0) dinormalisasi menjadi 1 (dengan Kc = 1/α).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K penguatan lup awal untuk memenuhi syarat e_ss; L1(jω) lup terbuka setelah penyesuaian penguatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung K dari syarat Kp/Kv/Ka. 2) Plot Bode magnitudo dan fasa L1(jω). 3) Catat nilai ωgc1 dan PM1 saat ini. 4) Hitung kekurangan fasa PM_target − PM1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 1/[s(s+1)], syarat Kv = 10 s⁻¹ menetapkan K = 10 sehingga L1(s) = 10/[s(s+1)]. Pada ωgc1 = 3,08 rad/s, ∠L1 = −90° − arctan(3,08) = −162,0°, sehingga PM1 = 18,0°. Latihan: hitung PM1 untuk K = 20 pada plant yang sama.</p>
  <h4>Batas Cakupan</h4><p>Hanya sah bila G(s) berfase minimum dan stabil pada lup terbuka (atau dapat distabilkan secara klasik).</p>
  <h4>Keterkaitan</h4><p>Merupakan tahap pembuka seluruh contoh desain lead Bode pada Bab 7 dan Bab 17. Rujukan: Ogata (2010), Bab 7-11; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan bahwa menambahkan lead tanpa menaikkan K menjadi 1/α akan menurunkan penguatan DC sebesar α dan merusak syarat Kv.</p>
  </details>
  <details>
  <summary><h3>B. Langkah 2: Penambahan faktor keamanan fasa (5°–12°) dan perhitungan α</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi pergeseran frekuensi persilangan penguatan ke kanan akibat lonjakan magnitudo lead.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan sudut fasa maksimum φm yang mencakup kekurangan PM plus margin pergeseran ωgc, lalu menghitung α.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>φm = PM_target − PM1 + θ_aman (umumnya 5°–12°)</li>
    <li>α = (1 − sin φm) / (1 + sin φm).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>θ_aman margin keamanan fasa (°); φm fasa puncak lead yang dirancang (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ΔPM = PM_target − PM1. 2) Tambahkan θ_aman = 5°–12° (lebih besar bila kemiringan fasa plant curam). 3) Hitung α dari sin(φm). 4) Pastikan φm ≤ 65° (jika lebih, pindah ke Bab 8 multi-tahap).</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan L1(s) = 10/[s(s+1)] dengan PM1 = 18,0° dan PM_target = 50°: ΔPM = 32°, pilih θ_aman = 8° sehingga φm = 40°. Didapat α = (1−sin 40°)/(1+sin 40°) = (1−0,6428)/(1+0,6428) = 0,2174. Latihan: hitung α jika θ_aman diperbesar menjadi 12° (φm = 44°).</p>
  <h4>Batas Cakupan</h4><p>Jika φm &gt; 65°, satu jaringan lead menghasilkan 1/α &gt; 17 sehingga mengamplifikasi derau secara berlebihan.</p>
  <h4>Keterkaitan</h4><p>Nilai α menentukan lonjakan magnitudo untuk mencari ωgc baru di subbab 7C. Rujukan: Ogata (2010), Bab 7-11; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan θ_aman = 0° lalu kaget ketika PM akhir hanya 42° alih-alih 50° karena ωgc bergeser ke frekuensi dengan fasa plant lebih negatif.</p>
  </details>
  <details>
  <summary><h3>C. Langkah 3: Penentuan ωm baru pada magnitudo −20·log10(1/√α) dB</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan puncak fasa lead tepat di frekuensi persilangan penguatan baru ωgc'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencari frekuensi ωm di mana |L1(jωm)| = −20·log10(1/√α) dB sehingga magnitudo total tepat 0 dB di ωm.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>|Gc(jωm)| = 1/√α (jika Gc(0) = 1)</li>
    <li>lonjakan desibel ΔM = 20·log10(1/√α) = −10·log10(α) dB</li>
    <li>syarat |L1(jωm)|_dB = −ΔM.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ΔM = −10·log10(α) dB; ωgc' = ωm frekuensi persilangan baru (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ΔM = −10·log10(α) dB. 2) Cari pada kurva magnitudo L1(jω) frekuensi di mana magnitudo bernilai −ΔM dB. 3) Tetapkan ωm = ωgc' = frekuensi tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk α = 0,2174, ΔM = −10·log10(0,2174) = +6,63 dB. Kita cari ωm di mana |L1(jωm)| = −6,63 dB (0,466). Untuk L1 = 10/[s(s+1)], didapat ωm ≈ 4,51 rad/s (cek: 10/(4,51·√(1+4,51²)) = 0,480 ≈ −6,37 dB; nilai tepat ωm ≈ 4,58 rad/s). Latihan: verifikasi besar |L1(j4,58)|.</p>
  <h4>Batas Cakupan</h4><p>Berlaku akurat untuk sistem tipe 1 maupun tipe 0 selama magnitudo turun monoton melewati −ΔM dB.</p>
  <h4>Keterkaitan</h4><p>Nilai ωm dan α dipakai menghitung sudut nol dan kutub pada subbab 7D. Rujukan: Nise (2019), Bab 11; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencari frekuensi di mana |L1(jω)| = +ΔM dB (salah tanda), yang menggeser ωm ke frekuensi rendah dan menghancurkan desain.</p>
  </details>
  <details>
  <summary><h3>D. Langkah 4: Perhitungan zc, pc, dan perakitan Gc(s)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan frekuensi sudut nol dan kutub dari ωm dan α lalu merakit fungsi alih akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun Gc(s) dalam kedua bentuk kanonik serta memverifikasi penguatan DC.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>zc = ωm·√α</li>
    <li>pc = ωm/√α</li>
    <li>τ = 1/zc</li>
    <li>Gc(s) = (τs+1)/(ατs+1) = (1/α)·(s+zc)/(s+pc) bila K sudah disisipkan di plant.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>zc = 1/τ; pc = 1/(ατ); L_comp(s) = Gc(s)·L1(s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung zc = ωm·√α. 2) Hitung pc = ωm/√α. 3) Periksa rasio zc/pc = α. 4) Tulis Gc(s) lengkap bersama K dan cek nilai Kv.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan α = 0,2174 (√α = 0,4663) dan ωm = 4,58 rad/s: zc = 4,58×0,4663 = 2,14 rad/s; pc = 4,58/0,4663 = 9,82 rad/s. Dengan K = 10, fungsi alih kompensator total adalah Kc·(s+2,14)/(s+9,82) dengan Kc = 10/0,2174 = 46,0. Latihan: periksa apakah Kv = 46,0×(2,14/9,82) = 10,0 s⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Perhatikan apakah penguatan K plant sudah terpisah dari Gc(s) agar tidak dikalikan dua kali.</p>
  <h4>Keterkaitan</h4><p>Menjadi input bagi verifikasi PM/GM akhir pada subbab 7E. Rujukan: Ogata (2010), Bab 7-11; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan penguatan K dua kali (di dalam plant sekaligus di dalam Gc(s)) atau lupa membagi K dengan α saat menulis bentuk monik.</p>
  </details>
  <details>
  <summary><h3>E. Langkah 5: Verifikasi PM, GM, dan iterasi θ_aman</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah kompensator hasil rancangan benar-benar memenuhi PM, GM, dan batas kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan iterasi kedua diperlukan bila PM aktual masih meleset dari target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PM_aktual = 180° + ∠L1(jωm) + φm</li>
    <li>GM_aktual dievaluasi di ωpc baru</li>
    <li>jika PM_aktual &lt; PM_target, naikkan θ_aman 3°–5° lalu ulangi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PM_aktual margin fasa akhir (°); ε_PM selisih terhadap target.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi ∠L1(jωm) eksak. 2) Tambahkan φm untuk memperoleh PM_aktual. 3) Periksa GM dan ωgc akhir. 4) Jika kurang, ulangi langkah 2–4 dengan θ_aman lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada L1(j4,58) = 10/[j4,58(1+j4,58)], fasa adalah −90° − arctan(4,58) = −167,7°. Ditambah φm = 40°, didapat PM_aktual = 180° − 167,7° + 40° = 52,3° (melampaui target 50°!). Latihan: cek apakah ada ωpc terbatas pada sistem orde dua ini (GM = ∞).</p>
  <h4>Batas Cakupan</h4><p>Pada sistem orde ≥ 3 atau dengan tunda waktu, verifikasi GM dan puncak resonansi Mr wajib dilakukan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi siklus lead Bode satu-tahap sebelum membahas batas multi-tahap di Bab 8. Rujukan: Ogata (2010), Bab 7-11; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menerima PM_aktual = 46° padahal spesifikasi kontrak menuntut PM ≥ 50° karena enggan melakukan satu kali iterasi θ_aman.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kompensasi Lead Multi-Tahap dan Batas Penguatan Tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas mengapa kebutuhan fasa di atas 60°–65° memerlukan kaskade dua jaringan lead atau arsitektur lain untuk mencegah amplifikasi derau ekstrem.</p>
  <details>
  <summary><h3>A. Mengapa satu tahap lead mentok di sekitar 60°–65°</h3></summary>
  <p><strong>Catatan:</strong> Hubungan non-linear antara φm dan rasio atenuasi 1/α saat sudut mendekati 90°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuktikan secara kuantitatif ledakan rasio 1/α dan lonjakan penguatan frekuensi tinggi di atas φm = 60°.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>1/α = (1+sin φm)/(1−sin φm)</li>
    <li>saat φm = 60°, 1/α = 13,93 (+22,9 dB)</li>
    <li>saat φm = 70°, 1/α = 32,27 (+30,2 dB)</li>
    <li>saat φm = 80°, 1/α = 130,6 (+42,3 dB).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>1/α faktor penguatan frekuensi tinggi jaringan lead.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung 1/α untuk φm = 45°, 60°, 70°, dan 80°. 2) Hitung lonjakan desibel 20·log10(1/α). 3) Bandingkan terhadap batas saturasi aktuator dan level derau sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Kebutuhan φm = 75° dengan satu jaringan lead menuntut 1/α = 57,8 (+35,2 dB), artinya derau sensor berfrekuensi tinggi diperkuat hampir 58 kali lipat! Latihan: hitung 1/α jika φm = 75° dibagi menjadi dua tahap masing-masing 37,5°.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk jaringan lead analog/kontinu; batas praktis pada sistem nyata turut dipengaruhi resolusi ADC dan laju aktuator.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan keterbatasan desain satu-tahap Bab 7 menuju strategi kaskade di subbab 8B. Rujukan: Åström &amp; Murray (2020), Bab 12; Ogata (2010), Bab 7-11.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksakan satu tahap lead dengan φm = 75° pada simulasi ideal tanpa memikirkan saturasi penguat daya di lapangan.</p>
  </details>
  <details>
  <summary><h3>B. Pembagian fasa pada kompensator lead dua-tahap (double-lead)</h3></summary>
  <p><strong>Catatan:</strong> Keunggulan penguatan total (1/α_1)·(1/α_2) dibandingkan satu tahap untuk total sudut φ_total yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kompensator double-lead Gc(s) = Gc1(s)·Gc2(s) dengan penguatan frekuensi tinggi jauh lebih rendah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk φ_total = 70°, dua tahap φm = 35° masing-masing memiliki α = 0,271 (1/α = 3,69), sehingga total 1/α² = 13,6 (+22,7 dB) dibandingkan 32,3 (+30,2 dB) untuk satu tahap!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>α_1, α_2 parameter dua tahap; φ_total = φ_1 + φ_2 (jika ωm1 = ωm2).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bagi φ_total menjadi φ_1 = φ_2 = φ_total/2. 2) Hitung α_1 = α_2. 3) Cari ωm baru di mana |L1(jωm)|_dB = −20·log10(1/α). 4) Hitung zc = ωm√α dan pc = ωm/√α.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada φ_total = 70° (dua tahap identik 35°), penghematan penguatan frekuensi tinggi dibanding satu tahap mencapai 7,5 dB (derau berkurang lebih dari separuh). Latihan: hitung penghematan dB untuk φ_total = 80° (dua tahap 40°).</p>
  <h4>Batas Cakupan</h4><p>Jika dua tahap pasif RC dirangkai seri, wajib menggunakan penyangga op-amp di antaranya untuk menghindari pembebanan.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada kasus plant tipe 2 (double integrator) yang memerlukan tambahan fasa besar di Bab 8D. Rujukan: Dorf &amp; Bishop (2022), Bab 10; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Lupa menggandakan perhitungan lonjakan dB menjadi 2×10·log10(1/α) saat menentukan ωm baru untuk double-lead.</p>
  </details>
  <details>
  <summary><h3>C. Penempatan ωm terpisah (staggered) untuk memperlebar pita fasa</h3></summary>
  <p><strong>Catatan:</strong> Mengapa memisahkan puncak ωm1 dan ωm2 dapat memberi margin fasa lebih datar pada plant yang parameternya berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rasio pemisahan ωm2/ωm1 agar fasa positif tetap tinggi terhadap ketidakpastian penguatan plant.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika ωm1 &lt; ωgc &lt; ωm2, puncak fasa menjadi lebih lebar (plateau) namun maksimum sedikit turun dibanding penumpukan ωm1 = ωm2.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ρ = ωm2/ωm1 rasio pemisahan frekuensi puncak.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan rentang ketidakpastian ωgc akibat variasi beban/penguatan (±30%). 2) Pilih ωm1 di batas bawah dan ωm2 di batas atas. 3) Verifikasi fasa minimum di seluruh rentang.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk beban robot yang bervariasi sehingga ωgc bergeser antara 4 dan 8 rad/s, dua tahap lead yang dipisahkan di ωm1 = 4,5 rad/s dan ωm2 = 7,5 rad/s mempertahankan PM di atas 45° sepanjang variasi beban. Latihan: bandingkan lebar pita dengan fasa ≥ 40° antara desain bertumpuk dan terpisah.</p>
  <h4>Batas Cakupan</h4><p>Analisis ketidakpastian bersifat deterministik pada titik ujung; teori kendali kokoh H-inf/μ di luar cakupan buku.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan bahasan sensitivitas variasi plant pada Bab 15 dan verifikasi di Bab 18. Rujukan: Åström &amp; Murray (2020), Bab 13; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan ωm1 dan ωm2 terlalu jauh (mis. rasio 20:1) sehingga justru muncul lembah fasa di tengah ωgc.</p>
  </details>
  <details>
  <summary><h3>D. Stabilisasi plant tipe 2 (double integrator 1/s²) dengan lead</h3></summary>
  <p><strong>Catatan:</strong> Kasus klasik kontrol satelit/posisi tak-teredam yang memiliki fasa awal konstan −180°.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menstabilkan plant G(s) = K/s² menggunakan kompensator lead serta menghitung PM dan ωgc akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>∠G(jω) = −180° untuk semua ω</li>
    <li>oleh karena itu seluruh margin fasa berasal murni dari kompensator: PM = φm (satu tahap) atau 2φm (dua tahap).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>G(s) = 1/(J·s²) model momen inersia rotasi murni; J momen inersia (kg·m²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan ωgc target dari kebutuhan waktu respons. 2) Pilih φm = PM_target secara langsung (karena ∠G = −180°). 3) Hitung α, zc, pc. 4) Tetapkan penguatan Kc agar |L(jωgc)| = 1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk J = 1 kg·m² dan target PM = 50° di ωgc = 2 rad/s: pilih α = (1−sin 50°)/(1+sin 50°) = 0,1325. Maka zc = 2√0,1325 = 0,728 rad/s dan pc = 2/√0,1325 = 5,49 rad/s. Penguatan Kc = ωgc²·√α = 4×0,364 = 1,456 (sehingga L = 1,456·(s+0,728)/[s²(s+5,49)]). Latihan: verifikasi |L(j2)| dan PM di ω = 2 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Model mengabaikan fleksibilitas struktur satelit maupun gesekan bantalan.</p>
  <h4>Keterkaitan</h4><p>Studi kasus mendasar yang memperlihatkan kekuatan lead sebelum dibandingkan dengan LQR di Buku 78. Rujukan: Franklin et al. (2019), Bab 6; Åström &amp; Murray (2020), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem tipe 2 tidak bisa distabilkan tanpa menambah redaman mekanis, atau memakai lag untuk menstabilkannya.</p>
  </details>
  <details>
  <summary><h3>E. Efek derajat relatif dan roll-off terhadap amplifikasi derau</h3></summary>
  <p><strong>Catatan:</strong> Mengukur besarnya penguatan derau sensor berfrekuensi tinggi oleh lead satu-tahap maupun dua-tahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih apakah perlu menambahkan kutub filter lolos-rendah tambahan jauh di atas ωgc.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika |Gc(jω)| → 1/α (atau 1/α²) pada ω → ∞, maka T(jω) tetap turun sebesar kecepatan plant, tetapi usaha kendali U(jω)/N(jω) = −Gc(jω)S(jω) ≈ −Gc(jω) tidak turun!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>U(s)/N(s) = −Gc(s)/(1+L(s)) fungsi alih dari derau sensor ke sinyal aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot magnitudo |Gc(jω)| hingga ω = 100·ωgc. 2) Kalikan dengan spektrum puncak derau sensor σ_n. 3) Bila u_rms akibat derau &gt; 5–10% kapasitas aktuator, sisipkan kutub filter di ωf ≥ 5–10·ωgc.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan double-lead ber-1/α² = 13,6, derau enkoder 0,01 V di ω = 200 rad/s langsung menghasilkan riak aktuator 0,136 V tanpa peredaman. Penambahan kutub filter tunggal di ωf = 50 rad/s meredamnya sebesar 12 dB di 200 rad/s dengan pengurangan PM di ωgc = 5 rad/s hanya arctan(0,1) = 5,7°. Latihan: hitung pengurangan PM jika ωf = 100 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan mendalam mengenai derau sensor dan saturasi laju aktuator dirinci di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar kewaspadaan implementasi lead multi-tahap di sistem nyata. Rujukan: Åström &amp; Murray (2020), Bab 12; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menilai ketahanan derau hanya dari diagram T(jω) padahal aktuator biasanya lebih dulu jenuh akibat |Gc(jω)·S(jω)|.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan lead dua-tahap dengan kompensator PD terfilter</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kesetaraan aljabar antara lead dan PD berfilter serta perbedaan fokus perancangannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi parameter (Kc, zc, pc) lead ke parameter (Kp, Td, N) PD terfilter untuk implementasi industri.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PD terfilter: C(s) = Kp·(1 + Td·s/(1 + Td·s/N)) = Kp·[1 + (N+1)(Td/N)s] / [1 + (Td/N)s], dengan rasio 1/α = N+1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N koefisien pembatas filter derivatif (lazimnya N = 5–20).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Samakan konstanta waktu kutub: ατ = Td/N. 2) Samakan rasio lead–lag: 1/α = N+1. 3) Cek penguatan DC Kp = Kc·α.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah lead dengan α = 0,1 (1/α = 10) setara tepat dengan PD terfilter bernilai N = 9. Lead dengan α = 0,05 setara dengan N = 19. Latihan: ubah lead Gc(s) = 10(s+2)/(s+20) menjadi bentuk Kp, Td, dan N.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan penuh termasuk suku integral (I) dibahas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori klasik buku ini dengan praktik tuning PID/PD yang dibahas di Buku 74. Rujukan: Åström &amp; Murray (2020), Bab 11; Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap filter derivatif N pada PID industri berbeda secara fisik dari kutub jaringan lead, padahal keduanya adalah pasangan pole–zero yang sama.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Desain Kompensator Lag melalui Diagram Bode</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan prosedur grafis dan analitis perancangan jaringan lag dalam domain frekuensi.</p>
  <details>
  <summary><h3>A. Langkah 1: Pengaturan penguatan K untuk syarat e_ss</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan K terlebih dahulu agar konstanta galat Kp/Kv/Ka tepat memenuhi spesifikasi tanpa mengubah bentuk fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memplot L1(jω) = K·G(jω) dan mengevaluasi PM serta GM awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L1(s) = K·G(s)</li>
    <li>penguatan DC Gc(0) dinormalisasi menjadi 1 sehingga Gc(s) = (τs+1)/(βτs+1) (β &gt; 1).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ωgc1 frekuensi crossover awal sebelum atenuasi lag.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung K dari syarat e_ss. 2) Plot Bode L1(jω). 3) Catat PM1 (biasanya negatif atau terlalu kecil). 4) Pastikan ada wilayah frekuensi lebih rendah tempat fasa cukup aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 1/[s(s+1)(0,5s+1)] dan target Kv = 5 s⁻¹, tetapkan K = 5 sehingga L1(s) = 5/[s(s+1)(0,5s+1)]. Pada ωgc1 ≈ 1,85 rad/s, ∠L1 ≈ −90° − 61,6° − 42,8° = −194,4° (PM1 = −14,4°, tak stabil!). Latihan: cek GM awal pada ωpc di mana ∠L1 = −180°.</p>
  <h4>Batas Cakupan</h4><p>Asumsi: penguatan DC yang naik tidak boleh merusak linieritas daerah kerja plant.</p>
  <h4>Keterkaitan</h4><p>Paralel dengan langkah 1 desain lead (Bab 7A) namun bergerak ke arah kiri pada sumbu frekuensi. Rujukan: Ogata (2010), Bab 7-12; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyerah saat melihat PM1 negatif dan mengira lag tidak mungkin menstabilkan sistem tersebut.</p>
  </details>
  <details>
  <summary><h3>B. Langkah 2: Pencarian ωgc' baru dari kurva fasa plus cadangan 5°–12°</h3></summary>
  <p><strong>Catatan:</strong> Menentukan lokasi frekuensi persilangan baru tempat fasa plant masih memadai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan ωgc' di mana ∠L1(jωgc') = −180° + PM_target + θ_cadangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>θ_cadangan biasanya 5°–12° untuk menutup fasa negatif kecil dari jaringan lag yang diletakkan 1 dekade di bawah ωgc'.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>φ_perlu = −180° + PM_target + θ_cadangan target sudut fasa L1.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung φ_perlu. 2) Telusuri kurva fasa L1(jω) ke arah frekuensi lebih rendah hingga menyentuh φ_perlu. 3) Tetapkan frekuensi tersebut sebagai ωgc'.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan L1(s) = 5/[s(s+1)(0,5s+1)], jika PM_target = 40° dan θ_cadangan = 10°, maka φ_perlu = −130°. Pada ω = 0,5 rad/s: ∠L1 = −90° − arctan(0,5) − arctan(0,25) = −90° − 26,6° − 14,0° = −130,6° ≈ −130°. Jadi ωgc' ≈ 0,5 rad/s. Latihan: cari ωgc' jika θ_cadangan dikurangi menjadi 5°.</p>
  <h4>Batas Cakupan</h4><p>Jika ωgc' yang ditemukan terlalu lambat untuk memenuhi spesifikasi tr/ts, beralihlah ke desain lag–lead (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Nilai ωgc' menentukan besarnya atenuasi β pada subbab 9C. Rujukan: Ogata (2010), Bab 7-12; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih θ_cadangan = 0° sehingga fasa negatif sekitar −5° hingga −6° dari lag menyebabkan PM akhir kurang dari target.</p>
  </details>
  <details>
  <summary><h3>C. Langkah 3: Pembacaan atenuasi dan perhitungan β serta (zc, pc)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung besar β yang diperlukan agar magnitudo total tepat 0 dB di ωgc'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan parameter β, zc, dan pc jaringan lag beserta fungsi alih lengkapnya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>β = |L1(jωgc')| (dalam dB: 20·log10 β = |L1(jωgc')|_dB)</li>
    <li>zc = ωgc'/10</li>
    <li>pc = zc/β.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>A_req magnitudo positif yang harus diredam di ωgc' (dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi magnitudo |L1(jωgc')|. 2) Hitung β = 10^(A_req/20). 3) Pilih zc = ωgc'/10 (satu dekade di bawah ωgc'). 4) Hitung pc = zc/β. 5) Tulis Gc(s) = (s+zc)/(s+pc)·(1/β).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada ωgc' = 0,5 rad/s, |L1(j0,5)| = 5 / [0,5·√(1+0,25)·√(1+0,0625)] = 8,68 (+18,77 dB). Maka β = 8,68, zc = 0,05 rad/s, dan pc = 0,05/8,68 = 0,00576 rad/s. Dengan K = 5, penguatan frekuensi tinggi menjadi Kc = 5/8,68 = 0,576. Latihan: periksa apakah Kv = 0,576×(0,05/0,00576) = 5,0 s⁻¹.</p>
  <h4>Batas Cakupan</h4><p>Bila β &lt; 1, artinya magnitudo sudah di bawah 0 dB dan jaringan lag tidak diperlukan pada ωgc' tersebut.</p>
  <h4>Keterkaitan</h4><p>Menuju verifikasi penuh margin fasa, margin penguatan, dan waktu penetapan di subbab 9D. Rujukan: Nise (2019), Bab 11; Ogata (2010), Bab 7-12.</p>
  <h4>Kesalahan umum</h4><p>Menulis Gc(s) = (τs+1)/(βτs+1) lalu lupa mengecek apakah penguatan DC Kv masih sama dengan target.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi PM, GM, dan kompromi lebar pita ωgc'</h3></summary>
  <p><strong>Catatan:</strong> Mengecek keakuratan hasil desain lag terhadap spesifikasi frekuensi dan domain waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi PM akhir, GM akhir, dan penurunan kecepatan respons akibat turunnya ωgc'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PM_aktual = 180° + ∠L1(jωgc') + [arctan(ωgc'/zc) − arctan(ωgc'/pc)]</li>
    <li>cek pula apakah bandwidth masih memenuhi kebutuhan operasional.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ΔPM_lag kontribusi fasa negatif aktual dari jaringan lag (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ΔPM_lag di ωgc'. 2) Jumlahkan untuk memperoleh PM_aktual. 3) Hitung ωpc baru dan GM_aktual. 4) Bandingkan ts aktual terhadap syarat maksimum.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ωgc' = 0,5 rad/s, ΔPM_lag = arctan(10) − arctan(86,8) = 84,29° − 89,34° = −5,05°. Jadi PM_aktual = 180° − 130,6° − 5,05° = 44,35° (melebihi target 40°!). Namun ωgc turun dari 1,85 ke 0,5 rad/s sehingga respons melambat hampir 3,7 kali lipat. Latihan: hitung ts kasar sebelum dan sesudah kompensasi.</p>
  <h4>Batas Cakupan</h4><p>Tidak menguraikan koreksi non-linear akibat kejenuhan; efek pembatasan sinyal dibahas di Bab 15.</p>
  <h4>Keterkaitan</h4><p>Menjadi bukti nyata mengapa lag–lead diperlukan bila target kecepatan dan Kv keduanya ketat (Bab 12–13). Rujukan: Franklin et al. (2019), Bab 6; Åström &amp; Murray (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim desain berhasil hanya karena PM = 44° dan Kv = 5 tercapai padahal respons menjadi terlalu lambat untuk lini produksi.</p>
  </details>
  <details>
  <summary><h3>E. Kapan penempatan zc = ωgc'/5 lebih menguntungkan dari ωgc'/10</h3></summary>
  <p><strong>Catatan:</strong> Menyeimbangkan kehilangan fasa lebih besar melawan ekor transien yang lebih pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyesuaikan faktor pembagi rasio frekuensi (1/5 vs 1/10 vs 1/20) sesuai toleransi aplikasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada ωgc'/zc = 5 dan β = 10: ΔPM_lag = arctan(5) − arctan(50) = 78,69° − 88,85° = −10,16°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>k_ratio = ωgc'/zc rasio jarak sudut nol terhadap ωgc'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jika ekor transien mengganggu, naikkan zc menuju ωgc'/5 dan tambah θ_cadangan menjadi 12°. 2) Jika PM sangat ketat, pertahankan zc ≤ ωgc'/10.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggeser zc dari 0,05 ke 0,10 rad/s pada contoh sebelumnya menggandakan kecepatan peluruhan kutub lag namun memakan tambahan fasa sekitar 5,1°, menurunkan PM akhir dari 44,35° menjadi sekitar 39,2° (tepat di ambang batas 40°). Latihan: hitung θ_cadangan yang diperlukan untuk rasio k_ratio = 8.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini tidak berlaku untuk sistem yang memerlukan zero error langkah murni (PI).</p>
  <h4>Keterkaitan</h4><p>Membandingkan trade-off kecepatan peluruhan ini secara langsung dengan aksi PI di Bab 14. Rujukan: Nise (2019), Bab 11; Ogata (2010), Bab 7-12.</p>
  <h4>Kesalahan umum</h4><p>Memakai aturan kaku ωgc'/10 tanpa mempertimbangkan bahwa pc yang terlalu kecil memperlambat pemulihan setelah gangguan beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Penguat Umpan Balik Sederhana dan Trade-Off Proporsional</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas kinerja yang dapat dicapai oleh penguat umpan balik proporsional murni sebagai tolok ukur (baseline) sebelum berinvestasi pada kompensator dinamis.</p>
  <details>
  <summary><h3>A. Kapan penguat proporsional tunggal sudah memadai</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi plant yang cukup dikendalikan oleh K murni tanpa menambah orde kompensator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan apakah suatu sistem memenuhi seluruh spesifikasi (PM, GM, ωgc, e_ss) hanya dengan memilih rentang penguatan K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Sistem orde satu: L(s) = K/(τs+1) memiliki PM ≥ 90° untuk semua K &gt; 0</li>
    <li>sistem orde dua dengan kutub terpisah jauh sering kali masih dapat disetel dengan K.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_min syarat e_ss dan tr; K_max syarat PM, GM, dan batas saturasi u_max.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung K_min dari e_ss maksimum. 2) Hitung K_max dari PM minimum dan batas aktuator. 3) Jika K_min ≤ K_max, pilih K di dalam interval tersebut dan tidak perlu kompensator dinamis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem termal orde satu G(s) = 2/(10s+1) dengan target e_ss langkah ≤ 0,05 dan PM ≥ 60°: K_min = 9,5 (Kp = 19), dan fasa tidak pernah turun di bawah −90° sehingga PM selalu &gt; 90°. Cukup pakai penguat proporsional K = 10! Latihan: periksa apakah ada jendela [K_min, K_max] untuk G(s) = 1/[s(s+10)].</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku bila terdapat tunda transportasi besar e^(−sT) yang menjatuhkan fasa melewati −180°.</p>
  <h4>Keterkaitan</h4><p>Menjadi baseline wajib pada langkah pertama desain sebelum memutuskan memilih lead, lag, atau lag–lead. Rujukan: Åström &amp; Murray (2020), Bab 10; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Langsung merancang kompensator lag–lead yang rumit untuk plant sederhana yang sebenarnya sudah lulus spesifikasi hanya dengan K.</p>
  </details>
  <details>
  <summary><h3>B. Jendela penguatan [K_min, K_max] dan metode pencarian grafis</h3></summary>
  <p><strong>Catatan:</strong> Cara cepat membaca rentang K sah pada diagram Bode dan tempat kedudukan akar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan seluruh batasan kinerja ke dalam pertidaksamaan satu variabel K.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada Bode: menaikkan K menggeser kurva magnitudo ke atas sebesar +20·log10(K) dB tanpa mengubah fasa.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>K_kr penguatan kritis (titik kestabilan marjinal menurut Routh–Hurwitz atau ωpc).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot Bode G(jω) untuk K = 1. 2) Temukan |G| pada fasa −180°+PM_target → memberi K_max. 3) Temukan K_min dari konstanta galat. 4) Bandingkan K_min dan K_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 1/[(s+1)(s+2)(s+5)] = 1/(s³+8s²+17s+10), ω² = 17 sehingga K_kr = 8(17)−10 = 126 (stabil untuk K &lt; 126). Untuk PM ≥ 45°, K_max ≈ 10; sedangkan untuk target e_ss ≤ 0,05 (Kp ≥ 19), dibutuhkan K_min = 190. Karena K_min &gt; K_max, jendela kosong sehingga kompensator mutlak diperlukan. Latihan: cari PM maksimum bila K = 190 dipaksakan.</p>
  <h4>Batas Cakupan</h4><p>Hanya mengevaluasi ketidakstabilan linier; tidak mencakup osilasi batas akibat saturasi.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan kriteria Routh–Hurwitz dari Buku 72 dan spesifikasi Bode Bab 6. Rujukan: Dorf &amp; Bishop (2022), Bab 6 &amp; 10; Ogata (2010), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji keberadaan jendela [K_min, K_max] sehingga salah memilih jenis kompensator.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh offset (galat statik) pada plant tipe 0</h3></summary>
  <p><strong>Catatan:</strong> Mengapa penguat proporsional selalu menyisakan offset pada sistem tipe 0 kecuali K→∞.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan antara penguatan proporsional K, konstanta Kp, dan sensitivitas perubahan beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>e_ss = 1/(1 + K·G(0))</li>
    <li>gangguan beban statik d menghasilkan keluaran y_ss = d·G(0)/(1 + K·G(0)).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>d gangguan beban konstan; Kp = K·G(0).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung e_ss langkah tanpa gangguan. 2) Hitung deviasi keluaran akibat gangguan beban d. 3) Evaluasi apakah u_0 = K·e_ss masih dalam batas aktuator.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika motor DC memiliki G(0) = 1 dan target e_ss = 0,02, maka K = 49. Pada saat awal langkah satuan diterapkan, sinyal kendali melonjak menjadi u(0+) = 49, yang kemungkinan besar memotong batas tegangan catu daya. Latihan: hitung deviasi akibat gangguan torsi d = 0,2 bila K = 49.</p>
  <h4>Batas Cakupan</h4><p>Asumsi sistem berada pada daerah linear tanpa gesekan mati (deadzone).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterbatasan K tunggal dibandingkan lag (Bab 3) dan PI (Bab 14). Rujukan: Franklin et al. (2019), Bab 4; Åström &amp; Murray (2020), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan K sampai 500 pada plant tipe 0 bisa menghapus offset tanpa merusak margin fasa atau memicu saturasi aktuator.</p>
  </details>
  <details>
  <summary><h3>D. Sensitivitas terhadap variasi parameter plant</h3></summary>
  <p><strong>Catatan:</strong> Mengukur keunggulan umpan balik proporsional dalam meredam ketidakpastian penguatan plant.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sensitivitas fungsi alih tertutup T terhadap perubahan penguatan G menggunakan rumus Bode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>S_G^T(s) = (dT/T)/(dG/G) = 1/(1 + K·G(s)H(s)) = S(s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>S_G^T sensitivitas relatif fungsi alih tertutup terhadap variasi G.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung S_G^T pada frekuensi operasi rendah. 2) Kalikan dengan persentase perubahan parameter plant ΔG/G. 3) Bandingkan terhadap kesalahan sistem lup terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila K·G(0) = 19, perubahan penguatan plant sebesar ±20% (akibat suhu atau keausan) hanya mengubah penguatan lup tertutup sebesar ±20%/(1+19) = ±1,0%! Latihan: hitung penguatan lup minimum agar variasi ±30% pada plant diredam menjadi ≤ ±2%.</p>
  <h4>Batas Cakupan</h4><p>Analisis hanya valid untuk variasi parameter kecil (linierisasi lokal); variasi besar memerlukan uji sudut ekstrem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan sensitivitas dasar Bab 1D dan evaluasi kokoh Bab 18. Rujukan: Dorf &amp; Bishop (2022), Bab 4; Golnaraghi &amp; Kuo (2017), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira sensitivitas terhadap variasi sensor H(s) juga ikut kecil — padahal S_H^T ≈ −1 pada frekuensi rendah!</p>
  </details>
  <details>
  <summary><h3>E. Biaya usaha kendali puncak (control effort) dan kejenuhan aktuator</h3></summary>
  <p><strong>Catatan:</strong> Trade-off antara kecepatan naik akibat K besar dan lonjakan sinyal kendali u(0+).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung usaha kendali awal u(0+) akibat perubahan set-point tangga untuk mencegah kejenuhan aktuator.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada umpan balik satuan dengan kompensator K murni, u(0+) = K·r(0+)</li>
    <li>kejenuhan efektif menurunkan penguatan ekivalen (describing function) dan dapat memicu osilasi.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>u_max batas sinyal aktuator fisik; r(0+) besar perubahan referensi tangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung u(0+) = K·r_max. 2) Bandingkan terhadap u_max. 3) Bila u(0+) &gt; u_max, periksa kemungkinan memakai ramp referensi atau membatasi K lalu memasang kompensator lag.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk aktuator servo dengan batas u_max = 10 V, langkah referensi 2 V membatasi penguatan proporsional statik maksimum K_sat = 5 V/V agar tidak mengalami saturasi di t = 0+. Latihan: tentukan batas maksimum r(0+) untuk K = 12 dan u_max = 24 V.</p>
  <h4>Batas Cakupan</h4><p>Analisis kejenuhan bersifat batas desain linear; dinamika anti-windup dibahas lebih lanjut pada Buku 74.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas proporsional ke analisis noise amplification dan saturasi di Bab 15. Rujukan: Åström &amp; Murray (2020), Bab 11; Franklin et al. (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simulasi linear tak terbatas untuk menyatakan desain K = 100 layak pakai di motor nyata bertenaga 12 V.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kriteria Pemilihan Spesifikasi Desain dan Kompromi Kinerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum cara menyusun spesifikasi desain yang konsisten, realistis, dan bebas kontradiksi sebelum memulai sintesis kompensator.</p>
  <details>
  <summary><h3>A. Penerjemahan kebutuhan mekanis menjadi metrik kendali</h3></summary>
  <p><strong>Catatan:</strong> Mengubah syarat operasi mesin (akurasi posisi, waktu siklus, bebas getar) menjadi angka PM, ωgc, dan Kv.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun tabel spesifikasi desain kuantitatif lengkap dari deskripsi kebutuhan rekayasa fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Batas tumbukan → %OS maksimum → PM minimum</li>
    <li>waktu siklus lintasan → ts maksimum → ωn dan ωgc minimum</li>
    <li>toleransi gerak lintasan → e_ss ramp → Kv minimum.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>e_track galat pelacakan kecepatan; v_ref kecepatan lintasan (rad/s atau m/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar setiap kendala fisik mekanis. 2) Ubah masing-masing menjadi batas metrik domain waktu. 3) Petakan ke PM, GM, ωgc, dan Kp/Kv/Ka. 4) Tetapkan prioritas wajib vs opsional.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan pemilah botol menuntut waktu pindah ≤ 0,8 s (ts ≤ 0,8 s), tidak boleh menabrak pembatas (%OS ≤ 5%), dan galat mengikuti konveyor 1 m/s maksimal 2 cm (e_ss ≤ 0,02 s). Terjemahan: ζ ≥ 0,69 (PM ≥ 65°), ωn ≥ 4/(0,69×0,8) = 7,25 rad/s (ωgc ≈ 5–7 rad/s), dan Kv ≥ 50 s⁻¹. Latihan: terjemahkan syarat %OS ≤ 12% dan ts ≤ 1,5 s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penyusunan lintasan gerak (motion profiling/S-curve) pada generator referensi.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan awal bagi studi kasus desain lengkap Bab 16–19. Rujukan: Dorf &amp; Bishop (2022), Bab 10; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan target %OS = 0% sekaligus waktu naik sangat cepat tanpa menyadari hal tersebut menuntut PM sangat besar dan rasio 1/α ekstrem.</p>
  </details>
  <details>
  <summary><h3>B. Mendeteksi spesifikasi yang saling bertentangan</h3></summary>
  <p><strong>Catatan:</strong> Checklist cepat untuk menangkap kombinasi target yang secara fisik sulit atau mustahil dicapai bersama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi konflik antara Kv tinggi, PM tinggi, ωgc rendah, dan batas derau sebelum membuang waktu iterasi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Konflik klasik: Kv sangat besar + ωgc rendah memaksa ekor lag panjang</li>
    <li>%OS sangat kecil + ts sangat kecil menuntut ωBW tinggi yang bertabrakan dengan resonansi mekanis atau laju aktuator.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ω_res frekuensi resonansi struktural terendah (rad/s); f_samp frekuensi pencuplikan bila akan didigitalisasi (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan ωgc target terhadap ω_res/5 dan ω_derau/10. 2) Bandingkan kebutuhan φm terhadap batas 60° per tahap lead. 3) Evaluasi apakah e_ss ramp menuntut β &gt; 20.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah sistem meminta ωgc ≤ 2 rad/s (menghindari resonansi rangka 10 rad/s) namun sekaligus menuntut ts ≤ 0,5 s (yang membutuhkan ωgc ≈ 8–10 rad/s). Kedua syarat ini bertentangan secara matematis sehingga salah satunya harus dilonggarkan atau struktur rangka diperkaku. Latihan: temukan konflik antara target ts = 0,2 s dan batas filter derau 10 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ulang struktur mekanis untuk menaikkan ω_res.</p>
  <h4>Keterkaitan</h4><p>Berkaitan langsung dengan integral Bode Bab 6E dan pilihan arsitektur pada subbab 11C. Rujukan: Åström &amp; Murray (2020), Bab 12 &amp; 14; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menjalankan perangkat lunak optimasi otomatis pada spesifikasi yang bertentangan dan mendapatkan kompensator berorde tinggi tak-realistis.</p>
  </details>
  <details>
  <summary><h3>C. Pohon keputusan: K murni, lead, lag, lag–lead, atau PID</h3></summary>
  <p><strong>Catatan:</strong> Panduan sistematis memilih arsitektur kompensator paling sederhana yang mampu memenuhi semua spesifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih jenis kompensator secara tepat guna tanpa over-engineering maupun kekurangan derajat kebebasan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji K murni → cukup? selesai. Gagal e_ss saja (transien baik) → Lag (atau PI). Gagal PM/kecepatan saja (e_ss baik) → Lead (atau PD). Gagal keduanya → Lag–Lead (atau PID).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>DOFs derajat kebebasan perancangan; P_order orde kompensator.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek jendela [K_min, K_max]. 2) Cek kecukupan ωgc dan PM pada K_min. 3) Pilih struktur terkecil yang mengatasi kekurangan. 4) Dokumentasikan alasan pemilihan sebelum sintesis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu tungku pemanas memiliki G(s) = 1/(20s+1) dan membutuhkan e_ss = 0 pada set-point suhu serta respons stabil tanpa osilasi, pilih PI (atau lag β besar), bukan lead karena fasa plant tidak pernah melampaui −90°. Latihan: tentukan pilihan kompensator terbaik untuk motor servo dengan PM = 20°, ωgc = 4 rad/s (target 8 rad/s), dan Kv = 5 s⁻¹ (target 25 s⁻¹).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kompensator satu derajat kebebasan; dua derajat kebebasan (feedforward) dibahas di Buku 79.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 1–10 menjadi satu alur keputusan sebelum masuk ke lag–lead (Bab 12–13) dan PID (Bab 14). Rujukan: Nise (2019), Bab 9; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Selalu memakai PID penuh sebagai pilihan bawaan pada sistem yang justru tidak membutuhkan aksi integral atau derivatif.</p>
  </details>
  <details>
  <summary><h3>D. Cadangan ketahanan (robustness margin) untuk variasi beban dan suhu</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan margin ekstra pada PM, GM, dan β untuk menjamin kinerja tetap aman saat kondisi operasi bergeser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan seberapa besar margin tambahan yang realistis ketika parameter plant berubah ±20% hingga ±50%.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Variasi penguatan K sebesar +6 dB mengikis GM sebesar 6 dB</li>
    <li>variasi kelembaman J mengubah ωn sebanding 1/√J dan ζ sebanding 1/√J (pada redaman konstan).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ΔK rentang variasi penguatan plant (dB); PM_nom margin fasa nominal (°).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan variasi minimum dan maksimum parameter fisik (massa, viskositas, penguatan penguat). 2) Desain agar kondisi nominal memiliki PM ≥ PM_min + 10° dan GM ≥ 8–10 dB. 3) Uji kondisi ekstrem (worst-case corners).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penggerak konveyor dengan beban berubah dari 10 kg (kosong) ke 30 kg (penuh), ωgc saat kosong dapat melonjak √3 ≈ 1,73 kali lebih tinggi. Desain yang hanya memiliki GM = 4 dB di beban penuh berpotensi tak stabil saat kosong. Latihan: hitung perubahan dB yang setara dengan kenaikan penguatan plant sebesar 1,5×.</p>
  <h4>Batas Cakupan</h4><p>Analisis sudut ekstrem bukan pengganti desain μ-sintesis untuk sistem berdimensi tinggi.</p>
  <h4>Keterkaitan</h4><p>Diaplikasikan pada protokol verifikasi komprehensif Bab 18. Rujukan: Åström &amp; Murray (2020), Bab 13; Dorf &amp; Bishop (2022), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Melakukan verifikasi hanya pada nilai parameter nominal dari lembar data katalog tanpa menguji batas toleransi produksi.</p>
  </details>
  <details>
  <summary><h3>E. Kriteria penerimaan spesifikasi akhir sebelum implementasi</h3></summary>
  <p><strong>Catatan:</strong> Daftar parameter numerik lengkap yang wajib dicatat dalam dokumen desain kompensator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun lembar spesifikasi penerimaan (acceptance test sheet) yang dapat diuji ulang secara objektif.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Meliputi: %OS, tr, ts (2% atau 5%), e_ss langkah/ramp, PM, GM, ωgc, ωBW, Ms, usaha kendali puncak u_max, dan penguatan derau |Gc(jω_n)|.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ms puncak sensitivitas; u_rms nilai efektif usaha kendali akibat derau.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cantumkan nilai target, batas lulus/gagal, dan metode pengukuran untuk setiap metrik. 2) Simpan hasil simulasi nominal dan ekstrem. 3) Tandai setiap kompromi yang disetujui.</p>
  <h4>Contoh &amp; latihan</h4><p>Lembar penerimaan motor posisi mencantumkan: PM ≥ 50° (aktual 53,2°), GM ≥ 10 dB (aktual 14,1 dB), Kv ≥ 20 s⁻¹ (aktual 21,4 s⁻¹), %OS ≤ 12% (aktual 9,8%), ts(2%) ≤ 1,0 s (aktual 0,82 s), Ms ≤ 1,8 (aktual 1,56). Latihan: lengkapi lembar penerimaan dengan menambahkan batas u_max ≤ 24 V untuk langkah referensi 10°.</p>
  <h4>Batas Cakupan</h4><p>Hanya mencakup kriteria kinerja sinyal kontinu linear dan saturasi awal; protokol pengujian produksi berada di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Menjadi format pelaporan standar untuk contoh desain Bab 16–19. Rujukan: Franklin et al. (2019), Bab 6; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan fungsi alih Gc(s) saja kepada tim implementasi tanpa menyertakan batas margin fasa, frekuensi crossover, maupun usaha kendali maksimum.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Kompensator Lag–Lead: Struktur dan Desain via Root Locus</h2></summary>
<p><strong>Catatan:</strong> Bab ini menggabungkan perbaikan transien (lead) dan perbaikan galat keadaan tunak (lag) dalam satu kompensator berorde dua melalui metode tempat kedudukan akar.</p>
  <details>
  <summary><h3>A. Fungsi alih kanonik lag–lead dan pemisahan pita kerja</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan struktur kaskade lead dan lag beserta bentuk terpadu berparameter (α, β, τ1, τ2).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bagian lead dan bagian lag di dalam satu fungsi alih orde dua serta memverifikasi hubungan penguatannya.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gc(s) = Kc·[(s + 1/τ1)/(s + 1/(ατ1))]·[(s + 1/τ2)/(s + 1/(βτ2))] dengan 0 &lt; α &lt; 1 (lead), β &gt; 1 (lag), dan umumnya τ2 ≫ τ1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>τ1 konstanta waktu bagian lead; τ2 konstanta waktu bagian lag; α rasio lead; β rasio lag.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kelompokkan dua pasangan (s+z)/(s+p). 2) Identifikasi pasangan dengan z &lt; p sebagai lead dan pasangan dengan p &lt; z sebagai lag. 3) Hitung penguatan DC Gc(0) = Kc·α·β dan penguatan frekuensi tinggi Kc.</p>
  <h4>Contoh &amp; latihan</h4><p>Kompensator Gc(s) = 10·[(s+2)/(s+10)]·[(s+0,2)/(s+0,02)] memiliki bagian lead (z1=2, p1=10, α=0,2), bagian lag (z2=0,2, p2=0,02, β=10), Kc=10, sehingga penguatan DC = 10×0,2×10 = 20 (+26 dB) dan penguatan frekuensi tinggi = 10 (+20 dB). Latihan: tentukan α, β, dan Gc(0) jika p2 diubah menjadi 0,04.</p>
  <h4>Batas Cakupan</h4><p>Kasus khusus β = 1/α (jaringan RC pasif klasik) dibahas terpisah pada subbab 12E.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar desain terpisah root locus (subbab 12B–12D) maupun Bode (Bab 13). Rujukan: Ogata (2010), Bab 6-8; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kedua pasang pole–zero terlalu berdekatan sehingga efek lead dan lag saling menetralkan.</p>
  </details>
  <details>
  <summary><h3>B. Tahap 1 root locus: Merancang bagian lead untuk kutub dominan sd</h3></summary>
  <p><strong>Catatan:</strong> Menggeser cabang tempat kedudukan akar agar melintasi titik sd target sebelum menambahkan bagian lag.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan (z1, p1) dan penguatan awal Kc1 sehingga spesifikasi %OS dan ts tercapai terlebih dahulu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Defisiensi sudut φ = −180° − ∠G(sd) + θ_cadangan_lag (umumnya +3° hingga +5° untuk mengantisipasi lag)</li>
    <li>hitung (z1, p1) dan Kc1 dari kriteria sudut dan magnitudo.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>z1 = 1/τ1; p1 = 1/(ατ1); Kv_lead konstanta galat setelah tahap lead saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan sd dari %OS dan ts. 2) Hitung sudut φ yang diperlukan. 3) Pilih z1 dan p1 (bisektris atau pembatalan kutub lambat). 4) Hitung Kc1 dan Kv_lead = Kc1·α·lim(s→0) s·G(s).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 1/[s(s+1)(s+4)] dengan sd = −1,5 + j2,0 (ζ = 0,6, ts ≈ 2,67 s), ∠G(sd) = −269,57° (defisiensi φ = 89,57°). Dengan pembatalan kutub −1 (z1 = 1, θz = 104,04°), sudut kutub lead yang dibutuhkan adalah θp = 104,04°−89,57° = 14,47° sehingga p1 = 1,5 + 2,0/tan(14,47°) = 9.25 rad/s. Kriteria magnitudo memberi Kc1 = |sd|·|sd+4|·|sd+9.25| = 64.06, sehingga Kv_lead = 64.06×(1/9.25)/4 = 1.73 s⁻¹. Latihan: bandingkan sudut θp bila z1 digeser ke 0,5 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Jangan melakukan tahap lag terlebih dahulu pada root locus karena nilai Kv_lead sangat menentukan berapa besar β yang diperlukan.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk perhitungan rasio β pada subbab 12C. Rujukan: Nise (2019), Bab 9; Ogata (2010), Bab 6-8.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan nilai α pada Kv_lead sehingga salah memperkirakan rasio β tahap kedua.</p>
  </details>
  <details>
  <summary><h3>C. Tahap 2 root locus: Menentukan rasio β dan dipole lag (z2, p2)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sisa kekurangan konstanta galat setelah tahap lead dan merancang bagian lag dekat origin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan β, z2, dan p2 agar Kv_target tercapai tanpa menggeser kutub dominan sd secara berarti.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>β = Kv_target / Kv_lead (bila β &gt; 1)</li>
    <li>pilih z2 ≤ 0,1·|sd| (praktis 0,05–0,2 rad/s)</li>
    <li>hitung p2 = z2/β</li>
    <li>verifikasi −5° ≤ ∠((sd+z2)/(sd+p2)) ≤ 0°.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>β rasio tambahan yang harus disumbangkan oleh bagian lag.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung β = Kv_target / Kv_lead. 2) Pastikan β &gt; 1 (jika ≤ 1, lead saja sudah cukup!). 3) Pilih z2 dekat origin. 4) Hitung p2 = z2/β. 5) Verifikasi kontribusi sudut negatif lag di sd &lt; 5°.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh dengan Kv_lead = 1.73 s⁻¹ dan target Kv = 10 s⁻¹, didapat β = 10/1.73 = 5.78. Untuk |sd| = 2,5, pilih z2 = 0,15 rad/s dan p2 = 0,15/5.78 = 0.0260 rad/s. Cek sudut: ∠((sd+0,15)/(sd+0.0260)) = -2.37°, sangat aman! Latihan: hitung p2 dan sudut lag bila z2 digeser menjadi 0,25 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Jika β &gt; 15–20, pertimbangkan apakah aksi integral (PI/PID) lebih sederhana secara implementasi.</p>
  <h4>Keterkaitan</h4><p>Nilai (z1, p1, z2, p2) dirakit dan diverifikasi ulang pada subbab 12D. Rujukan: Ogata (2010), Bab 6-8; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan β = Kv_target / Kv_uncomp (lupa membagi dengan peningkatan yang sudah diberikan bagian lead) sehingga terjadi over-compensation.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi menyeluruh akar tertutup dan pengaruh dipole lag</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa keempat kutub lup tertutup (atau lebih) beserta residu kutub dekat origin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memvalidasi bahwa spesifikasi %OS, ts, dan e_ss semuanya terpenuhi oleh sistem lag–lead lengkap.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Persamaan karakteristik: 1 + Kc·[(s+z1)(s+z2)/((s+p1)(s+p2))]·G(s) = 0</li>
    <li>evaluasi koreksi kecil Kc akibat magnitudo |(sd+z2)/(sd+p2)| ≈ 0,97–0,99.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>p_dom pasangan kutub dominan; p_lag kutub tertutup dekat origin; p_hi kutub tertutup cepat.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ulang seluruh akar persamaan karakteristik lup tertutup. 2) Pastikan p_dom masih berada dekat sd. 3) Cek jarak p_hi ≥ 4·σ. 4) Simulasikan respons langkah penuh untuk memastikan ekor lag tidak merusak ts.</p>
  <h4>Contoh &amp; latihan</h4><p>Koreksi magnitudo akibat dipole (0,15 / 0.0260) menaikkan Kc dari 64.06 menjadi 65.96 (faktor 1/0.971) sehingga Kv aktual menjadi 10.30 s⁻¹. Ekor lag meluruh di sekitar −0,14 rad/s dengan amplitudo awal sangat kecil (&lt; 2%). Latihan: bandingkan waktu penetapan 2% vs 5% saat residu lag sebesar 2,5%.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan numerik dilakukan untuk model LTI; saturasi aktuator tetap harus diuji di simulasi non-linear.</p>
  <h4>Keterkaitan</h4><p>Mempersiapkan perbandingan langsung dengan metode desain lag–lead via Bode pada Bab 13. Rujukan: Nise (2019), Bab 9; Franklin et al. (2019), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji simulasi domain waktu hanya karena keempat kriteria matematis di titik sd tampak sudah terpenuhi.</p>
  </details>
  <details>
  <summary><h3>E. Kasus khusus β = 1/α dan realisasi jaringan pasif lag–lead RC</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur jaringan jembatan RC tunggal yang menghasilkan efek lag–lead tanpa dua penguat terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung hubungan nilai R1, R2, C1, dan C2 untuk realisasi lag–lead pasif dengan kendala β = 1/α.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gc(s) = [(R1C1s+1)(R2C2s+1)] / [R1R2C1C2s² + (R1C1+R2C2+R1C2)s + 1]</li>
    <li>kendala pasif memaksa koefisien silang menghasilkan β = 1/α &gt; 1.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>R1, C1 cabang seri (lead); R2, C2 cabang shunt (lag).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan β = 1/α bila ingin memakai 1 jaringan pasif tanpa buffer. 2) Tetapkan τ1 = R1C1 dan τ2 = R2C2. 3) Cocokkan suku tengah R1C1 + R2C2 + R1C2 = ατ1 + βτ2. 4) Pecahkan R2/R1 dari persamaan kuadrat tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain dengan α = 0,1 dan β = 10, satu jaringan pasif 2-resistor 2-kapasitor menghemat satu op-amp penyangga dibanding kaskade RC terpisah, walau mengorbankan kebebasan memilih α dan β secara independen. Latihan: turunkan persamaan rasio R1/R2 jika τ1 = 0,1 s, τ2 = 1 s, α = 0,2, dan β = 5.</p>
  <h4>Batas Cakupan</h4><p>Dalam implementasi modern (op-amp aktif atau digital), batasan β = 1/α tidak diperlukan sehingga α dan β bebas dipilih.</p>
  <h4>Keterkaitan</h4><p>Melengkapi realisasi fisik lead (Bab 2E) dan lag (Bab 3E). Rujukan: Ogata (2010), Bab 6-8; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mencoba merealisasikan α = 0,2 dan β = 20 menggunakan satu jaringan jembatan RC pasif tanpa menyadari syarat wajib β = 1/α.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan lag–lead root locus vs kompensasi bertahap terpisah</h3></summary>
  <p><strong>Catatan:</strong> Kapan memilih jaringan orde dua terintegrasi versus dua blok fungsional terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kemudahan penyetelan ulang (re-tuning) di lapangan antara bentuk kaskade terfaktor dan bentuk polinomial tergabung.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Bentuk kaskade memungkinkan penyesuaian konstanta galat β secara terpisah dari fasa puncak α tanpa mengulang seluruh sintesis.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>τ1, τ2 parameter konstanta waktu yang dipisahkan minimal 1 dekade.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Periksa apakah τ2/τ1 ≥ 10. 2) Simpan dan dokumentasikan dalam bentuk terfaktor G_lead(s)·G_lag(s). 3) Hindari mengekspansi menjadi rasio polinomial sebelum tahap implementasi akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila tim lapangan perlu menaikkan Kv sebesar 1,5× akibat perubahan beban konveyor, bentuk terfaktor cukup menurunkan p2 sebesar 1,5× tanpa menyentuh pasangan (z1, p1) yang sudah diuji getarannya. Latihan: jelaskan risiko sensitivitas koefisien polinomial jika Gc(s) diperluas menjadi bentuk pecahan orde dua.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas implementasi digital direct-form I vs cascade second-order sections (milik Buku 77).</p>
  <h4>Keterkaitan</h4><p>Menutup pendekatan bidang-s lag–lead sebelum beralih ke Bode di Bab 13. Rujukan: Åström &amp; Murray (2020), Bab 11; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan urutan penyetelan di lapangan dengan menggeser kutub lead untuk mengatasi galat statik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kompensator Lag–Lead: Desain via Diagram Bode</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan prosedur praktis merancang kompensator lag–lead dalam domain frekuensi dengan memilih ωgc target secara bebas dari keterbatasan lag tunggal.</p>
  <details>
  <summary><h3>A. Kelebihan desain Bode lag–lead dibanding lag atau lead tunggal</h3></summary>
  <p><strong>Catatan:</strong> Kebebasan menentukan frekuensi persilangan penguatan ωgc' sekaligus memenuhi PM dan konstanta galat tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara grafis bagaimana segmen lag menurunkan penguatan di sekitar ωgc dan segmen lead mengangkat fasa di titik yang sama.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada kurva L1(jω) = K·G(jω), lag menarik kurva magnitudo turun di ωgc' tanpa banyak mengurangi fasa, sementara lead mengangkat fasa ke atas PM_target.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ωgc' frekuensi crossover desain pilihan perancang (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Naikkan K agar memenuhi Kv target. 2) Pilih ωgc' yang lebih cepat daripada hasil lag tunggal namun lebih rendah dari lead tunggal. 3) Gunakan lag untuk menyetel magnitudo di ωgc' menjadi 0 dB dan lead untuk menyetel PM di ωgc'.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk plant G(s) = 1/[s(s+1)(0,5s+1)] dengan Kv = 10 s⁻¹ dan PM = 50°: lag tunggal menjatuhkan ωgc ke ~0,35 rad/s (sangat lambat), sedangkan lag–lead memungkinkan kita mengunci ωgc' = 1,5 rad/s (4× lebih cepat!). Latihan: bandingkan bandwidth kasar ωBW antara desain lag tunggal dan lag–lead.</p>
  <h4>Batas Cakupan</h4><p>Hanya cocok untuk plant berfase minimum tanpa resonansi tajam di sekitar ωgc' pilihan.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan desain lead Bode (Bab 7) dan lag Bode (Bab 9). Rujukan: Ogata (2010), Bab 7-13; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memilih ωgc' sama persis dengan titik persilangan plant awal sehingga kehilangan kesempatan mempercepat atau meredam sistem secara seimbang.</p>
  </details>
  <details>
  <summary><h3>B. Tahap lag Bode: Menentukan z2, p2, dan faktor β</h3></summary>
  <p><strong>Catatan:</strong> Merancang bagian lag terlebih dahulu pada domain frekuensi agar magnitudo di ωgc' yang dipilih menjadi 0 dB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung nilai β, z2, dan p2 untuk memposisikan ωgc tepat di frekuensi desain ωgc' pilihan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pilih z2 = ωgc'/10 (satu dekade di bawah ωgc')</li>
    <li>hitung atenuasi dari L1(jωgc') sehingga β = |L1(jωgc')| (dengan mempertimbangkan lonjakan gain lead 1/√α jika ωm = ωgc').</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>β factor atenuasi frekuensi tinggi; θ_lag ≈ −5° hingga −6° kehilangan fasa di ωgc'.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tetapkan ωgc' (biasanya pada frekuensi di mana ∠L1 ≈ −140° s.d. −180°). 2) Pilih z2 = ωgc'/10. 3) Hitung fasa lag di ωgc' untuk ditambahkan ke kebutuhan lead. 4) Sesuaikan β agar magnitudo total = 0 dB di ωgc'.</p>
  <h4>Contoh &amp; latihan</h4><p>Di ωgc' = 1,5 rad/s pada L1(s) = 10/[s(s+1)(0,5s+1)], didapat ∠L1(j1,5) = −90° − 56,3° − 36,9° = −183,2° dan |L1(j1,5)| = 2,96 (+9,43 dB). Letakkan z2 = 0,15 rad/s agar fasa lag hanya ≈ −5,5°. Latihan: hitung besar atenuasi dB yang dibutuhkan jika bagian lead turut menyumbang +7,66 dB di ωgc'.</p>
  <h4>Batas Cakupan</h4><p>Ingat bahwa pada desain lag–lead terpadu, nilai β juga harus meredam lonjakan magnitudo +10·log10(1/α) dB dari bagian lead di ωgc'!</p>
  <h4>Keterkaitan</h4><p>Tahap ini diselaraskan langsung dengan perhitungan sudut lead pada subbab 13C. Rujukan: Ogata (2010), Bab 7-13; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Lupa memasukkan lonjakan magnitudo bagian lead sebesar 1/√α saat menghitung β sehingga ωgc akhir meleset ke kanan dari ωgc'.</p>
  </details>
  <details>
  <summary><h3>C. Tahap lead Bode: Menentukan φm, α, z1, dan p1 pada ωgc'</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kontribusi fasa positif yang diperlukan agar margin fasa total tepat mencapai PM_target di ωgc'.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang pasangan (z1, p1) sehingga fasa puncak ωm jatuh tepat di ωgc'.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>φm = PM_target − (180° + ∠L1(jωgc')) + |θ_lag| + θ_aman</li>
    <li>α = (1−sin φm)/(1+sin φm)</li>
    <li>z1 = ωgc'√α</li>
    <li>p1 = ωgc'/√α.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>θ_lag kehilangan fasa negatif dari bagian lag di ωgc' (°); θ_aman cadangan kecil 2°–5°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung kekurangan fasa di ωgc' termasuk |θ_lag|. 2) Pastikan φm ≤ 60°–65°. 3) Hitung α, z1, dan p1. 4) Cek magnitudo lead di ωgc' sebesar 1/√α.</p>
  <h4>Contoh &amp; latihan</h4><p>Melanjutkan contoh di ωgc' = 1,5 rad/s (∠L1 = −183,2°, |θ_lag| = 5,5°, PM_target = 50°, θ_aman = 3°): φm = 50° − (−3,2°) + 5,5° + 3° = 61,7°! Itu memberi α = (1−sin 61,7°)/(1+sin 61,7°) = 0,0636, √α = 0,252, z1 = 1,5×0,252 = 0,378 rad/s, dan p1 = 1,5/0,252 = 5,95 rad/s. Latihan: hitung ulang β = |L1(j1,5)| · (1/√α) dengan normalisasi Gc_lead(0) = 1.</p>
  <h4>Batas Cakupan</h4><p>Jika φm &gt; 65°, turunkan ωgc' sedikit ke kiri (tempat fasa plant belum jatuh tajam) atau pakai dua tahap lead.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan kedua tahap dalam satu persamaan utuh pada subbab 13D. Rujukan: Nise (2019), Bab 11; Ogata (2010), Bab 7-13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan fasa lag saat menghitung φm sehingga PM aktual kurang 5°–6° dari target.</p>
  </details>
  <details>
  <summary><h3>D. Perakitan Gc(s) penuh dan verifikasi titik persilangan 0 dB</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan K, bagian lag, dan bagian lead serta memvalidasi |L_total(jωgc')| = 1 dan PM akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun fungsi alih akhir lag–lead secara eksak dan memastikan tidak terjadi persilangan magnitudo ganda.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L_total(s) = K · [(τ1s+1)/(ατ1s+1)] · [(τ2s+1)/(βτ2s+1)] · G(s)</li>
    <li>syarat wajib: hanya ada satu titik potong 0 dB dengan kemiringan mendekati −20 dB/dekade.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>β_total = |L1(jωgc')| / √α (bila kedua bagian dinormalisasi ke DC gain = 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis seluruh faktor Gc(s) dalam satu baris terfaktor. 2) Cek nilai Gc(0) = K. 3) Evaluasi magnitudo dan fasa eksak di ωgc'. 4) Periksa GM di ωpc baru dan pastikan kurva magnitudo tidak memotong 0 dB tiga kali.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari L1(1,5) = 2,96 dan 1/√α = 1/0,252 = 3,968, diperoleh β_total = 2,96×3,968 = 11,75 (cek: p2 = 0,15/11,75 = 0,0128 rad/s). Evaluasi di ω = 1,5: magnitudo tepat 1,00 (0,0 dB) dan fasa total = −183,2° − 5,3° + 61,7° = −126,8° (PM = 53,2° ≥ 50°!). Latihan: cek penguatan frekuensi tinggi total Kc = K/(α·β) dibanding lag tunggal.</p>
  <h4>Batas Cakupan</h4><p>Untuk sistem yang memiliki resonansi mekanis dekat ωgc', periksa pula puncak sensitivitas komplementer Mp.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola langsung bagi studi kasus desain lengkap di Bab 17–18. Rujukan: Ogata (2010), Bab 7-13; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menulis bagian lead dan lag dengan normalisasi berbeda (satu bentuk monik, satu bentuk konstanta waktu) sehingga penguatan akhir meleset satu faktor α·β.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan alternatif β = 1/α pada domain frekuensi</h3></summary>
  <p><strong>Catatan:</strong> Menyesuaikan prosedur Bode ketika kendala jaringan RC pasif (β = 1/α) diberlakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menemukan ωgc' baru dari titik −180° + PM_target + θ_aman pada L1 tanpa bebas memilih β dan α secara terpisah.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada metode Ogata (β = 1/α), ωgc' dicari langsung di mana ∠L1(jωgc') = −180°</li>
    <li>kemudian atenuasi lag menetapkan β = 1/α dan lonjakan lead ikut ditentukan oleh α.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>τ1, τ2 parameter jaringan jembatan RC pasif.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cari frekuensi ωgc' di sekitar fasa −180°. 2) Tetapkan β dari magnitudo dB di ωgc'. 3) Hitung α = 1/β dan cek apakah φm yang tersedia cukup. 4) Pilih z2 = ωgc'/10 dan sesuaikan z1 = ωgc'√α.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika |L1(jωgc')| = +12 dB di ωgc' tempat ∠L1 = −160°, maka memilih β = 1/α = 10^(12/20) = 3,98 (α = 0,251) memberi fasa maksimum φm = arcsin(0,749/1,251) = 36,8° (minus rugi lag ≈ 5°). Latihan: uji apakah φm tersebut cukup untuk target PM = 45°.</p>
  <h4>Batas Cakupan</h4><p>Kurang fleksibel dibandingkan desain independen; jarang dipakai pada pengendali berbasis op-amp aktif atau digital.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan metode klasik Ogata ke realisasi fisik Bab 12E. Rujukan: Ogata (2010), Bab 7-13; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan syarat β = 1/α pada desain aktif padahal memisahkan α dan β memberi kinerja derau dan kecepatan jauh lebih baik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Perbandingan Kompensator Lead/Lag/Lag–Lead vs Pengendali PID</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kesetaraan struktural dan kriteria pemilihan praktis antara keluarga kompensator klasik dengan keluarga pengendali P, PI, PD, dan PID.</p>
  <details>
  <summary><h3>A. Kesetaraan aljabar: PD terfilter vs Lead</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kompensator lead adalah bentuk kausal dan praktis dari pengendali PD.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi secara eksak parameter antara PD terfilter dan jaringan lead serta menjelaskan perbedaan penguatan frekuensi tinggi.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PD ideal Kp(1 + Td·s) tak-kausal dan punya penguatan ∞ di ω→∞</li>
    <li>PD terfilter Kp(1 + Td·s/(1 + Td·s/N)) tepat identik dengan Lead Kc(τs+1)/(ατs+1) dengan N+1 = 1/α.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N koefisien filter derivatif; τ = Td·(N+1)/N; α = 1/(N+1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan Kp, Td, dan N dari PID industri. 2) Hitung zc = 1/[Td·(N+1)/N] dan pc = N/Td. 3) Cek penguatan DC = Kp dan penguatan frekuensi tinggi = Kp(N+1).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah PD terfilter dengan Kp = 2, Td = 0,5 s, dan N = 9 memiliki nol di zc = 1/(0,5×10/9) = 1,8 rad/s, kutub di pc = 9/0,5 = 18 rad/s (α = 0,1), penguatan DC = 2, dan penguatan frekuensi tinggi = 20. Latihan: ubah lead Gc(s) = 4(s+2)/(s+16) menjadi parameter Kp, Td, dan N.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan mengabaikan fitur derivative-on-measurement (kick suppression) pada PLC industri.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada teori PID yang dibahas terperinci di Buku 74. Rujukan: Åström &amp; Murray (2020), Bab 11; Ogata (2010), Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan simulasi PD ideal tanpa kutub filter lalu membandingkannya secara tidak adil dengan kompensator lead kausal.</p>
  </details>
  <details>
  <summary><h3>B. Kesetaraan aljabar: PI vs Lag</h3></summary>
  <p><strong>Catatan:</strong> Perbedaan kunci antara kutub tepat di s = 0 (PI) versus kutub dekat origin s = −pc (Lag).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memutuskan kapan e_ss = 0 mutlak diperlukan (PI) dan kapan lag dengan e_ss kecil sudah lebih baik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PI: C(s) = Kp(1 + 1/(Ti·s)) = Kp(Ti·s+1)/(Ti·s) menaikkan tipe sistem sebesar +1</li>
    <li>Lag: Gc(s) = Kc·β·(τs+1)/(βτs+1) mempertahankan tipe sistem namun menaikkan penguatan DC sebesar β.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ti waktu integral (s); β faktor batas penguatan DC lag.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi apakah spesifikasi menuntut e_ss = 0 tepat atau sekadar ≤ batas kecil (mis. 1–2%). 2) Cek risiko integrator windup saat aktuator sering jenuh. 3) Pilih PI jika zero error mutlak wajib; pilih lag jika tidak butuh windup protection rumit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kendali suhu oven industri yang menghadapi perubahan suhu ruang perlahan, PI menghapus offset 100% (e_ss = 0). Sebaliknya, pada penyangga posisi analog tanpa perangkat lunak anti-windup, lag dengan β = 20 menurunkan offset ke &lt; 5% tanpa risiko kejenuhan integral tak terkendali. Latihan: tunjukkan bahwa PI adalah limit dari jaringan lag saat pc = 1/(βτ) → 0.</p>
  <h4>Batas Cakupan</h4><p>Teknik anti-windup untuk PI/PID dibahas secara khusus pada Buku 74.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pilihan praktis pada studi kasus industri Bab 16–19. Rujukan: Franklin et al. (2019), Bab 4 &amp; 6; Åström &amp; Murray (2020), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompensator lag dapat membuat e_ss langkah pada plant tipe 0 benar-benar nol.</p>
  </details>
  <details>
  <summary><h3>C. Kesetaraan aljabar: PID terfilter vs Lag–Lead</h3></summary>
  <p><strong>Catatan:</strong> Mengapa PID terfilter secara struktural adalah kasus batas dari kompensator lag–lead ketika kutub lag digeser ke origin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengonversi parameter PID paralel/seri terfilter menjadi bentuk lag–lead terfaktor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>PID seri terfilter: C(s) = Kc·(Ti·s+1)/(Ti·s) · (Td·s+1)/(αTd·s+1) memiliki satu kutub di origin, satu kutub cepat, dan dua nol nyata.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>PID paralel (ISA): Kp[1 + 1/(Ti·s) + Td·s/(1 + Td·s/N)]; tidak selalu dapat difaktorkan menjadi dua nol nyata.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis fungsi alih PID seri/interaktif. 2) Identifikasi bagian PI sebagai lag (dengan β → ∞) dan bagian PD terfilter sebagai lead. 3) Bandingkan letak nol–kutub terhadap desain Bode lag–lead.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kita mengganti kutub lag p2 = 0,0128 rad/s pada desain Bab 13D menjadi p2 = 0 (integrator murni), bagian lag berubah tepat menjadi PI dengan Ti = 1/0,15 = 6,67 s, sementara bagian lead tetap berfungsi sebagai PD terfilter! Latihan: periksa apakah penurunan fasa di ωgc' = 1,5 rad/s berubah banyak saat p2 digeser dari 0,0128 ke 0.</p>
  <h4>Batas Cakupan</h4><p>PID paralel dengan pasangan nol kompleks konjugat (terjadi saat Ti &lt; 4·Td) tidak dapat dipetakan langsung ke lag–lead nyata.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh rumpun kompensator klasik dengan arsitektur PID industri. Rujukan: Åström &amp; Murray (2020), Bab 11; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode penalaan Ziegler–Nichols untuk sistem yang memiliki spesifikasi PM dan GM ketat di domain frekuensi.</p>
  </details>
  <details>
  <summary><h3>D. Matriks keputusan kapan memakai Kompensator Klasik vs PID</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan terstruktur berdasarkan kriteria model plant, tujuan offset, hardware, dan derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih arsitektur kendali terbaik berdasarkan konteks proyek rekayasa nyata.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kriteria utama: ketersediaan model G(s), kebutuhan e_ss = 0 mutlak, ketersediaan perangkat keras (op-amp/RC vs PLC/MCU), kemudahan tuning lapangan, serta kendala roll-off derau.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan multi-kriteria (kualitatif terstruktur).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Nilai setiap kriteria pada sistem target. 2) Bila model akurat dan desain berbasis Bode/root locus diperlukan, gunakan Lead/Lag/Lag–Lead. 3) Bila model kasar dan tuning empiris lapangan diperlukan dengan PLC, gunakan PI/PID.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penggerak servo satelit dengan model inersia sangat akurat dan filter analog rendah-daya, desain lead dua-tahap (Bode) unggul karena spesifikasi PM, roll-off derau, dan stabilitas diketahui persis. Pada tangki pencampur pabrik tanpa model dinamis tepat, PI/PID PLC lebih mudah dirawat operator. Latihan: susun rekomendasi antara Lag vs PI untuk pengendali tekanan katup mekanik murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbandingan dengan MPC, LQR (Buku 78), atau kendali adaptif.</p>
  <h4>Keterkaitan</h4><p>Menjadi panduan praktis sebelum studi kasus perbandingan langsung di Bab 19. Rujukan: Nise (2019), Bab 9 &amp; 11; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menolak metode lag–lead di tim teknik karena menganggap satu-satunya alat industri modern hanyalah PID.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan biaya kompleksitas, penyetelan ulang, dan ketahanan</h3></summary>
  <p><strong>Catatan:</strong> Menimbang upaya perancangan awal melawan kemudahan pemeliharaan jangka panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai risiko kesalahan konfigurasi antara 3 parameter PID (Kp, Ti, Td) vs 4–5 parameter lag–lead (Kc, z1, p1, z2, p2).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Penambahan parameter memberi fleksibilitas bentuk Bode lebih halus, tetapi menuntut dokumentasi penautan parameter ke perilaku fisik agar mudah di-tune ulang.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas penyetelan (tuning sensitivity).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung jumlah parameter bebas yang dapat diubah operator. 2) Kelompokkan parameter lag–lead dalam bentuk (φm, ωm, β, z2) alih-alih polinomial. 3) Verifikasi ketahanan terhadap ±20% salah setel.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengemas parameter kompensator dalam bentuk fisik (target PM dan ωgc) jauh lebih aman bagi teknisi pemeliharaan dibanding memaparkan koefisien pecahan b0, b1, a0, a1 tanpa konteks. Latihan: rancang antarmuka penyetelan sederhana dengan 2 kenop logis untuk kompensator lead.</p>
  <h4>Batas Cakupan</h4><p>Hanya menilai aspek kontrol dan operasional rekayasa; tidak membahas biaya lisensi perangkat lunak.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan dengan PID sebelum masuk ke batas derau &amp; aktuator di Bab 15. Rujukan: Åström &amp; Murray (2020), Bab 11; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengubah satu koefisien polinomial penyebut secara manual tanpa menghitung ulang dampaknya pada lokasi kutub dan stabilitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Trade-Off Amplifikasi Derau, Usaha Kendali, dan Roll-Off</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas batas fisik paling sering terabaikan dalam desain lead dan lag–lead: penguatan derau sensor frekuensi tinggi dan saturasi aktuator.</p>
  <details>
  <summary><h3>A. Mekanisme amplifikasi derau oleh fungsi alih U(s)/N(s)</h3></summary>
  <p><strong>Catatan:</strong> Mengapa kompensator lead yang tampak mulus pada Y(s)/R(s) justru bisa memanaskan atau merusak aktuator akibat derau sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan dan membaca kurva Bode sensitivitas derau ke sinyal kendali U(jω)/N(jω).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>U(s) = Gc(s)·[R(s) − D(s) − N(s)] / [1 + L(s)] → sensitivitas derau ke aktuator: Q(s) = U(s)/N(s) = −Gc(s)·S(s).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Q(s) = −Gc(s)/(1+L(s)) sensitivitas kendali terhadap derau; N(s) derau pengukuran sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Plot |Q(jω)| dari 0,1·ωgc hingga 100·ωgc. 2) Perhatikan nilai asimtot tinggi |Q(∞)| ≈ |Gc(∞)| = Kc. 3) Bandingkan puncak |Q(jω)| terhadap perbandingan kapasitas aktuator dibagi amplitudo derau sensor.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sensor posisi memiliki riak derau 0,5% pada 300 rad/s dan kompensator lead memiliki |Gc(∞)| = Kc = 12, maka riak sinyal kendali mencapai 6% kapasitas penuh secara terus-menerus—memicu getaran mikro dan pemanasan kumparan motor! Latihan: hitung level riak aktuator jika dipasang double-lead dengan Kc = 35.</p>
  <h4>Batas Cakupan</h4><p>Analisis bersifat deterministik pita-sempit/pita-lebar sederhana; teori estimasi stokastik Kalman berada di Buku 78.</p>
  <h4>Keterkaitan</h4><p>Menjadi pemeriksaan keselamatan desain wajib pada Bab 18. Rujukan: Åström &amp; Murray (2020), Bab 12; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Hanya memplot respons keluaran y(t) terhadap derau tanpa mengecek sinyal usaha kendali u(t) yang masuk ke motor atau katup.</p>
  </details>
  <details>
  <summary><h3>B. Pengaruh rasio α dan lokasi kutub pc terhadap energi derau</h3></summary>
  <p><strong>Catatan:</strong> Mengukur lonjakan daya derau RMS pada aktuator sebagai fungsi dari parameter α lead.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih batas maksimum 1/α (atau batas minimum α) sesuai kualitas sinyal sensor di lapangan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Karena |Gc(jω)| mendekati 1/α kali penguatan DC untuk ω &gt; pc, energi derau pita-lebar naik sebanding (1/α)² apabila tidak difilter.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>σ_u deviasi standar (RMS) riak sinyal kendali; σ_n deviasi standar derau sensor.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tentukan spektrum frekuensi derau sensor (mis. putih hingga frekuensi f_c). 2) Estimasi σ_u ≈ |Gc(∞)|·σ_n untuk pita di atas pc. 3) Jika σ_u terlalu tinggi, perbesar α atau turunkan ωgc.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan α dari 0,2 (1/α = 5) menjadi 0,05 (1/α = 20) menaikkan amplitudo riak derau 4× lipat dan daya disipasi panas (sebanding kuadrat arus) sebesar 16× lipat pada resistansi kumparan motor! Latihan: hitung pengurangan daya panas jika φm diturunkan dari 60° menjadi 45°.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan beban motor bersifat resistif dominan untuk estimasi pemanasan I²R.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas rasio α Bab 2 &amp; Bab 8 dengan konsekuensi termal dan mekanis di dunia nyata. Rujukan: Åström &amp; Murray (2020), Bab 12; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih α = 0,02 demi mengejar PM tinggi di simulasi tanpa menghitung akibatnya pada pemanasan aktuator.</p>
  </details>
  <details>
  <summary><h3>C. Penambahan kutub filter lolos-rendah (high-frequency roll-off)</h3></summary>
  <p><strong>Catatan:</strong> Menyisipkan kutub tambahan ωf jauh di atas ωgc agar |Gc(jω)| turun −20 dB/dekade pada frekuensi derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang filter kutub tunggal atau orde dua di atas ωgc sambil menjaga rugi PM tetap terkendali.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Gc_filt(s) = Gc(s) / (s/ωf + 1)</li>
    <li>pada ωgc, rugi fasa = arctan(ωgc/ωf)</li>
    <li>pada ω = 10·ωf, tambahan atenuasi derau ≈ −20 dB.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>ωf frekuensi sudut filter lolos-rendah tambahan (rad/s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pilih ωf di rentang 5·ωgc hingga 15·ωgc (jauh di bawah ω_derau bila memungkinkan). 2) Hitung rugi fasa arctan(ωgc/ωf). 3) Jika rugi fasa mengurangi PM di bawah target, tambah θ_aman lead sebesar rugi fasa tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem dengan ωgc = 5 rad/s dan derau dominan di 250 rad/s, menyisipkan filter di ωf = 50 rad/s mengurangi PM hanya sebesar arctan(0,1) = 5,71°, tetapi memangkas riak derau di 250 rad/s sebesar 20·log10√(1+25) = 14,1 dB (lebih dari 5× lebih halus!). Latihan: hitung rugi fasa dan atenuasi di 250 rad/s bila ωf = 25 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Jika ω_derau terlalu dekat ke ωgc (kurang dari 3×), filter lolos-rendah sederhana tidak cukup dan diperlukan perbaikan sensor atau filter notch.</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada contoh desain komprehensif Bab 17 dan verifikasi Bab 18. Rujukan: Franklin et al. (2019), Bab 6; Åström &amp; Murray (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter di ωf = 2·ωgc tanpa menambah cadangan fasa lead sehingga sistem menjadi tak stabil atau berosilasi.</p>
  </details>
  <details>
  <summary><h3>D. Lonjakan usaha kendali transien (step kick) dan pembatasan laju</h3></summary>
  <p><strong>Catatan:</strong> Mengapa sinyal u(0+) akibat perubahan set-point tangga sangat besar pada jaringan lead.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi lonjakan u(0+) menggunakan Teorema Nilai Awal dan memilih strategi peredaman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Untuk umpan balik satuan: u(0+) = lim(s→∞) s·Gc(s)·S(s)·R(s) = Kc·r(0+) (jika plant strictly proper).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>u(0+) usaha kendali sesaat setelah langkah diterapkan; slew rate batas laju perubahan aktuator (V/s atau °/s²).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan Teorema Nilai Awal untuk menghitung u(0+). 2) Bandingkan terhadap u_max aktuator. 3) Bila u(0+) &gt; u_max, gunakan filter pra-kompensasi pada set-point r(t) atau batasi Kc.</p>
  <h4>Contoh &amp; latihan</h4><p>Lead dengan Kc = 46 (dari contoh Bab 7D) menghasilkan lonjakan sesaat u(0+) = 46 unit untuk langkah referensi 1 unit. Jika aktuator hanya mampu 10 unit, ia akan mengalami saturasi parah selama awal transien sehingga respons nyata melambat! Latihan: hitung u(0+) bila dipasang filter kutub tunggal di ωf = 50 rad/s (derajat relatif Gc menjadi 1 → u(0+) = 0!).</p>
  <h4>Batas Cakupan</h4><p>Filter pra-kompensasi referensi tidak mengubah stabilitas maupun penolakan gangguan lup tertutup.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keuntungan tersembunyi dari kutub filter subbab 15C terhadap kejenuhan awal aktuator. Rujukan: Åström &amp; Murray (2020), Bab 11; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Hanya meninjau u(t) di t &gt; 0,5 s sehingga melewatkan lonjakan pulsa ekstrem di t = 0+ yang memicu tripped protection pada driver motor.</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi saturasi dan kompensasi derau dalam implementasi nyata</h3></summary>
  <p><strong>Catatan:</strong> Langkah rekayasa gabungan saat batas sensor dan batas aktuator sama-sama ketat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun checklist mitigasi derau dan kejenuhan sebelum kompensator dipasang ke sistem fisik.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Urutan prioritas: (1) turunkan ωgc bila diizinkan spesifikasi, (2) bagi fasa ke 2 tahap lead agar 1/α kecil, (3) sisipkan filter ωf, (4) pakai filter referensi/ramp untuk langkah besar.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Trade-off bandwidth–derau–aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi ulang apakah spesifikasi ts benar-benar memerlukan ωgc tinggi. 2) Cek rasio ω_derau/ωgc. 3) Lakukan simulasi dengan menyertakan blok saturasi ±u_max dan derau putih terbatas pita.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penggerak kemudi kapal atau aktuator hidrolik berat, menurunkan target ωgc dari 10 rad/s ke 4 rad/s sering kali menghemat ukuran pompa hidrolik hingga separuh sekaligus menghilangkan masalah kavitasi akibat riak sinyal kendali. Latihan: susun tiga opsi revisi desain bila simulasi menunjukkan saturasi selama 0,4 s pertama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain filter Kalman maupun observer status (Buku 78).</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian teori sebelum memasuki empat bab studi kasus desain lengkap (Bab 16–19). Rujukan: Franklin et al. (2019), Bab 6 &amp; 9; Åström &amp; Murray (2020), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan penguatan perangkat keras penguat daya demi mengikuti sinyal berisik hasil desain yang salah spesifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Contoh Desain Lengkap 1: Sistem Posisi Motor DC (Root Locus)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan satu siklus lengkap desain dari spesifikasi hingga verifikasi penuh untuk penggerak posisi motor DC menggunakan pendekatan root locus.</p>
  <details>
  <summary><h3>A. Pemodelan plant motor DC dan evaluasi baseline</h3></summary>
  <p><strong>Catatan:</strong> Menyusun fungsi alih sudut posisi θ(s)/V(s) beserta parameter fisik nyata dan memeriksa performa awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kinerja sistem umpan balik satuan dengan K proporsional murni sebagai baseline.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Model tereduksi: G(s) = Km / [s(τm·s + 1)] dengan Km = 2 rad/(s·V) dan τm = 0,5 s → G(s) = 4 / [s(s+2)].</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Km konstanta penguatan kecepatan (rad/s·V); τm konstanta waktu mekanik (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis fungsi alih G(s). 2) Hitung K untuk memenuhi e_ss ramp ≤ 0,05 (Kv ≥ 20 s⁻¹). 3) Evaluasi ζ, %OS, dan ts baseline pada K tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Kv ≥ 20 s⁻¹: 4K/2 = 2K ≥ 20 → K ≥ 10. Pada K = 10, ωn = √40 = 6,32 rad/s dan ζ = 2/(2×6,32) = 0,158 (%OS ≈ 60,5%!), ts(2%) ≈ 4 s. Jelas baseline gagal memenuhi %OS ≤ 15% dan ts ≤ 1,0 s. Latihan: hitung K maksimum agar %OS ≤ 15% (ζ ≥ 0,517) dan bandingkan Kv-nya.</p>
  <h4>Batas Cakupan</h4><p>Induktansi jangkar La diabaikan (L/R ≪ τm) agar model tetap orde dua untuk analisis transparan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan metode evaluasi baseline Bab 10 dan spesifikasi Bab 11. Rujukan: Nise (2019), Bab 9; Ogata (2010), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan faktor penguatan pembilang (Km/τm = 4) saat menghitung Kv dari K.</p>
  </details>
  <details>
  <summary><h3>B. Penetapan target kutub dominan sd dan sintesis tahap lead</h3></summary>
  <p><strong>Catatan:</strong> Merancang bagian lead agar root locus melintasi target %OS ≤ 15% dan ts ≤ 1,0 s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung sd, defisiensi sudut φ, pasangan (z1, p1), dan penguatan Kc1.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Target %OS ≤ 12% (ζ = 0,56) dan ts ≤ 0,8 s (σ = 5,0 rad/s) → ωn = 5/0,56 = 8,93, ωd = 7,40 → sd = −5 + j7,40.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>sd = −5 + j7,40; cadangan fasa kecil untuk tahap lag berikutnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung ∠G(sd). 2) Tentukan defisiensi sudut φ. 3) Pilih z1 = 2 (batal kutub −2) atau letakkan di −3,5 untuk efisiensi α. 4) Hitung p1 dan Kc1.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk G(s) = 4/[s(s+2)] dan sd = −5 + j7,40: sudut di 0 adalah 124,0°, sudut di −2 adalah 112,1°, total −236,1°, sehingga φ = 56,1°. Dengan pembatalan z1 = 2: θp = 112,1°−56,1° = 56,0°, maka p1 = 5 + 7,40/tan(56,0°) = 9,99 ≈ 10 rad/s. Magnitudo: 4·Kc1/[|sd|·|sd+10|] = 1 → |sd| = 8,93, |sd+10| = 8,93, sehingga Kc1 = 79,76/4 = 19,94 ≈ 20. Kv_lead = 20×(4/10) = 8,0 s⁻¹. Latihan: cek ζ dan ts jika tanpa lag tambahan.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan pembatalan kutub stabil di −2 karena jauh di sebelah kiri origin dan tidak menimbulkan mode tak stabil.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prosedur tahap 1 Bab 12B secara utuh. Rujukan: Ogata (2010), Bab 6-6 &amp; 6-8; Nise (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Salah menghitung sudut vektor dari −2 ke −5+j7,40 sebagai 90°−arctan(3/7,4) alih-alih 90°+arctan(3/7,4).</p>
  </details>
  <details>
  <summary><h3>C. Sintesis tahap lag untuk mencapai Kv ≥ 20 s⁻¹</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan konstanta galat dari Kv_lead = 8,0 s⁻¹ ke target Kv ≥ 20 s⁻¹ tanpa merusak transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rasio β, lokasi dipole (z2, p2), dan koreksi sudut minor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>β = Kv_target / Kv_lead = 20 / 8,0 = 2,5</li>
    <li>pilih z2 = 0,4 rad/s (≪ |sd| = 8,93) sehingga p2 = 0,4/2,5 = 0,16 rad/s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>β = 2,5; dipole (0,4; 0,16) menghasilkan sudut lag sangat kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung β = 20/8,0 = 2,5. 2) Pilih z2 ≈ 0,045·|sd| = 0,4 rad/s. 3) Hitung p2 = 0,16 rad/s. 4) Cek sudut ∠((sd+0,4)/(sd+0,16)).</p>
  <h4>Contoh &amp; latihan</h4><p>Evaluasi sudut di sd = −5 + j7,40: arctan(7,4/−4,6) − arctan(7,4/−4,84) = 121,87° − 123,19° = −1,32°! Sangat aman (jauh di bawah batas 5°). Fungsi alih lengkap: Gc(s) = 20·[(s+2)/(s+10)]·[(s+0,4)/(s+0,16)]. Latihan: cek Kv_total = 20×(2/10)×(0,4/0,16)×(4/2).</p>
  <h4>Batas Cakupan</h4><p>Karena β = 2,5 kecil, residu ekor lambat jauh lebih kecil dibanding kasus β = 10.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan perhitungan tahap 2 Bab 12C menuju verifikasi akhir di subbab 16D. Rujukan: Nise (2019), Bab 9; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan β = 20/2 = 10 karena lupa bahwa bagian lead sudah menaikkan Kv dari 2 menjadi 8.</p>
  </details>
  <details>
  <summary><h3>D. Verifikasi lengkap akar tertutup, PM, GM, dan respons waktu</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi bahwa keempat spesifikasi (%OS, ts, Kv, PM) terpenuhi oleh desain akhir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa persamaan karakteristik lup tertutup, margin fasa, dan usaha kendali awal.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>L(s) = 80·(s+0,4)/[s(s+10)(s+0,16)]</li>
    <li>akar dominan berada dekat −5 ± j7,40 dan akar ketiga dekat −0,38 rad/s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Pola uji: Kv, %OS, ts(2%), PM, GM, u(0+).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Pastikan faktor (s+2) saling batal. 2) Evaluasi Kv = 80×0,4/(10×0,16) = 20,0 s⁻¹. 3) Periksa PM dan GM pada Bode L(jω). 4) Hitung u(0+) = Kc·r(0+).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk langkah satuan 1 rad, u(0+) = 20 V (batas penguat driver servo 24 V masih aman!). Pada ω ≈ 7,6 rad/s, |L(j7,6)| ≈ 1 dan sudut fasa ≈ −127° sehingga PM ≈ 53°, GM = ∞ (karena derajat relatif 2). Ekor lag berada di sekitar −0,38 rad/s dengan amplitudo &lt; 2%. Latihan: hitung ulang jika tegangan driver dibatasi 15 V.</p>
  <h4>Batas Cakupan</h4><p>Pembatalan pole–zero ideal di s = −2 harus dicek ulang apabila τm motor berubah ±20% akibat suhu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan kriteria penerimaan Bab 11E. Rujukan: Ogata (2010), Bab 6-8; Franklin et al. (2019), Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembatalan (s+2)/(s+2) berlaku persis selamanya tanpa memeriksa ketahanan terhadap pergeseran τm.</p>
  </details>
  <details>
  <summary><h3>E. Uji ketahanan terhadap pergeseran parameter τm ±20%</h3></summary>
  <p><strong>Catatan:</strong> Menguji apakah sedikit ketidakcocokan pembatalan kutub merusak kinerja motor DC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh pergeseran kutub plant dari −2 ke −1,6 dan −2,4 rad/s.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Jika τm = 0,6 s (kutub −1,67) atau 0,4 s (kutub −2,5), muncul dipole tertutup kecil dekat −2 yang menggeser sedikit PM dan %OS.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Dipole toleransi akibat ketakpastian τm.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung G(s) pada τm = 0,4 s dan 0,6 s. 2) Evaluasi PM, Kv, dan %OS baru. 3) Pastikan masih dalam batas aman.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat τm naik ke 0,6 s, penguatan DC plant Km/τm tetap 2 rad/(s·V) sehingga Kv tidak berubah, sementara PM bergeser sekitar ±3° dan tetap di atas 50°. Latihan: hitung pergeseran Kv bila Km sendiri turun sebesar 15%.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompensasi adaptif terhadap perubahan beban inersia besar.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus pertama dan membuka studi kasus domain frekuensi (Bab 17). Rujukan: Åström &amp; Murray (2020), Bab 13; Dorf &amp; Bishop (2022), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Tidak menguji ketahanan desain saat memakai metode pembatalan pole–zero.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Contoh Desain Lengkap 2: Lengan Robot Satu-Sendi (Bode Lag–Lead)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memaparkan desain lengkap lengan robot orde tiga (plant + aktuator) di domain frekuensi dengan target kecepatan dan derau sensor realistis.</p>
  <details>
  <summary><h3>A. Model plant lengan robot dan batas aktuator/sensor</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan dinamika sendi ditambah kutub aktuator listrik serta spesifikasi getar &amp; derau.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan target numerik Bode (PM, GM, ωgc, Kv) serta batas frekuensi derau.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>G(s) = 10 / [s(s+1)(s+10)] (dua kutub mekanik/aktuator + integrator posisi)</li>
    <li>target Kv ≥ 25 s⁻¹, PM ≥ 50°, GM ≥ 10 dB, ωgc ≈ 3–5 rad/s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Derau enkoder dominan di ω ≥ 150 rad/s; batas tegangan penguat 24 V.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung K awal untuk Kv = 25 s⁻¹. 2) Plot Bode L1(jω). 3) Evaluasi PM1 dan GM1 awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Kv = 25 s⁻¹: 10K/(1×10) = K = 25, sehingga L1(s) = 250 / [s(s+1)(s+10)]. Pada ωgc1 ≈ 4,6 rad/s, ∠L1 ≈ −90° − 77,7° − 24,7° = −192,4° (PM1 = −12,4°, tak stabil!). Latihan: cari ωpc awal di mana ∠L1 = −180°.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan lengan bergerak pada rentang linier atau gravitasi sudah dikompensasi statik.</p>
  <h4>Keterkaitan</h4><p>Mengikuti alur desain Bode Bab 13 dan pemeriksaan derau Bab 15. Rujukan: Ogata (2010), Bab 7-13; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung merancang lead tunggal tanpa memeriksa apakah GM dan penguatan derau tetap aman.</p>
  </details>
  <details>
  <summary><h3>B. Pemilihan ωgc' dan sintesis bagian lag pada Bode</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan penguatan lup di frekuensi ωgc' pilihan agar kurva dapat dikompensasi satu tahap lead.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan ωgc' = 4,0 rad/s, lokasi nol lag z2, dan menghitung rugi fasa lag.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada ωgc' = 4,0 rad/s: ∠L1(j4) = −90° − arctan(4) − arctan(0,4) = −90° − 75,96° − 21,80° = −187,76°. Magnitudo |L1(j4)| = 250 / [4·√17·√116] = 1,408 (+2,97 dB).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>z2 = ωgc'/10 = 0,40 rad/s; β akan diselesaikan setelah α lead diperoleh.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Evaluasi ∠L1(j4) dan |L1(j4)|. 2) Tetapkan z2 = 0,40 rad/s. 3) Estimasi rugi fasa lag ≈ −5,5° di ω = 4,0 rad/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena |L1(j4)| sudah cukup dekat 0 dB (+2,97 dB), lag terutama berperan meredam lonjakan gain lead 1/√α agar ωgc akhir tepat terkunci di 4,0 rad/s tanpa merusak Kv = 25 s⁻¹. Latihan: evaluasi ∠L1 dan |L1| jika ωgc' digeser ke 3,0 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Bagian lag tidak boleh diabaikan meskipun |L1(j4)| tampak kecil karena penambahan lead akan mengangkat magnitudo di 4 rad/s secara signifikan.</p>
  <h4>Keterkaitan</h4><p>Bersambung ke perhitungan lead di subbab 17C. Rujukan: Nise (2019), Bab 11; Ogata (2010), Bab 7-13.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperhitungkan kutub (s+10) pada perhitungan fasa di ω = 4 rad/s.</p>
  </details>
  <details>
  <summary><h3>C. Sintesis bagian lead pada ωgc' = 4,0 rad/s dan batas 1/α</h3></summary>
  <p><strong>Catatan:</strong> Menghitung sudut fasa lead yang diperlukan untuk mencapai PM ≥ 50° di ω = 4,0 rad/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan φm, α, z1, dan p1 serta memeriksa apakah rasio 1/α masih dalam batas derau aman.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Kebutuhan fasa: φm = PM_target − (180° + ∠L1(j4)) + |θ_lag| + θ_aman = 50° − (−7,76°) + 5,5° + 2° = 65,26° → cek! Karena agak tinggi, pertimbangkan ωgc' = 3,0 rad/s atau double-lead.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis satu-tahap: φm ≤ 60°–65°.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan φm di ωgc' = 4,0 rad/s (65,3°) vs ωgc' = 3,0 rad/s. 2) Di ω = 3,0 rad/s: ∠L1 = −90° − 71,57° − 16,70° = −178,27° → φm = 50° − 1,73° + 5,5° + 2° = 55,77° (lebih aman!). 3) Gunakan φm = 56° (α = 0,0935).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan bergeser dari 4,0 ke 3,0 rad/s, 1/α turun tajam dari 20,8 (+26,4 dB) menjadi 10,7 (+20,6 dB)! Didapat √α = 0,3058, z1 = 3,0×0,3058 = 0,917 rad/s, p1 = 3,0/0,3058 = 9,81 rad/s. Latihan: cek 1/α pada φm = 65,3°.</p>
  <h4>Batas Cakupan</h4><p>Satu kali iterasi memilih ωgc' lebih rendah menunjukkan kekuatan rekayasa trade-off dibanding memaksakan φm ekstrem.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan batas penguatan derau dari Bab 8A dan Bab 15B. Rujukan: Åström &amp; Murray (2020), Bab 12; Ogata (2010), Bab 7-13.</p>
  <h4>Kesalahan umum</h4><p>Tetap memaksakan ωgc' = 4,0 rad/s tanpa membandingkan ledakan penguatan 1/α terhadap 3,0 rad/s.</p>
  </details>
  <details>
  <summary><h3>D. Penyetelan akhir β, perakitan Gc(s), dan cek silang 0 dB</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai β eksak yang memadukan |L1(j3)| dan lonjakan lead 1/√α di ω = 3,0 rad/s.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merakit fungsi alih akhir lag–lead dan memastikan PM serta GM memenuhi target.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>|L1(j3)| = 250 / [3·√10·√109] = 2,524 (+8,04 dB)</li>
    <li>lonjakan lead 1/√α = 3,270 (+10,29 dB) → β = 2,524×3,270 = 8,25 (+18,33 dB).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>z2 = 0,30 rad/s; p2 = 0,30/8,25 = 0,0364 rad/s; Kc = 25/(α·β) = 25/(0,0935×8,25) = 32,4.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Tulis Gc(s) = 32,4·[(s+0,917)/(s+9,81)]·[(s+0,30)/(s+0,0364)]. 2) Verifikasi Gc(0) = 32,4×0,0935×8,25 = 25,0. 3) Evaluasi |L(j3)| dan ∠L(j3).</p>
  <h4>Contoh &amp; latihan</h4><p>Di ω = 3,0 rad/s: magnitudo tepat 1,00 (0,0 dB), fasa lag aktual = arctan(10) − arctan(82,5) = −5,01°, fasa total = −178,27° − 5,01° + 56,0° = −127,28° → PM = 52,7° (target ≥ 50° lulus!). Latihan: cari ωpc baru untuk memverifikasi GM ≥ 10 dB.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan analitis siap diverifikasi dengan simulasi langkah penuh dan pengujian derau.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan ke uji filter derau pada subbab 17E. Rujukan: Ogata (2010), Bab 7-13; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan verifikasi numerik bahwa Gc(0) masih tepat 25,0 setelah pembulatan z1, p1, z2, p2.</p>
  </details>
  <details>
  <summary><h3>E. Evaluasi penguatan derau dan penambahan filter ωf = 30 rad/s</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa riak aktuator di ω = 150 rad/s serta efek penambahan kutub filter lolos-rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur reduksi derau dan dampaknya pada PM serta GM akhir.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tanpa filter, |Gc(∞)| = 32,4 (+30,2 dB). Dengan filter ωf = 30 rad/s (10·ωgc): rugi fasa di ω = 3 rad/s hanya arctan(0,1) = 5,71°</li>
    <li>reduksi derau di ω = 150 rad/s adalah 14,1 dB!</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Filter tambahan: 1/(s/30 + 1).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cek PM baru = 52,7° − 5,7° = 47,0°. 2) Bila PM wajib ≥ 50°, naikkan ωf ke 50 rad/s (rugi fasa 3,4°, PM = 49,3°) atau naikkan φm lead sedikit sebesar +4°.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menaikkan ωf ke 60 rad/s, rugi fasa hanya arctan(0,05) = 2,86° sehingga PM tetap 49,8°–50,0°, sedangkan atenuasi derau di 150 rad/s mencapai 8,6 dB dan riak di atas 600 rad/s turun lebih dari 20 dB. Latihan: hitung ulang nilai Gc(s) bila φm dinaikkan dari 56° ke 60° dan ωf dipasang di 30 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi derau enkoder diskrit akibat kuantisasi pulsa per putaran.</p>
  <h4>Keterkaitan</h4><p>Menerapkan teknik Bab 15C secara konkret pada sistem fisik nyata. Rujukan: Åström &amp; Murray (2020), Bab 12; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan filter ωf di akhir proses tanpa menguji apakah PM akhir turun di bawah ambang spesifikasi.</p>
  </details>
  <details>
  <summary><h3>F. Ringkasan perbandingan hasil baseline vs lag–lead lengan robot</h3></summary>
  <p><strong>Catatan:</strong> Menampilkan peningkatan terukur sebelum dan sesudah kompensasi dalam satu tabel keputusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai apakah kompleksitas tambahan lag–lead (orde 2/3) terbayar oleh peningkatan performa.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Perbandingan PM (−12,4° → 52,7°), kestabilan (tak stabil → stabil), Kv (25 → 25 s⁻¹), dan penguatan derau.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan verifikasi pra-implementasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Susun metrik baseline vs akhir berdampingan. 2) Tandai seluruh syarat lulus/gagal. 3) Rekomendasikan nilai final ke tim implementasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Baseline K = 25 menghasilkan PM = −12,4° (berosilasi tak terbatas). Kompensator lag–lead terpasang memberi PM = 52,7°, ωgc = 3,0 rad/s, dan mempertahankan Kv = 25 s⁻¹ dengan roll-off derau yang terkendali. Latihan: tambahkan kolom estimasi usaha kendali puncak u(0+) ke tabel perbandingan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Data akhir berasal dari model linear kontinu; tahap commissioning di robot nyata tetap harus menaikkan K secara bertahap.</p>
  <h4>Keterkaitan</h4><p>Menjadi pola verifikasi menyeluruh yang diperluas pada Bab 18. Rujukan: Dorf &amp; Bishop (2022), Bab 10; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan keberhasilan hanya dengan satu angka (PM) tanpa menyandingkan metrik kecepatan, galat, dan derau.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Protokol Verifikasi Desain dan Audit Kesalahan Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyediakan daftar periksa audit menyeluruh untuk memverifikasi setiap rancangan kompensator lead, lag, dan lag–lead sebelum masuk produksi atau implementasi digital.</p>
  <details>
  <summary><h3>A. Verifikasi analitis silang: Bode, Nyquist, dan akar lup tertutup</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kesalahan tanda, akar RHP tersembunyi, atau salah baca grafik melalui tiga sudut pandang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguji konsistensi hasil antara domain frekuensi (Bode/Nyquist) dan bidang-s (akar karakteristik).</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Tiga cek independen: (1) seluruh Re(p_cl) &lt; 0, (2) jumlah keliling Nyquist N = −P sesuai kestabilan, (3) PM &gt; 0°, GM &gt; 0 dB, Ms &lt; 2,0.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>N keliling titik −1+j0; P jumlah kutub lup terbuka di RHP.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung akar 1 + L(s) = 0. 2) Evaluasi PM, GM, dan Ms. 3) Pastikan kedua hasil sepakat 100% tentang kestabilan sistem.</p>
  <h4>Contoh &amp; latihan</h4><p>Sistem yang memiliki pembatalan kutub–nol tidak stabil (RHP) dapat tampak memiliki PM = 55° di diagram Bode namun ternyata gagal pada uji akar lup tertutup karena mode RHP tidak teramati. Latihan: jelaskan mengapa kriteria Bode sederhana gagal bila plant memiliki 1 kutub di +2 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Pembuktian kriteria Nyquist lengkap berada di Buku 72 dan Buku 73.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali ke dasar kestabilan Buku 72–73 sebelum menandatangani desain akhir. Rujukan: Åström &amp; Murray (2020), Bab 10; Dorf &amp; Bishop (2022), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu plot Bode saja untuk sistem berfasa tak-monoton yang memotong garis 0 dB lebih dari satu kali.</p>
  </details>
  <details>
  <summary><h3>B. Verifikasi domain waktu: langkah, ramp, dan gangguan beban</h3></summary>
  <p><strong>Catatan:</strong> Menguji respons lup tertutup terhadap tiga jenis masukan uji standar pada jendela waktu pendek dan panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa overshoot, settling time (termasuk ekor lag), galat ramp, dan waktu pulih gangguan beban.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Masukan uji: langkah r(t)=1(t), ramp r(t)=t·1(t), dan gangguan beban langkah d(t)=1(t) di masukan plant.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>t_end durasi simulasi minimum (≥ 5× konstanta waktu terlama, termasuk 1/pc).</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jalankan simulasi langkah jendela pendek (5×ts) untuk %OS &amp; tr. 2) Jalankan jendela panjang (5/pc) untuk mengecek ekor lag. 3) Jalankan masukan ramp untuk verifikasi e_ss = 1/Kv. 4) Uji penolakan gangguan d(t).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada desain dengan p2 = 0,02 rad/s, simulasi yang hanya dijalankan selama 5 detik akan melewatkan sisa deviasi 1,8% yang baru turun ke 0,5% pada detik ke-60. Simulasi jendela panjang wajib menangkap perilaku tersebut. Latihan: hitung durasi simulasi minimum untuk kompensator dengan p2 = 0,05 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Simulasi dilakukan untuk kondisi linier dan dengan blok saturasi ±u_max; uji HIL perangkat keras ada di Buku 68.</p>
  <h4>Keterkaitan</h4><p>Mencegah kegagalan lapangan akibat mengabaikan ekor lambat yang dibahas di Bab 3D dan Bab 5D. Rujukan: Franklin et al. (2019), Bab 4 &amp; 6; Nise (2019), Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan e_ss ramp sudah memenuhi target hanya dari rumus Kv tanpa memverifikasi tipe sistem pada simulasi.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi usaha kendali u(t) dan margin saturasi</h3></summary>
  <p><strong>Catatan:</strong> Memastikan sinyal keluaran kompensator berada di dalam batas fisik penggerak selama seluruh transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur u_max, laju perubahan maksimum |du/dt|, serta rasio riak derau u_rms.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji rasio u_max / u_batas ≤ 0,85 (cadangan 15%) untuk langkah referensi maksimum operasi normal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>u_batas kapasitas fisik driver/katup/aktuator.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Catat puncak u(t) pada langkah maksimum. 2) Cek nilai |du/dt| maksimum terhadap slew rate aktuator. 3) Uji kembali dengan tambahan derau sensor realistis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika langkah referensi darurat menyebabkan u(0+) mencapai 180% kapasitas driver, desain harus dilengkapi limiter laju referensi (rate limiter) sebelum masuk ke kompensator. Latihan: tentukan batas maksimum amplitudo langkah jika Kc = 25 dan u_batas = 20 V.</p>
  <h4>Batas Cakupan</h4><p>Analisis non-linear lanjutan (limit cycle) berada di luar cakupan buku dasar ini.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti peringatan saturasi dari Bab 10E dan Bab 15D. Rujukan: Åström &amp; Murray (2020), Bab 11–12; Franklin et al. (2019), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap simulasi respons keluaran y(t) yang rapi menjamin sinyal u(t) juga aman dan halus.</p>
  </details>
  <details>
  <summary><h3>D. Katalog 10 kesalahan paling umum dalam desain kompensator</h3></summary>
  <p><strong>Catatan:</strong> Daftar cepat jebakan konseptual dan aritmetika yang paling sering terjadi pada ujian maupun proyek industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendeteksi dan mengoreksi kesalahan tipikal sebelum desain diterbitkan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Antara lain: tertukar lead vs lag</li>
    <li>salah rumus ωm</li>
    <li>lupa θ_aman</li>
    <li>lupa faktor α/β dalam Kv</li>
    <li>lupa lonjakan 1/√α pada lag–lead Bode</li>
    <li>membatalkan kutub RHP</li>
    <li>mengabaikan ekor lag</li>
    <li>mengabaikan u(0+)</li>
    <li>salah hitung sudut kutub bidang-s</li>
    <li>dan salah satuan rad/s vs Hz.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Satuan wajib: ω dalam rad/s (2π·f), bukan Hz.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Cocokkan setiap langkah desain dengan 10 butir daftar periksa. 2) Lakukan verifikasi dimensi satuan pada setiap rumus. 3) Pastikan pembulatan angka tidak merusak PM atau Kv.</p>
  <h4>Contoh &amp; latihan</h4><p>Salah satu kesalahan paling mahal di lapangan adalah membaca frekuensi crossover 10 Hz dari osiloskop lalu langsung memasukkannya sebagai ω = 10 rad/s (meleset faktor 2π = 6,283!). Latihan: konversikan frekuensi sudut z1 = 12,57 rad/s ke Hertz.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada kesalahan desain kompensator kontinu; kesalahan implementasi diskrit (aliasing, warp Tustin) ada di Buku 77.</p>
  <h4>Keterkaitan</h4><p>Merangkum seluruh blok 'Kesalahan umum' dari Bab 1–17 dalam satu rujukan audit. Rujukan: Ogata (2010), Bab 6–7; Nise (2019), Bab 9 &amp; 11.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan hasil hitungan tanpa melakukan konversi akhir dan pemeriksaan dimensi rad/s vs Hz.</p>
  </details>
  <details>
  <summary><h3>E. Uji ketahanan (sensitivity &amp; worst-case corner testing)</h3></summary>
  <p><strong>Catatan:</strong> Memverifikasi bahwa perubahan parameter plant akibat suhu, beban, dan penuaan tidak menjatuhkan sistem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan batas variasi parameter yang masih dapat ditoleransi oleh kompensator final.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Uji variasi penguatan plant ±30% (sekitar −3,1 dB hingga +2,3 dB) dan pergeseran konstanta waktu ±20%.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Worst-case corner kombinasi nilai ekstrem yang paling menurunkan PM atau GM.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Daftar parameter yang tidak pasti. 2) Uji kombinasi ekstrem (+K_max, −τ_min, dst.). 3) Catat PM_terburuk dan GM_terburuk. 4) Bila PM_terburuk &lt; 30°, ulangi desain dengan margin lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penggerak motor industri, hambatan jangkar R dapat naik 30% saat panas (suhu 100 °C) sehingga penguatan motor turun sekitar 23%. Desain yang diuji di sudut terburuk memastikan motor tetap responsif saat beroperasi penuh seharian. Latihan: hitung penurunan GM dalam dB jika penguatan naik 35%.</p>
  <h4>Batas Cakupan</h4><p>Bukan pengganti analisis kestabilan kokoh formal μ-synthesis.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan desain untuk diserahkan kepada tahap digitalisasi (Buku 77) dan uji laboratorium (Buku 68). Rujukan: Åström &amp; Murray (2020), Bab 13; Dorf &amp; Bishop (2022), Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Hanya menaikkan dan menurunkan satu parameter satu per satu tanpa menguji kombinasi terburuk secara bersamaan.</p>
  </details>
  <details>
  <summary><h3>F. Daftar periksa serah terima desain ke tim implementasi</h3></summary>
  <p><strong>Catatan:</strong> Format paket dokumentasi teknis agar kompensator dapat direalisasikan secara analog atau digital tanpa ambigu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun ringkasan serah terima lengkap mencakup Gc(s), rentang sinyal, batas filter, dan metrik penerimaan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Wajib mencantumkan: Gc(s) bentuk terfaktor dan pole–zero, penguatan DC, batas u_max, ωf filter derau, asumsi satuan (rad/s), PM/GM/Kv nominal, serta PM/GM worst-case.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Transfer function handover package.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Verifikasi seluruh parameter terhadap log simulasi terakhir. 2) Lampirkan diagram Bode L(jω), S(jω), T(jω), dan Q(jω). 3) Beri tanda peringatan tentang batas linearitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Paket serah terima mencantumkan catatan eksplisit: 'Gc(s) = 32,4·[(s+0,917)/(s+9,81)]·[(s+0,30)/(s+0,0364)]·[1/(s/60+1)], satuan s dalam rad/s, disarankan laju pencuplikan digital minimum f_s ≥ 20·ωf/(2π) ≈ 191 Hz (pilih ≥ 250–500 Hz)'. Latihan: hitung f_s minimum untuk ωf = 30 rad/s.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan metode diskritisasi (Tustin, ZOH, matched pole–zero) berada di Buku 77.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus verifikasi teknis dan menjembatani ke Buku 77 (kendali diskrit). Rujukan: Franklin et al. (2019), Bab 6 &amp; 8; Golnaraghi &amp; Kuo (2017), Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengirimkan rumus polinomial tanpa menuliskan frekuensi pita tertinggi sehingga tim firmware memilih laju pencuplikan terlalu rendah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Studi Kasus Perbandingan: Lag–Lead vs PID &amp; Jembatan Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengadu kinerja desain lag–lead melawan PID terfilter pada plant yang sama dan menunjukkan jalan menuju kendali diskrit, LQR, serta feedforward.</p>
  <details>
  <summary><h3>A. Setup benchmark: Plant yang sama untuk Lag–Lead dan PID</h3></summary>
  <p><strong>Catatan:</strong> Mengunci kondisi awal, gangguan, dan level derau yang identik agar perbandingan berlangsung adil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyiapkan lingkungan evaluasi terstandar antara Gc_laglead(s) dan C_PID(s) pada plant orde tiga.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Plant uji: G(s) = 10 / [s(s+1)(s+10)], target PM ≥ 50°, GM ≥ 10 dB, ωgc ≈ 3,0 rad/s, derau enkoder di ω ≥ 150 rad/s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Benchmark evaluasi komparatif dua desain.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Kunci spesifikasi transien dan batas derau. 2) Ambil Gc_laglead(s) dari Bab 17. 3) Rancang C_PID(s) terfilter agar memiliki ωgc dan PM serupa. 4) Bandingkan pada uji langkah, ramp, gangguan beban, dan derau.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membuat perbandingan adil, C_PID tidak boleh dibiarkan tanpa filter derivatif; koefisien filter N dipilih agar penguatan frekuensi tinggi mendekati batas desain lag–lead. Latihan: tentukan nilai N pada PID terfilter yang setara dengan 1/α = 10,7 pada Bab 17.</p>
  <h4>Batas Cakupan</h4><p>Tidak menyertakan kontroler tak-linear maupun penyetelan otomatis adaptif.</p>
  <h4>Keterkaitan</h4><p>Menggabungkan temuan Bab 14 (perbandingan teoritis) dan Bab 17 (desain lengan robot). Rujukan: Åström &amp; Murray (2020), Bab 11; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan lag–lead ber-filter derau melawan PID ideal tanpa filter sehingga hasil perbandingan menjadi bias.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan respons langkah, galat ramp, dan gangguan beban</h3></summary>
  <p><strong>Catatan:</strong> Menilai perbedaan nyata antara kutub lag terbatas (β berhingga) dan kutub integral murni (PI/PID).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur keunggulan dan kelemahan masing-masing pengendali pada pelacakan dan penolakan gangguan.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Pada gangguan beban konstan di plant tipe 1, PID memberi e_ss = 0 sedangkan lag–lead menyisakan galat sangat kecil 1/Kv.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>IAE integral galat absolut; u_max puncak usaha kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Bandingkan %OS dan ts langkah. 2) Bandingkan galat tunak ramp dan gangguan torsi konstan. 3) Bandingkan amplitudo ekor lambat dan waktu pulih gangguan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lengan robot Bab 17, saat torsi gravitasi konstan tiba-tiba muncul, PID menghapus deviasi sudut hingga tepat 0° dalam beberapa detik, sedangkan lag–lead meninggalkan sisa deviasi berbanding terbalik terhadap Kv = 25 s⁻¹. Namun, pada langkah besar yang menyentuh batas tegangan 24 V, lag–lead tidak mengalami windup integral. Latihan: hitung galat posisi tunak lag–lead bila gangguan torsi konstan setara 0,25 V.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi mengasumsikan tidak ada modul anti-windup tambahan pada PID; jika anti-windup dipasang, kelemahan saturasi PID dapat diredam.</p>
  <h4>Keterkaitan</h4><p>Memperjelas batas rekomendasi industri di Bab 14D. Rujukan: Åström &amp; Murray (2020), Bab 11; Dorf &amp; Bishop (2022), Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan PID selalu lebih unggul di semua situasi tanpa memperhitungkan perilaku windup saat aktuator jenuh.</p>
  </details>
  <details>
  <summary><h3>C. Perbandingan sensitivitas derau dan ketahanan variasi plant</h3></summary>
  <p><strong>Catatan:</strong> Mengukur puncak sensitivitas Ms dan riak usaha kendali σ_u kedua pengendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai arsitektur mana yang lebih kokoh terhadap perubahan beban inersia dan derau sensor.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Evaluasi Ms = max|S(jω)|, Mt = max|T(jω)|, dan magnitudo |Q(jω)| = |Gc(jω)S(jω)| pada frekuensi derau ω ≥ 150 rad/s.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Mt puncak resonansi tertutup; σ_u RMS riak kendali.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Hitung Ms dan Mt kedua desain. 2) Bandingkan |Q(j150)| keduanya. 3) Geser penguatan plant +30% dan amati penurunan PM.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kedua pengendali dirancang pada ωgc = 3,0 rad/s dengan roll-off sepadan, Ms keduanya sangat berdekatan (sekitar 1,5–1,6) dan ketahanan terhadap variasi penguatan +30% hampir identik. Artinya kinerja derau dan kokoh ditentukan oleh bentuk kurva lup, bukan oleh label nama 'PID' atau 'Lag–Lead'. Latihan: buktikan secara aljabar mengapa kurva Q(jω) sama pada frekuensi tinggi bila filter N sama dengan 1/α−1.</p>
  <h4>Batas Cakupan</h4><p>Analisis bersifat SISO linear; sistem dengan kopling lintas-sumbu di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menegaskan wawasan loop shaping Bab 6E dan noise amplification Bab 15A. Rujukan: Åström &amp; Murray (2020), Bab 12–13; Franklin et al. (2019), Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai mitos bahwa lag–lead selalu lebih kebal derau daripada PID terfilter dengan batas kutub identik.</p>
  </details>
  <details>
  <summary><h3>D. Panduan transisi ke kendali diskrit, LQR, dan feedforward</h3></summary>
  <p><strong>Catatan:</strong> Peta jalan belajar pembaca menuju buku-buku lanjutan di rumpun Teori Sistem Kendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kapan masalah nyata telah melampaui batas kompensasi klasik SISO kontinu.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Buku 77: implementasi diskrit/z-transform (aliasing, Tustin). Buku 78: ruang keadaan &amp; LQR/optimal (MIMO, bobot Q/R eksplisit). Buku 79: feedforward dua derajat kebebasan (pelacakan tanpa menaikkan bandwidth lup).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>2-DOF dua derajat kebebasan; LQR linear quadratic regulator.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Jika kompensator akan dijalankan di mikrokontroler dengan f_s terbatas → lanjut ke Buku 77. 2) Jika plant MIMO/banyak variabel → lanjut ke Buku 78. 3) Jika butuh pelacakan lintasan sangat cepat tanpa mengganggu PM → lanjut ke Buku 79.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan feedforward sederhana berupa invers model plant di luar lup umpan balik (Buku 79) memungkinkan sistem lag–lead mengikuti lintasan percepatan tinggi dengan galat nyaris nol tanpa perlu menaikkan Kv atau memicu derau sensor! Latihan: identifikasi buku lanjutan yang tepat untuk masalah kendali suspensi aktif 4-roda (MIMO).</p>
  <h4>Batas Cakupan</h4><p>Hanya memetakan transisi antar-buku; uraian teknis masing-masing topik berada sepenuhnya di Buku 77, 78, dan 79.</p>
  <h4>Keterkaitan</h4><p>Menjaga batas cakupan buku ini tetap bersih sesuai daftar induk rumpun Teori Sistem Kendali. Rujukan: Franklin et al. (2019), Bab 7–8; Åström &amp; Murray (2020), Bab 7 &amp; 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah MIMO berinteraksi kuat menggunakan empat kompensator lag–lead SISO terpisah tanpa dekopling.</p>
  </details>
  <details>
  <summary><h3>E. Rangkuman prinsip abadi kompensasi klasik</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan lima prinsip desain yang tetap relevan di era kendali digital dan optimal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Meresapi esensi fisik di balik aljabar kutub–nol dan diagram Bode.</p>
  <h4>Poin bahasan</h4>
  <ul>
    <li>Lima prinsip: (1) pahami batas plant dulu (baseline K), (2) pisahkan pita kerja galat rendah dan stabilitas crossover, (3) selalu periksa derau &amp; u(0+), (4) verifikasi di domain waktu &amp; frekuensi, (5) pilih struktur paling sederhana yang lulus.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Checklist filosofi desain rekayasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>1) Gunakan kelima prinsip ini sebagai peninjauan cepat pada setiap proyek kendali baru. 2) Dokumentasikan setiap kompromi secara transparan. 3) Uji terhadap sudut ekstrem sebelum rilis.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang insinyur kendali yang menguasai prinsip lead–lag akan langsung memahami alasan kerja kompensator digital, filter derivatif PID, hingga loop shaping modern karena seluruhnya tunduk pada hukum fasa–magnitudo fisik yang sama. Latihan: tuliskan satu paragraf refleksi yang menghubungkan efek waterbed Bode dengan kompromi kecepatan–derau.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperkenalkan metode atau rumus baru; berfungsi sebagai penutup konseptual buku.</p>
  <h4>Keterkaitan</h4><p>Mengikat seluruh rangkaian Bab 1 hingga Bab 19 menjadi satu kesatuan utuh. Rujukan: Åström &amp; Murray (2020), Bab 1 &amp; 14; Ogata (2010), Bab 6–7.</p>
  <h4>Kesalahan umum</h4><p>Menghafal langkah-langkah rumus Bode/root locus secara mekanis tanpa memahami intuisi fisik trade-off yang dikendalikannya.</p>
  </details>
</details>


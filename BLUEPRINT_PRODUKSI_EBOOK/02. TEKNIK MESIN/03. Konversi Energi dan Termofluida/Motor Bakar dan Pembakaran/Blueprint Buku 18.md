<h1>Mesin Tetap Sehat: Pendingin, Pelumas, dan Temperatur</h1>

<h2>Daftar Bab Buku 18</h2>

<p><strong>Batas Cakupan:</strong> Sistem pendingin mesin: cair (water jacket, thermostat, pompa air, radiator, kipas) dan udara (sirip, kipas); penukar panas radiator dan overheating diagnosis; sistem pelumasan: tujuan, sirkuit, pompa oli, filter, kualitas oli (SAE J300 revisi Mei 2024, API SP/SQ/CK-4) dan interval ganti; kontrol temperatur (termostat, fan control); diagnosis kebocoran pendingin dan head gasket sekilas; pengaruh temperatur pada kinerja dan emisi. TIDAK membahas fluida pelumas kimia mendalam (milik rumpun Tribologi dan Pelumasan di Konstruksi dan Perancangan Mekanikal), tidak membahas desain heat exchanger detail (milik rumpun Perpindahan Kalor dan Massa), dan tidak membahas bahan bakar (milik Buku 14 (Konversi Energi dan Termofluida)).</p>

<p><strong>Rujukan Primer &amp; Standar Utama:</strong> Heywood, J. B. (2018), <em>Internal Combustion Engine Fundamentals</em> (ed. ke-2), McGraw-Hill Education, ISBN 978-1-260-11610-6; Pulkrabek, W. W. (2014), <em>Engineering Fundamentals of the Internal Combustion Engine</em> (ed. ke-2), Pearson Education, ISBN 978-1-292-02729-6; Ferguson, C. R., &amp; Kirkpatrick, A. T. (2015), <em>Internal Combustion Engines: Applied Thermosciences</em> (ed. ke-3), John Wiley &amp; Sons, ISBN 978-1-118-53331-4; SAE International (2024), <em>SAE J300_202405: Engine Oil Viscosity Classification</em> (8 Mei 2024); American Petroleum Institute (2025), <em>API Motor Oil Guide — API SP (2020), API SQ (Maret 2025), &amp; API CK-4</em>.</p>

<details>
<summary><h2>Bab 1: Peta Termodinamika Pendinginan dan Pelumasan Mesin</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan beban panas yang harus dibuang dari dinding ruang bakar serta fungsi ganda pelumas sebagai peredam gesek sekaligus pembawa panas.</p>

  <details>
  <summary><h3>A. Mengapa mesin pembakaran dalam mutlak membutuhkan pendinginan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan suhu puncak pembakaran (>2.000 °C) dengan batas ketahanan material dan lapisan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin tidak dapat beroperasi adiabatik penuh tanpa kerusakan komponen.</p>
  <h4>Poin bahasan</h4><p>Suhu gas puncak $2{.}000$–$2{.}500\,{}^\circ\text{C}$; batas suhu aluminium kepala silinder ($\sim 200$–$250\,{}^\circ\text{C}$), dinding silinder ($\sim 160$–$200\,{}^\circ\text{C}$), dan oksidasi oli; risiko <em>seizure</em>, <em>knock</em>, dan deformasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban kalor pendingin tipikal $\dot{Q}_w \approx 20\%$–$30\%$ dari panas masuk $\dot{m}_f Q_{LHV}$ (Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi area terpanas (jembatan antar-katup buang, mahkota piston, dinding atas silinder) -> petakan jalur pembuangan panas ke cairan pendingin atau udara.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin $100\,\text{kW}$ dengan $\eta_{f,b} = 32\%$ ($\dot{Q}_{\text{in}} = 312{,}5\,\text{kW}$) dan fraksi pendingin $25\%$ melepaskan $\dot{Q}_w = 78{,}1\,\text{kW}$ ke sistem pendingin. Latihan: hitung $\dot{Q}_w$ jika efisiensi naik menjadi $40\%$ pada daya sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sirip <em>heat exchanger</em> rinci (milik Perpindahan Kalor dan Massa). Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan neraca energi dari Buku 17 Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua panas pembakaran harus dibuang habis agar mesin sedingin mungkin.</p>
  </details>

  <details>
  <summary><h3>B. Konsekuensi mesin terlalu dingin (overcooling) vs terlalu panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jendela temperatur kerja optimal bagi efisiensi termal, keausan, dan emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan termostat dirancang menahan suhu pendingin di kisaran $85$–$100\,{}^\circ\text{C}$.</p>
  <h4>Poin bahasan</h4><p><em>Overcooling</em>: viskositas oli tinggi (gesek naik), kondensasi bahan bakar/uap air di dinding dingin, keausan korosif & <em>sludge</em>; <em>overheating</em>: <em>knock</em>, <em>vapor lock</em>, penurunan $\eta_v$, dan kegagalan <em>head gasket</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu kerja cairan pendingin tipikal modern: $85$–$105\,{}^\circ\text{C}$ (bertekanan $0{,}9$–$1{,}5\,\text{bar}$ gauge agar tidak mendidih).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan suhu kerja aktual terhadap pita spesifikasi pabrik -> identifikasi gejala operasional di bawah $75\,{}^\circ\text{C}$ atau di atas $108\,{}^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Melepas termostat pada iklim tropis membuat suhu jelajah turun ke $65\,{}^\circ\text{C}$: FMEP meningkat karena oli kental dan konsumsi bahan bakar naik beberapa persen (ilustrasi konseptual $+5\%$–$10\%$). Latihan: sebutkan dua bahaya jika suhu pendingin naik terus ke $120\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pemanas kabin HVAC penuh. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis termostat pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melepas termostat secara permanen dengan asumsi mesin akan bekerja lebih awet jika semakin dingin.</p>
  </details>

  <details>
  <summary><h3>C. Distribusi fluks panas di ruang bakar dan dinding silinder</h3></summary>
  <p><strong>Catatan:</strong> Memetakan area dengan kerapatan fluks panas tertinggi untuk memahami titik kritis pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan alasan desain <em>water jacket</em> lebih rapat di kepala silinder daripada di bagian bawah blok.</p>
  <h4>Poin bahasan</h4><p>Fluks panas lokal di puncak langkah (dekat TMA) bisa $> 1\,\text{MW/m}^2$ sedangkan di TMB jauh lebih kecil; peran katup buang dan mahkota piston sebagai komponen terpanas.</p>
  <h4>Definisi &amp; notasi</h4><p>Konduksi dinding: $q'' = k \frac{T_{\text{dalam}} - T_{\text{luar}}}{\delta_w}$. Untuk dinding aluminium ($k \approx 160\,\text{W/(m}\cdot\text{K)}$) tebal $8\,\text{mm}$ dengan $q'' = 0{,}6\,\text{MW/m}^2$, beda suhu dinding $\Delta T = (6\times 10^5)(0{,}008)/160 = 30\,{}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan fluks lokal -> hitung $\Delta T$ konduksi dinding -> pastikan sisi luar dinding berada aman di bawah batas <em>film boiling</em> pendingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk material besi cor ($k \approx 50\,\text{W/(m}\cdot\text{K)}$) pada ketebalan dan fluks yang sama ($8\,\text{mm}, 0{,}6\,\text{MW/m}^2$), beda suhu dinding melonjak menjadi $(6\times 10^5)(0{,}008)/50 = 96\,{}^\circ\text{C}$! Latihan: jelaskan mengapa kepala silinder aluminium mengurangi kecenderungan <em>knock</em> dibanding besi cor.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis CFD <em>conjugate heat transfer</em>. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Dasar bagi desain <em>water jacket</em> (Bab 2) dan <em>cooling fins</em> (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Merancang aliran pendingin seragam tanpa memprioritaskan area jembatan katup buang.</p>
  </details>

  <details>
  <summary><h3>D. Peran ganda sistem pelumasan: friksi, panas, dan kebersihan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan lima fungsi utama oli pelumas di dalam motor bakar torak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan sirkuit oli dengan keandalan bantalan dan pendinginan mahkota piston.</p>
  <h4>Poin bahasan</h4><p>Lima fungsi: (1) mengurangi gesekan & keausan; (2) mendinginkan piston/bantalan (<em>oil jet</em>); (3) merapatkan celah ring-silinder; (4) membersihkan jelaga/logam ke filter; (5) mencegah korosi.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai perkiraan beban termal, oli pelumas biasanya membawa sekitar $5\%$–$10\%$ panas masuk (atau sekitar $15$–$25\%$ dari total panas pendinginan gabungan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan komponen yang tak terjangkau air pendingin (poros engkol, bantalan, sisi bawah piston) -> pastikan pasokan oli bertekanan menjangkaunya.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin $100\,\text{kW}$ melepas $\dot{Q}_{\text{oil}} = 10\,\text{kW}$ ke oli. Dengan $c_p \approx 2{,}1\,\text{kJ/(kg}\cdot\text{K)}$ dan $\Delta T = 15\,{}^\circ\text{C}$, laju massa oli minimum untuk membuang panas itu adalah $10/(2{,}1 \times 15) = 0{,}317\,\text{kg/s}$. Latihan: hitung laju alir dalam $\text{L/min}$ jika $\rho_{\text{oil}} = 850\,\text{kg/m}^3$.</p>
  <h4>Batas Cakupan</h4><p>Kimia aditif pelumas mendalam dibahas di rumpun Tribologi dan Pelumasan. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Pengantar langsung bagi Bab 7–11 (sistem pelumasan).</p>
  <h4>Kesalahan umum</h4><p>Menganggap radiator air saja cukup mendinginkan mahkota piston tanpa bantuan semprotan oli.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan sistem pendingin, pelumas, dan batas cakupan seri</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan topik Buku 18 dari kimia pelumas, desain radiator lanjut, dan bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui batas materi yang dibahas di buku ini dan buku rujukan lanjutannya.</p>
  <h4>Poin bahasan</h4><p>Cakupan Buku 18: arsitektur sistem pendingin cair/udara, radiator & <em>overheating</em>, sirkuit & standar oli (SAE J300, API SP/SQ/CK-4), kontrol temperatur, dan efek pada kinerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan silang: desain <em>heat exchanger</em> detail $\to$ Perpindahan Kalor dan Massa; kimia fluida pelumas $\to$ Tribologi dan Pelumasan; bahan bakar $\to$ Buku 14.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan pertanyaan sifat kimia base-oil/aditif ke Tribologi dan perhitungan $\varepsilon$-NTU penuh ke Perpindahan Kalor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pertanyaan 'bagaimana mendiagnosis kebocoran <em>head gasket</em> dari gejala gelembung di radiator?' masuk Buku 18. Pertanyaan 'bagaimana mekanisme reaksi oksidasi ester sintetik?' masuk Tribologi. Latihan: klasifikasikan tiga topik terkait pendingin/oli ke buku yang tepat.</p>
  <h4>Batas Cakupan</h4><p>Mengikuti deskripsi resmi Batas Cakupan Buku 18. Rujukan: Heywood (2018); SAE J300 (2024).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke Bab 2 (pendinginan cair).</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan diagnosis operasional pendingin mesin dengan teori sintesis kimia oli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Sistem Pendingin Cair: Water Jacket, Pompa Air, dan Sirkulasi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah komponen internal sirkuit pendingin cair tertutup mulai dari <em>water jacket</em> blok/kepala silinder hingga pompa sentrifugal dan tekanan tutup radiator.</p>

  <details>
  <summary><h3>A. Arsitektur sirkuit pendingin cair tertutup dan arah aliran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan jalur sirkulasi cairan pendingin melalui <em>bypass</em>, termostat, dan radiator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menelusuri aliran cairan saat mesin dingin (termostat tertutup) versus panas (termostat terbuka).</p>
  <h4>Poin bahasan</h4><p>Sirkuit primer (<em>bypass</em> internal saat pemanasan cepat) vs sirkuit sekunder (melalui radiator saat suhu tercapai); desain <em>reverse-flow</em> vs aliran konvensional (bawah ke atas).</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan laju panas pada aliran tunak: $\dot{Q}_w = \dot{m}_c c_{p,c} (T_{c,\text{out}} - T_{c,\text{in}})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti alur dari pompa -> blok silinder -> kepala silinder -> rumah termostat -> cabang <em>bypass</em> (dingin) atau radiator (panas) -> kembali ke isap pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Cairan <em>coolant</em> 50/50 etilen glikol–air ($c_p = 3{,}55\,\text{kJ/(kg}\cdot\text{K)}$, $\rho = 1{.}050\,\text{kg/m}^3$) mengalir pada $\dot{V} = 1{,}5\,\text{L/s}$ ($\dot{m}_c = 1{,}575\,\text{kg/s}$) dengan $\Delta T = 9\,{}^\circ\text{C}$. Kapasitas buang panasnya: $\dot{Q}_w = 1{,}575 \times 3{,}55 \times 9 = 50{,}3\,\text{kW}$. Latihan: hitung $\Delta T$ baru jika debit pompa turun $30\%$ akibat impeler aus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan jalur <em>cooling gallery</em> memakai simulasi 3D. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1A ke komponen pompa (2B) dan termostat (Bab 6).</p>
  <h4>Kesalahan umum</h4><p>Mengira saat termostat menutup penuh, tidak ada cairan yang bersirkulasi di dalam blok silinder.</p>
  </details>

  <details>
  <summary><h3>B. Pompa air sentrifugal dan ketergantungan debit terhadap RPM</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kinerja pompa air mekanik (sabuk) dibandingkan pompa listrik (EWP).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan pompa mekanik harus dirancang cukup besar di <em>idle</em> tetapi berisiko kavitasi di RPM puncak.</p>
  <h4>Poin bahasan</h4><p>Hukum afinitas debit $Q \propto N$ dan head $H \propto N^2$; risiko kavitasi sisi isap pada RPM tinggi; keunggulan pompa elektrik (kontrol independen dari RPM, pemanasan cepat, kurangi beban parasitik).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya poros pompa air: $\dot{W}_p = \frac{\rho g H Q}{\eta_p} \propto N^3$ (untuk pompa mekanik berpenggerak puli engkol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kebutuhan debit pada kondisi terberat (tanjakan lambat / <em>hot idle</em>) -> cek risiko kavitasi dan daya parasitik di <em>redline</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pompa air mekanik menyerap daya $0{,}20\,\text{kW}$ pada $2{.}000\,\text{rpm}$, maka pada $6{.}000\,\text{rpm}$ ($3\times$) kebutuhannya melonjak menjadi $0{,}20 \times 3^3 = 5{,}4\,\text{kW}$ jika tidak dibatasi oleh termostat/katup! Latihan: sebutkan dua keuntungan utama pompa air elektrik (EWP) pada mesin hibrida.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain sudu impeler pompa sentrifugal rinci. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali hukum afinitas pompa dengan beban parasitik Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi <em>hot idle</em> setelah berkendara kencang (<em>heat soak</em>) saat memvalidasi kapasitas pompa.</p>
  </details>

  <details>
  <summary><h3>C. Geometri water jacket dan pencegahan kantong udara / hotspot</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kecepatan aliran lokal dan <em>venting</em> udara di dalam kepala silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali penyebab <em>hotspot</em> akibat terjebaknya udara atau aliran mati (<em>dead zone</em>).</p>
  <h4>Poin bahasan</h4><p>Area sempit berkecepatan tinggi di dekat dudukan katup buang; lubang <em>bleed</em> pada titik tertinggi; bahaya pendidihan lokal (<em>nucleate boiling</em> terkendali vs <em>film boiling</em> berbahaya).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien konveksi paksa turbulen naik kira-kira sebagai $h \propto V^{0{,}8}$ (korelasi Dittus-Boelter konseptual).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh bagian atas kepala silinder memiliki jalur buang udara ke tangki ekspansi -> jaga kecepatan lokal di atas ambang stagnasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kecepatan lokal <em>coolant</em> di dekat busi turun menjadi separuh akibat endapan kerak, koefisien konveksi $h$ turun menjadi $(0{,}5)^{0{,}8} = 0{,}574$ ($-42{,}6\%$!), memicu kenaikan suhu logam drastis. Latihan: jelaskan efek <em>bleding</em> udara yang tidak tuntas pasca-penggantian cairan pendingin.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan detail <em>nozzle jet</em> balap tidak dibahas. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1C (fluks panas lokal).</p>
  <h4>Kesalahan umum</h4><p>Mengisi radiator penuh lalu langsung menutup tanpa membiarkan gelembung udara keluar dari kepala silinder.</p>
  </details>

  <details>
  <summary><h3>D. Tekanan sistem, tutup radiator (pressure cap), dan kenaikan titik didih</h3></summary>
  <p><strong>Catatan:</strong> Menghitung peningkatan titik didih cairan pendingin akibat penekanan ruang sirkuit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan kebocoran kecil pada tutup radiator dapat memicu <em>overheating</em> mendadak meski debit pompa normal.</p>
  <h4>Poin bahasan</h4><p>Kenaikan titik didih air sekitar $+3\,{}^\circ\text{C}$ per $0{,}1\,\text{bar}$ tambahan tekanan (rentang $1$–$2\,\text{bar}$ abs); katup pelepas tekan dan katup vakum pada tutup radiator; tangki ekspansi (<em>expansion tank</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $1{,}0\,\text{atm}$ ($101\,\text{kPa}$), titik didih air $= 100\,{}^\circ\text{C}$. Pada $200\,\text{kPa}$ abs ($\approx 1{,}0\,\text{bar}$ gauge / $15\,\text{psi}$), titik didih air murni naik ke $\approx 120{,}2\,{}^\circ\text{C}$ (ditambah efek glikol 50/50 menjadi $\approx 127$–$129\,{}^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa spesifikasi tekanan tutup radiator (mis. $0{,}9$ / $1{,}1$ / $1{,}3\,\text{bar}$) -> uji pegas tutup dengan <em>pressure tester</em> -> jangan pernah membuka tutup saat mesin panas!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pegas tutup radiator lemah dan bocor di $0{,}2\,\text{bar}$ gauge (alih-alih $1{,}1\,\text{bar}$ gauge), titik didih air turun dari $\approx 122\,{}^\circ\text{C}$ ke $\approx 105\,{}^\circ\text{C}$, sehingga <em>coolant</em> langsung mendidih di tanjakan! Latihan: jelaskan bahaya keselamatan membuka tutup radiator bertekanan ketika suhu mesin $105\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Peringatan keselamatan kerja: selalu tunggu sistem dingin sebelum membuka tutup radiator. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke diagnosis <em>overheating</em> pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengganti tutup radiator dengan tekanan jauh di atas spesifikasi pabrik tanpa memeriksa kekuatan selang dan tangki plastik.</p>
  </details>

  <details>
  <summary><h3>E. Sifat fluida pendingin: air, etilen glikol, dan proteksi korosi</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan kapasitas panas, titik beku, titik didih, dan sifat anti-korosi campuran air–glikol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan campuran 50/50 glikol lebih disukai daripada 100% glikol murni atau air keran.</p>
  <h4>Poin bahasan</h4><p>Air murni ($c_p = 4{,}18\,\text{kJ/(kg}\cdot\text{K)}$) memiliki transfer panas terbaik namun korosif & membeku $0\,{}^\circ\text{C}$; glikol 100% memiliki $c_p$ lebih rendah ($\sim 2{,}4$–$2{,}6$) & viskositas tinggi; campuran 50/50 menyeimbangkan titik didih, anti-beku ($-37\,{}^\circ\text{C}$), dan inhibitor korosi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio campuran optimal umum: $40/60$ hingga $50/50$ glikol/air deionisasi ($c_p \approx 3{,}4$–$3{,}6\,\text{kJ/(kg}\cdot\text{K)}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan selalu air deionisasi/suling (bebas mineral kapur) saat mengencerkan konsentrat glikol -> ikuti jenis inhibitor pabrikan (IAT/OAT/HOAT) -> ganti sesuai jadwal.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti air murni dengan 100% glikol murni menurunkan kapasitas angkut panas sebesar $(4{,}18 - 2{,}5)/4{,}18 = 40\%$ per kg cairan sehingga mesin justru lebih mudah panas! Latihan: hitung perbandingan $\Delta T$ cairan antara air murni dan campuran 50/50 ($c_p = 3{,}55$) pada laju panas $\dot{Q}_w = 50\,\text{kW}$ dan $\dot{m} = 1{,}5\,\text{kg/s}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi kimia paten inhibitor korosi. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan perawatan dan penyumbatan radiator pada Bab 3 dan 5.</p>
  <h4>Kesalahan umum</h4><p>Mengisi radiator terus-menerus dengan air sumur keras sehingga kerak kalsium menyumbat pipa kapiler radiator.</p>
  </details>

  <details>
  <summary><h3>F. Contoh hitungan terpadu kapasitas sirkuit pendingin cair</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan target beban panas, $\Delta T$, dan debit pompa dalam satu studi ukuran cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menaksir kebutuhan laju alir pompa pendingin dan kapasitas dasar radiator.</p>
  <h4>Poin bahasan</h4><p>Input: $\text{BP}_{\max}$, $\eta_{f,b}$, fraksi $\dot{Q}_w/\dot{Q}_{\text{in}}$, jenis <em>coolant</em>, dan batas $\Delta T$ radiator ($8$–$10\,{}^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>$\dot{m}_c = \frac{\dot{Q}_w}{c_{p,c}\,\Delta T_c}$, lalu $\dot{V}_c = \dot{m}_c / \rho_c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\dot{Q}_w$ dari daya mesin -> tentukan $c_{p,c}$ dan $\rho_c$ -> hitung debit $\text{L/min}$ pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin $90\,\text{kW}$, $\eta_{f,b} = 0{,}30$ ($\dot{Q}_{\text{in}} = 300\,\text{kW}$), fraksi pendingin $24\%$ ($\dot{Q}_w = 72\,\text{kW}$), glikol 50/50 ($c_p = 3{,}55, \rho = 1{.}050\,\text{kg/m}^3$), $\Delta T_c = 10\,{}^\circ\text{C}$: $\dot{m}_c = 72/(3{,}55 \times 10) = 2{,}03\,\text{kg/s}$, atau $\dot{V}_c = 1{,}93\,\text{L/s} = 115{,}9\,\text{L/min}$. Latihan: hitung ulang jika $\Delta T_c$ dibatasi menjadi $7\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan kontribusi perpindahan panas langsung dari permukaan luar blok. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan menuju penukar panas radiator (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan densitas air $1{.}000$ dan $c_p = 4{,}18$ untuk perhitungan presisi campuran glikol.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Radiator, Kipas Pendingin, dan Prinsip Penukar Panas</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas pembuangan panas dari cairan pendingin ke udara luar melalui radiator, interaksi dengan kipas mekanik/elektrik, serta batas transfer panas tanpa duplikasi teori <em>heat exchanger</em> penuh.</p>

  <details>
  <summary><h3>A. Konstruksi radiator dan mekanisme aliran udara-cairan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konfigurasi <em>cross-flow</em> dan <em>down-flow</em> serta peran pipa tipis dan sirip (<em>fin</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan hambatan termal terbesar radiator berada pada sisi udara.</p>
  <h4>Poin bahasan</h4><p>Pipa pipih aluminium/tembaga + <em>louvered fins</em>; sisi cairan berkoefisien konveksi tinggi ($h_c \sim 2{.}000$–$10{.}000\,\text{W/(m}^2\text{K)}$) vs sisi udara rendah ($h_a \sim 50$–$150\,\text{W/(m}^2\text{K)}$); perlunya luas permukaan sirip udara jauh lebih besar.</p>
  <h4>Definisi &amp; notasi</h4><p>Tahanan termal total seri: $\frac{1}{UA} = \frac{1}{h_c A_c} + R_{\text{dinding}} + \frac{1}{\eta_o h_a A_a}$. Karena $h_a \ll h_c$, suku sisi udara mendominasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebersihan kisi sirip radiator -> bandingkan kerapatan <em>fin pitch</em> (FPI) terhadap risiko tersumbat debu/lumpur -> pastikan <em>shroud</em> kipas rapat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada radiator aluminium tipis ($\eta_o h_a A_a = 1{,}5\,\text{kW/K}$ dan $h_c A_c = 15\,\text{kW/K}$, dinding diabaikan): $1/UA = 1/15 + 1/1{,}5 = 0{,}733\,\text{K/kW}$, sehingga $UA = 1{,}36\,\text{kW/K}$ (sisi udara memakan $91\%$ total tahanan!). Latihan: hitung kenaikan $UA$ jika $h_a$ naik $50\%$ akibat kipas lebih kuat.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus efektivitas $\varepsilon$-NTU penuh (milik Perpindahan Kalor dan Massa). Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan debit $\dot{m}_c$ dari Bab 2F.</p>
  <h4>Kesalahan umum</h4><p>Memasang radiator sangat tebal tanpa memperhitungkan penurunan laju aliran udara akibat tahanan tekan (<em>airside pressure drop</em>).</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan laju udara pendingin melalui radiator</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan panas buang $\dot{Q}_w$ dengan debit udara dan kenaikan suhu udara melewati inti radiator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menaksir kebutuhan aliran udara ($\text{m}^3/\text{s}$ atau CFM) radiator.</p>
  <h4>Poin bahasan</h4><p>Persamaan energi sisi udara $\dot{Q}_w = \dot{m}_a c_{p,a} (T_{a,\text{out}} - T_{a,\text{in}})$; dampak hari sangat panas ($T_{a,\text{in}} = 40\,{}^\circ\text{C}$) terhadap berkurangnya $\Delta T$ efektif.</p>
  <h4>Definisi &amp; notasi</h4><p>Udara standar: $c_{p,a} \approx 1{,}005\,\text{kJ/(kg}\cdot\text{K)}$, $\rho_a \approx 1{,}15$–$1{,}20\,\text{kg/m}^3$. Kenaikan suhu udara lewat radiator tipikal $20$–$35\,{}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\dot{Q}_w$ -> tentukan batas $\Delta T_a$ (biasanya dibatasi agar $T_{a,\text{out}} < 75\,{}^\circ\text{C}$) -> hitung $\dot{m}_a$ dan debit volumetrik $\dot{V}_a$.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk membuang $\dot{Q}_w = 72\,\text{kW}$ dengan $\Delta T_a = 30\,{}^\circ\text{C}$ ($c_{p,a} = 1{,}005$): $\dot{m}_a = 72/(1{,}005 \times 30) = 2{,}39\,\text{kg/s}$. Pada $\rho_a = 1{,}15\,\text{kg/m}^3$, debit udara $\dot{V}_a = 2{,}08\,\text{m}^3/\text{s}$! Latihan: hitung kenaikan $\dot{V}_a$ yang diperlukan jika $\Delta T_a$ turun menjadi $20\,{}^\circ\text{C}$ pada hari panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan aerodinamika saluran bumper depan penuh. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kipas pendingin pada Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu udara luar $25\,{}^\circ\text{C}$ sebagai basis desain padahal kendaraan beroperasi di kemacetan panas $40\,{}^\circ\text{C}$ dengan <em>reflected heat</em> aspal.</p>
  </details>

  <details>
  <summary><h3>C. Kipas pendingin: mekanik, viscous clutch, dan elektrik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan efisiensi, kebisingan, dan kontrol debit udara tiga arsitektur kipas pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan kipas elektrik + <em>shroud</em> menggantikan kipas tetap pada mesin modern.</p>
  <h4>Poin bahasan</h4><p>Kipas mekanik tetap (boros daya $\propto N^3$ di kecepatan tinggi saat <em>ram air</em> sudah cukup); <em>viscous fan clutch</em> (termostat bimetalik); kipas elektrik PWM (independen RPM, mati saat kendaraan melaju cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya serap kipas mengikuti hukum kubik: $\dot{W}_{\text{fan}} \propto N_{\text{fan}}^3$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio kebutuhan kipas pada <em>idle</em> macet (wajib tinggi) vs jalan tol ($V > 60\,\text{km/h}$, <em>ram air</em> sudah memadai) -> pilih arsitektur kontrol.</p>
  <h4>Contoh &amp; latihan</h4><p>Kipas elektrik hanya menyala saat dibutuhkan di kemacetan, menghemat beban parasitik beberapa kW di jalan bebas hambatan. Pada kipas tetap, jika daya di $2{.}000\,\text{rpm}$ adalah $0{,}25\,\text{kW}$, di $5{.}000\,\text{rpm}$ daya melonjak $(2{,}5)^3 \times 0{,}25 = 3{,}91\,\text{kW}$! Latihan: jelaskan gejala kerusakan <em>viscous clutch</em> yang terus terkunci vs selalu selip.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan kontur bilah aksial CFD. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke kontrol <em>fan switch</em> pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Melepas <em>fan shroud</em> (rumah kipas) sehingga kipas menghisap udara panas berputar kembali dari ruang mesin alih-alih menarik melewati inti radiator.</p>
  </details>

  <details>
  <summary><h3>D. Susunan paket pendingin (condenser AC, intercooler, oil cooler)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak menumpuk penukar panas secara seri di depan radiator utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan menyalakan AC saat macet memperberat beban kerja radiator mesin.</p>
  <h4>Poin bahasan</h4><p>Udara yang melewati <em>condenser</em> AC memanas ($+10$–$20\,{}^\circ\text{C}$) dan kehilangan tekanan sebelum tiba di radiator; <em>pre-heating</em> menurunkan selisih suhu efektif LMTD radiator.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $T_{a,\text{in}}$ naik dari $35\,{}^\circ\text{C}$ menjadi $50\,{}^\circ\text{C}$ pada suhu <em>coolant</em> $95\,{}^\circ\text{C}$, beda suhu awal anjlok dari $60\,{}^\circ\text{C}$ menjadi $45\,{}^\circ\text{C}$ (penurunan potensi transfer panas sekitar $25\%$!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa ruang sela antar-lapis penukar panas dari daun/kotoran -> pastikan kipas pendingin otomatis aktif ke kecepatan tinggi saat kompresor AC menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan aman tanpa AC di tanjakan, tetapi langsung <em>overheat</em> ketika AC dinyalakan karena kombinasi panas tambahan <em>condenser</em> + berkurangnya $\Delta T$ udara masuk radiator + beban daya kompresor AC pada mesin. Latihan: sebutkan dampak penumpukan kotoran di antara <em>condenser</em> dan radiator.</p>
  <h4>Batas Cakupan</h4><p>Termodinamika siklus refrigerasi AC dibahas di rumpun Refrigerasi dan Tata Udara. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung bagi diagnosis <em>overheating</em> di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencuci bagian depan <em>condenser</em> AC saat membilas radiator tanpa memeriksa ruang di antara keduanya.</p>
  </details>

  <details>
  <summary><h3>E. Dampak fouling, sirip bengkok, dan kerak internal pada UA radiator</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan performa radiator akibat penyumbatan sisi udara maupun sisi cairan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan gejala penyumbatan eksternal dari penyumbatan internal.</p>
  <h4>Poin bahasan</h4><p>Sisi udara: serangga, lumpur, sirip rebah (<em>bent fins</em>); sisi cairan: endapan kerak kapur, karat, atau campuran <em>coolant</em> tidak cocok yang mengental (<em>gel</em>); tahanan fouling $R_f$.</p>
  <h4>Definisi &amp; notasi</h4><p>Penambahan tahanan fouling mengubah $\frac{1}{UA_{\text{kotor}}} = \frac{1}{UA_{\text{bersih}}} + R_f$. Bila $UA$ turun $30\%$, beda suhu air–udara harus naik tajam untuk membuang $\dot{Q}_w$ yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>infrared thermometer</em> untuk memetakan suhu permukaan radiator: area bawah/tengah dingin saat bagian atas mendidih menandakan pipa internal tersumbat -> periksa kebersihan sirip luar terlebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika radiator bersih memiliki $UA = 1{,}40\,\text{kW/K}$ dan kerak/debu menurunkan nilai tersebut sebesar $35\%$ ($UA = 0{,}91\,\text{kW/K}$), maka pada beban $\dot{Q}_w = 50\,\text{kW}$, beda suhu rata-rata yang dibutuhkan melonjak dari $35{,}7\,{}^\circ\text{C}$ ke $54{,}9\,{}^\circ\text{C}$! Latihan: sebutkan risiko menyemprot sirip aluminium radiator memakai <em>pressure washer</em> bertekanan terlalu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pembersihan kimia asam korosif tidak disarankan tanpa panduan pabrik. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis pendinginan udara pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti termostat berkali-kali padahal separuh pipa radiator tersumbat kerak.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Sistem Pendingin Udara: Sirip Pendingin dan Aliran Kipas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan sistem pendingin udara langsung (sepeda motor, mesin kecil, pesawat ringan) dengan pendingin cair dari sisi geometri sirip, distribusi suhu, dan keterbatasannya.</p>

  <details>
  <summary><h3>A. Mekanisme pelepasan panas sirip pendingin (cooling fins)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara sirip memperluas luas kontak udara untuk mengompensasi rendahnya koefisien konveksi udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan sirip di kepala silinder dibuat lebih lebar dan rapat daripada di blok bawah.</p>
  <h4>Poin bahasan</h4><p>Konduksi radial/aksial sepanjang sirip; konveksi paksa udara; definisi efisiensi sirip $\eta_f$; parameter $m = \sqrt{2h/(k t)}$ (untuk sirip tipis lurus).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju panas per sirip: $q_f = \eta_f h A_f (T_b - T_\infty)$, dengan efisiensi tipikal $\eta_f = \frac{\tanh(m L_c)}{m L_c}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi jarak antar-sirip (<em>pitch</em>) agar lapisan batas termal kedua sisi tidak bertabrakan -> periksa material (aluminium $k \approx 160$ vs besi cor $k \approx 50$).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah silinder menggunakan sirip aluminium ($k = 160\,\text{W/(m}\cdot\text{K)}$) setebal $t = 3\,\text{mm}$ ($0{,}003\,\text{m}$), panjang $L_c = 40\,\text{mm}$ ($0{,}04\,\text{m}$), $h = 80\,\text{W/(m}^2\text{K)}$. Maka $m = \sqrt{2(80)/(160\times 0{,}003)} = 18{,}26\,\text{m}^{-1}$, $m L_c = 0{,}730$, dan $\eta_f = \tanh(0{,}730)/0{,}730 = 0{,}853$ ($85{,}3\%$). Latihan: hitung ulang efisiensi jika sirip diganti besi cor ($k = 50$).</p>
  <h4>Batas Cakupan</h4><p>Analisis optimalisasi berat sirip profil parabola berada di Perpindahan Kalor. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Kontras langsung terhadap sistem radiator cairan di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membuat sirip terlalu rapat sehingga debu menyumbat celah dan aliran udara terhenti.</p>
  </details>

  <details>
  <summary><h3>B. Pendinginan udara alami (ram air) vs paksa (forced air shroud)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan pendinginan angin laju kendaraan dengan pendinginan kipas sentrifugal ber-shroud.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan skuter matik dan genset kecil memakai <em>blower</em> + <em>shroud</em> plastik.</p>
  <h4>Poin bahasan</h4><p>Pendingin udara <em>ram air</em> (motor sport/bebek terbuka): mengandalkan kecepatan kendaraan, rawan panas saat macet; pendingin udara paksa (skuter, mesin pemotong rumput): kipas menghembuskan udara melewati <em>cowling</em> rapat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika udara melaju pada $V = 15\,\text{m/s}$ ($54\,\text{km/h}$), koefisien konveksi $h$ jauh lebih tinggi dibanding konveksi alami ($V \approx 0$, $h \sim 5$–$15\,\text{W/(m}^2\text{K)}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah mesin bergerak bebas di udara terbuka atau terkurung di bawah bodi/kap -> pastikan <em>shroud</em> terpasang utuh pada tipe <em>forced air</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin skuter berpendingin udara paksa, melepas <em>shroud</em> penutup silinder membuat sebagian besar hembusan kipas terbuang keluar dan tidak melintasi sirip kepala silinder sehingga risiko <em>overheat</em> meningkat tajam. Latihan: sebutkan dampak membiarkan mesin motor berpendingin udara <em>ram air</em> <em>idle</em> diam selama 20 menit di siang terik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan selubung pendingin pesawat torak. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Paralel dengan peran <em>fan shroud</em> radiator pada Subbab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap melepas penutup plastik mesin skuter justru membuat mesin lebih cepat dingin karena 'terkena angin langsung'.</p>
  </details>

  <details>
  <summary><h3>C. Distribusi temperatur tidak merata dan celah piston lebih besar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak fluktuasi suhu antara sisi depan/belakang silinder berpendingin udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin berpendingin udara lebih bising dan berjarak toleransi lebih longgar.</p>
  <h4>Poin bahasan</h4><p>Ketiadaan perataan suhu oleh cairan -> sisi menghadap angin jauh lebih dingin dibanding sisi belakang/knalpot; risiko ovalitas silinder & <em>knock</em>; celah piston-silinder lebih lebar saat dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu dinding silinder mesin berpendingin udara bisa mencapai $180$–$250\,{}^\circ\text{C}$ (lebih tinggi daripada $140$–$180\,{}^\circ\text{C}$ pada pendingin cair).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi arah angin pendingin terhadap posisi lubang buang -> desain sirip sisi knalpot lebih lebar.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena suhu operasi lebih tinggi dan gradien depan-belakang besar, mesin berpendingin udara umumnya membatasi rasio kompresi sedikit lebih rendah atau memakai campuran sedikit lebih kaya saat beban berat untuk menekan <em>knock</em>. Latihan: jelaskan mengapa mesin berpendingin udara lebih bising secara mekanis saat masih dingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan termomekanik deformasi oval silinder. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas <em>knock</em> Buku 17 Bab 14C ke metode pendinginan.</p>
  <h4>Kesalahan umum</h4><p>Memakai celah piston rapat spesifikasi mesin pendingin cair pada blok mesin berpendingin udara.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan sistem pendingin cair versus udara</h3></summary>
  <p><strong>Catatan:</strong> Menyusun matriks evaluasi keputusan antara kedua sistem untuk berbagai jenis aplikasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih arsitektur pendinginan yang tepat berdasarkan bobot, daya, kebisingan, dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Pendingin udara: lebih ringan, tanpa pompa/radiator/selang (minim bocor), cocok di iklim ekstrem beku; Pendingin cair: suhu sangat stabil, kebisingan teredam jaket air, mendukung $\text{kW/L}$ tinggi & kontrol emisi ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kunci: $\text{kW/L}$ target, ketersediaan angin laju, toleransi berat, dan regulasi emisi kebisingan/gas buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan bobot dan kompleksitas terhadap tuntutan kestabilan termal mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin sepeda motor $110\,\text{cc}$ komuter ($6$–$7\,\text{kW}$) ekonomis memakai pendingin udara. Sebaliknya mobil penumpang $100\,\text{kW}$ di ruang mesin tertutup wajib memakai pendingin cair demi kestabilan termal dan emisi. Latihan: sebutkan alasan banyak sepeda motor $150$–$250\,\text{cc}$ modern beralih ke pendingin cair.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada evaluasi rekayasa; harga komponen di luar cakupan buku ini. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup perbandingan dasar Bab 2–4 sebelum masuk ke diagnosis <em>overheating</em> Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem pendingin udara selalu gagal total di negara tropis tanpa mempertimbangkan batas daya spesifiknya.</p>
  </details>

  <details>
  <summary><h3>E. Peran pendinginan oli tambahan pada mesin berpendingin udara</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana <em>oil cooler</em> membantu menstabilkan temperatur mesin berpendingin udara berdaya sedang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin 'oil-cooled' menjembatani celah antara pendingin udara murni dan pendingin cair.</p>
  <h4>Poin bahasan</h4><p>Sirkulasi oli bertekanan melewati pendingin udara kecil di depan mesin; pendinginan khusus area kepala silinder (<em>oil-jet</em> di sekitar dudukan katup); pengaruh terhadap penurunan suhu puncak oli.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika <em>oil cooler</em> membuang tambahan $\dot{Q} = 3\,\text{kW}$ pada debit $\dot{m} = 0{,}15\,\text{kg/s}$ ($c_p = 2{,}1\,\text{kJ/(kg}\cdot\text{K)}$), suhu oli turun $\Delta T = 3/(0{,}15 \times 2{,}1) = 9{,}5\,{}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Arahkan minyak panas melalui <em>oil cooler</em> dengan katup <em>bypass</em> termostatik (agar oli tetap cepat mencapai suhu kerja saat dingin).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sepeda motor <em>oil-air cooled</em> di lalu lintas padat, tambahan <em>oil cooler</em> menjaga viskositas oli agar tidak terlalu encer saat temperatur kepala silinder mendekati puncak. Latihan: sebutkan risiko menambahkan <em>oil cooler</em> besar tanpa termostat oli pada iklim dingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan <em>oil-to-water plate cooler</em>. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Jembatan konseptual langsung menuju sistem pelumasan Bab 7–11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>oil cooler</em> kecil dapat sepenuhnya menggantikan fungsi sirip pendingin di blok silinder.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Diagnosis Overheating, Kebocoran Pendingin, dan Head Gasket</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan prinsip hidrolik dan termal Bab 2–4 menjadi prosedur diagnostik praktis dan aman untuk melacak <em>overheating</em> serta kebocoran <em>head gasket</em>.</p>

  <details>
  <summary><h3>A. Peta akar masalah overheating berdasarkan kondisi kejadian</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan penyebab <em>overheating</em> saat macet (<em>idle</em>) dibandingkan saat melaju kencang (jalan tol).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mempersempit daftar tersangka gangguan secara sistematis tanpa bongkar mesin prematur.</p>
  <h4>Poin bahasan</h4><p>Panas saat macet tetapi normal saat melaju: kipas mati, <em>fan clutch</em> lemah, <em>shroud</em> hilang, aliran udara terhambat; panas saat melaju/tanjakan: radiator tersumbat internal, termostat macet setengah, pompa air aus, tutup radiator lemah.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembeda cepat: pada $V > 60\,\text{km/h}$, <em>ram air</em> menggantikan kipas; jika suhu justru naik di kecepatan tinggi, masalah terletak pada kapasitas transfer panas $UA$, debit $\dot{m}_c$, atau pembakaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tanyakan kapan jarum suhu naik (macet vs tol vs tanjakan) -> periksa level <em>coolant</em> saat dingin -> periksa kipas & sirip -> periksa termostat & aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan normal di jalan tol $90\,\text{km/h}$ ($90\,{}^\circ\text{C}$) tetapi naik ke $110\,{}^\circ\text{C}$ setelah 10 menit macet dengan AC menyala: tersangka utama adalah motor kipas elektrik lemah/mati atau <em>relay</em> kipas bermasalah. Latihan: tentukan tiga tersangka teratas bila mesin hanya <em>overheat</em> di tanjakan panjang berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Selalu patuhi keselamatan: jangan menyentuh kipas atau membuka tutup radiator panas. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan Bab 2–3 ke praktik pemecahan masalah.</p>
  <h4>Kesalahan umum</h4><p>Langsung menuduh <em>head gasket</em> bocor padahal penyebab sebenarnya hanya <em>relay</em> kipas radiator putus.</p>
  </details>

  <details>
  <summary><h3>B. Diagnosis termostat macet tertutup vs macet terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perbedaan suhu selang atas dan selang bawah radiator untuk memeriksa fungsi termostat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendeteksi termostat yang rusak dengan <em>infrared thermometer</em> sederhana.</p>
  <h4>Poin bahasan</h4><p>Selang atas panas tetapi selang bawah dingin saat suhu sudah melampaui $95\,{}^\circ\text{C}$: indikasi kuat termostat macet tertutup atau radiator tersumbat; mesin sangat lambat panas dan suhu turun di jalan tol: indikasi termostat macet terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda suhu normal antara selang atas (masuk radiator) dan selang bawah (keluar radiator) saat mesin panas stabil adalah sekitar $6$–$12\,{}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur suhu rumah termostat, selang atas, dan selang bawah dengan termometer IR secara bertahap dari kondisi hangat hingga kipas menyala.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat pembacaan ECU menunjukkan $105\,{}^\circ\text{C}$ tetapi selang atas hanya $50\,{}^\circ\text{C}$ dan selang bawah dingin $35\,{}^\circ\text{C}$, cairan panas tidak mengalir melewati termostat (termostat macet tertutup!). Latihan: sebutkan gejala indikator suhu saat termostat macet terbuka di malam hari hujan.</p>
  <h4>Batas Cakupan</h4><p>Berhati-hati terhadap sabuk dan kipas berputar saat mengukur suhu dengan mesin hidup. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan detail mekanisme termostat di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengganti sensor suhu ECU padahal selisih ekstrem selang atas–bawah sudah membuktikan hambatan aliran fisik.</p>
  </details>

  <details>
  <summary><h3>C. Uji kebocoran sistem pendingin (eksternal vs internal)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prosedur <em>pressure test</em> untuk menemukan rembesan selang, pompa, atau <em>freeze plug</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan pengujian tekanan statis sistem pendingin secara aman.</p>
  <h4>Poin bahasan</h4><p>Pemasangan alat <em>radiator pressure tester</em> hingga tekanan spesifikasi tutup (mis. $1{,}1\,\text{bar}$); pemantauan penurunan tekanan jarum selama $10$–$15$ menit; inspeksi visual <em>weep hole</em> pompa air.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem sehat mempertahankan tekanan uji stabil (penurunan $< 0{,}05\,\text{bar}$ selama $15$ menit pada suhu stabil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan mesin dingin -> pasang <em>pressure tester</em> -> pompa hingga tekanan kerja nominal -> amati jarum -> bila tekanan turun tanpa tetesan di lantai, curigai kebocoran internal (<em>head gasket</em> / <em>heater core</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila tekanan turun dari $1{,}1\,\text{bar}$ ke $0{,}7\,\text{bar}$ dalam 10 menit dan ditemukan tetesan pada <em>weep hole</em> di bawah poros pompa air, <em>mechanical seal</em> pompa air telah aus dan wajib diganti sebelum mengeringkan sistem. Latihan: sebutkan dua lokasi kebocoran internal di mana <em>coolant</em> hilang tanpa terlihat di kolong mesin.</p>
  <h4>Batas Cakupan</h4><p>Jangan memompa melebihi batas tekanan tutup radiator agar tangki plastik tidak pecah. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemeriksaan tutup radiator di Subbab 2D.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan cairan penambal bocor (<em>stop-leak</em>) berlebihan yang justru menyumbat pipa kapiler radiator.</p>
  </details>

  <details>
  <summary><h3>D. Indikasi awal kegagalan head gasket (sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali lima tanda klasik masuknya gas pembakaran ke jalur pendingin atau air ke ruang oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali kebocoran <em>head gasket</em> sejak dini sebelum blok melengkung parah.</p>
  <h4>Poin bahasan</h4><p>Lima gejala: (1) gelembung gas terus-menerus di radiator/tangki ekspansi; (2) <em>coolant</em> berkurang misterius & asap putih manis di knalpot; (3) oli berwarna susu cokelat (<em>milky emulsion</em>); (4) uji kimia detektor $\text{CO}_2$ positif di leher radiator; (5) <em>overheat</em> cepat bertekanan tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan gas pembakaran ($30$–$80\,\text{bar}$) jauh melebihi tekanan pendingin ($1$–$1{,}5\,\text{bar}$), sehingga gas langsung menyusup ke jalur air setiap siklus daya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tutup pengisi oli (<em>dipstick</em>) -> periksa gelembung konstan saat mesin hangat (bebas udara sisa <em>bleeding</em>) -> konfirmasi memakai <em>block tester</em> ($\text{CO}_2$ berubah warna dari biru ke kuning).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <em>coolant</em> mendidih meluap lewat tangki ekspansi hanya 2 menit setelah start dingin dan cairan detektor $\text{CO}_2$ langsung berubah kuning, gas pembakaran bocor ke <em>water jacket</em> melalui <em>head gasket</em> atau retak kepala silinder. Latihan: bedakan emulsi tipis akibat perjalanan sangat pendek dingin vs kebocoran <em>head gasket</em> nyata.</p>
  <h4>Batas Cakupan</h4><p>Prosedur bongkar-pasang, <em>warpage check</em>, dan torsi baut kepala silinder di luar cakupan buku ini. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan kontrol kualitas cairan pendingin Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan uap air kondensasi normal di knalpot pagi hari dingin dengan gejala <em>head gasket</em> jebol.</p>
  </details>

  <details>
  <summary><h3>E. Urutan tindakan darurat yang aman saat mesin overheat</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan protokol keselamatan pengendara/operator untuk mencegah cedera luka bakar dan kerusakan blok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui langkah tepat saat indikator suhu masuk zona merah.</p>
  <h4>Poin bahasan</h4><p>Segera tepikan kendaraan / turunkan beban mesin -> matikan AC -> buka jendela & nyalakan pemanas kabin (<em>heater</em>) maksimal sebagai radiator darurat -> matikan mesin bila jarum terus naik -> <strong>tunggu dingin</strong> sebelum membuka tutup radiator.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengaktifkan <em>heater core</em> dapat membuang tambahan $\approx 3$–$6\,\text{kW}$ panas untuk sedikit meredam lonjakan suhu saat darurat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan pernah menuangkan air dingin ke blok mesin aluminium yang sangat panas saat mendidih (risiko <em>thermal shock</em> retak/melengkung).</p>
  <h4>Contoh &amp; latihan</h4><p>Membuka tutup radiator saat suhu $110\,{}^\circ\text{C}$ menghilangkan tekanan seketika sehingga seluruh cairan berubah menjadi uap (<em>flash boiling</em>) dan menyemburkan air mendidih ke wajah/tangan. Latihan: urutkan empat langkah penyelamatan paling aman saat selang atas radiator pecah di jalan tol.</p>
  <h4>Batas Cakupan</h4><p>Protokol keselamatan umum; rujuk manual kendaraan masing-masing. Rujukan: Heywood (2018); SAE J1349 (2025).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5 dan mengantar ke kontrol temperatur Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyiram radiator atau mengisi air dingin ke dalam mesin yang sedang berasap panas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Kontrol Temperatur: Termostat, Fan Control, dan Thermal Management</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme pengaturan temperatur aktif (termostat <em>wax-pellet</em>, termostat elektronik, dan strategi kontrol kipas) untuk menjaga mesin berada di pita efisiensi terbaik.</p>

  <details>
  <summary><h3>A. Cara kerja termostat wax-pellet (bimetallic/wax element)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ekspansi termal lilin padat-cair yang membuka katup pendingin tanpa daya listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca spesifikasi suhu <em>start-to-open</em> dan <em>full-open</em> pada bodi termostat.</p>
  <h4>Poin bahasan</h4><p>Suhu mulai membuka ($T_{\text{start}}$, mis. $82\,{}^\circ\text{C}$ atau $88\,{}^\circ\text{C}$); suhu terbuka penuh ($T_{\text{full}} \approx T_{\text{start}} + 10$–$15\,{}^\circ\text{C}$); fungsi lubang kecil <em>jiggle pin</em> untuk membuang udara saat pengisian.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada rentang proporsional $[T_{\text{start}}, T_{\text{full}}]$, bukaan katup $x$ bergerak hampir linear terhadap suhu cairan, mengatur porsi aliran ke radiator vs <em>bypass</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa angka derajat tercetak pada termostat -> uji dalam panci air panas bertahap dengan termometer -> pastikan mulai terbuka tepat di $T_{\text{start}} \pm 2\,{}^\circ\text{C}$ dan menutup rapat saat dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Termostat $82\,{}^\circ\text{C}$ baru terbuka penuh sekitar $95\,{}^\circ\text{C}$. Jika pengujian panci menunjukkan termostat baru mulai membuka pada $94\,{}^\circ\text{C}$, unit tersebut cacat dan berisiko memicu suhu kerja terlalu tinggi. Latihan: jelaskan fungsi pemasangan <em>jiggle pin</em> selalu menghadap ke posisi atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan sifat kimia lilin parafin. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti diagnosis termostat Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Memasang termostat secara terbalik sehingga elemen lilin tidak terendam aliran cairan panas dari blok.</p>
  </details>

  <details>
  <summary><h3>B. Termostat terkelola peta elektronik (mapped thermostat)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara ECU mengatur suhu target tinggi saat beban ringan dan suhu lebih rendah saat beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin modern dapat beroperasi pada $105\,{}^\circ\text{C}$ saat santai lalu turun ke $88\,{}^\circ\text{C}$ saat akselerasi penuh.</p>
  <h4>Poin bahasan</h4><p>Elemen pemanas listrik kecil di dalam lilin termostat; pada beban sebagian suhu $102$–$108\,{}^\circ\text{C}$ (gesek & rugi panas rendah, BSFC turun); pada beban penuh pemanas aktif membuka lebih cepat ke $85$–$90\,{}^\circ\text{C}$ (mencegah <em>knock</em> & menaikkan $\eta_v$).</p>
  <h4>Definisi &amp; notasi</h4><p>Strategi ganda ini menukar sedikit kenaikan efisiensi termal saat beban ringan tanpa mengorbankan batas <em>knock</em> saat beban penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca target suhu pada <em>scan tool</em> OBD sesuai mode beban -> hindari salah mendiagnosis suhu jelajah $103\,{}^\circ\text{C}$ sebagai <em>overheating</em> pada mesin bertermostat elektronik.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mobil melaju santai $80\,\text{km/h}$, ECU menahan suhu di $105\,{}^\circ\text{C}$ sehingga oli lebih encer dan rugi gesek turun. Begitu pedal gas diinjak penuh di tanjakan, pemanas termostat aktif menurunkan suhu ke $88\,{}^\circ\text{C}$ untuk memperlebar margin <em>knock</em>. Latihan: sebutkan dampak putusnya koil pemanas termostat elektronik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kendali PID mikroprosesor ECU. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontrol suhu langsung ke kurva BSFC dan <em>knock</em> Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang termostat konvensional dingin ($76\,{}^\circ\text{C}$) pada mesin bertermostat elektronik sehingga muncul kode error <em>thermostat stuck open</em>.</p>
  </details>

  <details>
  <summary><h3>C. Strategi kontrol kipas radiator (fan switch dan PWM)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan logika histeresis penyalaan dan pemadaman kipas agar tidak terjadi <em>cycling</em> berlebihan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan <em>thermo-switch</em> mekanik, kontrol 2-kecepatan <em>relay</em>, dan kipas PWM kecepatan variabel.</p>
  <h4>Poin bahasan</h4><p>Suhu <em>cut-in</em> (mis. $96\,{}^\circ\text{C}$) dan <em>cut-out</em> (mis. $90\,{}^\circ\text{C}$); pita histeresis $4$–$7\,{}^\circ\text{C}$; kontrol berbasis sensor ECT + tekanan refrigeran AC + kecepatan kendaraan.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis mencegah kipas hidup-mati berulang tiap detik di sekitar satu titik suhu: $\Delta T_{\text{hyst}} = T_{\text{on}} - T_{\text{off}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek titik hidup dan mati kipas pada <em>live data</em> ECT -> pastikan kipas mati kembali saat suhu turun ke $T_{\text{off}}$ dan menyala penuh bila AC dihidupkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kipas menyala di $96\,{}^\circ\text{C}$ dan mati di $90\,{}^\circ\text{C}$, pita histeresisnya $6\,{}^\circ\text{C}$. Bila sensor ECT bergeser $+10\,{}^\circ\text{C}$ (<em>drift</em>), kipas baru menyala saat suhu nyata sudah $106\,{}^\circ\text{C}$. Latihan: jelaskan mengapa kipas elektrik modern umumnya dimatikan secara otomatis ketika mobil melaju $> 70\,\text{km/h}$ (tanpa AC).</p>
  <h4>Batas Cakupan</h4><p>Pengkabelan arus tinggi kipas dibahas pada kelistrikan otomotif. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3C.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan kipas langsung menyala permanen (<em>direct</em>) sejak kunci kontak ON sehingga mesin selalu lambat mencapai suhu kerja.</p>
  </details>

  <details>
  <summary><h3>D. Manajemen termal saat cold start dan pengurangan emisi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan desain pemisahan sirkuit (<em>split cooling</em>) untuk mempercepat pemanasan blok silinder dan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin modern cepat hangat namun tetap mencegah panas berlebih di kepala silinder.</p>
  <h4>Poin bahasan</h4><p>Penutupan sementara aliran blok (<em>zero-flow warm-up</em>); <em>exhaust-gas heat recovery</em>; pemanas oli berbasis pendingin (<em>oil-to-coolant warmer</em>); pengurangan keausan & emisi HC/CO fase dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Mempersingkat waktu pemanasan dari $8$ menit ke $4$ menit memangkas durasi operasi di rezim FMEP tinggi (lihat Buku 17 Bab 6D).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau laju kenaikan ECT dan suhu oli sejak <em>cold start</em> -> pastikan suhu pendingin naik mulus ke $85$–$90\,{}^\circ\text{C}$ dalam beberapa menit berkendara ringan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memprioritaskan aliran pendingin hanya pada kepala silinder saat 3 menit pertama, suhu dinding blok silinder naik jauh lebih cepat, menurunkan kekentalan oli dinding dan memangkas gesekan piston-ring. Latihan: sebutkan dua keuntungan utama memanaskan oli transmisi/mesin memakai panas <em>coolant</em> di awal start.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip sistem pendingin mesin, bukan detail <em>catalytic light-off</em> kimia. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 dengan Bab 1B (<em>overcooling</em>).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin <em>idle</em> terlalu lama di tempat saat <em>cold start</em> alih-alih langsung berkendara perlahan beban ringan.</p>
  </details>

  <details>
  <summary><h3>E. Pendinginan pasca-mati mesin (after-run dan heat soak)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena lonjakan suhu sesaat setelah mesin panas dimatikan (<em>heat soak</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami fungsi pompa bantu elektrik dan kipas <em>after-run</em> pada mesin <em>turbocharged</em>.</p>
  <h4>Poin bahasan</h4><p>Saat mesin dimatikan, sirkulasi cairan dan oli berhenti seketika sementara logam kepala silinder dan rumah turbin masih menyimpan panas tinggi -> <em>coolant</em> lokal dapat mendidih dan oli di bantalan turbo dapat mengerak (<em>coking</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu puncak logam <em>heat soak</em> sering mencapai $+10$–$25\,{}^\circ\text{C}$ dalam 5–10 menit sesudah mesin dimatikan mendadak dari beban berat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah berkendara kencang atau menanjak panjang, biarkan mesin <em>idle</em> $1$–$2$ menit (kecuali sudah memiliki pompa <em>after-run</em> elektrik otomatis).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin <em>turbocharged</em> yang langsung dimatikan sesudah dipacu di jalan tol berisiko memanaskan oli diam di <em>journal bearing</em> turbo hingga teroksidasi membentuk karbon keras (<em>oil coking</em>). Latihan: jelaskan peran pompa <em>after-run</em> elektrik saat kunci kontak sudah dicabut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan material turbin Inconel. Rujukan: Heywood (2018), bab 12 & bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pendinginan (Bab 1–6) dan membuka bagian pelumasan (Bab 7–11).</p>
  <h4>Kesalahan umum</h4><p>Langsung mematikan mesin diesel/bensin turbo seketika di <em>rest area</em> tepat setelah menanjak beban penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sistem Pelumasan: Arsitektur Sirkuit, Pompa Oli, dan Tekanan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan alur sirkulasi pelumas bertekanan (<em>wet sump</em> dan <em>dry sump</em>), pompa oli <em>positive displacement</em>, serta katup pengatur tekanan (<em>relief valve</em>).</p>

  <details>
  <summary><h3>A. Arsitektur pelumasan wet sump vs dry sump</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penyimpanan oli di karter bawah dengan sistem tangki eksternal berpompa ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin harian memakai <em>wet sump</em> sementara mesin balap/berat tertentu memakai <em>dry sump</em>.</p>
  <h4>Poin bahasan</h4><p><em>Wet sump</em>: karter bawah menampung seluruh oli, satu pompa tekan, sederhana & murah; <em>dry sump</em>: pompa <em>scavenge</em> mengisap oli ke tangki tinggi terpisah, mencegah <em>oil starvation</em> akibat gaya-G menikung dan menurunkan posisi mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem <em>wet sump</em>, pipa isap (<em>pickup strainer</em>) harus selalu terendam oli meski kendaraan miring atau berakselerasi kuat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi profil beban akselerasi lateral/kemiringan operasi -> pilih <em>wet sump</em> dengan <em>baffle</em> untuk harian atau <em>dry sump</em> untuk beban ekstrem.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil balap berakselerasi lateral $1{,}5\,g$ pada <em>wet sump</em> biasa berisiko mendorong seluruh oli ke satu sisi karter sehingga pompa menghisap udara (<em>oil pressure drop</em>) dan merusak bantalan dalam hitungan detik. Latihan: sebutkan dua keunggulan lain sistem <em>dry sump</em> selain mencegah <em>starvation</em>.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip sirkulasi mesin. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pengantar fungsi ganda oli di Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan level oli jauh di atas batas MAX sehingga poros engkol mengaduk oli dan membentuk busa udara (<em>aeration</em>).</p>
  </details>

  <details>
  <summary><h3>B. Jalur sirkuit pelumasan bertekanan (main oil gallery)</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri aliran oli dari karter hingga kembali jatuh secara gravitasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan titik kritis tekanan oli dari bantalan utama ke mekanisme katup atas.</p>
  <h4>Poin bahasan</h4><p>Urutan: karter $\to$ <em>strainer</em> $\to$ pompa oli $\to$ <em>relief valve</em> $\to$ filter oli (+ <em>oil cooler</em>) $\to$ <em>main oil gallery</em> $\to$ <em>main bearings</em> $\to$ <em>rod bearings</em> (lewat saluran miring poros engkol) $\to$ <em>piston cooling jet</em> & kepala silinder (<em>camshaft/lifter</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin sehat, <em>sensor tekanan oli</em> (oil pressure switch/sender) selalu dipasang setelah filter pada <em>main gallery</em> untuk memantau tekanan sesungguhnya menuju bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika tekanan oli rendah, lacak berurutan dari hilir ke hulu: celah bantalan aus -> filter/bypass -> pompa & <em>relief valve</em> -> saringan <em>pickup</em> tersumbat.</p>
  <h4>Contoh &amp; latihan</h4><p>Penyumbatan saluran oli kecil menuju kepala silinder dapat memicu keausan cepat pada <em>camshaft</em> meskipun tekanan di <em>main oil gallery</em> tampak normal! Latihan: jelaskan bagaimana oli bertekanan mencapai <em>big-end rod bearing</em> pada poros engkol yang berputar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas hidrodinamika ketebalan film bantalan (ranah Tribologi). Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pompa (7C) ke filter (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua oli yang turun dari kepala silinder dipompa balik secara aktif pada mesin <em>wet sump</em>.</p>
  </details>

  <details>
  <summary><h3>C. Pompa oli positive displacement (gerotor dan gear pump)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja pompa perpindahan positif dan hubungan debit oli terhadap RPM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan tekanan oli muncul dari hambatan celah bantalan, bukan dari pompa itu sendiri.</p>
  <h4>Poin bahasan</h4><p>Tipe <em>external gear</em>, <em>internal gear</em> (<em>gerotor</em>), dan <em>variable displacement vane pump</em>; debit $Q \propto N$ (dikurangi kebocoran internal/slip); fungsi <em>pressure relief valve</em> membuang kelebihan oli di RPM tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan oli aktual $p_{\text{oil}} \propto \mu(T) \cdot Q / C_{\text{celah}}$; jika celah bantalan melebar akibat aus, tekanan oli turun meski pompa masih berputar normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa celah radial/aksial rotor pompa oli saat <em>overhaul</em> -> periksa pegas <em>relief valve</em> agar tidak macet terbuka (tekanan jatuh) atau tertutup (filter pecah).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah pompa oli <em>gerotor</em> berkapasitas $12\,\text{cm}^3/\text{rev}$ pada $3{.}000\,\text{rpm}$ ($50\,\text{rev/s}$) dengan efisiensi volumetrik $85\%$ mengalirkan debit $Q = 0{,}85 \times 12 \times 50 = 510\,\text{cm}^3/\text{s} = 30{,}6\,\text{L/min}$. Latihan: hitung kenaikan debit teoritis saat mesin naik ke $6{.}000\,\text{rpm}$ sebelum <em>relief valve</em> membuka.</p>
  <h4>Batas Cakupan</h4><p>Desain profil gigi trokoidal <em>gerotor</em> tidak dibahas di sini. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke kontrol tekanan dan <em>relief valve</em> (7D).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan oli kental memberi pelumasan lebih baik semata-mata karena jarum tekanan oli terbaca lebih tinggi (padahal debit aliran justru bisa tertahan!).</p>
  </details>

  <details>
  <summary><h3>D. Katup pengatur tekanan (relief valve) dan batas aman</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara <em>relief valve</em> mencegah tekanan berlebih saat oli dingin kental di putaran tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala <em>relief valve</em> macet dan fungsi <em>variable oil pump</em> modern.</p>
  <h4>Poin bahasan</h4><p>Batas tekanan umum saat panas kerja: $0{,}7$–$1{,}5\,\text{bar}$ di <em>idle</em> dan $3{,}0$–$5{,}0\,\text{bar}$ di RPM menengah–tinggi; <em>relief valve</em> membuka sekitar $4{,}5$–$6{,}0\,\text{bar}$ untuk melindungi <em>seal</em> dan filter.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat <em>cold start</em>, tekanan oli bisa langsung menempel di batas <em>relief valve</em> karena viskositas tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur tekanan oli di dua kondisi: <em>cold idle</em> dan <em>hot idle/3.000 rpm</em> menggunakan manometer mekanik terkalibrasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <em>pressure gauge</em> menunjukkan $4{,}8\,\text{bar}$ saat <em>cold start</em> dan stabil $3{,}8\,\text{bar}$ saat panas di $3{.}000\,\text{rpm}$, sirkuit normal. Jika saat panas di $3{.}000\,\text{rpm}$ tekanan jatuh ke $0{,}8\,\text{bar}$, hentikan mesin segera untuk mencegah bantalan <em>seized</em>! Latihan: jelaskan keuntungan <em>variable displacement oil pump</em> terhadap konsumsi bahan bakar.</p>
  <h4>Batas Cakupan</h4><p>Angka spesifikasi pasti wajib merujuk buku servis mesin terkait. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan filter oli pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lampu indikator tekanan oli menyala berkedip di <em>hot idle</em> dengan anggapan 'oli baru diganti'.</p>
  </details>

  <details>
  <summary><h3>E. Pendinginan mahkota piston melalui piston cooling jet (oil squirter)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran semprotan oli ke bagian bawah mahkota piston pada mesin <em>turbocharged</em> atau berbeban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin berdaya spesifik tinggi selalu dilengkapi <em>oil jet</em>.</p>
  <h4>Poin bahasan</h4><p>Katup pegas pembuka <em>oil jet</em> (membuka di tekanan tertentu, mis. $1{,}5$–$2{,}0\,\text{bar}$, agar tidak menurunkan tekanan <em>idle</em>); penurunan suhu mahkota piston $20$–$40\,{}^\circ\text{C}$; pengurangan risiko <em>knock</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika 4 <em>oil jet</em> masing-masing menyemprotkan $0{,}8\,\text{L/min}$, total tambahan beban debit pompa mencapai $3{,}2\,\text{L/min}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan <em>oil jet</em> mengarah tepat ke bawah mahkota piston/galeri pendingin dan katup pegasnya tidak macet terbuka saat tekanan rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Penurunan suhu mahkota piston sebesar $30\,{}^\circ\text{C}$ melalui <em>oil jet</em> mencegah <em>carbon coking</em> di alur ring kompresi pertama dan menjaga ketahanan paduan aluminium pada mesin diesel <em>turbo</em>. Latihan: jelaskan risiko jika <em>oil jet</em> macet terbuka pada putaran <em>hot idle</em>.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian perancangan struktur <em>cooling gallery</em> piston. Rujukan: Heywood (2018), bab 12 & bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung antara pelumasan (Bab 7) dan pendinginan (Bab 1).</p>
  <h4>Kesalahan umum</h4><p>Memakai filter oli berhambatan tinggi atau tekanan rendah yang membuat <em>oil jet</em> tidak pernah terbuka saat beban penuh.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Filter Oli, Aliran Bypass, dan Pengendalian Kontaminan</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi filter oli <em>full-flow</em>, mekanisme katup <em>bypass</em> dan <em>anti-drainback</em>, serta sumber kontaminan yang mempercepat keausan dan degradasi oli.</p>

  <details>
  <summary><h3>A. Arsitektur filter oli full-flow dan media filtrasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara filter <em>full-flow</em> menyaring seluruh aliran oli dari pompa menuju <em>main oil gallery</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kompromi antara kehalusan pori filtrasi (mikron) dan penurunan tekanan ($\Delta p$).</p>
  <h4>Poin bahasan</h4><p>Media selulosa vs sintetis (<em>glass-fiber blend</em>); peringkat filtrasi nominal vs absolut ($\beta$-ratio); kisaran umum filter otomotif ($15$–$35\,\mu\text{m}$ untuk menangkap partikel abrasif seukuran celah bantalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio beta: $\beta_x = \frac{N_{\text{masuk} \ge x\,\mu\text{m}}}{N_{\text{keluar} \ge x\,\mu\text{m}}}$. Efisiensi filtrasi $= (1 - 1/\beta_x)\times 100\%$. Contoh: $\beta_{20} = 20$ berarti efisiensi $95\%$ pada partikel $\ge 20\,\mu\text{m}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih filter sesuai spesifikasi pabrikan (ulir, ukuran <em>gasket</em>, dan nilai tekan <em>bypass</em>) -> ganti bersamaan dengan oli -> cek kebocoran <em>seal</em> saat start pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah filter memiliki $\beta_{20} = 50$, maka hanya $1$ dari $50$ partikel berukuran $\ge 20\,\mu\text{m}$ yang lolos (efisiensi $98\%$). Memakai filter dengan pori terlalu rapat tanpa memperluas area lipatan (<em>pleats</em>) membuat $\Delta p$ naik cepat! Latihan: hitung efisiensi filtrasi untuk $\beta_{15} = 10$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas filtrasi sentrifugal truk besar secara rinci. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan jalur sirkuit pada Subbab 7B.</p>
  <h4>Kesalahan umum</h4><p>Memilih filter oli hanya berdasarkan kecocokan ulir fisik tanpa memeriksa kapasitas aliran dan tekanan <em>bypass</em>.</p>
  </details>

  <details>
  <summary><h3>B. Katup bypass filter dan alasan oli kotor lebih aman dari nol oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pembukaan katup <em>bypass</em> saat media filter tersumbat atau oli dingin terlalu kental.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa kelaparan oli (<em>oil starvation</em>) menghancurkan mesin dalam detik, jauh lebih cepat daripada oli tak tersaring.</p>
  <h4>Poin bahasan</h4><p>Tekanan buka tipikal katup <em>bypass</em> filter: $\Delta p \approx 0{,}8$–$1{,}5\,\text{bar}$ (lebih tinggi pada sebagian mesin diesel berat); cara kerja saat <em>cold start</em> ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika $\Delta p_{\text{filter}} = p_{\text{masuk}} - p_{\text{keluar}} > \Delta p_{\text{bypass}}$, katup terbuka agar oli langsung masuk ke <em>main gallery</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak mengabaikan interval ganti filter: sekali filter buntu permanen, mesin terus menerus menerima oli kotor melalui <em>bypass</em> tanpa lampu peringatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat <em>cold start</em> pada suhu $0\,{}^\circ\text{C}$, oli kental sementara menghasilkan $\Delta p = 1{,}4\,\text{bar}$ melintasi filter sehingga katup <em>bypass</em> $1{,}0\,\text{bar}$ terbuka beberapa detik hingga oli menghangat dan aliran kembali tersaring. Latihan: sebutkan dua kondisi yang memicu katup <em>bypass</em> terbuka permanen.</p>
  <h4>Batas Cakupan</h4><p>Standar pengujian <em>bypass</em> mengacu ISO 4548 / spesifikasi OEM. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Memakai filter tanpa katup <em>bypass</em> pada mesin yang tidak memiliki <em>bypass</em> internal di blok silinder.</p>
  </details>

  <details>
  <summary><h3>C. Katup anti-drainback (ADBV) untuk mencegah dry start</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi membran karet silikon/nitril yang menahan oli di dalam filter saat mesin mati.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami penyebab bunyi ketukan logam 1–2 detik saat mesin dinyalakan setelah semalaman.</p>
  <h4>Poin bahasan</h4><p>Lokasi ADBV pada lubang masuk filter (posisi filter horizontal atau terbalik); perbedaan material <em>nitrile</em> (mengeras karena panas) vs <em>silicone</em> (lebih lentur dan awet).</p>
  <h4>Definisi &amp; notasi</h4><p>Tanpa ADBV yang rapat, oli dalam filter mengalir balik ke karter saat mesin mati sehingga pompa harus mengisi ulang filter terlebih dahulu sebelum tekanan sampai ke bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dengarkan suara <em>hydraulic lifter</em> atau bunyi kasar 1–3 detik sesudah mesin dinyalakan pagi hari -> ganti filter jika ADBV diduga bocor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin yang memasang filter oli secara horizontal, ADBV silikon yang rapat memastikan tekanan oli penuh tercapai dalam $< 0{,}5\,\text{s}$ saat <em>start</em>, memangkas keausan fase <em>dry start</em>. Latihan: kapan sebuah mesin tidak memerlukan ADBV di dalam tabung filternya?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan elastomer karet tahan oli. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keausan <em>cold start</em> ke kualitas komponen servis.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua filter murah memiliki kualitas membran ADBV yang sama.</p>
  </details>

  <details>
  <summary><h3>D. Jenis kontaminan oli utama dan dampaknya pada mesin</h3></summary>
  <p><strong>Catatan:</strong> Mengelompokkan kontaminan padat, cair, dan kimia yang merusak oli selama masa pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali sumber utama degradasi oli berdasarkan kondisi penggunaan kendaraan.</p>
  <h4>Poin bahasan</h4><p>Partikel abrasif (debu silika dari filter udara bocor, gram logam aus); jelaga (<em>soot</em> pada mesin diesel); pengenceran bahan bakar (<em>fuel dilution</em>); air/kondensasi (perjalanan pendek dingin); asam hasil pembakaran (menurunkan TBN).</p>
  <h4>Definisi &amp; notasi</h4><p>Kandungan air atau bahan bakar $> 2\%$–$3\%$ mulai menurunkan viskositas dan kekuatan film oli secara signifikan (rujuk Tribologi untuk batas uji laboratorium).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kondisi filter udara untuk mencegah silika masuk -> pantau bau bensin pada <em>dipstick</em> -> perhatikan kenaikan level oli abnormal (<em>fuel dilution</em>).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin bensin injeksi langsung sering dipakai perjalanan sangat pendek ($< 5\,\text{km}$), kondensasi uap air dan bahan bakar tak sempat menguap dari karter sehingga terbentuk <em>sludge</em> kuning-cokelat dan viskositas turun. Latihan: sebutkan dampak utama kebocoran udara setelah <em>air filter</em> terhadap keausan dinding silinder.</p>
  <h4>Batas Cakupan</h4><p>Analisis laboratorium spektroskopi oli (<em>used oil analysis</em>) mendalam dibahas di Tribologi/Perawatan. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan interval ganti oli pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mencampurkan zat aditif pembersih atau pengental aftermarket tanpa mengetahui dampaknya terhadap keseimbangan paket aditif oli.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tanda kejenuhan filter dan prinsip servis bersih</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan praktik kebersihan bengkel saat mengganti oli dan filter untuk mencegah kontaminasi baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melaksanakan penggantian oli/filter yang rapi dan bebas risiko kebocoran atau <em>over-tightening</em>.</p>
  <h4>Poin bahasan</h4><p>Olesi <em>gasket</em> filter baru dengan oli bersih -> bersihkan dudukan blok -> pastikan <em>gasket</em> lama tidak menempel (<em>double gasket</em>!) -> kencangkan sesuai torsi/putaran pabrik -> cek level & kebocoran.</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko <em>double gasket</em>: kebocoran katastropik membuang seluruh oli mesin dalam hitungan menit setelah start.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa secara visual bahwa <em>gasket</em> karet filter lama benar-benar ikut terlepas bersama filter lama sebelum memasang unit baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengencangkan filter <em>spin-on</em> dengan kunci terlalu keras membuat <em>gasket</em> terjepit rusak dan sulit dilepas saat servis berikutnya. Cukup kencangkan $3/4$ hingga $1$ putaran setelah <em>gasket</em> menyentuh dudukan (atau sesuai angka torsi pabrik). Latihan: sebutkan tiga pengecekan akhir sebelum mengakhiri pekerjaan ganti oli.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan panduan spesifik buku servis tiap model mesin. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 menuju standar kualitas oli SAE dan API pada Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pengisian oli baru lalu mengabaikan pengecekan ulang <em>dipstick</em> setelah mesin dihidupkan sejenak untuk mengisi filter baru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Standar Viskositas dan Kualitas Oli (SAE J300 dan API)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah klasifikasi viskositas oli mesin menurut SAE J300 (revisi Mei 2024) serta kategori mutu kinerja API SP (2020), API SQ (Maret 2025), dan API CK-4 (diesel berat).</p>

  <details>
  <summary><h3>A. Klasifikasi viskositas SAE J300: grade musim dingin (W) dan panas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan arti kode ganda seperti SAE 0W-20, 5W-30, dan 15W-40 secara tepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membaca angka depan (<code>W</code>) dan angka belakang sesuai kriteria uji suhu rendah (CCS/MRV) dan $100\,{}^\circ\text{C}$ (KV100).</p>
  <h4>Poin bahasan</h4><p>Standar SAE J300 (<code>J300_202405</code>, 8 Mei 2024): grade <code>W</code> (<code>0W</code>–<code>25W</code>) diukur lewat CCS (ASTM D5293) dan MRV (ASTM D4684); grade non-<code>W</code> (<code>8, 12, 16, 20, 30, 40, 50, 60</code>) diukur lewat viskositas kinematik $100\,{}^\circ\text{C}$ dan HTHS $150\,{}^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh batas KV100 (<code>cSt</code>, $\text{mm}^2/\text{s}$): SAE 20 ($6{,}9$ hingga $<9{,}3$); SAE 30 ($9{,}3$ hingga $<12{,}5$); SAE 40 ($12{,}5$ hingga $<16{,}3$). Batas CCS maks: <code>0W</code> ($6{.}200\,\text{cP}$ @ $-35\,{}^\circ\text{C}$), <code>5W</code> ($6{.}600\,\text{cP}$ @ $-30\,{}^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan huruf <code>W</code> sebagai performa <em>cold start</em> (bukan 'weight'!) dan angka belakang sebagai ketebalan film pada suhu kerja $100\,{}^\circ\text{C}$ -> ikuti rekomendasi pabrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah oli SAE <code>5W-30</code> mengalir layaknya grade <code>5W</code> saat start dingin ($\text{CCS} \le 6{.}600\,\text{cP}$ pada $-30\,{}^\circ\text{C}$) dan mempertahankan KV100 antara $9{,}3$–$12{,}49\,\text{cSt}$ pada suhu kerja $100\,{}^\circ\text{C}$. Latihan: bedakan <code>SAE 5W-30</code> vs <code>SAE 10W-30</code> ketika beroperasi pada suhu kerja stabil $100\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup standar oli roda gigi/transmisi SAE J306. Rujukan: SAE J300 (2024).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan viskositas terhadap FMEP Buku 17 Bab 6D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap angka <code>0W</code> terlalu encer untuk daerah tropis sehingga harus mengganti ke <code>20W-50</code> padahal mesin dirancang untuk <code>0W-20</code>.</p>
  </details>

  <details>
  <summary><h3>B. Viskositas HTHS (150 °C) dan perlindungan bantalan beban tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan parameter <em>High-Temperature High-Shear</em> (HTHS) pada kondisi celah bantalan panas berkecepatan geser tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan dua oli sama-sama <code>SAE 40</code> bisa memiliki batas HTHS berbeda (<code>2,9</code> vs <code>3,7 cP</code>).</p>
  <h4>Poin bahasan</h4><p>Pengujian HTHS pada $150\,{}^\circ\text{C}$ dan laju geser $10^6\,\text{s}^{-1}$ (ASTM D4683); batas minimum HTHS untuk SAE 20 (<code>2,6 cP</code>), SAE 30 (<code>2,9 cP</code>), <code>0W-40/5W-40/10W-40</code> (<code>3,5 cP</code> pada pembaruan J300 / catatan spesifikasi <code>2,9</code> pada klasifikasi dasar lama vs <code>3,7 cP</code> untuk <code>15W-40/20W-40</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Secara umum dalam SAE J300, viskositas HTHS minimal menjamin lapisan hidrodinamik tidak pecah pada <em>journal bearing</em> berbeban tinggi meskipun polimer <em>VII</em> mengalami <em>temporary shear thinning</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa spesifikasi HTHS minimum dari pabrikan kendaraan (khususnya mesin Eropa/turbo) sebelum beralih ke oli <em>fuel-economy</em> encer.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin modern <em>ultra-low viscosity</em> (<code>0W-8</code>/<code>0W-12</code>/<code>0W-16</code>) hanya aman memakai oli ber-HTHS rendah karena celah bantalan dan lapisan permukaannya memang didesain khusus untuk beban tersebut. Latihan: sebutkan risiko memakai oli ber-HTHS rendah pada mesin balap tua ber-celah lebar.</p>
  <h4>Batas Cakupan</h4><p>Rincian struktur polimer <em>Viscosity Index Improver</em> dibahas di Tribologi. Rujukan: SAE J300 (2024).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9A.</p>
  <h4>Kesalahan umum</h4><p>Memilih oli hanya dari label <code>KV100</code> tanpa mempedulikan syarat HTHS pabrikan.</p>
  </details>

  <details>
  <summary><h3>C. Kategori mutu kinerja API bensin: dari SN, SP (2020) hingga SQ (2025)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan spesifikasi mutu aditif dan proteksi keausan pada standar API terbaru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih kategori API yang kompatibel dan mengetahui keunggulan API SQ (2025) dibanding SP dan SN.</p>
  <h4>Poin bahasan</h4><p>API SN (lama); API SP (Mei 2020): proteksi <em>low-speed pre-ignition</em> (LSPI) pada mesin TGDI, perlindungan rantai keteng (<em>timing chain</em>); API SQ (Maret 2025, bersama ILSAC GF-7): proteksi LSPI penuh sepanjang umur pakai oli (<em>aged-oil</em>), batas abu lebih ketat untuk GPF, validasi grade <code>0W-8</code>/<code>0W-12</code>, dan efisiensi bahan bakar lebih baik.</p>
  <h4>Definisi &amp; notasi</h4><p>Sifat <em>backward compatibility</em>: kategori API lebih baru umumnya dapat menggantikan kategori sebelumnya (SQ $\to$ SP $\to$ SN) asalkan grade SAE dan persetujuan OEM cocok.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan logo donat API pada kemasan dengan manual kendaraan -> verifikasi grade SAE + kategori API + klaim <em>Resource Conserving</em> (bila disyaratkan ILSAC).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin <em>turbocharged direct injection</em> (TGDI) modern sangat disarankan memakai minimal API SP (2020) atau API SQ (2025) untuk mencegah kerusakan piston akibat detonasi dini LSPI. Latihan: sebutkan dua peningkatan utama API SQ (2025) dibanding API SP (2020).</p>
  <h4>Batas Cakupan</h4><p>Selalu ikuti buku manual kendaraan dan verifikasi lisensi resmi API EOLCS. Rujukan: API Motor Oil Guide (2025).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas oli ke pencegahan keausan dan deposit ruang bakar.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua oli bermerek sama pasti memiliki perlindungan LSPI meskipun labelnya masih API SL/SM.</p>
  </details>

  <details>
  <summary><h3>D. Kategori oli mesin diesel tugas berat (API CK-4)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tuntutan khas oli mesin diesel dibanding oli bensin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin diesel membutuhkan pengendalian jelaga (<em>soot</em>), TBN, dan kompatibilitas <em>aftertreatment</em>.</p>
  <h4>Poin bahasan</h4><p>Tantangan diesel: jelaga tinggi mengentalkan oli, asam sulfat/oksida, beban kontak tinggi, dan perlindungan DPF/SCR; standar API CK-4 (tahan oksidasi, <em>shear stability</em>, dispersansi jelaga).</p>
  <h4>Definisi &amp; notasi</h4><p>Oli diesel tugas berat umumnya diberi label kelas <code>C</code> (<em>Commercial</em>), mis. <code>CK-4</code> (kompatibel mundur menggantikan <code>CJ-4</code>/<code>CI-4</code>), sedangkan bensin diberi kelas <code>S</code> (<em>Service</em>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jangan menukar oli khusus bensin berkadar abu/dispersan rendah ke mesin diesel tugas berat; periksa pula kompatibilitas <em>low-SAPS</em> jika ada DPF.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada armada truk diesel dengan DPF, memakai oli API CK-4 menjaga jumlah abu sulfat rendah agar filter partikulat DPF tidak cepat tersumbat dibandingkan memakai oli diesel lama tinggi abu. Latihan: sebutkan perbedaan makna huruf depan <code>S</code> dan <code>C</code> pada kode API.</p>
  <h4>Batas Cakupan</h4><p>Standar diesel khusus kendaraan Eropa (ACEA E-series) hanya disinggung sebatas konteks. Rujukan: API CK-4 Guide; Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9C untuk cakupan mesin bensin & diesel.</p>
  <h4>Kesalahan umum</h4><p>Mengisi mesin truk diesel ber-DPF dengan oli API generasi lama tinggi abu sulfat hanya karena harganya lebih murah.</p>
  </details>

  <details>
  <summary><h3>E. Komparasi oli mineral, semi-sintetik, dan full synthetic</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak jenis <em>base oil</em> terhadap stabilitas termal, volatilitas penguapan, dan sifat alir dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi kapan oli sintetik penuh memberikan manfaat teknis nyata bagi mesin.</p>
  <h4>Poin bahasan</h4><p><em>Base oil</em> grup I–III (mineral/hydrocracked) vs grup IV (PAO) dan V (ester); indeks viskositas (VI) lebih tinggi pada sintetik; ketahanan oksidasi suhu tinggi & <em>NOACK volatility</em> lebih rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Makin tinggi <em>Viscosity Index</em> (VI), makin kecil perubahan kekentalan oli dari suhu dingin ke suhu panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mesin <em>turbo</em> panas, interval ganti panjang, atau iklim ekstrem, prioritaskan <em>full synthetic</em> sesuai standar API/OEM.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin <em>turbo</em> modern mengalami paparan suhu ekstrem di bantalan turbin: oli <em>full synthetic</em> jauh lebih tahan terhadap oksidasi dan <em>coking</em> dibanding oli mineral murni pada suhu tinggi. Latihan: sebutkan satu kondisi operasi di mana oli mineral berkualitas tinggi tetap memadai.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi detail Grup I–V API base stock merupakan materi Tribologi. Rujukan: SAE J300 (2024).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan interval ganti oli di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap oli berlabel <em>synthetic</em> dapat dipakai melampaui batas kilometer pabrikan tanpa batas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Interval Ganti Oli, Degradasi Termal, dan Kondisi Kerja Berat</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas dasar teknis penentuan interval ganti oli, faktor <em>severe service</em> yang memotong umur oli hingga separuh, serta pengamatan tanda awal degradasi.</p>

  <details>
  <summary><h3>A. Mekanisme penuaan oli: oksidasi, penipisan TBN, dan shear</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tiga jalur utama penurunan mutu oli meskipun volume oli di karter tampak masih penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan oli tetap wajib diganti walaupun tidak habis terbakar.</p>
  <h4>Poin bahasan</h4><p>Oksidasi termal (mengentalkan & membentuk <em>varnish/sludge</em>); penurunan <em>Total Base Number</em> (TBN) akibat netralisasi asam; <em>mechanical shear</em> polimer <em>VII</em> (menurunkan viskositas grade atas).</p>
  <h4>Definisi &amp; notasi</h4><p>Sebagai indikasi pemantauan umum, oli sering dinilai perlu diganti bila TBN turun mendekati separuh nilai awal atau nilai TAN melampaui TBN.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ganti oli berdasarkan kombinasi waktu (mis. 6–12 bulan) <strong>atau</strong> jarak tempuh/jam operasi — mana yang tercapai lebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil yang jarang dipakai tetapi berumur 18 bulan sejak ganti oli terakhir tetap mengalami penuaan oksidasi dan kondensasi air di karter sehingga oli wajib diganti walau baru menempuh $2{.}000\,\text{km}$. Latihan: sebutkan penyebab fisik <em>permanent shear thinning</em> pada oli <em>multi-grade</em>.</p>
  <h4>Batas Cakupan</h4><p>Pengujian TBN/TAN laboratorium dibahas pada rumpun Perawatan/Tribologi. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan standar API/SAE dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menunggu level <em>dipstick</em> berkurang habis lalu sekadar menambah oli baru (<em>top-up</em>) tanpa menguras kontaminan dan asam.</p>
  </details>

  <details>
  <summary><h3>B. Definisi kondisi kerja berat (severe service) dan pemotongan interval</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi pola pemakaian nyata yang mempercepat degradasi oli di iklim tropis/perkotaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyesuaikan interval ganti oli antara <em>normal service</em> dan <em>severe service</em>.</p>
  <h4>Poin bahasan</h4><p>Kriteria <em>severe service</em>: macet berkepanjangan (<em>stop-and-go</em>, jam operasi mesin tinggi dibanding km kecil!); perjalanan pendek $< 8\,\text{km}$; lingkungan berdebu/panas; menarik beban berat (<em>towing</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan umum pabrikan: kondisi <em>severe service</em> memotong interval ganti oli sebesar $30\%$–$50\%$ (mis. dari $10{.}000\,\text{km}$ menjadi $5{.}000$–$7{.}500\,\text{km}$ atau tiap 6 bulan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio jam mesin hidup terhadap jarak tempuh -> jika kecepatan rata-rata harian $< 25\,\text{km/h}$ (macet kota), gunakan jadwal <em>severe service</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan di kemacetan Jakarta menempuh $10{.}000\,\text{km}$ dengan kecepatan rata-rata $20\,\text{km/h}$ = <strong>$500$ jam operasi mesin</strong>! Bandingkan dengan perjalanan tol rata-rata $80\,\text{km/h}$ = hanya <strong>$125$ jam</strong> ($4\times$ lebih ringan!). Latihan: hitung jam kerja mesin untuk $7{.}500\,\text{km}$ pada kecepatan rata-rata $25\,\text{km/h}$.</p>
  <h4>Batas Cakupan</h4><p>Rujukan pasti tetap mengikuti buku pedoman servis pemilik kendaraan. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Relevan langsung dengan kontaminan perjalanan pendek Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Memakai patokan interval maksimal $15{.}000\,\text{km}$ pada kendaraan harian yang selalu terjebak macet perkotaan.</p>
  </details>

  <details>
  <summary><h3>C. Inspeksi visual level dan kondisi oli melalui dipstick</h3></summary>
  <p><strong>Catatan:</strong> Melatih prosedur pemeriksaan level oli yang benar dan membaca tanda bahaya awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan warna oli normal (gelap karena dispersan jelaga) dari tanda kerusakan serius.</p>
  <h4>Poin bahasan</h4><p>Prosedur parkir datar & tunggu $5$ menit sesudah mesin mati; perbedaan level <em>overfill</em>, normal, dan <em>underfill</em>; pembacaan kilau logam (<em>metal flakes</em>), emulsi susu, atau bau bensin tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak antara tanda MIN dan MAX pada <em>dipstick</em> mobil penumpang umumnya mewakili sekitar $0{,}8$–$1{,}2\,\text{L}$ oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cabut <em>dipstick</em> -> lap bersih -> masukkan penuh -> cabut dan baca level di kedua sisi -> cium bau & rasakan kekentalan secara cepat (hati-hati panas).</p>
  <h4>Contoh &amp; latihan</h4><p>Oli mesin diesel baru sering langsung menghitam setelah $200\,\text{km}$ bukan karena rusak, melainkan karena dispersan bekerja baik menahan jelaga halus tersuspensi agar tidak mengendap! Latihan: sebutkan tindakan tepat jika level oli di <em>dipstick</em> justru naik melebihi batas MAX diiringi bau bensin menyengat.</p>
  <h4>Batas Cakupan</h4><p>Inspeksi visual bukan pengganti uji laboratorium untuk keausan mikro. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan tanda emulsi susu dengan diagnosis <em>head gasket</em> di Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Langsung menganggap oli yang berubah warna cokelat gelap/hitam sudah pasti rusak dan harus dikuras minggu itu juga.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh suhu oli terhadap umur pakai (aturan oksidasi Arrhenius)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif-kuantitatif bahwa kenaikan suhu oli ekstrem memperpendek umur pakai oli secara eksponensial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami pentingnya menjaga suhu puncak karter di bawah batas aman ($< 115$–$125\,{}^\circ\text{C}$ untuk operasional kontinyu).</p>
  <h4>Poin bahasan</h4><p>Kaidah praktis oksidasi termal (pendekatan laju reaksi Arrhenius): setiap kenaikan suhu berkelanjutan $+10\,{}^\circ\text{C}$ di atas batas oksidasi dapat menggandakan laju penuaan oli (memotong umur oksidasi sekitar separuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Hubungan konseptual: $\text{Umur}_{\text{relatif}} \approx 2^{-(T - T_0)/10}$ di zona suhu tinggi ($T > 100\,{}^\circ\text{C}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau suhu oli pada aplikasi beban berat/<em>track day</em> -> pasang atau tingkatkan kapasitas <em>oil cooler</em> bila suhu oli sering menembus $125$–$130\,{}^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika oli stabil beroperasi pada $105\,{}^\circ\text{C}$ selama $10{.}000\,\text{km}$, maka apabila mesin terus dipacu hingga suhu oli bertahan di $125\,{}^\circ\text{C}$ ($+20\,{}^\circ\text{C}$), laju oksidasi meningkat sekitar $2^2 = 4\times$ lipat sehingga masa pakai aman anjlok drastis! Latihan: hitung rasio laju penuaan teoretis untuk kenaikan dari $105\,{}^\circ\text{C}$ ke $115\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Faktor numerik eksak bergantung jenis <em>base oil</em> dan paket antioksidan. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pendingin oli Bab 4E dengan interval ganti oli.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu oli $140\,{}^\circ\text{C}$ tidak berbahaya selama jarum suhu air pendingin masih di tengah.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan jadwal perawatan terpadu pendingin dan pelumas</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel ringkas pengecekan rutin cairan pendingin, tutup radiator, selang, oli, dan filter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki daftar perawatan preventif praktis untuk menjaga keandalan termal mesin.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan mingguan/bulanan (level <em>coolant</em> di tangki cadangan, level oli, kondisi visual sabuk & selang); jadwal penggantian oli & filter (5.000–10.000 km); penggantian <em>coolant</em> berkala (umumnya 40.000–100.000 km sesuai tipe OAT/IAT).</p>
  <h4>Definisi &amp; notasi</h4><p>Biaya perawatan preventif cairan jauh lebih kecil dibanding biaya perbaikan <em>overheat</em> atau <em>seizure</em> bantalan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Simpan buku log tanggal, kilometer, spesifikasi SAE/API, dan merek cairan yang dipakai pada setiap servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencatat penggantian <em>coolant</em> OAT dan inspeksi sabuk pompa air setiap servis besar mencegah kegagalan mendadak selang pecah di perjalanan jauh. Latihan: buat jadwal pemeriksaan 4 item untuk kendaraan harian yang menempuh $15{.}000\,\text{km/tahun}$ di kota padat.</p>
  <h4>Batas Cakupan</h4><p>Ikuti selalu interval resmi pabrikan kendaraan. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian pelumasan (Bab 7–10) menuju analisis pengaruh temperatur pada kinerja dan emisi di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan masa pakai cairan pendingin dengan anggapan <em>coolant</em> tidak pernah basi selamanya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pengaruh Temperatur Mesin terhadap Kinerja dan Emisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini menutup Buku 18 dengan mengaitkan kembali seluruh materi pendinginan dan pelumasan terhadap parameter kinerja Buku 17 ($\eta_v, \text{FMEP}, ext{BSFC}, ext{knock}$) dan emisi gas buang.</p>

  <details>
  <summary><h3>A. Pengaruh temperatur terhadap efisiensi volumetrik dan daya rem</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi penurunan massa udara masuk dan daya puncak saat temperatur kerja ruang bakar dan <em>manifold</em> meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin menghasilkan daya puncak lebih besar pada suhu kepala silinder terkendali.</p>
  <h4>Poin bahasan</h4><p>Kenaikan suhu <em>manifold</em> & katup masuk memanaskan udara -> kerapatan $\rho_{a,i}$ turun -> $\eta_v$ dan $\text{BMEP}$ ikut turun; hubungan kembali ke Buku 17 Bab 10C.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk kenaikan suhu udara masuk rata-rata dari $300\,\text{K}$ menjadi $330\,\text{K}$, potensi penurunan daya sekitar $1 - 300/330 = 9{,}1\%$ (atau $\approx 4{,}6\%$ pada aproksimasi akar $\sqrt{T_1/T_2}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi data suhu udara masuk (<em>IAT</em>) bersamaan dengan suhu <em>coolant</em> (<em>ECT</em>) saat mengamati penurunan tenaga di cuaca terik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kemacetan siang hari, ruang mesin mengalami <em>heat soak</em>: suhu <em>intake</em> naik $25\,{}^\circ\text{C}$ sehingga respon torsi bawah terasa sedikit lebih berat sampai udara segar mengalir lagi di kecepatan tinggi. Latihan: hitung rasio perubahan daya aproksimasi akar bila <em>IAT</em> naik dari $25\,{}^\circ\text{C}$ ke $65\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengaruh termal cairan/udara mesin; desain <em>intercooler</em> dibahas terpisah. Rujukan: Heywood (2018), bab 6 & bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Buku 18 ke Buku 17 Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan suhu air pendingin ke $60\,{}^\circ\text{C}$ untuk mengejar sedikit $\eta_v$ tanpa menyadari kenaikan besar FMEP.</p>
  </details>

  <details>
  <summary><h3>B. Trade-off temperatur tinggi: gesek turun vs risiko knock naik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurva optimum temperatur kerja yang menyeimbangkan efisiensi mekanik dan ketahanan ketukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merasionalkan strategi suhu ganda pada mesin modern (termostat peta elektronik).</p>
  <h4>Poin bahasan</h4><p>Suhu naik $\to$ oli lebih encer $\to$ FMEP turun & $\eta_m$ naik (hemat BBM di beban ringan); suhu naik $\to$ dinding panas $\to$ risiko <em>knock</em> naik & pengapian dimundurkan (rugi torsi di beban penuh).</p>
  <h4>Definisi &amp; notasi</h4><p>Titik keseimbangan umum: beban ringan $100$–$108\,{}^\circ\text{C}$; beban penuh $85$–$92\,{}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi mode beban dominan mesin -> pantau apakah <em>knock sensor</em> aktif memundurkan <em>timing</em> saat suhu pendingin naik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika temperatur pendingin naik dari $90\,{}^\circ\text{C}$ ke $105\,{}^\circ\text{C}$ pada beban ringan, viskositas oli turun sehingga rugi gesek berkurang sekitar beberapa persen. Namun pada WOT, suhu $105\,{}^\circ\text{C}$ dapat memaksa ECU memundurkan <em>spark advance</em> $4^\circ$, memangkas torsi! Latihan: kaitkan trade-off ini dengan cara kerja termostat elektronik di Bab 6B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia kinetika nyala <em>end-gas</em>. Rujukan: Heywood (2018), bab 9 & bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Buku 17 Bab 6D (FMEP) dan Bab 13C (<em>knock</em>).</p>
  <h4>Kesalahan umum</h4><p>Menganggap hanya satu angka temperatur konstan ($80\,{}^\circ\text{C}$) yang optimal untuk seluruh rezim beban.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh temperatur mesin terhadap emisi CO, HC, dan NOx</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perubahan pembentukan polutan utama saat mesin dingin dibandingkan saat panas berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin dingin menghasilkan emisi HC/CO tinggi dan mesin terlalu panas menaikkan NOx.</p>
  <h4>Poin bahasan</h4><p>Mesin dingin: pengayaan bahan bakar (<em>cold enrichment</em>) & <em>flame quenching</em> di dinding dingin $\to$ HC dan CO tinggi; mesin terlalu panas: suhu puncak ruang bakar naik $\to$ pembentukan NOx termal (<em>Zeldovich</em>) melonjak tajam.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembentukan NOx termal sangat sensitif terhadap suhu puncak pembakaran (meningkat pesat di atas $\sim 1{.}800\,\text{K}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan termostat bekerja normal agar mesin cepat keluar dari fase dingin (menekan HC/CO) namun tidak <em>overheat</em> (menekan NOx).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kendaraan dengan termostat macet terbuka (suhu tertahan di $65\,{}^\circ\text{C}$), ECU terus mengira mesin belum mencapai suhu kerja penuh dan mempertahankan campuran agak kaya, memicu konsumsi boros dan emisi CO/HC melonjak. Latihan: sebutkan dampak penumpukan kerak di radiator terhadap kecenderungan emisi NOx di tanjakan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia konverter katalitik tiga arah penuh. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan sistem pendingin ke kepatuhan emisi lingkungan.</p>
  <h4>Kesalahan umum</h4><p>Mengira melepas termostat tidak berdampak pada pembacaan emisi gas buang kendaraan.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa 10 butir audit sistem pendingin dan pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan panduan inspeksi terstruktur untuk memverifikasi kesehatan termal mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengaudit sistem pendingin dan pelumasan secara menyeluruh dalam satu lembar kerja.</p>
  <h4>Poin bahasan</h4><p>10 butir: (1) level & jenis <em>coolant</em> 50/50 bebas kerak; (2) tekanan tutup radiator sesuai spesifikasi; (3) kebersihan sirip radiator & celah <em>condenser</em>; (4) keutuhan <em>fan shroud</em> & kerja kipas/PWM; (5) fungsi termostat ($T_{\text{start}}$); (6) bebas bocor/gelembung <em>head gasket</em>; (7) level oli di antara MIN–MAX; (8) kesesuaian grade SAE J300 & API (SP/SQ/CK-4); (9) tekanan oli <em>hot idle</em> & <em>3.000 rpm</em>; (10) catatan jadwal ganti sesuai <em>severe service</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap butir diberi status LULUS / PERBAIKI dengan data ukur ringkas (suhu, tekanan, tanggal).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan audit butir 1–10 saat penerimaan mesin bekas, persiapan perjalanan berat, atau evaluasi pasca-<em>overheat</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Audit cepat pada mobil yang sering panas menemukan dua cacat sekaligus: <em>fan shroud</em> hilang (Butir 4) dan tutup radiator bocor di $0{,}4\,\text{bar}$ (Butir 2). Perbaikan kedua item murah tersebut langsung menormalkan suhu tanpa perlu mengganti radiator! Latihan: jalankan audit butir 1–5 pada sistem pendingin kendaraan terdekat.</p>
  <h4>Batas Cakupan</h4><p>Selalu utamakan prosedur keselamatan (mesin dingin, APD mata/tangan). Rujukan: Heywood (2018); SAE J300 (2024).</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 18 sebagai panduan kendali mutu praktis.</p>
  <h4>Kesalahan umum</h4><p>Melakukan perbaikan satu per satu secara acak (<em>parts cannon</em>) tanpa menjalankan daftar periksa sistematis.</p>
  </details>

  <details>
  <summary><h3>E. Studi kasus terpadu: evaluasi panas dan pelumasan mesin 100 kW</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan perhitungan beban pendingin, debit air, aliran udara, dan pemilihan oli dalam satu contoh utuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merangkai seluruh rumus Buku 18 untuk memverifikasi kecukupan sistem termal mesin.</p>
  <h4>Poin bahasan</h4><p>Input: mesin bensin <em>turbo</em> $100\,\text{kW}$, $\eta_{f,b} = 32\%$, fraksi pendingin $24\%$, oli $6\%$; <em>coolant</em> 50/50 ($c_p = 3{,}55, \rho = 1{.}050$), $\Delta T_c = 10\,{}^\circ\text{C}$, udara $\Delta T_a = 28\,{}^\circ\text{C}$, $c_{p,a}=1{,}005, \rho_a=1{,}15$; oli <code>SAE 5W-30 API SQ</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Hitung: $\dot{Q}_{\text{in}} = 100/0{,}32 = 312{,}5\,\text{kW}$; $\dot{Q}_w = 75{,}0\,\text{kW}$; $\dot{Q}_{\text{oil}} = 18{,}75\,\text{kW}$; $\dot{m}_c = 75/(3{,}55 \times 10) = 2{,}11\,\text{kg/s}$ ($120{,}7\,\text{L/min}$); $\dot{m}_a = 75/(1{,}005 \times 28) = 2{,}665\,\text{kg/s}$ ($2{,}32\,\text{m}^3/\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi seluruh angka -> periksa kecukupan <em>oil cooler</em> tambahan untuk $\dot{Q}_{\text{oil}} = 18{,}75\,\text{kW}$ -> tetapkan spesifikasi <code>SAE 5W-30 API SQ</code> (2025) untuk proteksi LSPI mesin <em>turbo</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beban puncak terus-menerus, kebutuhan aliran udara radiator $2{,}32\,\text{m}^3/\text{s}$ menunjukkan mengapa <em>fan shroud</em> rapat dan celah <em>condenser</em> bersih sangat krusial di iklim tropis. Latihan: hitung laju alir oli minimum ($\text{L/min}$) bila $\Delta T_{\text{oil}} = 18\,{}^\circ\text{C}$ ($c_p = 2{,}1, \rho = 850$).</p>
  <h4>Batas Cakupan</h4><p>Contoh dibatasi pada estimasi rekayasa sistem, bukan perancangan CAD rinci. Rujukan: Heywood (2018); SAE J300 (2024); API (2025).</p>
  <h4>Keterkaitan</h4><p>Sintesis penuh Buku 18 dan penghubung ke Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Merancang kapasitas radiator hanya dari daya rem ($100\,\text{kW}$) tanpa membagi efisiensi termal dan menghitung panas masuk.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Gejala Kerusakan Spesifik dan Pemeliharaan Pompa Oli & Coolant</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan tanda awal keausan komponen aktif sistem sirkulasi (pompa air, pompa oli, <em>seal</em>, dan sabuk penggerak) sebelum terjadi kerusakan mendadak.</p>

  <details>
  <summary><h3>A. Identifikasi keausan bearing dan mechanical seal pompa air</h3></summary>
  <p><strong>Catatan:</strong> Membedakan rembesan <em>weep hole</em> normal sesaat dari kegagalan permanen <em>mechanical seal</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala pompa air yang harus segera diganti.</p>
  <h4>Poin bahasan</h4><p>Bunyi gemeretak <em>bearing</em>; goyang radial puli; jejak kerak warna <em>coolant</em> di <em>weep hole</em>; kebocoran cairan saat mesin mati/panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergerakan bebas radial puli pompa air seharusnya mendekati nol ($< 0{,}1\,\text{mm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bunyi pakai stetoskop mekanik (jauhi sabuk!) -> periksa jejak kristal <em>coolant</em> di sekitar <em>weep hole</em> -> ganti pompa bila bocor kontinu.</p>
  <h4>Contoh &amp; latihan</h4><p>Kerak merah muda sepanjang $10\,\text{mm}$ di bawah <em>weep hole</em> disertai berkurangnya tangki ekspansi $100\,\text{mL}$ tiap minggu menunjukkan kegagalan <em>seal</em> pompa air. Latihan: sebutkan dua penyebab kerusakan prematur <em>mechanical seal</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan <em>silicon-carbide seal</em>. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi diagnosis kebocoran Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Menutup lubang <em>weep hole</em> dengan lem <em>silicone</em> agar cairan berhenti menetes.</p>
  </details>

  <details>
  <summary><h3>B. Ketegangan sabuk penggerak (serpentine belt) dan risiko slip</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak sabuk kendor terhadap putaran pompa air, kipas mekanik, dan alternator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan sabuk retak/berdecit dapat memicu <em>overheating</em> mendadak.</p>
  <h4>Poin bahasan</h4><p>Tipe <em>auto-tensioner</em> vs penyetelan manual; bunyi <em>squeal</em> saat beban AC naik; retak melintang pada alur V/ribbed.</p>
  <h4>Definisi &amp; notasi</h4><p>Slip sabuk sebesar $20\%$ menurunkan debit pompa air $20\%$ dan menaikkan $\Delta T_c$ sekitar $25\%$ pada beban panas tetap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa indikator keausan <em>tensioner</em> -> inspeksi alur sabuk -> ganti sabuk setiap interval preventif (umumnya $60{.}000$–$100{.}000\,\text{km}$).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pompa air digerakkan <em>timing belt</em>, jadwal penggantian pompa air disarankan disamakan dengan penggantian <em>timing belt</em> demi efisiensi biaya bongkar dan keamanan mesin. Latihan: hitung kenaikan $\Delta T_c$ dari $8\,{}^\circ\text{C}$ bila debit pompa turun $20\%$.</p>
  <h4>Batas Cakupan</h4><p>Desain panjang sabuk dan profil gigi berada di Elemen Mesin. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pompa air Bab 2B.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan cairan pelumas ke permukaan sabuk untuk menghilangkan bunyi berdecit.</p>
  </details>

  <details>
  <summary><h3>C. Diagnosis selang radiator: menggembung, keras, dan retak dalam</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan prosedur inspeksi fisik selang karet pendingin agar tidak pecah di jalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan selang sehat dari selang yang telah mengalami degradasi panas dan oli.</p>
  <h4>Poin bahasan</h4><p>Selang atas (paling panas, paling cepat getas); gejala <em>soft/spongy</em> (lapisan benang dalam putus), menggelembung (<em>ballooning</em>), retak dekat klem, atau keras seperti plastik.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekan perlahan selang saat mesin <strong>dingin</strong>: selang sehat terasa kenyal seragam tanpa bunyi retakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Inspeksi seluruh selang (atas, bawah, <em>bypass</em>, dan <em>heater</em>) -> periksa kebocoran minyak di atas selang yang melunakkan karet -> ganti klem pegas lemah.</p>
  <h4>Contoh &amp; latihan</h4><p>Rembesan oli dari tutup klep yang menetes terus ke selang radiator membuat karet EPDM melunak dan melembung hingga pecah saat tekanan mencapai $1{,}1\,\text{bar}$. Latihan: sebutkan perbedaan keunggulan klem pegas konstan vs klem sekrup biasa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia vulkanisasi karet EPDM. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5C (uji kebocoran).</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti selang atas yang pecah tanpa memeriksa selang bawah dan selang <em>heater</em> yang berumur sama.</p>
  </details>

  <details>
  <summary><h3>D. Deteksi dini masalah tekanan dan saringan isap pompa oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak tersumbatnya <em>oil pickup strainer</em> oleh serpihan <em>sludge</em> atau sisa <em>sealant</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala pompa oli 'tercekik' (<em>cavitation/starvation</em>) di RPM tinggi.</p>
  <h4>Poin bahasan</h4><p>Penyebab tersumbat: <em>sealant</em> RTV berlebih saat merakit karter, <em>sludge</em> akibat telat ganti oli, serpihan <em>timing chain guide</em>; gejala tekanan normal di <em>idle</em> lalu turun tajam di RPM tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi hisap di sisi isap pompa tidak boleh melampaui batas tekanan uap/udara terlarut oli.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>RTV sealant</em> secukupnya saja saat memasang karter -> bersihkan saringan kasa <em>pickup</em> bila membuka karter -> pantau tekanan di berbagai RPM.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin yang pernah ditunda ganti oli terlalu lama, <em>sludge</em> menempel pada kasa <em>pickup</em>: saat RPM naik ke $4{.}000\,\text{rpm}$, pompa tak mampu menyedot cukup oli sehingga tekanan justru jatuh dari $3{,}0$ ke $1{,}2\,\text{bar}$! Latihan: jelaskan alasan tekanan turun saat RPM justru naik pada kasus <em>strainer</em> buntu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan geometri pompa <em>variable vane</em>. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7C–D.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan lem silikon RTV terlalu tebal pada sambungan karter hingga kelebihannya lepas masuk ke karter oli.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan tanda bahaya cepat yang menuntut henti operasi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun daftar 4 kondisi kritis sistem pendingin/pelumas di mana mesin wajib segera dimatikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengambil keputusan henti darurat secara tegas untuk menghindari kerusakan blok total.</p>
  <h4>Poin bahasan</h4><p>1) Lampu/indikator tekanan oli menyala saat mesin hidup; 2) jarum suhu pendingin masuk zona merah/mendidih; 3) asap putih manis tebal disertai mesin pincang; 4) bunyi ketukan logam tajam dari area bawah blok (<em>rod knock</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Berhenti $1$ menit lebih awal dapat menyelamatkan komponen senilai puluhan kali biaya derek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Edukasi operator/pengemudi untuk selalu mengecek lampu peringatan dashboard dan menghentikan mesin tanpa memaksa 'sampai bengkel'.</p>
  <h4>Contoh &amp; latihan</h4><p>Memaksa berkendara sejauh $5\,\text{km}$ dengan lampu tekanan oli merah menyala hampir pasti menghancurkan bantalan utama dan menggores poros engkol. Latihan: bedakan tindakan darurat untuk lampu suhu kuning/merah vs lampu tekanan oli merah.</p>
  <h4>Batas Cakupan</h4><p>Prosedur keselamatan operasional umum. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan gigi agar RPM naik saat lampu tekanan oli menyala dengan harapan tekanan kembali normal.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Pemanasan Oli, Cold-Start Flow, dan Proteksi Keausan Awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah fase paling rentan bagi umur mesin, yaitu detik-detik pertama sejak kunci kontak diputar dalam keadaan dingin hingga oli mencapai seluruh bantalan atas.</p>

  <details>
  <summary><h3>A. Mengapa sebagian besar keausan mesin terjadi saat cold start</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketidakhadiran film hidrodinamik penuh ketika mesin baru dinyalakan setelah diam semalaman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan oli encer suhu rendah (<code>0W</code>/<code>5W</code>) dan ADBV sangat penting.</p>
  <h4>Poin bahasan</h4><p>Lapisan batas (<em>boundary lubrication</em>) pada <em>cam lobe</em> dan dinding silinder; waktu tempuh oli dari karter ke kepala silinder; kondensasi uap air dan bahan bakar yang mengikis lapisan oli dinding silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Selama detik-detik awal start, koefisien gesek kontak batas ($\sim 0{,}08$–$0{,}15$) sepuluh hingga seratus kali lebih tinggi dibanding hidrodinamik ($\sim 0{,}001$–$0{,}005$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari memacu RPM tinggi selama $30$–$60$ detik pertama -> berkendara perlahan beban ringan hingga jarum suhu stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin dengan oli terlalu kental <code>20W-50</code> di udara $5\,{}^\circ\text{C}$ membutuhkan waktu beberapa detik lebih lama untuk melumasi poros <em>camshaft</em> dibanding <code>5W-30</code>, melipatgandakan keausan awal. Latihan: hitung perbandingan batas viskositas CCS <code>0W</code> vs <code>15W</code> menurut SAE J300.</p>
  <h4>Batas Cakupan</h4><p>Rincian mekanisme keausan adhesif/abrasif dibahas di Tribologi. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ADBV (Bab 8C) dan SAE <code>W</code> (Bab 9A).</p>
  <h4>Kesalahan umum</h4><p>Langsung menginjak pedal gas tinggi segera sesudah menyalakan mesin di pagi hari.</p>
  </details>

  <details>
  <summary><h3>B. Peran penukar panas oil-to-coolant (modine cooler)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara <em>plate cooler</em> yang menyatu dengan pangkal filter oli mempercepat pemanasan oli sekaligus menstabilkan suhu puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan oli dan cairan pendingin saling bertukar panas secara efektif.</p>
  <h4>Poin bahasan</h4><p>Fase dingin: <em>coolant</em> yang memanas lebih cepat menghangatkan oli (turunkan FMEP lebih cepat); fase beban berat: <em>coolant</em> ($\sim 90\,{}^\circ\text{C}$) mendinginkan oli ($\sim 115\,{}^\circ\text{C}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pindah panas: $\dot{Q} = UA_{\text{mod}} \cdot \Delta T_{\text{rata-rata}}$. Karena kedua sisi cair, nilai $U$ sangat tinggi sehingga ukuran unit sangat kompak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Waspadai kebocoran sekat internal <em>oil-to-coolant cooler</em>: gejalanya identik dengan <em>head gasket</em> bocor (oli masuk ke radiator!).</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak kasus 'oli di dalam tangki air radiator' ternyata berasal dari <em>seal</em> atau pelat <em>oil cooler</em> bocor, bukan <em>head gasket</em> jebol — periksa <em>oil cooler</em> terlebih dahulu! Latihan: jelaskan arah aliran panas pada <em>modine cooler</em> saat menit ke-3 vs menit ke-30 perjalanan.</p>
  <h4>Batas Cakupan</h4><p>Desain pelat bergelombang berada di Perpindahan Kalor. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghindari salah diagnosis pada Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar kepala silinder saat menemukan oli bercampur <em>coolant</em> tanpa menguji tekan <em>oil cooler</em>.</p>
  </details>

  <details>
  <summary><h3>C. Risiko kondensasi air dan fuel dilution pada perjalanan pendek</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab level oli bisa meningkat dan berubah warna akibat perjalanan selalu di bawah $10$ menit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami pentingnya sesekali menjalankan mesin hingga suhu penuh ($> 20$ menit).</p>
  <h4>Poin bahasan</h4><p>Saat dingin, campuran bensin diperkaya (<em>cold enrichment</em>) dan sebagian menempel di dinding silinder dingin lalu merembes ke karter; uap air pembakaran ikut mengembun di bawah $100\,{}^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Uap air dan bensin ringan baru menguap efektif keluar lewat sistem PCV ketika suhu oli bertahan di kisaran $85$–$100\,{}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada kendaraan jarak dekat harian, terapkan jadwal ganti oli <em>severe service</em> dan sesekali tempuh perjalanan stabil cukup panjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila $0{,}2\,\text{L}$ bahan bakar tak terbakar mencemari karter berkapasitas $4{,}0\,\text{L}$ ($5\%$ <em>fuel dilution</em>), viskositas <code>SAE 5W-30</code> dapat turun menyerupai <code>SAE 0W-20</code> atau lebih encer! Latihan: sebutkan dua gejala visual <em>fuel dilution</em> pada <em>dipstick</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia <em>PCV oil separator</em>. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8D dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin yang hanya dipakai antar-jemput jarak $2\,\text{km}$ setiap hari termasuk kategori 'pemakaian ringan'.</p>
  </details>

  <details>
  <summary><h3>D. Sistem ventilasi karter (PCV) dan hubungannya dengan umur oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara <em>Positive Crankcase Ventilation</em> menyedot gas <em>blow-by</em>, uap air, dan asam keluar dari karter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami akibat katup PCV macet terhadap tekanan karter, kebocoran <em>seal</em>, dan pembentukan <em>sludge</em>.</p>
  <h4>Poin bahasan</h4><p>Gas <em>blow-by</em> melewati celah ring piston; aliran udara segar tersaring menyapu karter melalui katup PCV menuju <em>intake manifold</em>; gejala PCV tersumbat vs macet terbuka.</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan PCV tertutup menyebabkan tekanan positif karter meningkat -> oli terdorong keluar melalui <em>crankshaft oil seal</em> dan <em>valve cover gasket</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa suara 'kocok' (<em>rattle test</em>) katup PCV mekanik atau uji kevakuman kecil di tutup pengisi oli saat <em>idle</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika katup PCV macet tertutup pada mesin berjarak tempuh tinggi, gas asam <em>blow-by</em> menumpuk di karter, menguras TBN oli dua kali lebih cepat dan membuat <em>seal</em> poros engkol bocor. Latihan: sebutkan gejala mesin <em>idle</em> jika katup PCV justru macet terbuka lebar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan <em>catch can</em> aftermarket. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan pembahasan kontaminan oli Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Menyumbat selang PCV dengan sengaja agar <em>intake manifold</em> tetap bersih tanpa menyediakan jalur ventilasi tekanan pengganti.</p>
  </details>

  <details>
  <summary><h3>E. Strategi pemanasan mesin ideal pada kendaraan harian</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan <em>idle warmup</em> panjang versus berkendara perlahan segera setelah start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menerapkan kebiasaan start yang paling sehat bagi suhu oli, keausan, dan konsumsi bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Mesin injeksi modern: cukup <em>idle</em> $15$–$30$ detik agar tekanan oli stabil penuh -> langsung jalan perlahan (beban & RPM $< 2{.}500$–$3{.}000$) sampai suhu kerja normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada beban ringan, laju panas ke blok & oli bisa $2$–$3\times$ lebih cepat daripada <em>idle</em> diam di tempat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari beban penuh (<em>WOT</em>) dan RPM tinggi sebelum baik jarum suhu pendingin maupun suhu oli mencapai rentang kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Memanaskan mesin <em>idle</em> diam selama 10 menit tiap pagi memboroskan bahan bakar, memperpanjang fase <em>cold enrichment</em>, dan tidak memanaskan oli transmisi sama sekali. Latihan: jelaskan perbedaan kebutuhan pemanasan mesin berkarburator tua vs injeksi elektronik modern.</p>
  <h4>Batas Cakupan</h4><p>Pedoman operasional umum. Rujukan: Heywood (2018), bab 12 & bab 13.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Langsung menyetir penuh gas begitu mesin hidup atau sebaliknya membiarkannya <em>idle</em> diam 15 menit setiap pagi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pendinginan Khusus pada Mesin Turbocharged dan Hybrid</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tantangan manajemen termal tambahan pada dua teknologi populer: mesin <em>turbocharged</em> (suhu ekstrem gas buang) dan mesin <em>hybrid</em> (siklus hidup-mati berulang).</p>

  <details>
  <summary><h3>A. Pendinginan ganda rumah bantalan turbocharger (oli dan air)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan banyak <em>turbocharger</em> bensin modern menggunakan <em>center housing</em> berpendingin cairan sekaligus oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami fungsi <em>thermosiphon</em> air pendingin saat mesin dimatikan.</p>
  <h4>Poin bahasan</h4><p>Suhu gas turbin bensin ($850$–$1{.}000\,{}^\circ\text{C}$); oli melumasi & mendinginkan bantalan; <em>water jacket</em> di <em>CHRA</em> mencegah <em>oil coking</em> pasca-mati lewat efek konveksi alami (<em>thermosiphon</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Arah aliran <em>coolant</em> keluar turbo wajib menanjak ke atas menuju tangki ekspansi agar <em>thermosiphon</em> bekerja tanpa pompa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan saluran balik oli turbo bebas tekukan dan mengalir turun ke karter di atas permukaan level oli agar tidak tersumbat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika saluran balik oli turbo tertekuk atau terendam oli karter, tekanan oli terjebak di rumah bantalan sehingga oli merembes keluar lewat <em>seal</em> ke pipa <em>intake</em> atau <em>downpipe</em> (asap biru!). Latihan: jelaskan peran oli sintetik API SP/SQ pada umur bantalan <em>turbocharger</em>.</p>
  <h4>Batas Cakupan</h4><p>Pemetaan aerodinamika kompresor/turbin di luar cakupan buku ini. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan fenomena <em>heat soak</em> Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Memakai oli mineral lama pada mesin <em>turbo</em> panas dengan interval ganti panjang.</p>
  </details>

  <details>
  <summary><h3>B. Sistem intercooler udara-ke-udara dan udara-ke-cairan</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dua arsitektur pendingin udara <em>boost</em> untuk menjaga suhu udara masuk dan margin <em>knock</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan keunggulan <em>water-to-air intercooler</em> untuk kemasan mesin kompak.</p>
  <h4>Poin bahasan</h4><p><em>Air-to-air</em> (ringan, sederhana, dipasang di bumper depan, jalur pipa panjang); <em>air-to-water</em> (memakai sirkuit pendingin suhu rendah terpisah <em>low-temp radiator</em>, jalur pendek, respons <em>throttle</em> cepat).</p>
  <h4>Definisi &amp; notasi</h4><p>Efektivitas intercooler: $\varepsilon_{IC} = \frac{T_{\text{in}} - T_{\text{out}}}{T_{\text{in}} - T_{\text{ref}}}$ (umumnya $0{,}65$–$0{,}85$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebocoran pipa <em>boost</em> dan kebersihan kisi <em>intercooler</em> -> cek suhu udara keluar <em>intercooler</em> via sensor IAT.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara keluar turbo $T_{\text{in}} = 130\,{}^\circ\text{C}$ pada udara luar $T_{\text{ref}} = 30\,{}^\circ\text{C}$ dengan $\varepsilon_{IC} = 0{,}75$ didinginkan hingga $T_{\text{out}} = 130 - 0{,}75(100) = 55\,{}^\circ\text{C}$ (menaikkan kerapatan udara secara drastis!). Latihan: hitung $T_{\text{out}}$ jika efektivitas turun ke $0{,}55$ akibat sirip tertutup lumpur.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan luas sirip penukar panas di luar cakupan buku ini. Rujukan: Ferguson & Kirkpatrick (2015), bab 8.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 17 Bab 11D dengan sistem pendingin kendaraan.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan <em>air-to-air intercooler</em> di ruang mesin panas tanpa aliran udara luar langsung.</p>
  </details>

  <details>
  <summary><h3>C. Tantangan termal mesin hybrid (siklus start-stop berulang)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa mesin bensin pada mobil <em>hybrid</em> sulit menjaga suhu oli ideal dan membutuhkan API SQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kebutuhan oli ultra-encer <code>0W-8</code>/<code>0W-16</code> dan perlindungan kondensasi pada <em>hybrid</em>.</p>
  <h4>Poin bahasan</h4><p>Mesin pembakaran mati saat meluncur/lambat lalu langsung hidup lagi ke beban sedang; suhu karter oli lebih rendah $\to$ rawan kondensasi air & <em>fuel dilution</em>; frekuensi <em>start-stop</em> tinggi menuntut proteksi keausan cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kendaraan <em>hybrid</em>, oli mesin mengalami ratusan siklus pemanasan-pendinginan parsial per minggu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan spesifikasi oli ultra-rendah viskositas yang disyaratkan (mis. <code>0W-16</code>/<code>0W-8</code> API SQ / ILSAC GF-7) dan patuhi interval waktu ganti oli.</p>
  <h4>Contoh &amp; latihan</h4><p>API SQ (Maret 2025) dirancang secara khusus memperketat batas alir dingin (MRV) dan perlindungan keausan rantai/bantalan agar kendaraan <em>hybrid</em> aman saat mesin menyala berulang kali. Latihan: sebutkan alasan kendaraan <em>hybrid</em> sering memakai <em>active grille shutter</em> di depan radiator.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pendingin baterai <em>lithium-ion</em> atau inverter EV. Rujukan: API Motor Oil Guide (2025).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan standar API SQ Bab 9C ke aplikasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengganti oli <code>0W-16</code> pada mesin <em>hybrid</em> dengan <code>10W-40</code> karena mengira lebih kental selalu lebih aman.</p>
  </details>

  <details>
  <summary><h3>D. Peran pendingin EGR (EGR cooler) dan risiko kebocorannya</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi <em>EGR cooler</em> menurunkan suhu gas buang resirkulasi serta gejalanya saat bocor internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menambahkan <em>EGR cooler</em> ke daftar pemeriksaan saat <em>coolant</em> hilang tanpa tetesan luar.</p>
  <h4>Poin bahasan</h4><p>Resirkulasi gas buang dingin menurunkan suhu puncak nyala (menekan NOx) sekaligus mengurangi beban <em>knock</em>; <em>EGR cooler</em> memakai <em>coolant</em> mesin; risiko kerak jelaga dan kebocoran <em>coolant</em> ke <em>intake</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Karena <em>EGR cooler</em> langsung terhubung ke saluran gas buang dan <em>water jacket</em>, kebocorannya menghasilkan gejala asap putih dan kehilangan <em>coolant</em> mirip <em>head gasket</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mendiagnosis kehilangan <em>coolant</em> internal pada mesin diesel/bensin modern, lakukan inspeksi <em>EGR cooler</em> sebelum membongkar kepala silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin diesel <em>common-rail</em>, kebocoran <em>EGR cooler</em> dapat menyebabkan uap <em>coolant</em> masuk ke silinder dan menyalakan lampu <em>check engine</em> atau bahkan <em>hydrolock</em> saat mesin dingin! Latihan: sebutkan dua gejala yang membedakan kebocoran <em>EGR cooler</em> vs <em>head gasket</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kontrol katup EGR elektronik penuh. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5D (diagnosis kebocoran internal).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan <em>EGR cooler</em> saat melacak hilangnya <em>coolant</em> misterius pada mesin diesel modern.</p>
  </details>

  <details>
  <summary><h3>E. Sirkuit pendingin ganda suhu tinggi dan suhu rendah</h3></summary>
  <p><strong>Catatan:</strong> Merangkum arsitektur multi-sirkuit pendingin pada kendaraan modern (<em>main HT loop</em> vs <em>auxiliary LT loop</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan banyak mobil modern memiliki dua tangki ekspansi atau dua radiator tipis.</p>
  <h4>Poin bahasan</h4><p>Sirkuit HT (<em>High Temp</em>, $90$–$105\,{}^\circ\text{C}$): blok mesin, kepala silinder, <em>heater core</em>; Sirkuit LT (<em>Low Temp</em>, $35$–$60\,{}^\circ\text{C}$): <em>water-to-air intercooler</em>, elektronika daya (pada <em>hybrid</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan suhu membuat <em>intercooler</em> dapat mendinginkan udara <em>boost</em> mendekati suhu luar tanpa memaksa blok mesin menjadi terlalu dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi masing-masing tangki ekspansi dari label tutup dan jenis <em>coolant</em> sebelum mengisi ulang atau melakukan <em>bleeding</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Menghubungkan jalur <em>water-to-air intercooler</em> ke sirkuit <em>coolant</em> blok utama ($95\,{}^\circ\text{C}$) akan menghilangkan kemampuan <em>intercooler</em> mendinginkan udara <em>boost</em> di bawah $100\,{}^\circ\text{C}$! Latihan: jelaskan alasan sirkuit LT hampir selalu memakai pompa air elektrik terpisah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pendinginan baterai <em>pack</em> EV murni. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pompa mekanik blok untuk menggerakkan sirkuit <em>intercooler</em> suhu rendah.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Pemilihan Cairan Pendingin dan Pelumas untuk Iklim Tropis vs Dingin</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas adaptasi praktis rasio glikol/air dan grade SAE <code>W</code> untuk lingkungan operasi berbeda tanpa mengabaikan spesifikasi minimum pabrikan.</p>

  <details>
  <summary><h3>A. Pemilihan rasio etilen/propilen glikol pada iklim tropis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas rasio glikol optimal ketika risiko pembekuan nol tetapi risiko didih dan korosi tetap tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan <em>coolant</em> tetap wajib dipakai di Indonesia meskipun tidak pernah turun salju.</p>
  <h4>Poin bahasan</h4><p>Fungsi utama glikol di iklim tropis: menaikkan titik didih, mencegah kavitasi pompa air, dan menyediakan aditif anti-korosi aluminium/besi; kisaran rasio $30/70$ hingga $50/50$.</p>
  <h4>Definisi &amp; notasi</h4><p>Air murni tanpa aditif inhibitor menyebabkan korosi elektrokimia dan karat menyumbat radiator dalam hitungan bulan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>pre-mixed coolant</em> resmi ($30/70$–$50/50$) bebas mineral sesuai rekomendasi tipe inhibitor pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencampur glikol $70/30$ (terlalu pekat) di daerah panas justru menurunkan kapasitas panas $c_p$ dan memperburuk transfer panas dibanding $50/50$. Latihan: hitung perbandingan titik didih kira-kira pada $1{,}1\,\text{bar}$ gauge antara air murni dan <em>coolant</em> $50/50$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia <em>propylene glycol</em> ramah lingkungan rinci. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2E.</p>
  <h4>Kesalahan umum</h4><p>Mengisi radiator dengan air minum kemasan mineral terus-menerus karena mengira Indonesia tidak butuh <em>antifreeze</em>.</p>
  </details>

  <details>
  <summary><h3>B. Kompatibilitas kimia coolant: IAT, OAT, dan HOAT</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan risiko mencampur dua jenis <em>coolant</em> berbeda teknologi inhibitor korosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencegah pembentukan gel penyumbat radiator akibat salah campur cairan.</p>
  <h4>Poin bahasan</h4><p>IAT (hijau tradisional, silikat/fosfat, umur pendek 2 tahun); OAT (merah/oranye/kuning, asam organik, umur panjang 5 tahun+); HOAT/P-HOAT (hibrida fosfat/silikat untuk mesin Asia/Eropa modern).</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan pernah menilai kompatibilitas <em>coolant</em> semata-mata dari <strong>warna</strong> cairan — selalu baca spesifikasi kimia pada label kemasan!</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat darurat jika tak tahu jenis <em>coolant</em> sebelumnya, tambahkan air suling/deionisasi sementara lalu kuras penuh (<em>flush</em>) sesampainya di bengkel.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencampur <em>coolant</em> IAT lama dengan OAT tertentu dapat memicu reaksi presipitasi yang membentuk lumpur gel di dalam <em>heater core</em> dan pipa radiator tipis. Latihan: sebutkan tindakan paling aman jika harus menukar jenis <em>coolant</em> saat servis besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis kimia korosi galvanik mendalam. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pencegahan <em>fouling</em> Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ulang tangki ekspansi <em>coolant</em> OAT merah muda dengan cairan hijau sembarang merek karena darurat permanen.</p>
  </details>

  <details>
  <summary><h3>C. Adaptasi grade SAE J300 untuk iklim dingin dan panas ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membaca tabel rekomendasi suhu ambien pada buku manual kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih oli yang tepat bagi daerah pegunungan dingin vs operasi berat gurun/tropis.</p>
  <h4>Poin bahasan</h4><p>Untuk iklim tropis ($20$–$40\,{}^\circ\text{C}$): fokus utama tetap pada angka belakang sesuai manual (<code>20/30/40</code>), sementara angka depan (<code>0W</code>/<code>5W</code>/<code>10W</code>) menjamin alir cepat saat start pagi.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu kerja stabil mesin modern yang dikontrol termostat hampir sama ($90$–$100\,{}^\circ\text{C}$) baik di iklim $10\,{}^\circ\text{C}$ maupun $35\,{}^\circ\text{C}$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Ikuti selalu rentang viskositas yang tertera di manual mesin; jangan menaikkan dua grade ke atas tanpa alasan teknis terukur (mis. celah aus/track day).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin modern berpendingin cair yang dirancang untuk <code>0W-20</code> tetap beroperasi pada suhu pendingin $92\,{}^\circ\text{C}$ baik di Jepang musim semi maupun di Jakarta siang hari; oleh sebab itu <code>0W-20</code> tetap aman dipakai di Indonesia bila manual mengizinkan. Latihan: jelaskan kapan <code>15W-40</code> atau <code>5W-40</code> memang diperlukan dibanding <code>0W-20</code>.</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada standar SAE J300 (Mei 2024). Rujukan: SAE J300 (2024).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 9A–B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua oli <code>0W-20</code> hanya boleh dipakai di negara bersalju.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh kualitas udara berdebu terhadap interval pendingin dan oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara debu pertambangan/proyek merusak baik radiator maupun pelumas secara bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami perlunya protokol servis ketat pada alat berat dan kendaraan proyek.</p>
  <h4>Poin bahasan</h4><p>Debu menempel di sirip radiator (menurunkan $UA$); debu silika yang lolos filter udara masuk ke silinder dan turun ke karter (menjadi amplas abrasif bagi ring & bantalan).</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan kadar silika (Si) dalam <em>used oil analysis</em> menjadi indikator paling jelas adanya kebocoran saluran udara masuk.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tiup sirip radiator dari sisi dalam ke luar memakai angin bertekanan rendah -> inspeksi klem dan selang udara masuk secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada armada truk tambang berdebu pekat, jadwal tiup kisi radiator dapat dilakukan setiap hari sementara penggantian oli mengikuti jam kerja mesin (<em>engine hours</em>, mis. tiap 250 jam), bukan kilometer. Latihan: sebutkan dampak membiarkan debu basah mengering menjadi lapisan lumpur di sirip <em>intercooler</em>.</p>
  <h4>Batas Cakupan</h4><p>Batas keausan spektroskopi ASTM bukan cakupan buku ini. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8D dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Meniup radiator dari arah depan ke belakang sehingga debu justru terdorong masuk semakin padat ke dalam inti.</p>
  </details>

  <details>
  <summary><h3>E. Checklist pemilihan cairan standar OEM dan pencegahan oli palsu</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan praktis memverifikasi keaslian dan kecocokan spesifikasi pada label kemasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghindari kerusakan fatal akibat pelumas/pendingin non-standar atau daur ulang tak berizin.</p>
  <h4>Poin bahasan</h4><p>Cek logo lisensi API/ILSAC & nomor lisensi; cek kecocokan persetujuan OEM (mis. dexos, MB, VW, JASO); cek segel kemasan, cetakan <em>batch</em>, dan beli dari jalur distribusi resmi.</p>
  <h4>Definisi &amp; notasi</h4><p>Oli non-standar sering gagal pada uji viskositas suhu tinggi (HTHS) maupun pengendalian <em>sludge</em> dan LSPI.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu cocokkan kode di label belakang botol terhadap buku manual sebelum menuangkannya ke mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah botol bertuliskan 'cocok untuk mesin modern' tanpa mencantumkan grade SAE J300 dan kategori API resmi (SP/SQ/CK-4) tidak memberikan jaminan pengujian standar. Latihan: sebutkan tiga informasi wajib yang harus Anda temukan di label belakang kemasan oli mesin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas metode forensik laboratorium oli. Rujukan: API Motor Oil Guide (2025).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memilih pelumas hanya berdasarkan klaim pemasaran di bagian depan botol tanpa membaca spesifikasi resmi di belakang.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Instrumen Pemantauan dan Sensor Temperatur/Tekanan Mesin</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara kerja sensor ECT, sensor suhu oli, dan sensor tekanan oli beserta cara mendeteksi pembacaan keliru (<em>sensor drift</em>) sebelum memicu salah diagnosis.</p>

  <details>
  <summary><h3>A. Sensor suhu cairan pendingin (ECT) tipe termistor NTC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurva hambatan-temperatur negatif pada sensor ECT dan dampaknya bila sinyal rusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi kesehatan sensor ECT dengan multimeter atau <em>scan tool</em>.</p>
  <h4>Poin bahasan</h4><p>Termistor <em>Negative Temperature Coefficient</em> (NTC): suhu naik $\to$ hambatan ($\Omega$) turun; rangkaian pembagi tegangan $5\,\text{V}$ ke ECU; sinyal untuk kontrol kipas, <em>cold enrichment</em>, dan indikator dashboard.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $20\,{}^\circ\text{C}$, hambatan ECT khas $\approx 2{,}2$–$2{,}8\,\text{k}\Omega$; pada $90\,{}^\circ\text{C}$, turun ke $\approx 200$–$300\,\Omega$ (tergantung pabrikan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan pembacaan ECT di <em>scan tool</em> saat pagi dingin dengan suhu udara luar (harus selisih $< 3\,{}^\circ\text{C}$) -> periksa kabel dan konektor dari korosi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika konektor ECT putus (<em>open circuit</em>, hambatan tak terhingga), ECU membaca suhu ekstrem $-40\,{}^\circ\text{C}$, menyemprotkan bahan bakar berlebih dan langsung menyalakan kipas radiator kecepatan penuh sebagai mode gagal aman (<em>fail-safe</em>). Latihan: jelaskan efek <em>short circuit</em> pada kabel sensor ECT.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi detail kurva pabrikan mengacu buku servis kendaraan. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontrol kipas Bab 6C dengan perangkat sensor.</p>
  <h4>Kesalahan umum</h4><p>Mengganti termostat atau pompa air padahal penyebab kipas tidak menyala adalah sensor ECT mengalami <em>drift</em>.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan indikator dashboard teredam vs pembacaan ECT nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan jarum suhu dashboard mobil modern selalu diam tepat di tengah dari $75\,{}^\circ\text{C}$ hingga $105\,{}^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami perlunya pembacaan <em>live data</em> OBD saat mendiagnosis gejala awal <em>overheating</em>.</p>
  <h4>Poin bahasan</h4><p>Strategi <em>dead-band buffering</em> dashboard pabrikan agar pengemudi tidak panik melihat fluktuasi normal kipas/termostat; bahaya terlambat sadar saat suhu sudah mencapai $110\,{}^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Contoh pemetaan <em>dead-band</em> tipikal: jarum diam di tengah pada $75$–$105\,{}^\circ\text{C}$, lalu baru bergerak naik cepat di atas $108$–$112\,{}^\circ\text{C}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat mendiagnosis keluhan panas, jangan mengandalkan jarum dashboard — pantau angka derajat aktual lewat <em>OBD scanner</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada beberapa mobil, saat jarum dashboard baru naik sedikit di atas tengah, suhu pendingin sebenarnya sudah menembus $115\,{}^\circ\text{C}$! Latihan: sebutkan dua keuntungan penggunaan <em>OBD gauge</em> tambahan bagi kendaraan penarik beban berat (<em>towing</em>).</p>
  <h4>Batas Cakupan</h4><p>Bervariasi antar-merek kendaraan. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5A dan 16A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap selisih $90\,{}^\circ\text{C}$ vs $104\,{}^\circ\text{C}$ tidak ada karena jarum dashboard tidak bergerak sama sekali.</p>
  </details>

  <details>
  <summary><h3>C. Sakelar tekanan oli (oil pressure switch) vs sensor analog</h3></summary>
  <p><strong>Catatan:</strong> Membedakan lampu peringatan biner (<em>idiot light</em>) dari sensor tekanan kontinu (<em>transducer</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahaya mengandalkan lampu merah oli karena ia baru menyala ketika tekanan sudah sangat kritis.</p>
  <h4>Poin bahasan</h4><p><em>Pressure switch</em> menutup kontak hanya saat tekanan jatuh di bawah $\sim 0{,}3$–$0{,}5\,\text{bar}$; <em>pressure transducer</em> memberi data kontinu $0$–$10\,\text{bar}$ ke ECU/dashboard.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika lampu oli baru menyala pada $0{,}4\,\text{bar}$, mesin pada $4{.}000\,\text{rpm}$ sudah mengalami <em>oil starvation</em> parah sebelum peringatan muncul!</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk verifikasi kondisi mesin, pasang manometer tekanan mekanik langsung di <em>port</em> sensor setelah mesin panas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan di $3{.}000\,\text{rpm}$ turun ke $1{,}0\,\text{bar}$ (sudah jauh di bawah spesifikasi aman $3{,}0\,\text{bar}$!), lampu peringatan biner $0{,}4\,\text{bar}$ <strong>belum menyala sama sekali</strong>. Latihan: sebutkan alasan mesin berdaya tinggi atau modifikasi memakai <em>oil pressure gauge</em> analog terpisah.</p>
  <h4>Batas Cakupan</h4><p>Rincian pengkabelan instrumen otomotif di luar cakupan buku ini. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7D.</p>
  <h4>Kesalahan umum</h4><p>Meyakini tekanan oli mesin pasti sehat selama lampu merah dashboard tidak menyala.</p>
  </details>

  <details>
  <summary><h3>D. Sensor suhu oli dan estimasi temperatur karter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat memantau suhu oli secara langsung dibandingkan hanya melihat suhu air pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami keterlambatan pemanasan oli dibanding air pendingin (<em>thermal lag</em>).</p>
  <h4>Poin bahasan</h4><p>Air pendingin mencapai $90\,{}^\circ\text{C}$ dalam $\sim 5$ menit, sedangkan oli di karter membutuhkan $\sim 12$–$18$ menit; saat beban berat terus-menerus, suhu oli bisa melampaui suhu air $20$–$35\,{}^\circ\text{C}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Banyak mesin modern memperkirakan suhu oli lewat algoritma ECU bila tidak dilengkapi sensor fisik terpisah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau suhu oli bila sering membawa muatan berat atau berkendara agresif; pastikan oli sudah hangat sebelum menaikkan beban tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat uji sirkuit 15 menit, suhu <em>coolant</em> mungkin tertahan stabil di $95\,{}^\circ\text{C}$ namun suhu oli terus merangkak naik ke $135\,{}^\circ\text{C}$ sehingga viskositas menipis drastis. Latihan: kaitkan kondisi ini dengan aturan oksidasi Arrhenius di Bab 10D.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan model estimasi suhu ECU. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 10D dan Bab 13E.</p>
  <h4>Kesalahan umum</h4><p>Langsung memacu mesin penuh gas begitu jarum suhu air pendingin menyentuh garis tengah di menit ke-4.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan verifikasi silang pembacaan sensor dengan termometer IR</h3></summary>
  <p><strong>Catatan:</strong> Menyusun prosedur sederhana untuk membuktikan apakah masalah berada di sistem pendingin atau di sensornya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memisahkan kerusakan sensor dari kerusakan mekanik secara cepat.</p>
  <h4>Poin bahasan</h4><p>Pengukuran permukaan logam rumah termostat dan selang memakai <em>IR thermometer</em> vs angka <em>live data</em> ECU; toleransi emisivitas permukaan aluminium mengkilap (tempel selotip hitam <em>matte</em>!).</p>
  <h4>Definisi &amp; notasi</h4><p>Permukaan logam aluminium mengkilap memiliki emisivitas rendah ($\epsilon \approx 0{,}1$) sehingga termometer IR bisa membaca meleset puluhan derajat!</p>
  <h4>Rumus &amp; prosedur</h4><p>Tempelkan sepotong lakban hitam (<em>matte</em>, $\epsilon \approx 0{,}95$) pada rumah termostat logam -> arahkan termometer IR tepat ke lakban -> bandingkan dengan pembacaan ECT ECU.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat <em>IR thermometer</em> diarahkan langsung ke pipa aluminium mengkilap, terbaca $55\,{}^\circ\text{C}$ padahal cairan di dalamnya $95\,{}^\circ\text{C}$. Setelah menempel selotip hitam, terbaca $93\,{}^\circ\text{C}$ (cocok dengan ECT!). Latihan: sebutkan penyebab selisih jika selotip terbaca $94\,{}^\circ\text{C}$ tetapi ECT terbaca $68\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Termometer IR hanya mengukur suhu permukaan luar. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menembakkan termometer IR langsung ke permukaan pipa krom/aluminium mengkilap lalu menyimpulkan mesin tidak panas.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Masalah Korosi, Kavitasi, dan Endapan Sludge pada Sirkuit Fluida</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas tiga kerusakan jangka panjang yang menggerogoti keandalan mesin diam-diam: korosi <em>water jacket</em>, kavitasi selubung silinder diesel, serta pembentukan <em>sludge</em> oli.</p>

  <details>
  <summary><h3>A. Korosi elektrokimia dan perlindungan paduan aluminium</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme korosi ketika logam berbeda (aluminium, besi, tembaga, kuningan) terhubung dalam satu sirkuit pendingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami peran inhibitor kimia pada <em>coolant</em> dalam memperpanjang umur radiator dan kepala silinder.</p>
  <h4>Poin bahasan</h4><p>Korosi galvanik antar-logam; korosi sumuran (<em>pitting</em>) pada dinding aluminium kepala silinder; pengurangan sifat penyekat <em>head gasket</em> akibat permukaan tergerus karat.</p>
  <h4>Definisi &amp; notasi</h4><p>Air keran kaya ion klorida dan mineral mempercepat konduktivitas listrik sehingga mempercepat laju korosi galvanik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>coolant</em> sesuai tipe logam mesin -> hindari mencampur air tanah -> kuras sistem sebelum inhibitor asam habis masa pakainya.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan air sumur selama dua tahun pada blok besi + kepala aluminium menghasilkan lumpur karat cokelat pekat yang menyumbat <em>heater core</em> sekaligus menggerogoti dudukan <em>thermostat housing</em>. Latihan: sebutkan fungsi utama inhibitor OAT dibanding hanya air suling murni.</p>
  <h4>Batas Cakupan</h4><p>Kimia potensial elektroda logam berada di luar cakupan buku ini. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2E dan Bab 15B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap air suling murni 100% aman dari korosi meskipun tanpa aditif inhibitor sama sekali.</p>
  </details>

  <details>
  <summary><h3>B. Kavitasi liner basah (wet cylinder liner) pada mesin diesel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena gelembung vakum yang mengikis dinding luar silinder mesin diesel akibat getaran pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin diesel tugas berat membutuhkan aditif <em>Supplemental Coolant Additive</em> (SCA) / nitrit.</p>
  <h4>Poin bahasan</h4><p>Getaran dinding <em>liner</em> pasca-pembakaran menciptakan tekanan negatif sesaat -> gelembung uap meletus (<em>implosion</em>) mengikis dinding luar <em>liner</em> hingga berlubang ke dalam silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Kavitasi mempercepat lubang tembus (<em>pinhole</em>) dari sisi <em>water jacket</em> menuju ruang bakar meski suhu pendingin normal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada mesin diesel <em>wet-liner</em>, periksa konsentrasi aditif anti-kavitasi (nitrit/molybdat) sesuai jadwal servis dan pastikan tekanan tutup radiator tepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah truk diesel yang memakai <em>coolant</em> bensin biasa tanpa paket proteksi kavitasi <em>liner</em> dapat mengalami kebocoran air ke ruang bakar akibat <em>pitting</em> dinding silinder dalam beberapa tahun operasi berat. Latihan: sebutkan peran tekanan tutup radiator dalam menekan kavitasi <em>liner</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan ketebalan <em>wet liner</em>. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan konsep kavitasi dari mekanika fluida ke perawatan mesin.</p>
  <h4>Kesalahan umum</h4><p>Memakai <em>coolant</em> tanpa spesifikasi <em>heavy-duty</em> (mis. ASTM D6210) pada mesin diesel <em>wet-liner</em>.</p>
  </details>

  <details>
  <summary><h3>C. Pembentukan sludge, varnish, dan deposit ring piston</h3></summary>
  <p><strong>Catatan:</strong> Membedakan <em>sludge</em> (lumpur hitam lunak suhu rendah) dari <em>varnish</em> (pernis cokelat keras suhu tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melacak akar masalah penyumbatan saluran oli dari tampilan deposit di kepala silinder.</p>
  <h4>Poin bahasan</h4><p><em>Black sludge</em>: kombinasi oli tua + kondensasi air + <em>blow-by</em> di suhu rendah; <em>varnish/lacquer</em>: oksidasi oli pada permukaan panas ($> 130\,{}^\circ\text{C}$); <em>ring sticking</em>: deposit karbon mengunci ring kompresi.</p>
  <h4>Definisi &amp; notasi</h4><p>Risiko fatal <em>ring sticking</em>: hilangnya kompresi, konsumsi oli melonjak tajam (<em>oil burning</em>), dan <em>blow-by</em> makin parah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pencegahan jauh lebih murah daripada pembersihan: gunakan oli API SP/SQ/CK-4, jaga termostat normal, dan perketat interval ganti pada kondisi <em>severe service</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan oli mineral di atas $10{.}000\,\text{km}$ dalam macet kota sering membentuk kerak <em>sludge</em> yang menutup saringan kasa pompa oli (<em>pickup</em>). Latihan: jelaskan perbedaan kondisi suhu yang memicu <em>sludge</em> dibanding <em>varnish</em>.</p>
  <h4>Batas Cakupan</h4><p>Prosedur <em>engine flush</em> kimia keras pada mesin penuh <em>sludge</em> berisiko merontokkan kerak sekaligus menyumbat saluran oli. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8D dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Langsung menuangkan cairan <em>engine flush</em> agresif ke mesin tua ber-<em>sludge</em> tebal tanpa siap membersihkan karter.</p>
  </details>

  <details>
  <summary><h3>D. Konsumsi oli normal vs abnormal (blow-by dan valve stem seal)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan penguapan wajar oli melalui ruang bakar dari tanda kebocoran mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi apakah penurunan level <em>dipstick</em> masih berada dalam batas toleransi pabrikan.</p>
  <h4>Poin bahasan</h4><p>Konsumsi wajar (penguapan <em>NOACK</em> & pelumasan ring atas); konsumsi tinggi: <em>valve stem seal</em> keras (asap biru saat start pagi), ring oli aus/lengket (asap biru saat akselerasi), atau kebocoran eksternal <em>gasket</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas konsumsi wajar pabrikan bervariasi (umumnya $0{,}1$–$0{,}5\,\text{L}$ per $1{.}000$–$5{.}000\,\text{km}$ pada beban normal; rujuk manual masing-masing).</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat jarak tempuh dan volume oli yang ditambahkan -> periksa keberadaan asap biru & tetesan bawah -> lakukan uji kompresi/<em>leak-down</em> bila dicurigai ring aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika level oli turun $1{,}0\,\text{L}$ tiap $1{.}000\,\text{km}$ disertai asap biru tipis setiap pagi saat start pertama namun hilang setelah panas, tersangka utama adalah <em>valve stem seal</em> yang telah mengeras. Latihan: bedakan gejala konsumsi oli akibat <em>valve seal</em> vs akibat ring piston aus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur bongkar <em>piston ring</em> dan <em>honing</em> silinder. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10C (inspeksi <em>dipstick</em>).</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin sehat sama sekali tidak boleh berkurang satu milimeter pun di <em>dipstick</em> selama $10{.}000\,\text{km}$.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan strategi pencegahan jangka panjang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tiga pilar sederhana untuk menjaga keutuhan internal sistem fluida mesin sepanjang umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki prinsip pemeliharaan berbiaya rendah dengan dampak umur pakai sangat tinggi.</p>
  <h4>Poin bahasan</h4><p>Pilar 1: Gunakan spesifikasi fluida tepat (coolant OAT/HOAT sesuai logam + oli SAE J300 & API terkini); Pilar 2: Ganti tepat waktu berdasarkan kondisi <em>severe service</em>; Pilar 3: Pantau anomali kecil (level, warna, bunyi, suhu) sejak dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Kedisiplinan tiga pilar menekan risiko kerusakan besar sistem termal/pelumasan hingga minimal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan dokumentasi servis teratur (buku catatan atau aplikasi digital) termasuk jenis dan jumlah liter fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Mencatat bahwa sejak $60{.}000\,\text{km}$ kendaraan selalu memakai <code>5W-30 API SQ</code> tiap $7{.}500\,\text{km}$ dan <em>coolant</em> diganti tiap $60{.}000\,\text{km}$ langsung meningkatkan keandalan dan nilai jual kembali mesin. Latihan: susun satu kartu perawatan ringkas untuk mesin genset siaga gedung.</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian kerusakan jangka panjang. Rujukan: Heywood (2018); Pulkrabek (2014).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi penutup menuju Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menunda penggantian oli dan <em>coolant</em> hanya karena kendaraan tampak berjalan normal tanpa keluhan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir, Audit Komprehensif, dan Peta Rujukan Lanjutan</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh peta kerja Buku 18 dari termodinamika panas masuk hingga keandalan jangka panjang, serta mengarahkan pembaca ke rumpun Perpindahan Kalor, Tribologi, dan Buku 19.</p>

  <details>
  <summary><h3>A. Integrasi utuh sistem pendingin dan pelumas dalam desain mesin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keterkaitan timbal balik antara sistem cairan pendingin, aliran udara, kontrol termostat, dan sirkuit pelumas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mesin sebagai satu kesatuan manajemen termal (<em>integrated thermal management</em>).</p>
  <h4>Poin bahasan</h4><p>Diagram interaksi: panas ruang bakar $\to$ jaket air & oli piston; suhu <em>coolant</em> $\to$ suhu oli lewat <em>modine cooler</em>; suhu oli $\to$ FMEP & umur oksidasi; suhu dinding $\to$ $\eta_v$, <em>knock</em>, dan emisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan satu komponen (mis. melepas termostat atau mengganti grade oli) selalu memicu efek berantai pada minimal tiga parameter kinerja lain.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat memodifikasi atau mendiagnosis masalah, selalu evaluasi dampak silang antara sisi pendingin, pelumas, dan pembakaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan suhu kerja termostat $15\,{}^\circ\text{C}$ untuk menghindari <em>knock</em> dapat menaikkan viskositas oli, memperlambat penguapan kondensasi karter, dan menaikkan konsumsi BBM jelajah. Latihan: jelaskan efek berantai jika kipas radiator mati di kemacetan panas.</p>
  <h4>Batas Cakupan</h4><p>Sintesis tingkat sistem mesin torak. Rujukan: Heywood (2018), bab 12–13.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh isi Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Mengevaluasi sistem pendingin dan sistem pelumas secara terpisah tanpa melihat titik pertemuannya.</p>
  </details>

  <details>
  <summary><h3>B. Skenario diagnostik terpadu I: overheat di jalan tol dan tanjakan</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur pemikiran diagnostik langkah demi langkah pada kasus nyata beban tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan seluruh alat uji Bab 5, 6, 12, dan 16 tanpa menebak-nebak.</p>
  <h4>Poin bahasan</h4><p>Keluhan: suhu normal di kota, tetapi naik ke $112\,{}^\circ\text{C}$ di tanjakan tol kecepatan $90\,\text{km/h}$ disertai air tangki ekspansi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada $90\,\text{km/h}$, <em>ram air</em> sudah kuat $\to$ fokus ke kapasitas transfer panas radiator ($UA$), debit pompa air, tutup radiator, termostat setengah macet, atau kebocoran <em>head gasket</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: 1) Cek level saat dingin & bau/warna oli; 2) Cek tekanan tutup radiator; 3) Ukur $\Delta T$ selang atas-bawah & suhu permukaan inti radiator (pakai lakban hitam + IR); 4) Uji <em>block tester</em> $\text{CO}_2$.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika permukaan tengah radiator terbaca $40\,{}^\circ\text{C}$ lebih dingin dari bagian atas sementara selang atas terasa sangat panas dan tutup radiator masih rapat, penyebab terkuat adalah penyumbatan kerak internal radiator! Latihan: susun ulang langkah diagnosis bila keluhan justru terjadi saat macet <em>idle</em>.</p>
  <h4>Batas Cakupan</h4><p>Utamakan keselamatan saat membuka kap mesin panas. Rujukan: Pulkrabek (2014), bab 10.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 3E, 5A–D, dan 16E.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar termostat dan mengganti kipas elektrik padahal keluhan terjadi di kecepatan tinggi $90\,\text{km/h}$.</p>
  </details>

  <details>
  <summary><h3>C. Skenario diagnostik terpadu II: lampu tekanan oli berkedip saat hot idle</h3></summary>
  <p><strong>Catatan:</strong> Melatih alur diagnosis sistematis saat tekanan oli jatuh setelah perjalanan jauh panas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kesalahan sensor, oli terlalu encer/tercemar, <em>pickup</em> buntu, dan keausan bantalan.</p>
  <h4>Poin bahasan</h4><p>Keluhan: lampu merah oli menyala berkedip hanya saat berhenti <em>idle</em> sesudah perjalanan tol $1$ jam, hilang begitu gas sedikit diinjak.</p>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan suhu menurunkan $\mu(T)$ oli; pada <em>idle</em> debit pompa kecil sehingga kebocoran kecil pada celah bantalan atau <em>relief valve</em> langsung menjatuhkan tekanan di bawah $0{,}4\,\text{bar}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah: 1) Cek level & bau bensin pada <em>dipstick</em> (<em>fuel dilution</em>); 2) Ukur tekanan asli pakai manometer mekanik (singkirkan kerusakan <em>switch</em>); 3) Cek riwayat grade SAE & umur oli; 4) Evaluasi <em>relief valve</em>, <em>strainer</em>, dan celah bantalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika manometer membaca $0{,}35\,\text{bar}$ di <em>hot idle</em> tetapi langsung naik ke $3{,}6\,\text{bar}$ di $3{.}000\,\text{rpm}$ dan oli terasa sangat encer berbau bensin, penggantian oli + perbaikan sumber <em>fuel dilution</em> dapat memulihkan tekanan sebelum terjadi kerusakan bantalan. Latihan: sebutkan perbedaan diagnosis jika di $3{.}000\,\text{rpm}$ tekanan tetap hanya $1{,}2\,\text{bar}$.</p>
  <h4>Batas Cakupan</h4><p>Hentikan operasi mesin bila tekanan mekanik terbukti di bawah batas pabrikan. Rujukan: Heywood (2018), bab 13.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 7C–D, 10C, 12D, dan 16C.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti sakelar tekanan oli (<em>pressure switch</em>) lalu mengabaikan keluhan tanpa verifikasi manometer mekanik.</p>
  </details>

  <details>
  <summary><h3>D. Tabel acuan cepat parameter batas aman pendingin dan pelumas</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan ringkasan angka batas referensi praktis yang dapat dicetak atau dijadikan panduan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki tolok ukur instan untuk memeriksa hasil inspeksi sistem termal mesin.</p>
  <h4>Poin bahasan</h4><p>Coolant: suhu kerja $85$–$105\,{}^\circ\text{C}$, $\Delta T$ radiator $6$–$12\,{}^\circ\text{C}$, tekanan tutup $0{,}9$–$1{,}5\,\text{bar}$ gauge; Oli: suhu stabil $90$–$120\,{}^\circ\text{C}$, tekanan <em>hot idle</em> $\ge 0{,}7$–$1{,}5\,\text{bar}$ dan $3{.}000\,\text{rpm}$ $\ge 3{,}0$–$5{,}0\,\text{bar}$; standar <code>SAE J300 (2024)</code> & <code>API SP/SQ/CK-4</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Angka merupakan rentang indikatif umum mesin penumpang; spesifikasi mengikat selalu merujuk buku servis pabrikan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan data ukur aktual terhadap tabel batas aman -> beri tanda perhatian bila nilai mendekati batas atas/bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pembacaan suhu pendingin $96\,{}^\circ\text{C}$, $\Delta T$ radiator $9\,{}^\circ\text{C}$, tekanan oli <em>hot idle</em> $1{,}3\,\text{bar}$, dan <em>3.000 rpm</em> $3{,}8\,\text{bar}$ seluruhnya berada rapi di pita hijau normal. Latihan: sebutkan satu angka di luar rentang yang menuntut investigasi segera.</p>
  <h4>Batas Cakupan</h4><p>Acuan konseptual lintas mesin; verifikasi spesifikasi eksak di manual OEM. Rujukan: Heywood (2018); SAE J300 (2024); API (2025).</p>
  <h4>Keterkaitan</h4><p>Menjadi halaman rujukan ringkas Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka tekanan oli mesin truk diesel untuk menilai mesin mobil bensin kecil.</p>
  </details>

  <details>
  <summary><h3>E. Peta transisi menuju Buku 19 dan rumpun terkait</h3></summary>
  <p><strong>Catatan:</strong> Mengarahkan pembaca ke buku selanjutnya dalam rumpun Motor Bakar dan Pembakaran serta buku disiplin pendukung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami posisi Buku 18 dalam kurikulum lengkap Teknik Mesin.</p>
  <h4>Poin bahasan</h4><p>Kembali ke Buku 17 (<em>IMEP, Efisiensi Volumetrik, dan Daya Poros Engkol</em>) untuk perhitungan kinerja; Buku 14 untuk bahan bakar; rumpun Perpindahan Kalor dan Massa untuk desain <em>heat exchanger</em> ($\varepsilon$-NTU); rumpun Tribologi dan Pelumasan untuk kimia fluida dan hidrodinamika bantalan.</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan utama: Heywood (2018), Pulkrabek (2014), Ferguson & Kirkpatrick (2015), SAE J300 (2024), dan API Motor Oil Guide (2025).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih buku lanjutan sesuai pertanyaan teknis: perancangan termal $\to$ Perpindahan Kalor; formulasi aditif $\to$ Tribologi; pembakaran/emisi $\to$ buku berikutnya di Motor Bakar dan Pembakaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji penguasaan Buku 18, pastikan Anda mampu menjelaskan rantai lengkap mulai dari beban $\dot{Q}_w$ (Buku 17), kapasitas pompa & radiator, logika termostat, hingga pemilihan <code>SAE 5W-30 API SQ</code> pada mesin <em>turbo</em> modern. Latihan: sebutkan satu topik yang sengaja diserahkan ke rumpun Tribologi.</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 18. Rujukan: Heywood (2018); Pulkrabek (2014); Ferguson & Kirkpatrick (2015); SAE J300 (2024); API Motor Oil Guide (2025).</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi antar-buku dalam cabang Konversi Energi dan Termofluida.</p>
  <h4>Kesalahan umum</h4><p>Mencari penurunan rumus $\varepsilon$-NTU penuh atau sintesis aditif ZDDP di dalam Buku 18.</p>
  </details>

</details>

<h1>Katup yang Mengendalikan: Arah, Tekanan, dan Aliran</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Posisi dalam seri:</strong> Bidang 02 (Teknik Mesin) &rarr; Cabang 02 (Kontrol Mekatronika dan Robotika) &rarr; Rumpun Hidrolik, Pneumatik, dan Daya Fluida &rarr; Buku 05.</p>
<p><strong>Sasaran pembaca:</strong> Mahasiswa teknik mesin/mekatronika tingkat menengah, teknisi hidrolik industri, dan insinyur pemeliharaan maupun perancang unit daya fluida yang telah menguasai pembacaan simbol ISO 1219 (Buku 02).</p>
<p><strong>Batas Cakupan:</strong> Katup arah (directional control valve) 2/2 sampai 4/3: spool, posisi, pengembalian pegas/pilot, solenoid versus manual/pilot-operated, antarmuka dudukan ISO 4401:2005; katup tekanan: relief (direct-acting dan pilot-operated), reducing, sequence, unloading, counterbalance serta permukaan pasang ISO 5781:2016; katup aliran: throttle, flow control non-compensated dan pressure-compensated, check valve, pilot-operated check valve, dan shuttle valve; katup proporsional dan servo tingkat pengantar (konsep closed-loop hidrolik &mdash; kontroler PID dan teori kendali modern ada di rumpun Teori Sistem Kendali); penyetelan, kebocoran internal, kehilangan daya termal, kavitasi, keselamatan (ISO 4413:1998), dan pemeliharaan. TIDAK membahas teori kendali modern (milik rumpun Teori Sistem Kendali), tidak membahas katup logika/cartridge detail (di luar cakupan seri ini), dan tidak membahas sistem hidrolik mobile detail (di luar cakupan seri ini).</p>
<p><strong>Konvensi satuan dan rujukan:</strong> Satuan SI (Pa/MPa/bar, L/min, m&sup3;/s, N, W/kW, mm, &mu;m) dengan asumsi fluida mineral ISO VG 46 pada 40 &deg;C (&rho; = 870 kg/m&sup3;, &mu; = 0,040 Pa&middot;s, SG = 0,87, C<sub>d</sub> = 0,62) kecuali dinyatakan berbeda.</p>
<details>
<summary><h2>Bab 1: Arsitektur, Fungsi, dan Klasifikasi Katup Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Menempatkan katup arah, tekanan, dan aliran dalam arsitektur kendali daya fluida industri tanpa mengulang tata cara pembacaan simbol ISO 1219 dari Buku 02.</p>
  <details>
  <summary><h3>A. Peran katup sebagai pengatur energi fluida: arah, tekanan, dan debit</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Tiga sumbu kendali energi hidrolik (jalur aliran, batas tekanan, laju alir) dan relasinya dengan pompa serta aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Peran katup sebagai pengatur energi fluida: arah, tekanan, dan debit dan mengevaluasi aspek kunci: Tiga sumbu kendali energi hidrolik (jalur aliran, batas tekanan, laju alir) dan relasinya dengan pompa serta aktuator.</p>
  <h4>Poin bahasan</h4><p>Tiga sumbu kendali energi hidrolik (jalur aliran, batas tekanan, laju alir) dan relasinya dengan pompa serta aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya hidrolik $P = \Delta p \cdot Q$; kelas DCV, PCV, FCV; efisiensi volumetrik $\eta_v$ dan hidromekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya hidrolik yang dikelola katup pada $\Delta p = 160$ bar dan $Q = 40$ L/min: $P = (160\times 10^5)(40/60000) = 10.67$ kW [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit press 160 bar, 40 L/min membutuhkan katup yang membatasi tekanan dan mengarahkan fluida tanpa kehilangan berlebih; latihan: hitung daya pada 120 bar dan 25 L/min.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang simbol dasar ISO 1219-1 (dibahas di Buku 02) dan tidak merancang pompa atau silinder (Buku 03 dan Buku 06).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: Buku 02 (simbol ISO 1219). Berlanjut ke klasifikasi konstruksi internal subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap katup sebagai komponen pembangkit energi, padahal katup hanya memodulasi dan mendisipasi energi.</p>
  </details>
  <details>
  <summary><h3>B. Anatomi dasar katup: spool, poppet, peluru, dan elemen penggeser</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbandingan geometri penutup (spool silindris, poppet kerucut, bola, dan pelat putar) terhadap kebocoran dan gaya aktuasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Anatomi dasar katup: spool, poppet, peluru, dan elemen penggeser dan mengevaluasi aspek kunci: Perbandingan geometri penutup (spool silindris, poppet kerucut, bola, dan pelat putar) terhadap kebocoran dan gaya aktuasi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan geometri penutup (spool silindris, poppet kerucut, bola, dan pelat putar) terhadap kebocoran dan gaya aktuasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah radial $c$; sudut dudukan poppet $\alpha$; overlap (positive, zero, negative); seat leakage vs annular leakage.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kebocoran annular konsentris $Q_l = \pi d c^3 \Delta p / (12 \mu L)$: pada $d=16$ mm, $c=5$ &mu;m, $L=12$ mm, $\Delta p=160$ bar, $Q_l = 0.0010$ L/min [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poppet cocok untuk load-holding tanpa drift, sedangkan spool unggul pada multi-jalur 4/3; latihan: bandingkan kebocoran saat $c$ naik menjadi 10 &mu;m (faktor $2^3 = 8$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan desain seal elastomer rinci diserahkan ke literatur tribologi/seal; fokus pada geometri fungsi katup.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; menjadi dasar evaluasi kebocoran Bab 16 dan pemilihan katup arah Bab 2&ndash;4.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan spool standar 4/3 mampu menahan beban vertikal tanpa drift jangka panjang.</p>
  </details>
  <details>
  <summary><h3>C. Prinsip kehilangan tekanan dan persamaan orifice pada katup</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Penurunan persamaan aliran turbulen melewati celah throttling katup dan faktor koefisien debit $C_d$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Prinsip kehilangan tekanan dan persamaan orifice pada katup dan mengevaluasi aspek kunci: Penurunan persamaan aliran turbulen melewati celah throttling katup dan faktor koefisien debit $C_d$.</p>
  <h4>Poin bahasan</h4><p>Penurunan persamaan aliran turbulen melewati celah throttling katup dan faktor koefisien debit $C_d$.</p>
  <h4>Definisi &amp; notasi</h4><p>Debit $Q$, koefisien debit $C_d$, luas orifice $A$, beda tekanan $\Delta p$, massa jenis $\rho$, bilangan Reynolds $Re$.</p>
  <h4>Rumus &amp; prosedur</h4><p>$Q = C_d A \sqrt{2\Delta p/\rho}$; untuk orifice $d=4$ mm ($A=12{,}57$ mm&sup2;), $\Delta p=10$ bar, $C_d=0{,}62$, $\rho=870$ kg/m&sup3; diperoleh $Q = 22.41$ L/min [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat debit digandakan melewati orifice tetap, $\Delta p$ naik empat kali lipat; latihan: hitung debit untuk $d=6$ mm pada $\Delta p=5$ bar (35.66 L/min).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas aliran kompresibel gas pneumatik (di luar fokus hidrolik katup ini).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mekanika fluida dasar; digunakan pada katup aliran Bab 11&ndash;12 dan analisis rugi energi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan hubungan linier $Q \propto \Delta p$ pada bukaan orifice tajam yang sebenarnya berkarakter kuadratik.</p>
  </details>
  <details>
  <summary><h3>D. Koefisien aliran $K_v$, $C_v$, dan kurva $\Delta p$–$Q$ pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Konversi satuan $K_v$ (metrik, m&sup3;/h pada 1 bar air) dan $C_v$ (US gpm pada 1 psi air) untuk pemilihan ukuran katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Koefisien aliran $K_v$, $C_v$, dan kurva $\Delta p$–$Q$ pabrikan dan mengevaluasi aspek kunci: Konversi satuan $K_v$ (metrik, m&sup3;/h pada 1 bar air) dan $C_v$ (US gpm pada 1 psi air) untuk pemilihan ukuran katup.</p>
  <h4>Poin bahasan</h4><p>Konversi satuan $K_v$ (metrik, m&sup3;/h pada 1 bar air) dan $C_v$ (US gpm pada 1 psi air) untuk pemilihan ukuran katup.</p>
  <h4>Definisi &amp; notasi</h4><p>SG (specific gravity = 0,87 untuk ISO VG 46); $K_v = Q_{m^3/h}\sqrt{SG/\Delta p_{bar}}$; hubungan $C_v \approx 1{,}156 K_v$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $Q=30$ L/min dan $\Delta p=2{,}5$ bar dengan $SG=0{,}87$: $K_v = (30\times 0{,}06)\sqrt{0{,}87/2{,}5} = 1.062$ m&sup3;/h [S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pembacaan grafik katalog $\Delta p$ vs $Q$ pada viskositas uji 36 cSt; latihan: hitung $\Delta p$ bila $Q$ naik menjadi 45 L/min pada $K_v$ yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kalkulasi fitting pipa dan panjang selang sistem lengkap.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti persamaan orifice subbab C; dipakai langsung saat sizing katup NG6/NG10 Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor koreksi specific gravity (0,87) saat memakai nilai $K_v$ katalog yang berbasis air.</p>
  </details>
  <details>
  <summary><h3>E. Standar antarmuka pemasangan dan keselamatan katup dalam seri</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Peta singkat penerapan ISO 4401:2005 (DCV), ISO 5781:2016 (PCV/FCV/check), dan ISO 4413:1998 (keselamatan sistem).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Standar antarmuka pemasangan dan keselamatan katup dalam seri dan mengevaluasi aspek kunci: Peta singkat penerapan ISO 4401:2005 (DCV), ISO 5781:2016 (PCV/FCV/check), dan ISO 4413:1998 (keselamatan sistem).</p>
  <h4>Poin bahasan</h4><p>Peta singkat penerapan ISO 4401:2005 (DCV), ISO 5781:2016 (PCV/FCV/check), dan ISO 4413:1998 (keselamatan sistem).</p>
  <h4>Definisi &amp; notasi</h4><p>Subplate/manifold; kerataan $0{,}01$ mm per 100 mm; kekasaran $R_a \le 0{,}8\,\mu$m; port P, T, A, B, X, Y, L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi kesesuaian permukaan pasang: ukur kerataan dengan straightedge/dial indicator, cek kekerasan permukaan dan kelas baut ISO 898-1, lalu konfirmasi ukuran NG [S1][S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membedakan dudukan CETOP 3 / NG6 (ISO 4401-03) dari NG10 (ISO 4401-05); latihan: periksa daftar port wajib pada manifold katup 4/3 pilot-eksternal.</p>
  <h4>Batas Cakupan</h4><p>Toleransi dimensi penuh dan tata letak blok manifold kompleks di luar lingkup; fokus pada kepatuhan antarmuka.</p>
  <h4>Keterkaitan</h4><p>Menutup pengantar Bab 1 dan menjembatani ke pembahasan konstruksi katup arah Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menyilang-pasang katup ISO 5781 pada pola baut ISO 4401 tanpa memeriksa keberadaan dan fungsi port pilot/drain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Katup Arah (Directional Control Valve) 2/2 sampai 4/3</h2></summary>
<p><strong>Catatan:</strong> Membedah konfigurasi jalur dan posisi katup arah konvensional dari 2/2 hingga 4/3, termasuk karakteristik transisi spool.</p>
  <details>
  <summary><h3>A. Katup 2/2 dan 3/2: konstruksi, posisi normal, dan aplikasi sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Fungsi isolasi on/off (2/2) dan pemilihan/venting (3/2) pada silinder kerja tunggal dan sirkuit pilot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Katup 2/2 dan 3/2: konstruksi, posisi normal, dan aplikasi sirkuit dan mengevaluasi aspek kunci: Fungsi isolasi on/off (2/2) dan pemilihan/venting (3/2) pada silinder kerja tunggal dan sirkuit pilot.</p>
  <h4>Poin bahasan</h4><p>Fungsi isolasi on/off (2/2) dan pemilihan/venting (3/2) pada silinder kerja tunggal dan sirkuit pilot.</p>
  <h4>Definisi &amp; notasi</h4><p>Normally Closed (NC), Normally Open (NO); port P (1), A (2), T (3); rating tekanan kerja maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penentuan posisi gagal-aman (fail-safe): petakan kebutuhan pelepasan tekanan aktuator saat daya hilang, lalu pilih NC atau NO berdasarkan kondisi pegas kembali [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup 3/2 sebagai pengarah sinyal pilot ke katup 4/3 besar atau pelepas tekanan akumulator; latihan: tentukan konfigurasi 2/2 untuk unloading darurat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katup pneumatik 3/2 khusus udara bertekanan (Buku 09/10).</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1; berlanjut ke katup 4/2 dan 4/3 subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup 2/2 untuk menguras silinder kerja tunggal tanpa jalur buang ke tangki.</p>
  </details>
  <details>
  <summary><h3>B. Katup 4/2 dan 4/3: jalur daya ke aktuator kerja ganda</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pembalikan arah aliran P&rarr;A/B&rarr;T dan P&rarr;B/A&rarr;T serta peran posisi tengah netral pada katup 4/3.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Katup 4/2 dan 4/3: jalur daya ke aktuator kerja ganda dan mengevaluasi aspek kunci: Pembalikan arah aliran P&rarr;A/B&rarr;T dan P&rarr;B/A&rarr;T serta peran posisi tengah netral pada katup 4/3.</p>
  <h4>Poin bahasan</h4><p>Pembalikan arah aliran P&rarr;A/B&rarr;T dan P&rarr;B/A&rarr;T serta peran posisi tengah netral pada katup 4/3.</p>
  <h4>Definisi &amp; notasi</h4><p>Spool land, undercut, chamber P/T/A/B; tekanan balik maksimum pada port T ($p_{T,\max}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi kecepatan silinder dua arah: $v_{ext}=Q/A_p$ dan $v_{ret}=Q/(A_p-A_r)$, pastikan aliran balik $Q_{ret}=v_{ret}A_p$ tidak melampaui kapasitas port T katup [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rasio luas piston terhadap anulus $2:1$ menghasilkan aliran balik dua kali lipat dari debit pompa saat retraksi; latihan: cek kebutuhan ukuran NG untuk aliran balik 80 L/min.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan gaya dan tekuk silinder dibahas lengkap di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; mendasari pemilihan pola tengah spool subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menentukan ukuran katup hanya dari debit pompa tanpa memperhitungkan efek amplifikasi aliran balik silinder diferensial.</p>
  </details>
  <details>
  <summary><h3>C. Variasi posisi tengah katup 4/3: closed, open, tandem, dan float</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Analisis hidrolik empat pola tengah populer serta dampaknya terhadap panas, tekanan pompa, dan kestabilan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Variasi posisi tengah katup 4/3: closed, open, tandem, dan float dan mengevaluasi aspek kunci: Analisis hidrolik empat pola tengah populer serta dampaknya terhadap panas, tekanan pompa, dan kestabilan beban.</p>
  <h4>Poin bahasan</h4><p>Analisis hidrolik empat pola tengah populer serta dampaknya terhadap panas, tekanan pompa, dan kestabilan beban.</p>
  <h4>Definisi &amp; notasi</h4><p>All-ports-blocked (closed), open center, tandem (P&rarr;T, A/B blocked), float (A/B&rarr;T, P blocked).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daya yang hilang bila pompa fixed-displacement 45 L/min tertahan pada relief 180 bar di closed center: $P = 13.50$ kW; bandingkan dengan tandem center pada $\Delta p = 4$ bar: $P = 0.30$ kW [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: motor hidrolik bermassa inersia besar memakai float center agar tidak terjadi lonjakan tekanan saat berhenti; latihan: pilih pola tengah untuk press dengan dua silinder paralel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katup proporsional 4/3 multi-kurva (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 2B dengan manajemen energi termal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai closed center bersama pompa fixed-displacement tanpa unloading, menyebabkan pemanasan oli cepat.</p>
  </details>
  <details>
  <summary><h3>D. Kondisi transisi spool: positive overlap, zero overlap, dan negative overlap</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengaruh lebar land spool dibanding lebar celah port terhadap lonjakan tekanan (water hammer) dan kebocoran transien.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Kondisi transisi spool: positive overlap, zero overlap, dan negative overlap dan mengevaluasi aspek kunci: Pengaruh lebar land spool dibanding lebar celah port terhadap lonjakan tekanan (water hammer) dan kebocoran transien.</p>
  <h4>Poin bahasan</h4><p>Pengaruh lebar land spool dibanding lebar celah port terhadap lonjakan tekanan (water hammer) dan kebocoran transien.</p>
  <h4>Definisi &amp; notasi</h4><p>Overlap $\delta_o$; underlap; crossover transition open vs closed; deadband mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi transisi: cocokkan waktu geser spool (tipikal 20&ndash;60 ms pada solenoid) dengan kebutuhan redaman kejut tekanan pada beban inersia [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: positive overlap menahan kebocoran saat diam tetapi memicu lonjakan tekanan saat perpindahan cepat; latihan: pilih tipe transisi untuk pengangkat beban dengan motor roda gigi.</p>
  <h4>Batas Cakupan</h4><p>Model transien kompresibilitas orde tinggi dibahas pada level buku servo/dinamika lanjutan.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke gaya aliran subbab Bab 3E dan kebocoran internal Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira semua simbol 4/3 pada skematik memiliki karakteristik transisi spool yang identik.</p>
  </details>
  <details>
  <summary><h3>E. Gaya balik, batasan tekanan port tangki (T), dan drainage eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Batas mekanis segel batang dorong solenoid pada port T dan kebutuhan jalur drain eksternal (Y).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Gaya balik, batasan tekanan port tangki (T), dan drainage eksternal dan mengevaluasi aspek kunci: Batas mekanis segel batang dorong solenoid pada port T dan kebutuhan jalur drain eksternal (Y).</p>
  <h4>Poin bahasan</h4><p>Batas mekanis segel batang dorong solenoid pada port T dan kebutuhan jalur drain eksternal (Y).</p>
  <h4>Definisi &amp; notasi</h4><p>Wet-pin solenoid vs dry-pin; batas tekanan port T (tipikal 160&ndash;210 bar wet-pin, lebih rendah pada versi lama); drain port Y/L.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: bila puncak tekanan port T dapat melampaui rating pabrikan akibat aliran balik tinggi atau katup seri, wajib pasang katup check pelindung atau jalur drain terpisah [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dua katup 4/3 diseri membuat port T katup pertama menanggung tekanan kerja katup kedua; latihan: hitung risiko pecahnya tabung inti solenoid jika $p_T$ mencapai 250 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas detail gulungan listrik/wiring kontroler PLC.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2; menjadi dasar pemilihan metode aktuasi pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan port T ke manifold bertekanan tinggi tanpa memeriksa batas tekanan statis tabung solenoid.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Metode Aktuasi Katup Arah dan Gaya Aliran</h2></summary>
<p><strong>Catatan:</strong> Membandingkan mekanisme penggerak manual, pegas, solenoid, dan pilot hidrolik beserta gaya aksial fluida yang memengaruhi perpindahan spool.</p>
  <details>
  <summary><h3>A. Aktuasi manual, mekanis (cam/roller), dan pengembalian pegas (spring return vs detent)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Karakteristik tuas tangan, tombol, roller cam, mekanisme centering pegas, dan pengunci detent pada unit kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Aktuasi manual, mekanis (cam/roller), dan pengembalian pegas (spring return vs detent) dan mengevaluasi aspek kunci: Karakteristik tuas tangan, tombol, roller cam, mekanisme centering pegas, dan pengunci detent pada unit kerja.</p>
  <h4>Poin bahasan</h4><p>Karakteristik tuas tangan, tombol, roller cam, mekanisme centering pegas, dan pengunci detent pada unit kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya aktuasi manual $F_m$; konstanta pegas $k_s$; detent notch; spring-centered vs spring-offset.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: pastikan mekanisme spring-centered kembali otomatis ke posisi aman saat operator melepas tuas; gunakan detent hanya bila proses mengizinkan operasi tanpa pengawasan [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup cam roller pada batas langkah mesin frais sebagai interlock mekanis; latihan: evaluasi risiko keselamatan katup 4/2 detent pada mesin press tangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas ergonomi kabin operator kendaraan berat.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 2; berlanjut ke aktuasi solenoid subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasang detent pada fungsi darurat yang seharusnya selalu kembali ke posisi netral/aman.</p>
  </details>
  <details>
  <summary><h3>B. Solenoid AC versus DC dan karakteristik wet-pin</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbedaan arus inrush AC, kejenuhan panas, gaya tarik awal/akhir, dan disipasi kalor oli pada desain wet-pin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Solenoid AC versus DC dan karakteristik wet-pin dan mengevaluasi aspek kunci: Perbedaan arus inrush AC, kejenuhan panas, gaya tarik awal/akhir, dan disipasi kalor oli pada desain wet-pin.</p>
  <h4>Poin bahasan</h4><p>Perbedaan arus inrush AC, kejenuhan panas, gaya tarik awal/akhir, dan disipasi kalor oli pada desain wet-pin.</p>
  <h4>Definisi &amp; notasi</h4><p>Tegangan 24 VDC / 230 VAC; duty cycle S1 (100%); arus inrush vs holding AC; waktu tanggap $t_{on}/t_{off}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhitungan arus DC: pada koil 24 VDC dengan daya 30 W, $I = 30/24 = 1{,}25$ A. Pada AC, spool macet mencegah penurunan arus inrush sehingga koil cepat terbakar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem otomatis modern memakai 24 VDC untuk keandalan switching dan perlindungan beban lebih; latihan: bandingkan risiko panas AC vs DC bila terjadi kontaminasi spool.</p>
  <h4>Batas Cakupan</h4><p>Rancangan driver PWM dan sirkuit snubber elektronik mendalam dibahas pada rumpun Elektronika Daya.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; digunakan kembali dalam pengantar proporsional Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menukar koil AC dan DC tanpa memperhatikan konstruksi inti magnetik atau membiarkan koil AC terenergi saat spool macet.</p>
  </details>
  <details>
  <summary><h3>C. Katup pilot-operated dua tingkat (two-stage): internal vs eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Prinsip penggunaan katup solenoid kecil (NG6) untuk menggerakkan spool utama besar (NG10/NG16/NG25/NG32).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Katup pilot-operated dua tingkat (two-stage): internal vs eksternal dan mengevaluasi aspek kunci: Prinsip penggunaan katup solenoid kecil (NG6) untuk menggerakkan spool utama besar (NG10/NG16/NG25/NG32).</p>
  <h4>Poin bahasan</h4><p>Prinsip penggunaan katup solenoid kecil (NG6) untuk menggerakkan spool utama besar (NG10/NG16/NG25/NG32).</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot stage, main stage; tekanan pilot minimum ($p_{pilot,\min} \approx 5$–$10$ bar); port X (pilot supply) dan Y (pilot drain).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan internal vs eksternal: bila pola tengah spool adalah open/tandem/float sehingga $p_P$ dapat turun di bawah $p_{pilot,\min}$, wajib memakai pilot eksternal X [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup NG25 tandem center gagal bergeser karena tekanan jalur P hampir nol saat netral; latihan: sketsa pemasangan back-pressure check valve 5 bar pada jalur P untuk pilot internal.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang simbol ISO 1219 pilot penuh (Buku 02).</p>
  <h4>Keterkaitan</h4><p>Mengacu pada ISO 4401:2005 Bab 1E; dipakai pada sizing Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melupakan drain eksternal port Y sehingga tekanan balik port T menghambat penggeseran spool utama.</p>
  </details>
  <details>
  <summary><h3>D. Gaya Bernoulli (flow force) stabil dan transien pada spool</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Asal fisis gaya aksial fluida yang cenderung menutup celah metering katup dan mengganggu kerja solenoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Gaya Bernoulli (flow force) stabil dan transien pada spool dan mengevaluasi aspek kunci: Asal fisis gaya aksial fluida yang cenderung menutup celah metering katup dan mengganggu kerja solenoid.</p>
  <h4>Poin bahasan</h4><p>Asal fisis gaya aksial fluida yang cenderung menutup celah metering katup dan mengganggu kerja solenoid.</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut jet $\theta \approx 69^\circ$; gaya aliran stasioner $F_{flow} = 2 C_d A \Delta p \cos\theta$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $\Delta p = 100$ bar, $A = 12$ mm&sup2;, $C_d = 0{,}62$, $\theta = 69^\circ$: $F_{flow} = 53.33$ N [S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: gaya aliran meningkat tajam pada laju alir tinggi sehingga solenoid kecil dapat gagal membuka penuh; latihan: hitung gaya aliran bila $\Delta p$ naik menjadi 150 bar.</p>
  <h4>Batas Cakupan</h4><p>Derivasi Navier-Stokes tiga dimensi untuk kompensasi kontur spool di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung ke kurva batas daya (switching envelope) katup pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira kapasitas katup hanya dibatasi oleh ukuran fisik port dan bukan oleh gaya aliran internal.</p>
  </details>
  <details>
  <summary><h3>E. Stiction, hydraulic lock, dan alur penyeimbang (balance grooves)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Fenomena penguncian radial spool akibat ketidaksejajaran geometris (taper) dan peran alur keliling penyeimbang tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Stiction, hydraulic lock, dan alur penyeimbang (balance grooves) dan mengevaluasi aspek kunci: Fenomena penguncian radial spool akibat ketidaksejajaran geometris (taper) dan peran alur keliling penyeimbang tekanan.</p>
  <h4>Poin bahasan</h4><p>Fenomena penguncian radial spool akibat ketidaksejajaran geometris (taper) dan peran alur keliling penyeimbang tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya gesek diam (hydraulic lock); tapered spool; alur melingkar (circumferential relief grooves).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pencegahan: gunakan 2&ndash;4 alur penyeimbang pada land panjang dan jaga kebersihan fluida sesuai target ISO 4406 agar partikel silika tidak mengganjal celah 3&ndash;8 &mu;m [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup jarang dioperasikan (standby lama) mengalami lonjakan gaya gesek saat dipicu; latihan: analisis dampak kontaminasi partikel 4&ndash;6 &mu;m terhadap silting spool.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur honing dan toleransi mesin CNC secara detail.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 3D; menjadi fondasi analisis kebocoran dan keausan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan tegangan solenoid secara paksa untuk mematahkan hydraulic lock tanpa membersihkan sumber kontaminasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Antarmuka ISO 4401:2005, Sizing, dan Kurva Batas Katup Arah</h2></summary>
<p><strong>Catatan:</strong> Menerapkan standar mounting ISO 4401:2005, membaca kurva batas daya switching, dan menentukan ukuran nominal (NG/CETOP) yang tepat.</p>
  <details>
  <summary><h3>A. Geometri permukaan pasang ISO 4401:2005 (NG6, NG10, NG16, NG25, NG32)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Kode identifikasi ukuran 02, 03, 05, 07, 08, 10 beserta diameter port maksimum dan toleransi kerataan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Geometri permukaan pasang ISO 4401:2005 (NG6, NG10, NG16, NG25, NG32) dan mengevaluasi aspek kunci: Kode identifikasi ukuran 02, 03, 05, 07, 08, 10 beserta diameter port maksimum dan toleransi kerataan.</p>
  <h4>Poin bahasan</h4><p>Kode identifikasi ukuran 02, 03, 05, 07, 08, 10 beserta diameter port maksimum dan toleransi kerataan.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4401-03 (NG6 / D03), ISO 4401-05 (NG10 / D05), 07 (NG16), 08 (NG25), 10 (NG32); $R_a \le 0{,}8\,\mu$m; flatness $0{,}01$ mm/100 mm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel pemeriksaan cepat diameter port maksimum ISO 4401:2005: kode 02 = 4,5 mm; 03 = 7,5 mm; 05 = 11,2 mm; 07 = 17,5 mm; 08 = 25 mm; 10 = 32 mm [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memilih ukuran NG6 untuk sistem hingga ~60 L/min dan NG10 untuk aliran lebih tinggi agar $\Delta p$ terkendali; latihan: verifikasi apakah katup kode 03 kompatibel dengan manifold D03 pabrikan berbeda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggambar ulang seluruh tabel koordinat lubang baut penuh (lihat dokumen resmi ISO 4401:2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1E dan Bab 3; dipakai pada perancangan stack modular Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan toleransi kerataan subplate sehingga O-ring terjepit atau bocor saat torsi baut penuh.</p>
  </details>
  <details>
  <summary><h3>B. Membaca operating envelope (performance limits) katup solenoid</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Interpretasi grafik batas $p$ vs $Q$ yang diizinkan agar spool tetap mampu bergeser dan kembali dengan pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Membaca operating envelope (performance limits) katup solenoid dan mengevaluasi aspek kunci: Interpretasi grafik batas $p$ vs $Q$ yang diizinkan agar spool tetap mampu bergeser dan kembali dengan pegas.</p>
  <h4>Poin bahasan</h4><p>Interpretasi grafik batas $p$ vs $Q$ yang diizinkan agar spool tetap mampu bergeser dan kembali dengan pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Operating limit curve; kode simbol spool (mis. E, G, H, J); daya switching maksimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi envelope: plot titik operasi $(Q_{maks}, p_{maks})$ pada kurva katalog sesuai tipe spool spesifik dan suhu oli 40&ndash;50 &deg;C, lalu pastikan titik berada di bawah batas aman [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup NG6 mungkin mampu 350 bar pada 20 L/min tetapi hanya ~160 bar pada 60 L/min untuk spool tertentu; latihan: cek perubahan batas saat debit balik meningkat akibat silinder diferensial.</p>
  <h4>Batas Cakupan</h4><p>Kurva kinerja dinamis berbasis respons frekuensi proporsional dibahas di Bab 13.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan gaya aliran Bab 3D dengan pemilihan ukuran Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Membaca batas tekanan katalog statis (350 bar) sebagai tekanan yang aman untuk semua nilai debit kerja.</p>
  </details>
  <details>
  <summary><h3>C. Pemilihan ukuran katup berdasarkan kecepatan aliran dan batas rugi tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pendekatan perhitungan kecepatan fluida di port katup dan alokasi $\Delta p$ maksimum per komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pemilihan ukuran katup berdasarkan kecepatan aliran dan batas rugi tekanan dan mengevaluasi aspek kunci: Pendekatan perhitungan kecepatan fluida di port katup dan alokasi $\Delta p$ maksimum per komponen.</p>
  <h4>Poin bahasan</h4><p>Pendekatan perhitungan kecepatan fluida di port katup dan alokasi $\Delta p$ maksimum per komponen.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan aliran $v = Q/A$; batas panduan saluran kerja 3&ndash;6 m/s; rugi tekanan target $\Delta p \le 3$–$5$ bar per lintasan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $Q=30$ L/min ($5\times 10^{-4}$ m&sup3;/s) melalui port diameter $d=7{,}5$ mm ($A=44{,}2$ mm&sup2;): $v = 11{,}3$ m/s (cukup tinggi, sehingga NG6 untuk 60 L/min menghasilkan $\Delta p$ signifikan) [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan rugi daya antara NG6 dan NG10 pada debit kontinu 50 L/min; latihan: hitung penghematan daya tahunan bila $\Delta p$ turun dari 12 bar menjadi 3 bar (8 jam/hari, 250 hari/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung rugi gesekan seluruh jaringan pipa hidrolik.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 1D dan menjadi input pemilihan katup tekanan dan aliran.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran katup terkecil hanya untuk menghemat harga beli awal tanpa memperhitungkan biaya listrik panas.</p>
  </details>
  <details>
  <summary><h3>D. Konfigurasi sandwich / stack modular di atas dudukan ISO 4401</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Konsep susunan vertikal katup pengatur tekanan/aliran modular di antara subplate dan katup arah ISO 4401.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Konfigurasi sandwich / stack modular di atas dudukan ISO 4401 dan mengevaluasi aspek kunci: Konsep susunan vertikal katup pengatur tekanan/aliran modular di antara subplate dan katup arah ISO 4401.</p>
  <h4>Poin bahasan</h4><p>Konsep susunan vertikal katup pengatur tekanan/aliran modular di antara subplate dan katup arah ISO 4401.</p>
  <h4>Definisi &amp; notasi</h4><p>Sandwich plate; tie-bolt panjang; urutan tumpukan (check &rarr; throttle &rarr; reducing &rarr; DCV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur urutan tumpukan aman: letakkan komponen yang harus merespons beban sedekat mungkin dengan aktuator (mis. pilot-operated check di bawah DCV) dan verifikasi panjang ulir baut sesuai spesifikasi torsi [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengurangi jumlah fitting selang dan potensi kebocoran eksternal pada panel kontrol industri; latihan: susun tumpukan untuk membatasi kecepatan dua arah dan menahan beban.</p>
  <h4>Batas Cakupan</h4><p>Katup cartridge screw-in dan logic element cavity tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ISO 4401 (DCV) dengan ISO 5781 (PCV/FCV) pada Bab 5&ndash;11.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk terlalu banyak sandwich plate tanpa memperhitungkan lendutan baut atau rugi tekanan kumulatif.</p>
  </details>
  <details>
  <summary><h3>E. Torsi pengencangan baut, pemilihan O-ring, dan pencegahan kebocoran eksternal</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengaruh kekencangan baut mounting yang tidak merata terhadap distorsi badan katup dan kemacetan spool.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Torsi pengencangan baut, pemilihan O-ring, dan pencegahan kebocoran eksternal dan mengevaluasi aspek kunci: Pengaruh kekencangan baut mounting yang tidak merata terhadap distorsi badan katup dan kemacetan spool.</p>
  <h4>Poin bahasan</h4><p>Pengaruh kekencangan baut mounting yang tidak merata terhadap distorsi badan katup dan kemacetan spool.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi pengencangan $M_t$; pola silang (cross-pattern); O-ring NBR/FKM Shore 90; extrusion gap.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemasangan: bersihkan port, lumasi O-ring tipis dengan fluida sistem, kencangkan baut secara bertahap dengan pola silang menggunakan kunci torsi terkalibrasi sesuai lembar data pabrikan [S1][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengencangan berlebih pada NG6 dapat membengkokkan rumah katup sehingga spool seret saat panas; latihan: pilih material O-ring NBR vs FKM untuk oli sintetis suhu 95 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan kelelahan baut secara lengkap (rumpun Kekuatan Material).</p>
  <h4>Keterkaitan</h4><p>Aspek keandalan fisik sebelum masuk ke katup tekanan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut dengan impact wrench atau tanpa pola silang sehingga terjadi kebocoran eksternal.</p>
  </details>
  <details>
  <summary><h3>F. Studi kasus ringkas: pemilihan katup arah untuk unit press hidrolik 25 ton</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Contoh terintegrasi dari kebutuhan gaya/kecepatan press ke spesifikasi katup arah 4/3, pola tengah, dan ukuran NG.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Studi kasus ringkas: pemilihan katup arah untuk unit press hidrolik 25 ton dan mengevaluasi aspek kunci: Contoh terintegrasi dari kebutuhan gaya/kecepatan press ke spesifikasi katup arah 4/3, pola tengah, dan ukuran NG.</p>
  <h4>Poin bahasan</h4><p>Contoh terintegrasi dari kebutuhan gaya/kecepatan press ke spesifikasi katup arah 4/3, pola tengah, dan ukuran NG.</p>
  <h4>Definisi &amp; notasi</h4><p>Debit pompa, rasio area silinder, arus balik puncak, margin tekanan kerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Verifikasi: pastikan aliran balik retraksi $Q_{ret}$ masuk dalam kurva operating limit katup terpilih dan pola tengah meminimalkan pemanasan saat idle [S1][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan opsi NG6 pilot-internal vs NG10 pilot-eksternal untuk press berkecepatan tinggi; latihan: revisi pilihan bila suhu lingkungan naik ke 45 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Rancangan rangka press dan silinder berada di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 1&ndash;4 sebelum memasuki keluarga katup tekanan Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan verifikasi arus balik retraksi yang jauh lebih besar daripada debit maju.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Katup Pembatas Tekanan (Pressure Relief Valve)</h2></summary>
<p><strong>Catatan:</strong> Membahas fungsi pengaman utama sistem hidrolik: katup relief kerja langsung (direct-acting) dan kerja pilot (pilot-operated).</p>
  <details>
  <summary><h3>A. Fungsi relief valve sebagai katup pengaman tekanan maksimum sistem</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Posisi wajib di antara pompa dan aktuator, batas cracking pressure, dan perlindungan terhadap overpressure.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Fungsi relief valve sebagai katup pengaman tekanan maksimum sistem dan mengevaluasi aspek kunci: Posisi wajib di antara pompa dan aktuator, batas cracking pressure, dan perlindungan terhadap overpressure.</p>
  <h4>Poin bahasan</h4><p>Posisi wajib di antara pompa dan aktuator, batas cracking pressure, dan perlindungan terhadap overpressure.</p>
  <h4>Definisi &amp; notasi</h4><p>Cracking pressure $p_{cr}$; full-flow pressure $p_{set}$; override pressure $\Delta p_{ov} = p_{set} - p_{cr}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Margin penyetelan standar: atur $p_{set}$ sebesar 10&ndash;15% di atas tekanan kerja maksimum aktuator agar katup tidak membuka prematur selama operasi normal [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beban kerja memerlukan 160 bar; atur relief pada 180&ndash;185 bar dan periksa batas maksimum pompa; latihan: hitung override bila cracking pada 165 bar dan full-flow pada 185 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup bursting disc atau accumulator safety block spesifik boiler/bejana tekan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1; fondasi seluruh katup tekanan Bab 6&ndash;10.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan kerja sistem ditentukan oleh pompa, bukan oleh beban dan batas relief valve.</p>
  </details>
  <details>
  <summary><h3>B. Relief valve direct-acting: gaya pegas, luas efektif, dan override tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Keseimbangan gaya hidrostatik $p A$ terhadap gaya pegas $k(x_0 + x)$ serta alasan direct-acting memiliki kurva $p$–$Q$ curam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Relief valve direct-acting: gaya pegas, luas efektif, dan override tinggi dan mengevaluasi aspek kunci: Keseimbangan gaya hidrostatik $p A$ terhadap gaya pegas $k(x_0 + x)$ serta alasan direct-acting memiliki kurva $p$–$Q$ curam.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan gaya hidrostatik $p A$ terhadap gaya pegas $k(x_0 + x)$ serta alasan direct-acting memiliki kurva $p$–$Q$ curam.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta pegas $k$; pratekan $x_0$; langkah angkat $x$; hysteresis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari $p A = k(x_0 + x)$, kenaikan bukaan $x$ otomatis menaikkan tekanan: pada $A=50$ mm&sup2; dan $k=120$ N/mm, langkah 1,5 mm menambah tekanan $\Delta p = (120\times 1{,}5)/(50\times 10^{-6})/10^5 = 36$ bar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: direct-acting unggul karena waktu respons sangat cepat (5&ndash;15 ms) untuk menahan lonjakan tekanan transien; latihan: tentukan kekakuan pegas yang dibutuhkan untuk $\Delta p_{ov} \le 20$ bar.</p>
  <h4>Batas Cakupan</h4><p>Model getaran chatter dinamis dibahas di subbab E.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; dibandingkan dengan tipe pilot-operated di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai direct-acting sebagai katup utama pada debit besar sehingga override menjadi terlalu tinggi dan boros energi.</p>
  </details>
  <details>
  <summary><h3>C. Relief valve pilot-operated (balanced piston): akurasi dan override rendah</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Arsitektur dua tingkat (orifice pengimbang, piston utama berpegas lemah, katup pilot kerucut) yang menjaga tekanan hampir datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Relief valve pilot-operated (balanced piston): akurasi dan override rendah dan mengevaluasi aspek kunci: Arsitektur dua tingkat (orifice pengimbang, piston utama berpegas lemah, katup pilot kerucut) yang menjaga tekanan hampir datar.</p>
  <h4>Poin bahasan</h4><p>Arsitektur dua tingkat (orifice pengimbang, piston utama berpegas lemah, katup pilot kerucut) yang menjaga tekanan hampir datar.</p>
  <h4>Definisi &amp; notasi</h4><p>Orifice balancing; main poppet; pilot poppet; port vent (remote control).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip keseimbangan: saat pilot tertutup, tekanan atas dan bawah piston utama sama sehingga pegas lemah (2&ndash;5 bar) menahan poppet; saat pilot membuka, beda tekanan melampaui gaya pegas sehingga seluruh debit dialirkan ke tangki [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kurva tekanan pilot-operated hanya naik ~5&ndash;10 bar dari cracking hingga aliran penuh 200 L/min; latihan: bandingkan override 10 bar vs 40 bar terhadap daya panas berlebih.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain cartridge dua arah detail.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan subbab B; memfasilitasi fitur remote venting subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyumbat orifice balancing dengan partikel kecil sehingga relief valve gagal membuka dan tekanan meledak.</p>
  </details>
  <details>
  <summary><h3>D. Remote control dan fungsi unloading melalui port vent</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengendalian tekanan relief jarak jauh menggunakan katup pilot kecil atau pengosongan pompa bertekanan rendah via solenoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Remote control dan fungsi unloading melalui port vent dan mengevaluasi aspek kunci: Pengendalian tekanan relief jarak jauh menggunakan katup pilot kecil atau pengosongan pompa bertekanan rendah via solenoid.</p>
  <h4>Poin bahasan</h4><p>Pengendalian tekanan relief jarak jauh menggunakan katup pilot kecil atau pengosongan pompa bertekanan rendah via solenoid.</p>
  <h4>Definisi &amp; notasi</h4><p>Port vent X; katup solenoid 2/2 venting; remote relief setting $p_{remote} \le p_{main}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan penting: tekanan remote hanya dapat diturunkan di bawah setelan pegas pilot lokal katup utama; bila port vent dibuka ke tangki, tekanan sistem turun ke level cracking pegas utama (~2&ndash;5 bar) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin injeksi plastik memakai beberapa setelan tekanan berbeda dengan satu relief utama; latihan: hitung penghematan daya saat pump idling di-vent ke 4 bar vs tertahan 210 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem PLC pengatur urutan siklus.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5C dengan unloading valve Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup remote dengan setelan lebih tinggi dari relief lokal dan berharap tekanan sistem ikut naik.</p>
  </details>
  <details>
  <summary><h3>E. Kehilangan daya termal, kebisingan, dan pencegahan chatter pada relief valve</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Transformasi energi hidrolik menjadi panas saat relief membuka kontinu dan diagnosis osilasi mekanis (whistling/chatter).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Kehilangan daya termal, kebisingan, dan pencegahan chatter pada relief valve dan mengevaluasi aspek kunci: Transformasi energi hidrolik menjadi panas saat relief membuka kontinu dan diagnosis osilasi mekanis (whistling/chatter).</p>
  <h4>Poin bahasan</h4><p>Transformasi energi hidrolik menjadi panas saat relief membuka kontinu dan diagnosis osilasi mekanis (whistling/chatter).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pemanasan fluida $\dot{Q}_h = P_{loss}$; frekuensi pribadi pegas; aerasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 210 bar dan 60 L/min, daya terbuang sebagai panas adalah 21,00 kW — setara pemanas industri besar yang akan mendidihkan oli bila tanpa pendingin [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bunyi berderak tajam menandakan chatter akibat debit terlalu kecil dibanding ukuran katup atau resonansi pipa; latihan: periksa apakah ukuran relief sesuai debit minimum katalog.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kapasitas heat exchanger/oil cooler dibahas pada rumpun Perpindahan Panas/unit daya.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 5; relevan terhadap efisiensi energi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan relief valve berfungsi sebagai pengatur tekanan kerja kontinu, bukan sebagai pengaman atau batas puncak sesaat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Katup Penurun Tekanan (Pressure-Reducing Valve)</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan pengaturan tekanan cabang sekunder yang lebih rendah dari saluran utama beserta kebutuhan mutlak jalur drain eksternal.</p>
  <details>
  <summary><h3>A. Perbedaan mendasar relief valve (NC) vs reducing valve (NO)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Sensing tekanan hilir (downstream), posisi normal terbuka, dan peran isolasi tekanan tinggi hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Perbedaan mendasar relief valve (NC) vs reducing valve (NO) dan mengevaluasi aspek kunci: Sensing tekanan hilir (downstream), posisi normal terbuka, dan peran isolasi tekanan tinggi hulu.</p>
  <h4>Poin bahasan</h4><p>Sensing tekanan hilir (downstream), posisi normal terbuka, dan peran isolasi tekanan tinggi hulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Normally Open (NO); sensing hilir; port P (inlet), A (reduced outlet), Y/L (external drain).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi fungsi: relief membatasi tekanan hulu dengan membuang debit ke tangki; reducing membatasi tekanan hilir dengan mencekik aliran masuk dari hulu [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rangkaian penjepit (clamping) 60 bar yang disuplai dari manifold utama 200 bar; latihan: gambar arah panah sensing dan verifikasi posisi pegas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang konstruksi dasar relief valve Bab 5.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 5; menjadi dasar operasi drain subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menukar fungsi reducing valve dengan relief valve sehingga cabang sekunder mengalami tekanan penuh sistem.</p>
  </details>
  <details>
  <summary><h3>B. Kewajiban mutlak jalur drain eksternal (port Y) dan efek tekanan balik</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Alasan fisik mengapa ruang pegas reducing valve tidak boleh dibuang ke port A dan dampaknya bila jalur Y tersumbat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Kewajiban mutlak jalur drain eksternal (port Y) dan efek tekanan balik dan mengevaluasi aspek kunci: Alasan fisik mengapa ruang pegas reducing valve tidak boleh dibuang ke port A dan dampaknya bila jalur Y tersumbat.</p>
  <h4>Poin bahasan</h4><p>Alasan fisik mengapa ruang pegas reducing valve tidak boleh dibuang ke port A dan dampaknya bila jalur Y tersumbat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan drain $p_Y$; luas piston $A$; persamaan kesetimbangan $p_A = p_{spring} + p_Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila saluran drain tersumbat sehingga $p_Y$ naik akibat kebocoran internal, maka $p_A$ ikut meningkat tak terkendali hingga sama dengan tekanan hulu $p_P$ [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengalirkan drain eksternal langsung ke tangki dengan pipa berdiameter memadai dan tanpa check valve balik; latihan: hitung kenaikan $p_A$ jika $p_Y$ tertahan 25 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perhitungan jaringan manifold drain penuh.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; relevan untuk troubleshooting Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menutup plug port drain Y saat pemasangan, membuat reducing valve kehilangan kemampuan mengatur tekanan.</p>
  </details>
  <details>
  <summary><h3>C. Tipe 2-way versus 3-way (relieving) pressure-reducing valve</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbedaan kemampuan melepas kenaikan tekanan cabang sekunder akibat gaya balik beban eksternal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Tipe 2-way versus 3-way (relieving) pressure-reducing valve dan mengevaluasi aspek kunci: Perbedaan kemampuan melepas kenaikan tekanan cabang sekunder akibat gaya balik beban eksternal.</p>
  <h4>Poin bahasan</h4><p>Perbedaan kemampuan melepas kenaikan tekanan cabang sekunder akibat gaya balik beban eksternal.</p>
  <h4>Definisi &amp; notasi</h4><p>2-way reducing (tanpa jalur buang); 3-way relieving (port T tambahan ke tangki).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keputusan desain: gunakan tipe 3-way apabila beban eksternal dapat mendorong aktuator kembali dan memampatkan fluida cabang hingga melebihi setelan $p_A$ [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem pengimbang tegangan gulungan kertas (web tension) memakai 3-way agar tekanan berlebih langsung dibuang; latihan: prediksi bahaya pada silinder klem bila memakai 2-way dan gaya pemotongan mendorong mundur.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain katup pengurang tekanan gas pneumatik.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 6A&ndash;B; dipakai dalam analisis aliran balik subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memilih 2-way reducing pada beban reaktif yang dapat menciptakan efek intensifikasi tekanan di sisi sekunder.</p>
  </details>
  <details>
  <summary><h3>D. Bypass check valve internal untuk aliran balik bebas</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Fungsi integral check valve paralel agar aliran dari aktuator kembali ke manifold tanpa mencekik melalui reducing valve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Bypass check valve internal untuk aliran balik bebas dan mengevaluasi aspek kunci: Fungsi integral check valve paralel agar aliran dari aktuator kembali ke manifold tanpa mencekik melalui reducing valve.</p>
  <h4>Poin bahasan</h4><p>Fungsi integral check valve paralel agar aliran dari aktuator kembali ke manifold tanpa mencekik melalui reducing valve.</p>
  <h4>Definisi &amp; notasi</h4><p>Integral reverse free-flow check; tekanan retak check ($\approx 0{,}3$–$1{,}0$ bar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: saat katup 4/3 membalik arah retraksi, periksa bahwa fluida mengalir dari port A ke P melewati check valve internal tanpa kehilangan energi berlebih [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reducing valve pada jalur extend silinder penjepit agar gaya klem terukur tetapi retraksi tetap cepat; latihan: hitung dampak jika bypass check dipasang terbalik.</p>
  <h4>Batas Cakupan</h4><p>Karakteristik check valve mandiri dibahas penuh di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 6 ke integrasi sirkuit kerja ganda Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang reducing valve tanpa bypass check di jalur kerja dua arah sehingga laju retraksi tersendat.</p>
  </details>
  <details>
  <summary><h3>E. Standar dudukan ISO 5781:2016 dan stabilitas tekanan cabang sekunder</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pola pemasangan modular ISO 5781 untuk katup reducing, rugi daya pencekikan, dan efek fluktuasi tekanan hulu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Standar dudukan ISO 5781:2016 dan stabilitas tekanan cabang sekunder dan mengevaluasi aspek kunci: Pola pemasangan modular ISO 5781 untuk katup reducing, rugi daya pencekikan, dan efek fluktuasi tekanan hulu.</p>
  <h4>Poin bahasan</h4><p>Pola pemasangan modular ISO 5781 untuk katup reducing, rugi daya pencekikan, dan efek fluktuasi tekanan hulu.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 5781:2016; daya panas $P = (p_P - p_A) Q_A$; margin tekanan minimum $\Delta p \ge 10$–$15$ bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $p_P = 200$ bar, $p_A = 60$ bar, $Q_A = 12$ L/min: rugi daya termal adalah $P = 2.80$ kW [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjaga tekanan hulu minimal 15 bar di atas $p_A$ agar valve tidak berosilasi atau jatuh ke daerah tidak teratur; latihan: hitung efisiensi cabang sekunder ($60/200 = 30\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup alternatif pompa terpisah untuk tekanan rendah.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6; berlanjut ke sequence valve Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai reducing valve untuk menurunkan tekanan 90% pada debit sangat besar alih-alih memakai pompa terpisah/dual-pressure.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Katup Urutan (Sequence Valve)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mekanisme pengurutan gerak multi-aktuator berdasarkan ambang tekanan dan kebutuhan jalur drain eksternal.</p>
  <details>
  <summary><h3>A. Prinsip kerja sequence valve dalam otomatisasi urutan hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengalirkan daya ke cabang sekunder hanya setelah tekanan cabang primer mencapai nilai ambang $p_{seq}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Prinsip kerja sequence valve dalam otomatisasi urutan hidrolik dan mengevaluasi aspek kunci: Mengalirkan daya ke cabang sekunder hanya setelah tekanan cabang primer mencapai nilai ambang $p_{seq}$.</p>
  <h4>Poin bahasan</h4><p>Mengalirkan daya ke cabang sekunder hanya setelah tekanan cabang primer mencapai nilai ambang $p_{seq}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Normally Closed (NC); sensing hulu internal; port drain eksternal Y wajib.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja: (1) silinder A bergerak dan menjepit benda kerja hingga tekanan naik mencapai $p_{seq}$; (2) sequence valve membuka; (3) silinder B bergerak melakukan operasi pemboran/pengepresan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem klem-lalu-bor (clamp-then-drill) tanpa sensor limit switch listrik; latihan: tentukan urutan jika $p_{seq}$ disetel terlalu rendah dibanding gaya gesek klem.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemrograman urutan PLC atau sensor proksimitas elektronik.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 5&ndash;6; digunakan pada sistem sinkronisasi berbasis tekanan.</p>
  <h4>Kesalahan umum</h4><p>Mengira urutan gerakan terjadi karena perbedaan ukuran silinder semata tanpa mekanisme penahan tekanan.</p>
  </details>
  <details>
  <summary><h3>B. Perbedaan kritis drain eksternal sequence valve vs internal drain relief valve</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengapa tekanan di port sekunder sequence valve tidak boleh memasuki ruang pegas dan merusak setelan urutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Perbedaan kritis drain eksternal sequence valve vs internal drain relief valve dan mengevaluasi aspek kunci: Mengapa tekanan di port sekunder sequence valve tidak boleh memasuki ruang pegas dan merusak setelan urutan.</p>
  <h4>Poin bahasan</h4><p>Mengapa tekanan di port sekunder sequence valve tidak boleh memasuki ruang pegas dan merusak setelan urutan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan sekunder $p_B$; persamaan buka $p_A = p_{spring} + p_Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila dipakai internal drain, tekanan kerja silinder B menambah beban pegas sehingga katup menutup prematur atau menaikkan tekanan buka ke $p_{spring} + p_B$ [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghubungkan port Y terpisah ke tangki membuat sequence valve akurat di semua beban cabang sekunder; latihan: analisis kegagalan jika teknisi memasang relief valve biasa sebagai sequence valve.</p>
  <h4>Batas Cakupan</h4><p>Desain blok manifold bersama dibahas terpisah.</p>
  <h4>Keterkaitan</h4><p>Paralel dengan analisis drain eksternal reducing valve Bab 6B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan relief valve bertipe internal drain untuk fungsi sequence karena kemiripan simbol luarnya.</p>
  </details>
  <details>
  <summary><h3>C. Margin tekanan antara sequence valve, beban primer, dan relief valve utama</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Menentukan jendela tekanan agar klem tetap aman, urutan tidak terlompat, dan relief tidak membuka prematur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Margin tekanan antara sequence valve, beban primer, dan relief valve utama dan mengevaluasi aspek kunci: Menentukan jendela tekanan agar klem tetap aman, urutan tidak terlompat, dan relief tidak membuka prematur.</p>
  <h4>Poin bahasan</h4><p>Menentukan jendela tekanan agar klem tetap aman, urutan tidak terlompat, dan relief tidak membuka prematur.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan gerak bebas $p_{free}$; tekanan klem $p_{clamp}$; $p_{seq}$; tekanan relief $p_{relief}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan bertingkat: $p_{free} \le p_{clamp} - 15\text{ bar}$; $p_{seq} \ge p_{clamp} + 15\text{ bar}$; $p_{relief} \ge p_{seq} + 15\text{ bar}$ dengan jarak minimal 15&ndash;25 bar antar tingkat untuk mengakomodasi override dan fluktuasi viskositas [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: $p_{clamp} = 80$ bar, $p_{seq} = 105$ bar, kerja cabang B maksimum 140 bar, $p_{relief} = 165$ bar; latihan: evaluasi apa yang terjadi bila friksi silinder A melonjak ke 110 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup kompensasi suhu oli otomatis.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5A dan Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Menyetel $p_{seq}$ terlalu dekat dengan $p_{relief}$ sehingga cabang B selalu kelaparan debit.</p>
  </details>
  <details>
  <summary><h3>D. Bypass check valve internal untuk urutan balik yang terkendali</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Memastikan jalur balik fluida tidak terhalang sequence valve serta cara merancang pelepasan urutan mundur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Bypass check valve internal untuk urutan balik yang terkendali dan mengevaluasi aspek kunci: Memastikan jalur balik fluida tidak terhalang sequence valve serta cara merancang pelepasan urutan mundur.</p>
  <h4>Poin bahasan</h4><p>Memastikan jalur balik fluida tidak terhalang sequence valve serta cara merancang pelepasan urutan mundur.</p>
  <h4>Definisi &amp; notasi</h4><p>Reverse free-flow check; urutan mundur B dulu lalu A (reverse sequencing).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dua katup sequence: pasang katup sequence pertama pada jalur maju ke B dan katup sequence kedua pada jalur balik ke A agar alat bor ditarik penuh sebelum klem dilepas [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencegah pahat bor patah akibat klem terbuka saat pahat masih di dalam lubang benda kerja; latihan: telusuri jalur fluida pada setiap langkah siklus.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katup timing pneumatik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan unloading dan counterbalance di Bab 8&ndash;9.</p>
  <h4>Kesalahan umum</h4><p>Melupakan jalur balik aman sehingga silinder primer dan sekunder bergerak bersamaan saat retract.</p>
  </details>
  <details>
  <summary><h3>E. Keunggulan, keterbatasan, dan perbandingan dengan sensor limit switch elektrik</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Kapan sequencing hidrolik lebih andal (lingkungan eksplosif, tanpa listrik) dibanding kendali elektro-hidrolik berbasis posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Keunggulan, keterbatasan, dan perbandingan dengan sensor limit switch elektrik dan mengevaluasi aspek kunci: Kapan sequencing hidrolik lebih andal (lingkungan eksplosif, tanpa listrik) dibanding kendali elektro-hidrolik berbasis posisi.</p>
  <h4>Poin bahasan</h4><p>Kapan sequencing hidrolik lebih andal (lingkungan eksplosif, tanpa listrik) dibanding kendali elektro-hidrolik berbasis posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi urutan berbasis tekanan vs berbasis posisi; sensitivitas lonjakan beban mendadak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi risiko: bila silinder A macet sebelum mencapai posisi ujung namun tekanan naik mencapai $p_{seq}$, sequence valve tetap memicu silinder B &mdash; berisiko tabrakan perkakas [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin di zona rawan ledakan (mining/kimia) lebih menyukai sequencing hidrolik; latihan: tentukan titik inspeksi tambahan jika urutan kritis terhadap keselamatan manusia.</p>
  <h4>Batas Cakupan</h4><p>Sertifikasi ATEX elektrik di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7; menjadi transisi ke katup unloading Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan sequence valve sebagai jaminan posisi mekanis penuh ketika kemacetan atau benda kerja salah pasang dapat menaikkan tekanan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Katup Pengosong Beban (Unloading Valve)</h2></summary>
<p><strong>Catatan:</strong> Mempelajari teknik penghematan daya dan pencegahan panas pada sistem pompa ganda (Hi-Lo) dan pengisian akumulator melalui unloading valve.</p>
  <details>
  <summary><h3>A. Fungsi unloading valve: membuang debit pompa ke tangki pada tekanan rendah</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbedaan mendasar antara memotong daya (unloading) dan mendisipasi daya (relief) saat tidak ada aliran kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Fungsi unloading valve: membuang debit pompa ke tangki pada tekanan rendah dan mengevaluasi aspek kunci: Perbedaan mendasar antara memotong daya (unloading) dan mendisipasi daya (relief) saat tidak ada aliran kerja.</p>
  <h4>Poin bahasan</h4><p>Perbedaan mendasar antara memotong daya (unloading) dan mendisipasi daya (relief) saat tidak ada aliran kerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Remote pilot port X; tekanan unload ($\approx 2$–$5$ bar); efisiensi siklus idle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pompa 50 L/min pada relief 160 bar membuang 13.33 kW; dengan unloading valve pada 4 bar, daya turun menjadi 0.33 kW (hemat 97.5%) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem accumulator charging atau press dengan dwell time panjang; latihan: hitung penghematan energi harian (kWh) bila siklus dwell 60% selama 10 jam operasi.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ukuran gas akumulator berada di luar bab ini (Buku 07/08).</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 5; menjadi dasar sirkuit Hi-Lo subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan simbol unloading dengan sequence valve tanpa memeriksa apakah port X berasal dari jalur eksternal (remote pilot).</p>
  </details>
  <details>
  <summary><h3>B. Sirkuit pompa ganda Hi-Lo (high-flow low-pressure &amp; low-flow high-pressure)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Arsitektur pompa besar untuk gerakan cepat (approach) dan pompa kecil untuk gaya tekan tinggi (pressing).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Sirkuit pompa ganda Hi-Lo (high-flow low-pressure &amp; low-flow high-pressure) dan mengevaluasi aspek kunci: Arsitektur pompa besar untuk gerakan cepat (approach) dan pompa kecil untuk gaya tekan tinggi (pressing).</p>
  <h4>Poin bahasan</h4><p>Arsitektur pompa besar untuk gerakan cepat (approach) dan pompa kecil untuk gaya tekan tinggi (pressing).</p>
  <h4>Definisi &amp; notasi</h4><p>Pompa volume besar $Q_1$, pompa volume kecil $Q_2$; check valve pemisah; tekanan alih $p_{cut-out}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat beban di bawah $p_{cut-out}$, kedua pompa memasok $Q_1 + Q_2$. Saat beban $\ge p_{cut-out}$, unloading valve membuang $Q_1$ ke tangki sementara check valve menutup agar $Q_2$ membangun tekanan kerja hingga $p_{relief}$ [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: press butuh 60 L/min saat mendekat (20 bar) dan 10 L/min saat mengepres (200 bar); daya motor turun drastis dari ~20 kW menjadi ~3,3 kW (daya hidrolik murni; daya poros motor $\approx 3{,}92\text{ kW}$ pada $\eta = 0{,}85$); latihan: hitung daya kedua pompa pada titik peralihan.</p>
  <h4>Batas Cakupan</h4><p>Sizing motor listrik penggerak utama dibahas di buku pompa/unit daya (Buku 03/04).</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; berlanjut ke aplikasi akumulator subbab C.</p>
  <h4>Kesalahan umum</h4><p>Melupakan check valve isolasi antara saluran pompa besar dan kecil sehingga tekanan tinggi bocor balik ke unloading valve.</p>
  </details>
  <details>
  <summary><h3>C. Sirkuit akumulator-unloading: cut-in, cut-out, dan hysteresis diferensial</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Menjaga tekanan pengisian akumulator dalam pita sempit tanpa siklus on/off (hunting) yang terlalu cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Sirkuit akumulator-unloading: cut-in, cut-out, dan hysteresis diferensial dan mengevaluasi aspek kunci: Menjaga tekanan pengisian akumulator dalam pita sempit tanpa siklus on/off (hunting) yang terlalu cepat.</p>
  <h4>Poin bahasan</h4><p>Menjaga tekanan pengisian akumulator dalam pita sempit tanpa siklus on/off (hunting) yang terlalu cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan cut-out $p_{max}$; cut-in $p_{min}$; rasio diferensial (tipikal 15&ndash;25%); frekuensi siklus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat tekanan mencapai $p_{max}$, unloading valve membuka jalur pompa ke tangki sementara check valve menahan tekanan akumulator. Saat konsumsi menurunkan tekanan ke $p_{min}$, katup menutup dan pengisian dimulai lagi [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pita diferensial terlalu sempit (mis. 5%), katup akan bergetar/chatter dan cepat aus; latihan: tentukan $p_{min}$ untuk $p_{max}=180$ bar dengan diferensial 20%.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan pre-charge gas nitrogen akumulator berada di buku komponen penyimpan energi.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung dengan kontrol tekanan stabil Bab 5 dan ISO 4413.</p>
  <h4>Kesalahan umum</h4><p>Menyetel unloading valve terlalu dekat dengan tekanan relief pengaman akumulator.</p>
  </details>
  <details>
  <summary><h3>D. Remote pilot vs direct unloading dan ketahanan terhadap kebocoran sinyal</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Analisis saluran sensing X, efek fluktuasi tekanan sesaat (spike), dan pemasangan orifice peredam (snubber).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Remote pilot vs direct unloading dan ketahanan terhadap kebocoran sinyal dan mengevaluasi aspek kunci: Analisis saluran sensing X, efek fluktuasi tekanan sesaat (spike), dan pemasangan orifice peredam (snubber).</p>
  <h4>Poin bahasan</h4><p>Analisis saluran sensing X, efek fluktuasi tekanan sesaat (spike), dan pemasangan orifice peredam (snubber).</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot orifice damping; rasio luas pilot terhadap main spool; waktu respons unloading.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur perlindungan sinyal: tambahkan orifice peredam 0,5&ndash;1,0 mm pada jalur pilot X jika terjadi osilasi akibat lonjakan tekanan transien dari katup arah [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meredam sinyal kejut saat silinder menabrak stop mekanis agar unloading valve tidak terbuka sesaat sebelum waktunya; latihan: bandingkan waktu tunda dengan dan tanpa snubber.</p>
  <h4>Batas Cakupan</h4><p>Model dinamika transien pipa panjang di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8A&ndash;C dan berkaitan dengan troubleshooting Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan orifice redaman pada jalur sensing jarak jauh sehingga katup unloading mengalami siklus spurious.</p>
  </details>
  <details>
  <summary><h3>E. Standar pemasangan ISO 5781:2016 dan keselamatan pengosongan tekanan akumulator</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Prosedur aman saat mematikan unit yang dilengkapi akumulator dan isolasi energi tersimpan sesuai ISO 4413.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Standar pemasangan ISO 5781:2016 dan keselamatan pengosongan tekanan akumulator dan mengevaluasi aspek kunci: Prosedur aman saat mematikan unit yang dilengkapi akumulator dan isolasi energi tersimpan sesuai ISO 4413.</p>
  <h4>Poin bahasan</h4><p>Prosedur aman saat mematikan unit yang dilengkapi akumulator dan isolasi energi tersimpan sesuai ISO 4413.</p>
  <h4>Definisi &amp; notasi</h4><p>Bleed-down valve; lockout/tagout (LOTO); verifikasi tekanan nol (zero energy state).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur keselamatan sebelum perawatan: matikan motor pompa, buka katup unload/bleed-down ke tangki, dan verifikasi pembacaan manometer akumulator tepat 0 bar sebelum melepas fitting [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kecelakaan akibat energi fluida tersimpan meski listrik motor sudah diputus; latihan: susun daftar periksa LOTO lima langkah untuk unit Hi-Lo + akumulator.</p>
  <h4>Batas Cakupan</h4><p>Hukum K3 lokal nasional tidak dibahas pasal per pasal.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8; mengarah ke katup counterbalance penahan beban Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap matinya motor listrik otomatis menghilangkan seluruh tekanan berbahaya di saluran hidrolik.</p>
  </details>
  <details>
  <summary><h3>F. Latihan analisis komparatif: relief kontinu vs unloading vs pompa kompensasi tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Evaluasi untung-rugi efisiensi energi, biaya awal, kompleksitas, dan panas antara tiga strategi pengelolaan tekanan idle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Latihan analisis komparatif: relief kontinu vs unloading vs pompa kompensasi tekanan dan mengevaluasi aspek kunci: Evaluasi untung-rugi efisiensi energi, biaya awal, kompleksitas, dan panas antara tiga strategi pengelolaan tekanan idle.</p>
  <h4>Poin bahasan</h4><p>Evaluasi untung-rugi efisiensi energi, biaya awal, kompleksitas, dan panas antara tiga strategi pengelolaan tekanan idle.</p>
  <h4>Definisi &amp; notasi</h4><p>Siklus kerja (duty cycle), daya rata-rata, CAPEX vs biaya listrik OPEX.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan daya idle pompa 40 L/min: relief 180 bar = 12,0 kW; unloading 4 bar = 0,27 kW; pompa pressure-compensated tetap menghasilkan rugi kebocoran dan gesekan kecil saat deadhead [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem industri kecil sering memilih pompa fixed + unloading karena biaya awal rendah; latihan: hitung titik impas (payback period) investasi unloading valve dibanding rugi listrik relief.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang konstruksi internal pompa piston variabel (Buku 03/04).</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 5 dan Bab 8; menjembatani ke pemilihan hemat energi Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai efisiensi puncak sesaat untuk menilai biaya energi tanpa menghitung proporsi waktu idle.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Katup Penahan Beban (Counterbalance dan Overcenter Valve)</h2></summary>
<p><strong>Catatan:</strong> Membahas pengendalian beban jatuh (overrunning load), perlindungan pecah selang, dan perhitungan rasio pilot untuk mencegah osilasi.</p>
  <details>
  <summary><h3>A. Bahaya beban overrunning dan fungsi ganda counterbalance valve</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengapa silinder vertikal atau winch menarik fluida melebihi suplai pompa sehingga menyebabkan kavitasi dan beban jatuh tak terkendali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Bahaya beban overrunning dan fungsi ganda counterbalance valve dan mengevaluasi aspek kunci: Mengapa silinder vertikal atau winch menarik fluida melebihi suplai pompa sehingga menyebabkan kavitasi dan beban jatuh tak terkendali.</p>
  <h4>Poin bahasan</h4><p>Mengapa silinder vertikal atau winch menarik fluida melebihi suplai pompa sehingga menyebabkan kavitasi dan beban jatuh tak terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Overrunning load; load-holding; back-pressure control; port P (dari DCV), A (ke aktuator), X (pilot).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip kerja: menahan beban pada tekanan statis melalui pegas tinggi, lalu membuka secara proporsional saat diberi sinyal pilot X dari sisi lawan silinder sehingga kecepatan turun selalu terkendali pompa [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: boom crane, meja angkat vertikal, atau silinder press besar; latihan: jelaskan mengapa throttle valve biasa tidak cukup melindungi beban saat selang pecah.</p>
  <h4>Batas Cakupan</h4><p>Desain mekanis winch/gearbox dan struktural boom tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 5 dan Bab 6; terkait langsung dengan check valve pengunci Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup counterbalance jauh dari port silinder menggunakan selang fleksibel yang justru rentan pecah.</p>
  </details>
  <details>
  <summary><h3>B. Perhitungan setelan tekanan statis counterbalance</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Menentukan tekanan setting minimum terhadap tekanan maksimum akibat beban agar tidak terjadi drift maupun panas berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Perhitungan setelan tekanan statis counterbalance dan mengevaluasi aspek kunci: Menentukan tekanan setting minimum terhadap tekanan maksimum akibat beban agar tidak terjadi drift maupun panas berlebih.</p>
  <h4>Poin bahasan</h4><p>Menentukan tekanan setting minimum terhadap tekanan maksimum akibat beban agar tidak terjadi drift maupun panas berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan beban maksimum $p_{load} = F_{load} / A_{ann}$; margin setting $1{,}3\times p_{load}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Panduan umum: setel $p_{cb} \approx 1{,}3 \times p_{load,\max}$ (atau 25&ndash;30% di atas beban maksimum) untuk mencegah kebocoran/creep akibat lonjakan beban dinamis tanpa melampaui batas relief [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: beban menimbulkan 140 bar di sisi rod; setel counterbalance pada $1{,}3 \times 140 = 182$ bar; latihan: cek margin terhadap relief utama 220 bar.</p>
  <h4>Batas Cakupan</h4><p>Koreksi gaya inersia pengereman darurat memerlukan analisis dinamika lanjutan.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; digunakan langsung untuk menghitung rasio pilot subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyetel counterbalance tepat sama dengan tekanan beban statis sehingga beban melorot saat ada getaran kecil.</p>
  </details>
  <details>
  <summary><h3>C. Rasio pilot (pilot ratio) dan stabilitas penurunan beban</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Keseimbangan tekanan pilot yang diperlukan untuk menurunkan beban secara halus tanpa membebani pompa secara berlebih atau memicu chatter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Rasio pilot (pilot ratio) dan stabilitas penurunan beban dan mengevaluasi aspek kunci: Keseimbangan tekanan pilot yang diperlukan untuk menurunkan beban secara halus tanpa membebani pompa secara berlebih atau memicu chatter.</p>
  <h4>Poin bahasan</h4><p>Keseimbangan tekanan pilot yang diperlukan untuk menurunkan beban secara halus tanpa membebani pompa secara berlebih atau memicu chatter.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio pilot $R_p = A_{pilot} / A_{load}$ (umum 3:1, 4,5:1, 10:1); tekanan pilot buka $p_{pilot}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan buka ideal: $p_{pilot} = (p_{cb} - p_{load}) / R_p$ (mengabaikan back-pressure tangki). Pada $p_{cb}=182$ bar, $p_{load}=140$ bar, $R_p=3:1$: $p_{pilot} = (182-140)/3 = 14$ bar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: rasio 10:1 menghemat energi saat menurunkan beban tetapi lebih peka terhadap lonjakan tekanan dan berisiko hunting; latihan: hitung $p_{pilot}$ bila $R_p=4{,}5:1$ dan cek dampak bila beban mendadak kosong.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi elemen hingga (FEA) rumah katup.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 9B; krusial untuk mencegah kegagalan osilasi di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Memilih rasio pilot tertinggi semata untuk menghemat energi tanpa memperhitungkan ketidakstabilan osilasi beban.</p>
  </details>
  <details>
  <summary><h3>D. Counterbalance vs pilot-operated check valve (PO check)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengapa PO check tidak cocok untuk menurunkan beban overrunning secara halus dibanding counterbalance valve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Counterbalance vs pilot-operated check valve (PO check) dan mengevaluasi aspek kunci: Mengapa PO check tidak cocok untuk menurunkan beban overrunning secara halus dibanding counterbalance valve.</p>
  <h4>Poin bahasan</h4><p>Mengapa PO check tidak cocok untuk menurunkan beban overrunning secara halus dibanding counterbalance valve.</p>
  <h4>Definisi &amp; notasi</h4><p>On-off snap open (PO check) vs proportional modulating (counterbalance); efek bounce.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mekanisme kegagalan PO check pada beban vertikal: saat pilot membuka poppet, beban jatuh bebas sesaat, tekanan pilot turun, poppet menutup mendadak (water hammer), dan siklus berulang menjadi getaran hebat [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: PO check sangat baik untuk mengunci silinder klem horizontal statis, sedangkan counterbalance wajib untuk penurunan vertikal terkendali; latihan: identifikasi risiko keselamatan pemilihan yang salah pada meja angkat.</p>
  <h4>Batas Cakupan</h4><p>Detail PO check dibahas di Bab 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan komparatif menuju Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Mengganti counterbalance dengan PO check yang lebih murah pada aplikasi pengangkatan vertikal.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan port-mounted, thermal relief, dan keselamatan ISO 4413</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Integrasi fisik langsung pada port silinder, perlindungan ekspansi termal fluida terperangkap, dan inspeksi kebocoran berkala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pemasangan port-mounted, thermal relief, dan keselamatan ISO 4413 dan mengevaluasi aspek kunci: Integrasi fisik langsung pada port silinder, perlindungan ekspansi termal fluida terperangkap, dan inspeksi kebocoran berkala.</p>
  <h4>Poin bahasan</h4><p>Integrasi fisik langsung pada port silinder, perlindungan ekspansi termal fluida terperangkap, dan inspeksi kebocoran berkala.</p>
  <h4>Definisi &amp; notasi</h4><p>Bolted-on / manifold-mounted; koefisien ekspansi termal oli $\approx 0{,}0007$ K$^{-1}$; modulus bulk $B \approx 1{,}4$ GPa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila oli terperangkap penuh di dalam silinder tertutup lalu suhunya naik $\Delta T = 10$ K, tekanan termal dapat melampaui beberapa puluh bar bahkan hingga pecah bila tidak ada fungsi relief termal [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: unit diletakkan di luar ruangan di bawah terik matahari saat mesin mati; latihan: pastikan katup counterbalance bertipe bypass/relief melindungi ruang tertutup tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian beban statis sertifikasi crane nasional.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9; mengaitkan keselamatan fisik ke Bab 10 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup counterbalance hanya sebagai pengunci mati tanpa jalur pelepasan tekanan termal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Integrasi dan Penyetelan Katup Tekanan</h2></summary>
<p><strong>Catatan:</strong> Menggabungkan seluruh keluarga katup tekanan dalam satu sistem terkoordinasi, metode penyetelan aman di lapangan, dan deteksi interaksi negatif.</p>
  <details>
  <summary><h3>A. Hierarki interaksi antar katup tekanan dalam satu sirkuit</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pemetaan interaksi antara relief utama, reducing cabang, sequence, unloading, dan counterbalance agar tidak saling melawan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Hierarki interaksi antar katup tekanan dalam satu sirkuit dan mengevaluasi aspek kunci: Pemetaan interaksi antara relief utama, reducing cabang, sequence, unloading, dan counterbalance agar tidak saling melawan.</p>
  <h4>Poin bahasan</h4><p>Pemetaan interaksi antara relief utama, reducing cabang, sequence, unloading, dan counterbalance agar tidak saling melawan.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta tekanan kerja (pressure tree); margin antar setelan $\ge 15$–$25$ bar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi diagram: tulis semua nilai setelan katup pada skematik, telusuri skenario aliran maksimum dan kondisi stall, lalu pastikan tidak ada dua katup membuka bersamaan secara tidak sengaja [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: urutan klem + reducing + relief harus memastikan $p_{reducing} &lt; p_{seq}$ hanya pada cabang berbeda; latihan: perbaiki skematik dengan konflik antara unloading dan relief.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas koordinasi kontroler elektronik proporsional (Bab 13).</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 5&ndash;9.</p>
  <h4>Kesalahan umum</h4><p>Menyetel satu katup tekanan secara terpisah tanpa memantau perubahan perilaku katup lain dalam manifold.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur commissioning dan penyetelan tekanan yang aman</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Urutan kerja saat menyalakan unit baru: mengendurkan semua pegas, menaikkan tekanan bertahap, dan penguncian mur jam nut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Prosedur commissioning dan penyetelan tekanan yang aman dan mengevaluasi aspek kunci: Urutan kerja saat menyalakan unit baru: mengendurkan semua pegas, menaikkan tekanan bertahap, dan penguncian mur jam nut.</p>
  <h4>Poin bahasan</h4><p>Urutan kerja saat menyalakan unit baru: mengendurkan semua pegas, menaikkan tekanan bertahap, dan penguncian mur jam nut.</p>
  <h4>Definisi &amp; notasi</h4><p>Test point (minimess); manometer terkalibrasi; kelas akurasi 1,0; pengunci tamper-proof.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah aman: (1) putar penuh pengatur tekanan berlawanan jarum jam; (2) jalankan pompa dan bleed udara; (3) naikkan setelan perlahan ke target sambil memantau manometer dan suara anomali; (4) kunci jam nut dan catat nilai [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mencegah lonjakan destruktif saat startup pertama mesin press; latihan: susun lembar rekaman commissioning untuk 4 katup tekanan.</p>
  <h4>Batas Cakupan</h4><p>Kalibrasi metrologi manometer dibahas pada disiplin instrumentasi.</p>
  <h4>Keterkaitan</h4><p>Mendasari standar pemeliharaan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghidupkan pompa pertama kali dengan setelan pegas katup relief terkunci penuh di putaran maksimum.</p>
  </details>
  <details>
  <summary><h3>C. Pengaruh suhu dan viskositas terhadap titik cracking dan drift tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbedaan perilaku katup saat startup dingin (viskositas tinggi) dibanding kondisi operasi normal 40&ndash;50 &deg;C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pengaruh suhu dan viskositas terhadap titik cracking dan drift tekanan dan mengevaluasi aspek kunci: Perbedaan perilaku katup saat startup dingin (viskositas tinggi) dibanding kondisi operasi normal 40&ndash;50 &deg;C.</p>
  <h4>Poin bahasan</h4><p>Perbedaan perilaku katup saat startup dingin (viskositas tinggi) dibanding kondisi operasi normal 40&ndash;50 &deg;C.</p>
  <h4>Definisi &amp; notasi</h4><p>Viskositas kinematik $\nu$ (cSt); indeks viskositas (VI); kenaikan $\Delta p$ di jalur drain dan pilot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada startup dingin, resistansi fluida di orifice balancing dan pipa drain naik sehingga tekanan cracking efektif dapat bergeser naik 5&ndash;15 bar sebelum oli mencapai suhu kerja [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: lakukan penyetelan akhir tekanan hanya setelah sistem melewati fase pemanasan (warm-up) ke 40&ndash;50 &deg;C; latihan: analisis dampak viskositas terlalu encer pada 80 &deg;C terhadap kebocoran pilot.</p>
  <h4>Batas Cakupan</h4><p>Kimia aditif peningkat indeks viskositas di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke analisis termal Bab 15 dan viskositas Buku 03/04.</p>
  <h4>Kesalahan umum</h4><p>Menyetel akurasi tinggi relief/reducing saat oli masih 20 &deg;C lalu kaget ketika tekanan turun setelah 1 jam operasi.</p>
  </details>
  <details>
  <summary><h3>D. Pemasangan katup tekanan modular ISO 5781:2016 dan kontrol port</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Tata letak port P, A, B, X, Y pada permukaan ISO 5781 untuk tipe reducing, sequence, dan unloading.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pemasangan katup tekanan modular ISO 5781:2016 dan kontrol port dan mengevaluasi aspek kunci: Tata letak port P, A, B, X, Y pada permukaan ISO 5781 untuk tipe reducing, sequence, dan unloading.</p>
  <h4>Poin bahasan</h4><p>Tata letak port P, A, B, X, Y pada permukaan ISO 5781 untuk tipe reducing, sequence, dan unloading.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 5781-06, 08, 10; kerataan $0{,}01$ mm/100 mm; $R_a \le 0{,}8\,\mu$m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist pemeriksaan kompatibilitas: cocokkan diameter lubang aliran utama, posisi port drain eksternal, dan tekanan kerja maksimum sebelum mengganti merek katup di manifold [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganti katup reducing merek A dengan merek B pada dudukan ISO 5781-06; latihan: periksa apakah ukuran baut dan O-ring kit identik.</p>
  <h4>Batas Cakupan</h4><p>Rancangan CAD 3D blok manifold tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Paralel dengan ISO 4401:2005 pada Bab 4A.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan konfigurasi internal port drain pada varian katalog yang memakai pola baut sama.</p>
  </details>
  <details>
  <summary><h3>E. Keselamatan dan perlindungan penyetelan berlebih (ISO 4413)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Penggunaan segel lead/wire, tutup pelindung tekanan, dan larangan modifikasi pegas tanpa perhitungan rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Keselamatan dan perlindungan penyetelan berlebih (ISO 4413) dan mengevaluasi aspek kunci: Penggunaan segel lead/wire, tutup pelindung tekanan, dan larangan modifikasi pegas tanpa perhitungan rekayasa.</p>
  <h4>Poin bahasan</h4><p>Penggunaan segel lead/wire, tutup pelindung tekanan, dan larangan modifikasi pegas tanpa perhitungan rekayasa.</p>
  <h4>Definisi &amp; notasi</h4><p>Tamper-resistant cap; maximum allowable working pressure (MAWP); uji tekanan hidrostatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ketentuan EN ISO 4413: tekanan maksimum yang dapat dicapai tidak boleh melampaui tekanan kerja maksimum komponen terlemah dalam jaringan, termasuk selang dan fitting [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengganjal pegas relief valve dengan washer adalah pelanggaran keselamatan kritis; latihan: identifikasi titik terlemah dalam rangkaian yang berisi silinder 160 bar dan selang 210 bar.</p>
  <h4>Batas Cakupan</h4><p>Tanggung jawab hukum kecelakaan kerja di luar lingkup buku teknis ini.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian katup tekanan (Bab 5&ndash;10); memasuki katup aliran Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan relief valve untuk mengatasi silinder yang melemah akibat kebocoran seal internal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Katup Pengatur Aliran (Throttle dan Flow Control Valve)</h2></summary>
<p><strong>Catatan:</strong> Membedah pengendalian kecepatan aktuator melalui orifice tetap/variabel dan kompensasi tekanan agar kecepatan tahan terhadap perubahan beban.</p>
  <details>
  <summary><h3>A. Perbedaan throttle valve (non-compensated) vs flow control (pressure-compensated)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengapa kecepatan pada throttle biasa berubah saat beban berubah dan bagaimana kompensator menjaga $\Delta p$ konstan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Perbedaan throttle valve (non-compensated) vs flow control (pressure-compensated) dan mengevaluasi aspek kunci: Mengapa kecepatan pada throttle biasa berubah saat beban berubah dan bagaimana kompensator menjaga $\Delta p$ konstan.</p>
  <h4>Poin bahasan</h4><p>Mengapa kecepatan pada throttle biasa berubah saat beban berubah dan bagaimana kompensator menjaga $\Delta p$ konstan.</p>
  <h4>Definisi &amp; notasi</h4><p>Beda tekanan kompensator $\Delta p_c$ (konstan, tipikal 5&ndash;10 bar); sensitivitas beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Throttle biasa $d=4$ mm mengalirkan 22.41 L/min pada $\Delta p=10$ bar tetapi melonjak ke 44.83 L/min saat $\Delta p=40$ bar (naik 2x lipat) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mesin perkakas membutuhkan laju pemakanan (feed rate) stabil meskipun kekerasan material benda kerja berubah; latihan: jelaskan mengapa pegas kompensator menutup saat beban turun.</p>
  <h4>Batas Cakupan</h4><p>Kompensasi suhu mendalam dibahas singkat pada subbab D.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1C; menjadi dasar topologi meter-in/out/bleed-off di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memilih needle valve sederhana untuk proses permesinan presisi yang bebannya berfluktuasi.</p>
  </details>
  <details>
  <summary><h3>B. Topologi meter-in, meter-out, dan bleed-off</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbandingan penempatan katup aliran relatif terhadap aktuator serta perilaku terhadap beban tarik (overrunning) dan efisiensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Topologi meter-in, meter-out, dan bleed-off dan mengevaluasi aspek kunci: Perbandingan penempatan katup aliran relatif terhadap aktuator serta perilaku terhadap beban tarik (overrunning) dan efisiensi.</p>
  <h4>Poin bahasan</h4><p>Perbandingan penempatan katup aliran relatif terhadap aktuator serta perilaku terhadap beban tarik (overrunning) dan efisiensi.</p>
  <h4>Definisi &amp; notasi</h4><p>Meter-in (cekik suplai), meter-out (cekik buang), bleed-off (buang kelebihan ke tangki).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan kunci: meter-out menghasilkan kekakuan kolom oli tinggi dan mampu menahan beban overrunning, tetapi berisiko tekanan intensifikasi $p_{rod} = p_P (A_p / A_{ann})$ jika salah ukuran [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengeboran tembus (breakthrough) wajib memakai meter-out agar mata bor tidak melompat; latihan: hitung tekanan intensifikasi jika rasio $A_p/A_{ann} = 2$ dan $p_P = 150$ bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi kekakuan struktural rangka mesin.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pencegahan beban jatuh Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai meter-in pada beban tarik atau bleed-off pada aplikasi kecepatan konstan presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>C. Katup flow control 2-way versus 3-way (priority bypass)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengaturan aliran sisa: apakah dibuang lewat relief valve utama (2-way) atau dialirkan langsung pada tekanan beban (3-way).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Katup flow control 2-way versus 3-way (priority bypass) dan mengevaluasi aspek kunci: Pengaturan aliran sisa: apakah dibuang lewat relief valve utama (2-way) atau dialirkan langsung pada tekanan beban (3-way).</p>
  <h4>Poin bahasan</h4><p>Pengaturan aliran sisa: apakah dibuang lewat relief valve utama (2-way) atau dialirkan langsung pada tekanan beban (3-way).</p>
  <h4>Definisi &amp; notasi</h4><p>2-way PCFC (seri dengan beban), 3-way PCFC (memiliki port bypass ke tangki/cabang sekunder).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 2-way, pompa selalu bekerja pada tekanan relief sehingga membuang panas besar. Pada 3-way, kelebihan debit dialirkan keluar pada tekanan kerja beban $+ \Delta p_c$, menghemat daya secara signifikan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem pendingin/pelumasan atau sirkuit pompa tetap tunggal dengan kecepatan lambat kontinu; latihan: bandingkan rugi daya kedua tipe saat beban 80 bar, relief 180 bar, dan kebutuhan debit 15 dari 40 L/min.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian multi-cabang priority steering mobile tidak dibahas rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 11A&ndash;B; relevan terhadap efisiensi termal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup 3-way pada rangkaian paralel dengan dua beban berbeda tanpa memahami prioritas alirannya.</p>
  </details>
  <details>
  <summary><h3>D. Kompensasi suhu (temperature-compensated) pada katup aliran presisi</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengapa perubahan viskositas fluida masih dapat memengaruhi debit pada orifice panjang dan cara kompensasi termal bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Kompensasi suhu (temperature-compensated) pada katup aliran presisi dan mengevaluasi aspek kunci: Mengapa perubahan viskositas fluida masih dapat memengaruhi debit pada orifice panjang dan cara kompensasi termal bekerja.</p>
  <h4>Poin bahasan</h4><p>Mengapa perubahan viskositas fluida masih dapat memengaruhi debit pada orifice panjang dan cara kompensasi termal bekerja.</p>
  <h4>Definisi &amp; notasi</h4><p>Sharp-edged orifice (kurang sensitif viskositas) vs capillary/laminar throttle (sangat sensitif $\mu$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Desain sharp-edged orifice menjaga $C_d$ relatif stabil pada $Re$ tinggi, sedangkan elemen ekspansi termal (bimetal/batang invar-kuningan) menyesuaikan celah saat oli memanas untuk menjaga kecepatan sangat stabil [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meja gerinda silindris yang menuntut laju feed tetap konsisten sejak pagi dingin hingga siang panas; latihan: bandingkan variasi debit saat suhu naik dari 25 &deg;C ke 55 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Kimia viskositas oli sintetis tidak dibahas mendalam.</p>
  <h4>Keterkaitan</h4><p>Paralel dengan analisis termal Bab 10C.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan needle valve celah sempit memanjang untuk aplikasi feed mikro tanpa kompensasi suhu.</p>
  </details>
  <details>
  <summary><h3>E. Standar pemasangan ISO 5781:2016 dan kurva hysteresis penyetelan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Karakteristik putaran kenop/mikrometer pengatur, penguncian setelan, dan keterulangan posisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Standar pemasangan ISO 5781:2016 dan kurva hysteresis penyetelan dan mengevaluasi aspek kunci: Karakteristik putaran kenop/mikrometer pengatur, penguncian setelan, dan keterulangan posisi.</p>
  <h4>Poin bahasan</h4><p>Karakteristik putaran kenop/mikrometer pengatur, penguncian setelan, dan keterulangan posisi.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 5781:2016; resolusi bukaan per putaran; minimum regulated flow.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi: jangan mengoperasikan katup kompensator di bawah aliran regulasi minimum katalog (umumnya 0,1&ndash;0,5 L/min) karena kebocoran internal spool dapat mengambil alih kendali [S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemilihan katup aliran dengan kenop mikrometer terkunci untuk jalur produksi tetap; latihan: cek kebutuhan bypass check valve terintegrasi untuk arah balik cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang dimensi penuh baut dudukan ISO 5781.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11; berlanjut ke katup searah dan shuttle Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan throttle hingga hampir nol untuk menahan beban, padahal kebocoran internal tetap membuat beban bergerak.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Katup Searah (Check Valve), PO Check, dan Shuttle Valve</h2></summary>
<p><strong>Catatan:</strong> Menguraikan keluarga katup pengarah satu arah dan logika OR hidrolik untuk penguncian beban statis dan perlindungan aliran balik.</p>
  <details>
  <summary><h3>A. Check valve langsung: konstruksi bola/poppet dan cracking pressure</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mekanisme penutupan nol-bocor (bubble-tight) pada pompa, isolasi cabang, dan variasi tekanan pegas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Check valve langsung: konstruksi bola/poppet dan cracking pressure dan mengevaluasi aspek kunci: Mekanisme penutupan nol-bocor (bubble-tight) pada pompa, isolasi cabang, dan variasi tekanan pegas.</p>
  <h4>Poin bahasan</h4><p>Mekanisme penutupan nol-bocor (bubble-tight) pada pompa, isolasi cabang, dan variasi tekanan pegas.</p>
  <h4>Definisi &amp; notasi</h4><p>Cracking pressure (0,3 bar standar; 2&ndash;5 bar sebagai back-pressure / bypass filter); free-flow area.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pemilihan: gunakan $p_{cr} \approx 0{,}3$–$0{,}5$ bar untuk mencegah aliran balik dengan rugi tekan minimal; gunakan $p_{cr} = 3$–$5$ bar bila difungsikan sebagai bypass pengaman filter atau pembangun tekanan pilot [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: check valve pada saluran discharge pompa untuk mencegah pompa berputar balik saat unit mati; latihan: hitung daya rugi pada 60 L/min bila memakai pegas 5 bar alih-alih 0,5 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katup flapper pipa air sipil berdiameter besar.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1B; dipakai pada rangkaian Hi-Lo Bab 8B dan filter.</p>
  <h4>Kesalahan umum</h4><p>Memasang check valve dengan pegas berat di jalur hisap pompa sehingga memicu kavitasi.</p>
  </details>
  <details>
  <summary><h3>B. Check valve sebagai pelindung filter, pendingin, dan pembentuk back-pressure</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Aplikasi check valve paralel sebagai bypass pengaman lonjakan tekanan saat elemen filter buntu atau oli dingin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Check valve sebagai pelindung filter, pendingin, dan pembentuk back-pressure dan mengevaluasi aspek kunci: Aplikasi check valve paralel sebagai bypass pengaman lonjakan tekanan saat elemen filter buntu atau oli dingin.</p>
  <h4>Poin bahasan</h4><p>Aplikasi check valve paralel sebagai bypass pengaman lonjakan tekanan saat elemen filter buntu atau oli dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Bypass cracking pressure; back-pressure check; perlindungan casing pendingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Penempatan: letakkan check valve 2&ndash;3 bar paralel terhadap oil cooler agar lonjakan arus balik dingin saat startup tidak meledakkan inti pendingin [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: filter balik dilengkapi bypass 3 bar untuk mencegah elemen robek; latihan: tentukan fungsi check valve 5 bar di jalur drain/tangki untuk mempertahankan tekanan pilot internal.</p>
  <h4>Batas Cakupan</h4><p>Analisis efisiensi filtrasi $\beta_x$ dibahas ringkas di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke keselamatan termal dan pelindung tekanan.</p>
  <h4>Kesalahan umum</h4><p>Menyalahartikan bypass terbuka saat oli dingin sebagai kerusakan permanen sebelum memeriksa viskositas fluida.</p>
  </details>
  <details>
  <summary><h3>C. Pilot-operated check valve (PO check): penguncian beban statis</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Prinsip pembukaan paksa poppet melalui sinyal pilot X untuk memungkinkan aliran balik terkendali pada aktuator horizontal/statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pilot-operated check valve (PO check): penguncian beban statis dan mengevaluasi aspek kunci: Prinsip pembukaan paksa poppet melalui sinyal pilot X untuk memungkinkan aliran balik terkendali pada aktuator horizontal/statis.</p>
  <h4>Poin bahasan</h4><p>Prinsip pembukaan paksa poppet melalui sinyal pilot X untuk memungkinkan aliran balik terkendali pada aktuator horizontal/statis.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio dekompresi/pilot (umum 3:1 hingga 5:1); port A, B, X; dual PO check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada beban statis menghasilkan $p_B = 150$ bar di sisi terkunci dengan rasio 3:1 dan tekanan sisi lawan nol, tekanan pilot buka adalah $p_X = 150/3 = 50$ bar (belum termasuk gaya pegas kecil) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjaga posisi silinder klem horizontal atau meja leveling selama berjam-jam tanpa drift; latihan: bandingkan risiko keamanan memakai PO check tunggal vs dual PO check.</p>
  <h4>Batas Cakupan</h4><p>Larangan penggunaan pada beban overrunning vertikal telah dibahas di Bab 9D.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan katup arah posisi tengah float (A/B&rarr;T) Bab 2C.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup 4/3 closed center bersama PO check sehingga tekanan sisa menjebak jalur pilot dan mencegah PO check menutup rapat.</p>
  </details>
  <details>
  <summary><h3>D. Shuttle valve (logika OR hidrolik) dan isolasi sinyal pilot</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pemilihan otomatis tekanan tertinggi dari dua jalur masukan untuk melayani rem hidrolik, load-sensing, atau sinyal pilot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Shuttle valve (logika OR hidrolik) dan isolasi sinyal pilot dan mengevaluasi aspek kunci: Pemilihan otomatis tekanan tertinggi dari dua jalur masukan untuk melayani rem hidrolik, load-sensing, atau sinyal pilot.</p>
  <h4>Poin bahasan</h4><p>Pemilihan otomatis tekanan tertinggi dari dua jalur masukan untuk melayani rem hidrolik, load-sensing, atau sinyal pilot.</p>
  <h4>Definisi &amp; notasi</h4><p>Ball/spool shuttle; logika Boolean OR ($P_{out} = \max(P_1, P_2)$); ukuran port kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cara kerja: tekanan lebih tinggi mendorong bola/spool menutup port bertekanan lebih rendah sehingga tidak terjadi kebocoran silang antar dua sumber tekanan [S4][S5].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: melepas rem pegas motor hidrolik baik saat motor berputar maju maupun mundur menggunakan satu sinyal rem bersama; latihan: gambar skematik shuttle untuk dua stasiun kontrol darurat.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian logika pneumatik kompleks (AND/OR/NOT bertingkat) dibahas di rumpun pneumatik.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pengantar katup proporsional dan load-sensing Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sambungan tee biasa untuk menggabungkan dua sinyal pilot tanpa shuttle sehingga tekanan bocor balik ke port tangki.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan, arah aliran, dan pencegahan kebisingan water hammer check valve</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Kesalahan orientasi, dampak lonjakan arus balik mendadak, dan pemilihan katup tipe in-line vs cartridge/sandwich.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pemasangan, arah aliran, dan pencegahan kebisingan water hammer check valve dan mengevaluasi aspek kunci: Kesalahan orientasi, dampak lonjakan arus balik mendadak, dan pemilihan katup tipe in-line vs cartridge/sandwich.</p>
  <h4>Poin bahasan</h4><p>Kesalahan orientasi, dampak lonjakan arus balik mendadak, dan pemilihan katup tipe in-line vs cartridge/sandwich.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanda panah arah aliran bebas; hydraulic shock; waktu penutupan poppet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur verifikasi lapangan: periksa panah aliran pada bodi logam sebelum pengetesan; pada laju aliran tinggi gunakan check valve dengan pegas teredam atau fitur dekompresi untuk mencegah bunyi ketukan tajam [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: check valve dipasang terbalik menghentikan aliran pompa dan langsung memicu relief valve saat motor hidup; latihan: audit orientasi aliran 4 buah check valve pada diagram Hi-Lo.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan numerik gelombang tekanan pipa panjang.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian katup konvensional (Bab 1&ndash;12); memasuki proporsional dan servo Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap check valve simetris secara fungsional dan memasangnya tanpa memeriksa panah arah aliran.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pengantar Katup Proporsional dan Servo Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan transisi dari kendali diskrit on/off ke modulasi kontinu hidrolik menggunakan sinyal analog, tanpa melampaui batas rumpun Teori Sistem Kendali.</p>
  <details>
  <summary><h3>A. Dari katup on/off ke modulasi kontinu: kebutuhan dan arsitektur</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Peran katup proporsional untuk mengatur percepatan, perlambatan, gaya, dan posisi secara halus tanpa lonjakan tekanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Dari katup on/off ke modulasi kontinu: kebutuhan dan arsitektur dan mengevaluasi aspek kunci: Peran katup proporsional untuk mengatur percepatan, perlambatan, gaya, dan posisi secara halus tanpa lonjakan tekanan.</p>
  <h4>Poin bahasan</h4><p>Peran katup proporsional untuk mengatur percepatan, perlambatan, gaya, dan posisi secara halus tanpa lonjakan tekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal perintah 0&ndash;10 V atau 4&ndash;20 mA; proportional solenoid; deadband; hysteresis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur dasar: arus perintah menggeser gaya solenoid secara sebanding ($F \propto I$) melawan pegas pembanding sehingga bukaan spool proporsional terhadap besar sinyal input [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergerakan presisi meja tekan injeksi plastik atau pengangkatan beban rapuh tanpa sentakan; latihan: hitung posisi bukaan relatif bila deadband 15% dan sinyal input 50%.</p>
  <h4>Batas Cakupan</h4><p>Perancangan algoritma PID, diagram Bode, dan ruang keadaan berada di rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan solenoid on/off Bab 3B.</p>
  <h4>Kesalahan umum</h4><p>Mengira katup proporsional bekerja langsung dari sakelar 24 VDC biasa tanpa amplifier/kartu elektronik.</p>
  </details>
  <details>
  <summary><h3>B. Elektronik penggerak (amplifier): PWM, dither, dan ramp generator</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Fungsi modulasi lebar pulsa (PWM), getaran mikro dither untuk mengurangi gesekan diam, dan ramp naik/turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Elektronik penggerak (amplifier): PWM, dither, dan ramp generator dan mengevaluasi aspek kunci: Fungsi modulasi lebar pulsa (PWM), getaran mikro dither untuk mengurangi gesekan diam, dan ramp naik/turun.</p>
  <h4>Poin bahasan</h4><p>Fungsi modulasi lebar pulsa (PWM), getaran mikro dither untuk mengurangi gesekan diam, dan ramp naik/turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Dither (tipikal 100&ndash;200 Hz); PWM; waktu ramp akselerasi/deselerasi; onboard electronics (OBE).</p>
  <h4>Rumus &amp; prosedur</h4><p>Fungsi dither: superposisi gelombang AC beramplitudo kecil menjaga spool selalu bergetar sangat halus di batas mikro sehingga stiction berubah menjadi gesekan dinamis yang jauh lebih rendah [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ramp generator 0,8 detik menghilangkan bunyi dentuman pipa saat silinder mulai bergerak cepat; latihan: jelaskan apa yang terjadi jika frekuensi dither disetel terlalu rendah.</p>
  <h4>Batas Cakupan</h4><p>Detail perancangan rangkaian semikonduktor MOSFET penggerak di luar cakupan buku ini.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pencegahan stiction Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menonaktifkan fitur dither sehingga hysteresis melonjak dan katup bergerak patah-patah (step-like).</p>
  </details>
  <details>
  <summary><h3>C. Perbedaan konstruksi katup proporsional vs servo valve</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Bandingkan overlap, resolusi, waktu respons, kebutuhan filtrasi ISO 4406, dan harga antara kedua teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Perbedaan konstruksi katup proporsional vs servo valve dan mengevaluasi aspek kunci: Bandingkan overlap, resolusi, waktu respons, kebutuhan filtrasi ISO 4406, dan harga antara kedua teknologi.</p>
  <h4>Poin bahasan</h4><p>Bandingkan overlap, resolusi, waktu respons, kebutuhan filtrasi ISO 4406, dan harga antara kedua teknologi.</p>
  <h4>Definisi &amp; notasi</h4><p>Spool overlap (proporsional positif/nol vs servo zero-lap presisi); flapper-nozzle/jet-pipe; respons frekuensi (-3 dB).</p>
  <h4>Rumus &amp; prosedur</h4><p>Klasifikasi praktis: katup proporsional industri umumnya butuh filtrasi ISO 4406 18/16/13&ndash;17/15/12 (respons ~10&ndash;30 Hz), sedangkan servo valve presisi butuh 16/14/11&ndash;15/13/10 (respons &gt;50&ndash;100 Hz) [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: simulator gerak dan mesin uji kelelahan material memakai servo valve; mesin cetak injeksi memakai proporsional ber-OBE; latihan: evaluasi trade-off biaya vs kebersihan oli.</p>
  <h4>Batas Cakupan</h4><p>Teori kestabilan Nyquist dan desain filter Kalman di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 13A&ndash;B ke kebutuhan kebersihan fluida Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang servo valve pada jaringan oli tua berstandar kebersihan rendah sehingga nosel langsung tersumbat.</p>
  </details>
  <details>
  <summary><h3>D. Konsep dasar loop tertutup (closed-loop) hidrolik untuk posisi dan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengenalan arsitektur umpan balik LVDT/transduser tekanan menuju amplifier katup untuk mengoreksi kesalahan posisi atau gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Konsep dasar loop tertutup (closed-loop) hidrolik untuk posisi dan tekanan dan mengevaluasi aspek kunci: Pengenalan arsitektur umpan balik LVDT/transduser tekanan menuju amplifier katup untuk mengoreksi kesalahan posisi atau gaya.</p>
  <h4>Poin bahasan</h4><p>Pengenalan arsitektur umpan balik LVDT/transduser tekanan menuju amplifier katup untuk mengoreksi kesalahan posisi atau gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>LVDT (Linear Variable Differential Transformer); setpoint; feedback; error signal $e = r - y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur sinyal fisik: (1) setpoint masuk ke kartu kontrol; (2) dibandingkan dengan pembacaan sensor LVDT; (3) amplifier menggerakkan spool proporsional; (4) aliran masuk silinder hingga error mendekati nol [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menjaga gaya tekan silinder tetap tepat 100 bar meski temperatur dan kebocoran berubah; latihan: petakan peran masing-masing blok pada sistem closed-loop sederhana.</p>
  <h4>Batas Cakupan</h4><p>Tuning parameter kontroler $K_p, K_i, K_d$ dan pembuktian kestabilan diserahkan penuh ke rumpun Teori Sistem Kendali.</p>
  <h4>Keterkaitan</h4><p>Menjembatani modulasi tekanan/aliran Bab 5 dan Bab 11 ke integrasi mekatronika.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan open-loop proporsional mampu mempertahankan posisi presisi tanpa sensor umpan balik saat beban berubah.</p>
  </details>
  <details>
  <summary><h3>E. Karakteristik aliran nonlinear, kompensasi deadband, dan gagal-aman (fail-safe)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Menghadapi zona mati positif overlap dan perilaku spool saat listrik atau sensor umpan balik putus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Karakteristik aliran nonlinear, kompensasi deadband, dan gagal-aman (fail-safe) dan mengevaluasi aspek kunci: Menghadapi zona mati positif overlap dan perilaku spool saat listrik atau sensor umpan balik putus.</p>
  <h4>Poin bahasan</h4><p>Menghadapi zona mati positif overlap dan perilaku spool saat listrik atau sensor umpan balik putus.</p>
  <h4>Definisi &amp; notasi</h4><p>Deadband compensation (jump); posisi fail-safe pegas tengah; deteksi putus kabel (4&ndash;20 mA &lt; 4 mA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Keunggulan 4&ndash;20 mA dibanding 0&ndash;10 V: kabel putus menghasilkan 0 mA sehingga sistem segera mendeteksi gangguan dan memicu posisi fail-safe, berbeda dari 0 V yang tampak seperti perintah nol normal [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perlindungan mekanis pegas mengembalikan spool ke posisi terkunci aman saat listrik padam; latihan: verifikasi perilaku mesin bila kabel LVDT terlepas.</p>
  <h4>Batas Cakupan</h4><p>Standar fungsional safety PLd/SIL elektronik lengkap berada di literatur keselamatan mesin.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13; berlanjut ke studi efisiensi energi dan kavitasi Bab 14&ndash;15.</p>
  <h4>Kesalahan umum</h4><p>Memakai sinyal 0&ndash;10 V pada instalasi industri berjarak jauh dengan gangguan EMI tinggi tanpa proteksi putus kabel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Kavitasi, Aerasi, dan Kejut Tekanan pada Katup</h2></summary>
<p><strong>Catatan:</strong> Menganalisis kerusakan fisik pada celah sempit katup akibat tekanan jatuh di bawah tekanan uap dan lonjakan tekanan transien.</p>
  <details>
  <summary><h3>A. Mekanisme kavitasi pada celah sempit orifice dan throttling</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Konversi tekanan menjadi energi kinetik kecepatan tinggi (efek Venturi/Bernoulli) yang memicu gelembung uap dan implosi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Mekanisme kavitasi pada celah sempit orifice dan throttling dan mengevaluasi aspek kunci: Konversi tekanan menjadi energi kinetik kecepatan tinggi (efek Venturi/Bernoulli) yang memicu gelembung uap dan implosi.</p>
  <h4>Poin bahasan</h4><p>Konversi tekanan menjadi energi kinetik kecepatan tinggi (efek Venturi/Bernoulli) yang memicu gelembung uap dan implosi.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan uap fluida $p_v$; kecepatan jet lokal; erosi pitting permukaan logam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat fluida melewati bukaan sempit throttle atau relief valve dengan penurunan tekanan besar, tekanan statis lokal dapat turun di bawah $p_v$, membentuk rongga uap yang meledak saat tekanan pulih di hilir [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suara seperti kerikil atau pasir di dalam katup aliran pada penurunan tekanan ekstrem; latihan: identifikasi risiko kavitasi pada katup yang dipasang di posisi tinggi dan menghisap.</p>
  <h4>Batas Cakupan</h4><p>Model pertumbuhan gelembung Rayleigh-Plesset tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1C; penting untuk analisis umur pakai Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan semua bunyi mendesis katup dengan kebocoran udara biasa tanpa memeriksa potensi kavitasi.</p>
  </details>
  <details>
  <summary><h3>B. Aerasi (udara terlarut/terjebak) dan dampaknya terhadap kekakuan fluida</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbedaan udara bebas (aerasi) dengan uap minyak (kavitasi) serta efeknya terhadap respons lambat dan chatter katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Aerasi (udara terlarut/terjebak) dan dampaknya terhadap kekakuan fluida dan mengevaluasi aspek kunci: Perbedaan udara bebas (aerasi) dengan uap minyak (kavitasi) serta efeknya terhadap respons lambat dan chatter katup.</p>
  <h4>Poin bahasan</h4><p>Perbedaan udara bebas (aerasi) dengan uap minyak (kavitasi) serta efeknya terhadap respons lambat dan chatter katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Kadar udara terlarut (tipikal 8&ndash;9% volume pada tekanan atmosfer); modulus bulk efektif $B_{eff}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kehadiran gelembung udara 1% volume mampu memangkas kekakuan kolom fluida secara drastis, menurunkan frekuensi alami dan memicu osilasi/chatter pada relief dan counterbalance valve [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: minyak berbusa di tangki dan gerakan silinder memantul seperti pegas; latihan: telusuri jalur masuk udara pada fitting hisap yang longgar.</p>
  <h4>Batas Cakupan</h4><p>Desain baffle/deaeration tangki hidrolik dibahas di buku unit daya.</p>
  <h4>Keterkaitan</h4><p>Dari subbab A; relevan untuk diagnosis Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan tekanan untuk mengatasi respons silinder yang kenyal akibat udara terjebak.</p>
  </details>
  <details>
  <summary><h3>C. Lonjakan tekanan (hydraulic shock / water hammer) saat penutupan katup cepat</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Gelombang tekanan yang ditimbulkan penghentian mendadak kolom fluida bermassa inersia oleh katup 4/3 atau check valve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Lonjakan tekanan (hydraulic shock / water hammer) saat penutupan katup cepat dan mengevaluasi aspek kunci: Gelombang tekanan yang ditimbulkan penghentian mendadak kolom fluida bermassa inersia oleh katup 4/3 atau check valve.</p>
  <h4>Poin bahasan</h4><p>Gelombang tekanan yang ditimbulkan penghentian mendadak kolom fluida bermassa inersia oleh katup 4/3 atau check valve.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan Joukowsky $\Delta p = \rho a \Delta v$; cepat rambat gelombang tekanan $a \approx 1000$–$1300$ m/s dalam pipa baja hidrolik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada $\rho=870$ kg/m&sup3;, $a=1200$ m/s, perubahan kecepatan mendadak $\Delta v=2$ m/s: lonjakan $\Delta p = (870)(1200)(2)/10^5 = 20{,}88$ bar tambahan di atas tekanan kerja [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup arah solenoid bergeser 25 ms menghentikan beban besar memicu retak fitting; latihan: hitung lonjakan bila $\Delta v = 4$ m/s.</p>
  <h4>Batas Cakupan</h4><p>Metode karakteristik (MOC) pipa bercabang panjang di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pilihan waktu ramp proporsional Bab 13B.</p>
  <h4>Kesalahan umum</h4><p>Mengira manometer jarum standar mampu menangkap lonjakan puncak 20 ms secara akurat.</p>
  </details>
  <details>
  <summary><h3>D. Strategi mitigasi: soft-shifting, dekompresi, dan akumulator peredam</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pendekatan praktis mengurangi kejut tekanan melalui kontrol laju tutup katup, orifice pilot, dan peredam pulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Strategi mitigasi: soft-shifting, dekompresi, dan akumulator peredam dan mengevaluasi aspek kunci: Pendekatan praktis mengurangi kejut tekanan melalui kontrol laju tutup katup, orifice pilot, dan peredam pulsa.</p>
  <h4>Poin bahasan</h4><p>Pendekatan praktis mengurangi kejut tekanan melalui kontrol laju tutup katup, orifice pilot, dan peredam pulsa.</p>
  <h4>Definisi &amp; notasi</h4><p>Soft-shift solenoid; dekompresi bertahap (pre-decompression); pulsa damper.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur bertahap: pada press bertekanan 250 bar dengan volume silinder besar, lepaskan tekanan melalui jalur orifice kecil selama 0,2&ndash;0,5 detik sebelum katup utama 4/3 berpindah ke arah retract [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meredam hentakan keras pipa saat pergantian arah mesin press; latihan: bandingkan efektivitas orifice di jalur pilot vs akumulator kecil dekat katup.</p>
  <h4>Batas Cakupan</h4><p>Sizing gas akumulator pulsa secara detail di luar bab ini.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 14C dan meningkatkan umur komponen Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengatasi lonjakan tekanan hanya dengan mengganti selang ke rating tekanan lebih tinggi tanpa menghilangkan pemicu kejut.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan material keras dan ketahanan erosi pada dudukan katup</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengaruh perlakuan panas (hardening), nitriding, dan geometri bertingkat (multi-stage trim) pada area penurunan tekanan ekstrem.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pemilihan material keras dan ketahanan erosi pada dudukan katup dan mengevaluasi aspek kunci: Pengaruh perlakuan panas (hardening), nitriding, dan geometri bertingkat (multi-stage trim) pada area penurunan tekanan ekstrem.</p>
  <h4>Poin bahasan</h4><p>Pengaruh perlakuan panas (hardening), nitriding, dan geometri bertingkat (multi-stage trim) pada area penurunan tekanan ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan Rockwell C (HRC 55&ndash;62 pada spool/poppet); multi-stage pressure drop.</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis keausan: penurunan tekanan tunggal 250 bar memicu kecepatan jet sangat tinggi; membagi penurunan ke 2&ndash;3 tahap menurunkan kecepatan jet dan energi erosi secara drastis [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poppet baja yang dikeraskan tahan terhadap erosi kavitasi dibanding dudukan kuningan lunak; latihan: evaluasi kondisi bekas erosi wire-drawing pada permukaan kerucut relief.</p>
  <h4>Batas Cakupan</h4><p>Metalurgi detail dan diagram fasa baja dibahas di bidang Material Teknik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 14; menuju efisiensi termal Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang kembali katup dengan bekas alur erosi mikro (wire drawing) di dudukan karena tampak kecil secara kasat mata.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Rugi Daya, Efisiensi, dan Manajemen Panas pada Katup</h2></summary>
<p><strong>Catatan:</strong> Mengkuantifikasi disipasi daya akibat pencekikan, kebocoran, dan penurunan tekanan parasitik pada jaringan katup.</p>
  <details>
  <summary><h3>A. Neraca daya dan pemanasan fluida akibat rugi tekanan ($\Delta p \cdot Q$)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengubah seluruh $\Delta p$ melewati katup arah, tekanan, dan aliran menjadi laju pembangkitan panas (kW).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Neraca daya dan pemanasan fluida akibat rugi tekanan ($\Delta p \cdot Q$) dan mengevaluasi aspek kunci: Mengubah seluruh $\Delta p$ melewati katup arah, tekanan, dan aliran menjadi laju pembangkitan panas (kW).</p>
  <h4>Poin bahasan</h4><p>Mengubah seluruh $\Delta p$ melewati katup arah, tekanan, dan aliran menjadi laju pembangkitan panas (kW).</p>
  <h4>Definisi &amp; notasi</h4><p>Daya hilang $P_{loss} = \Delta p \cdot Q$; laju kenaikan suhu $\Delta T / \Delta t = P_{loss} / (m c_p)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada 10 bar penurunan total melintasi manifold pada 50 L/min: $P_{loss} = 0.83$ kW; bila massa oli 100 kg ($c_p \approx 2{,}0$ kJ/kg&middot;K), laju naik suhu adiabatik $\approx 0.25$ K/min [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: panas berlebih yang berasal dari manifold terlalu kecil (under-sized); latihan: hitung kenaikan suhu selama 15 menit tanpa pendingin.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan koefisien perpindahan panas radiator/oil cooler di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1A dan Bab 4C.</p>
  <h4>Kesalahan umum</h4><p>Mencari sumber panas berlebih hanya di pompa tanpa mengukur $\Delta p$ melintasi blok katup.</p>
  </details>
  <details>
  <summary><h3>B. Perbandingan efisiensi rangkaian: throttling vs unloading vs pump control</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Memetakan penghematan energi bersih pada siklus kerja industri nyata antara katup pencekik dan pengosong beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Perbandingan efisiensi rangkaian: throttling vs unloading vs pump control dan mengevaluasi aspek kunci: Memetakan penghematan energi bersih pada siklus kerja industri nyata antara katup pencekik dan pengosong beban.</p>
  <h4>Poin bahasan</h4><p>Memetakan penghematan energi bersih pada siklus kerja industri nyata antara katup pencekik dan pengosong beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi sistem $\eta_{sys} = P_{out} / P_{in}$; duty cycle.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada press dengan 70% waktu idle, sistem unloading memotong daya buang hingga >90% dibanding sistem relief kontinu [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: audit energi sederhana mengidentifikasi katup relief yang terus membuka karena setelan sequence/unloading terlalu tinggi; latihan: hitung biaya listrik tahunan tiap 1 kW rugi kontinu (2000 jam/tahun).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis inverter VFD motor listrik secara lengkap.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan Bab 5E, Bab 8F, dan Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Menilai efisiensi unit hanya pada titik beban puncak sesaat dan mengabaikan fase idle atau kecepatan rendah.</p>
  </details>
  <details>
  <summary><h3>C. Titik panas lokal (hot spots) di dalam katup dan degradasi oksidasi oli</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengapa suhu permukaan lokal pada celah relief atau throttle dapat jauh melampaui suhu tangki bulk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Titik panas lokal (hot spots) di dalam katup dan degradasi oksidasi oli dan mengevaluasi aspek kunci: Mengapa suhu permukaan lokal pada celah relief atau throttle dapat jauh melampaui suhu tangki bulk.</p>
  <h4>Poin bahasan</h4><p>Mengapa suhu permukaan lokal pada celah relief atau throttle dapat jauh melampaui suhu tangki bulk.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu oli bulk (optimal 40&ndash;55 &deg;C); batas oksidasi (aturan Arrhenius: laju oksidasi berlipat tiap +10 &deg;C di atas 60 &deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pengukuran diagnostik: gunakan termometer inframerah/kamera termal pada badan katup; suhu badan katup >15 &deg;C di atas suhu tangki menandakan kebocoran internal besar atau relief sedang membuka diam-diam [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: relief valve yang bocor terus-menerus memicu pembentukan varnish (pernis lengket) di dalam spool sekitarnya; latihan: deteksi katup yang terasa jauh lebih panas dari tetangganya.</p>
  <h4>Batas Cakupan</h4><p>Kimia uji TAN (Total Acid Number) laboratorium oli di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 15A ke analisis kebocoran Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap suhu oli tangki yang masih 50 &deg;C berarti tidak ada degradasi panas lokal di dalam katup.</p>
  </details>
  <details>
  <summary><h3>D. Strategi menurunkan $\Delta p$ parasitik pada blok manifold</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pemilihan ukuran NG, penghindaran tikungan tajam, dan pengurangan tumpukan sandwich plate berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Strategi menurunkan $\Delta p$ parasitik pada blok manifold dan mengevaluasi aspek kunci: Pemilihan ukuran NG, penghindaran tikungan tajam, dan pengurangan tumpukan sandwich plate berlebih.</p>
  <h4>Poin bahasan</h4><p>Pemilihan ukuran NG, penghindaran tikungan tajam, dan pengurangan tumpukan sandwich plate berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor rugi lokal $K_L$; kecepatan fluida optimal; ukuran lubang bor manifold.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur audit desain: targetkan $\Delta p$ total jalur kerja maksimum (pompa &rarr; aktuator &rarr; tangki) tidak melebihi 10&ndash;15 bar pada debit nominal penuh [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan ukuran DCV dari NG6 ke NG10 pada aliran 55 L/min menekan rugi daya secara signifikan; latihan: identifikasi titik hambatan terbesar pada grafik katalog.</p>
  <h4>Batas Cakupan</h4><p>Simulasi CFD 3D internal saluran manifold tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4C dan Bab 15A.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk katup cek, throttle, dan reducing pada ukuran kecil demi hemat ruang tanpa menghitung rugi energi total.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan beban termal sepanjang siklus kerja (thermal balance sheet)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Menyusun tabel sederhana rugi panas tiap fase (maju, tahan, balik, idle) untuk mengetahui apakah pendingin mencukupi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pemetaan beban termal sepanjang siklus kerja (thermal balance sheet) dan mengevaluasi aspek kunci: Menyusun tabel sederhana rugi panas tiap fase (maju, tahan, balik, idle) untuk mengetahui apakah pendingin mencukupi.</p>
  <h4>Poin bahasan</h4><p>Menyusun tabel sederhana rugi panas tiap fase (maju, tahan, balik, idle) untuk mengetahui apakah pendingin mencukupi.</p>
  <h4>Definisi &amp; notasi</h4><p>Daya panas rata-rata berbobot waktu $\bar{P}_{loss} = \sum (P_i t_i) / \sum t_i$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada siklus 40 s: maju 10 s (4 kW), tahan 20 s (10 kW), balik 5 s (5 kW), idle 5 s (1 kW), rata-rata panas adalah $(40 + 200 + 25 + 5)/40 = 6{,}75$ kW [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: fase tahan (holding) paling mendominasi beban panas karena debit dibuang lewat relief; latihan: hitung panas rata-rata baru jika fase tahan memakai unloading (0,5 kW).</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang kapasitas menara pendingin air.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 15; menuju kebocoran internal dan filtrasi Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Merancang pendingin berdasarkan daya rata-rata hari tenang tanpa memperhitungkan fase dwell produksi penuh.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Kebocoran Internal, Keausan, dan Kebersihan Fluida (ISO 4406)</h2></summary>
<p><strong>Catatan:</strong> Membahas hukum kubik kebocoran celah spool, mekanisme keausan partikel, dan peran filtrasi dalam menjaga keandalan katup.</p>
  <details>
  <summary><h3>A. Fisika kebocoran laminar annular (hukum kubik celah spool)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Penurunan dan implikasi rekayasa persamaan Hagen-Poiseuille untuk celah melingkar konsentris dan eksentris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Fisika kebocoran laminar annular (hukum kubik celah spool) dan mengevaluasi aspek kunci: Penurunan dan implikasi rekayasa persamaan Hagen-Poiseuille untuk celah melingkar konsentris dan eksentris.</p>
  <h4>Poin bahasan</h4><p>Penurunan dan implikasi rekayasa persamaan Hagen-Poiseuille untuk celah melingkar konsentris dan eksentris.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah radial $c$; panjang land $L$; diameter $d$; faktor eksentrisitas (hingga 2,5x pada spool menempel dinding).</p>
  <h4>Rumus &amp; prosedur</h4><p>$Q_l = \frac{\pi d c^3 \Delta p}{12\mu L}$: saat keausan menggandakan celah dari $c=5$ &mu;m (0.0010 L/min) ke $c=10$ &mu;m (0.0084 L/min), kebocoran melonjak 8 kali lipat [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: eksentrisitas maksimum menaikkan kebocoran hingga 2,5 kali dibanding posisi konsentris; latihan: hitung kebocoran bila viskositas $\mu$ turun separuh karena oli kepanasan.</p>
  <h4>Batas Cakupan</h4><p>Persamaan kompresibilitas elastohidrodinamik lanjutan tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1B dan Bab 3E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebocoran spool meningkat linier terhadap keausan celah, padahal naiknya sebanding pangkat tiga ($c^3$).</p>
  </details>
  <details>
  <summary><h3>B. Dampak kebocoran internal terhadap drift aktuator dan hilangnya gaya</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengukuran laju turun/geser (creep) silinder akibat kebocoran spool DCV dibanding kebocoran dudukan poppet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Dampak kebocoran internal terhadap drift aktuator dan hilangnya gaya dan mengevaluasi aspek kunci: Pengukuran laju turun/geser (creep) silinder akibat kebocoran spool DCV dibanding kebocoran dudukan poppet.</p>
  <h4>Poin bahasan</h4><p>Pengukuran laju turun/geser (creep) silinder akibat kebocoran spool DCV dibanding kebocoran dudukan poppet.</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan drift $v_d = Q_l / A$; kompensasi oleh PO check atau counterbalance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila kebocoran total katup 4/3 adalah 0,05 L/min pada silinder $d=100$ mm ($A=7854$ mm&sup2;): laju drift mencapai $v_d = (50\text{ cm}^3/\text{min})/(78{,}54\text{ cm}^2) = 0{,}64$ cm/min ($\approx 38$ cm/jam) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: alasan mengapa spool DCV standar selalu disertai PO check untuk menahan beban diam; latihan: hitung laju drift untuk silinder berdiameter lebih kecil ($d=63$ mm).</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulang kalkulasi seal piston (Buku 06).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara kuantitatif alasan penggunaan PO check Bab 12C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan seal silinder bocor padahal penyebab sebenarnya adalah kebocoran land spool katup arah.</p>
  </details>
  <details>
  <summary><h3>C. Kode kebersihan fluida ISO 4406 dan target untuk tiap kelas katup</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Cara membaca tiga angka kode ISO 4406 (&ge;4 &mu;m, &ge;6 &mu;m, &ge;14 &mu;m) dan peta target katup konvensional vs servo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Kode kebersihan fluida ISO 4406 dan target untuk tiap kelas katup dan mengevaluasi aspek kunci: Cara membaca tiga angka kode ISO 4406 (&ge;4 &mu;m, &ge;6 &mu;m, &ge;14 &mu;m) dan peta target katup konvensional vs servo.</p>
  <h4>Poin bahasan</h4><p>Cara membaca tiga angka kode ISO 4406 (&ge;4 &mu;m, &ge;6 &mu;m, &ge;14 &mu;m) dan peta target katup konvensional vs servo.</p>
  <h4>Definisi &amp; notasi</h4><p>ISO 4406 (contoh 18/16/13); batas partikel per mL fluida; kelas kebersihan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Target umum industri: katup arah/tekanan/aliran konvensional = 19/17/14 hingga 18/16/13; proporsional = 17/15/12; servo valve = 16/14/11 atau lebih bersih [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perbedaan tiap 1 tingkat angka ISO 4406 berarti jumlah partikel berlipat ganda; latihan: nilai apakah oli berangka 20/18/15 aman untuk katup proporsional.</p>
  <h4>Batas Cakupan</h4><p>Metodologi penghitung partikel optik laboratorium dibahas di rumpun Tribo/Pemeliharaan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar operasional Bab 13C dan Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Mengira oli baru dari drum pabrikan sudah memenuhi syarat kebersihan servo valve tanpa penyaringan awal.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme keausan abrasif, erosi, dan silting pada celah 3–15 &mu;m</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Bagaimana partikel berukuran sama dengan celah (clearance-sized particles) menjadi penyebab utama spool macet dan bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Mekanisme keausan abrasif, erosi, dan silting pada celah 3–15 &mu;m dan mengevaluasi aspek kunci: Bagaimana partikel berukuran sama dengan celah (clearance-sized particles) menjadi penyebab utama spool macet dan bocor.</p>
  <h4>Poin bahasan</h4><p>Bagaimana partikel berukuran sama dengan celah (clearance-sized particles) menjadi penyebab utama spool macet dan bocor.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga-benda abrasif (three-body abrasion); silting (penyumbatan bertahap oleh partikel halus); scoring.</p>
  <h4>Rumus &amp; prosedur</h4><p>Proses silting: penumpukan partikel di bawah 5 &mu;m di sudut mati celah saat katup lama tidak bergerak menyebabkan kenaikan gaya gesek bertahap hingga spool terkunci di posisi tengah [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup darurat yang tidak pernah diuji berkala gagal bergeser saat dibutuhkan; latihan: susun rekomendasi jadwal siklus pembersihan/exercising untuk katup standby.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rumus tribologi Archard secara penuh.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Bab 3E dan Bab 13C.</p>
  <h4>Kesalahan umum</h4><p>Hanya menyaring partikel besar (&gt;25 &mu;m) padahal keausan kritis spool dipicu oleh partikel 4&ndash;10 &mu;m.</p>
  </details>
  <details>
  <summary><h3>E. Strategi penempatan filter (pressure, return, off-line) untuk proteksi katup</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Perbandingan filter tekanan tinggi di hulu katup proporsional/servo vs filter balik dan kidney loop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Strategi penempatan filter (pressure, return, off-line) untuk proteksi katup dan mengevaluasi aspek kunci: Perbandingan filter tekanan tinggi di hulu katup proporsional/servo vs filter balik dan kidney loop.</p>
  <h4>Poin bahasan</h4><p>Perbandingan filter tekanan tinggi di hulu katup proporsional/servo vs filter balik dan kidney loop.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio filtrasi $\beta_x \ge 200$; filter pressure-line non-bypass untuk servo; return filter.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip perlindungan: pasang filter tekanan tanpa bypass (berperingkat kolaps tinggi $\Delta p \ge 210$ bar) tepat di hulu servo valve disertai indikator clogging elektrik agar tidak memicu pembukaan bypass berpartikel [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sistem besar memakai off-line kidney loop untuk menurunkan kode ISO 4406 secara kontinu; latihan: rancang skema penempatan filter untuk unit press 250 bar dengan 1 katup proporsional.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan konstruksi fisik housing filter tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 16; mengarah ke uji laboratorium/bangku katup Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memasang filter bypass murah tepat di depan servo valve sehingga partikel langsung masuk saat bypass membuka.</p>
  </details>
  <details>
  <summary><h3>F. Evaluasi kebocoran eksternal, pemilihan seal statis, dan inspeksi visual</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pengenalan tanda rembesan dini (sweating vs dripping) dan pencegahan masuknya debu serta kelembapan melalui port breather.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Evaluasi kebocoran eksternal, pemilihan seal statis, dan inspeksi visual dan mengevaluasi aspek kunci: Pengenalan tanda rembesan dini (sweating vs dripping) dan pencegahan masuknya debu serta kelembapan melalui port breather.</p>
  <h4>Poin bahasan</h4><p>Pengenalan tanda rembesan dini (sweating vs dripping) dan pencegahan masuknya debu serta kelembapan melalui port breather.</p>
  <h4>Definisi &amp; notasi</h4><p>Kelas kebocoran (Class 1–4); seal NBR, FKM (Viton), PTFE; kompatibilitas fluida.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan pemeriksaan cepat: tandai semua sambungan setelah pembersihan, operasikan unit hingga suhu kerja penuh, dan periksa dengan kertas penyerap (jangan gunakan tangan telanjang untuk melacak kebocoran bertekanan tinggi!) [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: risiko fatal hydraulic injection injury saat menyentuh semprotan pinhole bertekanan 150 bar; latihan: verifikasi kompatibilitas seal terhadap fluida tahan api HFC/HFD.</p>
  <h4>Batas Cakupan</h4><p>Prosedur medis darurat cedera injeksi tidak dibahas (segera bawa ke RS).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 16A&ndash;E dan menekankan keselamatan ISO 4413.</p>
  <h4>Kesalahan umum</h4><p>Meraba sambungan bertekanan tinggi dengan jari untuk mencari lokasi kebocoran halus.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Pengujian, Verifikasi, dan Kurva Karakteristik Katup</h2></summary>
<p><strong>Catatan:</strong> Menjelaskan prinsip pengujian katup di test bench maupun in-situ menggunakan sensor tekanan, debit, dan suhu.</p>
  <details>
  <summary><h3>A. Konfigurasi dasar test bench katup hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Susunan sumber daya variabel, manometer/transduser, flowmeter, katup beban, dan sistem pendingin uji.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Konfigurasi dasar test bench katup hidrolik dan mengevaluasi aspek kunci: Susunan sumber daya variabel, manometer/transduser, flowmeter, katup beban, dan sistem pendingin uji.</p>
  <h4>Poin bahasan</h4><p>Susunan sumber daya variabel, manometer/transduser, flowmeter, katup beban, dan sistem pendingin uji.</p>
  <h4>Definisi &amp; notasi</h4><p>Test rig; flowmeter turbin/gear; transduser tekanan; pemanas/pendingin teratur (40 &plusmn; 2 &deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Persyaratan uji konsisten: stabilkan viskositas dan suhu fluida sebelum mencatat kurva $\Delta p$–$Q$ atau cracking pressure agar hasil antar pengujian dapat dibandingkan [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menguji katup relief rekondisi sebelum dipasang kembali ke mesin press utama; latihan: petakan lokasi transduser hulu dan hilir untuk mengukur $\Delta p$ akurat.</p>
  <h4>Batas Cakupan</h4><p>Rancangan struktur gedung laboratorium dan sertifikasi ISO/IEC 17025 di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 1D dan Bab 10B.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan hasil uji pada suhu 25 &deg;C dengan lembar data katalog yang diuji pada 40 &deg;C.</p>
  </details>
  <details>
  <summary><h3>B. Uji cracking pressure, override, dan reseat pada katup tekanan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Langkah mengukur titik mulai membuka, tekanan aliran penuh, dan hysteresis saat tekanan diturunkan kembali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Uji cracking pressure, override, dan reseat pada katup tekanan dan mengevaluasi aspek kunci: Langkah mengukur titik mulai membuka, tekanan aliran penuh, dan hysteresis saat tekanan diturunkan kembali.</p>
  <h4>Poin bahasan</h4><p>Langkah mengukur titik mulai membuka, tekanan aliran penuh, dan hysteresis saat tekanan diturunkan kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Cracking pressure ($Q \approx 0{,}2$–$1$ L/min); reseat pressure; hysteresis band.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: naikkan tekanan perlahan sambil mengamati tetesan/aliran kecil pertama di saluran balik ($p_{cr}$), lanjutkan hingga debit penuh ($p_{full}$), lalu turunkan tekanan hingga aliran berhenti ($p_{reseat}$) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: reseat jauh di bawah cracking menandakan gesekan mekanis spool berlebih atau kerusakan pegas; latihan: plot kurva naik-turun dan identifikasi lebar hysteresis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas uji burst pressure destruktif.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 5B&ndash;C.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencatat satu angka tekanan tanpa memeriksa kebocoran reseat saat tekanan kembali turun.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran kebocoran internal dan efisiensi perpindahan pada DCV</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Prosedur dead-heading tiap port kerja (A/B) untuk mengukur aliran keluar di port tangki (T) pada tekanan nominal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pengukuran kebocoran internal dan efisiensi perpindahan pada DCV dan mengevaluasi aspek kunci: Prosedur dead-heading tiap port kerja (A/B) untuk mengukur aliran keluar di port tangki (T) pada tekanan nominal.</p>
  <h4>Poin bahasan</h4><p>Prosedur dead-heading tiap port kerja (A/B) untuk mengukur aliran keluar di port tangki (T) pada tekanan nominal.</p>
  <h4>Definisi &amp; notasi</h4><p>Internal leakage rate (mL/min atau cm&sup3;/min); shifting force test.</p>
  <h4>Rumus &amp; prosedur</h4><p>Metode uji: pasang penutup (blind plug) pada port A dan B, beri tekanan uji (mis. 150 bar) ke port P, lalu tampung dan ukur debit keluar dari port T selama tepat 1 menit [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: membandingkan kebocoran katup bekas dengan batas maksimum lembar data (mis. &lt;40 mL/min); latihan: catat perbedaan kebocoran saat spool di posisi tengah vs tergeser penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian getaran lingkungan transportasi.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung dari hukum kubik Bab 16A.</p>
  <h4>Kesalahan umum</h4><p>Menguji kebocoran dengan katup dalam kondisi dingin sehingga hasil tampak jauh lebih bagus dari kenyataan di mesin panas.</p>
  </details>
  <details>
  <summary><h3>D. Pengujian katup aliran dan linearitas katup proporsional</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Memverifikasi konsistensi debit pada perubahan tekanan beban 20&ndash;200 bar serta pemetaan kurva $Q$ vs arus perintah (I).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pengujian katup aliran dan linearitas katup proporsional dan mengevaluasi aspek kunci: Memverifikasi konsistensi debit pada perubahan tekanan beban 20&ndash;200 bar serta pemetaan kurva $Q$ vs arus perintah (I).</p>
  <h4>Poin bahasan</h4><p>Memverifikasi konsistensi debit pada perubahan tekanan beban 20&ndash;200 bar serta pemetaan kurva $Q$ vs arus perintah (I).</p>
  <h4>Definisi &amp; notasi</h4><p>Regulated flow droop; linearity; deadband; step response.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur uji kompensasi tekanan: tahan bukaan kenop tetap, variasikan katup beban di hilir dari 20 ke 160 bar, dan pastikan penyimpangan debit tetap dalam toleransi katalog (&plusmn;3&ndash;5%) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mendeteksi pegas kompensator lemah bila debit turun drastis pada tekanan tinggi; latihan: plot grafik $I$–$Q$ dan identifikasi titik awal deadband.</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrum FFT instrumen servo tingkat tinggi di luar lingkup.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Bab 11A dan Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Menguji katup aliran tanpa beban bervariasi sehingga kegagalan spool kompensator tidak terdeteksi.</p>
  </details>
  <details>
  <summary><h3>E. Pengujian in-situ tanpa membongkar manifold (diagnostic port testing)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pemanfaatan titik uji cepat (minimess), flowmeter portabel, dan kamera termal untuk melokalisasi masalah di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Pengujian in-situ tanpa membongkar manifold (diagnostic port testing) dan mengevaluasi aspek kunci: Pemanfaatan titik uji cepat (minimess), flowmeter portabel, dan kamera termal untuk melokalisasi masalah di lapangan.</p>
  <h4>Poin bahasan</h4><p>Pemanfaatan titik uji cepat (minimess), flowmeter portabel, dan kamera termal untuk melokalisasi masalah di lapangan.</p>
  <h4>Definisi &amp; notasi</h4><p>In-line hydraulic tester (flow-pressure-temp); differential temperature check.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah isolasi: ukur debit penuh di saluran keluar pompa tanpa beban, lalu naikkan beban dengan katup jarum tester; penurunan debit tajam (&gt;10&ndash;15%) menunjukkan kebocoran internal di katup/pompa yang diuji [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengisolasi apakah penurunan kecepatan press berasal dari pompa aus atau relief bocor tanpa melepas katup satu per satu; latihan: rancang urutan uji 3 titik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi sensor tester elektronik.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17; fondasi langsung troubleshooting Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Membongkar katup secara acak di lapangan sebelum melakukan isolasi jalur menggunakan titik uji.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pemecahan Masalah (Troubleshooting) Katup Hidrolik</h2></summary>
<p><strong>Catatan:</strong> Menyediakan pohon keputusan diagnostik sistematis untuk gejala kegagalan katup arah, tekanan, aliran, dan proporsional.</p>
  <details>
  <summary><h3>A. Gejala katup arah: spool tidak bergeser, lambat, atau macet</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Urutan pengecekan terstruktur dari sinyal listrik, tegangan koil, tekanan pilot, kontaminasi silting, hingga torsi baut berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Gejala katup arah: spool tidak bergeser, lambat, atau macet dan mengevaluasi aspek kunci: Urutan pengecekan terstruktur dari sinyal listrik, tegangan koil, tekanan pilot, kontaminasi silting, hingga torsi baut berlebih.</p>
  <h4>Poin bahasan</h4><p>Urutan pengecekan terstruktur dari sinyal listrik, tegangan koil, tekanan pilot, kontaminasi silting, hingga torsi baut berlebih.</p>
  <h4>Definisi &amp; notasi</h4><p>Manual override pin; coil continuity/resistance; pilot supply $p_X$; drain back-pressure $p_Y$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pohon cepat: (1) tekan manual override pin &mdash; bila bergeser lancar, masalah ada pada koil/PLC/kabel; (2) bila tetap macet saat ditekan, curigai silting, baut terlalu kencang, atau tekanan pilot kurang [S4][S7].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: teknisi mengganti 2 solenoid baru padahal penyebab sebenarnya adalah port drain Y tersumbat; latihan: ukur hambatan ohm koil 24 VDC (30 W &rarr; $R = 24^2/30 = 19{,}2\,\Omega$).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup debugging kode program PLC.</p>
  <h4>Keterkaitan</h4><p>Prasyarat Bab 3 dan Bab 4E.</p>
  <h4>Kesalahan umum</h4><p>Memukul bodi katup atau menekan manual override terlalu keras hingga membengkokkan pin dorong.</p>
  </details>
  <details>
  <summary><h3>B. Gejala katup tekanan: tidak tercapai, terlalu tinggi, atau berosilasi/chatter</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Diagnosa sumbatan orifice balancing, pegas patah, keausan dudukan pilot, dan tekanan balik di port vent/drain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Gejala katup tekanan: tidak tercapai, terlalu tinggi, atau berosilasi/chatter dan mengevaluasi aspek kunci: Diagnosa sumbatan orifice balancing, pegas patah, keausan dudukan pilot, dan tekanan balik di port vent/drain.</p>
  <h4>Poin bahasan</h4><p>Diagnosa sumbatan orifice balancing, pegas patah, keausan dudukan pilot, dan tekanan balik di port vent/drain.</p>
  <h4>Definisi &amp; notasi</h4><p>Orifice tersumbat; wire drawing seat; pegas lelah; resonansi debit rendah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tabel gejala: (a) tekanan tidak mau naik &rarr; relief terbuka/kotoran di pilot seat/vent terbuka; (b) tekanan meledak tinggi &rarr; orifice balancing buntu/drain tersumbat; (c) suara nyaring bergetar &rarr; udara/aerasi atau ukuran terlalu besar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: serpihan selang menyumbat orifice pilot relief sehingga unit langsung gagal membangun tekanan kerja; latihan: bedakan gejala udara terjebak vs keausan seat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kegagalan motor penggerak pompa.</p>
  <h4>Keterkaitan</h4><p>Mengacu pada Bab 5, Bab 6, Bab 7, dan Bab 14B.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti kartrid baru tanpa membersihkan sumber kotoran di tangki atau selang yang mengelupas.</p>
  </details>
  <details>
  <summary><h3>C. Gejala katup aliran dan check valve: kecepatan berubah, drift, dan kejut</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Memetakan kegagalan spool kompensator macet, reverse check bocor, dan pegas check patah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Gejala katup aliran dan check valve: kecepatan berubah, drift, dan kejut dan mengevaluasi aspek kunci: Memetakan kegagalan spool kompensator macet, reverse check bocor, dan pegas check patah.</p>
  <h4>Poin bahasan</h4><p>Memetakan kegagalan spool kompensator macet, reverse check bocor, dan pegas check patah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kompensator lengket; internal bypass leakage; chatter check valve.</p>
  <h4>Rumus &amp; prosedur</h4><p>Isolasi check valve: bila silinder merosot walau PO check terpasang, pisahkan jalur selang di sisi pilot untuk memastikan tekanan sisa tidak menahan pin pilot tetap terbuka [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: katup 4/3 closed center yang memerangkap tekanan pilot di PO check menyebabkan beban tidak pernah terkunci; latihan: diagnosis kecepatan turun tidak stabil pada beban overrunning.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kegagalan mekanis bantalan silinder.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke Bab 9, Bab 11, dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi posisi tengah DCV saat mendiagnosis kegagalan penguncian PO check.</p>
  </details>
  <details>
  <summary><h3>D. Gejala katup proporsional dan servo: hunting, offset, dan respons lambat</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pemeriksaan kualitas daya listrik, sinyal referensi, dither, noise EMI, dan kebersihan oli ISO 4406.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Gejala katup proporsional dan servo: hunting, offset, dan respons lambat dan mengevaluasi aspek kunci: Pemeriksaan kualitas daya listrik, sinyal referensi, dither, noise EMI, dan kebersihan oli ISO 4406.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan kualitas daya listrik, sinyal referensi, dither, noise EMI, dan kebersihan oli ISO 4406.</p>
  <h4>Definisi &amp; notasi</h4><p>Cable shielding; ground loop; offset nulling; hysteresis berlebih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist verifikasi: (1) pastikan tegangan suplai amplifier stabil; (2) periksa arus koil aktual dengan clamp meter; (3) periksa suhu dan kode kebersihan oli; (4) ukur deviasi sensor LVDT [S4][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kabel sinyal 0&ndash;10 V yang dipasang sejajar kabel motor listrik 3-fasa menyebabkan katup bergetar akibat interferensi EMI; latihan: susun rencana isolasi EMI.</p>
  <h4>Batas Cakupan</h4><p>Perbaikan papan PCB amplifier tingkat komponen tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan Bab 13 dan Bab 16C.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan kalibrasi elektronik untuk gejala tersendat yang sebenarnya disebabkan oleh kontaminasi partikel halus.</p>
  </details>
  <details>
  <summary><h3>E. Dokumentasi akar masalah (root cause) dan analisis kegagalan berulang</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Pencatatan kronologi gejala, pembacaan parameter uji, inspeksi foto komponen rusak, dan tindakan pencegahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Dokumentasi akar masalah (root cause) dan analisis kegagalan berulang dan mengevaluasi aspek kunci: Pencatatan kronologi gejala, pembacaan parameter uji, inspeksi foto komponen rusak, dan tindakan pencegahan.</p>
  <h4>Poin bahasan</h4><p>Pencatatan kronologi gejala, pembacaan parameter uji, inspeksi foto komponen rusak, dan tindakan pencegahan.</p>
  <h4>Definisi &amp; notasi</h4><p>5-Why analysis; rekaman tekanan/suhu/kode ISO 4406; MTBF.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur penutupan kasus: pastikan setiap penggantian katup disertai catatan penyebab mendasar (kontaminasi, panas, lonjakan tekanan, atau salah pemasangan) dan verifikasi uji ulang sebelum mesin diserahkan ke produksi [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pola kegagalan relief valve berulang setiap 3 bulan terungkap akibat pendingin buntu dan suhu oli 78 &deg;C; latihan: buat log 5-Why untuk spool macet.</p>
  <h4>Batas Cakupan</h4><p>Metode manajemen mutu Six Sigma organisasi di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 18; menuju panduan keselamatan dan seleksi Bab 19&ndash;20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggantian suku cadang selesai tanpa memperbaiki pemicu fisiknya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Keselamatan Kerja, Kepatuhan ISO 4413, dan Pemeliharaan Preventif</h2></summary>
<p><strong>Catatan:</strong> Menerapkan prinsip keselamatan sistem daya fluida, prosedur pelepasan energi tersimpan, dan jadwal perawatan katup.</p>
  <details>
  <summary><h3>A. Aturan keselamatan dasar sistem katup menurut ISO 4413:1998 / EN ISO 4413</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Prinsip pencegahan bahaya energi fluida bertekanan tinggi, pengamanan gagal-aman, dan batas akses pengatur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Aturan keselamatan dasar sistem katup menurut ISO 4413:1998 / EN ISO 4413 dan mengevaluasi aspek kunci: Prinsip pencegahan bahaya energi fluida bertekanan tinggi, pengamanan gagal-aman, dan batas akses pengatur.</p>
  <h4>Poin bahasan</h4><p>Prinsip pencegahan bahaya energi fluida bertekanan tinggi, pengamanan gagal-aman, dan batas akses pengatur.</p>
  <h4>Definisi &amp; notasi</h4><p>Zero-energy state; fail-safe design; pelindung semprotan (hose bursting guards); penandaan permanen.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persyaratan inti EN ISO 4413: semua sistem wajib memiliki alat pembatas tekanan yang andal, katup penahan beban vertikal yang aman, serta label identifikasi jelas untuk setiap fungsi katup dan arah aliran [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pemasangan label permanen logam pada manifold agar operator tidak membuka katup isolasi yang salah; latihan: audit 5 poin keselamatan pada skematik press.</p>
  <h4>Batas Cakupan</h4><p>Regulasi K3 negara tertentu dibahas sesuai konteks yurisdiksi masing-masing.</p>
  <h4>Keterkaitan</h4><p>Menyatukan semua catatan keselamatan dari Bab 1&ndash;18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pelabelan port dan mengandalkan ingatan operator senior untuk fungsi tuas manual.</p>
  </details>
  <details>
  <summary><h3>B. Prosedur Lockout/Tagout (LOTO) dan pelepasan energi tersimpan</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Langkah aman mengisolasi tekanan pompa, mengosongkan akumulator, dan mengganjal beban mekanis sebelum membuka katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Prosedur Lockout/Tagout (LOTO) dan pelepasan energi tersimpan dan mengevaluasi aspek kunci: Langkah aman mengisolasi tekanan pompa, mengosongkan akumulator, dan mengganjal beban mekanis sebelum membuka katup.</p>
  <h4>Poin bahasan</h4><p>Langkah aman mengisolasi tekanan pompa, mengosongkan akumulator, dan mengganjal beban mekanis sebelum membuka katup.</p>
  <h4>Definisi &amp; notasi</h4><p>LOTO; mechanical prop/block; bleed-down port; verifikasi tekanan nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan wajib: (1) turunkan atau ganjal beban mekanis ke posisi aman; (2) matikan dan kunci sumber listrik pompa; (3) operasikan katup manual/bleed untuk membuang tekanan terperangkap; (4) baca manometer 0 bar [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bahaya silinder besar yang masih menahan tekanan meski pompa mati; latihan: identifikasi titik tekanan terperangkap pada rangkaian yang memakai dual PO check.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup prosedur izin kerja ruang terbatas (confined space).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8E dan Bab 9E.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengendurkan baut manifold setelah menekan tombol stop listrik tanpa membuang tekanan sisa.</p>
  </details>
  <details>
  <summary><h3>C. Program pemeliharaan preventif (PM) dan pemantauan kondisi katup</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Menentukan interval inspeksi visual, uji fungsi manual katup darurat, pengambilan sampel oli, dan pengukuran suhu termal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Program pemeliharaan preventif (PM) dan pemantauan kondisi katup dan mengevaluasi aspek kunci: Menentukan interval inspeksi visual, uji fungsi manual katup darurat, pengambilan sampel oli, dan pengukuran suhu termal.</p>
  <h4>Poin bahasan</h4><p>Menentukan interval inspeksi visual, uji fungsi manual katup darurat, pengambilan sampel oli, dan pengukuran suhu termal.</p>
  <h4>Definisi &amp; notasi</h4><p>Jadwal harian, bulanan, tahunan; analisis oli periodik; trend kebocoran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Contoh jadwal terstruktur: mingguan = cek suara/suhu badan katup & kebocoran; bulanan = cek indikator filter & uji manual katup standby; 6&ndash;12 bulanan = sampel ISO 4406 dan uji titik tekanan [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mendeteksi peningkatan suhu badan relief valve 8 &deg;C dalam sebulan sebagai indikator dini erosi dudukan; latihan: susun tabel PM untuk panel manifold utama.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan gudang suku cadang perusahaan di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke pencegahan silting Bab 16D.</p>
  <h4>Kesalahan umum</h4><p>Menjalankan strategi run-to-failure pada katup keselamatan beban vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Rekondisi, penggantian O-ring, dan penyimpanan suku cadang katup</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Kapan katup layak diservis (ganti seal/koil) dibanding diganti baru (keausan land spool/bodi) serta tata cara penyimpanan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Rekondisi, penggantian O-ring, dan penyimpanan suku cadang katup dan mengevaluasi aspek kunci: Kapan katup layak diservis (ganti seal/koil) dibanding diganti baru (keausan land spool/bodi) serta tata cara penyimpanan.</p>
  <h4>Poin bahasan</h4><p>Kapan katup layak diservis (ganti seal/koil) dibanding diganti baru (keausan land spool/bodi) serta tata cara penyimpanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Shelf life elastomer (NBR/FKM); perlindungan korosi VCI; penutup port debu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan keputusan: ganti seluruh katup bila ditemukan keausan alur/scoring pada spool presisi atau wire-drawing parah pada bodi utama karena celah mikro tidak dapat dipulihkan di bengkel standar [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menyimpan katup cadangan dengan plug plastik rapat di ruang kering jauh dari ozon dan sinar UV; latihan: periksa usia simpan kit seal sebelum dipasang.</p>
  <h4>Batas Cakupan</h4><p>Metode manufaktur rekondisi grinding pabrik khusus tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 16F dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan port katup cadangan terbuka di rak berdebu sebelum pemasangan.</p>
  </details>
  <details>
  <summary><h3>E. Audit kepatuhan keselamatan dan dokumentasi perubahan desain (MOC)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengendalikan perubahan kecil seperti menukar tipe spool, mengubah setelan tekanan, atau mengganti merek katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Audit kepatuhan keselamatan dan dokumentasi perubahan desain (MOC) dan mengevaluasi aspek kunci: Mengendalikan perubahan kecil seperti menukar tipe spool, mengubah setelan tekanan, atau mengganti merek katup.</p>
  <h4>Poin bahasan</h4><p>Mengendalikan perubahan kecil seperti menukar tipe spool, mengubah setelan tekanan, atau mengganti merek katup.</p>
  <h4>Definisi &amp; notasi</h4><p>Management of Change (MOC); pembaruan skematik as-built; otorisasi teknik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur MOC: setiap kali tipe spool atau nilai tekanan diubah, perbarui gambar ISO 1219, hitung ulang margin tekanan &amp; arus balik, verifikasi kompatibilitas ISO 4401/5781, dan arsipkan bukti persetujuan [S1][S2][S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergantian spool E menjadi spool H mengubah perilaku penahanan beban saat netral; latihan: buat formulir persetujuan perubahan 1 halaman.</p>
  <h4>Batas Cakupan</h4><p>Sistem manajemen mutu ISO 9001 umum di luar lingkup buku ini.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 19; menjembatani ke sintesis perancangan akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengganti spesifikasi katup di lapangan tanpa memperbarui skematik asli sehingga membingungkan tim perawatan berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Metodologi Pemilihan Katup dan Sintesis Proyek</h2></summary>
<p><strong>Catatan:</strong> Menyatukan seluruh pengetahuan Buku 05 ke dalam alur kerja sistematis dari kebutuhan fungsional hingga daftar komponen (BOM) terverifikasi.</p>
  <details>
  <summary><h3>A. Daftar periksa kebutuhan fungsional dan kondisi operasi</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Mengumpulkan seluruh parameter masukan: tekanan kerja maksimum/puncak, debit maju/balik, jenis fluida, suhu, siklus kerja, dan lingkungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Daftar periksa kebutuhan fungsional dan kondisi operasi dan mengevaluasi aspek kunci: Mengumpulkan seluruh parameter masukan: tekanan kerja maksimum/puncak, debit maju/balik, jenis fluida, suhu, siklus kerja, dan lingkungan.</p>
  <h4>Poin bahasan</h4><p>Mengumpulkan seluruh parameter masukan: tekanan kerja maksimum/puncak, debit maju/balik, jenis fluida, suhu, siklus kerja, dan lingkungan.</p>
  <h4>Definisi &amp; notasi</h4><p>Lembar spesifikasi (Valve Datasheet); $p_{work}$, $p_{peak}$, $Q_{ext}$, $Q_{ret}$, ISO VG, $T_{amb}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: verifikasi rasio luas silinder untuk menghitung $Q_{ret}$, petakan kebutuhan fail-safe saat daya hilang, dan tetapkan target kebersihan ISO 4406 sebelum memilih merek atau model [S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengisi lembar spesifikasi lengkap untuk sistem press dua tahap; latihan: temukan parameter hilang dari deskripsi proyek singkat.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan pompa dan silinder dilakukan sesuai panduan Buku 03 dan Buku 06.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 1&ndash;19.</p>
  <h4>Kesalahan umum</h4><p>Memilih katup langsung dari katalog hanya berdasarkan ukuran diameter pipa saluran.</p>
  </details>
  <details>
  <summary><h3>B. Alur seleksi terintegrasi: arah, tekanan, aliran, dan modulasi proporsional</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Matriks keputusan bertahap memilih keluarga katup paling sederhana yang memenuhi presisi, efisiensi, dan keselamatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Alur seleksi terintegrasi: arah, tekanan, aliran, dan modulasi proporsional dan mengevaluasi aspek kunci: Matriks keputusan bertahap memilih keluarga katup paling sederhana yang memenuhi presisi, efisiensi, dan keselamatan.</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan bertahap memilih keluarga katup paling sederhana yang memenuhi presisi, efisiensi, dan keselamatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Decision matrix; trade-off on/off vs proporsional; sandwich modular vs line-mounted.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan seleksi: (1) tentukan katup arah &amp; pola tengah (Bab 2&ndash;4); (2) tambahkan pengaman tekanan &amp; beban (Bab 5&ndash;10); (3) pilih kontrol kecepatan &amp; check (Bab 11&ndash;12); (4) evaluasi proporsional bila diperlukan (Bab 13) [S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: memilih stack modular ISO 4401 + ISO 5781 untuk menghemat kebocoran fitting; latihan: sederhanakan sirkuit yang memakai katup berlebih.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup evaluasi tender komersial pabrikan.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan semua keluarga katup yang dipelajari.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan katup proporsional mahal untuk tugas on/off sederhana yang cukup dilayani solenoid standar.</p>
  </details>
  <details>
  <summary><h3>C. Verifikasi silang batas kinerja: $\Delta p$, panas, pilot, dan gaya aliran</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Audit akhir terhadap operating envelope, rugi daya panas rata-rata, kecukupan tekanan pilot, dan batas tekanan port T.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Verifikasi silang batas kinerja: $\Delta p$, panas, pilot, dan gaya aliran dan mengevaluasi aspek kunci: Audit akhir terhadap operating envelope, rugi daya panas rata-rata, kecukupan tekanan pilot, dan batas tekanan port T.</p>
  <h4>Poin bahasan</h4><p>Audit akhir terhadap operating envelope, rugi daya panas rata-rata, kecukupan tekanan pilot, dan batas tekanan port T.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit envelope; $\sum P_{loss}$; $p_{pilot,\min}$; $p_{T,\max}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kuantitatif wajib: hitung $\Delta p$ melewati tiap katup pada aliran puncak, jumlahkan daya panas, cek apakah unloading dibutuhkan, dan verifikasi margin tekanan antar katup tekanan minimal 15&ndash;25 bar [S1][S2][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menemukan potensi gagal geser spool NG25 tandem karena lupa memasang pilot eksternal X; latihan: jalankan audit 4 poin pada skematik contoh.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup simulasi perangkat lunak komersial tertentu.</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 4B, Bab 10A, dan Bab 15E.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan perhitungan rugi daya termal hingga mesin dioperasikan dan mengalami overheat.</p>
  </details>
  <details>
  <summary><h3>D. Penyusunan Bill of Materials (BOM) dan spesifikasi pemasangan akhir</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Menyusun rincian lengkap kode pemesanan, kit seal, baut mounting, koil listrik, serta label identifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Penyusunan Bill of Materials (BOM) dan spesifikasi pemasangan akhir dan mengevaluasi aspek kunci: Menyusun rincian lengkap kode pemesanan, kit seal, baut mounting, koil listrik, serta label identifikasi.</p>
  <h4>Poin bahasan</h4><p>Menyusun rincian lengkap kode pemesanan, kit seal, baut mounting, koil listrik, serta label identifikasi.</p>
  <h4>Definisi &amp; notasi</h4><p>BOM; ordering code; tegangan koil; konektor DIN 43650/EN 175301-803; kelas baut ISO 898-1.</p>
  <h4>Rumus &amp; prosedur</h4><p>Checklist BOM: pastikan kode mencakup ukuran NG, tipe spool, jenis aktuasi, tegangan koil, konfigurasi pilot/drain (X/Y), material seal (NBR/FKM), serta kelengkapan baut dan O-ring yang cocok [S1][S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: mengurai kode katalog katup 4/3 solenoid untuk menghindari kesalahan pemesanan koil 24 VDC vs 230 VAC; latihan: verifikasi kecocokan kit baut untuk susunan 2 sandwich plate.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengadaan logistik dan bea cukai impor.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 20B&ndash;C.</p>
  <h4>Kesalahan umum</h4><p>Memesan katup tanpa mencantumkan spesifikasi seal atau tegangan koil yang tepat.</p>
  </details>
  <details>
  <summary><h3>E. Proyek penutup dan jembatan ke Buku 06 (Silinder dan Motor Hidrolik)</h3></summary>
  <p><strong>Catatan:</strong> Menitikberatkan analisis spesifik pada Studi kasus perancangan paket katup lengkap beserta pemetaan antarmuka menuju perancangan aktuator pada buku berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menerapkan konsep Proyek penutup dan jembatan ke Buku 06 (Silinder dan Motor Hidrolik) dan mengevaluasi aspek kunci: Studi kasus perancangan paket katup lengkap beserta pemetaan antarmuka menuju perancangan aktuator pada buku berikutnya.</p>
  <h4>Poin bahasan</h4><p>Studi kasus perancangan paket katup lengkap beserta pemetaan antarmuka menuju perancangan aktuator pada buku berikutnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Antarmuka manifold-ke-aktuator; spesifikasi port kerja; parameter kontrol kecepatan dan penahan beban.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tugas akhir: rancang paket katup untuk unit pengangkat vertikal 10 ton (maju cepat, tahan aman tanpa drift, turun halus terkendali, hemat energi idle) lengkap dengan daftar setelan tekanan, verifikasi daya panas, dan rencana PM [S1][S2][S3][S4].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: integrasi relief, Hi-Lo unloading, DCV 4/3 pilot eksternal, meter-out flow control, dan counterbalance port-mounted; latihan: dokumentasikan batas cakupan sebelum diserahkan ke tim perancangan silinder (Buku 06).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan gaya, kecepatan, dan tekuk silinder maupun torsi motor hidrolik diserahkan sepenuhnya ke Buku 06.</p>
  <h4>Keterkaitan</h4><p>Menutup Buku 05 dan menjadi pintu masuk langsung ke Buku 06.</p>
  <h4>Kesalahan umum</h4><p>Menyerahkan skematik katup akhir tanpa mencantumkan nilai setelan tekanan dan target kebersihan fluida ISO 4406.</p>
  </details>
</details>

<h2>Daftar Pustaka dan Standar Rujukan</h2>
<ul>
<li>[S1] ISO 4401:2005. <em>Hydraulic fluid power &mdash; Four-port directional control valves &mdash; Mounting surfaces</em>. International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/33366/8abef1e11426419e988d0d886b3771ab/ISO-4401-2005.pdf">Sampel resmi ISO 4401:2005</a>.</li>
<li>[S2] ISO 5781:2016. <em>Hydraulic fluid power &mdash; Pressure-reducing valves, sequence valves, unloading valves, throttle valves and check valves &mdash; Mounting surfaces</em>. International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/62774/943ab58c67df45f98acd0575c43e2eda/ISO-5781-2016.pdf">Sampel resmi ISO 5781:2016</a>.</li>
<li>[S3] ISO 4413:1998 (serta padanan EN ISO 4413). <em>Hydraulic fluid power &mdash; General rules and safety requirements for systems and their components</em>. International Organization for Standardization. <a href="https://cdn.standards.iteh.ai/samples/21935/5c15ce3076c746f5b8a252dcbeadfa9b/ISO-4413-1998.pdf">Sampel resmi ISO 4413:1998</a>.</li>
<li>[S4] Esposito, A. (2009). <em>Fluid Power with Applications</em> (ed. 7). Pearson. ISBN-13: 978-0-13-513690-4. <a href="https://www.pearson.com/en-us/subject-catalog/p/fluid-power-with-applications/P200000001006/9780135136904">Halaman katalog Pearson</a>.</li>
<li>[S5] ISO 1219-1:2012/Amd.1:2016. <em>Fluid power systems and components &mdash; Graphical symbols and circuit diagrams &mdash; Part 1</em>. International Organization for Standardization.</li>
<li>[S6] Merritt, H. E. (1967). <em>Hydraulic Control Systems</em>. John Wiley &amp; Sons. ISBN-13: 978-0-471-59617-2.</li>
<li>[S7] Parr, A. (2011). <em>Hydraulics and Pneumatics: A Technician's and Engineer's Guide</em> (ed. 3). Butterworth-Heinemann. ISBN-13: 978-0-08-096674-8.</li>
</ul>

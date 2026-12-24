<h1>Asap yang Diatur: Emisi HC, CO, NOx dan Katalis</h1>

<h2>Daftar Bab Buku 20</h2>

<p><strong>Batas Cakupan:</strong> Pembentukan polutan di dalam silinder: HC (unburned hydrocarbon), CO (incomplete combustion), NOx (suhu tinggi), partikulat (diesel dan GDI); faktor-faktor: AFR, timing, suhu, embun/kelembapan; standar emisi Euro 4–7 (terverifikasi: Regulation (EU) 2024/1257) dan regulasi Indonesia (terverifikasi: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017, Euro 4); aftertreatment: three-way catalyst (TWC), lambda control, catalyst monitoring; EGR sekilas; evaporative emission (EVAP); pengukuran emisi (gas analyzer, opacimeter, pengantar PEMS); downsizing, elektrifikasi, dan strategi armada ada di Buku 24 (Konversi Energi dan Termofluida). TIDAK membahas kimia katalisis permukaan mendalam (di luar cakupan seri ini), tidak membahas DPF dan SCR detail (milik Buku 21 (Konversi Energi dan Termofluida)), dan tidak membahas regulasi dan pengujian sertifikasi kendaraan penuh (di luar cakupan seri ini).</p>

<p><strong>Rujukan Primer &amp; Regulasi Utama:</strong> Heywood, J. B. (2018), <em>Internal Combustion Engine Fundamentals</em> (ed. ke-2), McGraw-Hill Education, ISBN 978-1-260-11610-6 (Bab 11); Pulkrabek, W. W. (2014), <em>Engineering Fundamentals of the Internal Combustion Engine</em> (ed. ke-2), Pearson Education, ISBN 978-1-292-02729-6 (Bab 9); Ferguson, C. R., &amp; Kirkpatrick, A. T. (2015), <em>Internal Combustion Engines: Applied Thermosciences</em> (ed. ke-3), John Wiley &amp; Sons, ISBN 978-1-118-53331-4 (Bab 7); Kementerian Lingkungan Hidup dan Kehutanan RI (2017), <em>Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017</em> (Baku Mutu Emisi Euro 4 Kategori M, N, O); European Union (2024), <em>Regulation (EU) 2024/1257</em> (Euro 7 — EUR-Lex); AECC (Association for Emissions Control by Catalyst) (2020), <em>Light-Duty Emissions Standards — Euro 6</em> (rujukan sekunder ringkasan batas emisi Euro 6 dan RDE); Crown Oil, <em>Euro 6 Emissions Standards Guide</em> (rujukan sekunder tabel perbandingan batas emisi Euro 6c/6d/6d-TEMP).</p>

<details>
<summary><h2>Bab 1: Peta Polutan Gas Buang dan Batas Cakupan Emisi Mesin</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedakan gas buang produk pembakaran ideal ($\text{CO}_2, \text{H}_2\text{O}, \text{N}_2$) dari polutan terregulasi (HC, CO, NOx, PM/PN) serta menegaskan batas Buku 20 dari DPF/SCR (Buku 21).</p>

  <details>
  <summary><h3>A. Gas buang ideal vs polutan terregulasi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan hasil pembakaran sempurna hidrokarbon dari emisi beracun akibat ketidaksempurnaan dan suhu tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengklasifikasikan komponen gas buang utama dan asal fisiknya di dalam silinder.</p>
  <h4>Poin bahasan</h4><p>Produk ideal: $\text{N}_2$, $\text{CO}_2$, $\text{H}_2\text{O}$ (dan $\text{O}_2$ berlebih pada campuran kurus); polutan terregulasi: CO (oksida parsial), HC (hidrokarbon tak terbakar), NOx (nitrat termal), PM/PN (jelaga).</p>
  <h4>Definisi &amp; notasi</h4><p>Reaksi stoikiometri hidrokarbon: $\text{C}_a\text{H}_b + (a + b/4)(\text{O}_2 + 3{,}76\,\text{N}_2) \to a\,\text{CO}_2 + (b/2)\,\text{H}_2\text{O} + 3{,}76(a + b/4)\,\text{N}_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan gas rumah kaca ($\text{CO}_2$, dibahas terkait efisiensi/armada di Buku 24) dari polutan lokal beracun (CO, HC, NOx, PM).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pembakaran nyata mesin bensin, meski bahan bakar disetel stoikiometris, gas keluar silinder masih mengandung sekitar $0{,}5\%$–$1{,}5\%$ CO dan ribuan ppm NOx sebelum masuk katalis! Latihan: sebutkan mengapa $\text{CO}_2$ tidak dihapus oleh <em>three-way catalyst</em> (TWC).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia katalisis permukaan mendalam. Rujukan: Heywood (2018), bab 11; Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi peta konsep dasar bagi Bab 2–17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <em>catalytic converter</em> dapat menurunkan emisi gas rumah kaca $\text{CO}_2$ menjadi nol.</p>
  </details>

  <details>
  <summary><h3>B. Satuan pengukuran emisi: ppm, persen volume, g/km, dan g/(kW·h)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan satuan konsentrasi gas buang (<em>raw exhaust</em>) terhadap satuan regulasi jarak atau daya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca tidak keliru membandingkan angka <code>%</code>/<code>ppm</code> hasil uji berkala dengan batas <code>mg/km</code> sertifikasi.</p>
  <h4>Poin bahasan</h4><p>Konsentrasi volume/mol: <code>ppm</code> ($10^{-6}$), <code>%</code> ($10^{-2}$, $1\% = 10{.}000\,\text{ppm}$); emisi spesifik daya: <code>g/(kW·h)</code> (mesin berat/stasioner); emisi berbasis jarak: <code>mg/km</code> atau <code>g/km</code> (mobil penumpang).</p>
  <h4>Definisi &amp; notasi</h4><p>Konversi massa dari konsentrasi: $\dot{m}_i = \dot{m}_e \cdot y_i \cdot \frac{M_i}{M_e}$, di mana $y_i$ fraksi mol, $M_i$ massa molar polutan, dan $M_e \approx 29\,\text{g/mol}$ massa molar gas buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah data berasal dari <em>raw gas analyzer</em> (<code>%</code>, <code>ppm</code>) atau <em>chassis/engine dyno</em> (<code>mg/km</code>, <code>g/(kW·h)</code>).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gas buang memiliki konsentrasi NO = $500\,\text{ppm}$ ($y = 5\times 10^{-4}$), $\dot{m}_e = 0{,}050\,\text{kg/s}$, $M_{\text{NO}} = 30\,\text{g/mol}$, $M_e = 29\,\text{g/mol}$: laju massa NO adalah $0{,}050 \times (5\times 10^{-4}) \times (30/29) = 25{,}9\,\text{mg/s}$. Latihan: hitung emisi dalam <code>g/km</code> jika kendaraan melaju $72\,\text{km/h}$ ($20\,\text{m/s}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur koreksi kelembapan/CVS penuh sertifikasi. Rujukan: Heywood (2018), bab 2 & bab 11.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada Bab 8 (standar Euro/Indonesia) dan Bab 13 (gas analyzer).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan angka <code>0,5% CO</code> pada <em>gas analyzer</em> langsung dengan batas <code>1.000 mg/km</code> Euro 6.</p>
  </details>

  <details>
  <summary><h3>C. Dampak lingkungan dan kesehatan polutan kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas alasan CO, HC, NOx, dan PM diatur ketat oleh hukum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami prioritas regulasi emisi berbeda antara mesin bensin dan diesel.</p>
  <h4>Poin bahasan</h4><p>CO: mengikat hemoglobin darah; HC: prekursor ozon troposfer (<em>smog</em>) dan karsinogenik tertentu; NOx: hujan asam, ozon, iritasi paru; PM/PN: menembus paru-paru halus hingga aliran darah.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas paparan kesehatan manusia dirangkum oleh pedoman kualitas udara; buku ini berfokus pada asal dan kendali teknik mesinnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kaitkan tiap polutan dengan risiko utamanya dan alasan regulasi modern mulai mengatur jumlah partikel (<strong>PN</strong>) hingga ukuran <code>10 nm</code> (Euro 7).</p>
  <h4>Contoh &amp; latihan</h4><p>Partikel ultrafine ($< 100\,\text{nm}$) hampir tidak bermassa sehingga lolos batas <code>mg/km</code> (<strong>PM</strong>), namun jumlahnya (<strong>PN</strong>) sangat berbahaya bagi paru-paru — itulah alasan standar Euro 6/7 membatasi <strong>PN</strong>! Latihan: sebutkan dua polutan yang menjadi fokus utama regulasi mesin diesel dibanding mesin bensin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toksikologi medis klinis. Rujukan: Pulkrabek (2014), bab 9; Regulation (EU) 2024/1257.</p>
  <h4>Keterkaitan</h4><p>Memotivasi pembahasan standar pada Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gas buang yang jernih tanpa asap hitam otomatis bebas dari NOx dan partikel ultrafine.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan profil emisi mesin bensin (SI) versus diesel (CI)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan tingkat CO, HC, NOx, dan PM antara pembakaran premiks stoikiometris dan difusi kurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin bensin cukup memakai TWC sementara diesel membutuhkan DPF/SCR.</p>
  <h4>Poin bahasan</h4><p>Bensin PFI/DI stoikiometris: $\text{O}_2$ keluar silinder rendah $\to$ TWC sanggup mereduksi NOx sekaligus mengoksidasi CO & HC; Diesel campuran kurus ($\lambda > 1$): CO/HC relatif rendah, namun $\text{O}_2$ tinggi mencegah TWC mereduksi NOx, serta PM/jelaga jauh lebih tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Kehadiran oksigen bebas ($> 1$–$2\%$) di gas buang diesel mematikan kemampuan reduksi NOx pada katalis tiga arah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis siklus dan $\lambda$ operasi terlebih dahulu sebelum memilih teknologi <em>aftertreatment</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel yang beroperasi pada $\lambda = 1{,}8$ menghasilkan CO sangat rendah ($< 0{,}1\%$), tetapi mengandung sekitar $9\%$ oksigen bebas di knalpot sehingga tidak mungkin memakai TWC untuk menghapus NOx! Latihan: jelaskan alasan mesin bensin GDI modern mulai membutuhkan filter partikulat (GPF).</p>
  <h4>Batas Cakupan</h4><p>Detail DPF dan SCR merupakan cakupan Buku 21. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan TWC (Bab 9) dan batas ke Buku 21.</p>
  <h4>Kesalahan umum</h4><p>Mencoba memasang <em>three-way catalyst</em> bensin pada mesin diesel untuk menurunkan emisi NOx.</p>
  </details>

  <details>
  <summary><h3>E. Pemisahan strategi in-cylinder vs aftertreatment</h3></summary>
  <p><strong>Catatan:</strong> Membedakan upaya mencegah terbentuknya polutan di dalam ruang bakar dari pembersihan gas di knalpot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami sinergi antara kalibrasi mesin dan katalis.</p>
  <h4>Poin bahasan</h4><p><em>In-cylinder control</em>: AFR, <em>timing</em>, EGR, temperatur, bentuk ruang bakar; <em>Aftertreatment</em>: TWC, DOC, GPF, DPF, SCR; mengapa keduanya dibutuhkan bersama untuk memenuhi Euro 4–7.</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi konversi katalis $\eta_{\text{cat}} = \frac{C_{\text{in}} - C_{\text{out}}}{C_{\text{in}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekan emisi <em>engine-out</em> serendah mungkin terlebih dahulu tanpa mengorbankan BSFC berlebih -> bersihkan sisanya dengan <em>aftertreatment</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika emisi NOx <em>engine-out</em> adalah $1{.}200\,\text{ppm}$ dan regulasi menuntut keluaran $< 60\,\text{ppm}$, maka katalis wajib mempertahankan efisiensi konversi $\eta_{\text{cat}} \ge (1200 - 60)/1200 = 95{,}0\%$! Latihan: hitung keluaran <em>tailpipe</em> bila $\eta_{\text{cat}}$ turun menjadi $80\%$ akibat penuaan katalis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan <em>catalyst washcoat</em> kimia. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2–6 (<em>in-cylinder</em>) ke Bab 9–11 (<em>aftertreatment</em>).</p>
  <h4>Kesalahan umum</h4><p>Menganggap katalis knalpot yang sehat mampu mengatasi kerusakan pembakaran berat (<em>misfire</em> parah).</p>
  </details>

  <details>
  <summary><h3>F. Batas cakupan Buku 20 terhadap Buku 21 dan Buku 24</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan topik Buku 20 dari teknologi diesel lanjut (DPF/SCR) dan strategi armada/elektrifikasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca tahu tepat di mana mencari pembahasan lanjutan di luar emisi dasar dan TWC.</p>
  <h4>Poin bahasan</h4><p>Buku 20: HC, CO, NOx, PM dasar, faktor pembakaran, standar Euro 4–7 & Indonesia, TWC, <em>lambda</em>, EGR sekilas, <em>evap</em>, alat ukur; Buku 21: DPF & SCR rinci; Buku 24: <em>downsizing</em>, elektrifikasi, dan strategi armada.</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan regulasi terbaru yang diverifikasi: Permen LHK No. P.20/2017 (Indonesia) dan Regulation (EU) 2024/1257 (Euro 7).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan Buku 20 untuk pemahaman inti pembentukan & kendali emisi gas buang bensin dan diesel dasar.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus pemetaan batas cakupan: sebuah kendaraan diesel Euro 6 memiliki batas $\text{NO}_x = 80\,\text{mg/km}$ dan $\text{PM} = 4{,}5\,\text{mg/km}$. Strategi reduksi di dalam silinder (Bab 4–6) dibahas di Buku 20, sedangkan desain filter DPF dan injeksi urea SCR untuk mencapai batas tersebut dialihkan ke Buku 21; strategi elektrifikasi penuh atau armada EV dibahas di Buku 24. Latihan: tentukan buku rujukan yang tepat untuk (a) mekanisme TWC bensin dan (b) regenerasi aktif DPF diesel.</p>
  <h4>Batas Cakupan</h4><p>Menegaskan batas cakupan rujukan regulasi resmi yang berlaku pada seri Buku 20. Sumber: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (2017); Regulation (EU) 2024/1257 (EUR-Lex, 2024).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mengantar ke Bab 2 (Emisi HC).</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kimia permukaan platinum-rodium tingkat riset di dalam buku pengantar ini.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Pembentukan Hidrokarbon Tak Terbakar (HC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah lima mekanisme utama lolosnya molekul hidrokarbon bahan bakar tanpa terbakar sempurna di ruang bakar mesin torak.</p>

  <details>
  <summary><h3>A. Mekanisme celah sempit (crevice volumes) di puncak piston</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana campuran udara–bahan bakar masuk ke celah <em>top-land</em> ring piston tempat nyala api padam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan volume <em>crevice</em> menjadi penyumbang HC terbesar pada mesin bensin modern.</p>
  <h4>Poin bahasan</h4><p>Celah antara dinding silinder, mahkota piston, dan ring pertama (tebal $< 0{,}5$–$1\,\text{mm}$); saat kompresi/pembakaran campuran tertekan masuk; saat ekspansi tekanan turun & gas keluar tanpa terbakar.</p>
  <h4>Definisi &amp; notasi</h4><p>Menurut pengukuran eksperimental, volume <em>crevice</em> dapat menyumbang sekitar $40$–$60\%$ dari total HC <em>engine-out</em> pada mesin bensin (Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio tinggi <em>top-land</em> dan celah piston -> catat pengaruh pengurangan volume <em>crevice</em> pada desain piston emisi rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika jarak <em>top-land</em> piston diturunkan dari $8\,\text{mm}$ ke $4\,\text{mm}$ (dekat puncak piston), volume celah tempat bahan bakar bersembunyi berkurang sekitar separuh sehingga HC <em>engine-out</em> turun nyata. Latihan: sebutkan risiko termal jika ring kompresi pertama dipasang terlalu dekat ke mahkota piston.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi <em>crevice flow</em> CFD 3D. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan peta polutan Bab 1.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh emisi HC hanya berasal dari campuran bahan bakar yang terlalu kaya.</p>
  </details>

  <details>
  <summary><h3>B. Pemadaman nyala api di dinding dingin (flame quenching)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lapisan tipis gas tepat di permukaan dinding logam yang gagal terbakar akibat kehilangan panas cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan <em>cold start</em> dan rasio permukaan/volume ($A/V$) tinggi menaikkan emisi HC.</p>
  <h4>Poin bahasan</h4><p>Jarak padam nyala (<em>quench distance</em> $\delta_q \approx 0{,}05$–$0{,}2\,\text{mm}$ pada tekanan pembakaran); peran suhu dinding dingin; pengaruh geometri ruang bakar (<em>squish area</em>).</p>
  <h4>Definisi &amp; notasi</h4><p>Makin tinggi rasio $A/V$ ruang bakar atau makin dingin suhu dinding, makin besar fraksi bahan bakar yang terjebak dalam lapisan <em>quench</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi pengaruh temperatur cairan pendingin rendah (Buku 18) terhadap lonjakan HC fase <em>cold start</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 60 detik pertama setelah <em>cold start</em>, suhu dinding silinder masih $< 40\,{}^\circ\text{C}$ sehingga lapisan <em>quench</em> menebal dan sebagian besar hidrokarbon keluar ke knalpot sebelum TWC mencapai suhu aktif! Latihan: jelaskan efek memperbesar rasio langkah/diameter ($S/B$) pada luas permukaan ruang bakar dan emisi HC.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian kimia perambatan nyala laminar detail. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 Bab 11C dengan Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Mengira lapisan <em>quench</em> sepenuhnya lenyap begitu mesin mencapai suhu kerja normal.</p>
  </details>

  <details>
  <summary><h3>C. Penyerapan HC oleh lapisan oli dan deposit karbon ruang bakar</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena bahan bakar larut ke dalam film oli dinding saat tekanan tinggi lalu menguap saat ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin berkerak karbon atau <em>oil burning</em> menghasilkan lonjakan HC.</p>
  <h4>Poin bahasan</h4><p>Proses <em>absorption–desorption</em> hidrokarbon ke lapisan oli dinding (hukum Henry konseptual); deposit karbon berpori di mahkota piston menyerap bensin saat kompresi dan melepasnya setelah nyala mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Deposit karbon setebal $0{,}2$–$0{,}5\,\text{mm}$ dapat menaikkan emisi HC beberapa puluh persen dibanding ruang bakar bersih.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebersihan katup masuk dan ruang bakar (khususnya pada GDI) serta kondisi <em>valve stem seal</em>/ring oli bila HC tinggi meski AFR normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin tua ber-AFR tepat $14{,}7$ masih gagal uji emisi HC karena kerak karbon tebal dan rembesan oli dari <em>valve seal</em> terus melepaskan uap hidrokarbon saat langkah ekspansi. Latihan: sebutkan alasan mesin injeksi port (PFI) lebih bersih di belakang katup masuk dibanding injeksi langsung (GDI).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas formulasi deterjen bahan bakar. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemeliharaan oli Buku 18 Bab 17C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap uji emisi HC tinggi hanya bisa diperbaiki lewat penyetelan injektor tanpa memeriksa deposit dan konsumsi oli.</p>
  </details>

  <details>
  <summary><h3>D. Misfire, pembakaran parsial, dan pengaruh campuran ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lonjakan tajam HC ketika satu siklus gagal menyala atau nyala merambat terlalu lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali <em>misfire</em> langsung dari lonjakan drastis pembacaan HC di <em>gas analyzer</em>.</p>
  <h4>Poin bahasan</h4><p>Campuran terlalu kaya ($\lambda < 0{,}85$): oksigen tidak cukup; campuran terlalu kurus ($\lambda > 1{,}25$): batas mampu nyala terlampaui $\to$ <em>partial burn/misfire</em>; 1 siklus <em>misfire</em> membuang $100\%$ bahan bakar siklus tersebut sebagai HC.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin 4-silinder, jika 1 silinder <em>misfire</em> $100\%$, maka sekitar $25\%$ seluruh bahan bakar mesin keluar utuh ke knalpot (melonjakkan HC hingga ribuan ppm!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat melihat HC tiba-tiba melonjak di atas $500$–$1{.}000\,\text{ppm}$ disertai $\text{O}_2$ tinggi, periksa sistem pengapian (<em>busi/koil</em>) atau kompresi sebelum menyalahkan katalis!</p>
  <h4>Contoh &amp; latihan</h4><p>Satu busi mati menyebabkan pembacaan <em>gas analyzer</em> menampilkan <code>HC = 1.800 ppm</code> dan <code>O2 = 5,5%</code> meskipun tiga silinder lain bekerja normal. Menjalankan mobil demikian dalam waktu lama dapat melelehkan TWC karena HC terbakar hebat di dalam katalis! Latihan: bedakan gejala HC tinggi akibat campuran kaya vs <em>misfire</em> dari pembacaan <code>CO</code> dan <code>O2</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma deteksi <em>misfire</em> sensor CKP ECU (Buku 22). Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar diagnosis alat ukur <em>gas analyzer</em> Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan mesin <em>misfire</em> terus berjalan lalu hanya mengganti <em>catalytic converter</em> yang meleleh tanpa memperbaiki koil/busi.</p>
  </details>

  <details>
  <summary><h3>E. Oksidasi pasca-nyala di saluran buang (post-flame oxidation)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa sebagian HC yang keluar silinder masih terbakar di <em>exhaust port</em> jika suhu dan oksigen mencukupi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan <em>spark retard</em> ringan kadang dipakai saat <em>cold start</em> untuk memangkas HC.</p>
  <h4>Poin bahasan</h4><p>Jika suhu gas buang $> 600$–$650\,{}^\circ\text{C}$ dan terdapat oksigen sisa, reaksi oksidasi HC terus berlangsung di sepanjang <em>exhaust runner</em> menuju katalis.</p>
  <h4>Definisi &amp; notasi</h4><p>Memundurkan <em>spark timing</em> saat <em>cold start</em> menaikkan suhu gas buang (mempercepat oksidasi pasca-nyala dan pemanasan cepat katalis TWC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati keseimbangan antara efisiensi termal (turun sedikit) vs penurunan emisi HC fase pemanasan 30 detik pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada banyak mesin modern, <em>cold-start catalyst heating mode</em> memundurkan pengapian beberapa derajat melewati TMA selama ~30 detik hingga suhu katalis menembus <em>light-off</em> ($300\,{}^\circ\text{C}$). Latihan: sebutkan dampak memundurkan <em>timing</em> terus-menerus setelah mesin panas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas reaksi kimia radikal OH detail. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar ke Bab 3 (Emisi CO).</p>
  <h4>Kesalahan umum</h4><p>Mendinginkan <em>exhaust manifold</em> secara berlebihan saat start dingin sehingga oksidasi pasca-nyala mati.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Pembentukan Karbon Monoksida (CO)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme terbentuknya CO akibat pembakaran tak sempurna serta membuktikan bahwa faktor pengendali utamanya hampir murni rasio udara–bahan bakar (AFR / $\lambda$).</p>

  <details>
  <summary><h3>A. Ketergantungan kuat emisi CO terhadap AFR dan faktor ekuivalensi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan alasan CO melonjak tajam begitu campuran menjadi kaya ($\phi > 1$ / $\lambda < 1$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung mendiagnosis campuran kaya atau kurus dari angka <code>% CO</code> gas buang.</p>
  <h4>Poin bahasan</h4><p>Kekurangan oksigen mencegah konversi lengkap $\text{CO} \to \text{CO}_2$; pada $\lambda > 1{,}05$ (kurus), CO <em>engine-out</em> turun rendah ($< 0{,}2\%$–$0{,}3\%$); pada $\lambda = 0{,}85$ (kaya), CO bisa menembus $4\%$–$6\%$.</p>
  <h4>Definisi &amp; notasi</h4><p>Reaksi langkah akhir pembakaran: $\text{CO} + \text{OH} \rightleftharpoons \text{CO}_2 + \text{H}$. Reaksi ini terhambat ketika konsentrasi oksigen habis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Baca <code>% CO</code> pada gas analyzer: jika $> 1\%$ sesudah mesin panas (dengan katalis bekerja), curigai campuran terlalu kaya atau katalis gagal.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat AFR bensin turun dari $14{,}7$ ke $12{,}5$ ($\phi = 1{,}18$), tidak ada cukup atom oksigen untuk mengoksidasi semua karbon menjadi $\text{CO}_2$, sehingga CO melonjak drastis. Latihan: jelaskan mengapa mesin diesel ($\lambda \approx 1{,}3$–$3{,}0$) umumnya menghasilkan CO sangat rendah dibanding mesin bensin beban penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva kesetimbangan kimia <em>water-gas shift</em> suhu tinggi secara penuh. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung AFR Buku 17 Bab 9A ke emisi.</p>
  <h4>Kesalahan umum</h4><p>Mencari penyebab CO tinggi $5\%$ pada pengapian busi padahal masalah utamanya adalah kelebihan bahan bakar (injektor bocor / filter udara buntu).</p>
  </details>

  <details>
  <summary><h3>B. Pembekuan reaksi kimia (kinetic freezing) saat langkah ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan CO tetap muncul sekitar $0{,}2$–$0{,}5\%$ bahkan pada campuran tepat stoikiometris.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa gas buang tidak berada dalam kesetimbangan kimia sempurna saat katup buang membuka.</p>
  <h4>Poin bahasan</h4><p>Selama ekspansi, suhu gas turun cepat dari $> 2{.}000\,\text{K}$ ke $< 1{.}200\,\text{K}$ -> laju reaksi oksidasi CO melambat drastis -> komposisi CO 'membeku' di atas nilai kesetimbangan teoritisnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Secara kesetimbangan pada suhu kamar, CO seharusnya mendekati nol; keberadaan CO di knalpot berasal dari pembekuan kinetik suhu menengah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan oksidasi lanjutan di katalis (TWC/DOC) untuk menyelesaikan reaksi $\text{CO} + \frac{1}{2}\text{O}_2 \to \text{CO}_2$ pada suhu rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa katalis, bahkan mesin bensin sempurna pada $\lambda = 1{,}00$ masih membuang sekitar $0{,}4\%$–$0{,}8\%$ CO ke udara akibat pembekuan kinetik ekspansi. Latihan: jelaskan mengapa reaksi pembentukan CO paling sensitif terhadap AFR dibanding terhadap <em>spark timing</em>.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian mekanisme kinetika <em>elementary step</em> GRI-Mech. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Memperjelas keterbatasan <em>in-cylinder control</em> Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penyetelan mesin pada $\lambda = 1{,}00$ otomatis menghilangkan kebutuhan katalis oksidasi CO.</p>
  </details>

  <details>
  <summary><h3>C. Dampak distribusi bahan bakar tak merata antar-silinder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa satu silinder kaya dapat menaikkan CO rata-rata mesin meskipun rata-rata $\lambda = 1{,}00$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami keunggulan injeksi multi-point/langsung berumpan balik dibanding karburator tunggal.</p>
  <h4>Poin bahasan</h4><p>Pada mesin berkarburator/TBI, silinder dekat beroleh campuran kaya ($\text{CO}$ melonjak) dan silinder jauh beroleh campuran kurus ($\text{O}_2$ sisa); karena kurva CO nonlinear, rata-rata CO tetap tinggi!</p>
  <h4>Definisi &amp; notasi</h4><p>Non-linearitas: rata-rata dari $\text{CO}(\lambda=0{,}90) \approx 3{,}0\%$ dan $\text{CO}(\lambda=1{,}10) \approx 0{,}2\%$ adalah $1{,}6\%$, jauh lebih tinggi dari $\text{CO}(1{,}00) \approx 0{,}5\%$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan angka CO dan $\text{O}_2$ bersamaan: bila kedua-duanya agak tinggi pada <em>raw exhaust</em>, curigai ketidakseimbangan campuran antar-silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika satu injektor menetes (<em>leaky injector</em>) pada silinder 2, rata-rata sensor lambda dapat memaksa tiga silinder lain diperkurus agar total $\lambda = 1{,}0$, namun silinder 2 tetap memuntahkan CO sangat tinggi. Latihan: hitung rata-rata CO ilustratif bila 2 silinder di $\lambda = 0{,}88$ ($3{,}5\%$) dan 2 silinder di $\lambda = 1{,}12$ ($0{,}15\%$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas balancing aliran <em>intake manifold</em> CFD. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas injeksi bahan bakar terhadap emisi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pembacaan sensor lambda tunggal di pipa kolektor menjamin seluruh silinder bekerja pada AFR sama.</p>
  </details>

  <details>
  <summary><h3>D. Lonjakan CO saat cold start dan akselerasi beban penuh</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dua fase operasi di mana ECU sengaja memperkaya campuran sehingga CO melompat sementara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan uji emisi kendaraan baru memasukkan fase dingin (<em>cold start</em>) dalam siklus WLTP.</p>
  <h4>Poin bahasan</h4><p>Fase 1 (<em>cold enrichment</em>): mengompensasi bensin yang lambat menguap di dinding dingin; Fase 2 (<em>power enrichment</em> WOT): melindungi katalis/turbin dari suhu berlebih & menaikkan torsi (Buku 17 Bab 9D).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada kedua fase <em>open-loop</em> tersebut, $\lambda$ turun ke $0{,}80$–$0{,}90$ sehingga katalis tidak memiliki cukup $\text{O}_2$ untuk mengoksidasi seluruh CO.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau apakah sistem <em>fuel trim</em> kembali ke <em>closed-loop</em> ($\lambda = 1{,}0$) dalam beberapa menit setelah suhu kerja tercapai.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor suhu ECT rusak dan membaca mesin selalu dingin, ECU terus mempertahankan <em>cold enrichment</em> sehingga CO melonjak stabil di $3$–$5\%$ bahkan sesudah mesin berjalan $30$ menit! Latihan: sebutkan dampak kerusakan termostat macet terbuka terhadap emisi CO.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas logika kalibrasi <em>power enrichment</em> ECU (Buku 22). Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung Buku 18 Bab 11C dengan Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Melakukan uji emisi berkala saat mesin belum dipanaskan lalu menyalahkan kualitas bensin.</p>
  </details>

  <details>
  <summary><h3>E. Rasio CO/CO2 sebagai indikator cepat kualitas pembakaran</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan perbandingan CO terhadap $\text{CO}_2$ untuk membedakan pengenceran kebocoran knalpot dari pembakaran sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca laporan uji emisi secara cerdas tanpa tertipu kebocoran pipa knalpot.</p>
  <h4>Poin bahasan</h4><p>Bensin normal stoikiometris (katalis sehat): $\text{CO}_2 \approx 14{,}5$–$15{,}2\%$, $\text{CO} < 0{,}2\%$; jika knalpot bocor, udara luar mengencerkan gas ($\text{CO}_2$ turun ke $10\%$, $\text{O}_2$ naik ke $7\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Uji pengenceran: $\text{CO} + \text{CO}_2$ pada gas buang bensin sehat berkisar $14{,}5$–$15{,}5\%$. Bila jauh di bawah $13\%$, ada kebocoran knalpot!</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu angka $\text{CO}_2$ dan $\text{O}_2$ terlebih dahulu sebelum memercayai angka CO rendah pada uji emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mobil tua lulus 'CO rendah $0{,}2\%$' hanya karena pipa knalpotnya bocor besar sehingga pembacaan $\text{CO}_2$ jatuh ke $7\%$ dan $\text{O}_2$ melonjak ke $11\%$. Setelah knalpot dilas, CO asli terbaca $2{,}8\%$! Latihan: interpretasikan hasil uji <code>CO2 = 14,8%</code>, <code>CO = 0,05%</code>, <code>O2 = 0,3%</code>, <code>HC = 15 ppm</code>.</p>
  <h4>Batas Cakupan</h4><p>Dipakai untuk diagnosis gas buang bensin dasar. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan membuka Bab 4 (Emisi NOx).</p>
  <h4>Kesalahan umum</h4><p>Hanya membaca baris <code>CO</code> dan <code>HC</code> pada kertas uji emisi tanpa mengecek nilai <code>CO2</code> dan <code>O2</code>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Pembentukan Oksida Nitrogen (NOx)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah mekanisme pembentukan NOx termal (<em>Zeldovich</em>) pada suhu tinggi serta pengaruh dominan temperatur puncak, ketersediaan oksigen, dan waktu tinggal.</p>

  <details>
  <summary><h3>A. Mekanisme termal Zeldovich dan tiga syarat pembentukan NO</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana nitrogen udara ($\text{N}_2$) yang biasanya inert bereaksi dengan oksigen pada suhu pembakaran puncak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami tiga tuas utama pengendali NOx: suhu, oksigen, dan waktu.</p>
  <h4>Poin bahasan</h4><p>Tiga reaksi inti mekanisme <em>extended Zeldovich</em>: $\text{O} + \text{N}_2 \rightleftharpoons \text{NO} + \text{N}$, $\text{N} + \text{O}_2 \rightleftharpoons \text{NO} + \text{O}$, dan $\text{N} + \text{OH} \rightleftharpoons \text{NO} + \text{H}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju reaksi pertama memiliki energi aktivasi sangat tinggi ($\approx 318\,\text{kJ/mol}$), sehingga NOx melonjak secara eksponensial ketika suhu gas menembus $> 1{.}800\,\text{K}$ (Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menekan NOx <em>in-cylinder</em>, turunkan salah satu dari tiga syarat: suhu puncak, konsentrasi $\text{O}_2$ di zona panas, atau durasi tinggal suhu puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Mayoritas NOx ($> 90\%$) keluar dari silinder sebagai NO (<em>nitric oxide</em>), lalu sebagian teroksidasi di udara bebas menjadi $\text{NO}_2$ cokelat-kemerahan. Latihan: sebutkan mengapa mesin dengan suhu pembakaran rendah jarang menghasilkan NOx tinggi meski oksigen berlebih.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme <em>prompt NO</em> dan <em>fuel NO</em> sangat kecil pada bensin/diesel modern dibanding <em>thermal NO</em>. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Dasar teori bagi Bab 6 (pengaruh AFR/timing) dan Bab 12 (EGR).</p>
  <h4>Kesalahan umum</h4><p>Menganggap nitrogen dalam udara selamanya bersifat inert pada semua suhu ruang bakar.</p>
  </details>

  <details>
  <summary><h3>B. Lokasi puncak NOx terhadap AFR (sedikit kurus)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan emisi NOx mencapai puncaknya bukan di $\lambda = 1{,}00$ melainkan sedikit kurus ($\lambda \approx 1{,}05$–$1{,}10$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami dilema 'segitiga emisi' antara NOx, CO, dan HC.</p>
  <h4>Poin bahasan</h4><p>Pada campuran kaya ($\lambda < 1$): suhu masih tinggi tetapi oksigen kurang $\to$ NOx turun; pada sedikit kurus ($\lambda \approx 1{,}05$–$1{,}10$): oksigen cukup + suhu masih sangat tinggi $\to$ <strong>puncak NOx</strong>; pada sangat kurus ($\lambda > 1{,}3$): pengenceran udara mendinginkan suhu puncak $\to$ NOx turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik puncak NOx <em>engine-out</em> berada di sekitar $\phi \approx 0{,}90$–$0{,}95$ ($\lambda \approx 1{,}05$–$1{,}11$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari mengoperasikan mesin bensin ber-TWC terus-menerus pada $\lambda = 1{,}08$ karena tepat di puncak NOx sekaligus mematikan fungsi reduksi TWC!</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kalibrasi 'ekonomi kurus' tanpa SCR pada $\lambda = 1{,}08$ memang menurunkan CO dan BSFC beberapa persen, tetapi meledakkan emisi NOx <em>tailpipe</em> puluhan kali lipat di atas standar! Latihan: gambarkan secara verbal tren naik-turun HC, CO, dan NOx saat $\lambda$ disapu dari $0{,}85$ ke $1{,}30$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kurva <em>engine-out</em>. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan TWC mewajibkan jendela sempit $\lambda = 1{,}00$ (Bab 10).</p>
  <h4>Kesalahan umum</h4><p>Mengira membuat campuran sedikit kurus selalu menurunkan seluruh jenis emisi gas buang.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh spark advance dan tekanan boost terhadap NOx</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kenaikan suhu dan tekanan puncak akibat <em>timing</em> maju atau <em>boost</em> tinggi dengan lonjakan NOx.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami trade-off NOx–BSFC (<em>diesel dilemma</em>) ketika menyetel sudut pengapian/injeksi.</p>
  <h4>Poin bahasan</h4><p>Memajukan <em>spark/injection timing</em> menaikkan $p_{\max}$ dan $T_{\max}$ serta memperpanjang waktu tinggal suhu tinggi $\to$ NOx naik tajam; memundurkan <em>timing</em> menurunkan NOx namun menaikkan BSFC dan EGT (Buku 17 Bab 13D).</p>
  <h4>Definisi &amp; notasi</h4><p>Penundaan injeksi/pengapian $4^\circ$–$6^\circ$ dapat memangkas NOx <em>engine-out</em> secara signifikan (sering $20$–$40\%$ bergantung mesin) dengan penalti efisiensi kecil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan apakah <em>intercooler</em> bersih dan berfungsi baik: suhu udara masuk dingin menekan <em>thermal NOx</em> sekaligus meningkatkan daya!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin diesel <em>turbo</em>, jika <em>intercooler</em> tersumbat sehingga suhu udara masuk naik $+40\,{}^\circ\text{C}$, suhu puncak ruang bakar naik lebih tinggi lagi dan emisi NOx melonjak drastis. Latihan: sebutkan dua kerugian bila <em>timing</em> dimundurkan terlalu jauh hanya untuk menekan NOx.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali <em>multi-pulse injection</em> ECU. Rujukan: Ferguson & Kirkpatrick (2015), bab 7.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Buku 17 Bab 13D.</p>
  <h4>Kesalahan umum</h4><p>Mengejar efisiensi bahan bakar optimal dengan memajukan <em>timing</em> penuh tanpa memperhitungkan lonjakan NOx.</p>
  </details>

  <details>
  <summary><h3>D. Peran rasio kompresi dan kelembapan udara pada NOx</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak kenaikan $r_c$ (suhu puncak naik) dan efek pendinginan uap air atmosfer (kelembapan tinggi menurunkan NOx).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan standar uji emisi melakukan koreksi kelembapan udara saat mengukur NOx.</p>
  <h4>Poin bahasan</h4><p>Kenaikan $r_c$ menaikkan $T_{\text{kompresi}}$ sehingga suhu puncak ikut naik; uap air di udara memiliki kapasitas panas molar besar ($c_p$ tinggi) sehingga menyerap panas dan menurunkan NOx.</p>
  <h4>Definisi &amp; notasi</h4><p>Udara lembap menghasilkan NOx lebih rendah daripada udara sangat kering pada suhu dan beban yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pengujian laboratorium resmi, ukur kelembapan relatif ambien dan terapkan faktor koreksi kelembapan NOx standar ($K_H$).</p>
  <h4>Contoh &amp; latihan</h4><p>Di hari sangat lembap, uap air dalam udara masuk bertindak mirip 'EGR alami' ringan yang mengencerkan muatan dan meredam lonjakan suhu puncak ruang bakar. Latihan: jelaskan efek penurunan suhu pendingin mesin (dari $100\,{}^\circ\text{C}$ ke $88\,{}^\circ\text{C}$) terhadap kecenderungan NOx.</p>
  <h4>Batas Cakupan</h4><p>Rumus empiris $K_H$ spesifik mengacu standar uji ISO/UN ECE. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan EGR sebagai pengencer panas pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan kelembapan saat membandingkan hasil uji NOx antar-musim kemarau dan penghujan.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan pengendali NOx in-cylinder</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis efektivitas empat strategi utama penurunan NOx sebelum masuk sistem <em>aftertreatment</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi trade-off tiap metode terhadap daya, BSFC, dan emisi PM.</p>
  <h4>Poin bahasan</h4><p>1) <em>EGR</em> (paling efektif menurunkan suhu puncak tanpa terlalu banyak kehilangan daya beban sebagian); 2) <em>Retard timing</em> (cepat, tapi BSFC & EGT naik); 3) <em>Intercooling</em> (menurunkan NOx sekaligus menaikkan daya); 4) <em>Water injection</em> (aplikasi khusus).</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi reduksi $\text{NO}_x$ ($\eta_{\text{NO}_x} = 1 - \text{NO}_{x,\text{kontrol}}/\text{NO}_{x,\text{dasar}}$); kenaikan konsumsi bahan bakar spesifik ($\Delta\text{BSFC}$); perbandingan empat strategi pengendali <em>in-cylinder</em> (EGR, penundaan <em>timing</em>, <em>intercooling</em>, dan injeksi air). Analisis kurva <em>PM–NOx trade-off</em> dibahas khusus pada Bab 5D.</p>
  <h4>Rumus &amp; prosedur</h4><p>Padukan <em>in-cylinder control</em> (EGR + <em>intercooling</em>) dengan <em>aftertreatment</em> (TWC bensin / SCR diesel di Buku 21).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh perbandingan kuantitatif pengendali $\text{NO}_x$ <em>in-cylinder</em> pada titik beban jelajah: penerapan <em>cooled EGR</em> $15\%$ memangkas $\text{NO}_x$ sekitar $50\%$ dengan kenaikan konsumsi bahan bakar (BSFC) hanya $\sim 2\%$, sedangkan penundaan <em>timing</em> injeksi $4^\circ$ CA menurunkan $\text{NO}_x$ sekitar $25\%$ namun menaikkan BSFC $\sim 5\%$. Latihan: pilih kombinasi dua strategi <em>in-cylinder</em> yang paling hemat BSFC untuk menekan $\text{NO}_x$ awal sebelum masuk <em>aftertreatment</em>.</p>
  <h4>Batas Cakupan</h4><p>Detail SCR/AdBlue dibahas di Buku 21. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka Bab 5 (Partikulat / PM).</p>
  <h4>Kesalahan umum</h4><p>Menganggap menaikkan EGR setinggi mungkin di seluruh beban selalu bebas dari dampak buruk terhadap asap hitam (PM).</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Pembentukan Partikulat (PM dan PN) pada Diesel dan GDI</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme terbentuknya jelaga/partikulat akibat zona lokal sangat kaya bahan bakar serta alasan mesin bensin injeksi langsung (GDI) juga mulai diatur batas partikelnya.</p>

  <details>
  <summary><h3>A. Komposisi partikulat: karbon hitam, SOF, dan abu</h3></summary>
  <p><strong>Catatan:</strong> Membedakan tiga fraksi penyusun massa partikulat gas buang (PM).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa asap hitam bukan sekadar debu karbon melainkan partikel berlapis senyawa hidrokarbon dan sulfat.</p>
  <h4>Poin bahasan</h4><p>Fraksi padat karbon elementer (<em>soot/black carbon</em>); <em>Soluble Organic Fraction</em> (SOF: hidrokarbon tak terbakar & oli pelumas yang mengembun di permukaan jelaga); sulfat & abu anorganik (dari sulfur BBM dan aditif oli).</p>
  <h4>Definisi &amp; notasi</h4><p>Batas regulasi Euro 6 mengukur baik massa <strong>PM</strong> (<code>4,5 mg/km</code>) maupun jumlah partikel <strong>PN</strong> (<code>6×10¹¹ #/km</code>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bahan bakar rendah sulfur ($\le 50\,\text{ppm}$ Euro 4 atau $\le 10\,\text{ppm}$ Euro 6) dan oli rendah abu (<em>low-SAPS</em>) untuk menekan fraksi sulfat dan abu.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti bahan bakar diesel bersulfur tinggi ($2{.}000\,\text{ppm}$) menjadi ultra-rendah sulfur ($10\,\text{ppm}$) memangkas komponen sulfat partikulat sekaligus melindungi katalis oksidasi dari keracunan! Latihan: sebutkan sumber utama abu anorganik tak terbakar yang menyumbat filter partikulat.</p>
  <h4>Batas Cakupan</h4><p>Detail regenerasi dan penangkapan DPF berada di Buku 21. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kualitas oli Buku 18 Bab 9D (API CK-4/SQ) ke emisi PM.</p>
  <h4>Kesalahan umum</h4><p>Menganggap asap putih tipis dan asap hitam pekat memiliki komposisi partikel yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme nukleasi, pertumbuhan, dan oksidasi jelaga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompetisi antara laju pembentukan jelaga di zona kaya bahan bakar terhadap laju oksidasinya saat ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan sebagian besar jelaga sebenarnya terbakar habis sebelum katup buang terbuka.</p>
  <h4>Poin bahasan</h4><p>Tiga tahap: nukleasi (pembentukan prekursor PAH pada zona kaya $\phi > 2$ dan suhu tinggi); koagulasi/aglomerasi; oksidasi ulang saat bercampur oksigen. Emisi akhir $= \text{terbentuk} - \text{teroksidasi}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Asap hitam muncul apabila salah satu kondisi gagal: semprotan bahan bakar buruk (tetesan besar), kekurangan udara lokal (<em>turbo lag</em>), atau waktu oksidasi terlalu pendek (RPM/beban puncak).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tingkatkan tekanan injeksi (<em>common-rail</em>) dan atomisasi <em>nozzle</em> untuk memperkecil zona lokal kaya bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan tekanan injeksi diesel dari $400\,\text{bar}$ ke $2{.}000\,\text{bar}$ memecah tetesan solar menjadi sangat halus sehingga bercampur jauh lebih cepat dengan udara, memangkas pembentukan jelaga secara dramatis. Latihan: jelaskan mengapa asap hitam sering muncul sesaat ketika truk diesel berakselerasi mendadak dari RPM rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia pembentukan cincin PAH rinci. Rujukan: Ferguson & Kirkpatrick (2015), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan hubungan <em>turbo lag</em> (Buku 19) terhadap asap hitam diesel.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin diesel tidak boleh bertekanan injeksi tinggi karena khawatir bahan bakar terlalu cepat habis.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa mesin bensin injeksi langsung (GDI) menghasilkan PN tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kemunculan partikulat halus pada mesin bensin GDI yang sebelumnya tidak signifikan pada mesin port (PFI).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan standar Euro 6/7 mewajibkan <em>Gasoline Particulate Filter</em> (GPF) pada banyak mesin GDI.</p>
  <h4>Poin bahasan</h4><p>Pada PFI, bensin punya waktu panjang menguap di belakang katup panas $\to$ campuran homogen; pada GDI, injeksi langsung ke dalam silinder memberi waktu campur singkat + risiko <em>wall wetting</em> di puncak piston $\to$ terbentuk zona kaya lokal dan partikel ultrafine PN.</p>
  <h4>Definisi &amp; notasi</h4><p>Batas PN Euro 7 (Reg. EU 2024/1257) bahkan diperketat pengukurannya untuk mencakup partikel lebih kecil hingga $> 10\,\text{nm}$ (sebelumnya $> 23\,\text{nm}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah mesin memakai GDI (serta kombinasi <em>dual injection</em> PFI+GDI pada beberapa pabrikan modern untuk memangkas PN).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin GDI mungkin tetap terlihat bersih tanpa asap hitam (PM rendah), tetapi memancarkan jumlah partikel sangat halus (PN) di atas $6\times 10^{11}\,\text{\#/km}$ bila tanpa kalibrasi injeksi halus atau GPF. Latihan: sebutkan dua keuntungan sistem <em>dual injection</em> (PFI + GDI) terhadap deposit katup dan emisi PN.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain GPF berada di luar cakupan pengantar ini. Rujukan: Regulation (EU) 2024/1257; Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pembaruan Euro 7 (Bab 8) dan API SQ GPF protection (Buku 18).</p>
  <h4>Kesalahan umum</h4><p>Mengira regulasi partikulat (PM/PN) hanya berlaku untuk mesin diesel.</p>
  </details>

  <details>
  <summary><h3>D. Trade-off klasik PM–NOx pada mesin diesel</h3></summary>
  <p><strong>Catatan:</strong> Menggambarkan kurva berlawanan arah antara NOx dan PM saat parameter pembakaran diubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan produsen diesel tidak dapat menurunkan PM dan NOx sekaligus hanya lewat kalibrasi <em>timing</em>.</p>
  <h4>Poin bahasan</h4><p>Suhu puncak tinggi ($+\text{timing advance}$, sedikit EGR): jelaga teroksidasi baik (<strong>PM turun</strong>), namun NOx melonjak; suhu puncak rendah (<strong>EGR besar</strong>, <em>retard</em>): <strong>NOx turun</strong>, namun oksidasi jelaga melambat (<strong>PM naik</strong>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi <em>in-cylinder</em> selalu membentur kurva trade-off Pareto antara PM dan NOx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan titik kompromi optimal <em>engine-out</em>, lalu andalkan DPF untuk PM dan SCR untuk NOx (Buku 21).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mesin diesel menaikkan laju EGR untuk memangkas NOx dari $800$ menjadi $300\,\text{ppm}$, emisi PM dapat melonjak dua kali lipat apabila tidak diimbangi tekanan injeksi lebih tinggi atau DPF. Latihan: sebutkan satu teknologi <em>in-cylinder</em> yang membantu menggeser seluruh kurva trade-off PM–NOx ke arah lebih baik (lebih dekat ke titik nol).</p>
  <h4>Batas Cakupan</h4><p>Teknologi DPF/SCR penuh adalah ranah Buku 21. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyintesis Bab 4E dan Bab 5B.</p>
  <h4>Kesalahan umum</h4><p>Menutup katup EGR pada mesin diesel dengan anggapan mesin lebih sehat padahal NOx langsung melompat tajam.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran kepekatan asap dengan opacimeter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep penyerapan cahaya pada alat ukur asap diesel (<em>opacimeter</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca satuan opasitas <code>%</code> dan koefisien serapan cahaya $k\,[\text{m}^{-1}]$.</p>
  <h4>Poin bahasan</h4><p>Hukum Beer-Lambert: berkas cahaya melewati kolom gas buang sepanjang $L$; opasitas $N = (1 - I/I_0)\times 100\%$; uji akselerasi bebas (<em>free acceleration test</em>) di inspeksi jalan.</p>
  <h4>Definisi &amp; notasi</h4><p>$k = -\frac{1}{L}\ln\left(1 - \frac{N}{100}\right)$ ($\text{m}^{-1}$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan mesin dalam suhu kerja normal dan bebas genangan jelaga lama sebelum melakukan uji akselerasi bebas di <em>opacimeter</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika panjang lintasan optik <em>opacimeter</em> $L = 0{,}43\,\text{m}$ dan opasitas terbaca $N = 25\%$, maka $k = -(1/0{,}43)\ln(0{,}75) = 0{,}669\,\text{m}^{-1}$. Latihan: hitung $k$ jika opasitas naik ke $50\%$ (batas lulus kendaraan tua sering sekitar $1{,}5$–$2{,}5\,\text{m}^{-1}$).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas <em>condensation particle counter</em> (CPC) laboratorium penuh. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan alat ukur Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lulus uji <em>opacimeter</em> menjamin mesin diesel memenuhi batas jumlah partikel PN Euro 6.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Ringkasan Faktor Pengendali: AFR, Timing, Suhu, dan Embun</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyatukan empat faktor operasional utama yang secara simultan menggeser HC, CO, NOx, dan PM di dalam ruang bakar.</p>

  <details>
  <summary><h3>A. Matriks respon empat polutan terhadap perubahan AFR</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta arah perubahan HC, CO, NOx, dan PM saat campuran digeser dari kaya ke kurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi konsekuensi perubahan AFR pada seluruh jenis emisi sekaligus.</p>
  <h4>Poin bahasan</h4><p>Kaya ($\lambda < 0{,}95$): CO tinggi, HC tinggi, NOx turun; Stoikiometris ($\lambda = 1{,}00$): jendela wajib TWC; Sedikit kurus ($\lambda \approx 1{,}08$): CO rendah, NOx memuncak; Sangat kurus ($\lambda > 1{,}3$): NOx turun, risiko <em>misfire</em>/HC naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Perhatikan tidak ada satu nilai $\lambda$ <em>engine-out</em> yang secara bersamaan meminimalkan seluruh empat polutan tanpa bantuan katalis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta respon ini saat menganalisis hasil uji <em>gas analyzer</em> atau menyetel sistem bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan AFR dari $14{,}7$ ke $13{,}0$ demi sedikit tenaga tambahan langsung menaikkan CO beberapa kali lipat dan memboroskan bahan bakar. Latihan: tentukan nilai $\lambda$ target paling efektif bila mesin dilengkapi TWC.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada mesin bensin dan diesel dasar. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Bab 2, 3, 4, dan 5.</p>
  <h4>Kesalahan umum</h4><p>Memodifikasi AFR ke zona $15{,}5:1$ pada mobil bensin konvensional dengan harapan lulus uji emisi NOx.</p>
  </details>

  <details>
  <summary><h3>B. Sensitivitas emisi terhadap waktu pengapian / injeksi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pengaruh <em>advance</em> dan <em>retard</em> terhadap NOx, HC, dan CO.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kompromi emisi terhadap efisiensi termal ketika menggeser <em>timing</em>.</p>
  <h4>Poin bahasan</h4><p><em>Advance</em>: $T_{\max}$ naik $\to$ NOx naik, HC bisa sedikit naik (kompresi celah lebih tinggi), CO relatif datar; <em>Retard</em>: $T_{\max}$ turun $\to$ NOx turun, suhu buang naik $\to$ oksidasi HC pasca-nyala membaik, tetapi BSFC memburuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Jendela <em>timing</em> selalu dipilih di persimpangan efisiensi (MBT), batas <em>knock</em> (KLSA), dan target emisi NOx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau EGT, NOx, HC, dan torsi secara serentak saat melakukan <em>timing sweep</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Memundurkan pengapian $5^\circ$ dari MBT saat <em>cold start</em> dapat mempercepat pemanasan katalis <em>light-off</em> $10$–$15$ detik lebih cepat sehingga total HC/CO satu siklus uji turun drastis! Latihan: sebutkan dampak <em>timing</em> terlalu maju terhadap emisi NOx dan <em>knock</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kalibrasi peta ECU. Rujukan: Ferguson & Kirkpatrick (2015), bab 7.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 17 Bab 13 dengan Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Menganggap memajukan <em>timing</em> selalu menurunkan seluruh emisi karena pembakaran dianggap 'lebih sempurna'.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh suhu ruang bakar, suhu oli, dan suhu pendingin</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi pengaruh ganda temperatur dari fase <em>cold start</em> hingga kondisi <em>heat soak</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi tren emisi dari pembacaan suhu pendingin ECT.</p>
  <h4>Poin bahasan</h4><p>Suhu rendah: kondensasi dinding, <em>cold enrichment</em>, <em>quenching</em> tebal $\to$ HC/CO tinggi; suhu terlalu tinggi: risiko <em>knock</em>, <em>thermal NOx</em> naik tajam, penguapan oli naik.</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu kerja stabil $85$–$100\,{}^\circ\text{C}$ menjaga keseimbangan antara oksidasi HC/CO dan pengendalian NOx.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan termostat bekerja normal sebelum menilai keabsahan hasil uji emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin bensin yang diuji emisi saat ECT baru $55\,{}^\circ\text{C}$ bisa mencatat HC $3\times$ lipat lebih tinggi dibandingkan saat diuji di $90\,{}^\circ\text{C}$. Latihan: kaitkan hal ini dengan pencegahan <em>overcooling</em> di Buku 18 Bab 1B.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manajemen termal baterai/EV. Rujukan: Heywood (2018), bab 11–12.</p>
  <h4>Keterkaitan</h4><p>Menyatukan Buku 18 Bab 11C.</p>
  <h4>Kesalahan umum</h4><p>Melaksanakan pengujian kelulusan emisi kendaraan sesaat setelah start dingin di pagi hari.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh kelembapan udara, embun, dan kondisi ambien</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana uap air, titik embun, dan suhu udara masuk memodifikasi konsentrasi polutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan pengujian resmi harus dilakukan dalam ruang bersuhu dan kelembapan terkontrol.</p>
  <h4>Poin bahasan</h4><p>Kelembapan tinggi $\to$ menyerap panas nyala $\to$ NOx turun; udara dingin padat & berembun $\to$ penguapan bahan bakar lebih lambat $\to$ HC <em>cold start</em> dapat naik; ketinggian (udara tipis) $\to$ cenderung memperkaya AFR pada karburator tua.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada sistem injeksi elektronik modern dengan sensor MAP/MAF + <em>lambda</em>, efek ketinggian terhadap AFR dapat dikompensasi otomatis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat suhu ambien, tekanan barometrik, dan kelembapan relatif pada setiap lembar uji emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pagi berkabut sangat dingin ($15\,{}^\circ\text{C}$, RH $95\%$), waktu yang dibutuhkan bahan bakar untuk menguap sempurna lebih panjang sehingga HC fase awal naik meski NOx rendah. Latihan: sebutkan mengapa kendaraan tua berkarburator mengeluarkan asap CO lebih pekat di pegunungan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pengaruh fisik atmosfer terhadap pembakaran dasar. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4D.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan data mentah NOx uji hari hujan lembap dengan uji siang panas kering tanpa koreksi kelembapan.</p>
  </details>

  <details>
  <summary><h3>E. Contoh evaluasi silang empat faktor saat diagnosis emisi tinggi</h3></summary>
  <p><strong>Catatan:</strong> Melatih pemetaan cepat penyebab kegagalan uji emisi berdasarkan kombinasi keempat parameter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mempersempit penyebab masalah dari satu kertas hasil uji.</p>
  <h4>Poin bahasan</h4><p>Skenario A: CO tinggi + HC sedang + $\text{O}_2$ rendah $\to$ kaya; Skenario B: HC sangat tinggi + $\text{O}_2$ tinggi + CO rendah $\to$ <em>misfire</em>; Skenario C: NOx tinggi + CO/HC rendah $\to$ kurus / EGR buntu / <em>overheat</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Membaca empat gas secara bersamaan selalu lebih akurat daripada melihat satu angka tunggal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan pasangan gejala (CO, HC, $\text{O}_2$, $\text{CO}_2$, NOx) -> cocokkan ke matriks faktor -> periksa penyebab mekanis termudah lebih dahulu.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika uji menampilkan <code>CO = 0,1%</code>, <code>HC = 40 ppm</code>, <code>O2 = 1,2%</code>, <code>NOx = 1.600 ppm</code>, maka campuran cenderung agak kurus atau katup EGR tersumbat/mesin terlalu panas (bukan kelebihan bahan bakar!). Latihan: diagnosis hasil uji <code>CO = 4,5%</code>, <code>HC = 380 ppm</code>, <code>O2 = 0,2%</code>, <code>CO2 = 11,8%</code>.</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian pembentukan polutan (Bab 1–6) sebelum masuk ke standar regulasi (Bab 7–8). Rujukan: Heywood (2018), bab 11–12; Ferguson & Kirkpatrick (2015), bab 7.</p>
  <h4>Keterkaitan</h4><p>Dasar interpretasi Bab 13 (<em>gas analyzer</em>).</p>
  <h4>Kesalahan umum</h4><p>Mengganti <em>catalytic converter</em> sebagai langkah pertama sebelum memeriksa kebocoran vakum atau <em>misfire</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Standar Emisi Eropa: Euro 4, Euro 5, dan Euro 6</h2></summary>

<p><strong>Catatan:</strong> Bab ini membandingkan batas emisi laboratorium dan uji jalan raya (<em>RDE</em>) pada standar Euro 4 hingga Euro 6d berdasarkan data resmi Uni Eropa.</p>

  <details>
  <summary><h3>A. Evolusi batas emisi bensin dan diesel Euro 4 ke Euro 6</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan perubahan batas <code>CO</code>, <code>HC</code>, <code>NOx</code>, dan <code>PM</code> pada mobil penumpang kategori M1.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat melacak penurunan tajam batas NOx dan PM diesel dari Euro 4 hingga Euro 6.</p>
  <h4>Poin bahasan</h4><p>Euro 4: bensin NOx <code>80 mg/km</code>, diesel NOx <code>250 mg/km</code>, diesel PM <code>25 mg/km</code>; Euro 5: diesel NOx <code>180 mg/km</code>, PM <code>5 mg/km</code>; Euro 6: bensin CO <code>1.000 mg/km</code>, HC <code>100 mg/km</code>, NOx <code>60 mg/km</code>, diesel CO <code>500 mg/km</code>, NOx <code>80 mg/km</code>, PM <code>4,5 mg/km</code>.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan NOx diesel dari Euro 4 (<code>250</code>) ke Euro 6 (<code>80</code>) mencapai $(250-80)/250 = 68\%$, dan PM dari <code>25</code> ke <code>4,5</code> mencapai $82\%$!</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan angka tabel ini hanya untuk perbandingan standar tipe baru Eropa (M1), bukan batas uji berkala jalanan.</p>
  <h4>Contoh &amp; latihan</h4><p>Melihat penurunan <code>PM</code> dari <code>25</code> menjadi <code>5 mg/km</code> pada Euro 5 langsung menjelaskan mengapa hampir seluruh mobil diesel Euro 5+ wajib menggunakan filter partikulat (DPF). Latihan: hitung persentase penurunan batas NOx bensin dari Euro 4 (<code>80</code>) ke Euro 6 (<code>60</code>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pengujian sertifikasi laboratorium penuh. Rujukan: Regulation (EU) 2024/1257; AECC (2020).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan dampak kesehatan Bab 1C ke angka regulasi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa standar Euro 6 hanya memperketat CO (padahal CO tetap <code>1.000</code> bensin dan <code>500</code> diesel sejak Euro 5!).</p>
  </details>

  <details>
  <summary><h3>B. Siklus uji WLTP dan pergeseran dari NEDC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan siklus <em>Worldwide Harmonised Light Vehicles Test Procedure</em> (WLTP) menggantikan NEDC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan hasil uji emisi dan konsumsi bahan bakar WLTP lebih dekat ke pemakaian nyata.</p>
  <h4>Poin bahasan</h4><p>NEDC (lambat, akselerasi landai, suhu uji ringan); WLTP (durasi lebih panjang, kecepatan puncak lebih tinggi, beban dinamis realistis, opsional perlengkapan diperhitungkan).</p>
  <h4>Definisi &amp; notasi</h4><p>Pengujian Euro 6d-temp/6d dan Euro 7 mewajibkan siklus WLTP yang lebih menantang pada sisi beban transien.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selalu label siklus uji (<code>NEDC</code> vs <code>WLTP</code>) sebelum membandingkan angka konsumsi atau emisi antar-model tahun berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah kendaraan yang terlihat sangat irit di uji NEDC biasanya mencatat angka konsumsi BBM dan $\text{CO}_2$ sekitar $10$–$20\%$ lebih tinggi saat diuji ulang di siklus WLTP yang lebih realistis. Latihan: sebutkan satu alasan utama akselerasi dinamis WLTP lebih menuntut bagi kendali <em>turbo</em> dan katalis.</p>
  <h4>Batas Cakupan</h4><p>Bukan panduan perhitungan siklus jalan raya <em>chassis dyno</em> penuh. Rujukan: AECC (2020); Reg. (EU) 2024/1257.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 7A.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka emisi <code>g/km</code> uji NEDC tahun 2012 langsung terhadap uji WLTP tahun 2024.</p>
  </details>

  <details>
  <summary><h3>C. Uji Real Driving Emissions (RDE) dan faktor konformitas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara pengujian emisi langsung di jalan raya memakai alat PEMS pada Euro 6d-temp dan Euro 6d.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan standar modern membatasi selisih antara laboratorium dan kondisi berkendara nyata.</p>
  <h4>Poin bahasan</h4><p>Euro 6d-temp (September 2019, RDE1): faktor konformitas NOx <code>2,1</code> ($2{,}1 \times 80 = 168\,\text{mg/km}$ diesel); Euro 6d (Januari 2022, RDE2): faktor konformitas <code>1,0 + margin 0,5</code> ($120\,\text{mg/km}$ diesel).</p>
  <h4>Definisi &amp; notasi</h4><p>$\text{Batas RDE} = \text{CF} \times \text{Batas Lab}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek sub-huruf Euro 6 (<code>6b</code>, <code>6c</code>, <code>6d-temp</code>, <code>6d</code>, <code>6e</code>) untuk mengetahui apakah kendaraan sudah lolos pengujian jalan raya RDE.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah mobil diesel Euro 6d mencatat NOx <code>80 mg/km</code> di lab, maka di jalan raya dengan PEMS ia tetap dibatasi maksimum $1{,}5 \times 80 = 120\,\text{mg/km}$ (turun jauh dari batas lama <code>168 mg/km</code> pada 6d-temp). Latihan: hitung batas RDE NOx untuk mobil bensin Euro 6d (batas lab <code>60 mg/km</code>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur instalasi PEMS penuh. Rujukan: Crown Oil Euro 6 Guide; Reg. (EU) 2024/1257.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan Euro 7 pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua mobil berlabel 'Euro 6' dari tahun 2015 otomatis telah lolos uji RDE ketat sebagaimana Euro 6d.</p>
  </details>

  <details>
  <summary><h3>D. Batas jumlah partikel (PN) pada bensin GDI dan diesel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan munculnya aturan batas jumlah partikel <code>6×10¹¹ #/km</code> selain batas massa <code>4,5 mg/km</code>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami peran PN dalam mendorong adopsi DPF pada diesel dan GPF pada GDI.</p>
  <h4>Poin bahasan</h4><p>Euro 6b GDI sementara <code>6×10¹² #/km</code>; Euro 6c/6d diperketat ke <code>6×10¹¹ #/km</code> (ukuran $> 23\,\text{nm}$); peran filter dinding berpori <em>wall-flow</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Penurunan dari $6\times 10^{12}$ ke $6\times 10^{11}$ adalah pemangkasan sebesar $90\%$ (faktor $10\times$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi apakah sistem injeksi mesin bensin adalah PFI atau GDI ketika mengevaluasi risiko emisi PN.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil diesel modern dengan DPF sehat kerap mencatat PN di bawah $10^{10}\,\text{\#/km}$, bahkan lebih rendah dari ambang <code>6×10¹¹ #/km</code>! Latihan: sebutkan alasan batas massa <code>PM = 4,5 mg/km</code> saja tidak cukup menangkap risiko kesehatan partikel ultrafine.</p>
  <h4>Batas Cakupan</h4><p>Rincian regenerasi DPF ada di Buku 21. Rujukan: AECC (2020).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas PN Euro 6 hanya mengukur asap yang terlihat oleh mata telanjang.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan spesifikasi sulfur bahan bakar dengan kesiapan Euro</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan standar emisi tinggi mustahil berjalan baik tanpa bahan bakar ultra-rendah sulfur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami dampak keracunan katalis akibat sulfur tinggi di BBM.</p>
  <h4>Poin bahasan</h4><p>Batas sulfur tipikal: Euro 4 $\le 50\,\text{ppm}$; Euro 5/6 $\le 10\,\text{ppm}$; dampak sulfur membentuk sulfat di PM dan meracuni permukaan katalis TWC/NOx trap/DOC.</p>
  <h4>Definisi &amp; notasi</h4><p>Peralihan dari $500\,\text{ppm}$ ke $10\,\text{ppm}$ menurunkan beban racun sulfur pada katalis sebesar $98\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu selaraskan tingkat teknologi <em>aftertreatment</em> kendaraan dengan ketersediaan sulfur BBM lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mobil diesel Euro 6 ber-DPF dan SCR terus-menerus diisi solar bersulfur tinggi ($> 500\,\text{ppm}$), katalis oksidasi dan sensor NOx cepat teracuni sehingga regenerasi gagal dan biaya perbaikan melonjak. Latihan: cek batas sulfur Euro 4 Indonesia di Bab 8C.</p>
  <h4>Batas Cakupan</h4><p>Detail kilang hidrodesulfurisasi berada di teknik kimia. Rujukan: Permen LHK P.20/2017; Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung menuju regulasi Euro 7 dan Indonesia di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memakai bahan bakar bersulfur tinggi terus-menerus pada kendaraan modern Euro 5/6.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Standar Euro 7 (EU 2024/1257) dan Regulasi Emisi Indonesia</h2></summary>

<p><strong>Catatan:</strong> Bab ini memutakhirkan bahasan standar emisi dengan merujuk teks resmi <strong>Regulation (EU) 2024/1257 (Euro 7)</strong> dan <strong>Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (Euro 4 Indonesia)</strong>.</p>

  <details>
  <summary><h3>A. Pokok perubahan Euro 7 (Regulation EU 2024/1257)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum hal-hal baru Euro 7 dibanding Euro 6 untuk mobil penumpang dan kendaraan berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui fakta regulasi Euro 7 tanpa terjebak rumor usang.</p>
  <h4>Poin bahasan</h4><p>Diterbitkan Mei 2024 sebagai <code>Regulation (EU) 2024/1257</code>; untuk M1/N1 (mobil/van), batas gas buang utama mempertahankan Euro 6 tetapi ukuran PN diturunkan ke partikel <strong>$> 10\,\text{nm}$</strong>; untuk M2/M3/N2/N3 (truk/bus), batas NOx & polutan (termasuk $\text{N}_2\text{O}$) jauh lebih ketat.</p>
  <h4>Definisi &amp; notasi</h4><p>Jadwal penerapan resmi: M1/N1 tipe baru <strong>29 November 2026</strong> (semua baru <strong>29 November 2027</strong>); M2/M3/N2/N3 tipe baru <strong>29 Mei 2028</strong> (semua baru <strong>29 Mei 2029</strong>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pisahkan ketentuan kendaraan ringan (<code>M1/N1</code>) dari kendaraan berat (<code>M2/M3/N2/N3</code>) saat mengutip aturan Euro 7.</p>
  <h4>Contoh &amp; latihan</h4><p>Euro 7 juga mewajibkan <em>On-Board Monitoring</em> (OBM) agar kendaraan memantau emisinya sendiri di sepanjang umur pakai serta memperluas durabilitas hingga <code>200.000 km / 10 tahun</code> (kendaraan berat). Latihan: sebutkan perbedaan utama batas partikel PN Euro 7 dibanding Euro 6.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sertifikasi homologasi hukum Eropa secara penuh. Sumber: Regulation (EU) 2024/1257 (EUR-Lex, 2024).</p>
  <h4>Keterkaitan</h4><p>Melengkapi evolusi Euro 4–6 pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengutip draf lama Euro 7 tahun 2022 seolah-olah seluruh batas gas buang mobil penumpang dipangkas drastis (padahal versi final EU 2024/1257 mempertahankan batas gas buang Euro 6 untuk M1/N1).</p>
  </details>

  <details>
  <summary><h3>B. Emisi non-knalpot dan durabilitas baterai pada Euro 7</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perluasan regulasi modern di luar pipa knalpot kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa kendaraan listrik (BEV) pun mulai diatur emisi debu rem dan abrasi bannya.</p>
  <h4>Poin bahasan</h4><p>Batas partikel debu rem (<em>brake dust</em>) untuk mobil/van; batas abrasi ban (<em>tyre abrasion</em>) bertahap mulai 2028 (mobil penumpang), 2030 (van/truk ringan), 2032 (truk berat); syarat durabilitas baterai BEV/PHEV (kapasitas min <code>80%</code> pada 5 tahun/100.000 km dan <code>72%</code> pada 8 tahun/160.000 km).</p>
  <h4>Definisi &amp; notasi</h4><p>Transisi dari 'emisi knalpot' menjadi 'emisi kendaraan total sepanjang siklus pakai'.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa pengereman regeneratif pada mobil hibrida/EV membantu menekan emisi debu rem secara signifikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh spesifikasi Euro 7 (<em>Regulation (EU) 2024/1257</em>): kendaraan listrik murni (BEV) kategori M1 wajib mempertahankan kapasitas baterai minimum $80\%$ dari kapasitas awal setelah $5\,\text{tahun}$ atau $100.000\,\text{km}$, dan $72\%$ setelah $8\,\text{tahun}$ atau $160.000\,\text{km}$; sedangkan perhitungan jumlah partikel knalpot diperketat hingga ukuran $PN > 10\,\text{nm}$. Latihan: hitung sisa kapasitas minimum baterai $60\,\text{kWh}$ pada umur $8\,\text{tahun}$ sesuai ambang durabilitas Euro 7 ($43{,}2\,\text{kWh}$).</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh strategi armada EV dibahas di Buku 24. Sumber: Regulation (EU) 2024/1257 (EUR-Lex, 2024).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 20 dengan konteks Buku 24.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kendaraan tanpa knalpot sama sekali tidak menghasilkan emisi partikulat udara.</p>
  </details>

  <details>
  <summary><h3>C. Regulasi emisi Euro 4 Indonesia (Permen LHK P.20/2017)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum kewajiban baku mutu emisi tipe baru di Indonesia beserta syarat bahan bakar rujukannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui dasar hukum nasional Indonesia untuk kendaraan kategori M, N, dan O tipe baru.</p>
  <h4>Poin bahasan</h4><p>Ditetapkan melalui <strong>Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017</strong> (melaksanakan PP 41/1999); menggantikan baku mutu Euro 2 lama (Permen LH 4/2009); masa peralihan kendaraan sedang diproduksi (bensin 18 bulan, diesel 4 tahun sejak berlaku).</p>
  <h4>Definisi &amp; notasi</h4><p>Spesifikasi BBM rujukan Pasal 3 ayat (2): <strong>Bensin</strong> <code>RON ≥ 91</code>, bebas timbal, sulfur <code>≤ 50 ppm</code>; <strong>Diesel</strong> <code>CN ≥ 51</code>, sulfur <code>≤ 50 ppm</code>, viskositas <code>2,0–4,5 mm²/s</code>; <strong>LPG</strong> <code>RON ≥ 95</code>, sulfur <code>≤ 50 ppm</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cocokkan teknologi kendaraan dan jenis bahan bakar harian terhadap syarat minimum sulfur <code>≤ 50 ppm</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penerapan Euro 4 di Indonesia menuntut keselarasan antara kesiapan mesin pabrikan dengan distribusi bensin/solar rendah sulfur (<code>≤ 50 ppm</code>) di seluruh daerah. Latihan: sebutkan batas minimal angka setana (<em>Cetane Number</em>) dan batas sulfur diesel menurut Permen LHK P.20/2017.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada kendaraan tipe baru (kategori M, N, O); uji emisi berkala daerah dapat berbeda. Rujukan: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung kebutuhan bahan bakar bersulfur rendah ($\le 50\,\text{ppm}$) dengan pembahasan Bab 7E.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan solar bersulfur sangat tinggi secara rutin pada mesin diesel Euro 4 ber-EGR dan katalis.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan uji tipe baru (homologasi) vs uji emisi berkala</h3></summary>
  <p><strong>Catatan:</strong> Membedakan uji laboratorium <code>mg/km</code> untuk persetujuan model baru dari uji cepat bengkel (<code>% CO</code>, <code>ppm HC</code>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca tidak keliru membandingkan ambang batas kelulusan uji kir/bengkel terhadap batas Euro 4/6.</p>
  <h4>Poin bahasan</h4><p>Uji tipe baru: siklus mengemudi standar (NEDC/WLTP) di <em>chassis dyno</em> bersuhu terkontrol dengan <em>dilution tunnel</em> CVS (<code>mg/km</code>); uji berkala bengkel: pengukuran <em>raw gas</em> saat <em>idle</em> / putaran sedang (<code>% CO</code>, <code>ppm HC</code>, atau opasitas <code>%</code> / <code>m⁻¹</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Dua jenis uji ini memakai instrumen dan satuan yang berbeda; hasil <code>% CO</code> idle rendah tidak otomatis membuktikan mobil lulus <code>NOx mg/km</code> siklus WLTP.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan uji bengkel untuk mendiagnosis kesehatan pembakaran/katalis dan uji tipe baru untuk sertifikasi desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Kendaraan bensin sehat ber-TWC umumnya mencatat <code>CO < 0,1%</code> dan <code>HC < 50 ppm</code> saat uji <em>idle</em> panas di bengkel, jauh lebih ketat daripada mobil tua berkarburator yang masih diberi ambang batas lebih longgar. Latihan: jelaskan alasan uji emisi <em>idle</em> tidak dapat mengukur emisi NOx puncak.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas tarif atau regulasi perizinan uji emisi daerah. Sumber: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (2017).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan alat ukur bengkel di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira lulus uji emisi <em>idle</em> di bengkel berarti mobil otomatis tersertifikasi Euro 6.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan perbandingan lintas standar: Indonesia Euro 4 vs Euro 6 vs Euro 7</h3></summary>
  <p><strong>Catatan:</strong> Menyatukan tabel ringkas posisi regulasi Indonesia dan Eropa dalam satu pandangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan perangkat <em>aftertreatment</em> untuk tiap tingkat standar.</p>
  <h4>Poin bahasan</h4><p>Indonesia Euro 4 (P.20/2017): TWC bensin, EGR/DOC diesel (beberapa DPF); Euro 6d: TWC/GPF + RDE bensin, EGR + DOC + DPF + SCR diesel; Euro 7 (EU 2024/1257): PN $> 10\,\text{nm}$, OBM, durabilitas baterai, dan emisi rem/ban.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap lompatan standar emisi selalu mengaitkan bahan bakar bersih + kontrol <em>in-cylinder</em> + <em>aftertreatment</em> + pemantauan elektronik (OBD/OBM).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perbandingan ini untuk menilai mengapa fitur knalpot mobil spesifikasi Eropa berbeda dari versi pasar berkembang.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mesin diesel kembar yang dipasarkan di Indonesia mungkin cukup memakai EGR + DOC untuk Euro 4, sementara versi Eropa wajib membawa DPF + SCR + tangki AdBlue demi Euro 6d/7. Latihan: sebutkan dua komponen baru pada mobil penumpang Eropa yang tidak wajib pada regulasi Euro 4 dasar.</p>
  <h4>Batas Cakupan</h4><p>Menutup bagian standar regulasi (Bab 7–8) menuju teknologi <em>aftertreatment</em> TWC (Bab 9–11). Rujukan: Reg. (EU) 2024/1257 (EUR-Lex); Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung ke Buku 21 (DPF/SCR).</p>
  <h4>Kesalahan umum</h4><p>Menganggap penghapusan DPF/katalis (<em>delete</em>) legal dan aman bagi standar emisi modern.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Three-Way Catalyst (TWC): Prinsip Kerja dan Jendela Lambda</h2></summary>

<p><strong>Catatan:</strong> Bab ini membedah arsitektur fisik <em>three-way catalyst</em> (TWC), tiga reaksi utama konversi CO/HC/NOx, suhu <em>light-off</em>, serta ketergantungannya pada jendela sempit $\lambda = 1{,}00$.</p>

  <details>
  <summary><h3>A. Struktur fisik TWC: substrat monolit, washcoat, dan logam mulia</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan susunan internal katalis tanpa masuk ke kimia permukaan kuantum mendalam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan TWC rapuh terhadap benturan mekanis dan panas ekstrem.</p>
  <h4>Poin bahasan</h4><p>Substrat sarang lebah keramik (<em>cordierite</em>) atau logam tipis (400–600 sel/inci²); lapisan <em>washcoat</em> alumina berluas permukaan raksasa; logam mulia (<em>PGM</em>): <strong>Platinum (Pt)</strong> & <strong>Paladium (Pd)</strong> untuk oksidasi, <strong>Rodium (Rh)</strong> untuk reduksi NOx.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas permukaan aktif internal <em>washcoat</em> satu katalis mobil bisa setara beberapa lapangan sepak bola berkat struktur mikropori!</p>
  <h4>Rumus &amp; prosedur</h4><p>Lindungi rumah katalis dari benturan bawah kolong dan hentikan <em>misfire</em> segera agar substrat keramik tidak meleleh/pecah.</p>
  <h4>Contoh &amp; latihan</h4><p>Substrat keramik berkerapatan 400 CPSI (<em>cells per square inch</em>) memberi area kontak sangat besar namun menjaga penurunan tekanan knalpot tetap kecil. Latihan: sebutkan logam mulia utama yang bertanggung jawab mereduksi NOx pada TWC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia katalisis permukaan/DFT mendalam. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan reaksi konversi utama pada Subbab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap katalis hanyalah tabung saringan logam biasa seperti peredam suara (<em>muffler</em>).</p>
  </details>

  <details>
  <summary><h3>B. Tiga reaksi konversi utama TWC (reduksi NOx, oksidasi CO dan HC)</h3></summary>
  <p><strong>Catatan:</strong> Menuliskan persamaan kimia ringkas ketiga fungsi katalis tiga arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan seluruh tiga polutan dapat ditekan serentak di satu tabung pada $\lambda = 1{,}00$.</p>
  <h4>Poin bahasan</h4><p>Reduksi: $2\,\text{NO} + 2\,\text{CO} \to \text{N}_2 + 2\,\text{CO}_2$; Oksidasi CO: $2\,\text{CO} + \text{O}_2 \to 2\,\text{CO}_2$; Oksidasi HC: $\text{C}_x\text{H}_y + (x + y/4)\text{O}_2 \to x\,\text{CO}_2 + (y/2)\,\text{H}_2\text{O}$.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan oksigen di $\lambda = 1{,}00$ membuat CO/HC sisa bertindak sebagai reduktor bagi NOx sekaligus oksigen sisa mengoksidasi kelebihan CO/HC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga campuran tepat di sekitar stoikiometris (Bab 10) agar ketiga reaksi bekerja bersamaan pada efisiensi $> 95\%$.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada katalis sehat dengan suhu $> 400\,{}^\circ\text{C}$ dan $\lambda = 1{,}00$, efisiensi konversi CO, HC, dan NOx masing-masing dapat menembus $95$–$99\%$. Latihan: jelaskan apa yang terjadi pada reaksi reduksi NOx jika kadar $\text{O}_2$ gas buang naik menjadi $4\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas mekanisme antara $\text{NH}_3$/$\text{N}_2\text{O}$ sekunder rinci. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 1D.</p>
  <h4>Kesalahan umum</h4><p>Mengira TWC membutuhkan tambahan cairan urea (AdBlue) seperti SCR diesel.</p>
  </details>

  <details>
  <summary><h3>C. Jendela stoikiometris sempit (lambda window)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan betapa sempitnya rentang $\lambda$ di mana efisiensi konversi ketiga gas tetap tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan sensor lambda <em>closed-loop</em> mutlak dibutuhkan bersama TWC.</p>
  <h4>Poin bahasan</h4><p>Di sisi kaya ($\lambda < 0{,}99$): NOx terkonversi baik tetapi CO & HC gagal teroksidasi; di sisi kurus ($\lambda > 1{,}01$): CO & HC bersih tetapi konversi NOx jatuh bebas!</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar jendela optimal TWC hanya sekitar $\lambda = 0{,}995$ hingga $1{,}005$ (lebar $\pm 0{,}5\%$ sekitar AFR $14{,}7$!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tidak ada kebocoran vakum, injektor macet, atau sensor oksigen lambat yang menggeser $\lambda$ keluar jendela.</p>
  <h4>Contoh &amp; latihan</h4><p>Geseran kecil saja dari $\lambda = 1{,}00$ ke $\lambda = 1{,}02$ (AFR $15{,}0$) sudah mampu menjatuhkan efisiensi konversi NOx TWC secara drastis! Itulah alasan ECU mengosilasikan campuran cepat di sekitar $\lambda = 1{,}00$. Latihan: hitung rentang AFR bensin ($\text{AFR}_s = 14{,}7$) yang setara $\lambda \in [0{,}995, 1{,}005]$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kontrol bahan bakar <em>closed-loop</em> ECU rinci (Buku 22). Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Dasar langsung bagi Bab 10 (<em>lambda control</em>).</p>
  <h4>Kesalahan umum</h4><p>Menyetel mobil bensin injeksi ber-TWC menjadi agak kurus ($\text{AFR} = 15{,}5$) demi menghemat bensin.</p>
  </details>

  <details>
  <summary><h3>D. Suhu light-off dan posisi close-coupled catalyst</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan suhu ambang aktif katalis ($250$–$350\,{}^\circ\text{C}$) dan alasan TWC modern dipasang menempel dekat <em>exhaust manifold</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami penyebab mayoritas emisi satu siklus uji terjadi di 1–2 menit pertama <em>cold start</em>.</p>
  <h4>Poin bahasan</h4><p>Di bawah <em>light-off</em> ($< 250\,{}^\circ\text{C}$), efisiensi konversi mendekati $0\%$; pada $T \approx 300\,{}^\circ\text{C}$ efisiensi melonjak ke $50\%$; di atas $400\,{}^\circ\text{C}$ mencapai $> 95\%$; posisi <em>close-coupled</em> memangkas jarak tempuh panas.</p>
  <h4>Definisi &amp; notasi</h4><p>Definisi resmi <em>light-off temperature</em> ($T_{50}$): suhu di mana efisiensi konversi katalis mencapai tepat <strong>$50\%$</strong>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan waktu pemanasan katalis saat <em>cold start</em>; jangan membuang energi panas dengan memanjangkan pipa sebelum katalis pertama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemasangan <em>close-coupled TWC</em> tepat di belakang <em>exhaust manifold</em> (atau terintegrasi di kepala silinder) memangkas waktu <em>light-off</em> dari $> 90$ detik menjadi hanya $15$–$30$ detik! Latihan: sebutkan kerugian panas jika TWC terlalu dekat dengan katup buang saat beban penuh (<em>over-temperature</em>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas katalis ber-pemanas elektrik (<em>E-cat</em>) penuh. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2E (<em>spark retard cold start</em>).</p>
  <h4>Kesalahan umum</h4><p>Melepas <em>close-coupled catalyst</em> lalu hanya menyisakan katalis kecil jauh di kolong belakang mobil.</p>
  </details>

  <details>
  <summary><h3>E. Degradasi dan kegagalan TWC: sintering termal, racun, dan penyumbatan</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan tiga penyebab utama menurunnya efisiensi TWC selama umur pakai kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mencegah kerusakan prematur katalis dari akar masalahnya.</p>
  <h4>Poin bahasan</h4><p><em>Thermal sintering</em> (suhu $> 950$–$1{.}000\,{}^\circ\text{C}$ menggumpalkan logam mulia); <em>poisoning</em> (timbal, fosfor oli berlebih, sulfur, <em>coolant</em> silikon); <em>clogging/melting</em> akibat <em>misfire</em> parah.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerusakan <em>misfire</em> dapat memanaskan inti keramik melebihi $1{.}200\,{}^\circ\text{C}$ hingga meleleh dan menyumbat knalpot (hilang tenaga total!).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek selalu penyebab kerusakan sebelum memasang TWC baru: pastikan bebas <em>misfire</em>, bebas konsumsi oli berlebih, dan bebas bocor <em>coolant</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan bensin bertimbal pada mobil ber-TWC hanya beberapa tangki saja dapat melapisi logam mulia secara permanen sehingga katalis mati total. Latihan: sebutkan gejala tenaga mesin saat substrat keramik TWC pecah dan menyumbat saluran knalpot.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada pencegahan operasional. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan monitoring katalis Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengganti TWC rusak tanpa memperbaiki koil pengapian yang menyebabkan <em>misfire</em>.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kontrol Lambda dan Sensor Oksigen (Narrowband & Wideband)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan cara sensor oksigen hulu dan hilir bekerja menjaga AFR tepat di jendela sempit $\lambda = 1{,}00$ serta memantau kemampuan penyimpanan oksigen katalis.</p>

  <details>
  <summary><h3>A. Sensor oksigen narrowband (switching zirconia) di hulu katalis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kurva tegangan tajam di sekitar $\lambda = 1{,}00$ yang menjadi umpan balik dasar <em>closed-loop</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca sinyal tegangan $0{,}1$–$0{,}9\,\text{V}$ sebagai sinyal kurus vs kaya.</p>
  <h4>Poin bahasan</h4><p>Prinsip sel elektrokimia <em>zirconia</em> ($\text{ZrO}_2$) membandingkan $\text{O}_2$ gas buang vs udara luar; tegangan rendah ($\sim 0{,}1$–$0{,}2\,\text{V}$) = kurus; tinggi ($\sim 0{,}8$–$0{,}9\,\text{V}$) = kaya; peralihan tajam tepat di $\lambda = 1{,}00$ ($\sim 0{,}45\,\text{V}$).</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal sehat <em>narrowband</em> hulu (<em>upstream</em>) berosilasi cepat naik-turun sekitar $1$–$2\,\text{Hz}$ saat mesin panas <em>idle</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa tegangan dan frekuensi <em>switching</em> sensor hulu lewat <em>scan tool</em> -> sensor 'malas' (frekuensi turun) menaikkan emisi CO/NOx.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena sensor <em>narrowband</em> hanya akurat tepat di dekat $\lambda = 1{,}00$, ia tidak mampu membaca angka presisi saat campuran sangat kaya ($\lambda = 0{,}80$) atau sangat kurus ($\lambda = 1{,}30$). Latihan: sebutkan arti sinyal sensor hulu yang terus tertahan datar di $0{,}1\,\text{V}$.</p>
  <h4>Batas Cakupan</h4><p>Rangkaian pemanas (<em>heater</em>) internal memastikan sensor cepat bekerja saat <em>cold start</em>. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti jendela lambda Bab 9C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan datar konstan $0{,}45\,\text{V}$ pada sensor <em>narrowband</em> hulu menandakan campuran sempurna (justru tanda <em>open-loop</em> atau sensor mati!).</p>
  </details>

  <details>
  <summary><h3>B. Sensor oksigen wideband (AFR sensor / LSU)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan sensor <em>wideband</em> yang mampu mengukur nilai $\lambda$ kontinu dari sangat kaya hingga udara bebas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan mesin modern (khususnya GDI dan diesel) beralih ke sensor <em>wideband</em> di hulu katalis.</p>
  <h4>Poin bahasan</h4><p>Kombinasi sel Nernst dan <em>pumping cell</em>; keluaran arus linear (bukan <em>switch</em> biner); rentang ukur luas (mis. $\lambda = 0{,}65$–$3{,}0+$); memungkinkan kontrol AFR presisi saat pemanasan dan beban penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor <em>wideband</em> sangat berguna bagi pemetaan beban penuh (<em>power enrichment</em>) maupun kalibrasi diesel campuran kurus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pantau nilai $\lambda$ aktual terhadap <em>target lambda</em> ECU di <em>scan tool</em> untuk menilai kesehatan sistem bahan bakar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada akselerasi beban penuh mesin turbo, ECU menargetkan $\lambda = 0{,}82$ (AFR $\approx 12{,}1$) dan sensor <em>wideband</em> dapat memverifikasi secara eksak apakah injektor sanggup mencapainya! Latihan: sebutkan satu keunggulan utama sensor <em>wideband</em> dibanding <em>narrowband</em> saat fase pemanasan <em>cold start</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rangkaian IC pengolah <em>wideband</em> ECU (Buku 22). Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menguji tegangan sensor <em>wideband</em> memakai multimeter biasa seolah-olah ia adalah sensor <em>narrowband</em> 0,1–0,9 V.</p>
  </details>

  <details>
  <summary><h3>C. Kapasitas penyimpanan oksigen (OSC) dan osilasi mikro lambda</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara lapisan ceria ($\text{CeO}_2$) pada TWC menyimpan oksigen saat fase kurus dan melepasnya saat kaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan osilasi kecil ECU di sekitar $\lambda = 1{,}00$ justru menjaga konversi katalis tinggi.</p>
  <h4>Poin bahasan</h4><p>Pada saat $\lambda$ sedikit kurus, $\text{CeO}_2$ menyerap kelebihan $\text{O}_2$ agar NOx tetap tereduksi; saat sedikit kaya, oksigen dilepas kembali untuk mengoksidasi CO & HC.</p>
  <h4>Definisi &amp; notasi</h4><p>Reaksi penyimpanan: $\text{Ce}_2\text{O}_3 + \frac{1}{2}\text{O}_2 \rightleftharpoons 2\,\text{CeO}_2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan sifat OSC sebagai dasar utama pemeriksaan kesehatan katalis (Bab 11).</p>
  <h4>Contoh &amp; latihan</h4><p>Seiring penuaan termal katalis, kapasitas penyimpanan oksigen (OSC) menyusut sehingga penyangga terhadap ayunan kaya-kurus ikut menghilang dan emisi menembus knalpot. Latihan: sebutkan dampak osilasi AFR terlalu lambat dan terlalu lebar bagi penyangga OSC katalis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia doping zirkonia-ceria tingkat laboratorium. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan langsung logika monitoring katalis Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menganggap TWC bekerja sama baiknya dengan oksigen tetap $2\%$ tanpa bantuan penyimpanan $\text{CeO}_2$.</p>
  </details>

  <details>
  <summary><h3>D. Peran sensor lambda hilir (downstream O2 sensor)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan bentuk sinyal sensor sesudah katalis dibanding sebelum katalis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung membedakan katalis sehat vs katalis mati dari grafik dua sensor oksigen.</p>
  <h4>Poin bahasan</h4><p>Sensor hilir (<em>post-cat</em>): pada katalis sehat, oksigen telah diserap/dipakai oleh TWC sehingga sinyal datar stabil (tipikal $0{,}6$–$0{,}7\,\text{V}$ tanpa ayunan besar); pada katalis rusak/kosong, sinyal hilir meniru persis ayunan cepat sensor hulu!</p>
  <h4>Definisi &amp; notasi</h4><p>Jika rasio amplitudo atau frekuensi <em>switching</em> hilir/hulu mendekati $1{,}0$, kapasitas OSC katalis telah habis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tumpuk grafik tegangan <em>upstream</em> dan <em>downstream</em> pada <em>scan tool</em> saat mesin panas stabil pada $2{.}000\,\text{rpm}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika sensor hulu berayun cepat $0{,}1$–$0{,}9\,\text{V}$ namun sensor hilir tetap tenang di sekitar $0{,}65\,\text{V}$, TWC bekerja sempurna. Bila keduanya sama-sama berayun cepat sinkron, kode <code>P0420</code> akan muncul! Latihan: sebutkan satu penyebab selain katalis mati yang dapat membuat sinyal hilir ikut berayun (petunjuk: kebocoran pipa knalpot di antara kedua sensor).</p>
  <h4>Batas Cakupan</h4><p>Menjadi dasar langsung bagi Bab 11 (Catalyst Monitoring). Rujukan: Heywood (2018), bab 11; Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju OBD <em>catalyst monitoring</em> Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menukar atau menyambung paralel kabel sensor hilir ke sensor hulu.</p>
  </details>

  <details>
  <summary><h3>E. Short-Term dan Long-Term Fuel Trim (STFT/LTFT) dalam diagnosis</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan koreksi bahan bakar ECU untuk mendeteksi kebocoran vakum atau injektor kotor sebelum merusak emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca tanda positif/negatif persentase <em>fuel trim</em> secara tepat.</p>
  <h4>Poin bahasan</h4><p>STFT: koreksi cepat instan dari sensor O2; LTFT: pembelajaran jangka panjang; nilai normal total $\pm 5\%$ hingga $\pm 10\%$; nilai positif besar ($> +15\%$): ECU menambah BBM (kebocoran vakum / MAF kotor / tekanan BBM lemah); negatif besar ($< -15\%$): ECU mengurangi BBM (injektor bocor / tekanan BBM terlalu tinggi).</p>
  <h4>Definisi &amp; notasi</h4><p>Total <em>Fuel Trim</em> $= \text{STFT} + \text{LTFT}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa <em>fuel trim</em> pada <em>idle</em> dan pada $2{.}500\,\text{rpm}$: bila positif tinggi hanya di <em>idle</em> lalu normal di RPM tinggi, tersangka utama adalah kebocoran vakum!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada <em>idle</em> terbaca <code>LTFT = +18%</code> dan turun menjadi <code>+3%</code> pada $2{.}500\,\text{rpm}$, maka udara tak terukur (<em>unmetered air</em>) masuk lewat selang vakum retak di <em>intake manifold</em>. Latihan: diagnosis bila <code>LTFT = -16%</code> secara konstan baik di <em>idle</em> maupun $2{.}500\,\text{rpm}$.</p>
  <h4>Batas Cakupan</h4><p>Rincian algoritma adaptasi ECU ada di Buku 22. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis diagnostik Bab 11 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan <em>fuel trim</em> $+22\%$ selama lampu <em>check engine</em> belum menyala.</p>
  </details>

  <details>
  <summary><h3>F. Batas keandalan kontrol lambda saat transien ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keterbatasan fisik waktu tunda aliran gas buang (<em>transport delay</em>) dari silinder ke sensor O2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan lonjakan emisi sesaat tetap terjadi saat injak/lepas pedal gas mendadak.</p>
  <h4>Poin bahasan</h4><p>Waktu tempuh gas dari katup buang ke sensor hulu ($50$–$200\,\text{ms}$); kompensasi <em>wall-wetting</em> transien; alasan kalibrasi akselerasi sangat menentukan keberhasilan uji WLTP/RDE.</p>
  <h4>Definisi &amp; notasi</h4><p>Saat akselerasi cepat, bahan bakar cair sempat menempel di dinding <em>port</em>, membuat campuran kurus sesaat sebelum umpan balik O2 sempat mengoreksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga kebersihan sensor MAF/MAP dan injektor agar koreksi <em>open-loop</em> transien awal tetap akurat.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan sensor <em>wideband</em> yang cepat dan letak <em>close-coupled</em> membantu memperpendek waktu tunda <em>transport delay</em> sehingga lonjakan HC/NOx transien dapat ditekan. Latihan: sebutkan dampak memindahkan sensor hulu jauh ke bawah pipa knalpot terhadap respons <em>closed-loop</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas permodelan <em>tau-X</em> dinamika film bahan bakar. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 menuju monitoring katalis (Bab 11).</p>
  <h4>Kesalahan umum</h4><p>Memasang perpanjangan pipa <em>header</em> panjang tanpa menggeser lokasi sensor oksigen hulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Pemantauan Katalis (Catalyst Monitoring) dan Diagnostik OBD-II</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas cara sistem diagnostik terintegrasi (<em>OBD-II</em>) mendeteksi penurunan efisiensi TWC (<code>P0420</code>/<code>P0430</code>) beserta kesalahan diagnosis yang sering terjadi di lapangan.</p>

  <details>
  <summary><h3>A. Prinsip uji kapasitas penyimpanan oksigen (OSC) otomatis oleh ECU</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara ECU menilai kesehatan katalis saat berkendara stabil dengan memantau jeda respon sensor hilir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami dasar munculnya kode kesalahan <code>P0420</code> (<em>Catalyst System Efficiency Below Threshold</em>).</p>
  <h4>Poin bahasan</h4><p>Saat pengujian aktif, ECU menyuntikkan gangguan kecil kaya/kurus pada sensor hulu dan mengukur waktu keterlambatan respon sensor hilir; katalis sehat memberi jeda panjang, katalis tua memberi jeda pendek.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar OBD umumnya menyalakan lampu MIL apabila emisi diprediksi melampaui ambang batas kelulusan (mis. $1{,}5$–$2\times$ batas standar sertifikasi).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji jalan pada beban stabil sesuai <em>drive cycle</em> untuk memverifikasi status <em>readiness monitor</em> katalis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh sinyal sensor oksigen hulu-hilir untuk uji efisiensi TWC: pada katalis sehat, sinyal sensor hulu berosilasi cepat antara $0{,}1$–$0{,}9\,\text{V}$ sedangkan sensor hilir bertahan tenang di sekitar $0{,}6$–$0{,}7\,\text{V}$ dengan rasio switching hilir/hulu $< 0{,}2$ dan jeda respon transien $> 1{,}5\,\text{detik}$. Pada katalis yang sudah menurun kapasitas oksigennya, rasio switching melonjak mendekati $0{,}8$–$1{,}0$ dan jeda respon menyusut $< 0{,}3\,\text{detik}$, memicu kode P0420. Latihan: identifikasi kondisi katalis bila rasio switching terukur $0{,}85$.</p>
  <h4>Batas Cakupan</h4><p>Rincian protokol komunikasi CAN/OBD berada di Buku 22. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan prinsip OSC Bab 10C dan sensor hilir Bab 10D.</p>
  <h4>Kesalahan umum</h4><p>Menghapus kode <code>P0420</code> dengan <em>scanner</em> lalu langsung menganggap masalah katalis telah selesai.</p>
  </details>

  <details>
  <summary><h3>B. False positive P0420 akibat kebocoran knalpot atau sensor lambat</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan gangguan eksternal yang sering memicu kode <code>P0420</code> padahal katalis sebenarnya masih sehat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghemat biaya dengan memeriksa kebocoran dan sensor sebelum mengganti katalis.</p>
  <h4>Poin bahasan</h4><p>Tiga pemicu palsu: (1) kebocoran <em>gasket</em> knalpot di antara sensor hulu dan hilir (menarik udara luar saat pulsa negatif!); (2) sensor O2 hilir/hulu lambat atau tercemar; (3) <em>misfire</em> atau <em>fuel trim</em> ekstrem.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu selesaikan seluruh kode <em>misfire</em> (<code>P030x</code>), sensor O2, dan <em>fuel trim</em> (<code>P0171</code>/<code>P0172</code>) terlebih dahulu sebelum menyimpulkan katalis rusak.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lakukan uji asap (<em>smoke test</em>) pipa knalpot saat dingin -> periksa grafik tegangan kedua sensor O2 -> konfirmasi suhu masuk vs keluar katalis.</p>
  <h4>Contoh &amp; latihan</h4><p>Retak rambut pada sambungan <em>flex pipe</em> tepat di depan sensor hilir memasukkan sedikit oksigen luar sehingga sensor hilir membaca kurus palsu dan memicu <code>P0420</code> palsu! Latihan: sebutkan perbedaan suhu masuk vs keluar pada katalis sehat yang bekerja normal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan uji laboratorium emisi penuh. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 10D–E.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti <em>catalytic converter</em> berharga mahal saat kode <code>P0420</code> muncul disertai kode <em>misfire</em> <code>P0302</code>.</p>
  </details>

  <details>
  <summary><h3>C. Uji perbandingan suhu masuk dan keluar katalis</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan sifat eksotermik reaksi oksidasi CO dan HC untuk memeriksa keaktifan katalis secara fisik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melakukan uji cepat dengan termometer inframerah di permukaan pipa masuk dan keluar.</p>
  <h4>Poin bahasan</h4><p>Karena reaksi oksidasi melepaskan panas, pada katalis sehat dan aktif suhu pipa <strong>keluar</strong> umumnya sedikit lebih tinggi ($+20$–$50\,{}^\circ\text{C}$) daripada suhu pipa <strong>masuk</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Sebaliknya, jika suhu keluar <em>sangat</em> tinggi ($+150$–$300\,{}^\circ\text{C}$ atau pipa memerah!), terjadi pembakaran bahan bakar mentah akibat <em>misfire</em> berat!</p>
  <h4>Rumus &amp; prosedur</h4><p>Panaskan mesin hingga suhu kerja -> ukur suhu pipa tepat sebelum dan sesudah tabung katalis (pakai selotip hitam <em>matte</em> pada logam mengkilap sesuai Buku 18 Bab 16E).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengukuran pada mobil sehat di $2{.}000\,\text{rpm}$ menunjukkan pipa masuk $340\,{}^\circ\text{C}$ dan pipa keluar $375\,{}^\circ\text{C}$ ($+35\,{}^\circ\text{C}$ eksotermik normal). Jika pipa keluar lebih dingin ($315\,{}^\circ\text{C}$), reaksi oksidasi telah mati! Latihan: tafsirkan kondisi bila pipa masuk $350\,{}^\circ\text{C}$ dan pipa keluar $620\,{}^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Uji suhu bersifat indikatif cepat, bukan penentu tunggal efisiensi NOx. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teknik pengukuran IR dari Buku 18 Bab 16E.</p>
  <h4>Kesalahan umum</h4><p>Menyentuh langsung rumah katalis panas atau memarkir mobil <em>misfire</em> di atas rumput kering (risiko kebakaran!).</p>
  </details>

  <details>
  <summary><h3>D. Evolusi pemantauan ke OBM pada Euro 7</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pergeseran dari sistem lampu peringatan <code>OBD</code> menuju pemantauan emisi <em>real-time</em> <strong><code>OBM</code></strong> (<em>On-Board Monitoring</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami arah masa depan pengawasan kepatuhan emisi kendaraan.</p>
  <h4>Poin bahasan</h4><p>OBD tradisional hanya menguji fungsi komponen & ambang kerusakan; OBM (Regulation EU 2024/1257) langsung memantau keluaran polutan nyata (NOx, PN, dan $\text{NH}_3$ pada kendaraan berat) serta mencatat <em>exceedance</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>OBM menuntut sensor NOx dan sensor partikulat yang sangat akurat serta tahan lama sepanjang umur pakai kendaraan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sadari bahwa penyimpangan servis kecil (oli salah/filter buntu) dapat langsung tercatat pada sistem OBM kendaraan generasi baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh skenario <em>On-Board Monitoring</em> (OBM) pada Euro 7: sensor $\text{NO}_x$ dan modul kontrol memantau emisi rata-rata perjalanan nyata; apabila keluaran $\text{NO}_x$ melampaui ambang batas kepatuhan selama jendela jarak pantau (misalnya $> 2\times$ batas tipe baru $60\,\text{mg/km}$ pada mesin bensin, yakni $> 120\,\text{mg/km}$), sistem menandai status ketidakpatuhan emisi. Latihan: jelaskan perbedaan pencatatan data OBM dibanding sekadar menyalakan lampu MIL ketika kode P0420 muncul.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas arsitektur pelaporan telematika <em>over-the-air</em>. Sumber: Regulation (EU) 2024/1257 (EUR-Lex, 2024).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali Bab 8A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap modifikasi <em>bypass</em> sensor masih dapat disembunyikan pada kendaraan ber-OBM.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan etika dan risiko melepas katalis (cat delete)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak lingkungan, kesehatan, hukum, serta sensor ECU saat katalis dilepas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kerugian teknis dan pelanggaran hukum penghapusan <em>catalytic converter</em>.</p>
  <h4>Poin bahasan</h4><p>Melepas TWC melipatgandakan emisi CO, HC, dan NOx hingga puluhan kali lipat; memicu kode <code>P0420</code> permanen; melanggar baku mutu hukum nasional maupun lokal.</p>
  <h4>Definisi &amp; notasi</h4><p>Tanpa TWC, efisiensi pengurangan polutan turun dari $> 95\%$ menjadi <strong>$0\%$</strong>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan katalis standar atau pengganti bersertifikasi aliran tinggi (<em>high-flow sports cat</em>) bila memang memerlukan modifikasi legal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan daya puncak akibat melepas TWC sehat pada mobil modern sangat kecil (sering hanya $1$–$3\%$), tetapi ongkos polusi udaranya meningkat $20$–$50\times$ lipat! Latihan: sebutkan dua risiko hukum/teknis memasang <em>spacer</em> palsu (<em>O2 extender</em>) pada sensor hilir.</p>
  <h4>Batas Cakupan</h4><p>Bukan kajian hukum pidana lingkungan. Sumber: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (2017); Regulation (EU) 2024/1257 (EUR-Lex, 2024).</p>
  <h4>Keterkaitan</h4><p>Menutup bagian TWC/Lambda (Bab 9–11).</p>
  <h4>Kesalahan umum</h4><p>Menutup lampu peringatan katalis memakai <em>O2 spacer</em> lalu mengira gas buang menjadi bersih.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: EGR Sekilas dan Sistem Emisi Evaporatif (EVAP)</h2></summary>

<p><strong>Catatan:</strong> Bab ini melengkapi dua mekanisme penting lain yang sering muncul pada pengendalian emisi bensin dan diesel: resirkulasi gas buang (<em>EGR</em>) serta penangkapan uap bensin tangki (<em>EVAP</em>).</p>

  <details>
  <summary><h3>A. Prinsip kerja EGR dalam menekan NOx in-cylinder</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara pengembalian $5$–$25\%$ gas buang inert ke <em>intake manifold</em> menurunkan suhu puncak nyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan EGR menjadi senjata utama penurunan NOx pada beban sebagian.</p>
  <h4>Poin bahasan</h4><p>Gas buang didominasi $\text{N}_2, \text{CO}_2, \text{H}_2\text{O}$ (kapasitas panas tinggi, tidak ikut terbakar); mengencerkan muatan segar sehingga menyerap panas dan menurunkan $T_{\max}$; juga mengurangi rugi pemompaan (<em>PMEP</em>) pada mesin bensin beban ringan!</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi EGR: $f_{\text{EGR}} = \frac{\dot{m}_{\text{EGR}}}{\dot{m}_a + \dot{m}_f + \dot{m}_{\text{EGR}}} \times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktifkan EGR pada beban ringan–menengah (suhu tinggi/rawan NOx) dan tutup penuh saat <em>idle</em> atau beban penuh (agar stabil dan tak kehilangan daya puncak).</p>
  <h4>Contoh &amp; latihan</h4><p>Menambahkan $15\%$ gas buang terdinginkan (<em>cooled EGR</em>) pada beban jelajah dapat menurunkan suhu puncak nyala ratusan derajat sehingga NOx <em>engine-out</em> turun lebih dari $50\%$! Latihan: sebutkan dampak positif EGR terhadap PMEP pada mesin bensin <em>part load</em>. Perhitungan numerik: jika $\dot{m}_a = 30\,\text{g/s}$, $\dot{m}_f = 2\,\text{g/s}$, dan $\dot{m}_{\text{EGR}} = 5{,}65\,\text{g/s}$, maka $f_{\text{EGR}} = \frac{5{,}65}{30 + 2 + 5{,}65} \times 100\% = 15{,}0\%$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kendali <em>low-pressure vs high-pressure EGR</em> diesel penuh (Buku 21). Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 4E (pengendalian NOx <em>in-cylinder</em>).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan katup EGR macet terbuka saat <em>idle</em> sehingga mesin tersendat dan mati akibat kelebihan gas inert.</p>
  </details>

  <details>
  <summary><h3>B. Diagnosis katup EGR macet terbuka vs macet tertutup</h3></summary>
  <p><strong>Catatan:</strong> Membedakan gejala operasional kedua mode kegagalan umum katup EGR.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kerusakan EGR tanpa langsung mengganti komponen lain.</p>
  <h4>Poin bahasan</h4><p>Macet terbuka: <em>idle</em> kasar/mati, HC naik, <em>misfire</em> di beban ringan (gas buang masuk terus-menerus); macet tertutup: <em>idle</em> normal, tetapi NOx melonjak tinggi dan muncul kecenderungan <em>knock</em> pada akselerasi ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Pada mesin modern, sensor posisi katup EGR dan sensor tekanan diferensial memicu kode kesalahan <code>P0401</code> (aliran kurang) atau <code>P0402</code> (aliran berlebih).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bersihkan kerak karbon pada dudukan katup dan saluran pipa EGR -> uji bukaan solenoid secara aktif memakai <em>scan tool</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin bensin dengan EGR macet tertutup, pengemudi sering tidak merasa ada masalah tenaga, tetapi hasil uji emisi NOx melonjak tajam dan bunyi <em>pinging/knock</em> terdengar ringan di jalan menanjak. Latihan: sebutkan penyebab kerak karbon cepat menumpuk di katup EGR mesin diesel.</p>
  <h4>Batas Cakupan</h4><p>Bukan tutorial pembongkaran mekanis spesifik merek. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke <em>EGR cooler</em> Buku 18 Bab 14D.</p>
  <h4>Kesalahan umum</h4><p>Menutup/memblokir pelat EGR tanpa memperhitungkan lonjakan NOx dan <em>knock</em>.</p>
  </details>

  <details>
  <summary><h3>C. Sumber emisi evaporatif (EVAP): pernapasan tangki dan penguapan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana uap hidrokarbon bensin keluar dari kendaraan bahkan saat mesin sedang mati!</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa emisi HC kendaraan tidak hanya berasal dari knalpot.</p>
  <h4>Poin bahasan</h4><p><em>Diurnal losses</em> (pemanasan tangki siang hari mendorong uap keluar); <em>hot soak losses</em> (panas mesin menguapkan bensin sesudah parkir); <em>refueling losses</em> (uap terdesak keluar saat mengisi BBM di SPBU).</p>
  <h4>Definisi &amp; notasi</h4><p>Emisi evaporatif sangat mudah terlepas karena bensin memiliki tekanan uap Reid (<em>RVP</em>) tinggi dibanding solar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan tutup tangki bensin selalu terpasang rapat sampai berbunyi <em>klik</em> agar tekanan uap tertahan menuju sistem <em>canister</em>.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah tangki bensin setengah penuh yang terjemur panas siang hari dapat menguapkan puluhan gram hidrokarbon ke udara bebas apabila katup tutup tangki rusak atau <em>EVAP system</em> bocor! Latihan: sebutkan alasan kendaraan diesel tidak membutuhkan <em>charcoal canister</em> EVAP serumit bensin.</p>
  <h4>Batas Cakupan</h4><p>Regulasi <em>SHED test</em> penuh di luar cakupan buku ini. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi cakupan <em>evaporative emission</em> pada Batas Cakupan Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Mengisi bensin terus melewati bunyi <em>klik</em> pompa (<em>topping off</em>) hingga bensin cair membanjiri tabung karbon aktif.</p>
  </details>

  <details>
  <summary><h3>D. Arsitektur EVAP: charcoal canister, purge valve, dan vent valve</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara uap bensin ditangkap saat mesin mati dan dibakar bersih saat mesin berjalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menelusuri jalur uap dari tangki menuju <em>intake manifold</em>.</p>
  <h4>Poin bahasan</h4><p><em>Activated charcoal canister</em> (menyerap dan menyimpan uap HC); <em>vent valve</em> (mengatur udara masuk/keluar saat pengisian/uji kebocoran); <em>purge solenoid valve</em> (membuka saat mesin panas jelajah untuk menyedot uap masuk ke ruang bakar).</p>
  <h4>Definisi &amp; notasi</h4><p>Saat <em>purge valve</em> terbuka, ECU mengompensasi jumlah uap bensin menggunakan pembacaan sensor O2 (<em>fuel trim</em>) agar $\lambda$ tetap $1{,}00$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa selang uap EVAP, <em>O-ring</em> tutup tangki, dan <em>purge valve</em> bila muncul bau bensin atau kode <code>P0442</code>/<code>P0455</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <em>purge valve</em> macet terbuka, uap bensin terus tersedot ke <em>intake</em> (membuat mobil sulit distart sesudah mengisi bensin dan <code>LTFT</code> turun negatif tajam!). Latihan: sebutkan gejala jika <em>purge valve</em> macet tertutup selamanya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma uji vakum mikro ECU. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali <em>fuel trim</em> Bab 10E.</p>
  <h4>Kesalahan umum</h4><p>Membuang <em>charcoal canister</em> saat memodifikasi ruang mesin lalu membiarkan selang uap tangki terbuka ke udara bebas.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan uji kebocoran sistem EVAP dan tanda kerusakan tutup tangki</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan panduan cepat pelacakan kebocoran kecil dan besar pada jalur uap bensin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mendiagnosis kode kebocoran EVAP paling umum secara aman.</p>
  <h4>Poin bahasan</h4><p>Kode umum: <code>P0442</code> (bocor kecil, diameter $\sim 0{,}5$–$1{,}0\,\text{mm}$); <code>P0455</code> (bocor besar / tutup tangki longgar); uji asap bertekanan rendah (selalu gunakan gas inert/nitrogen untuk keamanan uap bensin!).</p>
  <h4>Definisi &amp; notasi</h4><p>Jangan pernah menggunakan udara bertekanan bercampur percikan api atau pompa bertekanan tinggi pada tangki bahan bakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Mulai dari pemeriksaan paling sederhana: kebersihan <em>O-ring</em> karet tutup tangki -> lanjut ke uji asap (<em>smoke machine</em>) pada <em>service port</em> EVAP.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada banyak kasus di bengkel, kode <code>P0455</code> langsung sembuh hanya dengan mengganti <em>gasket</em> karet tutup tangki bensin yang sudah retak mengeras! Latihan: sebutkan risiko keselamatan utama saat menguji kebocoran tangki bensin dengan sumber panas.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 dan mengantar ke pengukuran emisi & sintesis (Bab 13–18). Rujukan: Heywood (2018), bab 11; Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan bahan bakar.</p>
  <h4>Kesalahan umum</h4><p>Menekan pipa tangki bensin hingga $1{,}0\,\text{bar}$ saat mencari bocor EVAP (tangki bisa menggembung dan pecah!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Alat Ukur Emisi: 4-Gas / 5-Gas Analyzer dan PEMS</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan prinsip fisik kerja <em>gas analyzer</em> bengkel (NDIR dan sel elektrokimia) untuk membaca CO, $\text{CO}_2$, HC, $\text{O}_2$, dan NOx.</p>

  <details>
  <summary><h3>A. Prinsip penyerapan inframerah non-dispersif (NDIR) untuk CO, CO2, dan HC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara molekul gas berbeda menyerap panjang gelombang cahaya inframerah khas masing-masing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan alat NDIR mampu mengukur CO, $\text{CO}_2$, dan HC tetapi tidak dapat mengukur $\text{O}_2$.</p>
  <h4>Poin bahasan</h4><p>Gas heteronuklear (CO, $\text{CO}_2$, HC) menyerap pita IR tertentu; hukum Beer-Lambert menghubungkan intensitas serapan dengan konsentrasi; gas diatomik simetris ($\text{O}_2, \text{N}_2$) transparan terhadap IR sehingga butuh sensor elektrokimia.</p>
  <h4>Definisi &amp; notasi</h4><p>Persyaratan kalibrasi: <em>zeroing</em> dengan udara bersih segar serta <em>span calibration</em> memakai gas standar tersertifikasi secara berkala.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan saringan air dan partikel (<em>moisture trap</em>) pada selang probe bersih agar ruang optik NDIR tidak berembun atau kotor.</p>
  <h4>Contoh &amp; latihan</h4><p>Molekul $\text{CO}_2$ menyerap kuat sekitar panjang gelombang $4{,}26\,\mu\text{m}$, sedangkan CO menyerap di sekitar $4{,}67\,\mu\text{m}$. Latihan: sebutkan alasan <em>moisture trap</em> wajib dipasang pada <em>probe</em> <em>gas analyzer</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perancangan optik detektor piroelektrik. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1B ke perangkat ukur nyata.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan <em>probe</em> gas analyzer tepat saat air kondensasi menyembur keluar dari knalpot dingin.</p>
  </details>

  <details>
  <summary><h3>B. Sensor elektrokimia untuk O2 dan NOx pada 5-gas analyzer</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan <em>4-gas analyzer</em> (CO, $\text{CO}_2$, HC, $\text{O}_2$) vs <em>5-gas analyzer</em> (tambah NOx).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami keterbatasan masa pakai sel elektrokimia dibanding blok optik NDIR.</p>
  <h4>Poin bahasan</h4><p>Sel elektrokimia bereaksi secara kimia dengan $\text{O}_2$ atau NO sehingga terdegradasi alami dalam $1$–$2$ tahun; alasan bengkel umum hanya memakai <em>4-gas</em> dan laboratorium memakai chemiluminescence (CLD) untuk NOx presisi.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembacaan NOx pada <em>5-gas analyzer</em> membantu mendeteksi gangguan EGR atau katalis mati di sisi reduksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek tanggal penggantian sel $\text{O}_2$ jika pembacaan udara segar (<em>ambient</em>) menyimpang dari <strong>$20{,}9\%$</strong>!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika saat melakukan <em>zeroing</em> di udara terbuka sensor $\text{O}_2$ hanya terbaca $16{,}5\%$ (seharusnya $\approx 20{,}9\%$), sel elektrokimia sudah habis masa pakainya dan seluruh perhitungan $\lambda$ otomatis ikut salah! Latihan: sebutkan metode standar laboratorium paling akurat untuk mengukur NOx pada homologasi WLTP.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas instrumen CLD/FTIR laboratorium penuh secara detail. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 13A.</p>
  <h4>Kesalahan umum</h4><p>Mempercayai angka $\lambda$ yang dihitung <em>gas analyzer</em> tanpa memastikan sel $\text{O}_2$ terkalibrasi benar.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan nilai lambda dari gas buang (rumus Brettschneider)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bagaimana <em>gas analyzer</em> menghitung angka $\lambda$ dari konsentrasi keempat gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan kebocoran knalpot atau <em>misfire</em> membuat pembacaan $\lambda$ bengkel tampak kurus.</p>
  <h4>Poin bahasan</h4><p>Memasukkan rasio H/C bahan bakar (bensin $\approx 1{,}85$), <code>CO</code>, <code>CO2</code>, <code>O2</code>, dan <code>HC</code> (dalam ekuivalen $\text{C}_6$/$\text{C}_3$) ke persamaan kesetimbangan atom Brettschneider.</p>
  <h4>Definisi &amp; notasi</h4><p>Jika seluruh bahan bakar terbakar sempurna dan tak ada udara bocor: $\lambda = 1{,}00$ saat $\text{O}_2$ dan $\text{CO}$ sama-sama mendekati nol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan $\lambda$ dari <em>gas analyzer</em> terhadap pembacaan <em>live data</em> sensor O2 hulu ECU: bila <em>analyzer</em> kurus tapi ECU tepat $1{,}00$, curigai kebocoran pipa knalpot!</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mobil <em>misfire</em> satu silinder, sisa $\text{O}_2$ tinggi dari silinder yang gagal menyala membuat <em>gas analyzer</em> menampilkan $\lambda = 1{,}25$ (kurus!) meski campuran asli di silinder lain stoikiometris. Latihan: sebutkan faktor eksternal yang membuat nilai $\lambda$ di <em>tailpipe</em> lebih besar daripada di <em>exhaust manifold</em>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan rumus aljabar penuh Brettschneider. Rujukan: Heywood (2018), bab 4 & bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 3E dan Bab 10A.</p>
  <h4>Kesalahan umum</h4><p>Menambah semprotan bahan bakar ke mesin <em>misfire</em> hanya karena <em>gas analyzer</em> menampilkan $\lambda$ kurus.</p>
  </details>

  <details>
  <summary><h3>D. Prosedur uji emisi berkala yang sah dan bebas bias</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan persiapan kendaraan sebelum memasukkan <em>probe</em> ke knalpot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjalankan uji emisi bengkel yang akurat dan dapat diulang.</p>
  <h4>Poin bahasan</h4><p>Syarat: suhu pendingin normal ($85$–$95\,{}^\circ\text{C}$), katalis aktif (<em>drive</em> ringan terlebih dahulu), bebas beban listrik berat, cek kebocoran knalpot, masukkan <em>probe</em> cukup dalam ($\ge 30\,\text{cm}$), tunggu bacaan stabil $30$ detik.</p>
  <h4>Definisi &amp; notasi</h4><p>Memasukkan <em>probe</em> terlalu dangkal memungkinkan udara luar tertarik masuk akibat pulsa tekanan negatif ujung knalpot.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat hasil pada dua kondisi: <em>idle</em> dan putaran sedang ($2{.}500$–$3{.}000\,\text{rpm}$ tanpa beban).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mobil awalnya gagal uji <code>CO = 0,8%</code> sesaat setelah parkir panjang dingin; setelah dijalankan 5 menit agar TWC melewati suhu <em>light-off</em>, angka CO langsung turun menjadi <code>0,02%</code> (lulus bersih!). Latihan: sebutkan alasan <em>probe</em> harus dimasukkan minimal sedalam $30\,\text{cm}$.</p>
  <h4>Batas Cakupan</h4><p>Menyesuaikan dengan tata cara uji lokal resmi. Sumber: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (2017).</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 8D.</p>
  <h4>Kesalahan umum</h4><p>Mengukur emisi knalpot sambil membiarkan AC menyala penuh di ruang tertutup tanpa ventilasi <em>exhaust extractor</em> (bahaya keracunan CO!).</p>
  </details>

  <details>
  <summary><h3>E. Pengenalan alat PEMS (Portable Emissions Measurement System)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan konsep peralatan uji bergerak yang dipasang di belakang mobil untuk pengujian RDE.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bagaimana standar Euro 6d dan Euro 7 memvalidasi emisi di jalan raya sesungguhnya.</p>
  <h4>Poin bahasan</h4><p>Unit <em>exhaust flow meter</em> di ujung knalpot + modul NDIR/UV/CLD + modul PN + GPS + sensor cuaca ambien; mengambil data per detik selama 90–120 menit rute kota, luar kota, dan tol.</p>
  <h4>Definisi &amp; notasi</h4><p>Data terintegrasi sepanjang jarak rute aktual menghasilkan nilai rata-rata <strong><code>mg/km</code></strong> untuk dicocokkan terhadap faktor konformitas RDE.</p>
  <h4>Rumus &amp; prosedur</h4><p>Sadari bahwa hasil uji RDE jauh lebih sulit dimanipulasi dibanding uji siklus laboratorium tunggal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh kesenjangan uji laboratorium terhadap jalan raya (<em>emissions gap</em>) yang diukur dengan PEMS: sebuah mobil diesel lulus batas laboratorium Euro 6 sebesar $80\,\text{mg/km}$ $\text{NO}_x$, namun pengujian PEMS RDE1 (CF $= 2{,}1$) masih mengizinkan batas jalan raya $2{,}1 \times 80 = 168\,\text{mg/km}$, sedangkan RDE2 (CF $= 1{,}0 + 0{,}5$) memperketat batas tidak melebihi $120\,\text{mg/km}$. Latihan: hitung nilai $\text{NO}_x$ maksimum yang diizinkan pada uji RDE2 bila batas lab adalah $80\,\text{mg/km}$ dan margin ketidakpastian alat $0{,}43$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur pemasangan <em>tow-bar</em> PEMS. Sumber: Regulation (EU) 2024/1257 (EUR-Lex, 2024).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira alat <em>gas analyzer</em> bengkel portabel setara akurasinya dengan sistem PEMS sertifikasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Diagnostik Kasus Nyata Kegagalan Uji Emisi Bensin</h2></summary>

<p><strong>Catatan:</strong> Bab ini menerjemahkan teori Bab 2–13 menjadi pohon keputusan diagnostik praktis untuk lima pola kegagalan uji emisi bensin yang paling sering terjadi.</p>

  <details>
  <summary><h3>A. Pola 1: CO tinggi, HC tinggi, O2 rendah (campuran kaya)</h3></summary>
  <p><strong>Catatan:</strong> Melacak penyebab kelebihan bahan bakar atau kekurangan udara pada mesin yang gagal uji emisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung memprioritaskan pemeriksaan paling masuk akal dari angka <em>analyzer</em>.</p>
  <h4>Poin bahasan</h4><p>Gejala khas: <code>CO > 1,5%</code>, <code>HC > 200 ppm</code>, <code>O2 < 0,3%</code>, $\lambda < 0{,}95$; penyebab: filter udara buntu, injektor bocor/menetes, tekanan regulator BBM terlalu tinggi, sensor ECT <em>drift</em> dingin, atau <em>purging</em> EVAP banjir.</p>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi cepat dengan memeriksa <code>LTFT</code> negatif besar ($< -15\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa filter udara & <code>LTFT</code> -> periksa ECT di <em>scan tool</em> -> uji tekanan rel bahan bakar -> lakukan uji kebocoran injektor.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <code>CO = 3,8%</code>, <code>HC = 310 ppm</code>, <code>O2 = 0,1%</code>, dan <code>LTFT = -20%</code>, masalah dipastikan bukan pada pengapian atau katalis, melainkan pasokan bahan bakar berlebih! Latihan: sebutkan satu kondisi di mana <code>CO</code> tinggi tetapi <code>LTFT</code> tidak negatif (petunjuk: sensor O2 hulu macet di sinyal kurus).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis mesin bensin. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung matriks Bab 6E.</p>
  <h4>Kesalahan umum</h4><p>Langsung mengganti busi atau katalis saat melihat campuran kaya jelas di angka CO dan O2.</p>
  </details>

  <details>
  <summary><h3>B. Pola 2: HC sangat tinggi, O2 tinggi, CO normal/rendah (misfire)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi kegagalan penyalaan atau kompresi dari lonjakan tajam HC disertai oksigen sisa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan satu busi atau koil mati mengacaukan seluruh angka uji emisi.</p>
  <h4>Poin bahasan</h4><p>Gejala khas: <code>HC > 500–2.000 ppm</code>, <code>O2 > 3%</code>, <code>CO < 0,5%</code>, <code>CO2 < 12%</code>; penyebab: busi aus, koil lemah, injektor tersumbat (<em>lean misfire</em>), katup bocor/kompresi rendah.</p>
  <h4>Definisi &amp; notasi</h4><p>Satu silinder yang gagal menyala membiarkan baik udara maupun bensin keluar bersamaan ke pipa buang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cek kode <code>P030x</code> dan <em>misfire counter</em> -> periksa busi/koil -> lakukan uji kompresi silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah mobil ber-<code>HC = 1.400 ppm</code>, <code>O2 = 4,8%</code>, <code>CO = 0,2%</code> dengan kode <code>P0303</code> memiliki masalah penyalaan/kompresi pada silinder 3. Setelah koil silinder 3 diganti, HC turun seketika ke <code>25 ppm</code>! Latihan: bedakan gejala <em>lean misfire</em> dari <em>ignition misfire</em> menggunakan <code>LTFT</code>.</p>
  <h4>Batas Cakupan</h4><p>Hentikan operasi beban berat bila <em>misfire</em> terjadi agar TWC tidak meleleh. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 2D.</p>
  <h4>Kesalahan umum</h4><p>Mengira tingginya <code>O2 = 4,8%</code> disebabkan knalpot bocor padahal nilai <code>HC = 1.400 ppm</code> membuktikan adanya <em>misfire</em>.</p>
  </details>

  <details>
  <summary><h3>C. Pola 3: NOx tinggi dengan CO dan HC rendah</h3></summary>
  <p><strong>Catatan:</strong> Melacak penyebab lonjakan suhu puncak ruang bakar ketika efisiensi oksidasi masih terlihat bagus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis akar masalah kegagalan uji NOx pada mesin bensin maupun diesel.</p>
  <h4>Poin bahasan</h4><p>Gejala khas: <code>NOx > batas</code>, <code>CO < 0,2%</code>, <code>HC < 50 ppm</code>, <code>O2</code> normal/agak tinggi; penyebab: EGR macet tertutup/buntu, mesin <em>overheat</em>, campuran agak kurus (<code>LTFT > +12%</code>), <em>spark advance</em> terlalu maju, atau efisiensi reduksi TWC turun.</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga faktor pemicu: suhu puncak naik, $\lambda$ masuk zona $1{,}05$–$1{,}10$, atau reduksi Rh pada TWC melemah.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa suhu pendingin ECT -> periksa fungsi EGR -> cek <em>fuel trim</em> -> periksa perbandingan grafik O2 hulu-hilir untuk kesehatan TWC.</p>
  <h4>Contoh &amp; latihan</h4><p>Mobil gagal uji NOx (<code>1.500 ppm</code>) meski <code>CO = 0,04%</code> dan <code>HC = 12 ppm</code>. Pemeriksaan menemukan pipa EGR buntu total oleh kerak karbon; pembersihan EGR mengembalikan NOx ke <code>< 150 ppm</code>. Latihan: sebutkan dampak penumpukan deposit ruang bakar terhadap <em>effective compression ratio</em> dan NOx.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada diagnosis teknis dasar. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 4 dan Bab 12B.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan AFR lebih kurus lagi saat mendapati kegagalan uji emisi NOx.</p>
  </details>

  <details>
  <summary><h3>D. Pola 4: CO, HC, dan NOx semuanya sedang–tinggi (katalis lemah)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kegagalan murni <em>catalytic converter</em> dari kesalahan campuran atau pengapian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memastikan mesin sehat terlebih dahulu sebelum merekomendasikan penggantian TWC.</p>
  <h4>Poin bahasan</h4><p>Syarat diagnosis TWC mati: $\lambda$ mesin tepat $1{,}00$, <em>fuel trim</em> normal ($\pm 5\%$), bebas <em>misfire</em>, suhu normal, tetapi <code>CO = 0,4–0,8%</code>, <code>HC = 100–250 ppm</code>, dan NOx tinggi serta grafik O2 hilir meniru hulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembuktian ganda: perbandingan grafik O2 + selisih suhu masuk/keluar katalis (Bab 11C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan seluruh parameter <em>engine-out</em> sehat -> baru putuskan penggantian TWC bila konversi tidak lagi memenuhi batas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\lambda = 1{,}002$, <code>LTFT = +1%</code>, tidak ada <em>misfire</em>, tetapi <code>CO = 0,6%</code>, <code>HC = 180 ppm</code>, dan grafik O2 hilir berayun sinkron dengan hulu, maka TWC benar-benar telah kehilangan kapasitas penyimpanannya. Latihan: sebutkan tiga hal yang harus diperiksa agar TWC pengganti baru tidak cepat rusak lagi.</p>
  <h4>Batas Cakupan</h4><p>Mengacu pada prosedur diagnosis Bab 11. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 9–11.</p>
  <h4>Kesalahan umum</h4><p>Mengganti TWC berulang kali padahal kebocoran <em>injector</em> atau <em>coolant</em> tetap dibiarkan meracuni katalis.</p>
  </details>

  <details>
  <summary><h3>E. Pola 5: CO2 rendah dan O2 tinggi tanpa misfire (bocor knalpot)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pengenceran udara luar pada pipa knalpot yang mengacaukan semua pembacaan <em>gas analyzer</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca terampil melakukan tes pengenceran sebelum membaca angka polutan.</p>
  <h4>Poin bahasan</h4><p>Gejala khas: <code>CO2 < 12%</code>, <code>O2 > 2–5%</code>, <code>HC</code> rendah/normal, <code>CO</code> tampak kecil semu, $\lambda > 1{,}15$ sementara sensor ECU tetap $1{,}00$.</p>
  <h4>Definisi &amp; notasi</h4><p>Aturan cepat bensin sehat: $\text{CO} + \text{CO}_2 \approx 14{,}5$–$15{,}5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tutup sementara ujung pipa knalpot dengan kain tebal (deteksi suara desisan bocor) -> periksa sambungan <em>gasket</em> dan <em>flex pipe</em> -> perbaiki sebelum uji ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Kasus pemeriksaan kebocoran fisik: berdasarkan indikator pengenceran udara yang telah dijelaskan pada aturan $\text{CO}+\text{CO}_2$ di Bab 3E, teknisi menginspeksi sambungan <em>flex pipe</em> dan paking manifold dengan uji desis serta uji asap tekanan rendah ($0{,}3$–$0{,}5\,\text{bar}$). Ditemukan celah retak $2\,\text{mm}$ sebelum sensor oksigen hulu yang menyebabkan pembacaan $\lambda$ semu $> 1{,}15$. Latihan: urutkan tiga titik sambungan knalpot yang wajib diperiksa pertama kali sebelum mengganti sensor oksigen.</p>
  <h4>Batas Cakupan</h4><p>Melengkapi Bab 3E. Rujukan: Heywood (2018), bab 11; Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian diagnosis bensin (Bab 14).</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang karburator/injektor pada mobil yang knalpotnya bocor sehingga campuran asli berubah sangat kaya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Diagnostik Emisi Asap pada Mesin Diesel Dasar</h2></summary>

<p><strong>Catatan:</strong> Bab ini merangkum makna warna asap knalpot mesin diesel (hitam, putih, biru) dan hubungannya dengan pembakaran, <em>boost</em>, serta pelumas.</p>

  <details>
  <summary><h3>A. Asap hitam diesel: kelebihan bahan bakar atau kekurangan udara</h3></summary>
  <p><strong>Catatan:</strong> Melacak akar masalah <em>over-fueling</em> dan <em>underboost</em> penyebab asap hitam jelaga pekat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memisahkan penyebab dari sisi udara vs sisi injeksi bahan bakar.</p>
  <h4>Poin bahasan</h4><p>Sisi udara: filter udara buntu, <em>boost leak</em> (Buku 19 Bab 5D), <em>turbo</em> lemah/VGT macet, EGR macet terbuka; sisi BBM: <em>nozzle</em> injektor menetes/aus, <em>chip tuning</em> berlebihan tanpa cukup udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Asap hitam = indikasi kuat rasio lokal terlalu kaya ($\phi$ lokal tinggi) sehingga jelaga gagal teroksidasi habis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa filter udara & selang <em>intercooler</em> terlebih dahulu -> cek tekanan <em>boost</em> aktual vs target -> lanjutkan ke uji injektor dan katup EGR.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang <em>intercooler</em> yang sobek $3\,\text{cm}$ membuang sebagian udara <em>boost</em>, menyebabkan mesin diesel memancarkan asap hitam pekat setiap kali pedal gas ditekan di tanjakan. Latihan: sebutkan dampak memodifikasi semprotan solar lebih banyak di RPM rendah saat <em>turbo</em> belum <em>spool</em>.</p>
  <h4>Batas Cakupan</h4><p>Masalah regenerasi DPF dibahas mendalam di Buku 21. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 5B dan Buku 19 Bab 5D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap asap hitam pekat selalu berarti mesin diesel 'bertenaga kuat' padahal bahan bakar banyak terbuang percuma.</p>
  </details>

  <details>
  <summary><h3>B. Asap putih/abu-abu diesel: bahan bakar tak terbakar atau coolant</h3></summary>
  <p><strong>Catatan:</strong> Membedakan asap putih tajam berbau solar (<em>unburned fuel</em>) dari asap putih manis (<em>coolant</em>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali kegagalan <em>glow plug</em>, kompresi rendah, dan kebocoran <em>EGR cooler</em>.</p>
  <h4>Poin bahasan</h4><p>Asap putih tajam saat start dingin: <em>glow plug</em> mati, <em>timing</em> injeksi terlalu lambat, kompresi rendah; asap putih berbau manis & <em>coolant</em> berkurang: bocor <em>head gasket</em> atau <em>EGR cooler</em> (Buku 18 Bab 14D).</p>
  <h4>Definisi &amp; notasi</h4><p>Asap putih yang hilang total setelah mesin panas 5 menit umumnya berkaitan dengan suhu awal penyalaan dingin (<em>cold start</em>), bukan kebocoran <em>coolant</em>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Cium arah bau secara aman (tidak langsung!) -> periksa level tangki ekspansi -> uji <em>glow plug</em> dan kompresi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pagi dingin, dua <em>glow plug</em> mati membuat dua silinder telat menyala sehingga semprotan solar keluar sebagai kabut putih pedas selama 2 menit pertama. Latihan: bedakan gejala kebocoran <em>EGR cooler</em> vs <em>glow plug</em> mati saat mesin sudah berjalan 30 menit di suhu kerja normal.</p>
  <h4>Batas Cakupan</h4><p>Utamakan ventilasi ruang uji. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 18 Bab 5D & 14D.</p>
  <h4>Kesalahan umum</h4><p>Langsung menuduh <em>head gasket</em> jebol saat melihat kabut putih tipis beberapa detik di start pagi dingin.</p>
  </details>

  <details>
  <summary><h3>C. Asap biru diesel dan risiko diesel runaway</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan penyebab asap biru (pembakaran oli pelumas) dan bahaya katastropik <em>diesel runaway</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami tindakan keselamatan mutlak jika mesin diesel tiba-tiba melesat RPM-nya sendiri.</p>
  <h4>Poin bahasan</h4><p>Sumber oli masuk ruang bakar: <em>seal</em> turbin <em>turbocharger</em> bocor ke <em>intake</em>, ring piston aus, <em>valve stem seal</em> keras, atau <em>blow-by</em> berat lewat PCV; bahaya <em>runaway</em> saat oli menjadi bahan bakar tak terkendali meskipun kunci kontak dimatikan!</p>
  <h4>Definisi &amp; notasi</h4><p>Pada <em>diesel runaway</em>, mematikan kunci kontak tidak menghentikan mesin karena bahan bakarnya adalah oli di saluran udara.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika terjadi <em>runaway</em> pada transmisi manual, tahan rem + masukkan gigi tertinggi + lepas kopling (<em>stall</em>); atau tutup rapat saluran udara masuk memakai penutup kokoh — jangan pernah menutup pakai tangan telanjang!</p>
  <h4>Contoh &amp; latihan</h4><p>Kebocoran <em>oil seal</em> kompresor <em>turbocharger</em> mengumpulkan oli di <em>intercooler</em>; saat pedal gas ditekan, oli tersedot ke silinder memicu asap biru tebal dan potensi <em>runaway</em>. Latihan: sebutkan dua tanda awal sebelum terjadi <em>diesel runaway</em>.</p>
  <h4>Batas Cakupan</h4><p>Peringatan keselamatan kritis. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pelumasan turbo Buku 18 Bab 14A.</p>
  <h4>Kesalahan umum</h4><p>Mengisi oli karter jauh melebihi batas MAX sehingga oli ikut tersedot lewat ventilasi PCV ke <em>intake</em>.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh kualitas bahan bakar (cetane number dan sulfur)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak angka setana rendah terhadap asap putih, kebisingan pembakaran, dan emisi HC/PM.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan solar berkualitas Euro 4/5 membantu menurunkan emisi mesin diesel.</p>
  <h4>Poin bahasan</h4><p><em>Cetane number</em> (CN) tinggi (min <code>51</code> pada Euro 4 Indonesia P.20/2017): jeda penyalaan pendek $\to$ pembakaran halus, HC/NOx & asap dingin turun; sulfur rendah ($\le 50\,\text{ppm}$): menekan fraksi sulfat PM dan melindungi katalis.</p>
  <h4>Definisi &amp; notasi</h4><p>CN rendah ($< 45$) memperpanjang <em>ignition delay</em>, memicu lonjakan tekanan keras (<em>diesel knock</em>) dan NOx naik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bahan bakar sesuai angka setana dan batas sulfur pabrikan mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Beralih dari solar bersulfur tinggi ber-CN rendah ke solar ber-CN <code>51</code> dan sulfur <code>≤ 50 ppm</code> memperbaiki kehalusan start dingin dan menjaga kebersihan injektor serta EGR. Latihan: sebutkan perbedaan makna angka oktan (bensin) vs angka setana (diesel).</p>
  <h4>Batas Cakupan</h4><p>Sifat kimia lengkap bahan bakar ada di Buku 14. Sumber: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8C dan Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua solar sama saja kualitasnya bagi mesin <em>common-rail</em> Euro 4/5.</p>
  </details>

  <details>
  <summary><h3>E. Transisi menuju Buku 21 untuk DPF dan SCR diesel</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan batas bahasan diesel dasar di Buku 20 dan menunjuk ke Buku 21 untuk <em>aftertreatment</em> lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui topik yang sengaja tidak diperluas di sini.</p>
  <h4>Poin bahasan</h4><p>Cakupan Buku 20 selesai pada asal jelaga/NOx, <em>opacimeter</em>, EGR dasar, dan diagnosis warna asap; regenerasi DPF (aktif/pasif), <em>differential pressure sensor</em>, SCR, AdBlue/urea, dan <em>ammonia slip</em> dibahas penuh di Buku 21.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepatuhan penuh terhadap batas cakupan seri.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lanjutkan ke Buku 21 jika pekerjaan Anda berfokus pada sistem DPF/SCR kendaraan diesel modern.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh pemisahan cakupan diagnostik asap diesel: mesin diesel injeksi langsung menunjukkan kepekatan asap $k = 2{,}4\,\text{m}^{-1}$ saat akselerasi bebas (di atas ambang uji berkala umum $1{,}5$–$2{,}0\,\text{m}^{-1}$). Buku 20 hanya memandu pemeriksaan awal filter udara, injektor, dan EGR; bila kepekatan tetap tinggi akibat DPF retak atau kegagalan pompa urea SCR, diagnosis lanjutan dialihkan ke Buku 21. Latihan: sebutkan dua pemeriksaan mekanis dasar sebelum menyimpulkan kerusakan unit <em>aftertreatment</em>.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15. Rujukan: Heywood (2018), bab 11; Permen LHK P.20/2017.</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi Buku 20 $\to$ Buku 21.</p>
  <h4>Kesalahan umum</h4><p>Mencari prosedur kalibrasi injektor urea SCR di dalam Buku 20.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Strategi Penurunan Emisi Cold Start dan Pengurangan Warm-Up</h2></summary>

<p><strong>Catatan:</strong> Bab ini memfokuskan perhatian pada 60–120 detik pertama setelah mesin dinyalakan, saat TWC belum mencapai <em>light-off</em> namun sebagian besar total emisi siklus uji tercipta.</p>

  <details>
  <summary><h3>A. Mengapa 1–2 menit pertama mendominasi emisi siklus uji</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan proporsi besar HC dan CO yang lolos sebelum katalis mencapai $300\,{}^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan insinyur mencurahkan banyak usaha pada pemanasan cepat katalis.</p>
  <h4>Poin bahasan</h4><p>Pada fase dingin, dinding silinder menyerap bensin (<em>wall wetting</em>), <em>cold enrichment</em> menaikkan CO, dan TWC masih di bawah $T_{50}$ (efisiensi konversi $\approx 0\%$).</p>
  <h4>Definisi &amp; notasi</h4><p>Pada banyak mobil modern ber-TWC, $60\%$–$80\%$ total emisi HC satu siklus uji WLTP terjadi dalam beberapa puluh detik pertama sesudah start dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi setiap strategi mesin dari seberapa cepat ia membawa <em>close-coupled catalyst</em> menembus $300\,{}^\circ\text{C}$.</p>
  <h4>Contoh &amp; latihan</h4><p>Mempersingkat waktu <em>light-off</em> dari $60$ detik menjadi $20$ detik jauh lebih efektif menurunkan total emisi siklus dibanding menaikkan efisiensi TWC panas dari $98\%$ menjadi $99\%$! Latihan: sebutkan dua alasan fisik efisiensi TWC hampir nol pada 10 detik pertama start.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas model kinetika <em>cold-start</em> transien CFD. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 2B, Bab 3D, dan Bab 9D.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengoptimalkan emisi mesin pada kondisi panas stabil ($90\,{}^\circ\text{C}$) lalu mengabaikan fase <em>cold start</em>.</p>
  </details>

  <details>
  <summary><h3>B. Pompa udara sekunder (secondary air injection / SAI)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara menyuntikkan udara segar ke <em>exhaust port</em> sesaat setelah start dingin untuk membakar HC/CO berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan suara dengungan pompa udara terdengar beberapa puluh detik saat mesin dingin.</p>
  <h4>Poin bahasan</h4><p>Campuran <em>cold enrichment</em> kaya menghasilkan banyak CO/HC $\to$ pompa listrik meniupkan $\text{O}_2$ ke belakang katup buang $\to$ reaksi oksidasi eksotermik terjadi sebelum katalis $\to$ mempercepat pemanasan <em>light-off</em>.</p>
  <h4>Definisi &amp; notasi</h4><p>Sistem SAI otomatis mati begitu katalis panas dan ECU masuk mode <em>closed-loop</em> ($\lambda = 1{,}00$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa suara <em>relay</em>/pompa dan kebocoran <em>check valve</em> jika muncul kode <code>P0410</code>/<code>P0411</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh operasi <em>Secondary Air Injection</em> (SAI) saat <em>cold start</em>: pompa udara listrik meniupkan udara segar ke saluran buang selama $20$–$40\,\text{detik}$ pertama (misalnya $30\,\text{detik}$ pada suhu lingkungan $20^\circ\text{C}$) saat campuran masih kaya ($\lambda \approx 0{,}85$). Reaksi oksidasi eksotermik CO dan HC di manifold mampu memangkas waktu <em>light-off</em> katalis dari sekitar $60\,\text{detik}$ menjadi $\sim 25\,\text{detik}$. Latihan: jelaskan mengapa katup <em>check valve</em> SAI wajib menutup kembali setelah mesin memasuki mode <em>closed-loop</em>.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip kerja sistem. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 2E (<em>post-flame oxidation</em>).</p>
  <h4>Kesalahan umum</h4><p>Melepas sistem pompa udara sekunder dengan mengira fungsinya sama dengan <em>turbo</em> atau EGR.</p>
  </details>

  <details>
  <summary><h3>C. Desain exhaust manifold terintegrasi kepala silinder (IEM)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan banyak mesin modern menyatukan saluran buang di dalam coran aluminium kepala silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami manfaat ganda IEM bagi pemanasan pendingin dan perlindungan suhu turbin/katalis.</p>
  <h4>Poin bahasan</h4><p>Jarak gas buang ke <em>close-coupled catalyst</em> lebih pendek; saat dingin memanaskan <em>coolant</em> lebih cepat (turun HC/FMEP); saat beban penuh mendinginkan gas buang agar <em>power enrichment</em> (CO) berkurang.</p>
  <h4>Definisi &amp; notasi</h4><p>Menaikkan suhu air cepat sambil menjaga suhu gas buang puncak aman ($< 950\,{}^\circ\text{C}$) di WOT.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perhatikan bahwa beban panas ke radiator meningkat sehingga kapasitas pendingin (Buku 18) dirancang sedikit lebih besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin <em>turbo</em> modern ber-IEM, ECU tidak perlu memperkaya campuran terlalu ekstrem di jalan tol beban berat demi mendinginkan turbin, sehingga emisi CO dan konsumsi BBM turun tajam. Latihan: sebutkan satu dampak positif IEM terhadap waktu pemanasan kabin dan oli.</p>
  <h4>Batas Cakupan</h4><p>Desain pengecoran aluminium berada di teknik manufaktur. Rujukan: Heywood (2018), bab 12.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan desain pendingin Buku 18 ke emisi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua <em>exhaust manifold</em> terintegrasi bertujuan semata-mata menghemat ruang tanpa dampak termal.</p>
  </details>

  <details>
  <summary><h3>D. Dual injection dan strategi injeksi terpisah (split injection)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara membagi penyemprotan bahan bakar dalam satu siklus untuk mengoptimalkan atomisasi dan suhu katalis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kontribusi injeksi multi-pulsa terhadap penurunan HC dan PN <em>cold start</em>.</p>
  <h4>Poin bahasan</h4><p>Injeksi awal saat langkah isap + injeksi kecil akhir saat kompresi/ekspansi awal untuk menaikkan suhu gas buang menuju katalis; <em>dual injection</em> PFI+GDI meminimalkan <em>wall wetting</em> dingin.</p>
  <h4>Definisi &amp; notasi</h4><p>Mengurangi <em>wall wetting</em> langsung menekan baik HC maupun partikulat ultrafine PN pada start dingin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jaga kebersihan <em>nozzle</em> injektor agar pola semprotan (<em>spray pattern</em>) tetap halus saat dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh strategi injeksi terpisah (<em>split injection</em>) pada mesin GDI modern: penggunaan tekanan rel bahan bakar $250$–$350\,\text{bar}$ dengan dua pulsa injeksi ($70\%$ pada langkah isap awal, $30\%$ menjelang akhir langkah kompresi) membantu mengurangi penempelan bahan bakar pada dinding silinder (<em>wall wetting</em>) dan dapat menekan jumlah partikel (PN) hingga $30$–$50\%$ dibanding injeksi tunggal. Latihan: sebutkan satu risiko utama jika porsi injeksi kedua terlalu besar pada beban rendah.</p>
  <h4>Batas Cakupan</h4><p>Detail sudut kerucut injektor bukan cakupan buku ini. Rujukan: Heywood (2018), bab 11.</p>
  <h4>Keterkaitan</h4><p>Melengkapi Bab 5C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perawatan kebersihan injektor pada mesin GDI beremisi PN ketat.</p>
  </details>

  <details>
  <summary><h3>E. Kebiasaan pengemudi yang menekan emisi fase dingin</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis singkat untuk menurunkan polusi kendaraan harian sejak detik pertama start.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui tindakan nyata yang mudah dilakukan tanpa modifikasi perangkat keras.</p>
  <h4>Poin bahasan</h4><p>Jangan <em>idle</em> lama saat start dingin (cukup $15$–$30$ detik lalu jalan perlahan beban ringan); gabungkan perjalanan pendek berdekatan; rawat termostat dan sensor ECT; gunakan BBM rendah sulfur sesuai standar.</p>
  <h4>Definisi &amp; notasi</h4><p>Berkendara ringan segera memanaskan katalis hingga $300\,{}^\circ\text{C}$ jauh lebih cepat daripada <em>idle</em> diam.</p>
  <h4>Rumus &amp; prosedur</h4><p>Terapkan bersama protokol pemanasan oli Buku 18 Bab 13E.</p>
  <h4>Contoh &amp; latihan</h4><p>Memulai perjalanan dengan 20 detik <em>idle</em> lalu melaju stabil $40\,\text{km/h}$ membawa katalis ke suhu kerja penuh dalam hitungan puluhan detik, menekan emisi HC/CO kota secara signifikan. Latihan: kaitkan kebiasaan ini dengan pencegahan <em>sludge</em> oli di Buku 18 Bab 13C.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16. Rujukan: Heywood (2018), bab 11–12; Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan erat Buku 20 dan Buku 18.</p>
  <h4>Kesalahan umum</h4><p>Memanaskan mobil diam selama 10 menit di dalam garasi setengah tertutup (sangat berbahaya bagi paparan CO!).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Perhitungan dan Audit Emisi Gas Buang</h2></summary>

<p><strong>Catatan:</strong> Bab ini mempraktikkan konversi konsentrasi polutan ke emisi spesifik jarak/daya serta audit kertas uji emisi dan efisiensi katalis.</p>

  <details>
  <summary><h3>A. Studi kasus konversi konsentrasi ppm ke g/km dan g/(kW·h)</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan berurutan dari pembacaan konsentrasi gas buang mentah ke satuan standar regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca terampil melakukan konversi dasar massa polutan pada evaluasi mesin.</p>
  <h4>Poin bahasan</h4><p>Input: $\dot{m}_e = 0{,}040\,\text{kg/s}$, $M_e = 29\,\text{g/mol}$, kecepatan kendaraan $V = 72\,\text{km/h} = 20\,\text{m/s}$, daya $\text{BP} = 25\,\text{kW}$, $\text{NO} = 400\,\text{ppm}$ ($M = 30$), $\text{CO} = 0{,}20\%$ ($M = 28$).</p>
  <h4>Definisi &amp; notasi</h4><p>Laju massa NO: $0{,}040 \times (4\times 10^{-4}) \times (30/29) = 16{,}55\,\text{mg/s} \implies 16{,}55/20 = 0{,}828\,\text{g/km}$ (sebelum katalis!). Emisi spesifik daya NO: $16{,}55 \times 3{,}6 / 25 = 2{,}38\,\text{g/(kW}\cdot\text{h)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi ke <code>mg/s</code> terlebih dahulu -> bagi dengan kecepatan <code>m/s</code> untuk <code>g/km</code> -> atau kalikan <code>3,6</code> lalu bagi <code>kW</code> untuk <code>g/(kW·h)</code>.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk CO ($0{,}20\% = 2\times 10^{-3}$, $M = 28$): laju massa CO $= 0{,}040 \times (2\times 10^{-3}) \times (28/29) = 77{,}2\,\text{mg/s}$ atau $3{,}86\,\text{g/km}$ <em>engine-out</em>. Jika TWC ber-efisiensi $95\%$, <em>tailpipe</em> CO turun menjadi $0{,}193\,\text{g/km}$ (<code>193 mg/km</code>, jauh di bawah batas <code>1.000 mg/km</code>!). Latihan: hitung efisiensi konversi minimum TWC agar NOx <em>tailpipe</em> turun ke <code>60 mg/km</code> dari <code>0,828 g/km</code>.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan koreksi kelembapan laboratorium penuh. Rujukan: Heywood (2018), bab 2 & bab 11.</p>
  <h4>Keterkaitan</h4><p>Mengoperasionalkan rumus Bab 1B dan Bab 1E.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dengan kecepatan dalam satuan <code>m/s</code> (memakai <code>km/h</code>) saat mengonversi <code>mg/s</code> ke <code>mg/km</code>.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan efisiensi konversi katalis dan dampak penuaan</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi persentase penurunan kinerja TWC dari data konsentrasi sebelum dan sesudah katalis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa cepat degradasi kecil $\eta_{\text{cat}}$ melipatgandakan polusi <em>tailpipe</em>.</p>
  <h4>Poin bahasan</h4><p>Rumus $\eta_{\text{cat}} = (C_{\text{in}} - C_{\text{out}})/C_{\text{in}}$; sensitivitas di area efisiensi tinggi: turun dari $98\%$ ke $94\%$ (tampak kecil $4$ poin persen) sebenarnya <strong>melipatgandakan emisi $3\times$ lipat!</strong></p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi lolos (<em>slip</em>) $= 1 - \eta_{\text{cat}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan nilai $(1 - \eta_{\text{cat}})$ alih-alih hanya membandingkan angka $\eta_{\text{cat}}$ mentah.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $C_{\text{in}} = 1{.}000\,\text{ppm}$ NOx: $\eta = 98\%$ meloloskan $20\,\text{ppm}$; $\eta = 94\%$ meloloskan <strong>$60\,\text{ppm}$</strong> ($3\times$ lipat lebih banyak!). Latihan: hitung rasio kenaikan emisi <em>tailpipe</em> bila $\eta_{\text{cat}}$ turun dari $96\%$ menjadi $88\%$.</p>
  <h4>Batas Cakupan</h4><p>Asumsi laju aliran massa hulu dan hilir katalis setara. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 1E dan Bab 9B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penurunan efisiensi katalis dari $98\%$ ke $94\%$ tidak signifikan secara regulasi.</p>
  </details>

  <details>
  <summary><h3>C. Audit lembar hasil uji emisi 4-gas bengkel</h3></summary>
  <p><strong>Catatan:</strong> Memvalidasi konsistensi internal satu lembar laporan cetak <em>gas analyzer</em>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung memverifikasi keabsahan tes dan memberi rekomendasi perbaikan tepat.</p>
  <h4>Poin bahasan</h4><p>Cek 5 butir: (1) $\text{CO} + \text{CO}_2 \approx 14{,}5$–$15{,}5\%$; (2) $\text{O}_2 < 0{,}5\%$ (bebas bocor knalpot); (3) <code>HC</code> rendah bebas <em>misfire</em>; (4) <code>CO</code> sesuai tipe katalis; (5) $\lambda$ berada di $0{,}99$–$1{,}01$.</p>
  <h4>Definisi &amp; notasi</h4><p>Selalu lakukan audit kelayakan data (Butir 1 & 2) sebelum menilai lulus/tidaknya polutan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kelima angka bersama suhu mesin saat pengujian.</p>
  <h4>Contoh &amp; latihan</h4><p>Alur audit $5$ butir untuk satu lembar cetak uji emisi bensin: (1) pastikan suhu oli $\ge 80^\circ\text{C}$ dan putaran stasioner $750$–$850\,\text{rpm}$; (2) verifikasi rasio $\lambda$ berada dalam rentang $0{,}97$–$1{,}03$; (3) periksa kelengkapan kalibrasi nol alat; (4) cocokkan status keabsahan data pengenceran menggunakan acuan Bab 3E; dan (5) bandingkan nilai CO dan HC terhadap ambang kelayakan uji resmi. Latihan: sebutkan butir audit mana yang langsung menggugurkan keabsahan laporan bila suhu mesin masih $45^\circ\text{C}$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk mesin bensin stoikiometris ber-TWC. Rujukan: Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Sintesis praktis Bab 3E, 13C, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan tanda lulus uji emisi hanya karena angka <code>CO</code> dan <code>HC</code> berada di bawah ambang.</p>
  </details>

  <details>
  <summary><h3>D. Daftar periksa 10 butir audit sistem kendali emisi</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan alat evaluasi sistematis untuk inspeksi teknis emisi kendaraan bensin dan diesel dasar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memeriksa kesiapan mesin menghadapi uji emisi secara cepat dan lengkap.</p>
  <h4>Poin bahasan</h4><p>10 butir: (1) suhu kerja normal (termostat/ECT); (2) filter udara & saluran <em>intake</em> rapat; (3) bebas <em>misfire</em> (busi/koil); (4) <code>STFT/LTFT</code> dalam $\pm 10\%$; (5) sensor O2 hulu-hilir aktif; (6) bebas bocor knalpot; (7) fungsi katup EGR; (8) sistem EVAP & tutup tangki rapat; (9) kesesuaian BBM rendah sulfur; (10) keutuhan fisik & suhu katalis.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap butir diberi status LULUS / PERBAIKI beserta bukti ukur singkat.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jalankan audit butir 1–10 secara urut sebelum memvonis kerusakan komponen mahal seperti TWC.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam praktik bengkel, >70% kegagalan uji emisi dapat diselesaikan dari butir 1–6 tanpa harus mengganti katalis utama! Latihan: identifikasi tiga butir teratas yang wajib dicek bila kendaraan gagal uji <code>HC</code> saja.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan protokol sertifikasi pabrikan. Rujukan: Heywood (2018); Permen LHK P.20/2017.</p>
  <h4>Keterkaitan</h4><p>Menutup bagian audit praktis Buku 20.</p>
  <h4>Kesalahan umum</h4><p>Melompati pemeriksaan <em>fuel trim</em> dan kebocoran vakum langsung menuju penggantian katalis.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi batas emisi armada dan pengaruh usia kendaraan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara ringkas hubungan perawatan rutin terhadap kestabilan emisi sepanjang umur pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami bahwa desain mesin Euro 4/6 hanya bersih bila dirawat sesuai spesifikasi.</p>
  <h4>Poin bahasan</h4><p>Faktor deteriorasi (<em>deterioration factor</em>, DF) pada standar regulasi; peran perawatan berkala (busi, filter udara, oli tepat, BBM rendah sulfur) menahan laju kenaikan emisi dari kilometer $0$ hingga $160{.}000+$ km.</p>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan emisi mesin terawat vs tak terawat sering menunjukkan selisih faktor $3$–$10\times$ lipat meskipun keduanya bermodel identik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Catat riwayat servis dan tren angka uji emisi tahunan untuk mendeteksi penurunan performa katalis sejak dini.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua mobil identik tahun 2020: satu dirawat dengan bensin <code>RON 92</code> ($\le 50\,\text{ppm}$ sulfur) dan ganti oli tepat waktu tetap mencatat <code>HC < 20 ppm</code> di $100{.}000\,\text{km}$; mobil kedua yang sering <em>misfire</em> dan memakai BBM tak sesuai gagal uji di $60{.}000\,\text{km}$. Latihan: sebutkan dua strategi penurunan emisi tingkat armada yang dibahas lanjut di Buku 24.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan penuh strategi armada dan elektrifikasi berada di Buku 24. Sumber: Regulation (EU) 2024/1257 (EUR-Lex, 2024); Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (2017).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan penutupan buku di Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap mobil baru berstandar Euro 6 akan otomatis tetap bersih selamanya tanpa perawatan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Akhir dan Peta Transisi ke Buku 21 & Buku 24</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini merangkum seluruh rantai pengendalian emisi Buku 20 dari ruang bakar hingga ujung knalpot serta menautkan batas transisi menuju DPF/SCR (Buku 21) dan elektrifikasi/armada (Buku 24).</p>

  <details>
  <summary><h3>A. Integrasi utuh kendali emisi dalam satu sistem mesin</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keterkaitan antara AFR, <em>timing</em>, suhu, EGR, TWC, sensor lambda, EVAP, dan regulasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca melihat seluruh strategi emisi sebagai satu sistem saling mengunci.</p>
  <h4>Poin bahasan</h4><p>Rantai: BBM bersih (sulfurnya rendah) $\to$ campuran akurat (<code>MAF/MAP</code> + <em>lambda</em>) $\to$ pembakaran stabil (<em>timing</em>/EGR/suhu) $\to$ konversi katalis (<code>TWC</code> & <code>OSC</code>) $\to$ verifikasi (<code>OBD/OBM</code>).</p>
  <h4>Definisi &amp; notasi</h4><p>Kegagalan satu mata rantai (mis. sensor ECT <em>drift</em> atau bensin bersulfur tinggi) dapat melumpuhkan mata rantai hilirnya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan peta rantai ini sebagai kerangka berpikir setiap kali menganalisis isu emisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengejar efisiensi bahan bakar maksimum tanpa memantau jendela <em>lambda</em> TWC akan mengorbankan emisi NOx, sedangkan memutus <em>misfire</em> terlalu lambat menghancurkan katalis. Latihan: sebutkan satu tautan langsung antara sistem pendingin (Buku 18) dan emisi fase <em>cold start</em> (Buku 20).</p>
  <h4>Batas Cakupan</h4><p>Sintesis konseptual seluruh Buku 20. Rujukan: Heywood (2018), bab 11; Pulkrabek (2014), bab 9.</p>
  <h4>Keterkaitan</h4><p>Menyintesis seluruh Bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kendali emisi hanyalah urusan knalpot belakang tanpa hubungan ke sistem bahan bakar dan pendingin.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan ringkas strategi emisi bensin vs diesel modern</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta visual/tabular singkat perbedaan arsitektur kendali polutan kedua siklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat langsung menjelaskan alasan knalpot diesel modern jauh lebih kompleks daripada bensin.</p>
  <h4>Poin bahasan</h4><p>Bensin (PFI/GDI): $\lambda = 1{,}00$ + <em>close-coupled TWC</em> (+ <em>GPF</em> untuk GDI PN Euro 6/7) + EVAP; Diesel (CI): campuran kurus $\lambda > 1$ + EGR dingin + DOC + DPF (PM/PN) + SCR/AdBlue (NOx).</p>
  <h4>Definisi &amp; notasi</h4><p>Akar perbedaan tunggal: kehadiran <strong>oksigen bebas berlebih</strong> pada gas buang diesel.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tabel perbandingan ini untuk menghindari kesalahan mencampur komponen antar-siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Meski sama-sama memenuhi Euro 6d (<code>CO, NOx, PM, PN</code>), mobil bensin cukup memakai <code>TWC (+ GPF)</code>, sedangkan mobil diesel memerlukan rangkaian <code>DOC + DPF + SCR + tangki AdBlue</code>. Latihan: sebutkan alasan utama mesin diesel modern tidak dapat memakai TWC untuk menghapus NOx.</p>
  <h4>Batas Cakupan</h4><p>Detail DPF dan SCR berada di Buku 21. Rujukan: Heywood (2018), bab 11; Reg. (EU) 2024/1257.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi langsung menuju Buku 21.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gas buang diesel tidak membutuhkan katalis oksidasi maupun filter partikulat.</p>
  </details>

  <details>
  <summary><h3>C. Perkembangan terkini regulasi 2024–2027 sebagai penanda konteks</h3></summary>
  <p><strong>Catatan:</strong> Merangkum tonggak jadwal aktif regulasi Indonesia dan Eropa yang perlu diingat pembaca.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memiliki garis waktu regulasi yang akurat dan bebas data kedaluwarsa.</p>
  <h4>Poin bahasan</h4><p>Indonesia: <strong>Permen LHK P.20/2017</strong> (Euro 4, BBM sulfur $\le 50\,\text{ppm}$); Eropa: <strong>Euro 6d</strong> (RDE2 sejak Jan 2022); <strong>Euro 7 (<code>EU 2024/1257</code>)</strong>: M1/N1 tipe baru <strong>29 Nov 2026</strong>, semua baru <strong>29 Nov 2027</strong>; kendaraan berat <strong>29 Mei 2028 / 2029</strong>.</p>
  <h4>Definisi &amp; notasi</h4><p>Semua tonggak tanggal dan dokumen hukum di atas telah diverifikasi terhadap sumber primer resmi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Selalu verifikasi pembaruan aturan lokal terkini apabila merencanakan homologasi kendaraan baru di masa mendatang.</p>
  <h4>Contoh &amp; latihan</h4><p>Tahun 2026–2027 menjadi fase transisi bersejarah di Eropa dengan dimulainya penerapan Euro 7 (<code>OBM</code>, <code>PN > 10 nm</code>, emisi rem/ban, dan durabilitas baterai EV/PHEV). Latihan: sebutkan tahun berlakunya Euro 7 untuk seluruh mobil penumpang baru di Uni Eropa.</p>
  <h4>Batas Cakupan</h4><p>Rujukan regulasi dapat berubah oleh amandemen di masa mendatang. Sumber: Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (2017); Regulation (EU) 2024/1257 (EUR-Lex, 2024).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan rangkuman jadwal implementasi regulasi kembali ke Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengutip batas Euro 7 versi proposal awal 2022 sebagai aturan final.</p>
  </details>

  <details>
  <summary><h3>D. Daftar rujukan utama terverifikasi Buku 20</h3></summary>
  <p><strong>Catatan:</strong> Menghimpun sumber akademik dan dokumen hukum resmi yang menopang seluruh 18 bab buku ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menelusuri langsung setiap klaim teknis dan angka regulasi ke sumber aslinya.</p>
  <h4>Poin bahasan</h4><p>1) Heywood (2018, ed. ke-2, ISBN <code>978-1-260-11610-6</code>, Bab 11); 2) Pulkrabek (2014, ed. ke-2, ISBN <code>978-1-292-02729-6</code>, Bab 9); 3) Ferguson & Kirkpatrick (2015, ed. ke-3, ISBN <code>978-1-118-53331-4</code>, Bab 7); 4) Permen LHK No. P.20/MENLHK/SETJEN/KUM.1/3/2017 (Euro 4 Indonesia); 5) Regulation (EU) 2024/1257 (Euro 7, EUR-Lex). Rujukan sekunder perbandingan Euro 6 juga mencantumkan AECC (2020) dan panduan ringkas Crown Oil.</p>
  <h4>Definisi &amp; notasi</h4><p>Tidak ada sumber spekulatif maupun angka tanpa rujukan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan bab terkait di Heywood (2018) untuk pendalaman kinetika termal NOx dan mekanisme celah piston HC.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memverifikasi ulang batas BBM Euro 4 Indonesia, periksa langsung Pasal 3 ayat (2) Permen LHK P.20/2017 (<code>RON ≥ 91</code>, <code>CN ≥ 51</code>, sulfur <code>≤ 50 ppm</code>). Latihan: sebutkan nomor regulasi resmi Uni Eropa untuk standar Euro 7.</p>
  <h4>Batas Cakupan</h4><p>Bukan bibliografi kimia katalisis riset tingkat doktoral. Rujukan: Heywood (2018); Permen LHK P.20/2017; Reg. (EU) 2024/1257.</p>
  <h4>Keterkaitan</h4><p>Konsisten dengan header berkas dan seluruh 92 subbab.</p>
  <h4>Kesalahan umum</h4><p>Menyertakan angka batas emisi dari blog tak resmi tanpa mencantumkan dokumen regulasi induknya.</p>
  </details>

  <details>
  <summary><h3>E. Peta transisi menuju Buku 21 (DPF/SCR) dan Buku 24 (Elektrifikasi & Armada)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan jalur belajar lanjutan dalam rumpun Motor Bakar dan Pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui kesinambungan kurikulum antara pengendalian emisi dasar, <em>aftertreatment</em> diesel berat, dan dekarbonisasi armada.</p>
  <h4>Poin bahasan</h4><p><strong>Buku 21</strong>: pendalaman DPF (filtrasi, sensor $\Delta p$, regenerasi pasif/aktif) dan SCR (injeksi urea/AdBlue, katalis reduksi, <em>ammonia slip</em>); <strong>Buku 22</strong>: <em>engine management</em> ECU & pemetaan sensor; <strong>Buku 24</strong>: <em>downsizing</em>, elektrifikasi, dan strategi penurunan $\text{CO}_2$ armada.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemisahan batas cakupan antar-buku mencegah duplikasi dan menjaga kedalaman tiap buku tetap fokus.</p>
  <h4>Rumus &amp; prosedur</h4><p>Lanjutkan ke Buku 21 bila fokus Anda pada mesin diesel modern, atau ke Buku 24 bila fokus pada transisi energi dan armada rendah karbon.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah menuntaskan Buku 20, Anda siap memahami mengapa regenerasi DPF memerlukan peningkatan suhu gas buang hingga $> 600\,{}^\circ\text{C}$ pada Buku 21. Latihan: sebutkan satu perbedaan utama tujuan regulasi polutan lokal (Buku 20) vs emisi gas rumah kaca armada (Buku 24).</p>
  <h4>Batas Cakupan</h4><p>Menutup seluruh rangkaian 18 bab Blueprint Buku 20. Rujukan: Heywood (2018); Pulkrabek (2014); Ferguson & Kirkpatrick (2015); Permen LHK P.20/2017; Reg. (EU) 2024/1257.</p>
  <h4>Keterkaitan</h4><p>Jembatan resmi antar-buku rumpun Motor Bakar dan Pembakaran.</p>
  <h4>Kesalahan umum</h4><p>Mencari panduan teknis perbaikan modul pompa urea AdBlue di dalam Buku 20.</p>
  </details>

</details>

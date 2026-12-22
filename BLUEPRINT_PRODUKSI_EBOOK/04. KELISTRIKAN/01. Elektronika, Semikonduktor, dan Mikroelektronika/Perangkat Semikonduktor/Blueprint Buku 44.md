<h1>IGBT: Hybrid MOSFET-BJT untuk Daya</h1>

<h2>Daftar Bab Buku 44</h2>

<p><strong>Batas Cakupan:</strong> IGBT structure (MOSFET gate + BJT drift); tegangan &gt;600 V; arus &gt;10 A; aplikasi inverter dan motor drive; switching speed. TIDAK membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

<p><strong>Sumber Utama:</strong> <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5</a>.</p>

<details>
<summary><h2>Bab 1: Kedudukan IGBT di Spektrum Sakelar Daya</h2></summary>

<p><em>Konteks bab:</em> Bab pembuka memetakan posisi Insulated Gate Bipolar Transistor (IGBT) diskrit kelas 600–1200 V dan arus di atas 10 A di antara MOSFET daya dan BJT daya, dengan penegasan batas terhadap topik kemasan modul IGBT.</p>

  <details>
  <summary><h3>A. Mengapa IGBT menggabungkan gerbang MOSFET dan jalur arus BJT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perangkat diskrit kemasan tunggal TO-247; bukan kemasan modul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan motivasi fisik lahirnya IGBT untuk mengatasi lonjakan R_DS(on) MOSFET tegangan tinggi dan kebutuhan arus basis besar BJT daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rugi konduksi MOSFET tumbuh seiring pangkat tinggi terhadap tegangan tembus BV</li>
<li>Kelemahan BJT daya pada kebutuhan arus basis kontinu dan penyimpanan muatan</li>
<li>Konsep kendali tegangan V_GE berimpedansi tinggi di masukan dengan konduksi bipolar di keluaran</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IGBT adalah sakelar semikonduktor tiga terminal (Gate, Collector, Emitter) yang memakai kanal MOS sebagai penggerak tegangan sekaligus injeksi pembawa minoritas bipolar di daerah drift bertegangan tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi tegangan bus DC dan arus beban RMS aplikasi.</li><li>Bandingkan rugi konduksi unipolar (I^2 × R_DS(on)) dengan bipolar (I × V_CE(sat)).</li><li>Verifikasi apakah kendali gerbang berdaya rendah menjadi syarat desain.</li><li>Pastikan frekuensi kerja berada di pita efisien IGBT (umumnya ≤50 kHz untuk hard-switching).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sakelar 600 V melewatkan arus 40 A kontinu. Jika memakai IGBT FGH40N60SMD dengan V_CE(sat) tipikal 1,9 V (25 °C), berapa rugi konduksi sesaatnya? Bandingkan dengan MOSFET hipotetis ber-R_DS(on) = 150 mΩ. [Jawaban: P_IGBT = 40 A × 1,9 V = 76 W; P_MOS = 40^2 × 0,15 Ω = 240 W (lebih dari 3× lebih besar).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan arsitektur untuk Bab 2 dan perbandingan teknologi di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap IGBT selalu lebih baik daripada MOSFET pada tegangan rendah 48–100 V.</p>

  </details>

  <details>
  <summary><h3>B. Kelas tegangan ›600 V dan arus ›10 A pada aplikasi industri</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan dibatasi pada perangkat diskrit kelas 600 V, 650 V, dan 1200 V.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan hubungan tegangan jala-jala AC 230 V/400 V ke pemilihan kelas tegangan IGBT diskrit beserta arus nominal T_C = 100 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan bus DC dari penyearah 230 V AC (~325 V DC) hingga PFC (~400 V DC) cocok dengan kelas 600–650 V</li>
<li>Tegangan bus DC dari sistem tiga-fasa 400 V AC (~565–650 V DC) membutuhkan kelas 1200 V</li>
<li>Perbedaan arus I_C pada T_C = 25 °C versus T_C = 100 °C</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rating arus nominal IGBT diskrit seperti IKW40N65ES5 (650 V, 40 A) atau IKW25N120T2 (1200 V, 25 A pada T_C = 100 °C) selalu harus dibaca bersama suhu casing acuan dan batas T_vjmax.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung puncak tegangan bus DC: V_DC = √2 × V_LL(rms).</li><li>Tambahkan margin 10–20% untuk fluktuasi jala-jala dan 20–30% untuk overshoot pensaklaran.</li><li>Pilih kelas 650 V untuk bus ≤400 V DC dan kelas 1200 V untuk bus 600–800 V DC.</li><li>Gunakan nilai I_C pada T_C = 100 °C sebagai acuan desain termal realistis.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Inverter tiga-fasa menerima suplai 400 V AC (line-to-line). Berapa tegangan bus DC nominal tanpa beban dan apakah STGW30NC60VD (600 V) aman dipakai? [Jawaban: V_DC = 400 × √2 ≈ 565,7 V; STGW30NC60VD (600 V) tidak aman karena margin hanya ~34 V (&lt;6%), sehingga wajib naik ke kelas 1200 V seperti IKW25N120T2.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada analisis derating tegangan di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang arus kerja kontinu langsung berdasarkan angka I_C pada T_C = 25 °C.</p>

  </details>

  <details>
  <summary><h3>C. Peran simbol, terminal G-C-E, dan konvensi arus</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas skema pinout modul multi-chip berpendingin baseplate.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca simbol skematik IGBT standar, fungsi tiap terminal, dan polaritas tegangan operasional normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Terminal Gate (G) terisolasi oksida SiO2 dari kanal dan emitor</li>
<li>Collector (C) bertindak sebagai sisi anoda injeksi hole pada IGBT kanal-N</li>
<li>Emitter (E) menjadi titik acuan kendali V_GE dan jalur arus utama</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Simbol IGBT menggabungkan gerbang terisolasi mirip MOSFET dengan panah emitor mirip BJT; pada IGBT diskrit dengan dioda terintegrasi (DuoPack/co-packed), dioda antiparalel tergambar sejajar C-E dengan katoda di C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi urutan kaki standar TO-247 (umumnya 1: Gate, 2: Collector/Tab, 3: Emitter).</li><li>Pastikan tegangan penggerak V_GE diukur antara G dan E, bukan G terhadap ground daya jauh.</li><li>Catat batas absolut V_GE = ±20 V pada FGH40N60SMD dan STGW30NC60VD.</li><li>Arah arus maju positif masuk ke C dan keluar melalui E.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada STGW30NC60VD, berapa arus bocor maksimum I_GES pada V_GE = ±20 V? Apakah driver gerbang harus memasok arus DC besar saat steady-state ON? [Jawaban: I_GES = ±100 nA maks, sehingga arus DC steady-state dari driver sangat kecil dan daya driver didominasi oleh pengisian muatan Q_g saat transisi.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perancangan driver gerbang pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan penamaan Collector-Emitter IGBT dengan Drain-Source MOSFET sehingga keliru membaca arah dioda antiparalel.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan IGBT dengan dioda internal vs tanpa dioda internal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan varian diskrit TO-247 co-packed vs single IGBT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan kapan wajib memilih IGBT co-packed dengan dioda antiparalel (DuoPack) dan kapan memakai IGBT tanpa dioda internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Varian tanpa dioda internal seperti IGW50N65H5 cocok untuk boost PFC atau sakelar searah</li>
<li>Varian co-packed seperti IKW40N65ES5 dan STGW30NC60VD siap dipakai pada jembatan inverter induktif</li>
<li>Beda rugi pemulihan balik dioda eksternal khusus (misal SiC Schottky) vs dioda silikon bawaan</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IGBT tidak memiliki body diode intrinsik seperti MOSFET daya; tanpa dioda antiparalel, arus balik induktif tidak memiliki lintasan aman dan dapat menyebabkan tembus balik destruktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah topologi memerlukan aliran arus dua arah (jembatan-H, inverter 3-fasa).</li><li>Jika ya, pilih IGBT co-packed (RAPID 1 pada IKW40N65ES5, UltraFAST pada STGW30NC60VD) atau tambahkan dioda eksternal.</li><li>Jika tidak (seperti PFC boost searah), pertimbangkan IGW50N65H5 agar area chip optimal.</li><li>Verifikasi rating arus I_F dan T_vjmax dioda terintegrasi agar seimbang dengan IGBT.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada STGW30NC60VD, I_C pada T_C = 25 °C adalah 80 A sedangkan arus RMS dioda internal I_F = 30 A. Berapa rasio kemampuan arus kontinu IGBT (T_C = 100 °C) terhadap I_F dioda? [Jawaban: I_C(100 °C) = 40 A dibanding I_F = 30 A (rasio 4:3); desainer wajib memastikan arus freewheeling tidak melebihi batas termal dioda.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dijelaskan lebih rinci pada Bab 12 tentang dioda antiparalel.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang IGBT tanpa dioda internal pada inverter motor induktif sehingga memicu tegangan balik merusak.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan enam perangkat referensi diskrit untuk buku ini</h3></summary>
  <p><strong>Catatan:</strong> Semua perangkat referensi berupa paket diskrit TO-247; modul tidak dibahas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan baseline numerik dari enam datasheet primer agar seluruh perhitungan di Bab 2–20 konsisten dan dapat diverifikasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kelas 600–650 V: FGH40N60SMD (600 V/40 A), STGW30NC60VD (600 V/40 A), IKW40N65ES5 (650 V/40 A), IGW50N65H5 (650 V/50 A)</li>
<li>Kelas 1200 V: IKW25N120T2 (1200 V/25 A) dan IKW15N120H3 (1200 V/15 A)</li>
<li>Rentang suhu sambungan maksimum 150 °C (STGW30NC60VD) hingga 175 °C (seri Infineon &amp; FGH40N60SMD)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Enam perangkat referensi dipilih mewakili spektrum aplikasi nyata: soft/hard-switching 650 V, Field Stop 600 V, PowerMESH cepat 600 V, dan TrenchStop 1200 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat parameter statis: V_CES, I_C, V_CE(sat), dan V_GE(th).</li><li>Catat parameter dinamis: C_ies/C_oes/C_rss, t_d(on), t_r, t_d(off), t_f, E_on, dan E_off.</li><li>Catat parameter termal: R_thJC, R_thJA, P_tot, dan T_vjmax.</li><li>Catat parameter ketahanan: t_SC (10 µs) dan I_CL/I_CP.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Di antara FGH40N60SMD (T_Jmax = 175 °C, R_θJC = 0,43 °C/W) dan STGW30NC60VD (T_Jmax = 150 °C, R_θJC = 0,5 °C/W), mana yang memiliki batas disipasi teoretis lebih besar pada T_C = 100 °C? [Jawaban: FGH40N60SMD: (175-100)/0,43 = 174,4 W (sesuai datasheet 174 W); STGW30NC60VD: (150-100)/0,5 = 100 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh enam datasheet ini menjadi acuan numerik Bab 2 sampai Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur angka V_CE(sat) pada 25 °C dari satu perangkat dengan rugi E_off pada 175 °C dari perangkat lain.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Arsitektur Fisik IGBT: Gerbang MOSFET dan Daerah Drift BJT</h2></summary>

<p><em>Konteks bab:</em> Mengurai struktur penampang vertikal empat lapis (p+-n--p-n+) IGBT, rangkaian ekuivalen MOSFET-BJT, dan terbentuknya struktur thyristor parasitik.</p>

  <details>
  <summary><h3>A. Lapisan vertikal p+-n--p-n+ dari kolektor ke emitor</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas tata letak DBC dan wirebond pada modul IGBT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggambar ulang struktur sel vertikal IGBT dan menjelaskan peran setiap lapisan dopan terhadap penahanan tegangan serta konduksi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Substrat p+ (collector) bertindak sebagai injektor hole ke daerah drift</li>
<li>Daerah drift n- lebar dan berdoping ringan menahan tegangan blok V_CES tinggi</li>
<li>Sumur p-body dan sumber n+ membentuk kanal MOS terbalik di dekat gerbang</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan mendasar IGBT dibanding MOSFET vertikal adalah penambahan lapisan p+ di sisi kolektor menggantikan substrat n+, yang mengubah mekanisme konduksi dari unipolar menjadi bipolar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Urutkan lapisan dari bawah ke atas: Collector metal → p+ → (buffer/field-stop n) → n- drift → p-body → n+ emitter.</li><li>Identifikasi sambungan J1 (p+ / n-), J2 (n- / p-body), dan J3 (p-body / n+).</li><li>Saat blok maju (V_CE &gt; 0, V_GE = 0), sambungan J2 mengalami bias balik dan menahan seluruh tegangan.</li><li>Saat ON (V_GE &gt; V_GE(th)), kanal n terbentuk di permukaan p-body mengalirkan elektron ke n-.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kondisi blocking maju dengan V_CE = 600 V dan V_GE = 0 V, sambungan PN mana yang menahan hampir seluruh beda potensial tersebut? [Jawaban: Sambungan J2 antara daerah drift n- dan p-body, karena J2 terbias balik.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar untuk memahami perbedaan PT, NPT, dan Field-Stop pada Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira lapisan p+ kolektor hanya menambah resistansi seri tanpa menyuntikkan pembawa minoritas.</p>

  </details>

  <details>
  <summary><h3>B. Rangkaian ekuivalen MOSFET penggerak + BJT PNP utama</h3></summary>
  <p><strong>Catatan:</strong> Model disederhanakan untuk analisis tingkat perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan bagaimana arus kanal MOSFET bertindak sebagai arus basis bagi transistor PNP internal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Drain MOSFET internal terhubung langsung ke basis BJT PNP internal</li>
<li>Arus total kolektor I_C = I_MOS + I_BJT</li>
<li>Faktor penguatan arus α_PNP menentukan porsi injeksi hole</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam model dua-transistor sederhana, MOSFET kecil hanya menyediakan arus picu elektron menuju basis PNP lebar, sedangkan PNP menyalurkan sebagian besar arus beban utama melalui daerah drift termodulasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus kanal elektron: I_e = I_MOS = (1 - α_PNP) × I_C.</li><li>Hitung arus hole bipolar: I_h = I_BJT = α_PNP × I_C.</li><li>Tegangan jatuh total: V_CE(sat) ≈ V_J1(on) + V_drift + V_MOS.</li><li>Perhatikan bahwa komponen V_J1(on) (~0,7 V) menyebabkan kurva I_C-V_CE memiliki tegangan lutut awal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah IGBT bekerja pada I_C = 40 A dengan penguatan arus efektif α_PNP = 0,4, berapa besar arus elektron melalui kanal MOS dan arus hole melalui jalur PNP? [Jawaban: I_e = (1 - 0,4) × 40 A = 24 A; I_h = 0,4 × 40 A = 16 A.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan asal tegangan lutut V_CE(sat) yang dibahas di Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan I_C pada IGBT dimulai dari 0 V seperti resistor murni pada MOSFET.</p>

  </details>

  <details>
  <summary><h3>C. Kanal inversi MOS dan pembentukan arus elektron</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kendali gerbang positif hingga saturasi kanal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan ambang tegangan V_GE(th) dan mengapa IGBT biasanya digerakkan pada V_GE = +15 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_GE &gt; V_GE(th) membentuk lapisan inversi elektron di sepanjang p-body di bawah oksida gerbang</li>
<li>Rentang V_GE(th) tipikal lebih tinggi dari MOSFET logika: FGH40N60SMD 3,5–6,0 V; STGW30NC60VD 3,75–5,75 V</li>
<li>Menggerakkan gerbang pada +15 V memastikan resistansi kanal MOS sangat kecil</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan MOSFET logic-level (V_GS = 4,5–5 V), IGBT daya memerlukan V_GE ≈ 15 V agar tidak terjebak di daerah aktif dengan V_CE(sat) tinggi dan rugi panas berlebihan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan V_GE(th) maksimum (misal 6,0 V pada FGH40N60SMD) dengan tegangan driver.</li><li>Berikan overdrive memadai (V_GE = 15 V) agar transkonduktansi dan arus saturasi optimal.</li><li>Batasi V_GE di bawah batas absolut ±20 V (pasang TVS atau clamp jika perlu).</li><li>Perhatikan penurunan V_GE(th) saat suhu sambungan meningkat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada FGH40N60SMD dengan V_GE(th) maks 6,0 V (25 °C), berapa overdrive tegangan gerbang jika driver memberi V_GE = 15 V? Apakah aman menggerakkannya hanya dengan sinyal 5 V? [Jawaban: Overdrive pada 15 V = 15 - 6,0 = 9,0 V. Menggerakkan dengan 5 V sangat tidak aman karena berada di bawah V_GE(th) maksimum 6,0 V sehingga IGBT bisa gagal menyala penuh.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung diterapkan dalam perancangan driver gerbang pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji atau mengoperasikan IGBT daya dengan sinyal PWM 3,3 V atau 5 V langsung dari mikrokontroler.</p>

  </details>

  <details>
  <summary><h3>D. Struktur thyristor parasitik (PNPN) dan jalur resistansi R_b</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pengujian kualifikasi destruktif tingkat modul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengidentifikasi keberadaan transistor NPN parasitik yang membentuk struktur SCR bersama PNP utama.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>NPN parasitik dibentuk oleh n+ (emitter), p-body (base), dan n- (collector)</li>
<li>Arus hole yang melintas di bawah n+ menuju kontak emitor melewati resistansi lateral p-body (R_b)</li>
<li>Jika jatuh tegangan I_h × R_b melampaui ~0,7 V, NPN parasitik aktif dan mengunci (latch-up)</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur empat lapis p+-n--p-n+ secara inheren memuat SCR parasitik; bila kondisi latch-up tercapai, gerbang MOSFET kehilangan kendali penuh dan arus hanya bisa diputus oleh proteksi luar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi komponen p-body R_b sebagai titik rawan pemicu latch-up.</li><li>Pastikan arus puncak kerja selalu di bawah rating latching current I_CL.</li><li>Hindari transien dV/dt atau suhu sambungan berlebihan yang menaikkan R_b.</li><li>Gunakan nilai R_G cukup besar saat turn-off agar laju perubahan tegangan terkendali.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika resistansi lateral p-body efektif R_b = 0,005 Ω dan batas aktivasi sambungan BE NPN adalah 0,7 V, berapa arus hole lateral teoretis yang mulai memicu latch-up? [Jawaban: I_h ≈ 0,7 V / 0,005 Ω = 140 A.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke bahasan ketahanan I_CL dan hubung singkat pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gerbang IGBT mampu mematikan perangkat yang sudah mengalami latch-up statis.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan struktur planar gate vs trench gate</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada dampak listrik terhadap kerapatan arus dan V_CE(sat).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan geometri gerbang planar klasik dan gerbang parit (trench) seperti seri TRENCHSTOP 5.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Struktur planar memiliki daerah JFET di antara sumur p-body yang menambah hambatan kanal</li>
<li>Struktur trench menggali gerbang vertikal menembus p-body, menghilangkan efek JFET</li>
<li>Trench menghasilkan kerapatan arus lebih tinggi dan V_CE(sat) lebih rendah (contoh: IKW40N65ES5 1,35 V)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan gerbang trench memungkinkan pengurangan jarak antar-sel secara drastis sehingga resistansi kanal menurun tajam dan distribusi pembawa muatan dekat emitor meningkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Amati nilai V_CE(sat) tipikal pada arus nominal di datasheet.</li><li>Bandingkan IKW40N65ES5 (TRENCHSTOP 5: 1,35 V @ 40 A) dengan FGH40N60SMD (Field Stop: 1,9 V @ 40 A).</li><li>Periksa rasio kapasitansi C_ies dan C_res yang memengaruhi kebutuhan muatan gerbang.</li><li>Evaluasi apakah prioritas desain lebih berat ke konduksi rendah atau kesederhanaan driver.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada arus DC 40 A, berapa selisih rugi konduksi antara IKW40N65ES5 (V_CE(sat) = 1,35 V) dan FGH40N60SMD (V_CE(sat) = 1,9 V)? [Jawaban: P_IKW = 40 × 1,35 = 54 W; P_FGH = 40 × 1,9 = 76 W; selisih penghematan konduksi sebesar 22 W per sakelar.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani pembahasan generasi PT/NPT/Field-Stop di Bab 3.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan trench IGBT selalu memiliki arus hubung singkat lebih rendah tanpa memeriksa nilai t_SC.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Evolusi Teknologi: Punch-Through (PT), Non-Punch-Through (NPT), dan Field-Stop/Trench</h2></summary>

<p><em>Konteks bab:</em> Membandingkan tiga arsitektur profil doping utama IGBT kelas 600–1200 V dan dampaknya pada tegangan tembus, rugi konduksi, tail current, dan koefisien temperatur.</p>

  <details>
  <summary><h3>A. Arsitektur Punch-Through (PT) dan lapisan buffer n+</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan untuk pemahaman pemilihan perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan ciri medan listrik trapesium pada IGBT PT dan alasan penggunaan lapisan buffer n+.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Memiliki lapisan buffer n+ di antara substrat p+ dan daerah drift n-</li>
<li>Profil medan listrik berbentuk trapesium sehingga tebal drift n- bisa lebih tipis</li>
<li>Umumnya memiliki koefisien temperatur V_CE(sat) negatif di arus menengah</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IGBT PT memakai teknik kontrol umur pembawa (lifetime killing) di daerah drift agar cepat mati, namun konsekuensinya efisiensi menurun bila tidak dirancang hati-hati dan sulit diparalelkan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cek apakah V_CE(sat) naik atau turun saat suhu naik pada arus nominal.</li><li>Perhatikan kurva medan listrik: puncak E di J2 menurun landai lalu terpotong cepat di buffer n+.</li><li>Catat trade-off antara kecepatan turn-off dan kenaikan V_CE(sat) akibat lifetime killing.</li><li>Hindari memparalelkan IGBT PT berkoefisien negatif tanpa pemilahan dan resistansi emitor.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada STGW30NC60VD (20 A), V_CE(sat) tercatat 1,8 V pada T_J = 25 °C dan turun menjadi 1,7 V pada T_J = 125 °C. Apakah ini menguntungkan untuk operasi paralel langsung di arus 20 A? [Jawaban: Tidak, karena koefisien temperatur negatif pada 20 A (-0,1 V per 100 °C) menyebabkan unit yang lebih panas menarik arus lebih besar (current hogging).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar evaluasi paralelisasi perangkat di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan dua IGBT PT secara paralel langsung tanpa memeriksa tanda koefisien temperatur V_CE(sat) pada arus kerja.</p>

  </details>

  <details>
  <summary><h3>B. Arsitektur Non-Punch-Through (NPT) dan medan listrik segitiga</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada sifat listrik dan keandalan suhu tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguraikan struktur NPT berbasis wafer tipis tanpa lapisan buffer n+ serta sifat ruggedness hubung singkatnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Medan listrik berbentuk segitiga berhenti di dalam daerah drift n- sebelum mencapai p+</li>
<li>Injeksi hole kolektor dikendalikan oleh desain substrat p+ tipis, bukan lifetime killing</li>
<li>Koefisien temperatur V_CE(sat) positif sehingga sangat stabil untuk operasi paralel</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Struktur NPT menghasilkan tegangan jenuh sedikit lebih tinggi dibanding PT untuk tebal wafer yang sama, tetapi menawarkan ketahanan hubung singkat tangguh dan tail current yang lebih rendah terhadap perubahan suhu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah medan listrik mencapai nol sebelum batas p+.</li><li>Evaluasi keuntungan koefisien temperatur positif pada suhu kerja 100–150 °C.</li><li>Amati kestabilan waktu hubung singkat t_SC (tipikal 10 µs).</li><li>Bandingkan E_off NPT dengan PT pada suhu 125–150 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IGBT memiliki daerah drift dengan panjang W = 120 µm dan medan listrik puncak E_max = 2 × 10^5 V/cm (profil segitiga NPT). Berapa tegangan blok teoretisnya? [Jawaban: V_BR = 0,5 × E_max × W = 0,5 × (2 × 10^5 V/cm) × (0,012 cm) = 1200 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan pada pemahaman profil medan listrik tegangan 1200 V di Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka medan listrik pada NPT harus dipotong oleh buffer n+ tambahan.</p>

  </details>

  <details>
  <summary><h3>C. Teknologi Field-Stop / TrenchStop sebagai gabungan keunggulan PT dan NPT</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perangkat diskrit generasi modern 600–1200 V.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana lapisan field-stop tipis berdoping rendah memungkinkan drift lebih tipis tanpa lifetime killing berat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Menggabungkan medan listrik trapesium (drift tipis, V_CE(sat) rendah) dengan kolektor p+ tipis</li>
<li>Mengurangi tail current dan menjaga koefisien temperatur V_CE(sat) positif</li>
<li>Contoh nyata: FGH40N60SMD (Field Stop 2), IKW40N65ES5 (TRENCHSTOP 5), IKW25N120T2 (TrenchStop 2)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teknologi Field-Stop (juga disebut Soft-Punch-Through) memanfaatkan lapisan n tipis di depan p+ untuk menghentikan medan listrik sehingga ketebalan wafer bisa dikurangi sekitar 30% dibanding NPT pada rating 1200 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi kurva medan listrik trapesium dengan ekor tipis di lapisan field-stop.</li><li>Verifikasi V_CE(sat) naik saat suhu meningkat: FGH40N60SMD naik dari 1,9 V (25 °C) ke 2,1 V (175 °C).</li><li>Evaluasi penurunan energi E_off berkat volume drift yang lebih kecil.</li><li>Pastikan rating T_vjmax = 175 °C dimanfaatkan dengan margin keamanan termal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada FGH40N60SMD (Field Stop 2), V_CE(sat) tipikal pada I_C = 40 A adalah 1,9 V (25 °C) dan 2,1 V (175 °C). Hitung persentase kenaikan tegangan jenuh dan koefisien temperatur rata-ratanya! [Jawaban: Kenaikan = +0,2 V (+10,5%); koefisien = +0,2 V / 150 °C ≈ +1,33 mV/°C (positif, ramah paralel).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk perbandingan kinerja dinamis di Bab 9 dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap Field-Stop adalah nama lain dari lifetime killing kimiawi.</p>

  </details>

  <details>
  <summary><h3>D. Trade-off fundamental antara V_CE(sat) dan energi turn-off E_off</h3></summary>
  <p><strong>Catatan:</strong> Tanpa membahas rekayasa paket modul multi-die.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kurva kompromi teknologi untuk memilih seri high-speed vs low-V_CE(sat).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Lebih banyak pembawa minoritas menurunkan V_CE(sat) tetapi memperlama pemadaman (E_off naik)</li>
<li>Seri High-Speed (H3, H5, S5) mengorbankan sedikit V_CE(sat) demi E_off kecil</li>
<li>Seri frekuensi rendah (motor drive ≤8 kHz) memprioritaskan V_CE(sat) rendah</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pabrikan IGBT membagi lini produk ke dalam seri optimal konduksi (T2/L) dan seri optimal kecepatan (H3/H5/S5) dengan menggeser efisiensi injeksi kolektor dan ketebalan drift.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan frekuensi switching target aplikasi (misal 4 kHz vs 20 kHz vs 40 kHz).</li><li>Bandingkan porsi rugi konduksi dan rugi switching pada masing-masing frekuensi.</li><li>Pilih seri S5/H5/SMD untuk inverter ≥20 kHz dan seri T2 untuk motor drive frekuensi rendah.</li><li>Ulangi evaluasi pada suhu operasi tinggi (125–150 °C), bukan hanya 25 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua IGBT memiliki pilihan desain: A (P_cond = 30 W, E_ts = 2,0 mJ) dan B (P_cond = 45 W, E_ts = 0,8 mJ). Pada frekuensi switching berapa rugi total keduanya tepat sama? [Jawaban: 30 + 0,002×f = 45 + 0,0008×f → 0,0012×f = 15 → f = 12.500 Hz (12,5 kHz). Di atas 12,5 kHz, pilih B.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diperhitungkan secara detail dalam anggaran daya total Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih IGBT hanya berdasarkan angka V_CE(sat) terendah untuk inverter frekuensi tinggi 30–50 kHz.</p>

  </details>

  <details>
  <summary><h3>E. Kriteria membaca kode seri pabrikan untuk diskrit 600–1200 V</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup kode modul industri (FF/FP/FS).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menafsirkan akhiran huruf kode komponen Infineon, onsemi, dan STMicroelectronics agar tidak salah memilih varian.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Infineon: IKW = IGBT + diode TO-247; IGW = IGBT tanpa diode TO-247; T2 = TrenchStop 2; H3/H5/ES5 = High-Speed</li>
<li>onsemi: FGH40N60SMD = 600 V, 40 A, Field Stop 2 TO-247</li>
<li>STMicroelectronics: STGW30NC60VD = 600 V, TO-247, V = very fast, D = dengan dioda</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Membaca kode seri secara tepat mencegah kesalahan fatal seperti memasang IGBT tanpa dioda (IGW) ke jembatan inverter induktif atau salah memilih kelas tegangan 600 V untuk bus 600 V DC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi paket (TO-247 pada W/G).</li><li>Baca angka tegangan (60 = 600 V, 65 = 650 V, 120 = 1200 V).</li><li>Baca angka arus nominal (15, 25, 30, 40, 50 A).</li><li>Verifikasi keberadaan dioda antiparalel internal (akhiran D atau awalan IKW).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika Anda membutuhkan IGBT 650 V, 50 A tanpa dioda antiparalel internal untuk tahap boost PFC, kode mana di antara IKW40N65ES5 dan IGW50N65H5 yang sesuai? [Jawaban: IGW50N65H5 (awalan IGW menandakan tidak ada dioda internal, 650 V, 50 A, HighSpeed 5).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi peta referensi komponen dari Bab 1.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap semua varian TO-247 berkode 650 V otomatis dilengkapi dioda antiparalel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Mekanisme Modulasi Konduktivitas dan Pembawa Minoritas</h2></summary>

<p><em>Konteks bab:</em> Menjelaskan fisika pengurangan resistansi daerah drift n- hingga puluhan kali lipat saat IGBT aktif melalui injeksi plasma elektron-hole.</p>

  <details>
  <summary><h3>A. Pembentukan plasma elektron-hole di daerah drift n-</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan semikonduktor aplikatif untuk desainer rangkaian.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana injeksi hole dari kolektor p+ memicu akumulasi elektron seimbang di daerah drift.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketika tegangan J1 melewati ~0,7 V, hole disuntikkan ke n-</li>
<li>Prinsip netralitas muatan menarik elektron dalam jumlah hampir sama dari kanal MOS</li>
<li>Kerapatan pembawa naik 100–1000× melampaui doping awal n- (N_D)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Modulasi konduktivitas terjadi ketika kerapatan pembawa berlebih (Δn ≈ Δp) jauh melebihi doping donor latar N_D, sehingga resistivitas daerah drift turun drastis mendekati logam konduktor lemah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan resistivitas unipolar: ρ_0 = 1 / (q × µ_n × N_D).</li><li>Bandingkan resistivitas termodulasi: ρ_mod ≈ 1 / (q × (µ_n + µ_p) × Δn).</li><li>Catat rasio penurunan jatuh tegangan drift terhadap MOSFET setara.</li><li>Pahami bahwa plasma inilah yang harus dibersihkan saat proses turn-off.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika doping drift N_D = 1 × 10^14 cm^-3 dan injeksi plasma menghasilkan Δn = Δp = 1 × 10^16 cm^-3 (asumsi µ_n ≈ 3×µ_p), sekitar berapa kali lipat konduktivitas drift meningkat? [Jawaban: σ_mod/σ_0 ≈ ((µ_n+µ_p)×Δn)/(µ_n×N_D) ≈ (4/3) × 100 ≈ 133 kali lebih konduktif.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar fisis terjadinya tail current pada Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penurunan V_CE(sat) disebabkan oleh lebar kanal MOS yang jauh lebih besar dibanding MOSFET.</p>

  </details>

  <details>
  <summary><h3>B. Waktu hidup pembawa (carrier lifetime) dan rekombinasi</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas resep proses fabrikasi iradiasi elektron pabrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan parameter umur pembawa minoritas τ terhadap ketebalan efektif plasma dan kecepatan mati IGBT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Umur pembawa τ besar menjaga plasma kuat sehingga V_CE(sat) rendah</li>
<li>Umur pembawa τ kecil mempercepat rekombinasi saat turn-off sehingga tail current pendek</li>
<li>Panjang difusi L_a = √(D_a × τ) menentukan seberapa jauh plasma menyebar di drift</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama kondisi steady-state ON, arus injeksi harus terus menggantikan pembawa yang berekombinasi; saat gerbang dimatikan (I_e → 0), sisa pembawa hanya bisa hilang melalui penyapuan medan listrik dan rekombinasi eksponensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan hubungan L_a = √(D_a × τ) untuk menilai efektivitas modulasi.</li><li>Pastikan L_a sebanding atau sedikit melebihi tebal drift W agar seluruh drift termodulasi.</li><li>Catat efek suhu: τ cenderung naik saat T_J meningkat.</li><li>Kaitkan kenaikan τ dengan melebarnya ekor arus turn-off di suhu 150–175 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika koefisien difusi ambipolar D_a = 16 cm^2/s dan umur pembawa τ = 1,0 µs, hitung panjang difusi L_a dalam mikrometer! [Jawaban: L_a = √(16 × 10^-6) = 4 × 10^-3 cm = 40 µm.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan naiknya E_off FGH40N60SMD dari 0,26 mJ (25 °C) ke 0,60 mJ (175 °C) di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi turn-off IGBT konstan tidak bergantung pada suhu sambungan.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa terdapat tegangan lutut (~0,7–0,9 V) pada kurva I_C-V_CE</h3></summary>
  <p><strong>Catatan:</strong> Analisis tingkat perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memodelkan rugi konduksi IGBT secara akurat memakai tegangan ambang seri V_CE0 dan resistansi kemiringan r_CE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_CE(sat) bukan murni resistif melainkan V_CE0 + I_C × r_CE</li>
<li>V_CE0 berasal dari tegangan hidup sambungan PN (J1) sebesar ~0,7–1,0 V</li>
<li>Kemiringan r_CE merepresentasikan resistansi kanal MOS dan drift termodulasi</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memakai model piecewise-linear (V_CE0 + r_CE × I_C) jauh lebih akurat dibanding mengalikan arus rata-rata dengan satu nilai V_CE(sat) tetap, terutama saat arus berbentuk sinus atau segitiga.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca dua titik kurva I_C-V_CE(sat) dari datasheet pada suhu operasi target.</li><li>Hitung r_CE = (V_2 - V_1) / (I_2 - I_1).</li><li>Hitung V_CE0 = V_1 - r_CE × I_1.</li><li>Gunakan rumus daya konduksi: P_cond = V_CE0 × I_C(avg) + r_CE × I_C(rms)^2.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada STGW30NC60VD (25 °C), V_CE(sat) = 1,8 V @ 20 A dan 2,1 V @ 40 A. Hitung parameter linearisasi r_CE dan V_CE0! [Jawaban: r_CE = (2,1 - 1,8)/(40 - 20) = 0,015 Ω (15 mΩ); V_CE0 = 1,8 - 0,015 × 20 = 1,5 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Rumus ini menjadi inti perhitungan rugi konduksi inverter di Bab 13 dan 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus I_rms^2 × R tanpa memisahkan komponen linear V_CE0 × I_avg.</p>

  </details>

  <details>
  <summary><h3>D. Efek beban induktif terhadap pengosongan plasma saat turn-off</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas rangkaian uji modul daya tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan urutan pembersihan pembawa muatan ketika tegangan V_CE naik ke bus DC sambil arus induktor bertahan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Beban induktif menahan I_C tetap tinggi sampai V_CE melampaui V_DC</li>
<li>Kenaikan V_CE memperlebar daerah deplesi yang menyapu sebagian plasma</li>
<li>Sisa plasma di luar daerah deplesi harus hilang melalui rekombinasi (tail current)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan MOSFET yang langsung mati begitu tegangan gerbang di bawah V_GS(th), pada IGBT kanal MOS menutup arus elektron tetapi lubang (hole) yang sudah terperangkap di drift masih mengalirkan arus ekor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pisahkan fase turunnya arus menjadi dua segmen: jatuh cepat (MOS cut-off) dan ekor lambat (rekombinasi).</li><li>Amati batas waktu pengukuran E_off menurut standar IEC (hingga 2% dari arus nominal).</li><li>Perhatikan kontribusi signifikan arus ekor pada E_off saat V_DC tinggi.</li><li>Minimalkan impedansi jalur balik dan induktansi stray agar tegangan tidak melonjak tajam.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat turn-off pada V_DC = 400 V, tail current awal I_tail = 8 A meluruh linear menuju nol selama t_tail = 200 ns. Berapa energi rugi yang disumbang fase ekor tersebut? [Jawaban: E_tail ≈ 0,5 × V_DC × I_tail × t_tail = 0,5 × 400 × 8 × 200×10^-9 = 0,32 mJ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dikuantifikasi lebih detail pada Bab 9 (Dinamika Turn-Off).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghentikan osiloskop atau integrasi E_off sebelum ekor arus benar-benar meluruh ke 2%.</p>

  </details>

  <details>
  <summary><h3>E. Dampak injeksi hole pada kecepatan vs ketahanan hubung singkat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada batas kerja aman perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghubungkan kepadatan plasma dan doping kolektor dengan arus puncak hubung singkat I_SC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Meningkatkan konduktivitas drift juga menaikkan arus jenuh saat hubung singkat</li>
<li>Semakin kecil area chip untuk arus sama, semakin cepat suhu naik saat t_SC</li>
<li>Standar ketahanan diskrit motor drive seperti IKW25N120T2 dan IKW15N120H3 memberi t_SC = 10 µs</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kondisi hubung singkat, seluruh tegangan bus DC (misal 600 V) jatuh melintasi IGBT sekaligus mengalirkan I_SC beberapa kali arus nominal (misal 52 A pada IKW15N120H3), sehingga disipasi sesaat mencapai puluhan kilowatt.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa spesifikasi I_SC dan t_SC pada suhu awal T_vj = 175 °C.</li><li>Hitung energi hubung singkat maksimum: E_SC = V_CC × I_SC × t_SC.</li><li>Pastikan rangkaian proteksi desaturasi memutus sakelar jauh di bawah 10 µs.</li><li>Perhatikan batas jeda waktu antar-kejadian (≥1,0 s) dan jumlah maksimum (&lt;1000 kali).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada IKW15N120H3 (V_CC = 600 V, I_SC = 52 A, t_SC = 10 µs), berapa daya sesaat dan energi total yang diserap die selama satu kejadian hubung singkat? [Jawaban: P_SC = 600 × 52 = 31,2 kW; E_SC = 31,2 kW × 10 µs = 0,312 J (312 mJ).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada perancangan proteksi desaturasi di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rating t_SC = 10 µs memperbolehkan perangkat dihubung singkat berulang kali pada frekuensi PWM.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Tegangan Tahan V_CES Kelas ›600 V hingga 1200 V dan Margin Derating</h2></summary>

<p><em>Konteks bab:</em> Membahas ketahanan blok V_CES, koefisien temperatur tegangan tembus, margin tegangan bus DC, dan pengaruh ketinggian serta lonjakan induktif.</p>

  <details>
  <summary><h3>A. Definisi V_(BR)CES dan arus bocor I_CES pada suhu tinggi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada spesifikasi perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca kondisi uji tegangan tembus BV_CES serta pertumbuhan eksponensial arus bocor kolektor-emitor saat suhu naik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BV_CES diukur dengan gerbang dihubung singkat ke emitor (V_GE = 0 V)</li>
<li>FGH40N60SMD: BV_CES min 600 V @ I_C = 250 µA; STGW30NC60VD: 600 V @ 1 mA</li>
<li>I_CES STGW30NC60VD melonjak 100× dari 10 µA (25 °C) menjadi 1 mA (125 °C)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus bocor I_CES yang meningkat tajam pada suhu tinggi dapat menyumbang rugi daya siaga saat perangkat seharusnya mati (OFF) dan harus diperhitungkan dalam margin termal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa nilai I_CES maksimum pada 125 °C atau 150 °C di datasheet.</li><li>Hitung rugi bocor OFF: P_leak = V_DC × I_CES × (1 - D).</li><li>Pastikan gerbang ditarik kuat ke 0 V (atau negatif) agar tidak terjadi kebocoran sub-threshold.</li><li>Gunakan nilai I_CES tinggi sebagai batas terburuk desain.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika STGW30NC60VD menahan V_DC = 400 V pada T_J = 125 °C (I_CES maks = 1 mA) selama duty cycle OFF 50%, berapa rugi daya bocor maksimumnya? [Jawaban: P_leak = 400 V × 0,001 A × 0,5 = 0,2 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan dengan anggaran daya total pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kondisi V_GE = 0 V dan membiarkan gerbang mengambang saat menguji blocking tegangan.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien temperatur positif tegangan tembus (ΔBV_CES / ΔT_J)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi operasi iklim dingin maupun panas ekstrem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan tegangan tembus efektif BV_CES saat perangkat beroperasi di suhu lingkungan dingin (-40 °C).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada FGH40N60SMD, ΔBV_CES/ΔT_J = +0,6 V/°C</li>
<li>Tegangan tembus turun saat suhu lingkungan turun di bawah 25 °C</li>
<li>Margin desain pada suhu dingin harus dihitung sebelum start-up inverter luar ruang</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena mekanisme tembus avalanche bergantung pada energi kinetik pembawa sebelum tumbukan, kisi silikon yang lebih dingin memiliki jalur bebas rata-rata lebih panjang sehingga avalanche terjadi pada tegangan lebih rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan suhu sambungan terendah saat start-up (misal -40 °C).</li><li>Hitung selisih suhu ΔT = T_min - 25 °C.</li><li>Hitung BV_CES(min) = BV_CES(25 °C) + (ΔBV_CES/ΔT_J × ΔT).</li><li>Verifikasi V_DC(max) + V_overshoot &lt; BV_CES(min).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa estimasi tegangan tembus BV_CES minimum FGH40N60SMD pada suhu start-up dingin T_J = -40 °C jika rating 25 °C adalah 600 V dan koefisiennya +0,6 V/°C? [Jawaban: ΔT = -40 - 25 = -65 °C; BV_CES(-40 °C) = 600 + (0,6 × -65) = 561 V (turun 39 V).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan utama margin overshoot induktif di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rating BV_CES 600 V pada 25 °C tanpa mengurangi penurunan saat suhu minus.</p>

  </details>

  <details>
  <summary><h3>C. Pemilihan 600 V vs 650 V vs 1200 V untuk bus DC industri</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas bus tegangan menengah ›1500 V atau modul seri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kelas tegangan diskrit paling optimal berdasarkan toleransi lonjakan jala-jala AC dan overshoot turn-off.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kelas 650 V (IKW40N65ES5, IGW50N65H5) memberi margin ekstra 50 V terhadap 600 V untuk bus 400 V PFC</li>
<li>Kelas 1200 V (IKW25N120T2, IKW15N120H3) standar untuk suplai tiga-fasa 380–480 V AC</li>
<li>Aturan praktis keandalan Infineon menyarankan operasi ≤80% rating maksimum</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tambahan 50 V pada kelas 650 V dibanding 600 V sangat berharga saat merancang inverter surya atau UPS karena mengurangi risiko tembus akibat lonjakan transien sesaat pada tata letak PCB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan jala-jala AC maksimum (+10–15%).</li><li>Hitung V_DC puncak setelah penyearahan penuh.</li><li>Tambahkan overshoot V_OS = L_stray × (di/dt) maksimum.</li><li>Pastikan jumlahnya ≤80% rating V_CES perangkat (480 V untuk 600 V; 520 V untuk 650 V; 960 V untuk 1200 V).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PFC bekerja pada V_DC = 400 V dan menghasilkan overshoot turn-off maksimum 110 V. Apakah FGH40N60SMD (600 V) atau IKW40N65ES5 (650 V) yang memenuhi batas 80% V_CES? [Jawaban: Tegangan puncak = 400 + 110 = 510 V. Batas 80% FGH40N60SMD = 480 V (terlampaui); batas 80% IKW40N65ES5 = 520 V (aman).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada studi kasus inverter dan UPS di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan puncak tegangan tepat di 95–98% dari rating V_CES perangkat.</p>

  </details>

  <details>
  <summary><h3>D. Perkiraan lonjakan tegangan akibat induktansi parasitik (L_σ × di/dt)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada jalur PCB menuju kemasan diskrit TO-247.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung besar overshoot tegangan saat IGBT dimatikan cepat dan mengendalikan nilainya melalui R_G(off) dan layout.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_CE(peak) = V_DC + L_σ × |di_C/dt|</li>
<li>Induktansi uji datasheet IKW40N65ES5 adalah L_σ = 30 nH</li>
<li>Pada layout PCB buruk (L_σ = 100 nH), lonjakan tegangan melonjak lebih dari 3× lipat</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap sentimeter jejak PCB yang lebar dan berjauhan antara kapasitor bus DC dan kaki kolektor-emitor TO-247 menyumbang induktansi parasitik yang langsung terkonversi menjadi paku tegangan destruktif saat turn-off.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur atau estimasi luas loop komutasi daya (kapasitor DC-link → IGBT → dioda → balik ke DC-link).</li><li>Gunakan target L_σ ≤30–40 nH untuk desain 650 V TO-247.</li><li>Hitung V_OS = L_σ × (ΔI / t_f) saat kondisi arus puncak terburuk.</li><li>Naikkan R_G(off) atau tambahkan snubber RC/RCD jika V_OS melampaui margin.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika loop PCB memiliki L_σ = 50 nH dan arus I_C = 40 A turun dalam waktu efektif t_f = 25 ns, berapa lonjakan tegangan V_OS yang muncul di atas V_DC? [Jawaban: V_OS = 50×10^-9 × (40 / 25×10^-9) = 80 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan dengan pembahasan RBSOA pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan kapasitor decoupling DC-link jauh dari kaki TO-247 dan hanya mengandalkan R_G kecil.</p>

  </details>

  <details>
  <summary><h3>E. Dampak ketinggian lokasi dan perlindungan petir tingkat sistem</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas sertifikasi modul industri dan koordinasi isolasi penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan secara ringkas mengapa jarak rambat (creepage) dan udara (clearance) kaki TO-247 menentukan keandalan kelas 1200 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Jarak antar-kaki TO-247 relatif sempit untuk kelas 1200 V pada lingkungan berdebu/lembap</li>
<li>Kepadatan udara menurun di ketinggian &gt;2000 m sehingga kekuatan tembus udara melemah</li>
<li>Pelapisan conformal coating atau slot PCB membantu menjaga isolasi antar-pin C dan G/E</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tegangan 1200 V, kegagalan isolasi tidak hanya terjadi di dalam silikon melainkan juga dapat meloncat melalui permukaan PCB antara kaki Collector (tengah) dan kaki Gate atau Emitter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi tingkat polusi (pollution degree) lingkungan kerja.</li><li>Terapkan slot mekanis di antara pad PCB Collector dan Gate/Emitter bila perlu.</li><li>Pertimbangkan kemasan berjarak kaki lebar (TO-247-3 long lead) atau lapisan conformal coating.</li><li>Sisihkan margin tegangan ekstra saat produk dipasang di dataran tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan bus kerja adalah 800 V DC pada perangkat 1200 V (IKW25N120T2), apakah lebih berisiko kegagalan silikon internal atau loncatan busur di antara pin TO-247 pada PCB lembap tanpa slot? [Jawaban: Loncatan busur (creepage/tracking) di permukaan PCB lembap jauh lebih berisiko karena batas 800 V masih memiliki margin silikon 400 V (33%).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi catatan tata letak praktis pada studi kasus motor drive Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai aturan jarak jejak PCB 5 V/12 V biasa untuk kaki Collector IGBT 1200 V.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Karakteristik Statis: V_CE(sat), V_GE(th), Transkonduktansi, dan Koefisien Temperatur</h2></summary>

<p><em>Konteks bab:</em> Membahas pembacaan tabel karakteristik statis datasheet IGBT, pengaruh V_GE terhadap tegangan jenuh, dan dinamika suhu.</p>

  <details>
  <summary><h3>A. Membaca V_CE(sat) tipikal vs maksimum dan pengaruh arus</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan angka tipikal untuk estimasi efisiensi rata-rata dan angka maksimum untuk jaminan batas termal produksi massal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>FGH40N60SMD: 1,9 V typ / 2,5 V max @ 40 A, 25 °C</li>
<li>STGW30NC60VD: 1,8 V typ / 2,5 V max @ 20 A, 25 °C</li>
<li>IKW40N65ES5: 1,35 V typ @ 40 A, 25 °C</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbedaan antara V_CE(sat) tipikal dan maksimum bisa mencapai 30–38% (contoh: 1,9 V vs 2,5 V pada FGH40N60SMD), sehingga rancangan heatsink wajib menggunakan angka maksimum (atau terburuk pada T_Jmax).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai typ untuk kalkulasi target efisiensi pemasaran.</li><li>Ambil nilai max (dengan faktor kenaikan suhu) untuk ukuran heatsink terburuk.</li><li>Cek arus uji V_CE(sat) agar sebanding dengan arus aplikasi.</li><li>Pastikan V_GE uji sama dengan V_GE driver (umumnya 15 V).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa selisih rugi konduksi antara memakai V_CE(sat) typ (1,9 V) vs max (2,5 V) pada FGH40N60SMD di arus DC 40 A (25 °C)? [Jawaban: P_typ = 76 W; P_max = 100 W; selisih desain termal = 24 W (+31,6%).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menentukan batas atas rugi konduksi pada Bab 13 dan ukuran heatsink di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang ukuran heatsink hanya menggunakan angka V_CE(sat) tipikal 25 °C.</p>

  </details>

  <details>
  <summary><h3>B. Ketergantungan V_CE(sat) pada tegangan gerbang V_GE</h3></summary>
  <p><strong>Catatan:</strong> Pembahasan untuk optimasi driver gerbang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung konsekuensi penurunan V_GE dari 15 V ke 12 V terhadap kenaikan V_CE(sat) dan risiko desaturasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_GE standar IGBT adalah +15 V</li>
<li>Penurunan V_GE di bawah 12 V mempersempit kanal MOS dan menaikkan V_CE(sat)</li>
<li>Kenaikan V_GE di atas 17–18 V meningkatkan arus hubung singkat I_SC secara berbahaya</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tegangan gerbang +15 V merupakan titik optimum di antara penurunan V_CE(sat) yang memadai dan pembatasan arus puncak hubung singkat agar tidak melampaui ketahanan 10 µs.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan catu driver positif pada 15 V ±5% (14,25–15,75 V).</li><li>Pastikan droop catu bootstrap saat duty cycle panjang tidak menurunkan V_GE di bawah 12 V.</li><li>Jangan menaikkan V_GE ke 18–20 V untuk mengejar penghematan kecil V_CE(sat).</li><li>Pasang dioda zener atau clamp 16–18 V untuk mengamankan gerbang dari spike.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suplai driver bootstrap merosot dari 15 V menjadi 11 V karena kapasitor terlalu kecil, apa dua dampak utama yang muncul pada IGBT? [Jawaban: V_CE(sat) meningkat signifikan (rugi konduksi naik, risiko panas berlebih) dan perangkat dapat berpindah dari saturasi ke daerah aktif berpotensi memicu trip proteksi desaturasi palsu.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan pemilihan kapasitor bootstrap pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap catu driver 10–12 V selalu identik kinerjanya dengan +15 V.</p>

  </details>

  <details>
  <summary><h3>C. Tegangan ambang V_GE(th) dan koefisien temperatur negatifnya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada kekebalan derau (noise immunity) gerbang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur margin kebal derau gerbang pada suhu tinggi saat V_GE(th) turun mendekati batas bawahnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_GE(th) diukur pada arus kecil (250 µA, V_CE = V_GE)</li>
<li>FGH40N60SMD: 3,5–6,0 V (4,5 V typ); STGW30NC60VD: 3,75–5,75 V</li>
<li>Koefisien temperatur negatif: turun sekitar 1 V antara 25 °C dan 150 °C</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan V_GE(th) pada suhu tinggi membuat IGBT lebih rentan menyala secara tidak sengaja (*parasitic turn-on*) akibat lonjakan tegangan dV/dt melalui kapasitansi Miller C_res.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai V_GE(th) minimum pada 25 °C.</li><li>Kurangi sekitar 0,8–1,0 V untuk memperkirakan batas bawah di 150–175 °C.</li><li>Bandingkan dengan tegangan gangguan V_noise di gerbang saat sakelar pasangannya menyala.</li><li>Gunakan tegangan OFF negatif (-5 V s.d. -8 V) atau Active Miller Clamp jika margin tipis.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah IGBT memiliki V_GE(th) min = 3,5 V pada 25 °C dan turun 0,9 V saat beroperasi di 150 °C, berapa tegangan ambang minimum efektifnya? Jika V_GE(off) = 0 V, berapa margin derau maksimum? [Jawaban: V_GE(th) efektif ≈ 2,6 V; margin derau hanya 2,6 V (sehingga sangat terbantu jika memakai V_GE(off) negatif).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi landasan pemilihan V_GE(off) negatif di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap V_GE(th) tetap tinggi pada suhu operasi 150 °C sehingga mengabaikan Miller turn-on.</p>

  </details>

  <details>
  <summary><h3>D. Transkonduktansi maju g_fs dan daerah aktif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada perilaku transien dan hubung singkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami arti g_fs sebagai kemiringan kurva I_C terhadap V_GE dan perannya membatasi arus puncak saat hubung singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>g_fs = ΔI_C / ΔV_GE di daerah aktif</li>
<li>STGW30NC60VD: g_fs = 15 S @ V_CE = 15 V, I_C = 20 A</li>
<li>Semakin besar g_fs, semakin tajam respon arus terhadap gangguan kecil di gerbang</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di luar waktu transisi pensaklaran, IGBT sebisa mungkin tidak pernah menetap di daerah aktif; namun saat hubung singkat keras terjadi, nilai g_fs dan V_GE membatasi arus puncak I_SC melalui efek desaturasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca nilai g_fs dari tabel karakteristik statis.</li><li>Gunakan g_fs untuk mengestimasi besar arus di puncak platform Miller: V_GE(Miller) ≈ V_GE(th) + I_C / g_fs.</li><li>Perhatikan bahwa kenaikan I_C langsung menaikkan tegangan plateau Miller.</li><li>Gunakan hubungan ini saat menghitung arus gerbang pengosongan/pengisian pada Bab 11.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan STGW30NC60VD (g_fs = 15 S, V_GE(th) typ ≈ 4,75 V), perkirakan kenaikan tegangan plateau Miller jika arus beban naik dari 15 A ke 45 A! [Jawaban: ΔV_Miller ≈ ΔI_C / g_fs = (45 - 15) / 15 S = 2,0 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan langsung untuk menghitung t_r dan t_f berbasis arus driver di Bab 8 dan 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap tegangan plateau Miller selalu konstan tidak dipengaruhi besar arus kolektor.</p>

  </details>

  <details>
  <summary><h3>E. Titik persilangan (crossover) koefisien temperatur V_CE(sat)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi untuk paralelisasi diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menemukan arus persilangan di mana koefisien temperatur V_CE(sat) berubah dari negatif menjadi positif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada arus sangat rendah, dominasi jatuh tegangan sambungan PN menghasilkan koefisien negatif</li>
<li>Pada arus menengah-tinggi, dominasi resistansi kanal dan drift menghasilkan koefisien positif</li>
<li>Contoh modern TrenchStop 5 (40 A): koefisien positif mulai sekitar 10 A</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pengoperasian di atas titik persilangan memberikan umpan balik negatif alami: perangkat yang lebih panas memiliki V_CE(sat) lebih tinggi sehingga secara otomatis melepaskan sebagian arus ke perangkat yang lebih dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tarik kurva V_CE(sat) vs I_C untuk suhu 25 °C dan 150/175 °C.</li><li>Temukan titik potong kedua kurva sebagai I_crossover.</li><li>Pastikan arus kerja nominal pada sistem paralel berada di atas I_crossover.</li><li>Jika arus beban ringan sering terjadi, periksa margin derating tiap perangkat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IGBT 40 A memiliki titik crossover koefisien temperatur di 10 A. Jika dua unit diparalelkan untuk beban total 12 A (6 A per unit), apakah pembagian arus stabil secara termal? [Jawaban: Tidak optimal, karena 6 A berada di bawah titik crossover 10 A (koefisien masih negatif), sehingga risiko ketidakseimbangan arus meningkat pada beban ringan.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat utama analisis paralelisasi di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memparalelkan dua IGBT semata-mata karena label datasheet menulis 'easy paralleling' tanpa memeriksa arus beban minimum.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Kapasitansi Parasitik (C_ies, C_oes, C_rss) dan Muatan Gerbang Q_g</h2></summary>

<p><em>Konteks bab:</em> Menghubungkan kapasitansi non-linear datasheet terhadap perhitungan daya driver gerbang dan kekebalan crosstalk Miller.</p>

  <details>
  <summary><h3>A. Definisi C_ies, C_oes, dan C_rss dari kapasitansi terminal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interpretasi datasheet diskrit TO-247.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi parameter C_ies, C_oes, dan C_rss menjadi kapasitansi fisik C_GE, C_CE, dan C_GC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>C_ies = C_GE + C_GC (kapasitansi masukan)</li>
<li>C_oes = C_CE + C_GC (kapasitansi keluaran)</li>
<li>C_rss = C_GC (kapasitansi transfer balik / Miller)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai kapasitansi dalam tabel datasheet diukur pada frekuensi 1 MHz dan tegangan bias tertentu (misal V_CE = 30 V pada FGH40N60SMD atau 25 V pada IKW15N120H3) sehingga nilainya jauh berubah saat V_CE turun mendekati 0 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung C_GC = C_rss.</li><li>Hitung C_GE = C_ies - C_rss.</li><li>Hitung C_CE = C_oes - C_rss.</li><li>Periksa kurva variasi kapasitansi terhadap V_CE untuk melihat lonjakan di tegangan rendah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari datasheet FGH40N60SMD (V_CE = 30 V, 1 MHz): C_ies = 1880 pF, C_oes = 180 pF, dan C_rss = 50 pF. Hitung nilai fisik C_GE, C_CE, dan C_GC! [Jawaban: C_GC = 50 pF; C_GE = 1880 - 50 = 1830 pF; C_CE = 180 - 50 = 130 pF.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai untuk analisis crosstalk Miller di subbab E dan Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan nilai C_ies pada 30 V sebagai kapasitansi tetap sepanjang transisi V_CE 0–400 V.</p>

  </details>

  <details>
  <summary><h3>B. Karakteristik non-linear kapasitansi terhadap V_CE</h3></summary>
  <p><strong>Catatan:</strong> Analisis kualitatif dan kuantitatif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan lonjakan tajam C_GC dan C_oes saat V_CE turun di bawah 20 V dan pengaruhnya terhadap durasi plateau Miller.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat V_CE tinggi, daerah deplesi lebar sehingga C_GC sangat kecil</li>
<li>Saat V_CE turun mendekati V_CE(sat), daerah deplesi menyempit dan C_GC melonjak 10–50×</li>
<li>Hal ini memperlama fase akhir penurunan V_CE saat turn-on</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena sifat non-linear tersebut, perhitungan waktu transisi berbasis kapasitansi titik tunggal (25–30 V) cenderung meremehkan waktu switching nyata; oleh karena itu penggunaan kurva muatan gerbang Q_g jauh lebih akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jangan gunakan C_rss pada 30 V untuk memprediksi seluruh ayunan V_CE = 0–400 V.</li><li>Bandingkan nilai C_rss pada 5 V vs 30 V vs 400 V pada grafik datasheet.</li><li>Gunakan muatan Q_gc (Miller) untuk estimasi waktu transisi tegangan.</li><li>Perhatikan bahwa teknologi modern dirancang memiliki rasio C_rss/C_ies kecil.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada FGH40N60SMD, rasio C_rss / C_ies pada V_CE = 30 V adalah 50 pF / 1880 pF. Hitung persentasenya dan jelaskan maknanya! [Jawaban: 50/1880 ≈ 2,66%. Rasio sangat kecil ini menandakan kerentanan rendah terhadap parasitic turn-on akibat dV/dt eksternal.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa perhitungan driver pada Bab 11 mengutamakan Q_g daripada C_ies.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung daya driver gerbang dengan 0,5 × C_ies × V_GE^2 × f alih-alih Q_g × ΔV_GE × f.</p>

  </details>

  <details>
  <summary><h3>C. Kurva muatan gerbang total Q_g, Q_ge, dan Q_gc</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemilihan daya IC driver gerbang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kebutuhan daya penggerak gerbang dan ukuran arus puncak dari total muatan Q_g.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Q_g adalah total muatan untuk mengayunkan V_GE dari 0 (atau V_neg) ke +15 V pada V_DC tertentu</li>
<li>Q_ge mengisi C_GE sampai awal plateau Miller</li>
<li>Q_gc (Miller) mengisi C_GC selama tegangan V_CE runtuh dari V_DC ke V_CE(sat)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Muatan gerbang Q_g langsung menentukan daya yang terdisipasi di jaringan gerbang (IC driver + resistor R_G + resistansi gerbang internal R_G(int)) pada setiap siklus switching.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan ayunan tegangan total ΔV_GE = V_GE(on) - V_GE(off) (misal 15 - (-5) = 20 V).</li><li>Hitung daya total gerbang: P_gate = Q_g × ΔV_GE × f_sw.</li><li>Hitung arus rata-rata catu terisolasi: I_drv(avg) = Q_g × f_sw.</li><li>Pastikan catu daya driver dan regulator terisolasi memiliki margin arus ≥2×.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IGBT memiliki Q_g = 120 nC (ilustrasi desain) yang digerakkan dengan V_GE = -5 V/+15 V (ΔV_GE = 20 V) pada f_sw = 25 kHz. Berapa daya total driver dan arus rata-rata yang diambil dari catu? [Jawaban: P_gate = 120×10^-9 × 20 × 25000 = 0,06 W (60 mW); I_drv(avg) = 120×10^-9 × 25000 = 3,0 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas dalam perhitungan disipasi IC driver dan R_G pada Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan tambahan muatan akibat ayunan tegangan gerbang negatif saat menghitung P_gate.</p>

  </details>

  <details>
  <summary><h3>D. Energi tersimpan di kapasitansi keluaran E_oss</h3></summary>
  <p><strong>Catatan:</strong> Pemahaman batas soft-switching dan hard-switching.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak energi kapasitif C_oes terhadap rugi turn-on pada topologi jembatan-H.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Energi C_oes tersimpan saat IGBT memblokir V_DC</li>
<li>Pada hard-switching, energi ini didisipasikan ke dalam kanal IGBT sendiri saat turn-on</li>
<li>Pada kelas 600–650 V, nilai C_oes relatif kecil dibanding MOSFET superjunction sehingga rugi E_oss moderat</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk perkiraan awal pada tegangan tinggi, energi kapasitif proporsional dengan 0,5 × C_oes(er) × V_DC^2; nilai ini sudah tercakup di dalam pengukuran E_on datasheet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah nilai E_on datasheet diukur pada V_DC yang sama dengan aplikasi.</li><li>Jika V_DC berbeda, skalakan E_on secara hati-hati (bukan mengurangkan E_oss dua kali).</li><li>Pada resonant/soft-switching (ZVS), energi ini didaur ulang sehingga E_on turun drastis.</li><li>Cek kurva C_oes pada V_CE tinggi agar estimasi tidak membengkak.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kapasitansi keluaran ekuivalen efektif sebuah sakelar pada V_DC = 400 V adalah 120 pF, berapa perkiraan energi tersimpan E_oss pada satu kali pengisian? [Jawaban: E_oss = 0,5 × 120×10^-12 × 400^2 = 9,6 µJ (0,0096 mJ), sangat kecil dibanding E_on hard-switching tipikal ~1 mJ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi bagian perbandingan rugi turn-on di Bab 8 dan 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung E_oss menggunakan C_oes pada V_CE = 30 V langsung di tegangan 400 V sehingga nilainya meleset jauh.</p>

  </details>

  <details>
  <summary><h3>E. Arus induksi Miller (I_Miller = C_rss × dV_CE/dt) dan crosstalk</h3></summary>
  <p><strong>Catatan:</strong> Analisis jembatan-H diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tegangan lonjakan palsu di kaki gerbang IGBT sisi-rendah saat IGBT sisi-atas menyala cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Lonjakan dV_CE/dt di node switching memompa arus melalui C_rss menuju gerbang</li>
<li>Arus tersebut melewati R_G(off) dan menghasilkan tegangan V_spike = C_rss × (dV/dt) × R_G(off)</li>
<li>Jika V_spike &gt; V_GE(th), kedua sakelar dalam satu kaki bisa shoot-through</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan R_G(off) untuk meredam overshoot malah dapat memperparah lonjakan tegangan Miller saat sakelar pasangan menyala; solusi standar meliputi R_G(on)/R_G(off) terpisah, V_GE(off) negatif, atau rangkaian Active Miller Clamp.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung dV_CE/dt maksimum saat sakelar komplementer menyala.</li><li>Hitung arus Miller puncak: I_M = C_rss × (dV_CE/dt).</li><li>Hitung tegangan jatuh di jalur OFF: V_spike = I_M × (R_G(off) + R_G(int)).</li><li>Pastikan V_GE(off) + V_spike &lt; V_GE(th)(min pada T_Jmax).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada FGH40N60SMD (C_rss = 50 pF pada 30 V), jika node switching naik dengan laju dV/dt = 10 kV/µs dan resistansi jalur OFF total 10 Ω, berapa tegangan lonjakan Miller yang terinduksi di gerbang? [Jawaban: I_M = 50×10^-12 × 10×10^9 = 0,5 A; V_spike = 0,5 A × 10 Ω = 5,0 V (dapat memicu penyalaan palsu jika V_GE(off) = 0 V!).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Solusi praktisnya dibahas lengkap di Bab 11 (Gate Drive).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor pulldown gerbang terlalu besar atau jalur OFF berinduktansi tinggi pada kaki jembatan-H.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Dinamika Penyalaan (Turn-On): t_d(on), t_r, dan Pengaruh Pemulihan Dioda</h2></summary>

<p><em>Konteks bab:</em> Mengurai fase waktu penyalaan IGBT pada beban induktif terklem, lonjakan arus pemulihan balik dioda antiparalel, serta dampak R_G(on).</p>

  <details>
  <summary><h3>A. Empat fase penyalaan IGBT pada beban induktif</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada definisi pengukuran standar IEC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan selang waktu t_d(on) dan t_r pada gelombang V_GE, I_C, serta V_CE saat penyalaan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>t_d(on): dari 10% V_GE hingga 10% I_C (pengisian C_GE menuju V_GE(th))</li>
<li>t_r: dari 10% I_C hingga 90% I_C (arus beban berpindah dari dioda ke IGBT)</li>
<li>FGH40N60SMD: t_d(on) = 18 ns, t_r = 28 ns @ 400 V, 40 A, R_G = 6 Ω, 25 °C</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada beban induktif, tegangan V_CE tetap tinggi mendekati V_DC selama seluruh arus I_C naik (dan bahkan selama pemulihan balik dioda), menghasilkan puncak daya sesaat sangat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tandai titik 10% V_GE sebagai awal transisi.</li><li>Catat t_d(on) sampai arus kolektor mencapai 10% nominal.</li><li>Catat t_r dari 10% ke 90% I_C.</li><li>Amati jatuhnya V_CE baru dimulai setelah arus beban dan arus pemulihan balik dioda terkomutasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika FGH40N60SMD (t_d(on) = 18 ns, t_r = 28 ns) menyalakan arus 40 A pada V_DC = 400 V, berapa laju kenaikan arus rata-rata di/dt selama interval t_r (80% dari 40 A)? [Jawaban: ΔI = 0,8 × 40 = 32 A; di/dt = 32 A / 28 ns ≈ 1,14 kA/µs.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan penetapan dead-time bersama Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira rugi turn-on dimulai hanya ketika V_CE turun sementara arus belum mencapai nilai penuh.</p>

  </details>

  <details>
  <summary><h3>B. Lonjakan arus pemulihan balik dioda (I_rr / Q_rr) di E_on</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interaksi IGBT dan dioda antiparalel diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa E_on hampir selalu jauh lebih besar daripada E_off pada IGBT modern di sistem hard-switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat IGBT bawah menyala, dioda atas yang sedang freewheeling dipaksa berbalik arah</li>
<li>IGBT harus menanggung arus beban I_L ditambah puncak arus pemulihan balik I_rr</li>
<li>Pada FGH40N60SMD (25 °C): E_on = 1,30 mJ vs E_off = 0,26 mJ (5× lebih besar)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi E_on yang tercantum di datasheet selalu sudah mencakup tambahan kerugian akibat arus pemulihan balik dioda komplementer yang menguji perangkat tersebut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan nilai E_on dan E_off pada suhu uji yang sama.</li><li>Cek jenis dioda yang dipakai saat pengujian datasheet (internal co-packed vs eksternal).</li><li>Jika dioda diganti dengan tipe lebih lambat, E_on nyata bisa melonjak drastis.</li><li>Untuk mengurangi E_on tanpa menaikkan EMI, pertimbangkan menaikkan R_G(on) secukupnya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada FGH40N60SMD (25 °C, 400 V, 40 A, R_G = 6 Ω), E_on = 1,30 mJ dan E_off = 0,26 mJ. Berapa persentase kontribusi E_on terhadap total energi switching E_ts? [Jawaban: E_ts = 1,30 + 0,26 = 1,56 mJ; porsi E_on = 1,30 / 1,56 × 100% ≈ 83,3%.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Memicu pentingnya pemilihan dioda UltraFAST / RAPID 1 di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti dioda freewheeling cepat dengan dioda penyearah biasa sehingga merusak IGBT saat turn-on.</p>

  </details>

  <details>
  <summary><h3>C. Mengendalikan laju di/dt dengan resistor gerbang R_G(on)</h3></summary>
  <p><strong>Catatan:</strong> Praktik perancangan gerbang diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami trade-off antara mempercepat penyalaan (E_on turun) dan menekan lonjakan pemulihan dioda serta EMI (R_G(on) naik).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Memperkecil R_G(on) menaikkan arus pengisian gerbang, mempercepat t_r, dan menaikkan di/dt</li>
<li>di/dt terlalu tinggi memicu I_rr dioda sangat tajam dan osilasi EMI tinggi</li>
<li>Penggunaan resistor terpisah R_G(on) dan R_G(off) dengan dioda paralel memberi kendali independen</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam datasheet, IKW40N65ES5 diuji dengan R_G(on) = R_G(off) = 10 Ω sedangkan IKW15N120H3 (1200 V) menggunakan 35 Ω; pemilihan R_G(on) di sistem nyata harus memperhatikan softness dioda antiparalel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Mulai desain dari nilai R_G(on) acuan datasheet.</li><li>Pantau puncak arus I_rr dan dering V_CE pada dioda lawan dengan osiloskop.</li><li>Jika dioda berdering keras atau melampaui V_R, naikkan R_G(on) secara bertahap.</li><li>Pastikan kenaikan E_on masih berada dalam anggaran termal IGBT.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah driver +15 V mengisi gerbang IGBT yang memiliki V_GE(Miller) = 7 V dan R_G(int) = 2 Ω. Hitung arus pengisian rata-rata saat plateau Miller jika R_G(on) = 6 Ω vs 14 Ω! [Jawaban: Dengan 6 Ω: I_G = (15-7)/(6+2) = 1,0 A. Dengan 14 Ω: I_G = (15-7)/(14+2) = 0,5 A (setengahnya).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada perancangan skematik driver R_G terpisah di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menurunkan R_G(on) hingga 0–1 Ω tanpa memperhatikan ringing parasitik dan puncak I_rr dioda.</p>

  </details>

  <details>
  <summary><h3>D. Induktansi parasitik emitor (L_E) dan efek umpan balik degeneratif</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada layout PCB paket TO-247 3-pin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa induktansi kaki emitor bersama pada TO-247 memperlambat laju switching.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus beban tinggi melewati L_E menimbulkan tegangan V_LE = L_E × di_C/dt</li>
<li>Tegangan ini mengurangi tegangan gerbang efektif: V_GE(eff) = V_drv - V_LE</li>
<li>Efek ini sedikit menahan lonjakan di/dt namun menambah rugi E_on</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada paket 3-kaki konvensional (TO-247-3), jalur balik sinyal driver berbagi impedansi yang sama dengan jalur arus utama emitor sehingga muncul umpan balik negatif yang disebut common-source/emitter inductance.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi panjang kaki emitor dan jalur tembaga bersama antara daya dan driver.</li><li>Tarik jalur kembali driver (Kelvin reference) sedekat mungkin ke pangkal pin emitor IGBT.</li><li>Hitung potensi droop tegangan gerbang saat di/dt puncak.</li><li>Jaga lebar dan kedekatan loop daya agar L_E minimal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika induktansi emitor bersama adalah L_E = 5 nH dan laju arus di/dt = 1,0 kA/µs, berapa tegangan balik umpan negatif yang mengurangi V_GE efektif saat turn-on? [Jawaban: V_LE = 5×10^-9 × 1,0×10^9 = 5,0 V (V_GE efektif turun dari 15 V menjadi 10 V sesaat!).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas dalam catatan tata letak PCB motor drive di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan ground referensi IC driver ke bus ground daya jauh dari pin emitor TO-247.</p>

  </details>

  <details>
  <summary><h3>E. Pengaruh suhu sambungan terhadap waktu dan rugi turn-on</h3></summary>
  <p><strong>Catatan:</strong> Analisis kondisi kerja panas 125–175 °C.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa E_on meningkat pada suhu tinggi meskipun t_d(on) cenderung sedikit menurun.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_GE(th) turun pada suhu tinggi sehingga t_d(on) sedikit memendek</li>
<li>Sebaliknya, Q_rr dan t_rr dioda antiparalel silikon meningkat tajam seiring suhu</li>
<li>Lonjakan pemulihan balik dioda membuat E_on lebih besar pada 150–175 °C dibanding 25 °C</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat merancang inverter yang berjalan kontinu di suhu sambungan 125–150 °C, penggunaan nilai E_on pada 25 °C dapat menyebabkan kekurangan perhitungan rugi switching yang berbahaya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Selalu baca tabel atau grafik E_on pada T_vj = 125/150/175 °C.</li><li>Bandingkan kenaikan Q_rr dioda pada suhu tinggi.</li><li>Gunakan nilai panas sebagai input kalkulator daya heatsink.</li><li>Evaluasi keuntungan mengganti dioda silikon dengan SiC Schottky jika E_on terlalu dominan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika E_on naik sekitar 35% dari 25 °C ke 175 °C pada sebuah IGBT dengan E_on(25 °C) = 1,30 mJ, berapa estimasi E_on pada 175 °C? [Jawaban: E_on(175 °C) ≈ 1,30 × 1,35 = 1,755 mJ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Terintegrasi langsung ke perhitungan rugi switching total Bab 10 dan 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan kenaikan suhu hanya meningkatkan rugi konduksi dan mengabaikan kenaikan E_on.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Dinamika Pemadaman (Turn-Off): t_d(off), t_f, dan Fenomena Tail Current</h2></summary>

<p><em>Konteks bab:</em> Mengurai urutan waktu pemadaman, durasi t_d(off) yang panjang akibat pengosongan muatan, mekanisme tail current, dan definisi rugi E_off.</p>

  <details>
  <summary><h3>A. Tahap t_d(off) dan pengosongan muatan plateau Miller</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada standar pengukuran IEC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa t_d(off) IGBT jauh lebih panjang daripada t_d(on) dan bagaimana pengaruhnya terhadap dead-time.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>t_d(off) diukur dari 90% V_GE turun hingga 90% I_C mulai turun</li>
<li>FGH40N60SMD: t_d(off) = 92 ns vs t_d(on) = 18 ns (5× lebih panjang)</li>
<li>IGW50N65H5: t_d(off) = 180 ns vs t_d(on) = 21 ns</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Durasi t_d(off) yang panjang terjadi karena driver harus terlebih dulu mengosongkan muatan gerbang dari +15 V turun ke plateau Miller, lalu mengosongkan Q_gc untuk menaikkan V_CE ke V_DC sebelum arus kolektor mulai turun.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi nilai t_d(off) terburuk pada suhu tertinggi di datasheet.</li><li>Tambahkan margin keamanan terhadap variasi R_G dan delay propagasi driver.</li><li>Gunakan hasil tersebut sebagai batas bawah perhitungan dead-time jembatan-H.</li><li>Verifikasi bahwa sakelar lawan tidak pernah mulai menyala sebelum t_d(off) + t_f tuntas.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada IGW50N65H5, t_d(off) = 180 ns dan t_f = 18 ns (25 °C). Berapa waktu minimum pemadaman teoretis pada kondisi tersebut, dan berapa dead-time aman jika ditambah margin 3× untuk efek suhu/tail/driver? [Jawaban: Waktu dasar = 180 + 18 = 198 ns; dengan margin aman ~3×, dead-time awal yang disarankan ≈ 600 ns (0,6 µs).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menentukan pengaturan dead-time di Bab 11 dan 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengatur dead-time hanya berdasarkan nilai t_f tanpa menyertakan t_d(off) yang sangat panjang.</p>

  </details>

  <details>
  <summary><h3>B. Waktu jatuh arus t_f dan fenomena tail current</h3></summary>
  <p><strong>Catatan:</strong> Pemahaman karakteristik khas IGBT vs MOSFET.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa kurva arus mati IGBT memiliki penurunan curam diikuti ekor panjang berangsur meluruh.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>t_f diukur dari 90% I_C turun ke 10% I_C</li>
<li>Penurunan awal tajam terjadi saat kanal elektron MOS terputus</li>
<li>Ekor arus (tail current) terjadi akibat rekombinasi hole yang tersisa di daerah drift n-</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun t_f yang tercatat pada beberapa IGBT cepat sangat pendek (misal 18 ns pada IGW50N65H5), masih ada arus ekor kecil yang terus mengalir dengan tegangan V_CE penuh sehingga tetap menghasilkan energi disipasi signifikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Perhatikan bahwa saat ekor arus mengalir, tegangan V_CE sudah berada di V_DC penuh.</li><li>Hitung rugi ekor menggunakan integral V_DC × i_tail(t) dt.</li><li>Bandingkan bentuk ekor antara IGBT PT, NPT, dan Trench/Field-Stop.</li><li>Sertakan durasi ekor penuh saat menentukan margin keamanan dead-time.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IGBT 650 V memiliki tail current sebesar 10% dari arus 40 A (4 A) selama 150 ns (diasumsikan rata-rata 2 A selama peluruhan linear) pada V_DC = 400 V. Hitung rugi energi fase ekor tersebut! [Jawaban: E_tail = 400 V × 2 A × 150×10^-9 s = 0,12 mJ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pembeda utama IGBT vs MOSFET saat membahas batas frekuensi di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira penurunan R_G(off) dapat sepenuhnya menghilangkan tail current pada IGBT.</p>

  </details>

  <details>
  <summary><h3>C. Mengapa R_G(off) tidak bisa menghilangkan tail current</h3></summary>
  <p><strong>Catatan:</strong> Mitos umum desain driver gerbang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membuktikan secara fisis bahwa tail current dikendalikan oleh rekombinasi internal daerah drift, bukan oleh kecepatan tarik gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Begitu V_GE &lt; V_GE(th), kanal MOS sudah tertutup rapat</li>
<li>Sisa hole di daerah drift n- tidak memiliki sambungan langsung ke pin Gate</li>
<li>Memperkecil R_G(off) hanya memendekkan t_d(off) dan bagian awal t_f, bukan waktu rekombinasi</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Upaya terus-menerus memperkecil R_G(off) hanya akan menaikkan di/dt fase awal sehingga memicu overshoot tegangan L_σ × di/dt dan osilasi tanpa banyak memangkas energi rekombinasi ekor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan grafik E_off vs R_G(off) pada datasheet.</li><li>Amati bahwa kurva E_off mulai mendatar saat R_G(off) diperkecil di bawah nilai tertentu.</li><li>Pilih R_G(off) di titik lutut optimum antara E_off rendah dan overshoot aman.</li><li>Gunakan teknologi chip yang lebih cepat (misal H5/S5) jika E_off masih terlalu tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika penurunan R_G(off) dari 15 Ω ke 10 Ω memangkas E_off sebesar 12%, tetapi penurunan lanjutan dari 10 Ω ke 3 Ω hanya memangkas 3% sambil menggandakan overshoot V_CE, pilihan mana yang paling optimal? [Jawaban: 10 Ω adalah titik paling optimal karena penghematan tambahan di 3 Ω terlalu kecil dibanding risiko kerusakan akibat lonjakan tegangan.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pemilihan R_G di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Terus menurunkan R_G(off) ke nilai mendekati nol berharap ekor arus IGBT hilang seperti MOSFET.</p>

  </details>

  <details>
  <summary><h3>D. Definisi standar IEC untuk pengukuran energi E_off</h3></summary>
  <p><strong>Catatan:</strong> Kepatuhan verifikasi osiloskop dan datasheet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batas waktu integrasi daya untuk menghitung E_off sehingga mencakup seluruh ekor arus.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Menurut IEC, integrasi E_off dimulai saat V_GE turun ke 90%</li>
<li>Integrasi berakhir saat arus kolektor I_C meluruh hingga 2% dari arus nominal I_CM</li>
<li>Pengukuran sampai 10% I_CM akan membuang sebagian besar energi tail current</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika membandingkan datasheet lintas pabrikan, periksa apakah keduanya memakai batas akhir integrasi 2% I_C (standar IEC) atau batas lain yang lebih longgar agar perbandingan adil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan probe tegangan (differential) dan arus (Rogowski/coaxial shunt) ter-deskew.</li><li>Setel kursor awal pada 90% V_GE turun.</li><li>Setel kursor akhir pada 2% I_C.</li><li>Kalikan waveform v_CE(t) × i_C(t) lalu integralkan di rentang tersebut.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua probe osiloskop mengalami selisih waktu (skew) 10 ns pada transisi 400 V / 40 A, seberapa besar kesalahan estimasi energi per siklus yang bisa terjadi? [Jawaban: Kesalahan energi kasar ΔE ≈ 400 V × 40 A × 10×10^-9 s = 0,16 mJ (bisa menggeser E_off sebesar 20–60%!).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi prasyarat uji laboratorium di Bab 10 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengukur rugi switching memakai probe arus lambat tanpa melakukan deskew terhadap probe tegangan.</p>

  </details>

  <details>
  <summary><h3>E. Dampak suhu pada E_off: kenaikan drastis dari 25 °C ke 175 °C</h3></summary>
  <p><strong>Catatan:</strong> Data riil dari datasheet FGH40N60SMD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengukur besar pelonjakan rugi turn-off pada suhu sambungan tinggi untuk menghindari thermal runaway.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada FGH40N60SMD (400 V, 40 A, R_G = 6 Ω): E_off = 0,26 mJ pada 25 °C</li>
<li>Pada 175 °C, E_off melonjak menjadi 0,60 mJ (lebih dari 2,3× lipat!)</li>
<li>Kenaikan dipicu oleh meningkatnya umur pembawa minoritas τ di suhu tinggi</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Salah satu jebakan terbesar dalam desain inverter IGBT adalah tidak memperhitungkan umpan balik termal positif dari E_off: semakin panas chip, semakin besar E_off, yang membuat chip semakin panas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Selalu hitung rugi daya akhir menggunakan nilai E_off pada suhu operasi terburuk (125–175 °C).</li><li>Gunakan iterasi suhu sambungan T_J = T_C + P_total(T_J) × R_θJC.</li><li>Pastikan sistem termal konvergen di bawah T_Jmax.</li><li>Beri margin aman minimal 20–25 °C di bawah T_Jmax.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada FGH40N60SMD berjalan di f_sw = 25 kHz (400 V, 40 A), hitung perbedaan rugi daya turn-off P_off antara suhu 25 °C (0,26 mJ) dan 175 °C (0,60 mJ)! [Jawaban: Pada 25 °C: P_off = 0,26 mJ × 25 kHz = 6,5 W. Pada 175 °C: P_off = 0,60 mJ × 25 kHz = 15,0 W (+8,5 W ekstra!).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan langsung dengan perhitungan iteratif thermal runaway di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai angka E_off pada 25 °C untuk menghitung daya pada suhu kerja kontinu 150 °C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Energi Pensaklaran (E_on, E_off, E_ts) dan Batas Frekuensi Kerja</h2></summary>

<p><em>Konteks bab:</em> Menghitung energi total E_ts per siklus, cara penskalaan terhadap V_DC dan I_C, serta menetapkan batas frekuensi operasi efisien IGBT diskrit.</p>

  <details>
  <summary><h3>A. Menjumlahkan E_ts = E_on + E_off untuk kalkulasi rugi switching</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada data terukur IKW40N65ES5 dan FGH40N60SMD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya rugi pensaklaran rata-rata pada frekuensi tetap dan menginterpretasikan grafik E_ts vs I_C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>E_ts mencakup E_on (termasuk pemulihan dioda) dan E_off (termasuk tail current)</li>
<li>IKW40N65ES5: E_ts = 0,60 mJ @ 25 °C, 400 V, 20 A, R_G = 10 Ω</li>
<li>FGH40N60SMD: E_ts = 1,56 mJ @ 25 °C, 400 V, 40 A, R_G = 6 Ω</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada gelombang arus DC tetap, daya switching sederhana adalah P_sw = E_ts × f_sw; pada inverter sinus AC, arus berubah sepanjang siklus sehingga energi rata-rata harus dikalikan faktor 1/π (untuk arus puncak I_pk).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk sakelar DC (buck/boost/PFC): P_sw = (E_on + E_off) × f_sw.</li><li>Untuk inverter sinus: P_sw ≈ (E_ts(I_pk) / π) × f_sw (pendekatan linear).</li><li>Gunakan nilai E_ts pada T_vj operasi tertinggi.</li><li>Jangan lupakan tambahan rugi pemulihan dioda E_rec di sisi dioda jika dihitung terpisah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika IKW40N65ES5 bekerja pada beban DC 400 V, 20 A (25 °C) dengan E_ts = 0,60 mJ pada f_sw = 20 kHz, berapa daya rugi switching-nya? Bagaimana jika frekuensi dinaikkan ke 50 kHz? [Jawaban: Pada 20 kHz: P_sw = 0,60×10^-3 × 20000 = 12 W. Pada 50 kHz: P_sw = 0,60×10^-3 × 50000 = 30 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai secara penuh pada anggaran daya inverter (Bab 19) dan motor drive (Bab 20).</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung rugi switching inverter sinus dengan mengalikan E_ts(I_pk) penuh seolah-olah arus selalu di puncak.</p>

  </details>

  <details>
  <summary><h3>B. Penskalaan E_on dan E_off terhadap V_DC dan I_C aplikasi</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan teknik untuk kondisi berbeda dari datasheet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi data E_on dan E_off datasheet ke tegangan dan arus aktual desain.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Energi switching berubah hampir linear terhadap tegangan bus V_DC</li>
<li>Perubahan terhadap arus I_C juga mendekati linear di rentang menengah</li>
<li>Penskalaan terlalu jauh di luar titik uji menurunkan akurasi</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena datasheet hanya menyajikan beberapa titik uji (misal V_CC = 400 V untuk 650 V atau V_CC = 600 V untuk 1200 V), desainer memakai faktor koreksi V_act/V_ref dan I_act/I_ref untuk estimasi awal sebelum verifikasi uji.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rumus estimasi: E_ts(act) ≈ E_ts(ref) × (V_act / V_ref) × (I_act / I_ref).</li><li>Periksa grafik E_ts vs I_C jika tersedia agar lebih tepat daripada linearisasi murni.</li><li>Tambahkan faktor suhu bila data referensi diukur pada 25 °C.</li><li>Pastikan nilai R_G aplikasi tidak terlalu berbeda dari R_G uji datasheet.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Menggunakan data FGH40N60SMD (25 °C, V_ref = 400 V, I_ref = 40 A, E_ts = 1,56 mJ), perkirakan E_ts jika perangkat bekerja pada V_act = 320 V dan I_act = 30 A! [Jawaban: E_ts(act) ≈ 1,56 × (320/400) × (30/40) = 1,56 × 0,8 × 0,75 = 0,936 mJ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai dalam studi kasus inverter surya dan UPS di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan langsung E_ts uji 40 A untuk beban 15 A tanpa penskalaan sehingga heatsink terlalu besar.</p>

  </details>

  <details>
  <summary><h3>C. Pita frekuensi efisien IGBT: motor drive vs UPS vs PFC</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada hard-switching perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan kisaran frekuensi switching yang masuk akal untuk tiap kelas teknologi IGBT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Motor drive industri 1200 V (T2): optimal di 2–8 kHz</li>
<li>UPS dan inverter surya 600–650 V (SMD/ES5/H5): optimal di 16–40 kHz</li>
<li>Di atas 50–60 kHz hard-switching, SiC MOSFET atau superjunction biasanya lebih unggul</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan frekuensi memungkinkan induktor dan transformator menjadi lebih kecil serta meredam kebisingan motor di atas ambang pendengaran manusia (~16–20 kHz), tetapi memaksa rugi switching IGBT naik secara linear.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan alasan frekuensi (ukuran filter, kebisingan akustik, atau bandwidth kendali).</li><li>Bandingkan rugi total IGBT dengan kemampuan buang panas paket TO-247.</li><li>Pertimbangkan topologi resonant/soft-switching bila memaksa frekuensi &gt;40–50 kHz.</li><li>Cek kurva batas arus maksimum vs frekuensi pada datasheet.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IGBT memiliki rugi konduksi konstan 20 W dan E_ts = 1,0 mJ. Jika batas disipasi termal maksimum heatsink hanya mengizinkan P_total = 60 W per sakelar, berapa frekuensi switching maksimum yang diperbolehkan? [Jawaban: P_sw(max) = 60 - 20 = 40 W; f_max = 40 W / 0,001 J = 40.000 Hz (40 kHz).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemetaan perbandingan teknologi di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa IGBT 1200 V standar berjalan hard-switching pada 100 kHz.</p>

  </details>

  <details>
  <summary><h3>D. Peran R_G terhadap energi total E_ts (grafik E_ts vs R_G)</h3></summary>
  <p><strong>Catatan:</strong> Analisis data riil dan trade-off EMI.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca sensitivitas E_on dan E_off terhadap nilai resistor gerbang R_G.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>E_on biasanya sangat sensitif terhadap R_G (naik tajam saat R_G besar)</li>
<li>E_off lebih landai terhadap R_G karena tail current tetap konstan</li>
<li>Pada IKW15N120H3 (1200 V), R_G uji adalah 35 Ω; pada FGH40N60SMD (600 V), R_G uji adalah 6 Ω</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan R_G di atas nilai uji datasheet akan meningkatkan rugi daya terutama dari sisi E_on, namun sangat membantu mengurangi radiasi EMI dan dering tegangan pada motor drive ber-kabel panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat nilai R_G referensi yang dipakai saat pengujian E_ts di datasheet.</li><li>Jika memakai R_G lebih besar dari acuan, lakukan koreksi kenaikan E_on dari kurva datasheet.</li><li>Jika memakai R_G lebih kecil, pantau potensi lonjakan EMI dan overshoot V_CE.</li><li>Pertimbangkan memakai dua resistor terpisah R_G(on) dan R_G(off).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika penggunaan R_G(on) lebih besar menaikkan E_on sebesar 0,4 mJ pada sistem hard-switching 20 kHz, berapa tambahan disipasi panas per sakelar? [Jawaban: ΔP_on = 0,4×10^-3 × 20000 = +8,0 W per IGBT.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung optimasi R_G di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi switching tetap sama saat mengubah R_G dari 6 Ω menjadi 33 Ω.</p>

  </details>

  <details>
  <summary><h3>E. Pemanfaatan kurva I_C vs frekuensi (derating frekuensi)</h3></summary>
  <p><strong>Catatan:</strong> Panduan pemilihan cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca grafik arus kolektor maksimum terhadap frekuensi switching untuk menyeleksi kandidat perangkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Di f_sw rendah, arus dibatasi oleh batas DC termal (P_cond)</li>
<li>Saat f_sw naik, arus kerja yang diizinkan merosot tajam akibat naiknya P_sw</li>
<li>Digunakan sebagai penyaringan awal sebelum kalkulasi termal rinci</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Grafik batas arus vs frekuensi di datasheet biasanya diasumsikan pada duty cycle 50%, suhu casing tetap (misal T_C = 100 °C), dan nilai R_G standar pabrikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Temukan frekuensi switching target di sumbu horizontal.</li><li>Tarik garis vertikal ke kurva T_C yang relevan (biasanya 100 °C).</li><li>Pastikan arus kerja puncak/RMS berada jauh di bawah kurva batas.</li><li>Hitung ulang secara manual jika duty cycle, V_DC, atau R_G berbeda dari kondisi grafik.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pada f_sw = 40 kHz sebuah kurva datasheet (T_C = 100 °C, duty 50%) menunjukkan batas arus 18 A, tetapi desain membutuhkan 25 A pada kondisi serupa, tindakan apa yang tepat? [Jawaban: Pilih IGBT dengan arus/kecepatan kelas lebih tinggi (atau frekuensi lebih rendah) karena titik kerja melampaui kapasitas termal perangkat.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diperdalam pada pemodelan termal steady-state Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca kurva I_C vs frekuensi dengan asumsi kondisi T_C = 25 °C padahal heatsink nyata berada di 80–100 °C.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Penggerak Gerbang (Gate Drive) +15 V / 0 V hingga Tegangan Negatif dan Pemilihan R_G</h2></summary>

<p><em>Konteks bab:</em> Merancang rangkaian driver gerbang diskrit yang aman, cepat, dan kebal terhadap parasitic turn-on tanpa melampaui batas V_GE = ±20 V.</p>

  <details>
  <summary><h3>A. Pemilihan level tegangan penggerak: +15 V / 0 V vs +15 V / -8 V</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada penggerak diskrit TO-247.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan catu driver unipolar +15 V / 0 V cukup dan kapan catu bipolar negatif wajib digunakan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan ON standar IGBT adalah +15 V agar V_CE(sat) minimum</li>
<li>Tegangan OFF 0 V cukup untuk PFC atau sakelar tunggal tanpa crosstalk jembatan-H tinggi</li>
<li>Tegangan OFF negatif (-5 V s.d. -8 V) memperbesar margin anti-shoot-through pada jembatan inverter</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Catu driver bipolar (+15 V / -5 V s.d. -8 V) menarik gerbang jauh di bawah V_GE(th) sehingga kebal terhadap lonjakan arus Miller, tetapi menambah kompleksitas catu terisolasi dan meningkatkan ayunan tegangan ΔV_GE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Evaluasi dV/dt node switching jembatan-H dan suhu kerja maksimum.</li><li>Jika dV/dt tinggi atau suhu &gt;125 °C, utamakan V_GE(off) negatif (-5 V hingga -8 V).</li><li>Jika tetap memakai 0 V, pastikan jalur OFF berimpedansi sangat rendah atau aktifkan Active Miller Clamp.</li><li>Jaga total V_GE selalu di dalam batas ±20 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IGBT memiliki V_GE(th) minimum efektif 2,6 V pada suhu 150 °C dan lonjakan Miller terinduksi V_spike = 3,8 V. Apakah catu driver 0 V aman, dan berapa margin yang didapat jika memakai V_GE(off) = -5 V? [Jawaban: Pada 0 V tidak aman (3,8 V &gt; 2,6 V). Dengan V_GE(off) = -5 V, puncak gerbang = -5 + 3,8 = -1,2 V, memberi margin aman 2,6 - (-1,2) = 3,8 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan pada teknik Active Miller Clamp di subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai tegangan negatif -15 V hingga -20 V yang rawan menembus batas V_GE jika ada ringing.</p>

  </details>

  <details>
  <summary><h3>B. Menghitung arus puncak driver (I_pk) dan disipasi resistor R_G</h3></summary>
  <p><strong>Catatan:</strong> Pemilihan rating daya resistor gerbang dan IC driver.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kebutuhan arus puncak IC driver serta daya disipasi termal resistor gerbang eksternal R_G.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>I_pk(on) ≈ (V_GE(on) - V_GE(off)) / (R_G(on) + R_G(int) + R_drv)</li>
<li>Disipasi daya di R_G tergantung pada fraksi resistansi eksternal terhadap total resistansi loop</li>
<li>Gunakan resistor film tebal tahan pulsa untuk keandalan jangka panjang</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemanasan berlebih atau kegagalan resistor gerbang (open circuit) dapat membiarkan gerbang IGBT mengambang saat V_DC aktif dan seketika menghancurkan perangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung I_pk = ΔV_GE / (R_G + R_G(int) + R_drv).</li><li>Hitung daya total gerbang: P_total = Q_g × ΔV_GE × f_sw.</li><li>Hitung porsi daya resistor eksternal: P_RG = P_total × (R_G / (R_G + R_G(int) + R_drv)).</li><li>Pilih rating daya resistor minimal 2–3× lebih besar dari P_RG (umumnya 0,25–1 W).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Driver +15 V / -5 V (ΔV_GE = 20 V) dengan R_drv = 2 Ω dan R_G = 10 Ω menggerakkan IGBT (R_G(int) = 3 Ω, Q_g = 120 nC) pada f_sw = 25 kHz. Hitung I_pk dan daya resistor R_G! [Jawaban: I_pk = 20 / (10+3+2) = 1,33 A; P_total = 120×10^-9 × 20 × 25000 = 60 mW; P_RG = 60 mW × (10/15) = 40 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi konsep Q_g dari Bab 7.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang resistor SMD 0402 biasa tanpa margin daya pulsa untuk menggerakkan gerbang IGBT daya.</p>

  </details>

  <details>
  <summary><h3>C. Pemisahan R_G(on) dan R_G(off) menggunakan dioda paralel</h3></summary>
  <p><strong>Catatan:</strong> Praktik standar driver diskrit jembatan-H.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyetel kecepatan penyalaan dan pemadaman secara independen untuk mengoptimalkan E_on, EMI, dan overshoot V_CE.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>R_G(on) dipasang seri langsung dari output driver ke Gate</li>
<li>Jalur R_G(off) dipasang paralel melalui dioda Schottky kecil (anoda ke Gate, katoda ke driver)</li>
<li>Memungkinkan R_G(off) lebih kecil untuk menekan parasitic turn-on tanpa memperparah I_rr saat turn-on</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan dua jalur resistor terpisah, desainer bisa memperlembut turn-on (untuk meredam arus pemulihan dioda lawan) sekaligus menjaga impedansi jalur OFF tetap rendah agar kebal terhadap crosstalk Miller.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih R_G(on) sesuai target dI/dt dan softness pemulihan dioda lawan.</li><li>Pilih R_G(off) untuk menyeimbangkan overshoot L_σ×di/dt dan kekebalan Miller.</li><li>Tambahkan dioda Schottky berarus pulsa memadai (misal 1–2 A) seri dengan R_G(off).</li><li>Catat bahwa saat turn-off, kedua resistor bekerja paralel sehingga R_eff(off) = R_G(on) || R_G(off).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika R_G(on) = 15 Ω dan cabang OFF memakai R_d = 10 Ω seri dioda Schottky (asumsi V_F ≈ 0,4 V diabaikan untuk resistansi diferensial), berapa resistansi paralel efektif R_eff(off)? [Jawaban: R_eff(off) = (15 × 10) / (15 + 10) = 6,0 Ω.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti kendali di/dt dari Bab 8.C dan Bab 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang terbalik polaritas dioda paralel sehingga turn-on menjadi sangat cepat dan merusak dioda lawan.</p>

  </details>

  <details>
  <summary><h3>D. Active Miller Clamp dan resistor pull-down proteksi statis</h3></summary>
  <p><strong>Catatan:</strong> Pengamanan gerbang untuk jembatan inverter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fungsi rangkaian Active Miller Clamp sebagai alternatif hemat biaya terhadap catu gerbang negatif.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Miller clamp memintas Gate langsung ke Emitter setelah V_GE turun di bawah ambang ~2 V</li>
<li>Jalur pintas berimpedansi rendah ini membuang arus C_rss × dV/dt tanpa melewati R_G(off)</li>
<li>Resistor pull-down G-E (10 kΩ) menjaga IGBT tetap mati saat IC driver kehilangan daya</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak IC driver IGBT modern mengintegrasikan transistor Miller clamp internal sehingga desainer cukup menggunakan catu unipolar +15 V / 0 V sambil tetap aman dari shoot-through akibat dV/dt tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Sambungkan pin CLAMP langsung ke pin Gate (sependek mungkin di PCB).</li><li>Verifikasi ambang aktivasi clamp (umumnya ~1,5–2,0 V).</li><li>Tetap pasang resistor pull-down 10 kΩ dekat pin G-E TO-247.</li><li>Lakukan uji double-pulse pada suhu tinggi untuk memastikan V_GE tetap di bawah V_GE(th).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada FGH40N60SMD saat terjadi arus Miller puncak I_M = 0,5 A, berapa lonjakan tegangan gerbang jika Active Miller Clamp memiliki R_on = 1,5 Ω dibanding melewati R_G(off) = 10 Ω? [Jawaban: Dengan Miller Clamp: 0,5 × 1,5 = 0,75 V (sangat aman di bawah V_GE(th)); tanpa clamp: 0,5 × 10 = 5,0 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat solusi crosstalk Miller pada Bab 7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan resistor pull-down G-E sehingga IGBT menyala sesaat saat catu kontrol baru menyala (power-up).</p>

  </details>

  <details>
  <summary><h3>E. Catu daya bootstrap untuk driver sisi-atas (high-side)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada inverter satu-fasa dan motor drive 3-fasa diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kapasitas minimum kapasitor bootstrap agar V_GE sisi-atas tidak merosot saat siklus ON panjang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Catu bootstrap mengisi kapasitor saat IGBT sisi-bawah aktif (node switching ditarik ke 0 V)</li>
<li>Kapasitor harus memasok Q_g, arus bocor driver, dan arus bocor dioda bootstrap</li>
<li>Gunakan dioda bootstrap berkecepatan tinggi dengan tegangan blok ≥V_DC + margin</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika kapasitor bootstrap terlalu kecil, tegangan V_BS akan turun di bawah batas UVLO IC driver atau menurunkan V_GE sehingga V_CE(sat) IGBT sisi-atas melonjak tajam.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung muatan total per siklus: Q_tot = Q_g + (I_qbs + I_cbs) × T_on(max).</li><li>Tetapkan batas droop tegangan yang diizinkan (umumnya ΔV_BS ≤ 0,5–1,0 V).</li><li>Hitung C_boot ≥ Q_tot / ΔV_BS (tambahkan margin 2–3× untuk penurunan nilai kapasitor terhadap DC bias).</li><li>Batasi duty cycle maksimum &lt;100% agar bootstrap selalu sempat diisi ulang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Driver sisi-atas harus memasok Q_g = 120 nC dan arus diam I_q = 150 µA selama waktu ON maksimum T_on = 100 µs dengan batas droop ΔV_BS = 0,5 V. Berapa nilai C_boot minimum teoretis? [Jawaban: Q_tot = 120 nC + (150×10^-6 × 100×10^-6) = 135 nC; C_boot ≥ 135 nC / 0,5 V = 0,27 µF (dalam praktik pilih ≥1–2,2 µF).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada skematik inverter jembatan-H (Bab 19) dan tiga-fasa (Bab 20).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dioda bootstrap 1N4007 biasa yang lambat pada bus 400–600 V sehingga dioda panas dan gagal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Dioda Antiparalel (Freewheeling Diode) Terintegrasi vs Eksternal</h2></summary>

<p><em>Konteks bab:</em> Membahas karakterisasi, rating termal, dan interaksi pemulihan balik dioda freewheeling pada IGBT diskrit TO-247.</p>

  <details>
  <summary><h3>A. Mengapa IGBT memerlukan dioda antiparalel pada beban induktif</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas modul enam-pak atau half-bridge terintegrasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan lintasan arus balik motor/induktor selama dead-time dan ketika polaritas tegangan berbalik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>IGBT tidak memiliki body diode intrinsik yang mampu menghantarkan arus balik</li>
<li>Saat sakelar atas mati, arus induktor fasa motor berlanjut melalui dioda bawah (freewheeling)</li>
<li>Tanpa dioda antiparalel, arus induktif langsung membangkitkan tegangan tinggi destruktif di C-E</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada setiap kaki jembatan inverter induktif, dioda antiparalel mutlak diperlukan agar kontinuitas arus beban tetap terjaga di seluruh kuadran operasi motor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan setiap sakelar inverter memiliki dioda antiparalel (internal co-packed atau eksternal).</li><li>Pilih tegangan balik dioda V_RRM minimal sama dengan V_CES IGBT (600/650/1200 V).</li><li>Pastikan waktu pemulihan balik t_rr cocok dengan kecepatan switching IGBT.</li><li>Verifikasi suhu sambungan dioda berada di bawah T_vjmax saat mode regeneratif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada motor drive dengan faktor daya cos φ = 0,8, apakah dioda antiparalel menghantarkan arus saat motor menarik daya? Bagaimana saat pengereman regeneratif? [Jawaban: Ya pada kedua kondisi; saat motor menarik daya, dioda mengalirkan arus balik induktif selama dead-time dan segmen beda fasa, sedangkan saat pengereman regeneratif dioda menanggung porsi arus yang jauh lebih besar.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar untuk memahami desain termal dioda di subbab D dan Bab 19–20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap arus motor hanya mengalir melalui IGBT saat motor berputar normal.</p>

  </details>

  <details>
  <summary><h3>B. Parameter penting dioda: V_F, t_rr, Q_rr, I_rr, dan softness factor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada interpretasi datasheet DuoPack diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa dioda soft-recovery lebih disukai daripada dioda snappy pada sistem switching keras.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_F menentukan rugi konduksi dioda saat freewheeling</li>
<li>Q_rr dan I_rr menentukan besar tambahan rugi E_on pada IGBT lawan</li>
<li>Dioda snappy (dI/dt jatuh terlalu curam) menimbulkan dering tegangan dan EMI parah</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teknologi dioda seperti RAPID 1 pada IKW40N65ES5 dan Emitter Controlled HE pada IKW25N120T2 dirancang untuk memadukan pemulihan cepat dengan peluruhan arus balik yang halus (soft recovery).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan V_F pada arus nominal dan suhu tinggi (125–150 °C).</li><li>Periksa Q_rr dan t_rr pada laju dI_F/dt mendekati desain.</li><li>Amati bentuk gelombang pemulihan balik: pastikan peluruhan I_rr tidak tajam mendadak.</li><li>Evaluasi dampak Q_rr terhadap disipasi total IGBT lawan: P_rec_IGBT ≈ Q_rr × V_DC × f_sw.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah dioda freewheeling memiliki Q_rr = 0,5 µC (ilustrasi suhu panas) pada bus V_DC = 400 V dan frekuensi switching 20 kHz. Berapa perkiraan daya tambahan yang muncul akibat muatan pemulihan balik tersebut? [Jawaban: P_rr ≈ 0,5×10^-6 × 400 × 20000 = 4,0 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan hubungan langsung Q_rr dengan lonjakan E_on di Bab 8.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih dioda hanya berdasarkan V_F terendah tanpa memeriksa Q_rr dan t_rr.</p>

  </details>

  <details>
  <summary><h3>C. Dioda co-packed internal (DuoPack) vs dioda eksternal SiC Schottky</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada optimalisasi rugi inverter diskrit 600–650 V.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kepraktisan DuoPack silikon dengan kombinasi IGBT tunggal (IGW50N65H5) + dioda eksternal SiC Schottky.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>DuoPack menghemat ruang PCB, biaya komponen, dan induktansi loop C-E internal</li>
<li>Dioda SiC Schottky tidak memiliki Q_rr pembawa minoritas sehingga E_on turun drastis</li>
<li>Kombinasi eksternal membutuhkan dua paket TO-247/TO-220 berdekatan untuk menekan L_σ</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk aplikasi hard-switching frekuensi tinggi (25–50 kHz) seperti PFC atau inverter surya, memadukan IGBT tanpa dioda (IGW50N65H5) dengan dioda SiC Schottky dapat memangkas E_on secara signifikan dibanding silikon co-packed.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Evaluasi apakah rugi E_on akibat Q_rr mendominasi anggaran daya.</li><li>Bandingkan biaya tambahan dioda SiC + area PCB dengan penghematan ukuran heatsink.</li><li>Jika memakai dioda eksternal, letakkan katoda-anoda sedekat mungkin dengan pin C-E IGBT.</li><li>Jika memakai DuoPack, pastikan dioda internal rated penuh (full current rated).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika mengganti dioda silikon co-packed dengan dioda SiC Schottky memangkas E_on dari 1,30 mJ ke 0,55 mJ pada f_sw = 30 kHz, berapa penghematan daya per sakelar? [Jawaban: ΔP = (1,30 - 0,55)×10^-3 × 30000 = 22,5 W per IGBT.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Relevan untuk keputusan arsitektur UPS dan PFC pada Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda eksternal jauh di ujung lain PCB sehingga menambah induktansi loop pemulihan.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan R_θJC dioda internal vs R_θJC IGBT</h3></summary>
  <p><strong>Catatan:</strong> Data terverifikasi dari FGH40N60SMD dan STGW30NC60VD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung batas suhu sambungan dioda internal secara terpisah karena hambatan termalnya jauh lebih besar dari IGBT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>FGH40N60SMD: R_θJC IGBT = 0,43 °C/W vs R_θJC dioda = 1,5 °C/W (3,5× lebih besar)</li>
<li>STGW30NC60VD: R_θJC IGBT = 0,5 °C/W vs R_θJC dioda = 1,5 °C/W (3× lebih besar)</li>
<li>Die dioda biasanya jauh lebih kecil daripada die IGBT dalam satu kemasan TO-247</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena R_θJC dioda 3 kali lipat lebih besar, dioda internal dapat mencapai suhu maksimumnya lebih dulu dibanding IGBT saat beban memiliki faktor daya rendah atau mode regeneratif berat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya total dioda P_D (konduksi V_F×I_avg + r_D×I_rms^2 + rugi pemulihan).</li><li>Hitung kenaikan suhu dioda: ΔT_JC(diode) = P_D × R_θJC(diode).</li><li>Bandingkan T_J(diode) = T_C + ΔT_JC(diode) terhadap batas T_vjmax.</li><li>Verifikasi keduanya (IGBT dan dioda) aman secara terpisah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada STGW30NC60VD (R_θJC IGBT = 0,5 °C/W, dioda = 1,5 °C/W) dengan T_C = 90 °C, jika P_IGBT = 40 W dan P_diode = 20 W, berapa suhu sambungan masing-masing die? [Jawaban: T_J(IGBT) = 90 + (40×0,5) = 110 °C; T_J(diode) = 90 + (20×1,5) = 120 °C (dioda lebih panas meski dayanya setengahnya!).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan pada analisis termal sistem lengkap di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap T_J dioda selalu sama dengan T_J IGBT karena berada dalam satu paket plastik TO-247.</p>

  </details>

  <details>
  <summary><h3>E. Rating arus lonjakan non-repetitif I_FSM pada dioda freewheeling</h3></summary>
  <p><strong>Catatan:</strong> Analisis ketahanan arus start-up dan gangguan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan dioda mampu menahan arus kejut sesaat saat pengisian awal bus atau hubung singkat AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>STGW30NC60VD: I_F = 30 A RMS (25 °C), I_FSM = 120 A (pulsa sinus 10 ms)</li>
<li>I_FSM adalah batas satu kali/jarang, bukan arus kerja kontinu</li>
<li>Rangkaian pre-charge diperlukan agar arus pengisian kapasitor DC-link tidak melampaui I_FSM</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kegagalan dioda akibat arus kejut inrush atau gangguan AC jarang memicu proteksi desaturasi IGBT secara langsung karena arus tidak melewati kanal IGBT yang sedang aktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa durasi pulsa acuan I_FSM (umumnya 10 ms untuk 50 Hz atau 8,3 ms untuk 60 Hz).</li><li>Hitung arus puncak pengisian awal kapasitor bus: I_peak = V_AC(peak) / R_precharge.</li><li>Pastikan I_peak &lt; 80% I_FSM.</li><li>Sertakan proteksi sekring cepat atau thermistor NTC/relay bypass untuk inrush.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika bus 230 V AC (puncak ≈ 325 V) mengisi kapasitor DC-link melalui dioda STGW30NC60VD (I_FSM = 120 A), berapa nilai minimum resistor pre-charge agar arus puncak ≤ 50% I_FSM (60 A)? [Jawaban: R_precharge ≥ 325 V / 60 A ≈ 5,4 Ω (praktik: pilih 10–47 Ω tahan daya).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi catatan penting pada desain power stage inverter Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan kapasitor bus DC besar langsung ke jembatan dioda tanpa pembatas arus inrush.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Rugi Konduksi vs Rugi Pensaklaran dan Anggaran Daya Total</h2></summary>

<p><em>Konteks bab:</em> Menyatukan model linear V_CE0 + r_CE dan energi switching E_ts ke dalam anggaran daya menyeluruh untuk beban DC maupun inverter sinus SPWM.</p>

  <details>
  <summary><h3>A. Persamaan rugi konduksi beban DC (duty cycle konstan)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi untuk sakelar buck/boost/PFC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung rugi konduksi rata-rata IGBT pada arus konstan atau gelombang trapesium.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>P_cond = D × (V_CE0 × I_C(avg) + r_CE × I_C(rms)^2)</li>
<li>Untuk gelombang kotak rata: P_cond = D × V_CE(sat) × I_C</li>
<li>Pastikan V_CE0 dan r_CE diambil pada suhu operasi target</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemisahan arus rata-rata dan arus RMS dalam rumus konduksi mencegah kesalahan besar ketika riak arus induktor (ripple) cukup besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung duty cycle kerja D.</li><li>Hitung arus rata-rata dan RMS selama interval ON.</li><li>Substitusi ke V_CE0 × I_avg + r_CE × I_rms^2.</li><li>Bandingkan dengan perkiraan cepat D × V_CE(sat) × I_avg.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah boost PFC menggunakan IGBT dengan V_CE0 = 1,0 V, r_CE = 20 mΩ, D = 0,4, I_avg_on = 25 A, dan I_rms_on = 26 A. Hitung rugi konduksi rata-ratanya! [Jawaban: P_cond = 0,4 × (1,0×25 + 0,02×26^2) = 0,4 × (25 + 13,52) = 15,41 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung pada penyusunan anggaran daya Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan daya konduksi saat ON tanpa menyertakan faktor duty cycle D.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan rugi konduksi inverter sinus (SPWM)</h3></summary>
  <p><strong>Catatan:</strong> Rumus analitik standar industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pembagian rugi konduksi antara IGBT dan dioda antiparalel sebagai fungsi indeks modulasi M dan faktor daya cos φ.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>P_cond(IGBT) = (V_CE0×I_pk/2)×(1/π + M×cosφ/4) + (r_CE×I_pk^2/2)×(1/4 + 2×M×cosφ/(3π))</li>
<li>Pada faktor daya mendekati 1 (beban resistif/grid), porsi arus dominan lewat IGBT</li>
<li>Pada faktor daya rendah (motor tanpa beban), porsi arus dioda antiparalel meningkat</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan analitik SPWM menunjukkan secara jelas mengapa satu perangkat bisa bekerja jauh lebih panas atau lebih dingin bergantung pada apakah inverter menggerakkan beban resistif (UPS) atau induktif (motor).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus puncak fasa I_pk = √2 × I_rms.</li><li>Tentukan indeks modulasi M (0–1) dan faktor daya beban cos φ.</li><li>Hitung P_cond(IGBT) dan P_cond(diode) secara terpisah.</li><li>Verifikasi ulang saat kondisi cos φ = 0 (uji arus reaktif/stall) bila relevan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk inverter SPWM dengan I_pk = 28,3 A (20 A RMS), M = 0,8, cos φ = 0,85, V_CE0 = 0,9 V, dan r_CE = 15 mΩ, hitung perkiraan P_cond(IGBT)! [Jawaban: Suku-1 = (0,9×28,3/2)×(0,3183 + 0,17) = 12,735 × 0,4883 = 6,22 W; Suku-2 = (0,015×800,89/2)×(0,25 + 0,1443) = 6,007 × 0,3943 = 2,37 W; Total P_cond ≈ 8,59 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada studi kasus motor drive Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi konduksi tiap IGBT selalu dibagi rata 50% tetap tanpa memandang faktor daya cos φ.</p>

  </details>

  <details>
  <summary><h3>C. Persamaan rugi pensaklaran inverter sinus</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada integrasi setengah gelombang arus sinus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung daya switching rata-rata P_sw per sakelar IGBT pada modulasi SPWM.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Setiap sakelar hanya menghantarkan arus pada setengah periode fundamental (1/2 siklus)</li>
<li>Rata-rata arus setengah gelombang sinus adalah I_pk / π</li>
<li>Rumus cepat: P_sw(IGBT) ≈ (f_sw / π) × (E_on + E_off) pada I_pk dan V_DC kerja</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendekatan (f_sw / π) × E_ts(I_pk) memberikan estimasi yang sangat akurat bila kurva energi switching terhadap arus mendekati linear dan frekuensi carrier f_sw jauh lebih tinggi dari frekuensi output f_out.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus puncak I_pk = √2 × I_rms.</li><li>Ambil E_ts(I_pk) yang diskalakan ke V_DC aktual dan suhu kerja tinggi.</li><li>Hitung P_sw = (f_sw × E_ts(I_pk)) / π.</li><li>Tambahkan dengan P_cond untuk mendapatkan daya total per IGBT.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IGBT dalam inverter sinus bekerja pada f_sw = 20 kHz dengan E_ts yang sudah diskalakan ke I_pk dan T_J tinggi sebesar 1,2 mJ. Berapa daya rugi switching rata-rata per sakelar? [Jawaban: P_sw = (20000 × 0,0012) / π = 24 / 3,1416 ≈ 7,64 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penghitungan efisiensi inverter di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung P_sw tanpa faktor pembagi π pada arus sinus sehingga rugi switching menggelembung lebih dari 3×.</p>

  </details>

  <details>
  <summary><h3>D. Total disipasi daya per sakelar dan rasio konduksi vs switching</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi titik optimum frekuensi kerja.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis komposisi rugi total untuk memutuskan apakah desain lebih tepat menggunakan IGBT low-V_CE(sat) atau high-speed.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>P_total = P_cond + P_sw + P_gate + P_leak</li>
<li>P_gate dan P_leak biasanya &lt;0,5 W sehingga sering dapat diabaikan dibanding P_cond + P_sw</li>
<li>Titik seimbang ideal sering terjadi saat P_cond ≈ P_sw</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memeriksa rasio P_cond terhadap P_sw langsung memberi tahu arah optimasi: jika P_sw jauh lebih besar, turunkan frekuensi atau pilih seri cepat; jika P_cond jauh lebih besar, pilih V_CE(sat) lebih rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Jumlahkan P_cond dan P_sw pada beban penuh.</li><li>Hitung persentase masing-masing komponen.</li><li>Jika P_sw &gt; 70%, pertimbangkan seri H5/S5 atau kurangi f_sw.</li><li>Jika P_cond &gt; 70%, pertimbangkan arus lebih besar atau seri T2.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada motor drive 1200 V, ditemukan P_cond = 22 W dan P_sw = 8 W pada f_sw = 4 kHz. Berapa persen porsi konduksi, dan seri teknologi mana yang lebih sesuai? [Jawaban: P_total = 30 W; P_cond = 22/30 = 73,3%. Seri ber-V_CE(sat) rendah (seperti TrenchStop 2 / IKW25N120T2) lebih tepat daripada seri high-speed.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Langsung digunakan dalam seleksi perangkat Bab 18 dan 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya fokus menurunkan satu jenis rugi tanpa memperhatikan total P_cond + P_sw.</p>

  </details>

  <details>
  <summary><h3>E. Menghitung rugi total inverter 3-fasa dan efisiensi tahap daya</h3></summary>
  <p><strong>Catatan:</strong> Integrasi 6 IGBT dan 6 dioda diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung efisiensi konversi daya tahap jembatan 3-fasa dari rugi total seluruh sakelar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Inverter 3-fasa memiliki 6 buah IGBT dan 6 buah dioda freewheeling</li>
<li>P_loss_total = 6 × (P_IGBT + P_diode)</li>
<li>η = P_out / (P_out + P_loss_total)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemahaman efisiensi menyeluruh tidak hanya penting untuk spesifikasi pemasaran, melainkan menentukan jumlah total panas yang harus dibuang keluar dari casing panel inverter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung P_IGBT = P_cond(IGBT) + P_sw(IGBT).</li><li>Hitung P_diode = P_cond(diode) + P_rec(diode).</li><li>Kalikan jumlah keduanya dengan 6 untuk jembatan tiga-fasa penuh.</li><li>Hitung efisiensi dan verifikasi terhadap kebutuhan ventilasi enclosure.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Inverter 3-fasa menghasilkan daya keluaran P_out = 5,5 kW. Jika masing-masing IGBT merugi 20 W dan tiap dioda merugi 5 W, berapa rugi total jembatan dan efisiensinya (di luar rugi kontrol/filter)? [Jawaban: P_loss = 6 × (20 + 5) = 150 W; η = 5500 / (5500 + 150) ≈ 97,35%.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi studi kasus motor drive tiga-fasa di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan rugi satu sakelar dengan 3 (jumlah fasa) alih-alih 6 (jumlah sakelar total).</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Impedansi Termal Perangkat Diskrit (R_θJC, R_θJA), T_vjmax, dan Derating Arus</h2></summary>

<p><em>Konteks bab:</em> Merancang jalur pembuangan panas paket TO-247 dari die silikon ke heatsink dan udara sekitar tanpa menyentuh paket modul baseplate.</p>

  <details>
  <summary><h3>A. Rangkaian ekuivalen termal steady-state (T_J → T_C → T_H → T_A)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada pemasangan tunggal TO-247 dengan isolator dan heatsink.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu sambungan T_J dari hambatan termal sambungan-ke-casing (R_θJC), antarmuka (R_θCS), dan heatsink-ke-udara (R_θSA).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>T_J = T_A + P_total × (R_θJC + R_θCS + R_θSA)</li>
<li>FGH40N60SMD: R_θJC = 0,43 °C/W; R_θJA = 40 °C/W (tanpa heatsink)</li>
<li>STGW30NC60VD: R_θJC = 0,5 °C/W; R_θJA = 50 °C/W</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>R_θJA sebesar 40–50 °C/W menunjukkan bahwa paket TO-247 tanpa heatsink hanya sanggup membuang ~2–3 W secara kontinu sebelum suhu sambungan mendekati batas maksimumnya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan suhu udara sekitar terburuk di dalam casing (T_A, misal 50 °C).</li><li>Pilih target suhu sambungan aman T_J(target) ≤ T_vjmax - 25 °C.</li><li>Hitung kebutuhan R_θSA maksimum: R_θSA ≤ (T_J - T_A)/P_total - R_θJC - R_θCS.</li><li>Jika memasang banyak TO-247 pada satu heatsink bersama, jumlahkan seluruh daya ke R_θSA.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah FGH40N60SMD (R_θJC = 0,43 °C/W, T_Jmax = 175 °C) membuang P = 40 W di udara T_A = 50 °C dengan bantalan isolator R_θCS = 0,5 °C/W. Berapa R_θSA maksimum agar T_J ≤ 140 °C? [Jawaban: R_θtotal = (140-50)/40 = 2,25 °C/W; R_θSA ≤ 2,25 - 0,43 - 0,5 = 1,32 °C/W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam desain heatsink Bab 19 dan 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan R_θCS (isolator mika/silikon) yang sering lebih besar dari R_θJC itu sendiri.</p>

  </details>

  <details>
  <summary><h3>B. Rating P_tot pada T_C = 25 °C vs derating linear hingga T_vjmax</h3></summary>
  <p><strong>Catatan:</strong> Pembacaan data nyata FGH40N60SMD dan STGW30NC60VD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa angka P_tot = 349 W pada T_C = 25 °C tidak mungkin dicapai di aplikasi normal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>FGH40N60SMD: P_D = 349 W (T_C = 25 °C) turun menjadi 174 W (T_C = 100 °C)</li>
<li>Faktor derating linear: 1 / R_θJC = 2,33 W/°C</li>
<li>Semakin panas heatsink, semakin kecil sisa kapasitas daya perangkat</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Batas daya maksimum pada T_C = 25 °C dihitung dari (T_vjmax - 25 °C) / R_θJC dan mengandaikan heatsink tak terhingga besarnya yang menjaga casing tetap dingin 25 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya terizin pada suhu casing kerja nyata: P_max(T_C) = (T_vjmax - T_C) / R_θJC.</li><li>Verifikasi konsistensi dengan angka datasheet pada T_C = 100 °C.</li><li>Pastikan P_total desain memiliki margin ≥30% di bawah P_max(T_C).</li><li>Jika tidak cukup, turunkan T_C (perbesar heatsink/kipas) atau paralelkan perangkat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada STGW30NC60VD (P_tot = 250 W @ 25 °C, R_θJC = 0,5 °C/W, T_Jmax = 150 °C), berapa daya maksimum yang diizinkan jika suhu casing heatsink mencapai T_C = 100 °C? [Jawaban: P_max(100 °C) = (150 - 100) / 0,5 = 100 W.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman I_C(25 °C) vs I_C(100 °C) di Bab 1.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai P_tot 25 °C sebagai bukti bahwa satu TO-247 mampu membuang 300 W di udara ruangan.</p>

  </details>

  <details>
  <summary><h3>C. Material antarmuka termal (TIM) dan isolasi elektrik TO-247</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada tab kolektor bertegangan tinggi TO-247.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih bantalan isolasi yang seimbang antara kekuatan tembus dielektrik dan hambatan termal R_θCS.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tab logam belakang TO-247 terhubung langsung ke Collector (tegangan bus 400–800 V DC!)</li>
<li>Isolator diperlukan jika beberapa sakelar berbagi satu heatsink terbumi</li>
<li>Pilihan umum: pad alumina (Al2O3)/AlN + pasta termal atau pad silikon/polyimide</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemasangan tanpa isolator pada heatsink bersama akan langsung menyebabkan hubung singkat bus DC bila sakelar atas dan bawah dipasang berdampingan; sebaliknya, isolator terlalu tebal dapat memperparah R_θCS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi apakah heatsink terhubung ke ground pelindung (PE) atau mengambang.</li><li>Pilih isolator dengan rating isolasi minimal 2,5–4 kV RMS untuk kelas 600–1200 V.</li><li>Gunakan bushing isolasi untuk sekrup pengencang agar tidak menembus tab logam.</li><li>Kencangkan torsi baut sesuai rekomendasi pabrikan TO-247 (umumnya ~0,6–0,8 Nm).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pad isolator polimer menambah R_θCS = 0,8 °C/W dibanding pad keramik AlN dengan R_θCS = 0,2 °C/W, berapa kenaikan suhu sambungan T_J ekstra pada disipasi 50 W? [Jawaban: ΔT_J = 50 W × (0,8 - 0,2) = +30 °C lebih panas.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Kritis untuk keamanan mekanis inverter dan motor drive (Bab 19–20).</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang bushing plastik pada sekrup baut TO-247 sehingga tab Collector tetap terhubung singkat ke heatsink.</p>

  </details>

  <details>
  <summary><h3>D. Impedansi termal transien Z_θJC untuk pulsa arus pendek</h3></summary>
  <p><strong>Catatan:</strong> Membahas overload start-up motor dan arus puncak singkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan kurva Z_θJC(t_p, D) untuk mengetahui kenaikan suhu sesaat saat motor mulai berputar (start-up).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada pulsa sangat pendek (ms hingga µs), kapasitas panas die menyerap energi tanpa langsung mencapai heatsink</li>
<li>Z_θJC(t_p) jauh lebih kecil daripada nilai steady-state R_θJC</li>
<li>Semakin besar duty cycle D, semakin dekat Z_θJC ke R_θJC</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitas termal sementara ini memungkinkan inverter motor menangani torsi start-up 150–200% arus nominal selama beberapa detik atau milidetik tanpa harus menggunakan perangkat berdimensi raksasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan daya pulsa puncak P_pulse dan durasi pulsa t_p.</li><li>Baca nilai Z_θJC dari kurva datasheet untuk t_p dan duty cycle relevan.</li><li>Hitung lonjakan suhu sesaat: ΔT_J(pulse) = P_pulse × Z_θJC.</li><li>Pastikan T_C + ΔT_J(pulse) tetap di bawah T_vjmax.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat beban lonjakan berlangsung selama 1 ms dengan daya pulsa 300 W, jika kurva datasheet menunjukkan Z_θJC(1 ms, single pulse) = 0,10 °C/W pada T_C = 100 °C, berapa lonjakan suhu sambungan sesaat? [Jawaban: ΔT_J = 300 × 0,10 = 30 °C; T_J puncak = 100 + 30 = 130 °C (aman di bawah 175 °C).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan toleransi beban berlebih motor drive di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan R_θJC steady-state untuk pulsa start-up 1 ms sehingga desain terlalu mahal dan besar.</p>

  </details>

  <details>
  <summary><h3>E. Pencegahan thermal runaway akibat umpan balik positif rugi</h3></summary>
  <p><strong>Catatan:</strong> Analisis iteratif T_J vs P_total.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menguji stabilitas termal sistem pada suhu lingkungan tertinggi agar rugi panas tidak melonjak tanpa henti.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_CE(sat) pada TrenchStop/Field-Stop dan E_off meningkat seiring suhu T_J</li>
<li>Jika gradien kenaikan panas dP/dT_J melebihi kemampuan buang heatsink 1/R_θJA_tot, terjadi thermal runaway</li>
<li>Solusi: turunkan R_θSA atau pilih perangkat ber-E_off rendah</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Stabilitas termal mensyaratkan titik potong garis disipasi perangkat P(T_J) berada di bawah garis kapasitas pembuangan heatsink (T_J - T_A)/R_θJA_tot dengan margin aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung P_total pada T_J = 100 °C lalu hitung ulang T_J baru.</li><li>Ulangi iterasi dengan nilai V_CE(sat), E_on, dan E_off pada T_J baru.</li><li>Pastikan selisih T_J antar-iterasi mengecil dan konvergen.</li><li>Jika T_J terus mendaki mendekati T_vjmax, perbesar heatsink atau kurangi frekuensi switching.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sistem memiliki R_θtot = 2,0 °C/W dan T_A = 40 °C. Pada T_J = 120 °C, P_loss = 40 W (seimbang). Jika suhu naik ke 140 °C, rugi naik menjadi 52 W. Apakah sistem masih stabil secara termal? [Jawaban: Kemampuan buang heatsink pada 140 °C = (140-40)/2,0 = 50 W &lt; 52 W (tidak stabil! Risiko thermal runaway).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup analisis termal sebelum masuk ke proteksi hubung singkat di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya mengevaluasi suhu sambungan satu kali tanpa memperbarui nilai rugi E_off dan V_CE(sat) di suhu baru.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Ketahanan Hubung Singkat (t_SC, I_SC), Desaturasi, dan Latch-Up Parasitik</h2></summary>

<p><em>Konteks bab:</em> Membahas ketahanan bawaan IGBT saat terjadi hubung singkat keras (SC Type 1), perancangan rangkaian deteksi desaturasi, dan pencegahan latch-up.</p>

  <details>
  <summary><h3>A. Arti spesifikasi short-circuit withstand time t_SC = 10 µs</h3></summary>
  <p><strong>Catatan:</strong> Data terverifikasi dari IKW25N120T2 dan IKW15N120H3.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan batasan operasional ketahanan hubung singkat 10 µs pada inverter motor industri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>IKW25N120T2: t_SC = 10 µs (V_CC ≤ 600 V)</li>
<li>IKW15N120H3: t_SC = 10 µs, I_SC = 52 A @ V_CC ≤ 600 V, V_GE = 15 V, T_vj = 175 °C</li>
<li>Syarat jumlah maksimum: &lt;1000 kali kejadian seumur hidup dengan jeda ≥1,0 detik</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IGBT motor drive sengaja dirancang tahan hubung singkat sekitar 10 µs sehingga IC driver punya cukup waktu mendeteksi lonjakan arus dan mematikan sakelar secara terkendali (*soft turn-off*).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan t_SC perangkat lebih besar daripada total waktu deteksi + blanking + soft turn-off.</li><li>Catat bahwa menaikkan V_GE di atas 15 V akan menaikkan I_SC dan memangkas t_SC secara drastis.</li><li>Catat bahwa perangkat high-speed ekstrem mungkin tidak memiliki rating t_SC 10 µs.</li><li>Periksa batas suhu awal dan tegangan bus maksimum yang disyaratkan rating t_SC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rangkaian proteksi desaturasi memerlukan waktu blanking 2 µs, delay komparator 0,5 µs, dan soft turn-off 3 µs, berapa total waktu pemutusan dan apakah aman untuk IKW15N120H3 (t_SC = 10 µs)? [Jawaban: Total waktu = 2 + 0,5 + 3 = 5,5 µs &lt; 10 µs (aman dengan margin 4,5 µs).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar perancangan rangkaian DESAT di subbab B dan C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira semua IGBT 600–650 V otomatis memiliki rating hubung singkat 10 µs seperti seri T2/H3.</p>

  </details>

  <details>
  <summary><h3>B. Prinsip deteksi desaturasi (DESAT) menggunakan V_CE</h3></summary>
  <p><strong>Catatan:</strong> Metode proteksi hubung singkat standar IGBT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana lonjakan tegangan V_CE di atas ambang 6–9 V menandakan IGBT keluar dari saturasi akibat arus berlebih.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat operasi normal ON, V_CE = V_CE(sat) ≈ 1,5–2,5 V</li>
<li>Saat hubung singkat terjadi, arus melompat ke I_SC dan V_CE naik cepat menuju V_DC</li>
<li>Dioda tegangan tinggi dan komparator internal IC driver memicu fault bila V_CE &gt; V_DESAT (tipikal 7–9 V)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proteksi DESAT jauh lebih sederhana dan cepat dibanding sensor arus shunt eksternal di tiap kaki jembatan karena langsung memantau kondisi tegangan setiap die IGBT secara individual.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang dioda cepat tegangan tinggi (rating ≥V_DC + margin, misal 600–1200 V) dari pin DESAT ke Collector.</li><li>Tambahkan resistor seri pembatas arus ke pin DESAT.</li><li>Pasang kapasitor blanking (C_blank) untuk menentukan waktu tunda deteksi.</li><li>Tetapkan ambang deteksi di atas V_CE(sat) puncak beban normal tetapi cukup rendah agar cepat bereaksi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah IC driver memiliki ambang DESAT = 7 V, arus pengisian internal I_CHG = 250 µA, dan tegangan jatuh dioda HV + resistor sekitar 1 V. Jika memakai kapasitor C_blank = 100 pF, perkirakan waktu blanking teoretis! [Jawaban: t_blank = C_blank × V_DESAT / I_CHG = (100×10^-12 × 7) / 250×10^-6 = 2,8 µs.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dipadukan dengan teknik soft turn-off di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai waktu blanking terlalu pendek (&lt;0,5 µs) sehingga menimbulkan trip palsu setiap kali IGBT baru menyala.</p>

  </details>

  <details>
  <summary><h3>C. Soft turn-off dan penjepitan tegangan gerbang saat hubung singkat</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kerusakan tegangan tinggi saat memutus arus besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa mematikan arus hubung singkat I_SC secara mendadak memakai R_G(off) normal dapat merusak IGBT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Memutus I_SC (4–6× arus nominal) dengan cepat menciptakan dI/dt ekstrem</li>
<li>Overshoot V_CE = V_DC + L_σ × dI/dt dapat melampaui BV_CES</li>
<li>Soft turn-off mengosongkan gerbang perlahan melalui resistor besar agar V_CE tetap terkendali</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat kondisi hubung singkat, V_GE dapat terdorong naik melampaui +15 V melalui arus Miller; dioda clamp antara Gate dan V_CC driver sangat penting untuk menjaga I_SC tidak melonjak lebih tinggi lagi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Aktifkan fitur soft turn-off (atau 2-level turn-off) pada IC driver saat DESAT terdeteksi.</li><li>Pasang dioda Schottky cepat dari Gate ke rel +15 V untuk menahan lonjakan V_GE di atas 15 V.</li><li>Pastikan total durasi soft turn-off selesai sebelum batas t_SC = 10 µs terlampaui.</li><li>Kirim sinyal fault ke mikrokontroler untuk mematikan seluruh pasangan PWM.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika arus hubung singkat adalah 120 A pada loop PCB L_σ = 40 nH, bandingkan overshoot tegangan jika dimatikan keras dalam 30 ns vs soft turn-off dalam 400 ns! [Jawaban: Mati keras: 40×10^-9 × (120 / 30×10^-9) = 160 V. Soft turn-off: 40×10^-9 × (120 / 400×10^-9) = 12 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan batasan RBSOA di Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengosongkan gerbang melalui pin pulldown arus besar ketika kondisi fault hubung singkat terdeteksi.</p>

  </details>

  <details>
  <summary><h3>D. Hubung singkat tipe 1 (hard switching fault) vs tipe 2 (fault under load)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi kondisi terburuk inverter motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan respon lonjakan arus pada saat IGBT dinyalakan langsung ke beban singkat versus kabel motor terhubung singkat saat IGBT sudah ON.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tipe 1: IGBT dinyalakan ketika output sudah hubung singkat (arus naik terkendali oleh gerbang)</li>
<li>Tipe 2: Hubung singkat terjadi mendadak saat IGBT sudah ON penuh (dV/dt cepat pada C_GC memicu lonjakan V_GE dan puncak arus sangat tinggi)</li>
<li>Clamp tegangan gerbang mutlak diperlukan untuk menghadapi Tipe 2</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada gangguan Tipe 2 (*fault under load*), arus puncak awal dapat melampaui nilai I_SC statis karena lonjakan V_GE yang terinduksi melalui kapasitansi Miller saat V_CE melonjak tiba-tiba dari 2 V ke V_DC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Uji rangkaian proteksi DESAT untuk kedua skenario jika memungkinkan.</li><li>Pastikan kapasitor decoupling V_CC driver sangat dekat ke IC agar clamp V_GE bekerja instan.</li><li>Jaga impedansi induktansi loop proteksi DESAT tetap rendah.</li><li>Periksa tegangan puncak gerbang tidak melebihi batas ±20 V saat transien.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat hubung singkat Tipe 2 terjadi, V_CE melonjak dari 2 V ke 600 V dalam waktu sangat singkat. Ke arah mana arus kapasitif C_GC = 50 pF mengalir dan apa efeknya terhadap tegangan gerbang? [Jawaban: Arus mengalir dari Collector menuju Gate, menaikkan tegangan V_GE di atas +15 V sehingga meningkatkan arus hubung singkat puncak jika tidak dijepit.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Memperkuat konsep arus Miller di Bab 7.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji proteksi hubung singkat pada kondisi start-up Tipe 1 dan mengabaikan Tipe 2.</p>

  </details>

  <details>
  <summary><h3>E. Latch-up dinamis saat pemadaman dan rating I_CL</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada rating I_CL STGW30NC60VD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjaga arus pemadaman puncak tetap di bawah rating latching current I_CL agar tidak memicu penguncian SCR parasitik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>STGW30NC60VD: Turn-off latching current I_CL = 100 A @ V_clamp = 80% V_CES, T_J = 150 °C</li>
<li>Saat turn-off beban induktif, konsentrasi hole di sekitar p-body meningkat sesaat</li>
<li>Arus di atas I_CL pada suhu tinggi dapat memicu dynamic latch-up destruktif</li>
<li>Sumber: <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IGBT modern sudah sangat kebal terhadap latch-up statis pada arus kerja normal, namun kombinasi suhu tinggi, R_G(off) terlalu kecil, dan arus puncak melebihi I_CL tetap berisiko tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa spesifikasi I_CL (atau I_CRM/RBSOA) di datasheet.</li><li>Pastikan batas trip proteksi arus berlebih (OCP) berada jauh di bawah I_CL.</li><li>Jaga R_G(off) cukup besar untuk membatasi dV/dt dan kerapatan arus hole saat turn-off.</li><li>Turunkan batas arus jika T_J beroperasi mendekati batas maksimum.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada STGW30NC60VD (I_C(100 °C) = 40 A, I_CL = 100 A), berapa rasio I_CL terhadap arus nominal 100 °C, dan di mana batas proteksi arus puncak sebaiknya disetel? [Jawaban: Rasio = 100/40 = 2,5×; batas proteksi OCP sebaiknya disetel pada kisaran 60–75 A (jauh di bawah 100 A).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan langsung dengan batas RBSOA Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel ambang OCP sistem terlalu tinggi hingga mendekati atau melampaui rating I_CL perangkat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Area Operasi Aman: FBSOA, RBSOA, dan Pembatasan Overshoot Induktansi Stray</h2></summary>

<p><em>Konteks bab:</em> Memastikan lintasan titik kerja (V_CE, I_C) selama turn-on, konduksi, hubung singkat, dan turn-off selalu berada di dalam batas FBSOA dan RBSOA.</p>

  <details>
  <summary><h3>A. Membaca grafik Forward-Biased Safe Operating Area (FBSOA)</h3></summary>
  <p><strong>Catatan:</strong> Analisis batas daya dan arus pulsa maju.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas tegangan dan arus yang aman saat IGBT dinyalakan atau bekerja pada kondisi linear singkat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Batas atas grafik adalah I_CM (arus pulsa maksimum)</li>
<li>Batas kanan adalah V_CES (tegangan blok maksimum)</li>
<li>Garis diagonal menandakan batas disipasi termal yang bergantung lebar pulsa t_p</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>IGBT tidak dirancang bekerja lama di daerah aktif tegangan-arus tinggi seperti penguat linear; FBSOA terutama dipakai untuk memastikan keamanan selama transisi turn-on dan durasi hubung singkat t_SC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan V_CE dan arus I_C puncak selama transien atau pulsa.</li><li>Pilih kurva lebar pulsa t_p pada grafik FBSOA yang sesuai.</li><li>Pastikan titik kerja berada di dalam kurva untuk suhu casing relevan.</li><li>Jangan mengoperasikan perangkat di luar batas DC jika pulsa berulang cepat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah IGBT memiliki batas FBSOA DC pada V_CE = 400 V sebesar 0,5 A dan pulsa 100 µs sebesar 20 A, apakah aman menggunakannya sebagai regulator linear kontinu 400 V / 5 A? [Jawaban: Tidak aman; 400 V × 5 A = 2000 W jauh melampaui batas DC termal (0,5 A) dan akan segera merusak die.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman daerah aktif transkonduktansi Bab 6.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kurva pulsa tunggal FBSOA berlaku untuk operasi berulang duty cycle tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Reverse-Biased Safe Operating Area (RBSOA) saat turn-off</h3></summary>
  <p><strong>Catatan:</strong> Kondisi paling kritis pada beban induktif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memastikan kurva trajektori turn-off (V_CE naik lebih dulu baru I_C turun) tidak keluar dari kotak RBSOA.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>IGBT modern umumnya memiliki RBSOA berbentuk persegi hingga 2–3× I_C nominal pada V_CE ≤ V_CES</li>
<li>IKW15N120H3: Turn-off SOA hingga 60 A pada V_CE ≤ 1200 V, T_vj ≤ 175 °C</li>
<li>Kegagalan di luar RBSOA terjadi seketika akibat dynamic avalanche atau latch-up</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada beban induktif tanpa snubber, lintasan V_CE-I_C saat turn-off bergerak mendatar ke kanan menuju V_DC + V_overshoot sebelum turun ke nol, sehingga sangat dekat dengan sudut kanan atas RBSOA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Rekam bentuk gelombang V_CE dan I_C secara serentak menggunakan osiloskop saat arus puncak beban.</li><li>Plot V_CE(t) pada sumbu X dan I_C(t) pada sumbu Y (mode XY) atau identifikasi titik (V_peak, I_turnoff).</li><li>Bandingkan terhadap batas kotak RBSOA datasheet pada suhu T_vjmax.</li><li>Sisihkan margin tegangan minimal 15–20% di bawah V_CES.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada IKW15N120H3 (I_C nominal 15 A, RBSOA = 60 A @ 1200 V), jika overshoot membawa V_CE puncak ke 960 V saat arus 45 A dimatikan, apakah titik tersebut berada di dalam RBSOA? [Jawaban: Ya; 960 V &lt; 1200 V (margin 240 V) dan 45 A &lt; 60 A (margin 15 A).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait langsung dengan overshoot induktansi stray di Bab 5.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memeriksa batas RBSOA hanya saat beban nominal tanpa menguji kondisi arus puncak proteksi (OCP).</p>

  </details>

  <details>
  <summary><h3>C. Desain tata letak PCB dan kapasitor decoupling untuk menekan L_σ</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada rangkaian diskrit TO-247.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Meminimalkan luas loop arus komutasi frekuensi tinggi untuk menjaga overshoot V_CE tetap rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Letakkan kapasitor film polipropilena (MKP) tegangan tinggi sedekat mungkin ke kaki C-E pasangan IGBT</li>
<li>Tumpuk jalur daya +DC dan -DC secara berhadapan (planar busbar/layer berdekatan) agar fluks saling meniadakan</li>
<li>Target L_σ untuk sistem 650 V TO-247 adalah ≤30–40 nH</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kapasitor elektrolit DC-link besar memiliki induktansi seri ekuivalen (ESL) tinggi; menambahkan kapasitor film snubber decoupling kecil tepat di dekat kaki kaki TO-247 memangkas L_σ secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi loop arus komutasi dari kapasitor decoupling → IGBT atas → IGBT bawah → kembali.</li><li>Perpendek jarak dan tumpang-tindihkan tembaga atas/bawah untuk saling membatalkan medan magnet.</li><li>Gunakan jejak lebar atau busbar tembaga datar untuk jalur arus tinggi.</li><li>Ukur kembali V_overshoot dengan osiloskop pada beban maksimum.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika pemasangan kapasitor film decoupling MKP dekat kaki TO-247 memangkas L_σ dari 90 nH menjadi 30 nH pada laju di/dt = 1,2 kA/µs, berapa volt penurunan overshoot yang diperoleh? [Jawaban: ΔV_OS = (90 - 30)×10^-9 × 1,2×10^9 = 72 V lebih rendah!]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diintegrasikan ke panduan tata letak motor drive di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan kapasitor elektrolit yang dipasang jauh dari kaki IGBT sebagai satu-satunya penyangga DC-link.</p>

  </details>

  <details>
  <summary><h3>D. Snubber RC dan RCD lokal untuk meredam paku tegangan</h3></summary>
  <p><strong>Catatan:</strong> Solusi tambahan jika L_σ tidak dapat ditekan lagi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jaringan snubber sederhana untuk menjepit overshoot tegangan dan meredam osilasi ringing turn-off.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Snubber RC paralel C-E meredam resonansi parasitik antara L_σ dan C_oes</li>
<li>Snubber RCD membuang energi puncak induktif ke kapasitor klem dan resistor</li>
<li>Rugi daya di resistor snubber bertambah linear terhadap frekuensi f_sw</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penggunaan snubber harus menjadi pelengkap layout PCB yang baik, bukan pengganti layout buruk, karena snubber besar mengorbankan efisiensi dan menambah panas tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk snubber RC: estimasi C_s sekitar 2–3× nilai C_oes efektif.</li><li>Pilih R_s ≈ √(L_σ / C_s) agar meredam osilasi kritis.</li><li>Hitung rugi resistor snubber: P_R ≈ C_s × V_DC^2 × f_sw.</li><li>Pastikan resistor snubber memiliki rating daya dan tegangan pulsa yang cukup.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah snubber RC memiliki C_s = 1 nF pada bus V_DC = 400 V dan f_sw = 20 kHz. Hitung perkiraan daya yang didisipasikan pada resistor R_s! [Jawaban: P_R ≈ 1×10^-9 × 400^2 × 20000 = 3,2 W (gunakan resistor minimal 5–10 W).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi opsi perbaikan praktis pada uji prototipe Bab 19–20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang kapasitor snubber sangat besar (&gt;10 nF) tanpa menghitung disipasi daya resistor P_R.</p>

  </details>

  <details>
  <summary><h3>E. Proteksi lonjakan tegangan (TVS/MOV) pada bus DC dan klem aktif</h3></summary>
  <p><strong>Catatan:</strong> Perlindungan terhadap lonjakan energi eksternal maupun pengereman motor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan proteksi lonjakan bus DC eksternal dengan rangkaian active clamping C-G.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Active clamping memakai dioda TVS dari Collector ke Gate agar IGBT masuk daerah aktif sebentar saat V_CE melampaui ambang</li>
<li>MOV atau brake chopper melindungi bus DC dari energi regeneratif pengereman motor</li>
<li>Pastikan energi disipasi TVS sesuai rating puncak pulsa</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Active clamping sangat efektif mencegah kerusakan sesaat akibat overshoot turn-off ekstrim karena langsung menggunakan IGBT itu sendiri untuk menyerap sisa energi induktif dengan menaikkan sedikit V_GE.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih tegangan tembus TVS active clamp sekitar 85–90% dari V_CES.</li><li>Hubungkan TVS dari pin Collector melalui dioda blok cepat menuju Gate.</li><li>Untuk energi regeneratif motor berdurasi detik, gunakan rangkaian brake chopper dengan resistor daya.</li><li>Verifikasi suhu TVS saat pengujian beban puncak.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk IGBT 1200 V (IKW25N120T2) pada bus nominal 600 V DC, di rentang tegangan berapa klem TVS active clamping sebaiknya mulai bekerja? [Jawaban: Di kisaran 950–1050 V (di atas overshoot normal 800–850 V namun cukup jauh di bawah batas 1200 V).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Terkait dengan desain brake chopper pada motor drive di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan TVS kecil untuk membuang energi pengereman motor penuh selama beberapa detik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Operasi Paralel IGBT Diskrit dan Penyeimbangan Arus</h2></summary>

<p><em>Konteks bab:</em> Membahas syarat teknis memparalelkan dua atau lebih IGBT TO-247 guna menaikkan kapasitas arus tanpa mengorbankan keandalan termal.</p>

  <details>
  <summary><h3>A. Pembagian arus statis dan pentingnya koefisien temperatur V_CE(sat) positif</h3></summary>
  <p><strong>Catatan:</strong> Syarat dasar paralelisasi diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa seri TrenchStop/Field-Stop jauh lebih ramah diparalelkan dibanding seri PT lama.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Koefisien temperatur positif memberikan umpan balik negatif termal alami</li>
<li>IKW25N120T2 dan FGH40N60SMD secara eksplisit mencantumkan kemudahan paralelisasi</li>
<li>Selalu gunakan unit dari nomor lot produksi yang sama bila memungkinkan</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walau memiliki koefisien positif, perbedaan awal V_CE(sat) antar-unit tetap menciptakan ketidakseimbangan arus statis yang harus ditutup dengan faktor derating arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih perangkat dengan koefisien temperatur V_CE(sat) positif pada arus kerja.</li><li>Terapkan faktor derating arus (umumnya 15–20% untuk 2 unit paralel).</li><li>Hitung selisih arus berdasarkan kemiringan r_CE dan selisih ΔV_CE(sat).</li><li>Pastikan tidak ada unit yang melampaui batas termal atau I_CL pada beban penuh.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua IGBT identik diparalelkan untuk arus total 60 A. Jika ketakseimbangan awal membuat arus terbagi 55% dan 45%, berapa arus yang ditanggung masing-masing unit? [Jawaban: Unit 1 = 33 A, Unit 2 = 27 A (pastikan masing-masing rated aman &gt;33 A pada suhu kerja).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melanjutkan prinsip crossover V_CE(sat) dari Bab 6.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Memparalelkan dua IGBT berbeda merek atau berbeda seri tanpa menyelaraskan V_CE(sat) dan t_d(on)/t_d(off).</p>

  </details>

  <details>
  <summary><h3>B. Penyeimbangan dinamis (switching) melalui resistor gerbang terpisah</h3></summary>
  <p><strong>Catatan:</strong> Mencegah satu perangkat menanggung seluruh lonjakan turn-on/turn-off.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa setiap IGBT paralel wajib memiliki resistor gerbang R_G sendiri-sendiri.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Perbedaan kecil V_GE(th) dan L_E memicu ketidakseimbangan arus saat transisi</li>
<li>Menghubungkan pin Gate langsung tanpa R_G terpisah berisiko memicu osilasi frekuensi tinggi (parasitic ringing)</li>
<li>Gunakan R_G individual bernilai sama persis (toleransi 1%) dengan jalur simetris</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menempatkan R_G terpisah tepat di depan tiap kaki Gate TO-247, arus osilasi antar-gerbang teredam efektif dan masing-masing perangkat menerima sinyal switching seimbang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan satu IC driver kuat yang mencabang ke R_G individual masing-masing IGBT.</li><li>Pastikan toleransi resistor R_G adalah 1% dan jarak jalur PCB simetris.</li><li>Pastikan perbedaan t_d(on) dan t_d(off) tidak membuat satu perangkat mati lebih lambat.</li><li>Uji dengan probe arus pada masing-masing kaki emitor saat prototipe.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua IGBT paralel masing-masing memiliki Q_g = 120 nC dan digerakkan oleh satu IC driver (+15 V / -5 V) pada 20 kHz. Berapa total muatan yang harus dipasok driver? [Jawaban: Q_tot = 2 × 120 nC = 240 nC; daya driver naik 2× lipat dibanding perangkat tunggal.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung perhitungan daya driver di Bab 11.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggabungkan kedua kaki Gate TO-247 secara langsung memakai satu resistor R_G bersama.</p>

  </details>

  <details>
  <summary><h3>C. Tata letak simetris dan induktansi emitor bersama</h3></summary>
  <p><strong>Catatan:</strong> Syarat mekanis dan PCB untuk paralelisasi TO-247.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang jalur Collector, Emitter, dan Gate yang memiliki impedansi serta panjang setara.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Asimetri panjang jalur membuat perangkat terdekat kapasitor menerima arus dinamis lebih besar</li>
<li>Pasang kedua IGBT berdekatan pada heatsink yang sama agar suhu casing hampir identik</li>
<li>Kopling termal yang baik memperkuat efek penyeimbangan koefisien V_CE(sat) positif</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memasang dua IGBT paralel pada dua heatsink terpisah justru melemahkan stabilitas termal karena unit yang lebih panas sulit menyalurkan perbedaan suhu ke pasangannya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang semua perangkat paralel pada satu heatsink datar bersama.</li><li>Buat jalur daya C dan E berbentuk cabang-T atau busbar simetris.</li><li>Buat jalur sinyal driver (G dan Kelvin E) sama panjangnya.</li><li>Pantau suhu casing masing-masing perangkat dengan kamera termal saat uji beban.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika selisih panjang jalur menyebabkan L_E unit A = 4 nH dan unit B = 8 nH, apa dampaknya saat arus turn-on naik cepat? [Jawaban: Umpan balik negatif V_LE di unit B dua kali lebih besar sehingga unit A menyala lebih cepat dan menanggung puncak arus turn-on jauh lebih besar.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Terhubung dengan efek degeneratif L_E di Bab 8.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang perangkat paralel berderet satu arah (daisy-chain) sehingga arus selalu masuk ke unit paling ujung lebih dulu.</p>

  </details>

  <details>
  <summary><h3>D. Menghitung faktor derating arus paralel</h3></summary>
  <p><strong>Catatan:</strong> Angka praktis perencanaan kapasitas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan berapa persen kapasitas nominal yang hilang saat memparalelkan 2, 3, atau 4 buah IGBT diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Umumnya derating 10–20% per langkah penambahan jumlah paralel</li>
<li>Faktor utama: perbedaan V_CE(sat), perbedaan t_d(on)/t_d(off), dan gradien suhu heatsink</li>
<li>Semakin besar jumlah paralel, semakin rumit menjaga simetri PCB</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengevaluasi faktor derating sejak awal menentukan apakah lebih ekonomis memparalelkan 2 unit TO-247 atau beralih ke satu perangkat berarus lebih besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan rasio ketidakseimbangan maksimum yang diperbolehkan (misal ±15%).</li><li>Hitung arus terburuk unit terpanas: I_unit = (I_total / N) × (1 + mismatch).</li><li>Pastikan I_unit ≤ I_C(T_C = 100 °C).</li><li>Hitung ulang T_J dengan daya rugi terburuk unit terpanas.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua IGBT 40 A (T_C = 100 °C) diparalelkan dengan faktor derating 15% (efisiensi paralel 85%). Berapa arus total maksimum yang direkomendasikan? [Jawaban: I_total = 2 × 40 A × 0,85 = 68 A.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pertimbangan pemilihan perangkat tunggal vs paralel di Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan 2 buah IGBT 40 A paralel mampu menangani tepat 80 A penuh tanpa derating.</p>

  </details>

  <details>
  <summary><h3>E. Kapan harus berhenti memparalelkan diskrit TO-247</h3></summary>
  <p><strong>Catatan:</strong> Batas cakupan menuju sistem arus besar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali gejala desain ketika jumlah perangkat paralel sudah tidak praktis dan memerlukan alternatif arsitektur lain.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Di atas 3–4 perangkat paralel per sakelar, simetri layout PCB menjadi sangat sulit</li>
<li>Total biaya IC driver kuat, heatsink, dan waktu perakitan mekanis melonjak</li>
<li>Untuk arus jauh di atas ~100 A RMS sistem, arsitektur lain di luar buku ini (seperti modul) lebih lazim</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengetahui kapan batas kepraktisan diskrit tercapai mencegah biaya produksi yang membengkak dan masalah keandalan jangka panjang akibat ketakseimbangan arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Evaluasi jumlah sakelar total (6 × N untuk inverter tiga-fasa).</li><li>Hitung kompleksitas tata letak dan luas PCB.</li><li>Pertimbangkan topologi bertingkat (interleaved) jika arus sangat besar.</li><li>Jika tetap memerlukan satu blok berarus sangat tinggi, tinjau kebutuhan modul pada referensi terpisah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah inverter 3-fasa menggunakan 4 buah TO-247 paralel per sakelar. Berapa total paket TO-247 dan resistor gerbang individual yang harus dipasang dan disolder? [Jawaban: 6 sakelar × 4 = 24 paket TO-247 dan 24 resistor gerbang (belum termasuk isolator, sekrup, dan dioda).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan paralelisasi diskrit secara jujur dan terukur.</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa memparalelkan 6–8 TO-247 dalam satu kaki jembatan karena mengabaikan kompleksitas layout.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Perbandingan Pemilihan IGBT vs Power MOSFET vs SiC MOSFET pada 600–1200 V</h2></summary>

<p><em>Konteks bab:</em> Menyajikan matriks keputusan teknis dan ekonomis untuk memilih antara IGBT diskrit, Superjunction MOSFET silikon, dan SiC MOSFET.</p>

  <details>
  <summary><h3>A. Bandingkan mekanisme konduksi: I×V_CE(sat) vs I^2×R_DS(on)</h3></summary>
  <p><strong>Catatan:</strong> Evaluasi pada arus sedang hingga tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan titik arus persilangan (crossover) di mana rugi konduksi IGBT mengalahkan MOSFET.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rugi konduksi MOSFET naik kuadratik terhadap arus (I^2 × R_DS(on))</li>
<li>Rugi konduksi IGBT naik mendekati linear (V_CE0 × I + r_CE × I^2)</li>
<li>Pada beban ringan (&lt;30% nominal), MOSFET sering lebih efisien karena tanpa lutut tegangan V_CE0</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan sakelar terbaik sangat bergantung pada profil beban harian: inverter surya yang sering bekerja di beban parsial lebih diuntungkan oleh MOSFET rendah V_CE0, sedangkan beban kontinu berat lebih diuntungkan oleh IGBT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan kurva profil beban harian (misal 20%, 50%, 100% beban).</li><li>Hitung rugi konduksi IGBT dan MOSFET pada masing-masing titik beban.</li><li>Temukan arus persilangan I_cross di mana kedua kurva bertemu.</li><li>Evaluasi rata-rata efisiensi tertimbang (weighted efficiency).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan rugi konduksi IGBT (V_CE0 = 0,9 V, r_CE = 15 mΩ) vs MOSFET (R_DS(on) = 80 mΩ) pada arus DC 10 A dan 30 A! [Jawaban: Pada 10 A: P_IGBT = 9 + 1,5 = 10,5 W; P_MOS = 8,0 W (MOSFET menang). Pada 30 A: P_IGBT = 27 + 13,5 = 40,5 W; P_MOS = 72,0 W (IGBT menang jauh).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman posisi IGBT di Bab 1.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih sakelar hanya berdasarkan perbandingan rugi pada arus beban puncak 100%.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan frekuensi switching dan rugi dinamis</h3></summary>
  <p><strong>Catatan:</strong> Pemetaan wilayah frekuensi ideal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan rentang frekuensi hard-switching di mana IGBT, Superjunction Si, dan SiC MOSFET paling optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>≤15–20 kHz pada 600–1200 V: IGBT paling ekonomis dan efisien</li>
<li>20–50 kHz pada 600–650 V: kompetisi ketat antara IGBT cepat (ES5/H5/SMD) dan SiC/SJ MOSFET</li>
<li>&gt;60–100 kHz hard-switching: SiC MOSFET dan SJ MOSFET jauh lebih unggul karena tanpa tail current</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak adanya tail current pada MOSFET memungkinkan transisi switching jauh lebih cepat dengan rugi E_off minimal, namun pada tegangan 1200 V pilihan SiC MOSFET membutuhkan biaya komponen lebih tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan frekuensi target berdasarkan ukuran induktor dan target efisiensi.</li><li>Bandingkan E_ts total pada suhu kerja 125–150 °C.</li><li>Periksa ketersediaan dioda antiparalel dan sensitivitas EMI.</li><li>Hitung dampak biaya sistem total (sakelar + magnetik + heatsink).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada frekuensi 80 kHz hard-switching bus 400 V, mengapa IGW50N65H5 biasanya kalah efisien dibanding SiC MOSFET atau SJ MOSFET sekelasnya? [Jawaban: Akibat tail current dan rugi E_on/E_off IGBT yang membuat daya switching membengkak linear pada frekuensi 80 kHz.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan pada pertimbangan biaya vs kinerja di subbab D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap IGBT tidak bisa dipakai di atas 20 kHz sama sekali (padahal seri S5/H5/VD sanggup 30–50 kHz).</p>

  </details>

  <details>
  <summary><h3>C. Ketahanan hubung singkat dan persyaratan driver gerbang</h3></summary>
  <p><strong>Catatan:</strong> Perbandingan keandalan motor drive industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan kemudahan kendali gerbang dan ketahanan hubung singkat antara ketiga teknologi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>IGBT: t_SC tipikal 10 µs (seri T2/H3), V_GE = +15 V / 0 atau -8 V</li>
<li>SiC MOSFET: t_SC lebih singkat (~2–3 µs), membutuhkan tegangan V_GS spesifik (+18/-4 V atau +15/-3 V)</li>
<li>SJ MOSFET silikon: t_SC baik tetapi body diode Q_rr lambat untuk hard-switching half-bridge</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di lingkungan industri yang keras dengan risiko kabel motor terhubung singkat atau gangguan jaringan listrik, ketahanan t_SC = 10 µs pada IGBT kelas 1200 V masih menjadi standar keunggulan tersendiri.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Evaluasi tingkat risiko hubung singkat eksternal pada aplikasi.</li><li>Sesuaikan kecepatan IC driver dan ambang proteksi DESAT.</li><li>Pastikan catu driver sesuai tegangan optimal teknologi pilihan.</li><li>Uji waktu respon proteksi terhadap t_SC perangkat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa motor drive industri 400 V AC dengan kabel panjang masih sangat dominan memakai IGBT 1200 V seperti IKW25N120T2 dibanding Superjunction MOSFET? [Jawaban: Karena ketersediaan rating 1200 V ekonomis, t_SC tangguh 10 µs, V_CE(sat) rendah, dan dioda freewheeling internal yang sudah teroptimasi.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung keputusan studi kasus motor drive Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti langsung IGBT dengan SiC MOSFET di PCB lama tanpa menyesuaikan V_GS dan waktu blanking DESAT.</p>

  </details>

  <details>
  <summary><h3>D. Analisis biaya sistem total (BOM sakelar + magnetik + heatsink)</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan teknik bernilai ekonomi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai pemilihan komponen bukan dari harga satuan IGBT saja, melainkan total biaya inverter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>IGBT umumnya memiliki harga per ampere paling rendah di kelas 600–1200 V</li>
<li>SiC MOSFET lebih mahal per buah tetapi dapat memangkas biaya heatsink dan filter induktor</li>
<li>Pada aplikasi sensitif biaya di ≤20 kHz, IGBT tetap sulit dikalahkan</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan biaya sistem menyeluruh menghindarkan desainer dari memilih komponen termurah yang justru memaksa pemakaian heatsink aluminium raksasa dan kipas berisik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung biaya total 6 sakelar + 6 dioda (bila eksternal).</li><li>Tambahkan estimasi biaya heatsink/kipas untuk memenuhi target T_J.</li><li>Tambahkan biaya induktor/filter EMI sesuai frekuensi kerja.</li><li>Bandingkan total biaya sistem pada efisiensi target yang sama.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika penggunaan sakelar yang lebih mahal Rp150.000 per sistem mampu memangkas ukuran heatsink dan induktor senilai Rp220.000 sekaligus menaikkan efisiensi 1%, pilihan mana yang paling unggul secara sistem? [Jawaban: Sakelar lebih mahal tersebut lebih menguntungkan karena total biaya BOM turun Rp70.000 dan kinerja meningkat.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menyimpulkan studi kasus pada Bab 19 dan 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih komponen hanya dari harga satuan terendah pada katalog distributor.</p>

  </details>

  <details>
  <summary><h3>E. Diagram keputusan cepat pemilihan IGBT diskrit</h3></summary>
  <p><strong>Catatan:</strong> Ringkasan operasional Bab 1–18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memberikan daftar periksa terstruktur sebelum memulai desain skematik inverter atau motor drive.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Langkah 1: Tentukan V_DC → pilih 650 V (bus ≤420 V) atau 1200 V (bus ≤800 V)</li>
<li>Langkah 2: Tentukan f_sw → pilih T2 (&lt;12 kHz) atau ES5/H5/SMD/VD (16–45 kHz)</li>
<li>Langkah 3: Cek kebutuhan dioda antiparalel → pilih DuoPack (IKW/FGH/STGW) atau single (IGW)</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa lima langkah ini merangkum seluruh kriteria utama dari bab awal sehingga proses seleksi kandidat awal hanya membutuhkan beberapa menit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan V_DC(max) dan margin 80% V_CES.</li><li>Tetapkan arus RMS dan arus puncak proteksi.</li><li>Pilih seri teknologi sesuai frekuensi switching.</li><li>Verifikasi suhu sambungan T_J ≤ T_vjmax - 25 °C dan t_SC yang dibutuhkan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah proyek memerlukan sakelar untuk inverter motor 400 V AC (bus 565 V DC), f_sw = 6 kHz, arus beban 12 A RMS, dan wajib tahan hubung singkat 10 µs. Perangkat referensi mana yang paling sesuai? [Jawaban: IKW25N120T2 (1200 V, 25 A @ 100 °C, TrenchStop 2 untuk frekuensi rendah, DuoPack dengan dioda internal, t_SC = 10 µs).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Membuka jalan bagi dua bab studi kasus lengkap: Bab 19 dan Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan persyaratan dioda internal atau batas t_SC saat melakukan seleksi cepat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 19: Aplikasi Inverter Satu-Fasa dan UPS</h2></summary>

<p><em>Konteks bab:</em> Menerapkan seluruh konsep desain IGBT diskrit ke dalam tiga topologi nyata satu-fasa: jembatan-H, PFC boost, dan UPS online ganda-konversi.</p>

  <details>
  <summary><h3>A. Topologi jembatan-H satu-fasa 230 V AC dan anggaran bus 400 V DC</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan 4 buah IGBT diskrit TO-247.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan parameter listrik dasar inverter satu-fasa 3 kW dari suplai bus 400 V DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>V_out = 230 V AC RMS (puncak ≈ 325 V), sehingga V_DC minimum harus &gt;350–380 V (tipikal 400 V DC)</li>
<li>Untuk beban 3 kW pada cos φ = 0,85, arus keluaran RMS = 3000 / (230 × 0,85) ≈ 15,3 A (puncak 21,7 A)</li>
<li>Pilihan kelas 650 V (IKW40N65ES5) memberi margin 250 V di atas bus 400 V</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Inverter satu-fasa jembatan-H memakai empat buah IGBT co-packed; pemakaian kelas 650 V dibanding 600 V memberikan ruang aman lebih lega terhadap overshoot induktansi PCB dan lonjakan beban.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung arus RMS dan puncak beban pada faktor daya terburuk.</li><li>Pilih bus DC 380–400 V agar indeks modulasi M ≈ 0,81–0,85.</li><li>Pilih 4 unit IKW40N65ES5 (650 V, 40 A) atau FGH40N60SMD (600 V, 40 A).</li><li>Pastikan kapasitor DC-link mampu meredam riak arus 100 Hz (double line frequency).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa indeks modulasi amplitudo M yang diperlukan jembatan-H pada V_DC = 400 V untuk menghasilkan keluaran 230 V AC RMS murni tanpa overmodulation? [Jawaban: M = V_out(pk) / V_DC = (230 × √2) / 400 = 325,3 / 400 ≈ 0,813.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diperluas ke modulasi unipolar/bipolar di subbab B.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang V_DC hanya 320 V untuk keluaran 230 V AC sehingga gelombang sinus terpotong di puncak.</p>

  </details>

  <details>
  <summary><h3>B. Modulasi SPWM bipolar vs unipolar dan dampaknya pada rugi switching</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada beban kerja sakelar diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan frekuensi riak induktor filter dan rugi switching tiap IGBT pada skema bipolar vs unipolar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada SPWM bipolar, keempat sakelar bekerja di f_sw dan riak arus induktor berfrekuensi f_sw</li>
<li>Pada SPWM unipolar, frekuensi riak efektif di induktor menjadi 2× f_sw sehingga filter lebih kecil</li>
<li>Pengurangan ukuran induktor sangat menguntungkan bagi efisiensi keseluruhan inverter</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan skema unipolar, desainer bisa menjalankan masing-masing IGBT di f_sw = 20 kHz (menjaga rugi switching rendah) sembari mendapatkan hasil filter setara 40 kHz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih skema unipolar untuk inverter surya/UPS non-isolasi jika arus common-mode terkendali.</li><li>Evaluasi rugi switching tiap sakelar pada f_sw = 20 kHz.</li><li>Periksa apakah perlu filter common-mode tambahan pada keluaran AC.</li><li>Pastikan pengaturan dead-time simetris untuk menjaga distorsi THD tetap rendah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah inverter 20 kHz menggunakan modulasi unipolar (riak induktor 40 kHz), berapa kali lebih kecil nilai induktansi filter yang dibutuhkan untuk riak arus yang sama dibanding bipolar 20 kHz? [Jawaban: Secara pendekatan sekitar 2× lebih kecil karena frekuensi riak efektif naik dua kali lipat.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Diteruskan pada pengaturan dead-time di subbab C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan estimasi riak induktor unipolar dan bipolar sehingga ukuran filter menjadi dua kali lebih besar dari perlu.</p>

  </details>

  <details>
  <summary><h3>C. Penetapan dead-time jembatan-H dan kompensasi distorsi tegangan</h3></summary>
  <p><strong>Catatan:</strong> Mengacu pada t_d(off) dan t_f perangkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung nilai dead-time minimum aman untuk mencegah shoot-through sekaligus menghindari distorsi silang-nol berlebihan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dead-time wajib melampaui t_d(off) + t_f (pada suhu tinggi) + selisih delay driver</li>
<li>Contoh untuk IGW50N65H5 / IKW40N65ES5: rentang praktis umumnya 0,6–1,2 µs</li>
<li>Dead-time terlalu panjang (&gt;2 µs) menaikkan THD gelombang sinus keluaran</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio dead-time terhadap periode PWM (t_dt × f_sw) secara langsung membatasi besar penurunan tegangan keluaran dan munculnya harmonisa ganjil orde rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil nilai maksimum (t_d(off) + t_f) pada suhu 150 °C.</li><li>Tambahkan jitter/skew propagasi IC driver (misal 100 ns).</li><li>Tambahkan margin aman 250–400 ns.</li><li>Terapkan kompensasi dead-time di firmware mikrokontroler bila THD menjadi syarat ketat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah inverter bekerja pada f_sw = 25 kHz (periode T = 40 µs) dengan dead-time t_dt = 1,0 µs. Berapa persen rasio dead-time terhadap satu periode PWM? [Jawaban: (1,0 / 40) × 100% = 2,5%.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menindaklanjuti perhitungan waktu mati Bab 9.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetel dead-time terlalu mepet (200 ns) pada IGBT yang memiliki t_d(off) 180 ns sehingga memicu shoot-through saat panas.</p>

  </details>

  <details>
  <summary><h3>D. Tahap PFC Boost satu-fasa memakai IGBT tanpa dioda (IGW50N65H5)</h3></summary>
  <p><strong>Catatan:</strong> Topologi CCM boost PFC untuk daya 3–5 kW.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan keuntungan memakai IGBT tunggal IGW50N65H5 dipadukan dengan dioda boost eksternal cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Boost PFC hanya mengalirkan arus satu arah melalui sakelar utama</li>
<li>IGW50N65H5 (650 V, 50 A) menghilangkan area die dioda antiparalel yang tidak terpakai</li>
<li>Padukan dengan dioda SiC Schottky eksternal agar E_on sangat rendah di f_sw = 30–50 kHz</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada daya 3–5 kW, PFC Boost dengan IGBT cepat dan dioda SiC Schottky sering menjadi kompromi harga-efisiensi terbaik dibandingkan memakai beberapa MOSFET paralel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan daya keluaran PFC dan tegangan keluaran V_DC = 400 V.</li><li>Hitung arus induktor maksimum pada tegangan AC minimum (misal 180 V AC).</li><li>Pasang IGW50N65H5 dekat dengan dioda SiC Schottky dan kapasitor bus film.</li><li>Hitung total rugi konduksi + switching untuk menentukan ukuran heatsink.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah PFC 3,3 kW (efisiensi 97%) beroperasi pada tegangan AC minimum 185 V RMS. Hitung arus masukan RMS dan puncak sinus maksimum yang harus ditanggung IGW50N65H5! [Jawaban: P_in = 3300/0,97 ≈ 3402 W; I_rms = 3402/185 ≈ 18,4 A; I_pk = 18,4 × √2 ≈ 26,0 A.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep pemilihan IGBT single vs DuoPack dari Bab 1.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dioda silikon lambat pada tahap PFC boost 40 kHz sehingga memanaskan IGBT melalui E_on tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Studi kasus termal UPS online 3 kVA (IKW40N65ES5)</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan penuh satu sakelar inverter UPS.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung suhu sambungan T_J akhir satu unit IKW40N65ES5 dalam inverter UPS 3 kVA pada kondisi beban penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Asumsi beban penuh 2,7 kW (cos φ = 0,9), I_pk ≈ 18,4 A, V_DC = 400 V, f_sw = 20 kHz</li>
<li>Menggunakan estimasi P_cond = 7,5 W dan P_sw = 5,5 W → P_IGBT = 13,0 W (dan P_diode = 3,5 W)</li>
<li>Evaluasi heatsink bersama R_θSA = 0,8 °C/W di udara T_A = 45 °C</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menyatukan perhitungan rugi konduksi, rugi switching, dan resistansi termal dalam satu contoh kerja utuh memperlihatkan bahwa 4 buah IGBT diskrit pada satu heatsink kompak sangat memadai untuk UPS 3 kVA.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung total panas ke heatsink: P_HS = 4 × (13,0 + 3,5) = 66,0 W.</li><li>Hitung suhu heatsink: T_H = 45 + (66 × 0,8) = 97,8 °C.</li><li>Dengan R_θCS = 0,5 °C/W per paket, hitung T_C = 97,8 + (16,5 × 0,5) = 106,05 °C.</li><li>Dengan asumsi R_θJC = 0,6 °C/W, hitung T_J = 106,05 + (13,0 × 0,6) ≈ 113,9 °C (sangat aman di bawah 175 °C).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari perhitungan di atas, berapa margin suhu sambungan T_J IGBT terhadap batas maksimum T_vjmax = 175 °C? Apakah sistem masih aman jika kipas sedikit melemah sehingga R_θSA naik ke 1,2 °C/W? [Jawaban: Margin awal = 175 - 113,9 = 61,1 °C. Jika R_θSA = 1,2 °C/W: T_H = 45 + 66×1,2 = 124,2 °C; T_C = 132,45 °C; T_J ≈ 140,3 °C (masih aman, margin 34,7 °C).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 10, 13, dan 14 secara utuh.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa panas dari keempat paket TO-247 saling menaikkan suhu satu heatsink bersama.</p>

  </details>

  <details>
  <summary><h3>F. Verifikasi prototipe UPS: uji beban penuh, hubung singkat, dan EMI</h3></summary>
  <p><strong>Catatan:</strong> Daftar periksa uji laboratorium sebelum produksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun urutan pengujian bertahap dari catu tegangan rendah hingga beban penuh 230 V AC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mulai pengujian dengan sumber DC terbatas arus pada V_DC = 50 V sebelum naik ke 400 V</li>
<li>Rekam V_CE dan V_GE di osiloskop terisolasi untuk memeriksa overshoot dan crosstalk Miller</li>
<li>Uji kamera termal setelah 30–60 menit beban penuh</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Protokol pengujian bertahap mencegah kerusakan berantai yang mahal apabila terjadi kesalahan polaritas dioda bootstrap, bug firmware dead-time, atau lonjakan overshoot PCB.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi dead-time kedua kaki jembatan tanpa tegangan DC daya.</li><li>Lakukan uji beban resistif bertahap (25%, 50%, 100%) sambil memantau overshoot V_CE.</li><li>Verifikasi fungsi proteksi arus berlebih (OCP) dan over-voltage DC-link.</li><li>Catat suhu casing TO-247, dioda boost, dan kapasitor DC-link pada kondisi tunak.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika saat pengujian beban 50% (V_DC = 400 V) V_CE overshoot sudah mencapai 520 V pada FGH40N60SMD (600 V), apakah aman langsung menaikkan beban ke 100%? [Jawaban: Tidak aman! Pada beban 100% overshoot akan melampaui 600 V dan merusak IGBT; perbaiki layout decoupling atau naikkan R_G(off) terlebih dulu.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi siklus perancangan satu-fasa menuju tiga-fasa Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menyalakan prototipe pertama kali ke jaringan AC 230 V penuh tanpa uji pembatas arus.</p>

  </details>

</details>

<details>
<summary><h2>Bab 20: Aplikasi Motor Drive Tiga-Fasa dan Sintesis Desain Diskrit</h2></summary>

<p><em>Konteks bab:</em> Bab penutup menerapkan seluruh prinsip IGBT diskrit ke dalam inverter motor tiga-fasa 400 V AC menggunakan perangkat kelas 1200 V, lengkap dengan sintesis desain akhir.</p>

  <details>
  <summary><h3>A. Arsitektur jembatan tiga-fasa 400 V AC (6× IGBT 1200 V)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pada konstruksi diskrit TO-247 (bukan modul IPM/6-pack).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menetapkan spesifikasi dasar jembatan inverter 3-fasa 400 V AC untuk motor induksi 4–7,5 kW.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tegangan suplai 400 V AC 3-fasa menghasilkan bus DC nominal 565 V (maks ~650 V saat fluktuasi +15%)</li>
<li>Kelas 1200 V (IKW25N120T2 atau IKW15N120H3) menjadi standar wajib</li>
<li>6 buah IGBT co-packed disusun berpasangan menjadi fasa U, V, dan W</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menggunakan 6 buah perangkat diskrit TO-247 untuk motor drive hingga ~5–7,5 kW memberi fleksibilitas pembuangan panas yang tersebar merata di sepanjang heatsink aluminium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung V_DC nominal = 400 × √2 ≈ 565,7 V dan V_DC(max) pada +15% ≈ 650,5 V.</li><li>Hitung arus nominal motor: I_rms = P_mech / (√3 × V_LL × η × cos φ).</li><li>Tambahkan margin beban start-up 150% untuk menentukan rating I_C.</li><li>Pilih f_sw antara 4–8 kHz (seri T2) atau 10–16 kHz (seri H3).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Motor induksi 5,5 kW (400 V, 3-fasa) memiliki efisiensi η = 0,88 dan cos φ = 0,85. Hitung arus nominal fasa RMS dan arus puncak sinusnya! [Jawaban: I_rms = 5500 / (1,732 × 400 × 0,88 × 0,85) ≈ 10,61 A; I_pk = 10,61 × √2 ≈ 15,0 A.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Dasar untuk contoh pilihan IKW15N120H3 dan IKW25N120T2 di subbab berikutnya.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai dua IGBT 650 V tanpa rangkaian balancing NPC untuk suplai 400 V AC tiga-fasa.</p>

  </details>

  <details>
  <summary><h3>B. Pengaruh kabel motor panjang, dV/dt, dan lonjakan tegangan terminal motor</h3></summary>
  <p><strong>Catatan:</strong> Pertimbangan aplikasi drive industri.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan fenomena pantulan gelombang pada kabel motor panjang dan cara R_G(on/off) mengendalikannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>dV/dt terlalu tinggi dari IGBT cepat dapat memicu lonjakan tegangan hingga 2× V_DC di terminal motor</li>
<li>Pada bus 565 V DC, pantulan dapat mendekati 1130 V dan merusak isolasi lilitan motor</li>
<li>Penggunaan R_G lebih besar (seperti 35 Ω pada IKW15N120H3) memperlambat dV/dt ke level ramah motor</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari inverter UPS yang terhubung dekat dengan filter LC, motor drive sering terhubung ke motor sejauh 10–50 meter melalui kabel yang bekerja sebagai saluran transmisi berimpedansi tidak cocok.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur atau estimasi panjang kabel antara inverter dan motor.</li><li>Jika kabel &gt;15–20 m, jaga dV/dt di bawah ~3–5 kV/µs atau tambahkan reaktor keluaran (dV/dt filter).</li><li>Pilih R_G sesuai target dV/dt sambil memeriksa kenaikan rugi E_on/E_off.</li><li>Pastikan motor berlabel inverter-duty jika frekuensi/dV/dt tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada bus V_DC = 565 V dengan waktu naik tegangan t_rv = 120 ns (sekitar 80% ayunan = 452 V), berapa laju dV/dt yang dihasilkan menuju kabel motor? [Jawaban: dV/dt = 452 V / 120 ns ≈ 3,77 kV/µs (masih ramah bagi sebagian besar motor industri standar).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa R_G acuan IKW15N120H3 (35 Ω) lebih besar daripada FGH40N60SMD (6 Ω).</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai R_G sangat kecil pada motor drive ber-kabel 50 m sehingga memicu kegagalan isolasi stator motor.</p>

  </details>

  <details>
  <summary><h3>C. Manajemen energi pengereman regeneratif (brake chopper)</h3></summary>
  <p><strong>Catatan:</strong> Melindungi bus DC 1200 V dari overvoltage.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang sirkuit brake chopper diskrit yang membuang energi balik saat motor melakukan deselerasi cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Saat deselerasi cepat, motor menjadi generator dan memompa energi balik ke kapasitor DC-link</li>
<li>V_DC dapat melonjak dari 565 V melampaui 800–900 V dan membahayakan kapasitor serta IGBT</li>
<li>Satu IGBT tunggal (tanpa dioda internal, atau DuoPack dengan dioda di paralel resistor) + resistor rem membuang kelebihan energi</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ambang penyalaan brake chopper umumnya disetel di sekitar 720–760 V DC untuk sistem 400 V AC agar tidak aktif saat fluktuasi jala-jala normal (+15% ≈ 650 V) namun segera aktif jauh sebelum batas 850–900 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan daya puncak pengereman yang harus dibuang (P_brake).</li><li>Hitung nilai resistor rem: R_brake = V_chop^2 / P_brake.</li><li>Pilih IGBT brake chopper ber-rating 1200 V dan arus I_peak ≥ V_chop / R_brake.</li><li>Tambahkan dioda freewheeling di paralel resistor rem karena kabel resistor memiliki induktansi parasitik.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sistem motor drive 400 V AC dengan tegangan kerja brake chopper V_chop = 750 V dan daya pengereman puncak P_brake = 5,0 kW, berapa resistansi R_brake dan arus puncak I_peak IGBT chopper? [Jawaban: R_brake = 750^2 / 5000 = 112,5 Ω; I_peak = 750 / 112,5 ≈ 6,67 A (IKW15N120H3 sangat memadai).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perlindungan bus DC pada Bab 16.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa memasang dioda freewheeling antiparalel pada resistor rem sehingga induktansi resistor merusak IGBT chopper.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan daya dan suhu sambungan motor drive 5,5 kW (IKW25N120T2)</h3></summary>
  <p><strong>Catatan:</strong> Studi kasus terhitung penuh perangkat 1200 V.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memverifikasi kecukupan termal IKW25N120T2 pada motor 5,5 kW di suhu lingkungan panel 50 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus motor 10,6 A RMS (I_pk = 15,0 A), V_DC = 565 V, f_sw = 6 kHz</li>
<li>Rugi estimasi per IGBT (kondisi beban penuh panas): P_cond = 10,5 W, P_sw = 7,5 W → P_IGBT = 18,0 W</li>
<li>Rugi estimasi per dioda: P_D = 4,5 W → total per pasangan = 22,5 W</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan 6 pasangan perangkat pada satu heatsink ekstrusi panjang, disipasi total jembatan adalah 135 W, yang masih mudah didinginkan oleh kipas panel standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung total panas jembatan: P_tot = 6 × 22,5 W = 135 W.</li><li>Pilih heatsink berventilasi paksa dengan R_θSA = 0,30 °C/W → T_H = 50 + (135 × 0,30) = 90,5 °C.</li><li>Dengan R_θCS = 0,6 °C/W per TO-247, T_C = 90,5 + (22,5 × 0,6) = 104,0 °C.</li><li>Dengan asumsi R_θJC = 0,55 °C/W, T_J(IGBT) = 104,0 + (18,0 × 0,55) = 113,9 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa margin keamanan suhu sambungan T_J(IGBT) = 113,9 °C terhadap batas T_vjmax = 175 °C, dan berapa kenaikan T_J jika arus motor naik 150% singkat saat akselerasi (asumsi P_IGBT naik sementara ke 32 W)? [Jawaban: Margin kontinu = 61,1 °C. Saat akselerasi singkat dengan T_C tetap 104 °C: T_J ≈ 104 + (32 × 0,55) = 121,6 °C (masih sangat aman).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan seluruh metode kalkulasi dari Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Tidak memperhitungkan suhu dalam panel tertutup (50 °C) dan hanya menghitung berdasarkan udara ruangan 25 °C.</p>

  </details>

  <details>
  <summary><h3>E. Rancangan isolasi driver dan tata letak PCB tiga-fasa diskrit</h3></summary>
  <p><strong>Catatan:</strong> Praktik keandalan isolasi kelas 1200 V.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin keselamatan operator serta ketahanan isolasi antara sisi kontrol 3,3 V dan bus daya 565–650 V DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gunakan IC gate driver terisolasi (optocoupler cepat atau isolasi kapasitif/magnetik) dengan CMTI ≥50–100 kV/µs</li>
<li>Pisahkan tanah kontrol dan tiga rel daya terisolasi dengan slot PCB</li>
<li>Jaga jarak rambat (creepage) dan udara (clearance) sesuai kelas tegangan 1200 V</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena dV/dt node U, V, W melonjak berulang kali pada beberapa kV/µs, IC driver dengan CMTI (Common-Mode Transient Immunity) rendah akan mengalami kesalahan logika dan berisiko memicu shoot-through.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih isolasi driver yang mendukung CMTI ≥50 kV/µs.</li><li>Sediakan catu terisolasi independen untuk masing-masing high-side (U+, V+, W+) dan satu bersama untuk low-side.</li><li>Buat potongan slot udara di PCB di antara domain tegangan tinggi dan rendah.</li><li>Letakkan sensor arus fasa dan jalur balik DESAT sependek mungkin.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika node fasa U berubah 565 V dalam waktu 100 ns, berapa nilai CMTI minimum yang dibutuhkan IC driver terisolasi agar kebal terhadap gangguan transien (beri margin 5×)? [Jawaban: dV/dt = 565 V / 100 ns = 5,65 kV/µs; dengan margin 5× dibutuhkan CMTI ≥ 28,25 kV/µs (praktik standar: ≥50 kV/µs).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi syarat isolasi mekanis Bab 5.E dan Bab 14.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan jalur PWM tegangan rendah 3,3 V sejajar di bawah node switching U/V/W 600 V.</p>

  </details>

  <details>
  <summary><h3>F. Sintesis checklist rilis desain IGBT diskrit (akhir buku)</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas kualifikasi atau perancangan kemasan modul IGBT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyatukan seluruh verifikasi kunci dari Bab 1 hingga Bab 20 sebagai panduan akhir sebelum produksi prototipe.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Margin tegangan V_DC + V_overshoot ≤ 80% V_CES (termasuk koreksi BV_CES suhu dingin)</li>
<li>Verifikasi V_CE(sat), E_on, E_off, Q_rr, dan R_θJC pada suhu operasi maksimum</li>
<li>Margin dead-time, kekebalan Miller (V_GE(off) negatif atau Active Miller Clamp), dan waktu DESAT &lt; t_SC</li>
<li>Sumber: <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw40n65es5-datasheet-en.pdf">Infineon IKW40N65ES5 Datasheet (650 V, 40 A, TRENCHSTOP 5)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw25n120t2-datasheet-en.pdf">Infineon IKW25N120T2 Datasheet (1200 V, 25 A, TrenchStop 2)</a>; <a href="https://www.infineon.com/assets/row/public/documents/24/49/infineon-ikw15n120h3-datasheet-en.pdf">Infineon IKW15N120H3 Datasheet (1200 V, 15 A, High-Speed Trench/Fieldstop)</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/fgh40n60smd-d.pdf">onsemi FGH40N60SMD Datasheet (600 V, 40 A, Field Stop 2)</a>; <a href="https://www.st.com/resource/en/datasheet/stgw30nc60vd.pdf">STMicroelectronics STGW30NC60VD Datasheet (600 V, 40 A, PowerMESH Fast IGBT)</a>; <a href="https://www.mouser.com/datasheet/2/196/Infineon_IGW50N65H5_DS_v02_01_EN-3163628.pdf">Infineon IGW50N65H5 Datasheet (650 V, 50 A, HighSpeed 5)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu kegagalan kecil di antara enam domain kritis (tegangan, arus, gerbang, proteksi, termal, atau tata letak) cukup untuk merusak seluruh jembatan inverter dalam hitungan mikrodetik; checklist akhir menjamin tidak ada satu pun yang terlewat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa dokumen skematik terhadap 6 datasheet primer dan batas V_GE = ±20 V.</li><li>Validasi anggaran termal IGBT dan dioda internal secara terpisah hingga T_J ≤ T_vjmax - 25 °C.</li><li>Verifikasi batas waktu proteksi hubung singkat (DESAT + soft turn-off) &lt; 10 µs.</li><li>Pastikan batas cakupan perangkat tetap pada paket diskrit (dan dokumentasikan opsi buku baru bila kelak diperlukan kemasan modul IGBT).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam review akhir desain motor drive 1200 V, ditemukan bahwa: (a) V_DC+overshoot = 900 V, (b) T_J(diode) = 138 °C (max 175 °C), dan (c) total waktu trip DESAT = 11,5 µs (t_SC = 10 µs). Parameter mana yang wajib diperbaiki sebelum rilis? [Jawaban: Parameter (c) wajib diperbaiki! Total waktu trip DESAT 11,5 µs melampaui ketahanan t_SC = 10 µs sehingga IGBT akan rusak sebelum proteksi sempat memutus arus.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas IGBT module packaging (belum dialokasikan — kandidat buku baru).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup seluruh alur buku dari konsep struktur hibrida hingga rilis desain inverter dan motor drive diskrit.</p>

  <h4>Kesalahan umum</h4>
  <p>Melangkah ke produksi massal dengan hanya menguji inverter pada beban lampu resistif suhu ruang tanpa uji hubung singkat dan suhu tinggi.</p>

  </details>

</details>

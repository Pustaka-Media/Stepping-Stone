<h1>JFET dan MOSFET: Threshold, RDS(on), dan Pemakaian</h1>

<h2>Daftar Bab Buku 43</h2>

<p><strong>Batas Cakupan:</strong> JFET (<em>n-channel</em> dan <em>p-channel</em>); <em>depletion</em> vs <em>enhancement</em> MOSFET; tegangan ambang (<code>V_th</code> / <code>V_GS(th)</code>) dan tegangan cutoff (<code>V_GS(off)</code>); resistansi on-state <code>R_DS(on)</code> beserta koefisien suhunya; dioda tubuh, kapasitansi parasit (<code>C_iss</code>, <code>C_oss</code>, <code>C_rss</code>), dan muatan gerbang sinyal kecil; serta pemakaian sebagai sakelar (<em>switching</em>: <em>low-side</em>, <em>high-side</em>, <em>level shifter</em> I2C) vs penguat sinyal kecil (<em>common-source</em>, <em>common-drain</em>, <em>common-gate</em>), sakelar analog, dan pembatas arus menggunakan enam perangkat referensi (<code>2N5457</code>, <code>J177</code>, <code>LND150</code>, <code>2N7000</code>/<code>2N7002</code>, <code>BSS138</code>, dan <code>BSS84</code>). <strong>Pengecualian tegas:</strong> Buku ini TIDAK membahas <em>power MOSFET</em> detail (trench/superjunction/SiC/GaN daya, driver gerbang arus tinggi, rugi switching kilowatt, dan heatsink daya) yang dibahas terpisah di rumpun Elektronika Daya (Elektronika, Semikonduktor, dan Mikroelektronika).</p>

<p><strong>Rujukan Utama:</strong> <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>; <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>; <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>; <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</p>

<details>
<summary><h2>Bab 1: Peta Arsitektur FET Unipolar dan Posisi dalam Perangkat Semikonduktor</h2></summary>

<p><strong>Catatan:</strong> Bab ini menetapkan fondasi konseptual transistor efek medan (FET) sebagai perangkat unipolar terkendali tegangan, membedakannya dari BJT yang terkendali arus, serta mengunci batas cakupan buku terhadap rumpun Elektronika Daya.</p>


  <details>
  <summary><h3>A. Prinsip unipolar dan pengendalian medan listrik pada kanal FET</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini hanya membahas prinsip dasar unipolar pada FET sinyal kecil; detail <em>power MOSFET</em> berada di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan mekanisme arus pembawa mayoritas pada FET dari mekanisme pembawa minoritas pada BJT beserta konsekuensi impedansi masukan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Peran terminal gate (G), drain (D), dan source (S)</li>
<li>Pembawa mayoritas: elektron pada kanal-N dan lubang pada kanal-P</li>
<li>Mengapa arus gerbang DC bernilai sangat kecil (nA hingga pA)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>FET adalah perangkat unipolar karena arus saluran utama didominasi satu jenis pembawa mayoritas. Medan listrik melintang dari gerbang mengatur lebar atau kerapatan muatan kanal sehingga resistansi drain-source berubah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi polaritas kanal dari jenis pembawa mayoritas.</li><li>Bandingkan arus bias masukan: I_G untuk FET terhadap I_B untuk BJT.</li><li>Hitung impedansi masukan DC sebagai R_in = |V_GS / I_G|.</li><li>Pastikan bias sambungan gerbang tidak melampaui batas <em>breakdown</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah JFET 2N5457 memiliki arus bocor gerbang I_GSS maksimum -1,0 nA pada V_GS = -15 V dan suhu 25 °C. Hitung impedansi masukan DC gerbang minimum. [Jawaban: R_in = 15 V / 1,0 nA = 15 GΩ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini hanya membahas prinsip dasar unipolar pada FET sinyal kecil; detail <em>power MOSFET</em> berada di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi jembatan dari Buku 42 (BJT) menuju arsitektur FET pada Bab 2 hingga Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap impedansi masukan FET selalu tak terhingga pada frekuensi tinggi padahal kapasitansi parasit C_iss menurunkan impedansi AC.</p>

  </details>

  <details>
  <summary><h3>B. Perbandingan menyeluruh JFET, depletion MOSFET, dan enhancement MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Fokus perbandingan terbatas pada perangkat diskrit sinyal kecil tanpa membahas struktur superjunction atau SiC MOSFET.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengklasifikasikan tiga keluarga FET berdasarkan mode operasi saat V_GS = 0 V serta struktur isolasi gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kondisi <em>normally-on</em> pada JFET dan depletion MOSFET</li>
<li>Kondisi <em>normally-off</em> pada enhancement MOSFET</li>
<li>Perbedaan sambungan PN terbalik terhadap lapisan oksida SiO2</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat <em>normally-on</em> menghantarkan arus I_DSS pada V_GS = 0 V dan dimatikan dengan bias gerbang berlawanan. Perangkat <em>normally-off</em> menyumbat pada V_GS = 0 V dan memerlukan |V_GS| &gt; |V_th| untuk membentuk kanal konduktif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa status konduksi pada V_GS = 0 V (I_D = 0 atau I_D = I_DSS).</li><li>Tentukan apakah gerbang diisolasi oksida (MOS) atau sambungan PN (JFET).</li><li>Petakan polaritas V_GS yang diizinkan agar tidak membias maju gerbang JFET.</li><li>Pilih keluarga sesuai kebutuhan <em>fail-safe</em> saat catu logika belum aktif.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Tiga perangkat referensi diuji pada V_GS = 0 V dan V_DS = 10 V: 2N5457 (JFET-N) mengalirkan ~3,0 mA, LND150 (depletion MOSFET-N) mengalirkan ~2,0 mA, sedangkan 2N7000 (enhancement MOSFET-N) mengalirkan &lt;1 µA. Mana yang aman sebagai sakelar <em>normally-off</em> beban sinyal? [Jawaban: 2N7000, karena kanal belum terbentuk pada V_GS = 0 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Fokus perbandingan terbatas pada perangkat diskrit sinyal kecil tanpa membahas struktur superjunction atau SiC MOSFET.</p>

  <h4>Keterkaitan</h4>
  <p>Mengikat Bab 2–6 (JFET), Bab 7–10 (enhancement MOSFET), dan Bab 11 (depletion MOSFET).</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar simbol skematik depletion MOSFET dengan JFET tanpa memperhatikan garis oksida terpisah pada gerbang.</p>

  </details>

  <details>
  <summary><h3>C. Simbol skematik, susunan kaki, dan konvensi tegangan arus FET</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup tata letak <em>footprint</em> kemasan daya seperti TO-220, D2PAK, atau PDFN yang dibahas di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan pembacaan simbol standar IEEE untuk kanal-N dan kanal-P serta meminimalkan salah pasang pin TO-92 dan SOT-23.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arah panah pada gerbang JFET dan terminal body MOSFET</li>
<li>Konvensi tanda V_GS, V_DS, dan arah positif arus I_D</li>
<li>Perbedaan pinout TO-92 pada 2N5457, J177, dan 2N7000</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada kanal-N arus drain konvensional mengalir masuk ke terminal D dan keluar dari S sehingga V_DS &gt;= 0. Pada kanal-P arus mengalir masuk ke S dan keluar dari D sehingga V_DS dan V_GS bertanda negatif terhadap source.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan terminal source dari sisi panah atau koneksi body internal.</li><li>Verifikasi polaritas tegangan jatuh V_GS terhadap terminal source, bukan ground.</li><li>Cocokkan urutan kaki dari tampilan datar kemasan pada <em>datasheet</em> pabrikan.</li><li>Tandai perbedaan pinout TO-92 (mis. D-S-G vs S-G-D) di lembar kerja.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada J177 (kanal-P, TO-92), pin 1 = D, pin 2 = S, pin 3 = G, sedangkan pada 2N7000 (TO-92), pin 1 = S, pin 2 = G, pin 3 = D. Jika 2N7000 dipasang langsung pada <em>footprint</em> J177 tanpa membalik jalur, terminal apa yang salah sambung? [Jawaban: Seluruh tiga pin tertukar: S terhubung ke jalur D, G ke jalur S, dan D ke jalur G.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tata letak <em>footprint</em> kemasan daya seperti TO-220, D2PAK, atau PDFN yang dibahas di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi acuan notasi wajib bagi seluruh persamaan bias dan analisis rangkaian pada Bab 2–20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan urutan kaki semua transistor TO-92 tanpa membaca diagram pinout pada <em>datasheet</em> masing-masing part number.</p>

  </details>

  <details>
  <summary><h3>D. Batas cakupan buku terhadap rumpun Elektronika Daya dan perangkat daya</h3></summary>
  <p><strong>Catatan:</strong> Pengecualian tegas: analisis termal heatsink, driver gate terisolasi, dan topologi bridge <em>power MOSFET</em> dibahas di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan secara tegas topik FET sinyal kecil pada buku ini dari rekayasa <em>power MOSFET</em> tegangan tinggi dan arus besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rentang arus/tegangan perangkat sinyal kecil (mA hingga ~0,5 A)</li>
<li>Topik yang dikecualikan: trench/superjunction, driver arus besar, rugi pensaklaran kW</li>
<li>Kapan perancang harus beralih dari MOSFET sinyal kecil ke <em>power MOSFET</em></li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat sinyal kecil seperti 2N7000 (200 mA), BSS138 (220 mA), dan BSS84 (-130 mA) dioptimalkan untuk logika, antarmuka, dan penguatan daya rendah, bukan konverter daya switching.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa kebutuhan arus kontinu I_D, tegangan V_DS, dan daya disipasi P_D.</li><li>Evaluasi rugi konduksi P_cond = I_D^2 * R_DS(on) pada suhu kerja maksimum.</li><li>Bandingkan terhadap batas P_D kemasan TO-92 atau SOT-23 setelah <em>derating</em>.</li><li>Jika kebutuhan melebihi batas sinyal kecil, rujuk buku di rumpun Elektronika Daya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah beban solenoid 12 V menarik arus 1,5 A kontinu. Mengapa BSS138 (I_D maks 0,22 A, R_DS(on) maks 6,0 Ω pada V_GS = 4,5 V) tidak layak dipakai? [Jawaban: Arus 1,5 A melebihi batas 0,22 A dan rugi I^2*R = 1,5^2 × 6,0 = 13,5 W jauh melampaui batas kemasan SOT-23.]</p>

  <h4>Batas Cakupan</h4>
  <p>Pengecualian tegas: analisis termal heatsink, driver gate terisolasi, dan topologi bridge <em>power MOSFET</em> dibahas di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengunci garis demarkasi Buku 43 agar tidak tumpang tindih dengan rumpun Elektronika Daya.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus rugi switching sinyal kecil secara naif untuk merancang inverter ratusan watt.</p>

  </details>

  <details>
  <summary><h3>E. Enam perangkat referensi buku dan peta pemakaian utamanya</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup perangkat RF GaN HEMT atau JFET khusus penguat derau ultra-rendah di luar enam perangkat acuan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperkenalkan enam komponen acuan dari pabrikan primer yang digunakan secara konsisten di seluruh perhitungan dan studi kasus buku.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>JFET acuan: 2N5457 (N-ch) dan J177 (P-ch)</li>
<li>Depletion MOSFET acuan: LND150 (N-ch)</li>
<li>Enhancement MOSFET acuan: 2N7000/2N7002, BSS138 (N-ch), dan BSS84 (P-ch)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap perangkat acuan mewakili satu arsitektur penting sehingga pembaca dapat membandingkan V_th, V_GS(off), I_DSS, dan R_DS(on) dari <em>datasheet</em> nyata, bukan angka hipotetis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat pabrikan, kemasan, tegangan <em>breakdown</em>, dan batas arus tiap referensi.</li><li>Kelompokkan perangkat berdasarkan mode (<em>normally-on</em> vs <em>normally-off</em>).</li><li>Petakan aplikasi khas: sakelar sinyal, <em>level shifter</em>, sumber arus, atau penguat.</li><li>Gunakan nilai maksimum terburuk (<em>worst-case</em>) saat merancang rangkaian.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan batas R_DS(on) maksimum pada suhu 25 °C antara BSS138 (V_GS = 4,5 V, I_D = 0,22 A) dan BSS84 (V_GS = -5 V, I_D = -0,10 A). [Jawaban: BSS138 maksimum 6,0 Ω, sedangkan BSS84 maksimum 10,0 Ω.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup perangkat RF GaN HEMT atau JFET khusus penguat derau ultra-rendah di luar enam perangkat acuan.</p>

  <h4>Keterkaitan</h4>
  <p>Seluruh parameter acuan pada tabel ini digunakan ulang pada Bab 4, 8, 12, 14, 18, dan 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur angka tipikal satu pabrikan dengan batas maksimum pabrikan lain tanpa memberi label sumber.</p>

  </details>

</details>


<details>
<summary><h2>Bab 2: Struktur Fisik dan Cara Kerja JFET Kanal-N</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan geometri semikonduktor JFET kanal-N, pembentukan daerah deplesi sambungan PN terbalik, mekanisme <em>pinch-off</em>, serta batas operasi gerbang agar tidak bias maju.</p>


  <details>
  <summary><h3>A. Geometri kanal-N, substrat, dan dua daerah gerbang tipe-P</h3></summary>
  <p><strong>Catatan:</strong> Tidak menurunkan persamaan difusi doping tiga dimensi proses fabrikasi wafer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan struktur fisik JFET kanal-N dan mengapa simetri drain-source memungkinkan penukaran terminal pada tipe simetris.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Lapisan kanal-N di antara difusi gerbang P+ atas dan bawah</li>
<li>Pertemuan terminal source dan drain melalui batang kanal homogen</li>
<li>Perbedaan JFET simetris (sakelar analog) vs asimetris (penguat)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>JFET kanal-N berupa batang semikonduktor tipe-N yang diapit dua wilayah tipe-P yang terhubung secara internal sebagai satu terminal gate. Arus I_D mengalir sejajar kanal dari drain menuju source melalui jalur mayoritas elektron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan jalur aliran elektron dari source menuju drain.</li><li>Amati letak dua daerah deplesi yang menjepit kanal dari dua sisi.</li><li>Identifikasi tipe simetris dari <em>datasheet</em> (mis. pernyataan <em>interchangeability</em> D/S).</li><li>Cek batas tegangan V_DG dan V_GS sebelum memberi bias balik.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2N5457, batas tegangan drain-gate maksimum adalah V_DG = 25 V dan V_GS = -25 V. Jika source di-ground dan V_GS = -5 V, berapa tegangan drain maksimum V_D sebelum melampaui V_DG? [Jawaban: V_DG = V_D - V_G = V_D - (-5 V) &lt;= 25 V, sehingga V_D maks = 20 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan difusi doping tiga dimensi proses fabrikasi wafer.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan intuisi fisik untuk persamaan <em>pinch-off</em> pada Bab 4 dan Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus I_D melewati sambungan PN seperti pada BJT padahal sambungan gerbang JFET harus selalu dibias mundur.</p>

  </details>

  <details>
  <summary><h3>B. Modulasi lebar kanal oleh daerah deplesi saat V_GS negatif</h3></summary>
  <p><strong>Catatan:</strong> Variasi fisik ketebalan kanal antar-lot dibahas sebagai parameter statistik <em>datasheet</em>, bukan simulasi proses TCAD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan bagaimana tegangan balik gerbang-source memperlebar daerah deplesi dan menaikkan resistansi kanal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketergantungan lebar deplesi W terhadap tegangan balik |V_GS|</li>
<li>Penyempitan penampang konduktif kanal saat V_GS makin negatif</li>
<li>Arti fisik tegangan <em>cutoff</em> V_GS(off) ketika kanal tertutup total</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat V_GS menjadi lebih negatif, medan listrik balik mendorong elektron bebas keluar dari dekat sambungan PN. Lebar kanal efektif berkurang sehingga resistansi R_DS naik hingga mencapai kondisi <em>cutoff</em> pada V_GS = V_GS(off).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan balik total pada sisi source: |V_GS|.</li><li>Bandingkan terhadap nilai V_GS(off) dari <em>datasheet</em> perangkat.</li><li>Amati penurunan arus drain ketika |V_GS| mendekati |V_GS(off)|.</li><li>Verifikasi bahwa I_D turun ke tingkat kebocoran nA saat V_GS &lt;= V_GS(off).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2N5457, lembar data mendefinisikan V_GS(off) pada V_DS = 15 V dan I_D = 10 nA berada di rentang -0,5 V hingga -6,0 V. Jika dua sampel memiliki V_GS(off) -1,2 V dan -4,8 V, mana yang tetap menghantar pada V_GS = -3,0 V? [Jawaban: Sampel dengan V_GS(off) = -4,8 V masih menghantar; sampel -1,2 V sudah <em>cutoff</em>.]</p>

  <h4>Batas Cakupan</h4>
  <p>Variasi fisik ketebalan kanal antar-lot dibahas sebagai parameter statistik <em>datasheet</em>, bukan simulasi proses TCAD.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pemahaman lebar rentang V_GS(off) pada perancangan bias Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan semua unit 2N5457 memiliki satu nilai V_GS(off) tunggal seperti nilai tipikal.</p>

  </details>

  <details>
  <summary><h3>C. Ketidaksimetrisan daerah deplesi akibat tegangan drain-source V_DS</h3></summary>
  <p><strong>Catatan:</strong> Efek modulasi panjang kanal secara analitik dibahas lebih ringkas pada Bab 5.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menganalisis bentuk baji (wedge) daerah deplesi ketika arus mengalir dan V_DS diperbesar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Profil potensial sepanjang kanal dari source (0 V) ke drain (V_DS)</li>
<li>Tegangan balik lebih besar di sisi drain: V_DG = V_DS - V_GS</li>
<li>Mengapa <em>pinch-off</em> selalu dimulai dari ujung drain</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena terdapat jatuh tegangan sepanjang kanal, potensial di ujung drain lebih tinggi daripada di ujung source. Akibatnya tegangan balik sambungan gate-drain lebih besar sehingga daerah deplesi paling tebal di dekat drain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan balik sisi source: V_SG = -V_GS.</li><li>Hitung tegangan balik sisi drain: V_DG = V_DS - V_GS.</li><li>Bandingkan keduanya saat V_DS &gt; 0 V untuk melihat bentuk baji kanal.</li><li>Tentukan titik mulai <em>pinch-off</em> ketika V_DG = |V_GS(off)|.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk JFET kanal-N dengan V_GS(off) = -4,0 V yang dibias V_GS = -1,5 V, berapa tegangan V_DS minimum agar terjadi <em>pinch-off</em> di ujung drain? [Jawaban: V_DS(sat) = V_GS - V_GS(off) = -1,5 - (-4,0) = 2,5 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Efek modulasi panjang kanal secara analitik dibahas lebih ringkas pada Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan geometri fisik ke batas V_DS(sat) pada kurva karakteristik keluaran Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira saat <em>pinch-off</em> kanal terputus total sehingga I_D menjadi nol; padahal medan listrik tetap menyedot elektron melewati ujung drain.</p>

  </details>

  <details>
  <summary><h3>D. Batas bias maju gerbang dan arus gerbang maksimum I_GF</h3></summary>
  <p><strong>Catatan:</strong> Proteksi lonjakan ESD tegangan kilovolt pada PCB dirinci pada Bab 19.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan bahaya membiaskan maju sambungan gate-source JFET dan cara membatasi arusnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Perilaku dioda PN saat V_GS &gt; ~0,6 V pada kanal-N</li>
<li>Batas arus maju gerbang I_GF (10 mA pada 2N5457)</li>
<li>Penambahan resistor seri gerbang sebagai proteksi sinyal lebih</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika V_GS dibuat positif melebihi tegangan nyala dioda PN sekitar 0,6–0,7 V, arus mengalir deras dari gerbang ke kanal dan merusak karakteristik impedansi tinggi. Resistor seri gerbang membatasi arus I_G agar tetap di bawah batas <em>datasheet</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa polaritas sinyal masukan puncak positif V_in(max).</li><li>Jika V_in(max) &gt; 0,5 V, hitung arus tanpa pembatas dan risikonya.</li><li>Pasang resistor seri R_G = (V_in(max) - 0,7 V) / I_G(aman).</li><li>Pastikan I_G(aman) jauh di bawah I_GF maksimum (mis. &lt;= 1 mA untuk 2N5457).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sinyal lonjakan +10 V dapat masuk ke gerbang 2N5457 (source di-ground, I_GF maks 10 mA). Hitung nilai resistor seri R_G minimum agar arus gerbang tidak melebihi 1 mA. [Jawaban: R_G = (10 - 0,7) / 1 mA = 9,3 kΩ, pilih standar 10 kΩ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Proteksi lonjakan ESD tegangan kilovolt pada PCB dirinci pada Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan dengan desain biasing dan pengaman masukan audio pada Bab 15 dan 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gerbang JFET mengambang atau terhubung langsung ke sumber tegangan rendah-impedansi positif tanpa resistor pembatas.</p>

  </details>

  <details>
  <summary><h3>E. Arus bocor gerbang I_GSS dan ketergantungannya terhadap suhu</h3></summary>
  <p><strong>Catatan:</strong> Arus bocor MOSFET akibat oksida dibahas terpisah pada Bab 7 dan Bab 18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung dampak kenaikan eksponensial arus bocor sambungan gerbang JFET terhadap rangkaian berimpedansi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Perbandingan I_GSS pada 25 °C (-1,0 nA) vs 100 °C (-200 nA) pada 2N5457</li>
<li>Tegangan offset error akibat I_GSS × R_G</li>
<li>Aturan pemilihan nilai maksimum R_G pada penguat atau buffer</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebagai arus balik sambungan PN, I_GSS pada JFET berlipat ganda kira-kira setiap kenaikan suhu ~10 °C. Pada resistor gerbang bernilai megaohm, arus bocor panas ini menggeser titik kerja DC dan menghasilkan offset tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil spesifikasi I_GSS pada suhu kerja tertinggi dari <em>datasheet</em>.</li><li>Kalikan dengan resistor bias gerbang R_G untuk memperoleh V_err = I_GSS * R_G.</li><li>Bandingkan V_err terhadap tegangan bias V_GS yang diharapkan.</li><li>Perkecil R_G atau pilih JFET berarus bocor rendah bila V_err &gt; 5% dari V_GS.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2N5457 dengan R_G = 1 MΩ, berapa tegangan offset DC pada gerbang saat suhu ruang (I_GSS = -1,0 nA) dibanding saat suhu 100 °C (I_GSS = -200 nA)? [Jawaban: Pada 25 °C sebesar 1,0 mV; pada 100 °C melonjak menjadi 200 mV (0,2 V).]</p>

  <h4>Batas Cakupan</h4>
  <p>Arus bocor MOSFET akibat oksida dibahas terpisah pada Bab 7 dan Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi batasan praktis bagi penguat sumber impedansi tinggi pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai I_GSS pada 25 °C untuk merancang sirkuit di ruang mesin bersuhu 85–100 °C.</p>

  </details>

</details>


<details>
<summary><h2>Bab 3: JFET Kanal-P dan Simetri Polaritas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membalikkan konvensi polaritas ke JFET kanal-P menggunakan perangkat referensi J177, menyoroti peran pembawa lubang, mobilitas, serta keunggulannya dalam sakelar analog dan catu negatif.</p>


  <details>
  <summary><h3>A. Struktur kanal-P, pembawa lubang, dan perbedaan mobilitas</h3></summary>
  <p><strong>Catatan:</strong> Tidak menghitung mobilitas lubang dari teori pita energi kristal semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dampak mobilitas lubang yang lebih rendah terhadap ukuran die dan resistansi R_DS(on) JFET kanal-P.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kanal-P dengan gerbang tipe-N+</li>
<li>Mobilitas lubang (~1/2 hingga 1/3 elektron) pada silikon</li>
<li>Kompensasi area kanal atau doping pada perangkat sinyal kecil</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>JFET kanal-P mengalirkan arus melalui pembawa mayoritas lubang dari source menuju drain. Karena mobilitas lubang lebih rendah dibanding elektron, untuk geometri yang sama JFET kanal-P memiliki R_DS(on) lebih tinggi atau kapasitansi lebih besar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi polaritas sambungan PN gerbang (tipe-N) terhadap kanal (tipe-P).</li><li>Tentukan arah arus konvensional I_D (keluar dari drain, masuk ke source).</li><li>Bandingkan r_DS(on) tipikal perangkat kanal-P terhadap kanal-N sekelas.</li><li>Periksa kapasitansi C_iss bila dipakai untuk frekuensi menengah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada J177 (kanal-P), <em>datasheet</em> mencantumkan r_DS(on) maksimum 300 Ω pada V_GS = 0 V dan V_DS = -0,1 V. Bila dipakai mengalirkan arus sinyal 0,5 mA, berapa jatuh tegangan pada kanal aktif? [Jawaban: V_DS = 0,5 mA × 300 Ω = 0,15 V (atau 150 mV maks).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menghitung mobilitas lubang dari teori pita energi kristal semikonduktor.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi perspektif kanal-N dari Bab 2 dan mempersiapkan aplikasi sakelar analog Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan tegangan negatif V_GS ke kanal-P untuk mematikannya; padahal untuk kanal-P dibutuhkan V_GS positif.</p>

  </details>

  <details>
  <summary><h3>B. Konvensi tegangan cutoff positif V_GS(off) pada kanal-P</h3></summary>
  <p><strong>Catatan:</strong> Penggeseran level untuk sakelar sinyal AC dua arah dirinci pada Bab 17.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kesalahan polaritas ketika mengendalikan JFET kanal-P dari logika positif atau op-amp catu ganda.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Makna V_GS(off) = +0,8 V hingga +2,25 V pada J177</li>
<li>Keadaan ON pada V_GS = 0 V dan keadaan OFF saat V_GS &gt;= V_GS(off)</li>
<li>Batas tegangan <em>breakdown</em> gerbang V_GS = 30 V pada J177</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada JFET kanal-P, sambungan gerbang (N+) terhadap kanal (P) berada pada bias balik ketika V_GS bernilai positif. Menaikkan V_GS hingga melewati batas atas V_GS(off) menjepit kanal dan mematikan arus drain.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca rentang V_GS(off) dari <em>datasheet</em> (untuk J177: 0,8 V sampai 2,25 V).</li><li>Tetapkan V_GS(ON) = 0 V agar R_DS(on) minimum.</li><li>Tetapkan V_GS(OFF) &gt; V_GS(off,max) dengan margin aman.</li><li>Pastikan V_GS(OFF) tidak melampaui peringkat maksimum V_GS (30 V).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah J177 memiliki source pada tegangan 0 V dan harus dimatikan sepenuhnya menggunakan sinyal logika. Apakah sinyal 3,3 V cukup untuk mematikan seluruh populasi J177? [Jawaban: Ya, karena 3,3 V melebihi batas atas V_GS(off,max) = 2,25 V dengan margin 1,05 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Penggeseran level untuk sakelar sinyal AC dua arah dirinci pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Memungkinkan perbandingan langsung dengan bias negatif 2N5457 dari Bab 2.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan tanda negatif V_GS(off) dari <em>datasheet</em> kanal-N ke desain driver kanal-P.</p>

  </details>

  <details>
  <summary><h3>C. Karakteristik simetri drain-source dan aliran arus dua arah</h3></summary>
  <p><strong>Catatan:</strong> Distorsi harmonik orde tinggi pada tegangan sinyal besar dibahas ringkas pada Bab 17.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat simetris J177 agar dapat melewatkan sinyal AC negatif maupun positif tanpa distorsi dioda.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arti <em>interchangeability</em> drain dan source pada J177</li>
<li>Operasi <em>bilateral</em> pada daerah ohmik kecil (|V_DS| &lt;= 0,1 V)</li>
<li>Ketiadaan dioda tubuh drain-source seperti pada DMOS MOSFET</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan DMOS MOSFET yang memiliki dioda tubuh parasit, JFET simetris tidak memiliki jalur pintas satu arah antara D dan S. Selama gerbang selalu bias balik terhadap kedua ujung kanal, arus dapat mengalir dua arah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi dari <em>datasheet</em> bahwa terminal drain dan source simetris.</li><li>Jaga tegangan gerbang lebih positif dari puncak positif sinyal AC saat OFF.</li><li>Jaga |V_DS| tetap kecil saat ON agar kanal berperilaku sebagai resistor linier.</li><li>Periksa bahwa V_GD maupun V_GS tidak pernah bias maju pada kedua setengah siklus.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika J177 melewatkan sinyal audio ±1,0 V_p saat dalam keadaan OFF, berapa tegangan gerbang positif minimum V_G yang diperlukan agar seluruh unit J177 (V_GS(off,max) = 2,25 V) tetap mati pada puncak positif sinyal? [Jawaban: V_G &gt;= 1,0 V + 2,25 V = +3,25 V (aman gunakan +5 V).]</p>

  <h4>Batas Cakupan</h4>
  <p>Distorsi harmonik orde tinggi pada tegangan sinyal besar dibahas ringkas pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap struktur dioda tubuh MOSFET pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan gerbang hanya ke +2,5 V sehingga JFET tetap bocor ketika sinyal audio mencapai puncak +1,0 V.</p>

  </details>

  <details>
  <summary><h3>D. Kebocoran kondisi OFF (I_D(off)) dan waktu pensaklaran J177</h3></summary>
  <p><strong>Catatan:</strong> Arsitektur <em>multiplexer</em> terintegrasi (IC analog switch CMOS) berada di luar lingkup perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi kinerja isolasi dan kecepatan switching JFET kanal-P pada rangkaian <em>sample-and-hold</em> atau <em>multiplexer</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus bocor I_D(off) tipikal -10 pA pada J177</li>
<li>Waktu t_on tipikal 25 ns dan perbandingan dengan sakelar mekanis</li>
<li>Dampak injeksi muatan gerbang pada kapasitor hold</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat berada di daerah <em>cutoff</em>, kanal-P J177 hanya meloloskan arus bocor orde pikoampere. Kecepatan pensaklaran orde puluhan nanodetik memadai untuk <em>chopper</em>, <em>multiplexer</em> analog, dan pengalih penguatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi nilai I_D(off) pada suhu kerja aplikasi.</li><li>Hitung laju peluruhan tegangan kapasitor hold: dV/dt = |I_D(off)| / C_H.</li><li>Bandingkan t_on/t_off terhadap periode pensaklaran minimum.</li><li>Ukur apakah transien gerbang mengganggu simpul berimpedansi tinggi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kapasitor hold C_H = 100 pF menggunakan sakelar J177 dengan I_D(off) tipikal 10 pA. Hitung laju penurunan (<em>droop rate</em>) tegangan kapasitor saat sakelar OFF. [Jawaban: dV/dt = 10×10^-12 / 100×10^-12 = 0,1 V/s (atau 100 µV/ms).]</p>

  <h4>Batas Cakupan</h4>
  <p>Arsitektur <em>multiplexer</em> terintegrasi (IC analog switch CMOS) berada di luar lingkup perangkat diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan desain sakelar analog di Bab 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek kenaikan eksponensial arus bocor terhadap suhu saat menghitung akurasi <em>sample-and-hold</em>.</p>

  </details>

  <details>
  <summary><h3>E. Pemilihan pasangan komplementer JFET untuk rangkaian catu ganda</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas pencocokan pasangan monolitik dual-JFET yang harganya jauh lebih tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami keterbatasan pencocokan antara JFET kanal-N dan kanal-P dibanding pasangan komplementer BJT.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Perbedaan V_GS(off) dan I_DSS antara 2N5457 dan J177</li>
<li>Dampak ketidaksimetrisan g_fs pada penguat <em>push-pull</em></li>
<li>Strategi kompensasi memakai resistor source terpisah</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak seperti BJT yang memiliki pasangan komplementer ketat seperti 2N3904/2N3906, pasangan JFET diskrit sering memiliki rentang V_GS(off) dan r_DS(on) berbeda jauh sehingga membutuhkan penyesuaian bias per cabang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan rentang V_GS(off), I_DSS, dan P_D kedua perangkat.</li><li>Verifikasi apakah keduanya berbagi batas tegangan maksimum V_DG/V_GS.</li><li>Rancang jaringan bias independen atau trimmer jika simetri DC penting.</li><li>Uji pada dua suhu berbeda untuk melihat pergeseran titik kerja.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan daya disipasi maksimum P_D dan <em>derating</em> termal antara 2N5457 (TO-92) dan J177 (TO-92). [Jawaban: 2N5457 memiliki P_D = 625 mW (derate 5,0 mW/°C), sedangkan J177 memiliki P_D = 350 mW (derate 2,8 mW/°C).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas pencocokan pasangan monolitik dual-JFET yang harganya jauh lebih tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi penutup kajian fisik JFET sebelum masuk ke pemodelan kuantitatif Bab 4.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap JFET kanal-N dan kanal-P acak memiliki kurva karakteristik cermin yang identik.</p>

  </details>

</details>


<details>
<summary><h2>Bab 4: Persamaan Shockley dan Kurva Karakteristik Transfer JFET</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas model matematis kuadratik Shockley yang menghubungkan arus drain I_D dengan tegangan gerbang-source V_GS pada daerah saturasi JFET, termasuk penentuan kemiringan transkonduktansi.</p>


  <details>
  <summary><h3>A. Bentuk baku persamaan Shockley dan syarat keberlakuannya</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup efek <em>subthreshold</em> di bawah V_GS(off) yang dikontrol arus bocor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan persamaan Shockley secara akurat untuk memprediksi arus drain JFET dalam daerah saturasi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan I_D = I_DSS * (1 - V_GS / V_GS(off))^2</li>
<li>Syarat: kanal dalam saturasi dan V_GS berada di antara V_GS(off) dan 0</li>
<li>Validitas polaritas rasio V_GS / V_GS(off) pada N-ch maupun P-ch</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Persamaan Shockley memodelkan kurva transfer parabola JFET dari arus maksimum I_DSS (saat V_GS = 0) hingga nol (saat V_GS = V_GS(off)). Karena rasio V_GS/V_GS(off) selalu tak-negatif dalam daerah kerja normal, persamaan ini berlaku baik untuk kanal-N maupun kanal-P.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan perangkat berada di daerah saturasi (|V_DS| &gt;= |V_GS - V_GS(off)|).</li><li>Substitusikan nilai V_GS dan V_GS(off) dengan tanda yang sama.</li><li>Cek rasio u = V_GS / V_GS(off); pastikan 0 &lt;= u &lt;= 1.</li><li>Hitung I_D = I_DSS * (1 - u)^2.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 2N5457 tipikal memiliki I_DSS = 3,0 mA dan V_GS(off) = -3,0 V. Hitung arus drain I_D dalam daerah saturasi pada V_GS = -1,5 V. [Jawaban: u = -1,5 / -3,0 = 0,5; I_D = 3,0 × (1 - 0,5)^2 = 0,75 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup efek <em>subthreshold</em> di bawah V_GS(off) yang dikontrol arus bocor.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi inti perhitungan bias DC JFET pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan nilai V_GS lebih negatif daripada V_GS(off) ke dalam rumus kuadrat sehingga rumus keliru menghasilkan arus I_D positif lagi.</p>

  </details>

  <details>
  <summary><h3>B. Penurunan transkonduktansi g_m dari kurva Shockley</h3></summary>
  <p><strong>Catatan:</strong> Pendekatan ini mengabaikan variasi g_m akibat perubahan panjang kanal (g_os).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung transkonduktansi maksimum g_m0 dan g_m pada sembarang titik bias DC.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Turunan pertama: g_m = dI_D / dV_GS</li>
<li>Parameter g_m0 = 2 * I_DSS / |V_GS(off)|</li>
<li>Hubungan proporsional g_m = g_m0 * (1 - V_GS / V_GS(off))</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transkonduktansi menyatakan seberapa sensitif arus drain terhadap perubahan kecil tegangan gerbang-source. Nilainya tertinggi pada V_GS = 0 V (g_m0) dan menurun secara linier mendekati nol saat V_GS menuju V_GS(off).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung g_m0 = 2 * I_DSS / |V_GS(off)|.</li><li>Tentukan nilai bias V_GS yang digunakan.</li><li>Evaluasi g_m = g_m0 * (1 - V_GS / V_GS(off)).</li><li>Alternatif cepat bila I_D diketahui: g_m = g_m0 * sqrt(I_D / I_DSS).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan 2N5457 dengan I_DSS = 3,0 mA dan V_GS(off) = -3,0 V, hitung g_m0 serta g_m pada titik kerja I_D = 0,75 mA. [Jawaban: g_m0 = 2 × 3,0 mA / 3,0 V = 2,0 mS; g_m = 2,0 mS × sqrt(0,75 / 3,0) = 1,0 mS.]</p>

  <h4>Batas Cakupan</h4>
  <p>Pendekatan ini mengabaikan variasi g_m akibat perubahan panjang kanal (g_os).</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai langsung dalam perhitungan penguatan tegangan A_v = -g_m * R_D pada Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai <em>datasheet</em> g_fs (pada V_GS = 0 V) secara langsung untuk titik bias I_D yang jauh lebih kecil dari I_DSS.</p>

  </details>

  <details>
  <summary><h3>C. Kurva sebaran (min-typ-max) dan implikasinya terhadap desain</h3></summary>
  <p><strong>Catatan:</strong> Metode <em>binning</em> pabrikan untuk mempersempit sebaran dibahas pada Bab 18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan dua kurva transfer ekstrem dari satu nomor komponen JFET yang sama untuk analisis kasus terburuk.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kurva batas bawah (I_DSS,min dan |V_GS(off),min|)</li>
<li>Kurva batas atas (I_DSS,max dan |V_GS(off),max|)</li>
<li>Mengapa lebar sebaran 2N5457 sangat menantang bias tegangan tetap</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Variasi ketebalan kanal dan profil doping selama fabrikasi menghasilkan sebaran I_DSS dan V_GS(off) yang sangat lebar pada satu tipe JFET. Desain harus tetap stabil baik saat memasang unit minimum maupun unit maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil pasangan nilai (I_DSS,min, V_GS(off),min) dan (I_DSS,max, V_GS(off),max).</li><li>Gambar kedua parabola Shockley pada satu bidang V_GS vs I_D.</li><li>Tarik garis beban bias untuk membaca rentang I_D(min) hingga I_D(max).</li><li>Jika variasi I_D terlalu lebar, gunakan umpan balik source (<em>self-bias</em>) atau divider.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Datasheet</em> 2N5457 menyebut I_DSS = 1,0–5,0 mA (rasio 5:1) dan V_GS(off) = -0,5 hingga -6,0 V (rasio 12:1). Hitung rasio arus pada dua unit berbeda jika keduanya dipaksa bias tetap V_GS = -0,6 V. [Jawaban: Unit V_GS(off) = -0,5 V sudah mati (I_D ≈ 0 mA), sedangkan unit V_GS(off) = -6,0 V mengalirkan 5,0 × (1 - 0,1)^2 = 4,05 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Metode <em>binning</em> pabrikan untuk mempersempit sebaran dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Memotivasi strategi <em>self-bias</em> dan pembagi tegangan pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang rangkaian bias tetap berdasarkan nilai tipikal tunggal lalu gagal saat produksi massal.</p>

  </details>

  <details>
  <summary><h3>D. Aturan praktis titik setengah arus (I_D = I_DSS/4)</h3></summary>
  <p><strong>Catatan:</strong> Akurasi sketsa manual dibatasi oleh penyimpangan kurva nyata akibat resistansi seri source dan drain.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menggunakan patokan cepat untuk memetakan empat titik kunci kurva Shockley tanpa kalkulator grafik.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Titik (0, I_DSS)</li>
<li>Titik (0,3·V_GS(off), 0,5·I_DSS)</li>
<li>Titik (0,5·V_GS(off), 0,25·I_DSS) dan (V_GS(off), 0)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena bentuknya parabola kuadratik, seperempat arus I_DSS selalu dicapai tepat pada setengah tegangan <em>cutoff</em>. Setengah arus I_DSS berada di sekitar 0,293 × V_GS(off) (sering dibulatkan 0,3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Plot titik puncak arus di (0 V, I_DSS).</li><li>Plot titik potong di (V_GS(off), 0 mA).</li><li>Tandai (0,5 * V_GS(off), 0,25 * I_DSS) sebagai titik tengah kurva.</li><li>Tandai (0,3 * V_GS(off), 0,5 * I_DSS) dan hubungkan secara halus.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah JFET memiliki I_DSS = 8,0 mA dan V_GS(off) = -4,0 V. Tentukan koordinat titik setengah arus (I_D = 4,0 mA) dan seperempat arus (I_D = 2,0 mA). [Jawaban: I_D = 4,0 mA pada V_GS ≈ -1,17 V (≈ -1,2 V); I_D = 2,0 mA pada V_GS = -2,0 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Akurasi sketsa manual dibatasi oleh penyimpangan kurva nyata akibat resistansi seri source dan drain.</p>

  <h4>Keterkaitan</h4>
  <p>Mempercepat pembacaan garis beban grafis pada Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan separuh tegangan <em>cutoff</em> menghasilkan separuh arus I_DSS (kesalahan linierisasi).</p>

  </details>

  <details>
  <summary><h3>E. Ekstraksi I_DSS dan V_GS(off) dari dua titik pengukuran nyata</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran otomatis menggunakan <em>curve tracer</em> profesional dirinci pada Bab 19.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan parameter Shockley suatu JFET di bangku kerja hanya dari dua pasangan bacaan (V_GS, I_D).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pengukuran langsung I_DSS pada V_GS = 0 V dengan pulsa singkat</li>
<li>Menyelesaikan V_GS(off) dari satu titik arus sedang</li>
<li>Menghindari pemanasan diri saat mengukur I_DSS</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk mengkarakterisasi satu sampel JFET diskrit secara praktis, ukur I_DSS pada V_GS = 0 V dalam keadaan saturasi, lalu ukur arus I_D1 pada satu tegangan V_GS1. Dari rasio arus tersebut nilai V_GS(off) dapat dihitung analitis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ukur I_DSS saat V_GS = 0 V dan V_DS cukup tinggi (mis. 10–15 V) dengan pulsa cepat.</li><li>Atur V_GS = V_GS1 hingga arus turun ke sekitar 25–50% dari I_DSS.</li><li>Hitung V_GS(off) = V_GS1 / (1 - sqrt(I_D1 / I_DSS)).</li><li>Verifikasi dengan titik uji ketiga dan catat deviasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sampel JFET diukur: I_DSS = 4,0 mA (V_GS = 0 V) dan I_D1 = 1,0 mA pada V_GS1 = -1,8 V. Hitung perkiraan V_GS(off). [Jawaban: sqrt(1,0/4,0) = 0,5; V_GS(off) = -1,8 / (1 - 0,5) = -3,6 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran otomatis menggunakan <em>curve tracer</em> profesional dirinci pada Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Berguna langsung pada eksperimen laboratorium Bab 19 dan pemilihan komponen Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Membaca I_DSS pada V_DS terlalu kecil (masih di daerah ohmik) sehingga menghasilkan taksiran I_DSS terlalu rendah.</p>

  </details>

</details>


<details>
<summary><h2>Bab 5: Daerah Triode (Ohmik), Pinch-Off, dan Saturasi JFET</h2></summary>

<p><strong>Catatan:</strong> Bab ini memetakan seluruh bidang kurva keluaran I_D terhadap V_DS pada JFET, membedakan fungsi sakelar/resistor di daerah <em>triode</em> dari fungsi penguat di daerah saturasi, serta memodelkan kemiringan keluaran g_os.</p>


  <details>
  <summary><h3>A. Batas kurva parabola pinch-off V_DS(sat) = V_GS - V_GS(off)</h3></summary>
  <p><strong>Catatan:</strong> Persamaan transisi halus seperti model Spice Shichman-Hodges tidak diturunkan penuh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan secara akurat daerah <em>triode</em> (ohmik) dan daerah saturasi (aktif) pada grafik keluaran I_D–V_DS.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Definisi tegangan efektif V_ov = V_GS - V_GS(off)</li>
<li>Kurva batas I_D(sat) = I_DSS * (V_DS(sat) / V_GS(off))^2</li>
<li>Mengapa nilai V_DS(sat) mengecil saat |V_GS| membesar</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk kanal-N, transisi dari daerah ohmik ke saturasi terjadi saat V_DS mencapai tegangan lebih (<em>overdrive</em>) V_GS - V_GS(off). Semakin negatif V_GS, semakin kecil V_DS yang dibutuhkan untuk mencapai kondisi <em>pinch-off</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung tegangan batas V_DS(sat) = V_GS - V_GS(off) untuk tiap garis V_GS.</li><li>Jika V_DS &lt; V_DS(sat), perangkat bekerja di daerah <em>triode</em> (ohmik).</li><li>Jika V_DS &gt;= V_DS(sat), perangkat bekerja di daerah saturasi.</li><li>Pastikan V_DS &lt; V_DG(max) - |V_GS| agar tidak <em>breakdown</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk JFET kanal-N dengan V_GS(off) = -4,0 V, tentukan daerah operasi jika V_GS = -1,0 V dan V_DS = 2,0 V. [Jawaban: V_DS(sat) = -1,0 - (-4,0) = 3,0 V. Karena V_DS = 2,0 V &lt; 3,0 V, perangkat berada di daerah <em>triode</em> (ohmik).]</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan transisi halus seperti model Spice Shichman-Hodges tidak diturunkan penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi dasar penggunaan JFET sebagai penguat (Bab 15) vs resistor terkendali tegangan (Bab 17).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyebut daerah saturasi JFET sebagai 'sakelar ON penuh' seperti istilah saturasi pada BJT; artinya justru berkebalikan.</p>

  </details>

  <details>
  <summary><h3>B. Perilaku ohmik linier pada V_DS kecil dan rumus r_DS(on)</h3></summary>
  <p><strong>Catatan:</strong> Linearisasi umpan balik dengan resistor dari drain ke gate dibahas sebagai teknik terapan pada Bab 17.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung resistansi kanal JFET sebagai resistor yang nilainya dapat dikendalikan lewat tegangan gerbang V_GS.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Aproksimasi r_DS(0) = |V_GS(off)| / (2 * I_DSS) pada V_GS = 0</li>
<li>Kenaikan r_DS saat V_GS mendekati V_GS(off)</li>
<li>Rumus r_DS = r_DS(0) / (1 - V_GS / V_GS(off)) untuk |V_DS| sangat kecil</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat tegangan drain-source sangat kecil dibandingkan |V_GS - V_GS(off)|, lebar daerah deplesi hampir seragam di sepanjang kanal. Akibatnya JFET bertindak seperti resistor murni yang dikendalikan tegangan V_GS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan kondisi |V_DS| &lt;&lt; |V_GS - V_GS(off)| (lazimnya &lt;= 0,1 V).</li><li>Hitung resistansi minimum r_DS(0) = |V_GS(off)| / (2 * I_DSS) = 1 / g_m0.</li><li>Evaluasi r_DS(V_GS) = r_DS(0) / (1 - V_GS / V_GS(off)).</li><li>Periksa batas daya I_D^2 * r_DS agar kanal tidak memanas.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 2N5457 tipikal dengan I_DSS = 3,0 mA dan V_GS(off) = -3,0 V, hitung resistansi kanal linier r_DS pada V_GS = 0 V dan pada V_GS = -1,5 V. [Jawaban: r_DS(0) = 3,0 / (2×3,0 mA) = 500 Ω; pada -1,5 V, r_DS = 500 / (1 - 0,5) = 1,0 kΩ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Linearisasi umpan balik dengan resistor dari drain ke gate dibahas sebagai teknik terapan pada Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menjelaskan nilai r_DS(on) pada spesifikasi J177 (300 Ω maks @ -0,1 V).</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus resistor linier r_DS ketika V_DS sudah melampaui 0,5 V sehingga sinyal mengalami distorsi kuat.</p>

  </details>

  <details>
  <summary><h3>C. Konduktansi keluaran g_os dan resistansi keluaran r_o pada saturasi</h3></summary>
  <p><strong>Catatan:</strong> Persamaan analitik panjang kanal mikroskopis dibahas pada tingkat IC analog terpisah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan kemiringan kurva I_D–V_DS datar yang tidak sempurna ke dalam model sinyal kecil.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Definisi g_os = ∂I_D / ∂V_DS dan r_o = 1 / g_os</li>
<li>Nilai g_os 2N5457: 10–50 µS (r_o sekitar 20 kΩ–100 kΩ)</li>
<li>Dampak r_o terhadap penguatan tegangan maksimum dan regulasi sumber arus</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah saturasi ideal, I_D tidak bergantung pada V_DS. Pada perangkat nyata, kenaikan V_DS sedikit memperpendek panjang kanal efektif sehingga arus sedikit menanjak dengan kemiringan g_os.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil g_os dari <em>datasheet</em> pada kondisi V_DS dan f uji.</li><li>Hitung r_o = 1 / g_os.</li><li>Bandingkan r_o terhadap beban R_D dalam penguat.</li><li>Hitung penguatan bersih menggunakan R_D paralel r_o.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada 2N5457 dengan g_os = 50 µS (kasus terburuk pada <em>datasheet</em>), berapa resistansi keluaran r_o? Jika R_D = 4,7 kΩ, berapa persen penurunan penguatan akibat r_o? [Jawaban: r_o = 1 / 50 µS = 20 kΩ; R_D||r_o = 3,81 kΩ, sehingga penguatan turun sekitar 19%.]</p>

  <h4>Batas Cakupan</h4>
  <p>Persamaan analitik panjang kanal mikroskopis dibahas pada tingkat IC analog terpisah.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan dalam model hibrida-pi pada Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan r_o ketika menggunakan beban sumber arus aktif berimpedansi sangat tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Daerah breakdown longsoran dan batas tegangan drain-gate</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas avalanche berulang pada MOSFET daya tinggi (ranah Elektronika Daya).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung tegangan aman maksimum V_DS agar JFET tidak memasuki daerah lonjakan arus avalanche.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mekanisme <em>breakdown</em> pada sambungan gate-drain paling terbebani</li>
<li>Hubungan V_DS(max) = V_(BR)DG - |V_GS|</li>
<li>Dampak termal bila arus <em>breakdown</em> tidak dibatasi resistor</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Breakdown</em> selalu terjadi terlebih dahulu di ujung drain tempat tegangan balik sambungan PN mencapai puncak. Semakin negatif bias V_GS, semakin rendah tegangan V_DS tambahan yang mampu ditahan sebelum <em>breakdown</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat V_DG atau V_(BR)GSS dari <em>datasheet</em>.</li><li>Kurangi dengan |V_GS| maksimum dalam rangkaian.</li><li>Terapkan margin keamanan minimal 20% terhadap tegangan catu tertinggi.</li><li>Lindungi terhadap transien beban induktif bila perlu.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada JFET dengan V_(BR)GSS = -25 V yang digunakan dengan V_GS = -5 V saat OFF, berapa batas V_DS teoretis maksimum sebelum <em>breakdown</em> dan batas desain dengan margin 20%? [Jawaban: Batas teoretis = 25 - 5 = 20 V; batas desain dengan margin 20% = 16 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas avalanche berulang pada MOSFET daya tinggi (ranah Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi aturan keselamatan peringkat maksimum pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memeriksa V_DS terhadap V_DG tanpa memperhitungkan tambahan tegangan |V_GS|.</p>

  </details>

  <details>
  <summary><h3>E. Efek suhu pada kurva keluaran dan titik kompensasi TC nol (ZTC)</h3></summary>
  <p><strong>Catatan:</strong> Analisis pergeseran ZTC presisi memakai parameter SPICE tingkat lanjut tidak dirinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan dua mekanisme suhu yang saling berlawanan pada JFET sehingga muncul titik arus tanpa pergeseran termal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penurunan mobilitas pembawa seiring kenaikan suhu (menurunkan I_D)</li>
<li>Pengecilan tegangan penghalang sambungan PN (menurunkan |V_GS(off)|)</li>
<li>Keberadaan titik Zero Temperature Coefficient (ZTC)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada arus besar (dekat I_DSS), penurunan mobilitas mendominasi sehingga I_D turun saat memanas (sifat stabil anti-runaway). Pada arus kecil (dekat <em>cutoff</em>), penyempitan daerah deplesi mendominasi sehingga I_D justru naik. Di antara keduanya terdapat titik ZTC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Amati kurva transfer pada suhu -55 °C, 25 °C, dan 125 °C di <em>datasheet</em>.</li><li>Temukan titik perpotongan ketiga kurva tersebut sebagai V_GS(ZTC).</li><li>Gunakan bias dekat V_GS(ZTC) untuk aplikasi penguat stabilitas tinggi.</li><li>Pastikan <em>derating</em> daya dipenuhi pada suhu lingkungan maksimum.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 2N5457 dengan V_GS(off) = -3,0 V kira-kira menunjukkan titik ZTC sekitar 0,63 V di atas V_GS(off), yaitu V_GS ≈ -2,37 V. Hitung perkiraan arus ZTC jika I_DSS = 3,0 mA. [Jawaban: I_D(ZTC) = 3,0 × (1 - (-2,37 / -3,0))^2 = 3,0 × 0,21^2 ≈ 0,13 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis pergeseran ZTC presisi memakai parameter SPICE tingkat lanjut tidak dirinci.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan terhadap sifat suhu V_th dan R_DS(on) MOSFET pada Bab 8 dan Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus I_D semua JFET selalu turun saat suhu naik tanpa memeriksa apakah bias berada di dekat <em>cutoff</em>.</p>

  </details>

</details>


<details>
<summary><h2>Bab 6: Bias DC JFET: Self-Bias, Voltage-Divider, dan Sumber Arus Konstan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas perancangan jaringan bias DC praktis untuk menempatkan titik kerja Q pada daerah saturasi JFET secara stabil terhadap sebaran komponen dan suhu.</p>


  <details>
  <summary><h3>A. Self-bias dengan resistor source R_S dan garis beban bias</h3></summary>
  <p><strong>Catatan:</strong> Pemasangan kapasitor bypass C_S untuk penguatan AC dibahas pada Bab 15.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang rangkaian bias tunggal-catu paling umum untuk JFET dengan umpan balik negatif alami.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Syarat V_G = 0 V melalui resistor <em>pull-down</em> R_G besar</li>
<li>Persamaan garis bias V_GS = -I_D * R_S</li>
<li>Stabilitas otomatis terhadap kenaikan arus I_D</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada konfigurasi <em>self-bias</em>, arus drain yang melewati R_S mengangkat tegangan source menjadi +I_D·R_S sehingga V_GS otomatis menjadi negatif. Jika suatu sampel JFET memiliki I_DSS lebih besar, tegangan source ikut naik dan menahan laju pertambahan arus.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus kerja target I_DQ dan tegangan V_GSQ dari kurva Shockley.</li><li>Hitung R_S = |V_GSQ| / I_DQ.</li><li>Pilih resistor gerbang R_G (lazimnya 470 kΩ–1 MΩ) untuk impedansi masukan tinggi.</li><li>Hitung R_D agar V_DSQ &gt;= V_GSQ - V_GS(off) + ruang ayun sinyal.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk 2N5457 tipikal (I_DSS = 3,0 mA, V_GS(off) = -3,0 V) dengan catu V_DD = 12 V, diinginkan I_DQ = 0,75 mA dan V_DSQ = 5 V. Hitung R_S dan R_D. [Jawaban: Dari Bab 4, V_GSQ = -1,5 V; R_S = 1,5 V / 0,75 mA = 2,0 kΩ; V_RD = 12 - 5 - 1,5 = 5,5 V, maka R_D = 5,5 / 0,75 mA = 7,33 kΩ (standar 6,8 kΩ atau 7,5 kΩ).]</p>

  <h4>Batas Cakupan</h4>
  <p>Pemasangan kapasitor bypass C_S untuk penguatan AC dibahas pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan langsung kurva Shockley dari Bab 4 dan syarat saturasi Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan resistor R_G sehingga gerbang mengambang dan tegangan bias ditentukan muatan statis.</p>

  </details>

  <details>
  <summary><h3>B. Bias pembagi tegangan (voltage-divider) untuk stabilitas sebaran lebar</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas biasing umpan balik aktif berbasis op-amp.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memperketat variasi arus drain I_D antar-sampel JFET dengan menggabungkan tegangan gerbang positif V_G dan R_S lebih besar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan garis bias V_GS = V_G - I_D * R_S</li>
<li>Pengurangan sensitivitas terhadap sebaran I_DSS dan V_GS(off)</li>
<li>Pemilihan R_1 dan R_2 agar impedansi masukan tetap tinggi</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menaikkan tegangan gerbang V_G ke nilai positif, kemiringan garis beban menjadi lebih landai (R_S lebih besar). Akibatnya dua kurva ekstrem dari <em>datasheet</em> terpotong pada rentang arus I_D yang jauh lebih sempit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih V_G positif yang wajar (mis. 15–30% dari V_DD).</li><li>Hitung R_S = (V_G - V_GSQ) / I_DQ.</li><li>Pilih pasangan R_1, R_2 agar arus pembagi jauh lebih besar dari I_GSS suhu tinggi.</li><li>Periksa tegangan V_DSQ pada unit ekstrem minimum maupun maksimum.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tahap penguat JFET memakai V_DD = 12 V, pembagi menghasilkan V_G = +2,0 V, dan R_S = 3,5 kΩ. Bila satu sampel memiliki V_GS = -1,5 V dan sampel lain -0,8 V, hitung arus I_D keduanya. [Jawaban: I_D1 = (2,0 - (-1,5)) / 3,5 kΩ = 1,0 mA; I_D2 = (2,0 - (-0,8)) / 3,5 kΩ = 0,8 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas biasing umpan balik aktif berbasis op-amp.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi peningkatan stabilitas atas <em>self-bias</em> Subbab 6.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat V_G terlalu tinggi tanpa R_S cukup besar sehingga gerbang berisiko terbias maju saat catu mulai naik.</p>

  </details>

  <details>
  <summary><h3>C. Bias sumber arus konstan memakai JFET (gate dihubungkan ke source)</h3></summary>
  <p><strong>Catatan:</strong> Sumber arus presisi suhu rendah memakai op-amp dibahas pada buku penguat analog.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membentuk dioda arus konstan (<em>current-regulating diode</em>) dua terminal dari JFET diskrit.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Konfigurasi V_GS = 0 V untuk arus mendekati I_DSS</li>
<li>Tegangan kepatuhan minimum (<em>compliance voltage</em>) = |V_GS(off)|</li>
<li>Impedansi dinamis keluaran r_o = 1 / g_os</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menghubungkan langsung gate ke source memaksa V_GS = 0 V sehingga JFET bertindak sebagai pembatas arus konstan bernilai I_DSS selama tegangan V_DS melebihi |V_GS(off)|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan terminal gate langsung ke source.</li><li>Pastikan tegangan lintas komponen melebihi |V_GS(off)| maksimum.</li><li>Tambahkan resistor R_S seri di source bila ingin arus lebih kecil dari I_DSS.</li><li>Verifikasi disipasi daya P_D = V_DS * I_D &lt;= P_D(max) setelah <em>derating</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 2N5457 (I_DSS = 3,0 mA, V_GS(off) = -3,0 V) dipakai sebagai pembatas arus dua terminal dengan sumber 12 V dan beban LED 2,0 V. Hitung disipasi daya pada JFET. [Jawaban: V_DS = 12 - 2,0 = 10 V; P_D = 10 V × 3,0 mA = 30 mW, jauh di bawah batas 625 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Sumber arus presisi suhu rendah memakai op-amp dibahas pada buku penguat analog.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan perbandingan terhadap sumber arus depletion MOSFET LND150 di Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan konfigurasi ini sebagai sumber arus presisi tanpa menyadari sebaran I_DSS 1–5 mA antar-unit 2N5457.</p>

  </details>

  <details>
  <summary><h3>D. Analisis garis beban DC dan ruang ayun sinyal maksimum</h3></summary>
  <p><strong>Catatan:</strong> Ayun beban AC yang terkopling kapasitor (garis beban AC) dirinci pada Bab 15.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas clipping atas dan bawah pada tahap penguat JFET berdasarkan titik kerja Q.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan garis beban: V_DD = I_D * (R_D + R_S) + V_DS</li>
<li>Batas <em>cutoff</em> (I_D = 0, V_DS = V_DD)</li>
<li>Batas <em>triode</em>/ohmik pada V_DS = V_DS(sat)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Titik Q optimal menempatkan tegangan keluaran drain di tengah rentang antara tegangan catu V_DD dan tegangan batas <em>triode</em> V_S + V_DS(sat), sehingga ayun sinyal puncak positif dan negatif tidak cepat terpotong.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan arus maksimum garis beban: I_D(max,line) = V_DD / (R_D + R_S).</li><li>Tentukan V_DSQ = V_DD - I_DQ * (R_D + R_S).</li><li>Hitung margin ke <em>cutoff</em>: V_DD - V_DQ = I_DQ * R_D.</li><li>Hitung margin ke <em>triode</em>: V_DSQ - V_DS(sat) dan ambil nilai terkecil sebagai ayun bersih.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_DD = 12 V, R_D = 4,7 kΩ, R_S = 1,5 kΩ, dan I_DQ = 1,0 mA (dengan V_GS(off) = -3,0 V), hitung V_DQ, V_SQ, dan V_DSQ. Apakah JFET masih di saturasi? [Jawaban: V_DQ = 12 - 4,7 = 7,3 V; V_SQ = 1,5 V (V_GS = -1,5 V); V_DSQ = 5,8 V &gt;= V_DS(sat) = 1,5 V (ya, saturasi).]</p>

  <h4>Batas Cakupan</h4>
  <p>Ayun beban AC yang terkopling kapasitor (garis beban AC) dirinci pada Bab 15.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi syarat sebelum menghitung penguatan sinyal kecil di Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Menaruh titik V_DSQ terlalu dekat ke V_DD sehingga sinyal cepat terpotong pada puncak positif.</p>

  </details>

  <details>
  <summary><h3>E. Penyesuaian bias untuk JFET kanal-P pada catu positif atau negatif</h3></summary>
  <p><strong>Catatan:</strong> Konfigurasi sakelar analog J177 pada daerah ohmik dibahas di Bab 17.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membalik orientasi jaringan bias DC secara konsisten untuk JFET kanal-P seperti J177.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Posisi source di rel positif V_DD pada bias kanal-P</li>
<li>Arah jatuh tegangan V_RS sehingga V_G &gt; V_S (V_GS positif)</li>
<li>Pemeriksaan keamanan V_DG dan V_GS terhadap batas 30 V</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rangkaian catu positif tunggal dengan JFET kanal-P, source diarahkan ke rel positif melalui R_S sehingga tegangan source turun di bawah V_DD sementara gate ditahan di V_DD melalui R_G. Hasilnya V_GS positif dan menjaga kanal tetap terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan R_S antara rel positif V_DD dan source; R_D antara drain dan ground.</li><li>Hubungkan R_G dari gate ke V_DD agar V_GS = +|I_D|·R_S.</li><li>Pastikan V_SD &gt;= |V_GS - V_GS(off)| agar tetap di daerah saturasi.</li><li>Hitung daya disipasi tiap resistor dan perangkat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah JFET kanal-P dengan I_D = 1,0 mA dan V_GS = +1,0 V dipasang pada V_DD = 12 V. Hitung R_S yang diperlukan jika gate terhubung ke V_DD melalui R_G = 1 MΩ. [Jawaban: V_S = V_DD - 1,0 V = 11 V, sehingga R_S = 1,0 V / 1,0 mA = 1,0 kΩ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Konfigurasi sakelar analog J177 pada daerah ohmik dibahas di Bab 17.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup bagian JFET (Bab 2–6) sebelum beralih ke keluarga MOSFET (Bab 7).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyalin rangkaian <em>self-bias</em> kanal-N langsung ke kanal-P tanpa memindahkan terminal source ke rel positif.</p>

  </details>

</details>


<details>
<summary><h2>Bab 7: Struktur MOS dan Mekanisme Kanal Depletion vs Enhancement</h2></summary>

<p><strong>Catatan:</strong> Bab ini memperkenalkan struktur kapasitor MOS (Metal-Oxide-Semiconductor), lapisan isolasi oksida SiO2 yang menghasilkan impedansi masukan sangat tinggi, serta perbedaan fisik pembentuk kanal pada mode enhancement dan depletion.</p>


  <details>
  <summary><h3>A. Struktur kapasitor MOS dan lapisan isolasi silikon dioksida (SiO2)</h3></summary>
  <p><strong>Catatan:</strong> Pemrosesan oksida high-k metal gate pada CMOS nanometer berada di luar lingkup perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan prinsip kerja gerbang terisolasi dan bagaimana medan listrik menginduksi muatan tanpa sambungan PN gerbang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Susunan gerbang polisilikon/logam, dielektrik SiO2 tipis, dan bodi semikonduktor</li>
<li>Impedansi masukan DC orde &gt;10^12 Ω (I_GSS maks 10 nA pada BSS84/2N7000)</li>
<li>Kerentanan lapisan oksida tipis terhadap tegangan lebih statis (ESD)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MOSFET, elektroda gerbang terpisah secara elektrik dari bodi silikon oleh lapisan oksida SiO2 yang sangat tipis. Karena tidak ada sambungan PN pada gerbang, arus gerbang DC nyaris nol untuk kedua polaritas tegangan selama tidak melampaui batas V_GSS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat peringkat tegangan gerbang maksimum V_GSS (mis. ±15 V pada 2N7000, ±20 V pada 2N7002/BSS138/BSS84).</li><li>Hitung kapasitansi gerbang-oksida C_ox = epsilon_ox / t_ox.</li><li>Verifikasi bahwa tegangan drive termasuk <em>overshoot</em> tetap di dalam batas V_GSS.</li><li>Rencanakan proteksi ESD untuk penanganan gerbang terbuka.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Datasheet</em> 2N7000 membatasi V_GS maksimum ±15 V dengan arus bocor I_GSS maksimum 10 nA pada V_GS = 15 V. Hitung resistansi isolasi gerbang minimum. [Jawaban: R_G(DC) = 15 V / 10 nA = 1,5 GΩ (nilai aktual pada suhu ruang sering melampaui TΩ).]</p>

  <h4>Batas Cakupan</h4>
  <p>Pemrosesan oksida high-k metal gate pada CMOS nanometer berada di luar lingkup perangkat diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Membedakan isolasi gerbang MOSFET dari sambungan PN JFET (Bab 2).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap gerbang MOSFET bisa diberi tegangan tinggi tak terbatas karena arus DC-nya nol; oksida akan tembus secara permanen.</p>

  </details>

  <details>
  <summary><h3>B. Tiga mode muatan permukaan MOS: akumulasi, deplesi, dan inversi</h3></summary>
  <p><strong>Catatan:</strong> Tidak menurunkan persamaan Poisson–Boltzmann untuk profil potensial permukaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melacak perubahan kerapatan pembawa di bawah oksida seiring naiknya tegangan gerbang positif pada bodi tipe-P.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Akumulasi lubang saat V_GS negatif</li>
<li>Deplesi lubang saat V_GS positif kecil</li>
<li>Inversi kuat membentuk kanal elektron saat V_GS &gt;= V_th</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada enhancement MOSFET kanal-N berbadan tipe-P, bias positif kecil mendorong mundur lubang menciptakan daerah deplesi. Ketika V_GS mencapai tegangan ambang V_th, elektron minoritas tertarik cukup banyak ke permukaan untuk membalikkan tipe lapisan permukaan menjadi kanal-N.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi polaritas bodi (tipe-P untuk NMOS, tipe-N untuk PMOS).</li><li>Evaluasi V_GS &lt; 0 (akumulasi lubang pada bodi-P).</li><li>Evaluasi 0 &lt; V_GS &lt; V_th (daerah deplesi tanpa kanal penuh).</li><li>Evaluasi V_GS &gt;= V_th (kanal inversi terbentuk dan siap menghantar).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada BSS138 (bodi-P, V_th typ 1,3 V), dalam kondisi apa permukaan di bawah oksida berada pada mode deplesi? [Jawaban: Kira-kira pada rentang 0 V &lt; V_GS &lt; 1,3 V sebelum inversi kuat tercapai.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan persamaan Poisson–Boltzmann untuk profil potensial permukaan.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi fisik bagi konsep tegangan ambang V_th di Bab 8.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus elektron mengalir langsung melewati oksida dari gerbang ke drain.</p>

  </details>

  <details>
  <summary><h3>C. Perbedaan fisik MOSFET enhancement (normally-off) vs depletion (normally-on)</h3></summary>
  <p><strong>Catatan:</strong> Analisis detail transistor <em>depletion-mode</em> khusus beban aktif IC tidak dibahas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membandingkan doping kanal tertanam pada MOSFET depletion dengan kanal terinduksi pada MOSFET enhancement.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kanal N-tertanam sejak pabrik pada MOSFET depletion (LND150)</li>
<li>Kanal terinduksi medan listrik pada MOSFET enhancement (2N7000, BSS138)</li>
<li>Kemampuan mode ganda pada depletion: bias negatif mematikan, bias positif memperkaya</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MOSFET enhancement membutuhkan tegangan V_GS melewati V_th untuk menciptakan kanal. MOSFET depletion sudah memiliki lapisan kanal tipis terdoping saat fabrikasi sehingga langsung ON pada V_GS = 0 V, dapat dimatikan dengan V_GS negatif, dan justru lebih konduktif bila diberi V_GS positif.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa adanya kanal fisik pada V_GS = 0 V di diagram struktur.</li><li>Pada mode depletion, uji polaritas negatif (deplesi) dan positif (enhancement).</li><li>Pada mode enhancement, pastikan gate ditarik ke source saat harus OFF.</li><li>Cocokkan simbol skematik: garis kanal putus-putus (enhancement) vs utuh (depletion).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan status konduksi pada V_GS = 0 V dan V_GS = -3,5 V antara BSS138 (V_th = 0,8–1,5 V) dan LND150 (V_GS(off) = -1,0 s.d. -3,0 V). [Jawaban: Pada V_GS = 0 V, BSS138 OFF dan LND150 ON; pada V_GS = -3,5 V, keduanya OFF.]</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis detail transistor <em>depletion-mode</em> khusus beban aktif IC tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8–10 (enhancement) dan Bab 11 (depletion).</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka MOSFET depletion akan rusak seperti JFET jika diberi V_GS positif +1 V atau +2 V; lapisan oksida tetap mengisolasi gerbang.</p>

  </details>

  <details>
  <summary><h3>D. Arsitektur DMOS lateral dan vertikal pada MOSFET diskrit sinyal kecil</h3></summary>
  <p><strong>Catatan:</strong> Struktur power trench MOSFET bertegangan tinggi berada di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali mengapa sebagian besar MOSFET diskrit sinyal kecil (2N7000, BSS138, BSS84) menggunakan teknologi DMOS.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Struktur sel DMOS berdensitas tinggi untuk memperkecil R_DS(on)</li>
<li>Koneksi internal bodi (body/bulk) ke source</li>
<li>Konsekuensi alami munculnya dioda tubuh antara drain dan source</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Teknologi DMOS (Double-Diffused MOS) menghasilkan kanal pendek dan kepadatan sel tinggi dalam kemasan kecil SOT-23 atau TO-92. Hampir semua MOSFET diskrit tiga pin menghubungkan bodi langsung ke source secara internal untuk mencegah efek body dan menyatukan pinout.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Amati keterangan teknologi (DMOS) di halaman depan <em>datasheet</em>.</li><li>Verifikasi bahwa terminal body terhubung ke source pada simbol 3-pin.</li><li>Catat arah dioda tubuh (anoda ke source untuk N-ch, katoda ke source untuk P-ch).</li><li>Rencanakan pencegahan arus balik jika aplikasi melibatkan tegangan dua arah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Datasheet</em> BSS138 menyebut batas tegangan maju dioda tubuh V_SD = 0,8 V (typ) pada I_S = 0,44 A. Bila BSS138 terpasang terbalik dengan source lebih positif 2 V dari drain dan V_GS = 0 V, apakah sakelar tetap memblokir arus? [Jawaban: Tidak, dioda tubuh parasit terbias maju dan langsung mengalirkan arus.]</p>

  <h4>Batas Cakupan</h4>
  <p>Struktur power trench MOSFET bertegangan tinggi berada di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan detail dioda tubuh dan kapasitansi parasit pada Bab 13.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu MOSFET diskrit 3-pin untuk memblokir sinyal AC bipolar tanpa konfigurasi <em>back-to-back</em>.</p>

  </details>

  <details>
  <summary><h3>E. Keunggulan dan kelemahan gerbang terisolasi terhadap beban logika</h3></summary>
  <p><strong>Catatan:</strong> Desain gate driver arus tinggi (ampere) untuk <em>power MOSFET</em> berada di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menilai trade-off arus drive DC nol terhadap beban kapasitif C_iss saat beralih cepat dari mikrokontroler.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Tidak ada kebutuhan arus bias DC kontinu seperti I_B pada BJT</li>
<li>Arus puncak transien i_G = C_iss * dV/dt saat switching</li>
<li>Perlunya resistor <em>pull-down</em> agar gerbang tidak mengambang saat reset MCU</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Walau konsumsi daya DC gerbang MOSFET nyaris nol, kapasitansi masukan C_iss tetap harus diisi dan dikosongkan setiap pergantian logika. Selain itu, saat pin MCU berimpedansi tinggi (reset), resistor <em>pull-down</em> mencegah MOSFET menyala tak sengaja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tambahkan resistor <em>pull-down</em> R_pd (mis. 10 kΩ–100 kΩ) dari G ke S pada N-ch.</li><li>Tambahkan resistor seri gerbang R_G (mis. 47 Ω–1 kΩ) untuk meredam osilasi dan membatasi puncak arus MCU.</li><li>Hitung konstanta waktu pengisian gerbang tau = R_G * C_iss.</li><li>Verifikasi tegangan gerbang tetap tenang pada 0 V saat sistem baru dinyalakan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pin GPIO 3,3 V mengisi gerbang BSS138 (C_iss = 27 pF) melalui resistor seri 100 Ω. Hitung konstanta waktu RC pendekatan awal dan waktu naik 10–90% (~2,2·tau). [Jawaban: tau = 100 × 27 pF = 2,7 ns; waktu naik ≈ 2,2 × 2,7 ≈ 5,9 ns.]</p>

  <h4>Batas Cakupan</h4>
  <p>Desain gate driver arus tinggi (ampere) untuk <em>power MOSFET</em> berada di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengarahkan perancangan sakelar logika praktis pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gerbang MOSFET tanpa resistor <em>pull-down</em> sehingga sakelar menyala acak saat kabel dilepas atau MCU reset.</p>

  </details>

</details>


<details>
<summary><h2>Bab 8: Tegangan Ambang (V_th), Overdrive, dan Efek Suhu pada MOSFET</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengupas secara mendalam makna sebenarnya dari tegangan ambang V_th pada <em>datasheet</em>, mengapa V_th bukan tegangan nyala penuh sakelar, serta pengaruh suhu dan sebaran produksi.</p>


  <details>
  <summary><h3>A. Definisi V_GS(th) pada datasheet dan arus uji kecil (250 µA / 1 mA)</h3></summary>
  <p><strong>Catatan:</strong> Metode ekstraksi V_th linier untuk karakterisasi riset wafer CMOS tidak dibahas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membaca kondisi uji V_GS(th) secara cermat dan menghindari salah paham bahwa MOSFET langsung ON penuh tepat pada V_th.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Syarat uji V_DS = V_GS dengan arus uji I_D = 250 µA atau 1 mA</li>
<li>Rentang sebaran V_GS(th): 2N7000 (0,8–3,0 V), BSS138 (0,8–1,5 V)</li>
<li>Beda konseptual antara ambang mulai menghantar dan ambang saturasi sakelar</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>V_GS(th) pada <em>datasheet</em> hanya menandai titik awal terbentuknya kanal tipis yang baru mampu mengalirkan arus uji sangat kecil (250 µA hingga 1 mA). Pada titik ini resistansi kanal masih sangat tinggi (ratusan hingga ribuan ohm), bukan R_DS(on) rendah yang diiklankan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Cari baris V_GS(th) di tabel <em>Electrical Characteristics</em>.</li><li>Catat kondisi uji I_D (mis. 1 mA pada 2N7000/BSS138 atau 250 µA pada 2N7002).</li><li>Catat nilai min, typ, dan max (perhatikan rentang lebar pada 2N7000).</li><li>Jangan pernah memakai V_GS(th) sebagai tegangan drive sakelar final.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Datasheet</em> 2N7000 mencantumkan V_GS(th) = 0,8–3,0 V pada V_DS = V_GS, I_D = 1 mA. Jika gerbang hanya diberi tegangan 2,5 V, apakah semua unit 2N7000 dijamin mampu mengalirkan 1 mA? [Jawaban: Tidak, unit dengan V_GS(th) mendekati 3,0 V belum mencapai arus 1 mA pada V_GS = 2,5 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Metode ekstraksi V_th linier untuk karakterisasi riset wafer CMOS tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menjelaskan mengapa <em>datasheet</em> menguji R_DS(on) di V_GS = 4,5 V atau 10 V pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih 2N7000 untuk drive logika 3,0 V hanya karena melihat V_GS(th) tipikal 2,1 V.</p>

  </details>

  <details>
  <summary><h3>B. Tegangan overdrive V_ov = V_GS - V_th dan kendali daya konduksi</h3></summary>
  <p><strong>Catatan:</strong> Karakterisasi sub-1,8 V untuk IC seluler ultra-low-power berada di luar cakupan perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung margin <em>overdrive</em> yang diperlukan agar MOSFET berpindah dari konduksi lemah ke sakelar beresistansi rendah.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Definisi <em>overdrive</em> V_ov = V_GS - V_th</li>
<li>Hubungan kebalikan antara V_ov dan resistansi kanal R_DS(on)</li>
<li>Perbandingan MOSFET standar vs <em>logic-level</em> (BSS138)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Makin besar tegangan <em>overdrive</em> di atas V_th, makin tebal lapisan inversi elektron di kanal sehingga resistansi drain-source turun tajam. Perangkat <em>logic-level</em> dirancang memiliki V_th lebih rendah sehingga V_ov sudah memadai pada tegangan logika 3,3 V–4,5 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung V_ov(min) = V_GS(drive) - V_th(max) untuk kasus terburuk.</li><li>Evaluasi apakah V_ov(min) &gt;= 2–3 V untuk aplikasi sakelar.</li><li>Cocokkan V_GS(drive) terhadap kolom kondisi uji R_DS(on) <em>datasheet</em>.</li><li>Bila V_GS(drive) tidak teruji di <em>datasheet</em>, cari alternatif <em>logic-level</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sinyal mikrokontroler 3,3 V mengendalikan BSS138 (V_th maks 1,5 V) dibanding 2N7000 (V_th maks 3,0 V). Hitung <em>overdrive</em> minimum V_ov(min) keduanya. [Jawaban: BSS138 memiliki V_ov(min) = 3,3 - 1,5 = 1,8 V; 2N7000 hanya memiliki V_ov(min) = 3,3 - 3,0 = 0,3 V (sangat marginal).]</p>

  <h4>Batas Cakupan</h4>
  <p>Karakterisasi sub-1,8 V untuk IC seluler ultra-low-power berada di luar cakupan perangkat diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi kunci keputusan pemilihan perangkat logika 3,3 V dan 5 V pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menilai kesiapan switching dari selisih V_GS(drive) - V_th(typ) alih-alih menggunakan V_th(max).</p>

  </details>

  <details>
  <summary><h3>C. Koefisien suhu negatif V_GS(th) dan dampaknya terhadap margin OFF</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas drift V_th jangka panjang akibat Bias Temperature Instability (BTI) pada node nanometer.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung pergeseran turun tegangan ambang saat suhu sambungan meningkat hingga 125 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>ΔV_GS(th)/ΔT_J sekitar -2 mV/°C pada BSS138 (N-ch)</li>
<li>ΔV_GS(th)/ΔT_J sekitar +3 mV/°C pada BSS84 (P-ch, magnitudo mengecil)</li>
<li>Risiko nyala tak sengaja akibat <em>noise</em> pada suhu tinggi</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat suhu naik, pembawa intrinsik bertambah dan potensial Fermi bergeser sehingga nilai mutlak |V_th| mengecil (koefisien negatif terhadap magnitudo). Hal ini memudahkan penyalaan saat panas, namun mengurangi margin imunitas derau saat kondisi OFF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil koefisien suhu ΔV_GS(th)/ΔT_J dari <em>datasheet</em>.</li><li>Hitung perubahan ΔV_th = koef * (T_J - 25 °C).</li><li>Tentukan V_th(min,hot) = V_th(min,25°C) + ΔV_th.</li><li>Pastikan tegangan logika LOW + <em>noise</em> tetap jauh di bawah V_th(min,hot).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>BSS138 memiliki V_GS(th,min) = 0,8 V pada 25 °C dan koefisien -2 mV/°C. Berapa perkiraan batas bawah V_GS(th) ketika suhu sambungan T_J mencapai 125 °C? [Jawaban: ΔV = -2 mV/°C × 100 °C = -0,2 V; sehingga V_GS(th,min) turun menjadi sekitar 0,6 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas drift V_th jangka panjang akibat Bias Temperature Instability (BTI) pada node nanometer.</p>

  <h4>Keterkaitan</h4>
  <p>Dihubungkan kembali ke perhitungan kenaikan R_DS(on) panas pada Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira koefisien +3 mV/°C pada BSS84 berarti ambang P-channel makin sulit ditembus saat panas; nilainya bergerak dari -0,8 V ke -0,5 V.</p>

  </details>

  <details>
  <summary><h3>D. Arus kebocoran subthreshold saat V_GS &lt; V_th</h3></summary>
  <p><strong>Catatan:</strong> Formulasi fisika kuantum kemiringan <em>subthreshold</em> tidak dibahas mendalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan mengapa arus drain tidak langsung berhenti menjadi nol tepat di bawah V_th.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mekanisme difusi elektron di kanal lemah (<em>weak inversion</em>)</li>
<li>Laju penurunan eksponensial (<em>subthreshold</em> swing ~70–100 mV/dekade)</li>
<li>Relevansi terhadap aplikasi baterai berdaya ultra-rendah</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahkan ketika V_GS berada sedikit di bawah V_th, sebagian kecil elektron tetap berdifusi dari source ke drain membentuk arus <em>subthreshold</em> yang turun secara eksponensial terhadap penurunan V_GS. Pada sistem baterai, V_GS harus ditarik penuh ke 0 V agar tidak boros.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa spesifikasi I_DSS (V_GS = 0 V) pada suhu ruang dan 125 °C.</li><li>Hitung daya statis bocor P_leak = V_DD * I_DSS.</li><li>Pastikan driver menarik gerbang benar-benar dekat 0 V (bukan mengambang di 0,4 V).</li><li>Evaluasi dampak arus bocor terhadap masa pakai baterai dalam mode tidur.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Datasheet</em> BSS84 mencantumkan I_DSS maks -15 µA pada V_DS = -50 V (25 °C) dan -60 µA pada 125 °C. Jika sebuah sakelar BSS84 terhubung ke baterai 12 V dalam mode siaga 125 °C, berapa daya bocor terburuk? [Jawaban: P_leak = 12 V × 60 µA = 0,72 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Formulasi fisika kuantum kemiringan <em>subthreshold</em> tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi evaluasi kebocoran sakelar pada Bab 14 dan 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan gerbang MOSFET pada 0,5 V (mis. dioda jatuh) saat mode tidur karena mengira di bawah V_th = 0,8 V pasti nol arus.</p>

  </details>

  <details>
  <summary><h3>E. Strategi desain menghadapi variasi V_th antar-lot dan antar-pabrikan</h3></summary>
  <p><strong>Catatan:</strong> Analisis Monte Carlo statistik skala pabrik dibahas pada disiplin keandalan sistem.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjamin konsistensi perilaku rangkaian meskipun terjadi substitusi komponen <em>second-source</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Menguji batas bawah dan batas atas V_th dari dua <em>datasheet</em> pabrikan</li>
<li>Aturan margin driver: V_GS(ON) minimal 2× V_th(max)</li>
<li>Pemakaian komparator atau driver diskrit bila sinyal analog terlalu dekat V_th</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Substitusi MOSFET antar-pabrikan (mis. 2N7002 dari beberapa vendor) bisa membawa perbedaan V_th hingga ratusan milivolt. Desain tangguh tidak pernah bergantung pada nilai tipikal satu lot.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan V_th(min), V_th(max), dan arus uji dari semua kandidat vendor.</li><li>Pastikan rangkaian bekerja benar untuk kondisi terburuk kombinasi (min dan max).</li><li>Tambahkan margin penggerak gerbang atau gunakan buffer level translator.</li><li>Dokumentasikan batas V_th di <em>Bill of Materials</em> (BOM) bila kritis.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Anda membandingkan 2N7000 (V_th 0,8–3,0 V @ 1 mA) dan 2N7002 (V_th 1,0–2,5 V @ 250 µA) untuk rangkaian 5 V. Mana yang menawarkan margin <em>overdrive</em> lebih sempit pada kasus terburuk? [Jawaban: 2N7000 memiliki V_th(max) 3,0 V (margin 2,0 V), sedangkan 2N7002 memiliki V_th(max) 2,5 V (margin 2,5 V), namun perlu diingat arus ujinya berbeda.]</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis Monte Carlo statistik skala pabrik dibahas pada disiplin keandalan sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi standar desain pada studi kasus pemilihan perangkat Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menguji prototipe dengan satu komponen tunggal dan menyimpulkan semua produksi akan berperilaku identik.</p>

  </details>

</details>


<details>
<summary><h2>Bab 9: Model Arus MOSFET Kanal-N (Cutoff, Triode, Saturasi, dan Efek Body)</h2></summary>

<p><strong>Catatan:</strong> Bab ini menurunkan dan menerapkan persamaan arus MOSFET level-1 (Shichman-Hodges) di ketiga daerah operasi, membandingkannya dengan persamaan Shockley JFET, serta menjelaskan modulasi panjang kanal dan efek body.</p>


  <details>
  <summary><h3>A. Persamaan kuadratik daerah triode (linier) dan syarat V_DS &lt; V_ov</h3></summary>
  <p><strong>Catatan:</strong> Model transistor kanal-pendek (<em>velocity saturation</em>) tidak dibahas pada buku sinyal kecil ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus drain I_D dan resistansi kanal pada daerah <em>triode</em> MOSFET ketika digunakan sebagai sakelar ON.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Parameter konduktansi proses k_n = µ_n * C_ox * (W/L)</li>
<li>Rumus I_D = k_n * [(V_GS - V_th) * V_DS - 0,5 * V_DS^2]</li>
<li>Aproksimasi resistor murni R_DS(on) ≈ 1 / [k_n * (V_GS - V_th)] untuk V_DS kecil</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama V_GS &gt; V_th dan V_DS &lt; V_GS - V_th, kanal inversi terbentang penuh dari source hingga drain. Pada tegangan V_DS kecil, suku kuadrat 0,5·V_DS^2 dapat diabaikan sehingga MOSFET berperilaku sebagai resistor linier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi bahwa V_GS &gt; V_th dan hitung V_ov = V_GS - V_th.</li><li>Pastikan V_DS &lt; V_ov untuk mengonfirmasi daerah <em>triode</em>.</li><li>Evaluasi I_D = k_n * (V_ov * V_DS - 0,5 * V_DS^2).</li><li>Untuk V_DS &lt;&lt; V_ov, sederhanakan menjadi R_DS(on) = 1 / (k_n * V_ov).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah MOSFET kanal-N memiliki k_n = 0,20 A/V^2 dan V_th = 1,5 V. Hitung arus drain I_D pada V_GS = 4,5 V dan V_DS = 0,2 V, lalu bandingkan dengan pendekatan resistor linier. [Jawaban: V_ov = 3,0 V; eksak I_D = 0,20 × (3,0×0,2 - 0,02) = 0,116 A (116 mA); pendekatan R_DS(on) = 1 / 0,6 = 1,67 Ω memberi I_D = 0,2 / 1,67 = 0,120 A.]</p>

  <h4>Batas Cakupan</h4>
  <p>Model transistor kanal-pendek (<em>velocity saturation</em>) tidak dibahas pada buku sinyal kecil ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori kanal ke parameter praktis R_DS(on) di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus saturasi I_D = 0,5·k_n·V_ov^2 saat MOSFET dipakai sebagai sakelar dengan V_DS sangat kecil.</p>

  </details>

  <details>
  <summary><h3>B. Persamaan saturasi MOSFET dan perbandingan dengan JFET</h3></summary>
  <p><strong>Catatan:</strong> Batasan pemanasan diri dan <em>velocity saturation</em> memodifikasi kurva arus nyata pada arus tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus saturasi MOSFET dan menyoroti perbedaan bentuk persamaan kuadratiknya terhadap Shockley JFET.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Syarat saturasi MOSFET: V_DS &gt;= V_GS - V_th</li>
<li>Rumus I_D = 0,5 * k_n * (V_GS - V_th)^2</li>
<li>Tidak ada batas arus I_DSS pada MOSFET enhancement</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada daerah saturasi (<em>pinch-off</em> di ujung drain), arus MOSFET meningkat secara kuadratik terhadap tegangan <em>overdrive</em> (V_GS - V_th). Berbeda dengan JFET yang dibatasi I_DSS, MOSFET enhancement terus menaikkan arus selama V_GS berada di dalam batas V_GSS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Konfirmasi V_GS &gt; V_th dan V_DS &gt;= V_GS - V_th.</li><li>Hitung V_ov = V_GS - V_th.</li><li>Evaluasi I_D = 0,5 * k_n * V_ov^2.</li><li>Cek batas daya P_D = I_D * V_DS dan arus maksimum kemasan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan parameter MOSFET yang sama (k_n = 0,20 A/V^2, V_th = 1,5 V), hitung arus drain saturasi pada V_GS = 3,5 V dan V_DS = 5,0 V. [Jawaban: V_ov = 2,0 V; karena V_DS = 5,0 V &gt;= 2,0 V maka saturasi; I_D = 0,5 × 0,20 × 2,0^2 = 0,40 A (400 mA).]</p>

  <h4>Batas Cakupan</h4>
  <p>Batasan pemanasan diri dan <em>velocity saturation</em> memodifikasi kurva arus nyata pada arus tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi rumus Shockley Bab 4 dan mendasari penguat MOSFET Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kata 'saturasi' pada MOSFET sama dengan 'sakelar tertutup penuh' (itu justru daerah <em>triode</em>).</p>

  </details>

  <details>
  <summary><h3>C. Modulasi panjang kanal (lambda) dan resistansi keluaran r_o</h3></summary>
  <p><strong>Catatan:</strong> Tidak menurunkan rumus analitik panjang daerah deplesi drain sebagai fungsi doping.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memasukkan efek kemiringan kurva saturasi MOSFET menggunakan parameter lambda dan tegangan Early V_A.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan terkoreksi: I_D = 0,5 * k_n * V_ov^2 * (1 + lambda * V_DS)</li>
<li>Hubungan r_o = 1 / (lambda * I_D) = V_A / I_D</li>
<li>Peran lambda terhadap penguatan tegangan maksimum penguat CS</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kenaikan tegangan V_DS memperlebar daerah deplesi di ujung drain sehingga panjang kanal efektif L mengecil. Akibatnya arus I_D meningkat perlahan seiring V_DS dengan kemiringan sebanding parameter modulasi panjang kanal lambda.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan lambda = 1 / V_A dari kurva keluaran atau model SPICE.</li><li>Hitung arus saturasi ideal I_D0 lalu kalikan dengan (1 + lambda * V_DS).</li><li>Hitung resistansi keluaran r_o ≈ 1 / (lambda * I_D0).</li><li>Bandingkan r_o dengan resistor beban R_D dalam analisis penguatan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah MOSFET memiliki I_D0 = 50 mA dan parameter lambda = 0,02 V^-1 (V_A = 50 V). Hitung resistansi keluaran r_o dan selisih arus saat V_DS naik dari 5 V ke 10 V. [Jawaban: r_o = 1 / (0,02 × 0,05) = 1,0 kΩ; ΔI_D = 50 mA × 0,02 × 5 V = 5,0 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan rumus analitik panjang daerah deplesi drain sebagai fungsi doping.</p>

  <h4>Keterkaitan</h4>
  <p>Analog langsung dari efek Early pada BJT (Buku 42) dan g_os JFET (Bab 5).</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lambda pada penguat MOSFET beban sumber arus sehingga penguatan dihitung tak terhingga.</p>

  </details>

  <details>
  <summary><h3>D. Bentuk transkonduktansi g_m MOSFET dan efisiensi g_m / I_D</h3></summary>
  <p><strong>Catatan:</strong> Optimasi metodologi desain IC analog g_m/I_D penuh berada di luar lingkup buku diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung transkonduktansi MOSFET dalam tiga bentuk rumus setara sesuai data yang tersedia.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>g_m = k_n * (V_GS - V_th)</li>
<li>g_m = sqrt(2 * k_n * I_D)</li>
<li>g_m = 2 * I_D / (V_GS - V_th) dan perbandingannya dengan BJT</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan BJT yang memiliki g_m = I_C / V_T (sekitar 40×I_C pada 25 °C), transkonduktansi MOSFET bergantung pada V_ov sehingga jauh lebih kecil pada arus bias yang sama, tetapi memberikan linearitas rentang masukan lebih lebar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih rumus g_m yang sesuai dengan variabel diketahui (V_ov dan k_n, atau I_D).</li><li>Evaluasi nilai g_m dalam satuan S (siemens) atau mS.</li><li>Bandingkan g_m / I_D = 2 / V_ov terhadap efisiensi BJT (≈ 38,7 V^-1).</li><li>Verifikasi terhadap nilai g_FS pada <em>datasheet</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_DS = 10 V dan I_D = 200 mA, <em>datasheet</em> 2N7000 menyebut g_fs minimum 100 mS (0,1 S). Bandingkan terhadap transkonduktansi BJT pada arus 200 mA yang sama (V_T = 25,85 mV). [Jawaban: BJT memiliki g_m = 200 mA / 25,85 mV ≈ 7.737 mS (≈ 77× lebih besar dari batas min 2N7000).]</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi metodologi desain IC analog g_m/I_D penuh berada di luar lingkup buku diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Dipakai pada pemodelan sinyal kecil Bab 15 dan 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap MOSFET dan BJT memberikan penguatan tegangan sama besar pada arus bias dan R_D yang sama.</p>

  </details>

  <details>
  <summary><h3>E. Efek body (body effect) dan kapan ia muncul pada rangkaian diskrit</h3></summary>
  <p><strong>Catatan:</strong> Tidak menurunkan parameter gamma dari konsentrasi doping bodi dan tebal oksida.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami bagaimana perbedaan tegangan source-body V_SB menggeser V_th pada perangkat 4-pin dan mengapa umumnya absen pada paket 3-pin.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus V_th = V_th0 + gamma * (sqrt(2·phi_F + V_SB) - sqrt(2·phi_F))</li>
<li>Ketiadaan V_SB pada MOSFET diskrit 3-pin (source tersambung ke body)</li>
<li>Kemunculan efek body pada sakelar rangkaian IC / array 4-pin</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MOSFET diskrit 3-pin, terminal body disambung langsung ke source di dalam paket sehingga V_SB selalu 0 V dan V_th tidak bergeser. Namun pada transistor 4-pin atau IC CMOS dengan substrate bersama, tegangan source positif menaikkan V_th.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa apakah perangkat memiliki terminal body terpisah (4-pin atau array).</li><li>Jika 3-pin diskrit, pastikan V_SB = 0 V sehingga efek body = 0.</li><li>Jika 4-pin (atau N-well bersama), hitung V_SB = V_S - V_B.</li><li>Evaluasi kenaikan V_th yang dapat menurunkan arus pada rangkaian <em>cascode</em> atau pass-gate.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah MOSFET IC 4-pin memiliki V_th0 = 0,8 V, gamma = 0,4 V^0,5, dan 2·phi_F = 0,6 V. Hitung V_th baru jika V_SB = 1,9 V. [Jawaban: V_th = 0,8 + 0,4 × (sqrt(2,5) - sqrt(0,6)) = 0,8 + 0,4 × (1,581 - 0,775) ≈ 1,12 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak menurunkan parameter gamma dari konsentrasi doping bodi dan tebal oksida.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi pemahaman model MOSFET penuh sebelum beralih ke perangkat kanal-P di Bab 10.</p>

  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus efek body pada perhitungan pengikut sumber (<em>common-drain</em>) memakai 2N7000 diskrit 3-pin.</p>

  </details>

</details>


<details>
<summary><h2>Bab 10: MOSFET Enhancement Kanal-P dan Pasangan Komplementer</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan operasi MOSFET enhancement kanal-P (PMOS) menggunakan perangkat acuan BSS84, menyoroti polaritas negatif, sakelar sisi tinggi (<em>high-side switch</em>), dan pasangan komplementer dengan BSS138.</p>


  <details>
  <summary><h3>A. Polaritas negatif V_GS, V_DS, dan V_th pada PMOS BSS84</h3></summary>
  <p><strong>Catatan:</strong> Tidak membahas PMOS daya tinggi puluhan ampere (ranah Elektronika Daya).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah kekeliruan tanda dengan merumuskan seluruh syarat operasi PMOS dalam nilai mutlak |V_GS| dan |V_DS|.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arah arus drain keluar dari drain (masuk dari source)</li>
<li>Syarat ON: V_GS &lt; V_th (atau |V_GS| &gt; |V_th|)</li>
<li>Batas BSS84: V_DSS = -50 V, I_D = -0,13 A cont, V_GS(th) = -0,8 s.d. -2,0 V</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MOSFET enhancement kanal-P, terminal source lazimnya berada di tegangan lebih tinggi (rel positif V_DD). Kanal lubang terbentuk saat gate ditarik lebih negatif dari source melebihi batas |V_th|.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan tegangan source V_S (biasanya = V_DD).</li><li>Hitung V_GS = V_G - V_S.</li><li>Bandingkan V_GS terhadap V_th (-0,8 V hingga -2,0 V pada BSS84).</li><li>Pastikan |V_GS| &lt;= |V_GSS| (20 V maks pada BSS84).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BSS84 memiliki source terhubung ke +5,0 V. Berapa tegangan gate V_G yang diperlukan agar MOSFET OFF penuh dan berapa V_G agar ON penuh dengan drive standar <em>datasheet</em>? [Jawaban: OFF penuh saat V_G = +5,0 V (V_GS = 0 V); ON penuh sesuai <em>datasheet</em> saat V_G = 0 V (V_GS = -5,0 V).]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak membahas PMOS daya tinggi puluhan ampere (ranah Elektronika Daya).</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pasangan simetris dari NMOS Bab 8 dan Bab 9.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memberi V_G = +5 V akan menyalakan PMOS; untuk PMOS dengan source di +5 V, memberi V_G = +5 V justru mematikannya.</p>

  </details>

  <details>
  <summary><h3>B. Konfigurasi sakelar sisi tinggi (high-side switch) dengan PMOS</h3></summary>
  <p><strong>Catatan:</strong> <em>High-side switch</em> arus besar dengan MOSFET N-ch + charge pump berada di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang sakelar pemutus rel daya positif arus rendah tanpa membutuhkan charge pump atau driver <em>bootstrap</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kelebihan high-side PMOS untuk menjaga ground beban tetap utuh</li>
<li>Penarikan gate ke V_DD memakai resistor <em>pull-up</em> R_pu</li>
<li>Pembatasan drive bila V_DD berbeda jauh dari tegangan logika MCU</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memakai PMOS sebagai sakelar sisi tinggi memungkinkan beban tetap terhubung ke ground sistem. Saat V_DD sama dengan tegangan logika MCU (mis. 5 V atau 3,3 V), gerbang dapat ditarik langsung oleh pin GPIO tanpa rangkaian pengangkat tegangan tambahan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Sambungkan source ke V_DD dan drain ke sisi positif beban.</li><li>Pasang resistor <em>pull-up</em> (10 kΩ–100 kΩ) dari gate ke source (V_DD).</li><li>Tarik gate ke ground untuk menyalakan beban; lepaskan/HIGH untuk mematikan.</li><li>Periksa rugi daya P = I_L^2 * R_DS(on,max) pada suhu kerja.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>BSS84 (R_DS(on) maks 10,0 Ω @ V_GS = -5 V) menyalakan modul sensor 5 V yang menarik arus 80 mA. Hitung jatuh tegangan V_DS dan daya panas pada BSS84. [Jawaban: V_DS = 0,08 × 10 = 0,8 V (tegangan sensor tersisa 4,2 V); P = 0,08^2 × 10 = 64 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p><em>High-side switch</em> arus besar dengan MOSFET N-ch + charge pump berada di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Akan dilengkapi dengan antarmuka <em>level shifter</em> NMOS+PMOS di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan beban di antara V_DD dan source PMOS sehingga V_GS ikut berubah seiring nyala-matinya beban.</p>

  </details>

  <details>
  <summary><h3>C. Antarmuka PMOS tegangan tinggi memakai prapenggerak NMOS (BSS138)</h3></summary>
  <p><strong>Catatan:</strong> Optimasi kecepatan pengosongan gerbang frekuensi ratusan kHz tidak dibahas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyelesaikan masalah mematikan PMOS di rel 12 V atau 24 V dari mikrokontroler 3,3 V yang tidak toleran tegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mengapa GPIO 3,3 V tidak dapat mematikan BSS84 pada V_DD = 12 V secara langsung</li>
<li>Penggunaan NMOS BSS138 sebagai penarik gate (level-shift driver)</li>
<li>Pembatas tegangan gate-source menggunakan pembagi resistor bila V_DD &gt; |V_GSS|</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika source PMOS berada di 12 V, memberikan sinyal HIGH 3,3 V dari MCU menghasilkan V_GS = -8,7 V sehingga PMOS tetap ON penuh (dan berisiko merusak pin MCU). Prapenggerak NMOS BSS138 mengisolasi MCU dari rel 12 V sekaligus menarik gate PMOS ke 0 V atau melepaskannya ke 12 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang resistor <em>pull-up</em> R_1 dari source (V_DD) ke gate PMOS.</li><li>Hubungkan drain BSS138 ke gate PMOS (melalui resistor R_2 bila V_DD &gt; 15 V).</li><li>Kendalikan gate BSS138 langsung dari GPIO 3,3 V MCU.</li><li>Pastikan |V_GS| PMOS saat BSS138 ON tetap di bawah batas ±20 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk BSS84 di rel 12 V (V_GSS maks ±20 V) yang ditarik oleh BSS138, bila digunakan pembagi resistor R_1 = 10 kΩ (G–S) dan R_2 = 10 kΩ (G–drain BSS138), berapa V_GS saat BSS138 ON? [Jawaban: V_GS = -12 V × 10 / (10 + 10) = -6,0 V (aman dan cukup untuk ON penuh).]</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi kecepatan pengosongan gerbang frekuensi ratusan kHz tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung dipakai kembali pada pola rangkaian praktis di Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin GPIO 3,3 V langsung ke gate PMOS berel 12 V tanpa driver NMOS.</p>

  </details>

  <details>
  <summary><h3>D. Perlindungan polaritas balik (reverse polarity protection) memakai PMOS</h3></summary>
  <p><strong>Catatan:</strong> Pengendali ideal-diode IC khusus arus puluhan ampere dibahas di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengganti dioda seri penahan polaritas balik dengan PMOS rugi rendah untuk perangkat bertenaga baterai.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Orientasi khusus: drain ke input baterai, source ke beban</li>
<li>Pemanfaatan awal dioda tubuh untuk mengangkat tegangan source</li>
<li>Syarat agar |V_GS| aktif pada polaritas benar dan V_GS = 0 V saat terbalik</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan membalik posisi drain dan source PMOS, saat baterai terpasang benar arus mula-mula melewati dioda tubuh sehingga source naik mendekati V_BAT. Karena gate terhubung ke ground, V_GS menjadi -V_BAT sehingga kanal terbuka dan memintas dioda tubuh dengan jatuh tegangan kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Arahkan drain ke kutub positif masukan baterai; source ke sisi beban.</li><li>Tarik gate ke ground (tambahkan Zener clamp bila V_BAT &gt; V_GSS).</li><li>Verifikasi saat baterai terbalik: gate = 0, source = 0, dioda tubuh bias balik.</li><li>Bandingkan jatuh tegangan I*R_DS(on) terhadap jatuh tegangan dioda ~0,7 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Rangkaian sensor 5 V arus 50 mA menggunakan BSS84 (R_DS(on) tipikal 1,2 Ω @ -5 V) sebagai proteksi balik. Bandingkan rugi daya tipikalnya terhadap dioda silikon 0,7 V. [Jawaban: BSS84 rugi 0,05^2 × 1,2 = 3,0 mW (jatuh 60 mV), dibanding dioda 0,05 × 0,7 = 35 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Pengendali ideal-diode IC khusus arus puluhan ampere dibahas di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan pemahaman dioda tubuh (Bab 7/13) dengan sifat bi-direksional kanal MOSFET.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang PMOS secara normal (source di input) untuk proteksi balik sehingga dioda tubuh tetap menghantar saat baterai terbalik.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan pasangan komplementer BSS138 dan BSS84 dalam rangkaian CMOS diskrit</h3></summary>
  <p><strong>Catatan:</strong> Desain tata letak standar sel CMOS digital skala VLSI berada di luar cakupan buku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun gerbang inverter CMOS diskrit dan mengevaluasi ketidaksimetrisan kapasitansi dan resistansi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Perbandingan R_DS(on) maks: BSS138 (6,0 Ω @ 4,5 V) vs BSS84 (10,0 Ω @ -5 V)</li>
<li>Perbandingan C_iss: BSS138 (27 pF) vs BSS84 (73 pF)</li>
<li>Arus tembak (<em>shoot-through</em>) selama transisi tegangan masukan di tengah</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kombinasi BSS138 (NMOS) dan BSS84 (PMOS) membentuk inverter CMOS berdaya statis nyaris nol. Namun, karena PMOS memiliki resistansi dan kapasitansi gerbang lebih besar, waktu naik dan waktu turun keluaran tidak simetris serta muncul arus hubung-singkat sesaat selama transisi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan kedua gate bersama sebagai masukan dan kedua drain bersama sebagai keluaran.</li><li>Hubungkan source PMOS ke V_DD dan source NMOS ke ground.</li><li>Periksa waktu transisi akibat perbedaan C_iss dan R_DS(on).</li><li>Hindari sinyal masukan lambat di sekitar V_DD/2 untuk menekan arus <em>shoot-through</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_DD = 5 V, ketika masukan berada tepat di 2,5 V, baik BSS138 (V_th 1,3 V typ) maupun BSS84 (V_th -1,7 V typ) menyala bersamaan. Hitung daya statis singkat jika kedua resistansi efektif masing-masing ~10 Ω. [Jawaban: I_st ≈ 5 V / 20 Ω = 0,25 A, P ≈ 1,25 W sesaat (melebihi batas kontinu sehingga transisi harus cepat).]</p>

  <h4>Batas Cakupan</h4>
  <p>Desain tata letak standar sel CMOS digital skala VLSI berada di luar cakupan buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan kapasitansi dinamis dan switching pada Bab 13 dan 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai pasangan NMOS+PMOS diskrit untuk menguatkan sinyal analog berkecepatan lambat tanpa membatasi arus <em>shoot-through</em>.</p>

  </details>

</details>


<details>
<summary><h2>Bab 11: MOSFET Depletion-Mode (Normally-On) dan Perbandingannya dengan JFET</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengulas MOSFET mode depletion (<em>normally-on</em>) menggunakan perangkat referensi LND150 bertegangan blokir 500 V, menyoroti kemampuan bias gerbang ganda, sumber arus tegangan tinggi, serta perbedaannya dari JFET.</p>


  <details>
  <summary><h3>A. Operasi normally-on dan kurva transfer dua kuadran LND150</h3></summary>
  <p><strong>Catatan:</strong> Aplikasi konverter off-line daya besar menggunakan depletion MOSFET dibahas pada rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menjelaskan perilaku kanal LND150 pada V_GS = 0 V, V_GS negatif (deplesi), dan V_GS positif (enhancement).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kanal N tertanam yang menghantarkan I_DSS = 1,0–3,0 mA pada V_GS = 0 V</li>
<li>Tegangan <em>cutoff</em> V_GS(off) = -1,0 s.d. -3,0 V</li>
<li>Keunggulan terhadap JFET: aman diberi V_GS positif hingga +20 V tanpa arus gerbang</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LND150 adalah DMOS <em>depletion-mode</em> kanal-N yang langsung menyala pada V_GS = 0 V seperti JFET. Karena gerbangnya terisolasi oksida SiO2 (dilindungi ESD), tegangan gerbang dapat didorong negatif untuk mematikan arus maupun positif untuk memperkaya arus kanal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi arus I_DSS (1,0–3,0 mA @ V_DS = 25 V, V_GS = 0 V).</li><li>Terapkan V_GS &lt; V_GS(off,min) (mis. -5 V hingga -10 V) untuk kondisi OFF.</li><li>Terapkan V_GS &gt; 0 V (batas ±20 V) bila butuh arus lebih besar dari I_DSS.</li><li>Pastikan daya disipasi P_D = V_DS * I_D tetap aman pada kemasan TO-92/SOT-89.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_GS = 0 V, LND150 mengalirkan arus I_DSS maksimum 3,0 mA. Berapa tegangan drain-source V_DS maksimum kontinu jika batas disipasi termal PCB dibatasi 300 mW? [Jawaban: V_DS = 0,3 W / 3,0 mA = 100 V (meskipun BV_DSX 500 V, batas termal lebih dulu membatasi).]</p>

  <h4>Batas Cakupan</h4>
  <p>Aplikasi konverter off-line daya besar menggunakan depletion MOSFET dibahas pada rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas konsep perbandingan <em>normally-on</em> dari Bab 1 dan Bab 7.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LND150 hanya boleh dibias V_GS &lt;= 0 V seperti JFET 2N5457.</p>

  </details>

  <details>
  <summary><h3>B. Rangkaian sumber arus konstan presisi tegangan tinggi dengan LND150</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup sumber arus regulator IC khusus tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pembatas arus dua terminal menggunakan LND150 dan resistor source R_S untuk proteksi atau bias.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Konfigurasi source-degeneration resistor R_S dari S ke G</li>
<li>Rumus pendekatan I_D ≈ |V_GS(off)| / R_S untuk arus di bawah I_DSS</li>
<li>Stabilitas tegangan tinggi hingga BV_DSX = 500 V</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memasang resistor R_S di antara terminal source dan gate, arus yang mengalir menciptakan tegangan negatif V_GS = -I_D·R_S secara otomatis sehingga arus teratur pada nilai di bawah I_DSS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih arus target I_SET di bawah I_DSS,min (mis. &lt;= 0,8 mA untuk LND150).</li><li>Hitung pendekatan awal R_S ≈ |V_GS(set)| / I_SET memakai kurva transfer.</li><li>Ukur arus aktual dan sesuaikan R_S untuk kompensasi sebaran V_GS(off).</li><li>Hitung disipasi daya R_S (I_SET^2 * R_S) dan LND150 (V_DS * I_SET).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah LND150 dirancang sebagai pembatas arus I_SET = 0,5 mA dengan V_GS yang dibutuhkan sekitar -0,8 V. Hitung nilai resistor R_S dan daya disipasi pada resistor. [Jawaban: R_S = 0,8 V / 0,5 mA = 1,6 kΩ; P_RS = (0,5 mA)^2 × 1,6 kΩ = 0,4 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup sumber arus regulator IC khusus tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Dibandingkan langsung dengan sumber arus JFET pada Subbab 6.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu resistor R_S tetap untuk seluruh unit LND150 ketika membutuhkan akurasi arus ±1% tanpa kalibrasi.</p>

  </details>

  <details>
  <summary><h3>C. Sakelar normally-on fail-safe dan rangkaian start-up linier rendah-arus</h3></summary>
  <p><strong>Catatan:</strong> Desain catu daya flyback/buck bertegangan jaringan AC berada di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan sifat langsung-ON saat catu belum aktif untuk memberi daya awal sistem kendali berarus mikro-miliampere.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Perilaku default konduktif saat kehilangan daya logika</li>
<li>Pematikan otomatis setelah rel tegangan kontrol mencapai ambang negatif</li>
<li>Proteksi <em>derating</em> tegangan 500 V</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam arsitektur yang menuntut jalur tetap tertutup bila pengontrol mati, depletion MOSFET menawarkan solusi alami tanpa relay mekanis. Ketika suplai logika sudah stabil, tegangan gerbang negatif mematikan arus sehingga daya statis turun drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan fungsi beban yang harus tetap ON saat V_G = 0 V.</li><li>Rancang jalur pemutus yang menginjeksikan V_GS &lt;= -5 V saat sistem aktif.</li><li>Tambahkan resistor pembatas atau penjepit Zener pada gerbang (±20 V).</li><li>Periksa jarak <em>creepage</em>/<em>clearance</em> PCB bila tegangan drain &gt;100 V.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rel tinggi 200 V diberi batas arus oleh LND150 (BV_DSX = 500 V) selama pulsa <em>start-up</em> 10 mW rata-rata, berapa margin tegangan <em>breakdown</em> terhadap tegangan rel kerja? [Jawaban: Margin = 500 - 200 = 300 V (60% di bawah batas maksimum).]</p>

  <h4>Batas Cakupan</h4>
  <p>Desain catu daya flyback/buck bertegangan jaringan AC berada di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep <em>fail-safe</em> dari Subbab 1.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan jarak aman isolasi (<em>creepage</em>) antar-pin TO-92 saat menguji LND150 di atas 150 V.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan head-to-head LND150 (depletion MOS) vs 2N5457 (JFET)</h3></summary>
  <p><strong>Catatan:</strong> Data derau 1/f JFET dibahas lebih mendalam di rumpun Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan kapan memilih depletion MOSFET dibandingkan JFET untuk sumber arus, buffer, atau sakelar.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Batas tegangan: 500 V (LND150) vs 25 V (2N5457)</li>
<li>Resistansi ON: 850–1000 Ω (LND150) vs ~500 Ω typ (2N5457)</li>
<li>Arus bocor gerbang, ESD, dan ketersediaan V_GS positif</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski sama-sama <em>normally-on</em>, JFET lebih unggul untuk aplikasi audio derau rendah dan frekuensi radio tegangan rendah, sedangkan depletion MOSFET seperti LND150 unggul untuk tegangan tinggi, bias gerbang dua arah, dan rangkaian <em>start-up</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Evaluasi tegangan drain maksimum yang harus ditahan saat OFF.</li><li>Evaluasi apakah gerbang mungkin menerima tegangan positif di atas 0,6 V.</li><li>Bandingkan nilai R_DS(on) terhadap impedansi beban yang disakelar.</li><li>Pilih teknologi dengan margin termal dan kebisingan paling sesuai.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah aplikasi memerlukan pembatas arus 1 mA untuk jalur telekomunikasi 60 V. Mana yang layak antara 2N5457 (V_DG maks 25 V) dan LND150 (BV_DSX 500 V)? [Jawaban: LND150 layak karena margin tegangannya sangat besar; 2N5457 akan <em>breakdown</em>.]</p>

  <h4>Batas Cakupan</h4>
  <p>Data derau 1/f JFET dibahas lebih mendalam di rumpun Elektronika Analog dan Penguat.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ringkasan lintas keluarga <em>normally-on</em> sebelum beralih ke analisis R_DS(on) di Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti JFET audio pada penguat depan mikrofon langsung dengan LND150 tanpa memeriksa resistansi kanal 1 kΩ.</p>

  </details>

  <details>
  <summary><h3>E. Perlindungan gerbang ESD terintegrasi pada LND150 dan batas arus clamp</h3></summary>
  <p><strong>Catatan:</strong> Uji kepatuhan ESD level sistem (IEC 61000-4-2) berada di rumpun Proteksi dan EMC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami konsekuensi dioda proteksi ESD internal terhadap arus bocor gerbang dan batas tegangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Batas V_GS = ±20 V pada LND150</li>
<li>Mengapa struktur ESD menaikkan arus bocor gerbang dibanding oksida murni</li>
<li>Penambahan resistor seri bila terhubung ke sumber tegangan tinggi</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LND150 memiliki proteksi ESD terintegrasi di antara gate dan source yang membuatnya jauh lebih tahan saat perakitan dibanding MOSFET tanpa proteksi, namun perancang tetap harus membatasi tegangan gerbang pada ±20 V dan memasang resistor seri jika ada risiko transien.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi rentang V_GS absolut maksimum (±20 V).</li><li>Pasang resistor seri (1 kΩ–10 kΩ) jika sinyal gerbang bisa melebihi 15 V.</li><li>Perhitungkan arus bocor tambahan dari struktur clamp pada impedansi ultra-tinggi.</li><li>Pastikan sinyal normal tidak mengaktifkan dioda clamp secara kontinu.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila terjadi lonjakan sesaat +30 V pada jalur kendali gerbang LND150 yang dipasangi resistor seri 10 kΩ, berapa arus clamp perkiraan saat proteksi mulai menjepit di ~20 V? [Jawaban: I_clamp ≈ (30 - 20) / 10 kΩ = 1,0 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Uji kepatuhan ESD level sistem (IEC 61000-4-2) berada di rumpun Proteksi dan EMC.</p>

  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan pedoman penanganan ESD perangkat diskrit di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira label 'ESD protected' berarti gerbang boleh diumpani tegangan DC 25 V secara terus-menerus.</p>

  </details>

</details>


<details>
<summary><h2>Bab 12: Resistansi On-State R_DS(on): Asal Fisik, Pengukuran, dan Faktor Penentu</h2></summary>

<p><strong>Catatan:</strong> Bab ini menguraikan komponen fisik pembentuk R_DS(on) pada MOSFET dan JFET, ketergantungannya terhadap V_GS, I_D, dan suhu sambungan T_J, serta konsekuensi rugi konduksi pada perangkat sinyal kecil.</p>


  <details>
  <summary><h3>A. Komponen internal pembentuk R_DS(on) pada struktur DMOS</h3></summary>
  <p><strong>Catatan:</strong> Optimasi sel trench beresistansi miliohm untuk arus puluhan ampere dibahas di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kontribusi resistansi kanal, daerah drift, akumulasi, dan kontak logam/kawat ikat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>R_DS(on) = R_source + R_ch + R_acc + R_JFET + R_drift + R_sub + R_drain</li>
<li>Dominasi R_ch pada MOSFET tegangan rendah (50–60 V)</li>
<li>Pengaruh panjang kawat ikat pada kemasan TO-92 vs SOT-23</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada MOSFET sinyal kecil bertegangan rendah seperti BSS138 (50 V) atau 2N7000 (60 V), sebagian besar resistansi R_DS(on) berasal dari resistansi kanal inversi (R_ch) yang dikendalikan langsung oleh V_GS.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi rating tegangan V_DSS perangkat.</li><li>Periksa perubahan R_DS(on) ketika V_GS digandakan dari 4,5 V ke 10 V.</li><li>Jika R_DS(on) turun tajam saat V_GS naik, R_ch mendominasi.</li><li>Bandingkan nilai maks <em>datasheet</em> pada 25 °C dengan kebutuhan jatuh tegangan beban.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada BSS138 (I_D = 0,22 A), R_DS(on) maksimum turun dari 6,0 Ω (pada V_GS = 4,5 V) menjadi 3,5 Ω (pada V_GS = 10 V). Berapa persen penurunan rugi daya konduksi ketika V_GS dinaikkan ke 10 V? [Jawaban: Penurunan = (6,0 - 3,5) / 6,0 = 41,7% (daya turun dari 290 mW ke 169 mW).]</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi sel trench beresistansi miliohm untuk arus puluhan ampere dibahas di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik rumus aproksimasi <em>triode</em> dari Subbab 9.A.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai R_DS(on) pada V_GS = 10 V untuk menghitung rugi daya saat gerbang hanya didrive 4,5 V atau 3,3 V.</p>

  </details>

  <details>
  <summary><h3>B. Koefisien suhu positif R_DS(on) dan stabilitas arus paralel</h3></summary>
  <p><strong>Catatan:</strong> Analisis termal transien dan paralelisasi <em>power MOSFET</em> arus tinggi berada di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung kenaikan R_DS(on) dari suhu 25 °C ke 125 °C dan menjelaskan sifat <em>thermal sharing</em> otomatis.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BSS138: maks 3,5 Ω (25 °C) naik ke 5,8 Ω (125 °C) ≈ 1,66×</li>
<li>2N7000: maks 5,0 Ω (25 °C) naik ke 9,0 Ω (125 °C) ≈ 1,80×</li>
<li>BSS84: maks 10,0 Ω (25 °C) naik ke 17,0 Ω (125 °C) ≈ 1,70×</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mobilitas pembawa pada silikon menurun seiring kenaikan suhu kisi kristal akibat hamburan fonon. Akibatnya R_DS(on) MOSFET meningkat sekitar 1,6× hingga 1,8× saat suhu sambungan naik dari 25 °C ke 125 °C, menciptakan mekanisme pembagi arus alami yang stabil saat diparalel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Ambil R_DS(on,max) pada suhu 25 °C dari <em>datasheet</em>.</li><li>Kalikan dengan faktor suhu ternormalisasi (atau baca kolom T_J = 125 °C bila tersedia).</li><li>Hitung ulang daya konduksi P_hot = I_D^2 * R_DS(on,hot).</li><li>Ulangi perhitungan suhu sambungan T_J hingga konvergen.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BSS84 mengalirkan arus -0,10 A pada V_GS = -5 V. Bandingkan jatuh tegangan V_DS dan rugi daya maksimumnya pada T_J = 25 °C (10,0 Ω) terhadap T_J = 125 °C (17,0 Ω). [Jawaban: Pada 25 °C: V_DS = 1,0 V, P = 100 mW; pada 125 °C: V_DS = 1,7 V, P = 170 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis termal transien dan paralelisasi <em>power MOSFET</em> arus tinggi berada di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Berkaitan erat dengan perhitungan suhu sambungan T_J dan <em>derating</em> pada Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung batas arus maksimum menggunakan R_DS(on) tipikal suhu ruang sehingga perangkat kepanasan pada suhu lingkungan 60 °C.</p>

  </details>

  <details>
  <summary><h3>C. Ketergantungan R_DS(on) terhadap arus drain I_D dan kondisi uji pulsa</h3></summary>
  <p><strong>Catatan:</strong> Uji termal siklus kerja PWM frekuensi tinggi dibahas pada Bab 18.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membedakan pembacaan R_DS(on) pada uji pulsa singkat (300 µs, duty 2%) dari operasi DC kontinu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mengapa <em>datasheet</em> menggunakan <em>Pulse Test</em> &lt;= 300 µs, <em>duty cycle</em> &lt;= 2%</li>
<li>Efek pemanasan diri (<em>self-heating</em>) pada arus tinggi</li>
<li>Pelebaran resistansi saat arus mendekati daerah saturasi</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada pengujian pulsa singkat, suhu sambungan T_J hampir tidak berubah dari 25 °C. Pada beban DC kontinu, disipasi daya memanaskan die sehingga R_DS(on) aktual jauh lebih tinggi daripada bacaan pulsa tabel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa catatan kaki <em>Pulse Test</em> di tabel <em>Electrical Characteristics</em>.</li><li>Jangan mengasumsikan I_D kontinu mampu menyamai arus uji pulsa 500 mA jika P_D melampaui batas.</li><li>Cek grafik kurva R_DS(on) vs I_D pada berbagai V_GS.</li><li>Hitung kenaikan suhu ΔT_J = P_D * R_thetaJA untuk memverifikasi kondisi DC.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>2N7000 memiliki uji R_DS(on) pada V_GS = 10 V, I_D = 500 mA (pulsa), namun batas arus DC kontinu kemasan TO-92 hanya ~200 mA. Berapa daya sesaat pada uji pulsa dengan R_DS(on) maks 5 Ω? [Jawaban: P_pulse = 0,5^2 × 5 = 1,25 W (hanya aman selama pulsa 300 µs, merusak bila DC kontinu).]</p>

  <h4>Batas Cakupan</h4>
  <p>Uji termal siklus kerja PWM frekuensi tinggi dibahas pada Bab 18.</p>

  <h4>Keterkaitan</h4>
  <p>Mengingatkan pembaca atas jebakan spesifikasi dioda/transistor berbasis pulsa.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang sakelar DC kontinu 450 mA menggunakan 2N7000 hanya karena melihat kolom I_D = 500 mA pada baris R_DS(on).</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran akurat R_DS(on) metode 4-kawat (Kelvin) di bangku kerja</h3></summary>
  <p><strong>Catatan:</strong> Pengukuran otomatis <em>curve tracer</em> dijelaskan pada Bab 19.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan resistansi kabel probe dan kontak <em>breadboard</em> ketika mengukur R_DS(on) orde ohm.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kesalahan umum memakai ohmmeter langsung pada MOSFET</li>
<li>Pengukuran dua sumber: injeksi arus tetap I_test dan ukur V_DS Kelvin</li>
<li>Perhitungan R_DS(on) = V_DS / I_test dengan V_GS terkunci</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengukur R_DS(on) dengan multimeter mode ohm biasa sering gagal karena tegangan uji multimeter tidak stabil dan resistansi kabel/kontak sebesar 0,5–2 Ω sudah menyamai R_DS(on) BSS138. Metode 4-kawat memisahkan jalur injeksi arus dari jalur pembacaan tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Setel V_GS secara mantap (mis. 4,5 V atau 10 V) dengan catu terpisah.</li><li>Alirkan arus terukur I_test (mis. 50–100 mA) secara singkat dari D ke S.</li><li>Ukur V_DS langsung di pangkal kaki D dan S memakai voltmeter impedansi tinggi.</li><li>Hitung R_DS(on) = V_DS / I_test dan catat suhu lingkungan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat mengukur 2N7002 dengan V_GS = 10 V dan arus uji I_test = 100 mA, voltmeter Kelvin membaca V_DS = 0,18 V, sementara jika diukur dari terminal catu terbaca 0,34 V. Berapa R_DS(on) sebenarnya dan berapa resistansi kabel? [Jawaban: R_DS(on) = 0,18 / 0,10 = 1,8 Ω; resistansi kabel+kontak = (0,34 - 0,18) / 0,10 = 1,6 Ω.]</p>

  <h4>Batas Cakupan</h4>
  <p>Pengukuran otomatis <em>curve tracer</em> dijelaskan pada Bab 19.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan teknik pengujian bangku kerja di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menancapkan MOSFET ke <em>breadboard</em> beroksida lalu menganggap seluruh 3 Ω terbaca sebagai R_DS(on) transistor.</p>

  </details>

  <details>
  <summary><h3>E. Komparasi R_DS(on) perangkat sinyal kecil terhadap V_CE(sat) BJT</h3></summary>
  <p><strong>Catatan:</strong> Rugi arus basis pada BJT juga perlu diperhitungkan bila catu baterai sangat ketat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih secara objektif antara rugi resistif MOSFET (I^2·R) dan rugi tegangan tetap BJT (I·V_CE(sat)).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Persamaan daya MOSFET P_FET = I_D^2 * R_DS(on)</li>
<li>Persamaan daya BJT P_BJT = I_C * V_CE(sat)</li>
<li>Titik potong arus (<em>crossover</em> current) I_x = V_CE(sat) / R_DS(on)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada arus sangat kecil, MOSFET sinyal kecil memberi jatuh tegangan jauh di bawah V_CE(sat) BJT (sekitar 0,1–0,2 V). Sebaliknya, pada arus yang mendekati batas atas paket sinyal kecil, I^2·R_DS(on) tumbuh kuadratik dan dapat melampaui rugi BJT.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan V_CE(sat) BJT pembanding pada kondisi forced beta.</li><li>Tentukan R_DS(on,max) MOSFET pada tegangan logika tersedia.</li><li>Hitung arus titik potong I_x = V_CE(sat) / R_DS(on).</li><li>Pilih MOSFET bila I_load &lt; I_x (atau bila arus bias I_B harus nol).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan rugi jatuh tegangan antara BSS138 (R_DS(on) tipikal 1,0 Ω @ 4,5 V) dan BJT 2N3904 (V_CE(sat) ≈ 0,2 V) pada arus 20 mA dan 200 mA. [Jawaban: Pada 20 mA, BSS138 jatuh 20 mV (lebih unggul); pada 200 mA, BSS138 jatuh 200 mV (setara titik potong I_x = 0,2 V / 1,0 Ω = 200 mA).]</p>

  <h4>Batas Cakupan</h4>
  <p>Rugi arus basis pada BJT juga perlu diperhitungkan bila catu baterai sangat ketat.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan Buku 42 (BJT) dengan kriteria pemilihan final di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap MOSFET selalu lebih efisien daripada BJT pada segala tingkat arus tanpa menghitung I^2·R.</p>

  </details>

</details>


<details>
<summary><h2>Bab 13: Dioda Tubuh (Body Diode), Kapasitansi Parasit, dan Muatan Gerbang Sinyal Kecil</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas elemen parasit internal yang menentukan perilaku dinamis dan arus balik MOSFET sinyal kecil, yaitu dioda tubuh drain-source, tiga kapasitansi C_iss/C_oss/C_rss, dan muatan gerbang Q_g.</p>


  <details>
  <summary><h3>A. Karakteristik dioda tubuh parasit dan risiko jalur pintas arus balik</h3></summary>
  <p><strong>Catatan:</strong> Analisis <em>reverse recovery</em> charge Q_rr dioda tubuh pada topologi bridge daya berada di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mencegah aliran arus tak diinginkan akibat dioda intrinsik drain-source ketika merancang sakelar beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arah dioda: S-&gt;D pada NMOS (BSS138, 2N7000) dan D-&gt;S pada PMOS (BSS84)</li>
<li>Tegangan maju V_SD ≈ 0,8 V (typ) pada BSS138 dan -0,8 V (typ) pada BSS84</li>
<li>Solusi <em>back-to-back</em> (<em>common-source</em>) untuk memblokir arus dua arah</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama V_GS = 0 V, MOSFET diskrit 3-pin hanya memblokir arus satu arah. Bila polaritas tegangan beban berbalik melampaui ~0,7–0,8 V, dioda tubuh parasit akan terbias maju dan menghantar tak terkendali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gambar simbol lengkap MOSFET termasuk dioda tubuh internal.</li><li>Periksa kemungkinan V_D &lt; V_S (NMOS) atau V_S &lt; V_D (PMOS) saat kondisi OFF.</li><li>Jika blocking dua arah wajib, hubungkan dua MOSFET seri berlawanan arah (<em>back-to-back</em>).</li><li>Verifikasi jatuh tegangan ganda 2·I·R_DS(on) saat ON.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua buah BSS138 (R_DS(on) maks 6,0 Ω @ 4,5 V) dipasang <em>back-to-back</em> (source-to-source) sebagai sakelar sinyal DC dua arah 50 mA. Berapa total resistansi seri dan disipasi daya per transistor? [Jawaban: R_total = 12,0 Ω (jatuh 0,6 V); daya tiap transistor = 0,05^2 × 6,0 = 15 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis <em>reverse recovery</em> charge Q_rr dioda tubuh pada topologi bridge daya berada di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Langsung menjelaskan kegagalan sakelar sinyal AC tunggal pada Subbab 7.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggambar MOSFET tanpa dioda tubuh lalu bingung mengapa catu baterai terbalik tetap mengosongkan daya melalui sakelar OFF.</p>

  </details>

  <details>
  <summary><h3>B. Hubungan kapasitansi terminal C_gs, C_gd, C_ds terhadap C_iss, C_oss, C_rss</h3></summary>
  <p><strong>Catatan:</strong> Ketergantungan non-linier kapasitansi terhadap tegangan V_DS dimodelkan dalam SPICE.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengonversi parameter kapasitansi yang tertulis di <em>datasheet</em> menjadi elemen model fisik rangkaian.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>C_iss = C_gs + C_gd (input capacitance)</li>
<li>C_oss = C_ds + C_gd (output capacitance)</li>
<li>C_rss = C_gd (reverse transfer / <em>Miller capacitance</em>)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lembar data mengukur kapasitansi dari sisi eksternal pada frekuensi 1 MHz dengan AC ground. Untuk simulasi atau perhitungan Miller, pembaca harus menguraikan kembali C_gs = C_iss - C_rss dan C_ds = C_oss - C_rss.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat C_iss, C_oss, dan C_rss beserta tegangan uji V_DS di <em>datasheet</em>.</li><li>Hitung C_gd = C_rss.</li><li>Hitung C_gs = C_iss - C_rss.</li><li>Hitung C_ds = C_oss - C_rss.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada V_DS = 25 V, <em>datasheet</em> BSS138 menyebut C_iss = 27 pF, C_oss = 13 pF, dan C_rss = 6 pF. Tentukan nilai C_gs, C_gd, dan C_ds. [Jawaban: C_gd = 6 pF; C_gs = 27 - 6 = 21 pF; C_ds = 13 - 6 = 7 pF.]</p>

  <h4>Batas Cakupan</h4>
  <p>Ketergantungan non-linier kapasitansi terhadap tegangan V_DS dimodelkan dalam SPICE.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi masukan wajib untuk perhitungan efek Miller Bab 15 dan waktu switching Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan C_iss + C_rss untuk memperoleh C_gs; seharusnya dikurangi.</p>

  </details>

  <details>
  <summary><h3>C. Muatan gerbang total Q_g, Q_gs, Q_gd dan energi drive sinyal kecil</h3></summary>
  <p><strong>Catatan:</strong> <em>Plateau Miller</em> detail dan driver <em>bootstrap</em> arus ampere berada di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung arus rata-rata dan daya driver logika yang diperlukan untuk menyaklar MOSFET secara berulang.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>BSS84: Q_g = 0,9 nC typ (1,3 nC maks @ -5 V); Q_gs = 0,2 nC; Q_gd = 0,3 nC</li>
<li>BSS138: Q_g = 0,4 nC typ @ 10 V</li>
<li>Rumus daya drive P_drv = Q_g * V_GS * f_sw dan arus I_drv = Q_g * f_sw</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun daya DC gerbang nol, setiap siklus pensaklaran menuntut pemindahan muatan Q_g masuk dan keluar gerbang. Karena Q_g pada perangkat sinyal kecil berada di orde sub-nanocoulomb, daya driver tetap sangat rendah hingga ratusan kilohertz.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Baca nilai Q_g pada tegangan V_GS yang sesuai dari <em>datasheet</em>.</li><li>Hitung arus drive rata-rata: I_drv = Q_g * f_sw.</li><li>Hitung daya disipasi pada rangkaian driver: P_drv = Q_g * V_GS * f_sw.</li><li>Pastikan total daya I/O mikrokontroler masih aman.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BSS84 (Q_g maks 1,3 nC pada V_GS = -5 V) disaklar pada frekuensi f_sw = 100 kHz. Hitung arus drive rata-rata dan daya disipasi driver. [Jawaban: I_drv = 1,3 nC × 100 kHz = 130 µA; P_drv = 130 µA × 5 V = 0,65 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p><em>Plateau Miller</em> detail dan driver <em>bootstrap</em> arus ampere berada di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mendukung analisis kecepatan switching pada Bab 14.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan Q_g pada V_GS = 5 V lalu lupa mengalikannya dengan V_GS = 10 V saat tegangan drive digandakan.</p>

  </details>

  <details>
  <summary><h3>D. Efek Miller kapasitansi C_rss pada kecepatan switching dan penguat</h3></summary>
  <p><strong>Catatan:</strong> Teknik netralisasi dan topologi <em>cascode</em> penuh untuk RF dibahas pada buku Elektronika Analog.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung peningkatan kapasitansi masukan efektif akibat penguatan tegangan membalik antara drain dan gate.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus kapasitansi Miller masukan: C_M = C_gd * (1 + |A_v|)</li>
<li>Total kapasitansi masukan efektif: C_in = C_gs + C_M</li>
<li>Dampak langsung terhadap frekuensi cut-off atas f_H penguat CS</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena C_gd menghubungkan keluaran drain langsung ke masukan gate yang berbeda fasa 180°, perubahan kecil tegangan gate menimbulkan ayunan tegangan besar berlawanan arah di drain. Arus pengisian C_gd berlipat ganda sebesar (1 + |A_v|) dan memperlambat respons.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan penguatan tegangan tahap inverting |A_v| = g_m * R_L.</li><li>Hitung C_M = C_rss * (1 + |A_v|).</li><li>Tambahkan ke C_gs untuk mendapatkan C_in total.</li><li>Hitung kutub frekuensi atas f_H = 1 / (2·pi·R_sig·C_in).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah penguat <em>common-source</em> memakai BSS138 (C_gs = 21 pF, C_gd = 6 pF) dengan penguatan |A_v| = 10 dan impedansi sumber R_sig = 10 kΩ. Hitung C_in dan frekuensi potong atas f_H. [Jawaban: C_in = 21 + 6×(1 + 10) = 87 pF; f_H = 1 / (2π × 10 kΩ × 87 pF) ≈ 183 kHz.]</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik netralisasi dan topologi <em>cascode</em> penuh untuk RF dibahas pada buku Elektronika Analog.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan kapasitansi parasit ke analisis respons frekuensi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya memakai C_iss = 27 pF untuk menghitung bandwidth penguat tanpa menambahkan efek pengalian Miller.</p>

  </details>

  <details>
  <summary><h3>E. Resistansi gerbang internal R_G dan peredaman osilasi parasit</h3></summary>
  <p><strong>Catatan:</strong> Analisis SI (<em>Signal Integrity</em>) jalur transmisi berkecepatan gigahertz berada di luar lingkup buku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali peran resistansi polisilikon gerbang (R_G ≈ 9 Ω pada BSS138/BSS84) dalam stabilitas transien.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Nilai R_G internal 9 Ω (BSS138 dan BSS84)</li>
<li>Potensi resonansi LC dengan induktansi jalur PCB</li>
<li>Pemilihan resistor seri gerbang eksternal 22 Ω–100 Ω</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jalur tembaga PCB menuju gerbang memiliki induktansi parasit (~1 nH/mm) yang membentuk rangkaian resonansi seri dengan C_iss. Resistansi gerbang internal 9 Ω sering tidak cukup untuk meredam <em>ringing</em> bila sinyal tepi sangat cepat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Estimasikan induktansi jalur L_trace (~10–20 nH untuk jalur pendek).</li><li>Hitung resistansi redaman kritis R_crit = 2 * sqrt(L_trace / C_iss).</li><li>Kurangi dengan R_G internal perangkat untuk memperoleh R_ext minimum.</li><li>Tambahkan resistor seri kecil sedekat mungkin dengan pin gerbang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah jalur PCB memiliki L_trace = 15 nH ke gerbang BSS138 (C_iss = 27 pF, R_G = 9 Ω). Hitung resistansi redaman kritis R_crit dan nilai resistor eksternal R_ext yang diperlukan. [Jawaban: R_crit = 2 × sqrt(15 nH / 27 pF) ≈ 47,1 Ω; R_ext &gt;= 47,1 - 9 ≈ 38 Ω (pilih 47 Ω).]</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis SI (<em>Signal Integrity</em>) jalur transmisi berkecepatan gigahertz berada di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Diterapkan pada pedoman tata letak PCB Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan pin gerbang melalui jalur panjang tanpa resistor seri sehingga timbul osilasi MHz saat transisi.</p>

  </details>

</details>


<details>
<summary><h2>Bab 14: Pemakaian sebagai Sakelar (Switching): Sisi Rendah, Sisi Tinggi, dan Level Shifter</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan pola rangkaian switching sinyal kecil paling banyak dipakai di industri: sakelar sisi rendah, sakelar sisi tinggi, <em>level shifter</em> I2C dua arah BSS138, serta pengendalian beban induktif kecil.</p>


  <details>
  <summary><h3>A. Sakelar sisi rendah (low-side switch) dengan 2N7000/2N7002 dan BSS138</h3></summary>
  <p><strong>Catatan:</strong> Low-side switching arus &gt;0,5 A memakai MOSFET daya TO-220/PDFN dibahas di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang sakelar pemutus jalur ground beban arus kecil yang langsung dikendalikan GPIO mikrokontroler.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Susunan: beban antara V_LOAD dan drain, source langsung ke GND</li>
<li>Pemilihan <em>pull-down</em> R_pd (10 kΩ–100 kΩ) dan seri R_G (100 Ω)</li>
<li>Verifikasi kecocokan logika 3,3 V vs 5 V terhadap R_DS(on,max)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sakelar sisi rendah adalah topologi paling sederhana karena tegangan source terkunci di 0 V. Selama tegangan V_LOAD tidak melebihi V_DSS (50–60 V), MOSFET dapat menyaklar beban dari rel tegangan jauh lebih tinggi dari catu MCU.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan source ke GND sistem dan drain ke sisi negatif beban.</li><li>Pasang R_pd (10 kΩ–100 kΩ) dari gate ke GND.</li><li>Pasang R_G (47 Ω–220 Ω) antara pin GPIO dan gate.</li><li>Hitung V_DS = I_L * R_DS(on,max) pada suhu kerja dan verifikasi daya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah LED indikator + resistor menarik 25 mA dari rel 12 V melalui 2N7002 yang dikendalikan sinyal 5 V (R_DS(on) maks 7,5 Ω @ 5 V, 25 °C). Hitung V_DS dan daya panas 2N7002. [Jawaban: V_DS = 0,025 × 7,5 = 0,188 V; P = 0,025^2 × 7,5 = 4,69 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Low-side switching arus &gt;0,5 A memakai MOSFET daya TO-220/PDFN dibahas di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep <em>overdrive</em> Bab 8 dan termal Bab 12.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sakelar sisi rendah untuk memutus jalur ground modul sensor yang juga terhubung ke bus UART/I2C (memicu arus parasit).</p>

  </details>

  <details>
  <summary><h3>B. Sakelar sisi tinggi (high-side switch) dengan BSS84 untuk rel 3,3 V–24 V</h3></summary>
  <p><strong>Catatan:</strong> Penerapan <em>soft-start</em> arus <em>inrush</em> besar pada kapasitor ratusan µF dibahas di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengimplementasikan pemutusan daya sisi positif tanpa mengganggu referensi ground beban.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penggunaan langsung pada V_DD = 3,3 V atau 5 V</li>
<li>Penggunaan dengan driver NMOS BSS138 untuk V_DD = 12 V atau 24 V</li>
<li>Pembatasan V_GS agar tetap di dalam ±20 V</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memutus sisi positif (high-side) mencegah munculnya ground mengambang dan sangat ideal untuk memutus daya subsistem sensor atau layar. Dengan BSS84, beban hingga ~100 mA pada rel 5–24 V dapat dikendalikan dengan rapi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan source ke V_DD dan drain ke terminal positif beban.</li><li>Pasang resistor <em>pull-up</em> dari source ke gate.</li><li>Untuk V_DD &gt; V_IO MCU, gunakan BSS138 sebagai driver gate dengan pembagi tegangan bila perlu.</li><li>Pastikan jatuh tegangan I_L * R_DS(on) dapat ditoleransi beban.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Modul GPS 3,3 V menarik arus 35 mA melalui BSS84 (R_DS(on) maks 10 Ω). Apakah BSS84 dijamin aman secara tegangan jatuh jika modul mensyaratkan V_min = 3,0 V? [Jawaban: Jatuh maks = 0,035 × 10 = 0,35 V sehingga sisa tegangan 2,95 V (marginal di bawah 3,0 V; perlu margin lebih baik atau PMOS R_DS(on) lebih kecil).]</p>

  <h4>Batas Cakupan</h4>
  <p>Penerapan <em>soft-start</em> arus <em>inrush</em> besar pada kapasitor ratusan µF dibahas di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi teori PMOS dari Subbab 10.B dan 10.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa pada rel 24 V, menarik gate BSS84 langsung ke 0 V akan melampaui batas V_GSS ±20 V.</p>

  </details>

  <details>
  <summary><h3>C. Level shifter dua arah I2C/SMBus memakai BSS138 (NXP AN10441 pattern)</h3></summary>
  <p><strong>Catatan:</strong> Bus <em>push-pull</em> berkecepatan sangat tinggi (SPI &gt;10 MHz) lebih baik memakai IC translator khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerjemahkan sinyal logika <em>open-drain</em> dua arah antara bus 1,8 V/3,3 V dan 5,0 V hanya dengan satu MOSFET dan dua resistor <em>pull-up</em>.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Topologi: gate ke rel rendah V_L, source ke bus rendah, drain ke bus tinggi</li>
<li>Syarat agar V_L &gt; V_th(max) BSS138 (~1,5 V) agar ON sempurna</li>
<li>Konduksi otomatis dioda tubuh saat sisi tinggi ditarik LOW</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat kedua bus HIGH, BSS138 dalam keadaan OFF karena V_GS = 0 V dan masing-masing bus ditarik ke relnya. Saat bus rendah ditarik ke 0 V, V_GS = V_L &gt; V_th sehingga MOSFET ON dan ikut menarik bus tinggi ke LOW. Saat bus tinggi ditarik ke 0 V, dioda tubuh lebih dulu menghantar menurunkan source, lalu kanal segera terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hubungkan gate langsung ke rel tegangan rendah V_L (mis. 3,3 V).</li><li>Hubungkan source ke jalur data rendah (SDA_L) dengan <em>pull-up</em> R_1 ke V_L.</li><li>Hubungkan drain ke jalur data tinggi (SDA_H) dengan <em>pull-up</em> R_2 ke V_H (5 V).</li><li>Pastikan V_L &gt;= V_th(max) + margin (untuk 1,8 V pilih MOSFET ber-V_th lebih rendah dari BSS138).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Level shifter</em> I2C 3,3 V ke 5,0 V memakai BSS138 dengan R_1 = R_2 = 4,7 kΩ. Hitung arus sink total yang harus diserap pin master saat bus ditarik ke LOW (0 V). [Jawaban: I_1 = 3,3 / 4,7 kΩ ≈ 0,70 mA; I_2 = 5,0 / 4,7 kΩ ≈ 1,06 mA; total ≈ 1,76 mA.]</p>

  <h4>Batas Cakupan</h4>
  <p>Bus <em>push-pull</em> berkecepatan sangat tinggi (SPI &gt;10 MHz) lebih baik memakai IC translator khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Menunjukkan penerapan brilian sifat simetris kanal + dioda tubuh (Bab 13).</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang <em>pull-up</em> terlalu besar (mis. 100 kΩ) sehingga waktu naik sinyal I2C melanggar batas 300 ns (Fast Mode).</p>

  </details>

  <details>
  <summary><h3>D. Pengendalian beban induktif kecil (relay mikro, solenoid mini) dan dioda flyback</h3></summary>
  <p><strong>Catatan:</strong> Pelepasan energi induktif besar dengan TVS/<em>snubber</em> RC daya dibahas di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Melindungi drain MOSFET sinyal kecil dari lonjakan tegangan balik V = -L·(dI/dt) saat sakelar dimatikan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mekanisme lonjakan induktif saat I_D diputus mendadak</li>
<li>Pemasangan dioda flyback antiparalel pada kumparan beban</li>
<li>Dampak tegangan clamp terhadap batas V_DSS 50–60 V</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika sakelar MOSFET memutuskan arus pada kumparan relay mini, medan magnet yang runtuh membangkitkan tegangan positif tinggi di terminal drain. Tanpa dioda flyback, tegangan dengan mudah menembus batas V_DSS 50–60 V dan merusak perangkat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang dioda flyback (mis. 1N4148 atau Schottky) antiparalel melintasi kumparan.</li><li>Pastikan katoda dioda menuju rel positif V_DD dan anoda menuju drain.</li><li>Verifikasi peringkat arus puncak dioda &gt;= arus kerja kumparan.</li><li>Cek batas waktu mati (turn-off) kumparan karena arus bersirkulasi sementara.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Relay sinyal 12 V memiliki arus kumparan 30 mA dan dikendalikan 2N7000 (V_DSS = 60 V). Saat dimatikan dengan dioda flyback 1N4148 (V_F ≈ 0,8 V), berapa tegangan puncak drain V_D? [Jawaban: V_D(peak) = 12 V + 0,8 V = 12,8 V (jauh di bawah batas 60 V).]</p>

  <h4>Batas Cakupan</h4>
  <p>Pelepasan energi induktif besar dengan TVS/<em>snubber</em> RC daya dibahas di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip batas <em>breakdown</em> dari Bab 5 dan Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang dioda flyback terbalik sehingga saat MOSFET ON terjadi hubung singkat langsung dari V_DD ke ground.</p>

  </details>

  <details>
  <summary><h3>E. Perhitungan waktu switching (t_on, t_off) dan rugi transisi sinyal kecil</h3></summary>
  <p><strong>Catatan:</strong> Perhitungan gelombang transien dv/dt dan di/dt penuh <em>power MOSFET</em> dibahas di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengestimasi kecepatan pensaklaran nyata berdasarkan muatan gerbang dan resistansi driver.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Perkiraan waktu t_on = t_d(on) + t_r dan t_off = t_d(off) + t_f</li>
<li>Spesifikasi tipikal 2N7000: t_on ≈ 10 ns, t_off ≈ 10 ns (R_GEN = 25 Ω)</li>
<li>Rumus rugi switching pendekatan P_sw = 0,5 * V_DD * I_D * (t_r + t_f) * f_sw</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski rugi transisi sinyal kecil sangat rendah pada frekuensi kilohertz, perhitungan P_sw menjadi penting ketika frekuensi PWM dinaikkan ke ratusan kHz atau ketika resistor seri gerbang R_G dibuat terlalu besar (puluhan kiloohm).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi t_r dan t_f dari <em>datasheet</em> (atau hitung dari R_G dan Q_g/C_iss).</li><li>Hitung P_sw = 0,5 * V_DD * I_D * (t_r + t_f) * f_sw.</li><li>Bandingkan P_sw terhadap rugi konduksi P_cond = D * I_D^2 * R_DS(on).</li><li>Perkecil R_G jika P_sw mendominasi total daya panas.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 2N7000 menyaklar beban 24 V, 100 mA pada f_sw = 100 kHz dengan t_r + t_f = 20 ns. Hitung rugi daya transisi P_sw. [Jawaban: P_sw = 0,5 × 24 × 0,10 × 20×10^-9 × 100×10^3 = 2,4 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Perhitungan gelombang transien dv/dt dan di/dt penuh <em>power MOSFET</em> dibahas di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan dasar perbandingan switching vs amplifier pada Bab 15 dan 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai resistor gerbang 100 kΩ untuk sinyal PWM 50 kHz sehingga MOSFET terlalu lama berada di daerah linier dan memanas.</p>

  </details>

</details>


<details>
<summary><h2>Bab 15: Pemakaian sebagai Penguat Sinyal Kecil: Common-Source, Common-Drain, dan Common-Gate</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas penggunaan JFET dan MOSFET di daerah saturasi sebagai penguat linier sinyal kecil dalam tiga topologi dasar beserta karakteristik penguatan dan impedansi masing-masing.</p>


  <details>
  <summary><h3>A. Penguat Common-Source (CS) tanpa dan dengan degenerasi source</h3></summary>
  <p><strong>Catatan:</strong> Derau termal/flicker penguat audio ultra-low-<em>noise</em> dibahas di rumpun Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penguatan tegangan A_v, pembalikan fasa, dan trade-off linearitas melalui resistor source R_S.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penguatan CS ter-bypass: A_v = -g_m * (R_D || r_o || R_L)</li>
<li>Penguatan CS dengan degenerasi source R_S: A_v = -g_m * R_D' / (1 + g_m * R_S)</li>
<li>Peningkatan stabilitas penguatan dan linearitas oleh umpan balik negatif</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Topologi <em>common-source</em> adalah penguat tegangan utama pada FET (analog dengan common-emitter BJT). Penambahan resistor R_S tanpa bypass menurunkan penguatan tetapi menekan distorsi dan mengurangi kepekaan terhadap variasi g_m antar-sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Verifikasi titik Q berada di daerah saturasi.</li><li>Hitung g_m pada titik kerja I_DQ.</li><li>Tentukan beban AC total R_D' = R_D || r_o || R_L.</li><li>Hitung A_v = -g_m * R_D' (ter-bypass) atau -g_m * R_D' / (1 + g_m * R_S).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat CS memakai 2N5457 (g_m = 1,5 mS, r_o = 50 kΩ) dengan R_D = 4,7 kΩ, R_L = 10 kΩ, dan R_S tanpa bypass = 1,0 kΩ. Hitung A_v dengan dan tanpa bypass R_S. [Jawaban: R_D' = 4,7||10||50 ≈ 3,00 kΩ. Bypass: A_v = -1,5 mS × 3,00 kΩ = -4,5 V/V. Tanpa bypass: A_v = -4,5 / (1 + 1,5) = -1,8 V/V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Derau termal/flicker penguat audio ultra-low-<em>noise</em> dibahas di rumpun Elektronika Analog dan Penguat.</p>

  <h4>Keterkaitan</h4>
  <p>Menggunakan nilai g_m dari Bab 4 dan r_o dari Bab 5.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan penguatan puluhan kali lipat dari satu tahap JFET tanpa menyadari g_m JFET hanya 1–5 mS.</p>

  </details>

  <details>
  <summary><h3>B. Penguat Common-Drain (Source Follower) sebagai penyangga impedansi</h3></summary>
  <p><strong>Catatan:</strong> Optimasi buffer arus besar kelas AB untuk headphone berada di luar cakupan buku ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tahap buffer berimpedansi masukan sangat tinggi dan impedansi keluaran rendah dengan penguatan mendekati satu.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus penguatan: A_v = (g_m * R_S') / (1 + g_m * R_S') &lt; 1</li>
<li>Impedansi keluaran R_out ≈ 1 / g_m || R_S</li>
<li>Ketiadaan pembalikan fasa (se-fasa dengan masukan)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>Source follower</em> (<em>common-drain</em>) tidak menguatkan tegangan, melainkan memisahkan sumber sinyal berimpedansi tinggi (seperti pickup gitar atau sensor piezoelektrik) dari beban berimpedansi rendah tanpa membebani sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan R_G besar (mis. 1 MΩ) untuk mempertahankan impedansi masukan tinggi.</li><li>Hitung R_S' = R_S || r_o || R_L.</li><li>Evaluasi penguatan A_v = (g_m * R_S') / (1 + g_m * R_S').</li><li>Hitung impedansi keluaran R_out = (1 / g_m) || R_S.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah buffer <em>source follower</em> memakai 2N5457 (g_m = 2,0 mS) dengan R_S = 2,2 kΩ dan beban terbuka. Hitung A_v dan R_out. [Jawaban: g_m·R_S = 4,4; A_v = 4,4 / 5,4 ≈ 0,815 V/V; R_out = 500 Ω || 2,2 kΩ ≈ 407 Ω.]</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi buffer arus besar kelas AB untuk headphone berada di luar cakupan buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Sangat berguna untuk aplikasi sensor impedansi tinggi menggunakan 2N5457.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan A_v tepat = 1,00 tanpa memperhitungkan nilai (1/g_m) yang besar pada JFET berarus kecil.</p>

  </details>

  <details>
  <summary><h3>C. Penguat Common-Gate (CG) untuk impedansi masukan rendah dan lebar pita</h3></summary>
  <p><strong>Catatan:</strong> Penyesuaian impedansi saluran transmisi RF 50 Ω memakai jaringan L/Pi tidak dibahas rinci.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memahami keuntungan topologi <em>common-gate</em> dalam meredam efek kapasitansi Miller pada frekuensi menengah-tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Sinyal masuk ke source, keluar di drain, gate di-AC-ground</li>
<li>Impedansi masukan rendah: R_in ≈ 1 / g_m</li>
<li>Tidak ada pembalikan fasa dan tidak ada pengalian Miller pada C_gd</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada konfigurasi <em>common-gate</em>, elektroda gerbang berperan sebagai perisai elektrostatik AC antara masukan (source) dan keluaran (drain). Kapasitansi C_gd hanya membebani simpul keluaran tanpa terkalikan faktor (1+|A_v|).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Kunci tegangan gate ke AC ground memakai kapasitor bypass C_G.</li><li>Masukkan sinyal AC melalui kapasitor kopling ke source.</li><li>Hitung R_in ≈ 1 / g_m || R_S.</li><li>Hitung penguatan tegangan A_v = +g_m * (R_D || r_o || R_L).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat CG memakai 2N5457 dengan g_m = 2,5 mS dan R_D = 2,2 kΩ (tanpa beban eksternal, r_o diabaikan). Hitung R_in pendekatan dan A_v. [Jawaban: R_in ≈ 1 / 2,5 mS = 400 Ω; A_v = +2,5 mS × 2,2 kΩ = +5,5 V/V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Penyesuaian impedansi saluran transmisi RF 50 Ω memakai jaringan L/Pi tidak dibahas rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Kontras langsung terhadap efek Miller CS dari Subbab 13.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan <em>common-gate</em> secara langsung untuk membaca sensor pH atau piezoelektrik berimpedansi megaohm.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan kapasitor kopling (C_in, C_out) dan bypass source (C_S)</h3></summary>
  <p><strong>Catatan:</strong> Desain filter audio aktif berorde tinggi berada di luar lingkup bab ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan nilai kapasitor AC untuk mencapai frekuensi potong bawah f_L yang diinginkan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kutub masukan: f_L1 = 1 / (2·pi·(R_sig + R_in)·C_in)</li>
<li>Kutub keluaran: f_L2 = 1 / (2·pi·(R_out + R_L)·C_out)</li>
<li>Kutub dominan bypass source: f_L3 = 1 / (2·pi·(R_S || 1/g_m)·C_S)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena impedansi masukan R_G FET sangat besar (orde ratusan kΩ hingga 1 MΩ), ukuran kapasitor kopling masukan C_in bisa jauh lebih kecil dibandingkan penguat BJT. Namun, kapasitor bypass source C_S tetap harus besar karena melihat resistansi rendah 1/g_m.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tetapkan target frekuensi potong bawah f_L (mis. 20 Hz untuk audio).</li><li>Hitung C_in memakai R_G yang dipakai.</li><li>Hitung C_out memakai R_D + R_L.</li><li>Hitung C_S memakai R_eq = R_S || (1 / g_m) agar respon rendah tidak terpotong.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Penguat CS dengan R_G = 1 MΩ, R_S = 1,5 kΩ, dan g_m = 2,0 mS menargetkan f_L = 20 Hz. Hitung nilai minimum C_in dan C_S. [Jawaban: C_in &gt;= 1/(2π×1 MΩ×20) ≈ 8,0 nF (pilih 10 nF); R_eq = 1,5 kΩ || 500 Ω = 375 Ω, C_S &gt;= 1/(2π×375×20) ≈ 21,2 µF (pilih 22–47 µF).]</p>

  <h4>Batas Cakupan</h4>
  <p>Desain filter audio aktif berorde tinggi berada di luar lingkup bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjamin respon frekuensi penuh untuk tahap bias Bab 6.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang C_S = 100 nF karena menyamakannya dengan C_in sehingga penguatan frekuensi rendah (bass) hilang.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan penguat linier vs sakelar: mengapa bias harus berubah total</h3></summary>
  <p><strong>Catatan:</strong> Penguat daya kelas D PWM dibahas pada rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merangkum perbedaan mendasar antara menempatkan FET di daerah saturasi (penguat) versus <em>triode</em>/<em>cutoff</em> (sakelar).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penguat: saturasi (<em>pinch-off</em>), V_DS &gt; V_ov, disipasi P_D kontinu</li>
<li>Sakelar: <em>cutoff</em> (OFF) atau <em>triode</em> dalam (ON, V_DS &lt;&lt; V_ov)</li>
<li>Trade-off linearitas distorsi vs efisiensi daya</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan terbesar pemula adalah mencampuradukkan konsep operasi penguat dan sakelar. Pada penguat, FET secara sengaja ditahan di tengah daerah aktif sehingga membuang daya kontinu. Pada sakelar, FET melompati daerah aktif secepat mungkin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi apakah fungsi rangkaian menyalin bentuk gelombang analog atau memutus daya.</li><li>Untuk penguat: jaga V_DS &gt;= V_ov + margin ayun sinyal.</li><li>Untuk sakelar: jaga V_GS = 0 (OFF) atau V_GS &gt;&gt; V_th agar V_DS &lt;&lt; V_ov (ON).</li><li>Verifikasi disipasi daya sesuai mode yang dipilih.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 2N7000 pada catu 12 V melewatkan arus 50 mA. Bandingkan daya disipasi bila bekerja sebagai penguat titik tengah (V_DS = 6 V) vs sakelar ON penuh (R_DS(on) = 5 Ω). [Jawaban: Mode penguat P = 6 × 0,05 = 300 mW; mode sakelar P = 0,05^2 × 5 = 12,5 mW (24× lebih dingin).]</p>

  <h4>Batas Cakupan</h4>
  <p>Penguat daya kelas D PWM dibahas pada rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi ringkasan konseptual penguat sebelum analisis parameter sinyal kecil Bab 16.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan bias resistor gerbang pembagi tegangan pada sakelar beban sehingga FET terjebak setengah ON dan terbakar.</p>

  </details>

</details>


<details>
<summary><h2>Bab 16: Transkonduktansi (g_m / g_fs), Impedansi Keluaran (r_o), dan Model Hibrida-Pi FET</h2></summary>

<p><strong>Catatan:</strong> Bab ini mengintegrasikan parameter dinamis sinyal kecil FET ke dalam rangkaian ekivalen hibrida-pi, termasuk analisis parameter <em>datasheet</em> g_fs, g_os, serta perbandingannya terhadap model BJT.</p>


  <details>
  <summary><h3>A. Diagram rangkaian ekivalen hibrida-pi FET frekuensi rendah dan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Model frekuensi gelombang mikro berbasis parameter-S berada di luar lingkup buku ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Membangun model sinyal kecil FET yang memuat sumber arus terkendali g_m·v_gs, r_o, C_gs, dan C_gd.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rangkaian terbuka pada gerbang di frekuensi rendah (r_pi tak terhingga)</li>
<li>Sumber arus v_gs * g_m paralel dengan r_o = 1 / g_os</li>
<li>Penambahan C_gs dan C_gd untuk frekuensi menengah-tinggi</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Model hibrida-pi FET jauh lebih sederhana daripada BJT di frekuensi rendah karena ketiadaan resistansi basis-emitor r_pi. Arus gerbang AC hanya muncul ketika frekuensi cukup tinggi sehingga reaktansi C_gs dan C_gd menjadi kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Matikan semua sumber DC (V_DD -&gt; AC ground) dan hubung-singkatkan kapasitor besar.</li><li>Ganti transistor dengan model hibrida-pi (gerbang terbuka, sumber g_m·v_gs || r_o).</li><li>Tuliskan persamaan KCL pada simpul drain dan source.</li><li>Selesaikan rasio v_out / v_in untuk memperoleh A_v.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung impedansi masukan AC gerbang JFET 2N5457 (C_iss = 4,5 pF) pada frekuensi 1 kHz dibanding pada 10 MHz (abaikan Miller). [Jawaban: Pada 1 kHz, X_C = 1/(2π×1000×4,5 pF) ≈ 35,4 MΩ; pada 10 MHz, X_C turun tajam menjadi ≈ 3,54 kΩ.]</p>

  <h4>Batas Cakupan</h4>
  <p>Model frekuensi gelombang mikro berbasis parameter-S berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi perangkat analisis formal bagi seluruh topologi Bab 15.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan r_pi = beta/g_m ke dalam skematik model sinyal kecil FET.</p>

  </details>

  <details>
  <summary><h3>B. Konversi satuan transkonduktansi: S, mS, µS, dan mho (µmho)</h3></summary>
  <p><strong>Catatan:</strong> Tidak mencakup tabel konversi parameter-Y penuh empat terminal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyeragamkan pembacaan parameter g_fs/g_os dari <em>datasheet</em> lama dan baru agar bebas kesalahan faktor 1000.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>1 mho = 1 S (siemens); 1 µmho = 1 µS</li>
<li>2N5457: g_fs = 1000–5000 µmho (= 1,0–5,0 mS)</li>
<li>BSS138: g_FS = 0,12 S min (0,5 S typ = 500 mS)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lembar data lama seperti 2N5457 masih memakai satuan µmho, sedangkan lembar data modern seperti BSS138 dan 2N7000 memakai S (siemens) atau mS. Salah mengonversi faktor 1000 merusak seluruh perhitungan penguatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Identifikasi awalan satuan pada tabel <em>datasheet</em> (S, mS, µS, atau µmho).</li><li>Konversi semua nilai ke siemens (S) atau milisiemens (mS).</li><li>Periksa konsistensi dimensi: g_m (mS) × R (kΩ) = satuan tak berdimensi (V/V).</li><li>Verifikasi ulang orde besaran hasil penguatan tegangan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan g_fs maksimum 2N5457 sebesar 5000 µmho dan g_os maksimum 50 µmho ke satuan mS dan µS, lalu hitung rasio penguatan intrinsik g_fs / g_os. [Jawaban: g_fs = 5,0 mS, g_os = 50 µS (0,05 mS); penguatan intrinsik g_fs/g_os = 100 V/V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup tabel konversi parameter-Y penuh empat terminal.</p>

  <h4>Keterkaitan</h4>
  <p>Menghindari kesalahan satuan paling umum saat membaca <em>datasheet</em> lama dan baru.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan 1000 µmho dengan 1 kΩ lalu mendapat hasil 1.000.000 V/V karena lupa faktor 10^-6.</p>

  </details>

  <details>
  <summary><h3>C. Penguatan tegangan intrinsik maksimum (A_v0 = g_m · r_o)</h3></summary>
  <p><strong>Catatan:</strong> Desain penguat <em>cascode</em> komplementer dibahas di rumpun Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menentukan batas atas teoritis penguatan tegangan satu transistor FET dengan beban sumber arus ideal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Definisi penguatan intrinsik A_v0 = g_m * r_o = g_fs / g_os</li>
<li>Batas 2N5457: 1000/10 = 100 hingga 5000/50 = 100 (tipikal ~50–100)</li>
<li>Perbandingan dengan penguatan intrinsik BJT (~1000–3000)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun dengan beban ideal berimpedansi tak terhingga, penguatan satu tahap FET dibatasi oleh resistansi keluarannya sendiri r_o. Karena nilai A_v0 FET relatif moderat, perancang sering menggabungkan beberapa tahap atau memakai konfigurasi <em>cascode</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan g_m dan r_o pada titik bias yang sama.</li><li>Hitung A_v0 = g_m * r_o.</li><li>Evaluasi apakah target penguatan tahap berada di bawah 0,5 × A_v0.</li><li>Jika lebih tinggi, bagi penguatan menjadi dua tahap terpisah.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tahap penguat MOSFET menggunakan BSS138 dengan g_m = 120 mS dan diasumsikan r_o = 500 Ω. Hitung batas penguatan tegangan intrinsik maksimumnya. [Jawaban: A_v0 = 0,12 S × 500 Ω = 60 V/V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Desain penguat <em>cascode</em> komplementer dibahas di rumpun Elektronika Analog dan Penguat.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis r_o dari Subbab 5.C dan 9.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Berusaha memeras penguatan 500× dari satu tahap JFET 2N5457 tunggal.</p>

  </details>

  <details>
  <summary><h3>D. Ketergantungan g_fs terhadap arus drain dan tegangan V_DS</h3></summary>
  <p><strong>Catatan:</strong> Pada arus sangat kecil (<em>subthreshold</em> MOSFET), hubungan berubah menjadi g_m ∝ I_D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyesuaikan nilai g_fs dari kondisi uji <em>datasheet</em> (V_GS = 0) ke arus bias operasi sebenarnya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pada JFET: g_m ∝ sqrt(I_D)</li>
<li>Pada MOSFET (saturasi): g_m ∝ sqrt(I_D) pada L tetap</li>
<li>Peringatan saat membandingkan g_fs antar-<em>datasheet</em> yang arus ujinya berbeda</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perhitungan penguatan akan meleset bila menggunakan nilai g_fs <em>datasheet</em> yang diukur pada I_D = 200 mA untuk rangkaian bias I_D = 2 mA. Skala akar kuadrat memberi estimasi cepat yang jauh lebih realistis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat kondisi uji I_D(test) pada kolom g_fs <em>datasheet</em>.</li><li>Hitung rasio arus I_D(bias) / I_D(test).</li><li>Kalikan g_fs(test) dengan sqrt(I_D(bias) / I_D(test)).</li><li>Periksa apakah kurva g_fs vs I_D di <em>datasheet</em> mendukung estimasi tersebut.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 2N5457 memiliki g_fs = 3,0 mS pada I_DSS = 3,0 mA. Berapa perkiraan nilai g_m bila transistor dibias hanya pada I_D = 0,75 mA? [Jawaban: g_m = 3,0 mS × sqrt(0,75 / 3,0) = 3,0 × 0,5 = 1,5 mS.]</p>

  <h4>Batas Cakupan</h4>
  <p>Pada arus sangat kecil (<em>subthreshold</em> MOSFET), hubungan berubah menjadi g_m ∝ I_D.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan persamaan analitik Bab 4 dan 9 dengan data pengujian nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan angka g_fs = 320 mS milik 2N7000 (@ 200 mA) ke dalam simulasi penguat berarus 1 mA.</p>

  </details>

  <details>
  <summary><h3>E. Parameter model SPICE Level-1 untuk JFET dan MOSFET sinyal kecil</h3></summary>
  <p><strong>Catatan:</strong> Model BSIM/EKV mendalam untuk desain IC CMOS berada di luar cakupan buku diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan langsung angka <em>datasheet</em> ke parameter dasar simulasi SPICE agar verifikasi rangkaian akurat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>JFET: VTO (= V_GS(off)), BETA (= I_DSS/VTO^2), LAMBDA (= g_os/I_DSS)</li>
<li>MOSFET Level-1: VTO (= V_th), KP, LAMBDA, CGSO, CGDO</li>
<li>Validasi hasil simulasi terhadap perhitungan tangan</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sebelum merakit PCB, simulasi SPICE mempercepat pengecekan titik Q dan efek kapasitansi. Pemetaan tepat dari parameter <em>datasheet</em> mencegah hasil simulasi yang berbeda jauh dari perangkat keras nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk JFET: setel VTO = V_GS(off) dan BETA = I_DSS / V_GS(off)^2.</li><li>Untuk MOSFET: setel VTO = V_th dan hitung k_n dari satu titik arus saturasi.</li><li>Masukkan kapasitansi parasit C_gs/C_gd dari C_iss/C_rss.</li><li>Jalankan uji .OP dan bandingkan I_D serta V_DS dengan hitungan tangan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung parameter model SPICE JFET (VTO dan BETA) untuk sampel 2N5457 dengan I_DSS = 3,0 mA dan V_GS(off) = -3,0 V. [Jawaban: VTO = -3,0 V; BETA = 3,0×10^-3 / (-3,0)^2 = 3,33×10^-4 A/V^2 (0,333 mA/V^2).]</p>

  <h4>Batas Cakupan</h4>
  <p>Model BSIM/EKV mendalam untuk desain IC CMOS berada di luar cakupan buku diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Menjembatani teori model ke praktik verifikasi laboratorium di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai model 'NMOS' ideal bawaan SPICE tanpa VTO/R_DS(on) sehingga arus simulasi melonjak tak realistis.</p>

  </details>

</details>


<details>
<summary><h2>Bab 17: JFET sebagai Sakelar Analog, Resistor Terkendali Tegangan, dan Sumber Arus</h2></summary>

<p><strong>Catatan:</strong> Bab ini menggali tiga aplikasi klasik JFET di luar penguat linier biasa: sakelar/<em>multiplexer</em> analog dua arah, resistor terkendali tegangan (VCR) dengan umpan balik linearisasi, dan limiter arus.</p>


  <details>
  <summary><h3>A. JFET sebagai sakelar analog seri dan shunt (chopper / mute audio)</h3></summary>
  <p><strong>Catatan:</strong> Sakelar analog IC CMOS terintegrasi (seperti seri DG/CD4066) berada di luar lingkup buku ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang pemutus sinyal AC berimpedansi menengah memakai J177 tanpa lonjakan DC (pop/click).</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Topologi shunt <em>mute</em>: JFET menarik jalur sinyal ke ground melalui resistor seri</li>
<li>Topologi seri: isolasi sinyal langsung dengan r_DS(on) rendah</li>
<li>Pembagian tegangan atenuasi saat OFF menggunakan C_gd dan R_load</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena JFET tidak memiliki tegangan offset ambang seperti sambungan PN dioda atau V_CE(sat) BJT, J177 mampu menghantarkan maupun meredam sinyal AC kecil di sekitar 0 V secara mulus tanpa distorsi <em>crossover</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk <em>mute</em> shunt: pasang resistor seri R_1 (mis. 10 kΩ–47 kΩ) sebelum JFET.</li><li>Tentukan redaman OFF/ON = 20·log10(r_DS(on) / (R_1 + r_DS(on))).</li><li>Atur bias gerbang antara 0 V (<em>mute</em> ON) dan &gt; V_GS(off,max) (<em>mute</em> OFF).</li><li>Tambahkan RC perlambat transisi gerbang agar bunyi 'pop' hilang.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rangkaian <em>mute</em> audio shunt menggunakan R_1 = 22 kΩ dan J177 (r_DS(on) maks 300 Ω). Hitung besar redaman sinyal saat rangkaian <em>mute</em> diaktifkan. [Jawaban: Atenuasi = 300 / (22000 + 300) ≈ 0,01345, atau 20·log10(0,01345) ≈ -37,4 dB.]</p>

  <h4>Batas Cakupan</h4>
  <p>Sakelar analog IC CMOS terintegrasi (seperti seri DG/CD4066) berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan sifat simetris J177 dari Subbab 3.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan sinyal audio melebihi ambang V_GS(off) saat <em>mute</em> OFF sehingga puncak sinyal menyalakan kanal sesaat.</p>

  </details>

  <details>
  <summary><h3>B. Resistor terkendali tegangan (VCR) dan teknik linearisasi umpan balik</h3></summary>
  <p><strong>Catatan:</strong> Rangkaian AGC radio/audio lengkap memakai detektor puncak dibahas terpisah di buku analog.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menekan distorsi harmonik orde kedua ketika JFET digunakan sebagai pengatur penguatan (AGC) atau filter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Ketidaklinieran suku V_DS^2 pada daerah <em>triode</em></li>
<li>Linearisasi klasik: umpan balik 50% V_DS ke gate melalui dua resistor sama besar</li>
<li>Rentang sinyal linier meningkat dari ~0,1 V menjadi ~1 V</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di daerah <em>triode</em>, resistansi kanal JFET dipengaruhi tidak hanya oleh V_GS tetapi juga oleh V_DS. Dengan menyumpankan tepat separuh tegangan drain (0,5·V_DS) kembali ke gerbang, suku kuadratik V_DS^2 saling meniadakan secara matematis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang resistor identik R_A = R_B (mis. 100 kΩ) dari drain ke gate dan dari gate ke kontrol V_C.</li><li>Pastikan V_C &lt;= 0 V (kanal-N) atau V_C &gt;= 0 V (kanal-P) tetap menjaga bias balik.</li><li>Ukur batas tegangan sinyal V_DS agar V_G tidak melampaui 0,5 V maju.</li><li>Amati penurunan THD memakai osiloskop atau analisis FFT.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada JFET kanal-N berumpan balik linearisasi (R_A = R_B = 100 kΩ), tegangan kendali V_C = -2,0 V dan sinyal drain saat ini V_D = +0,8 V (source di 0 V). Berapa tegangan efektif di gate V_G? [Jawaban: V_G = (V_C + V_D) / 2 = (-2,0 + 0,8) / 2 = -0,6 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Rangkaian AGC radio/audio lengkap memakai detektor puncak dibahas terpisah di buku analog.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas rumus ohmik Subbab 5.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai resistor R_A dan R_B yang tidak sama besar sehingga kompensasi distorsi menjadi tidak efektif.</p>

  </details>

  <details>
  <summary><h3>C. Injeksi muatan (charge injection) dan lonjakan transien switching</h3></summary>
  <p><strong>Catatan:</strong> Teknik dummy switch kompensasi IC berada di luar cakupan perangkat diskrit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengevaluasi gangguan tegangan kecil yang masuk ke jalur sinyal akibat kapasitansi gate-drain saat gerbang beralih.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Mekanisme Q_inj = C_gd * ΔV_GS</li>
<li>Lonjakan tegangan pada kapasitor beban ΔV = Q_inj / C_L</li>
<li>Pengurangan gangguan dengan memperlambat dV/dt gerbang atau memperbesar C_L</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap kali gerbang JFET berpindah cepat dari 0 V ke +5 V (atau sebaliknya), pulsa muatan mengalir lewat kapasitansi C_gd/C_gs langsung ke jalur sinyal. Pada rangkaian <em>sample-and-hold</em> atau audio sensitif, ini muncul sebagai kesalahan offset atau bunyi klik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Estimasikan C_gd (~1,5–3 pF pada 2N5457/JFET sinyal kecil).</li><li>Hitung lonjakan tegangan ΔV = (C_gd * ΔV_GS) / C_L.</li><li>Naikkan kapasitor hold C_L atau gunakan resistor seri kecil di gerbang untuk melandaikan tepi.</li><li>Pastikan sinyal kendali tidak berayun jauh melebihi V_GS(off,max).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada kapasitor hold C_L = 1 nF, sebuah sakelar JFET (C_gd = 2 pF) digerakkan oleh sinyal kontrol ΔV_GS = 5 V. Hitung perkiraan kesalahan tegangan (<em>pedestal error</em>) akibat injeksi muatan. [Jawaban: ΔV = (2 pF × 5 V) / 1 nF = 10 mV.]</p>

  <h4>Batas Cakupan</h4>
  <p>Teknik dummy switch kompensasi IC berada di luar cakupan perangkat diskrit.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis kebocoran <em>sample-and-hold</em> dari Subbab 3.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggerakkan sakelar J177 dengan pulsa 15 V ketika hanya butuh 4 V untuk OFF sehingga lonjakan klik makin besar.</p>

  </details>

  <details>
  <summary><h3>D. JFET sebagai pembatas arus sinyal kecil dan proteksi input</h3></summary>
  <p><strong>Catatan:</strong> Proteksi arus lebih utama pada suplai AC/DC daya tinggi memakai sekering/eFuse di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan daerah saturasi JFET V_GS = 0 untuk membatasi arus lonjakan kecil tanpa sekering.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arus dibatasi maksimal pada I_DSS saat beban hubung singkat</li>
<li>Impedansi seri normal di daerah ohmik: r_DS(0) = 1 / g_m0</li>
<li>Perbedaan dari resistor seri murni (jatuh tegangan lebih rendah sebelum batas)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika arus beban masih di bawah I_DSS, JFET tetap berada di daerah <em>triode</em> dengan resistansi kecil. Begitu terjadi gangguan arus lebih, JFET memasuki saturasi dan secara otomatis membatasi arus pada I_DSS sambil menahan kelebihan tegangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih perangkat dengan I_DSS sesuai batas arus aman beban.</li><li>Pastikan V_DG maksimum &gt; tegangan lonjakan gangguan maksimum.</li><li>Hitung daya sesaat P_D = V_fault * I_DSS dan batas waktu durasinya.</li><li>Uji apakah resistansi r_DS(0) mengganggu ketepatan bacaan sensor.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah 2N5457 (I_DSS maks 5,0 mA, V_DG maks 25 V) dipakai sebagai pembatas arus jalur input 12 V. Hitung daya disipasi terburuk saat jalur keluaran terhubung singkat ke ground. [Jawaban: P_fault = 12 V × 5,0 mA = 60 mW (jauh di bawah batas 625 mW, aman kontinu).]</p>

  <h4>Batas Cakupan</h4>
  <p>Proteksi arus lebih utama pada suplai AC/DC daya tinggi memakai sekering/eFuse di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Memperluas aplikasi sumber arus Subbab 6.C ke fungsi proteksi input.</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai 2N5457 pada jalur 48 V tanpa penjepit TVS sehingga tegangan gangguan melebihi V_DG 25 V.</p>

  </details>

  <details>
  <summary><h3>E. Kombinasi JFET dan op-amp sebagai input penguat impedansi ultra-tinggi</h3></summary>
  <p><strong>Catatan:</strong> Teori derau arus/tegangan op-amp dibahas pada rumpun Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Mengenali peran historis dan praktis JFET di depan op-amp biasa untuk membaca sensor berimpedansi gigaohm.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Pengurangan arus bias masukan dari orde nA/µA menjadi pA</li>
<li>Konfigurasi <em>bootstrap</em> <em>source follower</em> untuk memperkecil kapasitansi efektif</li>
<li>Pentingnya menjaga tata letak jalur PCB bersih (<em>guard ring</em>)</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun banyak op-amp modern berinput JFET/CMOS sudah tersedia, menambahkan tahap buffer JFET diskrit di depan masih umum dilakukan untuk melindungi op-amp terhadap tegangan masukan tinggi atau meminimalkan arus bocor di dekat sensor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pastikan bias gerbang JFET hanya memakai I_GSS suhu rendah.</li><li>Pasang <em>guard ring</em> di sekitar pin gate pada tegangan setara source.</li><li>Bersihkan residu fluks solder agar resistansi permukaan PCB tetap &gt;10 GΩ.</li><li>Uji offset tegangan akibat perbedaan V_GS sebelum dikalibrasi.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sensor piezoelektrik dengan resistansi internal 100 MΩ terhubung ke buffer JFET 2N5457 (I_GSS = 1,0 nA). Berapa tegangan offset DC yang timbul akibat arus bocor gerbang melewati resistansi sensor? [Jawaban: V_err = 1,0 nA × 100 MΩ = 0,1 V (100 mV).]</p>

  <h4>Batas Cakupan</h4>
  <p>Teori derau arus/tegangan op-amp dibahas pada rumpun Elektronika Analog dan Penguat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembahasan tata letak kebersihan PCB di Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyentuh area PCB input JFET dengan tangan telanjang setelah menyolder sehingga kelembapan kulit memicu kebocoran megaohm.</p>

  </details>

</details>


<details>
<summary><h2>Bab 18: Pembacaan Datasheet Sinyal Kecil: Batas Maksimum, Termal, dan Derating</h2></summary>

<p><strong>Catatan:</strong> Bab ini melatih pembacaan kritis setiap baris tabel <em>datasheet</em> semikonduktor, membedakan <em>Absolute Maximum Ratings</em> dari kondisi kerja normal, serta menghitung suhu sambungan T_J dan <em>derating</em> daya.</p>


  <details>
  <summary><h3>A. Absolute Maximum Ratings vs kondisi uji karakteristik elektrik</h3></summary>
  <p><strong>Catatan:</strong> Kualifikasi keandalan AEC-Q101 otomotif dibahas sebagai catatan tambahan, bukan standar desain utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memisahkan angka batas kerusakan fisik dari angka performa nominal yang dapat dijamin.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Arti klausul stres melampaui <em>Absolute Maximum Ratings</em></li>
<li>Mengapa nilai tipikal tidak boleh dijadikan patokan produksi</li>
<li>Aturan margin desain 20%–30% untuk tegangan dan arus</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Nilai pada tabel <em>Absolute Maximum Ratings</em> bukanlah target operasi kontinu, melainkan ambang ketahanan fisik sebelum keandalan menurun atau komponen rusak. Perancang wajib selalu menggunakan kolom <em>Electrical Characteristics</em> dan menerapkan margin keamanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pisahkan pembacaan batas tegangan/arus maksimum dari tabel performa normal.</li><li>Terapkan margin tegangan minimal 20% (mis. maks 48 V untuk part 60 V).</li><li>Gunakan angka min/max untuk menjamin desain kasus terburuk.</li><li>Catat suhu acuan (T_A vs T_C) pada setiap baris peringkat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Datasheet</em> BSS84 mencantumkan V_DSS = -50 V dan I_D = -0,13 A kontinu. Dengan margin keamanan desain 25%, berapa tegangan rel dan arus kontinu maksimum yang disarankan? [Jawaban: V_op &lt;= 50 × 0,75 = 37,5 V; I_op &lt;= 0,13 × 0,75 = 0,0975 A (~98 mA).]</p>

  <h4>Batas Cakupan</h4>
  <p>Kualifikasi keandalan AEC-Q101 otomotif dibahas sebagai catatan tambahan, bukan standar desain utama.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi pedoman wajib pada setiap tahap perancangan di buku ini.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang sakelar 58 V menggunakan 2N7000 (60 V) tanpa margin untuk lonjakan transien catu.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan resistansi termal R_thetaJA dan suhu sambungan T_J</h3></summary>
  <p><strong>Catatan:</strong> Pendinginan paksa heatsink atau thermal vias untuk kemasan daya tinggi dibahas di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memprediksi suhu internal chip silikon dari daya disipasi aktual dan resistansi termal kemasan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus T_J = T_A + P_D * R_thetaJA</li>
<li>R_thetaJA kemasan <em>minimum pad</em>: BSS138/BSS84 = 350 °C/W; 2N5457 = 200 °C/W</li>
<li>Batas T_J(max) = 150 °C pada seluruh perangkat acuan</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Semua rugi konduksi dan switching berubah menjadi panas di dalam die silikon. Karena kemasan SOT-23 dan TO-92 memiliki R_thetaJA yang sangat besar (200–350 °C/W), bahkan daya sekecil 0,2–0,3 W sudah mampu menaikkan suhu chip puluhan derajat Celsius.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung daya disipasi total P_D (konduksi + switching + bocor).</li><li>Ambil R_thetaJA dari <em>datasheet</em> sesuai ukuran pad tembaga PCB.</li><li>Hitung ΔT = P_D * R_thetaJA.</li><li>Pastikan T_J = T_A(max) + ΔT &lt;= 125 °C (menyisakan margin 25 °C dari batas 150 °C).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BSS138 (R_thetaJA = 350 °C/W pada <em>minimum pad</em>) membuang daya kontinu 180 mW di dalam kotak tertutup bersuhu T_A = 50 °C. Hitung suhu sambungan T_J perkiraan. [Jawaban: ΔT = 0,18 × 350 = 63 °C; T_J = 50 + 63 = 113 °C (masih aman di bawah 150 °C).]</p>

  <h4>Batas Cakupan</h4>
  <p>Pendinginan paksa heatsink atau thermal vias untuk kemasan daya tinggi dibahas di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Digunakan bersama kenaikan R_DS(on) panas dari Subbab 12.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai R_thetaJC (junction-to-case) tanpa heatsink seolah-olah sama dengan R_thetaJA.</p>

  </details>

  <details>
  <summary><h3>C. Kurva derating daya linier di atas suhu ruang 25 °C</h3></summary>
  <p><strong>Catatan:</strong> Metode analisis siklus daya intermiten pulsa berada di luar lingkup dasar bab ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung penurunan kapasitas daya maksimum ketika suhu lingkungan naik ke 60 °C, 85 °C, atau 100 °C.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Rumus P_D(T_A) = P_D(25°C) - <em>derating</em> * (T_A - 25 °C)</li>
<li>2N5457: 625 mW, derate 5,0 mW/°C</li>
<li>BSS84: 360 mW, derate 2,9 mW/°C; J177: 350 mW, derate 2,8 mW/°C</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya maksimum yang tercetak di halaman depan <em>datasheet</em> hampir selalu berlaku hanya pada T_A = 25 °C. Untuk setiap derajat kenaikan suhu udara sekitar di atas 25 °C, batas daya menyusut secara linier hingga menjadi nol tepat di T_J(max) = 150 °C.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Catat P_D(25°C) dan faktor <em>derating</em> (mW/°C).</li><li>Tentukan suhu lingkungan tertinggi di dalam selungkup T_A(max).</li><li>Hitung P_D(max,T_A) = P_D(25°C) - derate * (T_A - 25).</li><li>Pastikan daya aktual perangkat selalu di bawah nilai <em>derating</em> ini.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung daya disipasi maksimum yang diizinkan pada suhu lingkungan T_A = 75 °C untuk 2N5457 (625 mW, derate 5,0 mW/°C) dan BSS84 (360 mW, derate 2,9 mW/°C). [Jawaban: 2N5457 = 625 - 5,0×50 = 375 mW; BSS84 = 360 - 2,9×50 = 215 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p>Metode analisis siklus daya intermiten pulsa berada di luar lingkup dasar bab ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyelaraskan perhitungan daya bab sebelumnya dengan kondisi suhu industri nyata.</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang beban 300 mW pada BSS84 di ruang tertutup bersuhu 75 °C karena mengira batas 360 mW selalu berlaku.</p>

  </details>

  <details>
  <summary><h3>D. Iterasi termal tertutup antara rugi daya dan R_DS(on)(T_J)</h3></summary>
  <p><strong>Catatan:</strong> Simulasi termal CFD 3D kemasan PCB tidak dibahas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghitung titik keseimbangan suhu aktual saat kenaikan panas ikut menaikkan R_DS(on) MOSFET.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Lingkaran umpan balik positif lemah: T_J naik -&gt; R_DS(on) naik -&gt; P_D naik -&gt; T_J naik</li>
<li>Beda dengan BJT yang mengalami <em>thermal runaway</em> arus cepat</li>
<li>Metode iterasi 2–3 langkah sampai ΔT_J konvergen</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena R_DS(on) membesar saat panas, menghitung daya hanya menggunakan R_DS(on,25°C) cenderung meremehkan suhu akhir. Dua hingga tiga langkah iterasi sederhana cukup untuk menemukan suhu sambungan stabil yang akurat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Hitung P_0 = I_D^2 * R_DS(on,25°C) dan estimasi awal T_J1.</li><li>Perbarui R_DS(on) sesuai T_J1 dari grafik normalisasi <em>datasheet</em>.</li><li>Hitung ulang P_1 = I_D^2 * R_DS(on,T_J1) dan T_J2.</li><li>Ulangi hingga selisih T_J antar-iterasi &lt; 2 °C (bila T_J terus melampaui 150 °C, perangkat tidak stabil).</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah MOSFET SOT-23 (R_thetaJA = 350 °C/W) mengalirkan arus 0,15 A dengan R_DS(on,25°C) = 6,0 Ω pada T_A = 40 °C. Jika R_DS(on) naik 0,66% per °C di atas 25 °C, lakukan iterasi pertama dan kedua T_J. [Jawaban: P_0 = 0,0225 × 6 = 0,135 W, T_J1 = 40 + 47,3 = 87,3 °C. Faktor panas = 1 + 0,0066×62,3 = 1,41; R_1 = 8,47 Ω, P_1 = 0,191 W, T_J2 = 40 + 66,7 = 106,7 °C.]</p>

  <h4>Batas Cakupan</h4>
  <p>Simulasi termal CFD 3D kemasan PCB tidak dibahas.</p>

  <h4>Keterkaitan</h4>
  <p>Menutup lingkaran hubungan antara Bab 12 (R_DS(on) panas) dan Bab 18 (R_thetaJA).</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap rugi konduksi MOSFET konstan tanpa memperhatikan efek umpan balik kenaikan resistansi.</p>

  </details>

  <details>
  <summary><h3>E. Binning, status siklus hidup (EOL/NRND), dan substitusi komponen aman</h3></summary>
  <p><strong>Catatan:</strong> Strategi manajemen pengadaan BOM perusahaan tidak dibahas mendalam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari risiko rantai pasok saat memilih JFET lubang-tembus klasik yang mulai terbatas ketersediaannya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Transisi TO-92 ke SMD SOT-23 (mis. 2N5457 -&gt; MMBF5457, J177 -&gt; SST177)</li>
<li>Pengecekan status aktif vs <em>obsolete</em> pada situs pabrikan</li>
<li>Daftar periksa kesesuaian parameter saat mengganti part <em>second-source</em></li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Banyak JFET lubang-tembus klasik seperti 2N5457 memiliki varian <em>surface-mount</em> modern (MMBF5457) dengan parameter listrik hampir serupa namun kemasan dan daya disipasi berbeda. Memeriksa status siklus hidup mencegah kegagalan produksi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa status aktif/NRND/<em>obsolete</em> dari pabrikan utama.</li><li>Bandingkan pasangan TH vs SMD terutama nilai P_D dan R_thetaJA.</li><li>Pastikan V_th/V_GS(off), R_DS(on), V_DSS, dan pinout kompatibel.</li><li>Uji ulang prototipe menggunakan sampel komponen pengganti.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan daya disipasi maksimum P_D antara versi <em>through-hole</em> 2N5457 (TO-92) dan versi SMD MMBF5457 (SOT-23) dari <em>datasheet</em> yang sama. [Jawaban: 2N5457 memiliki P_D = 625 mW (derate 5,0 mW/°C), sedangkan MMBF5457 memiliki P_D = 350 mW (derate 2,8 mW/°C).]</p>

  <h4>Batas Cakupan</h4>
  <p>Strategi manajemen pengadaan BOM perusahaan tidak dibahas mendalam.</p>

  <h4>Keterkaitan</h4>
  <p>Menjadi checklist kelayakan sebelum beralih ke praktik perakitan dan uji Bab 19.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti 2N5457 langsung ke MMBF5457 di papan daya tinggi tanpa mengecek penurunan batas P_D dari 625 mW ke 350 mW.</p>

  </details>

</details>


<details>
<summary><h2>Bab 19: Proteksi ESD, Tata Letak PCB, dan Pengukuran Bangku Kerja FET</h2></summary>

<p><strong>Catatan:</strong> Bab ini menyajikan prosedur praktis untuk melindungi gerbang oksida MOSFET yang sensitif, menata jalur PCB bebas <em>noise</em> dan bocor, serta menguji dan mendiagnosis kerusakan JFET/MOSFET menggunakan alat ukur standar.</p>


  <details>
  <summary><h3>A. Penanganan dan pencegahan kerusakan ESD pada gerbang MOSFET</h3></summary>
  <p><strong>Catatan:</strong> Desain ruangan bersih ESD skala pabrik manufaktur berada di luar lingkup buku ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan prosedur kerja aman saat menyolder dan menguji perangkat berimpedansi gerbang gigaohm.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Alasan oksida SiO2 tipis rentan tembus oleh tegangan statis tubuh (kV)</li>
<li>Pemasangan gelang antistatis, matras ESD, dan solder ber-ground</li>
<li>Klasifikasi HBM (mis. Class 0A pada BSS138 tanpa proteksi ESD tinggi)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi muatan statis tubuh sebesar beberapa ratus volt saja cukup untuk melubangi lapisan oksida gerbang MOSFET yang tak berproteksi ESD. Kerusakan dapat bersifat katastropik (hubung singkat G-S) maupun laten (arus bocor meningkat perlahan).</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Gunakan tali pergelangan tangan ESD yang terhubung ke ground melalui resistor 1 MΩ.</li><li>Simpan komponen di kantong konduktif/antistatis hingga saat pemasangan.</li><li>Hindari menyentuh langsung pin gate sebelum terpasang di papan.</li><li>Bila mungkin, pasang resistor <em>pull-down</em> R_pd di papan sebelum pemasangan MOSFET.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p><em>Datasheet</em> BSS138 menyebut rating HBM Class 0A (sangat sensitif ESD, di bawah 250 V). Jika energi kapasitor tubuh manusia C_HBM = 100 pF termuat tegangan statis 2 kV, berapa energi muatan yang dilepaskan ke gerbang? [Jawaban: E = 0,5 × 100 pF × (2000)^2 = 0,2 mJ (cukup merusak oksida tipis).]</p>

  <h4>Batas Cakupan</h4>
  <p>Desain ruangan bersih ESD skala pabrik manufaktur berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menjelaskan dampak praktis struktur oksida Bab 7 dan proteksi LND150 Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Membawa MOSFET BSS138 lepas di dalam plastik biasa atau busa non-konduktif.</p>

  </details>

  <details>
  <summary><h3>B. Penempatan resistor pull-down, seri gerbang, dan pad tembaga termal SOT-23</h3></summary>
  <p><strong>Catatan:</strong> Desain PCB multi-lapis arus besar (&gt;10 A) dan thermal via array berada di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menata tata letak PCB sinyal kecil untuk stabilitas pensaklaran dan pendinginan optimal.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Menempatkan R_G sedekat mungkin dengan pin gate</li>
<li>Menempatkan R_pd langsung antara G dan S pada PCB</li>
<li>Memperluas area tembaga pad drain untuk membantu pelepasan panas SOT-23</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada paket SMD SOT-23, sebagian besar panas keluar melalui kaki drain yang menempel pada bidang tembaga PCB. Memperluas jalur tembaga drain secara wajar dapat menurunkan R_thetaJA dibanding <em>minimum pad</em> standar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tarik jalur gate sependek mungkin untuk meminimalkan induktansi parasit.</li><li>Letakkan resistor R_G tepat di samping pin gate.</li><li>Perluas <em>copper pour</em> pada pad drain bila daya kontinu &gt; 100 mW.</li><li>Pisahkan jalur sinyal analog impedansi tinggi dari jalur switching cepat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika memperluas pad tembaga drain pada BSS138 menurunkan R_thetaJA dari 350 °C/W menjadi 250 °C/W, berapa tambahan batas daya aman maksimum pada kenaikan suhu ΔT = 80 °C? [Jawaban: Dari 80/350 = 229 mW naik menjadi 80/250 = 320 mW (+91 mW).]</p>

  <h4>Batas Cakupan</h4>
  <p>Desain PCB multi-lapis arus besar (&gt;10 A) dan thermal via array berada di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan hasil redaman parasit Bab 13 dan termal Bab 18.</p>

  <h4>Kesalahan umum</h4>
  <p>Meletakkan jalur switching 5 V digital sejajar rapat tepat di sebelah gerbang JFET penguat audio 1 MΩ.</p>

  </details>

  <details>
  <summary><h3>C. Uji cepat MOSFET dan JFET menggunakan mode dioda multimeter</h3></summary>
  <p><strong>Catatan:</strong> Uji parameter dinamis seperti Q_g dan t_on membutuhkan osiloskop dan catu pulsa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memeriksa kelayakan dasar komponen lepas dan mendeteksi hubung singkat G-S/D-S secara cepat.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Uji isolasi gate terhadap source dan drain (harus OL / terbuka)</li>
<li>Memicu dan mematikan gerbang enhancement MOSFET memakai tegangan probe dioda</li>
<li>Mengenali adanya dioda tubuh (0,5–0,8 V) pada MOSFET vs sambungan PN gerbang pada JFET</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mode dioda multimeter digital umumnya mengeluarkan 2,5–3,0 V, cukup untuk mengisi kapasitansi gerbang MOSFET ambang rendah sehingga dapat dipakai untuk uji fungsi ON/OFF sederhana tanpa catu daya eksternal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk MOSFET: ukur antara G–S dan G–D (harus OL pada kedua polaritas).</li><li>Ukur D–S (N-ch: probe merah di S, hitam di D terbaca ~0,5–0,8 V; balik terbaca OL).</li><li>Sentuh probe merah ke G (hitam di S) untuk mengisi gate, lalu pindah cepat ke D (harus konduksi ~0 V).</li><li>Korsletkan G–S dengan jari/kawat untuk mematikan kembali; untuk JFET, pastikan D–S konduksi kedua arah dan G–S/G–D terbaca seperti dioda.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat menguji 2N7000 dengan multimeter mode dioda, Anda mendapati bacaan 0,02 V (nyaris nol) antara pin G dan S pada kedua polaritas. Apa diagnosis kerusakan paling mungkin? [Jawaban: Tembus oksida gerbang (gate-source short) akibat ESD atau tegangan lebih V_GSS.]</p>

  <h4>Batas Cakupan</h4>
  <p>Uji parameter dinamis seperti Q_g dan t_on membutuhkan osiloskop dan catu pulsa.</p>

  <h4>Keterkaitan</h4>
  <p>Teknik diagnosis awal sebelum pengujian kuantitatif di subbab 19.D.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan MOSFET rusak karena tetap menyala terus saat diuji D-S, padahal muatan probe tadi masih tersimpan di gerbang.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran kurva transfer I_D–V_GS dan ekstraksi V_th di bangku kerja</h3></summary>
  <p><strong>Catatan:</strong> Metode sapuan otomatis memakai <em>curve tracer</em> atau Source Measure Unit (SMU) dibahas ringkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memetakan kurva nyata V_GS vs I_D secara akurat memakai dua catu daya laboratorium dan dua multimeter.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Setup uji sederhana dengan resistor pengaman seri R_D</li>
<li>Penetapan V_DS = V_GS untuk meniru kondisi uji V_th <em>datasheet</em></li>
<li>Pencatatan data langkah kecil 0,1 V di sekitar ambang nyala</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menghubungkan terminal gate dan drain bersama (atau menyapu V_GS terpisah pada V_DS konstan), mahasiswa atau teknisi dapat memverifikasi sendiri nilai V_GS(th) (MOSFET) atau V_GS(off) (JFET) sesuai tabel <em>datasheet</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Untuk uji V_th MOSFET: sambungkan G ke D, pasang resistor pembatas arus dan catu V_DS.</li><li>Naikkan tegangan hingga I_D mencapai tepat 1 mA (2N7000/BSS138) atau 250 µA (2N7002).</li><li>Catat tegangan V_GS sebagai nilai V_th terukur.</li><li>Bandingkan terhadap rentang min–max pabrikan.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengujian sampel 2N7002 dengan V_DS = V_GS, arus mencapai 250 µA tepat pada tegangan 1,85 V. Apakah sampel tersebut lolos spesifikasi <em>datasheet</em> (V_GS(th) = 1,0–2,5 V)? [Jawaban: Ya, lolos karena 1,85 V berada di dalam rentang 1,0 V hingga 2,5 V.]</p>

  <h4>Batas Cakupan</h4>
  <p>Metode sapuan otomatis memakai <em>curve tracer</em> atau Source Measure Unit (SMU) dibahas ringkas.</p>

  <h4>Keterkaitan</h4>
  <p>Menghubungkan definisi <em>datasheet</em> Bab 8 dengan bukti eksperimen langsung.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyapu V_GS tanpa resistor pembatas arus sehingga begitu melewati V_th arus melonjak dan membakar komponen.</p>

  </details>

  <details>
  <summary><h3>E. Teknik probing osiloskop untuk menangkap switching cepat dan ringing</h3></summary>
  <p><strong>Catatan:</strong> Penggunaan probe diferensial bertegangan tinggi (&gt;500 V) dibahas di rumpun Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menghindari kesalahan bacaan osilasi palsu akibat kabel ground buaya panjang pada probe osiloskop.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Penggunaan pegas ground pendek (<em>ground spring</em>) langsung di kaki source</li>
<li>Batas bandwidth dan pemilihan probe 10× berkapasitansi rendah</li>
<li>Mengamati waktu naik t_r, <em>overshoot</em> V_GS, dan <em>plateau Miller</em> kecil</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kabel ground buaya sepanjang 15 cm menambahkan induktansi ~150 nH yang beresonansi dengan kapasitansi probe dan menampilkan <em>ringing</em> palsu di layar. Probe 10× dengan <em>ground spring</em> wajib digunakan untuk memverifikasi sinyal switching nanodetik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang probe pada mode 10× dan kalibrasi kompensasi probe terlebih dahulu.</li><li>Ganti kabel jepit buaya dengan <em>ground spring</em> tepat ke titik source transistor.</li><li>Ukur V_GS dan V_DS secara bersamaan pada dua kanal berbeda.</li><li>Amati apakah puncak <em>overshoot</em> V_GS masih aman di dalam batas ±V_GSS.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pengamatan V_GS pada BSS138 menunjukkan <em>ringing</em> setinggi 10 V selama 5 ns meski tegangan drive hanya 5 V. Apakah itu merusak BSS138 (V_GSS ±20 V), dan langkah perbaikan apa yang perlu dilakukan? [Jawaban: Masih aman di bawah ±20 V, namun pastikan dulu dengan <em>ground spring</em> lalu tambahkan resistor seri R_G 47–100 Ω bila <em>ringing</em> tetap nyata.]</p>

  <h4>Batas Cakupan</h4>
  <p>Penggunaan probe diferensial bertegangan tinggi (&gt;500 V) dibahas di rumpun Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Melengkapi validasi desain peredaman osilasi Subbab 13.E.</p>

  <h4>Kesalahan umum</h4>
  <p>Menyambungkan ground probe osiloskop ke pin drain ketika mengukur V_DS sehingga terjadi hubung singkat melalui bumi listrik AC.</p>

  </details>

  <details>
  <summary><h3>F. Pola kegagalan umum FET di lapangan dan daftar periksa debugging</h3></summary>
  <p><strong>Catatan:</strong> Analisis forensik kegagalan dekapsulasi semikonduktor berada di luar lingkup buku ini.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyusun alur diagnosis sistematis saat rangkaian sakelar atau penguat FET tidak bekerja sesuai rancangan.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Gejala selalu ON (short D–S, gate mengambang, atau PMOS/NMOS tertukar)</li>
<li>Gejala tidak pernah ON (V_GS &lt; V_th, pinout TO-92 terbalik, atau <em>pull-down</em> terlalu kuat)</li>
<li>Gejala panas berlebih (beroperasi setengah ON di daerah linier)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir seluruh kegagalan rangkaian FET sinyal kecil di bangku kerja dapat dilacak ke lima penyebab utama: salah orientasi pin, kurangnya <em>overdrive</em> V_GS, hilangnya resistor <em>pull-down</em>/up, polaritas kanal terbalik, atau kerusakan ESD.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Periksa tegangan DC aktual langsung pada pin G, S, dan D relatif terhadap ground.</li><li>Hitung V_GS = V_G - V_S langsung dari angka terukur.</li><li>Bandingkan V_GS terhadap V_th(max) atau V_GS(off,max) dan V_DS terhadap batas saturasi.</li><li>Verifikasi kembali kesesuaian pinout kemasan PCB terhadap <em>datasheet</em>.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sakelar low-side 2N7000, saat input HIGH terukur V_G = 3,3 V, V_S = 0 V, tetapi V_D masih 8,5 V (beban 12 V, arus sangat kecil). Apa dua kemungkinan penyebab utama? [Jawaban: V_th sampel mendekati 3,0 V sehingga <em>overdrive</em> terlalu kecil, atau pin drain dan source tertukar/resistor seri beban salah nilai.]</p>

  <h4>Batas Cakupan</h4>
  <p>Analisis forensik kegagalan dekapsulasi semikonduktor berada di luar lingkup buku ini.</p>

  <h4>Keterkaitan</h4>
  <p>Menyiapkan pembaca untuk studi kasus terpadu di Bab 20.</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung mengganti transistor yang baru dibeli berulang kali tanpa terlebih dahulu mengukur V_GS dan memeriksa pinout.</p>

  </details>

</details>


<details>
<summary><h2>Bab 20: Studi Kasus Pemilihan dan Integrasi FET Sinyal Kecil (Switching vs Amplifier)</h2></summary>

<p><strong>Catatan:</strong> Bab penutup ini menyatukan seluruh konsep Buku 43 dalam enam studi kasus desain lengkap dari spesifikasi hingga pemilihan komponen, perhitungan margin, dan pemisahan tegas dari rumpun Elektronika Daya.</p>


  <details>
  <summary><h3>A. Studi Kasus 1: Antarmuka sensor 12 V dan relay mini dari MCU 3,3 V</h3></summary>
  <p><strong>Catatan:</strong> Pemasangan solenoid arus 1 A ke atas wajib dialihkan ke <em>power MOSFET</em> di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memilih antara BSS138, 2N7000, dan 2N7002 untuk sakelar sisi rendah arus 40 mA dengan margin suhu penuh.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Evaluasi V_th(max) terhadap logika 3,3 V</li>
<li>Perhitungan V_DS, rugi daya panas, dan dioda flyback</li>
<li>Penambahan <em>pull-down</em> 10 kΩ dan seri 100 Ω</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss138-d.pdf">onsemi BSS138 N-Channel Logic-Level Enhancement FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meskipun ketiga perangkat mampu menahan tegangan 50–60 V dan arus 40 mA, hanya perangkat <em>logic-level</em> dengan V_th(max) rendah seperti BSS138 yang menjamin <em>overdrive</em> memadai saat digerakkan langsung oleh MCU 3,3 V.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Bandingkan V_th(max): BSS138 (1,5 V), 2N7002 (2,5 V), 2N7000 (3,0 V).</li><li>Hitung <em>overdrive</em> minimum pada V_GS = 3,3 V.</li><li>Pilih BSS138 + dioda flyback 1N4148 di kumparan relay.</li><li>Hitung kenaikan T_J pada suhu lingkungan 60 °C.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan BSS138 (R_DS(on) maks 6,0 Ω @ 4,5 V; asumsi konservatif 8 Ω @ 3,3 V untuk kasus terburuk), hitung rugi daya saat mengalirkan arus relay 40 mA dan kenaikan suhu ΔT_J (R_thetaJA = 350 °C/W). [Jawaban: P = 0,04^2 × 8 = 12,8 mW; ΔT_J = 0,0128 × 350 ≈ 4,5 °C (sangat dingin dan aman).]</p>

  <h4>Batas Cakupan</h4>
  <p>Pemasangan solenoid arus 1 A ke atas wajib dialihkan ke <em>power MOSFET</em> di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 8, 12, 14, dan 18 ke satu keputusan BOM.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih 2N7000 untuk proyek massal 3,3 V karena hanya menguji satu unit kebetulan ber-V_th rendah.</p>

  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Pemutus daya sisi tinggi (high-side) modul telemetri 12 V</h3></summary>
  <p><strong>Catatan:</strong> <em>High-side switch</em> untuk motor DC atau heater arus besar dibahas di Elektronika Daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang sakelar pemutus daya sisi positif 60 mA yang dikendalikan sinyal enable 3,3 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kombinasi BSS84 (PMOS high-side) + BSS138 (driver NMOS)</li>
<li>Pembagi tegangan R_1 = R_2 = 10 kΩ agar V_GS BSS84 = -6 V</li>
<li>Verifikasi jatuh tegangan dan daya disipasi pada suhu 70 °C</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/bss84-d.pdf">onsemi BSS84 P-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk beban yang harus berbagi ground dengan papan utama pada rel 12 V, pasangan BSS84+BSS138 menyediakan pemutus daya kompak berbiaya rendah tanpa mengganggu pin 3,3 V mikrokontroler.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pasang BSS84 di jalur positif 12 V menuju beban.</li><li>Gunakan pembagi 10 kΩ/10 kΩ agar saat BSS138 ON, V_GS BSS84 = -6 V.</li><li>Hitung R_DS(on) panas BSS84 pada T_A = 70 °C (~14 Ω maks konservatif).</li><li>Verifikasi sisa tegangan modul dan arus diam saat OFF.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada arus modul 60 mA dan R_DS(on,hot) BSS84 = 14 Ω, hitung jatuh tegangan serta daya panas pada BSS84 dan daya pada masing-masing resistor pembagi 10 kΩ saat ON. [Jawaban: V_DS = 0,06 × 14 = 0,84 V; P_BSS84 = 0,06^2 × 14 = 50,4 mW; tiap resistor 10 kΩ membuang 6^2 / 10 kΩ = 3,6 mW.]</p>

  <h4>Batas Cakupan</h4>
  <p><em>High-side switch</em> untuk motor DC atau heater arus besar dibahas di Elektronika Daya.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 10.C, 12.B, dan 14.B.</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan arus diam pembagi resistor saat mode baterai tidur; bila kritis, naikkan nilai R_1 = R_2 menjadi 100 kΩ.</p>

  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Buffer audio instrumen berimpedansi tinggi dengan 2N5457</h3></summary>
  <p><strong>Catatan:</strong> Optimasi angka derau (NF) ultra-rendah dan distorsi THD studio dibahas di Elektronika Analog dan Penguat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Merancang tahap depan <em>source follower</em> impedansi 1 MΩ untuk pickup pasif pada catu tunggal 9 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li><em>Self-bias</em> dengan R_S = 5,6 kΩ dan R_G = 1 MΩ</li>
<li>Pemilihan kapasitor kopling masukan 22 nF dan keluaran 4,7 µF</li>
<li>Verifikasi titik Q agar sinyal ±1 V_p tidak terpotong</li>
<li>Sumber: <a href="https://www.mouser.com/datasheet/2/149/2N5459-888420.pdf">onsemi/Fairchild 2N5457/2N5458/2N5459 Datasheet (Process 55, N-Channel JFET)</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dengan BJT yang membutuhkan resistor bias puluhan kiloohm dan membebani pickup instrumen, 2N5457 dengan R_G = 1 MΩ mempertahankan kejernihan sinyal frekuensi tinggi tanpa meredam puncak resonansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Pilih konfigurasi <em>common-drain</em> (<em>source follower</em>) pada V_DD = 9 V.</li><li>Tetapkan R_G = 1 MΩ ke tegangan bias setengah catu (4,5 V) agar ayun simetris.</li><li>Pasang R_S = 5,6 kΩ (menghasilkan I_DQ ≈ 5,5 V / 5,6 kΩ ≈ 0,98 mA) dan cek I_DQ untuk unit tipikal.</li><li>Hitung frekuensi potong bawah masukan dan keluaran.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada buffer 2N5457 dengan R_G = 1 MΩ dan V_bias = 4,5 V (asumsi V_GS = -1,0 V) menggunakan R_S = 5,6 kΩ, berapa tegangan DC source, arus I_DQ (berdasarkan Hukum Ohm), dan ruang ayun ke rel 9 V? [Jawaban: V_S = 4,5 - (-1,0) = 5,5 V; I_DQ = 5,5 V / 5,6 kΩ ≈ 0,98 mA (≈ 1,0 mA, sesuai rentang I_DSS 2N5457); ruang ayun atas = 9 - 5,5 = 3,5 V (aman untuk ±1 V_p).]</p>

  <h4>Batas Cakupan</h4>
  <p>Optimasi angka derau (NF) ultra-rendah dan distorsi THD studio dibahas di Elektronika Analog dan Penguat.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Bab 4, 6, 15, dan 17.</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan R_G = 1 MΩ langsung ke ground 0 V pada catu tunggal 9 V sehingga ayun negatif sinyal langsung terpotong.</p>

  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Pembatas arus proteksi saluran 48 V memakai LND150</h3></summary>
  <p><strong>Catatan:</strong> Proteksi petir kelas industri penuh berada di rumpun Proteksi dan EMC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Memanfaatkan tegangan <em>breakdown</em> 500 V depletion MOSFET LND150 untuk melindungi input pengukuran tegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Dua LND150 seri berlawanan arah atau satu LND150 searah dengan resistor source R_S</li>
<li>Penyetelan batas arus ~1 mA dengan R_S ≈ 1 kΩ</li>
<li>Pengecekan disipasi daya dan jarak aman PCB</li>
<li>Sumber: <a href="https://www.mouser.com/ds/2/268/supertex_lnd150-1181133.pdf">Microchip/Supertex LND150 N-Channel Depletion-Mode DMOS FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika jalur input analog berpotensi terhubung singkat ke rel tegangan telekomunikasi 48 V atau lebih tinggi, LND150 membatasi arus ke tingkat aman miliampere sementara tetap mempertahankan resistansi seri wajar pada operasi normal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Setel arus batas di bawah I_DSS,max tetapi cukup untuk sinyal normal.</li><li>Verifikasi BV_DSX = 500 V jauh di atas tegangan gangguan 48 V.</li><li>Hitung daya disipasi saat gangguan kontinu.</li><li>Tambahkan TVS di sisi hilir untuk menjepit transien kilat.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika terjadi gangguan kontinu 48 V yang dibatasi LND150 pada arus 1,2 mA, hitung daya panas pada LND150 dan verifikasi terhadap batas kemasan TO-92 setelah <em>derating</em> suhu 60 °C (asumsi 500 mW). [Jawaban: P_fault = 48 V × 1,2 mA = 57,6 mW (sangat aman, hanya 11,5% dari batas 500 mW).]</p>

  <h4>Batas Cakupan</h4>
  <p>Proteksi petir kelas industri penuh berada di rumpun Proteksi dan EMC.</p>

  <h4>Keterkaitan</h4>
  <p>Menerapkan langsung desain Bab 11.</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih JFET 25 V untuk input saluran 48 V karena mengabaikan batas tegangan V_DG.</p>

  </details>

  <details>
  <summary><h3>E. Studi Kasus 5: Sakelar mute analog bilateral memakai J177</h3></summary>
  <p><strong>Catatan:</strong> Sakelar audio ber-THD &lt;-100 dB memakai IC analog switch khusus di luar lingkup buku.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menerapkan J177 pada pengalih sinyal audio ±1 V_p yang dikendalikan dari logika +5 V.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Syarat gate OFF: V_G &gt;= V_peak(+) + V_GS(off,max) = 1 + 2,25 = 3,25 V</li>
<li>Pengendalian langsung dengan logika +5 V (tanpa catu negatif)</li>
<li>Evaluasi redaman shunt dan injeksi muatan</li>
<li>Sumber: <a href="https://media.digikey.com/pdf/Data%20Sheets/Vishay%20Siliconix%20PDFs/J;SST174,175,176,177%20Series.pdf">Vishay Siliconix J/SST174/175/176/177 Series P-Channel JFET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>J177 menjadi pilihan unggulan untuk sakelar sinyal AC berlevel ±1 V pada sistem yang hanya memiliki rel logika +5 V. Tegangan 5 V sudah memberi margin aman 1,75 V di atas batas <em>cutoff</em> puncak positif sinyal.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Susun J177 dalam konfigurasi shunt setelah resistor seri R_1 = 33 kΩ.</li><li>Pastikan V_G = 0 V saat <em>mute</em> ON dan V_G = +5 V saat audio aktif.</li><li>Hitung redaman <em>mute</em> memakai r_DS(on,max) = 300 Ω.</li><li>Tambahkan resistor seri gerbang 47 kΩ + C = 100 nF untuk menghilangkan klik.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung redaman <em>mute</em> (dB) untuk R_1 = 33 kΩ dan J177 (r_DS(on,max) = 300 Ω), serta konstanta waktu RC peredam klik pada gerbang (47 kΩ × 100 nF). [Jawaban: Redaman = 20·log10(300 / 33300) ≈ -40,9 dB; tau = 47 kΩ × 100 nF = 4,7 ms.]</p>

  <h4>Batas Cakupan</h4>
  <p>Sakelar audio ber-THD &lt;-100 dB memakai IC analog switch khusus di luar lingkup buku.</p>

  <h4>Keterkaitan</h4>
  <p>Menyatukan Subbab 3.B, 3.C, 17.A, dan 17.C.</p>

  <h4>Kesalahan umum</h4>
  <p>Mengendalikan gerbang J177 dengan logika 3,3 V pada sinyal ±1,5 V_p sehingga puncak sinyal membuka kanal.</p>

  </details>

  <details>
  <summary><h3>F. Matriks keputusan akhir pemilihan FET dan batas alih ke Elektronika Daya</h3></summary>
  <p><strong>Catatan:</strong> <em>Power MOSFET</em> trench/superjunction, SiC/GaN, dan driver gerbang arus tinggi dibahas tuntas di rumpun Elektronika Daya (Elektronika, Semikonduktor, dan Mikroelektronika).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Menyajikan panduan satu halaman untuk memilih antara 2N5457, J177, LND150, 2N7000/2N7002, BSS138, dan BSS84 — atau pindah ke buku Elektronika Daya.</p>

  <h4>Poin bahasan</h4>
  <ul>
<li>Kriteria 1: Mode <em>normally-on</em> vs <em>normally-off</em></li>
<li>Kriteria 2: Polaritas kanal, V_DSS/V_DG, dan batas V_th/V_GS(off)</li>
<li>Kriteria 3: Ambang batas alih tegas ke <em>power MOSFET</em> (I_D &gt; 0,5 A atau P_D &gt; 0,5 W)</li>
<li>Sumber: <a href="https://www.onsemi.com/download/data-sheet/pdf/nds7002a-d.pdf">onsemi 2N7000/2N7002/NDS7002A N-Channel Enhancement Mode FET Datasheet</a>.</li>
  </ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Proses seleksi yang disiplin dimulai dari kebutuhan sistem (arus, tegangan, polaritas, mode default, dan level logika), bukan sekadar memilih komponen yang paling populer di kotak perakitan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <ol><li>Tentukan fungsi utama (sakelar logika, high-side, sakelar analog, buffer, atau pembatas arus).</li><li>Tentukan apakah butuh <em>normally-off</em> (enhancement MOS) atau <em>normally-on</em> (JFET/depletion MOS).</li><li>Pastikan V_DSS, I_D kontinu, P_D(derated), dan V_GS(drive) semuanya lolos margin.</li><li>Jika I_D &gt; 0,5 A, tegangan &gt; 60 V switching cepat, atau butuh heatsink, alihkan ke rumpun Elektronika Daya.</li></ol>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah proyek membutuhkan sakelar sisi rendah untuk mengendalikan lampu LED strip 12 V arus 2,5 A dengan sinyal PWM 25 kHz dari MCU 3,3 V. Perangkat mana dari enam referensi Buku 43 yang harus dipilih? [Jawaban: Tidak ada yang layak; arus 2,5 A melampaui semua batas FET sinyal kecil (maks 0,22 A). Perancang wajib beralih ke <em>power MOSFET</em> <em>logic-level</em> di rumpun Elektronika Daya.]</p>

  <h4>Batas Cakupan</h4>
  <p><em>Power MOSFET</em> trench/superjunction, SiC/GaN, dan driver gerbang arus tinggi dibahas tuntas di rumpun Elektronika Daya (Elektronika, Semikonduktor, dan Mikroelektronika).</p>

  <h4>Keterkaitan</h4>
  <p>Menutup keseluruhan perjalanan Buku 43 dari konsep unipolar (Bab 1) hingga keputusan rekayasa nyata (Bab 20).</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan MOSFET sinyal kecil diparalelkan banyak-banyak untuk menggantikan satu <em>power MOSFET</em> murah.</p>

  </details>

</details>


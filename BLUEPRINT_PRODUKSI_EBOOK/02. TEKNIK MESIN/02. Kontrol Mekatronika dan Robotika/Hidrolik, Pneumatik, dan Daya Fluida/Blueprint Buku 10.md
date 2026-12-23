<h1>Udara yang Memerintah: Silinder, Katup, dan Rangkaian Pneumatik</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. Teknik Mesin | Cabang 02. Kontrol Mekatronika dan Robotika | Kelompok Hidrolik, Pneumatik, dan Daya Fluida | Blueprint Buku 10 | Cakupan 20 bab, 104 subbab | Bahasa Indonesia baku | Sistem satuan SI.</p>

<p><strong>Batas Cakupan:</strong> Silinder pneumatik: single/double acting, tipe tie-rod dan compact, magnet piston dan sensor; katup 5/2 dan 5/3 (solenoid, pneumatic, mekanik, manual), 3/2 dan 2/2; valve shuttle (OR) dan dual-pressure (AND); two-hand control dan anti-tie-down; rangkaian dasar: cylinder clamping, speed control (meter-out), urutan gerakan (A+ B+ A− B−); quick exhaust dan flow control; silinder rodless pengantar. Keselamatan mesin umum, SIL (safety integrity level)/PL, dan standar ISO 13849-1:2023 ada di Buku 22 (Kontrol Mekatronika dan Robotika); di sini hanya two-hand control dan safety interlock sebagai bagian rangkaian pneumatik. TIDAK membahas electro-pneumatik dan antarmuka sensor–valve dengan kontroler (milik Buku 11), tidak membahas PLC dan pemrograman sequence (milik rumpun PLC, SCADA, dan Otomasi Pabrik), dan tidak membahas silinder hidrolik (milik Buku 06).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
<li>Croser, P., &amp; Ebel, F. (2002). <em>Pneumatics: Basic Level (TP 101)</em>. Esslingen: Festo Didactic.</li>
<li>Esposito, A. (2014). <em>Fluid Power with Applications</em> (Ed. 7). Harlow: Pearson Education.</li>
<li>Parr, A. (2011). <em>Hydraulics and Pneumatics: A Technician's and Engineer's Guide</em> (Ed. 3). Oxford: Butterworth-Heinemann.</li>
<li>ISO 1219-1:2012. <em>Fluid power systems and components — Graphical symbols and circuit diagrams — Part 1: Graphical symbols for conventional use and data-processing applications</em>. Geneva: ISO.</li>
<li>ISO 1219-2:2012. <em>Fluid power systems and components — Graphical symbols and circuit diagrams — Part 2: Circuit diagrams</em>. Geneva: ISO.</li>
<li>ISO 15552:2018. <em>Pneumatic fluid power — Cylinders with detachable mountings, 1 000 kPa (10 bar) series, bores from 32 mm to 320 mm — Basic, mounting and accessories dimensions</em>. Geneva: ISO.</li>
<li>ISO 21287:2004. <em>Pneumatic fluid power — Cylinders — Compact cylinders, 1 000 kPa (10 bar) series, bores from 20 mm to 100 mm</em>. Geneva: ISO.</li>
<li>ISO 6358-1:2013. <em>Pneumatic fluid power — Determination of flow-rate characteristics of components using compressible fluids</em>. Geneva: ISO.</li>
<li>ISO 13851:2019. <em>Safety of machinery — Two-hand control devices — Principles for design and selection</em>. Geneva: ISO.</li>
</ul>

<h2>Daftar Bab Buku 10</h2>

<details>
<summary><h2>Bab 1: Karakteristik Udara Terkompresi sebagai Media Daya</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan sifat fisis udara bertekanan, batas tekanan kerja industri, dan alasan pemilihan pneumatik untuk gerak linier cepat.</p>
  <details>
  <summary><h3>A. Kompresibilitas Udara dan Hukum Gas Ideal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis hubungan tekanan, volume, dan temperatur udara terkompresi selama proses kompresi dan ekspansi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis hubungan tekanan, volume, dan temperatur udara terkompresi selama proses kompresi dan ekspansi.</p>
  <h4>Poin bahasan</h4><p>Udara bersifat kompresibel sehingga tekanan kerja dapat menyimpan energi elastis. Rasio tekanan absolut terhadap tekanan atmosfer menentukan tingkat kepadatan massa udara di dalam jaringan pipa.</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum gas ideal menyatakan P·V = n·R·T dengan P tekanan absolut (Pa), V volume (m^3), dan T temperatur absolut (K) (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_abs = P_gauge + P_atm; P_1·V_1/T_1 = P_2·V_2/T_2 untuk massa udara tetap.</p>
  <h4>Contoh &amp; latihan</h4><p>Udara 0,20 m^3 pada 101,3 kPa dan 300 K dikompresi ke 700 kPa absolut pada 300 K menghasilkan V_2 = 0,0289 m^3. Latihan: hitung V_2 bila temperatur naik ke 330 K.</p>
  <h4>Batas Cakupan</h4><p>Membahas sifat fisis udara; belum mencakup perancangan kompresor sentrifugal.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar perhitungan konsumsi udara pada Bab 4 dan ukuran tangki.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan gauge langsung dalam rumus hukum Boyle atau hukum Charles.</p>
  </details>
  <details>
  <summary><h3>B. Tekanan Kerja Standar dan Fluktuasi Jaringan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan rentang tekanan operasi lazim sistem pneumatik industri dan dampak jatuh tekan di titik pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan rentang tekanan operasi lazim sistem pneumatik industri dan dampak jatuh tekan di titik pakai.</p>
  <h4>Poin bahasan</h4><p>Sistem otomasi pabrik umumnya bekerja pada tekanan gauge 6 bar hingga 7 bar. Jatuh tekan yang terlalu besar di manifold mengurangi gaya dorong efektif dan memperlambat waktu siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan kerja nominal p_n adalah tekanan gauge pada regulator unit layanan udara (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_p = p_sumber - p_aktuator; kriteria praktis Delta_p maks sekitar 0,3 bar per cabang.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan bertekanan 6,5 bar mengalami rugi pipa 0,4 bar sehingga aktuator hanya menerima 6,1 bar (610 kPa). Latihan: hitung persentase penurunan gaya akibat rugi 0,6 bar dari 6,0 bar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batas tekanan kerja rangkaian; distribusi pipa induk dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berhubungan dengan pengaturan regulator tekanan pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan regulator sumber melebihi 8 bar untuk menutupi kebocoran kecil.</p>
  </details>
  <details>
  <summary><h3>C. Kelembapan Relatif dan Titik Embun</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi kandungan uap air dalam udara terkompresi dan risiko kondensasi di dalam katup serta silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi kandungan uap air dalam udara terkompresi dan risiko kondensasi di dalam katup serta silinder.</p>
  <h4>Poin bahasan</h4><p>Udara atmosfer selalu membawa uap air yang akan mengembun saat tekanan meningkat dan temperatur turun. Air bebas mencuci pelumas internal dan memicu korosi pada dinding silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Titik embun tekanan (PDP) adalah temperatur saat uap air mulai mengembun pada tekanan sistem tertentu (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>m_cond = m_in - m_sat(T_pipe, P_pipe) sebagai massa kondensat yang wajib dibuang separator.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika udara jenuh pada 40 C (51 g/m^3) didinginkan ke 20 C (17 g/m^3), kondensasi mencapai 34 g per m^3 udara aktual. Latihan: hitung total air per jam untuk aliran 15 m^3/jam.</p>
  <h4>Batas Cakupan</h4><p>Membahas dampak kondensat pada aktuator; rancangan pengering refrigerasi ada di buku persiapan udara.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan pemilihan filter-separator pada Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Memasang silinder tanpa drainase otomatis di lingkungan lembap.</p>
  </details>
  <details>
  <summary><h3>D. Viskositas Dinamik dan Kecepatan Aliran Udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan pengaruh viskositas rendah udara terhadap kecepatan respons katup dan potensi kebisingan buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh viskositas rendah udara terhadap kecepatan respons katup dan potensi kebisingan buang.</p>
  <h4>Poin bahasan</h4><p>Viskositas dinamik udara jauh lebih kecil dibandingkan oli hidrolik sehingga aliran mudah mencapai kecepatan tinggi. Kecepatan aliran yang berlebihan menimbulkan gesekan turbulen dan derau di lubang buang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Reynolds Re = rho·v·D/mu menentukan rezim laminar atau turbulen pada saluran pneumatik (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>v = Q_akt / A_pipa dengan A_pipa = pi·D^2/4 dan batas kecepatan praktis 6–10 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Aliran aktual 0,002 m^3/s melalui selang berdiameter dalam 10 mm menghasilkan kecepatan v = 25,5 m/s yang memicu rugi tekan tinggi. Latihan: hitung kecepatan pada selang 16 mm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan aliran selang aktuator; tidak menurunkan persamaan Navier-Stokes kompresibel.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke pemilihan diameter tubing pada Bab 4 dan muffler pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Memilih tubing berdiameter terlalu kecil demi menghemat biaya pemasangan.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Operasional Pneumatik vs Hidrolik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi kriteria aplikasi tempat rangkaian pneumatik lebih unggul dibandingkan daya fluida hidrolik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kriteria aplikasi tempat rangkaian pneumatik lebih unggul dibandingkan daya fluida hidrolik.</p>
  <h4>Poin bahasan</h4><p>Pneumatik unggul dalam kebersihan, kecepatan langkah, dan keamanan terhadap bahaya kebakaran. Sebaliknya, kompresibilitas udara membatasi kekakuan posisi dan kepadatan gaya.</p>
  <h4>Definisi &amp; notasi</h4><p>Kepadatan daya adalah rasio daya keluaran mekanis terhadap massa atau volume aktuator (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_rasio = p_hid / p_pne; pada p_hid 210 bar dan p_pne 6 bar rasionya 35 kali lipat.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menghasilkan gaya 12 kN, pneumatik 6 bar butuh piston 160 mm sedangkan hidrolik 210 bar cukup 27 mm. Latihan: tentukan diameter pneumatik untuk gaya 5 kN.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan tingkat pemilihan teknologi; rancangan silinder hidrolik ada di Buku 06.</p>
  <h4>Keterkaitan</h4><p>Membantu penentuan batas penggunaan buku ini sebelum masuk komponen inti.</p>
  <h4>Kesalahan umum</h4><p>Memaksa silinder pneumatik untuk menahan beban angkat presisi tanpa pengunci mekanis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Simbol Grafis ISO 1219-1 dan Tata Letak Diagram Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan standar pembacaan simbol katup, silinder, dan alur sinyal berdasarkan konvensi ISO 1219-1.</p>
  <details>
  <summary><h3>A. Konvensi Kotak, Panah, dan Port Katup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membaca jumlah posisi dan jumlah jalur aliran dari simbol skematik katup kontrol arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca jumlah posisi dan jumlah jalur aliran dari simbol skematik katup kontrol arah.</p>
  <h4>Poin bahasan</h4><p>Setiap posisi kerja katup digambarkan sebagai satu kotak terpisah dengan panah penunjuk arah aliran. Port pada posisi normal diberi nomor standar agar pemasangan selang bebas tertukar.</p>
  <h4>Definisi &amp; notasi</h4><p>Notasi N/M menyatakan N buah port kerja dan M buah posisi sakelar katup (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi port ISO 1219: 1 = suplai, 2 &amp; 4 = kerja, 3 &amp; 5 = buang, 12 &amp; 14 = pilot.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup 5/2 memiliki 5 port (1, 2, 3, 4, 5) dan 2 kotak posisi yang saling bergeser. Latihan: sebutkan arti port nomor 14 pada katup 5/2 pilot ganda.</p>
  <h4>Batas Cakupan</h4><p>Membahas standar simbol katup pneumatik; simbol hidrolik proporsional ada di buku hidrolik.</p>
  <h4>Keterkaitan</h4><p>Wajib dikuasai sebelum menggambar rangkaian pada Bab 12 hingga Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menghitung jumlah port dari kedua kotak secara kumulatif alih-alih satu kotak aktif.</p>
  </details>
  <details>
  <summary><h3>B. Klasifikasi Simbol Aktuator dan Penggerak Katup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan simbol penggerak manual, mekanik, pneumatik, dan solenoid pada diagram standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan simbol penggerak manual, mekanik, pneumatik, dan solenoid pada diagram standar.</p>
  <h4>Poin bahasan</h4><p>Sisi kiri dan kanan kotak katup memuat simbol mekanisme penggerak seperti tombol tekan, rol mekanik, pegas kembali, atau kumparan pilot. Urutan pembacaan selalu dari sumber energi di bawah ke beban di atas.</p>
  <h4>Definisi &amp; notasi</h4><p>Penggerak pilot pneumatik digambarkan sebagai segitiga kosong kecil yang mengarah ke kotak posisi (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Lapisan diagram ISO: baris bawah suplai udara, tengah katup logika/kontrol, atas silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Diagram dengan tombol 3/2 NC yang memicu port 14 katup 5/2 memiliki tiga lapisan vertikal jelas. Latihan: gambarkan susunan simbol untuk katup 3/2 berpenggerak rol dengan pegas kembali.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan penggerak simbol murni; wiring listrik solenoid dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi standar dokumentasi rangkaian pada Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis suplai udara bertekanan menyilang tanpa penanda sambungan titik.</p>
  </details>
  <details>
  <summary><h3>C. Simbol Aktuator Linier dan Pengondisi Udara</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali perbedaan simbol silinder kerja tunggal, kerja ganda, serta bantalan ujung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali perbedaan simbol silinder kerja tunggal, kerja ganda, serta bantalan ujung.</p>
  <h4>Poin bahasan</h4><p>Silinder kerja tunggal menampilkan garis pegas di dalam kotak, sedangkan kerja ganda memiliki dua port tanpa pegas. Segitiga kecil di dekat ujung piston menandakan adanya bantalan peredam.</p>
  <h4>Definisi &amp; notasi</h4><p>Bantalan ujung (cushioning) yang dapat disetel ditandai dengan panah miring menembus kotak peredam (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kode simbol elemen: 1A1 silinder utama, 1V1 katup kontrol arah, 1S1 sensor posisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada cabang pertama, silinder 1A1 terhubung ke katup 1V2 dan dua flow control 1V3 serta 1V4. Latihan: beri penandaan kode untuk silinder kedua dan katup buang cepatnya.</p>
  <h4>Batas Cakupan</h4><p>Membahas simbol pneumatik standar; tidak mencakup diagram perpipaan dan instrumentasi proses kimia.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan keterbacaan skema sebelum masuk pembahasan silinder pada Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Melupakan panah arah aliran cek pada simbol one-way flow control valve.</p>
  </details>
  <details>
  <summary><h3>D. Penomoran Referensi dan Pengkodean Komponen</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan sistem penomoran hierarkis ISO 1219-2 agar pelacakan gangguan di panel lebih cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan sistem penomoran hierarkis ISO 1219-2 agar pelacakan gangguan di panel lebih cepat.</p>
  <h4>Poin bahasan</h4><p>Setiap kelompok gerak diberi nomor awalan grup (0 untuk suplai, 1 untuk silinder A, 2 untuk silinder B). Huruf tengah menandakan fungsi elemen seperti A untuk aktuator, V untuk katup, dan S untuk sensor.</p>
  <h4>Definisi &amp; notasi</h4><p>Format pengkodean ISO 1219-2 memisahkan indeks instalasi, kelompok fungsi, jenis, dan nomor urut (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kode komponen = [Grup][Tipe][Nomor], contoh 2V1 = katup kontrol utama grup silinder kedua.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua sensor batas di silinder pertama diberi kode 1S1 (mundur) dan 1S2 (maju). Latihan: tentukan kode untuk dua katup penghambat aliran pada silinder kedua.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada rangkaian pneumatik mandiri; penandaan I/O PLC ada di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Mendukung pelacakan cepat pada diagram rangkaian berurutan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan penomoran acak yang berubah saat revisi diagram dilakukan.</p>
  </details>
  <details>
  <summary><h3>E. Membaca Diagram Ruang-Langkah (Displacement-Step)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan urutan gerak silinder ke dalam grafik posisi terhadap langkah diskrit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan urutan gerak silinder ke dalam grafik posisi terhadap langkah diskrit.</p>
  <h4>Poin bahasan</h4><p>Diagram ruang-langkah menunjukkan kapan tiap silinder berada di posisi mundur (0) atau maju (1) pada setiap langkah siklus. Grafik ini mendeteksi potensi tumpang tindih sinyal sebelum rangkaian dirakit.</p>
  <h4>Definisi &amp; notasi</h4><p>Garis miring naik menandakan langkah keluar (A+), garis mendatar diam, dan miring turun masuk (A-) (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus empat langkah standar: 1 (A+), 2 (B+), 3 (A-), 4 (B-) kembali ke posisi awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus A+ B+ B- A-, silinder A tetap di posisi 1 selama langkah 2 dan 3 sehingga garis sinyal rawan bertabrakan. Latihan: susun tabel status posisi untuk siklus A+ A- B+ B-.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada urutan langkah diskrit; profil kecepatan dinamis waktu-kontinu tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Landasan langsung bagi metode kaskade pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kondisi akhir langkah terakhir yang memicu awal siklus berikutnya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Silinder Pneumatik Kerja Tunggal dan Kerja Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan konstruksi internal, varian kerja tunggal dan ganda, serta perhitungan gaya tekan dan tarik.</p>
  <details>
  <summary><h3>A. Konstruksi Internal Silinder dan Komponen Perapat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi peran barel, piston, batang piston, bearing guide, dan seal pada umur pakai silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi peran barel, piston, batang piston, bearing guide, dan seal pada umur pakai silinder.</p>
  <h4>Poin bahasan</h4><p>Barel aluminium anodized meminimalkan gesekan dengan seal nitril atau poliuretan. Seal piston memisahkan ruang maju dan mundur, sementara wiper ring menahan debu luar agar tidak masuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya gesek internal silinder mengurangi gaya teoritis menjadi gaya efektif sebesar faktor efisiensi eta (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_eff = eta · F_th dengan eta umumnya 0,85 hingga 0,90 untuk beban kerja normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gaya teoritis 1.200 N dan efisiensi 0,88, gaya efektif yang tersedia adalah 1.056 N. Latihan: hitung gaya teoritis minimum jika beban dorong 800 N dan eta 0,85.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada silinder pneumatik standar ISO; perancangan material elastomer mendalam di buku tribologi.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perhitungan ukuran bore pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan efisiensi 100% tanpa memperhitungkan rugi gesek seal saat memilih diameter.</p>
  </details>
  <details>
  <summary><h3>B. Silinder Kerja Tunggal dan Gaya Pegas Kembali</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung gaya dorong bersih silinder kerja tunggal setelah dikurangi tahanan pegas internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung gaya dorong bersih silinder kerja tunggal setelah dikurangi tahanan pegas internal.</p>
  <h4>Poin bahasan</h4><p>Silinder kerja tunggal hanya menerima tekanan udara pada satu sisi langkah dan kembali dengan pegas internal atau beban luar. Langkahnya dibatasi panjang pegas agar tetap kompak.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya bersih keluar adalah selisih gaya tekanan udara efektif dengan gaya tekan pegas F_s (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_net = eta · (p · pi · D^2 / 4) - F_s(x), dengan F_s maksimum pada akhir langkah maju.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder bore 32 mm pada 6 bar (482,5 N teoritis) melawan pegas 45 N menghasilkan dorongan bersih 379,6 N pada eta 0,88. Latihan: hitung dorongan bersih jika pegas diperkuat menjadi 65 N.</p>
  <h4>Batas Cakupan</h4><p>Membahas silinder kerja tunggal langkah pendek; tidak mencakup aktuator diafragma khusus.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan dengan katup 3/2 pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup 5/2 untuk silinder kerja tunggal tanpa menutup port kerja kedua.</p>
  </details>
  <details>
  <summary><h3>C. Silinder Kerja Ganda dan Rasio Gaya Maju-Mundur</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan perbedaan luas penampang efektif saat langkah dorong (keluar) dan langkah tarik (masuk).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan perbedaan luas penampang efektif saat langkah dorong (keluar) dan langkah tarik (masuk).</p>
  <h4>Poin bahasan</h4><p>Silinder kerja ganda memanfaatkan tekanan udara pada kedua sisi piston untuk menggerakkan beban dua arah. Karena batang piston menempati sebagian luas sisi depan, gaya tarik selalu lebih kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Luas efektif langkah keluar A_1 = pi·D^2/4, sedangkan langkah masuk A_2 = pi·(D^2 - d^2)/4 (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_keluar = eta · p · A_1; F_masuk = eta · p · A_2.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder bore 50 mm dan rod 20 mm pada 6 bar (eta 0,9) menghasilkan F_keluar 1.060 N dan F_masuk 890 N. Latihan: hitung F_keluar dan F_masuk untuk bore 63 mm, rod 20 mm pada 5 bar.</p>
  <h4>Batas Cakupan</h4><p>Membahas silinder kerja ganda satu batang; jenis rodless dibahas terpisah pada Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menjadi rumus utama pemilihan katup pengarah 5/2 di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap gaya tarik sama besar dengan gaya dorong pada silinder batang tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Faktor Beban Dinamis dan Margin Keamanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan faktor cadangan gaya agar silinder mampu mempercepat beban tanpa macet saat tekanan turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan faktor cadangan gaya agar silinder mampu mempercepat beban tanpa macet saat tekanan turun.</p>
  <h4>Poin bahasan</h4><p>Pemilihan bore hanya berdasarkan gaya statis sering membuat aktuator tersendat saat beroperasi cepat. Industri menyarankan beban kerja tidak melebihi 50% hingga 70% gaya teoritis.</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor beban k_L = F_beban / F_th mengukur cadangan akselerasi dan toleransi jatuh tekan (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>D_min = sqrt(4 · F_beban / (pi · p · k_L)) dengan k_L = 0,60 untuk langkah cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban dorong 500 N pada 6 bar dengan faktor beban 0,60 membutuhkan F_th 833 N atau bore 42,1 mm (pilih standar ISO 50 mm). Latihan: tentukan bore standar ISO untuk beban 1.100 N pada 5,5 bar.</p>
  <h4>Batas Cakupan</h4><p>Menghitung margin pneumatik; uji tekuk Euler batang panjang ada di Bab 4.</p>
  <h4>Keterkaitan</h4><p>Menjamin kestabilan kecepatan pada rangkaian meter-out di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih ukuran bore tepat sama dengan beban statis nominal.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Bantalan Ujung (End-Stroke Cushioning)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mekanisme peredaman pneumatik di akhir langkah untuk mencegah benturan mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme peredaman pneumatik di akhir langkah untuk mencegah benturan mekanis.</p>
  <h4>Poin bahasan</h4><p>Saat piston mendekati ujung tutup, selongsong bantalan menutup lubang buang utama sehingga sisa udara tertekan lewat celah jarum kecil. Penyetelan baut jarum mengatur kehalusan deselerasi.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik beban E_k = 0,5·m·v^2 harus lebih kecil dari kapasitas serap bantalan katalog (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>P_rem approx (m · v^2) / (2 · A_cushion · s_cushion).</p>
  <h4>Contoh &amp; latihan</h4><p>Massa 8 kg bergerak 0,8 m/s memiliki energi kinetik 2,56 J yang harus diserap pada panjang bantalan 20 mm. Latihan: hitung E_k jika kecepatan meningkat menjadi 1,2 m/s.</p>
  <h4>Batas Cakupan</h4><p>Membahas bantalan pneumatik internal; shock absorber hidrolik eksternal dibahas singkat di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh pada keandalan baut mounting di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menutup sekrup bantalan penuh sehingga piston memantul sebelum mencapai sensor akhir.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Ukuran Silinder, Konsumsi Udara, dan Varian Tie-Rod vs Compact</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan konstruksi tie-rod dan compact serta menyajikan prosedur hitung konsumsi udara dan tekuk batang.</p>
  <details>
  <summary><h3>A. Karakteristik Konstruksi Silinder Tie-Rod ISO 15552</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi keunggulan rangka batang pengikat untuk aplikasi industri berat dan langkah panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi keunggulan rangka batang pengikat untuk aplikasi industri berat dan langkah panjang.</p>
  <h4>Poin bahasan</h4><p>Silinder tie-rod memakai empat batang ulir luar untuk menjepit tutup depan dan belakang pada barel. Struktur ini mudah dibongkar saat penggantian seal dan tahan beban kejut tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ISO 15552 mengatur dimensi pemasangan bore 32 mm hingga 320 mm untuk saling tukar merek (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>L_total = L_dasar_ISO + s (dengan s panjang langkah dalam mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder tie-rod ISO 15552 bore 63 mm langkah 200 mm mudah diganti lintas merek berkat pola baut tutup identik. Latihan: tentukan panjang langkah maksimum untuk batas ruang 480 mm jika panjang dasar 158 mm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada dimensi standar ISO 15552; tidak membahas standar NFPA inci secara rinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi kriteria mekanis dari Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan silinder tie-rod di ruang sempit yang tidak memungkinkan pemasangan baut luar.</p>
  </details>
  <details>
  <summary><h3>B. Karakteristik Silinder Compact ISO 21287</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih silinder compact untuk operasi penjepitan di ruang terbatas dengan langkah pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih silinder compact untuk operasi penjepitan di ruang terbatas dengan langkah pendek.</p>
  <h4>Poin bahasan</h4><p>Silinder compact mengintegrasikan lubang baut langsung pada ekstrusi profil barel sehingga panjang keseluruhannya sangat pendek. Kelemahannya terletak pada kapasitas beban samping dan panjang bantalan terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Standar ISO 21287 menetapkan profil compact hemat ruang dengan langkah lazim 5 mm hingga 100 mm (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio ruang R_s = L_compact / L_tierod umumnya berkisar antara 0,35 hingga 0,55.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bore 50 mm langkah 25 mm, tipe compact hanya sepanjang 70 mm dibandingkan tie-rod 131 mm. Latihan: hitung persentase penghematan ruang aksialnya.</p>
  <h4>Batas Cakupan</h4><p>Membahas silinder compact standar; tidak mencakup silinder mikro tipe pena.</p>
  <h4>Keterkaitan</h4><p>Sering dipakai pada rangkaian clamping di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membebani silinder compact dengan momen lentur samping tinggi tanpa guide rod.</p>
  </details>
  <details>
  <summary><h3>C. Perhitungan Konsumsi Udara Gratis (FAD)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung volume udara atmosfer bebas yang dibutuhkan per menit untuk menopang laju siklus mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung volume udara atmosfer bebas yang dibutuhkan per menit untuk menopang laju siklus mesin.</p>
  <h4>Poin bahasan</h4><p>Konsumsi udara dihitung dari volume langkah maju dan mundur dikalikan rasio kompresi absolut. Nilai ini menentukan kapasitas kompresor dan ukuran pipa suplai.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi udara bebas (ANR) dinyatakan dalam liter normal per menit (NL/min) pada tekanan referensi atmosfer (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q = (A_1 + A_2) · s · n · ((p_gauge + p_atm) / p_atm) · 10^-3 dalam NL/min (A dalam cm^2, s cm, n siklus/min; p_atm ≈ 1 bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder bore 50 mm, rod 20 mm, langkah 20 cm, 30 siklus/min pada 6 bar (rasio absolut 7) membutuhkan 151,7 NL/min. Latihan: hitung konsumsi bila tekanan turun ke 5 bar.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan volume mati tubing panjang pada perhitungan awal.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memilih kapasitas unit FRL dan katup di Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali rasio kompresi absolut saat menjumlahkan volume silinder.</p>
  </details>
  <details>
  <summary><h3>D. Evaluasi Tekuk Euler pada Batang Piston Panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa kelangsingan batang piston guna mencegah deformasi tekuk saat mendorong beban aksial.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa kelangsingan batang piston guna mencegah deformasi tekuk saat mendorong beban aksial.</p>
  <h4>Poin bahasan</h4><p>Silinder dengan langkah panjang dan beban tekan besar rentan mengalami tekuk Euler pada batang pistonnya. Jenis tumpuan (flange, clevis, atau trunnion) mengubah panjang efektif tekuk.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban kritis Euler F_cr = (pi^2 · E · I) / (K · L)^2 dengan faktor panjang efektif K (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_izin = F_cr / SF; umumnya digunakan faktor keamanan SF = 3,5 hingga 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Batang baja d = 20 mm (E = 200 GPa, I = 7.854 mm^4) dengan panjang efektif 1.000 mm memiliki F_cr = 15,5 kN (F_izin = 3,88 kN pada SF 4). Latihan: hitung F_cr jika panjang efektif 1.400 mm.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemeriksaan tekuk aksial sederhana; beban kombinasi lentur dinamis tidak diturunkan.</p>
  <h4>Keterkaitan</h4><p>Menentukan batas pemasangan clevis vs flange pada subbab berikut.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penambahan panjang efektif K = 2 pada pemasangan ujung bebas.</p>
  </details>
  <details>
  <summary><h3>E. Jenis Mounting dan Pencegahan Beban Samping</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan pola dudukan silinder agar gaya tetap sejajar sumbu batang piston.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan pola dudukan silinder agar gaya tetap sejajar sumbu batang piston.</p>
  <h4>Poin bahasan</h4><p>Pemasangan kaku (foot atau flange) mengharuskan keselarasan mekanis tinggi agar seal tidak aus sebelah. Jika lintasan beban melengkung, gunakan dudukan berengsel seperti clevis atau trunnion.</p>
  <h4>Definisi &amp; notasi</h4><p>Beban samping radial adalah komponen gaya tegak lurus terhadap sumbu gerak batang piston (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Torsi radial M_r = F_samping · L_tumpuan harus berada di bawah batas katalog bushing.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban samping 40 N pada jarak julur 150 mm menghasilkan momen 6 N·m pada bushing depan. Latihan: sebutkan jenis mounting terbaik untuk menggerakkan tuas penutup berengsel.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada keselarasan mekanis; desain braket baja las ada di buku konstruksi mesin.</p>
  <h4>Keterkaitan</h4><p>Menjaga akurasi pembacaan sensor magnet piston pada Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengunci ujung batang silinder kaki-tetap ke mekanisme yang bergerak melengkung.</p>
  </details>
  <details>
  <summary><h3>F. Pengaruh Volume Mati pada Waktu Pengisian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis dampak panjang selang berlebih terhadap efisiensi udara dan kelambatan respons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak panjang selang berlebih terhadap efisiensi udara dan kelambatan respons.</p>
  <h4>Poin bahasan</h4><p>Volume udara di dalam selang antara katup dan silinder tetap harus dikompresi setiap langkah tanpa menghasilkan kerja. Memperpendek selang menekan biaya energi udara secara langsung.</p>
  <h4>Definisi &amp; notasi</h4><p>Volume mati V_dead adalah ruang bebas di saluran port dan tubing sebelum muka piston (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>V_dead = pi · d_selang^2 / 4 · L_selang.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang 8 mm dalam sepanjang 2 m menyimpan volume mati 100,5 cm^3 yang terbuang setiap kali silinder buang. Latihan: hitung penghematan volume jika katup didekatkan hingga L = 0,4 m.</p>
  <h4>Batas Cakupan</h4><p>Membahas dampak volumetrik lokal; desain manifold pusat tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keuntungan pemasangan katup dekat silinder pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menaruh seluruh katup 5/2 jauh di lemari panel untuk silinder berlangkah pendek.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Magnet Piston, Sensor Posisi, dan Pengantar Silinder Rodless</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas deteksi posisi non-kontak memakai magnet piston serta prinsip penggerak tanpa batang.</p>
  <details>
  <summary><h3>A. Prinsip Magnet Piston Terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan fungsi cincin magnet permanen di dalam piston untuk memicu sensor di luar barel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan fungsi cincin magnet permanen di dalam piston untuk memicu sensor di luar barel.</p>
  <h4>Poin bahasan</h4><p>Silinder pneumatik modern menyematkan cincin magnet permanen di badan piston. Agar medan magnet tembus keluar, barel dibuat dari bahan non-feromagnetik seperti aluminium atau baja tahan karat austenitik.</p>
  <h4>Definisi &amp; notasi</h4><p>Kerapatan fluks magnet B harus melampaui ambang aktivasi sensor di permukaan luar slot barel (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>B_sensor ≥ B_on untuk menyalakan sinyal dan B_sensor ≤ B_off untuk mematikan (histeresis).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sensor memiliki jarak aktivasi 4 mm, ketebalan dinding aluminium 3 mm masih memberi margin deteksi 1 mm. Latihan: jelaskan mengapa barel baja karbon tidak cocok untuk magnet piston.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip magnet mekanis silinder; pengolahan sinyal PLC dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan aktuator Bab 3–4 dengan umpan balik urutan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasang silinder magnet berdekatan dengan sumber medan elektromagnetik kuat tanpa sekat.</p>
  </details>
  <details>
  <summary><h3>B. Sensor Reed Switch vs Solid-State (Hall/MR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan karakteristik kontak mekanis reed switch dengan sensor elektronik solid-state.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan karakteristik kontak mekanis reed switch dengan sensor elektronik solid-state.</p>
  <h4>Poin bahasan</h4><p>Reed switch berisi dua bilah logam dalam tabung kaca yang menutup saat terkena magnet, namun rentan getaran dan aus kontak. Sensor solid-state tanpa bagian bergerak menawarkan kecepatan switching tinggi.</p>
  <h4>Definisi &amp; notasi</h4><p>Histeresis magnetik adalah selisih jarak antara titik nyala dan titik padam sensor posisi (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Siklus hidup kontak: reed 10^6–10^7 siklus, solid-state lebih dari 10^8 siklus.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin pengepakan berkecepatan 120 siklus/min mencapai 6 juta siklus hanya dalam 35 hari operasi kontinu. Latihan: pilih jenis sensor yang lebih tahan untuk laju siklus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemilihan fisik sensor di slot silinder; rangkaian antarmuka listrik ada di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Mendukung keandalan sinyal batas pada rangkaian berurutan.</p>
  <h4>Kesalahan umum</h4><p>Menyambung beban induktif solenoid langsung ke reed switch tanpa perlindungan lonjakan.</p>
  </details>
  <details>
  <summary><h3>C. Pengantar Silinder Rodless Tipe Magnetik dan Pita</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguraikan mekanisme pemindahan gaya dari piston ke carriage luar tanpa batang piston menonjol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme pemindahan gaya dari piston ke carriage luar tanpa batang piston menonjol.</p>
  <h4>Poin bahasan</h4><p>Silinder rodless menghemat hingga separuh ruang panjang dibandingkan silinder batang konvensional. Varian magnetic-coupled memindahkan gaya melalui cincin magnet, sedangkan slit-barrel memakai pita baja penyegel.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya kopling magnetik F_mc adalah gaya aksial maksimum sebelum carriage luar terlepas dari piston dalam (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_kerja ≤ 0,7 · F_mc untuk mencegah slip magnetik saat percepatan mendadak.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder rodless dengan F_mc 400 N hanya aman menggerakkan beban dorong hingga 280 N termasuk gesekan dan inersia. Latihan: hitung beban maksimum aman jika F_mc sebesar 650 N.</p>
  <h4>Batas Cakupan</h4><p>Hanya tingkat pengantar prinsip gaya kopling magnetik dasar; perbandingan ketahanan debu tipe pita vs magnetik dibahas di Bab 18/C.</p>
  <h4>Keterkaitan</h4><p>Menjadi alternatif tata letak kompak setelah bahasan compact Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Melampaui batas gaya kopling magnetik saat beban menabrak penghenti.</p>
  </details>
  <details>
  <summary><h3>D. Pemasangan dan Penyetelan Titik Deteksi Sensor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan langkah penyetelan posisi sensor di alur T-slot barel untuk menghindari sinyal palsu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan langkah penyetelan posisi sensor di alur T-slot barel untuk menghindari sinyal palsu.</p>
  <h4>Poin bahasan</h4><p>Sensor harus digeser perlahan menuju piston hingga LED menyala, lalu sedikit melewati titik tengah zona aktif agar tetap stabil terhadap getaran kecil. Pengencangan baut slot harus menjaga torsi ringan.</p>
  <h4>Definisi &amp; notasi</h4><p>Zona deteksi efektif w_det adalah rentang aksial di sepanjang barel saat sinyal sensor tetap bernilai tinggi (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Posisi ideal = x_on + 0,5 · w_det pada ujung langkah mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika LED menyala di 22 mm dan padam di 30 mm, posisi tengah paling aman adalah 26 mm. Latihan: tentukan posisi pasang untuk rentang 14 mm hingga 20 mm.</p>
  <h4>Batas Cakupan</h4><p>Berfokus pada penyetelan mekanis posisi; tidak membahas konfigurasi PNP/NPN mendalam.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh langsung pada ketepatan waktu pemicuan di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Mengencangkan baut klem sensor berlebihan hingga meretakkan rumah plastik.</p>
  </details>
  <details>
  <summary><h3>E. Penghenti Mekanis dan Shock Absorber Eksternal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan kebutuhan peredam kejut hidrolik eksternal ketika energi beban melampaui kapasitas bantalan internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan kebutuhan peredam kejut hidrolik eksternal ketika energi beban melampaui kapasitas bantalan internal.</p>
  <h4>Poin bahasan</h4><p>Pada langkah cepat dengan massa besar, bantalan udara internal tidak lagi memadai dan piston bisa memantul. Shock absorber eksternal menyerap energi kinetik menjadi panas secara merata.</p>
  <h4>Definisi &amp; notasi</h4><p>Total energi per langkah E_tot adalah jumlah energi kinetik dan energi usaha tekanan pendorong (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>E_tot = 0,5 · m · v^2 + F_dorong · s_serap.</p>
  <h4>Contoh &amp; latihan</h4><p>Massa 15 kg berkecepatan 1 m/s dengan gaya dorong 200 N melewati langkah serap 25 mm menghasilkan E_tot = 7,5 + 5,0 = 12,5 J. Latihan: hitung E_tot jika kecepatan 0,6 m/s.</p>
  <h4>Batas Cakupan</h4><p>Pengantar pemilihan peredam eksternal; tidak membahas konstruksi katup internal shock absorber.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan bantalan internal di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai stopper karet kaku yang memantulkan beban dan memicu sinyal sensor ganda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Katup Kontrol Arah: Konsep Port, Posisi, dan Nilai Aliran</h2></summary>
<p><strong>Catatan:</strong> Bab ini mendalami arsitektur spool dan poppet serta parameter laju aliran katup pneumatik.</p>
  <details>
  <summary><h3>A. Perbedaan Konstruksi Spool vs Poppet</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan keandalan, gaya geser, dan sensitivitas kotoran antara katup spool dan poppet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan keandalan, gaya geser, dan sensitivitas kotoran antara katup spool dan poppet.</p>
  <h4>Poin bahasan</h4><p>Katup spool memakai batang geser seimbang terhadap tekanan sehingga mudah dioperasikan dengan gaya kecil dan tahan perubahan tekanan. Katup poppet membuka dudukan seal secara langsung dan lebih toleran terhadap debu halus.</p>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan tekanan (pressure balance) meniadakan gaya dorong aksial fluida pada batang spool (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_geser_spool hanya dipengaruhi gesekan O-ring dan tegangan pegas kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 6 bar, spool 12 mm tetap memerlukan gaya geser sekitar 8–12 N tanpa lonjakan beban port. Latihan: sebutkan keuntungan utama katup poppet pada udara berkualitas sedang.</p>
  <h4>Batas Cakupan</h4><p>Membahas geometri dasar pneumatik; tidak mencakup katup servo hidrolik celah nol.</p>
  <h4>Keterkaitan</h4><p>Dasar untuk katup 2/2, 3/2, dan 5/2 pada Bab 7 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup spool presisi tinggi tanpa filtrasi memadai.</p>
  </details>
  <details>
  <summary><h3>B. Nilai Konduktansi Sonik C dan Rasio Tekanan Kritis b</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan standar ISO 6358 untuk mengukur kapasitas aliran katup secara akurat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan standar ISO 6358 untuk mengukur kapasitas aliran katup secara akurat.</p>
  <h4>Poin bahasan</h4><p>Berbeda dari fluida cair yang memakai C_v tunggal, udara kompresibel memiliki rezim aliran subsonik dan sonik (tercekik). Standar ISO 6358 menyatakan kapasitas lewat parameter C dan b.</p>
  <h4>Definisi &amp; notasi</h4><p>Konduktansi sonik C dinyatakan dalam dm^3/(s·bar) dan rasio kritis b = p_2/p_1 saat aliran mencapai kecepatan suara (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_sonik = C · p_1 · sqrt(293 / T_1) saat rasio p_2/p_1 ≤ b.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup dengan C = 2,5 dm^3/(s·bar) pada tekanan absolut masuk 7 bar dan 293 K mengalirkan 17,5 dm^3/s (1.050 NL/min). Latihan: hitung aliran sonik jika C = 4,0 pada 6 bar absolut.</p>
  <h4>Batas Cakupan</h4><p>Hanya analisis laju aliran komponen; penurunan rumus termodinamika nosel diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menentukan kecocokan ukuran katup terhadap konsumsi silinder Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai konstanta tunggal C_v cairan tanpa koreksi rasio tekanan kritis b.</p>
  </details>
  <details>
  <summary><h3>C. Konversi Praktis Nilai C_v ke Q_n Nominal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerjemahkan data katalog aliran nominal Q_n dan C_v untuk memudahkan perbandingan lintas merek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerjemahkan data katalog aliran nominal Q_n dan C_v untuk memudahkan perbandingan lintas merek.</p>
  <h4>Poin bahasan</h4><p>Katalog industri sering mencantumkan Q_n (aliran nominal pada p_1 = 6 bar gauge dan Delta_p = 1 bar) alih-alih nilai C. Hubungan empiris membantu penentuan awal ukuran port.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran nominal Q_n adalah laju aliran udara standar (NL/min) pada jatuh tekan 1 bar dari 6 bar gauge (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_n approx 985 · C_v atau Q_n approx 220 · C (untuk nilai b sekitar 0,3–0,4).</p>
  <h4>Contoh &amp; latihan</h4><p>Katup dengan nilai C_v = 0,8 memiliki Q_n perkiraan 788 NL/min pada kondisi uji standar. Latihan: perkirakan Q_n untuk katup dengan C = 3,2 dm^3/(s·bar).</p>
  <h4>Batas Cakupan</h4><p>Konversi perkiraan teknik; verifikasi akhir tetap merujuk kurva katalog pabrikan.</p>
  <h4>Keterkaitan</h4><p>Membantu pemilihan port G1/8, G1/4, atau G1/2.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan angka Q_n katalog langsung dengan kebutuhan aliran puncak tanpa margin.</p>
  </details>
  <details>
  <summary><h3>D. Kebocoran Internal dan Pengaruh Pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi pengaruh seal kering dan partikel aus terhadap kebocoran port buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi pengaruh seal kering dan partikel aus terhadap kebocoran port buang.</p>
  <h4>Poin bahasan</h4><p>Mayoritas katup modern dirancang tanpa pelumasan (oil-free) dengan grease pabrik. Sekali pelumas tambahan dari lubricator dimasukkan, grease awal terbilas sehingga sistem harus dilumasi terus-menerus.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebocoran silang internal adalah aliran udara dari port suplai 1 langsung keluar ke port buang 3 atau 5 (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Laju rugi energi P_loss approx p_1 · Q_leak.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu katup aus yang bocor 5 NL/min pada 6 bar selama 24 jam membuang 7.200 NL udara gratis per hari. Latihan: hitung biaya tahunan jika 1.000 NL bernilai Rp350.</p>
  <h4>Batas Cakupan</h4><p>Membahas perawatan katup pneumatik dasar; rancangan sistem udara bebas oli ada di buku persiapan udara.</p>
  <h4>Keterkaitan</h4><p>Terkait dengan pemeriksaan pra-start pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengaktifkan oil lubricator secara tidak sengaja pada katup pre-lubricated.</p>
  </details>
  <details>
  <summary><h3>E. Waktu Respons Switching dan Tekanan Pilot Minimum</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menilai keterlambatan buka-tutup katup serta ambang tekanan pilot agar spool berpindah penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai keterlambatan buka-tutup katup serta ambang tekanan pilot agar spool berpindah penuh.</p>
  <h4>Poin bahasan</h4><p>Katup pilot internal mengambil udara dari port 1 untuk menggeser spool. Jika tekanan suplai jatuh di bawah tekanan pilot minimum, katup akan berhenti di tengah posisi dan membocorkan udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan pilot minimum p_pilot_min adalah ambang bawah tekanan untuk menggerakkan spool penuh melawan pegas (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_siklus_katup = t_tunda_pilot + t_geser_spool.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup 5/2 dengan p_pilot_min 2,5 bar tidak boleh dipakai dalam mode pilot internal pada rangkaian bertekanan 1,8 bar. Latihan: sebutkan solusi suplai udara jika tekanan kerja aktuator hanya 1,5 bar.</p>
  <h4>Batas Cakupan</h4><p>Membahas karakteristik pneumatik murni; waktu tunda solenoid dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjaga kepastian pindah posisi pada rangkaian kaskade Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan katup pilot internal ke suplai bertekanan lebih rendah dari spesifikasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Katup 2/2 dan 3/2: Isolasi dan Penggerak Kerja Tunggal</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas fungsi katup penutup 2/2 dan katup buang 3/2 sebagai penggerak dasar dan pembuat sinyal.</p>
  <details>
  <summary><h3>A. Katup 2/2 Normally Closed (NC) dan Normally Open (NO)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan penerapan katup dua port untuk mematikan atau meneruskan suplai udara tanpa saluran buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan penerapan katup dua port untuk mematikan atau meneruskan suplai udara tanpa saluran buang.</p>
  <h4>Poin bahasan</h4><p>Katup 2/2 hanya membuka atau menutup satu jalur aliran sehingga tidak membuang tekanan terperangkap di sisi hilir. Komponen ini ideal sebagai keran isolasi atau fungsi tiup udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Status normally closed (NC) menutup aliran saat tidak aktif, sedangkan normally open (NO) membuka (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Status katup 2/2 NC: 0 → port 1 terblokir; 1 → jalur 1 ke 2 terhubung.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat mesin tiup botol berhenti, katup 2/2 NC memutus suplai nosel sehingga udara tidak terbuang sia-sia. Latihan: jelaskan bahaya memakai katup 2/2 untuk menggerakkan silinder kerja tunggal.</p>
  <h4>Batas Cakupan</h4><p>Membahas katup 2/2 untuk pneumatik tekanan rendah; tidak mencakup katup kontrol uap industri.</p>
  <h4>Keterkaitan</h4><p>Bandingkan dengan katup 3/2 pada subbab berikutnya.</p>
  <h4>Kesalahan umum</h4><p>Memakai katup 2/2 untuk silinder kerja tunggal sehingga piston tidak bisa kembali.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kerja Katup 3/2 NC dan Fungsi Pembuangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis jalur perpindahan antara pengisian tekanan dan pembuangan atmosfer pada katup 3/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis jalur perpindahan antara pengisian tekanan dan pembuangan atmosfer pada katup 3/2.</p>
  <h4>Poin bahasan</h4><p>Katup 3/2 menambahkan port buang (3) agar ruang silinder atau jalur pilot bisa kembali ke tekanan atmosfer saat sinyal diputus. Fungsi inilah yang membuat katup 3/2 wajib dipakai untuk kontrol silinder kerja tunggal dan limit switch.</p>
  <h4>Definisi &amp; notasi</h4><p>Kondisi normal 3/2 NC menutup port 1 dan menghubungkan port kerja 2 ke port buang 3 (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktif: 1→2 (3 tertutup); Normal: 2→3 (1 tertutup).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika tombol 3/2 NC dilepas, tekanan 6 bar di silinder kerja tunggal keluar melalui port 3 sehingga pegas menarik piston mundur. Latihan: gambarkan arah aliran katup 3/2 NO saat tidak ditekan.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi pneumatik murni; integrasi tombol darurat listrik dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menjadi komponen pembentuk sinyal pada logika AND/OR Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menukar port 1 dan port 3 sehingga udara terus menyembur dari lubang buang.</p>
  </details>
  <details>
  <summary><h3>C. Katup Rol Mekanik dan Idle Return Lever</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih penggerak rol satu arah untuk menghindari sinyal mekanis menetap yang mengunci katup utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih penggerak rol satu arah untuk menghindari sinyal mekanis menetap yang mengunci katup utama.</p>
  <h4>Poin bahasan</h4><p>Pada rangkaian berurutan, batang silinder yang melintasi tengah langkah dapat menekan rol katup. Idle return lever hanya memicu katup saat bergerak satu arah dan melipat bebas saat kembali.</p>
  <h4>Definisi &amp; notasi</h4><p>Rol satu arah (roller lever with idle return) mengubah aktuasi dua arah menjadi pulsa sinyal searah (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal aktif hanya saat v_cam searah sudut ungkit lever.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder A menekan katup rol 2S1 hanya saat maju untuk memulai langkah B+, dan melewatinya tanpa memicu saat mundur. Latihan: jelaskan masalah yang muncul jika rol biasa dipakai pada pemicu tengah langkah.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada deteksi mekanis pneumatik; sensor magnet non-kontak dibahas di Bab 5.</p>
  <h4>Keterkaitan</h4><p>Membantu pencegahan konflik sinyal sebelum metode kaskade di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang rol mekanik terlalu kaku hingga batang cam membengkokkan tuas katup.</p>
  </details>
  <details>
  <summary><h3>D. Katup 3/2 Manual Tombol Tekan dan Selektor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan penggerak operator seperti push button, mushroom stop, dan tuas pengunci.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan penggerak operator seperti push button, mushroom stop, dan tuas pengunci.</p>
  <h4>Poin bahasan</h4><p>Penggerak manual mengatur interaksi operator dengan sistem pneumatik seperti start siklus, pemilihan mode, dan penghentian manual. Tuas pengunci mempertahankan posisi tanpa perlu ditahan tangan.</p>
  <h4>Definisi &amp; notasi</h4><p>Tombol pengunci (detent) menahan posisi katup sampai diputar atau ditarik ulang secara sengaja (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aktuasi sesaat (momentary) → pegas kembali; aktuasi tetap (latched) → detent mekanis.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu tombol push button 3/2 NC memberi pulsa start sesaat, sedangkan selektor 3/2 mengatur mode satu siklus atau kontinu. Latihan: pilih jenis tombol untuk fungsi isolasi udara manual.</p>
  <h4>Batas Cakupan</h4><p>Membahas penggerak manual pneumatik dasar; prosedur LOTO lengkap ada di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menjadi antarmuka operator pada kontrol dua tangan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tombol pengunci untuk fungsi start yang membutuhkan pelepas otomatis.</p>
  </details>
  <details>
  <summary><h3>E. Pemasangan Exhaust Filter dan Pencegahan Kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi lubang buang katup 3/2 dari masuknya debu dan percikan cairan saat fase pengosongan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi lubang buang katup 3/2 dari masuknya debu dan percikan cairan saat fase pengosongan.</p>
  <h4>Poin bahasan</h4><p>Saat katup berpindah, laju aliran udara keluar melambat hingga tekanan ruang sama dengan atmosfer, namun debu sekitar dapat tersedot jika terjadi denyut tekanan negatif. Sintered bronze muffler meredam derau sekaligus menyaring partikel.</p>
  <h4>Definisi &amp; notasi</h4><p>Peredam suara (muffler) menurunkan tingkat kebisingan buang sekaligus membatasi aliran partikel balik (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penurunan derau umum muffler standar sekitar 15–25 dB(A) tergantung laju aliran.</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa muffler, semburan udara 6 bar dari port 3 mencapai lebih dari 95 dB(A) yang melelahkan operator. Latihan: sebutkan gejala pada gerak silinder jika muffler tersumbat oli.</p>
  <h4>Batas Cakupan</h4><p>Membahas aksesori port buang lokal; manajemen bising pabrik dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke kendali laju buang di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan muffler tersumbat debu sehingga waktu buang silinder melambat tajam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Katup 5/2 dan 5/3 untuk Silinder Kerja Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas katup 5/2 monostabil dan bistabil serta fungsi posisi tengah pada katup 5/3.</p>
  <details>
  <summary><h3>A. Katup 5/2 Single-Pilot (Monostabil) Kembali Pegas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis perilaku fail-safe kembali ke posisi awal ketika sinyal pilot terputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis perilaku fail-safe kembali ke posisi awal ketika sinyal pilot terputus.</p>
  <h4>Poin bahasan</h4><p>Katup 5/2 monostabil memiliki satu penggerak pilot di port 14 dan pegas kembali di sisi berlawanan. Jika udara sinyal hilang, katup otomatis mengembalikan silinder ke posisi mundur aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Monostabil berarti katup hanya memiliki satu posisi stabil tanpa kehadiran sinyal kontrol (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Sinyal 14 = 1 → jalur 1 ke 4 dan 2 ke 3; sinyal 14 = 0 → jalur 1 ke 2 dan 4 ke 5.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada penjepit benda kerja yang harus terbuka saat tekanan sinyal hilang, katup 5/2 monostabil lebih sesuai dibandingkan bistabil. Latihan: jelaskan kekurangan monostabil pada sinyal start sesaat.</p>
  <h4>Batas Cakupan</h4><p>Membahas logika pneumatik murni; jenis koil AC/DC solenoid dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Dipakai pada rangkaian dasar di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memakai monostabil tanpa self-holding ketika tombol start hanya ditekan sebentar.</p>
  </details>
  <details>
  <summary><h3>B. Katup 5/2 Double-Pilot (Bistabil) dengan Memori</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memanfaatkan sifat penyimpanan status katup bistabil terhadap pulsa sinyal sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memanfaatkan sifat penyimpanan status katup bistabil terhadap pulsa sinyal sesaat.</p>
  <h4>Poin bahasan</h4><p>Katup 5/2 bistabil memiliki dua port pilot (12 dan 14) tanpa pegas kembali sehingga tetap bertahan di posisi terakhir walau sinyal dihilangkan. Fungsi ini bekerja seperti memori mekanis flip-flop.</p>
  <h4>Definisi &amp; notasi</h4><p>Bistabil menahan posisi kerja terakhir hingga pulsa lawan hadir pada port pilot seberang (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Set: pulsa 14 mengaktifkan 1→4; Reset: pulsa 12 mengaktifkan 1→2 (syarat: tidak bersamaan).</p>
  <h4>Contoh &amp; latihan</h4><p>Tombol start 1S1 memberi pulsa 0,3 s ke port 14 dan silinder tetap maju sampai sensor ujung 1S2 memberi pulsa ke port 12. Latihan: apa yang terjadi jika port 12 dan 14 sama-sama bertekanan?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip memori pneumatik; pemecahan sinyal menetap ada di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Komponen utama pada rangkaian urutan otomatis Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan sinyal pilot port 14 aktif terus saat mencoba memicu port 12.</p>
  </details>
  <details>
  <summary><h3>C. Katup 5/3 Closed Center (Semua Port Tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan penghentian darurat sementara silinder kerja ganda menggunakan posisi tengah tertutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penghentian darurat sementara silinder kerja ganda menggunakan posisi tengah tertutup.</p>
  <h4>Poin bahasan</h4><p>Katup 5/3 closed center memutus hubungan antara suplai, kerja, dan buang ketika kedua sinyal kontrol tidak aktif. Udara terperangkap di kedua sisi silinder sehingga beban dapat ditahan sebentar.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi tengah tertutup menyekat kelima port agar tidak ada aliran masuk maupun keluar (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Status tengah: port 1, 2, 3, 4, 5 seluruhnya terblokir.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mengangkat komponen ringan lalu berhenti sementara, katup closed center menahan posisi meski tetap ada kompresibilitas udara. Latihan: mengapa closed center tidak menjamin penguncian presisi jangka panjang?</p>
  <h4>Batas Cakupan</h4><p>Fokus pada posisi tengah pneumatik; pengunci batang mekanis dibahas singkat di Bab 18.</p>
  <h4>Keterkaitan</h4><p>Dibandingkan dengan dua tipe posisi tengah lain pada subbab 8.4 dan 8.5.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan closed center sebagai pengaman tunggal untuk menahan beban di atas pekerja.</p>
  </details>
  <details>
  <summary><h3>D. Katup 5/3 Exhaust Center (Port Kerja Terbuang)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih posisi tengah terbuang saat batang silinder perlu digerakkan bebas dengan tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih posisi tengah terbuang saat batang silinder perlu digerakkan bebas dengan tangan.</p>
  <h4>Poin bahasan</h4><p>Pada katup 5/3 exhaust center, kedua port kerja (2 dan 4) terhubung ke port buang (3 dan 5) sedangkan suplai 1 tertutup. Batang piston kehilangan gaya dorong sehingga mudah disetel manual.</p>
  <h4>Definisi &amp; notasi</h4><p>Posisi exhaust center menghilangkan tekanan kerja kedua sisi silinder secara bersamaan (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Status tengah: 1 terblokir, 2→3 terbuka, 4→5 terbuka.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat proses penggantian cetakan, operator dapat mendorong silinder penahan ke samping tanpa harus melepas selang. Latihan: jelaskan risiko memakai exhaust center pada silinder vertikal berbeban berat.</p>
  <h4>Batas Cakupan</h4><p>Membahas fungsi katup 5/3 standar; standar energi tersimpan dibahas lengkap di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan pressure center di subbab 8.5.</p>
  <h4>Kesalahan umum</h4><p>Memakai exhaust center untuk silinder angkat vertikal tanpa rem mekanis.</p>
  </details>
  <details>
  <summary><h3>E. Katup 5/3 Pressure Center (Kedua Port Bertekanan)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis keseimbangan tekanan pada silinder kerja ganda saat posisi tengah diberi suplai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis keseimbangan tekanan pada silinder kerja ganda saat posisi tengah diberi suplai.</p>
  <h4>Poin bahasan</h4><p>Katup 5/3 pressure center menyalurkan suplai 1 ke port 2 dan 4 sekaligus sehingga kedua sisi piston bertekanan. Karena luas sisi belakang lebih besar, silinder batang tunggal cenderung bergerak maju pelan.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya sisa saat kedua sisi bertekanan sama adalah F_sisa = p · A_rod (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_sisa = p · (pi · d_rod^2 / 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder batang d = 20 mm pada 6 bar menghasilkan gaya dorong maju sisa sebesar 188 N ketika kedua port tertekan. Latihan: hitung gaya sisa bila diameter batang 25 mm pada 5 bar.</p>
  <h4>Batas Cakupan</h4><p>Membahas karakteristik dinamis posisi tengah; tidak mencakup katup proporsional.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian perbandingan tiga tipe katup 5/3.</p>
  <h4>Kesalahan umum</h4><p>Menyangka pressure center akan selalu mengunci silinder batang tunggal di posisi diam.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Katup Logika Pneumatik: Shuttle (OR) dan Dual-Pressure (AND)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan elemen logika murni berbasis udara tanpa listrik untuk penggabungan dan syarat ganda sinyal.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Shuttle Valve (Fungsi Logika OR)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan mekanisme bola/poppet penggeser dalam meneruskan tekanan tertinggi dari dua sumber input.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme bola/poppet penggeser dalam meneruskan tekanan tertinggi dari dua sumber input.</p>
  <h4>Poin bahasan</h4><p>Shuttle valve memiliki dua input (X dan Y) dan satu output (A). Tekanan yang masuk dari salah satu sisi mendorong elemen perapat menutup sisi lawan sehingga kedua sumber tidak saling membuang udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan logika shuttle valve adalah A = X OR Y untuk sinyal tekanan positif (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika X = 1 atau Y = 1 maka A = 1; output selalu mengikuti tekanan yang lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin press kecil dapat diaktifkan dari tombol depan 1S1 atau tombol samping 1S2 lewat satu shuttle valve menuju port 14. Latihan: jelaskan apa yang terjadi jika dua sumber disambung langsung memakai fitting T.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi OR dua input; jaringan banyak input disusun secara bertingkat.</p>
  <h4>Keterkaitan</h4><p>Berbeda dari fungsi AND pada subbab 9.2.</p>
  <h4>Kesalahan umum</h4><p>Mengganti shuttle valve dengan sambungan T biasa yang membuang udara lewat tombol tidak aktif.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Kerja Dual-Pressure Valve (Fungsi Logika AND)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis syarat tekanan simultan pada kedua port masukan agar output aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis syarat tekanan simultan pada kedua port masukan agar output aktif.</p>
  <h4>Poin bahasan</h4><p>Dual-pressure valve menahan saluran keluar tertutup ketika hanya satu input yang bertekanan. Output baru mengalir ketika tekanan hadir di kedua input secara bersamaan.</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan logika dual-pressure valve adalah A = X AND Y (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jika X = 1 dan Y = 1 maka A = 1; jika tekanan berbeda, sisi tekanan rendah yang diteruskan.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memastikan benda kerja sudah terjepit sebelum bor turun, sinyal sensor klem dan tombol jalan dihubungkan ke katup AND. Latihan: sebutkan dampak bila salah satu input hanya 0 bar.</p>
  <h4>Batas Cakupan</h4><p>Membahas komponen logika AND dasar; syarat anti-tie-down waktu dibahas di Bab 11.</p>
  <h4>Keterkaitan</h4><p>Dipakai dalam interlocking mekanis pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan output tekanan lebih tinggi apabila input X = 6 bar dan Y = 3 bar.</p>
  </details>
  <details>
  <summary><h3>C. Susunan Bertingkat untuk Multi-Input Logika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang kombinasi seri dan paralel katup OR serta AND untuk tiga atau lebih syarat sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang kombinasi seri dan paralel katup OR serta AND untuk tiga atau lebih syarat sinyal.</p>
  <h4>Poin bahasan</h4><p>Satu katup logika hanya menerima dua masukan. Untuk tiga sinyal syarat, dua buah katup disusun bertingkat dengan keluaran tahap pertama menjadi masukan tahap kedua.</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk N masukan independen, dibutuhkan (N - 1) katup logika sejenis (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>A = (X1 AND X2) AND X3 memerlukan dua katup dual-pressure.</p>
  <h4>Contoh &amp; latihan</h4><p>Syarat operasi aman dengan pintu tertutup, benda terjepit, dan tombol tekan aktif membutuhkan dua katup AND berurutan. Latihan: hitung jumlah shuttle valve untuk empat tombol pemicu jarak jauh.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan logika kombinasional pneumatik sederhana; logika kompleks beralih ke PLC (Buku 11).</p>
  <h4>Keterkaitan</h4><p>Diterapkan pada penulisan blok sinyal kaskade di Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Memasang terlalu banyak katup seri tanpa memperhitungkan jatuh tekan kumulatif.</p>
  </details>
  <details>
  <summary><h3>D. Fungsi Logika NOT Menggunakan Katup 3/2 NO</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan katup normally open untuk membalik status sinyal pneumatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan katup normally open untuk membalik status sinyal pneumatik.</p>
  <h4>Poin bahasan</h4><p>Katup 3/2 NO berpenggerak pilot mengalirkan tekanan keluar saat pilot kosong, dan memutus sekaligus membuang udara saat pilot bertekanan. Hal ini merealisasikan negasi sinyal tanpa listrik.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi NOT menghasilkan A = NOT X pada cabang kontrol pneumatik (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>X = 0 → A = 1 (1→2); X = 1 → A = 0 (2→3).</p>
  <h4>Contoh &amp; latihan</h4><p>Sensor tekan keberadaan part di meja memberi sinyal ke pilot 3/2 NO untuk memblokir gerak silinder pendorong bila meja masih penuh. Latihan: tuliskan tabel kebenaran gabungan AND dengan satu input NOT.</p>
  <h4>Batas Cakupan</h4><p>Membahas negasi tunggal sederhana; tidak membahas sintesis logika Karnaugh mendalam.</p>
  <h4>Keterkaitan</h4><p>Bekerja sama dengan shuttle dan dual-pressure dalam rangkaian interlock.</p>
  <h4>Kesalahan umum</h4><p>Lupa menghubungkan suplai port 1 pada katup 3/2 NO yang berfungsi sebagai inverter.</p>
  </details>
  <details>
  <summary><h3>E. Efek Jatuh Tekan dan Waktu Tunda pada Rantai Logika</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung keterlambatan transmisi sinyal pneumatik akibat rantai katup dan panjang selang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung keterlambatan transmisi sinyal pneumatik akibat rantai katup dan panjang selang.</p>
  <h4>Poin bahasan</h4><p>Kecepatan rambat pulsa tekanan udara berkisar pada kecepatan suara tetapi diperlambat oleh pengisian volume internal selang dan katup. Rantai lebih dari tiga tingkat perlu diperiksa responsnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu tunda perambatan t_d ditentukan oleh panjang saluran L dan volume beban yang diisi (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_d_total = sum(L_i / v_sinyal) + sum(t_isi_katup_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Saluran sinyal 4 m dengan kecepatan rambat efektif sekitar 200 m/s ditambah dua katup 15 ms memberi tunda total sekitar 50 ms. Latihan: hitung tunda jika panjang saluran 8 m dengan tiga katup.</p>
  <h4>Batas Cakupan</h4><p>Membahas estimasi waktu tunda logika pneumatik; tidak mencakup simulasi CFD transien.</p>
  <h4>Keterkaitan</h4><p>Penting untuk penyetelan kontrol dua tangan Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan katup AND jauh dari tombol penggerak sehingga pulsa sinkron terdistorsi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Katup Waktu (Timer) dan Kontrol Penundaan Pneumatik</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara menciptakan jeda gerak tanpa komponen elektronik memakai kombinasi check valve, restriktor, dan reservoir.</p>
  <details>
  <summary><h3>A. Arsitektur Pneumatik Time Delay Valve</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguraikan tiga elemen pembentuk tunda waktu: jarum pengatur, reservoir udara, dan katup 3/2 pilot.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan tiga elemen pembentuk tunda waktu: jarum pengatur, reservoir udara, dan katup 3/2 pilot.</p>
  <h4>Poin bahasan</h4><p>Udara sinyal mengalir perlahan melewati pembatas aliran menuju tangki kecil (reservoir). Begitu tekanan di tangki mencapai ambang pindah pilot, katup 3/2 bergeser meneruskan sinyal ke aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Konstanta waktu pengisian reservoir ditentukan oleh hambatan restriksi dan volume tangki (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_delay proporsional terhadap V_reservoir / C_orifice.</p>
  <h4>Contoh &amp; latihan</h4><p>Tangki 100 cm^3 yang diisi melewati celah jarum kecil mencapai 4 bar dalam waktu sekitar 3,2 s sebelum memicu katup 3/2. Latihan: jelaskan efek memperbesar volume tangki dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Membahas timer pneumatik mekanis; timer digital PLC dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk jeda pengepresan atau pendinginan di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan suplai udara lembap menyumbat lubang jarum timer sehingga waktu melenceng.</p>
  </details>
  <details>
  <summary><h3>B. Timer ON-Delay (Normal Tertutup)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan penundaan hidup agar sinyal aktif hanya setelah tombol atau sensor ditahan selama waktu t.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan penundaan hidup agar sinyal aktif hanya setelah tombol atau sensor ditahan selama waktu t.</p>
  <h4>Poin bahasan</h4><p>Pada tipe ON-delay, check valve menutup saat pengisian sehingga udara wajib melewati jarum pengatur. Saat sinyal hilang, udara langsung keluar cepat melalui check valve sehingga reset seketika.</p>
  <h4>Definisi &amp; notasi</h4><p>ON-delay menunda transisi 0→1 sebesar t_d namun mengembalikan 1→0 tanpa jeda (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kondisi output = 1 bila input = 1 terus menerus selama t ≥ t_d.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder penjepit menahan lem selama 4 s sebelum sensor menekan pemicu langkah mundur otomatis. Latihan: sebutkan manfaat reset cepat jika operator melepas tombol sebelum 4 s.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada jeda pneumatic single-acting pilot; tidak membahas timer elektrikal.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan pembahasan OFF-delay di subbab 10.3.</p>
  <h4>Kesalahan umum</h4><p>Memasang check valve terbalik sehingga penundaan justru terjadi saat pembuangan.</p>
  </details>
  <details>
  <summary><h3>C. Timer OFF-Delay (Penundaan Mati)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menahan sinyal keluar tetap aktif beberapa detik setelah sinyal masukan berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menahan sinyal keluar tetap aktif beberapa detik setelah sinyal masukan berhenti.</p>
  <h4>Poin bahasan</h4><p>Dengan membalik arah check valve terhadap ON-delay, reservoir terisi cepat namun harus mengosongkan diri perlahan melalui celah jarum. Output tetap menyala selama tekanan tangki di atas ambang reset.</p>
  <h4>Definisi &amp; notasi</h4><p>OFF-delay meneruskan transisi 0→1 seketika tetapi menunda transisi 1→0 (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_hold ditentukan oleh waktu buang tangki dari p_max ke p_reset.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah sensor bagian lewat, katup tiup pembersih tetap menyala 1,5 s guna memastikan serpihan benar-benar hilang. Latihan: bandingkan posisi check valve antara ON-delay dan OFF-delay.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada aplikasi durasi pendek di bawah 30 detik.</p>
  <h4>Keterkaitan</h4><p>Berguna untuk fungsi anti-tie-down dan durasi tiup.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan OFF-delay pneumatik untuk waktu tunda lebih dari 60 detik yang tidak stabil.</p>
  </details>
  <details>
  <summary><h3>D. Akurasi Pengulangan dan Sensitivitas Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengukur penyimpangan durasi timer saat tekanan suplai pabrik berubah-ubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengukur penyimpangan durasi timer saat tekanan suplai pabrik berubah-ubah.</p>
  <h4>Poin bahasan</h4><p>Timer pneumatik tidak memiliki basis waktu kristal seperti timer elektronik. Fluktuasi tekanan suplai mengubah kecepatan pengisian sehingga jeda waktu dapat bergeser 5% hingga 15%.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengulangan (repeatability) waktu tunda sangat bergantung pada kestabilan regulator tekanan lokal (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Delta_t / t_nom meningkat tajam bila p_suplai tidak diregulasi terpisah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan turun dari 6,0 bar ke 5,0 bar, timer yang diset 5,0 s dapat melambat hingga sekitar 5,8 s. Latihan: sebutkan cara meningkatkan stabilitas waktu timer tanpa mengganti sistem ke listrik.</p>
  <h4>Batas Cakupan</h4><p>Analisis kepekaan dasar; pemodelan transien gas isotermal penuh diabaikan.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pertimbangan beralih ke elektro-pneumatik di Buku 11.</p>
  <h4>Kesalahan umum</h4><p>Memakai timer pneumatik untuk proses takaran presisi tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Menghasilkan Pulsa Pendek (One-Shot Pneumatik)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merancang rangkaian kombinasi katup 3/2 NO dan timer untuk mengubah sinyal menetap menjadi pulsa tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merancang rangkaian kombinasi katup 3/2 NO dan timer untuk mengubah sinyal menetap menjadi pulsa tunggal.</p>
  <h4>Poin bahasan</h4><p>Untuk mencegah sinyal tetap mengganggu langkah balik katup 5/2 bistabil, sebuah one-shot valve hanya meneruskan tekanan sejenak lalu memutusnya otomatis saat tangki kecil terisi penuh.</p>
  <h4>Definisi &amp; notasi</h4><p>One-shot pneumatik memanfaatkan elemen 3/2 NO tertunda untuk memotong sinyal masukan setelah durasi pulsa t_p (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_p berkisar antara 0,15 s hingga 0,4 s untuk memastikan spool bistabil berpindah penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Sinyal dari tombol manual yang ditahan 5 s diubah menjadi pulsa 0,3 s ke port 14 sehingga silinder tetap bisa kembali otomatis. Latihan: gambarkan susunan check valve, tangki, dan 3/2 NO untuk fungsi pulsa ini.</p>
  <h4>Batas Cakupan</h4><p>Menyajikan alternatif sinyal pulsa sebelum pengenalan sistem kaskade Bab 16.</p>
  <h4>Keterkaitan</h4><p>Mencegah konflik pada rangkaian dua silinder di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memotong durasi pulsa terlalu singkat sehingga spool katup 5/2 tidak bergerak tuntas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kontrol Dua Tangan (Two-Hand Control) dan Anti-Tie-Down</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rangkaian pengaman dua tangan pneumatik untuk menjaga tangan operator di luar zona bahaya saat langkah kerja.</p>
  <details>
  <summary><h3>A. Prinsip Keselamatan Kontrol Dua Tangan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan syarat dasar dua tombol serentak dan pelepasan otomatis dalam rangka melindungi operator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan syarat dasar dua tombol serentak dan pelepasan otomatis dalam rangka melindungi operator.</p>
  <h4>Poin bahasan</h4><p>Rangkaian kontrol dua tangan mengharuskan operator menekan dua katup tombol secara bersamaan agar mesin dapat bekerja. Jarak pemasangan tombol dirancang cukup lebar sehingga tidak dapat ditekan satu lengan.</p>
  <h4>Definisi &amp; notasi</h4><p>Prinsip sinkronisitas dua tangan mewajibkan kedua tombol ditekan dalam jendela waktu Delta_t ≤ 0,5 s sesuai ISO 13851:2019 (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jarak minimum antar tombol dan jarak aman zona bahaya dihitung dari kecepatan jangkauan tangan 1,6 m/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika waktu berhenti mesin 0,4 s, jarak aman minimum menuju zona jepit adalah 1,6 x 0,4 = 0,64 m. Latihan: hitung jarak aman jika waktu henti 0,25 s.</p>
  <h4>Batas Cakupan</h4><p>Hanya membahas rangkaian kontrol dua tangan pneumatik; SIL/PL dan ISO 13849-1:2023 dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menggunakan logika AND dari Bab 9 bersama fungsi timer dari Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memasang dua tombol terlalu rapat sehingga operator bisa menekannya dengan satu tangan.</p>
  </details>
  <details>
  <summary><h3>B. Mengapa Katup AND Sederhana Tidak Cukup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis celah manipulasi pengikatan satu tombol apabila hanya memakai dual-pressure valve tunggal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis celah manipulasi pengikatan satu tombol apabila hanya memakai dual-pressure valve tunggal.</p>
  <h4>Poin bahasan</h4><p>Jika rangkaian hanya menggunakan satu dual-pressure valve, operator bisa mengikat atau mengganjal satu tombol terus-menerus lalu bekerja dengan satu tangan bebas. Praktik ini menghilangkan fungsi keselamatan mesin.</p>
  <h4>Definisi &amp; notasi</h4><p>Anti-tie-down adalah mekanisme yang mencegah siklus berjalan bila salah satu tombol tertahan sebelum tombol lain ditekan (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat gagal aman: jika (S1 = 1 dan S2 = 0) selama t lebih dari 0,5 s, output dikunci ke 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada percobaan uji ganjal, S1 ditekan lebih dahulu selama 2 s lalu S2 ditekan; rangkaian AND biasa tetap jalan sedangkan modul anti-tie-down memblokir. Latihan: jelaskan tindakan reset yang dibutuhkan setelah salah satu tombol lepas.</p>
  <h4>Batas Cakupan</h4><p>Membahas pembuktian fungsional rangkaian pneumatik; tidak membahas audit keselamatan pabrik menyeluruh.</p>
  <h4>Keterkaitan</h4><p>Menjadi alasan penambahan rangkaian memori/timer di subbab 11.3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap penggunaan dua tombol 3/2 NC yang dihubungkan ke katup AND sudah berstatus anti-tie-down.</p>
  </details>
  <details>
  <summary><h3>C. Blok Anti-Tie-Down Pneumatik Terintegrasi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menguraikan cara kerja reservoir pemutus dan katup spool khusus dalam modul kontrol dua tangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan cara kerja reservoir pemutus dan katup spool khusus dalam modul kontrol dua tangan.</p>
  <h4>Poin bahasan</h4><p>Modul anti-tie-down komersial memuat dua jalur masukan dengan ruang penundaan internal sekitar 0,5 s. Bila kedua sinyal tidak hadir serentak dalam batas waktu tersebut, port buang terbuka sehingga tekanan tidak diteruskan ke aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinkronisitas pulsa mensyaratkan selisih waktu aktif dua sinyal tombol tidak melebihi batas t_sync (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Output = 1 jika dan hanya jika |t_1 - t_2| ≤ 0,5 s serta kedua tombol terus ditahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila operator menekan tombol kiri pada t = 0,0 s dan kanan pada t = 0,3 s, selisih 0,3 s memenuhi batas sehingga silinder press turun. Latihan: tentukan status output jika tombol kanan baru ditekan pada t = 0,8 s.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan modul pneumatik satu blok; tidak merancang ulang komponen bersertifikasi keselamatan internal.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke fitur penghentian instan saat satu tombol dilepas di subbab 11.4.</p>
  <h4>Kesalahan umum</h4><p>Menyetel panjang selang tombol kiri jauh lebih panjang daripada tombol kanan sehingga timbul beda fasa.</p>
  </details>
  <details>
  <summary><h3>D. Release-to-Stop dan Pencegahan Restart Otomatis</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan silinder berhenti atau kembali aman seketika ketika salah satu tombol dilepas di tengah langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan silinder berhenti atau kembali aman seketika ketika salah satu tombol dilepas di tengah langkah.</p>
  <h4>Poin bahasan</h4><p>Pelepasan satu tombol saja harus segera membuang tekanan sinyal penggerak agar silinder press tidak melanjutkan gerak berbahaya. Untuk memulai siklus baru, kedua tombol wajib dilepas penuh terlebih dahulu.</p>
  <h4>Definisi &amp; notasi</h4><p>Fungsi pencegahan start ulang mengharuskan reset logika (S1 = 0 AND S2 = 0) sebelum pulsa baru diakui (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelah gangguan lepas-satu-tombol: syarat start ulang adalah S1 = 0 dan S2 = 0.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat operator melepas tangan kanan untuk meraih benda kerja di tengah langkah, silinder segera berhenti dan kembali ke atas. Latihan: mengapa kedua tombol harus dilepas dulu sebelum bisa menekan lagi?</p>
  <h4>Batas Cakupan</h4><p>Membahas logika dasar pneumatik; sistem penghentian darurat kategori 1–3 ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Dipasangkan dengan katup 5/2 monostabil dari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan katup 5/2 bistabil untuk fungsi press tangan tanpa jalur reset otomatis.</p>
  </details>
  <details>
  <summary><h3>E. Interlock Pelindung Pintu Mekanis Tingkat Rangkaian</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyambungkan katup batas mekanis pada pintu pelindung sebagai syarat seri suplai sinyal kontrol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyambungkan katup batas mekanis pada pintu pelindung sebagai syarat seri suplai sinyal kontrol.</p>
  <h4>Poin bahasan</h4><p>Selain dua tombol, penutup pengaman mekanis dapat menekan katup 3/2 NC bertuas rol ketika pintu tertutup rapat. Udara pilot hanya tersedia menuju rangkaian kendali apabila pintu berada di posisi aman.</p>
  <h4>Definisi &amp; notasi</h4><p>Interlock mekanis seri memutus suplai udara kendali secara fisik saat pengaman terbuka (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Suplai_kontrol = P_sumber AND Status_pintu_tertutup.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika pintu pelindung dibuka 5 mm, katup rol 3/2 langsung membuang tekanan pilot ke atmosfer sehingga seluruh tombol start tidak berfungsi. Latihan: sebutkan mengapa interlock harus dipasang pada jalur pilot atau suplai utama dengan mempertimbangkan risiko jatuh beban.</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar rangkaian pneumatik; desain pengaman listrik terintegrasi ada di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan elemen pengaman operasional sebelum masuk rangkaian aplikasi.</p>
  <h4>Kesalahan umum</h4><p>Mengganti tuas rol pintu pengaman dengan klip kawat oleh operator agar siklus lebih cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Rangkaian Dasar: Cylinder Clamping dan Kontrol Tekanan Ganda</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyusun rangkaian penjepitan benda kerja yang aman, stabil, dan hemat energi menggunakan katup dasar.</p>
  <details>
  <summary><h3>A. Rangkaian Clamping Langsung vs Tak Langsung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih antara pengendalian langsung oleh tombol 3/2 atau tak langsung lewat katup utama 5/2.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih antara pengendalian langsung oleh tombol 3/2 atau tak langsung lewat katup utama 5/2.</p>
  <h4>Poin bahasan</h4><p>Silinder berdiameter kecil (bore 20 mm hingga 32 mm) bisa digerakkan langsung oleh katup tombol. Untuk silinder besar atau laju aliran tinggi, gunakan sinyal pilot kecil agar katup 5/2 dipasang tepat di dekat aktuator.</p>
  <h4>Definisi &amp; notasi</h4><p>Kontrol tak langsung memisahkan jalur sinyal kendali dari jalur daya aliran utama (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat aliran langsung: Q_katup_tombol ≥ Q_puncak_silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder penjepit bore 80 mm langkah 50 mm membutuhkan katup G1/4 di dekat silinder yang dipicu tombol mikro G1/8 di panel. Latihan: sebutkan dua keuntungan memakai kontrol tak langsung pada mesin berbingkai lebar.</p>
  <h4>Batas Cakupan</h4><p>Membahas arsitektur dasar penjepitan; perancangan ragum hidrolik tinggi ada di buku hidrolik.</p>
  <h4>Keterkaitan</h4><p>Menerapkan prinsip volume mati minimal dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memasang katup tombol panel kecil untuk menyuplai langsung dua silinder bore 100 mm.</p>
  </details>
  <details>
  <summary><h3>B. Pengaturan Gaya Penjepitan melalui Regulator Sekunder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membatasi gaya jepit benda kerja rapuh agar tidak retak sambil tetap mempertahankan tekanan penuh di bagian lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membatasi gaya jepit benda kerja rapuh agar tidak retak sambil tetap mempertahankan tekanan penuh di bagian lain.</p>
  <h4>Poin bahasan</h4><p>Regulator sekunder ditempatkan khusus pada jalur langkah keluar silinder penjepit. Dengan demikian, gaya jepit turun sesuai kekuatan material benda tanpa mengurangi kecepatan langkah balik atau tenaga silinder lain.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan jepit tereduksi p_clamp diatur oleh regulator cabang dengan relief built-in (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>p_clamp = F_jepit_max / (eta · pi · D^2 / 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menjepit wadah plastik dengan gaya maksimum 350 N memakai silinder bore 40 mm (eta 0,9), tekanan jepit diset ke 3,1 bar. Latihan: hitung tekanan jepit jika gaya maksimum 600 N.</p>
  <h4>Batas Cakupan</h4><p>Membahas kontrol gaya satu cabang; tidak mencakup proporsional tekanan elektronik.</p>
  <h4>Keterkaitan</h4><p>Berpasangan dengan check valve balik untuk langkah mundur cepat.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan tekanan regulator utama seluruh mesin hanya demi mengurangi gaya satu penjepit.</p>
  </details>
  <details>
  <summary><h3>C. Penjepitan Berurutan dengan Pengunci Tekanan (Sequence Valve)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memastikan benda kerja benar-benar terjepit pada tekanan target sebelum aktuator pemrosesan mulai bekerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memastikan benda kerja benar-benar terjepit pada tekanan target sebelum aktuator pemrosesan mulai bekerja.</p>
  <h4>Poin bahasan</h4><p>Sequence valve menutup jalur menuju silinder kedua sampai tekanan pada silinder penjepit mencapai nilai setelan p_set. Hal ini mencegah pemboran atau pemotongan sebelum benda terkunci kuat.</p>
  <h4>Definisi &amp; notasi</h4><p>Katup sekuens membuka pilotnya hanya bila p_clamp ≥ p_set (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Setelan praktis: p_set = 0,85 · p_clamp_nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suplai 6 bar, katup sekuens diset ke 5,0 bar agar silinder bor baru turun setelah gaya jepit stabil di sekitar 5 bar. Latihan: jelaskan risiko jika p_set diset terlalu rendah di angka 1,5 bar.</p>
  <h4>Batas Cakupan</h4><p>Membahas sequence valve pneumatik murni; deteksi dengan sakelar tekanan listrik ada di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Dapat dibandingkan dengan kontrol berbasis sensor posisi di Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menyetel p_set sama dengan tekanan puncak suplai sehingga katup sekuens gagal membuka saat tekanan jaringan turun tipis.</p>
  </details>
  <details>
  <summary><h3>D. Rangkaian Pengaman Retensi Tekanan untuk Benda Kerja</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan pilot-operated check valve agar tekanan jepit tidak langsung hilang saat suplai terputus mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan pilot-operated check valve agar tekanan jepit tidak langsung hilang saat suplai terputus mendadak.</p>
  <h4>Poin bahasan</h4><p>Jika tekanan sumber hilang tiba-tiba, benda kerja di mesin frais bisa terlempar. Check valve yang dikendalikan pilot menahan udara terperangkap di ruang belakang silinder penjepit hingga perintah pelepasan datang.</p>
  <h4>Definisi &amp; notasi</h4><p>Pilot-operated check valve (PO check) hanya terbuka untuk aliran balik ketika sinyal pilot pembuka aktif (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>p_pilot_buka umumnya sekitar 30%–40% dari tekanan kerja yang ditahan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem penjepit 6 bar, udara tetap terkunci pada sisi belakang piston sampai tombol buka mengirim sinyal 2,5 bar ke pilot PO check. Latihan: sebutkan perbedaan PO check dengan katup 5/3 closed center.</p>
  <h4>Batas Cakupan</h4><p>Hanya solusi penahan jangka pendek; tidak menggantikan pengunci mekanis batang untuk beban gantung.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan bahasan energi tersimpan untuk keselamatan di Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang check valve biasa pada port kerja tanpa jalur pelepas sehingga piston terkunci permanen.</p>
  </details>
  <details>
  <summary><h3>E. Penghematan Udara pada Langkah Mundur (Dual-Pressure)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menurunkan tekanan balik silinder yang tidak membawa beban untuk menekan konsumsi udara pabrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tekanan balik silinder yang tidak membawa beban untuk menekan konsumsi udara pabrik.</p>
  <h4>Poin bahasan</h4><p>Pada banyak aplikasi penjepitan atau penandaan, langkah balik hanya mengembalikan massa piston tanpa beban eksternal. Memasang regulator tekanan kedua di jalur balik (misal 3 bar alih-alih 6 bar) memangkas udara terbuang.</p>
  <h4>Definisi &amp; notasi</h4><p>Konsumsi udara langkah mundur berbanding lurus dengan rasio tekanan absolut balik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan_balik = (p_1 - p_2) / (p_1 + p_atm).</p>
  <h4>Contoh &amp; latihan</h4><p>Menurunkan tekanan balik dari 6 bar ke 3 bar mengurangi pemakaian udara langkah balik sekitar (6 - 3)/7 = 42,9%. Latihan: hitung persentase hemat jika tekanan balik turun dari 6 bar ke 2 bar.</p>
  <h4>Batas Cakupan</h4><p>Membahas penghematan tingkat cabang; audit kebocoran seluruh pabrik dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Melengkapi perhitungan konsumsi FAD pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Memakai tekanan balik terlalu rendah hingga silinder gagal kembali cepat saat beban gesek meningkat.</p>
  </details>
  <details>
  <summary><h3>F. Pengujian Kebocoran Statis pada Rangkaian Clamping</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melakukan uji penurunan tekanan guna memastikan penjepit mampu bertahan sepanjang durasi pemesinan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan uji penurunan tekanan guna memastikan penjepit mampu bertahan sepanjang durasi pemesinan.</p>
  <h4>Poin bahasan</h4><p>Setelah instalasi, silinder dijepit lalu suplai diisolasi sementara untuk membaca jarum manometer. Penurunan tekanan yang cepat menandakan kebocoran di fitting, seal piston, atau katup kontrol.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju turun tekanan dP/dt mencerminkan laju kebocoran volumetrik ruang terkunci (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_leak approx (V_terkunci · Delta_p) / (p_atm · Delta_t).</p>
  <h4>Contoh &amp; latihan</h4><p>Ruang 0,5 L yang turun 0,5 bar dalam 10 menit setara kebocoran rata-rata 0,025 NL/min. Latihan: hitung laju bocor jika tekanan turun 1,2 bar dalam 5 menit pada volume sama.</p>
  <h4>Batas Cakupan</h4><p>Uji praktis bengkel; standar uji tekanan produksi massal pabrikan berada di luar cakupan.</p>
  <h4>Keterkaitan</h4><p>Mendukung prosedur commissioning dan troubleshooting pada Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kebocoran aman hanya karena bunyi desis tidak terdengar di ruang bising.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Kontrol Kecepatan: Meter-In, Meter-Out, dan Flow Control</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengajarkan pengendalian kecepatan gerak silinder agar halus, konsisten, dan bebas lonjakan awal (stick-slip).</p>
  <details>
  <summary><h3>A. Anatomi One-Way Flow Control Valve</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjelaskan kombinasi katup jarum (throttle) paralel dengan check valve satu arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan kombinasi katup jarum (throttle) paralel dengan check valve satu arah.</p>
  <h4>Poin bahasan</h4><p>One-way flow control menghambat laju udara hanya dalam satu arah aliran. Saat arah sebaliknya, udara melompati celah jarum lewat check valve yang terbuka penuh tanpa hambatan berarti.</p>
  <h4>Definisi &amp; notasi</h4><p>Check valve terintegrasi memberikan hambatan aliran bebas satu arah dan penyesuaian jarum pada arah lawan (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Simbol satu arah menunjukkan arah penyempitan aliran (dari silinder keluar ke katup).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada pengendalian laju keluar, bagian cek memblokir udara yang dibuang dari silinder sehingga seluruhnya melewati jarum. Latihan: apa akibatnya jika aliran bebas dipasang mengarah keluar silinder?</p>
  <h4>Batas Cakupan</h4><p>Membahas throttle manual sederhana; katup proporsional servo tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Komponen inti untuk pengaturan meter-in dan meter-out di subbab 13.2 dan 13.3.</p>
  <h4>Kesalahan umum</h4><p>Memasang flow control terbalik sehingga laju langkah maju justru ikut tercekik.</p>
  </details>
  <details>
  <summary><h3>B. Metode Meter-Out (Throttling Udara Buang)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan pencekikan pada sisi buang sebagai metode standar paling stabil bagi silinder kerja ganda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan pencekikan pada sisi buang sebagai metode standar paling stabil bagi silinder kerja ganda.</p>
  <h4>Poin bahasan</h4><p>Pada meter-out, udara suplai masuk bebas mendorong piston sementara udara di sisi depan ditahan keluarnya. Tekanan balik lawan (back pressure) menjaga piston bergerak rata tanpa meloncat.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya keseimbangan meter-out: p_1 · A_1 - p_2 · A_2 = F_beban + F_gesek (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tekanan balik efektif menstabilkan kecepatan terutama saat beban berubah atau mengarah searah gerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder pemotong kayu yang mengalami penurunan beban tiba-tiba di ujung potong tetap melaju terkendali berkat bantalan back pressure meter-out. Latihan: sebutkan lokasi pemasangan katup meter-out untuk mengontrol langkah keluar.</p>
  <h4>Batas Cakupan</h4><p>Standar utama untuk silinder kerja ganda; perbandingan khusus kerja tunggal ada di subbab 13.4.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke perbandingan kelemahan meter-in di subbab 13.3.</p>
  <h4>Kesalahan umum</h4><p>Memutar baut jarum meter-out hingga tertutup rapat sehingga tekanan di sisi depan melonjak.</p>
  </details>
  <details>
  <summary><h3>C. Metode Meter-In (Throttling Udara Masuk) dan Risikonya</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi kondisi terbatas pemakaian meter-in dan bahaya fenomena lonjakan stick-slip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi kondisi terbatas pemakaian meter-in dan bahaya fenomena lonjakan stick-slip.</p>
  <h4>Poin bahasan</h4><p>Meter-in menghambat udara yang masuk ke ruang pendorong sementara sisi buang terbuka bebas ke atmosfer. Karena tidak ada bantalan tekanan balik, piston mudah tersendat akibat gesekan diam lalu melompat cepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Stick-slip terjadi saat gaya gesek statis jauh lebih tinggi dari gesek kinetis tanpa peredaman balik (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Saat beban menarik searah gerak (overrunning load), meter-in kehilangan kendali kecepatan penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder vertikal yang turun dengan meter-in dapat jatuh lebih cepat karena berat beban menarik piston sementara udara suplai lambat mengisi ruang belakang. Latihan: kapan meter-in tetap terpaksa dipakai?</p>
  <h4>Batas Cakupan</h4><p>Analisis kualitatif perilaku gerak; simulasi dinamika gesekan Stribeck tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keunggulan meter-out pada mayoritas rangkaian industri.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan meter-in untuk mengendalikan silinder kerja ganda berkecepatan lambat pada posisi vertikal.</p>
  </details>
  <details>
  <summary><h3>D. Kontrol Kecepatan Silinder Kerja Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menetapkan pemasangan flow control untuk silinder kerja tunggal yang tidak memiliki sisi buang terpisah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan pemasangan flow control untuk silinder kerja tunggal yang tidak memiliki sisi buang terpisah.</p>
  <h4>Poin bahasan</h4><p>Karena silinder kerja tunggal hanya memiliki satu port, langkah maju dikendalikan dengan meter-in, sedangkan langkah balik dikendalikan oleh meter-out melalui port yang sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Dua one-way flow control dapat disusun seri berlawanan arah untuk mengatur kecepatan maju dan mundur terpisah (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pasangan seri: satu menghambat aliran masuk, satu menghambat aliran keluar.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder kerja tunggal yang harus menekan pelan lalu kembali pelan memakai dua throttle berlawanan arah. Latihan: jelaskan efek bila throttle langkah maju ditutup terlalu kecil pada silinder berpegas kuat.</p>
  <h4>Batas Cakupan</h4><p>Membahas rangkaian silinder satu port; tidak mencakup kontrol posisi servo.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan silinder kerja tunggal di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang hanya satu throttle tanpa memperhatikan pengaruhnya terhadap kecepatan balik.</p>
  </details>
  <details>
  <summary><h3>E. Fenomena Intensifikasi Tekanan pada Meter-Out</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung lonjakan tekanan di sisi batang saat pencekikan meter-out ekstrem menahan langkah keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung lonjakan tekanan di sisi batang saat pencekikan meter-out ekstrem menahan langkah keluar.</p>
  <h4>Poin bahasan</h4><p>Ketika port buang di sisi batang dicekik hampir tertutup pada silinder kerja ganda, tekanan suplai pada luas piston penuh memampatkan udara di luas anulus yang lebih kecil. Tekanan balik dapat melampaui tekanan suplai.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio intensifikasi tekanan sama dengan rasio luas piston terhadap luas anulus phi = A_1 / A_2 (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>p_2_max = p_1 · (A_1 / A_2) pada kondisi tanpa beban luar.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder bore 50 mm dan rod 25 mm memiliki rasio luas 1,333 sehingga suplai 6 bar gauge (7 bar absolut) dapat menaikkan tekanan balik teoritis hingga 9,3 bar absolut (8,3 bar gauge). Latihan: hitung tekanan balik teoritis untuk bore 63 mm dan rod 32 mm pada 6 bar.</p>
  <h4>Batas Cakupan</h4><p>Membahas batas keamanan tekanan pada silinder standar; tekanan tinggi khusus dibahas di buku hidrolik.</p>
  <h4>Keterkaitan</h4><p>Berpengaruh pada pilihan rating tekanan selang dan seal.</p>
  <h4>Kesalahan umum</h4><p>Memakai flow control terlalu jauh dari silinder sehingga selang panjang memperburuk kelenturan tekanan balik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Quick Exhaust Valve dan Akselerasi Langkah Silinder</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjelaskan cara meningkatkan kecepatan langkah buang dengan membuang udara langsung di dekat port silinder.</p>
  <details>
  <summary><h3>A. Prinsip Kerja Quick Exhaust Valve</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menganalisis mekanisme diafragma atau poppet yang membuang udara silinder langsung ke atmosfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis mekanisme diafragma atau poppet yang membuang udara silinder langsung ke atmosfer.</p>
  <h4>Poin bahasan</h4><p>Quick exhaust valve memiliki tiga port: input (1), aktuator (2), dan buang langsung (3). Saat suplai dari katup 5/2 masuk, port 3 tertutup; begitu suplai diputus, tekanan silinder mendorong diafragma membuka port 3 lebar-lebar.</p>
  <h4>Definisi &amp; notasi</h4><p>Pembuangan langsung melewati lubang besar memangkas rugi tekan pipa panjang kembali ke katup utama (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>v_buang_cepat = Q_exhaust_lokal / A_silinder.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder bore 63 mm dengan selang 3 m ke katup, pemasangan quick exhaust langsung di port silinder dapat mempercepat waktu langkah hingga 40%–60%. Latihan: di sisi mana quick exhaust dipasang untuk mempercepat langkah maju?</p>
  <h4>Batas Cakupan</h4><p>Membahas percepatan langkah pneumatik murni; akselerasi hidrolik regeneratif berbeda mekanisme.</p>
  <h4>Keterkaitan</h4><p>Sering dipadukan dengan muffler besar agar tidak bising.</p>
  <h4>Kesalahan umum</h4><p>Memasang quick exhaust di panel katup alih-alih menempel langsung di port silinder.</p>
  </details>
  <details>
  <summary><h3>B. Percepatan Langkah Mundur vs Langkah Maju</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan lokasi pemasangan quick exhaust sesuai arah langkah yang paling membutuhkan waktu singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan lokasi pemasangan quick exhaust sesuai arah langkah yang paling membutuhkan waktu singkat.</p>
  <h4>Poin bahasan</h4><p>Untuk mempercepat langkah keluar (A+), quick exhaust dipasang pada port sisi batang sehingga udara depan langsung terbuang. Untuk mempercepat langkah masuk (A-), katup dipasang pada port belakang silinder.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemilihan port bergantung pada ruang silinder yang mengalami pengosongan selama langkah cepat (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Cepat maju → QE di port depan; cepat mundur → QE di port belakang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pelubang pelat, langkah tekan butuh kecepatan sedang tetapi langkah balik harus secepat mungkin sehingga QE dipasang di port belakang. Latihan: sebutkan dampak memasang QE di kedua port sekaligus.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada aplikasi standar silinder kerja ganda.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan beban energi bantalan ujung Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memasang QE tanpa menyesuaikan penyetelan bantalan ujung sehingga piston menghantam tutup.</p>
  </details>
  <details>
  <summary><h3>C. Interaksi Quick Exhaust dengan Flow Control</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengatur kehalusan kecepatan akhir saat memadukan katup buang cepat dan pembatas aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengatur kehalusan kecepatan akhir saat memadukan katup buang cepat dan pembatas aliran.</p>
  <h4>Poin bahasan</h4><p>Memasang flow control biasa di antara quick exhaust dan katup 5/2 pada sisi buang tidak akan memperlambat aliran yang sudah keluar langsung lewat port 3 QE. Karena itu, posisi penempatan harus tepat.</p>
  <h4>Definisi &amp; notasi</h4><p>Hambatan lokal sebelum QE hanya memengaruhi laju pengisian, bukan laju buang langsung (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tata letak benar: Katup 5/2 → Tubing → Flow Control (bila perlu) → QE (langsung pada port silinder).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila langkah maju tetap ingin dibatasi kecepatannya saat memakai QE di port belakang untuk balik cepat, flow control ditempatkan pada saluran suplai belakang. Latihan: jelaskan mengapa QE dihindari pada langkah lambat presisi.</p>
  <h4>Batas Cakupan</h4><p>Membahas kombinasi komponen pasif; tidak mencakup kontrol kecepatan adaptif.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan meter-out di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyetel throttle di panel katup untuk memperlambat langkah yang sudah diberi quick exhaust.</p>
  </details>
  <details>
  <summary><h3>D. Beban Kejut dan Umur Pakai Bantalan Ujung</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengevaluasi peningkatan energi kinetik akibat kecepatan piston yang melonjak drastis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengevaluasi peningkatan energi kinetik akibat kecepatan piston yang melonjak drastis.</p>
  <h4>Poin bahasan</h4><p>Energi kinetik meningkat sebanding dengan kuadrat kecepatan. Kenaikan kecepatan langkah sebesar 50% akibat pemasangan quick exhaust melipatgandakan energi benturan di akhir langkah hingga 2,25 kali.</p>
  <h4>Definisi &amp; notasi</h4><p>Energi kinetik akhir langkah E_k = 0,5 · m · v^2 (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rasio energi = (v_baru / v_lama)^2.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban 5 kg yang awalnya melaju 0,8 m/s (1,6 J) lalu naik ke 1,2 m/s akan menghasilkan energi hentam 3,6 J. Latihan: hitung kenaikan energi jika kecepatan naik dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Evaluasi batas kecepatan; pemilihan shock absorber eksternal mengacu Bab 5.</p>
  <h4>Keterkaitan</h4><p>Menuntut pengecekan ulang baut mounting silinder dari Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan quick exhaust tanpa memeriksa rating kecepatan maksimum silinder di katalog.</p>
  </details>
  <details>
  <summary><h3>E. Redaman Kebisingan pada Port Buang Cepat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih ukuran muffler berkapasitas besar agar aliran buang cepat tidak tercekik dan tetap tenang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih ukuran muffler berkapasitas besar agar aliran buang cepat tidak tercekik dan tetap tenang.</p>
  <h4>Poin bahasan</h4><p>Aliran puncak sesaat melalui port 3 quick exhaust jauh lebih besar dibandingkan port buang katup 5/2 biasa. Muffler kecil akan menimbulkan tekanan balik dan mengurangi manfaat kecepatan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kapasitas aliran muffler harus melebihi laju aliran puncak sesaat QE agar rasio penurunan Delta_p minimal (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukuran port muffler QE umumnya dipilih satu tingkat lebih besar atau memakai tipe high-flow sintered.</p>
  <h4>Contoh &amp; latihan</h4><p>Katup QE port G1/4 sering dipasangi muffler berbadan panjang untuk menjaga laju buang sekaligus menekan derau di bawah 82 dB(A). Latihan: sebutkan dampak pemilihan muffler berkapasitas aliran terlalu kecil terhadap tekanan balik pada port buang quick exhaust.</p>
  <h4>Batas Cakupan</h4><p>Pengelolaan kebisingan lokal; standar paparan bising industri dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian percepatan langkah sebelum masuk diagram urutan dua silinder.</p>
  <h4>Kesalahan umum</h4><p>Memasang sumbat plastik sempit di port 3 QE demi mengurangi suara semburan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Rangkaian Berurutan Dua Silinder: A+ B+ A− B−</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan rangkaian sekuensial murni dua silinder tanpa tumpang tindih sinyal.</p>
  <details>
  <summary><h3>A. Pembacaan Diagram Urutan A+ B+ A− B−</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun daftar sinyal batas dan langkah transisi untuk siklus empat tahap standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun daftar sinyal batas dan langkah transisi untuk siklus empat tahap standar.</p>
  <h4>Poin bahasan</h4><p>Pada urutan A+ B+ A− B−, silinder A maju sampai menekan 1S2, yang memicu silinder B maju sampai 2S2, lalu A mundur ke 1S1, dan terakhir B mundur ke 2S1 untuk mengulang siklus.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap akhir langkah memicu aksi berikutnya lewat katup sensor batas 3/2 NC (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>1S2 → B+; 2S2 → A-; 1S1 → B-; (2S1 AND Start) → A+.</p>
  <h4>Contoh &amp; latihan</h4><p>Rangkaian penanda benda kerja mendorong part masuk (A+), mengecap (B+), menarik pendorong (A-), lalu mengangkat stempel (B-). Latihan: tuliskan sinyal pemicu langkah jika urutan diubah menjadi A+ B+ B- A-.</p>
  <h4>Batas Cakupan</h4><p>Membahas urutan sekuensial pneumatik murni; versi elektro-pneumatik ada di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menggunakan diagram ruang-langkah dari Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan sensor batas di tengah langkah alih-alih di ujung gerak mekanis.</p>
  </details>
  <details>
  <summary><h3>B. Identifikasi Konflik Sinyal (Overlapping Signal)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memeriksa apakah ada dua port pilot berlawanan pada katup 5/2 bistabil yang menerima tekanan bersamaan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memeriksa apakah ada dua port pilot berlawanan pada katup 5/2 bistabil yang menerima tekanan bersamaan.</p>
  <h4>Poin bahasan</h4><p>Pada urutan A+ B+ A− B−, setiap silinder langsung berganti status tanpa jeda panjang yang menjebak sinyal lama. Begitu 2S2 aktif memicu A-, silinder A segera bergerak meninggalkan 1S2 sehingga sinyal B+ padam sebelum B- dimulai.</p>
  <h4>Definisi &amp; notasi</h4><p>Sinyal tumpang tindih (conflict) terjadi bila sinyal Set dan Reset aktif bersamaan pada katup memori bistabil (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji konflik: periksa pasangan (A+ vs A-) dan (B+ vs B-) pada setiap kolom langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Di siklus A+ B+ A− B−, saat langkah 3 (A-) dimulai, 2S2 aktif namun 2S1 masih mati; sehingga katup 5/2 A hanya menerima sinyal Reset. Latihan: tunjukkan pasangan langkah konflik pada siklus A+ B+ B- A-.</p>
  <h4>Batas Cakupan</h4><p>Pemeriksaan grafis manual untuk 2–3 silinder; metode formal kaskade ada di Bab 16.</p>
  <h4>Keterkaitan</h4><p>Menentukan apakah rangkaian dapat dirakit secara langsung atau wajib memakai grup kaskade.</p>
  <h4>Kesalahan umum</h4><p>Langsung merakit urutan A+ B+ B- A- tanpa analisis konflik sinyal.</p>
  </details>
  <details>
  <summary><h3>C. Perakitan Jalur Sinyal Siklus Tunggal dan Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menambahkan katup selektor mode untuk memilih satu kali siklus atau pengulangan otomatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan katup selektor mode untuk memilih satu kali siklus atau pengulangan otomatis.</p>
  <h4>Poin bahasan</h4><p>Menghubungkan tombol Start seri dengan sensor 2S1 menghasilkan satu siklus setiap tombol ditekan. Dengan menambahkan katup selektor paralel pada jalur Start, operator bisa berpindah ke mode kontinu.</p>
  <h4>Definisi &amp; notasi</h4><p>Mode satu siklus memakai sinyal tombol momentary, sedangkan mode kontinu memakai sinyal latched selektor (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pemicu awal A+ = 2S1 AND (Start_single OR Mode_auto).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin uji endurance memakai mode kontinu agar siklus berjalan ribuan kali tanpa operator menekan tombol terus-menerus. Latihan: gambarkan posisi shuttle valve jika mode tunggal dan kontinu dihubungkan ke 2S1.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup penghitung siklus otomatis (pneumatic counter) secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan logika OR dari Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan tombol mode auto langsung ke port 14 silinder A dengan melompati sensor 2S1.</p>
  </details>
  <details>
  <summary><h3>D. Penempatan Katup Utama dan Pengkabelan Selang Berwarna</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan kode warna tubing agar pelacakan jalur daya dan jalur sinyal di mesin lebih rapi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan kode warna tubing agar pelacakan jalur daya dan jalur sinyal di mesin lebih rapi.</p>
  <h4>Poin bahasan</h4><p>Pemisahan warna selang membantu teknisi membedakan saluran suplai bertekanan tetap, saluran kerja ke silinder, dan saluran sinyal pilot berdiameter kecil. Misalnya biru tua untuk suplai, hitam untuk kerja, dan hijau/abu untuk sinyal.</p>
  <h4>Definisi &amp; notasi</h4><p>Konvensi warna tubing pabrik mempermudah audit visual dan percepatan perbaikan gangguan (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Diameter umum: suplai utama 8–10 mm, cabang kerja 6–8 mm, jalur sinyal 4 mm.</p>
  <h4>Contoh &amp; latihan</h4><p>Penggunaan selang 4 mm untuk sinyal menuju port 12/14 menghemat volume udara sekaligus memudahkan perutean di dalam kanal. Latihan: sebutkan kerugian memakai selang 4 mm untuk suplai utama dua silinder bore 63 mm.</p>
  <h4>Batas Cakupan</h4><p>Praktik instalasi lokal; kode warna global bisa berbeda antar perusahaan.</p>
  <h4>Keterkaitan</h4><p>Menunjang troubleshooting praktis pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu warna selang seragam untuk seluruh mesin tanpa label kode ujung.</p>
  </details>
  <details>
  <summary><h3>E. Uji Urutan Awal dengan Tekanan Rendah</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melakukan pengujian langkah demi langkah memakai regulator yang diturunkan sebelum operasi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melakukan pengujian langkah demi langkah memakai regulator yang diturunkan sebelum operasi penuh.</p>
  <h4>Poin bahasan</h4><p>Saat pertama kali mencoba rangkaian sekuensial, menurunkan tekanan ke 2–3 bar mencegah kerusakan mekanis apabila terdapat selang tertukar atau silinder bergerak terbalik.</p>
  <h4>Definisi &amp; notasi</h4><p>Prosedur start-up aman membatasi gaya aktuator selama verifikasi fungsi logika awal (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tahapan uji: 1. Uji pergerakan manual tiap katup; 2. Uji tekanan rendah 2,5 bar; 3. Uji tekanan kerja 6 bar.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan 2,5 bar, silinder bore 50 mm hanya menghasilkan gaya sekitar 490 N sehingga mudah diuji tanpa benturan keras. Latihan: sebutkan hal pertama yang diperiksa jika langkah A+ selesai tetapi B+ tidak mau bergerak.</p>
  <h4>Batas Cakupan</h4><p>Pengujian dasar bengkel; prosedur commissioning formal dibahas lengkap di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berlanjut ke metode penyelesaian konflik pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuka penuh katup sumber 6,5 bar pada saat uji coba rangkaian baru.</p>
  </details>
  <details>
  <summary><h3>F. Menghitung Waktu Siklus Total (T_cycle)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjumlahkan durasi langkah kerja tiap silinder dan tunda switching untuk mengetahui throughput mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjumlahkan durasi langkah kerja tiap silinder dan tunda switching untuk mengetahui throughput mesin.</p>
  <h4>Poin bahasan</h4><p>Total waktu siklus merupakan penjumlahan seluruh waktu tempuh maju dan mundur yang berurutan ditambah jeda perpindahan katup serta sensor. Data ini menetapkan kapasitas produksi per jam.</p>
  <h4>Definisi &amp; notasi</h4><p>Laju produksi mesin Q_prod = 3.600 / T_cycle dalam unit per jam (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_cycle = sum(t_langkah_i) + sum(t_tunda_sinyal_i).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila A+ 0,8 s, B+ 0,5 s, A- 0,6 s, B- 0,4 s, dan total tunda 0,2 s, maka T_cycle = 2,5 s atau 1.440 siklus/jam. Latihan: hitung laju produksi per jam jika langkah A+ dipercepat menjadi 0,5 s.</p>
  <h4>Batas Cakupan</h4><p>Estimasi waktu siklus ideal tanpa henti ganti palet.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kecepatan meter-out (Bab 13) dengan kapasitas lini.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan waktu tunda katup saat memperkirakan target produksi tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Metode Kaskade untuk Menghilangkan Konflik Sinyal</h2></summary>
<p><strong>Catatan:</strong> Bab ini menyajikan metode sistematis pembagian grup jalur udara untuk mengatasi sinyal tumpang tindih pada siklus kompleks.</p>
  <details>
  <summary><h3>A. Pembagian Urutan ke dalam Grup Bebas Konflik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memotong deretan langkah sehingga tidak ada huruf silinder yang muncul dua kali dalam satu grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memotong deretan langkah sehingga tidak ada huruf silinder yang muncul dua kali dalam satu grup.</p>
  <h4>Poin bahasan</h4><p>Aturan dasar kaskade membagi urutan langkah ke dalam beberapa grup dengan ketentuan satu huruf silinder (baik + maupun -) hanya boleh muncul sekali per grup. Misalnya A+ B+ B- A- dibagi menjadi [A+ B+] | [B- A-].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah katup pembalik kaskade (memori grup) untuk G grup adalah (G - 1) katup 5/2 bistabil (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>G = 2 grup → 1 katup 5/2; G = 3 grup → 2 katup 5/2 tersusun berjenjang.</p>
  <h4>Contoh &amp; latihan</h4><p>Urutan A+ B+ B- C+ C- A- memiliki 3 grup: [A+ B+] | [B- C+] | [C- A-] sehingga butuh 2 katup kaskade. Latihan: bagi urutan A+ A- B+ B- menjadi grup kaskade minimum.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada 2–4 grup kaskade pneumatik; di atas 4 grup disarankan beralih ke sistem step-counter atau PLC.</p>
  <h4>Keterkaitan</h4><p>Mengatasi masalah konflik yang teridentifikasi pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan A+ dan A- dalam grup yang sama sehingga sinyal tetap saling bertabrakan.</p>
  </details>
  <details>
  <summary><h3>B. Arsitektur Rangkaian Kaskade 2 Grup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menyusun suplai dua rel udara (Line I dan Line II) menggunakan satu katup 5/2 bistabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun suplai dua rel udara (Line I dan Line II) menggunakan satu katup 5/2 bistabil.</p>
  <h4>Poin bahasan</h4><p>Dalam sistem 2 grup, hanya satu rel udara yang bertekanan pada satu waktu sementara rel lainnya dibuang ke atmosfer. Sensor batas milik grup I mengambil suplai dari Line I, sedangkan grup II dari Line II.</p>
  <h4>Definisi &amp; notasi</h4><p>Pergantian aktif Line I ke Line II memutus sinyal grup lama secara otomatis sehingga konflik lenyap (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Koneksi dasar: output 4 katup kaskade → Line I; output 2 → Line II; suplai 1 → udara utama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat langkah terakhir grup I (misal 2S2) tercapai, sinyal berpindah ke port 12 katup kaskade sehingga Line I dibuang dan Line II bertekanan untuk memulai B-. Latihan: sebutkan sumber suplai udara bagi sensor batas 2S1 pada grup II.</p>
  <h4>Batas Cakupan</h4><p>Penerapan klasik 2 grup; varian 3 grup diuraikan di subbab 16.3.</p>
  <h4>Keterkaitan</h4><p>Sangat efektif untuk siklus A+ B+ B- A-.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sensor batas langsung ke suplai udara utama alih-alih ke rel grupnya.</p>
  </details>
  <details>
  <summary><h3>C. Arsitektur Rangkaian Kaskade 3 Grup Berjenjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Merangkai dua katup 5/2 bistabil secara seri untuk melayani tiga jalur udara berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Merangkai dua katup 5/2 bistabil secara seri untuk melayani tiga jalur udara berurutan.</p>
  <h4>Poin bahasan</h4><p>Pada 3 grup, port 1 katup kaskade pertama menerima udara utama; keluarannya menyuplai Line I dan Line II lewat katup kedua. Setiap perpindahan grup hanya mengaktifkan satu dari tiga rel udara.</p>
  <h4>Definisi &amp; notasi</h4><p>Susunan pohon kaskade menjamin sifat saling meniadakan (mutually exclusive) antar Line I, II, dan III (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat akhir grup 1 → aktifkan Line II; akhir grup 2 → aktifkan Line III; akhir grup 3 → reset ke Line I.</p>
  <h4>Contoh &amp; latihan</h4><p>Jumlah maksimum grup pneumatik praktis dengan metode kaskade adalah 4 grup guna menghindari rugi tekan berlebih melalui katup bertingkat. Latihan: hitung jumlah katup 5/2 kaskade untuk rangkaian 4 grup.</p>
  <h4>Batas Cakupan</h4><p>Membahas kaskade klasik; tidak menurunkan metode aljabar Boolean Huffman.</p>
  <h4>Keterkaitan</h4><p>Bisa dibandingkan dengan metode shift-register di subbab 16.5.</p>
  <h4>Kesalahan umum</h4><p>Salah menyambungkan port buang sehingga kedua jalur udara aktif sejenak saat transisi.</p>
  </details>
  <details>
  <summary><h3>D. Membedakan Pemicu Internal Grup vs Pemicu Ganti Grup</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memetakan sensor mana yang langsung memicu katup silinder dan mana yang memicu pergantian grup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memetakan sensor mana yang langsung memicu katup silinder dan mana yang memicu pergantian grup.</p>
  <h4>Poin bahasan</h4><p>Langkah pertama pada setiap grup selalu dipicu langsung oleh tekanan rel grup tersebut begitu aktif. Langkah selanjutnya di dalam grup dipicu melalui sensor batas yang disuplai oleh rel grup sama.</p>
  <h4>Definisi &amp; notasi</h4><p>Sensor di ujung grup (transisi) bertugas mengubah status katup memori kaskade (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam grup [A+ B+]: Line I langsung memicu A+; 1S2 memicu B+; 2S2 memicu ganti ke Line II.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena B+ dipicu 1S2 yang mendapat udara dari Line I, begitu Line II aktif maka sinyal 1S2 seketika hilang dari port 14 silinder B. Latihan: tentukan tugas sensor 1S1 pada akhir grup II [B- A-].</p>
  <h4>Batas Cakupan</h4><p>Pola pemetaan sinyal standar untuk rangkaian tanpa jeda waktu tambahan.</p>
  <h4>Keterkaitan</h4><p>Mencegah kesalahan sambung saat perakitan diagram.</p>
  <h4>Kesalahan umum</h4><p>Menghubungkan sensor akhir grup langsung ke silinder pertama grup berikutnya tanpa melewati katup kaskade.</p>
  </details>
  <details>
  <summary><h3>E. Pengantar Alternatif Metode Stepper (Shift Register)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenali modul rantai langkah (stepper) yang memperkecil jatuh tekan dibanding kaskade panjang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali modul rantai langkah (stepper) yang memperkecil jatuh tekan dibanding kaskade panjang.</p>
  <h4>Poin bahasan</h4><p>Modul stepper terdiri atas blok katup 3/2 memori dan gerbang AND yang dirangkai satu per satu sesuai jumlah langkah. Keuntungannya, udara utama tetap penuh ke setiap katup aktif tanpa melalui tumpukan katup seri.</p>
  <h4>Definisi &amp; notasi</h4><p>Setiap modul langkah i menonaktifkan langkah (i-1) dan menyiapkan langkah (i+1) (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk N langkah urutan, diperlukan N buah modul stepper identik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada siklus enam langkah A+ B+ C+ C- B- A-, modul stepper menjaga tekanan suplai stabil di 6 bar tanpa rugi bertingkat. Latihan: sebutkan satu keunggulan dan satu kelemahan metode stepper dibanding kaskade 2 grup.</p>
  <h4>Batas Cakupan</h4><p>Hanya pengantar arsitektur pneumatik; untuk logika sangat besar disarankan kontroler PLC (Buku 11).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan perancangan urutan pneumatik murni.</p>
  <h4>Kesalahan umum</h4><p>Memilih metode kaskade 6 grup yang menyebabkan sinyal terlalu lambat dan jatuh tekan besar.</p>
  </details>
  <details>
  <summary><h3>F. Penanganan Sinyal Start dan Reset Darurat pada Kaskade</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menambahkan jalur reset manual agar seluruh rel kembali ke kondisi awal saat mesin dihentikan mendadak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menambahkan jalur reset manual agar seluruh rel kembali ke kondisi awal saat mesin dihentikan mendadak.</p>
  <h4>Poin bahasan</h4><p>Ketika aliran udara dihidupkan kembali atau setelah berhenti darurat, katup kaskade bisa saja masih berada di posisi Line II atau III. Jalur tombol reset mengatur ulang semua silinder ke posisi pangkal dan mengaktifkan Line terakhir untuk siap start.</p>
  <h4>Definisi &amp; notasi</h4><p>Inisialisasi awal memastikan status posisi fisik aktuator selaras dengan status memori grup (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Reset: tekan tombol 3/2 khusus → suplai dipaksa mengembalikan katup kaskade ke posisi siap awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah tombol reset ditekan, silinder A dan B mundur ke 1S1 dan 2S1 serta Line II aktif bersiap menerima tombol Start menuju Line I. Latihan: mengapa sinyal reset sebaiknya memakai katup shuttle OR pada port pilot reset?</p>
  <h4>Batas Cakupan</h4><p>Mekanisme reset dasar; rangkaian E-stop kategori keselamatan tinggi ada di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan kaskade dengan kesiapan operasi nyata.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan kembali suplai udara setelah gangguan tanpa memastikan posisi awal silinder.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Aksesori Aliran: Soft-Start Valve, Relief, dan Exhaust Silencer</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas komponen pelindung tambahan yang menaikkan kelancaran pengisian tekanan awal dan menurunkan kebisingan.</p>
  <details>
  <summary><h3>A. Soft-Start Valve untuk Pengisian Tekanan Bertahap</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mencegah hentakan silinder liar saat suplai udara utama dibuka pada awal shift kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mencegah hentakan silinder liar saat suplai udara utama dibuka pada awal shift kerja.</p>
  <h4>Poin bahasan</h4><p>Soft-start valve mengisi jaringan perlahan lewat saluran pintas kecil hingga tekanan mencapai sekitar 50% tekanan kerja. Begitu tercapai, katup utama terbuka penuh mengalirkan udara normal.</p>
  <h4>Definisi &amp; notasi</h4><p>Pengisian bertahap (slow pressurization) mencegah percepatan ekstrem silinder yang tertinggal di tengah langkah (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Ambang pindah penuh p_switch approx 0,5 · p_sumber.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jaringan 6 bar, soft-start menaikkan tekanan secara mulus hingga 3 bar dalam 3–5 s sebelum membuka penuh ke 6 bar. Latihan: jelaskan potensi bahaya bila operator langsung membuka ball valve utama tanpa soft-start.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsi mekanis komponen; prosedur LOTO lengkap dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Berkaitan dengan dump valve pada subbab 17.2.</p>
  <h4>Kesalahan umum</h4><p>Menutup sekrup pengisian bertahap hingga habis sehingga jaringan tak pernah mencapai tekanan penuh.</p>
  </details>
  <details>
  <summary><h3>B. Dump Valve (3/2 Buang Otomatis) Saat Listrik/Udara Hilang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membuang sisa tekanan terperangkap di seluruh jaringan mesin saat tombol stop darurat ditekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuang sisa tekanan terperangkap di seluruh jaringan mesin saat tombol stop darurat ditekan.</p>
  <h4>Poin bahasan</h4><p>Dump valve tipe 3/2 berkapasitas besar menutup aliran suplai dan mengosongkan udara hilir ke atmosfer secara cepat. Kombinasi soft-start dan dump valve sering dipasang tepat setelah unit FRL.</p>
  <h4>Definisi &amp; notasi</h4><p>Pelepasan energi tersimpan (exhausting) menurunkan tekanan sisa menuju 0 bar gauge (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>t_dump proporsional terhadap V_jaringan / C_exhaust_dump.</p>
  <h4>Contoh &amp; latihan</h4><p>Jaringan pipa 20 L pada 6 bar dapat dikosongkan di bawah 0,2 bar dalam kurang dari 4 s memakai dump valve port G1/2. Latihan: komponen mana yang wajib dipertimbangkan jika sistem memiliki beban vertikal berat?</p>
  <h4>Batas Cakupan</h4><p>Membahas fungsi pembuangan cabang; aturan ISO 4414:2010 dan ISO 14118:2017 dikupas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan transisi keselamatan energi tersimpan menuju Buku 12.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan dump valve saja untuk membuang tekanan dari silinder yang tertutup oleh katup 5/3 closed center.</p>
  </details>
  <details>
  <summary><h3>C. Relief Valve Pengaman Tekanan Lebih Lokal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Melindungi komponen bertekanan rendah atau tabung udara lokal terhadap kegagalan regulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melindungi komponen bertekanan rendah atau tabung udara lokal terhadap kegagalan regulator.</p>
  <h4>Poin bahasan</h4><p>Jika pegas atau diafragma regulator pecah, tekanan jaringan utama dapat merusak aktuator ringan atau tangki kecil. Relief valve membuka ke atmosfer pada tekanan ambang yang disetel.</p>
  <h4>Definisi &amp; notasi</h4><p>Tekanan setel relief p_relief umumnya 10%–15% di atas tekanan kerja maksimum komponen yang dilindungi (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>p_relief = 1,10 hingga 1,15 · p_kerja_max.</p>
  <h4>Contoh &amp; latihan</h4><p>Reservoir timer yang memiliki batas kerja 8 bar dilindungi relief valve pada setelan 8,8 bar atau 9 bar. Latihan: hitung setelan relief wajar untuk cabang aktuator tekanan kerja 4 bar.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada relief pelindung lokal; standar bejana tekan ASME kompresor tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Melengkapi regulator tekanan pada unit suplai.</p>
  <h4>Kesalahan umum</h4><p>Menyetel relief valve terlalu dekat dengan tekanan kerja sehingga sering mendesis bocor.</p>
  </details>
  <details>
  <summary><h3>D. Pressure Gauge dan Indikator Visual Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih rentang ukur manometer agar pembacaan tekanan kerja paling akurat dan awet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih rentang ukur manometer agar pembacaan tekanan kerja paling akurat dan awet.</p>
  <h4>Poin bahasan</h4><p>Manometer tabung Bourdon bekerja paling akurat dan awet di rentang tengah skalanya (40%–70% skala penuh). Mengoperasikan jarum terus-menerus di ujung skala mempercepat kelelahan tabung elastis.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala penuh manometer ideal berkisar 1,5 hingga 2 kali tekanan kerja nominal (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>FS_ideal approx (1,5 sampai 2,0) · p_kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sistem kerja 6 bar, manometer berskala 0–10 bar atau 0–12 bar memberi ruang baca nyaman dan tahan lonjakan sesaat. Latihan: mengapa manometer 0–4 bar berbahaya dipakai pada jaringan 6 bar?</p>
  <h4>Batas Cakupan</h4><p>Pembacaan visual mekanis; transduser tekanan digital dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Alat bantu inspeksi rutin dan uji kebocoran Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Memasang manometer bergetar tanpa peredam gliserin di sebelah pompa atau kompresor.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Silencer dan Manifold Pembuangan Terpusat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurangi kebisingan dan mencegah kabut oli menyebar di area ruang bersih dengan mengumpulkan pipa buang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurangi kebisingan dan mencegah kabut oli menyebar di area ruang bersih dengan mengumpulkan pipa buang.</p>
  <h4>Poin bahasan</h4><p>Selain memakai silencer individual di tiap katup, beberapa katup di dalam panel dapat mengalirkan pembuangannya ke satu manifold kolektor menuju peredam utama atau luar ruang. Pendekatan ini menjaga kebersihan dan kesenyapan.</p>
  <h4>Definisi &amp; notasi</h4><p>Manifold buang bersama harus dirancang memiliki luas penampang cukup agar tidak menimbulkan tekanan balik silang (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>A_kolektor ≥ sum(A_buang_aktif_bersamaan) · 1,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika dua katup G1/4 dapat membuang bersamaan, pipa kolektor kolektif dipilih minimum G1/2 agar silinder lain tidak terdorong balik. Latihan: sebutkan dampak tekanan balik silang pada katup 5/2 di manifold sama.</p>
  <h4>Batas Cakupan</h4><p>Praktik penataan ruang produksi; regulasi ambang bising K3 dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Memperluas bahasan muffler pada Bab 7 dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyambung seluruh port buang ke satu selang kecil yang menyebabkan silinder lain bergerak sendiri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengenalan Silinder Rodless, Twin-Rod, dan Pengunci Batang</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperkenalkan varian aktuator khusus pneumatik yang memecahkan batas ruang, rotasi, dan retensi posisi.</p>
  <details>
  <summary><h3>A. Aplikasi Silinder Twin-Rod dan Guided Cylinder</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih silinder batang ganda untuk mencegah putaran sudut dan menahan beban samping moderat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih silinder batang ganda untuk mencegah putaran sudut dan menahan beban samping moderat.</p>
  <h4>Poin bahasan</h4><p>Silinder batang tunggal bisa berputar pada sumbunya sehingga ujung alat tidak lagi presisi. Twin-rod atau slide cylinder memakai dua batang sejajar dan bantalan presisi guna menghilangkan rotasi sekaligus menaikkan kekakuan.</p>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan torsi dan presisi non-rotasi meningkat drastis akibat jarak sumbu antar kedua batang paralel (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gaya dorong total dua piston = 2 · (eta · p · pi · D^2 / 4).</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder twin-rod bore 20 mm ganda pada 6 bar menghasilkan gaya dorong mendekati 339 N (eta 0,9) dengan anti-rotasi bawaan. Latihan: hitung gaya dorong twin-rod bore 25 mm ganda pada 5 bar.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan dasar aktuator khusus; perhitungan bantalan linier berat ada di buku elemen mesin.</p>
  <h4>Keterkaitan</h4><p>Alternatif bagi silinder compact pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan silinder standar tunggal untuk menekan cap persegi yang menuntut arah sudut tetap.</p>
  </details>
  <details>
  <summary><h3>B. Keunggulan Tata Letak Silinder Rodless Langkah Panjang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membandingkan kebutuhan panjang mesin antara silinder tie-rod dan rodless pada langkah 1.000 mm ke atas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kebutuhan panjang mesin antara silinder tie-rod dan rodless pada langkah 1.000 mm ke atas.</p>
  <h4>Poin bahasan</h4><p>Silinder biasa membutuhkan ruang pemasangan kira-kira dua kali panjang langkahnya. Pada langkah panjang 1,5 m, silinder rodless hanya sepanjang sekitar 1,7 m sehingga memangkas lebar lini produksi.</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio ruang instalasi rodless mendekati L_rodless approx s + L_piston_carriage (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Penghematan ruang Delta_L approx s (satu kali panjang langkah penuh).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk memindahkan paket sejauh 1.200 mm, silinder batang butuh ruang 2.600 mm sedangkan tipe rodless cukup sekitar 1.400 mm. Latihan: hitung ruang yang dihemat untuk langkah 800 mm.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan varian rodless; kalkulasi momen inersia carriage kompleks merujuk katalog pabrikan.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pengantar magnetik Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan batas beban samping carriage sehingga pita penyegel cepat bocor.</p>
  </details>
  <details>
  <summary><h3>C. Batasan Rodless Tipe Pita vs Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menentukan varian rodless sesuai lingkungan debu dan tuntutan ketepatan kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan varian rodless sesuai lingkungan debu dan tuntutan ketepatan kecepatan.</p>
  <h4>Poin bahasan</h4><p>Rodless tipe pita mekanis (slit-barrel) menyalurkan gaya lebih besar tanpa risiko putus kopling magnet, namun rawan kemasukan debu halus lewat celah pita jika tidak dirawat. Tipe magnetik tertutup rapat namun gaya tariknya terbatas.</p>
  <h4>Definisi &amp; notasi</h4><p>Celah pita baja (sealing band) memerlukan udara bersih agar tidak mengalami keausan abrasif dini (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih magnetik untuk lingkungan basah/berdebu ringan; pilih pita mekanis untuk beban dorong lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada jalur pemotongan serbuk kayu dengan debu tinggi, tipe rodless magnetik lebih tahan bocor daripada tipe pita terbuka. Latihan: sebutkan dampak jika gaya aksial melampaui gaya kopling magnetik.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan pemilihan fungsional dasar.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti Bab 5 tentang prinsip magnet.</p>
  <h4>Kesalahan umum</h4><p>Memasang rodless tipe pita tanpa penutup debu di lingkungan pengamplasan.</p>
  </details>
  <details>
  <summary><h3>D. Silinder Pengunci Batang (Rod-Locking Cylinder)</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menggunakan rem mekanis pegas yang menjepit batang piston saat sinyal udara pelepas diputus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan rem mekanis pegas yang menjepit batang piston saat sinyal udara pelepas diputus.</p>
  <h4>Poin bahasan</h4><p>Rod-locking cylinder memakai kolet atau sepatu rem yang aktif mengunci batang oleh pegas setiap kali tekanan udara kontrol rem dihilangkan. Ini menjaga posisi beban sementara saat suplai udara mati.</p>
  <h4>Definisi &amp; notasi</h4><p>Gaya pegang statis F_hold harus melampaui berat beban dikalikan faktor keamanan mekanis (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>F_hold ≥ SF · m · g dengan SF umum 1,5–2,0.</p>
  <h4>Contoh &amp; latihan</h4><p>Beban vertikal 40 kg (392 N) membutuhkan unit pengunci dengan gaya pegang statis minimal 784 N pada SF 2,0. Latihan: jelaskan mengapa rem batang tidak boleh diaktifkan saat piston masih melaju kencang.</p>
  <h4>Batas Cakupan</h4><p>Pengunci penahan statis dasar; verifikasi keselamatan kategori ISO 13849-1:2023 dibahas di Buku 22.</p>
  <h4>Keterkaitan</h4><p>Solusi untuk kelemahan katup 5/3 closed center pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan pengunci batang dinamis sebagai pengganti peredam benturan kecepatan tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Aktuator Putar Pneumatik (Rotary Actuator) Pengantar</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengenal konversi tekanan udara menjadi sudut putar terbatas untuk pembalik benda kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenal konversi tekanan udara menjadi sudut putar terbatas untuk pembalik benda kerja.</p>
  <h4>Poin bahasan</h4><p>Selain gerak lurus, aktuator putar tipe vane atau rack-and-pinion menghasilkan sudut ayun 90 derajat atau 180 derajat. Komponen ini ringkas untuk operasi orientasi atau pemindahan sudut.</p>
  <h4>Definisi &amp; notasi</h4><p>Torsi keluaran aktuator rack-and-pinion dihasilkan oleh gaya dua piston linier yang memutar roda gigi pusat (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>T_out = eta · F_piston · r_pitch.</p>
  <h4>Contoh &amp; latihan</h4><p>Gaya piston 400 N yang mendorong pinion berjari-jari pitch 15 mm pada efisiensi 0,85 menghasilkan torsi 5,1 N·m. Latihan: hitung torsi jika jari-jari pitch 20 mm dan gaya 350 N.</p>
  <h4>Batas Cakupan</h4><p>Pengantar singkat aktuator putar; desain motor udara kontinu tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Menutup ragam aktuator pneumatik sebelum masuk perawatan praktis.</p>
  <h4>Kesalahan umum</h4><p>Menggerakkan lengan beban besar tanpa menghitung momen inersia saat berhenti di ujung sudut.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Tata Letak Manifold, Pemipaan, dan Efisiensi Jaringan Cabang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perancangan jalur distribusi lokal di mesin agar jatuh tekan minimal dan biaya energi udara terkendali.</p>
  <details>
  <summary><h3>A. Pemilihan Manifold Terpusat vs Katup Terdistribusi</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mempertimbangkan kemudahan kabel dan pengurangan volume mati saat memilih penempatan katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mempertimbangkan kemudahan kabel dan pengurangan volume mati saat memilih penempatan katup.</p>
  <h4>Poin bahasan</h4><p>Manifold katup menyatukan suplai dan buang dalam satu blok rapi yang hemat ruang panel. Namun jika jarak ke silinder terlalu jauh, katup terdistribusi dekat aktuator lebih hemat udara dan cepat responsnya.</p>
  <h4>Definisi &amp; notasi</h4><p>Keputusan tata letak menimbang kompromi panjang selang kerja terhadap kemudahan perawatan terpusat (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan praktis: bila jarak katup ke silinder lebih dari 2–3 m, pertimbangkan katup lokal atau QE.</p>
  <h4>Contoh &amp; latihan</h4><p>Memindahkan katup 5/2 sejauh 2,5 m lebih dekat ke silinder bore 63 mm mengurangi konsumsi volume mati puluhan liter setiap jam. Latihan: sebutkan satu keuntungan memakai manifold terpusat untuk 8 silinder kecil.</p>
  <h4>Batas Cakupan</h4><p>Tata letak lokal tingkat mesin; perpipaan kompresor gedung dibahas di Buku 08.</p>
  <h4>Keterkaitan</h4><p>Berakar pada perhitungan volume mati di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menempatkan seluruh katup besar di satu sudut panel demi estetika sementara selang menjalar 5 m.</p>
  </details>
  <details>
  <summary><h3>B. Diameter Dalam Tubing dan Jenis Material Selang</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Memilih tubing poliuretan (PU), nilon (PA), atau polietilen sesuai kelenturan dan radius tekuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memilih tubing poliuretan (PU), nilon (PA), atau polietilen sesuai kelenturan dan radius tekuk.</p>
  <h4>Poin bahasan</h4><p>Selang PU sangat lentur dan ideal untuk lengan bergerak, sedangkan PA kaku tahan tekanan serta temperatur lebih tinggi. Diameter luar (OD) tidak sama dengan diameter dalam (ID) yang menentukan luas aliran.</p>
  <h4>Definisi &amp; notasi</h4><p>Jatuh tekan aliran turbulen sangat peka terhadap diameter dalam tubing (berbanding terbalik pangkat lima) (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Area aliran A = pi · ID^2 / 4.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang OD 8 mm/ID 5,5 mm memiliki luas penampang 23,8 mm^2, sedangkan OD 6 mm/ID 4 mm hanya 12,6 mm^2 (hampir separuhnya). Latihan: hitung perbandingan luas aliran ID 8 mm terhadap ID 4 mm.</p>
  <h4>Batas Cakupan</h4><p>Membahas pemilihan selang kerja cabang; tidak merancang pipa baja galvanis gedung.</p>
  <h4>Keterkaitan</h4><p>Menjamin tidak terjadi pencekikan aliran ke silinder Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Membeli selang PU berdasarkan angka OD saja tanpa memeriksa ketebalan dinding dan ID.</p>
  </details>
  <details>
  <summary><h3>C. Fitting Push-In, Radius Tekuk, dan Pencegahan Bocor</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menerapkan teknik pemotongan tegak lurus dan batas radius tekuk agar sambungan bebas bocor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan teknik pemotongan tegak lurus dan batas radius tekuk agar sambungan bebas bocor.</p>
  <h4>Poin bahasan</h4><p>Fitting push-in modern menyegel permukaan luar selang memakai O-ring. Ujung selang yang dipotong miring atau tertekuk tajam tepat di dekat mulut fitting akan segera bocor saat bertekanan.</p>
  <h4>Definisi &amp; notasi</h4><p>Radius tekuk minimum R_min mencegah ovalisasi selang yang mengurangi luas penampang dan merusak segel (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan tube cutter khusus agar bidang potong 90 derajat rata dan bebas geram.</p>
  <h4>Contoh &amp; latihan</h4><p>Selang PU OD 8 mm dengan radius tekuk minimum 25 mm yang dipaksa menekuk 10 mm akan kehilangan gaya cengkeram dan melepaskan udara. Latihan: sebutkan dampak memotong selang dengan tang potong kabel tumpul.</p>
  <h4>Batas Cakupan</h4><p>Praktik instalasi dasar pneumatik.</p>
  <h4>Keterkaitan</h4><p>Menunjang uji kebocoran Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan selang ditarik tegang lurus tanpa kelonggaran gerak pada silinder berengsel.</p>
  </details>
  <details>
  <summary><h3>D. Identifikasi dan Audit Titik Bocor Udara Sederhana</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menghitung kerugian daya listrik kompresor akibat kebocoran kecil pada fitting dan seal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung kerugian daya listrik kompresor akibat kebocoran kecil pada fitting dan seal.</p>
  <h4>Poin bahasan</h4><p>Kebocoran udara tidak meninggalkan genangan seperti oli sehingga sering diabaikan. Satu lubang bocor setara diameter 1,5 mm pada tekanan 6 bar dapat menghabiskan jutaan rupiah biaya listrik per tahun.</p>
  <h4>Definisi &amp; notasi</h4><p>Aliran bocor orifis tercekik sebanding dengan luas lubang dan tekanan absolut hulu (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Q_leak approx 0,68 · d^2 · p_abs (NL/min, d dalam mm, p_abs dalam bar).</p>
  <h4>Contoh &amp; latihan</h4><p>Lubang bocor setara 1,5 mm pada 7 bar absolut mengeluarkan sekitar 10,7 NL/min (setara 0,06 kW daya terus-menerus). Latihan: hitung aliran bocor untuk lubang 2 mm pada 7 bar absolut.</p>
  <h4>Batas Cakupan</h4><p>Audit lokal rangkaian; survei ultrasonik seluruh pabrik dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Terkait langsung dengan efisiensi operasi jangka panjang.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan tekanan kompresor untuk menutupi kebocoran jaringan.</p>
  </details>
  <details>
  <summary><h3>E. Labelisasi Komponen dan Dokumentasi As-Built</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Menjaga kecocokan antara diagram skematik cetak dan label fisik pada tiap katup dan silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjaga kecocokan antara diagram skematik cetak dan label fisik pada tiap katup dan silinder.</p>
  <h4>Poin bahasan</h4><p>Setiap kali ada penggantian komponen atau perubahan urutan, label fisik dan diagram as-built wajib diperbarui. Dokumentasi akurat memangkas waktu henti mesin saat shift malam mengalami kerusakan.</p>
  <h4>Definisi &amp; notasi</h4><p>Penandaan konsisten ISO 1219-2 memastikan keterlacakan komponen di lapangan dan gambar kerja (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Isi minimum label: kode komponen (mis. 1V2), fungsi singkat, dan arah aliran/port.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat sensor 2S1 mati, label yang jelas memungkinkan teknisi langsung menuju braket kanan silinder kedua dalam hitungan detik. Latihan: sebutkan empat data penting yang harus dicatat dalam berkas pembaruan skema.</p>
  <h4>Batas Cakupan</h4><p>Standar administrasi gambar rangkaian pneumatik.</p>
  <h4>Keterkaitan</h4><p>Menutup siklus dokumentasi sejak Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Melakukan modifikasi selang darurat tanpa mencatatnya di diagram skematik panel.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Diagnostik Gangguan Rangkaian Pneumatik Murni</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum pola pemecahan masalah sistematis untuk gejala lambat, gagal gerak, macet, dan bunyi bising.</p>
  <details>
  <summary><h3>A. Metodologi Isolasi Masalah: Tekanan, Aliran, dan Sinyal</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengurutkan pemeriksaan gangguan mulai dari suplai energi, elemen kendali, hingga aktuator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengurutkan pemeriksaan gangguan mulai dari suplai energi, elemen kendali, hingga aktuator.</p>
  <h4>Poin bahasan</h4><p>Pemeriksaan acak hanya menghabiskan waktu dan berisiko mengubah setelan yang sudah benar. Pendekatan terstruktur dimulai dari memastikan manometer FRL stabil, mengecek sinyal pilot, lalu menguji pergerakan mekanis beban.</p>
  <h4>Definisi &amp; notasi</h4><p>Diagnostik sistematis memisahkan domain daya utama (port 1, 2, 4) dari domain sinyal kendali (port 12, 14) (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur cek: Suplai FRL → Katup 5/2 (manual override) → Sensor/Logika → Mekanis beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika menekan tombol manual override pada katup 5/2 berhasil menggerakkan silinder, berarti silinder dan suplai sehat; kerusakan ada di jalur sinyal. Latihan: apa kesimpulan jika silinder tetap diam saat manual override ditekan?</p>
  <h4>Batas Cakupan</h4><p>Troubleshooting dasar rangkaian murni; panduan ISO 4413/4414 menyeluruh dibahas di Buku 12.</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan seluruh konsep dari Bab 1 hingga Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung membongkar silinder utama sebelum mengecek tekanan kerja di unit FRL.</p>
  </details>
  <details>
  <summary><h3>B. Diagnosis Silinder Bergerak Lambat atau Tersendat</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membedakan penyebab kecepatan turun antara hambatan aliran, kebocoran internal, dan gesekan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan penyebab kecepatan turun antara hambatan aliran, kebocoran internal, dan gesekan beban.</p>
  <h4>Poin bahasan</h4><p>Kecepatan silinder melambat dapat dipicu muffler tersumbat, selang tertekuk, tekanan suplai rendah, atau seal piston bocor melewati ruang depan. Masing-masing gejala menghasilkan bunyi buang berbeda.</p>
  <h4>Definisi &amp; notasi</h4><p>Kebocoran seal piston (bypass) terdeteksi bila udara terus keluar dari port buang katup saat piston diam di ujung langkah (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah uji cepat: lepas selang buang saat posisi diam; aliran udara kontinu menandakan seal piston aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Silinder yang tiba-tiba melambat saat beban naik dan mengeluarkan desis terus dari port 5 katup 5/2 dipastikan mengalami keausan seal piston. Latihan: sebutkan dua gejala jika muffler yang tersumbat menjadi penyebabnya.</p>
  <h4>Batas Cakupan</h4><p>Analisis gejala lapangan; perbaikan dan penggantian seal merujuk manual pabrikan.</p>
  <h4>Keterkaitan</h4><p>Memanfaatkan pemahaman meter-out Bab 13 dan muffler Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Membuka lebar baut flow control untuk mengompensasi muffler yang kotor.</p>
  </details>
  <details>
  <summary><h3>C. Diagnosis Kegagalan Pindah Posisi Katup 5/2</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengidentifikasi penyebab spool katup macet di tengah akibat tekanan pilot rendah atau konflik sinyal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi penyebab spool katup macet di tengah akibat tekanan pilot rendah atau konflik sinyal.</p>
  <h4>Poin bahasan</h4><p>Katup bistabil yang menerima sinyal dari dua port pilot sekaligus (12 dan 14) tidak akan bisa bergeser ketika pulsa baru datang. Spool juga dapat lengket karena air atau grease mengering.</p>
  <h4>Definisi &amp; notasi</h4><p>Uji konflik sinyal dilakukan dengan melepas sementara salah satu selang pilot dan mengamati keberadaan tekanan sisa (Esposito, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bila kedua port pilot terbaca lebih dari 0 bar bersamaan, periksa katup sensor lawan atau kebutuhan kaskade.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rangkaian A+ B+ A- B-, jika sensor 1S2 terlambat kembali karena kotor, port 14 silinder B tetap bertekanan saat sinyal mundur datang. Latihan: sebutkan dampak adanya tekanan suplai di bawah pilot minimum katup.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada katup pneumatik murni; gangguan koil terbakar dibahas di Buku 11.</p>
  <h4>Keterkaitan</h4><p>Menindaklanjuti bahasan konflik Bab 15 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengganti katup 5/2 baru berulang kali tanpa menyelesaikan akar konflik sinyal.</p>
  </details>
  <details>
  <summary><h3>D. Diagnosis Gangguan Katup Logika dan Timer</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Mengecek kebocoran balik shuttle valve dan penyumbatan jarum pada time delay valve.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengecek kebocoran balik shuttle valve dan penyumbatan jarum pada time delay valve.</p>
  <h4>Poin bahasan</h4><p>Shuttle valve yang O-ring-nya aus membiarkan udara keluar lewat tombol tidak aktif sehingga tekanan drop. Timer pneumatik paling sering melenceng akibat minyak kental atau uap air menyumbat celah jarum kecil.</p>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi fungsi timer membandingkan waktu tunda terukur terhadap setelan awal pada tekanan konstan (Parr, 2011).</p>
  <h4>Rumus &amp; prosedur</h4><p>Deviasi timer lebih dari 20% pada tekanan stabil mengindikasikan kontaminasi orifis atau kebocoran tangki.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat tekanan di reservoir timer tidak pernah mencapai ambang pindah 3 bar meski sudah menunggu 15 s, periksa sambungan fitting tangki atau jarum tersumbat. Latihan: jelaskan gejala bila bola shuttle valve macet di satu sisi.</p>
  <h4>Batas Cakupan</h4><p>Pemecahan masalah komponen pasif dasar.</p>
  <h4>Keterkaitan</h4><p>Merujuk langsung Bab 9 dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menyetel ulang jarum timer setiap hari tanpa membersihkan filter pemisah air.</p>
  </details>
  <details>
  <summary><h3>E. Menyusun Daftar Periksa Pemeliharaan Harian Ringkas</h3></summary>
  <p><strong>Catatan:</strong> Fokus pemeriksaan: Membuat rutinitas pemeriksaan 5 menit guna mencegah henti mesin tak terduga di lantai produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membuat rutinitas pemeriksaan 5 menit guna mencegah henti mesin tak terduga di lantai produksi.</p>
  <h4>Poin bahasan</h4><p>Perawatan pencegahan sederhana seperti membuang air mangkuk filter, mendengarkan desis bocor saat mesin diam bertekanan, dan mengecek torsi braket sensor sudah mampu menekan mayoritas kegagalan dini.</p>
  <h4>Definisi &amp; notasi</h4><p>Pemeliharaan preventif dasar berfokus pada kebersihan udara, kekencangan sambungan, dan keselarasan mekanis (Croser &amp; Ebel, 2002).</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar cek harian: 1. Tekanan FRL; 2. Level air filter; 3. Kondisi selang/bocor; 4. Kebisingan/getaran abnormal.</p>
  <h4>Contoh &amp; latihan</h4><p>Menguras mangkuk filter otomatis yang macet sebelum air meluap ke jalur pipa melindungi puluhan katup 5/2 di hilir. Latihan: tentukan tiga item pemeriksaan mingguan tambahan untuk silinder berkecepatan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tingkat pengantar harian; sistem manajemen perawatan lengkap RCM ada di Buku 12 dan rumpun keandalan.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke Buku 11 (Elektro-Pneumatik) dan Buku 12 (ISO 4413/4414 &amp; Troubleshooting).</p>
  <h4>Kesalahan umum</h4><p>Menganggap komponen pneumatik bebas perawatan sama sekali sampai mesin berhenti.</p>
  </details>
</details>

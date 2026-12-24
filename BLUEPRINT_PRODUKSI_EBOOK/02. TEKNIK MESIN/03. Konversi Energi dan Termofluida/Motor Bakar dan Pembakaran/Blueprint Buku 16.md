<h1>Nyala yang Dikendalikan: Pengapian dan Pembakaran di Dalam Silinder</h1>

<p>Cetak biru produksi buku — Bidang <strong>02. TEKNIK MESIN</strong>, Cabang <strong>03. Konversi Energi dan Termofluida</strong>, Rumpun <strong>Motor Bakar dan Pembakaran</strong>, Berkas <strong>Blueprint Buku 16.md</strong> (No. 177).</p>

<p><strong>Batas Cakupan:</strong> Sistem pengapian SI (koil induktif, breakerless, DIS/direct ignition, COP, busi: elektroda, celah, rentang panas); proses pembakaran SI (inti nyala/flame kernel, propagasi nyala laminar dan turbulen, variasi siklus, knocking/detonasi, kebutuhan oktan mesin, dan pre-ignition); proses pembakaran CI (tunda penyalaan/ignition delay, pembakaran cepat premixed, pembakaran difusi terkendali, afterburning, autoignisi, dan bilangan setana dalam konteks penyalaan); serta pengaruh turbulensi, swirl/tumble/squish, suhu muatan, rasio kompresi, geometri ruang bakar, dan EGR terhadap laju pembakaran. TIDAK membahas siklus termodinamika ideal Otto/Diesel/Atkinson (milik Buku 13), tidak membahas sifat fisikokimia bahan bakar dan pengujian standar angka oktan/setana secara lengkap (milik Buku 14), tidak membahas sistem suplai dan injeksi bahan bakar (milik Buku 15), tidak membahas perancangan elektronik ECU dan kontrol knocking detail (milik Buku 22), serta tidak membahas termokimia pembakaran formal (milik Buku 69).</p>

<h2>Daftar Pustaka Utama</h2>

<ol>

  <li>Heywood, J. B. (2018). Internal Combustion Engine Fundamentals (2nd ed.). McGraw-Hill Education. ISBN 978-1-260-11610-6.</li>

  <li>Stone, R. (2012). Introduction to Internal Combustion Engines (4th ed.). Palgrave Macmillan / SAE International. ISBN 978-1-137-02829-7.</li>

  <li>Pulkrabek, W. W. (2014). Engineering Fundamentals of the Internal Combustion Engine (2nd ed.). Pearson Education. ISBN 978-0-13-140570-7.</li>

  <li>Turns, S. R., & Haworth, D. C. (2021). An Introduction to Combustion: Concepts and Applications (4th ed.). McGraw-Hill. ISBN 978-1-260-47769-6.</li>

  <li>Robert Bosch GmbH. (2022). Bosch Automotive Handbook (11th ed.). Wiley-VCH. ISBN 978-1-119-91190-6.</li>

  <li>ASTM International. (2023). ASTM D613: Standard Test Method for Cetane Number of Diesel Fuel Oil. West Conshohocken, PA: ASTM International.</li>

  <li>SAE International. (2017). SAE J548 / J549: Spark Plugs and Preignition Rating Test Practices. Warrendale, PA: SAE International.</li>

  <li>Dec, J. E. (1997). A Conceptual Model of DI Diesel Combustion Based on Laser-Sheet Imaging. SAE Technical Paper 970873. https://doi.org/10.4271/970873.</li>

</ol>

<h2>Daftar Bab Buku 16</h2>

<details>
<summary><h2>Bab 1: Peta Arsitektur Pengapian dan Rezim Pembakaran Motor Bakar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan cara penyalaan dan perkembangan pembakaran di dalam silinder motor empat langkah, dengan perhatian pada hubungan antara sudut engkol, tekanan, dan pelepasan panas. Bab ini juga menetapkan batas pembahasan agar analisis pembakaran tidak tercampur dengan kajian siklus ideal, sifat bahan bakar, sistem suplai, kinerja mesin, atau kendali elektronik.</p>

  <details>
  <summary><h3>A. Klasifikasi penyalaan bunga api (SI) dan penyalaan kompresi (CI) dalam siklus empat langkah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan SI dan CI berdasarkan cara campuran disiapkan serta sumber pemicu pembakarannya sepanjang siklus empat langkah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan langkah isap, kompresi, usaha, dan buang serta membedakan penyalaan oleh bunga api pada SI dari penyalaan mandiri akibat kompresi pada CI.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Pada SI, campuran udara–bahan bakar disiapkan sebelum atau selama masuk ke silinder; busi memberikan bunga api menjelang titik mati atas (TMA) pada akhir kompresi.</li>
  <li>Pada CI, udara dikompresi terlebih dahulu; bahan bakar yang diinjeksikan ke udara panas menyala setelah mengalami persiapan fisik dan kimia yang sesuai.</li>
  <li>Kedua jenis mesin menjalani empat langkah dalam dua putaran poros engkol, tetapi lokasi dan cara pembentukan campuran serta pemicu pembakarannya berbeda (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>SI adalah <em>spark ignition</em> atau penyalaan bunga api; CI adalah <em>compression ignition</em> atau penyalaan kompresi. TMA dan TMB masing-masing berarti titik mati atas dan titik mati bawah. Sudut engkol, θ, dinyatakan dalam derajat sudut engkol (°CA); satu siklus empat langkah berlangsung selama 720°CA.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menata urutan peristiwa, tetapkan θ = 0°CA pada TMA kompresi dan gunakan satu rentang siklus 720°CA. Tandai langkah kompresi, usaha, buang, dan isap sesuai urutan poros engkol; tempatkan pemicuan bunga api SI atau awal injeksi CI berdasarkan kondisi operasi yang sedang dianalisis. Urutan ini merupakan peta peristiwa, bukan persamaan prediksi waktu nyala (Heywood, 2018; Pulkrabek, 2014).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika putaran mesin 1.800 putaran/menit, satu putaran poros engkol berlangsung 60/1.800 = 0,0333 s dan siklus empat langkah berlangsung 0,0667 s. Latihan: gambarkan diagram 720°CA dan beri label empat langkah serta lokasi relatif pemicuan SI dan awal injeksi CI menjelang atau sekitar TMA kompresi.</p>
  <h4>Batas Cakupan</h4><p>Penjelasan ini tidak membahas perancangan busi, pompa atau injektor, karburator, maupun pemilihan angka oktana dan setana; topik-topik tersebut berada pada Buku 15 dan Buku 14.</p>
  <h4>Keterkaitan</h4><p>Peta empat langkah menjadi kerangka untuk subbab B–E. Analisis ideal siklus termodinamika dirujuk ke Buku 13, sedangkan sifat dasar bahan bakar dan sistem suplai dirujuk ke Buku 14 dan Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CI tidak memerlukan peristiwa pemicuan sama sekali adalah keliru: injeksi dan keterlambatan penyalaan menentukan awal pembakarannya. Kekeliruan lain ialah menyamakan awal injeksi dengan awal pembakaran.</p>
  </details>

  <details>
  <summary><h3>B. Tahapan peristiwa sudut engkol: pengapian, inisiasi, pembakaran utama, dan ekspansi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyusun peristiwa pemicu, awal pelepasan panas, pembakaran dominan, dan ekspansi pada sumbu sudut engkol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan peristiwa pemicuan dari awal pembakaran dan menunjukkan bagaimana pembakaran berlanjut ketika piston bergerak melewati TMA ke langkah usaha.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Pada SI, pemicuan adalah pelepasan bunga api; inisiasi pembakaran terjadi setelah terbentuk inti nyala yang mampu berkembang.</li>
  <li>Pada CI, awal injeksi mendahului atau beririsan dengan keterlambatan penyalaan; pembakaran bermula ketika sebagian bahan bakar yang telah disiapkan menyala.</li>
  <li>Pembakaran utama berlangsung ketika pelepasan panas menaikkan tekanan dan berinteraksi dengan gerak ekspansi. Tekanan puncak dapat terjadi setelah TMA, bergantung pada fase pembakaran dan kondisi operasi (Heywood, 2018; Stone, 2012; Turns &amp; Haworth, 2021).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>θ adalah sudut engkol relatif terhadap TMA yang dipilih; θ &lt; 0°CA menunjukkan sebelum TMA dan θ &gt; 0°CA menunjukkan sesudah TMA. Keterlambatan penyalaan adalah selang antara peristiwa pemicu yang relevan dan awal pembakaran terukur; definisi operasionalnya harus menyebut metode penentuan awal tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk data beresolusi sudut, urutkan sinyal menurut θ, tandai pemicuan atau awal injeksi, lalu tentukan awal pelepasan panas dan perkembangan pembakaran dengan metode analisis yang dinyatakan. Pisahkan lokasi tekanan maksimum, θ<sub>p,max</sub>, dari lokasi pemicuan. Jangan menetapkan satu sudut tetap sebagai nilai universal; hasil bergantung pada mesin, beban, putaran, dan kondisi pengujian (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam contoh pencatatan, bunga api terjadi pada −20°CA, awal pembakaran teridentifikasi pada −8°CA, dan tekanan maksimum tercatat pada +12°CA terhadap TMA kompresi. Latihan: hitung selang sudut dari bunga api ke awal pembakaran dan jelaskan mengapa tekanan maksimum tidak harus terjadi tepat saat bunga api.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan algoritme pemrosesan sinyal ketukan atau rancangan kendali ECU; cakupan tersebut ditempatkan pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Urutan peristiwa ini mendasari definisi CA10, CA50, CA90, dan durasi bakar pada subbab E serta membantu membaca perbedaan SI–CI pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sudut bunga api dengan sudut awal pembakaran mengabaikan waktu yang diperlukan inti nyala untuk berkembang. Pada CI, menyamakan awal injeksi dengan awal pembakaran mengabaikan keterlambatan penyalaan.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan rezim premixed SI dan difusi-sebagian-premixed CI pada tekanan puncak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan mekanisme dominan pembakaran SI dan CI serta kaitannya dengan bentuk kurva tekanan di sekitar TMA.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa pembakaran SI umumnya berkembang sebagai rambatan nyala dalam campuran yang telah tercampur, sedangkan pembakaran CI melibatkan kontribusi proses premixed dan pencampuran-difusi.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Dalam SI, campuran yang relatif premixed terbakar melalui rambatan muka nyala dari inti yang dibentuk oleh busi; turbulensi dan kondisi campuran memengaruhi laju rambat (Heywood, 2018; Stone, 2012).</li>
  <li>Dalam CI, bahan bakar diinjeksikan ke udara panas; bagian bahan bakar yang telah bercampur selama keterlambatan penyalaan dapat terbakar cepat, sementara pembakaran berikutnya banyak dipengaruhi pencampuran bahan bakar–udara dan difusi.</li>
  <li>Fase pembakaran relatif terhadap TMA memengaruhi pelepasan panas, tekanan puncak, dan kerja ekspansi. Nilai tekanan puncak bukan ukuran tunggal mutu pembakaran dan harus ditafsirkan bersama kondisi operasi (Pulkrabek, 2014; Turns &amp; Haworth, 2021).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Premixed</em> berarti bahan bakar dan oksidator telah bercampur sebelum pembakaran lokal berlangsung. Pembakaran difusi dibatasi oleh proses pencampuran reaktan di sekitar zona reaksi. Tekanan puncak, p<sub>max</sub>, adalah tekanan silinder maksimum dalam rentang sudut yang ditentukan; θ<sub>p,max</sub> menyatakan lokasinya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva p(θ) pada kondisi mesin dan metode pengukuran yang sebanding. Catat p<sub>max</sub> dan θ<sub>p,max</sub>, lalu hubungkan keduanya dengan fase pembakaran serta CA10–CA90 bila tersedia. Jangan menyimpulkan jenis rezim hanya dari p<sub>max</sub>; gunakan informasi cara pembentukan campuran dan perkembangan pembakaran (Heywood, 2018; Pulkrabek, 2014).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua pengujian pada kondisi yang sama menghasilkan p<sub>max</sub> sebesar 5,0 MPa pada +10°CA dan 5,0 MPa pada +18°CA. Latihan: jelaskan informasi yang berbeda dari θ<sub>p,max</sub> kedua pengujian dan sebutkan data tambahan yang diperlukan sebelum menilai perbedaan pembakarannya.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menurunkan laju reaksi kimia atau model pembakaran rinci; termokimia formal ditempatkan pada Buku 69. Analisis kinerja poros dan konsumsi spesifik berada pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Perbedaan rezim pembakaran melengkapi klasifikasi SI–CI pada subbab A dan memberi konteks fisik bagi parameter pembakaran pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh pembakaran CI sebagai difusi murni mengabaikan pembakaran premixed awal. Menganggap tekanan puncak yang lebih tinggi selalu berarti pembakaran lebih baik juga mengabaikan fase pembakaran dan batas mekanis mesin.</p>
  </details>

  <details>
  <summary><h3>D. Peta pemisah domain terhadap siklus termodinamika (Buku 13), bahan bakar (Buku 14), dan suplai (Buku 15)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan pembagian materi antarbuku agar peta pembakaran berfokus pada peristiwa di dalam silinder tanpa mengulang topik tetangga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengarahkan pembaca ke buku yang tepat untuk pembahasan siklus ideal, sifat bahan bakar, dan perangkat suplai, sambil mempertahankan fokus bab ini pada pengapian dan perkembangan pembakaran.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Buku 13 mencakup siklus termodinamika ideal; bab ini memakai urutan langkah mesin sebagai kerangka, bukan mengulang analisis siklus ideal.</li>
  <li>Buku 14 membahas sifat dasar bahan bakar, termasuk RON dan CN; bab ini hanya menggunakannya sebagai konteks pemilihan bahan bakar dan tidak menurunkan metode pengukuran sifat tersebut.</li>
  <li>Buku 15 membahas karburator dan injeksi sebagai sistem suplai; bab ini membahas bagaimana peristiwa penyalaan dan pembakaran berlangsung setelah campuran disiapkan atau bahan bakar diinjeksikan (Heywood, 2018; Bosch, 2022).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>RON adalah angka oktana riset yang mengindikasikan karakteristik ketahanan terhadap ketukan pada metode uji yang ditetapkan; CN adalah angka setana yang berkaitan dengan mutu penyalaan bahan bakar diesel. Keduanya merupakan sifat/indikator bahan bakar, bukan parameter sudut pembakaran aktual dalam satu siklus mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mengklasifikasikan pertanyaan, tanyakan apakah yang dicari ialah (1) hubungan ideal tekanan–volume dan efisiensi siklus—Buku 13; (2) sifat bahan bakar seperti RON atau CN—Buku 14; (3) perangkat dan cara penyaluran bahan bakar—Buku 15; atau (4) waktu dan perkembangan pembakaran di silinder—bab ini. Jangan mencampur RON/CN dengan CA10/CA50/CA90.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika spesifikasi bahan bakar menyebut RON 95, satuannya tidak berdimensi dan angka itu bukan sudut pengapian 95°CA. Latihan: klasifikasikan tiga pertanyaan berikut ke buku yang sesuai: efisiensi siklus ideal, karakteristik CN bahan bakar, dan sudut CA50 hasil pengujian.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menyajikan analisis siklus ideal, prosedur penentuan RON/CN, maupun desain atau kalibrasi sistem suplai. Pengendalian elektronik dan pemrosesan sinyal ketukan juga bukan cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Pemisahan ini memungkinkan pembaca memakai Buku 13–15 sebagai rujukan prasyarat, lalu melanjutkan dari pembakaran ke IMEP, BP, dan BSFC di Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menyebut angka oktana atau setana sebagai ukuran langsung kecepatan pembakaran dalam silinder adalah penyederhanaan yang tidak tepat. Demikian pula, injeksi sebagai perangkat suplai tidak sama dengan pembakaran sebagai proses di dalam silinder.</p>
  </details>

  <details>
  <summary><h3>E. Parameter pembanding kinerja pembakaran: CA10, CA50, CA90, dan durasi bakar</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan penanda sudut engkol berbasis fraksi pembakaran untuk membandingkan fase dan lama perkembangan pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan CA10, CA50, CA90, dan durasi CA10–CA90 serta menjelaskan syarat agar hasil perbandingan dapat ditafsirkan dengan benar.</p>
  <h4>Poin bahasan</h4><ul>
  <li>CA10, CA50, dan CA90 adalah sudut engkol ketika fraksi pembakaran kumulatif yang ditetapkan mencapai masing-masing 10%, 50%, dan 90%, menurut definisi analisis yang dipakai.</li>
  <li>Durasi bakar CA10–CA90 dihitung sebagai selisih sudut ketika fraksi mencapai 90% dan 10%; parameter ini tidak dengan sendirinya mencakup seluruh tahap awal maupun akhir pembakaran.</li>
  <li>Perbandingan menuntut prosedur pengolahan, referensi TMA, kondisi pengujian, dan definisi fraksi pembakaran yang konsisten (Heywood, 2018; Pulkrabek, 2014; Turns &amp; Haworth, 2021).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>CAx adalah sudut engkol pada fraksi kumulatif x% yang dihitung dari indikator pembakaran terpilih. Durasi utama yang digunakan di sini ialah Δθ<sub>10–90</sub> = CA90 − CA10, dinyatakan dalam °CA. Angka CAx bersifat relatif terhadap referensi TMA dan konvensi analisis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi TMA kompresi sebagai referensi, tetapkan metode memperoleh fraksi pembakaran kumulatif, lalu interpolasikan sudut saat kurva melewati 0,10; 0,50; dan 0,90. Hitung Δθ<sub>10–90</sub> = CA90 − CA10. Cantumkan metode, resolusi sudut, dan kondisi uji; jangan membandingkan nilai dari definisi atau prosedur yang berbeda tanpa penjelasan (Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika CA10 = −8°CA dan CA90 = +32°CA, maka Δθ<sub>10–90</sub> = 32 − (−8) = 40°CA. Jika CA50 = +9°CA, nilainya menunjukkan sudut ketika fraksi kumulatif mencapai 50% menurut metode yang digunakan. Latihan: hitung durasi CA10–CA90 untuk CA10 = −5°CA dan CA90 = +27°CA, lalu nyatakan satuannya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan satu algoritme universal untuk menghitung pelepasan panas atau fraksi pembakaran. Kinerja mesin seperti IMEP, BP, dan BSFC dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Parameter ini mengubah urutan peristiwa pada subbab B menjadi ukuran yang dapat dibandingkan dan membantu menafsirkan perbedaan rezim SI–CI pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menukar CA50 dengan tekanan puncak atau menganggap CA50 selalu bertepatan dengan TMA merupakan kekeliruan. Menghitung durasi sebagai CA10 − CA90 menghasilkan tanda yang salah untuk urutan pembakaran normal.</p>
  </details>

  <details>
  <summary><h3>F. Peta standar uji dan literatur rujukan utama bidang pengapian serta pembakaran silinder</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memberi peta sumber rujukan yang diizinkan untuk teori mesin, karakterisasi penyalaan bahan bakar, dan standar terkait komponen pengapian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membantu pembaca memilih jenis rujukan yang sesuai dengan pertanyaan teknis dan membedakan buku teks, standar uji bahan bakar, serta standar SAE terkait pengapian.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Heywood (2018), Stone (2012), Pulkrabek (2014), Turns &amp; Haworth (2021), dan Bosch (2022) menjadi rujukan untuk prinsip mesin, proses pembakaran, serta konteks sistem pengapian dan mesin.</li>
  <li>ASTM D613 (2023) adalah rujukan metode penentuan angka setana bahan bakar diesel dengan mesin uji standar; standar ini bukan prosedur untuk mengukur CA50 pembakaran pada mesin penelitian.</li>
  <li>SAE J548/J549 (2017) dirujuk untuk persyaratan atau karakteristik terkait busi sesuai ruang lingkup dokumen yang berlaku; periksa edisi, status, dan ruang lingkup resmi sebelum menerapkannya (ASTM D613, 2023; SAE J548/J549, 2017).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Standar uji menetapkan metode atau persyaratan dalam ruang lingkup tertentu, sedangkan buku teks memberikan uraian dan kerangka analisis. ASTM adalah organisasi pengembang standar; SAE adalah organisasi profesi yang menerbitkan dokumen teknis. Nomor dan tahun dalam sitasi mengidentifikasi rujukan yang digunakan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sumber berdasarkan besaran yang hendak ditentukan: gunakan buku teks untuk memahami proses silinder; ASTM D613 untuk metode angka setana dalam ruang lingkupnya; dan SAE J548/J549 untuk ketentuan busi yang tercakup dokumen. Sebelum pengujian atau keputusan kepatuhan, periksa naskah resmi untuk edisi terkini, definisi, peralatan, dan prosedur lengkap (ASTM D613, 2023; SAE J548/J549, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Pengujian CA10–CA90 pada silinder memerlukan metode pengukuran dan analisis pembakaran yang dinyatakan; ASTM D613 tidak boleh diperlakukan sebagai metode CA tersebut. Latihan: pilih rujukan yang tepat untuk (1) angka setana bahan bakar diesel dan (2) persyaratan busi, lalu jelaskan batas penggunaan masing-masing.</p>
  <h4>Batas Cakupan</h4><p>Ringkasan ini bukan pengganti teks resmi standar dan tidak mengutip rincian prosedur uji atau persyaratan yang memerlukan pemeriksaan dokumen lengkap. Daftar rujukan dibatasi pada sumber yang ditetapkan untuk bab ini.</p>
  <h4>Keterkaitan</h4><p>Peta rujukan mendukung definisi rezim SI–CI, peristiwa sudut engkol, serta parameter pembakaran pada subbab A–E tanpa memperluas pembahasan ke topik buku lain.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua standar pengapian sebagai metode pengukuran pembakaran silinder adalah keliru. Kesalahan lain ialah menerapkan prosedur suatu standar di luar ruang lingkup atau edisi yang berlaku.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Dasar Tegangan Tinggi dan Rangkaian Koil Pengapian Induktif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pembentukan tegangan tinggi pada koil induktif melalui penyimpanan energi magnetik dan pemutusan arus primer. Pembahasan mencakup respons rangkaian, rugi-rugi, serta cara membaca bagian utama gelombang tegangan sekunder tanpa membahas kendali ECU atau analisis pembakaran lanjutan.</p>

  <details>
  <summary><h3>A. Prinsip induktansi bersama, arus primer, dan penyimpanan energi magnetik koil</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan arus primer, fluks magnetik, induktansi bersama, dan energi yang tersimpan sebelum pemutusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana arus pada lilitan primer membentuk fluks di inti, mengkopelkan energi ke lilitan sekunder, dan menyediakan energi magnetik yang kelak dapat menghasilkan tegangan tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Arus primer membentuk medan magnet dan fluks pada inti koil.</li><li>Perubahan fluks yang mengait kedua lilitan menimbulkan gaya gerak listrik induksi; besar kopling dinyatakan melalui induktansi bersama.</li><li>Energi magnetik ideal pada induktor linear bertambah sebanding dengan kuadrat arus primer.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>i</em><sub>p</sub> adalah arus primer (A), <em>i</em><sub>s</sub> arus sekunder (A), <em>L</em><sub>p</sub> induktansi primer (H), <em>M</em> induktansi bersama (H), <em>N</em><sub>p</sub> dan <em>N</em><sub>s</sub> jumlah lilitan primer dan sekunder, serta <em>&lambda;</em> keterkaitan fluks (Wb·lilitan). Tanda tegangan induksi mengikuti hukum Lenz: polaritasnya menentang perubahan fluks yang menyebabkannya.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model linear, keterkaitan fluks primer dapat ditulis &lambda;<sub>p</sub> = <em>L</em><sub>p</sub><em>i</em><sub>p</sub>, sedangkan kontribusi kopling antarlilitan dinyatakan oleh <em>M</em>. Tegangan induksi sekunder memenuhi <em>v</em><sub>s</sub> = −<em>N</em><sub>s</sub>d&Phi;/dt, atau, dalam model terkopel, <em>v</em><sub>s</sub> = −<em>M</em>d<em>i</em><sub>p</sub>/dt. Energi tersimpan ideal adalah <em>W</em> = ½<em>L</em><sub>p</sub><em>i</em><sub>p</sub><sup>2</sup>. Untuk memperkirakan energi, tentukan induktansi dan arus tepat sebelum pemutusan, lalu gunakan persamaan energi; energi nyata yang sampai ke celah busi lebih kecil karena rugi dan pembagian energi pada rangkaian.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <em>L</em><sub>p</sub> = 3,0 mH dan arus primer sebelum pemutusan 6,0 A, energi magnetik idealnya adalah ½ × 0,0030 H × (6,0 A)<sup>2</sup> = 0,054 J. Latihan: hitung energi ideal jika induktansi 2,5 mH dan arus primer 5,0 A; nyatakan hasil dalam joule.</p>
  <h4>Batas Cakupan</h4><p>Model induktansi linear tidak menggambarkan secara lengkap kejenuhan inti, perubahan kopling terhadap kondisi operasi, maupun distribusi energi selama pelepasan.</p>
  <h4>Keterkaitan</h4><p>Konsep ini menjadi dasar untuk memahami konstanta waktu dan dwell pada Subbab B serta tegangan induksi saat pemutusan pada Subbab C (Stone, 2012; Turns &amp; Haworth, 2021; Bosch, 2022).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan energi yang tersimpan di koil dengan energi yang seluruhnya dilepas pada celah busi, atau menganggap tegangan sekunder hanya ditentukan oleh rasio jumlah lilitan tanpa memperhitungkan laju perubahan fluks dan beban rangkaian.</p>
  </details>

  <details>
  <summary><h3>B. Konstanta waktu L/R dan pengaruh waktu dwell terhadap kejenuhan fluks inti</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan kenaikan arus primer selama dwell serta batas penggunaan model induktor linear saat inti mendekati jenuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung respons arus primer rangkaian RL sederhana dan menjelaskan mengapa dwell yang lebih lama tidak selalu menghasilkan pertambahan energi yang sebanding.</p>
  <h4>Poin bahasan</h4><ul><li>Konstanta waktu menentukan laju awal kenaikan arus pada rangkaian primer RL.</li><li>Arus primer dalam model linear mendekati nilai tunaknya secara eksponensial.</li><li>Saat inti mendekati kejenuhan, induktansi efektif menurun dan arus dapat meningkat lebih cepat, sehingga arus serta pemanasan perlu dibatasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>R</em> adalah resistansi total seri primer dalam ohm (&Omega;), <em>L</em> induktansi primer dalam henry (H), &tau; konstanta waktu dalam sekon (s), dan <em>t</em><sub>d</sub> waktu dwell dalam sekon. Model RL di sini menganggap tegangan sumber dan parameter rangkaian tetap serta mengabaikan kejenuhan inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konstanta waktu rangkaian adalah &tau; = <em>L</em>/<em>R</em>. Untuk tegangan tetap <em>V</em> dan arus awal nol, arus ideal selama pengisian adalah <em>i</em><sub>p</sub>(<em>t</em>) = (<em>V</em>/<em>R</em>)[1 − exp(−<em>t</em>/&tau;)]. Tentukan <em>L</em> dan <em>R</em>, hitung &tau;, lalu evaluasi arus pada <em>t</em><sub>d</sub>. Pada koil nyata, gunakan karakteristik arus atau induktansi yang sesuai karena kejenuhan dan rangkaian penggerak membuat respons menyimpang dari model linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk <em>L</em> = 3,0 mH dan <em>R</em> = 1,5 &Omega;, &tau; = 0,0030 H/1,5 &Omega; = 0,0020 s atau 2,0 ms. Latihan: dengan <em>V</em> = 12 V dan dwell 2,0 ms, hitung arus ideal menggunakan persamaan RL; nyatakan hasil dalam ampere dan bandingkan dengan nilai tunak <em>V</em>/<em>R</em>.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tidak mencakup strategi pembatas arus, variasi tegangan suplai, pemanasan lilitan, atau pemodelan kurva magnetisasi inti secara rinci.</p>
  <h4>Keterkaitan</h4><p>Arus pada akhir dwell menentukan energi awal yang tersedia saat pemutusan, sebagaimana dibahas pada Subbab A dan C (Stone, 2012; Bosch, 2022; Turns &amp; Haworth, 2021).</p>
  <h4>Kesalahan umum</h4><p>Menganggap arus primer selalu naik secara eksponensial dengan induktansi tetap, atau memperpanjang dwell tanpa batas dengan anggapan energi berguna terus bertambah secara proporsional.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan tegangan balik induksi sekunder saat pemutusan arus primer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan hubungan antara cepatnya penurunan arus primer, perubahan fluks, dan tegangan sekunder yang timbul saat sakelar primer membuka.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hukum induksi untuk menjelaskan pembentukan tegangan sekunder dan mengenali batas pendekatan rasio lilitan pada koil nyata.</p>
  <h4>Poin bahasan</h4><ul><li>Pemutusan arus primer menyebabkan fluks inti berubah cepat.</li><li>Tegangan induksi bergantung pada jumlah lilitan sekunder dan laju perubahan fluks yang mengait lilitan.</li><li>Tegangan aktual dibatasi oleh beban, kapasitansi, kebocoran fluks, rugi, serta kondisi celah busi dan isolasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>v</em><sub>s</sub> adalah tegangan induksi sekunder (V), <em>N</em><sub>s</sub> jumlah lilitan sekunder, &Phi; fluks magnetik yang mengait lilitan (Wb), dan <em>M</em> induktansi bersama (H). Tanda negatif menyatakan arah induksi yang menentang perubahan fluks.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan umum tegangan induksi adalah <em>v</em><sub>s</sub> = −<em>N</em><sub>s</sub>d&Phi;/dt. Dalam pendekatan rangkaian terkopel, <em>v</em><sub>s</sub> = −<em>M</em>d<em>i</em><sub>p</sub>/dt. Untuk estimasi rata-rata selama interval singkat, gunakan |<em>v</em><sub>s</sub>| &asymp; <em>M</em>|&Delta;<em>i</em><sub>p</sub>|/&Delta;<em>t</em>, dengan satuan H·A/s = V. Nilai ini bukan ramalan puncak tegangan sistem karena interaksi koil, kapasitansi, kebocoran, dan beban menentukan bentuk gelombang sebenarnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika <em>M</em> = 0,10 H dan arus primer turun 5,0 A dalam 0,50 ms, estimasi magnitudo tegangan induksi rata-rata adalah 0,10 H × 5,0 A/0,00050 s = 1,0 kV. Latihan: hitung estimasi magnitudo jika perubahan arus 4,0 A terjadi dalam 0,20 ms dan <em>M</em> = 0,080 H.</p>
  <h4>Batas Cakupan</h4><p>Persamaan ini menjelaskan induksi, bukan tegangan puncak yang pasti muncul pada terminal koil atau busi; nilai puncak memerlukan karakterisasi rangkaian dan kondisi beban.</p>
  <h4>Keterkaitan</h4><p>Perubahan fluks bergantung pada arus akhir dwell (Subbab B), sedangkan kapasitansi parasitik dan bentuk gelombang pelepasan dibahas pada Subbab D dan E (Turns &amp; Haworth, 2021; Bosch, 2022; Stone, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan rasio lilitan sebagai satu-satunya penentu tegangan sekunder, mengabaikan laju perubahan fluks, atau menafsirkan estimasi rata-rata sebagai nilai puncak terukur.</p>
  </details>

  <details>
  <summary><h3>D. Rugi resistif, rugi arus pusar inti besi, dan kapasitansi parasitik kabel tegangan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri sumber rugi pada koil serta pengaruh kapasitansi kabel terhadap pembentukan dan peredaman transien tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi mekanisme yang mengurangi energi tersedia dan menjelaskan mengapa kabel tegangan tinggi ikut menjadi bagian dari rangkaian transien.</p>
  <h4>Poin bahasan</h4><ul><li>Resistansi lilitan mengubah sebagian energi listrik menjadi panas.</li><li>Perubahan fluks pada inti konduktif dapat menimbulkan arus pusar dan rugi inti; desain inti membantu membatasinya.</li><li>Kabel dan komponen sekeliling memiliki kapasitansi parasitik yang dapat menyimpan muatan, memengaruhi transien, dan berinteraksi dengan induktansi rangkaian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>R</em> adalah resistansi dalam ohm (&Omega;), <em>i</em> arus dalam ampere (A), <em>P</em><sub>Cu</sub> rugi daya resistif dalam watt (W), <em>C</em><sub>p</sub> kapasitansi parasitik dalam farad (F), dan <em>V</em> tegangan dalam volt (V). Rugi arus pusar adalah bagian rugi inti akibat arus terinduksi di dalam bahan inti.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rugi Joule sesaat pada resistansi dapat dihitung dengan <em>P</em><sub>Cu</sub> = <em>i</em><sup>2</sup><em>R</em>; energi yang hilang selama selang waktu adalah integral daya terhadap waktu. Energi yang tersimpan pada kapasitansi ideal adalah <em>W</em><sub>C</sub> = ½<em>C</em><sub>p</sub><em>V</em><sup>2</sup>. Untuk menilai pengaruh kabel, ukur atau gunakan spesifikasi kapasitansinya, lalu pertimbangkan bersama induktansi dan beban rangkaian; jangan menganggap kabel sebagai konduktor ideal tanpa kapasitansi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tegangan 20 kV, kapasitansi parasitik 100 pF menyimpan energi ideal ½ × 100 × 10<sup>−12</sup> F × (20 × 10<sup>3</sup> V)<sup>2</sup> = 0,020 J. Latihan: hitung energi pada kapasitansi 80 pF ketika tegangannya 15 kV, dengan hasil dalam joule.</p>
  <h4>Batas Cakupan</h4><p>Rumus kapasitansi menganggap komponen ideal dan tidak menetapkan bentuk gelombang aktual; pengukuran pada tegangan tinggi harus menggunakan peralatan dan prosedur yang sesuai rating keselamatan serta standar yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Rugi-rugi mengurangi energi yang tersedia untuk pelepasan, sedangkan kapasitansi kabel berkontribusi pada osilasi dan peredaman yang dapat terlihat pada gelombang sekunder (Stone, 2012; Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh energi kapasitif kabel hilang sebagai panas, menyamakan rugi resistif dengan rugi inti, atau mengabaikan kapasitansi kabel ketika membandingkan bentuk gelombang dari konfigurasi pengukuran yang berbeda.</p>
  </details>

  <details>
  <summary><h3>E. Pengukuran bentuk gelombang tegangan sekunder (kV line, spark line, dan ring-down)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan bagian-bagian utama jejak tegangan sekunder dan cara mendokumentasikan pengukuran agar dapat dibandingkan secara tertib.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali tegangan penyalaan, bagian garis percikan, dan osilasi ring-down pada rekaman tegangan sekunder, serta membedakan pembacaan kualitatif dari diagnosis yang memerlukan konteks tambahan.</p>
  <h4>Poin bahasan</h4><ul><li><em>kV line</em> menunjukkan lonjakan tegangan yang diperlukan untuk memulai pelepasan pada celah busi dalam kondisi saat itu.</li><li><em>Spark line</em> adalah bagian gelombang selama pelepasan berlangsung; tinggi dan durasinya dipengaruhi kondisi rangkaian serta busi.</li><li><em>Ring-down</em> berupa osilasi yang mereda setelah pelepasan, terkait pertukaran energi dan redaman pada rangkaian.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>kV</em> adalah kilovolt (1 kV = 10<sup>3</sup> V). <em>kV line</em> dan <em>spark line</em> merupakan sebutan untuk bagian tampilan gelombang, bukan satuan atau nilai universal. Ring-down merujuk pada osilasi yang amplitudonya menurun terhadap waktu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam sinyal dengan alat ukur, probe, dan metode kopling yang sesuai untuk sistem tegangan tinggi; patuhi batas rating alat dan prosedur keselamatan. Tetapkan skala tegangan, skala waktu, kondisi pengujian, serta titik pengukuran. Identifikasi lonjakan awal sebagai tegangan penyalaan, bagian pelepasan sebagai spark line, dan osilasi mereda sesudahnya sebagai ring-down. Bandingkan hasil hanya dengan rekaman yang diperoleh menggunakan konfigurasi dan kondisi sebanding; pembacaan bentuk gelombang bukan pengganti pemeriksaan sistem secara menyeluruh (SAE J548/J549, 2017; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya, rekaman menunjukkan puncak penyalaan 12 kV, spark line selama 1,0 ms, lalu osilasi yang mereda. Durasi 1,0 ms setara 0,0010 s; angka ini hanya menggambarkan contoh rekaman, bukan batas baku. Latihan: pada rekaman hipotetis dengan puncak 9,0 kV dan spark line 0,80 ms, tentukan bagian yang mewakili tegangan penyalaan dan durasi pelepasan dalam sekon.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan nilai ambang universal untuk menyatakan komponen rusak dan tidak membahas pemrosesan sinyal ECU atau diagnosis berbasis DSP.</p>
  <h4>Keterkaitan</h4><p>Bentuk gelombang merupakan hasil gabungan energi koil (Subbab A–C), rugi dan kapasitansi rangkaian (Subbab D), serta kondisi pengukuran; prosedur dan terminologi pengujian mengacu pada panduan otomotif yang relevan (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan kerusakan hanya dari satu puncak tegangan, menyamakan durasi spark line dengan seluruh waktu dwell, atau membandingkan jejak tanpa menyamakan skala, titik ukur, dan kondisi pengujian.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Transisi Pengapian Elektronik Tanpa Platina (Breakerless Ignition)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas penggantian kontak pemutus mekanis dengan sensor posisi dan sakelar elektronik untuk mengendalikan arus primer koil pengapian. Uraian mencakup pembentukan pulsa, pengendalian waktu pengisian koil, serta hubungan antara kondisi operasi mesin dan saat percikan tanpa membahas pemrosesan ketukan berbasis ECU.</p>

  <details>
  <summary><h3>A. Keterbatasan kontak platina mekanis: arcing, bounce pada putaran tinggi, dan keausan rub block</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah sumber ketidakstabilan waktu pemutusan arus pada distributor berplatina dan dampaknya terhadap konsistensi percikan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana percikan listrik pada kontak, pantulan kontak, dan keausan mekanis dapat mengubah waktu serta mutu pemutusan arus primer koil.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Arcing terjadi ketika kontak mulai terpisah sementara arus induktif masih mengalir; energi pada rangkaian primer dapat mempertahankan busur dan mempercepat kerusakan permukaan kontak.</li>
  <li>Pada putaran tinggi, waktu yang tersedia untuk membuka dan menutup kontak semakin singkat. Kontak dapat memantul (bounce), sehingga pemutusan arus menjadi berulang atau tidak seragam.</li>
  <li>Rub block bergesekan dengan nok distributor. Keausannya mengubah celah kontak dan dwell, sehingga waktu pengisian koil maupun saat pemutusan dapat bergeser.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Dwell</em> adalah lama kontak berada pada keadaan tertutup dalam satu siklus pemicu, biasanya dinyatakan sebagai sudut distributor atau sebagai fraksi waktu. <em>Arcing</em> ialah busur listrik pada kontak yang sedang membuka; <em>bounce</em> ialah kontak sesaat membuka-menutup kembali akibat gerak mekanis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk distributor empat langkah yang berputar pada setengah putaran poros engkol, waktu satu putaran distributor ialah <em>t</em><sub>d</sub> = 60/<em>n</em><sub>d</sub>, dengan <em>n</em><sub>d</sub> dalam putaran per menit dan <em>t</em><sub>d</sub> dalam sekon. Waktu kontak tertutup dapat diperkirakan sebagai <em>t</em><sub>dwell</sub> = (<em>θ</em><sub>dwell</sub>/360°)<em>t</em><sub>d</sub>. Pemeriksaan dilakukan dengan mengukur dwell dan celah kontak pada beberapa putaran, lalu memeriksa permukaan kontak dan keausan rub block; penyetelan harus mengikuti spesifikasi pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3.000 rpm poros engkol, distributor berputar sekitar 1.500 rpm sehingga satu putaran distributor berlangsung 0,040 s. Jika dwell 60°, waktu tertutupnya sekitar (60/360) × 0,040 = 0,0067 s atau 6,7 ms. Latihan: hitung waktu tertutup pada 4.000 rpm poros engkol jika dwell distributor 54°.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi pembahasan pada keterbatasan mekanis dan listrik kontak platina; tidak membahas karakteristik bahan bakar, pembentukan campuran, atau analisis kinerja mesin.</p>
  <h4>Keterkaitan</h4><p>Keterbatasan tersebut menjadi alasan penggunaan sensor tanpa kontak mekanis pada Subbab B dan C, sedangkan pengendalian arus koil dibahas pada Subbab D (Bosch, 2022; Heywood, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap dwell dan waktu pengapian sebagai besaran yang sama. Dwell menyatakan interval pengisian koil, sedangkan waktu pengapian menyatakan posisi sudut saat arus primer diputus untuk menghasilkan percikan.</p>
  </details>

  <details>
  <summary><h3>B. Sensor posisi engkol tipe induktif (VR) dan prinsip tegangan bolak-balik sinus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pembangkitan sinyal induktif oleh perubahan fluks magnet ketika gigi pemicu melintasi sensor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan gerak relatif roda pemicu dengan bentuk, amplitudo, dan frekuensi tegangan sensor reluctance variabel (VR).</p>
  <h4>Poin bahasan</h4><ul>
  <li>Sensor VR umumnya terdiri atas magnet permanen, inti feromagnetik, dan kumparan; perubahan reluktansi saat gigi mendekat dan menjauh mengubah fluks yang mengait kumparan.</li>
  <li>Menurut hukum Faraday, laju perubahan fluks menghasilkan tegangan induksi. Dengan geometri roda pemicu yang sesuai, sinyal di sekitar perlintasan gigi tampak menyerupai gelombang bolak-balik sinus.</li>
  <li>Frekuensi pulsa mengikuti jumlah gigi dan kecepatan putar, sedangkan amplitudo dipengaruhi kecepatan perubahan fluks, celah udara, dan konstruksi sensor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>VR</em> (variable reluctance) adalah sensor pasif yang menghasilkan tegangan bolak-balik tanpa catu daya aktif. <em>Φ</em> adalah fluks magnet dalam weber (Wb), <em>N</em> jumlah lilitan, <em>e</em> tegangan induksi dalam volt (V), dan <em>f</em> frekuensi dalam hertz (Hz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan induksi dinyatakan dengan <em>e</em> = −<em>N</em> dΦ/d<em>t</em>. Untuk roda dengan <em>Z</em> gigi yang berputar pada <em>n</em> rpm, frekuensi lintasan gigi adalah <em>f</em> = <em>Z n</em>/60, jika setiap gigi menghasilkan satu siklus utama. Periksa sensor dengan mengamati tegangan AC saat roda diputar, memastikan celah sesuai spesifikasi, dan membandingkan polaritas serta bentuk gelombang dengan dokumentasi sistem; amplitudo rendah pada putaran rendah perlu dipertimbangkan dalam rancangan penerima sinyal.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda pemicu 36 gigi pada 1.200 rpm menghasilkan frekuensi lintasan gigi sebesar 36 × 1.200/60 = 720 Hz. Latihan: tentukan frekuensi untuk roda 24 gigi pada 2.500 rpm; nyatakan hasil dalam hertz.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada prinsip sensor VR dan pengukuran sinyal; pengodean pola roda pemicu serta pemrosesan sinyal oleh ECU tidak diuraikan.</p>
  <h4>Keterkaitan</h4><p>Sinyal VR menyediakan informasi periodik tentang posisi dan kecepatan putar untuk rangkaian pemicu pengapian. Sifat amplitudonya yang bergantung pada kecepatan menjadi pembeda dari sensor aktif Hall (Bosch, 2022; Stone, 2012).</p>
  <h4>Kesalahan umum</h4><p>Menganggap amplitudo VR tetap pada semua putaran. Karena tegangan induksi bergantung pada laju perubahan fluks, amplitudo biasanya menurun ketika roda berputar lebih lambat.</p>
  </details>

  <details>
  <summary><h3>C. Sensor efek Hall dan optik untuk pembangkitan pulsa digital sudutan presisi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan cara sensor Hall dan sensor optik menghasilkan pulsa yang dapat menentukan sudut pemicu secara berulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan prinsip penginderaan Hall dan optik, kebutuhan rangkaian pendukung, serta faktor geometri yang menentukan ketelitian sudut pulsa.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Sensor Hall menghasilkan perubahan keluaran listrik akibat medan magnet pada elemen Hall; rangkaian pengondisi umumnya membentuk keluaran tingkat logika dari perubahan tersebut.</li>
  <li>Sensor optik mendeteksi perubahan cahaya ketika celah atau jendela pada piringan pemicu melintas di antara sumber cahaya dan penerima.</li>
  <li>Ketelitian sudut dipengaruhi jumlah tepi pemicu per putaran, toleransi piringan, celah sensor, keselarasan, dan keterlambatan rangkaian.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Pulsa digital</em> adalah keluaran yang beralih di antara tingkat tegangan rendah dan tinggi. Jika terdapat <em>P</em> tepi pemicu yang digunakan per putaran poros, jarak sudut antartepi ialah Δθ = 360°/<em>P</em>. Efek Hall adalah munculnya tegangan melintang pada bahan berarus ketika bahan tersebut berada dalam medan magnet.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>P</em> tepi pemicu yang berjarak seragam, resolusi geometris nominal adalah Δθ = 360°/<em>P</em>. Pada distributor yang berputar setengah kecepatan poros engkol, sudut poros engkol yang bersesuaian adalah dua kali sudut distributor. Prosedur pemeriksaan: pastikan catu dan sambungan sensor sesuai spesifikasi, putar pemicu, amati peralihan keluaran dengan osiloskop, lalu ukur konsistensi posisi tepi terhadap tanda sudut acuan. Sensor optik juga perlu diperiksa terhadap kotoran atau penghalang pada jalur cahaya.</p>
  <h4>Contoh &amp; latihan</h4><p>Piringan pemicu dengan 24 jendela yang menghasilkan satu tepi acuan per jendela memiliki jarak nominal 15° per putaran piringan. Jika piringan berada pada distributor, jaraknya setara dengan 30° poros engkol. Latihan: tentukan jarak sudut poros engkol untuk 36 tepi pemicu seragam pada distributor.</p>
  <h4>Batas Cakupan</h4><p>Uraian tidak merancang antarmuka ECU atau membahas pemrosesan digital ketukan; fokusnya adalah prinsip sensor dan ketelitian pembangkitan pulsa.</p>
  <h4>Keterkaitan</h4><p>Pulsa digital dari Hall atau sensor optik dapat memicu sakelar daya pada Subbab D. Pemilihan sensor perlu disesuaikan dengan lingkungan, geometri pemicu, dan kebutuhan ketelitian (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan banyaknya jendela dengan banyaknya tepi yang dipakai rangkaian. Resolusi sudut harus dihitung berdasarkan tepi yang benar-benar digunakan sebagai pemicu, bukan sekadar jumlah fitur piringan.</p>
  </details>

  <details>
  <summary><h3>D. Rangkaian sakelar transistor daya (BJT/IGBT) dan pembatasan arus dwell adaptif</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas fungsi transistor daya dalam menyambungkan dan memutus arus primer koil serta alasan pembatasan arus diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana sinyal pemicu mengendalikan transistor daya, bagaimana arus primer membangun medan magnet, dan bagaimana pembatasan arus dapat melindungi koil serta sakelar.</p>
  <h4>Poin bahasan</h4><ul>
  <li>BJT mengendalikan arus kolektor melalui arus basis; IGBT menggunakan gerbang bertegangan untuk mengendalikan arus kolektor-emitor. Keduanya dapat berfungsi sebagai sakelar primer koil dalam rangkaian yang dirancang sesuai tegangan dan arusnya.</li>
  <li>Saat sakelar menghantar, arus primer meningkat dan energi tersimpan pada medan magnet koil. Saat sakelar memutus arus, perubahan medan menghasilkan tegangan tinggi pada sisi sekunder.</li>
  <li>Pembatasan arus membatasi puncak arus primer; pengaturan dwell adaptif menyesuaikan lama pengisian menurut kondisi rangkaian agar arus sasaran tercapai tanpa pengisian berlebihan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>I</em><sub>p</sub> adalah arus primer dalam ampere (A), <em>V</em> tegangan catu dalam volt (V), <em>R</em> resistansi primer dalam ohm (Ω), <em>L</em> induktansi primer dalam henry (H), dan <em>t</em><sub>d</sub> waktu dwell dalam sekon (s). Energi magnetik ideal pada induktor ialah <em>E</em> = ½<em>L I</em><sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model RL dengan tegangan tetap dan kondisi awal arus nol, kenaikan arus ideal dapat diperkirakan dengan <em>I</em>(<em>t</em>) = (<em>V</em>/<em>R</em>)[1 − exp(−<em>tR</em>/<em>L</em>)]. Dalam praktik, tegangan catu, resistansi, induktansi, suhu, dan jatuh tegangan sakelar memengaruhi arus. Prosedur pengujian meliputi verifikasi polaritas dan proteksi rangkaian, pengukuran arus primer dengan alat yang sesuai, pemeriksaan batas arus, serta pengamatan bahwa sakelar memutus pada saat pemicu yang ditetapkan. Nilai komponen dan batas arus harus mengikuti spesifikasi sistem; rangkaian primer menghasilkan tegangan berbahaya saat bekerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi model ideal dengan <em>V</em> = 12 V, <em>R</em> = 3,0 Ω, <em>L</em> = 6,0 mH, dan dwell 3,0 ms, konstanta waktu <em>L/R</em> ialah 2,0 ms dan arus akhir perkiraan ialah 4,0[1 − exp(−1,5)] ≈ 3,1 A. Latihan: dengan parameter yang sama, hitung arus ideal setelah dwell 2,0 ms. Nilai tersebut merupakan hasil model, bukan setelan universal untuk koil nyata.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas desain rangkaian tegangan tinggi secara lengkap, pengendali ECU, ataupun pengolahan sinyal ketukan.</p>
  <h4>Keterkaitan</h4><p>Sakelar menerima pulsa dari sensor pada Subbab B atau C, sedangkan besar arus dan waktu pengisian menentukan energi yang tersedia bagi percikan. Pengendalian harus mempertimbangkan karakteristik koil dan komponen daya (Bosch, 2022; Heywood, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menganggap memperpanjang dwell selalu menambah energi percikan. Setelah arus mencapai batas yang ditentukan, penambahan waktu dapat meningkatkan pemanasan tanpa memberi kenaikan energi yang sebanding.</p>
  </details>

  <details>
  <summary><h3>E. Kurva maju pengapian (spark advance) terhadap putaran mesin dan beban vakum manifold</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan kurva pemajuan pengapian mekanis dan vakum sebagai hubungan sudut pengapian dengan kecepatan putar serta keadaan beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membaca kurva maju pengapian dan menjelaskan fungsi pemaju sentrifugal serta pemaju vakum pada sistem distributor.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Pemaju sentrifugal mengubah sudut pengapian terhadap putaran distributor; bobot dan pegas mengatur bentuk kenaikan dan titik ketika pemajuan mendekati batas mekanis.</li>
  <li>Pemaju vakum merespons tekanan atau vakum manifold melalui diafragma. Pada kondisi beban ringan, vakum manifold umumnya lebih besar daripada pada beban tinggi, sehingga mekanisme dapat menambahkan pemajuan sesuai kalibrasinya.</li>
  <li>Kurva perlu dibaca dengan membedakan derajat distributor dari derajat poros engkol serta mencatat apakah titik ukur menyatakan sudut dasar, tambahan sentrifugal, tambahan vakum, atau jumlahnya.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>θ</em><sub>base</sub> adalah sudut pengapian dasar, <em>θ</em><sub>cent</sub> tambahan pemajuan sentrifugal, dan <em>θ</em><sub>vac</sub> tambahan pemajuan vakum. Dalam sistem distributor konvensional, sudut total pada poros engkol dapat ditulis sebagai <em>θ</em><sub>total</sub> = <em>θ</em><sub>base</sub> + 2<em>θ</em><sub>cent</sub> + 2<em>θ</em><sub>vac</sub>, jika kedua tambahan diukur pada distributor. Hubungan ini berlaku untuk konvensi pengukuran tersebut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kurva sentrifugal dibuat dengan mencatat sudut pemajuan terhadap putaran distributor atau poros engkol sesuai metode uji. Kurva vakum dibuat dengan mencatat tambahan sudut terhadap tekanan vakum yang diterapkan pada diafragma. Untuk memeriksa sistem, tetapkan sudut dasar sesuai prosedur pabrikan, ukur perubahan sudut saat putaran dinaikkan, lalu ukur respons terhadap perubahan vakum secara terpisah. Jangan menjumlahkan kurva sebelum menyamakan satuan sudut dan acuan putarannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sudut dasar 8° sebelum titik mati atas pada poros engkol, tambahan sentrifugal 12° pada poros distributor, dan tambahan vakum 5° pada poros distributor, maka sudut total ialah 8° + 2(12°) + 2(5°) = 42° sebelum titik mati atas pada poros engkol. Latihan: hitung sudut total jika tambahan sentrifugal 9° dan tambahan vakum 4° pada distributor, dengan sudut dasar 10° pada poros engkol.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada kurva distributor mekanis dan vakum; tidak membahas strategi pemetaan ECU, sensor ketukan, atau optimasi termokimia pembakaran.</p>
  <h4>Keterkaitan</h4><p>Kurva ini menentukan saat sakelar memutus arus primer relatif terhadap posisi poros engkol. Prinsip pengukuran dan terminologi pengapian perlu konsisten dengan prosedur serta standar pengujian yang dirujuk (Heywood, 2018; Stone, 2012; SAE J548/J549, 2017).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka derajat distributor seolah-olah langsung merupakan derajat poros engkol. Pada distributor yang berputar setengah kecepatan poros engkol, tambahan sudut distributor harus dikalikan dua untuk menyatakan tambahan sudut poros engkol.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Arsitektur Distributorless Ignition System (DIS) dan Coil-on-Plug (COP)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas jalur energi tegangan tinggi dari koil ke busi serta perbedaan arsitektur DIS dan COP. Uraian dibatasi pada perangkat keras, sinkronisasi penyalaan, dan pemeriksaan dasar, bukan strategi kendali ECU atau analisis pembakaran mendalam.</p>

  <details>
  <summary><h3>A. Eliminasi rotor dan tutup distributor untuk menekan rugi loncatan udara sekunder</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri bagaimana DIS menghubungkan koil ke busi tanpa kontak rotor yang menyalurkan tegangan melalui celah udara.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan penghilangan rotor dan tutup distributor, serta pengaruhnya terhadap kebutuhan tegangan dan keandalan jalur sekunder.</p>
  <h4>Poin bahasan</h4><ul><li>Distributor konvensional mengalihkan tegangan tinggi melalui celah antara rotor dan terminal tutup; celah tersebut menambah kebutuhan tegangan untuk loncatan sekunder.</li><li>Pada DIS, koil atau pasangan koil terhubung ke busi melalui kabel tegangan tinggi, sehingga rotor dan tutup distributor tidak diperlukan.</li><li>Penghilangan komponen bergerak mengurangi keausan kontak dan risiko retak atau kebocoran pada tutup, tetapi kabel, terminal, dan isolator tetap dapat mengalami kebocoran atau tembus listrik (Heywood, 2018; Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>DIS (Distributorless Ignition System) adalah sistem pengapian tanpa distributor mekanis. Tegangan tembus, <em>V</em><sub>b</sub>, ialah tegangan minimum yang diperlukan agar celah isolasi atau celah busi mengalami peluahan listrik pada kondisi tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan konseptual, bandingkan kebutuhan tegangan total sebelum dan sesudah distributor dihilangkan: <em>V</em><sub>total</sub> ≈ <em>V</em><sub>busi</sub> + <em>V</em><sub>celah sekunder</sub> + rugi jalur. Ini pendekatan kualitatif, bukan model perancangan tegangan tembus. Periksa kondisi kabel, terminal, tutup konektor, dan jejak karbon; jangan mengukur keluaran tegangan tinggi dengan alat yang tidak memiliki rating sesuai.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan kebutuhan tegangan celah busi 12 kV dan celah sekunder distributor menambah kebutuhan 2 kV. Pendekatan penjumlahan sederhana memberi 14 kV sebelum memperhitungkan rugi lain. Latihan: jika suatu rancangan menghilangkan celah sekunder 1,5 kV, hitung pengurangan kebutuhan tegangan menurut pendekatan tersebut dan jelaskan mengapa hasil aktual bergantung pada kondisi operasi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pemetaan sudut pengapian, rangkaian penguat ECU, atau perhitungan medan listrik rinci.</p>
  <h4>Keterkaitan</h4><p>Penghilangan distributor menjadi dasar pembahasan pasangan koil DIS pada subbab B dan koil individual COP pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bahwa tanpa distributor tidak ada rugi tegangan tinggi; kabel, konektor, isolasi, dan busi tetap menimbulkan rugi serta dapat mengalami kebocoran.</p>
  </details>

  <details>
  <summary><h3>B. Prinsip wasted-spark pada pasangan silinder sefase dan implikasi polaritas elektroda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan pasangan silinder yang menerima percikan bersamaan dan konsekuensi polaritas berbeda pada kedua busi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerangkan prinsip wasted-spark, hubungan pasangan silinder, dan dampak arah arus pada elektroda busi.</p>
  <h4>Poin bahasan</h4><ul><li>Satu koil dapat mengalirkan arus sekunder melalui dua busi yang tersusun dalam satu rangkaian; keduanya memercik pada saat bersamaan.</li><li>Pada mesin empat langkah dengan pasangan piston yang bergerak bersama, satu busi memercik menjelang akhir kompresi, sedangkan busi pasangannya memercik pada langkah buang; percikan kedua disebut percikan terbuang.</li><li>Susunan sekunder seri dapat membuat polaritas pada satu busi berlawanan dengan busi pasangannya. Arah pelepasan elektron memengaruhi tegangan penyalaan dan pola keausan elektroda (Heywood, 2018; Pulkrabek, 2014; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Wasted-spark</em> adalah arsitektur pengapian yang menghasilkan dua percikan serentak untuk pasangan silinder, walaupun hanya satu percikan berada pada akhir langkah kompresi. Polaritas busi dinyatakan sebagai polaritas elektroda pusat terhadap elektroda massa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk mesin empat langkah, satu siklus kerja memerlukan 720° putaran poros engkol. Pasangan silinder ditentukan dari gerak piston dan urutan penyalaan, bukan hanya dari nomor silinder berurutan. Prosedur identifikasi: cocokkan diagram kabel koil dengan pasangan silinder, tetapkan langkah masing-masing piston pada saat pemicuan, lalu catat polaritas tiap keluaran sesuai diagram pabrikan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin empat silinder dengan pasangan 1–4 dan 2–3, saat silinder 1 berada menjelang akhir kompresi, silinder 4 dapat berada menjelang akhir langkah buang; keduanya menerima percikan dari koil pasangan. Latihan: untuk pasangan tersebut, gambarkan urutan langkah silinder 1 dan 4 dalam rentang 720° poros engkol dan tandai percikan yang membakar campuran.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan celah busi atau strategi pengaturan waktu tertentu; nilai tersebut mengikuti spesifikasi mesin.</p>
  <h4>Keterkaitan</h4><p>Prinsip ini menjadi pembanding bagi COP, yang umumnya menyediakan satu koil untuk setiap busi dan tidak memerlukan pasangan percikan terbuang.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kedua percikan pada pasangan wasted-spark menghasilkan kerja pembakaran yang sama, atau mengabaikan bahwa polaritas kedua busi dapat berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Konstruksi koil individual Coil-on-Plug (COP) dan integrasi igniter internal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan bagian utama COP dan peran igniter yang dapat ditempatkan di dalam atau di luar koil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jalur energi dan komponen COP serta membedakan koil dengan igniter internal dari koil yang dikendalikan modul eksternal.</p>
  <h4>Poin bahasan</h4><ul><li>COP menempatkan koil di atas atau dekat busi, dengan sambungan tegangan tinggi yang pendek dan biasanya tanpa kabel busi panjang.</li><li>Koil terdiri atas lilitan primer, lilitan sekunder, inti magnetik, bahan isolasi, konektor, dan boot yang menghubungkan keluaran koil ke terminal busi.</li><li>Igniter mengendalikan arus primer melalui sakelar semikonduktor; integrasi internal mengurangi sambungan eksternal, tetapi tidak menghapus kebutuhan pengendalian arus dan pembuangan panas (Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Igniter adalah rangkaian sakelar daya yang menghubungkan dan memutus arus primer koil. Arus primer ditulis <em>I</em><sub>p</sub>, induktansi primer <em>L</em><sub>p</sub>, dan energi magnetik tersimpan secara pendekatan sebagai <em>E</em> = ½ <em>L</em><sub>p</sub><em>I</em><sub>p</sub><sup>2</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hubungan energi tersebut untuk memperkirakan energi tersimpan saat arus primer mencapai nilai tertentu; energi yang benar-benar sampai ke celah busi lebih kecil karena rugi dan keterbatasan kopling. Prosedur pemeriksaan: identifikasi pin daya, massa, kendali, dan umpan balik menurut diagram pabrikan; periksa konektor dan kondisi koil; hindari menyalakan koil tanpa beban kecuali prosedur servis mengizinkannya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada koil COP dengan <em>L</em><sub>p</sub> = 4,2 mH dan <em>I</em><sub>p</sub> = 7,0 A, energi magnetik tersimpan ideal adalah ½ × 0,0042 H × (7,0 A)<sup>2</sup> = 0,1029 J (102,9 mJ); dengan efisiensi transfer 40% diperoleh sekitar 41,2 mJ di celah busi. Latihan: hitung energi ideal untuk induktansi yang sama bila arus dibatasi menjadi 6,0 A dan bandingkan selisih persentasenya.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas desain rangkaian semikonduktor, algoritme dwell ECU, atau kalibrasi waktu penyalaan.</p>
  <h4>Keterkaitan</h4><p>Arsitektur COP menentukan kondisi termal dan isolasi yang dibahas pada subbab D, sedangkan profil arus primer menjadi masukan pemeriksaan pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap COP memiliki igniter internal; sebagian rancangan memakai igniter atau modul penggerak terpisah.</p>
  </details>

  <details>
  <summary><h3>D. Analisis rugi dielektrik boot busi serta isolasi tegangan tinggi pada lingkungan panas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas boot sebagai isolator tegangan tinggi yang bekerja dekat permukaan panas dan berpotensi mengalami kebocoran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan sumber degradasi isolasi boot dan cara pemeriksaan dasar tanpa menganggap satu nilai rugi berlaku untuk semua material.</p>
  <h4>Poin bahasan</h4><ul><li>Boot menjaga jarak isolasi antara terminal koil dan bagian logam di sekitar sumur busi serta membantu mencegah loncatan tegangan di luar celah busi.</li><li>Panas, kontaminasi minyak atau air, penuaan material, kerusakan permukaan, dan pemasangan yang tidak tepat dapat meningkatkan kebocoran atau memicu jejak karbon.</li><li>Rugi dielektrik bergantung pada material, frekuensi, suhu, geometri, dan tegangan; pemeriksaan visual saja tidak mengukur seluruh sifat isolasi (Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi dielektrik adalah energi yang terdisipasi di dalam bahan isolasi saat medan listrik berubah. Sudut rugi dinyatakan dengan tan δ; besarnya tidak dapat ditetapkan tanpa data material dan kondisi uji yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan sinusoidal pada bahan dielektrik, daya rugi dapat ditulis <em>P</em><sub>d</sub> = 2π<em>fC V</em><sub>rms</sub><sup>2</sup> tan δ, dengan <em>f</em> frekuensi, <em>C</em> kapasitansi, dan <em>V</em><sub>rms</sub> tegangan efektif. Bentuk ini bukan model lengkap pulsa pengapian. Periksa boot terhadap retak, kekerasan, minyak, kelembapan, dan jejak karbon; ganti komponen yang rusak sesuai petunjuk servis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk contoh matematis, jika <em>f</em> = 1,0 kHz, <em>C</em> = 10 pF, <em>V</em><sub>rms</sub> = 1,0 kV, dan tan δ = 0,01, persamaan sinusoidal memberi <em>P</em><sub>d</sub> ≈ 0,63 mW. Nilai ini hanya ilustrasi, bukan spesifikasi boot otomotif. Latihan: hitung perubahan daya rugi bila tegangan efektif naik menjadi 1,5 kV sementara parameter lain tetap.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan batas suhu universal atau prosedur uji tegangan tinggi yang dapat diterapkan pada semua jenis koil dan boot.</p>
  <h4>Keterkaitan</h4><p>Kegagalan isolasi dapat menyerupai kegagalan koil atau busi dan perlu dipertimbangkan saat menilai misfire pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap boot yang tampak utuh pasti bebas kebocoran, atau menyamakan rugi dielektrik bahan dengan seluruh rugi pada sistem tegangan tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Sinkronisasi urutan penyalaan (firing order) berbasis sensor poros engkol dan noken as</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi sinyal poros engkol dan noken as untuk menentukan posisi serta fase siklus mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana informasi posisi dan fase digunakan untuk menempatkan pemicuan koil sesuai urutan penyalaan mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Sensor poros engkol menyediakan informasi posisi sudut dan kecepatan putar melalui pola target, termasuk pola gigi yang hilang pada rancangan tertentu.</li><li>Sensor noken as membantu membedakan fase siklus yang berulang setiap 720° poros engkol pada mesin empat langkah.</li><li>Urutan penyalaan ditetapkan oleh rancangan mesin; pencocokan sinyal sensor, silinder, dan keluaran koil harus mengikuti diagram serta prosedur pabrikan (Heywood, 2018; Pulkrabek, 2014; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Firing order</em> adalah urutan silinder yang menerima penyalaan. Sudut poros engkol ditulis θ dalam derajat, dan kecepatan putar ditulis <em>N</em> dalam putaran per menit (rpm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Waktu untuk satu putaran poros engkol adalah <em>t</em> = 60/<em>N</em> sekon. Selang waktu untuk perubahan sudut Δθ ialah Δ<em>t</em> = (Δθ/360°)(60/<em>N</em>). Prosedur konseptual: tentukan acuan posisi poros engkol, identifikasi fase dengan sinyal noken as, lalu cocokkan setiap kejadian pemicuan dengan firing order yang ditetapkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 3.000 rpm, satu putaran memerlukan 60/3.000 = 0,020 s atau 20 ms. Interval sudut 180° setara dengan 10 ms pada kecepatan konstan tersebut. Latihan: hitung waktu untuk 90° pada 2.400 rpm dan jelaskan mengapa perubahan kecepatan dapat mengubah interval waktu antar-kejadian.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merinci dekode sinyal sensor, penanganan gangguan listrik, atau strategi kendali sudut pengapian ECU.</p>
  <h4>Keterkaitan</h4><p>Sinkronisasi yang tepat menentukan kapan koil menerima perintah pengisian dan pemutusan arus, sehingga berkaitan langsung dengan profil arus primer pada subbab F.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sensor poros engkol saja selalu dapat membedakan fase kompresi dan buang pada setiap arsitektur mesin.</p>
  </details>

  <details>
  <summary><h3>F. Batas keandalan termal dan diagnostik misfire dasar melalui profil arus primer</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan pemanasan koil dan igniter dengan pengamatan arus primer sebagai petunjuk diagnostik awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan faktor pembatas keandalan termal dan cara menggunakan bentuk arus primer untuk mengarahkan pemeriksaan misfire secara dasar.</p>
  <h4>Poin bahasan</h4><ul><li>Panas pada koil dan igniter berasal dari rugi listrik, siklus kerja, suhu ruang mesin, dan kemampuan pelepasan panas; batas operasi harus merujuk spesifikasi komponen.</li><li>Profil arus primer dapat menunjukkan pengisian koil, pembatasan arus, atau pemutusan, tetapi tidak membuktikan sendiri bahwa percikan terjadi dengan benar di dalam silinder.</li><li>Misfire dapat melibatkan koil, busi, jalur isolasi, sambungan, bahan bakar, atau kondisi mekanis; bandingkan silinder dan lakukan pemeriksaan lanjutan dengan prosedur servis (Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>I</em><sub>p</sub> adalah arus primer koil. Waktu pengisian atau <em>dwell</em> adalah lama sakelar primer menghantarkan arus sebelum pemutusan. Misfire ialah kegagalan pembakaran yang terdeteksi atau diduga pada satu atau lebih siklus; gejala arus primer saja bukan konfirmasi pembakaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada pendekatan rangkaian induktif sederhana, laju perubahan arus selama pengisian dapat dinyatakan d<em>I</em>/d<em>t</em> ≈ <em>V</em>/<em>L</em>, sebelum memperhitungkan resistansi, perubahan induktansi, dan kendali pembatas arus. Prosedur dasar: gunakan alat ukur dan titik uji yang disetujui pabrikan; rekam profil pada kondisi operasi yang sama; bandingkan waktu naik, arus puncak, dan pemutusan antarsilinder; lalu periksa suplai, massa, konektor, koil, dan busi. Jangan menghubungkan osiloskop biasa langsung ke keluaran tegangan tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pendekatan memberi <em>V</em> = 12 V dan <em>L</em> = 3,0 mH, laju awal ideal ialah 12/0,0030 = 4.000 A/s, atau 4,0 A/ms. Latihan: perkirakan waktu ideal untuk kenaikan arus 5,0 A pada laju tersebut, lalu sebutkan dua alasan mengapa waktu nyata dapat berbeda.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan ambang arus, temperatur maksimum, atau keputusan penggantian komponen yang berlaku untuk semua kendaraan; gunakan spesifikasi pabrikan.</p>
  <h4>Keterkaitan</h4><p>Diagnosis arus primer mengandalkan pemahaman konstruksi COP pada subbab C, kondisi isolasi pada subbab D, dan sinkronisasi pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan koil sehat hanya karena arus primer terlihat normal, atau menyatakan misfire pasti berasal dari koil tanpa memeriksa busi, isolasi, konektor, dan faktor lain.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Fisika Busi: Elektroda, Celah, Insulator, dan Rentang Panas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas struktur busi dan proses fisik yang menentukan tegangan tembus, perpindahan kalor, serta ketahanan elektroda. Pembahasan dibatasi pada komponen busi dan kriteria pemeriksaan atau pemilihannya, bukan pengendalian pengapian, karakteristik bahan bakar, maupun kinerja mesin secara keseluruhan.</p>

  <details>
  <summary><h3>A. Anatomi busi: terminal, insulator alumina, resistor peredam EMI, ulir, dan elektroda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan fungsi komponen busi dan hubungan mekanis serta elektris antarkomponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi komponen utama busi, menjelaskan fungsi masing-masing, dan menelusuri jalur tegangan serta jalur pelepasan kalor di dalam rakitan busi (Bosch, 2022; Heywood, 2018).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Terminal menerima sambungan dari sistem pengapian; konduktor internal meneruskan tegangan tinggi menuju elektroda tengah.</li>
    <li>Insulator berbahan keramik alumina memisahkan konduktor dari cangkang logam, menahan tegangan, dan menyediakan lintasan perpindahan kalor dari ujung pembakaran ke badan busi.</li>
    <li>Resistor internal membatasi arus transien dan membantu meredam gangguan elektromagnetik (EMI); cangkang logam, gasket atau dudukan tirus, ulir, serta elektroda membentuk bagian mekanis dan jalur listrik balik.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Terminal</em> adalah titik sambungan listrik di bagian atas busi; <em>insulator</em> adalah isolator keramik; <em>resistor</em> adalah komponen resistif di dalam rangkaian busi; dan <em>celah elektroda</em>, <em>g</em>, adalah jarak antara elektroda tengah dan elektroda massa. Cangkang dan ulir membantu membuat hubungan listrik dengan kepala silinder, sementara permukaan duduk busi membantu penyekatan dan penghantaran kalor. Bentuk terminal, ulir, dan dudukan harus sesuai dengan spesifikasi mesin (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pemeriksaan komponen, cocokkan tipe busi dan geometri ulir dengan spesifikasi yang ditetapkan; periksa insulator dari retak atau kerusakan, terminal dan cangkang dari korosi, serta elektroda dari keausan atau endapan. Ukur celah dengan alat ukur yang sesuai dan ikuti petunjuk pabrikan busi untuk penyetelan. Jangan menyimpulkan mutu insulator hanya dari penampilan luarnya: kerusakan dapat mengganggu isolasi dan menyebabkan lintasan listrik yang tidak dikehendaki (Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika celah terukur 0,80 mm, konversinya adalah 8,0 × 10<sup>−4</sup> m. Latihan: pada gambar penampang busi, tandai terminal, resistor, insulator, cangkang berulir, elektroda tengah, dan elektroda massa; jelaskan jalur arus saat percikan terjadi serta jalur kalor dari ujung pembakaran menuju kepala silinder.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rancangan koil, strategi pemetaan pengapian, atau diagnosis gangguan elektronik kendaraan; pembahasan dibatasi pada struktur busi dan fungsi komponennya (Heywood, 2018; Bosch, 2022).</p>
  <h4>Keterkaitan</h4><p>Struktur elektroda dan celah menjadi dasar pembahasan tegangan tembus pada subbab B, sedangkan insulator dan cangkang membentuk lintasan perpindahan kalor yang dibahas pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap insulator hanya berfungsi sebagai pemisah listrik, menyamakan fungsi resistor dengan pengatur celah, atau menganggap semua bentuk ulir dan dudukan dapat saling dipertukarkan adalah kekeliruan.</p>
  </details>

  <details>
  <summary><h3>B. Hukum Paschen untuk tegangan tembus celah elektroda pada fungsi tekanan dan jarak</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan kecenderungan tegangan tembus gas terhadap hasil kali tekanan dan jarak pada celah elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna Hukum Paschen dan menggunakan bentuk idealnya untuk memahami mengapa perubahan tekanan atau celah dapat mengubah tegangan yang diperlukan untuk memulai tembus listrik (Stone, 2012; Turns &amp; Haworth, 2021).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pada pendekatan Paschen, tegangan tembus gas bergantung pada hasil kali tekanan gas, <em>p</em>, dan jarak celah, <em>d</em>, untuk jenis gas dan kondisi tertentu.</li>
    <li>Kurva Paschen mempunyai minimum; karena itu, hubungan tegangan tembus dengan tekanan atau jarak tidak tepat digambarkan sebagai hubungan linear tunggal.</li>
    <li>Di dalam silinder, komposisi gas, temperatur, medan listrik yang tidak seragam di sekitar elektroda, dan keadaan permukaan membatasi penerapan langsung model gas ideal sederhana.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>V</em><sub>b</sub> adalah tegangan tembus dalam volt (V), <em>p</em> tekanan gas dalam pascal (Pa), dan <em>d</em> jarak celah dalam meter (m). Untuk gas tertentu, bentuk Paschen yang lazim ditulis ialah <em>V</em><sub>b</sub> = <em>Bpd</em> / [ln(<em>Apd</em>) − ln{ln(1 + 1/γ<sub>se</sub>)}], dengan <em>A</em> dan <em>B</em> parameter gas serta γ<sub>se</sub> koefisien emisi elektron sekunder pada permukaan. Nilai parameter bergantung pada gas dan kondisi, sehingga persamaan ini bukan rumus universal untuk menentukan tegangan busi mesin (Turns &amp; Haworth, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menerapkan model, nyatakan tekanan dan jarak dalam satuan yang konsisten, tentukan parameter yang sesuai dengan gas dan kondisi yang dimodelkan, hitung <em>pd</em>, lalu evaluasi persamaan atau kurva Paschen. Dalam silinder, gunakan hasil tersebut sebagai kerangka kualitatif; tegangan yang benar-benar diperlukan juga dipengaruhi oleh kondisi campuran, tekanan dan temperatur saat percikan, geometri elektroda, serta keadaan permukaannya. Jangan menyamakan tegangan tembus dengan energi percikan: tegangan menyatakan beda potensial, sedangkan energi dinyatakan dalam joule (J) (Heywood, 2018; Stone, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan sesaat yang dianalisis adalah 1,0 × 10<sup>6</sup> Pa dan celah 0,70 mm = 7,0 × 10<sup>−4</sup> m, hasil kali <em>pd</em> adalah 700 Pa·m. Angka ini hanya menunjukkan parameter masukan model, bukan nilai tegangan tembus tanpa parameter gas yang sesuai. Latihan: hitung <em>pd</em> untuk tekanan 8,0 × 10<sup>5</sup> Pa dan celah 0,80 mm, lalu jelaskan mengapa hasil <em>pd</em> saja belum cukup untuk menentukan tegangan tembus busi.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak menghitung medan listrik transien secara numerik atau memodelkan komposisi gas pembakaran; Hukum Paschen digunakan sebagai penjelasan fisika dasar dengan batas penerapan yang dinyatakan secara eksplisit (Stone, 2012; Turns &amp; Haworth, 2021).</p>
  <h4>Keterkaitan</h4><p>Hasil pembahasan ini menjelaskan mengapa celah elektroda yang dibahas pada subbab E berhubungan dengan tuntutan tegangan sistem pengapian, tanpa masuk ke strategi kendali pengapian.</p>
  <h4>Kesalahan umum</h4><p>Menganggap tegangan tembus selalu naik secara linear terhadap tekanan, menerapkan parameter satu jenis gas pada campuran gas lain tanpa dasar, atau memakai persamaan Paschen untuk mengklaim tegangan busi mesin secara tepat merupakan kesalahan.</p>
  </details>

  <details>
  <summary><h3>C. Konsep rentang panas (heat range) busi dan lintasan perpindahan kalor ke kepala silinder</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan kemampuan busi membuang kalor dari temperatur pengoperasian mesin dan menelusuri lintasan kalor menuju kepala silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan rentang panas sebagai karakteristik perpindahan kalor busi dan mengidentifikasi jalur utama kalor dari ujung insulator serta elektroda menuju kepala silinder (Heywood, 2018; Bosch, 2022).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Busi dengan karakteristik lebih dingin menghantarkan kalor dari ujung pembakaran ke cangkang dan kepala silinder lebih cepat daripada busi dengan karakteristik lebih panas dalam keluarga rancangan yang sama.</li>
    <li>Lintasan kalor meliputi ujung insulator dan elektroda, bagian insulator di dalam busi, cangkang logam, bidang duduk atau gasket, lalu kepala silinder.</li>
    <li>Rentang panas bukan ukuran energi percikan dan tidak dapat dibandingkan lintas merek hanya dengan melihat angka kode tanpa tabel kesetaraan pabrikan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Rentang panas</em> adalah klasifikasi kemampuan rancangan busi mengalirkan kalor dari ujung pembakaran ke kepala silinder. Secara konseptual, laju kalor dapat ditulis sebagai laju energi, <em>Q̇</em>, dalam watt (W); untuk pendekatan konduksi satu dimensi, <em>Q̇</em> ≈ <em>kA</em>Δ<em>T</em>/<em>L</em>, dengan <em>k</em> konduktivitas termal dalam W·m<sup>−1</sup>·K<sup>−1</sup>, <em>A</em> luas lintasan dalam m<sup>2</sup>, Δ<em>T</em> beda temperatur dalam K, dan <em>L</em> panjang lintasan dalam m. Persamaan ini menyederhanakan geometri busi yang sebenarnya (Heywood, 2018; Bosch, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memilih rentang panas, gunakan spesifikasi mesin dan katalog pabrikan busi, bukan asumsi bahwa satu angka kode berlaku sama untuk semua merek. Periksa juga kesesuaian ulir, panjang jangkauan, jenis dudukan, dan kondisi kerja yang ditetapkan. Saat menilai perpindahan kalor, telusuri sambungan termal dari ujung busi sampai kepala silinder; pemasangan yang tidak sesuai dapat mengubah kontak termal maupun penyekatan (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi model konduksi, ambil <em>k</em> = 20 W·m<sup>−1</sup>·K<sup>−1</sup>, <em>A</em> = 1,0 × 10<sup>−5</sup> m<sup>2</sup>, Δ<em>T</em> = 100 K, dan <em>L</em> = 2,0 × 10<sup>−2</sup> m. Pendekatan memberi <em>Q̇</em> ≈ 1,0 W; nilai ini contoh hitungan ideal, bukan data spesifikasi busi. Latihan: dengan nilai <em>k</em>, <em>A</em>, dan <em>L</em> yang sama, hitung perubahan <em>Q̇</em> jika Δ<em>T</em> menjadi 150 K, lalu sebutkan satu alasan hasil nyata dapat berbeda.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan temperatur operasi tunggal untuk semua busi atau mesin dan tidak membahas pembentukan endapan secara kimiawi; fokusnya adalah konsep rentang panas dan lintasan perpindahan kalor (Heywood, 2018; Bosch, 2022).</p>
  <h4>Keterkaitan</h4><p>Kondisi ujung busi yang diamati pada subbab E perlu ditafsirkan dengan mempertimbangkan rentang panas yang ditentukan pabrikan dan cara busi membuang kalor.</p>
  <h4>Kesalahan umum</h4><p>Menyebut busi “panas” berarti busi menghasilkan percikan lebih panas, menganggap kode rentang panas seragam antarprodusen, atau mengabaikan kecocokan dudukan dan pemasangan adalah kesalahan.</p>
  </details>

  <details>
  <summary><h3>D. Material elektroda (nikel, platinum, iridium) terhadap erosi percikan dan energi tembus</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan kecenderungan material elektroda terhadap keausan dan menjelaskan bahwa material tidak menentukan energi percikan secara mandiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan material dan geometri elektroda dengan ketahanan erosi serta kebutuhan tegangan tembus, tanpa menganggap nama material sebagai jaminan nilai kinerja tertentu (Bosch, 2022; Heywood, 2018).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Elektroda berbahan nikel lazim digunakan pada rancangan konvensional; elektroda platinum atau iridium dapat dibuat dengan ujung yang lebih kecil pada rancangan tertentu, tetapi susunan aktual bergantung pada konstruksi busi.</li>
    <li>Ketahanan terhadap erosi dipengaruhi material, temperatur, arus dan durasi pelepasan, geometri, serta kondisi operasi; keausan yang mengubah bentuk atau memperbesar celah dapat memengaruhi tegangan tembus.</li>
    <li>Energi percikan ditentukan oleh energi yang disalurkan rangkaian pengapian dan kondisi pelepasan, bukan oleh material elektroda saja; material dan bentuk elektroda memengaruhi kondisi lokal medan dan ketahanan permukaan.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Erosi percikan</em> adalah perubahan atau hilangnya material pada permukaan elektroda akibat pelepasan listrik dan paparan termal. Energi dinyatakan dalam joule (J), tegangan dalam volt (V), arus dalam ampere (A), dan waktu dalam sekon (s). Energi listrik selama suatu kejadian dapat ditulis <em>E</em> = ∫<em>V</em>(<em>t</em>)<em>I</em>(<em>t</em>) d<em>t</em>; persamaan ini menunjukkan bahwa energi memerlukan informasi tegangan dan arus terhadap waktu, bukan identitas material semata.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan busi berdasarkan spesifikasi aplikasi, dimensi elektroda, celah yang ditetapkan, dan data pabrikan. Untuk pemeriksaan berkala, catat celah dan bentuk elektroda; perubahan celah atau tepi yang membulat dapat menjadi petunjuk keausan, tetapi keputusan penggantian harus mengikuti kriteria pabrikan. Jangan mengasumsikan elektroda lebih mulia selalu menurunkan tegangan tembus dalam semua keadaan: geometri, tekanan, komposisi gas, dan kondisi permukaan turut berpengaruh (Bosch, 2022; Stone, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pengukuran celah sebuah busi berubah dari 0,70 mm menjadi 0,90 mm, pertambahannya 0,20 mm = 2,0 × 10<sup>−4</sup> m. Angka tersebut menunjukkan perubahan geometri, bukan besarnya kenaikan tegangan tembus. Latihan: buat tabel perbandingan busi berujung nikel, platinum, dan iridium berdasarkan material ujung, rancangan elektroda yang tertera pada spesifikasi, dan batas klaim yang dapat dibuat tanpa data uji.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyajikan angka umur pakai universal atau peringkat material yang berlaku bagi semua rancangan; karakteristik spesifik harus merujuk pada data dan aplikasi busi yang bersangkutan (Bosch, 2022).</p>
  <h4>Keterkaitan</h4><p>Perubahan geometri akibat erosi dapat mengubah celah, sehingga pemeriksaan material dan elektroda berkaitan langsung dengan pemilihan celah pada subbab E dan konsep tegangan tembus pada subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ketahanan erosi dengan energi percikan, menyimpulkan bahwa material tertentu selalu membutuhkan tegangan lebih rendah, atau membandingkan umur pakai tanpa kondisi dan prosedur uji yang setara adalah kesalahan.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria pemilihan celah busi, torsi pemasangan, dan pembacaan kondisi ujung pembakaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan pemeriksaan celah, pemasangan sesuai spesifikasi, dan pengamatan visual ujung busi dengan batas interpretasi yang jelas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan urutan pemeriksaan dan pemasangan busi yang merujuk pada spesifikasi mesin serta membedakan pengamatan visual dari diagnosis yang memerlukan bukti tambahan (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Poin bahasan</h4><ul>
    <li>Pilih celah berdasarkan spesifikasi mesin dan tipe busi; celah yang lebih besar umumnya menambah tuntutan tegangan tembus, tetapi nilai yang tepat tidak dapat ditentukan dari satu aturan umum.</li>
    <li>Gunakan torsi pemasangan yang ditetapkan untuk tipe ulir, dudukan, kondisi permukaan, dan petunjuk pabrikan; jangan mengganti nilai torsi spesifik dengan perkiraan universal.</li>
    <li>Warna dan endapan pada ujung busi merupakan petunjuk yang harus dinilai bersama riwayat operasi, jenis busi, dan kondisi mesin; pengamatan saja tidak selalu mengidentifikasi satu penyebab tunggal.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>g</em> adalah celah elektroda, dinyatakan dalam milimeter (mm); <em>T</em> adalah torsi pemasangan, dinyatakan dalam newton meter (N·m). <em>Ujung pembakaran</em> mencakup bagian insulator dan elektroda yang terpapar di ruang bakar. Torsi yang sesuai membantu menghasilkan pemasangan mekanis dan kontak termal yang dirancang, tetapi nilainya bergantung pada spesifikasi komponen dan prosedur pemasangan (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur: pastikan tipe busi, jangkauan ulir, dan dudukannya sesuai; periksa kondisi ulir kepala silinder; ukur celah dengan alat ukur yang tepat; setel hanya jika konstruksi elektroda mengizinkan dan ikuti petunjuk pabrikan; pasang busi pada kondisi ulir dan permukaan yang ditentukan; lalu kencangkan dengan kunci torsi sesuai nilai pabrikan. Jangan mengoleskan pelumas pada ulir kecuali diperintahkan, karena kondisi ulir memengaruhi hubungan antara torsi dan gaya jepit. Setelah dilepas, catat kondisi ujung busi dan bandingkan dengan panduan pabrikan; jangan membuat diagnosis tunggal dari warna saja (Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalnya spesifikasi suatu aplikasi menetapkan celah 0,80 mm dan torsi 20 N·m; gunakan kedua nilai itu hanya untuk aplikasi yang memang memiliki spesifikasi tersebut. Celah 0,80 mm setara dengan 8,0 × 10<sup>−4</sup> m. Latihan: sebuah busi terukur memiliki celah 1,00 mm, sedangkan spesifikasi aplikasi menetapkan 0,80 mm. Hitung selisih celah dalam mm dan m, lalu susun langkah pemeriksaan sebelum busi dipasang kembali; jangan mengusulkan torsi tanpa data pabrikan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan tabel torsi atau celah universal dan tidak menetapkan diagnosis kerusakan mesin hanya dari rupa busi. Nilai kerja harus diambil dari spesifikasi aplikasi dan petunjuk produsen yang relevan (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Keterkaitan</h4><p>Pemilihan celah menerapkan konsep tegangan tembus pada subbab B; torsi dan dudukan memengaruhi kontak mekanis serta jalur kalor yang dijelaskan pada subbab C, sedangkan kondisi elektroda berkaitan dengan erosi pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu nilai celah atau torsi untuk semua mesin, menyetel elektroda halus dengan cara yang dapat merusaknya, menganggap torsi lebih besar selalu memperbaiki kontak, dan mendiagnosis penyebab tunggal berdasarkan warna ujung busi merupakan kesalahan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Pembentukan Pelepasan Bunga Api dan Inisiasi Inti Nyala (Flame Kernel)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas perubahan energi listrik pada celah busi menjadi pelepasan bunga api, lalu menjadi inti nyala yang mampu bertahan dan tumbuh. Uraian dibatasi pada proses lokal di sekitar elektroda dan hubungannya dengan keberhasilan penyalaan, bukan pemodelan siklus mesin atau pengendalian ECU.</p>

  <details>
  <summary><h3>A. Tiga fase pelepasan bunga api: breakdown, arc, dan glow discharge serta efisiensi transfer kalor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelusuri urutan breakdown, arc, dan glow discharge serta menjelaskan bahwa hanya sebagian energi listrik yang memanaskan campuran secara efektif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan fisik pelepasan pada celah busi dan membedakan energi listrik yang terukur dari energi yang benar-benar berkontribusi pada pemanasan gas serta pembentukan inti nyala.</p>
  <h4>Poin bahasan</h4><ul><li><strong>Breakdown:</strong> medan listrik yang cukup tinggi mengionisasi gas di celah, membentuk jalur konduktif dan memicu lonjakan arus serta penurunan tegangan celah.</li><li><strong>Arc dan glow discharge:</strong> setelah breakdown, pelepasan dapat berkembang menjadi fase arc berarus lebih besar dan kemudian fase glow berarus lebih kecil; bentuk serta durasinya bergantung pada rangkaian pengapian, celah, tekanan, dan keadaan gas.</li><li><strong>Transfer energi:</strong> energi listrik terbagi antara gas, elektroda, radiasi, dan rugi rangkaian; karena itu energi yang masuk ke campuran tidak sama dengan energi yang tersimpan sebagai panas berguna di inti nyala (Heywood, 2018; Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>V(t)</em> adalah tegangan celah dalam volt (V), <em>I(t)</em> arus dalam ampere (A), dan <em>E<sub>elektrik</sub></em> energi listrik selama pelepasan dalam joule (J). Efisiensi transfer kalor efektif, <em>η<sub>ef</sub></em>, menyatakan fraksi energi listrik yang tersedia untuk memanaskan campuran di sekitar celah; nilainya bergantung pada kondisi pelepasan dan tidak boleh dianggap sebagai konstanta universal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Energi listrik pelepasan dihitung dari <em>E<sub>elektrik</sub> = ∫ V(t) I(t) dt</em> selama interval pelepasan. Perkiraan energi efektif ialah <em>E<sub>ef</sub> = η<sub>ef</sub>E<sub>elektrik</sub></em>. Dalam pengukuran, rekam tegangan dan arus dengan instrumen serta lebar pita yang sesuai, tentukan batas waktu pelepasan, lalu integrasikan hasil kali sinyal. Jangan menyamakan energi yang tersimpan pada rangkaian sebelum percikan dengan energi yang diserap gas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pelepasan memasok energi listrik 40 mJ dan hasil kalibrasi pada kondisi uji memberikan <em>η<sub>ef</sub> = 0,25</em>, energi efektif yang diperkirakan ialah 10 mJ. Latihan: suatu pelepasan memiliki energi listrik 32 mJ dan efisiensi efektif terukur 0,20; hitung energi efektif dalam mJ dan J.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merancang rangkaian koil, penggerak transistor, atau strategi pemetaan pengapian. Detail pengukuran dan penamaan fase harus mengikuti konfigurasi alat uji dan panduan pabrikan yang relevan (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Keterkaitan</h4><p>Energi efektif dari subbab ini menjadi masukan untuk menilai apakah pemanasan lokal dapat membentuk inti nyala yang bertahan, dibahas pada subbab B dan E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap bentuk gelombang selalu memperlihatkan tiga fase yang terpisah jelas, atau menggunakan energi nominal sistem pengapian sebagai energi yang seluruhnya diterima campuran.</p>
  </details>

  <details>
  <summary><h3>B. Radius kritis inti nyala, energi penyalaan minimum (MIE), dan keseimbangan kehilangan panas</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan kemampuan inti nyala untuk bertahan dengan keseimbangan antara pelepasan panas reaksi dan kehilangan panas ke lingkungan sekitar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan arti radius kritis dan energi penyalaan minimum (minimum ignition energy, MIE), serta menunjukkan mengapa nilai keduanya dipengaruhi kondisi campuran dan geometri celah.</p>
  <h4>Poin bahasan</h4><ul><li>Inti nyala yang lebih kecil dari radius kritis dapat kehilangan panas ke gas belum terbakar dan elektroda lebih cepat daripada panas reaksi yang dihasilkannya.</li><li>Radius kritis bukan ukuran tetap; nilainya berubah bersama komposisi campuran, tekanan, temperatur awal, turbulensi, sifat termal, dan kondisi batas pada elektroda.</li><li>MIE adalah energi minimum terukur yang dapat memicu penyalaan berkelanjutan pada konfigurasi dan kondisi uji tertentu, bukan ambang universal untuk semua mesin (Heywood, 2018; Turns &amp; Haworth, 2021).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>r<sub>k</sub></em> menyatakan radius kritis inti nyala dalam meter (m), <em>Q̇<sub>reaksi</sub></em> laju pelepasan panas reaksi dalam watt (W), dan <em>Q̇<sub>hilang</sub></em> laju kehilangan panas melalui konduksi serta mekanisme lain dalam watt. MIE dinyatakan dalam joule (J), sering kali ditulis dalam milijoule (mJ).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan neraca energi kualitatif <em>dU/dt = Q̇<sub>reaksi</sub> − Q̇<sub>hilang</sub></em>, dengan <em>U</em> sebagai energi dalam inti nyala. Kondisi bertahan mensyaratkan pelepasan panas reaksi cukup untuk mengimbangi kehilangan panas selama perkembangan awal. Radius kritis diperoleh dari kriteria batas antara inti yang padam dan inti yang tumbuh, melalui pengukuran atau model yang sesuai; jangan menetapkannya dari satu rumus geometri tanpa data sifat termal dan kondisi campuran.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam suatu uji terkontrol pada tekanan 100 kPa dan temperatur awal 298 K, penyalaan berkelanjutan baru teramati mulai pada energi efektif 0,30 mJ; angka tersebut berlaku untuk campuran, elektroda, dan prosedur uji itu saja. Latihan: jelaskan dua alasan mengapa nilai MIE yang diperoleh tidak dapat langsung dipakai sebagai ambang universal pada mesin dengan tekanan dan aliran berbeda.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menurunkan kinetika kimia formal atau menghitung temperatur nyala adiabatik. Pembahasan dibatasi pada kriteria energi dan kehilangan panas untuk inisiasi (Turns &amp; Haworth, 2021).</p>
  <h4>Keterkaitan</h4><p>Konsep radius kritis menjadi dasar untuk memahami pertumbuhan awal inti nyala pada subbab C dan pengaruh quenching elektroda pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan MIE dengan energi listrik total yang tersimpan, atau memperlakukan radius kritis dan MIE sebagai sifat bahan bakar yang tidak berubah terhadap kondisi uji.</p>
  </details>

  <details>
  <summary><h3>C. Pertumbuhan inti nyala awal (0–5% fraksi massa terbakar) di dekat permukaan elektroda</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan perubahan inti nyala dari tahap awal yang sangat kecil hingga pembakaran beberapa persen massa, dengan perhatian pada pengaruh permukaan elektroda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan faktor yang membantu atau menghambat pertumbuhan inti nyala setelah percikan, terutama kehilangan panas dan ketidakseragaman kondisi gas di sekitar celah.</p>
  <h4>Poin bahasan</h4><ul><li>Pada tahap awal, panas dari reaksi harus mempertahankan temperatur inti agar nyala dapat merambat ke campuran yang belum terbakar.</li><li>Elektroda membentuk batas padat yang dapat menyerap panas; bentuk elektroda dan jarak nyala terhadap permukaannya memengaruhi kondisi lokal.</li><li>Fraksi massa terbakar 0–5% merujuk pada tahap awal perkembangan pembakaran, bukan jaminan bahwa nyala telah menyebar merata ke seluruh ruang bakar (Heywood, 2018; Pulkrabek, 2014).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>x<sub>b</sub></em> adalah fraksi massa terbakar, tanpa satuan, dan tahap yang dibahas berada pada kisaran <em>0 ≤ x<sub>b</sub> ≤ 0,05</em>. <em>r<sub>f</sub></em> menyatakan ukuran karakteristik inti nyala dalam meter (m), tetapi inti nyata dapat berubah bentuk akibat aliran dan batas elektroda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perubahan fraksi massa terbakar dapat dinyatakan sebagai <em>x<sub>b</sub> = m<sub>b</sub>/m<sub>tot</sub></em>, dengan <em>m<sub>b</sub></em> massa yang telah terbakar dan <em>m<sub>tot</sub></em> massa acuan campuran. Untuk membandingkan pertumbuhan awal, tentukan kondisi awal, energi efektif, geometri celah, dan kriteria deteksi nyala secara konsisten; amati apakah inti bertahan dan berkembang, bukan hanya apakah terjadi breakdown listrik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika massa acuan campuran 2,0 g, maka 5% fraksi massa terbakar setara dengan 0,10 g atau 1,0 × 10<sup>−4</sup> kg. Latihan: pada massa acuan 1,6 g, hitung massa yang terbakar ketika <em>x<sub>b</sub> = 0,03</em>, lalu nyatakan hasil dalam gram dan kilogram.</p>
  <h4>Batas Cakupan</h4><p>Uraian ini tidak membahas analisis tekanan silinder untuk menetapkan laju pelepasan panas keseluruhan atau indikator kerja mesin. Fokusnya ialah inisiasi lokal dan perkembangan awal nyala (Heywood, 2018; Pulkrabek, 2014).</p>
  <h4>Keterkaitan</h4><p>Pertumbuhan awal yang terhambat oleh kehilangan panas berkaitan langsung dengan quenching elektroda dan aliran lintas celah pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap percikan listrik yang terlihat selalu menghasilkan inti nyala yang bertahan, atau menyamakan fraksi massa terbakar 5% dengan pembakaran yang sudah selesai.</p>
  </details>

  <details>
  <summary><h3>D. Efek quenching termal oleh massa elektroda dan kecepatan aliran gas lintas celah</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas pemadaman inti nyala akibat penyerapan panas oleh elektroda dan perubahan bentuk inti karena aliran gas melintasi celah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi bagaimana sifat termal elektroda dan kecepatan aliran gas dapat menggeser keseimbangan panas inti nyala serta memengaruhi peluang penyalaan berkelanjutan.</p>
  <h4>Poin bahasan</h4><ul><li>Elektroda dengan massa termal dan kemampuan menyerap panas yang besar dapat bertindak sebagai penyerap panas, terutama saat inti masih kecil.</li><li>Aliran lintas celah dapat meregangkan atau menggeser inti, mengubah kontak termalnya dengan elektroda serta waktu tinggal campuran reaktif di sekitar daerah panas.</li><li>Pengaruh aliran tidak selalu searah: perubahan aliran dapat meningkatkan atau menurunkan keberhasilan penyalaan bergantung pada skala inti, arah aliran, dan kondisi operasi (Stone, 2012; Pulkrabek, 2014; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>u<sub>g</sub></em> adalah kecepatan gas lintas celah dalam meter per sekon (m/s). <em>q̇<sub>elektroda</sub></em> menyatakan laju panas yang mengalir ke elektroda dalam watt (W). Quenching termal ialah padamnya reaksi nyala lokal karena kehilangan panas menghambat keberlanjutan reaksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan neraca energi inti, <em>dU/dt = Q̇<sub>reaksi</sub> − Q̇<sub>gas</sub> − Q̇<sub>elektroda</sub></em>, sebagai kerangka penalaran. Untuk pengujian, variasikan satu faktor pada satu waktu—misalnya kecepatan lintas celah atau geometri elektroda—dengan kondisi campuran dan energi efektif dijaga setara; ukur kejadian penyalaan berkelanjutan dan laporkan kondisi uji secara lengkap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kecepatan aliran lintas celah 2,0 m/s, gas bergerak 2,0 m dalam satu sekon; angka ini hanya menyatakan kecepatan aliran, bukan waktu tinggal inti tanpa informasi panjang lintasan dan bentuk aliran. Latihan: sebutkan tiga parameter yang harus dikendalikan atau dicatat untuk membandingkan quenching pada dua geometri elektroda.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan satu kecepatan quenching atau satu geometri elektroda sebagai nilai optimum untuk semua mesin. Standar dan panduan komponen dapat menetapkan metode atau ketentuan uji tertentu (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Keterkaitan</h4><p>Quenching dan peregangan inti membantu menjelaskan mengapa energi percikan yang sama dapat menghasilkan keberhasilan penyalaan berbeda, terutama pada campuran miskin dalam subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap aliran gas selalu memadamkan inti atau bahwa elektroda yang lebih besar selalu menyebabkan quenching lebih besar tanpa mempertimbangkan perpindahan panas, geometri, dan kondisi operasi.</p>
  </details>

  <details>
  <summary><h3>E. Korelasi energi bunga api efektif terhadap keberhasilan penyalaan campuran miskin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan cara menilai hubungan antara energi bunga api efektif dan peluang penyalaan berkelanjutan pada campuran miskin tanpa menganggap korelasinya berlaku universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun cara membaca hubungan energi percikan efektif dengan keberhasilan penyalaan serta mengidentifikasi faktor campuran dan aliran yang memengaruhi hasil.</p>
  <h4>Poin bahasan</h4><ul><li>Campuran miskin dapat lebih sulit dinyalakan karena kondisi lokal dan perkembangan awal nyalanya lebih rentan terhadap kehilangan panas; respons bergantung pada kondisi uji dan konfigurasi mesin.</li><li>Energi efektif yang lebih besar dapat meningkatkan peluang inti bertahan dalam suatu rentang kondisi, tetapi tidak mengatasi setiap penyebab kegagalan, seperti komposisi lokal yang tidak sesuai atau quenching kuat.</li><li>Korelasi yang dapat dibandingkan harus menyertakan definisi energi efektif, kriteria keberhasilan, komposisi campuran, tekanan, temperatur, celah, dan keadaan aliran (Heywood, 2018; Turns &amp; Haworth, 2021; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>P<sub>ign</sub></em> adalah peluang keberhasilan penyalaan, dinyatakan sebagai bilangan antara 0 dan 1 atau persentase. <em>E<sub>ef</sub></em> ialah energi efektif bunga api dalam joule (J). Keberhasilan harus didefinisikan operasional, misalnya nyala terdeteksi berkelanjutan menurut kriteria pengujian yang telah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk <em>N</em> percobaan dengan <em>n</em> kejadian penyalaan berhasil, estimasi peluangnya ialah <em>P<sub>ign</sub> = n/N</em>. Uji beberapa tingkat <em>E<sub>ef</sub></em> sambil mempertahankan kondisi lain, kemudian catat jumlah percobaan dan hasil pada setiap tingkat. Sajikan korelasi sebagai hasil untuk kondisi tersebut; jangan menyimpulkan ambang universal dari satu kurva atau menganggap hubungan linear.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada energi efektif 2,0 mJ, terjadi 72 penyalaan berhasil dari 100 percobaan, sehingga <em>P<sub>ign</sub> = 0,72</em> atau 72%. Latihan: jika pada 3,0 mJ terjadi 84 keberhasilan dari 120 percobaan, hitung peluang penyalaan dan bandingkan secara deskriptif dengan hasil pada 2,0 mJ.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan tidak mencakup pengaturan ECU, kendali knock berbasis pemrosesan sinyal, atau perhitungan kinerja mesin. ASTM D613 digunakan untuk penentuan angka setana bahan bakar diesel; metode tersebut bukan metode untuk mengukur energi bunga api atau peluang penyalaan pada mesin bensin (ASTM D613, 2023).</p>
  <h4>Keterkaitan</h4><p>Keberhasilan penyalaan pada campuran miskin menggabungkan transfer energi pelepasan pada subbab A, kriteria bertahan inti pada subbab B, pertumbuhan awal pada subbab C, dan quenching pada subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kenaikan energi selalu menaikkan peluang penyalaan dengan proporsi tetap, atau membandingkan hasil uji yang memakai definisi keberhasilan dan kondisi campuran berbeda.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Propagasi Muka Nyala Laminar dan Turbulen pada Motor SI</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kecepatan rambat nyala premixed pada motor penyalaan-bunga-api (SI), dari kondisi laminar hingga interaksi muka nyala dengan turbulensi di dalam silinder. Pembahasan berfokus pada definisi, skala karakteristik, dan batas fisik propagasi, bukan pada perancangan sistem pengapian atau analisis kinerja mesin.</p>

  <details>
  <summary><h3>A. Kecepatan rambat nyala laminar (S<sub>L</sub>) sebagai fungsi rasio ekuivalensi, suhu, dan tekanan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan arti kecepatan nyala laminar dan kecenderungannya terhadap komposisi campuran serta keadaan termodinamik campuran belum terbakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan S<sub>L</sub> sebagai sifat propagasi nyala premixed dalam kondisi laminar dan mengenali pengaruh rasio ekuivalensi, suhu, serta tekanan tanpa menganggap satu korelasi berlaku untuk semua bahan bakar dan kondisi mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Rasio ekuivalensi didefinisikan sebagai &phi; = (F/A)/(F/A)<sub>st</sub>; campuran stoikiometrik memiliki &phi; = 1.</li><li>Untuk campuran hidrokarbon-udara tertentu, S<sub>L</sub> umumnya mencapai nilai maksimum pada campuran sedikit kaya, tetapi letak dan nilainya bergantung pada bahan bakar, temperatur, tekanan, serta pengenceran.</li><li>Kenaikan temperatur campuran belum terbakar umumnya menaikkan S<sub>L</sub>, sedangkan kenaikan tekanan sering menurunkannya pada rentang kondisi tertentu; hubungan tersebut bersifat empiris dan tidak boleh diekstrapolasi tanpa validasi (Heywood, 2018; Stone, 2012; Turns &amp; Haworth, 2021).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S<sub>L</sub> adalah kecepatan rambat muka nyala relatif terhadap gas belum terbakar dalam nyala laminar planar atau geometri uji yang ditentukan, dengan satuan m/s. T<sub>u</sub> dan p<sub>u</sub> masing-masing menyatakan temperatur (K) dan tekanan (Pa) gas belum terbakar; nilai S<sub>L</sub> harus selalu dikaitkan dengan komposisi, keadaan awal, bahan bakar, dan metode pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan rentang terbatas, data dapat direpresentasikan secara empiris sebagai S<sub>L</sub> = S<sub>L,ref</sub>(T<sub>u</sub>/T<sub>ref</sub>)<sup>&alpha;</sup>(p<sub>u</sub>/p<sub>ref</sub>)<sup>&beta;</sup>f(&phi;), dengan &alpha;, &beta;, dan f(&phi;) ditentukan dari data yang sesuai; persamaan ini bukan hukum universal. Prosedur: tetapkan bahan bakar dan &phi;, ukur atau pilih T<sub>u</sub> serta p<sub>u</sub>, gunakan data atau korelasi tervalidasi pada rentang tersebut, lalu laporkan kondisi rujukan dan ketidakpastiannya (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan data untuk campuran tertentu pada T<sub>ref</sub> = 300 K dan p<sub>ref</sub> = 100 kPa memberi S<sub>L,ref</sub> = 0,40 m/s. Jika korelasi teruji pada rentang yang sama memakai &alpha; = 1,8 dan &beta; = −0,2, maka pada 330 K dan 100 kPa estimasi ialah 0,40(330/300)<sup>1,8</sup> &asymp; 0,47 m/s. Latihan: hitung estimasi pada 330 K dan 200 kPa menggunakan eksponen yang diberikan, lalu jelaskan mengapa hasilnya tidak boleh dianggap sebagai nilai universal.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas penentuan RON, angka oktan, komposisi bahan bakar, atau perhitungan termokimia terperinci; sifat bahan bakar dasar berada pada Buku 14 dan termokimia formal pada Buku 69.</p>
  <h4>Keterkaitan</h4><p>S<sub>L</sub> menjadi skala kecepatan pembanding untuk definisi intensitas turbulensi pada Subbab B dan bilangan tak berdimensi pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan S<sub>L</sub> dengan kecepatan rambat nyala turbulen, mengabaikan keadaan gas belum terbakar, atau memakai eksponen korelasi di luar rentang pengukurannya.</p>
  </details>

  <details>
  <summary><h3>B. Transisi menuju propagasi nyala turbulen (S<sub>T</sub>) dalam medan aliran dalam silinder</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan bagaimana gerak aliran di dalam silinder mengubah luas muka nyala dan laju konsumsi campuran dibandingkan kondisi laminar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kecepatan rambat intrinsik nyala dari laju propagasi efektif yang teramati ketika nyala berinteraksi dengan aliran turbulen dalam silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Aliran terorganisasi, pusaran, dan fluktuasi kecepatan dapat meregang serta melipat muka nyala.</li><li>Penambahan luas muka nyala dapat meningkatkan laju konsumsi campuran; hasilnya bergantung pada skala turbulensi, S<sub>L</sub>, geometri ruang bakar, dan fase siklus.</li><li>Gerak nyala relatif terhadap dinding dan gas tidak terbakar tidak sama dengan kecepatan rata-rata piston (Heywood, 2018; Pulkrabek, 2014).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>S<sub>T</sub> adalah kecepatan rambat turbulen efektif menurut definisi pengukuran atau model yang digunakan, dalam m/s. u′ menyatakan skala intensitas fluktuasi kecepatan turbulen (m/s); definisi tepat S<sub>T</sub> dipengaruhi oleh apakah laju konsumsi dirata-ratakan terhadap luas muka nyala terproyeksi atau terhadap luas nyala aktual.</p>
  <h4>Rumus &amp; prosedur</h4><p>Representasi fenomenologis yang kerap digunakan ialah S<sub>T</sub>/S<sub>L</sub> = F(u′/S<sub>L</sub>, l<sub>t</sub>/&delta;<sub>L</sub>, Re<sub>t</sub>, ...), dengan l<sub>t</sub> skala integral turbulensi dan &delta;<sub>L</sub> ketebalan nyala laminar. Bentuk ringkas S<sub>T</sub> = S<sub>L</sub>[1 + C(u′/S<sub>L</sub>)<sup>n</sup>] hanya layak sebagai korelasi empiris yang dikalibrasi. Prosedur analisis: tentukan keadaan campuran, ukur atau perkirakan S<sub>L</sub> dan skala aliran, nyatakan definisi S<sub>T</sub>, kemudian uji kesesuaian korelasi terhadap konfigurasi mesin yang dibahas (Heywood, 2018; Stone, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika S<sub>L</sub> = 0,40 m/s dan u′ = 2,0 m/s, maka rasio u′/S<sub>L</sub> = 5,0. Rasio ini menunjukkan bahwa fluktuasi aliran lebih besar daripada kecepatan nyala laminar, tetapi tidak cukup untuk menentukan S<sub>T</sub> tanpa skala turbulensi dan model yang sesuai. Latihan: untuk u′ = 1,2 m/s dan S<sub>L</sub> = 0,30 m/s, hitung u′/S<sub>L</sub> dan sebutkan dua informasi tambahan yang diperlukan untuk memperkirakan S<sub>T</sub>.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas desain saluran masuk, karburator, injektor, ataupun strategi pengendalian aktuator; topik pemasukan bahan bakar dan udara berada pada Buku 15.</p>
  <h4>Keterkaitan</h4><p>Rasio u′/S<sub>L</sub> dan skala turbulensi yang diperkenalkan di sini digunakan dalam klasifikasi rezim pada Subbab C dan D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap S<sub>T</sub> hanya sebagai hasil penjumlahan S<sub>L</sub> dan kecepatan rata-rata aliran, atau menganggap satu korelasi S<sub>T</sub> berlaku untuk seluruh geometri serta kondisi operasi.</p>
  </details>

  <details>
  <summary><h3>C. Rezim pembakaran premixed turbulen: wrinkled flamelets dan corrugated flamelets</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan dua rezim flamelet berdasarkan kemampuan turbulensi membengkokkan muka nyala tanpa menghancurkan struktur internalnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan intensitas dan skala turbulensi dengan bentuk muka nyala premixed serta membedakan muka yang berkerut dari muka yang berlipat dan berombak.</p>
  <h4>Poin bahasan</h4><ul><li>Pada rezim wrinkled flamelets, turbulensi membengkokkan muka nyala tipis sementara struktur lokal nyala relatif menyerupai nyala laminar.</li><li>Pada rezim corrugated flamelets, muka nyala lebih berombak dan terlipat akibat interaksi turbulensi pada skala lebih beragam, tetapi reaksi tetap terkonsentrasi dalam lapisan tipis dibandingkan skala turbulensi utama.</li><li>Letak batas rezim merupakan panduan berbasis skala, bukan garis universal yang terlepas dari bahan bakar dan kondisi (Turns &amp; Haworth, 2021; Heywood, 2018).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&delta;<sub>L</sub> menyatakan ketebalan karakteristik nyala laminar dan l<sub>t</sub> skala integral turbulensi. Rasio l<sub>t</sub>/&delta;<sub>L</sub> membandingkan skala pusaran terbesar yang relevan dengan ketebalan nyala; rasio u′/S<sub>L</sub> membandingkan intensitas turbulensi dengan kecepatan nyala laminar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan pasangan rasio u′/S<sub>L</sub> dan l<sub>t</sub>/&delta;<sub>L</sub> untuk mengklasifikasikan rezim secara kualitatif. Dalam flamelet, l<sub>t</sub> umumnya jauh lebih besar daripada ketebalan nyala; turbulensi meningkatkan kerutan atau korugasi permukaan, sedangkan perubahan struktur zona reaksi yang substansial menuntut evaluasi skala tambahan. Bandingkan hasil terhadap diagram rezim dari sumber yang dipilih dan nyatakan definisi &delta;<sub>L</sub> yang digunakan (Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk l<sub>t</sub> = 2,0 mm dan &delta;<sub>L</sub> = 0,50 mm, diperoleh l<sub>t</sub>/&delta;<sub>L</sub> = 4,0; skala turbulensi yang ditinjau lebih besar daripada ketebalan nyala, tetapi nilai itu sendiri belum menentukan rezim tanpa informasi u′/S<sub>L</sub>. Latihan: jika l<sub>t</sub> = 1,5 mm dan &delta;<sub>L</sub> = 0,30 mm, hitung rasionya dan jelaskan mengapa klasifikasi masih memerlukan rasio kedua.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membatasi uraian pada flamelet premixed turbulen dan tidak mengembangkan pembakaran non-premixed atau teori kimia rinci zona reaksi.</p>
  <h4>Keterkaitan</h4><p>Klasifikasi kualitatif ini dipertegas dengan bilangan Damkohler, Karlovitz, dan Reynolds turbulen pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengartikan “wrinkled” dan “corrugated” sebagai dua jenis bahan bakar, atau menganggap bentuk muka nyala yang berkerut otomatis berarti struktur kimianya telah hancur.</p>
  </details>

  <details>
  <summary><h3>D. Bilangan Damkohler, Karlovitz, dan Reynolds turbulen pada diagram Borghi-Peters</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan bilangan tak berdimensi untuk membandingkan skala waktu kimia, skala waktu turbulensi, dan skala panjang aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mendefinisikan bilangan Damkohler, Karlovitz, dan Reynolds turbulen yang lazim dipakai untuk menata rezim pembakaran premixed turbulen pada diagram Borghi-Peters.</p>
  <h4>Poin bahasan</h4><ul><li>Bilangan Damkohler membandingkan skala waktu aliran dengan skala waktu kimia atau nyala yang dipilih.</li><li>Bilangan Karlovitz membandingkan pengaruh skala waktu turbulen kecil dengan skala waktu nyala; definisinya bergantung pada konvensi skala nyala.</li><li>Bilangan Reynolds turbulen mengukur perbandingan pengaruh inersia turbulen terhadap difusi viskos pada skala integral (Turns &amp; Haworth, 2021; Heywood, 2018).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan satu konvensi umum, &tau;<sub>t</sub> = l<sub>t</sub>/u′ dan &tau;<sub>F</sub> = &delta;<sub>L</sub>/S<sub>L</sub>, sehingga Da = &tau;<sub>t</sub>/&tau;<sub>F</sub> dan Ka = &tau;<sub>F</sub>/&tau;<sub>&eta;</sub>, dengan &tau;<sub>&eta;</sub> skala waktu Kolmogorov. Re<sub>t</sub> = u′l<sub>t</sub>/&nu;, dengan &nu; viskositas kinematik (m<sup>2</sup>/s). Konvensi alternatif dapat memakai definisi ketebalan atau skala waktu berbeda; perbandingan angka mensyaratkan definisi yang sama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi Kolmogorov pada turbulensi isotropik, &tau;<sub>&eta;</sub> = (&nu;/&epsilon;)<sup>1/2</sup>, dengan &epsilon; laju disipasi energi turbulen (m<sup>2</sup>/s<sup>3</sup>). Prosedur: tentukan S<sub>L</sub>, &delta;<sub>L</sub>, u′, l<sub>t</sub>, &nu;, dan &epsilon; dengan definisi konsisten; hitung rasio tak berdimensi; kemudian tempatkan titik pada diagram Borghi-Peters yang memakai konvensi sama. Batas diagram merupakan klasifikasi rezim, bukan batas tajam yang berlaku universal.</p>
  <h4>Contoh &amp; latihan</h4><p>Ambil u′ = 2,0 m/s, l<sub>t</sub> = 2,0 mm, &nu; = 1,5 &times; 10<sup>−5</sup> m<sup>2</sup>/s, S<sub>L</sub> = 0,40 m/s, dan &delta;<sub>L</sub> = 0,50 mm. Maka &tau;<sub>t</sub> = 1,0 ms, &tau;<sub>F</sub> = 1,25 ms, Da = 0,80, dan Re<sub>t</sub> &asymp; 267. Latihan: hitung Ka jika &epsilon; = 100 m<sup>2</sup>/s<sup>3</sup>, menggunakan &tau;<sub>&eta;</sub> = (&nu;/&epsilon;)<sup>1/2</sup>, lalu tuliskan definisi skala yang dipakai.</p>
  <h4>Batas Cakupan</h4><p>Diagram ini tidak menggantikan pengukuran aliran atau pembuktian struktur nyala di mesin; ketidakseragaman, dinding, dan perubahan waktu dalam siklus dapat membatasi penerapan model turbulensi ideal.</p>
  <h4>Keterkaitan</h4><p>Da dan Ka membantu menafsirkan rezim flamelet pada Subbab C serta menilai kemungkinan perubahan struktur nyala dan regangan pada Subbab F.</p>
  <h4>Kesalahan umum</h4><p>Mengutip nilai Da atau Ka tanpa menyebut definisi &tau;<sub>F</sub>, &delta;<sub>L</sub>, dan skala turbulensi, atau membaca garis batas diagram sebagai ambang fisik yang presisi untuk semua mesin.</p>
  </details>

  <details>
  <summary><h3>E. Struktur ketebalan zona reaksi dan pengaruh kecepatan piston rata-rata terhadap S<sub>T</sub></h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan ketebalan muka nyala dari ketebalan zona reaksi serta menempatkan kecepatan piston sebagai skala kinematik, bukan ukuran langsung turbulensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan struktur konseptual nyala premixed dan menilai secara hati-hati hubungan gerak piston dengan medan aliran serta kecepatan rambat turbulen.</p>
  <h4>Poin bahasan</h4><ul><li>Zona pemanasan awal dan zona reaksi tidak harus memiliki ketebalan yang sama; batas keduanya bergantung pada definisi pengukuran dan profil temperatur atau spesies.</li><li>Kecepatan piston rata-rata dapat memberi skala kecepatan mesin, tetapi tidak menentukan u′ atau S<sub>T</sub> secara tunggal.</li><li>Gerak piston berinteraksi dengan geometri ruang bakar, gerak pusaran, kompresi, dan lokasi muka nyala; akibatnya hubungan dengan S<sub>T</sub> bersifat tidak langsung (Heywood, 2018; Pulkrabek, 2014).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>&delta;<sub>F</sub> adalah ketebalan karakteristik keseluruhan nyala, sedangkan &delta;<sub>R</sub> adalah ketebalan zona reaksi menurut kriteria yang ditetapkan. Kecepatan piston rata-rata untuk langkah dengan panjang L dan durasi &Delta;t ialah U<sub>p,m</sub> = L/&Delta;t; untuk putaran N dalam rpm dan langkah S dalam m, nilai rata-rata sepanjang satu langkah ialah U<sub>p,m</sub> = 2SN/60 m/s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan U<sub>p,m</sub> sebagai besaran kinematik pembanding, bukan pengganti pengukuran turbulensi. Untuk menilai kaitan dengan S<sub>T</sub>, ukur atau perkirakan medan kecepatan lokal, u′, skala integral l<sub>t</sub>, dan S<sub>L</sub>; tetapkan pula definisi ketebalan nyala. Jangan menyimpulkan bahwa kenaikan U<sub>p,m</sub> selalu menaikkan S<sub>T</sub> dengan rasio tetap, sebab medan aliran dan gerak relatif muka nyala berubah terhadap sudut poros engkol (Stone, 2012; Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk langkah S = 0,086 m pada N = 3000 rpm, U<sub>p,m</sub> = 2(0,086)(3000)/60 = 8,6 m/s. Nilai tersebut tidak menyatakan bahwa S<sub>T</sub> = 8,6 m/s. Latihan: hitung U<sub>p,m</sub> untuk langkah 0,090 m pada 2400 rpm dan sebutkan tiga besaran lokal yang diperlukan agar pengaruh aliran terhadap S<sub>T</sub> dapat dinilai.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menghitung tekanan rata-rata efektif, daya rem, atau konsumsi bahan bakar spesifik; besaran kinerja tersebut dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Pembedaan ketebalan nyala dan skala turbulensi membantu penggunaan &delta;<sub>L</sub> pada diagram Borghi-Peters dan penilaian interaksi turbulensi-nyala.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan U<sub>p,m</sub> dengan kecepatan gas lokal, menyamakan ketebalan keseluruhan nyala dengan ketebalan zona reaksi, atau mengaitkan kedua besaran itu dengan S<sub>T</sub> tanpa pengukuran aliran.</p>
  </details>

  <details>
  <summary><h3>F. Batas pemadaman nyala (flame extinction) akibat regangan turbulen tinggi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas bagaimana regangan dan kehilangan panas dapat melemahkan atau memadamkan elemen muka nyala ketika waktu dan skala aliran tidak mendukung reaksi berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali hubungan kualitatif antara regangan turbulen, skala kimia, dan kemungkinan pemadaman lokal tanpa menyatakan satu ambang universal untuk semua campuran.</p>
  <h4>Poin bahasan</h4><ul><li>Regangan mengubah luas dan struktur elemen muka nyala serta dapat meningkatkan kehilangan panas atau mengubah transport massa dan panas.</li><li>Jika regangan lokal cukup besar dibanding kemampuan nyala untuk menyesuaikan diri, dapat terjadi pemadaman lokal; respons bergantung pada komposisi, temperatur, tekanan, pengenceran, dan geometri aliran.</li><li>Bilangan Karlovitz dapat membantu menata perbandingan skala, tetapi tidak sendirian menetapkan nilai ambang pemadaman yang berlaku umum (Turns &amp; Haworth, 2021; Heywood, 2018).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>a menyatakan laju regangan karakteristik dengan satuan s<sup>−1</sup>. Skala waktu regangan dapat ditulis &tau;<sub>a</sub> = 1/a. Perbandingan sederhana dengan skala waktu nyala ialah a&tau;<sub>F</sub>; nilainya tak berdimensi, tetapi interpretasi pemadaman memerlukan definisi skala nyala dan data respons campuran yang sesuai.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk estimasi skala aliran, a dapat berorde u′/l pada skala panjang l yang relevan; pilihan l harus dinyatakan. Hitung a&tau;<sub>F</sub> menggunakan &tau;<sub>F</sub> yang didefinisikan konsisten, lalu bandingkan dengan data nyala atau model teruji untuk campuran dan keadaan yang sama. Prosedur ini memberi indikator perbandingan skala, bukan kriteria pemadaman universal; evaluasi juga pengaruh dinding, perpindahan panas, dan variasi lokal campuran (Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika u′ = 2,0 m/s dan skala regangan yang dipilih l = 0,50 mm, estimasi a &asymp; u′/l = 4000 s<sup>−1</sup>. Untuk &tau;<sub>F</sub> = 1,25 ms, diperoleh a&tau;<sub>F</sub> = 5,0. Angka ini menandakan regangan cepat dibanding skala waktu nyala menurut definisi tersebut, tetapi tidak membuktikan pemadaman. Latihan: untuk u′ = 1,5 m/s dan l = 0,75 mm, hitung a; kemudian jelaskan data eksperimen apa yang diperlukan untuk menyimpulkan adanya pemadaman.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas deteksi ketukan melalui pemrosesan sinyal, pengendalian ECU, atau prosedur pengujian ketukan; topik tersebut berada pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Perbandingan skala regangan melengkapi interpretasi Ka dan struktur flamelet, serta membantu menjelaskan mengapa S<sub>T</sub> tidak terus meningkat tanpa batas ketika intensitas turbulensi bertambah.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap Ka tinggi pasti menyebabkan pemadaman, menyamakan pemadaman lokal dengan padamnya seluruh nyala di silinder, atau memakai skala panjang regangan tanpa menyatakannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kurva Laju Pelepasan Kalor dan Hukum Wiebe pada Pembakaran SI</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas cara menaksir fraksi massa terbakar dan laju pelepasan kalor dari tekanan silinder dengan model satu zona. Fungsi Wiebe digunakan untuk merepresentasikan perkembangan pembakaran terhadap sudut engkol, sedangkan CA10, CA50, CA90, dan laju kenaikan tekanan dipakai untuk menilai fase serta karakter pembakaran (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</p>

<details>
<summary><h3>A. Fraksi massa terbakar (MFB) dari analisis tekanan silinder satu zona</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan penaksiran MFB dari pelepasan kalor semu yang dihitung menggunakan tekanan silinder dan volume sesaat.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan alur dari data tekanan terhadap sudut engkol hingga kurva fraksi massa terbakar, termasuk asumsi dan keterbatasan model satu zona.</p>
<h4>Poin bahasan</h4><ul><li>Sinkronisasi tekanan silinder dengan sudut engkol dan penentuan volume berdasarkan geometri mesin.</li><li>Perhitungan pelepasan kalor semu bersih dengan asumsi gas ideal dan nilai rasio kalor spesifik yang ditetapkan.</li><li>Integrasi pelepasan kalor untuk membentuk MFB ternormalisasi serta pengaruh perpindahan kalor dinding dan kesalahan pengukuran.</li></ul>
<h4>Definisi &amp; notasi</h4><p>MFB, ditulis <em>x</em><sub>b</sub>, adalah fraksi massa bahan bakar yang telah terbakar dan bernilai antara 0 dan 1. Tekanan silinder adalah <em>p</em>, volume sesaat <em>V</em>, sudut engkol <em>&theta;</em>, dan rasio kalor spesifik <em>&gamma; = c</em><sub>p</sub>/<em>c</em><sub>v</sub>. Pelepasan kalor semu bersih tidak identik dengan pelepasan energi kimia total karena dipengaruhi perpindahan kalor dan asumsi model (Heywood, 2018; Pulkrabek, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk model satu zona dengan gas ideal dan <em>&gamma;</em> konstan, laju pelepasan kalor semu bersih per sudut engkol dapat ditaksir dengan <em>dQ</em><sub>net</sub>/<em>d&theta;</em> = [&gamma;/(<em>&gamma;</em> − 1)]<em>p</em>(<em>dV</em>/<em>d&theta;</em>) + [1/(<em>&gamma;</em> − 1)]<em>V</em>(<em>dp</em>/<em>d&theta;</em>). Turunkan <em>p</em> dengan metode numerik yang sesuai dan kendalikan derau; hitung <em>V</em> dari geometri engkol-piston; lalu integrasikan <em>dQ</em><sub>net</sub>/<em>d&theta;</em>. MFB semu dapat dinormalisasi sebagai <em>x</em><sub>b</sub>(<em>&theta;</em>) = [<em>Q</em>(<em>&theta;</em>) − <em>Q</em><sub>awal</sub>]/[<em>Q</em><sub>akhir</sub> − <em>Q</em><sub>awal</sub>] pada rentang pembakaran yang dipilih. Bila perpindahan kalor dinding dimodelkan, besaran yang ditaksir dan prosedur koreksinya harus dinyatakan secara eksplisit.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan integrasi pelepasan kalor semu pada satu rentang pembakaran menghasilkan 0,18 kJ pada suatu sudut dan total 0,60 kJ pada akhir rentang, dengan nilai awal nol. MFB ternormalisasi pada sudut tersebut adalah 0,18/0,60 = 0,30 atau 30%. Latihan: untuk energi kumulatif 0,36 kJ dan total 0,60 kJ, hitung MFB ternormalisasi serta sebutkan satu asumsi yang dapat memengaruhi hasilnya.</p>
<h4>Batas Cakupan</h4><p>Perhitungan ini tidak memisahkan zona gas terbakar dan belum terbakar, serta tidak menentukan komposisi kimia atau kinetika reaksi secara terperinci. Hasilnya bergantung pada kualitas tekanan, penetapan rentang integrasi, model perpindahan kalor, dan perlakuan terhadap perubahan <em>&gamma;</em>.</p>
<h4>Keterkaitan</h4><p>Kurva MFB menjadi dasar untuk menyesuaikan parameter fungsi Wiebe pada subbab B dan menentukan CA10, CA50, serta CA90 pada subbab C. Perhitungan ini menggunakan geometri dan hubungan tekanan-volume, tanpa mengulang pembahasan siklus ideal Buku 13 atau analisis kerja dan konsumsi bahan bakar Buku 17.</p>
<h4>Kesalahan umum</h4><p>Menganggap pelepasan kalor semu sama dengan energi kimia bahan bakar, mengabaikan derau saat menurunkan tekanan, atau membandingkan kurva yang rentang awal dan akhirnya berbeda tanpa normalisasi yang konsisten.</p>
</details>

<details>
<summary><h3>B. Formulasi fungsi Wiebe dan interpretasi parameter efisiensi a serta faktor bentuk m</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan fungsi Wiebe sebagai pendekatan empiris untuk menggambarkan pertumbuhan MFB selama pembakaran.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menerapkan persamaan Wiebe pada rentang pembakaran dan menerangkan pengaruh parameter <em>a</em>, <em>m</em>, sudut awal, serta durasi pembakaran terhadap bentuk kurva.</p>
<h4>Poin bahasan</h4><ul><li>Bentuk fungsi Wiebe untuk fraksi massa terbakar dan rentang berlakunya.</li><li>Pengaruh parameter efisiensi <em>a</em> dan faktor bentuk <em>m</em> terhadap nilai akhir serta laju pertumbuhan kurva.</li><li>Penyesuaian parameter terhadap data MFB tanpa menafsirkan parameter empiris sebagai sifat bahan bakar yang berdiri sendiri.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Untuk sudut engkol <em>&theta;</em> ≥ <em>&theta;</em><sub>0</sub>, fungsi Wiebe yang lazim digunakan adalah <em>x</em><sub>b</sub> = 1 − exp{−<em>a</em>[(<em>&theta;</em> − <em>&theta;</em><sub>0</sub>)/&Delta;<em>&theta;</em>]<sup><em>m</em>+1</sup>}. Di sini <em>&theta;</em><sub>0</sub> adalah sudut awal pembakaran, &Delta;<em>&theta;</em> adalah durasi karakteristik, <em>a</em> mengatur fraksi akhir yang didekati, dan <em>m</em> mengatur bentuk pertumbuhan kurva (Heywood, 2018; Stone, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan persamaan hanya untuk <em>&theta;</em> ≥ <em>&theta;</em><sub>0</sub>; sebelum sudut tersebut tetapkan <em>x</em><sub>b</sub> = 0. Pada <em>&theta;</em> = <em>&theta;</em><sub>0</sub> + &Delta;<em>&theta;</em>, fraksi yang diprediksi adalah 1 − exp(−<em>a</em>). Nilai <em>a</em> = 6,9 memberi fraksi akhir sekitar 0,999, bukan tepat 1. Nilai <em>m</em> yang lebih besar umumnya menghasilkan pertumbuhan awal yang lebih lambat dan kenaikan lebih terkonsentrasi di bagian tengah; nilai parameter perlu dicocokkan dengan data atau tujuan simulasi, bukan dianggap universal.</p>
<h4>Contoh &amp; latihan</h4><p>Ambil <em>a</em> = 6,9, <em>m</em> = 2, <em>&theta;</em><sub>0</sub> = −10° dan &Delta;<em>&theta;</em> = 40°. Pada 10° setelah awal pembakaran, <em>x</em><sub>b</sub> = 1 − exp[−6,9(10/40)<sup>3</sup>] &asymp; 0,102 atau 10,2%. Latihan: hitung <em>x</em><sub>b</sub> pada 20° setelah awal pembakaran dengan parameter yang sama.</p>
<h4>Batas Cakupan</h4><p>Fungsi Wiebe adalah representasi empiris profil pembakaran, bukan model rinci perambatan nyala atau kinetika kimia. Parameter hasil pencocokan dapat berubah menurut kondisi operasi dan definisi rentang pembakaran.</p>
<h4>Keterkaitan</h4><p>Parameter Wiebe dapat dipilih agar kurvanya mendekati MFB hasil analisis satu zona pada subbab A, lalu digunakan untuk memperkirakan CA10, CA50, dan CA90 pada subbab C. Bab ini tidak membahas karakteristik dasar RON atau sifat bahan bakar yang menjadi cakupan Buku 14.</p>
<h4>Kesalahan umum</h4><p>Menganggap <em>a</em> sebagai efisiensi termal mesin, menganggap <em>m</em> sebagai eksponen reaksi kimia, atau melupakan bahwa fraksi akhir pada durasi &Delta;<em>&theta;</em> bergantung pada nilai <em>a</em>.</p>
</details>

<details>
<summary><h3>C. Identifikasi sudut CA10, CA50, dan CA90 untuk penentuan timing pengapian optimum MBT</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan sudut tercapainya fraksi pembakaran tertentu dengan evaluasi fase pembakaran dan pencarian MBT.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menentukan CA10, CA50, dan CA90 dari data MFB atau fungsi Wiebe, serta menjelaskan cara memakai indikator tersebut dalam pengujian timing pengapian.</p>
<h4>Poin bahasan</h4><ul><li>Definisi CA10, CA50, dan CA90 sebagai sudut tercapainya fraksi terbakar 10%, 50%, dan 90%.</li><li>Interpolasi kurva MFB terukur atau inversi fungsi Wiebe untuk menemukan sudut karakteristik.</li><li>Evaluasi MBT melalui perubahan timing pengapian dan torsi, dengan mempertimbangkan batas operasi mesin.</li></ul>
<h4>Definisi &amp; notasi</h4><p>CA10, CA50, dan CA90 adalah sudut engkol saat MFB mencapai masing-masing 0,10, 0,50, dan 0,90. MBT (<em>maximum brake torque</em>) adalah timing pengapian yang menghasilkan torsi rem maksimum pada kondisi pengujian tertentu, selama batas operasi yang relevan tidak dilanggar (Heywood, 2018; Pulkrabek, 2014).</p>
<h4>Rumus &amp; prosedur</h4><p>Dari data MFB, cari sudut yang mengapit fraksi sasaran lalu lakukan interpolasi. Untuk fungsi Wiebe, inversinya adalah <em>&theta;</em><sub>x</sub> = <em>&theta;</em><sub>0</sub> + &Delta;<em>&theta;</em>[-ln(1 − <em>x</em>)/<em>a</em>]<sup>1/(<em>m</em>+1)</sup>. Penentuan MBT memerlukan pengujian terkontrol pada kondisi putaran dan beban yang ditetapkan: ubah timing pengapian secara bertahap, ukur torsi, dan identifikasi puncak torsi sambil memantau batas keselamatan dan kestabilan. CA50 dapat membantu membandingkan fase pembakaran antarsetelan, tetapi tidak menggantikan pengukuran torsi atau pengujian batas mesin.</p>
<h4>Contoh &amp; latihan</h4><p>Dengan <em>a</em> = 6,9, <em>m</em> = 2, <em>&theta;</em><sub>0</sub> = −10° dan &Delta;<em>&theta;</em> = 40°, persamaan Wiebe memberi CA10 &asymp; −0,1°, CA50 &asymp; 8,6°, dan CA90 &asymp; 17,7° (derajat sudut engkol relatif terhadap TMA pembakaran). Latihan: dari data MFB terukur yang bernilai 0,46 pada 8° dan 0,54 pada 10°, perkirakan CA50 dengan interpolasi linear.</p>
<h4>Batas Cakupan</h4><p>CA10, CA50, dan CA90 mendeskripsikan fase pembakaran, bukan menetapkan satu timing pengapian optimum yang berlaku untuk semua mesin. MBT harus ditentukan pada kondisi yang dinyatakan dan dapat dibatasi oleh knock, temperatur, emisi, kestabilan, atau batas mekanis; pembahasan pengolahan sinyal knock berada di Buku 22.</p>
<h4>Keterkaitan</h4><p>Sudut karakteristik diperoleh dari MFB pada subbab A atau dari parameter Wiebe pada subbab B. Hasil pengujian torsi untuk MBT menjadi konteks performa, tetapi perhitungan IMEP, BP, dan BSFC tetap berada dalam cakupan Buku 17.</p>
<h4>Kesalahan umum</h4><p>Menyamakan CA50 dengan timing pengapian, menetapkan CA50 sasaran universal tanpa data mesin, atau menyebut satu setelan sebagai MBT tanpa membandingkan torsi pada beberapa timing.</p>
</details>

<details>
<summary><h3>D. Hubungan laju kenaikan tekanan maksimum (dp/dtheta) terhadap kebisingan dan beban mekanis</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas hubungan kualitatif antara kenaikan tekanan silinder yang tajam, kebisingan pembakaran, dan tuntutan beban pada komponen mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menghitung dan melaporkan laju kenaikan tekanan terhadap sudut engkol secara konsisten, serta menafsirkan keterbatasan nilai puncaknya.</p>
<h4>Poin bahasan</h4><ul><li>Perbedaan antara <em>dp</em>/<em>d&theta;</em> dan <em>dp</em>/<em>dt</em>, termasuk satuan yang digunakan.</li><li>Pengaruh kenaikan tekanan yang cepat terhadap eksitasi getaran struktur dan kebisingan pembakaran.</li><li>Hubungan tekanan silinder dengan gaya gas pada piston dan beban komponen, tanpa menyimpulkan umur komponen dari satu indikator saja.</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>dp</em>/<em>d&theta;</em> adalah gradien tekanan terhadap sudut engkol, yang lazim dilaporkan dalam MPa/° sudut engkol. Nilai maksimum positifnya, (<em>dp</em>/<em>d&theta;</em>)<sub>maks</sub>, menyatakan laju kenaikan tekanan paling tajam dalam rentang yang diperiksa. Laju terhadap waktu diperoleh melalui <em>dp</em>/<em>dt</em> = (<em>dp</em>/<em>d&theta;</em>)(<em>d&theta;</em>/<em>dt</em>), dengan sudut dalam radian pada perhitungan SI (Heywood, 2018; Stone, 2012).</p>
<h4>Rumus &amp; prosedur</h4><p>Hitung turunan tekanan terhadap sudut engkol dari data tersinkron, nyatakan sudut dan satuannya, lalu laporkan metode penghalusan yang digunakan agar nilai puncak dapat ditafsirkan. Kenaikan tekanan yang lebih tajam dapat meningkatkan eksitasi struktur dan kebisingan pembakaran; tekanan gas juga menimbulkan gaya pada piston yang secara sederhana berkaitan dengan <em>F</em> = <em>pA</em>, dengan <em>A</em> luas piston. Namun, respons kebisingan dan tegangan komponen juga bergantung pada struktur, kondisi pemasangan, temperatur, geometri, serta riwayat beban.</p>
<h4>Contoh &amp; latihan</h4><p>Jika tekanan meningkat dengan gradien maksimum 0,08 MPa/° sudut engkol pada putaran 3000 rpm, maka kecepatan sudut engkol adalah 100&pi; rad/s dan laju setara terhadap waktu sekitar 0,08 &times; (180/&pi;) &times; 100&pi; = 1440 MPa/s. Latihan: ubah 0,05 MPa/° sudut engkol menjadi MPa/rad dan jelaskan mengapa hasil gradien puncak dapat berubah akibat penghalusan data.</p>
<h4>Batas Cakupan</h4><p>Nilai (<em>dp</em>/<em>d&theta;</em>)<sub>maks</sub> bukan ukuran tunggal kebisingan, knock, atau kekuatan lelah. Penilaian kebisingan dan integritas mekanis memerlukan pengukuran serta model yang sesuai; subbab ini tidak menetapkan batas universal yang berlaku bagi semua mesin.</p>
<h4>Keterkaitan</h4><p>Profil pelepasan kalor dan MFB dari subbab A–C membantu menjelaskan fase kenaikan tekanan. Pembahasan ini tidak mencakup analisis sinyal knock dengan DSP, yang termasuk Buku 22.</p>
<h4>Kesalahan umum</h4><p>Mencampur satuan MPa/° dengan MPa/rad, membandingkan data pada putaran berbeda tanpa memperhitungkan konversi terhadap waktu, atau mengaitkan satu nilai gradien secara langsung dengan tingkat kebisingan dan kerusakan tertentu.</p>
</details>

<details>
<summary><h3>E. Aplikasi simulasi profil pelepasan kalor Wiebe sederhana pada satu siklus kerja</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun simulasi sederhana yang menempatkan profil pelepasan kalor Wiebe pada rentang sudut engkol pembakaran dalam satu siklus kerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Membangun profil MFB dan laju pelepasan kalor semu terhadap sudut engkol, lalu memeriksa keterbatasan simulasi yang memakai parameter konstan.</p>
<h4>Poin bahasan</h4><ul><li>Penetapan rentang sudut engkol, parameter Wiebe, dan resolusi langkah simulasi.</li><li>Penghitungan MFB, energi kumulatif, dan laju pelepasan kalor semu pada setiap langkah.</li><li>Pemeriksaan konsistensi satuan, perilaku awal-akhir kurva, serta interpretasi hasil sebagai model ilustratif.</li></ul>
<h4>Definisi &amp; notasi</h4><p>Dalam simulasi ini, <em>Q</em><sub>tot</sub> adalah energi pelepasan kalor semu bersih yang dialokasikan pada pembakaran, sedangkan <em>Q</em>(<em>&theta;</em>) = <em>Q</em><sub>tot</sub><em>x</em><sub>b</sub>(<em>&theta;</em>). Profil laju semu diperoleh dari <em>dQ</em>/<em>d&theta;</em> = <em>Q</em><sub>tot</sub>(<em>dx</em><sub>b</sub>/<em>d&theta;</em>). Besaran ini merupakan masukan model ilustratif dan bukan pengukuran langsung energi kimia yang dilepas.</p>
<h4>Rumus &amp; prosedur</h4><p>Pilih parameter Wiebe, tetapkan <em>Q</em><sub>tot</sub> dan langkah sudut engkol, misalnya 1°; hitung <em>x</em><sub>b</sub> pada setiap sudut dari persamaan subbab B; lalu hitung <em>Q</em> kumulatif dan beda berhingga <em>dQ</em>/<em>d&theta;</em>. Untuk gambaran satu siklus empat langkah, tempatkan pembakaran di sekitar TMA akhir kompresi hingga langkah ekspansi, sementara bagian sudut lainnya tidak diberi pelepasan kalor Wiebe. Nilai tekanan siklus tidak otomatis diperoleh dari profil tersebut; diperlukan model termodinamika dan perpindahan kalor tambahan untuk menghitungnya (Heywood, 2018).</p>
<h4>Contoh &amp; latihan</h4><p>Gunakan siklus uji <em>Q</em><sub>tot</sub> = 1,25 kJ, <em>a</em> = 5,0, <em>m</em> = 2, <em>&theta;</em><sub>0</sub> = −12° dan &Delta;<em>&theta;</em> = 45°. Pada 15° setelah awal pembakaran (rasio 15/45 = 1/3), <em>x</em><sub>b</sub> = 1 − exp[−5,0(1/3)<sup>3</sup>] &asymp; 0,169, sehingga energi kumulatifnya sekitar 0,211 kJ. Latihan: hitung energi kumulatif pada 30° setelah awal pembakaran (rasio 2/3) dan estimasikan laju rata-rata pelepasan kalor di antara 15° dan 30° dalam kJ/° sudut engkol.</p>
<h4>Batas Cakupan</h4><p>Simulasi ini tidak memprediksi perambatan nyala, perpindahan kalor dinding, emisi, knock, atau tekanan silinder secara mandiri. Nilai <em>Q</em><sub>tot</sub> dan parameter Wiebe harus diperlakukan sebagai masukan yang ditetapkan atau dicocokkan dari data, bukan sebagai keluaran universal mesin.</p>
<h4>Keterkaitan</h4><p>Simulasi menggabungkan fungsi Wiebe pada subbab B, penanda CA pada subbab C, dan hubungan tekanan-pelepasankalor pada subbab A. Profil yang dihasilkan dapat menjadi masukan untuk pembahasan performa pada Buku 17, tetapi tidak menggantikan perhitungan performa mesin tersebut.</p>
<h4>Kesalahan umum</h4><p>Menerapkan fungsi Wiebe di luar rentang pembakaran tanpa aturan batas, mencampur kJ dengan J saat menghitung turunan, atau menyebut profil pelepasan kalor simulasi sebagai hasil pengukuran tekanan silinder.</p>
</details>
</details>

<details>
<summary><h2>Bab 9: Variasi Siklus-ke-Siklus dan Stabilitas Pembakaran Campuran Miskin</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas variasi IMEP antarsiklus dan hubungannya dengan pembentukan nyala awal pada operasi campuran miskin. Fokusnya adalah pengukuran kestabilan, karakteristik batas nyala miskin, dan pilihan stabilisasi dengan mempertimbangkan emisi NOx serta kejadian salah nyala.</p>

  <details>
  <summary><h3>A. Definisi koefisien variasi IMEP (COV<sub>IMEP</sub>) dan batas kebolehterimaan berkendara</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan cara menghitung variasi IMEP antarsiklus dan menjelaskan mengapa batas yang layak harus ditentukan menurut kondisi operasi dan sasaran kendaraan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menghitung COV<sub>IMEP</sub> dari data siklus berulang, menafsirkan nilainya sebagai ukuran sebaran kerja indikasi, dan membedakan pedoman rekayasa dari batas penerimaan universal.</p>
  <h4>Poin bahasan</h4><ul><li>IMEP setiap siklus ditentukan dari kerja indikasi selama satu siklus dibagi volume langkah; perhitungan perlu memakai definisi dan jendela akuisisi yang konsisten.</li><li>COV<sub>IMEP</sub> menyatakan simpangan baku IMEP relatif terhadap rata-rata IMEP pada sejumlah siklus yang sama.</li><li>Nilai sekitar 3–5% kerap digunakan sebagai kisaran pedoman untuk menilai kestabilan operasi, tetapi penerimaan berkendara bergantung pada titik operasi, strategi kendali, respons torsi, dan kriteria produsen (Heywood, 2018; Stone, 2012).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk <em>N</em> siklus dengan IMEP ke-<em>i</em> sebesar IMEP<sub>i</sub>, rata-rata sampel adalah IMEP&#772; = (1/<em>N</em>)&Sigma;IMEP<sub>i</sub>, sedangkan simpangan baku sampel adalah <em>s</em> = &radic;[&Sigma;(IMEP<sub>i</sub> &minus; IMEP&#772;)<sup>2</sup>/(<em>N</em>&minus;1)]. COV<sub>IMEP</sub> = 100(<em>s</em>/IMEP&#772;)%; IMEP dan <em>s</em> dapat dinyatakan dalam kPa atau MPa. Bila rata-rata mendekati nol, rasio ini tidak stabil dan tidak layak ditafsirkan sebagai ukuran relatif biasa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rekam tekanan silinder dengan resolusi sudut engkol dan kondisi operasi yang dijaga tetap, hitung IMEP tiap siklus memakai prosedur analisis yang sama, lalu hitung rata-rata, simpangan baku sampel, dan COV<sub>IMEP</sub>. Nyatakan jumlah siklus, laju putaran, beban, dan kondisi campuran bersama hasilnya; perubahan kondisi selama akuisisi dapat mencampurkan variasi antarsiklus dengan perubahan keadaan operasi (Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk 100 siklus dengan IMEP&#772; = 600 kPa dan <em>s</em> = 24 kPa, COV<sub>IMEP</sub> = 100(24/600) = 4,0%. Latihan: jika IMEP&#772; = 750 kPa dan <em>s</em> = 22,5 kPa, hitung COV<sub>IMEP</sub> dan nyatakan apakah hasil berada dalam kisaran pedoman 3–5%; jelaskan mengapa hasil itu belum membuktikan penerimaan berkendara.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas statistik variasi IMEP, bukan penurunan daya rem, BSFC, atau metode lengkap penentuan IMEP, yang dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>COV<sub>IMEP</sub> menjadi ukuran hasil yang dapat dikaitkan dengan variasi pembakaran awal pada Subbab B dan C serta batas nyala miskin pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu nilai COV sebagai batas universal, menghitung simpangan baku dengan definisi sampel yang tidak konsisten, atau membandingkan data yang diambil pada kondisi operasi berbeda.</p>
  </details>

  <details>
  <summary><h3>B. Sumber fisik variasi siklus: fluktuasi kecepatan aliran di busi dan homogenitas lokal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan perubahan aliran dan komposisi campuran di sekitar busi dengan perbedaan perkembangan nyala dari satu siklus ke siklus berikutnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menjelaskan bagaimana gerak gas dan distribusi lokal bahan bakar-udara memengaruhi pembentukan inti nyala serta variasi kerja antarsiklus.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan, arah, dan intensitas turbulensi aliran dekat celah busi dapat berubah antarsiklus akibat gerak muatan di dalam silinder.</li><li>Perbedaan lokal rasio ekuivalensi, temperatur, tekanan, dan kandungan gas sisa mengubah peluang nyala berkembang tanpa padam.</li><li>Variasi kondisi awal nyala dapat berlanjut menjadi perbedaan waktu pembakaran dan tekanan, sehingga berkontribusi terhadap variasi IMEP (Heywood, 2018; Turns &amp; Haworth, 2021).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio ekuivalensi lokal, &phi;, adalah perbandingan rasio bahan bakar-udara setempat terhadap rasio stoikiometri; &phi; &lt; 1 menunjukkan campuran lokal miskin. Kecepatan aliran di sekitar busi dan &phi; lokal merupakan besaran ruang-waktu, bukan nilai rata-rata campuran silinder yang selalu mewakili keadaan tepat di celah busi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan siklus pada kondisi putaran, beban, dan waktu pengapian yang sama dengan mengukur atau memperkirakan variasi keadaan aliran dan campuran dekat busi, lalu hubungkan dengan waktu perkembangan nyala dan IMEP siklus terkait. Pengukuran tekanan silinder dapat menilai respons pembakaran, tetapi tidak dengan sendirinya mengungkap medan aliran lokal; interpretasi memerlukan diagnostik aliran atau model yang sesuai (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada putaran 1.500 min<sup>&minus;1</sup>, satu putaran berlangsung 40 ms; perubahan aliran selama bagian awal pembakaran dapat terjadi dalam rentang waktu yang jauh lebih singkat. Latihan: jelaskan dua mekanisme lokal yang dapat membuat inti nyala berkembang lebih lambat pada satu siklus dibanding siklus berikutnya, meskipun rasio udara-bahan bakar rata-rata silinder tidak berubah.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan model turbulensi tiga dimensi atau merinci desain saluran masuk; pembahasan sistem pembentukan campuran berada dalam batas Buku 15.</p>
  <h4>Keterkaitan</h4><p>Ketidakseragaman aliran dan campuran dekat busi menyediakan landasan fisik untuk memahami perpanjangan pembakaran awal pada Subbab C dan salah nyala pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan campuran rata-rata silinder dengan campuran tepat di celah busi, atau menyimpulkan penyebab variasi hanya dari tekanan silinder tanpa bukti tentang keadaan lokal.</p>
  </details>

  <details>
  <summary><h3>C. Perpanjangan durasi bakar awal (0–10% MFB) sebagai pemicu utama ketidakstabilan</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah mengapa fase pembakaran awal yang memanjang atau sangat berubah antarsiklus dapat meningkatkan ketidakstabilan pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat mendefinisikan interval 0–10% MFB, mengukur durasinya dari data pembakaran, serta menerangkan keterkaitannya dengan pertumbuhan inti nyala dan variasi siklus.</p>
  <h4>Poin bahasan</h4><ul><li>MFB adalah fraksi massa bahan bakar yang telah terbakar; interval 0–10% MFB merepresentasikan tahap awal perkembangan pembakaran.</li><li>Jika inti nyala tumbuh lambat, sedikit perubahan kondisi lokal dapat menghasilkan perubahan durasi awal yang berarti antarsiklus.</li><li>Durasi awal yang memanjang dapat berkaitan dengan keterlambatan pelepasan panas dan meningkatkan peluang pembakaran tidak lengkap atau salah nyala saat campuran mendekati batas stabilitas (Heywood, 2018; Stone, 2012).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CA<sub>0–10</sub> adalah durasi sudut engkol dari saat pembakaran mulai terdeteksi hingga tercapai 10% MFB, dinyatakan dalam derajat sudut engkol (&deg;CA). MFB 0% dan 10% ditentukan dengan metode analisis pelepasan panas yang konsisten; hasilnya bergantung pada definisi awal pembakaran dan pengolahan data.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan sudut engkol untuk 0% dan 10% MFB dari rekaman tekanan dan metode analisis yang digunakan, lalu hitung CA<sub>0–10</sub> = &theta;<sub>10%</sub> &minus; &theta;<sub>0%</sub>. Bandingkan distribusi durasi pada banyak siklus dengan COV<sub>IMEP</sub>, bukan hanya membandingkan satu siklus atau nilai rata-rata; jelaskan asumsi analisis pelepasan panas yang dipakai (Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pembakaran mulai terdeteksi pada 8&deg; sebelum TMA dan 10% MFB tercapai pada 2&deg; sebelum TMA, CA<sub>0–10</sub> = 6&deg;CA. Latihan: hitung CA<sub>0–10</sub> bila kedua titik terjadi masing-masing pada 10&deg; sebelum TMA dan 1&deg; sesudah TMA; tuliskan tanda sudut yang Anda gunakan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan dibatasi pada fase awal pembakaran dan kaitannya dengan kestabilan; analisis pembakaran lengkap, termasuk fase lanjut, tidak dikembangkan sebagai bab termokimia formal.</p>
  <h4>Keterkaitan</h4><p>Durasi awal dipengaruhi kondisi lokal yang dibahas pada Subbab B dan menjadi parameter diagnostik untuk mendekati batas nyala miskin pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan CA<sub>0–10</sub> dengan seluruh durasi pembakaran, mengabaikan definisi titik 0% MFB, atau menganggap hubungan durasi awal dan COV<sub>IMEP</sub> selalu membuktikan sebab tunggal.</p>
  </details>

  <details>
  <summary><h3>D. Karakteristik batas nyala miskin (lean misfire limit) pada mesin port-injection dan GDI</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan faktor yang memengaruhi batas nyala miskin pada pembentukan campuran port-injection dan injeksi langsung bensin tanpa menetapkan satu nilai batas yang berlaku untuk semua mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menjelaskan batas nyala miskin sebagai batas operasi yang bergantung pada rancangan dan kondisi, serta membandingkan pengaruh pembentukan campuran pada port-injection dan GDI.</p>
  <h4>Poin bahasan</h4><ul><li>Pada port-injection, bahan bakar disemprotkan ke saluran masuk; homogenitas muatan di silinder dipengaruhi penguapan, pembasahan permukaan, dan pencampuran sebelum katup masuk.</li><li>GDI menyemprotkan bahan bakar langsung ke silinder; pengaturan waktu dan arah semprotan dapat membentuk campuran berlapis, tetapi distribusi lokal dan interaksi semprotan dengan dinding menjadi faktor penting.</li><li>Batas salah nyala dipengaruhi rasio campuran lokal di sekitar busi, penguapan bahan bakar, beban, putaran, gerak muatan, dan strategi pengapian; hasil port-injection dan GDI tidak dapat dibandingkan hanya dari label sistem injeksi (Heywood, 2018; Bosch, 2022; Pulkrabek, 2014).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Lean misfire limit</em> adalah kondisi operasi paling miskin yang masih memenuhi kriteria kestabilan pembakaran yang ditetapkan dalam pengujian; kriteria dapat mencakup COV<sub>IMEP</sub> dan frekuensi salah nyala. &lambda; menyatakan rasio udara-bahan bakar aktual terhadap rasio stoikiometri; nilai &lambda; yang lebih besar dari satu menunjukkan campuran rata-rata miskin.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk memetakan batas, ubah &lambda; secara bertahap pada putaran, beban, suhu, dan strategi pengapian yang dikendalikan; rekam COV<sub>IMEP</sub>, kejadian salah nyala, dan emisi yang relevan. Nyatakan kriteria penghentian serta kondisi uji, lalu ulangi pada konfigurasi sistem injeksi yang dibandingkan; batas yang diperoleh merupakan hasil untuk konfigurasi dan prosedur tersebut, bukan konstanta bahan bakar atau mesin (Stone, 2012; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada suatu titik uji, perubahan dari &lambda; = 1,50 ke &lambda; = 1,55 dapat menaikkan COV<sub>IMEP</sub> dari 3% menjadi 6%; kedua nilai tersebut tidak menetapkan batas universal karena kriteria dan keadaan uji harus diketahui. Latihan: susun tiga parameter operasi yang harus dijaga tetap sebelum membandingkan batas miskin port-injection dengan GDI.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas rancangan injektor secara rinci, pemilihan angka oktan, atau pemetaan kalibrasi ECU; batas materi pembentukan sistem injeksi mengikuti Buku 15, sedangkan sifat dasar bahan bakar mengikuti Buku 14.</p>
  <h4>Keterkaitan</h4><p>Batas operasi yang dipetakan menghubungkan ukuran statistik pada Subbab A dan durasi awal pada Subbab C dengan keputusan stabilisasi pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap GDI selalu memiliki batas miskin lebih jauh daripada port-injection, atau menyebut satu nilai &lambda; sebagai batas tanpa menyertakan kriteria kestabilan dan kondisi pengujian.</p>
  </details>

  <details>
  <summary><h3>E. Strategi stabilisasi pembakaran awal tanpa melanggar batas emisi NOx dan misfire</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menilai strategi pengendalian pembakaran awal sebagai kompromi antara kestabilan, efisiensi, emisi NOx, dan pencegahan salah nyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mahasiswa dapat menyusun urutan evaluasi strategi stabilisasi yang mengurangi variasi pembakaran awal tanpa menganggap bahwa pengayaan campuran atau pemajuan pengapian selalu merupakan solusi yang dapat diterima.</p>
  <h4>Poin bahasan</h4><ul><li>Perbaikan keseragaman campuran dekat busi dan pengendalian variasi gerak muatan dapat mendukung pertumbuhan inti nyala yang lebih konsisten.</li><li>Penyesuaian waktu pengapian dan komposisi campuran perlu diuji terhadap COV<sub>IMEP</sub>, salah nyala, torsi, dan emisi pada kondisi operasi yang sama.</li><li>Strategi diterima hanya jika memenuhi batas emisi NOx dan sasaran kestabilan yang ditentukan; pengayaan atau perubahan pengapian dapat memperbaiki satu indikator sambil memperburuk indikator lain (Heywood, 2018; Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Stabilisasi pembakaran awal adalah perubahan pengaturan atau kondisi operasi yang memperbaiki keterulangan perkembangan nyala, dinilai melalui besaran seperti CA<sub>0–10</sub>, COV<sub>IMEP</sub>, dan frekuensi salah nyala. Batas emisi NOx adalah nilai kepatuhan yang berlaku bagi aplikasi dan prosedur uji terkait, bukan angka yang dapat ditetapkan tanpa konteks regulasi atau spesifikasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan titik operasi dan batas penerimaan sebelum pengujian; ubah satu parameter pada satu waktu, lalu ukur COV<sub>IMEP</sub>, CA<sub>0–10</sub>, salah nyala, NOx, dan torsi. Pilih pengaturan hanya dari kombinasi yang memenuhi seluruh batas yang ditetapkan, kemudian verifikasi pada titik operasi lain yang relevan; jangan menyimpulkan kepatuhan emisi dari kestabilan tekanan silinder saja (Heywood, 2018; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 2.000 min<sup>&minus;1</sup>, dua kalibrasi menghasilkan COV<sub>IMEP</sub> masing-masing 4% dan 2%; jika kalibrasi kedua melampaui batas NOx yang ditetapkan, kalibrasi itu tidak memenuhi sasaran gabungan. Latihan: buat tabel keputusan dengan kolom COV<sub>IMEP</sub>, salah nyala, NOx, dan torsi, lalu tentukan data tambahan yang diperlukan sebelum memilih kalibrasi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan peta kalibrasi siap pakai, ambang emisi regulatif tertentu, atau algoritme ECU; pemrosesan sinyal knock dan kendali ECU berada di luar batas Buku 22.</p>
  <h4>Keterkaitan</h4><p>Strategi stabilisasi memakai COV<sub>IMEP</sub> dari Subbab A, mempertimbangkan mekanisme lokal pada Subbab B dan C, serta menjaga jarak operasi dari batas salah nyala yang dipetakan pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengoptimalkan hanya COV<sub>IMEP</sub>, menganggap salah nyala dapat diwakili sepenuhnya oleh satu nilai rata-rata, atau mengabaikan pengukuran NOx dan torsi saat memilih pengaturan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Mekanisme Knocking (Detonasi) dan Kinetika Autoignisi End-Gas</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas knocking pada mesin penyalaan-busi sebagai autoignisi gas ujung yang belum dijangkau muka nyala, serta respons akustik silinder yang menyertainya. Pembahasan kinetika dan estimasi waktu autoignisi dibatasi pada model konseptual dan integral Livengood–Wu, bukan perancangan sistem kendali elektronik.</p>

  <details>
  <summary><h3>A. Perbedaan pembakaran normal dengan autoignisi spontan end-gas sebelum muka nyala tiba</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan perambatan muka nyala normal dari pelepasan energi lokal akibat autoignisi end-gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana end-gas dapat menyala spontan akibat riwayat tekanan dan suhu sebelum muka nyala hasil pengapian mencapai wilayah tersebut.</p>
  <h4>Poin bahasan</h4><ul><li>Pada pembakaran normal mesin penyalaan-busi, inti nyala berkembang dari busi dan muka nyala merambat melalui campuran yang belum terbakar.</li><li>End-gas adalah campuran belum terbakar yang berada di depan muka nyala; pemampatan dan pemanasan selama pembakaran menaikkan tekanan serta suhunya.</li><li>Jika reaksi kimia end-gas mencapai kondisi autoignisi sebelum muka nyala tiba, pelepasan energi yang cepat menimbulkan osilasi tekanan yang dikenal sebagai knocking.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>End-gas</em> berarti muatan belum terbakar di depan muka nyala. <em>Autoignisi</em> adalah penyalaan tanpa kedatangan muka nyala. Knocking adalah respons tekanan berfrekuensi tinggi yang dapat menyertai autoignisi end-gas; istilah ini tidak berarti seluruh pembakaran di dalam silinder berlangsung serentak. Simbol <em>p</em> menyatakan tekanan dalam pascal (Pa), <em>T</em> suhu dalam kelvin (K), dan <em>t</em> waktu dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun riwayat tekanan dan suhu lokal end-gas terhadap waktu atau sudut engkol. Bandingkan waktu yang diperlukan muka nyala untuk mencapai wilayah itu dengan waktu tunda autoignisi pada riwayat tersebut. Autoignisi mungkin terjadi bila end-gas tetap belum terbakar sampai kondisi kimianya memenuhi kriteria penyalaan; kondisi tersebut tidak ditentukan oleh tekanan puncak saja, melainkan oleh gabungan tekanan, suhu, komposisi, dan waktu (Heywood, 2018; Stone, 2012; Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan jarak muka nyala ke suatu kantong end-gas adalah 0,030 m dan kecepatan rambat muka nyala rata-rata setempat diasumsikan 20 m/s. Perkiraan waktu tempuhnya 0,030 m ÷ 20 m/s = 0,0015 s atau 1,5 ms. Latihan: jika estimasi waktu tunda autoignisi pada riwayat termodinamik kantong itu 1,2 ms, jelaskan apakah autoignisi sebelum kedatangan muka nyala mungkin terjadi dan sebutkan dua asumsi yang membatasi perbandingan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas pembakaran detonatif sebagai gelombang detonasi stabil, pemodelan turbulensi rinci, ataupun karakteristik angka oktana dan metode pengukurannya yang dibahas pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>Konsep end-gas menjadi dasar pembahasan gelombang akustik pada Subbab B dan kriteria waktu autoignisi pada Subbab C. Perkembangan muka nyala dan sistem pengumpanan campuran terkait dengan Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan knocking dengan seluruh campuran terbakar serentak, atau menganggap setiap kenaikan tekanan pembakaran sebagai knocking. Pembakaran normal juga menaikkan tekanan, tetapi tidak dengan sendirinya menghasilkan osilasi tekanan khas akibat autoignisi end-gas.</p>
  </details>

  <details>
  <summary><h3>B. Gelombang kejut akustik silinder dan frekuensi resonansi mode tangensial/radial (Draper)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan bagaimana eksitasi tekanan akibat knocking membentuk osilasi akustik di ruang bakar dan bagaimana frekuensi modal dapat diperkirakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan autoignisi end-gas dengan gelombang tekanan di ruang bakar serta memperkirakan orde frekuensi mode akustik silinder.</p>
  <h4>Poin bahasan</h4><ul><li>Pelepasan energi yang cepat dapat mengeksitasi osilasi tekanan akustik; gelombang ini merambat dan terpantul di dalam ruang bakar.</li><li>Mode tangensial memiliki variasi tekanan mengelilingi keliling silinder, sedangkan mode radial memiliki variasi terhadap jarak dari sumbu silinder.</li><li>Frekuensi aktual dipengaruhi geometri ruang bakar, suhu gas, bentuk batas, dan kondisi operasi; pendekatan silinder ideal hanya memberi taksiran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>a</em> adalah kecepatan bunyi dalam gas (m/s), <em>B</em> diameter silinder (m), <em>R</em> jari-jari silinder (m), dan <em>f</em> frekuensi (Hz). <em>J</em><sub>m</sub> adalah fungsi Bessel jenis pertama berorde <em>m</em>; <em>α</em><sub>mn</sub> menandai akar yang sesuai untuk kondisi batas radial. Mode tangensial pertama pada pendekatan silinder ideal memiliki frekuensi sekitar <em>f</em> ≈ <em>a</em>/(π<em>B</em>), bentuk pendekatan yang sering dikaitkan dengan analisis Draper.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan ruang silinder, frekuensi mode dapat ditulis <em>f</em><sub>mn</sub> ≈ (<em>a</em>/2π)(<em>α</em><sub>mn</sub>/<em>R</em>), dengan nilai akar ditentukan oleh jenis mode dan kondisi batas. Untuk mode tangensial pertama, pendekatan <em>f</em> ≈ <em>a</em>/(π<em>B</em>) dapat digunakan. Tentukan dimensi ruang bakar dan estimasi kecepatan bunyi pada suhu gas yang relevan, lalu gunakan hasil sebagai orde frekuensi, bukan sebagai prediksi persis. Karena geometri ruang bakar mesin nyata tidak berbentuk silinder seragam, pengukuran dan model yang lebih rinci dapat memberi hasil berbeda (Heywood, 2018; Stone, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk diameter silinder 0,086 m dan kecepatan bunyi gas 900 m/s, pendekatan mode tangensial pertama memberi <em>f</em> ≈ 900/(π × 0,086) ≈ 3,33 × 10<sup>3</sup> Hz. Latihan: hitung frekuensi pendekatan jika kecepatan bunyi menjadi 800 m/s dengan diameter yang sama, lalu jelaskan mengapa perubahan suhu gas dapat menggeser frekuensi tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan ini tidak menggantikan pemodelan akustik ruang bakar nyata, pengukuran transduser tekanan, atau pemrosesan sinyal digital untuk deteksi knock yang dibahas pada Buku 22.</p>
  <h4>Keterkaitan</h4><p>Frekuensi modal membantu menafsirkan osilasi tekanan akibat autoignisi yang dibahas pada Subbab A dan menjadi latar fisik bagi pembahasan dampak mekanis pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap frekuensi hasil rumus silinder ideal sebagai nilai tetap bagi semua mesin, atau menyamakan gelombang tekanan akustik dengan gelombang kejut kuat tanpa mempertimbangkan amplitudo dan kondisi lokal.</p>
  </details>

  <details>
  <summary><h3>C. Integral Livengood-Wu untuk prediksi waktu autoignisi end-gas terhadap riwayat P-T</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyajikan integral Livengood–Wu sebagai model akumulasi waktu tunda penyalaan sepanjang riwayat tekanan dan suhu end-gas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan riwayat tekanan-suhu untuk menaksir kapan end-gas mencapai kondisi autoignisi menurut pendekatan akumulasi waktu tunda.</p>
  <h4>Poin bahasan</h4><ul><li>Waktu tunda autoignisi berubah mengikuti tekanan, suhu, komposisi, dan kondisi campuran.</li><li>Integral Livengood–Wu menjumlahkan kontribusi reaksi selama riwayat kondisi end-gas berlangsung.</li><li>Kriteria integral sama dengan satu merupakan pendekatan prediktif, bukan hukum universal yang menjamin saat penyalaan secara tepat.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>τ</em>(<em>p</em>, <em>T</em>, komposisi) adalah waktu tunda autoignisi pada kondisi sesaat (s). <em>t</em> adalah waktu (s), dan <em>I</em> adalah integral tanpa dimensi. <em>P</em> dan <em>T</em> masing-masing menyatakan tekanan (Pa) dan suhu (K) end-gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integral Livengood–Wu ditulis <em>I</em>(<em>t</em>) = ∫<sub>0</sub><sup>t</sup> d<em>t</em>/<em>τ</em>(<em>P</em>(<em>t</em>), <em>T</em>(<em>t</em>), komposisi). Autoignisi diperkirakan saat <em>I</em> mencapai 1. Prosedurnya: tentukan riwayat <em>P</em> dan <em>T</em> end-gas, peroleh <em>τ</em> dari korelasi atau data yang sesuai bagi bahan bakar dan campuran, lalu integrasikan sepanjang waktu. Validitas hasil bergantung pada kualitas model waktu tunda dan asumsi bahwa akumulasi dapat direpresentasikan oleh integral tersebut (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sepanjang interval 0,40 ms waktu tunda dianggap konstan sebesar 2,0 ms, kontribusi integralnya adalah 0,40/2,0 = 0,20. Jika kondisi tersebut bertahan selama 0,60 ms berikutnya dengan waktu tunda 1,0 ms, kontribusi tambahannya 0,60/1,0 = 0,60; total <em>I</em> = 0,80, sehingga kriteria belum tercapai. Latihan: hitung kontribusi integral untuk interval 0,25 ms dengan waktu tunda 0,50 ms, lalu tentukan nilai integral awal yang diperlukan agar jumlahnya mencapai satu.</p>
  <h4>Batas Cakupan</h4><p>Contoh ini mengasumsikan waktu tunda seragam pada tiap interval dan tidak mencakup kopling rinci antara kimia, turbulensi, perpindahan kalor, serta perubahan komposisi lokal.</p>
  <h4>Keterkaitan</h4><p>Integral ini menghubungkan perbedaan pembakaran normal dan autoignisi pada Subbab A dengan kinetika suhu rendah pada Subbab D. Dampak pada kinerja poros dan konsumsi bahan bakar berada di luar cakupan bab ini dan dibahas pada Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu tunda pada satu kondisi tetap untuk seluruh siklus, atau menganggap <em>I</em> = 1 sebagai kepastian eksperimental tanpa mempertimbangkan ketidakpastian model dan kondisi lokal end-gas.</p>
  </details>

  <details>
  <summary><h3>D. Kinetika reaksi suhu rendah (NTC region) sebagai pemicu radikal peroksida awal</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan peran jalur kimia suhu rendah dan wilayah NTC dalam pembentukan spesies reaktif yang dapat memengaruhi waktu tunda autoignisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan secara konseptual bagaimana reaksi suhu rendah membentuk radikal peroksida dan mengapa respons waktu tunda terhadap suhu tidak selalu monoton.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam oksidasi hidrokarbon suhu rendah, penambahan oksigen pada radikal alkil dapat membentuk radikal peroksi (RO<sub>2</sub>), yang selanjutnya mengalami jalur reaksi menuju spesies hidroperoksida dan radikal lain.</li><li>Pada rentang suhu tertentu, kenaikan suhu dapat mengubah persaingan jalur reaksi dan menghasilkan wilayah koefisien suhu negatif (NTC), yaitu respons laju atau waktu tunda yang tidak mengikuti kecenderungan sederhana.</li><li>Jalur dan besarnya efek bergantung pada struktur bahan bakar, tekanan, suhu, serta komposisi; penjelasan ini tidak menetapkan satu mekanisme universal untuk semua bahan bakar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>NTC adalah singkatan dari <em>negative temperature coefficient</em>, yakni rentang kondisi ketika respons oksidasi terhadap kenaikan suhu dapat berlawanan dengan kecenderungan yang lebih sederhana. RO<sub>2</sub> menyatakan radikal peroksi organik dan QOOH lazim digunakan untuk menyatakan radikal hidroperoksi hasil penataan ulang radikal peroksi. Simbol X· menunjukkan spesies radikal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kerangka kinetika, laju perubahan konsentrasi spesies dapat ditulis secara umum sebagai d[X]/d<em>t</em> = laju pembentukan − laju konsumsi, dengan [X] dalam mol/m³. Analisis mekanistik memerlukan jaringan reaksi serta konstanta laju yang sesuai dengan bahan bakar dan kondisi. Pada tingkat bab ini, gunakan data waktu tunda atau mekanisme tervalidasi untuk menjelaskan perubahan <em>τ</em>; jangan menurunkan prediksi kuantitatif hanya dari label NTC (Turns &amp; Haworth, 2021; Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan waktu tunda terukur pada tekanan dan komposisi tetap adalah 8 ms pada 650 K dan 10 ms pada 700 K. Kenaikan suhu 50 K diikuti kenaikan waktu tunda 2 ms pada pasangan data tersebut, suatu kecenderungan yang konsisten dengan perilaku NTC dalam rentang itu, tetapi belum cukup untuk menetapkan mekanismenya. Latihan: sebutkan tiga parameter lain yang harus dijaga atau dilaporkan sebelum membandingkan dua pengukuran waktu tunda.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini bukan uraian termokimia formal atau mekanisme reaksi lengkap; metode termokimia berada pada Buku 69. Pengukuran mutu penyalaan dan angka cetana pada bahan bakar diesel, termasuk ruang lingkup ASTM D613, tidak digunakan sebagai pengganti karakterisasi autoignisi end-gas mesin penyalaan-busi.</p>
  <h4>Keterkaitan</h4><p>Ketergantungan waktu tunda terhadap keadaan kimia menjadi masukan penting bagi integral Livengood–Wu pada Subbab C dan membantu menerangkan mengapa prediksi autoignisi memerlukan riwayat suhu serta tekanan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap NTC sebagai sifat tetap satu bahan bakar pada semua kondisi, atau menyamakan pembentukan radikal peroksi dengan terjadinya autoignisi seketika.</p>
  </details>

  <details>
  <summary><h3>E. Dampak termal dan mekanis knocking berat: erosi puncak piston dan kenaikan transfer kalor</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan knocking berat atau berulang dengan beban termal dan mekanis pada komponen ruang bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengidentifikasi jalur kerusakan yang dapat ditimbulkan knocking berat dan membedakannya dari kenaikan tekanan pembakaran normal.</p>
  <h4>Poin bahasan</h4><ul><li>Osilasi tekanan beramplitudo tinggi dapat menambah beban dinamis pada piston, kepala silinder, dan komponen terkait.</li><li>Pemanasan lokal dan aliran gas yang intensif dapat menaikkan transfer kalor ke dinding ruang bakar; kondisi berulang dapat berkontribusi pada kerusakan termal.</li><li>Erosi atau kerusakan permukaan puncak piston dapat terjadi pada kondisi berat, tetapi bentuk kerusakan bergantung pada intensitas, durasi, desain, dan kondisi operasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Transfer kalor adalah laju energi termal yang berpindah ke permukaan, dinyatakan dalam watt (W). Tekanan osilasi adalah komponen tekanan yang berfluktuasi di sekitar tekanan rata-rata lokal. Erosi puncak piston merujuk pada kehilangan atau kerusakan material di permukaan atas piston.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara konseptual, laju transfer kalor konvektif dapat ditulis q̇ = <em>hA</em>(<em>T</em><sub>g</sub> − <em>T</em><sub>w</sub>), dengan q̇ dalam W, <em>h</em> koefisien perpindahan kalor dalam W/(m²·K), <em>A</em> luas dalam m², serta <em>T</em><sub>g</sub> dan <em>T</em><sub>w</sub> suhu gas dan dinding dalam K. Persamaan ini tidak secara langsung memodelkan dampak knock; evaluasi memerlukan data tekanan, temperatur, material, dan inspeksi komponen. Knocking berat berulang perlu diperlakukan sebagai kondisi berpotensi merusak (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi perpindahan kalor, ambil <em>h</em> = 500 W/(m²·K), <em>A</em> = 0,010 m², dan beda suhu 200 K. Persamaan sederhana memberi q̇ = 500 × 0,010 × 200 = 1 000 W. Nilai ini bukan pengukuran efek knocking. Latihan: jika beda suhu menjadi 250 K sementara parameter lain tetap, hitung q̇ dan jelaskan satu keterbatasan penggunaan model tersebut untuk ruang bakar.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menetapkan batas ketahanan material, kriteria umur lelah, ataupun prosedur inspeksi pabrikan. Dampak knocking terhadap IMEP, daya rem, dan BSFC dibahas pada Buku 17.</p>
  <h4>Keterkaitan</h4><p>Dampak kerusakan berkaitan dengan intensitas osilasi akustik pada Subbab B dan menjadi alasan penting untuk membatasi kondisi operasi yang memicu autoignisi end-gas.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu gejala permukaan piston selalu membuktikan knocking, atau menggunakan persamaan perpindahan kalor sederhana sebagai model lengkap kerusakan termal dan mekanis.</p>
  </details>

  <details>
  <summary><h3>F. Batas analisis knock pada buku ini versus kontrol knock elektronik detail (Buku 22)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas antara pemahaman fisika-knock dalam buku ini dan perancangan deteksi serta kendali elektronik yang dibahas pada Buku 22.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan keluaran analisis yang dapat diharapkan dari bab ini dan topik yang harus dirujuk ke pembahasan ECU serta pemrosesan sinyal knock.</p>
  <h4>Poin bahasan</h4><ul><li>Buku ini mengulas penyebab autoignisi end-gas, akustik ruang bakar, perkiraan waktu autoignisi, dan dampak knocking.</li><li>Analisis fisik dapat membantu menafsirkan tekanan dan kecenderungan operasi, tetapi tidak dengan sendirinya menyediakan algoritme deteksi robust untuk seluruh kondisi mesin.</li><li>Pemilihan sensor, pengolahan sinyal, strategi pengaturan waktu pengapian, ambang keputusan, dan integrasi ECU berada pada Buku 22.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>ECU adalah unit kendali elektronik mesin. Sinyal knock adalah sinyal sensor yang dapat memuat respons getaran mesin akibat pembakaran abnormal maupun gangguan lain. DSP adalah pemrosesan sinyal digital; istilah ini merujuk pada pengolahan sinyal, bukan mekanisme kimia autoignisi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam lingkup bab ini, urutan analisis adalah: identifikasi kondisi end-gas, susun riwayat tekanan-suhu, perkirakan akumulasi waktu tunda, lalu tafsirkan kemungkinan eksitasi akustik dan konsekuensinya. Tidak diberikan prosedur kalibrasi ambang sensor atau algoritme DSP. Praktik pengujian dan standar yang disebut dalam daftar sumber, seperti SAE J548/J549, tidak menggantikan kebutuhan memeriksa ruang lingkup dan edisi dokumen sebelum menerapkannya pada kasus tertentu (Bosch, 2022; SAE J548/J549, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh keluaran bab ini dapat berupa taksiran frekuensi modal sekitar 3,3 kHz untuk kondisi geometri dan suhu yang ditentukan, disertai peringatan bahwa frekuensi tersebut bukan setelan filter ECU. Latihan: buat daftar tiga besaran fisik yang dapat dianalisis dalam bab ini dan tiga keputusan implementasi yang harus dirujuk ke Buku 22.</p>
  <h4>Batas Cakupan</h4><p>Tidak dibahas rancangan rangkaian sensor, penempatan sensor, filter digital, penetapan ambang, strategi koreksi waktu pengapian, maupun kode kendali ECU. Detail tersebut secara khusus menjadi cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Bab ini menyediakan dasar fisika untuk memahami fenomena yang mungkin dideteksi sistem kendali. Buku 22 melanjutkan pembahasan ke pengukuran, klasifikasi sinyal, dan respons kendali elektronik.</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak sinyal sensor sebagai bukti tunggal knocking tanpa menilai sumber gangguan dan kondisi mesin, atau menganggap model fisik sederhana dalam bab ini cukup untuk mengkalibrasi ECU.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Kebutuhan Oktan Mesin, Pre-Ignition, dan Deteksi Tekanan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas kebutuhan oktan mesin sebagai batas operasi terhadap knocking, termasuk perubahan akibat deposit dan retard pengapian. Bab ini juga membedakan pre-ignition dari knocking serta menjelaskan cara sensor tekanan silinder dan akselerometer blok membantu memverifikasi kejadian pembakaran abnormal (Heywood, 2018; Stone, 2012; Bosch, 2022).</p>

  <details>
  <summary><h3>A. Konsep Octane Requirement (OR) dan Octane Requirement Increase (ORI) akibat deposit</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah kebutuhan ketahanan bahan bakar terhadap knocking pada kondisi operasi mesin tertentu dan pergeserannya setelah deposit terbentuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan OR sebagai kebutuhan oktan mesin pada kondisi operasi yang ditetapkan, serta ORI sebagai kenaikan kebutuhan tersebut yang berkaitan dengan deposit di ruang bakar.</p>
  <h4>Poin bahasan</h4><ul><li>OR bukan satu angka universal untuk semua mesin: nilainya bergantung pada rancangan mesin dan kondisi operasi, seperti beban, putaran, temperatur, serta pengaturan pengapian.</li><li>Deposit dapat mengubah kondisi termal dan volume efektif ruang bakar; permukaan deposit yang panas juga dapat memengaruhi kecenderungan pembakaran abnormal.</li><li>ORI menyatakan perubahan kebutuhan oktan relatif terhadap kondisi acuan yang ditentukan, bukan perubahan angka oktan bahan bakar itu sendiri (Heywood, 2018; Stone, 2012).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>OR</strong> (octane requirement) adalah tingkat ketahanan knocking yang diperlukan bahan bakar agar mesin memenuhi kriteria knock pada kondisi uji tertentu. <strong>ORI</strong> (octane requirement increase) adalah selisih kebutuhan oktan antara kondisi setelah deposit terbentuk dan kondisi acuan, dinyatakan pada prosedur serta kondisi operasi yang sebanding.</p>
  <h4>Rumus &amp; prosedur</h4><p>Secara konseptual, <strong>ORI = OR<sub>deposit</sub> − OR<sub>acuan</sub></strong>. Perbandingan hanya bermakna jika mesin, kondisi operasi, kriteria knock, dan metode penilaian dijaga konsisten. Jangan menyamakan ORI dengan kenaikan temperatur, tekanan, atau angka oktan bahan bakar; besarnya harus ditentukan melalui pengujian yang sesuai (Heywood, 2018; Stone, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan kebutuhan ekuivalen oktan pada kondisi acuan terukur 95,0, sedangkan setelah pengujian deposit terukur 97,0 pada skala dan prosedur yang sama. Maka ORI = 97,0 − 95,0 = 2,0 angka oktan. Latihan: jika OR acuan 92,5 dan OR setelah deposit 94,0, hitung ORI dan sebutkan dua kondisi uji yang harus dibuat sebanding.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan metode penentuan RON atau MON maupun kimia pembentukan deposit secara terperinci; bahasan sifat dasar bahan bakar ditempatkan pada Buku 14.</p>
  <h4>Keterkaitan</h4><p>OR dan ORI menjadi konteks untuk memahami batas pengapian terhadap knock pada subbab B dan pengaruh titik panas terhadap pre-ignition pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kebutuhan oktan sebagai sifat tetap mesin tanpa memperhatikan kondisi operasi, atau menyimpulkan bahwa setiap deposit selalu menaikkan OR dengan jumlah yang sama.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan waktu pengapian terhadap batas knock (KBL) dan kerugian torsi akibat retard</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah batas waktu pengapian yang masih memenuhi kriteria knock serta konsekuensi torsi saat pengapian dimundurkan dari batas tersebut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan waktu pengapian dengan kecenderungan knock, makna knock-limited timing, dan cara menghitung perubahan torsi dari data pengukuran.</p>
  <h4>Poin bahasan</h4><ul><li>Pemajuan pengapian umumnya menaikkan tekanan dan temperatur gas akhir sebelum pembakaran selesai, sehingga pada kondisi tertentu kecenderungan knock meningkat.</li><li><strong>KBL</strong> (knock boundary limit, batas knock) adalah batas pengapian yang ditentukan oleh kriteria knock dan kondisi pengujian; batas ini bukan sudut tetap yang berlaku pada semua putaran dan beban.</li><li>Retard dapat mengurangi kecenderungan knock, tetapi pengapian yang lebih lambat dari pengaturan torsi optimum dapat menurunkan torsi poros pada kondisi yang sama (Heywood, 2018; Pulkrabek, 2014).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>θ<sub>ig</sub></strong> menyatakan waktu pengapian dalam derajat sudut engkol relatif terhadap titik mati atas (TMA); nilai sebelum TMA lazim ditulis sebagai derajat sebelum TMA. <strong>Retard</strong> berarti menggeser pengapian ke arah lebih lambat. KBL ialah batas pengapian yang masih memenuhi kriteria knock yang telah ditetapkan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Kerugian torsi relatif dapat dihitung dari data uji dengan <strong>ΔT = T<sub>acuan</sub> − T<sub>retard</sub></strong> dan <strong>kerugian torsi (%) = 100 × ΔT/T<sub>acuan</sub></strong>. Uji dilakukan pada kondisi yang sama, termasuk putaran, beban, temperatur, dan bahan bakar; ubah waktu pengapian secara terkendali, lalu catat torsi serta indikator knock untuk setiap titik. Persamaan tersebut menghitung selisih hasil ukur, bukan memprediksi torsi hanya dari besar sudut retard (Heywood, 2018; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada putaran dan beban tetap, torsi acuan 200 N·m dan torsi setelah retard 190 N·m. Maka ΔT = 10 N·m dan kerugian torsi = 100 × 10/200 = 5%. Latihan: torsi acuan 160 N·m dan torsi setelah retard 152 N·m; hitung kerugian torsi dalam N·m dan persen.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas strategi kendali knock berbasis ECU atau pemrosesan sinyal digital; topik tersebut berada pada Buku 22. Pembahasan kerja siklus ideal juga berada pada Buku 13.</p>
  <h4>Keterkaitan</h4><p>KBL berkaitan dengan OR pada subbab A dan membantu membedakan knocking dari pre-ignition, yang dapat terjadi sebelum percikan busi pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap retard selalu memperbaiki semua bentuk pembakaran abnormal, atau menganggap kerugian torsi berbanding lurus dengan derajat retard tanpa data pengujian.</p>
  </details>

  <details>
  <summary><h3>C. Fenomena pre-ignition oleh titik panas ruang bakar dan risiko megaknock / LSPI</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah penyalaan campuran sebelum percikan busi akibat sumber panas lokal dan kemungkinan berkembangnya tekanan pembakaran yang merusak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pre-ignition dari pembakaran normal dan knocking, serta mengenali kondisi yang dapat membuat pre-ignition berbahaya.</p>
  <h4>Poin bahasan</h4><ul><li>Pre-ignition terjadi saat campuran menyala sebelum percikan busi yang dijadwalkan; sumber penyalaan dapat berupa titik panas di ruang bakar, misalnya deposit panas atau komponen yang terlalu panas.</li><li>Penyalaan dini dapat menaikkan tekanan ketika piston masih bergerak menuju TMA, meningkatkan beban termal dan mekanis.</li><li>LSPI (low-speed pre-ignition) adalah pre-ignition pada mesin tertentu, terutama mesin bensin injeksi langsung berturbo pada putaran rendah dan beban tinggi; kejadian ini dapat diikuti lonjakan tekanan ekstrem atau megaknock dan berisiko merusak mesin (Heywood, 2018; Stone, 2012; Turns &amp; Haworth, 2021).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Pre-ignition</strong> adalah awal pembakaran sebelum percikan busi yang direncanakan. <strong>LSPI</strong> merujuk pada peristiwa pre-ignition berkecepatan rendah pada kondisi operasi yang rentan. <strong>Megaknock</strong> menggambarkan peristiwa knock dengan intensitas tekanan sangat tinggi; istilah ini bukan sinonim untuk semua kejadian pre-ignition.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada satu rumus sederhana yang dapat memastikan sumber penyalaan dini atau memprediksi megaknock hanya dari sudut pengapian. Verifikasi memerlukan pencatatan tekanan silinder beresolusi waktu yang memadai dan kondisi operasi, kemudian pemeriksaan apakah kenaikan tekanan abnormal mulai sebelum percikan busi. Pengujian harus dilakukan pada fasilitas dan prosedur yang sesuai, bukan dengan sengaja memicu kejadian merusak pada mesin yang tidak dilindungi (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1.500 min<sup>−1</sup>, satu putaran poros engkol berlangsung 40 ms; 1° sudut engkol setara kira-kira 0,111 ms. Jika percikan direncanakan pada 20° sebelum TMA, tentukan durasi waktu dari percikan terjadwal sampai TMA. Jawabannya adalah 20 × 0,111 ms ≈ 2,22 ms. Latihan: jelaskan mengapa tekanan yang mulai naik sebelum percikan mengarahkan diagnosis ke pre-ignition, bukan sekadar knock setelah percikan.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan kimia formal reaksi pembakaran atau seluruh rancangan uji LSPI; termokimia formal berada pada Buku 69. Nilai ambang dan prosedur uji harus merujuk metode yang berlaku dan sumber teknis terkait.</p>
  <h4>Keterkaitan</h4><p>Perbedaan waktu awal pembakaran menjadi dasar diagnosis pada subbab D, sedangkan pengukuran tekanan dan getaran dibahas pada subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menyebut setiap bunyi ketukan sebagai LSPI, atau menganggap pre-ignition dan knocking sebagai peristiwa yang sama hanya karena keduanya dapat menimbulkan tekanan abnormal.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan gejala suara, riwayat tekanan, dan kerusakan antara pre-ignition dan knocking</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah membandingkan petunjuk diagnostik tanpa menjadikan bunyi saja sebagai bukti yang cukup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan urutan waktu tekanan, karakter bunyi, dan pola kerusakan sebagai bukti yang saling melengkapi untuk membedakan pre-ignition dari knocking.</p>
  <h4>Poin bahasan</h4><ul><li>Knocking pada mesin bensin umumnya berupa pembakaran gas akhir yang cepat setelah percikan, disertai osilasi tekanan berfrekuensi tinggi; bunyinya dapat terdengar seperti ketukan logam, tetapi tingkat keterdengarannya bergantung pada mesin dan kondisi.</li><li>Pre-ignition ditandai oleh awal pelepasan panas sebelum percikan yang direncanakan; tekanan dapat meningkat terlalu dini dan menghasilkan beban termal serta mekanis berat.</li><li>Kerusakan berat dapat mencakup erosi atau kerusakan permukaan piston, kerusakan ring, dan kerusakan katup; rupa kerusakan saja tidak selalu menentukan penyebab, sehingga perlu dikaitkan dengan riwayat tekanan dan kondisi operasi (Heywood, 2018; Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Riwayat tekanan</strong> adalah perubahan tekanan silinder terhadap sudut engkol atau waktu. <strong>Osilasi tekanan</strong> ialah fluktuasi cepat yang menumpang pada tekanan pembakaran. <strong>Awal pembakaran</strong> harus dinilai relatif terhadap waktu percikan busi dan sudut engkol, bukan dari bunyi saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur diagnosis: (1) catat sudut percikan dan kondisi operasi; (2) rekam tekanan silinder tersinkron dengan sudut engkol; (3) tentukan apakah kenaikan tekanan abnormal mulai sebelum atau sesudah percikan; (4) periksa osilasi tekanan dan korelasinya dengan bunyi atau getaran; (5) dokumentasikan kerusakan fisik dan riwayat pengujian. Ketukan setelah percikan dengan osilasi tekanan mendukung diagnosis knock; kenaikan tekanan yang mendahului percikan mendukung diagnosis pre-ignition. Keputusan akhir perlu mempertimbangkan kualitas pengukuran dan kemungkinan gangguan lain.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin beroperasi pada 2.400 min<sup>−1</sup>, sehingga satu putaran berlangsung 25 ms dan 1° sudut engkol setara sekitar 0,0694 ms. Jika tekanan abnormal mulai 3° sebelum percikan terjadwal, selisih waktunya sekitar 0,208 ms. Latihan: klasifikasikan petunjuk tersebut dan sebutkan dua pengukuran tambahan yang perlu diperiksa sebelum menyimpulkan penyebab.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak memberikan kriteria ambang universal untuk diagnosis suara atau batas kerusakan; ambang bergantung pada sensor, mesin, dan prosedur pengujian.</p>
  <h4>Keterkaitan</h4><p>Diagnosis berbasis riwayat tekanan memerlukan instrumen pada subbab E; pengolahan sinyal untuk sistem kendali ECU dibahas pada Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Mendiagnosis pre-ignition atau knock hanya dari rekaman audio, serta menyamakan bukti kerusakan pascauji dengan bukti langsung waktu awal pembakaran.</p>
  </details>

  <details>
  <summary><h3>E. Prinsip sensor tekanan silinder piezoelektrik dan akselerometer blok untuk verifikasi knock</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini adalah perbedaan besaran yang diukur sensor tekanan silinder dan akselerometer blok serta cara menggunakannya sebagai bukti pengukuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip transduksi piezoelektrik, fungsi akselerometer blok, dan keterbatasan masing-masing sensor dalam verifikasi knock.</p>
  <h4>Poin bahasan</h4><ul><li>Elemen piezoelektrik menghasilkan muatan listrik ketika menerima perubahan gaya atau tekanan; sensor tekanan silinder yang sesuai mengubah tekanan dinamis menjadi sinyal listrik untuk direkam bersama sudut engkol.</li><li>Akselerometer blok mengukur percepatan getaran struktur mesin, bukan tekanan silinder secara langsung; responsnya dipengaruhi jalur rambat getaran, lokasi pemasangan, dan resonansi struktur.</li><li>Tekanan silinder memberi bukti langsung perubahan tekanan di dalam silinder, sedangkan akselerometer menyediakan petunjuk getaran yang dapat berkorelasi dengan knock. Keduanya memerlukan pemasangan, kalibrasi, dan akuisisi data yang sesuai (Heywood, 2018; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><strong>Sensor piezoelektrik</strong> adalah transduser yang memanfaatkan hubungan antara beban mekanis dan muatan listrik. <strong>p(θ)</strong> menyatakan tekanan silinder terhadap sudut engkol; <strong>a(t)</strong> menyatakan percepatan blok terhadap waktu. Satuan SI yang lazim ialah pascal (Pa) untuk tekanan dan m·s<sup>−2</sup> untuk percepatan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan ideal elemen piezoelektrik dapat ditulis <strong>Q = dF</strong>, dengan Q muatan dalam coulomb, F gaya dalam newton, dan d koefisien piezoelektrik dalam C·N<sup>−1</sup>; sensor tekanan nyata memerlukan kalibrasi untuk menghubungkan keluarannya dengan tekanan. Untuk verifikasi: pasang sensor tekanan yang sesuai pada silinder uji, pasang akselerometer pada blok dengan orientasi terdokumentasi, sinkronkan keduanya dengan sudut engkol, rekam beberapa siklus, lalu bandingkan osilasi tekanan dengan respons getaran pada kondisi operasi yang sama. Akselerometer saja tidak menetapkan tekanan puncak di silinder atau memastikan jenis pembakaran abnormal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kalibrasi tekanan menunjukkan sensitivitas 10 mV·bar<sup>−1</sup>. Sinyal dinamis sebesar 25 mV setara perubahan tekanan terukur 2,5 bar, atau 250 kPa, menurut kalibrasi tersebut. Latihan: jika akselerometer merekam getaran kuat tetapi rekaman tekanan tidak menunjukkan osilasi yang bertepatan, sebutkan dua kemungkinan yang perlu diperiksa sebelum menyatakan telah terjadi knock.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak membahas desain rangkaian pengondisi sinyal, algoritme deteksi knock, atau strategi kendali ECU; topik tersebut berada pada Buku 22. Prinsip sensor dibahas untuk verifikasi pengukuran, bukan sebagai panduan membangun sistem kendali.</p>
  <h4>Keterkaitan</h4><p>Pengukuran tekanan mendukung pembedaan waktu kejadian pada subbab D, sedangkan akselerometer memberi jalur pengamatan getaran yang melengkapi pengukuran tekanan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap amplitudo akselerometer sebagai ukuran tekanan silinder, mengabaikan sinkronisasi sudut engkol, atau menyimpulkan knock dari satu lonjakan sinyal tanpa memeriksa kalibrasi dan gangguan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Dasar Autoignisi dan Bilangan Setana pada Motor CI</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana udara yang dimampatkan dan sifat bahan bakar diesel memungkinkan penyalaan kompresi tanpa busi. Bilangan setana dibahas sebagai ukuran mutu penyalaan dalam kondisi uji tertentu, bukan sebagai ukuran seluruh mutu bahan bakar.</p>

  <details>
  <summary><h3>A. Mekanisme penyalaan kompresi tanpa busi dan syarat suhu udara akhir kompresi</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menautkan pemampatan udara, injeksi bahan bakar, keterlambatan penyalaan, dan awal pembakaran pada motor CI.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan proses yang memungkinkan bahan bakar diesel menyala setelah diinjeksikan ke udara panas bertekanan tinggi, serta menguraikan mengapa suhu akhir kompresi harus memadai untuk kondisi operasi yang sedang dibahas.</p>
  <h4>Poin bahasan</h4><ul><li>Piston memampatkan udara tanpa bahan bakar; tekanan dan suhu udara meningkat selama langkah kompresi.</li><li>Bahan bakar yang diinjeksikan mengalami atomisasi, pemanasan, penguapan, pencampuran lokal dengan udara, lalu reaksi kimia pra-nyala hingga terjadi autoignisi.</li><li>Penyalaan dipengaruhi oleh keadaan udara, sifat bahan bakar, waktu injeksi, dan proses pencampuran; karena itu tidak ada satu suhu ambang universal yang berlaku untuk semua kondisi mesin (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Autoignisi</em> adalah penyalaan akibat reaksi kimia bahan bakar–udara tanpa percikan busi. <em>Keterlambatan penyalaan</em>, τ<sub>id</sub>, adalah selang waktu antara awal injeksi dan awal pelepasan panas akibat pembakaran. T<sub>2</sub> dan p<sub>2</sub> menyatakan suhu dan tekanan udara pada akhir kompresi idealisasi; T<sub>2</sub> dalam kelvin (K), p<sub>2</sub> dalam pascal (Pa), dan τ<sub>id</sub> dalam sekon (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan kompresi isentropik udara dengan rasio kalor jenis konstan, T<sub>2</sub>/T<sub>1</sub> ≈ r<sub>c</sub><sup>γ−1</sup> dan p<sub>2</sub>/p<sub>1</sub> ≈ r<sub>c</sub><sup>γ</sup>, dengan r<sub>c</sub> rasio kompresi dan γ rasio kalor jenis. Hubungan ini merupakan pendekatan siklus, bukan prediksi langsung suhu nyata atau waktu penyalaan; perpindahan panas, kebocoran, putaran, dan kondisi awal mengubah hasilnya (Heywood, 2018; Pulkrabek, 2014). Dalam menjelaskan syarat penyalaan, nyatakan kondisi suhu dan tekanan bersama mutu penyalaan bahan bakar serta waktu yang tersedia sebelum gas bergerak menjauh atau ekspansi menurunkan suhu.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi ideal dengan T<sub>1</sub> = 300 K, r<sub>c</sub> = 16, dan γ = 1,35, diperoleh T<sub>2</sub> ≈ 300 × 16<sup>0,35</sup> ≈ 791,7 K. Nilai ini hanya hasil pendekatan kompresi udara, bukan suhu aktual silinder atau jaminan penyalaan. <strong>Latihan:</strong> Hitung T<sub>2</sub> ideal untuk T<sub>1</sub> = 290 K, r<sub>c</sub> = 18, dan γ = 1,35; jelaskan dua alasan hasil tersebut dapat berbeda dari suhu aktual akhir kompresi.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menjelaskan mekanisme penyalaan CI, bukan perhitungan siklus ideal secara lengkap yang menjadi cakupan Buku 13, uraian sistem injeksi yang menjadi cakupan Buku 15, atau pemodelan termokimia formal Buku 69.</p>
  <h4>Keterkaitan</h4><p>Konsep suhu akhir kompresi menjadi konteks bagi pembahasan CN pada Subbab B; mutu bahan bakar secara luas tetap berada dalam cakupan Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu akhir kompresi hasil model ideal dengan suhu aktual, atau menganggap bahwa satu suhu tertentu selalu menjamin penyalaan tanpa mempertimbangkan tekanan, bahan bakar, pencampuran, dan waktu.</p>
  </details>

  <details>
  <summary><h3>B. Korelasi bilangan setana (Cetane Number, CN) menurut prinsip uji ASTM D613</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menerangkan makna CN melalui prinsip pencocokan keterlambatan penyalaan pada mesin uji standar ASTM D613.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan bagaimana hasil uji mesin standar dikorelasikan dengan bahan bakar rujukan untuk menetapkan bilangan setana, tanpa menyamakan hasil uji tersebut dengan kinerja semua mesin dan semua kondisi.</p>
  <h4>Poin bahasan</h4><ul><li>ASTM D613 menetapkan prosedur pengukuran mutu penyalaan bahan bakar diesel pada mesin uji CFR dengan kondisi operasi dan metode yang ditentukan standar.</li><li>Bilangan setana ditetapkan melalui pencocokan karakteristik keterlambatan penyalaan sampel dengan campuran bahan bakar rujukan primer, yaitu n-heksadekana dan 2,2,4,4,6,8,8-heptametilnonana.</li><li>Nilai CN merupakan indeks empiris dari metode uji tersebut; interpretasi hasil harus merujuk pada edisi standar yang berlaku (ASTM D613, 2023; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan setana, CN, adalah angka hasil metode uji ASTM D613 yang menyatakan mutu penyalaan relatif sampel terhadap bahan bakar rujukan. Dalam skala rujukan primer, n-heksadekana ditetapkan bernilai 100 dan 2,2,4,4,6,8,8-heptametilnonana bernilai 15. CN bukan persentase setana dalam bahan bakar dan tidak sama dengan angka oktan RON.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada prinsipnya, operator membandingkan respons penyalaan sampel dengan respons campuran rujukan di mesin uji sesuai prosedur ASTM D613, lalu menentukan nilai yang cocok melalui metode standar. Jika hanya untuk ilustrasi interpolasi linear di antara dua rujukan, CN ≈ x(100) + (1−x)(15), dengan x fraksi volume n-heksadekana dalam campuran; persamaan ilustratif ini tidak menggantikan prosedur, batas, maupun ketentuan pelaporan ASTM D613 (ASTM D613, 2023).</p>
  <h4>Contoh &amp; latihan</h4><p>Campuran rujukan ilustratif dengan x = 0,40 memberi 0,40 × 100 + 0,60 × 15 = CN 49. Angka ini menunjukkan aritmetika interpolasi sederhana, bukan hasil uji sampel yang sah menurut standar. <strong>Latihan:</strong> Dengan interpolasi ilustratif yang sama, hitung nilai campuran rujukan untuk x = 0,30 dan jelaskan mengapa hasil hitung itu saja tidak cukup untuk melaporkan CN menurut ASTM D613.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas prinsip korelasi uji CN; rincian operasional, persiapan alat, dan pelaporan harus mengikuti teks lengkap ASTM D613 edisi 2023. Sifat bahan bakar lain dan metode pengukurannya termasuk cakupan Buku 14.</p>
  <h4>Keterkaitan</h4><p>CN membantu mengaitkan karakteristik bahan bakar dengan keterlambatan penyalaan pada Subbab A, sedangkan konsekuensi CN terhadap operasi diesel dibahas pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CN sebagai kadar setana, sebagai ukuran lengkap mutu bahan bakar, atau sebagai jaminan bahwa dua bahan bakar dengan CN sama akan berperilaku identik di setiap mesin.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh sifat kimia rantai hidrokarbon terhadap kecenderungan autoignisi diesel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan bentuk dan susunan molekul hidrokarbon dengan kecenderungan relatif bahan bakar untuk mengalami autoignisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali kecenderungan umum pengaruh struktur hidrokarbon terhadap mutu penyalaan diesel, sambil membedakan kecenderungan kimia dari hasil yang dipengaruhi kondisi mesin dan komposisi campuran nyata.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam kelompok hidrokarbon yang sebanding, parafin rantai lurus umumnya menunjukkan mutu penyalaan lebih tinggi daripada struktur yang lebih bercabang.</li><li>Percabangan dan struktur aromatik cenderung memperpanjang keterlambatan penyalaan dibandingkan parafin rantai lurus, meskipun sifat akhir bahan bakar ditentukan oleh campuran komponennya.</li><li>Hubungan struktur molekul dengan penyalaan merupakan kecenderungan, bukan aturan tunggal yang dapat memprediksi CN tanpa pengukuran atau korelasi yang sesuai (Heywood, 2018; Stone, 2012; Turns &amp; Haworth, 2021).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hidrokarbon adalah senyawa yang tersusun atas karbon dan hidrogen. Parafin rantai lurus memiliki susunan karbon tidak bercabang; isoparafin memiliki satu atau lebih cabang; aromatik memiliki cincin dengan elektron terdelokalisasi. CN menyatakan mutu penyalaan menurut metode uji, bukan kategori struktur kimia.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada rumus universal sederhana yang mengubah jumlah atom karbon atau tingkat percabangan langsung menjadi CN. Untuk membandingkan sampel secara sahih, tetapkan metode uji dan kondisi yang sama, lalu gunakan hasil CN terukur atau data korelasi yang tervalidasi untuk bahan bakar terkait. Jangan menyimpulkan CN campuran hanya dari satu komponen atau satu ciri struktur (ASTM D613, 2023; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Sebagai perbandingan kualitatif, n-heksadekana merupakan rujukan bermutu penyalaan tinggi pada skala ASTM D613, sedangkan 2,2,4,4,6,8,8-heptametilnonana menjadi rujukan bernilai lebih rendah; keduanya memperlihatkan bahwa struktur molekul berkaitan dengan mutu penyalaan, tetapi bukan dasar untuk mengestimasi CN setiap campuran (ASTM D613, 2023). <strong>Latihan:</strong> Bandingkan secara kualitatif kecenderungan penyalaan parafin rantai lurus dan hidrokarbon bercabang, lalu sebutkan satu alasan hasil uji campuran nyata tidak dapat ditentukan hanya dari perbandingan tersebut.</p>
  <h4>Batas Cakupan</h4><p>Bahasan dibatasi pada kecenderungan struktur kimia terhadap autoignisi diesel. Uraian lengkap komposisi, sifat fisik, dan klasifikasi bahan bakar berada dalam cakupan Buku 14; mekanisme kimia rinci tidak dikembangkan sebagai termokimia formal Buku 69.</p>
  <h4>Keterkaitan</h4><p>Struktur molekul membantu menjelaskan mengapa CN berbeda antar bahan bakar pada Subbab B dan mengapa perubahan mutu penyalaan dapat memengaruhi keterlambatan penyalaan pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua hidrokarbon dengan jumlah atom karbon sama memiliki CN sama, atau menganggap satu jenis molekul mewakili perilaku keseluruhan bahan bakar campuran.</p>
  </details>

  <details>
  <summary><h3>D. Trade-off antara bilangan setana yang terlalu rendah dan terlalu tinggi pada motor diesel</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan dampak mutu penyalaan rendah dan tinggi dengan mempertimbangkan bahwa akibat akhirnya bergantung pada rancangan serta kondisi operasi mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana CN berkaitan dengan keterlambatan penyalaan dan mengapa peningkatan CN tanpa batas bukan sasaran tunggal dalam pemilihan bahan bakar diesel.</p>
  <h4>Poin bahasan</h4><ul><li>CN rendah cenderung berkaitan dengan keterlambatan penyalaan lebih panjang pada kondisi uji sebanding, sehingga lebih banyak bahan bakar dapat terkumpul sebelum pembakaran berkembang.</li><li>Pembakaran awal yang lebih cepat setelah keterlambatan panjang dapat meningkatkan laju pelepasan panas dan kekasaran tekanan pada kondisi tertentu; besarnya bergantung pada injeksi, beban, putaran, dan rancangan mesin.</li><li>CN tinggi cenderung memperpendek keterlambatan penyalaan, tetapi angka lebih tinggi tidak dengan sendirinya menjamin emisi, efisiensi, atau kinerja terbaik pada semua mesin (Heywood, 2018; Bosch, 2022; SAE J548/J549, 2017).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Trade-off adalah pertukaran antara kecenderungan penyalaan yang berbeda dan respons operasi yang menyertainya. CN rendah atau tinggi dinilai relatif terhadap kebutuhan mesin dan spesifikasi bahan bakar yang berlaku; τ<sub>id</sub> tetap dipengaruhi kondisi silinder dan proses injeksi, bukan CN saja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak digunakan rumus universal untuk menghitung kinerja mesin dari CN. Penilaian harus memisahkan hasil pengukuran mutu penyalaan dari hasil operasi mesin: ukur CN dengan metode yang ditetapkan, lalu evaluasi respons mesin pada kondisi dan prosedur uji yang relevan. Jangan menganggap hubungan CN dengan bunyi, emisi, atau efisiensi sebagai hubungan satu-ke-satu (ASTM D613, 2023; Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua sampel dengan hasil uji CN masing-masing 40 dan 55 berbeda 15 angka CN, tetapi selisih itu tidak berarti keterlambatan penyalaan atau emisi mesin akan berubah sebesar persentase tertentu. <strong>Latihan:</strong> Sebuah mesin menunjukkan keterlambatan penyalaan lebih panjang setelah bahan bakar diganti. Sebutkan dua penjelasan yang perlu diperiksa selain CN dan jelaskan mengapa perbandingan harus dilakukan pada kondisi operasi yang terkendali.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini mengulas kecenderungan pembakaran yang terkait mutu penyalaan, bukan pemetaan lengkap emisi, kinerja, atau strategi kendali. Perhitungan IMEP, BP, dan BSFC termasuk Buku 17; pemrosesan sinyal knock dan kendali ECU termasuk Buku 22.</p>
  <h4>Keterkaitan</h4><p>Penjelasan ini menggunakan hubungan CN dan keterlambatan penyalaan pada Subbab B serta kecenderungan struktur kimia pada Subbab C, tanpa menggantikan spesifikasi bahan bakar atau pengujian mesin.</p>
  <h4>Kesalahan umum</h4><p>Menganggap CN setinggi mungkin selalu menghasilkan mesin diesel terbaik, atau menyimpulkan mutu bahan bakar hanya dari satu gejala operasi tanpa mengendalikan kondisi uji.</p>
  </details>

  <details>
  <summary><h3>E. Batas cakupan penyalaan CI terhadap bahasan sifat bahan bakar umum (Buku 14)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menetapkan batas pembahasan agar konsep penyalaan CI tidak mengulang materi sifat bahan bakar umum yang menjadi cakupan Buku 14.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan bahasan mutu penyalaan yang relevan untuk motor CI dari bahasan umum tentang komposisi dan sifat bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Dalam bab ini, pembahasan bahan bakar dibatasi pada pengaruhnya terhadap autoignisi, keterlambatan penyalaan, dan CN menurut metode uji yang dirujuk.</li><li>Angka oktan RON berkaitan dengan kecenderungan ketahanan terhadap ketukan pada mesin penyalaan bunga api dan bukan pengganti CN untuk menilai mutu penyalaan diesel.</li><li>Rincian sifat umum bahan bakar, spesifikasi lengkap, dan metode karakterisasi di luar uji CN dialihkan ke Buku 14 agar tidak mencampur tujuan pengujian yang berbeda.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>CI berarti <em>compression ignition</em> atau penyalaan kompresi; SI berarti <em>spark ignition</em> atau penyalaan bunga api. CN digunakan dalam konteks mutu penyalaan bahan bakar diesel, sedangkan RON adalah ukuran ketahanan ketukan untuk konteks mesin penyalaan bunga api. Keduanya menggunakan skala dan tujuan berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tidak ada konversi universal antara RON dan CN. Untuk menilai mutu penyalaan diesel, gunakan metode yang sesuai, seperti ASTM D613 untuk CN, dan jangan mengubah nilai RON menjadi CN melalui persamaan tidak tervalidasi. Ikuti standar yang berlaku untuk metode dan pelaporan hasil (ASTM D613, 2023; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Bahan bakar dengan RON 95 tidak dapat dinyatakan memiliki CN tertentu hanya berdasarkan angka RON tersebut; kedua angka berasal dari konteks penilaian berbeda. <strong>Latihan:</strong> Sebuah laporan hanya mencantumkan RON suatu bahan bakar. Tentukan apakah informasi itu cukup untuk menetapkan CN, lalu jelaskan metode atau data yang perlu diminta untuk menilai mutu penyalaan diesel.</p>
  <h4>Batas Cakupan</h4><p>Uraian umum tentang sifat fisik dan kimia bahan bakar, klasifikasi, serta pembahasan dasar RON dan CN berada dalam Buku 14. Bab ini hanya memakai konsep tersebut sejauh diperlukan untuk menjelaskan penyalaan motor CI dan pembacaan CN.</p>
  <h4>Keterkaitan</h4><p>Batas ini melengkapi Subbab B dengan membedakan CN sebagai hasil uji mutu penyalaan dari sifat bahan bakar lainnya, sekaligus menjaga kesinambungan cakupan Buku 14.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan RON dengan CN, memakai nilai dari satu metode untuk menyimpulkan hasil metode lain, atau mengulang uraian sifat bahan bakar umum seolah-olah seluruhnya merupakan mekanisme penyalaan CI.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Tunda Penyalaan (Ignition Delay) pada Motor Diesel dan Korelasi Arrhenius</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas selang antara awal injeksi bahan bakar dan awal pembakaran pada motor diesel, termasuk kontribusi proses fisik dan kimia. Korelasi empiris digunakan untuk memperkirakan tunda penyalaan dalam batas kondisi operasi dan kalibrasi yang sesuai, bukan sebagai pengganti pengukuran.</p>

<details>
<summary><h3>A. Pemisahan tunda penyalaan fisik (atomisasi, penguapan, pencampuran) dan kimia</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membedakan persiapan fisik semprotan bahan bakar dari proses kimia yang mendahului pelepasan panas terukur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan komponen tunda penyalaan dan mengenali bahwa keduanya berlangsung saling tumpang tindih, bukan sebagai dua tahap yang selalu terpisah tegas.</p>
<h4>Poin bahasan</h4><ul><li>Tunda fisik mencakup atomisasi, pemanasan dan penguapan tetesan, serta pencampuran uap bahan bakar dengan udara.</li><li>Tunda kimia mencakup reaksi pra-nyala hingga terbentuk laju pelepasan panas yang menandai awal pembakaran.</li><li>Proporsi kedua komponen berubah menurut suhu, tekanan, karakter semprotan, komposisi bahan bakar, dan kondisi muatan silinder (Heywood, 2018; Turns &amp; Haworth, 2021).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Tunda penyalaan total, <em>τ<sub>id</sub></em>, adalah selang waktu dari awal injeksi (SOI) sampai kriteria awal pembakaran yang ditetapkan. Secara konseptual, <em>τ<sub>id</sub></em> dapat dipandang sebagai kontribusi fisik dan kimia yang saling beririsan; pemisahan nilainya memerlukan definisi pengukuran atau model yang jelas.</p>
<h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan berurutan sederhana, <em>τ<sub>id</sub>≈τ<sub>fisik</sub>+τ<sub>kimia</sub></em>. Untuk analisis data, tetapkan SOI dari sinyal injeksi dan awal pembakaran dari tekanan silinder atau laju pelepasan panas, lalu hitung selang keduanya. Nyatakan kriteria awal pembakaran, resolusi sudut engkol, dan kondisi pengujian agar hasil dapat dibandingkan (Heywood, 2018; Stone, 2012).</p>
<h4>Contoh &amp; latihan</h4><p>Jika SOI tercatat pada 10° sebelum TMA dan awal pembakaran pada 4° sebelum TMA, tunda penyalaan terukur ialah 6° sudut engkol. Latihan: jelaskan mengapa angka tersebut belum cukup untuk memisahkan <em>τ<sub>fisik</sub></em> dari <em>τ<sub>kimia</sub></em> tanpa model atau pengukuran tambahan.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan desain nosel, perhitungan detail atomisasi, atau mekanisme kinetika kimia rinci; bahasan tersebut berada di luar fokus estimasi tunda penyalaan.</p>
<h4>Keterkaitan</h4><p>Konsep ini menjadi landasan untuk korelasi pada subbab B dan analisis pengaruh kondisi operasi pada subbab C hingga F; pembahasan perangkat injeksi dirujuk ke Buku 15.</p>
<h4>Kesalahan umum</h4><p>Menganggap waktu antara SOI dan awal pembakaran seluruhnya merupakan tunda kimia, atau menganggap kontribusi fisik dan kimia selalu dapat diukur secara terpisah.</p>
</details>

<details>
<summary><h3>B. Korelasi empiris Wolfer dan Hardenberg-Hase untuk prediksi ignition delay diesel</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memperkenalkan penggunaan korelasi empiris untuk memperkirakan tunda penyalaan serta menegaskan batas penerapan dan kebutuhan konsistensi satuan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengenali perbedaan antara korelasi empiris dan model Arrhenius ideal, serta menggunakan korelasi yang parameternya dan rentang kalibrasinya dinyatakan dengan benar.</p>
<h4>Poin bahasan</h4><ul><li>Korelasi Wolfer merupakan hubungan empiris yang mengaitkan tunda penyalaan dengan keadaan termodinamika muatan; bentuk dan konstanta yang dipakai harus mengikuti sumber serta sistem satuan yang sama.</li><li>Korelasi Hardenberg-Hase memperhitungkan suhu, tekanan, angka setana, dan kecepatan rata-rata piston dalam bentuk empiris.</li><li>Prediksi di luar rentang kalibrasi, jenis mesin, atau bahan bakar yang mendasari korelasi dapat menyimpang dari hasil pengujian (Heywood, 2018; Bosch, 2022; Pulkrabek, 2014).</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>τ<sub>id</sub></em> adalah tunda penyalaan; <em>T</em> suhu muatan dalam K; <em>p</em> tekanan dalam bar; <em>CN</em> angka setana; dan <em>S<sub>p</sub></em> kecepatan rata-rata piston dalam m/s. Korelasi empiris bukan persamaan universal untuk semua mesin.</p>
<h4>Rumus &amp; prosedur</h4><p>Salah satu bentuk korelasi Hardenberg-Hase yang lazim dituliskan untuk tunda dalam derajat sudut engkol adalah <em>τ<sub>id</sub>=(0,36+0,22S<sub>p</sub>)exp[E<sub>A</sub>(1/(RT)-1/17190)](21,2/(p-12,4))<sup>0,63</sup></em>, dengan <em>E<sub>A</sub>=618840/(CN+25)</em> J/mol, <em>R=8,314</em> J/(mol·K), dan syarat domain tekanan <em>p &gt; 12,4</em> bar agar suku tekanan bernilai riil. Gunakan tekanan dalam bar, suhu dalam K, dan pastikan definisi kecepatan piston, rentang tekanan, serta konvensi satuan cocok dengan sumber korelasi. Untuk Wolfer, gunakan bentuk persamaan dan konstanta dari edisi rujukan yang dipilih; jangan mencampur versi atau satuan yang berbeda. Bandingkan hasil dengan pengukuran mesin sebelum menggunakannya untuk keputusan desain (Heywood, 2018; Bosch, 2022).</p>
<h4>Contoh &amp; latihan</h4><p>Untuk <em>CN=50</em>, <em>S<sub>p</sub>=5,0</em> m/s, <em>T=900</em> K, dan <em>p=40</em> bar, diperoleh energi aktivasi tampak <em>E<sub>A</sub></em> = 618840 / (50 + 25) = 8251,2 J/mol. Substitusi ke korelasi Hardenberg–Hase dengan <em>R</em> = 8,314 J/(mol·K) memberi faktor suhu (1/(8,314×900) − 1/17190) = 7,547×10<sup>−5</sup> dan faktor tekanan (21,2/(40 − 12,4))<sup>0,63</sup> = 0,847, sehingga <em>τ<sub>id</sub></em> ≈ (0,36 + 1,10) × exp(8251,2 × 7,547×10<sup>−5</sup>) × 0,847 ≈ 2,31 °CA (≈ 2,30 °CA tanpa pembulatan antara). Latihan: hitung ulang nilai <em>E<sub>A</sub></em> dan <em>τ<sub>id</sub></em> apabila <em>CN</em> turun dari 50 ke 40 pada kondisi <em>T</em>, <em>p</em>, dan <em>S<sub>p</sub></em> yang sama.</p>
<h4>Batas Cakupan</h4><p>Korelasi ini tidak menggantikan pengukuran pada mesin sasaran dan tidak mencakup pemodelan kinetika kimia rinci atau perpindahan panas transien.</p>
<h4>Keterkaitan</h4><p>Subbab C membahas arah sensitivitas variabel yang muncul dalam korelasi; subbab D mengubah satuan waktu menjadi derajat engkol sesuai putaran mesin.</p>
<h4>Kesalahan umum</h4><p>Menggunakan <em>p</em> dalam kPa pada persamaan yang mensyaratkan bar, memasukkan suhu dalam °C, atau menyajikan keluaran sebagai waktu ketika persamaan menghasilkan derajat engkol.</p>
</details>

<details>
<summary><h3>C. Sensitivitas tunda penyalaan terhadap tekanan udara masuk, suhu muatan, dan CN</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelusuri kecenderungan perubahan tunda penyalaan ketika kondisi pengisian dan mutu penyalaan bahan bakar berubah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Memprediksi arah perubahan tunda penyalaan secara kualitatif dan membedakan pengaruh tekanan udara masuk dari kondisi lokal pada saat injeksi.</p>
<h4>Poin bahasan</h4><ul><li>Kenaikan suhu muatan pada kondisi lain tetap umumnya mempercepat reaksi pra-nyala dan memperpendek tunda kimia.</li><li>Kenaikan tekanan udara masuk dapat menaikkan tekanan dan massa udara terperangkap, tetapi dampak pada tunda bergantung pada suhu akhir kompresi, rasio kompresi, dan strategi operasi.</li><li>Angka setana lebih tinggi umumnya berkaitan dengan tunda penyalaan lebih pendek dalam kondisi uji yang sebanding (Heywood, 2018; ASTM D613, 2023; Bosch, 2022).</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>p<sub>in</sub></em> adalah tekanan udara masuk; <em>T<sub>in</sub></em> adalah suhu udara masuk; <em>T</em> dan <em>p</em> pada korelasi adalah keadaan muatan yang relevan selama kompresi atau mendekati penyalaan; <em>CN</em> adalah angka setana berdasarkan metode uji yang dirujuk.</p>
<h4>Rumus &amp; prosedur</h4><p>Lakukan analisis sensitivitas dengan mengubah satu variabel pada satu waktu, menahan variabel lain tetap, lalu menghitung ulang <em>τ<sub>id</sub></em> menggunakan korelasi yang sama. Jangan menyamakan tekanan manifold dengan tekanan silinder menjelang penyalaan. Gunakan pengukuran atau model keadaan silinder untuk memperoleh <em>T</em> dan <em>p</em> yang sesuai (Pulkrabek, 2014; Heywood, 2018).</p>
<h4>Contoh &amp; latihan</h4><p>Pada putaran tetap, suhu muatan meningkat dari 800 K menjadi 850 K sementara tekanan dan CN dijaga sama; korelasi dengan faktor Arrhenius memprediksi tunda yang lebih pendek pada 850 K. Latihan: buat tabel perbandingan kualitatif untuk kenaikan <em>p<sub>in</sub></em>, <em>T</em>, dan <em>CN</em>, lalu nyatakan asumsi yang diperlukan.</p>
<h4>Batas Cakupan</h4><p>Angka setana adalah sifat penyalaan bahan bakar menurut metode uji, bukan ukuran tunggal seluruh perilaku semprotan atau emisi mesin.</p>
<h4>Keterkaitan</h4><p>Penetapan CN terkait Buku 14 dan metode ASTM D613; pengaruh kondisi udara serta estimasi tunda digunakan kembali pada subbab F.</p>
<h4>Kesalahan umum</h4><p>Menganggap kenaikan tekanan masuk selalu memperpendek tunda tanpa mempertimbangkan suhu muatan, atau menyimpulkan CN dari gejala mesin tanpa metode uji yang sesuai.</p>
</details>

<details>
<summary><h3>D. Pengaruh sudut injeksi awal (SOI) dan putaran mesin terhadap panjang delay dalam derajat engkol</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menjelaskan perbedaan antara tunda dalam satuan waktu dan tunda yang dinyatakan sebagai sudut engkol.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengonversi tunda waktu menjadi derajat sudut engkol dan memahami bahwa SOI dapat mengubah keadaan termal saat bahan bakar diinjeksikan.</p>
<h4>Poin bahasan</h4><ul><li>Pada tunda waktu yang sama, kenaikan putaran mesin memperbesar panjang tunda dalam derajat engkol.</li><li>Perubahan SOI mengubah posisi injeksi relatif terhadap TMA serta tekanan dan suhu muatan yang dialami bahan bakar.</li><li>Perbandingan SOI harus menyebutkan apakah sudut dinyatakan sebelum atau sesudah TMA dan memakai acuan yang konsisten (Stone, 2012; Heywood, 2018).</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>N</em> adalah putaran mesin dalam rpm; <em>τ<sub>id</sub></em> adalah tunda waktu dalam s; dan <em>Δθ</em> adalah tunda sudut engkol dalam derajat.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk putaran tetap, <em>Δθ=6Nτ<sub>id</sub></em>, dengan <em>N</em> dalam rpm dan <em>τ<sub>id</sub></em> dalam s. Jika tunda dinyatakan dalam ms, <em>Δθ=0,006Nτ<sub>id,ms</sub></em>. Tentukan SOI, ukur atau prediksi tunda waktu pada kondisi tersebut, lalu konversikan menggunakan putaran yang berlaku.</p>
<h4>Contoh &amp; latihan</h4><p>Pada 1.500 rpm dan tunda 1,0 ms, panjang tunda ialah <em>0,006×1.500×1,0=9,0°</em> sudut engkol. Latihan: hitung panjang tunda yang sama pada 2.000 rpm dan bandingkan hasilnya.</p>
<h4>Batas Cakupan</h4><p>Rumus konversi mengasumsikan putaran cukup konstan selama selang yang dihitung; perubahan tunda kimia akibat perubahan SOI perlu dianalisis terpisah.</p>
<h4>Keterkaitan</h4><p>Konversi ini mendukung penggunaan hasil Hardenberg-Hase dan analisis akumulasi bahan bakar premixed pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Mengubah tunda waktu ke derajat engkol tanpa memasukkan putaran, atau membandingkan angka SOI dengan acuan TMA yang berbeda.</p>
</details>

<details>
<summary><h3>E. Konsekuensi delay berlebihan: akumulasi bahan bakar premixed dan diesel knock</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan tunda penyalaan panjang dengan jumlah bahan bakar yang sempat tercampur sebelum pembakaran berkembang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan bagaimana tunda yang panjang dapat meningkatkan pembakaran premixed awal dan laju kenaikan tekanan, tanpa menyamakan setiap bunyi mesin dengan diesel knock.</p>
<h4>Poin bahasan</h4><ul><li>Selama tunda, bahan bakar yang telah diinjeksikan dapat menguap dan bercampur dengan udara sebelum penyalaan.</li><li>Pembakaran cepat dari bagian campuran premixed dapat menghasilkan kenaikan tekanan yang tajam dan karakteristik diesel knock.</li><li>Tingkat gejala bergantung pada kondisi operasi, mutu bahan bakar, pola injeksi, dan keadaan termal silinder (Heywood, 2018; Bosch, 2022).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Fraksi premixed adalah bagian bahan bakar yang telah bercampur dengan udara sebelum awal pembakaran; laju kenaikan tekanan dapat dinyatakan sebagai <em>dp/dθ</em> atau <em>dp/dt</em>, dengan satuan dan metode pemrosesan data disebutkan.</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan riwayat tekanan silinder tersinkronisasi dengan sudut engkol untuk menilai laju kenaikan tekanan dan lokasi awal pembakaran. Hubungkan perubahan tersebut dengan <em>τ<sub>id</sub></em> dan jumlah bahan bakar yang terinjeksi selama tunda; jangan menetapkan ambang universal tanpa spesifikasi mesin dan prosedur pengujian (Heywood, 2018; SAE J548/J549, 2017).</p>
<h4>Contoh &amp; latihan</h4><p>Jika tunda bertambah dari 0,8 ms menjadi 1,2 ms pada kondisi injeksi yang sama, waktu untuk persiapan campuran bertambah 0,4 ms; hal itu dapat meningkatkan bagian premixed, tetapi besarnya tidak dapat dihitung tanpa laju injeksi dan kondisi pencampuran. Latihan: sebutkan dua pengukuran yang diperlukan untuk menguji dugaan kenaikan diesel knock.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan batas keselamatan universal untuk laju kenaikan tekanan dan tidak membahas deteksi knock berbasis DSP atau strategi ECU; topik tersebut dirujuk ke Buku 22.</p>
<h4>Keterkaitan</h4><p>Hubungan antara tunda dan kenaikan tekanan melengkapi analisis operasi pada subbab F, sedangkan pengukuran tekanan silinder menjadi dasar evaluasi eksperimental.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan diesel knock hanya dari suara, atau menganggap seluruh bahan bakar yang diinjeksikan selama tunda terbakar serentak.</p>
</details>

<details>
<summary><h3>F. Langkah estimasi tunda penyalaan pada variasi beban rendah hingga beban penuh</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menyusun prosedur estimasi yang dapat diterapkan pada beberapa titik beban dengan kondisi dan definisi awal pembakaran yang konsisten.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun estimasi dan pemeriksaan tunda penyalaan pada beban rendah, menengah, dan penuh tanpa menganggap korelasi empiris berlaku di luar rentang validasinya.</p>
<h4>Poin bahasan</h4><ul><li>Catat putaran, beban, SOI, tekanan dan suhu muatan yang relevan, serta angka setana bahan bakar.</li><li>Hitung tunda memakai korelasi yang sesuai atau ukur dari sinyal injeksi dan tekanan silinder.</li><li>Bandingkan hasil antar-beban dengan prosedur dan kriteria awal pembakaran yang sama; validasi terhadap data mesin (Pulkrabek, 2014; Heywood, 2018).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Beban menyatakan titik operasi yang ditetapkan melalui prosedur pengujian; <em>τ<sub>id</sub></em> adalah selang SOI hingga awal pembakaran. Sebutkan apakah hasil dilaporkan dalam ms atau derajat sudut engkol.</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk setiap titik beban: (1) stabilkan putaran dan kondisi operasi; (2) rekam SOI, tekanan silinder, dan parameter udara masuk; (3) tetapkan awal pembakaran dengan kriteria yang sama; (4) hitung <em>τ<sub>id</sub></em> atau estimasikan dengan korelasi Wolfer <em>τ<sub>id</sub></em> (ms) = 0,44 <em>p</em><sup>−1,19</sup> exp(4650/<em>T</em>) dengan <em>p</em> dalam bar dan <em>T</em> dalam K (atau korelasi Hardenberg–Hase pada Subbab B); (5) konversikan ke derajat engkol bila diperlukan; dan (6) bandingkan estimasi dengan pengukuran. Beban dapat mengubah suhu, tekanan, laju injeksi, dan komposisi muatan, sehingga masukkan kondisi aktual pada setiap titik, bukan satu set nilai untuk seluruh kurva.</p>
<h4>Contoh &amp; latihan</h4><p>Pada tiga titik beban, misalnya 25%, 60%, dan 100% dari beban terukur, contoh baris beban 25% (<em>N</em> = 1500 rpm, <em>p</em> = 36 bar, <em>T</em> = 780 K) dengan korelasi Wolfer memberi <em>τ<sub>id</sub></em> = 0,44 × 36<sup>−1,19</sup> × exp(4650/780) ≈ 2,40 ms (setara 21,6°CA), sedangkan pada beban 100% (<em>N</em> = 1500 rpm, <em>p</em> = 85 bar, <em>T</em> = 910 K) nilai <em>τ<sub>id</sub></em> menyusut menjadi ≈ 0,37 ms (setara 3,3°CA). Latihan: susun baris tengah beban 60% untuk <em>p</em> = 60 bar, <em>T</em> = 860 K, dan <em>N</em> = 1800 rpm.</p>
<h4>Batas Cakupan</h4><p>Prosedur ini tidak menghitung daya, IMEP, atau BSFC; parameter tersebut dibahas di Buku 17. Evaluasi emisi dan kalibrasi kendali juga berada di luar cakupan.</p>
<h4>Keterkaitan</h4><p>Prosedur menggunakan notasi korelasi pada subbab B, sensitivitas pada subbab C, dan konversi sudut pada subbab D; metode angka setana dirujuk ke ASTM D613, 2023.</p>
<h4>Kesalahan umum</h4><p>Membandingkan titik beban dengan definisi awal pembakaran berbeda, memakai tekanan manifold sebagai tekanan silinder, atau melaporkan hasil korelasi tanpa menyebut satuan dan batas validasinya.</p>
</details>
</details>

<details>
<summary><h2>Bab 14: Fase Pembakaran Cepat (Premixed) dan Difusi Terkendali pada Motor CI</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas urutan fase pembakaran pada motor penyalaan kompresi (CI), dengan perhatian pada pelepasan kalor premixed dan pembakaran yang dikendalikan pencampuran. Pembahasan menghubungkan struktur jet bahan bakar dengan laju pelepasan kalor, pembentukan NOx, dan kebisingan pembakaran tanpa mengulang teori injeksi atau analisis kinerja mesin.</p>

  <details>
  <summary><h3>A. Empat fase pembakaran diesel klasik Ricardo: delay, premixed, difusi, dan afterburning</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menguraikan empat fase sebagai pembagian konseptual proses pembakaran, bukan batas yang selalu terpisah tegas pada setiap kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan fase pembakaran diesel klasik dan mengaitkan tiap fase dengan proses fisik yang dominan di dalam silinder.</p>
  <h4>Poin bahasan</h4><ul>
  <li><strong>Delay pengapian:</strong> selang antara awal injeksi dan awal pelepasan kalor yang dapat dikenali; mencakup proses fisik pencampuran dan penguapan serta proses kimia persiapan reaksi.</li>
  <li><strong>Premixed combustion:</strong> pembakaran cepat campuran bahan bakar-uap dan udara yang telah terbentuk selama delay, setelah kondisi lokal memungkinkan reaksi mandiri.</li>
  <li><strong>Difusi dan afterburning:</strong> fase utama berikutnya dikendalikan oleh tersedianya bahan bakar yang bercampur dengan udara; oksidasi sisa bahan bakar dan produk antara dapat berlanjut setelah pelepasan kalor puncak.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Sudut engkol dinyatakan sebagai <em>θ</em> dalam derajat sudut engkol (°CA), dengan TMA sebagai titik mati atas. <em>SOI</em> adalah awal injeksi dan <em>SOC</em> adalah awal pembakaran atau pelepasan kalor yang ditentukan dari data tekanan. Delay pengapian dapat dinyatakan sebagai Δθ<sub>delay</sub> = θ<sub>SOC</sub> − θ<sub>SOI</sub>. Penentuan SOC bergantung pada metode pengolahan data; karena itu, nilai delay harus disertai kriteria pengukurannya (Heywood, 2018; Stone, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk kecepatan putar <em>N</em> dalam putaran per menit, lama waktu yang ekuivalen dengan interval sudut engkol Δθ adalah Δt = Δθ/(6N), dengan Δθ dalam °CA dan Δt dalam sekon. Prosedur analisis: tentukan SOI dari sinyal injeksi; tetapkan SOC menggunakan kriteria pelepasan kalor yang konsisten; hitung Δθ<sub>delay</sub>; kemudian identifikasi fase dari riwayat tekanan silinder dan laju pelepasan kalor. Keempat fase merupakan kerangka interpretasi; tumpang tindih antarproses dapat terjadi (Heywood, 2018; Pulkrabek, 2014).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika SOI terjadi pada 12° sebelum TMA dan SOC pada 4° sebelum TMA, maka Δθ<sub>delay</sub> = 8°CA. Pada 1.500 putaran/menit, interval waktunya 8/(6 × 1.500) = 0,000889 s, atau 0,889 ms. <strong>Latihan:</strong> SOI terjadi pada 18° sebelum TMA dan SOC pada 7° sebelum TMA. Hitung Δθ<sub>delay</sub> dan lama waktunya pada 2.000 putaran/menit.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak mengembangkan siklus ideal, sifat dasar bilangan setana, rancangan sistem injeksi, ataupun pengukuran kerja dan konsumsi spesifik. Pengukuran mutu penyalaan bahan bakar dengan metode standar ASTM D613 dibedakan dari pengukuran delay aktual di mesin.</p>
  <h4>Keterkaitan</h4><p>Urutan fase menjadi landasan untuk membahas laju pelepasan kalor premixed pada subbab B dan pengendalian pencampuran pada subbab C. Istilah injeksi mengacu pada konteks sistem yang dibahas di Buku 15 (ASTM D613, 2023; Heywood, 2018).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan delay pengapian dengan jeda mekanis antara perintah injeksi dan aliran bahan bakar, atau menganggap batas fase selalu dapat ditentukan sebagai titik tunggal tanpa ketidakpastian. Fase afterburning juga bukan berarti seluruh pelepasan kalor berhenti setelah puncak laju kalor.</p>
  </details>

  <details>
  <summary><h3>B. Dinamika laju pelepasan kalor puncak awal selama fase premixed combustion</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan mengapa pelepasan kalor premixed dapat menghasilkan puncak awal yang tajam serta variabel yang memengaruhi bentuk puncaknya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan jumlah bahan bakar yang sempat tercampur sebelum penyalaan dengan besarnya dan kecuraman puncak awal laju pelepasan kalor.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Bahan bakar yang teruapkan dan tercampur selama delay menyediakan muatan reaktif bagi pembakaran awal.</li>
  <li>Pembakaran cepat muatan premixed dapat menimbulkan kenaikan tekanan yang tajam; bentuknya dipengaruhi keadaan termodinamika, tingkat pencampuran, dan karakteristik penyalaan.</li>
  <li>Puncak laju pelepasan kalor yang tinggi tidak identik dengan seluruh energi bahan bakar terbakar pada satu saat; pembakaran difusi dan afterburning tetap dapat menyumbang pelepasan kalor.</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Laju pelepasan kalor semu, dQ<sub>net</sub>/dθ, merupakan besaran yang diturunkan dari perubahan tekanan silinder dengan asumsi model tertentu. <em>Peak premixed heat-release rate</em> adalah nilai maksimum awal pada kurva tersebut, biasanya dinyatakan dalam J/°CA. Nilai ini bukan pengukuran langsung laju reaksi kimia dan peka terhadap resolusi sudut, penyaringan sinyal, serta asumsi perpindahan kalor (Heywood, 2018; Pulkrabek, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pendekatan satu zona dengan gas ideal dan rasio kalor jenis γ dianggap tetap, bentuk lazim laju pelepasan kalor semu adalah dQ<sub>net</sub>/dθ = [γ/(γ − 1)]p(dV/dθ) + [1/(γ − 1)]V(dp/dθ), dengan tekanan <em>p</em>, volume silinder <em>V</em>, dan sudut engkol θ. Prosedur: gunakan tekanan tersinkronisasi terhadap sudut engkol; hitung turunan dengan metode yang dinyatakan; terapkan koreksi dan penyaringan secara konsisten; lalu identifikasi puncak awal. Persamaan ini tidak dengan sendirinya memisahkan kontribusi kimia, perpindahan kalor, dan bias pengukuran (Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak awal terukur sebesar 60 J/°CA dan terjadi selama rentang 4°CA dengan bentuk mendekati segitiga, energi semu pada rentang itu diperkirakan ½ × 60 × 4 = 120 J. Ini hanya perkiraan luas di bawah kurva, bukan energi total bahan bakar. <strong>Latihan:</strong> Puncak awal berbentuk segitiga mencapai 45 J/°CA selama 6°CA. Hitung luas perkiraan kurvanya dalam joule dan sebutkan satu alasan hasil itu tidak sama dengan energi kimia bahan bakar yang dilepaskan.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan terbatas pada karakteristik pelepasan kalor awal. Analisis termokimia formal, model rinci kinetika kimia, serta penilaian kinerja mesin berada di luar cakupan bab ini (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Keterkaitan</h4><p>Besarnya puncak premixed dipengaruhi oleh kondisi yang terbentuk selama delay pada subbab A. Perbandingan puncak dengan pembakaran difusi menjadi dasar pembahasan fraksi premixed-difusi dan emisi pada subbab E (Stone, 2012; Pulkrabek, 2014).</p>
  <h4>Kesalahan umum</h4><p>Menganggap puncak awal yang tinggi selalu berarti efisiensi lebih tinggi atau emisi lebih rendah, serta membandingkan kurva dari pemrosesan tekanan yang berbeda seolah-olah setara. Nilai puncak perlu dibaca bersama fase pembakaran, kondisi operasi, dan metode analisisnya.</p>
  </details>

  <details>
  <summary><h3>C. Laju pencampuran bahan bakar-udara sebagai pengontrol utama fase difusi (mixing-controlled)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyoroti bahwa pada fase difusi, laju pembakaran terkait erat dengan kecepatan bahan bakar dan udara menjadi campuran reaktif, bukan semata-mata laju injeksi sesaat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan makna pembakaran terkendali pencampuran dan membedakannya dari pembakaran cepat muatan premixed.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Bahan bakar yang masuk ke lingkungan gas panas harus teratomisasi, menguap, dan berbaur dengan udara sebelum dapat terbakar pada kondisi lokal yang sesuai.</li>
  <li>Selama fase difusi, pembentukan campuran reaktif di dekat zona reaksi membatasi laju pembakaran; turbulensi, entrainment udara, dan struktur semprotan berpengaruh terhadap proses tersebut.</li>
  <li>Ketika suplai bahan bakar dan pencampuran berubah terhadap waktu, laju pelepasan kalor juga berubah; pembatas dominan dapat bergeser menurut kondisi operasi dan geometri ruang bakar (Heywood, 2018; Turns &amp; Haworth, 2021).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p><em>Mixing-controlled combustion</em> adalah pembakaran yang lajunya terutama dibatasi oleh proses pembentukan campuran bahan bakar-uap dan udara yang dapat bereaksi. Istilah ini tidak menyatakan bahwa reaksi kimia tidak berpengaruh; reaksi tetap berlangsung pada zona pembakaran, sementara pasokan campuran lokal membatasi laju keseluruhan. Laju pelepasan kalor dinyatakan sebagai dQ/dt dalam watt atau dQ/dθ dalam J/°CA (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungan antara kedua bentuk laju adalah dQ/dt = (dQ/dθ)(dθ/dt). Pada kecepatan putar konstan N, dθ/dt = 6N °CA/s, sehingga dQ/dt = 6N(dQ/dθ). Untuk menilai fase difusi, bandingkan laju pelepasan kalor terhadap riwayat injeksi dan kondisi mesin, lalu periksa apakah perubahan laju lebih konsisten dengan perubahan pencampuran atau kondisi reaksi. Korelasi tersebut tidak membuktikan sebab tunggal tanpa pengukuran atau model pendukung (Heywood, 2018).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 1.800 putaran/menit, laju pelepasan kalor sebesar 20 J/°CA setara dengan 20 × 6 × 1.800 = 216.000 J/s, atau 216 kW, dalam representasi laju terhadap waktu pada titik tersebut. <strong>Latihan:</strong> Pada putaran 2.500 putaran/menit, dQ/dθ sebesar 12 J/°CA. Hitung dQ/dt dalam kW dan jelaskan mengapa angka itu tidak cukup untuk menyimpulkan bahwa laju injeksi bahan bakar bernilai sama.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merancang nosel, menentukan strategi injeksi, atau menghitung performa mesin. Keterkaitan dengan geometri dan proses semprotan dibahas secara konseptual pada subbab D (Bosch, 2022; Heywood, 2018).</p>
  <h4>Keterkaitan</h4><p>Pengendalian pencampuran menjelaskan perubahan pelepasan kalor setelah puncak premixed di subbab B. Struktur jet dan entrainment udara menyediakan gambaran spasial bagi proses tersebut (Turns &amp; Haworth, 2021; Bosch, 2022).</p>
  <h4>Kesalahan umum</h4><p>Mengartikan “terkendali pencampuran” sebagai tidak adanya pengaruh kimia, atau menyamakan laju pembakaran dengan laju aliran injeksi. Bahan bakar yang diinjeksi belum tentu langsung menjadi campuran yang dapat terbakar.</p>
  </details>

  <details>
  <summary><h3>D. Struktur semprotan jet diesel model Dec: zona kaya inti, lapisan difusi luar, dan liftoff length</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memperkenalkan gambaran konseptual jet diesel reaktif dengan membedakan inti kaya bahan bakar, lapisan pencampuran luar, dan jarak pengangkatan nyala.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan bentuk jet semprotan dengan proses entrainment udara dan lokasi nyala yang terangkat dari mulut nosel.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Di bagian dalam jet terdapat daerah kaya bahan bakar dengan gradien komposisi; sifat lokal berubah sepanjang arah aksial akibat pencampuran dan penguapan.</li>
  <li>Udara sekitar masuk ke jet melalui entrainment. Lapisan campuran di sekeliling daerah kaya membentuk rentang komposisi yang memungkinkan reaksi, sehingga gambaran nyala difusi tidak berarti satu permukaan tipis yang seragam.</li>
  <li><em>Lift-off length</em> adalah jarak aksial dari mulut nosel hingga pangkal nyala terangkat yang terdefinisi menurut metode pengamatan. Nilainya dipengaruhi kondisi injeksi dan lingkungan, serta kriteria visual atau diagnostik (Dec, 1997; Bosch, 2022).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak lift-off, L<sub>LO</sub>, dinyatakan dalam meter atau milimeter sepanjang sumbu jet. Zona kaya inti merujuk pada wilayah dekat sumbu dengan kandungan bahan bakar relatif tinggi, sedangkan lapisan difusi luar adalah wilayah gradien pencampuran bahan bakar-uap dan oksidator yang menjadi lokasi penting reaksi. Batas wilayah tersebut bersifat konseptual dan bergantung pada kondisi serta teknik pengukuran (Dec, 1997; Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>L<sub>LO</sub> = x<sub>base</sub> − x<sub>nozzle</sub>, dengan posisi pangkal nyala dan mulut nosel diukur sepanjang sumbu jet pada citra atau medan diagnostik yang sama. Prosedur pengukuran harus menyatakan kondisi operasi, definisi optik pangkal nyala, skala kalibrasi, dan cara merata-ratakan variasi siklus. Model konseptual Dec membantu interpretasi struktur, tetapi tidak menggantikan validasi eksperimen pada perangkat tertentu (Dec, 1997).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pangkal nyala teramati 24 mm dari mulut nosel, maka L<sub>LO</sub> = 24 mm = 0,024 m. Bila perubahan kondisi menghasilkan jarak 30 mm, kenaikan jaraknya adalah 6 mm atau 25% dari nilai awal. <strong>Latihan:</strong> Pangkal nyala terukur 18 mm dari mulut nosel pada satu kondisi dan 21 mm pada kondisi lain. Hitung selisih dalam meter dan persentase kenaikan relatif terhadap kondisi pertama; sebutkan satu syarat agar perbandingan sah.</p>
  <h4>Batas Cakupan</h4><p>Model ini digunakan untuk menjelaskan struktur jet reaktif, bukan sebagai peta universal untuk semua nosel, tekanan, bahan bakar, atau ruang bakar. Rincian rancangan perangkat injeksi berada di Buku 15 (Dec, 1997; Bosch, 2022).</p>
  <h4>Keterkaitan</h4><p>Lapisan pencampuran luar dan entrainment udara menjelaskan dasar fisik pembakaran terkendali pencampuran pada subbab C. Posisi serta struktur nyala dapat membantu menafsirkan karakter pembakaran dan pembentukan emisi, tetapi hubungan kuantitatifnya memerlukan kondisi uji yang terdefinisi (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Kesalahan umum</h4><p>Menganggap inti kaya sebagai wilayah yang seluruhnya tidak bereaksi atau menyamakan panjang penetrasi ujung jet dengan lift-off length. Keduanya adalah ukuran berbeda: yang pertama berkaitan dengan penetrasi semprotan, sedangkan yang kedua mengacu pada jarak mulut nosel ke pangkal nyala.</p>
  </details>

  <details>
  <summary><h3>E. Hubungan antara rasio fraksi premixed-difusi terhadap pembentukan NOx dan suara mesin</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas kecenderungan hubungan antara pembagian pelepasan kalor premixed-difusi, pembentukan NOx, dan kebisingan pembakaran dengan menegaskan bahwa kecenderungan tersebut bergantung pada kondisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan pengaruh karakter pelepasan kalor premixed dan difusi terhadap lingkungan temperatur pembentukan NOx serta eksitasi tekanan yang berkaitan dengan suara pembakaran.</p>
  <h4>Poin bahasan</h4><ul>
  <li>Fraksi premixed yang besar dapat menghasilkan pelepasan kalor awal yang lebih tajam dan laju kenaikan tekanan yang lebih tinggi; hal ini berpotensi meningkatkan kebisingan pembakaran.</li>
  <li>NOx termal berkaitan dengan temperatur tinggi, oksigen yang tersedia, dan waktu tinggal gas pada kondisi yang mendukung pembentukannya. Pembagian premixed-difusi saja tidak menentukan emisi NOx secara tunggal.</li>
  <li>Perubahan fraksi premixed dan difusi dapat mengubah riwayat temperatur serta tekanan, tetapi arah dan besarnya perubahan NOx maupun suara bergantung pada keadaan mesin, strategi operasi, dan konfigurasi ruang bakar (Heywood, 2018; Turns &amp; Haworth, 2021).</li>
  </ul>
  <h4>Definisi &amp; notasi</h4><p>Fraksi premixed, f<sub>p</sub>, dapat didefinisikan secara operasional sebagai Q<sub>p</sub>/Q<sub>tot</sub>, sedangkan fraksi difusi, f<sub>d</sub>, sebagai Q<sub>d</sub>/Q<sub>tot</sub>, dengan Q adalah pelepasan kalor dalam batas analisis yang sama. Jika dua komponen itu membagi seluruh kalor yang dihitung, f<sub>p</sub> + f<sub>d</sub> = 1; dalam data nyata, batas fase dan kalor setelah pembakaran dapat menyebabkan definisi tersebut perlu diperluas. Tingkat kenaikan tekanan dinyatakan dp/dθ dalam Pa/°CA. NOx merujuk pada oksida nitrogen yang terbentuk selama pembakaran (Heywood, 2018).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung f<sub>p</sub> = Q<sub>p</sub>/Q<sub>tot</sub> dan f<sub>d</sub> = Q<sub>d</sub>/Q<sub>tot</sub> dengan rentang integrasi serta metode pemisahan fase yang dinyatakan. Selanjutnya, bandingkan kedua fraksi dengan dp/dθ maksimum, data NOx, dan ukuran kebisingan pada kondisi operasi yang setara. Analisis harus mengendalikan atau melaporkan variabel pembanding seperti putaran, beban, waktu injeksi, dan keadaan termal. Pembahasan karakteristik kebisingan pembakaran diesel dan hubungannya dengan laju kenaikan tekanan merujuk pada pustaka mesin pembakaran dalam; hasil pengukuran akustik tidak boleh disamakan langsung dengan laju kenaikan tekanan tanpa korelasi dan prosedur uji yang sesuai (Heywood, 2018; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika Q<sub>p</sub> = 240 J dan Q<sub>d</sub> = 560 J dalam batas analisis yang sama, Q<sub>tot</sub> = 800 J, sehingga f<sub>p</sub> = 0,30 atau 30% dan f<sub>d</sub> = 0,70 atau 70%. Angka ini sendiri tidak cukup untuk memprediksi NOx atau tingkat suara. <strong>Latihan:</strong> Mesin lain memiliki Q<sub>p</sub> = 300 J dan Q<sub>d</sub> = 500 J. Hitung kedua fraksi, lalu sebutkan dua data tambahan yang diperlukan sebelum membandingkan kecenderungan NOx dan kebisingan dengan contoh tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan korelasi universal antara fraksi kalor dan emisi atau suara, serta tidak membahas pengolahan sinyal ketukan atau sistem kendali elektronik. Metode pengukuran suara perlu mengikuti standar yang relevan dan kondisi uji yang terdokumentasi (SAE J548/J549, 2017).</p>
  <h4>Keterkaitan</h4><p>Fraksi premixed berkaitan dengan puncak kalor awal pada subbab B, sedangkan fraksi difusi terkait dengan laju pencampuran pada subbab C dan struktur jet pada subbab D. Pembahasan ini menghubungkan fenomena pembakaran dengan indikator emisi dan suara tanpa masuk ke analisis kinerja Buku 17 atau kendali Buku 22.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa kenaikan fraksi premixed selalu menaikkan NOx atau bahwa fraksi difusi yang lebih tinggi selalu menurunkan suara. Perbandingan tanpa kondisi operasi setara, definisi fraksi yang konsisten, dan metode ukur yang sepadan dapat menghasilkan kesimpulan yang menyesatkan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Pembakaran Lanjut (Afterburning), Jelaga, dan Karakteristik Tekanan Silinder</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pelepasan kalor yang berlanjut setelah titik mati atas (TMA), pembentukan dan oksidasi jelaga, serta pengaruhnya terhadap tekanan silinder dan efisiensi termal. Pembahasan membandingkan motor pengapian bunga api (SI) dan pengapian kompresi (CI), tanpa mengulang dasar injeksi atau analisis kinerja poros.</p>

<details>
<summary><h3>A. Mekanisme pembakaran lanjut (afterburning) sisa tetesan kaya bahan bakar saat langkah ekspansi</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah oksidasi sisa bahan bakar dan campuran kaya yang masih berlangsung ketika piston bergerak turun pada langkah ekspansi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan mengapa pelepasan kalor dapat berlanjut setelah puncak tekanan dan bagaimana sisa tetesan bahan bakar berkontribusi terhadap afterburning.</p>
<h4>Poin bahasan</h4><ul><li>Tetesan bahan bakar mengalami pemanasan, penguapan, pencampuran dengan udara, lalu oksidasi; urutannya dipengaruhi ukuran tetesan, temperatur, dan ketersediaan oksigen.</li><li>Di motor CI, ketidakseragaman campuran dapat menyisakan zona kaya bahan bakar yang terbakar lebih lambat daripada bagian campuran yang telah tercampur baik.</li><li>Gerak piston menjauh dari TMA menurunkan tekanan dan temperatur gas, sehingga reaksi sisa dapat melambat meskipun pelepasan kalor masih terukur (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</li></ul>
<h4>Definisi &amp; notasi</h4><p><em>Afterburning</em> adalah pelepasan kalor akibat oksidasi yang berlanjut setelah fase pembakaran utama. Sudut engkol dinyatakan dengan θ dalam derajat engkol (°CA), dengan θ = 0°CA pada TMA; ATDC berarti setelah TMA.</p>
<h4>Rumus &amp; prosedur</h4><p>Perkiraan laju pelepasan kalor semu untuk model gas ideal dengan γ konstan dapat ditulis dQ<sub>app</sub>/dθ = [γ/(γ−1)]p(dV/dθ) + [1/(γ−1)]V(dp/dθ). Gunakan tekanan silinder p(θ) dan volume silinder V(θ) tersinkronisasi, lalu identifikasi pelepasan kalor yang berlanjut pada sudut ekspansi. Hasil merupakan estimasi semu, bukan pengukuran langsung laju reaksi kimia (Heywood, 2018).</p>
<h4>Contoh &amp; latihan</h4><p>Jika analisis tekanan menunjukkan pelepasan kalor semu sebesar 8 J/°CA pada 35°CA ATDC, laju terhadap waktu untuk putaran 1.500 min<sup>−1</sup> adalah 8 × 1.500 × 360/60 = 72.000 J/s = 72 kW pada titik sudut tersebut. Latihan: jelaskan dua alasan fisik yang dapat membuat oksidasi sisa bahan bakar berlanjut hingga 35°CA ATDC.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan rancangan injektor, pemodelan rinci penguapan tetesan, ataupun mekanisme kinetika kimia elementer.</p>
<h4>Keterkaitan</h4><p>Hubungkan pola afterburning dengan kinetika jelaga pada subbab B serta posisi pelepasan kalor terhadap TMA pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Menyamakan seluruh pelepasan kalor setelah TMA dengan pembakaran tetesan; keterlambatan tersebut juga dapat mencakup oksidasi campuran gas dan pembakaran zona kaya.</p>
</details>

<details>
<summary><h3>B. Kinetika bersaing antara pembentukan jelaga (soot) dan oksidasi akhir dalam silinder</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah persaingan antara pembentukan partikel jelaga pada zona kaya dan pengurangannya melalui oksidasi sebelum gas meninggalkan silinder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menguraikan faktor kondisi lokal yang membuat jelaga terbentuk, bertahan, atau teroksidasi selama proses pembakaran dan ekspansi.</p>
<h4>Poin bahasan</h4><ul><li>Zona lokal dengan rasio bahan bakar terhadap udara tinggi dan pencampuran terbatas mendukung pembentukan prekursor jelaga, terutama pada pembakaran difusi CI.</li><li>Jelaga dapat teroksidasi ketika bercampur dengan oksidator pada temperatur yang memadai; waktu tinggal dan pencampuran menentukan kesempatan oksidasi.</li><li>Emisi jelaga di gas buang mencerminkan hasil bersih pembentukan, oksidasi, dan transportasi partikel, bukan hanya laju pembentukannya (Heywood, 2018; Turns &amp; Haworth, 2021; Bosch, 2022).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Jelaga adalah partikel karbon yang terbentuk selama pembakaran hidrokarbon. φ menyatakan rasio ekuivalen lokal; φ &gt; 1 menunjukkan campuran lokal kaya terhadap stoikiometri. Waktu tinggal dinyatakan dalam sekon (s).</p>
<h4>Rumus &amp; prosedur</h4><p>Gunakan neraca konseptual dM<sub>s</sub>/dt = ṁ<sub>form</sub> − ṁ<sub>ox</sub> − ṁ<sub>out</sub>, dengan M<sub>s</sub> massa jelaga dalam wilayah kendali (kg), sedangkan ṁ masing-masing menyatakan laju massa (kg/s). Bandingkan tren pembentukan dan oksidasi terhadap sudut engkol, temperatur, φ lokal, serta ketersediaan oksidator; persamaan ini neraca sederhana, bukan korelasi prediktif emisi.</p>
<h4>Contoh &amp; latihan</h4><p>Dalam interval 0,010 s, anggap terbentuk 2,0 mg jelaga dan teroksidasi 1,2 mg, sementara pengeluaran bersih dari wilayah kendali diabaikan. Kenaikan inventori adalah 0,8 mg = 8,0 × 10<sup>−7</sup> kg. Latihan: hitung perubahan inventori jika oksidasi selama interval yang sama meningkat menjadi 2,5 mg.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan model kinetika partikulat, prediksi jumlah partikel, atau prosedur pengukuran emisi di luar silinder.</p>
<h4>Keterkaitan</h4><p>Waktu oksidasi yang tersedia berkaitan dengan afterburning pada subbab A dan temperatur gas buang yang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap temperatur tinggi saja menjamin jelaga habis teroksidasi; oksidator, pencampuran, dan waktu tinggal juga membatasi proses tersebut.</p>
</details>

<details>
<summary><h3>C. Penurunan efisiensi termal akibat pelepasan kalor terlalu jauh setelah TMA (ATDC)</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah pengaruh fase pelepasan kalor terhadap kerja ekspansi ketika sebagian energi dilepas terlambat setelah TMA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menjelaskan hubungan antara sudut pelepasan kalor, tekanan selama ekspansi, dan bagian energi bahan bakar yang dapat dikonversi menjadi kerja.</p>
<h4>Poin bahasan</h4><ul><li>Pelepasan kalor dekat TMA dapat menghasilkan tekanan pada bagian siklus yang menguntungkan bagi ekspansi, sedangkan pelepasan yang bergeser jauh ATDC cenderung memberi tekanan ketika volume silinder sudah lebih besar.</li><li>Kalor yang dilepas terlambat memiliki waktu lebih singkat untuk berkontribusi pada kerja ekspansi sebelum katup buang membuka.</li><li>Hubungan tersebut bersifat kualitatif tanpa menetapkan sudut optimum universal; hasil dipengaruhi kondisi operasi, geometri, dan strategi pembakaran (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Efisiensi termal adalah rasio keluaran kerja terhadap masukan energi bahan bakar untuk batas sistem yang dinyatakan. ATDC menyatakan sudut setelah TMA, dan pelepasan kalor kumulatif Q(θ) dinyatakan dalam joule (J).</p>
<h4>Rumus &amp; prosedur</h4><p>Untuk analisis tekanan, estimasikan dQ<sub>app</sub>/dθ dengan hubungan pada subbab A, lalu hitung Q<sub>app</sub>(θ) melalui integrasi terhadap sudut engkol. Bandingkan fraksi pelepasan kalor pada rentang sudut yang sama dan tekanan saat ekspansi; jangan menyimpulkan perubahan efisiensi hanya dari satu titik tekanan tanpa neraca siklus dan definisi batas sistem.</p>
<h4>Contoh &amp; latihan</h4><p>Misalkan total kalor semu terintegrasi 800 J dan 120 J di antaranya dilepas setelah 40°CA ATDC. Fraksi pelepasan pada bagian tersebut adalah 120/800 = 0,15 atau 15%. Latihan: jika totalnya tetap 800 J tetapi pelepasan setelah 40°CA ATDC menjadi 200 J, berapa fraksinya dan apa kecenderungan kerja ekspansi yang diharapkan secara kualitatif?</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menghitung efisiensi siklus lengkap, kerja poros, IMEP, atau konsumsi bahan bakar spesifik.</p>
<h4>Keterkaitan</h4><p>Pola tekanan dan pelepasan kalor yang diperlukan untuk perbandingan dibahas pada subbab D; konsekuensi temperatur gas buang dibahas pada subbab E.</p>
<h4>Kesalahan umum</h4><p>Menganggap semua kalor yang dilepas setelah TMA tidak menghasilkan kerja; pelepasan tetap dapat memberi kerja, tetapi pengaruhnya bergantung pada posisi relatif terhadap volume dan tekanan silinder.</p>
</details>

<details>
<summary><h3>D. Perbandingan bentuk diagram P-theta dan dQ/dtheta antara motor SI dan CI</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah membaca perbedaan kualitatif jejak tekanan silinder dan laju pelepasan kalor terhadap sudut engkol pada motor SI dan CI.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Mengaitkan bentuk p(θ) dan dQ/dθ dengan karakter pembakaran serta menghindari kesimpulan yang tidak didukung oleh data tekanan.</p>
<h4>Poin bahasan</h4><ul><li>Pada motor SI, rambatan nyala dari busi umumnya menghasilkan pembakaran yang berkembang melintasi ruang bakar; bentuk jejak dipengaruhi fase nyala dan kondisi operasi.</li><li>Pada motor CI, pelepasan kalor dapat mencakup tahap pembakaran awal setelah penyalaan dan pembakaran terkendali pencampuran, sehingga bentuk dQ/dθ dapat lebih lebar atau memiliki beberapa ciri tahap.</li><li>Diagram harus dibandingkan dengan referensi sudut engkol, putaran, beban, dan metode pengolahan tekanan yang setara; bentuknya tidak identik untuk semua mesin (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</li></ul>
<h4>Definisi &amp; notasi</h4><p>P–θ adalah tekanan silinder p terhadap sudut engkol θ. dQ/dθ adalah laju pelepasan kalor semu per derajat engkol, dengan satuan J/°CA; TMA menjadi acuan θ = 0°CA.</p>
<h4>Rumus &amp; prosedur</h4><p>Rekam p(θ) dengan resolusi sudut memadai, tentukan TMA dan volume silinder, lalu hitung turunan dp/dθ dan dV/dθ. Gunakan dQ<sub>app</sub>/dθ = [γ/(γ−1)]p(dV/dθ) + [1/(γ−1)]V(dp/dθ) dengan γ konstan sebagai pendekatan. Terapkan penyaringan yang terdokumentasi karena diferensiasi tekanan memperkuat derau, dan nyatakan asumsi analisis (Heywood, 2018).</p>
<h4>Contoh &amp; latihan</h4><p>Pada putaran 2.000 min<sup>−1</sup>, satu derajat engkol berlangsung 60/(2.000 × 360) = 8,33 × 10<sup>−5</sup> s. Jika puncak dQ/dθ sebesar 6 J/°CA, laju energi sesaat yang bersesuaian adalah sekitar 72 kW. Latihan: jelaskan mengapa puncak tekanan tidak harus bertepatan dengan puncak dQ/dθ.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan prosedur kalibrasi sensor, algoritma penyaringan khusus, atau metode kontrol ECU.</p>
<h4>Keterkaitan</h4><p>Interpretasi dQ/dθ menerapkan konsep afterburning subbab A dan menjadi dasar evaluasi keterlambatan pelepasan kalor pada subbab C.</p>
<h4>Kesalahan umum</h4><p>Membandingkan diagram tanpa menyamakan acuan TMA, skala sudut, dan kondisi operasi, atau menafsirkan dQ/dθ semu sebagai laju reaksi kimia langsung.</p>
</details>

<details>
<summary><h3>E. Evaluasi dampak timing injeksi terhadap suhu gas buang dan beban termal katup</h3></summary>
<p><strong>Catatan:</strong> Fokus subbab ini adalah menilai bagaimana perubahan waktu injeksi menggeser pembakaran dan memengaruhi suhu gas buang serta paparan termal katup.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4><p>Menyusun evaluasi berbasis pengukuran untuk membandingkan perubahan timing injeksi tanpa menganggap arah dampaknya selalu sama pada setiap mesin.</p>
<h4>Poin bahasan</h4><ul><li>Perubahan waktu injeksi mengubah kondisi pencampuran dan waktu terjadinya pelepasan kalor; pengaruhnya bergantung pada rancangan ruang bakar dan keadaan operasi.</li><li>Pembakaran yang lebih terlambat dapat menyisakan lebih banyak pelepasan kalor selama ekspansi dan berpotensi menaikkan temperatur gas buang, tetapi hasil aktual perlu diukur.</li><li>Beban termal katup ditentukan oleh riwayat temperatur, perpindahan kalor, dan siklus operasi; suhu gas buang saja bukan ukuran langsung temperatur katup (Heywood, 2018; Bosch, 2022; Stone, 2012).</li></ul>
<h4>Definisi &amp; notasi</h4><p>Timing injeksi adalah sudut engkol saat injeksi dimulai atau saat kejadian injeksi yang didefinisikan dalam pengujian. Suhu gas buang T<sub>exh</sub> dinyatakan dalam kelvin (K) atau derajat Celsius (°C) dengan skala disebutkan; T<sub>valve</sub> menyatakan temperatur katup yang diukur atau diperkirakan.</p>
<h4>Rumus &amp; prosedur</h4><p>Bandingkan dua atau lebih setelan timing sambil mempertahankan putaran, beban, temperatur masuk, dan kondisi bahan bakar yang setara. Catat tekanan silinder, T<sub>exh</sub>, serta—bila tersedia—T<sub>valve</sub> atau indikator termal tervalidasi; laporkan ketidakpastian dan kondisi pengukuran. Nyatakan perubahan ΔT<sub>exh</sub> = T<sub>exh,2</sub> − T<sub>exh,1</sub> dalam kelvin, yang secara numerik sama dengan perubahan dalam °C.</p>
<h4>Contoh &amp; latihan</h4><p>Pada kondisi uji setara, T<sub>exh</sub> berubah dari 700 °C menjadi 735 °C setelah timing injeksi diubah. Perubahannya +35 K. Latihan: sebutkan dua variabel selain timing injeksi yang harus dikendalikan sebelum mengaitkan perubahan suhu tersebut dengan perubahan beban termal katup.</p>
<h4>Batas Cakupan</h4><p>Subbab ini tidak memberi peta timing universal, batas temperatur aman komponen, atau prosedur pengendalian injeksi; keputusan tersebut memerlukan data mesin dan spesifikasi yang sesuai.</p>
<h4>Keterkaitan</h4><p>Gunakan diagram tekanan dan pelepasan kalor pada subbab D untuk menelusuri pergeseran fase pembakaran, lalu hubungkan dengan afterburning pada subbab A.</p>
<h4>Kesalahan umum</h4><p>Menyimpulkan temperatur katup hanya dari temperatur gas buang, atau mengubah beberapa parameter uji sekaligus sehingga dampak timing injeksi tidak dapat dipisahkan.</p>
</details>
</details>

<details>
<summary><h2>Bab 16: Pengaruh Turbulensi, Swirl, Tumble, dan Squish terhadap Laju Nyala</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana gerak aliran di dalam silinder membentuk turbulensi dan memengaruhi laju propagasi nyala, tanpa mengulang uraian siklus ideal atau dasar sistem pemasukan bahan bakar. Pembahasan dibatasi pada definisi aliran, mekanisme alih skala, kompromi desain, dan perhitungan sederhana yang dapat ditelusuri satuannya.</p>

<details>
<summary><h3>A. Definisi aliran makro silinder: swirl, tumble, dan squish serta ukuran non-dimensionalnya</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menetapkan istilah, arah gerak, dan konvensi ukuran aliran makro yang dipakai dalam bab.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Membedakan swirl, tumble, dan squish berdasarkan sumbu serta penyebab geometrinya, lalu mengenali rasio non-dimensional yang lazim dipakai untuk membandingkan gerak tersebut antar kondisi mesin.</p>
<h4>Poin bahasan</h4>
<ul>
<li><strong>Swirl</strong> ialah gerak berputar muatan di sekitar sumbu silinder, umumnya terbentuk oleh arah saluran masuk dan geometri port.</li>
<li><strong>Tumble</strong> ialah gerak pusaran besar dengan sumbu yang kira-kira melintang terhadap sumbu silinder; geraknya dapat berubah bentuk selama piston bergerak.</li>
<li><strong>Squish</strong> ialah aliran radial yang terdorong dari celah sempit di sekitar tepi piston menuju ruang yang lebih terbuka ketika piston mendekati titik mati atas (TMA).</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Kecepatan sudut rata-rata swirl dilambangkan dengan <em>ω</em><sub>s</sub>, sedangkan kecepatan sudut poros engkol dengan <em>ω</em><sub>e</sub>. Dengan konvensi yang dipakai di sini, rasio swirl adalah <em>R</em><sub>s</sub> = <em>ω</em><sub>s</sub>/<em>ω</em><sub>e</sub>. Rasio tumble dapat didefinisikan serupa menggunakan komponen kecepatan sudut tumble, tetapi nilai hasil pengukuran bergantung pada metode, bidang ukur, dan konvensi sumbu. Intensitas turbulensi dinyatakan sebagai <em>u′</em>/<em>U</em><sub>p</sub>, dengan <em>u′</em> sebagai skala kecepatan fluktuasi turbulen dan <em>U</em><sub>p</sub> sebagai kecepatan rata-rata piston. Definisi serta metode ukur perlu dinyatakan bersama hasil (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk rasio swirl berdasarkan kecepatan sudut, hitung <em>R</em><sub>s</sub> = <em>ω</em><sub>s</sub>/<em>ω</em><sub>e</sub> menggunakan satuan sudut dan waktu yang sama pada pembilang serta penyebut. Jika data diberikan sebagai putaran per menit, kedua kecepatan sudut dapat dikonversi dengan <em>ω</em> = 2π<em>N</em>/60. Rasio ini bukan besaran universal tanpa keterangan teknik pengukuran; angka dari rig aliran, model, atau mesin hidup tidak boleh dibandingkan begitu saja (Heywood, 2018; Stone, 2012).</p>
<h4>Contoh &amp; latihan</h4>
<p>Jika <em>ω</em><sub>s</sub> = 120 rad/s dan <em>ω</em><sub>e</sub> = 240 rad/s, maka <em>R</em><sub>s</sub> = 120/240 = 0,50. Latihan: pada kondisi yang sama, hitung rasio swirl jika kecepatan sudut aliran menjadi 180 rad/s, lalu jelaskan mengapa perbandingan dengan hasil rig lain memerlukan keterangan metode ukur.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menetapkan satu prosedur pengukuran sebagai standar universal dan tidak membahas rancangan saluran masuk secara terperinci. Konvensi rasio yang dilaporkan harus mengikuti sumber atau metode uji yang digunakan.</p>
<h4>Keterkaitan</h4>
<p>Definisi ini menjadi dasar pembahasan peluruhan tumble pada Subbab B, peran swirl pada mesin diesel pada Subbab C, dan hubungan intensitas turbulensi dengan kecepatan piston pada Subbab F.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan swirl dengan tumble, menganggap squish sebagai pusaran berputar, atau menyajikan rasio swirl tanpa menyebut definisi dan cara pengukurannya.</p>
</details>

<details>
<summary><h3>B. Mekanisme peluruhan pusaran tumble menjadi turbulensi skala kecil menjelang TMA</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menelusuri bagaimana pusaran tumble berskala besar dapat kehilangan keteraturan dan menyumbang fluktuasi aliran ketika piston mendekati TMA.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menjelaskan hubungan antara gerak tumble berskala besar, perubahan geometri ruang bakar, dan terbentuknya gerak turbulen berskala lebih kecil tanpa menyamakan kedua fenomena tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Gerak piston dan penyempitan ruang di dekat TMA mengubah bentuk serta lokasi pusaran tumble.</li>
<li>Interaksi pusaran dengan dinding, mahkota piston, dan aliran lain dapat mendeformasi serta memecah struktur aliran besar.</li>
<li>Fluktuasi kecepatan yang dihasilkan dapat meningkatkan pengangkutan dan peregangan nyala, tetapi besar pengaruhnya bergantung pada kondisi operasi dan ruang bakar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Tumble adalah gerak koheren berskala ruang bakar; turbulensi merujuk pada fluktuasi kecepatan yang tidak teratur pada berbagai skala. Peluruhan tumble di sini berarti berkurangnya keteraturan gerak pusaran besar dan transfer energinya ke gerak yang lebih kecil, bukan hilangnya seluruh gerak fluida. Simbol <em>u′</em> menyatakan skala kecepatan fluktuasi turbulen. Hubungan ini merupakan gambaran aliran, bukan rumus yang menetapkan satu laju pembakaran untuk semua mesin (Heywood, 2018; Stone, 2012; Turns &amp; Haworth, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Untuk analisis sederhana, bandingkan komponen kecepatan terukur pada waktu atau sudut engkol berbeda dan pisahkan gerak rata-rata dari fluktuasinya dengan metode yang dinyatakan. Amati apakah gerak tumble koheren melemah ketika piston mendekati TMA dan apakah tingkat fluktuasi meningkat. Pengukuran berulang diperlukan karena aliran silinder bervariasi antarsiklus; tanpa data tersebut, uraian peluruhan bersifat kualitatif (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan pengukuran pada dua posisi engkol menunjukkan kecepatan karakteristik tumble turun dari 8 m/s menjadi 3 m/s, sementara skala fluktuasi yang terukur naik dari 1 m/s menjadi 2 m/s. Data itu konsisten dengan pelemahan gerak koheren dan peningkatan fluktuasi, tetapi belum membuktikan hubungan sebab-akibat tanpa metode pemisahan aliran yang memadai. Latihan: sebutkan dua pengukuran tambahan yang diperlukan untuk menguji interpretasi tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menurunkan persamaan turbulensi lengkap, tidak memodelkan kimia pembakaran, dan tidak memprediksi laju nyala numerik dari ukuran tumble saja.</p>
<h4>Keterkaitan</h4>
<p>Peluruhan aliran tumble menjelaskan salah satu jalur pembentukan turbulensi yang memengaruhi propagasi nyala; konsekuensi terhadap pertukaran kalor dan efisiensi dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tumble dan turbulensi sebagai sinonim, atau menyimpulkan bahwa kenaikan satu ukuran tumble selalu menaikkan laju nyala pada semua kondisi mesin.</p>
</details>

<details>
<summary><h3>C. Peran rasio swirl pada pencampuran udara-bahan bakar motor diesel injeksi langsung</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menghubungkan swirl dengan pencampuran semprotan bahan bakar dan udara pada motor diesel injeksi langsung, tanpa mengulang uraian komponen atau strategi dasar sistem injeksi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menilai peran rasio swirl sebagai salah satu parameter aliran yang memengaruhi pencampuran, sambil mengenali bahwa hasilnya bergantung pada interaksi dengan semprotan dan geometri ruang bakar.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Swirl menggerakkan udara melingkar di ruang bakar dan dapat memengaruhi distribusi udara di sekitar semprotan.</li>
<li>Perubahan rasio swirl dapat mengubah pencampuran lokal, tetapi dampaknya berinteraksi dengan kondisi aliran, geometri, dan kondisi operasi.</li>
<li>Rasio swirl perlu ditafsirkan bersama data pembakaran dan emisi yang relevan; satu nilai rasio tidak cukup untuk menetapkan mutu pencampuran.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Rasio swirl <em>R</em><sub>s</sub> pada subbab ini menggunakan definisi <em>ω</em><sub>s</sub>/<em>ω</em><sub>e</sub> sebagaimana ditetapkan pada Subbab A. Motor diesel injeksi langsung memiliki pembentukan campuran di dalam silinder; uraian di sini membahas dampak aliran udara, bukan tata cara injeksi. Rujukan karakteristik mesin dan sistem pembakaran mengikuti Heywood (2018), Stone (2012), Pulkrabek (2014), dan Bosch (2022).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Bandingkan kondisi dengan rasio swirl berbeda hanya jika definisi, kondisi operasi, geometri, dan metode ukur dapat disejajarkan. Catat setidaknya rasio swirl, kondisi putaran dan beban, serta indikator pencampuran atau pembakaran yang dipakai dalam pengujian. Jangan mengubah korelasi empiris dari satu konfigurasi menjadi hukum umum tanpa validasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada putaran poros engkol 1.800 rpm, kecepatan sudut poros adalah 2π(1.800/60) = 188,5 rad/s. Jika kecepatan sudut swirl terukur 94,2 rad/s, rasio swirl menurut konvensi bab ini adalah 94,2/188,5 ≈ 0,50. Latihan: jelaskan mengapa angka tersebut belum cukup untuk menyatakan bahwa pencampuran pada mesin itu lebih baik daripada mesin dengan rasio swirl 0,40.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak membahas detail konstruksi injektor, tekanan injeksi, atau optimasi semprotan; materi tersebut berada di luar fokus bab. ASTM D613 dan SAE J548/J549 tidak digunakan sebagai dasar penetapan rasio swirl, karena ruang lingkupnya bukan definisi umum rasio aliran silinder.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menerapkan definisi swirl dari Subbab A dan melengkapi pembahasan pengaruh turbulensi terhadap nyala dengan contoh mesin diesel injeksi langsung.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kenaikan rasio swirl selalu memperbaiki pencampuran, atau membandingkan angka swirl yang diperoleh dengan definisi dan kondisi uji berbeda.</p>
</details>

<details>
<summary><h3>D. Geometri area squish dan kecepatan jet radial untuk mempercepat propagasi nyala</h3></summary>
<p><strong>Catatan:</strong> Subbab ini menguraikan cara celah squish membentuk aliran radial menjelang TMA dan bagaimana aliran itu dapat berinteraksi dengan turbulensi serta nyala.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghubungkan luas area squish dan laju perubahan volume celah dengan perkiraan sederhana kecepatan aliran radial, serta mengidentifikasi batas pendekatan tersebut.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Area squish terbentuk oleh bagian piston dan kepala silinder yang saling berdekatan pada posisi mendekati TMA.</li>
<li>Penyempitan celah mendorong gas menuju bagian ruang bakar yang lebih terbuka dan menghasilkan aliran radial.</li>
<li>Jet radial dapat meningkatkan gerak dan pencampuran lokal, tetapi pengaruh pada propagasi nyala bergantung pada arah aliran, waktu, dan konfigurasi ruang bakar.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><em>A</em><sub>s</sub> adalah luas proyeksi area squish, <em>h</em> adalah tinggi celah, dan <em>Q</em> adalah laju alir volumetrik yang diperkirakan keluar dari celah. Model ideal sederhana memakai konservasi volume, <em>Q</em> ≈ <em>A</em><sub>s</sub>|d<em>h</em>/d<em>t</em>|, serta kecepatan rata-rata pada area keluar <em>A</em><sub>out</sub>, <em>U</em><sub>r</sub> ≈ <em>Q</em>/<em>A</em><sub>out</sub>. Kecepatan sebenarnya dapat berbeda akibat kompresibilitas, kebocoran aliran, dan bentuk geometri (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Tentukan luas area squish, perubahan tinggi celah terhadap waktu, dan luas efektif jalur keluar. Hitung <em>Q</em> dengan pendekatan kinematik, lalu bagi dengan <em>A</em><sub>out</sub> untuk memperoleh estimasi <em>U</em><sub>r</sub>. Untuk kaitan dengan laju nyala, gunakan estimasi ini sebagai deskripsi aliran saja; laju nyala juga memerlukan data kondisi campuran, temperatur, serta turbulensi yang tidak ditentukan oleh rumus geometri tersebut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Misalkan <em>A</em><sub>s</sub> = 0,004 m², |d<em>h</em>/d<em>t</em>| = 0,20 m/s, dan <em>A</em><sub>out</sub> = 0,001 m². Maka <em>Q</em> ≈ 0,004 × 0,20 = 0,0008 m³/s, sehingga <em>U</em><sub>r</sub> ≈ 0,0008/0,001 = 0,8 m/s. Latihan: hitung kecepatan estimasi jika luas keluar menjadi 0,0008 m² dan nilai lain tetap.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan ini merupakan estimasi aliran rata-rata dan tidak menyelesaikan medan kecepatan tiga dimensi. Subbab ini tidak menetapkan ukuran celah optimum atau menjamin bahwa jet radial tertentu mempercepat nyala dalam setiap desain.</p>
<h4>Keterkaitan</h4>
<p>Aliran squish dapat berkontribusi pada gerak turbulen yang dibahas pada Subbab B dan pada kompromi rugi kalor serta efisiensi yang dibahas pada Subbab E.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap kecepatan piston sama dengan kecepatan jet radial, atau memakai luas piston sebagai luas keluar tanpa memeriksa jalur aliran yang sebenarnya.</p>
</details>

<details>
<summary><h3>E. Kompromi antara intensitas turbulensi tinggi, efisiensi volumetrik, dan rugi kalor dinding</h3></summary>
<p><strong>Catatan:</strong> Subbab ini membahas mengapa peningkatan gerak turbulen untuk mendukung pembakaran harus dinilai bersama pengisian silinder dan perpindahan kalor ke dinding.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mengidentifikasi hubungan desain yang perlu dievaluasi ketika intensitas turbulensi dinaikkan, tanpa menganggap satu sasaran kinerja dapat dioptimalkan secara terpisah dari sasaran lain.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Turbulensi dapat meningkatkan pengangkutan dan peregangan nyala, tetapi manfaatnya bergantung pada kondisi pembakaran dan skala aliran.</li>
<li>Perubahan geometri saluran atau ruang bakar untuk membentuk gerak aliran dapat memengaruhi hambatan aliran masuk dan pengisian silinder.</li>
<li>Aliran yang memperkuat pencampuran juga dapat memengaruhi pertukaran kalor ke dinding; besarnya perlu dinilai dengan pengukuran atau model yang sesuai.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p>Efisiensi volumetrik menggambarkan tingkat pengisian udara relatif terhadap acuan volume langkah dan kondisi referensi yang dinyatakan. Rugi kalor dinding adalah perpindahan energi dari gas ke permukaan ruang bakar. Intensitas turbulensi dinyatakan di sini sebagai <em>u′</em>/<em>U</em><sub>p</sub>. Ketiganya merupakan indikator berbeda; tidak ada satu rasio sederhana yang mengubahnya menjadi ukuran kinerja tunggal (Heywood, 2018; Stone, 2012; Pulkrabek, 2014; Turns &amp; Haworth, 2021).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Susun perbandingan pada kondisi putaran, beban, dan temperatur yang sepadan. Catat intensitas turbulensi dengan definisi pengukuran yang jelas, efisiensi volumetrik dengan acuan yang dinyatakan, serta indikator rugi kalor yang dapat diukur atau dihitung memakai model tervalidasi. Evaluasi perubahan bersama-sama; jangan menyimpulkan perbaikan hanya dari kenaikan <em>u′</em> atau dari perubahan laju nyala saja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dalam uji perbandingan, konfigurasi X menunjukkan <em>u′</em>/<em>U</em><sub>p</sub> = 0,20 dan efisiensi volumetrik 0,88, sedangkan konfigurasi Y menunjukkan 0,25 dan 0,85. Angka tersebut menunjukkan intensitas relatif lebih tinggi dan efisiensi volumetrik lebih rendah pada Y, tetapi belum cukup untuk menyimpulkan perubahan rugi kalor atau hasil bersih. Latihan: sebutkan dua besaran tambahan yang perlu diukur sebelum memilih konfigurasi.</p>
<h4>Batas Cakupan</h4>
<p>Subbab ini tidak menghitung efisiensi termal, daya, atau konsumsi bahan bakar; besaran tersebut dibahas pada bagian lain buku. Tidak ada nilai optimum universal yang ditetapkan karena hasil bergantung pada mesin, kondisi operasi, dan metode evaluasi.</p>
<h4>Keterkaitan</h4>
<p>Subbab ini menyatukan pengaruh aliran tumble dan squish dari Subbab B dan D serta menyiapkan pembacaan kuantitatif intensitas turbulensi pada Subbab F.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan turbulensi tinggi dengan efisiensi tinggi, atau mengabaikan pengaruh geometri terhadap pengisian dan perpindahan kalor ke dinding.</p>
</details>

<details>
<summary><h3>F. Perhitungan sederhana angka swirl dan intensitas turbulensi terhadap kecepatan piston</h3></summary>
<p><strong>Catatan:</strong> Subbab ini memberikan prosedur hitung ringkas untuk memperoleh rasio swirl dan intensitas turbulensi relatif terhadap kecepatan piston, dengan asumsi yang dinyatakan terbuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Menghitung rasio swirl dari kecepatan sudut aliran dan poros, serta menghitung rasio intensitas fluktuasi terhadap kecepatan piston rata-rata untuk satu kondisi operasi.</p>
<h4>Poin bahasan</h4>
<ul>
<li>Rasio swirl membandingkan kecepatan sudut aliran dengan kecepatan sudut poros engkol menurut konvensi yang digunakan.</li>
<li>Kecepatan piston rata-rata dihitung dari langkah piston dan putaran poros; nilai ini bukan kecepatan piston sesaat.</li>
<li>Intensitas turbulensi relatif memakai <em>u′</em> dibagi kecepatan piston rata-rata, dan harus dilaporkan bersama definisi <em>u′</em>.</li>
</ul>
<h4>Definisi &amp; notasi</h4>
<p><em>N</em> ialah putaran poros dalam putaran per menit, <em>S</em> ialah langkah piston dalam meter, <em>ω</em><sub>e</sub> ialah kecepatan sudut poros dalam rad/s, dan <em>U</em><sub>p</sub> ialah kecepatan piston rata-rata dalam m/s. Untuk satu putaran poros per siklus mekanis poros, <em>ω</em><sub>e</sub> = 2π<em>N</em>/60 dan <em>U</em><sub>p</sub> = 2<em>S</em><em>N</em>/60. Rasio swirl <em>R</em><sub>s</sub> = <em>ω</em><sub>s</sub>/<em>ω</em><sub>e</sub>, sedangkan intensitas turbulensi relatif <em>I</em> = <em>u′</em>/<em>U</em><sub>p</sub> (Heywood, 2018; Stone, 2012; Pulkrabek, 2014).</p>
<h4>Rumus &amp; prosedur</h4>
<p>Ubah putaran ke satuan per detik dengan membagi <em>N</em> oleh 60. Hitung <em>ω</em><sub>e</sub> dan <em>U</em><sub>p</sub> dari rumus di atas. Bagi kecepatan sudut swirl terukur dengan <em>ω</em><sub>e</sub> untuk memperoleh <em>R</em><sub>s</sub>, lalu bagi skala fluktuasi <em>u′</em> dengan <em>U</em><sub>p</sub> untuk memperoleh <em>I</em>. Pastikan satuan konsisten dan nyatakan apakah <em>u′</em> merupakan nilai RMS atau ukuran lain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk mesin berlangkah <em>S</em> = 0,092 m pada <em>N</em> = 2.500 rpm, <em>ω</em><sub>s</sub> = 183 rad/s, dan <em>u′</em> = 3,8 m/s: <em>ω</em><sub>e</sub> = 2π(2.500/60) = 261,8 rad/s; <em>R</em><sub>s</sub> = 183/261,8 ≈ 0,70. Kecepatan piston rata-rata adalah <em>U</em><sub>p</sub> = 2(0,092)(2.500/60) = 7,67 m/s, sehingga <em>I</em> = 3,8/7,67 ≈ 0,50. Latihan: hitung <em>U</em><sub>p</sub> dan <em>I</em> pada 4.000 rpm jika langkah tetap 0,092 m dan <em>u′</em> naik menjadi 6,1 m/s.</p>
<h4>Batas Cakupan</h4>
<p>Kecepatan piston yang dihitung adalah nilai rata-rata sepanjang langkah, bukan kecepatan sesaat pada sudut engkol tertentu. Rasio hasil hitung tidak memprediksi laju nyala secara langsung dan tidak menggantikan pengukuran aliran atau validasi model.</p>
<h4>Keterkaitan</h4>
<p>Perhitungan ini menggunakan definisi Subbab A dan menyediakan angka pembanding untuk pembahasan kompromi pada Subbab E. Interpretasi harus mempertimbangkan mekanisme aliran pada Subbab B, C, dan D.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan putaran dalam rpm langsung tanpa konversi, menyamakan kecepatan piston rata-rata dengan kecepatan sesaat, atau melaporkan intensitas turbulensi tanpa menjelaskan cara memperoleh <em>u′</em>.</p>
</details>
</details>

<details>
<summary><h2>Bab 17: Pengaruh Suhu Muatan, Tekanan, dan Rasio Kompresi terhadap Pembakaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana rasio kompresi, keadaan muatan, dan perpindahan panas memengaruhi kondisi termal sebelum serta selama pembakaran. Pembahasan dibatasi pada proses pembakaran di dalam silinder, bukan analisis siklus ideal, sistem pembentukan campuran, pengendalian elektronik, atau perhitungan kinerja mesin.</p>

  <details>
  <summary><h3>A. Kenaikan suhu dan tekanan kompresi politropik sebagai fungsi rasio kompresi geometris</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menghubungkan rasio kompresi geometris dengan perkiraan suhu dan tekanan pada akhir kompresi, sambil menjelaskan batas pendekatan politropik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara membuat perkiraan awal keadaan muatan pada akhir kompresi dengan model politropik dan menafsirkan pengaruh perubahan rasio kompresi.</p>
  <h4>Poin bahasan</h4><ul><li>Rasio kompresi geometris ditentukan oleh volume silinder pada titik mati bawah dan volume ruang bakar pada titik mati atas.</li><li>Dalam pendekatan politropik, hubungan suhu dan tekanan bergantung pada eksponen politropik, yang merangkum pengaruh perpindahan panas serta sifat proses yang dimodelkan.</li><li>Nilai hasil perhitungan adalah perkiraan; suhu dan tekanan nyata juga dipengaruhi oleh kebocoran, pemanasan dinding, katup, komposisi muatan, dan perubahan sifat gas.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio kompresi geometris adalah <em>r</em> = <em>V</em><sub>BDC</sub>/<em>V</em><sub>TDC</sub>, dengan <em>V</em><sub>BDC</sub> volume silinder saat titik mati bawah dan <em>V</em><sub>TDC</sub> volume saat titik mati atas. <em>T</em><sub>1</sub> dan <em>p</em><sub>1</sub> menyatakan suhu mutlak dan tekanan absolut pada awal kompresi; <em>T</em><sub>2</sub> dan <em>p</em><sub>2</sub> menyatakan nilai perkiraannya pada akhir kompresi; <em>n</em> adalah eksponen politropik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model muatan tertutup dengan <em>pV</em><sup>n</sup> = konstan dan pendekatan gas ideal, gunakan <em>T</em><sub>2</sub>/<em>T</em><sub>1</sub> = <em>r</em><sup><em>n</em>−1</sup> serta <em>p</em><sub>2</sub>/<em>p</em><sub>1</sub> = <em>r</em><sup><em>n</em></sup>. Tentukan dahulu keadaan awal absolut, pilih <em>n</em> yang sesuai dengan data atau tujuan perkiraan, lalu hitung kedua rasio. Jangan menyamakan <em>n</em> dengan konstanta universal: perpindahan panas dan kondisi operasi dapat mengubah nilai efektifnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi, ambil <em>T</em><sub>1</sub> = 300 K, <em>p</em><sub>1</sub> = 100 kPa absolut, <em>r</em> = 10, dan <em>n</em> = 1,32. Model menghasilkan <em>T</em><sub>2</sub> ≈ 627 K dan <em>p</em><sub>2</sub> ≈ 2,09 MPa absolut. Angka ini merupakan hasil model, bukan nilai yang dijamin untuk mesin tertentu. <strong>Latihan:</strong> Dengan <em>T</em><sub>1</sub> = 295 K, <em>p</em><sub>1</sub> = 95 kPa absolut, <em>r</em> = 9, dan <em>n</em> = 1,30, hitung perkiraan <em>T</em><sub>2</sub> dan <em>p</em><sub>2</sub>; nyatakan asumsi model.</p>
  <h4>Batas Cakupan</h4><p>Rumus ini bukan simulasi siklus lengkap dan tidak menghitung pembukaan katup, aliran masuk, kebocoran, pembakaran, atau perubahan komposisi gas. Penetapan eksponen politropik untuk suatu mesin memerlukan dasar pengukuran atau model yang sesuai; rumus ini tidak menetapkan satu nilai baku untuk semua mesin (Heywood, 2018; Stone, 2012).</p>
  <h4>Keterkaitan</h4><p>Perkiraan keadaan akhir kompresi menjadi konteks bagi pengaruh suhu muatan terhadap pembakaran SI pada Subbab B dan bagi penguapan serta ignition delay pada mesin CI di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan tekanan ukur sebagai tekanan absolut, mencampuradukkan rasio kompresi geometris dengan tekanan kompresi, atau menganggap suhu hasil politropik sebagai pengukuran langsung di dalam silinder.</p>
  </details>

  <details>
  <summary><h3>B. Dampak suhu muatan awal terhadap kecepatan nyala laminar dan kecenderungan knocking SI</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membahas arah perubahan kecepatan nyala laminar dan kecenderungan knocking ketika suhu campuran sebelum pembakaran berubah, tanpa membahas strategi pengendalian knock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan keterkaitan suhu muatan awal dengan perambatan nyala premixed dan kondisi gas ujung yang dapat memicu knocking pada mesin SI.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan nyala laminar bergantung pada suhu, tekanan, komposisi campuran, dan pengenceran; pengaruh suhu tidak boleh dipisahkan dari keadaan campuran lainnya.</li><li>Kenaikan suhu awal umumnya menaikkan kecepatan nyala laminar pada rentang kondisi tertentu, tetapi kecenderungan knocking juga dapat meningkat karena gas ujung lebih panas dan reaksi pra-nyalanya berlangsung lebih cepat.</li><li>Knocking merupakan pembakaran sendiri gas ujung yang menghasilkan osilasi tekanan; kecepatan nyala laminar bukan ukuran langsung intensitas knocking.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>S</em><sub>L</sub> adalah kecepatan nyala laminar terhadap campuran belum terbakar dalam kondisi acuan yang ditentukan. <em>T</em><sub>u</sub> dan <em>p</em><sub>u</sub> adalah suhu dan tekanan campuran belum terbakar; indeks “ref” menandai kondisi acuan. Gas ujung adalah bagian campuran yang belum dilalui nyala utama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perbandingan terbatas pada campuran dan rentang kondisi yang sesuai, dapat digunakan korelasi empiris berbentuk <em>S</em><sub>L</sub>/<em>S</em><sub>L,ref</sub> ≈ (<em>T</em><sub>u</sub>/<em>T</em><sub>ref</sub>)<sup>α</sup>(<em>p</em><sub>u</sub>/<em>p</em><sub>ref</sub>)<sup>β</sup>, dengan <em>α</em> dan <em>β</em> ditentukan dari data untuk bahan bakar, komposisi, serta rentang yang relevan. Untuk menilai kecenderungan knocking, bandingkan keadaan gas ujung dan waktu tinggalnya sebelum nyala mencapai daerah tersebut; jangan menyimpulkan batas knocking hanya dari nilai <em>S</em><sub>L</sub> (Heywood, 2018; Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika korelasi teruji pada rentang tertentu memberi <em>α</em> = 1,8, kenaikan suhu akhir kompresi dari 600 K menjadi 660 K, dengan faktor lain tetap, memberi rasio perkiraan <em>S</em><sub>L,2</sub>/<em>S</em><sub>L,1</sub> = (660/600)<sup>1,8</sup> ≈ 1,19. Ini hanya ilustrasi sensitivitas suhu, bukan nilai universal atau prediksi batas knocking. <strong>Latihan:</strong> Untuk nilai <em>α</em> yang sama, hitung perubahan relatif <em>S</em><sub>L</sub> jika suhu naik dari 310 K menjadi 325 K; sebutkan dua alasan hasil itu tidak cukup untuk menetapkan batas knocking mesin.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merinci mutu antiketuk bahan bakar, sensor, pengolahan sinyal, atau kalibrasi kendali. Hubungan empiris kecepatan nyala hanya berlaku sesuai kondisi dan data yang mendasarinya (Stone, 2012; Turns &amp; Haworth, 2021).</p>
  <h4>Keterkaitan</h4><p>Suhu muatan yang dipengaruhi keadaan kompresi pada Subbab A juga dipengaruhi pendinginan muatan dan suhu dinding, yang dibahas pada Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nyala lebih cepat selalu berarti knocking lebih ringan, atau menganggap kenaikan suhu hanya memengaruhi kecepatan nyala tanpa mengubah reaktivitas gas ujung dan waktu yang tersedia bagi pembakaran sendiri.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh tekanan puncak kompresi pada laju penguapan droplet dan ignition delay CI</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menelaah kaitan tekanan dan keadaan termal udara terkompresi dengan penguapan droplet serta ignition delay pada mesin CI, tanpa menguraikan perangkat injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa tekanan saja tidak cukup untuk menentukan laju penguapan maupun ignition delay, serta membedakan penguapan dari keterlambatan kimia penyalaan.</p>
  <h4>Poin bahasan</h4><ul><li>Penguapan droplet bergantung pada suhu gas, perpindahan panas dan massa, tekanan, ukuran droplet, serta sifat bahan bakar.</li><li>Pendekatan hukum <em>D</em><sup>2</sup> menyatakan bahwa kuadrat diameter droplet dapat berkurang mendekati linear terhadap waktu pada kondisi ideal tertentu; konstanta laju tidak tetap untuk semua kondisi.</li><li>Ignition delay mencakup tahap fisik, seperti pemanasan dan pencampuran, serta tahap kimia sebelum pelepasan panas yang terukur; pengaruh tekanan harus dinilai bersama suhu dan kondisi bahan bakar.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>D</em> adalah diameter droplet dan <em>K</em> adalah konstanta laju penguapan dalam pendekatan hukum <em>D</em><sup>2</sup>, dengan satuan m²/s jika diameter dinyatakan dalam meter dan waktu dalam sekon. Ignition delay adalah selang waktu antara awal proses yang ditetapkan sebagai acuan dan awal pembakaran yang ditentukan menurut kriteria pengukuran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dalam pendekatan sederhana, <em>D</em><sup>2</sup>(<em>t</em>) = <em>D</em><sub>0</sub><sup>2</sup> − <em>Kt</em>, sehingga waktu penguapan hingga diameter nol diperkirakan sebagai <em>t</em><sub>evap</sub> = <em>D</em><sub>0</sub><sup>2</sup>/<em>K</em>. Gunakan bentuk ini hanya sebagai model idealisasi; tetapkan kondisi gas dan batas model sebelum membandingkan <em>K</em>. Untuk ignition delay CI, bandingkan data pada suhu, tekanan, komposisi, dan definisi awal-akhir pengukuran yang sama. Kenaikan suhu udara terkompresi lazimnya mempercepat proses persiapan dan reaksi penyalaan, sedangkan perubahan tekanan dapat memengaruhi keduanya; arah serta besar pengaruhnya bergantung pada kondisi (Heywood, 2018; Pulkrabek, 2014; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk droplet awal berdiameter 40 µm (4,0 × 10<sup>−5</sup> m) dan konstanta ilustratif <em>K</em> = 1,0 × 10<sup>−6</sup> m²/s, pendekatan hukum <em>D</em><sup>2</sup> memberi <em>t</em><sub>evap</sub> = 1,6 × 10<sup>−3</sup> s, atau 1,6 ms. Nilai ini bukan prediksi universal untuk droplet bahan bakar dalam silinder. <strong>Latihan:</strong> Jika diameter awal menjadi 20 µm dan <em>K</em> tetap, hitung waktu model; jelaskan mengapa hasil itu tidak sama dengan ignition delay mesin CI.</p>
  <h4>Batas Cakupan</h4><p>Tekanan puncak kompresi tidak boleh diperlakukan sebagai satu-satunya penentu penguapan atau ignition delay; keadaan lokal saat injeksi dan pembakaran berubah terhadap waktu. Subbab ini tidak membahas rancangan injektor atau penentuan angka mutu bahan bakar melalui metode uji cetane (ASTM D613, 2023).</p>
  <h4>Keterkaitan</h4><p>Rasio kompresi CI pada Subbab D turut membentuk keadaan udara sebelum pembakaran, sedangkan pendinginan muatan dan suhu cairan pendingin pada Subbab E dapat mengubah suhu awal proses.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan ignition delay dengan waktu penguapan droplet, atau menyatakan bahwa kenaikan tekanan selalu mempercepat penguapan dengan faktor tetap tanpa mempertimbangkan suhu, perpindahan massa, dan keadaan lokal.</p>
  </details>

  <details>
  <summary><h3>D. Batas praktis rasio kompresi motor SI (8–12) versus motor CI (14–22) dari sisi pembakaran</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan rentang rasio kompresi SI dan CI sebagai rentang tipikal untuk menjelaskan kebutuhan pembakaran yang berbeda, bukan sebagai batas desain mutlak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan alasan pembakaran yang mendorong penggunaan rasio kompresi berbeda pada mesin SI dan CI serta mengenali faktor yang membuat batas praktisnya bervariasi.</p>
  <h4>Poin bahasan</h4><ul><li>Pada motor SI, rasio kompresi dibatasi antara lain oleh kecenderungan gas ujung mengalami pembakaran sendiri; suhu muatan, tekanan, waktu, geometri ruang bakar, dan kondisi operasi ikut berpengaruh.</li><li>Pada motor CI, kompresi menaikkan suhu udara agar penyalaan setelah pencampuran bahan bakar dapat berlangsung; rasio yang lebih tinggi membantu mencapai keadaan tersebut, tetapi bukan satu-satunya penentu pembakaran.</li><li>Rentang SI 8–12 dan CI 14–22 adalah kisaran tipikal untuk konteks pengajaran; desain aktual dipengaruhi rancangan, bahan bakar, pendinginan, dan tujuan operasi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>r</em> adalah rasio kompresi geometris, yaitu volume silinder terbesar dibagi volume terkecil. SI berarti pengapian oleh busi, sedangkan CI berarti penyalaan kompresi. Angka rasio kompresi tidak memiliki satuan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>r</em> = <em>V</em><sub>BDC</sub>/<em>V</em><sub>TDC</sub> untuk menghitung rasio geometris. Untuk menilai implikasi pembakarannya, perkirakan keadaan akhir kompresi dengan model pada Subbab A, lalu identifikasi pembatas yang relevan: kecenderungan knocking untuk SI atau kecukupan keadaan termal bagi penyalaan CI. Jangan menyimpulkan kelayakan desain hanya dari nilai <em>r</em>; data mesin dan kondisi operasi tetap diperlukan (Heywood, 2018; Pulkrabek, 2014; Stone, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika volume pada titik mati bawah adalah 500 cm³ dan volume pada titik mati atas 50 cm³, maka <em>r</em> = 500/50 = 10:1, nilai yang berada dalam rentang tipikal SI 8–12. <strong>Latihan:</strong> Sebuah silinder memiliki <em>V</em><sub>BDC</sub> = 660 cm³ dan <em>V</em><sub>TDC</sub> = 33 cm³. Hitung <em>r</em>, bandingkan dengan rentang tipikal SI dan CI, lalu jelaskan mengapa perbandingan rentang saja tidak membuktikan desain tersebut sesuai untuk salah satunya.</p>
  <h4>Batas Cakupan</h4><p>Rentang yang disebutkan bukan standar wajib maupun rekomendasi bagi semua mesin. Subbab ini tidak membahas pengaruh rasio kompresi terhadap efisiensi siklus ideal, tekanan efektif, daya, atau konsumsi bahan bakar (Heywood, 2018; Bosch, 2022).</p>
  <h4>Keterkaitan</h4><p>Hubungan geometri dengan keadaan akhir kompresi dijelaskan pada Subbab A; dampak kondisi tersebut terhadap knocking SI dan penyalaan CI dibahas pada Subbab B dan C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap rasio kompresi yang lebih tinggi selalu menghasilkan pembakaran lebih baik, atau memperlakukan batas rentang tipikal sebagai batas universal yang tidak bergantung pada geometri, keadaan muatan, dan kondisi operasi.</p>
  </details>

  <details>
  <summary><h3>E. Interaksi pendinginan muatan (intercooler) dan suhu cairan pendingin terhadap stabilitas nyala</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membedakan pengaruh pendinginan udara masuk dari pengaruh suhu cairan pendingin dan dinding mesin terhadap kondisi nyala di dalam silinder.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana intercooler dan suhu sistem pendingin dapat mengubah suhu muatan, perpindahan panas, serta kestabilan pembakaran melalui mekanisme yang berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Intercooler menurunkan suhu udara setelah kompresi pada sistem yang menggunakannya; pada tekanan yang sama, penurunan suhu dapat menaikkan massa jenis udara dan mengurangi suhu awal muatan.</li><li>Muatan yang lebih dingin dapat mengurangi kecenderungan knocking SI, tetapi juga mengubah laju nyala dan waktu persiapan penyalaan; hasil akhirnya bergantung pada kondisi operasi.</li><li>Suhu cairan pendingin memengaruhi suhu dinding ruang bakar dan perpindahan panas ke muatan. Dinding yang lebih dingin dapat memperbesar kehilangan panas dan mengubah kestabilan nyala, khususnya pada operasi yang rentan terhadap pemadaman lokal.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Intercooler adalah penukar kalor yang mendinginkan udara bertekanan sebelum masuk ke silinder. Suhu cairan pendingin adalah suhu fluida pada titik pengukuran yang ditetapkan; suhu tersebut tidak identik dengan suhu dinding ruang bakar atau suhu muatan di silinder.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk perkiraan massa jenis udara pada tekanan dan komposisi tetap, gunakan hubungan gas ideal ρ = <em>p</em>/(<em>R</em><sub>sp</sub><em>T</em>), dengan <em>p</em> tekanan absolut, <em>T</em> suhu mutlak, dan <em>R</em><sub>sp</sub> konstanta gas spesifik udara. Bandingkan kondisi sebelum dan sesudah intercooler pada tekanan absolut yang sama, lalu pisahkan pengaruh suhu muatan dari perubahan tekanan aktual. Untuk menilai kestabilan nyala, catat suhu udara masuk, suhu cairan pendingin, kondisi operasi, dan indikator pembakaran yang sama pada setiap perbandingan; suhu cairan pendingin saja tidak menentukan kestabilan nyala (Heywood, 2018; Stone, 2012; Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada tekanan absolut 200 kPa, udara ideal dengan <em>R</em><sub>sp</sub> = 287 J/(kg·K) memiliki massa jenis sekitar 2,32 kg/m³ pada 300 K dan 2,48 kg/m³ pada 280 K. Perbandingan ini mengasumsikan tekanan tetap dan tidak memperhitungkan kelembapan atau rugi tekanan intercooler. <strong>Latihan:</strong> Hitung massa jenis udara pada 180 kPa absolut dan 310 K, lalu perkirakan nilainya pada 290 K dengan tekanan sama; sebutkan satu pengaruh suhu dinding yang tidak tercakup dalam perhitungan massa jenis tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak merancang intercooler, menetapkan suhu cairan pendingin sasaran, atau menjelaskan kalibrasi kontrol pembakaran. Kaitan suhu dengan kestabilan nyala bersifat kontekstual dan tidak dapat diringkas sebagai aturan bahwa semakin dingin selalu semakin stabil.</p>
  <h4>Keterkaitan</h4><p>Pendinginan muatan mengubah kondisi awal pada perhitungan kompresi Subbab A dan dapat memengaruhi kecepatan nyala serta kecenderungan knocking pada Subbab B; suhu muatan juga relevan terhadap ignition delay CI pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu udara setelah intercooler dengan suhu muatan pada akhir kompresi, menganggap suhu cairan pendingin sama dengan suhu dinding, atau mengabaikan rugi tekanan ketika membandingkan massa jenis udara.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Pengaruh Geometri Ruang Bakar, Letak Busi, dan Resirkulasi Gas Buang (EGR)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas bagaimana bentuk ruang bakar dan lokasi busi menentukan jarak serta durasi rambat nyala, termasuk kaitannya dengan kecenderungan knock. Bab ini juga membahas pengaruh pengenceran EGR terhadap temperatur nyala, kecepatan pembakaran, keterlambatan penyalaan, dan kestabilan pembakaran.</p>

  <details>
  <summary><h3>A. Geometri ruang bakar pent-roof, hemispherical, dan bowl-in-piston pada lintasan muka nyala</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah pengaruh bentuk ruang bakar terhadap lintasan muka nyala dan jarak yang ditempuhnya dari busi ke bagian terjauh campuran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan hubungan antara bentuk ruang bakar, posisi busi, gerak gas, dan lintasan rambat nyala pada mesin penyalaan-busi. Peserta dapat membandingkan rancangan pent-roof, hemispherical, dan bowl-in-piston tanpa menganggap salah satunya selalu unggul untuk semua ukuran dan kondisi operasi.</p>
  <h4>Poin bahasan</h4><ul><li>Ruang bakar pent-roof lazimnya menyediakan bidang katup miring dan dapat menempatkan busi dekat pusat ruang bakar; jarak rambat nyala tetap bergantung pada susunan katup, diameter silinder, dan posisi busi aktual.</li><li>Ruang bakar hemispherical menyediakan ruang untuk katup berukuran besar, tetapi bentuk kubah dan tata letak komponennya memengaruhi posisi busi serta lintasan nyala.</li><li>Pada bowl-in-piston, cekungan pada mahkota piston membentuk bagian ruang bakar saat piston mendekati titik mati atas; bentuk cekungan dan gerak pusaran dapat mengarahkan aliran, tetapi juga dapat menghasilkan lintasan nyala yang tidak seragam.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lintasan muka nyala, <em>L</em>, ialah jarak karakteristik yang ditempuh muka nyala dari daerah busi menuju campuran terjauh yang terbakar. <em>S<sub>L</sub></em> adalah kecepatan pembakaran laminar campuran tak terbakar terhadap muka nyala; kecepatan rambat nyata di dalam silinder juga dipengaruhi turbulensi, peregangan nyala, tekanan, temperatur, dan komposisi campuran (Heywood, 2018; Stone, 2012).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan perkiraan waktu rambat <em>t</em> ≈ <em>L</em>/<em>S<sub>eff</sub></em>, dengan <em>S<sub>eff</sub></em> sebagai kecepatan rambat efektif yang mewakili kondisi aliran dan pembakaran di silinder. Prosedurnya: identifikasi lokasi busi dan batas ruang bakar pada gambar, ukur lintasan terjauh secara geometris, lalu bandingkan lintasan tersebut dengan arah gerak gas dan lokasi celah sempit; persamaan ini merupakan estimasi skala waktu, bukan model lengkap durasi pembakaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lintasan karakteristik <em>L</em> = 45 mm dan kecepatan rambat efektif asumsi <em>S<sub>eff</sub></em> = 15 m/s, estimasi waktu rambatnya ialah 0,045 m ÷ 15 m/s = 0,003 s atau 3 ms. Latihan: pada dua rancangan ruang bakar dengan <em>L</em> masing-masing 38 mm dan 52 mm, hitung rasio waktu rambat jika <em>S<sub>eff</sub></em> dianggap sama, lalu jelaskan mengapa hasil itu belum cukup untuk memprediksi durasi pembakaran aktual.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini membahas pengaruh geometri terhadap lintasan nyala secara kualitatif dan melalui estimasi waktu sederhana; pemodelan aliran tiga dimensi, desain rinci katup, dan perhitungan perpindahan panas tidak dibahas.</p>
  <h4>Keterkaitan</h4><p>Topik ini menjadi landasan untuk menilai penempatan busi pada Subbab B dan penggunaan dua busi pada Subbab C. Pembahasan tidak mengulang siklus ideal Buku 13 atau analisis injeksi dan karburator Buku 15.</p>
  <h4>Kesalahan umum</h4><p>Menganggap lintasan geometris terpendek selalu menghasilkan pembakaran tercepat, atau menyamakan kecepatan nyala laminar dengan kecepatan rambat nyala di silinder yang mengalami turbulensi.</p>
  </details>

  <details>
  <summary><h3>B. Optimasi posisi busi sentral serta jarak tempuh nyala maksimum terhadap batas knock</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah menempatkan busi untuk membatasi jarak rambat nyala tanpa mengabaikan ruang pemasangan, aliran, dan kecenderungan knock.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan alasan busi sering ditempatkan mendekati pusat ruang bakar dan bagaimana jarak nyala maksimum berhubungan dengan waktu paparan gas ujung terhadap tekanan dan temperatur tinggi. Peserta dapat mengenali kompromi desain yang membatasi pemusatan busi.</p>
  <h4>Poin bahasan</h4><ul><li>Penempatan sentral dapat mengurangi jarak terjauh menuju sebagian besar campuran, sehingga membantu membatasi durasi rambat nyala bila kondisi pembakaran lain sebanding.</li><li>Gas ujung adalah campuran tak terbakar di depan muka nyala; waktu tinggalnya pada kondisi tekanan dan temperatur tinggi memengaruhi kecenderungan terjadinya penyalaan sendiri yang tidak diinginkan.</li><li>Posisi busi harus dipadukan dengan tata letak katup, pendinginan, bentuk ruang bakar, dan kebutuhan mekanis; titik geometris pusat tidak selalu menjadi titik pemasangan terbaik.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>L<sub>max</sub></em> adalah jarak karakteristik maksimum dari elektroda busi menuju wilayah campuran yang terbakar paling akhir. Knock adalah pembakaran sendiri gas ujung yang menimbulkan osilasi tekanan khas; pembahasan di sini berfokus pada mekanisme pembakaran dan geometri, bukan algoritme deteksi ECU (Heywood, 2018; Bosch, 2022).</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk pembandingan awal, gunakan <em>t<sub>f</sub></em> ≈ <em>L<sub>max</sub></em>/<em>S<sub>eff</sub></em>. Bandingkan rancangan dengan kondisi operasi, rasio kompresi, dan pengenceran yang sama; setelah itu nilai apakah pengurangan jarak rambat memberi ruang bagi pembakaran lebih singkat. Persamaan ini tidak menentukan batas knock karena kecenderungan knock juga bergantung pada riwayat tekanan-temperatur gas ujung, bahan bakar, dan kondisi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan <em>L<sub>max</sub></em> = 40 mm dan <em>S<sub>eff</sub></em> = 20 m/s, estimasi waktu rambat adalah 0,040 m ÷ 20 m/s = 2 ms. Jika rancangan alternatif menurunkan lintasan menjadi 32 mm pada kecepatan efektif yang sama, estimasinya 1,6 ms. Latihan: hitung persentase penurunan estimasi waktu, lalu sebutkan dua alasan mengapa data tersebut saja belum membuktikan bahwa batas knock meningkat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan sudut pengapian, batas knock numerik, atau strategi pengendalian ketukan; aspek pengolahan sinyal dan kendali ECU termasuk cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Hubungkan posisi busi dengan lintasan muka nyala pada Subbab A dan pengurangan jarak rambat melalui twin-spark pada Subbab C. Nilai oktana dasar telah dibahas pada Buku 14 dan tidak diulang di sini.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan bahwa busi sentral menghilangkan knock, atau menggunakan jarak rambat sebagai satu-satunya ukuran ketahanan knock tanpa mempertimbangkan keadaan gas ujung.</p>
  </details>

  <details>
  <summary><h3>C. Konsep pengapian ganda (twin-spark) untuk memperpendek durasi bakar pada bore besar</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah cara dua titik penyalaan dapat membagi lintasan rambat nyala pada silinder berdiameter besar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan prinsip kerja pengapian ganda dan syarat geometris yang membuatnya berpotensi memperpendek durasi pembakaran. Peserta dapat membedakan pengurangan jarak rambat dari jaminan peningkatan kinerja atau efisiensi.</p>
  <h4>Poin bahasan</h4><ul><li>Dua busi menghasilkan dua muka nyala yang merambat dan berkembang di dalam ruang bakar; susunan keduanya ditujukan untuk memperkecil jarak yang harus ditempuh nyala ke wilayah terjauh.</li><li>Manfaatnya bergantung pada diameter silinder, bentuk mahkota piston, posisi busi, waktu pengapian tiap busi, serta keseragaman campuran dan aliran.</li><li>Jarak antarbusi dan geometri ruang bakar perlu menghindari wilayah yang terlambat terbakar; interaksi antarmuka nyala membuat hasil aktual tidak selalu sebanding langsung dengan jumlah busi.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>D</em> adalah diameter silinder dan <em>L<sub>max</sub></em> jarak rambat terjauh dari sumber penyalaan. <em>t<sub>f</sub></em> adalah estimasi waktu rambat karakteristik. Twin-spark berarti dua titik penyalaan pada satu ruang bakar, bukan pengapian kompresi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan <em>t<sub>f</sub></em> ≈ <em>L<sub>max</sub></em>/<em>S<sub>eff</sub></em> untuk membandingkan rancangan satu dan dua busi dengan asumsi kecepatan efektif yang sama. Buat sketsa penampang, tentukan jarak terjauh dari satu busi atau dari kedua busi ke wilayah yang terbakar terakhir, lalu tinjau apakah kedua muka nyala dapat menyebar tanpa terhalang geometri; hasil akhir perlu dinilai dengan pengukuran durasi pembakaran pada mesin (Stone, 2012).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada silinder dengan diameter <em>D</em> = 100 mm, sebuah tata letak satu busi memiliki jarak rambat karakteristik 50 mm, sedangkan tata letak dua busi diperkirakan menurunkannya menjadi 30 mm. Jika <em>S<sub>eff</sub></em> = 18 m/s untuk kedua kasus, estimasi waktunya masing-masing 2,78 ms dan 1,67 ms. Latihan: hitung persentase pengurangan estimasi waktu, kemudian jelaskan mengapa hasil pengujian dapat berbeda dari rasio tersebut.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini menguraikan prinsip dan estimasi geometri, bukan rancangan rangkaian pengapian, spesifikasi busi, atau kalibrasi rinci mesin.</p>
  <h4>Keterkaitan</h4><p>Twin-spark merupakan penerapan konsep lintasan pada Subbab A dan penempatan sumber nyala pada Subbab B. Evaluasi kerja mesin menggunakan besaran daya dan konsumsi bahan bakar berada dalam cakupan Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap dua busi selalu membagi dua durasi pembakaran, atau mengabaikan waktu pengapian, bentuk ruang bakar, dan interaksi dua muka nyala.</p>
  </details>

  <details>
  <summary><h3>D. Efek pengenceran EGR panas/dingin terhadap suhu nyala adiabatik, SL, dan ignition delay</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah membedakan dampak pengenceran oleh EGR dari dampak temperatur EGR terhadap pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana gas buang yang dicampurkan ke muatan segar mengubah kapasitas panas campuran, temperatur nyala adiabatik, kecepatan nyala, dan keterlambatan penyalaan. Peserta dapat membandingkan EGR panas dan EGR yang didinginkan dengan memperhatikan bahwa hasilnya bergantung pada kondisi masuk dan operasi mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Penambahan EGR mengencerkan reaktan dan menambah komponen gas yang menyerap energi; pada kondisi pembanding yang sesuai, pengenceran cenderung menurunkan temperatur nyala adiabatik.</li><li>EGR dingin menurunkan temperatur muatan masuk dibandingkan EGR panas pada keadaan pembanding yang sama; EGR panas dapat menaikkan temperatur awal campuran dan dengan demikian mengubah keterlambatan penyalaan.</li><li>Pengenceran dan perubahan temperatur dapat menurunkan kecepatan pembakaran laminar <em>S<sub>L</sub></em> dalam kondisi tertentu, sedangkan dampak bersih terhadap ignition delay bergantung pada komposisi, tekanan, temperatur, dan riwayat reaksi (Heywood, 2018; Turns &amp; Haworth, 2021; Pulkrabek, 2014).</li></ul>
  <h4>Definisi &amp; notasi</h4><p>EGR (<em>exhaust gas recirculation</em>) ialah bagian gas buang yang dialirkan kembali untuk bercampur dengan muatan masuk. <em>S<sub>L</sub></em> ialah kecepatan pembakaran laminar; ignition delay ialah waktu antara kondisi pemicu yang ditetapkan dalam pengujian dan awal penyalaan yang terukur. Suhu nyala adiabatik adalah temperatur teoritis produk pembakaran untuk model yang mengabaikan perpindahan panas ke lingkungan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk laju EGR berbasis massa, gunakan <em>x<sub>EGR</sub></em> = <em>m<sub>EGR</sub></em>/(<em>m<sub>EGR</sub></em> + <em>m<sub>udara segar</sub></em>), dengan massa dalam satuan yang sama. Bandingkan EGR panas dan dingin pada laju EGR, komposisi muatan segar, tekanan, dan kondisi operasi yang dinyatakan jelas; ukur temperatur muatan, <em>S<sub>L</sub></em> atau indikator durasi pembakaran, serta ignition delay. Perhitungan suhu adiabatik memerlukan neraca energi dan komposisi yang memadai, bukan sekadar pengurangan temperatur berdasarkan persentase EGR.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika suatu campuran menerima 0,020 kg/s EGR dan 0,180 kg/s udara segar, maka <em>x<sub>EGR</sub></em> = 0,020/(0,020 + 0,180) = 0,10 atau 10% berdasarkan definisi massa tersebut. Latihan: untuk aliran EGR yang sama dan udara segar 0,080 kg/s, hitung fraksi EGR; jelaskan mengapa angka fraksi itu belum cukup untuk menghitung suhu nyala adiabatik atau ignition delay.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menyajikan perhitungan termokimia kesetimbangan terperinci karena termokimia formal termasuk Buku 69; pembahasan juga tidak mengulang sifat dasar bahan bakar dari Buku 14.</p>
  <h4>Keterkaitan</h4><p>Topik ini berhubungan dengan geometri dan lintasan nyala pada Subbab A–C karena perubahan kecepatan pembakaran dapat mengubah waktu rambat efektif. Pengukuran mutu bahan bakar diesel menurut ASTM D613 dan klasifikasi SAE J548/J549 bukan pengganti pengukuran karakteristik EGR pada mesin penyalaan-busi.</p>
  <h4>Kesalahan umum</h4><p>Menganggap EGR panas dan dingin memberi pengaruh identik, atau menyatakan bahwa penurunan temperatur nyala selalu berarti ignition delay bertambah tanpa menyebut kondisi tekanan, temperatur awal, dan komposisi campuran.</p>
  </details>

  <details>
  <summary><h3>E. Batas toleransi EGR sebelum laju misfire meningkat dan efisiensi pembakaran turun</h3></summary>
  <p><strong>Catatan:</strong> Fokus subbab ini ialah mengenali batas kestabilan EGR sebagai hasil yang bergantung pada mesin dan kondisi operasi, bukan sebagai satu persentase universal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa penambahan EGR pada akhirnya dapat memperlambat atau menggagalkan pembakaran, serta bagaimana peningkatan misfire dan penurunan efisiensi pembakaran dapat diamati. Peserta dapat merancang prosedur pembandingan yang mencatat kondisi uji dan kriteria kestabilan.</p>
  <h4>Poin bahasan</h4><ul><li>Ketika pengenceran makin besar, reaktivitas dan kecepatan rambat nyala dapat menurun sehingga pembakaran makin lambat dan variasi antarsiklus dapat meningkat.</li><li>Batas toleransi dipengaruhi oleh jenis dan temperatur EGR, komposisi campuran, tekanan, temperatur, putaran, beban, turbulensi, dan sistem penyalaan; angka batas dari satu mesin tidak otomatis berlaku untuk mesin lain.</li><li>Misfire dan pembakaran parsial dapat menurunkan efisiensi pembakaran; batas operasional perlu ditetapkan berdasarkan kriteria pengujian yang konsisten, bukan hanya berdasarkan satu pembacaan sesaat (Heywood, 2018; Stone, 2012; Bosch, 2022).</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>x<sub>EGR</sub></em> ialah fraksi EGR berdasarkan definisi massa yang digunakan. Misfire ialah kegagalan pembakaran yang dapat dikenali dari indikator yang sesuai; efisiensi pembakaran menyatakan bagian energi kimia bahan bakar yang dilepaskan melalui pembakaran dalam batas definisi pengukuran. Variasi pembakaran antarsiklus perlu dibedakan dari misfire penuh.</p>
  <h4>Rumus &amp; prosedur</h4><p>Naikkan <em>x<sub>EGR</sub></em> bertahap pada kondisi putaran, beban, temperatur, campuran, dan pengapian yang dikendalikan. Pada tiap titik, rekam tekanan silinder atau indikator kestabilan yang tervalidasi, jumlah kejadian misfire, dan indikator efisiensi pembakaran; tentukan batas saat kriteria yang telah ditetapkan mulai terlampaui. Tidak ada satu nilai <em>x<sub>EGR</sub></em> yang dapat dipakai sebagai ambang universal tanpa menyebut mesin, kondisi, definisi fraksi, serta kriteria misfire.</p>
  <h4>Contoh &amp; latihan</h4><p>Misalkan pengujian pada satu kondisi operasi dilakukan bertahap pada fraksi EGR 5%, 10%, 15%, dan 20%. Jika kriteria uji yang ditentukan sebelumnya pertama kali terlampaui pada 20%, hasil yang sah adalah batas teramati untuk kondisi dan kriteria uji tersebut—bukan batas umum untuk semua mesin. Latihan: buat tabel pencatatan yang memuat fraksi EGR, temperatur EGR, putaran dalam r/min, beban, jumlah siklus terukur, dan jumlah kejadian misfire; jelaskan mengapa jumlah siklus perlu dicatat.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan angka ambang misfire atau efisiensi yang berlaku universal dan tidak membahas kalibrasi ECU secara rinci; pengendalian dan pemrosesan sinyal ECU termasuk Buku 22.</p>
  <h4>Keterkaitan</h4><p>Gunakan konsep perubahan <em>S<sub>L</sub></em> dan temperatur pada Subbab D untuk menjelaskan kecenderungan pembakaran melambat. Dampak terhadap daya dan konsumsi bahan bakar berada dalam cakupan Buku 17, bukan pokok pengukuran subbab ini.</p>
  <h4>Kesalahan umum</h4><p>Mengutip satu persentase EGR sebagai batas tetap, mencampuradukkan misfire dengan pembakaran yang hanya berlangsung lebih lambat, atau membandingkan dua kondisi uji tanpa mengendalikan temperatur EGR dan beban.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Diagnostik Termodinamika Tekanan Silinder dan Sintesis Batas Desain</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas pengukuran tekanan silinder sebagai dasar untuk menilai pelepasan kalor, fase pembakaran, dan anomali pembakaran. Hasil diagnostik digunakan bersama batas desain dan ukuran kinerja, bukan sebagai pengganti analisis siklus ideal, evaluasi bahan bakar, sistem pemasukan, kinerja poros, atau kontrol elektronik.</p>

  <details>
  <summary><h3>A. Prinsip akuisisi sinyal tekanan silinder terindeks sudut engkol dan koreksi pegging</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menjelaskan akuisisi tekanan yang tersinkron dengan sudut engkol serta koreksi referensi tekanan agar data dapat dibandingkan antarsiklus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menetapkan alur pengukuran tekanan silinder yang menghasilkan jejak tekanan terhadap sudut engkol dengan ketelitian fase, rentang, dan referensi yang memadai untuk analisis termodinamika.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan transduser, penguat muatan atau pengondisi sinyal, dan sistem akuisisi yang sesuai dengan rentang tekanan serta suhu pengujian.</li><li>Sinkronisasi sinyal tekanan dengan encoder sudut engkol, penentuan titik mati atas (TMA), dan pemilihan resolusi sudut yang konsisten.</li><li>Pegging sebagai penyesuaian ofset tekanan berdasarkan tekanan referensi yang diketahui atau pendekatan lain yang dinyatakan jelas; pencatatan ketidakpastian dan pengulangan siklus.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>p(θ)</em> adalah tekanan silinder sebagai fungsi sudut engkol <em>θ</em>; <em>V(θ)</em> adalah volume silinder pada sudut tersebut; TMA adalah titik acuan geometris volume minimum. Pegging menyesuaikan ofset sinyal tekanan, bukan mengubah bentuk gelombang yang terukur. Sudut engkol dapat dinyatakan dalam derajat engkol (°CA).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kalibrasikan kanal tekanan dan kanal sudut, periksa polaritas serta rentang ukur, lalu rekam beberapa siklus pada kondisi operasi stabil. Tentukan TMA dengan metode yang terdokumentasi dan lakukan koreksi fase sebelum menghitung turunan tekanan. Jika sinyal mempunyai ofset <em>p<sub>off</sub></em>, tekanan terkoreksi dapat ditulis <em>p<sub>k</sub>(θ)=p<sub>ukur</sub>(θ)+p<sub>off</sub></em>. Tetapkan <em>p<sub>off</sub></em> dengan mencocokkan tekanan pada bagian siklus yang dipilih terhadap referensi independen; jelaskan asumsi tentang kebocoran, perpindahan panas, dan dinamika transduser. Penyaringan harus mempertahankan komponen tekanan yang hendak dianalisis. Rujukan: (Heywood, 2018), (Stone, 2012), (Pulkrabek, 2014).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika tekanan pada titik referensi terukur 96 kPa dan referensi yang digunakan 100 kPa, ofset pegging adalah +4 kPa; tekanan terukur 1,20 MPa pada sudut lain menjadi 1,204 MPa setelah koreksi. Latihan: untuk sinyal dengan resolusi 0,5°CA dan tekanan referensi 98 kPa, tentukan ofset apabila tekanan terukur di titik pegging 95 kPa, lalu jelaskan satu sumber ketidakpastian fase.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menguraikan desain rangkaian akuisisi, kalibrasi laboratorium yang terperinci, ataupun algoritme DSP ECU; pembahasan berfokus pada prinsip pengukuran dan konsistensi data.</p>
  <h4>Keterkaitan</h4><p>Data yang telah disejajarkan menjadi masukan analisis pelepasan kalor pada Subbab B dan diagnostik anomali pada Subbab C. Pengukuran ini tidak menggantikan evaluasi kinerja poros pada Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pegging dapat memperbaiki kesalahan fase TMA, membandingkan data dengan resolusi sudut berbeda tanpa penyesuaian, atau menerapkan penyaringan yang menghapus osilasi tekanan yang sedang diperiksa.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur analisis pelepasan kalor satu zona (Rassweiler-Withrow dan model hukum pertama)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini membandingkan estimasi fraksi pembakaran Rassweiler-Withrow dengan pelepasan kalor semu berdasarkan hukum pertama untuk gas satu zona.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung indikator fase pembakaran dari tekanan silinder sambil menyatakan asumsi dan keterbatasan yang memengaruhi interpretasi hasil.</p>
  <h4>Poin bahasan</h4><ul><li>Penggunaan tekanan terkoreksi, geometri silinder, dan perubahan volume terhadap sudut engkol.</li><li>Metode Rassweiler-Withrow sebagai estimasi fraksi pembakaran dari kenaikan tekanan relatif terhadap perubahan tekanan akibat perubahan volume.</li><li>Model hukum pertama satu zona, termasuk pengaruh rasio kalor jenis, perpindahan panas, dan turunan numerik terhadap hasil.</li></ul>
  <h4>Definisi &amp; notasi</h4><p><em>Q<sub>net</sub></em> adalah pelepasan kalor semu bersih ke gas; <em>γ</em> adalah rasio kalor jenis; <em>V</em> adalah volume; <em>θ</em> adalah sudut engkol. <em>x<sub>b</sub></em> menyatakan fraksi pembakaran kumulatif yang diperkirakan, bukan pengukuran langsung massa bahan bakar yang terbakar.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk model satu zona dengan <em>γ</em> konstan, bentuk diferensial hukum pertama yang lazim dipakai untuk pelepasan kalor semu adalah <em>dQ<sub>net</sub>/dθ = [γ/(γ−1)]p(dV/dθ) + [1/(γ−1)]V(dp/dθ)</em>. Hitung <em>V(θ)</em> dari geometri mesin, olah tekanan dengan metode turunan yang dinyatakan, lalu integrasikan terhadap sudut engkol. Pada pendekatan Rassweiler-Withrow, bandingkan kenaikan tekanan aktual pada tiap langkah sudut dengan perubahan tekanan kompresi-ekspansi tanpa pembakaran yang diperkirakan menggunakan hubungan politropik. Akumulasikan kontribusi kenaikan tekanan yang dikaitkan dengan pembakaran dan normalkan pada interval pembakaran yang dipilih untuk memperoleh perkiraan <em>x<sub>b</sub></em>. Kedua metode sensitif terhadap pegging, pilihan <em>γ</em>, perpindahan panas, dan jendela analisis; hasilnya merupakan estimasi. Rujukan: (Heywood, 2018), (Stone, 2012), (Pulkrabek, 2014), (Turns &amp; Haworth, 2021).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk ilustrasi satu langkah integrasi, jika <em>γ=1,35</em>, <em>p=2,0 MPa</em>, <em>V=5,0×10<sup>−4</sup> m³</em>, <em>dV/dθ=−1,0×10<sup>−6</sup> m³/°CA</em>, dan <em>dp/dθ=0,10 MPa/°CA</em>, persamaan hukum pertama memberi <em>dQ<sub>net</sub>/dθ ≈ 138 J/°CA</em>. Latihan: hitung kontribusi dua suku persamaan secara terpisah, lalu sebutkan alasan hasil sesaat tersebut belum sama dengan laju pembakaran bahan bakar.</p>
  <h4>Batas Cakupan</h4><p>Model satu zona tidak menyelesaikan medan suhu, komposisi, atau stratifikasi lokal dalam ruang bakar. Pengembangan termokimia formal berada di luar bab ini dan dibatasi pada rujukan yang tercantum.</p>
  <h4>Keterkaitan</h4><p>Indikator fase pembakaran mendukung penilaian titik operasi pada Subbab D. Nilai kalor terintegrasi dari tekanan tidak identik dengan daya poros atau BSFC yang dibahas pada Buku 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kalor semu bersih sebagai kalor kimia total, mengabaikan koreksi tekanan atau perubahan volume, dan menafsirkan <em>x<sub>b</sub></em> sebagai fraksi massa yang terukur langsung.</p>
  </details>

  <details>
  <summary><h3>C. Deteksi anomali pembakaran dari grafik log(P)-log(V): misfire, knock, dan late burn</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menggunakan bentuk lintasan tekanan-volume sebagai petunjuk diagnostik dan membedakan petunjuk tersebut dari bukti yang memerlukan analisis tambahan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengenali pola yang konsisten dengan misfire, knock, atau pembakaran terlambat tanpa menyimpulkan penyebab hanya dari satu grafik.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan lintasan <em>log(p)</em> terhadap <em>log(V)</em> antarsiklus dan terhadap siklus acuan.</li><li>Misfire sebagai siklus dengan pelepasan kalor yang sangat rendah atau tidak tampak jelas dibanding siklus normal.</li><li>Late burn sebagai pelepasan kalor yang bergeser ke sudut lebih lanjut; knock memerlukan pemeriksaan osilasi tekanan berfrekuensi tinggi dan konteks pengukuran.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada proses politropik ideal, <em>pV<sup>n</sup>=konstan</em>, sehingga kemiringan grafik <em>log(p)</em> terhadap <em>log(V)</em> adalah <em>−n</em>. <em>n</em> adalah eksponen politropik efektif; lintasan mesin nyata dapat menyimpang akibat pembakaran, perpindahan panas, kebocoran, dan dinamika gas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan data tekanan yang sudah di-pegging dan disinkronkan, lalu plot <em>log(p)</em> terhadap <em>log(V)</em> untuk siklus-siklus yang dapat dibandingkan. Periksa penyimpangan dari kompresi-ekspansi acuan dan hubungkan dengan analisis laju pelepasan kalor. Misfire dinilai dari lemahnya kenaikan tekanan terkait pembakaran; late burn dinilai dari pergeseran fase pelepasan kalor. Knock tidak dapat dipastikan dari bentuk lintasan log-log saja: periksa riak tekanan berfrekuensi tinggi pada sinyal dengan rantai pengukuran dan pemrosesan yang sesuai, serta bandingkan dengan kondisi operasi. Rujukan: (Heywood, 2018), (Stone, 2012), (Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rentang kompresi, tekanan meningkat dari 0,10 MPa pada volume 0,50 L menjadi 0,40 MPa pada volume 0,25 L. Eksponen politropik efektif dari kedua titik adalah <em>n=log(4)/log(2)=2</em>. Latihan: hitung <em>n</em> untuk tekanan 0,12 MPa dan 0,36 MPa pada volume 0,48 L dan 0,24 L, lalu jelaskan mengapa nilai tersebut saja tidak membuktikan knock.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini tidak menetapkan ambang universal deteksi knock atau misfire dan tidak menggantikan validasi instrumen. Penilaian knock berbasis ECU dan DSP dibatasi pada keterkaitan dengan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Petunjuk anomali membantu menyaring titik operasi sebelum kriteria pemilihan pada Subbab D diterapkan. Penilaian harus disandingkan dengan kondisi uji dan kinerja poros, bukan dipakai sebagai ukuran daya tersendiri.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan knock dari kemiringan log-log semata, menganggap satu siklus menyimpang pasti misfire, atau mengabaikan galat pegging, fase TMA, dan respons frekuensi transduser.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi kriteria pengapian dan pembakaran dalam pemilihan titik operasi optimum</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini menyatukan indikator pengapian, fase pembakaran, kestabilan, dan batas keselamatan untuk memilih titik operasi sesuai sasaran yang dinyatakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun kerangka pemilihan titik operasi yang menyeimbangkan efisiensi, kestabilan pembakaran, emisi atau batas termal yang tersedia, serta margin terhadap anomali.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan waktu pengapian dengan fase pembakaran yang terukur, termasuk sudut engkol untuk fraksi pembakaran kumulatif tertentu.</li><li>Penggunaan variasi antarsiklus, tekanan puncak, laju kenaikan tekanan, dan indikator knock sebagai batas atau kriteria.</li><li>Pemisahan antara titik optimum untuk sasaran tertentu dan titik yang masih memenuhi seluruh batas desain.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Waktu pengapian dinyatakan relatif terhadap TMA dan harus menyebut apakah terjadi sebelum atau sesudah TMA. <em>CA50</em> adalah sudut engkol saat perkiraan fraksi pembakaran kumulatif mencapai 50%; <em>IMEP</em> adalah tekanan efektif rata-rata terindikasi dan dibahas sebagai ukuran kinerja pada Buku 17.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk setiap titik operasi, rekam waktu pengapian, tekanan terindeks sudut, indikator pelepasan kalor, kestabilan siklus, dan batas yang relevan. Susun peta hasil terhadap beban dan kecepatan; tandai titik yang melampaui batas knock, tekanan puncak, laju kenaikan tekanan, atau kestabilan yang ditetapkan untuk pengujian. Di antara titik yang memenuhi batas, pilih berdasarkan sasaran yang ditentukan—misalnya efisiensi terindikasi atau kestabilan—dan verifikasi dengan pengukuran terulang. Tidak ada nilai CA50 atau waktu pengapian tunggal yang optimum bagi semua mesin dan kondisi. Rujukan: (Heywood, 2018), (Stone, 2012), (Pulkrabek, 2014), (Bosch, 2022), (SAE J548/J549, 2017).</p>
  <h4>Contoh &amp; latihan</h4><p>Dua titik uji menghasilkan IMEP 0,90 MPa dan 0,92 MPa. Jika titik kedua melampaui batas knock yang ditetapkan dalam protokol, titik pertama tetap menjadi kandidat yang memenuhi batas meskipun IMEP-nya lebih rendah. Latihan: buat tabel keputusan untuk tiga titik operasi dengan kolom waktu pengapian, CA50, IMEP, variasi siklus, dan status batas; jelaskan kriteria yang digunakan untuk memilih satu titik.</p>
  <h4>Batas Cakupan</h4><p>Bab ini tidak menentukan peta kalibrasi universal, nilai batas emisi, atau setelan pengapian untuk mesin tertentu. Penetapan nilai harus mengikuti perangkat uji, spesifikasi mesin, dan standar yang berlaku.</p>
  <h4>Keterkaitan</h4><p>Pemilihan titik memakai diagnostik Subbab A–C, lalu menghubungkan hasil pembakaran dengan evaluasi daya dan konsumsi pada Buku 17. Implementasi kendali dibahas sebagai keterkaitan, bukan uraian kalibrasi ECU.</p>
  <h4>Kesalahan umum</h4><p>Memilih titik hanya dari tekanan puncak atau IMEP, mengabaikan variasi antarsiklus, dan menyebut titik dengan satu indikator terbaik sebagai optimum tanpa menetapkan sasaran serta batas.</p>
  </details>

  <details>
  <summary><h3>E. Sintesis keterkaitan buku ini dengan evaluasi kinerja poros (Buku 17) dan kontrol elektronik (Buku 22)</h3></summary>
  <p><strong>Catatan:</strong> Subbab ini memetakan hubungan antara diagnosis tekanan silinder, pengukuran keluaran poros, dan keputusan kontrol elektronik tanpa mengulang cakupan khusus Buku 17 atau Buku 22.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana data tekanan dapat ditautkan ke kinerja poros dan strategi kontrol, serta mengapa besaran-besaran tersebut tidak dapat dipertukarkan begitu saja.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan tekanan efektif terindikasi dan tekanan efektif rem, serta peran rugi mekanis dalam menghubungkan kinerja dalam silinder dengan keluaran poros.</li><li>Pemakaian tekanan silinder untuk mengevaluasi fase pembakaran dan kestabilan, sementara pengukuran poros menilai keluaran mesin.</li><li>Hubungan diagnostik pembakaran dengan masukan atau validasi kontrol elektronik, tanpa membahas algoritme ECU secara terperinci.</li></ul>
  <h4>Definisi &amp; notasi</h4><p>IMEP adalah tekanan efektif rata-rata terindikasi yang dihitung dari kerja gas dalam silinder; BMEP adalah tekanan efektif rata-rata rem yang berkaitan dengan torsi poros. BSFC adalah konsumsi bahan bakar spesifik rem. Nilai-nilai tersebut mewakili domain pengukuran berbeda.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kerja terindikasi dari jejak tekanan-volume dengan <em>W<sub>i</sub>=∮p dV</em>, lalu hubungkan dengan volume langkah untuk memperoleh IMEP sesuai konvensi mesin. Ukur torsi dan kecepatan poros secara terpisah untuk menilai daya rem; jangan menyetarakan kerja terindikasi dengan kerja poros karena terdapat rugi mekanis dan perbedaan batas sistem. Gunakan CA50, tekanan puncak, atau indikator anomali sebagai konteks diagnosis dan validasi tren kontrol, bukan sebagai pengganti sensor atau logika ECU. Rujukan: (Heywood, 2018), (Stone, 2012), (Pulkrabek, 2014), (Bosch, 2022).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kerja terindikasi satu siklus empat langkah adalah 300 J dan volume langkah 0,50 L (5,0×10<sup>−4</sup> m³), IMEP adalah 0,60 MPa. Latihan: apabila BMEP terukur 0,52 MPa pada kondisi yang sama, hitung selisih tekanan efektif tersebut dan jelaskan mengapa selisih itu tidak langsung menunjukkan satu mekanisme rugi tertentu.</p>
  <h4>Batas Cakupan</h4><p>Penghitungan IMEP, BMEP, daya poros, dan BSFC secara lengkap menjadi cakupan Buku 17. Rincian ECU, sensor knock, pemrosesan DSP, dan strategi kendali menjadi cakupan Buku 22.</p>
  <h4>Keterkaitan</h4><p>Bab 19 menyediakan interpretasi termodinamika tekanan untuk membantu membandingkan hasil pembakaran dengan pengukuran poros di Buku 17 dan respons sistem kontrol di Buku 22. Standar uji yang relevan harus diterapkan sesuai jenis mesin dan tujuan pengujian.</p>
  <h4>Kesalahan umum</h4><p>Menganggap IMEP sama dengan BMEP, menyimpulkan BSFC dari tekanan silinder saja, atau menganggap indikator pembakaran satu zona langsung menjadi sinyal kontrol tanpa validasi sensor dan batas sistem.</p>
  </details>
</details>

<h2>Daftar Pustaka Utama</h2>

<ol>

  <li>Heywood, J. B. (2018). Internal Combustion Engine Fundamentals (2nd ed.). McGraw-Hill Education. ISBN 978-1-260-11610-6.</li>

  <li>Stone, R. (2012). Introduction to Internal Combustion Engines (4th ed.). Palgrave Macmillan / SAE International. ISBN 978-1-137-02829-7.</li>

  <li>Pulkrabek, W. W. (2014). Engineering Fundamentals of the Internal Combustion Engine (2nd ed.). Pearson Education. ISBN 978-0-13-140570-7.</li>

  <li>Turns, S. R., & Haworth, D. C. (2021). An Introduction to Combustion: Concepts and Applications (4th ed.). McGraw-Hill. ISBN 978-1-260-47769-6.</li>

  <li>Robert Bosch GmbH. (2022). Bosch Automotive Handbook (11th ed.). Wiley-VCH. ISBN 978-1-119-91190-6.</li>

  <li>ASTM International. (2023). ASTM D613: Standard Test Method for Cetane Number of Diesel Fuel Oil. West Conshohocken, PA: ASTM International.</li>

  <li>SAE International. (2017). SAE J548 / J549: Spark Plugs and Preignition Rating Test Practices. Warrendale, PA: SAE International.</li>

  <li>Dec, J. E. (1997). A Conceptual Model of DI Diesel Combustion Based on Laser-Sheet Imaging. SAE Technical Paper 970873. https://doi.org/10.4271/970873.</li>

</ol>

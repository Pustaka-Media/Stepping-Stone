<h1>Diagram TTT dan CCT: Kinetika Transformasi</h1>

<p><strong>Identitas Buku:</strong> Bidang 02. TEKNIK MESIN &middot; Cabang 04. Material dan Metalurgi &middot; Rumpun Metalurgi Fisik dan Diagram Fasa &middot; Buku 26 (No. 269 pada Master Tracker).<br>
<strong>Struktur Cetak Biru:</strong> 20 bab, 103 subbab (variasi jumlah subbab per bab: 5–6), 824 label Brief baku berurutan.<br>
<strong>Target Pembaca &amp; Prasyarat:</strong> Mahasiswa teknik mesin/metalurgi/material tingkat menengah–akhir, insinyur perlakuan panas, dan praktisi pengendalian mutu yang memahami dasar diagram fasa Fe–Fe<sub>3</sub>C, prinsip difusi padat, serta termodinamika teknik pengantar.<br>
<strong>Batas Cakupan Buku:</strong> Buku ini memfokuskan pembahasan pada kinetika transformasi fasa padat baja dari kondisi kesetimbangan menuju diagram isotermal (TTT) dan pendinginan kontinu (CCT), pengaruh unsur pemadu, mekanisme media quench Grossmann, metode eksperimental dilatometri dan Jominy (ASTM A255), fenomena austenit sisa, serta aplikasi industri (austempering, martempering, patenting). Derivasi penuh termodinamika statistik CALPHAD, kode solver elemen hingga (FEM), maupun akreditasi laboratorium ISO/IEC 17025 diserahkan kepada literatur dan buku khusus terkait.</p>

<details>
<summary><h2>Peta Struktur dan Standar Penulisan</h2></summary>
<p><strong>Catatan:</strong> Setiap bab dan subbab menerapkan hierarki HTML baku (<code>&lt;h2&gt;</code>, <code>&lt;h3&gt;</code>, <code>&lt;h4&gt;</code>) di dalam elemen toggle HTML, menggunakan Bahasa Indonesia baku dengan satuan SI konsisten serta koma desimal Indonesia. Seluruh contoh numerik telah diverifikasi terhadap persamaan dan sumber primer yang dirujuk melalui kode <code>[S1]</code>–<code>[S8]</code>.</p>
<p>Lima pilar struktur sepanjang 20 bab meliputi: (1) Fondasi termodinamika, nukleasi, difusi, dan kinetika JMAK (Bab 1–5); (2) Anatomi diagram TTT dan mekanisme transformasi ferit, perlit, bainit, serta martensit (Bab 6–10); (3) Rumus empiris suhu kritis, transisi TTT–CCT, perbandingan baja karbon vs paduan rendah, dan efek pemadu (Bab 11–14); (4) Media quench Grossmann, dilatometri, metalografi, serta uji Jominy ASTM A255 (Bab 15–17); serta (5) Austenit sisa, proses perlakuan panas industri, dan audit perancangan akhir (Bab 18–20).</p>
</details>

<details>
<summary><h2>Daftar Pustaka Utama</h2></summary>
<p><strong>Catatan:</strong> Seluruh sumber di bawah ini merupakan rujukan primer, buku teks akademik ber-ISBN, artikel jurnal klasik terverifikasi, dan standar pengujian internasional resmi.</p>
<ul>
<li><strong>[S1]</strong> Porter, D. A., Easterling, K. E., &amp; Sherif, M. Y. (2021). <i>Phase Transformations in Metals and Alloys</i> (4th ed.). CRC Press / Taylor &amp; Francis. ISBN 978-0-367-43034-4 (pbk) / 978-0-367-82077-0 (hbk). DOI: 10.1201/9781003011804.</li>
<li><strong>[S2]</strong> Bhadeshia, H. K. D. H., &amp; Honeycombe, R. W. K. (2017). <i>Steels: Microstructure and Properties</i> (4th ed.). Butterworth-Heinemann / Elsevier. ISBN 978-0-08-100270-4 (HB) / 978-0-08-100272-8 (eBook). URL: <a href="https://shop.elsevier.com/books/steels-microstructure-and-properties/bhadeshia/978-0-08-100270-4">https://shop.elsevier.com/books/steels-microstructure-and-properties/bhadeshia/978-0-08-100270-4</a></li>
<li><strong>[S3]</strong> Callister, W. D., Jr., &amp; Rethwisch, D. G. (2018). <i>Materials Science and Engineering: An Introduction</i> (10th ed.). John Wiley &amp; Sons. ISBN 978-1-119-40549-8. URL: <a href="https://www.wiley.com/en-us/shop/general-introductory-materials-science/materials-science-and-engineering-an-introduction-10th-edition-p-9781119405498">https://www.wiley.com/en-us/shop/general-introductory-materials-science/materials-science-and-engineering-an-introduction-10th-edition-p-9781119405498</a></li>
<li><strong>[S4]</strong> Andrews, K. W. (1965). Empirical formulae for the calculation of some transformation temperatures. <i>Journal of the Iron and Steel Institute</i>, 203, 721–727 (beserta modifikasi suku Co/Si Kung &amp; Rayment, 1982).</li>
<li><strong>[S5]</strong> Koistinen, D. P., &amp; Marburger, R. E. (1959). A general equation prescribing the extent of the austenite-martensite transformation in pure iron-carbon alloys and plain carbon steels. <i>Acta Metallurgica</i>, 7(1), 59–60.</li>
<li><strong>[S6]</strong> Avrami, M. (1939/1940) &amp; Johnson, W. A., &amp; Mehl, R. F. (1939). Formulasi kinetika nukleasi dan pertumbuhan isotermal JMAK sebagaimana diuraikan dalam Porter dkk. [S1] dan Callister &amp; Rethwisch [S3].</li>
<li><strong>[S7]</strong> ASTM International. <i>ASTM A255 — Standard Test Methods for Determining Hardenability of Steel</i> (uji Jominy end-quench dan faktor pengali diameter kritis ideal <i>D</i><sub>I</sub>).</li>
<li><strong>[S8]</strong> Krauss, G. (2015). <i>Steels: Processing, Structure, and Performance</i> (2nd ed.). ASM International. ISBN 978-1-62708-083-5.</li>
</ul>
</details>

<h2>Daftar Bab Buku 26</h2>


<details>
<summary><h2>Bab 1: Kedudukan Diagram TTT dan CCT dalam Metalurgi Fisik</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka membedakan diagram fasa kesetimbangan Fe–Fe3C dari peta kinetika transformasi non-kesetimbangan (TTT dan CCT), menegaskan bagaimana variabel waktu pendinginan menentukan struktur mikro akhir baja.</p>
  <details>
  <summary><h3>A. Batas Diagram Fasa Kesetimbangan Fe–Fe3C terhadap Laju Pendinginan Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan mengapa diagram Fe–Fe3C gagal memprediksi bainit dan martensit pada pendinginan industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan kondisi kesetimbangan termodinamika (laju pendinginan mendekati nol) dari transformasi nyata yang dikendalikan waktu dan laju difusi [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Koordinat diagram kesetimbangan (<i>T</i>–<i>C</i>) vs diagram kinetika (<i>T</i>–log <i>t</i>); ketiadaan bainit dan martensit pada diagram Fe–Fe3C; hubungan waktu tunggu dengan fraksi transformasi [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu eutektoid <i>A</i><sub>1</sub> = 727 &deg;C; komposisi eutektoid 0,76 wt% C (baja karbon); laju pendinginan <i>dT</i>/<i>dt</i> (&deg;C/s); status fasa metastabil.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan: (1) gunakan diagram Fe–Fe3C hanya untuk menentukan suhu austenitisasi awal dan fasa kesetimbangan; (2) beralihlah ke TTT atau CCT begitu komponen mulai didinginkan di udara, oli, atau air [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja eutektoid 0,76 wt% C yang didinginkan sangat lambat (&lt;0,1 &deg;C/s) di tungku menghasilkan 100% perlit kasar sesuai diagram Fe–Fe3C. Namun jika dicelup cepat ke air (&gt;200 &deg;C/s), produk akhirnya adalah martensit keras—fasa yang tidak tercantum sama sekali di diagram Fe–Fe3C. Latihan: sebutkan dua fasa baja yang hanya dapat diprediksi oleh diagram kinetika.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan kembali batas kelarutan karbon ferit (&alpha;) maupun austenit (&gamma;) dari diagram biner Fe–Fe3C.</p>
  <h4>Keterkaitan</h4><p>Menjadi prasyarat konseptual untuk pembedaan isotermal dan kontinu pada Subbab B–C.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan diagram fasa Fe–Fe3C untuk memperkirakan kekerasan hasil quenching air.</p>
  </details>
  <details>
  <summary><h3>B. Definisi Diagram TTT (Isotermal) dan Ruang Aplikasinya</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan pengertian diagram Time–Temperature–Transformation (TTT) beserta syarat eksperimennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan cara membaca kurva mulai (<i>start</i>, ~1%) dan selesai (<i>finish</i>, ~99%) transformasi pada suhu konstan setelah pendinginan sangat cepat [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Kondisi pemeliharaan suhu isotermal; skala logaritmik waktu (0,1 s hingga 10<sup>5</sup> s); identifikasi garis <i>A</i><sub>1</sub>, kurva bentuk huruf C, serta garis horizontal <i>M</i><sub>s</sub> dan <i>M</i><sub>f</sub> [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Sumbu vertikal suhu <i>T</i> (&deg;C); sumbu horizontal waktu logaritmik log<sub>10</sub>(<i>t</i>) (s); kurva awal transformasi <i>t</i><sub>s</sub>(<i>T</i>); kurva akhir <i>t</i><sub>f</sub>(<i>T</i>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan TTT: tarik garis vertikal pada <i>t</i> = 0 dari suhu austenit ke suhu tahan <i>T</i><sub>iso</sub>, lalu bergerak horizontal ke kanan pada <i>T</i><sub>iso</sub> tetap untuk membaca <i>t</i><sub>s</sub>, <i>t</i><sub>50</sub>, dan <i>t</i><sub>f</sub> [S3].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja eutektoid 1080 yang didinginkan seketika ke 600 &deg;C, transformasi austenit ke perlit halus mulai pada sekitar 1 s dan selesai sekitar 6 s; pada 350 &deg;C, bainit mulai sekitar 10 s dan selesai sekitar 10<sup>3</sup> s. Latihan: bandingkan lamanya waktu inkubasi sebelum transformasi dimulai pada 675 &deg;C versus 550 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Diagram TTT tidak sah dibaca dengan menarik garis miring pendinginan kontinu secara langsung; hanya berlaku untuk jalur isotermal.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan fondasi kurva C yang diperdalam pada Bab 6 dan dibanding CCT pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menarik garis pendinginan udara miring di atas diagram TTT untuk memprediksi fraksi akhir perlit/martensit secara tepat.</p>
  </details>
  <details>
  <summary><h3>C. Definisi Diagram CCT (Pendinginan Kontinu) untuk Proses Industri</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi praktis diagram Continuous Cooling Transformation (CCT) pada pengerasan dan pengelasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghubungkan jalur pendinginan miring dengan pergeseran waktu mulai transformasi ke kanan-bawah relatif terhadap TTT [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kesesuaian CCT untuk pendinginan udara (normalisasi), pendinginan oli/air (quenching), dan pendinginan zona las HAZ; arti fisik laju pendinginan kritis martensit (<i>CCR</i>) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju pendinginan <i>v</i><sub>c</sub> = &Delta;<i>T</i>/&Delta;<i>t</i> (&deg;C/s); laju pendinginan kritis <i>CCR</i> (&deg;C/s); waktu pendinginan <i>t</i><sub>8/5</sub> antara 800 &deg;C dan 500 &deg;C (lazim dalam pengelasan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur pembacaan CCT: ikuti kurva pendinginan dari suhu austenit turun ke suhu ruang; catat setiap titik potong dengan wilayah ferit, perlit, bainit, serta garis <i>M</i><sub>s</sub>; jumlahkan fraksi fasa yang terlintasi [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja karbon eutektoid, <i>CCR</i> untuk memperoleh 100% martensit (menghindari hidung perlit) adalah sekitar 140 &deg;C/s. Jika pelat tebal didinginkan pada 30 &deg;C/s, kurva memotong daerah perlit sebelum menyentuh <i>M</i><sub>s</sub> sehingga menghasilkan campuran perlit dan martensit. Latihan: jelaskan makna parameter <i>t</i><sub>8/5</sub> pada evaluasi pendinginan HAZ baja struktural.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan gradien suhu spasial antara permukaan luar dan inti batang (dibahas pada Bab 15).</p>
  <h4>Keterkaitan</h4><p>Menjadi inti teknis yang diuraikan rinci pada Bab 12–13 dan diuji lewat Jominy pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap satu diagram CCT berlaku untuk seluruh variasi suhu austenitisasi dan ukuran butir austenit awal.</p>
  </details>
  <details>
  <summary><h3>D. Peran Ukuran Butir Austenit Awal (PAGS) dan Kondisi Austenitisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi parameter awal sebelum pendinginan yang menggeser seluruh kurva kinetika.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana suhu dan waktu pemanasan austenit mengendalikan ukuran butir austenit awal (<i>prior austenite grain size</i>, PAGS) serta pergeseran kurva TTT/CCT [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Batas butir austenit sebagai lokasi nukleasi heterogen utama ferit dan perlit; efek butir kasar menurunkan luas batas butir per satuan volume (<i>S</i><sub>v</sub>), sehingga memperlambat transformasi difusional (menggeser kurva C ke kanan) dan menaikkan kemampuan keras [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Nomor ukuran butir ASTM <i>G</i>; diameter butir rata-rata <i>d</i><sub>&gamma;</sub> (&mu;m); luas batas butir per volume <i>S</i><sub>v</sub> &approx; 2/<i>d</i><sub>&gamma;</sub> (mm<sup>&minus;1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan <i>S</i><sub>v</sub> sebelum dan sesudah pemanasan tinggi: bila suhu austenitisasi dinaikkan hingga melarutkan partikel penjepit butir (seperti AlN/NbC), butir cepat mengasar dan kurva geser ke kanan—namun dengan risiko kerapuhan patah dan retak quench lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan ukuran butir austenit dari <i>d</i><sub>&gamma;</sub> = 20 &mu;m (ASTM 8) menjadi <i>d</i><sub>&gamma;</sub> = 80 &mu;m (ASTM 4) menurunkan luas batas butir per satuan volume <i>S</i><sub>v</sub> = 2/<i>d</i><sub>&gamma;</sub> dari 100 mm<sup>&minus;1</sup> menjadi 25 mm<sup>&minus;1</sup> (turun 75%!). Berkurangnya situs nukleasi ini memperpanjang waktu inkubasi perlit secara nyata. Latihan: sebutkan kerugian mekanik akibat sengaja membesarkan butir austenit terlalu tinggi demi kemampuan keras.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung persamaan kinetika pertumbuhan butir parabolik pada suhu tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan salah satu sumber perbedaan kurva TTT/CCT antar literatur pada Bab 6 dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu austenitisasi 150 &deg;C di atas spesifikasi untuk mempercepat pelarutan karbida tanpa menyadari pengasaran butir dan risiko retak quench.</p>
  </details>
  <details>
  <summary><h3>E. Komposisi Kimia Baja dan Pengaruh Ketidakhomogenan Austenit</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana segregasi karbon dan paduan membelah satu kurva menjadi pita transformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan pengaruh kadar karbon, pelarutan karbida tak sempurna, dan segregasi dendritik (<i>banding</i>) terhadap perilaku TTT/CCT lokal [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Karbida sisa yang belum larut bertindak sebagai inti nukleasi heterogen langsung sehingga mempercepat perlit; segregasi mangan (Mn) memunculkan pita martensit-ferit sejajar arah canai (<i>microstructural banding</i>) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu larut karbida; faktor segregasi lokal <i>k</i><sub>seg</sub> = <i>C</i><sub>max</sub>/<i>C</i><sub>min</sub>; fraksi karbida tak larut.</p>
  <h4>Rumus &amp; prosedur</h4><p>Audit kondisi awal: pastikan waktu tahan austenitisasi cukup untuk menghomogenkan karbon, dan bedakan baja hipoeutektoid (&lt;0,76% C), eutektoid, dan hipereutektoid (&gt;0,76% C) saat memilih kurva acuan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja hipereutektoid 1,0% C (seperti AISI 52100), pemanasan sengaja dilakukan hanya pada ~840 &deg;C (zona &gamma; + Fe<sub>3</sub>C) agar sebagian karbida sferoid tetap tak larut demi ketahanan aus. Karbida ini menurunkan kadar karbon efektif matriks austenit ke ~0,75% C dan sekaligus menggeser kurva perlit ke kiri dibanding kondisi homogen penuh. Latihan: jelaskan mengapa baja canai dengan pita segregasi Mn dapat membentuk jalur kekerasan berlapis.</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan koefisien partisi termodinamika multikomponen berbasis CALPHAD.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan jembatan menuju analisis pengaruh unsur pemadu di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai karbon nominal rata-rata lembar data untuk menghitung <i>M</i><sub>s</sub> ketika sebagian besar karbon masih terikat sebagai karbida tak larut.</p>
  </details>
  <details>
  <summary><h3>F. Peta Alur Buku dan Hubungan Antar-Mekanisme Transformasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan navigasi menyeluruh sepanjang 20 bab dari termodinamika dasar hingga audit industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengaitkan seluruh bab ke dalam empat lapis pemahaman: fisika pendorong (Bab 2–5), anatomi kurva &amp; fasa (Bab 6–11), CCT &amp; kemampuan keras (Bab 12–17), serta penerapan industri (Bab 18–20) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Alur logis dari &Delta;<i>G</i><sub>v</sub> (gaya penggerak) &rarr; nukleasi &amp; difusi &rarr; JMAK &rarr; bentuk huruf C TTT &rarr; perbedaan fasa perlit/bainit/martensit &rarr; CCT &rarr; Jominy &amp; austempering.</p>
  <h4>Definisi &amp; notasi</h4><p>Skala suhu operasi (<i>A</i><sub>3</sub>/<i>A</i><sub>1</sub> &rarr; hidung ~550 &deg;C &rarr; <i>B</i><sub>s</sub> &rarr; <i>M</i><sub>s</sub> &rarr; <i>M</i><sub>f</sub>); peta rujukan primer <code>[S1]</code>–<code>[S8]</code>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan urutan pemetaan setiap kali membaca baja baru: (1) identifikasi <i>A</i><sub>1</sub>/<i>A</i><sub>3</sub>/<i>M</i><sub>s</sub>; (2) periksa letak hidung perlit dan bainit; (3) cocokkan dengan laju pendinginan media; (4) validasi lewat uji kekerasan atau metalografi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: satu komposisi baja 4140 dapat menghasilkan perlit lunak (~200 HB) bila dianil lambat, bainit tangguh (~400 HB) bila di-austemper pada 380 &deg;C, atau martensit sangat keras (&gt;55 HRC sebelum temper) bila dicelup oli. Latihan: kelompokkan Bab 2–20 ke dalam kelompok mekanisme difusional versus tanpa difusi.</p>
  <h4>Batas Cakupan</h4><p>Berfungsi sebagai peta navigasi makro tanpa membahas perhitungan mendetail dari bab selanjutnya.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke keseluruhan alur Bab 2–20.</p>
  <h4>Kesalahan umum</h4><p>Mempelajari bentuk kurva TTT/CCT sebagai hafalan gambar semata tanpa mengaitkannya dengan fisika nukleasi dan difusi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Termodinamika Gaya Penggerak dan Undercooling</h2></summary>
<p><strong>Catatan:</strong> Bab ini meletakkan dasar energi bebas Gibbs yang mendorong austenit tak stabil untuk bertransformasi di bawah suhu kesetimbangan, menjelaskan konsep derajat pendinginan bawah (undercooling) dan perbedaan antara fasa stabil dan metastabil.</p>
  <details>
  <summary><h3>A. Energi Bebas Gibbs sebagai Fungsi Suhu untuk Fasa Austenit dan Ferit</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa fasa FCC (austenit) stabil di suhu tinggi sedangkan BCC (ferit) stabil di suhu rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung perubahan energi bebas volumetrik &Delta;<i>G</i><sub>v</sub> sebagai fungsi derajat pendinginan bawah &Delta;<i>T</i> di sekitar suhu kesetimbangan <i>T</i><sub>E</sub> [S1].</p>
  <h4>Poin bahasan</h4><p>Kurva <i>G</i>(<i>T</i>) dengan kemiringan &minus;<i>S</i>; perpotongan kurva di <i>T</i><sub>E</sub> (&Delta;<i>G</i> = 0); kontribusi entropi vibrasi dan entropi magnetik pada besi murni (<i>A</i><sub>3</sub> = 912 &deg;C) [S1][S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi bebas Gibbs molar <i>G</i> = <i>H</i> &minus; <i>TS</i> (J/mol); entalpi transformasi &Delta;<i>H</i> (J/mol); suhu kesetimbangan <i>T</i><sub>E</sub> (K); undercooling &Delta;<i>T</i> = <i>T</i><sub>E</sub> &minus; <i>T</i> (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pendekatan linier untuk &Delta;<i>T</i> kecil hingga sedang: &Delta;<i>G</i><sub>v</sub> &approx; &minus;(&Delta;<i>H</i><sub>v</sub> &middot; &Delta;<i>T</i>) / <i>T</i><sub>E</sub> (J/m<sup>3</sup>), dengan &Delta;<i>H</i><sub>v</sub> = entalpi peleburan atau transformasi padat per satuan volume [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila suhu kesetimbangan eutektoid <i>T</i><sub>E</sub> = 1.000 K (727 &deg;C) dan entalpi transformasi &Delta;<i>H</i><sub>v</sub> &approx; 6,1&times;10<sup>8</sup> J/m<sup>3</sup> (tipikal orde besar transformasi &gamma;&rarr;perlit), pada undercooling &Delta;<i>T</i> = 50 K gaya penggerak volumetriknya adalah &Delta;<i>G</i><sub>v</sub> = &minus;(6,1&times;10<sup>8</sup> &times; 50)/1.000 = &minus;3,05&times;10<sup>7</sup> J/m<sup>3</sup> (&minus;30,5 MJ/m<sup>3</sup>). Latihan: hitung &Delta;<i>G</i><sub>v</sub> pada &Delta;<i>T</i> = 150 K dengan asumsi &Delta;<i>H</i><sub>v</sub> tetap.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi linier mengabaikan perbedaan kapasitas panas &Delta;<i>C</i><sub>p</sub> antara austenit dan produk transformasi pada undercooling sangat besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi input langsung pada perhitungan jari-jari kritis nukleasi di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Menganggap nilai &Delta;<i>G</i><sub>v</sub> negatif saja sudah cukup menjamin transformasi berlangsung cepat tanpa memeriksa energi aktivasi difusi.</p>
  </details>
  <details>
  <summary><h3>B. Konsep Undercooling Termal dan Batas Metastabilitas</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa baja tetap dapat berada sebagai austenit lewat dingin sebelum berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan perbedaan antara ketidakstabilan termodinamika (&Delta;<i>G</i> &lt; 0) dan rintangan kinetika (&Delta;<i>G</i>*) yang menyebabkan daerah inkubasi di diagram TTT [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Kurva potensial bebas energi ganda; keadaan metastabil vs keadaan kesetimbangan sejati; pengaruh laju pendinginan dalam menggeser suhu mulai transformasi ke undercooling lebih besar [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Derajat undercooling &Delta;<i>T</i> (K); energi penghalang nukleasi &Delta;<i>G</i>* (J); fraksi transformasi <i>f</i>(<i>t</i>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan dua rezim: pada &Delta;<i>T</i> kecil (dekat <i>A</i><sub>1</sub>), gaya penggerak &Delta;<i>G</i><sub>v</sub> terlalu lemah sehingga nukleasi sangat lambat; pada &Delta;<i>T</i> terlalu besar (dekat <i>M</i><sub>s</sub>), difusi membeku meski &Delta;<i>G</i><sub>v</sub> raksasa.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 720 &deg;C (&Delta;<i>T</i> = 7 &deg;C di bawah <i>A</i><sub>1</sub> = 727 &deg;C), atom karbon berdifusi sangat cepat namun &Delta;<i>G</i><sub>v</sub> amat kecil sehingga baja eutektoid membutuhkan ratusan detik sebelum perlit muncul. Pada 550 &deg;C (&Delta;<i>T</i> = 177 &deg;C), keseimbangan gaya penggerak dan mobilitas atom menghasilkan hidung kurva TTT dengan waktu inkubasi &lt;1 detik. Latihan: identifikasi alasan mengapa transformasi &gamma;&rarr;perlit tidak pernah mulai tepat pada 727 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau transformasi fasa padat-padat tanpa membahas undercooling pembekuan logam cair.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar fisika di balik bentuk huruf C pada Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menyangka transformasi isotermal selalu paling cepat terjadi di suhu paling tinggi karena difusi paling cepat.</p>
  </details>
  <details>
  <summary><h3>C. Konstruksi Garis Tangen Bersama pada Diagram Energi Bebas–Komposisi</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan potensial kimia komponen dengan komposisi antarmuka kesetimbangan lokal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan kurva <i>G</i>–<i>X</i><sub>C</sub> untuk menjelaskan kelarutan karbon austenit yang berdekatan dengan ferit dan sementit pada kondisi lewat dingin (ekstrapolasi <i>Hultgren</i>) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Definisi potensial kimia &mu;<sub>Fe</sub> dan &mu;<sub>C</sub>; makna ekstrapolasi batas <i>A</i><sub>cm</sub> dan <i>A</i><sub>3</sub> di bawah <i>A</i><sub>1</sub> (menentukan komposisi austenit bebas sebelum muncul sementit/ferit di wilayah perlit) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Potensial kimia &mu;<sub>i</sub> (J/mol); fraksi mol karbon <i>X</i><sub>C</sub>; gradien aktivitas karbon.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tarik garis tangen bersama antara kurva <i>G</i><sub>&alpha;</sub> dan <i>G</i><sub>&gamma;</sub> pada suhu <i>T</i> &lt; <i>A</i><sub>1</sub> untuk membaca komposisi karbon kesetimbangan lokal pada antarmuka &alpha;/&gamma;, dan tarik pula antara <i>G</i><sub>&gamma;</sub> dan <i>G</i><sub>Fe3C</sub> untuk antarmuka &gamma;/Fe<sub>3</sub>C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di bawah suhu eutektoid 727 &deg;C, perbedaan komposisi karbon &Delta;<i>C</i><sub>&gamma;</sub> antara antarmuka &gamma;/&alpha; dan &gamma;/Fe<sub>3</sub>C membesar seiring turunnya suhu (ekstrapolasi Hultgren). Selisih &Delta;<i>C</i> inilah yang menjadi motor difusi menyamping saat pembentukan lamel perlit semakin cepat dan semakin halus [S2]. Latihan: sebutkan fasa yang harus dikendalikan apabila ekstrapolasi batas <i>A</i><sub>3</sub> menunjukkan &gamma; jenuh terhadap ferit terlebih dulu.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan fungsi analitik energi bebas sub-regular larutan padat Fe–C.</p>
  <h4>Keterkaitan</h4><p>Menyediakan dasar bagi perhitungan kecepatan tumbuh perlit pada Bab 4 dan Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan komposisi karbon batas <i>A</i><sub>3</sub> di suhu 727 &deg;C untuk menjelaskan pertumbuhan perlit di suhu 550 &deg;C.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Kondisi Kesetimbangan Penuh, Paraequilibrium, dan Tanpa Difusi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana unsur paduan substitusi tertinggal ketika kecepatan transformasi tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan transformasi <i>local equilibrium</i> (partisi penuh Mn/Cr/Ni), <i>paraequilibrium</i> (hanya karbon berdifusi), dan <i>diffusionless</i> (martensit) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rasio difusivitas atom interstisial karbon terhadap atom substitusi (Cr, Mn, Mo, Ni) yang berselisih jutaan kali; batas suhu <i>T</i><sub>0</sub> tempat <i>G</i><sub>&gamma;</sub> = <i>G</i><sub>&alpha;</sub> pada komposisi identik [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien difusi karbon <i>D</i><sub>C</sub> vs substitusi <i>D</i><sub>M</sub> (m<sup>2</sup>/s); suhu <i>T</i><sub>0</sub> (K); fraksi partisi unsur paduan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa apakah unsur substitusi punya cukup waktu untuk bergerak melintasi satu jarak atom (&radic;(<i>D</i><sub>M</sub><i>t</i>) &ge; 0,25 nm) selama waktu transformasi <i>t</i>; jika tidak, gunakan asumsi paraequilibrium atau tanpa difusi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 600 &deg;C, atom karbon interstisial mampu berdifusi ratusan kali lebih jauh dalam satu detik daripada atom mangan substitusi yang terikat erat di kisi kristal Fe. Oleh sebab itu transformasi cepat di bawah ~550 &deg;C berlangsung dengan rasio Fe/Mn tetap konstan (<i>paraequilibrium</i>), sementara di atas 700 &deg;C partisi Mn dapat terjadi lebih signifikan. Latihan: urutkan laju difusi dalam besi-&gamma; dari paling lambat ke paling cepat: Cr, C, Mo.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan perhitungan kuantitatif kurva <i>NPLE</i> (negligible partitioning local equilibrium).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan perilaku unsur pemadu pada pergeseran bainit dan martensit di Bab 9, 10, dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan unsur paduan Cr dan Mo selalu terbagi ulang sempurna ke dalam sementit selama pendinginan cepat quenching.</p>
  </details>
  <details>
  <summary><h3>E. Energi Bebas Transformasi Martensitik (Suhu T0 vs Ms)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan alasan mengapa martensit baru terbentuk jauh di bawah suhu kesetimbangan <i>T</i><sub>0</sub>.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung besarnya undercooling ekstra (&Delta;<i>G</i><sup>&gamma;&rarr;&alpha;&prime;</sup>) yang dibutuhkan untuk mengatasi energi regangan geser kisi martensit [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Definisi <i>T</i><sub>0</sub> (kondisi <i>G</i><sub>&gamma;</sub> = <i>G</i><sub>&alpha;&prime;</sub>) vs <i>M</i><sub>s</sub> (tempat |&Delta;<i>G</i>| mencapai ambang kritis ~1.100–1.500 J/mol); energi regangan elastis bentuk pelat dan energi gesekan antarmuka [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu kesetimbangan komposisi sama <i>T</i><sub>0</sub> (K); suhu mulai martensit <i>M</i><sub>s</sub> (K); gaya penggerak kritis &Delta;<i>G</i><sub>crit</sub> (J/mol).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi selisih (<i>T</i><sub>0</sub> &minus; <i>M</i><sub>s</sub>): semakin kuat matriks austenit (karena kadar karbon atau unsur paduan tinggi), semakin besar energi regangan yang harus dilawan sehingga <i>M</i><sub>s</sub> turun makin jauh di bawah <i>T</i><sub>0</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk paduan besi karbon rendah, <i>T</i><sub>0</sub> dapat berada di kisaran 650–700 &deg;C, tetapi <i>M</i><sub>s</sub> aktual baru dimulai di sekitar 400–450 &deg;C—diperlukan undercooling sekitar 200–250 &deg;C di bawah <i>T</i><sub>0</sub> semata untuk menyediakan gaya penggerak ~1.200 J/mol guna mendorong transformasi geser martensit [S2]. Latihan: jelaskan efek penambahan karbon terhadap jarak pemisahan <i>T</i><sub>0</sub> &minus; <i>M</i><sub>s</sub>.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kontribusi energi antar-dislokasi spesifik untuk martensit bilah vs martensit pelat.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar termodinamika bagi Bab 10 (martensit) dan rumus empiris Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan suhu <i>T</i><sub>0</sub> dengan suhu <i>M</i><sub>s</sub> sehingga memperkirakan martensit terbentuk 200 &deg;C terlalu tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Nukleasi Homogen dan Heterogen pada Transformasi Fasa Padat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformulasikan mekanisme lahirnya inti fasa baru di dalam matriks austenit padat, menekankan tambahan suku energi regangan elastis yang tidak ada pada pembekuan cair serta dominasi nukleasi heterogen pada batas butir dan inklusi.</p>
  <details>
  <summary><h3>A. Energi Aktivasi Nukleasi Homogen dengan Suku Regangan Elastis</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penghalang energi dan jari-jari kritis bola fasa baru dalam matriks padat seragam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan persamaan &Delta;<i>G</i>(<i>r</i>) = (4/3)&pi;<i>r</i><sup>3</sup>(&Delta;<i>G</i><sub>v</sub> + &Delta;<i>G</i><sub>s</sub>) + 4&pi;<i>r</i><sup>2</sup>&gamma; untuk fasa padat-padat [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Kompetisi suku volume (pendorong), suku energi permukaan &gamma; (penghambat), dan suku energi regangan elastis &Delta;<i>G</i><sub>s</sub> akibat selisih volume fasa baru vs matriks [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jari-jari inti kritis <i>r</i>* = &minus;2&gamma;/(&Delta;<i>G</i><sub>v</sub> + &Delta;<i>G</i><sub>s</sub>) (nm); penghalang energi kritis &Delta;<i>G</i>* = 16&pi;&gamma;<sup>3</sup> / [3(&Delta;<i>G</i><sub>v</sub> + &Delta;<i>G</i><sub>s</sub>)<sup>2</sup>] (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Pastikan &Delta;<i>G</i><sub>v</sub> bernilai negatif dan |&Delta;<i>G</i><sub>v</sub>| &gt; &Delta;<i>G</i><sub>s</sub> agar nukleasi mungkin terjadi; kemudian turunkan <i>d</i>(&Delta;<i>G</i>)/<i>dr</i> = 0 untuk mendapatkan <i>r</i>* dan &Delta;<i>G</i>* [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: misalkan &gamma; = 0,40 J/m<sup>2</sup>, &Delta;<i>G</i><sub>v</sub> = &minus;2,0&times;10<sup>8</sup> J/m<sup>3</sup>, dan &Delta;<i>G</i><sub>s</sub> = +0,4&times;10<sup>8</sup> J/m<sup>3</sup> (efektif neto &minus;1,6&times;10<sup>8</sup> J/m<sup>3</sup>). Diperoleh <i>r</i>* = 2(0,40)/(1,6&times;10<sup>8</sup>) = 5,0 nm; &Delta;<i>G</i>* = 16&pi;(0,40<sup>3</sup>)/[3(1,6&times;10<sup>8</sup>)<sup>2</sup>] = 4,19&times;10<sup>&minus;17</sup> J. Latihan: hitung kenaikan <i>r</i>* bila &Delta;<i>G</i><sub>s</sub> membesar menjadi +1,0&times;10<sup>8</sup> J/m<sup>3</sup>.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan inti berbentuk bola isotropik; optimasi bentuk piringan tipis (<i>oblate spheroid</i>) untuk menekan regangan elastis tidak diturunkan penuh.</p>
  <h4>Keterkaitan</h4><p>Menggunakan langsung nilai &Delta;<i>G</i><sub>v</sub> dari Bab 2.A sebagai dasar nukleasi heterogen di Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menghilangkan suku energi regangan elastis &Delta;<i>G</i><sub>s</sub> dari model padat-padat sehingga menyamakannya dengan pembekuan cair.</p>
  </details>
  <details>
  <summary><h3>B. Nukleasi Heterogen pada Batas Butir Austenit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ferit, perlit, dan bainit hampir selalu berawal di batas butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung faktor pengurang energi bentuk <i>S</i>(&theta;) untuk inti yang tumbuh pada batas butir, tepi butir, dan sudut butir (<i>corner</i>) [S1].</p>
  <h4>Poin bahasan</h4><p>Penghancuran sebagian luas batas butir &gamma;<sub>&gamma;&gamma;</sub> sebagai bonus energi bebas; rasio energi antarmuka <i>k</i> = &gamma;<sub>&gamma;&gamma;</sub>/(2&gamma;<sub>&alpha;&gamma;</sub>) = cos &theta;; urutan efektivitas: sudut &gt; tepi &gt; permukaan batas butir &gt; dalam butir [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Sudut pembasahan &theta; (&deg;); faktor bentuk <i>S</i>(&theta;) = (2 + cos &theta;)(1 &minus; cos &theta;)<sup>2</sup> / 4; rasio &Delta;<i>G</i>*<sub>het</sub> / &Delta;<i>G</i>*<sub>hom</sub> = <i>S</i>(&theta;).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <i>S</i>(&theta;) dari sudut kontak &theta;; nilai &theta; yang lebih kecil (akibat energi batas butir tinggi relatif terhadap antarmuka baru) menurunkan &Delta;<i>G</i>* secara dramatis hingga ratusan atau ribuan kali lipat [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika sudut kontak inti ferit pada batas butir austenit adalah &theta; = 60&deg; (cos &theta; = 0,5), faktor bentuknya <i>S</i>(60&deg;) = (2 + 0,5)(1 &minus; 0,5)<sup>2</sup>/4 = 2,5 &times; 0,25 / 4 = 0,156 (hanya 15,6% penghalang homogen untuk satu topi bola, dan makin kecil untuk lensa ganda di batas butir!). Pada &theta; = 30&deg;, <i>S</i>(30&deg;) turun ke 0,0129 (~1,3%!). Latihan: hitung <i>S</i>(&theta;) untuk &theta; = 45&deg;.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan koherensi spesifik orientasi kristalografi Kurdjumov–Sachs pada satu sisi batas butir.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara fisik mengapa ukuran butir austenit (Bab 1.D) menggeser kurva TTT/CCT.</p>
  <h4>Kesalahan umum</h4><p>Mengira baja mengalami nukleasi homogen di tengah butir pada pendinginan industri normal.</p>
  </details>
  <details>
  <summary><h3>C. Laju Nukleasi sebagai Fungsi Suhu (Persamaan Arrhenius-Boltzmann)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan puncak maksimum laju nukleasi pada suhu undercooling menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan tren kurva berbentuk lonceng terbalik dari laju nukleasi <i>I</i>(<i>T</i>) sebagai hasil kali faktor penghalang termodinamika dan faktor mobilitas difusi [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Dominasi faktor &Delta;<i>G</i>*/<i>kT</i> (mendekati tak hingga) saat suhu dekat <i>A</i><sub>1</sub>; dominasi energi aktivasi lompatan atom <i>Q</i><sub>d</sub>/<i>kT</i> saat suhu sangat rendah; lokasi puncak laju nukleasi maksimum [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju nukleasi <i>I</i> = &omega;<i>C</i><sub>0</sub> exp[&minus;(&Delta;<i>G</i>* + &Delta;<i>G</i><sub>m</sub>)/(<i>k</i><sub>B</sub><i>T</i>)] (m<sup>&minus;3</sup>&middot;s<sup>&minus;1</sup>); konstanta Boltzmann <i>k</i><sub>B</sub> = 1,381&times;10<sup>&minus;23</sup> J/K; penghalang migrasi atom &Delta;<i>G</i><sub>m</sub> (J).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan tren dua eksponensial berlawanan: saat <i>T</i> turun dari <i>T</i><sub>E</sub>, &Delta;<i>G</i>*/(<i>k</i><sub>B</sub><i>T</i>) turun tajam sehingga <i>I</i> melonjak, namun di bawah suhu puncak, &Delta;<i>G</i><sub>m</sub>/(<i>k</i><sub>B</sub><i>T</i>) membesar dan membekukan nukleasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: tepat di bawah suhu eutektoid (mis. 710 &deg;C), &Delta;<i>G</i>* amat besar sehingga sangat sedikit inti perlit yang lahir dan struktur menjadi sangat kasar. Di sekitar 550 &deg;C, kombinasi &Delta;<i>G</i>* kecil dan mobilitas karbon cukup tinggi melipatgandakan <i>I</i> ribuan kali sehingga menghasilkan perlit amat halus. Latihan: identifikasi suhu mana yang menghasilkan kerapatan inti perlit lebih tinggi: 700 &deg;C atau 580 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan efek kejenuhan situs (<i>site saturation</i>) batas butir selama transformasi berlangsung.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan komponen <i>I</i>(<i>T</i>) yang masuk langsung ke persamaan kinetika JMAK di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menganggap laju nukleasi terus naik tak terbatas seiring suhu diturunkan mendekati suhu ruang.</p>
  </details>
  <details>
  <summary><h3>D. Energi Antarmuka: Koheren, Semi-Koheren, dan Inkoheren</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana kecocokan kisi atom mengendalikan bentuk presipitat dan karbida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kisaran energi antarmuka &gamma; pada batas koheren, semi-koheren, dan inkoheren terhadap kemudahan nukleasi fasa padat [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Batas koheren (&gamma; &approx; 0,05–0,2 J/m<sup>2</sup>, mobilitas rendah namun regangan elastis besar); semi-koheren (&gamma; &approx; 0,2–0,5 J/m<sup>2</sup> dengan dislokasi misfit); inkoheren (&gamma; &approx; 0,5–1,0 J/m<sup>2</sup>, cepat bermigrasi di suhu tinggi) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi antarmuka &gamma; (J/m<sup>2</sup>); ketidaksesuaian kisi &delta; = (<i>a</i><sub>p</sub> &minus; <i>a</i><sub>m</sub>)/<i>a</i><sub>m</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Karena &Delta;<i>G</i>* sebanding dengan &gamma;<sup>3</sup>, perbedaan kecil pada koherensi antarmuka mengubah laju nukleasi secara eksponensial; inti mula-mula cenderung meminimalkan &gamma; dengan orientasi kristal tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penurunan energi antarmuka dari 0,50 J/m<sup>2</sup> (inkoheren) ke 0,25 J/m<sup>2</sup> (koheren/semi-koheren) memangkas nilai &gamma;<sup>3</sup> menjadi (0,5)<sup>3</sup> = 0,125 (hanya 12,5% dari penghalang semula!). Hal ini menjelaskan mengapa banyak presipitat awal terbentuk sebagai pelat atau jarum berorientasi tertentu (Widmanstätten). Latihan: sebutkan perbedaan bentuk tipikal presipitat bila energi antarmuka dominan dibanding energi regangan.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kerapatan dislokasi misfit pada batas semi-koheren.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan morfologi ferit Widmanstätten (Bab 7) dan bainit (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh partikel karbida maupun ferit tumbuh sebagai bola sempurna tanpa arah orientasi kristal.</p>
  </details>
  <details>
  <summary><h3>E. Situs Nukleasi Non-Logam: Inklusi Sulfida dan Oksida pada Baja</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan rekayasa inklusi bersih untuk memicu ferit asikular atau menghindari retak getas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis peran inklusi MnS, TiO<sub>2</sub>, dan Al<sub>2</sub>O<sub>3</sub> sebagai pemicu nukleasi intragranular pada logam las dan baja mikro-paduan [S2].</p>
  <h4>Poin bahasan</h4><p>Pembentukan ferit asikular yang saling mengunci (meningkatkan ketangguhan impak daerah las) pada inklusi oksida titanium; perbedaan inklusi keras merusak fatik versus inklusi terkendali.</p>
  <h4>Definisi &amp; notasi</h4><p>Diameter inklusi efektif (0,5–2 &mu;m untuk nukleasi ferit asikular); kerapatan inklusi per mm<sup>2</sup>; rasio luas permukaan inklusi terhadap batas butir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keseimbangan: gunakan inklusi halus tersebar untuk memecah butir kasar pada las baja struktural, namun tekan seminimal mungkin inklusi besar (&gt;10 &mu;m) pada baja bantalan atau pegas berumur fatik tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada sambungan las baja kapal berkekuatan tinggi, penambahan jejak titanium (Ti) menghasilkan inklusi oksida halus ~1 &mu;m yang bertindak sebagai situs nukleasi ferit asikular di tengah butir austenit kasar, mencegah pertumbuhan ferit Widmanstätten rapuh dan menaikkan ketangguhan Charpy pada suhu &minus;20 &deg;C [S2]. Latihan: sebutkan risiko jika ukuran inklusi oksida membesar melebihi 15 &mu;m.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci termodinamika deoksidasi baja cair di tungku ladle.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan penerapan langsung teori nukleasi heterogen di industri pengelasan modern.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh inklusi non-logam selalu sama buruknya di semua jenis baja tanpa membedakan ukuran dan tujuannya.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Difusi Karbon dan Pertumbuhan Antarmuka</h2></summary>
<p><strong>Catatan:</strong> Bab ini melengkapi komponen nukleasi dengan kinetika pertumbuhan fasa baru: difusi interstisial karbon dalam austenit dan ferit, hukum Fick, serta kecepatan migrasi antarmuka yang mengendalikan tebal lamel perlit dan ketebalan ferit batas butir.</p>
  <details>
  <summary><h3>A. Difusivitas Karbon Interstisial dalam Austenit (FCC) vs. Ferit (BCC)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung seberapa cepat atom karbon bergerak melintasi kedua struktur kristal besi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan koefisien difusi karbon <i>D</i><sub>C</sub> pada fasa &alpha;-Fe (BCC) dan &gamma;-Fe (FCC) memakai persamaan Arrhenius [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Faktor pengemas atom (BCC lebih terbuka APF 0,68 vs FCC lebih rapat APF 0,74); energi aktivasi difusi karbon yang jauh lebih rendah di ferit (~80 kJ/mol) dibanding austenit (~148 kJ/mol) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan <i>D</i> = <i>D</i><sub>0</sub> exp(&minus;<i>Q</i><sub>d</sub>/(<i>R</i><sub>g</sub><i>T</i>)) (m<sup>2</sup>/s); untuk C dalam &alpha;-Fe: <i>D</i><sub>0</sub> = 6,2&times;10<sup>&minus;7</sup> m<sup>2</sup>/s, <i>Q</i><sub>d</sub> = 80 kJ/mol; untuk C dalam &gamma;-Fe: <i>D</i><sub>0</sub> = 2,3&times;10<sup>&minus;5</sup> m<sup>2</sup>/s, <i>Q</i><sub>d</sub> = 148 kJ/mol [S3].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung <i>D</i> pada suhu transformasi yang sama; perhatikan perbedaan 1–2 orde besaran yang membuat pertumbuhan fasa di ferit berlangsung jauh lebih pesat daripada di austenit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu eutektoid 727 &deg;C (1.000 K), <i>D</i><sub>C,&gamma;</sub> = 2,3&times;10<sup>&minus;5</sup> exp(&minus;148.000/(8,314&times;1.000)) = 2,3&times;10<sup>&minus;5</sup> &times; 1,86&times;10<sup>&minus;8</sup> = 4,28&times;10<sup>&minus;13</sup> m<sup>2</sup>/s. Pada suhu sama, <i>D</i><sub>C,&alpha;</sub> = 6,2&times;10<sup>&minus;7</sup> exp(&minus;80.000/8.314) = 4,10&times;10<sup>&minus;11</sup> m<sup>2</sup>/s (sekitar 96&times; lebih cepat di ferit!). Latihan: hitung rasio <i>D</i><sub>C,&alpha;</sub>/<i>D</i><sub>C,&gamma;</sub> pada 600 &deg;C (873 K).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan ketergantungan lemah <i>D</i><sub>C,&gamma;</sub> terhadap konsentrasi karbon lokal.</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter kunci pertumbuhan ferit (Subbab B) dan kecepatan perlit (Bab 8).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai energi aktivasi difusi dalam austenit untuk menghitung laju penemperan martensit/ferit.</p>
  </details>
  <details>
  <summary><h3>B. Pertumbuhan Difusi Planar dan Hukum Parabolik Zener</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan laju penebalan lapisan ferit batas butir (allotriomorph) selama pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung tebal lapisan ferit <i>x</i>(<i>t</i>) menggunakan konstanta laju parabolik dan jarak difusi karakteristik &radic;(<i>Dt</i>) [S1].</p>
  <h4>Poin bahasan</h4><p>Akumulasi karbon di depan antarmuka &alpha;/&gamma; yang terus bergerak; pelambatan laju pertumbuhan seiring waktu (<i>dx</i>/<i>dt</i> &prop; <i>t</i><sup>&minus;1/2</sup>); efek saling bertemu bidang difusi (<i>soft impingement</i>) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal lapisan ferit <i>x</i> = &alpha;<sub>p</sub>&radic;(<i>Dt</i>) (&mu;m); konstanta pertumbuhan parabolik &alpha;<sub>p</sub> (tak berdimensi); jarak difusi karakteristik <i>L</i><sub>d</sub> = &radic;(<i>Dt</i>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah estimasi cepat: (1) hitung <i>D</i><sub>C,&gamma;</sub> pada suhu isotermal; (2) peroleh jarak difusi <i>L</i><sub>d</sub> = &radic;(<i>Dt</i>); (3) periksa rasio terhadap jari-jari butir austenit <i>d</i><sub>&gamma;</sub>/2 untuk menilai apakah bidang difusi mulai bertumpang tindih.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 700 &deg;C (973 K), <i>D</i><sub>C,&gamma;</sub> = 2,3&times;10<sup>&minus;5</sup> exp(&minus;148.000/(8,314&times;973)) = 2,60&times;10<sup>&minus;13</sup> m<sup>2</sup>/s. Dalam waktu 10 detik, jarak difusi karakteristik karbon adalah &radic;(2,60&times;10<sup>&minus;13</sup> &times; 10) = 1,61 &mu;m; dalam 100 detik naik menjadi 5,10 &mu;m (hanya naik &radic;10 = 3,16&times; meski waktu 10&times;!). Latihan: berapa lama waktu yang dibutuhkan karbon agar menempuh jarak difusi 10 &mu;m di austenit pada 700 &deg;C?</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk media semi-tak hingga satu dimensi sebelum tumbukan antarmuka.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterkaitan pertumbuhan ferit proeutektoid pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan ketebalan lapisan ferit bertambah secara linier terhadap waktu di seluruh tahap transformasi.</p>
  </details>
  <details>
  <summary><h3>C. Pertumbuhan Dikendalikan Antarmuka vs. Dikendalikan Difusi</h3></summary>
  <p><strong>Catatan:</strong> Membedakan faktor penghambat gerak batas fasa antara mobilitas atom melintasi antarmuka dan pengangkutan zat terlarut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan laju pertumbuhan <i>v</i><sub>diff</sub> (dikendalikan gradien konsentrasi) terhadap <i>v</i><sub>int</sub> (dikendalikan mobilitas antarmuka) [S1].</p>
  <h4>Poin bahasan</h4><p>Rezim transformasi masif/polimorfik tanpa perubahan komposisi (dikendalikan antarmuka) vs presipitasi &amp; ferit baja karbon (dikendalikan difusi jarak jauh); fenomena hambatan zat terlarut (<i>solute drag</i>) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan antarmuka <i>v</i> (m/s); mobilitas batas <i>M</i> (m<sup>4</sup>/(J&middot;s)); gaya penggerak antarmuka &Delta;<i>G</i><sub>i</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan waktu karakteristik difusi dan transfer atom melintasi antarmuka: langkah paling lambat selalu menentukan laju total transformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada besi murni (0% C), transformasi &gamma;&rarr;&alpha; tidak perlu membuang atom karbon sehingga kecepatannya dikendalikan antarmuka dan berlangsung sangat cepat. Begitu ditambahkan 0,4 wt% C, atom karbon harus dipindahkan keluar dari ferit ke austenit sehingga kendali berpindah ke difusi jarak jauh yang ratusan kali lebih lambat. Latihan: sebutkan contoh transformasi baja lain yang dikendalikan difusi jarak pendek.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model gesekan zat terlarut Cahn untuk unsur paduan substitusi.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kontras dengan transformasi bainit dan martensit tanpa difusi (Bab 9–10).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh pertumbuhan fasa baja hanya dibatasi oleh koefisien difusi karbon tunggal.</p>
  </details>
  <details>
  <summary><h3>D. Difusi Jalur Cepat pada Batas Butir dan Jaringan Dislokasi</h3></summary>
  <p><strong>Catatan:</strong> Menilai kontribusi difusi pipa (<i>pipe diffusion</i>) pada suhu rendah ketika difusi kisi melambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan energi aktivasi difusi kisi (<i>Q</i><sub>l</sub>) terhadap batas butir (<i>Q</i><sub>gb</sub>) dan dislokasi (<i>Q</i><sub>d</sub>) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rasio tipikal <i>Q</i><sub>gb</sub> &approx; 0,5&middot;<i>Q</i><sub>l</sub>; efek nyata saat suhu transformasi turun di bawah ~0,5 <i>T</i><sub>m</sub>; peran struktur mikro berbutir halus dalam mempercepat transformasi batas butir (<i>allotriomorph</i>).</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien difusi batas butir <i>D</i><sub>gb</sub>; lebar efektif batas &delta; &approx; 0,5 nm; fluks total relatif terhadap ukuran butir <i>d</i>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kontribusi efektif <i>D</i><sub>eff</sub> = <i>D</i><sub>l</sub> + (&delta;/<i>d</i>)<i>D</i><sub>gb</sub>; semakin kecil ukuran butir <i>d</i>, semakin dominan peran difusi batas butir di suhu sedang-rendah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: di suhu tinggi (~950 &deg;C), difusi kisi mendominasi karena luas penampang volume jauh melampaui ketebalan batas &delta; = 0,5 nm. Namun di suhu menengah (~500 &deg;C), <i>D</i><sub>gb</sub> bisa ribuan hingga jutaan kali lebih besar dari <i>D</i><sub>l</sub> sehingga pengangkutan unsur pemadu lebih mudah terjadi sepanjang batas butir (<i>collector plate mechanism</i>). Latihan: sebutkan implikasi deformasi awal (<i>cold work</i> / dislokasi rapat) terhadap laju transformasi difusional.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung profil difusi Whipple/Suzuoka untuk eksperimen pelacak radioaktif.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan percepatan nukleasi/pertumbuhan pada baja termo-mekanik (TMCP).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek kepadatan dislokasi hasil deformasi panas terhadap percepatan pembentukan ferit.</p>
  </details>
  <details>
  <summary><h3>E. Efek Unsur Pemadu Substitusi terhadap Difusi Karbon</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana Cr, Mo, Si, dan Mn memodifikasi aktivitas dan laju difusi karbon.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis fenomena interaksi kimia (parameter interaksi Wagner) antara unsur pemadu pembentuk karbida terhadap mobilitas karbon dalam austenit [S2].</p>
  <h4>Poin bahasan</h4><p>Afinitas kuat Cr, Mo, V, Ti terhadap karbon (menurunkan aktivitas karbon dan menghambat difusi keluar); efek Si yang menaikkan aktivitas karbon dan menghambat presipitasi sementit (penting untuk baja bainit tanpa karbida dan TRIP) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Koefisien aktivitas karbon <i>a</i><sub>C</sub>; gradien aktivitas terhadap gradien konsentrasi (difusi menanjak / <i>uphill diffusion</i>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi jenis unsur: unsur pembentuk karbida kuat (Cr, Mo, V) memperlambat pertumbuhan perlit dan menggeser hidung kurva ke kanan; Si memperlambat sementit tanpa mengubah <i>M</i><sub>s</sub> drastis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan 1,5–2,0 wt% silikon (Si) pada baja bainit modern menekan kelarutan Si dalam sementit hingga hampir nol, sehingga mencegah presipitasi sementit rapuh selama transformasi bainit dan menjaga austenit sisa kaya karbon tetap stabil di suhu ruang [S2]. Latihan: jelaskan secara kualitatif mengapa karbon dapat berdifusi dari daerah berkadar Si tinggi ke daerah berkadar Si rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung tabel lengkap koefisien interaksi Wagner multikomponen.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kimia dasar dengan pergeseran hidung kurva pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menganggap karbon selalu berdifusi dari konsentrasi tinggi ke rendah pada sambungan baja beda komposisi tanpa mengecek gradien aktivitas.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Kinetika Isotermal dan Persamaan JMAK (Avrami)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menjembatani mekanisme mikroskopis nukleasi dan pertumbuhan dengan kurva fraksi transformasi berbentuk huruf S (sigmoidal) yang secara langsung membentuk titik 1%, 50%, dan 99% pada setiap ketinggian suhu diagram TTT.</p>
  <details>
  <summary><h3>A. Konsep Volume Tereksploitasi vs. Volume Diperluas (Extended Volume)</h3></summary>
  <p><strong>Catatan:</strong> Mengatasi persoalan tumpang tindih (impingement) antar-butir fasa baru yang sedang tumbuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menurunkan hubungan eksponensial dasar Avrami antara fraksi volume nyata <i>f</i>(<i>t</i>) dan fraksi volume perluasan <i>f</i><sub>ex</sub>(<i>t</i>) [S1][S6].</p>
  <h4>Poin bahasan</h4><p>Mengapa penjumlahan volume pertumbuhan sederhana melebihi 100%; koreksi probabilitas daerah belum bertransformasi (1 &minus; <i>f</i>) untuk memperoleh <i>df</i> = (1 &minus; <i>f</i>)<i>df</i><sub>ex</sub> [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi transformasi nyata <i>f</i> (0 &le; <i>f</i> &le; 1); fraksi perluasan fiktif <i>f</i><sub>ex</sub>; konstanta kinetika <i>k</i>(<i>T</i>) (s<sup>&minus;n</sup>); eksponen Avrami <i>n</i>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Integrasikan <i>df</i>/(1 &minus; <i>f</i>) = <i>df</i><sub>ex</sub> dari 0 ke <i>t</i> sehingga diperoleh <i>f</i>(<i>t</i>) = 1 &minus; exp(&minus;<i>f</i><sub>ex</sub>) = 1 &minus; exp(&minus;<i>kt</i><sup>n</sup>) [S1][S3][S6].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: ketika <i>f</i><sub>ex</sub> = 0,10 (masih awal), fraksi nyata <i>f</i> = 1 &minus; exp(&minus;0,10) = 0,0952 (hampir sama!). Saat <i>f</i><sub>ex</sub> = 1,0, fraksi nyata baru mencapai <i>f</i> = 1 &minus; exp(&minus;1,0) = 0,6321 (63,2% karena banyak butir mulai bertabrakan). Saat <i>f</i><sub>ex</sub> = 4,605, <i>f</i> = 0,99 (99% selesai!). Latihan: hitung nilai <i>f</i><sub>ex</sub> yang dibutuhkan untuk mencapai tepat 50% transformasi.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan distribusi nukleasi acak spasial seragam di seluruh volume.</p>
  <h4>Keterkaitan</h4><p>Menjadi inti konstruksi titik mulai dan selesai diagram TTT pada Subbab B–C.</p>
  <h4>Kesalahan umum</h4><p>Mengira transformasi berlangsung 99% saat <i>f</i><sub>ex</sub> = 0,99 tanpa koreksi eksponensial tumbukan antar-butir.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Eksponen Avrami (n) dan Konstanta Kinetika (k)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan bentuk kurva sigmoidal eksperimen dengan mekanisme nukleasi dan geometri pertumbuhan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Melinearisasi persamaan JMAK memakai plot log ganda (ln[ln(1/(1&minus;<i>f</i>))] vs ln <i>t</i>) untuk mengekstrak parameter <i>n</i> dan <i>k</i> [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Interpretasi nilai klasik <i>n</i>: pertumbuhan 3D dengan nukleasi kontinu (<i>n</i> = 4), pertumbuhan 3D dari inti tetap/jenuh (<i>n</i> = 3), pertumbuhan jarum/pelat terkendali difusi (<i>n</i> = 1,5–2,5), penebalan batas butir (<i>n</i> = 1) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kemiringan garis lurus <i>n</i> (eksponen Avrami); titik potong sumbu-y ln(<i>k</i>); persamaan garis ln[&minus;ln(1&minus;<i>f</i>)] = ln <i>k</i> + <i>n</i>&middot;ln <i>t</i>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah regresi: (1) potong data fraksi 0,05 &le; <i>f</i> &le; 0,95 untuk menghindari derau ujung; (2) plot <i>y</i> = ln[&minus;ln(1&minus;<i>f</i>)] terhadap <i>x</i> = ln <i>t</i>; (3) baca gradien <i>n</i> dan intersep ln <i>k</i>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila transformasi perlit isotermal memiliki <i>n</i> = 3 dan mencapai <i>f</i> = 0,50 pada <i>t</i><sub>50</sub> = 10 s, maka ln[&minus;ln(0,5)] = ln(0,6931) = &minus;0,3665 = ln <i>k</i> + 3 ln(10), sehingga <i>k</i> = 0,6931 / 1.000 = 6,93&times;10<sup>&minus;4</sup> s<sup>&minus;3</sup>. Dari sini waktu selesai 99% (<i>f</i> = 0,99) adalah <i>t</i><sub>99</sub> = [4,605 / 6,93&times;10<sup>&minus;4</sup>]<sup>1/3</sup> = 18,8 s. Latihan: hitung rasio <i>t</i><sub>99</sub>/<i>t</i><sub>01</sub> untuk nilai <i>n</i> = 4 dan <i>n</i> = 2.</p>
  <h4>Batas Cakupan</h4><p>Tidak memperhitungkan pergeseran nilai <i>n</i> selama transformasi (multimekanisme) atau perubahan suhu.</p>
  <h4>Keterkaitan</h4><p>Menyediakan rumus langsung untuk menghitung lebar pita waktu TTT di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan mekanisme mikro tunggal hanya dari satu angka <i>n</i> tanpa verifikasi pengamatan metalografi.</p>
  </details>
  <details>
  <summary><h3>C. Hubungan Kurva Sigmoidal dengan Titik 1%, 50%, dan 99% di Diagram TTT</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan lebar pita antara garis awal dan garis akhir transformasi dalam skala log waktu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menghitung jarak horizontal konstan (log<sub>10</sub> <i>t</i><sub>99</sub> &minus; log<sub>10</sub> <i>t</i><sub>01</sub>) pada diagram TTT berdasarkan nilai <i>n</i> JMAK [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Mengapa batas 'mulai' didefinisikan 1% (0,01) dan 'selesai' 99% (0,99) bukan 0% dan 100%; ketergantungan lebar pita pada eksponen <i>n</i> [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu mulai <i>t</i><sub>01</sub> = [&minus;ln(0,99)/<i>k</i>]<sup>1/n</sup>; waktu selesai <i>t</i><sub>99</sub> = [&minus;ln(0,01)/<i>k</i>]<sup>1/n</sup>; rasio rentang <i>t</i><sub>99</sub>/<i>t</i><sub>01</sub> = (4,605 / 0,01005)<sup>1/n</sup> = (458,2)<sup>1/n</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan rumus logaritma lebar pita: &Delta;(log<sub>10</sub> <i>t</i>) = (2,661) / <i>n</i> dekade. Bila <i>n</i> = 3, pita 1%–99% selalu selebar ~0,89 dekade waktu!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika suatu baja mengalami transformasi dengan <i>n</i> = 3 dan waktu mulai <i>t</i><sub>01</sub> = 2,0 s, maka <i>t</i><sub>99</sub> = 2,0 &times; (458,2)<sup>1/3</sup> = 2,0 &times; 7,71 = 15,4 s (selebar 0,89 dekade pada sumbu logaritmik!). Bila <i>n</i> turun ke 1,5 (pertumbuhan pelat/jarum lebih lambat bertumbukan), rasio melebar menjadi (458,2)<sup>1/1,5</sup> = 59,4&times; (1,77 dekade). Latihan: hitung <i>t</i><sub>50</sub> untuk contoh <i>n</i> = 3 dan <i>t</i><sub>01</sub> = 2,0 s.</p>
  <h4>Batas Cakupan</h4><p>Berlaku untuk kurva sigmoidal tunggal satu fasa tanpa tumpang tindih dua reaksi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara matematis geometri kurva C paralel pada Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menganggap titik 'mulai' pada kurva TTT berarti atom baru pertama kali berubah pada 0,0% (padahal 1% sudah mengandung triliunan kristal!).</p>
  </details>
  <details>
  <summary><h3>D. Kecepatan Transformasi Timbal Balik Waktu Setengah (1/t50)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju transformasi rata-rata langsung dengan koordinat tengah kurva TTT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menggunakan indikator <i>R</i> = 1/<i>t</i><sub>50</sub> untuk membandingkan kecepatan transformasi baja pada berbagai suhu isotermal [S3].</p>
  <h4>Poin bahasan</h4><p>Definisi laju transformasi <i>R</i> = 1/<i>t</i><sub>0,5</sub> (s<sup>&minus;1</sup>); bentuk lonceng <i>R</i>(<i>T</i>) sebagai kebalikan persis dari bentuk huruf C pada diagram TTT [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu setengah transformasi <i>t</i><sub>0,5</sub> (s); laju transformasi <i>R</i> = 1/<i>t</i><sub>0,5</sub> (s<sup>&minus;1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Plot <i>R</i> terhadap <i>T</i> untuk menemukan suhu transformasi tercepat (puncak lonceng = hidung kurva TTT); bandingkan nilai puncak <i>R</i><sub>max</sub> antar-grade baja.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila baja karbon 1080 pada 550 &deg;C mencapai 50% transformasi dalam <i>t</i><sub>0,5</sub> = 2,5 s, maka laju transformasinya <i>R</i> = 1/2,5 = 0,40 s<sup>&minus;1</sup>. Bila paduan 4340 pada 550 &deg;C butuh <i>t</i><sub>0,5</sub> = 400 s, lajunya hanya 0,0025 s<sup>&minus;1</sup> (160&times; lebih lambat!). Latihan: jika suatu baja butuh 1.000 s pada 650 &deg;C untuk mencapai 50%, hitung nilai laju <i>R</i>-nya.</p>
  <h4>Batas Cakupan</h4><p>Hanya dipakai sebagai indikator skalar pembanding cepat, tidak menggantikan kurva JMAK penuh.</p>
  <h4>Keterkaitan</h4><p>Menjembatani grafik kinetika lab dengan hidung kurva TTT di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waktu selesai 99% dan 50% secara tercampur saat membandingkan laju transformasi dua buku referensi.</p>
  </details>
  <details>
  <summary><h3>E. Aturan Aditivitas Scheil untuk Perhitungan Pendinginan Kontinu Awal</h3></summary>
  <p><strong>Catatan:</strong> Memperkirakan awal transformasi pendinginan miring langsung dari data isotermal TTT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan jumlah fraksi waktu inkubasi &Sigma;(&Delta;<i>t</i><sub>i</sub>/&tau;<sub>i</sub>(<i>T</i>)) = 1 guna memprediksi saat transformasi dimulai pada pendinginan bertahap atau miring [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Asumsi <i>isokinetic</i> (tidak bergantung sejarah suhu sebelumnya); batas kesalahan aturan Scheil ketika terjadi perubahan mekanisme antara ferit, perlit, dan bainit [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Langkah waktu &Delta;<i>t</i><sub>i</sub> (s) di suhu rata-rata <i>T</i><sub>i</sub>; waktu inkubasi isotermal &tau;<sub>i</sub>(<i>T</i><sub>i</sub>) dari kurva mulai TTT (s); indeks akumulasi <i>S</i>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bagi kurva pendinginan kontinu ke <i>N</i> tangga suhu kecil; hitung rasio &Delta;<i>t</i><sub>i</sub>/&tau;<sub>i</sub> pada tiap tangga; jumlahkan kumulatif; transformasi diprediksi mulai saat &Sigma;(&Delta;<i>t</i><sub>i</sub>/&tau;<sub>i</sub>) mencapai 1,0 [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendinginan melintasi 3 langkah: 1 s di 650 &deg;C (&tau; = 10 s), 2 s di 600 &deg;C (&tau; = 5 s), dan 1 s di 550 &deg;C (&tau; = 2 s). Jumlah fraksi inkubasi = 1/10 + 2/5 + 1/2 = 0,10 + 0,40 + 0,50 = 1,00 &rarr; transformasi tepat mulai di akhir langkah ke-3! Latihan: periksa apakah pendinginan lebih cepat (0,5 s di setiap langkah di atas) masih terhindar dari awal perlit.</p>
  <h4>Batas Cakupan</h4><p>Hanya valid untuk kondisi isokinetik murni; prediksi akhir transformasi membutuhkan integrasi diferensial JMAK.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan matematis utama menuju Bab 12 (transisi TTT ke CCT).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan aturan Scheil melintasi wilayah terpisah ferit-perlit dan bainit sebagai satu jumlah waktu inkubasi tunggal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Anatomi Kurva TTT (Hidung Kurva, Batas Atas dan Bawah)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh setiap fitur visual dan makna fisik kurva TTT baja karbon: batas atas asimtotik A1, hidung kurva (nose), pemisahan teluk bainit dan teluk perlit, serta batas bawah transformasi tanpa difusi Ms–Mf.</p>
  <details>
  <summary><h3>A. Asal Fisik Bentuk Huruf C dan Lokasi Hidung Kurva (Nose)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara terpadu mengapa waktu inkubasi mencapai minimum tepat di sekitar 550 °C.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memadukan kenaikan gaya penggerak (&Delta;<i>G</i><sub>v</sub>) dan penurunan difusivitas (<i>D</i><sub>C</sub>) untuk memetakan posisi hidung kurva TTT baja karbon [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Batas atas asimtotik di <i>A</i><sub>1</sub> (waktu menuju &infin; karena &Delta;<i>G</i><sub>v</sub> &rarr; 0); batas bawah difusional di bawah ~250–300 &deg;C (difusi membeku); titik minimum waktu di hidung (~520–560 &deg;C pada baja karbon polos) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu hidung <i>T</i><sub>nose</sub> (&deg;C); waktu minimum inkubasi <i>t</i><sub>nose</sub> (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan dua aturan praktis: di atas <i>T</i><sub>nose</sub>, kecepatan transformasi dikendalikan oleh gaya penggerak (&Delta;<i>T</i>); di bawah <i>T</i><sub>nose</sub>, kecepatan dikendalikan oleh mobilitas atom (difusi).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja karbon eutektoid AISI 1080, suhu hidung berada di sekitar 550 &deg;C dengan waktu inkubasi ~0,5–0,8 s. Pada 675 &deg;C (hanya 52 &deg;C di bawah <i>A</i><sub>1</sub>), waktu mulai naik menjadi ~10 s; pada 350 &deg;C (suhu rendah), waktu mulai juga naik menjadi ~10 s. Latihan: sebutkan strategi tercepat untuk menembus hidung kurva TTT tanpa membentuk perlit saat quenching.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemisahan hidung ganda pada baja paduan tinggi (dibahas pada Subbab C).</p>
  <h4>Keterkaitan</h4><p>Menerapkan hasil Bab 2–5 ke pembacaan grafik TTT utuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira bentuk huruf C disebabkan oleh perubahan struktur kristal tunggal di 550 &deg;C, padahal merupakan akibat kompetisi &Delta;<i>G</i><sub>v</sub> vs difusi.</p>
  </details>
  <details>
  <summary><h3>B. Batas Atas Transformasi (A1, A3, dan Acm) pada Baja Karbon</h3></summary>
  <p><strong>Catatan:</strong> Membedakan garis kesetimbangan atas yang membatasi pembentukan ferit/sementit proeutektoid dan perlit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menentukan posisi garis horizontal atas diagram TTT untuk baja hipoeutektoid, eutektoid, dan hipereutektoid [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Area di antara <i>A</i><sub>3</sub> dan <i>A</i><sub>1</sub> (hanya ferit proeutektoid terbentuk); area di antara <i>A</i><sub>cm</sub> dan <i>A</i><sub>1</sub> (hanya sementit proeutektoid terbentuk); area di bawah <i>A</i><sub>1</sub> (transformasi eutektoid perlit) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu <i>A</i><sub>1</sub> = 727 &deg;C (baja karbon); <i>A</i><sub>3</sub> (&deg;C, turun seiring %C naik); <i>A</i><sub>cm</sub> (&deg;C, naik seiring %C naik).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kadar karbon terlebih dahulu: bila %C &lt; 0,76, periksa keberadaan kantong ferit di atas 727 &deg;C; bila %C &gt; 0,76, periksa jaringan sementit rapuh di batas butir di antara <i>A</i><sub>cm</sub> dan <i>A</i><sub>1</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja hipoeutektoid AISI 1045 (0,45% C), suhu <i>A</i><sub>3</sub> &approx; 780 &deg;C dan <i>A</i><sub>1</sub> = 727 &deg;C. Bila 1045 ditahan isotermal pada 750 &deg;C, ferit proeutektoid akan mengendap tetapi austenit sisanya tidak akan pernah berubah menjadi perlit selama suhu tetap di atas 727 &deg;C. Latihan: prediksi fasa yang muncul jika baja 1095 (0,95% C) ditahan di antara <i>A</i><sub>cm</sub> (~800 &deg;C) dan <i>A</i><sub>1</sub> (727 &deg;C).</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk batas kesetimbangan biner Fe–C; pergeseran suhu <i>A</i><sub>1</sub>/<i>A</i><sub>3</sub> oleh paduan dibahas pada Bab 11.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan diagram Fe–Fe3C (Bab 1.A) langsung ke tepi atas grafik TTT.</p>
  <h4>Kesalahan umum</h4><p>Mencari kurva perlit pada daerah suhu antara <i>A</i><sub>3</sub> dan <i>A</i><sub>1</sub> untuk baja karbon rendah.</p>
  </details>
  <details>
  <summary><h3>C. Pemisahan Hidung Perlit dan Hidung Bainit (Bay Area)</h3></summary>
  <p><strong>Catatan:</strong> Memahami fenomena dua huruf C terpisah pada baja paduan sedang seperti AISI 4340.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan terbentuknya teluk austenit metastabil (<i>bay</i>) di kisaran 450–550 &deg;C akibat perbedaan efek unsur pemadu pada perlit versus bainit [S2].</p>
  <h4>Poin bahasan</h4><p>Baja karbon polos hanya menampilkan satu hidung halus yang menyatu; penambahan Cr, Mo, dan V jauh lebih memperlambat difusi perlit dibanding transformasi bainit geser-difusi sehingga membuka celah teluk austenit (<i>austenite bay</i>) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu teluk <i>T</i><sub>bay</sub> (&deg;C); suhu mulai bainit <i>B</i><sub>s</sub> (&deg;C); waktu tunda minimum perlit vs bainit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan celah teluk <i>bay</i> sebagai jendela aman pada proses tempa-martempering (<i>ausforming</i>) untuk mendeformasi austenit sebelum diubah menjadi martensit sangat halus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja paduan tinggi Ni-Cr-Mo seperti AISI 4340, hidung perlit bergeser hingga &gt;1.000 detik di sekitar 650 &deg;C sedangkan hidung bainit muncul di sekitar 450 &deg;C dalam ~15–20 detik [S2]. Di antara keduanya (~550 &deg;C) terbuka teluk stabil selama ribuan detik. Latihan: sebutkan manfaat praktis adanya teluk austenit pada pengerasan poros tebal.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung profil termodinamika kurva <i>B</i><sub>s</sub> untuk seluruh sistem paduan Fe-C-X.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar pemilihan paduan bainitik dan proses martempering di Bab 14 dan Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh baja selalu memiliki satu hidung kurva tunggal tepat di 550 &deg;C seperti baja 1080.</p>
  </details>
  <details>
  <summary><h3>D. Batas Bawah Difusional: Garis Horizontal Ms, M50, dan M90 (Mf)</h3></summary>
  <p><strong>Catatan:</strong> Membedakan zona transformasi bergantung waktu dari zona transformasi bergantung suhu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mengapa garis transformasi martensit digambar lurus horizontal sejajar sumbu waktu pada diagram TTT [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Sifat <i>athermal</i> transformasi martensit: fraksi martensit hanya ditentukan oleh seberapa jauh suhu turun di bawah <i>M</i><sub>s</sub>, bukan berapa lama ditahan pada suhu tetap tersebut [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu mulai martensit <i>M</i><sub>s</sub> (&deg;C); <i>M</i><sub>50</sub> (50% martensit); <i>M</i><sub>90</sub> (90%); suhu akhir martensit <i>M</i><sub>f</sub> (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Begitu suhu menyentuh <i>M</i><sub>s</sub>, hentikan pembacaan garis horizontal sebagai fungsi waktu; hitung fraksi martensit langsung dari persamaan Koistinen-Marburger (Bab 10).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja 1080 (<i>M</i><sub>s</sub> &approx; 220 &deg;C, <i>M</i><sub>f</sub> &approx; 90 &deg;C), menahan baja pada 150 &deg;C selama 10 detik atau 1 jam tetap menghasilkan fraksi martensit awal yang sama (sekitar 54%). Transformasi baru bertambah jika suhu kembali diturunkan mendekati 90 &deg;C. Latihan: sebutkan arti praktis ketika suatu baja paduan karbon tinggi memiliki nilai <i>M</i><sub>f</sub> di bawah 0 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan fenomena langka martensit isotermal pada baja tahan karat khusus/Fe-Ni-Mn.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis kuantitatif penuh pada Bab 10 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menunggu pada suhu tepat di antara <i>M</i><sub>s</sub> dan <i>M</i><sub>f</sub> selama berjam-jam dengan harapan 100% austenit akan berubah menjadi martensit.</p>
  </details>
  <details>
  <summary><h3>E. Zona Transformasi Parsial dan Campuran Struktur Mikro</h3></summary>
  <p><strong>Catatan:</strong> Merancang struktur mikro campuran (dupleks/bainit-martensit) dengan memotong waktu tahan isotermal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Memprediksi komposisi akhir baja ketika penahanan isotermal dihentikan di tengah pita (mis. pada <i>f</i> = 50%) lalu didinginkan cepat ke suhu ruang [S3].</p>
  <h4>Poin bahasan</h4><p>Austenit yang belum sempat bertransformasi pada suhu tinggi akan berubah menjadi martensit begitu suhu dijatuhkan melewati <i>M</i><sub>s</sub>; perbedaan sifat struktur campuran vs homogen.</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi fasa awal <i>f</i><sub>1</sub> (perlit/bainit) dan fraksi sisa (1 &minus; <i>f</i><sub>1</sub>) yang menjadi martensit saat quench akhir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pembacaan jalur bertahap: (1) catat fraksi <i>f</i><sub>1</sub> yang terbentuk pada suhu tahan <i>T</i><sub>1</sub> hingga waktu <i>t</i><sub>1</sub>; (2) tarik vertikal turun ke suhu ruang; (3) seluruh sisa (1 &minus; <i>f</i><sub>1</sub>) dikonversi menjadi martensit (bila melewati <i>M</i><sub>s</sub> dan tidak memotong hidung lain).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 1080 didinginkan cepat ke 650 &deg;C dan ditahan hingga kurva 50% (sekitar 50% perlit), lalu langsung dicelup air ke 25 &deg;C. Hasil akhirnya adalah 50% perlit kasar + 50% martensit keras. Bila ditahan dulu hingga melewati kurva selesai 99%, pencelupan air berikutnya tidak menghasilkan martensit sama sekali! Latihan: prediksi struktur akhir baja 1080 jika ditahan di 350 &deg;C hingga 50% lalu dicelup air.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung pengayaan karbon lokal pada austenit sisa akibat pembentukan ferit atau bainit sebelumnya.</p>
  <h4>Keterkaitan</h4><p>Menjadi latihan langsung pembacaan kurva TTT kompleks sebelum studi CCT di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh baja selalu berubah menjadi bainit atau martensit ketika dicelup air dari suhu tahan isotermal meski waktu tahannya sudah melewati garis 99% selesai.</p>
  </details>
  <details>
  <summary><h3>F. Perbandingan Kurva TTT: Baja Karbon Rendah, Sedang, dan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Mengenali pola pergeseran kurva akibat kenaikan kadar karbon dari 0,2% hingga 1,2%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan letak hidung kurva dan garis <i>M</i><sub>s</sub>/<i>M</i><sub>f</sub> di antara baja AISI 1020, 1045, 1080, dan 1095 [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Mengapa baja karbon rendah sulit dikeraskan penuh (hidung &lt;0,1 s); posisi waktu inkubasi terpanjang di sekitar eutektoid 0,8% C; penurunan tajam <i>M</i><sub>s</sub> seiring meningkatnya karbon terlarut [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kadar karbon (wt% C); waktu minimum hidung <i>t</i><sub>nose</sub> (s); <i>M</i><sub>s</sub> (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva 1045 vs 1080 vs 1095: karbon memperbesar kelarutan dan memperlambat transformasi difusional menuju eutektoid, tetapi karbon di atas 0,8% C kembali memicu presipitasi sementit awal yang mempercepat awal transformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: garis <i>M</i><sub>s</sub> turun tajam seiring kenaikan karbon: pada baja 0,2% C (<i>M</i><sub>s</sub> &approx; 430 &deg;C), 0,45% C (~340 &deg;C), 0,8% C (~220 &deg;C), hingga 1,0% C (~170 &deg;C) dengan <i>M</i><sub>f</sub> yang sudah merosot mendekati atau di bawah suhu ruang—menjelaskan munculnya austenit sisa pada baja perkakas karbon tinggi [S2]. Latihan: sebutkan alasan mengapa baja 1020 hampir tidak pernah dipakai sebagai pegas atau pisau keras penuh.</p>
  <h4>Batas Cakupan</h4><p>Hanya membandingkan baja karbon polos (tanpa Cr/Ni/Mo); efek unsur pemadu dibahas tuntas pada Bab 14.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan konteks sebelum kajian mendalam masing-masing fasa pada Bab 7–10.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan kenaikan karbon selalu menggeser hidung kurva ke kanan tanpa henti, padahal di atas eutektoid sementit proeutektoid justru mempercepat nukleasi awal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Transformasi Austenite ke Ferrit dan Sementit Proeutektoid</h2></summary>
<p><strong>Catatan:</strong> Bab ini memfokuskan pembahasan pada fasa awal yang mendahului reaksi eutektoid—ferit proeutektoid pada baja hipoeutektoid dan sementit proeutektoid pada baja hipereutektoid—serta morfologi Dubé yang menentukan ketangguhan dan sifat mekanik baja.</p>
  <details>
  <summary><h3>A. Morfologi Ferit Proeutektoid (Sistem Klasifikasi Dubé)</h3></summary>
  <p><strong>Catatan:</strong> Mengenali bentuk mikroskopis ferit yang lahir sebagai fungsi derajat undercooling dan ukuran butir.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan ferit <i>allotriomorph</i> batas butir, pelat <i>Widmanstätten</i> primer/sekunder, dan ferit <i>idiomorph</i> intragranular [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Hubungan langsung suhu pembentukan dengan morfologi: di dekat <i>A</i><sub>3</sub> (undercooling kecil) tumbuh allotriomorph halus di batas butir; pada undercooling sedang dan butir kasar tumbuh pelat tajam Widmanstätten; efek ketangguhan patah rendah pelat Widmanstätten [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu <i>A</i><sub>3</sub> (&deg;C); derajat undercooling &Delta;<i>T</i> = <i>A</i><sub>3</sub> &minus; <i>T</i>; rasio aspek pelat (panjang/lebar).</p>
  <h4>Rumus &amp; prosedur</h4><p>Amati penampang metalografi: identifikasi apakah ferit hanya menyelimuti batas butir lama (allotriomorph) atau memancarkan bilah tajam menembus inti butir (Widmanstätten), lalu korelasikan dengan laju pendinginan dan ukuran butir austenit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada logam las baja karbon rendah yang mengalami pemanasan puncak &gt;1.200 &deg;C (butir austenit kasar), pendinginan udara sedang kerap menumbuhkan ferit Widmanstätten memanjang yang membelah butir dan menjadi jalur patah belah (cleavage), menurunkan ketangguhan impak Charpy dibanding ferit poligonal halus. Latihan: sebutkan dua cara meminimalkan pembentukan ferit Widmanstätten pada baja struktural.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup ferit asikular hasil rekayasa inklusi oksida secara kuantitatif (disebut di Bab 3.E).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan pembahasan nukleasi batas butir (Bab 3.B) ke bentuk nyata baja karbon rendah.</p>
  <h4>Kesalahan umum</h4><p>Menilai dua baja berkadar ferit 70% pasti memiliki ketangguhan sama tanpa membedakan morfologi poligonal halus vs pelat Widmanstätten.</p>
  </details>
  <details>
  <summary><h3>B. Keseimbangan Fraksi Ferit Proeutektoid dengan Aturan Lengan (Lever Rule)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas maksimum teoritis ferit proeutektoid sebagai pembanding hasil pendinginan cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan aturan lengan diagram Fe–Fe3C dan mengevaluasi penyusutan fraksi ferit proeutektoid ketika laju pendinginan dinaikkan (<i>pseudo-eutektoid</i>) [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Fraksi kesetimbangan pada 727 &deg;C; pergeseran komposisi perlit ke kanan/kiri pada pendinginan cepat akibat ekstrapolasi Hultgren (penurunan kadar karbon efektif perlit) [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Fraksi ferit proeutektoid <i>f</i><sub>&alpha;,pro</sub> = (0,76 &minus; <i>C</i><sub>0</sub>)/(0,76 &minus; 0,022); kadar karbon paduan <i>C</i><sub>0</sub> (wt%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung fraksi ferit kesetimbangan pada <i>A</i><sub>1</sub> lalu bandingkan dengan hasil metalografi aktual: jika aktual jauh lebih sedikit dari aturan lengan, berarti laju pendinginan cukup cepat sehingga perlit menyerap sebagian kelebihan besi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 1045 (<i>C</i><sub>0</sub> = 0,45 wt% C) pada pendinginan kesetimbangan menghasilkan <i>f</i><sub>&alpha;,pro</sub> = (0,76 &minus; 0,45)/(0,76 &minus; 0,022) = 0,31 / 0,738 = 42,0% ferit proeutektoid dan 58,0% perlit. Jika didinginkan cepat (normalisasi), fraksi ferit turun ke ~25–30% dan sisanya menjadi perlit halus berkadar karbon &lt;0,76%. Latihan: hitung fraksi kesetimbangan ferit proeutektoid untuk baja 1020 (0,20% C).</p>
  <h4>Batas Cakupan</h4><p>Rumus kesetimbangan berlaku pada baja karbon biner murni tanpa unsur penurun titik eutektoid (seperti Mn/Ni).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar perbandingan kuantitatif dengan reaksi perlit pada Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menganggap fraksi ferit baja 1045 hasil normalisasi udara selalu sama persis 42% seperti perhitungan diagram kesetimbangan.</p>
  </details>
  <details>
  <summary><h3>C. Pembentukan Sementit Proeutektoid pada Baja Hipereutektoid</h3></summary>
  <p><strong>Catatan:</strong> Mewaspadai terbentuknya jaringan rapuh Fe<sub>3</sub>C di batas butir pada baja perkakas karbon tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis kondisi pembentukan jaringan sementit proeutektoid (<i>grain-boundary cementite network</i>) di antara <i>A</i><sub>cm</sub> dan <i>A</i><sub>1</sub> serta strategi mencegahnya [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Kekerasan tinggi sementit (~800–1.000 HV) yang bersifat sangat getas; kerapuhan parah akibat jaringan kontinu sepanjang batas butir austenit; teknik normalisasi pendinginan cepat diikuti sferoidisasi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu <i>A</i><sub>cm</sub> (&deg;C); fraksi sementit proeutektoid kesetimbangan <i>f</i><sub>Fe3C,pro</sub> = (<i>C</i><sub>0</sub> &minus; 0,76)/(6,70 &minus; 0,76).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hindari pendinginan tungku lambat melintasi rentang <i>A</i><sub>cm</sub>–<i>A</i><sub>1</sub> pada baja &gt;0,8% C; gunakan pendinginan udara cepat agar jaringan sementit tidak sempat menyambung rapat sebelum perlit mulai tumbuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 1,2% C memiliki fraksi sementit proeutektoid kesetimbangan <i>f</i><sub>Fe3C,pro</sub> = (1,20 &minus; 0,76)/(6,70 &minus; 0,76) = 0,44 / 5,94 = 7,4%. Meskipun hanya 7,4% volume, jika terkumpul sebagai selaput tipis kontinu di sekeliling batas butir austenit, seluruh baja menjadi getas parah saat uji impak atau dibentuk. Latihan: hitung fraksi kesetimbangan sementit proeutektoid pada baja 1095 (0,95% C).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengendapan karbida paduan M<sub>7</sub>C<sub>3</sub>/M<sub>23</sub>C<sub>6</sub> pada baja perkakas kromium tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan secara langsung mengapa kurva TTT baja 1095 berawal lebih cepat di atas <i>A</i><sub>1</sub> (Bab 6.F).</p>
  <h4>Kesalahan umum</h4><p>Melakukan anil pendinginan sangat lambat pada baja 1,2% C tanpa diikuti proses sferoidisasi sehingga menciptakan jaringan karbida rapuh.</p>
  </details>
  <details>
  <summary><h3>D. Kurva C Terpisah untuk Ferit Proeutektoid di Wilayah Atas TTT</h3></summary>
  <p><strong>Catatan:</strong> Membaca batas area &gamma; + &alpha; sebelum garis awal perlit tercapai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan geometri wilayah dua fasa ferit proeutektoid di bagian atas diagram TTT baja hipoeutektoid (mis. AISI 1045 atau 4140) [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Suhu mulai ferit (<i>F</i><sub>s</sub>) di bawah <i>A</i><sub>3</sub>; pengayaan karbon di austenit sisa akibat penolakan karbon oleh ferit; bagaimana kurva perlit baru dimulai ketika austenit sisa mencapai komposisi mendekati eutektoid [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Garis mulai ferit proeutektoid; waktu tunggu pengayaan karbon austenit; rasio &gamma;/&alpha; sebelum eutektoid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pada diagram TTT baja hipoeutektoid, selalu baca dua garis mulai berurutan pada suhu 600–720 &deg;C: garis pertama melahirkan ferit (&gamma;&rarr;&alpha;+&gamma;), garis kedua melahirkan perlit (&gamma;&rarr;&alpha;+perlit).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila baja 1045 didinginkan cepat ke 650 &deg;C, ferit mulai tumbuh terlebih dahulu dalam ~1–2 detik sehingga austenit sisanya semakin kaya karbon menuju ~0,76% C. Baru setelah beberapa detik kemudian perlit mulai muncul menghabiskan austenit kaya karbon tersebut. Latihan: identifikasi bagaimana penambahan unsur Mn memisahkan area ferit dan perlit di diagram TTT.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau urutan pada suhu isotermal di atas hidung perlit.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan pertumbuhan parabolik Bab 4.B dengan awal transformasi perlit Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira begitu garis mulai pertama di TTT tersentuh, baja hipoeutektoid langsung membentuk perlit penuh.</p>
  </details>
  <details>
  <summary><h3>E. Efek Deformasi Panas (TMCP) terhadap Pemurnian Butir Ferit</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan penggulungan terkendali untuk memperbaiki kekuatan dan ketangguhan baja struktural.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan bagaimana deformasi plastis austenit di bawah suhu rekristalisasi (<i>T</i><sub>nr</sub>) mempercepat nukleasi ferit dan menghasilkan butir super halus [S2].</p>
  <h4>Poin bahasan</h4><p>Pita deformasi (<i>deformation bands</i>) dan batas butir austenit pipih (<i>pancaked austenite</i>) menambah drastis situs nukleasi heterogen; pergeseran kurva TTT ferit ke kiri; hubungan Hall-Petch terhadap kenaikan kekuatan luluh dan penurunan DBTT [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu non-rekristalisasi <i>T</i><sub>nr</sub> (&deg;C); rasio reduksi tempa/canai; ukuran butir ferit akhir <i>d</i><sub>&alpha;</sub> (&mu;m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Turunkan suhu finish rolling di bawah <i>T</i><sub>nr</sub> sebelum pendinginan dipercepat agar austenit pipih segera berubah menjadi butir ferit poligonal halus (3–8 &mu;m) dengan ketangguhan impak tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengecilan ukuran butir ferit dari 25 &mu;m menjadi 6 &mu;m pada baja struktural pipa meningkatkan faktor Hall-Petch <i>d</i><sup>&minus;1/2</sup> sebesar &radic;(25/6) = 2,04&times;, sekaligus menaikkan kekuatan luluh dan memperbaiki ketangguhan suhu rendah tanpa harus menambah karbon yang merusak mampu las. Latihan: jelaskan efek pergeseran kurva TTT ferit akibat deformasi <i>pancaking</i> austenit.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup desain kalender rol pabrik baja pelat HSLA.</p>
  <h4>Keterkaitan</h4><p>Mengaitkan nukleasi heterogen Bab 3.E dengan penerapan metalurgi termomekanis nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan diagram TTT standar austenit tak terdeformasi tetap berlaku akurat pada pelat baja yang baru saja digulung panas di bawah <i>T</i><sub>nr</sub>.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Kinetika dan Mikrostruktur Perlit (Kasar hingga Halus)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengupas transformasi eutektoid kooperatif austenit menjadi koloni lamel ferit dan sementit (perlit), mencakup jarak antar-lamel Zener–Hillert, kecepatan tumbuh, dan hubungannya terhadap kekerasan serta kekuatan luluh baja.</p>
  <details>
  <summary><h3>A. Mekanisme Pertumbuhan Kooperatif Lamel Ferit dan Sementit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ferit dan sementit tumbuh berdampingan secara teratur membentuk koloni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme pertukaran atom karbon lateral di depan antarmuka &gamma;/perlit yang memelihara laju pertumbuhan tunak [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ferit membuang karbon ke samping menuju pelat sementit tetangganya; sementit menyerap karbon tersebut sambil membuang besi ke ferit; jarak difusi menjadi konstan sepanjang pertumbuhan (laju linier <i>G</i> konstan!) [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak antar-lamel (<i>interlamellar spacing</i>) <i>S</i> (nm atau &mu;m); tebal pelat ferit <i>S</i><sub>&alpha;</sub> &approx; 0,88&middot;<i>S</i> dan sementit <i>S</i><sub>&theta;</sub> &approx; 0,12&middot;<i>S</i> (fraksi massa Fe<sub>3</sub>C &approx; 11,4%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa bahwa karena jarak difusi dibatasi oleh <i>S</i>/2 (bukan ketebalan lapisan tumbuh seperti Bab 4.B), perlit mampu tumbuh pada kecepatan tunak tetap selama suhu konstan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja eutektoid 0,76% C, fraksi massa sementit dalam perlit = (0,76 &minus; 0,022)/(6,70 &minus; 0,022) = 0,738 / 6,678 = 11,05%. Ini berarti setiap pelat sementit tipis selalu diapit oleh pelat ferit ulet yang sekitar delapan kali lebih tebal. Latihan: jelaskan perbedaan kinetika jarak difusi antara ferit proeutektoid dan lamel perlit.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau pertumbuhan lamel planar stabil; efek degenerasi perlit sferoid pada anil lama di luar cakupan bab ini.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan batas bawah suhu <i>A</i><sub>1</sub> pada Bab 7 ke mekanisme eutektoid penuh.</p>
  <h4>Kesalahan umum</h4><p>Mengira atom karbon pada perlit berdifusi menembus jauh ke belakang melewati ratusan lamel untuk mencapai inti koloni.</p>
  </details>
  <details>
  <summary><h3>B. Jarak Antar-Lamel Zener–Hillert sebagai Fungsi Undercooling</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan penurunan suhu transformasi dengan kehalusan struktur perlit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hubungan inversi jarak antar-lamel minimum terhadap derajat undercooling &Delta;<i>T</i> [S1].</p>
  <h4>Poin bahasan</h4><p>Energi bebas total perlit yang sebagian dikonsumsi oleh pembuatan antarmuka baru &alpha;/Fe<sub>3</sub>C (2&gamma;<sub>&alpha;&theta;</sub>/<i>S</i>); batas bawah jarak kritis <i>S</i><sub>min</sub> dan jarak optimum pertumbuhan tercepat <i>S</i>* = 2<i>S</i><sub>min</sub> [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Jarak antar-lamel optimum <i>S</i>* = 4&gamma;<sub>&alpha;&theta;</sub>&middot;<i>T</i><sub>E</sub> / (&Delta;<i>H</i><sub>v</sub>&middot;&Delta;<i>T</i>) (nm atau &mu;m); undercooling &Delta;<i>T</i> = <i>T</i><sub>E</sub> &minus; <i>T</i> (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio <i>S</i>* pada dua suhu berbeda: karena <i>S</i>* berbanding terbalik terhadap &Delta;<i>T</i>, menggandakan undercooling memangkas jarak antar-lamel menjadi tepat setengahnya!</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: jika perlit yang terbentuk pada 690 &deg;C (&Delta;<i>T</i> = 37 K di bawah <i>A</i><sub>1</sub> = 727 &deg;C) memiliki jarak antar-lamel <i>S</i> = 600 nm (perlit kasar), maka pada 580 &deg;C (&Delta;<i>T</i> = 147 K, hampir 4&times; lebih besar), jarak antar-lamelnya menyusut menjadi <i>S</i> &approx; 600 &times; (37/147) &approx; 151 nm (perlit halus!). Latihan: perkirakan jarak antar-lamel jika transformasi berlangsung pada 650 &deg;C (&Delta;<i>T</i> = 77 K).</p>
  <h4>Batas Cakupan</h4><p>Menggunakan nilai &Delta;<i>H</i><sub>v</sub> konstan di sepanjang rentang suhu perlit.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan parameter <i>S</i> untuk perhitungan kecepatan tumbuh (Subbab C) dan kekuatan luluh (Subbab D).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak antar-lamel perlit hanya ditentukan oleh waktu tahan isotermal, bukan oleh suhu transformasi.</p>
  </details>
  <details>
  <summary><h3>C. Kecepatan Pertumbuhan Koloni Perlit (Persamaan Zener)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan puncak kecepatan pertumbuhan perlit di sekitar hidung kurva TTT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan ketergantungan kecepatan antarmuka <i>v</i><sub>p</sub> terhadap difusivitas karbon <i>D</i><sub>C,&gamma;</sub> dan kuadrat undercooling (&Delta;<i>T</i>)<sup>2</sup> [S1].</p>
  <h4>Poin bahasan</h4><p>Kombinasi jarak difusi lebih pendek (1/<i>S</i> &prop; &Delta;<i>T</i>) dan gradien konsentrasi karbon lebih curam (&Delta;<i>C</i> &prop; &Delta;<i>T</i>) yang menghasilkan <i>v</i><sub>p</sub> &prop; <i>D</i><sub>C,&gamma;</sub>&middot;(&Delta;<i>T</i>)<sup>2</sup> [S1].</p>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan pertumbuhan <i>v</i><sub>p</sub> (&mu;m/s); koefisien difusi karbon <i>D</i><sub>C,&gamma;</sub> (m<sup>2</sup>/s); jarak antar-lamel <i>S</i>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi tren: saat suhu turun dari 727 &deg;C ke 550 &deg;C, kenaikan (&Delta;<i>T</i>)<sup>2</sup> mendominasi penurunan <i>D</i><sub>C,&gamma;</sub> sehingga <i>v</i><sub>p</sub> melonjak; di bawah 550 &deg;C, pelambatan eksponensial <i>D</i><sub>C,&gamma;</sub> menang sehingga <i>v</i><sub>p</sub> merosot.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja eutektoid karbon polos, kecepatan tumbuh perlit melonjak dari sekitar 0,05 &mu;m/s di 710 &deg;C menjadi puncak ~10–30 &mu;m/s di dekat 560 &deg;C [S1]. Perbedaan lebih dari dua orde besaran inilah yang menghasilkan hidung tajam pada kurva TTT baja karbon. Latihan: sebutkan mengapa laju pertumbuhan perlit dikendalikan difusi batas antarmuka pada suhu rendah.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan penuh difusi batas butir antar-lamel (<i>boundary diffusion</i>).</p>
  <h4>Keterkaitan</h4><p>Menyempurnakan kaitan antara jarak difusi Bab 4.A dan kurva hidung Bab 6.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perlit tumbuh melambat saat suhu turun dari 700 &deg;C ke 600 &deg;C hanya karena koefisien difusi menurun.</p>
  </details>
  <details>
  <summary><h3>D. Korelasi Jarak Antar-Lamel terhadap Kekuatan Luluh dan Kekerasan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran skala nano-mikro perlit langsung dengan sifat mekanik makroskopis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan hubungan tipe Hall-Petch untuk kekuatan luluh perlit (&sigma;<sub>y</sub> &prop; <i>S</i><sup>&minus;1/2</sup>) serta kisaran kekerasan Brinell/Rockwell dari perlit kasar hingga halus [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Hambatan pergerakan dislokasi di dalam pelat ferit tipis oleh dinding keras sementit; perbedaan besar sifat antara perlit kasar (700 &deg;C, ~180–210 HB) vs perlit halus (560 &deg;C, ~320–380 HB, kabel jembatan gantung/rel kereta) [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kekuatan luluh &sigma;<sub>y</sub> = &sigma;<sub>0</sub> + <i>k</i><sub>p</sub>&middot;<i>S</i><sup>&minus;1/2</sup> (MPa); jarak antar-lamel <i>S</i> (&mu;m); kekerasan HB atau HRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Untuk menaikkan kekuatan rel kereta api atau kawat baja tarik tinggi tanpa membuat martensit rapuh, turunkan suhu transformasi perlit mendekati hidung kurva agar <i>S</i> sekecil mungkin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila perlit kasar (<i>S</i> = 0,64 &mu;m, <i>S</i><sup>&minus;1/2</sup> = 1,25 &mu;m<sup>&minus;1/2</sup>) memiliki &sigma;<sub>y</sub> = 380 MPa dan perlit halus (<i>S</i> = 0,16 &mu;m, <i>S</i><sup>&minus;1/2</sup> = 2,50 &mu;m<sup>&minus;1/2</sup>), maka kontribusi penguatan jarak antar-lamel berlipat dua (<i>k</i><sub>p</sub>&middot;&Delta;(<i>S</i><sup>&minus;1/2</sup>)), mengangkat &sigma;<sub>y</sub> hingga ~600–650 MPa atau setara kekerasan ~34 HRC! Latihan: identifikasi alasan mengapa kawat baja piano (<i>patenting</i>) didinginkan isotermal di bak timbal cair sekitar 540 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Hanya meninjau perlit belum dideformasi; penguatan kerja dingin pada penarikan kawat tidak dihitung.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan nilai ekonomi langsung dari pengendalian lokasi titik pendinginan pada diagram TTT.</p>
  <h4>Kesalahan umum</h4><p>Menyebut seluruh baja perlitik memiliki kekuatan seragam ~400 MPa tanpa membedakan perlit kasar hasil anil dari perlit halus hasil normalisasi.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Perlit vs. Sferoidit dalam Kemampuan Mesin dan Pembentukan</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan pemilihan kondisi anil lunak (sferoidit) dibanding perlit untuk pemotongan awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membandingkan kekerasan, keuletan, dan mekanisme pembentukan perlit kasar, perlit halus, dan sferoidit pada baja karbon sedang/tinggi [S3].</p>
  <h4>Poin bahasan</h4><p>Mengapa perlit halus lebih unggul untuk ketahanan aus rel tetapi buruk untuk penarikan dingin atau pembubutan cepat; proses sferoidisasi (pemanasan lama tepat di bawah <i>A</i><sub>1</sub> ~700 &deg;C) yang meminimalkan energi permukaan antarmuka &alpha;/Fe<sub>3</sub>C [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi permukaan total per volume; keuletan (%EL dan %RA); indeks kemudahan mesin relatif.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih sferoidit sebelum operasi tempa dingin/bubut berat pada baja &gt;0,6% C; pilih perlit halus untuk komponen aus non-quench; gunakan perlit kasar untuk baja karbon sedang siap mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 1080 dalam kondisi perlit halus (~35 HRC) sangat cepat menumpulkan mata pahat bubut, sedangkan setelah sferoidisasi di ~700 &deg;C selama 15–24 jam (membentuk bola-bola Fe<sub>3</sub>C terisolasi di matriks ferit kontinu), kekerasannya anjlok ke ~170–190 HB sehingga mudah dibubut dan dibentuk sebelum pengerasan akhir [S3]. Latihan: sebutkan gaya penggerak termodinamika yang mengubah lamel perlit pipih menjadi bola sferoid.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung kinetika pengasaran Ostwald untuk bola karbida sferoid.</p>
  <h4>Keterkaitan</h4><p>Menutup bahasan transformasi difusional eutektoid sebelum memasuki rezim bainit di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memakai sferoidit untuk aplikasi akhir tahan aus tanpa proses pengerasan lanjutan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Bainit dan Strukturnya: Bainit Atas versus Bainit Bawah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah transformasi menengah di antara perlit dan martensit (rentang ~250–550 °C pada baja karbon), menyoroti perdebatan mekanisme difusional vs displesif, perbedaan lokasi presipitasi karbida bainit atas versus bainit bawah, dan nilai ketangguhan tingginya.</p>
  <details>
  <summary><h3>A. Mekanisme Pembentukan Bainit dan Posisi Suhu Transisi Bs</h3></summary>
  <p><strong>Catatan:</strong> Memahami posisi unik bainit di antara transformasi difusional murni dan tanpa difusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan fitur khas transformasi bainit (pertumbuhan bilah sub-unit ferit jenuh karbon diikuti difusi/presipitasi karbida) di bawah suhu mulai bainit <i>B</i><sub>s</sub> [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan teori difusional (tumbuh dengan tepi geser-difusi) vs teori displesif Bhadeshia (pembentukan sub-unit tanpa difusi diikuti partisi karbon); fenomena reaksi tak selesai (<i>incomplete reaction phenomenon</i>) pada baja paduan ber-Si tinggi [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Suhu mulai bainit <i>B</i><sub>s</sub> (&deg;C); rumus empiris Steven–Haynes: <i>B</i><sub>s</sub>(&deg;C) = 830 &minus; 270C &minus; 90Mn &minus; 37Ni &minus; 70Cr &minus; 83Mo (kadar dalam wt%) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung estimasi <i>B</i><sub>s</sub> dari komposisi kimia; periksa apakah suhu tahan isotermal berada di antara <i>B</i><sub>s</sub> dan <i>M</i><sub>s</sub> agar struktur bainitik murni terbentuk.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja AISI 4140 (0,40% C; 0,85% Mn; 0% Ni; 0,95% Cr; 0,20% Mo), rumus Steven–Haynes memberi <i>B</i><sub>s</sub> = 830 &minus; 270(0,40) &minus; 90(0,85) &minus; 70(0,95) &minus; 83(0,20) = 830 &minus; 108 &minus; 76,5 &minus; 66,5 &minus; 16,6 = 562,4 &deg;C. Nilai ini menjadi batas atas zona teluk bainit pada diagram TTT 4140. Latihan: hitung <i>B</i><sub>s</sub> untuk baja karbon 1080 (0,80% C; 0,75% Mn).</p>
  <h4>Batas Cakupan</h4><p>Rumus empiris Steven–Haynes hanya akurat untuk baja paduan rendah dengan rentang standar.</p>
  <h4>Keterkaitan</h4><p>Menyediakan batas atas suhu bagi perbedaan bainit atas dan bawah di Subbab B–C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap bainit sekadar 'perlit yang sangat halus'—padahal mekanisme dan distribusinya berbeda secara fundamental.</p>
  </details>
  <details>
  <summary><h3>B. Bainit Atas (Upper Bainite): Morfologi dan Kerapuhan Karbida Antar-Bilah</h3></summary>
  <p><strong>Catatan:</strong> Mengenali ciri khas bainit yang terbentuk pada rentang suhu lebih tinggi (~400–550 °C).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan urutan partisi karbon keluar dari bilah ferit bainitik ke austenit sekitarnya hingga mengendapkan film sementit tipis di antara bilah-bilah ferit [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Laju difusi karbon cukup tinggi pada 400–550 &deg;C sehingga seluruh kelebihan karbon sempat keluar ke batas antar-bilah; terbentuknya lapisan karbida rapuh kontinu antar-bilah yang menurunkan ketangguhan impak [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu pembentukan tipikal (~400–550 &deg;C untuk baja karbon polos); lebar bilah ferit (~0,2–0,5 &mu;m); kekerasan tipikal ~35–42 HRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi mikrostruktur: berkas bilah ferit sejajar (<i>sheaves</i>) dengan film karbida gelap tipis terletak <i>di antara</i> bilah ferit; waspadai penurunan energi impak Charpy dibanding bainit bawah.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja 4140 yang di-austemper pada suhu tinggi ~480 &deg;C, difusi karbon sangat cepat menolak karbon keluar ke sela-sela bilah ferit, membentuk lapisan karbida memanjang. Akibatnya meski kekuatannya tinggi, ketangguhan patahnya sering lebih rendah daripada baja yang sama jika diolah menjadi bainit bawah atau martensit temper. Latihan: sebutkan perbedaan lokasi karbida sebagai penanda pembeda utama bainit atas.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup baja bainit bebas karbida (<i>carbide-free bainite</i>) kaya silikon secara mendalam (disinggung di Subbab D).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan kontras langsung dengan bainit bawah di Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memilih suhu austemper terlalu tinggi (mendekati <i>B</i><sub>s</sub>) dengan harapan memperoleh ketangguhan maksimum.</p>
  </details>
  <details>
  <summary><h3>C. Bainit Bawah (Lower Bainite): Presipitasi Karbida Halus dan Ketangguhan Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Memahami alasan mengapa bainit bawah menjadi pilihan unggulan untuk pegas, pahat, dan roda gigi tahan impak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menjelaskan mekanisme presipitasi karbida halus di <i>dalam</i> pelat ferit dengan sudut ~55–60&deg; akibat difusi karbon yang lebih lambat (~250–400 &deg;C) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Sebagian karbon terperangkap di dalam sub-unit ferit lewat jenuh lalu mengendap halus di dalam bilah (seperti martensit temper) sebelum sempat keluar ke batas bilah; distribusi karbida halus mencegah jalur retak kontinu [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang suhu (~250–400 &deg;C untuk baja karbon polos); sudut orientasi karbida (~55–60&deg; terhadap sumbu bilah); kekerasan tipikal ~48–55 HRC.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tetapkan suhu tahan austemper sedikit di atas <i>M</i><sub>s</sub> (biasanya <i>M</i><sub>s</sub> + 30 s.d. 60 &deg;C) guna memperoleh bainit bawah halus berketangguhan tinggi tanpa risiko retak quench.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen klip rel kereta atau pegas tipis baja karbon 1075/1080 yang di-austemper di bak garam cair ~300–320 &deg;C (bainit bawah) sanggup mencapai kekerasan ~48–52 HRC dengan ketangguhan benturan dan keuletan lebih tinggi daripada martensit temper ber-kekerasan setara, sekaligus distorsi jauh lebih kecil [S2]. Latihan: jelaskan mengapa bainit bawah tidak membentuk lapisan karbida kontinu di batas antar-bilah.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan model kinetika waktu kompetisi presipitasi vs partisi Takahashi–Bhadeshia.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar proses industri austempering pada Bab 19.A.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan suhu bak garam terlalu rendah di bawah <i>M</i><sub>s</sub> sehingga sebagian besar baja berubah menjadi martensit tak tertemper alih-alih bainit bawah.</p>
  </details>
  <details>
  <summary><h3>D. Bainit Bebas Karbida dan Pengayaan Austenit Sisa (Baja TRIP/Nanobainit)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji terobosan metalurgi modern yang memanfaatkan silikon untuk mengganti karbida rapuh dengan austenit ulet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis bagaimana penambahan 1,5–2,0 wt% Si mencegah pembentukan sementit sehingga menghasilkan komposit bilah ferit bainitik nano + austenit sisa kaya karbon [S2].</p>
  <h4>Poin bahasan</h4><p>Efek inhibisi sementit oleh Si/Al; pengayaan karbon austenit sisa hingga stabil di suhu ruang (<i>M</i><sub>s</sub> turun di bawah 0 &deg;C); efek transformasi terinduksi plastisitas (TRIP) saat beban tumbukan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tebal bilah ferit nanobainit (20–40 nm pada suhu transformasi rendah ~200 &deg;C); kadar karbon austenit sisa (1,2–1,8 wt% C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tambahkan ~1,5% Si (atau Al untuk aplikasi galvanis), jaga kadar Mn/Cr agar <i>M</i><sub>s</sub> dan <i>B</i><sub>s</sub> cukup rendah, lalu tahan isotermal pada suhu tepat di atas <i>M</i><sub>s</sub> agar film austenit sisa stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja nanobainit generasi modern (mis. ~0,8% C, 1,6% Si, 2,0% Mn, 1,0% Cr) yang ditahan pada suhu ~200 &deg;C membentuk pelat ferit setebal beberapa puluh nanometer di sela film austenit sisa, sanggup mencapai kekuatan tarik &gt;2.000 MPa sekaligus keuletan dan ketangguhan jauh di atas baja martensitik biasa [S2]. Latihan: sebutkan kerugian waktu proses dari pembentukan nanobainit pada 200 &deg;C dibanding quenching biasa.</p>
  <h4>Batas Cakupan</h4><p>Hanya memaparkan konsep metalurgi dasar; formulasi komposisi paten komersial tidak dirinci.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali efek silikon pada Bab 4.E dan austenit sisa pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mencoba membuat baja bainit bebas karbida tanpa menambahkan unsur penghambat sementit seperti Si atau Al.</p>
  </details>
  <details>
  <summary><h3>E. Perbandingan Mekanik: Perlit Halus vs. Bainit vs. Martensit Temper</h3></summary>
  <p><strong>Catatan:</strong> Memetakan trade-off kekuatan, ketangguhan, distorsi, dan biaya produksi ketiga struktur mikro utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menyusun perbandingan terukur antara perlit halus, bainit atas, bainit bawah, dan martensit temper pada satu komposisi baja paduan sedang (mis. 4140/4340) [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Kelebihan kekuatan-ketangguhan bainit bawah &amp; martensit temper; keunggulan distorsi rendah austempering vs risiko retak quench-and-temper; batasan waktu proses isotermal untuk komponen tebal [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang kekerasan (HRC), ketangguhan impak relatif, tingkat distorsi termal, dan batas ukuran penampang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Pilih perlit halus bila biaya rendah dan beban moderat; pilih bainit bawah bila bentuk komponen rumit/tipis rentan melengkung atau retak saat quench; pilih martensit temper untuk penampang besar yang menuntut kekuatan maksimum terverifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada kekerasan sasaran ~48 HRC, baja 4140 hasil <i>austempering</i> (bainit bawah) menawarkan ketangguhan tinggi tanpa perlu pemanasan ulang penemperan dan dengan distorsi mendekati nol, tetapi tidak praktis bila diameter poros melampaui kemampuan pendinginan melewati hidung perlit di bak garam. Latihan: sebutkan dua komponen tipis yang lebih unggul memakai bainit bawah daripada martensit temper.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perbandingan harga per kilogram energi tungku industri tertentu.</p>
  <h4>Keterkaitan</h4><p>Menutup pembahasan bainit sebelum memasuki mekanisme martensit tanpa difusi di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menganggap martensit temper selalu mengalahkan bainit bawah di seluruh kombinasi ketangguhan dan stabilitas dimensi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Transformasi Martensitik Tanpa Difusi dan Persamaan Koistinen-Marburger</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah transformasi geser atom serentak (displesif tanpa difusi) yang menghasilkan fasa BCT martensit super-keras pada baja, termasuk morfologi martensit bilah vs pelat, perhitungan fraksi transformasi Koistinen–Marburger, dan ekspansi volume pemicu retak quench.</p>
  <details>
  <summary><h3>A. Mekanisme Geser Tanpa Difusi dan Distorsi Kisi Bain (FCC ke BCT)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa atom karbon terperangkap sehingga mengubah kubus FCC menjadi tetragonal BCT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menguraikan mekanisme deformasi geser kooperatif (<i>Bain strain</i>) dan ketergantungan rasio aksial <i>c</i>/<i>a</i> kisi BCT terhadap kadar karbon terlarut [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Kecepatan gerak antarmuka mendekati kecepatan suara dalam logam (~10<sup>3</sup> m/s); tidak ada difusi karbon jarak jauh; atom karbon terperangkap di situs oktahedral sumbu-<i>c</i> menciptakan distorsi tetragonal asimetris yang mengunci dislokasi [S2][S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Rasio aksial kisi BCT: <i>c</i>/<i>a</i> = 1,000 + 0,045 &times; (wt% C) (pendekatan empiris klasik untuk baja karbon polos) [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio <i>c</i>/<i>a</i> dari kadar karbon terlarut di austenit sebelum quenching; semakin besar <i>c</i>/<i>a</i>, semakin keras sekaligus semakin getas martensit tak tertemper tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja 0,20 wt% C, <i>c</i>/<i>a</i> = 1,000 + 0,045(0,20) = 1,009 (nyaris kubik BCC, masih cukup ulet). Untuk baja 1,00 wt% C, <i>c</i>/<i>a</i> = 1,000 + 0,045(1,00) = 1,045 (sangat terdistorsi dan amat rapuh sebelum penemperan!). Latihan: hitung rasio <i>c</i>/<i>a</i> untuk baja eutektoid 0,76 wt% C.</p>
  <h4>Batas Cakupan</h4><p>Menggunakan korelasi linier klasik baja karbon polos tanpa koreksi unsur substitusi.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan alasan fisik kekerasan ekstrem martensit pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mengira atom karbon membentuk karbida halus selama proses quenching air berlangsung (padahal karbon tetap terlarut lewat jenuh di kisi BCT).</p>
  </details>
  <details>
  <summary><h3>B. Morfologi Martensit Bilah (Lath) vs. Pelat (Plate/Lenticular)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kadar karbon dengan substruktur kristal dan kerentanan terhadap retak mikro.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Membedakan martensit bilah (<i>lath</i>, berkepadatan dislokasi tinggi, &lt;0,6% C) dari martensit pelat (<i>plate</i>, berkembar internal / <i>twinned</i>, &gt;1,0% C) [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Zona transisi campuran (0,6–1,0% C); keterkaitan suhu <i>M</i><sub>s</sub> tinggi dengan deformasi geser dislokasi (lath) vs <i>M</i><sub>s</sub> rendah dengan pengembaran kristal (plate); bahaya tabrakan pelat martensit yang memicu <i>microcracking</i> [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Substruktur internal (dislokasi vs kembar mekanik); sudut orientasi kebiasaan (<i>habit plane</i>: {111}<sub>&gamma;</sub> untuk lath vs {225}<sub>&gamma;</sub>/{259}<sub>&gamma;</sub> untuk plate).</p>
  <h4>Rumus &amp; prosedur</h4><p>Identifikasi kadar karbon untuk memprediksi risiko retak mikro: bila &gt;0,8% C, pastikan proses penemperan dilakukan segera pasca-quench agar tegangan tabrakan pelat dilepaskan sebelum retak meluas.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja struktural tahan aus 0,30% C membentuk martensit bilah (paket sejajar berkerapatan dislokasi ~10<sup>15</sup> m<sup>&minus;2</sup>) yang tangguh dan jarang mengalami retak mikro. Sebaliknya baja perkakas 1,2% C membentuk martensit pelat berorientasi menyilang; saat satu pelat menabrak pelat lain dengan kecepatan tinggi, tegangan kejut lokal dapat meretakkan pelat tersebut secara mikroskopis [S2]. Latihan: sebutkan perbedaan substruktur mikro antara martensit lath dan martensit plate.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kristalografi matematis penuh teori PTMC (Wechsler–Lieberman–Read).</p>
  <h4>Keterkaitan</h4><p>Melengkapi dasar struktur sebelum perhitungan ekspansi volume pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh struktur martensit memiliki bentuk jarum panjang berujung runcing yang identik di semua kadar karbon.</p>
  </details>
  <details>
  <summary><h3>C. Persamaan Koistinen–Marburger untuk Fraksi Volume Martensit</h3></summary>
  <p><strong>Catatan:</strong> Menghitung secara kuantitatif persentase martensit dan austenit sisa di setiap suhu di bawah Ms.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menerapkan persamaan empiris Koistinen–Marburger untuk menghitung fraksi martensit <i>f</i><sub>m</sub> sebagai fungsi undercooling (<i>M</i><sub>s</sub> &minus; <i>T</i>) [S2][S5].</p>
  <h4>Poin bahasan</h4><p>Sifat athermal reaksi; nilai konstanta klasik &alpha;<sub>KM</sub> = 0,011 K<sup>&minus;1</sup> untuk baja karbon polos; implikasi matematis mengapa <i>f</i><sub>m</sub> tidak pernah mencapai 100% eksak (selalu menyisakan sedikit austenit) [S5].</p>
  <h4>Definisi &amp; notasi</h4><p>Persamaan <i>f</i><sub>m</sub> = 1 &minus; exp[&minus;&alpha;<sub>KM</sub>(<i>M</i><sub>s</sub> &minus; <i>T</i><sub>q</sub>)] dengan <i>T</i><sub>q</sub> &le; <i>M</i><sub>s</sub>; konstanta klasik &alpha;<sub>KM</sub> = 0,011 K<sup>&minus;1</sup> [S5]; fraksi austenit sisa <i>f</i><sub>&gamma;,r</sub> = 1 &minus; <i>f</i><sub>m</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung selisih (<i>M</i><sub>s</sub> &minus; <i>T</i><sub>q</sub>) dalam Kelvin atau Celsius (sama karena selisih suhu); masukkan ke eksponensial; periksa bila suhu <i>T</i><sub>q</sub> masih tinggi sehingga austenit sisa &gt;10%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 1080 memiliki <i>M</i><sub>s</sub> = 220 &deg;C dan dicelup hingga suhu ruang <i>T</i><sub>q</sub> = 25 &deg;C (&Delta;<i>T</i> = 195 &deg;C). Dengan &alpha;<sub>KM</sub> = 0,011 K<sup>&minus;1</sup>, diperoleh <i>f</i><sub>m</sub> = 1 &minus; exp(&minus;0,011 &times; 195) = 1 &minus; exp(&minus;2,145) = 1 &minus; 0,1171 = 0,8829 (88,3% martensit dan 11,7% austenit sisa!). Untuk mencapai 95% martensit (&alpha;<sub>KM</sub>&Delta;<i>T</i> = 2,996), suhu harus diturunkan ke <i>T</i><sub>q</sub> = 220 &minus; (2,996/0,011) = &minus;52,4 &deg;C (memerlukan perlakuan sub-zero/kriogenik!). Latihan: hitung fraksi martensit baja 4140 (<i>M</i><sub>s</sub> = 340 &deg;C) saat dicelup ke 25 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Konstanta &alpha;<sub>KM</sub> = 0,011 K<sup>&minus;1</sup> bersifat klasik baja karbon polos; baja paduan tinggi dapat memiliki nilai &alpha;<sub>KM</sub> berbeda (mis. 0,015–0,026 K<sup>&minus;1</sup>).</p>
  <h4>Keterkaitan</h4><p>Menjadi alat hitung langsung garis <i>M</i><sub>50</sub>, <i>M</i><sub>90</sub> (Bab 6.D) dan analisis austenit sisa (Bab 18).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan nilai &alpha;<sub>KM</sub> = 0,011 untuk memperkirakan <i>f</i><sub>m</sub> pada suhu di atas <i>M</i><sub>s</sub> (menghasilkan nilai negatif tak bermakna).</p>
  </details>
  <details>
  <summary><h3>D. Ekspansi Volume Transformasi dan Pemicu Retak Quench</h3></summary>
  <p><strong>Catatan:</strong> Memahami sumber tegangan sisa raksasa yang sanggup membelah komponen baja saat dicelup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menganalisis dampak perbedaan densitas antara austenit (FCC padat) dan martensit (BCT terbuka) sebesar ~3–4% volume terhadap tegangan tarik permukaan [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Urutan waktu pendinginan kulit luar vs inti panas; perubahan kontraksi termal menjadi ekspansi transformasi di inti yang mendorong kulit martensit keras yang sudah membeku hingga pecah (<i>quench cracking</i>) [S8].</p>
  <h4>Definisi &amp; notasi</h4><p>Perubahan volume spesifik &Delta;<i>V</i>/<i>V</i> &approx; +3% hingga +4% (tergantung kadar C); regangan linier &Delta;<i>L</i>/<i>L</i> &approx; (1/3)&Delta;<i>V</i>/<i>V</i> (&approx; +1,0–1,3%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah pencegahan: (1) bulatkan sudut dalam tajam dan alur pasak; (2) hindari media quench terlalu keras (air es) pada baja paduan ber-<i>M</i><sub>s</sub> rendah; (3) terapkan martempering agar inti dan permukaan menyeberangi <i>M</i><sub>s</sub> secara hampir serentak.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila transformasi &gamma;&rarr;&alpha;&prime; menghasilkan ekspansi volume +3,6%, maka ekspansi linier isotropik lokal adalah +1,2% (&epsilon; = 0,012). Jika ekspansi ini terkekang elastis sempurna oleh bagian sekitar (<i>E</i> = 205 GPa), tegangan lokal teoretis mencapai 205.000 &times; 0,012 = 2.460 MPa—jauh melampaui kekuatan patah martensit tak tertemper! Latihan: jelaskan mengapa komponen baja besar sering kali baru retak beberapa menit <i>setelah</i> keluar dari tangki quench.</p>
  <h4>Batas Cakupan</h4><p>Tidak melakukan analisis tegangan sisa termo-mekanik elemen hingga 3D.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan alasan teknis bagi pemilihan media quench (Bab 15) dan proses martempering (Bab 19.B).</p>
  <h4>Kesalahan umum</h4><p>Membiarkan poros baja karbon tinggi hasil quench air tergeletak di suhu ruang tanpa langsung ditemper.</p>
  </details>
  <details>
  <summary><h3>E. Kekerasan Martensit Sebagai Fungsi Kadar Karbon Terlarut</h3></summary>
  <p><strong>Catatan:</strong> Memetakan batas atas kekerasan maksimum yang dapat dicapai oleh baja sebelum ditemper.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menilai kurva hubungan kekerasan maksimum martensit (HRC) terhadap kadar karbon terlarut (wt% C) dari 0,1% hingga 0,8% C [S2][S3].</p>
  <h4>Poin bahasan</h4><p>Kenaikan curam kekerasan hingga ~0,6% C (mencapai ~64–65 HRC); pelandaian di atas 0,6% C akibat naiknya fraksi austenit sisa lunak (karena <i>M</i><sub>f</sub> turun di bawah suhu ruang) [S3].</p>
  <h4>Definisi &amp; notasi</h4><p>Kekerasan martensit maksimum as-quenched (HRC); fakta penting bahwa unsur paduan (Cr, Mo, Ni) hampir <i>tidak</i> menaikkan kekerasan maksimum martensit, melainkan menaikkan <i>kedalaman</i> pengerasan (kemampuan keras).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan kurva kekerasan vs %C untuk menetapkan sasaran karbon minimum: untuk sasaran 55 HRC setelah temper ringan, pilih baja berkarbon minimal ~0,40–0,45% C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja 1045 (0,45% C) dan baja 4145 (0,45% C + Cr-Mo) keduanya mencapai kekerasan martensit as-quenched puncak yang hampir sama (~58–60 HRC) di permukaan tipis hasil celup air. Keunggulan Cr-Mo baru terlihat pada kedalaman poros tebal di mana baja 4145 tetap martensit sedangkan 1045 sudah berubah menjadi perlit lunak [S3]. Latihan: sebutkan penyebab mengapa kekerasan as-quenched baja 1,0% C tidak jauh lebih tinggi dari baja 0,7% C.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk kekerasan as-quenched sebelum penemperan dan dengan asumsi &ge;90–95% martensit.</p>
  <h4>Keterkaitan</h4><p>Membedakan secara tegas 'kekerasan' (dikendalikan %C) dari 'kemampuan keras' (dikendalikan paduan pada Bab 14 dan 17).</p>
  <h4>Kesalahan umum</h4><p>Menambahkan nikel atau molibdenum ke baja 0,15% C dengan harapan memperoleh kekerasan permukaan 62 HRC tanpa karburisasi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Rumus Empiris Suhu Transformasi Ms, Mf, Ae3, dan Ac3</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah rumus empiris klasik untuk memperkirakan suhu awal dan akhir transformasi austenitik maupun martensitik berdasarkan komposisi kimia baja. Pembahasan membatasi diri pada baja karbon dan baja paduan rendah sesuai rentang validitas regresi Andrews dan Kung–Rayment, tanpa menurunkan model termodinamika CALPHAD penuh.</p>
  <details>
  <summary><h3>A. Estimasi Suhu Mulai Martensit (Ms) dengan Persamaan Andrews dan Kung–Rayment</h3></summary>
  <p><strong>Catatan:</strong> Menghitung suhu awal transformasi martensitik berdasarkan komposisi unsur pemadu utama dalam persen berat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung nilai suhu mulai martensit (<i>M</i><sub>s</sub>) baja karbon dan paduan rendah menggunakan persamaan linear Andrews (1965) beserta modifikasi Kung–Rayment (1982) serta memeriksa batas validitas regresi [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Pengaruh kuat karbon terhadap penurunan <i>M</i><sub>s</sub>; kontribusi unsur substitusi Mn, Ni, Cr, Mo, Si, dan Co; perbandingan persamaan linear vs tak linear Andrews; evaluasi sensitivitas per 0,1 wt% perubahan komposisi.</p>
  <h4>Definisi &amp; notasi</h4><p><i>M</i><sub>s</sub>: suhu mulai martensit (&deg;C); C, Mn, Ni, Cr, Mo, Si, Co: fraksi massa unsur pemadu (wt%); <i>R</i><sup>2</sup>: koefisien determinasi regresi empiris; rentang kalibrasi karbon hipoeutektoid–eutektoid.</p>
  <h4>Rumus &amp; prosedur</h4><p>Persamaan Andrews (1965) linear [S4]: <i>M</i><sub>s</sub> (&deg;C) = 539 &minus; 423C &minus; 30,4Mn &minus; 17,7Ni &minus; 12,1Cr &minus; 7,5Mo; modifikasi Kung–Rayment (1982): tambahkan +10Co &minus; 7,5Si. Langkah: (1) pastikan kadar unsur berada dalam batas validitas, (2) konversi satuan bila masih dalam persen atom, (3) substitusikan nilai wt%, (4) bandingkan dengan pengukuran dilatometri bila tersedia.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja AISI 4140 (0,40 C; 0,88 Mn; 0,95 Cr; 0,20 Mo; 0,22 Si; 0 Ni) menghasilkan <i>M</i><sub>s</sub> = 539 &minus; 423(0,40) &minus; 30,4(0,88) &minus; 12,1(0,95) &minus; 7,5(0,20) &minus; 7,5(0,22) = 539 &minus; 169,2 &minus; 26,8 &minus; 11,5 &minus; 1,5 &minus; 1,7 = 328,4 &deg;C (tanpa suku Si: 330,1 &deg;C). Latihan: hitung <i>M</i><sub>s</sub> baja AISI 1040 (0,40 C; 0,75 Mn) dan jelaskan selisih ~18,6 &deg;C akibat ketiadaan Cr, Mo, dan Si.</p>
  <h4>Batas Cakupan</h4><p>Tidak berlaku untuk baja tahan karat austenitik tinggi atau baja maraging tanpa koefisien interaksi kuadratik; mengabaikan pengaruh ukuran butir austenit awal (<i>d</i><sub>&gamma;</sub>) yang secara fisik menggeser <i>M</i><sub>s</sub>.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan persamaan fraksi martensit Koistinen–Marburger pada Bab 10 dan menjadi masukan penentuan suhu <i>M</i><sub>f</sub> pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan kadar karbon dalam fraksi desimal (0,004) alih-alih persen berat (0,40) sehingga menghasilkan <i>M</i><sub>s</sub> mendekati 500 &deg;C.</p>
  </details>
  <details>
  <summary><h3>B. Suhu Selesai Martensit (Mf) dan Implikasi Quenching Kriogenik</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan batas praktis suhu selesai transformasi martensit dengan risiko austenit sisa pada baja karbon tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memperkirakan rentang suhu selesai martensit (<i>M</i><sub>f</sub>) secara praktis menggunakan persamaan Koistinen–Marburger dan mengevaluasi kebutuhan pendinginan sub-nol pada baja perkakas maupun bantalan [S2][S5].</p>
  <h4>Poin bahasan</h4><p>Definisi operasional <i>M</i><sub>f</sub> sebagai titik 99% transformasi; selisih tipikal <i>M</i><sub>s</sub> &minus; <i>M</i><sub>f</sub> &approx; 215 &deg;C–419 &deg;C menurut eksponensial KM; pergeseran <i>M</i><sub>f</sub> di bawah suhu ruang (20 &deg;C) pada baja &gt;0,6 wt% C; prinsip perlakuan kriogenik (&minus;80 &deg;C hingga &minus;196 &deg;C).</p>
  <h4>Definisi &amp; notasi</h4><p><i>M</i><sub>f</sub>: suhu selesai martensit praktis (&deg;C); <i>T</i><sub>q</sub>: suhu media quench akhir (&deg;C); <i>f</i><sub>M</sub>: fraksi volume martensit; <i>f</i><sub>&gamma;</sub>: fraksi austenit sisa (<i>f</i><sub>&gamma;</sub> = 1 &minus; <i>f</i><sub>M</sub>); &alpha;<sub>KM</sub> = 0,011 K<sup>&minus;1</sup>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Dari Koistinen–Marburger [S5]: <i>f</i><sub>M</sub> = 1 &minus; exp[&minus;0,011(<i>M</i><sub>s</sub> &minus; <i>T</i><sub>q</sub>)]. Untuk <i>f</i><sub>M</sub> = 0,99 diperlukan 0,011(<i>M</i><sub>s</sub> &minus; <i>T</i><sub>f</sub>) = &minus;ln(0,01) = 4,605 sehingga <i>M</i><sub>s</sub> &minus; <i>M</i><sub>f,99%</sub> &approx; 419 K. Untuk target praktis <i>f</i><sub>M</sub> = 0,95, diperlukan <i>M</i><sub>s</sub> &minus; <i>T</i><sub>q</sub> &approx; 272 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada AISI 4140 (<i>M</i><sub>s</sub> = 328,4 &deg;C) yang di-quench hingga <i>T</i><sub>q</sub> = 20 &deg;C, <i>f</i><sub>M</sub> = 1 &minus; exp[&minus;0,011(308,4)] = 96,6% (austenit sisa 3,4%). Bandingkan dengan baja tinggi karbon (<i>M</i><sub>s</sub> = 180 &deg;C): pada 20 &deg;C hanya <i>f</i><sub>M</sub> = 82,8% (17,2% austenit sisa) yang rentan berubah menjadi martensit getas saat servis. Latihan: tentukan suhu <i>T</i><sub>q</sub> minimum agar baja ber-<i>M</i><sub>s</sub> = 180 &deg;C mencapai <i>f</i><sub>M</sub> = 95%.</p>
  <h4>Batas Cakupan</h4><p>Nilai <i>M</i><sub>f</sub> merupakan batas kinetik asimtotik, bukan suhu penghentian mutlak; tidak membahas kinetika penempaan martensit kriogenik secara rinci.</p>
  <h4>Keterkaitan</h4><p>Menjembatani rumus <i>M</i><sub>s</sub> pada Subbab A ke pembahasan stabilisasi termal austenit sisa pada Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Menganggap <i>M</i><sub>f</sub> selalu berada di atas suhu ruang sehingga mengabaikan risiko distorsi dimensi akibat transformasi lanjutan di lapangan.</p>
  </details>
  <details>
  <summary><h3>C. Estimasi Suhu Kritis Ac1 dan Ac3 menurut Regresi Andrews</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi jendela suhu austenitisasi minimum saat pemanasan guna mencegah austenitasi tidak sempurna.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung estimasi suhu kritis pemanasan <i>A</i><sub>c1</sub> dan <i>A</i><sub>c3</sub> untuk menentukan suhu austenitisasi standar baja hipoeutektoid [S4][S8].</p>
  <h4>Poin bahasan</h4><p>Perbedaan termodinamika antara <i>A</i><sub>e1</sub>/<i>A</i><sub>e3</sub> (kesetimbangan) dan <i>A</i><sub>c1</sub>/<i>A</i><sub>c3</sub> (pemanasan nyata); pengaruh unsur penstabil ferit (Si, Cr, Mo, V, W) yang menaikkan suhu kritis; pengaruh unsur penstabil austenit (Ni, Mn) yang menurunkan suhu kritis.</p>
  <h4>Definisi &amp; notasi</h4><p><i>A</i><sub>c1</sub>: suhu awal pembentukan austenit saat pemanasan (&deg;C); <i>A</i><sub>c3</sub>: suhu selesai larutnya ferit proeutektoid saat pemanasan (&deg;C); <i>T</i><sub>&gamma;</sub>: suhu austenitisasi operasional (lazim <i>A</i><sub>c3</sub> + 30 hingga 50 &deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus Andrews (1965) [S4]: <i>A</i><sub>c1</sub> (&deg;C) = 723 &minus; 10,7Mn &minus; 16,9Ni + 29,1Si + 16,9Cr + 290As + 6,38W; <i>A</i><sub>c3</sub> (&deg;C) = 910 &minus; 203&radic;C &minus; 15,2Ni + 44,7Si + 104V + 31,5Mo + 13,1W. Langkah: hitung <i>A</i><sub>c1</sub> dan <i>A</i><sub>c3</sub>, lalu tetapkan jendela tungku <i>T</i><sub>&gamma;</sub> = <i>A</i><sub>c3</sub> + (30&ndash;50) &deg;C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk AISI 4140 (0,40 C; 0,88 Mn; 0,95 Cr; 0,20 Mo; 0,22 Si), diperoleh <i>A</i><sub>c1</sub> = 723 &minus; 9,4 + 6,4 + 16,1 = 736,0 &deg;C dan <i>A</i><sub>c3</sub> = 910 &minus; 203(0,6325) + 9,8 + 6,3 = 797,7 &deg;C. Jendela austenitisasi rekomendasi menjadi 828&ndash;848 &deg;C (selaras dengan praktik industri 845 &deg;C). Latihan: hitung <i>A</i><sub>c3</sub> jika kadar Mo dinaikkan menjadi 0,35 wt%.</p>
  <h4>Batas Cakupan</h4><p>Hanya berlaku untuk baja hipoeutektoid (&le;0,76 wt% C) dan mengasumsikan laju pemanasan standar moderat tanpa efek pemanasan induksi ultra-cepat.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar penentuan batas atas suhu austenitisasi pada pengujian dilatometri Bab 16 dan aplikasi industri Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan <i>A</i><sub>c3</sub> dari diagram Fe–Fe<sub>3</sub>C biner murni untuk baja paduan tinggi Cr–Mo sehingga austenitisasi gagal melarutkan seluruh ferit.</p>
  </details>
  <details>
  <summary><h3>D. Perbedaan Suhu Ae3, Ar3, dan Histeresis Termal Transformasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami pergeseran suhu kritis akibat laju pemanasan dan laju pendinginan non-kesetimbangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkuantifikasi histeresis termal antara kurva pemanasan (<i>A</i><sub>c3</sub>) dan pendinginan (<i>A</i><sub>r3</sub>) relatif terhadap suhu kesetimbangan (<i>A</i><sub>e3</sub>) serta dampaknya terhadap awal kurva CCT [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Urutan fisika <i>A</i><sub>r3</sub> &lt; <i>A</i><sub>e3</sub> &lt; <i>A</i><sub>c3</sub>; peran overhiting dan undercooling pada nukleasi padat-padat; ketergantungan histeresis pada laju pendinginan (d<i>T</i>/d<i>t</i>); efek pelarutan karbida paduan lambat.</p>
  <h4>Definisi &amp; notasi</h4><p><i>A</i><sub>e3</sub>: suhu kesetimbangan batas &gamma;/(&alpha;+&gamma;); <i>A</i><sub>c3</sub>: suhu saat pemanasan; <i>A</i><sub>r3</sub>: suhu saat pendinginan; &Delta;<i>T</i><sub>h</sub> = <i>A</i><sub>c3</sub> &minus; <i>A</i><sub>r3</sub> (histeresis termal, K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi: (1) tentukan <i>A</i><sub>e3</sub> dari data termodinamika kesetimbangan, (2) ukur <i>A</i><sub>c3</sub> pada pemanasan lambat (mis. 0,1 &deg;C/s), (3) ukur <i>A</i><sub>r3</sub> pada berbagai laju pendinginan (1, 10, 50 &deg;C/s), (4) plot kurva <i>A</i><sub>r3</sub> terhadap log|d<i>T</i>/d<i>t</i>|.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu baja karbon sedang memiliki <i>A</i><sub>e3</sub> = 785 &deg;C; pada laju 5 &deg;C/s terukur <i>A</i><sub>c3</sub> = 808 &deg;C dan <i>A</i><sub>r3</sub> = 742 &deg;C, sehingga histeresis total &Delta;<i>T</i><sub>h</sub> = 66 &deg;C (overheating +23 &deg;C dan undercooling &minus;43 &deg;C). Latihan: jelaskan mengapa peningkatan laju pendinginan ke 30 &deg;C/s menurunkan <i>A</i><sub>r3</sub> lebih jauh namun nyaris tidak memengaruhi <i>A</i><sub>e3</sub>.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup transformasi terbalik cepat pada pemanasan laser (<i>heating rate</i> &gt;10<sup>4</sup> &deg;C/s).</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan konseptual langsung antara suhu kritis Bab 11 dan transisi TTT ke CCT pada Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan suhu <i>A</i><sub>r3</sub> sebagai konstanta material tanpa menyebutkan laju pendinginan pengujian.</p>
  </details>
  <details>
  <summary><h3>E. Ketidakpastian Model Empiris, Segregasi Mikro, dan Efek Ukuran Butir</h3></summary>
  <p><strong>Catatan:</strong> Menilai sumber galat saat menerapkan rumus regresi komposisi pada ingot atau baja tempa skala industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi dan mengestimasi rentang ketidakpastian prediksi <i>M</i><sub>s</sub> dan <i>A</i><sub>c3</sub> akibat segregasi kimia lokal dan variasi ukuran butir austenit ASTM [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Galat statistik standar regresi empiris (&plusmn;10&ndash;20 &deg;C untuk <i>M</i><sub>s</sub>); segregasi dendritik Mn dan Cr (pita komposisi/<i>banding</i>); pengaruh nomor ukuran butir ASTM <i>G</i> terhadap stabilisasi mekanik austenit; kapan wajib beralih ke kalibrasi eksperimental.</p>
  <h4>Definisi &amp; notasi</h4><p><i>&sigma;</i><sub>est</sub>: simpangan baku galat prediksi (&deg;C); <i>k</i><sub>seg</sub> = <i>C</i><sub>max</sub>/<i>C</i><sub>min</sub> (rasio segregasi mikro); <i>G</i>: nomor ukuran butir ASTM (ASTM E112).</p>
  <h4>Rumus &amp; prosedur</h4><p>Analisis rentang batas bawah&ndash;atas: hitung <i>M</i><sub>s,min</sub> menggunakan komposisi daerah kaya pemadu (<i>pita segregasi</i>) dan <i>M</i><sub>s,max</sub> menggunakan daerah miskin pemadu. Selisih &Delta;<i>M</i><sub>s</sub> = <i>M</i><sub>s,max</sub> &minus; <i>M</i><sub>s,min</sub> menunjukkan potensi perbedaan awal transformasi antar-lapisan.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja 4140 dengan segregasi Mn lokal antara 0,78 wt% dan 1,15 wt% (selisih 0,37 wt%) serta C antara 0,38 wt% dan 0,43 wt%, perubahan lokal <i>M</i><sub>s</sub> mencapai &Delta;<i>M</i><sub>s</sub> = 423(0,05) + 30,4(0,37) = 21,2 + 11,2 = 32,4 &deg;C antar-pita segregasi. Latihan: evaluasi risiko retak quench jika satu pita masih austenitik saat pita tetangganya telah mulai membentuk martensit.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan difusi homogenisasi jangka panjang pada proses <i>soaking</i> ingot.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan verifikasi toleransi pembacaan diagram CCT industri pada Bab 13 dan validasi dilatometri Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan angka <i>M</i><sub>s</sub> hasil rumus empiris hingga dua desimal seolah memiliki presisi eksperimental &plusmn;0,01 &deg;C.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Transisi dari Kurva TTT Isotermal ke Pendinginan Kontinu (CCT)</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mengapa kurva TTT isotermal tidak dapat dipakai langsung untuk memprediksi struktur pendinginan kontinu, serta membahas metode matematis dan grafis untuk mentransformasi data isotermal ke diagram CCT.</p>
  <details>
  <summary><h3>A. Keterbatasan Fisik Kurva TTT pada Pendinginan Industri Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan ketidaksesuaian asumsi suhu konstan pada diagram TTT terhadap profil suhu komponen sesungguhnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan perbedaan mendasar antara lintas pendinginan isotermal (bertangga) dan kontinu (miring) serta arah pergeseran kurva CCT terhadap TTT [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Profil termal quench nyata (<i>T</i> = <i>T</i>(<i>t</i>)); pergeseran kurva mulai transformasi CCT ke arah kanan-bawah (waktu lebih lama dan suhu lebih rendah); fenomena hilangnya atau tertekannya jendela bainit pada baja karbon polos.</p>
  <h4>Definisi &amp; notasi</h4><p><i>T</i>(<i>t</i>): lintasan pendinginan kontinu; <i>t</i><sub>s,TTT</sub> vs <i>t</i><sub>s,CCT</sub>: waktu inkubasi mulai transformasi; &Delta;<i>t</i><sub>shift</sub>: pergeseran waktu efektif akibat riwayat termal pada suhu lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji banding grafis: (1) plot kurva TTT pada sumbu <i>T</i>&ndash;log <i>t</i>, (2) gambar kurva pendinginan eksponensial atau linear dari <i>T</i><sub>&gamma;</sub>, (3) bandingkan titik potong dengan batas mulai TTT vs CCT, (4) hitung rasio perlambatan <i>t</i><sub>s,CCT</sub>/<i>t</i><sub>s,TTT</sub> (lazim 1,5&ndash;3,0 untuk baja karbon).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja eutektoid 1080, hidung kurva TTT terjadi sekitar 550 &deg;C dan <i>t</i><sub>s</sub> &approx; 0,8 s; pada diagram CCT yang ekivalen, hidung transformasi perlit bergeser ke sekitar 500 &deg;C dan <i>t</i><sub>s</sub> &approx; 1,8 s karena austenit telah menghabiskan sebagian waktu di daerah suhu tinggi di mana laju nukleasi rendah. Latihan: sketsakan lintasan yang memotong perlit TTT namun lolos menghindari perlit CCT.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konstruksi diagram CCT untuk paduan titanium atau superpaduan nikel.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan konseptual langsung bagi aturan aditivitas Scheil pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menumpuk kurva pendinginan kontinu langsung di atas diagram TTT untuk memprediksi fraksi fasa tanpa koreksi pergeseran CCT.</p>
  </details>
  <details>
  <summary><h3>B. Aturan Aditivitas Scheil untuk Prediksi Waktu Inkubasi Kontinu</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan integrasi diskret fraksi waktu inkubasi untuk mengonversi data TTT ke batas mulai CCT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung titik mulai transformasi pada lintasan pendinginan kontinu menggunakan aturan aditivitas Scheil dan mengevaluasi syarat transformasi isokinetik [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Konsep fraksi waktu inkubasi (&Delta;<i>t</i><sub><i>i</i></sub>/&tau;(<i>T</i><sub><i>i</i></sub>)); syarat transformasi mulai saat jumlah kumulatif mencapai 1; hipotesis reaksi isokinetik Cahn; interpretasi fisis langkah diskretisasi suhu.</p>
  <h4>Definisi &amp; notasi</h4><p>&tau;(<i>T</i><sub><i>i</i></sub>): waktu inkubasi isotermal pada suhu <i>T</i><sub><i>i</i></sub> dari kurva TTT (s); &Delta;<i>t</i><sub><i>i</i></sub>: lama waktu tinggal pada interval suhu &Delta;<i>T</i><sub><i>i</i></sub> (s); <i>S</i>: indeks kumulatif Scheil (tanpa satuan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bentuk integral dan diskret Scheil [S1]: &Sigma;[&Delta;<i>t</i><sub><i>i</i></sub> / &tau;(<i>T</i><sub><i>i</i></sub>)] = 1 (atau &int; d<i>t</i>/&tau;(<i>T</i>(<i>t</i>)) = 1). Langkah: (1) bagi kurva <i>T</i>(<i>t</i>) di bawah <i>A</i><sub>e3</sub> menjadi langkah suhu &Delta;<i>T</i> = 10&ndash;25 &deg;C, (2) baca &tau;(<i>T</i><sub><i>i</i></sub>) dari TTT, (3) hitung &Delta;<i>t</i><sub><i>i</i></sub>/&tau;(<i>T</i><sub><i>i</i></sub>), (4) jumlahkan hingga mencapai 1,00 untuk menentukan waktu dan suhu mulai transformasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pendinginan linear melewati 3 zona dari 700 &deg;C menuju 550 &deg;C masing-masing berdurasi &Delta;<i>t</i> = 1,0 s. Jika &tau;(675 &deg;C) = 8,0 s, &tau;(625 &deg;C) = 3,0 s, dan &tau;(575 &deg;C) = 1,6 s, maka kontribusi Scheil: 1/8 + 1/3 + 1/1,6 = 0,125 + 0,333 + 0,625 = 1,083 (&ge;1,0). Transformasi dimulai di zona ketiga sebelum keluar dari 575 &deg;C (sekitar 0,87 s masuk zona ketiga). Latihan: hitung ulang jika laju pendinginan dipercepat dua kali (&Delta;<i>t</i> = 0,5 s per zona).</p>
  <h4>Batas Cakupan</h4><p>Hanya valid bila mekanisme transformasi bersifat isokinetik (tidak terjadi perubahan tajam dari nukleasi batas butir perlit ke bainit geser).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data JMAK isotermal Bab 5 dengan estimasi laju pendinginan kritis pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mengintegrasikan aturan Scheil melintasi suhu di atas <i>A</i><sub>e1</sub> di mana &tau;(<i>T</i>) bernilai tak hingga.</p>
  </details>
  <details>
  <summary><h3>C. Laju Pendinginan Kritis (CCR) untuk Pembentukan Martensit Penuh</h3></summary>
  <p><strong>Catatan:</strong> Menentukan laju pendinginan minimum agar baja lolos dari hidung kurva transformasi difusi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung dan menginterpretasikan Laju Pendinginan Kritis (<i>CCR</i>) pada diagram CCT untuk target struktur 100% (atau &ge;99%) martensit tanpa ferit/perlit/bainit [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Definisi <i>CCR</i> sebagai kurva pendinginan tercepat yang tepat menyinggung hidung kiri CCT; perbandingan <i>CCR</i> baja karbon polos (100&ndash;150 &deg;C/s) vs baja paduan rendah (&lt;5&ndash;20 &deg;C/s); implikasi ukuran penampang komponen dan pemilihan media quench.</p>
  <h4>Definisi &amp; notasi</h4><p><i>CCR</i>: laju pendinginan kritis (&deg;C/s atau K/s); <i>T</i><sub>&gamma;</sub>: suhu austenitisasi (&deg;C); <i>T</i><sub>nose</sub>: suhu hidung kurva CCT (&deg;C); <i>t</i><sub>nose</sub>: waktu mulai pada hidung kurva CCT (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi linear pertama: <i>CCR</i> &approx; (<i>T</i><sub>&gamma;</sub> &minus; <i>T</i><sub>nose</sub>) / <i>t</i><sub>nose</sub> (atau untuk pendinginan eksponensial/logaritmik, gunakan tangen aktual pada skala <i>T</i>&ndash;log <i>t</i> di titik hidung). Langkah: identifikasi fasa paling kiri pada CCT, tarik lintasan mulai <i>T</i><sub>&gamma;</sub> menyinggung hidung, lalu evaluasi d<i>T</i>/d<i>t</i> di rentang kritis 700&ndash;500 &deg;C.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu baja karbon sedang memiliki <i>T</i><sub>&gamma;</sub> = 850 &deg;C dan hidung perlit CCT di <i>T</i><sub>nose</sub> = 520 &deg;C pada <i>t</i><sub>nose</sub> = 2,5 s. Estimasi linear <i>CCR</i> = (850 &minus; 520) / 2,5 = 132 &deg;C/s. Bandingkan dengan baja 4140 (<i>t</i><sub>nose</sub> &approx; 15 s pada 500 &deg;C, <i>T</i><sub>&gamma;</sub> = 845 &deg;C) yang hanya memerlukan <i>CCR</i> &approx; (845 &minus; 500)/15 = 23 &deg;C/s. Latihan: hitung pengurangan risiko retak quench jika <i>CCR</i> turun dari 132 ke 23 &deg;C/s sehingga memungkinkan oli menggantikan air.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linear hanya aproksimasi kasar karena laju pendinginan riil menurun tajam saat suhu mendekati suhu media quench.</p>
  <h4>Keterkaitan</h4><p>Menjadi input utama pemilihan media quench Grossmann pada Bab 15 dan evaluasi Jominy Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengambil <i>t</i><sub>nose</sub> dari diagram TTT alih-alih CCT sehingga menghasilkan estimasi <i>CCR</i> terlalu tinggi dan tidak ekonomis.</p>
  </details>
  <details>
  <summary><h3>D. Pembacaan Fraksi Fasa Kumulatif dan Kekerasan Akhir pada Diagram CCT</h3></summary>
  <p><strong>Catatan:</strong> Mengekstrak komposisi mikrostruktur akhir (F, P, B, M) serta kekerasan Vickers/Rockwell dari garis pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca proporsi persentase fasa transformasi sepanjang suatu kurva pendinginan CCT dan mengestimasi kekerasan akhir melalui aturan campuran [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Format anotasi diagram CCT modern (angka persentase di sepanjang kurva pendinginan, nilai HV/HRC di ujung bawah); transformasi parsial berurutan (mis. ferit 25% &rarr; perlit 40% &rarr; bainit 15% &rarr; martensit 20%); verifikasi kesetimbangan jumlah fraksi 100%.</p>
  <h4>Definisi &amp; notasi</h4><p><i>f</i><sub>F</sub>, <i>f</i><sub>P</sub>, <i>f</i><sub>B</sub>, <i>f</i><sub>M</sub>: fraksi volume masing-masing fasa (&Sigma;<i>f</i><sub><i>j</i></sub> = 1); HV: kekerasan Vickers (kgf/mm<sup>2</sup>); HRC: kekerasan Rockwell C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan campuran kekerasan perkiraan: HV<sub>total</sub> &approx; <i>f</i><sub>F</sub>&middot;HV<sub>F</sub> + <i>f</i><sub>P</sub>&middot;HV<sub>P</sub> + <i>f</i><sub>B</sub>&middot;HV<sub>B</sub> + <i>f</i><sub>M</sub>&middot;HV<sub>M</sub>. Prosedur: (1) telusuri garis pendinginan dari atas ke bawah, (2) catat selisih fraksi saat masuk dan keluar tiap daerah fasa, (3) pastikan sisa austenit masuk ke <i>M</i><sub>s</sub>, (4) hitung HV prediksi dan bandingkan dengan nilai ujung kurva CCT.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu baja 0,40% C yang didinginkan di oli menghasilkan 15% ferit (HV 160), 25% perlit (HV 280), 20% bainit (HV 390), dan 40% martensit (HV 640). Estimasi HV<sub>total</sub> = 0,15(160) + 0,25(280) + 0,20(390) + 0,40(640) = 24 + 70 + 78 + 256 = 428 HV (&approx;43 HRC). Latihan: evaluasi kesalahan jika kurva dipotong pada suhu ruang tanpa memperhitungkan 3% austenit sisa.</p>
  <h4>Batas Cakupan</h4><p>Aturan campuran bersifat linear dan mengabaikan efek interaksi tegangan dalam serta ukuran koloni halus antar-fasa.</p>
  <h4>Keterkaitan</h4><p>Digunakan langsung untuk menafsirkan diagram CCT baja karbon vs paduan rendah pada Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan angka kumulatif tanpa mengurangi fraksi fasa sebelumnya sehingga total struktur melebihi 100%.</p>
  </details>
  <details>
  <summary><h3>E. Keterbatasan Aditivitas Scheil dan Metode Transisi Numerik Modern</h3></summary>
  <p><strong>Catatan:</strong> Mengenali situasi fisik saat aturan Scheil gagal serta peran simulasi JMAK&ndash;FEM termal modern.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan kondisi kegagalan aturan aditivitas Scheil (non-isokinetik, perubahan suhu austenitisasi, transformasi bainit tertunda) dan pendekatan koreksi numerik [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ketidaksesuaian saat baja mengandung dua mekanisme nukleasi bersaing (perlit vs bainit); fenomena <i>stasis</i> transformasi bainit tak lengkap; integrasi persamaan laju diferensial d<i>f</i>/d<i>t</i> = <i>g</i>(<i>f</i>, <i>T</i>) dalam perangkat lunak modern.</p>
  <h4>Definisi &amp; notasi</h4><p>d<i>f</i>/d<i>t</i>: laju perubahan fraksi fasa seketika (s<sup>&minus;1</sup>); <i>Q</i><sub>eff</sub>: energi aktivasi efektif transformasi (J/mol); &Delta;<i>t</i><sub>step</sub>: langkah waktu simulasi numerik.</p>
  <h4>Rumus &amp; prosedur</h4><p>Skema koreksi langkah waktu diferensial: (1) hitung fraksi tercapai <i>f</i><sub><i>i</i></sub> pada suhu <i>T</i><sub><i>i</i></sub>, (2) cari waktu ekuivalen <i>t</i><sub>eq</sub> pada suhu baru <i>T</i><sub><i>i</i>+1</sub> sehingga <i>f</i>(<i>t</i><sub>eq</sub>, <i>T</i><sub><i>i</i>+1</sub>) = <i>f</i><sub><i>i</i></sub>, (3) majukan waktu ke <i>t</i><sub>eq</sub> + &Delta;<i>t</i> untuk menghitung <i>f</i><sub><i>i</i>+1</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pada 600 &deg;C telah terbentuk <i>f</i> = 0,20 dalam 2,0 s dan kurva isotermal di 550 &deg;C membutuhkan hanya 0,9 s untuk mencapai <i>f</i> = 0,20, maka waktu ekuivalen di 550 &deg;C adalah <i>t</i><sub>eq</sub> = 0,9 s; langkah berikutnya &Delta;<i>t</i> = 0,5 s dievaluasi pada <i>t</i> = 1,4 s di kurva 550 &deg;C. Latihan: jelaskan mengapa mengabaikan <i>t</i><sub>eq</sub> dan langsung memakai <i>t</i> = 2,5 s menghasilkan prediksi laju yang keliru.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengodean solver elemen hingga (FEM) kopel termal&ndash;metalurgi&ndash;mekanik secara terperinci.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman metodologis sebelum mengkaji pengukuran dilatometri nyata pada Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh konversi TTT&ndash;CCT dari perangkat lunak komersial selalu akurat tanpa verifikasi dilatometri.</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Diagram CCT Baja Karbon versus Baja Paduan Rendah</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara langsung morfologi kurva CCT pada baja karbon polos (seperti AISI 1018, 1045, 1080) terhadap baja paduan rendah (seperti AISI 4140 dan 4340), menyoroti pemisahan hidung perlit dan bainit.</p>
  <details>
  <summary><h3>A. Karakteristik Diagram CCT Baja Karbon Rendah (AISI 1018 / S20C)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis dominasi transformasi ferit proeutektoid pada baja rendah karbon dengan kemampuan keras terbatas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan diagram CCT baja karbon rendah (&lt;0,25 wt% C) dan menjelaskan alasan ketidakmampuannya dikeraskan penuh melalui quench oli atau udara [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Kurva ferit proeutektoid berada sangat dekat ke sumbu waktu (&lt;0,5 s); dominasi struktur ferit&ndash;perlit pada hampir seluruh pendinginan industri; suhu <i>M</i><sub>s</sub> tinggi (&gt;420 &deg;C) dan kekerasan martensit maksimum rendah (~45 HRC).</p>
  <h4>Definisi &amp; notasi</h4><p>AISI 1018: baja karbon rendah (~0,18% C; 0,75% Mn); <i>F</i><sub>p</sub>: ferit proeutektoid; <i>H</i><sub>max</sub>: kekerasan maksimum martensit karbon murni.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi komposisi tipikal menggunakan persamaan Andrews [S4]: hitung estimasi <i>M</i><sub>s</sub> untuk 0,18 C dan 0,75 Mn: <i>M</i><sub>s</sub> = 539 &minus; 423(0,18) &minus; 30,4(0,75) = 539 &minus; 76,1 &minus; 22,8 = 440,1 &deg;C. Bandingkan waktu mulai ferit (&lt;0,3 s) dengan laju pendinginan pusat poros &Oslash;25 mm di air (~40 &deg;C/s).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros baja 1018 berdiameter 25 mm yang di-quench air tidak sempat mencapai <i>CCR</i> (&gt;500 &deg;C/s) sehingga inti tetap ferit&ndash;perlit lunak (~140&ndash;160 HB). Latihan: jelaskan mengapa peningkatan kekerasan permukaan baja 1018 menuntut karburisasi (<i>case hardening</i>), bukan sekadar quench lebih agresif.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram CCT khusus baja karburisasi permukaan pada lapisan tinggi karbon (0,8&ndash;1,0% C).</p>
  <h4>Keterkaitan</h4><p>Menjadi pembanding dasar bagi baja karbon sedang pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kekerasan &gt;50 HRC pada poros baja 1018 utuh melalui pendinginan air dingin.</p>
  </details>
  <details>
  <summary><h3>B. Diagram CCT Baja Karbon Sedang (AISI 1045 / S45C) dan Sensitivitas Ukuran</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan posisi hidung kurva baja karbon sedang dengan pembentukan gradien kekerasan permukaan ke inti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis efek massa penampang pada baja AISI 1045 menggunakan diagram CCT serta membedakan struktur permukaan vs inti hasil quench air dan oli [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Posisi hidung perlit ~0,8&ndash;1,5 s; <i>CCR</i> tinggi (&gt;100 &deg;C/s); gradien ferit&ndash;perlit&ndash;martensit pada poros tebal; ketangguhan inti vs kekerasan permukaan pada poros penggerak otomotif.</p>
  <h4>Definisi &amp; notasi</h4><p>AISI 1045: baja karbon sedang (~0,45% C; 0,75% Mn); <i>t</i><sub>8/5</sub>: waktu pendinginan dari 800 &deg;C ke 500 &deg;C (s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur baca berbasis parameter <i>t</i><sub>8/5</sub>: (1) tentukan <i>t</i><sub>8/5</sub> permukaan dan inti dari kurva pendinginan penampang, (2) letakkan nilai tersebut pada diagram CCT AISI 1045, (3) identifikasi persentase F+P vs M di setiap kedalaman.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: dengan <i>t</i><sub>8/5</sub> permukaan = 1,5 s (quench air) terbentuk martensit dominan (~55&ndash;58 HRC), sedangkan di inti poros &Oslash;50 mm dengan <i>t</i><sub>8/5</sub> = 12 s terbentuk ferit&ndash;perlit (~210 HV). Nilai <i>M</i><sub>s</sub> (0,45 C; 0,75 Mn) = 539 &minus; 190,4 &minus; 22,8 = 325,8 &deg;C. Latihan: prediksi struktur pada quench oli moderat (<i>t</i><sub>8/5</sub> permukaan = 6 s).</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci proses pengerasan induksi lokal (<i>induction hardening</i>) yang memiliki gradien pemanasan cepat.</p>
  <h4>Keterkaitan</h4><p>Menjembatani perbandingan ke baja eutektoid Subbab C dan evaluasi kemampuan keras Jominy Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan seluruh penampang poros &Oslash;50 mm baja 1045 memiliki struktur martensit seragam pasca-quench air.</p>
  </details>
  <details>
  <summary><h3>C. Diagram CCT Baja Eutektoid (AISI 1080) dan Absennya Ferit Proeutektoid</h3></summary>
  <p><strong>Catatan:</strong> Mengamati penyederhanaan topologi CCT tepat pada komposisi eutektoid dengan dominasi perlit halus hingga martensit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca diagram CCT baja eutektoid (0,76&ndash;0,80 wt% C), menilai risiko austenit sisa, dan mengidentifikasi rentang pembentukan perlit sangat halus (<i>troostit</i> klasik) [S1][S3].</p>
  <h4>Poin bahasan</h4><p>Hilangnya daerah ferit proeutektoid; kurva mulai perlit bergeser ke kanan relatif terhadap baja 1045 karena tidak ada nukleasi ferit awal; penurunan <i>M</i><sub>s</sub> (~200 &deg;C) dan meningkatnya risiko retak quench.</p>
  <h4>Definisi &amp; notasi</h4><p>AISI 1080: baja karbon eutektoid (~0,80% C; 0,75% Mn); <i>S</i><sub>0</sub>: jarak antar-lamela perlit (nm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung estimasi <i>M</i><sub>s</sub> AISI 1080 (0,80 C; 0,75 Mn) dengan Andrews: <i>M</i><sub>s</sub> = 539 &minus; 338,4 &minus; 22,8 = 177,8 &deg;C. Terapkan Koistinen–Marburger pada <i>T</i><sub>q</sub> = 20 &deg;C: <i>f</i><sub>M</sub> = 1 &minus; exp[&minus;0,011(157,8)] = 82,4%, sehingga austenit sisa mencapai 17,6%.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat pegas atau rel kereta eutektoid yang didinginkan terkendali menghasilkan perlit sangat halus (&sim;40 HRC) tanpa harus membentuk martensit getas. Latihan: bandingkan jumlah austenit sisa AISI 1080 vs AISI 1045 pada quench air 20 &deg;C.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas fenomena karbida sferoidit akibat anil subkritis jangka panjang.</p>
  <h4>Keterkaitan</h4><p>Menguatkan perbandingan transisi karbon dari Subbab A&ndash;B sebelum beralih ke baja paduan pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan garis batas ferit proeutektoid saat menggambar sketsa diagram CCT baja 0,80% C.</p>
  </details>
  <details>
  <summary><h3>D. Diagram CCT Baja Paduan Cr–Mo (AISI 4140) dan Pemisahan Hidung Kurva</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji pergeseran drastis kurva CCT ke kanan serta munculnya teluk bainit akibat sinergi Cr dan Mo.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan diagram CCT baja AISI 4140, membedakan jendela perlit dan bainit, serta menjelaskan kemampuan pengerasan dalam media oli [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Sinergi Cr (0,8&ndash;1,1%) dan Mo (0,15&ndash;0,25%) yang menghambat transformasi difusi perlit jauh lebih kuat daripada bainit; terbentuknya dua hidung terpisah (<i>double-nose</i>); turunnya <i>CCR</i> secara tajam menjadi &sim;15&ndash;25 &deg;C/s.</p>
  <h4>Definisi &amp; notasi</h4><p>AISI 4140: baja paduan Cr&ndash;Mo (0,40 C; 0,88 Mn; 0,95 Cr; 0,20 Mo); <i>t</i><sub>8/5</sub> kritis martensit (&sim;10&ndash;15 s).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kurva CCT 4140 terhadap 1045 pada <i>t</i><sub>8/5</sub> = 10 s: pada 1045 terbentuk mayoritas ferit&ndash;perlit (~230 HV), sedangkan pada 4140 masih berada di kiri daerah perlit dan menghasilkan dominasi martensit&ndash;bainit (~500&ndash;560 HV).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros transmisi AISI 4140 &Oslash;50 mm yang di-quench oli (<i>t</i><sub>8/5</sub> inti &approx; 15&ndash;20 s) tetap mencapai kekerasan inti tinggi dibandingkan baja 1045 yang lunak. Latihan: identifikasi suhu daerah bainit 4140 (~350&ndash;520 &deg;C) dan tentukan jendela waktu austempering.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kinetika pengendapan karbida molibdenum sekunder pada tempering 500&ndash;550 &deg;C.</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan langsung bagi perancangan perlakuan panas poros industri pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh unsur pemadu hanya menggeser hidung perlit dan bainit secara seragam tanpa memisahkan keduanya.</p>
  </details>
  <details>
  <summary><h3>E. Diagram CCT Baja Paduan Ni–Cr–Mo (AISI 4340) untuk Kemampuan Keras Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menelaah kemampuan pengerasan udara/oli pada komponen berpenampang besar seperti roda pendaratan dan poros turbin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis diagram CCT baja AISI 4340 dengan waktu inkubasi ratusan hingga ribuan detik serta mengevaluasi kestabilan transformasi bainitnya [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Peran gabungan Ni (1,8%), Cr (0,8%), dan Mo (0,25%) menggeser hidung perlit ke orde 10<sup>3</sup>&ndash;10<sup>4</sup> s; penurunan <i>M</i><sub>s</sub> ke kisaran 285&ndash;300 &deg;C; kemampuan pengerasan merata pada batang &Oslash;100 mm di oli maupun udara diam untuk penampang tipis.</p>
  <h4>Definisi &amp; notasi</h4><p>AISI 4340: baja paduan Ni&ndash;Cr&ndash;Mo (0,40 C; 0,70 Mn; 1,80 Ni; 0,80 Cr; 0,25 Mo); <i>D</i><sub>crit</sub>: diameter kritis ideal (mm).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi <i>M</i><sub>s</sub> AISI 4340 (0,40 C; 0,70 Mn; 1,80 Ni; 0,80 Cr; 0,25 Mo; 0,25 Si) dengan Kung–Rayment [S4]: <i>M</i><sub>s</sub> = 539 &minus; 169,2 &minus; 21,3 &minus; 31,9 &minus; 9,7 &minus; 1,9 &minus; 1,9 = 303,2 &deg;C. Bandingkan selisih <i>M</i><sub>s</sub> terhadap 4140 (~25 &deg;C lebih rendah).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen dirgantara AISI 4340 yang didinginkan lambat di udara (<i>t</i><sub>8/5</sub> = 120 s) tetap menghindari transformasi perlit sepenuhnya dan membentuk campuran bainit&ndash;martensit berketangguhan tinggi. Latihan: hitung fraksi austenit sisa AISI 4340 pada <i>T</i><sub>q</sub> = 20 &deg;C dengan KM.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup baja tahan karat martensitik atau baja <i>maraging</i> berbasis nikel tinggi (&gt;18% Ni).</p>
  <h4>Keterkaitan</h4><p>Menjadi perbandingan puncak sebelum analisis kuantitatif efek tiap unsur pemadu pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Melakukan pendinginan air agresif pada baja 4340 sehingga memicu retak quench akibat <i>M</i><sub>s</sub> rendah dan gradien termal tajam.</p>
  </details>
  <details>
  <summary><h3>F. Pembandingan Terpadu CCT: Matriks Pemilihan Baja Berbasis Penampang</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis kriteria teknis pemilihan kelas baja dari diagram CCT berdasarkan diameter komponen dan target fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih kandidat baja karbon atau paduan rendah secara rasional dengan mencocokkan profil <i>t</i><sub>8/5</sub> komponen ke diagram CCT yang relevan [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Matriks keputusan <i>t</i><sub>8/5</sub> vs grade baja (1018, 1045, 1080, 4140, 4340); keseimbangan biaya paduan vs risiko distorsi quench; prinsip <i>fit-for-purpose hardenability</i> (mencegah over-alloying).</p>
  <h4>Definisi &amp; notasi</h4><p><i>t</i><sub>8/5,part</sub>: waktu pendinginan komponen aktual (s); <i>t</i><sub>8/5,crit</sub>: waktu pendinginan kritis baja (s); margin kemampuan keras = <i>t</i><sub>8/5,crit</sub> / <i>t</i><sub>8/5,part</sub>.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah seleksi: (1) tentukan ukuran penampang kritis komponen, (2) hitung/estimasi <i>t</i><sub>8/5,part</sub> untuk media quench aman yang dipilih, (3) pilih baja termurah dengan <i>t</i><sub>8/5,crit</sub> &ge; <i>t</i><sub>8/5,part</sub>, (4) cek kebutuhan austenit sisa dari <i>M</i><sub>s</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk poros &Oslash;40 mm yang akan di-quench oli (<i>t</i><sub>8/5,inti</sub> &approx; 10 s), baja 1045 gagal (margin &lt;0,2), baja 4140 memenuhi (margin &sim;1,2&ndash;1,5), sedangkan baja 4340 bersifat boros secara biaya. Latihan: susun tabel keputusan serupa untuk pelat tebal 15 mm yang di-quench udara.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan analisis ekonomi harga pasar bijih paduan ataupun sertifikasi kedirgantaraan AMS spesifik.</p>
  <h4>Keterkaitan</h4><p>Menutup sintesis komparatif Bab 13 dan membuka pembahasan mekanisme unsur pemadu pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Memilih baja 4340 untuk baut berdiameter 8 mm yang sebenarnya dapat dikeraskan penuh menggunakan baja karbon sedang atau 4140.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Pengaruh Unsur Pemadu terhadap Pergeseran Hidung Kurva dan Kemampuan Keras</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan mekanisme atomik unsur pemadu (C, Mn, Cr, Mo, Ni, Si, B, V) dalam menghambat transformasi difusi, menggeser hidung TTT/CCT, serta meningkatkan faktor pengali kemampuan keras.</p>
  <details>
  <summary><h3>A. Mekanisme Seret Zat Terlarut (Solute Drag) dan Partisi Unsur Pemadu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisik bagaimana atom substitusi memperlambat gerak antarmuka austenit&ndash;ferit dan perlit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membedakan mekanisme partisi termodinamika (redistribusi antar-fasa) dari efek seret zat terlarut (<i>solute drag</i>) pada batas fasa bergerak [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Atom penstabil austenit (&gamma;-stabilizer: Mn, Ni, C, N) vs penstabil ferit (&alpha;-stabilizer: Cr, Mo, Si, W, V); perbedaan kecepatan difusi karbon (interstisi) vs logam substitusi (10<sup>4</sup>&ndash;10<sup>6</sup> kali lebih lambat); perlambatan antarmuka pada kondisi <i>paraequilibrium</i>.</p>
  <h4>Definisi &amp; notasi</h4><p><i>D</i><sub>C</sub> vs <i>D</i><sub>M</sub>: koefisien difusi karbon vs unsur substitusi (m<sup>2</sup>/s); <i>k</i><sub>part</sub>: koefisien partisi unsur antara ferit dan austenit.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi rasio difusivitas: pada 700 &deg;C, <i>D</i><sub>C</sub> &approx; 10<sup>&minus;11</sup> m<sup>2</sup>/s sedangkan <i>D</i><sub>Cr</sub> atau <i>D</i><sub>Mo</sub> &approx; 10<sup>&minus;17</sup> m<sup>2</sup>/s; rasio <i>D</i><sub>C</sub>/<i>D</i><sub>M</sub> &approx; 10<sup>6</sup> sehingga pada transformasi cepat atom substitusi tertahan di antarmuka dan menciptakan gaya hambat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja Cr&ndash;Mo, penumpukan lokal atom Mo di depan antarmuka &gamma;/&alpha; memaksa pertumbuhan ferit menunggu redistribusi atau melambat drastis melalui <i>solute drag</i>, menggeser hidung TTT ke kanan. Latihan: jelaskan mengapa Co justru mempercepat transformasi perlit (<i>exception</i>).</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan matematis model <i>solute drag</i> Cahn secara penuh.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan teoretis bagi klasifikasi peran unsur individu pada Subbab B&ndash;C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh unsur paduan hanya mengubah suhu <i>A</i><sub>e3</sub> tanpa memengaruhi mobilitas antarmuka transformasi.</p>
  </details>
  <details>
  <summary><h3>B. Peran Karbon, Mangan, dan Nikel sebagai Penstabil Austenit</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji kontribusi C, Mn, dan Ni terhadap penurunan suhu eutektoid dan peningkatan kemampuan keras.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkuantifikasi efek relatif C, Mn, dan Ni dalam menggeser hidung perlit/bainit sekaligus menurunkan <i>M</i><sub>s</sub> [S2][S4].</p>
  <h4>Poin bahasan</h4><p>Karbon sebagai penguat kemampuan keras sekaligus penentu kekerasan maksimum martensit; Mn sebagai pemadu ekonomis pendorong kemampuan keras (juga pengikat S membentuk MnS); Ni sebagai penambah ketangguhan impak suhu rendah dan penghambat perlit.</p>
  <h4>Definisi &amp; notasi</h4><p><i>MF</i><sub>i</sub>: faktor pengali kemampuan keras unsur ke-<i>i</i> (Grossmann); &Delta;<i>T</i><sub>Ms</sub>: penurunan suhu <i>M</i><sub>s</sub> per 1 wt% unsur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan sensitivitas penurunan <i>M</i><sub>s</sub> per 1 wt% (Andrews): C (&minus;423 &deg;C), Mn (&minus;30,4 &deg;C), Ni (&minus;17,7 &deg;C). Faktor pengali kasar ASTM A255 [S7]: <i>MF</i><sub>Mn</sub> = 1 + 3,333(&%Mn) (untuk Mn &le; 1,2%) dan <i>MF</i><sub>Ni</sub> = 1 + 0,363(&%Ni).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan Mn dari 0,5% ke 1,0% mengubah <i>MF</i><sub>Mn</sub> dari 2,67 menjadi 4,33 (kenaikan +62% pada diameter kritis ideal) dengan hanya menurunkan <i>M</i><sub>s</sub> sebesar 15,2 &deg;C. Latihan: bandingkan trade-off peningkatan kemampuan keras vs penurunan <i>M</i><sub>s</sub> antara penambahan 0,1% C dan 0,5% Mn.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kerapuhan temper akibat segregasi fosfor yang diperburuk oleh Mn tinggi.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman unsur karbida-kuat pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kadar karbon semata-mata untuk memperdalam pengerasan tanpa memperhatikan kenaikan risiko retak quench dan biaya pemesinan.</p>
  </details>
  <details>
  <summary><h3>C. Peran Kromium, Molibdenum, dan Silikon pada Pembentukan Teluk Bainit</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana Cr dan Mo memisahkan daerah perlit dan bainit sedangkan Si menekan pengendapan sementit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis efek Cr, Mo, dan Si terhadap stabilitas karbida, pemisahan hidung TTT/CCT, serta fenomena <i>austenite</i> stabil pada baja bainit bebas karbida [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Cr meningkatkan ketahanan oksidasi dan menggeser hidung perlit kuat; Mo paling efektif memisahkan hidung perlit dari bainit; Si tidak larut dalam sementit sehingga menghambat transisi bainit karbida dan menstabilkan austenit sisa.</p>
  <h4>Definisi &amp; notasi</h4><p><i>MF</i><sub>Cr</sub> = 1 + 2,16(&%Cr); <i>MF</i><sub>Mo</sub> = 1 + 3,00(&%Mo); <i>MF</i><sub>Si</sub> = 1 + 0,70(&%Si) (formulasi standar ASTM A255 [S7]).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efek sinergis perkalian: untuk baja 0,95% Cr, 0,20% Mo, dan 0,22% Si diperoleh <i>MF</i><sub>Cr</sub> = 3,052; <i>MF</i><sub>Mo</sub> = 1,600; <i>MF</i><sub>Si</sub> = 1,154; hasil kali parsial = 3,052 &times; 1,600 &times; 1,154 = 5,64.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: penambahan hanya 0,25% Mo sudah melipatgandakan <i>MF</i><sub>Mo</sub> menjadi 1,75 kali lipat&mdash;setara dengan penambahan ~2,1% Ni&mdash;sehingga Mo menjadi unsur utama baja kemampuan keras tinggi ekonomis. Latihan: jelaskan efek penambahan 1,5% Si pada baja transformasi bainit (<i>nanostructured bainite</i>).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas baja tahan karat feritik maupun austenitik berkrom tinggi (&gt;12% Cr).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan profil baja 4140/4340 Bab 13 dengan faktor pengali Grossmann Bab 15 dan ASTM A255 Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pengaruh beberapa unsur pemadu bersifat penjumlahan (aditif), padahal secara metalurgi bersifat perkalian (multiplikatif).</p>
  </details>
  <details>
  <summary><h3>D. Efek Unsur Mikro-Paduan: Boron (B) pada Batas Butir dan Vanadium (V)/Niobium (Nb)</h3></summary>
  <p><strong>Catatan:</strong> Menguraikan efek luar biasa boron pada kadar ppm dalam menekan nukleasi ferit proeutektoid.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjelaskan mekanisme boron dalam menggeser kurva ferit CCT serta syarat proteksi Ti/Al terhadap pembentukan boron nitrida (BN) [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Dosis efektif boron sangat kecil (0,0005&ndash;0,003 wt% atau 5&ndash;30 ppm); segregasi boron ke batas butir austenit menurunkan energi batas butir (&gamma;<sub>gb</sub>) sehingga menghambat nukleasi ferit; peran Ti/Al mengikat N agar tidak menonaktifkan boron menjadi BN; peran V/Nb sebagai penghalus butir melalui endapan karbida/nitrida.</p>
  <h4>Definisi &amp; notasi</h4><p><i>MF</i><sub>B</sub>: faktor pengali boron (berkurang seiring naiknya kadar karbon); ppm: bagian per juta (1 ppm = 0,0001 wt%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Rumus klasik efek boron Grossmann [S8]: boron efektif maksimum di sekitar C &le; 0,5% dan mendekati 1 (tanpa efek) di sekitar C &ge; 0,9%. Contoh batas praktis: <i>MF</i><sub>B</sub> &approx; 1 + 1,5(0,9 &minus; &%C) untuk rentang valid baja karbon rendah&ndash;sedang bila boron terproteksi penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja 0,25% C yang terproteksi Ti, <i>MF</i><sub>B</sub> &approx; 1 + 1,5(0,65) = 1,975 (hampir menggandakan diameter kritis ideal hanya dengan ~20 ppm boron!). Latihan: mengapa penambahan boron berlebih (&gt;50 ppm) justru merusak ketangguhan melalui presipitasi Fe<sub>2</sub>B di batas butir?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia peleburan ladle untuk deoksidasi penuh sebelum penambahan fero-boron.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan anomali kemampuan keras tinggi pada baja otomotif <i>press-hardening</i> (22MnB5) untuk aplikasi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan boron pada baja berkadar nitrogen bebas tinggi tanpa Ti/Al sehingga seluruh boron mengendap sebagai BN tidak aktif.</p>
  </details>
  <details>
  <summary><h3>E. Pengaruh Ukuran Butir Austenit (ASTM G) terhadap Pergeseran Diagram CCT</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa selain kimia, kondisi termal austenitisasi juga menggeser hidung kurva transformasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengkuantifikasi bagaimana pembesaran ukuran butir austenit awal memperpanjang waktu inkubasi dan meningkatkan kemampuan keras (<i>D</i><sub>I</sub>) beserta trade-off ketangguhannya [S1][S8].</p>
  <h4>Poin bahasan</h4><p>Hubungan ukuran butir ASTM <i>G</i> dengan luas batas butir per satuan volume (<i>S</i><sub>V</sub>); butir kasar mengurangi jumlah situs nukleasi heterogen ferit/perlit sehingga menggeser kurva CCT ke kanan; trade-off penurunan ketangguhan impak Charpy dan peningkatan risiko retak quench.</p>
  <h4>Definisi &amp; notasi</h4><p><i>G</i>: nomor ukuran butir ASTM; <i>S</i><sub>V</sub> &approx; 2/<i>d</i><sub>&gamma;</sub> (m<sup>&minus;1</sup>); <i>d</i><sub>&gamma;</sub>: diameter rata-rata butir austenit (&mu;m); <i>D</i><sub>I</sub>: diameter kritis ideal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kualitatif&ndash;kuantitatif: setiap penurunan 1 angka ASTM (mis. dari <i>G</i> = 8 ke <i>G</i> = 7), diameter butir <i>d</i><sub>&gamma;</sub> naik faktor &radic;2 &approx; 1,414 sehingga luas batas butir <i>S</i><sub>V</sub> turun faktor ~0,71. Akibatnya waktu inkubasi nukleasi batas butir memanjang dan <i>D</i><sub>I</sub> naik ~8&ndash;10% per nomor ASTM.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pergeseran dari butir halus <i>G</i> = 9 (<i>d</i> &approx; 15,9 &mu;m) ke butir kasar <i>G</i> = 5 (<i>d</i> &approx; 63,5 &mu;m) menurunkan kepadatan batas butir menjadi seperempatnya, menggeser hidung kurva CCT signifikan ke kanan tetapi menaikkan suhu transisi ulet&ndash;getas (DBTT). Latihan: evaluasi alasan perancang enggan menaikkan <i>T</i><sub>&gamma;</sub> secara berlebihan hanya demi menaikkan kemampuan keras.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup pemodelan pertumbuhan butir normal eksponensial maupun pinning Zener partikel TiN.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kontrol austenitisasi Bab 11 dengan faktor dasar kemampuan keras ASTM A255 pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap ukuran butir austenit hanya memengaruhi kekerasan hasil temper tanpa memengaruhi pergeseran hidung diagram CCT.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Media Quench, Laju Pendinginan, dan Keparahan Pendinginan Grossmann</h2></summary>
<p><strong>Catatan:</strong> Bab ini menghubungkan fisika perpindahan panas permukaan (lapisan uap, pendidihan nukleat, konveksi) dengan parameter keparahan pendinginan Grossmann (H) serta hubungan diameter kritis aktual (D) dan ideal (DI).</p>
  <details>
  <summary><h3>A. Tiga Tahap Mekanisme Pendinginan Quench dalam Media Cair</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi rezim perpindahan panas yang menentukan laju pendinginan nyata di atas dan di bawah hidung CCT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan tiga tahap pendinginan media cair (selimut uap, pendidihan nukleat, konveksi cair) serta kaitannya dengan <i>CCR</i> dan distorsi quench [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Tahap A (<i>vapor blanket</i> / film boiling, laju lambat, isolasi termal uap); Tahap B (<i>nucleate boiling</i>, laju sangat cepat, puncak fluks panas kritis); Tahap C (<i>liquid convection</i>, laju melambat di bawah titik didih media, krusial di dekat <i>M</i><sub>s</sub>).</p>
  <h4>Definisi &amp; notasi</h4><p><i>h</i>: koefisien perpindahan panas konvektif permukaan (W/(m<sup>2</sup>&middot;K)); <i>q</i>&Prime;: fluks panas permukaan (W/m<sup>2</sup>); <i>T</i><sub>L</sub>: suhu Leidenfrost (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur evaluasi kurva pendinginan (ISO 9950): (1) ukur kurva <i>T</i>(<i>t</i>) dengan termokopel pusat probe Inconel 600 &Oslash;12,5 mm, (2) diferensiasikan untuk memperoleh laju pendinginan d<i>T</i>/d<i>t</i> vs <i>T</i>, (3) identifikasi puncak laju (Tahap B) dan laju di 300 &deg;C (Tahap C).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada media air diam suhu 25 &deg;C, laju pendinginan di 300 &deg;C dapat mencapai &gt;60 &deg;C/s (rawan retak quench saat melewati <i>M</i><sub>s</sub>), sedangkan oli quench cepat di 60 &deg;C memberikan puncak cepat di ~600 &deg;C (melewati hidung CCT) namun melambat menjadi ~10&ndash;15 &deg;C/s di 300 &deg;C (mengurangi tegangan termal). Latihan: bandingkan profil air asin (<i>brine</i>) yang memecah selimut uap lebih cepat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi CFD aliran turbulen tangki quench skala besar.</p>
  <h4>Keterkaitan</h4><p>Menjadi dasar fisika di balik nilai keparahan pendinginan Grossmann <i>H</i> pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Meningkatkan suhu tangki air hingga 80 &deg;C untuk mengurangi retak quench tanpa menyadari selimut uap stabil akan memperpanjang waktu di hidung CCT.</p>
  </details>
  <details>
  <summary><h3>B. Faktor Keparahan Pendinginan Grossmann (H-Value)</h3></summary>
  <p><strong>Catatan:</strong> Mengkuantifikasi kemampuan ekstraksi panas berbagai media quench dan efek agitasi ke dalam satu angka standar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih dan menginterpretasikan nilai keparahan pendinginan Grossmann (<i>H</i>) untuk udara, oli, air, dan air garam pada kondisi diam maupun beragitasi [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Definisi <i>H</i> = <i>h</i>/(2<i>k</i>); rentang nilai tipikal (in<sup>&minus;1</sup> dan m<sup>&minus;1</sup>): udara diam ~0,02 in<sup>&minus;1</sup>, oli diam ~0,25&ndash;0,30 in<sup>&minus;1</sup>, oli agitasi kuat ~0,5&ndash;0,8 in<sup>&minus;1</sup>, air diam ~1,0 in<sup>&minus;1</sup>, air agitasi kuat ~1,5 in<sup>&minus;1</sup>, air garam ~2,0&ndash;5,0 in<sup>&minus;1</sup>.</p>
  <h4>Definisi &amp; notasi</h4><p><i>H</i>: faktor Grossmann (in<sup>&minus;1</sup> atau m<sup>&minus;1</sup>); <i>h</i>: koefisien perpindahan panas rata-rata permukaan (W/(m<sup>2</sup>&middot;K)); <i>k</i>: konduktivitas termal baja (W/(m&middot;K)).</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversi satuan wajib: <i>H</i> (m<sup>&minus;1</sup>) = <i>H</i> (in<sup>&minus;1</sup>) / 0,0254 = 39,37 &times; <i>H</i> (in<sup>&minus;1</sup>). Hubungan fisik: <i>H</i> = <i>h</i>/(2<i>k</i>). Untuk baja karbon pada suhu quench rata-rata <i>k</i> &approx; 30 W/(m&middot;K), jika <i>H</i> = 1,0 in<sup>&minus;1</sup> (39,37 m<sup>&minus;1</sup>), maka <i>h</i> &approx; 2(30)(39,37) &approx; 2.362 W/(m<sup>2</sup>&middot;K).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: meningkatkan agitasi oli dari diam (<i>H</i> = 0,30 in<sup>&minus;1</sup>) ke agitasi kencang (<i>H</i> = 0,70 in<sup>&minus;1</sup>) menaikkan <i>h</i> efektif sebesar 2,33 kali lipat. Latihan: hitung <i>h</i> dalam W/(m<sup>2</sup>&middot;K) untuk air garam diam (<i>H</i> = 2,0 in<sup>&minus;1</sup>) dengan <i>k</i> = 30 W/(m&middot;K).</p>
  <h4>Batas Cakupan</h4><p>Nilai <i>H</i> mengasumsikan koefisien konveksi konstan sepanjang seluruh rentang suhu, sebagai pendekatan praktis di atas kurva pendinginan nyata.</p>
  <h4>Keterkaitan</h4><p>Menjadi masukan langsung untuk menghubungkan <i>D</i><sub>I</sub> dan diameter kritis aktual <i>D</i> pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Mencampur satuan <i>H</i> dalam in<sup>&minus;1</sup> dengan diameter batang dalam mm tanpa konversi satuan.</p>
  </details>
  <details>
  <summary><h3>C. Diameter Kritis Aktual (D) versus Diameter Kritis Ideal (DI)</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan sifat intrinsik kemampuan keras baja (<i>D</i><sub>I</sub>) menjadi ukuran batang maksimum yang dapat dikeraskan di media nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan hubungan dan kurva Grossmann untuk menentukan diameter kritis aktual (<i>D</i>) yang menghasilkan 50% martensit di pusat batang [S7][S8].</p>
  <h4>Poin bahasan</h4><p>Definisi <i>D</i><sub>I</sub> (pendinginan ideal <i>H</i> = &infin;, suhu permukaan langsung jatuh ke suhu media); kurva hubungan <i>D</i> vs <i>D</i><sub>I</sub> sebagai fungsi <i>H</i>; perbedaan <i>D</i> untuk geometri silinder panjang vs pelat datar.</p>
  <h4>Definisi &amp; notasi</h4><p><i>D</i><sub>I</sub>: diameter kritis ideal (in atau mm); <i>D</i>: diameter kritis aktual (in atau mm); 50% martensit di sumbu pusat sebagai batas standar Grossmann.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aproksimasi praktis asimtotik untuk <i>H</i>&middot;<i>D</i> besar: <i>D</i> &approx; <i>D</i><sub>I</sub> &minus; <i>f</i>(<i>H</i>). Untuk perhitungan rekayasa standar, baca kurva Grossmann atau gunakan tabel ASTM A255 [S7] dari pasangan (<i>D</i><sub>I</sub>, <i>H</i>) menuju <i>D</i>. Pastikan keduanya memakai satuan konsisten (inci dengan in<sup>&minus;1</sup>, atau meter dengan m<sup>&minus;1</sup>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: suatu baja memiliki <i>D</i><sub>I</sub> = 3,0 in (76,2 mm). Pada quench air diam (<i>H</i> = 1,0 in<sup>&minus;1</sup>), kurva Grossmann memberi <i>D</i> &approx; 2,1 in (53 mm); pada quench oli sedang (<i>H</i> = 0,40 in<sup>&minus;1</sup>), <i>D</i> turun ke &approx; 1,4 in (36 mm). Latihan: tentukan mengapa <i>D</i> selalu lebih kecil daripada <i>D</i><sub>I</sub>.</p>
  <h4>Batas Cakupan</h4><p>Hanya didefinisikan secara eksak untuk silinder bulat sangat panjang (<i>L</i>/<i>D</i> &ge; 4) tanpa efek pendinginan ujung.</p>
  <h4>Keterkaitan</h4><p>Menjembatani nilai Grossmann <i>H</i> dengan hasil uji Jominy ASTM A255 pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap diameter kritis ideal (<i>D</i><sub>I</sub>) sama dengan diameter maksimum batang yang bisa dikeraskan di tangki oli.</p>
  </details>
  <details>
  <summary><h3>D. Laju Pendinginan Pusat vs Permukaan dan Bilangan Biot</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana konduktivitas internal baja membatasi kecepatan pendinginan bagian inti komponen tebal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung Bilangan Biot (Bi) untuk memprediksi apakah kendala laju pendinginan didominasi oleh permukaan luar atau konduksi internal baja [S1][S8].</p>
  <h4>Poin bahasan</h4><p>Definisi Bilangan Biot (Bi = <i>hL</i><sub>c</sub>/<i>k</i>); rezim Bi &lt; 0,1 (kapasitas termal tergumpal/seragam) vs Bi &gt; 1 (gradien suhu besar, rawan retak termal); sifat <i>L</i><sub>c</sub> = <i>R</i>/2 untuk silinder panjang.</p>
  <h4>Definisi &amp; notasi</h4><p>Bi: Bilangan Biot (tanpa satuan); <i>L</i><sub>c</sub> = <i>V</i>/<i>A</i><sub>s</sub>: panjang karakteristik (m); <i>R</i>: jari-jari silinder (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah evaluasi: (1) hitung <i>L</i><sub>c</sub> = <i>R</i>/2 untuk silinder atau <i>L</i><sub>c</sub> = tebal/2 untuk pelat simetris, (2) substitusikan <i>h</i> = 2<i>kH</i> sehingga diperoleh Bi = 2<i>H</i>&middot;<i>L</i><sub>c</sub> = <i>H</i>&middot;<i>R</i> (silinder). Hasil ini menunjukkan rasio hambatan internal terhadap eksternal langsung sebanding dengan produk <i>H</i>&middot;<i>R</i>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros berdiameter 100 mm (<i>R</i> = 0,05 m) yang di-quench air diam (<i>H</i> = 39,37 m<sup>&minus;1</sup>) memiliki Bi = 39,37 &times; 0,05 = 1,97 (&gt;&gt;0,1). Terjadi gradien suhu tajam antara permukaan dan pusat sehingga inti mendingin jauh lebih lambat dari permukaan. Latihan: hitung Bi jika media diganti oli diam (<i>H</i> = 0,30 in<sup>&minus;1</sup> = 11,81 m<sup>&minus;1</sup>).</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan panas laten pembebasan transformasi eksotermik austenit &rarr; martensit/perlit di dalam inti.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan matematis bagi pemodelan kurva pendinginan penampang Bab 17 dan risiko distorsi Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan model suhu seragam (<i>lumped capacitance</i>) pada poros baja &Oslash;100 mm yang di-quench air.</p>
  </details>
  <details>
  <summary><h3>E. Pemilihan Media Quench Alternatif: Polimer (PAG), Gas Tekanan Tinggi, dan Garam Cair</h3></summary>
  <p><strong>Catatan:</strong> Mengenal media pendinginan modern untuk menyeimbangkan kemampuan keras, kebersihan lingkungan, dan distorsi rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan keunggulan, keterbatasan, dan rentang nilai <i>H</i> praktis media quench polimer PAG, gas vakum N<sub>2</sub>/He, dan garam cair [S8].</p>
  <h4>Poin bahasan</h4><p>Larutan polimer polialkilena glikol (PAG) dengan viskositas dan konsentrasi 5&ndash;25% sebagai pengganti oli bebas asap; gas nitrogen/helium bertekanan 6&ndash;20 bar di tungku vakum; garam nitrat/nitrit cair untuk martempering/austempering (rentang 160&ndash;350 &deg;C).</p>
  <h4>Definisi &amp; notasi</h4><p>PAG: <i>polyalkylene glycol</i>; <i>P</i><sub>gas</sub>: tekanan gas quench (bar); <i>T</i><sub>bath</sub>: suhu rendaman garam (&deg;C).</p>
  <h4>Rumus &amp; prosedur</h4><p>Matriks pemilihan berbasis risiko: (1) periksa <i>CCR</i> baja dari CCT, (2) tentukan apakah risiko api/asap melarang oli terbuka, (3) pilih konsentrasi PAG (makin tinggi % makin mendekati oli) atau tekanan gas N<sub>2</sub>/He untuk baja paduan tinggi (mis. baja perkakas H13, 4340).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menaikkan konsentrasi polimer PAG dari 10% menjadi 20% menurunkan laju pendinginan di sekitar 300 &deg;C mendekati oli cepat sekaligus menghilangkan risiko kebakaran oli di bengkel produksi. Latihan: jelaskan alasan penggunaan helium tekanan tinggi dibanding nitrogen untuk quench baja berpenampang besar di tungku vakum.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci protokol pengolahan limbah air quench polimer maupun keselamatan ledakan reaksi nitrat dengan sianida.</p>
  <h4>Keterkaitan</h4><p>Menjadi jembatan langsung ke praktik industri martempering dan austempering pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Mencelupkan komponen basah ke dalam rendaman garam cair panas yang memicu letupan uap seketika.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Pengukuran Eksperimental Diagram TTT/CCT (Dilatometri dan Metalografi)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas instrumen dan protokol eksperimental untuk memetakan diagram TTT dan CCT di laboratorium, mencakup dilatometri quench, metode metalografi klasik, analisis termal diferensial, serta kalibrasi ketidakpastian pengukuran.</p>
  <details>
  <summary><h3>A. Prinsip Dilatometri Quench dan Kurva Regangan-Suhu</h3></summary>
  <p><strong>Catatan:</strong> Mengukur ekspansi dan kontraksi volumetrik spesimen secara real-time guna mendeteksi awal dan akhir transformasi fasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menafsirkan sinyal perubahan panjang relatif (&Delta;<i>L</i>/<i>L</i><sub>0</sub>) terhadap suhu pada dilatometri quench untuk menentukan suhu mulai dan selesai transformasi [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Perbedaan densitas kisi FCC (&gamma;) yang rapat vs BCC (&alpha;)/BCT (martensit) yang lebih longgar; desain spesimen silinder berlubang standar (mis. &Oslash;4 &times; 10 mm); pemanasan induksi frekuensi tinggi dan quench gas helium/nitrogen; metode garis singgung (<i>tangent method</i>).</p>
  <h4>Definisi &amp; notasi</h4><p>&Delta;<i>L</i>/<i>L</i><sub>0</sub>: regangan termal-transformasi linier; &alpha;<sub>&gamma;</sub>, &alpha;<sub>&alpha;</sub>: koefisien ekspansi termal austenit dan ferit/martensit (K<sup>&minus;1</sup>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah ekstraksi titik kritis: (1) tarik garis regresi linear pada bagian linier austenit (&gamma;) sebelum transformasi, (2) tarik garis linear pada daerah pasca-transformasi (&alpha;+P atau M), (3) hitung deviasi 1% atau 5% untuk menetapkan suhu mulai (<i>T</i><sub>s</sub>) dan akhir (<i>T</i><sub>f</sub>) menggunakan aturan tuas linier.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: saat austenit berubah menjadi martensit pada baja 0,40% C, regangan ekspansi linier mencapai ~0,35&ndash;0,45% (&Delta;<i>V</i>/<i>V</i><sub>0</sub> &approx; 3&Delta;<i>L</i>/<i>L</i><sub>0</sub> &approx; 1,05&ndash;1,35%). Jika deviasi sebesar 1% dari total celah ekspansi dipakai, kita memperoleh titik <i>M</i><sub>s</sub> yang dapat direproduksi. Latihan: jelaskan mengapa kemiringan garis ekspansi FCC lebih curam daripada BCC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik difraksi sinar-X sinkrotron in-situ berkecepatan tinggi.</p>
  <h4>Keterkaitan</h4><p>Menjadi alat verifikasi utama terhadap rumus empiris Bab 11 dan aditivitas Scheil Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan inersia termal antara permukaan luar tempat termokopel dilas dan bagian dalam spesimen berongga yang terlalu tebal.</p>
  </details>
  <details>
  <summary><h3>B. Penentuan Fraksi Transformasi dari Aturan Tuas pada Kurva Dilatometri</h3></summary>
  <p><strong>Catatan:</strong> Mengonversi kurva perubahan panjang dilatometri menjadi data fraksi volume transformasi <i>f</i>(<i>t</i>) atau <i>f</i>(<i>T</i>).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung fraksi fasa tertransformasi pada sebarang titik antara kurva ekstrapolasi austenit dan produk menggunakan aturan tuas dilatometri [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Ekstrapolasi garis dasar austenit <i>L</i><sub>&gamma;</sub>(<i>T</i>) dan produk <i>L</i><sub>p</sub>(<i>T</i>); koreksi partisi karbon dalam austenit sisa pada transformasi bainit/ferit; normalisasi <i>f</i> dari 0 sampai 1 untuk pencocokan parameter JMAK (<i>n</i>, <i>k</i>).</p>
  <h4>Definisi &amp; notasi</h4><p><i>f</i>(<i>T</i>) = [<i>L</i>(<i>T</i>) &minus; <i>L</i><sub>&gamma;</sub>(<i>T</i>)] / [<i>L</i><sub>p</sub>(<i>T</i>) &minus; <i>L</i><sub>&gamma;</sub>(<i>T</i>)]; <i>L</i>(<i>T</i>): panjang terukur.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur numerik: (1) lakukan regresi linear untuk <i>L</i><sub>&gamma;</sub>(<i>T</i>) di atas <i>T</i><sub>s</sub>, (2) lakukan regresi linear untuk <i>L</i><sub>p</sub>(<i>T</i>) di bawah <i>T</i><sub>f</sub>, (3) substitusikan nilai <i>L</i>(<i>T</i>) tiap langkah data ke rumus aturan tuas untuk menghasilkan kurva sigmoid <i>f</i>(<i>T</i>).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada suhu 500 &deg;C, bila ekstrapolasi austenit &Delta;<i>L</i>/<i>L</i><sub>0</sub> = &minus;0,60%, produk &Delta;<i>L</i>/<i>L</i><sub>0</sub> = +0,20% (rentang total 0,80%), dan nilai terukur &Delta;<i>L</i>/<i>L</i><sub>0</sub> = &minus;0,28%, maka <i>f</i> = (&minus;0,28 &minus; (&minus;0,60)) / (0,20 &minus; (&minus;0,60)) = 0,32 / 0,80 = 0,40 (40%). Latihan: evaluasi kesalahan bila terdapat 20% austenit sisa di akhir uji namun tidak dikoreksi.</p>
  <h4>Batas Cakupan</h4><p>Asumsi aturan tuas sederhana menganggap parameter kisi austenit tidak berubah akibat pengayaan karbon selama transformasi.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data mentah Subbab A ke parameter JMAK Bab 5 dan verifikasi fraksi CCT Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perubahan panjang total langsung sebanding dengan fraksi martensit tanpa mengurangkan kontraksi termal murni.</p>
  </details>
  <details>
  <summary><h3>C. Metode Klasik Metalografi Quench-and-Hold untuk Pemetaan TTT</h3></summary>
  <p><strong>Catatan:</strong> Memahami prosedur referensi eksperimental klasik untuk memetakan transformasi isotermal secara visual di mikroskop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang matriks spesimen tipis untuk pengujian metalografi isotermal (<i>quench-and-hold</i>) guna mengidentifikasi jenis fasa dan mengukur fraksi area [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Pembuatan puluhan spesimen koin tipis (tebal 1&ndash;2 mm) agar pendinginan ke rendaman garam hampir instan; variasi suhu tahan dan waktu tahan (logaritmik: 1, 2, 5, 10, 20, 50, 100 s); quench akhir ke air es untuk membekukan austenit sisa menjadi martensit; etsa Nital 2&ndash;4% dan penghitungan titik (ASTM E562).</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM E562: standar penentuan fraksi volume dengan metode hitung titik manual (<i>point counting</i>); Nital: larutan HNO<sub>3</sub> dalam etanol.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja: (1) austenitisasi seluruh spesimen pada <i>T</i><sub>&gamma;</sub> seragam, (2) celupkan ke rendaman timbal/garam pada <i>T</i><sub>iso</sub>, (3) angkat pada waktu <i>t</i><sub><i>i</i></sub> dan quench langsung ke air dingin, (4) poles dan etsa Nital 2%, (5) bedakan fasa gelap (perlit/bainit teretsa) dari martensit terang/jarum, (6) catat titik 1% mulai dan 99% selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja eutektoid di 600 &deg;C, jika pemeriksaan spesimen menunjukkan 0% perlit di 0,8 s, 2% perlit di 1,2 s, 50% di 4,5 s, dan 98% di 15 s, maka titik kurva TTT pada 600 &deg;C ditetapkan sekitar <i>t</i><sub>s</sub> &approx; 1,0 s dan <i>t</i><sub>f</sub> &approx; 18 s. Latihan: rancang jumlah minimum spesimen untuk memetakan 6 tingkat suhu dengan 7 variasi waktu.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis citra otomatis berbasis pembelajaran mesin untuk segmentasi mikrostruktur kompleks.</p>
  <h4>Keterkaitan</h4><p>Menjadi metode validasi silang yang wajib mendampingi sinyal dilatometri pada Subbab A&ndash;B.</p>
  <h4>Kesalahan umum</h4><p>Memakai spesimen tebal (&gt;10 mm) pada uji TTT sehingga inti tidak mencapai suhu rendaman garam secara isotermal.</p>
  </details>
  <details>
  <summary><h3>D. Kalorimetri Pemindaian Diferensial (DSC), Termokopel, dan Resistivitas Listrik</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan metode pendukung non-dilatometrik untuk mendeteksi panas laten dan perubahan kisi pada transformasi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu memilih instrumen komplementer (DSC, analisis termal DTA, atau resistivitas listrik) sesuai rentang laju pendinginan dan kebutuhan sensitivitas sinyal [S1][S2].</p>
  <h4>Poin bahasan</h4><p>DSC untuk laju lambat hingga sedang (deteksi puncak eksotermik pembentukan perlit/bainit); termokopel berkecepatan tinggi untuk kurva penahanan suhu (<i>recalescence</i>); pengukuran resistivitas empat-titik untuk melacak penguraian awal austenit.</p>
  <h4>Definisi &amp; notasi</h4><p>DSC: <i>differential scanning calorimetry</i>; &Delta;<i>H</i><sub>tr</sub>: entalpi transformasi (J/g); <i>recalescence</i>: kenaikan suhu sesaat akibat pelepasan panas laten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi integrasi panas laten DSC: fraksi tertransformasi pada suhu <i>T</i> dihitung dari rasio luas puncak parsial terhadap luas puncak total, <i>f</i>(<i>T</i>) = &int;<sub><i>T</i><sub>s</sub></sub><sup><i>T</i></sup> (d<i>Q</i>/d<i>t</i>)d<i>t</i> / &Delta;<i>H</i><sub>tot</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada laju pendinginan 0,5 &deg;C/s di DSC, puncak eksotermik perlit baja eutektoid melepaskan energi sekitar 75&ndash;85 J/g; kemunculan bahu terpisah di suhu lebih rendah mengonfirmasi adanya dua mekanisme reaksi. Latihan: jelaskan mengapa DSC standar tidak mampu melakukan quench air berkecepatan 100 &deg;C/s.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci protokol kalibrasi suhu dan panas lebur DSC dengan standar indium/seng/emas.</p>
  <h4>Keterkaitan</h4><p>Memperkaya strategi eksperimental sebelum integrasi dengan uji Jominy makro pada Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan satu puncak DSC tunggal untuk memisahkan ferit dan perlit yang terbentuk hampir bersamaan.</p>
  </details>
  <details>
  <summary><h3>E. Validasi Silang, Pengulangan Uji, dan Pencatatan Ketidakpastian CCT</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kendali mutu laboratorium agar diagram TTT/CCT yang dipublikasikan atau dipakai di produksi dapat dipertanggungjawabkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun protokol validasi silang antara data dilatometri, metalografi, dan kekerasan mikro Vickers untuk memastikan integritas diagram CCT [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Minimal 2&ndash;3 replikasi pada laju pendinginan kritis dekat hidung; verifikasi suhu termokopel tipe-S atau tipe-K terhadap batas <i>A</i><sub>e1</sub>/<i>A</i><sub>c1</sub>; uji kekerasan mikro HV10/HV30 di setiap ujung lintasan CCT; pelaporan lengkap komposisi aktual (ICP/OES), ukuran butir ASTM <i>G</i>, dan suhu austenitisasi.</p>
  <h4>Definisi &amp; notasi</h4><p>ICP/OES: spektrometri emisi optik plasma untuk verifikasi kimia aktual; HV10: uji kekerasan Vickers beban 10 kgf.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa audit diagram CCT: (1) pastikan komposisi kimia heat aktual tercatat, (2) pastikan <i>T</i><sub>&gamma;</sub> dan waktu tahan jelas, (3) cek keselarasan persentase metalografi dengan kurva regangan dilatometri (&plusmn;5%), (4) pastikan tren kekerasan ujung kurva konsisten naik dari kanan ke kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila suatu lintasan CCT pada <i>t</i><sub>8/5</sub> = 8 s menunjukkan sinyal dilatometri 60% martensit namun kekerasan terukur hanya 260 HV (setara perlit&ndash;bainit) pada baja 0,40% C, wajib dilakukan audit metalografi ulang karena kemungkinan terjadi salah kalibrasi termokopel atau dekarburisasi permukaan spesimen. Latihan: sebutkan empat metadata wajib sebelum mengutip diagram CCT dari literatur.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup audit akreditasi laboratorium penuh ISO/IEC 17025.</p>
  <h4>Keterkaitan</h4><p>Menutup rangkaian eksperimental Bab 16 dan menjadi standar validasi data bagi audit akhir Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menggabungkan kurva CCT dari dua heat baja berbeda dengan kadar Mn terpaut 0,4% dalam satu grafik tanpa catatan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Uji Jominy End-Quench (ASTM A255) dan Integrasi Kurva CCT</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan pengujian kemampuan keras paling luas di industri, yaitu uji Jominy end-quench menurut ASTM A255, serta prosedur menerjemahkan kurva kekerasan terhadap jarak Jominy ke dalam diagram CCT dan ukuran penampang komponen.</p>
  <details>
  <summary><h3>A. Konfigurasi Standar Spesimen dan Prosedur Uji Jominy (ASTM A255)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal dimensi baku spesimen, syarat pancaran air pendingin, dan protokol preparasi permukaan bebas dekarburisasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang dan mengaudit pelaksanaan uji Jominy end-quench sesuai persyaratan geometri dan termal ASTM A255 [S7][S8].</p>
  <h4>Poin bahasan</h4><p>Spesimen silinder &Oslash;25,4 mm (1 in) &times; panjang 101,6 mm (4 in) dengan flensa penggantung; nosel pancaran air &Oslash;12,7 mm (0,5 in) dengan tinggi semburan bebas 63,5 mm (2,5 in) dan jarak ke ujung spesimen 12,7 mm; suhu air 5&ndash;30 &deg;C; penggerindaan dua bidang datar 0,38 mm (0,015 in) untuk pembacaan HRC tiap 1/16 in (1,59 mm).</p>
  <h4>Definisi &amp; notasi</h4><p><i>J</i>-distance: jarak dari ujung ter-quench dalam satuan 1/16 in (mis. <i>J</i>16 = 1 in = 25,4 mm) atau mm (ISO 642); HRC: skala kekerasan Rockwell C.</p>
  <h4>Rumus &amp; prosedur</h4><p>Urutan kerja ASTM A255 [S7]: (1) normalisasi spesimen bila disyaratkan, (2) austenitisasi seragam (waktu tahan 30 menit di suhu <i>T</i><sub>&gamma;</sub>), (3) transfer ke jig dalam waktu &le;5 detik, (4) quench ujung minimal 10 menit, (5) gerinda dua bidang datar berlawanan dengan pendinginan melimpah agar tidak terjadi tempering lokal, (6) ukur HRC di sepanjang sumbu.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada uji Jominy baja AISI 4140, kekerasan dimulai di ~56 HRC pada <i>J</i>1 (1,6 mm), bertahan ~54 HRC di <i>J</i>6 (9,5 mm), lalu melandai ke ~40 HRC di <i>J</i>16 (25,4 mm). Latihan: jelaskan mengapa keterlambatan transfer spesimen selama 15 detik sebelum terkena pancaran air dapat merusak validitas titik <i>J</i>1&ndash;<i>J</i>4.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian kemampuan keras baja paduan tinggi pengerasan udara (ASTM A255 hanya optimal untuk baja sedang hingga menengah-tinggi).</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan prosedural bagi interpretasi kurva Jominy dan pita Jominy pada Subbab B&ndash;C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kekerasan Rockwell C pada permukaan silinder melengkung tanpa menggerinda bidang datar terlebih dahulu.</p>
  </details>
  <details>
  <summary><h3>B. Korelasi Laju Pendinginan Jominy terhadap Laju Pendinginan Penampang Komponen</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan setiap posisi jarak Jominy (<i>J</i>-distance) dengan laju pendinginan 700 &deg;C pada permukaan atau inti silinder nyata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengonversi diameter poros dan media quench (<i>H</i>) menjadi jarak Jominy ekuivalen menggunakan kurva/tabel konversi ASTM A255 guna memperkirakan kekerasan komponen [S7][S8].</p>
  <h4>Poin bahasan</h4><p>Distribusi laju pendinginan di 700 &deg;C sepanjang batang Jominy (dari ~300 &deg;C/s di <i>J</i>1 hingga ~3 &deg;C/s di <i>J</i>32); konsep lokasi pendinginan ekuivalen (pusat, 3/4 jari-jari, permukaan) pada batang bulat yang di-quench di oli (<i>H</i> = 0,4) atau air (<i>H</i> = 1,0).</p>
  <h4>Definisi &amp; notasi</h4><p><i>CR</i><sub>700</sub>: laju pendinginan sesaat pada 700 &deg;C (&deg;C/s); <i>r</i>/<i>R</i>: posisi radial ternormalisasi (0 = inti, 1 = permukaan).</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur estimasi kekerasan poros: (1) tentukan diameter poros <i>D</i>, media quench (<i>H</i>), dan posisi radial yang ditinjau (mis. pusat atau setengah jari-jari), (2) baca jarak Jominy ekuivalen dari grafik konversi ASTM A255 / Lamont, (3) tarik vertikal ke kurva Jominy baja yang dipilih untuk membaca HRC prediksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pusat poros &Oslash;50 mm yang di-quench oli diam (<i>H</i> = 0,30&ndash;0,35 in<sup>&minus;1</sup>) memiliki laju pendinginan ekuivalen sekitar <i>J</i>9&ndash;<i>J</i>10 (&approx;14&ndash;16 mm). Pada baja 4140 (kekerasan <i>J</i>10 &approx; 50 HRC), poros diprediksi mencapai kekerasan inti ~50 HRC; sebaliknya pada baja 1045 (<i>J</i>10 &approx; 28 HRC), inti tetap lunak. Latihan: bandingkan posisi Jominy ekuivalen di permukaan vs inti poros &Oslash;75 mm di quench air.</p>
  <h4>Batas Cakupan</h4><p>Korelasi berlaku untuk silinder panjang dengan aliran media merata; geometri kompleks dengan alur pasak memerlukan koreksi ketebalan efektif.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data laju pendinginan Bab 15 dengan jaminan mutu pita Jominy pada Subbab C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap jarak <i>J</i>10 selalu mewakili kedalaman 15,9 mm secara fisik di dalam komponen nyata.</p>
  </details>
  <details>
  <summary><h3>C. Pita Kemampuan Keras (Hardenability Bands) dan Spesifikasi Baja H-Steel</h3></summary>
  <p><strong>Catatan:</strong> Memahami batas atas&ndash;bawah kekerasan yang dijamin pabrik baja untuk mengendalikan variasi antar-batch produksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membaca grafik pita Jominy (H-band) baja spesifikasi H (mis. 4140H) dan menggunakan batas minimum/maksimumnya dalam audit toleransi perancangan [S7][S8].</p>
  <h4>Poin bahasan</h4><p>Rentang variasi kimia yang diizinkan dalam satu grade baja; kurva batas atas (<i>maximum band</i>, komposisi kaya) dan batas bawah (<i>minimum band</i>, komposisi miskin); contoh spesifikasi gambar teknik (mis. minimum 48 HRC pada <i>J</i>8).</p>
  <h4>Definisi &amp; notasi</h4><p>4140H: varian baja 4140 dengan jaminan pita kemampuan keras; <i>J</i><sub>min</sub>/<i>J</i><sub>max</sub>: kekerasan minimum dan maksimum yang diizinkan di posisi <i>J</i> tertentu.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah verifikasi pemasok: (1) periksa syarat gambar teknik komponen (mis. 4140H: 48&ndash;57 HRC pada <i>J</i>8), (2) plot data uji Jominy dari sertifikat material (MTC) pemasok, (3) pastikan seluruh titik berada di dalam pita atau memenuhi batas lulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada spesifikasi 4140H, pita di <i>J</i>8 berkisar 47&ndash;57 HRC sedangkan di <i>J</i>20 melebar menjadi 33&ndash;50 HRC. Lebarnya pita ini mencerminkan sensitivitas jarak jauh terhadap variasi kecil kadar C, Mn, dan Cr antar-peleburan. Latihan: evaluasi risiko distorsi berlebih bila lot baja selalu berada di batas atas pita untuk poros tipis.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci metode perhitungan matematis pita kemampuan keras dari regresi statistik pabrikan baja.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman variasi segregasi Bab 11 dan kalkulasi <i>D</i><sub>I</sub> Grossmann pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Merancang kekerasan komponen hanya berdasarkan kurva rata-rata tunggal tanpa memeriksa batas bawah pita H-band.</p>
  </details>
  <details>
  <summary><h3>D. Perhitungan Diameter Kritis Ideal (DI) dari Komposisi Kimia (ASTM A255)</h3></summary>
  <p><strong>Catatan:</strong> Memprediksi kemampuan keras baja secara teoritis sebelum proses peleburan maupun uji fisik dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghitung diameter kritis ideal (<i>D</i><sub>I</sub>) baja paduan rendah menggunakan metode faktor pengali perkalian ASTM A255 (<i>base factor</i> &times; &Pi;<i>MF</i><sub>i</sub>) [S7][S8].</p>
  <h4>Poin bahasan</h4><p>Faktor dasar karbon dan ukuran butir ASTM <i>G</i> (<i>D</i><sub>I,C</sub>); perkalian faktor unsur pemadu <i>MF</i><sub>Mn</sub>, <i>MF</i><sub>Si</sub>, <i>MF</i><sub>Ni</sub>, <i>MF</i><sub>Cr</sub>, <i>MF</i><sub>Mo</sub>; perbandingan antara <i>D</i><sub>I</sub> hasil kalkulasi vs hasil uji Jominy.</p>
  <h4>Definisi &amp; notasi</h4><p><i>D</i><sub>I</sub> = <i>D</i><sub>I,C</sub> &times; <i>MF</i><sub>Mn</sub> &times; <i>MF</i><sub>Si</sub> &times; <i>MF</i><sub>Ni</sub> &times; <i>MF</i><sub>Cr</sub> &times; <i>MF</i><sub>Mo</sub> (inci); nilai <i>D</i><sub>I,C</sub> untuk <i>G</i> = 7 dan C = 0,40% &approx; 0,213 in.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah hitung lengkap ASTM A255 [S7]: (1) ambil faktor dasar karbon <i>D</i><sub>I,C</sub> sesuai kadar C dan ukuran butir ASTM <i>G</i>, (2) hitung tiap faktor unsur pemadu, (3) kalikan seluruh faktor untuk mendapatkan <i>D</i><sub>I</sub> dalam inci, (4) konversikan ke milimeter (1 in = 25,4 mm).</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk baja AISI 4140 (0,40 C; 0,88 Mn; 0,22 Si; 0,95 Cr; 0,20 Mo; <i>G</i> = 7): <i>D</i><sub>I,C</sub> = 0,213 in; <i>MF</i><sub>Mn</sub> = 1 + 3,333(0,88) = 3,933; <i>MF</i><sub>Si</sub> = 1 + 0,70(0,22) = 1,154; <i>MF</i><sub>Cr</sub> = 1 + 2,16(0,95) = 3,052; <i>MF</i><sub>Mo</sub> = 1 + 3,00(0,20) = 1,600. Diperoleh <i>D</i><sub>I</sub> = 0,213 &times; 3,933 &times; 1,154 &times; 3,052 &times; 1,600 = 4,72 in (&approx;120 mm). Latihan: hitung penurunan <i>D</i><sub>I</sub> bila kadar Mo turun dari 0,20% menjadi 0%.</p>
  <h4>Batas Cakupan</h4><p>Rumus linear ASTM A255 berlaku dalam rentang baja karbon dan paduan rendah tertentu (mis. Mn &le; 1,2%; untuk Mn &gt; 1,2% diperlukan persamaan segmen kedua ASTM A255).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan efek unsur pemadu Bab 14 dengan konversi diameter aktual Grossmann Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan faktor-faktor <i>MF</i> alih-alih mengalikannya sehingga nilai <i>D</i><sub>I</sub> jauh di bawah kenyataan.</p>
  </details>
  <details>
  <summary><h3>E. Pemetaan Silang Kurva Jominy ke Diagram CCT</h3></summary>
  <p><strong>Catatan:</strong> Memanfaatkan data cepat uji Jominy untuk memvalidasi lokasi batas transformasi pada diagram CCT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengintegrasikan data laju pendinginan dan kekerasan hasil uji Jominy ke atas sumbu <i>T</i>&ndash;log <i>t</i> diagram CCT untuk memverifikasi akurasi kurva [S2][S7].</p>
  <h4>Poin bahasan</h4><p>Overlay kurva pendinginan titik <i>J</i>1, <i>J</i>4, <i>J</i>8, <i>J</i>16, dan <i>J</i>32 ke diagram CCT; pencocokan kekerasan ujung lintasan CCT dengan kekerasan terukur di posisi <i>J</i> bersangkutan; pendeteksian pergeseran hidung kurva antar-lot material.</p>
  <h4>Definisi &amp; notasi</h4><p><i>T</i>(<i>t</i>)<sub><i>Ji</i></sub>: profil pendinginan termal terukur di posisi jarak <i>J</i><sub><i>i</i></sub>; &Delta;HRC: deviasi antara kekerasan prediksi CCT dan pengukuran Jominy.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah validasi silang: (1) plot kurva termal standar Jominy pada posisi <i>J</i>4, <i>J</i>8, <i>J</i>16, dan <i>J</i>32 di atas diagram CCT, (2) baca kekerasan ujung masing-masing lintasan pada CCT, (3) bandingkan dengan kurva uji Jominy aktual; selisih &gt;4 HRC menandakan perlunya verifikasi kimia atau kalibrasi ulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bila pada posisi <i>J</i>12 diagram CCT baja 4140 memprediksi 46 HRC namun uji Jominy aktual menghasilkan 40 HRC, kemungkinan kadar C atau Cr lot tersebut berada di tepi bawah toleransi atau terdapat pengkasaran butir/dekarburisasi di permukaan Jominy. Latihan: identifikasi posisi <i>J</i> mana yang paling peka terhadap hidung transformasi perlit baja 1045.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan kebutuhan dilatometri ketika detail suhu mulai dan selesai bainit/ferit diperlukan secara presisi.</p>
  <h4>Keterkaitan</h4><p>Menutup jembatan praktis antara diagram kinetika laboratorium (Bab 16) dan kontrol kualitas industri (Bab 19).</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan struktur fasa detail (mis. proporsi bainit vs perlit) hanya dari satu angka HRC uji Jominy tanpa melihat CCT atau mikrostruktur.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Fenomena Austenite Sisa, Stabilisasi Termal, dan Transformasi Bertahap</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas perilaku austenit yang belum bertransformasi pasca-quench, mekanisme stabilisasi termal maupun mekanik, metode pengukuran kuantitatifnya, serta risiko transformasi tertunda saat servis.</p>
  <details>
  <summary><h3>A. Penyebab Termodinamik dan Kinetik Terbentuknya Austenit Sisa (Retained Austenite)</h3></summary>
  <p><strong>Catatan:</strong> Mengidentifikasi faktor kimia dan kondisi quench yang meninggalkan fraksi austenit pada suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis penyebab utama keberadaan austenit sisa (<i>RA</i>) pada baja pasca-quench dan membedakan dampak menguntungkan vs merugikannya [S1][S2].</p>
  <h4>Poin bahasan</h4><p><i>M</i><sub>f</sub> di bawah suhu ruang akibat kadar C dan pemadu tinggi; pengayaan karbon austenit selama transformasi bainit atau perlakuan <i>partitioning</i>; dampak buruk pada stabilitas dimensi bantalan dan kekerasan vs dampak baik pada efek TRIP (<i>transformation-induced plasticity</i>).</p>
  <h4>Definisi &amp; notasi</h4><p><i>RA</i> atau <i>f</i><sub>&gamma;,r</sub>: fraksi volume austenit sisa (%); <i>T</i><sub>q</sub>: suhu quench akhir; TRIP: plastisitas yang dipicu transformasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi batas risiko menggunakan Koistinen–Marburger [S5]: hitung <i>f</i><sub>&gamma;,r</sub> = exp[&minus;0,011(<i>M</i><sub>s</sub> &minus; <i>T</i><sub>q</sub>)]. Untuk baja perkakas/bantalan dengan batas desain <i>RA</i> &le; 5%, syaratnya adalah <i>M</i><sub>s</sub> &minus; <i>T</i><sub>q</sub> &ge; 272 K.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja bantalan AISI 52100 yang di-austenitisasi penuh (C larut tinggi sehingga <i>M</i><sub>s</sub> &approx; 150 &deg;C), quench hingga <i>T</i><sub>q</sub> = 20 &deg;C menyisakan <i>f</i><sub>&gamma;,r</sub> = exp[&minus;0,011(130)] = 23,9% austenit sisa! Pengaturan suhu austenitisasi lebih rendah agar sebagian karbida tidak larut menaikkan <i>M</i><sub>s</sub> sehingga menurunkan <i>RA</i>. Latihan: evaluasi target <i>RA</i> optimal untuk roda gigi karburisasi (~10&ndash;20% untuk ketangguhan permukaan).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas stabilisasi kimia lanjutan pada baja tahan karat dupleks atau austenitik murni.</p>
  <h4>Keterkaitan</h4><p>Melanjutkan implikasi <i>M</i><sub>f</sub> Bab 11 menuju mekanisme stabilisasi termal pada Subbab B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap seluruh austenit sisa pasti merugikan pada semua aplikasi tanpa mengenal manfaat efek TRIP.</p>
  </details>
  <details>
  <summary><h3>B. Stabilisasi Termal Austenit saat Quench Tertunda (Arrested Quench)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa jeda penahanan suhu di antara <i>M</i><sub>s</sub> dan <i>M</i><sub>f</sub> membuat austenit lebih sulit bertransformasi saat pendinginan dilanjutkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan mekanisme difusi karbon jangka pendek ke batas lath/dislokasi (<i>Cottrell pinning</i>) yang menyebabkan stabilisasi termal austenit [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Quench terhenti di suhu <i>T</i><sub>hold</sub> antara <i>M</i><sub>s</sub> dan suhu ruang; penuaan martensit segar dan penguncian antarmuka &gamma;/&alpha;&prime; oleh atmosfer karbon; munculnya celah suhu tambahan (&Delta;<i>T</i><sub>stab</sub>) sebelum martensit kembali terbentuk saat didinginkan lagi.</p>
  <h4>Definisi &amp; notasi</h4><p><i>T</i><sub>hold</sub>: suhu penahanan antara (&deg;C); &Delta;<i>T</i><sub>stab</sub>: tambahan undercooling yang dibutuhkan untuk memulai ulang transformasi martensit (K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur audit stabilisasi: (1) identifikasi apakah terdapat jeda waktu di udara sebelum komponen masuk media pendingin sub-nol atau temper, (2) bandingkan kurva lanjut dilatometri dengan kurva quench kontinu, (3) ukur kenaikan fraksi <i>RA</i> akibat penuaan suhu ruang sebelum kriogenik.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: komponen baja karbon tinggi yang selesai di-quench oli ke suhu ruang lalu dibiarkan 48 jam sebelum dimasukkan ke nitrogen cair mengalami stabilisasi termal; jumlah martensit tambahan yang terbentuk turun drastis dibanding komponen yang langsung di-kriogenik dalam &lt;1 jam. Latihan: sarankan waktu transfer maksimum yang aman ke proses sub-nol.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan persamaan kinetika segregasi Cottrell pada dislokasi secara mikroskopis.</p>
  <h4>Keterkaitan</h4><p>Menjadi landasan kritis untuk memahami proses <i>Quenching and Partitioning</i> (Q&amp;P) pada Subbab D.</p>
  <h4>Kesalahan umum</h4><p>Menunda pendinginan kriogenik hingga berhari-hari setelah quench utama dengan asumsi hasilnya akan identik.</p>
  </details>
  <details>
  <summary><h3>C. Metode Kuantifikasi Austenit Sisa: XRD, EBSD, dan Metode Magnetik</h3></summary>
  <p><strong>Catatan:</strong> Memilih teknik karakterisasi yang tepat untuk mengukur fraksi austenit sisa secara akurat hingga di bawah 5%.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu membandingkan prinsip, batas deteksi, dan potensi kesalahan pengukuran <i>RA</i> antara difraksi sinar-X (XRD), EBSD, dan saturasi magnetik [S2][S8].</p>
  <h4>Poin bahasan</h4><p>XRD (standar ASTM E975, perbandingan intensitas puncak FCC {111},{200},{220},{311} terhadap BCC/BCT {110},{200},{211}); EBSD (peta orientasi lokal dan resolusi submikron); saturasi magnetik (austenit paramagnetik vs martensit/ferit feromagnetik); kelemahan metalografi optik biasa untuk <i>RA</i> &lt;10%.</p>
  <h4>Definisi &amp; notasi</h4><p>ASTM E975: metode standar XRD untuk penentuan austenit sisa pada baja dengan struktur hampir acak; <i>R</i>-factor: faktor teoritis intensitas refleksi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prinsip rasio intensitas terintegrasi XRD (ASTM E975): <i>V</i><sub>&gamma;</sub> = (1/<i>n</i><sub>&gamma;</sub> &Sigma; <i>I</i><sub>&gamma;</sub>/<i>R</i><sub>&gamma;</sub>) / [(1/<i>n</i><sub>&gamma;</sub> &Sigma; <i>I</i><sub>&gamma;</sub>/<i>R</i><sub>&gamma;</sub>) + (1/<i>n</i><sub>&alpha;</sub> &Sigma; <i>I</i><sub>&alpha;</sub>/<i>R</i><sub>&alpha;</sub>)]. Preparasi wajib menggunakan pemolesan elektro (<i>electropolishing</i>) agar tegangan gerinda tidak mengubah <i>RA</i> permukaan menjadi martensit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pengukuran permukaan baja karburisasi setelah gerinda kasar hanya membaca 6% <i>RA</i> karena transformasi mekanis akibat gaya gerinda; setelah pengupasan 50 &mu;m dengan pemolesan elektro, nilai <i>RA</i> sebenarnya terbaca 18%. Latihan: jelaskan keterbatasan ASTM E975 pada baja lembaran yang memiliki tekstur kristal kuat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik difraksi neutron untuk pengukuran <i>RA</i> menembus kedalaman sentimeter.</p>
  <h4>Keterkaitan</h4><p>Menjamin validitas angka fraksi sisa sebelum evaluasi proses Q&amp;P Subbab D maupun dekomposisi temper Subbab E.</p>
  <h4>Kesalahan umum</h4><p>Mengukur <i>RA</i> pada spesimen hasil amplas kering mekanis yang memicu transformasi martensit akibat deformasi permukaan.</p>
  </details>
  <details>
  <summary><h3>D. Transformasi Bertahap dan Proses Quenching &amp; Partitioning (Q&amp;P)</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji strategi termal modern yang sengaja menahan dan menstabilkan austenit kaya karbon untuk memaksimalkan kombinasi kekuatan dan keuletan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang tahapan suhu <i>quench stop</i> (<i>T</i><sub>Q</sub>) dan <i>partitioning</i> (<i>T</i><sub>P</sub>) secara konseptual menggunakan persamaan Koistinen–Marburger dan kesetimbangan massa karbon [S2].</p>
  <h4>Poin bahasan</h4><p>Tahap 1: quench parsial ke <i>T</i><sub>Q</sub> di antara <i>M</i><sub>s</sub> dan <i>M</i><sub>f</sub> untuk membentuk fraksi martensit awal terkendali; Tahap 2: pemanasan ke suhu partisi <i>T</i><sub>P</sub> agar karbon berdifusi dari martensit lewat jenuh ke austenit (dengan Si tinggi menekan sementit); Tahap 3: pendinginan akhir ke suhu ruang mempertahankan austenit kaya karbon stabil.</p>
  <h4>Definisi &amp; notasi</h4><p><i>T</i><sub>Q</sub>: suhu pemberhentian quench (&deg;C); <i>T</i><sub>P</sub>: suhu partisi karbon (&deg;C); <i>C</i><sub>&gamma;,final</sub>: kadar karbon rata-rata austenit setelah partisi penuh (wt%).</p>
  <h4>Rumus &amp; prosedur</h4><p>Kesetimbangan massa karbon ideal (<i>full partitioning</i>, tanpa karbida): <i>f</i><sub>M1</sub>&middot;<i>C</i><sub>M1</sub> + <i>f</i><sub>&gamma;1</sub>&middot;<i>C</i><sub>&gamma;,final</sub> = <i>C</i><sub>0</sub>. Dengan asumsi praktis hampir seluruh karbon berpindah ke austenit (<i>C</i><sub>M1</sub> &approx; 0,02%), diperoleh <i>C</i><sub>&gamma;,final</sub> &approx; <i>C</i><sub>0</sub> / <i>f</i><sub>&gamma;1</sub>.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: baja Q&amp;P dengan <i>C</i><sub>0</sub> = 0,30% C dan 1,5% Si di-quench parsial hingga terbentuk 75% martensit awal dan tersisa 25% austenit (<i>f</i><sub>&gamma;1</sub> = 0,25). Pada partisi penuh ideal tanpa presipitasi karbida, karbon austenit meningkat menjadi <i>C</i><sub>&gamma;,final</sub> &approx; 0,30 / 0,25 = 1,20% C, menurunkan <i>M</i><sub>s</sub> lokal jauh di bawah suhu ruang sehingga austenit tetap stabil saat didinginkan. Latihan: hitung <i>C</i><sub>&gamma;,final</sub> jika <i>f</i><sub>&gamma;1</sub> = 0,40.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan persaingan kinetika pembentukan karbida transisi (&epsilon;-karbida) selama tahap partisi.</p>
  <h4>Keterkaitan</h4><p>Menunjukkan evolusi modern dari kurva TTT/CCT klasik menuju rekayasa mikrostruktur generasi ketiga otomotif.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan proses Q&amp;P pada baja tanpa unsur penekan sementit (mis. tanpa Si/Al) sehingga karbon habis menjadi karbida alih-alih menstabilkan austenit.</p>
  </details>
  <details>
  <summary><h3>E. Dekomposisi Austenit Sisa saat Tempering dan Risiko Perubahan Dimensi</h3></summary>
  <p><strong>Catatan:</strong> Memahami transformasi bertahap austenit sisa selama tempering (tahap II) dan strategi penstabilan komponen presisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menguraikan mekanisme penguraian austenit sisa menjadi ferit dan sementit pada rentang suhu tempering 200&ndash;320 &deg;C beserta dampaknya terhadap dimensi komponen [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Tempering Tahap II (200&ndash;320 &deg;C): dekomposisi <i>RA</i> &rarr; ferit + sementit disertai sedikit ekspansi volume; pembentukan martensit segar saat pendinginan dari temper pertama pada baja paduan tinggi (perlunya <i>double/triple tempering</i>); dampak ekspansi dimensi pada balapan bantalan presisi dan blok ukur.</p>
  <h4>Definisi &amp; notasi</h4><p><i>double tempering</i>: dua siklus pemanasan&ndash;pendinginan temper berturut-turut untuk menemper martensit segar hasil penguraian tahap pertama.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kendali dimensi komponen presisi: (1) lakukan pengukuran atau estimasi <i>RA</i> pasca-quench, (2) bila <i>RA</i> &gt; batas izin (mis. &gt;3% untuk pengukur presisi), terapkan siklus sub-nol segera lalu <i>double tempering</i>, (3) verifikasi stabilitas ukuran setelah pengujian penuaan termal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada baja perkakas D2 atau M2 yang memiliki <i>RA</i> pasca-quench 20&ndash;30%, pendinginan pertama pasca-tempering pada 540 &deg;C mengubah sebagian <i>RA</i> yang telah terkuras karbon menjadi martensit segar yang sangat getas; oleh sebab itu siklus temper kedua (dan ketiga) mutlak diperlukan. Latihan: jelaskan mengapa transformasi 1% <i>RA</i> menjadi martensit menghasilkan perubahan linier ~0,004% yang cukup merusak toleransi bantalan presisi mikrometer.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas diagram temper-time parameter Hollomon–Jaffe secara kuantitatif.</p>
  <h4>Keterkaitan</h4><p>Menjadi penghubung langsung ke praktik perlakuan panas industri lengkap pada Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Hanya melakukan satu kali tempering pada baja perkakas paduan tinggi berkadar austenit sisa besar.</p>
  </details>
</details>

<details>
<summary><h2>Bab 19: Aplikasi Industri: Austempering, Martempering, dan Pendinginan Terkendali</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan seluruh teori diagram TTT/CCT ke dalam empat operasi perlakuan panas industri utama: austempering, martempering, patenting/pendinginan terkendali, dan pencegahan retak quench.</p>
  <details>
  <summary><h3>A. Austempering: Jalur Termal, Jendela Proses, dan Struktur Bainit Bawah</h3></summary>
  <p><strong>Catatan:</strong> Merancang jalur pendinginan isotermal di atas <i>M</i><sub>s</sub> untuk menghasilkan komponen berketangguhan tinggi tanpa tempering ulang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menentukan suhu rendaman garam, waktu tahan minimum, dan syarat penampang untuk proses austempering berbasis diagram TTT [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Langkah proses: austenitisasi &rarr; quench cepat melewati hidung perlit ke rendaman garam pada <i>T</i><sub>bath</sub> sedikit di atas <i>M</i><sub>s</sub> (lazim 260&ndash;380 &deg;C) &rarr; tahan hingga melampaui garis selesai bainit (<i>t</i> &ge; <i>t</i><sub>f,B</sub>) &rarr; pendinginan udara ke suhu ruang; perbandingan ketangguhan impak baja 1080/5160 hasil austempering vs quench&ndash;temper.</p>
  <h4>Definisi &amp; notasi</h4><p><i>T</i><sub>bath</sub>: suhu rendaman garam austempering (&deg;C); <i>t</i><sub>hold</sub>: waktu penahanan isotermal di rendaman garam (menit).</p>
  <h4>Rumus &amp; prosedur</h4><p>Syarat keberhasilan pada diagram TTT: (1) laju quench awal harus menghindari hidung perlit kiri (membatasi ketebalan efektif baja karbon polos &le; 10&ndash;12 mm), (2) <i>T</i><sub>bath</sub> &gt; <i>M</i><sub>s</sub> + (20&ndash;40) &deg;C, (3) <i>t</i><sub>hold</sub> &ge; <i>t</i><sub>f,bainit</sub> agar tidak tersisa austenit yang berubah menjadi martensit getas saat pendinginan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: bilah pegas baja AISI 1080 (<i>M</i><sub>s</sub> &approx; 178 &deg;C) di-austemper pada 300 &deg;C selama 30 menit menghasilkan bainit bawah 48&ndash;52 HRC dengan ketangguhan impak jauh lebih tinggi dan distorsi jauh lebih rendah daripada martensit temper kekerasan setara. Latihan: prediksi kerusakan mikrostruktur bila waktu tahan dipotong terlalu singkat menjadi 5 menit (sebelum garis selesai bainit).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas austempering besi cor nodular (ADI / <i>austempered ductile iron</i>) yang memiliki kadar karbon matriks berbeda.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan secara langsung kinetika bainit Bab 9 dan diagram TTT Bab 6 ke lantai produksi.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan austempering pada poros baja karbon polos berdiameter 50 mm sehingga inti berubah menjadi perlit lunak saat menuju rendaman garam.</p>
  </details>
  <details>
  <summary><h3>B. Martempering (Marquenching) untuk Meminimalkan Distorsi dan Retak Quench</h3></summary>
  <p><strong>Catatan:</strong> Menyamakan suhu inti dan permukaan tepat di atas <i>M</i><sub>s</sub> agar transformasi martensit terjadi hampir serentak di seluruh penampang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu merancang prosedur martempering menggunakan diagram TTT/CCT serta membedakannya secara tegas dari austempering [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Langkah proses: austenitisasi &rarr; quench ke garam/oli panas tepat di atas <i>M</i><sub>s</sub> (<i>T</i><sub>eq</sub>) &rarr; tahan hanya sampai suhu permukaan = suhu inti (<i>sebelum</i> kurva mulai bainit!) &rarr; pendinginan udara lambat melewati <i>M</i><sub>s</sub>&ndash;<i>M</i><sub>f</sub> &rarr; wajib dilanjutkan <i>tempering</i>!</p>
  <h4>Definisi &amp; notasi</h4><p><i>t</i><sub>eq</sub>: waktu pemerataan suhu komponen; syarat wajib <i>t</i><sub>eq</sub> &lt; <i>t</i><sub>s,B</sub> (waktu mulai transformasi bainit pada <i>T</i><sub>eq</sub>).</p>
  <h4>Rumus &amp; prosedur</h4><p>Perbandingan jendela waktu: pada austempering <i>t</i><sub>hold</sub> &ge; <i>t</i><sub>f,B</sub> (produk = bainit, tanpa temper wajib), sedangkan pada martempering <i>t</i><sub>eq</sub> &lt; <i>t</i><sub>s,B</sub> (produk = martensit seragam, wajib temper). Periksa waktu konduksi termal perkiraan agar inti mencapai suhu garam tanpa memotong garis mulai bainit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: roda gigi presisi baja AISI 4140 (<i>M</i><sub>s</sub> &approx; 328 &deg;C) di-martemper di rendaman oli panas/garam 350 &deg;C selama 3 menit hingga suhu seragam, lalu didinginkan udara ke suhu ruang membentuk martensit dengan tegangan sisa minimal, kemudian segera ditemper di 450 &deg;C. Latihan: sebutkan dua konsekuensi bila komponen martempering lupa ditemper.</p>
  <h4>Batas Cakupan</h4><p>Tidak merinci formulasi tegangan sisa termo-elasto-plastik tiga dimensi menggunakan perangkat lunak FEM.</p>
  <h4>Keterkaitan</h4><p>Menegaskan pembedaan operasional kritis terhadap austempering pada Subbab A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan produk akhir martempering (martensit wajib temper) dengan austempering (bainit bawah siap pakai).</p>
  </details>
  <details>
  <summary><h3>C. Patenting Kawat dan Pendinginan Terkendali Batang Baja Perlit Halus</h3></summary>
  <p><strong>Catatan:</strong> Mengendalikan transformasi kontinu dan isotermal untuk menghasilkan perlit berjarak lamela ultra-halus berkekuatan tarik tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menggunakan diagram TTT/CCT untuk menetapkan jendela suhu dan laju pendinginan optimal pada proses patenting kawat serta pendinginan terkendali rel/batang (<i>Stelmor</i>) [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Patenting kawat baja eutektoid (0,75&ndash;0,85% C) pada suhu hidung perlit (~520&ndash;550 &deg;C) menghasilkan perlit sangat halus yang tahan penarikan dingin (<i>cold drawing</i>) hingga &sigma;<sub>u</sub> &gt; 2.000 MPa; pendinginan udara paksa konveyor Stelmor untuk batang kawat tanpa membentuk bainit/martensit lokal.</p>
  <h4>Definisi &amp; notasi</h4><p><i>S</i><sub>0</sub>: jarak antar-lamela perlit (nm); proses Stelmor: sistem pendinginan konveyor udara terkendali pasca-penggilingan panas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur kontrol laju pendinginan: (1) pastikan kurva pendinginan melewati rentang 550&ndash;500 &deg;C secepat mungkin tanpa memotong batas bawah bainit/<i>M</i><sub>s</sub>, (2) tahan/lambatkan di dekat hidung agar seluruh austenit berubah menjadi perlit halus seragam, (3) hindari segregasi lokal yang dapat memicu martensit getas di tengah kawat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kawat jembatan gantung (0,82% C) yang di-patent di rendaman timbal/garam 530 &deg;C membentuk perlit berjarak lamela ~80&ndash;100 nm berkekuatan awal ~1.250 MPa yang sanggup ditarik dingin hingga &gt;1.800 MPa tanpa putus. Latihan: jelaskan mengapa kemunculan 2% martensit di pusat kawat akan menyebabkan kegagalan patah saat proses penarikan dingin.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kimia pelapisan seng atau galvanisasi kawat jembatan.</p>
  <h4>Keterkaitan</h4><p>Mengaplikasikan hubungan laju pendinginan dan jarak lamela perlit dari Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mendinginkan kawat eutektoid terlalu lambat (~700 &deg;C) sehingga menghasilkan perlit kasar lunak dengan keuletan penarikan terbatas.</p>
  </details>
  <details>
  <summary><h3>D. Pencegahan Retak Quench dan Pengendalian Distorsi Geometri</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gradien waktu transformasi antar-permukaan dan inti dengan mekanisme tegangan tarik retak quench.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menganalisis akar penyebab retak quench menggunakan konsep tumpang tindih ekspansi martensit dan profil suhu CCT serta menyusun langkah pencegahannya [S3][S8].</p>
  <h4>Poin bahasan</h4><p>Ekspansi volume ~4% saat FCC &rarr; BCT di bawah <i>M</i><sub>s</sub>; perbedaan waktu transformasi antara sudut tajam/permukaan tipis dan inti tebal; peran konsentrasi tegangan (<i>notch</i>, lubang, alur pasak); strategi desain (radius fillet, simetri, pemilihan media lebih lunak, <i>martempering</i>, dan temper segera).</p>
  <h4>Definisi &amp; notasi</h4><p>&Delta;<i>V</i>/<i>V</i><sub>0</sub>: ekspansi volumetrik transformasi (&approx;3&ndash;4%); <i>K</i><sub>t</sub>: faktor konsentrasi tegangan geometris.</p>
  <h4>Rumus &amp; prosedur</h4><p>Daftar periksa pencegahan retak quench: (1) pastikan radius fillet &ge; 1,5&ndash;3 mm dan hindari sudut dalam 90&deg;, (2) pilih baja ber-<i>D</i><sub>I</sub> lebih tinggi agar dapat menggunakan oli atau gas alih-alih air, (3) hentikan pendinginan sebelum dingin total dan langsung lakukan <i>tempering</i> segera (<i>zero delay</i> ke tungku temper), (4) pertimbangkan martempering untuk komponen rumit.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: poros bertingkat AISI 4140 dengan perubahan diameter tajam &Oslash;25 mm ke &Oslash;60 mm retak di bahu poros saat di-quench air; penggantian media ke oli panas beragitasi plus penambahan radius fillet 3 mm menghilangkan retak sepenuhnya karena laju pendinginan inti tetap memenuhi CCT 4140 tanpa memicu tegangan puncak berlebih. Latihan: urutkan risiko retak dari tertinggi ke terendah antara 1045 quench air, 4140 quench oli, dan 4340 quench gas.</p>
  <h4>Batas Cakupan</h4><p>Tidak menurunkan perhitungan mekanika patahan linear-elastik untuk perambatan retak quench.</p>
  <h4>Keterkaitan</h4><p>Menjadi rangkuman keselamatan desain sebelum audit kegagalan komprehensif pada Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyimpan komponen hasil quench air pada suhu ruang semalaman sebelum memasukkannya ke tungku tempering.</p>
  </details>
  <details>
  <summary><h3>E. Desain Jadwal Perlakuan Panas Terpadu dari Gambar Teknik hingga Kontrol Mutu</h3></summary>
  <p><strong>Catatan:</strong> Menyintesis seluruh alur rekayasa dari spesifikasi gambar kerja komponen menjadi instruksi proses produksi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menyusun satu paket jadwal perlakuan panas lengkap (pemilihan baja, <i>T</i><sub>&gamma;</sub>, waktu tahan, media <i>H</i>, target fasa, temper, dan uji penerimaan) berbasis diagram CCT dan Jominy [S7][S8].</p>
  <h4>Poin bahasan</h4><p>Input gambar teknik (geometri, toleransi, target HRC/kekuatan, kedalaman pengerasan); pemilihan grade baja &amp; pita H-band; penetapan <i>T</i><sub>&gamma;</sub> berbasis <i>A</i><sub>c3</sub> + 30&ndash;50 &deg;C; pemilihan media quench (<i>H</i>) &amp; jalur martemper/quench-temper; definisi rencana inspeksi (kekerasan permukaan, inti, metalografi, NDT retak).</p>
  <h4>Definisi &amp; notasi</h4><p>SOP HT: <i>Standard Operating Procedure Heat Treatment</i>; NDT: pengujian tak merusak (<i>magnetic particle inspection</i> / MPI untuk deteksi retak quench).</p>
  <h4>Rumus &amp; prosedur</h4><p>Alur keputusan 6 langkah: (1) baca target sifat dan ukuran kritis komponen, (2) tentukan <i>t</i><sub>8/5</sub> media aman, (3) pilih baja yang memenuhi margin CCT/Jominy, (4) hitung <i>A</i><sub>c3</sub> dan <i>M</i><sub>s</sub> untuk menetapkan <i>T</i><sub>&gamma;</sub> dan suhu henti quench, (5) tetapkan suhu&ndash;waktu temper, (6) tetapkan rencana uji verifikasi lot produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: untuk poros penggerak &Oslash;50 mm dengan target 40&ndash;44 HRC merata hingga inti, paket SOP memilih AISI 4140H, austenitisasi 845 &deg;C (tahan 60 menit), quench oli beragitasi (<i>H</i> &approx; 0,50 in<sup>&minus;1</sup>), langsung temper di 480 &deg;C (tahan 2 jam), lalu inspeksi kekerasan potongan sampel dan MPI 100% pada alur pasak. Latihan: adaptasikan jadwal ini apabila diameter poros meningkat menjadi &Oslash;100 mm.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup sertifikasi proses dirgantara spesifik Nadcap atau desain tungku kontinu.</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh Bab 11–18 menjadi keluaran rekayasa operasional siap pakai sebelum Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menerbitkan gambar teknik bertuliskan 'quench and temper 42 HRC' tanpa menentukan apakah nilai tersebut berlaku di permukaan atau di inti penampang.</p>
  </details>
</details>

<details>
<summary><h2>Bab 20: Sintesis, Kesalahan Tafsir Lazim, dan Audit Perancangan Perlakuan Panas</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini merangkum peta keterpaduan kinetika TTT/CCT dari termodinamika hingga aplikasi industri, mengaudit kesalahan tafsir paling sering terjadi, serta menyediakan daftar periksa audit mandiri sebelum spesifikasi produksi disahkan.</p>
  <details>
  <summary><h3>A. Peta Keterpaduan Menyeluruh: Dari Gaya Penggerak Termodinamika ke Struktur Akhir</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kembali benang merah fisika dari Bab 1 sampai Bab 19 ke dalam satu kerangka sebab&ndash;akibat terpadu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menghubungkan secara runtut hubungan antara komposisi kimia, undercooling (&Delta;<i>T</i>), difusi, kurva TTT/CCT, kemampuan keras Jominy, dan pilihan perlakuan panas industri [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Rantai kausalitas: Kimia &amp; ukuran butir &rarr; Energi bebas (&Delta;<i>G</i><sub>v</sub>) &amp; suhu kritis (<i>A</i><sub>e3</sub>, <i>M</i><sub>s</sub>) &rarr; Laju nukleasi/pertumbuhan (JMAK) &rarr; Posisi hidung TTT/CCT &rarr; Persaingan dengan profil pendinginan <i>t</i><sub>8/5</sub> media (<i>H</i>, Bi) &rarr; Proporsi fasa akhir (F/P/B/M/RA) &rarr; Sifat mekanik &amp; risiko distorsi.</p>
  <h4>Definisi &amp; notasi</h4><p>Peta kausalitas kinetika: diagram alir integrasi variabel masukan (kimia, geometri, media) terhadap keluaran mikrostruktur dan kinerja.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur analisis balik (<i>reverse engineering</i>): saat menemukan sifat mekanik tidak tercapai, telusuri rantai dari kanan ke kiri&mdash;verifikasi kekerasan dan mikrostruktur &rarr; cek laju pendinginan riil tangki (<i>H</i>) &rarr; cek ukuran butir &amp; suhu tungku (<i>T</i><sub>&gamma;</sub>) &rarr; cek komposisi kimia aktual heat.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: kasus poros baja 4140 yang hanya mencapai 32 HRC di permukaan ditelusuri secara sistematis dan ternyata disebabkan bukan oleh salah pemilihan baja, melainkan oleh selimut uap akibat suhu oli yang naik ke 95 &deg;C disertai kegagalan pompa agitasi. Latihan: susun pohon akar masalah serupa untuk kasus munculnya austenit sisa berlebih pada bantalan.</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan pemodelan probabilistik Monte Carlo atau kembaran digital tungku penuh.</p>
  <h4>Keterkaitan</h4><p>Menyintesiskan seluruh konsep Bab 1–19 dalam satu kerangka diagnostik terpadu.</p>
  <h4>Kesalahan umum</h4><p>Memisahkan pengetahuan diagram fasa, TTT/CCT, dan uji Jominy sebagai topik terisolasi tanpa melihat hubungan sebab&ndash;akibatnya.</p>
  </details>
  <details>
  <summary><h3>B. Sepuluh Kesalahan Tafsir Paling Lazim pada Diagram TTT dan CCT</h3></summary>
  <p><strong>Catatan:</strong> Mengkonsolidasikan miskonsepsi klasik agar insinyur mampu mendeteksi kesalahan desain sejak tahap peninjauan dokumen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mengidentifikasi dan mengoreksi sepuluh kesalahan tafsir umum diagram TTT/CCT beserta alasan fisis dan koreksi yang benar [S1][S3][S8].</p>
  <h4>Poin bahasan</h4><p>Mencampur TTT dan CCT; memakai Fe–Fe<sub>3</sub>C untuk quench; salah mengira garis <i>M</i><sub>s</sub> bergantung pada laju pendinginan; mengabaikan <i>RA</i> saat <i>M</i><sub>f</sub> &lt; 20 &deg;C; salah satuan in<sup>&minus;1</sup> vs m<sup>&minus;1</sup> pada <i>H</i>; menganggap faktor pemadu aditif bukan perkalian; menunda temper pasca-quench; melewatkan <i>double tempering</i> baja paduan tinggi; menyamakan martempering dan austempering; memakai nilai <i>t</i><sub>8/5</sub> permukaan untuk inti poros tebal.</p>
  <h4>Definisi &amp; notasi</h4><p>Daftar kesalahan kritis (<i>anti-patterns</i>): katalog kesalahan tafsir beserta indikator deteksi dini.</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan setiap butir sebagai filter peninjauan (<i>red-flag checklist</i>) saat memeriksa laporan laboratorium atau proposal proses perlakuan panas dari pemasok eksternal.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: seorang insinyur membaca waktu mulai perlit pada diagram TTT (0,9 s) untuk memutuskan apakah baja boleh di-quench oli; koreksi wajib menunjukkan bahwa untuk pendinginan kontinu digunakan diagram CCT (~2,0 s) dan wajib dibandingkan terhadap <i>t</i><sub>8/5</sub> inti penampang. Latihan: pilih tiga kesalahan paling berbahaya untuk komponen keselamatan otomotif dan tuliskan dampak kegagalannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengulas kesalahan operasional instrumentasi seperti kalibrasi beban mesin Rockwell C.</p>
  <h4>Keterkaitan</h4><p>Mengonsolidasikan peringatan <i>Kesalahan umum</i> dari seluruh Bab 1–19.</p>
  <h4>Kesalahan umum</h4><p>Menghafalkan daftar kesalahan tanpa memahami mekanisme termodinamika atau kinetika di balik setiap koreksi.</p>
  </details>
  <details>
  <summary><h3>C. Studi Kasus Diagnostik: Audit Kegagalan Komponen Berbasis Bukti Diagram</h3></summary>
  <p><strong>Catatan:</strong> Melatih kemampuan forensik metalurgi dengan menyandingkan bukti fraktografi/metalografi terhadap diagram CCT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu mendiagnosis akar penyebab kegagalan perlakuan panas nyata dengan membandingkan mikrostruktur teramati terhadap diagram CCT dan komposisi aktual [S2][S8].</p>
  <h4>Poin bahasan</h4><p>Rekonstruksi laju pendinginan aktual dari ukuran koloni perlit/kehadiran ferit batas butir; membedakan kegagalan akibat <i>under-heating</i> (ferit sisa tak larut), <i>slack quenching</i> (perlit/bainit di tengah martensit), dan <i>over-heating</i> (butir kasar, retak intergranular); validasi dengan uji kekerasan mikro melintang.</p>
  <h4>Definisi &amp; notasi</h4><p><i>slack quenching</i>: pendinginan tidak cukup cepat sehingga membentuk fasa lunak non-martensitik; <i>over-heating</i>: austenitisasi berlebih yang mengkasarkan butir.</p>
  <h4>Rumus &amp; prosedur</h4><p>Langkah diagnostik 5 tahap: (1) dokumentasikan geometri patahan dan lokasi awal retak, (2) uji komposisi kimia aktual (OES), (3) amati metalografi di permukaan vs inti, (4) petakan fasa teramati ke posisi <i>t</i><sub>8/5</sub> pada CCT, (5) rumuskan tindakan korektif proses dan verifikasi dengan uji replika.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: sebuah poros spline 4140 patah lelah dini; pemeriksaan melintang menunjukkan kekerasan permukaan 52 HRC (martensit temper) tetapi inti hanya 29 HRC (campuran ferit&ndash;perlit&ndash;bainit). Audit mengungkap suhu austenitisasi hanya 765 &deg;C (di bawah <i>A</i><sub>c3</sub> = 798 &deg;C) sehingga ferit proeutektoid tidak pernah larut sempurna. Latihan: rancang tindakan korektif suhu dan waktu tahan tungku untuk kasus tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis fraktografi mikroskop elektron pemindai (SEM) untuk striasi kelelahan secara detail.</p>
  <h4>Keterkaitan</h4><p>Menerapkan secara langsung rumus <i>A</i><sub>c3</sub> Bab 11, CCT Bab 13, dan audit eksperimental Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan mutu bahan baku pabrik baja sebelum memeriksa catatan suhu aktual tungku dan laju pendinginan tangki.</p>
  </details>
  <details>
  <summary><h3>D. Integrasi Simulasi Komputasi Modern (CALPHAD dan FEM) dengan Data Klasik</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana teknik pemodelan komputasi modern melengkapi&mdash;bukan menggantikan&mdash;pemahaman fisik diagram TTT/CCT.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menilai kapan prediksi perangkat lunak komputasi (Thermo-Calc, JMatPro, FEM quench) cukup andal dan kapan validasi eksperimental dilatometri tetap wajib [S1][S2].</p>
  <h4>Poin bahasan</h4><p>Peran CALPHAD dalam menghitung <i>A</i><sub>e3</sub>, <i>A</i><sub>e1</sub>, dan gaya penggerak termodinamika paduan multikomponen; konversi otomatis TTT/CCT berbasis model JMAK/Kirkaldy; keterbatasan model terhadap segregasi dendritik nyata, variasi ukuran butir lokal, dan kontaminasi permukaan media quench.</p>
  <h4>Definisi &amp; notasi</h4><p>CALPHAD: <i>Calculation of Phase Diagrams</i>; model Kirkaldy: model kinetika transformasi fasa semi-empiris baja paduan.</p>
  <h4>Rumus &amp; prosedur</h4><p>Aturan verifikasi model komputasi: (1) masukkan komposisi kimia aktual lengkap termasuk unsur residu (Cu, Sn, P, S, N), (2) masukkan ukuran butir ASTM <i>G</i> terukur, (3) validasi titik <i>A</i><sub>c1</sub>, <i>A</i><sub>c3</sub>, <i>M</i><sub>s</sub>, dan minimal 2 laju <i>t</i><sub>8/5</sub> menggunakan dilatometri atau uji Jominy sebelum rilis produksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: perangkat lunak memprediksi waktu mulai perlit baja paduan baru di 18 s, namun uji dilatometri menunjukkan 9 s akibat segregasi Mn mikro lokal dan ukuran butir lebih halus dari input standar; koreksi input <i>G</i> dari 6 ke 8 menyelaraskan kembali prediksi ke 10 s. Latihan: identifikasi parameter input komputasi yang paling sensitif pada baja paduan tinggi.</p>
  <h4>Batas Cakupan</h4><p>Tidak mengajarkan pengoperasian antarmuka maupun penulisan skrip perangkat lunak komersial spesifik.</p>
  <h4>Keterkaitan</h4><p>Menempatkan literatur klasik Porter/Bhadeshia/Krauss [S1][S2][S8] sebagai jangkar validasi bagi rekayasa digital modern.</p>
  <h4>Kesalahan umum</h4><p>Menerima mentah-mentah keluaran grafik perangkat lunak sebagai pengganti uji kualifikasi material komponen kritis.</p>
  </details>
  <details>
  <summary><h3>E. Daftar Periksa Audit Akhir Perancangan Perlakuan Panas (Siap Produksi)</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan instrumen evaluasi akhir yang ringkas dan dapat diaudit sebelum cetak biru atau jadwal produksi disahkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mampu menjalankan audit menyeluruh 10 titik pada rancangan perlakuan panas berbasis diagram TTT/CCT guna menjamin konsistensi teknis, keselamatan, dan keterlacakan sumber [S7][S8].</p>
  <h4>Poin bahasan</h4><p>Kelengkapan identitas grade baja &amp; pita H-band; validitas <i>A</i><sub>c3</sub>/<i>T</i><sub>&gamma;</sub>; margin kemampuan keras <i>t</i><sub>8/5,crit</sub> &ge; <i>t</i><sub>8/5,part</sub>; kesesuaian nilai <i>H</i> dan agitasi tangki; prediksi <i>M</i><sub>s</sub> dan batas <i>RA</i>; kejelasan strategi austemper/martemper/tempering segera; syarat inspeksi kekerasan &amp; NDT; dokumentasi standar rujukan dan riwayat lot.</p>
  <h4>Definisi &amp; notasi</h4><p>Audit siap produksi (<i>release gate</i>): verifikasi terdokumentasi bahwa seluruh parameter termal, metalurgi, dan mutu saling konsisten.</p>
  <h4>Rumus &amp; prosedur</h4><p>Prosedur tanda tangan rilis: beri nilai Lulus/Perlu Revisi pada masing-masing 10 butir daftar periksa; setiap butir bernilai Perlu Revisi pada komponen kritis wajib diselesaikan dengan bukti hitungan atau data uji (Jominy/dilatometri) sebelum produksi massal dimulai.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: pada audit poros transmisi 4140H &Oslash;50 mm, sembilan butir lulus tetapi butir ke-6 (delay ke tungku temper) berstatus perlu revisi karena prosedur lama memperbolehkan antrean 12 jam di lantai bengkel; revisi menetapkan batas antrean maksimum 2 jam untuk mengeliminasi risiko retak tunda. Latihan: gunakan daftar periksa ini untuk mengaudit satu lembar instruksi perlakuan panas di lingkungan kerja Anda.</p>
  <h4>Batas Cakupan</h4><p>Tidak menggantikan persyaratan manajemen mutu organisasi formal (mis. IATF 16949 atau AS9100).</p>
  <h4>Keterkaitan</h4><p>Menutup seluruh rangkaian 20 bab Buku 26 dan menjadi rujukan praktis yang langsung operasional.</p>
  <h4>Kesalahan umum</h4><p>Meloloskan dokumen proses produksi hanya karena target kekerasan akhir tercantum tanpa memeriksa margin kemampuan keras dan batas risiko retak.</p>
  </details>
</details>

<h1>Pasak, Alur Pasak, Splines, dan Sambungan Interferensi</h1>

<h2>Daftar Bab Buku 05</h2>

<p><strong>Batas Cakupan:</strong> Pasak paralel (DIN 6885-1 &amp; ASME B17.1), pasak tirus (termasuk varian berkepala <em>gib-head</em>), pasak Woodruff, pasak khusus, dan pin pengaman (<em>shear pin</em>); alur pasak dan faktor konsentrasi tegangannya; <em>splines</em> lurus (DIN ISO 14) dan <em>splines</em> involute pengantar (DIN 5480 / ISO 4156); interferensi <em>press-fit</em> dan <em>shrink-fit</em> (teori silinder dinding tebal Lam&eacute;, tekanan kontak, kapasitas torsi, pemeriksaan luluh, efek sentrifugal dan termal, serta suaian ISO 286); aplikasi dudukan bantalan gelinding dan pengurangan celah radial internal (RIC); serta cincin penahan (DIN 471/472) dan kerah penahan. TIDAK membahas perancangan poros bertingkat penuh (milik Buku 04), kopling dan rem (milik Buku 06), perhitungan umur bantalan gelinding (milik Buku 07&ndash;08), kekuatan gigi roda gigi (milik Buku 09&ndash;10), maupun definisi dan simbol GD&amp;T lengkap (milik Buku 18).</p>

<details>
<summary><h2>Bab 1: Fungsi Mekanis Pasak, Pin, dan Sambungan Poros-Hub</h2></summary>
<p><strong>Catatan:</strong> Menetapkan kerangka dasar pemilihan metode pengikatan elemen pemindah daya (roda gigi, puli, kopling) terhadap poros sebelum analisis dimensi dilakukan.</p>
  <details>
  <summary><h3>A. Peran Sambungan Poros-Hub dalam Transmisi Torsi dan Pemosisian Aksial</h3></summary>
<p><strong>Catatan:</strong> Memisahkan fungsi transmisi torsi dari fungsi penguncian aksial di antarmuka.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengidentifikasi gaya tangensial, momen puntir, dan kebutuhan penahan aksial pada setiap komponen.</p>
<h4>Poin bahasan</h4>
<p>Gaya antarmuka poros-hub; pemisahan fungsi pengikatan torsi vs aksial; skema aliran beban dari poros ke hub.</p>
<h4>Definisi &amp; notasi</h4>
<p>Torsi T (N&middot;m) menimbulkan gaya tangensial F = 2T/d (N) pada permukaan poros berdiameter d (mm); gaya aksial F<sub>a</sub> (N) harus ditahan secara terpisah oleh bahu, circlip, atau suaian sesak.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung torsi nominal T = 9.549,3&middot;P/n dengan P dalam kW dan n dalam rpm. 2) Tentukan gaya tangensial F = 2.000&middot;T/d (N) bila d dalam mm. 3) Identifikasi apakah hub menerima gaya aksial (misal roda gigi heliks) atau hanya torsi murni.</p>
<h4>Contoh &amp; latihan</h4>
<p>Motor 15 kW pada 1.450 rpm menggerakkan puli di poros &Oslash;40 mm. Torsi T = 9.549,3&times;15/1.450 = 98,79 N&middot;m. Gaya tangensial di antarmuka poros-hub F = 2.000&times;98,79/40 = 4.940 N. Latihan: Hitung F jika diameter dudukan hub dinaikkan ke &Oslash;50 mm pada daya dan putaran sama.</p>
<h4>Batas Cakupan</h4>
<p>Fokus di antarmuka; analisis kekuatan poros penuh dibahas di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Mengawali Buku 05; ke Subbab 1.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Mott, Vavrek, &amp; Wang (2018), Ed. 6, Bab 11 &sect;11-1.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pasak paralel mampu menahan gaya aksial besar tanpa bahu poros atau cincin penahan.</p>
  </details>

  <details>
  <summary><h3>B. Klasifikasi Sambungan Tak-Permanen: Pasak, Pin, Splines, dan Interferensi</h3></summary>
<p><strong>Catatan:</strong> Memetakan empat keluarga utama ikatan berdasar mekanisme pemindahan bebannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengklasifikasikan ikatan tipe bentuk (form-fit) versus tipe gesek (friction-fit) beserta konsekuensi bongkar-pasangnya.</p>
<h4>Poin bahasan</h4>
<p>Sambungan form-fit (pasak paralel, pasak Woodruff, splines, pin); ikatan friction-fit (press-fit, shrink-fit, pasak sadel); ikatan hibrida (pasak tirus).</p>
<h4>Definisi &amp; notasi</h4>
<p>Form-fit memindahkan torsi lewat kontak tumpu-geser elemen sisipan atau gigi; friction-fit memindahkan torsi lewat tekanan normal antarmuka p (MPa) dan koefisien gesek &mu;.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Petakan apakah aplikasi menuntut pembongkaran berkala. 2) Pilih form-fit bila celah perakitan longgar dibutuhkan. 3) Pilih friction-fit bila bebas backlash dan beban bolak-balik tinggi menjadi syarat utama.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pompa sentrifugal dengan impeler berkecepatan 2.900 rpm, pilih shrink-fit (friction-fit) atau pasak paralel bersuaian ketat alih-alih pasak tirus agar tidak timbul ketakimbangan massa (unbalance) akibat eksentrisitas baji. Latihan: Kelompokkan splines involute dan taper pin ke dalam kategori form-fit atau hibrida.</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi tingkat pengantar; kopling fleksibel antarporos diserahkan ke Buku 06.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 1.A; ke Subbab 1.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10&ndash;10.12; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Memakai ikatan press-fit permanen pada puli yang harus sering diganti saat perawatan rutin.</p>
  </details>

  <details>
  <summary><h3>C. Kriteria Pemilihan Berdasarkan Magnitudo Torsi, Beban Kejut, dan Frekuensi Perawatan</h3></summary>
<p><strong>Catatan:</strong> Menetapkan matriks keputusan teknik awal sebelum menghitung dimensi detail sambungan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih keluarga ikatan yang tepat dari kombinasi faktor kejut K<sub>a</sub>, torsi puncak, dan siklus bongkar-pasang.</p>
<h4>Poin bahasan</h4>
<p>Batas torsi ekonomis pasak tunggal vs ganda vs splines; sensitivitas kejut &amp; pembalikan arah; aksesibilitas alat perakitan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Torsi desain T<sub>d</sub> = K<sub>a</sub>&middot;T<sub>nom</sub>, dengan faktor beban kejut K<sub>a</sub> = 1,0 (halus), 1,25&ndash;1,5 (kejut ringan), dan 1,75&ndash;2,5 (kejut berat/bolak-balik).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Kalikan torsi nominal dengan K<sub>a</sub>. 2) Evaluasi arah torsi (searah vs bolak-balik). 3) Jika T<sub>d</sub> melampaui kapasitas pasak tunggal L &le; 1,5d atau ada pembalikan tajam, pertimbangkan splines atau shrink-fit.</p>
<h4>Contoh &amp; latihan</h4>
<p>Konveyor batu bara 22 kW pada 960 rpm mengalami kejut sedang (K<sub>a</sub> = 1,5). T<sub>nom</sub> = 9.549,3&times;22/960 = 218,8 N&middot;m, hingga T<sub>d</sub> = 1,5&times;218,8 = 328,2 N&middot;m. Latihan: Tentukan T<sub>d</sub> untuk mesin press eksentrik dengan K<sub>a</sub> = 2,25 pada T<sub>nom</sub> = 400 N&middot;m.</p>
<h4>Batas Cakupan</h4>
<p>Kriteria penyaringan awal; analisis tegangan detail tiap jenis dibahas di Bab 3, 9, dan 11.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 1.B; ke Subbab 1.D. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-1&ndash;11-4; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Merancang pasak hanya berdasar torsi rata-rata motor tanpa memasukkan faktor kejut beban kerja.</p>
  </details>

  <details>
  <summary><h3>D. Konsep Pasak sebagai Sekering Mekanis (Mechanical Fuse)</h3></summary>
<p><strong>Catatan:</strong> Merancang elemen pengikat yang sengaja dikorbankan lebih dulu saat terjadi beban lebih ekstrem guna melindungi poros dan roda gigi mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan rasio faktor aman antara pasak (n<sub>pasak</sub>) dan poros/hub (n<sub>poros</sub>) agar kegagalan terlokalisasi pada pasak.</p>
<h4>Poin bahasan</h4>
<p>Filosofi weak-link design; pemilihan material pasak lebih lunak daripada poros; batas torsi putus darurat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Syarat sekering mekanis: n<sub>pasak</sub> &lt; n<sub>poros</sub> dan S<sub>y,pasak</sub> &le; 0,7&middot;S<sub>y,poros</sub> hingga pasak putus geser sebelum poros terpuntir plastis atau gigi roda gigi patah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan torsi macet maksimum yang masih aman bagi poros. 2) Pilih material pasak baja karbon rendah (misal AISI 1018, S<sub>y</sub> = 370 MPa) di poros AISI 1045 (S<sub>y</sub> = 530 MPa). 3) Pastikan faktor aman pasak berada di rentang 1,5&ndash;2,0 pada beban normal.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros AISI 1045 dirancang aman hingga torsi 900 N&middot;m. Pasak AISI 1018 dirancang punya kapasitas geser batas 620 N&middot;m pada beban normal 300 N&middot;m (n<sub>pasak</sub> = 2,07). Saat terjadi kemacetan 700 N&middot;m, pasak tergeser putus dan poros selamat. Latihan: Mengapa pasak dari baja perkakas keras (S<sub>y</sub> = 1.200 MPa) merusak fungsi sekering mekanis?</p>
<h4>Batas Cakupan</h4>
<p>Konsep umum sekering torsi; perhitungan detail shear pin dibahas di Bab 8.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 1.C; ke Subbab 1.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memperbesar faktor aman pasak hingga n = 6 dengan baja paduan keras hingga saat macet justru poros yang patah.</p>
  </details>

  <details>
  <summary><h3>E. Batas Cakupan Desain Sambungan terhadap Poros, Bantalan, dan Gambar Kerja</h3></summary>
<p><strong>Catatan:</strong> Mengulas pembagian tanggung jawab teknis antara Buku 05 dan buku-buku tetangga dalam rumpun Elemen Mesin.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengintegrasikan data antarmuka poros-hub dari Buku 04, 07, dan 09 tanpa tumpang tindih perhitungan.</p>
<h4>Poin bahasan</h4>
<p>Antarmuka ke Buku 04 (kekuatan lelah poros utuh); ke Buku 07 (bantalan gelinding); ke Buku 09 (roda gigi); ke Buku 18 (GD&amp;T).</p>
<h4>Definisi &amp; notasi</h4>
<p>Desain ikatan membutuhkan input diameter nominal d (mm), torsi puncak T<sub>maks</sub> (N&middot;m), panjang hub L<sub>hub</sub> (mm), dan kelas kekasaran R<sub>a</sub> (&mu;m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil d dan T<sub>maks</sub> dari analisis poros (Buku 04). 2) Tentukan panjang dan jenis ikatan (Buku 05). 3) Kembalikan nilai K<sub>t</sub> alur pasak atau tekanan kontak hub ke verifikasi lelah poros.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah roda gigi berdiameter hub 70 mm dipasang di poros &Oslash;40 mm dengan panjang hub 50 mm. Buku 05 menetapkan pasak 12&times;8 mm sepanjang 40 mm serta mengembalikan K<sub>t</sub> = 2,14 dan jarak bebas bahu minimal d/10 = 4 mm ke gambar poros. Latihan: Sebutkan 3 parameter yang harus diserahkan dari Buku 05 ke gambar kerja poros.</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 1; pembatasan cakupan buku.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 1.D; ke Bab 2. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6&ndash;7-8; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-1.</p>
<h4>Kesalahan umum</h4>
<p>Merancang panjang pasak melebihi panjang hub roda gigi karena tidak berkoordinasi dengan geometri komponen.</p>
  </details>
</details>

<details>
<summary><h2>Bab 2: Pasak Paralel (Flat &amp; Square Keys) Tipe A, B, dan C (DIN 6885-1 &amp; ASME B17.1)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan standar dimensi, bentuk ujung, material, serta penguncian aksial pendamping untuk pasak paralel metrik dan inci.</p>
  <details>
  <summary><h3>A. Geometri Penampang Pasak Persegi dan Persegi Panjang serta Aturan Proporsi d/4</h3></summary>
<p><strong>Catatan:</strong> Mengulas alasan mekanis pemilihan pasak persegi (square) untuk poros kecil hingga sedang dan pasak pipih (flat/rectangular) untuk poros besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memahami rasio proporsional lebar pasak b &approx; d/4 dan tinggi h terhadap kekuatan poros serta hub.</p>
<h4>Poin bahasan</h4>
<p>Pasak persegi (b = h); pasak persegi panjang (b &gt; h); aturan proporsi d/4; keseimbangan ketahanan geser dan tumpu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lebar pasak standar b &approx; d/4; tinggi pasak h = b (persegi, umumnya d &le; 165 mm di ASME atau &le; 22 mm di DIN 6885-1) atau h &lt; b (persegi panjang untuk membatasi kedalaman alur).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa diameter d d (mm). 2) Pilih penampang persegi untuk poros kecil agar luas bidang tumpu seimbang. 3) Gunakan penampang persegi panjang di poros berdiameter menengah-besar agar alur hub tidak terlalu dalam menipiskan dinding hub.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk poros d = 40 mm, aturan d/4 memberi perkiraan b &approx; 10 mm; standar DIN 6885-1 menetapkan b = 12 mm dan h = 8 mm (pasak persegi panjang). Untuk d = 20 mm, standar DIN 6885-1 memberi b = 6 mm, h = 6 mm (persegi). Latihan: Mengapa poros &Oslash;100 mm memakai pasak 28&times;16 mm alih-alih 28&times;28 mm?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada geometri penampang; analisis tegangan di Bab 3.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 1.E; ke Subbab 2.B. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Tabel 7-6).</p>
<h4>Kesalahan umum</h4>
<p>Memakai pasak persegi berukuran terlalu besar di hub berdinding tipis hingga dinding hub retak di atas alur.</p>
  </details>

  <details>
  <summary><h3>B. Varian Bentuk Ujung Pasak DIN 6885-1: Tipe A, Tipe B, dan Tipe C</h3></summary>
<p><strong>Catatan:</strong> Membedakan tiga bentuk standar pasak paralel metrik berdasar proses pemesinan alur dan penguncian pasak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih Tipe A, B, atau C sesuai metode penyayatan alur poros (end-mill vs disc cutter) dan kebutuhan penahan pasak.</p>
<h4>Poin bahasan</h4>
<p>Tipe A (kedua ujung membulat/rounded); Tipe B (kedua ujung persegi/square); Tipe C (ujung membulat dengan lubang sekrup penahan dan ulir pencabut).</p>
<h4>Definisi &amp; notasi</h4>
<p>Tipe A cocok untuk kantong alur tertutup hasil end-mill (profile keyseat); Tipe B untuk alur terbuka/tembus hasil frais piringan (sled-runner); Tipe C dilengkapi lubang sekrup pengunci ke poros.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan apakah alur poros berupa kantong tertutup di tengah poros atau alur terbuka di ujung poros. 2) Pilih Tipe A untuk kantong tertutup agar pasak tertahan aksial oleh ujung alur. 3) Pilih Tipe B untuk alur tembus atau ujung poros, dan Tipe C bila getaran tinggi berisiko mengangkat pasak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah roda gigi di tengah poros memakai alur end-mill tertutup sepanjang 50 mm; pilih pasak DIN 6885-1 Tipe A ukuran 12&times;8&times;50 mm hingga panjang efektif tumpuan berkurang lebar b (50 &minus; 12 = 38 mm). Latihan: Kapan pasak Tipe B dapat digunakan bersama kantong alur end-mill?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada standar bentuk ujung DIN 6885-1.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 2.A; ke Subbab 2.C. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan pasak Tipe B berujung kotak ke dalam kantong alur end-mill berujung bulat tanpa memotong sudutnya hingga pasak mengganjal.</p>
  </details>

  <details>
  <summary><h3>C. Penentuan Dimensi Standar Penampang b &times; h dan Kedalaman Alur t1, t2</h3></summary>
<p><strong>Catatan:</strong> Mengajarkan cara membaca tabel standar DIN 6885-1 dan ASME B17.1 untuk menetapkan ukuran pasak serta kedalaman alur poros (t<sub>1</sub>) dan hub (t<sub>2</sub>).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan b, h, t<sub>1</sub>, dan t<sub>2</sub> dari diameter d d.</p>
<h4>Poin bahasan</h4>
<p>Tabel rentang diameter DIN 6885-1; kedalaman alur poros t<sub>1</sub>; kedalaman alur hub t<sub>2</sub>; panjang standar seri DIN.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada DIN 6885-1: t<sub>1</sub> + t<sub>2</sub> = h + celah puncak c (umumnya 0,2&ndash;0,5 mm agar punggung pasak tidak menyentuh dasar alur hub). Contoh DIN 6885-1: d &gt; 30&ndash;38 mm &rarr; 10&times;8 mm (t<sub>1</sub> = 5,0 mm, t<sub>2</sub> = 3,3 mm); d &gt; 38&ndash;44 mm &rarr; 12&times;8 mm (t<sub>1</sub> = 5,0 mm, t<sub>2</sub> = 3,3 mm).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cari rentang diameter d d pada tabel standar. 2) Catat b, h, t<sub>1</sub>, dan t<sub>2</sub>. 3) Verifikasi t<sub>1</sub> + t<sub>2</sub> &gt; h untuk menjamin kelonggaran puncak (top clearance) hingga beban tetap berada di sisi samping pasak.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk poros d = 40 mm (rentang &gt; 38&ndash;44 mm), DIN 6885-1 menetapkan pasak 12&times;8 mm, t<sub>1</sub> = 5,0 mm, t<sub>2</sub> = 3,3 mm. Total tinggi alur t<sub>1</sub> + t<sub>2</sub> = 8,3 mm &gt; h = 8,0 mm, memberi celah puncak 0,3 mm. Latihan: Tentukan ukuran pasak DIN 6885-1 dan celah puncaknya untuk poros d = 35 mm.</p>
<h4>Batas Cakupan</h4>
<p>Standar dimensi; toleransi suaian ISO pasak dibahas di Bab 7.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 2.B; ke Subbab 2.D. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Tabel 7-6).</p>
<h4>Kesalahan umum</h4>
<p>Membagi tinggi pasak h sama rata (h/2 di poros dan h/2 di hub) untuk pasak persegi panjang tanpa merujuk tabel t<sub>1</sub> dan t<sub>2</sub>.</p>
  </details>

  <details>
  <summary><h3>D. Pemilihan Material Pasak Baja Karbon Cold-Drawn terhadap Material Poros dan Hub</h3></summary>
<p><strong>Catatan:</strong> Menentukan mutu baja pasak standar agar mudah dimesin, tidak getas, dan kompatibel dengan kekuatan poros serta hub.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih baja pasak (AISI 1018/1020/1045 atau C45) dan menetapkan tegangan izin geser serta tumpunya.</p>
<h4>Poin bahasan</h4>
<p>Baja cold-drawn AISI 1018 (S<sub>y</sub> = 370 MPa), AISI 1045 (S<sub>y</sub> = 530 MPa), DIN C45K; batas keuletan pasak; kompatibilitas material hub (baja vs besi tuang).</p>
<h4>Definisi &amp; notasi</h4>
<p>Tegangan luluh tarik S<sub>y</sub> (MPa); tegangan luluh geser S<sub>sy</sub> = 0,577&middot;S<sub>y</sub> (distorsi energi) atau 0,5&middot;S<sub>y</sub> (Tresca); tegangan izin geser &tau;<sub>izin</sub> = S<sub>sy</sub>/n dan tumpu &sigma;<sub>b,izin</sub> = S<sub>y,min</sub>/n.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih baja cold-drawn karena toleransi dimensinya rapat (h9). 2) Bandingkan S<sub>y</sub> pasak, poros, dan hub; nilai terkecil (S<sub>y,min</sub>) menetapkan kekuatan tumpu. 3) Hitung &tau;<sub>izin</sub> dan &sigma;<sub>b,izin</sub> dengan faktor aman n.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pasak AISI 1018 CD (S<sub>y</sub> = 370 MPa) menghubungkan poros AISI 1045 (S<sub>y</sub> = 530 MPa) dan hub besi tuang kelabu (S<sub>ut</sub> = 210 MPa, S<sub>yc</sub> = 750 MPa). Dengan n = 2,5 dan kriteria distorsi energi: &tau;<sub>izin,pasak</sub> = 0,577&times;370/2,5 = 85,4 MPa; &sigma;<sub>b,izin,pasak</sub> = 370/2,5 = 148,0 MPa. Latihan: Hitung &tau;<sub>izin</sub> jika pasak diganti ke AISI 1045 CD (S<sub>y</sub> = 530 MPa) dengan n = 2,5.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada sifat mekanik material pasak; analisis beban siklik di Bab 15/17.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 2.C; ke Subbab 2.E. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-3; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan baja karbon tinggi yang dikeraskan (brittle) untuk pasak standar hingga patah getas saat menerima kejutan start motor.</p>
  </details>

  <details>
  <summary><h3>E. Penguncian Aksial Hub Pendamping Pasak Paralel: Setscrew dan Retaining Ring</h3></summary>
<p><strong>Catatan:</strong> Menguraikan alasan pasak paralel tidak boleh diandalkan guna menahan pergeseran aksial hub dan bagaimana memasangkannya dengan pengunci aksial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih metode penguncian aksial pendamping pasak paralel (setscrew di atas pasak, bahu + circlip, atau spacer).</p>
<h4>Poin bahasan</h4>
<p>Setscrew (ujung cup/cone/dog); posisi setscrew di atas pasak vs 90&deg; terhadap pasak; kapasitas pegang aksial; kombinasi bahu poros dan DIN 471.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setscrew memberi gaya aksial gesek (holding power) F<sub>h</sub> (N) dari ujung sekrup yang menekan punggung pasak atau poros; untuk beban aksial signifikan, gunakan bahu poros di satu sisi dan circlip DIN 471 di sisi lain.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa apakah terdapat gaya aksial kerja. 2) Untuk torsi murni tanpa gaya aksial (misal puli sabuk datar ringan), pasang setscrew berujung datar/cup menekan pasak. 3) Untuk roda gigi heliks/bevel, wajib kunci hub antara bahu poros dan locknut/circlip.</p>
<h4>Contoh &amp; latihan</h4>
<p>Puli sabuk-V dengan pasak 10&times;8 mm di poros &Oslash;35 mm dikunci memakai setscrew M8 di atas punggung pasak dengan faktor aman holding power n = 4 (dinamis) sesuai anjuran Shigley (rentang 4&ndash;8 dinamis, 1,5&ndash;2,0 statis). Latihan: Mengapa setscrew di atas pasak mencegah pasak terlempar keluar pada alur terbuka?</p>
<h4>Batas Cakupan</h4>
<p>Pengantar penguncian pendamping pasak; analisis kapasitas geser circlip lengkap di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 2.D; ke Bab 3. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Tabel 7-4); Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Mengencangkan setscrew berujung lancip langsung ke permukaan poros di luar alur tanpa flat spot hingga menimbulkan burr yang menyulitkan pembongkaran hub.</p>
  </details>
</details>

<details>
<summary><h2>Bab 3: Analisis Tegangan Geser, Tumpu, dan Panjang Efektif Pasak Paralel</h2></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan kekuatan geser dan tumpu pasak paralel, menetapkan panjang efektif, serta mengatur batas panjang maksimum dan pasak ganda.</p>
  <details>
  <summary><h3>A. Model Gaya Tangensial Antarmuka Poros-Pasak-Hub (F = 2T/d)</h3></summary>
<p><strong>Catatan:</strong> Menurunkan model gaya kopel pada sisi pasak paralel saat mentransmisikan torsi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung gaya tangensial F serta memahami asumsi distribusi beban seragam sepanjang panjang pasak.</p>
<h4>Poin bahasan</h4>
<p>Keseimbangan torsi T = F&middot;(d/2); lengan momen pada permukaan poros; distribusi geser pada bidang netral pasak.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gaya tangensial F = 2T/d (N, bila T dalam N&middot;mm dan d dalam mm). Gaya ini bekerja mendorong sisi bawah pasak oleh dinding alur poros dan ditahan oleh sisi atas pasak terhadap dinding alur hub.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung torsi desain T<sub>d</sub> (N&middot;mm). 2) Bagi dengan jari-jari poros (d/2) untuk memperoleh gaya geser F. 3) Asumsikan gaya F tersebar merata sepanjang panjang efektif pasak L<sub>ef</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah poros berdiameter d = 50 mm mentransmisikan torsi desain T<sub>d</sub> = 650 N&middot;m = 650.000 N&middot;mm. Gaya tangensial pada pasak adalah F = 2&times;650.000/50 = 26.000 N = 26,0 kN. Latihan: Berapa persentase perubahan gaya F jika diameter d diperbesar dari 50 mm menjadi 60 mm pada torsi tetap?</p>
<h4>Batas Cakupan</h4>
<p>Model gaya statis-ekuivalen dua dimensi; efek punter elastis poros dibahas di Subbab 3.D.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 2.E; ke Subbab 3.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur lengan momen dari garis tengah pasak alih-alih jari-jari permukaan poros d/2 untuk menyederhanakan model standar, atau lupa mengonversi satuan T dari N&middot;m ke N&middot;mm.</p>
  </details>

  <details>
  <summary><h3>B. Perhitungan Panjang Pasak Minimum Berdasarkan Tegangan Geser Murni</h3></summary>
<p><strong>Catatan:</strong> Menentukan panjang efektif minimum pasak agar tidak terpotong pada bidang sejajar sumbu poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung panjang pasak syarat geser L<sub>geser</sub> dari gaya F, lebar pasak b, dan geser izin &tau;<sub>izin</sub>.</p>
<h4>Poin bahasan</h4>
<p>Luas bidang geser A<sub>s</sub> = b&middot;L<sub>ef</sub>; geser rata-rata &tau; = F/(b&middot;L<sub>ef</sub>); kriteria distorsi energi S<sub>sy</sub> = 0,577&middot;S<sub>y</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Syarat aman geser: &tau; = F/(b&middot;L<sub>ef</sub>) = 2T/(d&middot;b&middot;L<sub>ef</sub>) &le; &tau;<sub>izin</sub> = 0,577&middot;S<sub>y,pasak</sub>/n, hingga L<sub>ef,geser</sub> = 2T&middot;n / (0,577&middot;S<sub>y,pasak</sub>&middot;d&middot;b).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan b dari standar untuk diameter d. 2) Hitung &tau;<sub>izin</sub> dari material pasak dan faktor aman n. 3) Hitung L<sub>ef,geser</sub> dan bulatkan ke atas.</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan data Subbab 3.A (d = 50 mm, F = 26.000 N), pasak DIN 6885-1 adalah 14&times;9 mm (b = 14 mm, h = 9 mm) dari baja AISI 1018 (S<sub>y</sub> = 370 MPa, n = 2,5 &rarr; &tau;<sub>izin</sub> = 85,4 MPa). Panjang efektif minimum syarat geser: L<sub>ef,geser</sub> = 26.000/(14&times;85,4) = 21,75 mm. Latihan: Hitung L<sub>ef,geser</sub> jika digunakan faktor aman n = 3,0.</p>
<h4>Batas Cakupan</h4>
<p>Hanya memeriksa mode gagal geser; harus disandingkan dengan syarat tumpu di Subbab 3.C.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 3.A; ke Subbab 3.C. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-4; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan tinggi pasak h alih-alih lebar b sebagai sisi luas bidang geser.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan Panjang Pasak Minimum Berdasarkan Tegangan Tumpu (Crushing/Bearing)</h3></summary>
<p><strong>Catatan:</strong> Menentukan panjang efektif minimum pasak agar sisi pasak atau dinding alur poros/hub tidak mengalami deformasi remuk plastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung L<sub>ef,tumpu</sub> baik untuk pasak persegi maupun persegi panjang dengan menghitung kedalaman kontak aktual.</p>
<h4>Poin bahasan</h4>
<p>Luas bidang tumpu A<sub>b</sub> = (h/2)&middot;L<sub>ef</sub> (pendekatan simetris) atau t<sub>2</sub>&middot;L<sub>ef</sub> (sisi hub lebih dangkal); S<sub>y,min</sub> dari tiga komponen.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan pendekatan klasik Mott/Shigley: &sigma;<sub>b</sub> = F / [(h/2)&middot;L<sub>ef</sub>] = 4T/(d&middot;h&middot;L<sub>ef</sub>) &le; S<sub>y,min</sub>/n. Untuk pasak DIN 6885-1 pipih di mana t<sub>2</sub> &lt; h/2, pemeriksaan konservatif memakai luas tumpu sisi hub A<sub>b,hub</sub> = t<sub>2</sub>&middot;L<sub>ef</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan S<sub>y,min</sub> = min(S<sub>y,pasak</sub>, S<sub>y,poros</sub>, S<sub>y,hub</sub>). 2) Hitung &sigma;<sub>b,izin</sub> = S<sub>y,min</sub>/n. 3) Hitung L<sub>ef,tumpu</sub> = F/(&sigma;<sub>b,izin</sub>&middot;t<sub>kontak</sub>) dan ambil nilai terbesar antara L<sub>ef,geser</sub> dan L<sub>ef,tumpu</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada kasus Subbab 3.B (d = 50 mm, F = 26.000 N, pasak 14&times;9 mm, t<sub>1</sub> = 5,5 mm, t<sub>2</sub> = 3,8 mm), S<sub>y,min</sub> = 370 MPa dan n = 2,5 memberi &sigma;<sub>b,izin</sub> = 148,0 MPa. Dengan pendekatan h/2 = 4,5 mm: L<sub>ef,tumpu</sub> = 26.000/(4,5&times;148,0) = 39,04 mm. Memakai kedalaman aktual hub t<sub>2</sub> = 3,8 mm: L<sub>ef,tumpu,hub</sub> = 26.000/(3,8&times;148,0) = 46,23 mm (&gt; 21,75 mm syarat geser). Maka L<sub>ef</sub> minimum = 46,3 mm. Latihan: Kapan mode gagal tumpu selalu lebih kritis daripada mode gagal geser pada pasak persegi?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada syarat tumpu statis/kuasi-statis; mode kelelahan dan aus di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 3.B; ke Subbab 3.D. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-4; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Hanya mengecek geser dan melupakan tumpu padahal pada pasak persegi panjang (h &lt; b) hampir selalu tumpu yang lebih menetapkan panjang pasak.</p>
  </details>

  <details>
  <summary><h3>D. Panjang Efektif Tipe A dan Batas Maksimum L &le; 1,5d Akibat Puntiran Poros</h3></summary>
<p><strong>Catatan:</strong> Mengoreksi panjang nominal pasak terhadap ujung membulat Tipe A serta mengulas batas atas rasio L/d.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung panjang total pasak L<sub>tot</sub> dari L<sub>ef</sub> dan mengevaluasi apakah panjang pasak melebihi batas puntir efektif 1,5d.</p>
<h4>Poin bahasan</h4>
<p>Pengurangan ujung membulat L<sub>ef</sub> = L<sub>tot</sub> &minus; b (Tipe A); ketakseragaman distribusi gaya akibat defleksi puntir; batas L<sub>maks</sub> = 1,5d.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk pasak Tipe A (kedua ujung setengah lingkaran jari-jari b/2): L<sub>tot</sub> = L<sub>ef</sub> + b. Untuk Tipe B: L<sub>tot</sub> = L<sub>ef</sub>. Batas praktis panjang pasak agar tidak mengalami konsentrasi beban ekstrem di ujung masukan torsi: L<sub>tot</sub> &le; 1,5&middot;d (dan tidak melebihi panjang hub L<sub>hub</sub>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tambahkan lebar b pada L<sub>ef</sub> jika memilih Tipe A. 2) Bulatkan ke panjang standar DIN 6885-1 (misal 40, 45, 50, 56, 63, 70 mm). 3) Cek syarat L<sub>tot</sub> &le; 1,5d dan L<sub>tot</sub> &le; L<sub>hub</sub> &minus; 2&times;chamfer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Dari Subbab 3.C diperoleh L<sub>ef</sub> = 46,3 mm dengan pasak Tipe A lebar b = 14 mm. Panjang total minimum: L<sub>tot</sub> = 46,3 + 14 = 60,3 mm &rarr; pilih panjang standar DIN L = 63 mm (L<sub>ef</sub> aktual = 63 &minus; 14 = 49,0 mm). Cek batas maksimum untuk d = 50 mm: 1,5&times;50 = 75 mm (63 mm &le; 75 mm, AMAN). Latihan: Jika perhitungan menuntut L<sub>tot</sub> = 90 mm di poros d = 50 mm, solusi apa yang harus ditempuh?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada batas panjang pasak tunggal; solusi jika melampaui 1,5d dibahas di Subbab 3.E.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 3.C; ke Subbab 3.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-4.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan panjang total pasak Tipe A dalam rumus geser/tumpu tanpa mengurangi panjang ujung setengah lingkarannya sebesar b.</p>
  </details>

  <details>
  <summary><h3>E. Pasak Ganda (90&deg; atau 180&deg;) dan Faktor Distribusi Beban untuk Torsi Besar</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pemakaian dua pasak pada satu hub ketika panjang pasak tunggal melebihi 1,5d atau panjang hub terbatas.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang kapasitas torsi pasak ganda memakai faktor distribusi beban realistis tanpa mengasumsikan pembagian 50:50 sempurna.</p>
<h4>Poin bahasan</h4>
<p>Orientasi 90&deg; (anjuran Shigley) vs 180&deg;; faktor efektivitas pasak kedua (0,5&ndash;0,75); pelemahan penampang poros akibat dua alur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Akibat toleransi pembuatan alur, satu pasak memikul beban penuh lebih dulu sebelum pasak kedua ikut menahan. Kapasitas gabungan dua pasak umumnya diambil T<sub>2pasak</sub> = 1,5&middot;T<sub>1pasak</sub> (efektivitas 75% per pasak), bukan 2,0&middot;T<sub>1pasak</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Cek apakah satu pasak tidak mencukupi (L<sub>tot</sub> &gt; L<sub>hub</sub> atau L<sub>tot</sub> &gt; 1,5d). 2) Pertimbangkan dua pasak pada sudut 90&deg; (menjaga simetri kekakuan lebih baik dan memudahkan pengecekan daripada 180&deg; bila ada beban lentur). 3) Hitung kapasitas dengan faktor 1,5&times; pasak tunggal atau ganti ke splines.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros d = 50 mm dengan hub pendek L<sub>hub</sub> = 45 mm hanya dapat menampung satu pasak Tipe A panjang 40 mm (L<sub>ef</sub> = 26 mm, kapasitas geser-tumpu tunggal = 14.590 N &rarr; T<sub>1</sub> = 364,8 N&middot;m). Dengan dua pasak identik dipasang pada posisi 90&deg; (faktor 1,5), kapasitas gabungan aman menjadi 1,5&times;364,8 = 547,2 N&middot;m. Latihan: Mengapa splines lebih dianjurkan daripada dua pasak bila torsi besar dan berbalik arah?</p>
<h4>Batas Cakupan</h4>
<p>Penutup analisis pasak paralel; pasak tirus dibahas di Bab 4.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 3.D; ke Bab 4. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Mengalikan kapasitas satu pasak tepat dua kali lipat tanpa faktor koreksi toleransi alur hingga pasak pertama cepat remuk.</p>
  </details>
</details>

<details>
<summary><h2>Bab 4: Pasak Tirus (Taper Keys) dan Pasak Berkepala (Gib-Head Keys)</h2></summary>
<p><strong>Catatan:</strong> Membahas mekanisme baji tirus 1:100, analisis gaya gesek dan tekanan radial, varian gib-head, serta batasan aplikasinya terhadap kecepatan putar.</p>
  <details>
  <summary><h3>A. Prinsip Penguncian Baji Tirus Standar 1:100 (DIN 6886 / ASME B17.1)</h3></summary>
<p><strong>Catatan:</strong> Mengulas geometri kemiringan punggung pasak tirus dan bagaimana baji menciptakan penguncian torsi sekaligus aksial.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung perubahan tinggi pasak tirus sepanjang panjangnya dan mengulas mekanisme kuncian diri (self-locking).</p>
<h4>Poin bahasan</h4>
<p>Kemiringan standar 1:100 (metrik DIN 6886/6887) dan 1/8 in per ft (1:96 ASME); alur sejajar di poros vs alur miring 1:100 di hub.</p>
<h4>Definisi &amp; notasi</h4>
<p>Kemiringan tan(&alpha;) = 1/100 = 0,01 (&alpha; &approx; 0,573&deg;). Selisih tinggi antara ujung tebal dan ujung tipis sepanjang L adalah &Delta;h = 0,01&middot;L (mm). Karena sudut &alpha; &lt; sudut gesek &phi; (&mu; &approx; 0,15 &rarr; &phi; &approx; 8,5&deg;), baji bersifat mengunci diri.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan dasar alur poros rata (sejajar sumbu) dan dasar alur hub dimiringkan 1:100. 2) Tentukan tinggi nominal h pada ujung tebal pasak. 3) Hitung tinggi pada ujung tipis h<sub>min</sub> = h &minus; 0,01&middot;L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pasak tirus DIN 6886 ukuran 14&times;9 mm punya panjang L = 80 mm. Tinggi pada ujung tebal h = 9,00 mm, sedangkan tinggi pada ujung tipis adalah h<sub>min</sub> = 9,00 &minus; (80/100) = 8,20 mm. Latihan: Berapa sudut kemiringan alur hub (dalam derajat) untuk pasak tirus ASME dengan taper 1/8 in per 12 in?</p>
<h4>Batas Cakupan</h4>
<p>Geometri dasar pasak tirus; analisis gaya baji di Subbab 4.B.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 3.E; ke Subbab 4.B. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Memasang pasak tirus ke dalam alur hub yang sejajar (tidak tirus 1:100) hingga kontak hanya terjadi di satu titik sudut.</p>
  </details>

  <details>
  <summary><h3>B. Gaya Normal Radial, Gesekan Antarmuka, dan Risiko Eksentrisitas Hub</h3></summary>
<p><strong>Catatan:</strong> Menganalisis gaya normal besar akibat pemukulan baji dan dampaknya terhadap kesentrisan (runout) hub.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung gaya dorong perakitan serta mengulas mengapa pasak tirus menggeser sumbu hub menjauhi sumbu poros.</p>
<h4>Poin bahasan</h4>
<p>Keseimbangan gaya baji Q = N(&mu; + tan &alpha;) + &mu;N; gaya normal radial N; pergeseran pusat hub (radial runout) akibat celah suaian.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan dua permukaan gesek (punggung dan perut pasak), gaya aksial penggerak baji Q &approx; N&middot;(2&mu; + tan &alpha;) untuk sudut kecil. Tekanan radial N menekan hub ke sisi berlawanan pasak dan menghilangkan seluruh celah radial secara asimetris.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung gaya normal N dari gaya dorong Q atau target gaya gesek aksial. 2) Periksa bahwa celah suaian hub-poros cukup kecil (misal H7/h6) agar eksentrisitas tidak berlebih. 3) Pertimbangkan beban tak seimbang (unbalance) jika berputar cepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pasak tirus dipukul masuk dengan gaya aksial Q = 4.500 N (&mu; = 0,15, tan &alpha; = 0,01). Gaya normal radial yang timbul di hub adalah N = 4.500 / (2&times;0,15 + 0,01) = 14.516 N = 14,5 kN. Gaya ini mencengkeram hub secara aksial dengan tahanan gesek total 2&mu;N = 4.355 N. Latihan: Hitung gaya lepas (tarik balik) Q<sub>lepas</sub> untuk N = 14.516 N dengan rumus N(2&mu; &minus; tan &alpha;).</p>
<h4>Batas Cakupan</h4>
<p>Mekanika baji pasak tirus; varian berkepala di Subbab 4.C.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 4.A; ke Subbab 4.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Memukul pasak tirus terlalu keras tanpa kontrol hingga gaya radial N membelah hub besi tuang.</p>
  </details>

  <details>
  <summary><h3>C. Desain Pasak Berkepala (Gib-Head Key) dan Keselamatan Kerja</h3></summary>
<p><strong>Catatan:</strong> Mengulas fungsi kepala pengungkit (gib-head) untuk pembongkaran satu sisi dan risiko keselamatan putarannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan kapan gib-head key diperlukan serta merancang pelindung (guard) untuk bagian kepala yang menonjol.</p>
<h4>Poin bahasan</h4>
<p>Geometri kepala gib-head (DIN 6887 / ASME B17.1); ruang bebas pengungkitan; bahaya bagian berputar menonjol (snagging hazard).</p>
<h4>Definisi &amp; notasi</h4>
<p>Gib-head adalah tonjolan ujung tebal pasak setinggi ~1,6h&ndash;1,8h yang memungkinkan penarikan pasak memakai baji penarik (key drift/puller) saat ujung belakang pasak tidak dapat diakses untuk dipukul.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan gib-head key hanya bila sisi belakang hub buntu (tidak bisa dipukul dari belakang). 2) Sisakan jarak bebas aksial minimal 1,5h di depan hub agar pengungkit masuk. 3) Wajib pasang penutup pelindung (safety guard) di atas kepala pasak yang berputar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Roda gigi rantai di ujung buntu poros d = 45 mm memakai pasak gib-head DIN 6887 ukuran 14&times;9 mm (tinggi kepala total ~16 mm, tonjolan keluar hub ~20 mm). Jarak bebas antara kepala pasak dan rumah bantalan disediakan 25 mm untuk baji pencabut. Latihan: Mengapa pasak gib-head dilarang terpapar terbuka di dekat area kerja operator?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada fitur penarikan dan keselamatan; tegangan hub dibahas di Subbab 4.D.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 4.B; ke Subbab 4.D. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Gbr. 7-17); Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memasang gib-head key terlalu mepet ke dinding hub hingga tidak ada celah untuk memasukkan baji pencabut.</p>
  </details>

  <details>
  <summary><h3>D. Analisis Tegangan Kombinasi Tekan-Geser dan Ketipisan Dinding Hub</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi tegangan pada baji pasak tirus serta tegangan tarik melingkar (hoop stress) pada dinding hub di atas alur.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung tegangan tekan punggung pasak dan memeriksa ketebalan minimum dinding hub di atas alur pasak tirus.</p>
<h4>Poin bahasan</h4>
<p>Tegangan tekan punggung &sigma;<sub>c</sub> = N/(b&middot;L); geser torsi &tau; = F/(b&middot;L); rasio tebal dinding hub terhadap kedalaman alur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Selain gaya geser torsi F = 2T/d, permukaan atas-bawah pasak menerima tegangan tekan rata-rata &sigma;<sub>c</sub> = N/(b&middot;L). Di hub, luas penampang kritis di atas alur punya ketebalan sisa t<sub>sisa</sub> = (D<sub>hub</sub> &minus; d)/2 &minus; t<sub>2</sub> yang harus cukup menahan gaya radial N dan torsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung &sigma;<sub>c</sub> = N/(b&middot;L) dan bandingkan dengan S<sub>y,min</sub>/n. 2) Cek ketebalan sisa dinding hub t<sub>sisa</sub> &ge; 1,5&middot;h (rekomendasi konservatif untuk hub besi tuang). 3) Pastikan kombinasi torsi dan tekan radial tidak melampaui kriteria luluh.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub baja berdiameter luar D<sub>hub</sub> = 90 mm dipasang di poros d = 45 mm memakai pasak tirus 14&times;9 mm (t<sub>2</sub> di ujung tebal = 3,5 mm, L = 70 mm, N = 14.516 N). Tegangan tekan punggung &sigma;<sub>c</sub> = 14.516/(14&times;70) = 14,81 MPa (aman). Tebal sisa dinding hub: t<sub>sisa</sub> = (90 &minus; 45)/2 &minus; 3,5 = 19,0 mm (&gt; 1,5&times;9 = 13,5 mm, AMAN). Latihan: Hitung t<sub>sisa</sub> jika D<sub>hub</sub> dikecilkan menjadi 72 mm dan nilai apakah masih memenuhi batas 13,5 mm.</p>
<h4>Batas Cakupan</h4>
<p>Analisis statis pasak tirus dan hub; analisis silinder dinding tebal penuh ada di Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 4.C; ke Subbab 4.E. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan tegangan tekan radial N pada desain hub berdinding tipis hingga hub pecah memanjang tepat di atas alur pasak.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi Kerja Berat dan Larangan Pemakaian pada Putaran Tinggi</h3></summary>
<p><strong>Catatan:</strong> Menentukan domain aplikasi pasak tirus yang tepat dan kondisi operasi di mana pasak tirus wajib dihindari.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membedakan aplikasi kerja lambat-berat (yang cocok untuk pasak tirus) dari aplikasi putaran tinggi presisi.</p>
<h4>Poin bahasan</h4>
<p>Roda gigi/roda gila putaran rendah; komponen tanpa bahu di ujung poros; getaran dan ketakseimbangan sentrifugal (G = e&middot;&omega;) pada putaran tinggi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gaya tak seimbang sentrifugal F<sub>u</sub> = m<sub>hub</sub>&middot;e&middot;&omega;&sup2;, di mana eksentrisitas e (mm) timbul akibat gaya radial sepihak pasak tirus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan pasak tirus pada penggerak kecepatan rendah-sedang (misal mesin pertanian, roda gila lambat, konveyor tambang) yang butuh penguncian torsi+aksial sederhana. 2) Hindari mutlak pada putaran &gt; 1.000&ndash;1.500 rpm atau komponen penyeimbang presisi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah hub bermassa 8 kg mengalami eksentrisitas e = 0,04 mm akibat dorongan baji pasak tirus. Pada n = 300 rpm (&omega; = 31,42 rad/s), gaya tak seimbang F<sub>u</sub> = 8&times;(0,00004)&times;31,42&sup2; = 0,32 N (terabaikan). Namun pada n = 3.000 rpm (&omega; = 314,2 rad/s), F<sub>u</sub> melonjak 100 kali menjadi 31,6 N dan menggetarkan bantalan. Latihan: Mengapa motor listrik modern memakai pasak paralel bersuaian pas alih-alih pasak tirus?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 4; pasak Woodruff dan khusus dibahas di Bab 5.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 4.D; ke Bab 5. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memasang pasak tirus pada kipas sentrifugal berputaran tinggi hingga menimbulkan getaran harmonik dan keausan dini bantalan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 5: Pasak Woodruff dan Pasak Khusus (Feather, Saddle, dan Tangent Keys)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan geometri, aplikasi khusus, serta batas kekuatan pasak setengah lingkaran (Woodruff) dan varian pasak khusus lainnya.</p>
  <details>
  <summary><h3>A. Geometri Pasak Setengah Lingkaran (Woodruff Key, DIN 6888 / ANSI)</h3></summary>
<p><strong>Catatan:</strong> Mengulas penamaan nomor pasak Woodruff serta kemampuannya menyesuaikan kemiringan alur hub di poros tirus.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca kode ukuran pasak Woodruff (ANSI 3-4 digit dan DIN 6888 b&times;h) dan memahami keunggulan self-aligning-nya.</p>
<h4>Poin bahasan</h4>
<p>Kode ANSI (2 digit terakhir = diameter dalam 1/8 in, digit awal = lebar dalam 1/32 in); standar metrik DIN 6888; aplikasi pada ujung poros tirus (tapered shaft).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada kode ANSI (misal No. 608): lebar b = 6/32 in = 3/16 in (4,76 mm), diameter D<sub>k</sub> = 8/8 in = 1,00 in (25,4 mm). Bentuk busur lingkaran memungkinkan pasak berguling sedikit di kantong alur untuk menyesuaikan kemiringan alur hub tirus.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Konversi kode ANSI atau pilih ukuran metrik DIN 6888 b&times;h sesuai diameter d. 2) Cek kedalaman kantong alur di poros (t<sub>1</sub> jauh lebih dalam dari pasak paralel). 3) Pasang pada ujung poros tirus atau poros ringan dengan beban impak rendah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pasak Woodruff ANSI No. 808 punya lebar b = 8/32 = 1/4 in (6,35 mm) dan diameter D<sub>k</sub> = 8/8 = 1,00 in (25,4 mm), dengan tinggi segmen busur h &approx; 0,438 in (11,1 mm). Pada DIN 6888, poros &Oslash;25 mm umum memakai ukuran 6&times;9 mm (D<sub>k</sub> = 22 mm). Latihan: Terjemahkan ukuran nominal pasak Woodruff ANSI No. 406 ke dalam satuan inci dan milimeter.</p>
<h4>Batas Cakupan</h4>
<p>Geometri dasar Woodruff; analisis pelemahan poros di Subbab 5.B.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 4.E; ke Subbab 5.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Gbr. 7-17); Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap pasak Woodruff mampu memindahkan torsi sekuat pasak paralel panjang penuh di poros berdiameter sedang-besar.</p>
  </details>

  <details>
  <summary><h3>B. Pelemahan Penampang Poros akibat Alur Woodruff dan Keunggulan Dekat Bahu</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi dua sisi kontras pasak Woodruff: alur yang dalam melemahkan momen tahanan poros, namun minim gangguan terhadap bahu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung berkurangnya modulus penampang poros akibat alur Woodruff dan mengulas mengapa ia aman dipakai dekat bahu poros.</p>
<h4>Poin bahasan</h4>
<p>Kedalaman potong alur Woodruff t<sub>1</sub>; pengurangan luas dan momen inersia penampang; interaksi dengan shoulder fillet.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penetrasi alur Woodruff jauh lebih dalam ke inti poros (t<sub>1</sub> bisa mencapai 0,3d&ndash;0,4d), hingga menurunkan kapasitas lentur-torsi poros di potongan tersebut. Namun karena profilnya menanjak landai ke permukaan, ia tidak memotong tajam ke area bahu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kedalaman alur t<sub>1</sub> terhadap diameter d d. 2) Hindari pemasangan di lokasi puncak momen lentur M(x) tinggi. 3) Manfaatkan pada ujung poros tirus (misal poros engkol kecil/pompa) yang momen lenturnya kecil.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros &Oslash;20 mm dipotong alur Woodruff DIN 6888 ukuran 5&times;7,5 mm (t<sub>1</sub> = 5,5 mm, t<sub>2</sub> = 2,3 mm). Kedalaman alur mencapai 5,5/20 = 27,5% diameter d, sedangkan pasak paralel DIN 6885-1 (6&times;6 mm) hanya sedalam t<sub>1</sub> = 3,5 mm (17,5%). Namun jarak aman dari bahu menjadi lebih fleksibel. Latihan: Mengapa pasak Woodruff jarang dipakai di poros transmisi utama berdaya besar?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pengaruh geometri alur Woodruff; konsentrasi tegangan umum dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 5.A; ke Subbab 5.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memotong alur Woodruff yang dalam tepat di tengah poros bertumpuan dua yang memikul momen lentur puncak.</p>
  </details>

  <details>
  <summary><h3>C. Pasak Luncur (Feather Key) untuk Hub yang Bergeser Aksial</h3></summary>
<p><strong>Catatan:</strong> Mengulas desain pasak khusus yang memungkinkan komponen (seperti roda gigi geser gearbox atau kopling cakar) bergerak aksial sambil berputar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung gaya gesek aksial yang harus dilawan mekanisme tuas penggeser saat hub bergeser di bawah beban torsi.</p>
<h4>Poin bahasan</h4>
<p>Pasak luncur tetap di poros (disekrup/dipress) vs alur panjang di hub; gaya gesek aksial F<sub>gesek</sub> = &mu;&middot;F; risiko kemacetan (binding) akibat rasio panjang hub.</p>
<h4>Definisi &amp; notasi</h4>
<p>Saat torsi T bekerja, gaya tangensial F = 2T/d menekan sisi pasak. Untuk menggeser hub secara aksial saat torsi masih ada, garpu pemindah harus mengatasi gaya gesek F<sub>gesek</sub> = &mu;&middot;F (dan menjaga rasio L<sub>hub</sub>/d &ge; 1,5 agar hub tidak miring/terjepit).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pasang pasak tipe C (dengan sekrup pengikat) tetap di alur poros. 2) Buat alur hub dengan suaian luncur (clearance fit, misal H7/f7 atau D10/h9). 3) Hitung gaya gesek aksial dan verifikasi L<sub>hub</sub>/d cukup panjang guna mencegah binding.</p>
<h4>Contoh &amp; latihan</h4>
<p>Roda gigi geser di poros &Oslash;40 mm mentransmisikan torsi ringan T = 60 N&middot;m saat sedang dipindahkan (&mu; = 0,15). Gaya tangensial F = 2&times;60.000/40 = 3.000 N. Gaya gesek aksial yang harus dilawan garpu pemindah adalah F<sub>gesek</sub> = 0,15&times;3.000 = 450 N. Latihan: Mengapa penggunaan dua pasak luncur simetris 180&deg; (atau splines) memperkecil gaya geser per sisi dan mengurangi kecenderungan macet?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pasak luncur tunggal; analisis sliding splines dibahas di Subbab 9.E.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 5.B; ke Subbab 5.D. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Membuat hub terlalu pendek (L<sub>hub</sub> &lt; d) pada pasak luncur hingga hub miring dan macet di poros saat didorong.</p>
  </details>

  <details>
  <summary><h3>D. Pasak Sadel (Saddle Key) dan Pasak Rata (Flat Key) untuk Torsi Ringan</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan jenis pasak tanpa alur poros yang mengandalkan gaya gesek murni akibat baji.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas keterbatasan kapasitas torsi pasak sadel serta alasan mengapa ia tidak boleh dipakai pada beban kejut.</p>
<h4>Poin bahasan</h4>
<p>Pasak sadel cekung (tanpa alur poros); pasak rata (permukaan datar kecil digerinda di poros tanpa alur penuh); kapasitas torsi gesek.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasak sadel hanya punya alur tirus di hub dan permukaan cekung di sisi poros (kekuatan hanya dari gesekan baji); pasak rata (flat key) duduk di bidang datar tipis (flat) di poros tanpa menggerus alur dalam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Batasi penggunaan pasak sadel hanya untuk mekanisme penyesuaian ringan atau instrumen tanpa kejut. 2) Gunakan pasak rata bila poros terlalu tipis untuk dipotong alur dalam tetapi butuh penguncian positif ringan. 3) Hindari pada motor penggerak daya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tuas penunjuk di poros &Oslash;25 mm memakai pasak rata dengan bidang datar selebar 8 mm dan gaya baji normal N = 1.200 N (&mu; = 0,15). Kapasitas gesek semata hanya sekitar T = &mu;&middot;N&middot;(d/2) = 0,15&times;1.200&times;12,5 = 2.250 N&middot;mm = 2,25 N&middot;m (belum termasuk tahanan sudut bidang datar). Latihan: Apa konsekuensi jika pasak sadel dipasang di poros penggerak pompa yang sering mengalami hentakan start?</p>
<h4>Batas Cakupan</h4>
<p>Pengenalan historis dan tugas ringan; tidak untuk transmisi daya utama.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 5.C; ke Subbab 5.E. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Mengandalkan pasak sadel untuk memindahkan daya motor induksi hingga pasak langsung selip dan menggores poros.</p>
  </details>

  <details>
  <summary><h3>E. Pasak Tangensial (Tangent Keys, DIN 271) untuk Torsi Kejut Bolak-Balik Berat</h3></summary>
<p><strong>Catatan:</strong> Membahas konfigurasi sepasang baji tangensial pada sudut 120&deg; untuk poros mesin berat berdiameter besar (di atas 100 mm).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas prinsip kerja pasak tangensial yang menerima beban tekan murni tanpa geser lintang pada beban bolak-balik ekstrem.</p>
<h4>Poin bahasan</h4>
<p>Sepasang pasak baji tirus berhadapan pada arah garis singgung (tangensial) lingkaran poros; sudut antar-pasangan 120&deg;; standar DIN 271.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap unit pasak tangensial terdiri dari dua baji tirus berlawanan arah (kemiringan 1:100 atau 1:60) yang dipasang menyinggung lingkaran poros; satu unit menahan torsi searah jarum jam dan unit kedua (di 120&deg;) menahan torsi berlawanan arah lewat tegangan tekan aksial-tangensial murni pada baji.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pertimbangkan pasak tangensial untuk poros kerja sangat berat (d &ge; 100 mm) seperti mesin rolling mill, crusher, atau roda gila raksasa. 2) Pasang dua pasang pasak tangensial bersudut 120&deg; untuk torsi bolak-balik. 3) Hitung tegangan tekan pada sisi kontak baji.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros crusher berdiameter d = 160 mm memikul torsi kejut bolak-balik T = 45 kN&middot;m. Dengan sepasang pasak tangensial pada kedalaman kontak t = 14 mm dan panjang L = 180 mm, gaya tangensial F = 2&times;45.000.000/160 = 562.500 N. Tegangan tekan pada bidang kontak t&times;L: &sigma;<sub>c</sub> = 562.500/(14&times;180) = 223,2 MPa. Latihan: Mengapa satu pasang pasak tangensial saja tidak cukup untuk torsi bolak-balik?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 5; konsentrasi tegangan alur pasak dibahas di Bab 6.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 5.D; ke Bab 6. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Memasang kedua unit pasak tangensial menghadap arah torsi yang sama hingga tidak ada penahan saat arah putaran atau beban berbalik.</p>
  </details>
</details>

<details>
<summary><h2>Bab 6: Alur Pasak pada Poros dan Hub: Geometri, Pemesinan, dan Konsentrasi Tegangan</h2></summary>
<p><strong>Catatan:</strong> Menganalisis efek pelemahan lelah akibat pemotongan alur pasak di poros serta teknik pemesinan dan pengurangan konsentrasi tegangannya.</p>
  <details>
  <summary><h3>A. Perbedaan Geometri dan Tegangan: Profile Keyseat vs Sled-Runner Keyseat</h3></summary>
<p><strong>Catatan:</strong> Membandingkan dua bentuk ujung alur pasak di poros berdasar jenis pisau frais yang digunakan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih jenis pemotongan alur yang memberi konsentrasi tegangan lebih rendah di bagian poros yang kritis.</p>
<h4>Poin bahasan</h4>
<p>Profile (end-milled) keyseat; sled-runner (circular-cutter) keyseat; pengaruh transisi ujung alur terhadap aliran tegangan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Profile keyseat dibuat dengan end-mill berdiameter sama dengan lebar pasak b (ujung vertikal tegak, K<sub>t</sub> lebih tinggi); sled-runner keyseat dibuat dengan frais piringan (ujung landai melengkung keluar, aliran tegangan lebih mulus hingga K<sub>t</sub> lebih rendah).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih sled-runner keyseat bila ujung alur berada di zona momen lentur cukup besar dan panjang poros memadai. 2) Gunakan profile keyseat hanya bila ruang aksial terbatas dan posisi harus berhenti mendadak sebelum bahu/bantalan. 3) Hindari sudut tajam 90&deg; tanpa radius di dasar alur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah poros transmisi dengan momen lentur tinggi di dekat roda gigi dapat menurunkan faktor konsentrasi tegangan torsi-lentur sekitar 15&ndash;20% dengan mengganti ujung alur profile menjadi sled-runner sepanjang radius keluar frais 30 mm. Latihan: Mengapa pasak Tipe A tidak dapat duduk rata sampai ujung pada alur sled-runner?</p>
<h4>Batas Cakupan</h4>
<p>Perbandingan bentuk alur; nilai numerik K<sub>t</sub> dibahas di Subbab 6.B.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 5.E; ke Subbab 6.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Membuat ujung alur profile tepat di sebelah zona beban lentur maksimum padahal tersedia ruang aksial untuk sled-runner.</p>
  </details>

  <details>
  <summary><h3>B. Faktor Konsentrasi Tegangan Lentur (Kt) dan Torsi (Kts) pada Alur Pasak</h3></summary>
<p><strong>Catatan:</strong> Menetapkan nilai standar faktor konsentrasi tegangan alur pasak menurut grafik Peterson/Shigley.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerapkan nilai K<sub>t</sub> dan K<sub>ts</sub> standar pada alur pasak serta memahami perbedaan torsi dengan dan tanpa pasak terpasang.</p>
<h4>Poin bahasan</h4>
<p>Nilai acuan Shigley (r/d = 0,02): K<sub>t</sub> = 2,14 (lentur); K<sub>ts</sub> = 2,62 (torsi tanpa pasak) dan K<sub>ts</sub> = 3,0 (torsi dengan pasak terpasang).</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada alur pasak end-mill standar dengan rasio radius sudut dasar r/d = 0,02, Shigley/Peterson menetapkan K<sub>t</sub> = 2,14 untuk lentur dan K<sub>ts</sub> = 3,0 untuk torsi saat pasak terpasang (karena pasak memaksa aliran torsi berbelok tajam di ujung alur).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan K<sub>t</sub> = 2,14 dan K<sub>ts</sub> = 3,0 sebagai nilai desain standar alur pasak end-mill (r/d = 0,02) di tahap analisis lelah. 2) Hitung tegangan lokal maksimum &sigma;<sub>maks</sub> = K<sub>t</sub>&middot;(32M/&pi;d&sup3;) dan &tau;<sub>maks</sub> = K<sub>ts</sub>&middot;(16T/&pi;d&sup3;). 3) Pastikan penampang netral atau faktor sensitivitas takik q diterapkan di verifikasi fatik.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros &Oslash;40 mm dengan alur pasak end-mill (r = 0,8 mm &rarr; r/d = 0,02) memikul momen lentur bolak-balik M = 160 N&middot;m dan torsi rata-rata T = 220 N&middot;m. Tegangan nominal lentur &sigma;<sub>0</sub> = 32&times;160.000/(&pi;&times;40&sup3;) = 25,46 MPa, hingga tegangan puncak lokal &sigma;<sub>maks</sub> = 2,14&times;25,46 = 54,49 MPa. Tegangan geser nominal &tau;<sub>0</sub> = 16&times;220.000/(&pi;&times;40&sup3;) = 17,51 MPa, hingga &tau;<sub>maks</sub> = 3,0&times;17,51 = 52,52 MPa. Latihan: Mengapa K<sub>ts</sub> saat pasak terpasang (3,0) lebih besar daripada tanpa pasak (2,62)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada nilai K<sub>t</sub>, K<sub>ts</sub> alur pasak; analisis kelelahan poros lengkap dibahas di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 6.A; ke Subbab 6.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Tabel 7-1 &amp; &sect;7-6); Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memakai K<sub>ts</sub> = 2,62 pada perhitungan desain padahal saat beroperasi pasak selalu terpasang di alur.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh Radius Dasar Alur Pasak (r) dan Sensibilitas Takik Neuber</h3></summary>
<p><strong>Catatan:</strong> Mengulas peran radius fillet dasar alur terhadap faktor konsentrasi tegangan lelah (K<sub>f</sub>) dan risiko retak awal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung faktor konsentrasi tegangan lelah K<sub>f</sub> dari K<sub>t</sub> dan konstanta Neuber serta menetapkan radius minimum dasar alur.</p>
<h4>Poin bahasan</h4>
<p>Radius fillet dasar alur r (mm); konstanta Neuber &radic;a; sensitivitas takik q = 1/(1 + &radic;a/&radic;r); chamfer dasar pasak untuk menghindari gangguan radius r.</p>
<h4>Definisi &amp; notasi</h4>
<p>Menurut DIN 6885-1 dan praktik manufaktur, radius dasar alur umumnya r = 0,16&ndash;0,6 mm (tergantung ukuran pasak) dan sudut bawah pasak harus di-chamfer agar pasak tidak bertumpu di atas radius r. Faktor lelah K<sub>f</sub> = 1 + q(K<sub>t</sub> &minus; 1).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan radius dasar alur r (misal r = 0,02&middot;d atau sesuai batas DIN 6885-1). 2) Hitung q = 1/(1 + &radic;a/&radic;r) untuk baja poros. 3) Pastikan ukuran chamfer pada sisi bawah pasak lebih besar dari r agar pasak duduk rata di dasar alur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Alur pasak di poros baja AISI 1045 (S<sub>ut</sub> = 630 MPa, &radic;a = 0,35 mm<sup>1/2</sup>) punya r = 0,80 mm (&radic;r = 0,894 mm<sup>1/2</sup>) dan K<sub>t</sub> = 2,14. Sensitivitas takik q = 1/(1 + 0,35/0,894) = 0,719. Maka K<sub>f</sub> = 1 + 0,719(2,14 &minus; 1) = 1,82. Jika pisau frais tumpul memberi sudut tajam r = 0,10 mm, nilai K<sub>t</sub> melonjak drastis memicu retak lelah. Latihan: Berapa chamfer minimal pada sudut bawah pasak jika radius dasar alur adalah r = 0,60 mm?</p>
<h4>Batas Cakupan</h4>
<p>Aplikasi Neuber pada alur pasak; penurunan rumus Neuber umum ada di Buku 38.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 6.B; ke Subbab 6.D. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 6 &sect;6-10 (Pers. 6-34 &amp; 6-35) &amp; Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan sudut dasar alur tajam (r &approx; 0) atau membiarkan pasak tanpa chamfer mengganjal di atas radius dasar alur.</p>
  </details>

  <details>
  <summary><h3>D. Aturan Penjarakan Alur Pasak Minimal d/10 dari Bahu Poros</h3></summary>
<p><strong>Catatan:</strong> Mencegah penggabungan (superposisi) dua konsentrasi tegangan antara bahu bertangga poros dan ujung alur pasak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan jarak aman minimum antara ujung alur pasak dan awal fillet bahu poros di gambar kerja.</p>
<h4>Poin bahasan</h4>
<p>Superposisi K<sub>t</sub> bahu &times; K<sub>t</sub> alur pasak; aturan jarak aman &ge; d/10; alternatif pengurangan dampak bila ruang sangat sempit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika ujung alur pasak memotong atau terlalu dekat dengan fillet bahu poros, konsentrasi tegangan efektif dapat berlipat ganda mendekati K<sub>t,bahu</sub> &times; K<sub>t,alur</sub>. Aturan desain Shigley mewajibkan jarak ujung alur minimal d/10 dari bahu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ukur diameter dudukan d dan radius fillet bahu r<sub>bahu</sub>. 2) Tetapkan jarak bebas aksial s<sub>min</sub> = 0,10&middot;d (atau minimal 4&ndash;5 mm di poros kecil) dari akhir fillet bahu hingga awal alur pasak. 3) Geser atau perpendek alur bila melanggar batas ini.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros bertangga dari D = 50 mm ke d = 40 mm dengan fillet bahu r<sub>bahu</sub> = 2,0 mm. Jarak aman ujung alur pasak dari titik berakhirnya fillet (atau bahu) harus minimal d/10 = 40/10 = 4,0 mm. Dengan panjang hub L<sub>hub</sub> = 55 mm, alur pasak 45 mm dapat ditempatkan dengan jarak bebas 5 mm dari kedua ujung hub. Latihan: Apa konsekuensi kegagalan jika alur pasak ditabrakkan langsung ke bahu poros?</p>
<h4>Batas Cakupan</h4>
<p>Aturan tata letak alur pasak; desain bahu poros penuh dibahas di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 6.C; ke Subbab 6.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Mott et al. (2018), Ed. 6, Bab 12 &sect;12-4.</p>
<h4>Kesalahan umum</h4>
<p>Memanjangkan alur pasak melewati bahu poros hanya untuk mengejar panjang pasak tambahan tanpa menyadari bahaya patah lelah di bahu.</p>
  </details>

  <details>
  <summary><h3>E. Teknik Pemesinan Alur Hub (Broaching vs Slotting) dan Kontrol Kesimetrian</h3></summary>
<p><strong>Catatan:</strong> Mengulas metode pembuatan alur pasak di lubang dalam hub serta toleransi kesimetrian yang mencegah pasak miring.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih proses broaching atau slotting sesuai volume produksi serta memeriksa kesimetrian alur terhadap sumbu lubang.</p>
<h4>Poin bahasan</h4>
<p>Broaching (produksi massal, presisi tinggi); slotting/shaping (satuan/diameter besar); wire EDM; toleransi kesimetrian dan paralelisme alur.</p>
<h4>Definisi &amp; notasi</h4>
<p>Penyimpangan kesimetrian alur e<sub>sym</sub> menyebabkan pasak menerima beban puntir diagonal dan hanya berkontak di dua sudut berseberangan, mengurangi luas efektif tumpu.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih keyway broaching untuk lubang standar produksi menengah-tinggi karena permukaan halus dan konsisten. 2) Gunakan slotting atau wire EDM untuk hub besar atau material keras. 3) Tetapkan toleransi kesimetrian alur hub sesuai standar DIN 6885.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub roda gigi baja berlubang &Oslash;40H7 dengan alur lebar 12JS9 (toleransi &plusmn;0,0215 mm) dibuat dengan mesin broach. Jika terjadi pergeseran simetri alur sebesar 0,15 mm, pasak 12 mm tidak dapat masuk ke alur hub dan poros tanpa digerinda paksa. Latihan: Mengapa proses broaching tidak ekonomis untuk pembuatan 1 buah hub berlubang &Oslash;150 mm?</p>
<h4>Batas Cakupan</h4>
<p>Proses manufaktur alur hub; spesifikasi simbol toleransi GD&amp;T lengkap dibahas di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 6.D; ke Bab 7. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Membuat alur hub dengan kikir tangan pada perbaikan darurat yang merusak kelurusan sisi alur dan memicu keausan cepat.</p>
  </details>
</details>

<details>
<summary><h2>Bab 7: Pemilihan Suaian Alur Pasak dan Kesalahan Toleransi yang Lazim</h2></summary>
<p><strong>Catatan:</strong> Mengatur toleransi lebar pasak dan alur menurut standar DIN 6885-1 / ISO 286, mencegah backlash impak, serta prosedur inspeksi alur aus.</p>
  <details>
  <summary><h3>A. Sistem Suaian Pasak Paralel ISO: Free Fit, Normal Fit, dan Tight Fit</h3></summary>
<p><strong>Catatan:</strong> Memilih kelas toleransi lebar alur poros (N9, P9) dan lebar alur hub (JS9, D10, P9) terhadap pasak standar h9.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan pasangan toleransi lebar alur poros-pasak-hub sesuai jenis beban dan kebutuhan bongkar-pasang.</p>
<h4>Poin bahasan</h4>
<p>Toleransi pasak h9; tiga kelas DIN 6885-1: free fit (sliding, H9/D10), normal/close fit (N9/JS9), tight fit (P9/P9); tabel deviasi mikrometer.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pasak standar dipasok dengan toleransi lebar h9 (0 hingga &minus;IT9). Untuk pasak 12 mm (IT9 = 43 &mu;m): h9 = 0/&minus;43 &mu;m; N9 = 0/&minus;43 &mu;m (suaian pas-ketat); JS9 = &plusmn;21,5 &mu;m (transisi); D10 = +50/+120 &mu;m (luncur).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan apakah hub statis, sering dibongkar, atau menerima beban bolak-balik. 2) Pilih tight fit (poros P9, hub P9) untuk beban bolak-balik/kejut agar tidak ada celah. 3) Pilih normal fit (N9/JS9) untuk perakitan umum dan free fit (H9/D10) untuk pasak luncur.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk pasak 12&times;8 mm (h9 = 11,957&ndash;12,000 mm) pada gearbox beban bolak-balik, dipilih suaian ketat P9 di poros (&minus;18/&minus;61 &mu;m &rarr; 11,939&ndash;11,982 mm) dan P9 pada hub. Interferensi lebar maksimum = 12,000 &minus; 11,939 = +0,061 mm (61 &mu;m), menjamin nol backlash. Latihan: Mengapa kombinasi D10/h9 memberi celah minimum +50 &mu;m?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada toleransi alur pasak; sistem suaian silinder ISO lengkap dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 6.E; ke Subbab 7.B. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Juvinall &amp; Marshek (2020), Ed. 7, Lampiran E.</p>
<h4>Kesalahan umum</h4>
<p>Memakai toleransi longgar D10 pada beban bolak-balik hingga pasak memukul dinding alur setiap pergantian putaran.</p>
  </details>

  <details>
  <summary><h3>B. Dampak Celah Berlebih (Backlash) pada Beban Bolak-Balik: Impak dan Fretting</h3></summary>
<p><strong>Catatan:</strong> Mengulas mekanisme kerusakan akibat celah samping antara pasak dan dinding alur pada aplikasi start-stop atau pembalikan arah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kecepatan tumbukan sudut dan faktor pengganda beban akibat backlash alur pasak.</p>
<h4>Poin bahasan</h4>
<p>Backlash sudut &Delta;&theta;; energi kinetik tumbukan; kelelahan impak; korosi fretting akibat mikroselip bolak-balik.</p>
<h4>Definisi &amp; notasi</h4>
<p>Celah samping total &Delta;b (&mu;m) memberi sudut main bebas &Delta;&theta; = &Delta;b/(d/2) rad; saat torsi berbalik, hub berakselerasi melintasi celah &Delta;b dan menumbuk pasak hingga gaya dinamis berlipat hingga 2&ndash;3 kali torsi nominal.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung celah maksimum &Delta;b<sub>maks</sub> dari toleransi alur dan pasak. 2) Konversi menjadi sudut bebas &Delta;&theta; = 2&Delta;b/d. 3) Bila beban bersifat bolak-balik (reversing), wajib pakai suaian pasak P9/P9 atau beralih ke shrink-fit/splines.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros d = 40 mm memakai alur longgar dengan celah total &Delta;b = 0,16 mm. Sudut backlash adalah &Delta;&theta; = 0,16/20 = 0,008 rad = 0,46&deg;. Pada 1.450 rpm dengan siklus maju-mundur 20 kali per menit, benturan berulang menyebabkan dinding alur memuai plastis (wallowing) dan oksidasi serbuk merah (fretting). Latihan: Hitung sudut backlash dalam derajat jika celah diperkecil menjadi 0,02 mm.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme dampak backlash alur pasak; analisis keausan umum ada di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 7.A; ke Subbab 7.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10 &amp; &sect;10.12; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan backlash saat memasang hub kopling motor servo hingga akurasi posisi hilang dan pasak cepat hancur.</p>
  </details>

  <details>
  <summary><h3>C. Kesalahan Kedalaman Alur (t1, t2) akibat Referensi Pengukuran yang Keliru</h3></summary>
<p><strong>Catatan:</strong> Mengidentifikasi kesalahan klasik di bengkel pemesinan dalam mengukur kedalaman alur pasak dari puncak diameter silinder.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung dimensi ukur langsung dari dasar alur ke sisi seberang poros (d &minus; t<sub>1</sub>) maupun lubang hub (d + t<sub>2</sub>).</p>
<h4>Poin bahasan</h4>
<p>Tinggi busur sagitta h<sub>busur</sub>; ukuran cek poros (d &minus; t<sub>1</sub>); ukuran cek hub (d + t<sub>2</sub>); celah puncak (top clearance).</p>
<h4>Definisi &amp; notasi</h4>
<p>Kedalaman t<sub>1</sub> pada tabel DIN 6885-1 diukur dari puncak busur luar poros (bukan dari tepi sayatan datar di samping alur). Tinggi busur tepi alur adalah s = (d &minus; &radic;(d&sup2; &minus; b&sup2;))/2. Dimensi inspeksi langsung poros adalah H<sub>poros</sub> = d &minus; t<sub>1</sub> dan lubang hub adalah H<sub>hub</sub> = d + t<sub>2</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil d, b, t<sub>1</sub>, dan t<sub>2</sub> dari standar. 2) Hitung tinggi busur s = (d &minus; &radic;(d&sup2; &minus; b&sup2;))/2 sebagai koreksi bila mengukur dari tepi alur. 3) Cantumkan dimensi inspeksi H<sub>poros</sub> = d &minus; t<sub>1</sub> dan H<sub>hub</sub> = d + t<sub>2</sub> di gambar kerja.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada poros d = 40 mm dengan pasak 12&times;8 mm (t<sub>1</sub> = 5,0 mm, t<sub>2</sub> = 3,3 mm), tinggi busur tepi alur adalah s = (40 &minus; &radic;(40&sup2; &minus; 12&sup2;))/2 = (40 &minus; 38,158)/2 = 0,921 mm. Jika operator menyentuhkan pisau ke tepi alur lalu turun 5,0 mm, kedalaman aktual dari puncak menjadi 5,921 mm (terlalu dalam 0,92 mm!). Ukuran cek yang benar dari sisi bawah poros adalah 40 &minus; 5,0 = 35,0 mm. Latihan: Hitung dimensi ukur H<sub>hub</sub> = d + t<sub>2</sub> untuk hub tersebut.</p>
<h4>Batas Cakupan</h4>
<p>Metodologi dimensi alur di gambar kerja; standar GD&amp;T penuh di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 7.B; ke Subbab 7.D. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menetapkan referensi kedalaman alur dari tepi bukaan alur hingga pasak tenggelam terlalu dalam dan luas tumpu hub berkurang.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan Posisi Sudut, Kelurusan Aksial, dan Penjepitan Pasak saat Perakitan</h3></summary>
<p><strong>Catatan:</strong> Mengulas dampak penyimpangan paralelisme dan kesegajajaran sudut (skew) alur pasak terhadap perakitan hub.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan batas toleransi kelurusan alur dan mengevaluasi penyebab pasak terjepit saat hub ditekan masuk.</p>
<h4>Poin bahasan</h4>
<p>Kesalahan skew sudut; penyimpangan kelurusan aksial; penumpukan toleransi pada pasak ganda 90&deg;; prosedur uji pasak (try-fit).</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika alur hub miring sebesar &Delta;y sepanjang L<sub>hub</sub> melebihi celah suaian samping, pasak akan terjepit (binding) dan mencongkel dinding alur saat perakitan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pastikan alur poros dan hub sejajar sumbu dalam batas ~0,02&ndash;0,05 mm per 100 mm panjang. 2) Uji masuk pasak ke alur poros dan hub secara terpisah sebelum merakit komponen. 3) Gunakan pelumas perakitan tipis pada sisi pasak saat menekan hub.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah hub panjang 80 mm punya penyimpangan kelurusan alur 0,08 mm sepanjang hub, sedangkan celah maksimum suaian normal (N9/JS9) hanya 0,043 mm. Akibatnya hub macet di tengah jalan saat ditekan masuk dan merusak tepi alur. Latihan: Mengapa pada pasak ganda 90&deg; penyimpangan sudut antar-alur sebesar 0,5&deg; membuat hanya satu pasak yang menumpu?</p>
<h4>Batas Cakupan</h4>
<p>Kontrol geometri pemesinan alur; teknik inspeksi metrologi lengkap di rumpun Metrologi.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 7.C; ke Subbab 7.E. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Memaksa menekan hub dengan dongkrak hidrolik ketika terasa macet pada pasak tanpa memeriksa kesegajajaran alur lebih dulu.</p>
  </details>

  <details>
  <summary><h3>E. Prosedur Inspeksi Alur Pasak Aus dan Kriteria Penggantian Komponen</h3></summary>
<p><strong>Catatan:</strong> Memberikan panduan lapangan untuk menilai kelayakan pakai ulang poros dan hub beralur pasak setelah dibongkar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengukur pemuaian alur (keyway widening), mendeteksi retak sudut alur, dan memutuskan apakah komponen harus diganti atau direkondisi.</p>
<h4>Poin bahasan</h4>
<p>Pengukuran lebar alur dengan gauge blok/mikrometer dalam; inspeksi retak sudut (MPI/PT); kriteria batas aus; larangan pengelasan alur tanpa perlakuan panas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Batas toleransi aus praktis: jika pelebaran alur melampaui kelas D10 + 0,10 mm atau terdapat deformasi plastis/takik di sudut dasar alur, poros tidak layak pakai ulang tanpa pemesinan ulang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bersihkan alur dari serpihan logam dan karat fretting. 2) Ukur lebar alur di tiga titik (ujung depan, tengah, ujung belakang) dan bandingkan dengan toleransi gambar. 3) Lakukan uji penetrant (ASTM E165) atau partikel magnetik (ASTM E1444) di sudut ujung alur untuk mendeteksi retak lelah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hasil inspeksi poros &Oslash;50 mm menunjukkan alur 14 mm telah melebar di bagian ujung masuk menjadi 14,35 mm (batas atas P9 = 13,982 mm, D10 = 14,120 mm) dan pasak terlihat berlekuk 0,4 mm. Keputusan: pasak wajib dibuang, poros tidak boleh langsung dipasang pasak baru 14 mm karena akan memukul hebat. Opsi perbaikan dibahas di Bab 17. Latihan: Mengapa menambal alur pasak poros baja karbon sedang (AISI 1045) dengan las listrik biasa sangat berbahaya?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 7; perbaikan alur aus dibahas lengkap di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 7.D; ke Bab 8. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti hanya pasak yang patah/aus tanpa mengukur lebar alur poros dan hub yang ternyata sudah melebar plastis.</p>
  </details>
</details>

<details>
<summary><h2>Bab 8: Pin Silindris, Pin Tirus, dan Pin Pengaman Torsi (Shear Pins)</h2></summary>
<p><strong>Catatan:</strong> Membahas ikatan memakai pin melintang (cross-pin), analisis geser ganda, perancangan sekering torsi (shear pin), serta efek lubang pada kelelahan poros.</p>
  <details>
  <summary><h3>A. Klasifikasi Pin Mesin: Dowel Pin, Taper Pin, Spring Pin, dan Grooved Pin</h3></summary>
<p><strong>Catatan:</strong> Membedakan empat jenis pin pengikat mekanis berdasar fungsi pemosisian, transmisi torsi ringan, dan peredaman kejut.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih jenis pin yang tepat (ISO 2338, ISO 2339, ISO 8752) sesuai kebutuhan presisi lubang dan kemampuan bongkar-pasang.</p>
<h4>Poin bahasan</h4>
<p>Dowel pin silindris keras (ISO 2338); taper pin tirus 1:50 (ISO 2339); spring/slotted roll pin (ISO 8752); grooved pin; aplikasi aksial vs torsi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dowel pin membutuhkan lubang reamer presisi (H7/m6) untuk lokasi akurat; taper pin (ketirusan 1:50 pada diameter) mengunci diri tanpa merusak lubang saat bongkar-pasang berulang; spring pin elastis menyerap toleransi lubang bor biasa.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan apakah pin berfungsi sebagai pengunci lokasi (dowel), pemindah torsi ringan/sedang (taper/spring pin), atau sekering pengaman (shear pin). 2) Pilih tipe pin sesuai kemampuan mesin pembuat lubang (reamer tirus vs bor standar). 3) Cek batas diameter pin maksimum (&le; d/4&ndash;d/3) agar tidak membelah poros.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah tuas pengendali di poros &Oslash;20 mm memakai taper pin ISO 2339 berdiameter nominal (ujung kecil) d<sub>p</sub> = 5 mm sepanjang 32 mm dengan lubang di-reamer tirus 1:50. Diameter ujung besar pin adalah 5 + 32/50 = 5,64 mm. Latihan: Mengapa spring pin berlubang (slotted roll pin) lebih disukai daripada dowel pin keras pada ikatan dengan beban kejut ringan dan lubang bor standar?</p>
<h4>Batas Cakupan</h4>
<p>Klasifikasi pin mesin; analisis geser ganda di Subbab 8.B.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 7.E; ke Subbab 8.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Tabel 7-5); Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memasukkan dowel pin keras ke dalam lubang hasil bor biasa tanpa di-reamer hingga pin macet atau melonggar.</p>
  </details>

  <details>
  <summary><h3>B. Analisis Tegangan Geser Ganda (Double Shear) pada Sambungan Cross-Pin</h3></summary>
<p><strong>Catatan:</strong> Menurunkan kapasitas torsi pin melintang yang menembus diameter d hingga bekerja pada dua bidang geser.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung diameter pin d<sub>p</sub> dari torsi desain T<sub>d</sub>, diameter d d, dan geser izin pin.</p>
<h4>Poin bahasan</h4>
<p>Dua bidang geser di antarmuka (A<sub>tot</sub> = 2&middot;&pi;d<sub>p</sub>&sup2;/4); geser &tau; = 4T / (&pi;&middot;d&middot;d<sub>p</sub>&sup2;); batas rasio d<sub>p</sub>/d.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap ujung pin di antarmuka poros-hub memikul gaya F<sub>1</sub> = T/d (total gaya kopel 2F<sub>1</sub> = 2T/d). Dengan dua penampang geser berdiameter d<sub>p</sub>, geser rata-rata adalah &tau; = (2T/d) / (2&middot;&pi;d<sub>p</sub>&sup2;/4) = 4T / (&pi;&middot;d&middot;d<sub>p</sub>&sup2;).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung gaya per bidang geser F<sub>1</sub> = T<sub>d</sub>/d (atau gunakan rumus langsung &tau; = 4T<sub>d</sub>/(&pi;&middot;d&middot;d<sub>p</sub>&sup2;)). 2) Tentukan d<sub>p</sub> minimum dari &tau; &le; &tau;<sub>izin</sub> = 0,577&middot;S<sub>y,pin</sub>/n. 3) Cek rasio d<sub>p</sub>/d &le; 0,30 agar sisa penampang poros masih aman.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros d = 30 mm memindahkan torsi T<sub>d</sub> = 45 N&middot;m (45.000 N&middot;mm) melalui cross-pin baja AISI 1018 (S<sub>y</sub> = 370 MPa, n = 2,5 &rarr; &tau;<sub>izin</sub> = 85,4 MPa). Maka d<sub>p</sub>&sup2; = 4&times;45.000 / (&pi;&times;30&times;85,4) = 22,36 mm&sup2; &rarr; d<sub>p</sub> = 4,73 mm. Pilih pin standar d<sub>p</sub> = 5 mm (d<sub>p</sub>/d = 5/30 = 0,167 &le; 0,30, AMAN). Latihan: Hitung tumpu pin pada dinding poros jika panjang kontak efektif masing-masing sisi hub dianggap memadai, dan cek faktor aman aktual untuk d<sub>p</sub> = 5 mm.</p>
<h4>Batas Cakupan</h4>
<p>Analisis geser ganda cross-pin; desain pin putus terkalibrasi di Subbab 8.C.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 8.A; ke Subbab 8.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Lupa memasukkan faktor 2 bidang geser (memakai luas geser tunggal) hingga diameter pin menjadi terlalu besar dan melemahkan poros.</p>
  </details>

  <details>
  <summary><h3>C. Perancangan Shear Pin sebagai Sekering Torsi dengan Alur Pemutus Terarah</h3></summary>
<p><strong>Catatan:</strong> Merancang pin pengaman yang putus pada rentang torsi darurat yang presisi untuk melindungi transmisi mahal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung diameter leher alur shear pin dan memilih bushing keras (hardened bushing) agar lubang poros-hub tidak rusak saat pin putus.</p>
<h4>Poin bahasan</h4>
<p>Torsi putus target T<sub>putus</sub> = 1,5&ndash;2,0&middot;T<sub>nom</sub>; alur V/U melingkar pada bidang geser; kekuatan geser ultimit S<sub>su</sub> &approx; 0,6&ndash;0,75&middot;S<sub>ut</sub>; bushing baja keras.</p>
<h4>Definisi &amp; notasi</h4>
<p>Shear pin putus berdasar kekuatan geser ultimit S<sub>su</sub>, bukan S<sub>y</sub>: T<sub>putus</sub> = (&pi;/4)&middot;d<sub>neck</sub>&sup2;&middot;S<sub>su</sub>&middot;d (atau dikali 2 jika double shear, namun desain shear pin sering memakai single shear di radius R<sub>pin</sub> pada flensa agar mudah diganti). Variasi S<sub>ut</sub> material dijaga &plusmn;5&ndash;10%.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan torsi putus target T<sub>putus</sub> di atas torsi puncak start namun di bawah batas luluh poros/gigi. 2) Tempatkan shear pin pada flensa berjari-jari R<sub>pin</sub> atau di dalam bushing baja keras agar saat putus tidak menggerus lubang poros/hub. 3) Buat alur leher berdiameter d<sub>neck</sub> tepat di bidang batas geser.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kopling pengaman pada mesin pencampur berputar pada T<sub>nom</sub> = 250 N&middot;m; target putus darurat ditetapkan T<sub>putus</sub> = 450 N&middot;m memakai 1 buah shear pin kuningan C36000 (S<sub>su</sub> = 240 MPa) pada radius flensa R<sub>pin</sub> = 60 mm (single shear). Gaya geser putus F<sub>putus</sub> = 450.000/60 = 7.500 N. Luas leher pin A = 7.500/240 = 31,25 mm&sup2; &rarr; d<sub>neck</sub> = &radic;(4&times;31,25/&pi;) = 6,31 mm. Latihan: Mengapa shear pin dipasang di dalam selongsong (bushing) baja keras pada kedua flensa?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada perancangan shear pin; kopling torsi-limiter pegas/friksi dibahas di Buku 06.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 8.B; ke Subbab 8.D. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Memasang shear pin tanpa bushing keras hingga saat pin putus, ujung gesernya melukai dan melebarkan lubang flensa.</p>
  </details>

  <details>
  <summary><h3>D. Penentuan Diameter Pin Tirus (1:50) dan Gaya Dorong Pemasangan</h3></summary>
<p><strong>Catatan:</strong> Menghitung ukuran efektif pin tirus (ISO 2339 / ASME) pada bidang geser serta gaya ketukan pemasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung diameter rata-rata pin tirus di antarmuka poros-hub dan menghindari pemukulan berlebih yang membelah hub.</p>
<h4>Poin bahasan</h4>
<p>Ketirusan 1:50 (metrik) vs 1:48 (ASME, 1/4 in per ft); diameter efektif pada antarmuka poros d<sub>ef</sub>; batas kekuatan tarik dinding hub.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pin tirus ISO 2339 diukur berdasar diameter ujung kecil d<sub>kecil</sub>, hingga di posisi jarak x dari ujung kecil diameternya adalah d(x) = d<sub>kecil</sub> + x/50. Pada antarmuka poros-hub, d<sub>ef</sub> = d<sub>tengah</sub> &approx; d<sub>kecil</sub> + L<sub>hub</sub>/100.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan panjang total pin tirus sedikit melebihi diameter luar hub (atau rata permukaan bila dipasang di lubang buntu/tersembunyi). 2) Gunakan d<sub>ef</sub> di antarmuka guna menghitung geser. 3) Reamer lubang (poros dan hub dirakit lebih dulu) agar kedua lubang segaris.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub berdiameter luar 50 mm di poros d = 25 mm dikunci memakai taper pin ISO 2339 No. 6 (d<sub>kecil</sub> = 6,0 mm, panjang L = 55 mm). Diameter efektif di kedua antarmuka poros-hub (x = 15 mm dan x = 40 mm) masing-masing adalah 6,30 mm dan 6,80 mm (rata-rata 6,55 mm). Latihan: Mengapa lubang pin tirus di poros dan hub harus di-reamer saat kedua komponen sudah terpasang pada posisi akhirnya?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada geometri dan pemasangan pin tirus.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 8.C; ke Subbab 8.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Tabel 7-5); Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti pin tirus di hub yang sudah terpasang dengan pin dari hub lain tanpa me-reamer ulang hingga pin tidak sejajar.</p>
  </details>

  <details>
  <summary><h3>E. Risiko Kelelahan Lubang Cross-Pin pada Poros dan Teknik Penanggulangannya</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi konsentrasi tegangan parah akibat lubang melintang di poros berputar dan cara mengurangi dampaknya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung pengurangan kekuatan lentur-torsi poros akibat lubang cross-pin serta memilih posisi aman di poros.</p>
<h4>Poin bahasan</h4>
<p>Konsentrasi tegangan lubang melintang (K<sub>t</sub> &approx; 2,0&ndash;3,0 berdasar luas neto); pengurangan momen inersia I<sub>neto</sub>; penempatan di zona M(x) &approx; 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Lubang berdiameter d<sub>p</sub> menembus poros berdiameter d mengurangi luas penampang dan momen inersia lentur/polar sekaligus menimbulkan K<sub>t</sub> lentur ~2,2&ndash;2,8 dan K<sub>ts</sub> torsi ~2,0&ndash;2,5 (Lampiran A-15-12 Shigley).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jangan pernah mengebor lubang cross-pin di tengah poros yang memikul momen lentur tinggi. 2) Tempatkan lubang cross-pin hanya di ujung bebas poros (overhang kecil dekat ujung tanpa beban lentur besar) atau alihkan ke pasak/shrink-fit. 3) Haluskan tepi lubang (deburr/chamfer) dan gunakan pin bersuaian tekan ringan untuk mengurangi gerak mikro.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros &Oslash;30 mm dibor lubang cross-pin d<sub>p</sub> = 6 mm (d<sub>p</sub>/d = 0,20). Pengurangan momen inersia lentur sekitar 27% dan K<sub>t</sub> = 2,40 membuat tegangan puncak lentur meningkat menjadi ~2,40/(1 &minus; 0,27) = 3,29 kali poros pejal! Karena itu, ikatan cross-pin hanya diizinkan di poros torsi murni berkecepatan rendah atau di ujung bebas poros. Latihan: Mengapa memindahkan pengikat ke flensa ujung dengan shear pin menghilangkan bahaya lubang melintang di batang poros?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 8; splines lurus dibahas di Bab 9.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 8.D; ke Bab 9. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Lampiran A-15 (Grafik A-15-12 &amp; A-15-13) &amp; Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Mengebor lubang cross-pin besar tepat di sebelah bahu bantalan yang memikul momen lentur tinggi hingga poros cepat patah lelah.</p>
  </details>
</details>

<details>
<summary><h2>Bab 9: Splines Lurus Bersisi Paralel (DIN ISO 14 / SAE)</h2></summary>
<p><strong>Catatan:</strong> Menguraikan mekanika, standar geometri, metode pemusatan, kapasitas torsi, serta aplikasi sliding splines di poros bersisi lurus.</p>
  <details>
  <summary><h3>A. Prinsip Transmisi Torsi Multi-Gigi dan Keunggulan Splines atas Pasak Tunggal</h3></summary>
<p><strong>Catatan:</strong> Menguraikan alasan integrasi banyak gigi langsung di poros memberi kapasitas torsi jauh lebih tinggi dan konsentrasi tegangan lebih merata.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membandingkan splines terhadap pasak paralel dari segi luas tumpu efektif, keseimbangan massa, dan kekakuan puntir.</p>
<h4>Poin bahasan</h4>
<p>Gigi terintegrasi di poros (external splines) dan lubang hub (internal splines); distribusi beban simetris keliling; minim eksentrisitas.</p>
<h4>Definisi &amp; notasi</h4>
<p>Berbeda dengan pasak tunggal yang memusatkan seluruh gaya F = 2T/d pada satu sisi, splines membagi torsi ke z buah gigi simetris di sekeliling poros hingga tidak menimbulkan gaya reaksi samping tak seimbang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi apakah torsi desain melampaui batas pasak tunggal (L &gt; 1,5d) atau terdapat beban kejut bolak-balik berat. 2) Pertimbangkan splines untuk aplikasi yang juga menuntut pergeseran aksial halus (sliding gear). 3) Bandingkan biaya pemesinan hobbing/broaching splines terhadap kebutuhan teknis.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada poros transmisi truk berdiameter 50 mm dengan panjang hub 45 mm, satu pasak paralel DIN 6885-1 (14&times;9 mm) hanya aman memikul sekitar 380 N&middot;m, sedangkan splines lurus 8-gigi (seri sedang) pada diameter dan panjang sama mampu memikul lebih dari 1.200 N&middot;m dengan kesentrisan sempurna. Latihan: Sebutkan 2 alasan mengapa splines tetap lebih mahal daripada pasak paralel untuk produksi satuan.</p>
<h4>Batas Cakupan</h4>
<p>Pengantar splines; perbandingan lengkap dengan shrink-fit di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 8.E; ke Subbab 9.B. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan splines mahal pada aplikasi konveyor lambat berkecepatan konstan yang sebenarnya cukup aman memakai satu pasak paralel.</p>
  </details>

  <details>
  <summary><h3>B. Geometri Splines Sisi Lurus Seri Ringan, Sedang, dan Berat (DIN ISO 14 / SAE)</h3></summary>
<p><strong>Catatan:</strong> Membaca parameter standar splines bersisi paralel: jumlah gigi z, diameter dalam d, diameter luar D, dan lebar gigi b.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca notasi standar DIN ISO 14 (misal 8 &times; 36 &times; 40) serta memilih seri ringan atau sedang sesuai tipe beban.</p>
<h4>Poin bahasan</h4>
<p>Notasi z &times; d &times; D (DIN ISO 14); tinggi gigi h = (D &minus; d)/2; jumlah gigi standar z = 6, 8, 10 (DIN) atau 4, 6, 10, 16 (SAE); seri ringan vs sedang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada DIN ISO 14, penunjukan splines ditulis z &times; d &times; D (misal 8 &times; 36 &times; 40 berarti z = 8 gigi, diameter dalam d = 36 mm, diameter luar D = 40 mm, tinggi gigi nominal 2,0 mm, lebar alur/gigi b = 7 mm). Diameter rata-rata d<sub>m</sub> = (D + d)/2.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan perkiraan diameter d minimum dari kekuatan puntir poros (d<sub>min</sub>). 2) Pilih profil standar DIN ISO 14 seri ringan (untuk torsi rendah/sliding) atau seri sedang (untuk torsi tinggi). 3) Catat nilai z, d, D, dan b dari standar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Splines DIN ISO 14 seri sedang berkode 8 &times; 36 &times; 42 punya z = 8 gigi, diameter dalam d = 36 mm, diameter luar D = 42 mm, dan lebar gigi b = 7 mm. Tinggi gigi radial teoritis adalah (42 &minus; 36)/2 = 3,0 mm dan diameter rata-rata d<sub>m</sub> = (42 + 36)/2 = 39 mm. Latihan: Tentukan nilai d<sub>m</sub> dan tinggi gigi teoritis untuk profil DIN ISO 14 seri ringan 6 &times; 28 &times; 32.</p>
<h4>Batas Cakupan</h4>
<p>Geometri dasar splines lurus; metode pemusatan di Subbab 9.C.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 9.A; ke Subbab 9.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur diameter nominal kekuatan poros dari diameter luar D alih-alih diameter dalam (akar) d hingga poros menjadi terlalu lemah.</p>
  </details>

  <details>
  <summary><h3>C. Metode Pemusatan (Centering): Minor Diameter Fit vs Side Fit</h3></summary>
<p><strong>Catatan:</strong> Mengulas dua cara mengatur kelonggaran dan kontak pemusatan sumbu antara poros splines dan hub.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih pemusatan diameter dalam (minor diameter centering) atau pemusatan sisi gigi (side/flank centering) sesuai akurasi putaran.</p>
<h4>Poin bahasan</h4>
<p>Pemusatan diameter dalam (DIN ISO 14 baku); pemusatan sisi gigi; kelonggaran diameter luar D; kendala pemesinan alur keras.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada minor diameter centering, sumbu hub dikonsentriskan oleh suaian rapat pada diameter dalam d (bisa digerinda presisi setelah heat treatment), sementara diameter luar D dan sisi gigi punya celah kecil. Pada side centering, sisi gigi yang memusatkan hub sekaligus memikul torsi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih pemusatan diameter dalam (minor diameter centering) untuk kecepatan putar tinggi atau hub yang dikeraskan (case-hardened) karena diameter d mudah digerinda presisi (internal grinding). 2) Pilih pemusatan sisi gigi (side fit) untuk produksi berbiaya lebih rendah di kecepatan rendah-sedang tanpa gerinda lanjut.</p>
<h4>Contoh &amp; latihan</h4>
<p>Roda gigi gearbox berkecepatan 2.400 rpm memakai splines DIN ISO 14 seri 8 &times; 36 &times; 42 dengan pemusatan diameter dalam (H7/g6 pada d = 36 mm) setelah karburisasi dan penggerindaan, memberi runout radial di bawah 0,015 mm. Latihan: Mengapa pemusatan diameter luar (major diameter centering) jarang dipakai pada splines lurus yang dikeraskan?</p>
<h4>Batas Cakupan</h4>
<p>Pemusatan splines lurus; perbandingan dengan flank centering involute di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 9.B; ke Subbab 9.D. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Mencoba memusatkan hub pada diameter dalam dan sisi gigi (over-constrained) hingga komponen tidak bisa dirakit.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan Kapasitas Torsi: Tegangan Geser Gigi dan Tekanan Tumpu dengan Km</h3></summary>
<p><strong>Catatan:</strong> Menghitung kapasitas torsi aman splines lurus berdasar tekanan tumpu sisi gigi (bearing pressure) dan geser akar gigi dengan faktor distribusi beban.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi panjang kontak splines L terhadap tekanan tumpu izin dan geser akar memakai faktor efektivitas gigi K<sub>m</sub>.</p>
<h4>Poin bahasan</h4>
<p>Faktor distribusi beban antar gigi K<sub>m</sub> (umumnya 0,75); tinggi kontak efektif h<sub>ef</sub> (memperhitungkan chamfer gigi); tumpu &sigma;<sub>b</sub>; geser &tau;.</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena toleransi jarak bagi (pitch error), tidak semua z gigi memikul beban serentak penuh; umumnya dipakai faktor efektivitas K<sub>m</sub> = 0,75 (yaitu hanya 75% dari z gigi dianggap aktif penuh). Tekanan tumpu sisi gigi: p<sub>b</sub> = 2T / (K<sub>m</sub>&middot;z&middot;h<sub>ef</sub>&middot;d<sub>m</sub>&middot;L) &le; p<sub>b,izin</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung d<sub>m</sub> = (D + d)/2 dan tinggi kontak efektif h<sub>ef</sub> = (D &minus; d)/2 &minus; 2&middot;c<sub>chamfer</sub>. 2) Terapkan faktor K<sub>m</sub> = 0,75 (atau sesuai standar aplikasi). 3) Cek tekanan tumpu p<sub>b</sub> terhadap batas izin (misal 40&ndash;70 MPa untuk sliding di bawah beban ringan, 100&ndash;150 MPa untuk ikatan diam terlumasi) serta cek geser akar gigi &tau; = 2T / (K<sub>m</sub>&middot;z&middot;b&middot;d&middot;L).</p>
<h4>Contoh &amp; latihan</h4>
<p>Splines DIN ISO 14 (8 &times; 36 &times; 42, b = 7 mm, d<sub>m</sub> = 39 mm) dengan chamfer hingga h<sub>ef</sub> = 2,2 mm dan panjang kontak L = 40 mm memikul torsi T = 950 N&middot;m (950.000 N&middot;mm). Memakai K<sub>m</sub> = 0,75: tekanan tumpu p<sub>b</sub> = 2&times;950.000 / (0,75&times;8&times;2,2&times;39&times;40) = 92,27 MPa (aman untuk ikatan diam baja-baja terlumasi &le; 120 MPa). Tegangan geser akar pada d = 36 mm: &tau; = 2&times;950.000 / (0,75&times;8&times;7&times;36&times;40) = 31,42 MPa. Latihan: Hitung L minimum jika splines ini harus memikul torsi saat bergeser (p<sub>b,izin</sub> = 45 MPa).</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan dasar kapasitas statik-kuasi; kelelahan spline kompleks di tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 9.C; ke Subbab 9.E. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Juvinall &amp; Marshek (2020), Ed. 7, Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengasumsikan 100% seluruh gigi (K<sub>m</sub> = 1,0) membagi torsi secara merata sempurna tanpa faktor ketakseragaman pitch.</p>
  </details>

  <details>
  <summary><h3>E. Aplikasi Sliding Splines dan Analisis Gaya Gesek Aksial saat Bergeser</h3></summary>
<p><strong>Catatan:</strong> Menghitung gaya dorong aksial untuk menggeser kopling atau poros teleskopik bersplines saat torsi bekerja.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan koefisien gesek dan gaya aktuator penggeser serta memilih pelumasan/pelapisan gigi guna mencegah keausan.</p>
<h4>Poin bahasan</h4>
<p>Gaya gesek aksial F<sub>a</sub> = &mu;&middot;2T/d<sub>m</sub>; batas panjang kontak L/d<sub>m</sub> &ge; 1,0&ndash;1,5 guna mencegah macet; perlakuan permukaan (karburisasi, nitriding, PTFE/MoS<sub>2</sub>).</p>
<h4>Definisi &amp; notasi</h4>
<p>Saat mentransmisikan torsi T pada diameter rata-rata d<sub>m</sub>, total gaya normal pada seluruh sisi gigi adalah F<sub>N</sub> = 2T/d<sub>m</sub>. Gaya gesek yang melawan pergeseran aksial adalah F<sub>a</sub> = &mu;&middot;F<sub>N</sub> = 2&mu;T/d<sub>m</sub> (tidak bergantung pada jumlah gigi z!).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung gaya gesek aksial F<sub>a</sub> = 2&mu;T/d<sub>m</sub> memakai &mu; = 0,10&ndash;0,15 (terlumasi oli/grease) atau 0,20&ndash;0,30 (kering/aus). 2) Pastikan panjang hub splines minimal 1,0&ndash;1,5&times;d<sub>m</sub> agar tidak miring (cocking). 3) Rancang mekanisme pelumasan gemuk (grease nipple) dan seal penahan debu pada sliding splines.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros kardans/teleskopik dengan splines d<sub>m</sub> = 45 mm mentransmisikan torsi T = 600 N&middot;m saat suspensi bergerak memanjang-memendek (&mu; = 0,12 terlumasi gemuk EP). Gaya gesek aksial yang diteruskan ke bantalan penyangga adalah F<sub>a</sub> = 2&times;0,12&times;600.000/45 = 3.200 N = 3,2 kN. Jika gemuk mengering (&mu; = 0,30), gaya aksial melonjak menjadi 8,0 kN! Latihan: Mengapa jumlah gigi z tidak mengubah besar total gaya gesek aksial teoritis?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 9; splines involute dibahas di Bab 10.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 9.D; ke Bab 10. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan gaya dorong aksial akibat gesekan sliding splines saat memilih bantalan aksial pada ujung poros.</p>
  </details>
</details>

<details>
<summary><h2>Bab 10: Splines Involute Pengantar (DIN 5480 &amp; ISO 4156 / ANSI B92.1)</h2></summary>
<p><strong>Catatan:</strong> Memperkenalkan profil gigi involute untuk transmisi daya padat, cara membaca notasi standar, prinsip self-centering, dan perhitungan kekuatan dasarnya.</p>
  <details>
  <summary><h3>A. Keunggulan Profil Involute Sudut Tekan 30&deg;, 37,5&deg;, dan 45&deg; atas Gigi Lurus</h3></summary>
<p><strong>Catatan:</strong> Mengulas bagaimana profil kurva involute dan dasar gigi lebar meningkatkan kekuatan akar gigi sekaligus memusatkan sumbu.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengulas hubungan antara sudut tekan &alpha; (30&deg;, 37,5&deg;, 45&deg;) dengan kekuatan akar gigi, gaya pemisah radial, dan kemampuan pemesinan hobbing.</p>
<h4>Poin bahasan</h4>
<p>Profil involute pendek (stub tooth); sudut tekan 30&deg; (paling umum DIN 5480), 37,5&deg;, dan 45&deg;; akar gigi lebar &amp; fillet mulus; pemesinan hobbing kontinu.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada sudut tekan &alpha; = 30&deg;&ndash;45&deg;, pangkal gigi jauh lebih lebar daripada ujung gigi hingga tegangan lentur dan geser akar turun drastis (K<sub>t</sub> akar rendah). Selain itu, komponen gaya radial F<sub>r</sub> = F<sub>t</sub>&middot;tan(&alpha;) memusatkan hub (self-centering) saat torsi bekerja.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih sudut tekan 30&deg; sebagai standar umum DIN 5480 / ISO 4156 untuk keseimbangan kapasitas torsi dan gaya sebar radial rendah. 2) Gunakan 37,5&deg; atau 45&deg; untuk modul halus dan hub berdinding cukup tebal yang butuh pemusatan kuat. 3) Hindari 45&deg; di hub dinding tipis karena gaya radial F<sub>r</sub> = F<sub>t</sub>&middot;tan(45&deg;) = F<sub>t</sub> besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk gaya tangensial total F<sub>t</sub> = 20 kN, splines involute 30&deg; memberi gaya sebar radial F<sub>r</sub> = 20&times;tan(30&deg;) = 11,55 kN, sedangkan sudut tekan 45&deg; memberi F<sub>r</sub> = 20&times;tan(45&deg;) = 20,0 kN (+73% tegangan tarik hoop pada dinding hub). Latihan: Mengapa splines involute dapat diproduksi lebih cepat dan akurat daripada splines lurus dengan mesin hobbing?</p>
<h4>Batas Cakupan</h4>
<p>Pengantar profil involute splines; detail teori kurva involute roda gigi ada di Buku 09.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 9.E; ke Subbab 10.B. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai splines bersudut tekan 45&deg; di hub besi tuang berdinding tipis hingga gaya radial memecah dinding hub.</p>
  </details>

  <details>
  <summary><h3>B. Membaca Notasi Standar Splines Involute DIN 5480 dan ANSI B92.1</h3></summary>
<p><strong>Catatan:</strong> Menguraikan arti setiap angka dan huruf dalam penunjukan gambar teknik untuk poros (W) dan hub (N) bersplines involute.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menerjemahkan kode lengkap DIN 5480 dan ANSI B92.1 menjadi parameter modul m, diameter nominal d<sub>B</sub>, jumlah gigi z, dan kelas suaian.</p>
<h4>Poin bahasan</h4>
<p>Kode DIN 5480: W/N d<sub>B</sub> &times; m &times; z &times; kelas toleransi (contoh W 50 &times; 2 &times; 24 &times; 8f); diameter jarak bagi d = m&middot;z; sudut tekan baku 30&deg;.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada DIN 5480: W menandakan poros luar (Welle), N menandakan lubang dalam (Nabe); d<sub>B</sub> adalah diameter acuan nominal (mm), m adalah modul (mm), z adalah jumlah gigi, dan kode terakhir (misal 9H untuk hub, 8f untuk poros) menyatakan kualitas dan posisi toleransi ketebalan gigi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi komponen (W = poros, N = hub). 2) Ekstrak modul m dan jumlah gigi z guna menghitung diameter jarak bagi d = m&middot;z serta diameter dasar d<sub>b</sub> = d&middot;cos(&alpha;). 3) Pastikan pasangan toleransi (misal 9H/8f untuk geser atau 9H/8h untuk pas) serasi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Kode gambar kerja bertuliskan: DIN 5480 &ndash; W 50 &times; 2 &times; 24 &times; 8f. Artinya: poros splines involute sudut tekan 30&deg;, diameter acuan nominal d<sub>B</sub> = 50 mm, modul m = 2 mm, jumlah gigi z = 24 (diameter jarak bagi d = 2&times;24 = 48 mm, pergeseran profil menyesuaikan d<sub>B</sub> = 50 mm), kelas toleransi poros 8f. Latihan: Pada kode DIN 5480 &ndash; N 80 &times; 2,5 &times; 30 &times; 9H, hitung diameter jarak bagi d = m&middot;z dan sebutkan apakah komponen itu poros atau hub.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pembacaan notasi standar; tabel toleransi detail merujuk dokumen DIN 5480 / ISO 4156.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 10.A; ke Subbab 10.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Juvinall &amp; Marshek (2020), Ed. 7, Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan diameter nominal d<sub>B</sub> pada DIN 5480 mentah-mentah dengan diameter jarak bagi m&middot;z padahal DIN 5480 memakai pergeseran profil (profile shift) agar d<sub>B</sub> pas di ukuran bulat.</p>
  </details>

  <details>
  <summary><h3>C. Perhitungan Dasar Kekuatan Geser Pitch Diameter dan Tekanan Kontak Gigi</h3></summary>
<p><strong>Catatan:</strong> Melakukan verifikasi dimensi panjang aktif splines involute terhadap geser akar/pitch gigi dan tekanan tumpu sisi gigi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung geser pada diameter jarak bagi dan tekanan kontak sisi gigi memakai tinggi kerja efektif gigi.</p>
<h4>Poin bahasan</h4>
<p>Ketebalan gigi pada pitch circle s &approx; &pi;m/2; luas geser total A<sub>s</sub> = K<sub>m</sub>&middot;z&middot;s&middot;L; tinggi kerja gigi h<sub>w</sub> &approx; 0,9m&ndash;1,0m; faktor K<sub>m</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada diameter jarak bagi d = m&middot;z, tebal gigi nominal s &approx; &pi;m/2. Dengan panjang kontak L dan faktor distribusi beban K<sub>m</sub> (umumnya 0,75&ndash;0,80 karena akurasi hobbing lebih baik dari splines lurus), geser gigi pada pitch circle: &tau; = 2T / (K<sub>m</sub>&middot;z&middot;s&middot;d&middot;L) = 4T / (&pi;&middot;K<sub>m</sub>&middot;m&middot;z&middot;d&middot;L) dan tekanan tumpu p<sub>b</sub> = 2T / (K<sub>m</sub>&middot;z&middot;h<sub>w</sub>&middot;d&middot;L).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung d = m&middot;z dan s &approx; &pi;m/2. 2) Tetapkan tinggi kontak radial efektif h<sub>w</sub> &approx; 0,9&middot;m (untuk sudut tekan 30&deg; DIN 5480 stub profile). 3) Verifikasi p<sub>b</sub> dan &tau; dengan K<sub>m</sub> = 0,75 terhadap batas izin material.</p>
<h4>Contoh &amp; latihan</h4>
<p>Splines DIN 5480 (m = 2 mm, z = 24, d = 48 mm, s &approx; 3,14 mm, h<sub>w</sub> = 1,8 mm) dengan panjang kontak L = 35 mm memikul torsi T = 1.400 N&middot;m (1.400.000 N&middot;mm) dengan K<sub>m</sub> = 0,75. Tegangan geser pada pitch diameter: &tau; = 2&times;1.400.000 / (0,75&times;24&times;3,14&times;48&times;35) = 29,46 MPa. Tekanan tumpu sisi gigi: p<sub>b</sub> = 2&times;1.400.000 / (0,75&times;24&times;1,8&times;48&times;35) = 51,44 MPa (sangat aman untuk baja dikeraskan). Latihan: Berapa panjang minimum L jika p<sub>b,izin</sub> = 80 MPa?</p>
<h4>Batas Cakupan</h4>
<p>Verifikasi ukuran awal; analisis kelelahan kontak Hertzian lanjut di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 10.B; ke Subbab 10.D. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan rumus tinggi gigi penuh roda gigi (2,25m) sebagai tinggi tumpu efektif splines involute padahal splines memakai profil pendek (stub) sekitar 0,9m&ndash;1,0m.</p>
  </details>

  <details>
  <summary><h3>D. Pemusatan Sisi (Flank Centering) vs Diameter Utama dan Kontrol Backlash</h3></summary>
<p><strong>Catatan:</strong> Mengulas konsep pemusatan pada sisi miring gigi involute dan bagaimana toleransi ketebalan gigi mengontrol backlash.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih jenis pemusatan dan kelas suaian sisi (flank fit) guna mencegah ketakimbangan maupun bunyi ketukan (rattle).</p>
<h4>Poin bahasan</h4>
<p>Side/flank fit (baku DIN 5480); major diameter fit (opsional untuk presisi ekstrem); kontrol backlash lewat lebar ruang e<sub>2</sub> minus tebal gigi s<sub>1</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada side/flank fit, aksi baji sudut tekan 30&deg; di sekeliling gigi memusatkan hub begitu torsi bekerja (self-centering). Besar backlash keliling ditentukan langsung oleh selisih ruang gigi hub (e<sub>2</sub>) dan tebal gigi poros (s<sub>1</sub>).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan flank centering (baku DIN 5480) untuk hampir semua aplikasi industri karena biaya pembuatan lebih rendah dan self-centering. 2) Pilih kelas toleransi bebas celah/transisi (misal 9H/8k atau 9H/8m) untuk beban bolak-balik. 3) Pilih kelas bercelah (misal 9H/8f atau 9H/8e) untuk hub geser.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada transmisi servo robotik dengan pembalikan arah cepat, dipilih DIN 5480 flank fit dengan pasangan toleransi ketat (misal poros kelas k/m terhadap hub H) agar backlash keliling di bawah 0,02 mm, sementara di poros pompa hidrolik searah dipakai pasangan 9H/8f agar mudah dipasang dengan tangan. Latihan: Mengapa pengukuran ketebalan gigi splines involute di bengkel dilakukan dengan mengukur jarak atas dua rol/pin (measurement over/between pins M<sub>d</sub>)?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada pemilihan pemusatan dan kontrol celah.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 10.C; ke Subbab 10.E. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Juvinall &amp; Marshek (2020), Ed. 7, Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Memakai pasangan toleransi longgar 8e pada kopling motor bolak-balik hingga gigi cepat mengalami fretting dan suara berisik.</p>
  </details>

  <details>
  <summary><h3>E. Kriteria Pemilihan antara Splines Lurus dan Splines Involute di Industri</h3></summary>
<p><strong>Catatan:</strong> Menyusun panduan praktis memilih antara splines lurus DIN ISO 14 dan splines involute DIN 5480.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi trade-off biaya perkakas, kekuatan akar, pemusatan tanpa beban, dan ketersediaan manufaktur.</p>
<h4>Poin bahasan</h4>
<p>Keunggulan splines involute (K<sub>t</sub> rendah, self-centering, produksi cepat dengan hobbing); keunggulan splines lurus (mudah dicek tanpa alat khusus, pemusatan akurat meski tanpa torsi).</p>
<h4>Definisi &amp; notasi</h4>
<p>Splines involute unggul dalam kekuatan lelah dan kapasitas torsi tinggi pada ukuran kompak; splines lurus unggul bila hub harus terpusat sempurna bahkan saat torsi nol (dengan minor diameter grinding) dan mudah dibuat dengan mesin frais/slotter bengkel umum.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih splines involute (DIN 5480 / ISO 4156) untuk produksi massal, gearbox daya tinggi, poros kendaraan/mesin berat, dan ruang kompak. 2) Pilih splines lurus (DIN ISO 14) untuk mesin perkakas/bengkel satuan yang memusatkan hub presisi pada diameter dalam saat tanpa beban. 3) Pastikan ketersediaan pisau broach internal di vendor sebelum mengunci desain.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk poros keluaran gearbox planetary 80 kW produksi 500 unit/tahun, pilih DIN 5480 involute karena K<sub>t</sub> akar rendah dan siklus hobbing cepat. Untuk 2 unit poros mesin bubut khusus yang membutuhkan pergeseran carriage presisi saat tanpa torsi, pilih DIN ISO 14 minor-diameter-centered. Latihan: Mengapa perubahan desain dari splines lurus ke involute dapat memperkecil diameter d hingga ~10&ndash;15% pada torsi sama?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 10; interferensi dibahas mulai Bab 11.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 10.D; ke Bab 11. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.11; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan modul splines involute non-standar di gambar kerja hingga harus memesan pisau broach khusus yang mahal.</p>
  </details>
</details>

<details>
<summary><h2>Bab 11: Dasar Mekanika Sambungan Interferensi (Press-Fit &amp; Shrink-Fit)</h2></summary>
<p><strong>Catatan:</strong> Menurunkan teori silinder dinding tebal Lamé untuk interferensi, tekanan kontak antarmuka, tegangan hub/poros, serta kapasitas torsi dan aksialnya.</p>
  <details>
  <summary><h3>A. Konsep Sambungan Gesek Tanpa Alur dan Distribusi Tegangan Lamé</h3></summary>
<p><strong>Catatan:</strong> Mengulas keuntungan penghilangan alur pasak (nol konsentrasi tegangan alur) dan model silinder dinding tebal Lamé di hub serta poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memodelkan poros sebagai silinder pejal (atau berongga) bertekanan luar p dan hub sebagai silinder dinding tebal bertekanan dalam p.</p>
<h4>Poin bahasan</h4>
<p>Interferensi diametral &delta; = d<sub>poros</sub> &minus; d<sub>lubang</sub>; tekanan kontak p (MPa); distribusi tegangan radial &sigma;<sub>r</sub> dan tangensial &sigma;<sub>t</sub> menurut Lamé.</p>
<h4>Definisi &amp; notasi</h4>
<p>Ketika poros berdiameter sedikit lebih besar (&delta; &gt; 0) dipaksa masuk ke lubang hub, poros tertekan mengecil dan lubang hub memuai membesar hingga mencapai diameter keseimbangan bersama, menimbulkan tekanan kontak radial p di antarmuka d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Definisikan interferensi diametral &delta; = d<sub>s</sub> &minus; d<sub>h</sub> (atau interferensi radial &delta;<sub>r</sub> = &delta;/2). 2) Modelkan poros dengan jari-jari dalam r<sub>i</sub> (0 bila pejal) dan jari-jari antarmuka R = d/2. 3) Modelkan hub dengan jari-jari dalam R dan jari-jari luar R<sub>o</sub> = D<sub>hub</sub>/2.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah poros pejal d = 50 mm (R = 25 mm) dipasang ke dalam hub berdiameter luar D<sub>hub</sub> = 90 mm (R<sub>o</sub> = 45 mm) dengan interferensi diametral &delta; = 0,050 mm (50 &mu;m). Tekanan kontak p menimbulkan tegangan tekan seragam &sigma;<sub>r</sub> = &sigma;<sub>t</sub> = &minus;p di seluruh penampang poros pejal dan tegangan tarik tangensial (hoop) di lubang dalam hub. Latihan: Apa perbedaan distribusi tegangan di poros jika poros itu berlubang (r<sub>i</sub> = 12 mm)?</p>
<h4>Batas Cakupan</h4>
<p>Model elastis linear isotropik Lamé; batas plastis dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 10.E; ke Subbab 11.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-14 &amp; &sect;3-16; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap tegangan tarik hoop di dinding hub tersebar seragam seperti bejana tekan dinding tipis padahal di hub tebal tegangan memuncak tajam di lubang dalam.</p>
  </details>

  <details>
  <summary><h3>B. Hubungan Interferensi Diametral dengan Tekanan Kontak (Material Sama vs Berbeda)</h3></summary>
<p><strong>Catatan:</strong> Menurunkan persamaan tekanan kontak antarmuka p dari interferensi diametral &delta; dan sifat elastis E, &nu; kedua material.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung p baik untuk pasangan baja-baja (E<sub>s</sub> = E<sub>h</sub>) maupun pasangan material berbeda (misal poros baja di hub besi tuang atau aluminium).</p>
<h4>Poin bahasan</h4>
<p>Persamaan Shigley (3-56 &amp; 3-57): p dari &delta;, d, d<sub>i</sub>, D<sub>o</sub>, E<sub>s</sub>, E<sub>h</sub>, &nu;<sub>s</sub>, &nu;<sub>h</sub>; faktor kekakuan geometri.</p>
<h4>Definisi &amp; notasi</h4>
<p>Persamaan umum (Shigley Pers. 3-56 untuk interferensi diametral &delta;): &delta; = (p&middot;d/E<sub>h</sub>)&middot;[(D<sub>o</sub>&sup2;+d&sup2;)/(D<sub>o</sub>&sup2;&minus;d&sup2;) + &nu;<sub>h</sub>] + (p&middot;d/E<sub>s</sub>)&middot;[(d&sup2;+d<sub>i</sub>&sup2;)/(d&sup2;&minus;d<sub>i</sub>&sup2;) &minus; &nu;<sub>s</sub>]. Untuk poros pejal (d<sub>i</sub> = 0) dan material sama (E<sub>s</sub> = E<sub>h</sub> = E), persamaan menyederhana menjadi: p = (E&middot;&delta; / (2d))&middot;[1 &minus; (d/D<sub>o</sub>)&sup2;] (Pers. 3-57).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi E<sub>s</sub>, &nu;<sub>s</sub> poros dan E<sub>h</sub>, &nu;<sub>h</sub> hub. 2) Gunakan rumus ringkas bila E sama dan poros pejal, atau rumus penuh bila material berbeda/poros berongga. 3) Pastikan satuan konsisten (&delta;, d, D<sub>o</sub> dalam mm; E dalam MPa memberi p dalam MPa).</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros baja pejal d = 50 mm dan hub baja D<sub>o</sub> = 90 mm (E = 207.000 MPa) punya interferensi &delta; = 0,050 mm. Tekanan kontak p = (207.000&times;0,050 / (2&times;50))&times;[1 &minus; (50/90)&sup2;] = 103,5&times;(1 &minus; 0,3086) = 71,56 MPa. Jika hub diganti besi tuang (E<sub>h</sub> = 100.000 MPa, &nu;<sub>h</sub> = 0,21; poros baja E<sub>s</sub> = 207.000 MPa, &nu;<sub>s</sub> = 0,29), faktor kekakuan menjadi (1/100.000)[(8.100+2.500)/(8.100&minus;2.500) + 0,21] + (1/207.000)(1 &minus; 0,29) = 2,1029&times;10<sup>&minus;5</sup> + 3,430&times;10<sup>&minus;6</sup> = 2,4459&times;10<sup>&minus;5</sup> MPa<sup>&minus;1</sup>, hingga p = 0,050 / (50&times;2,4459&times;10<sup>&minus;5</sup>) = 40,88 MPa. Latihan: Hitung p untuk poros baja-baja jika D<sub>o</sub> diperbesar menjadi 110 mm pada &delta; = 0,050 mm.</p>
<h4>Batas Cakupan</h4>
<p>Persamaan elastis suhu ruang; koreksi kekasaran permukaan dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 11.A; ke Subbab 11.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-16 (Pers. 3-56 &amp; 3-57); Mott et al. (2018), Ed. 6, Bab 13 &sect;13-8.</p>
<h4>Kesalahan umum</h4>
<p>Memakai interferensi radial (&delta;/2) ke dalam rumus yang menuntut interferensi diametral (&delta;) hingga tekanan kontak meleset 2 kali lipat.</p>
  </details>

  <details>
  <summary><h3>C. Tegangan Tangensial Maksimum pada Hub dan Tegangan Tekan pada Poros</h3></summary>
<p><strong>Catatan:</strong> Menghitung komponen tegangan utama di titik paling kritis pada dinding dalam hub maupun permukaan poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung &sigma;<sub>t,hub</sub> dan &sigma;<sub>r,hub</sub> di lubang dalam hub serta &sigma;<sub>t,poros</sub> di poros pejal/berongga.</p>
<h4>Poin bahasan</h4>
<p>Tegangan hoop hub &sigma;<sub>t,hub</sub> = p&middot;(D<sub>o</sub>&sup2;+d&sup2;)/(D<sub>o</sub>&sup2;&minus;d&sup2;); tegangan radial hub &sigma;<sub>r,hub</sub> = &minus;p; tegangan poros pejal &sigma;<sub>t,poros</sub> = &sigma;<sub>r,poros</sub> = &minus;p.</p>
<h4>Definisi &amp; notasi</h4>
<p>Di permukaan dalam hub (r = d/2): tegangan tangensial tarik maksimum &sigma;<sub>t,hub</sub> = p&middot;(D<sub>o</sub>&sup2; + d&sup2;)/(D<sub>o</sub>&sup2; &minus; d&sup2;) dan radial tekan &sigma;<sub>r,hub</sub> = &minus;p. Pada poros pejal: &sigma;<sub>t,poros</sub> = &sigma;<sub>r,poros</sub> = &minus;p (kompresi biaksial seragam).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung &sigma;<sub>t,hub</sub> (positif/tarik) dan &sigma;<sub>r,hub</sub> = &minus;p (negatif/tekan). 2) Jika poros berongga berdiameter dalam d<sub>i</sub>, hitung juga tegangan tekan tangensial maksimum di lubang dalam poros: &sigma;<sub>t,poros,i</sub> = &minus;2p&middot;d&sup2;/(d&sup2; &minus; d<sub>i</sub>&sup2;). 3) Lanjutkan nilai ini ke pemeriksaan luluh von Mises (Bab 12).</p>
<h4>Contoh &amp; latihan</h4>
<p>Melanjutkan pasangan baja-baja Subbab 11.B (d = 50 mm, D<sub>o</sub> = 90 mm, p = 71,56 MPa): tegangan hoop di lubang dalam hub adalah &sigma;<sub>t,hub</sub> = 71,56&times;(90&sup2; + 50&sup2;)/(90&sup2; &minus; 50&sup2;) = 71,56&times;(10.600/5.600) = +135,45 MPa (tarik) dan &sigma;<sub>r,hub</sub> = &minus;71,56 MPa (tekan). Di poros pejal, &sigma;<sub>t</sub> = &sigma;<sub>r</sub> = &minus;71,56 MPa. Latihan: Hitung &sigma;<sub>t,hub</sub> pada pasangan hub besi tuang-poros baja di Subbab 11.B (p = 40,88 MPa) dan bandingkan dengan kekuatan tarik besi tuang S<sub>ut</sub> = 210 MPa.</p>
<h4>Batas Cakupan</h4>
<p>Tegangan statis elastis di zona kontak tengah; puncak tegangan ujung hub dibahas di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 11.B; ke Subbab 11.D. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-16 (Pers. 3-58 &amp; 3-59); Mott et al. (2018), Ed. 6, Bab 13 &sect;13-8.</p>
<h4>Kesalahan umum</h4>
<p>Memeriksa kelayakan hub hanya dari &sigma;<sub>t,hub</sub> saja tanpa menggabungkannya dengan &sigma;<sub>r,hub</sub> = &minus;p dalam kriteria luluh von Mises.</p>
  </details>

  <details>
  <summary><h3>D. Kapasitas Torsi Maksimum dan Kapasitas Beban Aksial Gabungan</h3></summary>
<p><strong>Catatan:</strong> Menurunkan kapasitas beban geser antarmuka (torsi T dan gaya aksial F<sub>a</sub>) yang dapat ditahan sebelum hub tergelincir.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung T<sub>kap</sub> dan F<sub>a,kap</sub> secara terpisah maupun gabungan (vektor gesekan resultan) dari p, &mu;, d, dan L.</p>
<h4>Poin bahasan</h4>
<p>Luas kontak silinder A = &pi;&middot;d&middot;L; torsi batas selip T = (&pi;/2)&middot;&mu;&middot;p&middot;d&sup2;&middot;L; gaya aksial batas F<sub>a</sub> = &pi;&middot;&mu;&middot;p&middot;d&middot;L; interaksi (T/T<sub>kap</sub>)&sup2; + (F<sub>a</sub>/F<sub>a,kap</sub>)&sup2; &le; 1.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gaya normal total di antarmuka adalah N = &pi;&middot;d&middot;L&middot;p. Maka kapasitas torsi murni T<sub>kap</sub> = &mu;&middot;N&middot;(d/2) = 0,5&middot;&pi;&middot;&mu;&middot;p&middot;d&sup2;&middot;L (dalam N&middot;mm bila d, L dalam mm dan p dalam MPa). Saat torsi dan gaya aksial bekerja serentak, resultan gaya geser [(2T/d)&sup2; + F<sub>a</sub>&sup2;]<sup>1/2</sup> &le; (&mu;&middot;&pi;&middot;d&middot;L&middot;p)/n<sub>selip</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung p minimum (dari &delta;<sub>min</sub>). 2) Pilih koefisien gesek statik &mu; sesuai metode perakitan. 3) Hitung resultan gaya geser gabungan dan pastikan faktor aman terhadap selip n<sub>selip</sub> &ge; 1,5&ndash;2,0 (atau lebih tinggi pada beban kejut).</p>
<h4>Contoh &amp; latihan</h4>
<p>Dengan d = 50 mm, L = 60 mm, p<sub>min</sub> = 52,0 MPa, dan &mu; = 0,15 (shrink-fit kering bersih): kapasitas torsi murni T<sub>kap</sub> = 0,5&times;&pi;&times;0,15&times;52,0&times;50&sup2;&times;60 = 1.837.832 N&middot;mm = 1.838 N&middot;m. Jika hub kopling memikul torsi kerja T = 650 N&middot;m dan gaya dorong aksial F<sub>a</sub> = 8.000 N, resultan gaya tangensial-aksialnya adalah &radic;[(2&times;650.000/50)&sup2; + 8.000&sup2;] = &radic;(26.000&sup2; + 8.000&sup2;) = 27.203 N, sedangkan kapasitas gesek total &mu;&middot;&pi;&middot;d&middot;L&middot;p = 0,15&times;&pi;&times;50&times;60&times;52,0 = 73.513 N, hingga n<sub>selip</sub> = 73.513/27.203 = 2,70 (AMAN). Latihan: Berapa panjang L minimum jika diinginkan n<sub>selip</sub> = 2,0 pada beban tersebut?</p>
<h4>Batas Cakupan</h4>
<p>Kapasitas statis/gesek antarmuka; efek pengurangan tekanan akibat putaran di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 11.C; ke Subbab 11.E. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-8.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan beban aksial F<sub>a</sub> saat menghitung kapasitas torsi roda gigi heliks atau kopling pada ikatan press-fit.</p>
  </details>

  <details>
  <summary><h3>E. Pemilihan Koefisien Gesek Statik (&mu;) dan Faktor Keamanan terhadap Selip</h3></summary>
<p><strong>Catatan:</strong> Menetapkan nilai koefisien gesek yang realistis berdasar metode perakitan (press-fit berpelumas vs shrink-fit kering) dan kondisi permukaan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih &mu; yang konservatif serta memahami mengapa shrink-fit punya daya cengkeram lebih tinggi daripada press-fit.</p>
<h4>Poin bahasan</h4>
<p>Nilai &mu; press-fit berpelumas (0,08&ndash;0,12); &mu; shrink-fit kering bersih (0,12&ndash;0,18); perbedaan &mu;<sub>statik</sub> vs &mu;<sub>kinetik</sub> saat pemasangan; faktor aman selip.</p>
<h4>Definisi &amp; notasi</h4>
<p>Press-fit memakai pelumas (oli/MoS<sub>2</sub>) guna mencegah galling saat ditekan masuk, yang tetap tertinggal di alur mikro hingga menurunkan &mu;<sub>statik</sub> ke ~0,08&ndash;0,12. Shrink-fit dirakit kering dengan pemanasan/pendinginan hingga memberi kontak logam-logam lebih tinggi (&mu;<sub>statik</sub> ~0,14&ndash;0,18).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tetapkan metode perakitan sejak awal desain. 2) Gunakan nilai konservatif: &mu; = 0,10 untuk press-fit berpelumas dan &mu; = 0,14&ndash;0,15 untuk shrink-fit kering terdegrease. 3) Terapkan n<sub>selip</sub> &ge; 1,5 (halus) hingga 2,5 (beban kejut/bolak-balik).</p>
<h4>Contoh &amp; latihan</h4>
<p>Sebuah hub dengan p<sub>min</sub> = 52,0 MPa (d = 50 mm, L = 60 mm) dirancang memikul torsi T = 550 N&middot;m. Jika dirakit secara shrink-fit kering (&mu; = 0,15), T<sub>kap</sub> = 1.838 N&middot;m (n<sub>selip</sub> = 3,34). Namun jika di bengkel dirakit paksa secara press-fit memakai pelumas gemuk MoS<sub>2</sub> (&mu; turun ke 0,08), T<sub>kap</sub> anjlok menjadi 980 N&middot;m (n<sub>selip</sub> = 1,78). Latihan: Mengapa perakitan press-fit tidak boleh dilakukan tanpa pelumas pada baja dengan baja?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 11; pemeriksaan luluh dan efek dinamik di Bab 12.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 11.D; ke Bab 12. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Mott et al. (2018), Ed. 6, Bab 13 &sect;13-8.</p>
<h4>Kesalahan umum</h4>
<p>Memakai &mu; = 0,25 atau 0,30 dari tabel gesek kering laboratorium guna menghitung ikatan press-fit yang di bengkel dilumasi oli.</p>
  </details>
  <details>
  <summary><h3>F. Aplikasi Persamaan Lamé pada Poros Berongga (Hollow Shaft) di Sambungan Interferensi</h3></summary>
<p><strong>Catatan:</strong> Memperluas rumus tekanan kontak untuk poros berongga yang punya kekakuan radial lebih rendah daripada poros pejal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penurunan tekanan kontak p dan tegangan tekan tangensial di lubang dalam poros berongga d<sub>i</sub>.</p>
<h4>Poin bahasan</h4>
<p>Rasio lubang poros k = d<sub>i</sub>/d; penurunan kekakuan poros; tegangan tekan maksimum di lubang dalam poros &sigma;<sub>t,i</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada poros berongga berdiameter dalam d<sub>i</sub> &gt; 0, suku poros dalam persamaan Lamé menjadi [(d&sup2; + d<sub>i</sub>&sup2;)/(d&sup2; &minus; d<sub>i</sub>&sup2;) &minus; &nu;<sub>s</sub>]. Tegangan tekan hoop maksimum pada dinding dalam poros adalah &sigma;<sub>t,i</sub> = &minus;2p&middot;d&sup2;/(d&sup2; &minus; d<sub>i</sub>&sup2;).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung faktor lubang poros (d&sup2;+d<sub>i</sub>&sup2;)/(d&sup2;&minus;d<sub>i</sub>&sup2;). 2) Substitusi ke persamaan penuh &delta; (Subbab 11.B) untuk mencari p. 3) Verifikasi &sigma;<sub>t,i</sub> tidak menyebabkan tekuk lokal atau luluh tekan pada dinding dalam poros.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros berongga baja (d = 50 mm, d<sub>i</sub> = 30 mm, E = 207.000 MPa, &nu; = 0,29) dan hub D<sub>o</sub> = 90 mm punya &delta; = 0,050 mm. Faktor hub: (90&sup2;+50&sup2;)/(90&sup2;&minus;50&sup2;) + 0,29 = 2,183; faktor poros: (50&sup2;+30&sup2;)/(50&sup2;&minus;30&sup2;) &minus; 0,29 = 1,835. Tekanan kontak p = 0,050&times;207.000 / [50&times;(2,183 + 1,835)] = 51,52 MPa (turun 28% dari poros pejal 71,56 MPa). Tegangan tekan di lubang dalam poros: &sigma;<sub>t,i</sub> = &minus;2&times;51,52&times;2.500/1.600 = &minus;161,0 MPa. Latihan: Mengapa poros berongga dengan d<sub>i</sub>/d = 0,6 memerlukan interferensi lebih besar daripada poros pejal?</p>
<h4>Batas Cakupan</h4>
<p>Analisis elastis poros berongga; tekuk torsi poros berongga di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 11.E; ke Bab 12. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-16; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Memakai rumus ringkas poros pejal untuk poros berongga berdinding tipis hingga tekanan kontak dan torsi dihitung terlalu tinggi.</p>
  </details>
</details>

<details>
<summary><h2>Bab 12: Batas Luluh Material, Efek Sentrifugal, dan Konsentrasi Tegangan pada Sambungan Interferensi</h2></summary>
<p><strong>Catatan:</strong> Memverifikasi keamanan luluh hub, menghitung kehilangan tekanan akibat putaran tinggi, serta meredam konsentrasi tegangan dan fretting pada ujung hub.</p>
  <details>
  <summary><h3>A. Pemeriksaan Kriteria Luluh von Mises pada Lubang Dalam Hub dan Poros</h3></summary>
<p><strong>Catatan:</strong> Memastikan kombinasi tegangan tarik tangensial (+&sigma;<sub>t</sub>) dan tekan radial (&minus;p) di lubang dalam hub tidak melampaui batas luluh material.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung tegangan ekuivalen von Mises &sigma;' pada lubang dalam hub saat interferensi maksimum &delta;<sub>maks</sub>.</p>
<h4>Poin bahasan</h4>
<p>Tegangan utama &sigma;<sub>1</sub> = &sigma;<sub>t,hub</sub>, &sigma;<sub>2</sub> = 0 (aksial), &sigma;<sub>3</sub> = &minus;p; tegangan von Mises &sigma;' = &radic;(&sigma;<sub>1</sub>&sup2; &minus; &sigma;<sub>1</sub>&sigma;<sub>3</sub> + &sigma;<sub>3</sub>&sup2;); kriteria getas Coulomb-Mohr.</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena &sigma;<sub>1</sub> positif (tarik) dan &sigma;<sub>3</sub> = &minus;p negatif (tekan), keduanya saling menguatkan geseran: &sigma;'<sub>hub</sub> = &radic;(&sigma;<sub>t,hub</sub>&sup2; + &sigma;<sub>t,hub</sub>&middot;p + p&sup2;) &le; S<sub>y,hub</sub>/n<sub>y</sub>. Untuk material getas (besi tuang), cek tegangan tarik maksimum &sigma;<sub>t,hub</sub> &le; S<sub>ut</sub>/n atau Coulomb-Mohr.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung p<sub>maks</sub> memakai interferensi maksimum &delta;<sub>maks</sub> dari toleransi suaian. 2) Hitung &sigma;<sub>t,hub</sub> dan &sigma;'<sub>hub</sub>. 3) Pastikan n<sub>y</sub> = S<sub>y,hub</sub>/&sigma;'<sub>hub</sub> &ge; 1,2&ndash;1,5 (karena bila hub meluluh plastis, interferensi permanen hilang dan ikatan melonggar).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada pasangan baja-baja dengan d = 50 mm, D<sub>o</sub> = 90 mm, dan &delta;<sub>maks</sub> = 0,085 mm: p<sub>maks</sub> = (207.000&times;0,085/100)&times;(1 &minus; (50/90)&sup2;) = 121,65 MPa. Maka &sigma;<sub>t,hub</sub> = 121,65&times;(10.600/5.600) = 230,27 MPa. Tegangan von Mises: &sigma;'<sub>hub</sub> = &radic;(230,27&sup2; + 230,27&times;121,65 + 121,65&sup2;) = &radic;(53.024 + 28.012 + 14.799) = 309,57 MPa. Jika hub dari baja AISI 1020 (S<sub>y</sub> = 350 MPa), n<sub>y</sub> = 350/309,57 = 1,13 (terlalu tipis, berisiko luluh); ganti ke baja AISI 1045 (S<sub>y</sub> = 530 MPa &rarr; n<sub>y</sub> = 1,71, AMAN). Latihan: Mengapa pemeriksaan luluh selalu memakai &delta;<sub>maks</sub> sementara pemeriksaan torsi memakai &delta;<sub>min</sub>?</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada verifikasi elastis hub-poros; analisis plastisitas autofrettage di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 11.E; ke Subbab 12.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-16 &amp; Bab 5 &sect;5-5; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Menyamakan batas aman hub cukup dengan &sigma;<sub>t,hub</sub> &lt; S<sub>y</sub> padahal tambahan tegangan tekan radial &minus;p membuat tegangan von Mises ~35% lebih tinggi dari &sigma;<sub>t,hub</sub>.</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh Gaya Sentrifugal Putaran Tinggi (&omega;&sup2;) terhadap Penurunan Tekanan Kontak</h3></summary>
<p><strong>Catatan:</strong> Menganalisis pemuaian radial hub akibat gaya sentrifugal pada putaran tinggi yang mengurangi interferensi efektif dan tekanan kontak p.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung kehilangan interferensi &Delta;&delta;<sub>&omega;</sub> dan kecepatan putar kritis pelepasan (lift-off speed) di mana kontak hilang.</p>
<h4>Poin bahasan</h4>
<p>Pemuaian radial cincin berputar; massa jenis &rho;; kecepatan sudut &omega; (rad/s); persamaan Shigley &sect;3-15 &amp; &sect;3-16; tegangan hoop sentrifugal tambahan pada hub.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada putaran tinggi &omega; (rad/s), pemuaian radial lubang dalam hub akibat gaya sentrifugal lebih besar daripada pemuaian permukaan luar poros (karena jari-jari luar hub R<sub>o</sub> &gt; R). Untuk material sama (&rho;, E, &nu;), pengurangan interferensi diametralnya mendekati: &Delta;&delta;<sub>&omega;</sub> = (&rho;&omega;&sup2;d / 4E)&middot;[(3 + &nu;)(R<sub>o</sub>&sup2; &minus; R&sup2;) + ...]; pendekatan standar membandingkan u<sub>r,hub</sub>(R) &minus; u<sub>r,poros</sub>(R) dari Pers. Lamé rotasi.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung pemuaian radial lubang hub u<sub>h</sub> = (&rho;&omega;&sup2;R / 4E)[(3+&nu;)R<sub>o</sub>&sup2; + (1&minus;&nu;)R&sup2;]&times;(2/2) ... cek tepatnya: u<sub>r</sub>(R) pada cakram berlubang = (&rho;&omega;&sup2;R / 4E)[(3+&nu;)R<sub>o</sub>&sup2; + (1&minus;&nu;)R&sup2;] dan di poros pejal u<sub>s</sub>(R) = (&rho;&omega;&sup2;R / 4E)[(1&minus;&nu;)R&sup2;], hingga selisih pemuaian diametral &Delta;&delta;<sub>&omega;</sub> = 2(u<sub>h</sub> &minus; u<sub>s</sub>) = (&rho;&omega;&sup2;d / 4E)&middot;(3 + &nu;)&middot;R<sub>o</sub>&sup2;.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub baja (&rho; = 7.850 kg/m&sup3;, E = 207.000 MPa, &nu; = 0,29) dengan d = 50 mm (R = 25 mm) dan D<sub>o</sub> = 160 mm (R<sub>o</sub> = 80 mm = 0,080 m) berputar pada n = 10.000 rpm (&omega; = 1.047,2 rad/s). Kehilangan interferensi diametral: &Delta;&delta;<sub>&omega;</sub> = [7.850&times;1.047,2&sup2;&times;0,050 / (4&times;207&times;10<sup>9</sup>)] &times; (3,29)&times;0,080&sup2; = 5,199&times;10<sup>&minus;4</sup> &times; 0,02106 = 1,095&times;10<sup>&minus;5</sup> m = 0,0110 mm (11 &mu;m). Jika &delta;<sub>min</sub> awal = 0,040 mm, sisa interferensi efektif tinggal 0,029 mm (-27,5% kapasitas torsi!). Latihan: Berapa rpm saat seluruh &delta; = 0,040 mm habis terlepas (lift-off)?</p>
<h4>Batas Cakupan</h4>
<p>Analisis rotasi elastis hub; getaran rotor kecepatan kritis dibahas di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 12.A; ke Subbab 12.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-15 &amp; &sect;3-16; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Merancang shrink-fit roda gila atau impeler turbin berputaran tinggi hanya memakai interferensi suhu ruang tanpa mengoreksi efek sentrifugal.</p>
  </details>

  <details>
  <summary><h3>C. Konsentrasi Tegangan di Ujung Hub dan Mekanisme Fretting Fatigue</h3></summary>
<p><strong>Catatan:</strong> Menguraikan alasan poros bersambungan press-fit atau shrink-fit hampir selalu patah lelah tepat di bidang ujung hub akibat konsentrasi tegangan dan fretting.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan nilai K<sub>t</sub>/K<sub>f</sub> press-fit di poros lentur-putar serta memahami mekanisme kerusakan oksidasi fretting.</p>
<h4>Poin bahasan</h4>
<p>Tekanan tepi ujung hub (edge pressure spike); K<sub>f</sub> press-fit (~1,6&ndash;2,5 bergantung rasio p/&sigma;<sub>a</sub>); mikroselip bolak-balik; korosi fretting (serbuk Fe<sub>2</sub>O<sub>3</sub> merah-coklat).</p>
<h4>Definisi &amp; notasi</h4>
<p>Saat poros berputar memikul momen lentur, permukaan poros di tepi ujung hub mengalami regangan tarik-tekan bolak-balik sementara hub kaku menjepitnya, memicu mikroselip lokal beramplitudo mikrometer (fretting) dan puncak tegangan kontak tepi. Norton melaporkan K<sub>f</sub> efektif ikatan press-fit dapat mencapai 1,6&ndash;2,5 (atau lebih pada tekanan kontak tinggi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Evaluasi rasio tekanan kontak p terhadap amplitudo tegangan lentur poros &sigma;<sub>a</sub>. 2) Terapkan faktor konsentrasi lelah K<sub>f,press</sub> (umumnya 1,8&ndash;2,2 sebagai estimasi awal sesuai Norton &sect;10.12 atau Peterson) pada analisis lelah poros di ujung hub. 3) Gunakan pelindung permukaan atau relief groove bila &sigma;<sub>a</sub> besar.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros berputar d = 50 mm mengalami tegangan lentur nominal &sigma;<sub>a</sub> = 45 MPa di ujung hub shrink-fit bertekanan kontak p = 75 MPa. Memakai K<sub>f,press</sub> = 2,0, tegangan lelah lokal di tepi hub mencapai 2,0&times;45 = 90 MPa ditambah kerentanan retak dini akibat keausan fretting (penurunan batas lelah hingga 30&ndash;50% bila tidak dilindungi). Latihan: Sebutkan 2 tanda visual di lapangan yang menunjukkan bahwa ikatan mengalami fretting corrosion.</p>
<h4>Batas Cakupan</h4>
<p>Fokus pada mekanisme konsentrasi tegangan ujung hub; teknik peredaannya di Subbab 12.D.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 12.B; ke Subbab 12.D. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menganggap ikatan press-fit punya K<sub>f</sub> = 1,0 hanya karena tidak ada alur pasak atau bahu bertangga.</p>
  </details>

  <details>
  <summary><h3>D. Teknik Peredaan Tegangan Ujung Hub: Relief Groove dan Raised Seat</h3></summary>
<p><strong>Catatan:</strong> Memperkenalkan modifikasi geometri lokal di hub maupun poros untuk menurunkan puncak tekanan tepi ujung hub dan menaikkan umur lelah.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang alur pelega pada wajah hub (hub stress-relief groove) dan dudukan poros yang ditinggikan (raised seat).</p>
<h4>Poin bahasan</h4>
<p>Alur pelega melingkar pada ujung hub (stress-relief groove); pembesaran diameter dudukan hub (raised seat, D<sub>seat</sub> = 1,05&ndash;1,15&middot;d) dengan fillet mulus; shot peening/cold rolling.</p>
<h4>Definisi &amp; notasi</h4>
<p>Membuat alur pelega tipis pada ujung hub membuat bibir ujung hub lebih lentur hingga tekanan kontak turun landai menuju nol alih-alih melonjak tajam. Sementara raised seat memindahkan lokasi jepitan hub ke diameter lebih besar dengan fillet transisi beradius besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bila momen lentur di posisi hub cukup tinggi, buat alur pelega (stress-relief groove) pada kedua ujung wajah hub atau gunakan raised seat berdiameter 6&ndash;12% lebih besar dari poros sebelahnya. 2) Tempatkan ujung hub 2&ndash;4 mm melewati tepi raised seat atau gunakan fillet transisi mulus. 3) Pertimbangkan pengerjaan dingin (cold rolling) pada dudukan poros.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros gandar d = 60 mm dengan hub press-fit dinaikkan diameter dudukannya menjadi D<sub>seat</sub> = 66 mm (+10%) dengan fillet transisi r = 6 mm sebelum hub. Momen tahanan lentur naik (66/60)&sup3; = 1,331 (+33,1% penurunan tegangan nominal lentur), sementara K<sub>f</sub> fillet r = 6 mm jauh lebih rendah dari ujung hub tajam. Latihan: Bagaimana cara kerja hub relief groove menurunkan puncak tegangan tekan di tepi kontak?</p>
<h4>Batas Cakupan</h4>
<p>Geometri pereda tegangan khusus press-fit; detail desain poros gandar penuh di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 12.C; ke Subbab 12.E. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12 (Gbr. 10-29); Juvinall &amp; Marshek (2020), Ed. 7, Bab 17.</p>
<h4>Kesalahan umum</h4>
<p>Mengakhiri hub press-fit tepat di atas garis akhir fillet bahu poros hingga konsentrasi tegangan press-fit dan bahu saling bertumpuk.</p>
  </details>

  <details>
  <summary><h3>E. Integrasi Sambungan Interferensi ke Desain Poros Bertingkat (Batas ke Buku 04)</h3></summary>
<p><strong>Catatan:</strong> Mengulas alur koordinasi data antara perancang interferensi (Buku 05) dan perancang kekuatan lelah poros (Buku 04).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyiapkan paket parameter interferensi yang lengkap sebagai masukan verifikasi poros bertingkat.</p>
<h4>Poin bahasan</h4>
<p>Parameter serah terima ke Buku 04: d, L, p<sub>maks</sub>, K<sub>f,press</sub>, lokasi ujung hub; efek pengkakuan poros oleh hub press-fit.</p>
<h4>Definisi &amp; notasi</h4>
<p>Hub press-fit yang panjang menambah kekakuan lentur lokal poros secara efektif (sekitar 30&ndash;50% panjang masuk hub dianggap berdiameter efektif lebih kaku), namun sekaligus menurunkan kekuatan lelah di ujung hub akibat K<sub>f,press</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Selesaikan penentuan suaian, tekanan kontak, dan panjang hub di Buku 05. 2) Serahkan nilai K<sub>f,press</sub> dan posisi aksial ujung hub ke analisis diagram momen-kelelahan poros (Buku 04). 3) Pastikan jarak antar-hub dan bahu tidak menimbulkan interferensi rakitan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk hub kopling shrink-fit berdiameter d = 45 mm, L = 65 mm, nilai serah terima ke Buku 04 mencakup: suaian H7/s6, p<sub>maks</sub> = 128 MPa, raised seat 48 mm dengan fillet r = 4 mm, dan K<sub>f,press</sub> = 1,85 pada tepi hub. Latihan: Mengapa menaikkan panjang hub L melebihi 1,5d pada press-fit menaikkan kapasitas torsi tetapi tidak banyak menambah kekuatan lentur di ujung hub?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 12; pemilihan suaian ISO 286 dibahas di Bab 13.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 12.D; ke Bab 13. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 &amp; &sect;7-8; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Melakukan verifikasi lelah poros di Buku 04 tanpa mengetahui bahwa hub kopling dipasang memakai shrink-fit berat (p &gt; 100 MPa).</p>
  </details>
</details>

<details>
<summary><h2>Bab 13: Pemilihan Suaian Interferensi ISO 286 (Limits and Fits) untuk Hub dan Poros</h2></summary>
<p><strong>Catatan:</strong> Mengaplikasikan sistem batas dan suaian ISO 286 guna memilih kelas toleransi interferensi, mengoreksi kekasaran permukaan, serta mengevaluasi hub tipis dan material getas.</p>
  <details>
  <summary><h3>A. Sistem Basis Lubang (Hole Basis H7) vs Basis Poros untuk Sambungan Interferensi</h3></summary>
<p><strong>Catatan:</strong> Mengulas standar ISO 286 dalam menetapkan zona toleransi lubang tetap H7 dan memvariasikan poros (p6, r6, s6, u6).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca tabel deviasi batas ISO 286-2 dan memilih sistem basis lubang H7 sebagai acuan standar industri.</p>
<h4>Poin bahasan</h4>
<p>Basis lubang (H7/p6, H7/r6, H7/s6, H7/u6); basis poros (h6/P7, h6/S7); kualitas IT6 vs IT7; ekonomis perkakas reamer/broach.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada sistem basis lubang (hole basis), deviasi bawah lubang H7 selalu nol (+0 / +IT7), sedangkan kelas poros p6, r6, s6, u6 selalu punya deviasi bawah positif hingga memberi interferensi pasti.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih sistem basis lubang (H7) untuk hampir semua desain hub agar perkakas lubang (reamer, broach, boring bar) standar dapat dipakai berulang. 2) Gunakan basis poros (h6) hanya bila beberapa komponen berlainan suaian dipasang di satu poros penampang seragam. 3) Pasangkan H7 dengan poros p6 (press ringan), r6/s6 (shrink sedang-berat), atau u6 (shrink sangat berat).</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk diameter nominal d = 50 mm (rentang &gt; 30&ndash;50 mm): 50H7 = +0/+25 &mu;m (50,000&ndash;50,025 mm). Pasangan 50s6 = +43/+59 &mu;m (50,043&ndash;50,059 mm), sedangkan 50p6 = +26/+42 &mu;m (50,026&ndash;50,042 mm). Latihan: Mengapa kombinasi H7/s6 hampir selalu lebih ekonomis diproduksi daripada P7/h6?</p>
<h4>Batas Cakupan</h4>
<p>Pemilihan kelas suaian ISO 286; uraian simbol GD&amp;T penuh ada di Buku 18.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 12.E; ke Subbab 13.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-8 (Tabel 7-9); Mott et al. (2018), Ed. 6, Bab 13 &sect;13-6.</p>
<h4>Kesalahan umum</h4>
<p>Memakai toleransi terlalu kasar (misal IT9/IT11) pada interferensi hingga sebaran tekanan kontak dari &delta;<sub>min</sub> ke &delta;<sub>max</sub> terlalu liar.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Interferensi Minimum (&delta;min) dan Maksimum (&delta;max) dari Toleransi Suaian</h3></summary>
<p><strong>Catatan:</strong> Menentukan kasus ekstrem paling longgar (penentu kapasitas torsi) dan paling sesak (penentu luluh hub) dari pita toleransi ISO.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung &delta;<sub>min</sub> = d<sub>min</sub> &minus; D<sub>maks</sub> dan &delta;<sub>max</sub> = d<sub>maks</sub> &minus; D<sub>min</sub> serta memilih kelas suaian yang memenuhi kedua batas.</p>
<h4>Poin bahasan</h4>
<p>Deviasi atas/bawah poros (es, ei) dan lubang (ES, EI); &delta;<sub>min</sub> = ei &minus; ES; &delta;<sub>maks</sub> = es &minus; EI; jendela desain aman.</p>
<h4>Definisi &amp; notasi</h4>
<p>Interferensi minimum: &delta;<sub>min</sub> = d<sub>poros,min</sub> &minus; D<sub>lubang,maks</sub> = ei &minus; ES. Interferensi maksimum: &delta;<sub>maks</sub> = d<sub>poros,maks</sub> &minus; D<sub>lubang,min</sub> = es &minus; EI. Desain sah hanya bila &delta;<sub>min</sub> cukup menahan T<sub>d</sub> dan &delta;<sub>maks</sub> tidak meluluhkan hub.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Baca nilai ES, EI, es, dan ei dalam &mu;m dari tabel ISO 286-2. 2) Hitung &delta;<sub>min</sub> dan &delta;<sub>maks</sub> (konversi ke mm). 3) Cek torsi pada &delta;<sub>min</sub> dan cek von Mises pada &delta;<sub>maks</sub>; jika tak ada kelas yang muat, persempit IT (misal H6/s5) atau perbesar D<sub>o</sub>/L.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pasangan 50H7/s6 punya lubang 50,000&ndash;50,025 mm dan poros 50,043&ndash;50,059 mm. Maka &delta;<sub>min</sub> = 50,043 &minus; 50,025 = 0,018 mm (18 &mu;m) dan &delta;<sub>maks</sub> = 50,059 &minus; 50,000 = 0,059 mm (59 &mu;m). Bandingkan dengan 50H7/p6: &delta;<sub>min</sub> = 0,001 mm (1 &mu;m, terlalu kecil untuk torsi berat!) dan &delta;<sub>maks</sub> = 0,042 mm. Latihan: Hitung &delta;<sub>min</sub> dan &delta;<sub>maks</sub> untuk pasangan 50H7/r6 (+34/+50 &mu;m pada poros).</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan batas deterministik ekstrem (worst-case); analisis statistik &plusmn;3&sigma; di tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 13.A; ke Subbab 13.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-8 (Contoh 7-6 &amp; 7-7); Juvinall &amp; Marshek (2020), Ed. 7, Lampiran E.</p>
<h4>Kesalahan umum</h4>
<p>Menghitung tekanan kontak hanya dari nilai tengah toleransi hingga di produksi massal sebagian unit selip di &delta;<sub>min</sub> dan sebagian hub retak di &delta;<sub>maks</sub>.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi Interferensi Efektif akibat Kekasaran Permukaan (Rz / Ra)</h3></summary>
<p><strong>Catatan:</strong> Memperhitungkan perataan puncak-puncak kekasaran mikro (asperities) yang mengurangi interferensi nyata saat pemasangan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung pengurangan interferensi akibat kekasaran permukaan &Delta;&delta;<sub>kasar</sub> dan menetapkan syarat kekasaran R<sub>a</sub> pada gambar kerja.</p>
<h4>Poin bahasan</h4>
<p>Tinggi kekasaran puncak-ke-lembah R<sub>z</sub>; hubungan pendekatan R<sub>z</sub> &approx; 4&ndash;5&middot;R<sub>a</sub>; faktor perataan 0,4&ndash;0,6 tiap sisi (total &Delta;&delta;<sub>kasar</sub> &approx; 1,2(R<sub>z,s</sub> + R<sub>z,h</sub>)).</p>
<h4>Definisi &amp; notasi</h4>
<p>Saat poros dan hub dirakit, puncak kekasaran mengalami deformasi plastis/terkikis hingga interferensi efektif berkurang: &delta;<sub>ef</sub> = &delta;<sub>geom</sub> &minus; &Delta;&delta;<sub>kasar</sub>, dengan pendekatan standar DIN 7190: &Delta;&delta;<sub>kasar</sub> &approx; 0,8&ndash;1,2&middot;(R<sub>z,s</sub> + R<sub>z,h</sub>) (atau ~4,5&middot;(R<sub>a,s</sub> + R<sub>a,h</sub>)).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Tentukan kekasaran pemesinan lubang dan poros (target ideal press/shrink-fit: R<sub>a</sub> = 0,8&ndash;1,6 &mu;m atau R<sub>z</sub> &approx; 4&ndash;8 &mu;m). 2) Hitung &Delta;&delta;<sub>kasar</sub> = 1,2&middot;(R<sub>z,s</sub> + R<sub>z,h</sub>). 3) Kurangkan dari &delta;<sub>min</sub> geometris sebelum menghitung kapasitas torsi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada 50H7/s6 (&delta;<sub>min</sub> = 18 &mu;m), jika permukaan poros digerinda halus R<sub>a,s</sub> = 0,8 &mu;m (R<sub>z,s</sub> &approx; 4,0 &mu;m) dan lubang hub dibor halus R<sub>a,h</sub> = 1,6 &mu;m (R<sub>z,h</sub> &approx; 7,5 &mu;m), kehilangan interferensi akibat perataan puncak adalah &Delta;&delta;<sub>kasar</sub> = 1,2&times;(4,0 + 7,5) = 13,8 &mu;m! Sisa &delta;<sub>ef,min</sub> tinggal 18 &minus; 13,8 = 4,2 &mu;m. Jika lubang hub terlalu kasar (R<sub>a</sub> = 3,2 &mu;m, R<sub>z</sub> &approx; 16 &mu;m), seluruh interferensi minimum 18 &mu;m habis tergerus! Latihan: Berapa R<sub>a</sub> maksimal yang disyaratkan agar kehilangan kekasaran tidak melebihi 8 &mu;m?</p>
<h4>Batas Cakupan</h4>
<p>Koreksi kekasaran antarmuka press/shrink-fit; metrologi profil kekasaran dibahas di rumpun Metrologi.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 13.B; ke Subbab 13.D. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-8.</p>
<h4>Kesalahan umum</h4>
<p>Membiarkan permukaan lubang hub hasil bubutan kasar (R<sub>a</sub> &ge; 3,2 &mu;m) pada suaian interferensi ringan hingga kapasitas torsinya hilang hingga nol.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Hub Berdinding Tipis dan Roda Gigi Ring Besar terhadap Tekanan Kontak</h3></summary>
<p><strong>Catatan:</strong> Menganalisis penurunan kekakuan radial dan tekanan kontak ketika rasio diameter luar terhadap diameter lubang (D<sub>o</sub>/d) kecil atau tidak seragam.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi dampak rasio D<sub>o</sub>/d &lt; 1,4 dan geometri roda gigi berlubang ringan terhadap tekanan kontak serta risiko distorsi akar gigi.</p>
<h4>Poin bahasan</h4>
<p>Faktor kekakuan hub [1 &minus; (d/D<sub>o</sub>)&sup2;]; hub tipis D<sub>o</sub>/d &lt; 1,4; pengaruh pembesaran lingkaran jarak bagi roda gigi akibat ekspansi hoop.</p>
<h4>Definisi &amp; notasi</h4>
<p>Pada persamaan Lamé p = (E&delta;/(2d))[1 &minus; (d/D<sub>o</sub>)&sup2;], bila D<sub>o</sub>/d mengecil mendekati 1,25, faktor [1 &minus; (1/1,25)&sup2;] = 0,36 (tekanan kontak anjlok hampir separuh dibanding hub tebal D<sub>o</sub>/d = 2,0 yang faktornya 0,75) dan tegangan tarik hoop &sigma;<sub>t,hub</sub> melonjak tajam.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung rasio D<sub>o</sub>/d (pada roda gigi, pakai diameter akar gigi d<sub>root</sub> sebagai batas konservatif D<sub>o</sub>). 2) Jaga D<sub>o</sub>/d &ge; 1,5&ndash;2,0 untuk hub interferensi standar. 3) Untuk ring roda gigi besar berdinding tipis, hitung pemuaian luar &Delta;D<sub>o</sub> = (2p&middot;d&sup2;&middot;D<sub>o</sub>) / [E(D<sub>o</sub>&sup2; &minus; d&sup2;)] agar tidak merusak backlash gigi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Ring roda gigi baja d = 120 mm dengan diameter akar gigi D<sub>o</sub> = 156 mm (D<sub>o</sub>/d = 1,30) dipasang dengan &delta; = 0,080 mm (E = 207.000 MPa). Tekanan kontak p = (207.000&times;0,080/240)&times;[1 &minus; (120/156)&sup2;] = 69,0&times;(1 &minus; 0,5917) = 28,17 MPa. Pemuaian diameter luar ring: &Delta;D<sub>o</sub> = (2&times;28,17&times;120&sup2;&times;156) / [207.000&times;(156&sup2; &minus; 120&sup2;)] = 126.561.024 / 2.056.752.000 = 0,0615 mm (61,5 &mu;m membesarkan ukuran gigi!). Latihan: Mengapa ring roda gigi tipis sering dibantu dengan baut pas atau las titik/pasak pengunci?</p>
<h4>Batas Cakupan</h4>
<p>Analisis ring tipis elastis; desain kekuatan gigi roda gigi dibahas di Buku 09.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 13.C; ke Subbab 13.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-16; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan pemuaian diameter luar pada roda gigi ring berdinding tipis hasil shrink-fit hingga backlash gigi saat terpasang hilang dan roda gigi macet.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi Batas Atas Suaian Interferensi pada Material Getas (Besi Tuang vs Baja Ulet)</h3></summary>
<p><strong>Catatan:</strong> Menentukan batas interferensi maksimum agar hub besi tuang kelabu atau perunggu cor tidak pecah getas saat ditekan masuk.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung faktor aman Coulomb-Mohr atau tegangan tarik izin di hub getas serta membatasi kelas suaian ISO untuk besi tuang.</p>
<h4>Poin bahasan</h4>
<p>Besi tuang kelabu (ASTM Class 30/EN-GJL-200, S<sub>ut</sub> &approx; 200 MPa, S<sub>uc</sub> &approx; 750 MPa); kegetasan tanpa luluh; batas kelas p6/r6 pada besi tuang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Material getas seperti besi tuang kelabu tidak punya daerah luluh plastis untuk meredakan tegangan berlebih; bila tegangan tarik hoop &sigma;<sub>t,hub</sub> melebihi S<sub>ut</sub>/n (atau kriteria Coulomb-Mohr modifikasi: &sigma;<sub>t,hub</sub>/S<sub>ut</sub> + p/S<sub>uc</sub> &ge; 1), hub langsung retak membelah.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan sifat material S<sub>ut</sub> dan S<sub>uc</sub> (bukan S<sub>y</sub>) untuk hub besi tuang. 2) Batasi interferensi maksimal hub besi tuang umumnya pada kelas p6 atau r6 (hindari s6/u6 dengan interferensi &gt; 0,001&middot;d). 3) Cek &sigma;<sub>t,hub</sub>/S<sub>ut</sub> + p/S<sub>uc</sub> &le; 1/n dengan n &ge; 2,0.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub besi tuang ASTM Class 30 (E<sub>h</sub> = 100.000 MPa, &nu;<sub>h</sub> = 0,21, S<sub>ut</sub> = 210 MPa, S<sub>uc</sub> = 750 MPa) dengan d = 50 mm, D<sub>o</sub> = 90 mm dipasang di poros baja memakai H7/r6 (&delta;<sub>maks</sub> = 0,050 mm). Dari rasio kekakuan Subbab 11.B, p<sub>maks</sub> = 40,88 MPa dan &sigma;<sub>t,hub</sub> = 40,88&times;(10.600/5.600) = 77,38 MPa. Cek Coulomb-Mohr: 77,38/210 + 40,88/750 = 0,3685 + 0,0545 = 0,4230 &rarr; n = 1/0,4230 = 2,36 (&ge; 2,0, AMAN). Latihan: Apa yang terjadi jika hub besi tuang ini dipaksa memakai H7/u6 (&delta;<sub>maks</sub> = 0,086 mm)?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 13; gaya tekan dan parameter termal pemasangan dibahas di Bab 14.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 13.D; ke Bab 14. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 5 &sect;5-9 &amp; Bab 7 &sect;7-8; Mott et al. (2018), Ed. 6, Bab 13 &sect;13-8.</p>
<h4>Kesalahan umum</h4>
<p>Menerapkan kelas suaian H7/s6 atau H7/u6 yang biasa dipakai untuk hub baja ke hub puli besi tuang kelabu hingga hub pecah saat ditekan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 14: Gaya Tekan Pemasangan (Press-Fit) dan Parameter Termal (Shrink-Fit)</h2></summary>
<p><strong>Catatan:</strong> Menghitung gaya mesin pres guna perakitan dan pembongkaran press-fit, temperatur pemanasan/pendinginan shrink-fit, serta efek termal saat operasi.</p>
  <details>
  <summary><h3>A. Menghitung Gaya Tekan Aksial Pemasangan dan Pembongkaran (Press-Fit Force)</h3></summary>
<p><strong>Catatan:</strong> Menentukan kapasitas tonase dongkrak/mesin pres hidrolik guna menekan hub masuk ke poros maupun melepaskannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung F<sub>press</sub> dari tekanan kontak maksimum p<sub>maks</sub>, koefisien gesek kinetik &mu;<sub>k</sub>, dan luas kontak silinder.</p>
<h4>Poin bahasan</h4>
<p>Gaya tekan F<sub>press</sub> = &pi;&middot;d&middot;L&middot;&mu;<sub>k</sub>&middot;p<sub>maks</sub>; perbedaan &mu;<sub>k</sub> pemasangan (0,10&ndash;0,15) vs &mu;<sub>lepas</sub> pembongkaran (0,18&ndash;0,25); konversi ke ton-gaya.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gaya aksial maksimum terjadi sesaat sebelum hub mencapai posisi akhirnya: F<sub>press</sub> = &pi;&middot;d&middot;L&middot;&mu;<sub>k</sub>&middot;p<sub>maks</sub> (dalam N bila d, L dalam mm dan p<sub>maks</sub> dalam MPa). Saat pembongkaran setelah lama terpasang (akibat korosi mikro dan dry-out pelumas), gaya lepas F<sub>lepas</sub> sering naik 1,5&ndash;2,0 kali lipat.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung p<sub>maks</sub> memakai &delta;<sub>maks</sub> (kasus terberat di bengkel). 2) Pilih &mu;<sub>k</sub> = 0,12 (terlumasi oli/MoS<sub>2</sub>) untuk pemasangan dan &mu;<sub>lepas</sub> = 0,20&ndash;0,25 untuk estimasi alat pencabut (puller). 3) Konversi ke kN dan ton-gaya (1 ton-f &approx; 9,81 kN) serta tambahkan margin kapasitas mesin pres 25%.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub baja d = 50 mm, L = 60 mm, p<sub>maks</sub> = 84,5 MPa ditekan masuk dengan pelumas (&mu;<sub>k</sub> = 0,12). Gaya tekan pemasangan maksimum: F<sub>press</sub> = &pi;&times;50&times;60&times;0,12&times;84,5 = 95.567 N = 95,6 kN (&approx; 9,74 ton-f), hingga dipilih mesin pres minimal 12&ndash;15 ton. Saat pembongkaran (&mu;<sub>lepas</sub> = 0,22), dibutuhkan puller berkapasitas minimal 175 kN (~18 ton). Latihan: Mengapa gaya pembongkaran press-fit hampir selalu jauh lebih besar daripada gaya pemasangannya?</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan gaya pres; analisis kekuatan tekan tiang rangka mesin pres di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 13.E; ke Subbab 14.B. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Mott et al. (2018), Ed. 6, Bab 13 &sect;13-8.</p>
<h4>Kesalahan umum</h4>
<p>Memilih mesin pres hanya berdasar &delta; rata-rata hingga ketika menemukan pasangan poros maksimum dan lubang minimum di bengkel, mesin pres kehabisan tenaga di tengah langkah.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Temperatur Pemanasan Hub Shrink-Fit dan Batas Metalurgi Baja</h3></summary>
<p><strong>Catatan:</strong> Menentukan suhu pemanasan hub agar lubang memuai melampaui diameter d terbesar ditambah kelonggaran perakitan aman.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung &Delta;T<sub>hub</sub> dan suhu target T<sub>panas</sub> dengan menghitung koefisien muai termal &alpha; serta batas suhu aman material.</p>
<h4>Poin bahasan</h4>
<p>Muai diametral termal &Delta;D = &alpha;&middot;d&middot;&Delta;T; kelonggaran rakit c<sub>rakit</sub> (&approx; 0,0005&middot;d hingga 0,001&middot;d); koefisien muai baja &alpha; = 11&ndash;12&times;10<sup>&minus;6</sup> /&deg;C; batas suhu tempering.</p>
<h4>Definisi &amp; notasi</h4>
<p>Agar hub meluncur bebas tanpa macet saat jatuh ke poros, pemuaian lubang harus mencapai &Delta;D &ge; &delta;<sub>maks</sub> + c<sub>rakit</sub>. Maka kenaikan suhu yang dibutuhkan: &Delta;T = (&delta;<sub>maks</sub> + c<sub>rakit</sub>) / (&alpha;<sub>hub</sub>&middot;d). Untuk baja tempering/bantalan, suhu pemanasan dibatasi maksimum 110&ndash;125&deg;C (bantalan) atau 200&ndash;300&deg;C (hub baja umum agar tidak melunak/teroksidasi biru).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Ambil &delta;<sub>maks</sub> dan tambahkan kelonggaran perakitan c<sub>rakit</sub> &approx; 0,03&ndash;0,05 mm. 2) Hitung T<sub>target</sub> = T<sub>ruang</sub> + (&delta;<sub>maks</sub> + c<sub>rakit</sub>)/(&alpha;<sub>hub</sub>&middot;d). 3) Verifikasi T<sub>target</sub> di bawah batas aman tempering baja (umumnya &le; 250&deg;C untuk hub baja, &le; 120&deg;C untuk bantalan).</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub baja (&alpha; = 11,5&times;10<sup>&minus;6</sup> /&deg;C) dengan d = 50 mm dan &delta;<sub>maks</sub> = 0,059 mm (50H7/s6) dipasang pada T<sub>ruang</sub> = 25&deg;C dengan kelonggaran perakitan c<sub>rakit</sub> = 0,040 mm. Total muai yang dibutuhkan: 0,059 + 0,040 = 0,099 mm. Kenaikan suhu: &Delta;T = 0,099 / (11,5&times;10<sup>&minus;6</sup>&times;50) = 172,2&deg;C &rarr; T<sub>target</sub> = 25 + 172,2 = 197,2&deg;C (&le; 250&deg;C, AMAN). Latihan: Berapa T<sub>target</sub> jika hub terbuat dari aluminium (&alpha; = 23&times;10<sup>&minus;6</sup> /&deg;C) saat sama?</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan termal shrink-fit hub; pemanasan bantalan gelinding dibahas khusus di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 14.A; ke Subbab 14.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-17.</p>
<h4>Kesalahan umum</h4>
<p>Memanaskan hub dengan semburan api las (oxy-acetylene torch) secara tidak merata hingga merah membara (&gt; 500&deg;C) yang merusak struktur keras dan mendistorsi kebulatan lubang.</p>
  </details>

  <details>
  <summary><h3>C. Metode Pendinginan Poros (Es Kering / Nitrogen Cair) dan Kombinasi Termal</h3></summary>
<p><strong>Catatan:</strong> Menghitung penyusutan diameter d melalui pendinginan kriogenik ketika pemanasan hub dibatasi oleh suhu izin material atau dimensi hub terlalu besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penyusutan poros pada suhu es kering (&minus;78,5&deg;C) atau nitrogen cair (&minus;196&deg;C) serta merancang kombinasi pemanasan-pendinginan.</p>
<h4>Poin bahasan</h4>
<p>Es kering CO<sub>2</sub> (&minus;78,5&deg;C, &Delta;T &approx; &minus;103&deg;C); nitrogen cair LN<sub>2</sub> (&minus;196&deg;C, &Delta;T &approx; &minus;221&deg;C); penyusutan &Delta;d = &alpha;<sub>s</sub>&middot;d&middot;&Delta;T; risiko embun es (frost) dan kerapuhan sementara.</p>
<h4>Definisi &amp; notasi</h4>
<p>Dengan pendinginan poros sebesar &Delta;T<sub>s</sub> (negatif), penyusutan diameter d adalah |&Delta;d<sub>s</sub>| = &alpha;<sub>s</sub>&middot;d&middot;|&Delta;T<sub>s</sub>|. Bila dikombinasikan dengan pemanasan hub &Delta;T<sub>h</sub>, total kelonggaran perakitan adalah &alpha;<sub>h</sub>&middot;d&middot;&Delta;T<sub>h</sub> + &alpha;<sub>s</sub>&middot;d&middot;|&Delta;T<sub>s</sub>|.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan pendinginan poros bila hub ialah rangka mesin raksasa yang sulit dimasukkan ke oven, atau hub peka panas (seperti perunggu/plastik teknik). 2) Hitung penyusutan poros di es kering (&minus;78&deg;C) atau LN<sub>2</sub> (&minus;196&deg;C). 3) Pastikan poros langsung dipasang cepat sebelum embun beku menebal di permukaan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros baja (&alpha; = 11,5&times;10<sup>&minus;6</sup> /&deg;C) berdiameter d = 80 mm didinginkan dari 25&deg;C ke suhu nitrogen cair &minus;196&deg;C (&Delta;T = &minus;221&deg;C). Penyusutan diameter d adalah |&Delta;d<sub>s</sub>| = 11,5&times;10<sup>&minus;6</sup>&times;80&times;221 = 0,203 mm (203 &mu;m), cukup untuk memasukkan suaian berat 80H7/u6 (&delta;<sub>maks</sub> = 0,132 mm) dengan kelonggaran perakitan 71 &mu;m tanpa perlu memanaskan hub rangka besar. Latihan: Hitung penyusutan poros yang sama jika hanya memakai es kering (&minus;78,5&deg;C).</p>
<h4>Batas Cakupan</h4>
<p>Aplikasi perakitan kriogenik; aspek keamanan kriogenik K3 lapangan di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 14.B; ke Subbab 14.D. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-17.</p>
<h4>Kesalahan umum</h4>
<p>Merendam poros baja berkarbon tinggi yang rentan retak termal ke dalam LN<sub>2</sub> secara mendadak tanpa pembersihan embun air hingga muncul korosi terperangkap.</p>
  </details>

  <details>
  <summary><h3>D. Efek Temperatur Operasi Diferensial terhadap Pelonggaran dan Pengetatan Sambungan</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi perubahan interferensi saat mesin beroperasi pada suhu tinggi atau rendah, terutama bila hub dan poros berbeda koefisien muainya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung perubahan interferensi termal &Delta;&delta;<sub>T</sub> = (&alpha;<sub>h</sub> &minus; &alpha;<sub>s</sub>)&middot;d&middot;&Delta;T<sub>op</sub> dan mencegah hub aluminium selip di poros baja.</p>
<h4>Poin bahasan</h4>
<p>Ekspansi termal diferensial (&alpha;<sub>h</sub> &ne; &alpha;<sub>s</sub>); gradien suhu antara poros lebih panas vs hub lebih dingin (dan sebaliknya); koreksi &delta;<sub>min,suhu ruang</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika hub (&alpha;<sub>h</sub>) dan poros (&alpha;<sub>s</sub>) mengalami kenaikan suhu operasi seragam &Delta;T<sub>op</sub> = T<sub>op</sub> &minus; T<sub>rakit</sub>, perubahan interferensi diametral adalah &Delta;&delta;<sub>T</sub> = (&alpha;<sub>h</sub> &minus; &alpha;<sub>s</sub>)&middot;d&middot;&Delta;T<sub>op</sub> (bila &alpha;<sub>h</sub> &gt; &alpha;<sub>s</sub> seperti hub aluminium di poros baja, interferensi berkurang!).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung &Delta;T<sub>op</sub> saat operasi paling panas dan paling dingin. 2) Hitung &Delta;&delta;<sub>T</sub> = (&alpha;<sub>h</sub>&middot;&Delta;T<sub>h</sub> &minus; &alpha;<sub>s</sub>&middot;&Delta;T<sub>s</sub>)&middot;d. 3) Verifikasi bahwa &delta;<sub>min,op</sub> = &delta;<sub>min,ruang</sub> &minus; &Delta;&delta;<sub>T</sub> masih cukup menahan torsi saat panas, dan &delta;<sub>maks,dingin</sub> tidak meluluhkan hub saat suhu terendah.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hub aluminium (&alpha;<sub>h</sub> = 23,0&times;10<sup>&minus;6</sup> /&deg;C) dipasang di poros baja (&alpha;<sub>s</sub> = 11,5&times;10<sup>&minus;6</sup> /&deg;C) berdiameter d = 40 mm pada suhu ruang 25&deg;C dengan &delta;<sub>min</sub> = 0,045 mm. Saat mesin beroperasi pada suhu 105&deg;C (&Delta;T<sub>op</sub> = +80&deg;C), hub memuai lebih besar hingga interferensi menyusut sebesar &Delta;&delta;<sub>T</sub> = (23,0 &minus; 11,5)&times;10<sup>&minus;6</sup>&times;40&times;80 = 0,0368 mm (36,8 &mu;m)! Sisa interferensi tinggal 0,045 &minus; 0,0368 = 0,0082 mm (kehilangan 82% kapasitas torsi!). Latihan: Apa yang terjadi sebaliknya di poros baja di dalam hub aluminium jika unit beroperasi di ruang pendingin &minus;35&deg;C?</p>
<h4>Batas Cakupan</h4>
<p>Analisis termal operasi elastis; merujuk Bab 11 untuk konversi &delta;<sub>op</sub> ke kapasitas torsi.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 14.C; ke Subbab 14.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-17; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Memasang puli aluminium atau roda gigi perunggu di poros baja dengan suaian press ringan yang tampak kencang di bengkel (25&deg;C) namun langsung selip saat mesin memanas.</p>
  </details>

  <details>
  <summary><h3>E. Persiapan Permukaan, Chamfer Pengarah 15&deg;&ndash;30&deg;, dan Pencegahan Galling</h3></summary>
<p><strong>Catatan:</strong> Menentukan detail geometris ujung poros-lubang dan persiapan kebersihan permukaan untuk menjamin perakitan tanpa macet maupun goresan (galling).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu merancang sudut chamfer pengarah (lead-in chamfer), memilih pelumas rakit anti-galling, dan menyusun SOP perakitan.</p>
<h4>Poin bahasan</h4>
<p>Chamfer pengarah 15&deg;&ndash;30&deg; (lebih landai dari 45&deg;); panjang chamfer L<sub>ch</sub> &approx; 1,5&ndash;3 mm; degreasing shrink-fit vs pelumas MoS<sub>2</sub>/oli pada press-fit; pencegahan galling baja tahan karat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sudut chamfer landai 15&deg;&ndash;20&deg; pada ujung poros dan mulut lubang hub memandu sumbu hub agar koaksial sebelum tekanan kontak penuh terbentuk, mencegah pengelupasan tepi lubang (shaving/galling).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Berikan chamfer pengarah 15&deg;&ndash;20&deg; pada ujung poros dan mulut lubang hub (hindari sudut 45&deg; tajam untuk press-fit). 2) Untuk press-fit, bersihkan dan olesi pelumas anti-seize/oli ringan; untuk shrink-fit, bersihkan bebas minyak (degreasing) agar &mu; tetap tinggi. 3) Pada baja tahan karat (stainless steel) yang sangat rentan galling, prioritaskan shrink-fit termal atau pelapisan perak/MoS<sub>2</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada poros &Oslash;50 mm dengan interferensi H7/s6, dibuat lead-in chamfer 15&deg; sepanjang 2,5 mm di ujung poros (diameter ujung menjadi 50 &minus; 2&times;2,5&times;tan(15&deg;) = 48,66 mm &lt; lubang minimum 50,000 mm) hingga hub langsung terpusat masuk sepanjang 2,5 mm sebelum mulai menekan antarmuka. Latihan: Mengapa baut dan hub baja tahan karat 304/316 hampir pasti mengalami macet permanen (galling) jika ditekan secara press-fit kering?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 14; aplikasi khusus dudukan bantalan gelinding dibahas di Bab 15.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 14.D; ke Bab 15. Rujukan: Mott et al. (2018), Ed. 6, Bab 13 &sect;13-8; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan chamfer pengarah di ujung poros hingga hub miring saat awal penekanan dan menggaruk alur dalam di sepanjang dudukan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 15: Aplikasi Sambungan Interferensi pada Dudukan Bantalan Gelinding</h2></summary>
<p><strong>Catatan:</strong> Menguraikan aturan pemilihan suaian interferensi khusus cincin bantalan gelinding, penyusutan celah radial internal (RIC), serta metode pemasangan dan pembongkarannya.</p>
  <details>
  <summary><h3>A. Prinsip Rotating Load vs Stationary Load pada Cincin Dalam dan Luar Bantalan</h3></summary>
<p><strong>Catatan:</strong> Mengulas hukum fundamental pemilihan suaian bantalan agar cincin yang berputar terhadap arah beban tidak merayap (creep).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan apakah cincin dalam atau cincin luar bantalan yang wajib memakai suaian interferensi (k5, m5, n6 vs g6, H7).</p>
<h4>Poin bahasan</h4>
<p>Beban keliling (circumferential/rotating load); beban titik (point/stationary load); fenomena ring creep dan fretting; tabel pemilihan suaian ISO untuk bantalan.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika arah beban tetap (misal gaya berat/gaya sabuk) dan poros berputar, cincin dalam mengalami beban keliling (rotating load) hingga wajib memakai suaian interferensi (misal j5, k5, m5, n6) agar tidak berputar merayap menggerus poros; cincin luar mengalami beban titik (stationary load) hingga boleh memakai suaian pas/longgar (H7/J7) agar bantalan dapat bergeser aksial saat poros memuai.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Identifikasi komponen mana yang berputar relatif terhadap arah gaya radial. 2) Berikan suaian interferensi pada cincin yang menerima rotating load (umumnya poros k5/m5 untuk beban normal-berat). 3) Berikan suaian longgar/transisi pada cincin yang menerima stationary load (umumnya rumah H7/J7 untuk bantalan bebas/non-locating).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada poros pompa berputar d = 40 mm dengan gaya radial impeller tetap arahnya (beban normal), cincin dalam bantalan bola baris tunggal menerima rotating load hingga poros diberi toleransi 40k5 (+2/+13 &mu;m) dan rumah bantalan diberi 80H7 (0/+30 &mu;m). Sebaliknya, pada roda gerobak berporos diam (dead axle), cincin luar yang berputar hingga rumah bantalan memakai M7/N7 dan poros memakai g6. Latihan: Apa akibatnya jika cincin dalam bantalan poros berputar dipasang terlalu longgar (misal g6)?</p>
<h4>Batas Cakupan</h4>
<p>Pemilihan suaian dudukan bantalan; perhitungan umur lelah bantalan L<sub>10</sub> diserahkan ke Buku 07.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 14.E; ke Subbab 15.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 11 &sect;11-12; Mott et al. (2018), Ed. 6, Bab 14 &sect;14-9.</p>
<h4>Kesalahan umum</h4>
<p>Memberikan suaian sesak pada cincin dalam sekaligus cincin luar di bantalan sisi bebas (non-locating) hingga cincin luar terjepit saat poros memuai termal dan merusak bantalan.</p>
  </details>

  <details>
  <summary><h3>B. Dampak Interferensi Dudukan Poros terhadap Penyusutan Celah Radial Internal (RIC)</h3></summary>
<p><strong>Catatan:</strong> Mengulas bagaimana ekspansi cincin dalam bantalan akibat press-fit mengurangi celah bebas internal antara bola/rol dan lintasannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung pemuaian lintasan dalam cincin bantalan dan memahami bahaya hilangnya celah operasi.</p>
<h4>Poin bahasan</h4>
<p>Celah radial internal awal (RIC awal, CN/C3/C4); ekspansi cincin dalam akibat &delta;; perbedaan suhu cincin dalam-luar selama operasi.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cincin dalam bantalan ialah cincin tipis yang memuai keluar ketika dipaksa masuk ke poros bersuaian k5/m5/n6. Sekitar 75&ndash;80% dari interferensi diametral poros berpindah menjadi pemuaian diameter lintasan dalam, langsung mengurangi celah radial internal (RIC) bantalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Catat rentang RIC awal bantalan (misal kelas Normal CN atau C3) dari katalog pabrikan. 2) Hitung pengurangan celah akibat interferensi poros (dan rumah bila sesak). 3) Hitung pengurangan celah akibat perbedaan suhu operasi (cincin dalam lebih panas 5&ndash;15&deg;C daripada rumah). 4) Pastikan sisa RIC operasi masih positif (umumnya &ge; 0 untuk bantalan bola atau pilih kelas C3).</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan bola &Oslash;40 mm kelas CN punya RIC awal 6&ndash;20 &mu;m. Jika dipasang di poros 40m5 (+9/+20 &mu;m, lubang bantalan 0/&minus;12 &mu;m &rarr; interferensi maks 32 &mu;m), penyusutan RIC bisa mencapai ~25 &mu;m! Akibatnya pada bantalan dengan RIC awal minimum 6 &mu;m, celah operasi menjadi negatif (&minus;19 &mu;m, preload ekstrem!) yang memicu panas berlebih dan kegagalan dini. Latihan: Mengapa bantalan rol silindris pada suaian berat m6/n6 hampir selalu dipesan dengan kelas celah C3?</p>
<h4>Batas Cakupan</h4>
<p>Analisis mekanika penyusutan RIC; pemilihan kode bantalan penuh dibahas di Buku 07&ndash;08.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 15.A; ke Subbab 15.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 11 &sect;11-12; Mott et al. (2018), Ed. 6, Bab 14 &sect;14-9.</p>
<h4>Kesalahan umum</h4>
<p>Memesan bantalan standar CN lalu memasangnya pada suaian berat m6/n6 di lingkungan panas tanpa mengecek sisa celah radial internal.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung Pengurangan RIC (&Delta;r &approx; 0,8 &delta;ef) dan Memastikan Sisa Celah Operasi Aman</h3></summary>
<p><strong>Catatan:</strong> Melakukan perhitungan kuantitatif langkah demi langkah pengurangan celah radial internal bantalan dari toleransi suaian dan gradien termal.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung RIC<sub>sisa</sub> dan memutuskan apakah bantalan kelas CN cukup atau harus ditingkatkan ke kelas C3.</p>
<h4>Poin bahasan</h4>
<p>Faktor transfer ekspansi cincin dalam f<sub>exp</sub> &approx; 0,80 (poros baja pejal); penyusutan termal &Delta;<sub>T</sub> = &alpha;&middot;D<sub>m</sub>&middot;&Delta;T<sub>cincin</sub>; syarat RIC<sub>operasi</sub> &ge; 0.</p>
<h4>Definisi &amp; notasi</h4>
<p>Untuk poros baja pejal dan cincin dalam bantalan standar, ekspansi lintasan dalam mendekati &Delta;<sub>fit</sub> &approx; 0,80&middot;&delta;<sub>ef</sub>. Pengurangan celah akibat suhu cincin dalam lebih panas &Delta;T dari cincin luar adalah &Delta;<sub>T</sub> &approx; &alpha;&middot;D<sub>pw</sub>&middot;&Delta;T (D<sub>pw</sub> &approx; (d+D)/2). Jadi RIC<sub>op</sub> = RIC<sub>awal</sub> &minus; 0,80&middot;&delta;<sub>ef</sub> &minus; &Delta;<sub>T</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung &delta;<sub>maks</sub> dari toleransi poros dan lubang bantalan (Normal: 0/&minus;12 &mu;m untuk &Oslash;40&ndash;50 mm). 2) Hitung &Delta;<sub>fit</sub> = 0,80&middot;&delta;<sub>maks</sub> (atau kurangi kekasaran R<sub>a</sub> dulu). 3) Tambahkan efek suhu &Delta;<sub>T</sub>. 4) Bandingkan total pengurangan terhadap RIC<sub>min</sub> kelas CN vs C3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan 6208 (d = 40 mm, D = 80 mm, D<sub>pw</sub> = 60 mm) dipasang di poros 40k5 (+2/+13 &mu;m, lubang bantalan 0/&minus;12 &mu;m). Interferensi geometris maks = 13 &minus; (&minus;12) = 25 &mu;m; dengan kekasaran gerinda halus (&Delta;&delta;<sub>kasar</sub> &approx; 3 &mu;m), &delta;<sub>ef,maks</sub> = 22 &mu;m. Penyusutan akibat fit: &Delta;<sub>fit</sub> = 0,80&times;22 = 17,6 &mu;m. Jika suhu cincin dalam lebih panas 10&deg;C (&alpha; = 11,5&times;10<sup>&minus;6</sup>): &Delta;<sub>T</sub> = 11,5&times;10<sup>&minus;6</sup>&times;60.000&times;10 = 6,9 &mu;m. Total penyusutan maksimum = 17,6 + 6,9 = 24,5 &mu;m. Karena CN hanya 6&ndash;20 &mu;m (berisiko habis!), dipilih kelas C3 (15&ndash;33 &mu;m) hingga sisa minimal tetap aman di zona nol-positif. Latihan: Hitung &Delta;<sub>fit</sub> jika poros memakai 40j5 (&minus;3/+8 &mu;m) dengan &Delta;&delta;<sub>kasar</sub> = 3 &mu;m.</p>
<h4>Batas Cakupan</h4>
<p>Perhitungan praktis pengurangan RIC; simulasi elemen hingga kontak bola di tingkat lanjut.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 15.B; ke Subbab 15.D. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 11 &sect;11-12; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Mengukur celah bantalan dengan feeler gauge setelah terpasang hanya pada suhu ruang dingin tanpa menyisakan ruang bagi pemuaian termal saat mesin panas.</p>
  </details>

  <details>
  <summary><h3>D. Pemasangan dan Pembongkaran Bantalan: Pemanas Induksi dan Injeksi Oli</h3></summary>
<p><strong>Catatan:</strong> Mengulas metode aman memasukkan bantalan bersuaian sesak ke poros tanpa memukul cincin luar serta metode injeksi oli untuk poros besar.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan batas suhu pemanas induksi (110&ndash;120&deg;C), prosedur demagnetisasi, dan fitur alur injeksi oli (oil injection groove) di poros besar.</p>
<h4>Poin bahasan</h4>
<p>Pemanas induksi (induction bearing heater); batas suhu 110&deg;C (maks 125&deg;C untuk seal/grease); gaya tekan hanya pada cincin dalam; alur injeksi oli bertekanan (d &ge; 80&ndash;100 mm).</p>
<h4>Definisi &amp; notasi</h4>
<p>Memukul atau menekan cincin luar untuk memasukkan cincin dalam yang sesak di poros mengalirkan seluruh gaya pres melintasi bola/rol, meninggalkan cekungan brinelling di lintasan. Untuk pembongkaran poros besar, alur injeksi oli memompakan oli bertekanan (~50&ndash;150 MPa) ke antarmuka untuk mengapungkan hub/bantalan.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Panaskan bantalan terbuka dengan pemanas induksi hingga 110&deg;C (jangan pernah melebihi 125&deg;C agar stabilitas dimensi baja 100Cr6 dan gemuk seal tidak rusak), lalu demagnetisasi. 2) Jika ditekan dingin (bantalan kecil), tekan HANYA pada muka cincin dalam memakai selongsong pres (mounting sleeve). 3) Untuk poros d &ge; 100 mm, rancang alur distribusi oli dan lubang ulir pompa injeksi di ujung poros.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan 6310 (d = 50 mm) di poros 50k5 (&delta;<sub>maks</sub> = 25 &mu;m) dipanaskan memakai pemanas induksi dari 25&deg;C ke 110&deg;C (&Delta;T = 85&deg;C, &alpha; = 11,5&times;10<sup>&minus;6</sup> /&deg;C). Pemuaian lubang bantalan: &Delta;d = 11,5&times;10<sup>&minus;6</sup>&times;50&times;85 = 0,0489 mm (49 &mu;m &gt; 25 &mu;m), hingga bantalan meluncur masuk dengan tangan tanpa gaya pres sama sekali! Latihan: Mengapa bantalan berpenutup karet (2RS) dan sudah terisi gemuk tidak boleh direndam dalam bak oli panas atau dipanaskan di atas 120&deg;C?</p>
<h4>Batas Cakupan</h4>
<p>Praktik perakitan interferensi bantalan; tata cara pelumasan bantalan dibahas di Buku 07&ndash;08.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 15.C; ke Subbab 15.E. Rujukan: Mott et al. (2018), Ed. 6, Bab 14 &sect;14-9; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Menekan bantalan masuk ke poros dengan menekan cincin luar hingga lintasan bantalan langsung cacat brinelling sebelum mesin berputar semenit pun.</p>
  </details>

  <details>
  <summary><h3>E. Batas Cakupan Dudukan Bantalan terhadap Desain dan Umur Bantalan (Buku 07&ndash;08)</h3></summary>
<p><strong>Catatan:</strong> Menegaskan batas antara pekerjaan interferensi dudukan (Buku 05) dan pemilihan kapasitas serta umur bantalan (Buku 07&ndash;08).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mendokumentasikan persyaratan dudukan bantalan (suaian, kekasaran R<sub>a</sub>, tinggi bahu, radius fillet) untuk diserahkan ke gambar poros dan pemilihan bantalan.</p>
<h4>Poin bahasan</h4>
<p>Radius fillet bahu poros r<sub>s</sub> &lt; chamfer bantalan r<sub>min</sub>; tinggi bahu penyangga; kekasaran R<sub>a</sub> 0,4&ndash;0,8 &mu;m; batas ke Buku 07&ndash;08.</p>
<h4>Definisi &amp; notasi</h4>
<p>Buku 05 hanya memastikan cincin bantalan terikat tanpa creep dan sisa celah RIC aman; perhitungan beban ekivalen P, kapasitas dinamis C, dan umur L<sub>10</sub> sepenuhnya menjadi cakupan Buku 07&ndash;08.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Terima kode bantalan, ukuran d, dan batas chamfer r<sub>min</sub> dari Buku 07. 2) Tetapkan kelas toleransi poros (k5/m5), kekasaran R<sub>a</sub> &le; 0,8 &mu;m, dan radius fillet bahu r<sub>bahu</sub> &lt; r<sub>min</sub> bantalan. 3) Verifikasi sisa RIC bersama pabrikan bila putaran atau suhu ekstrem.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk bantalan 6308 (d = 40 mm, chamfer cincin dalam r<sub>min</sub> = 1,5 mm), dokumen antarmuka dari Buku 05 ke gambar kerja poros mencantumkan: diameter dudukan &Oslash;40k5, kekasaran R<sub>a</sub> 0,8 &mu;m, tinggi bahu D<sub>bahu</sub> = 49 mm, dan radius fillet bahu r<sub>bahu</sub> = 1,0 mm (&lt; 1,5 mm agar cincin dalam duduk rapat ke muka bahu). Latihan: Apa yang terjadi jika r<sub>bahu</sub> dibuat 2,0 mm pada bantalan berchamfer r<sub>min</sub> = 1,5 mm?</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 15; cincin penahan dan kerah penahan dibahas di Bab 16.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 15.D; ke Bab 16. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 11 &sect;11-12; Mott et al. (2018), Ed. 6, Bab 14 &sect;14-9.</p>
<h4>Kesalahan umum</h4>
<p>Membuat radius fillet bahu poros lebih besar daripada chamfer cincin dalam bantalan hingga bantalan mengganjal miring tidak menyentuh bahu.</p>
  </details>
</details>

<details>
<summary><h2>Bab 16: Cincin Penahan (Retaining Rings / Circlips) dan Kerah Penahan (Shaft Collars)</h2></summary>
<p><strong>Catatan:</strong> Membahas desain penguncian aksial pendamping pasak dan bantalan memakai circlip eksternal/internal (DIN 471/472), analisis beban dorong alur, serta kerah dan mur pengunci.</p>
  <details>
  <summary><h3>A. Fungsi Cincin Penahan Eksternal (DIN 471) dan Internal (DIN 472)</h3></summary>
<p><strong>Catatan:</strong> Mengulas peran cincin penahan pegas sebagai pengganti bahu poros atau tutup baut guna menahan pergeseran aksial ringan-sedang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih ukuran alur standar DIN 471 (poros) dan DIN 472 (lubang) beserta toleransi lebar alur H13.</p>
<h4>Poin bahasan</h4>
<p>DIN 471 (eksternal pada poros); DIN 472 (internal pada lubang); baja pegas (C67S/SAE 1060-1090); diameter alur d<sub>g</sub>; lebar alur H13.</p>
<h4>Definisi &amp; notasi</h4>
<p>Cincin penahan eksternal DIN 471 duduk di alur melingkar berdiameter d<sub>g</sub> &lt; d dengan kedalaman radial nominal t<sub>g</sub> = (d &minus; d<sub>g</sub>)/2 dan lebar alur H13 sedikit lebih lebar dari ketebalan cincin agar cincin terpasang rata tanpa terjepit.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih tipe eksternal (DIN 471) untuk mengunci hub/bantalan di poros atau internal (DIN 472) untuk mengunci cincin luar di rumah. 2) Ambil d<sub>g</sub>, lebar alur H13, dan jarak tepi ujung minimum dari tabel DIN/katalog pabrikan. 3) Cek orientasi pemasangan: sisi tajam (non-chamfer) menghadap beban aksial atau sisi rata menempel komponen.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada poros d = 40 mm, standar DIN 471 menetapkan diameter alur d<sub>g</sub> = 37,5 mm (batas 37,25&ndash;37,50 mm, kedalaman radial t<sub>g</sub> = 1,25 mm), lebar alur 1,85&ndash;1,99 mm (H13) untuk tebal cincin 1,75 mm, serta jarak margin ujung minimum 3,80 mm (&ge; 3&times;1,25 mm). Latihan: Sebutkan dimensi diameter alur dan kedalaman radial DIN 471 untuk poros d = 35 mm (d<sub>g</sub> = 33,0 mm).</p>
<h4>Batas Cakupan</h4>
<p>Geometri dasar DIN 471/472; perhitungan kapasitas dorong aksial di Subbab 16.B.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 15.E; ke Subbab 16.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Mengembangkan tang pembuka circlip terlalu lebar saat pemasangan hingga cincin baja pegas mengalami deformasi plastis dan kehilangan gaya jepitnya di alur.</p>
  </details>

  <details>
  <summary><h3>B. Analisis Kekuatan Geser Cincin (Fring) dan Kapasitas Dinding Alur (Fgroove)</h3></summary>
<p><strong>Catatan:</strong> Memeriksa dua mode kegagalan aksial ikatan circlip: terpotongnya badan cincin vs tergelincir/robeknya dinding alur poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung F<sub>ring</sub> dan F<sub>groove</sub> serta memverifikasi jarak margin ujung (end land &ge; 3&middot;t<sub>g</sub>) agar dinding ujung poros tidak robek.</p>
<h4>Poin bahasan</h4>
<p>Kapasitas geser cincin F<sub>ring</sub> = (&pi;&middot;d&middot;s<sub>ring</sub>&middot;S<sub>sy,ring</sub>)/n; kapasitas tumpu-geser dinding alur F<sub>groove</sub> = (&pi;&middot;d&middot;t<sub>g</sub>&middot;S<sub>y,poros</sub>)/n; syarat end land Y &ge; 3&middot;t<sub>g</sub>.</p>
<h4>Definisi &amp; notasi</h4>
<p>Sambungan circlip dibatasi oleh nilai terkecil antara kekuatan geser cincin (F<sub>ring</sub>) dan kekuatan tumpu dinding alur poros/hub (F<sub>groove</sub>). Selain itu, jarak sisa ujung poros di luar alur (end land Y) wajib &ge; 3&middot;t<sub>g</sub> agar dinding alur tidak tergeser keluar (shearing out the end).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung kapasitas tumpu dinding alur: luas proyeksi cincin A<sub>g</sub> = &pi;&middot;d&middot;t<sub>g</sub> (pendekatan katalog), hingga F<sub>groove</sub> = &pi;&middot;d&middot;t<sub>g</sub>&middot;S<sub>y,poros</sub> / n (atau gunakan rumus katalog pabrikan Rotor Clip/Seeger dengan faktor aman n = 2&ndash;3). 2) Bandingkan dengan kapasitas geser cincin F<sub>ring</sub>. 3) Cek Y &ge; 3&middot;t<sub>g</sub>.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros baja lunak AISI 1020 (S<sub>y</sub> = 350 MPa) berdiameter d = 40 mm punya alur DIN 471 dengan t<sub>g</sub> = 1,25 mm dan dipasang circlip baja pegas (S<sub>sy,ring</sub> = 800 MPa, tebal s<sub>ring</sub> = 1,75 mm). Dengan faktor aman n = 3: kapasitas geser cincin F<sub>ring</sub> = (&pi;&times;40&times;1,75&times;800)/3 = 58.643 N = 58,6 kN. Kapasitas tumpu dinding alur poros lunak: F<sub>groove</sub> = (&pi;&times;40&times;1,25&times;350)/3 = 18.326 N = 18,3 kN. Jadi dinding alur poros lunak lebih dulu membatasi beban aksial aman di 18,3 kN! Jarak end land wajib &ge; 3&times;1,25 = 3,75 mm (standar DIN: 3,80 mm). Latihan: Mengapa di poros aluminium (S<sub>y</sub> = 240 MPa), F<sub>groove</sub> hampir selalu jauh lebih kritis daripada F<sub>ring</sub>?</p>
<h4>Batas Cakupan</h4>
<p>Kapasitas statis aksial circlip; efek chamfer komponen dibahas di Subbab 16.D.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 16.A; ke Subbab 16.C. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Menempatkan alur circlip hanya 1 mm dari ujung poros hingga dinding ujung poros langsung robek patah saat menerima dorongan aksial ringan.</p>
  </details>

  <details>
  <summary><h3>C. Konsentrasi Tegangan Alur Circlip (Kt &approx; 3,0&ndash;5,0) dan Penempatannya pada Poros</h3></summary>
<p><strong>Catatan:</strong> Mengevaluasi betapa parahnya konsentrasi tegangan alur circlip yang berdinding tegak dan beradius dasar kecil terhadap umur lelah poros.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung penurunan kekuatan lelah di lokasi alur circlip serta menetapkan lokasi penempatannya di zona momen lentur rendah.</p>
<h4>Poin bahasan</h4>
<p>K<sub>t</sub> lentur &approx; 3,0&ndash;5,0 (dasar alur radius kecil r &approx; 0,1&ndash;0,2 mm); pengurangan diameter inti d<sub>g</sub>; penempatan di luar bantalan (M &approx; 0).</p>
<h4>Definisi &amp; notasi</h4>
<p>Karena dinding alur circlip tegak lurus (90&deg;) dan radius dasarnya kecil (umumnya r &le; 0,15&ndash;0,25 mm agar cincin tidak naik keluar), faktor konsentrasi tegangan alur circlip tinggi (K<sub>t</sub> = 3,0&ndash;5,0 pada lentur dan torsi).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Jangan pernah memotong alur circlip di zona tengah poros yang memikul momen lentur puncak M(x). 2) Tempatkan alur circlip di sisi luar bantalan (overhang pendek ber-M &approx; 0) atau berdekatan dengan ujung bebas torsi/lentur rendah. 3) Gunakan cincin tipe spiral atau kerah penjepit (clamp collar) bila beban lentur di lokasi itu tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros d = 40 mm punya alur DIN 471 (d<sub>g</sub> = 37,5 mm, r = 0,2 mm) dengan K<sub>t</sub> = 4,2. Jika diletakkan di zona momen lentur M = 150 N&middot;m, tegangan nominal di d<sub>g</sub> adalah 32&times;150.000/(&pi;&times;37,5&sup3;) = 29,0 MPa dan puncak lokalnya mencapai 4,2&times;29,0 = 121,8 MPa! Bila digeser ke sisi luar bantalan dengan M = 10 N&middot;m, puncak lokal turun ke 8,1 MPa. Latihan: Mengapa radius dasar alur circlip tidak boleh dibuat besar (misal r = 1,0 mm) untuk menurunkan K<sub>t</sub>?</p>
<h4>Batas Cakupan</h4>
<p>Kaitan langsung ke analisis kelelahan poros di Buku 04.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 16.B; ke Subbab 16.D. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 &amp; Lampiran A-15; Norton (2020), Ed. 6, Bab 10 &sect;10.10.</p>
<h4>Kesalahan umum</h4>
<p>Memotong alur circlip tepat di sebelah roda gigi di tengah poros bertumpuan dua hingga poros patah lelah di alur circlip.</p>
  </details>

  <details>
  <summary><h3>D. Pengaruh Sudut Chamfer Komponen Terpasang terhadap Kapasitas Aksial Circlip</h3></summary>
<p><strong>Catatan:</strong> Mengulas bagaimana chamfer atau radius besar pada sisi dalam hub atau bantalan mengurangi kapasitas aksial efektif cincin penahan secara drastis.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung pengurangan lengan tumpu atau kebutuhan shim/washer datar antara komponen berchamfer dan circlip.</p>
<h4>Poin bahasan</h4>
<p>Sudut chamfer komponen c<sub>maks</sub>; momen guling puntir pada badan cincin; pemakaian flat spacer/washer pelindung; kapasitas tereduksi (derated thrust).</p>
<h4>Definisi &amp; notasi</h4>
<p>Saat bantalan atau hub berchamfer besar r<sub>ch</sub> menekan circlip, gaya aksial tidak bekerja tepat di tepi permukaan poros melainkan bergeser keluar sejauh r<sub>ch</sub>, menciptakan momen lentur melingkar yang melengkungkan cincin hingga terlepas keluar dari alur (kapasitas bisa turun 50&ndash;70%).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Bandingkan lebar chamfer/radius komponen (r<sub>ch</sub>) terhadap tinggi tonjolan circlip di atas poros (umumnya hanya 1,5&ndash;3,0 mm). 2) Jika r<sub>ch</sub> &gt; 0,5&times;tonjolan circlip, sisipkan flat washer/shim baja keras berchamfer minimal antara komponen dan circlip. 3) Cek tabel derating pabrikan bila tanpa washer.</p>
<h4>Contoh &amp; latihan</h4>
<p>Bantalan 6308 (d = 40 mm) punya chamfer cincin dalam r = 1,5 mm, sementara circlip DIN 471 (d = 40 mm) hanya menonjol 2,2 mm di atas diameter poros (tebal 1,75 mm). Chamfer 1,5 mm menyisakan bidang kontak rata hanya 0,7 mm di tepi luar cincin hingga cincin terpelintir keluar pada beban ~35% kapasitas katalog. Solusi: sisipkan ring ganjal datar (support washer) tebal 2 mm berchamfer dalam 0,3 mm. Latihan: Mengapa support washer harus terbuat dari baja yang cukup keras?</p>
<h4>Batas Cakupan</h4>
<p>Detail interaksi kontak circlip-komponen.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 16.C; ke Subbab 16.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Menempelkan langsung bantalan berchamfer besar ke circlip tanpa washer penyangga hingga circlip terlepas (pop-out) saat menerima hentakan aksial.</p>
  </details>

  <details>
  <summary><h3>E. Perbandingan Setscrew Collar, Clamp Collar Belah, dan Locknut (KM/MB)</h3></summary>
<p><strong>Catatan:</strong> Membandingkan alternatif penguncian aksial tanpa alur circlip maupun yang berkapasitas beban aksial tinggi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih antara setscrew collar, one/two-piece clamp collar, dan locknut dengan lockwasher (KM/MB) sesuai besar gaya aksial.</p>
<h4>Poin bahasan</h4>
<p>Setscrew collar (murah, merusak poros); split clamp collar (friksi keliling 360&deg;, bebas takik alur); locknut KM &amp; tab washer MB (DIN 981 / ISO 2982) untuk beban aksial berat.</p>
<h4>Definisi &amp; notasi</h4>
<p>Clamp collar menjepit poros merata 360&deg; dengan sekrup tangensial tanpa memotong alur circlip (K<sub>t</sub> &approx; 1,0) dan tidak menggores poros. Untuk gaya aksial berat pada bantalan tirus/heliks, gunakan locknut KM berulir halus dengan tab washer MB (atau mur pengunci self-locking).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Gunakan setscrew collar hanya untuk beban aksial sangat ringan pada kecepatan rendah. 2) Pilih split clamp collar bila ingin mengunci posisi tanpa memotong alur pelemah poros dan mudah disetel ulang. 3) Wajib pakai locknut KM/MB atau mur pengunci presisi untuk mengunci bantalan gelinding berbeban aksial tinggi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Pada poros d = 40 mm di zona momen lentur sedang yang memerlukan penghenti aksial 5 kN tanpa alur pelemah K<sub>t</sub> = 4,2, dipilih two-piece clamp collar baja yang tidak memotong poros sama sekali. Sementara untuk mengunci bantalan rol tirus pompa berbeban aksial 15 kN, dipilih locknut KM 8 (ulir M40&times;1,5) dengan lockwasher MB 8. Latihan: Sebutkan 2 keunggulan clamp collar dibandingkan setscrew collar saat melakukan penyetelan posisi aksial berulang kali.</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 16; diagnosis kegagalan dan komparasi ikatan dibahas di Bab 17.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 16.D; ke Bab 17. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6 (Tabel 7-4) &amp; Bab 11 &sect;11-12; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan circlip DIN 471 biasa guna menahan beban aksial kontinu besar pada roda gigi heliks berat alih-alih bahu poros dan locknut KM.</p>
  </details>
</details>

<details>
<summary><h2>Bab 17: Diagnosis Kegagalan, Lepas-Pasang Berulang, dan Komparasi Pemilihan Sambungan</h2></summary>
<p><strong>Catatan:</strong> Mengidentifikasi akar masalah kegagalan di lapangan, menguantifikasi penurunan kapasitas press-fit saat dirakit ulang, prosedur perbaikan alur aus, serta matriks komparasi lengkap.</p>
  <details>
  <summary><h3>A. Analisis Kegagalan Pasak: Geser, Remuk, Wallowing, dan Patah Lelah Poros</h3></summary>
<p><strong>Catatan:</strong> Mengajarkan forensik mekanis sederhana untuk membedakan penyebab kegagalan pasak dan alur pasak dari jejak kerusakannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membaca pola patahan atau deformasi pada pasak dan alur untuk menetapkan apakah masalahnya beban kejut, backlash, atau salah desain lelah.</p>
<h4>Poin bahasan</h4>
<p>Patah geser datar (overload mendadak); remuk sisi pasak (tumpu kurang panjang); wallowing melebar (backlash bolak-balik); retak 45&deg; dari sudut alur (lelah torsi-lentur poros).</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap pola kerusakan menunjuk akar penyebab spesifik: bidang geser rata bersih menunjukkan kelebihan torsi puncak (atau fungsi sekering bekerja); pelebaran dinding alur berbentuk trapesium (wallowing) disertai serbuk karat merah menunjukkan celah backlash pada beban bolak-balik; retak heliks 45&deg; dari ujung alur menandakan kelelahan torsi poros akibat K<sub>ts</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Amati bentuk deformasi pasak (terpotong bersih vs gepeng samping vs bengkok miring). 2) Periksa kondisi sudut ujung alur di poros dan hub. 3) Sesuaikan tindakan korektif (perpanjang pasak, perketat suaian P9/P9, tambah radius alur, atau ganti ke shrink-fit/splines).</p>
<h4>Contoh &amp; latihan</h4>
<p>Pembongkaran kopling blower 45 kW menunjukkan pasak tidak putus, tetapi lebarnya penyok 0,5 mm di kedua sisi dan dinding alur hub melebar dengan serbuk oksida merah. Diagnosis: bukan kurang kekuatan geser, melainkan backlash awal terlalu longgar pada siklus start-stop sering. Solusi: ganti suaian alur menjadi P9/P9 atau beralih ke shrink-fit/locking assembly. Latihan: Pola retak seperti apa yang muncul jika alur pasak terlalu dekat dengan bahu poros?</p>
<h4>Batas Cakupan</h4>
<p>Diagnosis kegagalan ikatan pasak; teori mekanika retak lengkap di Buku 38.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 16.E; ke Subbab 17.B. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Mengganti pasak yang mengalami wallowing dengan material pasak lebih keras tanpa memperbaiki suaian longgarnya hingga justru alur poros yang hancur.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan Kapasitas Sambungan Interferensi akibat Lepas-Pasang Berulang</h3></summary>
<p><strong>Catatan:</strong> Mengulas fenomena burnishing (perataan puncak kekasaran) dan goresan mikro (micro-galling) setiap kali ikatan press-fit dibongkar-pasang.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menghitung berkurangnya interferensi efektif setelah siklus pembongkaran dan menetapkan batas pakai ulang press-fit vs shrink-fit.</p>
<h4>Poin bahasan</h4>
<p>Perataan berulang puncak R<sub>z</sub>; sedikit pelebaran plastis lubang; kehilangan &delta; sebesar ~5&ndash;15 &mu;m per siklus press-fit; keunggulan shrink-fit termal dalam siklus ulang.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap kali hub press-fit didorong lepas dan ditekan masuk kembali, puncak kekasaran tergerus lebih rata dan gesekan plastis lokal meninggalkan pengurangan interferensi diametral tambahan sekitar 5&ndash;15 &mu;m, menurunkan tekanan kontak dan kapasitas torsi hingga 15&ndash;30% setelah 2&ndash;3 kali bongkar-pasang.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Batasi jumlah bongkar-pasang press-fit mekanis (umumnya maks 1&ndash;2 kali sebelum ukur ulang mikrometer). 2) Gunakan shrink-fit termal atau sistem injeksi oli bila komponen harus dilepas-pasang berulang tanpa menggores permukaan. 3) Ukur ulang diameter poros dan lubang setelah pembongkaran untuk memverifikasi &delta;<sub>min</sub> masih terpenuhi.</p>
<h4>Contoh &amp; latihan</h4>
<p>Sambungan 50H7/r6 (&delta;<sub>min</sub> = 9 &mu;m, aktual terukur awal &delta; = 25 &mu;m) ditekan lepas dan dipasang ulang dua kali di bengkel perawatan. Pengukuran ulang menunjukkan lubang hub memuai +8 &mu;m dan permukaan poros tergerus &minus;6 &mu;m, menyisakan &delta; = 11 &mu;m (&minus;56% penurunan dari kondisi awal, hampir menyentuh batas bawah!). Latihan: Mengapa shrink-fit termal jauh lebih tahan terhadap siklus bongkar-pasang ulang daripada press-fit mekanis?</p>
<h4>Batas Cakupan</h4>
<p>Evaluasi siklus perawatan interferensi.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 17.A; ke Subbab 17.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.12; Mott et al. (2018), Ed. 6, Bab 13 &sect;13-8.</p>
<h4>Kesalahan umum</h4>
<p>Membongkar-pasang roda gigi press-fit berkali-kali dengan dongkrak mekanis tanpa mengukur ulang interferensi hingga suatu saat roda gigi selip di tengah operasi.</p>
  </details>

  <details>
  <summary><h3>C. Prosedur Perbaikan Alur Pasak Aus: Oversize Key, Stepped Key, dan Alur Baru</h3></summary>
<p><strong>Catatan:</strong> Memberikan tiga metode standar bengkel untuk merekondisi poros dan hub yang alur pasaknya sudah melebar atau rusak.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memilih antara pemesinan ulang ke pasak oversize, pembuatan stepped key, atau pemotongan alur baru di sudut 180&deg;/90&deg;.</p>
<h4>Poin bahasan</h4>
<p>Oversize parallel key (frais alur lebih lebar +1/+2 mm); stepped key (lebar berbeda di bagian poros vs hub); pemotongan alur baru pada posisi 180&deg; atau 90&deg;; syarat pemeriksaan retak NDT.</p>
<h4>Definisi &amp; notasi</h4>
<p>Jika hanya satu komponen (poros atau hub) yang alurnya melebar, alur yang rusak difrais/broach ulang lebih lebar (+1 s.d. +2 mm) dan dipakai stepped key; jika keduanya melebar, keduanya dilebarkan ke ukuran oversize seragam atau dibuat alur baru di posisi 180&deg; (bila bebas retak).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Wajib lakukan uji NDT (MPI/PT) terlebih dahulu; jika ada retak sudut, poros harus dibuang. 2) Untuk keausan ringan-sedang tanpa retak, frais alur ke ukuran oversize standar terdekat atau buat stepped key. 3) Bila alur lama terlalu parah, isi alur lama hanya sebagai penyeimbang non-struktural atau potong alur baru di sisi 180&deg;/90&deg; setelah memeriksa sisa kekuatan poros.</p>
<h4>Contoh &amp; latihan</h4>
<p>Poros d = 50 mm punya alur 14 mm yang melebar menjadi 14,4 mm, sementara alur hub 14 mm masih utuh di 14,02 mm. Setelah uji MPI bebas retak, alur poros difrais rapi menjadi lebar 15,0 mm (kedalaman tetap 5,5 mm) dan dibuat stepped key khusus berukuran lebar 15,0 mm di bagian bawah (masuk poros) serta 14,0 mm di bagian atas (masuk hub). Latihan: Kapan pemotongan alur baru di sisi 180&deg; lebih baik daripada melebarkan alur lama?</p>
<h4>Batas Cakupan</h4>
<p>Prosedur rekondisi bengkel; prosedur pengelasan poros penuh di luar buku ini.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 17.B; ke Subbab 17.D. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menyelipkan pelat seng/shim kaleng di samping pasak yang longgar sebagai perbaikan sementara yang langsung hancur dalam beberapa jam operasi.</p>
  </details>

  <details>
  <summary><h3>D. Matriks Komparasi Kuantitatif: Pasak, Splines, Interferensi, dan Locking Assembly</h3></summary>
<p><strong>Catatan:</strong> Menyajikan perbandingan komprehensif seluruh metode ikatan termasuk elemen penjepit konis komersial (keyless locking assembly).</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu mengevaluasi trade-off kapasitas torsi, K<sub>t</sub> poros, backlash, kemudahan bongkar-pasang, dan biaya pembuatan.</p>
<h4>Poin bahasan</h4>
<p>Pasak paralel vs pasak tirus vs splines lurus/involute vs press/shrink-fit vs keyless locking assembly (ringfeder/taper-lock).</p>
<h4>Definisi &amp; notasi</h4>
<p>Locking assembly (keyless bushing kerucut ganda bersekrup) menggabungkan keunggulan nol-backlash ikatan gesek dengan kemudahan bongkar-pasang dan nol kebutuhan oven/mesin pres, namun membutuhkan diameter luar hub sedikit lebih besar.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Nilai 5 kriteria utama: Torsi puncak &amp; kejut, Arah beban (searah vs bolak-balik), Konsentrasi tegangan poros (K<sub>t</sub>), Kemudahan perawatan, dan Biaya produksi. 2) Gunakan pasak paralel untuk torsi standar ekonomis; splines untuk torsi tinggi/sliding; shrink-fit untuk kecepatan tinggi tanpa backlash; locking assembly untuk kemudahan penyetelan fase dan bongkar-pasang cepat.</p>
<h4>Contoh &amp; latihan</h4>
<p>Untuk memindahkan torsi 1.500 N&middot;m bolak-balik di poros d = 55 mm berputar 1.800 rpm yang perlu disetel sudut fasenya saat perawatan: pasak paralel gagal karena backlash dan batas panjang; pasak tirus dilarang karena putaran tinggi; shrink-fit sulit disetel sudutnya. Pilihan terbaik adalah keyless locking assembly atau splines involute. Latihan: Sebutkan 1 kelemahan utama keyless locking assembly dibandingkan pasak paralel di hub berdiameter luar kecil.</p>
<h4>Batas Cakupan</h4>
<p>Sintesis komparatif seluruh metode di Buku 05.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 17.C; ke Subbab 17.E. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10&ndash;10.12; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2.</p>
<h4>Kesalahan umum</h4>
<p>Memilih metode ikatan hanya karena kebiasaan bengkel tanpa membandingkan biaya total siklus hidup dan keandalan pada beban bolak-balik.</p>
  </details>

  <details>
  <summary><h3>E. Studi Kasus Pemilihan Metode Sambungan Optimal untuk Variasi Torsi dan Siklus Perawatan</h3></summary>
<p><strong>Catatan:</strong> Melatih pengambilan keputusan pemilihan ikatan pada tiga skenario industri nyata dengan kendala berbeda.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyusun justifikasi teknik tertulis guna memilih jenis ikatan pada skenario kecepatan tinggi, kejut berat, dan perawatan rutin.</p>
<h4>Poin bahasan</h4>
<p>Skenario A: Blower sentrifugal 3.000 rpm; Skenario B: Pencampur aspal kejut berat bolak-balik; Skenario C: Puli sabuk perawatan berkala.</p>
<h4>Definisi &amp; notasi</h4>
<p>Setiap skenario dievaluasi dengan parameter T<sub>d</sub> = K<sub>a</sub>&middot;T<sub>nom</sub>, kecepatan putar n, frekuensi bongkar-pasang per tahun, dan diameter poros d.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung torsi desain T<sub>d</sub> untuk tiap skenario. 2) Saring opsi memakai matriks Subbab 17.D. 3) Tetapkan satu jenis ikatan pemenang beserta alasan penolakan opsi lainnya.</p>
<h4>Contoh &amp; latihan</h4>
<p>Skenario A (blower 30 kW, 2.950 rpm, T<sub>nom</sub> = 97,1 N&middot;m, K<sub>a</sub> = 1,1 &rarr; T<sub>d</sub> = 106,8 N&middot;m, poros &Oslash;38 mm, bongkar 1&times;/5 tahun): dipilih shrink-fit H7/r6 atau pasak paralel N9/JS9 seimbang, menolak pasak tirus karena unbalance di 2.950 rpm. Skenario B (pencampur kejut bolak-balik 180 rpm, T<sub>d</sub> = 2.800 N&middot;m, poros &Oslash;70 mm): dipilih splines involute DIN 5480 atau shrink-fit H7/s6, menolak pasak tunggal karena L &gt; 1,5d dan rawan wallowing. Latihan: Tentukan pilihan terbaik untuk Skenario C (puli sabuk-V 11 kW, 1.450 rpm, diganti setiap 6 bulan).</p>
<h4>Batas Cakupan</h4>
<p>Penutup Bab 17; studi kasus hitungan lengkap di Bab 18.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 17.D; ke Bab 18. Rujukan: Mott et al. (2018), Ed. 6, Bab 11 &sect;11-1&ndash;11-4; Norton (2020), Ed. 6, Bab 10 &sect;10.10&ndash;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan frekuensi bongkar-pasang perawatan hingga memilih shrink-fit berat pada komponen habis pakai yang harus diganti tiap beberapa bulan.</p>
  </details>
</details>

<details>
<summary><h2>Bab 18: Studi Kasus Integratif Perancangan Sambungan Poros-Hub Industri</h2></summary>
<p><strong>Catatan:</strong> Mengintegrasikan seluruh metode Buku 05 dalam empat proyek perhitungan lengkap (pasak paralel, shear pin, shrink-fit, dan dudukan bantalan) serta daftar periksa gambar kerja.</p>
  <details>
  <summary><h3>A. Studi Kasus 1: Pasak Paralel DIN 6885-1 dan Pemeriksaan Lelah Alur pada Gearbox 30 kW</h3></summary>
<p><strong>Catatan:</strong> Merancang lengkap pasak paralel Tipe A termasuk panjang efektif, penguncian aksial, dan evaluasi K<sub>f</sub> alur pasak di poros transmisi.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menyelesaikan perancangan pasak paralel dari data daya-putaran hingga spesifikasi gambar kerja DIN 6885-1.</p>
<h4>Poin bahasan</h4>
<p>Input: P = 30 kW, n = 960 rpm, K<sub>a</sub> = 1,25, d = 48 mm, L<sub>hub</sub> = 65 mm, poros AISI 1045 (S<sub>y</sub> = 530 MPa, S<sub>ut</sub> = 630 MPa), pasak AISI 1018 (S<sub>y</sub> = 370 MPa).</p>
<h4>Definisi &amp; notasi</h4>
<p>Torsi nominal T<sub>nom</sub> = 9.549,3&times;30/960 = 298,4 N&middot;m; torsi desain T<sub>d</sub> = 1,25&times;298,4 = 373,0 N&middot;m (373.000 N&middot;mm); gaya tangensial F = 2&times;373.000/48 = 15.542 N.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Pilih ukuran DIN 6885-1 untuk d = 48 mm (&gt; 44&ndash;50 mm): pasak 14&times;9 mm (t<sub>1</sub> = 5,5 mm, t<sub>2</sub> = 3,8 mm). 2) Dengan n = 2,5 pada pasak AISI 1018: &tau;<sub>izin</sub> = 0,577&times;370/2,5 = 85,4 MPa; &sigma;<sub>b,izin</sub> = 370/2,5 = 148,0 MPa. 3) Hitung L<sub>ef,geser</sub>, L<sub>ef,tumpu</sub>, L<sub>tot</sub> Tipe A, dan jarak bebas bahu d/10.</p>
<h4>Contoh &amp; latihan</h4>
<p>Hitungan: L<sub>ef,geser</sub> = 15.542/(14&times;85,4) = 13,00 mm. L<sub>ef,tumpu,hub</sub> (memakai t<sub>2</sub> = 3,8 mm) = 15.542/(3,8&times;148,0) = 27,63 mm (menentukan!). Untuk Tipe A, L<sub>tot,min</sub> = 27,63 + 14 = 41,63 mm &rarr; pilih panjang standar L = 45 mm (L<sub>ef</sub> = 31 mm, &le; 1,5&times;48 = 72 mm dan &lt; L<sub>hub</sub> = 65 mm). Pasang dengan jarak bebas min 48/10 = 4,8 mm (ambil 5 mm) dari fillet bahu. Cek lelah alur (r = 0,96 mm, K<sub>t</sub> = 2,14, K<sub>ts</sub> = 3,0, &radic;a = 0,35 mm<sup>1/2</sup> &rarr; q = 0,737 &rarr; K<sub>f</sub> = 1,84). Suaian alur: N9/JS9. Latihan: Hitung faktor aman tumpu aktual pada L = 45 mm (L<sub>ef</sub> = 31 mm).</p>
<h4>Batas Cakupan</h4>
<p>Integrasi lengkap desain pasak paralel.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 17.E; ke Subbab 18.B. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-2&ndash;11-4.</p>
<h4>Kesalahan umum</h4>
<p>Menentukan panjang pasak 65 mm sama persis dengan panjang hub hingga pasak menonjol keluar chamfer hub dan menyentuh bahu.</p>
  </details>

  <details>
  <summary><h3>B. Studi Kasus 2: Perancangan Shear Pin Sekering Torsi pada Mesin Pencacah (Shredder)</h3></summary>
<p><strong>Catatan:</strong> Merancang ikatan pengaman kopling flensa dengan dua buah shear pin terkalibrasi yang memutus daya saat mesin macet.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu menetapkan diameter leher shear pin, posisi radial di flensa, dan bushing baja keras.</p>
<h4>Poin bahasan</h4>
<p>Input: T<sub>nom</sub> = 420 N&middot;m, T<sub>putus</sub> = 840 N&middot;m (2,0&times;T<sub>nom</sub>), 2 buah pin simetris 180&deg; pada R<sub>pin</sub> = 75 mm, kuningan C36000 (S<sub>su</sub> = 240 MPa).</p>
<h4>Definisi &amp; notasi</h4>
<p>Dua pin membagi beban putus simetris (dengan toleransi posisi ketat memakai bushing reamer): gaya putus per pin F<sub>putus</sub> = T<sub>putus</sub> / (2&middot;R<sub>pin</sub>). Luas leher pin A<sub>neck</sub> = F<sub>putus</sub> / S<sub>su</sub>.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung gaya geser putus per pin F<sub>putus</sub> = 840.000 / (2&times;75) = 5.600 N. 2) Hitung luas penampang leher A<sub>neck</sub> = 5.600 / 240 = 23,33 mm&sup2;. 3) Hitung d<sub>neck</sub> dan pilih diameter batang pin nominal serta bushing keras.</p>
<h4>Contoh &amp; latihan</h4>
<p>Diameter leher pemutus d<sub>neck</sub> = &radic;(4&times;23,33/&pi;) = 5,45 mm (dibuat alur V/U melingkar berdiameter 5,45 &plusmn; 0,03 mm pada batang pin nominal &Oslash;8 mm). Bushing baja keras (HRC 60, lubang &Oslash;8H7, OD &Oslash;14 mm) dipasang tekan di kedua flensa tepat sejajar bidang pemisah (celah flensa 0,5 mm). Pada beban normal 420 N&middot;m, geser pin 120 MPa (50% S<sub>su</sub>); saat macet 840 N&middot;m, kedua pin putus serentak. Latihan: Berapa torsi putus jika salah satu pin lupa dipasang (hanya 1 pin)?</p>
<h4>Batas Cakupan</h4>
<p>Integrasi desain pin pengaman torsi.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 18.A; ke Subbab 18.C. Rujukan: Norton (2020), Ed. 6, Bab 10 &sect;10.10; Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6.</p>
<h4>Kesalahan umum</h4>
<p>Menggunakan pin baut baja kelas 8.8 biasa sebagai pengganti darurat ketika shear pin putus hingga fungsi sekering hilang dan gearbox hancur saat macet berikutnya.</p>
  </details>

  <details>
  <summary><h3>C. Studi Kasus 3: Shrink-Fit H7/s6 Hub Kopling Baja pada Poros Pompa 45 kW</h3></summary>
<p><strong>Catatan:</strong> Merancang lengkap ikatan shrink-fit tanpa pasak dari pemilihan suaian ISO 286, koreksi kekasaran, verifikasi torsi, luluh von Mises, hingga suhu pemanasan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu membuktikan kelayakan ikatan shrink-fit di batas minimum (anti-selip) dan batas maksimum (anti-luluh) secara simultan.</p>
<h4>Poin bahasan</h4>
<p>Input: P = 45 kW, n = 1.480 rpm, K<sub>a</sub> = 1,35, d = 50 mm, D<sub>o</sub> = 95 mm, L = 65 mm, baja AISI 1045 (E = 207.000 MPa, S<sub>y</sub> = 530 MPa, &alpha; = 11,5&times;10<sup>&minus;6</sup> /&deg;C), shrink-fit kering (&mu; = 0,15).</p>
<h4>Definisi &amp; notasi</h4>
<p>T<sub>nom</sub> = 9.549,3&times;45/1.480 = 290,35 N&middot;m; T<sub>d</sub> = 1,35&times;290,35 = 392,0 N&middot;m. Suaian 50H7/s6: &delta;<sub>min</sub> = 18 &mu;m, &delta;<sub>maks</sub> = 59 &mu;m. Kekasaran gerinda halus poros R<sub>a</sub> = 0,4 &mu;m (R<sub>z</sub> &approx; 2,0 &mu;m) dan lubang hub R<sub>a</sub> = 0,8 &mu;m (R<sub>z</sub> &approx; 4,0 &mu;m) &rarr; &Delta;&delta;<sub>kasar</sub> = 1,2&times;(2,0 + 4,0) = 7,2 &mu;m.</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung &delta;<sub>ef,min</sub> = 18 &minus; 7,2 = 10,8 &mu;m = 0,0108 mm. 2) Hitung p<sub>min</sub>, kapasitas torsi T<sub>kap</sub>, dan n<sub>selip</sub>. 3) Hitung p<sub>maks</sub> pada &delta;<sub>maks</sub> = 0,059 mm, &sigma;<sub>t,hub</sub>, &sigma;'<sub>hub</sub>, dan n<sub>y</sub>. 4) Hitung T<sub>panas</sub> perakitan.</p>
<h4>Contoh &amp; latihan</h4>
<p>Verifikasi minimum: p<sub>min</sub> = (207.000&times;0,0108/100)&times;[1 &minus; (50/95)&sup2;] = 22,356&times;(1 &minus; 0,2770) = 16,16 MPa. Kapasitas torsi: T<sub>kap</sub> = 0,5&times;&pi;&times;0,15&times;16,16&times;50&sup2;&times;65 = 618.737 N&middot;mm = 618,7 N&middot;m &rarr; n<sub>selip</sub> = 618,7/392,0 = 1,58 (AMAN). Verifikasi maksimum (&delta;<sub>maks</sub> = 0,059 mm): p<sub>maks</sub> = (207.000&times;0,059/100)&times;0,7230 = 88,30 MPa; &sigma;<sub>t,hub</sub> = 88,30&times;(95&sup2;+50&sup2;)/(95&sup2;&minus;50&sup2;) = 88,30&times;(11.525/6.525) = 155,96 MPa; &sigma;'<sub>hub</sub> = &radic;(155,96&sup2; + 155,96&times;88,30 + 88,30&sup2;) = 214,22 MPa &rarr; n<sub>y</sub> = 530/214,22 = 2,47 (AMAN). Suhu pemanasan (c<sub>rakit</sub> = 0,040 mm, T<sub>ruang</sub> = 25&deg;C): &Delta;T = (0,059+0,040)/(11,5&times;10<sup>&minus;6</sup>&times;50) = 172,2&deg;C &rarr; T<sub>panas</sub> = 197,2&deg;C. Latihan: Bagaimana n<sub>selip</sub> jika lubang hub hanya dibubut R<sub>a</sub> = 1,6 &mu;m (R<sub>z</sub> &approx; 8 &mu;m)?</p>
<h4>Batas Cakupan</h4>
<p>Integrasi lengkap desain shrink-fit.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 18.B; ke Subbab 18.D. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 3 &sect;3-16 &amp; Bab 7 &sect;7-8; Norton (2020), Ed. 6, Bab 10 &sect;10.12.</p>
<h4>Kesalahan umum</h4>
<p>Menaikkan suhu pemanasan hub di atas 300&deg;C untuk memperbesar celah masuk tanpa memperhatikan perubahan warna dan pelunakan tempering baja.</p>
  </details>

  <details>
  <summary><h3>D. Studi Kasus 4: Evaluasi Suaian k5 Dudukan Bantalan Gelinding dan Pengurangan RIC</h3></summary>
<p><strong>Catatan:</strong> Memeriksa kelayakan suaian interferensi k5 di poros motor listrik terhadap pengurangan celah radial internal (RIC) dan prosedur pemanasannya.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi apakah bantalan kelas Normal CN mencukupi atau harus memilih C3 serta menetapkan parameter pemanas induksi.</p>
<h4>Poin bahasan</h4>
<p>Input: Bantalan 6210 (d = 50 mm, D = 90 mm, D<sub>pw</sub> = 70 mm, lubang bantalan 0/&minus;12 &mu;m, RIC CN = 6&ndash;23 &mu;m, C3 = 18&ndash;36 &mu;m), poros 50k5 (+2/+13 &mu;m), &Delta;T<sub>cincin</sub> = 12&deg;C.</p>
<h4>Definisi &amp; notasi</h4>
<p>Interferensi geometris poros-bantalan: &delta;<sub>min</sub> = 2 &minus; 0 = 2 &mu;m; &delta;<sub>maks</sub> = 13 &minus; (&minus;12) = 25 &mu;m. Kekasaran gerinda dudukan poros R<sub>a</sub> = 0,4 &mu;m dan lubang bantalan R<sub>a</sub> = 0,2 &mu;m (&Delta;&delta;<sub>kasar</sub> &approx; 2,5 &mu;m).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Hitung &delta;<sub>ef,maks</sub> = 25 &minus; 2,5 = 22,5 &mu;m. 2) Hitung pengurangan celah akibat suaian &Delta;<sub>fit</sub> = 0,80&times;22,5 = 18,0 &mu;m. 3) Hitung pengurangan akibat gradien suhu &Delta;<sub>T</sub> = 11,5&times;10<sup>&minus;6</sup>&times;70.000&times;12 = 9,66 &mu;m. 4) Cek total penyusutan terhadap RIC<sub>min</sub> CN dan C3.</p>
<h4>Contoh &amp; latihan</h4>
<p>Total penyusutan celah maksimum = 18,0 + 9,66 = 27,66 &mu;m. Pada bantalan kelas CN (RIC = 6&ndash;23 &mu;m), bahkan saat batas atas 23 &mu;m pun celah operasi habis menjadi negatif (&minus;4,66 &mu;m, preload berisiko panas!). Dengan beralih ke bantalan **6210-C3** (RIC = 18&ndash;36 &mu;m), pada kasus terburuk sisa celah hanya &minus;9,7 &mu;m (pada kombinasi ekstrem &le; 1% peluang) dan pada nilai tengah (RIC = 27 &mu;m, penyusutan rata-rata ~20 &mu;m) sisa celah operasi sehat di +7 &mu;m. Pemasangan memakai pemanas induksi pada 110&deg;C (&Delta;d = 11,5&times;10<sup>&minus;6</sup>&times;50&times;85 = 48,9 &mu;m &gt; 25 &mu;m). Latihan: Berapa sisa RIC saat rata-rata jika dipakai poros 50m5 (+9/+20 &mu;m)?</p>
<h4>Batas Cakupan</h4>
<p>Integrasi lengkap dudukan bantalan gelinding.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 18.C; ke Subbab 18.E. Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 11 &sect;11-12; Mott et al. (2018), Ed. 6, Bab 14 &sect;14-9.</p>
<h4>Kesalahan umum</h4>
<p>Mengabaikan panas rotor motor listrik yang membuat cincin dalam bantalan lebih panas 10&ndash;15&deg;C daripada rumah stator hingga bantalan CN macet saat panas.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Verifikasi Akhir Gambar Kerja Sambungan Poros-Hub</h3></summary>
<p><strong>Catatan:</strong> Menyusun daftar periksa (checklist) akhir sebelum gambar kerja poros dan hub diserahkan ke manufaktur maupun buku lanjutan.</p>
<p><strong>Brief:</strong></p>
<h4>Tujuan</h4>
<p>Mampu memverifikasi kelengkapan seluruh toleransi, kekasaran, chamfer, dan batas keselamatan pada gambar produksi.</p>
<h4>Poin bahasan</h4>
<p>Checklist pasak/alur; checklist splines; checklist shrink/press-fit; checklist bantalan &amp; circlip; serah terima ke Buku 06 &amp; Buku 18.</p>
<h4>Definisi &amp; notasi</h4>
<p>Gambar kerja dinyatakan siap rilis produksi hanya jika memuat dimensi lengkap, kelas toleransi ISO, kekasaran R<sub>a</sub> permukaan kontak, radius dasar alur, jarak bahu d/10, chamfer pengarah 15&deg;&ndash;20&deg;, dan catatan perakitan (pelumas atau suhu pemanasan).</p>
<h4>Rumus &amp; prosedur</h4>
<p>1) Periksa pasak: standar (DIN 6885-1), tipe (A/B/C), ukuran b&times;h&times;L, dimensi ukur d &minus; t<sub>1</sub> dan d + t<sub>2</sub>, toleransi N9/JS9/P9, jarak bahu &ge; d/10. 2) Periksa interferensi: kelas ISO (H7/s6, k5), batas kekasaran R<sub>a</sub> &le; 0,8&ndash;1,6 &mu;m, chamfer 15&deg;&ndash;20&deg;, instruksi suhu pemanasan/gaya pres. 3) Periksa pengunci aksial: lebar H13 circlip, end land &ge; 3t<sub>g</sub>, atau kode locknut KM/MB.</p>
<h4>Contoh &amp; latihan</h4>
<p>Audit akhir gambar poros gearbox 30 kW (Kasus 1 &amp; 4): seluruh toleransi pasak 14N9/JS9, ukuran cek 48 &minus; 5,5 = 42,5 mm, jarak bahu 5,0 mm (&ge; 4,8 mm), dudukan bantalan 50k5 R<sub>a</sub> 0,4 &mu;m dengan r<sub>bahu</sub> = 1,0 mm, serta catatan pemanas induksi 110&deg;C untuk 6210-C3 tercantum lengkap. Latihan: Item apa yang wajib diserahkan dari Buku 05 ke perancang kopling di Buku 06?</p>
<h4>Batas Cakupan</h4>
<p>Penutup resmi Buku 05; kopling dan rem dibahas di Buku 06.</p>
<h4>Keterkaitan</h4>
<p>Dari Subbab 18.D; ke Buku 06 (Kopling, Rem, dan Kopling Gesek). Rujukan: Budynas &amp; Nisbett (2020), Ed. 11, Bab 7 &sect;7-6&ndash;7-8; Mott et al. (2018), Ed. 6, Bab 11 &sect;11-1&ndash;11-4.</p>
<h4>Kesalahan umum</h4>
<p>Mengirim gambar kerja ke bengkel hanya dengan keterangan 'pasak 14 mm' atau 'suaian sesak' tanpa kode toleransi ISO dan batas kekasaran R<sub>a</sub>.</p>
  </details>
</details>

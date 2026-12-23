<h1>Pengendali Kecepatan: Governor Watt, Porter, Proell, dan Hartnell</h1>

<h2>Daftar Bab Buku 53</h2>

<p><strong>Bidang:</strong> 02. Teknik Mesin | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Kinematika dan Dinamika Mesin</p>
<p><strong>Batas Cakupan:</strong> fungsi governor dan perbandingannya dengan roda gila (Buku 52); governor sentrifugal gravitasi (Watt, Porter, Proell) dan governor pegas (Hartnell); karakteristik sensitiveness, stability, hunting, isochronism, effort, power, gesekan peluncur, uji droop, perawatan peluncur, dan batas kecepatan rendah; tidak membahas sistem kontrol kecepatan elektronik/PID modern (milik rumpun Teori Sistem Kendali), governor hidrolik tingkat lanjut, maupun balancing massa berputar dan resiprokal (milik Buku 54–55).</p>

<details>
<summary><h2>Bab 1: Fungsi pengatur kecepatan dan perbedaannya dengan roda gila</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka memisahkan peran governor (pengendali suplai bahan bakar terhadap perubahan beban jangka menengah) dari roda gila (peredam fluktuasi torsi per siklus) beserta batasan keselamatan dan disiplin.</p>

  <details>
  <summary><h3>A. Peran governor terhadap gangguan beban eksternal</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana governor merespons kenaikan atau penurunan beban poros mesin secara berkelanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi dasar governor dalam mengatur aliran fluida kerja atau bahan bakar saat beban mesin berubah.</p>
  <h4>Poin bahasan</h4><ul><li>Keseimbangan antara daya keluaran mesin dan daya yang diminta beban</li><li>Mekanisme penutupan katup throttle/fuel rack saat putaran naik</li><li>Perbedaan kontrol kecepatan rata-rata terhadap riak kecepatan siklik</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Putaran kerja rata-rata \(N\) (rpm); kecepatan sudut \(\omega = \frac{2\pi N}{60}\) (rad/s); daya poros \(P = T\omega\) (W) (Khurmi &amp; Gupta, 2005; Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan torsi penggerak \(T_e\) terhadap torsi beban \(T_L\). (2) Bila \(T_L\) turun mendadak sehingga \(\omega\) naik, deteksi kenaikan gaya sentrifugal pada governor. (3) Gunakan pergeseran peluncur (sleeve) untuk memperkecil bukaan katup bahan bakar sampai \(T_e = T_L\) kembali.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator diesel \(1500\text{ rpm}\) kehilangan \(40\%\) beban secara tiba-tiba; tanpa governor, poros akan mengalami overspeed berbahaya. Governor mengangkat peluncur dan menurunkan injeksi bahan bakar hingga kecepatan stabil sedikit di atas \(1500\text{ rpm}\). Latihan: jelaskan arah gerak peluncur dan katup uap saat beban pompa air meningkat dari \(50\%\) ke \(90\%\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sistem pengendali elektronik (PID/PLC) maupun governor hidrolik lanjut (milik rumpun Teori Sistem Kendali) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menjadi pintu masuk seluruh Buku 53; langsung melanjutkan bahasan roda gila pada Buku 52.</p>
  <h4>Kesalahan umum</h4><p>Mengira governor bertugas meniadakan fluktuasi torsi akibat langkah hisap-kompresi-usaha-buang pada satu siklus.</p>
  </details>

  <details>
  <summary><h3>B. Perbandingan fungsi governor dan roda gila (flywheel)</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan struktural antara roda gila dan governor dari sisi mekanisme kerja, skala waktu, dan kebutuhan pemasangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan peran, besaran pengendali, dan kasus di mana hanya satu atau keduanya wajib dipasang.</p>
  <h4>Poin bahasan</h4><ul><li>Roda gila: penyimpan energi kinetik rotasi \(E = \frac{1}{2}I\omega^2\)</li><li>Governor: pengatur laju masukan energi dari sumber daya eksternal</li><li>Contoh mesin berbeban konstan namun torsi berdenyut (mesin pres) vs. beban berubah-ubah (generator)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Energi roda gila \(E = \frac{1}{2}I\omega^2\) (J); koefisien fluktuasi kecepatan \(C_s = \frac{\omega_{\max}-\omega_{\min}}{\omega_{\mathrm{mean}}}\) (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi sumber variasi kecepatan: torsi siklik internal atau perubahan beban eksternal. (2) Bila variasi berasal dari torsi internal per siklus, gunakan roda gila (lihat Buku 52). (3) Bila variasi berasal dari perubahan beban eksternal, pasang governor.</p>
  <h4>Contoh &amp; latihan</h4><p>Motor listrik penggerak mesin pres (punch press) memerlukan roda gila besar untuk meredam lonjakan beban sesaat, tetapi tidak selalu membutuhkan governor sentrifugal; sebaliknya turbin air berbeban jaringan listrik memerlukan governor. Latihan: tentukan apakah mesin genset 1-silinder memerlukan roda gila saja, governor saja, atau keduanya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan diagram momen puntir dan massa inersia roda gila penuh tetap berada di Buku 52 (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 52 (Roda Gila) dengan seluruh konstruksi governor pada Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Menukar peran roda gila dan governor atau mengira keduanya saling menggantikan sepenuhnya.</p>
  </details>

  <details>
  <summary><h3>C. Klasifikasi governor: sentrifugal versus inersia</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dua keluarga besar governor mekanis berdasarkan prinsip fisik gaya pengindera putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan governor Watt, Porter, Proell, dan Hartnell ke dalam subkelompok berbasis gaya gravitasi atau pegas.</p>
  <h4>Poin bahasan</h4><ul><li>Governor sentrifugal (mengandalkan keseimbangan gaya sentrifugal \(mr\omega^2\))</li><li>Governor gravitasi/dead-weight (Watt, Porter, Proell)</li><li>Governor berbeban pegas (Hartnell, Hartung, Wilson-Hartnell) serta governor inersia</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal bola terbang \(F_c = m\omega^2 r\) (N), dengan massa bola \(m\) (kg) dan radius putar \(r\) (m) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa sumber gaya pemulih utama yang melawan \(F_c\). (2) Bila gaya pemulih berasal dari berat bola dan beban mati, golongkan sebagai tipe gravitasi. (3) Bila berasal dari pegas terkompresi/tertarik, golongkan sebagai tipe pegas.</p>
  <h4>Contoh &amp; latihan</h4><p>Governor Watt hanya memakai berat bola terbangnya sendiri, sedangkan Porter menambah beban mati tengah pada peluncur, dan Hartnell mengganti gaya gravitasi dominan dengan pegas heliks di dalam rumah peluncur. Latihan: klasifikasikan governor yang sumbu putarnya dipasang horizontal dan memakai pegas koil penahan bola.</p>
  <h4>Batas Cakupan</h4><p>Governor inersia dan governor pendulum ganda di luar empat model inti hanya diulas sebagai taksonomi singkat (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.A. Memetakan urutan pembahasan Bab 2 (Watt), Bab 3 (Porter), Bab 4 (Proell), dan Bab 5 (Hartnell).</p>
  <h4>Kesalahan umum</h4><p>Menyangka governor gravitasi (Watt/Porter) tetap berfungsi normal apabila dipasang miring atau horizontal.</p>
  </details>

  <details>
  <summary><h3>D. Komponen mekanis utama pada rakitan governor</h3></summary>
  <p><strong>Catatan:</strong> Mengenali poros penggerak (spindle), lengan atas-bawah, bola terbang (flyball), peluncur (sleeve), dan tuas katup (throttle linkage).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak alur gerak kinematis dari poros mesin sampai ke tuas pengatur katup uap atau bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Spindle dan transmisi roda gigi payung (bevel gear) dari poros engkol</li><li>Sendi engsel (pin joint) antara lengan atas, bola, dan lengan bawah</li><li>Pengait peluncur (collar), bell-crank lever, dan batang penggerak katup</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi governor \(h\) (m); radius lintasan pusat bola \(r\) (m); langkah angkat peluncur \(\Delta s\) (m) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar sumbu vertikal spindle. (2) Telusuri gerak bola menjauh dari sumbu saat \(N\) naik. (3) Ikuti perpindahan naik peluncur menuju tuas pengurang bukaan katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada governor vertikal standar, ketika putaran poros naik dari \(N_1\) ke \(N_2\), bola bergerak radial keluar (\(\Delta r &gt; 0\)), tinggi \(h\) mengecil, dan peluncur terangkat naik (\(\Delta s &gt; 0\)) untuk menutup sebagian katup. Latihan: sebutkan dampak fatal apabila sambungan pin pada collar lepas saat mesin berbeban penuh.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas toleransi manufaktur pin/bushing atau pemilihan bahan bantalan (ranah Elemen Mesin) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat langsung untuk pemodelan diagram benda bebas pada Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Melupakan fitur pengaman (safety stop) penutup katup penuh bila sabuk penggerak governor putus.</p>
  </details>

  <details>
  <summary><h3>E. Keselamatan operasi dan batas kecepatan mekanis governor</h3></summary>
  <p><strong>Catatan:</strong> Menekankan risiko overspeed, kegagalan sambungan tuas, dan pentingnya pembatas langkah mekanis (stops).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga bahaya utama governor mekanis beserta kontrol keselamatan dasar desain.</p>
  <h4>Poin bahasan</h4><ul><li>Batas atas-bawah langkah peluncur (mechanical stop) agar lengan tidak mengunci</li><li>Risiko ledakan roda gila/rotor jika tuas throttle macet pada posisi terbuka</li><li>Inspeksi rutin sabuk/gir penggerak governor dan pelindung selubung putar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Putaran kerja maksimum aman \(N_{\max}\); faktor keamanan tegangan tarik lengan \(SF\) (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan batas fisik \(r_{\min}\) dan \(r_{\max}\) yang masih bebas benturan. (2) Pasang pelindung (guard) terhadap bola terbang berenergi kinetik tinggi. (3) Rancang katup fail-safe agar tertutup bila penggerak governor terputus.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola governor bermassa \(2\text{ kg}\) pada \(r = 0{,}15\text{ m}\) dan \(N = 300\text{ rpm}\) (\(\omega = 31{,}42\text{ rad/s}\)) mengalami gaya sentrifugal \(F_c = 2(31{,}42^2)(0{,}15) \approx 296{,}1\text{ N}\) yang terus menarik lengan engsel. Latihan: hitung gaya sentrifugal tersebut bila putaran melonjak dua kali lipat menjadi \(600\text{ rpm}\) (catatan: meningkat 4 kali lipat).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kelelahan logam atau kekuatan las lengan menjadi cakupan rumpun Kekuatan Material (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 1 ke praktik perawatan di Bab 20 dan batas putaran di Bab 21.</p>
  <h4>Kesalahan umum</h4><p>Merancang bola governor berat tanpa penutup pelindung atau tanpa pembatas langkah maksimum.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Governor sentrifugal Watt berbola terbang</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah governor pendulum konis sederhana ciptaan Watt: geometri lengan, keseimbangan momen, rumus tinggi \(h = 895/N^2\), keterbatasan putaran tinggi, serta contoh perhitungan.</p>

  <details>
  <summary><h3>A. Geometri pendulum konis dan kondisi keseimbangan</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan hubungan antara sudut kemiringan lengan \(\alpha\), jari-jari \(r\), tinggi \(h\), dan gaya sentrifugal \(F_c\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambar diagram benda bebas bola terbang governor Watt dan menurunkan persamaan kesetimbangan momen terhadap titik engsel atas.</p>
  <h4>Poin bahasan</h4><ul><li>Panjang lengan \(L\), jari-jari putar \(r\), sudut \(\alpha\) terhadap sumbu vertikal</li><li>Keseimbangan gaya: \(T\cos\alpha = mg\) dan \(T\sin\alpha = m\omega^2 r\)</li><li>Pembagian dua persamaan menghasilkan \(\tan\alpha = \frac{r}{h} = \frac{\omega^2 r}{g}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tinggi \(h = L\cos\alpha\) (m); sudut lengan \(\alpha\) terhadap vertikal; percepatan gravitasi \(g = 9{,}81\text{ m/s}^2\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar satu bola bermassa \(m\) dengan tiga gaya: berat \(mg\) ke bawah, gaya sentrifugal \(m\omega^2 r\) ke luar, dan tegangan lengan \(T\). (2) Ambil keseimbangan momen terhadap titik pivot engsel atas \(O\). (3) Eliminasi \(r\) untuk memperoleh hubungan \(h\) terhadap \(\omega\).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika massa bola \(m = 2{,}5\text{ kg}\) dan \(\omega = 10\text{ rad/s}\), maka \(h = \frac{g}{\omega^2} = \frac{9{,}81}{100} = 0{,}0981\text{ m} = 98{,}1\text{ mm}\), bebas dari nilai \(m\)! Latihan: periksa bagaimana nilai tinggi \(h\) berubah apabila massa bola digandakan menjadi \(5\text{ kg}\) pada \(\omega\) tetap.</p>
  <h4>Batas Cakupan</h4><p>Massa lengan dan gesekan peluncur diabaikan pada model Watt ideal ini (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.C–1.D. Menjadi fondasi bagi governor Porter (Bab 3) dan Proell (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menulis \(h\) sebagai tinggi lengan bawah hingga peluncur alih-alih jarak vertikal dari titik pertemuan sumbu lengan ke pusat bola.</p>
  </details>

  <details>
  <summary><h3>B. Rumus tinggi governor Watt h = 895 / N²</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan bentuk praktis teknik \(h \approx \frac{895}{N^2}\text{ m}\) dengan memasukkan \(\omega = \frac{2\pi N}{60}\) dan \(g = 9{,}81\text{ m/s}^2\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tinggi governor Watt secara cepat dari putaran \(N\) (rpm) dan sebaliknya.</p>
  <h4>Poin bahasan</h4><ul><li>Substitusi \(\omega^2 = \frac{4\pi^2 N^2}{3600}\)</li><li>Konstanta teknik \(\frac{3600 \times 9{,}81}{4\pi^2} \approx 894{,}56 \approx 895\text{ m}\cdot\text{rpm}^2\)</li><li>Sensitivitas penurunan \(\Delta h\) pada putaran rendah vs. putaran tinggi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(h = \frac{g}{\omega^2} = \frac{895}{N^2}\text{ m}\), dengan \(N\) dalam rpm dan \(h\) dalam meter (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan \(N\) dinyatakan dalam rpm (bukan rad/s). (2) Kuadratkan \(N\) dan bagi \(895\) dengan \(N^2\). (3) Nyatakan hasil dalam meter (atau kalikan \(1000\) untuk milimeter).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(N = 60\text{ rpm}\), \(h = \frac{895}{3600} \approx 0{,}2486\text{ m} = 248{,}6\text{ mm}\). Jika putaran naik menjadi \(65\text{ rpm}\), \(h \approx 0{,}2118\text{ m}\) sehingga tinggi menyusut sebesar \(36{,}8\text{ mm}\). Latihan: hitung tinggi governor Watt pada \(N = 75\text{ rpm}\) dan \(N = 80\text{ rpm}\) dalam milimeter.</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup efek kelonggaran pin engsel atau pegas penyeimbang tambahan (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2.A. Diperdalam pada Bab 6 dan latihan Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan nilai \(\omega\) (rad/s) ke rumus \(895/N^2\) yang hanya berlaku untuk \(N\) dalam rpm.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa governor Watt gagal pada putaran tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara kuantitatif betapa kecilnya perubahan tinggi \(\Delta h\) saat \(N\) melebihi sekitar \(80\text{–}100\text{ rpm}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuktikan secara numerik bahwa governor Watt kehilangan kepekaan gerak pada kecepatan tinggi modern.</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan \(\Delta h\) untuk kenaikan \(10\text{ rpm}\) di sekitar \(60\text{ rpm}\) vs. \(200\text{ rpm}\)</li><li>Batas praktis operasi Watt governor: \(60\text{–}80\text{ rpm}\)</li><li>Alasan lahirnya governor berbeban (Porter) dan berpegas (Hartnell)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laju perubahan tinggi terhadap putaran: \(\frac{dh}{dN} = -\frac{1790}{N^3}\text{ m/rpm}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tinggi \(h_1\) dan \(h_2\) pada rentang kecepatan rendah (\(60\text{–}66\text{ rpm}\)). (2) Ulangi pada rentang kecepatan tinggi (\(200\text{–}220\text{ rpm}\)). (3) Bandingkan besar perubahan \(\Delta h\) terhadap gesekan mekanis peluncur.</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan putaran \(10\%\) dari \(60\text{ rpm}\) ke \(66\text{ rpm}\) menurunkan tinggi sebesar \(43{,}1\text{ mm}\); tetapi kenaikan \(10\%\) dari \(200\text{ rpm}\) ke \(220\text{ rpm}\) hanya menurunkan tinggi sebesar \(3{,}9\text{ mm}\) — terlalu kecil untuk menggerakkan katup! Latihan: hitung perubahan tinggi \(\Delta h\) saat putaran naik dari \(300\text{ rpm}\) ke \(330\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam ketidakstabilan mekanis pada putaran tinggi ada di Bab 8 dan Bab 21 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 2 ke motivasi lahirnya governor Porter (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar massa bola terbang \(m\) akan menaikkan nilai \(h\) pada governor Watt ideal.</p>
  </details>

  <details>
  <summary><h3>D. Perhitungan jarak pivot sumbu dan panjang lengan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan kasus lengan atas bertemu di sumbu poros (pivot pada spindle) dari lengan yang berengsel di luar sumbu (offset \(e\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tinggi efektif \(h\) apabila titik engsel lengan berada pada jarak \(e\) dari sumbu spindle.</p>
  <h4>Poin bahasan</h4><ul><li>Geometri dasar segitiga siku-siku dengan \(L\), \(r\), dan \(h\)</li><li>Koreksi offset pivot: \(h = \frac{r}{\tan\alpha}\) tetap diukur ke titik potong sumbu lengan</li><li>Langkah angkat peluncur \(s_{\mathrm{sleeve}} = 2(h_1 - h_2)\) untuk lengan simetris</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dengan offset pivot \(e\): tinggi geometri lengan \(h_{\mathrm{lengan}} = (r - e)\cot\alpha = L\cos\alpha\), sedangkan tinggi efektif governor (dari titik potong perpanjangan lengan atas pada sumbu spindle ke bidang pusat bola) adalah \(h = r\cot\alpha\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar garis perpanjangan lengan atas hingga memotong sumbu vertikal spindle. (2) Ukur tinggi vertikal \(h\) dari titik potong tersebut ke bidang pusat bola. (3) Pastikan menggunakan \((r - e)\) bila engsel berada di sisi yang sama dari sumbu, atau \((r + e)\) bila menyilang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila panjang lengan \(L = 250\text{ mm}\), offset pivot \(e = 25\text{ mm}\), dan sudut \(\alpha = 30^\circ\), maka \(r = 25 + 250\sin 30^\circ = 150\text{ mm}\) dan tinggi efektifnya adalah \(h = \frac{150}{\tan 30^\circ} \approx 259{,}8\text{ mm}\) (bukan \(250\cos 30^\circ = 216{,}5\text{ mm}\)). Latihan: hitung putaran kerja \(N\) (rpm) governor Watt tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengaruh massa lengan atas/bawah di luar massa bola terbang dibahas singkat di catatan lanjutan 2.F (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Penting untuk membedakan konfigurasi lengan pada Bab 3 (Porter) dan Bab 4 (Proell).</p>
  <h4>Kesalahan umum</h4><p>Mengukur tinggi \(h\) langsung sebagai \(L\cos\alpha\) saat engsel atas memiliki offset terhadap sumbu poros.</p>
  </details>

  <details>
  <summary><h3>E. Langkah angkat peluncur pada perubahan dua putaran kerja</h3></summary>
  <p><strong>Catatan:</strong> Menghitung jarak vertikal angkat peluncur (\(s_{\mathrm{lift}}\)) ketika putaran berubah dari \(N_1\) ke \(N_2\) pada governor Watt berlengan sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung \(s_{\mathrm{lift}} = 2(h_1 - h_2)\) untuk lengan atas dan lengan bawah sama panjang yang bertemu di poros.</p>
  <h4>Poin bahasan</h4><ul><li>Simetri belah ketupat lengan atas dan bawah saat \(L_1 = L_2\)</li><li>Hubungan perpindahan peluncur terhadap pengurangan tinggi \(\Delta s = 2\Delta h\)</li><li>Verifikasi sudut batas minimum dan maksimum</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Langkah angkat peluncur (sleeve lift): \(s_{\mathrm{lift}} = 2(h_1 - h_2) = 2 \cdot 895 \left(\frac{1}{N_1^2} - \frac{1}{N_2^2}\right)\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(h_1 = 895/N_1^2\) dan \(h_2 = 895/N_2^2\). (2) Ambil selisih \(h_1 - h_2\). (3) Kalikan dengan 2 bila lengan atas dan bawah sama panjang dan simetris terhadap peluncur.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk governor Watt simetris yang berubah dari \(N_1 = 60\text{ rpm}\) ke \(N_2 = 64\text{ rpm}\): \(h_1 = 0{,}2486\text{ m}\), \(h_2 = 0{,}2185\text{ m}\), sehingga langkah angkat peluncur adalah \(s_{\mathrm{lift}} = 2(0{,}2486 - 0{,}2185) \approx 0{,}0602\text{ m} = 60{,}2\text{ mm}\). Latihan: tentukan langkah angkat peluncur bila \(N\) naik dari \(70\text{ rpm}\) ke \(75\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Untuk lengan atas dan bawah berbeda panjang (\(q \neq 1\)), gunakan faktor \((1 + q)\) seperti pada Bab 3 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perhitungan langkah katup pada Bab 10 (Effort &amp; Power).</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan \((h_1 - h_2)\) dengan faktor 2 pada mekanisme belah ketupat simetris.</p>
  </details>

  <details>
  <summary><h3>F. Batas asumsi model ideal Watt dan koreksi massa lengan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan dampak mengabaikan massa lengan serta gesekan pin pada akurasi prediksi putaran kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi mengapa putaran aktual governor Watt di laboratorium sedikit berbeda dari rumus \(895/N^2\).</p>
  <h4>Poin bahasan</h4><ul><li>Kontribusi momen massa lengan seragam terhadap pivot atas</li><li>Pengaruh gesekan pada selubung dan sendi engsel</li><li>Uji validitas model terhadap data eksperimen bangku uji</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Koreksi sederhana massa lengan homogen \(m_a\): massa efektif bola \(m_{\mathrm{ef}} \approx m + \frac{m_a}{2}\) (pendekatan momen) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan massa lengan terhadap massa bola terbang. (2) Bila \(m_a\) kurang dari \(5\%\) massa bola, abaikan massa lengan. (3) Bila signifikan, tambahkan momen berat dan sentrifugal lengan di persamaan keseimbangan pivot.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika massa bola \(m = 1{,}5\text{ kg}\) sementara lengan baja masif bermassa \(m_a = 0{,}8\text{ kg}\), model ideal dapat meleset lebih dari \(10\%\) pada putaran kerja terhitung. Latihan: sebutkan dua alasan fisik mengapa governor Watt di laboratorium biasanya menunjukkan selisih kecepatan naik versus kecepatan turun.</p>
  <h4>Batas Cakupan</h4><p>Integrasi penuh gaya sentrifugal lengan berbentuk tirus di luar cakupan buku ini (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mempersiapkan Bab 3 (Governor Porter) dan Bab 11 (Gesekan).</p>
  <h4>Kesalahan umum</h4><p>Menganggap rumus \(h = 895/N^2\) berlaku eksak meskipun lengan dibuat sangat berat dan berpelumas kering.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Governor Porter dengan beban mati tengah</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan rumus kecepatan governor Porter akibat penambahan beban sentral \(M\) di peluncur, termasuk kasus lengan tak sama (\(q = \tan\beta/\tan\alpha\)) dan koreksi gesekan peluncur.</p>

  <details>
  <summary><h3>A. Konstruksi beban mati tengah pada peluncur Porter</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan modifikasi Watt menjadi Porter dengan memasang beban sentral bermassa \(M\) pada sleeve untuk meningkatkan gaya pemulih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggambarkan susunan lengan atas, bola, lengan bawah, dan beban tengah \(M\) pada governor Porter.</p>
  <h4>Poin bahasan</h4><ul><li>Pemasangan beban mati \(M\) (biasanya jauh lebih besar dari \(m\))</li><li>Peningkatan tinggi efektif \(h\) sehingga governor mampu bekerja di putaran lebih tinggi</li><li>Pembagian gaya berat beban \(\frac{Mg}{2}\) ke tiap sisi simetris</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Massa bola terbang \(m\) (kg); massa beban tengah \(M\) (kg); sudut lengan atas \(\alpha\) dan lengan bawah \(\beta\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar setengah mekanisme simetris governor Porter. (2) Tempatkan berat \(mg\) di pusat bola dan setengah berat beban \(\frac{Mg}{2}\) di sambungan peluncur. (3) Gunakan keseimbangan gaya vertikal pada bola dan peluncur.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menambah beban mati \(M = 20\text{ kg}\) pada bola \(m = 2{,}5\text{ kg}\) (lengan sama panjang), faktor pengali \(\frac{m+M}{m} = 9\), sehingga pada tinggi \(h = 20\text{ cm}\) putaran kerja melonjak dari \(67\text{ rpm}\) (Watt) menjadi \(\sqrt{9} \times 67 \approx 201\text{ rpm}\)! Latihan: hitung perbandingan kecepatan Porter terhadap Watt bila \(M = 15\text{ kg}\) dan \(m = 5\text{ kg}\).</p>
  <h4>Batas Cakupan</h4><p>Posisi bola pada perpanjangan lengan bawah (Proell) dibahas terpisah pada Bab 4 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2.A–2.B. Dasar untuk Bab 3.B–3.E dan Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menghitung beban penuh \(Mg\) di setiap sisi bola alih-alih membaginya dua (\(\frac{Mg}{2}\)).</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rumus kecepatan Porter berlengan sama dan tak sama</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus umum \(N^2 = \frac{m + \frac{M}{2}(1+q)}{m} \cdot \frac{895}{h}\) lewat metode pusat sesaat (instantaneous center) maupun resolusi gaya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung putaran \(N\) governor Porter baik saat \(q = 1\) (lengan simetris) maupun \(q \neq 1\).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi rasio sudut \(q = \frac{\tan\beta}{\tan\alpha}\)</li><li>Penyederhanaan ke \(N^2 = \frac{m+M}{m} \cdot \frac{895}{h}\) saat \(\alpha = \beta\) (\(q = 1\))</li><li>Verifikasi dimensi kedua sisi persamaan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(N^2 = \frac{m + \frac{M}{2}(1+q)}{m} \cdot \frac{895}{h}\) dengan \(q = \frac{\tan\beta}{\tan\alpha}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(\tan\alpha\) dan \(\tan\beta\) dari geometri lengan atas dan bawah untuk memperoleh \(q\). (2) Substitusi \(m, M, q,\) dan tinggi \(h\) (meter). (3) Tarik akar kuadrat untuk memperoleh \(N\) dalam rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk governor Porter dengan \(m = 3\text{ kg}\), \(M = 18\text{ kg}\), \(q = 1\), dan tinggi \(h = 0{,}25\text{ m}\): \(N^2 = \frac{21}{3} \cdot \frac{895}{0{,}25} = 25060\), sehingga \(N \approx 158{,}3\text{ rpm}\). Latihan: hitung ulang nilai \(N\) jika \(\alpha = 30^\circ\) dan \(\beta = 40^\circ\) (\(q \neq 1\)).</p>
  <h4>Batas Cakupan</h4><p>Efek gaya inersia lengan penghubung diabaikan pada rumus keseimbangan tunak (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Lanjutan 3.A dan dipakai langsung pada analisis effort Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Menukar rasio menjadi \(q = \tan\alpha / \tan\beta\) ketika lengan bawah tidak bertemu sumbu di titik yang sama dengan lengan atas.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh gesekan peluncur terhadap putaran naik dan turun</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan gaya gesek peluncur \(f\) (N) ke dalam suku beban mati tengah sebagai \((Mg \pm f)\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung putaran maksimum (\(N_+\), sleeve mulai naik) dan minimum (\(N_-\), sleeve mulai turun) pada satu posisi jari-jari tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Saat sleeve akan naik, gesekan \(f\) bekerja ke bawah (menambah beban efektif menjadi \(Mg + f\))</li><li>Saat sleeve akan turun, gesekan \(f\) bekerja ke atas (mengurangi beban efektif menjadi \(Mg - f\))</li><li>Terbentuknya pita kecepatan mati (insensitiveness band)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(N^2 = \frac{mg + \frac{Mg \pm f}{2}(1+q)}{mg} \cdot \frac{895}{h}\) (Rattan, 2019; Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Konversi gesekan \(f\) ke satuan Newton (N) dan berat \(mg, Mg\) ke Newton. (2) Gunakan tanda \(+\) untuk putaran tertinggi saat peluncur tepat akan naik. (3) Gunakan tanda \(-\) untuk putaran terendah saat peluncur tepat akan turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Porter (\(m = 3\text{ kg}, M = 18\text{ kg}, q = 1, h = 0{,}25\text{ m}\)) dengan gesekan \(f = 19{,}62\text{ N}\) (setara \(2\text{ kgf}\)): \(N_+^2 = \frac{23}{3}\cdot\frac{895}{0{,}25} \implies N_+ \approx 165{,}7\text{ rpm}\), sedangkan \(N_-^2 = \frac{19}{3}\cdot\frac{895}{0{,}25} \implies N_- \approx 150{,}6\text{ rpm}\). Latihan: hitung lebar pita kecepatan mati \(N_+ - N_-\) bila gesekan meningkat dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Kajian lengkap pengaruh gesekan dan daerah mati terhadap kendali diperdalam pada Bab 11 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 3.B ke Bab 11 (Gesekan peluncur).</p>
  <h4>Kesalahan umum</h4><p>Salah memberi tanda negatif saat peluncur mulai naik atau lupa mengalikan massa dengan \(g = 9{,}81\text{ m/s}^2\) saat menambah gaya \(f\) dalam Newton.</p>
  </details>

  <details>
  <summary><h3>D. Rentang putaran kerja dan langkah angkat peluncur Porter</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan minimum-maksimum (\(N_1, N_2\)) antara batas radius \(r_1\) dan \(r_2\) lengkap dengan total gerak peluncur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menentukan rentang putaran kerja governor Porter dari panjang lengan dan sudut bukaan minimum-maksimum.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan geometri \(h_1, h_2\) terhadap \(r_1, r_2\)</li><li>Rumus langkah peluncur \(s_{\mathrm{lift}} = (h_1 - h_2)(1 + q)\)</li><li>Pengecekan batas mekanis pada sudut lengan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(s_{\mathrm{lift}} = (h_1 - h_2) + (h'_1 - h'_2)\) dengan \(h' = \sqrt{L_2^2 - (r-e_2)^2}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tinggi atas \(h\) dan tinggi bawah \(h'\) pada posisi \(r_1\) (minimum). (2) Ulangi pada posisi \(r_2\) (maksimum). (3) Jumlahkan perubahan kedua tinggi tersebut untuk memperoleh langkah angkat peluncur.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lengan atas dan bawah keduanya \(250\text{ mm}\) berengsel di sumbu, saat \(r_1 = 150\text{ mm}\) diperoleh \(h_1 = 200\text{ mm}\), dan saat \(r_2 = 200\text{ mm}\) diperoleh \(h_2 = 150\text{ mm}\). Maka langkah angkat peluncur adalah \(2(200 - 150) = 100\text{ mm}\). Latihan: hitung \(N_1\) dan \(N_2\) pada contoh ini bila \(m = 4\text{ kg}\) dan \(M = 20\text{ kg}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup dinamika percepatan massa beban tengah \(M\) saat berpindah cepat (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan perbandingan langsung dengan governor Proell pada Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menghitung \(r\) memakai sudut yang tertukar dengan sumbu horizontal alih-alih sumbu vertikal spindle.</p>
  </details>

  <details>
  <summary><h3>E. Kelebihan dan keterbatasan governor Porter</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kinerja governor Porter dibanding Watt untuk aplikasi mesin uap dan generator stasioner kecepatan menengah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih Porter dibanding Watt berdasarkan rentang kecepatan, kepekaan, dan keterbatasan ukuran ruang.</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan: daya/effort jauh lebih besar dari Watt untuk ukuran kompak</li><li>Keterbatasan: massa beban \(M\) harus sangat besar pada kecepatan tinggi</li><li>Masalah inersia beban \(M\) yang menghambat respons cepat</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan effort relatif: \(\frac{E_{\mathrm{Porter}}}{E_{\mathrm{Watt}}} \approx \frac{m + M}{m}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa putaran kerja target (Porter praktis pada \(\approx 100\text{–}300\text{ rpm}\)). (2) Periksa massa beban mati yang diperlukan dan ruang pemasangan vertikal. (3) Bila putaran tinggi atau arah pemasangan bukan vertikal, beralih ke Hartnell (Bab 5).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai putaran \(600\text{ rpm}\) dengan \(h = 0{,}20\text{ m}\) dan \(m = 2\text{ kg}\), governor Porter memerlukan beban tengah \(M \approx 159\text{ kg}\) — tidak praktis dibanding governor pegas Hartnell! Latihan: hitung beban tengah \(M\) yang diperlukan governor Porter agar bekerja di \(N = 400\text{ rpm}\) dengan \(m = 2\text{ kg}\) dan \(h = 0{,}25\text{ m}\).</p>
  <h4>Batas Cakupan</h4><p>Keputusan pemilihan penuh dibandingkan tiga governor lainnya dirangkum pada Bab 14 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan memotivasi geometri Proell (Bab 4) dan pegas Hartnell (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penggunaan governor Porter pada mesin otomotif modern berputaran ribuan rpm.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Governor Proell dengan bola pada perpanjangan lengan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah governor Proell—modifikasi dari Porter yang menaruh bola terbang di perpanjangan kaku lengan bawah—untuk memperoleh putaran kerja lebih rendah dan sensitivitas tinggi.</p>

  <details>
  <summary><h3>A. Geometri khas lengan bengkok/perpanjangan Proell</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan susunan fisik bola terbang \(B\) yang dipasang pada ujung perpanjangan kaku lengan bawah \(GC\) melewati sendi \(C\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan titik sendi penghubung \(C\), titik bola \(B\), dan pusat sesaat \(I\) pada governor Proell.</p>
  <h4>Poin bahasan</h4><ul><li>Lengan atas \(AF\) berengsel ke lengan bawah \(FC\) di titik \(C\)</li><li>Perpanjangan lengan \(CB\) yang membawa bola terbang \(B\) di atas titik \(C\)</li><li>Pemisahan antara lengan gaya berat/beban (\(CM\)) dan lengan gaya sentrifugal (\(BM\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Jarak vertikal \(BM\) (dari pusat bola \(B\) ke garis horizontal melalui pusat sesaat \(I\)) dan jarak vertikal \(FM\) (dari sendi \(C\) yang ditarik beban tengah ke garis acuan horizontal yang sama melalui \(I\)); tinggi efektif \(h\) diukur ke titik potong perpanjangan lengan atas pada sumbu (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar lengan atas \(PF\), sendi \(C\), dan lengan bawah kaku \(DCB\) yang lurus atau menyudut. (2) Tarik garis horizontal dari bola \(B\) ke perpanjangan sumbu dan garis vertikal dari \(C\) ke titik \(M\). (3) Identifikasi pusat sesaat \(I\) perpotongan garis \(PC\) dan garis horizontal melalui engsel bawah \(D\).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menempatkan bola di atas \(C\) sejauh \(BC\), jarak lengan momen \(BM\) bertambah dibanding \(CM\), sehingga untuk gaya sentrifugal lebih kecil pun momennya tetap mampu mengangkat beban tengah \(M\). Latihan: gambarkan skema satu sisi governor Proell dan beri label titik \(P, C, D, B, I,\) dan \(M\).</p>
  <h4>Batas Cakupan</h4><p>Variasi posisi bola menyudut terhadap garis \(DC\) diuraikan lewat keseimbangan momen penuh di 4.B (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3.A–3.B. Berlanjut ke rumus kesetimbangan di 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bola terbang berada tepat pada sendi engsel \(C\) seperti pada governor Porter.</p>
  </details>

  <details>
  <summary><h3>B. Penurunan rumus kecepatan Proell lewat metode momen pusat sesaat</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kesetimbangan governor Proell menggunakan pusat sesaat \(I\) untuk menghindari perhitungan tegangan batang internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung putaran kerja \(N\) governor Proell menggunakan rumus \(N^2 = \frac{FM}{BM} \cdot \frac{mg + \frac{Mg \pm f}{2}(1+q)}{mg} \cdot \frac{895}{h}\).</p>
  <h4>Poin bahasan</h4><ul><li>Momen gaya sentrifugal \(F_c \cdot BM\) terhadap titik pusat sesaat \(I\)</li><li>Momen berat bola \(mg \cdot IM\) dan beban tengah \(\frac{Mg}{2} \cdot ID\)</li><li>Rasio reduksi kecepatan \(\sqrt{FM / BM}\) dibandingkan Porter</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(N^2 = \frac{FM}{BM} \cdot \frac{mg + \frac{Mg \pm f}{2}(1+q)}{mg} \cdot \frac{895}{h}\) (Rattan, 2019; Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tinggi \(h\) serta panjang proyeksi \(FM\) (sendi ke garis kerja \(I\)) dan \(BM\) (bola ke garis horizontal melalui \(I\)). (2) Hitung suku Porter standar \(\frac{mg + (Mg/2)(1+q)}{mg} \cdot \frac{895}{h}\). (3) Kalikan dengan rasio \(\frac{FM}{BM}\) lalu tarik akar kuadrat.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika governor Proell memiliki \(m = 4\text{ kg}\), \(M = 20\text{ kg}\), \(q = 1\), \(h = 0{,}25\text{ m}\), \(FM = 0{,}20\text{ m}\), dan \(BM = 0{,}28\text{ m}\), maka \(\frac{FM}{BM} = \frac{5}{7}\). Dibanding Porter identik (\(N_{\mathrm{Porter}} \approx 146{,}6\text{ rpm}\)), putaran Proell turun menjadi \(N_{\mathrm{Proell}} = 146{,}6 \sqrt{5/7} \approx 123{,}9\text{ rpm}\). Latihan: hitung \(N\) bila \(BM\) diperpanjang menjadi \(0{,}32\text{ m}\).</p>
  <h4>Batas Cakupan</h4><p>Rumus berlaku pada bentuk perpanjangan vertikal lurus atau sudut umum selama proyeksi \(BM\) dan \(FM\) diukur tegak lurus gaya (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Perbandingan langsung terhadap rumus Porter pada Bab 3.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai rasio terbalik \(\frac{BM}{FM}\) sehingga mendapat putaran Proell lebih <em>tinggi</em> dari Porter.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa massa bola Proell lebih ringan dibanding Porter</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis keuntungan efisiensi massa dari perpanjangan lengan \(BC\) pada putaran kerja yang sama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung pengurangan massa bola yang diizinkan oleh faktor lengan \(\frac{BM}{FM} &gt; 1\).</p>
  <h4>Poin bahasan</h4><ul><li>Rasio massa bola Proell terhadap Porter pada \(N, M, h\) tetap</li><li>Penghematan dimensi dan gaya bantalan</li><li>Dampak gesekan peluncur yang juga ikut mengecil secara relatif</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio torsi momen: \(F_c \cdot BM = F_{c,\mathrm{Porter}} \cdot FM \implies m_{\mathrm{Proell}} \approx m_{\mathrm{Porter}} \cdot \frac{FM}{BM}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan putaran kerja \(N\) dan tinggi \(h\) yang sama untuk kedua governor. (2) Bandingkan lengan gaya sentrifugal \(BM\) terhadap \(FM\). (3) Hitung gaya sentrifugal yang lebih kecil dan verifikasi kecukupan daya gerak peluncur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(FM = 0{,}20\text{ m}\) dan \(BM = 0{,}30\text{ m}\), governor Proell dengan massa bola \(m = 2{,}0\text{ kg}\) menghasilkan momen angkat yang setara dengan governor Porter bermassa bola \(3{,}0\text{ kg}\) pada kecepatan putar dan beban tengah sama (menghemat \(33\%\) massa bola). Latihan: hitung massa bola yang cukup pada Proell jika \(FM/BM = 0{,}65\) dibanding Porter bermassa bola \(4\text{ kg}\).</p>
  <h4>Batas Cakupan</h4><p>Analisis kekuatan lentur batang perpanjangan \(CB\) berada di rumpun Kekuatan Material (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Memperkuat 4.B dan menyiapkan perbandingan terhadap Hartnell di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa pengurangan massa bola pada Proell otomatis menaikkan kekakuan pegas (Proell tidak memakai pegas utama).</p>
  </details>

  <details>
  <summary><h3>D. Kepekaan (sensitiveness) governor Proell terhadap perubahan sudut</h3></summary>
  <p><strong>Catatan:</strong> Menelaah pengaruh perubahan sudut \(\alpha\) dan kemiringan lengan perpanjangan \(CB\) terhadap perubahan kecepatan \(N\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa governor Proell dapat dibuat sangat peka (bahkan mendekati isokronis) dibanding Porter.</p>
  <h4>Poin bahasan</h4><ul><li>Perubahan cepat rasio \(FM/BM\) seiring terangkatnya lengan</li><li>Kesesuaian Proell untuk rentang kecepatan mesin menengah-rendah yang sempit</li><li>Risiko mendekati daerah tidak stabil jika perpanjangan \(BC\) terlalu panjang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Selisih putaran kerja \(\Delta N = N_2 - N_1\) untuk langkah angkat peluncur tertentu \(s_{\mathrm{lift}}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tinggi \(h\), radius \(r\), serta jarak \(FM, BM\) pada posisi terendah (1). (2) Hitung ulang semua besaran pada posisi tertinggi (2). (3) Hitung \(N_1, N_2\) dan bandingkan persentase perubahan \(\frac{N_2 - N_1}{N_{\mathrm{mean}}}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika lengan bawah Proell yang membawa bola agak miring ke dalam berputar keluar saat kecepatan naik, nilai \(BM\) membesar lebih cepat daripada \(FM\), sehingga \(N_2\) hanya naik sedikit dibanding \(N_1\) — menghasilkan sensitivitas tinggi. Latihan: bila suatu governor Proell bekerja pada \(N_1 = 120\text{ rpm}\) dan \(N_2 = 126\text{ rpm}\), hitung persentase rentang kecepatannya.</p>
  <h4>Batas Cakupan</h4><p>Definisi formal sensitiveness dan kestabilan dibahas menyeluruh di Bab 7 dan Bab 8 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan intuisi langsung sebelum masuk ke Bab 7 (Sensitiveness) dan Bab 9 (Isochronism).</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan jarak \(FM/BM\) selalu konstan ketika peluncur bergerak naik.</p>
  </details>

  <details>
  <summary><h3>E. Contoh evaluasi desain governor Proell untuk mesin stasioner</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi satu kasus numerik lengkap governor Proell lengkap dengan verifikasi satuan, batas gerak, dan efek gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjalankan alur perhitungan lengkap desain dasar Proell dari dimensi lengan hingga \(N_{\min}, N_{\max}\).</p>
  <h4>Poin bahasan</h4><ul><li>Penentuan \(r_1, r_2, h_1, h_2, FM, BM\) dari panjang batang</li><li>Evaluasi tanpa gesekan dan dengan gesekan peluncur</li><li>Cek kewajaran terhadap putaran kerja mesin uap/diesel stasioner</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dimensi lengan atas \(L_1\), bawah \(L_2\), perpanjangan \(L_3\), sudut \(\alpha, \beta\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Verifikasi segitiga posisi terendah dan tertinggi untuk mendapatkan \(h_1, h_2\). (2) Hitung \(FM\) dan \(BM\) pada kedua posisi. (3) Masukkan gesekan \(\pm f\) bila diberikan, lalu catat selisih \(N_{\max} - N_{\min}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan \(L_1 = L_2 = 300\text{ mm}\), \(L_3 = 100\text{ mm}\) vertikal, \(m = 4\text{ kg}\), \(M = 24\text{ kg}\), pada \(r_1 = 180\text{ mm}\) diperoleh \(h_1 = 240\text{ mm}\), \(FM_1 = 240\text{ mm}\), \(BM_1 = 340\text{ mm}\) sehingga \(N_1 \approx 135{,}7\text{ rpm}\). Latihan: hitung ulang \(N_2\) pada \(r_2 = 240\text{ mm}\) (\(h_2 = 180\text{ mm}\)) dengan anggapan perpanjangan \(100\text{ mm}\) tetap vertikal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan dinamika pegas bantu pada Proell (di luar cakupan) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan mengantar ke governor berpegas Hartnell di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Lupa memperbarui nilai \(FM = h\) ketika bola bergerak dari posisi terendah ke tertinggi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Governor berpegas Hartnell dan tuas bell-crank</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah governor berbeban pegas Hartnell: keseimbangan momen tuas bell-crank, perhitungan gaya dan kekakuan pegas (\(s\)), koreksi oblikuitas, serta keunggulan operasi di segala posisi.</p>

  <details>
  <summary><h3>A. Arsitektur tuas bell-crank dan pegas tekan sentral</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan susunan dua tuas siku (bell-crank) yang memutar gaya sentrifugal bola menjadi gaya tekan vertikal pada pegas koil sentral.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lengan vertikal bola \(a\), lengan horizontal peluncur \(b\), dan jalur beban pegas pada governor Hartnell.</p>
  <h4>Poin bahasan</h4><ul><li>Tuas bell-crank berengsel di rangka putar (pivot frame)</li><li>Bola terbang di ujung lengan atas \(a\), roller peluncur di ujung lengan bawah \(b\)</li><li>Mur pengatur kompresi awal (initial compression nut) pada pegas</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lengan bola \(a\) (m); lengan peluncur \(b\) (m); gaya pegas \(S\) (N); kekakuan pegas \(s\) (N/m) (Rattan, 2019; Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambar satu tuas bell-crank dengan titik pivot \(O\). (2) Tempatkan \(F_c\) keluar dan \(mg\) ke bawah pada bola di ujung lengan \(a\). (3) Tempatkan gaya reaksi setengah beban peluncur \(\frac{Mg + S}{2}\) ke bawah di ujung lengan \(b\).</p>
  <h4>Contoh &amp; latihan</h4><p>Karena pegas menekan peluncur dengan gaya ratusan hingga ribuan Newton, governor Hartnell dapat dipasang vertikal, miring, maupun horizontal dengan pengaruh gravitasi yang relatif kecil. Latihan: bila rasio lengan \(a/b = 1{,}5\), hitung gaya dorong vertikal pada peluncur saat satu bola menghasilkan \(F_c = 120\text{ N}\) (abaikan gravitasi).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan geser kawat pegas heliks dan indeks pegas berada di rumpun Elemen Mesin (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.C dan 3.E. Dasar utama untuk 5.B–5.F dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Lupa bahwa peluncur menerima gaya tekan dari <em>dua</em> tuas bell-crank sekaligus (sehingga \(S + Mg = 2 F_{\mathrm{roller}}\)).</p>
  </details>

  <details>
  <summary><h3>B. Penurunan gaya pegas S1, S2 dan kekakuan pegas s</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan kesetimbangan momen terhadap pivot bell-crank untuk memperoleh gaya pegas minimum \(S_1\), maksimum \(S_2\), dan kekakuan \(s\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung \(S_1, S_2\), langkah angkat peluncur \(h\), serta kekakuan pegas \(s\) pada governor Hartnell.</p>
  <h4>Poin bahasan</h4><ul><li>Keseimbangan tanpa oblikuitas: \(S + Mg = 2 \frac{a}{b} F_c\)</li><li>Hubungan langkah peluncur: \(h = \frac{b}{a}(r_2 - r_1)\)</li><li>Rumus kekakuan pegas \(s = \frac{S_2 - S_1}{h} = 2\left(\frac{a}{b}\right)^2 \frac{F_{c2} - F_{c1}}{r_2 - r_1}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(s = \frac{S_2 - S_1}{h}\); \(h = \frac{b}{a}(r_2 - r_1)\); \(F_c = m\omega^2 r\) (Khurmi &amp; Gupta, 2005; Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(F_{c1} = m\omega_1^2 r_1\) dan \(F_{c2} = m\omega_2^2 r_2\) memakai \(\omega\) dalam \(\text{rad/s}\). (2) Hitung \(S_1 = 2\frac{a}{b}F_{c1} - Mg\) dan \(S_2 = 2\frac{a}{b}F_{c2} - Mg\). (3) Hitung langkah \(h = \frac{b}{a}(r_2 - r_1)\), lalu bagi \(s = \frac{S_2 - S_1}{h}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Hartnell dengan \(m = 2\text{ kg}\), \(M = 0\), \(a = 0{,}12\text{ m}\), \(b = 0{,}08\text{ m}\), \(r_1 = 0{,}09\text{ m}\) (\(N_1 = 300\text{ rpm}, \omega_1 = 31{,}42\)), \(r_2 = 0{,}13\text{ m}\) (\(N_2 = 330\text{ rpm}, \omega_2 = 34{,}56\)): \(F_{c1} \approx 177{,}65\text{ N}\), \(F_{c2} \approx 310{,}50\text{ N}\), \(S_1 \approx 532{,}96\text{ N}\), \(S_2 \approx 931{,}49\text{ N}\), \(h = 0{,}0267\text{ m}\), sehingga \(s \approx 14{,}95\text{ kN/m}\) (\(14{,}95\text{ N/mm}\)). Latihan: hitung kembali \(S_1, S_2,\) dan \(s\) bila ditambahkan massa peluncur \(M = 5\text{ kg}\).</p>
  <h4>Batas Cakupan</h4><p>Koreksi efek sudut kemiringan lengan (obliquity) dibahas pada subbab 5.C (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Inti teknis Bab 5; menjadi dasar langsung bagi Bab 9 (isochronism Hartnell) dan Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan \(h = r_2 - r_1\) langsung tanpa mengalikan rasio lengan \(\frac{b}{a}\) pada langkah peluncur.</p>
  </details>

  <details>
  <summary><h3>C. Koreksi oblikuitas lengan pada posisi ekstrem</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan sudut miring lengan vertikal \(a\) dan pengaruh gaya berat bola \(mg\) saat lengan menyimpang dari garis tegak lurus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung momen tambahan \(mg \cdot x_1\) dan panjang proyeksi \(a_1, b_1\) saat tuas berputar membentuk sudut \(\theta\).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi proyeksi lengan pada posisi terendah (\(r_1 &lt; r_0\)) dan tertinggi (\(r_2 &gt; r_0\))</li><li>Persamaan momen: \(\frac{S_1 + Mg}{2} b_1 = F_{c1} a_1 - mg x_1\) (bila bola ke dalam)</li><li>Tanda \(+\) untuk \(mg x_2\) ketika bola menyimpang keluar dari titik pivot</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Momen oblikuitas: \(\frac{S_i + Mg}{2} b_i = F_{ci} a_i \mp mg x_i\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tinggi miring \(a_i = \sqrt{a^2 - (r_i - r_0)^2}\) dan \(x_i = |r_i - r_0|\). (2) Gunakan tanda \(-\) untuk posisi minimum (\(r_1 &lt; r_0\)) dan tanda \(+\) untuk posisi maksimum (\(r_2 &gt; r_0\)). (3) Selesaikan \(S_1, S_2\) dan bandingkan persentase selisih terhadap perhitungan tanpa oblikuitas.</p>
  <h4>Contoh &amp; latihan</h4><p>Ketika \(a = 120\text{ mm}\) dan bola menyimpang \(20\text{ mm}\) ke dalam dari posisi tegak lurus, \(a_1 = \sqrt{120^2 - 20^2} \approx 118{,}3\text{ mm}\) dan muncul momen bantu gravitasi \(-mg(0{,}02)\) yang sedikit mengurangi \(S_1\). Latihan: jelaskan mengapa mengabaikan oblikuitas biasanya cukup akurat bila sudut miring tuas kurang dari \(10^\circ\).</p>
  <h4>Batas Cakupan</h4><p>Analisis dinamika lentur tuas bell-crank tidak dibahas dalam cakupan ini (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Memperluas ketelitian model ideal 5.B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan momen berat \(mg x\) dengan tanda sama baik pada posisi minimum maupun posisi maksimum.</p>
  </details>

  <details>
  <summary><h3>D. Kompresi awal pegas dan penyetelan kecepatan kerja</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fungsi mur kompresi awal (initial compression) yang mengendalikan titik mula angkat peluncur dan rentang putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kompresi awal \(c_0 = S_1 / s\) serta memprediksi dampak pengencangan mur terhadap putaran kerja \(N_1, N_2\).</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan \(S_1 = s \cdot c_0\) dan panjang bebas pegas \(L_0 = L_1 + c_0\)</li><li>Efek menambah kompresi awal: menggeser naik \(N_1\) dan membuat governor lebih stabil</li><li>Batas penyetelan agar pegas tidak mengunci rapat (coil bind)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kompresi awal \(c_0 = \frac{S_1}{s}\) (m); gaya di posisi tengah \(S_{\mathrm{mid}} = \frac{S_1 + S_2}{2}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya pegas minimum \(S_1\) dari 5.B. (2) Bagi \(S_1\) dengan kekakuan pegas \(s\) untuk memperoleh kompresi awal \(c_0\). (3) Pastikan total kompresi \(c_0 + h\) masih di bawah kapasitas tekan maksimum pegas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 5.B (\(S_1 = 532{,}96\text{ N}, s = 14945\text{ N/m}\)), kompresi awal pegasnya adalah \(c_0 \approx 0{,}0357\text{ m} = 35{,}7\text{ mm}\), sedangkan total kompresi pada posisi maksimum adalah \(35{,}7 + 26{,}7 = 62{,}3\text{ mm}\). Latihan: jika mur kompresi awal dikencangkan tambahan \(5\text{ mm}\) lagi, hitung gaya \(S_1\) baru dan taksir apakah \(N_1\) naik atau turun.</p>
  <h4>Batas Cakupan</h4><p>Pemilihan diameter kawat dan jumlah lilitan pegas dihitung di cabang Elemen Mesin (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Kunci langsung untuk memahami pengaturan kecepatan dan kondisi isokronisme Hartnell di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengira kompresi awal \(c_0\) adalah nol ketika peluncur berada di posisi paling bawah.</p>
  </details>

  <details>
  <summary><h3>E. Contoh perhitungan putaran pada posisi tengah (mid-position)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan ekuilibrium pada posisi tengah \(r_{\mathrm{mid}} = \frac{r_1 + r_2}{2}\) dan membandingkannya dengan rata-rata \(N_1, N_2\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung \(N_{\mathrm{mid}}\) dan melihat sifat non-linier ringan dari kurva \(F_c\) terhadap \(r\).</p>
  <h4>Poin bahasan</h4><ul><li>Jari-jari tengah \(r_{\mathrm{mid}} = \frac{r_1 + r_2}{2}\)</li><li>Gaya pegas linier \(S_{\mathrm{mid}} = \frac{S_1 + S_2}{2}\)</li><li>Pembandingan \(N_{\mathrm{mid}}\) terhadap \(\frac{N_1 + N_2}{2}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(F_{c,\mathrm{mid}} = \frac{b}{2a}(S_{\mathrm{mid}} + Mg) = m\omega_{\mathrm{mid}}^2 r_{\mathrm{mid}}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(r_{\mathrm{mid}}\) dan \(S_{\mathrm{mid}}\). (2) Selesaikan \(F_{c,\mathrm{mid}}\) dari keseimbangan lengan. (3) Cari \(\omega_{\mathrm{mid}} = \sqrt{F_{c,\mathrm{mid}}/(m r_{\mathrm{mid}})}\) dan ubah ke rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 5.B (\(r_{\mathrm{mid}} = 0{,}11\text{ m}, S_{\mathrm{mid}} = 732{,}23\text{ N}\)), \(F_{c,\mathrm{mid}} = 244{,}08\text{ N}\), sehingga \(\omega_{\mathrm{mid}} = \sqrt{244{,}08 / (2 \times 0{,}11)} \approx 33{,}31\text{ rad/s} \approx 318{,}1\text{ rpm}\) (sedikit di atas rata-rata aritmetika \(315\text{ rpm}\)). Latihan: hitung posisi \(N\) ketika bola berada tepat di seperempat langkah dari \(r_1\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kurva karakteristik gaya non-linier dari pegas konis (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung 5.B ke kurva kontrol Bab 6 dan pengujian stabilitas Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan putaran di tengah langkah peluncur selalu persis sama dengan \(\frac{N_1 + N_2}{2}\).</p>
  </details>

  <details>
  <summary><h3>F. Keunggulan operasional dan batas penggunaan governor Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan performa kecepatan tinggi, kekompakan, dan fleksibilitas orientasi Hartnell terhadap Watt, Porter, dan Proell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menilai kapan governor Hartnell menjadi pilihan mekanis terbaik dan kapan harus beralih ke sistem kontrol elektronik.</p>
  <h4>Poin bahasan</h4><ul><li>Kemampuan bekerja di ratusan hingga ribuan rpm dengan ukuran ringkas</li><li>Kebebasan orientasi pemasangan (vertikal, miring, horizontal)</li><li>Kebutuhan penyesuaian pegas terhadap kelelahan elastis jangka panjang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang aplikasi praktis governor pegas Hartnell dibanding gravitasi (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa kecepatan kerja mesin target dan ketersediaan ruang. (2) Bila \(N &gt; 300\text{ rpm}\) atau poros mesin berguncang/bergerak (kendaraan), utamakan tipe pegas. (3) Periksa kebutuhan presisi; bila butuh regulasi di bawah \(0{,}5\%\), pertimbangkan kendali elektronik (di luar buku ini).</p>
  <h4>Contoh &amp; latihan</h4><p>Governor Hartnell jauh lebih ringkas dan tahan guncangan dibanding Porter untuk mesin diesel genset bergerak. Latihan: sebutkan dua kelemahan pemakaian jangka panjang pada governor berpegas dibanding governor beban mati.</p>
  <h4>Batas Cakupan</h4><p>Pengantar hubungan ke sistem elektronik diulas khusus di Bab 13 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menutup kelompok pengenalan 4 governor utama (Bab 2–5) sebelum analisis sifat bersama di Bab 6–11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penurunan kekakuan pegas akibat panas atau korosi selama masa pakai mesin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Ketinggian governor dan hubungan posisi peluncur dengan putaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara grafis dan analitis kurva \(h\) terhadap \(N\), hubungan radius terhadap kecepatan, serta cara membaca daerah kerja governor dari kurva gaya pengendali.</p>

  <details>
  <summary><h3>A. Kurva hiperbolik tinggi governor terhadap putaran</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis hubungan berbanding terbalik kuadrat \(h \propto 1/N^2\) pada governor gravitasi dan pengaruh rasio beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memplot dan menafsirkan kurva \(h(N)\) untuk membandingkan Watt dan Porter pada skala yang sama.</p>
  <h4>Poin bahasan</h4><ul><li>Bentuk kurva asimtotik terhadap sumbu \(h\) dan sumbu \(N\)</li><li>Kemiringan curam pada putaran rendah vs. landai pada putaran tinggi</li><li>Pergeseran kurva ke kanan ketika beban mati \(M\) ditambah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(h(N) = \frac{C}{N^2}\), dengan \(C = 895\) (Watt) dan \(C = 895\frac{m+M}{m}\) (Porter simetris) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung konstanta \(C\) dari massa bola dan beban tengah. (2) Evaluasi \(h(N)\) pada minimal 5 titik putaran. (3) Plot kurva untuk melihat rentang \(N\) yang memberi perubahan \(\Delta h\) cukup besar.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Porter (\(m = 3\text{ kg}, M = 15\text{ kg}\)), \(C = 895 \times 6 = 5370\). Pada \(N = 150\text{ rpm}\), \(h \approx 238{,}7\text{ mm}\); pada \(N = 200\text{ rpm}\), \(h \approx 134{,}3\text{ mm}\) (\(\Delta h = 104{,}4\text{ mm}\)). Latihan: bandingkan penurunan tinggi pada rentang \(150\text{–}200\text{ rpm}\) tersebut dengan governor Watt murni.</p>
  <h4>Batas Cakupan</h4><p>Grafik tidak memuat faktor redaman gesekan fluida (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2.B dan 3.B. Dasar analisis kurva gaya pengendali pada 6.C.</p>
  <h4>Kesalahan umum</h4><p>Menggambar hubungan \(h\) dan \(N\) sebagai garis lurus menurun alih-alih kurva lengkung \(1/N^2\).</p>
  </details>

  <details>
  <summary><h3>B. Hubungan posisi peluncur dengan sudut bukaan katup</h3></summary>
  <p><strong>Catatan:</strong> Memetakan posisi linear peluncur \(s\) (mm) ke persentase bukaan katup uap atau rak bahan bakar mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung posisi bukaan katup antara \(0\%\) (beban penuh) hingga \(100\%\) tertutup (beban nol) dari posisi peluncur.</p>
  <h4>Poin bahasan</h4><ul><li>Kalibrasi tuas penghubung: rasio lengan \(L_v / L_s\)</li><li>Hubungan linear sederhana antara langkah peluncur \(s\) dan bukaan katup</li><li>Dead zone di kedua ujung langkah akibat celah pin</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran katup \(y_{\mathrm{katup}} = \frac{L_v}{L_s} s_{\mathrm{sleeve}}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan posisi \(s = 0\) sebagai kondisi beban penuh (katup terbuka penuh). (2) Tetapkan \(s = s_{\max}\) sebagai kondisi beban nol (katup hampir tertutup/idle). (3) Gunakan perbandingan rasio tuas untuk menghitung bukaan pada posisi tengah.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika langkah peluncur total \(40\text{ mm}\) memutar katup dari terbuka penuh (\(0\text{ mm}\)) ke tertutup (\(40\text{ mm}\)) dengan rasio tuas \(1{,}5\), maka perpindahan maksimum batang katup adalah \(60\text{ mm}\). Pada posisi \(s = 10\text{ mm}\), katup tertutup \(25\%\) (masih terbuka \(75\%\)). Latihan: hitung rasio tuas yang dibutuhkan bila langkah peluncur \(25\text{ mm}\) harus menggerakkan rak bahan bakar sepanjang \(40\text{ mm}\).</p>
  <h4>Batas Cakupan</h4><p>Hubungan non-linier antara bukaan katup dan laju aliran uap/bahan bakar dibahas di Termofluida (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan geometri governor ke mekanisme katup pada Bab 10 dan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah bebas (backlash) tuas yang membuat katup terlambat merespons perubahan kecil peluncur.</p>
  </details>

  <details>
  <summary><h3>C. Kurva gaya pengendali (controlling force diagram)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan diagram \(F_c\) terhadap radius \(r\) sebagai alat universal untuk menganalisis seluruh jenis governor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggambar garis gaya pengendali \(F_c(r)\) untuk governor pegas dan membandingkannya dengan garis \(m\omega^2 r\).</p>
  <h4>Poin bahasan</h4><ul><li>Definisi gaya pengendali \(F\): gaya ke dalam yang menahan bola di radius \(r\)</li><li>Persamaan garis lurus \(F = ar + b\) pada governor pegas ideal</li><li>Syarat keseimbangan: titik potong garis \(F(r)\) dengan sinar \(F_c = m\omega^2 r\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya pengendali \(F(r) = ar + b\); keseimbangan terjadi saat \(F(r) = m\omega^2 r\) (Khurmi &amp; Gupta, 2005; Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Plot titik \((r_1, F_{c1})\) dan \((r_2, F_{c2})\) pada sumbu \((r, F)\). (2) Tarik garis lurus yang mewakili karakteristik pegas/gaya pengendali. (3) Tarik sinar putus-putus dari titik asal \((0,0)\) dengan kemiringan \(m\omega^2\); titik potongnya menunjukkan posisi stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Hartnell 5.B, garis \(F(r)\) menghubungkan \((0{,}09, 177{,}65)\) ke \((0{,}13, 310{,}50)\) dengan kemiringan \(a \approx 3321\text{ N/m}\) dan intersep \(b \approx -121{,}25\text{ N}\) (negatif!). Latihan: tentukan nilai intersep \(b\) agar governor tersebut tepat isokronis (melalui titik asal).</p>
  <h4>Batas Cakupan</h4><p>Uji kestabilan formal berdasarkan tanda intersep \(b\) dikupas tuntas pada Bab 8 dan Bab 9 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Alat analisis grafis utama bagi Bab 7, 8, dan 9.</p>
  <h4>Kesalahan umum</h4><p>Menggambar garis gaya pengendali mulai dari titik \((0,0)\) tanpa menghitung intersep \(b\) terlebih dulu.</p>
  </details>

  <details>
  <summary><h3>D. Membaca rentang operasi stabil dari diagram F–r</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kriteria visual kemiringan garis gaya pengendali terhadap sinar konstan kecepatan pada titik potong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan titik keseimbangan stabil, netral (isokronis), dan tak stabil hanya dari melihat grafik \(F\text{–}r\).</p>
  <h4>Poin bahasan</h4><ul><li>Syarat stabil: \(\frac{dF}{dr} &gt; \frac{F}{r}\) (intersep \(b &lt; 0\))</li><li>Syarat isokronis: \(\frac{dF}{dr} = \frac{F}{r}\) (intersep \(b = 0\))</li><li>Syarat tak stabil: \(\frac{dF}{dr} &lt; \frac{F}{r}\) (intersep \(b &gt; 0\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kestabilan kurva linier \(F = ar + b\): stabil jika \(b &lt; 0\), isokronis jika \(b = 0\), tak stabil jika \(b &gt; 0\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Perpanjang garis \(F(r)\) ke kiri hingga memotong sumbu vertikal \(F\) (saat \(r = 0\)). (2) Periksa tanda titik potong \(b\). (3) Pastikan pada kecepatan meningkat, radius keseimbangan \(r\) bergeser keluar secara mulus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh 6.C (\(b = -121{,}25\text{ N} &lt; 0\)), bila bola terdorong sedikit ke luar pada \(\omega\) tetap, gaya pengendali \(F\) tumbuh <em>lebih cepat</em> dari gaya sentrifugal \(m\omega^2 r\), sehingga bola ditarik kembali ke posisi semula — governor <strong>stabil</strong>! Latihan: uji apakah garis \(F(r) = 2000r + 50\) bersifat stabil atau tidak stabil.</p>
  <h4>Batas Cakupan</h4><p>Untuk governor kurva non-linier (gravitasi), gunakan turunan lokal \(\frac{dF}{dr} &gt; \frac{F}{r}\) (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi fondasi langsung bagi Bab 8 (Kestabilan) dan Bab 9 (Isochronism).</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa kemiringan positif \(a &gt; 0\) saja sudah menjamin kestabilan governor.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pengaruh rasio lengan terhadap kurva posisi</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi bagaimana mengubah rasio lengan \(a/b\) menggeser kurva langkah peluncur dan sensitivitas kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi perubahan langkah peluncur \(h\) dan kekakuan ekuivalen saat rasio lengan diubah.</p>
  <h4>Poin bahasan</h4><ul><li>Penskalaan langkah: memperkecil \(b/a\) memperpendek langkah peluncur</li><li>Penskalaan gaya pegas: memperbesar \(a/b\) memperbesar gaya tekan pegas</li><li>Keseimbangan desain antara kekompakan dan daya gerak katup</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kekakuan ekuivalen pada bola: \(k_{\mathrm{bola}} = \frac{1}{2}\left(\frac{b}{a}\right)^2 s\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan kekakuan pegas \(s\) dan massa bola \(m\). (2) Hitung langkah peluncur \(h = \frac{b}{a}(r_2 - r_1)\). (3) Bandingkan dua pilihan rasio \(a/b\) untuk menemukan kompromi terbaik antara gerak katup dan beban pegas.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika rasio \(a/b\) digandakan dari \(1\) ke \(2\) pada pegas \(s\) yang sama, gaya pegas \(S\) yang melawan \(F_c\) berlipat dua tetapi langkah peluncur \(h\) menyusut menjadi setengahnya! Latihan: tentukan perubahan kekakuan pegas \(s\) yang diperlukan agar rentang putaran tetap sama bila \(a/b\) diubah dari \(1{,}5\) menjadi \(1{,}0\).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan kekuatan poros engsel akibat gaya yang berlipat tidak diulas di sini (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 6 dan mengantar ke definisi formal kepekaan pada Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Mengubah rasio lengan \(a/b\) tanpa menghitung ulang kompresi awal pegas \(c_0\).</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Sifat kepekaan (sensitiveness) governor</h2></summary>
<p><strong>Catatan:</strong> Bab ini memformalkan ukuran kepekaan (sensitiveness) governor terhadap perubahan kecepatan, membedakan dua konvensi definisi yang lazim di buku teks, serta membedakannya dari <em>insensitiveness</em> akibat gesekan.</p>

  <details>
  <summary><h3>A. Definisi kepekaan dan dua konvensi rumus buku teks</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan ukuran seberapa kecil rentang kecepatan \(N_2 - N_1\) yang dibutuhkan untuk menggerakkan peluncur dari minimum ke maksimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung sensitivitas menggunakan konvensi \(\frac{N_2 - N_1}{N}\) maupun kebalikannya \(\frac{N}{N_2 - N_1}\) tanpa tertukar.</p>
  <h4>Poin bahasan</h4><ul><li>Konvensi A (Khurmi &amp; Gupta): \(\mathrm{Sensitiveness} = \frac{N_2 - N_1}{N} = \frac{2(N_2 - N_1)}{N_2 + N_1}\)</li><li>Konvensi B (sebagian buku Eropa/Rattan): \(\frac{N}{N_2 - N_1}\) (semakin besar = semakin peka)</li><li>Pentingnya selalu mencantumkan definisi yang dipakai pada laporan teknik</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kecepatan rata-rata \(N = \frac{N_1 + N_2}{2}\); fraksi perubahan kecepatan \(c = \frac{N_2 - N_1}{N}\) (Khurmi &amp; Gupta, 2005; Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan putaran minimum \(N_1\) dan maksimum \(N_2\) untuk langkah peluncur penuh. (2) Hitung rata-rata \(N = \frac{N_1 + N_2}{2}\). (3) Hitung rasio \(\frac{N_2 - N_1}{N}\) (makin kecil nilainya, makin peka governor; dalam konvensi kebalikan makin besar makin peka).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk governor dengan \(N_1 = 290\text{ rpm}\) dan \(N_2 = 310\text{ rpm}\), rata-ratanya \(N = 300\text{ rpm}\) sehingga rasio perubahan kecepatannya adalah \(\frac{20}{300} = 0{,}0667\) (\(6{,}67\%\)), sedangkan kebalikannya adalah \(15\). Latihan: hitung kedua ukuran sensitivitas bila \(N_1 = 196\text{ rpm}\) dan \(N_2 = 204\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Efek daerah mati gesekan dianalisis terpisah pada 7.D dan Bab 11 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6.D. Berlanjut ke sifat kestabilan (Bab 8) dan isokronisme (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Membandingkan angka sensitivitas dari dua laporan berbeda tanpa memeriksa apakah memakai \(c\) atau \(1/c\).</p>
  </details>

  <details>
  <summary><h3>B. Contoh membandingkan kepekaan Porter dan Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Menghitung dan membandingkan fraksi perubahan kecepatan antara dua tipe governor pada rentang kerja berbeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan governor mana yang lebih peka secara objektif lewat rasio tak berdimensi.</p>
  <h4>Poin bahasan</h4><ul><li>Normalisasi terhadap putaran kerja rata-rata \(N\)</li><li>Uji kasus Porter versus Hartnell pada \(N_{\mathrm{mean}}\) serupa</li><li>Keterkaitan antara kepekaan terlalu tinggi dan risiko hunting</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio perbandingan: \(c_A = \frac{N_{2A}-N_{1A}}{N_A}\) vs. \(c_B = \frac{N_{2B}-N_{1B}}{N_B}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung selisih \(\Delta N\) absolut masing-masing governor. (2) Bagi masing-masing dengan putaran rata-ratanya. (3) Gubernur dengan nilai \(c\) lebih kecil memiliki kepekaan lebih tinggi (lebih responsif terhadap variasi kecepatan kecil).</p>
  <h4>Contoh &amp; latihan</h4><p>Governor A bekerja di \(100\text{–}106\text{ rpm}\) (\(\Delta N = 6\text{ rpm}, c_A = 5{,}83\%\)), sedangkan Governor B bekerja di \(300\text{–}312\text{ rpm}\) (\(\Delta N = 12\text{ rpm}, c_B = 3{,}92\%\)). Meskipun \(\Delta N_B\) dua kali lebih besar, Governor B sebenarnya <strong>lebih peka</strong>! Latihan: bandingkan kepekaan antara governor \(150\text{–}165\text{ rpm}\) dan \(400\text{–}428\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Evaluasi dinamika osilasi kecepatan dibahas di Bab 8 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Melatih aplikasi 7.A pada perbandingan lintas tipe governor.</p>
  <h4>Kesalahan umum</h4><p>Menilai kepekaan hanya dari selisih absolut \(N_2 - N_1\) tanpa membagi terhadap putaran rata-rata.</p>
  </details>

  <details>
  <summary><h3>C. Hubungan kepekaan dengan kemiringan kurva gaya pengendali</h3></summary>
  <p><strong>Catatan:</strong> Mengkaji bagaimana mengatur kekakuan pegas \(s\) pada Hartnell mengubah kepekaan tanpa mengorbankan putaran rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi bahwa pegas yang lebih lunak (dengan kompresi awal lebih tinggi) menaikkan kepekaan governor.</p>
  <h4>Poin bahasan</h4><ul><li>Dampak menurunkan kekakuan pegas \(s\) sambil menaikkan \(c_0\)</li><li>Pergeseran garis \(F(r)\) mendekati garis yang melalui titik asal</li><li>Batas ekstrem ketika kepekaan menjadi tak terhingga (isokronisme)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peningkatan sensitivitas pada Hartnell: kurangi \(s\) sehingga \(\frac{S_2 - S_1}{S_{\mathrm{mid}}}\) mengecil (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pertahankan titik tengah \((r_{\mathrm{mid}}, F_{\mathrm{mid}})\) tetap agar \(N_{\mathrm{mid}}\) tidak berubah. (2) Putar garis \(F(r)\) menjadi sedikit lebih landai (mengurangi \(s\)). (3) Amati bahwa rentang \(N_2 - N_1\) menyempit (sensitivitas naik).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah Hartnell memiliki \(N_1 = 290, N_2 = 310\text{ rpm}\) dan kita mengganti pegas dengan kekakuan sedikit lebih kecil sambil menaikkan mur kompresi awal agar \(S_{\mathrm{mid}}\) tetap, rentangnya bisa menyempit menjadi \(296\text{–}304\text{ rpm}\) (kepekaan meningkat lebih dari dua kali lipat). Latihan: jelaskan mengapa kemiringan tidak boleh diturunkan hingga melewati titik asal \((0,0)\).</p>
  <h4>Batas Cakupan</h4><p>Analisis kondisi isokronis tepat dibahas tersendiri di Bab 9 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 6.C–6.D dengan Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengurangi kekakuan pegas \(s\) tanpa menyesuaikan kompresi awal sehingga putaran kerja rata-rata ikut anjlok.</p>
  </details>

  <details>
  <summary><h3>D. Pembedaan sensitiveness versus insensitiveness (daerah mati)</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan konsep kepekaan desain (rentang langkah penuh) dari ketidakpekaan mekanis akibat gesekan (coefficient of insensitiveness).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien ketidakpekaan akibat gesekan \(\frac{N_+ - N_-}{N}\) pada satu posisi radius tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Sensitiveness: perubahan putaran untuk menggerakkan peluncur <em>seluruh</em> langkah \(h\)</li><li>Insensitiveness: perubahan putaran di <em>satu</em> posisi radius tetap tanpa peluncur bergerak</li><li>Rumus koefisien ketidakpekaan: \(c_f = \frac{N_+ - N_-}{N}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Koefisien ketidakpekaan: \(c_f = \frac{N_+ - N_-}{N}\), di mana \(N_+, N_-\) adalah putaran mulai naik/turun pada \(r\) tetap (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kunci posisi radius \(r\) tetap. (2) Hitung \(N_+\) (dengan \(+f\)) dan \(N_-\) (dengan \(-f\)). (3) Bagi selisih \(N_+ - N_-\) dengan putaran nominal tanpa gesekan \(N\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada contoh Porter 3.C (\(N = 158{,}3\text{ rpm}, N_+ = 165{,}7\text{ rpm}, N_- = 150{,}6\text{ rpm}\)), koefisien ketidakpekaannya adalah \(\frac{165{,}7 - 150{,}6}{158{,}3} \approx 9{,}5\%\)! Artinya perubahan kecepatan hingga \(\pm 4{,}8\%\) tidak akan menggerakkan peluncur sama sekali. Latihan: hitung koefisien ketidakpekaan bila \(N = 200\text{ rpm}, N_+ = 206\text{ rpm},\) dan \(N_- = 194\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Tindakan mengurangi gesekan pada peluncur dibahas rinci di Bab 11 dan Bab 20 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menjembatani 3.C dan Bab 11 (Gesekan peluncur).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan daerah mati gesekan (<em>insensitiveness</em>) dengan rentang regulasi desain (<em>speed droop</em>).</p>
  </details>

  <details>
  <summary><h3>E. Latihan kompromi antara kepekaan tinggi dan stabilitas</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menetapkan target fraksi perubahan kecepatan (misal \(4\%\text{–}6\%\)) sesuai kebutuhan mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih target kepekaan yang memadai tanpa menyebabkan osilasi kecepatan (hunting).</p>
  <h4>Poin bahasan</h4><ul><li>Rentang tipikal generator mekanis: regulasi \(3\%\text{–}5\%\)</li><li>Bahaya governor terlalu peka saat terjadi gangguan beban kecil berulang</li><li>Ringkasan trade-off kepekaan vs. stabilitas</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indeks regulasi kecepatan (speed droop): \(\delta = \frac{N_2 - N_1}{N_{\mathrm{mean}}} \times 100\%\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi toleransi kecepatan mesin/beban. (2) Bandingkan dengan besar gesekan peluncur (pastikan \(\Delta N_{\mathrm{desain}} \gg \Delta N_{\mathrm{gesekan}}\)). (3) Tetapkan nilai droop yang masih menjaga margin kestabilan.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gesekan menyebabkan pita mati \(\pm 2\%\) tetapi desainer memilih droop total hanya \(2\%\), peluncur akan tersendat-sendat lalu melompat drastis saat terlepas. Desain yang sehat menetapkan droop minimal \(4\%\text{–}6\%\) atau menurunkan gesekan peluncur. Latihan: berikan rekomendasi rentang putaran \(N_1\text{–}N_2\) yang wajar bagi generator \(1000\text{ rpm}\) dengan droop desain \(4\%\).</p>
  <h4>Batas Cakupan</h4><p>Pengujian droop penuh dari beban nol ke beban penuh diperdalam pada Bab 19 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 7 dan mengantar langsung ke Bab 8 (Kestabilan dan hunting).</p>
  <h4>Kesalahan umum</h4><p>Menargetkan sensitivitas ekstrem (droop mendekati \(0\%\)) pada governor mekanis berpegas konvensional.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Sifat kestabilan governor dan perburuan (hunting) kecepatan</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas definisi kestabilan statis governor (satu radius ekuilibrium unik untuk tiap kecepatan), mekanisme terjadinya hunting, dan cara mengatasinya dengan peredam (dashpot).</p>

  <details>
  <summary><h3>A. Definisi kestabilan: korespondensi satu-satu kecepatan dan radius</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan syarat agar untuk setiap putaran dalam rentang kerja hanya terdapat tepat satu radius keseimbangan bola.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi syarat kestabilan \(\frac{dN}{dr} &gt; 0\) atau \(\frac{dF}{dr} &gt; \frac{F}{r}\) pada berbagai jenis governor.</p>
  <h4>Poin bahasan</h4><ul><li>Arti fisik keseimbangan stabil: bola kembali ke posisi semula saat diganggu</li><li>Korelasi kenaikan putaran \(N\) dengan kenaikan radius \(r\)</li><li>Perbedaan kestabilan statis versus ketidakstabilan osilatif</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria kestabilan statis: \(\frac{d\omega}{dr} &gt; 0 \iff \frac{dF}{dr} &gt; \frac{F}{r}\) (Rattan, 2019; Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan gaya pengendali \(F\) sebagai fungsi dari \(r\). (2) Hitung turunan \(\frac{dF}{dr}\) dan rasio \(\frac{F}{r}\). (3) Periksa bahwa \(\frac{dF}{dr} &gt; \frac{F}{r}\) di seluruh rentang kerja \(r_1 \le r \le r_2\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk governor dengan \(F(r) = 3200r - 120\) pada \(r \in [0{,}09, 0{,}13]\), diperoleh \(\frac{dF}{dr} = 3200\text{ N/m}\), sedangkan \(\frac{F(0{,}13)}{0{,}13} = \frac{296}{0{,}13} \approx 2277\text{ N/m} &lt; 3200\), sehingga governor <strong>stabil</strong>. Latihan: uji kestabilan untuk \(F(r) = 1500r + 25\) pada \(r = 0{,}10\text{ m}\).</p>
  <h4>Batas Cakupan</h4><p>Teori kestabilan Routh-Hurwitz atau diagram Bode berada di rumpun Teori Sistem Kendali (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6.D dan 7.C. Berlanjut ke fenomena hunting di 8.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa selama bola bergerak keluar saat \(N\) naik sedikit, governor pasti stabil terhadap gangguan kecil di <em>semua</em> radius.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme perburuan (hunting) kecepatan pada mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan osilasi kecepatan terus-menerus di sekitar nilai nominal akibat governor yang terlalu peka atau terlambat merespons.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak siklus empat tahap terjadinya hunting saat beban mesin turun atau naik secara tiba-tiba.</p>
  <h4>Poin bahasan</h4><ul><li>Overshoot peluncur akibat sensitivitas berlebih dan inersia bola/beban</li><li>Siklus penutupan katup berlebih \(\to\) putaran jatuh \(\to\) pembukaan berlebih</li><li>Dampak hunting terhadap umur kopling, kualitas listrik, dan keausan katup</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hunting: osilasi periodik \(N(t)\) di sekitar \(N_{\mathrm{target}}\) akibat kepekaan berlebih atau lag aktuator (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Berikan penurunan beban mendadak sehingga \(N\) naik. (2) Bila governor terlalu peka, peluncur langsung melompat ke atas dan menutup katup terlalu banyak. (3) Putaran turun drastis melewati \(N_{\mathrm{target}}\), memicu siklus pembukaan berlebih berulang.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada generator yang mengalami hunting \(\pm 5\%\), frekuensi listrik \(50\text{ Hz}\) akan berayun naik-turun antara \(47{,}5\text{ Hz}\) dan \(52{,}5\text{ Hz}\) setiap beberapa detik sehingga lampu berkedip dan relay proteksi terputus. Latihan: uraikan mengapa governor yang terlalu dekat ke kondisi isokronis sangat rentan mengalami hunting.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan diferensial frekuensi hunting orde-3 diserahkan ke rumpun Sistem Kendali (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 7.E ke Bab 9 (Isochronism).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan hunting dengan getaran mekanis poros 1× RPM (yang sebenarnya masalah balancing di Buku 54).</p>
  </details>

  <details>
  <summary><h3>C. Menguji kestabilan governor Watt, Porter, dan Proell</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan kriteria \(\frac{dF}{dr} &gt; \frac{F}{r}\) secara ringkas untuk menunjukkan stabilitas alami Watt dan Porter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa governor Watt dan Porter selalu stabil pada seluruh sudut bukaan normal \(0^\circ &lt; \alpha &lt; 90^\circ\).</p>
  <h4>Poin bahasan</h4><ul><li>Pada Watt: \(F = mg \tan\alpha = \frac{mgr}{\sqrt{L^2 - r^2}}\)</li><li>Pembuktian \(h\) selalu turun saat \(r\) naik, sehingga \(\omega = \sqrt{g/h}\) selalu naik</li><li>Pengaruh lengan silang pada Proell terhadap kestabilan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Untuk Watt: \(\frac{d\omega^2}{dr} = \frac{g r}{h^3} &gt; 0\) untuk semua \(0 &lt; r &lt; L\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan \(\omega^2\) sebagai fungsi dari \(r\). (2) Periksa tanda turunannya terhadap \(r\). (3) Jika selalu positif di rentang kerja, simpulkan governor stabil secara intrinsik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada governor Watt dengan \(L = 0{,}25\text{ m}\), ketika \(r\) naik dari \(0{,}10\text{ m}\) ke \(0{,}15\text{ m}\), tinggi \(h\) turun dari \(0{,}229\text{ m}\) ke \(0{,}200\text{ m}\), sehingga putaran keseimbangan selalu naik dari \(62{,}5\text{ rpm}\) ke \(66{,}9\text{ rpm}\). Latihan: buktikan secara ringkas bahwa governor Porter berlengan sama (\(q = 1\)) juga selalu stabil.</p>
  <h4>Batas Cakupan</h4><p>Kajian kestabilan sistem governor-mesin lengkap (coupled dynamics) di luar cakupan (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Membandingkan stabilitas intrinsik gravitasi terhadap governor pegas di Bab 8.D.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa governor gravitasi bisa menjadi tidak stabil hanya karena beban mati \(M\) terlalu besar.</p>
  </details>

  <details>
  <summary><h3>D. Peran peredam oli (dashpot) untuk menekan hunting</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan prinsip kerja dashpot hidrolik sederhana yang memperlambat gerakan cepat peluncur tanpa mengubah posisi keseimbangan tunak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi katup jarum (needle valve) pada dashpot dalam menyetel redaman governor.</p>
  <h4>Poin bahasan</h4><ul><li>Gaya redaman viskos \(F_d = c_d \dot{s}\) hanya bekerja saat peluncur bergerak</li><li>Tidak menambah gaya gesek statis (tidak memperlebar daerah mati!)</li><li>Penyetelan katup bypass oli: terlalu tertutup membuat respons lamban</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya redaman dashpot \(F_d = c_d \frac{ds}{dt}\) (N), dengan \(c_d\) koefisien redaman (N·s/m) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pasang silinder dashpot berisi oli di bawah/samping lengan peluncur. (2) Sesuaikan bukaan katup jarum agar overshoot hilang tanpa membuat transien lambat. (3) Pastikan saat \(ds/dt = 0\), gaya dashpot kembali ke nol sehingga ketepatan posisi tunak terjaga.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sebuah mesin berbeban listrik mengalami ayunan kecepatan 3 siklus sebelum diam, menutup sedikit katup jarum dashpot menambah redaman \(c_d\) sehingga kecepatan pulih mulus tanpa melampaui target. Latihan: jelaskan perbedaan efek <em>dashpot</em> dibandingkan efek <em>gesekan kering</em> pada peluncur terhadap daerah mati kecepatan.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan viskositas fluida dan aliran celah anular di dalam dashpot berada di cabang Termofluida (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pembahasan hunting (8.B) dan kontras terhadap gesekan di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menutup rapat katup jarum dashpot sehingga peluncur mengunci dan gagal melindungi mesin dari overspeed.</p>
  </details>

  <details>
  <summary><h3>E. Strategi pencegahan ketidakstabilan saat desain pegas Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Menyusun aturan praktis memilih kekakuan pegas \(s\) dan kompresi awal \(c_0\) agar margin stabilitas selalu aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi tanda negatif intersep \(b &lt; 0\) pada Hartnell dan memberi margin kestabilan terhadap perubahan kekakuan pegas.</p>
  <h4>Poin bahasan</h4><ul><li>Aturan aman: \(F_1/r_1 &lt; F_2/r_2\) untuk menjamin \(\omega_2 &gt; \omega_1\)</li><li>Menjaga agar \(b\) tidak terlalu dekat ke \(0\) (menghindari isokronisme tak sengaja)</li><li>Pemeriksaan ulang setelah pegas mengalami pelonggaran ringan akibat suhu</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat stabil Hartnell: \(\frac{S_2 + Mg}{S_1 + Mg} &gt; \frac{r_2}{r_1}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung rasio radius \(r_2 / r_1\). (2) Hitung rasio gaya total \((S_2 + Mg)/(S_1 + Mg)\). (3) Pastikan rasio gaya tegas lebih besar dari rasio radius.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Hartnell 5.B, \(r_2/r_1 = 0{,}13/0{,}09 \approx 1{,}44\), sedangkan \(S_2/S_1 = 931{,}49/532{,}96 \approx 1{,}75 &gt; 1{,}44\), sehingga margin stabilitasnya kuat. Latihan: periksa apakah Hartnell dengan \(r_1 = 0{,}10\text{ m}, r_2 = 0{,}15\text{ m}, S_1 = 400\text{ N},\) dan \(S_2 = 550\text{ N}\) (\(M = 0\)) stabil atau tidak stabil.</p>
  <h4>Batas Cakupan</h4><p>Ulasan lebih lanjut batas kelelahan pegas masuk ranah Elemen Mesin (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 8 dan mengantar langsung ke konsep batas isokronisme di Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Memeriksa hanya \(S_2 &gt; S_1\) tanpa membandingkan rasionya terhadap \(r_2/r_1\).</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Isochronism: governor satu putaran untuk semua beban</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan kondisi ideal isokronis—saat governor mempertahankan satu kecepatan konstan di seluruh rentang langkah peluncur—serta alasan mengapa isokronisme murni tidak praktis dipakai tanpa kendali tambahan.</p>

  <details>
  <summary><h3>A. Definisi isokronisme sebagai kepekaan tak terhingga</h3></summary>
  <p><strong>Catatan:</strong> Menyatakan definisi governor isokronis: \(N_1 = N_2\) untuk semua posisi keseimbangan dari beban nol hingga beban penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan arti matematis \(\frac{N_2 - N_1}{N} = 0\) dan posisi garis gaya pengendali yang tepat melalui titik asal.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan keseimbangan sama di seluruh radius kerja \(r_1 \le r \le r_2\)</li><li>Persamaan garis gaya pengendali \(F(r) = k r\) (intersep \(b = 0\))</li><li>Interpretasi sebagai keadaan batas sensitivitas tak terhingga</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kondisi isokronis: \(N_1 = N_2 = N\) konstan \(\iff F(r) = m\omega^2 r\) (\(b = 0\)) (Khurmi &amp; Gupta, 2005; Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan satu kecepatan target \(N\) untuk seluruh langkah. (2) Pastikan garis gaya pengendali \(F(r)\) tepat menembus titik \((0,0)\). (3) Cek apakah setiap perubahan kecil \(\Delta N\) langsung menggerakkan peluncur ke salah satu ujung stop.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika governor dirancang isokronis pada tepat \(300\text{ rpm}\), maka pada \(300{,}5\text{ rpm}\) peluncur terdorong habis ke batas atas (katup tertutup penuh), dan pada \(299{,}5\text{ rpm}\) peluncur jatuh habis ke batas bawah (katup terbuka penuh). Latihan: sebutkan mengapa governor isokronis murni sulit mempertahankan posisi tengah stabil pada beban setengah.</p>
  <h4>Batas Cakupan</h4><p>Pengendali isokronis modern berbasis elektronik/PID (zero steady-state error) menjadi cakupan Sistem Kendali (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7.A dan 8.A. Berlanjut ke uji syarat isokronis pada Porter dan Hartnell di 9.B–9.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa governor isokronis adalah standar ideal yang selalu paling mudah digunakan pada mesin mekanis.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa governor Watt dan Porter tidak dapat isokronis</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan secara aljabar bahwa pada Watt dan Porter berlengan lurus, kecepatan \(N\) pasti berubah ketika tinggi \(h\) berubah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan secara eksak mengapa syarat \(h\) konstan berlawanan dengan gerakan naik-turun bola pada lengan berengsel di sumbu.</p>
  <h4>Poin bahasan</h4><ul><li>Pada Watt/Porter, \(N^2 \propto 1/h\) sehingga \(N\) konstan menuntut \(h\) konstan</li><li>Saat radius \(r\) membesar pada lengan panjang tetap \(L\), \(h = \sqrt{L^2 - r^2}\) wajib mengecil</li><li>Konsep teoretis lintasan parabolik sebagai solusi isokronis gravitasi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konstanta kecepatan \(\iff h = \text{konstan}\); pada lintasan lingkaran \(h = \sqrt{L^2 - r^2} \neq \text{konstan}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis rumus \(N^2 = \frac{C}{h}\). (2) Paksa \(N\) bernilai tetap sehingga harus \(h = \text{konstan}\). (3) Tunjukkan kontradiksi terhadap lintasan lingkaran bola yang membuat \(h\) selalu berkurang saat \(r\) bertambah.</p>
  <h4>Contoh &amp; latihan</h4><p>Secara teoretis, bola governor gravitasi baru isokronis bila subnormal kurva lintasan bolanya konstan — sifat geometris kurva <strong>parabola</strong> (governor parabolik). Namun rel pemandu parabolik terlalu rumit secara mekanis. Latihan: hitung besar perubahan \(h\) pada governor Watt dari \(\alpha = 20^\circ\) ke \(\alpha = 40^\circ\) untuk membuktikan \(h\) tidak pernah konstan.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan diferensial subnormal kurva parabolik tidak dibahas penuh di buku ini (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Membandingkan 8.C terhadap Hartnell isokronis di 9.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira memperbesar beban mati tengah \(M\) pada Porter akan membuatnya menjadi isokronis.</p>
  </details>

  <details>
  <summary><h3>C. Syarat isokronisme pada governor berpegas Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi agar gaya pegas Hartnell tepat proporsional terhadap radius \(r\) (\(S_1/S_2 = r_1/r_2\) bila \(M=0\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung kekakuan pegas \(s_{\mathrm{iso}}\) dan kompresi awal yang membuat governor Hartnell tepat isokronis.</p>
  <h4>Poin bahasan</h4><ul><li>Pada \(M = 0\), syarat \(b = 0\) menghasilkan \(\frac{S_2}{S_1} = \frac{r_2}{r_1}\)</li><li>Dengan \(M &gt; 0\), syaratnya menjadi \(\frac{S_2 + Mg}{S_1 + Mg} = \frac{r_2}{r_1}\)</li><li>Pengaturan kompresi awal pegas agar sesuai dengan kecepatan isokronis target</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat isokronis Hartnell (tanpa oblikuitas): \(s_{\mathrm{iso}} = 2\left(\frac{a}{b}\right)^2 m\omega^2\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan putaran isokronis target \(\omega\) dan dimensi lengan \(a, b\). (2) Hitung \(F_{c1} = m\omega^2 r_1\) dan \(F_{c2} = m\omega^2 r_2\). (3) Pastikan kekakuan pegas \(s\) tepat sama dengan \(2(a/b)^2 m\omega^2\) dan atur kompresi awal agar \(S_1 + Mg = 2(a/b)F_{c1}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk Hartnell (\(m = 2\text{ kg}, a = 0{,}12\text{ m}, b = 0{,}08\text{ m}\)) yang ditargetkan isokronis di \(N = 300\text{ rpm}\) (\(\omega = 31{,}42\text{ rad/s}\)), kekakuan pegas tepatnya adalah \(s_{\mathrm{iso}} = 2(1{,}5)^2(2)(986{,}96) \approx 8883\text{ N/m}\). Latihan: hitung gaya pegas \(S_1\) (\(r_1 = 0{,}09\text{ m}\)) dan \(S_2\) (\(r_2 = 0{,}13\text{ m}\)) serta kompresi awalnya bila \(M = 0\).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan penyimpangan kecil akibat oblikuitas lengan diabaikan pada rumus ideal ini (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Perbandingan langsung terhadap Hartnell stabil pada 5.B dan 8.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira setiap kekakuan pegas \(s\) dapat dibuat isokronis hanya dengan memutar mur kompresi awal.</p>
  </details>

  <details>
  <summary><h3>D. Dampak gesekan pada governor isokronis</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa gesekan sekecil apa pun mengubah governor isokronis menjadi tidak praktis dengan respons melompat-lompat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan mengapa sedikit gesekan membuat governor isokronis gagal menghentikan peluncur di posisi tengah.</p>
  <h4>Poin bahasan</h4><ul><li>Pada \(N &gt; N_{\mathrm{iso}} + \Delta N_f\), peluncur langsung berlari penuh ke batas atas</li><li>Pada \(N &lt; N_{\mathrm{iso}} - \Delta N_f\), peluncur langsung jatuh penuh ke batas bawah</li><li>Tidak ada posisi keseimbangan perantara yang tenang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambang gesek isokronis: pita mati \(\pm \Delta N_f\) di sekitar \(N_{\mathrm{iso}}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya gesek statis \(f\) pada peluncur. (2) Bandingkan dengan nol-gradien kecepatan pada governor isokronis. (3) Tunjukkan bahwa saat kecepatan melampaui \(N_+\), gaya sentrifugal selalu melampaui tahanan pegas di seluruh sisa langkah.</p>
  <h4>Contoh &amp; latihan</h4><p>Karena pegas tidak bertambah kaku secara relatif terhadap \(F_c\), begitu putaran mesin melampaui \(N_+\) akibat beban turun \(10\%\), peluncur langsung menutup katup total — menyebabkan mesin nyaris mati sebelum membuka total lagi! Latihan: gambarkan grafik \(N(r)\) untuk governor stabil, isokronis, dan isokronis dengan pita gesekan \(\pm f\).</p>
  <h4>Batas Cakupan</h4><p>Solusi elektronis dengan umpan balik integral (PI) dibahas di rumpun Teori Sistem Kendali (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan 8.B (hunting) dengan 11.A (gesekan peluncur).</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa menambah pelumas saja dapat membuat governor mekanis isokronis murni bekerja stabil sempurna.</p>
  </details>

  <details>
  <summary><h3>E. Pendekatan semi-isokronis dalam praktik rekayasa</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan kompromi desain dengan menjaga droop sangat kecil (misal \(1\%\text{–}3\%\)) tetapi tetap tegas stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang governor Hartnell stabil dekat-isokronis untuk aplikasi yang menuntut regulasi kecepatan ketat.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan kekakuan \(s\) sedikit di atas \(s_{\mathrm{iso}}\)</li><li>Pemakaian dashpot (8.D) untuk meredam overshoot</li><li>Keunggulan pengatur kecepatan manual (hand wheel speeder) untuk mengembalikan \(N\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Margin kekakuan: \(s = (1 + \kappa)\, s_{\mathrm{iso}}\) dengan \(\kappa &gt; 0\) kecil (misal \(0{,}05\text{–}0{,}15\)) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung kekakuan isokronis \(s_{\mathrm{iso}}\) pada kecepatan nominal. (2) Pilih pegas dengan kekakuan \(5\%\text{–}15\%\) lebih tinggi dari \(s_{\mathrm{iso}}\). (3) Sesuaikan kompresi awal agar putaran tengah sesuai target.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(s_{\mathrm{iso}} = 8883\text{ N/m}\), memilih pegas \(s = 10000\text{ N/m}\) (\(\approx 12{,}6\%\) lebih kaku) memberi kestabilan nyata dengan rentang putaran kerja yang tetap sempit di sekitar \(300\text{ rpm}\). Latihan: tentukan nilai \(N_1\) dan \(N_2\) pada contoh 9.C bila pegas diganti menjadi \(10000\text{ N/m}\) sementara \(S_{\mathrm{mid}}\) dijaga tetap.</p>
  <h4>Batas Cakupan</h4><p>Rancangan pegas bantu Hartung/Wilson-Hartnell hanya disinggung sebagai bacaan lanjutan (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 9.C ke topik effort di Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Memilih pegas sedikit <em>di bawah</em> \(s_{\mathrm{iso}}\) yang justru mendorong governor ke zona tak stabil.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan batas konsep isokronisme mekanis</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan perbedaan utama antara governor stabil, isokronis, dan tak stabil dalam satu referensi cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan ketiganya dari sisi tanda intersep \(b\), droop, kepekaan, dan risiko hunting.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel 3 baris: Stabil (\(b &lt; 0\)), Isochronous (\(b = 0\)), Tak Stabil (\(b &gt; 0\))</li><li>Kesimpulan kapan isokronisme digunakan sebagai pembanding teoretis</li><li>Transisi menuju kekuatan aktuasi (Effort &amp; Power) di Bab 10</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga rezim keseimbangan: \(\frac{dN}{dr} &gt; 0\) (stabil), \(= 0\) (isokronis), \(&lt; 0\) (tak stabil) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan nilai \(N_1, N_2\) dan intersep \(b\). (2) Cocokkan dengan ketiga rezim. (3) Catat konsekuensi operasionalnya terhadap kontrol beban.</p>
  <h4>Contoh &amp; latihan</h4><p>Rezim stabil memiliki \(N_2 &gt; N_1\) (droop positif) sehingga tiap beban berkorespondensi dengan satu putaran unik; rezim isokronis berguna sebagai tolok ukur ideal batas atas sensitivitas. Latihan: klasifikasikan tiga governor yang masing-masing punya \((N_1, N_2) = (290, 310)\), \((300, 300)\), dan \((310, 290)\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Hanya merangkum sifat mekanis tanpa kontrol tambahan (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 9 dan mengantar ke Bab 10 (Effort dan Daya Governor).</p>
  <h4>Kesalahan umum</h4><p>Menafsirkan droop negatif \((N_2 &lt; N_1)\) sebagai ‘governor sangat hemat bahan bakar’, padahal ia justru tidak stabil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Usaha governor (effort) dan daya governor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kapasitas gaya mekanis governor untuk menggerakkan katup melalui besaran effort (\(E\)) dan power (\(P\)), baik pada governor Porter maupun Hartnell.</p>

  <details>
  <summary><h3>A. Definisi effort governor untuk perubahan kecepatan c</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan effort (\(E\)) sebagai gaya rata-rata yang diberikan peluncur ketika putaran berubah sebesar fraksi kecil \(c\) (biasanya \(1\%\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya angkat peluncur \(E\) ketika governor Porter mengalami kenaikan putaran \(c\) pada radius tetap.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi usaha/gaya rata-rata peluncur pada perubahan kecepatan dari \(N\) ke \((1+c)N\)</li><li>Keseimbangan gaya di peluncur saat kecepatan naik mendadak</li><li>Perbedaan satuan: Effort bersatuan Newton (N), Power bersatuan Joule atau N·m (kerja per kenaikan \(c\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Effort Porter (\(q = 1\)): \(E = c(m + M)g\) (N), dengan fraksi kenaikan kecepatan \(c\) (Khurmi &amp; Gupta, 2005; Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya beban efektif awal \(W_{\mathrm{ef}} = (m + M)g\) (untuk \(q = 1\)). (2) Gunakan rumus gaya sesaat saat \(\omega_1 = (1+c)\omega\): beban yang dibutuhkan agar seimbang adalah \((1+c)^2 W_{\mathrm{ef}} \approx (1 + 2c) W_{\mathrm{ef}}\). (3) Ambil gaya <em>rata-rata</em> selama peluncur bergerak dari nol ke seimbang: \(E = \frac{0 + 2c W_{\mathrm{ef}}}{2} = c(m+M)g\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada governor Porter (\(m = 4\text{ kg}, M = 26\text{ kg}, q = 1\)), bila putaran naik \(c = 1\% = 0{,}01\), gaya effort rata-rata peluncur adalah \(E = 0{,}01 \times 30 \times 9{,}81 \approx 2{,}94\text{ N}\). Latihan: hitung besar effort Porter tersebut bila kenaikan kecepatan mencapai \(c = 2\%\).</p>
  <h4>Batas Cakupan</h4><p>Untuk \(q \neq 1\), gunakan faktor \(\frac{m + \frac{M}{2}(1+q)}{1+q}\cdot 2\) sesuai penurunan standar (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3.B dan 7.A. Berlanjut ke daya governor di 10.B.</p>
  <h4>Kesalahan umum</h4><p>Lupa membagi dua gaya maksimum \(2c W_{\mathrm{ef}}\) saat menghitung <em>effort rata-rata</em>.</p>
  </details>

  <details>
  <summary><h3>B. Definisi daya governor (governor power) dan satuan kerja</h3></summary>
  <p><strong>Catatan:</strong> Membedakan konsep ‘power’ dalam teori governor (usaha = effort × langkah angkat) dari daya mekanik per detik (Watt).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung governor power \(P = E \times x\) dalam satuan N·m (Joule) untuk perubahan kecepatan fraksional \(c\).</p>
  <h4>Poin bahasan</h4><ul><li>Rumus \(P = E \times x\), di mana \(x\) adalah langkah angkat peluncur akibat perubahan kecepatan \(c\)</li><li>Catatan terminologi klasik: disebut ‘power’ namun berdimensi kerja/energi (N·m)</li><li>Langkah angkat Porter untuk fraksi \(c\): \(x = 2h \cdot \frac{2c}{1 + 2c}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Governor power \(P = E \cdot x\) (N·m atau J); untuk Porter (\(q=1\)): \(P = \frac{4c^2}{1+2c}(m+M)gh\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung effort rata-rata \(E\) pada fraksi \(c\). (2) Hitung langkah angkat peluncur \(x = 2(h - h_1)\) di antara \(N\) dan \((1+c)N\). (3) Kalikan \(P = E \cdot x\) dan laporkan dalam N·m (atau J).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Porter 10.A (\(m+M = 30\text{ kg}, h = 0{,}25\text{ m}, c = 0{,}01\)): \(E = 2{,}943\text{ N}\), langkah \(x \approx 2(0{,}25)\frac{0{,}02}{1{,}02} \approx 0{,}0098\text{ m}\) (\(9{,}8\text{ mm}\)), sehingga governor power \(P \approx 0{,}0289\text{ N}\cdot\text{m}\). Latihan: bandingkan nilai \(P\) bila \(c\) naik menjadi \(0{,}02\) (perhatikan mendekati 4× lipat!).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi daya mekanik poros dalam Watt tetap mengacu pada konteks terpisah (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Lanjutan 10.A dan penting untuk perancangan katup pada 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menulis satuan governor power sebagai Watt (W) padahal tidak dibagi oleh waktu (detik).</p>
  </details>

  <details>
  <summary><h3>C. Effort dan power pada governor berpegas Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus gaya angkat peluncur saat kecepatan Hartnell naik sebesar fraksi \(c\) pada posisi radius awal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung \(E = c(S + Mg)\) untuk governor Hartnell (dengan mengabaikan oblikuitas).</p>
  <h4>Poin bahasan</h4><ul><li>Saat \(\omega\) naik menjadi \((1+c)\omega\), gaya pegas yang diperlukan untuk mengimbangi naik menjadi \((1+c)^2(S+Mg)\)</li><li>Effort rata-rata \(E \approx c(S + Mg)\)</li><li>Langkah angkat \(x\) yang dikendalikan oleh kekakuan pegas \(s\): \(x = \frac{2c(S+Mg)}{s}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Effort Hartnell: \(E = c(S + Mg)\) (N); langkah \(x = \frac{2E}{s}\) (m) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya total pegas dan beban peluncur \((S + Mg)\) pada putaran awal. (2) Kalikan dengan fraksi \(c\) untuk mendapat effort \(E\). (3) Jika kekakuan pegas \(s\) diketahui, hitung langkah \(x\) dan governor power \(P = E \cdot x\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Hartnell 5.B (\(S_1 = 532{,}96\text{ N}, M = 0, s = 14945\text{ N/m}\)) untuk kenaikan \(c = 1\%\): \(E \approx 5{,}33\text{ N}\) (hampir dua kali Porter 10.A yang jauh lebih berat!) dan \(x \approx \frac{10{,}66}{14945} \approx 0{,}71\text{ mm}\). Latihan: hitung \(E\) pada posisi maksimum (\(S_2 = 931{,}49\text{ N}\)) untuk kenaikan kecepatan \(c = 1\%\).</p>
  <h4>Batas Cakupan</h4><p>Efek oblikuitas lengan pada effort diabaikan untuk penyederhanaan (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Membandingkan kapasitas aktuasi Hartnell (Bab 5) terhadap Porter (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Mengira governor Hartnell yang ukurannya kecil pasti memiliki effort lebih kecil daripada governor Porter.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir kecukupan effort untuk melawan gaya katup</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan gaya effort peluncur terhadap beban gesek dan gaya fluida yang harus digerakkan pada katup throttle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan apakah governor mampu menggerakkan katup langsung atau membutuhkan servo hidrolik (pilot valve).</p>
  <h4>Poin bahasan</h4><ul><li>Beban katup tipikal: gesekan gland packing + gaya tekanan uap/gas</li><li>Koreksi rasio tuas pengungkit \(L_s / L_v\)</li><li>Syarat penggerak langsung: \(E_{\mathrm{di\ katup}} &gt; F_{\mathrm{gesek\ katup}}\) dengan faktor keamanan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya tersedia di katup: \(E_{\mathrm{katup}} = \frac{L_s}{L_v} E_{\mathrm{sleeve}}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung effort peluncur \(E_{\mathrm{sleeve}}\) pada toleransi kenaikan kecepatan yang diizinkan (misal \(c = 1\%\)). (2) Kalikan dengan keuntungan mekanis tuas \(L_s / L_v\). (3) Bandingkan terhadap gaya tahan total batang katup.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika katup uap memerlukan gaya \(15\text{ N}\) untuk bergeser tetapi effort Porter pada \(c = 1\%\) hanya \(2{,}94\text{ N}\) dengan rasio tuas \(1:1\), maka governor tidak akan bergerak sampai kecepatan naik melebihi \(5\%\)! Solusinya adalah memperbesar beban/pegas atau memakai servo hidrolik. Latihan: tentukan rasio tuas minimal bila \(E_{\mathrm{sleeve}} = 6\text{ N}\) dan gaya tahan katup \(9\text{ N}\).</p>
  <h4>Batas Cakupan</h4><p>Desain detail katup servo hidrolik berada di luar cakupan buku ini (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 10.A–10.C dengan peran katup di Bab 17 dan Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan gaya gesek gland packing katup uap saat memilih ukuran governor.</p>
  </details>

  <details>
  <summary><h3>E. Memeriksa pengaruh penambahan massa terhadap effort</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa memperbesar massa bola \(m\) atau beban tengah \(M\) menaikkan effort secara proporsional.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi efek mengubah \(M\) atau \(m\) terhadap effort dan power governor gravitasi.</p>
  <h4>Poin bahasan</h4><ul><li>Pada Porter: \(E \propto (m + M)\)</li><li>Dampak samping: memperbesar \(M\) juga menaikkan inersia translasi peluncur</li><li>Bandingkan dengan menaikkan kekakuan pegas \(s\) pada Hartnell</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas effort terhadap massa: \(\frac{\partial E}{\partial M} = cg\) (Porter, \(q=1\)) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan target kenaikan effort yang diinginkan. (2) Bagi tambahan effort dengan \(cg\) untuk menghitung tambahan massa \(\Delta M\). (3) Hitung ulang putaran kerja \(N\) karena perubahan \(M\) ikut menaikkan putaran keseimbangan!</p>
  <h4>Contoh &amp; latihan</h4><p>Jika beban mati Porter 10.A dinaikkan dua kali lipat (total \(m+M = 60\text{ kg}\)), effort pada \(c = 1\%\) melonjak dari \(2{,}94\text{ N}\) menjadi \(5{,}89\text{ N}\), namun putaran kerjanya juga ikut naik jika \(m\) tidak disesuaikan. Latihan: jelaskan bagaimana menaikkan effort Porter tanpa mengubah putaran kerja \(N\).</p>
  <h4>Batas Cakupan</h4><p>Optimasi multi-variabel di luar lingkup perhitungan dasar (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 10 dan mengantar ke analisis gesekan peluncur di Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Menggandakan beban mati \(M\) untuk menambah effort tanpa memeriksa kenaikan putaran kerja \(N\) mesin.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Gesekan pada peluncur governor dan daerah mati</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara menyeluruh mekanisme gesekan pada selubung/engsel, cara menghitung lebar pita kecepatan mati (dead band), serta strategi desain untuk menekannya.</p>

  <details>
  <summary><h3>A. Sumber gesekan pada selubung, engsel, dan batang katup</h3></summary>
  <p><strong>Catatan:</strong> Memetakan titik-titik kerugian gesek di sepanjang jalur kinematis dari bola terbang sampai batang katup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi sumber gesekan dominan yang diterjemahkan sebagai gaya ekivalen \(f\) pada peluncur.</p>
  <h4>Poin bahasan</h4><ul><li>Gesekan kering antara peluncur (sleeve) dan poros spindle</li><li>Gesekan pin engsel lengan atas-bawah akibat gaya sentrifugal tinggi</li><li>Gesekan packing/kelenjar pada batang katup throttle</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya gesek ekuivalen total pada peluncur: \(f_{\mathrm{eq}} = f_{\mathrm{sleeve}} + f_{\mathrm{linkage}} + f_{\mathrm{valve,eq}}\) (N) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Daftarkan setiap sambungan geser dan engsel. (2) Konversikan gaya gesek di batang katup ke peluncur lewat rasio tuas. (3) Jumlahkan seluruh komponen untuk memperoleh \(f_{\mathrm{eq}}\) total.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika gesekan selubung \(10\text{ N}\), gesekan ekuivalen engsel \(5\text{ N}\), dan gesekan katup (rasio \(1:1\)) sebesar \(10\text{ N}\), maka total \(f_{\mathrm{eq}} = 25\text{ N}\) selalu melawan arah awal gerak peluncur. Latihan: bila rasio tuas katup diubah sehingga \(L_s / L_v = 2\), berapa gaya gesek ekuivalen katup yang dirasakan peluncur?</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan tribologi pelumas film tipis (milik rumpun Tribologi) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 3.C dan 7.D. Berlanjut ke perhitungan lebar daerah mati di 11.B.</p>
  <h4>Kesalahan umum</h4><p>Hanya memasukkan gesekan pada peluncur dan melupakan gesekan packing katup uap yang sering jauh lebih besar.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung lebar daerah mati kecepatan (dead band)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung \(N_+\), \(N_-\), dan koefisien ketidakpekaan akibat gesekan untuk governor Porter maupun Hartnell.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi rentang kecepatan di mana peluncur tetap diam membeku akibat gesekan \(f\).</p>
  <h4>Poin bahasan</h4><ul><li>Untuk Porter (\(q=1\)): \(N_\pm^2 = \frac{mg + Mg \pm f}{mg} \cdot \frac{895}{h}\)</li><li>Untuk Hartnell: \(S_\pm = S \pm f\) sehingga \(N_\pm\) mengikuti \(\sqrt{S \pm f}\)</li><li>Rumus pendekatan cepat bila \(f\) kecil: \(\frac{N_+ - N_-}{N} \approx \frac{f}{S + Mg}\) (Hartnell)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar daerah mati: \(\Delta N_{\mathrm{dead}} = N_+ - N_-\); koefisien ketidakpekaan \(c_f = \frac{N_+ - N_-}{N}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya beban efektif tanpa gesekan (\(W_{\mathrm{ef}}\)). (2) Hitung \(N_+\) memakai \(W_{\mathrm{ef}} + f\) dan \(N_-\) memakai \(W_{\mathrm{ef}} - f\). (3) Ambil selisihnya dan bagi dengan \(N\) nominal.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Hartnell 5.B (\(S_1 = 532{,}96\text{ N}, M = 0\)) dengan gesekan \(f = 15\text{ N}\): rasio ketidakpekaan di posisi minimum adalah \(\frac{15}{532{,}96} \approx 2{,}81\%\) (sekitar \(8{,}4\text{ rpm}\) di dekat \(300\text{ rpm}\)). Latihan: hitung koefisien ketidakpekaan di posisi maksimum (\(S_2 = 931{,}49\text{ N}\)) untuk gesekan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Gesekan Coulomb konstan diasumsikan tidak bergantung pada kecepatan geser (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 3.C, 7.D, dan 10.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira bahwa nilai koefisien ketidakpekaan akibat gesekan bernilai sama di posisi \(r_1\) dan \(r_2\) pada Hartnell.</p>
  </details>

  <details>
  <summary><h3>C. Dampak histeresis pada grafik kecepatan terhadap posisi peluncur</h3></summary>
  <p><strong>Catatan:</strong> Memvisualisasikan dua jalur kurva terpisah (kurva naik versus kurva turun) yang membentuk loop histeresis akibat gesekan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membaca dan menggambar loop histeresis antara putaran naik dan putaran turun pada pengujian governor.</p>
  <h4>Poin bahasan</h4><ul><li>Jalur atas (\(N_+\)): saat kecepatan dinaikkan perlahan dari nol</li><li>Jalur bawah (\(N_-\)): saat kecepatan diturunkan perlahan dari maksimum</li><li>Garis nominal tanpa gesekan tepat berada di tengah kedua kurva</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lebar horizontal loop histeresis pada tinggi \(s\) tetap: \(N_+(s) - N_-(s)\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Plot kurva putaran naik \(N_+(s)\) untuk beberapa posisi peluncur. (2) Plot kurva putaran turun \(N_-(s)\) pada posisi yang sama. (3) Ukur jarak horizontal antara kedua kurva sebagai indikator langsung besarnya gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat menguji governor di laboratorium, pada posisi peluncur \(s = 20\text{ mm}\), putaran naik terbaca \(212\text{ rpm}\) dan putaran turun terbaca \(196\text{ rpm}\). Putaran ideal tanpa gesekan ditaksir sekitar \(204\text{ rpm}\) dengan pita mati \(\pm 8\text{ rpm}\). Latihan: taksir koefisien ketidakpekaan dari pembacaan laboratorium tersebut.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran getaran atau akusitik pin yang aus berada di ranah Pemeliharaan Mesin (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan data eksperimen laboratorium ke teori 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap perbedaan pembacaan naik dan turun adalah kesalahan operator, bukan efek fisik gesekan.</p>
  </details>

  <details>
  <summary><h3>D. Menekan daerah mati melalui desain effort tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa memperbesar gaya aktif governor (\(S\) atau \(M\)) secara relatif mengecilkan pengaruh gesekan tetap \(f\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan dua strategi menekan daerah mati: mengurangi \(f\) atau memperbesar gaya pengendali.</p>
  <h4>Poin bahasan</h4><ul><li>Strategi 1: bantalan bola/jarum pada pin dan pelumasan teratur (menekan \(f\))</li><li>Strategi 2: menggunakan governor berpegas dengan gaya tekan \(S\) besar (menekan rasio \(f/S\))</li><li>Perbandingan \(\frac{f}{S}\) pada Watt vs. Porter vs. Hartnell</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio gangguan gesekan: \(\eta_f = \frac{f}{W_{\mathrm{ef}}}\) (makin kecil makin baik) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur gaya gesek \(f\) dan gaya efektif \(W_{\mathrm{ef}}\). (2) Evaluasi rasio \(f / W_{\mathrm{ef}}\). (3) Jika melampaui \(2\%\text{–}3\%\), perbaiki pelumasan/bantalan atau tingkatkan kapasitas gaya governor.</p>
  <h4>Contoh &amp; latihan</h4><p>Gesekan sebesar \(10\text{ N}\) menghasilkan ketidakpekaan \(33\%\) pada governor Watt ringan (\(W_{\mathrm{ef}} = 30\text{ N}\)), \(4\%\) pada Porter (\(W_{\mathrm{ef}} = 250\text{ N}\)), dan hanya \(1{,}25\%\) pada Hartnell (\(W_{\mathrm{ef}} = 800\text{ N}\))! Latihan: hitung pengurangan lebar daerah mati jika bantalan bola berhasil memangkas \(f\) dari \(20\text{ N}\) menjadi \(4\text{ N}\) pada Hartnell \(S = 500\text{ N}\).</p>
  <h4>Batas Cakupan</h4><p>Detail pemilihan jenis bantalan bola mengacu pada rumpun Elemen Mesin (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 10.C dan 11.B.</p>
  <h4>Kesalahan umum</h4><p>Menambah massa beban mati \(M\) semata tanpa mengecek kenaikan gesekan normal di pin engsel.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas toleransi gesekan pada pengoperasian harian</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist cepat untuk mendeteksi gejala gesekan berlebih dari perilaku mesin di lapangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali tanda-tanda governor macet/bergesek tinggi seperti kecepatan ‘meloncat’ atau droop terlalu lebar.</p>
  <h4>Poin bahasan</h4><ul><li>Gejala 1: putaran tidak kembali ke nilai awal saat beban dilepas perlahan</li><li>Gejala 2: gerakan katup patah-patah (stick-slip)</li><li>Tindakan tindak lanjut: inspeksi gemuk kering (lihat Bab 20)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas praktis daerah mati pada generator stasioner mekanis: idealnya \(c_f &lt; 1\%\text{–}2\%\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat putaran saat beban naik ke \(50\%\) lalu turun kembali ke \(50\%\). (2) Bila selisih putaran melampaui toleransi \(2\%\), jadwalkan pemeriksaan peluncur. (3) Bersihkan karat/gemuk kering dan uji ulang kurva naik-turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada genset diesel \(1500\text{ rpm}\), selisih putaran kembali sebesar \(60\text{ rpm}\) (\(4\%\)) saat beban kembali ke titik sama merupakan indikasi kuat adanya gesekan berlebih atau keausan pin di mekanisme governor. Latihan: sebutkan perbedaan gejala antara governor yang <em>bergesek tinggi</em> versus governor yang <em>terlalu peka</em>.</p>
  <h4>Batas Cakupan</h4><p>Prosedur pembongkaran dan pembersihan peluncur dijelaskan pada Bab 20 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 11 dan mengantar ke Bab 12 (Kesalahan konseptual kestabilan).</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan keluhan putaran meloncat dengan mengencangkan pegas secara acak sebelum memeriksa kebersihan peluncur.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Kesalahan menyamakan kenaikan putaran bebas dengan kestabilan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membongkar miskonsepsi umum di lapangan dan perancangan: membedakan kenaikan putaran tanpa beban (speed droop) dari kestabilan dinamis, margin hunting, dan batas keamanan overspeed.</p>

  <details>
  <summary><h3>A. Membedakan speed droop normal dari tanda kerusakan</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa turunnya kecepatan dari beban nol ke beban penuh adalah sifat normal dan sehat pada governor stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu meyakinkan operator mengapa putaran mesin \(3\%\text{–}5\%\) lebih tinggi saat beban nol justru dibutuhkan bagi kestabilan mekanis.</p>
  <h4>Poin bahasan</h4><ul><li>Posisi peluncur tertinggi (katup tertutup) membutuhkan \(N_{\mathrm{NL}}\) lebih tinggi</li><li>Posisi peluncur terendah (katup terbuka) beroperasi pada \(N_{\mathrm{FL}}\) lebih rendah</li><li>Kesalahan menafsirkan \(N_{\mathrm{NL}} &gt; N_{\mathrm{FL}}\) sebagai pegas lemah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Speed droop normal: \(\%\text{Droop} = \frac{N_{\mathrm{NL}} - N_{\mathrm{FL}}}{N_{\mathrm{FL}}} \times 100\%\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur putaran saat beban nol (\(N_{\mathrm{NL}}\)) dan saat beban penuh (\(N_{\mathrm{FL}}\)). (2) Hitung persentase droop. (3) Bila berada pada kisaran \(3\%\text{–}5\%\), nyatakan normal; jangan menyetel pegas mendekati \(0\%\) droop.</p>
  <h4>Contoh &amp; latihan</h4><p>Generator \(1500\text{ rpm}\) beban penuh yang berputar \(1560\text{ rpm}\) saat beban nol memiliki droop \(4{,}0\%\) — tepat sesuai standar stabilitas governor mekanis! Latihan: hitung persentase droop bila \(N_{\mathrm{NL}} = 1045\text{ rpm}\) dan \(N_{\mathrm{FL}} = 1000\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Uji droop formal langkah demi langkah diperdalam pada Bab 19 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 7.E dan 8.A. Berlanjut ke perbedaan overshoot di 12.B.</p>
  <h4>Kesalahan umum</h4><p>Mengendurkan atau mengganti pegas demi memaksa \(N_{\mathrm{NL}} = N_{\mathrm{FL}}\) tanpa menyadari itu memicu kondisi isokronis/hunting.</p>
  </details>

  <details>
  <summary><h3>B. Membedakan kenaikan putaran sementara (overshoot) dari stabilitas tunak</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan lonjakan kecepatan sesaat setelah pelepasan beban dari kecepatan tunak akhir (\(N_{\mathrm{NL}}\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan respons transien (overshoot) dari respons tunak (droop) pada grafik kecepatan terhadap waktu \(N(t)\).</p>
  <h4>Poin bahasan</h4><ul><li>Overshoot transien akibat kelambanan respons governor dan inersia roda gila</li><li>Peran roda gila memperkecil lonjakan sesaat selama katup belum menutup</li><li>Kecepatan kembali turun dan menetap di \(N_{\mathrm{NL}}\) pada sistem stabil</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persentase overshoot: \(\%OS = \frac{N_{\mathrm{puncak}} - N_{\mathrm{NL}}}{N_{\mathrm{NL}}} \times 100\%\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lepas beban secara mendadak dan rekam kurva \(N(t)\). (2) Tandai puncak tertinggi \(N_{\mathrm{puncak}}\) dan nilai tunak akhir \(N_{\mathrm{NL}}\). (3) Evaluasi apakah osilasi mereda cepat menuju \(N_{\mathrm{NL}}\) atau bertahan terus (hunting).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila beban penuh dilepas pada generator \(1500\text{ rpm}\), kecepatan sempat melonjak ke \(1650\text{ rpm}\) selama \(0{,}5\text{ s}\) lalu turun tenang dan menetap di \(1560\text{ rpm}\): overshoot transien adalah \(5{,}8\%\), droop tunak \(4{,}0\%\), dan governor tetap <strong>stabil</strong>. Latihan: gambarkan dua kurva \(N(t)\) yang memiliki droop sama (\(4\%\)) namun satu teredam baik dan satu mengalami hunting.</p>
  <h4>Batas Cakupan</h4><p>Analisis numerik transien governor berbasis persamaan diferensial berada di rumpun Sistem Kendali (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali Buku 52 (roda gila) dengan Bab 8.B dan 12.A.</p>
  <h4>Kesalahan umum</h4><p>Mengklaim governor rusak atau tidak stabil hanya karena terjadi satu lonjakan kecepatan singkat saat beban dilepas total.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa governor yang terlalu kaku tetap bisa gagal meredam</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa memiliki droop lebar (\(10\%\text{–}15\%\)) tidak otomatis menjamin mutu regulasi jika respons lambat atau gesekan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan kestabilan statis yang terlalu lebar (droop berlebihan) dari kualitas kendali kecepatan mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Droop terlalu besar membuat kecepatan jatuh drastis saat beban penuh</li><li>Pegas terlalu kaku menurunkan effort relatif per persen perubahan kecepatan</li><li>Batas atas droop praktis untuk mesin stasioner umum</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang droop terlalu lebar (\(&gt; 8\%\text{–}10\%\)) merusak regulasi frekuensi/daya beban (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek droop terukur terhadap kebutuhan beban (misal pompa vs. generator listrik). (2) Pastikan droop tidak terlalu sempit (\(&lt; 2\%\)) dan tidak terlalu lebar (\(&gt; 8\%\)). (3) Sesuaikan kekakuan pegas \(s\) bila droop di luar rentang kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah genset listrik berputar \(1500\text{ rpm}\) saat beban nol tetapi jatuh ke \(1320\text{ rpm}\) saat beban penuh (droop \(13{,}6\%\)), frekuensi listrik merosot ke \(44\text{ Hz}\) — berbahaya bagi motor induksi meski secara statis governor sangat ‘stabil’! Latihan: sebutkan dampak operasional jika pegas governor diganti terlalu kaku tanpa menaikkan putaran awal.</p>
  <h4>Batas Cakupan</h4><p>Standar regulasi frekuensi grid listrik nasional dibahas di bidang Kelistrikan (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menyeimbangkan perspektif Bab 8 dan Bab 7.E.</p>
  <h4>Kesalahan umum</h4><p>Mengira makin besar penurunan kecepatan saat dibebani berarti makin baik mutu governornya.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan kenaikan putaran akibat tuas katup terlepas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahaya runway/overspeed apabila kenaikan putaran terus berlanjut melewati \(N_{\mathrm{NL}}\) tanpa titik henti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan kenaikan putaran stabil (terbatas) dari kondisi lepas kendali (runaway) akibat kegagalan mekanis.</p>
  <h4>Poin bahasan</h4><ul><li>Tanda bahaya: \(N(t)\) terus menanjak tanpa mendatar</li><li>Penyebab: sabuk penggerak putus, katup macet terbuka, atau pegas patah</li><li>Kewajiban prosedur penghentian darurat (emergency shutdown)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator runaway: \(\frac{dN}{dt} &gt; 0\) berkelanjutan melampaui \(N_{\mathrm{trip}}\) (umumnya \(110\%\text{–}115\% N_{\mathrm{rated}}\)) (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pantau kecepatan sesaat setelah pelepasan beban. (2) Bila kecepatan tidak mulai turun dalam waktu reaksi normal dan melewati batas \(N_{\mathrm{trip}}\), aktifkan katup penutup darurat (overspeed trip). (3) Jangan mendekati bidang putar roda gila saat kondisi overspeed.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel \(1500\text{ rpm}\) yang kecepatan bebasnya menembus \(1800\text{ rpm}\) (\(120\%\)) dan masih naik bukanlah droop tinggi, melainkan runaway yang berisiko merusak rotor. Latihan: sebutkan dua pemicu mekanis yang bisa menyebabkan runaway pada governor Hartnell.</p>
  <h4>Batas Cakupan</h4><p>Desain perangkat overspeed trip elektronik/sentrifugal khusus berada di modul keselamatan turbin (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali peringatan keselamatan 1.E dengan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menahan lonjakan runaway secara manual dengan tangan pada lengan peluncur yang sedang berputar cepat.</p>
  </details>

  <details>
  <summary><h3>E. Checklist diagnostik: droop normal vs. hunting vs. runaway</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel diagnosis cepat tiga kondisi perilaku putaran bebas untuk operator dan teknisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengklasifikasikan gejala gangguan kecepatan berdasarkan pembacaan \(N_{\mathrm{NL}}\), \(N_{\mathrm{FL}}\), dan bentuk kurva \(N(t)\).</p>
  <h4>Poin bahasan</h4><ul><li>Matriks gejala: droop normal, droop terlalu lebar, gesekan tinggi, hunting, runaway</li><li>Parameter pengamatan utama: selisih \(\%\), amplitudo osilasi, dan arah laju</li><li>Tindakan koreksi pertama yang aman</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Klasifikasi 5 kondisi berbasis \((N_{\mathrm{NL}}, N_{\mathrm{FL}}, \text{osilasi}, dN/dt)\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur kecepatan tunak beban nol dan beban penuh. (2) Amati apakah kecepatan diam atau berosilasi periodik. (3) Cocokkan gejala dengan tabel diagnosis sebelum menyetel mur pegas atau katup dashpot.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kecepatan stabil tetapi jatuh \(12\%\) saat beban penuh, diagnosisnya droop terlalu lebar (cek kekakuan pegas); jika berayun \(\pm 4\%\) terus-menerus, diagnosisnya hunting (cek redaman dashpot / sensitivitas); jika menanjak tanpa henti, segera lakukan emergency stop. Latihan: tentukan diagnosis untuk mesin yang menunjukkan \(N_{\mathrm{NL}} = 1545\text{ rpm}\) stabil, \(N_{\mathrm{FL}} = 1500\text{ rpm}\) stabil, dan kembali ke \(1545\text{ rpm}\) saat beban dilepas.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 12 dan mengantar ke perbandingan terhadap kendali elektronik di Bab 13 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menjadi acuan diagnostik lapangan bagi Bab 19 dan Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Mengubah setelan pegas secara acak sebelum memastikan apakah masalah berupa gesekan atau droop.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Hubungan governor mekanis dengan kendali kecepatan elektronik</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan batas kompetensi Buku 53 terhadap pengendali kecepatan elektronik/modern (ECD, PLC, PID) yang menjadi milik rumpun Teori Sistem Kendali.</p>

  <details>
  <summary><h3>A. Posisi governor mekanis dalam sejarah dan sistem modern</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa governor mekanis tetap penting sebagai dasar fisika umpan balik dan sistem cadangan andal tanpa daya listrik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami kapan governor mekanis murni masih dipilih dibanding governor elektronik.</p>
  <h4>Poin bahasan</h4><ul><li>Keunggulan mekanis: bekerja tanpa pasokan listrik eksternal (self-powered)</li><li>Ketahanan terhadap gangguan elektromagnetik dan lingkungan ekstrem</li><li>Peran sebagai batas pengaman mekanis (overspeed backup)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan keandalan dasar: sensor mekanis-sentrifugal versus sensor elektronik-magnetik (pickup) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah lokasi instalasi memiliki sumber daya listrik kontrol yang andal. (2) Tinjau toleransi regulasi kecepatan yang diminta beban. (3) Pilih mekanis untuk kesederhanaan/mandiri atau elektronik untuk presisi tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pompa irigasi diesel di daerah terpencil atau mesin stasioner kecil tetap memakai governor sentrifugal pegas karena tidak memerlukan baterai atau papan kontrol untuk menjaga kecepatan aman. Latihan: sebutkan dua skenario industri di mana governor elektronik wajib menggantikan governor mekanis murni.</p>
  <h4>Batas Cakupan</h4><p>Tidak merancang rangkaian PCB, sensor Hall-effect, atau algoritma PID digital (rumpun Sistem Kendali) (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Memperjelas Batas Cakupan Buku 53 sesuai daftar induk seri.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua prinsip keseimbangan dan hunting dari governor mekanis tidak relevan lagi pada sistem modern.</p>
  </details>

  <details>
  <summary><h3>B. Analogi komponen mekanis terhadap diagram blok kendali</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bola terbang, pegas, peluncur, dan dashpot ke istilah modern: sensor, setpoint, aktuator, dan peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali padanan setiap elemen governor mekanis pada diagram blok umpan balik tertutup.</p>
  <h4>Poin bahasan</h4><ul><li>Bola terbang \(mr\omega^2\) \(\leftrightarrow\) sensor kecepatan (speed transducer)</li><li>Pegas + kompresi awal \(c_0\) \(\leftrightarrow\) referensi kecepatan (setpoint) &amp; penguatan</li><li>Peluncur + tuas katup \(\leftrightarrow\) komparator kesalahan dan aktuator</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Diagram blok loop tertutup mekanis: Setpoint (pegas) \(\to\) Error \(\to\) Aktuator (peluncur/katup) \(\to\) Mesin (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi besaran keluar (kecepatan poros \(N\)). (2) Lacak jalur umpan balik melalui penggerak poros ke bola terbang. (3) Cocokkan gaya pegas sebagai gaya referensi pembanding di peluncur.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem kendali modern, memutar mur kompresi awal pada governor Hartnell setara secara fungsional dengan memutar potensiometer setpoint kecepatan pada panel kontrol elektronik. Latihan: pasangkan elemen <code>dashpot</code> dan <code>dead band gesekan</code> dengan istilah padanannya dalam sistem kendali.</p>
  <h4>Batas Cakupan</h4><p>Transformasi Laplace dan fungsi alih (transfer function) penuh menjadi milik rumpun Sistem Kendali (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 53 dengan Bab 17 (umpan balik mekanis murni) dan mata kuliah Sistem Kendali.</p>
  <h4>Kesalahan umum</h4><p>Mengira sistem umpan balik tertutup baru muncul setelah ditemukannya elektronik digital.</p>
  </details>

  <details>
  <summary><h3>C. Mengapa governor mekanis tidak mampu mencapai zero steady-state error</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara intuitif mengapa governor mekanis bersifat pengendali proporsional (P-only) sehingga selalu memerlukan droop.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami alasan fundamental mengapa sistem mekanis murni butuh selisih kecepatan agar posisi katup berubah.</p>
  <h4>Poin bahasan</h4><ul><li>Korelasi satu-satu: bukaan katup baru hanya bisa dipertahankan bila posisi \(r\) bergeser</li><li>Pergeseran \(r\) pada governor stabil menuntut perubahan kecepatan \(N\)</li><li>Perbandingan terhadap pengendali elektronik PI yang memiliki aksi integral</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Aksi proporsional murni (P): \(\Delta y_{\mathrm{katup}} \propto \Delta N\) (droop wajib \(\neq 0\)) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Nyatakan perubahan bukaan katup sebagai fungsi posisi peluncur \(\Delta s\). (2) Hubungkan \(\Delta s\) ke perubahan kecepatan \(\Delta N\) melalui kekakuan pegas. (3) Simpulkan bahwa \(\Delta y_{\mathrm{katup}} \neq 0\) mengharuskan \(\Delta N \neq 0\).</p>
  <h4>Contoh &amp; latihan</h4><p>Agar katup uap terbuka lebih lebar saat beban naik, peluncur wajib turun; pada governor stabil, peluncur hanya mau turun jika kecepatan mesin sedikit lebih rendah dari kecepatan beban nol. Latihan: jelaskan secara singkat mengapa kendali PI elektronik bisa mengembalikan kecepatan ke tepat \(1500\text{ rpm}\) di semua beban.</p>
  <h4>Batas Cakupan</h4><p>Penurunan matematis error keadaan tunak (steady-state error) berada di rumpun Teori Sistem Kendali (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Memperkuat penjelasan droop (Bab 12.A) dan isokronisme (Bab 9).</p>
  <h4>Kesalahan umum</h4><p>Berusaha menghilangkan droop mekanis secara paksa karena membandingkannya langsung dengan genset elektronik isokronis.</p>
  </details>

  <details>
  <summary><h3>D. Batas kecepatan respons dan presisi: mekanis vs. elektronik</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan performa tipikal regulasi kecepatan, waktu tunda, dan sensitivitas lingkungan antara kedua teknologi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membuat tabel pembanding 4 parameter antara governor mekanis sentrifugal dan governor elektronik.</p>
  <h4>Poin bahasan</h4><ul><li>Regulasi droop: mekanis \(3\%\text{–}5\%\) vs. elektronik \(0\%\text{–}0{,}5\%\)</li><li>Kebutuhan daya bantu: mekanis tidak perlu vs. elektronik butuh catu daya</li><li>Fleksibilitas penyesuaian: mekanis bongkar/setel pegas vs. elektronik parameter perangkat lunak</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan spesifikasi umum (typical engineering benchmark) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tulis empat baris kriteria (akurasi, daya bantu, respons transien, perawatan). (2) Bandingkan profil mekanis (Hartnell/Porter) versus elektronik. (3) Catat bahwa keduanya sering digabungkan dalam sistem pembangkit kritis.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk sinkronisasi dua generator listrik paralel ke jaringan modern, governor elektronik mengatur frekuensi jauh lebih halus (\(\pm 0{,}1\text{ Hz}\)), sedangkan governor mekanis tetap dipasang sebagai proteksi overspeed independen. Latihan: tentukan jenis governor paling sesuai untuk traktor pertanian kecil vs. generator turbin uap pembangkit kota.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas konfigurasi droop-sharing paralel multi-genset elektronik secara rinci (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Melengkapi evaluasi pemilihan di Bab 5.F dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menilai satu teknologi selalu unggul di segala aspek tanpa mempertimbangkan kesederhanaan, biaya, dan kemandirian daya.</p>
  </details>

  <details>
  <summary><h3>E. Penegasan batas cakupan buku terhadap kontrol lanjut</h3></summary>
  <p><strong>Catatan:</strong> Merangkum daftar topik yang secara sengaja diserahkan kepada buku-buku di rumpun Sistem Kendali dan Termofluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui dengan jelas peta lanjutan apabila ingin mendalami governor hidrolik atau kontrol otomatis modern.</p>
  <h4>Poin bahasan</h4><ul><li>Topik dalam Buku 53: Watt, Porter, Proell, Hartnell, sifat statis, effort, gesekan, droop</li><li>Topik di luar Buku 53: governor hidrolik flyweight-pilot lanjutan, PID digital, fuzzy logic</li><li>Peta sambungan ke rumpun Teori Sistem Kendali dan Motor Bakar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan resmi Buku 53 pada seri Kinematika dan Dinamika Mesin.</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tinjau pertanyaan desain yang dihadapi. (2) Bila masih menyangkut keseimbangan gaya bola-lengan-pegas, gunakan Buku 53. (3) Bila melibatkan fungsi alih, aktuator hidrolik servo, atau kode mikrokontroler, rujuk rumpun Teori Sistem Kendali.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh: menghitung kekakuan pegas Hartnell untuk rentang \(400\text{–}420\text{ rpm}\) sepenuhnya cakupan Buku 53; menyetel konstanta \(K_p, K_i, K_d\) pada aktuator throttle elektronik milik rumpun Sistem Kendali. Latihan: klasifikasikan tiga kasus masalah kecepatan mesin apakah masuk ke Buku 53, Buku 52, atau Sistem Kendali.</p>
  <h4>Batas Cakupan</h4><p>Subbab ini berfungsi sebagai penanda batas disiplin resmi (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 13 dan mengantar ke studi penutup Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan persamaan PID digital ke dalam perhitungan keseimbangan mekanis governor Watt/Porter.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi perbandingan: governor mesin uap kecil dan diesel stasioner</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan penerapan keempat jenis governor secara nyata pada mesin uap putaran rendah dan mesin diesel stasioner putaran menengah-tinggi dalam satu kajian penutup teori.</p>

  <details>
  <summary><h3>A. Karakteristik beban dan kecepatan mesin uap kecil</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis profil putaran rendah (\(60\text{–}150\text{ rpm}\)) dan sifat perubahan beban pada mesin uap piston klasik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan kecocokan governor Watt, Porter, atau Proell untuk mesin uap berkecepatan rendah.</p>
  <h4>Poin bahasan</h4><ul><li>Rentang kecepatan kerja \(60\text{–}150\text{ rpm}\) memberi \(\Delta h\) besar</li><li>Katup throttle uap berukuran besar butuh effort memadai (keunggulan Porter)</li><li>Pemasangan vertikal selaras dengan tinggi ruang mesin</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Data kasus mesin uap kecil: \(N = 80\text{–}120\text{ rpm}\); katup kupu-kupu/uap mekanis (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa rentang putaran kerja mesin uap. (2) Uji tinggi \(h = 895/N^2\) untuk Watt; bila terlalu kecil di atas \(90\text{ rpm}\), beralih ke Porter/Proell. (3) Pastikan effort peluncur melampaui gaya gesek kelenjar katup uap.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin uap \(100\text{ rpm}\), governor Watt hanya memiliki tinggi \(h = 89{,}5\text{ mm}\) (sangat pendek), sedangkan Porter dengan \(M/m = 5\) memiliki tinggi \(h = 537\text{ mm}\) yang jauh lebih mudah dipasang dan memberi effort 6 kali lebih besar. Latihan: hitung tinggi governor Watt vs. Porter (\(M = 12\text{ kg}, m = 3\text{ kg}\)) pada mesin uap \(120\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas termodinamika ekspansi uap dalam silinder (ranah Termofluida) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Mensintesis Bab 2, 3, dan 4 ke aplikasi historis-praktis nyata.</p>
  <h4>Kesalahan umum</h4><p>Memilih governor Watt tanpa menghitung apakah tingginya masih memadai di atas \(90\text{ rpm}\).</p>
  </details>

  <details>
  <summary><h3>B. Karakteristik beban dan kecepatan mesin diesel stasioner</h3></summary>
  <p><strong>Catatan:</strong> Menelaah kebutuhan kekompakan, kecepatan \(600\text{–}1500\text{ rpm}\), dan penggerak rak bahan bakar pada mesin diesel stasioner.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa governor berpegas (Hartnell) mendominasi mesin diesel mekanis stasioner.</p>
  <h4>Poin bahasan</h4><ul><li>Putaran kerja tinggi (\(600\text{–}1500\text{ rpm}\)) membuat beban mati gravitasi tidak praktis</li><li>Kebutuhan pemasangan horizontal langsung di ujung poros nok (camshaft)</li><li>Respons cepat saat beban genset atau pompa berubah drastis</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Data kasus diesel stasioner: \(N = 1000\text{ rpm}\), droop \(4\%\) (\(980\text{–}1020\text{ rpm}\)) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung putaran kerja governor (sering \(0{,}5 \times\) putaran poros engkol bila digerakkan camshaft). (2) Gunakan persamaan Hartnell (Bab 5) untuk menentukan gaya pegas dan kekakuan \(s\). (3) Pastikan orientasi pemasangan kompak di dalam rumah pompa injeksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin diesel berputar \(1000\text{ rpm}\) dan poros governor digerakkan pada rasio \(1:2\) (\(500\text{ rpm}\)), governor Hartnell dapat dirancang dalam ruang diameter kurang dari \(200\text{ mm}\), sedangkan Porter sepadan memerlukan beban mati puluhan kilogram. Latihan: hitung massa beban mati \(M\) yang diperlukan Porter (\(m = 1\text{ kg}, h = 0{,}15\text{ m}\)) jika dipaksakan bekerja pada \(500\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Detail injeksi bahan bakar bertekanan tinggi dibahas pada rumpun Motor Bakar (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Mensintesis Bab 5 dan Bab 8 ke aplikasi diesel stasioner.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan rasio roda gigi penggerak antara poros engkol mesin dan poros governor.</p>
  </details>

  <details>
  <summary><h3>C. Matriks perbandingan Watt, Porter, Proell, dan Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pembanding 4 tipe governor berdasarkan jenis gaya pemulih, rentang \(N\), ukuran, effort, dan orientasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih satu dari empat jenis governor untuk sembarang spesifikasi mesin berdasarkan kriteria terukur.</p>
  <h4>Poin bahasan</h4><ul><li>Baris kriteria: Gaya pemulih, Rentang \(N\) praktis, Orientasi, Effort relatif, Sensitivitas</li><li>Keunggulan khusus Proell pada kecepatan menengah-rendah</li><li>Keunggulan khusus Hartnell pada kecepatan tinggi dan beban bergerak</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks keputusan 4 governor inti: Watt, Porter, Proell, Hartnell (Khurmi &amp; Gupta, 2005; Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan putaran kerja governor dan ruang pemasangan. (2) Saring tipe yang memenuhi orientasi (vertikal vs. bebas). (3) Bandingkan massa/ukuran serta effort untuk menetapkan pilihan akhir.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila mesin stasioner berjalan vertikal di \(150\text{ rpm}\) dan menuntut kepekaan tinggi dengan massa bola ringan, <strong>Proell</strong> mengungguli Porter; bila berjalan di \(800\text{ rpm}\) pada posisi horizontal, <strong>Hartnell</strong> menjadi satu-satunya pilihan dari keempat model. Latihan: pilih tipe governor paling tepat untuk (a) mesin uap tua \(65\text{ rpm}\), (b) generator diesel \(900\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak memasukkan varian lanjutan seperti governor Pickering atau Hartung (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh materi perbandingan Bab 2–5.</p>
  <h4>Kesalahan umum</h4><p>Memilih governor hanya berdasarkan kesederhanaan rumus tanpa melihat rentang putaran operasionalnya.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi kecukupan daya dan droop pada kedua studi kasus</h3></summary>
  <p><strong>Catatan:</strong> Menjalankan uji silang effort, daerah mati gesekan, dan persentase droop untuk studi kasus mesin uap dan diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengecek apakah governor yang dipilih memenuhi batas regulasi kecepatan dan mengatasi gesekan katup.</p>
  <h4>Poin bahasan</h4><ul><li>Uji rasio \(f / W_{\mathrm{ef}} &lt; 2\%\)</li><li>Uji effort \(E &gt; F_{\mathrm{katup}}\) pada fraksi perubahan kecepatan desain</li><li>Uji margin stabilitas \(s &gt; s_{\mathrm{iso}}\) pada Hartnell</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga gerbang verifikasi: \(\%\text{Droop}\), \(c_f\), dan \(E_{\mathrm{katup}}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung droop dari \(N_1, N_2\). (2) Hitung daerah mati dari gesekan ekuivalen \(f\). (3) Pastikan effort tersedia melebihi tahanan katup sebelum menyetujui desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada studi mesin diesel \(1000\text{ rpm}\) (droop \(4\%\)), jika gesekan rak bahan bakar ekuivalen \(f = 5\text{ N}\) dan gaya pegas minimum \(S_1 = 400\text{ N}\), daerah mati gesekan hanya \(1{,}25\%\) (jauh di bawah droop \(4\%\)), sehingga regulasi berjalan halus. Latihan: sebutkan tindakan perbaikan jika daerah mati mencapai \(3{,}5\%\) pada droop desain \(4\%\).</p>
  <h4>Batas Cakupan</h4><p>Pengujian fisik di atas bangku uji mesin tidak dicakup dalam dokumen blueprint ini (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menjadi model verifikasi untuk Bab 18 (turbin air) dan Bab 19 (uji droop).</p>
  <h4>Kesalahan umum</h4><p>Menyetujui desain hanya karena \(N_{\mathrm{mid}}\) sudah cocok tanpa memeriksa rasio daerah mati terhadap droop.</p>
  </details>

  <details>
  <summary><h3>E. Merangkum rekomendasi pemilihan awal bagi perancang</h3></summary>
  <p><strong>Catatan:</strong> Menyusun alur keputusan ringkas 3 langkah untuk memilih dan mengukur dimensi awal governor mekanis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan pemilihan tipe governor dalam satu paragraf teknis yang ringkas dan dapat dipertanggungjawabkan.</p>
  <h4>Poin bahasan</h4><ul><li>Input wajib: \(N_{\mathrm{rated}}\), rasio penggerak, droop target, ruang &amp; orientasi, gaya tahan katup</li><li>Langkah seleksi tipe governor</li><li>Rencana verifikasi pasca-desain (uji droop dan inspeksi gesekan)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Alur seleksi: Spesifikasi mesin \(\to\) Pilihan tipe (14.C) \(\to\) Dimensi &amp; pegas \(\to\) Verifikasi 3 gerbang (14.D) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan lima data input wajib mesin. (2) Pilih tipe governor sesuai matriks 14.C. (3) Lakukan perhitungan dimensi dan tutup dengan verifikasi 14.D.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin pompa air stasioner \(180\text{ rpm}\) vertikal dengan gaya tahan katup sedang, perancang memilih Porter atau Proell lalu memeriksa langkah peluncur dan effort pada \(c = 1\%\). Latihan: tulis rekomendasi singkat pemilihan governor untuk mesin giling padi diesel \(750\text{ rpm}\) yang dipasang mendatar.</p>
  <h4>Batas Cakupan</h4><p>Menutup kelompok teori &amp; perbandingan Bab 1–14 sebelum masuk ke latihan hitung Bab 15–16.</p>
  <h4>Keterkaitan</h4><p>Pintu masuk ke rangkaian latihan dan kajian terapan Bab 15–21.</p>
  <h4>Kesalahan umum</h4><p>Merancang governor tanpa meminta informasi gaya tahan maksimum katup dari tim pembuat katup.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Latihan menghitung tinggi governor Watt dari putaran kerja target</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu latihan terstruktur perhitungan tinggi \(h\), perubahan \(\Delta h\), langkah peluncur, serta perbandingan batas desain pada governor Watt.</p>

  <details>
  <summary><h3>A. Latihan langsung: menentukan tinggi h dari target N</h3></summary>
  <p><strong>Catatan:</strong> Melatih penggunaan rumus \(h = 895/N^2\) pada rentang kecepatan rendah \(50\text{–}90\text{ rpm}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tinggi governor Watt dalam meter dan milimeter tanpa galat satuan.</p>
  <h4>Poin bahasan</h4><ul><li>Konversi ketelitian hasil ke milimeter (\(1\text{ m} = 1000\text{ mm}\))</li><li>Uji kasus \(N = 50, 60, 75, 90\text{ rpm}\)</li><li>Verifikasi balik \(N = \sqrt{895/h}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(h = \frac{895}{N^2}\text{ m}\) dan \(N = \sqrt{\frac{895}{h}}\text{ rpm}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kuadratkan target putaran \(N\) (rpm). (2) Bagi \(895\) dengan \(N^2\). (3) Kalikan \(1000\) untuk melaporkan dalam milimeter, lalu cek balik \(\sqrt{895/h} \approx N\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk target \(N = 50\text{ rpm}\), \(h = \frac{895}{2500} = 0{,}3580\text{ m} = 358{,}0\text{ mm}\); untuk \(N = 90\text{ rpm}\), \(h = \frac{895}{8100} \approx 0{,}1105\text{ m} = 110{,}5\text{ mm}\). Latihan: hitung tinggi governor Watt untuk \(N = 55\text{ rpm}\), \(N = 70\text{ rpm}\), dan \(N = 85\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan ini hanya berlaku untuk governor Watt ideal tanpa beban mati tengah (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Melatih langsung Bab 2.B.</p>
  <h4>Kesalahan umum</h4><p>Memakai \(g = 10\text{ m/s}^2\) lalu membandingkan langsung dengan nilai baku \(895\) (berbasis \(g = 9{,}81\text{ m/s}^2\)).</p>
  </details>

  <details>
  <summary><h3>B. Latihan balik: mencari putaran N dari tinggi dan panjang lengan</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan putaran kerja \(N\) ketika diketahui panjang lengan \(L\) dan radius putar \(r\) (atau sudut \(\alpha\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung \(h = \sqrt{L^2 - r^2}\) atau \(h = L\cos\alpha\) lalu menurunkannya ke rpm.</p>
  <h4>Poin bahasan</h4><ul><li>Pencarian \(h\) lewat teorema Pythagoras atau kosinus sudut</li><li>Uji kasus pivot pada poros versus pivot offset \(e\)</li><li>Cek syarat geometris wajib \(r &lt; L\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(h = \sqrt{L^2 - r^2}\); \(N = \sqrt{\frac{895}{h}}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan satuan \(L\) dan \(r\) dalam meter dan \(r &lt; L\). (2) Hitung tinggi vertikal \(h = \sqrt{L^2 - r^2}\). (3) Masukkan \(h\) ke \(N = \sqrt{895/h}\) untuk memperoleh rpm.</p>
  <h4>Contoh &amp; latihan</h4><p>Lengan \(L = 0{,}30\text{ m}\) yang berputar pada radius \(r = 0{,}18\text{ m}\) memiliki tinggi \(h = \sqrt{0{,}09 - 0{,}0324} = 0{,}24\text{ m}\), sehingga \(N = \sqrt{895/0{,}24} \approx 61{,}1\text{ rpm}\). Latihan: hitung putaran \(N\) bila panjang lengan \(L = 0{,}25\text{ m}\) membentuk sudut \(\alpha = 35^\circ\) terhadap poros vertikal.</p>
  <h4>Batas Cakupan</h4><p>Kasus beban mati tambahan berada di Bab 3 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Melatih gabungan 2.A dan 2.D.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan panjang lengan miring \(L\) langsung sebagai \(h\) pada rumus \(895/h\).</p>
  </details>

  <details>
  <summary><h3>C. Latihan perubahan tinggi Δh akibat lonjakan putaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung selisih tinggi \(\Delta h = h_1 - h_2\) untuk variasi putaran \(5\%\) dan \(10\%\) pada kecepatan rendah vs. tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung secara tepat perubahan tinggi \(\Delta h\) dan langkah angkat peluncur \(2\Delta h\).</p>
  <h4>Poin bahasan</h4><ul><li>Perhitungan dua titik \(h_1, h_2\) tanpa pembulatan dini</li><li>Pembuktian penurunan sensitivitas gerak pada putaran tinggi</li><li>Kaitan langsung ke langkah katup</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\Delta h = 895\left(\frac{1}{N_1^2} - \frac{1}{N_2^2}\right)\text{ m}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(h_1\) pada putaran awal \(N_1\). (2) Hitung \(h_2\) pada putaran naik \(N_2\). (3) Ambil selisih \(\Delta h = h_1 - h_2\) dalam milimeter dan kalikan 2 untuk langkah angkat peluncur simetris.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lonjakan \(60 \to 63\text{ rpm}\) (\(5\%\)), \(h_1 = 248{,}6\text{ mm}\) dan \(h_2 = 225{,}5\text{ mm}\), menghasilkan \(\Delta h = 23{,}1\text{ mm}\) dan langkah peluncur \(46{,}2\text{ mm}\). Pada \(180 \to 189\text{ rpm}\) (\(5\%\)), \(\Delta h\) tinggal \(2{,}6\text{ mm}\)! Latihan: hitung \(\Delta h\) saat \(N\) naik dari \(65\text{ rpm}\) ke \(71{,}5\text{ rpm}\) (\(10\%\)).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas perubahan tinggi akibat regangan elastis lengan (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Memperdalam 2.C dan 2.E.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan \(h_1\) dan \(h_2\) terlalu kasar ke sentimeter terdekat sebelum mengurangkannya.</p>
  </details>

  <details>
  <summary><h3>D. Latihan memeriksa ukuran fisik maksimum ruang governor</h3></summary>
  <p><strong>Catatan:</strong> Menentukan apakah panjang lengan minimum yang dibutuhkan masih muat di ruang vertikal mesin.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih panjang lengan \(L\) minimum agar bola tetap bekerja aman pada sudut \(\alpha \le 45^\circ\).</p>
  <h4>Poin bahasan</h4><ul><li>Syarat sudut aman: \(20^\circ \le \alpha \le 45^\circ\)</li><li>Hubungan \(L = h/\cos\alpha\) terhadap tinggi ruang tersedia</li><li>Pengecekan ruang bebas radial \(r = L\sin\alpha\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(L_{\min} = \frac{h_1}{\cos\alpha_{\min}}\) dan \(r_{\max} = L\sin\alpha_{\max}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tinggi maksimum \(h_1\) pada putaran terendah \(N_1\). (2) Tentukan batas sudut terkecil yang diizinkan (misal \(25^\circ\)). (3) Hitung \(L = h_1/\cos 25^\circ\) dan periksa apakah diameter selubung \(2r_{\max}\) muat di ruang mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(N_1 = 60\text{ rpm}\) (\(h_1 = 248{,}6\text{ mm}\)) dengan sudut minimum \(25^\circ\), panjang lengan yang dibutuhkan adalah \(L = \frac{248{,}6}{\cos 25^\circ} \approx 274{,}3\text{ mm}\), sehingga diameter sapuan pada \(\alpha = 45^\circ\) mencapai \(2(274{,}3\sin 45^\circ) \approx 388\text{ mm}\). Latihan: tentukan panjang lengan \(L\) dan diameter sapuan maksimum bila \(N_1 = 75\text{ rpm}\) dan \(\alpha \in [20^\circ, 40^\circ]\).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup perancangan casing pelindung logam (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Aplikasi perancangan fisik langsung dari Bab 2 dan 15.A–C.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengalikan radius sapuan maksimum \(r_{\max}\) dengan 2 saat memeriksa diameter selubung pelindung.</p>
  </details>

  <details>
  <summary><h3>E. Latihan memeriksa efek kesalahan asumsi g dan satuan ω</h3></summary>
  <p><strong>Catatan:</strong> Melatih pembaca menangkap kesalahan memakai nilai \(\omega\) (\(\text{rad/s}\)) ke rumus \(N\) (rpm) atau melupakan satuan meter.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengaudit perhitungan tinggi Watt untuk menemukan penyebab hasil yang berbeda ratusan kali lipat.</p>
  <h4>Poin bahasan</h4><ul><li>Perbandingan rumus SI murni \(h = g/\omega^2\) vs. praktis \(h = 895/N^2\)</li><li>Cek nilai \(g\) lokal (\(9{,}81\) vs. \(9{,}80665\text{ m/s}^2\))</li><li>Uji kewajaran hasil \(h\) terhadap ukuran mesin nyata</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kesetaraan: \(\frac{g}{\omega^2} = \frac{9{,}81}{(2\pi N/60)^2} \approx \frac{894{,}56}{N^2}\text{ m}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa satuan input kecepatan (rpm atau rad/s). (2) Gunakan \(895/N^2\) hanya untuk rpm, dan \(9{,}81/\omega^2\) hanya untuk rad/s. (3) Pastikan hasil \(h\) berada di kisaran masuk akal (\(50\text{–}400\text{ mm}\)).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila seseorang memasukkan \(\omega = 6{,}28\text{ rad/s}\) (setara \(60\text{ rpm}\)) ke \(895/N^2\), hasilnya \(22{,}7\text{ m}\) — setinggi gedung 7 lantai! Perbaikan: \(9{,}81 / 6{,}28^2 = 0{,}249\text{ m} = 249\text{ mm}\). Latihan: perbaiki perhitungan keliru yang menyatakan tinggi Watt pada \(80\text{ rpm}\) adalah \(0{,}0015\text{ m}\).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan mengantar ke latihan pengaruh massa dan pegas di Bab 16 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menjaga konsistensi satuan SI di seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Tidak melakukan pemeriksaan kewajaran fisik terhadap nilai \(h\) hasil hitungan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pengaruh massa bola terbang dan pegas terhadap rentang putaran</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara kuantitatif sensitivitas rentang putaran kerja \((N_1, N_2)\) terhadap perubahan massa bola \(m\), beban mati \(M\), dan kekakuan pegas \(s\).</p>

  <details>
  <summary><h3>A. Pengaruh perubahan massa bola m pada Watt, Porter, dan Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak menggandakan massa bola \(m\) pada ketiga tipe governor utama.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi secara tepat apakah menggandakan \(m\) menaikkan, menurunkan, atau tidak mengubah putaran kerja.</p>
  <h4>Poin bahasan</h4><ul><li>Pada Watt ideal: \(N\) <strong>tidak bergantung</strong> pada \(m\)</li><li>Pada Porter: menaikkan \(m\) justru <strong>menurunkan</strong> \(N\) (karena rasio \(\frac{m+M}{m}\) mengecil!)</li><li>Pada Hartnell: menaikkan \(m\) <strong>menurunkan</strong> \(N\) (karena \(\omega \propto 1/\sqrt{m}\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Watt: \(N \perp m\); Porter: \(N \propto \sqrt{1 + M/m}\); Hartnell: \(N \propto 1/\sqrt{m}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi tipe governor. (2) Substitusi \(m_{\mathrm{baru}} = k m\) ke rumus masing-masing. (3) Bandingkan putaran kerja baru terhadap awal serta catat efeknya terhadap effort.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Porter (\(m = 2\text{ kg}, M = 18\text{ kg}, q=1\)), bila massa bola digandakan menjadi \(4\text{ kg}\), faktor \(\frac{m+M}{m}\) turun dari \(10\) menjadi \(5{,}5\), sehingga putaran kerja turun sebesar \(\sqrt{5{,}5/10} \approx 0{,}742\) (turun \(25{,}8\%\))! Latihan: hitung persentase perubahan putaran Hartnell (\(M=0\)) bila massa bola digandakan.</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan massa lengan tetap diabaikan dibanding massa bola (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2.B, 3.B, dan 5.B. Berlanjut ke pengaruh \(M\) dan \(s\) di 16.B–16.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira menambah massa bola pada Porter selalu menaikkan putaran kerja (padahal justru menurunkannya!).</p>
  </details>

  <details>
  <summary><h3>B. Pengaruh perubahan beban mati tengah M pada Porter dan Proell</h3></summary>
  <p><strong>Catatan:</strong> Menghitung efek penambahan massa beban sentral \(M\) terhadap putaran kerja \(N\) dan usaha peluncur (effort).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung massa \(M\) baru untuk menggeser putaran kerja mesin Porter/Proell ke target baru.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus penskalaan: \(\frac{N_{\mathrm{baru}}}{N_{\mathrm{lama}}} = \sqrt{\frac{m + M_{\mathrm{baru}}}{m + M_{\mathrm{lama}}}}\)</li><li>Dampak ganda: menaikkan \(M\) sekaligus menaikkan effort \(E\)</li><li>Uji batas ruang dan kekuatan engsel terhadap tambahan \(M\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\frac{N_2}{N_1} = \sqrt{\frac{m + M_2}{m + M_1}}\) untuk Porter simetris (\(q=1\)) pada \(h\) tetap (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan rasio kecepatan target \(N_2 / N_1\). (2) Kuadratkan rasio tersebut dan kalikan dengan \((m + M_1)\). (3) Kurangkan \(m\) untuk mendapatkan \(M_2\) baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menaikkan putaran kerja Porter (\(m = 3\text{ kg}, M_1 = 15\text{ kg}\)) sebesar \(20\%\) (\(N_2/N_1 = 1{,}2\)), diperlukan \((m + M_2) = 1{,}44 \times 18 = 25{,}92\text{ kg}\), sehingga beban tengah baru adalah \(M_2 = 22{,}92\text{ kg}\) (tambah \(7{,}92\text{ kg}\)). Latihan: hitung massa \(M_2\) yang dibutuhkan bila target putaran justru diturunkan \(10\%\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas peredaman getaran akibat beban tengah yang sangat berat (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 16.A dan 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menambah massa beban tengah \(20\%\) untuk berharap putaran naik \(20\%\) (lupa hubungan akar kuadrat).</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh kekakuan pegas s terhadap rentang kecepatan Hartnell</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis bagaimana mengganti pegas Hartnell dengan pegas lebih kaku atau lebih lunak menggeser lebar rentang \(N_2 - N_1\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rentang putaran baru \(N_1, N_2\) saat kekakuan pegas \(s\) diganti sambil mempertahankan \(S_{\mathrm{mid}}\).</p>
  <h4>Poin bahasan</h4><ul><li>Pegas lebih kaku: rentang \(N_2 - N_1\) melebar (droop naik, lebih stabil)</li><li>Pegas lebih lunak: rentang \(N_2 - N_1\) menyempit (kepekaan naik, rawan hunting)</li><li>Menjaga \(S_1 + S_2 = 2S_{\mathrm{mid}}\) agar kecepatan tengah tidak berubah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(S_1 = S_{\mathrm{mid}} - \frac{sh}{2}\), \(S_2 = S_{\mathrm{mid}} + \frac{sh}{2}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya pegas tengah \(S_{\mathrm{mid}}\) dari kondisi desain awal. (2) Substitusi kekakuan pegas baru \(s_{\mathrm{baru}}\) untuk menghitung \(S_1, S_2\) baru. (3) Hitung ulang \(N_1, N_2\) dan persentase droop baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika pada Hartnell 5.B (\(S_{\mathrm{mid}} = 732{,}23\text{ N}, h = 0{,}0267\text{ m}\)) pegas diperkaku menjadi \(s = 20000\text{ N/m}\), maka \(S_1 \approx 465{,}6\text{ N}\) dan \(S_2 \approx 998{,}9\text{ N}\), sehingga rentang putaran melebar menjadi sekitar \(280\text{–}342\text{ rpm}\) (droop melonjak ke \(\approx 20\%\)!). Latihan: hitung ulang \(N_1, N_2\) bila pegas justru diganti lebih lunak menjadi \(s = 12000\text{ N/m}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak mencakup analisis tegangan pegas baru akibat perubahan kekakuan (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Berhubungan langsung dengan 7.C dan 9.E.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pegas lebih kaku tanpa menyesuaikan kembali kompresi awal mur \(c_0\).</p>
  </details>

  <details>
  <summary><h3>D. Menyetel kompresi awal c0 tanpa mengganti pegas</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa memutar mur kompresi awal menggeser ke atas kedua batas \(N_1\) dan \(N_2\) sekaligus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perubahan kecepatan kerja ketika mur kompresi awal diputar beberapa milimeter.</p>
  <h4>Poin bahasan</h4><ul><li>Tambahan gaya pegas konstan \(\Delta S = s \cdot \Delta c_0\) di seluruh langkah</li><li>Kenaikan kedua batas \(S_1 + \Delta S\) dan \(S_2 + \Delta S\)</li><li>Efek samping: droop relatif sedikit mengecil saat kecepatan dinaikkan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(S_{1,\mathrm{baru}} = S_1 + s\Delta c_0\); \(S_{2,\mathrm{baru}} = S_2 + s\Delta c_0\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tambahan gaya \(\Delta S = s \cdot \Delta c_0\) (pastikan \(\Delta c_0\) dalam meter). (2) Tambahkan \(\Delta S\) ke \(S_1\) dan \(S_2\). (3) Hitung \(N_1, N_2\) baru dan persentase droopnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Hartnell 5.B (\(s = 14945\text{ N/m}, S_1 = 532{,}96\text{ N}, S_2 = 931{,}49\text{ N}\)), mengencangkan mur \(\Delta c_0 = 5\text{ mm}\) menambah gaya \(\Delta S = 74{,}7\text{ N}\), menaikkan \(N_1\) dari \(300\text{ rpm}\) ke \(\approx 320{,}3\text{ rpm}\) dan \(N_2\) dari \(330\text{ rpm}\) ke \(\approx 343{,}0\text{ rpm}\). Latihan: berapa milimeter mur harus dikendurkan untuk menurunkan \(N_1\) dari \(300\text{ rpm}\) ke \(285\text{ rpm}\)?</p>
  <h4>Batas Cakupan</h4><p>Pengecekan batas tekuk dan coil bind pegas menjadi catatan keselamatan wajib (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Memperkuat 5.D dalam konteks penyetelan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Mengira mengencangkan mur kompresi awal membuat putaran \(N_1\) turun.</p>
  </details>

  <details>
  <summary><h3>E. Latihan komparasi sensitivitas parameter desain</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan dampak perubahan \(10\%\) pada masing-masing variabel (\(m, M, s, c_0\)) terhadap kecepatan kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menyusun tabel sensitivitas parameter untuk menentukan tuas penyetelan paling efektif saat kalibrasi.</p>
  <h4>Poin bahasan</h4><ul><li>Perubahan \(10\%\) pada \(m\) vs. \(s\) vs. \(c_0\)</li><li>Pemisahan antara parameter yang mudah disetel di lapangan (\(c_0\)) dan parameter pabrik (\(m, s\))</li><li>Uji konsistensi terhadap arah pergeseran</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas relatif lokal: \(\frac{\Delta N / N}{\Delta x / x}\) untuk parameter \(x \in \{m, M, s, c_0\}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan kondisi dasar Hartnell. (2) Naikkan satu parameter sebesar \(10\%\) sambil menjaga yang lain tetap. (3) Catat perubahan \(\Delta N_1, \Delta N_2\) dan persen droop.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Hartnell murni (\(M = 0\)), menaikkan massa bola \(10\%\) menurunkan semua putaran sekitar \(4{,}7\%\) tanpa mengubah persentase droop; sementara menaikkan kekakuan pegas \(10\%\) pada \(c_0\) tetap menaikkan kedua batas putaran sekaligus melebarkan droop. Latihan: bandingkan dampak menaikkan \(m\) sebesar \(10\%\) terhadap putaran pada Porter (\(M = 4m\)) versus Hartnell.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kepekaan stokastik/Monte Carlo (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menyatukan seluruh hasil Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengubah dua parameter (massa dan kekakuan) serempak saat mencoba mengisolasi penyebab pergeseran kecepatan.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan aturan arah penyetelan untuk teknisi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum panduan satu halaman ‘Jika ingin X, ubah Y’ untuk penyesuaian kecepatan dan kestabilan governor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat dengan cepat menentukan tindakan koreksi mekanis yang tepat tanpa coba-coba.</p>
  <h4>Poin bahasan</h4><ul><li>Ingin naikkan kecepatan kerja: naikkan \(M\) (Porter) atau kencangkan \(c_0\) (Hartnell)</li><li>Ingin persempit droop (lebih peka): turunkan \(s\) + naikkan \(c_0\) (Hartnell)</li><li>Ingin tambah kestabilan (kurangi hunting): naikkan \(s\) atau tambah redaman dashpot</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kartu aturan arah: \((\uparrow M \Rightarrow \uparrow N)\), \((\uparrow c_0 \Rightarrow \uparrow N)\), \((\uparrow s \Rightarrow \uparrow \text{droop})\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan tujuan penyetelan (kecepatan rata-rata, droop, atau redaman). (2) Pilih satu tindakan tunggal dari kartu aturan. (3) Uji kembali dengan prosedur uji droop (Bab 19).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika generator sudah bekerja stabil di sekitar \(1500\text{ rpm}\) tetapi kecepatan rata-ratanya sedikit rendah (\(1460\text{ rpm}\)), cukup kencangkan mur kompresi awal \(c_0\) sedikit — jangan mengganti pegas atau bola terbang! Latihan: tindakan apa yang harus dipilih jika mesin sudah pada \(1500\text{ rpm}\) rata-rata tetapi droopnya terlalu lebar (\(10\%\))?</p>
  <h4>Batas Cakupan</h4><p>Penutup Bab 16 sebelum masuk ke pemodelan umpan balik di Bab 17 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menjembatani teori kalibrasi ke praktik perawatan Bab 19–20.</p>
  <h4>Kesalahan umum</h4><p>Mengganti pegas untuk koreksi kecil kecepatan rata-rata yang sebenarnya cukup diselesaikan lewat mur \(c_0\).</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Governor sebagai umpan balik mekanis murni</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan rantai fungsional tertutup governor mekanis—sensor kecepatan, pembanding gaya, penggerak peluncur, dan katup throttle—tanpa melibatkan rangkaian elektronik.</p>

  <details>
  <summary><h3>A. Sensor sentrifugal: mengubah kecepatan menjadi gaya radial</h3></summary>
  <p><strong>Catatan:</strong> Membedah fungsi bola terbang dan lengan penggerak sebagai transduser mekanis kuadratik \(N \mapsto mr\omega^2\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan sifat non-linier kuadratik sensor sentrifugal dan implikasinya pada kepekaan.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan masukan-keluaran \(F_c = m\omega^2 r\)</li><li>Penguatan tinggi pada putaran tinggi (turunan \(\frac{\partial F_c}{\partial \omega} = 2m\omega r\))</li><li>Kelebihan: bebas drift elektronik dan bekerja seketika</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sensitivitas sensor sentrifugal: \(\frac{\partial F_c}{\partial \omega} = 2m\omega r\) (N·s/rad) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya sentrifugal pada putaran nominal \(\omega_0\). (2) Hitung sensitivitas \(2m\omega_0 r_0\). (3) Kalikan dengan gangguan kecil \(\Delta\omega\) untuk memperkirakan tambahan gaya deteksi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola bermassa \(1{,}5\text{ kg}\) pada \(r = 0{,}10\text{ m}\) dan \(\omega_0 = 50\text{ rad/s}\) menghasilkan sensitivitas \(2(1{,}5)(50)(0{,}10) = 15\text{ N/(rad/s)}\), sehingga gangguan \(+1\text{ rad/s}\) langsung menghasilkan sinyal gaya \(+15\text{ N}\). Latihan: bandingkan sensitivitas sensor tersebut jika kecepatan kerjanya hanya \(10\text{ rad/s}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membandingkan sensor mekanis terhadap tachometer optik/induktif secara detail (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Mengembangkan analogi Bab 13.B secara kuantitatif.</p>
  <h4>Kesalahan umum</h4><p>Menganggap sinyal gaya sentrifugal tumbuh secara linier terhadap perubahan putaran.</p>
  </details>

  <details>
  <summary><h3>B. Pembanding gaya dan elemen pegas/gravitasi sebagai setpoint</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana peluncur menjadi titik penjumlahan gaya (mechanical summing junction) antara gaya sentrifugal dan gaya pemulih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menuliskan neraca gaya pada peluncur sebagai selisih sinyal referensi dan sinyal umpan balik.</p>
  <h4>Poin bahasan</h4><ul><li>Gaya error: \(F_{\mathrm{err}} = 2\frac{a}{b}F_c - (S + Mg)\)</li><li>Pada keseimbangan tunak, \(F_{\mathrm{err}} = 0\)</li><li>Bila \(F_{\mathrm{err}} &gt; 0\), peluncur terdorong naik untuk mengurangi masukan daya</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Neraca gaya error: \(F_{\mathrm{err}} = F_{\mathrm{sensor,eq}} - F_{\mathrm{setpoint}}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Konversikan gaya sentrifugal bola ke sumbu vertikal peluncur. (2) Kurangkan gaya pegas dan berat peluncur. (3) Bila selisihnya positif, arah gerak adalah memperkecil suplai energi; bila negatif, memperbesar.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat beban mesin turun mendadak dan \(N\) naik \(2\%\), gaya sentrifugal ekuivalen melonjak sekitar \(4\%\), menghasilkan \(F_{\mathrm{err}} &gt; 0\) yang langsung mendorong peluncur naik melawan pegas. Latihan: tuliskan persamaan \(F_{\mathrm{err}}\) pada governor Porter berlengan sama (\(q = 1\)) saat beban mati \(M\) dan gesekan \(f\) ikut diperhitungkan.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan transformasi Laplace dari summing junction (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 10.A–10.C dengan konsep loop tertutup.</p>
  <h4>Kesalahan umum</h4><p>Melupakan faktor pengali tuas \(\frac{a}{b}\) saat membandingkan gaya bola terhadap gaya pegas di peluncur.</p>
  </details>

  <details>
  <summary><h3>C. Aktuator peluncur dan mekanisme penghubung katup</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana perpindahan peluncur diubah menjadi sudut buka katup kupu-kupu atau posisi rak bahan bakar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menganalisis keuntungan mekanis tuas katup dan dampaknya terhadap sensitivitas serta gesekan.</p>
  <h4>Poin bahasan</h4><ul><li>Tuas kelas-1 atau kelas-2 antara collar peluncur dan poros katup</li><li>Kompromi keuntungan mekanis: gaya lebih besar vs. langkah lebih pendek</li><li>Batas perjalanan mekanis agar katup tidak membentur dudukan keras</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio penggerak: \(y_{\mathrm{katup}} = \frac{L_2}{L_1} s\) dan \(F_{\mathrm{katup}} = \frac{L_1}{L_2} F_{\mathrm{sleeve}}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur panjang lengan sisi peluncur (\(L_1\)) dan sisi katup (\(L_2\)). (2) Hitung langkah katup yang dibutuhkan untuk rentang daya penuh. (3) Periksa apakah gaya di katup mencukupi untuk mengatasi gesekan gland.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menggerakkan katup sejauh \(20\text{ mm}\) dari langkah peluncur \(30\text{ mm}\), dipakai rasio \(L_2/L_1 = 2/3\) yang sekaligus <em>menaikkan</em> gaya tersedia di katup sebesar \(1{,}5\) kali lipat! Latihan: hitung besar gaya katup dan langkah katup bila \(L_1 = 120\text{ mm}, L_2 = 180\text{ mm}, s = 20\text{ mm},\) dan \(E_{\mathrm{sleeve}} = 12\text{ N}\).</p>
  <h4>Batas Cakupan</h4><p>Geometri dudukan katup uap dan karakteristik aliran \(C_v\) berada di cabang Termofluida (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Memperdalam 6.B dan 10.D.</p>
  <h4>Kesalahan umum</h4><p>Memperbesar langkah katup lewat lengan \(L_2\) yang panjang tanpa menyadari bahwa gaya dorong di katup ikut menyusut.</p>
  </details>

  <details>
  <summary><h3>D. Katup throttle, penundaan fluida, dan respons mesin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan adanya jeda waktu antara gerakan katup dan perubahan torsi/kecepatan poros mesin akibat volume ruang uap atau langkah pembakaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa jeda waktu mesin dapat memicu osilasi kecepatan walaupun governor mekanis sendiri sudah stabil.</p>
  <h4>Poin bahasan</h4><ul><li>Jeda waktu transpor bahan bakar/uap (dead time)</li><li>Inersia rotor mesin + roda gila sebagai penghalus perubahan \(N\)</li><li>Kebutuhan dashpot untuk menyelaraskan kecepatan respons governor dengan jeda mesin</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Percepatan sudut poros: \(I \frac{d\omega}{dt} = T_{\mathrm{mesin}}(t - \tau) - T_{\mathrm{beban}}\) (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan inersia rotor \(I\) terhadap laju perubahan torsi mesin. (2) Identifikasi sumber jeda \(\tau\) (misal pipa masuk panjang atau interval penyalaan mesin 1-silinder). (3) Pastikan redaman governor cukup besar agar tidak mendahului reaksi mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin 1-silinder putaran rendah, torsi baru terasa setengah putaran setelah katup bahan bakar berubah; jika governor bereaksi terlalu cepat tanpa redaman, ia terus ‘mengejar’ jeda tersebut dan menimbulkan hunting. Latihan: sebutkan dua cara mekanis mengurangi kecenderungan hunting akibat jeda respons mesin.</p>
  <h4>Batas Cakupan</h4><p>Analisis stabilitas waktu-tunda (time-delay system) berada di rumpun Teori Sistem Kendali (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman hunting di Bab 8.B–8.D.</p>
  <h4>Kesalahan umum</h4><p>Menyalahkan pegas governor sepenuhnya atas osilasi kecepatan tanpa mengecek jeda pipa uap atau kebocoran katup.</p>
  </details>

  <details>
  <summary><h3>E. Merangkum diagram alir fungsional lengkap umpan balik mekanis</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan seluruh blok (17.A–17.D) menjadi satu skema alur kerja umpan balik mekanis murni.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menelusuri arah tanda negatif (negative feedback) di seluruh loop tertutup untuk memastikan sistem mengoreksi, bukan memperparah, gangguan.</p>
  <h4>Poin bahasan</h4><ul><li>Loop koreksi negatif: \(\uparrow N \to \uparrow F_c \to \uparrow s \to \downarrow \text{bukaan katup} \to \downarrow T_e \to \downarrow N\)</li><li>Bahaya salah pasang tuas terbalik (positive feedback = runaway!)</li><li>Checklist verifikasi arah tuas sebelum mesin dinyalakan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai tanda loop: \((+) \cdot (+) \cdot (-) \cdot (+) = (-) \text{ (umpan balik negatif)}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Angkat peluncur dengan tangan saat mesin mati. (2) Pastikan katup throttle bergerak ke arah <strong>menutup</strong>. (3) Pastikan saat peluncur diturunkan ke batas bawah, katup <strong>terbuka penuh</strong>.</p>
  <h4>Contoh &amp; latihan</h4><p>Satu kali kesalahan memasang tuas bell-crank pada sisi berlawanan akan membalik umpan balik menjadi positif: ketika putaran naik, katup justru makin terbuka hingga mesin mengalami runaway! Latihan: tulis rantai tanda koreksi saat beban mesin <em>meningkat</em> mendadak.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 17 sebelum masuk ke aplikasi turbin air kecil Bab 18 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prosedur verifikasi wajib sebelum uji coba Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan mesin setelah perbaikan tuas tanpa terlebih dulu menguji manual arah gerak katup saat peluncur diangkat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Governor pada turbin air kecil dan penyesuaian tuas katup</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan prinsip governor mekanis pada turbin air mikro/kecil (misal Pelton atau Francis skala kecil) beserta peran tuas pengatur nozzle/deflektor dan kehati-hatian terhadap water hammer.</p>

  <details>
  <summary><h3>A. Karakteristik beban dan aliran pada turbin air kecil</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan respons pengaturan daya pada turbin air (incompressible flow) dibanding mesin uap atau diesel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi risiko lonjakan tekanan pipa (water hammer) jika katup/spear valve ditutup terlalu cepat.</p>
  <h4>Poin bahasan</h4><ul><li>Aliran air tak termampatkan memiliki momentum besar di pipa pesat (penstock)</li><li>Risiko lonjakan tekanan apabila katup ditutup mendadak saat beban hilang</li><li>Penggunaan deflektor semburan pada turbin Pelton untuk pembuangan cepat yang aman</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Momentum aliran pipa pesat \(p \propto \rho L_{\mathrm{pipa}} \frac{\Delta v}{\Delta t}\) (konsep kualitatif) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi jenis turbin (impuls/Pelton atau reaksi/Francis). (2) Pastikan mekanisme governor tidak menutup penstock dalam hitungan sepersekian detik. (3) Gunakan deflektor atau dashpot redaman kuat untuk memperlambat gerak penutupan spear valve.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin Pelton kecil, saat beban listrik terputus mendadak, governor lebih dulu memutar <strong>deflektor</strong> untuk membelokkan semburan air dari sudu tanpa menghentikan aliran pipa, lalu spear valve menutup perlahan agar pipa tidak pecah akibat water hammer. Latihan: jelaskan mengapa governor turbin air kecil wajib dilengkapi dashpot yang lebih teredam dibanding genset diesel.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan hidrodinamika tekanan water hammer penuh menjadi milik cabang Termofluida/Teknik Sipil (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan Bab 8.D (dashpot) dan Bab 17.D (jeda fluida) ke konteks turbin air.</p>
  <h4>Kesalahan umum</h4><p>Mengatur katup dashpot terlalu terbuka sehingga governor menutup aliran pipa air secara mendadak.</p>
  </details>

  <details>
  <summary><h3>B. Menyesuaikan rasio tuas penggerak nozzle/guide vane</h3></summary>
  <p><strong>Catatan:</strong> Menghitung rasio tuas penghubung dari langkah peluncur governor ke langkah jarum nozzle (spear) atau wicket gate.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih rasio tuas sehingga langkah penuh peluncur menghasilkan pembukaan penuh hingga penutupan penuh aliran.</p>
  <h4>Poin bahasan</h4><ul><li>Kalibrasi titik nol (nozzle tertutup) dan titik penuh (nozzle terbuka maksimal)</li><li>Pemeriksaan gaya tekan air terhadap spear valve</li><li>Pemanfaatan bantalan/pivot kaku untuk menahan beban berulang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Langkah nozzle \(y_n = \frac{L_n}{L_s} s_{\mathrm{sleeve}}\); gaya di nozzle \(F_n = \frac{L_s}{L_n} E_{\mathrm{sleeve}}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur langkah penuh jarum nozzle atau sudut putar guide vane. (2) Ukur langkah penuh peluncur governor. (3) Tetapkan rasio tuas \(L_n/L_s\) dan cek apakah effort governor cukup untuk melawan gesekan dan gaya hidrodinamik.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika langkah peluncur Hartnell sebesar \(30\text{ mm}\) harus memutar tuas deflektor sejauh \(45\text{ mm}\), dipakai rasio \(1{,}5:1\), yang berarti gaya di deflektor menjadi \(2/3\) dari effort peluncur. Latihan: hitung rasio tuas dan gaya tersedia pada spear valve bila \(s = 25\text{ mm}\), langkah nozzle \(20\text{ mm}\), dan \(E_{\mathrm{sleeve}} = 18\text{ N}\).</p>
  <h4>Batas Cakupan</h4><p>Perancangan governor hidrolik turbin pembangkit besar berada di luar cakupan seri ini (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung 17.C dan 10.D.</p>
  <h4>Kesalahan umum</h4><p>Menyetel panjang batang tuas sehingga peluncur menyentuh stop atas sebelum deflektor sepenuhnya membelokkan air.</p>
  </details>

  <details>
  <summary><h3>C. Mengatur droop untuk kestabilan turbin tunggal vs. paralel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pilihan rentang droop (misal \(3\%\text{–}5\%\)) pada turbin mikro-hidro standalone sederhana.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan rentang putaran kerja \(N_{\mathrm{NL}}\) dan \(N_{\mathrm{FL}}\) dari target frekuensi listrik \(50\text{ Hz}\).</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan frekuensi \(f = \frac{p \cdot N}{120}\) untuk generator \(p\)-kutub</li><li>Target putaran pada \(50\text{ Hz}\): \(1500\text{ rpm}\) (4 kutub) atau \(750\text{ rpm}\) (8 kutub)</li><li>Droop \(4\%\) menjaga pembagian beban aman tanpa hunting</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(f = \frac{p N}{120}\) (Hz); target \(N_{\mathrm{FL}} = \frac{120 f_{\mathrm{nom}}}{p}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan jumlah kutub generator \(p\) dan frekuensi target \(50\text{ Hz}\). (2) Hitung \(N_{\mathrm{FL}}\). (3) Tambahkan persentase droop (\(3\%\text{–}5\%\)) untuk mendapatkan \(N_{\mathrm{NL}}\) saat penyetelan pegas.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk turbin mikro-hidro yang memutar generator 4-kutub (\(1500\text{ rpm}\) pada \(50\text{ Hz}\)) dengan droop \(4\%\), governor disetel agar bekerja pada \(1500\text{ rpm}\) saat beban penuh dan \(1560\text{ rpm}\) saat beban nol (frekuensi \(52\text{ Hz}\) maks). Latihan: hitung \(N_{\mathrm{FL}}\) dan \(N_{\mathrm{NL}}\) bagi generator 8-kutub dengan droop \(3{,}5\%\).</p>
  <h4>Batas Cakupan</h4><p>Kontrol beban elektronik (ELC / dummy load) untuk mikro-hidro modern di luar cakupan Buku 53 (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 12.A ke aplikasi pembangkit air kecil.</p>
  <h4>Kesalahan umum</h4><p>Menyetel \(N_{\mathrm{NL}} = 1500\text{ rpm}\) sehingga saat beban penuh frekuensi anjlok ke \(48\text{ Hz}\) (bila droop \(4\%\)).</p>
  </details>

  <details>
  <summary><h3>D. Menangani kondisi hilang beban mendadak (load rejection)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi skenario pemutusan beban penuh secara tiba-tiba pada turbin air dan batas kecepatan runaway.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan urutan kerja deflektor, governor, dan batas proteksi overspeed saat load rejection.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan runaway turbin air bisa mencapai \(1{,}8\times\text{–}2{,}0\times N_{\mathrm{rated}}\)</li><li>Waktu tutup deflektor yang cepat dan aman terhadap water hammer</li><li>Pengecekan batas mekanis bola terbang pada kecepatan lebih</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya sentrifugal saat overspeed naik kuadratik: \(\frac{F_{c,\mathrm{over}}}{F_{c,\mathrm{rated}}} = \left(\frac{N_{\mathrm{over}}}{N_{\mathrm{rated}}}\right)^2\) (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung faktor lonjakan gaya sentrifugal bila turbin mencapai \(1{,}8\times N_{\mathrm{rated}}\). (2) Pastikan deflektor mulai bekerja seketika saat \(N\) melewati \(N_{\mathrm{NL}}\). (3) Verifikasi pembatas langkah lengan agar bola tidak membentur rumah governor.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada lonjakan sementara \(1{,}5\times N_{\mathrm{rated}}\), gaya sentrifugal bola terbang melonjak \(1{,}5^2 = 2{,}25\) kali lipat! Oleh sebab itu baut pengunci lengan dan selubung pelindung governor wajib diperhitungkan terhadap beban lebih ini. Latihan: berapa kali lipat gaya sentrifugal bola meningkat bila kecepatan runaway turbin menyentuh \(1{,}8\times N_{\mathrm{rated}}\)?</p>
  <h4>Batas Cakupan</h4><p>Perhitungan tegangan retak rumah turbin di luar cakupan buku ini (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali keselamatan 1.E dan 12.D.</p>
  <h4>Kesalahan umum</h4><p>Merancang kekuatan baut pengunci bola hanya berdasarkan gaya sentrifugal pada putaran nominal.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan penyesuaian lapangan tuas katup turbin kecil</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist ringkas inspeksi dan penyetelan awal tuas katup sebelum pengoperasian penuh turbin air.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti langkah kalibrasi posisi nol, langkah penuh, arah umpan balik, dan redaman dashpot secara aman.</p>
  <h4>Poin bahasan</h4><ul><li>Cek gerak bebas seluruh tuas tanpa tekanan air</li><li>Cek arah umpan balik negatif (17.E)</li><li>Catat kurva uji droop beban bertahap (0%, 25%, 50%, 75%, 100%)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Checklist 4 poin: kebebasan tuas, arah negatif, waktu tutup dashpot, dan kurva droop (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lakukan simulasi angkat peluncur secara manual dalam kondisi kering/mati. (2) Atur mur kompresi awal sesuai target \(N_{\mathrm{NL}}\). (3) Uji bertahap dengan beban nyata sambil mencatat frekuensi dan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama pengujian bertahap, pastikan deflektor dan spear valve tidak pernah mengunci dan kecepatan kembali tenang ke nilai yang sesuai dalam beberapa detik setelah perubahan beban. Latihan: sebutkan dua tanda peringatan saat uji beban yang mengharuskan pengujian segera dihentikan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 18 dan mengantar langsung ke prosedur formal uji droop di Bab 19 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori seluruh buku ke pelaksanaan pengujian di Bab 19.</p>
  <h4>Kesalahan umum</h4><p>Langsung membuka penuh aliran air saat pertama kali menguji governor setelah penyetelan tuas baru.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Uji droop governor: penurunan putaran dari beban nol ke beban penuh</h2></summary>
<p><strong>Catatan:</strong> Bab ini membakukan prosedur pengujian droop kecepatan secara eksperimental: pencatatan data beban bertahap, perhitungan persen droop, pemetaan kurva \(N\text{–}P\), serta verifikasi histeresis.</p>

  <details>
  <summary><h3>A. Persiapan instrumen dan keselamatan uji droop</h3></summary>
  <p><strong>Catatan:</strong> Menentukan alat ukur kecepatan (tachometer), alat ukur beban (wattmeter/dynamometer), dan kondisi aman sebelum uji dilakukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun daftar periksa pra-uji yang mencakup akurasi alat ukur dan pemanasan mesin.</p>
  <h4>Poin bahasan</h4><ul><li>Penggunaan tachometer optik/digital terkalibrasi (resolusi minimal \(\pm 1\text{ rpm}\))</li><li>Pemanasan mesin hingga suhu operasi stabil agar viskositas oli seragam</li><li>Penetapan batas trip overspeed dan akses tombol henti darurat</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Resolusi alat ukur kecepatan: \(\Delta N_{\mathrm{ukur}} \ll \Delta N_{\mathrm{droop}}\) (misal \(\le 1\text{ rpm}\) untuk droop \(60\text{ rpm}\)) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kalibrasi tachometer dan pastikan area di sekitar poros putar steril. (2) Panaskan mesin pada beban ringan hingga suhu pelumas stabil. (3) Catat putaran awal tanpa beban dan kondisi posisi awal mur penyetel.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk menguji droop \(4\%\) pada mesin \(1500\text{ rpm}\) (\(\Delta N = 60\text{ rpm}\)), tachometer berakurasi \(\pm 1\text{ rpm}\) memberikan ketelitian pembacaan droop di bawah \(2\%\) relatif — sangat memadai. Latihan: sebutkan mengapa uji droop tidak boleh dilakukan saat oli di dalam dashpot masih dingin dan kental.</p>
  <h4>Batas Cakupan</h4><p>Prosedur sertifikasi uji terima pabrik (FAT) standar IEEE/ISO lengkap berada di luar cakupan (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 12.A dan Bab 18.E ke pelaksanaan eksperimen nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengukur kecepatan dengan tachometer mekanis berpegas yang slip atau membaca hanya di layar tanpa kalibrasi.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur pengambilan data beban bertahap (0% hingga 100%)</h3></summary>
  <p><strong>Catatan:</strong> Mengatur langkah pembebanan \(0\%, 25\%, 50\%, 75\%, 100\%\) naik lalu turun kembali untuk menangkap kurva lengkap dan histeresis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merancang lembar pencatatan data uji droop dua arah (naik dan turun) beserta waktu menetap.</p>
  <h4>Poin bahasan</h4><ul><li>Tunggu kecepatan benar-benar tunak (settling time) di setiap titik beban</li><li>Catat putaran \(N\), beban \(P\) (kW), dan posisi peluncur \(s\) (mm)</li><li>Ulangi urutan turun \(100\% \to 75\% \to 50\% \to 25\% \to 0\%\) untuk mengecek gesekan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Lembar data uji: \((P_i\%,\ N_{i,\mathrm{naik}},\ N_{i,\mathrm{turun}},\ s_i)\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat titik beban nol awal \(N_{\mathrm{NL}}\). (2) Naikkan beban bertahap sebesar \(25\%\) hingga \(100\%\) sambil menunggu stabilisasi tiap langkah. (3) Turunkan beban kembali dalam urutan terbalik untuk mengevaluasi loop histeresis.</p>
  <h4>Contoh &amp; latihan</h4><p>Contoh data pada generator \(1500\text{ rpm}\): beban \(0\% \to 1560\text{ rpm}\), \(25\% \to 1546\), \(50\% \to 1531\), \(75\% \to 1515\), \(100\% \to 1500\text{ rpm}\); saat turun di \(50\%\) terbaca \(1535\text{ rpm}\) (selisih \(4\text{ rpm}\) akibat gesekan kecil). Latihan: hitung selisih histeresis relatif (%) pada titik beban \(50\%\) tersebut.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pengujian beban kejut (step-load transient) berkecepatan milidetik (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menerapkan konsep histeresis gesekan dari Bab 11.C.</p>
  <h4>Kesalahan umum</h4><p>Langsung mencatat angka putaran sesaat setelah saklar beban ditekan sebelum osilasi mereda.</p>
  </details>

  <details>
  <summary><h3>C. Menghitung persentase droop dan membandingkan dua konvensi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung nilai droop dari data eksperimen memakai basis kecepatan beban penuh (\(N_{\mathrm{FL}}\)) dan kecepatan nominal (\(N_{\mathrm{rated}}\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung droop secara presisi dan mencantumkan basis pembagi yang digunakan.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus standar basis \(N_{\mathrm{FL}}\): \(\frac{N_{\mathrm{NL}} - N_{\mathrm{FL}}}{N_{\mathrm{FL}}} \times 100\%\)</li><li>Rumus alternatif basis \(N_{\mathrm{mean}}\): \(\frac{N_{\mathrm{NL}} - N_{\mathrm{FL}}}{N_{\mathrm{mean}}} \times 100\%\)</li><li>Selisih kecil antara kedua rumus (sekitar \(0{,}08\%\) pada droop \(4\%\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\%\text{Droop} = \frac{N_{\mathrm{NL}} - N_{\mathrm{FL}}}{N_{\mathrm{FL}}} \times 100\%\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil nilai \(N_{\mathrm{NL}}\) (beban \(0\%\)) dan \(N_{\mathrm{FL}}\) (beban \(100\%\)). (2) Hitung selisih \(N_{\mathrm{NL}} - N_{\mathrm{FL}}\). (3) Bagi dengan \(N_{\mathrm{FL}}\) (atau \(N_{\mathrm{mean}}\), cantumkan dengan jelas!) dan kalikan \(100\%\).</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk data 19.B (\(N_{\mathrm{NL}} = 1560\text{ rpm}, N_{\mathrm{FL}} = 1500\text{ rpm}\)), droop basis \(N_{\mathrm{FL}}\) adalah \(\frac{60}{1500} \times 100\% = 4{,}00\%\), sedangkan basis \(N_{\mathrm{mean}} = 1530\) adalah \(3{,}92\%\). Latihan: hitung kedua nilai droop tersebut untuk data \(N_{\mathrm{NL}} = 1050\text{ rpm}\) dan \(N_{\mathrm{FL}} = 1000\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Selaras dengan pembedaan konvensi sensitiveness pada Bab 7.A (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 12.A dan 19.B.</p>
  <h4>Kesalahan umum</h4><p>Membagi selisih dengan \(N_{\mathrm{NL}}\) lalu mengklaim nilainya sama dengan basis \(N_{\mathrm{FL}}\).</p>
  </details>

  <details>
  <summary><h3>D. Menafsirkan bentuk kurva kecepatan terhadap beban (N–P)</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi kelinieran kurva droop dan mengenali penyimpangan berupa lutut kurva, area datar (dead band), atau kemiringan berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mendiagnosis kondisi pegas dan gesekan hanya dari memeriksa grafik \(N\) terhadap persen beban.</p>
  <h4>Poin bahasan</h4><ul><li>Kurva hampir lurus menurun: pegas sehat, gesekan rendah</li><li>Tangga mendatar di tengah: adanya daerah mati (stick-slip) akibat gesekan</li><li>Turun tajam di akhir \(75\%\text{–}100\%\): katup sudah nyaris terbuka penuh / suplai bahan bakar kurang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kelinieran kurva droop: simpangan titik tengah terhadap garis lurus penghubung \((0\%, N_{\mathrm{NL}})\) dan \((100\%, N_{\mathrm{FL}})\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Plot titik data \(N\) terhadap \(\%\) beban. (2) Tarik garis lurus penghubung beban \(0\%\) dan \(100\%\). (3) Periksa apakah titik \(25\%, 50\%, 75\%\) berada dekat garis lurus tersebut dan periksa celah antara jalur naik dan turun.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika titik \(0\%\text{–}75\%\) turun mulus \(15\text{ rpm}\) per tahap tetapi titik \(75\%\text{–}100\%\) anjlok \(55\text{ rpm}\), berarti mesin kemungkinan kekurangan suplai bahan bakar atau katup throttle sudah mentok di batas buka maksimum sebelum \(100\%\) beban tercapai. Latihan: tafsirkan arti grafik \(N\text{–}P\) yang jalur naik dan jalur turunnya terpisah lebar konstan \(35\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemetaan kurva torsi-efisiensi bahan bakar spesifik (BSFC) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 11.C dan 12.E ke pembacaan grafik uji.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan lonjakan penurunan tajam di beban \(100\%\) sebagai fluktuasi normal.</p>
  </details>

  <details>
  <summary><h3>E. Menyusun laporan hasil uji droop dan tindakan koreksi</h3></summary>
  <p><strong>Catatan:</strong> Mendokumentasikan kesimpulan uji apakah governor lulus spesifikasi atau memerlukan penyetelan/perawatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menulis ringkasan hasil uji droop satu paragraf berisi angka terukur, persentase droop, histeresis, dan rekomendasi.</p>
  <h4>Poin bahasan</h4><ul><li>Komponen laporan: identitas mesin, \(N_{\mathrm{NL}}, N_{\mathrm{FL}}\), droop %, celah histeresis maks, putusan</li><li>Kriteria lulus umum: droop \(3\%\text{–}5\%\), histeresis \(&lt; 1{,}5\%\text{–}2\%\)</li><li>Tindak lanjut bila tidak lulus (serahkan ke Bab 16.F atau Bab 20)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Putusan uji: LULUS / SETEL ULANG / PERAWATAN (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan droop terukur dengan spesifikasi mesin. (2) Bandingkan celah histeresis terhadap batas maksimum. (3) Cantumkan tindakan koreksi spesifik (misal bersihkan peluncur, setel \(c_0\), atau ganti pegas).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada data 19.B: <em>Droop \(4{,}00\%\) (lulus rentang \(3\%\text{–}5\%\)), histeresis maksimum \(4\text{ rpm}\) atau \(0{,}26\%\) (sangat baik, lulus \(&lt; 2\%\)). Governor siap beroperasi normal.</em> Latihan: tulis rekomendasi tindak lanjut bila hasil uji menunjukkan droop \(4{,}2\%\) namun histeresis maksimum mencapai \(48\text{ rpm}\) (\(3{,}2\%\)).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 19 dan mengantar langsung ke perawatan peluncur di Bab 20 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Penutup alur pengujian sebelum masuk ke perawatan mekanis Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya angka droop tanpa menyertakan nilai histeresis naik-turun.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Perawatan peluncur governor yang macet akibat gemuk kering</h2></summary>
<p><strong>Catatan:</strong> Bab ini merangkum identifikasi gejala, prosedur aman pembersihan gemuk kering pada peluncur/pin, pelumasan ulang yang sesuai, serta pengujian ulang gerak bebas tanpa merusak komponen.</p>

  <details>
  <summary><h3>A. Mengenali gejala peluncur macet dan penyebab gemuk kering</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tanda operasional mesin (kecepatan meloncat, histeresis lebar) dengan degradasi pelumas dan korosi di poros spindle.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan gejala peluncur macet dari masalah pegas patah atau gangguan suplai bahan bakar.</p>
  <h4>Poin bahasan</h4><ul><li>Gemuk/oli mengeras karena panas, debu, dan masa simpan panjang</li><li>Gerak tersendat (stick-slip) menyebabkan putaran tidak kembali stabil</li><li>Risiko keselamatan bila peluncur terkunci pada posisi katup terbuka</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kenaikan koefisien gesek statis \(\mu_s\) memicu gaya tahan \(f_s = \mu_s N\) yang membesarkan daerah mati (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa riwayat selisih histeresis uji droop (Bab 19.B). (2) Matikan mesin dan gerakkan lengan peluncur secara manual untuk merasakan kekasaran atau hambatan. (3) Periksa kerak gemuk mengeras dan debu logam di permukaan poros spindle.</p>
  <h4>Contoh &amp; latihan</h4><p>Governor yang disimpan bertahun-tahun pada mesin cadangan sering mengalami pengerasan gemuk di selubung kuningan sehingga saat diuji, putaran melompat \(+80\text{ rpm}\) baru tiba-tiba turun mendadak. Latihan: sebutkan dua gejala visual yang dapat terlihat di luar rumah governor saat gemuk mulai mengering.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas analisis kimia degradasi oli pelumas (ranah Tribologi/Kimia) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Berakar langsung pada Bab 11 (Gesekan) dan temuan uji Bab 19.E.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan pelumas baru langsung ke atas kerak gemuk lama tanpa membersihkannya terlebih dulu.</p>
  </details>

  <details>
  <summary><h3>B. Prosedur aman penghentian mesin dan pembongkaran awal</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan urutan keselamatan kerja (lockout/tagout), penandaan posisi mur pegas, dan pelepasan beban pegas sebelum pembongkaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengikuti langkah pembongkaran aman agar pegas terkompresi tidak melompat dan setelan pabrik tidak hilang.</p>
  <h4>Poin bahasan</h4><ul><li>Isolasi sumber energi mesin (matikan &amp; kunci start/uap)</li><li>Tandai posisi mur kompresi awal (foto atau tanda cat/gores halus)</li><li>Kendurkan tegangan pegas secara bertahap sebelum melepas penahan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Protokol keselamatan: LOTO \(\to\) Penandaan posisi \(c_0\) \(\to\) Pelepasan energi pegas (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan mesin benar-benar berhenti dan dingin. (2) Ukur tinggi posisi mur kompresi awal memakai jangka sorong agar dapat dipasang kembali presisi. (3) Lepas pin pengait katup dan kendurkan pegas secara merata.</p>
  <h4>Contoh &amp; latihan</h4><p>Pegas governor Hartnell dapat menyimpan gaya tekan awal ratusan Newton; melepas klip pengunci tanpa mengendurkan mur lebih dulu berisiko melontarkan penutup pegas dengan kecepatan berbahaya. Latihan: tuliskan dua pengukuran wajib yang harus dicatat sebelum mur kompresi awal dikendurkan.</p>
  <h4>Batas Cakupan</h4><p>Prosedur khusus bongkar-pasang pompa injeksi diesel presisi mengacu pada manual pabrikan (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan keselamatan 1.E dengan praktik bengkel.</p>
  <h4>Kesalahan umum</h4><p>Langsung melepas mur penahan pegas tanpa mencatat jarak kompresi awal \(c_0\).</p>
  </details>

  <details>
  <summary><h3>C. Pembersihan kerak gemuk dan pemeriksaan keausan poros-pin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan metode pembersihan menggunakan pelarut ringan yang aman dan inspeksi goresan/keausan pada pin dan bushing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan komponen yang cukup dibersihkan dari komponen yang sudah aus dan wajib diganti.</p>
  <h4>Poin bahasan</h4><ul><li>Pembersihan kerak gemuk dengan kain bebas serat dan pelarut pembersih sesuai material</li><li>Hindari ampelas kasar yang merusak toleransi pas (clearance fit) poros-peluncur</li><li>Pemeriksaan kelonggaran radial (play) pada pin engsel dan collar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Inspeksi permukaan geser: celah diametral tidak boleh melampaui batas toleransi pabrikan (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rendam/lap seluruh bagian geser hingga bebas kerak gemuk kering. (2) Keringkan bersih agar tidak ada sisa pelarut yang mengencerkan pelumas baru. (3) Periksa keausan lonjong pada lubang pin dan guratan pada poros spindle.</p>
  <h4>Contoh &amp; latihan</h4><p>Menggosok poros spindle dengan ampelas kasar dapat menghilangkan lapisan licin permukaan dan menambah kelonggaran, yang justru mempercepat masuknya debu serta memperbesar getaran tuas. Latihan: mengapa lubang pin yang sudah aus menjadi lonjong wajib diganti atau dipasang bushing baru?</p>
  <h4>Batas Cakupan</h4><p>Prosedur pengukuran mikrometer metrologi dibahas di rumpun Teknik Produksi (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung 20.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan pelarut agresif pada seal karet dashpot atau bantalan berpelumas tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Pelumasan ulang dan perakitan kembali sesuai spesifikasi</h3></summary>
  <p><strong>Catatan:</strong> Menentukan prinsip pemilihan pelumas yang sesuai suhu kerja dan memastikan semua lengan bergerak bebas tanpa mengikat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memasang ulang pegas sesuai tanda awal \(c_0\) dan memverifikasi gerak naik-turun peluncur yang halus.</p>
  <h4>Poin bahasan</h4><ul><li>Pemilihan oli ringan/gemuk suhu tinggi sesuai manual (jangan terlalu kental)</li><li>Pelumasan tipis dan merata pada poros spindle dan tiap pin engsel</li><li>Pengecekan kelurusan sumbu agar tuas tidak membebani satu sisi peluncur</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Verifikasi perakitan: \(c_{0,\mathrm{rakit}} = c_{0,\mathrm{awal}}\) dan uji gerak manual mulus tanpa tersendat (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Oleskan lapisan tipis pelumas sesuai spesifikasi pada poros dan pin. (2) Rakit kembali tuas, pegas, dan kembalikan mur kompresi awal ke ukuran yang sudah dicatat. (3) Angkat dan lepaskan peluncur dengan tangan untuk memastikan ia kembali mulus tanpa tersangkut.</p>
  <h4>Contoh &amp; latihan</h4><p>Pelumas yang terlalu tebal dan lengket memang melapisi logam dengan baik, tetapi pada suhu pagi yang dingin justru dapat menahan gerak halus peluncur governor ringan (meniru efek macet). Latihan: sebutkan dampak memasang kembali tuas katup tanpa mengunci pin pengaman (cotter pin).</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi viskositas oli ISO VG dibahas di rumpun Tribologi (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan uji ulang verifikasi pada 20.E.</p>
  <h4>Kesalahan umum</h4><p>Mengisi gemuk secara berlebihan hingga mengotori permukaan gesek tuas atau menyumbat celah dashpot.</p>
  </details>

  <details>
  <summary><h3>E. Uji ulang gerak bebas dan verifikasi loop histeresis</h3></summary>
  <p><strong>Catatan:</strong> Memastikan perawatan benar-benar berhasil menurunkan gesekan lewat perbandingan data histeresis sebelum dan sesudah servis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyusun catatan perawatan lengkap termasuk bukti penurunan daerah mati kecepatan.</p>
  <h4>Poin bahasan</h4><ul><li>Uji putaran naik-turun tanpa beban dan bertahap (Bab 19.B)</li><li>Perbandingan celah histeresis sebelum vs. sesudah pembersihan</li><li>Penetapan jadwal pelumasan berkala sesuai jam operasi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator keberhasilan servis: \(c_{f,\mathrm{sesudah}} &lt; c_{f,\mathrm{sebelum}}\) dan \(c_{f,\mathrm{sesudah}} &lt; 2\%\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan mesin pada suhu kerja dan ulangi uji droop dua arah. (2) Bandingkan lebar daerah mati sebelum dan sesudah perawatan. (3) Catat tanggal servis, jenis pelumas, dan jadwal pemeriksaan berikutnya.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebelum pembersihan, celah histeresis tercatat \(48\text{ rpm}\) (\(3{,}2\%\)); setelah pembersihan kerak gemuk dan pelumasan ulang dengan oli ringan, celah turun menjadi \(9\text{ rpm}\) (\(0{,}6\%\)) — perbaikan nyata sebesar \(81\%\)! Latihan: susun satu kartu jadwal inspeksi bulanan/6-bulanan ringkas untuk governor mekanis mesin cadangan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 20 dan mengantar ke bab penutup batas putaran rendah Bab 21 (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Siklus lengkap: Bab 11 (teori) \(\to\) Bab 19 (uji) \(\to\) Bab 20 (perawatan &amp; verifikasi).</p>
  <h4>Kesalahan umum</h4><p>Menganggap mesin siap diserahkan ke operasi penuh tanpa menguji ulang apakah mur \(c_0\) tetap menghasilkan \(N_{\mathrm{NL}}\) yang tepat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 21: Batas governor sentrifugal untuk mesin berputaran sangat rendah</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini menganalisis mengapa governor sentrifugal kehilangan gaya pengindera pada putaran sangat rendah (misal di bawah \(40\text{–}50\text{ rpm}\)), beserta alternatif mekanis atau transmisi penaik putaran.</p>

  <details>
  <summary><h3>A. Mengapa gaya sentrifugal merosot drastis di putaran rendah</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan secara numerik efek hukum kuadrat \(F_c \propto N^2\) ketika kecepatan poros turun menuju \(20\text{–}40\text{ rpm}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya sentrifugal pada putaran sangat rendah dan menunjukkan ketidakmampuannya melawan gesekan normal.</p>
  <h4>Poin bahasan</h4><ul><li>Pada \(N\) turun ke \(1/5\), gaya sentrifugal jatuh menjadi \(1/25\)!</li><li>Tinggi Watt \(h = 895/N^2\) membengkak menjadi tidak realistis (\(> 0{,}5\text{–}2\text{ m}\))</li><li>Gesekan statis \(f\) tetap sama sehingga rasio \(f/F_c\) meledak</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(F_c = m r \left(\frac{2\pi N}{60}\right)^2\); pada \(N = 20\text{ rpm}\), \(h_{\mathrm{Watt}} = \frac{895}{400} \approx 2{,}24\text{ m}\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung gaya sentrifugal \(F_c\) dan tinggi Watt \(h\) pada \(N = 20, 30, 40\text{ rpm}\). (2) Bandingkan \(F_c\) terhadap gaya gesek tipikal peluncur (\(10\text{–}20\text{ N}\)). (3) Evaluasi apakah ukuran fisik governor masih masuk akal untuk dipasang.</p>
  <h4>Contoh &amp; latihan</h4><p>Bola bermassa \(2\text{ kg}\) pada \(r = 0{,}20\text{ m}\) dan \(N = 30\text{ rpm}\) (\(\omega = 3{,}14\text{ rad/s}\)) hanya menghasilkan gaya sentrifugal \(F_c = 2(9{,}87)(0{,}20) \approx 3{,}95\text{ N}\) — kalah telak oleh gesekan peluncur \(10\text{ N}\)! Selain itu tinggi Watt mencapai \(0{,}99\text{ m}\) (hampir 1 meter). Latihan: hitung \(F_c\) dan \(h_{\mathrm{Watt}}\) untuk bola yang sama bila putaran mesin turun ke \(20\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Batas praktis berbeda-beda tergantung mutu bantalan dan usaha katup (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Melengkapi batas atas putaran Watt di Bab 2.C dengan batas bawah putaran sentrifugal.</p>
  <h4>Kesalahan umum</h4><p>Mencoba menyelesaikan masalah putaran sangat rendah hanya dengan memperpanjang lengan Watt hingga melampaui ruang mesin.</p>
  </details>

  <details>
  <summary><h3>B. Solusi mekanis pertama: memasang roda gigi penaik putaran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan strategi klasik menggerakkan poros governor jauh lebih cepat daripada poros utama mesin lewat rasio gear atau sabuk.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung rasio transmisi penaik putaran (step-up ratio) agar governor sentrifugal kembali bekerja di zona optimal.</p>
  <h4>Poin bahasan</h4><ul><li>Poros utama \(30\text{ rpm}\) + rasio \(1:5\) \(\to\) poros governor \(150\text{ rpm}\)</li><li>Gaya sentrifugal meningkat \(5^2 = 25\) kali lipat!</li><li>Tinggi governor menyusut menjadi \(1/25\) (jauh lebih kompak)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(N_{\mathrm{gov}} = i \cdot N_{\mathrm{mesin}}\), dengan rasio penaik \(i &gt; 1\); \(F_{c,\mathrm{baru}} = i^2 F_{c,\mathrm{lama}}\) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan zona putaran kerja optimal governor (misal \(150\text{–}300\text{ rpm}\) untuk Porter atau \(300\text{–}600\text{ rpm}\) untuk Hartnell). (2) Bagi putaran optimal tersebut dengan \(N_{\mathrm{mesin}}\) untuk memperoleh rasio \(i\). (3) Periksa keandalan penggerak sabuk/gir agar tidak putus.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mesin kincir/turbin air lambat berputaran \(30\text{ rpm}\), memasang roda gigi payung/sabuk rasio \(1:10\) memutar governor Hartnell pada \(300\text{ rpm}\) — mengubah gaya sentrifugal dari \(3{,}95\text{ N}\) menjadi \(395\text{ N}\) (100 kali lebih kuat)! Latihan: tentukan rasio penaik putaran minimum agar mesin \(25\text{ rpm}\) dapat memakai governor Porter pada putaran kerja \(150\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Desain dimensi dan kekuatan roda gigi penaik putaran berada di rumpun Elemen Mesin (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan kembali rasio penggerak (14.B) ke penyelesaian batas kecepatan rendah.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan sabuk tunggal tanpa pelindung/deteksi putus pada rasio tinggi (risiko runaway bila sabuk lepas).</p>
  </details>

  <details>
  <summary><h3>C. Solusi mekanis kedua: bola besar dan governor Proell</h3></summary>
  <p><strong>Catatan:</strong> Mengevaluasi batasan pendekatan memperbesar massa bola atau memakai geometri Proell ketika rasio step-up tidak memungkinkan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membandingkan efektivitas menaikkan \(m\) secara langsung versus memakai rasio penaik putaran \(i\).</p>
  <h4>Poin bahasan</h4><ul><li>Menaikkan \(m\) hanya memberi peningkatan linier (\(F_c \propto m\))</li><li>Menaikkan \(i\) memberi peningkatan kuadratik (\(F_c \propto i^2\))</li><li>Keunggulan Proell memberi lengan momen lebih panjang untuk putaran sedang-rendah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Perbandingan efisiensi: \(F_c \propto m \cdot r \cdot i^2\) (Rattan, 2019).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tambahan massa bola yang diperlukan untuk mencapai gaya minimum \(F_c\). (2) Bandingkan berat dan ruang totalnya terhadap opsi rasio gigi \(i\). (3) Pilih opsi dengan bobot dan inersia paling kecil.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk melipatgandakan gaya sentrifugal sebesar 16 kali pada radius dan putaran sama, kita harus memperbesar massa bola menjadi 16 kali lipat (sangat berat dan lamban!), sedangkan rasio transmisi \(1:4\) saja sudah memberi hasil gaya yang sama tanpa menambah beban. Latihan: jelaskan kapan governor Proell dengan rasio \(1:3\) lebih praktis dibanding Watt raksasa \(1:1\).</p>
  <h4>Batas Cakupan</h4><p>Analisis struktur penyangga beban besar masuk ke rumpun Kekuatan Material (Rattan, 2019).</p>
  <h4>Keterkaitan</h4><p>Mensintesis perbandingan 4.C dan 21.B.</p>
  <h4>Kesalahan umum</h4><p>Berusaha mengejar peningkatan gaya kuadratik dengan menambah massa bola yang hanya berefek linier.</p>
  </details>

  <details>
  <summary><h3>D. Kapan beralih ke pengendali alternatif di luar buku ini</h3></summary>
  <p><strong>Catatan:</strong> Menyusun kriteria batas kecepatan sangat rendah (&lt; 15–30 rpm) di mana governor sentrifugal murni wajib diganti teknologi lain (merujuk batas umum di 13.E).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali indikator kapan harus beralih ke governor hidrolik atau kendali kecepatan elektronik.</p>
  <h4>Poin bahasan</h4><ul><li>Putaran poros sangat rendah (&lt; 15 rpm) dengan beban torsi besar</li><li>Kebutuhan akurasi frekuensi sangat ketat (&lt; 0,5%) tanpa droop</li><li>Kebutuhan perubahan setpoint kecepatan jarak jauh atau otomatis</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria pengalihan teknologi: \(N_{\mathrm{mesin}}\), akurasi \(\delta\), dan kebutuhan daya katup (Khurmi &amp; Gupta, 2005).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi apakah rasio step-up \(i\) masih praktis dan aman secara mekanis. (2) Cek apakah effort peluncur masih mampu menggerakkan katup tanpa macet. (3) Bila salah satu gagal, dokumentasikan rekomendasi beralih ke sistem hidrolik/elektronik.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada turbin arus laut atau kincir angin lambat berputaran \(10\text{–}15\text{ rpm}\) yang memicu katup/pitch raksasa, governor sentrifugal mekanis tidak mampu menghasilkan gaya memadai; sistem elektronik/hidrolik menjadi satu-satunya pilihan yang layak. Latihan: tentukan tiga kriteria teknis yang menjadi alasan pengalihan dari governor Hartnell ke governor elektronik.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas rincian arsitektur governor hidrolik atau pengendali elektronik (rumpun Teori Sistem Kendali) (Khurmi &amp; Gupta, 2005).</p>
  <h4>Keterkaitan</h4><p>Selaras penuh dengan Batas Cakupan Buku 53 dan Bab 13.E.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan penggunaan governor sentrifugal tanpa step-up pada aplikasi berputaran sangat rendah hanya demi kesederhanaan awal.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan penutup seluruh seri Blueprint Buku 53</h3></summary>
  <p><strong>Catatan:</strong> Merangkum peta utuh pengetahuan Buku 53—dari Watt, Porter, Proell, Hartnell, sifat statis, effort, gesekan, uji droop, perawatan, hingga batas kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengintegrasikan seluruh prinsip kinematika dan dinamika governor mekanis sebagai dasar perancangan dan transisi ke Buku 54.</p>
  <h4>Poin bahasan</h4><ul><li>Peta konsep Bab 1–21 dalam satu alur kerja desain-uji-rawat</li><li>Keterkaitan ke Buku 52 (Roda Gila) dan Buku 54 (Balancing Massa Berputar)</li><li>Daftar rujukan inti: Rattan (2019), Khurmi &amp; Gupta (2005), Uicker, Pennock, &amp; Shigley (2017)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Integrasi seri Kinematika &amp; Dinamika Mesin: Buku 52 (Roda Gila) \(\to\) Buku 53 (Governor) \(\to\) Buku 54 (Balancing) (Rattan, 2019; Khurmi &amp; Gupta, 2005; Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan pemahaman perbedaan roda gila dan governor (Bab 1). (2) Gunakan prosedur analitis dan grafis yang tepat untuk Watt, Porter, Proell, dan Hartnell (Bab 2–10). (3) Tutup setiap desain atau perbaikan lapangan dengan uji droop dan pemeriksaan gesekan (Bab 11, 19–20).</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memahami pengendalian kecepatan dengan governor, tantangan dinamika mesin berikutnya adalah menyeimbangkan gaya sentrifugal tak diinginkan pada rotor berputar (balancing statik dan dinamis) yang akan dikupas penuh di <strong>Buku 54</strong>. Latihan: rangkum dalam 5 poin kunci persamaan dan batasan utama untuk masing-masing governor Watt, Porter, Proell, dan Hartnell.</p>
  <h4>Batas Cakupan</h4><p>Seluruh materi balancing massa berputar dan resiprokal diserahkan ke Buku 54 dan Buku 55 (Uicker, Pennock, &amp; Shigley, 2017).</p>
  <h4>Keterkaitan</h4><p>Penutup resmi seluruh rangkaian Bab 1–21 Blueprint Buku 53.</p>
  <h4>Kesalahan umum</h4><p>Melewatkan pencatatan satuan SI dan batas asumsi (tanpa oblikuitas, tanpa massa lengan) saat merangkum hasil desain governor.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Khurmi, R. S., &amp; Gupta, J. K. (2005). <em>Theory of Machines</em> (14th ed.). S. Chand &amp; Co. (Bab <em>Governors</em>, hlm. 653–731).</li>
  <li>Rattan, S. S. (2019). <em>Theory of Machines</em> (5th ed.). Tata McGraw-Hill.</li>
  <li>Uicker, J. J., Jr., Pennock, G. R., &amp; Shigley, J. E. (2017). <em>Theory of Machines and Mechanisms</em> (5th ed.). Oxford University Press. ISBN 978-0-19-026448-2.</li>
</ul>

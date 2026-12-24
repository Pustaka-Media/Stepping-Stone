<h1>Momentum Aliran: Gaya pada Nozel, Turbin, dan Sudut Defleksi</h1>

<h2>Identitas dan Batas Cakupan Buku 05</h2>
<p><strong>Bidang:</strong> 02. TEKNIK MESIN | <strong>Cabang:</strong> 03. Konversi Energi dan Termofluida | <strong>Rumpun:</strong> Mekanika Fluida</p>
<p><strong>Batas Cakupan:</strong> Buku ini membahas persamaan momentum aliran berbasis volume kendali (<em>control volume</em>) dan Teorema Transpor Reynolds (RTT) tingkat pengantar; gaya pada <em>fitting</em>, nozel, <em>reducer</em>, <em>diffuser</em>, dan belokan pipa; gaya tumbukan jet pada pelat diam, pelat bergerak, dan mangkuk lengkung; dasar aksi dorong (<em>thrust</em>) jet dan roket tingkat pengantar; aplikasi momen momentum pada rotor dan pelat deflektor; serta analisis jet pada turbin Pelton sekilas. Buku ini <strong>TIDAK</strong> membahas perancangan detail mesin turbin dan kompresor (milik rumpun Turbin, Pompa, dan Kompresor), propulsi roket penuh (di luar cakupan seri ini), maupun aerodinamika pesawat penuh (di luar cakupan seri ini).</p>

<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>[S1]</strong> Çengel, Y. A., &amp; Cimbala, J. M. (2014). <em>Fluid Mechanics: Fundamentals and Applications</em> (3rd ed.). McGraw-Hill. (ISBN 978-0-07-338032-2; Bab 6: Forces Acting on a Control Volume, Linear Momentum Equation, faktor koreksi fluks momentum $\beta$, dan Bab 14–15).</li>
  <li><strong>[S2]</strong> Gerhart, A. L., Hochstein, J. I., &amp; Gerhart, P. M. (2020). <em>Munson, Young and Okiishi's Fundamentals of Fluid Mechanics</em> (9th ed.). John Wiley &amp; Sons. (ISBN 978-1-119-59730-8; Bab 4–5: Reynolds Transport Theorem dan Finite Control Volume Analysis, serta Bab 12).</li>
  <li><strong>[S3]</strong> Fox, R. W., McDonald, A. T., &amp; Mitchell, J. W. (2020). <em>Fox and McDonald's Introduction to Fluid Mechanics</em> (10th ed.). John Wiley &amp; Sons. (ISBN 978-1-119-60376-4; Bab 4: Basic Equations in Integral Form for a Control Volume dan Bab 10: Fluid Machinery).</li>
  <li><strong>[S4]</strong> White, F. M. (2011). <em>Fluid Mechanics</em> (7th ed.). McGraw-Hill. (ISBN 978-0-07-352934-9; Bab 3: Integral Relations for a Control Volume — massa, momentum linear, momentum sudut, dan energi).</li>
</ul>

<h2>Daftar Bab Buku 05</h2>
<ol>
  <li>Bab 1: Hukum Newton Kedua untuk Fluida dan Peta Buku (6 subbab)</li>
  <li>Bab 2: Teorema Transpor Reynolds (RTT) dan Persamaan Momentum Linear (5 subbab)</li>
  <li>Bab 3: Strategi Memilih Volume Kendali dan Diagram Benda Bebas (5 subbab)</li>
  <li>Bab 4: Gaya pada Nozel, Pengecilan Pipa (Reducer), dan Diffuser (5 subbab)</li>
  <li>Bab 5: Gaya pada Belokan Pipa, Fitting, Tee, dan Blok Jangkar (5 subbab)</li>
  <li>Bab 6: Tumbukan Jet (Jet Impingement) pada Pelat Diam (5 subbab)</li>
  <li>Bab 7: Baling-Baling dan Pelat Bergerak (Moving Vanes) (5 subbab)</li>
  <li>Bab 8: Gaya Fluida pada Penggerak, Pancuran, dan Struktur Umum (6 subbab)</li>
  <li>Bab 9: Volume Kendali Tak-Tunak dan Berakselerasi (Pengantar) (5 subbab)</li>
  <li>Bab 10: Dasar Aksi Dorong (Thrust) Jet dan Roket — Pengantar (5 subbab)</li>
  <li>Bab 11: Persamaan Momen Momentum untuk Rotor dan Turbin Impuls (5 subbab)</li>
  <li>Bab 12: Sudut Defleksi, Bentuk Sudu, dan Optimasi Profil (5 subbab)</li>
  <li>Bab 13: Analisis Jet pada Turbin Pelton — Sekilas (5 subbab)</li>
  <li>Bab 14: Studi Kasus Rekayasa Terintegrasi (5 subbab)</li>
  <li>Bab 15: Eksperimen Laboratorium, Pengukuran, dan Analisis Galat (5 subbab)</li>
  <li>Bab 16: Lokakarya Latihan Hitungan Bertingkat (5 subbab)</li>
  <li>Bab 17: Simulasi CFD dan Pemodelan Modern Gaya Aliran (Sekilas) (5 subbab)</li>
  <li>Bab 18: Sintesis Prinsip Momentum dan Peta Belajar Lanjutan (5 subbab)</li>
</ol>

<details>
<summary><h2>Bab 1: Hukum Newton Kedua untuk Fluida dan Peta Buku</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka ini menjembatani hukum kedua Newton pada benda tegar ke analisis fluida yang terus mengalir dan menetapkan batas cakupan buku.</p>

  <details>
  <summary><h3>A. Mengapa Fluida Memerlukan Pendekatan Volume Kendali</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan kelemahan pelacakan partikel satu per satu (Lagrangian) pada aliran pipa atau nozel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan perbedaan sudut pandang sistem Lagrangian dan volume kendali Eulerian untuk menghitung gaya aliran.</p>
  <h4>Poin bahasan</h4>
  <p>Aliran kontinu terdiri atas miliaran molekul yang terus berganti lokasi; insinyur lebih tertarik pada gaya total yang dialami dinding pipa, nozel, atau sudu daripada lintasan tiap molekul. Rujukan inti: [S1] (Bab 6), [S2] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sistem (massa tetap $m$), volume kendali CV (ruang tetap atau bergerak), permukaan kendali CS.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Bandingkan hukum Newton kedua untuk sistem: $\sum \mathbf{F} = \frac{d(m\mathbf{V})}{dt}\Big|_{\text{sys}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Air mengalir melalui selang pemadam pada laju massa $\dot{m} = 18\,\text{kg/s}$ dari diam ke kecepatan $v = 25\,\text{m/s}$ → hasil: diperlukan gaya dorong neto sebesar $F = 18 \times 25 = 450\,\text{N}$ untuk mempercepat air di dalam CV.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar konseptual; belum membahas derivasi lengkap RTT (Bab 2).</p>
  <h4>Keterkaitan</h4>
  <p>Membuka seluruh buku dan menjadi dasar Bab 2.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gaya pada dinding nozel semata-mata berasal dari tekanan statis tanpa memperhitungkan perubahan momentum.</p>
  </details>

  <details>
  <summary><h3>B. Fluks Momentum dan Definisi Laju Aliran Massa</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan besaran dasar $\dot{m}$ dan momentum per satuan waktu $\dot{m}\mathbf{V}$ yang melintasi batas CV.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung laju aliran massa dan laju fluks momentum rata-rata pada penampang pipa berkecepatan seragam.</p>
  <h4>Poin bahasan</h4>
  <p>Laju aliran massa bergantung pada massa jenis $\rho$, kecepatan normal rata-rata $V$, dan luas penampang $A$. Perkalian $\dot{m}V$ memiliki dimensi gaya (newton). Rujukan inti: [S1] (Sec. 6-4), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa jenis $\rho$ ($\text{kg/m}^3$), luas $A$ ($\text{m}^2$), laju aliran volumetrik $Q$ ($\text{m}^3/\text{s}$), fluks momentum $\dot{m}V$ (N).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{m} = \rho A V = \rho Q$ dan fluks momentum rata-rata $\dot{M} = \dot{m}V = \rho A V^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa berdiameter $D = 0{,}10\,\text{m}$ ($A = 7{,}854\times 10^{-3}\,\text{m}^2$) mengalirkan air ($\rho = 1000\,\text{kg/m}^3$) dengan $V = 4{,}0\,\text{m/s}$ → hasil: $\dot{m} = 31{,}42\,\text{kg/s}$ dan fluks momentum $\dot{m}V = 125{,}7\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi fluida inkompresibel dan profil kecepatan seragam ($\beta = 1$).</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai di seluruh hitungan gaya Bab 3–16.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan kecepatan km/jam langsung ke rumus tanpa mengonversi ke m/s.</p>
  </details>

  <details>
  <summary><h3>C. Besaran Vektor Gaya dan Momentum</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa persamaan momentum harus dipecah menjadi komponen skalar sumbu $x$, $y$, dan $z$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguraikan vektor fluks momentum masuk dan keluar ke komponen ortogonal sebelum menjumlahkannya.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari persamaan energi Bernoulli yang skalar, momentum adalah vektor. Perubahan arah aliran tanpa perubahan besar kecepatan tetap menghasilkan gaya besar. Rujukan inti: [S2] (Bab 5), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Vektor kecepatan $\mathbf{V} = u\mathbf{i} + v\mathbf{j} + w\mathbf{k}$, sudut arah $\theta$ terhadap sumbu $x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sum F_x = \sum (\dot{m} u)_{\text{out}} - \sum (\dot{m} u)_{\text{in}}$ dan $\sum F_y = \sum (\dot{m} v)_{\text{out}} - \sum (\dot{m} v)_{\text{in}}$ untuk aliran tunak.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet air dengan $\dot{m} = 10\,\text{kg/s}$ dan laju $20\,\text{m/s}$ berbelok $90^\circ$ ke arah $+y$ → hasil: perubahan momentum arah $x$ adalah $0 - 200 = -200\,\text{N}$, sedangkan arah $y$ adalah $+200 - 0 = +200\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran tunak satu dimensi pada saluran masuk dan keluar.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan diagram benda bebas Bab 3 dan belokan pipa Bab 5.</p>
  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan nilai laju $V_{\text{out}} - V_{\text{in}}$ secara skalar sehingga menghasilkan gaya nol pada belokan $90^\circ$.</p>
  </details>

  <details>
  <summary><h3>D. Klasifikasi Gaya pada Volume Kendali: Gaya Permukaan dan Gaya Tubuh</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan gaya tekanan, gaya geser, gaya reaksi tumpuan, serta gaya gravitasi (berat fluida di dalam CV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengidentifikasi seluruh gaya luar yang bekerja pada CV dalam diagram benda bebas.</p>
  <h4>Poin bahasan</h4>
  <p>Gaya tubuh (*body force*) bekerja di seluruh volume fluida (terutama gravitasi $W = mg = \rho g \mathcal{V}$). Gaya permukaan (*surface force*) meliputi tekanan gage $pA$, gaya viskos, serta gaya reaksi jangkar/baut $R_x, R_y$. Rujukan inti: [S1] (Sec. 6-3), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan gage $p_g = p_{\text{abs}} - p_{\text{atm}}$, volume CV $\mathcal{V}$ ($\text{m}^3$), gaya reaksi eksternal $\mathbf{R}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sum \mathbf{F}_{\text{CV}} = \mathbf{F}_{\text{tekanan}} + \mathbf{F}_{\text{reaksi}} + \mathbf{F}_{\text{geser}} + \mathbf{W}_{\text{fluida}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ruang CV berisi $0{,}25\,\text{m}^3$ air ($\rho = 1000\,\text{kg/m}^3$, $g = 9{,}81\,\text{m/s}^2$) → hasil: berat fluida yang masuk komponen vertikal $-y$ adalah $W = 2452{,}5\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk jet bebas di udara terbuka, tekanan di permukaan jet bernilai $p_g = 0$.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat langsung untuk penyusunan FBD di Bab 3–7.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan tekanan absolut pada CV terbuka alih-alih tekanan gage sehingga menghasilkan gaya semu dari atmosfer di sekeliling pipa.</p>
  </details>

  <details>
  <summary><h3>E. Alat Ukur dan Validasi Eksperimental Gaya Jet</h3></summary>
  <p><strong>Catatan:</strong> Mengenal prinsip sel beban (*load cell*) dan neraca jet (*impact of jet apparatus*) di laboratorium mekanika fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghubungkan pembacaan alat ukur gaya jet dengan prediksi teoretis persamaan momentum.</p>
  <h4>Poin bahasan</h4>
  <p>Alat *impact of jet* menimbang gaya vertikal akibat semburan air pada pelat datar, kerucut, atau mangkuk setengah bola. Perbedaan pembacaan dengan teori berasal dari kehilangan gesek dan semburan tidak simetris. Rujukan inti: [S2] (Bab 5), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya terukur $F_{\text{ukur}}$ (N), gaya teoretis $F_{\text{teori}}$ (N), galat relatif $\varepsilon = |F_{\text{ukur}} - F_{\text{teori}}| / F_{\text{teori}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\varepsilon (\%) = \frac{|F_{\text{ukur}} - F_{\text{teori}}|}{F_{\text{teori}}} \times 100\%$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika teori memprediksi $F_{\text{teori}} = 12{,}5\,\text{N}$ dan sel beban membaca $11{,}9\,\text{N}$ → hasil: galat relatif $\varepsilon = 4{,}8\%$ (tipikal untuk pelat uji laboratorium).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip pengukuran gaya fluida, bukan kalibrasi elektronik *strain gauge*.</p>
  <h4>Keterkaitan</h4>
  <p>Mendukung verifikasi latihan praktikum Bab 15 dan 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tinggi jatuhnya jet dari ujung nozel ke pelat sehingga kecepatan tumbuk dihitung terlalu besar.</p>
  </details>

  <details>
  <summary><h3>F. Batas Cakupan Buku terhadap Turbin, Propulsi, dan Aerodinamika</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan batas tegas agar pembaca mengetahui buku rujukan untuk analisis mesin turbo dan propulsi penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan cakupan buku ini dari buku Turbin/Pompa, roket penuh, dan aerodinamika pesawat.</p>
  <h4>Poin bahasan</h4>
  <p>Buku ini memfokuskan persamaan momentum integral pada nozel, belokan, pelat deflektor, pengantar *thrust* jet/roket, serta sketsa awal roda Pelton. Analisis perancangan sudu turbin multi-tingkat, kompresor aksial, siklus roket, dan polar sayap pesawat berada di luar cakupan. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4, 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Analisis CV integral vs analisis diferensial/CFD dan perancangan mesin turbo penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan kriteria pilihan: bila masalah diselesaikan dengan keseimbangan batas masuk-keluar CV, materi berada di buku ini.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kasus gaya baut pada belokan $90^\circ$ pipa air masuk ke buku ini; kasus desain aerofoil sayap pesawat transonik berada di luar cakupan.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku konsisten untuk seluruh 18 bab buku.</p>
  <h4>Keterkaitan</h4>
  <p>Merangkum batas yang diuji ulang pada Bab 18.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan analisis sudut defleksi sederhana pada sudu tunggal dengan perancangan ruang bakar roket kriogenik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Teorema Transpor Reynolds (RTT) dan Persamaan Momentum Linear</h2></summary>
<p><strong>Catatan:</strong> Bab ini menurunkan persamaan momentum linear dari Teorema Transpor Reynolds secara ringkas dan operasional.</p>

  <details>
  <summary><h3>A. Bentuk Umum Teorema Transpor Reynolds untuk Properti Ekstensif</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan laju perubahan properti sistem $B$ dengan laju perubahan di dalam CV ditambah fluks bersih melintasi CS.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan persamaan RTT dan menjelaskan arti fisik suku lokal serta suku konvektif.</p>
  <h4>Poin bahasan</h4>
  <p>RTT memetakan sifat ekstensif $B$ (massa, momentum, energi) dan sifat intensif $b = B/m$. Suku $\frac{\partial}{\partial t}\int_{\text{CV}} \rho b\,d\mathcal{V}$ adalah perubahan tak-tunak di dalam CV; suku integral permukaan adalah aliran neto keluar dikurangi masuk. Rujukan inti: [S2] (Sec. 4.4), [S4] (Sec. 3.2).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Properti ekstensif $B$, properti intensif $b = B/m$, vektor normal satuan luar $\mathbf{n}$, kecepatan relatif $\mathbf{V}_r$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{dB_{\text{sys}}}{dt} = \frac{\partial}{\partial t}\int_{\text{CV}} \rho b\,d\mathcal{V} + \int_{\text{CS}} \rho b (\mathbf{V}_r \cdot \mathbf{n})\,dA$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika tangki bercabang menerima aliran masuk $\dot{m}_{\text{in}} = 12\,\text{kg/s}$ dan satu pipa keluar mengalirkan $\dot{m}_{1,\text{out}} = 7{,}5\,\text{kg/s}$ pada kondisi tunak ($B=m, b=1$) → hasil: fluks massa keluar pipa kedua wajib $\dot{m}_{2,\text{out}} = 4{,}5\,\text{kg/s}$ agar $\sum \dot{m}_{\text{out}} = \sum \dot{m}_{\text{in}}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Penurunan geometris penuh pada bidang sembarang dibatasi agar langsung siap pakai.</p>
  <h4>Keterkaitan</h4>
  <p>Mendasari penurunan Bab 2.B dan Bab 2.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Membalik tanda perkalian titik $\mathbf{V}_r \cdot \mathbf{n}$ sehingga aliran masuk dianggap positif.</p>
  </details>

  <details>
  <summary><h3>B. Substitusi Momentum Linear ke dalam RTT</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan momentum integral dengan menetapkan $B = m\mathbf{V}$ dan $b = \mathbf{V}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menurunkan persamaan momentum linear lengkap untuk volume kendali inersial.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $\frac{d(m\mathbf{V})_{\text{sys}}}{dt} = \sum \mathbf{F}$, substitusi ke RTT menghasilkan persamaan momentum linear integral untuk sistem koordinat diam atau berkecepatan konstan. Rujukan inti: [S1] (Sec. 6-4), [S3] (Sec. 4.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momentum linear $m\mathbf{V}$ ($\text{kg}\cdot\text{m/s}$), gaya neto $\sum \mathbf{F}$ (N), kecepatan fluida $\mathbf{V}$ (m/s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sum \mathbf{F} = \frac{\partial}{\partial t}\int_{\text{CV}} \rho \mathbf{V}\,d\mathcal{V} + \int_{\text{CS}} \rho \mathbf{V}(\mathbf{V}\cdot\mathbf{n})\,dA$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki vertikal diisi air dari bawah dengan laju masuk konstan $\dot{m} = 8\,\text{kg/s}$ pada kecepatan naik rata-rata $V_y = 0{,}5\,\text{m/s}$ → hasil: laju akumulasi momentum vertikal di dalam CV adalah $\frac{\partial}{\partial t}(m V_y) = 8 \times 0{,}5 = 4{,}0\,\text{N}$ (tidak nol meski debit tetap).</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku pada kerangka acuan inersial (tak-dipercepat).</p>
  <h4>Keterkaitan</h4>
  <p>Kerangka berakselerasi dibahas terpisah pada Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghapus suku tak-tunak ketika massa air di dalam tangki atau roket berubah terhadap waktu.</p>
  </details>

  <details>
  <summary><h3>C. Penyederhanaan Aliran Tunak dengan Penampang Masuk/Keluar Terdiskretisasi</h3></summary>
  <p><strong>Catatan:</strong> Mengubah bentuk integral permukaan menjadi penjumlahan aljabar praktis untuk saluran pipa dan nozel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerapkan persamaan momentum tunak untuk satu atau banyak saluran masuk dan keluar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sebagian besar aplikasi teknik mesin tunak dengan aliran satu dimensi di tiap flens, integral permukaan menyederhana menjadi selisih $\sum \beta \dot{m} \mathbf{V}$ keluar dikurangi masuk. Rujukan inti: [S1] (Sec. 6-4), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jumlah saluran masuk dan keluar diskret, faktor koreksi fluks momentum $\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sum \mathbf{F} = \sum_{\text{out}} \beta \dot{m} \mathbf{V} - \sum_{\text{in}} \beta \dot{m} \mathbf{V}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aliran tunggal satu masuk satu keluar pada nozel lurus ($\beta = 1$) dengan $V_1 = 2\,\text{m/s}$, $V_2 = 10\,\text{m/s}$, $\dot{m} = 15\,\text{kg/s}$ → hasil: selisih fluks momentum $15(10 - 2) = 120\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran harus tunak ($\partial/\partial t = 0$) dan kerangka CV tidak dipercepat.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada Bab 4 (nozel), Bab 5 (belokan), dan Bab 6 (pelat).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tanda negatif pada kecepatan masuk saat aliran masuk berlawanan arah sumbu koordinat yang dipilih.</p>
  </details>

  <details>
  <summary><h3>D. Faktor Koreksi Fluks Momentum ($\beta$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pengaruh profil kecepatan tak-seragam (laminar parabolik vs turbulen) terhadap fluks momentum sebenarnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung dan memilih nilai $\beta$ untuk aliran laminar di pipa maupun aliran turbulen.</p>
  <h4>Poin bahasan</h4>
  <p>Karena momentum bergantung pada kuadrat kecepatan ($V^2$), rata-rata kuadrat selalu lebih besar atau sama dengan kuadrat rata-rata. Aliran laminar penuh di pipa bundar memiliki $\beta = 4/3 \approx 1{,}33$, sedangkan aliran turbulen memiliki $\beta \approx 1{,}01\text{–}1{,}04$. Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan rata-rata $V_{\text{avg}}$, kecepatan lokal $u(r)$, faktor koreksi $\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\beta = \frac{1}{A V_{\text{avg}}^2} \int_A u^2\,dA$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk aliran laminar pipa $u(r) = 2V_{\text{avg}}(1 - r^2/R^2)$ dengan $\dot{m}V_{\text{avg}} = 60\,\text{N}$ → hasil: fluks momentum aktual $\beta \dot{m} V_{\text{avg}} = (4/3)(60) = 80\,\text{N}$ (lebih besar $33\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Profil kecepatan dianggap simetri aksial penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Mencegah *underdesign* pada perhitungan gaya saluran ber-Reynolds rendah (oli kental) di Bab 4.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai faktor koreksi energi kinetik $\alpha = 2{,}0$ sebagai pengganti faktor koreksi momentum $\beta = 4/3$.</p>
  </details>

  <details>
  <summary><h3>E. Pengantar Momen Momentum untuk Aliran Berputar</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan hubungan torsi poros dengan laju perubahan momentum sudut fluida.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan persamaan torsi tunak untuk aliran yang masuk dan keluar secara tangensial pada rotor.</p>
  <h4>Poin bahasan</h4>
  <p>Bila gaya menghasilkan rotasi terhadap sumbu poros, persamaan momen momentum (persamaan Euler turbomesin) menghubungkan torsi poros $T_{\text{poros}}$ dengan hasil kali silang $\mathbf{r} \times \dot{m}\mathbf{V}$. Rujukan inti: [S1] (Sec. 6-6), [S4] (Sec. 3.6).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari $r$ (m), komponen kecepatan tangensial $V_\theta$ (m/s), torsi $T$ ($\text{N}\cdot\text{m}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sum T = \sum_{\text{out}} r \dot{m} V_\theta - \sum_{\text{in}} r \dot{m} V_\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Alat penyiram rumput putar berjari-jari $r = 0{,}20\,\text{m}$ menyemprotkan air $\dot{m} = 0{,}5\,\text{kg/s}$ pada $V_\theta = 8\,\text{m/s}$ (masuk radial $V_{\theta,\text{in}} = 0$) → hasil: torsi putar reaksi $T = 0{,}20 \times 0{,}5 \times 8 = 0{,}80\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada pengantar untuk mendukung bab turbin impuls dan *sprinkler*; desain kompresor berada di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan ulang pada analisis rotor dan Pelton di Bab 11–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan laju kecepatan total $V$ alih-alih komponen tangensial $V_\theta$ yang tegak lurus lengan momen $r$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Strategi Memilih Volume Kendali dan Diagram Benda Bebas</h2></summary>
<p><strong>Catatan:</strong> Ketepatan memilih batas CV dan menuliskan gaya tekanan gage adalah penentu utama keberhasilan analisis momentum.</p>

  <details>
  <summary><h3>A. Aturan Emas Penempatan Permukaan Kendali (CS)</h3></summary>
  <p><strong>Catatan:</strong> Menetapkan empat kriteria penempatan CS agar gaya tak-diketahui terisolasi dengan mudah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih batas CV yang memotong flens pipa tegak lurus arah aliran dan melewati titik tumpuan gaya.</p>
  <h4>Poin bahasan</h4>
  <p>Letakkan CS tepat di tempat parameter ($p, V, A$) diketahui atau mudah dihitung, potong tegak lurus vektor kecepatan, dan hindari area pusaran dalam di dekat sambungan. Rujukan inti: [S1] (Sec. 6-3), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas tetap (*fixed CV*), batas bergerak (*moving CV*), batas deformasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Urutan memilih CV: (1) identifikasi gaya target $\mathbf{R}$, (2) bungkus benda yang memunculkan $\mathbf{R}$ sebagai gaya reaksi potong baut/tumpuan, (3) pastikan CS memotong permukaan bertekanan seragam.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menghitung gaya baut flens nozel berdiameter dalam $D_1 = 0{,}10\,\text{m}$ ($A_1 = 7{,}854\times 10^{-3}\,\text{m}^2$) pada $p_{1,g} = 200\,\text{kPa}$, letakkan CS tepat memotong sambungan flens dan jet bebas keluar → hasil: gaya tekanan terisolasi di CS masuk sebesar $p_1 A_1 = 1571\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Membahas pemilihan geometri CV, belum memasukkan perhitungan kehilangan energi.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan di setiap studi kasus Bab 4–14.</p>
  <h4>Kesalahan umum</h4>
  <p>Menempatkan CS tepat di dalam belokan tajam tempat distribusi tekanan sangat tidak seragam.</p>
  </details>

  <details>
  <summary><h3>B. Konvensi Tanda Tekanan Gage versus Tekanan Absolut</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa tekanan atmosfer luar saling meniadakan pada CV tertutup bila menggunakan tekanan gage.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menunjukkan secara matematis bahwa gaya neto dari tekanan atmosfer seragam pada seluruh permukaan tertutup bernilai nol.</p>
  <h4>Poin bahasan</h4>
  <p>Jika tekanan atmosfer $p_{\text{atm}}$ bekerja merata pada seluruh batas CS tertutup, resultannya selalu nol ($\int_{\text{CS}} p_{\text{atm}} \mathbf{n}\,dA = 0$). Oleh karena itu, seluruh tekanan aliran boleh diganti dengan tekanan gage $p_g = p - p_{\text{atm}}$. Rujukan inti: [S1] (Sec. 6-3), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan absolut $p_{\text{abs}}$, tekanan atmosfer $p_{\text{atm}}$, tekanan gage $p_g$ (Pa).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{F}_{p,\text{neto}} = -\int_{\text{CS}} p_g \mathbf{n}\,dA$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ujung nozel keluar ke udara bebas ($p_g = 0$) sedangkan pangkal flens berdiameter $0{,}1\,\text{m}$ bertekanan $p_g = 300\,\text{kPa}$ → hasil: gaya tekanan masuk adalah $p_g A_1 = 300{,}000 \times 7{,}854\times 10^{-3} = 2356{,}2\,\text{N}$ ke arah aliran.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya berlaku bila tekanan atmosfer di sekeliling CV seragam (tidak berlaku untuk roket di perubahan ketinggian ekstrem tanpa penyesuaian).</p>
  <h4>Keterkaitan</h4>
  <p>Kritsal untuk Bab 4 (nozel), Bab 5 (belokan), dan Bab 10 (dasar *thrust*).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur tekanan gage pada inlet dengan tekanan absolut ($101{,}3\,\text{kPa}$) pada outlet jet bebas.</p>
  </details>

  <details>
  <summary><h3>C. Memisahkan Gaya Fluida pada Dinding dari Gaya Dinding pada Fluida</h3></summary>
  <p><strong>Catatan:</strong> Menghindari kesalahan arah gaya akibat tertukarnya hukum aksi-reaksi Newton ketiga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menerjemahkan gaya reaksi pada CV ($\mathbf{R}_{\text{dinding}\to\text{fluida}}$) menjadi gaya yang ditanggung baut/pondasi ($\mathbf{F}_{\text{fluida}\to\text{dinding}}$).</p>
  <h4>Poin bahasan</h4>
  <p>Dalam persamaan momentum CV, suku $\mathbf{R}$ adalah gaya yang diberikan dinding/baut *kepada fluida*. Sesuai hukum ketiga Newton, gaya yang dirasakan struktur pipa atau pondasi adalah kebalikannya ($-\mathbf{R}$). Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>$\mathbf{R}$ (gaya luar pada CV fluida), $\mathbf{F}_{\text{jangkar}} = -\mathbf{R}$ (gaya fluida pada struktur).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{F}_{\text{fluida}\to\text{baut}} = -\mathbf{R}_{\text{baut}\to\text{fluida}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila perhitungan menghasilkan $R_x = -2400\,\text{N}$ (menahan CV fluida ke kiri) → hasil: fluida sebenarnya menarik/mendorong nozel ke kanan ($+2400\,\text{N}$), sehingga baut mengalami tegangan tarik sebesar $2400\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Gaya reaksi adalah resultan bersih seluruh baut/tumpuan pada sambungan.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat penting bagi perancangan baut dan pondasi pipa Bab 5.E dan Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Melaporkan arah gaya tumpuan terbalik sehingga blok jangkar beton dipasang di sisi pipa yang salah.</p>
  </details>

  <details>
  <summary><h3>D. Integrasi Persamaan Kontinuitas dan Bernoulli sebagai Persamaan Bantu</h3></summary>
  <p><strong>Catatan:</strong> Menggabungkan kekekalan massa dan persamaan Bernoulli untuk mencari kecepatan dan tekanan yang belum diketahui.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyusun rangkaian tiga langkah: kontinuitas $\to$ Bernoulli $\to$ momentum linear.</p>
  <h4>Poin bahasan</h4>
  <p>Persamaan momentum saja sering menyisakan tiga besaran belum diketahui ($V_2$, $p_1$, dan $R_x$). Kontinuitas memberikan $V_2$ dari rasio luas; Bernoulli memberikan $p_1$ dari selisih energi kinetik (jika kehilangan gesek kecil). Rujukan inti: [S1] (Sec. 6-4), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas $A_1, A_2$, rasio diameter $d_2/d_1$, tekanan gage $p_1$, kecepatan $V_1, V_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_2 = V_1(A_1/A_2)$ dan $p_1 = \frac{1}{2}\rho (V_2^2 - V_1^2)$ (untuk aliran horizontal ke udara bebas $p_2 = 0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nozel menyempit dari $A_1 = 0{,}01\,\text{m}^2$ ke $A_2 = 0{,}002\,\text{m}^2$ mengalirkan air pada $Q = 0{,}04\,\text{m}^3/\text{s}$ → hasil: $V_1 = 4\,\text{m/s}$, $V_2 = 20\,\text{m/s}$, dan tekanan gage pangkal $p_1 = 0{,}5(1000)(400 - 16) = 192\,\text{kPa}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Persamaan Bernoulli mengasumsikan aliran tak-viskos, inkompresibel, dan tanpa kerja poros di antara kedua penampang.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi resep standar perhitungan nozel dan belokan pada Bab 4–5.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai persamaan Bernoulli tanpa memperhitungkan kerugian head mayor/minor pada pipa sangat panjang atau belokan sangat kasar.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Tujuh Langkah Penyelesaian Soal Momentum</h3></summary>
  <p><strong>Catatan:</strong> Merangkum alur kerja sistematis dari sketsa geometri hingga verifikasi fisik tanda vektor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengikuti tujuh langkah baku tanpa melewatkan suku berat, tekanan, atau faktor koreksi.</p>
  <h4>Poin bahasan</h4>
  <p>Tujuh langkah tersebut adalah: (1) sketsa & sumbu $xy$, (2) batas CV & CS, (3) FBD gaya permukaan/tubuh, (4) cek asumsi (tunak/inkompresibel/inersial), (5) tulis kontinuitas, (6) tulis Bernoulli/energi bila perlu, (7) pecahkan momentum skalar dan cek arah fisik. Rujukan inti: [S1] (Bab 6), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sumbu referensi positif, daftar asumsi eksplisit, verifikasi dimensi N.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Uji satuan konsisten: $[\rho Q V] = (\text{kg/m}^3)(\text{m}^3/\text{s})(\text{m/s}) = \text{kg}\cdot\text{m/s}^2 = \text{N}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Keran taman memancarkan air $Q = 0{,}0005\,\text{m}^3/\text{s}$ ($\rho = 1000\,\text{kg/m}^3$) pada $V_2 = 12\,\text{m/s}$ ke arah $+x$ → hasil: uji satuan dan tanda memberi $\dot{m}V_2 = 6{,}0\,\text{N}$, sehingga gaya reaksi yang dirasakan tangan adalah $-6{,}0\,\text{N}$ (ke belakang).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk seluruh soal volume kendali tunak inersial.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi acuan langsung lokakarya hitungan Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung memasukkan angka ke rumus akhir tanpa menggambar diagram benda bebas terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Gaya pada Nozel, Pengecilan Pipa (Reducer), dan Diffuser</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan momentum pada perubahan penampang lurus guna menghitung gaya tarik atau tekan pada sambungan flens.</p>

  <details>
  <summary><h3>A. Gaya Aksial pada Nozel Horizontal Menuju Udara Bebas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya baut penahan nozel selang pemadam atau nozel pencuci industri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menurunkan dan menghitung gaya aksial bersih pada sambungan flens nozel horizontal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada nozel horizontal yang memancarkan air ke atmosfer, terdapat dua gaya yang biasanya berlawanan: dorongan tekanan masuk $p_1 A_1$ (menarik nozel maju) dan perubahan momentum $\dot{m}(V_2 - V_1)$. Resultan akhir selalu menarik nozel berlawanan arah jet. Rujukan inti: [S1] (Sec. 6-4), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan gage inlet $p_1$, luas $A_1, A_2$, kecepatan $V_1, V_2$, gaya tahan flens $F_x$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{nozel}\to\text{baut}} = p_1 A_1 - \dot{m}(V_2 - V_1)$ (nilai positif berarti tertarik ke arah pancaran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nozel horizontal ($A_1 = 0{,}01\,\text{m}^2$, $A_2 = 0{,}002\,\text{m}^2$, $Q = 0{,}04\,\text{m}^3/\text{s}$, $p_1 = 192\,\text{kPa}$) → hasil: $p_1 A_1 = 1920\,\text{N}$, $\dot{m}(V_2 - V_1) = 40(20-4) = 640\,\text{N}$, gaya tarik baut $1280\,\text{N}$ ke arah aliran (baut memegang nozel ke kiri).</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran horizontal sehingga berat fluida tidak masuk sumbu $x$.</p>
  <h4>Keterkaitan</h4>
  <p>Dasar perhitungan nozel jet pada turbin Pelton (Bab 13).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira gaya dorong total sama dengan $\dot{m}V_2$ saja tanpa memperhitungkan gaya tekanan pangkal $p_1 A_1$.</p>
  </details>

  <details>
  <summary><h3>B. Analisis Pengecil Pipa (Reducer) Bertekanan Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya pada *reducer* saat kedua sisi masih terhubung ke pipa bertekanan ($p_2 \gt 0$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya aksial ketika saluran keluar tidak terbuka ke atmosfer.</p>
  <h4>Poin bahasan</h4>
  <p>Berbeda dari nozel bebas, *reducer* tertutup memiliki gaya tekanan balik $-p_2 A_2$ pada sisi keluar yang melawan tekanan masuk $+p_1 A_1$. Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan gage masuk $p_1$ dan keluar $p_2$, luas $A_1, A_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = p_1 A_1 - p_2 A_2 - \dot{m}(V_2 - V_1)$ (gaya yang bekerja pada struktur *reducer* ke arah $+x$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pipa $A_1 = 0{,}02\,\text{m}^2$ ($p_1 = 250\,\text{kPa}, V_1 = 2\,\text{m/s}$) mengecil ke $A_2 = 0{,}005\,\text{m}^2$ ($V_2 = 8\,\text{m/s}, p_2 = 220\,\text{kPa}$, $\dot{m} = 40\,\text{kg/s}$) → hasil: $F_x = 5000 - 1100 - 40(6) = 3660\,\text{N}$ ke arah $+x$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kehilangan gesekan lokal *reducer* diabaikan pada analisis ideal.</p>
  <h4>Keterkaitan</h4>
  <p>Berpasangan dengan Bab 4.C untuk ekspansi aliran (*diffuser*).</p>
  <h4>Kesalahan umum</h4>
  <p>Menghilangkan suku $-p_2 A_2$ sehingga mengira gaya pada *reducer* sama seperti nozel terbuka.</p>
  </details>

  <details>
  <summary><h3>C. Gaya pada Diffuser dan Perlambatan Aliran</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kebalikan nozel: pelebaran penampang yang memperlambat kecepatan dan menaikkan tekanan statis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya pada *diffuser* dan menjelaskan perubahan tanda suku momentum.</p>
  <h4>Poin bahasan</h4>
  <p>Pada *diffuser*, $V_2 \lt V_1$ sehingga $\dot{m}(V_2 - V_1)$ bernilai negatif. Perubahan momentum ini justru menambah gaya dorong ke arah depan atau menciptakan beban tekan pada penyangga aksial. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio luas ekspansi $A_2/A_1$, sudut bukaan *diffuser* $\phi$ (umumnya $6^\circ\text{–}10^\circ$ untuk mencegah separasi).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = p_1 A_1 - p_2 A_2 + \dot{m}(V_1 - V_2)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Ekspansi bertahap ($A_1 = 0{,}005\,\text{m}^2, V_1 = 8\,\text{m/s}, p_1 = 100\,\text{kPa}$) ke $A_2 = 0{,}02\,\text{m}^2$ ($V_2 = 2\,\text{m/s}, p_2 = 130\,\text{kPa}$, $\dot{m} = 40\,\text{kg/s}$) → hasil: $F_x = 500 - 2600 + 40(6) = -1860\,\text{N}$ (terdorong ke arah $-x$, berlawanan aliran).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan separasi lapisan batas pada sudut bukaan tajam.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan kerugian ekspansi tiba-tiba (*Borda-Carnot*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memasukkan rumus Bernoulli ideal pada *diffuser* bersudut lebar ($\gt 30^\circ$) yang mengalami separasi aliran berat.</p>
  </details>

  <details>
  <summary><h3>D. Nozel Vertikal dan Pengaruh Berat Kolom Fluida</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan gaya gravitasi fluida di dalam tubuh nozel pada sumbu vertikal $y$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggabungkan gaya berat $W = \rho g \mathcal{V}$ dan perubahan elevasi $\Delta z$ ke analisis nozel vertikal.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk nozel yang menghadap ke atas atau bawah, berat volume fluida di dalam kerucut nozel menambah gaya ke bawah ($-y$), sedangkan persamaan Bernoulli menyertakan perbedaan ketinggian $\rho g (z_2 - z_1)$. Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Volume dalam nozel $\mathcal{V}_{\text{noz}}$ ($\text{m}^3$), beda elevasi $z_2 - z_1$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_y = -p_1 A_1 + W_{\text{fluida}} + \dot{m}(V_2 - V_1)$ (dengan sumbu $+y$ ke atas, arah jet ke atas).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nozel menghadap ke atas memuat air $\mathcal{V} = 0{,}015\,\text{m}^3$ ($W = 147{,}2\,\text{N}$), $p_1 A_1 = 1000\,\text{N}$, dan $\dot{m}(V_2 - V_1) = 450\,\text{N}$ → hasil: gaya vertikal yang diberikan baut pada CV fluida $R_y = -1000 + 147{,}2 + 450 = -402{,}8\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Volume kerucut dihitung dari rumus $\mathcal{V} = \frac{1}{3}\pi h(r_1^2 + r_1 r_2 + r_2^2)$.</p>
  <h4>Keterkaitan</h4>
  <p>Memperluas kemampuan Bab 4.A ke tata letak vertikal seperti pancuran atau *fire monitor*.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan berat air di dalam nozel berdiameter besar sehingga perhitungan baut vertikal meleset.</p>
  </details>

  <details>
  <summary><h3>E. Efek Gesekan dan Koefisien Kecepatan Nozel ($C_v$)</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kecepatan aktual jet dengan kecepatan ideal akibat rugi gesekan dinding nozel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengoreksi kecepatan keluar dan gaya dorong jet menggunakan koefisien kecepatan $C_v$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada nozel nyata, rugi viskositas menurunkan kecepatan pancaran menjadi $V_{\text{akt}} = C_v V_{\text{ideal}}$ (tipikal $C_v = 0{,}95\text{–}0{,}99$ untuk nozel halus). Karena fluks momentum sebanding $V^2$, penurunan $3\%$ kecepatan memangkas gaya momentum hampir $6\%$. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien kecepatan $C_v$, koefisien kontraksi $C_c$, koefisien debit $C_d = C_c C_v$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_{\text{akt}} = C_v \sqrt{2 p_1 / \rho}$ dan $\dot{M}_{\text{akt}} = C_v^2 \dot{M}_{\text{ideal}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika nozel dengan $C_v = 0{,}96$ memiliki fluks momentum ideal $500\,\text{N}$ → hasil: fluks momentum aktual $0{,}96^2 \times 500 = 460{,}8\,\text{N}$ (turun $7{,}8\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada fluida inkompresibel dan tekanan sedang.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai ulang pada analisis efisiensi nozel Pelton Bab 13.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kehilangan $4\%$ kecepatan hanya mengurangi daya dan gaya momentum sebesar $4\%$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Gaya pada Belokan Pipa, Fitting, Tee, dan Blok Jangkar</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas analisis 1D menjadi masalah dua dimensi ($x, y$) pada jaringan pipa industri dan distribusi air.</p>

  <details>
  <summary><h3>A. Belokan Pipa $90^\circ$ pada Bidang Horizontal</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kedua komponen gaya reaksi ($R_x, R_y$) serta resultan gaya dan sudut kerjanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung besar dan arah gaya jangkar pada belokan siku $90^\circ$ horizontal.</p>
  <h4>Poin bahasan</h4>
  <p>Pada belokan $90^\circ$ (masuk $+x$, keluar $+y$), tekanan masuk $p_1 A_1$ dan momentum masuk $\dot{m}V_1$ sama-sama mendorong siku ke kanan ($+x$), sedangkan tekanan keluar $p_2 A_2$ dan reaksi momentum keluar $\dot{m}V_2$ sama-sama mendorong siku ke bawah ($-y$). Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen reaksi $R_x, R_y$, magnitudo $R = \sqrt{R_x^2 + R_y^2}$, sudut $\theta_R = \arctan(R_y/R_x)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_x = -p_1 A_1 - \dot{m}V_1$ dan $R_y = p_2 A_2 + \dot{m}V_2$ (gaya dinding pada fluida CV).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Belokan $90^\circ$ berdiameter seragam ($A = 0{,}01\,\text{m}^2$, $p_1 = p_2 = 200\,\text{kPa}$, $V_1 = V_2 = 5\,\text{m/s}$, $\dot{m} = 50\,\text{kg/s}$) → hasil: $|R_x| = 2250\,\text{N}$, $|R_y| = 2250\,\text{N}$, gaya pada blok jangkar $R = 3182\,\text{N}$ mengarah $45^\circ$ keluar sudut belokan.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan kehilangan tekanan lokal kecil pada belokan halus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pola dasar untuk sudut belokan sembarang di Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Memasang penyangga beton hanya di satu sisi sumbu pipa dan melupakan resultan diagonal $45^\circ$.</p>
  </details>

  <details>
  <summary><h3>B. Belokan Pipa pada Sudut Defleksi Sembarang ($\theta$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus gaya komponen untuk belokan $30^\circ$, $45^\circ$, atau $135^\circ$ yang sering dijumpai di instalasi pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memproyeksikan vektor kecepatan dan gaya tekanan keluar menggunakan $\cos\theta$ dan $\sin\theta$.</p>
  <h4>Poin bahasan</h4>
  <p>Bila pipa membelok sebesar sudut $\theta$ dari sumbu $+x$, gaya tekanan keluar $p_2 A_2$ menekan fluida ke arah $(-\cos\theta, -\sin\theta)$, dan fluks momentum keluar berarah $(+\cos\theta, +\sin\theta)$. Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut belok total $\theta$ (diukur dari perpanjangan garis sumbu masuk $+x$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R_x = \dot{m}(V_2\cos\theta - V_1) - p_1 A_1 + p_2 A_2\cos\theta$; $R_y = \dot{m}V_2\sin\theta + p_2 A_2\sin\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Belokan $45^\circ$ berdiameter seragam ($p = 200\,\text{kPa}, A = 0{,}01\,\text{m}^2, \dot{m}V = 250\,\text{N}$) → hasil: $|F_x| = 2250(1 - 0{,}7071) = 659\,\text{N}$ dan $|F_y| = 2250(0{,}7071) = 1591\,\text{N}$, resultan $1722\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sudut diukur konsisten antara vektor masuk dan vektor keluar.</p>
  <h4>Keterkaitan</h4>
  <p>Memperlihatkan mengapa belokan kecil ($30^\circ$) menghasilkan beban jangkar jauh lebih ringan dari $90^\circ$ ($1722\,\text{N}$ pada $45^\circ$ vs $3182\,\text{N}$ pada $90^\circ$).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan sudut pelengkap ($180^\circ - \theta$) secara tidak konsisten antara suku tekanan dan suku momentum.</p>
  </details>

  <details>
  <summary><h3>C. Sambungan Cabang Tee (T-Junction) dan Pembagian Aliran</h3></summary>
  <p><strong>Catatan:</strong> Menerapkan persamaan momentum ketika satu aliran masuk terbagi menjadi dua saluran keluar berbeda arah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya jangkar pada sambungan *tee* simetris maupun asimetris.</p>
  <h4>Poin bahasan</h4>
  <p>Pada *tee* yang membagi aliran $\dot{m}_1 = \dot{m}_2 + \dot{m}_3$, massa, tekanan statis, dan arah vektor setiap cabang harus dihitung satu per satu pada batas CS yang memotong ketiga flens. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi bagi debit $x = Q_2/Q_1$, tekanan cabang $p_1, p_2, p_3$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sum F_x = \dot{m}_2 V_{2x} + \dot{m}_3 V_{3x} - \dot{m}_1 V_{1x}$ dan $\sum F_y = \dot{m}_2 V_{2y} + \dot{m}_3 V_{3y} - \dot{m}_1 V_{1y}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Air masuk dari $-x$ ($\dot{m}_1 = 60\,\text{kg/s}, V_1 = 4\,\text{m/s}, p_1 A_1 = 3000\,\text{N}$) terbagi sama rata ke atas ($+y$) dan ke bawah ($-y$) dengan laju keluar $V_2 = V_3 = 4\,\text{m/s}$ → hasil: gaya vertikal saling meniadakan ($R_y = 0$), sedangkan gaya horizontal yang ditahan jangkar adalah $3000 + 240 = 3240\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Sambungan *tee* dianggap terletak pada satu bidang datar.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan pada analisis manifold distribusi pendingin mesin dan pompa.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap gaya cabang selalu saling meniadakan padahal debit pembagiannya tidak simetris.</p>
  </details>

  <details>
  <summary><h3>D. Belokan Pipa Miring / Vertikal dan Pengaruh Gravitasi</h3></summary>
  <p><strong>Catatan:</strong> Menyertakan berat cairan di dalam volume belokan saat pipa berbelok naik atau turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung beban vertikal total pada penyangga belokan vertikal besar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada pipa induk air berdiameter besar ($\ge 0{,}5\,\text{m}$), berat fluida di dalam *elbow* bisa melebihi komponen momentumnya sendiri sehingga wajib dijumlahkan pada komponen $y$. Rujukan inti: [S2] (Bab 5), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa fluida $m_f = \rho \mathcal{V}_{\text{elbow}}$, massa pipa logam kosong $m_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$W_{\text{total}} = (m_f + m_p) g$ ditambahkan pada arah gravitasi $-y$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Belokan vertikal berdiameter $0{,}6\,\text{m}$ menampung $0{,}35\,\text{m}^3$ air ($W_f = 3434\,\text{N}$) dengan pipa seberat $1200\,\text{N}$ → hasil: beban statis gravitasi saja menyumbang $4634\,\text{N}$ ke bawah pada penopang.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan beban seismik maupun ekspansi termal pipa.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi analisis statis untuk merancang pondasi pipa di Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan massa air di dalam *elbow* saat menghitung beban tekan pada *pipe support*.</p>
  </details>

  <details>
  <summary><h3>E. Perancangan Dasar Blok Jangkar Beton (Thrust Block) Pipa Tekan</h3></summary>
  <p><strong>Catatan:</strong> Menerjemahkan resultan gaya fluida menjadi luas bidang tumpu tanah minimum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan luas penampang blok jangkar beton berdasarkan kapasitas dukung lateral tanah.</p>
  <h4>Poin bahasan</h4>
  <p>Gaya hidrostatis dan hidrodinamis pada belokan ditahan oleh blok jangkar beton (*thrust block*). Dengan faktor keamanan $SF$ dan daya dukung lateral tanah yang diizinkan $\sigma_{\text{tanah}}$, luas kontak minimum dapat ditaksir cepat. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya resultan total $R_{\text{total}}$ (N), tegangan dukung tanah izin $\sigma_{\text{tanah}}$ (kPa), faktor keamanan $SF$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$A_{\text{kontak,min}} = \frac{SF \cdot R_{\text{total}}}{\sigma_{\text{tanah}}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Resultan gaya belokan $R = 32\,\text{kN}$ ditahan tanah berdaya dukung izin $\sigma_{\text{tanah}} = 50\,\text{kPa}$ dengan $SF = 1{,}5$ → hasil: luas tumpu minimum $A_{\text{kontak,min}} = 48 / 50 = 0{,}96\,\text{m}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hitungan geoteknik detail pondasi dalam dan stabilitas geser berada di Bidang Teknik Sipil.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bahasan pipa bertekanan sebelum masuk ke jet bebas di Bab 6.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain blok jangkar hanya dari tekanan operasi normal dan melupakan lonjakan tekanan uji hidrostatik ($1{,}5\times$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Tumbukan Jet (Jet Impingement) pada Pelat Diam</h2></summary>
<p><strong>Catatan:</strong> Bab ini beralih dari aliran tertutup di dalam pipa ke semburan fluida bebas yang menumbuk pelat atau baling-baling stasioner.</p>

  <details>
  <summary><h3>A. Jet Normal Menumbuk Pelat Datar Tegak Lurus ($90^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan rumus klasik gaya tumbuk jet $F = \rho A V^2$ ketika fluida terbuang sejajar permukaan pelat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya normal jet air atau gas bebas yang mengenai pelat datar diam.</p>
  <h4>Poin bahasan</h4>
  <p>Karena seluruh fluida meninggalkan pelat sejajar bidang pelat ($v_{x,\text{out}} = 0$) dan tekanan di seluruh batas bebas adalah $p_g = 0$, gaya yang menahan pelat persis sama dengan fluks momentum jet masuk. Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas jet $A_j$, kecepatan jet $V_j$, massa jenis $\rho$, gaya normal $F_n$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_n = \dot{m} V_j = \rho A_j V_j^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet air berdiameter $d = 20\,\text{mm}$ ($A_j = 3{,}142\times 10^{-4}\,\text{m}^2$) berkecepatan $V_j = 30\,\text{m/s}$ menumbuk pelat vertikal → hasil: $F_n = 1000 \times 3{,}142\times 10^{-4} \times 900 = 282{,}7\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan pelat cukup lebar agar fluida keluar sejajar pelat tanpa memercik mundur.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi patokan pembanding bagi pelat miring (Bab 6.B) dan mangkuk cekung (Bab 6.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan keluar ke arah samping harus sama dengan nol padahal laju keluarnya tetap mendekati $V_j$.</p>
  </details>

  <details>
  <summary><h3>B. Jet Menumbuk Pelat Datar Miring (Sudut $\theta$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya normal terhadap pelat dan pembagian debit ke sisi kiri dan kanan pelat miring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan gaya normal $F_n = \rho A V^2 \sin\theta$ dan rasio pembagian aliran $Q_1, Q_2$.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan memilih sumbu koordinat sejajar ($t$) dan tegak lurus ($n$) permukaan pelat, gesekan permukaan diabaikan sehingga gaya tangensial $F_t = 0$. Persamaan momentum sumbu $t$ memberi pembagian debit yang tidak sama. Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut kemiringan pelat $\theta$ terhadap sumbu jet masuk, debit bercabang $Q_1$ dan $Q_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_n = \rho Q V_j \sin\theta$; pembagian debit: $Q_1 = \frac{Q}{2}(1 + \cos\theta)$ dan $Q_2 = \frac{Q}{2}(1 - \cos\theta)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet $\dot{m} = 9{,}42\,\text{kg/s}$, $V_j = 30\,\text{m/s}$ menumbuk pelat miring $\theta = 60^\circ$ → hasil: $F_n = 282{,}7 \sin 60^\circ = 244{,}9\,\text{N}$, dengan $75\%$ aliran menuju sisi sudut tumpul ($\cos 60^\circ = 0{,}5$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada gesekan antara fluida dan permukaan pelat serta pengaruh gravitasi diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan dalam perancangan pelat pemecah aliran dan deflektor gerbang.</p>
  <h4>Kesalahan umum</h4>
  <p>Membagi aliran menjadi $50\%\text{–}50\%$ pada pelat miring sehingga tidak memenuhi keseimbangan momentum tangensial.</p>
  </details>

  <details>
  <summary><h3>C. Jet Menumbuk Pelat Cekung atau Mangkuk Setengah Bola ($180^\circ$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana membalik arah aliran sebesar $180^\circ$ menggandakan gaya tumbuk dibanding pelat datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan mengapa $F_x = 2\rho A V^2$ pada pembalikan sempurna tanpa gesekan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika kecepatan keluar berbalik penuh ($u_{\text{out}} = -V_j$), perubahan kecepatan total menjadi $V_j - (-V_j) = 2V_j$. Inilah dasar efisiensi tinggi pada mangkuk turbin impuls Pelton. Rujukan inti: [S1] (Sec. 6-4), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut defleksi total $\beta$ ($180^\circ$ untuk pembalikan penuh), faktor gesekan permukaan $k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = \rho Q V_j (1 - k\cos\beta)$ (untuk $\beta = 180^\circ$ dan $k = 1$: $F_x = 2\rho Q V_j$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan jet yang sama ($\dot{m}V_j = 282{,}7\,\text{N}$), mangkuk setengah bola ideal ($\beta = 180^\circ, k = 1$) → hasil: gaya $F_x = 2 \times 282{,}7 = 565{,}5\,\text{N}$ (lipat dua dari pelat datar).</p>
  <h4>Batas Cakupan</h4>
  <p>Pada praktik turbin Pelton, sudut keluar dirancang $160^\circ\text{–}170^\circ$ agar air buangan tidak menabrak mangkuk belakangnya.</p>
  <h4>Keterkaitan</h4>
  <p>Landasan langsung bagi Bab 7 (pelat bergerak) dan Bab 13 (roda Pelton).</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan gaya mangkuk cekung dengan gaya pelat datar karena mengira besar laju $V$ keluar tidak berubah.</p>
  </details>

  <details>
  <summary><h3>D. Gaya pada Kerucut Pemecah Aliran Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis aliran jet melingkar yang terbelah simetris oleh kerucut berujung lancip.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya aksial ketika jet menyebar pada sudut kerucut setengah $\alpha$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada sudut separuh puncak kerucut $\alpha$, komponen aksial kecepatan keluar adalah $V_j\cos\alpha$. Makin besar sudut bukaan $\alpha$, makin kecil komponen keluar sehingga gaya dorong aksial mendekati $\rho Q V_j$ (atau melebihi bila $\alpha \gt 90^\circ$). Rujukan inti: [S2] (Bab 5), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut setengah puncak kerucut $\alpha$ terhadap arah aliran masuk.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = \rho Q V_j (1 - \cos\alpha)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet $\dot{m}V_j = 282{,}7\,\text{N}$ mengenai kerucut dengan sudut $\alpha = 45^\circ$ → hasil: $F_x = 282{,}7(1 - 0{,}7071) = 82{,}8\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran simetri aksial penuh tanpa gesekan.</p>
  <h4>Keterkaitan</h4>
  <p>Banyak digunakan pada alat uji laboratorium *impact of jet* untuk variasi sudut.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan fungsi $\sin\alpha$ alih-alih $(1 - \cos\alpha)$.</p>
  </details>

  <details>
  <summary><h3>E. Pengaruh Gesekan Permukaan dan Penyebaran Jet di Udara</h3></summary>
  <p><strong>Catatan:</strong> Mengukur seberapa besar gesekan permukaan sudu dan gaya seret udara memangkas gaya tumbuk teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya aktual dengan memasukkan faktor perlambatan kecepatan keluar $k = V_{\text{out}}/V_{\text{in}}$.</p>
  <h4>Poin bahasan</h4>
  <p>Kekasaran permukaan pelat lengkung dan gesekan internal fluida menurunkan laju keluar $V_2 = k V_1$ (tipikal $k = 0{,}85\text{–}0{,}95$). Selain itu, jarak terbang panjang menyebabkan jet pecah menjadi tetesan dan kehilangan kohesi. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien gesek kecepatan sudu $k = V_2/V_1 \le 1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = \rho Q V_1 (1 - k\cos\beta)$ (di mana $\beta = 180^\circ$ untuk pembalik U).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mangkuk $180^\circ$ dengan $k = 0{,}88$ dan $\dot{m}V_1 = 282{,}7\,\text{N}$ → hasil: $F_x = 282{,}7(1 + 0{,}88) = 531{,}5\,\text{N}$ (turun $6\%$ dari kondisi ideal).</p>
  <h4>Batas Cakupan</h4>
  <p>Debit massa jet yang mengenai pelat dianggap tetap sama.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan analisis efisiensi mekanis nyata pada turbin impuls Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan $k = 1{,}0$ pada permukaan berkarat atau bertahap tajam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Baling-Baling dan Pelat Bergerak (Moving Vanes)</h2></summary>
<p><strong>Catatan:</strong> Bab ini memindahkan volume kendali ke atas pelat yang bergerak lurus dengan kecepatan konstan $U$ sebagai jembatan menuju mesin turbin.</p>

  <details>
  <summary><h3>A. Konsep Kecepatan Relatif dan Laju Aliran Massa Efektif</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan transformasi kecepatan relatif $V_r = V_j - U$ saat pelat bergerak menjauhi nozel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan laju aliran massa yang keluar dari nozel ($\dot{m}_j$) dari massa yang benar-benar menumbuk satu pelat ($\dot{m}_{\text{rel}}$).</p>
  <h4>Poin bahasan</h4>
  <p>Bila hanya ada *satu* pelat tunggal yang bergerak menjauhi nozel pada kecepatan $U$, jet harus mengejar pelat tersebut sehingga massa fluida per detik yang menumbuknya berkurang menjadi $\rho A_j (V_j - U)$. Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan absolut jet $V_j$, kecepatan pelat $U$, kecepatan relatif $V_r = V_j - U$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{m}_{\text{rel}} = \rho A_j (V_j - U)$ untuk satu pelat tunggal.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet air ($A_j = 0{,}001\,\text{m}^2$, $V_j = 25\,\text{m/s}$) mengejar satu pelat bergerak $U = 10\,\text{m/s}$ → hasil: $V_r = 15\,\text{m/s}$ dan $\dot{m}_{\text{rel}} = 15\,\text{kg/s}$ (bukan $25\,\text{kg/s}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku untuk $0 \le U \lt V_j$ dalam gerak lurus beraturan.</p>
  <h4>Keterkaitan</h4>
  <p>Prasyarat mutlak untuk Bab 7.B dan perbandingan seri sudu Bab 7.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $V_j$ langsung pada laju aliran massa tumbukan untuk satu pelat tunggal.</p>
  </details>

  <details>
  <summary><h3>B. Gaya pada Satu Pelat Tunggal Bergerak</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan gaya dorong sebagai fungsi kuadrat $(V_j - U)^2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya dorong dan daya pada satu pelat datar maupun cekung yang bergerak lurus.</p>
  <h4>Poin bahasan</h4>
  <p>Karena baik laju massa efektif maupun perubahan kecepatan bergantung pada $V_r = V_j - U$, gaya tumbukan pada satu pelat tunggal sebanding dengan kuadrat kecepatan relatif. Rujukan inti: [S2] (Bab 5), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut defleksi relatif $\beta$, faktor gesekan sudu $k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = \rho A_j (V_j - U)^2 (1 - k\cos\beta)$ dan daya mekanis $P = F_x U$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Satu pelat cekung $180^\circ$ ideal ($k=1, A_j = 0{,}001\,\text{m}^2, V_j = 25\,\text{m/s}, U = 10\,\text{m/s}$) → hasil: $F_x = 1000(0{,}001)(15)^2(2) = 450\,\text{N}$ dan daya $P = 450 \times 10 = 4{,}5\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Kecepatan pelat $U$ konstan (tidak dipercepat).</p>
  <h4>Keterkaitan</h4>
  <p>Menunjukkan efisiensi puncak satu pelat tunggal terjadi di $U = V_j/3$ (Bab 7.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba mencari daya dengan mengalikan gaya pelat diam terhadap kecepatan pelat bergerak.</p>
  </details>

  <details>
  <summary><h3>C. Rangkaian Banyak Sudu (Series of Vanes) pada Roda Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa seluruh massa jet $\dot{m}_j = \rho A_j V_j$ dimanfaatkan bila sudu terpasang rapat berurutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan rumus gaya satu pelat tunggal dari rangkaian sudu (*series of vanes*).</p>
  <h4>Poin bahasan</h4>
  <p>Pada roda turbin nyata, begitu satu mangkuk bergerak menjauh, mangkuk berikutnya langsung menggantikan posisinya menerima semburan. Oleh sebab itu, laju massa total yang menumbuk sudu per detik tetap penuh $\dot{m}_j = \rho A_j V_j$. Rujukan inti: [S1] (Sec. 6-4), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju massa nozel penuh $\dot{m}_j = \rho A_j V_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = \rho A_j V_j (V_j - U)(1 - k\cos\beta)$ dan daya $P = F_x U$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Dengan data sama ($A_j = 0{,}001\,\text{m}^2, V_j = 25\,\text{m/s}, U = 10\,\text{m/s}, \beta = 180^\circ, k=1$) pada rangkaian sudu → hasil: $F_x = 25(15)(2) = 750\,\text{N}$ dan daya $P = 7{,}5\,\text{kW}$ (jauh lebih besar dari $4{,}5\,\text{kW}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Diasumsikan semua fluida meninggalkan satu sudu sebelum terganggu sudu berikutnya.</p>
  <h4>Keterkaitan</h4>
  <p>Merupakan rumus inti penggerak turbin impuls dan Pelton (Bab 11–13).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $(V_j - U)^2$ untuk menghitung turbin beroda banyak sudu.</p>
  </details>

  <details>
  <summary><h3>D. Optimasi Rasio Kecepatan ($U/V_j$) untuk Daya dan Efisiensi Maksimum</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan kondisi puncak efisiensi hidrolik dengan turunan pertama $dP/dU = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membuktikan bahwa satu pelat tunggal mencapai efisiensi puncak pada $U = V_j/3$, sedangkan rangkaian sudu pada $U = V_j/2$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada pelat tunggal, $P \propto U(V_j - U)^2$ maksimum saat $U/V_j = 1/3$ ($\eta_{\max} = 16/27 \approx 59{,}3\%$ untuk $\beta = 180^\circ$). Pada rangkaian sudu ideal, $P \propto U(V_j - U)$ maksimum saat $U/V_j = 1/2$ ($\eta_{\max} = 100\%$ ideal). Rujukan inti: [S2] (Bab 5), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio kecepatan keliling $\phi = U/V_j$, efisiensi hidrolik $\eta_h = P / (\frac{1}{2}\dot{m}_j V_j^2)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\eta_h = 2\phi(1 - \phi)(1 - k\cos\beta)$ (rangkaian sudu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk rangkaian sudu dengan $\beta = 165^\circ$ dan $k = 0{,}90$ pada optimum $\phi = 0{,}5$ → hasil: $\eta_{h,\max} = 2(0{,}5)(0{,}5)(1 + 0{,}90\times 0{,}9659) = 93{,}5\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum mencakup kerugian gesek bantalan, angin (*windage*), dan nozel.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi target desain putaran generator pada PLTMH Pelton Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyangka daya maksimum tercapai saat kecepatan sudu sama dengan kecepatan jet ($U = V_j$, padahal di sana $F = 0$ dan $P = 0$).</p>
  </details>

  <details>
  <summary><h3>E. Segitiga Kecepatan Sederhana pada Sudu Lengkung</h3></summary>
  <p><strong>Catatan:</strong> Memetakan hubungan vektor $\mathbf{V} = \mathbf{U} + \mathbf{V}_r$ pada sisi masuk dan keluar sudu.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menggambar segitiga kecepatan keluar dan menentukan komponen tangensial absolut $V_{2x}$.</p>
  <h4>Poin bahasan</h4>
  <p>Sudu yang hanya bertranslasi menerima jet sejajar, tetapi setelah membelok sejauh $\beta$ relatif terhadap sudu, kecepatan absolut fluida keluar dihitung dari penjumlahan vektor $\mathbf{V}_2 = \mathbf{U} + \mathbf{V}_{r2}$. Rujukan inti: [S1] (Bab 14), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan absolut $\mathbf{V}_1, \mathbf{V}_2$, kecepatan relatif $\mathbf{V}_{r1}, \mathbf{V}_{r2}$, kecepatan sudu $\mathbf{U}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_{2x} = U + V_{r2}\cos\beta$ (untuk sudut $\beta$ diukur dari arah $+x$ gerak sudu).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada $U = 12{,}5\,\text{m/s}$, $V_j = 25\,\text{m/s}$, $\beta = 180^\circ$, $k = 1$ → hasil: $V_{r2} = 12{,}5\,\text{m/s}$ ke kiri sehingga kecepatan absolut keluar $V_{2x} = 12{,}5 - 12{,}5 = 0\,\text{m/s}$ (seluruh energi kinetik berpindah ke sudu).</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran masuk dan keluar dianggap terletak pada satu garis edar jari-jari tetap.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi fondasi analisis sudu turbin impuls di Bab 11–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur vektor relatif dan absolut dalam satu rumus torsi tanpa menguraikannya terlebih dahulu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Gaya Fluida pada Penggerak, Pancuran, dan Struktur Umum</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengaplikasikan teorema momentum pada berbagai konfigurasi praktis non-turbin seperti selang pemadam, katup, dan deflektor pintu air.</p>

  <details>
  <summary><h3>A. Gaya Reaksi pada Nozel Selang Pemadam Kebakaran</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban fisik yang harus ditahan petugas pemadam saat mengoperasikan monitor air bertekanan tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menaksir gaya tolak balik (*kickback force*) nozel selang pemadam dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Gaya reaksi pada tangan petugas pemadam adalah resultan tekanan pangkal nozel dan percepatan jet. Untuk debit besar ($\ge 1000\,\text{L/min}$), gaya ini melampaui kemampuan berdiri satu orang tanpa dudukan. Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Debit selang $Q$ (L/min atau $\text{m}^3/\text{s}$), diameter ujung nozel $d_2$, tekanan kerja $p_1$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{reaksi}} = \dot{m}V_2$ (pendekatan cepat untuk $A_1 \gg A_2$ dan nozel terbuka) atau lengkap $p_1 A_1 - \dot{m}(V_2 - V_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Selang $d_1 = 75\,\text{mm}$ ke nozel $d_2 = 25\,\text{mm}$ menyemprotkan $Q = 0{,}015\,\text{m}^3/\text{s}$ ($900\,\text{L/min}$) → hasil: $V_1 = 3{,}40\,\text{m/s}$, $V_2 = 30{,}56\,\text{m/s}$, $p_1 = 461\,\text{kPa}$, gaya tarik baut pada flens nozel $2037 - 407 = 1630\,\text{N}$, sedangkan gaya tolak balik netto yang dirasakan petugas pada selang lurus adalah $\dot{m}V_2 = 458\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Memfokuskan pada analisis gaya aksial horizontal, belum mencakup getaran selang.</p>
  <h4>Keterkaitan</h4>
  <p>Contoh langsung perbedaan gaya pada flens vs gaya total pada sistem selang lentur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan gaya tarik baut flens nozel ($1630\,\text{N}$) dengan gaya dorong ke belakang yang dirasakan petugas ($458\,\text{N}$).</p>
  </details>

  <details>
  <summary><h3>B. Gaya pada Katup Pintu (Sluice Gate) pada Saluran Terbuka</h3></summary>
  <p><strong>Catatan:</strong> Menentukan gaya hidrostatis sekaligus hidrodinamis pada pintu air penahan kanal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya bersih pada pintu air menggunakan kedalaman $y_1, y_2$ dan debit per satuan lebar $q$.</p>
  <h4>Poin bahasan</h4>
  <p>Pada saluran terbuka persegi selebar $b$, gaya tekanan di kedua sisi bersifat hidrostatis ($\frac{1}{2}\rho g y^2 b$), sehingga gaya total pada pintu air didapat dari selisih gaya hidrostatis dan fluks momentum. Rujukan inti: [S2] (Bab 5), [S4] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kedalaman hulu $y_1$, kedalaman hilir $y_2$, debit per lebar $q = Q/b$ ($\text{m}^2/\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{pintu}} = \frac{1}{2}\rho g b (y_1^2 - y_2^2) - \rho q b (V_2 - V_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kanal selebar $b = 2\,\text{m}$ memiliki $y_1 = 1{,}5\,\text{m}$, $y_2 = 0{,}3\,\text{m}$, dan debit $Q = 3\,\text{m}^3/\text{s}$ ($V_1 = 1\,\text{m/s}, V_2 = 5\,\text{m/s}$) → hasil: gaya hidrostatis bersih $21{,}19\,\text{kN}$ dikurangi momentum $12{,}0\,\text{kN} = 9{,}19\,\text{kN}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Distribusi tekanan hidrostatis diasumsikan berlaku di penampang 1 dan 2 (aliran lurus).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan mekanika fluida pipa ke aplikasi hidrolika pintu air dasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung gaya pintu air semata-mata dengan rumus hidrostatis bendungan tertutup padahal air mengalir deras di bawahnya.</p>
  </details>

  <details>
  <summary><h3>C. Pelat Deflektor Aliran pada Uji Mesin dan Saluran Pembuangan</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis penggunaan pelat pengarah untuk membelokkan semburan air atau gas panas ke kolam peredam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan beban tumpuan horizontal dan vertikal pada pelat deflektor uji mesin.</p>
  <h4>Poin bahasan</h4>
  <p>Pelat deflektor dipakai untuk membelokkan semburan uji mesin jet, pompa besar, atau pembuangan darurat agar tidak mengikis dinding atau peralatan sekitar. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut belok deflektor $\theta$, faktor pengurangan kecepatan $k$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = \dot{m}V_1(1 - k\cos\theta)$ dan $F_y = -\dot{m}V_1 k\sin\theta$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Deflektor membelokkan semburan $\dot{m} = 50\,\text{kg/s}$, $V_1 = 40\,\text{m/s}$ ke sudut $\theta = 120^\circ$ ke atas ($k = 0{,}90$) → hasil: gaya pada deflektor $F_x = 2000(1 + 0{,}45) = 2900\,\text{N}$ ke kanan dan beban tekan ke bawah $F_y = 2000(0{,}90)(0{,}866) = 1559\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Untuk gas berkecepatan tinggi, efek kompresibilitas udara harus ditambahkan (di luar subbab ini).</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan dengan desain pelat deflektor pengaman kecepatan lebih (*jet deflector*) di turbin Pelton (Bab 13.D).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan komponen gaya tekan ke bawah yang mencoba menjungkirkan rangka penyangga deflektor.</p>
  </details>

  <details>
  <summary><h3>D. Gaya pada Alat Penyemprot Putar (Rotary Sprinkler)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung torsi dan kecepatan putar tanpa beban pada lengan penyiram putar menggunakan momen momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memodelkan kecepatan sudut keseimbangan saat torsi reaksi air sama dengan torsi gesek poros.</p>
  <h4>Poin bahasan</h4>
  <p>Semprotan keluar dari dua ujung lengan bersudut tangensial menciptakan torsi dorong. Kecepatan sudut $\omega$ akan terus meningkat hingga kecepatan relatif keluar mengecil sehingga torsi reaksi sama dengan gesekan bantalan. Rujukan inti: [S1] (Sec. 6-6), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari lengan $R$ (m), kecepatan keluar relatif $V_r$, kecepatan sudut $\omega$ (rad/s), torsi gesek $T_f$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_{\text{reaksi}} = \dot{m} R (V_r - \omega R)$ (untuk aliran tangensial murni keluar berlawanan arah putar).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Penyiram dua lengan ($R = 0{,}25\,\text{m}$, total $\dot{m} = 1{,}0\,\text{kg/s}$, $V_r = 10\,\text{m/s}$) menghadapi gesekan $T_f = 0{,}5\,\text{N}\cdot\text{m}$ → hasil: $1{,}0(0{,}25)(10 - 0{,}25\omega) = 0{,}5 \implies \omega = 32\,\text{rad/s}$ ($306\,\text{rpm}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran masuk di poros tepat pada $r = 0$ sehingga momentum sudut masuk nol.</p>
  <h4>Keterkaitan</h4>
  <p>Jembatan konseptual langsung menuju persamaan torsi turbin Euler (Bab 11).</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kecepatan keluar relatif $V_r$ saja tanpa mengurangi kecepatan keliling ujung lengan $\omega R$.</p>
  </details>

  <details>
  <summary><h3>E. Gaya pada Pelat Berlubang dan Kisi Penahan (*Screen/Grid*)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya hambat bersih akibat penurunan tekanan dan rugi gesekan melewati saringan pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghubungkan koefisien rugi minor $K_L$ kisi dengan gaya aksial pada rangka penyangga.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk pipa berpenampang tetap ($V_1 = V_2$), suku perubahan momentum bernilai nol; seluruh gaya fluida pada kisi semata-mata berasal dari selisih tekanan statis $\Delta p \cdot A$. Rujukan inti: [S1] (Bab 6), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Koefisien rugi tekanan kisi $K_L$, luas penampang pipa $A$, kecepatan rata-rata $V$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta p = K_L \frac{1}{2}\rho V^2$ dan $F_{\text{kisi}} = \Delta p \cdot A$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kisi saringan ($K_L = 2{,}4$) dalam pipa udara ($\rho = 1{,}2\,\text{kg/m}^3$, $A = 0{,}5\,\text{m}^2$, $V = 15\,\text{m/s}$) → hasil: $\Delta p = 324\,\text{Pa}$ dan gaya dorong pada rangka kisi $F = 162\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Diameter pipa sebelum dan sesudah kisi sama sehingga tidak ada perubahan kecepatan rata-rata.</p>
  <h4>Keterkaitan</h4>
  <p>Relevan untuk penyaring udara dan *strainer* sistem perpipaan.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tidak ada gaya pada saringan ketika penampang pipa tetap dan $V_1 = V_2$.</p>
  </details>

  <details>
  <summary><h3>F. Beban Gaya pada Katup Penutup (*Butterfly/Gate Valve*)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya aksial maksimum saat katup tertutup penuh maupun terbuka sebagian.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan gaya statis tertutup penuh ($p_{\text{stat}} A$) terhadap gaya dinamis katup terbuka separuh.</p>
  <h4>Poin bahasan</h4>
  <p>Pada katup tertutup penuh ($V = 0$), tidak ada momentum tetapi tekanan statis hulu mendorong cakram penuh ke arah hilir. Pada bukaan sebagian, rugi tekanan tinggi menghasilkan gaya besar sekaligus risiko kavitasi. Rujukan inti: [S2] (Bab 5), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan hulu $p_1$, tekanan hilir $p_2$, luas penampang pipa $A$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{katup}} = (p_1 - p_2) A$ (untuk diameter pipa hulu dan hilir sama).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Katup gerbang DN200 ($A = 0{,}0314\,\text{m}^2$) tertutup penuh dengan $p_1 = 800\,\text{kPa}$ dan hilir kosong ($p_2 = 0$) → hasil: gaya dorong pada pelat katup $F = 25{,}1\,\text{kN}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis torsi batang katup kupu-kupu hidrodinamis.</p>
  <h4>Keterkaitan</h4>
  <p>Berhubungan erat dengan perancangan *pipe support* di dekat katup isolasi.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghitung kekuatan dudukan katup hanya berdasarkan berat logamnya sendiri.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Volume Kendali Tak-Tunak dan Berakselerasi (Pengantar)</h2></summary>
<p><strong>Catatan:</strong> Bab ini membuka pemahaman ketika massa di dalam CV berubah terhadap waktu atau ketika kerangka acuan bergerak dengan percepatan.</p>

  <details>
  <summary><h3>A. Pengisian Tangki oleh Jet Fluida: Efek Suku Tak-Tunak</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya tambahan pada timbangan saat air jatuh dan terakumulasi di dalam tangki.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung pembacaan neraca timbangan sebagai jumlah berat air tertampung plus fluks momentum jet.</p>
  <h4>Poin bahasan</h4>
  <p>Saat jet jatuh vertikal ke tangki yang sedang terisi, air di dalam tangki memiliki kecepatan vertikal mendekati nol sehingga gaya timbangan adalah berat tangki + berat air saat itu + gaya tumbuk $\dot{m}V_j$. Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa tangki $m_t$, massa air $m_a(t) = \dot{m}t$, kecepatan jet menumbuk permukaan $V_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{timbang}}(t) = m_t g + \dot{m} g t + \dot{m} V_j$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Tangki $20\,\text{kg}$ diisi air $\dot{m} = 5\,\text{kg/s}$ dengan $V_j = 8\,\text{m/s}$ tepat pada detik ke-$t = 10\,\text{s}$ → hasil: $F = (20 + 50)(9{,}81) + 5(8) = 686{,}7 + 40 = 726{,}7\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tinggi jatuh jet dianggap tetap (pengaruh kenaikan permukaan air kecil).</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan suku $\partial/\partial t$ RTT (Bab 2.B) ke fenomena nyata.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan tambahan gaya momentum $\dot{m}V_j$ saat menimbang bahan curah atau cairan berkecepatan tinggi.</p>
  </details>

  <details>
  <summary><h3>B. Perubahan Momentum Saat Katup Ditutup Cepat (*Water Hammer* Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Memberi intuisi momentum tentang lonjakan tekanan akibat perlambatan mendadak kolom air di dalam pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menaksir lonjakan tekanan awal $\Delta p = \rho c V$ untuk penutupan katup seketika.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika aliran berkecepatan $V$ dihentikan seketika dalam pipa sepanjang $L$, momentum fluida berubah menjadi gelombang tekanan yang merambat dengan kecepatan suara efektif $c$ di dalam air-pipa (*Joukowsky*). Rujukan inti: [S2] (Bab 5), [S4] (Bab 9).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan gelombang tekanan $c$ (m/s, tipikal $1000\text{–}1400\,\text{m/s}$ untuk air dalam pipa baja), waktu tutup kritis $t_c = 2L/c$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta p_{\max} = \rho c V$ (bila waktu tutup $t \le 2L/c$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Aliran air $V = 2\,\text{m/s}$ dalam pipa baja ($c = 1200\,\text{m/s}$) ditutup lebih cepat dari $2L/c$ → hasil: lonjakan tekanan mencapai $\Delta p = 1000 \times 1200 \times 2 = 2{,}4\,\text{MPa}$ ($24\,\text{bar}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar fenomena momentum; analisis transien gelombang penuh dan *surge tank* dibahas di buku perpipaan khusus.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan bahaya praktis penutupan katup seperempat putaran secara kasar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira lonjakan tekanan hanya bergantung pada tekanan statis awal tanpa memperhitungkan kecepatan aliran $V$.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Momentum pada Volume Kendali Berakselerasi Lurus</h3></summary>
  <p><strong>Catatan:</strong> Menambahkan suku gaya semu (inersia) $-\int \rho \mathbf{a}_{\text{CV}}\,d\mathcal{V}$ ketika CV ikut dipercepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung percepatan kereta/kendaraan pendorong berbahan bakar jet atau air.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk CV non-inersial yang berakselerasi lurus dengan $\mathbf{a}_{\text{CV}}$, hukum Newton kedua harus menyertakan gaya inersia tambahan $m_{\text{CV}} \mathbf{a}_{\text{CV}}$ di sisi kanan persamaan momentum. Rujukan inti: [S1] (Sec. 6-5), [S3] (Sec. 4.5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa sesaat CV $m_{\text{CV}}(t)$, percepatan CV $\mathbf{a}_{\text{CV}}$, kecepatan relatif keluar $\mathbf{V}_{r,\text{out}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\sum \mathbf{F}_{\text{luar}} - m_{\text{CV}}\mathbf{a}_{\text{CV}} = \frac{\partial}{\partial t}\int_{\text{CV}} \rho \mathbf{V}_r\,d\mathcal{V} + \sum_{\text{out}} \dot{m}\mathbf{V}_r - \sum_{\text{in}} \dot{m}\mathbf{V}_r$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Kereta beroda bermassa total $m = 500\,\text{kg}$ disemprot air dari belakang $\dot{m} = 10\,\text{kg/s}$, $V_r = 30\,\text{m/s}$ tanpa gesekan roda → hasil: percepatan awal $a = \dot{m}V_r / m = 300 / 500 = 0{,}60\,\text{m/s}^2$.</p>
  <h4>Batas Cakupan</h4>
  <p>Dibatasi pada percepatan translasi lurus tanpa rotasi kerangka.</p>
  <h4>Keterkaitan</h4>
  <p>Menyiapkan langsung derivasi dasar gaya dorong roket di Bab 10.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur kecepatan absolut jet di tanah dengan kecepatan relatif terhadap kendaraan yang sedang melaju.</p>
  </details>

  <details>
  <summary><h3>D. Gaya Tahan Udara dan Gaya Gesek Selama Akselerasi Kereta Jet</h3></summary>
  <p><strong>Catatan:</strong> Memasukkan gaya hambat aerodinamis $F_D$ dan gesek gelinding ke persamaan gerak berbasis momentum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan kecepatan terminal ketika gaya dorong jet setara dengan jumlah hambatan luar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada kendaraan uji air atau kereta jet, makin tinggi kecepatan $U$, makin besar gaya hambat $F_D = \frac{1}{2}\rho C_D A U^2$ dan makin kecil gaya efektif jika menangkap fluida dari lingkungan sekitar. Rujukan inti: [S1] (Sec. 6-5), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya hambat $F_D$, gesekan roda $F_f$, gaya dorong jet $F_T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$m\frac{dU}{dt} = F_T - F_D - F_f$ (pada kondisi terminal $dU/dt = 0 \implies F_T = F_D + F_f$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika kereta jet memiliki dorong konstan $F_T = 400\,\text{N}$ dan gesekan tetap $F_f = 40\,\text{N}$, maka gaya hambat aerodinamis pada kecepatan terminal → hasil: $F_D = 360\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan koefisien seret $C_D$ hanya dipakai sebagai besaran masukan diketahui.</p>
  <h4>Keterkaitan</h4>
  <p>Memperjelas batas realistis sebelum menghitung kecepatan roket di Bab 10.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menganggap kendaraan jet terus mengalami percepatan konstan tanpa batas kecepatan.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Perbedaan Persamaan Tunak, Tak-Tunak, dan Berakselerasi</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan matriks panduan memilih bentuk persamaan momentum yang tepat untuk tiap masalah rekayasa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan tiga kelas masalah CV (tunak inersial, tak-tunak diam, non-inersial berakselerasi) secara cepat.</p>
  <h4>Poin bahasan</h4>
  <p>Menentukan apakah $\partial/\partial t = 0$ dan $\mathbf{a}_{\text{CV}} = 0$ mencegah penghapusan suku krusial di awal penyelesaian. Rujukan inti: [S1] (Bab 6), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kondisi $\partial/\partial t$, kondisi $\mathbf{a}_{\text{CV}}$, pilihan kerangka referensi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Jika benda diam dan aliran tetap $\to$ tunak inersial; jika massa tangki berubah $\to$ tak-tunak; jika benda dipercepat $\to$ non-inersial.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menentukan kategori tiga kasus: (1) belokan pipa stasioner = tunak inersial, (2) tangki yang diisi = tak-tunak, (3) roket yang meluncur = tak-tunak non-inersial.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjadi ringkasan akhir paruh pertama buku sebelum masuk ke propulsi dan turbin.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup Bab 1–9 dan mengantar Bab 10 (Dasar *Thrust*).</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus aliran tunak untuk menghitung percepatan roket yang kehilangan massa bahan bakar cepat.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Dasar Aksi Dorong (Thrust) Jet dan Roket — Pengantar</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan persamaan momentum pada mesin jet pernapas-udara dan roket pada tingkat pengantar tanpa membahas perancangan ruang bakar penuh.</p>

  <details>
  <summary><h3>A. Persamaan Gaya Dorong Umum Mesin Jet (*Air-Breathing Engine*)</h3></summary>
  <p><strong>Catatan:</strong> Menurunkan persamaan gaya dorong netto dari laju udara masuk, bahan bakar, gas buang, dan selisih tekanan keluar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung gaya dorong (*thrust*) dasar sebuah mesin jet atau turbojet ideal.</p>
  <h4>Poin bahasan</h4>
  <p>Mesin jet menghisap udara sebesar $\dot{m}_a$ pada kecepatan terbang $V_0$, menambahkan bahan bakar $\dot{m}_f$, lalu memancarkan gas buang pada kecepatan relatif $V_e$. Dorong netto adalah perubahan momentum ditambah suku tekanan $(p_e - p_0)A_e$. Rujukan inti: [S1] (Sec. 6-5), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju massa udara $\dot{m}_a$, laju bahan bakar $\dot{m}_f$, kecepatan buang relatif $V_e$, kecepatan terbang $V_0$, gaya dorong $F_T$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_T = (\dot{m}_a + \dot{m}_f) V_e - \dot{m}_a V_0 + (p_e - p_0) A_e$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mesin jet diam di uji bangku ($V_0 = 0$) dengan $\dot{m}_a = 50\,\text{kg/s}$, $\dot{m}_f = 1\,\text{kg/s}$, $V_e = 600\,\text{m/s}$, $p_e = p_0$ → hasil: $F_T = 51 \times 600 = 30{,}6\,\text{kN}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya tingkat pengantar momentum; siklus termodinamika Brayton dan desain kompresor/nozel supersonik berada di luar cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi pembanding langsung dengan gaya dorong roket tanpa udara luar pada Bab 10.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan laju massa udara masuk $-\dot{m}_a V_0$ saat pesawat sudah bergerak kencang di udara.</p>
  </details>

  <details>
  <summary><h3>B. Gaya Dorong Roket Ideal dan Suku Tekanan Nozel</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan perbedaan roket yang membawa sendiri oksidator sehingga tidak ada laju massa masuk $\dot{m}_{\text{in}} = 0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung *thrust* roket dari laju propelan $\dot{m}_p$, kecepatan buang efektif $V_e$, dan selisih tekanan ujung nozel.</p>
  <h4>Poin bahasan</h4>
  <p>Karena roket tidak menghisap udara dari luar, suku masuk hilang. Tekanan buang $p_e$ di nozel tidak selalu sama dengan tekanan atmosfer $p_a$, terutama saat roket naik ke ketinggian tinggi. Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Laju konsumsi propelan $\dot{m}_p$, kecepatan buang $V_e$, kecepatan buang efektif $c_{\text{eff}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_T = \dot{m}_p V_e + (p_e - p_a) A_e = \dot{m}_p c_{\text{eff}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roket uji menyemburkan $\dot{m}_p = 20\,\text{kg/s}$ dengan $V_e = 2500\,\text{m/s}$, $p_e = 120\,\text{kPa}$, $p_a = 100\,\text{kPa}$, dan $A_e = 0{,}25\,\text{m}^2$ → hasil: $F_T = 50{,}0\,\text{kN} + 5{,}0\,\text{kN} = 55{,}0\,\text{kN}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar analisis momentum saja; desain propulsi roket penuh berada di luar cakupan seri ini.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan mengapa daya dorong roket justru *meningkat* di ruang hampa ($p_a = 0$).</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira dorong roket berkurang di luar angkasa karena menganggap roket perlu 'mendorong udara'.</p>
  </details>

  <details>
  <summary><h3>C. Persamaan Gerak Roket Vertikal dan Pengantar Persamaan Tsiolkovsky</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan gaya dorong dengan penurunan massa roket terhadap waktu untuk memperoleh kenaikan kecepatan ideal $\Delta v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung $\Delta v$ dasar roket satu tahap di ruang bebas tanpa gravitasi dan hambatan udara.</p>
  <h4>Poin bahasan</h4>
  <p>Ketika propelan terbakar habis, massa roket turun dari massa awal $m_0$ ke massa kering akhir $m_f$. Integrasi persamaan momentum non-inersial menghasilkan persamaan roket ideal Tsiolkovsky. Rujukan inti: [S3] (Sec. 4.5), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa awal $m_0$, massa akhir $m_f$, rasio massa $m_0/m_f$, kenaikan kecepatan $\Delta v$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\Delta v = c_{\text{eff}} \ln\left(\frac{m_0}{m_f}\right)$ (di luar medan gravitasi dan drag).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roket kecil bermassa awal $m_0 = 100\,\text{kg}$, massa kering $m_f = 25\,\text{kg}$, dan $c_{\text{eff}} = 2000\,\text{m/s}$ → hasil: $\Delta v = 2000 \ln(4) = 2773\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Model ideal 1D tanpa gravitasi, *drag* atmosfer, dan pementasan (*staging*).</p>
  <h4>Keterkaitan</h4>
  <p>Mengakhiri contoh gerak non-inersial yang dimulai di Bab 9.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa rata-rata $(m_0+m_f)/2$ pada $F = ma$ untuk perubahan massa sangat besar.</p>
  </details>

  <details>
  <summary><h3>D. Impuls Spesifik ($I_{sp}$) sebagai Indikator Efisiensi Propelan</h3></summary>
  <p><strong>Catatan:</strong> Mendefinisikan $I_{sp}$ dalam satuan detik sebagai ukuran berapa lama $1\,\text{N}$ berat propelan sanggup menghasilkan $1\,\text{N}$ gaya dorong.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengonversi antara kecepatan buang efektif $c_{\text{eff}}$ dan impuls spesifik $I_{sp}$.</p>
  <h4>Poin bahasan</h4>
  <p>Impuls spesifik menyederhanakan perbandingan kinerja berbagai mesin jet maupun roket tanpa bergantung pada ukuran fisik mesin. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Impuls spesifik $I_{sp}$ (s), percepatan gravitasi standar $g_0 = 9{,}81\,\text{m/s}^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$I_{sp} = \frac{F_T}{\dot{m}_p g_0} = \frac{c_{\text{eff}}}{g_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Roket dengan $c_{\text{eff}} = 2943\,\text{m/s}$ → hasil: memiliki impuls spesifik $I_{sp} = 2943 / 9{,}81 = 300\,\text{s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Pembahasan terbatas pada definisi kinerja berbasis momentum.</p>
  <h4>Keterkaitan</h4>
  <p>Memberikan konteks perbandingan efisiensi sebelum masuk ke turbin hidrolik di Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Lupa memasukkan konstanta gravitasi standar $g_0$ saat mengonversi $I_{sp}$ menjadi satuan kecepatan m/s.</p>
  </details>

  <details>
  <summary><h3>E. Efisiensi Propulsi Dasar Jet Berbasis Rasio Kecepatan ($V_0/V_e$)</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa mesin jet bergerak lebih efisien ketika kecepatan keluar $V_e$ tidak jauh lebih besar dari kecepatan terbang $V_0$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung efisiensi propulsi ideal $\eta_p$ dari rasio kecepatan $V_0/V_e$.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk laju udara masuk-keluar hampir sama ($\dot{m}_f \ll \dot{m}_a$), efisiensi propulsi yang mengubah daya kinetik jet menjadi daya dorong gerak pesawat meningkat saat $V_e$ mendekati $V_0$ (namun memerlukan aliran massa udara lebih besar seperti *turbofan*). Rujukan inti: [S1] (Bab 6), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Daya propulsi $P_p = F_T V_0$, efisiensi propulsi $\eta_p$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\eta_p = \frac{2}{1 + V_e/V_0}$ (untuk $\dot{m}_f \ll \dot{m}_a$ dan $p_e = p_0$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pesawat terbang pada $V_0 = 250\,\text{m/s}$ dengan kecepatan buang $V_e = 500\,\text{m/s}$ → hasil: $\eta_p = 2 / (1 + 2) = 66{,}7\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak membahas desain *bypass ratio* kipas maupun aerodinamika pesawat penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup sub-topik propulsi dasar dan bersiap beralih ke turbin impuls Bab 11.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi propulsi mencapai puncak saat mesin diam ($V_0 = 0$, padahal $P_p = 0$ dan $\eta_p = 0$).</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Persamaan Momen Momentum untuk Rotor dan Turbin Impuls</h2></summary>
<p><strong>Catatan:</strong> Bab ini memperluas persamaan torsi dasar dari Bab 2.E menjadi persamaan Euler untuk menganalisis gaya tangensial dan daya poros rotor.</p>

  <details>
  <summary><h3>A. Penurunan Persamaan Torsi Euler pada Volume Kendali Berputar</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan torsi poros eksternal $T_{\text{poros}}$ dengan perubahan momentum sudut fluida dari jari-jari $r_1$ ke $r_2$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menuliskan dan menerapkan persamaan torsi Euler pada aliran tunak masuk-keluar rotor.</p>
  <h4>Poin bahasan</h4>
  <p>Momentum sudut persatuan massa adalah $r V_\theta$. Untuk turbin yang mengekstrak energi dari fluida, produk $r_1 V_{\theta 1}$ pada saluran masuk lebih besar dari $r_2 V_{\theta 2}$ pada saluran keluar. Rujukan inti: [S1] (Sec. 6-6), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Jari-jari masuk/keluar $r_1, r_2$, kecepatan tangensial absolut $V_{\theta 1}, V_{\theta 2}$, torsi poros $T_{\text{poros}}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$T_{\text{poros}} = \dot{m}(r_1 V_{\theta 1} - r_2 V_{\theta 2})$ (untuk turbin, positif searah putaran).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin menerima air $\dot{m} = 100\,\text{kg/s}$ pada $r_1 = 0{,}5\,\text{m}$ dengan $V_{\theta 1} = 18\,\text{m/s}$, keluar hampir radial ($V_{\theta 2} = 0$) → hasil: torsi poros $T = 100(0{,}5\times 18 - 0) = 900\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada persamaan integral CV; rancangan sudut sudu turbin reaksi penuh berada di rumpun Turbin, Pompa, dan Kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi inti perhitungan daya poros di Bab 11.B dan Pelton Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan radial $V_r$ atau aksial $V_z$ ikut menghasilkan torsi terhadap sumbu poros $z$.</p>
  </details>

  <details>
  <summary><h3>B. Daya Poros dan Head Euler Turbin</h3></summary>
  <p><strong>Catatan:</strong> Mengalikan torsi Euler dengan kecepatan sudut $\omega$ untuk mendapatkan daya fluida yang dipindahkan ke poros.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung daya poros $P = T\omega$ dan *head* energi yang diekstrak $H_t$.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $U = \omega r$, perkalian $T\omega$ langsung menghubungkan kecepatan keliling sudu $U$ dengan komponen kecepatan tangensial absolut $V_\theta$. Rujukan inti: [S1] (Sec. 6-6), [S2] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan sudut $\omega = 2\pi N / 60$ (rad/s), kecepatan keliling sudu $U_1 = \omega r_1, U_2 = \omega r_2$, daya $P$ (W).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P = \dot{m}(U_1 V_{\theta 1} - U_2 V_{\theta 2})$ dan $H_t = \frac{U_1 V_{\theta 1} - U_2 V_{\theta 2}}{g}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika rotor Bab 11.A berputar pada $N = 300\,\text{rpm}$ ($\omega = 31{,}42\,\text{rad/s}$) → hasil: daya poros $P = 900 \times 31{,}42 = 28{,}27\,\text{kW}$ dan *head* diekstrak $H_t = 28{,}270 / (100 \times 9{,}81) = 28{,}8\,\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Belum memperhitungkan kerugian mekanis bantalan dan kebocoran rumah turbin.</p>
  <h4>Keterkaitan</h4>
  <p>Dipakai untuk menghitung daya listrik kasar PLTMH Pelton Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan satuan putaran per menit (rpm) langsung sebagai $\omega$ tanpa mengalikannya dengan $2\pi/60$.</p>
  </details>

  <details>
  <summary><h3>C. Gaya Tangensial versus Gaya Aksial pada Bantalan Turbin</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan komponen gaya pemutar poros ($F_\theta$) dari komponen dorong aksial ($F_z$) yang harus ditahan *thrust bearing*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali beban dorong aksial akibat perubahan kecepatan aksial atau perbedaan tekanan sisi sudu.</p>
  <h4>Poin bahasan</h4>
  <p>Roda turbin impuls murni dirancang simetris agar beban aksial bersihnya mendekati nol, sedangkan turbin reaksi atau aliran aksial menuntut bantalan aksial yang kuat. Rujukan inti: [S3] (Bab 10), [S4] (Bab 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya tangensial $F_\theta = T/r$, gaya aksial $F_z$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_z = \dot{m}(V_{z1} - V_{z2}) + (p_1 - p_2) A_{\text{cakram}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika cakram turbin berdiameter $0{,}4\,\text{m}$ mengalami selisih tekanan statis $\Delta p = 150\,\text{kPa}$ tanpa lubang penyeimbang → hasil: beban tekan aksial pada bantalan $F_z = 150{,}000 \times 0{,}1257 = 18{,}85\,\text{kN}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada identifikasi beban dasar bantalan dari persamaan momentum.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan keuntungan mekanis mangkuk ganda simetris pada roda Pelton (Bab 13.A).</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan gaya dorong aksial ketika memeriksa umur pakai bantalan poros rotor.</p>
  </details>

  <details>
  <summary><h3>D. Perbedaan Prinsip Turbin Impuls dan Turbin Reaksi (Sekilas)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan lokasi perubahan tekanan: seluruhnya di nozel (impuls) versus sebagian di sudu rotor (reaksi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan turbin impuls dari reaksi berdasarkan tekanan di sekitar sudu putar.</p>
  <h4>Poin bahasan</h4>
  <p>Pada turbin impuls (seperti Pelton), seluruh *head* tekanan diubah menjadi energi kinetik di nozel terbuka sehingga tekanan sebelum dan sesudah sudu sama ($p_1 = p_2 = p_{\text{atm}}$). Pada turbin reaksi (Francis/Kaplan), penurunan tekanan berlanjut di dalam sudu rotor. Rujukan inti: [S1] (Bab 14), [S2] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Derajat reaksi $R = \Delta p_{\text{rotor}} / \Delta p_{\text{total}}$ ($R = 0$ untuk impuls murni).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Turbin impuls: $V_{r2} = k V_{r1}$ karena $p_1 = p_2$; turbin reaksi: $V_{r2} \gt V_{r1}$ karena ekspansi tekanan dalam sudu.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada turbin Pelton $200\,\text{m}$ *head*, air meninggalkan nozel dengan tekanan gage $0\,\text{Pa}$ dan kecepatan mendekati $62\,\text{m/s}$, lalu keluar mangkuk tetap pada tekanan atmosfer.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian sekilas sebagai pembeda cakupan; rancangan detail turbin reaksi ada di buku terpisah.</p>
  <h4>Keterkaitan</h4>
  <p>Mengantar fokus buku pada sudut defleksi dan turbin impuls Pelton di Bab 12–13.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan persamaan Bernoulli tanpa kerja poros di antara sisi masuk dan keluar sudu turbin yang bergerak.</p>
  </details>

  <details>
  <summary><h3>E. Contoh Perhitungan Segitiga Kecepatan pada Sudu Impuls Tunggal</h3></summary>
  <p><strong>Catatan:</strong> Memadukan vektor kecepatan masuk, kecepatan sudu, dan sudut keluar untuk memperoleh komponen $V_{\theta 1}$ dan $V_{\theta 2}$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung perubahan kecepatan tangensial $\Delta V_\theta$ dan daya pada satu tingkat sudu impuls.</p>
  <h4>Poin bahasan</h4>
  <p>Menyelesaikan segitiga kecepatan pada sudut keluar tertentu merupakan jembatan langsung menuju analisis sudu *Pelton* yang membelokkan air $160^\circ\text{–}170^\circ$. Rujukan inti: [S3] (Bab 10), [S4] (Bab 11).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut nozel masuk $\alpha_1$, sudut keluar relatif sudu $\beta_2$, kecepatan keliling $U$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_{\theta 1} = V_1\cos\alpha_1$ dan $V_{\theta 2} = U - V_{r2}\cos\beta_2$ (jika searah mundur relatif terhadap $U$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet $V_1 = 40\,\text{m/s}$ masuk searah gerak sudu ($\alpha_1 = 0^\circ$), $U = 18\,\text{m/s}$, $\beta_2 = 15^\circ$ (dibelokkan $165^\circ$), $k = 0{,}92$ → hasil: $V_{r1} = 22\,\text{m/s}$, $V_{r2} = 20{,}24\,\text{m/s}$, $V_{\theta 2} = 18 - 20{,}24\cos 15^\circ = -1{,}55\,\text{m/s}$, dan $\Delta V_\theta = 41{,}55\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran keluar diasumsikan seragam di satu jari-jari rata-rata.</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan langsung pada contoh terhitung Pelton Bab 13.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Salah menentukan tanda minus pada $V_{\theta 2}$ ketika proyeksi air keluar sedikit berlawanan arah putar sudu.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Sudut Defleksi, Bentuk Sudu, dan Optimasi Profil</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah secara sistematis bagaimana sudut defleksi dan geometri pelat mengubah besar dan arah gaya tumbukan.</p>

  <details>
  <summary><h3>A. Pengaruh Sudut Defleksi Total ($0^\circ$ hingga $180^\circ$) pada Gaya</h3></summary>
  <p><strong>Catatan:</strong> Memplot hubungan $(1 - \cos\beta)$ untuk melihat bagaimana gaya tumbuh tajam saat sudut melewati $90^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan gaya tumbuk pada sudut $30^\circ$, $60^\circ$, $90^\circ$, $120^\circ$, dan $180^\circ$.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk jet yang sama ($\dot{m}V$), faktor gaya $(1 - \cos\beta)$ bernilai $0{,}134$ pada $30^\circ$, $0{,}500$ pada $60^\circ$, $1{,}000$ pada $90^\circ$, $1{,}500$ pada $120^\circ$, dan $2{,}000$ pada $180^\circ$. Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut defleksi total $\beta$ (diukur dari perpanjangan sumbu datang jet), faktor defleksi $f(\beta) = 1 - \cos\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x / (\dot{m}V) = 1 - \cos\beta$ (tanpa gesekan, pelat diam).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet $\dot{m}V = 100\,\text{N}$ yang membelok $120^\circ$ menghasilkan gaya $F_x = 150\,\text{N}$ → hasil: kenaikan $50\%$ dibanding pelat datar $90^\circ$ ($100\,\text{N}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi aliran bebas inkompresibel dan tidak terlepas sebelum mencapai sudut keluar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi dasar pertimbangan sudut mangkuk Pelton di Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira penggandaan sudut dari $90^\circ$ ke $180^\circ$ selalu menggandakan biaya kerugian gesek (padahal bentuk lengkung halus tetap efisien).</p>
  </details>

  <details>
  <summary><h3>B. Kompromi Sudut Defleksi pada Pelat Deflektor Nyata</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pembalikan $180^\circ$ murni sulit diterapkan akibat gangguan jet buangan terhadap jet datang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih sudut defleksi praktis ($160^\circ\text{–}170^\circ$) untuk meminimalkan interferensi aliran balik.</p>
  <h4>Poin bahasan</h4>
  <p>Jika air benar-benar dibalik $180^\circ$, air yang keluar berisiko menabrak mangkuk atau jet berikutnya yang masih datang. Mengurangi sudut ke $165^\circ$ hanya menurunkan $(1 - \cos\beta)$ dari $2{,}000$ ke $1{,}966$ ($-1{,}7\%$), namun membuat aliran keluar aman. Rujukan inti: [S1] (Bab 14), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut buang balik $\gamma = 180^\circ - \beta$ (tipikal $10^\circ\text{–}20^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{\Delta F}{F_{180^\circ}} = \frac{(1 - \cos\beta) - 2}{2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk sudut $\beta = 165^\circ$ ($\gamma = 15^\circ$) → hasil: faktor gaya adalah $1 - (-0{,}9659) = 1{,}966$, sehingga efisiensi geometri hanya turun $1{,}7\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip aliran, bukan detail pengecoran cetakan sudu.</p>
  <h4>Keterkaitan</h4>
  <p>Diterapkan langsung pada geometri mangkuk ganda Pelton Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Memilih sudut tepat $180^\circ$ di gambar desain dan mengabaikan jalur keluarnya air buangan.</p>
  </details>

  <details>
  <summary><h3>C. Gaya Samping (Lateral) Akibat Defleksi Tidak Simetris</h3></summary>
  <p><strong>Catatan:</strong> Menghitung komponen gaya $F_y$ tegak lurus arah jet datang ketika pelat membelokkan air hanya ke satu sisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan keunggulan sudu pemecah simetris terhadap pelat tunggal miring dalam hal gaya lateral.</p>
  <h4>Poin bahasan</h4>
  <p>Satu sudu lengkung $120^\circ$ ke atas menimbulkan gaya tekan ke bawah $F_y = \dot{m}V\sin 120^\circ$ yang membebani bantalan. Dengan membelah jet menjadi dua arah simetris (atas dan bawah), gaya $F_y$ saling meniadakan ($F_y = 0$). Rujukan inti: [S2] (Bab 5), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Komponen gaya lateral $F_y = \dot{m}V k\sin\beta$ untuk deflektor satu sisi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sudu ganda simetris: $F_{y,\text{neto}} = \frac{\dot{m}}{2}V k\sin\beta - \frac{\dot{m}}{2}V k\sin\beta = 0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet $\dot{m}V = 200\,\text{N}$ dibelokkan satu sisi ke $\beta = 120^\circ$ ($k = 0{,}95$) → hasil: menimbulkan gaya lateral $F_y = 200(0{,}95)(0{,}866) = 164{,}5\,\text{N}$, sedangkan pada mangkuk ganda $F_y = 0\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Aliran dianggap terbelah tepat sama rata ($50\%\text{–}50\%$) oleh rusuk pemisah.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara fisik bentuk khas mangkuk terbelah (*splitter*) pada roda Pelton.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan gaya reaksi vertikal pada braket deflektor tunggal.</p>
  </details>

  <details>
  <summary><h3>D. Ketebalan Jet dan Jari-Jari Kelengkungan Minimum Sudu</h3></summary>
  <p><strong>Catatan:</strong> Membahas risiko separasi aliran dan percikan liar bila pelat lengkung terlalu tajam dibanding diameter jet.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengecek rasio jari-jari kelengkungan sudu terhadap diameter jet ($R_s/d_j$) secara kualitatif.</p>
  <h4>Poin bahasan</h4>
  <p>Agar jet mengikuti kontur pelat dengan lancar dan tanpa rugi turbulen besar, kelengkungan sudu harus cukup landai dan tepi pemotong (*splitter*) harus tajam. Rujukan inti: [S2] (Bab 5), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter jet $d_j$, jari-jari lengkung dalam sudu $R_s$, lebar dalam mangkuk $B_m \approx 2{,}8\text{–}3{,}2\,d_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pedoman rasio awal mangkuk impuls: lebar $B_m \approx 3 d_j$ dan panjang $L_m \approx 2{,}5 d_j$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jet nozel berdiameter $d_j = 50\,\text{mm}$ → hasil: perkiraan lebar mangkuk minimum yang cukup menampung penyebaran air adalah $B_m \approx 150\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Hanya pedoman proporsi konseptual, bukan gambar teknik manufaktur.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi kajian efisiensi nyata Pelton pada Bab 13.</p>
  <h4>Kesalahan umum</h4>
  <p>Merancang pelat deflektor lebih sempit dari $2\,d_j$ sehingga air meluap sebelum berbelok penuh.</p>
  </details>

  <details>
  <summary><h3>E. Evaluasi Eksperimental Sudut Defleksi dengan Rasio Gaya</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan rasio gaya $F_{\text{lengkung}}/F_{\text{datar}}$ sebagai cara kalibrasi cepat pada praktikum *impact of jet*.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memperkirakan faktor gesekan sudu $k$ dari data laboratorium rasio gaya mangkuk terhadap pelat datar.</p>
  <h4>Poin bahasan</h4>
  <p>Dengan mengukur gaya pada pelat datar ($F_0 = \dot{m}V$) dan mangkuk $180^\circ$ ($F_{180} = (1+k)\dot{m}V$) pada debit sama, faktor gesek $k$ dapat diekstrak langsung tanpa bergantung pada kesalahan ukur diameter jet. Rujukan inti: [S1] (Bab 6), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio gaya terukur $r_F = F_{180}/F_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$k = r_F - 1$ (untuk mangkuk ideal $\beta = 180^\circ$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika percobaan pada debit tetap menghasilkan $F_0 = 8{,}2\,\text{N}$ dan $F_{180} = 15{,}5\,\text{N}$ → hasil: $r_F = 1{,}89 \implies k \approx 0{,}89$.</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku bila tinggi jatuh jet ke kedua target disamakan.</p>
  <h4>Keterkaitan</h4>
  <p>Sangat praktis dipakai pada modul praktikum Bab 15.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan debit air berbeda saat membandingkan pelat datar dan mangkuk cekung.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Analisis Jet pada Turbin Pelton — Sekilas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan seluruh konsep nozel, defleksi, dan momen momentum pada kasus paling ikonis: turbin impuls Pelton (sekilas, tanpa desain mekanis penuh).</p>

  <details>
  <summary><h3>A. Arsitektur Dasar Nozel, Jarum Pengatur, dan Mangkuk Ganda (*Bucket*)</h3></summary>
  <p><strong>Catatan:</strong> Mengenal empat komponen kunci yang membentuk lintasan momentum pada roda Pelton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan fungsi nozel, jarum *spear*, *splitter* mangkuk ganda, dan deflektor pengaman.</p>
  <h4>Poin bahasan</h4>
  <p>Jet air berkecepatan tinggi keluar dari nozel yang diatur jarum *spear* (mengubah debit tanpa mengubah kecepatan jet secara drastis), mengenai rusuk tajam (*splitter*) mangkuk ganda yang membelah air simetris ke sudut $160^\circ\text{–}170^\circ$. Rujukan inti: [S1] (Sec. 14-3), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter jet $d_j$, diameter jarak lingkar (*pitch diameter*) $D_p$, rasio jet $m = D_p/d_j$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Pedoman rasio kecepatan jet-roda umum: $D_p / d_j \ge 10\text{–}14$ agar jumlah mangkuk dan jalur aliran efektif.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada diameter roda $D_p = 1{,}0\,\text{m}$ dan jet $d_j = 0{,}08\,\text{m}$ → hasil: rasio $D_p/d_j = 12{,}5$ (memenuhi syarat umum impuls).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada prinsip aliran momentum; analisis kekuatan lelah akar mangkuk dan bantalan berada di rumpun Turbin, Pompa, dan Kompresor.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan konsep defleksi simetris dari Bab 12.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengatur debit turbin Pelton dengan menutup katup utama pipa pesat yang bisa memicu *water hammer* alih-alih menggerakkan jarum *spear*.</p>
  </details>

  <details>
  <summary><h3>B. Menghitung Kecepatan Jet dari Head Efektif ($H_{\text{eff}}$)</h3></summary>
  <p><strong>Catatan:</strong> Mengubah *head* air bersih menjadi kecepatan jet keluar nozel dengan koreksi koefisien kecepatan $C_v$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kecepatan jet aktual $V_1$ dan diameter jet yang dibutuhkan untuk debit tertentu.</p>
  <h4>Poin bahasan</h4>
  <p>Pada ujung nozel yang terbuka ke atmosfer, persamaan energi tereduksi menjadi rumus Torricelli terkoreksi $V_1 = C_v \sqrt{2 g H_{\text{eff}}}$ dengan $C_v \approx 0{,}97\text{–}0{,}99$. Rujukan inti: [S1] (Sec. 14-3), [S2] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>*Head* efektif di pangkal nozel $H_{\text{eff}}$ (m), koefisien kecepatan $C_v$, debit per nozel $Q$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_1 = C_v \sqrt{2 g H_{\text{eff}}}$ dan $d_j = \sqrt{\frac{4Q}{\pi V_1}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Turbin Pelton pada *head* bersih $H_{\text{eff}} = 180\,\text{m}$ dengan $C_v = 0{,}98$ dan debit $Q = 0{,}25\,\text{m}^3/\text{s}$ → hasil: $V_1 = 0{,}98\sqrt{2(9{,}81)(180)} = 58{,}24\,\text{m/s}$ dan diameter jet $d_j = 73{,}9\,\text{mm}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menggunakan *head* efektif sesudah dikurangi rugi gesekan pipa pesat (*penstock*).</p>
  <h4>Keterkaitan</h4>
  <p>Memanfaatkan koefisien nozel $C_v$ dari Bab 4.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai *head* kotor (*gross head*) langsung tanpa mengurangi kerugian gesek pipa pesat.</p>
  </details>

  <details>
  <summary><h3>C. Torsi, Daya Poros, dan Efisiensi Hidrolik Roda Pelton</h3></summary>
  <p><strong>Catatan:</strong> Menghitung daya mekanis teoritis pada kondisi rasio kecepatan optimum $U/V_1 \approx 0{,}46\text{–}0{,}48$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung torsi, daya hidrolik, dan efisiensi roda Pelton dari segitiga kecepatan.</p>
  <h4>Poin bahasan</h4>
  <p>Secara ideal efisiensi puncak tercapai pada $\phi = U/V_1 = 0{,}50$, namun karena gesekan permukaan dan hambatan udara (*windage*), nilai optimum praktis berada pada $\phi \approx 0{,}46\text{–}0{,}48$. Rujukan inti: [S2] (Bab 12), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan keliling $U = \pi D_p N / 60$, faktor kecepatan sudu $k$, sudut keluar $\beta$ ($160^\circ\text{–}170^\circ$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$P_{\text{roda}} = \rho Q (V_1 - U)(1 - k\cos\beta) U$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Melanjutkan Bab 13.B ($Q = 0{,}25\,\text{m}^3/\text{s}$, $V_1 = 58{,}24\,\text{m/s}$), dengan $U = 0{,}47 V_1 = 27{,}37\,\text{m/s}$, $\beta = 165^\circ$, $k = 0{,}90$ → hasil: $P_{\text{roda}} = 250(30{,}87)(1{,}869)(27{,}37) = 394{,}8\,\text{kW}$ (efisiensi hidrolik $\eta_h = 93{,}1\%$ terhadap daya jet $424{,}0\,\text{kW}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Efisiensi keseluruhan PLTMH masih harus dikalikan efisiensi mekanis dan efisiensi generator.</p>
  <h4>Keterkaitan</h4>
  <p>Menyatukan materi Bab 7.C–D, Bab 11.B, dan Bab 12.B dalam satu contoh utuh.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira efisiensi turbin keseluruhan sama dengan efisiensi hidrolik $93\%$ tanpa memperhitungkan rugi nozel, mekanis, dan generator.</p>
  </details>

  <details>
  <summary><h3>D. Fungsi Pelat Deflektor Pengaman Saat Kehilangan Beban</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan prinsip defleksi Bab 8.C dengan proteksi *runaway speed* pada roda Pelton.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa deflektor jet diperlukan sebelum jarum *spear* menutup perlahan.</p>
  <h4>Poin bahasan</h4>
  <p>Jika beban listrik generator tiba-tiba lepas, jarum *spear* tidak boleh menutup mendadak karena berisiko memicu *water hammer* besar di pipa pesat. Sebagai gantinya, pelat deflektor cepat menyabet jet keluar dari mangkuk sehingga torsi turun seketika. Rujukan inti: [S1] (Bab 14), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya kejut pada pelat deflektor $F_{\text{def}}$, waktu respons tutup deflektor ($\sim 1\text{–}2\,\text{s}$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{def},x} = \dot{m} V_1 (1 - \cos\theta_{\text{def}})$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Untuk jet Bab 13.B ($\dot{m} = 250\,\text{kg/s}$, $V_1 = 58{,}24\,\text{m/s}$), deflektor yang membelokkan jet $\theta = 30^\circ$ ke samping menerima gaya horizontal awal → hasil: $F_x = 14{,}560(1 - 0{,}866) = 1951\,\text{N}$ dan gaya samping $F_y = 7280\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Uraian sekilas tentang dinamika proteksi; sistem kontrol governor dibahas di cabang Kendali.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan topik *water hammer* (Bab 9.B) dengan pelat deflektor (Bab 8.C).</p>
  <h4>Kesalahan umum</h4>
  <p>Menutup jarum *spear* dalam waktu $1\,\text{s}$ pada pipa pesat panjang sehingga memecahkan pipa.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan Batas Kajian Turbin Pelton dalam Buku Ini</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan bahwa buku ini hanya mencakup analisis momentum jet pada satu roda Pelton secara ringkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memetakan topik Pelton lanjutan (multi-nozel kompleks, kekuatan material, kavitasi) ke literatur mesin turbo.</p>
  <h4>Poin bahasan</h4>
  <p>Perhitungan lanjutan seperti desain sistem multi-nozel 4–6 pancaran, keausan erosi pasir kuarsa, getaran poros, dan keseimbangan rotor dilakukan pada buku *Turbin, Pompa, dan Kompresor*. Rujukan inti: [S2] (Bab 12), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Cakupan jet tunggal ideal vs perancangan pembangkit listrik tenaga air penuh.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan hasil daya Bab 13.C sebagai masukan awal studi kelayakan tenaga air.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Daya jet $424\,\text{kW}$ pada satu nozel dengan $\eta_{\text{nozel}} \approx 96\%$, $\eta_h \approx 93\%$, dan $\eta_{\text{mek-gen}} \approx 92\%$ menghasilkan daya listrik kasar $\approx 348\,\text{kW}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Menjaga batas cakupan terhadap rumpun mesin fluida.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 13 ke studi kasus terintegrasi Bab 14.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan erosi partikel padat pada air sungai saat merancang umur nozel dan *splitter*.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Studi Kasus Rekayasa Terintegrasi</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pembaca menyelesaikan tiga skenario desain nyata dari input data lapangan hingga verifikasi gaya baut dan pondasi.</p>

  <details>
  <summary><h3>A. Kasus 1: Gaya Jangkar pada Belokan Pipa Induk Air Bersih</h3></summary>
  <p><strong>Catatan:</strong> Menghitung beban lengkap pada *elbow* $90^\circ$ DN300 termasuk lonjakan uji tekanan hidrostatis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan gaya jangkar saat operasi normal versus saat pengujian tekan $1{,}5\times$.</p>
  <h4>Poin bahasan</h4>
  <p>Pipa DN300 ($D = 0{,}30\,\text{m}$) mengalirkan $Q = 0{,}20\,\text{m}^3/\text{s}$ pada tekanan operasi $p = 400\,\text{kPa}$ (tekanan uji $600\,\text{kPa}$). Pada pipa besar, komponen tekanan statis mendominasi komponen momentum. Rujukan inti: [S1] (Bab 6), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas penampang $A = 0{,}0707\,\text{m}^2$, kecepatan $V = 2{,}83\,\text{m/s}$, $\dot{m}V = 566\,\text{N}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$R = \sqrt{2}(pA + \dot{m}V)$ (belokan $90^\circ$ berdiameter sama).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Saat operasi ($400\,\text{kPa}$): $pA = 28{,}27\,\text{kN}$, $R_{\text{op}} = 40{,}78\,\text{kN}$. Saat uji tekan statis ($600\,\text{kPa}, V=0$): $R_{\text{uji}} = \sqrt{2}(42{,}41) = 59{,}98\,\text{kN}$ → hasil: beban desain blok jangkar harus mengikuti <strong>$60\,\text{kN}$</strong>.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup analisis tegangan dinding pipa tipis (ASME B31.3).</p>
  <h4>Keterkaitan</h4>
  <p>Mengintegrasikan Bab 5.A dan Bab 5.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Menetapkan ukuran pondasi berdasarkan tekanan operasi normal dan melupakan tekanan uji hidrostatis.</p>
  </details>

  <details>
  <summary><h3>B. Kasus 2: Tumbukan Jet Pembersih Industri (*Waterjet Cleaning*)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung gaya tolak nozel dan gaya tumbuk pada permukaan baja agar operator/robot aman.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung kedua sisi gaya: pada permukaan benda kerja dan pada lengan pemegang nozel.</p>
  <h4>Poin bahasan</h4>
  <p>Nozel bertekanan tinggi $p_1 = 20\,\text{MPa}$ memancarkan jet kecil $d = 1{,}5\,\text{mm}$ untuk membersihkan kerak pelat baja. Tekanan tinggi menghasilkan kecepatan besar meskipun debitnya kecil. Rujukan inti: [S1] (Sec. 6-4), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Luas jet $A_j = 1{,}767\times 10^{-6}\,\text{m}^2$, koefisien $C_v = 0{,}95$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$V_2 = C_v \sqrt{2 p_1 / \rho}$ dan $F = \rho A_j V_2^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menghitung gaya: $V_2 = 0{,}95\sqrt{40{,}000} = 190\,\text{m/s}$, $\dot{m} = 0{,}336\,\text{kg/s}$, → hasil: gaya tolak nozel maupun gaya tumbuk pelat datar adalah $F = 63{,}8\,\text{N}$ (masih aman dipegang satu tangan dengan dudukan bahu).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada gaya rata-rata; pengikisan material kerak adalah interaksi mikro-erosi di luar cakupan.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan Bab 4.E dan Bab 6.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Meremehkan kecepatan semburan air kecil karena debitnya hanya sekitar $20\,\text{L/min}$.</p>
  </details>

  <details>
  <summary><h3>C. Kasus 3: Perancangan Dasar Deflektor Uji Bangku Mesin Turbin</h3></summary>
  <p><strong>Catatan:</strong> Menentukan beban horizontal, vertikal, dan torsi guling rangka pelat deflektor $135^\circ$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menguji stabilitas guling pelat deflektor terhadap berat pondasi bajanya.</p>
  <h4>Poin bahasan</h4>
  <p>Pelat deflektor dipasang setinggi $h = 1{,}2\,\text{m}$ di atas lantai untuk membelokkan air buangan uji turbin ($\dot{m} = 80\,\text{kg/s}, V_1 = 25\,\text{m/s}, k = 0{,}92$). Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Momen guling $M_g = F_x \cdot h$, lengan penahan berat rangka $L_b$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = \dot{m}V_1(1 - k\cos 135^\circ)$ dan $F_y = \dot{m}V_1 k\sin 135^\circ$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Gaya horizontal $F_x = 2000(1 + 0{,}6505) = 3301\,\text{N}$, gaya tekan ke bawah $F_y = 1301\,\text{N}$ → hasil: momen guling di pangkal kaki rangka $M_g = 3301 \times 1{,}2 = 3961\,\text{N}\cdot\text{m}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Arah belok ke atas membuat komponen reaksi air pada pelat menekan ke bawah (membantu stabilitas), sedangkan bila dibelokkan ke bawah gaya reaksi mengangkat rangka.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan Bab 8.C dan Bab 12.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mendesain rangka deflektor hanya untuk menahan gaya horizontal $F_x$ tanpa memperhitungkan momen guling $F_x h$.</p>
  </details>

  <details>
  <summary><h3>D. Verifikasi Konsistensi Gaya Melalui Uji Keseimbangan Daya dan Massa</h3></summary>
  <p><strong>Catatan:</strong> Memastikan tidak ada kekeliruan input pada ketiga kasus dengan uji silang kontinuitas dan batasan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjalankan tiga uji kewajaran cepat pada setiap hasil perhitungan studi kasus.</p>
  <h4>Poin bahasan</h4>
  <p>Tiga uji kewajaran: (1) laju massa keluar = masuk, (2) gaya tidak boleh melebihi $2\dot{m}V$ pada jet bebas tanpa perbedaan tekanan, (3) daya poros turbin tidak pernah melebihi daya kinetik jet $\frac{1}{2}\dot{m}V^2$. Rujukan inti: [S1] (Bab 6), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas atas teoritis gaya jet bebas ($2\dot{m}V$), batas atas daya ($\frac{1}{2}\dot{m}V^2$).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cek: $F_{\text{jet}} \le 2\dot{m}V$ dan $\eta_h = P/(\frac{1}{2}\dot{m}V^2) \le 1$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada Kasus 2, daya jet adalah $0{,}5(0{,}336)(190)^2 = 6{,}06\,\text{kW}$; jika seorang analis mengklaim turbin kecil mendapat $8\,\text{kW}$ dari nozel itu → hasil: <strong>mustahil</strong> (melanggar kekekalan energi).</p>
  <h4>Batas Cakupan</h4>
  <p>Berlaku pada seluruh fluida inkompresibel tunak tanpa sumber energi eksternal.</p>
  <h4>Keterkaitan</h4>
  <p>Menjadi penutup disiplin verifikasi sebelum masuk ke bab eksperimen dan latihan.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyerahkan hasil simulasi atau hitungan kalkulator tanpa memeriksa batas fisik maksimum.</p>
  </details>

  <details>
  <summary><h3>E. Daftar Periksa Audit Perhitungan Gaya Pipa dan Deflektor</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan lembar periksa 8 butir sebelum menyerahkan gambar beban ke tim struktur/sipil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi bahwa setiap angka beban jangkar mencantumkan kondisi operasi, uji tekan, arah vektor, dan asumsi.</p>
  <h4>Poin bahasan</h4>
  <p>Delapan butir wajib: (1) sketsa CV, (2) sistem koordinat, (3) tekanan gage konsisten, (4) nilai $\beta$ dinyatakan, (5) berat fluida pipa besar dicek, (6) kondisi uji hidrostatis dicek, (7) tanda aksi-reaksi ke struktur dibalik benar, (8) satuan SI konsisten. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Status lolos/revisi per butir audit.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan rilis: $0$ butir tidak terverifikasi sebelum diserahkan ke perencana pondasi.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menemukan kesalahan umum saat insinyur melaporkan gaya reaksi *pada fluida* ($R_x$) sebagai gaya *pada baut* tanpa membalik tanda pada satu dokumen spesifikasi.</p>
  <h4>Batas Cakupan</h4>
  <p>Standar internal dokumen rekayasa mekanikal dasar.</p>
  <h4>Keterkaitan</h4>
  <p>Menjembatani hasil hitungan buku ini ke pekerjaan teknik sipil/struktur.</p>
  <h4>Kesalahan umum</h4>
  <p>Menulis angka gaya hanya sebagai skalar tanpa anak panah arah vektor pada gambar kerja.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Eksperimen Laboratorium, Pengukuran, dan Analisis Galat</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu pelaksanaan praktikum tumbukan jet dan pengukuran momentum aliran serta cara menafsirkan selisih data terhadap teori.</p>

  <details>
  <summary><h3>A. Persiapan Alat *Impact of Jet* dan Prosedur Kalibrasi Nol</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tata letak pipa pengumpan, nozel vertikal, pelat target, sel beban, dan tangki ukur debit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat melakukan kalibrasi nol neraca gaya dan memastikan keselarasan sumbu vertikal jet.</p>
  <h4>Poin bahasan</h4>
  <p>Sebelum aliran dibuka, pelat uji ditimbang nol (*tare*) agar massa logam pelat tidak mencemari hasil gaya fluida. Kelurusan vertikal nozel memastikan tidak ada komponen gaya samping yang menggesek bantalan pemandu. Rujukan inti: [S2] (Bab 5), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa penyeimbang/beban kalibrasi $m_b$, jarak ujung nozel ke pelat $h_0$ (m).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{ukur}} = m_b g$ (pada neraca lengan imbang).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila jarak nozel ke pelat $h_0 = 0{,}05\,\text{m}$ dan kecepatan keluar nozel $V_0 = 5{,}0\,\text{m/s}$, koreksi perlambatan gravitasi → hasil: $V_{\text{tumbuk}} = \sqrt{5^2 - 2(9{,}81)(0{,}05)} = 4{,}90\,\text{m/s}$ (gaya turun $4\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Pengamatan fokus pada aparatus laboratorium skala meja.</p>
  <h4>Keterkaitan</h4>
  <p>Menerapkan prinsip eksperimental yang diperkenalkan di Bab 1.E.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan koreksi perlambatan gravitasi pada nozel vertikal berkecepatan rendah.</p>
  </details>

  <details>
  <summary><h3>B. Pengukuran Debit Massal dengan Metode Waktu Tampung</h3></summary>
  <p><strong>Catatan:</strong> Menggunakan tangki timbang dan *stopwatch* untuk memperoleh debit aktual dengan ketidakpastian rendah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung laju aliran massa $\dot{m} = \Delta m / \Delta t$ beserta perkiraan galatnya.</p>
  <h4>Poin bahasan</h4>
  <p>Pengukuran volumetrik atau gravimetrik langsung sering lebih akurat dibandingkan *rotameter* murah bila rentang waktu tampung cukup panjang ($\ge 30\,\text{s}$). Rujukan inti: [S1] (Bab 8), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Massa air tertampung $\Delta m$ (kg), durasi tampung $\Delta t$ (s).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{m} = \frac{\Delta m}{\Delta t}$ dan $V_0 = \frac{\dot{m}}{\rho A_0}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Terkumpul $\Delta m = 12{,}0\,\text{kg}$ air dalam $\Delta t = 40{,}0\,\text{s}$ melewati nozel $d_0 = 8\,\text{mm}$ ($A_0 = 5{,}027\times 10^{-5}\,\text{m}^2$) → hasil: $\dot{m} = 0{,}30\,\text{kg/s}$ dan $V_0 = 5{,}97\,\text{m/s}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Suhu air dianggap $20^\circ\text{C}$ ($\rho = 998\,\text{kg/m}^3$, didekati $1000\,\text{kg/m}^3$).</p>
  <h4>Keterkaitan</h4>
  <p>Digunakan untuk menghitung gaya teoretis di Bab 15.C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengambil waktu tampung terlalu singkat ($3\text{–}5\,\text{s}$) sehingga galat refleks tangan menekan *stopwatch* sangat besar.</p>
  </details>

  <details>
  <summary><h3>C. Regresi Linier Gaya terhadap Fluks Momentum ($F$ vs $\dot{m}V$)</h3></summary>
  <p><strong>Catatan:</strong> Memplot lima sampai tujuh titik debit berbeda untuk memperoleh kemiringan garis lurus (*slope*).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membandingkan kemiringan eksperimental terhadap nilai teoretis ($1{,}0$ pelat datar, $2{,}0$ mangkuk $180^\circ$).</p>
  <h4>Poin bahasan</h4>
  <p>Plot linier $F_{\text{ukur}}$ pada sumbu vertikal terhadap $\dot{m}V$ pada sumbu horizontal langsung memperlihatkan apakah alat memiliki *offset* gesek atau kehilangan energi konsisten di seluruh rentang debit. Rujukan inti: [S2] (Bab 5), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kemiringan regresi $m_{\text{reg}} = \Delta F / \Delta(\dot{m}V)$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_{\text{ukur}} = m_{\text{reg}} (\dot{m}V) + c_0$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pengujian mangkuk setengah bola, lima titik data menghasilkan kemiringan regresi $m_{\text{reg}} = 1{,}86$ (teori ideal $2{,}00$) → hasil: koefisien pengurangan kecepatan rata-rata $k = 1{,}86 - 1 = 0{,}86$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengasumsikan efek gesekan sebanding di seluruh rentang kecepatan turbulen uji.</p>
  <h4>Keterkaitan</h4>
  <p>Menggunakan metode rasio dari Bab 12.E dalam format grafik eksperimen.</p>
  <h4>Kesalahan umum</h4>
  <p>Hanya mengambil satu titik pengukuran debit lalu menyimpulkan keakuratan teori.</p>
  </details>

  <details>
  <summary><h3>D. Perambatan Ketidakpastian pada Perhitungan $\rho A V^2$</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan mengapa ketidakpastian pengukuran diameter nozel $d_0$ berdampak paling besar pada hasil gaya teoretis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung ketidakpastian relatif gabungan dari kesalahan ukur debit dan diameter nozel.</p>
  <h4>Poin bahasan</h4>
  <p>Karena $F = \frac{4 \dot{m}^2}{\pi \rho d_0^2}$, ketidakpastian relatif $F$ mengandung dua kali ketidakpastian relatif $\dot{m}$ dan dua kali ketidakpastian relatif $d_0$. Rujukan inti: [S1] (Bab 1), [S2] (Bab 1).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakpastian relatif $u_{\dot{m}}/\dot{m}$ dan $u_d/d_0$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\frac{u_F}{F} = \sqrt{\left(2\frac{u_{\dot{m}}}{\dot{m}}\right)^2 + \left(2\frac{u_d}{d_0}\right)^2}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jika $u_{\dot{m}}/\dot{m} = 1{,}5\%$ dan $u_d/d_0 = 2{,}0\%$ → hasil: ketidakpastian gabungan gaya teoretis adalah $u_F/F = \sqrt{3^2 + 4^2} = 5{,}0\%$.</p>
  <h4>Batas Cakupan</h4>
  <p>Mengabaikan ketidakpastian kecil pada massa jenis air $\rho$.</p>
  <h4>Keterkaitan</h4>
  <p>Menjelaskan secara ilmiah mengapa selisih $4\text{–}6\%$ antara teori dan laboratorium adalah wajar.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengukur diameter dalam nozel dengan penggaris biasa alih-alih jangka sorong.</p>
  </details>

  <details>
  <summary><h3>E. Identifikasi Sumber Galat Sistematis di Lapangan</h3></summary>
  <p><strong>Catatan:</strong> Menelaah empat penyebab utama deviasi data selain ketidakpastian alat ukur.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat membedakan galat acak (*random error*) dari galat sistematis akibat fisika aliran nyata.</p>
  <h4>Poin bahasan</h4>
  <p>Empat sumber sistematis utama: (1) percikan balik tidak seragam, (2) gesekan permukaan pelat, (3) kehilangan kecepatan udara pada jarak terbang jauh, dan (4) koreksi momentum $\beta \gt 1$ bila aliran keluar nozel tidak seragam. Rujukan inti: [S1] (Bab 6), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Efek $\beta \gt 1$ (menaikkan gaya) vs efek gesekan $k \lt 1$ (menurunkan gaya).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Evaluasi bersih: apakah $F_{\text{ukur}}$ selalu di bawah teori ($k$ dominan) atau sedikit di atas teori ($\beta$ dominan)?</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada pelat datar uji, kadang $F_{\text{ukur}}$ terbaca $2\%$ *di atas* teori sederhana $\rho A V^2$ karena profil kecepatan laminar $\beta \approx 1{,}03\text{–}1{,}33$ di nozel berdiameter sangat sempit.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pengolahan data statistik lanjut di luar regresi linear.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup bagian eksperimen sebelum lokakarya soal Bab 16.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung menyalahkan kerusakan alat timbang ketika gaya terukur meleset sedikit di atas rumus ideal $\beta = 1$.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Lokakarya Latihan Hitungan Bertingkat</h2></summary>
<p><strong>Catatan:</strong> Bab ini berisi soal latihan terstruktur dari tingkat dasar hingga masalah gabungan lengkap dengan contoh penyelesaian dan latihan mandiri ber-kunci.</p>

  <details>
  <summary><h3>A. Level 1: Fluks Momentum dan Faktor Koreksi $\beta$</h3></summary>
  <p><strong>Catatan:</strong> Melatih penghitungan laju aliran massa, kecepatan rata-rata, dan fluks momentum laminar vs turbulen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menyelesaikan perhitungan fluks momentum pipa lurus tanpa salah konversi satuan.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan membandingkan nilai fluks momentum seragam ($\beta = 1$) terhadap aliran laminar parabolik penuh ($\beta = 4/3$). Rujukan inti: [S1] (Sec. 6-4), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Diameter $D$, debit $Q$, faktor koreksi $\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\dot{M} = \beta \rho Q V_{\text{avg}}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Oli ($\rho = 860\,\text{kg/m}^3$) mengalir laminar dalam pipa $D = 0{,}05\,\text{m}$ ($A = 1{,}963\times 10^{-3}\,\text{m}^2$) pada $Q = 0{,}002\,\text{m}^3/\text{s}$ → hasil: $V = 1{,}02\,\text{m/s}$, $\dot{M} = (4/3)(860)(0{,}002)(1{,}02) = 2{,}34\,\text{N}$. Latihan mandiri: ulangi untuk air ($\rho = 1000\,\text{kg/m}^3$) aliran turbulen ($\beta = 1{,}02$) pada $Q = 0{,}01\,\text{m}^3/\text{s}$ dan $A = 0{,}002\,\text{m}^2$ → kunci: $V = 5\,\text{m/s}$, $\dot{M} = 51{,}0\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Profil kecepatan diasumsikan simetris aksial penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 1.B dan Bab 2.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Melupakan faktor $\beta = 4/3$ ketika fluida sangat kental mengalir laminar.</p>
  </details>

  <details>
  <summary><h3>B. Level 2: Nozel Horizontal dan Reducer Tertutup</h3></summary>
  <p><strong>Catatan:</strong> Melatih penerapan gabungan kontinuitas, Bernoulli, dan momentum pada pipa menyempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung tekanan pangkal dan gaya tarik flens pada nozel maupun *reducer*.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan berangka nyata agar pembaca terampil membedakan kondisi $p_2 = 0$ (terbuka) dari $p_2 \gt 0$ (tertutup). Rujukan inti: [S1] (Sec. 6-4), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rasio luas $A_1/A_2$, tekanan gage $p_1, p_2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = p_1 A_1 - p_2 A_2 - \dot{m}(V_2 - V_1)$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nozel terbuka $A_1 = 0{,}008\,\text{m}^2$ ke $A_2 = 0{,}002\,\text{m}^2$, $Q = 0{,}02\,\text{m}^3/\text{s}$ → hasil: $V_1 = 2{,}5\,\text{m/s}$, $V_2 = 10\,\text{m/s}$, $p_1 = 46{,}88\,\text{kPa}$, gaya tarik flens $375 - 150 = 225\,\text{N}$. Latihan mandiri: jika saluran keluar dihubungkan ke pipa bertekanan $p_2 = 100\,\text{kPa}$ (sehingga $p_1 = 146{,}88\,\text{kPa}$), hitung $F_x$ → kunci: $1175 - 200 - 150 = 825\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Asumsi tidak ada rugi gesek internal pada nozel.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 3.D dan Bab 4.A–B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menyamakan $p_2$ dengan nol pada sambungan pipa *reducer* yang masih tertutup.</p>
  </details>

  <details>
  <summary><h3>C. Level 3: Belokan Pipa 2D dengan Sudut $60^\circ$</h3></summary>
  <p><strong>Catatan:</strong> Melatih proyeksi gaya tekanan dan vektor momentum pada belokan non-siku.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menghitung $F_x$, $F_y$, resultan $R$, dan sudut arah gaya jangkar.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan dua dimensi untuk mengasah ketelitian tanda trigonometri $\cos\theta$ dan $\sin\theta$. Rujukan inti: [S2] (Bab 5), [S4] (Sec. 3.4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Sudut belok $\theta = 60^\circ$, komponen $F_x, F_y$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$F_x = (pA + \dot{m}V)(1 - \cos\theta)$ dan $F_y = (pA + \dot{m}V)\sin\theta$ (bila $A_1=A_2, p_1=p_2$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Belokan $60^\circ$ seragam ($A = 0{,}01\,\text{m}^2, p = 150\,\text{kPa}, V = 4\,\text{m/s}, \dot{m}V = 160\,\text{N}$) → hasil: $pA + \dot{m}V = 1660\,\text{N}$, $F_x = 830\,\text{N}$, $F_y = 1438\,\text{N}$, resultan $R = 1660\,\text{N}$. Latihan mandiri: pada sudut berapakah resultan gaya belokan seragam sama persis dengan $pA + \dot{m}V$? → kunci: $\theta = 60^\circ$ (segitiga sama sisi!).</p>
  <h4>Batas Cakupan</h4>
  <p>Bidang belokan horizontal sehingga berat fluida diabaikan.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 5.B.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan $60^\circ$ untuk menghitung satu komponen dan $120^\circ$ untuk komponen lainnya.</p>
  </details>

  <details>
  <summary><h3>D. Level 4: Pelat Tunggal Bergerak vs Rangkaian Sudu</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan daya dan efisiensi hidrolik kedua konfigurasi pada jet yang identik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih rumus kecepatan relatif yang benar tanpa tertukar.</p>
  <h4>Poin bahasan</h4>
  <p>Latihan ini menguji pembedaan mendasar antara laju massa efektif $\rho A (V-U)$ dan laju massa penuh $\rho A V$. Rujukan inti: [S1] (Sec. 6-4), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kecepatan jet $V_j$, kecepatan sudu $U$, sudut $\beta$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Tunggal: $P = \rho A (V_j-U)^2(1 - k\cos\beta)U$; Rangkaian: $P = \rho A V_j (V_j-U)(1 - k\cos\beta)U$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet $\rho A = 2\,\text{kg/m}$, $V_j = 30\,\text{m/s}$, $U = 15\,\text{m/s}$, $\beta = 180^\circ, k = 1$ → hasil: rangkaian sudu menghasilkan $P = 2(30)(15)(2)(15) = 27{,}0\,\text{kW}$ ($100\%$ ideal), sedangkan satu pelat tunggal hanya menghasilkan $P = 2(15)^2(2)(15) = 13{,}5\,\text{kW}$ ($50\%$). Latihan mandiri: cari daya maksimum satu pelat tunggal saat $U = V_j/3 = 10\,\text{m/s}$ → kunci: $P = 2(20)^2(2)(10) = 16{,}0\,\text{kW}$ ($59{,}3\%$).</p>
  <h4>Batas Cakupan</h4>
  <p>Gesekan permukaan sudu diabaikan pada contoh ideal ($k = 1$).</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 7.B–D.</p>
  <h4>Kesalahan umum</h4>
  <p>Menggunakan kecepatan optimal $U = V_j/2$ untuk mengklaim efisiensi maksimum satu pelat tunggal.</p>
  </details>

  <details>
  <summary><h3>E. Level 5: Integrasi Nozel, Mangkuk Pelton, dan Dorong Roket</h3></summary>
  <p><strong>Catatan:</strong> Soal penutup yang menguji kecepatan gerak, daya, dan *thrust* dalam satu rangkaian konsep.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi hitungan nozel Pelton dan roket secara mandiri dengan akurat.</p>
  <h4>Poin bahasan</h4>
  <p>Dua soal sintesis untuk mengukur kesiapan pembaca beralih ke analisis mesin turbo dan sistem propulsi. Rujukan inti: [S1] (Bab 6, 14), [S3] (Bab 4, 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Parameter terpadu $H_{\text{eff}}, C_v, Q, \dot{m}_p, I_{sp}$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Gunakan urutan $V_1 \to U_{\text{opt}} \to P$ untuk Pelton dan $c_{\text{eff}} = I_{sp} g_0 \to F_T$ untuk roket.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Nozel Pelton kecil ($H_{\text{eff}} = 50\,\text{m}, C_v = 0{,}97, Q = 0{,}05\,\text{m}^3/\text{s}$) → hasil: $V_1 = 30{,}38\,\text{m/s}$, daya jet $23{,}08\,\text{kW}$. Latihan mandiri: mesin roket kecil memiliki $I_{sp} = 250\,\text{s}$ dan laju propelan $\dot{m}_p = 4\,\text{kg/s}$ dengan $p_e = p_a$; hitung gaya dorong $F_T$ → kunci: $F_T = 4 \times 250 \times 9{,}81 = 9810\,\text{N}$.</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup integrasi ruang bakar maupun desain poros generator.</p>
  <h4>Keterkaitan</h4>
  <p>Menguji penguasaan Bab 10.D dan Bab 13.B–C.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencampur satuan liter/detik ($50\,\text{L/s}$) langsung sebagai kg/s untuk fluida non-air.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Simulasi CFD dan Pemodelan Modern Gaya Aliran (Sekilas)</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengenalkan bagaimana insinyur modern memvalidasi perhitungan integral CV menggunakan simulasi numerik CFD tanpa masuk ke kode pemrograman solver.</p>

  <details>
  <summary><h3>A. Kapan Analisis Analitik CV Cukup dan Kapan Perlu CFD</h3></summary>
  <p><strong>Catatan:</strong> Memberikan panduan pengambilan keputusan antara hitungan tangan cepat dan simulasi komputer mahal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memilih metode analisis yang proporsional terhadap kompleksitas geometri dan tahap desain.</p>
  <h4>Poin bahasan</h4>
  <p>Untuk belokan pipa standar, nozel simetris, atau perkiraan awal Pelton, persamaan momentum integral sudah akurat dalam $2\text{–}5\%$. CFD baru diperlukan bila geometri sangat rumit, terjadi kavitasi, atau terdapat pemisahan aliran 3D kuat. Rujukan inti: [S1] (Bab 15), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Akurasi yang dibutuhkan, biaya waktu komputasi, kondisi batas 3D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Aturan keputusan: mulai dari analisis analitik CV untuk membatasi rentang desain, baru jalankan CFD untuk penyempurnaan detail.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Mendesain blok jangkar pipa lurus $90^\circ$ cukup selesai dalam $5\,\text{menit}$ memakai hitungan tangan (Bab 5.A), bukan menunggu berjam-jam simulasi CFD.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar metodologi; bukan tutorial perangkat lunak CFD tertentu.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi disiplin verifikasi Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung membuat *mesh* CFD jutaan sel tanpa terlebih dahulu menghitung gaya kasar analitik sebagai pembanding kewajaran.</p>
  </details>

  <details>
  <summary><h3>B. Cara Membaca Gaya Tekanan dan Gaya Viskos pada Laporan CFD</h3></summary>
  <p><strong>Catatan:</strong> Memahami pemisahan kontribusi gaya dinding (*wall pressure force* vs *wall shear force*) dalam keluaran solver.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menafsirkan tabel *force report* CFD dan membandingkannya dengan diagram benda bebas analitik.</p>
  <h4>Poin bahasan</h4>
  <p>Solver CFD mengintegrasikan tekanan lokal dan tegangan geser di setiap elemen permukaan batas padat ($\mathbf{F} = \int p\mathbf{n}\,dA + \int \boldsymbol{\tau}_w\,dA$). Pada belokan dan pelat tegak lurus, gaya tekanan mendominasi ($\gt 95\%$); pada pipa lurus panjang, gaya geser yang dominan. Rujukan inti: [S1] (Bab 15), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Gaya tekanan (*pressure force*), gaya viskos (*viscous/shear force*), total gaya dinding.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\mathbf{F}_{\text{CFD}} = \mathbf{F}_{p} + \mathbf{F}_{\tau}$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Laporan CFD pada belokan $90^\circ$ menunjukkan gaya tekanan $3150\,\text{N}$ dan gaya geser $35\,\text{N}$ → hasil: total $3185\,\text{N}$ (sangat selaras dengan hitungan analitik $3182\,\text{N}$ di Bab 5.A).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak mencakup pemilihan model turbulensi ($k$-$\varepsilon$ vs $k$-$\omega$ SST).</p>
  <h4>Keterkaitan</h4>
  <p>Mengaitkan kembali definisi gaya permukaan pada Bab 1.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Membandingkan gaya tekanan CFD saja terhadap gaya total tanpa memeriksa komponen viskos pada aliran fluida kental.</p>
  </details>

  <details>
  <summary><h3>C. Uji Kekekalan Massa dan Fluks Momentum di dalam Solver</h3></summary>
  <p><strong>Catatan:</strong> Memeriksa apakah simulasi telah konvergen secara fisik, bukan sekadar residual turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat memverifikasi kesalahan bersih neraca massa dan momentum antara inlet dan outlet simulasi.</p>
  <h4>Poin bahasan</h4>
  <p>Residual numerik yang rendah tidak selalu menjamin keseimbangan gaya fisik sudah tercapai. Mengecek selisih $\dot{m}_{\text{in}} - \dot{m}_{\text{out}}$ dan gaya dinding terhadap selisih fluks momentum inlet-outlet adalah uji kualitas wajib. Rujukan inti: [S1] (Bab 15), [S3] (Bab 4).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan neraca massa (*mass imbalance*), residu iterasi.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>$\varepsilon_m = \frac{|\dot{m}_{\text{in}} - \dot{m}_{\text{out}}|}{\dot{m}_{\text{in}}} \times 100\%$ (target $\lt 0{,}1\%$).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Bila laporan CFD mencatat $\dot{m}_{\text{in}} = 50{,}00\,\text{kg/s}$ dan $\dot{m}_{\text{out}} = 49{,}85\,\text{kg/s}$ → hasil: $\varepsilon_m = 0{,}3\%$ (simulasi belum cukup konvergen, iterasi harus dilanjutkan).</p>
  <h4>Batas Cakupan</h4>
  <p>Fokus pada interpretasi fisika, bukan pengaturan numerik skema diskretisasi.</p>
  <h4>Keterkaitan</h4>
  <p>Memperkuat kebiasaan verifikasi konsistensi dari Bab 14.D.</p>
  <h4>Kesalahan umum</h4>
  <p>Mempercayai gambar kontur warna kecepatan indah dari simulasi tanpa mengecek apakah neraca massa tertutup.</p>
  </details>

  <details>
  <summary><h3>D. Peran Model *Volume of Fluid* (VOF) pada Jet Bebas dan Mangkuk Pelton</h3></summary>
  <p><strong>Catatan:</strong> Mengenalkan konsep simulasi antarmuka dua fasa (air dan udara) secara konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menjelaskan mengapa analisis jet bebas Pelton membutuhkan model dua fasa VOF.</p>
  <h4>Poin bahasan</h4>
  <p>Air yang menyembur keluar dari nozel ke udara lalu membentur mangkuk Pelton membentuk permukaan bebas yang terus berubah. Model VOF melacak fraksi volume air ($\alpha_w = 1$) dan udara ($\alpha_w = 0$) di setiap sel ruang. Rujukan inti: [S1] (Bab 15), [S2] (Bab 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Fraksi volume fasa $\alpha_w \in [0, 1]$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Batas antarmuka air-udara diwakili kontur $\alpha_w = 0{,}5$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pada simulasi tumbukan jet air pada mangkuk bergerak, VOF memperlihatkan percikan balik air yang mengurangi efisiensi aktual sekitar $2\text{–}4\%$ dibanding rumus sederhana.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengenalan tingkat konsep tanpa persamaan transpor fraksi volume penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan bahasan interferensi jet buangan di Bab 12.B dan Bab 13.A.</p>
  <h4>Kesalahan umum</h4>
  <p>Mencoba menyimulasikan jet air terbuka di udara memakai model satu fasa penuh air.</p>
  </details>

  <details>
  <summary><h3>E. Visualisasi Garis Arus (*Streamlines*) dan Peta Tekanan untuk Diagnosa Desain</h3></summary>
  <p><strong>Catatan:</strong> Membaca titik stagnasi (tekanan maksimum) dan zona separasi (tekanan rendah) pada gambar distribusi aliran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali titik beban puncak pada permukaan pelat atau belokan pipa dari peta kontur tekanan.</p>
  <h4>Poin bahasan</h4>
  <p>Di tengah pelat tempat jet menumbuk tegak lurus, kecepatan turun menjadi nol dan tekanan statis memuncak ke $p_{\text{stag}} = \frac{1}{2}\rho V_j^2$. Memahami lokasi titik stagnasi membantu penebalan pelat lokal atau pelindung erosi. Rujukan inti: [S1] (Bab 5, 15), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan stagnasi $p_0 = p_s + \frac{1}{2}\rho V^2$.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk jet bebas ($p_s = 0$): $p_{\text{stag}} = \frac{1}{2}\rho V_j^2$.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Jet air $V_j = 30\,\text{m/s}$ mengenai pelat baja → hasil: tekanan puncak tepat di titik stagnasi mencapai $0{,}5(1000)(900) = 450\,\text{kPa}$ ($4{,}5\,\text{bar}$).</p>
  <h4>Batas Cakupan</h4>
  <p>Tidak memperhitungkan efek kompresibilitas udara pada kecepatan mendekati suara.</p>
  <h4>Keterkaitan</h4>
  <p>Menutup pembahasan alat bantu modern sebelum sintesis Bab 18.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengira tekanan merata konstan di seluruh luas pelat saat ditumbuk jet.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis Prinsip Momentum dan Peta Belajar Lanjutan</h2></summary>
<p><strong>Catatan:</strong> Bab penutup merangkum sepuluh kaidah inti analisis gaya aliran dan memetakan kelanjutan studi ke rumpun mesin turbo serta sistem termofluida lain.</p>

  <details>
  <summary><h3>A. Sepuluh Kaidah Emas Analisis Volume Kendali Momentum</h3></summary>
  <p><strong>Catatan:</strong> Mengemas intisari 17 bab ke dalam daftar aturan saku praktis siap pakai.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengulas cepat satu masalah gaya aliran dengan sepuluh prinsip verifikasi.</p>
  <h4>Poin bahasan</h4>
  <p>Intisari prinsip: (1) tetapkan sumbu koordinat dulu, (2) gambar CV dan FBD tegas, (3) gunakan tekanan gage konsisten, (4) balik tanda reaksi untuk beban struktur, (5) cek apakah $\beta \ne 1$, (6) cek berat fluida pipa besar, (7) cek $p_2$ pada saluran tertutup, (8) bedakan pelat tunggal vs rangkaian sudu, (9) verifikasi batas $2\dot{m}V$, (10) cek kondisi uji tekan statis. Rujukan inti: [S1] (Bab 6), [S2] (Bab 5), [S3] (Bab 4), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Skor kepatuhan 10/10 sebelum merilis hasil perhitungan beban.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Lakukan audit sepuluh langkah sebelum angka gaya dipakai dalam desain mekanis.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Meninjau hitungan belokan pipa $90^\circ$ yang tidak memiliki komponen $F_y$ → hasil: melanggar kaidah (1) dan (2) karena analisis masih 1D skalar.</p>
  <h4>Batas Cakupan</h4>
  <p>Ringkasan operasional lintas seluruh bab buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambungkan seluruh alur kerja dari Bab 1 hingga Bab 17.</p>
  <h4>Kesalahan umum</h4>
  <p>Menghafalkan puluhan rumus khusus per kasus tanpa memahami satu persamaan momentum induk RTT.</p>
  </details>

  <details>
  <summary><h3>B. Matriks Pemilihan Rumus Gaya Berdasarkan Tipe Aliran</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan peta ringkas hubungan antara tipe geometri (nozel, belokan, pelat, rotor, roket) dan persamaan kerjanya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat langsung memetakan persoalan baru ke rumus induk dan asumsi yang tepat.</p>
  <h4>Poin bahasan</h4>
  <p>Lima keluarga kasus utama: saluran lurus (aksial), belokan/tee (2D vektor), jet bebas diam/bergerak (kecepatan relatif), rotor/turbin (momen momentum), serta roket/kendaraan (non-inersial). Rujukan inti: [S1] (Bab 6), [S2] (Bab 5).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Geometri aliran, status tekanan keluar, status gerak CV.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Cocokkan kasus baru ke salah satu dari lima keluarga sebelum menghitung.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menentukan keluarga kasus untuk pompa sentrifugal sederhana → hasil: masuk keluarga rotor/momen momentum (Bab 11.A).</p>
  <h4>Batas Cakupan</h4>
  <p>Alat bantu seleksi cepat tanpa menggantikan pemeriksaan asumsi penuh.</p>
  <h4>Keterkaitan</h4>
  <p>Memudahkan pembaca meninjau kembali isi buku saat bekerja di lapangan.</p>
  <h4>Kesalahan umum</h4>
  <p>Memakai rumus jet bebas ($p_g = 0$) pada belokan pipa bertekanan tinggi ($p_g \gt 0$).</p>
  </details>

  <details>
  <summary><h3>C. Panduan Menilai Risiko Kegagalan Mekanis Akibat Beban Fluida</h3></summary>
  <p><strong>Catatan:</strong> Mengaitkan gaya hidrodinamis dengan mode kegagalan umum di pabrik: patah baut flens, pergeseran pondasi, dan getaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat mengenali tanda peringatan awal beban momentum berlebih pada instalasi pipa dan nozel.</p>
  <h4>Poin bahasan</h4>
  <p>Beban momentum statis yang salah hitung menyebabkan flens bocor atau pipa bergeser saat uji tekan; beban tak-tunak (*water hammer*) menyebabkan retakan tiba-tiba. Rujukan inti: [S1] (Bab 6), [S4] (Bab 3).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Beban statis desain, lonjakan uji hidrostatis ($1{,}5\times$), beban kejut penutupan cepat.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Sertakan faktor keamanan memadai dan periksa sambungan pada kondisi paling ekstrem (operasi vs uji tekan vs transien).</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Flens nozel yang hanya dirancang untuk $\dot{m}V_2 = 450\,\text{N}$ namun menerima gaya tarik tekan $p_1 A_1 = 1900\,\text{N}$ → hasil: berisiko patah baut pada pembukaan katup pertama.</p>
  <h4>Batas Cakupan</h4>
  <p>Pengantar keselamatan mekanis; analisis kelelahan dan tegangan baut detail ada di cabang Perancangan Mekanikal.</p>
  <h4>Keterkaitan</h4>
  <p>Menghubungkan teori buku ini ke keselamatan operasi industri.</p>
  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lonjakan tekanan pembukaan/penutupan katup cepat saat menentukan kekakuan penyangga.</p>
  </details>

  <details>
  <summary><h3>D. Peta Lanjutan ke Rumpun Turbin, Pompa, dan Kompresor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan urutan buku berikutnya setelah pembaca menguasai fondasi momentum aliran ini.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca dapat menentukan bacaan lanjutan untuk mendalami perancangan mesin turbo secara menyeluruh.</p>
  <h4>Poin bahasan</h4>
  <p>Setelah memahami gaya pada nozel, sudut defleksi, dan sketsa awal Pelton, langkah berikutnya adalah mempelajari kurva karakteristik pompa, kavitasi (NPSH), turbin reaksi (Francis/Kaplan), serta kesebangunan tak-berdimensi (*affinity laws*). Rujukan inti: [S1] (Bab 14), [S3] (Bab 10).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Rumpun Turbin, Pompa, dan Kompresor (cabang Konversi Energi dan Termofluida).</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Alur lanjut: Mekanika Fluida (Buku 05) $\to$ Aliran Pipa & Rugi Head $\to$ Turbin, Pompa, & Kompresor.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Pembaca yang sudah mahir menghitung gaya jet Pelton di Bab 13 siap melangkah ke perhitungan kecepatan spesifik ($N_s$) untuk memilih antara turbin Pelton, Francis, atau Kaplan.</p>
  <h4>Batas Cakupan</h4>
  <p>Pemetaan kurikulum seri buku Teknik Mesin.</p>
  <h4>Keterkaitan</h4>
  <p>Melengkapi orientasi cabang Konversi Energi dan Termofluida.</p>
  <h4>Kesalahan umum</h4>
  <p>Langsung mempelajari desain kompresor sentrifugal 3D sebelum menguasai segitiga kecepatan dan persamaan Euler dasar.</p>
  </details>

  <details>
  <summary><h3>E. Penegasan Akhir Batas Cakupan terhadap Propulsi Roket dan Aerodinamika</h3></summary>
  <p><strong>Catatan:</strong> Menutup buku dengan mengingatkan batas disiplin agar pembaca mencari literatur spesialis untuk topik lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4>
  <p>Pembaca mengetahui batas aman penggunaan rumus pengantar di buku ini pada rekayasa kedirgantaraan dan propulsi.</p>
  <h4>Poin bahasan</h4>
  <p>Konsep gaya dorong roket di Bab 10 hanya bersifat pengantar momentum inkompresibel/1D ideal. Analisis nozel de Laval supersonik, pembakaran propelan, polar sayap pesawat (*lift/drag*), dan kestabilan terbang memerlukan kajian aliran kompresibel dan aerodinamika khusus. Rujukan inti: [S1] (Bab 11–12), [S3] (Bab 9, 12).</p>
  <h4>Definisi &amp; notasi</h4>
  <p>Batas kecepatan rendah/pengantar 1D vs aliran kompresibel Mach tinggi dan aerodinamika 3D.</p>
  <h4>Rumus &amp; prosedur</h4>
  <p>Untuk aliran gas dengan angka Mach $M \gt 0{,}3$, wajib beralih ke persamaan aliran kompresibel.</p>
  <h4>Contoh &amp; latihan</h4>
  <p>Menilai sebuah nozel jet gas dengan $V = 600\,\text{m/s}$ ($M \approx 1{,}7$ di udara standar) → hasil: di luar asumsi inkompresibel buku ini dan wajib memakai teori nozel kompresibel.</p>
  <h4>Batas Cakupan</h4>
  <p>Penutup resmi batas cakupan buku.</p>
  <h4>Keterkaitan</h4>
  <p>Menyambung kembali secara utuh dengan Bab 1.F.</p>
  <h4>Kesalahan umum</h4>
  <p>Menerapkan rumus Bernoulli inkompresibel pada semburan gas roket supersonik.</p>
  </details>

</details>

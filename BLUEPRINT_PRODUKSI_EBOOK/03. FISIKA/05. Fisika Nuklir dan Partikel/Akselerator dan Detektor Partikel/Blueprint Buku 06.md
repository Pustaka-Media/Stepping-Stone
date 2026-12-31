<h1>Blueprint Buku 06: Akselerator Linear (Linac) dan Injeksi Synchrotron</h1>
<p><strong>Catatan:</strong> Cetak biru produksi buku teks tingkat sarjana lanjut dan pascasarjana awal mengenai fisika, arsitektur, dan operasi akselerator linear (linac) untuk elektron maupun ion, modulator RF dan klystron, dinamika berkas serta fokus, tahap injeksi proton ke synchrotron, serta studi kasus SLAC dan CERN Linac 4. TIDAK membahas RF superkonduktor lebih lanjut (dibahas di Buku 02 Fisika Nuklir dan Partikel).</p>
<h2>Daftar Bab Buku 06</h2>
<ol>
  <li>Bab 1: Fondasi Fisika Akselerator Linear (6 subbab)</li>
  <li>Bab 2: Sumber Partikel dan Transport Berkas Energi Rendah (LEBT) (5 subbab)</li>
  <li>Bab 3: Prinsip Stabilitas Fase dan Dinamika Longitudinal (5 subbab)</li>
  <li>Bab 4: Radio Frequency Quadrupole (RFQ) (5 subbab)</li>
  <li>Bab 5: Drift Tube Linac (DTL) Alvarez dan CCDTL (5 subbab)</li>
  <li>Bab 6: Linac Elektron: Struktur Gelombang Berjalan (Traveling Wave) (5 subbab)</li>
  <li>Bab 7: Fokus Transversal, Emittans, dan Ruang Fase (5 subbab)</li>
  <li>Bab 8: Sumber Daya RF: Klystron dan Penguat Daya Tinggi (5 subbab)</li>
  <li>Bab 9: Modulator Pulsa Tegangan Tinggi untuk Klystron (5 subbab)</li>
  <li>Bab 10: Sistem Vakum, Penyelarasan, dan Diagnostik Mekanis (5 subbab)</li>
  <li>Bab 11: Diagnostik Berkas (Beam Instrumentation) (5 subbab)</li>
  <li>Bab 12: Kendali RF Aras Rendah (LLRF) dan Stabilitas Operasi (5 subbab)</li>
  <li>Bab 13: Prinsip Injeksi Proton ke Synchrotron (5 subbab)</li>
  <li>Bab 14: Injeksi Charge-Exchange H$^-$ dan Pengecatan Ruang Fase (5 subbab)</li>
  <li>Bab 15: Komparasi Teknis Linac Elektron vs Ion dan Masalah Khusus (5 subbab)</li>
  <li>Bab 16: Studi Kasus I: Linac Elektron 3 km di SLAC (5 subbab)</li>
  <li>Bab 17: Studi Kasus II: CERN Linac 4 (Injektor H$^-$ 160 MeV) (5 subbab)</li>
  <li>Bab 18: Sintesis, Tren Masa Depan, dan Peta Seri Buku (5 subbab)</li>
</ol>
<h2>Daftar Pustaka Utama</h2>
<ul>
  <li><strong>[S1]</strong> Wilson, E. J. N. (2001). <em>An Introduction to Particle Accelerators</em>. Oxford University Press. ISBN 978-0-19-850829-8.</li>
  <li><strong>[S2]</strong> Grupen, C., &amp; Shwartz, B. (2023). <em>Particle Detectors</em> (2nd ed.). Cambridge University Press. ISBN 978-1-009-40153-1.</li>
</ul>
<details>
<summary><h2>Bab 1: Fondasi Fisika Akselerator Linear</h2></summary>
<p><strong>Catatan:</strong> Energi relativistik, gradien percepatan, dan perbandingan linac elektron vs ion.</p>
  <details>
  <summary><h3>A. Kinematika Relativistik Partikel Bermuatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung faktor Lorentz, momentum, dan kecepatan untuk elektron dan proton pada rentang energi linac.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Perbedaan massa diam ($m_e c^2=0,511$ MeV vs $m_p c^2=938,27$ MeV) menentukan mengapa elektron segera bergerak mendekati $c$ sedangkan proton berubah kecepatan sepanjang linac [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung faktor Lorentz, momentum, dan kecepatan untuk elektron dan proton pada rentang energi linac. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\gamma=1+E_k/(m_0 c^2)$; $\beta=v/c=\sqrt{1-1/\gamma^2}$; $p=mv=\gamma\beta m_0 c$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\beta$ dan $\gamma$ untuk elektron dan proton pada energi kinetik $E_k=10$ MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Elektron 10 MeV memiliki $\gamma=20,57$ dan $\beta=0,9988$. Proton 10 MeV memiliki $\gamma=1,0107$ dan $\beta=0,1448$. Latihan: hitung $\beta$ proton pada energi 160 MeV (energi keluar Linac 4); jawaban: $\gamma=1,1705$, $\beta=0,5198$.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas dinamika relativistik tumbukan collider.</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk desain panjang tabung hanyut Bab 3 dan 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap proton 10 MeV sudah bergerak pada kecepatan cahaya $c$.</p>
  </details>
  <details>
  <summary><h3>B. Gaya Lorentz dan Pengukuran Energi dalam Satuan eV</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan perolehan energi per sel dengan tegangan celah dan fase RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Energi diperoleh dari komponen listrik aksial: $\Delta W=q\int E_z(z,t)\,dz=qV_0 T\cos\phi_s$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghubungkan perolehan energi per sel dengan tegangan celah dan fase RF. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$V_0$: tegangan celah puncak; $T$: faktor waktu transit; $\phi_s$: fase sinkron.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi energi akhir setelah $N$ celah berfase sinkron sama [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika 50 celah masing-masing memiliki $V_0=0,4$ MV, $T=0,85$, dan $\phi_s=-20^\circ$ ($\cos\phi_s=0,94$), maka $\Delta W=50\times 0,4\times 0,85\times 0,94=15,98$ MeV. Latihan: berapa $\Delta W$ bila $\phi_s=0^\circ$ (puncak gelombang)?; jawaban: $17,0$ MeV.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan rugi energi radiasi sinkrotron karena lintasan lurus.</p>
  <h4>Keterkaitan</h4><p>Dipakai di seluruh bab rongga RF (Bab 2–7).</p>
  <h4>Kesalahan umum</h4><p>Mengira medan magnet statis dapat menambah energi kinetik partikel.</p>
  </details>
  <details>
  <summary><h3>C. Keterbatasan Akselerator Elektrostatik DC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas breakdown tegangan tinggi sebagai alasan lahirnya akselerator RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Akselerator DC (Van de Graaff, Cockcroft-Walton) dibatasi breakdown isolasi udara/SF$_6$ di sekitar 15–25 MV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan batas breakdown tegangan tinggi sebagai alasan lahirnya akselerator RF. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E_{max}$: kuat medan breakdown; $V_{DC}$: tegangan statis terminal.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan energi proton maksimum DC vs linac RF bertingkat menggunakan medan RF berdenyut [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mempercepat elektron hingga 50 GeV di SLAC dengan gradien DC 20 MV/m, tanpa RF diperlukan terminal 50 GV yang mustahil terisolasi. Latihan: berapa panjang linac bila gradien efektif rata-rata 17 MV/m untuk 50 GeV?; jawaban: $\approx 2941$ m ($\approx 3$ km).</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain generator HV DC laboratorium.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan motivasi transisi ke RF Bab 2.</p>
  <h4>Kesalahan umum</h4><p>Menganggap akselerator elektrostatik tidak lagi dipakai sebagai injektor awal.</p>
  </details>
  <details>
  <summary><h3>D. Klasifikasi Linac Elektron vs Linac Ion (Proton/Ion Berat)</h3></summary>
  <p><strong>Catatan:</strong> Memetakan perbedaan struktur percepatan untuk $\beta\approx 1$ dan $\beta\ll 1$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Linac elektron memakai struktur gelombang berjalan disk-loaded konstan ($v_p=c$), sedangkan linac ion memakai RFQ dan Alvarez DTL dengan panjang sel tumbuh mengikuti $\beta$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memetakan perbedaan struktur percepatan untuk $\beta\approx 1$ dan $\beta\ll 1$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{sel}=\beta\lambda_{RF}/2$ untuk mode $\pi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang sel Drift Tube Linac (DTL) untuk proton energi 5 MeV dan 50 MeV pada frekuensi 352 MHz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Panjang gelombang 352 MHz adalah $\lambda=85,2$ cm. Pada 5 MeV ($\beta=0,103$), $\beta\lambda/2=4,39$ cm; pada 50 MeV ($\beta=0,314$), $\beta\lambda/2=13,38$ cm. Latihan: berapa panjang sel pada $\beta=0,5$?; jawaban: $21,3$ cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas akselerator siklotron atau betatron.</p>
  <h4>Keterkaitan</h4><p>Peta struktur utama Bab 3–6.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan struktur $v_p=c$ langsung untuk proton 50 keV.</p>
  </details>
  <details>
  <summary><h3>E. Definisi Gradien Percepatan dan Panjang Efektif</h3></summary>
  <p><strong>Catatan:</strong> Membedakan gradien aksial puncak ($E_0$) dari gradien efektif ($E_0 T$).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gradien efektif memperhitungkan faktor waktu transit $T$ dan faktor pengisian ruang antar-rongga [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membedakan gradien aksial puncak ($E_0$) dari gradien efektif ($E_0 T$). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$G_{eff}=E_0 T$; satuan MV/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya total RF puncak dari impedansi shunt per satuan panjang $r_s=E_0^2/(dP/dz)$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika struktur S-band memiliki $r_s=50$ M$\Omega$/m dan target $G=20$ MV/m, daya rugi tembaga adalah $P'=G^2/r_s=(20\times 10^6)^2/(50\times 10^6)=8$ MW/m. Latihan: berapa daya total untuk bagian panjang 3 m?; jawaban: $24$ MW puncak.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada rongga tembaga konduksi normal (NCRFs).</p>
  <h4>Keterkaitan</h4><p>Penentu anggaran daya klystron di Bab 8–9.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan gradien 2x hanya membutuhkan daya RF 2x (seharusnya 4x).</p>
  </details>
  <details>
  <summary><h3>F. Peta Arsitektur Umum dari Sumber Partikel hingga Beam Dump</h3></summary>
  <p><strong>Catatan:</strong> Menyusun diagram blok fungsional linac injeksi lengkap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rangkaian terdiri atas sumber ion/elektron, LEBT, RFQ, DTL/CCL, MEBT, sistem RF/klystron, vakum, magnet fokus, diagnostik berkas, dan saluran transfer [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menyusun diagram blok fungsional linac injeksi lengkap. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>LEBT: Low Energy Beam Transport; MEBT: Medium Energy Beam Transport.</p>
  <h4>Rumus &amp; prosedur</h4><p>Telusuri kenaikan energi bertahap dari 45 keV hingga 160 MeV pada rantai khas injeksi proton [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada CERN Linac 4: sumber H$^-$ (45 keV) $\to$ RFQ (3 MeV) $\to$ DTL (50 MeV) $\to$ CCDTL (102 MeV) $\to$ PIMS (160 MeV). Latihan: berapa rasio peningkatan energi total dari sumber ke keluaran Linac 4?; jawaban: $160\,\text{MeV}/0,045\,\text{MeV}\approx 3556\times$.</p>
  <h4>Batas Cakupan</h4><p>Ikhtisar sistem; detail tiap subsistem ada di bab berikutnya.</p>
  <h4>Keterkaitan</h4><p>Pengantar menyeluruh seluruh buku.</p>
  <h4>Kesalahan umum</h4><p>Melupakan peran LEBT/MEBT dalam pencocokan emittans.</p>
  </details>
</details>
<details>
<summary><h2>Bab 2: Sumber Partikel dan Transport Berkas Energi Rendah (LEBT)</h2></summary>
<p><strong>Catatan:</strong> Generasi berkas elektron, proton, dan ion H$^-$ sebelum memasuki struktur RF.</p>
  <details>
  <summary><h3>A. Sumber Elektron: Termionik dan Fotokatoda RF</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan katoda termionik dan fotokatoda laser untuk pulsa elektron pendek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Katoda termionik memancarkan elektron via hukum Richardson-Dushman; fotokatoda laser menghasilkan bunch sub-ps beremittans rendah [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan katoda termionik dan fotokatoda laser untuk pulsa elektron pendek. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$J=AT^2 e^{-\Phi/(k_B T)}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung arus puncak dan muatan per bunch untuk linac elektron injektor [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika muatan per bunch $Q=1$ nC dan durasi pulsa $\tau=10$ ps, arus puncak $I_p=Q/\tau=100$ A. Latihan: berapa jumlah elektron dalam 1 nC?; jawaban: $10^{-9}/(1,602\times 10^{-19})=6,24\times 10^9$ elektron.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada sumber injektor linac.</p>
  <h4>Keterkaitan</h4><p>Awal rantai injeksi elektron Bab 16 (SLAC).</p>
  <h4>Kesalahan umum</h4><p>Mengira arus rata-rata sama dengan arus puncak pada mode berdenyut.</p>
  </details>
  <details>
  <summary><h3>B. Sumber Ion Proton dan Ion Negatif H$^-$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan keunggulan ion H$^-$ untuk injeksi charge-exchange ke synchrotron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Sumber plasma (Duoplasmatron, RF volume/surface) menghasilkan H$^+$ atau H$^-$, yang terakhir memungkinkan injeksi multi-turn di synchrotron [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan keunggulan ion H$^-$ untuk injeksi charge-exchange ke synchrotron. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>H$^- \to p + 2e^-$ lewat foil karbon pengelupas (stripping foil).</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan batas ruang fase injeksi proton langsung vs injeksi H$^-$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Linac 4 menghasilkan pulsa H$^-$ berarus 40 mA selama 400 $\mu$s pada energi sumber 45 keV sebelum dipercepat ke 160 MeV. Latihan: mengapa ion H$^-$ memerlukan vakum sangat bersih?; jawaban: elektron ekstra terikat lemah (0,75 eV) dan mudah terlepas oleh tumbukan gas sisa.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas sumber ion berat ECR untuk riset nuklir ekstrem.</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak Bab 13–14 (injeksi synchrotron).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan kestabilan ikatan ion H$^-$ dengan proton telanjang.</p>
  </details>
  <details>
  <summary><h3>C. Hukum Child-Langmuir dan Ekstraksi Berkas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung batas arus maksimum akibat tolakan muatan ruang di celah ekstraksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kerapatan arus maksimum ruang terbatas memenuhi $J=\frac{4}{9}\varepsilon_0\sqrt{\frac{2q}{m}}\frac{V^{3/2}}{d^2}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung batas arus maksimum akibat tolakan muatan ruang di celah ekstraksi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$V$: tegangan ekstraksi; $d$: jarak celah; $P_{perv}=I/V^{3/2}$: perveance.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi dampak memperbesar jarak celah $d$ dua kali lipat terhadap arus maksimum [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $V$ tetap 45 kV dan $d$ diperbesar $2\times$, arus maksimum turun menjadi $1/4$ nilai semula. Latihan: berapa kenaikan $V$ agar $J$ berlipat dua pada $d$ tetap?; jawaban: $2^{2/3}=1,59\times$ ($\approx 71,5$ kV).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi elektroda planar 1D.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan pelebaran emittans di LEBT.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek muatan ruang saat merancang ekstraksi arus tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Fokus Solenoid dan Chopper Pulsa Cepat pada LEBT</h3></summary>
  <p><strong>Catatan:</strong> Membentuk ukuran berkas dan memotong ekor pulsa sebelum masuk RFQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Solenoid magnetik memfokuskan ion simetris aksial, sedangkan chopper elektrostatik membelokkan partikel tak diinginkan ke dump [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membentuk ukuran berkas dan memotong ekor pulsa sebelum masuk RFQ. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$1/f=(qB_0/(2p))^2 L$ untuk fokus solenoid tipis.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jarak fokus solenoid tipis untuk berkas proton energi rendah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Solenoid berpanjang $L=0,2$ m, medan $B_0=0,5$ T pada proton 45 keV ($p\approx 9,19$ MeV/c) memberikan fokus kuat di rentang puluhan cm. Latihan: mengapa energi ion rendah lebih mudah difokuskan solenoid dibanding energi GeV?; jawaban: kekakuan magnetik $B\rho=p/q$ jauh lebih kecil.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas chopper RF kecepatan cahaya.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pencocokan ke RFQ (Bab 3).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan berkas tanpa menguji keselarasan sumbu terhadap aperture RFQ.</p>
  </details>
  <details>
  <summary><h3>E. Mitigasi Muatan Ruang di LEBT dengan Gas Kompensasi</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana elektron sekunder dari gas sisa menetralkan tolakan berkas ion.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ionisasi gas sisa ($\sim 10^{-5}$ mbar) membentuk plasma dingin di jalur LEBT yang menurunkan gaya defokus muatan ruang [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami bagaimana elektron sekunder dari gas sisa menetralkan tolakan berkas ion. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$f_{neut}$: fraksi netralisasi muatan ruang ($0\text{--}1$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan kompromi antara netralisasi muatan ruang dan kehilangan H$^-$ akibat stripping [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Waktu netralisasi pada tekanan $10^{-5}$ mbar biasanya beberapa puluh mikrodetik, sehingga ujung depan pulsa belum terkompensasi penuh. Latihan: apa efeknya terhadap parameter Twiss awal pulsa?; jawaban: ukuran berkas di ujung depan lebih besar dibanding bagian datar pulsa.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada LEBT ion berenergi keV.</p>
  <h4>Keterkaitan</h4><p>Menjelaskan mengapa pulsa RF chopper membuang ujung depan pulsa.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan vakum LEBT harus seketat ring penyimpanan $10^{-11}$ mbar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 3: Prinsip Stabilitas Fase dan Dinamika Longitudinal</h2></summary>
<p><strong>Catatan:</strong> Kestabilan fase sinkron, frekuensi sinkrotron, dan faktor waktu transit.</p>
  <details>
  <summary><h3>A. Faktor Waktu Transit ($T$) dalam Celah Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pengurangan perolehan energi karena medan RF berubah selama partikel melintas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk medan seragam di celah panjang $g$, $T=\frac{\sin(\pi g/\beta\lambda)}{\pi g/\beta\lambda}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung pengurangan perolehan energi karena medan RF berubah selama partikel melintas. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$g$: lebar celah; $\beta\lambda$: panjang periode gelombang.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $T$ untuk rasio $g/(\beta\lambda)=0,25$ dan $0,50$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $g/(\beta\lambda)=0,25$, argumen sinus adalah $\pi/4=0,7854$, sehingga $T=0,7071/0,7854=0,900$. Untuk $g/(\beta\lambda)=0,50$, $T=2/\pi=0,637$. Latihan: apa yang terjadi pada $T$ bila $g\to 0$?; jawaban: $T\to 1$.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi medan celah persegi tanpa efek lubang aperture.</p>
  <h4>Keterkaitan</h4><p>Muncul di semua perhitungan DTL/CCL.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan $T$ sehingga memprediksi energi keluar terlalu tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Prinsip Stabilitas Fase (Phase Stability) pada Linac</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa partikel harus dipercepat pada lereng naik gelombang RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk linac ($\gamma$ non-relativistik), partikel terlambat mendapat medan lebih besar agar mengejar partikel sinkron; syarat stabil adalah $-\pi/2 < \phi_s < 0$ (konvensi kosinus) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membuktikan mengapa partikel harus dipercepat pada lereng naik gelombang RF. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\phi=\phi-\phi_s$; $\Delta W=W-W_s$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan wilayah stabil fase pada linac ion vs synchrotron di atas energi transisi [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\phi_s=-30^\circ$ ($\cos(-30^\circ)=0,866$), partikel sedikit terlambat ($\phi=-20^\circ$) mendapat energi lebih tinggi ($\cos(-20^\circ)=0,940$) dan mempercepat lajunya untuk kembali ke fase sinkron. Latihan: mengapa stabilitas fase tidak bekerja pada $\phi_s=0^\circ$?; jawaban: tidak ada gradien medan pemulih (bucket area nol).</p>
  <h4>Batas Cakupan</h4><p>Konvensi fase kosinus dipakai konsisten di seluruh buku.</p>
  <h4>Keterkaitan</h4><p>Dasar RF bucket pada subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memilih $\phi_s=+30^\circ$ pada linac proton hingga berkas terurai.</p>
  </details>
  <details>
  <summary><h3>C. Bucket RF Separatrix dan Lebar Fase Stabil</h3></summary>
  <p><strong>Catatan:</strong> Menentukan rentang fase maksimum partikel yang masih tertangkap selama percepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rentang fase separatrix kira-kira $3|\phi_s|$ (mulai dari $\phi_s$ hingga $-2\phi_s$) untuk Hamiltonian non-linier klasik [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menentukan rentang fase maksimum partikel yang masih tertangkap selama percepatan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\psi_{max}\approx 3|\phi_s|$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rentang fase stabil bila $\phi_s=-30^\circ$ dan $\phi_s=-20^\circ$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $\phi_s=-30^\circ$, partikel tertangkap berada sekitar $-60^\circ$ hingga $+30^\circ$ (total lebar $90^\circ$). Untuk $\phi_s=-20^\circ$, lebar turun ke $60^\circ$. Latihan: apa kompromi memilih $|\phi_s|$ kecil?; jawaban: percepatan lebih efisien ($\cos\phi_s$ besar) tetapi penerimaan fase menyempit.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi adiabatik tanpa efek muatan ruang kuat.</p>
  <h4>Keterkaitan</h4><p>Penting dalam perancangan DTL dan RFQ.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh $360^\circ$ siklus RF dapat mempercepat berkas ion.</p>
  </details>
  <details>
  <summary><h3>D. Efek Defokus RF Transversal (Teorema Earnshaw)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan hubungan kopling antara fokus longitudinal dan defokus transversal oleh medan RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada saat medan RF memberikan fokus longitudinal ($\phi_s<0$), komponen medan radial celah selalu memberi defokus transversal [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membuktikan hubungan kopling antara fokus longitudinal dan defokus transversal oleh medan RF. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta p_r \propto -r \sin\phi_s$ (untuk $\phi_s<0$, $-\sin\phi_s>0$ = defokus).</p>
  <h4>Rumus &amp; prosedur</h4><p>Gunakan hasil ini untuk menjelaskan kewajiban memasang quadrupole di setiap drift tube DTL [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\phi_s=-30^\circ$, gaya fokus longitudinal meningkat tetapi gaya defokus radial juga naik sebanding $\sin(30^\circ)=0,5$. Latihan: mengapa efek defokus RF melemah drastis pada linac elektron $\beta\to 1$?; jawaban: gaya listrik radial dan gaya magnetik azimutal saling meniadakan sebanding $1/\gamma^2$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada celah simetris silinder tanpa fokus eksternal.</p>
  <h4>Keterkaitan</h4><p>Motivasi langsung fokus quadrupole Bab 5 dan 7.</p>
  <h4>Kesalahan umum</h4><p>Merancang linac proton energi rendah tanpa elemen fokus transversal.</p>
  </details>
  <details>
  <summary><h3>E. Osilasi Sinkrotron dan Redaman Adiabatik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung frekuensi osilasi fase kecil dan penyempitan lebar fase seiring kenaikan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Amplitudo osilasi fase teredam sebagai $(\beta\gamma)^{-3/4}$ seiring percepatan adiabatik [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung frekuensi osilasi fase kecil dan penyempitan lebar fase seiring kenaikan energi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\omega_s^2 = -\frac{2\pi q E_0 T \sin\phi_s}{m_0 c^2 \beta^3 \gamma^3 \lambda}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi perubahan relatif $\omega_s$ saat energi proton naik dari 5 MeV ke 50 MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Saat $\beta$ naik dari 0,103 ke 0,314 ($\approx 3\times$), faktor $\beta^{-3/2}$ menurunkan $\omega_s$ sekitar $5,2\times$ (bila $E_0 T$ tetap). Latihan: apa yang terjadi pada panjang bunch fisik saat $\beta$ naik dan $\Delta\phi$ teredam?; jawaban: panjang fase menyempit sehingga bunch memadat.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi gerak harmonik kecil di sekitar titik sinkron.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi sinkronisasi linac ke synchrotron.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan redaman adiabatik dalam estimasi sebaran energi keluar.</p>
  </details>
</details>
<details>
<summary><h2>Bab 4: Radio Frequency Quadrupole (RFQ)</h2></summary>
<p><strong>Catatan:</strong> Penggabungan bunching, fokus transversal, dan percepatan awal ion dari 50 keV ke 3 MeV.</p>
  <details>
  <summary><h3>A. Arsitektur Empat Vane/Rod dan Mode TE$_{210}$</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana empat elektroda termodulasi membentuk medan quadrupole RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>RFQ menciptakan fokus transversal kontinu (electric strong focusing) sekaligus komponen percepatan aksial lewat modulasi sinusoidal ujung elektroda [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami bagaimana empat elektroda termodulasi membentuk medan quadrupole RF. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$m$: parameter modulasi ($1\le m\le 2$); $a$: jari-jari aperture minimum.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hubungkan parameter modulasi $m$ dengan kuat komponen medan percepatan aksial [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bagian awal (radial matcher) $m=1,0$ sehingga tidak ada percepatan aksial; di bagian akselerasi $m$ dinaikkan hingga $\sim 2,0$ agar efisien. Latihan: mengapa RFQ menggantikan Cockcroft-Walton tegangan tinggi di fasilitas modern?; jawaban: lebih kompak, tahan breakdown, dan mampu menangkap hampir 95% berkas DC.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur pemesinan CNC presisi mikron.</p>
  <h4>Keterkaitan</h4><p>Tahap pertama linac proton modern (Linac 4, Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengira RFQ memakai medan magnet untuk memfokuskan berkas.</p>
  </details>
  <details>
  <summary><h3>B. Empat Zona Fungsional RFQ: RM, SH, GB, ACC</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan tugas Radial Matcher, Shaper, Gentle Buncher, dan Accelerator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>RM mencocokkan berkas DC, SH mulai membentuk bunch, GB mengompresi fase secara adiabatik ($\phi_s: -90^\circ\to -30^\circ$), dan ACC mempercepat penuh [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan tugas Radial Matcher, Shaper, Gentle Buncher, dan Accelerator. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi tangkapan tipikal RFQ: $>90\text{--}95\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Petakan evolusi $\phi_s$ dan faktor modulasi $m$ sepanjang 3 m RFQ 352 MHz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada Linac 4 RFQ (panjang 3 m, frekuensi 352,2 MHz), proton/H$^-$ masuk pada 45 keV dan keluar pada 3 MeV dengan efisiensi transmisi $\sim 95\%$. Latihan: mengapa bagian Gentle Buncher dirancang terpanjang?; jawaban: untuk mengompresi berkas DC tanpa membangkitkan pertumbuhan emittans.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada RFQ proton/H$^-$.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke Drift Tube Linac Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Memotong zona Gentle Buncher untuk memperpendek biaya sehingga transmisi jatuh.</p>
  </details>
  <details>
  <summary><h3>C. Batas Kilpatrick untuk Breakdown Permukaan RF</h3></summary>
  <p><strong>Catatan:</strong> Menentukan tegangan antar-vane maksimum aman agar tidak terjadi arcing vakum.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kriteria Kilpatrick empiris mengaitkan frekuensi RF $f$ (MHz) dengan medan permukaan maksimum $E_K$ (MV/m): $f=1,64 E_K^2 e^{-8,5/E_K}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menentukan tegangan antar-vane maksimum aman agar tidak terjadi arcing vakum. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor Kilpatrick (Bravery factor): $k_{KP}=E_{max}/E_K\approx 1,5\text{--}1,8$ pada pulsa pendek.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan medan aman permukaan pada 352 MHz vs 3 GHz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 352 MHz, $E_K\approx 18,4$ MV/m; operasi aman pulsa $k_{KP}=1,8$ memberi batas $33$ MV/m. Pada 3000 MHz, $E_K\approx 46,9$ MV/m. Latihan: mengapa frekuensi tinggi mengizinkan gradien listrik lebih tinggi?; jawaban: waktu tumbuh elektron emisi medan per setengah siklus lebih singkat.</p>
  <h4>Batas Cakupan</h4><p>Hukum empiris desain mekanik rongga RF.</p>
  <h4>Keterkaitan</h4><p>Dipakai ulang pada desain DTL dan SLAC.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan RFQ kontinu (CW) pada faktor Kilpatrick pulsa.</p>
  </details>
  <details>
  <summary><h3>D. Penyederhanaan Parameter Kuat Fokus ($B$) dan Efisiensi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung parameter fokus listrik $B$ dan syarat kestabilan gerak betatron di RFQ.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Parameter fokus $B=\frac{qV\lambda^2}{m_0 c^2 r_0^2}\kappa$ harus cukup besar untuk mengimbangi defokus RF ($\Delta$) dan muatan ruang [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung parameter fokus listrik $B$ dan syarat kestabilan gerak betatron di RFQ. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta$: parameter defokus RF; syarat stabilitas $\sigma_0<180^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi pengaruh tegangan antar-vane $V$ terhadap aperture $r_0$ dan kebutuhan daya RF [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk mencapai $B\approx 4\text{--}6$, pada frekuensi 352 MHz ($\lambda=0,85$ m) umumnya dibutuhkan tegangan antar-vane $V\approx 75\text{--}85$ kV. Latihan: jika arus berkas meningkat tajam, parameter mana yang paling perlu dijaga?; jawaban: kuat fokus $B$ terhadap tekanan muatan ruang.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada perancangan tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi desain DTL Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan $V$ tanpa memeriksa batas Kilpatrick di puncak modulasi.</p>
  </details>
  <details>
  <summary><h3>E. Penyesuaian Frekuensi (Tuning) dan Transmisi RFQ</h3></summary>
  <p><strong>Catatan:</strong> Memahami penempatan plunger tuner untuk meratakan distribusi tegangan di sepanjang vane.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Fluktuasi kecil geometri $\Delta a/a\sim 0,01$ menggeser medan kuadrupol sehingga digunakan batang tuner terukur di rongga [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami penempatan plunger tuner untuk meratakan distribusi tegangan di sepanjang vane. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas toleransi perakitan tipikal: $\pm 20\text{--}50\,\mu$m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa profil medan dengan metode bead-pull sebelum menginjeksikan berkas penuh [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kerataan medan (field flatness) melenceng $>5\%$ antara ujung masuk dan keluar RFQ, transmisi berkas berpotensi turun dan memicu kehilangan energi tinggi. Latihan: alat uji non-destruktif apa yang dipakai untuk memetakan medan aksial RF?; jawaban: pengujian bead-pull.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas algoritma kontrol autotuner FPGA.</p>
  <h4>Keterkaitan</h4><p>Transisi menuju Alvarez DTL (Bab 5).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan uji bead-pull setelah pengiriman/transportasi RFQ.</p>
  </details>
</details>
<details>
<summary><h2>Bab 5: Drift Tube Linac (DTL) Alvarez dan CCDTL</h2></summary>
<p><strong>Catatan:</strong> Percepatan proton energi menengah 3–100 MeV dengan rongga gelombang berdiri.</p>
  <details>
  <summary><h3>A. Prinsip Tabung Hanyut Alvarez pada Mode TM$_{010}$</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana partikel tersembunyi di dalam tabung selama setengah siklus RF deselerasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Seluruh tangki DTL beresonansi pada mode TM$_{010}$; partikel melintasi celah saat medan positif dan berada di dalam drift tube saat medan berbalik negatif [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan bagaimana partikel tersembunyi di dalam tabung selama setengah siklus RF deselerasi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$L_{sel}=\beta\lambda$ pada struktur $2\pi$ (Alvarez).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang total sel dan perbandingan drift tube untuk proton 3 MeV ($\beta=0,08$) vs 50 MeV ($\beta=0,314$) pada 352 MHz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 352 MHz ($\lambda=85,2$ cm): untuk 3 MeV, $L_{sel}=6,82$ cm; untuk 50 MeV, $L_{sel}=26,75$ cm. Latihan: berapa banyak energi per meter jika gradien efektif 3,0 MV/m?; jawaban: 3 MeV/m (total 50 MeV membutuhkan sekitar 16 m panjang aktif).</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur Alvarez $2\pi$ normal-conducting.</p>
  <h4>Keterkaitan</h4><p>Lanjutan langsung setelah RFQ (Bab 4).</p>
  <h4>Kesalahan umum</h4><p>Menyamakan mode $2\pi$ DTL dengan mode $\pi$ Wideroe.</p>
  </details>
  <details>
  <summary><h3>B. Quadrupole Permanen (PMQ) vs Elektromagnetik (EMQ) di Drift Tube</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penggunaan magnet permanen dan koil arus di dalam drift tube sempit.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada energi awal 3–15 MeV panjang drift tube terlalu pendek untuk EMQ sehingga digunakan PMQ (SmCo/NdFeB) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan penggunaan magnet permanen dan koil arus di dalam drift tube sempit. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien PMQ tipikal: 80–120 T/m dalam panjang 4–6 cm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang fokal lensa quadrupole tipis untuk proton 10 MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $B'=100$ T/m, $L=0,05$ m, dan proton 10 MeV ($B\rho=0,457$ T$\cdot$m), kekuatan lensa $k=B'L/(B\rho)=10,94$ m$^{-1}$ sehingga $f=9,14$ cm. Latihan: hitung $f$ untuk proton 50 MeV ($B\rho=1,03$ T$\cdot$m) dengan quadrupole sama; jawaban: $f=20,6$ cm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas manufaktur blok magnet permanen.</p>
  <h4>Keterkaitan</h4><p>Dasar kisi fokus FODO di subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memakai PMQ yang terlalu dekat dengan titik panas tanpa memperhatikan suhu Curie.</p>
  </details>
  <details>
  <summary><h3>C. Kisi Fokus FODO dan Diagram Kestabilan</h3></summary>
  <p><strong>Catatan:</strong> Merancang urutan magnet fokus-defokus bergantian untuk menjaga amplop berkas stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kisi FODO stabil bila jejak matriks transfer satu periode memenuhi $|\text{Tr}(M)|\le 2$, setara kemajuan fase $\mu_0<180^\circ$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merancang urutan magnet fokus-defokus bergantian untuk menjaga amplop berkas stabil. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Kemajuan fase ideal bebas resonansi envelope: $\mu_0\approx 60^\circ\text{--}90^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi syarat kestabilan kisi FODO menggunakan panjang sel $L_{cell}$ dan jarak fokus $f$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kisi FODO simetris tipis, $\sin(\mu_0/2)=L_{cell}/(4f)$. Jika $\mu_0=90^\circ$ ($\sin 45^\circ=0,707$), maka $f=L_{cell}/2,828$. Latihan: apa yang terjadi jika $f<L_{cell}/4$?; jawaban: kisi menjadi tidak stabil ($|\text{Tr}(M)|>2$).</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada pendekatan lensa tipis linier.</p>
  <h4>Keterkaitan</h4><p>Dipakai juga pada transfer ke synchrotron (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan kisi FODO pada $\mu_0\approx 175^\circ$ hingga rawan ketidakstabilan.</p>
  </details>
  <details>
  <summary><h3>D. Cell-Coupled DTL (CCDTL) untuk Rentang 50–100 MeV</h3></summary>
  <p><strong>Catatan:</strong> Memahami transisi ketika efisiensi shunt DTL Alvarez mulai turun.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>CCDTL memisahkan tangki pendek berisi 1–3 drift tube yang digandeng rongga kopling samping dan menempatkan quadrupole di luar tangki vakum [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami transisi ketika efisiensi shunt DTL Alvarez mulai turun. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Keuntungan utama: kemudahan penyelarasan quadrupole dan efisiensi shunt lebih tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kemudahan perawatan quadrupole eksternal CCDTL vs internal DTL [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada CERN Linac 4, CCDTL membawa berkas dari 50 MeV hingga 102 MeV memakai frekuensi tetap 352,2 MHz. Latihan: mengapa frekuensi tetap dipakai sepanjang DTL dan CCDTL Linac 4?; jawaban: untuk menjaga kesederhanaan sistem RF tanpa perlu melompat frekuensi.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas DTL superkonduktor.</p>
  <h4>Keterkaitan</h4><p>Bagian utama Linac 4 di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh linac proton selalu menggunakan satu tipe tangki dari awal sampai akhir.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Pendingin Air dan Stabilitas Termal DTL</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran frekuensi resonansi tangki akibat pemuaian termal daya RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tembaga memiliki koefisien muai linier $\alpha\approx 17\times 10^{-6}$/K; kenaikan suhu 1 K menggeser frekuensi 352 MHz sekitar $-6$ kHz [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung pergeseran frekuensi resonansi tangki akibat pemuaian termal daya RF. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta f/f \approx -\alpha\Delta T$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kapasitas aliran air pendingin untuk membuang rugi daya rata-rata 50 kW dengan kenaikan $\Delta T=5$ K [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $c_p=4186$ J/(kg$\cdot$K), laju aliran massa $\dot{m}=50.000/(4186\times 5)=2,39$ kg/s ($\approx 2,4$ L/s). Latihan: bila $Q_0=50.000$ ($BW=7$ kHz pada 352 MHz), berapa deviasi suhu maksimum agar tak keluar dari setengah lebar pita?; jawaban: sekitar $\pm 0,6$ K.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada batasan fisik pengoperasian RF normal.</p>
  <h4>Keterkaitan</h4><p>Relevan bagi pengoperasian stabil di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kontrol suhu air pendingin hingga frekuensi tangki melenceng dari klystron.</p>
  </details>
</details>
<details>
<summary><h2>Bab 6: Linac Elektron: Struktur Gelombang Berjalan (Traveling Wave)</h2></summary>
<p><strong>Catatan:</strong> Struktur disk-loaded S-band dan C-band untuk elektron $\beta\approx 1$.</p>
  <details>
  <summary><h3>A. Pandu Gelombang Silinder dan Kecepatan Fase ($v_p > c$)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pipa halus kosong tidak bisa mempercepat elektron terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dalam pandu gelombang halus TM$_{01}$, kecepatan fase $v_p=c/\sqrt{1-(f_c/f)^2} > c$, sehingga elektron selalu tertinggal fase RF [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan mengapa pipa halus kosong tidak bisa mempercepat elektron terus-menerus. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$f_c$: frekuensi cutoff; $v_g v_p = c^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $v_p$ dan $v_g$ bila $f/f_c=1,25$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $f_c/f=0,8$, $\sqrt{1-0,64}=0,6$, sehingga $v_p=1,67c$ dan $v_g=0,60c$. Latihan: apa yang terjadi saat $f$ tepat sama dengan $f_c$?; jawaban: $v_g=0$ dan $v_p\to\infty$ (gelombang berhenti).</p>
  <h4>Batas Cakupan</h4><p>Teori dasar pandu gelombang silinder ideal.</p>
  <h4>Keterkaitan</h4><p>Alasan pemasangan iris (disk) di subbab B.</p>
  <h4>Kesalahan umum</h4><p>Mengira elektron dapat dipercepat dalam pipa gelombang TM$_{01}$ polos.</p>
  </details>
  <details>
  <summary><h3>B. Struktur Disk-Loaded dan Perlambatan Gelombang hingga $v_p=c$</h3></summary>
  <p><strong>Catatan:</strong> Memahami fungsi sekat logam berlubang (iris) untuk menurunkan kecepatan fase ke $c$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penambahan iris periodik setiap jarak $d$ menciptakan mode periodik di mana $v_p=c$ pada mode $2\pi/3$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami fungsi sekat logam berlubang (iris) untuk menurunkan kecepatan fase ke $c$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Pada S-band $f=2856$ MHz ($\lambda=10,5$ cm), jarak antar-iris mode $2\pi/3$ adalah $d=\lambda/3=3,5$ cm.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan rasio panjang celah terhadap panjang gelombang untuk mode $\pi/2$, $2\pi/3$, dan $\pi$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mode $2\pi/3$ S-band ($\lambda=10,5$ cm), ada 3 rongga per panjang gelombang sehingga satu panjang gelombang mencakup $10,5$ cm; mode $2\pi/3$ memaksimalkan impedansi shunt terhadap rugi daya [S1]. Latihan: berapa jarak iris bila frekuensi naik ke X-band ($11,424$ GHz)?; jawaban: $\lambda=2,625$ cm, $d=0,875$ cm.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada struktur SLAC standar (tembaga konduksi normal).</p>
  <h4>Keterkaitan</h4><p>Fondasi studi kasus SLAC (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memakai ukuran iris terlalu besar tanpa memperhitungkan penurunan impedansi shunt.</p>
  </details>
  <details>
  <summary><h3>C. Impedansi Konstan vs Gradien Konstan</h3></summary>
  <p><strong>Catatan:</strong> Membedakan struktur berlubang seragam dengan struktur lubang mengecil sepanjang pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada gradien konstan, radius iris diperkecil bertahap agar $v_g$ turun dan medan aksial $E_z$ tetap seragam meski daya RF melemah oleh atenuasi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membedakan struktur berlubang seragam dengan struktur lubang mengecil sepanjang pipa. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\tau_{att}=\alpha L$: parameter atenuasi; efisiensi puncak pada $\tau\approx 0,57$ (SLAC).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio daya sisa di ujung pipa 3 m dengan $\tau_{att}=0,57$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Sisa daya terbuang ke load di ujung pipa adalah $e^{-2\tau}=e^{-1,14}=0,32$ (32%), artinya 68% daya RF hilang di dinding tembaga dan sebagian kecil diserap berkas. Latihan: ke mana daya RF sisa 32% itu dialirkan?; jawaban: diserap beban RF akhir (RF load) agar tidak memantul kembali ke klystron.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan gelombang berjalan tanpa resirkulasi daya.</p>
  <h4>Keterkaitan</h4><p>Berlaku langsung pada SLAC 3-km linac.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ujung pipa terbuka tanpa RF load hingga refleksi merusak klystron.</p>
  </details>
  <details>
  <summary><h3>D. Waktu Pengisian (Filling Time) dan Panjang Pulsa RF</h3></summary>
  <p><strong>Catatan:</strong> Menghitung waktu yang diperlukan energi RF merambat dari coupler masuk ke ujung pipa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Waktu pengisian $t_F=\int_0^L \frac{dz}{v_g(z)}$; pulsa RF harus lebih panjang dari $t_F$ sebelum berkas diinjeksikan [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung waktu yang diperlukan energi RF merambat dari coupler masuk ke ujung pipa. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Untuk SLAC 3 m: $t_F\approx 0,83\,\mu$s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $t_F$ untuk struktur impedansi konstan 3 m dengan $v_g=0,012c$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $v_g=3,6\times 10^6$ m/s, $t_F=3/(3,6\times 10^6)=0,833\,\mu$s. Latihan: jika pulsa RF hanya 0,5 $\mu$s, apa akibatnya?; jawaban: struktur tidak pernah terisi penuh sehingga energi berkas berkurang drastis.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kompresi pulsa SLED (dijelaskan singkat di Bab 16).</p>
  <h4>Keterkaitan</h4><p>Menentukan spesifikasi modulator klystron Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Menginjeksikan berkas tepat saat pulsa RF baru mulai menyala.</p>
  </details>
  <details>
  <summary><h3>E. Beam Loading dan Kompensasi Energi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penurunan gradien akibat energi RF yang diserap berkas elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Berkas elektron menyerap energi dari gelombang RF sehingga tegangan aksial efektif turun: $\Delta V_{bl}=-I_b R_{eff}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung penurunan gradien akibat energi RF yang diserap berkas elektron. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\eta_b=P_{beam}/P_{RF}$: efisiensi transfer daya ke berkas.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi berapa persen efisiensi transfer daya pada arus pulsa elektron sedang [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika daya RF masuk 20 MW dan berkas arus 0,1 A dipercepat sebesar 40 MeV di satu bagian, $P_{beam}=4$ MW sehingga $\eta_b=20\%$. Latihan: mengapa injeksi sedikit awal (staggered trigger) dipakai pada pulsa panjang?; jawaban: mengompensasi drop tegangan transien akibat beam loading agar sebaran energi menyempit.</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linier orde pertama.</p>
  <h4>Keterkaitan</h4><p>Krusial untuk kestabilan energi linac SLAC.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan beam loading saat menaikkan arus berkas dari 10 mA menjadi 200 mA.</p>
  </details>
</details>
<details>
<summary><h2>Bab 7: Fokus Transversal, Emittans, dan Ruang Fase</h2></summary>
<p><strong>Catatan:</strong> Representasi berkas secara statistik menggunakan matriks Twiss dan emittans.</p>
  <details>
  <summary><h3>A. Ruang Fase $(x, x')$ dan Teorema Liouville</h3></summary>
  <p><strong>Catatan:</strong> Memahami mengapa luas elips ruang fase konstan di bawah gaya konservatif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jika tidak ada percepatan atau hamburan, luas elips ruang fase ($\pi\varepsilon$) tetap konstan sepanjang jalur magnet [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami mengapa luas elips ruang fase konstan di bawah gaya konservatif. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$x'=dx/ds$; $\varepsilon$: emittans geometris (mm$\cdot$mrad).</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan perbedaan ukuran berkas $\sigma_x$ di titik fokus vs di tengah magnet [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada titik pinggang (waist) dengan $\varepsilon=2$ mm$\cdot$mrad dan $\sigma_x=1$ mm, divergensi sudut $\sigma_{x'}=2$ mrad; bila berkas difokuskan ke $\sigma_x=0,2$ mm, $\sigma_{x'}$ naik ke 10 mrad. Latihan: berapa hasil kali $\sigma_x\sigma_{x'}$ di kedua titik?; jawaban: tetap $2$ mm$\cdot$mrad.</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi gerak linier uncoupled ($x$ dan $y$ terpisah).</p>
  <h4>Keterkaitan</h4><p>Bahasa standar pencocokan ke synchrotron (Bab 13).</p>
  <h4>Kesalahan umum</h4><p>Mengira memfokuskan berkas memperkecil emittansnya.</p>
  </details>
  <details>
  <summary><h3>B. Emittans Ternormalisasi ($\varepsilon_n$) Selama Percepatan</h3></summary>
  <p><strong>Catatan:</strong> Menghitung penyempitan emittans geometris seiring naiknya momentum partikel.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Teorema Liouville berlaku pada $(x, p_x)$, sehingga $\varepsilon_n=\beta\gamma\varepsilon$ tetap konstan selama percepatan adiabatik ideal [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung penyempitan emittans geometris seiring naiknya momentum partikel. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\varepsilon_n=\beta\gamma\varepsilon$ (mm$\cdot$mrad atau $\mu$m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung emittans geometris proton keluar Linac 4 (160 MeV) jika $\varepsilon_n=0,4\,\mu$m [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 160 MeV, $\beta\gamma=0,5198\times 1,1705=0,6084$, sehingga $\varepsilon=0,4/0,6084=0,657\,\mu$m. Latihan: berapa $\varepsilon$ bila proton tersebut dipercepat hingga 1,4 GeV di Booster ($\beta\gamma=2,28$)?; jawaban: $0,175\,\mu$m.</p>
  <h4>Batas Cakupan</h4><p>Mengabaikan pertumbuhan emittans akibat muatan ruang atau ketidakcocokan.</p>
  <h4>Keterkaitan</h4><p>Metrik utama kualitas berkas di Bab 13 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan emittans geometris pada dua energi berbeda tanpa normalisasi.</p>
  </details>
  <details>
  <summary><h3>C. Parameter Twiss ($\alpha, \beta, \gamma$) dan Fungsi Beta</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ukuran berkas $\sigma_x=\sqrt{\beta_x\varepsilon_x}$ sepanjang garis transfer.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Elips ruang fase didefinisikan oleh $\gamma x^2+2\alpha xx'+\beta x'^2=\varepsilon$ dengan syarat $\beta\gamma-\alpha^2=1$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung ukuran berkas $\sigma_x=\sqrt{\beta_x\varepsilon_x}$ sepanjang garis transfer. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\beta(s)$: fungsi beta (m); $\alpha=-\frac{1}{2}d\beta/ds$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung ukuran berkas rms dan divergensi rms pada titik simetri ($\alpha=0$) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika $\beta_x=10$ m dan $\varepsilon_x=0,5$ mm$\cdot$mrad ($5\times 10^{-7}$ m$\cdot$rad), maka $\sigma_x=\sqrt{5\times 10^{-6}}=2,24$ mm. Latihan: berapa $\gamma_x$ jika $\alpha_x=0$ dan $\beta_x=10$ m?; jawaban: $0,1$ m$^{-1}$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada gerak transversal satu bidang.</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk matching di MEBT dan ring injeksi.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan parameter Twiss $\beta$ dengan kecepatan relativistik $\beta=v/c$.</p>
  </details>
  <details>
  <summary><h3>D. Mekanisme Pertumbuhan Emittans dan Halo Berkas</h3></summary>
  <p><strong>Catatan:</strong> Mengenali sumber kerusakan kualitas berkas: mismatch, gaya non-linier, dan muatan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ketidakcocokan (mismatch) antara parameter Twiss keluaran linac dan penerimaan bagian berikutnya memicu filamentasi serta halo partikel [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengenali sumber kerusakan kualitas berkas: mismatch, gaya non-linier, dan muatan ruang. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Faktor mismatch $M\ge 1$; ideal $M=1$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung efek ketidakcocokan ukuran berkas $2\times$ pada penerimaan rongga berikut [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Mismatch fungsi beta sebesar $2\times$ menghasilkan filamentasi ruang fase yang memperbesar emittans efektif hingga $\frac{1}{2}(2+1/2)=1,25\times$ (+25%). Latihan: bagaimana cara utama menghindari mismatch antar-bagian linac?; jawaban: memasang 4 quadrupole matching di MEBT.</p>
  <h4>Batas Cakupan</h4><p>Analisis kualitatif dan parametrik sederhana.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke diagnostik wire scanner Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan halo berkas yang dapat memicu aktivasi dinding pipa.</p>
  </details>
  <details>
  <summary><h3>E. Efek Dispersi Momentum ($D_x$) dan Kompensasi Achromatik</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pelebaran ukuran berkas di tikungan transfer akibat sebaran energi $\Delta p/p$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ukuran berkas total $\sigma_x=\sqrt{\beta_x\varepsilon_x+(D_x\cdot\delta)^2}$ dengan $\delta=\Delta p/p$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung pelebaran ukuran berkas di tikungan transfer akibat sebaran energi $\Delta p/p$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$D_x$: fungsi dispersi (m).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kontribusi sebaran energi 0,5% pada lokasi dispersi $D_x=1,5$ m [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kontribusi dispersi $D_x\delta=1,5\times 0,005=7,5$ mm; jika ukuran betatron 2 mm, ukuran total menjadi $\sqrt{4+56,25}=7,76$ mm. Latihan: mengapa bagian transfer panjang sering didesain akromatik ($D_x=D_x'=0$)?; jawaban: agar ukuran berkas tidak meledak akibat sebaran energi.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada saluran transfer bermagnet dipol.</p>
  <h4>Keterkaitan</h4><p>Penting untuk jalur injeksi synchrotron Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan suku dispersi saat mengukur emittans dekat magnet pembelok.</p>
  </details>
</details>
<details>
<summary><h2>Bab 8: Sumber Daya RF: Klystron dan Penguat Daya Tinggi</h2></summary>
<p><strong>Catatan:</strong> Prinsip penguatan gelombang mikro berdaya puluhan MW untuk linac.</p>
  <details>
  <summary><h3>A. Prinsip Modulasi Kecepatan pada Klystron</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan cara mengubah arus elektron DC berdaya tinggi menjadi sinyal RF berpulsa.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Sinyal RF input kecil memodulasi kecepatan elektron di rongga buncher; elektron cepat menyusul lambat di ruang hanyut sehingga membentuk gumpalan arus yang mentransfer energi ke rongga output [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan cara mengubah arus elektron DC berdaya tinggi menjadi sinyal RF berpulsa. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gain tipikal klystron: 40–55 dB; efisiensi: 40–65%.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya input RF yang diperlukan untuk menghasilkan 50 MW output bila gain 50 dB [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Gain 50 dB setara faktor $10^5$, sehingga daya input RF cukup $50\times 10^6/10^5=500$ W. Latihan: jika efisiensi klystron 50%, berapa daya listrik berkas DC yang harus dipasok?; jawaban: $100$ MW puncak.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada klystron multirongga linac.</p>
  <h4>Keterkaitan</h4><p>Dipakai di SLAC (Bab 16) dan Linac 4 (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengira klystron adalah sumber daya DC tanpa sinyal kendali RF rendah.</p>
  </details>
  <details>
  <summary><h3>B. Sirkuit Klystron: Katoda, Kolektor, dan Magnet Fokus Solenoid</h3></summary>
  <p><strong>Catatan:</strong> Memetakan subsistem utama klystron berdaya tinggi serta manajemen panasnya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Solenoid fokus menjaga berkas elektron rapat di pipa hanyut; sisa daya elektron yang tak terkonversi dibuang sebagai panas di kolektor berpendingin air [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memetakan subsistem utama klystron berdaya tinggi serta manajemen panasnya. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Daya disipasi kolektor: $(1-\eta_{kl})P_{beam}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya rata-rata yang dibuang di kolektor klystron pada duty factor rendah [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk klystron 50 MW puncak, efisiensi 50%, durasi pulsa 3,5 $\mu$s, dan rep-rate 120 Hz: duty factor $4,2\times 10^{-4}$; daya rata-rata berkas DC 42 kW dan panas kolektor rata-rata 21 kW. Latihan: mengapa jendela keramik RF di output klystron sangat sensitif?; jawaban: refleksi gelombang balik atau arcing vakum dapat memecahkannya.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas klystron multi-beam khusus efisiensi >70%.</p>
  <h4>Keterkaitan</h4><p>Terhubung langsung ke modulator Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan klystron tanpa aliran air pendingin kolektor penuh.</p>
  </details>
  <details>
  <summary><h3>C. Waveguide Sirkulator, Isolator, dan Dummy Load</h3></summary>
  <p><strong>Catatan:</strong> Melindungi klystron dari pantulan daya RF besar saat rongga baru mengisi atau terjadi arcing.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Sirkulator ferit mengarahkan gelombang pantul dari rongga menuju dummy load agar tidak merusak jendela klystron [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Melindungi klystron dari pantulan daya RF besar saat rongga baru mengisi atau terjadi arcing. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>VSWR: Voltage Standing Wave Ratio; ideal VSWR $\approx 1,0$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung koefisien refleksi daya dari nilai VSWR [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk $VSWR=1,5$, koefisien refleksi tegangan $|\Gamma|=(1,5-1)/(1,5+1)=0,2$, sehingga daya terpantul $|\Gamma|^2=4\%$. Latihan: jika daya maju 20 MW dan VSWR 1,5, berapa daya yang kembali menuju isolator?; jawaban: $0,8$ MW.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada distribusi daya RF berdenyut.</p>
  <h4>Keterkaitan</h4><p>Sistem proteksi standar Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menghapus isolator untuk menghemat biaya pada rongga ber-Q tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Jaringan Pembagi Daya dan Jendela Vakum Keramik</h3></summary>
  <p><strong>Catatan:</strong> Membagi keluaran satu klystron ke beberapa bagian linac dengan fase setimbang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Penggandeng hibrida 3 dB dan pemindah fase (phase shifter) memastikan amplitudo dan fase RF sama pada setiap rongga percepatan [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membagi keluaran satu klystron ke beberapa bagian linac dengan fase setimbang. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi sisipan tipikal waveguide: ~0,1 dB/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya yang sampai di struktur setelah kehilangan 0,5 dB pada jalur waveguide [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Faktor atenuasi $10^{-0,5/10}=0,891$ (kehilangan 10,9%). Dari 50 MW klystron, tersisa 44,6 MW di input linac. Latihan: bila rugi naik menjadi 1,0 dB, berapa daya sisa?; jawaban: $39,7$ MW.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas distribusi serat optik LLRF.</p>
  <h4>Keterkaitan</h4><p>Mendukung kalibrasi fase linac Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan waveguide panjang berbelok tajam tanpa mengisi gas SF$_6$ bertekanan.</p>
  </details>
  <details>
  <summary><h3>E. Alternatif Sumber RF: Tetrode, IOT, dan Solid-State Amplifier</h3></summary>
  <p><strong>Catatan:</strong> Memilih sumber daya RF yang paling sesuai dengan frekuensi dan daya rata-rata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada frekuensi $<400$ MHz, tetrode atau solid-state (SSPA) dapat menggantikan klystron; pada frekuensi GHz (>1 GHz) klystron mendominasi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memilih sumber daya RF yang paling sesuai dengan frekuensi dan daya rata-rata. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rentang frekuensi: tetrode ($<300$ MHz), klystron (300 MHz–35 GHz).</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi keunggulan modularitas SSPA (tidak mati total bila 1 modul rusak) dibanding klystron tunggal [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sistem SSPA 200 kW terdiri dari 200 modul 1 kW, kegagalan 2 modul hanya menurunkan daya 1% (masih bisa beroperasi). Latihan: mengapa klystron tetap wajib pada S-band 50 MW di SLAC?; jawaban: tidak ada transistor tunggal/kombinasi praktis untuk puncak puluhan MW pada 3 GHz.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan komparatif tingkat sistem.</p>
  <h4>Keterkaitan</h4><p>Melengkapi pilihan teknologi Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Memasang klystron raksasa untuk beban uji berdaya 100 W.</p>
  </details>
</details>
<details>
<summary><h2>Bab 9: Modulator Pulsa Tegangan Tinggi untuk Klystron</h2></summary>
<p><strong>Catatan:</strong> Konversi daya listrik AC jala-jala menjadi pulsa DC ratusan kV ultra-stabil.</p>
  <details>
  <summary><h3>A. Arsitektur Line-Type Modulator dan Pulse-Forming Network (PFN)</h3></summary>
  <p><strong>Catatan:</strong> Membentuk pulsa tegangan tinggi persegi berdurasi beberapa mikrodetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kapasitor dan induktor berjenjang (PFN) diisi saat jeda antar-pulsa lalu dilepas sekaligus lewat thyratron ke transformator pulsa [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membentuk pulsa tegangan tinggi persegi berdurasi beberapa mikrodetik. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Impedansi karakteristik $Z_0=\sqrt{L/C}$; lebar pulsa $\tau_p=2N\sqrt{LC}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah energi tersimpan per pulsa pada PFN untuk klystron 50 MW puncak [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Klystron 100 MW DC puncak dengan durasi pulsa 5 $\mu$s membutuhkan energi $E=P\cdot\tau_p=500$ J per pulsa. Latihan: pada laju pengulangan 120 Hz, berapa daya rata-rata yang harus dipasok catu pengisi?; jawaban: $500\times 120=60$ kW.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas desain detail inti ferit transformator pulsa.</p>
  <h4>Keterkaitan</h4><p>Pasangan langsung klystron Bab 8.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi pulsa 500 J aman disentuh meski listrik utama sudah dimatikan (wajib grounding stick!).</p>
  </details>
  <details>
  <summary><h3>B. Transformator Pulsa dan Pencocokan Impedansi</h3></summary>
  <p><strong>Catatan:</strong> Menaikkan tegangan PFN (20–40 kV) ke tegangan katoda klystron (250–350 kV).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Transformator pulsa rasio $n:1$ menaikkan tegangan $n\times$ dan menurunkan arus $n\times$; syarat pencocokan daya adalah $Z_{PFN}=Z_{klystron}/n^2$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menaikkan tegangan PFN (20–40 kV) ke tegangan katoda klystron (250–350 kV). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perveance klystron: $K=I/V^{3/2}$ sehingga $Z_{kl}=V/I=1/(K\sqrt{V})$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung rasio lilitan transformator pulsa untuk mencocokkan PFN 5 $\Omega$ ke klystron 1250 $\Omega$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rasio $n=\sqrt{1250/5}=\sqrt{250}=15,8$ (umumnya $15:1$ atau $16:1$). Latihan: jika tegangan sekunder target 320 kV, berapa tegangan primer PFN?; jawaban: $320/16=20$ kV (PFN diisi hingga 40 kV sebelum pelepasan).</p>
  <h4>Batas Cakupan</h4><p>Mengasumsikan transformator ideal tanpa induktansi bocor.</p>
  <h4>Keterkaitan</h4><p>Penentu kualitas ujung naik pulsa (rise time).</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan efek ketidakcocokan impedansi yang memicu pantulan tegangan berlebih.</p>
  </details>
  <details>
  <summary><h3>C. Persyaratan Kerataan Puncak Pulsa (Flat-Top Ripple)</h3></summary>
  <p><strong>Catatan:</strong> Membuktikan mengapa tegangan klystron harus datar $<0,1\text{--}0,5\%$ agar fase RF stabil.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kecepatan elektron di klystron bergantung pada $\sqrt{V}$; riak tegangan $\Delta V/V$ langsung menggeser fase RF keluaran [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membuktikan mengapa tegangan klystron harus datar $<0,1\text{--}0,5\%$ agar fase RF stabil. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta\phi_{RF}\approx -\frac{1}{2}\theta_0\frac{\Delta V}{V}$ dengan $\theta_0$ panjang fase drift tube.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung pergeseran fase RF bila tegangan katoda bergeser 1% pada klystron panjang fase 10 rad [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $\theta_0=10$ rad dan $\Delta V/V=0,01$, pergeseran fase $\Delta\phi\approx -0,05$ rad ($-2,9^\circ$). Latihan: berapa batas riak $\Delta V/V$ bila fase harus dijaga $<0,5^\circ$ ($0,0087$ rad)?; jawaban: $<0,17\%$.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada stabilitas pulsa klystron linac.</p>
  <h4>Keterkaitan</h4><p>Dampak langsung ke sebaran energi berkas (Bab 12).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan modulator beriak 2% untuk injeksi synchrotron beresolusi tinggi.</p>
  </details>
  <details>
  <summary><h3>D. Switch Daya Tinggi: Thyratron vs Switch Solid-State (IGBT)</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan umur pakai, jitter waktu, dan keandalan sakelar modulator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Thyratron gas hidrogen tahan arus puluhan kA tetapi memiliki umur terbatas dan jitter; modulator solid-state IGBT modern menawarkan jitter $<1$ ns dan keandalan tinggi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan umur pakai, jitter waktu, dan keandalan sakelar modulator. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Modulator solid-state beraliran panjang (hingga beberapa ratus $\mu$s) dipakai di Linac 4.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan durasi pulsa SLAC (3,5 $\mu$s) vs Linac 4 (400–600 $\mu$s) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk pulsa panjang 600 $\mu$s di Linac 4, PFN tradisional menjadi terlalu besar sehingga digunakan modulator solid-state/bouncer atau capacitor bank terkendali. Latihan: mengapa jitter kecil sangat penting saat menggabungkan beberapa klystron?; jawaban: agar waktu datang pulsa RF serentak dengan kedatangan berkas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas skema driver gate IGBT spesifik.</p>
  <h4>Keterkaitan</h4><p>Mendukung perbandingan Bab 16 dan 17.</p>
  <h4>Kesalahan umum</h4><p>Memakai PFN mikrodetik untuk pulsa milidetik.</p>
  </details>
  <details>
  <summary><h3>E. Sistem Crowbar dan Keselamatan Tegangan Tinggi Modulator</h3></summary>
  <p><strong>Catatan:</strong> Melindungi klystron dari lonjakan arus destruktif saat terjadi arcing internal.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Sirkuit crowbar mengalihkan energi tersimpan di kapasitor menuju grounding dalam $<1\text{--}2\,\mu$s saat arus lebih terdeteksi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Melindungi klystron dari lonjakan arus destruktif saat terjadi arcing internal. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas energi maksimum yang boleh dilepas ke arc klystron: $<10\text{--}20$ J.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi prosedur interlock pintu, grounding otomatis, dan verifikasi bebas muatan sebelum perawatan [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa crowbar, kapasitor 500 J akan melepaskan seluruh energinya ke busur listrik di dalam klystron dan melelehkan celah rongga. Latihan: sebutkan dua langkah pengamanan fisik sebelum membuka kabinet modulator; jawaban: matikan interlock/breaker dan tempelkan grounding stick ke semua kapasitor.</p>
  <h4>Batas Cakupan</h4><p>Kaidah keselamatan laboratorium tegangan tinggi.</p>
  <h4>Keterkaitan</h4><p>Prasyarat operasi rutin fasilitas linac.</p>
  <h4>Kesalahan umum</h4><p>Melewati interlock pintu kabinet modulator saat uji coba.</p>
  </details>
</details>
<details>
<summary><h2>Bab 10: Sistem Vakum, Penyelarasan, dan Diagnostik Mekanis</h2></summary>
<p><strong>Catatan:</strong> Menjaga jalur bebas hamburan gas serta presisi posisi sub-milimeter.</p>
  <details>
  <summary><h3>A. Kebutuhan Vakum Ultra-Tinggi (UHV) pada Linac</h3></summary>
  <p><strong>Catatan:</strong> Menghitung lintasan bebas rata-rata gas dan membatasi kehilangan berkas akibat hamburan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Linac elektron dan proton biasanya bekerja pada tekanan $10^{-7}$ hingga $10^{-9}$ mbar agar hamburan dan arcing RF minimal [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung lintasan bebas rata-rata gas dan membatasi kehilangan berkas akibat hamburan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\lambda_{mfp}\approx \frac{6,6\times 10^{-3}}{P\,(\text{mbar})}$ cm (N$_2$ pada 300 K).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung lintasan bebas rata-rata pada tekanan $10^{-7}$ mbar dan $10^{-9}$ mbar [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada $P=10^{-7}$ mbar, $\lambda_{mfp}\approx 660$ m; pada $P=10^{-9}$ mbar, $\lambda_{mfp}\approx 66$ km (jauh melebihi panjang linac 3 km). Latihan: mengapa ion H$^-$ membutuhkan tekanan lebih rendah lagi dibanding elektron?; jawaban: penampang lintang stripping elektron ekstra oleh gas sisa jauh lebih besar.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas vakum kriogenik superkonduktor.</p>
  <h4>Keterkaitan</h4><p>Mencegah kerusakan klystron/RFQ oleh arcing.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan ruang RF lembap sebelum evakuasi vakum.</p>
  </details>
  <details>
  <summary><h3>B. Pompa Ion, Turbo-Molekuler, dan Pengukuran Tekanan</h3></summary>
  <p><strong>Catatan:</strong> Memilih kombinasi pompa kasar dan UHV untuk ruang RF bebas minyak.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pompa kering (scroll) + turbo dipakai saat pump-down awal; pompa ion (sputter-ion) menjaga vakum bersih tanpa getaran selama operasi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memilih kombinasi pompa kasar dan UHV untuk ruang RF bebas minyak. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gauge: Pirani (kasar) dan Penning/Bayard-Alpert (UHV).</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan langkah pemanggangan (bake-out) untuk menghilangkan uap air dari dinding tembaga [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Laju desorpsi air dari dinding baja/tembaga turun satu orde besar setelah pemanggangan suhu $150\text{--}250\,^\circ$C selama 24 jam. Latihan: mengapa pompa minyak difusi dihindari pada struktur RF gradien tinggi?; jawaban: uap hidrokarbon mencemari permukaan tembaga dan memicu arcing.</p>
  <h4>Batas Cakupan</h4><p>Prinsip kerja ringkas untuk engineer akselerator.</p>
  <h4>Keterkaitan</h4><p>Mendukung operasi handal Bab 16–17.</p>
  <h4>Kesalahan umum</h4><p>Menyalakan pompa ion pada tekanan atmosfer.</p>
  </details>
  <details>
  <summary><h3>C. Penyelarasan (Alignment) Presisi Tinggi Laser Tracker</h3></summary>
  <p><strong>Catatan:</strong> Menempatkan quadrupole dan struktur RF segaris dengan toleransi $\sim 50\text{--}100\,\mu$m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Ketidakselarasan quadrupole menimbulkan tendangan dipol acak ($\Delta x' = k L \Delta x$) yang mendorong berkas menabrak dinding pipa [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menempatkan quadrupole dan struktur RF segaris dengan toleransi $\sim 50\text{--}100\,\mu$m. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Toleransi tipikal linac panjang: $<0,1$ mm antar-sel tetangga.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tendangan sudut akibat quadrupole $kL=10$ m$^{-1}$ yang melenceng $0,1$ mm [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pergeseran $\Delta x=10^{-4}$ m menghasilkan tendangan sudut $\Delta x'=10\times 10^{-4}=1$ mrad. Sepanjang 10 m drift bebas, berkas akan melenceng $10$ mm! Latihan: mengapa SLAC menggunakan sistem lensa Fresnel laser di pipa vakum paralel?; jawaban: untuk memantau kelurusan terowongan 3 km dari pergeseran tanah.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas prosedur survei geodesi detail.</p>
  <h4>Keterkaitan</h4><p>Langsung terkait orbit correction Bab 11.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengecekan ulang alignment setelah gempa kecil atau perawatan magnet.</p>
  </details>
  <details>
  <summary><h3>D. Perlindungan Mesin (Machine Protection System / MPS)</h3></summary>
  <p><strong>Catatan:</strong> Mendeteksi kehilangan berkas (beam loss) dalam mikrodetik untuk memutus pulsa sumber.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Jika berkas berenergi tinggi menabrak pipa, sensor BLM memicu MPS untuk mematikan injektor dalam hitungan mikrodetik sebelum logam meleleh [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mendeteksi kehilangan berkas (beam loss) dalam mikrodetik untuk memutus pulsa sumber. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Waktu reaksi MPS tipikal: $<10\,\mu$s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya panas bila 1% berkas proton 160 MeV berdaya rata-rata 50 kW hilang di satu titik [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kehilangan 1% menghasilkan 500 W panas kontinu pada area kecil yang memicu aktivasi radiasi tinggi dan pemanasan lokal. Latihan: komponen apa yang paling sering dipantau MPS selain BLM?; jawaban: arus balik RF/arcing, level vakum, dan aliran air pendingin magnet.</p>
  <h4>Batas Cakupan</h4><p>Konsep keselamatan perangkat keras.</p>
  <h4>Keterkaitan</h4><p>Syarat operasi fasilitas MW.</p>
  <h4>Kesalahan umum</h4><p>Mematikan interlock BLM agar eksperimen tidak sering trip.</p>
  </details>
  <details>
  <summary><h3>E. Proteksi Radiasi dan Perisai Terowongan Linac</h3></summary>
  <p><strong>Catatan:</strong> Merancang ketebalan beton/tanah untuk meredam neutron cepat dan bremsstrahlung.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tumbukan berkas elektron berenergi tinggi menghasilkan sinar-X bremsstrahlung dan fotoneutron; perisai beton bertingkat menjaga dosis di luar terowongan aman [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merancang ketebalan beton/tanah untuk meredam neutron cepat dan bremsstrahlung. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Attenuasi eksponensial $D=D_0 e^{-x/\lambda_{att}}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung tebal beton untuk meredam dosis sebesar faktor $10^4$ jika panjang atenuasi $\lambda_{att}=0,45$ m [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Diperlukan $x=0,45\times \ln(10^4)=0,45\times 9,21=4,14$ m beton. Latihan: mengapa berkas proton di atas beberapa ratus MeV membutuhkan perhatian ekstra terhadap neutron sekunder?; jawaban: neutron tidak bermuatan dan sangat menembus perisai tipis.</p>
  <h4>Batas Cakupan</h4><p>Kaidah umum proteksi fasilitas, bukan standar regulasi spesifik negara.</p>
  <h4>Keterkaitan</h4><p>Menutup aspek fasilitas fisik linac.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan celah kabel (maze/duct) sebagai jalur bocor radiasi.</p>
  </details>
</details>
<details>
<summary><h2>Bab 11: Diagnostik Berkas (Beam Instrumentation)</h2></summary>
<p><strong>Catatan:</strong> Mengukur posisi, arus, ukuran profil, energi, dan kehilangan berkas tanpa merusaknya.</p>
  <details>
  <summary><h3>A. Beam Position Monitor (BPM) Induktif</h3></summary>
  <p><strong>Catatan:</strong> Mengukur pusat massa berkas $(x, y)$ per pulsa dari sinyal induksi tombol atau stripline.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rasio selisih terhadap jumlah sinyal dua elektroda berlawanan sebanding dengan posisi berkas: $x\approx k\frac{V_R-V_L}{V_R+V_L}$ [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengukur pusat massa berkas $(x, y)$ per pulsa dari sinyal induksi tombol atau stripline. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Resolusi tipikal BPM modern: $<10\,\mu$m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung posisi berkas jika $V_R=1,20$ V, $V_L=0,80$ V, dan konstanta geometri $k=20$ mm [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Nilai $(1,20-0,80)/(1,20+0,80)=0,40/2,00=0,20$, sehingga $x=20\times 0,20=+4,0$ mm. Latihan: jika $V_R=V_L$, di mana posisi berkas?; jawaban: tepat di sumbu tengah ($x=0$).</p>
  <h4>Batas Cakupan</h4><p>Pendekatan linier dekat sumbu pipa.</p>
  <h4>Keterkaitan</h4><p>Dasar koreksi orbit di seluruh linac.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan kalibrasi offset elektronik antar-kanal BPM.</p>
  </details>
  <details>
  <summary><h3>B. Beam Current Transformer (BCT) dan Faraday Cup</h3></summary>
  <p><strong>Catatan:</strong> Mengukur arus pulsa secara non-destruktif (BCT) dan destruktif akurat (Faraday Cup).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>BCT bekerja seperti transformator di mana berkas menjadi lilitan primer; Faraday Cup menangkap seluruh muatan untuk kalibrasi absolut [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengukur arus pulsa secara non-destruktif (BCT) dan destruktif akurat (Faraday Cup). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi transmisi: $T=I_{out}/I_{in}\times 100\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Ukur kehilangan berkas di sepanjang Linac 4 menggunakan pasangan BCT [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika BCT masuk membaca $I_{in}=40,0$ mA dan BCT keluar membaca $I_{out}=38,8$ mA, maka transmisi $97,0\%$ dan kehilangan $3,0\%$ ($1,2$ mA). Latihan: kapan Faraday Cup tidak boleh dimasukkan ke jalur berkas?; jawaban: pada berkas energi tinggi berdaya besar karena dapat meleleh dan memicu radiasi kuat.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas cryogenic current comparator (CCC).</p>
  <h4>Keterkaitan</h4><p>Wajib ada di antara setiap tahap akselerasi.</p>
  <h4>Kesalahan umum</h4><p>Menyimpulkan 0% kehilangan tanpa memeriksa ketelitian 1% BCT.</p>
  </details>
  <details>
  <summary><h3>C. Pengukuran Profil Berkas: Wire Scanner dan Screen OTR</h3></summary>
  <p><strong>Catatan:</strong> Menentukan ukuran $\sigma_x, \sigma_y$ serta emittans memakai metode scan quadrupole.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Kawat tipis bergerak melintasi berkas menghasilkan pancaran sekunder proporsional kerapatan lokal; layar OTR memancarkan radiasi transisi optik [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menentukan ukuran $\sigma_x, \sigma_y$ serta emittans memakai metode scan quadrupole. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Metode quadrupole scan: $\sigma_x^2(k)$ kuadrat terhadap kuat fokus $k$ memulihkan parameter Twiss & emittans.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung $\varepsilon_x$ dari titik minimum lebar berkas pada scan quadrupole [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan memvariasikan arus satu quadrupole dan mencatat $\sigma_x$ di layar berjarak $L$, fitting parabola $\sigma^2=A(k-k_0)^2+C$ langsung memberi $\varepsilon=\sqrt{AC}/L$. Latihan: apa kelemahan layar fosforesen dibanding wire scanner pada berkas intens?; jawaban: layar dapat jenuh atau rusak termal.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas interferometer sinar sinkrotron.</p>
  <h4>Keterkaitan</h4><p>Memverifikasi matching Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memasang layar OTR langsung di berkas proton energi rendah yang terlalu panas.</p>
  </details>
  <details>
  <summary><h3>D. Beam Loss Monitor (BLM) untuk Deteksi Kehilangan Dini</h3></summary>
  <p><strong>Catatan:</strong> Memantau radiasi sekunder sepanjang dinding pipa memakai ruang ionisasi atau sintilator.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap peningkatan sinyal BLM di satu segmen menandakan gesekan berkas akibat magnet salah setel atau mismatch [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memantau radiasi sekunder sepanjang dinding pipa memakai ruang ionisasi atau sintilator. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Satuan monitor: Gy/s atau mrad per pulsa.</p>
  <h4>Rumus &amp; prosedur</h4><p>Interpretasikan lonjakan BLM lokal di antara DTL dan CCDTL [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Lonjakan terlokalisasi pada satu BPM + BLM umumnya menunjukkan satu quadrupole mati atau misaligned, bukan kesalahan sumber ion. Latihan: mengapa BLM juga dihubungkan langsung ke interlock MPS?; jawaban: untuk memutus berkas secara otomatis dalam beberapa mikrodetik saat terjadi kegagalan magnet.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas kalibrasi dosis absolut BLM.</p>
  <h4>Keterkaitan</h4><p>Tautan wajib ke proteksi mesin Bab 10.D.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peringatan BLM karena transmisi BCT masih terlihat >98%.</p>
  </details>
  <details>
  <summary><h3>E. Pengukuran Energi dan Sebaran Energi (Dipole Spectrometer)</h3></summary>
  <p><strong>Catatan:</strong> Mengukur energi absolut dan lebar spektrum energi menggunakan magnet pembelok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Magnet dipol membelokkan partikel dengan jari-jari $\rho=p/(qB)$; posisi di layar setelah dipol memberi ukuran sebaran $\Delta p/p$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengukur energi absolut dan lebar spektrum energi menggunakan magnet pembelok. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta x=D_x(\Delta p/p)$ pada titik dispersi tinggi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung resolusi energi bila $D_x=2,0$ m dan ukuran betatron minimal $0,5$ mm [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Resolusi sebaran momentum yang dapat diukur $\delta_{min}=0,0005/2,0=2,5\times 10^{-4}$ ($0,025\%$). Latihan: bagaimana hubungan $\Delta E/E$ dan $\Delta p/p$ pada elektron ultra-relativistik ($\beta\approx 1$)?; jawaban: $\Delta E/E\approx \Delta p/p$.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada jalur diagnostik akhir (dump/spectrometer line).</p>
  <h4>Keterkaitan</h4><p>Digunakan untuk memvalidasi fase RF Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengukur sebaran energi saat fungsi dispersi $D_x\approx 0$.</p>
  </details>
</details>
<details>
<summary><h2>Bab 12: Kendali RF Aras Rendah (LLRF) dan Stabilitas Operasi</h2></summary>
<p><strong>Catatan:</strong> Menjaga kestabilan amplitudo dan fase RF terhadap fluktuasi beam loading dan suhu.</p>
  <details>
  <summary><h3>A. Arsitektur Loop Umpan Balik I/Q LLRF</h3></summary>
  <p><strong>Catatan:</strong> Memisahkan sinyal RF menjadi komponen sefase ($I$) dan kuadratur ($Q$) untuk kendali digital.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Antena pick-up rongga disampling digital lalu dibandingkan titik setel ($I_0, Q_0$) oleh pengontrol PID FPGA untuk mengoreksi amplitudo dan fase input klystron [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memisahkan sinyal RF menjadi komponen sefase ($I$) dan kuadratur ($Q$) untuk kendali digital. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Target stabilitas tipikal linac injeksi: $\Delta A/A<0,1\%$, $\Delta\phi<0,1^\circ$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Konversikan galat $I, Q$ kecil menjadi galat amplitudo dan fase relatif [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sinyal ternormalisasi berada di $I=1,001$ dan $Q=0,002$, maka galat amplitudo $\approx +0,1\%$ dan galat fase $\approx \arctan(0,002)=0,115^\circ$. Latihan: mengapa sinyal RF 352 MHz biasanya diturunkan (down-convert) ke frekuensi menengah (IF)?; jawaban: agar mudah didigitasi akurat oleh ADC cepat.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip kendali fungsional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi modulator Bab 9.</p>
  <h4>Kesalahan umum</h4><p>Mengoperasikan loop terbuka tanpa umpan balik pada linac arus tinggi.</p>
  </details>
  <details>
  <summary><h3>B. Kompensasi Beam Loading via Feedforward</h3></summary>
  <p><strong>Catatan:</strong> Mengantisipasi drop tegangan RF sesaat sebelum pulsa berkas memasuki rongga.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Karena waktu tunda propagasi umpan balik membatasi reaksi cepat, tabel sinyal feedforward ditambahkan tepat saat pulsa berkas tiba [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengantisipasi drop tegangan RF sesaat sebelum pulsa berkas memasuki rongga. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta V_{ff}=-\Delta V_{beam}(t)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan perbedaan peran feedforward (prediktif) dan feedback (korektif) dalam satu pulsa 400 $\mu$s [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Tanpa feedforward, transien masuk berkas 40 mA menyebabkan penurunan tegangan 5% yang butuh puluhan mikrodetik untuk pulih oleh feedback saja; feedforward menekannya di bawah 0,5%. Latihan: apa kelemahan feedforward murni tanpa feedback?; jawaban: tidak dapat mengoreksi drift suhu atau gangguan acak.</p>
  <h4>Batas Cakupan</h4><p>Analisis konseptual kontrol pulsa.</p>
  <h4>Keterkaitan</h4><p>Krusial untuk pulsa injeksi panjang Linac 4.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan feedback tinggi semata hingga loop berosilasi.</p>
  </details>
  <details>
  <summary><h3>C. Koreksi Gaya Lorentz Detuning pada Pulsa Tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran frekuensi resonansi mikroskopik akibat tekanan radiasi elektromagnetik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Tekanan medan RF mendeformasi sedikit dinding rongga tembaga (terutama pada rongga superkonduktor tipis, namun terukur pula pada pulsa sangat tinggi) [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung pergeseran frekuensi resonansi mikroskopik akibat tekanan radiasi elektromagnetik. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$\Delta f_L = -K_L E_{acc}^2$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan besar Lorentz detuning pada rongga tembaga tebal normal vs rongga niobium tipis [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada rongga tembaga dinding tebal konduksi normal, $K_L$ sangat kecil ($<0,1$ Hz/(MV/m)$^2$), sedangkan pada rongga dinding tipis niobium mencapai $1\text{--}2$ Hz/(MV/m)$^2$. Latihan: mengapa pembahasan RF superkonduktor detail tidak masuk buku ini?; jawaban: sesuai batas cakupan, SRF dibahas khusus di Buku 02 Fisika Nuklir dan Partikel.</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas cakupan terhadap Buku 02.</p>
  <h4>Keterkaitan</h4><p>Mengonfirmasi konsistensi seri buku.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan kekakuan mekanik tembaga vs niobium.</p>
  </details>
  <details>
  <summary><h3>D. Kalibrasi Fase RF Menggunakan Scan Fase (Phase Scan)</h3></summary>
  <p><strong>Catatan:</strong> Menentukan titik $\phi_s$ sebenarnya dengan memantau energi keluar terhadap fase RF.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dengan menyapu fase satu tangki RF dan mencatat kurva energi keluar atau waktu terbang (TOF), posisi puncak energi ($\phi=0^\circ$) ditemukan secara eksperimental [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menentukan titik $\phi_s$ sebenarnya dengan memantau energi keluar terhadap fase RF. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$E(\phi)=E_0+qV_{eff}\cos\phi$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Tentukan letak fase sinkron $\phi_s=-20^\circ$ dari kurva scan fase cosinus [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika puncak energi maksimum muncul di pembacaan $145^\circ$, maka untuk operasi stabil pada $-20^\circ$ titik setel diubah menjadi $125^\circ$ (geser ke arah datang lebih awal). Latihan: mengapa pembacaan instrumen fase $0^\circ$ hampir tidak pernah bertepatan dengan $\phi_s=0^\circ$ fisika?; jawaban: akibat panjang kabel koaksial dan tunda fase amplifier.</p>
  <h4>Batas Cakupan</h4><p>Prosedur komisioning standar setiap tangki RF.</p>
  <h4>Keterkaitan</h4><p>Wajib dilakukan sebelum injeksi ke synchrotron.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setelan fase kabel tidak berubah setelah penggantian konektor.</p>
  </details>
  <details>
  <summary><h3>E. Otomasi Start-Up, Conditioning RF, dan Pemulihan Trip</h3></summary>
  <p><strong>Catatan:</strong> Melatih rongga RF baru atau lama pasca-vakum melalui kenaikan daya bertahap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>RF conditioning menaikkan daya klystron perlahan sambil memantau lonjakan vakum dan aktivitas sinar-X guna menguapkan pengotor permukaan tanpa merusak dinding [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Melatih rongga RF baru atau lama pasca-vakum melalui kenaikan daya bertahap. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Laju trip vakum dijaga $<1$ per menit saat conditioning.</p>
  <h4>Rumus &amp; prosedur</h4><p>Rancang kurva kenaikan daya dari 10% ke 100% selama beberapa hari komisioning [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika lonjakan tekanan melebihi ambang $5\times 10^{-7}$ mbar, daya diturunkan otomatis 2 dB lalu dinaikkan perlahan lagi. Latihan: mengapa langsung menembakkan daya 100% ke rongga baru berbahaya?; jawaban: memicu arc berulang yang merusak halus permukaan tembaga dan jendela keramik.</p>
  <h4>Batas Cakupan</h4><p>Praktik standar operasi akselerator.</p>
  <h4>Keterkaitan</h4><p>Menutup blok sistem operasional linac.</p>
  <h4>Kesalahan umum</h4><p>Mematikan interlock vakum selama proses conditioning.</p>
  </details>
</details>
<details>
<summary><h2>Bab 13: Prinsip Injeksi Proton ke Synchrotron</h2></summary>
<p><strong>Catatan:</strong> Jembatan fisik dari berkas kontinu/pulsa linac menuju orbit melingkar synchrotron.</p>
  <details>
  <summary><h3>A. Mengapa Synchrotron Memerlukan Linac sebagai Injektor</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan batas medan magnet rendah dan kestabilan orbit pada energi injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada energi terlalu rendah, medan magnet sisa (remanent field) dan arus pusar membuat synchrotron sulit stabil; linac menaikkan energi ke puluhan-ratusan MeV terlebih dulu [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan batas medan magnet rendah dan kestabilan orbit pada energi injeksi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$B\rho=p/q$; untuk proton 160 MeV, $B\rho=1,91$ T$\cdot$m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kekakuan magnetik proton 50 keV vs 160 MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 keV ($p\approx 9,7$ MeV/c), $B\rho=0,032$ T$\cdot$m; pada 160 MeV ($p\approx 571$ MeV/c), $B\rho=1,91$ T$\cdot$m ($60\times$ lebih besar). Latihan: keuntungan utama apa dari menaikkan energi injeksi dari 50 MeV (Linac 2) ke 160 MeV (Linac 4) di CERN PSB?; jawaban: menurunkan efek muatan ruang ($\propto 1/(\beta\gamma^2)$) sebesar faktor $\sim 2\times$!</p>
  <h4>Batas Cakupan</h4><p>Fokus pada synchrotron proton (mis. CERN PS Booster).</p>
  <h4>Keterkaitan</h4><p>Menjawab inti judul buku bagian kedua.</p>
  <h4>Kesalahan umum</h4><p>Mengira energi injeksi lebih rendah selalu lebih hemat tanpa melihat batas muatan ruang.</p>
  </details>
  <details>
  <summary><h3>B. Batas Muatan Ruang Laslett Tune Shift ($\Delta Q_{sc}$)</h3></summary>
  <p><strong>Catatan:</strong> Menghitung pergeseran frekuensi betatron yang membatasi intensitas maksimum synchrotron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gaya tolak muatan ruang menggeser tune turun sebesar $\Delta Q_{sc}=-\frac{N_p r_p}{2\pi\varepsilon_n\beta\gamma^2 B_f}$ [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung pergeseran frekuensi betatron yang membatasi intensitas maksimum synchrotron. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$r_p=1,535\times 10^{-18}$ m; $B_f$: bunching factor; $\varepsilon_n$: emittans ternormalisasi.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan faktor $\beta\gamma^2$ pada energi injeksi 50 MeV vs 160 MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 50 MeV ($\beta=0,314, \gamma=1,053$), $\beta\gamma^2=0,348$. Pada 160 MeV ($\beta=0,520, \gamma=1,171$), $\beta\gamma^2=0,713$. Rasio $0,713/0,348=2,05\times$ lebih tahan muatan ruang! Latihan: mengapa menaikkan energi injeksi jauh lebih efektif daripada memperbesar arus sumber ion saja?; jawaban: karena kapasitas synchrotron dibatasi oleh $\Delta Q_{sc}$ maksimum ($\sim 0,25\text{--}0,5$).</p>
  <h4>Batas Cakupan</h4><p>Aproksimasi Gaussian/KV sederhana.</p>
  <h4>Keterkaitan</h4><p>Alasan utama pembangunan Linac 4 di CERN (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Mengharapkan kecerahan berkas dua kali lipat tanpa menaikkan energi injeksi.</p>
  </details>
  <details>
  <summary><h3>C. Jalur Transfer Linac-ke-Synchrotron dan Pencocokan Optik</h3></summary>
  <p><strong>Catatan:</strong> Menyusun garis transfer yang mencocokkan $\beta_x, \beta_y, \alpha_x, \alpha_y, D_x, D_x'$ ke titik injeksi ring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pencocokan sempurna mencegah osilasi kuadrupol envelope dan pertumbuhan emittans di putaran pertama ring [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menyusun garis transfer yang mencocokkan $\beta_x, \beta_y, \alpha_x, \alpha_y, D_x, D_x'$ ke titik injeksi ring. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas toleransi mismatch: $<5\text{--}10\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Periksa kebutuhan 6 parameter optik independen yang harus disesuaikan garis transfer [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Minimal 6 quadrupole independen diperlukan untuk mencocokkan ($\beta_x, \alpha_x, \beta_y, \alpha_y$) plus kendali dispersi ($D_x, D_x'$). Latihan: apa akibat jika dispersi $D_x$ di titik injeksi tidak cocok dengan nilai ring?; jawaban: partikel berenergi berbeda berosilasi mengelilingi orbit tertutup dan memperbesar ukuran berkas.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas optik ekstraksi ring.</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Hanya mencocokkan ukuran berkas $\sigma_x$ tanpa mencocokkan kemiringan $\alpha_x$.</p>
  </details>
  <details>
  <summary><h3>D. Injeksi Single-Turn (Kicker) vs Multi-Turn</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan injeksi satu putaran cepat dengan penumpukan banyak putaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Single-turn memakai magnet septum dan kicker cepat yang mati sebelum berkas selesai 1 putaran; multi-turn menumpuk beberapa putaran untuk menaikkan arus ring [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan injeksi satu putaran cepat dengan penumpukan banyak putaran. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Periode putar ring $T_{rev}=C/(\beta c)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu maksimum mematikan kicker untuk ring keliling 157 m (PSB) pada proton 160 MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan $\beta=0,520$, kecepatan $v=1,56\times 10^8$ m/s sehingga $T_{rev}=157/(1,56\times 10^8)=1,01\,\mu$s. Latihan: mengapa injeksi proton biasa (non-H$^-$) sulit menumpuk banyak putaran tanpa kehilangan?; jawaban: teorema Liouville melarang menumpuk partikel di ruang fase yang sudah terisi.</p>
  <h4>Batas Cakupan</h4><p>Jembatan menuju injeksi charge-exchange H$^-$ (Bab 14).</p>
  <h4>Keterkaitan</h4><p>Krusial untuk desain pulsa kicker.</p>
  <h4>Kesalahan umum</h4><p>Memakai injeksi single-turn untuk mengisi arus tinggi pada synchrotron kecil.</p>
  </details>
  <details>
  <summary><h3>E. Sinkronisasi Energi, Fase, dan Tangkapan RF (RF Capture)</h3></summary>
  <p><strong>Catatan:</strong> Menyelaraskan energi linac dan waktu datang pulsa terhadap frekuensi RF ring.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Partikel injeksi yang masuk dengan galat energi atau fase akan berosilasi di dalam RF bucket ring dan memperlebar sebaran energi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menyelaraskan energi linac dan waktu datang pulsa terhadap frekuensi RF ring. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Syarat tangkapan adiabatik: $\Delta E/E<0,1\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung waktu jeda frekuensi saat proton 160 MeV masuk ke ring yang sedang menunggu di mode coasting [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebaran energi linac $\Delta E=0,3$ MeV pada 160 MeV ($\delta_E=0,19\%$), tinggi RF bucket ring harus cukup lebar untuk menampungnya tanpa tumpah ke luar separatrix. Latihan: alat apa di ujung linac yang dapat meratakan sebaran energi sebelum masuk ring?; jawaban: rongga debuncher (energy spreader/compressor).</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada antarmuka linac-synchrotron.</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pembahasan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan energi debuncher saat memindahkan berkas sepanjang jalur transfer puluhan meter.</p>
  </details>
</details>
<details>
<summary><h2>Bab 14: Injeksi Charge-Exchange H$^-$ dan Pengecatan Ruang Fase</h2></summary>
<p><strong>Catatan:</strong> Teknik standar fasilitas proton modern untuk menembus batas kerapatan ruang fase.</p>
  <details>
  <summary><h3>A. Fisika Pengelupasan Elektron (Stripping Foil) H$^- \to p$</h3></summary>
  <p><strong>Catatan:</strong> Menghitung ketebalan foil karbon yang cukup mengelupas >99% ion H$^-$ tanpa hamburan berlebih.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dua elektron ion H$^-$ terlepas saat menembus foil karbon ultra-tipis (100–250 $\mu$g/cm$^2$), mengubah muatan dari $-e$ ke $+e$ sehingga lintasan bergabung dengan orbit proton tersimpan [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung ketebalan foil karbon yang cukup mengelupas >99% ion H$^-$ tanpa hamburan berlebih. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi stripping tipikal: $>99,5\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Evaluasi kompromi ketebalan foil terhadap sisa ion H$^0$ dan pelebaran emittans Coulomb [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Foil karbon 200 $\mu$g/cm$^2$ ($\approx 1\,\mu$m) pada energi 160 MeV menghasilkan efisiensi stripping $>99,5\%$ dengan sudut hamburan rms hanya puluhan $\mu$rad. Latihan: mengapa dua partikel H$^-$ dan $p$ dapat masuk pada titik ruang yang sama di dalam dipol penggabung?; jawaban: karena berlawanan muatan, medan magnet membelokkannya dari arah berlawanan menuju orbit yang sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas teknik laser stripping masa depan secara mendalam.</p>
  <h4>Keterkaitan</h4><p>Teknik injeksi utama CERN Linac 4 ke PSB.</p>
  <h4>Kesalahan umum</h4><p>Memasang foil terlalu tebal hingga memanas dan menghamburkan berkas berlebihan.</p>
  </details>
  <details>
  <summary><h3>B. Chicane Empat Dipol (Painting Bump)</h3></summary>
  <p><strong>Catatan:</strong> Menggeser orbit tertutup synchrotron sementara ke lokasi foil agar berkas tersimpan hanya melintas saat injeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Empat magnet bump (BSW) menggeser orbit tertutup ke tepi foil selama ratusan putaran injeksi, lalu diruntuhkan cepat agar proton tidak terus menabrak foil [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menggeser orbit tertutup synchrotron sementara ke lokasi foil agar berkas tersimpan hanya melintas saat injeksi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Jumlah putaran injeksi tipikal: 50–150 putaran.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah proton tersimpan dari arus 40 mA selama 100 $\mu$s [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Muatan total $Q=I\cdot t=0,04\times 10^{-4}=4\,\mu$C, setara $N_p=4\times 10^{-6}/(1,602\times 10^{-19})=2,5\times 10^{13}$ proton. Latihan: apa yang terjadi bila magnet bump tidak segera dimatikan setelah injeksi selesai?; jawaban: proton akan melintasi foil ribuan kali dan terhambur keluar ring.</p>
  <h4>Batas Cakupan</h4><p>Berlaku pada arsitektur standar PSB/SNS/J-PARC.</p>
  <h4>Keterkaitan</h4><p>Langsung dipakai di Bab 17 (Linac 4).</p>
  <h4>Kesalahan umum</h4><p>Mengira proton selalu melewati foil selama seluruh siklus akselerasi.</p>
  </details>
  <details>
  <summary><h3>C. Pengecatan Ruang Fase Transversal (Transverse Painting)</h3></summary>
  <p><strong>Catatan:</strong> Menyebarkan distribusi proton secara merata di ruang fase ring untuk menekan puncak muatan ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dengan menggeser posisi orbit secara bertahap selama injeksi, kerapatan pusat berkas ditekan sehingga profil mendekati seragam dibanding Gaussian puncak tajam [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menyebarkan distribusi proton secara merata di ruang fase ring untuk menekan puncak muatan ruang. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Perbaikan faktor puncak ruang: hingga ~2x.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kerapatan puncak profil Gaussian vs profil tercat seragam untuk jumlah partikel sama [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk distribusi seragam (KV), pergeseran tune muatan ruang sekitar setengah dari distribusi Gaussian puncak dengan ukuran rms sama. Latihan: apa manfaat lain dari painting transversal?; jawaban: mengurangi pemanasan lokal di satu titik foil karbon.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas simulasi pelacakan multi-partikel PIC.</p>
  <h4>Keterkaitan</h4><p>Optimasi performa synchrotron modern.</p>
  <h4>Kesalahan umum</h4><p>Menyuntikkan semua 100 putaran tepat di pusat yang sama.</p>
  </details>
  <details>
  <summary><h3>D. Pengecatan Longitudinal dan Energy Ramp di Linac</h3></summary>
  <p><strong>Catatan:</strong> Memodulasi energi linac dari pulsa ke pulsa atau dalam satu pulsa untuk mengisi RF bucket ring merata.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Rongga PIMS terakhir atau rongga modulator energi memvariasikan energi injeksi $\Delta E$ mengikuti fase bucket synchrotron [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memodulasi energi linac dari pulsa ke pulsa atau dalam satu pulsa untuk mengisi RF bucket ring merata. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Lebar modulasi tipikal: $\pm 0,5\text{--}1,0$ MeV.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah peningkatan faktor bunching ($B_f$) saat bucket longitudinal terisi merata [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Peningkatan $B_f$ dari 0,25 menjadi 0,45 menurunkan $\Delta Q_{sc}$ sebesar $0,25/0,45=0,55\times$ (hampir separuh!). Latihan: bagaimana hubungan antara pemanasan foil dan jumlah putaran injeksi?; jawaban: semakin lama injeksi, semakin tinggi beban termal foil akibat lintasan ulang proton.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada prinsip fungsional.</p>
  <h4>Keterkaitan</h4><p>Melengkapi subbab C.</p>
  <h4>Kesalahan umum</h4><p>Memaksa seluruh energi tetap saat menumpuk arus ultra-tinggi.</p>
  </details>
  <details>
  <summary><h3>E. Penanganan Berkas Tak Terkelupas (H$^0$ dan H$^-$ Dump)</h3></summary>
  <p><strong>Catatan:</strong> Menangkap ~0,5% berkas yang tidak berubah menjadi proton di jalur dump khusus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setelah magnet pembelok, proton berbelok ke ring, H$^-$ berbelok sebaliknya, dan atom netral H$^0$ meluncur lurus ke dump berpendingin [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menangkap ~0,5% berkas yang tidak berubah menjadi proton di jalur dump khusus. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Tiga cabang lintasan berdasarkan muatan: $+e$, $0$, $-e$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya yang jatuh di dump bila 0,5% dari berkas 50 kW gagal terkelupas [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Daya dump $P=0,005\times 50.000=250$ W yang harus didinginkan terus-menerus dan diperisai. Latihan: mengapa pemantauan arus pada jalur dump H$^0$/H$^-$ sangat berguna?; jawaban: mendeteksi secara instan bila foil karbon robek atau menipis.</p>
  <h4>Batas Cakupan</h4><p>Aspek proteksi dan operasi harian.</p>
  <h4>Keterkaitan</h4><p>Menutup blok injeksi synchrotron.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan detektor arus di dump H$^0$ saat komisioning.</p>
  </details>
</details>
<details>
<summary><h2>Bab 15: Komparasi Teknis Linac Elektron vs Ion dan Masalah Khusus</h2></summary>
<p><strong>Catatan:</strong> Membandingkan pilihan desain, fenomena wakefield, dan stabilitas berkas arus tinggi.</p>
  <details>
  <summary><h3>A. Wakefields dan Ketidakstabilan Beam Break-Up (BBU)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana pulsa berkas depan membangkitkan mode resonansi parasit yang membelokkan ekor berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada linac elektron arus tinggi, mode dipol TM$_{110}$ (HOM) yang dibangkitkan bunch awal menendang bunch berikutnya hingga menabrak dinding pipa [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami bagaimana pulsa berkas depan membangkitkan mode resonansi parasit yang membelokkan ekor berkas. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Batas arus BBU ditekan dengan detuning/damping mode HOM.</p>
  <h4>Rumus &amp; prosedur</h4><p>Jelaskan mengapa BBU menjadi tantangan utama SLAC 3-km sebelum perbaikan fokus [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Jika posisi awal berkas melenceng 0,1 mm dari sumbu pipa S-band, wakefield dipol tumbuh eksponensial seiring panjang $z$ dan menendang ekor pulsa keluar. Latihan: bagaimana cara fisik utama mengurangi BBU?; jawaban: penyelarasan sub-milimeter, peredam mode HOM, dan pemotongan/detuning frekuensi antar-sel.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas penurunan formal fungsi wakefield hijau.</p>
  <h4>Keterkaitan</h4><p>Langsung terkait studi kasus SLAC Bab 16.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan panjang linac tanpa fokus tambahan selalu aman terhadap BBU.</p>
  </details>
  <details>
  <summary><h3>B. Efek Muatan Ruang vs Wakefield pada Berkas Ion vs Elektron</h3></summary>
  <p><strong>Catatan:</strong> Membedakan dominasi gaya pada energi rendah ion dan energi tinggi elektron.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pada linac ion ($\beta<0,5$), tolakan muatan ruang langsung ($\propto 1/(\beta\gamma^2)$) mendominasi; pada linac elektron ($\beta\approx 1$), muatan ruang lenyap dan wakefield mendominasi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membedakan dominasi gaya pada energi rendah ion dan energi tinggi elektron. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Skala muatan ruang: $\propto 1/(\beta^2\gamma^3)$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan gaya muatan ruang proton 1 MeV vs elektron 1 GeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada elektron 1 GeV ($\gamma\approx 1957$), faktor $1/\gamma^3\approx 1,3\times 10^{-10}$, sehingga tolakan muatan ruang langsung praktis nol. Latihan: mengapa linac elektron tetap membutuhkan fokus quadrupole?; jawaban: melawan divergensi emittans alami dan kick alignment/wakefield.</p>
  <h4>Batas Cakupan</h4><p>Perbandingan rezim fisika dasar.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 3–7.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan model muatan ruang ion langsung ke linac elektron energi GeV.</p>
  </details>
  <details>
  <summary><h3>C. Ragam Frekuensi Kerja: 352 MHz, 2856 MHz, dan X-Band</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan ukuran rongga, batas Kilpatrick, dan efisiensi daya dengan pilihan frekuensi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Frekuensi rendah (352 MHz) memberi aperture lebar bagi berkas ion besar; frekuensi tinggi (S-band 2,856 GHz / X-band 11,4 GHz) memberi gradien sangat tinggi untuk elektron kompak [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghubungkan ukuran rongga, batas Kilpatrick, dan efisiensi daya dengan pilihan frekuensi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$R_{aperture}\propto \lambda=c/f$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan panjang gelombang 352 MHz, 2856 MHz, dan 11.424 MHz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 352 MHz $\lambda=85,2$ cm; pada 2856 MHz $\lambda=10,5$ cm ($8\times$ lebih kecil); pada 11.424 MHz $\lambda=2,62$ cm ($32\times$ lebih kecil). Latihan: mengapa ion berarus tinggi jarang dipercepat di X-band?; jawaban: aperture pipa terlalu sempit untuk menampung ukuran fisik berkas ion berenergi rendah.</p>
  <h4>Batas Cakupan</h4><p>Pembandingan arsitektur linac.</p>
  <h4>Keterkaitan</h4><p>Pengantar menuju SLAC (Bab 16) dan Linac 4 (Bab 17).</p>
  <h4>Kesalahan umum</h4><p>Memilih frekuensi S-band untuk tahap awal RFQ proton energi keV.</p>
  </details>
  <details>
  <summary><h3>D. Pertukaran Energi, Gradien, dan Panjang Fasilitas</h3></summary>
  <p><strong>Catatan:</strong> Menghitung optimasi biaya modal (panjang terowongan) vs biaya operasi (daya RF listrik).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Untuk linac konduksi normal panjang $L$, daya rugi dinding berbanding terbalik dengan panjang ($P_{RF}\propto E^2/L$) untuk energi akhir $E$ tetap [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghitung optimasi biaya modal (panjang terowongan) vs biaya operasi (daya RF listrik). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Hukum skala energi tetap: $P_{RF}=\frac{E^2}{r_s L}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan daya RF bila panjang linac 10 GeV diperbesar $2\times$ [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Menggandakan panjang linac menurunkan daya RF puncak dan rata-rata menjadi separuhnya ($0,5\times$). Latihan: faktor apa yang menghentikan orang membuat linac sepanjang 100 km?; jawaban: biaya pembebasan lahan, terowongan sipil, dan magnet fokus.</p>
  <h4>Batas Cakupan</h4><p>Model biaya fisik konseptual.</p>
  <h4>Keterkaitan</h4><p>Melengkapi tinjauan sistem Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira menaikkan gradien 2x dengan panjang setengah tidak menaikkan tagihan listrik.</p>
  </details>
  <details>
  <summary><h3>E. Batas Operasional Duty Factor dan Pemanasan Dinding Tembaga</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa linac konduksi normal S-band bekerja berdenyut (pulsed), bukan CW.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dengan daya puncak 10–20 MW/m, operasi CW akan melelehkan dinding tembaga; duty factor dijaga $0,01\text{--}1\%$ agar daya rata-rata dapat didinginkan air [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan mengapa linac konduksi normal S-band bekerja berdenyut (pulsed), bukan CW. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>$DF = \tau_p \cdot f_{rep}$; $P_{avg} = DF \cdot P_{peak}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya rata-rata per meter jika $P_{peak}=10$ MW/m, $\tau_p=3\,\mu$s, dan $f_{rep}=120$ Hz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Duty factor $DF=3\times 10^{-6}\times 120=3,6\times 10^{-4}$ (0,036%), sehingga $P_{avg}=3,6$ kW/m (mudah didinginkan air). Latihan: berapa $P_{avg}$ bila $f_{rep}$ dinaikkan ke 1000 Hz?; jawaban: $30$ kW/m.</p>
  <h4>Batas Cakupan</h4><p>Menjelaskan batas teknologi konduksi normal.</p>
  <h4>Keterkaitan</h4><p>Batas perbandingan terhadap SRF di Buku 02.</p>
  <h4>Kesalahan umum</h4><p>Menyangka klystron 50 MW beroperasi secara kontinu 24 jam penuh.</p>
  </details>
</details>
<details>
<summary><h2>Bab 16: Studi Kasus I: Linac Elektron 3 km di SLAC</h2></summary>
<p><strong>Catatan:</strong> Arsitektur historis dan rekayasa linac elektron terpanjang di dunia.</p>
  <details>
  <summary><h3>A. Tata Letak Terowongan 3 km dan Energi 50 GeV</h3></summary>
  <p><strong>Catatan:</strong> Memetakan pembagian 30 sektor, 240 klystron, dan 960 bagian pandu gelombang S-band.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Linac SLAC (Stanford) sepanjang 3,2 km mempercepat elektron dan positron hingga 50 GeV pada frekuensi 2856 MHz menggunakan struktur tembaga gelombang berjalan [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memetakan pembagian 30 sektor, 240 klystron, dan 960 bagian pandu gelombang S-band. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Satu sektor = 8 klystron, 32 bagian struktur 3 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung gradien efektif rata-rata SLAC pada energi puncak 50 GeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan panjang aktif sekitar 2900 m untuk energi 50 GeV, gradien efektif rata-rata $50.000/2900\approx 17,2$ MV/m. Latihan: berapa rata-rata energi yang disumbangkan per klystron jika 240 klystron aktif penuh?; jawaban: $\approx 208$ MeV per klystron.</p>
  <h4>Batas Cakupan</h4><p>Studi kasus arsitektur historis linac 50 GeV.</p>
  <h4>Keterkaitan</h4><p>Contoh utama yang diminta pada batas cakupan.</p>
  <h4>Kesalahan umum</h4><p>Mengira SLAC hanya ditenagai oleh satu klystron raksasa.</p>
  </details>
  <details>
  <summary><h3>B. Sistem Klystron SLAC 5045 (65 MW Puncak)</h3></summary>
  <p><strong>Catatan:</strong> Meninjau spesifikasi klystron S-band berdaya puncak 65 MW yang menggerakkan 4 bagian 3 m.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap klystron SLAC 5045 menerima tegangan 350 kV (410 A) berdurasi 3,5 $\mu$s pada laju 120 Hz untuk menghasilkan pulsa RF 65 MW [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Meninjau spesifikasi klystron S-band berdaya puncak 65 MW yang menggerakkan 4 bagian 3 m. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi konversi DC-ke-RF: $\approx 45\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung daya input puncak DC klystron SLAC 5045 dan daya RF masuk tiap bagian 3 m [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Daya DC puncak $350\,\text{kV}\times 410\,\text{A}=143,5$ MW. Setelah rugi distribusi dan dibagi 4 bagian struktur, tiap bagian 3 m menerima sekitar 14–15 MW (tanpa SLED). Latihan: mengapa daya rata-ratanya jauh lebih kecil dari 65 MW?; jawaban: karena duty factor pulsa hanya $\sim 4,2\times 10^{-4}$.</p>
  <h4>Batas Cakupan</h4><p>Angka representatif desain historis SLAC.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 8 dan 9 ke fasilitas nyata.</p>
  <h4>Kesalahan umum</h4><p>Mencampuradukkan daya puncak pulsa mikrodetik dengan daya listrik rata-rata jaringan.</p>
  </details>
  <details>
  <summary><h3>C. Kompresi Pulsa RF SLED (SLAC Energy Development)</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana dua rongga penyimpan Q-tinggi menggandakan daya puncak untuk menaikkan energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>SLED menyimpan energi RF dari awal pulsa 3,5 $\mu$s ke dua rongga Q-tinggi, lalu membalik fase $180^\circ$ pada 0,8 $\mu$s terakhir agar daya tersimpan dan daya klystron keluar serentak [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami bagaimana dua rongga penyimpan Q-tinggi menggandakan daya puncak untuk menaikkan energi. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Penguatan daya puncak efektif: $\sim 2,5\text{--}3\times$ (menaikkan energi $\sim 1,6\times$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung kenaikan energi elektron dari 30 GeV dengan penggandaan SLED [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan daya puncak $2,8\times$ menaikkan gradien $\sqrt{2,8}=1,67\times$, mendorong energi dari 30 GeV menuju 50 GeV tanpa mengganti klystron atau memperpanjang terowongan. Latihan: apa yang dikorbankan saat menggunakan kompresi pulsa SLED?; jawaban: durasi pulsa RF efektif memendek menjadi seukuran waktu pengisian struktur (0,83 $\mu$s).</p>
  <h4>Batas Cakupan</h4><p>Konsep fungsional kompresor pulsa.</p>
  <h4>Keterkaitan</h4><p>Teknik peningkatan performa ekonomis.</p>
  <h4>Kesalahan umum</h4><p>Mengira SLED menciptakan energi baru (sebenarnya memampatkan waktu pulsa).</p>
  </details>
  <details>
  <summary><h3>D. Laser Alignment Fresnel dan Kontrol Orbit 3 km</h3></summary>
  <p><strong>Catatan:</strong> Memahami solusi rekayasa menjaga kelurusan pipa 3 km dari deformasi tanah.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Target Fresnel yang dapat ditarik di dalam pipa dukungan paralel berdiameter 60 cm memberi referensi garis lurus dengan presisi $\sim 0,1$ mm sepanjang 3 km [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami solusi rekayasa menjaga kelurusan pipa 3 km dari deformasi tanah. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Presisi posisi vertikal/horizontal: $\approx 0,1$ mm pada skala 3 km.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung sudut kemiringan ekstrem bila salah satu ujung terowongan bergeser 3 mm dalam 3000 m [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pergeseran 3 mm dalam 3000 m setara kemiringan $10^{-6}$ rad (1 $\mu$rad). Latihan: bagaimana pergeseran posisi berkas kecil dikoreksi secara real-time saat operasi?; jawaban: menggunakan jaringan BPM dan magnet steering korektor sepanjang sektor.</p>
  <h4>Batas Cakupan</h4><p>Menunjukkan integrasi teknik sipil dan fisika akselerator.</p>
  <h4>Keterkaitan</h4><p>Penerapan nyata Bab 10.C.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan pengaruh pasang surut bumi dan pergeseran tanah pada akselerator panjang.</p>
  </details>
  <details>
  <summary><h3>E. Transisi SLAC dari Collider ke Sumber Sinar-X (LCLS)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana sepertiga akhir linac SLAC digunakan ulang untuk Free-Electron Laser.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Dengan menjaga emittans sangat rendah ($\varepsilon_n<1\,\mu$m) dan memampatkan bunch hingga sub-ps, bagian akhir SLAC menghasilkan elektron untuk undulator LCLS [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan bagaimana sepertiga akhir linac SLAC digunakan ulang untuk Free-Electron Laser. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Energi operasi LCLS: 4–15 GeV; durasi bunch: puluhan fs.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kebutuhan utama berkas collider vs FEL [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Collider memprioritaskan luminositas total, sedangkan FEL menuntut kecerahan puncak ultra-tinggi (arus puncak kA dalam pulsa sangat pendek). Latihan: mengapa linac SLAC mampu bertahan relevan lebih dari 50 tahun?; jawaban: arsitektur modular 30 sektor memudahkan pembaruan injektor dan penggunaan ulang terowongan.</p>
  <h4>Batas Cakupan</h4><p>Wawasan historis dan modernisasi fasilitas.</p>
  <h4>Keterkaitan</h4><p>Menghubungkan ke tren Bab 18.</p>
  <h4>Kesalahan umum</h4><p>Mengira linac yang selesai tugas collider langsung usang.</p>
  </details>
</details>
<details>
<summary><h2>Bab 17: Studi Kasus II: CERN Linac 4 (Injektor H$^-$ 160 MeV)</h2></summary>
<p><strong>Catatan:</strong> Arsitektur linac ion modern berkeandalan tinggi sebagai injektor kompleks LHC.</p>
  <details>
  <summary><h3>A. Alasan Penggantian Linac 2 (50 MeV) ke Linac 4 (160 MeV)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peningkatan dua kali lipat batas kecerahan berkas Proton Synchrotron Booster (PSB).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Mengganti injektor proton 50 MeV dengan ion H$^-$ 160 MeV menurunkan tune shift muatan ruang $\Delta Q_{sc}$ di PSB sebesar faktor 2 dan memungkinkan injeksi charge-exchange bersih [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menjelaskan peningkatan dua kali lipat batas kecerahan berkas Proton Synchrotron Booster (PSB). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Frekuensi operasi RF: 352,2 MHz; panjang total: $\sim 86$ m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung penurunan kehilangan berkas relatif dan kenaikan faktor $\beta\gamma^2$ dari 50 ke 160 MeV [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Faktor $\beta\gamma^2$ meningkat dari 0,348 ke 0,713 ($2,05\times$ lebih tinggi), memungkinkan PSB melipatgandakan intensitas berkas untuk proyek High-Luminosity LHC. Latihan: mengapa ion H$^-$ dipilih menggantikan proton langsung?; jawaban: memungkinkan injeksi charge-exchange multi-turn di PSB dengan efisiensi sangat tinggi.</p>
  <h4>Batas Cakupan</h4><p>Contoh utama kedua yang diminta pada batas cakupan.</p>
  <h4>Keterkaitan</h4><p>Aplikasi langsung Bab 13 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu-satunya tujuan Linac 4 adalah menambah kecepatan LHC langsung.</p>
  </details>
  <details>
  <summary><h3>B. Rangkaian Empat Struktur: RFQ, DTL, CCDTL, dan PIMS</h3></summary>
  <p><strong>Catatan:</strong> Menelusuri alasan teknis pergantian struktur akselerasi seiring kenaikan kecepatan $\beta$.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>RFQ membawa 45 keV $\to$ 3 MeV, DTL 3 $\to$ 50 MeV, CCDTL 50 $\to$ 102 MeV, dan Pi-Mode Structure (PIMS) 102 $\to$ 160 MeV [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menelusuri alasan teknis pergantian struktur akselerasi seiring kenaikan kecepatan $\beta$. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Semua bekerja pada frekuensi tunggal 352,2 MHz.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung energi yang ditambahkan masing-masing segmen (dalam MeV) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Kenaikan: RFQ +2,955 MeV, DTL +47 MeV, CCDTL +52 MeV, PIMS +58 MeV. Latihan: berapa persentase energi akhir yang disediakan oleh tahap PIMS?; jawaban: $58/160=36,25\%$.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada arsitektur ion normal-conducting.</p>
  <h4>Keterkaitan</h4><p>Sintesis Bab 4 dan 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira satu jenis struktur RF efisien untuk seluruh rentang 45 keV hingga 160 MeV.</p>
  </details>
  <details>
  <summary><h3>C. Sumber Ion H$^-$, Chopper MEBT, dan Pembersihan Pulsa</h3></summary>
  <p><strong>Catatan:</strong> Memahami bagaimana Linac 4 membentuk struktur pulsa mikro sebelum masuk ke PSB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Chopper cepat di MEBT (3 MeV) membuang sebagian bunch agar sesuai dengan frekuensi penerimaan RF PSB dan mencegah kehilangan saat injeksi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Memahami bagaimana Linac 4 membentuk struktur pulsa mikro sebelum masuk ke PSB. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Arus puncak pulsa: 40 mA; durasi pulsa: 400–600 $\mu$s.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung jumlah ion H$^-$ yang diinjeksikan dalam satu pulsa 400 $\mu$s arus 40 mA [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Muatan $Q=0,04\times 4\times 10^{-4}=16\,\mu$C, setara $N=16\times 10^{-6}/(1,602\times 10^{-19})=1,0\times 10^{14}$ ion H$^-$. Latihan: di mana bunch yang ditolak oleh chopper MEBT dibuang?; jawaban: pada absorber/dump kompak berpendingin air di dalam MEBT.</p>
  <h4>Batas Cakupan</h4><p>Fokus pada fungsionalitas MEBT Linac 4.</p>
  <h4>Keterkaitan</h4><p>Tautan ke Bab 2 dan 14.</p>
  <h4>Kesalahan umum</h4><p>Membiarkan berkas DC kontinu memasuki PSB sehingga menyebabkan aktivasi radiasi tinggi di titik ekstraksi.</p>
  </details>
  <details>
  <summary><h3>D. Sistem RF Klystron dan PIMS pada 352,2 MHz</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan penggunaan klystron 2,8 MW berdenyut panjang pada Linac 4 vs SLAC.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Setiap rongga PIMS ditenagai klystron pulsa panjang (400–600 $\mu$s, 1–2 Hz) dengan sistem LLRF digital untuk stabilitas energi tinggi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Membandingkan penggunaan klystron 2,8 MW berdenyut panjang pada Linac 4 vs SLAC. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rugi puncak per modul RF lebih rendah dibanding S-band.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung duty factor maksimum Linac 4 pada durasi pulsa 600 $\mu$s dan laju 1,1 Hz [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Duty factor $DF=6\times 10^{-4}\times 1,1=6,6\times 10^{-4}$ (0,066%), menjaga daya panas rata-rata rendah meskipun pulsa hampir $200\times$ lebih panjang dari SLAC. Latihan: mengapa Linac 4 tidak memerlukan kompresi pulsa SLED?; jawaban: karena pulsa 400–600 $\mu$s memang sengaja dipertahankan panjang untuk injeksi multi-turn PSB.</p>
  <h4>Batas Cakupan</h4><p>Terbatas pada arsitektur normal-conducting 352 MHz.</p>
  <h4>Keterkaitan</h4><p>Kontras tajam terhadap SLAC (Bab 16).</p>
  <h4>Kesalahan umum</h4><p>Memakai pulsa 0,8 $\mu$s untuk injeksi multi-turn ratusan putaran.</p>
  </details>
  <details>
  <summary><h3>E. Integrasi ke Jalur Transfer PSB dan Stripping Foil</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan keluaran 160 MeV Linac 4 melalui jalur transfer LBE/LT menuju empat cincin bertumpuk PSB.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Keluaran Linac 4 diarahkan oleh magnet distributor vertikal ke masing-masing dari 4 cincin PSB secara bergiliran dan dikelupas di stripping foil karbon [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menghubungkan keluaran 160 MeV Linac 4 melalui jalur transfer LBE/LT menuju empat cincin bertumpuk PSB. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Efisiensi injeksi H$^-$ ke PSB: $>98\%$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan kehilangan berkas injeksi sebelum (proton 50 MeV) dan sesudah (H$^-$ 160 MeV) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Injeksi proton klasik memiliki kehilangan sekitar 30–40% akibat batas Liouville; injeksi H$^-$ menekan kehilangan di bawah 2%, sangat menurunkan aktivasi radiasi terowongan. Latihan: berapa kali lipat pengurangan aktivasi/kehilangan secara orde besar?; jawaban: lebih dari $15\times$ lebih bersih.</p>
  <h4>Batas Cakupan</h4><p>Berhenti pada titik injeksi ke PSB.</p>
  <h4>Keterkaitan</h4><p>Menutup studi kasus Linac 4.</p>
  <h4>Kesalahan umum</h4><p>Mengira seluruh kompleks LHC langsung menerima berkas dari Linac 4 tanpa melewati PSB, PS, dan SPS.</p>
  </details>
</details>
<details>
<summary><h2>Bab 18: Sintesis, Tren Masa Depan, dan Peta Seri Buku</h2></summary>
<p><strong>Catatan:</strong> Arah perkembangan akselerator linear kompak dan batas cakupan seri Fisika Nuklir dan Partikel.</p>
  <details>
  <summary><h3>A. Akselerator Gradien Tinggi X-Band dan Normal-Conducting Kompak</h3></summary>
  <p><strong>Catatan:</strong> Mengenal dorongan riset gradien $>100$ MV/m untuk linac masa depan (mis. CLIC).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Menaikkan frekuensi ke X-band (12 GHz) dengan perawatan permukaan khusus memungkinkan gradien di atas 100 MV/m tanpa superkonduktor [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Mengenal dorongan riset gradien $>100$ MV/m untuk linac masa depan (mis. CLIC). Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Panjang linac 50 GeV pada 100 MV/m turun menjadi hanya 500 m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Bandingkan panjang linac elektron 10 GeV pada 17 MV/m (SLAC) vs 100 MV/m (X-band) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Pada 17 MV/m dibutuhkan 588 m; pada 100 MV/m hanya dibutuhkan 100 m ($5,9\times$ lebih pendek). Latihan: sebutkan satu tantangan fisika utama operasi pada 100 MV/m; jawaban: laju breakdown vakum RF (breakdown rate) dan wakefield akibat aperture kecil.</p>
  <h4>Batas Cakupan</h4><p>Pengenalan tren masa depan.</p>
  <h4>Keterkaitan</h4><p>Jembatan ke literatur konferensi akselerator.</p>
  <h4>Kesalahan umum</h4><p>Mengira panjang terowongan bisa dipotong tanpa menaikkan tantangan presisi alignment.</p>
  </details>
  <details>
  <summary><h3>B. Akselerator Plasma Wakefields (Konsep Ringkas)</h3></summary>
  <p><strong>Catatan:</strong> Menilai potensi gradien GV/m dari gelombang plasma yang dipicu laser atau berkas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Gelombang plasma mampu menciptakan medan listrik aksial puluhan GV/m (1000x lebih tinggi dari rongga RF tembaga), tetapi kontrol kualitas berkas dan rep-rate masih dalam riset [S2].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menilai potensi gradien GV/m dari gelombang plasma yang dipicu laser atau berkas. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Gradien tipikal eksperimental: 10–50 GV/m.</p>
  <h4>Rumus &amp; prosedur</h4><p>Hitung panjang teoritis yang dibutuhkan plasma 10 GV/m untuk mempercepat elektron 10 GeV [S2].</p>
  <h4>Contoh &amp; latihan</h4><p>Secara teoritis hanya diperlukan panjang $10\,\text{GeV}/10\,\text{GV/m}=1,0$ m! Latihan: mengapa teknologi ini belum menggantikan SLAC/Linac 4 untuk operasi harian 24/7?; jawaban: tantangan stabilitas shot-to-shot, efisiensi dinding-ke-berkas, dan pementasan (staging) multi-sel.</p>
  <h4>Batas Cakupan</h4><p>Tinjauan wawasan, bukan panduan desain.</p>
  <h4>Keterkaitan</h4><p>Melengkapi gambaran akselerator masa depan.</p>
  <h4>Kesalahan umum</h4><p>Menganggap akselerator plasma sudah siap beroperasi penuh untuk fasilitas injeksi proton.</p>
  </details>
  <details>
  <summary><h3>C. Batas Cakupan Terhadap RF Superkonduktor (Buku 02)</h3></summary>
  <p><strong>Catatan:</strong> Menegaskan pemisahan tegas antara linac tembaga konduksi normal dan rongga superkonduktor.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Sesuai batas cakupan, fisika kriogenik helium cair, kualitas $Q_0\sim 10^{10}$, dan desain rongga niobium superkonduktor dibahas lengkap pada Buku 02 Fisika Nuklir dan Partikel [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Menegaskan pemisahan tegas antara linac tembaga konduksi normal dan rongga superkonduktor. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>NCRF: $Q_0\sim 10^4\text{--}10^5$; SRF: $Q_0\sim 10^{10}$.</p>
  <h4>Rumus &amp; prosedur</h4><p>Buat daftar perbandingan ringkas antara NCRF (buku ini) dan SRF (Buku 02) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Rugi dinding NCRF pada gradien tinggi memaksa operasi pulsa pendek ($DF<1\%$), sedangkan SRF dapat beroperasi duty factor tinggi hingga CW dengan konsumsi listrik RF jauh lebih rendah. Latihan: komponen pendukung besar apa yang wajib dimiliki fasilitas SRF tetapi tidak ada pada SLAC klasik?; jawaban: pabrik kriogenik helium cair (2 K–4 K).</p>
  <h4>Batas Cakupan</h4><p>Menjaga batas antar-buku secara ketat.</p>
  <h4>Keterkaitan</h4><p>Keterkaitan makro seri Akselerator dan Detektor.</p>
  <h4>Kesalahan umum</h4><p>Mengulang pembahasan kriostat helium cair di buku ini.</p>
  </details>
  <details>
  <summary><h3>D. Matriks Keputusan Desain Linac Lengkap</h3></summary>
  <p><strong>Catatan:</strong> Merangkum pemilihan frekuensi, sumber, struktur, RF, dan metode injeksi dalam satu alur kerja.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Alur desain: tentukan jenis partikel & energi $\to$ arus & duty factor $\to$ frekuensi & struktur (RFQ/DTL vs Disk-Loaded) $\to$ klystron/modulator $\to$ diagnostik & injeksi [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merangkum pemilihan frekuensi, sumber, struktur, RF, dan metode injeksi dalam satu alur kerja. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Metrik keberhasilan: energi, transmisi ($>95\%$), emittans, stabilitas energi ($<0,1\%$).</p>
  <h4>Rumus &amp; prosedur</h4><p>Uji alur desain untuk satu proyek mini: injektor elektron 50 MeV untuk eksperimen laboratorium [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Elektron 50 MeV: fotokatoda/termionik $\to$ 1–2 bagian disk-loaded S-band 3 m $\to$ 1 klystron 35 MW + modulator PFN $\to$ BPM + BCT + dipol spektrometer. Latihan: mengapa proyek ini tidak membutuhkan RFQ atau DTL?; jawaban: karena elektron segera bergerak mendekati $c$ di bawah energi 1 MeV.</p>
  <h4>Batas Cakupan</h4><p>Latihan sintesis akhir.</p>
  <h4>Keterkaitan</h4><p>Integrasi seluruh bab 1–17.</p>
  <h4>Kesalahan umum</h4><p>Merancang sistem tanpa memasukkan biaya diagnostik dan interlock proteksi.</p>
  </details>
  <details>
  <summary><h3>E. Penutup dan Peta Jalan Studi Lanjutan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum penguasaan fisika linac dan injeksi synchrotron beserta referensi akademik lanjutan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami prinsip linac elektron/ion, modulator klystron, injeksi H$^-$ ke synchrotron, serta arsitektur nyata SLAC dan CERN Linac 4 [S1].</p>
  <h4>Poin bahasan</h4><p>Membahas secara sistematis: Merangkum penguasaan fisika linac dan injeksi synchrotron beserta referensi akademik lanjutan. Rujukan utama pada [S1] dan [S2].</p>
  <h4>Definisi &amp; notasi</h4><p>Rujukan inti: Wilson [S1] dan Grupen & Shwartz [S2].</p>
  <h4>Rumus &amp; prosedur</h4><p>Susun daftar periksa kompetensi akhir sebelum berpindah ke simulasi numerik pelacakan berkas (PARMILA/ASTRA) [S1].</p>
  <h4>Contoh &amp; latihan</h4><p>Uji mandiri akhir: hitung panjang sel DTL proton 20 MeV pada 352 MHz ($\beta=0,203$, $L=17,3$ cm), perkirakan keuntungan $\beta\gamma^2$ injeksi 160 MeV vs 50 MeV ($2,05\times$), dan jelaskan peran klystron-modulator pada SLAC. Latihan: sebutkan satu prinsip dasar yang menjaga kestabilan energi berkas pada seluruh linac; jawaban: stabilitas fase pada lereng naik gelombang RF.</p>
  <h4>Batas Cakupan</h4><p>Penutup buku tanpa materi baru.</p>
  <h4>Keterkaitan</h4><p>Selesai.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan validasi keselamatan radiasi dan tegangan tinggi di lingkungan kerja nyata.</p>
  </details>
</details>

<h1>Synchrotron dan Collider: LHC, LEP, dan RHIC</h1>

<h2>Daftar Bab Buku 02</h2>

<p><strong>Batas Cakupan:</strong> Prinsip sinkrotron dan rantai injektor, dinamika transversal betatron (Hill, Twiss, tune, dispersi, kromatisitas), dinamika longitudinal dan energi transisi, radiasi sinkrotron (LEP vs LHC), luminositas collider, studi kasus LHC/HL-LHC/LEP/RHIC, magnet superkonduktor NbTi/Nb3Sn, rongga SRF, kolimasi dan beam dump, vakum UHV, diagnostik, polarisasi spin, simulasi kisi, operasi fill, dan collider masa depan.</p>

<p><strong>Rujukan Utama:</strong> Wiedemann (2015), Knoll (2010), Leo (1994), dan PDG (2024).</p>

<details>
<summary><h2>Bab 1: Prinsip Dasar Sinkrotron dan Evolusi dari Siklotron</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Prinsip Dasar Sinkrotron dan Evolusi dari Siklotron melalui rangkaian materi: Mengapa sinkrotron mengunci radius orbit konstan $R$ saat energi naik, Rantai injektor bertingkat (<em>injector complex</em>), Perbandingan cincin tetap (<em>fixed-target</em>) vs penumbuk (<em>collider</em>), Perbedaan mendasar collider elektron-positron (LEP), proton-proton (LHC), dan ion berat (RHIC), Keliling cincin, faktor pengisian (packing factor), dan energi puncak.</p>

  <details>
  <summary><h3>A. Mengapa sinkrotron mengunci radius orbit konstan $R$ saat energi naik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan perbedaan kunci antara orbit spiral siklotron dan orbit melingkar tetap sinkrotron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan perbedaan kunci antara orbit spiral siklotron dan orbit melingkar tetap sinkrotron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Mengapa sinkrotron mengunci radius orbit konstan $R$ saat energi naik</em>.</li><li>Pendalaman materi mengenai prinsip dasar sinkrotron.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira frekuensi RF sinkrotron proton energi menengah selalu konstan sepanjang ramp energi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinkrotron menjaga radius orbit tetap konstan dengan menaikkan kuat medan magnet dipol $B(t)$ secara sinkron terhadap momentum $p(t) = q B(t)\rho$, sementara frekuensi RF disetel mengikuti kecepatan $\beta(t)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi momentum awal dan akhir ($p_i \to p_f$); 2. Hitung rasio kenaikan medan $B_f/B_i = p_f/p_i$; 3. Evaluasi kenaikan frekuensi RF $f_{RF} \propto \beta(t)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sinkrotron proton menaikkan momentum dari injeksi $pc = 10\text{ GeV}$ ke $pc = 100\text{ GeV}$ dengan radius efektif tetap $\rho = 200\text{ m}$. Hitung medan dipol saat injeksi dan energi puncak! <em>Kunci singkat:</em> Injeksi: $B_i = 10/(0{,}3\times 200) \approx 0{,}167\text{ T}$; puncak: $B_f \approx 1{,}67\text{ T}$. <em>Latihan:</em> Berapa medan puncak bila energi dinaikkan ke $pc = 450\text{ GeV}$ pada cincin sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip dasar sinkrotron tanpa mengulas magnet superkonduktor NbTi (Bab 7).</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan langsung menuju <em>Rantai injektor bertingkat (<em>injector complex</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira frekuensi RF sinkrotron proton energi menengah selalu konstan sepanjang ramp energi.</p>

  </details>

  <details>
  <summary><h3>B. Rantai injektor bertingkat (<em>injector complex</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami alasan collider raksasa memakai rangkaian pra-akselerator berurutan sebelum cincin utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami alasan collider raksasa memakai rangkaian pra-akselerator berurutan sebelum cincin utama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rantai injektor bertingkat (<em>injector complex</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan arsitektur injektor.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyuntikkan partikel energi sangat rendah langsung ke cincin collider superkonduktor berdiameter kilometer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Magnet sinkrotron tidak dapat beroperasi baik di bawah rasio $B_{min}/B_{max}$ tertentu akibat remanensi besi dan arus eddy; karenanya LHC menyuntikkan berkas bertahap: Linac4 $\to$ PSB $\to$ PS $\to$ SPS ($450\text{ GeV}$) $\to$ LHC ($6{,}8\text{ TeV}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek batas rentang dinamis medan magnet ($B_{max}/B_{min} \approx 15\text{–}20$); 2. Susun tahap akselerator berurutan; 3. Evaluasi pencocokan emittance antar-cincin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada LHC, proton disuntikkan dari SPS pada $E_i = 450\text{ GeV}$ dan dipercepat hingga $E_f = 6.800\text{ GeV}$. Hitung rasio kenaikan medan $B_{max}/B_{min}$ di cincin LHC! <em>Kunci singkat:</em> $6.800 / 450 \approx 15{,}1\times$ (rentang ideal bagi magnet superkonduktor!). <em>Latihan:</em> Berapa kali rasio kenaikan medan jika LHC disuntikkan langsung dari energi $50\text{ MeV}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan arsitektur injektor tanpa mengulas rincian kicker magnetik.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Mengapa sinkrotron mengunci radius orbit konstan $R$ saat energi naik</em> dengan penerapan di <em>Perbandingan cincin tetap (<em>fixed-target</em>) vs penumbuk (<em>collider</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Menyuntikkan partikel energi sangat rendah langsung ke cincin collider superkonduktor berdiameter kilometer.</p>

  </details>

  <details>
  <summary><h3>C. Perbandingan cincin tetap (<em>fixed-target</em>) vs penumbuk (<em>collider</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung perbedaan drastis energi pusat massa $\sqrt{s}$ antara eksperimen target diam dan collider.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan drastis energi pusat massa $\sqrt{s}$ antara eksperimen target diam dan collider.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbandingan cincin tetap (<em>fixed-target</em>) vs penumbuk (<em>collider</em>)</em>.</li><li>Pendalaman materi mengenai kinematika tabrakan ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira energi total yang tersedia untuk menciptakan partikel baru di target diam sama dengan seluruh energi berkas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada target diam, $\sqrt{s} \approx \sqrt{2 E_{beam} m_t c^2}$ (tumbuh $\propto \sqrt{E}$), sedangkan pada collider dua berkas identik bertabrakan berlawanan arah, $\sqrt{s} = 2 E_{beam}$ (tumbuh linier $\propto E$!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jenis skema tabrakan; 2. Hitung $\sqrt{s}$ masing-masing; 3. Hitung energi ekuivalen target diam yang diperlukan untuk menyamai collider.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan energi pusat massa $\sqrt{s}$ untuk dua berkas proton $E = 6{,}8\text{ TeV}$ yang bertabrakan di LHC vs satu berkas $6{,}8\text{ TeV}$ yang menumbuk proton diam ($m_p c^2 \approx 0{,}938\text{ GeV}$)! <em>Kunci singkat:</em> Collider: $\sqrt{s} = 13{,}6\text{ TeV}$; target diam: $\sqrt{s} \approx \sqrt{2\times 6.800 \times 0{,}938} \approx 113\text{ GeV}$ ($120\times$ lebih rendah!). <em>Latihan:</em> Berapa energi berkas target diam yang diperlukan agar mencapai $\sqrt{s} = 13{,}6\text{ TeV}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kinematika tabrakan ideal tanpa membahas kerugian laju kejadian luminositas.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Rantai injektor bertingkat (<em>injector complex</em>)</em> agar siap dipakai pada analisis <em>Perbedaan mendasar collider elektron-positron (LEP), proton-proton (LHC), dan ion berat (RHIC)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, High-Energy Collider Parameters</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi total yang tersedia untuk menciptakan partikel baru di target diam sama dengan seluruh energi berkas.</p>

  </details>

  <details>
  <summary><h3>D. Perbedaan mendasar collider elektron-positron (LEP), proton-proton (LHC), dan ion berat (RHIC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan keunggulan presisi lepton terhadap energi puncak hadron dan kerapatan energi ion berat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keunggulan presisi lepton terhadap energi puncak hadron dan kerapatan energi ion berat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbedaan mendasar collider elektron-positron (LEP), proton-proton (LHC), dan ion berat (RHIC)</em>.</li><li>Pendalaman materi mengenai ketiga kelas collider utama.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membandingkan energi nominal collider $pp$ langsung dengan $e^+e^-$ tanpa memperhitungkan fraksi momentum parton.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Collider $e^+e^-$ (LEP) memberi tabrakan bersih bebas struktur internal tetapi dibatasi radiasi sinkrotron; collider $pp$ (LHC) menekan radiasi sinkrotron sehingga mencapai $\text{TeV}$; collider ion berat (RHIC) menciptakan plasma kuark-gluon.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi massa partikel terhadap laju radiasi sinkrotron ($P \propto 1/m^4$); 2. Bedakan partikel elementer vs komposit (kuark-gluon); 3. Cocokkan tujuan fisika penemuan vs presisi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio laju kehilangan energi radiasi sinkrotron ($1/m^4$) antara elektron ($0{,}511\text{ MeV}$) dan proton ($938\text{ MeV}$) pada energi $E$ dan radius $\rho$ yang persis sama! <em>Kunci singkat:</em> $(938 / 0{,}511)^4 \approx (1.836)^4 \approx 1{,}14 \times 10^{13}$ kali lebih besar pada elektron! <em>Latihan:</em> Mengapa hal ini membuat LEP tidak dapat melewati $\sqrt{s} \approx 209\text{ GeV}$ di terowongan yang sama dengan LHC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan ketiga kelas collider utama tanpa menguraikan detail eksperimen ATLAS/CMS/ALICE.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Perbandingan cincin tetap (<em>fixed-target</em>) vs penumbuk (<em>collider</em>)</em> utuh, parameter di sini diteruskan ke <em>Keliling cincin, faktor pengisian (packing factor), dan energi puncak</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, High-Energy Collider Parameters</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan energi nominal collider $pp$ langsung dengan $e^+e^-$ tanpa memperhitungkan fraksi momentum parton.</p>

  </details>

  <details>
  <summary><h3>E. Keliling cincin, faktor pengisian (packing factor), dan energi puncak</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung hubungan keliling total terowongan $C$ dengan panjang efektif magnet dipol $2\pi\rho$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hubungan keliling total terowongan $C$ dengan panjang efektif magnet dipol $2\pi\rho$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keliling cincin, faktor pengisian (packing factor), dan energi puncak</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada geometri cincin utama.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung energi puncak dengan menyamakan seluruh keliling $C$ sebagai magnet dipol ($f_{fill} = 1{,}0$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keliling fisik cincin selalu lebih panjang dari $2\pi\rho$ karena adanya ruang lurus bagi rongga RF, kolimator, injeksi/ekstraksi, dan gua detektor besar (<em>filling factor</em> $f_{fill} = 2\pi\rho / C \approx 0{,}6\text{–}0{,}8$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan keliling terowongan $C$; 2. Evaluasi <em>filling factor</em> $f_{fill}$; 3. Hitung energi puncak $E_{maks} = 0{,}3 B \rho = 0{,}3 B (f_{fill} C / 2\pi)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>LHC memiliki keliling $C = 26{,}7\text{ km}$ dan <em>filling factor</em> dipol sekitar $f_{fill} \approx 0{,}66$ ($\rho \approx 2{,}80\text{ km}$). Hitung energi puncak proton bila seluruh dipol diganti dari $8{,}3\text{ T}$ menjadi $16\text{ T}$ (konsep FCC/HE-LHC)! <em>Kunci singkat:</em> $E = 0{,}3 \times 16 \times 2.800 \approx 13{,}4\text{ TeV}$ per berkas ($\sqrt{s} \approx 26{,}9\text{ TeV}$). <em>Latihan:</em> Hitung keliling kasar yang dibutuhkan FCC-hh ($100\text{ TeV}$ c.m., $50\text{ TeV}$/berkas) pada $B = 16\text{ T}$ dan $f_{fill} = 0{,}66$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada geometri cincin utama tanpa desain mekanis terowongan sipil.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbedaan mendasar collider elektron-positron (LEP), proton-proton (LHC), dan ion berat (RHIC)</em> dan mendasari keputusan pada <em>Persamaan Hill dan osilasi betatron di sekitar orbit acuan</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 4</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung energi puncak dengan menyamakan seluruh keliling $C$ sebagai magnet dipol ($f_{fill} = 1{,}0$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Dinamika Transversal Betatron dan Parameter Twiss</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dinamika Transversal Betatron dan Parameter Twiss melalui rangkaian materi: Persamaan Hill dan osilasi betatron di sekitar orbit acuan, Parameter Courant-Snyder ($\alpha, \beta, \gamma$) dan invariansi elips, Betatron tune ($Q$) dan bahaya garis resonansi, Dispersi $D(s)$ dan kromatisitas $\xi$ akibat sebaran momentum $\Delta p/p$, Apertur dinamis dan batas ruang hidup berkas.</p>

  <details>
  <summary><h3>A. Persamaan Hill dan osilasi betatron di sekitar orbit acuan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menuliskan persamaan gerak transversal partikel di medan fokus periodik $K(s)$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menuliskan persamaan gerak transversal partikel di medan fokus periodik $K(s)$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Persamaan Hill dan osilasi betatron di sekitar orbit acuan</em>.</li><li>Pendalaman materi mengenai persamaan linear Hill.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap ukuran berkas konstan di seluruh keliling cincin (seharusnya bernapas mengikuti $\sqrt{\beta(s)}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyimpangan transversal $x(s)$ dari orbit desain mematuhi persamaan Hill: $x''(s) + K(s) x(s) = 0$ dengan $K(s + C) = K(s)$ periodik sepanjang keliling cincin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis fungsi fokus periodik $K(s) = g(s)/(B\rho)$; 2. Gunakan solusi Courant-Snyder $x(s) = \sqrt{\varepsilon \beta(s)}\cos(\psi(s) + \phi_0)$; 3. Cek amplop maksimum berkas $\sigma_x(s) = \sqrt{\varepsilon\beta(s)}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah berkas memiliki emittance rms $\varepsilon = 2{,}0\text{ nm}\cdot\text{rad}$ dan fungsi beta pada suatu lokasi adalah $\beta = 50\text{ m}$, hitung ukuran berkas rms $\sigma_x = \sqrt{\varepsilon\beta}$! <em>Kunci singkat:</em> $\sigma_x = \sqrt{2\times 10^{-9} \times 50} = \sqrt{10^{-7}} \approx 0{,}316\text{ mm}$ ($316\,\mu\text{m}$). <em>Latihan:</em> Hitung ukuran berkas di titik interaksi (IP) ketika berkas difokuskan tajam menjadi $\beta^* = 0{,}5\text{ m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas persamaan linear Hill tanpa mengulas efek non-linear sextupol.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keliling cincin, faktor pengisian (packing factor), dan energi puncak</em>, uraian ini membuka jalan menuju <em>Parameter Courant-Snyder ($\alpha, \beta, \gamma$) dan invariansi elips</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 6 (Courant-Snyder &amp; Betatron)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran berkas konstan di seluruh keliling cincin (seharusnya bernapas mengikuti $\sqrt{\beta(s)}$).</p>

  </details>

  <details>
  <summary><h3>B. Parameter Courant-Snyder ($\alpha, \beta, \gamma$) dan invariansi elips</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggunakan identitas $\beta\gamma - \alpha^2 = 1$ untuk menggambarkan bentuk elips ruang fase.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan identitas $\beta\gamma - \alpha^2 = 1$ untuk menggambarkan bentuk elips ruang fase.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Parameter Courant-Snyder ($\alpha, \beta, \gamma$) dan invariansi elips</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan parameter Twiss 1D.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira divergensi berkas paling kecil terjadi di titik fokus ($\alpha = 0$); justru di titik fokus $\sigma_x$ minimum dan $\sigma_{x'}$ maksimum!.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Parameter Twiss didefinisikan $\alpha = -\frac{1}{2}\beta'(s)$, $\gamma = \frac{1+\alpha^2}{\beta}$; luas elips Courant-Snyder $\gamma x^2 + 2\alpha x x' + \beta x'^2 = \varepsilon$ bernilai konstan sepanjang cincin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi $\beta, \alpha, \gamma$ di titik acuan; 2. Cek identitas $\beta\gamma - \alpha^2 = 1$; 3. Hitung divergensi sudut $\sigma_{x'} = \sqrt{\varepsilon\gamma}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di titik interaksi (IP) yang merupakan titik fokus simetris ($\alpha^* = 0$), diketahui $\beta^* = 0{,}5\text{ m}$ dan $\varepsilon = 2{,}0\text{ nm}\cdot\text{rad}$. Hitung $\gamma^<em>$ dan divergensi sudut berkas $\sigma_{x'}^</em>$! <em>Kunci singkat:</em> $\gamma^* = 1/\beta^* = 2{,}0\text{ m}^{-1}$; $\sigma_{x'}^* = \sqrt{2\times 10^{-9} \times 2{,}0} \approx 63{,}2\,\mu\text{rad}$. <em>Latihan:</em> Hitung nilai $\beta(s)$ pada jarak $s = 5\text{ m}$ dari IP menggunakan $\beta(s) = \beta^* + s^2/\beta^*$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan parameter Twiss 1D tanpa kopling transversal $x$-$y$.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Persamaan Hill dan osilasi betatron di sekitar orbit acuan</em> dengan penerapan di <em>Betatron tune ($Q$) dan bahaya garis resonansi</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 6 (Courant-Snyder &amp; Betatron)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira divergensi berkas paling kecil terjadi di titik fokus ($\alpha = 0$); justru di titik fokus $\sigma_x$ minimum dan $\sigma_{x'}$ maksimum!</p>

  </details>

  <details>
  <summary><h3>C. Betatron tune ($Q$) dan bahaya garis resonansi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung jumlah osilasi betatron per putaran dan menghindari resonansi orde rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah osilasi betatron per putaran dan menghindari resonansi orde rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Betatron tune ($Q$) dan bahaya garis resonansi</em>.</li><li>Pendalaman materi mengenai tune linear dan resonansi orde rendah.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih nilai tune berupa bilangan bulat persis (memicu ketidakstabilan dipol di satu putaran).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tune betatron $Q = \frac{1}{2\pi}\oint \frac{ds}{\beta(s)}$ mengukur banyaknya osilasi penuh tiap satu keliling cincin; kondisi resonansi $m Q_x + n Q_y = p$ menyebabkan amplitudo berkas meledak dan hilang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Integrasikan $1/\beta(s)$ sepanjang keliling cincin; 2. Cek apakah bagian desimal $Q$ jauh dari pecahan sederhana ($1/2, 1/3, 1/4$); 3. Plot titik kerja pada <em>tune diagram</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>LHC beroperasi pada titik kerja tune desain $Q_x \approx 64{,}31$ dan $Q_y \approx 59{,}32$. Berapa jumlah osilasi betatron penuh yang dilakukan proton tiap $1$ putaran, dan jauh dari resonansi integer/half-integer mana? <em>Kunci singkat:</em> Sekitar $64$ osilasi horizontal dan $59$ vertikal; bagian pecahan $\sim 0{,}31$ aman berada di antara resonansi $1/4$ ($0{,}25$) dan $1/3$ ($0{,}333$). <em>Latihan:</em> Apa risiko jika $Q_x$ bergeser tepat ke nilai $64{,}50$ (resonansi <em>half-integer</em>)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas tune linear dan resonansi orde rendah tanpa mengulas resonansi non-linear orde tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Parameter Courant-Snyder ($\alpha, \beta, \gamma$) dan invariansi elips</em> agar siap dipakai pada analisis <em>Dispersi $D(s)$ dan kromatisitas $\xi$ akibat sebaran momentum $\Delta p/p$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 6 (Courant-Snyder &amp; Betatron)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nilai tune berupa bilangan bulat persis (memicu ketidakstabilan dipol di satu putaran).</p>

  </details>

  <details>
  <summary><h3>D. Dispersi $D(s)$ dan kromatisitas $\xi$ akibat sebaran momentum $\Delta p/p$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung pergeseran orbit akibat beda momentum serta perlunya magnet sextupol korektor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pergeseran orbit akibat beda momentum serta perlunya magnet sextupol korektor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dispersi $D(s)$ dan kromatisitas $\xi$ akibat sebaran momentum $\Delta p/p$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kromatisitas orde satu.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasang sextupol korektor kromatisitas di area bebas dispersi ($D(s)=0$) sehingga koreksi tidak bekerja.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel bermomentum $p + \Delta p$ mengikuti orbit tergeser $x_D = D(s)\frac{\Delta p}{p}$; selain itu perubahan kekuatan kuadrupol menyebabkan pergeseran tune $\Delta Q = \xi \frac{\Delta p}{p}$ (kromatisitas).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi fungsi dispersi $D(s)$ di busur (arc); 2. Hitung pergeseran orbit untuk $\Delta p/p$ maksimum; 3. Pasang sextupol di area dispersi tinggi untuk mengoreksi kromatisitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di busur sebuah sinkrotron, dispersi adalah $D = 2{,}0\text{ m}$ dan sebaran momentum berkas $\Delta p/p = 10^{-3}$. Hitung pergeseran posisi orbit transversal $x_D$! <em>Kunci singkat:</em> $x_D = 2{,}0 \times 10^{-3} = 2{,}0\text{ mm}$. <em>Latihan:</em> Jika kromatisitas alami adalah $\xi = -100$ dan $\Delta p/p = 10^{-3}$, berapa besar pergeseran tune $\Delta Q$ yang terjadi tanpa sextupol?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kromatisitas orde satu tanpa analisis <em>dynamic aperture</em> non-linear.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Betatron tune ($Q$) dan bahaya garis resonansi</em> utuh, parameter di sini diteruskan ke <em>Apertur dinamis dan batas ruang hidup berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 6 (Courant-Snyder &amp; Betatron)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang sextupol korektor kromatisitas di area bebas dispersi ($D(s)=0$) sehingga koreksi tidak bekerja.</p>

  </details>

  <details>
  <summary><h3>E. Apertur dinamis dan batas ruang hidup berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami batas radius maksimum tempat partikel tetap stabil dalam medan magnet non-linear.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batas radius maksimum tempat partikel tetap stabil dalam medan magnet non-linear.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Apertur dinamis dan batas ruang hidup berkas</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan konsep dynamic aperture.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengasumsikan seluruh partikel yang tidak menyentuh dinding pipa fisik pasti tetap stabil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari apertur fisik (diameter pipa vakum), <em>dynamic aperture</em> dibatasi oleh ketidakstabilan non-linear dari sextupol dan kesalahan harmonik dipol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan pelacakan partikel ribuan hingga jutaan putaran (<em>tracking</em>); 2. Tentukan radius awal terbesar yang tetap bertahan; 3. Pastikan apertur dinamis jauh melebihi ukuran berkas ($> 6\text{–}10\,\sigma$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ukuran berkas rms di busur adalah $\sigma_x = 0{,}5\text{ mm}$ dan apertur fisik pipa berjari-jari $20\text{ mm}$, namun apertur dinamis akibat galat multipol hanya $4\text{ mm}$, berapa $\sigma$ batas stabilitas berkas? <em>Kunci singkat:</em> $4 / 0{,}5 = 8\,\sigma$ (cukup ketat dibanding standar $10\text{–}12\,\sigma$). <em>Latihan:</em> Apa risiko jika <em>dynamic aperture</em> menyusut hingga $3\,\sigma$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan konsep dynamic aperture tanpa menjalankan simulasi symplectic tracking.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Dispersi $D(s)$ dan kromatisitas $\xi$ akibat sebaran momentum $\Delta p/p$</em> dan mendasari keputusan pada <em>Faktor pemadatan momentum ($\alpha_c$) dan <em>slip factor</em> ($\eta$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 6 (Courant-Snyder &amp; Betatron)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan seluruh partikel yang tidak menyentuh dinding pipa fisik pasti tetap stabil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Dinamika Longitudinal, Osilasi Sinkrotron, dan Energi Transisi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Dinamika Longitudinal, Osilasi Sinkrotron, dan Energi Transisi melalui rangkaian materi: Faktor pemadatan momentum ($\alpha_c$) dan <em>slip factor</em> ($\eta$), Melintasi energi transisi (<em>transition crossing</em>), Angka harmonik $h$, frekuensi RF, dan <em>bunch spacing</em>, Perolehan energi per putaran dan laju kenaikan medan (<em>ramp rate</em>), Frekuensi sinkrotron ($Q_s$) dan stabilitas <em>RF bucket</em>.</p>

  <details>
  <summary><h3>A. Faktor pemadatan momentum ($\alpha_c$) dan <em>slip factor</em> ($\eta$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung hubungan perubahan panjang lintasan orbit terhadap perubahan momentum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung hubungan perubahan panjang lintasan orbit terhadap perubahan momentum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Faktor pemadatan momentum ($\alpha_c$) dan <em>slip factor</em> ($\eta$)</em>.</li><li>Pendalaman materi mengenai slip factor standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira di atas energi transisi partikel berenergi lebih tinggi tetap berputar lebih cepat mengelilingi cincin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor <em>momentum compaction</em> didefinisikan $\alpha_c = \frac{\Delta C / C}{\Delta p / p} \approx 1/Q_x^2$; <em>slip factor</em> adalah $\eta = \alpha_c - \frac{1}{\gamma^2}$ yang berubah tanda di energi transisi $\gamma_{tr} = 1/\sqrt{\alpha_c}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\alpha_c$ dari kisi FODO; 2. Tentukan energi transisi $\gamma_{tr} = 1/\sqrt{\alpha_c}$; 3. Bandingkan energi operasi $\gamma$ terhadap $\gamma_{tr}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah cincin sinkrotron proton memiliki $\alpha_c = 3{,}2\times 10^{-4}$ (mendekati nilai LHC). Hitung $\gamma_{tr}$ dan energi transisi proton $E_{tr} = \gamma_{tr} m_p c^2$! <em>Kunci singkat:</em> $\gamma_{tr} = 1/\sqrt{3{,}2\times 10^{-4}} \approx 55{,}9$; $E_{tr} \approx 55{,}9 \times 0{,}938 \approx 52{,}4\text{ GeV}$. <em>Latihan:</em> Pada energi injeksi LHC $450\text{ GeV}$, apakah proton berada di <em>bawah</em> atau di <em>atas</em> energi transisi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas slip factor standar tanpa membahas desain <em>imaginary $\gamma_{tr}$</em> khusus.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Apertur dinamis dan batas ruang hidup berkas</em>, uraian ini membuka jalan menuju <em>Melintasi energi transisi (<em>transition crossing</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 8 (Longitudinal Dynamics &amp; Transition)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira di atas energi transisi partikel berenergi lebih tinggi tetap berputar lebih cepat mengelilingi cincin.</p>

  </details>

  <details>
  <summary><h3>B. Melintasi energi transisi (<em>transition crossing</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa fase stabil gelombang RF wajib melompat dari lereng naik ke lereng turun.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa fase stabil gelombang RF wajib melompat dari lereng naik ke lereng turun.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Melintasi energi transisi (<em>transition crossing</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip pergeseran fase transisi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa melakukan loncatan fase RF saat melintasi energi transisi sehingga seluruh bunch hancur terpencar.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah $\gamma_{tr}$ ($\eta < 0$), fase sinkron stabil berada di lereng <em>naik</em> RF (sama seperti linac); di atas $\gamma_{tr}$ ($\eta > 0$), partikel lebih cepat justru menempuh lintasan lebih panjang sehingga fase stabil pindah ke lereng <em>turun</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau nilai $\gamma(t)$ mendekati $\gamma_{tr}$; 2. Lakukan <em>phase jump</em> cepat tepat saat melewati transisi; 3. Hindari pelebaran longitudinal dan kehilangan berkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah proton berada di <em>atas</em> energi transisi ($\eta > 0$) dan memiliki energi sedikit lebih tinggi daripada partikel sinkron ($\Delta E > 0$), apakah waktu putarannya lebih panjang atau lebih singkat? <em>Kunci singkat:</em> Lebih panjang (karena efek perpanjangan lintasan mendominasi kenaikan kecepatan $\beta \approx 1$). <em>Latihan:</em> Mengapa LHC tidak mengalami <em>transition crossing</em> di cincin utamanya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip pergeseran fase transisi tanpa membahas <em>gamma-t jump</em> kuadrupol.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Faktor pemadatan momentum ($\alpha_c$) dan <em>slip factor</em> ($\eta$)</em> dengan penerapan di <em>Angka harmonik $h$, frekuensi RF, dan <em>bunch spacing</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 8 (Longitudinal Dynamics &amp; Transition)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa melakukan loncatan fase RF saat melintasi energi transisi sehingga seluruh bunch hancur terpencar.</p>

  </details>

  <details>
  <summary><h3>C. Angka harmonik $h$, frekuensi RF, dan <em>bunch spacing</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menentukan jumlah maksimum slot bunch yang dapat mengisi keliling cincin.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan jumlah maksimum slot bunch yang dapat mengisi keliling cincin.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Angka harmonik $h$, frekuensi RF, dan <em>bunch spacing</em></em>.</li><li>Pendalaman materi mengenai struktur bunch longitudinal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan angka harmonik non-integer sehingga fase berkas selalu meleset tiap satu putaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar berkas tetap sinkron dengan rongga RF, berlaku $f_{RF} = h f_{rev}$ dengan $h$ adalah bilangan bulat (angka harmonik) yang juga merupakan jumlah maksimum posisi <em>bucket</em> RF di sepanjang cincin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung frekuensi putar $f_{rev} = \beta c / C$; 2. Pilih frekuensi rongga RF $f_{RF}$; 3. Evaluasi $h = f_{RF}/f_{rev}$ dan jarak waktu antar-bunch.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>LHC memiliki keliling $C = 26{,}659\text{ km}$ ($\beta \approx 1$, $f_{rev} \approx 11{,}245\text{ kHz}$) dan frekuensi RF $f_{RF} = 400{,}79\text{ MHz}$. Hitung angka harmonik $h$ dan jarak waktu antar-bucket RF! <em>Kunci singkat:</em> $h = 400{,}79\times 10^6 / 11{,}245\times 10^3 \approx 35.640$ bucket; jarak $= 1/400{,}79\text{ MHz} \approx 2{,}5\text{ ns}$ (bunch diisi tiap $10$ bucket $= 25\text{ ns}$!). <em>Latihan:</em> Hitung jarak spasial fisik di antara dua bunch yang terpisah waktu $25\text{ ns}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas struktur bunch longitudinal tanpa menguraikan <em>abort gap</em> ekstraksi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Melintasi energi transisi (<em>transition crossing</em>)</em> agar siap dipakai pada analisis <em>Perolehan energi per putaran dan laju kenaikan medan (<em>ramp rate</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 8 (Longitudinal Dynamics &amp; Transition)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan angka harmonik non-integer sehingga fase berkas selalu meleset tiap satu putaran.</p>

  </details>

  <details>
  <summary><h3>D. Perolehan energi per putaran dan laju kenaikan medan (<em>ramp rate</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung waktu yang dibutuhkan untuk menaikkan energi berkas dari injeksi ke puncak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu yang dibutuhkan untuk menaikkan energi berkas dari injeksi ke puncak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perolehan energi per putaran dan laju kenaikan medan (<em>ramp rate</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini menghitung ramp rata-rata.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan induktansi raksasa magnet dipol superkonduktor yang membatasi laju ramp $dB/dt$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju kenaikan energi adalah $dE/dt = f_{rev} \cdot q V_0 \sin\phi_s$ (atau $\cos\phi_s$ sesuai konvensi); karena $B(t)$ mengikuti $p(t)$, laju ramp dipol $dB/dt$ membatasi kecepatan akselerasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi perolehan energi per putaran $\Delta E_{rev}$; 2. Kalikan $f_{rev}$ untuk mendapat laju $dE/dt$; 3. Hitung durasi ramp $T_{ramp} = (E_f - E_i)/(dE/dt)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di LHC ($f_{rev} \approx 11{,}2\text{ kHz}$), proton dipercepat dari $450\text{ GeV}$ ke $6.800\text{ GeV}$ ($\Delta E = 6{,}35\text{ TeV}$) dalam waktu sekitar $20$ menit ($1.200\text{ s}$). Berapa rata-rata tambahan energi per putaran? <em>Kunci singkat:</em> Total putaran $= 1.200 \times 11.200 \approx 1{,}34\times 10^7$; $\Delta E_{rev} \approx 6{,}35\times 10^{12} / 1{,}34\times 10^7 \approx 474\text{ keV}$/putaran! <em>Latihan:</em> Berapa total tegangan RF puncak terpasang agar ramp tetap stabil di dalam bucket?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung ramp rata-rata tanpa memasukkan kurva parabolik <em>snapback</em> magnet.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Angka harmonik $h$, frekuensi RF, dan <em>bunch spacing</em></em> utuh, parameter di sini diteruskan ke <em>Frekuensi sinkrotron ($Q_s$) dan stabilitas <em>RF bucket</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 8 (Longitudinal Dynamics &amp; Transition)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan induktansi raksasa magnet dipol superkonduktor yang membatasi laju ramp $dB/dt$.</p>

  </details>

  <details>
  <summary><h3>E. Frekuensi sinkrotron ($Q_s$) dan stabilitas <em>RF bucket</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung periode osilasi longitudinal partikel di sekitar fase sinkron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung periode osilasi longitudinal partikel di sekitar fase sinkron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Frekuensi sinkrotron ($Q_s$) dan stabilitas <em>RF bucket</em></em>.</li><li>Pendalaman materi mengenai osilasi sinkrotron sudut kecil.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira partikel berosilasi longitudinal secepat osilasi transversal betatron.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel yang sedikit menyimpang dari fase sinkron berosilasi maju-mundur secara longitudinal dengan tune sinkrotron $Q_s = \sqrt{\frac{h |\eta| e V_{RF} |\cos\phi_s|}{2\pi \beta^2 E}} \ll 1$ (jauh lebih lambat daripada tune betatron).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi $Q_s$ dari tegangan RF dan $\eta$; 2. Bandingkan $Q_s$ terhadap $Q_x$ (biasanya $Q_s \sim 10^{-3}$); 3. Pastikan luas <em>emittance longitudinal</em> berkas muat di dalam <em>RF bucket</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk suatu sinkrotron dengan $h = 35.640$, $\eta = 3{,}2\times 10^{-4}$, $eV_{RF} = 16\text{ MeV}$, $\cos\phi_s \approx 1$, dan $E = 6.800\text{ GeV}$ ($\beta = 1$), hitung estimasi tune sinkrotron $Q_s$! <em>Kunci singkat:</em> $Q_s = \sqrt{(35640 \times 3{,}2\times 10^{-4} \times 16) / (2\pi \times 6{,}8\times 10^6)} \approx \sqrt{4{,}27\times 10^{-6}} \approx 0{,}0021$. <em>Latihan:</em> Berapa putaran penuh yang diperlukan untuk menyelesaikan satu periode osilasi sinkrotron ($1/Q_s$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan osilasi sinkrotron sudut kecil tanpa mengulas pelebaran non-linear separatrix.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perolehan energi per putaran dan laju kenaikan medan (<em>ramp rate</em>)</em> dan mendasari keputusan pada <em>Kehilangan energi per putaran $U_0 = \frac{C_\gamma E^4}{\rho}$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 8 (Longitudinal Dynamics &amp; Transition)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira partikel berosilasi longitudinal secepat osilasi transversal betatron.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Radiasi Sinkrotron dan Peredaman Berkas (LEP vs LHC)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Radiasi Sinkrotron dan Peredaman Berkas (LEP vs LHC) melalui rangkaian materi: Kehilangan energi per putaran $U_0 = \frac{C_\gamma E^4}{\rho}$, Total daya radiasi sinkrotron dan beban termal dinding kriogenik, Energi foton kritis $\varepsilon_c = \frac{3}{2}\frac{\hbar c \gamma^3}{\rho}$, Peredaman radiasi (<em>radiation damping</em>) dan emittance kesetimbangan, Pemanfaatan positif: sumber cahaya sinkrotron dan <em>undulator</em>.</p>

  <details>
  <summary><h3>A. Kehilangan energi per putaran $U_0 = \frac{C_\gamma E^4}{\rho}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung rugi energi radiasi sinkrotron untuk elektron dan proton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rugi energi radiasi sinkrotron untuk elektron dan proton.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kehilangan energi per putaran $U_0 = \frac{C_\gamma E^4}{\rho}$</em>.</li><li>Pendalaman materi mengenai subbab ini menghitung rugi energi per putaran rata-rata.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa bahwa ketergantungan $E^4$ membuat kenaikan energi $10\%$ saja menaikkan daya rugi radiasi hingga $+46\%$!.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel bermuatan yang dibelokkan memancarkan radiasi sinkrotron dengan rugi per putaran $U_0 = C_\gamma E^4 / \rho$, dengan $C_\gamma = 8{,}85\times 10^{-5}\text{ m/GeV}^3$ bagi elektron dan $7{,}78\times 10^{-18}\text{ m/GeV}^3$ bagi proton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih konstanta $C_\gamma$ sesuai jenis partikel; 2. Pangkat-empatkan energi $E$ dalam $\text{GeV}$; 3. Bagi dengan radius lengkung dipol $\rho$ ($\text{m}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kehilangan energi per putaran $U_0$ pada $\rho = 2.800\text{ m}$ antara elektron LEP ($E = 100\text{ GeV}$) dan proton LHC ($E = 6.800\text{ GeV}$)! <em>Kunci singkat:</em> Elektron LEP: $U_0 = 8{,}85\times 10^{-5} \times 100^4 / 2.800 \approx 3{,}16\text{ GeV}$/putaran! Proton LHC: $7{,}78\times 10^{-18} \times 6800^4 / 2800 \approx 5{,}9\text{ keV}$/putaran! <em>Latihan:</em> Hitung $U_0$ untuk elektron bila energi LEP dinaikkan ke $104{,}5\text{ GeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung rugi energi per putaran rata-rata tanpa membahas spektrum foton kritis.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Frekuensi sinkrotron ($Q_s$) dan stabilitas <em>RF bucket</em></em>, uraian ini membuka jalan menuju <em>Total daya radiasi sinkrotron dan beban termal dinding kriogenik</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 11 (Synchrotron Radiation)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa bahwa ketergantungan $E^4$ membuat kenaikan energi $10\%$ saja menaikkan daya rugi radiasi hingga $+46\%$!</p>

  </details>

  <details>
  <summary><h3>B. Total daya radiasi sinkrotron dan beban termal dinding kriogenik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung daya MW radiasi sinkrotron yang wajib disuplai ulang oleh sistem RF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya MW radiasi sinkrotron yang wajib disuplai ulang oleh sistem RF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Total daya radiasi sinkrotron dan beban termal dinding kriogenik</em>.</li><li>Pendalaman materi mengenai neraca daya radiasi total.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membiarkan radiasi sinkrotron LHC langsung menabrak kumparan superkonduktor $1{,}9\text{ K}$ tanpa perisai <em>beam screen</em> $5\text{–}20\text{ K}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total daya radiasi sebuah berkas berarus $I$ adalah $P_{SR} = I \cdot U_0 / e$; seluruh daya ini terbuang menjadi panas foton di dinding pipa vakum dan <em>beam screen</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $U_0$ per putaran; 2. Kalikan arus berkas total $I$; 3. Evaluasi kapasitas pendinginan termal dan kebutuhan RF.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah collider elektron memiliki arus berkas $I = 5\text{ mA}$ dan rugi $U_0 = 3{,}0\text{ GeV}$/putaran. Hitung daya radiasi sinkrotron $P_{SR}$ yang wajib dikompensasi sistem RF! <em>Kunci singkat:</em> $P_{SR} = 0{,}005 \times 3{,}0\times 10^9 = 15\text{ MW}$! <em>Latihan:</em> Bandingkan dengan daya radiasi proton LHC ($I \approx 0{,}58\text{ A}, U_0 \approx 6\text{ keV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas neraca daya radiasi total tanpa merancang absorber foton tembaga.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kehilangan energi per putaran $U_0 = \frac{C_\gamma E^4}{\rho}$</em> dengan penerapan di <em>Energi foton kritis $\varepsilon_c = \frac{3}{2}\frac{\hbar c \gamma^3}{\rho}$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 11 (Synchrotron Radiation)</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan radiasi sinkrotron LHC langsung menabrak kumparan superkonduktor $1{,}9\text{ K}$ tanpa perisai <em>beam screen</em> $5\text{–}20\text{ K}$.</p>

  </details>

  <details>
  <summary><h3>C. Energi foton kritis $\varepsilon_c = \frac{3}{2}\frac{\hbar c \gamma^3}{\rho}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menentukan energi karakteristik sinar-X yang dipancarkan oleh berkas elektron/proton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan energi karakteristik sinar-X yang dipancarkan oleh berkas elektron/proton.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Energi foton kritis $\varepsilon_c = \frac{3}{2}\frac{\hbar c \gamma^3}{\rho}$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada definisi $\varepsilon_c$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan rumus $\gamma^3$ tanpa mengecek apakah satuannya $\text{eV}$ atau $\text{MeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Separuh total daya radiasi sinkrotron berada di bawah energi kritis $\varepsilon_c$ dan separuh di atasnya; spektrum meluas dari inframerah hingga sinar-X keras.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\gamma = E/(mc^2)$; 2. Masukkan ke rumus $\varepsilon_c$; 3. Gunakan untuk merancang perisai timbal pipa vakum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi foton kritis $\varepsilon_c$ bagi proton LHC ($E = 6.800\text{ GeV}$, $\gamma \approx 7.247$, $\rho = 2.800\text{ m}$, $\hbar c \approx 197{,}3\text{ eV}\cdot\text{nm}$)! <em>Kunci singkat:</em> $\varepsilon_c = 1{,}5 \times (197{,}3\times 10^{-9}\text{ eV}\cdot\text{m}) \times 7247^3 / 2800 \approx 40{,}2\text{ eV}$ (ultraviolet ekstrem!). <em>Latihan:</em> Mengapa foton kritis LEP ($100\text{ GeV}$ elektron) jauh lebih berbahaya (mencapai ratusan $\text{keV}$ sinar-X)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada definisi $\varepsilon_c$ tanpa mengintegrasikan fungsi Bessel $K_{5/3}$.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Total daya radiasi sinkrotron dan beban termal dinding kriogenik</em> agar siap dipakai pada analisis <em>Peredaman radiasi (<em>radiation damping</em>) dan emittance kesetimbangan</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 11 (Synchrotron Radiation)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus $\gamma^3$ tanpa mengecek apakah satuannya $\text{eV}$ atau $\text{MeV}$.</p>

  </details>

  <details>
  <summary><h3>D. Peredaman radiasi (<em>radiation damping</em>) dan emittance kesetimbangan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana emisi foton sekaligus eksitasi kuantum menentukan ukuran berkas alami elektron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana emisi foton sekaligus eksitasi kuantum menentukan ukuran berkas alami elektron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peredaman radiasi (<em>radiation damping</em>) dan emittance kesetimbangan</em>.</li><li>Pendalaman materi mengenai peredaman klasik-kuantum secara konseptual.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira efek redaman radiasi selalu menguntungkan tanpa batas (eksitasi kuantum menetapkan batas bawah emittance).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada cincin elektron, emisi foton meredam osilasi transversal dan longitudinal (<em>damping time</em> $\tau \sim \text{ms}$), sedangkan hentakan balik kuantum foton memicu eksitasi; keseimbangan keduanya menghasilkan emittance stabil kecil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu redaman $\tau \approx E T_0 / U_0$; 2. Evaluasi keseimbangan eksitasi kuantum; 3. Amati perbedaannya dengan proton (hampir nol redaman!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di LEP ($E = 100\text{ GeV}$, $U_0 = 3{,}16\text{ GeV}$, periode putar $T_0 \approx 89\,\mu\text{s}$), hitung waktu redaman radiasi kasar $\tau = E T_0 / U_0$! <em>Kunci singkat:</em> $\tau \approx (100 / 3{,}16) \times 89\,\mu\text{s} \approx 2{,}8\text{ ms}$ (sekitar $32$ putaran!). <em>Latihan:</em> Mengapa berkas proton LHC tidak pernah menyusut alami akibat radiasi sinkrotron selama penyimpanan $10$ jam?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas peredaman klasik-kuantum secara konseptual tanpa menghitung integral radiasi $I_1\text{–}I_5$.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Energi foton kritis $\varepsilon_c = \frac{3}{2}\frac{\hbar c \gamma^3}{\rho}$</em> utuh, parameter di sini diteruskan ke <em>Pemanfaatan positif: sumber cahaya sinkrotron dan <em>undulator</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 11 (Synchrotron Radiation)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira efek redaman radiasi selalu menguntungkan tanpa batas (eksitasi kuantum menetapkan batas bawah emittance).</p>

  </details>

  <details>
  <summary><h3>E. Pemanfaatan positif: sumber cahaya sinkrotron dan <em>undulator</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali bagaimana sifat radiasi yang merugikan collider justru menjadi tulang punggung riset sinar-X.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali bagaimana sifat radiasi yang merugikan collider justru menjadi tulang punggung riset sinar-X.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pemanfaatan positif: sumber cahaya sinkrotron dan <em>undulator</em></em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan prinsip sumber cahaya sinkrotron.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan rumus <em>undulator</em> untuk <em>wiggler</em> ber-$K$ besar ($K \gg 1$) yang menghasilkan spektrum kontinu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fasilitas sumber cahaya sinkrotron memakai magnet periodik (<em>wiggler</em> dan <em>undulator</em>) untuk menghasilkan sinar-X ber-kecerahan ekstrem bagi kristalografi protein, baterai, dan material maju.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan panjang gelombang target sinar-X; 2. Pilih periode undulator $\lambda_u$ dan parameter $K$; 3. Hitung $\lambda = \frac{\lambda_u}{2\gamma^2}(1 + K^2/2)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah fasilitas cahaya elektron $E = 3{,}0\text{ GeV}$ ($\gamma \approx 5.871$) memakai undulator berperiode $\lambda_u = 20\text{ mm}$ dengan $K = 1{,}0$. Hitung panjang gelombang sinar-X fundamental yang dihasilkan! <em>Kunci singkat:</em> $\lambda = (0{,}020 \times 1{,}5) / (2 \times 5871^2) \approx 4{,}35\times 10^{-10}\text{ m} = 0{,}435\text{ nm}$ ($4{,}35\,\text{\AA}$). <em>Latihan:</em> Hitung energi foton sinar-X dalam $\text{keV}$ ($E \approx 1{,}24 / \lambda\,[\text{nm}]$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan prinsip sumber cahaya sinkrotron tanpa mengulas <em>Free-Electron Laser</em> (FEL).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Peredaman radiasi (<em>radiation damping</em>) dan emittance kesetimbangan</em> dan mendasari keputusan pada <em>Definisi luminositas seketika ($\mathcal{L}$) dan laju kejadian ($\dot{N} = \mathcal{L}\sigma$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 11 (Synchrotron Radiation)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus <em>undulator</em> untuk <em>wiggler</em> ber-$K$ besar ($K \gg 1$) yang menghasilkan spektrum kontinu.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Luminositas Collider dan Laju Kejadian Fisika</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Luminositas Collider dan Laju Kejadian Fisika melalui rangkaian materi: Definisi luminositas seketika ($\mathcal{L}$) dan laju kejadian ($\dot{N} = \mathcal{L}\sigma$), Rumus luminositas dua bunch Gaussian bertabrakan langsung, Pengurangan luminositas akibat sudut silang (<em>crossing angle</em>) dan <em>hourglass</em>, Efek <em>beam-beam</em> dan batas maksimum <em>tune shift</em>, Luminositas terintegrasi, <em>pile-up</em>, dan <em>burn-off</em> berkas.</p>

  <details>
  <summary><h3>A. Definisi luminositas seketika ($\mathcal{L}$) dan laju kejadian ($\dot{N} = \mathcal{L}\sigma$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghubungkan parameter berkas collider dengan peluang menemukan partikel langka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan parameter berkas collider dengan peluang menemukan partikel langka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Definisi luminositas seketika ($\mathcal{L}$) dan laju kejadian ($\dot{N} = \mathcal{L}\sigma$)</em>.</li><li>Pendalaman materi mengenai definisi dasar luminositas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencampuradukkan satuan $\text{m}^{-2}\text{s}^{-1}$ dengan $\text{cm}^{-2}\text{s}^{-1}$ (beda faktor $10^4$!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju suatu proses fisika berpenampang lintang $\sigma$ diberikan oleh $\dot{N} = \mathcal{L} \sigma$; satuan baku luminositas adalah $\text{cm}^{-2}\text{s}^{-1}$ (dan penampang lintang dalam <em>barn</em>, $1\text{ b} = 10^{-24}\text{ cm}^2$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi $\sigma$ ke $\text{cm}^2$; 2. Kalikan dengan luminositas $\mathcal{L}$; 3. Integrasikan terhadap waktu untuk mendapat luminositas terintegrasi $\int \mathcal{L}\,dt$ ($\text{fb}^{-1}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika LHC berjalan pada $\mathcal{L} = 2\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$ dan produksi boson Higgs memiliki penampang lintang sekitar $\sigma_H \approx 50\text{ pb}$ ($50\times 10^{-36}\text{ cm}^2$), berapa boson Higgs yang tercipta per detik? <em>Kunci singkat:</em> $\dot{N} = 2\times 10^{34} \times 50\times 10^{-36} = 1{,}0$ boson Higgs/detik! <em>Latihan:</em> Berapa total boson Higgs tercipta dalam $1$ juta detik operasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas definisi dasar luminositas tanpa mengulas faktor efisiensi detektor/trigger.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pemanfaatan positif: sumber cahaya sinkrotron dan <em>undulator</em></em>, uraian ini membuka jalan menuju <em>Rumus luminositas dua bunch Gaussian bertabrakan langsung</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, High-Energy Collider Parameters</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan satuan $\text{m}^{-2}\text{s}^{-1}$ dengan $\text{cm}^{-2}\text{s}^{-1}$ (beda faktor $10^4$!).</p>

  </details>

  <details>
  <summary><h3>B. Rumus luminositas dua bunch Gaussian bertabrakan langsung</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung $\mathcal{L}$ dari jumlah partikel per bunch, frekuensi tabrakan, dan ukuran berkas $\sigma_x^<em>, \sigma_y^</em>$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\mathcal{L}$ dari jumlah partikel per bunch, frekuensi tabrakan, dan ukuran berkas $\sigma_x^<em>, \sigma_y^</em>$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rumus luminositas dua bunch Gaussian bertabrakan langsung</em>.</li><li>Pendalaman materi mengenai tabrakan <em>head-on</em> ideal sebelum memasukkan koreksi sudut silang di subbab C.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai faktor $2\pi$ alih-alih $4\pi$ pada penyebut rumus luminositas dua bunch Gaussian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk tabrakan lurus (<em>head-on</em>) dengan $n_b$ bunch masing-masing berisi $N_1, N_2$ partikel: $\mathcal{L} = \frac{f_{rev} n_b N_1 N_2}{4\pi \sigma_x^* \sigma_y^*}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi $\sigma_x^<em>, \sigma_y^</em>$ ke $\text{cm}$; 2. Kalikan $f_{rev} n_b N_1 N_2$; 3. Bagi dengan $4\pi \sigma_x^* \sigma_y^*$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung $\mathcal{L}$ LHC dengan $f_{rev} = 11{,}2\text{ kHz}$, $n_b = 2.800$, $N_1 = N_2 = 1{,}15\times 10^{11}$, dan $\sigma_x^* = \sigma_y^* = 16\,\mu\text{m}$ ($1{,}6\times 10^{-3}\text{ cm}$)! <em>Kunci singkat:</em> Pembilang $\approx 4{,}15\times 10^{29}$; penyebut $= 4\pi (1{,}6\times 10^{-3})^2 \approx 3{,}22\times 10^{-5}\text{ cm}^2$; sehingga $\mathcal{L} \approx 1{,}29\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$. <em>Latihan:</em> Berapa luminositas jika ukuran titik fokus $\sigma^*$ diperkecil separuhnya menjadi $8\,\mu\text{m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan tabrakan <em>head-on</em> ideal sebelum memasukkan koreksi sudut silang di subbab C.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Definisi luminositas seketika ($\mathcal{L}$) dan laju kejadian ($\dot{N} = \mathcal{L}\sigma$)</em> dengan penerapan di <em>Pengurangan luminositas akibat sudut silang (<em>crossing angle</em>) dan <em>hourglass</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 22 (Luminosity &amp; Beam-Beam)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai faktor $2\pi$ alih-alih $4\pi$ pada penyebut rumus luminositas dua bunch Gaussian.</p>

  </details>

  <details>
  <summary><h3>C. Pengurangan luminositas akibat sudut silang (<em>crossing angle</em>) dan <em>hourglass</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung faktor koreksi geometri $F$ ketika dua berkas bertemu dengan sudut $\theta_c$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor koreksi geometri $F$ ketika dua berkas bertemu dengan sudut $\theta_c$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengurangan luminositas akibat sudut silang (<em>crossing angle</em>) dan <em>hourglass</em></em>.</li><li>Pendalaman materi mengenai faktor geometris crossing angle.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan penurunan luminositas sudut silang saat mengevaluasi peningkatan fokus $\beta^*$ ekstrem.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sudut silang diperlukan agar bunch tak bertabrakan di luar IP (<em>parasitic collisions</em>), namun menurunkan luminositas sebesar faktor $F = \left(1 + \left(\frac{\theta_c \sigma_z}{2\sigma_x^*}\right)^2\right)^{-1/2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung parameter Piwinski $\Phi = \frac{\theta_c \sigma_z}{2\sigma_x^*}$; 2. Evaluasi faktor $F = 1/\sqrt{1+\Phi^2}$; 3. Pertimbangkan <em>crab cavities</em> di HL-LHC untuk memulihkan $F$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\theta_c = 300\,\mu\text{rad}$, panjang bunch $\sigma_z = 7{,}5\text{ cm}$, dan $\sigma_x^* = 16\,\mu\text{m}$, hitung parameter Piwinski dan faktor koreksi luminositas $F$! <em>Kunci singkat:</em> $\Phi = (3\times 10^{-4} \times 0{,}075) / (2 \times 1{,}6\times 10^{-5}) \approx 0{,}703$; $F = 1/\sqrt{1 + 0{,}494} \approx 0{,}818$ (rugi $\sim 18\%$!). <em>Latihan:</em> Berapa faktor $F$ bila sudut silang diperbesar menjadi $600\,\mu\text{rad}$ tanpa <em>crab cavity</em>?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas faktor geometris crossing angle tanpa rincian desain <em>crab cavity</em> RF.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Rumus luminositas dua bunch Gaussian bertabrakan langsung</em> agar siap dipakai pada analisis <em>Efek <em>beam-beam</em> dan batas maksimum <em>tune shift</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 22 (Luminosity &amp; Beam-Beam)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan penurunan luminositas sudut silang saat mengevaluasi peningkatan fokus $\beta^*$ ekstrem.</p>

  </details>

  <details>
  <summary><h3>D. Efek <em>beam-beam</em> dan batas maksimum <em>tune shift</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami gaya elektromagnetik yang saling mengganggu saat kedua bunch padat berpapasan di IP.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami gaya elektromagnetik yang saling mengganggu saat kedua bunch padat berpapasan di IP.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Efek <em>beam-beam</em> dan batas maksimum <em>tune shift</em></em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep batas tune shift beam-beam.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap luminositas bisa dinaikkan tanpa batas hanya dengan menumpuk partikel $N$ ke dalam bunch.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat dua bunch bertemu, masing-masing bertindak sebagai lensa non-linear kuat bagi pasangannya yang menggeser tune betatron ($\xi_{bb}$); batas aman untuk hadron sekitar $\xi_{bb} \sim 0{,}01\text{–}0{,}03$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung parameter <em>beam-beam</em> $\xi_{bb} \propto N / \varepsilon_n$; 2. Pantau stabilitas umur berkas saat arus dinaikkan; 3. Batasi jumlah partikel per bunch di bawah batas instabilitas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah collider hadron saat ini mencapai $\xi_{bb} = 0{,}010$ dengan $N = 1{,}2\times 10^{11}$ proton/bunch, berapa nilai $\xi_{bb}$ jika $N$ dinaikkan $2{,}5\times$ tanpa memperbesar emittance $\varepsilon_n$? <em>Kunci singkat:</em> $\xi_{bb} = 0{,}025$ (mendekati batas stabilitas sehingga wajib optimasi emittance dan <em>leveling</em>!). <em>Latihan:</em> Mengapa collider $e^+e^-$ sanggup menahan $\xi_{bb}$ lebih tinggi ($\sim 0{,}05\text{–}0{,}1$) dibanding proton (ada redaman radiasi!)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep batas tune shift beam-beam tanpa menurunkan rumus Hirata.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengurangan luminositas akibat sudut silang (<em>crossing angle</em>) dan <em>hourglass</em></em> utuh, parameter di sini diteruskan ke <em>Luminositas terintegrasi, <em>pile-up</em>, dan <em>burn-off</em> berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 22 (Luminosity &amp; Beam-Beam)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap luminositas bisa dinaikkan tanpa batas hanya dengan menumpuk partikel $N$ ke dalam bunch.</p>

  </details>

  <details>
  <summary><h3>E. Luminositas terintegrasi, <em>pile-up</em>, dan <em>burn-off</em> berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung penurunan eksponensial luminositas selama satu sesi <em>fill</em> akibat tabrakan yang menghabiskan proton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan eksponensial luminositas selama satu sesi <em>fill</em> akibat tabrakan yang menghabiskan proton.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Luminositas terintegrasi, <em>pile-up</em>, dan <em>burn-off</em> berkas</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan metrik operasi fill.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung luminositas terintegrasi tahunan dengan mengalikan puncak $\mathcal{L}$ selama $365$ hari penuh $100\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Makin tinggi luminositas, makin banyak proton hilang setiap kali bunch bertemu (<em>proton burn-off</em>), sehingga waktu paruh luminositas memendek dan menimbulkan puluhan tabrakan serentak (<em>pile-up</em> $\mu$) tiap persilangan bunch.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rata-rata tabrakan per crossing $\mu = \mathcal{L} \sigma_{inel} / (f_{rev} n_b)$; 2. Evaluasi laju kehilangan proton; 3. Gunakan <em>luminosity leveling</em> untuk meratakan $\mu$ bagi detektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada LHC ($\sigma_{inel} \approx 80\text{ mb} = 8\times 10^{-26}\text{ cm}^2$, $f_{rev} n_b \approx 3{,}14\times 10^7\text{ Hz}$), hitung rata-rata <em>pile-up</em> $\mu$ pada luminositas $\mathcal{L} = 2\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$! <em>Kunci singkat:</em> $\mu = (2\times 10^{34} \times 8\times 10^{-26}) / (3{,}14\times 10^7) \approx 51$ tabrakan serentak per crossing! <em>Latihan:</em> Estimasi nilai $\mu$ untuk HL-LHC pada $\mathcal{L} = 5\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan metrik operasi fill tanpa masuk ke rekonstruksi vertex <em>pile-up</em> detektor (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Efek <em>beam-beam</em> dan batas maksimum <em>tune shift</em></em> dan mendasari keputusan pada <em>Arsitektur dan parameter utama LHC (Large Hadron Collider)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, High-Energy Collider Parameters</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung luminositas terintegrasi tahunan dengan mengalikan puncak $\mathcal{L}$ selama $365$ hari penuh $100\%$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Studi Kasus Mesin Dunia: LHC, LEP, dan RHIC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Mesin Dunia: LHC, LEP, dan RHIC melalui rangkaian materi: Arsitektur dan parameter utama LHC (Large Hadron Collider), Peningkatan High-Luminosity LHC (HL-LHC), LEP (Large Electron-Positron Collider): puncak presisi elektrolemah, RHIC (Relativistic Heavy Ion Collider): laboratorium QGP dan spin, Perbandingan strategis energi, luminositas, dan jejak teknologi ketiga mesin.</p>

  <details>
  <summary><h3>A. Arsitektur dan parameter utama LHC (Large Hadron Collider)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan spesifikasi kunci cincin $26{,}7\text{ km}$ superkonduktor ganda di CERN.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan spesifikasi kunci cincin $26{,}7\text{ km}$ superkonduktor ganda di CERN.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Arsitektur dan parameter utama LHC (Large Hadron Collider)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan spesifikasi makro LHC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira LHC memakai satu pipa vakum bersama untuk dua berkas proton (dua berkas bermuatan sama wajib memakai dua pipa terpisah!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LHC menggunakan desain magnet <em>twin-aperture</em> ($2$ pipa berkas berlawanan arah dalam satu kriostat $1{,}9\text{ K}$), $1.232$ dipol utama $8{,}3\text{ T}$, dan melayani 4 eksperimen besar (ATLAS, CMS, ALICE, LHCb).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat energi puncak ($\sqrt{s} = 13{,}6\text{ TeV}$); 2. Hubungkan $B = 8{,}3\text{ T}$ ke rigiditas; 3. Pahami peran empat titik interaksi berbeda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung jumlah energi magnetik tersimpan dan panjang total satu dipol LHC bila $1.232$ dipol utama mencakup sekitar $17{,}6\text{ km}$ dari keliling $26{,}7\text{ km}$! <em>Kunci singkat:</em> Panjang per dipol $\approx 17.600 / 1.232 \approx 14{,}3\text{ m}$ (sangat panjang dan presisi!). <em>Latihan:</em> Hitung energi kinetik total satu berkas LHC berisi $2.800$ bunch $\times 1{,}15\times 10^{11}$ proton @ $6{,}8\text{ TeV}$ (dalam megajoule!).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan spesifikasi makro LHC tanpa membahas rincian sistem RF atau kolimasi.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Luminositas terintegrasi, <em>pile-up</em>, dan <em>burn-off</em> berkas</em>, uraian ini membuka jalan menuju <em>Peningkatan High-Luminosity LHC (HL-LHC)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (LHC, LEP, RHIC)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LHC memakai satu pipa vakum bersama untuk dua berkas proton (dua berkas bermuatan sama wajib memakai dua pipa terpisah!).</p>

  </details>

  <details>
  <summary><h3>B. Peningkatan High-Luminosity LHC (HL-LHC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami teknologi baru ($\text{Nb}_3\text{Sn}$, <em>crab cavities</em>) untuk melipatgandakan luminositas terintegrasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami teknologi baru ($\text{Nb}_3\text{Sn}$, <em>crab cavities</em>) untuk melipatgandakan luminositas terintegrasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peningkatan High-Luminosity LHC (HL-LHC)</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum peningkatan HL-LHC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengharapkan HL-LHC menaikkan energi tabrakan $\sqrt{s}$ dua kali lipat (fokus utama HL-LHC adalah luminositas, bukan energi!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>HL-LHC menargetkan luminositas puncak $5\text{–}7{,}5\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$ dan total $3.000\text{–}4.000\text{ fb}^{-1}$ menggunakan kuadrupol fokus akhir $\text{Nb}_3\text{Sn}$ ($11\text{–}12\text{ T}$) dan <em>crab cavities</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan nilai $\beta^*$ LHC ($30\text{ cm}$) vs HL-LHC ($15\text{ cm}$); 2. Evaluasi keuntungan pemulihan sudut silang <em>crab cavities</em>; 3. Hitung kebutuhan penanganan <em>pile-up</em> detektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika HL-LHC mengumpulkan $3.000\text{ fb}^{-1}$ dibanding Run 1–3 LHC sekitar $300\text{ fb}^{-1}$, berapa faktor kenaikan statistik data untuk mencari fisika baru? <em>Kunci singkat:</em> $10\times$ lebih banyak data (ketidakpastian statistik $1/\sqrt{N}$ turun faktor $\sqrt{10} \approx 3{,}16\times$!). <em>Latihan:</em> Berapa total jumlah boson Higgs ($\sigma_H \approx 50\text{ pb}$) yang akan diproduksi dalam $3.000\text{ fb}^{-1}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum peningkatan HL-LHC tanpa masuk ke jadwal pemutakhiran tahunan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Arsitektur dan parameter utama LHC (Large Hadron Collider)</em> dengan penerapan di <em>LEP (Large Electron-Positron Collider): puncak presisi elektrolemah</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (LHC, LEP, RHIC)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan HL-LHC menaikkan energi tabrakan $\sqrt{s}$ dua kali lipat (fokus utama HL-LHC adalah luminositas, bukan energi!).</p>

  </details>

  <details>
  <summary><h3>C. LEP (Large Electron-Positron Collider): puncak presisi elektrolemah</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami peran LEP ($Z$-pole $91{,}2\text{ GeV}$ hingga $WW$ $209\text{ GeV}$) dan batas radiasinya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran LEP ($Z$-pole $91{,}2\text{ GeV}$ hingga $WW$ $209\text{ GeV}$) dan batas radiasinya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>LEP (Large Electron-Positron Collider): puncak presisi elektrolemah</em>.</li><li>Pendalaman materi mengenai desain dan warisan LEP.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira LEP membutuhkan magnet dipol superkonduktor berkuatan $8\text{ T}$ seperti LHC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LEP menempati terowongan $26{,}7\text{ km}$ yang sama sebelum LHC, memakai magnet tembaga medan sangat rendah ($\sim 0{,}1\text{ T}$) dan ratusan rongga RF superkonduktor untuk mengganti rugi radiasi sinkrotron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi energi boson $Z$ ($91{,}2\text{ GeV}$) untuk pabrik resonansi presisi; 2. Hitung rugi $U_0$ saat energi didorong ke $209\text{ GeV}$ c.m.; 3. Bandingkan medan dipol kecilnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk elektron LEP pada $E = 45{,}6\text{ GeV}$ (resonansi boson $Z$, $\sqrt{s} = 91{,}2\text{ GeV}$) di radius efektif $\rho = 3.096\text{ m}$, hitung kuat medan magnet dipol $B = pc/(0{,}3\rho)$! <em>Kunci singkat:</em> $B = 45{,}6 / (0{,}3 \times 3.096) \approx 0{,}049\text{ T}$ ($\sim 490\text{ gauss}$, jauh lebih lemah daripada LHC $8{,}3\text{ T}$!). <em>Latihan:</em> Hitung kuat medan dipol saat LEP mencapai $E = 104{,}5\text{ GeV}$/berkas.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas desain dan warisan LEP tanpa menguraikan pengukuran lebar peluruhan $Z$.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Peningkatan High-Luminosity LHC (HL-LHC)</em> agar siap dipakai pada analisis <em>RHIC (Relativistic Heavy Ion Collider): laboratorium QGP dan spin</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (LHC, LEP, RHIC)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira LEP membutuhkan magnet dipol superkonduktor berkuatan $8\text{ T}$ seperti LHC.</p>

  </details>

  <details>
  <summary><h3>D. RHIC (Relativistic Heavy Ion Collider): laboratorium QGP dan spin</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami keunikan collider dua cincin independen yang mampu menabrakkan spesies ion berbeda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami keunikan collider dua cincin independen yang mampu menabrakkan spesies ion berbeda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>RHIC (Relativistic Heavy Ion Collider): laboratorium QGP dan spin</em>.</li><li>Pendalaman materi mengenai parameter RHIC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira energi $200\text{ GeV}$ pada $\text{Au}-\text{Au}$ berarti hanya $200\text{ GeV}$ total per seluruh inti atom.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RHIC (Brookhaven, keliling $3{,}83\text{ km}$) dapat menabrakkan emas-emas ($\text{Au}-\text{Au}$ pada $200\text{ GeV}$/nukleon), proton terpolarisasi (<em>Siberian snakes</em>), bahkan spesies asimetris ($\text{p}-\text{Au}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi per nukleon untuk ion berat bermuatan $Z$ dan massa $A$; 2. Pahami perlunya dua cincin independen untuk tabrakan asimetris; 3. Amati fitur penjaga polarisasi spin.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk ion emas ($^{197}\text{Au}^{79+}$, $Z=79, A=197$) pada energi $100\text{ GeV}$ per nukleon, hitung energi total satu inti emas dan total energi tabrakan kedua inti emas di pusat massa! <em>Kunci singkat:</em> $197 \times 100 = 19{,}7\text{ TeV}$ per inti emas; total $\sqrt{s} = 39{,}4\text{ TeV}$! <em>Latihan:</em> Bandingkan rigiditas magnetik $B\rho = (pc_{tot})/(0{,}3 Z)$ inti emas $19{,}7\text{ TeV}$ terhadap proton $250\text{ GeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan parameter RHIC tanpa membahas transisi masa depannya menuju Electron-Ion Collider (EIC).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>LEP (Large Electron-Positron Collider): puncak presisi elektrolemah</em> utuh, parameter di sini diteruskan ke <em>Perbandingan strategis energi, luminositas, dan jejak teknologi ketiga mesin</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (LHC, LEP, RHIC)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi $200\text{ GeV}$ pada $\text{Au}-\text{Au}$ berarti hanya $200\text{ GeV}$ total per seluruh inti atom.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan strategis energi, luminositas, dan jejak teknologi ketiga mesin</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan trade-off desain ketiga collider ikonik dalam satu kerangka analisis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan trade-off desain ketiga collider ikonik dalam satu kerangka analisis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbandingan strategis energi, luminositas, dan jejak teknologi ketiga mesin</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum perbandingan mesin.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap satu jenis collider selalu lebih unggul untuk seluruh topik fisika partikel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LEP unggul dalam kemurnian sinyal, LHC unggul dalam jangkauan energi penemuan, dan RHIC unggul dalam fleksibilitas spesies ion serta polarisasi spin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun perbandingan keliling, $B$, $\sqrt{s}$, dan $\mathcal{L}$; 2. Hubungkan parameter dengan pertanyaan fisika inti; 3. Petakan pelajaran desain menuju collider masa depan (FCC, ILC, Muon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung rasio keliling LHC ($26{,}7\text{ km}$) terhadap RHIC ($3{,}83\text{ km}$) dan rasio energi proton puncak keduanya ($6.800\text{ GeV}$ vs $255\text{ GeV}$)! <em>Kunci singkat:</em> Rasio keliling $\approx 7{,}0\times$; rasio energi $\approx 26{,}7\times$ (karena LHC memakai medan dipol lebih kuat!). <em>Latihan:</em> Jelaskan dalam $1$ kalimat mengapa rasio energi bisa melampaui rasio keliling.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum perbandingan mesin tanpa menilai aspek pendanaan politik internasional.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>RHIC (Relativistic Heavy Ion Collider): laboratorium QGP dan spin</em> dan mendasari keputusan pada <em>Keunggulan superkonduktor NbTi dan $\text{Nb}_3\text{Sn}$ pada medan tinggi</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (LHC, LEP, RHIC)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu jenis collider selalu lebih unggul untuk seluruh topik fisika partikel.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Magnet Superkonduktor dan Sistem Kriogenik</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Magnet Superkonduktor dan Sistem Kriogenik melalui rangkaian materi: Keunggulan superkonduktor NbTi dan $\text{Nb}_3\text{Sn}$ pada medan tinggi, Helium superfluida $1{,}9\text{ K}$ dan efisiensi pembuangan panas, Fenomena <em>quench</em> dan sistem proteksi pemanas cepat, Gaya Lorentz mekanis dan klem kerah (<em>collars</em>), Kualitas medan magnet dan ekspansi multipol ($b_n, a_n$).</p>

  <details>
  <summary><h3>A. Keunggulan superkonduktor NbTi dan $\text{Nb}_3\text{Sn}$ pada medan tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan batas medan kritis dan suhu operasi magnet dipol modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan batas medan kritis dan suhu operasi magnet dipol modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keunggulan superkonduktor NbTi dan $\text{Nb}_3\text{Sn}$ pada medan tinggi</em>.</li><li>Pendalaman materi mengenai sifat makro magnet superkonduktor.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kawat $\text{Nb}_3\text{Sn}$ bisa langsung dibengkokkan sesudah reaksi panas seperti NbTi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kawat tembaga konvensional terbatas saturasi besi ($\sim 1{,}8\text{–}2\text{ T}$) dan rugi panas masif; superkonduktor NbTi bekerja hingga $\sim 8\text{–}9\text{ T}$ (pada $1{,}9\text{ K}$) sementara $\text{Nb}_3\text{Sn}$ mencapai $12\text{–}16\text{ T}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa kurva permukaan kritis ($J_c, B_c, T_c$); 2. Pilih superkonduktor sesuai target medan; 3. Pertimbangkan sifat getas mekanis $\text{Nb}_3\text{Sn}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu kabel NbTi membawa arus $I = 11.850\text{ A}$ tanpa resistansi. Jika kabel tembaga ekuivalen memiliki resistansi hanya $R = 1\text{ m}\Omega$, berapa panas rugi Joule ($I^2 R$) yang berhasil dihindari? <em>Kunci singkat:</em> $11.850^2 \times 10^{-3} \approx 140\text{ kW}$ per magnet (mustahil untuk $1.232$ magnet!). <em>Latihan:</em> Hitung energi magnetik $U = \frac{B^2}{2\mu_0} V$ pada ruang volume $0{,}1\text{ m}^3$ di medan $8{,}3\text{ T}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sifat makro magnet superkonduktor tanpa membahas fisika teori BCS mikroskopis.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perbandingan strategis energi, luminositas, dan jejak teknologi ketiga mesin</em>, uraian ini membuka jalan menuju <em>Helium superfluida $1{,}9\text{ K}$ dan efisiensi pembuangan panas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 13 &amp; Bab 14 (Superconducting Magnets)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kawat $\text{Nb}_3\text{Sn}$ bisa langsung dibengkokkan sesudah reaksi panas seperti NbTi.</p>

  </details>

  <details>
  <summary><h3>B. Helium superfluida $1{,}9\text{ K}$ dan efisiensi pembuangan panas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa LHC mendinginkan magnet hingga di bawah titik lambda ($2{,}17\text{ K}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa LHC mendinginkan magnet hingga di bawah titik lambda ($2{,}17\text{ K}$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Helium superfluida $1{,}9\text{ K}$ dan efisiensi pembuangan panas</em>.</li><li>Pendalaman materi mengenai prinsip kriogenik LHC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan besarnya daya listrik ruang mesin pendingin saat melepaskan panas kecil ke area $1{,}9\text{ K}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada suhu $1{,}9\text{ K}$, helium cair memasuki fase superfluida (He II) dengan konduktivitas termal luar biasa tinggi dan viskositas sangat rendah sehingga sanggup menembus celah isolasi magnet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Turunkan suhu di bawah titik lambda $2{,}17\text{ K}$; 2. Gunakan efisiensi Carnot untuk menghitung daya listrik pendingin; 3. Lindungi magnet dengan pelindung termal $50\text{–}75\text{ K}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung batas efisiensi Carnot terbalik ($\text{COP} = T_C / (T_H - T_C)$) untuk membuang $1\text{ W}$ panas dari suhu $1{,}9\text{ K}$ ke suhu ruang $300\text{ K}$! <em>Kunci singkat:</em> $\text{COP} \approx 1{,}9 / 298{,}1 \approx 0{,}00637$ (artinya $1\text{ W}$ panas di $1{,}9\text{ K}$ butuh minimal $157\text{ W}$ listrik di suhu ruang - kenyataannya $\sim 800\text{ W}$!). <em>Latihan:</em> Hitung batas Carnot ideal listrik yang dibutuhkan untuk membuang $1\text{ W}$ panas pada $20\text{ K}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip kriogenik LHC tanpa merancang turbin ekspander helium.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Keunggulan superkonduktor NbTi dan $\text{Nb}_3\text{Sn}$ pada medan tinggi</em> dengan penerapan di <em>Fenomena <em>quench</em> dan sistem proteksi pemanas cepat</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 13 &amp; Bab 14 (Superconducting Magnets)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan besarnya daya listrik ruang mesin pendingin saat melepaskan panas kecil ke area $1{,}9\text{ K}$.</p>

  </details>

  <details>
  <summary><h3>C. Fenomena <em>quench</em> dan sistem proteksi pemanas cepat</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan bahaya hilangnya sifat superkonduktor lokal dan cara mendistribusikan energi aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bahaya hilangnya sifat superkonduktor lokal dan cara mendistribusikan energi aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fenomena <em>quench</em> dan sistem proteksi pemanas cepat</em>.</li><li>Pendalaman materi mengenai konsep proteksi quench.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap energi $7\text{ MJ}$ pada magnet dipol dapat diputus seketika dengan sakelar mekanis biasa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Energi tersimpan satu dipol LHC mencapai $\sim 7\text{ MJ}$; jika satu titik memanas dan berubah resistif (<em>quench</em>), pemanas cepat (<em>quench heaters</em>) memanaskan seluruh magnet secara seragam agar energi tak terbakar di satu titik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deteksi lonjakan tegangan resistif beberapa $\text{mV}$; 2. Picu <em>quench heater</em> dan buka resistor buang energi (<em>energy extraction</em>); 3. Luruhkan arus $I(t) = I_0 e^{-t/\tau}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu magnet menyimpan energi $E = 7{,}0\text{ MJ}$ (setara $\sim 1{,}7\text{ kg}$ TNT). Bila arus diturunkan eksponensial dengan konstanta waktu $\tau = 100\text{ s}$ pada sektor magnet, hitung sisa energi ($E \propto I^2 \propto e^{-2t/\tau}$) setelah $t = 50\text{ s}$! <em>Kunci singkat:</em> $7{,}0 \times e^{-1} \approx 2{,}58\text{ MJ}$. <em>Latihan:</em> Berapa watt daya rata-rata yang dilepaskan jika $7{,}0\text{ MJ}$ terbuang habis dalam $10$ detik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas konsep proteksi quench tanpa merancang logika deteksi QPS digital.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Helium superfluida $1{,}9\text{ K}$ dan efisiensi pembuangan panas</em> agar siap dipakai pada analisis <em>Gaya Lorentz mekanis dan klem kerah (<em>collars</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 13 &amp; Bab 14 (Superconducting Magnets)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap energi $7\text{ MJ}$ pada magnet dipol dapat diputus seketika dengan sakelar mekanis biasa.</p>

  </details>

  <details>
  <summary><h3>D. Gaya Lorentz mekanis dan klem kerah (<em>collars</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung tekanan magnetik raksasa yang mendorong kumparan ke arah luar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tekanan magnetik raksasa yang mendorong kumparan ke arah luar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gaya Lorentz mekanis dan klem kerah (<em>collars</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada besaran tekanan magnetik.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira gaya magnetik pada dipol $16\text{ T}$ hanya dua kali lebih besar daripada dipol $8\text{ T}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tekanan magnetik di dalam celah dipol diberikan oleh $P_{mag} = \frac{B^2}{2\mu_0}$; pada $8{,}3\text{ T}$ nilainya mencapai $\sim 27\text{ MPa}$ ($\sim 270\text{ atm}$!) sehingga kumparan wajib dijepit <em>collars</em> baja tahan karat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $P_{mag} = B^2/(2\mu_0)$; 2. Bandingkan terhadap batas luluh baja kriogenik; 3. Pastikan tak ada geseran mikro kabel pemicu <em>quench</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung tekanan magnetik $P_{mag}$ di dalam dipol $8{,}3\text{ T}$ dan pada konsep dipol masa depan $16\text{ T}$ ($\mu_0 = 4\pi\times 10^{-7}\text{ H/m}$)! <em>Kunci singkat:</em> Pada $8{,}3\text{ T}$: $27{,}4\text{ MPa}$; pada $16\text{ T}$: $101{,}9\text{ MPa}$ (hampir $4\times$ lebih besar!). <em>Latihan:</em> Berapa tekanan magnetik pada magnet normal $1{,}5\text{ T}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada besaran tekanan magnetik tanpa analisis elemen hingga (FEA) tegangan mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Fenomena <em>quench</em> dan sistem proteksi pemanas cepat</em> utuh, parameter di sini diteruskan ke <em>Kualitas medan magnet dan ekspansi multipol ($b_n, a_n$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 13 &amp; Bab 14 (Superconducting Magnets)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira gaya magnetik pada dipol $16\text{ T}$ hanya dua kali lebih besar daripada dipol $8\text{ T}$.</p>

  </details>

  <details>
  <summary><h3>E. Kualitas medan magnet dan ekspansi multipol ($b_n, a_n$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai kemurnian medan dipol dengan batas toleransi harmonik orde tinggi $10^{-4}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai kemurnian medan dipol dengan batas toleransi harmonik orde tinggi $10^{-4}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kualitas medan magnet dan ekspansi multipol ($b_n, a_n$)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan definisi multipol.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menaikkan akurasi kuat medan utama saja sambil mengabaikan kesalahan harmonik orde tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan magnet nyata diuraikan dalam deret harmonik multipol; kesalahan sekecil $b_3$ (sextupol parasitik) atau $b_5$ dapat mempersempit apertur dinamis sehingga harus dijaga pada skala satuan $10^{-4}$ (<em>units</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur harmonik memakai kumparan putar (<em>rotating coil</em>); 2. Nyatakan dalam satuan $10^{-4}$ pada radius acuan ($r_{ref} = 17\text{ mm}$ di LHC); 3. Kompensasi lewat magnet korektor <em>spool piece</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah dipol utama $B_1 = 8{,}3\text{ T}$ memiliki komponen galat sextupol $b_3 = 2$ satuan ($2 \times 10^{-4}$) pada radius acuan $r_{ref} = 17\text{ mm}$, berapa besar medan galat absolut $\Delta B$ di radius tersebut? <em>Kunci singkat:</em> $\Delta B = 8{,}3 \times 2\times 10^{-4} = 1{,}66\text{ mT}$. <em>Latihan:</em> Berapa batas $\Delta B$ bila komponen harmonik $b_5$ dibatasi $0{,}5$ satuan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan definisi multipol tanpa menurunkan deret Taylor potensial vektor kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Gaya Lorentz mekanis dan klem kerah (<em>collars</em>)</em> dan mendasari keputusan pada <em>Keunggulan faktor kualitas ($Q_0 \sim 10^{10}$) rongga niobium SRF</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 13 &amp; Bab 14 (Superconducting Magnets)</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan akurasi kuat medan utama saja sambil mengabaikan kesalahan harmonik orde tinggi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Rongga RF Superkonduktor (SRF) dan Manajemen Energi Berkas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rongga RF Superkonduktor (SRF) dan Manajemen Energi Berkas melalui rangkaian materi: Keunggulan faktor kualitas ($Q_0 \sim 10^{10}$) rongga niobium SRF, Efek <em>beam loading</em> dan daya kopel RF, Mode orde tinggi (HOM) dan peredamannya, Gradien percepatan batas dan fenomena <em>field emission</em>, Pengendalian fase dan amplitudo tingkat rendah (LLRF).</p>

  <details>
  <summary><h3>A. Keunggulan faktor kualitas ($Q_0 \sim 10^{10}$) rongga niobium SRF</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan rugi daya dinding rongga tembaga biasa vs rongga niobium superkonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan rugi daya dinding rongga tembaga biasa vs rongga niobium superkonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keunggulan faktor kualitas ($Q_0 \sim 10^{10}$) rongga niobium SRF</em>.</li><li>Pendalaman materi mengenai perbandingan dasar SRF vs tembaga.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih rongga SRF tanpa memperhitungkan kebutuhan instalasi kriogenik helium cair.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rongga SRF niobium yang didinginkan helium cair ($2\text{ K}$) memiliki resistansi permukaan ribuan kali lebih kecil dari tembaga, menghasilkan $Q_0 \sim 10^{10}$ sehingga cocok untuk berkas CW bergradien tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya rugi dinding $P_c = V^2 / (R_s Q_0)$; 2. Bandingkan efisiensi kriogenik vs tembaga normal; 3. Evaluasi kendala <em>field emission</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika rongga tembaga memiliki $Q_0 = 3\times 10^4$ dan rongga niobium SRF memiliki $Q_0 = 3\times 10^{10}$, berapa kali lipat pengurangan rugi panas dinding pada tegangan dan geometri sama? <em>Kunci singkat:</em> Berkurang $10^6$ kali lipat (sejuta kali lebih kecil!). <em>Latihan:</em> Mengapa meski $P_c$ jutaan kali lebih kecil, kita tetap harus memperhitungkan efisiensi kriogenik $\sim 1/800$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perbandingan dasar SRF vs tembaga tanpa fisika vortex BCS.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kualitas medan magnet dan ekspansi multipol ($b_n, a_n$)</em>, uraian ini membuka jalan menuju <em>Efek <em>beam loading</em> dan daya kopel RF</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 15 (RF &amp; Beam Loading)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih rongga SRF tanpa memperhitungkan kebutuhan instalasi kriogenik helium cair.</p>

  </details>

  <details>
  <summary><h3>B. Efek <em>beam loading</em> dan daya kopel RF</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung daya bersih yang diserap langsung oleh berkas dibanding rugi rongga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya bersih yang diserap langsung oleh berkas dibanding rugi rongga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Efek <em>beam loading</em> dan daya kopel RF</em>.</li><li>Pendalaman materi mengenai neraca daya beam loading.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung kapasitas amplifier RF hanya dari daya rugi dinding tanpa menambahkan daya serap berkas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat arus berkas $I_b$ tinggi, partikel menyerap daya $P_b = I_b V_{RF} \sin\phi_s$ langsung dari rongga; <em>power coupler</em> harus mampu mengalirkan ratusan $\text{kW}$ daya maju tanpa memantul.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya berkas $P_b$; 2. Evaluasi <em>detuning</em> frekuensi rongga akibat komponen reaktif arus berkas; 3. Sesuaikan faktor kualitas eksternal $Q_{ext}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada sistem RF LHC dengan arus berkas $I_b = 0{,}58\text{ A}$ dan perolehan energi per putaran $\Delta E = 0{,}48\text{ MeV}$ selama ramp, hitung daya total yang ditransfer ke satu berkas! <em>Kunci singkat:</em> $P_b = 0{,}58 \times 0{,}48\times 10^6 \approx 278\text{ kW}$. <em>Latihan:</em> Hitung daya transfer pada LEP ($I_b = 5\text{ mA}$, $U_0 = 3{,}16\text{ GeV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas neraca daya beam loading tanpa diagram fasor stabilitas Robinson.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Keunggulan faktor kualitas ($Q_0 \sim 10^{10}$) rongga niobium SRF</em> dengan penerapan di <em>Mode orde tinggi (HOM) dan peredamannya</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 15 (RF &amp; Beam Loading)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung kapasitas amplifier RF hanya dari daya rugi dinding tanpa menambahkan daya serap berkas.</p>

  </details>

  <details>
  <summary><h3>C. Mode orde tinggi (HOM) dan peredamannya</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bahaya resonansi parasitik rongga yang dapat menggoyang berkas (<em>instabilities</em>).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahaya resonansi parasitik rongga yang dapat menggoyang berkas (<em>instabilities</em>).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Mode orde tinggi (HOM) dan peredamannya</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep HOM.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mendesain rongga SRF tanpa <em>HOM coupler</em> pada collider berarus tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bunch yang melintas membangkitkan medan <em>wakefield</em> di mode harmonik lebih tinggi (HOM); bila tak diredam oleh <em>HOM coupler</em>, energi tersebut terakumulasi dan menghancurkan kestabilan berkas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi frekuensi HOM berbahaya; 2. Pasang <em>HOM damper/coupler</em> untuk menurunkan $Q_{HOM}$; 3. Pastikan tak ada tumpang tindih dengan harmonik frekuensi berkas.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bunch mengendapkan energi $1\text{ mJ}$ ke suatu mode HOM yang meluruh lambat; bila laju crossing $40\text{ MHz}$ dan tidak diredam, berapa watt daya maksimum yang bisa dipicu bila berada tepat di resonansi? <em>Kunci singkat:</em> Secara kasar orde ratusan watt hingga kilowatt lokal (cukup memanaskan kriostat atau menggoyang bunch!). <em>Latihan:</em> Mengapa HOM coupler wajib menolak frekuensi kerja utama (fundamental mode)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep HOM tanpa simulasi elektromagnetik 3D CST.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Efek <em>beam loading</em> dan daya kopel RF</em> agar siap dipakai pada analisis <em>Gradien percepatan batas dan fenomena <em>field emission</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 15 (RF &amp; Beam Loading)</p>

  <h4>Kesalahan umum</h4>
  <p>Mendesain rongga SRF tanpa <em>HOM coupler</em> pada collider berarus tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Gradien percepatan batas dan fenomena <em>field emission</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai batas gradien percepatan SRF ($\sim 30\text{–}45\text{ MV/m}$) akibat partikel debu mikro.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai batas gradien percepatan SRF ($\sim 30\text{–}45\text{ MV/m}$) akibat partikel debu mikro.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gradien percepatan batas dan fenomena <em>field emission</em></em>.</li><li>Pendalaman materi mengenai batasan permukaan SRF.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merakit flensa rongga SRF di ruangan biasa penuh debu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel debu berukuran mikrometer di permukaan niobium memicu emisi elektron lokal (<em>field emission</em>) yang menghasilkan sinar-X dan panas quench, sehingga perakitan rongga wajib di ruang bersih ISO 4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi gradien puncak permukaan $E_{pk}/E_{acc}$; 2. Bersihkan rongga dengan bilas air bertekanan tinggi (<em>HPR</em>); 3. Lakukan uji vertikal sebelum pemasangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rongga SRF memiliki gradien percepatan rata-rata $E_{acc} = 30\text{ MV/m}$ dengan rasio medan permukaan puncak $E_{pk}/E_{acc} = 2{,}0$. Hitung medan listrik puncak di dinding niobium! <em>Kunci singkat:</em> $E_{pk} = 60\text{ MV/m}$. <em>Latihan:</em> Berapa panjang aktif rongga yang dibutuhkan untuk menghasilkan energi $1{,}0\text{ GeV}$ pada $E_{acc} = 30\text{ MV/m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas batasan permukaan SRF tanpa detail pemolesan elektrokimia.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Mode orde tinggi (HOM) dan peredamannya</em> utuh, parameter di sini diteruskan ke <em>Pengendalian fase dan amplitudo tingkat rendah (LLRF)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 15 (RF &amp; Beam Loading)</p>

  <h4>Kesalahan umum</h4>
  <p>Merakit flensa rongga SRF di ruangan biasa penuh debu.</p>

  </details>

  <details>
  <summary><h3>E. Pengendalian fase dan amplitudo tingkat rendah (LLRF)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami peran umpan balik cepat dalam mengunci kestabilan tegangan RF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran umpan balik cepat dalam mengunci kestabilan tegangan RF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengendalian fase dan amplitudo tingkat rendah (LLRF)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada spesifikasi LLRF.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira getaran lantai bangunan tidak memengaruhi frekuensi resonansi rongga SRF ber-$Q_0$ raksasa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem <em>Low-Level RF</em> (LLRF) memantau sampel medan rongga, membandingkan terhadap sinyal referensi, dan mengoreksi getaran mikro (<em>microphonics</em>) serta <em>beam loading</em> secara waktu nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ambil sampel sinyal <em>pick-up probe</em> rongga; 2. Lakukan demodulasi I/Q; 3. Umpan balikkan koreksi ke <em>vector modulator</em> sebelum amplifier.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kestabilan fase RF yang diminta adalah $\Delta\phi \le 0{,}1^\circ$ pada frekuensi $f_{RF} = 400\text{ MHz}$ ($T_{RF} = 2{,}5\text{ ns}$), berapa toleransi jitter waktu absolut $\Delta t$ yang diizinkan? <em>Kunci singkat:</em> $\Delta t = (0{,}1 / 360) \times 2{,}5\text{ ns} \approx 0{,}69\text{ ps}$ (sub-pikodetik!). <em>Latihan:</em> Hitung toleransi jitter waktu pada $f_{RF} = 1{,}3\text{ GHz}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada spesifikasi LLRF tanpa merancang filter PID digital FPGA.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Gradien percepatan batas dan fenomena <em>field emission</em></em> dan mendasari keputusan pada <em>Injeksi dan ekstraksi cepat memakai magnet <em>kicker</em> dan <em>septum</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 15 (RF &amp; Beam Loading)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira getaran lantai bangunan tidak memengaruhi frekuensi resonansi rongga SRF ber-$Q_0$ raksasa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Injeksi, Ekstraksi, Kolimasi, dan Beam Dump</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Injeksi, Ekstraksi, Kolimasi, dan Beam Dump melalui rangkaian materi: Injeksi dan ekstraksi cepat memakai magnet <em>kicker</em> dan <em>septum</em>, Sistem kolimasi bertahap untuk melindungi magnet superkonduktor, Pengenceran berkas (<em>dilution</em>) menuju blok beam dump grafit, Sistem <em>Machine Protection</em> (MPS) dan <em>Beam Loss Monitor</em> (BLM), Pengamanan personel dan prosedur <em>cooldown</em> terowongan.</p>

  <details>
  <summary><h3>A. Injeksi dan ekstraksi cepat memakai magnet <em>kicker</em> dan <em>septum</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung waktu naik <em>kicker</em> agar seluruh bunch masuk/keluar bersih tanpa memotong bunch tetangga.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu naik <em>kicker</em> agar seluruh bunch masuk/keluar bersih tanpa memotong bunch tetangga.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Injeksi dan ekstraksi cepat memakai magnet <em>kicker</em> dan <em>septum</em></em>.</li><li>Pendalaman materi mengenai prinsip kicker/septum.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengosongkan <em>abort gap</em> dengan bunch sehingga <em>kicker</em> memotong berkas dan merusak komponen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Magnet <em>kicker</em> berpulsa cepat (nanodetik) membelokkan berkas ke arah magnet <em>septum</em> DC yang memisahkan lintasan keluar dari cincin utama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sediakan celah kosong (<em>abort gap</em>) di antara kereta bunch; 2. Pastikan waktu naik <em>kicker</em> lebih pendek dari celah tersebut; 3. Gunakan septum berpelat tipis untuk meminimalkan kehilangan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di LHC, <em>abort gap</em> memiliki durasi $3{,}0\,\mu\text{s}$. Jika <em>kicker</em> ekstraksi memiliki waktu naik $t_{rise} = 2{,}8\,\mu\text{s}$, berapa margin waktu tersisa sebelum bunch pertama terkena medan transien? <em>Kunci singkat:</em> $3{,}0 - 2{,}8 = 0{,}2\,\mu\text{s}$ ($200\text{ ns}$). <em>Latihan:</em> Berapa energi tersimpan total yang terbuang aman jika seluruh $362\text{ MJ}$ dilepas selama satu putaran penuh $89\,\mu\text{s}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip kicker/septum tanpa rancangan sakelar thyratron HV.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengendalian fase dan amplitudo tingkat rendah (LLRF)</em>, uraian ini membuka jalan menuju <em>Sistem kolimasi bertahap untuk melindungi magnet superkonduktor</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 24</p>

  <h4>Kesalahan umum</h4>
  <p>Mengosongkan <em>abort gap</em> dengan bunch sehingga <em>kicker</em> memotong berkas dan merusak komponen.</p>

  </details>

  <details>
  <summary><h3>B. Sistem kolimasi bertahap untuk melindungi magnet superkonduktor</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa collider berenergi $\text{MJ}$ wajib menyapu partikel halo di satu area khusus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa collider berenergi $\text{MJ}$ wajib menyapu partikel halo di satu area khusus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sistem kolimasi bertahap untuk melindungi magnet superkonduktor</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan logika kolimasi bertingkat.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membuka celah kolimator terlalu lebar demi mengejar luminositas tanpa memantau batas <em>quench</em>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jika hanya sepersejuta ($10^{-6}$) berkas LHC mengenai magnet superkonduktor, panasnya sudah cukup memicu <em>quench</em>; sistem kolimasi multi-tahap (primer, sekunder, tersier) menangkap partikel halo lebih dulu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan kolimator primer paling dekat berkas ($\sim 5\text{–}6\,\sigma$); 2. Tangkap hamburan di kolimator sekunder ($\sim 7\,\sigma$); 3. Pastikan kolimator menyerap panas tanpa berubah bentuk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas menyimpan energi total $E = 360\text{ MJ}$. Jika hanya $10^{-5}$ fraksi berkas lolos dan mengenai satu magnet dipol dalam $1\text{ ms}$, berapa joule dan watt daya sesaat yang diterima magnet? <em>Kunci singkat:</em> Energi $= 3.600\text{ J}$ ($3{,}6\text{ kJ}$); daya sesaat $= 3{,}6\text{ MW}$! <em>Latihan:</em> Hitung energi bila fraksi kehilangan berhasil ditekan menjadi $10^{-7}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan logika kolimasi bertingkat tanpa simulasi shower FLUKA.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Injeksi dan ekstraksi cepat memakai magnet <em>kicker</em> dan <em>septum</em></em> dengan penerapan di <em>Pengenceran berkas (<em>dilution</em>) menuju blok beam dump grafit</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 24</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka celah kolimator terlalu lebar demi mengejar luminositas tanpa memantau batas <em>quench</em>.</p>

  </details>

  <details>
  <summary><h3>C. Pengenceran berkas (<em>dilution</em>) menuju blok beam dump grafit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung mengapa berkas padat harus disapu melingkar sebelum menabrak blok penangkap.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung mengapa berkas padat harus disapu melingkar sebelum menabrak blok penangkap.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengenceran berkas (<em>dilution</em>) menuju blok beam dump grafit</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip <em>beam dilution</em>.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membuang berkas collider berenergi $\text{MJ}$ terfokus pada satu titik diam target logam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkas LHC berjari-jari sub-milimeter sanggup melubangi baja padat; karenanya magnet <em>dilution kicker</em> menyapu berkas membentuk pola huruf <code>e</code> pada blok silinder grafit sepanjang $7{,}7\text{ m}$ berpendingin air.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kerapatan energi berkas fokus; 2. Rancang pola sapuan area luas di muka blok; 3. Pastikan kenaikan suhu puncak grafit tetap aman di bawah batas sublimasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika energi berkas $360\text{ MJ}$ disebar pada luas muka $A = 100\text{ cm}^2$ dibanding hanya $0{,}01\text{ cm}^2$, berapa kali lipat penurunan kerapatan energi permukaan? <em>Kunci singkat:</em> Turun sebesar $10.000\times$ lipat! <em>Latihan:</em> Hitung rapat energi permukaan ($\text{MJ/cm}^2$) pada luas $100\text{ cm}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip <em>beam dilution</em> tanpa kalkulasi gelombang kejut termomekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Sistem kolimasi bertahap untuk melindungi magnet superkonduktor</em> agar siap dipakai pada analisis <em>Sistem <em>Machine Protection</em> (MPS) dan <em>Beam Loss Monitor</em> (BLM)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 24</p>

  <h4>Kesalahan umum</h4>
  <p>Membuang berkas collider berenergi $\text{MJ}$ terfokus pada satu titik diam target logam.</p>

  </details>

  <details>
  <summary><h3>D. Sistem <em>Machine Protection</em> (MPS) dan <em>Beam Loss Monitor</em> (BLM)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai arsitektur sensor ruang ionisasi ribuan titik untuk memutus berkas dalam $< 3$ putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai arsitektur sensor ruang ionisasi ribuan titik untuk memutus berkas dalam $< 3$ putaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sistem <em>Machine Protection</em> (MPS) dan <em>Beam Loss Monitor</em> (BLM)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip MPS.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghubungkan sistem pengaman mesin ke jaringan komputer kantor biasa yang memiliki latensi acak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>LHC memasang sekitar $4.000$ BLM di luar magnet untuk mendeteksi partikel sekunder; bila ambang batas terlampaui, sinyal <em>beam interlock</em> langsung memicu ekstraksi darurat dalam kurang dari $300\,\mu\text{s}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deteksi lonjakan kehilangan lokal oleh BLM; 2. Kirim sinyal ke <em>Beam Interlock Controller</em>; 3. Picu ekstraksi penuh ke beam dump secara otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada keliling LHC ($T_{rev} = 89\,\mu\text{s}$), berapa jarak tempuh berkas jika latensi total sistem proteksi hingga ekstraksi adalah $3$ putaran penuh ($267\,\mu\text{s}$)? <em>Kunci singkat:</em> $3 \times 26{,}7\text{ km} = 80{,}1\text{ km}$. <em>Latihan:</em> Mengapa sensor BLM harus dipasang secara redundan di seluruh sektor kritis?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip MPS tanpa perancangan tautan serat optik interlock.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengenceran berkas (<em>dilution</em>) menuju blok beam dump grafit</em> utuh, parameter di sini diteruskan ke <em>Pengamanan personel dan prosedur <em>cooldown</em> terowongan</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 24</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sistem pengaman mesin ke jaringan komputer kantor biasa yang memiliki latensi acak.</p>

  </details>

  <details>
  <summary><h3>E. Pengamanan personel dan prosedur <em>cooldown</em> terowongan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memastikan tidak ada paparan radiasi tinggi sebelum tim pemeliharaan memasuki terowongan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada paparan radiasi tinggi sebelum tim pemeliharaan memasuki terowongan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengamanan personel dan prosedur <em>cooldown</em> terowongan</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada disiplin keselamatan operasional.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengizinkan masuk segera ke area kolimator tepat setelah <em>beam dump</em> tanpa survei radiasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akses terowongan wajib mengikuti prosedur pemutusan fisik energi, pemeriksaan monitor area, dan waktu tunggu peluruhan isotop berumur pendek (<em>cool-down</em>) pasca-operasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Matikan berkas dan lepaskan energi magnet; 2. Tunggu peluruhan residu awal; 3. Lakukan survei lapangan oleh tim proteksi radiasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika laju dosis aktivasi residu di dekat kolimator meluruh efektif dari $8\text{ mSv/jam}$ menjadi $1\text{ mSv/jam}$ dalam $3$ hari, berapa perkiraan waktu paruh efektif campuran isotop dominannya? <em>Kunci singkat:</em> Penurunan $8\times = 2^3$, jadi waktu paruh efektif $\approx 1$ hari. <em>Latihan:</em> Berapa sisa laju dosis perkiraan setelah $5$ hari total?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada disiplin keselamatan operasional tanpa regulasi spesifik negara.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sistem <em>Machine Protection</em> (MPS) dan <em>Beam Loss Monitor</em> (BLM)</em> dan mendasari keputusan pada <em>Vakum ultra-tinggi ($10^{-10}\text{–}10^{-11}\text{ mbar}$) untuk umur berkas berjam-jam</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 20 (Shielding)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengizinkan masuk segera ke area kolimator tepat setelah <em>beam dump</em> tanpa survei radiasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Ketidakstabilan Kolektif dan Vakum Ultra-Tinggi (UHV)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Ketidakstabilan Kolektif dan Vakum Ultra-Tinggi (UHV) melalui rangkaian materi: Vakum ultra-tinggi ($10^{-10}\text{–}10^{-11}\text{ mbar}$) untuk umur berkas berjam-jam, Efek awan elektron (<em>electron cloud</em>) pada berkas positif, Impedansi dinding dan ketidakstabilan <em>coupled-bunch</em>, Hamburan <em>Intrabeam Scattering</em> (IBS) dan pertumbuhan emittance, Pendinginan berkas (<em>stochastic cooling</em> dan <em>electron cooling</em>).</p>

  <details>
  <summary><h3>A. Vakum ultra-tinggi ($10^{-10}\text{–}10^{-11}\text{ mbar}$) untuk umur berkas berjam-jam</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung umur berkas akibat hamburan gas sisa (<em>beam-gas scattering</em>).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung umur berkas akibat hamburan gas sisa (<em>beam-gas scattering</em>).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Vakum ultra-tinggi ($10^{-10}\text{–}10^{-11}\text{ mbar}$) untuk umur berkas berjam-jam</em>.</li><li>Pendalaman materi mengenai dampak vakum terhadap umur berkas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira dinding pipa suhu ruang tanpa <em>bake-out</em> sanggup mencapai $10^{-11}\text{ mbar}$ dengan cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Agar berkas bertahan $10\text{–}20$ jam di collider, tekanan vakum pipa berkas harus dijaga di orde $10^{-10}\text{–}10^{-11}\text{ mbar}$ memakai pompa ion, <em>cryopumping</em> dinding dingin, dan lapisan penyerap <em>NEG</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kerapatan gas sisa $n$; 2. Evaluasi laju kehilangan $-dN/dt = N c \sigma n$; 3. Tentukan waktu hidup vakum $\tau_{vac} = 1/(c\sigma n)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika umur vakum target adalah $\tau_{vac} = 100\text{ jam}$ ($3{,}6\times 10^5\text{ s}$) pada tekanan $P_1 = 10^{-10}\text{ mbar}$, berapa umur vakum bila terjadi kebocoran halus yang menaikkan tekanan ke $10^{-8}\text{ mbar}$? <em>Kunci singkat:</em> Karena $\tau \propto 1/P$, umur berkas anjlok $100\times$ menjadi hanya $1{,}0\text{ jam}$! <em>Latihan:</em> Berapa jam umur berkas pada tekanan $5\times 10^{-11}\text{ mbar}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak vakum terhadap umur berkas tanpa desain pompa NEG.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengamanan personel dan prosedur <em>cooldown</em> terowongan</em>, uraian ini membuka jalan menuju <em>Efek awan elektron (<em>electron cloud</em>) pada berkas positif</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 21 (Instabilities &amp; UHV)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira dinding pipa suhu ruang tanpa <em>bake-out</em> sanggup mencapai $10^{-11}\text{ mbar}$ dengan cepat.</p>

  </details>

  <details>
  <summary><h3>B. Efek awan elektron (<em>electron cloud</em>) pada berkas positif</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana fotoelektron terpantul membentuk awan elektron yang memanaskan pipa vakum dan menggoyang berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana fotoelektron terpantul membentuk awan elektron yang memanaskan pipa vakum dan menggoyang berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Efek awan elektron (<em>electron cloud</em>) pada berkas positif</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan mekanisme electron cloud.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan beban panas tambahan dari awan elektron di dalam <em>beam screen</em> kriogenik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada berkas proton/positron, foton radiasi sinkrotron melepaskan elektron dari dinding yang dipercepat oleh bunch berikutnya, memicu <em>multipacting</em> beruntun; diatasi melalui <em>scrubbing</em> dan pelapisan karbon amorf (<em>a-C</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi <em>Secondary Electron Yield</em> (SEY) permukaan pipa; 2. Pastikan $\text{SEY} < 1{,}3$; 3. Jalankan sesi <em>beam scrubbing</em> di awal siklus.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu elektron menumbuk dinding dengan $\text{SEY} = 1{,}5$ dan proses terulang pada $20$ bunch berturut-turut, hitung faktor amplifikasi naif $1{,}5^{20}$! <em>Kunci singkat:</em> $1{,}5^{20} \approx 3.325\times$ (ledakan populasi elektron cepat!). <em>Latihan:</em> Berapa faktor amplifikasi bila $\text{SEY}$ ditekan menjadi $0{,}9$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan mekanisme electron cloud tanpa simulasi PyECLOUD.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Vakum ultra-tinggi ($10^{-10}\text{–}10^{-11}\text{ mbar}$) untuk umur berkas berjam-jam</em> dengan penerapan di <em>Impedansi dinding dan ketidakstabilan <em>coupled-bunch</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 21 (Instabilities &amp; UHV)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan beban panas tambahan dari awan elektron di dalam <em>beam screen</em> kriogenik.</p>

  </details>

  <details>
  <summary><h3>C. Impedansi dinding dan ketidakstabilan <em>coupled-bunch</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana interaksi elektromagnetik berkas dengan rongga/flensa memicu osilasi kolektif.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana interaksi elektromagnetik berkas dengan rongga/flensa memicu osilasi kolektif.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Impedansi dinding dan ketidakstabilan <em>coupled-bunch</em></em>.</li><li>Pendalaman materi mengenai prinsip impedansi dan damper.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membuat sambungan flensa vakum bergerigi tajam di sepanjang jalur berkas berarus tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bunch meninggalkan medan <em>wakefield</em> di pipa vakum yang memengaruhi bunch berikutnya; bila tak diredam oleh sistem <em>transverse damper</em> (ADT), osilasi tumbuh eksponensial.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minimalkan diskontinuitas geometri pipa vakum; 2. Hitung impedansi longitudinal/transversal; 3. Aktifkan <em>feedback damper</em> aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah <em>transverse damper</em> mendeteksi osilasi dipol bunch dan meredam amplitudonya dengan laju waktu $\tau_{damp} = 10$ putaran. Berapa fraksi sisa amplitudo setelah $30$ putaran? <em>Kunci singkat:</em> $e^{-30/10} = e^{-3} \approx 0{,}050$ ($5\%$ sisa!). <em>Latihan:</em> Berapa putaran yang dibutuhkan agar amplitudo turun ke $1\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip impedansi dan damper tanpa menurunkan persamaan Vlasov.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Efek awan elektron (<em>electron cloud</em>) pada berkas positif</em> agar siap dipakai pada analisis <em>Hamburan <em>Intrabeam Scattering</em> (IBS) dan pertumbuhan emittance</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 21 (Instabilities &amp; UHV)</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat sambungan flensa vakum bergerigi tajam di sepanjang jalur berkas berarus tinggi.</p>

  </details>

  <details>
  <summary><h3>D. Hamburan <em>Intrabeam Scattering</em> (IBS) dan pertumbuhan emittance</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa tumbukan Coulomb antar-proton di dalam bunch perlahan melebarkan ukuran berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa tumbukan Coulomb antar-proton di dalam bunch perlahan melebarkan ukuran berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Hamburan <em>Intrabeam Scattering</em> (IBS) dan pertumbuhan emittance</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan efek IBS kualitatif-kuantitatif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap ukuran berkas proton tetap statis selama $15$ jam penyimpanan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam bunch proton padat tanpa redaman radiasi, tumbukan kecil antar-partikel memindahkan momentum dan memperbesar emittance seiring waktu (<em>growth time</em> beberapa jam).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau pertumbuhan ukuran berkas terhadap waktu; 2. Evaluasi pengurangan luminositas akibat IBS; 3. Rencanakan siklus <em>dump & refill</em> optimal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika emittance berkas tumbuh linier kasar $5\%$/jam akibat IBS dan ukuran awal $\varepsilon_0 = 2{,}0\text{ nm}\cdot\text{rad}$, berapa estimasi emittance setelah $6$ jam penyimpanan? <em>Kunci singkat:</em> $2{,}0 \times (1 + 0{,}30) = 2{,}6\text{ nm}\cdot\text{rad}$. <em>Latihan:</em> Bagaimana dampak kenaikan emittance $+30\%$ terhadap luminositas $\mathcal{L} \propto 1/\varepsilon$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan efek IBS kualitatif-kuantitatif tanpa integral Bjorken-Mtingwa.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Impedansi dinding dan ketidakstabilan <em>coupled-bunch</em></em> utuh, parameter di sini diteruskan ke <em>Pendinginan berkas (<em>stochastic cooling</em> dan <em>electron cooling</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 21 (Instabilities &amp; UHV)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap ukuran berkas proton tetap statis selama $15$ jam penyimpanan.</p>

  </details>

  <details>
  <summary><h3>E. Pendinginan berkas (<em>stochastic cooling</em> dan <em>electron cooling</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali teknik memperkecil emittance berkas hadron/ion tanpa mengandalkan radiasi sinkrotron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali teknik memperkecil emittance berkas hadron/ion tanpa mengandalkan radiasi sinkrotron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pendinginan berkas (<em>stochastic cooling</em> dan <em>electron cooling</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip dua teknik pendinginan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencampur berkas elektron dan proton dengan <em>energi</em> sama alih-alih <em>kecepatan</em> ($\beta$) sama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pendinginan stokastik (van der Meer) membaca simpangan statistik bunch di satu sisi cincin lalu mengoreksinya dengan <em>kicker</em> di sisi seberang; pendinginan elektron mencampur berkas ion panas dengan berkas elektron dingin berkecepatan sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih metode sesuai energi ion (elektron untuk energi rendah-menengah, stokastik untuk energi tinggi); 2. Evaluasi waktu pendinginan; 3. Gunakan untuk menumpuk antiproton atau ion berat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam <em>electron cooling</em>, berkas proton berkecepatan $\beta = 0{,}30$ harus dicampur dengan berkas elektron berkecepatan persis sama ($\beta = 0{,}30$). Hitung energi kinetik elektron yang diperlukan ($\gamma \approx 1{,}0483$, $m_e c^2 = 511\text{ keV}$)! <em>Kunci singkat:</em> $K_e = (1{,}0483 - 1) \times 511 \approx 24{,}7\text{ keV}$ (sangat rendah dan mudah dikendalikan!). <em>Latihan:</em> Hitung energi kinetik elektron yang sama jika kecepatan proton naik menjadi $\beta = 0{,}50$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip dua teknik pendinginan tanpa menguraikan bandwidth pickup GHz.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Hamburan <em>Intrabeam Scattering</em> (IBS) dan pertumbuhan emittance</em> dan mendasari keputusan pada <em>Arsitektur berlapis detektor serbaguna (ATLAS & CMS)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 14 &amp; Bab 21 (Instabilities &amp; UHV)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampur berkas elektron dan proton dengan <em>energi</em> sama alih-alih <em>kecepatan</em> ($\beta$) sama.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Detektor Eksperimen di Titik Interaksi (Gambaran Umum)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Detektor Eksperimen di Titik Interaksi (Gambaran Umum) melalui rangkaian materi: Arsitektur berlapis detektor serbaguna (ATLAS & CMS), Koordinat collider: pseudorapiditas $\eta$ dan sudut azimut $\phi$, Sistem <em>trigger</em> bertingkat untuk mengatasi laju $40\text{ MHz}$, Pengukuran luminositas di titik interaksi (metode van der Meer), Dampak radiasi pada detektor dan perencanaan penggantian.</p>

  <details>
  <summary><h3>A. Arsitektur berlapis detektor serbaguna (ATLAS & CMS)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan susunan konsentris sub-detektor dari titik interaksi hingga ruang muon terluar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan susunan konsentris sub-detektor dari titik interaksi hingga ruang muon terluar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Arsitektur berlapis detektor serbaguna (ATLAS & CMS)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan peta tingkat tinggi detektor collider.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira neutrino dapat ditangkap langsung oleh lapisan HCAL di collider.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Detektor collider modern tersusun berlapis seperti bawang: (1) tracker silikon (Buku 03) di dalam medan magnet solenoid; (2) kalorimeter elektromagnetik (ECAL); (3) kalorimeter hadron (HCAL); dan (4) spektrometer muon terluar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami jenis partikel yang dihentikan tiap lapis; 2. Lacak jejak elektron, foton, hadron, muon, dan energi hilang (neutrino); 3. Hubungkan ukuran solenoid dengan resolusi momentum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel meninggalkan jejak di tracker, tidak menempel di ECAL, menumpahkan energi penuh di HCAL, dan tidak muncul di ruang muon. Partikel apa yang paling cocok dengan tanda tangan ini? <em>Kunci singkat:</em> Hadron bermuatan (seperti pion $\pi^\pm$ atau proton). <em>Latihan:</em> Tanda tangan detektor mana yang membedakan foton ($\gamma$) dari elektron ($e^\pm$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan peta tingkat tinggi detektor collider tanpa masuk ke fisika silikon (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pendinginan berkas (<em>stochastic cooling</em> dan <em>electron cooling</em>)</em>, uraian ini membuka jalan menuju <em>Koordinat collider: pseudorapiditas $\eta$ dan sudut azimut $\phi$</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Accelerator Physics &amp; Collider Detectors</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira neutrino dapat ditangkap langsung oleh lapisan HCAL di collider.</p>

  </details>

  <details>
  <summary><h3>B. Koordinat collider: pseudorapiditas $\eta$ dan sudut azimut $\phi$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi sudut polar $\theta$ terhadap sumbu berkas menjadi besaran pseudorapiditas $\eta$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi sudut polar $\theta$ terhadap sumbu berkas menjadi besaran pseudorapiditas $\eta$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Koordinat collider: pseudorapiditas $\eta$ dan sudut azimut $\phi$</em>.</li><li>Pendalaman materi mengenai sistem koordinat detektor collider.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai selisih sudut polar $\Delta\theta$ langsung padahal distribusi partikel hadronik invarian terhadap $\Delta\eta$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pseudorapiditas didefinisikan $\eta = -\ln\left(\tan\frac{\theta}{2}\right)$; pada $\theta = 90^\circ$ (tegak lurus berkas) $\eta = 0$, dan mendekati pipa berkas ($\theta \to 0$) $\eta \to \infty$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur sudut polar $\theta$ terhadap sumbu $z$; 2. Hitung $\eta = -\ln(\tan(\theta/2))$; 3. Gunakan jarak sudut $\Delta R = \sqrt{(\Delta\eta)^2 + (\Delta\phi)^2}$ untuk mendefinisikan kerucut <em>jet</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung nilai pseudorapiditas $\eta$ untuk sudut polar $\theta = 90^\circ$ dan $\theta = 30^\circ$! <em>Kunci singkat:</em> $\theta = 90^\circ \implies \eta = 0$; $\theta = 30^\circ \implies -\ln(\tan 15^\circ) = -\ln(0{,}268) \approx 1{,}32$. <em>Latihan:</em> Hitung jarak sudut $\Delta R$ antara dua objek di $(\eta_1=1{,}0, \phi_1=0{,}5)$ dan $(\eta_2=1{,}3, \phi_2=0{,}9)$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sistem koordinat detektor collider tanpa menurunkan transformasi Lorentz rapiditas penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Arsitektur berlapis detektor serbaguna (ATLAS & CMS)</em> dengan penerapan di <em>Sistem <em>trigger</em> bertingkat untuk mengatasi laju $40\text{ MHz}$</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Accelerator Physics &amp; Collider Detectors</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai selisih sudut polar $\Delta\theta$ langsung padahal distribusi partikel hadronik invarian terhadap $\Delta\eta$.</p>

  </details>

  <details>
  <summary><h3>C. Sistem <em>trigger</em> bertingkat untuk mengatasi laju $40\text{ MHz}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung rasio reduksi data dari $40\text{ juta}$ crossing/detik menuju $\sim 1\text{ kHz}$ arsip permanen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio reduksi data dari $40\text{ juta}$ crossing/detik menuju $\sim 1\text{ kHz}$ arsip permanen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sistem <em>trigger</em> bertingkat untuk mengatasi laju $40\text{ MHz}$</em>.</li><li>Pendalaman materi mengenai subbab ini memaparkan konsep trigger.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyusun ambang trigger terlalu tinggi sehingga membuang sinyal partikel ringan yang sedang dicari.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena tidak mungkin menyimpan seluruh data $40\text{ MHz}$ ($>40\text{ TB/s}$!), sistem <em>Level-1 Trigger</em> (FPGA/ASIC cepat) memangkas laju ke $\sim 100\text{ kHz}$, lalu <em>High-Level Trigger</em> (CPU/GPU farm) menyaringnya ke $\sim 1\text{–}3\text{ kHz}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang energi transversal $p_T$ objek penting; 2. Pangkas kejadian latar belakang QCD umum; 3. Simpan hanya peristiwa fisika menarik ke pita/disk.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika laju input tabrakan adalah $40\text{ MHz}$, L1 menyaring ke $100\text{ kHz}$, dan HLT menyimpan $1\text{ kHz}$, hitung faktor penolakan (reduction factor) L1, HLT, dan totalnya! <em>Kunci singkat:</em> L1: $400\times$; HLT: $100\times$; total: $40.000\times$! <em>Latihan:</em> Jika ukuran $1$ event tersimpan adalah $1\text{ MB}$, berapa laju penyimpanan permanen ($\text{GB/s}$) pada $1\text{ kHz}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memaparkan konsep trigger tanpa membahas algoritma rekonstruksi cepat.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Koordinat collider: pseudorapiditas $\eta$ dan sudut azimut $\phi$</em> agar siap dipakai pada analisis <em>Pengukuran luminositas di titik interaksi (metode van der Meer)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Accelerator Physics &amp; Collider Detectors</p>

  <h4>Kesalahan umum</h4>
  <p>Menyusun ambang trigger terlalu tinggi sehingga membuang sinyal partikel ringan yang sedang dicari.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran luminositas di titik interaksi (metode van der Meer)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami prosedur kalibrasi absolut luminositas dengan menggeser kedua berkas secara transversal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prosedur kalibrasi absolut luminositas dengan menggeser kedua berkas secara transversal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran luminositas di titik interaksi (metode van der Meer)</em>.</li><li>Pendalaman materi mengenai prinsip VdM scan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung $\sigma$ fisika dari jumlah kejadian tanpa mengkalibrasi luminositas terintegrasi absolut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>van der Meer scan</em>, kedua berkas digeser melintasi satu sama lain dalam arah $x$ dan $y$ sambil mengukur laju kejadian monitor; lebar kurva Gaussian langsung mengunci $\sigma_x^<em>, \sigma_y^</em>$ absolut.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sapu jarak pisah berkas $\Delta x$ dan $\Delta y$; 2. Catat laju detektor luminositas; 3. Fit lebar kurva efektif untuk mengekstrak faktor kalibrasi $\sigma_{vis}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah scan van der Meer menghasilkan lebar efektif kurva tabrakan $\Sigma_x = \Sigma_y = 28{,}3\,\mu\text{m}$ ($\Sigma = \sqrt{2}\sigma^<em>$), hitung ukuran berkas tunggal $\sigma^</em>$! <em>Kunci singkat:</em> $\sigma^* = 28{,}3 / 1{,}414 \approx 20{,}0\,\mu\text{m}$. <em>Latihan:</em> Mengapa ketidakpastian kalibrasi luminositas ($\sim 1\text{–}2\%$) langsung membatasi presisi pengukuran penampang lintang $\sigma$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip VdM scan tanpa koreksi <em>beam-beam</em> defleksi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sistem <em>trigger</em> bertingkat untuk mengatasi laju $40\text{ MHz}$</em> utuh, parameter di sini diteruskan ke <em>Dampak radiasi pada detektor dan perencanaan penggantian</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 24</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $\sigma$ fisika dari jumlah kejadian tanpa mengkalibrasi luminositas terintegrasi absolut.</p>

  </details>

  <details>
  <summary><h3>E. Dampak radiasi pada detektor dan perencanaan penggantian</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai dosis total (<em>fluence</em>) di dekat titik interaksi bagi komponen elektronik dan sensor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai dosis total (<em>fluence</em>) di dekat titik interaksi bagi komponen elektronik dan sensor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dampak radiasi pada detektor dan perencanaan penggantian</em>.</li><li>Pendalaman materi mengenai subbab ini menghubungkan collider dengan kebutuhan ketahanan radiasi detektor di Buku 03.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasang komponen elektronik komersial biasa tepat di sebelah pipa berkas titik interaksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju tabrakan masif memaparkan lapisan terdalam detektor pada radiasi neutron/hadron tinggi sehingga sensor silikon dan elektronik pembacaan harus <em>radiation-hard</em> dan diganti berkala.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung dosis terintegrasi per $\text{fb}^{-1}$; 2. Bandingkan dengan batas ketahanan sensor; 3. Jadwalkan penggantian pada <em>long shutdown</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu sensor piksel silikon tahan hingga fluens $10^{16}\text{ n}_{eq}/\text{cm}^2$ dan menerima laju $2\times 10^{15}\text{ n}_{eq}/\text{cm}^2$ per tahun operasi, berapa tahun umur pakainya sebelum wajib diganti? <em>Kunci singkat:</em> $10^{16} / (2\times 10^{15}) = 5$ tahun operasi penuh. <em>Latihan:</em> Mengapa menaikkan luminositas $3\times$ pada HL-LHC memaksa penggantian total sistem tracker silikon?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghubungkan collider dengan kebutuhan ketahanan radiasi detektor di Buku 03.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengukuran luminositas di titik interaksi (metode van der Meer)</em> dan mendasari keputusan pada <em>Collider melingkar masa depan (FCC-ee dan FCC-hh)</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a></p>

  <h4>Kesalahan umum</h4>
  <p>Memasang komponen elektronik komersial biasa tepat di sebelah pipa berkas titik interaksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Masa Depan Akselerator Energi Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Masa Depan Akselerator Energi Tinggi melalui rangkaian materi: Collider melingkar masa depan (FCC-ee dan FCC-hh), Collider linear elektron-positron (ILC dan CLIC), Konsep collider muon: energi tinggi dalam cincin kompak, Percepatan plasma (<em>laser/beam-driven wakefield acceleration</em>), Keberlanjutan energi dan jejak karbon fasilitas akselerator besar.</p>

  <details>
  <summary><h3>A. Collider melingkar masa depan (FCC-ee dan FCC-hh)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung skala keliling dan medan magnet yang diperlukan untuk mencapai energi $100\text{ TeV}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala keliling dan medan magnet yang diperlukan untuk mencapai energi $100\text{ TeV}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Collider melingkar masa depan (FCC-ee dan FCC-hh)</em>.</li><li>Pendalaman materi mengenai parameter fisika usulan FCC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira keliling $91\text{ km}$ memakai magnet LHC lama $8{,}3\text{ T}$ sudah cukup mencapai $100\text{ TeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Usulan <em>Future Circular Collider</em> (FCC) di CERN merencanakan terowongan baru sepanjang $\sim 91\text{ km}$: tahap awal $e^+e^-$ (FCC-ee, pabrik Higgs presisi), diikuti tahap hadron $pp$ (FCC-hh, $\sqrt{s} \approx 100\text{ TeV}$ dengan dipol $16\text{ T}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung energi puncak dari keliling $91\text{ km}$ dan $f_{fill} \approx 0{,}7$; 2. Evaluasi tantangan daya listrik dan kriogenik; 3. Bandingkan efisiensi biaya terhadap collider linear.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan keliling $C = 91\text{ km}$, <em>filling factor</em> $f_{fill} = 0{,}70$ ($\rho \approx 10{,}1\text{ km}$), dan medan dipol $B = 16\text{ T}$, hitung energi proton per berkas ($0{,}3 B \rho$) dan $\sqrt{s}$! <em>Kunci singkat:</em> $E \approx 0{,}3 \times 16 \times 10.100 \approx 48{,}5\text{ TeV}$ ($\sqrt{s} \approx 97\text{ TeV}$, mendekati target $100\text{ TeV}$!). <em>Latihan:</em> Berapa medan dipol $B$ yang dibutuhkan bila target $50\text{ TeV}$/berkas tepat ingin dicapai pada $\rho = 10{,}1\text{ km}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas parameter fisika usulan FCC tanpa membahas jadwal persetujuan anggaran.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Dampak radiasi pada detektor dan perencanaan penggantian</em>, uraian ini membuka jalan menuju <em>Collider linear elektron-positron (ILC dan CLIC)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Future Colliders)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira keliling $91\text{ km}$ memakai magnet LHC lama $8{,}3\text{ T}$ sudah cukup mencapai $100\text{ TeV}$.</p>

  </details>

  <details>
  <summary><h3>B. Collider linear elektron-positron (ILC dan CLIC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa energi $e^+e^-$ di atas $\sim 400\text{ GeV}$ beralih dari cincin ke lintasan lurus.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa energi $e^+e^-$ di atas $\sim 400\text{ GeV}$ beralih dari cincin ke lintasan lurus.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Collider linear elektron-positron (ILC dan CLIC)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada perbandingan gradien.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira linac collider dapat mendaur ulang berkasnya berkali-kali seperti cincin (tiap bunch hanya bertabrakan sekali!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan meniadakan pembelokan, linac menghindari rugi radiasi sinkrotron $E^4/\rho$ sepenuhnya; ILC menargetkan SRF niobium ($\sim 31{,}5\text{ MV/m}$), sementara CLIC menargetkan struktur <em>two-beam</em> ($100\text{ MV/m}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan energi pusat massa target; 2. Bagi dengan gradien percepatan efektif; 3. Bandingkan panjang total ILC vs CLIC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk mencapai $\sqrt{s} = 1{,}0\text{ TeV}$ ($500\text{ GeV}$ per berkas), bandingkan panjang aktif percepatan dua linac ($1{,}0\text{ TeV}$ total) pada gradien $31{,}5\text{ MV/m}$ (ILC) vs $100\text{ MV/m}$ (CLIC)! <em>Kunci singkat:</em> ILC: $\sim 31{,}7\text{ km}$; CLIC: $\sim 10{,}0\text{ km}$. <em>Latihan:</em> Hitung panjang aktif CLIC yang dibutuhkan untuk mencapai $\sqrt{s} = 3{,}0\text{ TeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada perbandingan gradien tanpa menguraikan detail <em>damping rings</em> injeksi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Collider melingkar masa depan (FCC-ee dan FCC-hh)</em> dengan penerapan di <em>Konsep collider muon: energi tinggi dalam cincin kompak</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Future Colliders)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira linac collider dapat mendaur ulang berkasnya berkali-kali seperti cincin (tiap bunch hanya bertabrakan sekali!).</p>

  </details>

  <details>
  <summary><h3>C. Konsep collider muon: energi tinggi dalam cincin kompak</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memanfaatkan massa muon ($207\,m_e$) untuk menekan radiasi sinkrotron jutaan kali lipat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan massa muon ($207\,m_e$) untuk menekan radiasi sinkrotron jutaan kali lipat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Konsep collider muon: energi tinggi dalam cincin kompak</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan konsep fisika collider muon.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan tantangan peluruhan muon yang menyiram detektor dengan elektron sekunder terus-menerus.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena muon bermassa $207\times$ elektron dan merupakan partikel elementer, collider muon dapat mencapai $\sqrt{s} = 10\text{ TeV}$ dalam cincin seukuran $\sim 10\text{ km}$ - namun muon cepat meluruh ($\tau_0 = 2{,}2\,\mu\text{s}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio penekanan radiasi sinkrotron $(207)^4$; 2. Hitung perpanjangan waktu hidup relativistik $\gamma\tau_0$; 3. Evaluasi tantangan pendinginan muon sangat cepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa kali lipat penekanan daya radiasi sinkrotron muon dibanding elektron ($207^4$), dan berapa waktu hidup muon di laboratorium pada energi $E = 5\text{ TeV}$ ($m_\mu c^2 = 0{,}1057\text{ GeV}$)? <em>Kunci singkat:</em> Radiasi lebih rendah $1{,}84\times 10^9$ kali! Faktor $\gamma \approx 47.300 \implies \tau \approx 47.300 \times 2{,}2\,\mu\text{s} \approx 0{,}104\text{ s}$ ($\sim 3.100$ putaran di cincin $10\text{ km}$!). <em>Latihan:</em> Hitung waktu hidup muon di lab pada energi $E = 1{,}5\text{ TeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan konsep fisika collider muon tanpa membahas latar belakang radiasi neutrino.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Collider linear elektron-positron (ILC dan CLIC)</em> agar siap dipakai pada analisis <em>Percepatan plasma (<em>laser/beam-driven wakefield acceleration</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Future Colliders)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan tantangan peluruhan muon yang menyiram detektor dengan elektron sekunder terus-menerus.</p>

  </details>

  <details>
  <summary><h3>D. Percepatan plasma (<em>laser/beam-driven wakefield acceleration</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali terobosan gradien percepatan orde $\text{GV/m}$ menggunakan gelombang plasma.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali terobosan gradien percepatan orde $\text{GV/m}$ menggunakan gelombang plasma.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Percepatan plasma (<em>laser/beam-driven wakefield acceleration</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada potensi skala plasma.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira akselerator plasma sudah siap menggantikan collider $\text{TeV}$ tahun ini tanpa menyelesaikan masalah kualitas emittance dan laju pengulangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Plasma terionisasi tidak memiliki batas tembus listrik seperti logam; gelombang plasma (<em>wakefield</em>) sanggup menghasilkan gradien $1\text{–}100\text{ GV/m}$ ($1.000\times$ lebih tinggi dari rongga RF standar).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan gradien $\text{GV/m}$ terhadap rongga logam $\sim 50\text{ MV/m}$; 2. Evaluasi tantangan penyelarasan fase dan sebaran energi berkas; 3. Petakan tahap riset menuju prototipe.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah modul akselerator plasma mempertahankan gradien efektif $10\text{ GV/m}$, berapa panjang sel plasma yang dibutuhkan untuk mempercepat elektron sebesar $5\text{ GeV}$? <em>Kunci singkat:</em> $5 / 10 = 0{,}5\text{ m}$ ($50\text{ cm}$, dibanding $\sim 160\text{ m}$ pada SRF $31{,}5\text{ MV/m}$!). <em>Latihan:</em> Hitung faktor pemendekan panjang akselerator dibanding linac $50\text{ MV/m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada potensi skala plasma tanpa menurunkan persamaan Poisson <em>bubble regime</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Konsep collider muon: energi tinggi dalam cincin kompak</em> utuh, parameter di sini diteruskan ke <em>Keberlanjutan energi dan jejak karbon fasilitas akselerator besar</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Future Colliders)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira akselerator plasma sudah siap menggantikan collider $\text{TeV}$ tahun ini tanpa menyelesaikan masalah kualitas emittance dan laju pengulangan.</p>

  </details>

  <details>
  <summary><h3>E. Keberlanjutan energi dan jejak karbon fasilitas akselerator besar</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai konsumsi listrik tahunan (GWh/TWh) dalam perencanaan generasi collider berikutnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai konsumsi listrik tahunan (GWh/TWh) dalam perencanaan generasi collider berikutnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keberlanjutan energi dan jejak karbon fasilitas akselerator besar</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum metrik efisiensi energi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengevaluasi desain collider masa depan semata dari energi puncak tanpa memperhitungkan keberlanjutan daya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Fasilitas energi tinggi modern menuntut efisiensi <em>wall-plug-to-beam</em>, pemulihan panas buangan (<em>heat recovery</em>) bagi pemanas kota sekitar, dan desain magnet/RF hemat daya.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya listrik rata-rata ($P_{MW}$); 2. Kalikan jam operasi tahunan untuk energi ($\text{GWh}$); 3. Bandingkan metrik luminositas per megawatt.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu fasilitas besar menyerap daya rata-rata $200\text{ MW}$ selama $4.000\text{ jam}$ operasi fisika per tahun. Hitung total konsumsi energi listrik tahunannya dalam $\text{GWh}$ dan $\text{TWh}$! <em>Kunci singkat:</em> $200 \times 4.000 = 800.000\text{ MWh} = 800\text{ GWh}$ ($0{,}80\text{ TWh}$). <em>Latihan:</em> Jika efisiensi klystron/RF naik sehingga menghemat $15\%$ beban total, berapa $\text{GWh}$ energi yang dihemat per tahun?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum metrik efisiensi energi tanpa menghitung tarif listrik spesifik negara.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Percepatan plasma (<em>laser/beam-driven wakefield acceleration</em>)</em> dan mendasari keputusan pada <em>Pengukuran tune betatron waktu-nyata (<em>BBQ / tune meter</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Future Colliders)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengevaluasi desain collider masa depan semata dari energi puncak tanpa memperhitungkan keberlanjutan daya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Diagnostik Presisi di Sinkrotron dan Collider</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Diagnostik Presisi di Sinkrotron dan Collider melalui rangkaian materi: Pengukuran tune betatron waktu-nyata (<em>BBQ / tune meter</em>), Pengukuran arus total dan umur berkas dengan DCCT & FBCT, Pengukuran profil berkas tak-destruktif (<em>Wire Scanner</em> & <em>BSRT</em>), Pengukuran panjang bunch (<em>Wall Current Monitor</em>), Koreksi orbit tertutup (<em>closed orbit feedback</em> global).</p>

  <details>
  <summary><h3>A. Pengukuran tune betatron waktu-nyata (<em>BBQ / tune meter</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memantau pergeseran frekuensi betatron selama ramp energi agar tidak menyentuh garis resonansi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau pergeseran frekuensi betatron selama ramp energi agar tidak menyentuh garis resonansi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran tune betatron waktu-nyata (<em>BBQ / tune meter</em>)</em>.</li><li>Pendalaman materi mengenai prinsip BBQ.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan eksitasi tune terlalu kuat sehingga justru memperbesar emittance berkas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sistem pengukur tune mengeksitasi berkas sangat lemah lalu mengambil FFT sinyal posisi BPM untuk membaca puncak pecahan $q_x, q_y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur sinyal osilasi bunch per putaran; 2. Jalankan FFT untuk membaca puncak $q_x$; 3. Umpan balikkan koreksi ke kuadrupol trim.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika frekuensi putar LHC adalah $f_{rev} = 11{,}245\text{ kHz}$ dan puncak fraksional tune berada di $q_x = 0{,}31$, berapa frekuensi absolut puncak FFT betatron yang terbaca? <em>Kunci singkat:</em> $0{,}31 \times 11.245 \approx 3.486\text{ Hz}$ ($3{,}49\text{ kHz}$). <em>Latihan:</em> Hitung frekuensi puncak FFT bila tune bergeser ke $q_y = 0{,}32$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip BBQ tanpa menguraikan pemrosesan sinyal <em>Base-Band Q</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keberlanjutan energi dan jejak karbon fasilitas akselerator besar</em>, uraian ini membuka jalan menuju <em>Pengukuran arus total dan umur berkas dengan DCCT & FBCT</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan eksitasi tune terlalu kuat sehingga justru memperbesar emittance berkas.</p>

  </details>

  <details>
  <summary><h3>B. Pengukuran arus total dan umur berkas dengan DCCT & FBCT</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan pengukuran arus rata-rata DC seluruh cincin dari arus per bunch tunggal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pengukuran arus rata-rata DC seluruh cincin dari arus per bunch tunggal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran arus total dan umur berkas dengan DCCT & FBCT</em>.</li><li>Pendalaman materi mengenai pembacaan arus induksi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengandalkan DCCT untuk mendeteksi satu bunch kosong atau anomali tunggal di antara $2.800$ bunch.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p><em>DC Current Transformer</em> (DCCT) memantau arus total seluruh cincin dengan presisi mikroampere; <em>Fast Beam Current Transformer</em> (FBCT) mengukur populasi tiap slot bunch $25\text{ ns}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur arus total $I_{tot}$; 2. Hitung jumlah partikel $N_{tot} = I_{tot} T_{rev} / e$; 3. Pantau laju peluruhan $\tau = -I / (dI/dt)$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah cincin memiliki $T_{rev} = 89\,\mu\text{s}$ dan arus total terukur $I = 0{,}58\text{ A}$. Hitung jumlah total proton yang beredar! <em>Kunci singkat:</em> $N_{tot} = (0{,}58 \times 89\times 10^{-6}) / (1{,}6\times 10^{-19}) \approx 3{,}23 \times 10^{14}$ proton! <em>Latihan:</em> Hitung arus rata-rata jika terdapat $2.800$ bunch masing-masing $1{,}0\times 10^{11}$ proton.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembacaan arus induksi tanpa merancang inti ferit toroid.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengukuran tune betatron waktu-nyata (<em>BBQ / tune meter</em>)</em> dengan penerapan di <em>Pengukuran profil berkas tak-destruktif (<em>Wire Scanner</em> & <em>BSRT</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan DCCT untuk mendeteksi satu bunch kosong atau anomali tunggal di antara $2.800$ bunch.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran profil berkas tak-destruktif (<em>Wire Scanner</em> & <em>BSRT</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memantau emittance dan ukuran berkas pada energi $\text{TeV}$ tanpa menghancurkan berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau emittance dan ukuran berkas pada energi $\text{TeV}$ tanpa menghancurkan berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran profil berkas tak-destruktif (<em>Wire Scanner</em> & <em>BSRT</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pengukuran profil non-destruktif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai layar keramik intercepting biasa pada berkas penuh collider $\text{TeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>wire scanner</em>, kawat karbon sangat tipis ($\sim 30\,\mu\text{m}$) disapu cepat menembus berkas; pada <em>Beam Synchrotron Radiation Telescope</em> (BSRT), cahaya sinkrotron difoto kontinu tanpa menyentuh berkas sama sekali.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur profil $\sigma_x, \sigma_y$; 2. Bagi $\sigma^2$ dengan fungsi beta lokal $\beta(s)$ untuk mendapat emittance $\varepsilon$; 3. Konversi ke emittance ternormalisasi $\varepsilon_n = \beta\gamma\varepsilon$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BSRT mengukur $\sigma_x = 0{,}40\text{ mm}$ di lokasi ber-$\beta_x = 160\text{ m}$ pada energi proton $6.800\text{ GeV}$ ($\gamma \approx 7.247$). Hitung $\varepsilon$ geometris dan $\varepsilon_n$ ternormalisasi! <em>Kunci singkat:</em> $\varepsilon = (4\times 10^{-4})^2 / 160 = 1{,}0\times 10^{-9}\text{ m}\cdot\text{rad}$; $\varepsilon_n = 7.247 \times 1{,}0\times 10^{-9} \approx 7{,}25\,\mu\text{m}\cdot\text{rad}$. <em>Latihan:</em> Berapa $\sigma_x$ yang diharapkan di IP saat $\beta^* = 0{,}30\text{ m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pengukuran profil non-destruktif tanpa koreksi difraksi optika.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengukuran arus total dan umur berkas dengan DCCT & FBCT</em> agar siap dipakai pada analisis <em>Pengukuran panjang bunch (<em>Wall Current Monitor</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai layar keramik intercepting biasa pada berkas penuh collider $\text{TeV}$.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran panjang bunch (<em>Wall Current Monitor</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memantau profil longitudinal $\sigma_z$ untuk menjaga kualitas tabrakan dan kestabilan RF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memantau profil longitudinal $\sigma_z$ untuk menjaga kualitas tabrakan dan kestabilan RF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran panjang bunch (<em>Wall Current Monitor</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada WCM.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira osiloskop berbandwidth rendah ($100\text{ MHz}$) akurat mengukur bunch sub-nanodetik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bunch yang melintas menginduksi arus bayangan di dinding pipa; <em>Wall Current Monitor</em> membaca pulsa arus bayangan tersebut berbandwidth $\text{GHz}$ untuk merekonstruksi profil waktu $\sigma_t$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca FWHM pulsa arus bayangan; 2. Ubah ke $\sigma_t = \mathrm{FWHM}/2{,}355$; 3. Kalikan $c$ untuk memperoleh $\sigma_z$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika WCM merekam profil bunch Gaussian berlebar $\mathrm{FWHM} = 1{,}0\text{ ns}$, hitung $\sigma_t$ dan panjang bunch spasial $\sigma_z = c \sigma_t$! <em>Kunci singkat:</em> $\sigma_t = 1{,}0/2{,}355 \approx 0{,}425\text{ ns}$; $\sigma_z \approx 0{,}127\text{ m}$ ($12{,}7\text{ cm}$). <em>Latihan:</em> Hitung $\sigma_z$ bila FWHM diperpendek menjadi $0{,}6\text{ ns}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada WCM tanpa mengulas interferometer cahaya koheren terahertz.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran profil berkas tak-destruktif (<em>Wire Scanner</em> & <em>BSRT</em>)</em> utuh, parameter di sini diteruskan ke <em>Koreksi orbit tertutup (<em>closed orbit feedback</em> global)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira osiloskop berbandwidth rendah ($100\text{ MHz}$) akurat mengukur bunch sub-nanodetik.</p>

  </details>

  <details>
  <summary><h3>E. Koreksi orbit tertutup (<em>closed orbit feedback</em> global)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memanfaatkan ratusan BPM dan korektor untuk menjaga sumbu orbit tetap stabil sub-milimeter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memanfaatkan ratusan BPM dan korektor untuk menjaga sumbu orbit tetap stabil sub-milimeter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Koreksi orbit tertutup (<em>closed orbit feedback</em> global)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip koreksi orbit SVD.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melakukan inversi matriks langsung tanpa pemangkasan nilai singular kecil sehingga memperbesar arus korektor tak stabil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memetakan <em>orbit response matrix</em> $R$ ($\Delta \vec{x} = R \Delta\vec{\theta}$), algoritma SVD menghitung koreksi magnet korektor optimal untuk menekan drift orbit akibat gerak tanah maupun pasang surut Bumi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca vektor deviasi BPM; 2. Terapkan invers semu SVD matriks respons $R$; 3. Kirim perintah arus korektor pada laju beberapa $\text{Hz}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu cincin memiliki $500$ BPM dan $500$ korektor, berapa jumlah elemen di dalam matriks respons orbit $R$ ($500 \times 500$)? <em>Kunci singkat:</em> $250.000$ elemen (yang diperbarui dan diproses cepat oleh SVD). <em>Latihan:</em> Mengapa variasi pasang surut gravitasi Bulan saja sanggup mengubah keliling terowongan $26{,}7\text{ km}$ sebesar $\sim 1\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip koreksi orbit SVD tanpa penurunan aljabar numerik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengukuran panjang bunch (<em>Wall Current Monitor</em>)</em> dan mendasari keputusan pada <em>Presesi spin partikel (persamaan Thomas-BMT)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan inversi matriks langsung tanpa pemangkasan nilai singular kecil sehingga memperbesar arus korektor tak stabil.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Polarisasi Berkas dan Siberian Snakes</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Polarisasi Berkas dan Siberian Snakes melalui rangkaian materi: Presesi spin partikel (persamaan Thomas-BMT), Resonansi depolarisasi dan hilangnya polarisasi saat ramp, Prinsip <em>Siberian Snake</em> (rotator spin $180^\circ$), Polarimetri berkas (pengukuran polarisasi $P$), Signifikansi fisika polarisasi di RHIC dan EIC.</p>

  <details>
  <summary><h3>A. Presesi spin partikel (persamaan Thomas-BMT)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung laju putar spin terhadap orbit pada magnet dipol melingkar.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju putar spin terhadap orbit pada magnet dipol melingkar.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Presesi spin partikel (persamaan Thomas-BMT)</em>.</li><li>Pendalaman materi mengenai persamaan spin tune dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan anomali $G$ elektron saat menghitung polarisasi proton di RHIC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Vektor spin partikel berpresesi mengelilingi medan magnet vertikal dengan <em>spin tune</em> $\nu_s = G \gamma$, dengan anomali momen magnetik $G_p \approx 1{,}793$ (proton) dan $G_e \approx 0{,}00116$ (elektron).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\gamma$ partikel; 2. Kalikan anomali $G$ untuk mendapat $\nu_s = G\gamma$; 3. Cek jarak $\nu_s$ terhadap resonansi depolarisasi integer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung <em>spin tune</em> $\nu_s = G_p \gamma$ bagi proton terpolarisasi di RHIC pada energi $E = 100\text{ GeV}$ ($\gamma \approx 106{,}6$, $G_p = 1{,}793$)! <em>Kunci singkat:</em> $\nu_s = 1{,}793 \times 106{,}6 \approx 191{,}1$ putaran spin per keliling cincin! <em>Latihan:</em> Hitung kenaikan energi proton $\Delta E = mc^2/G_p$ yang melintasi tepat satu resonansi integer ($\Delta \nu_s = 1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas persamaan spin tune dasar tanpa rincian resonansi intrinsik.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Koreksi orbit tertutup (<em>closed orbit feedback</em> global)</em>, uraian ini membuka jalan menuju <em>Resonansi depolarisasi dan hilangnya polarisasi saat ramp</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 20 (Spin Dynamics &amp; Siberian Snakes)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan anomali $G$ elektron saat menghitung polarisasi proton di RHIC.</p>

  </details>

  <details>
  <summary><h3>B. Resonansi depolarisasi dan hilangnya polarisasi saat ramp</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana ketidaksempurnaan medan dan osilasi betatron merusak polarisasi berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana ketidaksempurnaan medan dan osilasi betatron merusak polarisasi berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Resonansi depolarisasi dan hilangnya polarisasi saat ramp</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada peta resonansi spin.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mempercepat proton terpolarisasi ratusan $\text{GeV}$ tanpa mekanisme penstabil spin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama akselerasi, $\nu_s = G\gamma$ naik melewati puluhan hingga ratusan resonansi integer ($\nu_s = k$) dan resonansi intrinsik ($\nu_s = kP \pm Q_y$); bila tak dikendalikan, polarisasi runtuh ke nol.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan seluruh resonansi sepanjang jalur ramp energi; 2. Gunakan <em>tune jump</em> atau <em>spin flip</em> untuk menyeberangi cepat; 3. Lindungi dengan <em>Siberian snakes</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Antara energi $25\text{ GeV}$ dan $250\text{ GeV}$ (selisih $\Delta E = 225\text{ GeV}$), karena tiap resonansi integer proton berjarak $\Delta E_{res} = 0{,}938/1{,}793 \approx 0{,}523\text{ GeV}$, berapa banyak resonansi integer yang dilintasi? <em>Kunci singkat:</em> $225 / 0{,}523 \approx 430$ resonansi! <em>Latihan:</em> Hitung jarak energi antar-resonansi integer bagi elektron ($m_e c^2/G_e \approx 0{,}440\text{ GeV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada peta resonansi spin tanpa menurunkan integral kekuatan resonansi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Presesi spin partikel (persamaan Thomas-BMT)</em> dengan penerapan di <em>Prinsip <em>Siberian Snake</em> (rotator spin $180^\circ$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 20 (Spin Dynamics &amp; Siberian Snakes)</p>

  <h4>Kesalahan umum</h4>
  <p>Mempercepat proton terpolarisasi ratusan $\text{GeV}$ tanpa mekanisme penstabil spin.</p>

  </details>

  <details>
  <summary><h3>C. Prinsip <em>Siberian Snake</em> (rotator spin $180^\circ$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana sepasang magnet heliks mengunci <em>spin tune</em> tetap di $1/2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana sepasang magnet heliks mengunci <em>spin tune</em> tetap di $1/2$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Prinsip <em>Siberian Snake</em> (rotator spin $180^\circ$)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip dua-snake.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira magnet heliks <em>Siberian snake</em> boleh membelokkan lintasan orbit keluar sumbu secara permanen.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu pasang <em>Siberian snake</em> berorientasi ortogonal memutar spin sebesar $180^\circ$ di sumbu horizontal tiap setengah putaran sehingga mengunci $\nu_s = 1/2$ konstan tak peduli berapa pun nilai energi $\gamma$!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang dua snake terpisah $180^\circ$ di cincin; 2. Kunci $\nu_s = 1/2$; 3. Jaga polarisasi jauh dari seluruh resonansi integer.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika <em>spin tune</em> terkunci tepat pada $\nu_s = 0{,}5$ oleh sepasang <em>Siberian snake</em>, berapa jaraknya terhadap resonansi integer terdekat ($\nu_s = 0$ dan $\nu_s = 1$)? <em>Kunci singkat:</em> Maksimal dan simetris sebesar $0{,}5$ satuan! <em>Latihan:</em> Mengapa desain <em>Siberian snake</em> jauh lebih praktis untuk RHIC dibanding untuk elektron berenergi sangat rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip dua-snake tanpa mengulas optimasi lapangan heliks 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Resonansi depolarisasi dan hilangnya polarisasi saat ramp</em> agar siap dipakai pada analisis <em>Polarimetri berkas (pengukuran polarisasi $P$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 20 (Spin Dynamics &amp; Siberian Snakes)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira magnet heliks <em>Siberian snake</em> boleh membelokkan lintasan orbit keluar sumbu secara permanen.</p>

  </details>

  <details>
  <summary><h3>D. Polarimetri berkas (pengukuran polarisasi $P$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengukur tingkat polarisasi berkas menggunakan asimetri hamburan kiri-kanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur tingkat polarisasi berkas menggunakan asimetri hamburan kiri-kanan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Polarimetri berkas (pengukuran polarisasi $P$)</em>.</li><li>Pendalaman materi mengenai dasar polarimetri hamburan CNI.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa membagi asimetri terukur dengan daya analisis $A_N$ sehingga melaporkan polarisasi terlalu rendah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Polarimeter mengukur laju hamburan kiri ($N_L$) dan kanan ($N_R$) dari target tipis karbon/gas hidrogen terpolarisasi; polarisasi adalah $P = \frac{1}{A_N}\frac{N_L - N_R}{N_L + N_R}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur $N_L$ dan $N_R$ dari target karbon; 2. Gunakan daya analisis diketahui $A_N$; 3. Evaluasi asimetri dan ketidakpastian statistik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu polarimeter berdaya analisis $A_N = 0{,}10$ mencatat $N_L = 1.060$ dan $N_R = 940$ peristiwa. Hitung asimetri mentah dan polarisasi berkas $P$! <em>Kunci singkat:</em> Asimetri $= 120 / 2.000 = 0{,}06$; polarisasi $P = 0{,}06 / 0{,}10 = 0{,}60$ ($60\%$). <em>Latihan:</em> Hitung polarisasi bila $N_L = 1.050$ dan $N_R = 950$ pada $A_N = 0{,}08$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dasar polarimetri hamburan CNI tanpa kalibrasi jet gas hidrogen.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Prinsip <em>Siberian Snake</em> (rotator spin $180^\circ$)</em> utuh, parameter di sini diteruskan ke <em>Signifikansi fisika polarisasi di RHIC dan EIC</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 20 (Spin Dynamics &amp; Siberian Snakes)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa membagi asimetri terukur dengan daya analisis $A_N$ sehingga melaporkan polarisasi terlalu rendah.</p>

  </details>

  <details>
  <summary><h3>E. Signifikansi fisika polarisasi di RHIC dan EIC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghubungkan pengukuran asimetri spin ganda ($A_{LL}$) ke misteri struktur spin proton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan pengukuran asimetri spin ganda ($A_{LL}$) ke misteri struktur spin proton.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Signifikansi fisika polarisasi di RHIC dan EIC</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan manfaat praktis polarisasi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyepelekan kenaikan kecil polarisasi dari $50\%$ ke $70\%$ padahal dampaknya berpangkat empat ($P^4$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menabrakkan dua berkas proton terpolarisasi searah vs berlawanan, fisikawan mengukur kontribusi spin gluon dan kuark laut terhadap total spin $1/2$ proton.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kualitas spin (<em>figure of merit</em> $P^4 \mathcal{L}$); 2. Ukur asimetri ganda $A_{LL}$; 3. Bandingkan dengan model QCD.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena <em>figure of merit</em> asimetri ganda sebanding $P^4 \mathcal{L}$, bandingkan keuntungan menaikkan polarisasi dari $P = 0{,}50$ menjadi $P = 0{,}70$! <em>Kunci singkat:</em> $(0{,}70/0{,}50)^4 = 1{,}4^4 \approx 3{,}84\times$ lebih efektif (setara menaikkan luminositas hampir $4\times$!). <em>Latihan:</em> Hitung faktor perbaikan bila $P$ naik dari $0{,}60$ ke $0{,}70$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan manfaat praktis polarisasi tanpa menurunkan teori QCD spin penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Polarimetri berkas (pengukuran polarisasi $P$)</em> dan mendasari keputusan pada <em>Prinsip simulasi <em>MAD-X</em> untuk desain kisi (<em>lattice</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 20 (Spin Dynamics &amp; Siberian Snakes)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyepelekan kenaikan kecil polarisasi dari $50\%$ ke $70\%$ padahal dampaknya berpangkat empat ($P^4$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Komputasi dan Simulasi Kisi Optik Sinkrotron</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Komputasi dan Simulasi Kisi Optik Sinkrotron melalui rangkaian materi: Prinsip simulasi <em>MAD-X</em> untuk desain kisi (<em>lattice</em>), Pelacakan <em>symplectic</em> untuk simulasi jangka panjang, Pencocokan bagian lurus interaksi (<em>low-beta insertion</em>), Analisis toleransi galat penjajaran magnet (<em>alignment errors</em>), Perbandingan hasil simulasi terhadap data komisioning nyata.</p>

  <details>
  <summary><h3>A. Prinsip simulasi <em>MAD-X</em> untuk desain kisi (<em>lattice</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami alur pemodelan urutan elemen magnet (dipol, kuadrupol, sextupol, drift).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami alur pemodelan urutan elemen magnet (dipol, kuadrupol, sextupol, drift).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Prinsip simulasi <em>MAD-X</em> untuk desain kisi (<em>lattice</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip desain lattice.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan pendekatan lensa tipis saat memvalidasi desain akhir cincin berenergi tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perangkat lunak standar industri seperti MAD-X menghitung fungsi optika ($\beta, \alpha, D$), tune ($Q_x, Q_y$), dan kromatisitas ($\xi$) secara otomatis dari daftar elemen cincin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan panjang dan kekuatan tiap elemen; 2. Rangkai menjadi sel FODO dan bagian lurus; 3. Jalankan perintah pencocokan (<em>matching</em>) ke tune target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sel FODO berpanjang total $L_{sel} = 100\text{ m}$ dengan sudut kemajuan fase $\mu = 90^\circ$ ($\pi/2\text{ rad}$). Berapa jumlah sel FODO yang dibutuhkan untuk menghasilkan tune total $Q = 64$? <em>Kunci singkat:</em> Tiap sel menyumbang $1/4$ osilasi, jadi butuh $64 \times 4 = 256$ sel FODO! <em>Latihan:</em> Hitung jumlah sel FODO bila sudut fase per sel dipilih $\mu = 60^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip desain lattice tanpa menyertakan sintaks skrip MAD-X lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Signifikansi fisika polarisasi di RHIC dan EIC</em>, uraian ini membuka jalan menuju <em>Pelacakan <em>symplectic</em> untuk simulasi jangka panjang</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 12 (Lattice Design &amp; Symplectic)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan pendekatan lensa tipis saat memvalidasi desain akhir cincin berenergi tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Pelacakan <em>symplectic</em> untuk simulasi jangka panjang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa integrator standar Runge-Kutta gagal pada jutaan putaran orbit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa integrator standar Runge-Kutta gagal pada jutaan putaran orbit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pelacakan <em>symplectic</em> untuk simulasi jangka panjang</em>.</li><li>Pendalaman materi mengenai pentingnya pelestarian volume ruang fase.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai solver ODE standar Python untuk melacak stabilitas orbit $10^6$ putaran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Integrator Runge-Kutta biasa tidak menjaga luas ruang fase sehingga menimbulkan drift energi palsu; <em>symplectic tracking</em> melestarikan struktur Hamiltonian selama jutaan putaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan peta drift dan tendangan (<em>kick</em>); 2. Jaga determinan Jacobian sama dengan $1{,}000$; 3. Jalankan pelacakan paralel ribuan partikel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah simulasi non-symplectic menimbulkan drift energi artifisial hanya $10^{-7}$ per putaran, berapa akumulasi galat palsunya setelah $10^6$ putaran ($\sim 90\text{ detik}$ di LHC)? <em>Kunci singkat:</em> $10^6 \times 10^{-7} = 0{,}10$ ($10\%$ galat tak fisik!). <em>Latihan:</em> Berapa total putaran di LHC selama $10$ jam penyimpanan ($T_{rev} = 89\,\mu\text{s}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pentingnya pelestarian volume ruang fase tanpa menurunkan teori grup symplectic.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip simulasi <em>MAD-X</em> untuk desain kisi (<em>lattice</em>)</em> dengan penerapan di <em>Pencocokan bagian lurus interaksi (<em>low-beta insertion</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 12 (Lattice Design &amp; Symplectic)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai solver ODE standar Python untuk melacak stabilitas orbit $10^6$ putaran.</p>

  </details>

  <details>
  <summary><h3>C. Pencocokan bagian lurus interaksi (<em>low-beta insertion</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana kuadrupol triplet akhir memfokuskan berkas sangat tajam menuju $\beta^*$ sentimeter.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana kuadrupol triplet akhir memfokuskan berkas sangat tajam menuju $\beta^*$ sentimeter.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pencocokan bagian lurus interaksi (<em>low-beta insertion</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada logika low-beta insertion.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menekan $\beta^*$ sekehendak hati tanpa memeriksa apakah ukuran berkas $\sqrt{\varepsilon\beta}$ meledak di dalam triplet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk memaksimalkan luminositas di IP, bagian lurus memakai kuadrupol triplet berapertur lebar yang menekan $\beta^*$ menjadi $15\text{–}30\text{ cm}$ sambil menaikkan $\beta$ hingga ribuan meter di magnet triplet.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jaga ukuran berkas $\sqrt{\varepsilon\beta_{max}}$ tetap di dalam apertur triplet; 2. Koreksi kromatisitas besar yang muncul; 3. Kembalikan optika secara simetris ke sel FODO busur.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $\beta^* = 0{,}25\text{ m}$ di IP dan jarak kuadrupol triplet terdekat adalah $L^* = 23\text{ m}$, hitung perkiraan $\beta(L^<em>) \approx \beta^</em> + (L^<em>)^2/\beta^</em>$! <em>Kunci singkat:</em> $0{,}25 + 529/0{,}25 \approx 2.116\text{ m}$ (sangat besar - sebabnya triplet wajib berapertur sangat lebar!). <em>Latihan:</em> Hitung $\beta(L^<em>)$ apabila $\beta^</em>$ ditekan lebih tajam menjadi $0{,}15\text{ m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada logika low-beta insertion tanpa menyertakan tabel posisi magnet triplet.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pelacakan <em>symplectic</em> untuk simulasi jangka panjang</em> agar siap dipakai pada analisis <em>Analisis toleransi galat penjajaran magnet (<em>alignment errors</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 12 (Lattice Design &amp; Symplectic)</p>

  <h4>Kesalahan umum</h4>
  <p>Menekan $\beta^*$ sekehendak hati tanpa memeriksa apakah ukuran berkas $\sqrt{\varepsilon\beta}$ meledak di dalam triplet.</p>

  </details>

  <details>
  <summary><h3>D. Analisis toleransi galat penjajaran magnet (<em>alignment errors</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai sensitivitas distorsi orbit tertutup terhadap pergeseran sub-milimeter kuadrupol.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai sensitivitas distorsi orbit tertutup terhadap pergeseran sub-milimeter kuadrupol.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Analisis toleransi galat penjajaran magnet (<em>alignment errors</em>)</em>.</li><li>Pendalaman materi mengenai sensitivitas galat magnet.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap kesalahan posisi kuadrupol $1\text{ mm}$ tidak signifikan pada cincin kilometer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran transversal kuadrupol $\Delta x_q$ memberikan tendangan dipol parasitik $\Delta\theta = -kL\,\Delta x_q$ yang mendistorsi seluruh orbit cincin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan toleransi geser mekanis survei ($\sim 0{,}1\text{ mm}$); 2. Simulasikan ratusan distribusi galat acak; 3. Pastikan magnet korektor memiliki cadangan arus memadai.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kuadrupol memiliki kekuatan $kL = 0{,}05\text{ m}^{-1}$ dan tergeser $\Delta x_q = 0{,}5\text{ mm}$ dari sumbu desain. Hitung sudut tendangan dipol parasitik $\Delta\theta$! <em>Kunci singkat:</em> $0{,}05 \times 0{,}5\text{ mm} = 0{,}025\text{ mrad}$ ($25\,\mu\text{rad}$). <em>Latihan:</em> Berapa simpangan orbit maksimum kasar jika nilai $\beta$ di lokasi itu $100\text{ m}$ ($\Delta x \approx \beta \Delta\theta$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sensitivitas galat magnet tanpa teknik survei laser tracker.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pencocokan bagian lurus interaksi (<em>low-beta insertion</em>)</em> utuh, parameter di sini diteruskan ke <em>Perbandingan hasil simulasi terhadap data komisioning nyata</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 12 (Lattice Design &amp; Symplectic)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kesalahan posisi kuadrupol $1\text{ mm}$ tidak signifikan pada cincin kilometer.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan hasil simulasi terhadap data komisioning nyata</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami metode validasi model optika memakai <em>optics measurements</em> berbasis AC dipole.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami metode validasi model optika memakai <em>optics measurements</em> berbasis AC dipole.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbandingan hasil simulasi terhadap data komisioning nyata</em>.</li><li>Pendalaman materi mengenai metrik beta-beating.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melanjutkan kenaikan luminositas penuh saat <em>beta-beating</em> masih melampaui $20\%$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada tahap komisioning, model simulasi dicocokkan terhadap <em>beta-beating</em> ($\Delta\beta/\beta$) terukur; kesalahan di bawah $5\text{–}10\%$ menunjukkan optika sehat.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur fase dan amplitudo osilasi di ratusan BPM; 2. Bandingkan terhadap prediksi model MAD-X; 3. Terapkan koreksi lokal pada kuadrupol yang meleset.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika model memprediksi $\beta = 100\text{ m}$ dan hasil ukur AC dipole adalah $108\text{ m}$, hitung persentase <em>beta-beating</em> $\Delta\beta/\beta$! <em>Kunci singkat:</em> $+8\%$ (masih wajar sebelum koreksi lokal, namun ditargetkan ditekan $< 5\%$). <em>Latihan:</em> Berapa persen perubahan ukuran berkas $\sigma_x \propto \sqrt{\beta}$ akibat beta-beating $+8\%$ tersebut?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas metrik beta-beating tanpa menurunkan analisis harmonik fase BPM.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Analisis toleransi galat penjajaran magnet (<em>alignment errors</em>)</em> dan mendasari keputusan pada <em>Tahapan siklus fill: Injection, Ramp, Squeeze, Adjust, dan Stable Beams</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 12 (Lattice Design &amp; Symplectic)</p>

  <h4>Kesalahan umum</h4>
  <p>Melanjutkan kenaikan luminositas penuh saat <em>beta-beating</em> masih melampaui $20\%$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Operasi Harian dan Siklus Fill Collider</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Operasi Harian dan Siklus Fill Collider melalui rangkaian materi: Tahapan siklus fill: Injection, Ramp, Squeeze, Adjust, dan Stable Beams, Strategi <em>luminosity leveling</em> untuk meratakan beban detektor, Pengelolaan jadwal tahunan: Proton-Proton, Ion Berat, dan Technical Stop, Analisis ketersediaan dan akar penyebab <em>beam dump</em>, Pengelolaan energi tersimpan dan keselamatan kriogenik darurat.</p>

  <details>
  <summary><h3>A. Tahapan siklus fill: Injection, Ramp, Squeeze, Adjust, dan Stable Beams</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan urutan langkah operasional dari penyuntikan pertama hingga deklarasi tabrakan fisika.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan urutan langkah operasional dari penyuntikan pertama hingga deklarasi tabrakan fisika.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Tahapan siklus fill: Injection, Ramp, Squeeze, Adjust, dan Stable Beams</em>.</li><li>Pendalaman materi mengenai alur operasi collider.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membuka tegangan penuh detektor pelacak sebelum status <em>Stable Beams</em> dideklarasikan aman.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu <em>fill</em> LHC memakan waktu sekitar $1\text{–}2$ jam persiapan (<em>injection</em> + <em>ramp</em> + <em>squeeze</em> $\beta^<em>$ + </em>adjust* tabrakan) lalu diikuti $8\text{–}15$ jam <em>Stable Beams</em> bagi detektor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Isi cincin dari injektor; 2. Naikkan medan dan energi ke puncak; 3. Perkecil $\beta^<em>$ (</em>squeeze*) lalu tabrakkan berkas di IP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika waktu persiapan (<em>turnaround</em>) satu fill adalah $2$ jam dan waktu <em>Stable Beams</em> adalah $10$ jam, berapa efisiensi waktu fisika bersih ($10/12$) dalam satu siklus? <em>Kunci singkat:</em> $10 / 12 \approx 83{,}3\%$. <em>Latihan:</em> Berapa efisiensi waktu bersih jika waktu persiapan berhasil dipangkas menjadi $1$ jam?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan alur operasi collider tanpa protokol perangkat lunak kontrol ruang kendali.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perbandingan hasil simulasi terhadap data komisioning nyata</em>, uraian ini membuka jalan menuju <em>Strategi <em>luminosity leveling</em> untuk meratakan beban detektor</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 22 &amp; Bab 24 (Collider Operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Membuka tegangan penuh detektor pelacak sebelum status <em>Stable Beams</em> dideklarasikan aman.</p>

  </details>

  <details>
  <summary><h3>B. Strategi <em>luminosity leveling</em> untuk meratakan beban detektor</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa collider modern sengaja menahan luminositas puncak agar stabil lebih lama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa collider modern sengaja menahan luminositas puncak agar stabil lebih lama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Strategi <em>luminosity leveling</em> untuk meratakan beban detektor</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep leveling.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memaksakan puncak luminositas awal terlalu tinggi yang justru menjenuhkan trigger dan membuat data tak terpakai.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan memisahkan berkas sedikit atau mengecilkan $\beta^<em>$ bertahap seiring menyusutnya jumlah proton, laju </em>pile-up* dijaga datar pada batas nyaman detektor sepanjang fill.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan ambang <em>pile-up</em> maksimum detektor; 2. Kurangi pemisahan IP bertahap selama fill; 3. Maksimalkan luminositas terintegrasi harian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila kapasitas maksimum detektor adalah $\mathcal{L}_{level} = 2{,}0\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$ selama $8$ jam penuh ($28.800\text{ s}$), hitung luminositas terintegrasi dalam $\text{pb}^{-1}$ dan $\text{fb}^{-1}$! <em>Kunci singkat:</em> $2\times 10^{34} \times 28.800 = 5{,}76\times 10^{38}\text{ cm}^{-2} = 576\text{ pb}^{-1} = 0{,}576\text{ fb}^{-1}$. <em>Latihan:</em> Hitung total $\text{fb}^{-1}$ dalam $100$ hari operasi efektif serupa.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep leveling tanpa merancang algoritma umpan balik real-time.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Tahapan siklus fill: Injection, Ramp, Squeeze, Adjust, dan Stable Beams</em> dengan penerapan di <em>Pengelolaan jadwal tahunan: Proton-Proton, Ion Berat, dan Technical Stop</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 22 &amp; Bab 24 (Collider Operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksakan puncak luminositas awal terlalu tinggi yang justru menjenuhkan trigger dan membuat data tak terpakai.</p>

  </details>

  <details>
  <summary><h3>C. Pengelolaan jadwal tahunan: Proton-Proton, Ion Berat, dan Technical Stop</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami pembagian kalender tahunan collider antara produksi data dan pemeliharaan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pembagian kalender tahunan collider antara produksi data dan pemeliharaan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengelolaan jadwal tahunan: Proton-Proton, Ion Berat, dan Technical Stop</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan kerangka perencanaan operasi tahunan umum.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengasumsikan collider beroperasi penuh $8.760$ jam per tahun tanpa henti pemeliharaan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dalam satu tahun, collider biasanya menjalankan $\sim 6\text{–}7$ bulan fisika $pp$, $1$ bulan tabrakan ion berat, dan sisanya untuk <em>Technical Stop</em> serta perawatan musim dingin.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total jam <em>Stable Beams</em> target; 2. Jadwalkan kalibrasi khusus (VdM scan, low-pileup); 3. Sisihkan waktu pemeliharaan kriogenik dan vakum.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu tahun operasi memiliki $150$ hari fisika $pp$ dengan efisiensi <em>Stable Beams</em> $45\%$ per hari. Hitung total jam tabrakan fisika aktual dalam setahun! <em>Kunci singkat:</em> $150 \times 24 \times 0{,}45 = 1.620$ jam. <em>Latihan:</em> Berapa total $\text{fb}^{-1}$ terkumpul jika rata-rata $\mathcal{L} = 1{,}5\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$ ($\approx 0{,}054\text{ fb}^{-1}$/jam)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan kerangka perencanaan operasi tahunan umum.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Strategi <em>luminosity leveling</em> untuk meratakan beban detektor</em> agar siap dipakai pada analisis <em>Analisis ketersediaan dan akar penyebab <em>beam dump</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 22 &amp; Bab 24 (Collider Operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengasumsikan collider beroperasi penuh $8.760$ jam per tahun tanpa henti pemeliharaan.</p>

  </details>

  <details>
  <summary><h3>D. Analisis ketersediaan dan akar penyebab <em>beam dump</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengevaluasi keandalan sistem dari distribusi pemicu <em>premature dump</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi keandalan sistem dari distribusi pemicu <em>premature dump</em>.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Analisis ketersediaan dan akar penyebab <em>beam dump</em></em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada klasifikasi operasional.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghapus log dump UFO tanpa mengaitkannya dengan pola lokasi magnet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penyebab umum <em>premature dump</em> meliputi gangguan listrik (badai petir), <em>quench</em> magnet, trip klystron RF, serta lonjakan BLM akibat partikel debu mikro (<em>UFO / Unidentified Falling Objects</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Klasifikasikan tiap dump berdasarkan subsistem pemicu; 2. Hitung rata-rata jam hilang per jenis gangguan; 3. Prioritaskan perbaikan pada penyumbang terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $100$ fill dalam satu musim: $60$ diakhiri sengaja oleh operator (optimal), $15$ akibat trip RF, $15$ akibat kelistrikan/kriogenik, dan $10$ akibat UFO/BLM. Hitung persentase fill yang berakhir prematur! <em>Kunci singkat:</em> $40 / 100 = 40\%$. <em>Latihan:</em> Berapa persen peningkatan jumlah fill normal bila gangguan RF dipangkas separuhnya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada klasifikasi operasional tanpa analisis statistika keandalan lanjut.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengelolaan jadwal tahunan: Proton-Proton, Ion Berat, dan Technical Stop</em> utuh, parameter di sini diteruskan ke <em>Pengelolaan energi tersimpan dan keselamatan kriogenik darurat</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 22 &amp; Bab 24 (Collider Operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghapus log dump UFO tanpa mengaitkannya dengan pola lokasi magnet.</p>

  </details>

  <details>
  <summary><h3>E. Pengelolaan energi tersimpan dan keselamatan kriogenik darurat</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memastikan tidak ada ledakan tekanan helium saat terjadi pelepasan mendadak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan tidak ada ledakan tekanan helium saat terjadi pelepasan mendadak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengelolaan energi tersimpan dan keselamatan kriogenik darurat</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip bahaya kriogenik dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan bahaya asfiksia gas helium tak berbau saat memasuki area tertutup pasca-quench.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemanasan cepat helium superfluida akibat <em>quench</em> besar mengubah cairan menjadi gas bervolume ratusan kali lipat; katup pelepas tekanan (<em>relief valves</em>) dan sistem pemulihan helium melindungi terowongan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau tekanan dan level helium di setiap sektor; 2. Sediakan ventilasi darurat dan sensor kekurangan oksigen (ODH); 3. Latih prosedur evakuasi personel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Rasio pemuaian helium cair ke gas suhu ruang sekitar $750\times$ lipat. Jika $100\text{ L}$ helium cair menguap penuh ke suhu ruang pada $1\text{ atm}$, berapa meter kubik gas helium yang terbentuk? <em>Kunci singkat:</em> $100 \times 750 = 75.000\text{ L} = 75\text{ m}^3$! <em>Latihan:</em> Mengapa sensor oksigen (<em>Oxygen Deficiency Hazard</em>) wajib dipasang di sepanjang terowongan superkonduktor?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip bahaya kriogenik dasar tanpa protokol tanggap darurat resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Analisis ketersediaan dan akar penyebab <em>beam dump</em></em> dan mendasari keputusan pada <em>Evaluasi terpadu 1: Anggaran energi, medan, dan radiasi LEP vs LHC</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 22 &amp; Bab 24 (Collider Operations)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan bahaya asfiksia gas helium tak berbau saat memasuki area tertutup pasca-quench.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Hitungan Terpadu Sinkrotron & Collider</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Hitungan Terpadu Sinkrotron & Collider melalui rangkaian materi: Evaluasi terpadu 1: Anggaran energi, medan, dan radiasi LEP vs LHC, Evaluasi terpadu 2: Optimasi luminositas collider dari parameter berkas, Evaluasi terpadu 3: Memilih parameter cincin FCC-hh $100\text{ TeV}$, Diagnosa masalah nyata: <em>tune shift</em>, <em>quench</em>, dan <em>beta-beating</em>, Ringkasan kesalahan umum pemodelan collider.</p>

  <details>
  <summary><h3>A. Evaluasi terpadu 1: Anggaran energi, medan, dan radiasi LEP vs LHC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung dalam satu rangkaian perbandingan langsung LEP $100\text{ GeV}$ vs LHC $6{,}8\text{ TeV}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dalam satu rangkaian perbandingan langsung LEP $100\text{ GeV}$ vs LHC $6{,}8\text{ TeV}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 1: Anggaran energi, medan, dan radiasi LEP vs LHC</em>.</li><li>Pendalaman materi mengenai bab 1 dan Bab 4 dalam satu perhitungan pembanding.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membandingkan daya radiasi hanya dari besaran energi tanpa melihat massa pangkat empat ($1/m^4$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Perbandingan kuantitatif mengungkap mengapa elektron dibatasi radiasi $E^4/\rho$ sedangkan proton dibatasi medan magnet $B$ maksimum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\gamma$ masing-masing; 2. Hitung rigiditas $B\rho$ dan kuat medan $B$; 3. Hitung rugi radiasi $U_0$ per putaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada $\rho = 2.800\text{ m}$, hitung $U_0$ untuk elektron $50\text{ GeV}$ ($C_\gamma = 8{,}85\times 10^{-5}$) dan proton $6.800\text{ GeV}$ ($C_\gamma = 7{,}78\times 10^{-18}$)! <em>Kunci singkat:</em> Elektron $50\text{ GeV}$: $U_0 \approx 0{,}198\text{ GeV}$ ($198\text{ MeV}$); proton $6{,}8\text{ TeV}$: $U_0 \approx 5{,}9\text{ keV}$ (lebih kecil $33.000\times$ meskipun energinya $136\times$ lebih tinggi!). <em>Latihan:</em> Hitung rasio rugi radiasi bila elektron dinaikkan ke $100\text{ GeV}$ ($16\times$ lebih besar dari $50\text{ GeV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 1 dan Bab 4 dalam satu perhitungan pembanding.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengelolaan energi tersimpan dan keselamatan kriogenik darurat</em>, uraian ini membuka jalan menuju <em>Evaluasi terpadu 2: Optimasi luminositas collider dari parameter berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4, 11 &amp; 22</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan daya radiasi hanya dari besaran energi tanpa melihat massa pangkat empat ($1/m^4$).</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi terpadu 2: Optimasi luminositas collider dari parameter berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung dampak gabungan penurunan $\beta^*$, kenaikan $N$, dan sudut silang terhadap $\mathcal{L}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dampak gabungan penurunan $\beta^*$, kenaikan $N$, dan sudut silang terhadap $\mathcal{L}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 2: Optimasi luminositas collider dari parameter berkas</em>.</li><li>Pendalaman materi mengenai bab 2 dan Bab 5 dalam satu studi kasus.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa mengalikan faktor reduksi sudut silang $F$ setelah menghitung rumus <em>head-on</em>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meningkatkan luminositas memerlukan keseimbangan antara fokus $\beta^*$ tajam, arus $N$ tinggi, dan kompensasi sudut silang $F$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\sigma^* = \sqrt{\varepsilon\beta^*}$; 2. Evaluasi faktor Piwinski dan $F$; 3. Hitung $\mathcal{L}$ akhir dan <em>pile-up</em> $\mu$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah collider memiliki $f_{rev} n_b = 3\times 10^7\text{ Hz}$, $N = 1{,}5\times 10^{11}$, dan $\sigma_x^* = \sigma_y^* = 15\,\mu\text{m}$ ($1{,}5\times 10^{-3}\text{ cm}$), dengan faktor sudut silang $F = 0{,}80$. Hitung luminositas akhir! <em>Kunci singkat:</em> $\mathcal{L}_{head-on} = (3\times 10^7 \times 2{,}25\times 10^{22})/(4\pi \times 2{,}25\times 10^{-6}) \approx 2{,}39\times 10^{34}$; dikali $0{,}80 \approx 1{,}91\times 10^{34}\text{ cm}^{-2}\text{s}^{-1}$. <em>Latihan:</em> Hitung ulang luminositas jika <em>crab cavity</em> memulihkan $F = 1{,}00$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 2 dan Bab 5 dalam satu studi kasus.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Evaluasi terpadu 1: Anggaran energi, medan, dan radiasi LEP vs LHC</em> dengan penerapan di <em>Evaluasi terpadu 3: Memilih parameter cincin FCC-hh $100\text{ TeV}$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4, 11 &amp; 22</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan faktor reduksi sudut silang $F$ setelah menghitung rumus <em>head-on</em>.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi terpadu 3: Memilih parameter cincin FCC-hh $100\text{ TeV}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyusun estimasi kasar keliling, jumlah dipol, dan daya radiasi sinkrotron FCC-hh.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun estimasi kasar keliling, jumlah dipol, dan daya radiasi sinkrotron FCC-hh.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 3: Memilih parameter cincin FCC-hh $100\text{ TeV}$</em>.</li><li>Pendalaman materi mengenai bab 4 dan Bab 12 dalam proyeksi collider masa depan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira radiasi sinkrotron proton selalu tetap nol bahkan pada skala energi $50\text{ TeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada energi $50\text{ TeV}$ per berkas proton, radiasi sinkrotron tidak lagi dapat diabaikan sepenuhnya meski tetap jauh di bawah elektron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\rho = pc/(0{,}3 B)$ pada $B = 16\text{ T}$; 2. Evaluasi keliling $C = 2\pi\rho/f_{fill}$; 3. Hitung $U_0$ dan $P_{SR}$ pada arus $0{,}5\text{ A}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk FCC-hh ($E = 50\text{ TeV}$ proton, $B = 16\text{ T}$, $\rho \approx 10.400\text{ m}$), hitung rugi energi radiasi per putaran $U_0$ ($C_\gamma = 7{,}78\times 10^{-18}$) dan daya $P_{SR}$ pada arus $I = 0{,}5\text{ A}$! <em>Kunci singkat:</em> $U_0 = 7{,}78\times 10^{-18} \times (5\times 10^4)^4 / 10.400 \approx 4{,}68\text{ MeV}$/putaran; $P_{SR} = 0{,}5 \times 4{,}68\text{ MW} \approx 2{,}34\text{ MW}$ per berkas! <em>Latihan:</em> Berapa total panas radiasi sinkrotron untuk dua berkas berlawanan arah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 4 dan Bab 12 dalam proyeksi collider masa depan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Evaluasi terpadu 2: Optimasi luminositas collider dari parameter berkas</em> agar siap dipakai pada analisis <em>Diagnosa masalah nyata: <em>tune shift</em>, <em>quench</em>, dan <em>beta-beating</em></em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4, 11 &amp; 22</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira radiasi sinkrotron proton selalu tetap nol bahkan pada skala energi $50\text{ TeV}$.</p>

  </details>

  <details>
  <summary><h3>D. Diagnosa masalah nyata: <em>tune shift</em>, <em>quench</em>, dan <em>beta-beating</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengidentifikasi akar masalah berdasarkan kombinasi gejala pada panel ruang kendali.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi akar masalah berdasarkan kombinasi gejala pada panel ruang kendali.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Diagnosa masalah nyata: <em>tune shift</em>, <em>quench</em>, dan <em>beta-beating</em></em>.</li><li>Pendalaman materi mengenai subbab ini melatih penalaran diagnosa operasional tingkat sistem.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan pergeseran tune saat menaikkan arus dan menyalahkan sistem vakum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga masalah utama collider memiliki sidik jari berbeda pada diagnostik BBQ, BLM, dan peta BPM.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa apakah ada lonjakan BLM lokal sebelum dump; 2. Cek apakah puncak FFT tune bergeser ke resonansi; 3. Audit data beta-beating pasca-penggantian magnet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Saat arus bunch dinaikkan $2\times$, luminositas awalnya melonjak tetapi umur berkas langsung anjlok sementara titik kerja tune bergeser $+0{,}015$. Fenomena apa yang paling dicurigai? <em>Kunci singkat:</em> Efek <em>beam-beam tune shift</em> yang mendorong partikel mendekati garis resonansi. <em>Latihan:</em> Mengapa menggeser sedikit titik kerja tune kuadrupol trim dapat segera memulihkan umur berkas?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini melatih penalaran diagnosa operasional tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi terpadu 3: Memilih parameter cincin FCC-hh $100\text{ TeV}$</em> utuh, parameter di sini diteruskan ke <em>Ringkasan kesalahan umum pemodelan collider</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4, 11 &amp; 22</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan pergeseran tune saat menaikkan arus dan menyalahkan sistem vakum.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan kesalahan umum pemodelan collider</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mencegah kekeliruan satuan, konvensi faktor $2$, dan asumsi linear pada masalah energi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mencegah kekeliruan satuan, konvensi faktor $2$, dan asumsi linear pada masalah energi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ringkasan kesalahan umum pemodelan collider</em>.</li><li>Pendalaman materi mengenai subbab ini menyediakan daftar cek kewajaran angka sebelum penutup.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menuliskan luminositas dalam satuan $\text{m}^{-2}\text{s}^{-1}$ lalu mengalikannya langsung dengan penampang lintang dalam $\text{cm}^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kesalahan paling sering meliputi mencampur $\text{cm}^{-2}$ dan $\text{m}^{-2}$, melupakan faktor $f_{fill}$, memakai rumus target diam bagi collider, dan mengabaikan energi transisi $\gamma_{tr}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satuan akhir $\mathcal{L}$ ($\text{cm}^{-2}\text{s}^{-1}$); 2. Cek apakah $\sqrt{s} = 2E$ atau $\sqrt{2Em}$; 3. Validasi $\beta < 1$ dan $\gamma > \gamma_{tr}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah berkas elektron $100\text{ GeV}$ dan positron $100\text{ GeV}$ bertabrakan lurus, mana nilai $\sqrt{s}$ yang benar: $100\text{ GeV}$, $200\text{ GeV}$, atau $\sim 0{,}32\text{ GeV}$? <em>Kunci singkat:</em> $200\text{ GeV}$ ($2E_{beam}$). <em>Latihan:</em> Berapa $\sqrt{s}$ apabila satu berkas $100\text{ GeV}$ menumbuk positron diam?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyediakan daftar cek kewajaran angka sebelum penutup.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Diagnosa masalah nyata: <em>tune shift</em>, <em>quench</em>, dan <em>beta-beating</em></em> dan mendasari keputusan pada <em>Peta besar seri Akselerator: Buku 01 hingga Buku 02</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, PDG Review</p>

  <h4>Kesalahan umum</h4>
  <p>Menuliskan luminositas dalam satuan $\text{m}^{-2}\text{s}^{-1}$ lalu mengalikannya langsung dengan penampang lintang dalam $\text{cm}^2$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Lembar Rumus Cepat, dan Transisi ke Buku 03</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sintesis, Lembar Rumus Cepat, dan Transisi ke Buku 03 melalui rangkaian materi: Peta besar seri Akselerator: Buku 01 hingga Buku 02, Penutup Buku 02 dan jembatan ke Detektor Jejak (Buku 03), Lampiran lembar rumus cepat sinkrotron dan collider, Glosarium istilah kunci collider dan satuan luminositas, Daftar cek kesiapan perancangan cincin sinkrotron, Indeks perbandingan cepat seluruh tabel parameter mesin.</p>

  <details>
  <summary><h3>A. Peta besar seri Akselerator: Buku 01 hingga Buku 02</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyatukan seluruh pengetahuan dari siklotron sederhana hingga collider energi $\text{TeV}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyatukan seluruh pengetahuan dari siklotron sederhana hingga collider energi $\text{TeV}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peta besar seri Akselerator: Buku 01 hingga Buku 02</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum integrasi Buku 01–02.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mempelajari LHC sebagai mesin tunggal tanpa memahami peran kritis rantai injektor sebelumnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 01 membahas bagaimana mempercepat partikel dengan mesin kompak, Buku 02 membahas cara menyimpan dan menabrakkannya pada energi tertinggi, dan Buku 03 membahas cara mendeteksi jejak hasil tabrakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan rantai injektor (Buku 01) ke cincin collider (Buku 02); 2. Pastikan transisi kinematika $\sqrt{s}$ dan luminositas; 3. Siapkan pintu masuk ke detektor jejak (Buku 03).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rantai LHC (Linac4 $\to$ PSB $\to$ PS $\to$ SPS $\to$ LHC), proton masuk pada $0{,}16\text{ GeV}$ dan bertabrakan pada $6.800\text{ GeV}$ per berkas. Hitung faktor kenaikan energi total seluruh rantai! <em>Kunci singkat:</em> $6.800 / 0{,}16 = 42.500\times$! <em>Latihan:</em> Sebutkan satu subsistem fisika yang wajib terus ada di seluruh lima tahap tersebut.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum integrasi Buku 01–02 tanpa menguraikan fisika detektor (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Ringkasan kesalahan umum pemodelan collider</em>, uraian ini membuka jalan menuju <em>Penutup Buku 02 dan jembatan ke Detektor Jejak (Buku 03)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–11 &amp; 22</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari LHC sebagai mesin tunggal tanpa memahami peran kritis rantai injektor sebelumnya.</p>

  </details>

  <details>
  <summary><h3>B. Penutup Buku 02 dan jembatan ke Detektor Jejak (Buku 03)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghubungkan parameter berkas di IP menuju syarat resolusi spasial detektor di sekitarnya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan parameter berkas di IP menuju syarat resolusi spasial detektor di sekitarnya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penutup Buku 02 dan jembatan ke Detektor Jejak (Buku 03)</em>.</li><li>Pendalaman materi mengenai seluruh cakupan Buku 02 (<em>Synchrotron dan Collider</em>).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira jejak partikel berenergi puluhan $\text{GeV}$ melengkung tajam seperti spiral kecil di kamar kabut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tingginya <em>pile-up</em> dan laju crossing $40\text{ MHz}$ di titik interaksi collider langsung menentukan betapa cepat dan tahan radiasinya detektor jejak silikon yang dibahas di Buku 03.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Transfer parameter $\sigma_z$, $\mu$, dan jarak bunch $25\text{ ns}$; 2. Evaluasi medan magnet solenoid di sekitar IP; 3. Lanjutkan ke Buku 03 (Detektor Jejak: Kamar Kabut hingga Tracking Silikon).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika partikel bermuatan ber-momentum $p_T = 10\text{ GeV}/c$ bergerak di dalam medan solenoid detektor $B = 4{,}0\text{ T}$ (CMS), hitung radius lengkung jejaknya $R = p_T / (0{,}3 B)$! <em>Kunci singkat:</em> $R = 10 / (0{,}3 \times 4{,}0) \approx 8{,}33\text{ m}$ (sangat lurus - alasan detektor butuh resolusi mikrometer di Buku 03!). <em>Latihan:</em> Hitung radius lengkung bagi partikel ber-$p_T = 100\text{ GeV}/c$ di medan $4{,}0\text{ T}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 02 (<em>Synchrotron dan Collider</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta besar seri Akselerator: Buku 01 hingga Buku 02</em> dengan penerapan di <em>Lampiran lembar rumus cepat sinkrotron dan collider</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–11 &amp; 22</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jejak partikel berenergi puluhan $\text{GeV}$ melengkung tajam seperti spiral kecil di kamar kabut.</p>

  </details>

  <details>
  <summary><h3>C. Lampiran lembar rumus cepat sinkrotron dan collider</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan acuan ringkas satu halaman seluruh persamaan inti Buku 02.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan acuan ringkas satu halaman seluruh persamaan inti Buku 02.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Lampiran lembar rumus cepat sinkrotron dan collider</em>.</li><li>Pendalaman materi mengenai lampiran ini merangkum rumus cepat.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan $1\text{ fb} = 10^{-36}\text{ cm}^2$ (itu adalah $1\text{ pb}$; $1\text{ fb} = 10^{-39}\text{ cm}^2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lampiran merangkum $\sqrt{s} = 2E$, $\sigma_x = \sqrt{\varepsilon\beta}$, $\gamma_{tr} = 1/\sqrt{\alpha_c}$, $U_0 = C_\gamma E^4/\rho$, $\mathcal{L} = f_{rev} n_b N_1 N_2 F / (4\pi\sigma_x^<em>\sigma_y^</em>)$, dan $\eta = -\ln\tan(\theta/2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan satuan konsisten sebelum substitusi; 2. Gunakan untuk verifikasi cepat laporan desain; 3. Rujuk Wiedemann (2015) dan PDG (2024) untuk detail penuh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek cepat tiga nilai: $\sqrt{s}$ collider $7\text{ TeV}+7\text{ TeV}$, $1\text{ fb}$ dalam $\text{cm}^2$, dan nilai $\eta$ pada $\theta = 90^\circ$! <em>Kunci singkat:</em> $14\text{ TeV}$; $10^{-39}\text{ cm}^2$; $\eta = 0$. <em>Latihan:</em> Berapa nilai $1\text{ pb}$ dalam satuan $\text{cm}^2$?</p>

  <h4>Batas Cakupan</h4>
  <p>Lampiran ini merangkum rumus cepat tanpa menurunkan teori baru.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penutup Buku 02 dan jembatan ke Detektor Jejak (Buku 03)</em> agar siap dipakai pada analisis <em>Glosarium istilah kunci collider dan satuan luminositas</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $1\text{ fb} = 10^{-36}\text{ cm}^2$ (itu adalah $1\text{ pb}$; $1\text{ fb} = 10^{-39}\text{ cm}^2$).</p>

  </details>

  <details>
  <summary><h3>D. Glosarium istilah kunci collider dan satuan luminositas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyeragamkan terminologi teknis (bunch, bucket, pile-up, emittance, quench, beta-star).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeragamkan terminologi teknis (bunch, bucket, pile-up, emittance, quench, beta-star).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Glosarium istilah kunci collider dan satuan luminositas</em>.</li><li>Pendalaman materi mengenai glosarium ini memuat definisi operasional ringkas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan <em>fb</em> (satuan penampang lintang) dengan $\text{fb}^{-1}$ (satuan luminositas terintegrasi).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium membedakan besaran laju seketika ($\mathcal{L}$, $\text{cm}^{-2}\text{s}^{-1}$) dari data terintegrasi ($\int\mathcal{L}\,dt$, $\text{fb}^{-1}$) serta istilah operasional fill.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek satuan setiap istilah teknis; 2. Bedakan <em>barn</em>, <em>pb</em>, dan <em>fb</em>; 3. Gunakan istilah konsisten pada laporan eksperimen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Konversikan luminositas terintegrasi sebesar $150\text{ fb}^{-1}$ ke dalam satuan $\text{pb}^{-1}$ dan $\text{cm}^{-2}$! <em>Kunci singkat:</em> $150.000\text{ pb}^{-1}$ atau $1{,}5 \times 10^{41}\text{ cm}^{-2}$. <em>Latihan:</em> Jika proses memiliki $\sigma = 10\text{ fb}$, berapa peristiwa yang terkumpul dalam $150\text{ fb}^{-1}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Glosarium ini memuat definisi operasional ringkas tanpa rincian historis.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Lampiran lembar rumus cepat sinkrotron dan collider</em> utuh, parameter di sini diteruskan ke <em>Daftar cek kesiapan perancangan cincin sinkrotron</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan <em>fb</em> (satuan penampang lintang) dengan $\text{fb}^{-1}$ (satuan luminositas terintegrasi).</p>

  </details>

  <details>
  <summary><h3>E. Daftar cek kesiapan perancangan cincin sinkrotron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan daftar periksa evaluasi akhir kelayakan satu rancangan sinkrotron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan daftar periksa evaluasi akhir kelayakan satu rancangan sinkrotron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Daftar cek kesiapan perancangan cincin sinkrotron</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan daftar cek konseptual.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyetujui desain magnet akhir sebelum memverifikasi ruang untuk sistem <em>beam dump</em> dan kolimasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa meliputi: rigiditas puncak, rasio ramp injektor, titik kerja tune aman, energi transisi, anggaran radiasi sinkrotron, kebutuhan vakum UHV, serta kolimasi/beam dump.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Verifikasi ketujuh aspek kritis berurutan; 2. Tandai batas margin keselamatan; 3. Evaluasi kebutuhan pendinginan kriogenik bila memakai magnet superkonduktor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah desain memiliki margin <em>dynamic aperture</em> $10\,\sigma$, margin <em>quench</em> $3\times$, dan titik kerja tune $0{,}31$ (jauh dari $0{,}25$ dan $0{,}333$), berapa dari $3$ kriteria stabilitas utama yang terpenuhi? <em>Kunci singkat:</em> $3/3$ ($100\%$ kriteria stabilitas terpenuhi!). <em>Latihan:</em> Mengapa pemeriksaan margin <em>turnaround</em> dan <em>abort gap</em> tetap wajib dilakukan sebelum komisioning?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan daftar cek konseptual tanpa standar regulasi gedung spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Glosarium istilah kunci collider dan satuan luminositas</em> dan mendasari keputusan pada <em>Indeks perbandingan cepat seluruh tabel parameter mesin</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–11 &amp; 22</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui desain magnet akhir sebelum memverifikasi ruang untuk sistem <em>beam dump</em> dan kolimasi.</p>

  </details>

  <details>
  <summary><h3>F. Indeks perbandingan cepat seluruh tabel parameter mesin</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan ringkasan komparatif angka referensi LHC, HL-LHC, LEP, dan RHIC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan ringkasan komparatif angka referensi LHC, HL-LHC, LEP, dan RHIC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Indeks perbandingan cepat seluruh tabel parameter mesin</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan ringkasan angka referensi dari dokumentasi publik PDG/CERN.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menukar nilai parameter energi per berkas ($6{,}8\text{ TeV}$) dengan energi pusat massa ($13{,}6\text{ TeV}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rujukan cepat memuat keliling ($26{,}7$ vs $3{,}83\text{ km}$), medan dipol ($8{,}3$, $12$, $0{,}1$, $3{,}5\text{ T}$), energi puncak, dan jenis partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan parameter mesin dengan jenis partikelnya; 2. Bandingkan skala energi dan luminositas; 3. Gunakan untuk verifikasi orde besaran soal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung selisih keliling antara LHC ($26{,}66\text{ km}$) dan FCC usulan ($90{,}7\text{ km}$) serta rasio perbesarannya! <em>Kunci singkat:</em> Selisih $\approx 64{,}0\text{ km}$; rasio $\approx 3{,}4\times$ lebih panjang. <em>Latihan:</em> Bandingkan rasio keliling FCC ($90{,}7\text{ km}$) terhadap RHIC ($3{,}83\text{ km}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan ringkasan angka referensi dari dokumentasi publik PDG/CERN.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Daftar cek kesiapan perancangan cincin sinkrotron</em> ke sintesis akhir. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar nilai parameter energi per berkas ($6{,}8\text{ TeV}$) dengan energi pusat massa ($13{,}6\text{ TeV}$).</p>

  </details>

</details>

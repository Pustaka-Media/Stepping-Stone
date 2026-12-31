<h1>Detektor Jejak: Kamar Kabut hingga Tracking Silikon</h1>

<h2>Daftar Bab Buku 03</h2>

<p><strong>Batas Cakupan:</strong> Prinsip ionisasi dan pelacakan partikel bermuatan, kamar kabut dan gelembung, fisika gas drift dan longsoran Townsend, MWPC, Drift Chamber, TPC, MPGD (GEM dan Micromegas), detektor semikonduktor silikon (microstrip, piksel hibrida, MAPS, LGAD), kerusakan radiasi dan pendinginan, rekonstruksi jejak (Hough/Kalman) dan vertex (PV/SV), detektor PID pendamping, alignment, elektronik pembacaan, simulasi Geant4, dan aplikasi di luar HEP.</p>

<p><strong>Rujukan Utama:</strong> Wiedemann (2015), Knoll (2010), Leo (1994), dan PDG (2024).</p>

<details>
<summary><h2>Bab 1: Prinsip Dasar Deteksi Jejak Partikel Bermuatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Prinsip Dasar Deteksi Jejak Partikel Bermuatan melalui rangkaian materi: Kehilangan energi ionisasi dan jejak sepanjang lintasan partikel, Fluktuasi energi Landau pada lapisan detektor tipis, Pengukuran momentum dari kelengkungan jejak magnetik (sagitta), Hamburan ganda Coulomb (<em>Multiple Scattering</em>), Peta evolusi detektor jejak dari kamar kabut hingga silikon.</p>

  <details>
  <summary><h3>A. Kehilangan energi ionisasi dan jejak sepanjang lintasan partikel</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana partikel bermuatan meninggalkan pasangan ion/elektron-lubang yang dapat dibaca.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana partikel bermuatan meninggalkan pasangan ion/elektron-lubang yang dapat dibaca.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kehilangan energi ionisasi dan jejak sepanjang lintasan partikel</em>.</li><li>Pendalaman materi mengenai prinsip ionisasi dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai nilai $W$ gas argon ($26\text{ eV}$) saat menghitung muatan pada semikonduktor silikon ($3{,}6\text{ eV}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel bermuatan melepaskan energi melalui tumbukan Coulomb dengan elektron atom medium sesuai rumus Bethe-Bloch; energi rata-rata per pasangan ionisasi disebut $W$-value ($\sim 30\text{ eV}$ di gas argon, $3{,}6\text{ eV}$ di silikon).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kehilangan energi $\Delta E = (dE/dx)\cdot d$; 2. Bagi dengan $W$-value untuk mendapat jumlah pasangan muatan $N = \Delta E/W$; 3. Evaluasi rasio sinyal terhadap derau (SNR).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel <em>minimum ionizing</em> (MIP) melintasi sensor silikon setebal $d = 300\,\mu\text{m}$ ($dE/dx \approx 388\text{ eV/}\mu\text{m}$). Hitung energi yang disetor dan jumlah pasangan elektron-lubang yang tercipta ($W = 3{,}6\text{ eV}$)! <em>Kunci singkat:</em> $\Delta E \approx 116\text{ keV}$ (nilai paling mungkin $\sim 80\text{–}90\text{ keV}$); jumlah pasangan $\approx 116.400 / 3{,}6 \approx 32.300$ pasangan $e$-$h$! <em>Latihan:</em> Hitung jumlah pasangan ion yang tercipta pada gas argon setebal $1\text{ cm}$ ($\Delta E \approx 2{,}4\text{ keV}$, $W = 26\text{ eV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip ionisasi dasar tanpa menurunkan distribusi Landau penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan langsung menuju <em>Fluktuasi energi Landau pada lapisan detektor tipis</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Passage of Particles Through Matter</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai nilai $W$ gas argon ($26\text{ eV}$) saat menghitung muatan pada semikonduktor silikon ($3{,}6\text{ eV}$).</p>

  </details>

  <details>
  <summary><h3>B. Fluktuasi energi Landau pada lapisan detektor tipis</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan energi paling mungkin (MPV) dari nilai rata-rata pada distribusi asimetris.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan energi paling mungkin (MPV) dari nilai rata-rata pada distribusi asimetris.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fluktuasi energi Landau pada lapisan detektor tipis</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada implikasi praktis distribusi Landau.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan kurva Gaussian simetris untuk memfit spektrum kehilangan energi lapisan sensor tipis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada lapisan tipis (seperti sensor silikon $300\,\mu\text{m}$), sesekali terjadi tumbukan tunggal berenergi tinggi (elektron delta) yang menghasilkan ekor panjang distribusi Landau sehingga $\mathrm{MPV} < \langle\Delta E\rangle$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi puncak kurva Landau (MPV); 2. Jangan memakai rata-rata mentah akibat ekor elektron delta; 3. Gunakan <em>truncated mean</em> saat mengukur $dE/dx$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah sensor tipis memiliki $\mathrm{MPV} = 84\text{ keV}$ dan $\langle\Delta E\rangle = 116\text{ keV}$, berapa persen perbedaan nilai rata-rata terhadap nilai paling mungkin? <em>Kunci singkat:</em> $(116 - 84) / 84 \approx +38\%$ lebih tinggi akibat ekor elektron delta! <em>Latihan:</em> Mengapa ekor Landau tinggi berbahaya bagi penentuan ambang batas (<em>threshold</em>) diskriminator?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada implikasi praktis distribusi Landau tanpa menurunkan integral kompleksnya.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kehilangan energi ionisasi dan jejak sepanjang lintasan partikel</em> dengan penerapan di <em>Pengukuran momentum dari kelengkungan jejak magnetik (sagitta)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Passage of Particles Through Matter</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kurva Gaussian simetris untuk memfit spektrum kehilangan energi lapisan sensor tipis.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran momentum dari kelengkungan jejak magnetik (sagitta)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung momentum transversal $p_T$ dan ketidakpastiannya dari kelengkungan jejak (<em>sagitta</em> $s$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung momentum transversal $p_T$ dan ketidakpastiannya dari kelengkungan jejak (<em>sagitta</em> $s$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran momentum dari kelengkungan jejak magnetik (sagitta)</em>.</li><li>Pendalaman materi mengenai kelengkungan di medan solenoid seragam.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira resolusi momentum tracker membaik saat $p_T$ membesar (justru memburuk linier $\propto p_T$ karena jejak makin lurus!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam medan magnet seragam $B$ sepanjang panjang lintasan $L$, partikel bermuatan melengkung dengan <em>sagitta</em> $s \approx \frac{0{,}3 B L^2}{8 p_T}$ sehingga resolusi momentum mengikuti rumus Glückstern $\frac{\sigma(p_T)}{p_T} \propto \frac{p_T \sigma_x}{B L^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur panjang lintasan pelacakan $L$ dan <em>sagitta</em> $s$; 2. Evaluasi $p_T$; 3. Evaluasi kenaikan ketidakpastian pada momentum sangat tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung <em>sagitta</em> $s$ untuk partikel bermuatan $p_T = 100\text{ GeV}/c$ di dalam medan $B = 2{,}0\text{ T}$ dengan panjang pelacak $L = 1{,}0\text{ m}$! <em>Kunci singkat:</em> $s \approx (0{,}3 \times 2{,}0 \times 1{,}0^2) / (8 \times 100) = 7{,}5\times 10^{-4}\text{ m} = 750\,\mu\text{m}$. <em>Latihan:</em> Hitung <em>sagitta</em> bagi partikel ber-$p_T = 1.000\text{ GeV}/c$ ($1\text{ TeV}/c$) pada detektor sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kelengkungan di medan solenoid seragam tanpa koreksi non-uniformitas medan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Fluktuasi energi Landau pada lapisan detektor tipis</em> agar siap dipakai pada analisis <em>Hamburan ganda Coulomb (<em>Multiple Scattering</em>)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Passage of Particles Through Matter</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira resolusi momentum tracker membaik saat $p_T$ membesar (justru memburuk linier $\propto p_T$ karena jejak makin lurus!).</p>

  </details>

  <details>
  <summary><h3>D. Hamburan ganda Coulomb (<em>Multiple Scattering</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung simpangan sudut acak partikel saat menembus material detektor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung simpangan sudut acak partikel saat menembus material detektor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Hamburan ganda Coulomb (<em>Multiple Scattering</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini menggunakan bentuk ringkas Highland.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merancang struktur pendukung detektor jejak terlalu tebal sehingga hamburan ganda menghancurkan resolusi titik vertex.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat melintasi material setebal $x$ dengan panjang radiasi $X_0$, partikel mengalami hamburan sudut rms (rumus Highland): $\theta_0 \approx \frac{13{,}6\text{ MeV}}{\beta c p}\,z\sqrt{x/X_0}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ketebalan material dalam fraksi panjang radiasi ($x/X_0$); 2. Evaluasi sudut hamburan $\theta_0$; 3. Minimalkan <em>material budget</em> agar resolusi momentum rendah tetap tajam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung sudut hamburan rms $\theta_0$ untuk elektron $1{,}0\text{ GeV}/c$ ($\beta \approx 1, z=1$) saat menembus $1\%$ panjang radiasi ($x/X_0 = 0{,}01$)! <em>Kunci singkat:</em> $\theta_0 \approx (13{,}6 / 1000) \times \sqrt{0{,}01} = 1{,}36\text{ mrad}$. <em>Latihan:</em> Hitung $\theta_0$ bila ketebalan material meningkat $4\times$ ($x/X_0 = 0{,}04$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menggunakan bentuk ringkas Highland tanpa suku koreksi logaritmik penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran momentum dari kelengkungan jejak magnetik (sagitta)</em> utuh, parameter di sini diteruskan ke <em>Peta evolusi detektor jejak dari kamar kabut hingga silikon</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Passage of Particles Through Matter</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang struktur pendukung detektor jejak terlalu tebal sehingga hamburan ganda menghancurkan resolusi titik vertex.</p>

  </details>

  <details>
  <summary><h3>E. Peta evolusi detektor jejak dari kamar kabut hingga silikon</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan lompatan kecepatan baca, resolusi spasial, dan ketahanan radiasi selama satu abad.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lompatan kecepatan baca, resolusi spasial, dan ketahanan radiasi selama satu abad.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peta evolusi detektor jejak dari kamar kabut hingga silikon</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum alur besar buku sebelum membahas detail tiap generasi detektor.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan satu metrik resolusi spasial saja tanpa membandingkan laju pembacaan dan <em>dead time</em>.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Evolusi detektor bergerak dari detektor visual lambat (kamar kabut, kamar gelembung) menuju detektor elektronik gas (MWPC, Drift, TPC) lalu sensor semikonduktor silikon beresolusi mikrometer pada laju $\text{MHz}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan resolusi spasial ($\text{mm} \to \mu\text{m}$); 2. Bandingkan laju kejadian maksimum ($\text{Hz} \to 40\text{ MHz}$); 3. Pilih teknologi sesuai kebutuhan eksperimen.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung faktor lonjakan laju pembacaan peristiwa dari kamar gelembung ($\sim 1\text{ Hz}$) menuju tracker silikon LHC ($40\text{ MHz}$)! <em>Kunci singkat:</em> $4\times 10^7\times$ lebih cepat! <em>Latihan:</em> Mengapa kamar gelembung tetap sangat penting secara historis meskipun sangat lambat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum alur besar buku sebelum membahas detail tiap generasi detektor.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Hamburan ganda Coulomb (<em>Multiple Scattering</em>)</em> dan mendasari keputusan pada <em>Prinsip kondensasi uap lewat jenuh pada kamar kabut Wilson</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 2 (Passage of Radiation)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu metrik resolusi spasial saja tanpa membandingkan laju pembacaan dan <em>dead time</em>.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Kamar Kabut (Cloud Chamber) dan Kamar Gelembung</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kamar Kabut (Cloud Chamber) dan Kamar Gelembung melalui rangkaian materi: Prinsip kondensasi uap lewat jenuh pada kamar kabut Wilson, Penemuan positron (1932) dan muon dari foto kamar kabut, Kamar gelembung hidrogen cair (Donald Glaser), Kamar percikan (<em>spark chamber</em>) dan transisi ke elektronik, Keterbatasan fundamental detektor visual dan pendorong detektor gas elektronik.</p>

  <details>
  <summary><h3>A. Prinsip kondensasi uap lewat jenuh pada kamar kabut Wilson</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan bagaimana ion hasil lintasan partikel memicu pembentukan tetesan kabut makroskopis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana ion hasil lintasan partikel memicu pembentukan tetesan kabut makroskopis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Prinsip kondensasi uap lewat jenuh pada kamar kabut Wilson</em>.</li><li>Pendalaman materi mengenai prinsip termodinamika kamar kabut.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira jejak kabut di kamar Wilson adalah partikel itu sendiri (itu hanyalah jejak tetesan uap sepanjang lintasan ion!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ekspansi adiabatik cepat mendinginkan campuran gas dan uap alkohol/air hingga kondisi lewat jenuh (<em>supersaturated</em>); ion sepanjang lintasan menjadi inti kondensasi sehingga jejak terlihat nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rasio ekspansi adiabatik $V_2/V_1$; 2. Evaluasi penurunan suhu; 3. Foto jejak dengan pencahayaan samping dan medan magnet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Gas monoatomik argon ($\gamma = 5/3$) mengalami ekspansi adiabatik dari volume $V_1 = 1{,}0\text{ L}$ ke $V_2 = 1{,}25\text{ L}$ dari suhu awal $T_1 = 293\text{ K}$. Hitung suhu akhir $T_2 = T_1 (V_1/V_2)^{\gamma - 1}$! <em>Kunci singkat:</em> $T_2 = 293 \times (0{,}8)^{2/3} \approx 252{,}5\text{ K}$ (turun $\sim 40{,}5^\circ\text{C}$!). <em>Latihan:</em> Hitung suhu akhir jika rasio ekspansi hanya $V_2/V_1 = 1{,}1$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip termodinamika kamar kabut tanpa merancang mekanisme piston.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Peta evolusi detektor jejak dari kamar kabut hingga silikon</em>, uraian ini membuka jalan menuju <em>Penemuan positron (1932) dan muon dari foto kamar kabut</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (Gas &amp; Track Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira jejak kabut di kamar Wilson adalah partikel itu sendiri (itu hanyalah jejak tetesan uap sepanjang lintasan ion!).</p>

  </details>

  <details>
  <summary><h3>B. Penemuan positron (1932) dan muon dari foto kamar kabut</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menganalisis kelengkungan berlawanan arah partikel bermuatan di medan magnet kamar kabut.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menganalisis kelengkungan berlawanan arah partikel bermuatan di medan magnet kamar kabut.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penemuan positron (1932) dan muon dari foto kamar kabut</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan analisis historis pelat timbal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menentukan tanda muatan partikel tanpa mengetahui arah datangnya (apakah naik atau turun).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Carl Anderson menempatkan pelat timbal di tengah kamar kabut bermedan magnet; partikel yang kehilangan energi saat menembus pelat melengkung lebih tajam sesudahnya, membuktikan arah gerak dan tanda muatan positif positron ($e^+$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan radius kelengkungan sebelum ($R_1$) dan sesudah ($R_2$) pelat logam; 2. Karena $R_2 < R_1$, tentukan arah gerak; 3. Gunakan kaidah tangan kanan untuk tanda muatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah partikel bermuatan menembus pelat timbal di medan magnet seragam dan radius lengkungnya mengecil dari $R_1 = 20\text{ cm}$ menjadi $R_2 = 8\text{ cm}$, berapa persen kehilangan momentumnya? <em>Kunci singkat:</em> Karena $p \propto R$, momentum turun dari $100\%$ ke $8/20 = 40\%$ (kehilangan $60\%$!). <em>Latihan:</em> Jika partikel datang dari atas ke bawah dengan $R_2 < R_1$, bagaimana arah belokannya membedakan $e^+$ dari $e^-$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan analisis historis pelat timbal tanpa perhitungan tebal radiasi pelat.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip kondensasi uap lewat jenuh pada kamar kabut Wilson</em> dengan penerapan di <em>Kamar gelembung hidrogen cair (Donald Glaser)</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (Gas &amp; Track Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Menentukan tanda muatan partikel tanpa mengetahui arah datangnya (apakah naik atau turun).</p>

  </details>

  <details>
  <summary><h3>C. Kamar gelembung hidrogen cair (Donald Glaser)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami keunggulan kerapatan cairan dibanding gas untuk menangkap reaksi langka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami keunggulan kerapatan cairan dibanding gas untuk menangkap reaksi langka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kamar gelembung hidrogen cair (Donald Glaser)</em>.</li><li>Pendalaman materi mengenai keunggulan target cair.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kamar gelembung sanggup membaca data kontinu pada laju $\text{MHz}$ (kamar gelembung terbatas waktu kompresi ulang).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kamar gelembung menggunakan hidrogen cair (atau freon) yang dipanaskan lewat titik didih sesaat sebelum berkas masuk; ionisasi memicu gelembung mikroskopis berkerapatan target $\sim 1.000\times$ lebih tinggi dari gas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Turunkan tekanan cepat untuk kondisi <em>superheated</em>; 2. Lepaskan berkas sinkron; 3. Potret stereo multi-kamera untuk rekonstruksi jejak 3D.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Kerapatan hidrogen cair sekitar $71\text{ kg/m}^3$, sedangkan gas hidrogen NTP sekitar $0{,}09\text{ kg/m}^3$. Berapa kali lipat peluang interaksi nuklir di kamar gelembung hidrogen cair dibanding kamar kabut gas hidrogen? <em>Kunci singkat:</em> $71 / 0{,}09 \approx 789\times$ lebih tinggi! <em>Latihan:</em> Mengapa hidrogen murni menjadi target paling bersih bagi studi interaksi proton?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas keunggulan target cair tanpa rincian kriogenik tangki tekan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penemuan positron (1932) dan muon dari foto kamar kabut</em> agar siap dipakai pada analisis <em>Kamar percikan (<em>spark chamber</em>) dan transisi ke elektronik</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (Gas &amp; Track Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kamar gelembung sanggup membaca data kontinu pada laju $\text{MHz}$ (kamar gelembung terbatas waktu kompresi ulang).</p>

  </details>

  <details>
  <summary><h3>D. Kamar percikan (<em>spark chamber</em>) dan transisi ke elektronik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali cara <em>trigger</em> eksternal memicu loncatan listrik sepanjang jejak ion.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali cara <em>trigger</em> eksternal memicu loncatan listrik sepanjang jejak ion.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kamar percikan (<em>spark chamber</em>) dan transisi ke elektronik</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan mekanisme trigger spark chamber.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membiarkan tegangan HV menyala terus menerus tanpa memutusnya sehingga merusak gas dan elektroda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kamar percikan menerapkan pulsa tegangan tinggi sesaat setelah sintilator memicu (<em>trigger</em>), menciptakan bunga api terlihat atau sinyal listrik sepanjang lintasan ionisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Deteksi lintasan awal oleh sintilator cepat; 2. Kirim pulsa HV nanodetik ke pelat paralel gas neon-helium; 3. Baca koordinat percikan secara optik atau akustik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila jeda tunda antara lewatnya partikel dan datangnya pulsa HV adalah $\Delta t = 1{,}0\,\mu\text{s}$ serta difusi elektron dalam gas sekitar $\sigma = \sqrt{2 D t}$ dengan $D = 50\text{ cm}^2/\text{s}$, hitung pelebaran jejak! <em>Kunci singkat:</em> $\sigma = \sqrt{2 \times 50 \times 10^{-6}} = 0{,}01\text{ cm} = 100\,\mu\text{m}$. <em>Latihan:</em> Berapa pelebaran bila jeda tunda membengkak menjadi $9\,\mu\text{s}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan mekanisme trigger spark chamber tanpa merancang rangkaian Marx generator.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kamar gelembung hidrogen cair (Donald Glaser)</em> utuh, parameter di sini diteruskan ke <em>Keterbatasan fundamental detektor visual dan pendorong detektor gas elektronik</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (Gas &amp; Track Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan tegangan HV menyala terus menerus tanpa memutusnya sehingga merusak gas dan elektroda.</p>

  </details>

  <details>
  <summary><h3>E. Keterbatasan fundamental detektor visual dan pendorong detektor gas elektronik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengevaluasi alasan ditinggalkannya detektor foto film dalam eksperimen modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengevaluasi alasan ditinggalkannya detektor foto film dalam eksperimen modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Keterbatasan fundamental detektor visual dan pendorong detektor gas elektronik</em>.</li><li>Pendalaman materi mengenai subbab ini menjembatani detektor visual menuju detektor kawat elektronik di Bab 3.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap detektor modern tetap merekam seluruh tabrakan mentah tanpa seleksi elektronik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Detektor film tidak dapat memicu seleksi elektronik waktu nyata (<em>trigger</em>) pada laju $\text{kHz–MHz}$ dan membutuhkan tenaga manusia ribuan jam untuk memindai foto.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan waktu <em>dead time</em> ($100\text{ ms–}1\text{ s}$ vs nanodetik); 2. Bandingkan kapasitas pemindaian otomatis vs manual; 3. Identifikasi titik beralih ke MWPC Charpak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu eksperimen membutuhkan $10^9$ kejadian untuk menemukan partikel baru dan kamar gelembung bekerja pada $1$ foto per detik ($1\text{ Hz}$), berapa tahun yang dibutuhkan untuk mengumpulkan data tersebut? <em>Kunci singkat:</em> $10^9 / (3{,}15\times 10^7\text{ s/thn}) \approx 31{,}7$ tahun kontinu! <em>Latihan:</em> Berapa detik waktu yang dibutuhkan pada laju $1\text{ MHz}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjembatani detektor visual menuju detektor kawat elektronik di Bab 3.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kamar percikan (<em>spark chamber</em>) dan transisi ke elektronik</em> dan mendasari keputusan pada <em>Pasangan ion primer, ion total, dan pemilihan campuran gas</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (Gas &amp; Track Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap detektor modern tetap merekam seluruh tabrakan mentah tanpa seleksi elektronik.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Fisika Ionisasi Gas, Drift Elektron, dan Multiplikasi Longsoran</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Fisika Ionisasi Gas, Drift Elektron, dan Multiplikasi Longsoran melalui rangkaian materi: Pasangan ion primer, ion total, dan pemilihan campuran gas, Kecepatan drift elektron ($v_d$) dan sudut Lorentz di medan magnet, Multiplikasi longsoran Townsend dan faktor penguatan gas ($G$), Peran ion positif lambat dan efek <em>space charge</em> pada laju tinggi, Teorema Shockley-Ramo untuk pembentukan sinyal induksi.</p>

  <details>
  <summary><h3>A. Pasangan ion primer, ion total, dan pemilihan campuran gas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung jumlah muatan awal yang dihasilkan partikel MIP dalam gas detektor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah muatan awal yang dihasilkan partikel MIP dalam gas detektor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pasangan ion primer, ion total, dan pemilihan campuran gas</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada ionisasi gas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai gas argon murni tanpa <em>quencher</em> pada tegangan tinggi sehingga memicu pelepasan kontinu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gas mulia seperti argon dipilih karena tidak menangkap elektron (<em>low electron affinity</em>); gas <em>quencher</em> (seperti $\text{CO}_2$ atau metana) ditambahkan untuk menyerap foton UV pemicu percikan liar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah pasangan ion primer dan total ($n_{tot} = \Delta E / W$); 2. Tambahkan $10\text{–}30\%$ gas quencher; 3. Hindari oksigen dan uap air (<em>electronegative</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu partikel MIP melewati celah gas argon $1{,}0\text{ cm}$ ($dE/dx \approx 2{,}4\text{ keV/cm}$, $W = 26\text{ eV}$). Hitung total pasangan elektron-ion awal dan muatan listriknya dalam femtokulomb ($\text{fC}$)! <em>Kunci singkat:</em> $N = 2.400 / 26 \approx 92$ pasangan; muatan $Q = 92 \times 1{,}6\times 10^{-19} \approx 0{,}0147\text{ fC}$ (sangat kecil - perlu penguatan!). <em>Latihan:</em> Hitung jumlah pasangan awal pada gas xenon ($dE/dx \approx 6{,}8\text{ keV/cm}$, $W = 22\text{ eV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada ionisasi gas tanpa menghitung penguatan longsoran Townsend (subbab C).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Keterbatasan fundamental detektor visual dan pendorong detektor gas elektronik</em>, uraian ini membuka jalan menuju <em>Kecepatan drift elektron ($v_d$) dan sudut Lorentz di medan magnet</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 5–6 (Ionization &amp; Proportional Counters)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai gas argon murni tanpa <em>quencher</em> pada tegangan tinggi sehingga memicu pelepasan kontinu.</p>

  </details>

  <details>
  <summary><h3>B. Kecepatan drift elektron ($v_d$) dan sudut Lorentz di medan magnet</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung waktu tempuh elektron menuju kawat anoda serta pergeseran akibat medan magnet.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu tempuh elektron menuju kawat anoda serta pergeseran akibat medan magnet.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kecepatan drift elektron ($v_d$) dan sudut Lorentz di medan magnet</em>.</li><li>Pendalaman materi mengenai drift elektron linear.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan kecepatan drift yang bergantung kuat pada fluktuasi $E$ (pilih area <em>plateau</em> datar!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di bawah medan listrik $E$, elektron melaju dengan kecepatan drift konstan $v_d \approx 3\text{–}5\text{ cm/}\mu\text{s}$ (ribuan kali lebih cepat dari ion positif!); bila ada medan magnet $\vec{B}$, lintasan miring sebesar sudut Lorentz $\alpha_L$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca kurva $v_d(E/P)$ dari simulasi Magboltz; 2. Hitung waktu drift $t_d = x / v_d$; 3. Koreksi pergeseran sudut Lorentz jika $\vec{E}$ dan $\vec{B}$ tidak sejajar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kamar drift memiliki jarak celah maksimum $x = 2{,}5\text{ cm}$ dengan kecepatan drift elektron $v_d = 5\text{ cm/}\mu\text{s}$. Hitung waktu drift maksimum elektron $t_d$! <em>Kunci singkat:</em> $t_d = 2{,}5 / 5{,}0 = 0{,}50\,\mu\text{s}$ ($500\text{ ns}$). <em>Latihan:</em> Berapa waktu drift untuk ion positif jika kecepatannya $1.000\times$ lebih lambat?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas drift elektron linear tanpa mengulas <em>Attachment</em> oksigen.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pasangan ion primer, ion total, dan pemilihan campuran gas</em> dengan penerapan di <em>Multiplikasi longsoran Townsend dan faktor penguatan gas ($G$)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 5–6 (Ionization &amp; Proportional Counters)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan kecepatan drift yang bergantung kuat pada fluktuasi $E$ (pilih area <em>plateau</em> datar!).</p>

  </details>

  <details>
  <summary><h3>C. Multiplikasi longsoran Townsend dan faktor penguatan gas ($G$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung faktor amplifikasi gas $G = e^{\int \alpha\,dr}$ di dekat kawat anoda sangat tipis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung faktor amplifikasi gas $G = e^{\int \alpha\,dr}$ di dekat kawat anoda sangat tipis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Multiplikasi longsoran Townsend dan faktor penguatan gas ($G$)</em>.</li><li>Pendalaman materi mengenai rezim proporsional.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menaikkan tegangan melewati batas Raether ($G \approx 10^8$) sehingga memicu lucutan <em>streamer/spark</em> yang merusak kawat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan listrik radial di sekitar kawat berjari-jari kecil $a$ naik tajam ($E(r) = \frac{V}{r \ln(b/a)}$); elektron dipercepat melampaui energi ionisasi gas dan memicu kaskade longsoran Townsend sebesar $G = 10^4\text{–}10^6$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi medan permukaan kawat $E(a)$; 2. Pastikan berada di rezim proporsional (bukan Geiger); 3. Pastikan $G < 10^8$ (<em>batas Raether</em>) agar tidak terjadi loncatan percikan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu sinyal awal terdiri atas $N_0 = 100$ elektron primer. Bila penguatan gas proporsional disetel pada $G = 2\times 10^4$, berapa jumlah elektron dan muatan total (dalam $\text{pC}$) yang tiba di anoda? <em>Kunci singkat:</em> $N = 2\times 10^6$ elektron; muatan $Q = 2\times 10^6 \times 1{,}6\times 10^{-19} = 0{,}32\text{ pC}$ (mudah dibaca elektronik!). <em>Latihan:</em> Hitung batas muatan jika $G$ dinaikkan ke $10^5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas rezim proporsional tanpa merancang elektronik <em>charge-sensitive preamplifier</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Kecepatan drift elektron ($v_d$) dan sudut Lorentz di medan magnet</em> agar siap dipakai pada analisis <em>Peran ion positif lambat dan efek <em>space charge</em> pada laju tinggi</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 5–6 (Ionization &amp; Proportional Counters)</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan tegangan melewati batas Raether ($G \approx 10^8$) sehingga memicu lucutan <em>streamer/spark</em> yang merusak kawat.</p>

  </details>

  <details>
  <summary><h3>D. Peran ion positif lambat dan efek <em>space charge</em> pada laju tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana tumpukan ion positif membatasi laju kejadian detektor gas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana tumpukan ion positif membatasi laju kejadian detektor gas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peran ion positif lambat dan efek <em>space charge</em> pada laju tinggi</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep pembatasan laju space charge.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira pulsa listrik di kawat anoda hanya disebabkan oleh elektron yang menyentuh kawat (ion positif justru menyumbang mayoritas sinyal induksi!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski sinyal utama diinduksi cepat oleh gerak ion menjauhi kawat (teorema Shockley-Ramo), awan ion positif lambat mengendap di ruang gas dan melemahkan medan listrik pada laju partikel sangat tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung waktu pengosongan ion positif; 2. Bandingkan dengan laju fluks partikel ($\text{kHz/cm}^2$); 3. Gunakan celah drift pendek atau teknologi MPGD (Bab 5).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah kawat menahan arus $I = 10\text{ nA/cm}$ akibat laju radiasi tinggi dan ruang ion positif butuh $1\text{ ms}$ untuk terkuras, berapa muatan ion terakumulasi per cm kawat? <em>Kunci singkat:</em> $Q = I \cdot t = 10\times 10^{-9} \times 10^{-3} = 10\text{ pC/cm}$. <em>Latihan:</em> Mengapa penurunan medan lokal akibat space charge menyebabkan faktor penguatan gas $G$ ikut merosot?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep pembatasan laju space charge tanpa simulasi medan finite-element.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Multiplikasi longsoran Townsend dan faktor penguatan gas ($G$)</em> utuh, parameter di sini diteruskan ke <em>Teorema Shockley-Ramo untuk pembentukan sinyal induksi</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 5–6 (Ionization &amp; Proportional Counters)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pulsa listrik di kawat anoda hanya disebabkan oleh elektron yang menyentuh kawat (ion positif justru menyumbang mayoritas sinyal induksi!).</p>

  </details>

  <details>
  <summary><h3>E. Teorema Shockley-Ramo untuk pembentukan sinyal induksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung arus induksi seketika akibat gerak muatan $q$ di antara elektroda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus induksi seketika akibat gerak muatan $q$ di antara elektroda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Teorema Shockley-Ramo untuk pembentukan sinyal induksi</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan bentuk dasar Shockley-Ramo.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan medan listrik tegangan tinggi <em>nyata</em> alih-alih <em>weighting field</em> tak berdimensi ($1\text{ V}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus sesaat yang diinduksi pada suatu elektroda oleh muatan $q$ bergerak berkecepatan $\vec{v}$ adalah $i(t) = -q\,\vec{v}\cdot\vec{E}_w(\vec{x})$, dengan $\vec{E}_w$ adalah <em>weighting field</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung <em>weighting field</em> dengan memberi tegangan $1\text{ V}$ di elektroda baca dan $0\text{ V}$ di lainnya; 2. Kalikan $-q\vec{v}\cdot\vec{E}_w$; 3. Integrasikan terhadap waktu untuk muatan total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah muatan $q = 1{,}0\text{ pC}$ bergerak sejajar medan bobot seragam $E_w = 100\text{ m}^{-1}$ (celah pelat sejajar $d = 1\text{ cm}$) pada kecepatan $v = 5\times 10^4\text{ m/s}$. Hitung arus induksi $i$! <em>Kunci singkat:</em> $i = 10^{-12} \times 5\times 10^4 \times 100 = 5{,}0\,\mu\text{A}$. <em>Latihan:</em> Berapa total muatan terinduksi bila muatan tersebut menempuh seluruh celah $d = 1\text{ cm}$ ($t = d/v$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan bentuk dasar Shockley-Ramo tanpa menyelesaikan geometri 3D strip.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Peran ion positif lambat dan efek <em>space charge</em> pada laju tinggi</em> dan mendasari keputusan pada <em>Kamar proporsional multi-kawat (MWPC - Georges Charpak 1968)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 5–6 (Ionization &amp; Proportional Counters)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan medan listrik tegangan tinggi <em>nyata</em> alih-alih <em>weighting field</em> tak berdimensi ($1\text{ V}$).</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Detektor Kawat: MWPC, Drift Chamber, dan TPC</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Detektor Kawat: MWPC, Drift Chamber, dan TPC melalui rangkaian materi: Kamar proporsional multi-kawat (MWPC - Georges Charpak 1968), Kamar drift (Drift Chamber): presisi posisi dari waktu tiba, Time Projection Chamber (TPC): pencitraan 3D penuh, Resolusi spasial TPC dan difusi transversal elektron, Identifikasi partikel (PID) melalui kurva $dE/dx$ vs momentum.</p>

  <details>
  <summary><h3>A. Kamar proporsional multi-kawat (MWPC - Georges Charpak 1968)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung resolusi posisi dari jarak pisah antar-kawat anoda (<em>wire pitch</em> $s$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung resolusi posisi dari jarak pisah antar-kawat anoda (<em>wire pitch</em> $s$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kamar proporsional multi-kawat (MWPC - Georges Charpak 1968)</em>.</li><li>Pendalaman materi mengenai resolusi biner MWPC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan resolusi spasial rms dengan seluruh jarak kawat $s$ tanpa faktor $1/\sqrt{12}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MWPC menempatkan ratusan kawat anoda paralel berjarak $s \sim 1\text{–}2\text{ mm}$ di antara dua bidang katoda; untuk pembacaan biner (satu kawat menyala), resolusi spasial rms adalah $\sigma_x = s/\sqrt{12}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan jarak antar-kawat $s$; 2. Hitung resolusi biner $\sigma = s/\sqrt{12}$; 3. Susun bidang kawat bersilang ($0^\circ, 90^\circ$) untuk posisi $x$-$y$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah MWPC memiliki jarak antar-kawat $s = 2{,}0\text{ mm}$ dengan pembacaan biner sederhana. Hitung resolusi posisi rms $\sigma_x$! <em>Kunci singkat:</em> $\sigma_x = 2{,}0 / \sqrt{12} \approx 0{,}577\text{ mm}$ ($577\,\mu\text{m}$). <em>Latihan:</em> Hitung resolusi biner bila jarak kawat diperapat menjadi $s = 1{,}0\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas resolusi biner MWPC tanpa pembacaan interpolasi pusat muatan katoda.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Teorema Shockley-Ramo untuk pembentukan sinyal induksi</em>, uraian ini membuka jalan menuju <em>Kamar drift (Drift Chamber): presisi posisi dari waktu tiba</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (MWPC, Drift &amp; TPC)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan resolusi spasial rms dengan seluruh jarak kawat $s$ tanpa faktor $1/\sqrt{12}$.</p>

  </details>

  <details>
  <summary><h3>B. Kamar drift (Drift Chamber): presisi posisi dari waktu tiba</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu meningkatkan resolusi spasial menjadi $\sim 50\text{–}150\,\mu\text{m}$ memakai pengukuran waktu drift elektron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu meningkatkan resolusi spasial menjadi $\sim 50\text{–}150\,\mu\text{m}$ memakai pengukuran waktu drift elektron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kamar drift (Drift Chamber): presisi posisi dari waktu tiba</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada resolusi waktu drift.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan ambiguitas kiri-kanan kawat pada sel tunggal drift chamber.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengetahui waktu lintasan awal $t_0$ (dari sintilator/trigger) dan waktu tiba pulsa kawat $t_1$, posisi partikel dihitung $x = v_d (t_1 - t_0)$ dengan jumlah kanal elektronik jauh lebih sedikit dibanding MWPC.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalibrasi hubungan ruang-waktu $x(t)$; 2. Ukur $t_1 - t_0$ memakai TDC berpresisi nanodetik; 3. Pecahkan ambiguitas kiri-kanan kawat memakai lapisan berselang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kecepatan drift elektron $v_d = 50\,\mu\text{m/ns}$ dan ketidakpastian waktu TDC adalah $\sigma_t = 2{,}0\text{ ns}$, hitung resolusi posisi kontribusi waktu $\sigma_x = v_d \sigma_t$! <em>Kunci singkat:</em> $\sigma_x = 50 \times 2{,}0 = 100\,\mu\text{m}$. <em>Latihan:</em> Hitung $\sigma_x$ bila resolusi waktu diperbaiki menjadi $1{,}0\text{ ns}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada resolusi waktu drift tanpa membahas efek difusi longitudinal.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kamar proporsional multi-kawat (MWPC - Georges Charpak 1968)</em> dengan penerapan di <em>Time Projection Chamber (TPC): pencitraan 3D penuh</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (MWPC, Drift &amp; TPC)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan ambiguitas kiri-kanan kawat pada sel tunggal drift chamber.</p>

  </details>

  <details>
  <summary><h3>C. Time Projection Chamber (TPC): pencitraan 3D penuh</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami arsitektur silinder gas besar untuk melacak ribuan jejak sekaligus (ALICE).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami arsitektur silinder gas besar untuk melacak ribuan jejak sekaligus (ALICE).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Time Projection Chamber (TPC): pencitraan 3D penuh</em>.</li><li>Pendalaman materi mengenai prinsip TPC gas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasang TPC drift lambat ($90\,\mu\text{s}$) pada zona <em>pile-up</em> ekstrem $40\text{ MHz}$ proton tanpa gerbang pemisah.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>TPC menggabungkan volume drift gas raksasa dengan bidang pembacaan <em>pad</em> 2D ($x, y$) di ujung silinder dan waktu drift ($z = v_d t$), menghasilkan rekonstruksi jejak 3D utuh sekaligus pengukuran $dE/dx$ untuk identifikasi partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur koordinat $(x, y)$ pada bidang pad; 2. Rekonstruksi koordinat $z$ dari waktu drift; 3. Plot rata-rata terpotong $dE/dx$ terhadap momentum $p$ untuk membedakan $e, \pi, K, p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>TPC ALICE memiliki panjang drift $L = 2{,}5\text{ m}$ dengan kecepatan drift $v_d \approx 2{,}7\text{ cm/}\mu\text{s}$. Hitung waktu drift maksimum dari elektroda katoda tengah ke bidang pembacaan ujung! <em>Kunci singkat:</em> $t_{max} = 250 / 2{,}7 \approx 92{,}6\,\mu\text{s}$. <em>Latihan:</em> Berapa total jumlah tabrakan $40\text{ MHz}$ yang dapat tumpang tindih di dalam volume TPC selama $92{,}6\,\mu\text{s}$ (alasan TPC memakai mode ion berat berfrekuensi rendah)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip TPC gas tanpa masuk ke TPC xenon cair pencarian materi gelap.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Kamar drift (Drift Chamber): presisi posisi dari waktu tiba</em> agar siap dipakai pada analisis <em>Resolusi spasial TPC dan difusi transversal elektron</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang TPC drift lambat ($90\,\mu\text{s}$) pada zona <em>pile-up</em> ekstrem $40\text{ MHz}$ proton tanpa gerbang pemisah.</p>

  </details>

  <details>
  <summary><h3>D. Resolusi spasial TPC dan difusi transversal elektron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung pelebaran awan elektron selama menempuh drift meter-panjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pelebaran awan elektron selama menempuh drift meter-panjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Resolusi spasial TPC dan difusi transversal elektron</em>.</li><li>Pendalaman materi mengenai skala difusi transversal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira memasang medan magnet tidak mengubah difusi awan elektron di dalam TPC.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama drift sejauh $z$, awan elektron melebar akibat difusi termal sebesar $\sigma_T(z) = D_T \sqrt{z}$; medan magnet solenoid kuat ($B \parallel E$) menekan difusi transversal secara tajam melalui faktor $1/(1 + \omega_c^2 \tau^2)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\sigma_T = D_T \sqrt{z}$; 2. Manfaatkan medan magnet sejajar $E$ untuk menekan $D_T$; 3. Bagi sinyal ke beberapa <em>pad</em> untuk menghitung pusat massa (<em>charge sharing</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika koefisien difusi transversal adalah $D_T = 200\,\mu\text{m}/\sqrt{\text{cm}}$ setelah ditekan medan magnet, hitung lebar awan elektron $\sigma_T$ setelah menempuh drift sejauh $z = 100\text{ cm}$! <em>Kunci singkat:</em> $\sigma_T = 200 \times \sqrt{100} = 2.000\,\mu\text{m} = 2{,}0\text{ mm}$. <em>Latihan:</em> Hitung resolusi pusat massa bila awan tersebut memicu $N_{eff} = 100$ elektron ($\sigma_T / \sqrt{N_{eff}}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas skala difusi transversal tanpa perhitungan tensor konduktivitas Langevin.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Time Projection Chamber (TPC): pencitraan 3D penuh</em> utuh, parameter di sini diteruskan ke <em>Identifikasi partikel (PID) melalui kurva $dE/dx$ vs momentum</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6 (MWPC, Drift &amp; TPC)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira memasang medan magnet tidak mengubah difusi awan elektron di dalam TPC.</p>

  </details>

  <details>
  <summary><h3>E. Identifikasi partikel (PID) melalui kurva $dE/dx$ vs momentum</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan pion, kaon, dan proton berdasarkan energi ionisasi spesifik di gas TPC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan pion, kaon, dan proton berdasarkan energi ionisasi spesifik di gas TPC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Identifikasi partikel (PID) melalui kurva $dE/dx$ vs momentum</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada PID berbasis $dE/dx$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai rata-rata aritmetika biasa untuk $dE/dx$ yang langsung terdistorsi oleh satu elektron delta Landau.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena rumus Bethe-Bloch adalah fungsi kecepatan $\beta\gamma = p/(mc)$, pada momentum $p$ yang sama partikel bermassa berbeda memiliki nilai $dE/dx$ yang terpisah jelas di daerah energi rendah-menengah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur momentum $p$ dari kelengkungan magnetik; 2. Ukur $dE/dx$ dari rata-rata terpotong puluhan sampel; 3. Bandingkan terhadap kurva kalibrasi Bethe-Bloch tiap spesies.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada momentum $p = 0{,}5\text{ GeV}/c$, hitung perbandingan $\beta\gamma = p/(mc)$ bagi pion ($m = 0{,}14\text{ GeV}$) vs proton ($m = 0{,}94\text{ GeV}$)! <em>Kunci singkat:</em> Pion: $\beta\gamma \approx 3{,}57$ (sudah mendekati minimum ionisasi); proton: $\beta\gamma \approx 0{,}53$ ($dE/dx$ jauh lebih tinggi!). <em>Latihan:</em> Mengapa metode $dE/dx$ sulit memisahkan pion dari kaon di atas momentum $\sim 2\text{ GeV}/c$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada PID berbasis $dE/dx$ tanpa membahas detektor Cherenkov RICH.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Resolusi spasial TPC dan difusi transversal elektron</em> dan mendasari keputusan pada <em>Mengapa detektor kawat digantikan oleh struktur mikro-litografi</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rata-rata aritmetika biasa untuk $dE/dx$ yang langsung terdistorsi oleh satu elektron delta Landau.</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Micro-Pattern Gaseous Detectors (MPGD: GEM & Micromegas)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Micro-Pattern Gaseous Detectors (MPGD: GEM & Micromegas) melalui rangkaian materi: Mengapa detektor kawat digantikan oleh struktur mikro-litografi, Gas Electron Multiplier (GEM): struktur foil kapton berlubang, Micromegas (<em>Micro-Mesh Gaseous Structure</em>), Penekanan aliran balik ion (<em>Ion Backflow</em> / IBF), Aplikasi MPGD pada peningkatan HL-LHC (CMS GE1/1 & ATLAS NSW).</p>

  <details>
  <summary><h3>A. Mengapa detektor kawat digantikan oleh struktur mikro-litografi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami batas mekanis dan ketahanan laju tinggi detektor kawat konvensional.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami batas mekanis dan ketahanan laju tinggi detektor kawat konvensional.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Mengapa detektor kawat digantikan oleh struktur mikro-litografi</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan motivasi peralihan ke MPGD.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan MWPC lama di lingkungan fluks hadron $> 10^5\text{ Hz/cm}^2$ yang cepat menua.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kawat tipis rentan putus, kendur, dan terbatasi jarak minimum $\sim 1\text{ mm}$ serta efek <em>space charge</em> ion; MPGD menggunakan teknik litografi PCB modern untuk mencapai kerapatan penguatan sub-milimeter dan ketahanan laju $\text{MHz/cm}^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan jarak pitch ($1\text{–}2\text{ mm}$ vs $50\text{–}140\,\mu\text{m}$); 2. Evaluasi kemampuan <em>ion backflow</em> (IBF); 3. Pilih teknologi untuk area luas muon/TPC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kerapatan kanal penguatan lubang GEM (pitch $140\,\mu\text{m}$, luas sel $\sim 0{,}02\text{ mm}^2$) terhadap detektor kawat pitch $2\text{ mm}$! <em>Kunci singkat:</em> Kerapatan lubang GEM mencapai $\sim 5.000\text{ lubang/cm}^2$! <em>Latihan:</em> Sebutkan satu alasan mengapa MPGD tahan radiasi jauh lebih tinggi dibanding kawat tua.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan motivasi peralihan ke MPGD tanpa merinci proses etsa kimia kapton.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Identifikasi partikel (PID) melalui kurva $dE/dx$ vs momentum</em>, uraian ini membuka jalan menuju <em>Gas Electron Multiplier (GEM): struktur foil kapton berlubang</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators (MPGD)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan MWPC lama di lingkungan fluks hadron $> 10^5\text{ Hz/cm}^2$ yang cepat menua.</p>

  </details>

  <details>
  <summary><h3>B. Gas Electron Multiplier (GEM): struktur foil kapton berlubang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung penguatan bertingkat pada tumpukan tiga lapis foil GEM (<em>Triple-GEM</em>).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penguatan bertingkat pada tumpukan tiga lapis foil GEM (<em>Triple-GEM</em>).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Gas Electron Multiplier (GEM): struktur foil kapton berlubang</em>.</li><li>Pendalaman materi mengenai prinsip penguatan Triple-GEM.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencoba mencapai gain $20.000$ hanya pada <em>satu</em> foil GEM tunggal sehingga langsung memicu loncatan bunga api.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu foil GEM adalah lembaran kapton $50\,\mu\text{m}$ berlapis tembaga dengan lubang-lubang kerucut mikro; tegangan $300\text{–}400\text{ V}$ antar-sisi memicu medan sangat kuat di dalam lubang sehingga menumpuk $3$ lapis menghasilkan gain $10^4\text{–}10^5$ bebas percikan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan gain per lapis foil ($G_i \approx 20\text{–}30$); 2. Kalikan $G_{tot} = G_1 G_2 G_3$; 3. Jaga probabilitas lucutan tiap lapis tetap ultra-rendah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah detektor <em>Triple-GEM</em> memiliki gain efektif per foil sebesar $G_1 = G_2 = G_3 = 25$, hitung total penguatan efektif $G_{tot}$! <em>Kunci singkat:</em> $25^3 = 15.625$! <em>Latihan:</em> Hitung gain total jika tiap foil dinaikkan sedikit menjadi $G_i = 30$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip penguatan Triple-GEM tanpa rincian tegangan pembagi resistor.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Mengapa detektor kawat digantikan oleh struktur mikro-litografi</em> dengan penerapan di <em>Micromegas (<em>Micro-Mesh Gaseous Structure</em>)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators (MPGD)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba mencapai gain $20.000$ hanya pada <em>satu</em> foil GEM tunggal sehingga langsung memicu loncatan bunga api.</p>

  </details>

  <details>
  <summary><h3>C. Micromegas (<em>Micro-Mesh Gaseous Structure</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami geometri dua wilayah (drift lebar dan amplifikasi tipis $50\text{–}128\,\mu\text{m}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami geometri dua wilayah (drift lebar dan amplifikasi tipis $50\text{–}128\,\mu\text{m}$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Micromegas (<em>Micro-Mesh Gaseous Structure</em>)</em>.</li><li>Pendalaman materi mengenai prinsip Micromegas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan tegangan ribuan volt pada celah $100\,\mu\text{m}$ tanpa memeriksa batas tembus gas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Micromegas memisahkan ruang drift ($3\text{–}5\text{ mm}$) dari celah amplifikasi ultra-tipis ($\sim 128\,\mu\text{m}$) memakai jaring logam halus (<em>micromesh</em>), memungkinkan pembuangan ion positif super cepat dalam $\sim 100\text{ ns}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung medan amplifikasi $E = V_{mesh} / d$; 2. Manfaatkan jarak tipis untuk mempercepat evakuasi ion; 3. Evaluasi resolusi waktu nanodetik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan mesh adalah $V = 500\text{ V}$ pada celah amplifikasi tipis $d = 128\,\mu\text{m}$, hitung kuat medan listrik seragam $E = V/d$ di dalam celah! <em>Kunci singkat:</em> $E = 500 / (1{,}28\times 10^{-4}) \approx 3{,}91\text{ MV/m}$ ($39{,}1\text{ kV/cm}$, cukup memicu longsoran Townsend!). <em>Latihan:</em> Hitung kuat medan bila celah dipersempit menjadi $100\,\mu\text{m}$ pada tegangan sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip Micromegas tanpa membahas varian <em>resistive Micromegas</em> anti-spark.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Gas Electron Multiplier (GEM): struktur foil kapton berlubang</em> agar siap dipakai pada analisis <em>Penekanan aliran balik ion (<em>Ion Backflow</em> / IBF)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators (MPGD)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan tegangan ribuan volt pada celah $100\,\mu\text{m}$ tanpa memeriksa batas tembus gas.</p>

  </details>

  <details>
  <summary><h3>D. Penekanan aliran balik ion (<em>Ion Backflow</em> / IBF)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa ion positif harus dicegah kembali masuk ke ruang drift TPC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa ion positif harus dicegah kembali masuk ke ruang drift TPC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penekanan aliran balik ion (<em>Ion Backflow</em> / IBF)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep IBF.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menaikkan gain amplifikasi tanpa memantau lonjakan arus ion balik ke volume drift.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ion positif hasil amplifikasi yang bocor balik ke volume drift membentuk distorsi medan <em>space charge</em>; kombinasi Triple/Quad-GEM khusus mampu menekan IBF di bawah $1\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur rasio arus ion balik terhadap arus elektron anoda ($IBF = I_{cat}/I_{ano}$); 2. Optimalkan rasio medan transfer antar-foil GEM; 3. Pastikan $IBF < 1\%$ pada TPC laju tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu bidang pembacaan TPC memiliki gain efektif $G = 2.000$ dan IBF berhasil ditekan menjadi $0{,}5\%$ ($0{,}005$), berapa rata-rata jumlah ion positif yang bocor kembali ke drift per <em>satu</em> elektron primer? <em>Kunci singkat:</em> $2.000 \times 0{,}005 = 10$ ion per elektron primer (turun drastis dari $2.000$!). <em>Latihan:</em> Berapa ion bocor jika IBF sebesar $5\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep IBF tanpa perhitungan simulasi Garfield++.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Micromegas (<em>Micro-Mesh Gaseous Structure</em>)</em> utuh, parameter di sini diteruskan ke <em>Aplikasi MPGD pada peningkatan HL-LHC (CMS GE1/1 & ATLAS NSW)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators (MPGD)</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan gain amplifikasi tanpa memantau lonjakan arus ion balik ke volume drift.</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi MPGD pada peningkatan HL-LHC (CMS GE1/1 & ATLAS NSW)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengaitkan GEM dan Micromegas dengan kebutuhan laju tinggi area muon depan HL-LHC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan GEM dan Micromegas dengan kebutuhan laju tinggi area muon depan HL-LHC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Aplikasi MPGD pada peningkatan HL-LHC (CMS GE1/1 & ATLAS NSW)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan penerapan nyata MPGD.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan fluks radiasi latar neutron/foton di area <em>forward</em> saat merancang trigger muon.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Upgrade detektor collider memasang ribuan panel Triple-GEM dan Micromegas untuk mempertahankan resolusi sudut dan kemampuan trigger muon di wilayah pseudorapiditas depan ($|\eta| \sim 1{,}6\text{–}2{,}4$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi fluks partikel latar belakang di wilayah depan; 2. Pilih MPGD berketahanan laju tinggi; 3. Verifikasi resolusi spasial $\sim 100\,\mu\text{m}$ dan waktu $\sim 5\text{–}10\text{ ns}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu modul detektor muon depan mencakup luas $0{,}5\text{ m}^2$ ($5.000\text{ cm}^2$) dan menerima fluks $10^3\text{ Hz/cm}^2$, hitung laju kejadian total pada modul tersebut! <em>Kunci singkat:</em> $5.000 \times 1.000 = 5\times 10^6\text{ Hz}$ ($5\text{ MHz}$!). <em>Latihan:</em> Berapa rata-rata jumlah kejadian per satu jendela crossing $25\text{ ns}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan penerapan nyata MPGD tanpa rincian fabrikasi mekanis modul.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penekanan aliran balik ion (<em>Ion Backflow</em> / IBF)</em> dan mendasari keputusan pada <em>Energi celah pita silikon ($1{,}12\text{ eV}$) dan $W$-value ($3{,}6\text{ eV}$)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators (MPGD)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan fluks radiasi latar neutron/foton di area <em>forward</em> saat merancang trigger muon.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Fisika Semikonduktor dan Sambungan p-n sebagai Detektor</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Fisika Semikonduktor dan Sambungan p-n sebagai Detektor melalui rangkaian materi: Energi celah pita silikon ($1{,}12\text{ eV}$) dan $W$-value ($3{,}6\text{ eV}$), Daerah deplesi (<em>depletion region</em>) dan tegangan bias mundur, Kecepatan pengumpulan muatan elektron dan lubang, Arus bocor (<em>leakage current</em>) dan ketergantungan suhu eksponensial, Kapasitansi sensor dan hubungannya terhadap derau elektronik.</p>

  <details>
  <summary><h3>A. Energi celah pita silikon ($1{,}12\text{ eV}$) dan $W$-value ($3{,}6\text{ eV}$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa silikon menghasilkan muatan $7\times$ lebih banyak dibanding gas per energi sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa silikon menghasilkan muatan $7\times$ lebih banyak dibanding gas per energi sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Energi celah pita silikon ($1{,}12\text{ eV}$) dan $W$-value ($3{,}6\text{ eV}$)</em>.</li><li>Pendalaman materi mengenai sifat dasar silikon.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap nilai $W$ silikon sama persis dengan energi celah pita $E_g = 1{,}12\text{ eV}$ (sebagian energi hilang jadi fonon!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Celah pita kecil ($1{,}12\text{ eV}$) dan kerapatan tinggi silikon ($2{,}33\text{ g/cm}^3$) memungkinkan pembuatan puluhan ribu pasangan $e$-$h$ hanya dalam ketebalan tipis $100\text{–}300\,\mu\text{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan $W$-value silikon ($3{,}6\text{ eV}$) vs gas ($26\text{–}30\text{ eV}$); 2. Hitung rasio sinyal primer; 3. Perhitungkan kebocoran arus termal suhu ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk deposisi energi yang sama sebesar $\Delta E = 36\text{ keV}$, bandingkan jumlah pasangan muatan yang dihasilkan pada silikon ($W = 3{,}6\text{ eV}$) vs gas argon ($W = 26\text{ eV}$)! <em>Kunci singkat:</em> Silikon: $10.000$ pasangan; argon: $\approx 1.385$ pasangan ($7{,}2\times$ lebih banyak di silikon!). <em>Latihan:</em> Hitung jumlah pasangan di sensor germanium ($W = 2{,}96\text{ eV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sifat dasar silikon tanpa memodelkan struktur pita kuantum lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Aplikasi MPGD pada peningkatan HL-LHC (CMS GE1/1 & ATLAS NSW)</em>, uraian ini membuka jalan menuju <em>Daerah deplesi (<em>depletion region</em>) dan tegangan bias mundur</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11 (Semiconductor Diode Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap nilai $W$ silikon sama persis dengan energi celah pita $E_g = 1{,}12\text{ eV}$ (sebagian energi hilang jadi fonon!).</p>

  </details>

  <details>
  <summary><h3>B. Daerah deplesi (<em>depletion region</em>) dan tegangan bias mundur</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung ketebalan zona aktif sensor silikon sebagai fungsi tegangan bias mundur $V_{bias}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketebalan zona aktif sensor silikon sebagai fungsi tegangan bias mundur $V_{bias}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Daerah deplesi (<em>depletion region</em>) dan tegangan bias mundur</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada sambungan satu sisi $p^+$-$n$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengoperasikan sensor di bawah tegangan deplesi penuh sehingga separuh ketebalannya menjadi lapisan mati.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sambungan $p$-$n$ yang diberi bias mundur mengosongkan pembawa muatan bebas membentuk zona deplesi bertebal $d = \sqrt{\frac{2\varepsilon_0\varepsilon_r}{q N_{eff}}(V_{bias} + V_{bi})}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan konsentrasi doping efektif $N_{eff}$; 2. Evaluasi tegangan deplesi penuh $V_{fd}$; 3. Pastikan $V_{bias} \ge V_{fd}$ agar seluruh tebal sensor aktif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah sensor silikon $d = 300\,\mu\text{m}$ mencapai deplesi penuh pada $V_{fd} = 60\text{ V}$, berapa perkiraan ketebalan zona deplesi ketika hanya diberi tegangan $V_{bias} = 15\text{ V}$ (abaikan $V_{bi}$)? <em>Kunci singkat:</em> Karena $d \propto \sqrt{V}$, $d = 300 \times \sqrt{15/60} = 150\,\mu\text{m}$ (hanya separuh sensor aktif!). <em>Latihan:</em> Berapa tegangan $V_{fd}$ jika tebal sensor digandakan menjadi $600\,\mu\text{m}$ pada doping sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada sambungan satu sisi $p^+$-$n$ tanpa efek <em>type inversion</em> pasca-iradiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Energi celah pita silikon ($1{,}12\text{ eV}$) dan $W$-value ($3{,}6\text{ eV}$)</em> dengan penerapan di <em>Kecepatan pengumpulan muatan elektron dan lubang</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11 (Semiconductor Diode Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan sensor di bawah tegangan deplesi penuh sehingga separuh ketebalannya menjadi lapisan mati.</p>

  </details>

  <details>
  <summary><h3>C. Kecepatan pengumpulan muatan elektron dan lubang</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung waktu pengumpulan sinyal cepat ($\sim 5\text{–}15\text{ ns}$) pada sensor silikon tipis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung waktu pengumpulan sinyal cepat ($\sim 5\text{–}15\text{ ns}$) pada sensor silikon tipis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kecepatan pengumpulan muatan elektron dan lubang</em>.</li><li>Pendalaman materi mengenai kecepatan kumpul dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira waktu kumpul lubang sama cepatnya dengan elektron.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elektron memiliki mobilitas $\mu_e \approx 1.350\text{ cm}^2/\text{(V}\cdot\text{s)}$ ($\sim 3\times$ lebih cepat dari lubang $\mu_h \approx 480\text{ cm}^2/\text{(V}\cdot\text{s)}$); pada medan tinggi kecepatan menjenuh di $\sim 10^7\text{ cm/s}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi medan listrik rata-rata $E = V/d$; 2. Hitung $v = \mu E$ (atau kecepatan jenuh); 3. Evaluasi waktu kumpul $t_c = d/v$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada medan listrik tinggi sehingga kecepatan drift elektron jenuh pada $v_e = 10^7\text{ cm/s}$ ($100\,\mu\text{m/ns}$), berapa waktu kumpul maksimum melintasi sensor setebal $d = 200\,\mu\text{m}$? <em>Kunci singkat:</em> $t_c = 200 / 100 = 2{,}0\text{ ns}$ (cukup cepat untuk memisahkan crossing $25\text{ ns}$ LHC!). <em>Latihan:</em> Hitung waktu kumpul bila tebal sensor adalah $300\,\mu\text{m}$ dan kecepatan lubang jenuh di $\sim 50\,\mu\text{m/ns}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kecepatan kumpul dasar tanpa profil medan non-seragam pasca-radiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Daerah deplesi (<em>depletion region</em>) dan tegangan bias mundur</em> agar siap dipakai pada analisis <em>Arus bocor (<em>leakage current</em>) dan ketergantungan suhu eksponensial</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11 (Semiconductor Diode Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira waktu kumpul lubang sama cepatnya dengan elektron.</p>

  </details>

  <details>
  <summary><h3>D. Arus bocor (<em>leakage current</em>) dan ketergantungan suhu eksponensial</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung mengapa sensor silikon teriradiasi wajib didinginkan di bawah $0^\circ\text{C}$ hingga $-20^\circ\text{C}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung mengapa sensor silikon teriradiasi wajib didinginkan di bawah $0^\circ\text{C}$ hingga $-20^\circ\text{C}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Arus bocor (<em>leakage current</em>) dan ketergantungan suhu eksponensial</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan ketergantungan suhu arus bocor.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengoperasikan detektor silikon LHC yang sudah teriradiasi tinggi pada suhu ruang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Arus bocor termal meningkat eksponensial terhadap suhu: $I(T) \propto T^2 e^{-E_g/(2 k_B T)}$, kira-kira berlipat ganda setiap kenaikan suhu $\sim 7\text{–}8^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur arus bocor pada suhu referensi; 2. Gunakan aturan penggandaan tiap $7\text{–}8^\circ\text{C}$; 3. Jaga suhu dingin untuk mencegah <em>thermal runaway</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah modul silikon memiliki arus bocor $I = 10\,\mu\text{A}$ pada suhu $+20^\circ\text{C}$, estimasi arus bocornya bila didinginkan hingga $-12^\circ\text{C}$ (turun $32^\circ\text{C} \approx 4$ kali kelipatan $8^\circ\text{C}$)! <em>Kunci singkat:</em> Turun faktor $2^4 = 16\times$, menjadi hanya $10 / 16 \approx 0{,}63\,\mu\text{A}$! <em>Latihan:</em> Hitung faktor penurunan arus bocor jika suhu diturunkan dari $+20^\circ\text{C}$ ke $-20^\circ\text{C}$ (aturan $8^\circ\text{C}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan ketergantungan suhu arus bocor tanpa memodelkan pendingin $\text{CO}_2$ dua fase.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kecepatan pengumpulan muatan elektron dan lubang</em> utuh, parameter di sini diteruskan ke <em>Kapasitansi sensor dan hubungannya terhadap derau elektronik</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11 (Semiconductor Diode Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengoperasikan detektor silikon LHC yang sudah teriradiasi tinggi pada suhu ruang.</p>

  </details>

  <details>
  <summary><h3>E. Kapasitansi sensor dan hubungannya terhadap derau elektronik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kapasitansi geometris sambungan $p$-$n$ yang memengaruhi kinerja amplifier.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitansi geometris sambungan $p$-$n$ yang memengaruhi kinerja amplifier.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kapasitansi sensor dan hubungannya terhadap derau elektronik</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kapasitansi geometris.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merancang panjang strip terlalu ekstrem sehingga kapasitansi menenggelamkan sinyal MIP dalam derau.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setelah terdeplesi penuh, sensor bertindak seperti kapasitor pelat sejajar $C = \varepsilon_0 \varepsilon_r A / d$; kapasitansi yang besar menaikkan derau seri amplifier (<em>Equivalent Noise Charge</em> / ENC).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $C = \varepsilon_0\varepsilon_r A/d$ ($\varepsilon_r = 11{,}9$ untuk silikon); 2. Evaluasi derau seri $\mathrm{ENC} \propto C$; 3. Pilih sensor piksel kecil ($C$ ultra-rendah) untuk lapisan terdalam.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung kapasitansi satu piksel silikon berukuran $50\,\mu\text{m} \times 50\,\mu\text{m}$ ($A = 2{,}5\times 10^{-9}\text{ m}^2$) setebal $d = 200\,\mu\text{m}$ ($\varepsilon_0\varepsilon_r \approx 1{,}05\times 10^{-10}\text{ F/m}$)! <em>Kunci singkat:</em> $C \approx (1{,}05\times 10^{-10} \times 2{,}5\times 10^{-9}) / (2\times 10^{-4}) \approx 1{,}3\text{ fF}$ (sangat kecil!). <em>Latihan:</em> Bandingkan dengan satu strip silikon berpanjang $10\text{ cm}$ dan lebar $80\,\mu\text{m}$ ($A = 8\times 10^{-6}\text{ m}^2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kapasitansi geometris tanpa memasukkan kapasitansi antar-strip (<em>inter-strip capacitance</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Arus bocor (<em>leakage current</em>) dan ketergantungan suhu eksponensial</em> dan mendasari keputusan pada <em>Geometri strip, pitch, dan resolusi spasial biner vs analog</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11 (Semiconductor Diode Detectors)</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang panjang strip terlalu ekstrem sehingga kapasitansi menenggelamkan sinyal MIP dalam derau.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Detektor Silicon Strip (Microstrip Detectors)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Detektor Silicon Strip (Microstrip Detectors) melalui rangkaian materi: Geometri strip, pitch, dan resolusi spasial biner vs analog, Pasangan stereo sudut kecil dan masalah <em>ghost hits</em>, Kopling AC, resistor bias, dan perlindungan preamplifier, Perhitungan <em>hit occupancy</em> pada laju crossing tinggi, Pengaturan skala modul strip di CMS & ATLAS.</p>

  <details>
  <summary><h3>A. Geometri strip, pitch, dan resolusi spasial biner vs analog</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung peningkatan resolusi ketika memakai pembagian muatan (<em>charge sharing</em>) antar-strip.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung peningkatan resolusi ketika memakai pembagian muatan (<em>charge sharing</em>) antar-strip.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Geometri strip, pitch, dan resolusi spasial biner vs analog</em>.</li><li>Pendalaman materi mengenai resolusi satu arah strip.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira sensor strip satu sisi langsung memberikan koordinat 2D penuh tanpa dipasangkan sudut stereo.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk pitch strip $p$, pembacaan biner memberi $\sigma = p/\sqrt{12}$, sedangkan pembacaan analog interpolasi pusat muatan dapat menekan resolusi menjadi $\sim p/5$ hingga $p/10$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan pitch strip $p$; 2. Evaluasi resolusi biner $p/\sqrt{12}$; 3. Gunakan rasio muatan dua strip bertetangga ($\eta$-algorithm) bila tersedia ADC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor microstrip memiliki pitch $p = 80\,\mu\text{m}$. Hitung resolusi biner rms dan perkiraan resolusi bila interpolasi analog mencapai $p/6$! <em>Kunci singkat:</em> Biner: $80/\sqrt{12} \approx 23{,}1\,\mu\text{m}$; analog: $80/6 \approx 13{,}3\,\mu\text{m}$. <em>Latihan:</em> Hitung resolusi biner untuk pitch $p = 50\,\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas resolusi satu arah strip tanpa masalah <em>ghost hits</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Kapasitansi sensor dan hubungannya terhadap derau elektronik</em>, uraian ini membuka jalan menuju <em>Pasangan stereo sudut kecil dan masalah <em>ghost hits</em></em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sensor strip satu sisi langsung memberikan koordinat 2D penuh tanpa dipasangkan sudut stereo.</p>

  </details>

  <details>
  <summary><h3>B. Pasangan stereo sudut kecil dan masalah <em>ghost hits</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung jumlah titik persilangan palsu ketika banyak partikel menembus dua lapisan strip bersilangan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jumlah titik persilangan palsu ketika banyak partikel menembus dua lapisan strip bersilangan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pasangan stereo sudut kecil dan masalah <em>ghost hits</em></em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan alasan strip hanya dipakai di radius luar sementara lapisan dalam memakai piksel.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasang sensor strip di jarak beberapa sentimeter dari IP collider ber-<em>pile-up</em> tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat $N$ partikel menembus dua bidang strip bersilang, tercipta $N^2$ titik potong ($N$ asli + $N(N-1)$ <em>ghost hits</em>); sudut stereo kecil ($\sim 40\text{–}100\text{ mrad}$) mengurangi tumpang tindih di sepanjang strip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah persilangan $N^2$ untuk kerapatan jejak lokal; 2. Tentukan resolusi arah kedua $\sigma_z \approx \sigma_x / \sin\alpha_{stereo}$; 3. Evaluasi kapan wajib beralih ke piksel 2D sejati.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika $N = 10$ partikel menembus satu modul strip ganda bersilang secara bersamaan, berapa jumlah titik asli dan berapa jumlah <em>ghost hits</em> palsu yang muncul? <em>Kunci singkat:</em> Asli $= 10$; palsu $= 10(9) = 90$ (<em>ghost hits</em> mendominasi $90\%$!). <em>Latihan:</em> Berapa total titik potong palsu jika $N$ naik menjadi $50$ partikel?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan alasan strip hanya dipakai di radius luar sementara lapisan dalam memakai piksel.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Geometri strip, pitch, dan resolusi spasial biner vs analog</em> dengan penerapan di <em>Kopling AC, resistor bias, dan perlindungan preamplifier</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Silicon Trackers</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang sensor strip di jarak beberapa sentimeter dari IP collider ber-<em>pile-up</em> tinggi.</p>

  </details>

  <details>
  <summary><h3>C. Kopling AC, resistor bias, dan perlindungan preamplifier</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami peran lapisan oksida kapasitor tipis dalam memblokir arus bocor DC menuju ASIC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran lapisan oksida kapasitor tipis dalam memblokir arus bocor DC menuju ASIC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kopling AC, resistor bias, dan perlindungan preamplifier</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada rancangan pasif strip.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghubungkan sensor teriradiasi tinggi secara <em>DC-coupled</em> langsung ke amplifier peka.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Strip pembacaan dihubungkan secara kapasitif (<em>AC-coupled</em>) melalui lapisan $\text{SiO}_2/\text{Si}_3\text{N}_4$ tipis sehingga arus bocor DC pasca-iradiasi dibuang aman lewat resistor bias <em>polysilicon</em> tanpa menjenuhkan amplifier.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih kapasitor kopling $C_{coup} \gg C_{strip}$; 2. Pastikan resistor bias $R_{bias} \sim 1\text{–}2\text{ M}\Omega$ agar derau paralel rendah; 3. Uji kekuatan tembus dielektrik saat tegangan bias dinaikkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung konstanta waktu $RC$ untuk resistor bias $R = 1{,}5\text{ M}\Omega$ dan kapasitansi strip $C = 10\text{ pF}$! <em>Kunci singkat:</em> $\tau = 1{,}5\times 10^6 \times 10\times 10^{-12} = 15\,\mu\text{s}$ (jauh lebih lambat dari pulsa sinyal $\sim 20\text{ ns}$ sehingga muatan tertahan sempurna untuk dibaca!). <em>Latihan:</em> Apa akibatnya bila $R_{bias}$ terlalu kecil ($10\text{ k}\Omega$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada rancangan pasif strip tanpa simulasi Spice frontend.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pasangan stereo sudut kecil dan masalah <em>ghost hits</em></em> agar siap dipakai pada analisis <em>Perhitungan <em>hit occupancy</em> pada laju crossing tinggi</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11</p>

  <h4>Kesalahan umum</h4>
  <p>Menghubungkan sensor teriradiasi tinggi secara <em>DC-coupled</em> langsung ke amplifier peka.</p>

  </details>

  <details>
  <summary><h3>D. Perhitungan <em>hit occupancy</em> pada laju crossing tinggi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memastikan persentase strip menyala per crossing tetap rendah ($< 1\text{–}2\%$) agar pelacakan tak kacau.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan persentase strip menyala per crossing tetap rendah ($< 1\text{–}2\%$) agar pelacakan tak kacau.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perhitungan <em>hit occupancy</em> pada laju crossing tinggi</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan kriteria okupansi praktis bagi desain lapisan pelacak.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan lebar klaster (<em>cluster size</em>) saat memperkirakan okupansi saluran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Okupansi didefinisikan sebagai fraksi rata-rata saluran yang mencatat sinyal di atas ambang dalam satu peristiwa; untuk strip panjang, fluks tinggi cepat menaikkan okupansi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah partikel per $\text{cm}^2$ pada radius $r$ ($\propto 1/r^2$); 2. Kalikan luas satu strip untuk mendapat okupansi; 3. Pendekkan strip atau ubah ke piksel bila okupansi $> 2\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah modul memiliki $1.000$ strip dan rata-rata merekam $15$ <em>hit</em> per tabrakan (dengan lebar klaster rata-rata $2$ strip/hit). Hitung persentase <em>hit occupancy</em>! <em>Kunci singkat:</em> $(15 \times 2) / 1.000 = 3{,}0\%$. <em>Latihan:</em> Jika modul dipindah $2\times$ lebih jauh dari titik interaksi (fluks turun $4\times$), berapa perkiraan okupansinya?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan kriteria okupansi praktis bagi desain lapisan pelacak.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kopling AC, resistor bias, dan perlindungan preamplifier</em> utuh, parameter di sini diteruskan ke <em>Pengaturan skala modul strip di CMS & ATLAS</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Silicon Trackers</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan lebar klaster (<em>cluster size</em>) saat memperkirakan okupansi saluran.</p>

  </details>

  <details>
  <summary><h3>E. Pengaturan skala modul strip di CMS & ATLAS</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali mengapa ribuan modul strip membentuk kerangka radius menengah ($r \approx 25\text{–}110\text{ cm}$).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali mengapa ribuan modul strip membentuk kerangka radius menengah ($r \approx 25\text{–}110\text{ cm}$).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengaturan skala modul strip di CMS & ATLAS</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada skala geometri.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira seluruh permukaan $200\text{ m}^2$ tracker CMS/ATLAS sanggup dibuat dari piksel ultra-halus tanpa batas anggaran biaya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lapisan strip menawarkan keseimbangan optimal antara resolusi mikrometer, konsumsi daya rendah, jumlah kanal wajar, dan biaya produksi untuk menutup area ratusan meter persegi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung luas total permukaan silinder $2\pi r L$; 2. Bagi luas satu modul untuk jumlah modul total; 3. Evaluasi anggaran daya pendinginan dan jumlah serat optik readout.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu lapisan silinder strip berada di radius $r = 0{,}50\text{ m}$ dan panjang $L = 3{,}0\text{ m}$, hitung luas permukaannya dan perkiraan jumlah modul jika tiap modul seluas $0{,}01\text{ m}^2$ ($10\times 10\text{ cm}$)! <em>Kunci singkat:</em> Luas $= 2\pi(0{,}5)(3) \approx 9{,}42\text{ m}^2$; butuh $\sim 942$ modul. <em>Latihan:</em> Hitung jumlah kanal baca bila tiap modul memiliki $1.024$ strip.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada skala geometri tanpa rincian manufaktur serat karbon penyangga.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perhitungan <em>hit occupancy</em> pada laju crossing tinggi</em> dan mendasari keputusan pada <em>Arsitektur piksel hibrida (<em>bump bonding</em> sensor ke ASIC)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Silicon Trackers</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh permukaan $200\text{ m}^2$ tracker CMS/ATLAS sanggup dibuat dari piksel ultra-halus tanpa batas anggaran biaya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Detektor Piksel Silikon (Hybrid & Monolithic CMOS)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Detektor Piksel Silikon (Hybrid & Monolithic CMOS) melalui rangkaian materi: Arsitektur piksel hibrida (<em>bump bonding</em> sensor ke ASIC), Sensor piksel monolitik (MAPS - Monolithic Active Pixel Sensors), Resolusi spasial piksel dan rekonstruksi <em>impact parameter</em> ($d_0$), Pengukuran <em>Time-over-Threshold</em> (ToT) dan pemadatan data digital, Tracking 4D (<em>Ultra-Fast Silicon Detectors</em> / LGAD).</p>

  <details>
  <summary><h3>A. Arsitektur piksel hibrida (<em>bump bonding</em> sensor ke ASIC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami penyambungan ribuan sel sensor ke cip pembacaan melalui bola solder mikro.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami penyambungan ribuan sel sensor ke cip pembacaan melalui bola solder mikro.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Arsitektur piksel hibrida (<em>bump bonding</em> sensor ke ASIC)</em>.</li><li>Pendalaman materi mengenai piksel hibrida standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira piksel hibrida memiliki ketebalan material paling tipis dibanding CMOS monolitik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Piksel hibrida menggabungkan wafer sensor tahan-radiasi khusus dengan wafer ASIC pembacaan (terpisah) menggunakan teknik <em>flip-chip bump bonding</em> berjarak $25\text{–}100\,\mu\text{m}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Optimalkan sensor (resistivitas tinggi) dan ASIC (CMOS canggih) terpisah; 2. Hubungkan tiap piksel lewat bola solder timah/indium; 3. Pastikan hasil sambungan (<em>yield</em>) $> 99{,}9\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu cip pembacaan piksel berukuran $2\text{ cm} \times 2\text{ cm}$ ($4\text{ cm}^2$) dengan ukuran piksel $50\,\mu\text{m} \times 50\,\mu\text{m}$. Hitung total jumlah kanal piksel (dan jumlah <em>bump bond</em>) dalam <em>satu</em> cip! <em>Kunci singkat:</em> $400 \times 400 = 160.000$ piksel per cip! <em>Latihan:</em> Berapa total piksel jika satu modul terdiri atas $4$ cip serupa?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas piksel hibrida standar tanpa menguraikan detail reflow solder.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengaturan skala modul strip di CMS & ATLAS</em>, uraian ini membuka jalan menuju <em>Sensor piksel monolitik (MAPS - Monolithic Active Pixel Sensors)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira piksel hibrida memiliki ketebalan material paling tipis dibanding CMOS monolitik.</p>

  </details>

  <details>
  <summary><h3>B. Sensor piksel monolitik (MAPS - Monolithic Active Pixel Sensors)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami keunggulan penggabungan sensor dan elektronik di satu wafer silikon tipis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami keunggulan penggabungan sensor dan elektronik di satu wafer silikon tipis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sensor piksel monolitik (MAPS - Monolithic Active Pixel Sensors)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada MAPS.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai MAPS awal generasi lambat di inti HL-LHC tanpa verifikasi ketahanan fluens neutron $> 10^{15}\text{ n}_{eq}/\text{cm}^2$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>MAPS (seperti ALPIDE di ALICE ITS) menanamkan sirkuit pembacaan langsung di dalam wafer silikon epitaksi yang sama, memangkas <em>material budget</em> hingga $< 0{,}05\%\,X_0$ per lapis tanpa proses <em>bump bonding</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan lapisan epitaksi tipis ($25\text{–}50\,\mu\text{m}$); 2. Manfaatkan daya super rendah ($< 50\text{ mW/cm}^2$); 3. Eliminasi sambungan solder yang mahal dan rentan rusak.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan ketebalan radiasi per lapis MAPS ($0{,}05\%\,X_0$) terhadap piksel hibrida konvensional ($1{,}5\%\,X_0$)! <em>Kunci singkat:</em> MAPS $30\times$ lebih tipis, menekan hamburan ganda partikel momentum rendah secara drastis! <em>Latihan:</em> Berapa kali lebih kecil sudut hamburan $\theta_0 \propto \sqrt{x/X_0}$ pada MAPS dibanding hibrida?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada MAPS tanpa membahas teknologi Depleted-MAPS tegangan tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Arsitektur piksel hibrida (<em>bump bonding</em> sensor ke ASIC)</em> dengan penerapan di <em>Resolusi spasial piksel dan rekonstruksi <em>impact parameter</em> ($d_0$)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai MAPS awal generasi lambat di inti HL-LHC tanpa verifikasi ketahanan fluens neutron $> 10^{15}\text{ n}_{eq}/\text{cm}^2$.</p>

  </details>

  <details>
  <summary><h3>C. Resolusi spasial piksel dan rekonstruksi <em>impact parameter</em> ($d_0$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung ketepatan melokalisasi titik asal partikel untuk mendeteksi peluruhan <em>b-quark</em> (b-tagging).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketepatan melokalisasi titik asal partikel untuk mendeteksi peluruhan <em>b-quark</em> (b-tagging).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Resolusi spasial piksel dan rekonstruksi <em>impact parameter</em> ($d_0$)</em>.</li><li>Pendalaman materi mengenai subbab ini mengaitkan piksel dengan b-tagging.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menempatkan lapisan piksel pertama terlalu jauh dari titik interaksi sehingga resolusi ekstrapolasi $d_0$ memburuk.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meson $B$ menempuh jarak beberapa milimeter ($c\tau_B \approx 450\,\mu\text{m}$) sebelum meluruh membentuk <em>secondary vertex</em>; resolusi <em>impact parameter</em> $\sigma(d_0)$ harus di orde $10\text{–}20\,\mu\text{m}$ agar jarak itu terlihat jelas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tempatkan lapisan piksel pertama sedekat mungkin dengan pipa berkas ($r_1 \approx 3\text{ cm}$); 2. Minimalkan tebal pipa vakum berilium; 3. Ekstrapolasi jejak kembali ke titik interaksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu meson $B$ berfaktor Lorentz $\gamma = 10$ ($\beta \approx 1$) memiliki panjang peluruhan rata-rata di laboratorium $L = \gamma c \tau_B$ ($c\tau_B = 450\,\mu\text{m}$). Hitung jarak $L$ dan rasio signifikansi terhadap resolusi $\sigma(d_0) = 15\,\mu\text{m}$! <em>Kunci singkat:</em> $L = 4.500\,\mu\text{m} = 4{,}5\text{ mm}$ ($300\times$ lebih besar dari $\sigma(d_0)$!). <em>Latihan:</em> Hitung jarak $L$ jika $\gamma = 5$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengaitkan piksel dengan b-tagging tanpa mengulas algoritma jaringan saraf graf jet tagging.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Sensor piksel monolitik (MAPS - Monolithic Active Pixel Sensors)</em> agar siap dipakai pada analisis <em>Pengukuran <em>Time-over-Threshold</em> (ToT) dan pemadatan data digital</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan lapisan piksel pertama terlalu jauh dari titik interaksi sehingga resolusi ekstrapolasi $d_0$ memburuk.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran <em>Time-over-Threshold</em> (ToT) dan pemadatan data digital</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami cara mengukur besar muatan sinyal tanpa menggunakan ADC boros daya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara mengukur besar muatan sinyal tanpa menggunakan ADC boros daya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran <em>Time-over-Threshold</em> (ToT) dan pemadatan data digital</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada logika pembacaan ToT.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengirim data mentah seluruh $160.000$ piksel kosong tanpa <em>zero suppression</em> pada laju $40\text{ MHz}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan pengosongan kapasitor konstan, lamanya pulsa berada di atas ambang (<em>ToT</em>) berbanding lurus dengan besar muatan yang terkumpul, memungkinkan resolusi interpolasi pusat muatan dengan daya rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bentuk pulsa segitiga dengan laju turun konstan; 2. Cacah jumlah siklus jam selama pulsa di atas ambang; 3. Kirim hanya alamat piksel yang aktif (<em>zero suppression</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah cip memiliki $160.000$ piksel, tetapi hanya $0{,}05\%$ yang menyala per event (<em>zero suppression</em>). Berapa rata-rata jumlah piksel yang datanya perlu dikirim keluar per event? <em>Kunci singkat:</em> $160.000 \times 0{,}0005 = 80$ piksel (kompresi data $2.000\times$!). <em>Latihan:</em> Hitung berapa piksel dikirim jika okupansi melonjak menjadi $1{,}0\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada logika pembacaan ToT tanpa desain transistor amplifier analog.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Resolusi spasial piksel dan rekonstruksi <em>impact parameter</em> ($d_0$)</em> utuh, parameter di sini diteruskan ke <em>Tracking 4D (<em>Ultra-Fast Silicon Detectors</em> / LGAD)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11</p>

  <h4>Kesalahan umum</h4>
  <p>Mengirim data mentah seluruh $160.000$ piksel kosong tanpa <em>zero suppression</em> pada laju $40\text{ MHz}$.</p>

  </details>

  <details>
  <summary><h3>E. Tracking 4D (<em>Ultra-Fast Silicon Detectors</em> / LGAD)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali inovasi sensor waktu pikodetik untuk memecahkan <em>pile-up</em> ekstrem di HL-LHC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali inovasi sensor waktu pikodetik untuk memecahkan <em>pile-up</em> ekstrem di HL-LHC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Tracking 4D (<em>Ultra-Fast Silicon Detectors</em> / LGAD)</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan LGAD.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengharapkan sensor silikon standar $300\,\mu\text{m}$ mencapai resolusi waktu $30\text{ ps}$ tanpa gain internal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>pile-up</em> $200$, banyak tabrakan terjadi di koordinat $z$ berdekatan namun terpisah beberapa puluh pikodetik; sensor <em>Low-Gain Avalanche Diode</em> (LGAD) menambahkan lapisan gain tipis ($G \sim 10\text{–}30$) untuk mencapai resolusi waktu $\sigma_t \approx 30\text{ ps}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tambahkan lapisan penguatan internal tipis; 2. Pertahankan ketebalan aktif $30\text{–}50\,\mu\text{m}$ agar sinyal cepat; 3. Gabungkan waktu $t$ dengan posisi $(x,y,z)$ (4D tracking).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika dua tabrakan terjadi terpisah waktu $\Delta t = 150\text{ ps}$ dan sensor LGAD memiliki resolusi waktu $\sigma_t = 30\text{ ps}$, berapa signifikansi pemisahan waktu ($z = \Delta t / \sigma_t$)? <em>Kunci singkat:</em> $z = 150 / 30 = 5{,}0\,\sigma$ (terpisah sangat jelas!). <em>Latihan:</em> Hitung jarak spasial yang ditempuh cahaya dalam selang waktu $30\text{ ps}$ ($c \cdot 30\text{ ps}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan LGAD tanpa merinci profil doping boron lapisan gain.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengukuran <em>Time-over-Threshold</em> (ToT) dan pemadatan data digital</em> dan mendasari keputusan pada <em>Kerusakan permukaan (ionisasi) vs kerusakan kisi (<em>displacement damage</em>)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Mengharapkan sensor silikon standar $300\,\mu\text{m}$ mencapai resolusi waktu $30\text{ ps}$ tanpa gain internal.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Kerusakan Radiasi dan Ketahanan Sensor (Radiation Hardness)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Kerusakan Radiasi dan Ketahanan Sensor (Radiation Hardness) melalui rangkaian materi: Kerusakan permukaan (ionisasi) vs kerusakan kisi (<em>displacement damage</em>), Kenaikan arus bocor linier terhadap fluens ($\Delta I = \alpha \Phi V$), Inversi tipe doping (<em>type inversion</em>) dan kenaikan tegangan deplesi, Sensor silikon 3D dan sensor intan (Diamond) tahan radiasi, Strategi pendinginan kriogenik ringan dan pencegahan <em>thermal runaway</em>.</p>

  <details>
  <summary><h3>A. Kerusakan permukaan (ionisasi) vs kerusakan kisi (<em>displacement damage</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan efek dosis ionisasi total (TID) di oksida dari cacat kisi silikon akibat hadron (NIEL).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan efek dosis ionisasi total (TID) di oksida dari cacat kisi silikon akibat hadron (NIEL).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kerusakan permukaan (ionisasi) vs kerusakan kisi (<em>displacement damage</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan klasifikasi kerusakan dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira pengujian ketahanan sinar gamma saja sudah cukup untuk memprediksi kerusakan kisi akibat neutron cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radiasi ionisasi memerangkap muatan di lapisan oksida $\text{SiO}_2$ (menggeser ambang transistor CMOS); radiasi hadron/neutron menggeser atom silikon keluar kisi menciptakan perangkap rekombinasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi <em>Total Ionizing Dose</em> (TID, satuan $\text{Gy}$ atau $\text{Mrad}$); 2. Evaluasi <em>Non-Ionizing Energy Loss</em> (NIEL, satuan $\text{n}_{eq}/\text{cm}^2$); 3. Uji sensor sebelum dan sesudah iradiasi di berkas uji.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika satu sensor menerima dosis $1\text{ MGy}$ ($10^8\text{ rad} = 100\text{ Mrad}$) dalam $10$ tahun operasi, berapa rata-rata dosis per tahun yang diterima? <em>Kunci singkat:</em> $10\text{ Mrad/tahun}$ ($100\text{ kGy/tahun}$). <em>Latihan:</em> Bandingkan angka tersebut dengan dosis mematikan manusia ($\sim 5\text{ Gy}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan klasifikasi kerusakan dasar tanpa simulasi cacat vakansi mikroskopis.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Tracking 4D (<em>Ultra-Fast Silicon Detectors</em> / LGAD)</em>, uraian ini membuka jalan menuju <em>Kenaikan arus bocor linier terhadap fluens ($\Delta I = \alpha \Phi V$)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11 (Radiation Damage)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengujian ketahanan sinar gamma saja sudah cukup untuk memprediksi kerusakan kisi akibat neutron cepat.</p>

  </details>

  <details>
  <summary><h3>B. Kenaikan arus bocor linier terhadap fluens ($\Delta I = \alpha \Phi V$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung tambahan arus bocor dan beban panas sensor sesudah iradiasi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tambahan arus bocor dan beban panas sensor sesudah iradiasi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kenaikan arus bocor linier terhadap fluens ($\Delta I = \alpha \Phi V$)</em>.</li><li>Pendalaman materi mengenai subbab ini menghitung peningkatan arus bocor standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan arus bocor awal sensor baru untuk merancang kapasitas pendinginan akhir masa pakai detektor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kerusakan kisi meningkatkan arus bocor volume secara linier terhadap fluens ekuivalen neutron $1\text{ MeV}$ ($\Phi_{eq}$): $\Delta I / V = \alpha \Phi_{eq}$, dengan $\alpha \approx 4\times 10^{-17}\text{ A/cm}$ pada suhu $20^\circ\text{C}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume aktif sensor $V = A \cdot d$; 2. Kalikan $\alpha \Phi_{eq}$; 3. Konversi ke suhu operasi dingin ($-20^\circ\text{C}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor silikon seluas $A = 1\text{ cm}^2$ dan tebal $d = 0{,}02\text{ cm}$ ($V = 0{,}02\text{ cm}^3$) terpapar fluens $\Phi_{eq} = 10^{15}\text{ n}_{eq}/\text{cm}^2$. Hitung tambahan arus bocor pada suhu $20^\circ\text{C}$! <em>Kunci singkat:</em> $\Delta I = 4\times 10^{-17} \times 10^{15} \times 0{,}02 = 8\times 10^{-4}\text{ A} = 0{,}8\text{ mA}$ (turun drastis bila didinginkan!). <em>Latihan:</em> Hitung tambahan arus bocor bila fluens naik $10\times$ menjadi $10^{16}\text{ n}_{eq}/\text{cm}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menghitung peningkatan arus bocor standar tanpa faktor <em>beneficial annealing</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kerusakan permukaan (ionisasi) vs kerusakan kisi (<em>displacement damage</em>)</em> dengan penerapan di <em>Inversi tipe doping (<em>type inversion</em>) dan kenaikan tegangan deplesi</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Radiation Effects in Silicon</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan arus bocor awal sensor baru untuk merancang kapasitas pendinginan akhir masa pakai detektor.</p>

  </details>

  <details>
  <summary><h3>C. Inversi tipe doping (<em>type inversion</em>) dan kenaikan tegangan deplesi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa sensor tipe-$n$ perlahan berubah menjadi tipe-$p$ akibat cacat akseptor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa sensor tipe-$n$ perlahan berubah menjadi tipe-$p$ akibat cacat akseptor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Inversi tipe doping (<em>type inversion</em>) dan kenaikan tegangan deplesi</em>.</li><li>Pendalaman materi mengenai dampak praktis type inversion.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan catu daya maksimum $100\text{ V}$ bagi sensor piksel bagian dalam collider.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Radiasi menciptakan cacat bertindak sebagai akseptor sehingga $N_{eff}$ menurun, melintasi nol (<em>type inversion</em>), lalu tumbuh kembali negatif sehingga menuntut tegangan bias sangat tinggi ($500\text{–}1.000\text{ V}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pantau kurva $V_{fd}$ terhadap fluens; 2. Beralih ke teknologi <em>n-in-p</em> untuk hindari perubahan posisi sambungan; 3. Sediakan catu daya HV berkapasitas hingga $1.000\text{ V}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor sebelum radiasi terdeplesi penuh pada $V_{fd} = 80\text{ V}$, namun setelah $10^{15}\text{ n}_{eq}/\text{cm}^2$ meningkat menjadi $V_{fd} = 600\text{ V}$, berapa kali lipat kenaikan tegangan bias minimumnya? <em>Kunci singkat:</em> $600 / 80 = 7{,}5\times$ lebih tinggi! <em>Latihan:</em> Mengapa sensor modern banyak beralih ke substrat tipis ($100\text{–}150\,\mu\text{m}$) agar $V_{fd}$ tetap rendah?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak praktis type inversion tanpa model kinetika cacat <em>Hamburg model</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Kenaikan arus bocor linier terhadap fluens ($\Delta I = \alpha \Phi V$)</em> agar siap dipakai pada analisis <em>Sensor silikon 3D dan sensor intan (Diamond) tahan radiasi</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Radiation Effects in Silicon</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan catu daya maksimum $100\text{ V}$ bagi sensor piksel bagian dalam collider.</p>

  </details>

  <details>
  <summary><h3>D. Sensor silikon 3D dan sensor intan (Diamond) tahan radiasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami keunggulan elektroda vertikal mikro pada sensor 3D untuk memperpendek jarak kumpul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami keunggulan elektroda vertikal mikro pada sensor 3D untuk memperpendek jarak kumpul.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sensor silikon 3D dan sensor intan (Diamond) tahan radiasi</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan sensor 3D.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira sensor 3D memiliki waktu kumpul lebih lambat akibat geometri vertikal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sensor 3D, elektroda $n^+$ dan $p^+$ dibor tegak lurus ke dalam wafer sehingga jarak antar-elektroda hanya $25\text{–}50\,\mu\text{m}$ meskipun wafer tetap tebal $230\,\mu\text{m}$; ini memangkas tegangan deplesi dan jebakan muatan secara drastis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi jarak drift lateral vs ketebalan wafer; 2. Hitung penurunan $V_{fd} \propto L_{drift}^2$; 3. Gunakan untuk lapisan terdalam HL-LHC.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor planar memiliki jarak drift $d = 200\,\mu\text{m}$ sedangkan sensor 3D memiliki jarak antar-kolom $L = 50\,\mu\text{m}$ ($4\times$ lebih pendek), berapa kali lipat lebih rendah tegangan deplesinya ($\propto L^2$)? <em>Kunci singkat:</em> $4^2 = 16\times$ lebih rendah! <em>Latihan:</em> Sebutkan satu keuntungan lain dari jarak drift $4\times$ lebih pendek terhadap penangkapan muatan oleh cacat kisi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan sensor 3D tanpa rincian proses <em>deep reactive-ion etching</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Inversi tipe doping (<em>type inversion</em>) dan kenaikan tegangan deplesi</em> utuh, parameter di sini diteruskan ke <em>Strategi pendinginan kriogenik ringan dan pencegahan <em>thermal runaway</em></em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Radiation Effects in Silicon</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sensor 3D memiliki waktu kumpul lebih lambat akibat geometri vertikal.</p>

  </details>

  <details>
  <summary><h3>E. Strategi pendinginan kriogenik ringan dan pencegahan <em>thermal runaway</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bahaya umpan balik positif panas arus bocor bila sistem pendingin gagal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bahaya umpan balik positif panas arus bocor bila sistem pendingin gagal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Strategi pendinginan kriogenik ringan dan pencegahan <em>thermal runaway</em></em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kestabilan termal sensor.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membiarkan catu daya HV menyala saat sistem pendingin detektor berhenti beroperasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bila pendinginan lemah, daya $P = V_{bias} \cdot I_{leak}$ memanaskan sensor $\to$ arus bocor naik eksponensial $\to$ panas melonjak hingga sensor terbakar (<em>thermal runaway</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya disipasi $P = V \cdot I$; 2. Pantau sensor suhu NTC di tiap modul; 3. Pasang interlock HV pemutus otomatis bila suhu naik melewati batas aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sensor menerima $V = 800\text{ V}$ dengan arus bocor $I = 1{,}5\text{ mA}$ setelah radiasi berat. Hitung daya pemanasan mandiri (<em>self-heating</em>) sensor tersebut! <em>Kunci singkat:</em> $P = 800 \times 1{,}5\times 10^{-3} = 1{,}2\text{ W}$ per sensor. <em>Latihan:</em> Berapa total panas jika terdapat $1.000$ sensor serupa di dalam volume terisolasi tracker?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kestabilan termal sensor tanpa merancang pipa pendingin $\text{CO}_2$.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sensor silikon 3D dan sensor intan (Diamond) tahan radiasi</em> dan mendasari keputusan pada <em>Pengelompokan sinyal (<em>Clustering</em>) dan penentuan posisi hit</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11 (Radiation Damage)</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan catu daya HV menyala saat sistem pendingin detektor berhenti beroperasi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Rekonstruksi Jejak (Track Finding & Fitting)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rekonstruksi Jejak (Track Finding & Fitting) melalui rangkaian materi: Pengelompokan sinyal (<em>Clustering</em>) dan penentuan posisi hit, Transformasi Hough dan pengenalan pola lintasan, Filter Kalman untuk <em>Track Fitting</em> rekursif, Penilaian kualitas fit ($\chi^2/\mathrm{ndf}$) dan efisiensi pelacakan, Tantangan komputasi pelacakan pada <em>pile-up</em> $200$ (HL-LHC).</p>

  <details>
  <summary><h3>A. Pengelompokan sinyal (<em>Clustering</em>) dan penentuan posisi hit</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggabungkan beberapa piksel/strip bersebelahan yang menyala akibat satu partikel menjadi satu titik hit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan beberapa piksel/strip bersebelahan yang menyala akibat satu partikel menjadi satu titik hit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengelompokan sinyal (<em>Clustering</em>) dan penentuan posisi hit</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada klasterisasi 1D dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengambil titik tengah geometris strip tanpa pembobotan muatan sehingga membuang informasi resolusi analog.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel miring atau difusi mengaktifkan $2\text{–}3$ saluran bertetangga; posisi hit dihitung dari rata-rata berbobot muatan: $x_{hit} = \frac{\sum q_i x_i}{\sum q_i}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari grup saluran bertetangga di atas ambang; 2. Jumlahkan muatan total klaster; 3. Evaluasi pusat muatan berbobot dan lebar klaster.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel mengaktifkan dua strip bertetangga di $x_1 = 0\,\mu\text{m}$ ($q_1 = 6.000\,e^-$) dan $x_2 = 80\,\mu\text{m}$ ($q_2 = 18.000\,e^-$). Hitung posisi hit berbobot muatan $x_{hit}$! <em>Kunci singkat:</em> $(0 + 18.000\times 80) / 24.000 = 60\,\mu\text{m}$. <em>Latihan:</em> Hitung posisi hit bila kedua strip berbagi muatan tepat sama $50/50$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada klasterisasi 1D dasar tanpa algoritma pemisahan klaster tumpang tindih (<em>merged clusters</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Strategi pendinginan kriogenik ringan dan pencegahan <em>thermal runaway</em></em>, uraian ini membuka jalan menuju <em>Transformasi Hough dan pengenalan pola lintasan</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil titik tengah geometris strip tanpa pembobotan muatan sehingga membuang informasi resolusi analog.</p>

  </details>

  <details>
  <summary><h3>B. Transformasi Hough dan pengenalan pola lintasan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami metode pemetaan titik $(x, y)$ ke ruang parameter garis/lingkaran untuk menemukan jejak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami metode pemetaan titik $(x, y)$ ke ruang parameter garis/lingkaran untuk menemukan jejak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Transformasi Hough dan pengenalan pola lintasan</em>.</li><li>Pendalaman materi mengenai subbab ini mengenalkan transformasi Hough.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih ukuran bin ruang parameter terlalu sempit sehingga hit nyata tersebar akibat resolusi detektor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Transformasi Hough mengubah titik-titik hit menjadi kurva sinus/garis di ruang parameter; perpotongan banyak kurva menghasilkan puncak suara (<em>accumulator</em>) yang langsung menunjukkan calon lintasan partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Definisikan parameter garis/heliks; 2. Lakukan pemungutan suara (<em>voting</em>) tiap titik hit; 3. Pilih puncak lokal di atas ambang minimum jumlah hit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah detektor memiliki $10$ lapisan dan satu partikel sejati meninggalkan $10$ hit tepat segaris, berapa tinggi puncak suara pada sel parameter yang benar vs latar acak $1\text{–}2$ hit? <em>Kunci singkat:</em> Puncak $= 10$ suara (mudah dipisahkan dengan ambang mis. $\ge 6$ hit). <em>Latihan:</em> Mengapa metode Hough cukup tangguh meski terdapat $1\text{–}2$ lapisan yang gagal mencatat hit?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengenalkan transformasi Hough tanpa implementasi paralel GPU.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengelompokan sinyal (<em>Clustering</em>) dan penentuan posisi hit</em> dengan penerapan di <em>Filter Kalman untuk <em>Track Fitting</em> rekursif</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih ukuran bin ruang parameter terlalu sempit sehingga hit nyata tersebar akibat resolusi detektor.</p>

  </details>

  <details>
  <summary><h3>C. Filter Kalman untuk <em>Track Fitting</em> rekursif</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami algoritma standar industri yang memadukan prediksi medan magnet dan koreksi hamburan ganda.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami algoritma standar industri yang memadukan prediksi medan magnet dan koreksi hamburan ganda.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Filter Kalman untuk <em>Track Fitting</em> rekursif</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan intuisi Filter Kalman.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melakukan fit heliks geometris biasa tanpa memperhitungkan hamburan ganda di material.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Filter Kalman melompat dari satu lapisan ke lapisan berikutnya secara bertahap: <em>predict</em> posisi dari kelengkungan magnetik, perbesar ketidakpastian akibat hamburan ganda, lalu <em>update</em> memakai titik hit baru.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Inisialisasi benih lintasan (<em>track seed</em>); 2. Lakukan langkah <em>predict</em> dan <em>update</em> di tiap lapisan; 3. Jalankan <em>smoothing</em> mundur untuk parameter terbaik di IP.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila satu lapisan memiliki ketidakpastian posisi prediksi $\sigma_{pred} = 100\,\mu\text{m}$ dan pengukuran sensor baru memiliki $\sigma_{meas} = 20\,\mu\text{m}$, hitung ketidakpastian gabungan $\sigma_{new}$ ($1/\sigma_{new}^2 = 1/\sigma_{pred}^2 + 1/\sigma_{meas}^2$)! <em>Kunci singkat:</em> $\sigma_{new} = 1/\sqrt{10^{-4} + 2{,}5\times 10^{-3}} \approx 19{,}6\,\mu\text{m}$ (didominasi sensor presisi tinggi!). <em>Latihan:</em> Hitung $\sigma_{new}$ bila $\sigma_{pred} = \sigma_{meas} = 20\,\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan intuisi Filter Kalman tanpa menurunkan matriks kovariansi $5\times 5$ penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Transformasi Hough dan pengenalan pola lintasan</em> agar siap dipakai pada analisis <em>Penilaian kualitas fit ($\chi^2/\mathrm{ndf}$) dan efisiensi pelacakan</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan fit heliks geometris biasa tanpa memperhitungkan hamburan ganda di material.</p>

  </details>

  <details>
  <summary><h3>D. Penilaian kualitas fit ($\chi^2/\mathrm{ndf}$) dan efisiensi pelacakan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menguji apakah satu lintasan hasil rekonstruksi konsisten dengan partikel tunggal sejati.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menguji apakah satu lintasan hasil rekonstruksi konsisten dengan partikel tunggal sejati.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penilaian kualitas fit ($\chi^2/\mathrm{ndf}$) dan efisiensi pelacakan</em>.</li><li>Pendalaman materi mengenai evaluasi kualitas fit dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung $\mathrm{ndf}$ sama dengan jumlah hit tanpa mengurangi $5$ parameter bebas heliks.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas fit diukur oleh $\chi^2/\mathrm{ndf}$ (mendekati $1{,}0$ berarti model dan ketidakpastian akurat); efisiensi melacak fraksi partikel sejati yang ditemukan, sementara <em>fake rate</em> mencatat lintasan palsu.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung jumlah residu terstandar kuadrat $\chi^2$; 2. Bagi dengan derajat kebebasan ($\mathrm{ndf} = N_{meas} - 5$ untuk heliks 3D); 3. Tolak lintasan ber-$\chi^2/\mathrm{ndf}$ ekstrem.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah lintasan 3D heliks ($5$ parameter bebas) diukur pada $10$ lapisan masing-masing $1$ koordinat ($10$ pengukuran), menghasilkan $\chi^2 = 5{,}5$. Hitung $\mathrm{ndf}$ dan $\chi^2/\mathrm{ndf}$! <em>Kunci singkat:</em> $\mathrm{ndf} = 10 - 5 = 5$; $\chi^2/\mathrm{ndf} = 1{,}10$ (fit sangat baik!). <em>Latihan:</em> Apa makna fisiknya jika secara sistematis seluruh lintasan memiliki $\chi^2/\mathrm{ndf} \approx 5{,}0$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas evaluasi kualitas fit dasar tanpa metode <em>Gaussian Sum Filter</em> elektron.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Filter Kalman untuk <em>Track Fitting</em> rekursif</em> utuh, parameter di sini diteruskan ke <em>Tantangan komputasi pelacakan pada <em>pile-up</em> $200$ (HL-LHC)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung $\mathrm{ndf}$ sama dengan jumlah hit tanpa mengurangi $5$ parameter bebas heliks.</p>

  </details>

  <details>
  <summary><h3>E. Tantangan komputasi pelacakan pada <em>pile-up</em> $200$ (HL-LHC)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami ledakan kombinatorial pencocokan hit dan perlunya akselerasi AI/GNN.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami ledakan kombinatorial pencocokan hit dan perlunya akselerasi AI/GNN.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Tantangan komputasi pelacakan pada <em>pile-up</em> $200$ (HL-LHC)</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan skala komputasi pelacakan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menjalankan pencarian triplet naif pada seluruh hit detektor tanpa pembatasan jendela sudut.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketika ratusan tabrakan terjadi serentak dan menghasilkan ribuan hit per event, algoritma pencarian kombinasi tradisional melonjak drastis waktunya sehingga mendorong penggunaan <em>Graph Neural Networks</em> (GNN) dan GPU.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan waktu rekonstruksi per event terhadap anggaran trigger; 2. Gunakan pemotongan wilayah awal (<em>region of interest</em>); 3. Uji paralelisasi GPU/FPGA.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika jumlah hit di lapisan dalam naik dari $100$ menjadi $500$ ($5\times$), berapa kali lipat jumlah pasangan benih dua-hit naif ($N(N-1)/2$) melonjak? <em>Kunci singkat:</em> Dari $4.950$ menjadi $124.750$ pasangan ($\approx 25\times$ lipat, skala $N^2$!). <em>Latihan:</em> Hitung kenaikan kombinasi untuk triplet tiga-hit naif ($\propto N^3$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan skala komputasi pelacakan tanpa tutorial pemrograman GNN.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penilaian kualitas fit ($\chi^2/\mathrm{ndf}$) dan efisiensi pelacakan</em> dan mendasari keputusan pada <em>Rekonstruksi vertex primer (<em>Primary Vertex</em> / PV)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pencarian triplet naif pada seluruh hit detektor tanpa pembatasan jendela sudut.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Rekonstruksi Vertex Primer dan Sekunder</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Rekonstruksi Vertex Primer dan Sekunder melalui rangkaian materi: Rekonstruksi vertex primer (<em>Primary Vertex</em> / PV), Rekonstruksi vertex sekunder (<em>Secondary Vertex</em> / SV) dan <em>b-tagging</em>, Pengukuran <em>beam spot</em> (posisi dan ukuran wilayah tabrakan), Peran ketebalan pipa berkas berilium ($Be$), Pengenalan singkat <em>primary vertex efficiency</em> dan bias.</p>

  <details>
  <summary><h3>A. Rekonstruksi vertex primer (<em>Primary Vertex</em> / PV)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengelompokkan lintasan partikel bermuatan di sepanjang sumbu $z$ untuk memisahkan tabrakan <em>pile-up</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengelompokkan lintasan partikel bermuatan di sepanjang sumbu $z$ untuk memisahkan tabrakan <em>pile-up</em>.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rekonstruksi vertex primer (<em>Primary Vertex</em> / PV)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pemisahan spasial PV.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih vertex primer yang paling dekat dengan $z = 0$ alih-alih yang memiliki $\sum p_T^2$ terbesar (hard scatter!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengekstrapolasi seluruh jejak menuju sumbu berkas ($x=y=0$), pengelompokan koordinat $z_0$ menemukan seluruh posisi vertex tabrakan proton-proton di dalam satu crossing.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung titik pendekatan terdekat (<em>PCA</em>) tiap jejak ke garis berkas; 2. Kelompokkan $z_0$ memakai clustering adaptif; 3. Lakukan fit posisi 3D vertex.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika panjang daerah interaksi berkas Gaussian adalah $\sigma_z = 5{,}0\text{ cm}$ dan terdapat $\mu = 50$ tabrakan serentak dalam satu crossing, berapa jarak rata-rata antar-vertex sepanjang sumbu $z$ (di rentang $\pm 2\sigma_z = 20\text{ cm}$)? <em>Kunci singkat:</em> $200\text{ mm} / 50 = 4{,}0\text{ mm}$ antar-vertex (mudah dipisahkan bila $\sigma(z_0) \sim 50\text{–}100\,\mu\text{m}$!). <em>Latihan:</em> Berapa jarak rata-rata bila $\mu$ naik menjadi $200$ di HL-LHC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pemisahan spasial PV tanpa informasi waktu LGAD.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Tantangan komputasi pelacakan pada <em>pile-up</em> $200$ (HL-LHC)</em>, uraian ini membuka jalan menuju <em>Rekonstruksi vertex sekunder (<em>Secondary Vertex</em> / SV) dan <em>b-tagging</em></em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih vertex primer yang paling dekat dengan $z = 0$ alih-alih yang memiliki $\sum p_T^2$ terbesar (hard scatter!).</p>

  </details>

  <details>
  <summary><h3>B. Rekonstruksi vertex sekunder (<em>Secondary Vertex</em> / SV) dan <em>b-tagging</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mendeteksi titik peluruhan terpisah untuk mengidentifikasi hadron yang mengandung kuark $b$ atau $c$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi titik peluruhan terpisah untuk mengidentifikasi hadron yang mengandung kuark $b$ atau $c$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rekonstruksi vertex sekunder (<em>Secondary Vertex</em> / SV) dan <em>b-tagging</em></em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip fisika b-tagging.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai ambang jarak absolut tanpa membaginya dengan ketidakpastian $\sigma_L$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meson $B$ dan $D$ memiliki umur cukup panjang sehingga membentuk vertex sekunder berjarak ratusan $\mu\text{m}$ hingga beberapa $\text{mm}$ dari vertex primer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cari jejak dengan signifikansi impact parameter $d_0/\sigma_{d_0}$ tinggi; 2. Fit dua atau lebih jejak ke satu titik potong bersama; 3. Evaluasi panjang terbang $L_{xy}$ dan massa invarian SV.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kandidat vertex sekunder memiliki jarak terbang transversal terukur $L_{xy} = 1{,}8\text{ mm}$ dengan ketidakpastian $\sigma_{L} = 0{,}2\text{ mm}$. Hitung signifikansi jarak terbang $L_{xy}/\sigma_L$! <em>Kunci singkat:</em> $1{,}8 / 0{,}2 = 9{,}0\,\sigma$ (sinyal kuat peluruhan berumur panjang!). <em>Latihan:</em> Hitung signifikansi jika $\sigma_L$ memburuk menjadi $0{,}9\text{ mm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip fisika b-tagging tanpa rincian klasifikasi machine learning modern.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Rekonstruksi vertex primer (<em>Primary Vertex</em> / PV)</em> dengan penerapan di <em>Pengukuran <em>beam spot</em> (posisi dan ukuran wilayah tabrakan)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai ambang jarak absolut tanpa membaginya dengan ketidakpastian $\sigma_L$.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran <em>beam spot</em> (posisi dan ukuran wilayah tabrakan)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan koordinat rata-rata dan lebar daerah interaksi berkas secara kontinu per run.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan koordinat rata-rata dan lebar daerah interaksi berkas secara kontinu per run.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran <em>beam spot</em> (posisi dan ukuran wilayah tabrakan)</em>.</li><li>Pendalaman materi mengenai subbab ini mengaitkan data PV detektor kembali ke pemantauan parameter berkas collider.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap posisi <em>beam spot</em> tetap di $(0,0,0)$ sepanjang tahun tanpa pembaruan per fill.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan mengumpulkan ribuan vertex primer dari banyak event, posisi pusat $(x_{BS}, y_{BS}, z_{BS})$ dan lebar $(\sigma_x, \sigma_y, \sigma_z)$ berkas diukur presisi sebagai kendala fit vertex.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Akumulasi koordinat PV selama beberapa menit; 2. Lakukan fit Gaussian 3D; 3. Terapkan hasil <em>beam spot</em> sebagai batas awal fit <em>impact parameter</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika distribusi $x$ dari $10.000$ vertex primer memiliki lebar $\sigma_x = 20\,\mu\text{m}$, berapa galat baku penentuan pusat rata-rata <em>beam spot</em> ($\sigma_x/\sqrt{N}$)? <em>Kunci singkat:</em> $20 / \sqrt{10.000} = 0{,}20\,\mu\text{m}$! <em>Latihan:</em> Hitung galat baku bila sampel hanya $100$ vertex.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengaitkan data PV detektor kembali ke pemantauan parameter berkas collider.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Rekonstruksi vertex sekunder (<em>Secondary Vertex</em> / SV) dan <em>b-tagging</em></em> agar siap dipakai pada analisis <em>Peran ketebalan pipa berkas berilium ($Be$)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap posisi <em>beam spot</em> tetap di $(0,0,0)$ sepanjang tahun tanpa pembaruan per fill.</p>

  </details>

  <details>
  <summary><h3>D. Peran ketebalan pipa berkas berilium ($Be$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa pipa vakum di tengah detektor selalu dibuat dari logam mahal berilium.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa pipa vakum di tengah detektor selalu dibuat dari logam mahal berilium.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peran ketebalan pipa berkas berilium ($Be$)</em>.</li><li>Pendalaman materi mengenai subbab ini membandingkan material pipa.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengganti pipa berilium dengan baja tahan karat standar tepat di bawah lapisan piksel terdalam.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berilium memiliki nomor atom sangat rendah ($Z = 4$) dan panjang radiasi sangat besar ($X_0 \approx 35{,}3\text{ cm}$), sehingga kuat menahan vakum namun meminimalkan hamburan ganda tepat sebelum lapisan piksel pertama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan $x/X_0$ pipa berilium ($0{,}8\text{ mm}$) vs baja tahan karat ($0{,}8\text{ mm}$, $X_0 = 1{,}76\text{ cm}$); 2. Evaluasi dampak terhadap $\sigma(d_0)$; 3. Terapkan protokol keselamatan debu berilium (toksik!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung persentase panjang radiasi ($x/X_0$) untuk pipa berilium tebal $0{,}8\text{ mm}$ ($X_0 = 353\text{ mm}$) vs baja ($X_0 = 17{,}6\text{ mm}$)! <em>Kunci singkat:</em> Berilium: $0{,}23\%\,X_0$; baja: $4{,}55\%\,X_0$ ($20\times$ lebih buruk bagi resolusi vertex!). <em>Latihan:</em> Berapa kali lipat sudut hamburan ganda lebih kecil pada pipa berilium?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membandingkan material pipa tanpa prosedur permesinan aman berilium.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran <em>beam spot</em> (posisi dan ukuran wilayah tabrakan)</em> utuh, parameter di sini diteruskan ke <em>Pengenalan singkat <em>primary vertex efficiency</em> dan bias</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Mengganti pipa berilium dengan baja tahan karat standar tepat di bawah lapisan piksel terdalam.</p>

  </details>

  <details>
  <summary><h3>E. Pengenalan singkat <em>primary vertex efficiency</em> dan bias</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai keandalan penemuan vertex pada event ber-multiplisitas rendah.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai keandalan penemuan vertex pada event ber-multiplisitas rendah.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengenalan singkat <em>primary vertex efficiency</em> dan bias</em>.</li><li>Pendalaman materi mengenai kajian vertexing dengan uji validasi Monte Carlo dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan evaluasi <em>pull distribution</em> saat memvalidasi estimasi ketidakpastian $\sigma_z$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Efisiensi rekonstruksi PV mendekati $100\%$ pada event multi-jejak, tetapi dapat turun pada peluruhan bersih hanya $2$ jejak atau saat dua vertex saling bergabung (<em>vertex merging</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan posisi PV hasil rekonstruksi terhadap nilai sejati simulasi Monte Carlo; 2. Ukur <em>pull distribution</em> ($z_{rec} - z_{true})/\sigma_z$; 3. Evaluasi fraksi penggabungan dua vertex berdekatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika resolusi vertex adalah $\sigma_z = 50\,\mu\text{m}$ dan dua vertex berbeda terpisah hanya $40\,\mu\text{m}$, apakah algoritma clustering mudah memisahkan keduanya? <em>Kunci singkat:</em> Sulit (jarak $< 1\,\sigma$, berisiko tinggi mengalami <em>vertex merging</em>!). <em>Latihan:</em> Berapa jarak minimum agar kedua vertex terpisah minimal $5\,\sigma$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup kajian vertexing dengan uji validasi Monte Carlo dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Peran ketebalan pipa berkas berilium ($Be$)</em> dan mendasari keputusan pada <em>Radiasi Cherenkov dan sudut kerucut $\cos\theta_c = 1/(n\beta)$</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Tracking &amp; Vertexing</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan evaluasi <em>pull distribution</em> saat memvalidasi estimasi ketidakpastian $\sigma_z$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Detektor Cincin Cherenkov, TOF, dan Identifikasi Partikel Pendamping</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Detektor Cincin Cherenkov, TOF, dan Identifikasi Partikel Pendamping melalui rangkaian materi: Radiasi Cherenkov dan sudut kerucut $\cos\theta_c = 1/(n\beta)$, Detektor RICH (<em>Ring Imaging Cherenkov</em>) untuk pemisahan $\pi/K/p$, Detektor waktu terbang (<em>Time-of-Flight</em> / TOF), Detektor <em>Transition Radiation</em> (TRT) untuk identifikasi elektron, Menggabungkan seluruh detektor jejak dalam sistem PID terpadu.</p>

  <details>
  <summary><h3>A. Radiasi Cherenkov dan sudut kerucut $\cos\theta_c = 1/(n\beta)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung ambang kecepatan dan sudut emisi cahaya Cherenkov dalam medium berindeks bias $n$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ambang kecepatan dan sudut emisi cahaya Cherenkov dalam medium berindeks bias $n$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Radiasi Cherenkov dan sudut kerucut $\cos\theta_c = 1/(n\beta)$</em>.</li><li>Pendalaman materi mengenai kinematika Cherenkov.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira partikel melampaui kecepatan cahaya <em>di ruang hampa</em> (hanya melampaui $c/n$ di medium!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel bermuatan yang bergerak lebih cepat dari kecepatan fase cahaya di medium ($\beta > 1/n$) memancarkan cahaya biru kerucut pada sudut $\theta_c = \arccos(1/(n\beta))$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung ambang $\beta_{th} = 1/n$; 2. Evaluasi $\cos\theta_c = 1/(n\beta)$; 3. Ukur radius cincin di detektor foton untuk mendapatkan $\beta$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam radiator aerogel silika berindeks bias $n = 1{,}05$, hitung kecepatan ambang $\beta_{th}$ dan sudut Cherenkov maksimum ($\beta \to 1$)! <em>Kunci singkat:</em> $\beta_{th} = 1/1{,}05 \approx 0{,}952$; $\theta_{max} = \arccos(0{,}952) \approx 17{,}8^\circ$. <em>Latihan:</em> Hitung sudut Cherenkov maksimum di dalam air murni ($n = 1{,}33$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kinematika Cherenkov tanpa menghitung jumlah foton Frank-Tamm.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengenalan singkat <em>primary vertex efficiency</em> dan bias</em>, uraian ini membuka jalan menuju <em>Detektor RICH (<em>Ring Imaging Cherenkov</em>) untuk pemisahan $\pi/K/p$</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 12 (Cherenkov &amp; TOF)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira partikel melampaui kecepatan cahaya <em>di ruang hampa</em> (hanya melampaui $c/n$ di medium!).</p>

  </details>

  <details>
  <summary><h3>B. Detektor RICH (<em>Ring Imaging Cherenkov</em>) untuk pemisahan $\pi/K/p$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami peran cermin dan sensor foton tunggal (PMT/SiPM) untuk mengukur cincin sudut $\theta_c$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran cermin dan sensor foton tunggal (PMT/SiPM) untuk mengukur cincin sudut $\theta_c$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Detektor RICH (<em>Ring Imaging Cherenkov</em>) untuk pemisahan $\pi/K/p$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada geometri optik RICH.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai radiator tunggal untuk seluruh rentang momentum dari $1$ hingga $100\text{ GeV}/c$ (biasanya butuh $2\text{–}3$ radiator berbeda!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menggabungkan momentum $p$ dari tracker silikon dan sudut $\theta_c$ (kecepatan $\beta$) dari RICH, massa partikel dihitung langsung lewat $m = p\sqrt{1/\beta^2 - 1}$ (sangat vital di LHCb!).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur radius cincin Cherenkov $R_c = f \tan\theta_c$; 2. Hitung $\beta$; 3. Evaluasi massa rekonstruksi dan pisahkan $\pi, K, p$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah detektor RICH berpanjang fokus $f = 1{,}0\text{ m}$ mengukur dua cincin dengan $\theta_1 = 50\text{ mrad}$ dan $\theta_2 = 55\text{ mrad}$. Hitung selisih radius cincin $\Delta R$ di bidang fotodetektor! <em>Kunci singkat:</em> $\Delta R \approx 1.000 \times 0{,}005 = 5{,}0\text{ mm}$. <em>Latihan:</em> Berapa selisih radius bila panjang fokus diperpanjang menjadi $2{,}0\text{ m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada geometri optik RICH tanpa membahas koreksi aberasi kromatik.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Radiasi Cherenkov dan sudut kerucut $\cos\theta_c = 1/(n\beta)$</em> dengan penerapan di <em>Detektor waktu terbang (<em>Time-of-Flight</em> / TOF)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Identification</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai radiator tunggal untuk seluruh rentang momentum dari $1$ hingga $100\text{ GeV}/c$ (biasanya butuh $2\text{–}3$ radiator berbeda!).</p>

  </details>

  <details>
  <summary><h3>C. Detektor waktu terbang (<em>Time-of-Flight</em> / TOF)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung perbedaan waktu tiba antara dua spesies partikel ber-momentum sama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perbedaan waktu tiba antara dua spesies partikel ber-momentum sama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Detektor waktu terbang (<em>Time-of-Flight</em> / TOF)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kinematika TOF.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira waktu mulai $t_0$ dari collider tidak memengaruhi ketidakpastian total TOF.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dua partikel bermassa $m_1, m_2$ menempuh jarak $L$ pada momentum $p$ memiliki selisih waktu terbang $\Delta t = \frac{L}{c}\left(\sqrt{1+(m_2 c/p)^2} - \sqrt{1+(m_1 c/p)^2}\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\beta_1, \beta_2$ pada momentum $p$; 2. Evaluasi selisih waktu $\Delta t = (L/c)(1/\beta_2 - 1/\beta_1)$; 3. Bandingkan dengan resolusi waktu sistem ($\sim 30\text{–}80\text{ ps}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada jarak $L = 3{,}0\text{ m}$ dan $p = 1{,}0\text{ GeV}/c$: pion ($\beta \approx 0{,}990$) vs kaon ($\beta \approx 0{,}897$). Hitung selisih waktu terbang $\Delta t$! <em>Kunci singkat:</em> $\Delta t = (3/3\times 10^8)(1/0{,}897 - 1/0{,}990) \approx 10\text{ ns} \times 0{,}105 \approx 1{,}05\text{ ns}$ ($1.050\text{ ps}$, sangat mudah dipisahkan oleh MRPC/LGAD!). <em>Latihan:</em> Mengapa TOF mulai kehilangan daya pisah di atas beberapa $\text{GeV}/c$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kinematika TOF tanpa membahas elektronik TDC presisi pikodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Detektor RICH (<em>Ring Imaging Cherenkov</em>) untuk pemisahan $\pi/K/p$</em> agar siap dipakai pada analisis <em>Detektor <em>Transition Radiation</em> (TRT) untuk identifikasi elektron</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Identification</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira waktu mulai $t_0$ dari collider tidak memengaruhi ketidakpastian total TOF.</p>

  </details>

  <details>
  <summary><h3>D. Detektor <em>Transition Radiation</em> (TRT) untuk identifikasi elektron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami pemancaran sinar-X lembut ketika partikel ultra-relativistik ($\gamma > 1.000$) menembus batas dielektrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pemancaran sinar-X lembut ketika partikel ultra-relativistik ($\gamma > 1.000$) menembus batas dielektrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Detektor <em>Transition Radiation</em> (TRT) untuk identifikasi elektron</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip TRD.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengisi tabung straw TRD dengan argon murah alih-alih xenon yang jauh lebih efisien menyerap foton sinar-X $\text{keV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas radiasi transisi sebanding dengan faktor Lorentz $\gamma$; karena elektron bermassa sangat ringan ($0{,}511\text{ MeV}$), ia memiliki $\gamma \gg 1.000$ bahkan pada beberapa $\text{GeV}$, membedakannya tajam dari pion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\gamma = E/(mc^2)$ untuk elektron vs pion; 2. Gunakan ratusan lapis foil radiator untuk memperbanyak foton sinar-X; 3. Tangkap foton di tabung straw gas xenon.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada energi $E = 10\text{ GeV}$, bandingkan faktor Lorentz $\gamma$ bagi elektron ($0{,}511\text{ MeV}$) vs pion ($140\text{ MeV}$)! <em>Kunci singkat:</em> Elektron: $\gamma \approx 19.570$ (memancarkan radiasi transisi kuat!); pion: $\gamma \approx 71$ (hampir nol!). <em>Latihan:</em> Pada energi berapa pion baru mulai mencapai ambang $\gamma = 1.000$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip TRD tanpa menurunkan spektrum sudut radiasi transisi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Detektor waktu terbang (<em>Time-of-Flight</em> / TOF)</em> utuh, parameter di sini diteruskan ke <em>Menggabungkan seluruh detektor jejak dalam sistem PID terpadu</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Identification</p>

  <h4>Kesalahan umum</h4>
  <p>Mengisi tabung straw TRD dengan argon murah alih-alih xenon yang jauh lebih efisien menyerap foton sinar-X $\text{keV}$.</p>

  </details>

  <details>
  <summary><h3>E. Menggabungkan seluruh detektor jejak dalam sistem PID terpadu</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan rentang momentum komplementer dari $dE/dx$, TOF, RICH, dan TRT.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan rentang momentum komplementer dari $dE/dx$, TOF, RICH, dan TRT.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Menggabungkan seluruh detektor jejak dalam sistem PID terpadu</em>.</li><li>Pendalaman materi mengenai subbab ini menyintesis kolaborasi detektor PID di eksperimen collider.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung penolakan gabungan dengan menjumlahkan faktor penolakan alih-alih mengalikannya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tidak ada satu teknik PID yang unggul di semua energi: TOF unggul di $< 2\text{ GeV}/c$, $dE/dx$ di $< 1\text{ GeV}/c$ dan daerah kenaikan relativistik, RICH di $2\text{–}100\text{ GeV}/c$, dan TRT khusus $e/\pi$ di $\text{GeV–TeV}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan rentang momentum studi fisika; 2. Gabungkan peluang (<em>likelihood</em>) dari seluruh detektor; 3. Evaluasi kemurnian dan efisiensi seleksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika detektor A memberi efisiensi $95\%$ dengan penolakan pion $10\times$ dan detektor B independen memberi efisiensi $90\%$ dengan penolakan pion $20\times$, berapa total efisiensi sinyal dan faktor penolakan latar pion gabungannya? <em>Kunci singkat:</em> Efisiensi $= 0{,}95 \times 0{,}90 = 85{,}5\%$; penolakan pion $= 10 \times 20 = 200\times$! <em>Latihan:</em> Hitung berapa pion tersisa dari $10.000$ pion awal setelah kedua seleksi.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis kolaborasi detektor PID di eksperimen collider.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Detektor <em>Transition Radiation</em> (TRT) untuk identifikasi elektron</em> dan mendasari keputusan pada <em>Toleransi posisi sub-puluh mikrometer dan survei laser</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Identification</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung penolakan gabungan dengan menjumlahkan faktor penolakan alih-alih mengalikannya.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Sistem Penjajaran (Alignment) dan Kalibrasi Detektor Jejak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem Penjajaran (Alignment) dan Kalibrasi Detektor Jejak melalui rangkaian materi: Toleransi posisi sub-puluh mikrometer dan survei laser, Mode lemah (<em>weak modes</em>) dalam <em>track-based alignment</em>, Kalibrasi medan magnet solenoid di dalam volume tracker, Kalibrasi waktu dan <em>latency</em> pembacaan seluruh kanal, Pengukuran <em>material budget</em> menggunakan konversi foton ($\gamma \to e^+e^-$).</p>

  <details>
  <summary><h3>A. Toleransi posisi sub-puluh mikrometer dan survei laser</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa posisi nyata ribuan modul silikon harus diketahui jauh lebih akurat dari resolusi hit-nya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa posisi nyata ribuan modul silikon harus diketahui jauh lebih akurat dari resolusi hit-nya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Toleransi posisi sub-puluh mikrometer dan survei laser</em>.</li><li>Pendalaman materi mengenai prinsip alignment.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengandalkan gambar CAD pabrik saja sebagai posisi nyata akhir modul tracker di dalam magnet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pergeseran mekanis atau getaran termal sebesar $50\,\mu\text{m}$ dapat membiaskan pengukuran <em>sagitta</em> partikel ber-$p_T$ tinggi; penyelarasan akhir dicapai lewat <em>track-based alignment</em>.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Lakukan survei mekanis awal (<em>CMM/laser tracker</em>, $\sim 100\,\mu\text{m}$); 2. Kumpulkan jutaan jejak lurus (dan sinar kosmik); 3. Minimalkan residu $\sum (x_{hit} - x_{track})^2$ memakai algoritma Millepede.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah modul memiliki resolusi hit intrinsik $\sigma_{hit} = 10\,\mu\text{m}$, berapa batas maksimum galat penjajaran $\sigma_{align}$ agar total resolusi $\sqrt{\sigma_{hit}^2 + \sigma_{align}^2}$ tidak memburuk lebih dari $10\%$ ($\le 11\,\mu\text{m}$)? <em>Kunci singkat:</em> $\sigma_{align} \le \sqrt{11^2 - 10^2} = \sqrt{21} \approx 4{,}6\,\mu\text{m}$! <em>Latihan:</em> Berapa total resolusi bila galat penjajaran sebesar $10\,\mu\text{m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip alignment tanpa matriks besar Millepede-II.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Menggabungkan seluruh detektor jejak dalam sistem PID terpadu</em>, uraian ini membuka jalan menuju <em>Mode lemah (<em>weak modes</em>) dalam <em>track-based alignment</em></em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan gambar CAD pabrik saja sebagai posisi nyata akhir modul tracker di dalam magnet.</p>

  </details>

  <details>
  <summary><h3>B. Mode lemah (<em>weak modes</em>) dalam <em>track-based alignment</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali deformasi global (mis. <em>twist</em> atau <em>curl</em>) yang tidak mengubah nilai $\chi^2$ fit jejak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali deformasi global (mis. <em>twist</em> atau <em>curl</em>) yang tidak mengubah nilai $\chi^2$ fit jejak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Mode lemah (<em>weak modes</em>) dalam <em>track-based alignment</em></em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep weak modes.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyatakan alignment sempurna hanya berdasarkan nilai $\chi^2$ rata-rata kecil tanpa memeriksa puncak massa $Z$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Beberapa distorsi geometris global mempertahankan bentuk heliks sehingga tidak terdeteksi oleh residu $\chi^2$ biasa, namun membiaskan momentum $p_T$ muatan positif vs negatif secara berlawanan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek simetri distribusi $E/p$ elektron vs positron; 2. Periksa posisi puncak massa boson $Z \to \mu^+\mu^-$ terhadap $\eta$ dan $\phi$; 3. Tambahkan kendala vertex dan sinar kosmik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika distorsi <em>sagitta bias</em> menyebabkan $Z \to \mu^+\mu^-$ bergeser sebesar $+1{,}5\text{ GeV}$ pada satu sudut $\phi$, berapa persentase pergeseran massa relatif terhadap $m_Z = 91{,}2\text{ GeV}$? <em>Kunci singkat:</em> $1{,}5 / 91{,}2 \approx 1{,}6\%$ (sangat merusak pengukuran presisi!). <em>Latihan:</em> Mengapa menambahkan jejak sinar kosmik yang melintas dari atas ke bawah mematahkan simetri <em>weak modes</em>?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep weak modes tanpa dekomposisi eigen matriks alignment.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Toleransi posisi sub-puluh mikrometer dan survei laser</em> dengan penerapan di <em>Kalibrasi medan magnet solenoid di dalam volume tracker</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Menyatakan alignment sempurna hanya berdasarkan nilai $\chi^2$ rata-rata kecil tanpa memeriksa puncak massa $Z$.</p>

  </details>

  <details>
  <summary><h3>C. Kalibrasi medan magnet solenoid di dalam volume tracker</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung pengaruh ketidakakuratan pemetaan medan magnet $B$ terhadap bias momentum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengaruh ketidakakuratan pemetaan medan magnet $B$ terhadap bias momentum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kalibrasi medan magnet solenoid di dalam volume tracker</em>.</li><li>Pendalaman materi mengenai dampak ketidakpastian medan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap medan magnet solenoid selalu seragam sempurna hingga ujung silinder detektor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $p_T \propto B$, kesalahan skala global medan magnet sebesar $0{,}1\%$ langsung menimbulkan bias skala momentum $0{,}1\%$ di seluruh spektrum partikel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan medan solenoid memakai sensor Hall/NMR sebelum pemasangan tracker; 2. Koreksi ketidakseragaman di ujung silinder (<em>endcap</em>); 3. Validasi dengan puncak resonansi $J/\psi$ dan $Z$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika ketidakpastian kuat medan magnet adalah $\Delta B/B = 0{,}05\%$, berapa pergeseran absolut skala massa pada puncak resonansi boson $Z$ ($91{,}2\text{ GeV}$)? <em>Kunci singkat:</em> $\Delta m = 91{,}2 \times 5\times 10^{-4} \approx 0{,}046\text{ GeV}$ ($46\text{ MeV}$). <em>Latihan:</em> Hitung pergeseran absolut yang sama untuk meson $J/\psi$ ($3{,}10\text{ GeV}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas dampak ketidakpastian medan tanpa pemodelan FEA besi <em>return yoke</em>.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Mode lemah (<em>weak modes</em>) dalam <em>track-based alignment</em></em> agar siap dipakai pada analisis <em>Kalibrasi waktu dan <em>latency</em> pembacaan seluruh kanal</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap medan magnet solenoid selalu seragam sempurna hingga ujung silinder detektor.</p>

  </details>

  <details>
  <summary><h3>D. Kalibrasi waktu dan <em>latency</em> pembacaan seluruh kanal</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyelaraskan waktu kedatangan sinyal ribuan modul dengan toleransi sub-nanodetik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyelaraskan waktu kedatangan sinyal ribuan modul dengan toleransi sub-nanodetik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kalibrasi waktu dan <em>latency</em> pembacaan seluruh kanal</em>.</li><li>Pendalaman materi mengenai sinkronisasi waktu.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melewatkan kalibrasi offset kabel sehingga hit dari satu crossing salah masuk ke crossing sebelahnya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang kabel listrik/serat optik yang berbeda menciptakan offset waktu antar-modul; seluruh kanal wajib dikalibrasi memakai sinyal <em>time-of-flight</em> partikel dari IP.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur panjang kabel dan tunda elektronik awal; 2. Sesuaikan jendela <em>trigger latency</em> pada tiap ASIC; 3. Verifikasi puncak waktu terpusat di nol.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kabel serat optik ($n = 1{,}5$) memiliki perbedaan panjang $\Delta L = 2{,}0\text{ m}$ antara dua modul. Hitung selisih tunda sinyal $\Delta t = n\Delta L / c$ yang harus dikompensasi! <em>Kunci singkat:</em> $\Delta t = (1{,}5 \times 2{,}0) / (3\times 10^8) = 10{,}0\text{ ns}$ (cukup besar terhadap jendela crossing $25\text{ ns}$!). <em>Latihan:</em> Hitung offset waktu untuk selisih panjang kabel $0{,}3\text{ m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sinkronisasi waktu tanpa rincian sistem clock TTC.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kalibrasi medan magnet solenoid di dalam volume tracker</em> utuh, parameter di sini diteruskan ke <em>Pengukuran <em>material budget</em> menggunakan konversi foton ($\gamma \to e^+e^-$)</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 6</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan kalibrasi offset kabel sehingga hit dari satu crossing salah masuk ke crossing sebelahnya.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran <em>material budget</em> menggunakan konversi foton ($\gamma \to e^+e^-$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan distribusi material nyata di dalam tracker langsung dari data tabrakan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan distribusi material nyata di dalam tracker langsung dari data tabrakan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran <em>material budget</em> menggunakan konversi foton ($\gamma \to e^+e^-$)</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan validasi material budget dari data nyata.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung efisiensi pelacakan semata dari simulasi tanpa memvalidasi massa nyata kabel dan pipa pendingin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Foton dapat berubah menjadi pasangan $e^+e^-$ hanya saat berinteraksi dengan inti material; dengan memplot titik asal (<em>vertex</em>) seluruh konversi foton, fisikawan memperoleh foto rontgen akurat dari kabel, pipa pendingin, dan dukungan mekanis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Seleksi pasangan $e^+e^-$ bermassa invarian mendekati nol; 2. Plot radius dan posisi $z$ titik konversi; 3. Bandingkan dengan model geometri simulasi Monte Carlo.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peta konversi foton menunjukkan kepadatan $20\%$ lebih tinggi di area kabel tertentu dibanding simulasi, apa implikasi langsungnya bagi koreksi hamburan ganda? <em>Kunci singkat:</em> Sudut hamburan ganda nyata $\theta_0 \propto \sqrt{x/X_0}$ lebih besar sekitar $\sqrt{1{,}2} - 1 \approx +9{,}5\%$, sehingga model geometri MC wajib diperbaiki! <em>Latihan:</em> Mengapa metode ini tidak memerlukan pembongkaran detektor secara fisik?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan validasi material budget dari data nyata tanpa analisis efisiensi konversi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Kalibrasi waktu dan <em>latency</em> pembacaan seluruh kanal</em> dan mendasari keputusan pada <em>Rantai sinyal: Preamplifier, Shaper, Diskriminator, dan ADC/TDC</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung efisiensi pelacakan semata dari simulasi tanpa memvalidasi massa nyata kabel dan pipa pendingin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Elektronik Pembacaan (Front-End), Derau, dan Akuisisi Data</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Elektronik Pembacaan (Front-End), Derau, dan Akuisisi Data melalui rangkaian materi: Rantai sinyal: Preamplifier, Shaper, Diskriminator, dan ADC/TDC, Equivalent Noise Charge (ENC) dan rasio sinyal-terhadap-derau (SNR), Pengukuran <em>dead time</em> dan buffering <em>pipeline</em>, Transmisi data serat optik tahan radiasi dari detektor, Koreksi <em>Single-Event Upset</em> (SEU) dengan <em>Triple Modular Redundancy</em>.</p>

  <details>
  <summary><h3>A. Rantai sinyal: Preamplifier, Shaper, Diskriminator, dan ADC/TDC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan fungsi tiap blok elektronik analog-digital tepat di sebelah sensor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan fungsi tiap blok elektronik analog-digital tepat di sebelah sensor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rantai sinyal: Preamplifier, Shaper, Diskriminator, dan ADC/TDC</em>.</li><li>Pendalaman materi mengenai blok fungsional front-end.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih <em>shaping time</em> terlalu panjang ($\mu\text{s}$) di lingkungan crossing cepat $25\text{ ns}$ sehingga pulsa bertumpuk (<em>pile-up</em>).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Muatan kecil dari sensor ($\sim 4\text{ fC}$ pada silikon) diubah menjadi tegangan oleh <em>charge-sensitive amplifier</em>, diperhalus oleh <em>shaper</em>, dibandingkan terhadap ambang diskriminator, lalu didigitalisasi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan gain amplifier memadai; 2. Pilih <em>shaping time</em> sesuai keseimbangan derau seri vs paralel; 3. Simpan data sementara di memori <em>pipeline</em> menunggu keputusan trigger L1.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Muatan sinyal MIP silikon $24.000\,e^-$ ($3{,}84\text{ fC}$) masuk ke kapasitansi umpan balik $C_f = 100\text{ fF}$ pada preamplifier. Hitung tegangan puncak keluaran $V = Q / C_f$! <em>Kunci singkat:</em> $V = 3{,}84\times 10^{-15} / 10^{-13} = 38{,}4\text{ mV}$. <em>Latihan:</em> Hitung tegangan puncak bila $C_f$ diperkecil menjadi $50\text{ fF}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas blok fungsional front-end tanpa merancang transistor MOSFET.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran <em>material budget</em> menggunakan konversi foton ($\gamma \to e^+e^-$)</em>, uraian ini membuka jalan menuju <em>Equivalent Noise Charge (ENC) dan rasio sinyal-terhadap-derau (SNR)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 16–17 (Pulse Processing &amp; Electronics)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih <em>shaping time</em> terlalu panjang ($\mu\text{s}$) di lingkungan crossing cepat $25\text{ ns}$ sehingga pulsa bertumpuk (<em>pile-up</em>).</p>

  </details>

  <details>
  <summary><h3>B. Equivalent Noise Charge (ENC) dan rasio sinyal-terhadap-derau (SNR)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung margin efisiensi deteksi vs laju pemicu palsu (<em>noise occupancy</em>).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung margin efisiensi deteksi vs laju pemicu palsu (<em>noise occupancy</em>).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Equivalent Noise Charge (ENC) dan rasio sinyal-terhadap-derau (SNR)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada metrik SNR praktis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menetapkan ambang diskriminator terlalu rendah ($2\sigma$) sehingga data dibanjiri sinyal derau palsu.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kualitas front-end diukur dengan ENC (dalam satuan jumlah elektron rms); untuk efisiensi deteksi $> 99\%$ sekaligus derau palsu rendah, target desain umumnya $\mathrm{SNR} = Q_{MPV}/\mathrm{ENC} > 10\text{–}15$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $Q_{MPV}$ sinyal MIP; 2. Ukur atau hitung $\mathrm{ENC}$; 3. Tetapkan ambang diskriminator sekitar $4\text{–}5 \times \mathrm{ENC}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sensor silikon memiliki sinyal $Q_{MPV} = 22.000\,e^-$ dan elektronik memiliki $\mathrm{ENC} = 1.100\,e^-$, hitung nilai SNR dan posisi ambang $5\sigma$! <em>Kunci singkat:</em> $\mathrm{SNR} = 22.000 / 1.100 = 20$; ambang $5\sigma = 5.500\,e^-$ ($25\%$ dari sinyal MPV, sangat aman!). <em>Latihan:</em> Hitung SNR jika radiasi menurunkan sinyal MPV menjadi $11.000\,e^-$ dan menaikkan ENC ke $1.500\,e^-$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada metrik SNR praktis tanpa menurunkan spektrum derau $1/f$.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Rantai sinyal: Preamplifier, Shaper, Diskriminator, dan ADC/TDC</em> dengan penerapan di <em>Pengukuran <em>dead time</em> dan buffering <em>pipeline</em></em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 16–17 (Pulse Processing &amp; Electronics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menetapkan ambang diskriminator terlalu rendah ($2\sigma$) sehingga data dibanjiri sinyal derau palsu.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran <em>dead time</em> dan buffering <em>pipeline</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kehilangan data akibat keterbatasan waktu pemrosesan elektronik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan data akibat keterbatasan waktu pemrosesan elektronik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran <em>dead time</em> dan buffering <em>pipeline</em></em>.</li><li>Pendalaman materi mengenai model non-paralyzable dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira sistem ber-dead-time $10\,\mu\text{s}$ dapat membaca penuh laju kejadian acak $100\text{ kHz}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Selama elektronik memproses satu event (<em>dead time</em> $\tau_d$), event baru yang datang bisa hilang; efisiensi hidup (<em>live-time fraction</em>) untuk sistem non-paralyzable adalah $f_{live} = \frac{1}{1 + R\tau_d}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung laju input trigger $R$; 2. Evaluasi durasi dead time $\tau_d$; 3. Gunakan buffer FIFO/pipeline agar $f_{live} > 98\%$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika laju trigger adalah $R = 100\text{ kHz}$ dan waktu mati sistem baca adalah $\tau_d = 0{,}5\,\mu\text{s}$, hitung efisiensi waktu hidup $f_{live}$! <em>Kunci singkat:</em> $R\tau_d = 0{,}05$, sehingga $f_{live} = 1/1{,}05 \approx 95{,}2\%$ ($4{,}8\%$ data hilang!). <em>Latihan:</em> Berapa $\tau_d$ maksimum yang diizinkan agar $f_{live} \ge 99\%$ pada $R = 100\text{ kHz}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas model non-paralyzable dasar tanpa simulasi antrean FIFO bertingkat.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Equivalent Noise Charge (ENC) dan rasio sinyal-terhadap-derau (SNR)</em> agar siap dipakai pada analisis <em>Transmisi data serat optik tahan radiasi dari detektor</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 16–17 (Pulse Processing &amp; Electronics)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sistem ber-dead-time $10\,\mu\text{s}$ dapat membaca penuh laju kejadian acak $100\text{ kHz}$.</p>

  </details>

  <details>
  <summary><h3>D. Transmisi data serat optik tahan radiasi dari detektor</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kapasitas tautan serat optik untuk mengangkut data jutaan kanal keluar dari gua eksperimen.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kapasitas tautan serat optik untuk mengangkut data jutaan kanal keluar dari gua eksperimen.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Transmisi data serat optik tahan radiasi dari detektor</em>.</li><li>Pendalaman materi mengenai subbab ini mengaitkan detektor dengan sistem komunikasi optik tahan radiasi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai transceiver optik kantor komersial di dekat pipa berkas tanpa uji radiasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Data digital hasil <em>zero suppression</em> dikirim melalui ribuan tautan serat optik kecepatan tinggi (mis. $10\text{ Gbps}$ per serat) tahan radiasi (<em>lpGBT</em>) menuju ruang elektronik bawah tanah yang aman.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung laju data per modul (<em>bandwidth</em>); 2. Pilih jumlah serat optik cadangan; 3. Lindungi komponen elektronik optik terhadap <em>Single-Event Upset</em> (SEU).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah sub-detektor menghasilkan laju data total $20\text{ Tbps}$ setelah <em>zero suppression</em> dan setiap tautan serat optik membawa $10\text{ Gbps}$, berapa minimum tautan serat yang dibutuhkan? <em>Kunci singkat:</em> $20.000 / 10 = 2.000$ serat optik! <em>Latihan:</em> Hitung jumlah serat bila ditambahkan margin kapasitas $25\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengaitkan detektor dengan sistem komunikasi optik tahan radiasi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran <em>dead time</em> dan buffering <em>pipeline</em></em> utuh, parameter di sini diteruskan ke <em>Koreksi <em>Single-Event Upset</em> (SEU) dengan <em>Triple Modular Redundancy</em></em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Electronics &amp; DAQ</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai transceiver optik kantor komersial di dekat pipa berkas tanpa uji radiasi.</p>

  </details>

  <details>
  <summary><h3>E. Koreksi <em>Single-Event Upset</em> (SEU) dengan <em>Triple Modular Redundancy</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu melindungi register logika FPGA/ASIC dari pembalikan bit acak akibat partikel hadron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu melindungi register logika FPGA/ASIC dari pembalikan bit acak akibat partikel hadron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Koreksi <em>Single-Event Upset</em> (SEU) dengan <em>Triple Modular Redundancy</em></em>.</li><li>Pendalaman materi mengenai prinsip TMR.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap kesalahan SEU bersifat permanen seperti kerusakan fisik transistor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu partikel bermuatan menembus sel memori CMOS sanggup membalik bit $0 \leftrightarrow 1$ (<em>SEU</em>); <em>Triple Modular Redundancy</em> (TMR) menyalin logika tiga kali dan memilih nilai mayoritas (2 dari 3).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung peluang SEU satu bit ($p$); 2. Terapkan voting mayoritas $3$-jalur; 3. Evaluasi penurunan peluang gagal menjadi $\sim 3p^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika peluang SEU satu register konfigurasi adalah $p = 10^{-4}$ per jam, berapa peluang kegagalan logika setelah menerapkan TMR ($3p^2$)? <em>Kunci singkat:</em> $3 \times 10^{-8}$ per jam ($3.333\times$ lebih andal!). <em>Latihan:</em> Mengapa desain TMR tetap membutuhkan penyegaran berkala (<em>scrubbing</em>) memori konfigurasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip TMR tanpa merancang gerbang <em>voter</em> silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Transmisi data serat optik tahan radiasi dari detektor</em> dan mendasari keputusan pada <em>Prinsip simulasi Monte Carlo <em>Geant4</em></em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Electronics &amp; DAQ</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap kesalahan SEU bersifat permanen seperti kerusakan fisik transistor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Simulasi Detektor (Geant4) dan Validasi Berkas Uji</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Simulasi Detektor (Geant4) dan Validasi Berkas Uji melalui rangkaian materi: Prinsip simulasi Monte Carlo <em>Geant4</em>, Tahap <em>digitization</em> (dari deposisi energi ke sinyal elektronik), Pengujian berkas uji (<em>Test Beam</em>) di CERN/DESY, Analisis kurva efisiensi terhadap ambang (<em>S-curve scan</em>), Pengukuran distribusi residu dan pemisahan resolusi intrinsik.</p>

  <details>
  <summary><h3>A. Prinsip simulasi Monte Carlo <em>Geant4</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami alur simulasi interaksi partikel satu demi satu di dalam geometri detektor 3D.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami alur simulasi interaksi partikel satu demi satu di dalam geometri detektor 3D.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Prinsip simulasi Monte Carlo <em>Geant4</em></em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip kerja Geant4.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan detail kabel, lem, dan pendingin dalam geometri simulasi sehingga meremehkan hamburan ganda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Geant4 melacak lintasan partikel melewati volume detektor, mensimulasikan secara acak ionisasi, hamburan ganda, bremsstrahlung, dan reaksi nuklir sesuai tabel penampang lintang PDG.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bangun geometri dan komposisi material 3D akurat; 2. Pilih <em>physics list</em> sesuai rentang energi; 3. Rekam energi dan koordinat <em>step</em> di volume sensitif.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah simulasi Geant4 melacak $10^6$ partikel primer dan memakan waktu CPU rata-rata $50\text{ ms}$ per event pada satu inti prosesor, berapa jam waktu komputasi untuk $1$ inti (dan berapa bila diparalelkan ke $1.000$ inti)? <em>Kunci singkat:</em> $1$ inti: $50.000\text{ s} \approx 13{,}9$ jam; $1.000$ inti: hanya $50\text{ detik}$! <em>Latihan:</em> Mengapa simulasi detektor di LHC sering memakai <em>fast simulation</em> untuk sebagian komponen?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip kerja Geant4 tanpa tutorial kode C++.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Koreksi <em>Single-Event Upset</em> (SEU) dengan <em>Triple Modular Redundancy</em></em>, uraian ini membuka jalan menuju <em>Tahap <em>digitization</em> (dari deposisi energi ke sinyal elektronik)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan detail kabel, lem, dan pendingin dalam geometri simulasi sehingga meremehkan hamburan ganda.</p>

  </details>

  <details>
  <summary><h3>B. Tahap <em>digitization</em> (dari deposisi energi ke sinyal elektronik)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi keluaran ideal Geant4 menjadi format data mentah identik dengan perangkat keras nyata.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi keluaran ideal Geant4 menjadi format data mentah identik dengan perangkat keras nyata.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Tahap <em>digitization</em> (dari deposisi energi ke sinyal elektronik)</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan pemodelan respons detektor.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membandingkan efisiensi rekonstruksi langsung dari <em>hits</em> Geant4 murni tanpa simulasi derau dan ambang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tahap <em>digitization</em> menambahkan difusi muatan, kecepatan drift, penguatan gas, derau elektronik ENC, dan pemotongan ambang diskriminator di atas data deposisi energi Geant4.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ubah energi ke pasangan muatan ($/W$); 2. Terapkan <em>charge sharing</em> dan derau Gaussian ENC; 3. Digitalisasi ke format alamat kanal & ToT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu step Geant4 menyetor $\Delta E = 90\text{ keV}$ di silikon ($W = 3{,}6\text{ eV}$), menghasilkan $25.000\,e^-$. Jika efisiensi pengumpulan muatan (<em>CCE</em>) turun menjadi $80\%$ akibat radiasi dan terbagi $60/40$ ke dua strip, berapa elektron yang dibaca masing-masing strip? <em>Kunci singkat:</em> Total kumpul $= 20.000\,e^-$; strip 1 $= 12.000\,e^-$, strip 2 $= 8.000\,e^-$. <em>Latihan:</em> Apakah kedua strip tetap terbaca bila ambang diskriminator sebesar $5.000\,e^-$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pemodelan respons detektor tanpa kalibrasi detail ASIC.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip simulasi Monte Carlo <em>Geant4</em></em> dengan penerapan di <em>Pengujian berkas uji (<em>Test Beam</em>) di CERN/DESY</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan efisiensi rekonstruksi langsung dari <em>hits</em> Geant4 murni tanpa simulasi derau dan ambang.</p>

  </details>

  <details>
  <summary><h3>C. Pengujian berkas uji (<em>Test Beam</em>) di CERN/DESY</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami peran teleskop berkas uji untuk mengukur resolusi dan efisiensi mutlak sebuah prototipe sensor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami peran teleskop berkas uji untuk mengukur resolusi dan efisiensi mutlak sebuah prototipe sensor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengujian berkas uji (<em>Test Beam</em>) di CERN/DESY</em>.</li><li>Pendalaman materi mengenai prinsip test beam.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa mengurangi kontribusi resolusi teleskop ($\sigma_{tel}$) saat menghitung resolusi intrinsik DUT ($\sigma_{DUT} = \sqrt{\sigma_{res}^2 - \sigma_{tel}^2}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prototipe (<em>Device Under Test</em> / DUT) dipasang di tengah beberapa lapisan teleskop silikon presisi tinggi; berkas elektron atau pion energi tinggi menembus keduanya sehingga efisiensi dan residu posisi DUT terukur langsung.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rekonstruksi jejak referensi dari lapisan teleskop; 2. Ekstrapolasi ke bidang DUT; 3. Hitung efisiensi $\varepsilon = N_{matched}/N_{ref}$ dan lebar residu $\sigma_{res}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah teleskop mencatat $1.000$ lintasan referensi menembus area aktif DUT dan DUT mendeteksi $992$ hit yang cocok. Hitung efisiensi deteksi dan simpangan baku binomialnya ($\sqrt{p(1-p)/N}$)! <em>Kunci singkat:</em> $\varepsilon = 99{,}2\% \pm 0{,}28\%$. <em>Latihan:</em> Berapa jumlah lintasan referensi yang dibutuhkan untuk menurunkan ketidakpastian efisiensi ke $\sim 0{,}1\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip test beam tanpa tata letak mekanis ruang uji.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Tahap <em>digitization</em> (dari deposisi energi ke sinyal elektronik)</em> agar siap dipakai pada analisis <em>Analisis kurva efisiensi terhadap ambang (<em>S-curve scan</em>)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi kontribusi resolusi teleskop ($\sigma_{tel}$) saat menghitung resolusi intrinsik DUT ($\sigma_{DUT} = \sqrt{\sigma_{res}^2 - \sigma_{tel}^2}$).</p>

  </details>

  <details>
  <summary><h3>D. Analisis kurva efisiensi terhadap ambang (<em>S-curve scan</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengukur derau ENC dan kalibrasi ambang tiap kanal melalui sapuan pulsa injeksi uji.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur derau ENC dan kalibrasi ambang tiap kanal melalui sapuan pulsa injeksi uji.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Analisis kurva efisiensi terhadap ambang (<em>S-curve scan</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prosedur kalibrasi S-curve.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan ambang tetap tanpa melakukan penyeimbangan (<em>threshold tuning</em>) antar ribuan kanal piksel.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyuntikkan muatan tetap $Q_{in}$ berulang sambil menyapu tegangan ambang diskriminator, peluang lolos mengikuti fungsi galat terbalik (<em>S-curve</em>) berbentuk error function; titik $50\%$ adalah ambang tepat dan lebar transisinya adalah $\mathrm{ENC}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Suntikkan muatan uji diketahui; 2. Sapu ambang dari rendah ke tinggi; 3. Fit <em>erfc</em> untuk memperoleh nilai tengah (gain) dan lebar ($\mathrm{ENC}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada uji <em>S-curve</em> dengan muatan injeksi $10.000\,e^-$, peluang lolos turun dari $84\%$ ke $16\%$ (rentang $\pm 1\,\sigma$, lebar $2\sigma$) antara ambang $8.000\,e^-$ dan $12.000\,e^-$. Berapa nilai derau ENC kanal tersebut? <em>Kunci singkat:</em> $2\sigma = 4.000 \implies \mathrm{ENC} = 2.000\,e^-$. <em>Latihan:</em> Jika rentang $84\%$ ke $16\%$ hanya selebar $2.400\,e^-$, berapa nilai ENC?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prosedur kalibrasi S-curve tanpa menyertakan rutin fitting Python.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengujian berkas uji (<em>Test Beam</em>) di CERN/DESY</em> utuh, parameter di sini diteruskan ke <em>Pengukuran distribusi residu dan pemisahan resolusi intrinsik</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 17</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan ambang tetap tanpa melakukan penyeimbangan (<em>threshold tuning</em>) antar ribuan kanal piksel.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran distribusi residu dan pemisahan resolusi intrinsik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung ketepatan sejati sebuah sensor dari data residu yang sudah dikoreksi teleskop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketepatan sejati sebuah sensor dari data residu yang sudah dikoreksi teleskop.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran distribusi residu dan pemisahan resolusi intrinsik</em>.</li><li>Pendalaman materi mengenai subbab ini melatih koreksi dekonvolusi kuadratik resolusi uji berkas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melaporkan $\sigma_{res}$ mentah sebagai resolusi intrinsik tanpa mengurangkan ketidakpastian teleskop.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Residu teramati $\sigma_{res}$ selalu merupakan penjumlahan kuadrat resolusi intrinsik sensor dan resolusi prediksi lintasan: $\sigma_{res}^2 = \sigma_{DUT}^2 + \sigma_{tel}^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Fit kurva Gaussian pada residu ($x_{DUT} - x_{pred}$); 2. Hitung $\sigma_{tel}$ dari model geometri/MS teleskop; 3. Evaluasi $\sigma_{DUT} = \sqrt{\sigma_{res}^2 - \sigma_{tel}^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika uji berkas menghasilkan $\sigma_{res} = 13{,}0\,\mu\text{m}$ dan prediksi teleskop memiliki resolusi $\sigma_{tel} = 5{,}0\,\mu\text{m}$, hitung resolusi intrinsik sensor DUT! <em>Kunci singkat:</em> $\sigma_{DUT} = \sqrt{169 - 25} = \sqrt{144} = 12{,}0\,\mu\text{m}$. <em>Latihan:</em> Hitung $\sigma_{DUT}$ jika $\sigma_{res} = 10\,\mu\text{m}$ dan $\sigma_{tel} = 6\,\mu\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini melatih koreksi dekonvolusi kuadratik resolusi uji berkas.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Analisis kurva efisiensi terhadap ambang (<em>S-curve scan</em>)</em> dan mendasari keputusan pada <em>Pencitraan medis: tomografi proton dan <em>PET</em></em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Melaporkan $\sigma_{res}$ mentah sebagai resolusi intrinsik tanpa mengurangkan ketidakpastian teleskop.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Aplikasi Detektor Jejak di Luar Fisika Energi Tinggi</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Aplikasi Detektor Jejak di Luar Fisika Energi Tinggi melalui rangkaian materi: Pencitraan medis: tomografi proton dan <em>PET</em>, Muografi (tomografi muon kosmik) untuk gunung berapi dan piramida, Detektor jejak luar angkasa (AMS-02 di ISS), Pemeriksaan keamanan kontainer dengan hamburan muon, Pendidikan dan detektor meja mini (<em>Cosmic Watch</em> & <em>Timepix</em>).</p>

  <details>
  <summary><h3>A. Pencitraan medis: tomografi proton dan <em>PET</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami pemanfaatan sensor silikon/sintilator cepat untuk memetakan organ tubuh dan terapi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pemanfaatan sensor silikon/sintilator cepat untuk memetakan organ tubuh dan terapi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pencitraan medis: tomografi proton dan <em>PET</em></em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada adaptasi tracker ke medis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai sensor tebal berlapis-lapis untuk proton CT sehingga memperparah hamburan ganda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Tracker silikon berketebalan tipis dipakai memantau lintasan proton sebelum dan sesudah melewati pasien (<em>proton CT</em>) guna mengkalibrasi ketepatan puncak Bragg tumor.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur posisi & arah proton sebelum dan sesudah tubuh; 2. Ukur energi sisa di kalorimeter; 3. Rekonstruksi peta daya henti 3D jaringan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika resolusi sudut tracker proton adalah $1\text{ mrad}$ pada jarak $0{,}20\text{ m}$ ke tengah tubuh pasien, estimasi ketajaman posisi spasial (<em>blur</em>)! <em>Kunci singkat:</em> $0{,}20 \times 10^{-3} = 0{,}20\text{ mm}$ ($200\,\mu\text{m}$). <em>Latihan:</em> Mengapa hamburan ganda proton di jaringan tubuh tetap menjadi pembatas utama resolusi proton CT?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada adaptasi tracker ke medis tanpa merancang protokol klinis.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran distribusi residu dan pemisahan resolusi intrinsik</em>, uraian ini membuka jalan menuju <em>Muografi (tomografi muon kosmik) untuk gunung berapi dan piramida</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai sensor tebal berlapis-lapis untuk proton CT sehingga memperparah hamburan ganda.</p>

  </details>

  <details>
  <summary><h3>B. Muografi (tomografi muon kosmik) untuk gunung berapi dan piramida</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggunakan muon kosmik alami untuk memindai struktur padat raksasa tanpa merusak.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggunakan muon kosmik alami untuk memindai struktur padat raksasa tanpa merusak.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Muografi (tomografi muon kosmik) untuk gunung berapi dan piramida</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip muografi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira muografi bekerja cepat seperti foto sinar-X (memerlukan akumulasi berhari-hari hingga berbulan-bulan!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Muon sinar kosmik berenergi tinggi menembus ratusan meter batu; dengan memasang beberapa lapisan detektor jejak (emulsi, plastik sintilator, atau Micromegas), fisikawan memetakan rongga tersembunyi di piramida atau ruang magma.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang minimal $2\text{–}3$ bidang pelacak untuk mengukur sudut datang $(\theta, \phi)$; 2. Bandingkan laju fluks muon terukur terhadap prediksi simulasi batu padat; 3. Identifikasi area ber-fluks lebih tinggi (rongga!).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Fluks muon kosmik vertikal di permukaan laut kira-kira $1\text{ muon/(cm}^2\cdot\text{menit)}$. Jika satu detektor muografi seluas $1{,}0\text{ m}^2$ ($10^4\text{ cm}^2$) diarahkan ke lereng, berapa total muon yang terekam per detik jika hanya $1\%$ menembus sudut target tebal? <em>Kunci singkat:</em> $10^4 / 60 \times 0{,}01 \approx 1{,}67\text{ muon/detik}$ (cukup memetakan struktur dalam beberapa minggu!). <em>Latihan:</em> Berapa total muon yang terkumpul dalam $30$ hari pengamatan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip muografi tanpa pemodelan inversi tomografi densitas.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pencitraan medis: tomografi proton dan <em>PET</em></em> dengan penerapan di <em>Detektor jejak luar angkasa (AMS-02 di ISS)</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Cosmic Rays &amp; Applications</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira muografi bekerja cepat seperti foto sinar-X (memerlukan akumulasi berhari-hari hingga berbulan-bulan!).</p>

  </details>

  <details>
  <summary><h3>C. Detektor jejak luar angkasa (AMS-02 di ISS)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali adaptasi tracker silikon ke kondisi ekstrem vakum dan suhu luar angkasa.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali adaptasi tracker silikon ke kondisi ekstrem vakum dan suhu luar angkasa.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Detektor jejak luar angkasa (AMS-02 di ISS)</em>.</li><li>Pendalaman materi mengenai penerapan luar angkasa.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai magnet superkonduktor berpendingin helium cair berumur pendek untuk misi ruang angkasa dekade panjang.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spektrometer magnetik <em>Alpha Magnetic Spectrometer</em> (AMS-02) di Stasiun Luar Angkasa Internasional memakai $9$ lapis tracker silikon di medan magnet permanen untuk memisahkan materi dan antimateri kosmik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Minimalkan konsumsi daya listrik dan massa peluncuran; 2. Gunakan pendingin termal radiator ruang angkasa; 3. Pastikan ketahanan radiasi dan getaran roket.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Tracker AMS-02 memiliki resolusi posisi sekitar $10\,\mu\text{m}$ untuk membedakan kelengkungan partikel bermuatan $+e$ (proton) vs $-e$ (antiproton). Berapa jarak minimum antara $+p$ dan $-p$ setelah melintasi $1\text{ m}$ di medan $0{,}15\text{ T}$ pada $p = 100\text{ GeV}/c$ ($2 \times s$)? <em>Kunci singkat:</em> $s \approx (0{,}3 \times 0{,}15 \times 1^2)/(8 \times 100) \approx 56\,\mu\text{m}$; pemisahan $2s \approx 112\,\mu\text{m}$ ($>11\sigma$!). <em>Latihan:</em> Hitung pemisahan $2s$ pada momentum $p = 1{,}0\text{ TeV}/c$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas penerapan luar angkasa tanpa rincian desain radiator termal ISS.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Muografi (tomografi muon kosmik) untuk gunung berapi dan piramida</em> agar siap dipakai pada analisis <em>Pemeriksaan keamanan kontainer dengan hamburan muon</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Cosmic Rays &amp; Applications</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai magnet superkonduktor berpendingin helium cair berumur pendek untuk misi ruang angkasa dekade panjang.</p>

  </details>

  <details>
  <summary><h3>D. Pemeriksaan keamanan kontainer dengan hamburan muon</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mendeteksi material nuklir ber-$Z$ tinggi (uranium/timbal) tersembunyi di balik kargo.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mendeteksi material nuklir ber-$Z$ tinggi (uranium/timbal) tersembunyi di balik kargo.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pemeriksaan keamanan kontainer dengan hamburan muon</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip tomografi hamburan muon.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan satu lapis detektor saja (hamburan muon wajib mengukur vektor masuk <em>dan</em> vektor keluar!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Muon mengalami sudut hamburan ganda yang jauh lebih besar ketika melewati inti ber-$Z$ tinggi (sebanding $1/\sqrt{X_0}$), memungkinkan deteksi pasif tanpa radiasi buatan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur lintasan masuk muon di atas kontainer; 2. Ukur lintasan keluar di bawah kontainer; 3. Hitung sudut defleksi dan petakan titik kerapatan $Z$ tinggi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Panjang radiasi timbal ($X_0 = 0{,}56\text{ cm}$) jauh lebih pendek dari besi ($1{,}76\text{ cm}$) dan aluminium ($8{,}9\text{ cm}$). Berapa kali lipat sudut hamburan muon ($\propto 1/\sqrt{X_0}$) di balok timbal $10\text{ cm}$ dibanding aluminium $10\text{ cm}$? <em>Kunci singkat:</em> $\sqrt{8{,}9 / 0{,}56} \approx 4{,}0\times$ lebih besar! <em>Latihan:</em> Bandingkan sudut hamburan timbal vs besi pada ketebalan sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip tomografi hamburan muon tanpa algoritma rekonstruksi PoCA.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Detektor jejak luar angkasa (AMS-02 di ISS)</em> utuh, parameter di sini diteruskan ke <em>Pendidikan dan detektor meja mini (<em>Cosmic Watch</em> & <em>Timepix</em>)</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan satu lapis detektor saja (hamburan muon wajib mengukur vektor masuk <em>dan</em> vektor keluar!).</p>

  </details>

  <details>
  <summary><h3>E. Pendidikan dan detektor meja mini (<em>Cosmic Watch</em> & <em>Timepix</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengenali alat edukasi modern untuk memvisualisasikan jejak partikel langsung di ruang kelas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengenali alat edukasi modern untuk memvisualisasikan jejak partikel langsung di ruang kelas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pendidikan dan detektor meja mini (<em>Cosmic Watch</em> & <em>Timepix</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini memfokuskan pemanfaatan edukatif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira seluruh jejak lurus di dalam sensor tipis adalah partikel alfa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sensor piksel CMOS <em>Timepix</em> memungkinkan siswa melihat jejak partikel alfa (bintik bulat besar), beta (garis berkelok), dan muon kosmik (garis lurus panjang) secara waktu nyata di laptop.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan modul USB Timepix; 2. Bedakan morfologi klaster berdasarkan kehilangan energi; 3. Lakukan percobaan perisai kertas/aluminium/timbal.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dari $100$ jejak latar belakang di layar Timepix dalam $10$ menit, jika tercatat $60$ bintik pendek/berkelok (beta/gamma), $30$ garis lurus panjang (muon), dan $10$ bulatan tebal (alfa), berapa laju muon per menit? <em>Kunci singkat:</em> $30 / 10 = 3$ muon/menit. <em>Latihan:</em> Mengapa selembar kertas biasa sudah cukup menghentikan jejak alfa tetapi tidak menghentikan muon?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memfokuskan pemanfaatan edukatif tanpa tutorial konfigurasi perangkat lunak.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pemeriksaan keamanan kontainer dengan hamburan muon</em> dan mendasari keputusan pada <em>Evaluasi terpadu 1: Anggaran resolusi momentum spektrometer magnetik</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 11</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira seluruh jejak lurus di dalam sensor tipis adalah partikel alfa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Studi Kasus Hitungan Terpadu Desain Detektor Jejak</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Hitungan Terpadu Desain Detektor Jejak melalui rangkaian materi: Evaluasi terpadu 1: Anggaran resolusi momentum spektrometer magnetik, Evaluasi terpadu 2: Memilih gas TPC vs piksel silikon untuk eksperimen baru, Evaluasi terpadu 3: Perkiraan jumlah kanal, daya listrik, dan pendinginan, Diagnosa gangguan operasi detektor jejak, Evaluasi keselamatan listrik HV, gas mudah terbakar, dan radiasi.</p>

  <details>
  <summary><h3>A. Evaluasi terpadu 1: Anggaran resolusi momentum spektrometer magnetik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kontribusi gabungan resolusi spasial detektor dan hamburan ganda terhadap $\sigma(p_T)/p_T$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kontribusi gabungan resolusi spasial detektor dan hamburan ganda terhadap $\sigma(p_T)/p_T$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 1: Anggaran resolusi momentum spektrometer magnetik</em>.</li><li>Pendalaman materi mengenai bab 1, 6, dan 10 dalam satu perhitungan desain.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menjumlahkan langsung kedua persentase galat secara linier alih-alih secara kuadrat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Resolusi momentum total adalah penjumlahan kuadrat komponen instrumen ($\propto p_T$) dan komponen hamburan ganda (konstan terhadap $p_T$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung suku intrinsik Glückstern; 2. Hitung suku hamburan ganda; 3. Jumlahkan kuadrat keduanya $\sqrt{(\sigma_{det})^2 + (\sigma_{MS})^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu detektor pada $p_T = 10\text{ GeV}/c$ memiliki suku instrumen $\sigma_{det}/p_T = 0{,}8\%$ dan suku hamburan ganda $\sigma_{MS}/p_T = 0{,}6\%$. Hitung resolusi momentum total! <em>Kunci singkat:</em> $\sqrt{0{,}8^2 + 0{,}6^2} = 1{,}0\%$. <em>Latihan:</em> Berapa resolusi momentum total pada $p_T = 100\text{ GeV}/c$ (suku instrumen naik $10\times$ menjadi $8{,}0\%$, hamburan tetap $0{,}6\%$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 1, 6, dan 10 dalam satu perhitungan desain.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pendidikan dan detektor meja mini (<em>Cosmic Watch</em> & <em>Timepix</em>)</em>, uraian ini membuka jalan menuju <em>Evaluasi terpadu 2: Memilih gas TPC vs piksel silikon untuk eksperimen baru</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Menjumlahkan langsung kedua persentase galat secara linier alih-alih secara kuadrat.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi terpadu 2: Memilih gas TPC vs piksel silikon untuk eksperimen baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan kinerja okupansi, ketebalan material, dan biaya kedua arsitektur.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan kinerja okupansi, ketebalan material, dan biaya kedua arsitektur.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 2: Memilih gas TPC vs piksel silikon untuk eksperimen baru</em>.</li><li>Pendalaman materi mengenai subbab ini melatih pemilihan teknologi berbasis parameter operasional.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih satu teknologi detektor tanpa memeriksa kesesuaian waktu kumpul terhadap laju crossing.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan teknologi detektor selalu menyeimbangkan laju kejadian, resolusi vertex, kebutuhan PID $dE/dx$, dan ketersediaan anggaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi laju crossing dan <em>pile-up</em>; 2. Bandingkan waktu kumpul muatan ($5\text{ ns}$ vs $90\,\mu\text{s}$); 3. Pilih konfigurasi hibrida bila perlu (piksel di dalam, gas/strip di luar).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah eksperimen baru berjalan pada crossing $10\text{ ns}$ ($100\text{ MHz}$) dengan $100$ partikel/crossing, teknologi mana yang wajib ditempatkan pada radius $r = 3\text{ cm}$: TPC gas atau piksel silikon/LGAD? <em>Kunci singkat:</em> Piksel silikon (dan LGAD untuk waktu) karena waktu kumpulnya $\sim 2\text{–}5\text{ ns}$, sementara TPC gas akan penuh bertumpuk ribuan event! <em>Latihan:</em> Berapa jumlah crossing yang bertumpuk di TPC berwaktu drift $50\,\mu\text{s}$ pada laju $100\text{ MHz}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini melatih pemilihan teknologi berbasis parameter operasional.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Evaluasi terpadu 1: Anggaran resolusi momentum spektrometer magnetik</em> dengan penerapan di <em>Evaluasi terpadu 3: Perkiraan jumlah kanal, daya listrik, dan pendinginan</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih satu teknologi detektor tanpa memeriksa kesesuaian waktu kumpul terhadap laju crossing.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi terpadu 3: Perkiraan jumlah kanal, daya listrik, dan pendinginan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung skala sistem elektronik untuk satu silinder tracker piksel HL-LHC.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung skala sistem elektronik untuk satu silinder tracker piksel HL-LHC.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 3: Perkiraan jumlah kanal, daya listrik, dan pendinginan</em>.</li><li>Pendalaman materi mengenai bab 8, 9, dan 14 dalam estimasi daya praktis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung anggaran pendingin hanya dari panas cip awal tanpa memperhitungkan arus bocor radiasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Menaikkan kerapatan piksel meningkatkan resolusi tetapi sekaligus melipatgandakan daya panas cip pembacaan di dalam volume tertutup.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung total piksel dari luas dibagi ukuran piksel; 2. Hitung daya cip ($P = A \times P_{dens}$); 3. Tambahkan daya arus bocor sensor pasca-radiasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu lapisan piksel seluas $A = 0{,}5\text{ m}^2$ ($5.000\text{ cm}^2$) memiliki densitas daya cip pembacaan $0{,}5\text{ W/cm}^2$ ditambah daya arus bocor sensor total $50\text{ W}$. Hitung total panas yang wajib dibuang sistem pendingin $\text{CO}_2$! <em>Kunci singkat:</em> Cip: $2.500\text{ W}$; sensor: $50\text{ W}$; total $= 2.550\text{ W}$ ($2{,}55\text{ kW}$). <em>Latihan:</em> Berapa persen kenaikan daya bila densitas daya cip naik menjadi $0{,}7\text{ W/cm}^2$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 8, 9, dan 14 dalam estimasi daya praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Evaluasi terpadu 2: Memilih gas TPC vs piksel silikon untuk eksperimen baru</em> agar siap dipakai pada analisis <em>Diagnosa gangguan operasi detektor jejak</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung anggaran pendingin hanya dari panas cip awal tanpa memperhitungkan arus bocor radiasi.</p>

  </details>

  <details>
  <summary><h3>D. Diagnosa gangguan operasi detektor jejak</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan tanda kerusakan arus bocor, salah kalibrasi ambang, dan pergeseran alignment.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda kerusakan arus bocor, salah kalibrasi ambang, dan pergeseran alignment.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Diagnosa gangguan operasi detektor jejak</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada logika pemantauan kualitas data (<em>DQM</em>).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membiarkan <em>hot pixel</em> aktif sehingga memicu false trigger dan mengacaukan algoritma clustering.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lonjakan arus bocor mendadak menandakan pendingin gagal atau kenaikan radiasi; <em>dead zone</em> di satu sektor menandakan trip catu daya HV/LV; puncak massa $Z$ melebar menandakan alignment/kalibrasi medan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa peta hit 2D (<em>hit map</em>) untuk mencari area mati atau <em>hot pixels</em>; 2. Pantau log arus HV/suhu; 3. Evaluasi distribusi residu dan $\chi^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Di peta hit sebuah modul piksel, satu piksel tunggal menyala pada $80\%$ dari seluruh event sementara piksel tetangganya hanya $0{,}05\%$. Apa diagnosa dan langkah segera? <em>Kunci singkat:</em> <em>Hot pixel</em> (piksel bising/rusak); segera <em>mask</em> (matikan) piksel tersebut agar tidak membanjiri bandwidth data! <em>Latihan:</em> Gejala apa pada peta hit bila satu cip pembacaan mengalami kehilangan catu daya LV?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada logika pemantauan kualitas data (<em>DQM</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi terpadu 3: Perkiraan jumlah kanal, daya listrik, dan pendinginan</em> utuh, parameter di sini diteruskan ke <em>Evaluasi keselamatan listrik HV, gas mudah terbakar, dan radiasi</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators</p>

  <h4>Kesalahan umum</h4>
  <p>Membiarkan <em>hot pixel</em> aktif sehingga memicu false trigger dan mengacaukan algoritma clustering.</p>

  </details>

  <details>
  <summary><h3>E. Evaluasi keselamatan listrik HV, gas mudah terbakar, dan radiasi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menerapkan protokol kerja aman di ruang eksperimen detektor gas dan semikonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan protokol kerja aman di ruang eksperimen detektor gas dan semikonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi keselamatan listrik HV, gas mudah terbakar, dan radiasi</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kesadaran keselamatan laboratorium dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasang sensor gas argon berat di langit-langit ruangan (argon lebih berat dari udara sehingga menggenang di bawah!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Bahaya utama di area detektor mencakup tegangan tinggi ribuan volt (kamar gas & sensor teriradiasi), kebocoran gas campuran mudah terbakar (metana/isobutana) atau asfiksia (argon/nitrogen), serta debu berilium.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pasang interlock batas arus cepat (<em>current limit</em>) pada catu daya HV; 2. Gunakan sensor kebocoran gas dan ventilasi aktif; 3. Patuhi prosedur <em>Lock-Out Tag-Out</em> sebelum perawatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah ruang detektor bervolume $50\text{ m}^3$ diisi argon dengan laju kebocoran $100\text{ L/menit}$, berapa menit waktu untuk mengeluarkan $5\text{ m}^3$ gas ($10\%$ volume ruangan)? <em>Kunci singkat:</em> $5.000 / 100 = 50$ menit (cukup menurunkan kadar oksigen ke zona bahaya jika tanpa ventilasi!). <em>Latihan:</em> Mengapa sensor kekurangan oksigen selalu dipasang dekat <em>lantai</em> untuk gas argon?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kesadaran keselamatan laboratorium dasar.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Diagnosa gangguan operasi detektor jejak</em> dan mendasari keputusan pada <em>Integrasi penuh Buku 01, 02, dan 03 dalam satu rantai eksperimen</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 20 (Safety)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasang sensor gas argon berat di langit-langit ruangan (argon lebih berat dari udara sehingga menggenang di bawah!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Lembar Rumus Cepat, dan Penuntasan Seri Buku 01–03</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sintesis, Lembar Rumus Cepat, dan Penuntasan Seri Buku 01–03 melalui rangkaian materi: Integrasi penuh Buku 01, 02, dan 03 dalam satu rantai eksperimen, Penutup Buku 03 dan prospek detektor masa depan, Lampiran lembar rumus cepat detektor jejak, Perbandingan cepat seluruh teknologi detektor jejak, Glosarium istilah inti detektor partikel, Daftar periksa akhir validasi desain tracker baru.</p>

  <details>
  <summary><h3>A. Integrasi penuh Buku 01, 02, dan 03 dalam satu rantai eksperimen</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merangkum alur lengkap dari sumber ion, cincin collider, hingga rekonstruksi jejak akhir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum alur lengkap dari sumber ion, cincin collider, hingga rekonstruksi jejak akhir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Integrasi penuh Buku 01, 02, dan 03 dalam satu rantai eksperimen</em>.</li><li>Pendalaman materi mengenai subbab ini menyintesis keterkaitan Buku 01–03.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mempelajari detektor jejak tanpa memahami sifat berkas dan latar belakang radiasi dari collider.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketiga buku pertama cabang Akselerator dan Detektor Partikel membentuk satu ekosistem utuh: Buku 01 mempercepat, Buku 02 menabrakkan pada energi tertinggi, dan Buku 03 melacak jejak hasil tabrakan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan rigiditas $B\rho$ ke kelengkungan jejak magnetik; 2. Kaitkan <em>pile-up</em> $\mu$ ke okupansi dan LGAD; 3. Verifikasi konsistensi seluruh satuan fisika partikel.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Proton bertabrakan pada $\sqrt{s} = 13{,}6\text{ TeV}$ ($B = 8{,}3\text{ T}$, Buku 02) di tengah detektor solenoid $B = 3{,}8\text{ T}$ (Buku 03) yang menghasilkan partikel bermuatan $p_T = 38\text{ GeV}/c$. Hitung radius lengkung jejaknya di detektor ($R = p_T/(0{,}3 B)$)! <em>Kunci singkat:</em> $R = 38 / (0{,}3 \times 3{,}8) \approx 33{,}3\text{ m}$. <em>Latihan:</em> Hitung <em>sagitta</em> partikel tersebut pada panjang pelacak $L = 1{,}0\text{ m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis keterkaitan Buku 01–03 tanpa mengulang seluruh materi secara rinci.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Evaluasi keselamatan listrik HV, gas mudah terbakar, dan radiasi</em>, uraian ini membuka jalan menuju <em>Penutup Buku 03 dan prospek detektor masa depan</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators &amp; Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Mempelajari detektor jejak tanpa memahami sifat berkas dan latar belakang radiasi dari collider.</p>

  </details>

  <details>
  <summary><h3>B. Penutup Buku 03 dan prospek detektor masa depan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merangkum tren riset detektor masa depan (4D tracking, MAPS tahan radiasi, rekonstruksi AI waktu nyata).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merangkum tren riset detektor masa depan (4D tracking, MAPS tahan radiasi, rekonstruksi AI waktu nyata).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penutup Buku 03 dan prospek detektor masa depan</em>.</li><li>Pendalaman materi mengenai seluruh cakupan Buku 03 (<em>Detektor Jejak</em>).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira pencapaian resolusi waktu pikodetik meniadakan perlunya resolusi spasial mikrometer.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Generasi collider berikutnya (FCC, ILC, Muon Collider) menuntut sensor yang lebih tipis, lebih cepat (puluhan pikodetik), jauh lebih tahan radiasi, dan cerdas dalam menyaring data di tingkat cip.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pahami batas resolusi fisik <em>material budget</em> dan derau; 2. Ikuti kemajuan Depleted-MAPS dan LGAD; 3. Lanjutkan ke studi kalorimeter dan spektrometer muon pada buku berikutnya.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila sensor masa depan berhasil menurunkan resolusi waktu dari $30\text{ ps}$ menjadi $10\text{ ps}$, berapa milimeter jarak tempuh cahaya dalam satu selang resolusi tersebut ($c \Delta t$)? <em>Kunci singkat:</em> $3\times 10^8 \times 10^{-11} = 3{,}0\text{ mm}$! <em>Latihan:</em> Hitung signifikansi pemisahan dua tabrakan yang berjarak waktu $50\text{ ps}$ pada sensor $10\text{ ps}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 03 (<em>Detektor Jejak</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Integrasi penuh Buku 01, 02, dan 03 dalam satu rantai eksperimen</em> dengan penerapan di <em>Lampiran lembar rumus cepat detektor jejak</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators &amp; Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pencapaian resolusi waktu pikodetik meniadakan perlunya resolusi spasial mikrometer.</p>

  </details>

  <details>
  <summary><h3>C. Lampiran lembar rumus cepat detektor jejak</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan satu halaman acuan seluruh rumus inti Buku 03.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan satu halaman acuan seluruh rumus inti Buku 03.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Lampiran lembar rumus cepat detektor jejak</em>.</li><li>Pendalaman materi mengenai lampiran ini berisi rujukan ringkas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan faktor $\sqrt{12}$ saat menghitung resolusi analog interpolasi muatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lampiran merangkum $N = \Delta E/W$, $s = 0{,}3 B L^2 / (8 p_T)$, $\theta_0 = (13{,}6/\beta cp)\sqrt{x/X_0}$, $\sigma_{bin} = p/\sqrt{12}$, $\sigma_T = D_T\sqrt{z}$, $\Delta I = \alpha\Phi V$, dan $\cos\theta_c = 1/(n\beta)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satuan sebelum substitusi; 2. Gunakan untuk verifikasi cepat perhitungan soal; 3. Rujuk Knoll (2010), Leo (1994), dan PDG (2024) untuk tabel lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi cepat tiga angka kunci: $W$-value silikon, resolusi biner pitch $120\,\mu\text{m}$, dan waktu drift $2\text{ cm}$ pada $v_d = 5\text{ cm/}\mu\text{s}$! <em>Kunci singkat:</em> $3{,}6\text{ eV}$; $120/\sqrt{12} \approx 34{,}6\,\mu\text{m}$; $0{,}40\,\mu\text{s}$. <em>Latihan:</em> Hitung jumlah pasangan muatan untuk $72\text{ keV}$ di silikon.</p>

  <h4>Batas Cakupan</h4>
  <p>Lampiran ini berisi rujukan ringkas tanpa menurunkan bukti baru.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Penutup Buku 03 dan prospek detektor masa depan</em> agar siap dipakai pada analisis <em>Perbandingan cepat seluruh teknologi detektor jejak</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators &amp; Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $\sqrt{12}$ saat menghitung resolusi analog interpolasi muatan.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan cepat seluruh teknologi detektor jejak</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyajikan panduan pemilihan ringkas antara gas, strip, piksel hibrida, MAPS, dan LGAD.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyajikan panduan pemilihan ringkas antara gas, strip, piksel hibrida, MAPS, dan LGAD.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbandingan cepat seluruh teknologi detektor jejak</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan matriks ringkas perbandingan teknologi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai satu parameter resolusi spasial sebagai satu-satunya alasan pemilihan detektor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ringkasan membandingkan resolusi spasial, resolusi waktu, <em>material budget</em> ($x/X_0$), ketahanan radiasi, dan biaya per meter persegi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan kendala eksperimen paling ketat (radiasi, kecepatan, atau material); 2. Cocokkan dengan teknologi paling seimbang; 3. Gunakan kombinasi berlapis bila perlu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk eksperimen fisika ion berat ber-laju rendah ($\text{kHz}$) yang sangat menuntut identitas partikel $dE/dx$ dan <em>material budget</em> ultra-tipis, pasangan teknologi mana yang paling cocok? <em>Kunci singkat:</em> MAPS di lapisan dalam + TPC gas besar di lapisan luar (seperti ALICE!). <em>Latihan:</em> Pasangan mana yang ideal untuk collider $pp$ berlaju $40\text{ MHz}$ dan <em>pile-up</em> $200$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan matriks ringkas perbandingan teknologi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Lampiran lembar rumus cepat detektor jejak</em> utuh, parameter di sini diteruskan ke <em>Glosarium istilah inti detektor partikel</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators &amp; Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai satu parameter resolusi spasial sebagai satu-satunya alasan pemilihan detektor.</p>

  </details>

  <details>
  <summary><h3>E. Glosarium istilah inti detektor partikel</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyeragamkan definisi teknis (MIP, MPV, ENC, IBF, NIEL, TID, SEU, TMR, SAGITTA, PV/SV).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyeragamkan definisi teknis (MIP, MPV, ENC, IBF, NIEL, TID, SEU, TMR, SAGITTA, PV/SV).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Glosarium istilah inti detektor partikel</em>.</li><li>Pendalaman materi mengenai glosarium ini memuat definisi praktis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan satuan $\text{MeV/cm}$ dengan $\text{MeV}\cdot\text{cm}^2/\text{g}$ tanpa membagi densitas material.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium membedakan besaran fisika energi ($W$-value, $X_0$, $dE/dx$), derau elektronik (ENC, SNR), dan metrik rekonstruksi (efisiensi, fake rate, pull).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan istilah konsisten di seluruh naskah; 2. Bedakan efisiensi deteksi dari kemurnian seleksi; 3. Gunakan satuan baku SI/PDG.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah detektor memiliki $dE/dx$ di silikon sebesar $3{,}88\text{ MeV/cm}$ dan densitas $\rho = 2{,}33\text{ g/cm}^3$, hitung daya henti massa dalam satuan $\text{MeV}\cdot\text{cm}^2/\text{g}$! <em>Kunci singkat:</em> $3{,}88 / 2{,}33 \approx 1{,}67\text{ MeV}\cdot\text{cm}^2/\text{g}$ (nilai klasik MIP!). <em>Latihan:</em> Cek satuan yang dihasilkan apabila energi dibagi tebal $\text{g/cm}^2$.</p>

  <h4>Batas Cakupan</h4>
  <p>Glosarium ini memuat definisi praktis tanpa sejarah penemuan istilah.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbandingan cepat seluruh teknologi detektor jejak</em> dan mendasari keputusan pada <em>Daftar periksa akhir validasi desain tracker baru</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators &amp; Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan satuan $\text{MeV/cm}$ dengan $\text{MeV}\cdot\text{cm}^2/\text{g}$ tanpa membagi densitas material.</p>

  </details>

  <details>
  <summary><h3>F. Daftar periksa akhir validasi desain tracker baru</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan daftar cek kesiapan sebelum tahap fabrikasi prototipe modul.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan daftar cek kesiapan sebelum tahap fabrikasi prototipe modul.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Daftar periksa akhir validasi desain tracker baru</em>.</li><li>Pendalaman materi mengenai keseluruhan buku dengan standar verifikasi praktis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyetujui desain prototipe akhir hanya berdasarkan data uji sensor baru tanpa simulasi radiasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daftar periksa meliputi: verifikasi <em>material budget</em>, anggaran SNR pasca-iradiasi, tegangan $V_{fd}$ maksimum, kapasitas pendinginan $\text{CO}_2$, laju bandwidth serat optik, dan toleransi alignment.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cek seluruh parameter pada kondisi <em>end-of-life</em> (bukan awal saja!); 2. Validasi di <em>test beam</em>; 3. Dokumentasikan margin keselamatan listrik dan radiasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika suatu desain tracker baru lulus uji SNR $20$ (awal) dan $12$ (akhir masa pakai, $>10$), <em>dead time</em> $0{,}8\%$ ($<2\%$), dan galat alignment $4\,\mu\text{m}$ ($<5\,\mu\text{m}$), berapa persen kriteria utama terverifikasi? <em>Kunci singkat:</em> $3/3$ ($100\%$ kriteria utama terpenuhi!). <em>Latihan:</em> Mengapa pengujian selalu wajib dievaluasi pada kondisi <em>end-of-life</em> pasca-radiasi?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menutup keseluruhan buku dengan standar verifikasi praktis.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Glosarium istilah inti detektor partikel</em> ke sintesis akhir. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Particle Detectors at Accelerators &amp; Summary Tables</p>

  <h4>Kesalahan umum</h4>
  <p>Menyetujui desain prototipe akhir hanya berdasarkan data uji sensor baru tanpa simulasi radiasi.</p>

  </details>

</details>

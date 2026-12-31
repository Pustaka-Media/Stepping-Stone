<h1>Siklotron dan Akselerator Sederhana: Prinsip Percepatan</h1>

<h2>Daftar Bab Buku 01</h2>

<p><strong>Batas Cakupan:</strong> Prinsip gaya Lorentz, kinematika relativistik, rigiditas magnetik, akselerator elektrostatik (Cockcroft-Walton, Van de Graaff, Tandem), siklotron klasik, sinkrosiklotron, siklotron isokron AVF, linac resonansi RF, RFQ, sumber ion, optika FODO dasar, vakum dan pendinginan, diagnostik berkas, interaksi target, keselamatan radiasi, dan studi kasus perancangan.</p>

<p><strong>Rujukan Utama:</strong> Wiedemann (2015), Knoll (2010), Leo (1994), dan PDG (2024).</p>

<details>
<summary><h2>Bab 1: Peta Besar Akselerator Partikel dan Gaya Lorentz</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Peta Besar Akselerator Partikel dan Gaya Lorentz melalui rangkaian materi: Peran medan listrik dan magnet dalam mempercepat serta membelokkan partikel, Satuan energi elektronvolt (eV, keV, MeV, GeV) dan konversi SI, Kinematika relativistik: faktor Lorentz $\gamma$ dan kecepatan $\beta$, Rigiditas magnetik $B\rho = p/q$ sebagai ukuran kelengkungan berkas, Klasifikasi akselerator: elektrostatik, siklotron, linac, dan sinkrotron.</p>

  <details>
  <summary><h3>A. Peran medan listrik dan magnet dalam mempercepat serta membelokkan partikel</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan fungsi gaya listrik (menambah energi) dari gaya magnet (mengubah arah lintasan).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan fungsi gaya listrik (menambah energi) dari gaya magnet (mengubah arah lintasan).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peran medan listrik dan magnet dalam mempercepat serta membelokkan partikel</em>.</li><li>Pendalaman materi mengenai prinsip dasar gaya Lorentz.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira medan magnet statik mampu menambah energi kinetik partikel bermuatan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gaya Lorentz $\vec{F} = q(\vec{E} + \vec{v}\times\vec{B})$ memisahkan kerja percepatan ($q\vec{E}\cdot d\vec{r}$) dari gaya sentripetal magnetik yang selalu tegak lurus kecepatan sehingga tidak melakukan kerja.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi komponen sejajar kecepatan ($\vec{E}$); 2. Evaluasi komponen tegak lurus ($\vec{v}\times\vec{B}$); 3. Hubungkan energi kinetik akhir dengan tegangan percepatan total.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah proton ($q = 1{,}6\times 10^{-19}\text{ C}$) dipercepat melalui beda potensial $V = 2{,}0\text{ MV}$. Hitung energi kinetik yang diperoleh dalam satuan $\text{MeV}$ dan joule! <em>Kunci singkat:</em> $2{,}0\text{ MeV}$ atau $3{,}2\times 10^{-13}\text{ J}$. <em>Latihan:</em> Berapa kerja yang dilakukan medan magnet seragam $B = 1{,}5\text{ T}$ pada proton yang bergerak melingkar penuh?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip dasar gaya Lorentz tanpa menurunkan dinamika Hamiltonian relativistik.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab pembuka ini menyiapkan landasan langsung menuju <em>Satuan energi elektronvolt (eV, keV, MeV, GeV) dan konversi SI</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–2 (Particle Dynamics)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira medan magnet statik mampu menambah energi kinetik partikel bermuatan.</p>

  </details>

  <details>
  <summary><h3>B. Satuan energi elektronvolt (eV, keV, MeV, GeV) dan konversi SI</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi besaran energi, momentum ($\text{MeV}/c$), dan massa ($\text{MeV}/c^2$) secara fasih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi besaran energi, momentum ($\text{MeV}/c$), dan massa ($\text{MeV}/c^2$) secara fasih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Satuan energi elektronvolt (eV, keV, MeV, GeV) dan konversi SI</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konversi satuan dasar fisika akselerator.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan energi kinetik $K$ dengan energi total $E$ saat menghitung momentum relativistik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu elektronvolt adalah energi yang diperoleh muatan elementer $e$ melintasi tegangan $1\text{ V}$: $1\text{ eV} = 1{,}602\times 10^{-19}\text{ J}$; massa diam proton $m_p c^2 \approx 938{,}3\text{ MeV}$, elektron $0{,}511\text{ MeV}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jenis partikel dan energi kinetik $K$; 2. Hitung energi total $E = K + mc^2$; 3. Gunakan $pc = \sqrt{E^2 - (mc^2)^2}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah proton memiliki energi kinetik $K = 200\text{ MeV}$ ($mc^2 \approx 938\text{ MeV}$). Hitung energi total $E$ dan momentum $pc$! <em>Kunci singkat:</em> $E = 1.138\text{ MeV}$; $pc = \sqrt{1138^2 - 938^2} \approx 644\text{ MeV}$. <em>Latihan:</em> Hitung energi total dan $pc$ untuk elektron berenergi kinetik $K = 10\text{ MeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konversi satuan dasar fisika akselerator tanpa membahas sistem satuan natural $\hbar=c=1$ penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peran medan listrik dan magnet dalam mempercepat serta membelokkan partikel</em> dengan penerapan di <em>Kinematika relativistik: faktor Lorentz $\gamma$ dan kecepatan $\beta$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–2 (Particle Dynamics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan energi kinetik $K$ dengan energi total $E$ saat menghitung momentum relativistik.</p>

  </details>

  <details>
  <summary><h3>C. Kinematika relativistik: faktor Lorentz $\gamma$ dan kecepatan $\beta$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung $\gamma$ dan $\beta = v/c$ bagi berkas proton dan elektron pada energi akselerator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung $\gamma$ dan $\beta = v/c$ bagi berkas proton dan elektron pada energi akselerator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kinematika relativistik: faktor Lorentz $\gamma$ dan kecepatan $\beta$</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan kinematika satu partikel.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai rumus kecepatan klasik $v = \sqrt{2K/m}$ untuk elektron berenergi $\text{MeV}$ sehingga melampaui kecepatan cahaya $c$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faktor Lorentz didefinisikan $\gamma = E/(mc^2) = 1/\sqrt{1-\beta^2}$, sehingga $\beta = \sqrt{1 - 1/\gamma^2}$ dan momentum $p = \gamma m \beta c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\gamma = 1 + K/(mc^2)$; 2. Evaluasi $\beta = \sqrt{1 - 1/\gamma^2}$; 3. Tentukan apakah berkas berada di rezim klasik ($\gamma \approx 1$) atau ultra-relativistik ($\gamma \gg 1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan faktor $\gamma$ dan kecepatan $\beta$ untuk proton dan elektron yang sama-sama memiliki energi kinetik $K = 10\text{ MeV}$! <em>Kunci singkat:</em> Proton: $\gamma = 1 + 10/938 \approx 1{,}011$, $\beta \approx 0{,}145$; elektron: $\gamma = 1 + 10/0{,}511 \approx 20{,}6$, $\beta \approx 0{,}9988$. <em>Latihan:</em> Hitung $\gamma$ untuk proton berenergi kinetik $K = 1\text{ GeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan kinematika satu partikel tanpa membahas transformasi energi pusat massa collider (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Satuan energi elektronvolt (eV, keV, MeV, GeV) dan konversi SI</em> agar siap dipakai pada analisis <em>Rigiditas magnetik $B\rho = p/q$ sebagai ukuran kelengkungan berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–2 (Particle Dynamics)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai rumus kecepatan klasik $v = \sqrt{2K/m}$ untuk elektron berenergi $\text{MeV}$ sehingga melampaui kecepatan cahaya $c$.</p>

  </details>

  <details>
  <summary><h3>D. Rigiditas magnetik $B\rho = p/q$ sebagai ukuran kelengkungan berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menentukan kekuatan medan magnet yang diperlukan untuk membelokkan berkas pada radius tertentu.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan kekuatan medan magnet yang diperlukan untuk membelokkan berkas pada radius tertentu.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Rigiditas magnetik $B\rho = p/q$ sebagai ukuran kelengkungan berkas</em>.</li><li>Pendalaman materi mengenai pembelokan seragam ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa faktor muatan $Z$ ketika menghitung rigiditas ion berat bermuatan ganda ($Z > 1$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rigiditas magnetik menghubungkan momentum partikel dengan radius lengkung $\rho$ di medan magnet seragam $B$: $B\rho = p/q \approx \frac{pc\,(\text{GeV})}{0{,}3\,Z}\,[\text{T}\cdot\text{m}]$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung momentum $pc$ dalam $\text{GeV}$; 2. Bagi dengan $0{,}3\,Z$ untuk mendapat $B\rho$ ($\text{T}\cdot\text{m}$); 3. Pilih kombinasi $B$ dan $\rho$ sesuai desain magnet.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa rigiditas magnetik $B\rho$ untuk proton ($Z=1$) bermomentum $pc = 0{,}60\text{ GeV}$, dan berapa radius lengkungnya di medan $B = 1{,}0\text{ T}$? <em>Kunci singkat:</em> $B\rho = 0{,}60 / 0{,}3 = 2{,}0\text{ T}\cdot\text{m}$, sehingga $\rho = 2{,}0\text{ m}$. <em>Latihan:</em> Hitung radius lengkung $\rho$ jika medan magnet ditingkatkan menjadi $B = 1{,}6\text{ T}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pembelokan seragam ideal tanpa membahas dispersi kromatik atau magnet multipol.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Kinematika relativistik: faktor Lorentz $\gamma$ dan kecepatan $\beta$</em> utuh, parameter di sini diteruskan ke <em>Klasifikasi akselerator: elektrostatik, siklotron, linac, dan sinkrotron</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–2 (Particle Dynamics)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa faktor muatan $Z$ ketika menghitung rigiditas ion berat bermuatan ganda ($Z > 1$).</p>

  </details>

  <details>
  <summary><h3>E. Klasifikasi akselerator: elektrostatik, siklotron, linac, dan sinkrotron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan rentang energi dan keunggulan tiap kelas mesin pemercepat partikel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan rentang energi dan keunggulan tiap kelas mesin pemercepat partikel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Klasifikasi akselerator: elektrostatik, siklotron, linac, dan sinkrotron</em>.</li><li>Pendalaman materi mengenai klasifikasi pengantar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengusulkan siklotron klasik non-relativistik untuk mempercepat elektron hingga ratusan $\text{MeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akselerator elektrostatik (Van de Graaff, Tandem) dibatasi tegangan tembus ($\sim 25\text{ MV}$); siklotron mencapai puluhan hingga ratusan $\text{MeV}$ secara kontinu; linac menghindari radiasi sinkrotron; sinkrotron (Buku 02) mencapai $\text{GeV–TeV}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi jenis partikel (elektron vs proton/ion); 2. Cocokkan target energi dan arus berkas; 3. Evaluasi batasan ruang, biaya, dan aplikasi (medis/industri/riset).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk memproduksi isotop medis $^{18}\text{F}$ (membutuhkan berkas proton $11\text{–}18\text{ MeV}$ berarus tinggi dan ukuran kompak di rumah sakit), kelas akselerator mana yang paling tepat? <em>Kunci singkat:</em> Siklotron kompak (mis. energi $18\text{ MeV}$, diameter magnet $\sim 1{,}5\text{ m}$). <em>Latihan:</em> Sebutkan satu alasan mengapa akselerator Van de Graaff tunggal sulit mencapai energi proton $100\text{ MeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memetakan klasifikasi pengantar tanpa mengulas fisika sinkrotron energi tinggi (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Rigiditas magnetik $B\rho = p/q$ sebagai ukuran kelengkungan berkas</em> dan mendasari keputusan pada <em>Prinsip tegangan tinggi DC dan batas tembus dielektrik udara/gas $\text{SF}_6$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–2 (Particle Dynamics)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengusulkan siklotron klasik non-relativistik untuk mempercepat elektron hingga ratusan $\text{MeV}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 2: Akselerator Elektrostatik (Cockcroft-Walton & Van de Graaff)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Akselerator Elektrostatik (Cockcroft-Walton & Van de Graaff) melalui rangkaian materi: Prinsip tegangan tinggi DC dan batas tembus dielektrik udara/gas $\text{SF}_6$, Pengganda tegangan Cockcroft-Walton dan riak tegangan (ripple), Generator Van de Graaff dan sistem pengangkutan muatan Pelletron, Akselerator Tandem: percepatan dua tahap dengan stripper muatan, Aplikasi akselerator elektrostatik: AMS, RBS, dan terapi berkas ion.</p>

  <details>
  <summary><h3>A. Prinsip tegangan tinggi DC dan batas tembus dielektrik udara/gas $\text{SF}_6$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung batas medan listrik tembus dan perlunya gas isolasi bertekanan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung batas medan listrik tembus dan perlunya gas isolasi bertekanan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Prinsip tegangan tinggi DC dan batas tembus dielektrik udara/gas $\text{SF}_6$</em>.</li><li>Pendalaman materi mengenai elektrostatika terminal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merancang ujung terminal runcing pada tegangan $\text{MV}$ sehingga memperparah intensitas medan lokal dan memicu lucutan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Udara kering mengalami tembus listrik sekitar $E_b \approx 3\text{ MV/m}$, sedangkan gas isolasi $\text{SF}_6$ bertekanan tinggi menaikkan batas tembus hingga $\sim 15\text{–}25\text{ MV/m}$ sehingga memperkecil ukuran tangki akselerator.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi medan permukaan elektroda bola $E = V/R$; 2. Pastikan $E < E_b$ dengan margin keamanan; 3. Gunakan gas $\text{SF}_6$ atau vakum bersih untuk mencegah lucutan korona.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah terminal bola Van de Graaff memiliki radius $R = 0{,}5\text{ m}$ di udara terbuka ($E_b \approx 3\text{ MV/m}$). Berapa tegangan maksimum teoritis sebelum terjadi loncatan bunga api? <em>Kunci singkat:</em> $V_{max} = E_b R = 3 \times 0{,}5 = 1{,}5\text{ MV}$. <em>Latihan:</em> Hitung tegangan maksimum jika terminal ditempatkan dalam tangki gas $\text{SF}_6$ ($E_b = 15\text{ MV/m}$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas elektrostatika terminal tanpa mengulas desain mekanis sabuk/rantai pengangkut muatan.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Klasifikasi akselerator: elektrostatik, siklotron, linac, dan sinkrotron</em>, uraian ini membuka jalan menuju <em>Pengganda tegangan Cockcroft-Walton dan riak tegangan (ripple)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Introduction &amp; Electrostatic)</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang ujung terminal runcing pada tegangan $\text{MV}$ sehingga memperparah intensitas medan lokal dan memicu lucutan.</p>

  </details>

  <details>
  <summary><h3>B. Pengganda tegangan Cockcroft-Walton dan riak tegangan (ripple)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung tegangan keluaran dan penurunan beban pada rangkaian dioda-kapasitor berjenjang.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tegangan keluaran dan penurunan beban pada rangkaian dioda-kapasitor berjenjang.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengganda tegangan Cockcroft-Walton dan riak tegangan (ripple)</em>.</li><li>Pendalaman materi mengenai prinsip pengali tegangan DC.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menaikkan jumlah tingkat $N$ secara berlebihan tanpa memperhitungkan penurunan tegangan yang tumbuh sebanding $N^3$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian Cockcroft-Walton $N$ tingkat melipatgandakan tegangan puncak AC $V_p$ menjadi mendekati $2 N V_p$, namun berbeban arus $I$ menimbulkan penurunan tegangan $\Delta V \approx \frac{I}{f C}\left(\frac{2}{3}N^3 + \frac{1}{2}N^2\right)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan tegangan puncak $V_p$ dan jumlah tingkat $N$; 2. Hitung tegangan tanpa beban $2NV_p$; 3. Evaluasi penurunan $\Delta V$ pada frekuensi $f$ dan kapasitansi $C$ target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah penyearah Cockcroft-Walton memiliki $N = 5$ tingkat dengan tegangan puncak AC $V_p = 100\text{ kV}$. Hitung tegangan DC ideal tanpa beban! <em>Kunci singkat:</em> $V_{ideal} = 2 \times 5 \times 100 = 1.000\text{ kV}$ ($1{,}0\text{ MV}$). <em>Latihan:</em> Mengapa menaikkan frekuensi catu daya $f$ dari $50\text{ Hz}$ menjadi $10\text{ kHz}$ sangat menekan riak tegangan?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan prinsip pengali tegangan DC tanpa merancang isolasi transformator.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Prinsip tegangan tinggi DC dan batas tembus dielektrik udara/gas $\text{SF}_6$</em> dengan penerapan di <em>Generator Van de Graaff dan sistem pengangkutan muatan Pelletron</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Introduction &amp; Electrostatic)</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan jumlah tingkat $N$ secara berlebihan tanpa memperhitungkan penurunan tegangan yang tumbuh sebanding $N^3$.</p>

  </details>

  <details>
  <summary><h3>C. Generator Van de Graaff dan sistem pengangkutan muatan Pelletron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung arus pengisian maksimum dari sabuk/rantai bermuatan menuju terminal tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung arus pengisian maksimum dari sabuk/rantai bermuatan menuju terminal tegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Generator Van de Graaff dan sistem pengangkutan muatan Pelletron</em>.</li><li>Pendalaman materi mengenai pemuatan mekanis Van de Graaff.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira arus berkas keluaran akselerator bisa melebihi arus angkut mekanis sabuknya.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Generator Van de Graaff mengangkut muatan mekanis sebesar $I = \sigma w v$ (kerapatan muatan permukaan $\times$ lebar sabuk $\times$ kecepatan sabuk) melawan arus bocor dan arus berkas.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung arus angkut $I = \sigma w v$; 2. Tentukan laju kenaikan tegangan $dV/dt = (I - I_{bocor})/C$; 3. Bandingkan kestabilan sabuk karet vs rantai logam Pelletron.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sabuk Van de Graaff berlebar $w = 0{,}30\text{ m}$ bergerak pada kecepatan $v = 20\text{ m/s}$ dengan kerapatan muatan $\sigma = 2\times 10^{-5}\text{ C/m}^2$. Hitung arus pengisian maksimum $I$! <em>Kunci singkat:</em> $I = 2\times 10^{-5} \times 0{,}30 \times 20 = 120\,\mu\text{A}$. <em>Latihan:</em> Berapa laju kenaikan tegangan $dV/dt$ bila kapasitansi terminal $C = 100\text{ pF}$ tanpa kebocoran?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemuatan mekanis Van de Graaff tanpa mengulas kendali <em>corona stabilizer</em> digital.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pengganda tegangan Cockcroft-Walton dan riak tegangan (ripple)</em> agar siap dipakai pada analisis <em>Akselerator Tandem: percepatan dua tahap dengan stripper muatan</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Introduction &amp; Electrostatic)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira arus berkas keluaran akselerator bisa melebihi arus angkut mekanis sabuknya.</p>

  </details>

  <details>
  <summary><h3>D. Akselerator Tandem: percepatan dua tahap dengan stripper muatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung energi akhir ion negatif yang berubah menjadi ion positif di tengah terminal tegangan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi akhir ion negatif yang berubah menjadi ion positif di tengah terminal tegangan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Akselerator Tandem: percepatan dua tahap dengan stripper muatan</em>.</li><li>Pendalaman materi mengenai kinematika Tandem.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung energi Tandem sebagai $Z \cdot eV$ saja dan melupakan percepatan tahap pertama ($+1 \cdot eV$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada akselerator Tandem bertegangan $+V$, ion negatif ($q = -e$) dipercepat menuju terminal $+V$ (energi $eV$), lalu elektronnya dilucuti di <em>stripper</em> menjadi ion positif ($q = +Ze$) dan dipercepat kembali keluar terminal sehingga energi total $E = (Z + 1)eV$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan muatan awal ion negatif ($-e$); 2. Tentukan tingkat muatan akhir $+Ze$ pasca-stripper; 3. Hitung $E = (Z + 1)eV$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Ion karbon negatif $\text{C}^-$ dipercepat melalui Tandem bertegangan $V = 6{,}0\text{ MV}$ dan dilucuti menjadi $\text{C}^{4+}$ ($Z = 4$) di terminal tengah. Hitung energi kinetik akhir ion karbon! <em>Kunci singkat:</em> $E = (4 + 1) \times 6{,}0 = 30{,}0\text{ MeV}$. <em>Latihan:</em> Hitung energi akhir jika ion proton $\text{H}^-$ melewati Tandem bertegangan $3{,}0\text{ MV}$ ($Z=1$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kinematika Tandem tanpa menghitung penampang lintang pelucutan elektron foil karbon.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Generator Van de Graaff dan sistem pengangkutan muatan Pelletron</em> utuh, parameter di sini diteruskan ke <em>Aplikasi akselerator elektrostatik: AMS, RBS, dan terapi berkas ion</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Introduction &amp; Electrostatic)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung energi Tandem sebagai $Z \cdot eV$ saja dan melupakan percepatan tahap pertama ($+1 \cdot eV$).</p>

  </details>

  <details>
  <summary><h3>E. Aplikasi akselerator elektrostatik: AMS, RBS, dan terapi berkas ion</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghubungkan kestabilan energi tinggi akselerator elektrostatik ke teknik analisis material dan arkeologi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan kestabilan energi tinggi akselerator elektrostatik ke teknik analisis material dan arkeologi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Aplikasi akselerator elektrostatik: AMS, RBS, dan terapi berkas ion</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pemanfaatan berkas energi rendah.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan akselerator elektrostatik energi tetap untuk riset tabrakan hadron $\text{GeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kestabilan energi yang sangat presisi ($\Delta E/E \sim 10^{-4}$) menjadikan Tandem ideal untuk <em>Accelerator Mass Spectrometry</em> (AMS, mis. penanggalan $^{14}\text{C}$) dan <em>Rutherford Backscattering</em> (RBS).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan energi ion dengan penampang lintang analisis material; 2. Pastikan stabilitas tegangan terminal tinggi; 3. Pisahkan isotop berdasarkan rigiditas $B\rho$ dan waktu terbang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dalam AMS penanggalan $^{14}\text{C}$, berkas $\text{C}^{3+}$ berenergi $E = 24\text{ MeV}$ ($m \approx 14\text{ u} \approx 13{,}04\text{ GeV}/c^2$) melewati magnet penganalisis. Hitung momentum $pc \approx \sqrt{2 E mc^2}$ dan periksa bedanya terhadap $^{12}\text{C}^{3+}$! <em>Kunci singkat:</em> $^{14}\text{C}$: $pc \approx \sqrt{2 \times 24 \times 13.040} \approx 791\text{ MeV}$; $^{12}\text{C}$: $pc \approx 732\text{ MeV}$ (terpisah jelas!). <em>Latihan:</em> Berapa persen perbedaan radius lengkung $\rho$ antara $^{14}\text{C}^{3+}$ dan $^{12}\text{C}^{3+}$ pada medan $B$ sama?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pemanfaatan berkas energi rendah tanpa membahas kalibrasi detektor spektrometri (Buku 03).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Akselerator Tandem: percepatan dua tahap dengan stripper muatan</em> dan mendasari keputusan pada <em>Frekuensi siklotron $f_c = qB/(2\pi m)$ dan syarat isokronisme klasik</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Introduction &amp; Electrostatic)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan akselerator elektrostatik energi tetap untuk riset tabrakan hadron $\text{GeV}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 3: Prinsip Dasar Siklotron Klasik (Ernest Lawrence)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Prinsip Dasar Siklotron Klasik (Ernest Lawrence) melalui rangkaian materi: Frekuensi siklotron $f_c = qB/(2\pi m)$ dan syarat isokronisme klasik, Geometri elektroda Dee, celah percepatan, dan tegangan RF, Energi kinetik maksimum berdasarkan radius ekstraksi ($E_{maks} = q^2 B^2 R^2 / 2m$), Fokus lemah magnetik (indeks medan $0 < n < 1$), Separasi lintasan spiral dan sistem ekstraksi berkas.</p>

  <details>
  <summary><h3>A. Frekuensi siklotron $f_c = qB/(2\pi m)$ dan syarat isokronisme klasik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menurunkan hubungan bahwa frekuensi orbit partikel non-relativistik tidak bergantung pada radius maupun kecepatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menurunkan hubungan bahwa frekuensi orbit partikel non-relativistik tidak bergantung pada radius maupun kecepatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Frekuensi siklotron $f_c = qB/(2\pi m)$ dan syarat isokronisme klasik</em>.</li><li>Pendalaman materi mengenai batas klasik $\gamma \approx 1$; pergeseran massa relativistik ditangani di Bab 4.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan rumus frekuensi siklotron klasik tanpa faktor $1/\gamma$ untuk proton di atas $\sim 15\text{–}20\text{ MeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan menyamakan gaya Lorentz dan gaya sentripetal ($qvB = mv^2/\rho$), diperoleh kecepatan sudut siklotron $\omega_c = qB/m$ dan frekuensi $f_c = \frac{qB}{2\pi m}$, memungkinkan percepatan oleh medan RF berfrekuensi tetap.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi massa diam $m$ dan muatan $q$; 2. Tetapkan medan magnet seragam $B$; 3. Hitung frekuensi RF resonan $f_{RF} = h f_c$ (harmonik $h=1$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung frekuensi siklotron $f_c$ untuk proton ($q/m = 9{,}58\times 10^7\text{ C/kg}$) di dalam medan magnet seragam $B = 1{,}5\text{ T}$! <em>Kunci singkat:</em> $f_c = (9{,}58\times 10^7 \times 1{,}5)/(2\pi) \approx 22{,}9\text{ MHz}$. <em>Latihan:</em> Hitung frekuensi siklotron untuk partikel alfa ($\text{He}^{2+}$, $q/m \approx 4{,}80\times 10^7\text{ C/kg}$) pada medan magnet sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas batas klasik $\gamma \approx 1$; pergeseran massa relativistik ditangani di Bab 4.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Aplikasi akselerator elektrostatik: AMS, RBS, dan terapi berkas ion</em>, uraian ini membuka jalan menuju <em>Geometri elektroda Dee, celah percepatan, dan tegangan RF</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Circular Motion)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan rumus frekuensi siklotron klasik tanpa faktor $1/\gamma$ untuk proton di atas $\sim 15\text{–}20\text{ MeV}$.</p>

  </details>

  <details>
  <summary><h3>B. Geometri elektroda Dee, celah percepatan, dan tegangan RF</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung tambahan energi per putaran dan jumlah putaran untuk mencapai energi ekstraksi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung tambahan energi per putaran dan jumlah putaran untuk mencapai energi ekstraksi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Geometri elektroda Dee, celah percepatan, dan tegangan RF</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada geometri dua-Dee standar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa mengalikan $qV_0$ dengan faktor $2$ karena ada dua kali penyeberangan celah dalam satu putaran penuh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam dua elektroda berbentuk huruf D (Dee) yang terlindung dari medan listrik, partikel melintasi celah percepatan $2$ kali per putaran dan memperoleh energi $\Delta E = 2 q V_0 \cos\phi_s$ tiap putaran.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung perolehan energi per putaran $\Delta E$; 2. Bagi energi akhir $E_{maks}$ dengan $\Delta E$; 3. Evaluasi jarak antar-lintasan spiral $\Delta r$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah siklotron mempercepat proton hingga $E_{maks} = 16\text{ MeV}$ menggunakan tegangan puncak Dee $V_0 = 50\text{ kV}$ pada fase puncak ($\cos\phi_s = 1$). Berapa energi per putaran dan total putaran yang ditempuh? <em>Kunci singkat:</em> $\Delta E = 2 \times 50 = 100\text{ keV}$/putaran; jumlah putaran $= 16.000 / 100 = 160$ putaran. <em>Latihan:</em> Berapa total putaran jika tegangan Dee dinaikkan menjadi $80\text{ kV}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada geometri dua-Dee standar tanpa membahas siklotron sektor terpisah 4-Dee.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Frekuensi siklotron $f_c = qB/(2\pi m)$ dan syarat isokronisme klasik</em> dengan penerapan di <em>Energi kinetik maksimum berdasarkan radius ekstraksi ($E_{maks} = q^2 B^2 R^2 / 2m$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Circular Motion)</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengalikan $qV_0$ dengan faktor $2$ karena ada dua kali penyeberangan celah dalam satu putaran penuh.</p>

  </details>

  <details>
  <summary><h3>C. Energi kinetik maksimum berdasarkan radius ekstraksi ($E_{maks} = q^2 B^2 R^2 / 2m$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menentukan energi akhir siklotron non-relativistik dari ukuran kutub magnet dan kuat medan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan energi akhir siklotron non-relativistik dari ukuran kutub magnet dan kuat medan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Energi kinetik maksimum berdasarkan radius ekstraksi ($E_{maks} = q^2 B^2 R^2 / 2m$)</em>.</li><li>Pendalaman materi mengenai rumus klasik non-relativistik.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira energi akhir siklotron hanya sebanding linier terhadap $B$ dan $R$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Mengingat $v_{maks} = \omega_c R = qBR/m$, energi kinetik di radius ekstraksi $R$ adalah $E_{maks} = \frac{q^2 B^2 R^2}{2m}$ (sebanding kuadrat $B$ dan kuadrat $R$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Masukkan nilai $q, B, R, m$ dalam satuan SI; 2. Konversi hasil joule ke $\text{MeV}$; 3. Periksa batas relativistik $E_{maks}/(mc^2) \ll 1$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung energi maksimum proton ($m = 1{,}67\times 10^{-27}\text{ kg}$) pada siklotron ber-radius ekstraksi $R = 0{,}45\text{ m}$ dan medan $B = 1{,}5\text{ T}$! <em>Kunci singkat:</em> $E = (1{,}6\times 10^{-19} \times 1{,}5 \times 0{,}45)^2 / (2 \times 1{,}67\times 10^{-27}) \approx 3{,}49\times 10^{-12}\text{ J} \approx 21{,}8\text{ MeV}$. <em>Latihan:</em> Berapa energi maksimum bila radius ekstraksi diperbesar menjadi $0{,}60\text{ m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan rumus klasik non-relativistik tanpa membahas koreksi $\gamma$ pada $100+\text{ MeV}$.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Geometri elektroda Dee, celah percepatan, dan tegangan RF</em> agar siap dipakai pada analisis <em>Fokus lemah magnetik (indeks medan $0 < n < 1$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Circular Motion)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira energi akhir siklotron hanya sebanding linier terhadap $B$ dan $R$.</p>

  </details>

  <details>
  <summary><h3>D. Fokus lemah magnetik (indeks medan $0 < n < 1$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memastikan berkas stabil baik secara radial maupun vertikal selama ratusan putaran.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan berkas stabil baik secara radial maupun vertikal selama ratusan putaran.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fokus lemah magnetik (indeks medan $0 < n < 1$)</em>.</li><li>Pendalaman materi mengenai fokus lemah siklotron klasik.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghilangkan kemiringan medan vertikal sehingga partikel menyimpang dan menabrak pelat kutub magnet.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Medan magnet siklotron klasik sengaja sedikit menurun terhadap radius menurut indeks medan $n = -\frac{r}{B}\frac{dB}{dr}$; syarat kestabilan ganda adalah $0 < n < 1$ sehingga $\nu_r = \sqrt{1-n}$ dan $\nu_z = \sqrt{n}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung turunan radial $dB/dr$; 2. Evaluasi indeks medan $n = -(r/B)(dB/dr)$; 3. Cek frekuensi osilasi betatron radial dan vertikal bernilai riil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah siklotron memiliki indeks medan $n = 0{,}25$ pada radius operasi. Hitung frekuensi betatron (tunes) radial $\nu_r$ dan vertikal $\nu_z$! <em>Kunci singkat:</em> $\nu_r = \sqrt{1 - 0{,}25} = \sqrt{0{,}75} \approx 0{,}866$; $\nu_z = \sqrt{0{,}25} = 0{,}500$. <em>Latihan:</em> Apa yang terjadi pada kestabilan vertikal berkas jika medan justru <em>naik</em> terhadap radius ($n < 0$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas fokus lemah siklotron klasik tanpa membahas fokus kuat AG sinkrotron (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Energi kinetik maksimum berdasarkan radius ekstraksi ($E_{maks} = q^2 B^2 R^2 / 2m$)</em> utuh, parameter di sini diteruskan ke <em>Separasi lintasan spiral dan sistem ekstraksi berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Circular Motion)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghilangkan kemiringan medan vertikal sehingga partikel menyimpang dan menabrak pelat kutub magnet.</p>

  </details>

  <details>
  <summary><h3>E. Separasi lintasan spiral dan sistem ekstraksi berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung jarak pemisahan antar-putaran terakhir untuk pemasangan deflektor elektrostatik atau <em>stripper foil</em>.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung jarak pemisahan antar-putaran terakhir untuk pemasangan deflektor elektrostatik atau <em>stripper foil</em>.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Separasi lintasan spiral dan sistem ekstraksi berkas</em>.</li><li>Pendalaman materi mengenai prinsip pemisahan putaran.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merancang septum deflektor setebal $3\text{ mm}$ pada siklotron yang pemisahan putaran akhirnya hanya $1\text{ mm}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $r \propto \sqrt{E}$, jarak antar-putaran $\Delta r \approx \frac{r}{2}\frac{\Delta E}{E}$ makin menyempit di radius luar; ekstraksi ion $\text{H}^-$ sangat efisien dengan <em>stripping foil</em> karbon tipis yang mengubah $\text{H}^- \to \text{H}^+$ sehingga otomatis melengkung keluar.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi jarak pisah putaran terakhir $\Delta r$; 2. Bandingkan dengan ketebalan septum deflektor; 3. Pilih mekanisme ekstraksi (deflektor vs stripping foil).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah siklotron $E = 20\text{ MeV}$ ($R = 0{,}45\text{ m}$) memiliki tambahan energi per putaran $\Delta E = 100\text{ keV}$. Hitung perkiraan pemisahan putaran terakhir $\Delta r$! <em>Kunci singkat:</em> $\Delta r \approx \frac{0{,}45}{2} \times \frac{0{,}1}{20} = 1{,}125\text{ mm}$. <em>Latihan:</em> Hitung $\Delta r$ jika tegangan Dee digandakan sehingga $\Delta E = 200\text{ keV}$/putaran.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip pemisahan putaran tanpa mengulas perancangan mekanis septum pendingin air.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Fokus lemah magnetik (indeks medan $0 < n < 1$)</em> dan mendasari keputusan pada <em>Pergeseran frekuensi relativistik $\omega(E) = qB/(\gamma m)$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Circular Motion)</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang septum deflektor setebal $3\text{ mm}$ pada siklotron yang pemisahan putaran akhirnya hanya $1\text{ mm}$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 4: Batas Relativistik, Sinkrosiklotron, dan Siklotron Isokron</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Batas Relativistik, Sinkrosiklotron, dan Siklotron Isokron melalui rangkaian materi: Pergeseran frekuensi relativistik $\omega(E) = qB/(\gamma m)$, Sinkrosiklotron (FM Cyclotron) dengan modulasi frekuensi RF, Siklotron isokron (AVF / Azimuthally Varying Field), Siklotron superkonduktor kompak untuk terapi proton, Perbandingan arus, energi, dan fleksibilitas tiga varian siklotron.</p>

  <details>
  <summary><h3>A. Pergeseran frekuensi relativistik $\omega(E) = qB/(\gamma m)$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kehilangan sinkronisme fase pada siklotron klasik saat energi meningkat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kehilangan sinkronisme fase pada siklotron klasik saat energi meningkat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pergeseran frekuensi relativistik $\omega(E) = qB/(\gamma m)$</em>.</li><li>Pendalaman materi mengenai masalah pergeseran frekuensi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memaksa siklotron klasik berfrekuensi konstan dan medan rata bekerja melewati batas slip fase $\pm 90^\circ$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Seiring bertambahnya energi kinetik $K$, massa relativistik meningkat menjadi $\gamma m$ sehingga frekuensi orbit turun menjadi $\omega_c/\gamma$ dan partikel mulai tertinggal di belakang fase puncak RF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung faktor $\gamma = 1 + K/(mc^2)$; 2. Hitung pergeseran fraksional frekuensi $\Delta f/f \approx -K/(mc^2)$; 3. Cek akumulasi slip fase selama $N$ putaran.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung persentase penurunan frekuensi orbit proton ketika energinya naik dari $0$ ke $K = 30\text{ MeV}$ ($mc^2 = 938\text{ MeV}$)! <em>Kunci singkat:</em> $\Delta f/f \approx -30/938 \approx -3{,}2\%$ (slip fase sangat cepat bila tidak dikompensasi!). <em>Latihan:</em> Berapa penurunan frekuensi untuk elektron berenergi kinetik $1\text{ MeV}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan masalah pergeseran frekuensi tanpa membahas solusi medan magnet AVF (subbab C).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Separasi lintasan spiral dan sistem ekstraksi berkas</em>, uraian ini membuka jalan menuju <em>Sinkrosiklotron (FM Cyclotron) dengan modulasi frekuensi RF</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Relativistic Effects)</p>

  <h4>Kesalahan umum</h4>
  <p>Memaksa siklotron klasik berfrekuensi konstan dan medan rata bekerja melewati batas slip fase $\pm 90^\circ$.</p>

  </details>

  <details>
  <summary><h3>B. Sinkrosiklotron (FM Cyclotron) dengan modulasi frekuensi RF</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami cara memodulasi turun frekuensi RF secara sinkron dengan satu bungkus berkas (<em>bunch</em>).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami cara memodulasi turun frekuensi RF secara sinkron dengan satu bungkus berkas (<em>bunch</em>).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sinkrosiklotron (FM Cyclotron) dengan modulasi frekuensi RF</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip modulasi RF sinkrosiklotron.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira sinkrosiklotron mampu menghasilkan berkas kontinu (CW) seperti siklotron isokron.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sinkrosiklotron menurunkan frekuensi RF secara berkala mengikuti $\omega_{RF}(t) = qB/(\gamma(t) m)$; ia mampu menembus batas relativistik (hingga ratusan $\text{MeV}$) tetapi harus beroperasi berdenyut (<em>pulsed</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan rentang sapuan frekuensi dari $f_{awal}$ ke $f_{akhir} = f_{awal}/\gamma_{maks}$; 2. Gunakan prinsip stabilitas fase; 3. Evaluasi penurunan arus rata-rata akibat operasi berdenyut.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sinkrosiklotron proton mempercepat berkas dari $0$ ke $K = 400\text{ MeV}$ ($\gamma \approx 1{,}426$) dalam medan $B = 2{,}0\text{ T}$ ($f_0 \approx 30{,}5\text{ MHz}$). Hitung frekuensi RF akhir! <em>Kunci singkat:</em> $f_{akhir} = 30{,}5 / 1{,}426 \approx 21{,}4\text{ MHz}$ (rentang sapuan $9{,}1\text{ MHz}$). <em>Latihan:</em> Hitung rentang sapuan frekuensi jika energi akhir dinaikkan ke $600\text{ MeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip modulasi RF sinkrosiklotron tanpa mengulas kapasitor putar mekanisnya.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pergeseran frekuensi relativistik $\omega(E) = qB/(\gamma m)$</em> dengan penerapan di <em>Siklotron isokron (AVF / Azimuthally Varying Field)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Relativistic Effects)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira sinkrosiklotron mampu menghasilkan berkas kontinu (CW) seperti siklotron isokron.</p>

  </details>

  <details>
  <summary><h3>C. Siklotron isokron (AVF / Azimuthally Varying Field)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan bagaimana medan <em>hill-valley</em> mempertahankan isokronisme sekaligus fokus vertikal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan bagaimana medan <em>hill-valley</em> mempertahankan isokronisme sekaligus fokus vertikal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Siklotron isokron (AVF / Azimuthally Varying Field)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan prinsip AVF dan flutter.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menaikkan medan magnet terhadap radius secara seragam tanpa variasi azimutal sehingga merusak fokus vertikal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Untuk menjaga $\omega_c = q\langle B(r)\rangle/(\gamma(r) m)$ tetap konstan, medan rata-rata wajib <em>naik</em> terhadap radius ($\langle B\rangle = B_0 \gamma$), dan ketidakstabilan vertikal dicegah melalui variasi medan azimutal (<em>Thomas focusing</em> dengan sektorbukit-lembah).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Rancang kenaikan medan rata-rata mengikuti $\gamma(r)$; 2. Tambahkan $N$ sektor <em>hill</em> dan <em>valley</em> untuk menghasilkan flutter $F^2$; 3. Pastikan fokus vertikal $\nu_z^2 > 0$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk menjaga isokronisme proton dari $K=0$ ($B_0 = 1{,}2\text{ T}$) hingga $K = 230\text{ MeV}$ (terapi proton, $\gamma \approx 1{,}245$), berapa kuat medan rata-rata $\langle B \rangle$ yang wajib dicapai di radius ekstraksi? <em>Kunci singkat:</em> $\langle B \rangle = 1{,}2 \times 1{,}245 \approx 1{,}49\text{ T}$ ($+24{,}5\%$ lebih tinggi dari pusat!). <em>Latihan:</em> Hitung $\langle B \rangle$ yang dibutuhkan untuk proton $500\text{ MeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan prinsip AVF dan flutter tanpa menghitung integrasi lintasan magnet 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Sinkrosiklotron (FM Cyclotron) dengan modulasi frekuensi RF</em> agar siap dipakai pada analisis <em>Siklotron superkonduktor kompak untuk terapi proton</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Relativistic Effects)</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan medan magnet terhadap radius secara seragam tanpa variasi azimutal sehingga merusak fokus vertikal.</p>

  </details>

  <details>
  <summary><h3>D. Siklotron superkonduktor kompak untuk terapi proton</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung pengurangan radius dan massa besi akibat penggunaan kumparan magnet superkonduktor.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung pengurangan radius dan massa besi akibat penggunaan kumparan magnet superkonduktor.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Siklotron superkonduktor kompak untuk terapi proton</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada perbandingan ukuran magnet.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira pengecilan ukuran magnet superkonduktor meniadakan kebutuhan perisai radiasi beton tebal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena $R = p/(qB)$, menaikkan medan magnet dari $1{,}5\text{ T}$ (magnet normal) ke $4{,}5\text{ T}$ (superkonduktor NbTi) memangkas radius ekstraksi hingga $3\times$ lipat sehingga unit dapat dipasang di dalam ruangan rumah sakit.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan medan puncak $B_{SC}$ terhadap magnet tembaga normal $B_{NC}$; 2. Hitung rasio pengecilan radius $R_{SC}/R_{NC}$; 3. Evaluasi kebutuhan pendinginan helium cair $4\text{ K}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah siklotron proton $230\text{ MeV}$ ($pc \approx 696\text{ MeV}$, $B\rho \approx 2{,}32\text{ T}\cdot\text{m}$) dirancang dengan magnet normal $1{,}5\text{ T}$ vs superkonduktor $4{,}5\text{ T}$. Bandingkan radius ekstraksi keduanya! <em>Kunci singkat:</em> Normal: $R = 2{,}32 / 1{,}5 \approx 1{,}55\text{ m}$; superkonduktor: $R = 2{,}32 / 4{,}5 \approx 0{,}52\text{ m}$. <em>Latihan:</em> Hitung radius ekstraksi bila medan superkonduktor dinaikkan lagi ke $5{,}5\text{ T}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada perbandingan ukuran magnet tanpa membahas proteksi quench kumparan NbTi.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Siklotron isokron (AVF / Azimuthally Varying Field)</em> utuh, parameter di sini diteruskan ke <em>Perbandingan arus, energi, dan fleksibilitas tiga varian siklotron</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Relativistic Effects)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira pengecilan ukuran magnet superkonduktor meniadakan kebutuhan perisai radiasi beton tebal.</p>

  </details>

  <details>
  <summary><h3>E. Perbandingan arus, energi, dan fleksibilitas tiga varian siklotron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memilih jenis siklotron yang paling tepat untuk produksi isotop, terapi medis, dan riset fisika nuklir.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis siklotron yang paling tepat untuk produksi isotop, terapi medis, dan riset fisika nuklir.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbandingan arus, energi, dan fleksibilitas tiga varian siklotron</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum pilihan arsitektur siklotron sebelum beralih ke akselerator linear di Bab 5.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai arus produksi isotop ($1\text{ mA}$) pada analisis dosis terapi pasien (skala terapi adalah $\text{nA}$!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklotron klasik cocok untuk energi rendah ($< 20\text{ MeV}$); sinkrosiklotron kompak untuk energi menengah berdenyut; siklotron isokron AVF unggul untuk berkas CW berarus tinggi ($>100\,\mu\text{A}$ hingga $1\text{ mA}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi kebutuhan energi akhir dan mode CW vs pulsed; 2. Bandingkan arus berkas dan konsumsi daya; 3. Petakan biaya ruang dan perawatan kriogenik.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laboratorium memproduksi isotop berarus tinggi membutuhkan $1\text{ mA}$ proton CW pada energi $70\text{ MeV}$. Hitung daya berkas total $P = I \cdot E$ dalam kilowatt! <em>Kunci singkat:</em> $P = 10^{-3}\text{ A} \times 70\times 10^6\text{ V} = 70\text{ kW}$ (membutuhkan target berpendingin air kuat!). <em>Latihan:</em> Hitung daya berkas pada terapi proton $230\text{ MeV}$ dengan arus jauh lebih kecil $100\text{ nA}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum pilihan arsitektur siklotron sebelum beralih ke akselerator linear di Bab 5.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Siklotron superkonduktor kompak untuk terapi proton</em> dan mendasari keputusan pada <em>Linac Wideröe dan syarat sinkronisme panjang tabung drift ($L_n$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 2 &amp; Bab 4 (Relativistic Effects)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai arus produksi isotop ($1\text{ mA}$) pada analisis dosis terapi pasien (skala terapi adalah $\text{nA}$!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 5: Akselerator Linear (Linac) Resonansi RF</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Akselerator Linear (Linac) Resonansi RF melalui rangkaian materi: Linac Wideröe dan syarat sinkronisme panjang tabung drift ($L_n$), Linac Alvarez (Drift Tube Linac / DTL) untuk proton energi menengah, Linac gelombang berjalan elektron pada rezim $\beta \approx 1$, Stabilitas fase longitudinal dan prinsip fokus fase, Penguatan energi dan faktor waktu transit (Transit Time Factor $T$).</p>

  <details>
  <summary><h3>A. Linac Wideröe dan syarat sinkronisme panjang tabung drift ($L_n$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung panjang tabung drift yang bertambah sebanding kecepatan partikel $\beta\lambda/2$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang tabung drift yang bertambah sebanding kecepatan partikel $\beta\lambda/2$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Linac Wideröe dan syarat sinkronisme panjang tabung drift ($L_n$)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada linac drift-tube frekuensi rendah.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai panjang tabung drift sama besar sepanjang linac untuk partikel non-relativistik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Partikel bersembunyi di dalam tabung drift saat fase medan RF berbalik tanda; agar selalu menerima percepatan di celah, panjang efektif sel ke-$n$ adalah $L_n = \frac{\beta_n \lambda}{2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\beta_n$ dari energi kinetik $K_n$; 2. Evaluasi panjang gelombang RF $\lambda = c/f$; 3. Tentukan panjang $L_n = \beta_n \lambda / 2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah linac Wideröe bekerja pada $f = 50\text{ MHz}$ ($\lambda = 6{,}0\text{ m}$). Hitung panjang sel drift saat proton mencapai kecepatan $\beta = 0{,}10$! <em>Kunci singkat:</em> $L = 0{,}10 \times 6{,}0 / 2 = 0{,}30\text{ m}$ ($30\text{ cm}$). <em>Latihan:</em> Hitung panjang sel $L$ ketika proton sudah dipercepat menjadi $\beta = 0{,}30$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada linac drift-tube frekuensi rendah tanpa membahas struktur gelombang berjalan elektron.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Perbandingan arus, energi, dan fleksibilitas tiga varian siklotron</em>, uraian ini membuka jalan menuju <em>Linac Alvarez (Drift Tube Linac / DTL) untuk proton energi menengah</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 9 (RF Acceleration)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai panjang tabung drift sama besar sepanjang linac untuk partikel non-relativistik.</p>

  </details>

  <details>
  <summary><h3>B. Linac Alvarez (Drift Tube Linac / DTL) untuk proton energi menengah</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami keunggulan rongga resonan tertutup mode $\text{TM}_{010}$ dengan panjang sel $\beta\lambda$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami keunggulan rongga resonan tertutup mode $\text{TM}_{010}$ dengan panjang sel $\beta\lambda$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Linac Alvarez (Drift Tube Linac / DTL) untuk proton energi menengah</em>.</li><li>Pendalaman materi mengenai prinsip Alvarez DTL.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menukar rumus panjang sel Wideröe ($\beta\lambda/2$) dengan Alvarez ($\beta\lambda$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berbeda dari Wideröe, DTL Alvarez menggunakan satu rongga resonansi panjang dengan semua celah sefase sehingga panjang sel menjadi $L_n = \beta_n \lambda$, efisien untuk proton $2\text{–}100\text{ MeV}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan frekuensi RF tipikal ($200\text{–}400\text{ MHz}$); 2. Hitung $L_n = \beta_n \lambda$; 3. Pasang kuadrupol fokus kecil di dalam tiap tabung drift.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk DTL Alvarez berfrekuensi $f = 350\text{ MHz}$ ($\lambda \approx 0{,}857\text{ m}$), hitung panjang sel pada energi proton $K = 50\text{ MeV}$ ($\beta \approx 0{,}314$)! <em>Kunci singkat:</em> $L = 0{,}314 \times 0{,}857 \approx 0{,}269\text{ m}$ ($26{,}9\text{ cm}$). <em>Latihan:</em> Hitung panjang sel DTL pada energi injeksi awal $3\text{ MeV}$ ($\beta \approx 0{,}080$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip Alvarez DTL tanpa menurunkan faktor waktu transit celah penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Linac Wideröe dan syarat sinkronisme panjang tabung drift ($L_n$)</em> dengan penerapan di <em>Linac gelombang berjalan elektron pada rezim $\beta \approx 1$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 9 (RF Acceleration)</p>

  <h4>Kesalahan umum</h4>
  <p>Menukar rumus panjang sel Wideröe ($\beta\lambda/2$) dengan Alvarez ($\beta\lambda$).</p>

  </details>

  <details>
  <summary><h3>C. Linac gelombang berjalan elektron pada rezim $\beta \approx 1$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan mengapa seluruh sel rongga linac elektron energi tinggi memiliki panjang seragam.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan mengapa seluruh sel rongga linac elektron energi tinggi memiliki panjang seragam.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Linac gelombang berjalan elektron pada rezim $\beta \approx 1$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada linac elektron.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira kecepatan elektron terus naik jauh melewati $c$ ketika energi dinaikkan dari $10\text{ MeV}$ ke $1\text{ GeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena elektron sudah mencapai $\beta \approx 0{,}99$ pada energi hanya beberapa $\text{MeV}$, panjang sel pemandu gelombang ber-iris ($S$-band $2{,}856\text{ GHz}$ atau $C$-band) dapat dibuat tetap sepanjang ratusan meter hingga kilometer.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung panjang gelombang RF $\lambda = c/f$; 2. Gunakan mode $2\pi/3$ ($L_{sel} = \lambda/3$); 3. Hitung gradien percepatan efektif $G_{acc}$ ($\text{MV/m}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah linac medis $S$-band bekerja pada $f = 3{,}0\text{ GHz}$ ($\lambda = 10\text{ cm}$) dengan gradien percepatan rata-rata $15\text{ MV/m}$. Berapa panjang panduan gelombang percepatan untuk menghasilkan berkas elektron $18\text{ MeV}$? <em>Kunci singkat:</em> $L = 18 / 15 = 1{,}2\text{ m}$. <em>Latihan:</em> Hitung panjang linac elektron $200\text{ MeV}$ pada gradien $25\text{ MV/m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada linac elektron tanpa membahas detail coupler waveguide klystron.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Linac Alvarez (Drift Tube Linac / DTL) untuk proton energi menengah</em> agar siap dipakai pada analisis <em>Stabilitas fase longitudinal dan prinsip fokus fase</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 9 (RF Acceleration)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira kecepatan elektron terus naik jauh melewati $c$ ketika energi dinaikkan dari $10\text{ MeV}$ ke $1\text{ GeV}$.</p>

  </details>

  <details>
  <summary><h3>D. Stabilitas fase longitudinal dan prinsip fokus fase</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menentukan fase sinkron $\phi_s$ yang menjaga partikel lambat dan cepat tetap terbungkus rapat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan fase sinkron $\phi_s$ yang menjaga partikel lambat dan cepat tetap terbungkus rapat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Stabilitas fase longitudinal dan prinsip fokus fase</em>.</li><li>Pendalaman materi mengenai stabilitas fase kualitatif-kuantitatif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih fase sinkron tepat di puncak gelombang ($\phi_s = 0^\circ$) sehingga kehilangan batas tangkap fase.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di linac non-relativistik, fase stabil berada pada lereng <em>naik</em> tegangan RF ($E(t) = E_0 \cos(\omega t)$ dengan $\phi_s < 0$): partikel yang terlambat menerima tegangan lebih tinggi lalu menyusul, sementara partikel terlalu cepat menerima tegangan lebih rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gambar gelombang sinus tegangan RF; 2. Identifikasi lereng naik (fokus fase linac); 3. Evaluasi luas <em>RF bucket</em> penerimaan fase.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tegangan puncak celah adalah $V_0 = 100\text{ kV}$ dan fase sinkron dipilih $\phi_s = -30^\circ$, berapa energi efektif yang diterima partikel sinkron per celah ($\Delta E = q V_0 \cos\phi_s$)? <em>Kunci singkat:</em> $100 \times \cos(30^\circ) \approx 86{,}6\text{ keV}$ (mengorbankan $13{,}4\%$ puncak demi stabilitas longitudinal!). <em>Latihan:</em> Hitung perolehan energi per celah jika fase sinkron dipilih $\phi_s = -45^\circ$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas stabilitas fase kualitatif-kuantitatif tanpa menurunkan frekuensi osilasi sinkrotron penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Linac gelombang berjalan elektron pada rezim $\beta \approx 1$</em> utuh, parameter di sini diteruskan ke <em>Penguatan energi dan faktor waktu transit (Transit Time Factor $T$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 9 (RF Acceleration)</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih fase sinkron tepat di puncak gelombang ($\phi_s = 0^\circ$) sehingga kehilangan batas tangkap fase.</p>

  </details>

  <details>
  <summary><h3>E. Penguatan energi dan faktor waktu transit (Transit Time Factor $T$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengoreksi perolehan energi akibat perubahan medan RF selama partikel menyeberangi lebar celah $g$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengoreksi perolehan energi akibat perubahan medan RF selama partikel menyeberangi lebar celah $g$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penguatan energi dan faktor waktu transit (Transit Time Factor $T$)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada koreksi waktu transit celah sederhana.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan $T = 1{,}0$ pada celah lebar sehingga melebih-lebihkan energi keluar linac.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena medan listrik berosilasi saat partikel melintasi celah selebar $g$, energi efektif dikalikan faktor waktu transit $T = \frac{\sin(\pi g / \beta\lambda)}{\pi g / \beta\lambda} < 1$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung sudut lintasan celah $\theta_g = \pi g / (\beta\lambda)$; 2. Evaluasi fungsi $\mathrm{sinc}(\theta_g)$; 3. Kalikan ke $q V_0 \cos\phi_s$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung faktor waktu transit $T$ apabila lebar celah memenuhi $g = \beta\lambda / 4$ (sehingga $\pi g / \beta\lambda = \pi/4$)! <em>Kunci singkat:</em> $T = \sin(\pi/4)/(\pi/4) = 0{,}707 / 0{,}785 \approx 0{,}900$ ($90\%$ efisiensi celah). <em>Latihan:</em> Hitung $T$ bila celah terlalu lebar ($g = \beta\lambda / 2$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada koreksi waktu transit celah sederhana tanpa distribusi medan Bessel 2D.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Stabilitas fase longitudinal dan prinsip fokus fase</em> dan mendasari keputusan pada <em>Fungsi ganda RFQ: mempercepat, membungkus (bunching), dan memfokuskan</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 9 (RF Acceleration)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan $T = 1{,}0$ pada celah lebar sehingga melebih-lebihkan energi keluar linac.</p>

  </details>

</details>

<details>
<summary><h2>Bab 6: Radio Frequency Quadrupole (RFQ) untuk Injeksi Berkas</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Radio Frequency Quadrupole (RFQ) untuk Injeksi Berkas melalui rangkaian materi: Fungsi ganda RFQ: mempercepat, membungkus (bunching), dan memfokuskan, Efek tolak-menolak muatan ruang (space charge) pada energi rendah, Modulasi elektroda vane dan efisiensi transmisi berkas, Perbandingan injektor RFQ vs tegangan tinggi Cockcroft-Walton, Penggabungan sumber ion, LEBT, RFQ, dan DTL.</p>

  <details>
  <summary><h3>A. Fungsi ganda RFQ: mempercepat, membungkus (bunching), dan memfokuskan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami bagaimana empat elektroda <em>vane</em> termodulasi menggantikan tegangan DC tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami bagaimana empat elektroda <em>vane</em> termodulasi menggantikan tegangan DC tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Fungsi ganda RFQ: mempercepat, membungkus (bunching), dan memfokuskan</em>.</li><li>Pendalaman materi mengenai arsitektur RFQ.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencoba menginjeksikan proton $50\text{ keV}$ langsung ke DTL Alvarez tanpa pra-percepatan dan bunching RFQ.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>RFQ bekerja pada energi sangat rendah (puluhan $\text{keV}$) menggunakan medan listrik kuadrupol RF untuk sekaligus mengurung berkas secara transversal, mengelompokkannya menjadi bunch, dan mempercepatnya ke $\sim 2\text{–}3\text{ MeV}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Modulasi radial <em>vane</em> menghasilkan komponen medan $E_z$; 2. Gunakan bagian <em>radial matcher</em>, <em>shaper</em>, <em>gentle buncher</em>, dan <em>accelerator</em>; 3. Kirim berkas ke DTL.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah sumber ion menyuntikkan proton pada $K = 50\text{ keV}$ ke RFQ yang mempercepatnya hingga $K = 3{,}0\text{ MeV}$. Berapa faktor kenaikan energi dan kenaikan kecepatan $\beta$ ($\beta \propto \sqrt{K}$)? <em>Kunci singkat:</em> Energi naik $60\times$; kecepatan naik $\sqrt{60} \approx 7{,}75\times$. <em>Latihan:</em> Berapa energi keluar bila RFQ memiliki gradien percepatan rata-rata $1{,}0\text{ MeV/m}$ sepanjang $2{,}5\text{ m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas arsitektur RFQ tanpa memodelkan ekspansi potensial harmonik dua-suku Kapchinsky.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penguatan energi dan faktor waktu transit (Transit Time Factor $T$)</em>, uraian ini membuka jalan menuju <em>Efek tolak-menolak muatan ruang (space charge) pada energi rendah</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 17 (Space Charge &amp; RFQ)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencoba menginjeksikan proton $50\text{ keV}$ langsung ke DTL Alvarez tanpa pra-percepatan dan bunching RFQ.</p>

  </details>

  <details>
  <summary><h3>B. Efek tolak-menolak muatan ruang (space charge) pada energi rendah</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menilai mengapa berkas lambat berarus tinggi mudah melebar akibat gaya Coulomb antar-partikel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menilai mengapa berkas lambat berarus tinggi mudah melebar akibat gaya Coulomb antar-partikel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Efek tolak-menolak muatan ruang (space charge) pada energi rendah</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan skala kualitatif space charge.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan efek <em>space charge</em> saat merancang injektor arus tinggi $\text{mA}$ pada energi $\text{keV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada berkas energi rendah ($\gamma \approx 1$), gaya tolak listrik tak terkompensasi penuh oleh gaya magnetik gerak bersama; faktor peredaman relativistiknya sebanding $1/(\beta^2 \gamma^3)$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi parameter perveance berkas; 2. Bandingkan kekuatan fokus eksternal terhadap gaya tolak Coulomb; 3. Naikan energi awal secepat mungkin untuk menekan efek <em>space charge</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan faktor skala kekuatan efek <em>space charge</em> ($1/(\beta^2 \gamma^3)$) saat kecepatan proton dipercepat dari $\beta = 0{,}01$ ke $\beta = 0{,}10$ (dengan $\gamma \approx 1$)! <em>Kunci singkat:</em> Turun sebesar $(0{,}10/0{,}01)^2 = 100\times$ lebih lemah! <em>Latihan:</em> Berapa faktor pelemahan efek <em>space charge</em> jika proton dipercepat dari $\beta = 0{,}05$ ke $\beta = 0{,}25$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan skala kualitatif space charge tanpa menyelesaikan persamaan amplop KV penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Fungsi ganda RFQ: mempercepat, membungkus (bunching), dan memfokuskan</em> dengan penerapan di <em>Modulasi elektroda vane dan efisiensi transmisi berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 17 (Space Charge &amp; RFQ)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan efek <em>space charge</em> saat merancang injektor arus tinggi $\text{mA}$ pada energi $\text{keV}$.</p>

  </details>

  <details>
  <summary><h3>C. Modulasi elektroda vane dan efisiensi transmisi berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung rasio jumlah partikel keluar terhadap partikel masuk dalam desain RFQ.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung rasio jumlah partikel keluar terhadap partikel masuk dalam desain RFQ.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Modulasi elektroda vane dan efisiensi transmisi berkas</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada metrik efisiensi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memodulasi vane terlalu agresif di bagian awal sehingga menurunkan transmisi dan memicu kehilangan berkas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan <em>gentle bunching</em> yang halus, RFQ modern sanggup menangkap dan mempercepat lebih dari $90\text{–}95\%$ berkas kontinu DC dari sumber ion.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung arus masuk $I_{in}$ dan arus keluar $I_{out}$; 2. Evaluasi transmisi $\eta = I_{out}/I_{in}$; 3. Pastikan daya partikel yang hilang tidak merusak dinding tembaga vane.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah RFQ menerima berkas proton DC $I_{in} = 50\text{ mA}$ dan memiliki efisiensi transmisi $94\%$, berapa arus berkas keluar dan berapa mA yang hilang ke dinding? <em>Kunci singkat:</em> Keluar: $47\text{ mA}$; hilang: $3\text{ mA}$. <em>Latihan:</em> Jika partikel hilang rata-rata memiliki energi $100\text{ keV}$, berapa watt daya panas lokal yang diterima dinding?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada metrik efisiensi tanpa merancang pendingin air kanal tembaga RFQ.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Efek tolak-menolak muatan ruang (space charge) pada energi rendah</em> agar siap dipakai pada analisis <em>Perbandingan injektor RFQ vs tegangan tinggi Cockcroft-Walton</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 17 (Space Charge &amp; RFQ)</p>

  <h4>Kesalahan umum</h4>
  <p>Memodulasi vane terlalu agresif di bagian awal sehingga menurunkan transmisi dan memicu kehilangan berkas.</p>

  </details>

  <details>
  <summary><h3>D. Perbandingan injektor RFQ vs tegangan tinggi Cockcroft-Walton</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan keandalan, ukuran, dan biaya kedua jenis pra-akselerator modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan keandalan, ukuran, dan biaya kedua jenis pra-akselerator modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perbandingan injektor RFQ vs tegangan tinggi Cockcroft-Walton</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada evaluasi sistem injeksi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap RFQ bebas kebutuhan vakum tinggi (RFQ tetap menuntut vakum $10^{-7}\text{ mbar}$ untuk cegah lucutan RF).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Hampir seluruh fasilitas akselerator modern mengganti Cockcroft-Walton $750\text{ kV}$ raksasa dengan RFQ kompak yang hanya memerlukan sumber ion $30\text{–}60\text{ kV}$ dan panjang beberapa meter.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan tegangan DC isolasi yang dibutuhkan; 2. Bandingkan arus maksimum dan <em>duty factor</em>; 3. Evaluasi keamanan dan kebutuhan ruang.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah laboratorium mengganti pra-akselerator Cockcroft-Walton $750\text{ kV}$ menjadi sumber ion $50\text{ kV}$ + RFQ. Berapa kali lipat penurunan tegangan isolasi DC tertinggi? <em>Kunci singkat:</em> $750 / 50 = 15\times$ lebih rendah (menurunkan risiko tembus listrik secara drastis!). <em>Latihan:</em> Sebutkan satu alasan lain mengapa RFQ lebih disukai untuk fasilitas sumber neutron spallation.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada evaluasi sistem injeksi tanpa membahas detail pasokan daya HV.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Modulasi elektroda vane dan efisiensi transmisi berkas</em> utuh, parameter di sini diteruskan ke <em>Penggabungan sumber ion, LEBT, RFQ, dan DTL</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 17 (Space Charge &amp; RFQ)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap RFQ bebas kebutuhan vakum tinggi (RFQ tetap menuntut vakum $10^{-7}\text{ mbar}$ untuk cegah lucutan RF).</p>

  </details>

  <details>
  <summary><h3>E. Penggabungan sumber ion, LEBT, RFQ, dan DTL</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan rantai injeksi depan (<em>front-end</em>) sebuah akselerator proton modern.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan rantai injeksi depan (<em>front-end</em>) sebuah akselerator proton modern.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penggabungan sumber ion, LEBT, RFQ, dan DTL</em>.</li><li>Pendalaman materi mengenai integrasi rantai injeksi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melewatkan pencocokan emittance di LEBT sehingga kehilangan berkas besar sebelum mencapai RFQ.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rantai <em>front-end</em> terdiri atas sumber ion (ECR/duoplasmatron), jalur transport energi rendah (LEBT), RFQ, jalur pencocokan energi menengah (MEBT), lalu DTL Alvarez.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Cocokkan parameter Twiss berkas dari LEBT ke mulut RFQ; 2. Jaga panjang MEBT tetap pendek untuk hindari pelebaran bunch; 3. Pantau arus dengan <em>current transformer</em> di tiap tahap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada rantai <em>front-end</em> berarus $40\text{ mA}$: transmisi LEBT $= 95\%$, RFQ $= 94\%$, dan MEBT $= 98\%$. Hitung arus berkas yang berhasil memasuki DTL! <em>Kunci singkat:</em> $40 \times 0{,}95 \times 0{,}94 \times 0{,}98 \approx 35{,}0\text{ mA}$ (efisiensi total $87{,}5\%$). <em>Latihan:</em> Hitung total daya berkas saat mencapai energi $3\text{ MeV}$ di ujung RFQ.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan integrasi rantai injeksi tanpa membahas kendali umpan balik LLRF.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Perbandingan injektor RFQ vs tegangan tinggi Cockcroft-Walton</em> dan mendasari keputusan pada <em>Sumber elektron: katoda termionik dan fotokatoda laser</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 3 &amp; Bab 17 (Space Charge &amp; RFQ)</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pencocokan emittance di LEBT sehingga kehilangan berkas besar sebelum mencapai RFQ.</p>

  </details>

</details>

<details>
<summary><h2>Bab 7: Sumber Partikel (Elektron, Proton, dan Ion)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sumber Partikel (Elektron, Proton, dan Ion) melalui rangkaian materi: Sumber elektron: katoda termionik dan fotokatoda laser, Sumber proton $\text{H}^+$ dan ion negatif $\text{H}^-$, Sumber ion berat ECR (Electron Cyclotron Resonance), Peran pemisahan isotop awal dengan magnet analitik, Emittance awal berkas dan kecerahan (<em>brightness</em>).</p>

  <details>
  <summary><h3>A. Sumber elektron: katoda termionik dan fotokatoda laser</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan arus dan kecerahan (<em>brightness</em>) emisi termionik versus emisi fotoelektrik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan arus dan kecerahan (<em>brightness</em>) emisi termionik versus emisi fotoelektrik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sumber elektron: katoda termionik dan fotokatoda laser</em>.</li><li>Pendalaman materi mengenai sumber elektron dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan katoda termionik standar saat eksperimen membutuhkan pulsa femto- hingga pikodetik ber-kecerahan puncak tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Katoda termionik memancarkan elektron saat dipanaskan ($\sim 1.000^\circ\text{C}$, hukum Richardson-Dushman), cocok untuk berkas kontinu; fotokatoda laser menghasilkan bunch sangat pendek (pikodetik) ber-emittance rendah untuk FEL dan linac riset.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung rapat arus termionik atau hasil kuantum (<em>Quantum Efficiency</em> $QE$); 2. Evaluasi panjang bunch yang diminta; 3. Jaga vakum ultra-tinggi agar fotokatoda tidak teracuni.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah fotokatoda memiliki efisiensi kuantum $QE = 1\%$ pada panjang gelombang laser $\lambda = 266\text{ nm}$ ($E_{foton} \approx 4{,}66\text{ eV}$). Jika pulsa laser berenergi $1{,}0\,\mu\text{J}$ ($\approx 1{,}34\times 10^{12}$ foton), berapa muatan elektron total yang terpancar? <em>Kunci singkat:</em> $N_e = 0{,}01 \times 1{,}34\times 10^{12} = 1{,}34\times 10^{10}$ elektron, atau $Q \approx 2{,}14\text{ nC}$! <em>Latihan:</em> Hitung muatan yang dihasilkan bila $QE$ meningkat menjadi $5\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas sumber elektron dasar tanpa mengulas fisika permukaan semikonduktor Cs2Te.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penggabungan sumber ion, LEBT, RFQ, dan DTL</em>, uraian ini membuka jalan menuju <em>Sumber proton $\text{H}^+$ dan ion negatif $\text{H}^-$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 7 (Emittance &amp; Sources)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan katoda termionik standar saat eksperimen membutuhkan pulsa femto- hingga pikodetik ber-kecerahan puncak tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Sumber proton $\text{H}^+$ dan ion negatif $\text{H}^-$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa banyak siklotron dan sinkrotron injeksi lebih memilih ion $\text{H}^-$ daripada $\text{H}^+$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa banyak siklotron dan sinkrotron injeksi lebih memilih ion $\text{H}^-$ daripada $\text{H}^+$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sumber proton $\text{H}^+$ dan ion negatif $\text{H}^-$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada perbandingan praktis $\text{H}^+$ vs $\text{H}^-$.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira ion $\text{H}^-$ memiliki ikatan elektron sama kuat dengan atom hidrogen ($0{,}75\text{ eV}$ vs $13{,}6\text{ eV}$!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Meski lebih sulit dihasilkan dan rentan pelepasan elektron ekstra, ion $\text{H}^-$ memungkinkan ekstraksi <em>stripping foil</em> $99\%$ di siklotron dan injeksi <em>charge-exchange</em> di sinkrotron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bandingkan kemudahan produksi plasma $\text{H}^+$ vs $\text{H}^-$; 2. Periksa tekanan vakum agar $\text{H}^-$ tak terlucuti dini; 3. Terapkan foil karbon tipis di lokasi ekstraksi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ion $\text{H}^-$ bergerak dalam gas sisa di dalam tangki siklotron dengan panjang bebas rata-rata lucutan $\lambda_{strip} = 500\text{ m}$. Jika total panjang lintasan spiralnya adalah $L = 50\text{ m}$, hitung fraksi ion yang berhasil bertahan ($e^{-L/\lambda_{strip}}$)! <em>Kunci singkat:</em> $e^{-0{,}1} \approx 0{,}905$ ($90{,}5\%$ bertahan, $9{,}5\%$ hilang!). <em>Latihan:</em> Berapa persen bertahan jika vakum diperbaiki $10\times$ sehingga $\lambda_{strip} = 5.000\text{ m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada perbandingan praktis $\text{H}^+$ vs $\text{H}^-$ tanpa membahas kimia permukaan cesium.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Sumber elektron: katoda termionik dan fotokatoda laser</em> dengan penerapan di <em>Sumber ion berat ECR (Electron Cyclotron Resonance)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 7 (Emittance &amp; Sources)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira ion $\text{H}^-$ memiliki ikatan elektron sama kuat dengan atom hidrogen ($0{,}75\text{ eV}$ vs $13{,}6\text{ eV}$!).</p>

  </details>

  <details>
  <summary><h3>C. Sumber ion berat ECR (Electron Cyclotron Resonance)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjelaskan cara memanaskan elektron plasma memakai gelombang mikro untuk melucuti ion bermuatan tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjelaskan cara memanaskan elektron plasma memakai gelombang mikro untuk melucuti ion bermuatan tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sumber ion berat ECR (Electron Cyclotron Resonance)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip ECR.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai massa proton dalam rumus frekuensi resonansi elektron ECR.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada sumber ECR, elektron terperangkap di botol magnetik dan dipanaskan resonan pada $f = eB/(2\pi m_e) \approx 28\text{ GHz/T} \times B$; tumbukan elektron berenergi tinggi menghasilkan ion bermuatan tinggi seperti $\text{Ar}^{8+}$ atau $\text{Pb}^{29+}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan frekuensi gelombang mikro pemanas (mis. $14\text{ GHz}$); 2. Hitung medan resonansi $B_{ECR} = f / 28\text{ GHz}$; 3. Pilih tingkat muatan target memakai magnet pemilah.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Berapa kuat medan magnet resonansi elektron $B_{ECR}$ yang wajib dibentuk di dalam ruang plasma sumber ion ECR berfrekuensi gelombang mikro $18\text{ GHz}$? <em>Kunci singkat:</em> $B_{ECR} = 18 / 28 \approx 0{,}643\text{ T}$. <em>Latihan:</em> Hitung frekuensi gelombang mikro untuk sumber ECR superkonduktor pada $B_{ECR} = 1{,}5\text{ T}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip ECR tanpa mengulas simulasi pemanasan plasma 3D.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Sumber proton $\text{H}^+$ dan ion negatif $\text{H}^-$</em> agar siap dipakai pada analisis <em>Peran pemisahan isotop awal dengan magnet analitik</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 7 (Emittance &amp; Sources)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai massa proton dalam rumus frekuensi resonansi elektron ECR.</p>

  </details>

  <details>
  <summary><h3>D. Peran pemisahan isotop awal dengan magnet analitik</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memastikan hanya spesies ion dan rasio $q/m$ target yang masuk ke akselerator utama.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan hanya spesies ion dan rasio $q/m$ target yang masuk ke akselerator utama.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peran pemisahan isotop awal dengan magnet analitik</em>.</li><li>Pendalaman materi mengenai pemilahan $q/m$ awal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melewatkan seluruh campuran gas dari sumber ion langsung ke siklotron tanpa penyaring magnetik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Keluaran sumber ion mengandung campuran ion pengotor (mis. $\text{N}_2^+, \text{O}^+$); magnet pembelok dipol memisahkan spesies berdasarkan rigiditas magnetik $B\rho = \sqrt{2 m V / q}$ pada tegangan ekstraksi tetap $V$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ekstrak seluruh ion dengan tegangan tetap $V$; 2. Lewatkan ke magnet dipol ber-radius $\rho$; 3. Pasang celah (<em>slit</em>) di titik fokus untuk memblokir spesies tak diinginkan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tegangan ekstraksi tetap $V = 30\text{ kV}$, bandingkan rasio radius lengkung $\rho$ antara ion $\text{H}^+$ ($m = 1\text{ u}, q = 1$) dan $\text{H}_2^+$ ($m = 2\text{ u}, q = 1$)! <em>Kunci singkat:</em> $\rho(\text{H}_2^+)/\rho(\text{H}^+) = \sqrt{2} \approx 1{,}414$ (terpisah jelas sebesar $41{,}4\%$!). <em>Latihan:</em> Bandingkan rasio radius lengkung antara $^{16}\text{O}^+$ dan $^{16}\text{O}^{2+}$ pada tegangan $V$ sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilahan $q/m$ awal tanpa membahas resolusi optika orde dua magnet.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sumber ion berat ECR (Electron Cyclotron Resonance)</em> utuh, parameter di sini diteruskan ke <em>Emittance awal berkas dan kecerahan (<em>brightness</em>)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 7 (Emittance &amp; Sources)</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan seluruh campuran gas dari sumber ion langsung ke siklotron tanpa penyaring magnetik.</p>

  </details>

  <details>
  <summary><h3>E. Emittance awal berkas dan kecerahan (<em>brightness</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengukur kualitas geometris berkas sebagai luas ruang fase $(x, x')$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengukur kualitas geometris berkas sebagai luas ruang fase $(x, x')$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Emittance awal berkas dan kecerahan (<em>brightness</em>)</em>.</li><li>Pendalaman materi mengenai subbab ini memperkenalkan emittance dan Liouville.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membandingkan emittance geometris $\varepsilon$ secara langsung antara berkas $\text{keV}$ dan berkas $\text{GeV}$ tanpa faktor $\beta\gamma$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Emittance geometris $\varepsilon$ mengukur luas elips berkas dalam ruang fase posisi-sudut ($\text{mm}\cdot\text{mrad}$); emittance ternormalisasi $\varepsilon_n = \beta\gamma\varepsilon$ bersifat kekal selama percepatan ideal (teorema Liouville).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur ukuran berkas $\sigma_x$ dan divergensi sudut $\sigma_{x'}$; 2. Hitung $\varepsilon = \sigma_x \sigma_{x'}$; 3. Evaluasi $\varepsilon_n = \beta\gamma\varepsilon$ untuk perbandingan lintas energi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas proton pada $K = 50\text{ keV}$ ($\beta\gamma \approx 0{,}0103$) memiliki emittance geometris $\varepsilon = 100\text{ mm}\cdot\text{mrad}$. Hitung emittance ternormalisasinya $\varepsilon_n$ dan ukuran $\varepsilon$ baru ketika dipercepat ke $K = 50\text{ MeV}$ ($\beta\gamma \approx 0{,}331$)! <em>Kunci singkat:</em> $\varepsilon_n = 1{,}03\text{ mm}\cdot\text{mrad}$; pada $50\text{ MeV}$ menyusut menjadi $\varepsilon = 1{,}03/0{,}331 \approx 3{,}11\text{ mm}\cdot\text{mrad}$ (<em>adiabatic damping</em>!). <em>Latihan:</em> Hitung $\varepsilon$ geometris pada $\beta\gamma = 1{,}0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memperkenalkan emittance dan Liouville tanpa membahas matriks Twiss penuh (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Peran pemisahan isotop awal dengan magnet analitik</em> dan mendasari keputusan pada <em>Matriks transfer ruang fase $(x, x')$ untuk ruang bebas (drift)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 5 &amp; Bab 7 (Emittance &amp; Sources)</p>

  <h4>Kesalahan umum</h4>
  <p>Membandingkan emittance geometris $\varepsilon$ secara langsung antara berkas $\text{keV}$ dan berkas $\text{GeV}$ tanpa faktor $\beta\gamma$.</p>

  </details>

</details>

<details>
<summary><h2>Bab 8: Optika Berkas Dasar (Dipol, Kuadrupol, dan Pemfokusan)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Optika Berkas Dasar (Dipol, Kuadrupol, dan Pemfokusan) melalui rangkaian materi: Matriks transfer ruang fase $(x, x')$ untuk ruang bebas (drift), Lensa magnetik kuadrupol (pendekatan lensa tipis), Sel pemfokusan kuat FODO (Focusing - Drift - Defocusing - Drift), Magnet pembelok dipol dan pembelokan sudut $\theta = L/\rho$, Magnet korektor (steerer) dan penjajaran sumbu berkas.</p>

  <details>
  <summary><h3>A. Matriks transfer ruang fase $(x, x')$ untuk ruang bebas (drift)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung perubahan posisi dan sudut partikel saat melintasi lintasan lurus sepanjang $L$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung perubahan posisi dan sudut partikel saat melintasi lintasan lurus sepanjang $L$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Matriks transfer ruang fase $(x, x')$ untuk ruang bebas (drift)</em>.</li><li>Pendalaman materi mengenai matriks optika linear paraksial.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mencampuradukkan satuan meter dan milimeter saat mengalikan $L$ dan $x'$ (pastikan $1\text{ m} \times 1\text{ mrad} = 1\text{ mm}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pelebaran berkas pada ruang bebas sepanjang $L$ dimodelkan oleh matriks $2\times 2$: $M_{\mathrm{drift}} = \begin{pmatrix} 1 & L \\ 0 & 1 \end{pmatrix}$ sehingga $x_1 = x_0 + L x_0'$ dan $x_1' = x_0'$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tulis vektor awal $(x_0, x_0')^T$; 2. Kalikan matriks $M_{\mathrm{drift}}$; 3. Evaluasi ukuran posisi akhir.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel melintas di $(x_0 = 2\text{ mm}, x_0' = 1{,}5\text{ mrad})$ lalu melewati ruang bebas $L = 4\text{ m}$. Hitung posisi dan sudut akhirnya! <em>Kunci singkat:</em> $x_1 = 2 + (4 \times 1{,}5) = 8\text{ mm}$; $x_1' = 1{,}5\text{ mrad}$ (tetap). <em>Latihan:</em> Hitung determinan matriks $M_{\mathrm{drift}}$ dan jelaskan maknanya bagi teorema Liouville.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas matriks optika linear paraksial tanpa koreksi aberasi non-linear.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Emittance awal berkas dan kecerahan (<em>brightness</em>)</em>, uraian ini membuka jalan menuju <em>Lensa magnetik kuadrupol (pendekatan lensa tipis)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 5 (Linear Beam Optics &amp; FODO)</p>

  <h4>Kesalahan umum</h4>
  <p>Mencampuradukkan satuan meter dan milimeter saat mengalikan $L$ dan $x'$ (pastikan $1\text{ m} \times 1\text{ mrad} = 1\text{ mm}$).</p>

  </details>

  <details>
  <summary><h3>B. Lensa magnetik kuadrupol (pendekatan lensa tipis)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kekuatan pemfokusan kuadrupol $1/f = k L$ untuk memusatkan berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kekuatan pemfokusan kuadrupol $1/f = k L$ untuk memusatkan berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Lensa magnetik kuadrupol (pendekatan lensa tipis)</em>.</li><li>Pendalaman materi mengenai subbab ini memakai pendekatan lensa tipis ($L \ll f$).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap satu lensa kuadrupol mampu memfokuskan berkas secara bersamaan di arah horizontal dan vertikal.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Kuadrupol memiliki gradien medan $g = dB_y/dx$ sehingga $k = g / (B\rho)$. Pada bidang $x$ ia bersifat memfokuskan ($M_F = \begin{pmatrix} 1 & 0 \\ -1/f & 1 \end{pmatrix}$), sedangkan pada bidang $y$ justru mendefokuskan ($+1/f$)!</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $k = g / (B\rho)$; 2. Evaluasi panjang fokus $f = 1/(kL)$; 3. Pasangkan dua kuadrupol saling tegak lurus (doublet) atau tiga (triplet) untuk fokus ganda.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah magnet kuadrupol berpanjang efektif $L = 0{,}25\text{ m}$ dan gradien $g = 12\text{ T/m}$ digunakan pada proton ber-rigiditas $B\rho = 1{,}5\text{ T}\cdot\text{m}$. Hitung $k$ dan panjang fokus $f$! <em>Kunci singkat:</em> $k = 12 / 1{,}5 = 8{,}0\text{ m}^{-2}$; $f = 1 / (8{,}0 \times 0{,}25) = 0{,}50\text{ m}$ ($50\text{ cm}$). <em>Latihan:</em> Hitung panjang fokus $f$ jika gradien diturunkan menjadi $6\text{ T/m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini memakai pendekatan lensa tipis ($L \ll f$) tanpa matriks tebal kosinus/sinus hiperbolik.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Matriks transfer ruang fase $(x, x')$ untuk ruang bebas (drift)</em> dengan penerapan di <em>Sel pemfokusan kuat FODO (Focusing - Drift - Defocusing - Drift)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 5 (Linear Beam Optics &amp; FODO)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap satu lensa kuadrupol mampu memfokuskan berkas secara bersamaan di arah horizontal dan vertikal.</p>

  </details>

  <details>
  <summary><h3>C. Sel pemfokusan kuat FODO (Focusing - Drift - Defocusing - Drift)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membuktikan bagaimana dua lensa berlawanan tanda tetap menghasilkan efek pemfokusan bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membuktikan bagaimana dua lensa berlawanan tanda tetap menghasilkan efek pemfokusan bersih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sel pemfokusan kuat FODO (Focusing - Drift - Defocusing - Drift)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan prinsip dasar FODO.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyimpulkan efek gabungan lensa $+f$ dan $-f$ selalu saling meniadakan menjadi nol.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sama seperti optika cahaya, dua lensa tipis $+f$ dan $-f$ terpisah jarak $d$ memiliki panjang fokus gabungan positif: $1/F_{tot} = 1/f - 1/f + d/f^2 = d/f^2 > 0$ (prinsip AG/FODO).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalikan matriks $M_F M_D M_{DF} M_D$; 2. Periksa syarat kestabilan $|\mathrm{Tr}(M)| < 2$; 3. Evaluasi panjang sel FODO terhadap $f$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dua lensa kuadrupol ($f = +1{,}0\text{ m}$ dan $-1{,}0\text{ m}$) dipisahkan oleh jarak drift $d = 0{,}5\text{ m}$. Hitung panjang fokus bersih $F_{tot}$! <em>Kunci singkat:</em> $1/F_{tot} = 0{,}5 / 1{,}0^2 = 0{,}5\text{ m}^{-1}$, sehingga $F_{tot} = +2{,}0\text{ m}$ (net fokus!). <em>Latihan:</em> Apa yang terjadi bila jarak drift diperbesar melampaui batas kestabilan $d > 2f$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan prinsip dasar FODO tanpa menurunkan fungsi beta Courant-Snyder (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Lensa magnetik kuadrupol (pendekatan lensa tipis)</em> agar siap dipakai pada analisis <em>Magnet pembelok dipol dan pembelokan sudut $\theta = L/\rho$</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 5 (Linear Beam Optics &amp; FODO)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyimpulkan efek gabungan lensa $+f$ dan $-f$ selalu saling meniadakan menjadi nol.</p>

  </details>

  <details>
  <summary><h3>D. Magnet pembelok dipol dan pembelokan sudut $\theta = L/\rho$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung sudut belok dan medan dipol untuk mengarahkan berkas ke ruang target.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut belok dan medan dipol untuk mengarahkan berkas ke ruang target.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Magnet pembelok dipol dan pembelokan sudut $\theta = L/\rho$</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pembelokan ideal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasukkan sudut dalam derajat langsung ke rumus $\theta = BL/(B\rho)$ tanpa konversi ke radian.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di dalam magnet dipol seragam sepanjang lengkung $L$, partikel ber-rigiditas $B\rho$ berbelok sebesar $\theta = L/\rho = \frac{B L}{B\rho}$ radian.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Konversi sudut target ke radian; 2. Hitung integral medan $\int B\,dl = \theta (B\rho)$; 3. Tentukan panjang $L$ sesuai kuat medan $B$ aman.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah jalur berkas proton ($B\rho = 1{,}0\text{ T}\cdot\text{m}$) harus dibelokkan tepat $90^\circ$ ($\pi/2 \approx 1{,}571\text{ rad}$) memakai magnet dipol berpanjang $L = 1{,}2\text{ m}$. Hitung kuat medan magnet $B$ yang dibutuhkan! <em>Kunci singkat:</em> $B = (1{,}571 \times 1{,}0) / 1{,}2 \approx 1{,}31\text{ T}$. <em>Latihan:</em> Hitung kuat medan $B$ jika sudut beloknya hanya $30^\circ$ dengan panjang magnet sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pembelokan ideal tanpa membahas <em>edge focusing</em> dipol miring.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sel pemfokusan kuat FODO (Focusing - Drift - Defocusing - Drift)</em> utuh, parameter di sini diteruskan ke <em>Magnet korektor (steerer) dan penjajaran sumbu berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 5 (Linear Beam Optics &amp; FODO)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasukkan sudut dalam derajat langsung ke rumus $\theta = BL/(B\rho)$ tanpa konversi ke radian.</p>

  </details>

  <details>
  <summary><h3>E. Magnet korektor (steerer) dan penjajaran sumbu berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung sudut koreksi kecil yang diperlukan untuk memusatkan kembali berkas ke tengah pipa vakum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung sudut koreksi kecil yang diperlukan untuk memusatkan kembali berkas ke tengah pipa vakum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Magnet korektor (steerer) dan penjajaran sumbu berkas</em>.</li><li>Pendalaman materi mengenai koreksi orbit lokal sederhana.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menempatkan korektor tanpa membaca BPM di dekatnya sehingga salah arah koreksi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dipol korektor kecil menghasilkan sudut belok miliradian $\Delta\theta = (BL)/(B\rho)$ untuk mengkompensasi salah-penjajaran magnet utama dan medan magnet Bumi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Baca offset posisi berkas pada monitor BPM; 2. Hitung sudut koreksi $\Delta\theta \approx -\Delta x / L_{BPM}$; 3. Atur arus magnet korektor.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah berkas proton ($B\rho = 0{,}5\text{ T}\cdot\text{m}$) menyimpang $+4\text{ mm}$ di BPM yang berjarak $2\text{ m}$ di hilir korektor, berapa sudut koreksi $\Delta\theta$ dan kekuatan integral $\int B\,dl$ yang dibutuhkan? <em>Kunci singkat:</em> $\Delta\theta = -4\text{ mm}/2\text{ m} = -2{,}0\text{ mrad}$; $BL = 0{,}002 \times 0{,}5 = 1{,}0\text{ mT}\cdot\text{m}$. <em>Latihan:</em> Hitung $BL$ bila energi berkas dinaikkan sehingga $B\rho = 2{,}0\text{ T}\cdot\text{m}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas koreksi orbit lokal sederhana tanpa algoritma <em>orbit feedback</em> SVD global.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Magnet pembelok dipol dan pembelokan sudut $\theta = L/\rho$</em> dan mendasari keputusan pada <em>Kebutuhan vakum tinggi ($10^{-6}\text{–}10^{-9}\text{ mbar}$) dalam pipa berkas</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 5 (Linear Beam Optics &amp; FODO)</p>

  <h4>Kesalahan umum</h4>
  <p>Menempatkan korektor tanpa membaca BPM di dekatnya sehingga salah arah koreksi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 9: Sistem Vakum, Pendinginan, dan Catu Daya</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sistem Vakum, Pendinginan, dan Catu Daya melalui rangkaian materi: Kebutuhan vakum tinggi ($10^{-6}\text{–}10^{-9}\text{ mbar}$) dalam pipa berkas, Pompa vakum kasar (roughing) dan pompa vakum tinggi (turbo/ion), Sistem pendinginan air deionisasi pada kumparan magnet dan target, Stabilitas arus catu daya magnet ($\Delta I / I$), Penguatan daya RF dan perlindungan <em>interlock</em> refleksi.</p>

  <details>
  <summary><h3>A. Kebutuhan vakum tinggi ($10^{-6}\text{–}10^{-9}\text{ mbar}$) dalam pipa berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung panjang bebas rata-rata hamburan gas sisa bagi berkas partikel.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung panjang bebas rata-rata hamburan gas sisa bagi berkas partikel.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kebutuhan vakum tinggi ($10^{-6}\text{–}10^{-9}\text{ mbar}$) dalam pipa berkas</em>.</li><li>Pendalaman materi mengenai skala vakum dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan kebutuhan vakum siklotron energi rendah dengan penyimpanan sinkrotron berjam-jam ($10^{-11}\text{ mbar}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Berkas harus berjalan di dalam ruang vakum agar tidak terhambur atau kehilangan muatan akibat tumbukan dengan molekul gas sisa; konversi cepat: $\lambda_{mfp} \propto 1/P$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Evaluasi tekanan vakum $P$ (mbar/Torr); 2. Hitung kerapatan molekul $n = P/(k_B T)$; 3. Cek peluang selamat $e^{-n \sigma L}$ sepanjang lintasan $L$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Pada tekanan $P = 10^{-6}\text{ mbar}$ dan $T = 300\text{ K}$, kerapatan gas sisa sekitar $n \approx 2{,}4\times 10^{16}\text{ m}^{-3}$. Bila penampang lintang tumbukan $\sigma = 10^{-20}\text{ m}^2$ dan panjang lintasan $L = 100\text{ m}$, hitung peluang partikel tidak menumbuk! <em>Kunci singkat:</em> $n\sigma L = 0{,}024$, sehingga peluang selamat $e^{-0{,}024} \approx 97{,}6\%$. <em>Latihan:</em> Hitung peluang selamat jika tekanan diperburuk $100\times$ menjadi $10^{-4}\text{ mbar}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas skala vakum dasar tanpa merancang sistem flensa ConFlat.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Magnet korektor (steerer) dan penjajaran sumbu berkas</em>, uraian ini membuka jalan menuju <em>Pompa vakum kasar (roughing) dan pompa vakum tinggi (turbo/ion)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14 (RF &amp; Vacuum)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan kebutuhan vakum siklotron energi rendah dengan penyimpanan sinkrotron berjam-jam ($10^{-11}\text{ mbar}$).</p>

  </details>

  <details>
  <summary><h3>B. Pompa vakum kasar (roughing) dan pompa vakum tinggi (turbo/ion)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memilih kombinasi pompa yang tepat untuk memompa dari tekanan atmosfer ke vakum operasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih kombinasi pompa yang tepat untuk memompa dari tekanan atmosfer ke vakum operasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pompa vakum kasar (roughing) dan pompa vakum tinggi (turbo/ion)</em>.</li><li>Pendalaman materi mengenai pemilihan tahap pompa.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menjalankan pompa <em>turbomolecular</em> langsung dari tekanan atmosfer sehingga merusak sudu turbin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pompa <em>rotary/scroll</em> menurunkan tekanan dari $1.013\text{ mbar}$ ke $\sim 10^{-2}\text{ mbar}$; pompa <em>turbomolecular</em> atau <em>sputter-ion</em> melanjutkan hingga $10^{-7}\text{–}10^{-10}\text{ mbar}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung volume ruang $V$; 2. Evaluasi laju pemompaan efektif $S$ ($\text{L/s}$); 3. Pastikan laju keluar gas dinding (<em>outgassing</em>) berada di bawah kapasitas pompa.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah tangki siklotron bervolume $V = 200\text{ L}$ dipompa dari $1.000\text{ mbar}$ ke $1\text{ mbar}$ memakai pompa kasar berkecepatan $S = 10\text{ L/s}$. Estimasi waktu pemompaan ideal $t = (V/S)\ln(P_0/P)$! <em>Kunci singkat:</em> $t = (200/10)\ln(1000) \approx 20 \times 6{,}91 \approx 138\text{ s}$ ($\approx 2{,}3$ menit). <em>Latihan:</em> Berapa waktu ideal untuk turun ke $0{,}01\text{ mbar}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemilihan tahap pompa tanpa menghitung konduktansi pipa molekuler Knudsen.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kebutuhan vakum tinggi ($10^{-6}\text{–}10^{-9}\text{ mbar}$) dalam pipa berkas</em> dengan penerapan di <em>Sistem pendinginan air deionisasi pada kumparan magnet dan target</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14 (RF &amp; Vacuum)</p>

  <h4>Kesalahan umum</h4>
  <p>Menjalankan pompa <em>turbomolecular</em> langsung dari tekanan atmosfer sehingga merusak sudu turbin.</p>

  </details>

  <details>
  <summary><h3>C. Sistem pendinginan air deionisasi pada kumparan magnet dan target</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung laju aliran air pendingin untuk membuang panas rugi resistif kumparan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung laju aliran air pendingin untuk membuang panas rugi resistif kumparan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sistem pendinginan air deionisasi pada kumparan magnet dan target</em>.</li><li>Pendalaman materi mengenai neraca termal dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai air keran biasa berkonduktivitas tinggi di dalam saluran kumparan tembaga bertegangan.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju aliran massa air pendingin ditentukan oleh $\dot{m} = P / (c_p \Delta T)$ dengan $c_p = 4.186\text{ J/(kg}\cdot\text{K)}$; air wajib deionisasi (resistivitas tinggi) agar tidak terjadi arus bocor di kumparan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung disipasi daya $P = I^2 R$; 2. Tetapkan kenaikan suhu izin $\Delta T$; 3. Evaluasi debit aliran $Q = \dot{m}/\rho$ ($\text{L/menit}$).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah kumparan magnet siklotron mendisipasikan panas $P = 42\text{ kW}$. Jika kenaikan suhu air pendingin dibatasi $\Delta T = 10^\circ\text{C}$, hitung debit aliran air yang diperlukan ($\text{L/s}$ dan $\text{L/menit}$)! <em>Kunci singkat:</em> $\dot{m} = 42.000 / (4.186 \times 10) \approx 1{,}00\text{ kg/s} = 1{,}0\text{ L/s}$ ($60\text{ L/menit}$). <em>Latihan:</em> Hitung debit aliran bila $\Delta T$ diperketat menjadi $5^\circ\text{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas neraca termal dasar tanpa menghitung rugi gesek tekanan pipa.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pompa vakum kasar (roughing) dan pompa vakum tinggi (turbo/ion)</em> agar siap dipakai pada analisis <em>Stabilitas arus catu daya magnet ($\Delta I / I$)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14 (RF &amp; Vacuum)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai air keran biasa berkonduktivitas tinggi di dalam saluran kumparan tembaga bertegangan.</p>

  </details>

  <details>
  <summary><h3>D. Stabilitas arus catu daya magnet ($\Delta I / I$)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menentukan toleransi riak arus agar pergeseran posisi/energi berkas tetap aman.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menentukan toleransi riak arus agar pergeseran posisi/energi berkas tetap aman.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Stabilitas arus catu daya magnet ($\Delta I / I$)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada spesifikasi catu daya.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan catu daya las industri berriak beberapa persen untuk magnet pemandu berkas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada rezim magnet belum jenuh, $B \propto I$ sehingga pergeseran relatif medan sama dengan $\Delta I / I$; siklotron dan spektrometer menuntut stabilitas $\Delta I / I \sim 10^{-4}\text{–}10^{-5}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan toleransi pergeseran frekuensi/orbit; 2. Terjemahkan ke batas $\Delta I/I$; 3. Pilih catu daya <em>current-regulated</em> berpresisi DCCT.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu magnet siklotron berarus nominal $I = 500\text{ A}$ membutuhkan stabilitas medan $\Delta B/B \le 2\times 10^{-5}$. Berapa batas maksimum riak arus $\Delta I$ yang diizinkan? <em>Kunci singkat:</em> $\Delta I = 500 \times 2\times 10^{-5} = 0{,}01\text{ A}$ ($10\text{ mA}$). <em>Latihan:</em> Berapa batas riak arus untuk magnet kuadrupol berarus $200\text{ A}$ dengan toleransi $10^{-4}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada spesifikasi catu daya tanpa merancang sirkuit filter aktif switching.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sistem pendinginan air deionisasi pada kumparan magnet dan target</em> utuh, parameter di sini diteruskan ke <em>Penguatan daya RF dan perlindungan <em>interlock</em> refleksi</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14 (RF &amp; Vacuum)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan catu daya las industri berriak beberapa persen untuk magnet pemandu berkas.</p>

  </details>

  <details>
  <summary><h3>E. Penguatan daya RF dan perlindungan <em>interlock</em> refleksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung daya RF rongga dari tegangan celah $V$ dan impedansi <em>shunt</em> $R_s$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung daya RF rongga dari tegangan celah $V$ dan impedansi <em>shunt</em> $R_s$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penguatan daya RF dan perlindungan <em>interlock</em> refleksi</em>.</li><li>Pendalaman materi mengenai neraca daya RF rongga.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira menggandakan tegangan percepatan cukup menggandakan daya RF (daya naik $4\times$ lipat!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Daya RF yang terdisipasi di dinding rongga tembaga diberikan oleh $P_{RF} = \frac{V^2}{2 R_s}$; refleksi daya akibat <em>mismatch</em> harus segera memicu <em>interlock</em> untuk melindungi amplifier/klystron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan tegangan celah $V$ dan impedansi shunt $R_s$; 2. Hitung $P_{RF}$; 3. Pantau SWR/refleksi pada <em>directional coupler</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rongga akselerator memiliki impedansi shunt efektif $R_s = 1{,}0\text{ M}\Omega$ dan membutuhkan tegangan celah puncak $V = 100\text{ kV}$. Hitung daya RF minimum yang terdisipasi di dinding rongga! <em>Kunci singkat:</em> $P_{RF} = (10^5)^2 / (2 \times 10^6) = 5.000\text{ W}$ ($5{,}0\text{ kW}$). <em>Latihan:</em> Berapa daya RF bila tegangan celah ingin digandakan menjadi $200\text{ kV}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas neraca daya RF rongga tanpa membahas <em>beam loading</em> arus tinggi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Stabilitas arus catu daya magnet ($\Delta I / I$)</em> dan mendasari keputusan pada <em>Pengukuran arus berkas dengan Faraday Cup</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14 (RF &amp; Vacuum)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira menggandakan tegangan percepatan cukup menggandakan daya RF (daya naik $4\times$ lipat!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 10: Diagnostik Berkas Akselerator Sederhana</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Diagnostik Berkas Akselerator Sederhana melalui rangkaian materi: Pengukuran arus berkas dengan Faraday Cup, Layar fluoresens/sintilator dan pemantauan profil berkas, Pengukuran posisi non-destruktif dengan BPM (Beam Position Monitor), Pengukuran energi berkas dengan waktu terbang (Time-of-Flight), Pengukuran emittance dengan metode <em>pepper-pot</em> dan <em>quadrupole scan</em>.</p>

  <details>
  <summary><h3>A. Pengukuran arus berkas dengan Faraday Cup</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengonversi arus listrik terukur menjadi jumlah partikel per detik yang mengenai target.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengonversi arus listrik terukur menjadi jumlah partikel per detik yang mengenai target.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran arus berkas dengan Faraday Cup</em>.</li><li>Pendalaman materi mengenai pengukuran destruktif Faraday Cup.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mematikan bias negatif suppressor sehingga elektron sekunder lolos dan membuat pembacaan arus menjadi terlalu tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Faraday Cup menangkap seluruh berkas bermuatan dan mengukur arusnya lewat amperemeter presisi; laju partikel adalah $\dot{N} = I / (Z e)$, dengan cincin <em>suppressor</em> tegangan negatif untuk mencegah lolosnya elektron sekunder.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan ketebalan cangkir melebihi jangkauan (<em>range</em>) partikel; 2. Aktifkan bias negatif suppressor; 3. Bagi arus $I$ dengan $Ze$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah Faraday Cup menangkap berkas proton ($Z=1$) dengan arus terukur $I = 16\,\mu\text{A}$. Berapa jumlah proton yang tiba per detik? <em>Kunci singkat:</em> $\dot{N} = (16\times 10^{-6}) / (1{,}6\times 10^{-19}) = 1{,}0 \times 10^{14}$ proton/detik. <em>Latihan:</em> Hitung laju partikel bila berkas tersebut adalah ion $\text{He}^{2+}$ ($Z=2$) berarus $16\,\mu\text{A}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pengukuran destruktif Faraday Cup tanpa membahas <em>current transformer</em> tak-destruktif.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Penguatan daya RF dan perlindungan <em>interlock</em> refleksi</em>, uraian ini membuka jalan menuju <em>Layar fluoresens/sintilator dan pemantauan profil berkas</em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mematikan bias negatif suppressor sehingga elektron sekunder lolos dan membuat pembacaan arus menjadi terlalu tinggi.</p>

  </details>

  <details>
  <summary><h3>B. Layar fluoresens/sintilator dan pemantauan profil berkas</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memvisualisasikan posisi serta lebar berkas menggunakan layar YAG:Ce atau alumina.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvisualisasikan posisi serta lebar berkas menggunakan layar YAG:Ce atau alumina.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Layar fluoresens/sintilator dan pemantauan profil berkas</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pencitraan profil destruktif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyisipkan layar keramik secara kontinu pada berkas berarus tinggi hingga layar retak atau meleleh.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Saat berkas menumbuk layar fluoresens, cahaya tampak dipancarkan dan direkam kamera CCD/CMOS untuk mengukur pusat massa $(\bar{x}, \bar{y})$ dan ukuran $\sigma_x, \sigma_y$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kalibrasi skala piksel terhadap mm dengan tanda fidusial; 2. Sisipkan layar sebentar (<em>intercepting</em>); 3. Lakukan fit profil Gaussian.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika kamera merekam profil berkas berlebar penuh setengah maksimum $\mathrm{FWHM} = 4{,}71\text{ mm}$, hitung simpangan baku Gaussian $\sigma = \mathrm{FWHM}/2{,}355$! <em>Kunci singkat:</em> $\sigma = 4{,}71 / 2{,}355 = 2{,}00\text{ mm}$. <em>Latihan:</em> Berapa persen partikel berada di dalam jendela $\pm 2\sigma$ ($8\text{ mm}$ penuh) pada profil Gaussian?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pencitraan profil destruktif tanpa membahas monitor radiasi sinkrotron.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Pengukuran arus berkas dengan Faraday Cup</em> dengan penerapan di <em>Pengukuran posisi non-destruktif dengan BPM (Beam Position Monitor)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 7 &amp; Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyisipkan layar keramik secara kontinu pada berkas berarus tinggi hingga layar retak atau meleleh.</p>

  </details>

  <details>
  <summary><h3>C. Pengukuran posisi non-destruktif dengan BPM (Beam Position Monitor)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung simpangan posisi berkas dari selisih sinyal tombol elektroda kiri-kanan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung simpangan posisi berkas dari selisih sinyal tombol elektroda kiri-kanan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran posisi non-destruktif dengan BPM (Beam Position Monitor)</em>.</li><li>Pendalaman materi mengenai aproksimasi linear BPM di dekat pusat pipa.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan BPM kapasitif standar untuk membaca posisi berkas DC murni tanpa modulasi pulsa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>BPM tombol mengukur muatan induksi dari berkas berdenyut; posisi horizontal didekati oleh rumus delta-per-sigma: $x \approx k_{BPM} \frac{V_R - V_L}{V_R + V_L}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur amplitudo tegangan induksi elektroda kanan ($V_R$) dan kiri ($V_L$); 2. Normalisasi terhadap jumlahnya; 3. Kalikan konstanta kalibrasi $k_{BPM}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah BPM memiliki konstanta kalibrasi $k_{BPM} = 20\text{ mm}$ dan membaca tegangan $V_R = 1{,}2\text{ V}$, $V_L = 0{,}8\text{ V}$. Hitung posisi berkas $x$! <em>Kunci singkat:</em> $x = 20 \times (1{,}2 - 0{,}8)/(1{,}2 + 0{,}8) = 20 \times (0{,}4/2{,}0) = +4{,}0\text{ mm}$ (ke kanan). <em>Latihan:</em> Hitung $x$ apabila $V_R = 0{,}9\text{ V}$ dan $V_L = 1{,}1\text{ V}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas aproksimasi linear BPM di dekat pusat pipa tanpa koreksi non-linear sudut luar.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Layar fluoresens/sintilator dan pemantauan profil berkas</em> agar siap dipakai pada analisis <em>Pengukuran energi berkas dengan waktu terbang (Time-of-Flight)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 7 &amp; Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan BPM kapasitif standar untuk membaca posisi berkas DC murni tanpa modulasi pulsa.</p>

  </details>

  <details>
  <summary><h3>D. Pengukuran energi berkas dengan waktu terbang (Time-of-Flight)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kecepatan $\beta$ dan energi kinetik partikel dari selisih waktu dua detektor pick-up.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kecepatan $\beta$ dan energi kinetik partikel dari selisih waktu dua detektor pick-up.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran energi berkas dengan waktu terbang (Time-of-Flight)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada pengukuran TOF non-destruktif.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengabaikan kalibrasi panjang kabel koaksial yang menunda sinyal antar-pick-up.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan dua pick-up terpisah jarak diketahui $L$, kecepatan adalah $v = L/\Delta t$ sehingga $\beta = L/(c\Delta t)$ dan energi dihitung lewat $\gamma = 1/\sqrt{1-\beta^2}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur jarak akurat $L$ antar-sensor; 2. Catat selisih waktu puncak sinyal $\Delta t$; 3. Evaluasi $\beta$ dan konversi ke energi kinetik $K = (\gamma - 1)mc^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah bunch proton melintasi dua pick-up berjarak $L = 3{,}0\text{ m}$ dengan selisih waktu $\Delta t = 50\text{ ns}$. Hitung kecepatan $\beta$ dan estimasi energi kinetik klasiknya ($K \approx \frac{1}{2}mv^2$)! <em>Kunci singkat:</em> $v = 3{,}0 / (50\times 10^{-9}) = 6\times 10^7\text{ m/s}$ ($\beta = 0{,}20$); $K \approx \frac{1}{2}(938)(0{,}20)^2 \approx 18{,}8\text{ MeV}$. <em>Latihan:</em> Hitung selisih waktu $\Delta t$ bila berkas proton dipercepat ke $\beta = 0{,}50$ pada jarak sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada pengukuran TOF non-destruktif tanpa koreksi ketidakpastian jam pikodetik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pengukuran posisi non-destruktif dengan BPM (Beam Position Monitor)</em> utuh, parameter di sini diteruskan ke <em>Pengukuran emittance dengan metode <em>pepper-pot</em> dan <em>quadrupole scan</em></em>. <em>Sumber:</em> Leo, W. R. (1994), <em>Techniques for Nuclear and Particle Physics Experiments</em>, ed. 2, Springer, <a href="https://catalogue.library.cern/literature/f4ae1-9cr93">katalog CERN</a>, Bab 10</p>

  <h4>Kesalahan umum</h4>
  <p>Mengabaikan kalibrasi panjang kabel koaksial yang menunda sinyal antar-pick-up.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran emittance dengan metode <em>pepper-pot</em> dan <em>quadrupole scan</em></h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami prinsip menentukan luas ruang fase $(x, x')$ dari variasi ukuran berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prinsip menentukan luas ruang fase $(x, x')$ dari variasi ukuran berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran emittance dengan metode <em>pepper-pot</em> dan <em>quadrupole scan</em></em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan intuisi pengukuran emittance.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengambil titik ukuran berkas minimum $\sigma_{min}$ di satu posisi saja tanpa mengukur sudut divergensi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pada <em>quadrupole scan</em>, kuat lensa kuadrupol diubah sambil merekam lebar berkas $\sigma_x^2(k)$ di layar hilir; bentuk parabolanya menentukan tiga parameter Twiss dan emittance $\varepsilon$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Sapu arus kuadrupol melewati titik fokus minimum; 2. Plot $\sigma_x^2$ terhadap kekuatan fokus $kL$; 3. Lakukan fit parabola untuk mengekstrak $\varepsilon$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah berkas melewati celah kolimator <em>pepper-pot</em> berlubang $0{,}2\text{ mm}$ dan menghasilkan spot berlebar $\sigma = 2{,}2\text{ mm}$ pada layar berjarak $L = 1{,}0\text{ m}$, estimasi divergensi sudut maksimum berkas ($\theta \approx \Delta x / L$)! <em>Kunci singkat:</em> $\theta \approx 2{,}0\text{ mm} / 1.000\text{ mm} = 2{,}0\text{ mrad}$. <em>Latihan:</em> Berapa estimasi emittance geometrisnya bila jari-jari berkas di pelat awal adalah $3{,}0\text{ mm}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan intuisi pengukuran emittance tanpa menurunkan persamaan matriks fit Twiss lengkap.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengukuran energi berkas dengan waktu terbang (Time-of-Flight)</em> dan mendasari keputusan pada <em>Kehilangan energi partikel bermuatan (persamaan Bethe-Bloch)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 7 &amp; Bab 24 (Beam Diagnostics)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengambil titik ukuran berkas minimum $\sigma_{min}$ di satu posisi saja tanpa mengukur sudut divergensi.</p>

  </details>

</details>

<details>
<summary><h2>Bab 11: Interaksi Berkas dengan Target dan Produksi Isotop</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Interaksi Berkas dengan Target dan Produksi Isotop melalui rangkaian materi: Kehilangan energi partikel bermuatan (persamaan Bethe-Bloch), Produksi isotop medis $^{18}\text{F}$ dengan reaksi $^{18}\text{O}(p,n)^{18}\text{F}$, Pemanasan target dan daya batas termal pada jendela berkas (<em>beam window</em>), Radiasi bremsstrahlung dan produksi sinar-X pada akselerator elektron, Pengelolaan panas target dump (<em>beam dump</em>) dan aktivasi residu.</p>

  <details>
  <summary><h3>A. Kehilangan energi partikel bermuatan (persamaan Bethe-Bloch)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami mengapa partikel berat melepaskan puncak energi terbesar tepat sebelum berhenti (puncak Bragg).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami mengapa partikel berat melepaskan puncak energi terbesar tepat sebelum berhenti (puncak Bragg).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Kehilangan energi partikel bermuatan (persamaan Bethe-Bloch)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep daya henti dan puncak Bragg.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira berkas proton menyetor energi paling besar tepat saat pertama masuk permukaan kulit.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Laju kehilangan energi linier ($-dE/dx$, daya henti) berbanding terbalik dengan $\beta^2$ pada energi rendah-menengah sehingga makin partikel melambat, deposisi energinya melonjak tajam membentuk puncak Bragg.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jenis partikel dan material target; 2. Gunakan tabel NIST/SRIM untuk daya henti $S(E)$; 3. Integrasikan untuk mencari jangkauan total (<em>range</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah berkas proton $10\text{ MeV}$ memiliki jangkauan sekitar $1{,}2\text{ mm}$ di dalam air. Estimasi daya henti rata-rata $-dE/dx$ sepanjang lintasan tersebut! <em>Kunci singkat:</em> $10\text{ MeV} / 1{,}2\text{ mm} \approx 8{,}33\text{ MeV/mm}$ ($83{,}3\text{ keV/}\mu\text{m}$ di sekitar akhir jangkauan jauh lebih tinggi!). <em>Latihan:</em> Mengapa puncak Bragg sangat menguntungkan bagi terapi kanker dibanding sinar-X konvensional?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep daya henti dan puncak Bragg tanpa menurunkan koreksi densitas Fermi penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran emittance dengan metode <em>pepper-pot</em> dan <em>quadrupole scan</em></em>, uraian ini membuka jalan menuju <em>Produksi isotop medis $^{18}\text{F}$ dengan reaksi $^{18}\text{O}(p,n)^{18}\text{F}$</em>. <em>Sumber:</em> Particle Data Group (2024), <em>Review of Particle Physics</em>, LBNL/PDG, <a href="https://ccwww.kek.jp/pdg/2025/reviews/rpp2024-rev-rpp-intro.pdf">tautan PDG</a>, Passage of Particles Through Matter</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira berkas proton menyetor energi paling besar tepat saat pertama masuk permukaan kulit.</p>

  </details>

  <details>
  <summary><h3>B. Produksi isotop medis $^{18}\text{F}$ dengan reaksi $^{18}\text{O}(p,n)^{18}\text{F}$</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung energi ambang reaksi nuklir dan aktivitas saturasi produksi radioisotop.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung energi ambang reaksi nuklir dan aktivitas saturasi produksi radioisotop.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Produksi isotop medis $^{18}\text{F}$ dengan reaksi $^{18}\text{O}(p,n)^{18}\text{F}$</em>.</li><li>Pendalaman materi mengenai kinetika produksi isotop dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melakukan iradiasi terlalu lama (mis. $10\,T_{1/2}$) dengan harapan aktivitas terus naik linier.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Reaksi endotermik memiliki nilai $Q$ negatif sehingga memerlukan energi proton di atas energi ambang $E_{th} = |Q|(1 + m_p/m_{target})$; aktivitas selama iradiasi mengikuti $A(t) = A_{sat}(1 - e^{-\lambda t})$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa ambang reaksi ($E_{th} \approx 2{,}57\text{ MeV}$ untuk $^{18}\text{O}(p,n)^{18}\text{F}$); 2. Hitung konstanta peluruhan $\lambda = \ln 2 / T_{1/2}$; 3. Evaluasi fraksi saturasi $(1 - e^{-\lambda t})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Isotop $^{18}\text{F}$ memiliki waktu paruh $T_{1/2} = 109{,}8$ menit. Jika target diiradiasi tepat selama $1$ waktu paruh ($t = 109{,}8$ menit), berapa persen aktivitas saturasi $A_{sat}$ yang dicapai? <em>Kunci singkat:</em> $1 - e^{-\ln 2} = 0{,}50$ ($50\%$). <em>Latihan:</em> Berapa persen aktivitas saturasi yang tercapai jika iradiasi berlangsung selama $2$ waktu paruh?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kinetika produksi isotop dasar tanpa perancangan kimia target $\text{H}_2^{18}\text{O}$ bertekanan.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Kehilangan energi partikel bermuatan (persamaan Bethe-Bloch)</em> dengan penerapan di <em>Pemanasan target dan daya batas termal pada jendela berkas (<em>beam window</em>)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 (Radiation Interactions)</p>

  <h4>Kesalahan umum</h4>
  <p>Melakukan iradiasi terlalu lama (mis. $10\,T_{1/2}$) dengan harapan aktivitas terus naik linier.</p>

  </details>

  <details>
  <summary><h3>C. Pemanasan target dan daya batas termal pada jendela berkas (<em>beam window</em>)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kenaikan suhu jendela tipis titanium/aluminium saat ditembus berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kenaikan suhu jendela tipis titanium/aluminium saat ditembus berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pemanasan target dan daya batas termal pada jendela berkas (<em>beam window</em>)</em>.</li><li>Pendalaman materi mengenai anggaran daya foil.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memfokuskan seluruh arus berkas menjadi satu titik jarum pada jendela foil.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Jendela pemisah vakum-target menyerap sebagian kecil energi berkas ($\Delta E \approx (dE/dx)\cdot t$); panas yang tersimpan harus segera dibuang oleh konduksi/aliran pendingin agar jendela tidak meleleh.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung kehilangan energi $\Delta E$ di jendela tipis; 2. Kalikan dengan arus berkas $I$ untuk daya panas $P_w = I \cdot \Delta E$; 3. Evaluasi kerapatan daya ($\text{W/cm}^2$) terhadap batas leleh.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah jendela foil titanium menahan berkas proton $I = 50\,\mu\text{A}$ yang menyetor kehilangan energi $\Delta E = 0{,}4\text{ MeV}$ di dalam foil. Hitung daya panas di foil! <em>Kunci singkat:</em> $P_w = 50\times 10^{-6} \times 0{,}4\times 10^6 = 20\text{ W}$. <em>Latihan:</em> Jika berkas difokuskan terlalu sempit menjadi luas $0{,}2\text{ cm}^2$, berapa kerapatan daya panasnya ($\text{W/cm}^2$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas anggaran daya foil tanpa simulasi FEM tegangan termal.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Produksi isotop medis $^{18}\text{F}$ dengan reaksi $^{18}\text{O}(p,n)^{18}\text{F}$</em> agar siap dipakai pada analisis <em>Radiasi bremsstrahlung dan produksi sinar-X pada akselerator elektron</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a></p>

  <h4>Kesalahan umum</h4>
  <p>Memfokuskan seluruh arus berkas menjadi satu titik jarum pada jendela foil.</p>

  </details>

  <details>
  <summary><h3>D. Radiasi bremsstrahlung dan produksi sinar-X pada akselerator elektron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membandingkan mekanisme produksi sinar-X target logam berat terhadap berkas proton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membandingkan mekanisme produksi sinar-X target logam berat terhadap berkas proton.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Radiasi bremsstrahlung dan produksi sinar-X pada akselerator elektron</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prinsip produksi bremsstrahlung.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan target bernomor atom rendah seperti plastik saat merancang sumber foton sinar-X energi tinggi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elektron berenergi $\text{MeV}$ yang direm inti bermuatan $Z$ memancarkan foton <em>bremsstrahlung</em> spektrum kontinu dengan efisiensi sebanding $Z \cdot E$; inilah prinsip dasar linac radioterapi medis.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan pendekatan efisiensi $\eta \approx 10^{-3} Z E\,(\text{MeV})$ (untuk $E$ rendah-menengah); 2. Pilih target ber-$Z$ tinggi (tungsten $Z=74$); 3. Rancang kolimator untuk membentuk berkas terapi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bandingkan kira-kira perbandingan efisiensi produksi bremsstrahlung relatif pada target tungsten ($Z=74$) vs aluminium ($Z=13$) untuk elektron pada energi sama! <em>Kunci singkat:</em> $74 / 13 \approx 5{,}7\times$ lebih efisien pada tungsten. <em>Latihan:</em> Mengapa proton berenergi $10\text{ MeV}$ hampir tidak menghasilkan bremsstrahlung dibanding elektron $10\text{ MeV}$ (skala $1/m^2$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prinsip produksi bremsstrahlung tanpa menghitung spektrum Schiff penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pemanasan target dan daya batas termal pada jendela berkas (<em>beam window</em>)</em> utuh, parameter di sini diteruskan ke <em>Pengelolaan panas target dump (<em>beam dump</em>) dan aktivasi residu</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 (Radiation Interactions)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan target bernomor atom rendah seperti plastik saat merancang sumber foton sinar-X energi tinggi.</p>

  </details>

  <details>
  <summary><h3>E. Pengelolaan panas target dump (<em>beam dump</em>) dan aktivasi residu</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memastikan penghentian berkas yang aman baik secara termal maupun proteksi radiasi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memastikan penghentian berkas yang aman baik secara termal maupun proteksi radiasi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengelolaan panas target dump (<em>beam dump</em>) dan aktivasi residu</em>.</li><li>Pendalaman materi mengenai prinsip beam dump.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memasuki ruang target segera setelah berkas dimatikan tanpa memeriksa paparan radiasi aktivasi sisa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Setiap akselerator wajib memiliki <em>beam dump</em> berkapasitas panas tinggi (tembaga/grafit berpendingin air) yang juga dirancang meminimalkan aktivasi radioisotop berumur panjang.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya berkas penuh $P = I \cdot E$; 2. Pilih material ber-konduktivitas termal tinggi dan rendah aktivasi; 3. Sediakan waktu pendinginan (<em>cool-down</em>) sebelum perawatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah beam dump harus menghentikan berkas proton $10\text{ MeV}$ berarus $200\,\mu\text{A}$ secara kontinu. Hitung daya termal total yang harus diserap sistem pendingin dump! <em>Kunci singkat:</em> $P = 200\times 10^{-6} \times 10\times 10^6 = 2.000\text{ W}$ ($2{,}0\text{ kW}$). <em>Latihan:</em> Hitung laju aliran air pendingin jika $\Delta T$ diizinkan sebesar $10^\circ\text{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip beam dump tanpa merancang sistem pembuangan limbah radioaktif.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Radiasi bremsstrahlung dan produksi sinar-X pada akselerator elektron</em> dan mendasari keputusan pada <em>Jenis radiasi sekunder: neutron cepat, gamma, dan sinar-X</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 (Radiation Interactions)</p>

  <h4>Kesalahan umum</h4>
  <p>Memasuki ruang target segera setelah berkas dimatikan tanpa memeriksa paparan radiasi aktivasi sisa.</p>

  </details>

</details>

<details>
<summary><h2>Bab 12: Keselamatan Radiasi dan Perisai Akselerator</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Keselamatan Radiasi dan Perisai Akselerator melalui rangkaian materi: Jenis radiasi sekunder: neutron cepat, gamma, dan sinar-X, Perhitungan perisai dasar dengan hukum atenuasi dan HVL/TVL, Hukum kuadrat terbalik untuk jarak aman paparan, Sistem <em>interlock</em> pintu, lampu peringatan, dan prosedur ALARA, Pengukuran radiasi residu dan pemantauan area.</p>

  <details>
  <summary><h3>A. Jenis radiasi sekunder: neutron cepat, gamma, dan sinar-X</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengidentifikasi sumber bahaya radiasi utama di sekitar ruang siklotron dan linac.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengidentifikasi sumber bahaya radiasi utama di sekitar ruang siklotron dan linac.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Jenis radiasi sekunder: neutron cepat, gamma, dan sinar-X</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada konsep bahaya radiasi sekunder.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira perisai timbal tipis yang cukup untuk sinar-X juga aman memblokir neutron cepat siklotron.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Operasi siklotron proton menghasilkan neutron cepat dari reaksi $(p,n)$ serta foton gamma; akselerator elektron menghasilkan foton <em>bremsstrahlung</em> dan neutron foto pada energi $> 10\text{ MeV}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Petakan energi dan arus berkas primer; 2. Identifikasi reaksi penghasil radiasi sekunder; 3. Pisahkan perlindungan untuk foton ($Z$ tinggi) dan neutron ($Z$ rendah/kaya hidrogen).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Mengapa dinding beton tebal atau polietilen berboron dipakai sebagai perisai neutron cepat di sekitar siklotron, bukan lembaran timbal tipis? <em>Kunci singkat:</em> Neutron harus diperlambat oleh inti ringan (hidrogen) terlebih dahulu sebelum diserap; timbal hanya efisien untuk foton gamma/sinar-X! <em>Latihan:</em> Berapa energi ambang fotoneutron tipikal pada target tembaga/tungsten ($\sim 8\text{–}10\text{ MeV}$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada konsep bahaya radiasi sekunder tanpa melakukan simulasi Monte Carlo MCNP/FLUKA.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengelolaan panas target dump (<em>beam dump</em>) dan aktivasi residu</em>, uraian ini membuka jalan menuju <em>Perhitungan perisai dasar dengan hukum atenuasi dan HVL/TVL</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 &amp; Bab 20 (Shielding &amp; Safety)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira perisai timbal tipis yang cukup untuk sinar-X juga aman memblokir neutron cepat siklotron.</p>

  </details>

  <details>
  <summary><h3>B. Perhitungan perisai dasar dengan hukum atenuasi dan HVL/TVL</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung ketebalan dinding perisai menggunakan nilai <em>Half-Value Layer</em> (HVL) dan <em>Tenth-Value Layer</em> (TVL).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung ketebalan dinding perisai menggunakan nilai <em>Half-Value Layer</em> (HVL) dan <em>Tenth-Value Layer</em> (TVL).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Perhitungan perisai dasar dengan hukum atenuasi dan HVL/TVL</em>.</li><li>Pendalaman materi mengenai perisai garis lurus satu dimensi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan nilai TVL sinar-X $100\text{ kV}$ untuk merancang perisai linac $18\text{ MV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Intensitas radiasi meluruh eksponensial melewati perisai: $I(x) = I_0 2^{-x/\mathrm{HVL}} = I_0 10^{-x/\mathrm{TVL}}$, dengan hubungan $\mathrm{TVL} \approx 3{,}32\,\mathrm{HVL}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan laju dosis awal $I_0$ dan batas dosis izin $I_{batas}$; 2. Hitung jumlah TVL = $\log_{10}(I_0/I_{batas})$; 3. Kalikan dengan tebal TVL material.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Suatu dinding beton memiliki $\mathrm{TVL} = 30\text{ cm}$ untuk foton tertentu. Jika laju dosis harus diturunkan dari $1.000\text{ mSv/jam}$ menjadi $1\text{ mSv/jam}$ (faktor $1.000 = 10^3$), berapa ketebalan beton minimum yang dibutuhkan? <em>Kunci singkat:</em> $3 \times 30 = 90\text{ cm}$. <em>Latihan:</em> Berapa ketebalan dinding beton jika faktor atenuasi yang diminta adalah $10^4$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perisai garis lurus satu dimensi tanpa koreksi <em>build-up factor</em> kompleks.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Jenis radiasi sekunder: neutron cepat, gamma, dan sinar-X</em> dengan penerapan di <em>Hukum kuadrat terbalik untuk jarak aman paparan</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 &amp; Bab 20 (Shielding &amp; Safety)</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan nilai TVL sinar-X $100\text{ kV}$ untuk merancang perisai linac $18\text{ MV}$.</p>

  </details>

  <details>
  <summary><h3>C. Hukum kuadrat terbalik untuk jarak aman paparan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung penurunan laju dosis ketika menjauhi sumber radiasi titik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung penurunan laju dosis ketika menjauhi sumber radiasi titik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Hukum kuadrat terbalik untuk jarak aman paparan</em>.</li><li>Pendalaman materi mengenai subbab ini berlaku bagi sumber titik.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyangka menggandakan jarak hanya memotong laju dosis separuhnya (seharusnya menjadi seperempatnya!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Di udara terbuka dari sumber titik, laju dosis menurun sebanding kebalikan kuadrat jarak: $D_2 = D_1 (r_1 / r_2)^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Ukur laju dosis pada jarak acuan $r_1$; 2. Tentukan jarak baru $r_2$; 3. Evaluasi $(r_1/r_2)^2$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah detektor mencatat laju dosis $18\text{ mSv/jam}$ pada jarak $1{,}0\text{ m}$ dari target aktif. Berapa laju dosis pada jarak $3{,}0\text{ m}$? <em>Kunci singkat:</em> $18 \times (1/3)^2 = 2{,}0\text{ mSv/jam}$. <em>Latihan:</em> Berapa jarak minimum agar laju dosis turun menjadi $0{,}5\text{ mSv/jam}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini berlaku bagi sumber titik tanpa hamburan dinding ruangan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Perhitungan perisai dasar dengan hukum atenuasi dan HVL/TVL</em> agar siap dipakai pada analisis <em>Sistem <em>interlock</em> pintu, lampu peringatan, dan prosedur ALARA</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 &amp; Bab 20 (Shielding &amp; Safety)</p>

  <h4>Kesalahan umum</h4>
  <p>Menyangka menggandakan jarak hanya memotong laju dosis separuhnya (seharusnya menjadi seperempatnya!).</p>

  </details>

  <details>
  <summary><h3>D. Sistem <em>interlock</em> pintu, lampu peringatan, dan prosedur ALARA</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menerapkan sistem keselamatan berlapis (<em>defense in depth</em>) pada fasilitas akselerator.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan sistem keselamatan berlapis (<em>defense in depth</em>) pada fasilitas akselerator.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sistem <em>interlock</em> pintu, lampu peringatan, dan prosedur ALARA</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada prosedur keselamatan dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memintas (<em>bypass</em>) sakelar interlock pintu demi mempercepat pengujian kalibrasi.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip ALARA (<em>As Low As Reasonably Achievable</em>) bertumpu pada tiga kendali (waktu, jarak, perisai) ditambah <em>interlock</em> keras yang langsung mematikan RF/sumber ion bila pintu ruang bunker terbuka.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji seluruh sakelar interlock pintu sebelum penyalaan berkas; 2. Lakukan <em>search-and-secure</em> visual di dalam bunker; 3. Pantau dosimeter personal dan area secara kontinu.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Seorang teknisi harus bekerja di dekat target yang memiliki laju dosis $400\,\mu\text{Sv/jam}$. Jika batas paparan harian yang ditetapkan prosedur lokal adalah $100\,\mu\text{Sv}$, berapa menit waktu kerja maksimum yang diizinkan? <em>Kunci singkat:</em> $100 / 400 = 0{,}25\text{ jam} = 15\text{ menit}$. <em>Latihan:</em> Berapa waktu kerja maksimum bila teknisi mundur $2\times$ lebih jauh (dosis turun $4\times$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada prosedur keselamatan dasar tanpa menggantikan regulasi nasional BAPETEN.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Hukum kuadrat terbalik untuk jarak aman paparan</em> utuh, parameter di sini diteruskan ke <em>Pengukuran radiasi residu dan pemantauan area</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 &amp; Bab 20 (Shielding &amp; Safety)</p>

  <h4>Kesalahan umum</h4>
  <p>Memintas (<em>bypass</em>) sakelar interlock pintu demi mempercepat pengujian kalibrasi.</p>

  </details>

  <details>
  <summary><h3>E. Pengukuran radiasi residu dan pemantauan area</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan detektor survei foton (ion chamber/GM) dari detektor neutron (rem ball).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan detektor survei foton (ion chamber/GM) dari detektor neutron (rem ball).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengukuran radiasi residu dan pemantauan area</em>.</li><li>Pendalaman materi mengenai pemantauan operasional dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengandalkan GM counter biasa untuk mengukur dosis ekuivalen neutron cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemantauan ruang bunker memakai <em>area radiation monitor</em> waktu nyata untuk foton dan neutron; surveymeter portable wajib diverifikasi kalibrasi tahunannya sebelum digunakan masuk.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa status monitor area sebelum membuka pintu; 2. Gunakan surveymeter sesuai jenis radiasi; 3. Catat nilai dosis masuk dalam log keselamatan.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah ruang akselerator memiliki dua isotop residu dominan dengan waktu paruh $20\text{ menit}$ dan $2\text{ jam}$. Setelah $2\text{ jam}$ pendinginan, berapa fraksi sisa aktivitas masing-masing? <em>Kunci singkat:</em> Isotop $20\text{ mnt}$ ($6\,T_{1/2}$): $1/2^6 \approx 1{,}56\%$; isotop $2\text{ jam}$ ($1\,T_{1/2}$): $50\%$. <em>Latihan:</em> Berapa jam pendinginan agar isotop $2\text{ jam}$ turun di bawah $12{,}5\%$ ($1/8$)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas pemantauan operasional dasar tanpa mengulas spektrometri gamma HPGe.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Sistem <em>interlock</em> pintu, lampu peringatan, dan prosedur ALARA</em> dan mendasari keputusan pada <em>Siklotron produksi radiofarmaka (PET)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2 &amp; Bab 20 (Shielding &amp; Safety)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan GM counter biasa untuk mengukur dosis ekuivalen neutron cepat.</p>

  </details>

</details>

<details>
<summary><h2>Bab 13: Akselerator Kompak di Rumah Sakit dan Industri</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Akselerator Kompak di Rumah Sakit dan Industri melalui rangkaian materi: Siklotron produksi radiofarmaka (PET), Linac radioterapi medis ($6\text{–}18\text{ MV}$) dan kepala kolimator MLC, Sterilisasi berkas elektron (<em>e-beam</em>) dan modifikasi polimer, Analisis material ion (<em>IBA</em>: RBS, PIXE, dan implantasi ion), Radiografi kargo dan pemeriksaan keamanan non-destruktif.</p>

  <details>
  <summary><h3>A. Siklotron produksi radiofarmaka (PET)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan kebutuhan energi, target, dan ruang <em>hot-cell</em> produksi FDG.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan kebutuhan energi, target, dan ruang <em>hot-cell</em> produksi FDG.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Siklotron produksi radiofarmaka (PET)</em>.</li><li>Pendalaman materi mengenai peran siklotron medis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membangun fasilitas produksi $^{15}\text{O}$ ($T_{1/2} = 2$ menit) jauh dari ruang pemindai PET.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklotron PET komersial beroperasi pada $11\text{–}18\text{ MeV}$ untuk menghasilkan isotop pemancar positron berumur pendek ($^{18}\text{F}, ^{11}\text{C}, ^{13}\text{N}, ^{15}\text{O}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih energi proton sesuai reaksi target; 2. Integrasikan perisai mandiri (<em>self-shielded</em>) bila ruang terbatas; 3. Salurkan isotop cair ke <em>hot-cell</em> sintesis otomatis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Karena $^{11}\text{C}$ memiliki waktu paruh hanya $20{,}4$ menit, berapa persen aktivitas yang tersisa setelah $1$ jam pengiriman/sintesis? <em>Kunci singkat:</em> $60/20{,}4 \approx 2{,}94$ waktu paruh $\implies 2^{-2{,}94} \approx 13{,}0\%$ tersisa! <em>Latihan:</em> Bandingkan persentase tersisa setelah $1$ jam untuk $^{18}\text{F}$ ($T_{1/2} = 109{,}8$ menit).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas peran siklotron medis tanpa menguraikan sintesis kimia radiotracer.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Pengukuran radiasi residu dan pemantauan area</em>, uraian ini membuka jalan menuju <em>Linac radioterapi medis ($6\text{–}18\text{ MV}$) dan kepala kolimator MLC</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Applications)</p>

  <h4>Kesalahan umum</h4>
  <p>Membangun fasilitas produksi $^{15}\text{O}$ ($T_{1/2} = 2$ menit) jauh dari ruang pemindai PET.</p>

  </details>

  <details>
  <summary><h3>B. Linac radioterapi medis ($6\text{–}18\text{ MV}$) dan kepala kolimator MLC</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami alur pembangkitan berkas foton dan elektron di gantry rumah sakit.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami alur pembangkitan berkas foton dan elektron di gantry rumah sakit.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Linac radioterapi medis ($6\text{–}18\text{ MV}$) dan kepala kolimator MLC</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip perangkat keras linac medis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira linac medis $18\text{ MV}$ memancarkan foton monokromatik tunggal $18\text{ MeV}$ (spektrumnya kontinu dengan rata-rata $\sim 6\text{ MeV}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Linac medis kompak dipasang di <em>gantry</em> berputar $360^\circ$, mempercepat elektron hingga $6\text{–}18\text{ MeV}$ menuju target tungsten untuk terapi sinar-X atau langsung difokuskan untuk terapi elektron permukaan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Percepat elektron di panduan gelombang $S$-band; 2. Arahkan ke target sinar-X (atau <em>scattering foil</em>); 3. Bentuk dosis presisi memakai <em>Multi-Leaf Collimator</em> (MLC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah linac radioterapi menghasilkan laju dosis keluaran $600\text{ MU/menit}$ ($1\text{ MU} = 1\text{ cGy}$ di titik kalibrasi), berapa detik waktu penyinaran untuk memberikan dosis fraksi $2{,}0\text{ Gy}$ ($200\text{ cGy}$)? <em>Kunci singkat:</em> $200 / (600/60) = 20$ detik. <em>Latihan:</em> Hitung waktu penyinaran bila laju dosis dinaikkan menjadi $1.200\text{ MU/menit}$ (mode <em>flattening filter free</em>).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip perangkat keras linac medis tanpa menyusun protokol dosimetri klinis.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Siklotron produksi radiofarmaka (PET)</em> dengan penerapan di <em>Sterilisasi berkas elektron (<em>e-beam</em>) dan modifikasi polimer</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Applications)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira linac medis $18\text{ MV}$ memancarkan foton monokromatik tunggal $18\text{ MeV}$ (spektrumnya kontinu dengan rata-rata $\sim 6\text{ MeV}$).</p>

  </details>

  <details>
  <summary><h3>C. Sterilisasi berkas elektron (<em>e-beam</em>) dan modifikasi polimer</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung dosis serap industri (kGy) untuk sterilisasi alat kesehatan dan taut-silang plastik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung dosis serap industri (kGy) untuk sterilisasi alat kesehatan dan taut-silang plastik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Sterilisasi berkas elektron (<em>e-beam</em>) dan modifikasi polimer</em>.</li><li>Pendalaman materi mengenai kapasitas e-beam industri.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memakai berkas elektron $1\text{ MeV}$ untuk mensterilkan palet produk tebal (penetrasi $1\text{ MeV}$ hanya beberapa mm).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Elektron energi $1\text{–}10\text{ MeV}$ dipakai secara kontinu untuk mensterilkan alat medis (dosis tipikal $25\text{ kGy}$) atau memperkuat isolasi kabel lewat taut-silang (<em>cross-linking</em>).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung daya berkas $P = I \cdot E$; 2. Evaluasi laju produksi massa $\dot{m} = \eta P / D$; 3. Pastikan ketebalan produk sesuai jangkauan penetrasi elektron.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah akselerator <em>e-beam</em> industri berenergi $10\text{ MeV}$ berdaya $P = 20\text{ kW}$ ($\eta = 50\%$ diserap produk) digunakan untuk sterilisasi pada dosis $D = 25\text{ kGy}$ ($25\text{ kJ/kg}$). Hitung kapasitas sterilisasi per jam! <em>Kunci singkat:</em> $\dot{m} = (0{,}5 \times 20\text{ kJ/s}) / (25\text{ kJ/kg}) = 0{,}4\text{ kg/s} = 1.440\text{ kg/jam}$. <em>Latihan:</em> Hitung kapasitas bila efisiensi penyerapan turun ke $30\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas kapasitas e-beam industri tanpa mengulas pengujian mikrobiologi sterilisasi.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Linac radioterapi medis ($6\text{–}18\text{ MV}$) dan kepala kolimator MLC</em> agar siap dipakai pada analisis <em>Analisis material ion (<em>IBA</em>: RBS, PIXE, dan implantasi ion)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Applications)</p>

  <h4>Kesalahan umum</h4>
  <p>Memakai berkas elektron $1\text{ MeV}$ untuk mensterilkan palet produk tebal (penetrasi $1\text{ MeV}$ hanya beberapa mm).</p>

  </details>

  <details>
  <summary><h3>D. Analisis material ion (<em>IBA</em>: RBS, PIXE, dan implantasi ion)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengaitkan akselerator kecil dengan manufaktur semikonduktor dan karakterisasi film tipis.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengaitkan akselerator kecil dengan manufaktur semikonduktor dan karakterisasi film tipis.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Analisis material ion (<em>IBA</em>: RBS, PIXE, dan implantasi ion)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada kontrol dosis ion.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung waktu implantasi tanpa membagi dengan faktor muatan $Z$ pada ion bermuatan ganda.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Implantasi ion menyuntikkan dopan (boron, fosfor, arsenik) ke wafer silikon pada kedalaman terkontrol oleh energi ion ($\text{keV–MeV}$); PIXE dan RBS menganalisis komposisi tanpa merusak sampel.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih jenis ion dopan dan dosis ($\text{ion/cm}^2$); 2. Atur energi akselerasi untuk kedalaman target; 3. Ukur arus terintegrasi untuk menghitung total dosis implantasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah wafer silikon seluas $A = 100\text{ cm}^2$ diimplantasi dengan dosis $10^{15}\text{ ion/cm}^2$ (total $10^{17}$ ion tunggal bermuatan $e$) memakai arus berkas $I = 1{,}6\text{ mA}$. Hitung waktu implantasi yang dibutuhkan! <em>Kunci singkat:</em> Total muatan $Q = 10^{17} \times 1{,}6\times 10^{-19} = 0{,}016\text{ C}$; waktu $t = 0{,}016 / (1{,}6\times 10^{-3}) = 10\text{ detik}$. <em>Latihan:</em> Hitung waktu bila arus berkas diperbesar menjadi $8\text{ mA}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada kontrol dosis ion tanpa membahas proses <em>annealing</em> kristal silikon.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Sterilisasi berkas elektron (<em>e-beam</em>) dan modifikasi polimer</em> utuh, parameter di sini diteruskan ke <em>Radiografi kargo dan pemeriksaan keamanan non-destruktif</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 &amp; Bab 27 (Applications)</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung waktu implantasi tanpa membagi dengan faktor muatan $Z$ pada ion bermuatan ganda.</p>

  </details>

  <details>
  <summary><h3>E. Radiografi kargo dan pemeriksaan keamanan non-destruktif</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami pemanfaatan linac ganda-energi ($6/9\text{ MeV}$) untuk membedakan bahan logam vs organik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami pemanfaatan linac ganda-energi ($6/9\text{ MeV}$) untuk membedakan bahan logam vs organik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Radiografi kargo dan pemeriksaan keamanan non-destruktif</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada fisika transmisi pemindai.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan sinar-X energi diagnostik ($100\text{ kV}$) yang langsung terserap habis pada dinding baja tipis.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rasio atenuasi dua energi sinar-X dari linac berdenyut membantu sistem pemindai kontainer membedakan material bernomor atom rendah (organik), sedang (aluminium), dan tinggi (timbal/baja).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tembakkan pulsa energi rendah dan tinggi secara bergantian; 2. Bandingkan rasio transmisi $R = \ln(T_L)/\ln(T_H)$; 3. Petakan kode warna kategori material.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah pemindai kontainer menembus pelat baja ($x = 20\text{ cm}$) dengan TVL efektif $10\text{ cm}$. Berapa persen intensitas sinar-X yang masih lolos menuju detektor? <em>Kunci singkat:</em> $10^{-20/10} = 10^{-2} = 1{,}0\%$. <em>Latihan:</em> Hitung transmisi jika tebal pelat baja bertambah menjadi $30\text{ cm}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada fisika transmisi pemindai tanpa membahas algoritma pengolahan citra AI.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Analisis material ion (<em>IBA</em>: RBS, PIXE, dan implantasi ion)</em> dan mendasari keputusan pada <em>Dari tabung sinar katoda hingga siklotron pertama Lawrence (1931)</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 1</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan sinar-X energi diagnostik ($100\text{ kV}$) yang langsung terserap habis pada dinding baja tipis.</p>

  </details>

</details>

<details>
<summary><h2>Bab 14: Evolusi Historis dan Batas Eksperimen Akselerator Awal</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Evolusi Historis dan Batas Eksperimen Akselerator Awal melalui rangkaian materi: Dari tabung sinar katoda hingga siklotron pertama Lawrence (1931), Eksperimen pemecahan inti Cockcroft-Walton (1932), Pelajaran batas biaya dan konsumsi daya magnet tembaga, Peran komputer dan kendali digital pada akselerator modern, Jembatan dari Buku 01 menuju Synchrotron & Collider (Buku 02).</p>

  <details>
  <summary><h3>A. Dari tabung sinar katoda hingga siklotron pertama Lawrence (1931)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan lonjakan energi dari ratusan $\text{keV}$ menuju puluhan $\text{MeV}$ pada dekade 1930-an.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan lonjakan energi dari ratusan $\text{keV}$ menuju puluhan $\text{MeV}$ pada dekade 1930-an.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Dari tabung sinar katoda hingga siklotron pertama Lawrence (1931)</em>.</li><li>Pendalaman materi mengenai subbab ini meninjau tonggak historis sebagai konteks desain sebelum masuk ke studi kasus perhitungan.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengira akselerator energi tinggi modern hanya versi diperbesar dari siklotron tunggal Lawrence.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Siklotron pertama Ernest Lawrence hanya berdiameter sekitar $11\text{ cm}$ dan mempercepat proton ke $80\text{ keV}$, membuktikan konsep percepatan resonansi berulang tanpa tegangan DC raksasa.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Telusuri kenaikan energi maksimum per dekade (<em>Livingston chart</em>); 2. Identifikasi terobosan teknologi yang mendorong tiap lonjakan; 3. Kaitkan ke penemuan fisika nuklir baru.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika energi proton naik dari $80\text{ keV}$ (1931) ke $80\text{ MeV}$ (akhir 1940-an), berapa faktor kenaikan energi dalam rentang $\sim 18$ tahun? <em>Kunci singkat:</em> Naik $1.000\times$ ($3$ orde besaran!). <em>Latihan:</em> Hitung faktor kenaikan dari $80\text{ MeV}$ ke energi proton LHC $6{,}8\text{ TeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini meninjau tonggak historis sebagai konteks desain sebelum masuk ke studi kasus perhitungan.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Radiografi kargo dan pemeriksaan keamanan non-destruktif</em>, uraian ini membuka jalan menuju <em>Eksperimen pemecahan inti Cockcroft-Walton (1932)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Historical Context)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengira akselerator energi tinggi modern hanya versi diperbesar dari siklotron tunggal Lawrence.</p>

  </details>

  <details>
  <summary><h3>B. Eksperimen pemecahan inti Cockcroft-Walton (1932)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung neraca energi ($Q$-value) reaksi nuklir buatan pertama $^{7}\text{Li}(p,\alpha)^{4}\text{He}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung neraca energi ($Q$-value) reaksi nuklir buatan pertama $^{7}\text{Li}(p,\alpha)^{4}\text{He}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Eksperimen pemecahan inti Cockcroft-Walton (1932)</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada neraca energi klasik.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap reaksi nuklir buatan selalu melanggar kekekalan energi karena keluaran lebih besar dari input (lupa konversi massa $\Delta m c^2$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Cockcroft dan Walton membuktikan secara eksperimental bahwa proton dipercepat artifisial ($400\text{–}700\text{ keV}$) sanggup menembus sawar Coulomb dan membelah inti litium-7 menjadi dua partikel alfa dengan pelepasan energi $Q \approx +17{,}3\text{ MeV}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung selisih massa reaktan dan produk; 2. Evaluasi nilai $Q = \Delta m c^2$; 3. Bandingkan energi proton masuk terhadap energi partikel alfa keluar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika proton $0{,}5\text{ MeV}$ memicu reaksi $^{7}\text{Li}(p,\alpha)^{4}\text{He}$ ($Q = +17{,}3\text{ MeV}$), berapa total energi kinetik kedua partikel alfa yang dihasilkan? <em>Kunci singkat:</em> $17{,}3 + 0{,}5 = 17{,}8\text{ MeV}$ ($\approx 8{,}9\text{ MeV}$ per partikel alfa!). <em>Latihan:</em> Hitung faktor penguatan energi keluaran dibanding energi kinetik proton masuk.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada neraca energi klasik tanpa membahas probabilitas penerowongan Gamow.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Dari tabung sinar katoda hingga siklotron pertama Lawrence (1931)</em> dengan penerapan di <em>Pelajaran batas biaya dan konsumsi daya magnet tembaga</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Historical Context)</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap reaksi nuklir buatan selalu melanggar kekekalan energi karena keluaran lebih besar dari input (lupa konversi massa $\Delta m c^2$).</p>

  </details>

  <details>
  <summary><h3>C. Pelajaran batas biaya dan konsumsi daya magnet tembaga</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung biaya skala massa besi magnet siklotron sebagai fungsi energi maksimum.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung biaya skala massa besi magnet siklotron sebagai fungsi energi maksimum.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pelajaran batas biaya dan konsumsi daya magnet tembaga</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan pendorong ekonomi peralihan menuju sinkrotron (Buku 02).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merancang siklotron magnet padat berdiameter puluhan meter untuk mencapai energi $\text{TeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Karena volume dan massa besi kutub magnet siklotron tumbuh sebanding $R^3$ (dan $R \propto \sqrt{E}$), biaya magnet tembaga normal membengkak drastis di atas beberapa ratus $\text{MeV}$ sehingga melahirkan konsep cincin tipis sinkrotron (Buku 02).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hubungkan radius ekstraksi $R$ dengan energi $E$; 2. Skala volume besi $\propto R^3$; 3. Bandingkan terhadap konfigurasi cincin terowongan tipis sinkrotron.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila dua siklotron memiliki medan sama dan salah satunya dirancang untuk energi $4\times$ lebih tinggi ($R$ naik $2\times$), berapa kali lipat kira-kira volume besi kutub magnetnya ($\propto R^3$)? <em>Kunci singkat:</em> $2^3 = 8\times$ lebih berat! <em>Latihan:</em> Hitung faktor kenaikan massa besi bila radius diperbesar $3\times$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan pendorong ekonomi peralihan menuju sinkrotron (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Eksperimen pemecahan inti Cockcroft-Walton (1932)</em> agar siap dipakai pada analisis <em>Peran komputer dan kendali digital pada akselerator modern</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Historical Context)</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang siklotron magnet padat berdiameter puluhan meter untuk mencapai energi $\text{TeV}$.</p>

  </details>

  <details>
  <summary><h3>D. Peran komputer dan kendali digital pada akselerator modern</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami transisi penyetelan tombol analog ke sistem kontrol otomatis berbasis umpan balik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami transisi penyetelan tombol analog ke sistem kontrol otomatis berbasis umpan balik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peran komputer dan kendali digital pada akselerator modern</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan skala kendali dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengandalkan pencatatan manual kertas untuk melacak penyebab trip singkat milidetik.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Akselerator modern memanfaatkan <em>control system</em> (seperti EPICS) untuk menyinkronkan ribuan sensor BPM, suhu, vakum, dan catu daya magnet secara waktu nyata.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Kumpulkan data telemetri sensor; 2. Jalankan algoritma koreksi orbit otomatis; 3. Catat seluruh kejadian trip ke basis data log.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah akselerator menengah memiliki $120$ kanal sensor yang disampel pada laju $100\text{ Hz}$ dengan ukuran $8$ byte/sampel, berapa laju data mentah yang dihasilkan per detik? <em>Kunci singkat:</em> $120 \times 100 \times 8 = 96.000\text{ byte/s}$ ($\approx 96\text{ KB/s}$). <em>Latihan:</em> Hitung total ukuran data arsip mentah dalam $24$ jam operasi kontinu.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan skala kendali dasar tanpa membahas instalasi perangkat lunak EPICS.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Pelajaran batas biaya dan konsumsi daya magnet tembaga</em> utuh, parameter di sini diteruskan ke <em>Jembatan dari Buku 01 menuju Synchrotron & Collider (Buku 02)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Historical Context)</p>

  <h4>Kesalahan umum</h4>
  <p>Mengandalkan pencatatan manual kertas untuk melacak penyebab trip singkat milidetik.</p>

  </details>

  <details>
  <summary><h3>E. Jembatan dari Buku 01 menuju Synchrotron & Collider (Buku 02)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memetakan konsep mana dari akselerator sederhana yang langsung diperluas pada sinkrotron energi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memetakan konsep mana dari akselerator sederhana yang langsung diperluas pada sinkrotron energi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Jembatan dari Buku 01 menuju Synchrotron & Collider (Buku 02)</em>.</li><li>Pendalaman materi mengenai subbab ini merangkum transisi ke Buku 02.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melupakan bahwa keliling total cincin collider lebih panjang dari $2\pi\rho$ karena adanya segmen lurus untuk RF dan detektor.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Prinsip gaya Lorentz, rigiditas $B\rho$, stabilitas fase RF, sel FODO, emittance, dan diagnostik BPM tetap menjadi tulang punggung saat beralih ke mesin cincin besar (LHC, LEP, RHIC) pada Buku 02.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pastikan menguasai rumus rigiditas $B\rho$ dan faktor $\gamma, \beta$; 2. Pahami prinsip pemfokusan kuat FODO; 3. Lanjutkan ke Buku 02 untuk dinamika betatron penuh dan luminositas collider.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi kesiapan ke Buku 02: untuk proton LHC berenergi $pc = 6.800\text{ GeV}$ dengan medan dipol $B = 8{,}3\text{ T}$, hitung radius lengkung efektif $\rho = pc/(0{,}3 B)$! <em>Kunci singkat:</em> $\rho = 6.800 / (0{,}3 \times 8{,}3) \approx 2.731\text{ m}$ ($\sim 2{,}73\text{ km}$, sesuai ukuran terowongan LHC $26{,}7\text{ km}$ termasuk bagian lurus!). <em>Latihan:</em> Berapa medan dipol $B$ yang dibutuhkan bila radius efektif sama dipakai untuk proton $14\text{ TeV}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini merangkum transisi ke Buku 02 tanpa membahas seluruh parameter collider.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Peran komputer dan kendali digital pada akselerator modern</em> dan mendasari keputusan pada <em>Menentukan spesifikasi utama: energi, partikel, dan arus target</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1 (Historical Context)</p>

  <h4>Kesalahan umum</h4>
  <p>Melupakan bahwa keliling total cincin collider lebih panjang dari $2\pi\rho$ karena adanya segmen lurus untuk RF dan detektor.</p>

  </details>

</details>

<details>
<summary><h2>Bab 15: Perancangan Konseptual Siklotron Kompak (Mini-Proyek)</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Perancangan Konseptual Siklotron Kompak (Mini-Proyek) melalui rangkaian materi: Menentukan spesifikasi utama: energi, partikel, dan arus target, Pemilihan kuat medan magnet, radius ekstraksi, dan frekuensi RF, Anggaran tegangan Dee, jumlah putaran, dan separasi ekstraksi, Anggaran daya listrik total fasilitas (magnet, RF, vakum, pendingin), Ringkasan tata letak ruangan dan ketebalan perisai bunker.</p>

  <details>
  <summary><h3>A. Menentukan spesifikasi utama: energi, partikel, dan arus target</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyusun lembar syarat awal perancangan siklotron produksi isotop $15\text{ MeV}$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun lembar syarat awal perancangan siklotron produksi isotop $15\text{ MeV}$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Menentukan spesifikasi utama: energi, partikel, dan arus target</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan tahap awal spesifikasi.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih nilai medan magnet terlebih dahulu sebelum memeriksa apakah ambang saturasi baja kutub terlampaui.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Spesifikasi awal mengunci jenis partikel ($\text{H}^-$), energi ekstraksi ($15\text{ MeV}$), arus kontinu ($100\,\mu\text{A}$), dan batas dimensi ruangan.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tetapkan $K_{maks}, I, \text{dan jenis ion}$; 2. Hitung $\gamma$ dan $\beta$ ekstraksi; 3. Hitung rigiditas $B\rho$ target.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk proton $K = 15\text{ MeV}$ ($mc^2 = 938\text{ MeV}$), hitung $\gamma$, momentum $pc = \sqrt{E^2 - (mc^2)^2}$, dan rigiditas $B\rho$! <em>Kunci singkat:</em> $\gamma = 1{,}016$; $pc \approx 168{,}5\text{ MeV} = 0{,}1685\text{ GeV}$; $B\rho \approx 0{,}1685 / 0{,}3 \approx 0{,}562\text{ T}\cdot\text{m}$. <em>Latihan:</em> Hitung daya berkas total untuk arus $I = 100\,\mu\text{A}$ pada $15\text{ MeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan tahap awal spesifikasi tanpa gambar CAD mekanis.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Jembatan dari Buku 01 menuju Synchrotron & Collider (Buku 02)</em>, uraian ini membuka jalan menuju <em>Pemilihan kuat medan magnet, radius ekstraksi, dan frekuensi RF</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih nilai medan magnet terlebih dahulu sebelum memeriksa apakah ambang saturasi baja kutub terlampaui.</p>

  </details>

  <details>
  <summary><h3>B. Pemilihan kuat medan magnet, radius ekstraksi, dan frekuensi RF</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung parameter geometris inti magnet dan frekuensi resonansi RF.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung parameter geometris inti magnet dan frekuensi resonansi RF.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pemilihan kuat medan magnet, radius ekstraksi, dan frekuensi RF</em>.</li><li>Pendalaman materi mengenai hitungan analitik awal.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan harmonik RF ganjil yang tak cocok dengan jumlah sektor Dee simetris.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Memilih medan magnet rata-rata $B = 1{,}4\text{ T}$ (di bawah saturasi besi) langsung mengunci radius ekstraksi $R = B\rho / B$ dan frekuensi siklotron $f_c$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Bagi $B\rho$ dengan $B$ untuk mendapat $R$; 2. Hitung $f_c = qB/(2\pi m)$; 3. Pilih harmonik RF ($h=2$ atau $h=4$) agar dimensi rongga praktis.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan $B\rho = 0{,}562\text{ T}\cdot\text{m}$ dan $B = 1{,}4\text{ T}$, hitung radius ekstraksi $R$ dan frekuensi siklotron dasar $f_c$ ($q/m = 9{,}58\times 10^7\text{ C/kg}$)! <em>Kunci singkat:</em> $R = 0{,}562 / 1{,}4 \approx 0{,}401\text{ m}$ ($40{,}1\text{ cm}$); $f_c \approx 21{,}3\text{ MHz}$ (harmonik ke-$2$: $42{,}7\text{ MHz}$). <em>Latihan:</em> Hitung radius ekstraksi bila medan ditingkatkan menjadi $1{,}8\text{ T}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas hitungan analitik awal tanpa simulasi medan magnet 3D Opera/COMSOL.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Menentukan spesifikasi utama: energi, partikel, dan arus target</em> dengan penerapan di <em>Anggaran tegangan Dee, jumlah putaran, dan separasi ekstraksi</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan harmonik RF ganjil yang tak cocok dengan jumlah sektor Dee simetris.</p>

  </details>

  <details>
  <summary><h3>C. Anggaran tegangan Dee, jumlah putaran, dan separasi ekstraksi</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung kombinasi $V_0$ dan jumlah putaran agar ekstraksi foil bersih.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung kombinasi $V_0$ dan jumlah putaran agar ekstraksi foil bersih.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Anggaran tegangan Dee, jumlah putaran, dan separasi ekstraksi</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada neraca orbit kasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih tegangan Dee terlalu rendah sehingga jumlah putaran membengkak dan kerugian stripping vakum melonjak.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Dengan $2$ Dee (4 celah percepatan per putaran), perolehan energi adalah $4 q V_0 \cos\phi_s$ per putaran; energi per putaran harus cukup besar agar kehilangan vakum rendah.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pilih tegangan puncak Dee $V_0$; 2. Hitung jumlah putaran $N = K_{maks}/\Delta E$; 3. Evaluasi jarak pisah putaran terakhir $\Delta r$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Dengan tegangan puncak Dee $V_0 = 40\text{ kV}$, $4$ celah per putaran ($\Delta E = 160\text{ keV}$/putaran), hitung jumlah putaran menuju $15\text{ MeV}$ dan estimasi $\Delta r$ di $R = 0{,}40\text{ m}$! <em>Kunci singkat:</em> $N = 15.000 / 160 \approx 94$ putaran; $\Delta r \approx \frac{0{,}40}{2} \times \frac{0{,}16}{15} \approx 2{,}1\text{ mm}$. <em>Latihan:</em> Hitung total panjang lintasan spiral kasar ($N \times \pi R$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada neraca orbit kasar tanpa menghitung efek medan pinggir (<em>fringe field</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pemilihan kuat medan magnet, radius ekstraksi, dan frekuensi RF</em> agar siap dipakai pada analisis <em>Anggaran daya listrik total fasilitas (magnet, RF, vakum, pendingin)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih tegangan Dee terlalu rendah sehingga jumlah putaran membengkak dan kerugian stripping vakum melonjak.</p>

  </details>

  <details>
  <summary><h3>D. Anggaran daya listrik total fasilitas (magnet, RF, vakum, pendingin)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyusun estimasi kebutuhan daya listrik gedung dan sistem pendinginan air.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyusun estimasi kebutuhan daya listrik gedung dan sistem pendinginan air.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Anggaran daya listrik total fasilitas (magnet, RF, vakum, pendingin)</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan estimasi daya konseptual.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa hanya menghitung daya berkas ($1{,}5\text{ kW}$) sebagai kebutuhan listrik fasilitas (daya nyata $>100\times$ lebih besar!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Total daya listrik mencakup catu daya magnet ($P_M$), amplifier RF ($P_{RF}/\eta_{amp}$), pompa vakum, pendingin chiller, dan kontrol elektronik.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Jumlahkan daya masing-masing subsistem; 2. Tambahkan margin keamanan $25\%$; 3. Evaluasi kapasitas gardu listrik rumah sakit.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Estimasi beban subsistem: magnet $40\text{ kW}$, RF wall-plug $60\text{ kW}$, chiller & pompa air $30\text{ kW}$, vakum & kontrol $10\text{ kW}$. Hitung total daya dan dengan margin $25\%$! <em>Kunci singkat:</em> Subtotal $= 140\text{ kW}$; dengan margin $25\% = 175\text{ kW}$. <em>Latihan:</em> Hitung laju aliran air pendingin total jika seluruh panas $140\text{ kW}$ dibuang pada $\Delta T = 8^\circ\text{C}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan estimasi daya konseptual tanpa perancangan panel listrik HV.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Anggaran tegangan Dee, jumlah putaran, dan separasi ekstraksi</em> utuh, parameter di sini diteruskan ke <em>Ringkasan tata letak ruangan dan ketebalan perisai bunker</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menghitung daya berkas ($1{,}5\text{ kW}$) sebagai kebutuhan listrik fasilitas (daya nyata $>100\times$ lebih besar!).</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan tata letak ruangan dan ketebalan perisai bunker</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu merancang dimensi ruang bunker, jalur labirin pintu, dan perisai beton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu merancang dimensi ruang bunker, jalur labirin pintu, dan perisai beton.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ringkasan tata letak ruangan dan ketebalan perisai bunker</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada panduan awal tata letak bunker.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa membuat lorong pintu lurus langsung menghadap target tanpa belokan labirin.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ruang siklotron menempatkan pintu masuk berbentuk labirin (<em>maze</em>) agar radiasi hamburan harus memantul beberapa kali sebelum mencapai pintu berpelapis timbal/boron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Tentukan jarak aman dari pusat target ke dinding luar; 2. Hitung ketebalan beton berdasarkan TVL neutron dan gamma; 3. Rencanakan jalur akses perawatan derek (<em>crane</em>).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika tebal perisai beton dinding samping ditetapkan $1{,}8\text{ m}$ dengan $\mathrm{TVL}_{eff} = 0{,}36\text{ m}$, berapa faktor atenuasi total yang diberikan dinding tersebut? <em>Kunci singkat:</em> $1{,}8 / 0{,}36 = 5$ TVL, sehingga atenuasi faktor $10^5$ ($100.000\times$ lebih lemah!). <em>Latihan:</em> Berapa ketebalan minimum untuk mendapatkan atenuasi $10^6$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada panduan awal tata letak bunker tanpa analisis lisensi resmi.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Anggaran daya listrik total fasilitas (magnet, RF, vakum, pendingin)</em> dan mendasari keputusan pada <em>Latihan terpadu 1: Perhitungan lengkap berkas siklotron deuteron</em>. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 20</p>

  <h4>Kesalahan umum</h4>
  <p>Membuat lorong pintu lurus langsung menghadap target tanpa belokan labirin.</p>

  </details>

</details>

<details>
<summary><h2>Bab 16: Studi Kasus Numerik & Pemecahan Masalah Akselerator</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Studi Kasus Numerik & Pemecahan Masalah Akselerator melalui rangkaian materi: Latihan terpadu 1: Perhitungan lengkap berkas siklotron deuteron, Latihan terpadu 2: Linac proton 100 MeV dan panjang total rongga, Latihan terpadu 3: Pelacakan matriks optika Drift-Quad-Drift, Diagnosa gangguan umum: hilangnya berkas akibat <em>detuning</em> RF atau vakum, Ringkasan rumus kesalahan umum dan cek kewajaran angka.</p>

  <details>
  <summary><h3>A. Latihan terpadu 1: Perhitungan lengkap berkas siklotron deuteron</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menerapkan seluruh rumus rigiditas, frekuensi, dan energi ekstraksi untuk ion deuteron.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menerapkan seluruh rumus rigiditas, frekuensi, dan energi ekstraksi untuk ion deuteron.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Latihan terpadu 1: Perhitungan lengkap berkas siklotron deuteron</em>.</li><li>Pendalaman materi mengenai subbab ini melatih konversi parameter lintas spesies ion.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan massa proton saat menghitung frekuensi resonansi deuteron atau alfa.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Deuteron ($^2\text{H}^+$, $m_d c^2 \approx 1.876\text{ MeV}$, $Z=1$) memiliki rasio $q/m$ hampir tepat separuh proton sehingga membutuhkan frekuensi RF setengahnya pada medan sama.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $\gamma, pc, B\rho$ untuk energi target; 2. Hitung radius ekstraksi $R$; 3. Evaluasi frekuensi siklotron $f_c$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu siklotron ber-radius $R = 0{,}60\text{ m}$ dan medan $B = 1{,}6\text{ T}$ dipakai mempercepat deuteron ($m_d = 3{,}34\times 10^{-27}\text{ kg}$). Hitung energi maksimum dan frekuensi siklotron! <em>Kunci singkat:</em> $E = (1{,}6\times 10^{-19}\cdot 1{,}6\cdot 0{,}60)^2/(2\cdot 3{,}34\times 10^{-27}) \approx 3{,}53\times 10^{-12}\text{ J} \approx 22{,}1\text{ MeV}$; $f_c \approx 12{,}2\text{ MHz}$. <em>Latihan:</em> Bandingkan energi dan frekuensi itu dengan proton pada mesin yang persis sama.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini melatih konversi parameter lintas spesies ion.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Ringkasan tata letak ruangan dan ketebalan perisai bunker</em>, uraian ini membuka jalan menuju <em>Latihan terpadu 2: Linac proton 100 MeV dan panjang total rongga</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan massa proton saat menghitung frekuensi resonansi deuteron atau alfa.</p>

  </details>

  <details>
  <summary><h3>B. Latihan terpadu 2: Linac proton 100 MeV dan panjang total rongga</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung distribusi panjang sel dan total panjang linac dari gradien percepatan.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung distribusi panjang sel dan total panjang linac dari gradien percepatan.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Latihan terpadu 2: Linac proton 100 MeV dan panjang total rongga</em>.</li><li>Pendalaman materi mengenai estimasi panjang linac.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa mengurangi energi injeksi awal ($3\text{ MeV}$) dari energi akhir ($100\text{ MeV}$).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Panjang linac berbanding lurus dengan kenaikan energi dibagi gradien percepatan rata-rata; sementara panjang sel membesar mengikuti $\beta$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung gradien efektif dengan memperhitungkan <em>Transit Time Factor</em> $T$ dan $\cos\phi_s$; 2. Evaluasi panjang linac total; 3. Hitung kecepatan akhir $\beta$ dan $\gamma$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah linac proton mempercepat berkas dari $3\text{ MeV}$ ke $100\text{ MeV}$ dengan gradien rata-rata efektif $2{,}5\text{ MeV/m}$. Hitung panjang total bagian DTL/CCL dan kecepatan akhir $\beta$ ($mc^2 = 938\text{ MeV}$)! <em>Kunci singkat:</em> $L = (100 - 3) / 2{,}5 = 38{,}8\text{ m}$; $\gamma = 1{,}1066 \implies \beta = \sqrt{1 - 1/1{,}1066^2} \approx 0{,}428$. <em>Latihan:</em> Berapa panjang linac bila gradien efektif dinaikkan ke $4{,}0\text{ MeV/m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguji estimasi panjang linac tanpa memodelkan ruang drift antar-tank.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Latihan terpadu 1: Perhitungan lengkap berkas siklotron deuteron</em> dengan penerapan di <em>Latihan terpadu 3: Pelacakan matriks optika Drift-Quad-Drift</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa mengurangi energi injeksi awal ($3\text{ MeV}$) dari energi akhir ($100\text{ MeV}$).</p>

  </details>

  <details>
  <summary><h3>C. Latihan terpadu 3: Pelacakan matriks optika Drift-Quad-Drift</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu mengalikan matriks $2\times 2$ berurutan untuk menentukan posisi akhir berkas.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu mengalikan matriks $2\times 2$ berurutan untuk menentukan posisi akhir berkas.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Latihan terpadu 3: Pelacakan matriks optika Drift-Quad-Drift</em>.</li><li>Pendalaman materi mengenai subbab ini melatih perkalian matriks optika paraksial satu bidang.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa mengalikan matriks berurutan dari kiri ke kanan alih-alih urutan aksi kanan ke kiri.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Rangkaian elemen optika dihitung dari kanan ke kiri: $M_{tot} = M_{\mathrm{drift2}}\,M_{\mathrm{quad}}\,M_{\mathrm{drift1}}$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Susun tiga matriks $2\times 2$; 2. Kalikan secara berurutan; 3. Verifikasi $\det(M_{tot}) = 1$ sebagai cek bebas galat hitung.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah partikel bermula sejajar sumbu ($x_0 = 5\text{ mm}, x_0' = 0$) melewati lensa fokus tipis $f = 1{,}0\text{ m}$, lalu melintas ruang bebas $L = 1{,}0\text{ m}$. Hitung $(x_1, x_1')$! <em>Kunci singkat:</em> Setelah lensa: $(5\text{ mm}, -5\text{ mrad})$; setelah drift $1\text{ m}$: $(0\text{ mm}, -5\text{ mrad})$ (tepat di titik fokus!). <em>Latihan:</em> Di posisi $x$ mana partikel berada setelah menempuh drift $L = 1{,}5\text{ m}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini melatih perkalian matriks optika paraksial satu bidang.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Latihan terpadu 2: Linac proton 100 MeV dan panjang total rongga</em> agar siap dipakai pada analisis <em>Diagnosa gangguan umum: hilangnya berkas akibat <em>detuning</em> RF atau vakum</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Mengalikan matriks berurutan dari kiri ke kanan alih-alih urutan aksi kanan ke kiri.</p>

  </details>

  <details>
  <summary><h3>D. Diagnosa gangguan umum: hilangnya berkas akibat <em>detuning</em> RF atau vakum</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu membedakan tanda-tanda gangguan vakum, magnet, dan fase RF pada layar diagnostik.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu membedakan tanda-tanda gangguan vakum, magnet, dan fase RF pada layar diagnostik.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Diagnosa gangguan umum: hilangnya berkas akibat <em>detuning</em> RF atau vakum</em>.</li><li>Pendalaman materi mengenai subbab ini fokus pada logika troubleshooting tingkat sistem.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menaikkan tegangan RF secara membabi buta saat arus hilang akibat kebocoran vakum.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Penurunan arus eksponensial sepanjang lintasan menandakan kebocoran vakum; hilangnya berkas mendadak di satu posisi menandakan <em>trip</em> magnet/korektor; melebarnya energi menandakan drift fase RF.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa arus di tiap titik BPM/FC secara berurutan; 2. Cek log tekanan vakum dan daya refleksi RF; 3. Isolasi segmen penyebab penurunan arus terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah siklotron mencatat arus normal di putaran dalam ($120\,\mu\text{A}$), tetapi arus ekstraksi mendadak anjlok menjadi $20\,\mu\text{A}$ sementara tekanan vakum melonjak dari $10^{-6}$ ke $10^{-4}\text{ mbar}$. Penyebab paling mungkin? <em>Kunci singkat:</em> Lucutan/stripping gas sisa akibat kebocoran vakum (yang jauh lebih terasa di putaran luar tempat lintasan panjang!). <em>Latihan:</em> Gejala apa yang muncul jika catu daya magnet utama mengalami drift sebesar $1\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini fokus pada logika troubleshooting tingkat sistem.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Latihan terpadu 3: Pelacakan matriks optika Drift-Quad-Drift</em> utuh, parameter di sini diteruskan ke <em>Ringkasan rumus kesalahan umum dan cek kewajaran angka</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menaikkan tegangan RF secara membabi buta saat arus hilang akibat kebocoran vakum.</p>

  </details>

  <details>
  <summary><h3>E. Ringkasan rumus kesalahan umum dan cek kewajaran angka</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memvalidasi hasil perhitungan desain menggunakan uji orde besaran cepat.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memvalidasi hasil perhitungan desain menggunakan uji orde besaran cepat.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Ringkasan rumus kesalahan umum dan cek kewajaran angka</em>.</li><li>Pendalaman materi mengenai subbab ini menyediakan uji kewajaran angka sebelum penutup.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menggunakan faktor $15{,}2\text{ MHz/T}$ milik proton untuk menghitung frekuensi siklotron elektron ($28\text{ GHz/T}$!).</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Aturan jempol fisika akselerator: $B\rho \approx pc\,[\text{GeV}]/(0{,}3 Z)$, $f_c(\text{proton}) \approx 15{,}2\text{ MHz/T} \times B$, dan $E_{k} \approx 1{,}0\text{ MeV}$ sudah relativistik bagi elektron.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa konsistensi dimensi dan satuan SI; 2. Uji hasil dengan aturan jempol orde besaran; 3. Pastikan $\beta < 1$ dan $\gamma \ge 1$ selalu terpenuhi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek cepat dua angka: berapa frekuensi siklotron proton di medan $B = 2{,}0\text{ T}$ dan rigiditas proton bermomentum $pc = 3{,}0\text{ GeV}$ memakai aturan jempol? <em>Kunci singkat:</em> $f_c \approx 15{,}2 \times 2{,}0 = 30{,}4\text{ MHz}$; $B\rho \approx 3{,}0 / 0{,}3 = 10{,}0\text{ T}\cdot\text{m}$. <em>Latihan:</em> Hitung aturan jempol $B\rho$ bagi ion karbon $\text{C}^{6+}$ bermomentum $pc = 3{,}0\text{ GeV}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyediakan uji kewajaran angka sebelum penutup.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Diagnosa gangguan umum: hilangnya berkas akibat <em>detuning</em> RF atau vakum</em> dan mendasari keputusan pada <em>Siklus <em>conditioning</em> RF untuk mencegah lucutan vakum</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 4–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menggunakan faktor $15{,}2\text{ MHz/T}$ milik proton untuk menghitung frekuensi siklotron elektron ($28\text{ GHz/T}$!).</p>

  </details>

</details>

<details>
<summary><h2>Bab 17: Standar Pengoperasian, Kalibrasi, dan Perawatan</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Standar Pengoperasian, Kalibrasi, dan Perawatan melalui rangkaian materi: Siklus <em>conditioning</em> RF untuk mencegah lucutan vakum, Pemetaan medan magnet dan <em>shimming</em> isokronisme, Penjadwalan perawatan preventif: katoda, foil stripper, dan pompa, Pengujian berkala <em>interlock</em> dan audit keselamatan, Metrik ketersediaan (uptime) fasilitas akselerator.</p>

  <details>
  <summary><h3>A. Siklus <em>conditioning</em> RF untuk mencegah lucutan vakum</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memahami prosedur menaikkan daya RF secara bertahap pada rongga baru atau setelah dibuka.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memahami prosedur menaikkan daya RF secara bertahap pada rongga baru atau setelah dibuka.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Siklus <em>conditioning</em> RF untuk mencegah lucutan vakum</em>.</li><li>Pendalaman materi mengenai subbab ini menjelaskan prinsip conditioning.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa langsung menerapkan daya RF penuh pada rongga baru dibuka dari udara sehingga merusak jendela keramik RF.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Gas dan pengotor mikro pada permukaan tembaga memicu <em>multipacting</em> dan loncatan bunga api RF; <em>conditioning</em> menaikkan daya perlahan dalam mode pulsa rendah hingga permukaan stabil.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Mulai pada <em>duty cycle</em> dan daya rendah; 2. Pantau lonjakan vakum dan refleksi RF; 3. Naikkan daya bertahap hingga mencapai tegangan operasi stabil.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah rongga beroperasi penuh pada daya $P = 20\text{ kW}$ CW ($100\%$ duty). Jika <em>conditioning</em> dimulai dengan pulsa $5\%$ duty pada puncak $20\text{ kW}$, berapa daya rata-rata yang masuk ke dinding? <em>Kunci singkat:</em> $0{,}05 \times 20 = 1{,}0\text{ kW}$. <em>Latihan:</em> Hitung daya rata-rata bila duty cycle dinaikkan bertahap ke $25\%$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menjelaskan prinsip conditioning tanpa panduan perangkat lunak kontrol.</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Ringkasan rumus kesalahan umum dan cek kewajaran angka</em>, uraian ini membuka jalan menuju <em>Pemetaan medan magnet dan <em>shimming</em> isokronisme</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14</p>

  <h4>Kesalahan umum</h4>
  <p>Langsung menerapkan daya RF penuh pada rongga baru dibuka dari udara sehingga merusak jendela keramik RF.</p>

  </details>

  <details>
  <summary><h3>B. Pemetaan medan magnet dan <em>shimming</em> isokronisme</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyesuaikan kontur besi magnet agar profil medan sesuai kurva teoritis $\langle B(r) \rangle$.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyesuaikan kontur besi magnet agar profil medan sesuai kurva teoritis $\langle B(r) \rangle$.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pemetaan medan magnet dan <em>shimming</em> isokronisme</em>.</li><li>Pendalaman materi mengenai prinsip shimming.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa melewatkan pemetaan medan magnet akhir setelah perakitan ulang tangki siklotron.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketidakseragaman manufaktur besi dikoreksi melalui <em>shimming</em> (mengikis tipis atau menambah lempeng besi kecil di sektor kutub) berdasarkan peta <em>Hall probe</em> presisi tinggi.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pindai medan radial dan azimutal memakai <em>Hall probe</em>; 2. Bandingkan peta terukur terhadap target $B_0 \gamma(r)$; 3. Lakukan iterasi shimming hingga selisih $< 10^{-4}$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika target medan di $r = 0{,}35\text{ m}$ adalah $1{,}4000\text{ T}$ tetapi hasil ukur Hall probe adalah $1{,}4014\text{ T}$, hitung penyimpangan relatifnya! <em>Kunci singkat:</em> $0{,}0014 / 1{,}4000 = 10^{-3}$ ($+0{,}1\%$, perlu dikoreksi <em>shimming</em>!). <em>Latihan:</em> Berapa batas deviasi $\Delta B$ absolut jika toleransi ketat ditetapkan $10^{-4}$ pada $1{,}4\text{ T}$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas prinsip shimming tanpa mekanisme CNC pemotongan kutub.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Siklus <em>conditioning</em> RF untuk mencegah lucutan vakum</em> dengan penerapan di <em>Penjadwalan perawatan preventif: katoda, foil stripper, dan pompa</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14</p>

  <h4>Kesalahan umum</h4>
  <p>Melewatkan pemetaan medan magnet akhir setelah perakitan ulang tangki siklotron.</p>

  </details>

  <details>
  <summary><h3>C. Penjadwalan perawatan preventif: katoda, foil stripper, dan pompa</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung umur pakai komponen habis pakai agar waktu henti (<em>downtime</em>) fasilitas minimal.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung umur pakai komponen habis pakai agar waktu henti (<em>downtime</em>) fasilitas minimal.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penjadwalan perawatan preventif: katoda, foil stripper, dan pompa</em>.</li><li>Pendalaman materi mengenai perencanaan perawatan operasional.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menunggu foil atau filamen putus di tengah jadwal produksi isotop pasien.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Komponen habis pakai utama akselerator meliputi filamen sumber ion, foil karbon <em>stripper</em>, oli pompa kasar, dan cincin segel vakum.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Catat jam operasi kumulatif tiap komponen; 2. Jadwalkan penggantian saat <em>maintenance window</em>; 3. Simpan stok suku cadang kritis di lokasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Sebuah foil stripper karbon memiliki umur rata-rata $200\text{ jam}$ operasi pada arus target. Jika fasilitas beroperasi $10\text{ jam/hari}$ selama $5\text{ hari/minggu}$, berapa minggu sekali foil wajib dijadwalkan diganti (dengan margin $20\%$)? <em>Kunci singkat:</em> $200 / 50 = 4$ minggu ideal; dengan margin $20\%$, ganti tiap $\sim 3$ minggu! <em>Latihan:</em> Berapa kali penggantian foil yang dibutuhkan dalam $1$ tahun ($50$ minggu operasi)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini membahas perencanaan perawatan operasional tanpa manajemen pengadaan.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Pemetaan medan magnet dan <em>shimming</em> isokronisme</em> agar siap dipakai pada analisis <em>Pengujian berkala <em>interlock</em> dan audit keselamatan</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14</p>

  <h4>Kesalahan umum</h4>
  <p>Menunggu foil atau filamen putus di tengah jadwal produksi isotop pasien.</p>

  </details>

  <details>
  <summary><h3>D. Pengujian berkala <em>interlock</em> dan audit keselamatan</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menjamin seluruh fungsi perlindungan radiasi dan listrik tetap berfungsi sempurna.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menjamin seluruh fungsi perlindungan radiasi dan listrik tetap berfungsi sempurna.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Pengujian berkala <em>interlock</em> dan audit keselamatan</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan prinsip pengujian.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa hanya menguji satu tombol E-stop utama dan mengabaikan tombol darurat di dalam ruang bunker.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Sakelar pintu, tombol berhenti darurat (<em>E-stop</em>), lampu peringatan, dan detektor radiasi area wajib diuji secara periodik sesuai standar regulator nasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Uji tiap tombol E-stop dalam kondisi aman tanpa berkas; 2. Cek sinyal pemutusan ke amplifier RF dan sumber ion; 3. Dokumentasikan tanda tangan petugas proteksi radiasi.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Bila sebuah bunker memiliki $4$ pintu/akses dengan $2$ sakelar interlock redundan di tiap akses serta $6$ tombol E-stop, berapa total titik sakelar yang wajib diverifikasi per siklus audit? <em>Kunci singkat:</em> $(4 \times 2) + 6 = 14$ titik uji. <em>Latihan:</em> Mengapa setiap pintu akses dilengkapi dua sakelar interlock independen (<em>dual-channel</em>)?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan prinsip pengujian tanpa menyusun formulir regulator spesifik.</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Penjadwalan perawatan preventif: katoda, foil stripper, dan pompa</em> utuh, parameter di sini diteruskan ke <em>Metrik ketersediaan (uptime) fasilitas akselerator</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14</p>

  <h4>Kesalahan umum</h4>
  <p>Hanya menguji satu tombol E-stop utama dan mengabaikan tombol darurat di dalam ruang bunker.</p>

  </details>

  <details>
  <summary><h3>E. Metrik ketersediaan (uptime) fasilitas akselerator</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghitung persentase keandalan operasi tahunan dari waktu henti terencana dan tak terencana.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghitung persentase keandalan operasi tahunan dari waktu henti terencana dan tak terencana.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Metrik ketersediaan (uptime) fasilitas akselerator</em>.</li><li>Pendalaman materi mengenai metrik keandalan dasar.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung <em>uptime</em> tanpa memasukkan jeda reset kecil berulang yang mengganggu antrean pasien.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Ketersediaan operasional dihitung sebagai $A = \frac{T_{operasi}}{T_{jadwal}} \times 100\%$; fasilitas medis menuntut uptime $> 95\text{–}98\%$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Pisahkan waktu henti perawatan terjadwal dari kegagalan mendadak; 2. Hitung MTBF dan MTTR; 3. Prioritaskan perbaikan pada subsistem penyumbang downtime terbesar.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu fasilitas siklotron medis dijadwalkan beroperasi $2.000\text{ jam/tahun}$, namun mengalami gangguan mendadak total $60\text{ jam}$. Hitung nilai <em>uptime</em> tahunannya! <em>Kunci singkat:</em> $(2.000 - 60)/2.000 = 97{,}0\%$. <em>Latihan:</em> Berapa jam gangguan maksimum yang diizinkan jika target <em>uptime</em> dinaikkan menjadi $98{,}5\%$?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menguraikan metrik keandalan dasar tanpa analisis Weibull penuh.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Pengujian berkala <em>interlock</em> dan audit keselamatan</em> dan mendasari keputusan pada <em>Peta utuh rantai percepatan dari sumber ion hingga target</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 9 &amp; Bab 14</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung <em>uptime</em> tanpa memasukkan jeda reset kecil berulang yang mengganggu antrean pasien.</p>

  </details>

</details>

<details>
<summary><h2>Bab 18: Sintesis, Lembar Rumus Cepat, dan Penutup Buku 01</h2></summary>

<p><strong>Catatan:</strong> Bab ini membahas Sintesis, Lembar Rumus Cepat, dan Penutup Buku 01 melalui rangkaian materi: Peta utuh rantai percepatan dari sumber ion hingga target, Evaluasi terpadu 1: Pilihan arsitektur untuk tiga kasus nyata, Evaluasi terpadu 2: Neraca energi, daya, dan perisai lengkap, Penutup Buku 01 dan transisi ke Buku 02 (Synchrotron & Collider), Lampiran panduan cepat konstanta, rumus, dan aturan jempol, Daftar istilah inti fisika akselerator dan satuan SI.</p>

  <details>
  <summary><h3>A. Peta utuh rantai percepatan dari sumber ion hingga target</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menghubungkan seluruh subsistem (sumber, injeksi, rongga RF, magnet, vakum, diagnostik, target).</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menghubungkan seluruh subsistem (sumber, injeksi, rongga RF, magnet, vakum, diagnostik, target).</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Peta utuh rantai percepatan dari sumber ion hingga target</em>.</li><li>Pendalaman materi mengenai subbab ini menyintesis seluruh cakupan Buku 01.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa merancang subsistem magnet dan RF secara terpisah tanpa menyamakan parameter rigiditas $B\rho$ bersama.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Buku 01 menyatukan seluruh prinsip dasar akselerator energi rendah-menengah sebagai fondasi menuju akselerator cincin energi tinggi (Buku 02) dan detektor partikel (Buku 03).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Urutkan aliran partikel sejak keluar sumber ion; 2. Cocokkan energi, rigiditas, dan vakum di tiap tahap; 3. Verifikasi proteksi radiasi dan <em>interlock</em>.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Satu akselerator terdiri atas sumber ion ($50\text{ keV}$), RFQ ($3\text{ MeV}$), DTL ($50\text{ MeV}$), dan jalur target. Hitung rasio total kenaikan energi dari keluaran sumber ion ke target! <em>Kunci singkat:</em> $50\text{ MeV} / 0{,}05\text{ MeV} = 1.000\times$! <em>Latihan:</em> Sebutkan satu subsistem pendukung yang wajib aktif sejak tahap pertama hingga terakhir.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyintesis seluruh cakupan Buku 01 tanpa mendahului teori luminositas collider (Buku 02).</p>

  <h4>Keterkaitan</h4>
  <p>Bertolak dari <em>Metrik ketersediaan (uptime) fasilitas akselerator</em>, uraian ini membuka jalan menuju <em>Evaluasi terpadu 1: Pilihan arsitektur untuk tiga kasus nyata</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Merancang subsistem magnet dan RF secara terpisah tanpa menyamakan parameter rigiditas $B\rho$ bersama.</p>

  </details>

  <details>
  <summary><h3>B. Evaluasi terpadu 1: Pilihan arsitektur untuk tiga kasus nyata</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu memilih jenis akselerator paling tepat untuk terapi medis, industri kabel, dan penanggalan karbon.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu memilih jenis akselerator paling tepat untuk terapi medis, industri kabel, dan penanggalan karbon.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 1: Pilihan arsitektur untuk tiga kasus nyata</em>.</li><li>Pendalaman materi mengenai subbab ini menyajikan latihan sintesis pengambilan keputusan desain.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa memilih akselerator paling berenergi tinggi untuk semua kasus tanpa memperhitungkan biaya dan ukuran.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemilihan mesin bertumpu pada keseimbangan energi, arus, mode CW/pulsed, ukuran fisik, dan biaya operasional.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Identifikasi kebutuhan partikel, $E$, dan $I$; 2. Evaluasi kandidat (Tandem, Siklotron, Linac); 3. Berikan justifikasi teknis singkat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Hitung perbandingan kasar energi yang dibutuhkan bagi: (a) penanggalan $^{14}\text{C}$ AMS ($\sim 3\text{–}6\text{ MV}$ Tandem), (b) isotop PET $^{18}\text{F}$ ($18\text{ MeV}$ siklotron), dan (c) terapi proton ($230\text{ MeV}$ siklotron superkonduktor). Berapa rasio energi (c) terhadap (b)? <em>Kunci singkat:</em> $230 / 18 \approx 12{,}8\times$ lebih tinggi. <em>Latihan:</em> Mengapa radioterapi sinar-X memilih linac elektron kompak $6\text{–}18\text{ MV}$ daripada siklotron?</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini menyajikan latihan sintesis pengambilan keputusan desain.</p>

  <h4>Keterkaitan</h4>
  <p>Konsep pada bagian ini menjembatani hasil <em>Peta utuh rantai percepatan dari sumber ion hingga target</em> dengan penerapan di <em>Evaluasi terpadu 2: Neraca energi, daya, dan perisai lengkap</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Memilih akselerator paling berenergi tinggi untuk semua kasus tanpa memperhitungkan biaya dan ukuran.</p>

  </details>

  <details>
  <summary><h3>C. Evaluasi terpadu 2: Neraca energi, daya, dan perisai lengkap</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menggabungkan hitungan rigiditas, daya berkas, pendinginan air, dan ketebalan beton.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menggabungkan hitungan rigiditas, daya berkas, pendinginan air, dan ketebalan beton.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Evaluasi terpadu 2: Neraca energi, daya, dan perisai lengkap</em>.</li><li>Pendalaman materi mengenai bab 1, 9, 11, dan 12 dalam satu kasus hitung terpadu.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menghitung perisai beton hanya untuk satu kali TVL padahal dosis awal ribuan kali di atas batas.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Satu perhitungan menyeluruh dari energi ke dimensi magnet, beban termal target, aliran air, dan ketebalan dinding beton TVL.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Hitung $B\rho$ dan radius $R$; 2. Hitung daya berkas $P = I \cdot E$ dan debit pendingin; 3. Evaluasi ketebalan beton $x = \mathrm{TVL}\log_{10}(I_0/I_{batas})$.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Untuk berkas proton $20\text{ MeV}$, $I = 100\,\mu\text{A}$ di target ($P = 2{,}0\text{ kW}$), hitung debit air pendingin target ($\Delta T = 10^\circ\text{C}$) dan tebal beton jika perlu atenuasi $10^4$ ($\mathrm{TVL} = 35\text{ cm}$)! <em>Kunci singkat:</em> Debit air $= 2.000 / (4.186 \times 10) \approx 0{,}048\text{ L/s}$ ($\approx 2{,}9\text{ L/menit}$); tebal beton $= 4 \times 35 = 140\text{ cm}$. <em>Latihan:</em> Hitung kembali tebal beton jika arus berkas dinaikkan $10\times$ menjadi $1\text{ mA}$.</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab ini mengintegrasikan Bab 1, 9, 11, dan 12 dalam satu kasus hitung terpadu.</p>

  <h4>Keterkaitan</h4>
  <p>Pembahasan ini memperluas cakupan <em>Evaluasi terpadu 1: Pilihan arsitektur untuk tiga kasus nyata</em> agar siap dipakai pada analisis <em>Penutup Buku 01 dan transisi ke Buku 02 (Synchrotron & Collider)</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menghitung perisai beton hanya untuk satu kali TVL padahal dosis awal ribuan kali di atas batas.</p>

  </details>

  <details>
  <summary><h3>D. Penutup Buku 01 dan transisi ke Buku 02 (Synchrotron & Collider)</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyimpulkan kompetensi akselerator sederhana dan membuka jalan ke mesin energi tinggi.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyimpulkan kompetensi akselerator sederhana dan membuka jalan ke mesin energi tinggi.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Penutup Buku 01 dan transisi ke Buku 02 (Synchrotron & Collider)</em>.</li><li>Pendalaman materi mengenai seluruh cakupan Buku 01 (<em>Siklotron dan Akselerator Sederhana</em>).</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menganggap prinsip siklotron klasik non-relativistik tetap berlaku saat memasuki studi collider $\text{TeV}$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Pemahaman menyeluruh mengenai siklotron, linac, RFQ, optika FODO, dan diagnostik menjadi fondasi kokoh untuk mempelajari cincin sinkrotron, dinamika betatron-sinkrotron, dan luminositas collider di Buku 02.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Arsipkan lembar rumus Buku 01; 2. Pastikan penguasaan kinematika relativistik; 3. Lanjutkan ke Buku 02 (Synchrotron dan Collider: LHC, LEP, dan RHIC).</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Cek kesiapan akhir Buku 01: untuk sebuah elektron di LEP berenergi $100\text{ GeV}$ ($mc^2 = 0{,}511\text{ MeV}$), hitung faktor Lorentz $\gamma$! <em>Kunci singkat:</em> $\gamma = 100.000 / 0{,}511 \approx 195.695$ (ultra-relativistik ekstrem!). <em>Latihan:</em> Bandingkan nilai $\gamma$ itu dengan proton $100\text{ GeV}$ ($\gamma \approx 106{,}6$).</p>

  <h4>Batas Cakupan</h4>
  <p>Subbab penutup ini menutup seluruh cakupan Buku 01 (<em>Siklotron dan Akselerator Sederhana</em>).</p>

  <h4>Keterkaitan</h4>
  <p>Agar alur perancangan dari <em>Evaluasi terpadu 2: Neraca energi, daya, dan perisai lengkap</em> utuh, parameter di sini diteruskan ke <em>Lampiran panduan cepat konstanta, rumus, dan aturan jempol</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Menganggap prinsip siklotron klasik non-relativistik tetap berlaku saat memasuki studi collider $\text{TeV}$.</p>

  </details>

  <details>
  <summary><h3>E. Lampiran panduan cepat konstanta, rumus, dan aturan jempol</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan satu lembar acuan cepat untuk seluruh rumus inti Buku 01.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan satu lembar acuan cepat untuk seluruh rumus inti Buku 01.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Lampiran panduan cepat konstanta, rumus, dan aturan jempol</em>.</li><li>Pendalaman materi mengenai lampiran ini berisi rujukan ringkas.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa lupa menambah $1$ saat menghitung $\gamma = 1 + K/(mc^2)$ dari energi kinetik $K$.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Lampiran merangkum $m_p c^2 = 938{,}3\text{ MeV}$, $m_e c^2 = 0{,}511\text{ MeV}$, $B\rho \approx pc\,(\text{GeV})/(0{,}3Z)$, $f_c(\text{proton}) \approx 15{,}2\text{ MHz/T}$, dan $1/F_{FODO} = d/f^2$.</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Periksa satuan sebelum substitusi; 2. Gunakan sebagai daftar cek cepat soal; 3. Rujuk Wiedemann (2015) untuk derivasi lengkap.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Verifikasi tiga angka cepat: hitung $\gamma$ proton $938\text{ MeV}$ kinetik, $B\rho$ elektron $3\text{ GeV}$, dan frekuensi siklotron proton pada $B = 1\text{ T}$! <em>Kunci singkat:</em> $\gamma = 2{,}0$; $B\rho = 10\text{ T}\cdot\text{m}$; $f_c \approx 15{,}2\text{ MHz}$. <em>Latihan:</em> Hitung energi kinetik proton pada $\gamma = 3{,}0$.</p>

  <h4>Batas Cakupan</h4>
  <p>Lampiran ini berisi rujukan ringkas tanpa menurunkan bukti baru.</p>

  <h4>Keterkaitan</h4>
  <p>Analisis teknis di subbab ini melengkapi <em>Penutup Buku 01 dan transisi ke Buku 02 (Synchrotron & Collider)</em> dan mendasari keputusan pada <em>Daftar istilah inti fisika akselerator dan satuan SI</em>. <em>Sumber:</em> Wiedemann, H. (2015), <em>Particle Accelerator Physics</em>, ed. 4, Springer, <a href="https://library.oapen.org/bitstream/handle/20.500.12657/23641/1/1006502.pdf">tautan OAPEN</a>, Bab 1–5 &amp; Bab 9</p>

  <h4>Kesalahan umum</h4>
  <p>Lupa menambah $1$ saat menghitung $\gamma = 1 + K/(mc^2)$ dari energi kinetik $K$.</p>

  </details>

  <details>
  <summary><h3>F. Daftar istilah inti fisika akselerator dan satuan SI</h3></summary>

  <p><strong>Catatan:</strong> Fokus kajian ini memastikan pembaca mampu menyediakan glosarium istilah teknis penting beserta satuan bakunya.</p>
  <p><strong>Brief:</strong></p>

  <h4>Tujuan</h4>
  <p>Pembaca mampu menyediakan glosarium istilah teknis penting beserta satuan bakunya.</p>

  <h4>Poin bahasan</h4>
  <ul><li>Cakupan inti dan motivasi fisis topik <em>Daftar istilah inti fisika akselerator dan satuan SI</em>.</li><li>Pendalaman materi mengenai glosarium ini memuat definisi istilah praktis.</li><li>Kewaspadaan konseptual untuk mencegah kekeliruan berupa menyamakan satuan Gray ($\text{Gy}$) dan Sievert ($\text{Sv}$) secara langsung untuk paparan radiasi neutron cepat.</li></ul>

  <h4>Definisi &amp; notasi</h4>
  <p>Glosarium mencakup emittance ($\text{mm}\cdot\text{mrad}$), rigiditas magnetik ($\text{T}\cdot\text{m}$), gradien kuadrupol ($\text{T/m}$), daya henti ($\text{MeV/mm}$), dan dosis serap ($\text{Gy}, \text{Sv}$).</p>

  <h4>Rumus &amp; prosedur</h4>
  <p>1. Gunakan istilah dan satuan seragam di seluruh laporan desain; 2. Bedakan dosis fisik ($\text{Gy}$) dari dosis ekuivalen biologis ($\text{Sv}$); 3. Pastikan konversi prefix ($\text{k, M, G, T}$) tepat.</p>

  <h4>Contoh &amp; latihan</h4>
  <p>Jika sebuah target menerima energi total $50\text{ J}$ dalam massa $2\text{ kg}$, hitung dosis serap fisik dalam satuan Gray ($\text{Gy} = \text{J/kg}$)! <em>Kunci singkat:</em> $50 / 2 = 25\text{ Gy}$. <em>Latihan:</em> Jika faktor bobot radiasi untuk foton adalah $1$ dan untuk neutron cepat adalah $10$, berapa dosis ekuivalen ($\text{Sv}$) dari $0{,}1\text{ Gy}$ masing-masing?</p>

  <h4>Batas Cakupan</h4>
  <p>Glosarium ini memuat definisi istilah praktis tanpa membahas sejarah penamaan satuan.</p>

  <h4>Keterkaitan</h4>
  <p>Subbab penutup ini mengintegrasikan alur sejak <em>Lampiran panduan cepat konstanta, rumus, dan aturan jempol</em> ke sintesis akhir. <em>Sumber:</em> Knoll, G. F. (2010), <em>Radiation Detection and Measurement</em>, ed. 4, John Wiley &amp; Sons, <a href="https://www.wiley.com/en-us/shop/general-physics/radiation-detection-and-measurement-4th-edition-p-9780470131480">tautan Wiley</a>, Bab 2</p>

  <h4>Kesalahan umum</h4>
  <p>Menyamakan satuan Gray ($\text{Gy}$) dan Sievert ($\text{Sv}$) secara langsung untuk paparan radiasi neutron cepat.</p>

  </details>

</details>

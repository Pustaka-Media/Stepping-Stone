<h1>Tiga Rezim Pelumasan: Kurva Stribeck dan Batas Kegagalan</h1>

<h2>Daftar Bab Buku 73</h2>

<p><strong>Bidang:</strong> 02. Teknik Mesin | <strong>Cabang:</strong> 01. Konstruksi dan Perancangan Mekanikal | <strong>Rumpun:</strong> Tribologi dan Pelumasan</p>
<p><strong>Batas Cakupan:</strong> kurva Stribeck (koefisien gesek terhadap bilangan Hersey ηN/P); rezim boundary, mixed, dan hydrodynamic/EHL secara konseptual; karakteristik gesekan dan keausan per rezim; transisi start-stop dan beban kejut; kriteria pemilihan pelumasan; pengaruh temperatur; pengantar pelumas padat menuju Buku 79; tanda lapangan; serta aplikasi roda gigi, bantalan luncur, ulir, cam, rantai, dan sendi engsel. Tidak membahas hukum gesekan dasar (Buku 71), evaluasi kekasaran permukaan (Buku 72), klasifikasi aditif/ISO VG penuh (Buku 74), pembentukan film EHL dan parameter Λ mendalam (Buku 76), desain bantalan hidrodinamik (Buku 06), mekanisme keausan mendalam (Buku 77), analisis oli bekas (Buku 78), pengukuran eksperimen kurva Stribeck (Buku 80), maupun diagnosis lapangan lengkap (Buku 81).</p>

<details>
<summary><h2>Bab 1: Kurva Stribeck: koefisien gesek terhadap bilangan Hersey</h2></summary>
<p><strong>Catatan:</strong> Bab pembuka mendefinisikan kurva Stribeck sebagai peta induk yang memplot koefisien gesek terhadap bilangan Hersey (viskositas × putaran / tekanan kontak) untuk memisahkan tiga rezim pelumasan.</p>

  <details>
  <summary><h3>A. Anatomi sumbu kurva Stribeck dan bilangan Hersey</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan variabel sumbu datar (bilangan Hersey ηN/P) dan sumbu tegak (koefisien gesek μ) serta satuan konsistennya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung bilangan Hersey dari viskositas dinamik, kecepatan putar, dan beban terproyeksi bantalan.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi sumbu datar \(H = \eta N / P\) (sering juga \(\eta \omega / P\) atau \(\eta U / W'\))</li><li>Definisi sumbu tegak koefisien gesek \(\mu = F_f / W\)</li><li>Pemakaian satuan SI konsisten agar perbandingan antar-bantalan sah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bilangan Hersey \(H = \frac{\eta N}{P}\) (tak berdimensi bila \(N\) dalam rev/s dan \(P = W/(LD)\) dalam Pa, \(\eta\) dalam Pa·s) (Stachowiak &amp; Batchelor, 2014; Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Konversikan viskositas dinamik \(\eta\) ke Pa·s. (2) Ubah putaran \(N\) ke putaran per detik (rev/s). (3) Hitung tekanan proyeksi \(P = W/(LD)\) dalam Pa, lalu hitung \(H = \eta N / P\).</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan jurnal berdiameter \(D = 0{,}05\text{ m}\), panjang \(L = 0{,}05\text{ m}\), beban \(W = 5000\text{ N}\), putaran \(N = 1800\text{ rpm}\) (\(30\text{ rev/s}\)), dan oli \(\eta = 0{,}04\text{ Pa}\cdot\text{s}\): diperoleh \(P = \frac{5000}{0{,}0025} = 2{,}0 \times 10^6\text{ Pa}\) dan \(H = \frac{0{,}04 \times 30}{2{,}0 \times 10^6} = 6{,}0 \times 10^{-7}\). Latihan: hitung bilangan Hersey bila beban \(W\) dinaikkan dua kali lipat menjadi \(10000\text{ N}\).</p>
  <h4>Batas Cakupan</h4><p>Pengukuran eksperimen langsung kurva Stribeck pada tribometer merupakan milik Buku 80 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Melanjutkan hukum gesekan dasar dari Buku 71 ke peta rezim pelumasan di seluruh Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Memasukkan \(N\) dalam rpm atau viskositas dalam cP langsung tanpa konversi ke rev/s dan Pa·s saat membandingkan dua data.</p>
  </details>

  <details>
  <summary><h3>B. Tiga zona utama: boundary, mixed, dan hydrodynamic</h3></summary>
  <p><strong>Catatan:</strong> Memetakan tiga rezim di sepanjang sumbu datar dari kiri (Her­sey rendah) ke kanan (Hersey tinggi).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengenali letak serta ciri umum kurva μ pada rezim boundary, mixed, dan hydrodynamic/EHL.</p>
  <h4>Poin bahasan</h4><ul><li>Sisi kiri (\(H\) rendah): rezim boundary dengan \(\mu\) tinggi dan datar (\(\approx 0{,}08\text{–}0{,}15\))</li><li>Zona lembah tengah: rezim mixed dengan \(\mu\) turun tajam menuju titik minimum</li><li>Sisi kanan (\(H\) tinggi): rezim hydrodynamic/EHL dengan \(\mu\) naik perlahan karena geser viskos</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rentang tipikal koefisien gesek: boundary (\(\approx 0{,}08\text{–}0{,}15\)), mixed (\(\approx 0{,}01\text{–}0{,}08\)), hydrodynamic (\(\approx 0{,}001\text{–}0{,}01\)) (Bhushan, 2013; Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bagi sumbu datar ke dalam tiga zona berdasarkan bentuk kemiringan kurva. (2) Tandai titik minimum koefisien gesek \(\mu_{\min}\) sebagai peralihan dari mixed ke full-film. (3) Pastikan selalu merujuk ke satu nilai kekasaran permukaan tertentu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan jurnal yang sedang dipercepat dari \(0\) ke \(3000\text{ rpm}\), koefisien gesek awalnya tinggi (\(\approx 0{,}12\)) saat start, anjlok tajam di dekat \(300\text{ rpm}\) hingga \(\approx 0{,}003\), lalu naik perlahan ke \(\approx 0{,}006\) pada \(3000\text{ rpm}\). Latihan: jelaskan secara kualitatif mengapa gesekan justru mulai <em>naik</em> lagi di rezim hydrodynamic.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan Reynolds dan pembentukan film tebal EHL mendalam dibahas di Buku 76 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.A. Menjadi kerangka bagi Bab 2 (boundary), Bab 3 (mixed), dan Bab 4 (hydrodynamic).</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien gesek selalu terus turun menuju nol seiring bertambahnya kecepatan putar.</p>
  </details>

  <details>
  <summary><h3>C. Titik minimum gesekan dan margin keamanan desain</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa titik \(\mu_{\min}\) bukan tempat paling aman untuk beroperasi secara terus-menerus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan alasan perancang menempatkan titik kerja agak ke kanan dari titik minimum kurva Stribeck.</p>
  <h4>Poin bahasan</h4><ul><li>Posisi \(\mu_{\min}\) berimpit dengan puncak ancaman kontak asperity bila ada gangguan</li><li>Sensitivitas tinggi di lereng kiri: sedikit kenaikan suhu langsung menjatuhkan sistem ke mixed/boundary</li><li>Aturan margin desain: beroperasi cukup jauh di sisi kanan \(\mu_{\min}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Margin operasi hidrodinamik: \(H_{\mathrm{kerja}} &gt; H_{\mathrm{min}}\) dengan cadangan terhadap kenaikan suhu dan beban kejut (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Temukan posisi \(H_{\min}\) tempat \(\mu\) mencapai lembah terdalam. (2) Evaluasi skenario terburuk (suhu naik, viskositas turun \(30\%\), beban naik \(20\%\)). (3) Pastikan titik kerja terburuk tetap berada di kanan \(H_{\min}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Bila titik kerja normal disetel tepat di \(\mu_{\min}\) dengan \(H = 2{,}0 \times 10^{-7}\), penurunan viskositas oli \(25\%\) akibat cuaca panas langsung mendorong bantalan ke \(H = 1{,}5 \times 10^{-7}\) di lereng kiri tempat keausan melonjak tajam. Latihan: bila \(H_{\mathrm{desain}} = 4{,}0 \times 10^{-7}\), uji apakah ia tetap aman di atas \(H_{\min} = 2{,}0 \times 10^{-7}\) saat viskositas turun \(40\%\).</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung nilai minimum spesifik untuk geometri bantalan tertentu (milik Buku 06) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 1.B ke kriteria pemilihan pelumasan di Bab 7.</p>
  <h4>Kesalahan umum</h4><p>Memilih viskositas oli sekadar untuk meminimalkan gesekan sesaat di titik \(\mu_{\min}\) tanpa margin gangguan.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan konseptual Stribeck dengan rasio ketebalan film</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan gambaran intuitif bahwa bergerak ke kanan pada sumbu Hersey berarti menaikkan rasio ketebalan film terhadap kekasaran.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan tiga rezim Stribeck dengan posisi relatif antara puncak asperity permukaan lawan dan ketebalan film oli.</p>
  <h4>Poin bahasan</h4><ul><li>Boundary: puncak asperity menembus film dan bersentuhan langsung</li><li>Mixed: sebagian beban ditopang asperity, sebagian oleh tekanan hidrodinamik oli</li><li>Full-film: kedua permukaan sepenuhnya terpisah oleh lapisan fluida kontinu</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gambaran konseptual nisbah ketebalan film \(h_{\min}\) terhadap kekasaran gabungan permukaan \(\sigma\) (merujuk definisi formal di Buku 76) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ingat kembali tinggi puncak kekasaran \(R_a, R_q\) dari Buku 72. (2) Bandingkan secara kualitatif apakah film oli lebih tipis, setara, atau lebih tebal dari puncak kekasaran. (3) Petakan ke zona kiri, tengah, atau kanan kurva Stribeck.</p>
  <h4>Contoh &amp; latihan</h4><p>Permukaan baja yang dihaluskan (finishing halus) membutuhkan ketebalan film oli lebih tipis untuk mencapai pemisahan penuh dibanding permukaan hasil bubut kasar. Latihan: jelaskan ke arah mana batas transisi mixed-ke-hydrodynamic bergeser apabila kekasaran permukaan diperbesar dua kali lipat.</p>
  <h4>Batas Cakupan</h4><p>Rumus parameter film spesifik \(\Lambda = h_{\min}/\sigma\) secara lengkap dibahas di Buku 76 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menautkan langsung Buku 72 (kekasaran) dan Buku 76 (film EHL) melalui Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Mengira dua bantalan berkecepatan sama selalu berada di rezim yang sama tanpa memerhatikan kekasaran permukaannya.</p>
  </details>

  <details>
  <summary><h3>E. Skala logaritmik pada sumbu datar kurva Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa kurva Stribeck industri hampir selalu digambar menggunakan skala logaritmik pada sumbu Hersey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membaca perubahan satu dekade (faktor 10×) pada sumbu logaritmik tanpa salah menafsirkan jarak visual.</p>
  <h4>Poin bahasan</h4><ul><li>Rentang bilangan Hersey melintasi 3 hingga 5 orde besaran</li><li>Sumbu linier memadatkan zona boundary dan mixed hingga tak terbaca</li><li>Cara membaca nilai antara \(10^{-7}\) dan \(10^{-6}\) pada plot semilog</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skala semilog: \(\mu\) (linier atau log) terhadap \(\log_{10}(\eta N / P)\) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa tanda tick utama pada sumbu datar (\(10^{-8}, 10^{-7}, 10^{-6}\)). (2) Ingat bahwa setiap jarak sama mewakili perkalian 10, bukan penjumlahan tetap. (3) Baca lebar zona mixed dalam orde besaran sebelum membandingkan dua oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada plot semilog, titik tengah visual di antara \(10^{-7}\) dan \(10^{-6}\) bukanlah \(5{,}5 \times 10^{-7}\), melainkan \(\sqrt{10^{-7}\cdot 10^{-6}} \approx 3{,}16 \times 10^{-7}\)! Latihan: tentukan nilai bilangan Hersey di titik tengah visual antara \(10^{-6}\) dan \(10^{-4}\) pada sumbu logaritmik.</p>
  <h4>Batas Cakupan</h4><p>Hanya berfokus pada pembacaan grafik konseptual; plotting data uji dibahas di Buku 80 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 1 dan mencegah salah tafsir grafik pada Bab 10.</p>
  <h4>Kesalahan umum</h4><p>Melakukan interpolasi linier secara visual di antara dua garis dekade pada sumbu logaritmik.</p>
  </details>

</details>

<details>
<summary><h2>Bab 2: Rezim pelumasan batas (boundary) dan peran lapisan aditif</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah kondisi saat film fluida terlalu tipis untuk memisahkan asperity, sehingga beban ditanggung penuh oleh kontak padat yang dilindungi lapisan tipis aditif teradsorpsi atau bereaksi kimia.</p>

  <details>
  <summary><h3>A. Ciri fisik kontak padat pada rezim pelumasan batas</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pada rezim boundary, viskositas fluida hampir tidak memengaruhi nilai koefisien gesek.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan peran viskositas curah (bulk viscosity) dari kimia permukaan pada rezim boundary.</p>
  <h4>Poin bahasan</h4><ul><li>Ketebalan lapisan film hanya seukuran beberapa lapis molekul (nanometer)</li><li>Beban normal dipikul hampir 100% oleh puncak asperity yang terdeformasi</li><li>Koefisien gesek stabil di sekitar \(0{,}08\text{–}0{,}15\) tanpa bergantung kuat pada kecepatan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gesekan boundary \(\mu_b \approx \frac{\tau_f}{H_s}\), ditentukan oleh kekuatan geser lapisan tipis \(\tau_f\) dan kekerasan substrat \(H_s\) (Bowden &amp; Tabor; Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa nilai bilangan Hersey yang sangat rendah (saat start, berhenti, atau beban sangat tinggi). (2) Amati apakah perubahan kecil pada kecepatan tidak menurunkan \(\mu\). (3) Simpulkan bahwa perlindungan bergantung pada lapisan batas permukaan, bukan ketebalan oli curah.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti oli encer ISO VG 32 dengan oli kental ISO VG 150 pada engsel pintu yang berputar sangat lambat hanya sedikit mengubah gaya geser awalnya karena keduanya sama-sama bekerja di rezim boundary. Latihan: jelaskan mengapa lapisan tipis teradsorpsi mengurangi \(\mu\) dari kontak kering (\(\approx 0{,}5\)) menjadi \(\approx 0{,}1\).</p>
  <h4>Batas Cakupan</h4><p>Model adhesi mikroskopik junction theory penuh dibahas di Buku 71 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.B. Berlanjut ke jenis lapisan aditif di 2.B–2.C.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa sekadar menaikkan viskositas oli pasti menyelesaikan masalah keausan pada kontak berkecepatan mendekati nol.</p>
  </details>

  <details>
  <summary><h3>B. Lapisan aditif teradsorpsi fisik (friction modifier / oiliness)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan molekul polar (seperti asam lemak atau ester) yang menempel membentuk lapisan karpet molekuler pada logam.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan cara kerja lapisan polar pada beban sedang dan suhu rendah hingga menengah.</p>
  <h4>Poin bahasan</h4><ul><li>Ujung kepala polar melekat pada oksida logam; ekor hidrokarbon mengarah keluar</li><li>Penurunan gaya geser antara permukaan lawan yang saling bergesekan</li><li>Batas suhu desorpsi: lapisan terlepas saat temperatur kontak melampaui ambang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Adsorpsi fisik (physisorption): lapisan molekuler reversibel berketebalan orde nm (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah kontak berada pada suhu moderat dan tekanan kontak tidak ekstrem. (2) Lapisan polar membentuk penghalang berenergi geser rendah. (3) Bila suhu naik melewati titik leleh/desorpsi lapisan, gesekan melonjak menuju kontak logam-ke-logam.</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak nabati atau aditif ester sering memiliki koefisien gesek boundary rendah pada suhu ruang karena rantai asam lemak polarnya kuat menempel di baja, tetapi cepat kehilangan perlindungan bila suhu terlalu tinggi. Latihan: sebutkan perbedaan antara adsorpsi fisik dan reaksi kimia aditif terhadap panas.</p>
  <h4>Batas Cakupan</h4><p>Kimia formulasi lengkap aditif pelumas menjadi bahasan pengantar di Buku 74 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 2.A ke peran aditif anti-wear dan EP pada 2.C.</p>
  <h4>Kesalahan umum</h4><p>Mengira lapisan teradsorpsi bersifat permanen dan tahan terhadap panas tinggi tak terbatas.</p>
  </details>

  <details>
  <summary><h3>C. Lapisan reaksi kimia: aditif anti-wear (AW) dan extreme pressure (EP)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pembentukan tribofilm pelindung melalui reaksi kimia aktif saat suhu dan tekanan kontak meningkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pemicu kerja serta risiko korosi antara aditif AW (misal ZDDP) dan aditif EP (sulfur-fosfor).</p>
  <h4>Poin bahasan</h4><ul><li>Aditif AW aktif pada beban menengah untuk membentuk film tipis fosfat/seng pelindung</li><li>Aditif EP aktif pada tekanan dan suhu kilat (flash temperature) sangat tinggi untuk mencegah las dingin (scuffing)</li><li>Trade-off kimia: aditif EP terlalu agresif dapat memicu korosi pada logam kuning (kuningan/perunggu)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tribofilm hasil reaksi kimia (chemisorption/reaction film) dengan ketahanan beban jauh di atas lapisan polar (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah tekanan kontak ekstrem (misal roda gigi hypoid) atau moderat (sistem hidrolik). (2) Gunakan aditif AW untuk perlindungan aus rutin dan EP untuk mencegah pengelasan asperity. (3) Periksa kompatibilitas logam kuning sebelum memilih oli EP.</p>
  <h4>Contoh &amp; latihan</h4><p>Oli roda gigi hypoid berspesifikasi EP mengandung senyawa sulfur-fosfor aktif yang membentuk lapisan besi sulfida mudah tergeser saat puncak gigi terancam menyatu akibat panas gesek lokal. Latihan: jelaskan mengapa oli EP tertentu tidak boleh sembarangan dipakai pada sinkronizer transmisi berbahan kuningan.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi spesifikasi API GL-4/GL-5 dan SAE dibahas khusus di Buku 74 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menautkan Buku 73 dengan Buku 74 (aditif pelumas).</p>
  <h4>Kesalahan umum</h4><p>Mengira aditif EP berfungsi dengan cara mengentalkan viskositas oli.</p>
  </details>

  <details>
  <summary><h3>D. Energi panas gesek dan risiko flash temperature</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa koefisien gesek boundary yang tinggi membangkitkan panas lokal intens di titik kontak asperity.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung daya gesek total \(P_f = \mu W v\) dan mengenali bahaya kenaikan suhu permukaan.</p>
  <h4>Poin bahasan</h4><ul><li>Panas gesek proporsional terhadap \(\mu \cdot W \cdot v\)</li><li>Flash temperature lokal jauh melampaui suhu rata-rata oli di karter</li><li>Umpan balik positif bahaya: panas \(\to\) viskositas turun \(\to\) gesek naik \(\to\) makin panas</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Daya hilang gesek \(P_f = \mu W v\) (W), dengan beban \(W\) (N) dan kelajuan geser \(v\) (m/s) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung daya gesek \(P_f = \mu W v\) pada kondisi boundary. (2) Bandingkan dengan kondisi hidrodinamik (yang sering 20–50 kali lebih kecil). (3) Periksa apakah laju pembuangan panas mampu mencegah overheating lokal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila beban \(W = 4000\text{ N}\) bergeser dengan \(v = 1{,}5\text{ m/s}\) pada rezim boundary (\(\mu = 0{,}10\)), daya panas yang dilepas mencapai \(P_f = 0{,}10 \times 4000 \times 1{,}5 = 600\text{ W}\) (setara setrika listrik kecil terfokus di area kontak sempit!). Latihan: hitung penurunan daya panas bila sistem berpindah ke rezim hidrodinamik (\(\mu = 0{,}004\)).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan integral suhu kilat Blok/Jaeger di luar cakupan Buku 73 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan pemahaman bahaya di Bab 8 dan pergeseran suhu di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menilai keamanan panas bantalan hanya dari suhu dinding luar rumah bantalan.</p>
  </details>

  <details>
  <summary><h3>E. Contoh mesin dan elemen yang sering bekerja di rezim boundary</h3></summary>
  <p><strong>Catatan:</strong> Menginventarisasi elemen mekanis nyata yang secara rutin melewati atau menetap pada rezim boundary.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengidentifikasi komponen mana yang membutuhkan perlindungan AW/EP tinggi atau pelumas padat.</p>
  <h4>Poin bahasan</h4><ul><li>Bantalan luncur pada saat start dan stop (putaran rendah)</li><li>Engsel, sendi pin, dan mekanisme gerak bolak-balik lambat</li><li>Ring piston di sekitar titik mati atas (TMA) dan bawah (TMB) saat kecepatan sesaat nol</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kondisi kecepatan sesaat \(v \approx 0\) memaksa bilangan Hersey \(H \to 0\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cari fase siklus di mana kecepatan relatif mendekati nol atau beban mencapai puncak. (2) Tandai lokasi tersebut sebagai zona boundary. (3) Pastikan aditif atau geometri penyimpan oli memadai di lokasi itu.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin pembakaran dalam, meskipun tengah langkah piston terlumasi hidrodinamik baik, di dekat titik mati atas kecepatan piston berhenti sejenak (\(v = 0\)) sambil menanggung tekanan pembakaran maksimum — memaksa ring piston masuk ke rezim boundary. Latihan: sebutkan dua momen selama satu hari operasi pompa sentrifugal saat bantalannya pasti memasuki rezim boundary.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan rinci sendi engsel dan rantai diulas di Bab 18 dan Bab 19 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Prasyarat untuk studi kasus transisi start-stop di Bab 6 dan Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa mesin berkecepatan nominal tinggi tidak pernah mengalami pelumasan boundary.</p>
  </details>

  <details>
  <summary><h3>F. Batas aman operasi dan indikator kegagalan rezim boundary</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan rezim boundary masih dapat ditoleransi (sementara/ringan) dan kapan ia berubah menjadi keausan parah (scuffing/seizure).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali batas kegagalan pelumasan batas dari kombinasi tekanan, kecepatan, dan panas.</p>
  <h4>Poin bahasan</h4><ul><li>Parameter beban-kecepatan PV (Tekanan × Kecepatan geser)</li><li>Tanda transisi dari mild boundary wear ke severe scuffing</li><li>Tindakan pencegahan: pelumas padat, aditif EP, atau perancangan ulang bantalan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor batas beban-kecepatan \(PV = P \cdot v\) (MPa·m/s) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung tekanan proyeksi \(P\) (MPa) dan kecepatan geser \(v\) (m/s). (2) Kalikan untuk memperoleh nilai \(PV\). (3) Bandingkan terhadap batas material bushing/aditif yang diizinkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bushing perunggu berpelumas tipis beroperasi dengan \(P = 2\text{ MPa}\) dan \(v = 0{,}5\text{ m/s}\) sehingga \(PV = 1{,}0\text{ MPa}\cdot\text{m/s}\); menaikkan kecepatan ke \(2\text{ m/s}\) tanpa film penuh mendorong \(PV = 4{,}0\) dan memicu pemanasan cepat serta pengikisan. Latihan: bila batas aman \(PV\) suatu bushing polimer adalah \(0{,}5\text{ MPa}\cdot\text{m/s}\), berapa tekanan maksimum saat \(v = 0{,}25\text{ m/s}\)?</p>
  <h4>Batas Cakupan</h4><p>Nilai tabel \(PV\) spesifik material dikelola pada Buku 79 / katalog pabrikan bushing (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 2 dan mengantar ke zona transisi mixed di Bab 3.</p>
  <h4>Kesalahan umum</h4><p>Memakai satu nilai \(P\) rendah saja sebagai jaminan aman tanpa memeriksa perkaliannya dengan kecepatan \(v\).</p>
  </details>

</details>

<details>
<summary><h2>Bab 3: Rezim pelumasan campuran (mixed) antara kontak asperity dan film</h2></summary>
<p><strong>Catatan:</strong> Bab ini menguraikan zona transisi paling sensitif pada kurva Stribeck, ketika beban dipikul bersama oleh sebagian tekanan fluida dan sebagian kontak puncak asperity.</p>

  <details>
  <summary><h3>A. Pembagian beban antara tekanan fluida dan asperity</h3></summary>
  <p><strong>Catatan:</strong> Memodelkan neraca beban total \(W = W_h + W_a\) dan koefisien gesek tertimbang di rezim mixed.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung koefisien gesek campuran rata-rata dari fraksi beban padat \(\alpha_a\) dan fluida \(1 - \alpha_a\).</p>
  <h4>Poin bahasan</h4><ul><li>Beban total \(W = W_{\mathrm{hydro}} + W_{\mathrm{asperity}}\)</li><li>Koefisien gesek rata-rata \(\mu_{\mathrm{mix}} = \alpha_a \mu_b + (1 - \alpha_a)\mu_h\)</li><li>Penurunan cepat \(\alpha_a\) saat bilangan Hersey bertambah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\mu_{\mathrm{mix}} = \alpha_a \mu_b + (1 - \alpha_a)\mu_h\), dengan \(0 &lt; \alpha_a &lt; 1\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan koefisien gesek boundary \(\mu_b\) dan hidrodinamik \(\mu_h\). (2) Estimasi fraksi beban yang ditopang asperity \(\alpha_a\). (3) Hitung rata-rata tertimbang untuk memperoleh \(\mu_{\mathrm{mix}}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika \(\mu_b = 0{,}10\), \(\mu_h = 0{,}004\), dan \(30\%\) beban masih ditopang asperity (\(\alpha_a = 0{,}30\)), maka \(\mu_{\mathrm{mix}} = 0{,}30(0{,}10) + 0{,}70(0{,}004) = 0{,}0328\). Latihan: hitung \(\mu_{\mathrm{mix}}\) bila fraksi beban asperity turun menjadi \(5\%\).</p>
  <h4>Batas Cakupan</h4><p>Distribusi statistik asperity Greenwood–Williamson tingkat lanjut dibahas di Buku 72 dan Buku 76 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.B dan 2.A. Berlanjut ke dinamika penurunan \(\mu\) di 3.B.</p>
  <h4>Kesalahan umum</h4><p>Menjumlahkan langsung \(\mu_b + \mu_h\) alih-alih memakai rata-rata tertimbang fraksi beban.</p>
  </details>

  <details>
  <summary><h3>B. Mengapa kurva gesek turun tajam di zona mixed</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme pergeseran beban ke fluida seiring naiknya kecepatan atau viskositas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan mengapa lereng zona mixed merupakan bagian paling curam pada kurva Stribeck.</p>
  <h4>Poin bahasan</h4><ul><li>Kenaikan kecepatan memicu tekanan hidrodinamik awal yang mengangkat permukaan</li><li>Puncak-puncak asperity tertinggi mulai terlepas satu demi satu</li><li>Dominasi komponen gesekan padat yang jauh lebih besar membuat penurunan \(\mu\) terasa drastis</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gradien negatif curam: \(\frac{d\mu}{dH} &lt; 0\) di seluruh zona mixed (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Mulai dari batas kiri zona mixed. (2) Naikkan \(H\) secara bertahap dan amati menyusutnya luas kontak asperity nyata. (3) Catat saat \(\alpha_a \to 0\) ketika seluruh beban beralih ke fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Begitu kecepatan poros meningkat cukup untuk mengangkat separuh beban lewat baji oli, koefisien gesek bantalan langsung anjlok hampir setengahnya — menunjukkan mengapa peningkatan kecil putaran di fase start sangat mengurangi panas. Latihan: jelaskan efeknya terhadap posisi kurva mixed bila kekasaran permukaan diperhalus melalui proses honing.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan detail laju pemisahan memakai distribusi tinggi puncak permukaan berada di Buku 72 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung 3.A dengan kemiringan negatif kurva Stribeck (1.B).</p>
  <h4>Kesalahan umum</h4><p>Menyangka penurunan \(\mu\) pada zona mixed disebabkan oleh melunaknya viskositas oli akibat panas.</p>
  </details>

  <details>
  <summary><h3>C. Running-in (penyesuaian awal) pada rezim mixed</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan fenomena penghalusan puncak asperity tertinggi pada jam-jam pertama operasi mesin baru.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan keausan running-in yang menguntungkan dari keausan abrasif/adhesif merusak.</p>
  <h4>Poin bahasan</h4><ul><li>Puncak asperity tajam terkikis ringan menjadi dataran mikro lebih halus</li><li>Peningkatan area tumpu membuat transisi ke hidrodinamik lebih mudah tercapai</li><li>Kebutuhan penggantian oli awal untuk membuang serpihan halus running-in</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Running-in: penurunan bertahap \(R_a\) dan \(\alpha_a\) selama fase awal operasi terkontrol (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jalankan mesin baru pada beban bertahap rendah-menengah sesuai prosedur pabrikan. (2) Amati penurunan bertahap suhu dan koefisien gesek seiring waktu. (3) Lakukan penggantian oli perdana setelah fase running-in selesai.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin mobil atau gearbox industri baru, puncak kekasaran mikroskopik aus terkendali dalam beberapa jam pertama sehingga kurva Stribeck bergeser sedikit ke kiri dan operasi normal menjadi lebih dingin dan efisien. Latihan: sebutkan risiko yang terjadi bila mesin baru langsung dipaksa menanggung beban penuh pada suhu tinggi sebelum running-in.</p>
  <h4>Batas Cakupan</h4><p>Mekanisme keausan abrasif/adhesif mendalam menjadi cakupan Buku 77 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 72 (kekasaran) dengan transisi rezim di Bab 6.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan penggantian oli awal setelah periode running-in sehingga serpihan mikro mempercepat keausan.</p>
  </details>

  <details>
  <summary><h3>D. Ketidakstabilan gesekan (stick-slip) pada lereng negatif</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa kemiringan negatif \(\frac{d\mu}{dH} &lt; 0\) dapat memicu getaran dan bunyi berdecit (stick-slip).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan kaitan antara lereng negatif kurva Stribeck dengan fenomena stick-slip pada rel geser lambat.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan naik \(\to\) gesekan turun \(\to\) luncuran makin cepat \(\to\) pegas/struktur mengendur</li><li>Contoh klasik: rel mesin bubut, wiper kaca, dan rem berdecit</li><li>Peran aditif friction modifier untuk meratakan lereng negatif</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Syarat rawan stick-slip: \(\frac{d\mu}{dv} &lt; 0\) pada kecepatan luncur rendah (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah titik kerja elemen geser jatuh di lereng kiri yang curam. (2) Amati munculnya gerakan tersendat-sendat atau suara decitan periodik. (3) Redam dengan menaikkan kekakuan struktur, memakai oli anti stick-slip (way oil), atau menaikkan kecepatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Meja geser mesin frais yang bergerak sangat lambat di rezim mixed mudah mengalami stick-slip jika memakai oli biasa; memakai oli jalur geser (slideway oil) beraditif polar membuat kurva gesek datar atau sedikit menanjak sehingga gerak menjadi mulus. Latihan: jelaskan ke arah mana titik kerja harus digeser pada kurva Stribeck untuk menghilangkan pemicu stick-slip.</p>
  <h4>Batas Cakupan</h4><p>Model getaran massa-pegas non-linier stick-slip berada di rumpun Getaran Mekanik (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 3.B ke gejala lapangan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua decitan pada rel geser disebabkan oleh kelonggaran baut tanpa memeriksa rezim pelumasannya.</p>
  </details>

  <details>
  <summary><h3>E. Contoh aplikasi yang sengaja bekerja di rezim mixed</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sebagian kontak industri (seperti cam-follower dan roda gigi tertentu) tak terhindarkan beroperasi di rezim mixed.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan syarat agar operasi di rezim mixed tetap memiliki umur pakai memadai.</p>
  <h4>Poin bahasan</h4><ul><li>Kontak cam-follower dan roda gigi berbeban tinggi-putaran sedang</li><li>Kewajiban memadukan permukaan halus/keras dengan aditif AW/EP</li><li>Pemanfaatan tekstur mikro penampung oli</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kombinasi desain aman mixed-film: kekerasan permukaan tinggi + kekasaran rendah + paket aditif AW/EP (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan komponen memakai material permukaan tahan aus (misal baja diperkeras). (2) Gunakan aditif AW/EP sesuai spesifikasi beban. (3) Pantau suhu dan kebersihan oli secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada sistem katup mesin (cam dan tappet), tekanan kontak yang sangat besar dan kecepatan yang berubah-ubah sepanjang putaran membuat kontak secara rutin masuk ke rezim mixed, sehingga oli mesin modern wajib mengandung aditif AW (seperti ZDDP). Latihan: sebutkan perbedaan strategi pelumasan antara bantalan jurnal hidrodinamik murni dan kontak cam-follower.</p>
  <h4>Batas Cakupan</h4><p>Analisis mendalam kontak cam dan ulir dilanjutkan di Bab 9 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 3 dan mengantar ke rezim film penuh di Bab 4.</p>
  <h4>Kesalahan umum</h4><p>Menganggap semua elemen mesin yang bekerja di rezim mixed pasti segera rusak dalam hitungan menit.</p>
  </details>

</details>

<details>
<summary><h2>Bab 4: Rezim hidrodinamik dan elasto-hidrodinamik secara konseptual</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedakan secara konseptual pelumasan hidrodinamik (HL, kontak konformal bertekanan sedang) dari elasto-hidrodinamik (EHL, kontak non-konformal bertekanan sangat tinggi).</p>

  <details>
  <summary><h3>A. Mekanisme baji oli (oil wedge) pada pelumasan hidrodinamik</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif bagaimana gerak relatif dua permukaan yang membentuk celah menyempit menciptakan tekanan fluida penyangga beban.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga syarat geometris dan fisis terbentuknya film hidrodinamik penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Syarat 1: adanya fluida kental yang mengisi celah</li><li>Syarat 2: adanya kecepatan relatif antar-permukaan</li><li>Syarat 3: adanya bentuk celah menyempit (converging wedge)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga syarat film hidrodinamik (HL): viskositas \(\eta &gt; 0\), kecepatan relatif \(U &gt; 0\), dan geometri baji menyempit (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa ketersediaan pasokan oli kontinu di sisi masuk celah. (2) Pastikan terdapat gerak relatif yang menarik oli ke dalam celah. (3) Verifikasi adanya eksentrisitas atau kemiringan yang membentuk baji menyempit.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan jurnal, poros yang berputar secara alami bergeser sedikit miring terhadap pusat selubung sehingga membentuk celah berbentuk sabit menyempit yang memompa oli dan mengangkat poros sepenuhnya lepas dari logam selubung. Latihan: jelaskan apa yang terjadi bila dua pelat sejajar penuh (tanpa kemiringan) digeser relatif satu sama lain.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan Reynolds dan hitungan ketebalan film penuh merupakan milik Buku 76 dan Buku 06 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.B. Berlanjut ke geser viskos 4.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira tekanan hidrodinamik berasal dari pompa oli luar (itu adalah pelumasan hidrostatik, bukan hidrodinamik).</p>
  </details>

  <details>
  <summary><h3>B. Gesekan viskos murni dan naiknya μ di sisi kanan Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan rumus gaya geser Newton sederhana untuk menunjukkan mengapa gesekan naik perlahan seiring naiknya viskositas atau kecepatan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya geser viskos \(\tau = \eta \frac{U}{h}\) pada lapisan film penuh sederhana.</p>
  <h4>Poin bahasan</h4><ul><li>Hukum viskositas Newton: \(\tau = \eta \frac{U}{h}\)</li><li>Pembagian dengan beban menghasilkan tren linier ringan \(\mu \propto \frac{\eta U}{P} = H\)</li><li>Tidak ada kontak padat sehingga keausan permukaan mendekati nol</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gaya geser viskos: \(F_f = \eta A \frac{U}{h}\); koefisien gesek film penuh \(\mu \propto H\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Samakan satuan \(\eta\) (Pa·s), \(A\) (m²), \(U\) (m/s), dan \(h\) (m). (2) Hitung \(F_f = \eta A U/h\). (3) Bagi \(F_f\) dengan beban normal \(W\) untuk memperoleh \(\mu\).</p>
  <h4>Contoh &amp; latihan</h4><p>Lapisan oli \(\eta = 0{,}05\text{ Pa}\cdot\text{s}\) seluas \(A = 0{,}004\text{ m}^2\) berketebalan \(h = 20\ \mu\text{m}\) pada \(U = 4\text{ m/s}\) menghasilkan gaya geser \(F_f = 0{,}05 \times 0{,}004 \times \frac{4}{20\times 10^{-6}} = 40\text{ N}\); bila beban \(W = 10000\text{ N}\), maka \(\mu = 0{,}004\). Latihan: hitung \(\mu\) bila kecepatan digandakan ke \(8\text{ m/s}\) pada ketebalan film tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemanasan geser adiabatik yang menurunkan \(\eta\) secara lokal (Buku 76) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menjawab tuntas mengapa lereng kanan kurva Stribeck menanjak.</p>
  <h4>Kesalahan umum</h4><p>Lupa mengubah mikrometer (\(\mu\text{m}\)) ke meter saat memakai rumus gaya geser Newton.</p>
  </details>

  <details>
  <summary><h3>C. Pelumasan elasto-hidrodinamik (EHL) pada kontak non-konformal</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep EHL saat tekanan kontak sangat tinggi (orde GPa) pada bola, rol, dan gigi roda gigi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan dua mekanisme utama yang menyelamatkan film oli pada kontak titik/garis bertekanan tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Deformasi elastis permukaan logam meratakan area kontak menjadi lebih lebar</li><li>Kenaikan drastis viskositas oli terhadap tekanan ekstrem (piezoviscosity)</li><li>Pembentukan film sangat tipis (\(\approx 0{,}1\text{–}1\ \mu\text{m}\)) namun sangat kaku</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kontak non-konformal (bantalan gelinding, roda gigi, cam) bekerja pada tekanan Hertz orde \(0{,}5\text{–}3\text{ GPa}\) (Hamrock, Schmid, &amp; Jacobson, 2004; Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kenali apakah geometri kontak berupa permukaan saling melingkupi (konformal) atau hanya garis/titik (non-konformal). (2) Pada kontak non-konformal berbeban tinggi, tandai sebagai kandidat EHL. (3) Perhatikan sensitivitas tinggi terhadap kebersihan partikel karena filmnya sangat tipis.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan bola berputar cepat, oli yang terjepit di bawah tekanan \(1\text{ GPa}\) sesaat berubah perilaku menyerupai padatan kaca tipis yang mampu memisahkan bola dari lintasan baja! Latihan: jelaskan dua alasan mengapa film EHL tidak langsung terperas habis meskipun tekanannya ribuan atmosfer.</p>
  <h4>Batas Cakupan</h4><p>Persamaan Dowson–Higginson untuk menghitung \(h_{\min}\) EHL dibahas mendalam di Buku 76 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 4.A dan menjadi jembatan menuju batas kurva Stribeck di Bab 20.</p>
  <h4>Kesalahan umum</h4><p>Menyangka bahwa karena bantalan bola memakai pelumas encer, tekanan kontaknya rendah seperti bantalan luncur.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan konseptual HL versus EHL</h3></summary>
  <p><strong>Catatan:</strong> Menyusun tabel pembanding ringkas antara pelumasan hidrodinamik (HL) dan elasto-hidrodinamik (EHL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan HL dan EHL berdasarkan jenis kontak, tekanan, deformasi permukaan, ketebalan film, dan efek tekanan pada viskositas.</p>
  <h4>Poin bahasan</h4><ul><li>Geometri: HL konformal vs. EHL non-konformal</li><li>Tekanan tipikal: HL \(\sim 1\text{–}10\text{ MPa}\) vs. EHL \(\sim 0{,}5\text{–}3\text{ GPa}\)</li><li>Ketebalan film: HL \(\sim 5\text{–}50\ \mu\text{m}\) vs. EHL \(\sim 0{,}1\text{–}1\ \mu\text{m}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tabel 5 parameter pembeda HL vs. EHL (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa bentuk kontak komponen mesin. (2) Cocokkan orde tekanan dan ketebalan film. (3) Tentukan apakah persyaratan filtrasi dan kekerasan material harus mengikuti standar HL atau EHL.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan jurnal turbin uap merupakan contoh klasik HL (film tebal, tekanan MPa), sedangkan pasangan gigi roda gigi lurus dan bantalan rol silinder merupakan contoh EHL (film sub-mikron, tekanan GPa). Latihan: klasifikasikan (a) poros engkol–bantalan utama dan (b) bola–raceway bantalan gelinding ke dalam HL atau EHL.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan numerik elastisitas Hertz maupun fluida non-Newtonian (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Rujukan cepat sebelum masuk ke Bab 7 (Pemilihan pelumasan).</p>
  <h4>Kesalahan umum</h4><p>Menerapkan toleransi ukuran partikel filter oli HL pada sistem bantalan gelinding EHL berfilm tipis.</p>
  </details>

  <details>
  <summary><h3>E. Syarat mempertahankan film penuh dan pencegahan kontaminasi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kerentanan utama rezim HL/EHL terhadap partikel debu keras, gelembung udara, dan kekurangan pasokan oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi tiga ancaman operasional yang dapat merobek film penuh sehingga jatuh ke rezim mixed.</p>
  <h4>Poin bahasan</h4><ul><li>Partikel padat lebih besar dari tebal film \(h_{\min}\) menggores kedua permukaan</li><li>Kavitasi/gelembung udara memutus kontinuitas baji oli</li><li>Pasokan oli kurang (starvation) membuat film mengering sebagian</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kondisi kebersihan minimum: ukuran partikel terkendali relatif terhadap tebal film \(h_{\min}\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ketahui orde ketebalan film kerja (\(h_{\min}\)). (2) Tetapkan filtrasi oli sesuai orde tersebut. (3) Cegah masuknya udara (foaming) dan pastikan tekanan suplai oli cukup di seluruh putaran.</p>
  <h4>Contoh &amp; latihan</h4><p>Partikel debu silika berukuran \(5\ \mu\text{m}\) mungkin masih kecil dibanding celah bantalan jurnal \(25\ \mu\text{m}\), namun berukuran 10 kali lipat lebih besar dari film EHL bantalan bola (\(0{,}5\ \mu\text{m}\)) sehingga langsung meninggalkan cekungan pemicu kelelahan! Latihan: sebutkan dampak adanya busa oli (air entrainment) terhadap kapasitas angkat film hidrodinamik.</p>
  <h4>Batas Cakupan</h4><p>Analisis kode kebersihan ISO 4406 dan tren logam aus berada di Buku 78 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 4 dan membuka perbandingan gesekan &amp; keausan di Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Berpikir bahwa film penuh otomatis kebal terhadap segala jenis kerusakan meski oli kotor atau berbusa.</p>
  </details>

</details>

<details>
<summary><h2>Bab 5: Karakteristik gesekan dan keausan pada tiap rezim pelumasan</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan secara kuantitatif besar koefisien gesek, laju keausan, kehilangan daya, serta mekanisme kerusakan khas pada masing-masing dari tiga rezim pelumasan.</p>

  <details>
  <summary><h3>A. Rentang koefisien gesek khas dan perbandingan daya rugi</h3></summary>
  <p><strong>Catatan:</strong> Menyusun perbandingan orde besaran koefisien gesek di boundary, mixed, dan HL/EHL beserta implikasinya terhadap efisiensi energi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung perbedaan kerugian daya gesek mesin bila satu bantalan berpindah antar-rezim.</p>
  <h4>Poin bahasan</h4><ul><li>Boundary: \(\mu \approx 0{,}08\text{–}0{,}15\) (kerugian tinggi)</li><li>Mixed: \(\mu \approx 0{,}01\text{–}0{,}08\) (kerugian menengah)</li><li>Hydrodynamic: \(\mu \approx 0{,}001\text{–}0{,}01\) (kerugian sangat rendah)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rugi daya gesek \(P_f = \mu W v\) (W); rasio penghematan daya \(\frac{\mu_b}{\mu_h} \approx 20\text{–}100\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ambil nilai beban \(W\) dan kecepatan geser \(v\) tetap. (2) Hitung \(P_f\) untuk masing-masing nilai \(\mu\). (3) Bandingkan persentase daya hilang terhadap daya total mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah bantalan berbeban \(10\text{ kN}\) dengan kecepatan keliling \(5\text{ m/s}\) membuang daya \(5000\text{ W}\) bila terjebak di boundary (\(\mu = 0{,}10\)), tetapi hanya \(150\text{ W}\) bila beroperasi sehat di hidrodinamik (\(\mu = 0{,}003\)). Latihan: hitung selisih energi terbuang (dalam kWh) selama 8 jam operasi bila bantalan beroperasi di mixed (\(\mu = 0{,}04\)) dibanding hidrodinamik (\(\mu = 0{,}004\)).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan efisiensi mekanis total mesin multi-komponen berada di luar cakupan (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.B dan 2.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien gesek rezim hidrodinamik selalu bernilai tetap seperti gesekan Coulomb.</p>
  </details>

  <details>
  <summary><h3>B. Laju keausan relatif di ketiga rezim pelumasan</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan tingkat kontak asperity di tiap rezim dengan laju keausan spesifik (volume aus per satuan beban × jarak).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa penurunan kecil dari mixed menuju film penuh meningkatkan umur komponen secara dramatis.</p>
  <h4>Poin bahasan</h4><ul><li>Boundary: laju keausan tertinggi (aus adhesif/abrasif aktif)</li><li>Mixed: laju aus menengah-rendah tergantung fraksi kontak \(\alpha_a\)</li><li>HL/EHL bersih: laju aus mendekati nol (didominasi kelelahan kontak jangka sangat panjang)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Laju keausan spesifik (Archard) \(k = \frac{V_{\mathrm{aus}}}{W \cdot s}\) (mm³/N·m) (konseptual) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah permukaan terpisah penuh atau sering bersentuhan. (2) Di rezim boundary/mixed, perhitungkan keausan progresif dari jarak geser total. (3) Di rezim HL/EHL bersih, alihkan fokus pemeliharaan ke umur lelah kontak (rolling contact fatigue).</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan jurnal turbin pembangkit listrik yang selalu terlumasi HL bersih dapat beroperasi puluhan tahun tanpa kehilangan dimensi berarti, sedangkan bantalan yang sama bisa mengalami goresan berat bila kekurangan oli hanya beberapa menit di rezim boundary. Latihan: urutkan ketiga rezim dari umur pakai terpendek hingga terpanjang untuk kondisi pelumas bersih.</p>
  <h4>Batas Cakupan</h4><p>Penurunan penuh hukum aus Archard dan mekanisme delamination berada di Buku 77 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 73 dengan Buku 77 (Mekanisme keausan).</p>
  <h4>Kesalahan umum</h4><p>Mengira komponen yang bekerja di film penuh tidak mungkin rusak sama sekali (lupa kelelahan kontak EHL).</p>
  </details>

  <details>
  <summary><h3>C. Pola kerusakan permukaan khas per rezim</h3></summary>
  <p><strong>Catatan:</strong> Membedakan ciri visual kerusakan mikro/makro: scuffing (boundary), polishing/scoring ringan (mixed), dan pitting/spalling (EHL).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mencocokkan petunjuk visual pada komponen rusak dengan rezim pelumasan penyebabnya.</p>
  <h4>Poin bahasan</h4><ul><li>Boundary: goresan sobek (scuffing/galling), transfer material, panas biru</li><li>Mixed: aus mengkilap (polishing), mikro-goresan, micro-pitting</li><li>EHL jangka panjang: fatigue pitting/spalling akibat tegangan geser bawah permukaan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta tanda kerusakan: scuffing (boundary), micro-pitting (mixed), spalling (EHL) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati pola permukaan komponen yang mengalami kerusakan (pakai kaca pembesar bila perlu). (2) Cari tanda leleh/las dingin lokal (boundary) vs. cekungan kerang lelah (EHL). (3) Gunakan temuan ini untuk merevisi pilihan viskositas atau aditif.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila gigi roda gigi memperlihatkan permukaan kusam penuh guratan sejajar arah geser disertai bau oli terbakar, penyebab primernya adalah kegagalan rezim boundary/scuffing; bila hanya muncul serpihan lubang kecil di garis pitch setelah jutaan siklus, penyebabnya lebih mengarah ke lelah kontak EHL. Latihan: sebutkan jenis rezim penyebab bila ditemukan perubahan warna biru kecokelatan (temper color) pada permukaan jurnal.</p>
  <h4>Batas Cakupan</h4><p>Atlas foto kegagalan komponen dan analisis akar masalah lengkap berada di Buku 77 dan Buku 81 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan dasar identifikasi tanda lapangan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan lelah pitting jangka panjang dengan keausan adhesif mendadak akibat kekurangan oli.</p>
  </details>

  <details>
  <summary><h3>D. Peran kekasaran awal terhadap lonjakan gesekan transisi</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bagaimana dua permukaan dengan nilai \(R_a\) berbeda menghasilkan profil gesek dan aus yang sangat berbeda di zona transisi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa penghalusan permukaan sering menjadi solusi paling hemat energi dibanding mengganti oli.</p>
  <h4>Poin bahasan</h4><ul><li>Permukaan kasar mendorong titik transisi mixed-ke-HL ke nilai Hersey lebih tinggi</li><li>Permukaan halus menurunkan nilai \(\mu_{\min}\) dan melebarkan zona film penuh</li><li>Batas biaya manufaktur: terlalu halus kadang kurang menyimpan kantong oli mikro</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran batas transisi \(H_{\mathrm{trans}}\) ke kanan seiring naiknya kekasaran gabungan \(\sigma\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan nilai kekasaran dua desain permukaan. (2) Prediksi arah pergeseran kurva Stribeck. (3) Hitung penghematan potensi energi bila komponen dapat beroperasi lebih cepat di zona film penuh.</p>
  <h4>Contoh &amp; latihan</h4><p>Menaikkan kualitas finishing jurnal baja dari \(R_a = 1{,}6\ \mu\text{m}\) (bubut halus) menjadi \(R_a = 0{,}2\ \mu\text{m}\) (gerinda halus/poles) memungkinkan bantalan mempertahankan film hidrodinamik penuh pada putaran jauh lebih rendah. Latihan: jelaskan mengapa sebagian silinder mesin sengaja mempertahankan pola silang halus (cross-hatch honing) meski tidak sehalus cermin.</p>
  <h4>Batas Cakupan</h4><p>Detail parameter \(R_a, R_q, R_z\) dan kurva Abbott–Firestone berada di Buku 72 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan langsung Buku 72 ke Bab 5.</p>
  <h4>Kesalahan umum</h4><p>Mengira permukaan sehalus cermin selalu menjadi pilihan terbaik untuk semua jenis kontak pelumasan batas.</p>
  </details>

  <details>
  <summary><h3>E. Matriks ringkas profil gesekan, panas, dan keausan</h3></summary>
  <p><strong>Catatan:</strong> Merangkum seluruh karakteristik Bab 5 ke dalam satu matriks pembanding empat parameter untuk ketiga rezim.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membandingkan ketiga rezim secara menyeluruh dalam satu tabel cepat.</p>
  <h4>Poin bahasan</h4><ul><li>Parameter: nilai \(\mu\), laju keausan, pembangkitan panas, ketergantungan utama (\(\eta\) vs. aditif)</li><li>Pemisahan jelas peran aditif AW/EP vs. viskositas curah</li><li>Kaitan langsung ke pemilihan pelumas di Bab 7</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Matriks 3 rezim × 4 karakteristik (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Susun kolom Boundary, Mixed, dan Hydrodynamic/EHL. (2) Isi masing-masing baris karakteristik kuantitatif dan kualitatif. (3) Gunakan sebagai kartu rujukan saat mendiagnosis komponen mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Dalam kolom Boundary, kunci pengendali utamanya adalah aditif permukaan (bukan \(\eta\)), sedangkan dalam kolom Hydrodynamic kunci utamanya adalah viskositas \(\eta\) dan geometri celah. Latihan: sebutkan dua alasan mengapa rezim mixed merupakan zona transisi yang menuntut <em>keduanya</em> (viskositas memadai sekaligus aditif AW).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 5 dan mengantar ke dinamika transisi start-stop di Bab 6 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Referensi utama sebelum studi kasus Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan peran aditif saat memilih oli untuk mesin yang sering mengalami start-stop di rezim mixed.</p>
  </details>

</details>

<details>
<summary><h2>Bab 6: Transisi antar-rezim saat putaran turun atau beban naik</h2></summary>
<p><strong>Catatan:</strong> Bab ini melacak pergerakan titik kerja melintasi kurva Stribeck ketika kecepatan poros berubah atau beban berubah selama operasi start, akselerasi, pengereman, dan shutdown.</p>

  <details>
  <summary><h3>A. Lintasan start-up dari diam hingga putaran kerja</h3></summary>
  <p><strong>Catatan:</strong> Mengikuti perpindahan bilangan Hersey dari nol melintasi boundary \(\to\) mixed \(\to\) hydrodynamic saat mesin mulai dinyalakan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan urutan perubahan \(\mu\) dan posisi titik kerja pada kurva Stribeck selama fase start-up.</p>
  <h4>Poin bahasan</h4><ul><li>Saat \(N = 0\): \(H = 0\), kontak logam-ke-logam (gesekan statis tertinggi)</li><li>Akselerasi awal: \(\mu\) turun curam melintasi rezim mixed</li><li>Putaran kerja: poros terangkat penuh ke zona hydrodynamic yang aman</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Arah gerak lintasan start-up: \(H : 0 \to H_{\mathrm{kerja}}\) dari kiri ke kanan kurva Stribeck (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai titik awal di ujung kiri (\(N = 0\)). (2) Ikuti lintasan menuruni lembah mixed seiring naiknya \(N\). (3) Pastikan titik kerja nominal berakhir di sebelah kanan \(\mu_{\min}\) dengan margin memadai.</p>
  <h4>Contoh &amp; latihan</h4><p>Torsi awal yang dibutuhkan motor penggerak untuk memutar poros berat dari diam jauh lebih tinggi daripada torsi saat sudah berputar karena saat \(N = 0\) seluruh bantalan berada di rezim boundary. Latihan: jelaskan mengapa turbin pembangkit raksasa sering memakai pompa oli angkat hidrostatik (jacking oil) tepat sebelum poros mulai diputar.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan torsi start detail tidak diulas di luar konsep rezim (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.B dan 5.A. Menjadi inti studi kasus bantalan jurnal di Bab 12.</p>
  <h4>Kesalahan umum</h4><p>Mengira poros yang sudah mulai berputar langsung terlepas penuh dari bantalan pada putaran sangat rendah.</p>
  </details>

  <details>
  <summary><h3>B. Lintasan perlambatan (coast-down / shutdown)</h3></summary>
  <p><strong>Catatan:</strong> Melacak gerak balik titik kerja dari kanan ke kiri ketika mesin dimatikan dan berputar melambat menuju berhenti.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa fase shutdown dapat menimbulkan keausan lebih tinggi bila suhu oli masih sangat panas.</p>
  <h4>Poin bahasan</h4><ul><li>Oli saat shutdown berada pada suhu operasi tinggi (viskositas lebih rendah!)</li><li>Jatuhnya \(N\) bersamaan dengan \(\eta\) rendah menggeser titik transisi lebih awal ke kiri</li><li>Durasi melambat yang lama memperpanjang waktu tinggal di rezim mixed/boundary</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pergeseran transisi saat shutdown: \(H_{\mathrm{down}} = \frac{\eta_{\mathrm{panas}} N(t)}{P}\) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan viskositas oli dingin saat start-up versus oli panas saat shutdown. (2) Lacak penurunan \(N(t)\) hingga menyentuh \(H_{\min}\). (3) Catat bahwa film oli panas runtuh lebih cepat (pada \(N\) lebih tinggi) daripada saat start dingin.</p>
  <h4>Contoh &amp; latihan</h4><p>Oli ISO VG 68 memiliki viskositas sekitar \(0{,}20\text{ Pa}\cdot\text{s}\) saat dingin (\(25^\circ\text{C}\)), namun turun drastis ke sekitar \(0{,}015\text{ Pa}\cdot\text{s}\) saat panas (\(85^\circ\text{C}\)) — sehingga pada shutdown panas, bantalan kembali menyentuh logam pada putaran lebih tinggi dibanding saat start! Latihan: hitung perbandingan putaran transisi \(N_{\mathrm{trans}}\) antara oli panas dan dingin pada contoh di atas.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan pendinginan rotor dan perlambatan inersia di luar cakupan (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 6.A ke pengaruh temperatur di Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan fase shutdown selalu lebih aman daripada fase start-up karena daya penggerak sudah dimatikan.</p>
  </details>

  <details>
  <summary><h3>C. Dampak kenaikan beban mendadak pada putaran konstan</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa melonjaknya beban \(W\) memperbesar \(P\) sehingga mendorong bilangan Hersey ke kiri pada putaran tetap.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung seberapa besar lonjakan beban maksimum yang masih dapat ditahan sebelum bantalan jatuh ke zona mixed.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan terbalik \(H \propto 1/P\) pada \(N\) dan \(\eta\) tetap</li><li>Risiko beban kejut (shock load) menembus lapisan film oli</li><li>Perbandingan ketahanan beban bantalan dengan viskositas tinggi vs. rendah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas beban aman: \(P_{\max} = \frac{\eta N}{H_{\mathrm{batas}}}\) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan \(H_{\mathrm{batas}}\) (di kanan \(H_{\min}\)). (2) Masukkan \(\eta\) pada suhu kerja dan putaran \(N\). (3) Hitung \(P_{\max}\) dan pastikan beban puncak kejut masih di bawah \(P_{\max}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan 1.A (\(H = 6{,}0 \times 10^{-7}\) pada \(W = 5000\text{ N}\)), bila batas film penuh adalah \(H_{\mathrm{batas}} = 2{,}0 \times 10^{-7}\), maka beban statis maksimum sebelum memasuki zona mixed adalah \(W_{\max} = 3 \times 5000 = 15000\text{ N}\). Latihan: hitung \(H\) baru jika beban melonjak ke \(20000\text{ N}\) dan tentukan rezim barunya.</p>
  <h4>Batas Cakupan</h4><p>Efek squeeze-film (perlawanan sesaat saat beban kejut sangat cepat) hanya disebut konseptual (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.A dan 1.C. Diperdalam pada Bab 15.</p>
  <h4>Kesalahan umum</h4><p>Menghitung beban hanya memakai nilai rata-rata tanpa memasukkan faktor beban kejut.</p>
  </details>

  <details>
  <summary><h3>D. Kecepatan angkat (lift-off speed) sebagai parameter praktis</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan istilah praktis kecepatan lift-off (\(N_{\mathrm{lift}}\)), yaitu putaran minimum tempat poros mulai mengapung penuh.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menghitung perubahan kecepatan lift-off akibat pergantian viskositas oli atau beban.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi \(N_{\mathrm{lift}} = \frac{H_{\mathrm{trans}} P}{\eta}\)</li><li>Menaikkan viskositas oli menurunkan \(N_{\mathrm{lift}}\)</li><li>Menaikkan beban menaikkan \(N_{\mathrm{lift}}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(N_{\mathrm{lift}} = \frac{H_{\mathrm{trans}} P}{\eta}\) (rev/s) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan nilai \(H_{\mathrm{trans}}\) untuk transisi mixed ke full-film. (2) Bagi hasil kali \(H_{\mathrm{trans}} P\) dengan viskositas \(\eta\). (3) Bandingkan \(N_{\mathrm{lift}}\) terhadap putaran kerja normal mesin.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila \(H_{\mathrm{trans}} = 2{,}5 \times 10^{-7}\), \(P = 2\text{ MPa}\), dan \(\eta = 0{,}04\text{ Pa}\cdot\text{s}\), maka \(N_{\mathrm{lift}} = 12{,}5\text{ rev/s} = 750\text{ rpm}\). Untuk mesin yang bekerja di \(1500\text{ rpm}\), ini memberi margin aman \(2\times\). Latihan: hitung \(N_{\mathrm{lift}}\) bila oli diganti ke yang lebih kental (\(\eta = 0{,}08\text{ Pa}\cdot\text{s}\)).</p>
  <h4>Batas Cakupan</h4><p>Penentuan nilai numerik \(H_{\mathrm{trans}}\) secara eksak dari uji friksi ada di Buku 80 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menjadi parameter praktis bagi latihan penempatan titik kerja di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan viskositas oli demi efisiensi tanpa memeriksa apakah \(N_{\mathrm{lift}}\) naik mendekati putaran kerja mesin.</p>
  </details>

  <details>
  <summary><h3>E. Strategi desain untuk mempercepat lintasan transisi</h3></summary>
  <p><strong>Catatan:</strong> Merangkum cara meminimalkan waktu tinggal komponen pada rezim mixed dan boundary selama transisi operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih dua tindakan mitigasi praktis bagi mesin yang sering mengalami transisi start-stop.</p>
  <h4>Poin bahasan</h4><ul><li>Penggunaan pelumasan awal (pre-lube pump / jacking oil)</li><li>Pemilihan oli multigrade ber-VI tinggi agar tidak terlalu encer saat panas</li><li>Penambahan aditif AW/friction modifier untuk melindungi saat lewat zona kiri</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tiga lapis perlindungan transisi: pasokan oli awal, stabilitas viskositas, dan aditif permukaan (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Audit frekuensi siklus start-stop mesin per hari. (2) Bila tinggi, pastikan sistem pompa oli segera membangun tekanan sebelum beban masuk. (3) Pertimbangkan aditif AW atau material bushing rendah gesekan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin kendaraan modern dengan fitur auto start-stop menghadapi ratusan kali lebih banyak siklus start per hari dibanding mesin lama, sehingga pabrikan memadukan pelapisan permukaan rendah gesekan dengan paket aditif anti-wear kuat pada oli encer. Latihan: sebutkan mengapa durasi start-up yang lambat lebih merusak bantalan dibanding akselerasi normal yang cepat.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 6 dan mengantar ke kriteria pemilihan pelumasan Bab 7 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung ke Bab 15 (siklus start-stop).</p>
  <h4>Kesalahan umum</h4><p>Menyalakan beban penuh ke poros mesin sebelum oli mencapai tekanan kerja stabil.</p>
  </details>

</details>

<details>
<summary><h2>Bab 7: Kriteria pemilihan pelumasan berdasarkan rezim kerja</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan posisi titik kerja pada kurva Stribeck menjadi panduan pemilihan awal metode pelumasan, tingkat viskositas, serta kebutuhan paket aditif.</p>

  <details>
  <summary><h3>A. Matriks keputusan metode pelumasan dari kecepatan dan beban</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan kombinasi \((N, P)\) ke pilihan metode: pelumas padat, gemuk, oli percik, oli sirkulasi, atau hidrostatik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih metode penyaluran pelumas yang masuk akal untuk rezim boundary, mixed, dan HL.</p>
  <h4>Poin bahasan</h4><ul><li>Boundary lambat-ringan: gemuk (grease) atau pelumas padat</li><li>Mixed sedang: oli percik (splash) atau oli beraditif AW/EP</li><li>HL cepat/kontinu: oli sirkulasi bertekanan dengan pendingin dan filter</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta pemilihan metode: (Boundary \(\to\) grease/solid/EP; Mixed \(\to\) AW/EP oil; HL \(\to\) circulating oil) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi rezim kerja dominan dari nilai \(H\). (2) Periksa kebutuhan pembuangan panas \(P_f\). (3) Pilih metode pelumasan yang sesuai dengan kapasitas suplai dan pendinginan.</p>
  <h4>Contoh &amp; latihan</h4><p>Poros engkol mesin mobil yang berputar ribuan rpm membutuhkan sirkulasi oli bertekanan agar mampu mempertahankan film hidrodinamik sekaligus membuang panas; sebaliknya engsel pintu kabin cukup memakai gemuk atau pelumas padat kering. Latihan: rekomendasikan metode pelumasan awal untuk (a) gearbox beban kejut putaran sedang dan (b) bantalan turbin uap \(3000\text{ rpm}\).</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi rinci merek atau viskositas ISO VG berada di Buku 74 dan Buku 81 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.C, 4.D, dan 5.E.</p>
  <h4>Kesalahan umum</h4><p>Memakai gemuk kental pada bantalan hidrodinamik berkecepatan tinggi yang membutuhkan sirkulasi pendingin.</p>
  </details>

  <details>
  <summary><h3>B. Menyeimbangkan pilihan viskositas: tipis vs. kental</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kompromi klasik antara oli encer (rugi viskos rendah, rawan jatuh ke mixed) dan oli kental (film tebal, boros energi &amp; panas).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengevaluasi dampak menaikkan atau menurunkan satu tingkat viskositas terhadap posisi titik kerja di kurva Stribeck.</p>
  <h4>Poin bahasan</h4><ul><li>Oli terlalu encer: menggeser \(H\) ke kiri mendekati lembah \(\mu_{\min}\) dan keausan</li><li>Oli terlalu kental: menggeser \(H\) ke kanan, meningkatkan geser viskos dan suhu oli</li><li>Target optimal: viskositas terendah yang tetap memberi margin aman di zona film penuh</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kompromi viskositas: \(\eta_{\mathrm{opt}}\) meminimalkan kerugian total dengan syarat \(H(\eta_{\mathrm{opt}}) &gt; H_{\mathrm{batas}}\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan viskositas minimum agar tetap di sebelah kanan \(H_{\mathrm{batas}}\) pada suhu kerja tertinggi. (2) Tambahkan satu tingkat margin keamanan jika beban kejut sering terjadi. (3) Hindari memilih oli jauh lebih kental dari yang disyaratkan.</p>
  <h4>Contoh &amp; latihan</h4><p>Mengganti oli mesin dari rekomendasi pabrik ke oli yang jauh lebih kental akan memperlambat aliran oli saat start dingin dan meningkatkan kerugian gesek viskos di sisi kanan kurva Stribeck sehingga suhu operasi justru naik! Latihan: jelaskan ke arah mana titik kerja bergeser pada kurva Stribeck bila viskositas oli dinaikkan dua kali lipat pada suhu dan beban tetap.</p>
  <h4>Batas Cakupan</h4><p>Pengukuran indeks viskositas (VI) dan klasifikasi SAE/ISO VG diulas pada Buku 74 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Berhubungan erat dengan Bab 14 (Pengaruh temperatur).</p>
  <h4>Kesalahan umum</h4><p>Berpegang pada mitos ‘oli semakin kental selalu semakin baik melindungi mesin’.</p>
  </details>

  <details>
  <summary><h3>C. Kapan aditif permukaan wajib ditambahkan</h3></summary>
  <p><strong>Catatan:</strong> Menentukan situasi kerja di mana viskositas saja tidak mencukupi dan paket aditif AW, EP, atau friction modifier menjadi keharusan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memetakan kebutuhan aditif terhadap persentase waktu komponen berada di rezim boundary dan mixed.</p>
  <h4>Poin bahasan</h4><ul><li>Kontak HL murni kontinu: fokus pada antioksidan dan anti-foam</li><li>Kontak mixed rutin (cam, roda gigi): wajib aditif anti-wear (AW)</li><li>Beban kejut sangat tinggi (hypoid gear): wajib aditif extreme pressure (EP)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kecocokan paket aditif terhadap rezim operasi (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung fraksi waktu operasi di luar film penuh (start, stop, beban puncak). (2) Pilih jenis aditif sesuai tingkat tekanan kontak (AW vs. EP). (3) Verifikasi kompatibilitas aditif dengan logam bantalan.</p>
  <h4>Contoh &amp; latihan</h4><p>Oli turbin murni (R&amp;O oil) sangat bagus untuk bantalan jurnal turbin HL kontinu karena berfokus pada ketahanan oksidasi, tetapi tidak memadai untuk roda gigi hypoid yang membutuhkan aditif EP tinggi. Latihan: sebutkan dua jenis aditif terpenting yang wajib ada pada oli transmisi roda gigi manual berbeban berat.</p>
  <h4>Batas Cakupan</h4><p>Detail kimia masing-masing aditif dibahas pada Buku 74 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 2.B–2.C ke pemilihan pelumas praktis.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan aditif EP kuat secara acak ke oli turbin murni tanpa memeriksa kompatibilitas material.</p>
  </details>

  <details>
  <summary><h3>D. Menentukan kriteria penerimaan berdasarkan suhu kerja</h3></summary>
  <p><strong>Catatan:</strong> Menekankan bahwa pemilihan pelumas harus selalu dihitung menggunakan viskositas pada <em>suhu operasi aktual</em>, bukan viskositas suhu ruang.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghindari kesalahan fatal menghitung bilangan Hersey dengan data viskositas \(40^\circ\text{C}\) padahal mesin bekerja di \(80^\circ\text{C}\).</p>
  <h4>Poin bahasan</h4><ul><li>Viskositas minyak mineral turun drastis secara eksponensial saat suhu naik</li><li>Pencocokan suhu kerja aktual pada lembar data (misal \(40^\circ\text{C}\) vs. \(100^\circ\text{C}\))</li><li>Verifikasi kedua ujung suhu: start dingin dan beban puncak panas</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\eta_{\mathrm{desain}} = \eta(T_{\mathrm{operasi}})\), bukan \(\eta(T_{\mathrm{ruang}})\) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur atau estimasi suhu rata-rata film oli di dalam bantalan. (2) Baca nilai viskositas pada suhu tersebut dari grafik viskositas-temperatur. (3) Gunakan nilai itulah untuk menghitung bilangan Hersey \(H\).</p>
  <h4>Contoh &amp; latihan</h4><p>Minyak yang terlihat kental di botol (\(0{,}20\text{ Pa}\cdot\text{s}\) pada \(25^\circ\text{C}\)) bisa menjadi hampir seencer air (\(0{,}01\text{ Pa}\cdot\text{s}\)) ketika dipanaskan ke \(100^\circ\text{C}\); memakai angka \(25^\circ\text{C}\) menyebabkan perhitungan bilangan Hersey meleset 20 kali lipat! Latihan: jelaskan mengapa mesin yang bekerja di lingkungan tropis panas terkadang membutuhkan satu tingkat viskositas lebih tinggi.</p>
  <h4>Batas Cakupan</h4><p>Rumus Walther (ASTM D341) untuk memprediksi viskositas terhadap suhu dibahas di Buku 74 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Menyiapkan analisis termal pada Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan angka viskositas kinematik \(40^\circ\text{C}\) langsung untuk menilai rezim bantalan yang beroperasi di \(95^\circ\text{C}\).</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan prosedur seleksi awal 4 langkah</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan alur kerja terpadu dari data mesin hingga rekomendasi awal rezim dan metode pelumasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjalankan seleksi awal pelumasan untuk suatu komponen berputar dalam 4 langkah terdokumentasi.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: Hitung tekanan proyeksi \(P\) dan kecepatan \(N\) atau \(U\)</li><li>Langkah 2: Estimasi suhu kerja dan ambil \(\eta(T_{\mathrm{op}})\)</li><li>Langkah 3: Hitung \(H\) dan petakan posisi titik kerja pada kurva Stribeck</li><li>Langkah 4: Pilih metode pelumasan, tingkat margin, dan aditif AW/EP</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Alur seleksi: \((P, N, T_{\mathrm{op}}) \to \eta \to H \to \text{Rezim &amp; Metode}\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan data beban, ukuran, kecepatan, dan suhu. (2) Hitung \(H\) pada kondisi normal maupun terburuk. (3) Tetapkan rekomendasi metode dan aditif beserta catatan verifikasi.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk kipas industri kontinu \(1500\text{ rpm}\) bersuhu \(65^\circ\text{C}\) dengan \(H\) tinggi, rekomendasi awalnya adalah oli sirkulasi/percik bersih berviskositas moderat dengan fokus antioksidan, sedangkan penggerak roda gigi lambat \(30\text{ rpm}\) membutuhkan oli kental beraditif EP. Latihan: jalankan 4 langkah ini secara kualitatif untuk poros pompa air sentrifugal kecil.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 7 dan mengantar ke analisis bahaya boundary di Bab 8 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Kerangka kerja utama bagi latihan Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Memilih pelumas hanya berdasarkan rekomendasi lisan tanpa memeriksa suhu kerja dan bilangan Hersey.</p>
  </details>

</details>

<details>
<summary><h2>Bab 8: Bahaya pelumasan batas berkepanjangan pada roda gigi dan bantalan luncur</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas konsekuensi nyata ketika elemen mesin utama dipaksa bekerja terlalu lama di rezim boundary: kenaikan panas tak terkendali, scuffing, seizure, dan keausan cepat.</p>

  <details>
  <summary><h3>A. Mekanisme kegagalan panas berantai (thermal runaway)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan siklus umpan balik positif yang merusak saat panas gesek boundary menurunkan viskositas lebih lanjut.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak empat tahap thermal runaway hingga terjadinya kegagalan macet (seizure).</p>
  <h4>Poin bahasan</h4><ul><li>Tahap 1: kontak boundary menaikkan gesekan \(\mu\) dan panas \(P_f\)</li><li>Tahap 2: suhu oli naik drastis sehingga viskositas \(\eta\) anjlok</li><li>Tahap 3: bilangan Hersey makin jatuh ke kiri, kontak logam meluas hingga permukaan menyatu</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Siklus thermal runaway: \(\uparrow \alpha_a \to \uparrow P_f \to \uparrow T \to \downarrow \eta \to \downarrow H \to \uparrow \alpha_a\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi lonjakan suhu abnormal di rumah bantalan atau gearbox. (2) Bandingkan laju pembangkitan panas dengan kapasitas pendinginan. (3) Hentikan beban lebih dini sebelum suhu memicu pengelasan permukaan.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan jurnal yang kekurangan oli, suhu dapat melesat dari \(70^\circ\text{C}\) ke lebih dari \(150^\circ\text{C}\) dalam hitungan menit, melelehkan lapisan babbitt lunak dan mengunci poros hingga mesin berhenti paksa. Latihan: jelaskan mengapa menambah kecepatan putar ketika bantalan sudah overheating di rezim boundary sering mempercepat kerusakan.</p>
  <h4>Batas Cakupan</h4><p>Analisis kegagalan metalurgi lapisan babbitt berada di bidang Material/Metalurgi (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 2.D dan 5.C. Berlanjut ke kasus roda gigi di 8.B.</p>
  <h4>Kesalahan umum</h4><p>Mengira suhu bantalan tinggi akan turun sendiri dengan terus menjalankan mesin hingga ‘oli mengencer’.</p>
  </details>

  <details>
  <summary><h3>B. Bahaya scuffing dan scoring pada gigi roda gigi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mekanisme sobeknya permukaan gigi ketika film EHL/mixed runtuh pada beban dan kecepatan geser tinggi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali mengapa ujung puncak dan akar gigi (titik geser terbesar) paling rawan mengalami scuffing.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan luncur (sliding velocity) nol di garis pitch, terbesar di addendum/dedendum</li><li>Panas kilat merusak tribofilm sehingga puncak asperity saling mengelas</li><li>Penyebaran cepat guratan kasar sepanjang lebar gigi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Indikator risiko scuffing meningkat seiring naiknya perkalian beban gigi, kecepatan luncur, dan suhu curah oli (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa bagian gigi yang paling jauh dari garis pitch. (2) Cari guratan sejajar arah geser (scoring/scuffing). (3) Tingkatkan viskositas atau gunakan oli dengan aditif EP lebih kuat untuk memulihkan perlindungan.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah gearbox industri yang beroperasi melebihi beban nominal dengan oli yang salah (tanpa EP) menunjukkan goresan kasar di ujung gigi setelah beberapa jam; penggantian ke oli roda gigi EP yang sesuai viskositasnya segera menghentikan perkembangan scuffing. Latihan: jelaskan mengapa garis pitch gigi lebih jarang mengalami scuffing dibanding ujung puncak gigi.</p>
  <h4>Batas Cakupan</h4><p>Standar perhitungan ketahanan scuffing ISO 6336-20/21 dibahas di rumpun Elemen Mesin (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 2.C dan 5.C.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan goresan scuffing arah geser dengan lubang kelelahan pitting pada garis pitch.</p>
  </details>

  <details>
  <summary><h3>C. Bahaya wiping dan seizure pada bantalan luncur</h3></summary>
  <p><strong>Catatan:</strong> Membedakan mekanisme tergesernya lapisan logam lunak (wiping) dari penguncian total poros (seizure) akibat boundary berkepanjangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan fungsi lapisan lunak babbitt/timah pada bantalan luncur sebagai pengaman terhadap poros baja.</p>
  <h4>Poin bahasan</h4><ul><li>Wiping: lapisan bantalan lunak meleleh tipis dan menyebar di permukaan</li><li>Pengikisan clearance berujung pada getaran, kebocoran oli, dan hilang tekanan</li><li>Seizure: pengelasan mikro meluas hingga torsi mesin tak mampu memutar poros</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hierarki material bantalan luncur: lapisan selubung lebih lunak daripada poros agar kerusakan terjadi pada komponen yang lebih mudah diganti (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa tanda perubahan warna atau logam lunak yang menempel di jurnal poros. (2) Ukur kenaikan celah radial akibat aus lapisan bantalan. (3) Pastikan penyebab boundary (misalignment, kurang oli, atau oli terlalu encer) diselesaikan sebelum memasang bantalan baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bantalan poros pompa mengalami misalignment sehingga satu tepinya terus menggesek di rezim boundary, tepi tersebut akan mengalami wiping dan meningkatkan celah oli secara tidak merata, memperparah hilangnya tekanan film di sisi lain. Latihan: sebutkan dampak membiarkan bantalan yang sudah mulai wiping terus beroperasi tanpa memperbaiki penyebabnya.</p>
  <h4>Batas Cakupan</h4><p>Desain dimensi celah bantalan luncur penuh berada di Buku 06 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 8.A ke tanda lapangan di Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Hanya mengganti bantalan baru yang aus tanpa mengecek kelurusan poros atau tekanan suplai oli.</p>
  </details>

  <details>
  <summary><h3>D. Dampak keausan partikel terhadap sistem pelumasan bersama</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana serpihan logam dari satu komponen boundary menyebar melalui sistem oli sirkulasi dan merusak komponen lain.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu melacak efek berantai (three-body abrasion) ketika serpihan aus lolos dari filter.</p>
  <h4>Poin bahasan</h4><ul><li>Partikel logam keras dari scuffing terbawa aliran oli</li><li>Memasuki celah sempit bantalan gelinding atau katup hidrolik</li><li>Memicu abrasi tiga-benda dan mempercepat degradasi oksidasi oli</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Reaksi berantai: kontak boundary \(\to\) serpihan aus \(\to\) abrasi tiga-benda \(\to\) kerusakan komponen tetangga (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa elemen filter oli terhadap serpihan logam mengkilap. (2) Lakukan pembersihan menyeluruh (flushing) bila satu komponen mengalami scuffing parah. (3) Pantau tren logam aus bila menggunakan sistem oli bersama.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada mesin yang berbagi satu tangki oli antara gearbox dan bantalan rol, scuffing satu pasang gigi membanjiri oli dengan serpihan baja halus yang segera merusak lintasan bantalan rol. Latihan: sebutkan tindakan wajib pada tangki dan filter sebelum mesin dihidupkan kembali pasca-kegagalan scuffing.</p>
  <h4>Batas Cakupan</h4><p>Interpretasi laboratorium tren logam aus (ppm Fe, Cu, Cr) merupakan cakupan Buku 78 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 4.E dengan strategi pemeliharaan di Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Mengganti komponen rusak saja lalu memakai ulang oli lama yang penuh serpihan aus mikro.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan batas pencegahan pada roda gigi dan bantalan luncur</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist empat tindakan desain dan operasi untuk mencegah operasi boundary berkepanjangan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memverifikasi rencana pencegahan boundary untuk pasangan roda gigi maupun bantalan luncur.</p>
  <h4>Poin bahasan</h4><ul><li>Kontrol viskositas pada suhu kerja aktual</li><li>Kesesuaian paket aditif AW/EP terhadap beban kejut</li><li>Penjagaan pasokan oli kontinu, pendinginan, dan filtrasi bersih</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Empat pilar pencegahan: Viskositas + Aditif + Suplai/Pendinginan + Filtrasi (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan suhu kerja dan viskositas terukur berada di batas aman. (2) Konfirmasi spesifikasi oli AW/EP sesuai jenis elemen. (3) Pastikan tidak ada penyumbatan aliran oli dan filter bekerja optimal.</p>
  <h4>Contoh &amp; latihan</h4><p>Kombinasi oli EP berviskositas tepat, pendingin oli bersih, dan penggantian filter terjadwal mampu mempertahankan umur gearbox industri melampaui puluhan ribu jam kerja. Latihan: identifikasi pilar mana yang paling mendesak diperbaiki bila gearbox sering beroperasi panas pada beban puncak.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 8 dan mengantar ke kasus ulir dan cam di Bab 9 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Ringkasan operasional sebelum masuk ke kontak gerak khusus.</p>
  <h4>Kesalahan umum</h4><p>Mengandalkan aditif EP saja untuk menutupi kekurangan viskositas atau suhu oli yang berlebihan.</p>
  </details>

</details>

<details>
<summary><h2>Bab 9: Film campuran pada ulir dan kontak cam</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerapkan peta kurva Stribeck secara ringkas pada dua elemen berbeban geser tinggi: ulir daya (power screw) dan kontak cam-follower.</p>

  <details>
  <summary><h3>A. Rezim pelumasan pada ulir daya (power screw)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa ulir daya berkecepatan lambat dan beban aksial besar hampir selalu bekerja di rezim boundary atau mixed.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan koefisien gesek tinggi ulir daya dengan efisiensi rendah dan kebutuhan aditif/pelumas khusus.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan geser rendah + tekanan bidang ulir tinggi \(\implies H\) sangat kecil</li><li>Dominasi rezim boundary/mixed (\(\mu \approx 0{,}08\text{–}0{,}15\))</li><li>Peran gemuk EP atau pelumas padat pada ulir trapesium/acme</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada ulir daya berbeban tinggi, bilangan Hersey sangat rendah sehingga sulit membangun baji oli penuh (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung perkiraan kecepatan geser keliling ulir dan tekanan bidang. (2) Kenali bahwa kondisi ini hampir selalu berada di sisi kiri kurva Stribeck. (3) Pilih gemuk EP atau pelumas padat tahan tekanan tinggi (bukan oli encer biasa).</p>
  <h4>Contoh &amp; latihan</h4><p>Dongkrak ulir atau ragum mesin berputar sangat lambat di bawah beban tonase; pelumasan gemuk grafit/MoS₂ menjaga koefisien gesek tetap terkendali dan mencegah galling antar-ulir baja. Latihan: jelaskan mengapa mengganti mur baja dengan mur perunggu dapat menurunkan risiko pengelasan mikro pada ulir daya.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan torsi angkat dan syarat self-locking ulir daya berada di rumpun Elemen Mesin (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 2.E dan 3.E ke elemen mesin nyata.</p>
  <h4>Kesalahan umum</h4><p>Mengoleskan oli encer mesin biasa pada ulir beban berat yang langsung terperas keluar.</p>
  </details>

  <details>
  <summary><h3>B. Siklus rezim pada kontak cam dan follower</h3></summary>
  <p><strong>Catatan:</strong> Melacak bagaimana kontak cam-follower berpindah-pindah antara EHL dan mixed/boundary sepanjang satu putaran penuh poros nok.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan titik rawan (puncak lobe cam) di mana tekanan tertinggi dan kecepatan entrainment terendah terjadi bersamaan.</p>
  <h4>Poin bahasan</h4><ul><li>Perubahan jari-jari kelengkungan dan kecepatan relatif sepanjang profil cam</li><li>Di puncak hidung (nose) cam: tekanan Hertz maksimum dan risiko film tipis</li><li>Kebutuhan kombinasi kekerasan permukaan + aditif AW (ZDDP)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Variasi siklik bilangan Hersey di sepanjang sudut putar cam \(\theta \in [0, 360^\circ]\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai segmen dasar (base circle), sisi tanjakan (flank), dan puncak (nose) cam. (2) Amati kenaikan beban pegas katup maksimal di puncak cam. (3) Pastikan aditif AW melindungi puncak cam saat film menipis sesaat.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada poros nok mesin 4-tak, keausan paling awal hampir selalu muncul pada puncak hidung cam karena tekanan pegas katup tertinggi bertemu area kontak paling sempit tepat saat kecepatan geser berubah arah. Latihan: sebutkan dampak penurunan kadar aditif ZDDP terhadap umur puncak cam pada mesin ber-flat tappet.</p>
  <h4>Batas Cakupan</h4><p>Perancangan profil kinematika cam berada di Buku 48–50 (Kinematika dan Dinamika Mesin) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 3.E dan 4.C.</p>
  <h4>Kesalahan umum</h4><p>Menganggap kontak cam memiliki satu titik kerja tetap tunggal pada kurva Stribeck.</p>
  </details>

  <details>
  <summary><h3>C. Perbandingan kebutuhan pelumas ulir versus cam</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan strategi pelumasan antara kontak geser lambat (ulir) dan kontak berkecepatan berubah cepat (cam).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan pilihan gemuk/pelumas padat untuk ulir versus oli sirkulasi beraditif AW untuk cam.</p>
  <h4>Poin bahasan</h4><ul><li>Ulir: retensi pelumas penting, tidak butuh pendinginan cepat</li><li>Cam: sirkulasi oli penting untuk pendinginan dan regenerasi tribofilm</li><li>Persamaan: keduanya tidak bisa hanya mengandalkan viskositas tinggi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua strategi pelumasan mixed/boundary berbeda sesuai laju siklus (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah kontak terbuka/lambat (ulir) atau tertutup/cepat (cam). (2) Pilih gemuk/pelumas padat untuk kontak lambat terbuka agar tidak menetes habis. (3) Pilih oli cair beraditif AW untuk kontak cepat yang butuh pendinginan.</p>
  <h4>Contoh &amp; latihan</h4><p>Ulir penggerak gerbang bendungan cukup diberi gemuk tahan air beraditif EP, sedangkan camshaft mesin mobil wajib disemprot oli cair beraditif AW secara kontinu. Latihan: jelaskan mengapa pelumas gemuk kental tidak cocok disemprotkan pada cam berkecepatan 4000 rpm.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pelumasan otomatis terpusat untuk ulir industri (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan 7.A dan 9.A–9.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu jenis pelumas identik tanpa mempertimbangkan kebutuhan pendinginan dan kecepatan siklus.</p>
  </details>

  <details>
  <summary><h3>D. Peran tekstur dan kekerasan permukaan di kontak film campuran</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan manfaat perlakuan permukaan (nitridasi, DLC, fosfat) untuk memperpanjang umur kontak di rezim mixed.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan alasan mengapa pelapisan permukaan keras sering dipadukan dengan oli modern di zona mixed.</p>
  <h4>Poin bahasan</h4><ul><li>Meningkatkan ketahanan terhadap aus adhesif saat puncak asperity bertemu</li><li>Lapisan fosfat mikro menahan oli awal selama fase running-in</li><li>Penurunan koefisien gesek boundary pada lapisan karbon seperti berlian (DLC)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pelapisan/rekayasa permukaan pendukung rezim mixed (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah kontak terus-menerus mengalami tekanan puncak di zona mixed. (2) Pertimbangkan pengerasan permukaan atau pelapisan gesekan rendah. (3) Pastikan kompatibilitas aditif oli dengan pelapisan baru tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak follower cam modern diberi lapisan DLC atau pengerasan induksi untuk menekan keausan dan gesekan saat bekerja di rezim mixed dengan oli berviskositas rendah demi efisiensi bahan bakar. Latihan: sebutkan keuntungan memberi lapisan fosfat tipis pada camshaft baja baru selama masa awal operasi.</p>
  <h4>Batas Cakupan</h4><p>Teknologi PVD/CVD pelapisan permukaan dibahas lebih dalam di bidang Material (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 3.C (running-in) dengan 9.B.</p>
  <h4>Kesalahan umum</h4><p>Menganggap pelapisan keras permukaan memungkinkan mesin beroperasi tanpa pelumas sama sekali.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan posisi ulir dan cam pada peta Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Merangkum letak rentang kerja kedua elemen pada satu kurva Stribeck konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memvisualisasikan posisi statis ulir (ujung kiri) vs. posisi berayun cam (melintasi mixed–EHL).</p>
  <h4>Poin bahasan</h4><ul><li>Ulir daya: pita sempit di ujung kiri (boundary)</li><li>Cam-follower: pita berayun lebar antara mixed dan EHL</li><li>Kesiapan menuju pembacaan grafik tanpa salah tafsir di Bab 10</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta pita operasi pada sumbu \(H = \eta N / P\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Plot area kerja ulir di dekat \(H\) sangat kecil. (2) Plot rentang operasi cam memanjang dari zona mixed ke awal zona EHL. (3) Tandai batas kritis suhu dan beban puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada satu kurva Stribeck yang sama, poros jurnal normal menempati satu titik stabil di kanan, sementara kontak cam bergerak maju-mundur melintasi batas mixed setiap putaran poros nok! Latihan: sebutkan satu elemen mesin lain yang juga memiliki pita kerja berayun seperti cam.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 9 dan mengantar ke kesalahan membaca kurva di Bab 10 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Jembatan menuju kajian kasus dinamis di Bab 15 dan 19.</p>
  <h4>Kesalahan umum</h4><p>Menggambar seluruh komponen mesin sebagai satu titik tunggal identik pada kurva Stribeck.</p>
  </details>

</details>

<details>
<summary><h2>Bab 10: Kesalahan membaca kurva Stribeck dengan sumbu beban terbalik</h2></summary>
<p><strong>Catatan:</strong> Bab ini membongkar lima kesalahan tafsir paling sering saat membaca kurva Stribeck—mulai dari salah arah sumbu beban \(P\), salah memilih sumbu kecepatan vs. viskositas, hingga salah menafsirkan satuan.</p>

  <details>
  <summary><h3>A. Salah membaca arah pergeseran ketika beban P naik</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan kesalahan mengira kenaikan beban menggeser titik kerja ke kanan pada kurva Stribeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu langsung menyatakan bahwa kenaikan beban \(P\) menggeser bilangan Hersey ke <strong>kiri</strong> (mendekati mixed/boundary).</p>
  <h4>Poin bahasan</h4><ul><li>Karena \(P\) berada di penyebut \(H = \eta N / P\), kenaikan \(P\) memperkecil \(H\)</li><li>Dampak fisik: beban lebih berat memeras film oli makin tipis</li><li>Hanya bila sumbu datar digambar sebagai \(P / (\eta N)\) maka arahnya terbalik</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(H = \frac{\eta N}{P} \implies \uparrow P \Rightarrow \downarrow H\) (geser ke kiri) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca label sumbu datar secara cermat sebelum menafsirkan grafik. (2) Pastikan apakah \(P\) berada di penyebut (\(\eta N/P\)) atau di pembilang (\(P/(\eta N)\)). (3) Untuk kurva Stribeck baku (\(\eta N/P\)), tandai kenaikan beban sebagai panah ke kiri.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah laporan pengujian pernah keliru menyimpulkan ‘menambah beban memindahkan bantalan ke zona hidrodinamik aman’ hanya karena penulisnya mengira semua variabel naik menggeser grafik ke kanan! Padahal pada \(\eta N/P\), beban naik justru mendorong ke kiri menuju bahaya kontak padat. Latihan: tentukan arah pergeseran titik kerja bila \(\eta\) naik, \(N\) turun, dan \(P\) tetap.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas variasi plot Sommerfeld penuh untuk desain bantalan (milik Buku 06) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 1.A. Mencegah galat tafsir fatal di Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Menghafal arah kanan/kiri tanpa mengecek terlebih dulu apakah sumbu datar memakai \(\eta N/P\) atau kebalikannya.</p>
  </details>

  <details>
  <summary><h3>B. Menukar sumbu linier dengan sumbu logaritmik saat membaca lebar rezim</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan betapa menyesatkannya membaca perbandingan dua titik kerja tanpa memeriksa skala sumbu datar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengonversi jarak visual pada skala logaritmik menjadi rasio numerik sebenarnya.</p>
  <h4>Poin bahasan</h4><ul><li>Perbedaan visual sama bisa berarti 2× di kiri atau 100× di kanan bila salah baca skala</li><li>Verifikasi penanda dekade (\(10^{-7}, 10^{-6}, 10^{-5}\))</li><li>Pengecekan rasio \(H_2 / H_1\) secara aritmetika langsung</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio sebenarnya: \(\frac{H_2}{H_1} = 10^{(\log_{10} H_2 - \log_{10} H_1)}\) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah sumbu datar berskala linier atau logaritmik. (2) Baca angka aktual kedua titik kerja (\(H_1, H_2\)). (3) Hitung rasio \(H_2/H_1\) memakai angka tersebut, bukan panjang penggaris.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika titik A ada di \(10^{-7}\) dan titik B ada di \(10^{-6}\), keduanya berjarak satu kotak pada plot log — artinya B memiliki margin bilangan Hersey <strong>10 kali lipat</strong> lebih besar dari A, bukan sekadar ‘1 satuan lebih besar’. Latihan: berapa kali lipat kenaikan \(H\) jika titik kerja bergeser dua dekade penuh ke kanan pada plot semilog?</p>
  <h4>Batas Cakupan</h4><p>Tinjauan plot data eksperimen spesifik ada di Buku 80 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Memperkuat 1.E dan 13.C.</p>
  <h4>Kesalahan umum</h4><p>Mengukur jarak dalam sentimeter pada grafik semilog untuk memperkirakan perbandingan viskositas yang dibutuhkan.</p>
  </details>

  <details>
  <summary><h3>C. Menganggap satu kurva Stribeck berlaku universal untuk semua permukaan</h3></summary>
  <p><strong>Catatan:</strong> Meluruskan anggapan bahwa satu gambar kurva Stribeck di buku teks dapat dipakai untuk segala kekasaran dan jenis aditif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga faktor yang mengubah bentuk atau posisi kurva Stribeck (kekasaran, aditif, geometri).</p>
  <h4>Poin bahasan</h4><ul><li>Kekasaran lebih tinggi menggeser transisi dan menaikkan \(\mu_{\min}\)</li><li>Aditif friction modifier menurunkan puncak kiri (tinggi rezim boundary)</li><li>Geometri celah mengubah kemiringan lereng kanan (hidrodinamik)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Bentuk kurva Stribeck: \(\mu = f(H, R_q, \text{aditif}, \text{geometri})\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa kondisi sampel yang digunakan untuk membuat kurva referensi. (2) Sesuaikan ekspektasi tinggi plateau kiri jika memakai aditif berbeda. (3) Jangan menyalin angka \(H_{\min}\) dari bantalan polos ke kontak roda gigi.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua oli dengan viskositas sama persis dapat menghasilkan kurva Stribeck berbeda di zona kiri: oli beraditif friction modifier memiliki \(\mu_{\mathrm{boundary}} \approx 0{,}06\), sedangkan oli dasar murni bisa mencapai \(\mu_{\mathrm{boundary}} \approx 0{,}14\). Latihan: jelaskan bagian mana dari kurva Stribeck yang paling berubah ketika oli dasar murni diberi aditif friction modifier.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan numerik topografi 3D kurva Stribeck (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan 2.B, 5.D, dan 10.A.</p>
  <h4>Kesalahan umum</h4><p>Memakai nilai \(H_{\min}\) tunggal dari satu jurnal untuk semua jenis mesin di pabrik.</p>
  </details>

  <details>
  <summary><h3>D. Kesalahan mencampur satuan dalam bilangan Hersey</h3></summary>
  <p><strong>Catatan:</strong> Mencatat kesalahan klasik mencampur Pa·s dengan cSt, rpm dengan rev/s, atau beban total dengan tekanan proyeksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengaudit satuan bilangan Hersey sehingga dua perhitungan berbeda dapat dibandingkan dengan adil.</p>
  <h4>Poin bahasan</h4><ul><li>Viskositas kinematik \(\nu\) (cSt) harus dikali densitas \(\rho\) untuk menjadi \(\eta\) (Pa·s)</li><li>Satuan \(P\) harus tekanan (Pa = N/m²), bukan beban total (N)</li><li>Konsistensi \(N\) (rev/s vs. rad/s)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Konversi wajib: \(\eta\ (\text{Pa}\cdot\text{s}) = \rho\ (\text{kg/m}^3) \times \nu\ (\text{cSt}) \times 10^{-6}\) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bila data oli berupa cSt (mm²/s), kalikan dengan densitas \(\rho\) (misal \(870\text{ kg/m}^3\)) dan \(10^{-6}\). (2) Pastikan \(P = W/(LD)\) menggunakan satuan meter untuk \(L, D\). (3) Pastikan \(N\) dinyatakan dalam rev/s.</p>
  <h4>Contoh &amp; latihan</h4><p>Oli ISO VG 46 pada \(40^\circ\text{C}\) (\(\nu = 46\text{ cSt}, \rho = 870\text{ kg/m}^3\)) memiliki viskositas dinamik \(\eta = 870 \times 46 \times 10^{-6} \approx 0{,}040\text{ Pa}\cdot\text{s}\). Memasukkan angka \(46\) langsung ke \(H\) akan membuat hasil meleset lebih dari 1000 kali lipat! Latihan: konversikan oli dengan \(\nu = 68\text{ cSt}\) dan \(\rho = 880\text{ kg/m}^3\) ke viskositas dinamik Pa·s.</p>
  <h4>Batas Cakupan</h4><p>Klasifikasi detail viskositas kinematik dan densitas dibahas lengkap di Buku 74 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Prasyarat mutlak sebelum latihan numerik Bab 13.</p>
  <h4>Kesalahan umum</h4><p>Mengira cSt dan Pa·s dapat saling menggantikan dalam perhitungan bilangan Hersey.</p>
  </details>

  <details>
  <summary><h3>E. Protokol pemeriksaan empat poin saat membaca kurva Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist ringkas agar pembaca tidak pernah terjebak salah tafsir grafik Stribeck pada laporan teknik.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memverifikasi label sumbu, satuan, skala, dan kondisi referensi sebuah kurva Stribeck dalam 30 detik.</p>
  <h4>Poin bahasan</h4><ul><li>Poin 1: Cek rumus sumbu datar (\(\eta N/P\) atau kebalikannya)</li><li>Poin 2: Cek skala linier vs. logaritmik</li><li>Poin 3: Cek satuan (\(\text{Pa}\cdot\text{s}\), \(\text{rev/s}\), \(\text{Pa}\))</li><li>Poin 4: Cek suhu oli, kekasaran permukaan, dan paket aditif</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Checklist 4-cek grafik Stribeck (Label–Skala–Satuan–Konteks) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca judul dan rumus kedua sumbu. (2) Identifikasi apakah jarak dekade bersifat logaritmik. (3) Pastikan satuan konsisten sebelum membandingkan dua grafik berbeda.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat membandingkan dua datasheet bantalan dari vendor berbeda, protokol 4-cek langsung menangkap bahwa Vendor A memakai \(N\) dalam rpm sedangkan Vendor B memakai \(\omega\) dalam rad/s (beda faktor \(2\pi/60\)). Latihan: gunakan protokol 4-cek untuk memeriksa mengapa satu kurva dari internet terlihat sangat curam di kanan dibanding kurva buku teks.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 10 dan mengantar ke jembatan Buku 76 di Bab 11 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menjaga ketelitian pembacaan seluruh studi kasus Bab 12–20.</p>
  <h4>Kesalahan umum</h4><p>Menyalin nilai dari dua kurva Stribeck yang sumbu datarnya berbeda definisi tanpa melakukan konversi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 11: Hubungan rezim pelumasan dengan pembentukan film Buku 76</h2></summary>
<p><strong>Catatan:</strong> Bab ini memetakan jembatan konseptual dari peta kurva Stribeck (Buku 73) menuju perhitungan tebal film minimum dan parameter rasio film Λ yang dikupas mendalam di Buku 76.</p>

  <details>
  <summary><h3>A. Posisi konseptual parameter rasio film Λ</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan secara singkat batas ketiga rezim Stribeck dengan nilai ambang rasio tebal film terhadap kekasaran gabungan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali rentang kasar Λ untuk boundary, mixed, dan full-film tanpa melakukan penurunan EHL penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Boundary: Λ &lt; 1 (film lebih tipis dari puncak kekasaran gabungan)</li><li>Mixed: 1 ≤ Λ ≤ 3 (sebagian puncak masih bersentuhan)</li><li>Full-film (HL/EHL): Λ &gt; 3 (kedua permukaan terpisah utuh)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio film \(\Lambda = \frac{h_{\min}}{\sqrt{R_{q1}^2 + R_{q2}^2}}\) (definisi rujukan dari Buku 76) (Stachowiak &amp; Batchelor, 2014; Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung kekasaran gabungan \(\sigma = \sqrt{R_{q1}^2 + R_{q2}^2}\) dari data Buku 72. (2) Bandingkan tebal film \(h_{\min}\) (akan dihitung di Buku 76) terhadap \(\sigma\). (3) Gunakan ambang \(\Lambda = 1\) dan \(\Lambda = 3\) sebagai pemetaan awal ke kurva Stribeck.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kekasaran gabungan dua cincin baja adalah \(\sigma = 0{,}25\ \mu\text{m}\) dan tebal film minimumnya \(h_{\min} = 1{,}0\ \mu\text{m}\), maka \(\Lambda = 4{,}0 &gt; 3\), menempatkan bantalan di rezim full-film aman. Latihan: tentukan rezim pelumasan bila \(h_{\min}\) turun menjadi \(0{,}4\ \mu\text{m}\) pada kekasaran gabungan yang sama.</p>
  <h4>Batas Cakupan</h4><p>Penurunan persamaan Hamrock–Dowson untuk mencari \(h_{\min}\) berada di Buku 76 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Jembatan langsung dari Buku 72 dan Buku 73 menuju Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Mengira batas \(\Lambda = 3\) bersifat kaku mutlak untuk semua geometri dan profil tekstur permukaan.</p>
  </details>

  <details>
  <summary><h3>B. Perbedaan sudut pandang Hersey (Buku 73) vs. Λ (Buku 76)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan bilangan Hersey cukup untuk analisis cepat dan kapan perhitungan Λ diperlukan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memilih indikator yang tepat (Hersey untuk pengamatan operasional, Λ untuk verifikasi desain akhir).</p>
  <h4>Poin bahasan</h4><ul><li>Hersey hanya memakai variabel operasional (\(\eta, N, P\)) tanpa mengukur kekasaran langsung</li><li>Parameter Λ memasukkan kekasaran aktual dan geometri kontak</li><li>Keduanya selaras: menaikkan \(H\) cenderung menaikkan Λ</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Korelasi tren: \(\uparrow H \implies \uparrow h_{\min} \implies \uparrow \Lambda\) pada kekasaran tetap (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan bilangan Hersey di Buku 73 untuk membandingkan perubahan suhu, beban, atau kecepatan pada mesin yang sama. (2) Gunakan parameter Λ di Buku 76 ketika mengevaluasi dua material atau kekasaran berbeda pada tahap desain.</p>
  <h4>Contoh &amp; latihan</h4><p>Seorang operator pompa cukup memantau pergeseran \(H\) saat suhu oli naik di musim kemarau; seorang perancang bantalan baru wajib menghitung Λ di Buku 76 agar menentukan spesifikasi kekasaran \(R_q\) yang tepat. Latihan: sebutkan satu faktor penting pada Λ yang tidak tampak eksplisit dalam rumus \(H = \eta N/P\).</p>
  <h4>Batas Cakupan</h4><p>Metode numerik penghitungan film di luar cakupan Buku 73 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan Batas Cakupan Buku 73 terhadap Buku 76.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan bilangan Hersey dengan parameter Λ padahal dimensi dan variabelnya berbeda.</p>
  </details>

  <details>
  <summary><h3>C. Ketergantungan tebal film terhadap kecepatan dan viskositas</h3></summary>
  <p><strong>Catatan:</strong> Memaparkan hubungan pangkat konseptual bahwa \(h_{\min}\) tumbuh bersama \(\eta\) dan \(U\), tetapi hanya sedikit turun saat beban \(W\) naik pada EHL.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memprediksi arah perubahan tebal film secara kualitatif saat mengubah kecepatan, viskositas, atau beban.</p>
  <h4>Poin bahasan</h4><ul><li>Pada HL: \(h_{\min}\) sensitif terhadap \(\eta, U,\) dan beban \(W\)</li><li>Pada EHL: \(h_{\min}\) sangat sensitif terhadap \(\eta\) dan \(U\), relatif kurang sensitif terhadap \(W\)</li><li>Alasan deformasi elastis meredam efek kenaikan beban di EHL</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kecenderungan EHL kualitatif: \(h_{\min} \propto (\eta U)^{0{,}67\text{–}0{,}7}\, W^{-0{,}07\text{–}0{,}1}\) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah kontak bertipe HL atau EHL. (2) Untuk mempertebal film EHL yang tipis, utamakan menaikkan viskositas atau kecepatan daripada hanya mengurangi sedikit beban. (3) Rujuk eksponen eksak ke Buku 76.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan bola EHL, menggandakan beban hanya menipiskan film oli sekitar \(5\%\text{–}7\%\), sedangkan menggandakan viskositas oli mempertebal film hampir \(60\%\)! Latihan: jelaskan mengapa perubahan suhu oli (yang mengubah \(\eta\)) sangat menentukan umur bantalan gelinding EHL.</p>
  <h4>Batas Cakupan</h4><p>Rumus lengkap Dowson–Higginson dan Hamrock–Dowson dibahas di Buku 76 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Menguatkan alasan praktis dari 4.C dan 7.B.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan anggapan \(h_{\min} \propto 1/W\) secara membabi buta pada kontak bola/rol EHL.</p>
  </details>

  <details>
  <summary><h3>D. Hubungan ke kurva eksperimen Buku 80 dan diagnosis Buku 81</h3></summary>
  <p><strong>Catatan:</strong> Memetakan bagaimana data teori Buku 73 divalidasi oleh pengujian Buku 80 dan dipakai di lapangan pada Buku 81.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami posisi Buku 73 dalam peta kurikulum rumpun Tribologi dan Pelumasan.</p>
  <h4>Poin bahasan</h4><ul><li>Buku 71–72: fondasi hukum gesekan dan kekasaran permukaan</li><li>Buku 73: peta tiga rezim konseptual (Kurva Stribeck)</li><li>Buku 76–81: teori film penuh, keausan, analisis oli, pelumas padat, uji lab, dan diagnosis lapangan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Alur kurikulum Tribologi: Buku 71/72 \(\to\) Buku 73 \(\to\) Buku 74/76/77 \(\to\) Buku 80/81 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan Buku 73 untuk memetakan masalah gesekan ke rezimnya. (2) Rujuk Buku 74 bila masalah terkait pilihan aditif/ISO VG. (3) Rujuk Buku 80 bila membutuhkan prosedur uji friksi laboratorium.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat bantalan menunjukkan keausan dini, pembaca memetakan posisinya ke kurva Stribeck (Buku 73), memeriksa sifat oli (Buku 74), menghitung tebal film (Buku 76), mengidentifikasi pola keausan (Buku 77), lalu menyusun rencana perbaikan lapangan (Buku 81). Latihan: tentukan buku rujukan lanjut bila Anda ingin mengukur langsung kurva Stribeck di bangku uji pin-on-disc.</p>
  <h4>Batas Cakupan</h4><p>Batas cakupan resmi rumpun Tribologi dan Pelumasan (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menjelaskan keterkaitan lintas buku di dalam rumpun yang sama.</p>
  <h4>Kesalahan umum</h4><p>Mencari prosedur uji laboratorium rinci atau spesifikasi aditif penuh di dalam buku konseptual ini.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan konsep transisi sebelum studi kasus Buku 73</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan hubungan antara Hersey, Λ, kekasaran, dan metode pelumasan sebagai bekal memasuki Bab 12.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum transisi dari konsep ke studi kasus bantalan jurnal dengan tiga parameter kunci.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga kunci analisis: bilangan Hersey, suhu/viskositas aktual, dan kekasaran relatif</li><li>Kesiapan menganalisis satu siklus kerja penuh mesin</li><li>Transisi menuju Bab 12 (bantalan jurnal start hingga putaran kerja)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ringkasan 3 parameter kendali: \(H(T_{\mathrm{op}})\), \(\Lambda\) (konseptual), dan \(P_f\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi \(H\) di tiap fase operasi. (2) Periksa kecenderungan perubahan terhadap suhu dan beban. (3) Bandingkan dengan kondisi ideal \(\Lambda &gt; 3\) untuk menilai risiko.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan menggabungkan kurva Stribeck dan gambaran \(\Lambda\), pembaca siap mengikuti bagaimana satu bantalan jurnal bergerak dari gesekan statis saat poros diam hingga mengapung di atas film oli stabil. Latihan: sebutkan dua alasan mengapa satu bantalan dapat berada di \(\Lambda = 1{,}5\) pada suhu \(90^\circ\text{C}\) namun di \(\Lambda = 4{,}0\) pada suhu \(50^\circ\text{C}\).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 11 dan membuka studi kasus Bab 12 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Prasyarat konseptual untuk Bab 12–13.</p>
  <h4>Kesalahan umum</h4><p>Mengabaikan perbedaan suhu operasi saat memindahkan prediksi dari satu kondisi ke kondisi lain.</p>
  </details>

</details>

<details>
<summary><h2>Bab 12: Studi kasus: satu bantalan jurnal melintasi tiga rezim</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengikuti satu bantalan jurnal nyata mulai dari keadaan diam, start-up, akselerasi, putaran kerja penuh, pemanasan suhu oli, hingga shutdown.</p>

  <details>
  <summary><h3>A. Spesifikasi awal bantalan jurnal dan pelumas</h3></summary>
  <p><strong>Catatan:</strong> Menyajikan data dimensi, beban radial, viskositas oli terhadap suhu, dan putaran nominal bantalan studi kasus.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung tekanan proyeksi \(P\) dan menyiapkan parameter hitung di sepanjang siklus kerja.</p>
  <h4>Poin bahasan</h4><ul><li>Data geometri: \(D = 0{,}06\text{ m}\), \(L = 0{,}06\text{ m}\), beban \(W = 7200\text{ N}\)</li><li>Pelumas: \(\eta = 0{,}08\text{ Pa}\cdot\text{s}\) (\(40^\circ\text{C}\)) dan \(\eta = 0{,}025\text{ Pa}\cdot\text{s}\) (\(75^\circ\text{C}\))</li><li>Putaran nominal kerja: \(N = 1800\text{ rpm}\) (\(30\text{ rev/s}\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan proyeksi \(P = \frac{W}{LD} = \frac{7200}{0{,}0036} = 2{,}0 \times 10^6\text{ Pa}\) (2,0 MPa) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung luas terproyeksi \(LD\) dalam meter persegi. (2) Bagi beban radial \(W\) dengan \(LD\) untuk mendapatkan \(P\). (3) Catat viskositas oli pada kondisi start dingin dan kondisi panas stabil.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan \(D = 60\text{ mm}\) dan \(L = 60\text{ mm}\), luas proyeksi adalah \(0{,}0036\text{ m}^2\), menghasilkan \(P = 2{,}0\text{ MPa}\) — tekanan tipikal bantalan jurnal industri sedang. Latihan: hitung tekanan proyeksi bila panjang bantalan diperbesar menjadi \(L = 90\text{ mm}\) pada beban sama.</p>
  <h4>Batas Cakupan</h4><p>Tidak menghitung distribusi tekanan keliling Reynolds atau aliran kebocoran samping (Buku 06) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Mengintegrasikan prosedur Bab 1.A dan 10.D ke satu kasus utuh.</p>
  <h4>Kesalahan umum</h4><p>Menghitung tekanan memakai luas permukaan silinder penuh \(\pi DL\) alih-alih luas proyeksi \(LD\).</p>
  </details>

  <details>
  <summary><h3>B. Fase 1: kondisi diam dan torsi lepas (breakaway)</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis momen sesaat ketika poros mulai diputar dari \(N = 0\) di bawah beban \(W = 7200\text{ N}\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung gaya gesek statis awal dan torsi start-up pada rezim boundary.</p>
  <h4>Poin bahasan</h4><ul><li>Pada \(N = 0\), bilangan Hersey \(H = 0\) (kontak padat penuh)</li><li>Gesekan statis awal tipikal \(\mu_s \approx 0{,}12\)–\(0{,}15\)</li><li>Perhitungan torsi lepas \(T_{\mathrm{start}} = \mu_s W (D/2)\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Torsi lepas awal: \(T_{\mathrm{start}} = \mu_s W \frac{D}{2}\) (N·m) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan koefisien gesek boundary \(\mu_s\). (2) Kalikan dengan beban radial \(W\) dan jari-jari poros \(D/2\). (3) Catat besar torsi awal yang wajib disediakan motor penggerak.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada \(\mu_s = 0{,}12\), \(W = 7200\text{ N}\), dan \(D/2 = 0{,}03\text{ m}\), torsi lepas awal mencapai \(T_{\mathrm{start}} = 0{,}12 \times 7200 \times 0{,}03 = 25{,}92\text{ N}\cdot\text{m}\). Latihan: bandingkan torsi ini dengan torsi gesek saat sudah di hidrodinamik (\(\mu = 0{,}003\)).</p>
  <h4>Batas Cakupan</h4><p>Efek pemakaian pompa angkat hidrostatik (jacking oil) hanya disinggung sebagai opsi mitigasi (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 2.A dan 6.A.</p>
  <h4>Kesalahan umum</h4><p>Mengalikan gaya gesek dengan diameter \(D\) penuh alih-alih jari-jari \(D/2\) saat menghitung torsi.</p>
  </details>

  <details>
  <summary><h3>C. Fase 2: akselerasi melintasi rezim mixed</h3></summary>
  <p><strong>Catatan:</strong> Menghitung posisi bilangan Hersey saat putaran melintasi \(120\text{ rpm}\) dan \(300\text{ rpm}\) pada oli dingin (\(40^\circ\text{C}\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memetakan pergerakan titik kerja keluar dari zona boundary menuju batas full-film.</p>
  <h4>Poin bahasan</h4><ul><li>Asumsi batas transisi bantalan: \(H_{\mathrm{trans}} = 2{,}0 \times 10^{-7}\)</li><li>Pada \(120\text{ rpm}\) (\(2\text{ rev/s}\)): \(H = 8{,}0 \times 10^{-8}\) (masih mixed!)</li><li>Pada \(300\text{ rpm}\) (\(5\text{ rev/s}\)): \(H = 2{,}0 \times 10^{-7}\) (tepat di batas lift-off)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada \(40^\circ\text{C}\) (\(\eta = 0{,}08\text{ Pa}\cdot\text{s}\)): \(N_{\mathrm{lift}} = \frac{2{,}0\times 10^{-7}\cdot 2{,}0\times 10^6}{0{,}08} = 5\text{ rev/s} = 300\text{ rpm}\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(H\) pada tiap putaran antara. (2) Bandingkan terhadap \(H_{\mathrm{trans}}\). (3) Tentukan putaran \(N_{\mathrm{lift}}\) ketika seluruh beban mulai ditopang penuh fluida.</p>
  <h4>Contoh &amp; latihan</h4><p>Selama poros berakselerasi dari \(0\) sampai \(300\text{ rpm}\) pada suhu \(40^\circ\text{C}\), bantalan melintasi zona boundary lalu mixed; lewat \(300\text{ rpm}\), poros terangkat penuh dari permukaan selubung. Latihan: hitung \(H\) pada \(180\text{ rpm}\) (\(3\text{ rev/s}\)) dan perkirakan posisinya relatif terhadap \(H_{\mathrm{trans}}\).</p>
  <h4>Batas Cakupan</h4><p>Tidak memodelkan dinamika inersia waktu akselerasi poros (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Penerapan langsung 3.B dan 6.D.</p>
  <h4>Kesalahan umum</h4><p>Mengira poros langsung terangkat begitu putaran menyentuh \(10\text{ rpm}\).</p>
  </details>

  <details>
  <summary><h3>D. Fase 3: putaran kerja penuh saat dingin dan saat panas</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan bilangan Hersey pada \(1800\text{ rpm}\) antara oli awal (\(40^\circ\text{C}\)) dan oli suhu kerja stabil (\(75^\circ\text{C}\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membuktikan bahwa pemanasan oli menurunkan margin Hersey lebih dari tiga kali lipat meski tetap di zona aman.</p>
  <h4>Poin bahasan</h4><ul><li>Pada \(40^\circ\text{C}\) (\(\eta = 0{,}08\)): \(H = 1{,}20 \times 10^{-6}\) (margin \(6\times\) di atas \(H_{\mathrm{trans}}\))</li><li>Pada \(75^\circ\text{C}\) (\(\eta = 0{,}025\)): \(H = 3{,}75 \times 10^{-7}\) (margin \(1{,}88\times\) di atas \(H_{\mathrm{trans}}\))</li><li>Penurunan geser viskos menguntungkan efisiensi selama tetap di kanan \(H_{\mathrm{trans}}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada \(N = 30\text{ rev/s}\): \(H_{40^\circ} = 1{,}20 \times 10^{-6}\); \(H_{75^\circ} = 3{,}75 \times 10^{-7}\) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(H\) memakai \(\eta_{40^\circ\text{C}}\). (2) Hitung ulang \(H\) memakai \(\eta_{75^\circ\text{C}}\). (3) Evaluasi margin keamanan \(H_{75^\circ\text{C}} / H_{\mathrm{trans}}\) untuk memastikan tetap di atas 1,5.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat bantalan mencapai suhu stabil \(75^\circ\text{C}\), bilangan Hersey turun dari \(1{,}20 \times 10^{-6}\) menjadi \(3{,}75 \times 10^{-7}\). Meski rugi geser viskos ikut turun, margin keamanan terhadap zona mixed masih \(1{,}88\times\) — cukup aman untuk beban stabil. Latihan: evaluasi apakah margin masih aman bila suhu naik hingga viskositas tinggal \(0{,}012\text{ Pa}\cdot\text{s}\).</p>
  <h4>Batas Cakupan</h4><p>Keseimbangan termal penuh rumah bantalan dihitung di Buku 06 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 1.C, 7.D, dan Bab 14.</p>
  <h4>Kesalahan umum</h4><p>Menyatakan bantalan sangat aman berdasarkan perhitungan suhu \(40^\circ\text{C}\) tanpa mengecek kondisi panas \(75^\circ\text{C}\).</p>
  </details>

  <details>
  <summary><h3>E. Fase 4: perlambatan shutdown panas dan risiko kontak dini</h3></summary>
  <p><strong>Catatan:</strong> Menghitung kecepatan lift-off ulang saat mesin dimatikan dalam kondisi oli masih panas (\(75^\circ\text{C}\)).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menunjukkan secara numerik bahwa poros menyentuh kembali bantalan di putaran jauh lebih tinggi saat shutdown panas.</p>
  <h4>Poin bahasan</h4><ul><li>Pada \(75^\circ\text{C}\) (\(\eta = 0{,}025\)): \(N_{\mathrm{touchdown}} = 16\text{ rev/s} = 960\text{ rpm}\)!</li><li>Bandingkan dengan \(300\text{ rpm}\) saat start dingin (lebih dari \(3\times\) lebih tinggi!)</li><li>Implikasi keausan selama fase coast-down panjang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(N_{\mathrm{touchdown}} = \frac{H_{\mathrm{trans}} P}{\eta_{75^\circ\text{C}}} = \frac{2{,}0\times 10^{-7}\cdot 2{,}0\times 10^6}{0{,}025} = 16\text{ rev/s} = 960\text{ rpm}\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan viskositas panas \(\eta_{75^\circ\text{C}}\). (2) Hitung \(N_{\mathrm{touchdown}}\) dan bandingkan terhadap \(N_{\mathrm{lift}}\) dingin (\(300\text{ rpm}\)). (3) Rekomendasikan sistem pendinginan oli atau jacking oil bila durasi shutdown lama.</p>
  <h4>Contoh &amp; latihan</h4><p>Saat dimatikan dari \(1800\text{ rpm}\) dalam keadaan panas, bantalan sudah jatuh ke rezim mixed pada \(960\text{ rpm}\) — lebih dari setengah kecepatan kerjanya! Inilah sebab nyata mengapa banyak mesin turbin atau pompa besar membutuhkan pelumasan tambahan saat coast-down. Latihan: berapa suhu/viskositas minimum agar \(N_{\mathrm{touchdown}}\) tetap di bawah \(600\text{ rpm}\)?</p>
  <h4>Batas Cakupan</h4><p>Lanjutan langsung 6.B (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menunjukkan kekuatan kuantitatif kurva Stribeck untuk perencanaan operasi mesin.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan poros baru menyentuh bantalan di \(300\text{ rpm}\) saat shutdown panas.</p>
  </details>

  <details>
  <summary><h3>F. Ringkasan satu siklus penuh bantalan jurnal</h3></summary>
  <p><strong>Catatan:</strong> Merangkum keempat fase studi kasus ke dalam satu tabel perbandingan \((N, T, \eta, H, \text{Rezim})\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyajikan diagnosis siklus operasi lengkap satu bantalan jurnal dalam format laporan teknik ringkas.</p>
  <h4>Poin bahasan</h4><ul><li>Tabel 5 baris: Diam, Akselerasi, Kerja Dingin, Kerja Panas, Shutdown Panas</li><li>Pola penandaan titik rawan (torsi start dan shutdown panas)</li><li>Rekomendasi praktis: aditif AW, pendinginan oli, atau oli multigrade</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Format laporan siklus: \((\text{Fase}, N, \eta, H, \text{Margin}, \text{Rezim})\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kumpulkan angka dari 12.A–12.E ke satu tabel. (2) Tandai fase dengan margin terendah. (3) Tulis rekomendasi mitigasi konkret berbasis rezim.</p>
  <h4>Contoh &amp; latihan</h4><p>Dari lima fase yang diuji, dua fase paling kritis adalah <em>breakaway</em> (torsi awal \(25{,}9\text{ N}\cdot\text{m}\)) dan <em>shutdown panas</em> (jatuh ke mixed mulai \(960\text{ rpm}\)). Latihan: lengkapi rekomendasi oli atau perawatan bila bantalan ini harus dinyalakan-dimatikan 10 kali per hari.</p>
  <h4>Batas Cakupan</h4><p>Menutup studi kasus Bab 12 sebelum latihan mandiri Bab 13 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Templat laporan bagi studi lapangan Buku 81.</p>
  <h4>Kesalahan umum</h4><p>Melaporkan hanya satu nilai \(H\) nominal tanpa memeriksa kondisi transisi start-up dan shutdown.</p>
  </details>

</details>

<details>
<summary><h2>Bab 13: Latihan menempatkan titik kerja mesin pada kurva Stribeck</h2></summary>
<p><strong>Catatan:</strong> Bab ini memandu latihan perhitungan bilangan Hersey dari data viskositas kinematik (cSt), densitas, beban, dan putaran, serta pemetaan titik kerjanya pada kurva Stribeck.</p>

  <details>
  <summary><h3>A. Konversi data lembar teknik pelumas ke viskositas dinamik</h3></summary>
  <p><strong>Catatan:</strong> Melatih perubahan data lembar oli industri (ISO VG, cSt, densitas) ke satuan Pa·s untuk dipakai dalam bilangan Hersey.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengonversi viskositas kinematik \(\nu\) (cSt) menjadi viskositas dinamik \(\eta\) (Pa·s) dengan akurasi penuh.</p>
  <h4>Poin bahasan</h4><ul><li>Hubungan \(\eta = \rho \nu\) (dengan \(1\text{ cSt} = 10^{-6}\text{ m}^2/\text{s}\))</li><li>Uji kasus ISO VG 32, ISO VG 46, dan ISO VG 100</li><li>Pengecekan orde besaran (\(0{,}01\text{–}0{,}15\text{ Pa}\cdot\text{s}\))</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\eta\ (\text{Pa}\cdot\text{s}) = \rho\ (\text{kg/m}^3) \cdot \nu\ (\text{cSt}) \cdot 10^{-6}\) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Baca nilai \(\nu\) pada suhu kerja aktual (bukan asal \(40^\circ\text{C}\)). (2) Baca densitas \(\rho\) (sekitar \(850\text{–}890\text{ kg/m}^3\) untuk oli mineral). (3) Kalikan \(\rho \cdot \nu \cdot 10^{-6}\) untuk memperoleh \(\eta\) (Pa·s).</p>
  <h4>Contoh &amp; latihan</h4><p>Oli dengan \(\nu = 22\text{ cSt}\) pada \(60^\circ\text{C}\) dan \(\rho = 860\text{ kg/m}^3\) memiliki viskositas dinamik \(\eta = 860 \times 22 \times 10^{-6} \approx 0{,}0189\text{ Pa}\cdot\text{s}\). Latihan: hitung \(\eta\) (Pa·s) untuk oli berviskositas \(50\text{ cSt}\) dan densitas \(875\text{ kg/m}^3\).</p>
  <h4>Batas Cakupan</h4><p>Detail koreksi densitas terhadap suhu dibahas di Buku 74 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Melatih langsung 10.D.</p>
  <h4>Kesalahan umum</h4><p>Membagi \(\nu\) dengan \(\rho\) alih-alih mengalikan, atau lupa faktor \(10^{-6}\).</p>
  </details>

  <details>
  <summary><h3>B. Menghitung bilangan Hersey untuk beberapa mesin industri</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan latihan penempatan titik kerja pada tiga profil mesin berbeda: pompa cepat, gearbox lambat, dan bantalan kipas.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung \(P\) dan \(H\) bagi tiga tipe mesin dan mengurutkannya dari paling kiri hingga paling kanan pada kurva Stribeck.</p>
  <h4>Poin bahasan</h4><ul><li>Kasus 1: pompa \(3000\text{ rpm}\), beban ringan, oli encer</li><li>Kasus 2: mixer/gearbox lambat \(60\text{ rpm}\), beban berat</li><li>Kasus 3: bantalan kipas \(1200\text{ rpm}\), beban sedang</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(P = \frac{W}{LD}\) (Pa); \(H = \frac{\eta N}{P}\) dengan \(N\) dalam rev/s (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung \(N\) (rev/s) dan \(P\) (Pa) untuk tiap mesin. (2) Kalikan \(\eta N\) lalu bagi dengan \(P\). (3) Urutkan ketiga nilai \(H\) dari terkecil (paling dekat boundary) hingga terbesar (paling dalam di HL).</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin A (\(\eta=0{,}02, N=50, P=1\text{ MPa}\)) memberi \(H_A = 1{,}0 \times 10^{-6}\); Mesin B (\(\eta=0{,}10, N=1, P=5\text{ MPa}\)) memberi \(H_B = 2{,}0 \times 10^{-8}\) (50 kali lebih ke kiri dari A!). Latihan: hitung \(H\) untuk Mesin C (\(\eta = 0{,}04\text{ Pa}\cdot\text{s}, N = 1200\text{ rpm}, P = 2\text{ MPa}\)) lalu urutkan A, B, C.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan memakai dimensi proyeksi bantalan polos standar (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Melatih aplikasi 1.A dan 10.A.</p>
  <h4>Kesalahan umum</h4><p>Membandingkan ketiga mesin menggunakan viskositas \(\eta\) saja tanpa memasukkan perbedaan \(N\) dan \(P\).</p>
  </details>

  <details>
  <summary><h3>C. Memetakan pergeseran titik kerja akibat perubahan beban dan kecepatan</h3></summary>
  <p><strong>Catatan:</strong> Melatih perhitungan posisi baru \(H_2\) dari posisi awal \(H_1\) memakai faktor pengali tanpa menghitung ulang dari nol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memprediksi pergeseran dekade pada sumbu semilog ketika kombinasi \((\eta, N, P)\) berubah.</p>
  <h4>Poin bahasan</h4><ul><li>Rumus rasio: \(\frac{H_2}{H_1} = \frac{\eta_2}{\eta_1} \cdot \frac{N_2}{N_1} \cdot \frac{P_1}{P_2}\)</li><li>Cek arah panah di grafik semilog</li><li>Identifikasi apakah perpindahan melintasi ambang \(H_{\mathrm{trans}}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\frac{H_2}{H_1} = \left(\frac{\eta_2}{\eta_1}\right)\left(\frac{N_2}{N_1}\right)\left(\frac{P_1}{P_2}\right)\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung rasio perubahan masing-masing faktor (\(\eta, N, P\)). (2) Kalikan ketiga rasio (ingat \(P\) terbalik: \(P_1/P_2\)). (3) Kalikan hasil rasio terhadap \(H_1\) awal.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika kecepatan turun menjadi setengah (\(N_2/N_1 = 0{,}5\)), beban naik dua kali (\(P_1/P_2 = 0{,}5\)), dan viskositas turun \(20\%\) (\(\eta_2/\eta_1 = 0{,}8\)), maka \(H_2/H_1 = 0{,}5 \times 0{,}5 \times 0{,}8 = 0{,}20\) — titik kerja merosot 5 kali lipat ke kiri! Latihan: hitung rasio \(H_2/H_1\) bila kecepatan naik \(1{,}5\times\), beban naik \(1{,}5\times\), dan viskositas tetap.</p>
  <h4>Batas Cakupan</h4><p>Bila kedua rasio saling meniadakan, posisi titik kerja pada kurva tetap sama (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Memperkuat intuisi analitis sebelum Bab 14 (Pengaruh temperatur).</p>
  <h4>Kesalahan umum</h4><p>Menulis faktor beban sebagai \(P_2/P_1\) sehingga efek beban justru memperkuat \(H\).</p>
  </details>

  <details>
  <summary><h3>D. Menentukan viskositas minimum agar tetap di kanan batas transisi</h3></summary>
  <p><strong>Catatan:</strong> Menyelesaikan perhitungan balik untuk mencari \(\eta_{\min}\) pada suhu kerja guna menjaga margin aman di rezim full-film.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menghitung viskositas dinamik dan kinematik minimum yang disyaratkan pada suhu operasi tertentu.</p>
  <h4>Poin bahasan</h4><ul><li>Isolasi \(\eta_{\min} = \frac{H_{\mathrm{batas}} P}{N}\)</li><li>Konversi balik ke cSt memakai \(\nu = \eta / \rho \times 10^6\)</li><li>Pemilihan tingkat ISO VG standar terdekat ke atas</li></ul>
  <h4>Definisi &amp; notasi</h4><p>\(\eta_{\min} = \frac{H_{\mathrm{batas}} P}{N}\) (Pa·s) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tetapkan \(H_{\mathrm{batas}}\) dengan margin keamanan (misal \(1{,}5 H_{\min}\)). (2) Hitung \(\eta_{\min}\) pada putaran terendah dan beban tertinggi. (3) Ubah ke cSt dan pilih oli komersial dengan viskositas di atasnya pada suhu kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Untuk \(H_{\mathrm{batas}} = 3{,}0 \times 10^{-7}\), \(P = 2{,}5\text{ MPa}\), dan \(N = 25\text{ rev/s}\) (\(1500\text{ rpm}\)), dibutuhkan \(\eta_{\min} = \frac{3\times 10^{-7}\cdot 2{,}5\times 10^6}{25} = 0{,}030\text{ Pa}\cdot\text{s}\) (setara \(\approx 34{,}5\text{ cSt}\) pada suhu kerja untuk \(\rho = 870\)). Latihan: hitung \(\eta_{\min}\) bila putaran diturunkan ke \(15\text{ rev/s}\).</p>
  <h4>Batas Cakupan</h4><p>Pemilihan merek dan kode ISO VG penuh mengacu pada Buku 74 dan 81 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan langsung 7.B dan 13.A.</p>
  <h4>Kesalahan umum</h4><p>Membulatkan hasil \(\nu_{\min}\) ke tingkat ISO VG lebih rendah alih-alih lebih tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Audit mandiri latihan penempatan titik kerja</h3></summary>
  <p><strong>Catatan:</strong> Menyediakan kunci verifikasi langkah demi langkah untuk memeriksa apakah hasil penempatan titik kerja sudah logis.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menguji konsistensi urutan besaran \(H\) (biasanya \(10^{-8}\) sampai \(10^{-5}\)) dan satuan akhir.</p>
  <h4>Poin bahasan</h4><ul><li>Rentang tipikal \(H\) bantalan industri dalam SI: \(10^{-8}\text{–}10^{-5}\)</li><li>Tanda salah satuan bila \(H\) bernilai \(10^2\) atau \(10^{-15}\)</li><li>Pengecekan silang dengan protokol 10.E</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan orde besaran wajar \(H \in [10^{-8}, 10^{-5}]\) untuk bantalan minyak konvensional (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa pangkat sepuluh dari \(H\) hasil hitungan. (2) Jika jauh di luar \([10^{-8}, 10^{-5}]\), periksa ulang konversi cSt \(\to\) Pa·s dan mm \(\to\) m. (3) Konfirmasi kembali jenis rezim dengan kondisi mesin nyata.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika sebuah perhitungan bantalan pompa menghasilkan \(H = 0{,}025\), kemungkinan besar penulis lupa mengonversi \(\nu\) (cSt) dengan faktor \(10^{-6}\) atau memakai beban \(W\) dalam kN alih-alih Pa! Latihan: diagnosis sumber galat pada perhitungan yang menghasilkan \(H = 5 \times 10^{-13}\) pada bantalan jurnal normal.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 13 dan mengantar ke pengaruh temperatur di Bab 14 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Validasi praktis sebelum membahas faktor suhu.</p>
  <h4>Kesalahan umum</h4><p>Menerima angka \(H\) hasil kalkulator tanpa memeriksa kewajaran orde besarannya.</p>
  </details>

</details>

<details>
<summary><h2>Bab 14: Pengaruh temperatur terhadap pergeseran kurva Stribeck</h2></summary>
<p><strong>Catatan:</strong> Bab ini membedah dampak perubahan suhu oli terhadap viskositas dinamik \(\eta(T)\), pergeseran posisi titik kerja di kurva Stribeck, serta peran indeks viskositas (VI).</p>

  <details>
  <summary><h3>A. Penurunan eksponensial viskositas oli terhadap suhu</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual seberapa tajam viskositas oli mineral jatuh ketika temperatur naik dari suhu ruang ke suhu operasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu memperkirakan perubahan orde bilangan Hersey akibat pemanasan oli \(20^\circ\text{C} \to 80^\circ\text{C}\).</p>
  <h4>Poin bahasan</h4><ul><li>Perubahan suhu \(+15^\circ\text{C}\)–\(20^\circ\text{C}\) sering memangkas viskositas oli hingga separuhnya</li><li>Hukum hubungan suhu-viskositas (konsep Arrhenius / Walther)</li><li>Mengapa kenaikan suhu menjadi pemicu utama jatuhnya titik kerja ke kiri</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Penurunan viskositas kualitatif: \(\uparrow T \implies \downarrow\downarrow \eta(T) \implies \downarrow\downarrow H\) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat suhu awal dan suhu puncak operasi oli. (2) Baca nilai \(\eta\) pada kedua suhu tersebut dari grafik pabrikan. (3) Hitung rasio \(\eta_{\mathrm{panas}} / \eta_{\mathrm{dingin}}\) sebagai faktor geser kiri pada kurva Stribeck.</p>
  <h4>Contoh &amp; latihan</h4><p>Sebuah oli hidrolik yang memiliki viskositas \(0{,}040\text{ Pa}\cdot\text{s}\) pada \(40^\circ\text{C}\) dapat turun menjadi hanya \(0{,}010\text{ Pa}\cdot\text{s}\) pada \(75^\circ\text{C}\) — mendorong bilangan Hersey ke kiri sejauh <strong>4 kali lipat</strong> pada putaran dan beban sama! Latihan: jelaskan efeknya pada kurva Stribeck saat sistem pendingin oli mengalami penyumbatan sehingga suhu oli naik dari \(60^\circ\text{C}\) ke \(90^\circ\text{C}\).</p>
  <h4>Batas Cakupan</h4><p>Rumus Walther (ASTM D341) dan indeks viskositas penuh diulas pada Buku 74 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 6.B dan 7.D. Berlanjut ke peran VI di 14.B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan penurunan viskositas oli terhadap suhu bersifat linier lambat seperti pemuaian logam.</p>
  </details>

  <details>
  <summary><h3>B. Peran indeks viskositas (VI) dalam menstabilkan titik kerja</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan oli ber-VI rendah vs. ber-VI tinggi (misal sintetik atau multigrade) dalam menjaga kestabilan posisi pada kurva Stribeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa oli ber-VI tinggi mempersempit pergeseran titik kerja antara start dingin dan operasi panas.</p>
  <h4>Poin bahasan</h4><ul><li>Oli VI tinggi: lebih encer saat start dingin (mengalir cepat) dan lebih kental saat panas (film terjaga)</li><li>Mengurangi lebar pita ayunan titik kerja \(H_{\mathrm{dingin}} \leftrightarrow H_{\mathrm{panas}}\)</li><li>Keunggulan khusus pada mesin luar ruang dengan variasi suhu lingkungan lebar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Stabilitas termal viskositas diukur oleh Indeks Viskositas (VI) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bandingkan rasio \(\eta(40^\circ\text{C}) / \eta(100^\circ\text{C})\) dari dua kandidat oli. (2) Oli dengan rasio lebih kecil memiliki VI lebih tinggi. (3) Pilih oli VI tinggi untuk memperkecil risiko jatuh ke mixed saat suhu puncak.</p>
  <h4>Contoh &amp; latihan</h4><p>Oli mineral biasa (VI \(\approx 95\)) mengalami penurunan viskositas lebih tajam dari \(40^\circ\text{C}\) ke \(100^\circ\text{C}\) dibandingkan oli sintetik PAO (VI \(\approx 140\)); pada suhu \(100^\circ\text{C}\), oli sintetik mempertahankan film lebih tebal sehingga posisi Hersey tetap lebih jauh ke kanan. Latihan: sebutkan keuntungan operasional memakai oli VI tinggi saat mesin harus start pada pagi hari dingin (\(10^\circ\text{C}\)) dan bekerja siang hari panas (\(90^\circ\text{C}\)).</p>
  <h4>Batas Cakupan</h4><p>Perhitungan standar ISO 2909 untuk angka VI dibahas di Buku 74 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Buku 74 ke stabilitas rezim Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Mengira angka VI menyatakan seberapa kental oli pada satu suhu (bukan kemiringan perubahannya terhadap suhu).</p>
  </details>

  <details>
  <summary><h3>C. Interaksi pemanasan geser dengan titik keseimbangan termal</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana bantalan menemukan suhu operasi stabil (steady-state thermal balance) di antara panas gesek dan pendinginan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan pergeseran menuju keseimbangan sehat dari kondisi thermal runaway (8.A).</p>
  <h4>Poin bahasan</h4><ul><li>Saat dingin, \(\eta\) besar \(\to\) panas gesek tinggi \(\to\) suhu naik</li><li>Kenaikan suhu menurunkan \(\eta\) \(\to\) panas gesek turun hingga sama dengan laju pendinginan</li><li>Jika titik keseimbangan ini jatuh di kanan \(H_{\min}\), sistem stabil</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Keseimbangan termal: \(P_{\mathrm{gesek}}(\eta(T)) = P_{\mathrm{pendinginan}}(T - T_{\mathrm{lingk}})\) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah kenaikan suhu menurunkan gesekan (rezim HL) atau justru menaikkan gesekan (rezim mixed/boundary). (2) Di rezim HL, panas yang turun membantu menahan kenaikan suhu. (3) Di rezim mixed/boundary, waspadai runaway.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan jurnal sehat yang start di \(30^\circ\text{C}\) akan menghangat sendiri hingga misalnya \(65^\circ\text{C}\) lalu mendatar stabil karena penurunan viskositas di rezim HL menurunkan panas gesek. Namun bila beban terlalu berat sehingga \(65^\circ\text{C}\) mendorongnya masuk ke lereng kiri, suhu akan terus meroket! Latihan: jelaskan mengapa suhu lingkungan pabrik yang naik \(10^\circ\text{C}\) dapat mendorong bantalan dari zona stabil ke ambang risiko.</p>
  <h4>Batas Cakupan</h4><p>Pemodelan perpindahan panas konveksi rumah bantalan berada di bidang Termofluida (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Membandingkan umpan balik termal stabil HL vs. thermal runaway 8.A.</p>
  <h4>Kesalahan umum</h4><p>Menganggap setiap kenaikan suhu bantalan selama fase pemanasan awal merupakan tanda kegagalan.</p>
  </details>

  <details>
  <summary><h3>D. Menaksir dampak degradasi termal dan pengenceran bahan bakar</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa selain suhu sesaat, kontaminasi bahan bakar (fuel dilution) atau kerusakan shear aditif juga menggeser kurva ke kiri.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan penurunan viskositas reversibel akibat suhu dari penurunan permanen akibat kontaminasi/shear.</p>
  <h4>Poin bahasan</h4><ul><li>Fuel dilution pada mesin diesel menurunkan viskositas di semua suhu</li><li>Thermal shearing pada oli multigrade memotong rantai polimer VI improver</li><li>Oksidasi jangka panjang justru dapat mengentalkan oli dan menyumbat jalur</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Dua jenis pergeseran viskositas: reversibel (suhu \(T\)) vs. ireversibel (kontaminasi/degradasi) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Cek suhu operasi terlebih dulu. (2) Jika suhu normal tetapi viskositas uji rendah, periksa kemungkinan fuel dilution atau shear-down. (3) Ganti oli segera bila viskositas turun melebihi batas \(15\%\text{–}20\%\) dari nilai baru.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila kebocoran injektor mencampur \(5\%\) solar ke dalam oli mesin, viskositas oli merosot tajam di segala temperatur — memindahkan bantalan dan ring piston lebih dekat ke rezim mixed meski pendingin berfungsi sempurna. Latihan: sebutkan mengapa uji oli bekas (Buku 78) penting untuk mendeteksi masalah ini lebih awal.</p>
  <h4>Batas Cakupan</h4><p>Analisis laboratorium fuel dilution dan oksidasi berada di Buku 78 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Buku 73 dengan pemantauan kondisi Buku 78.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan kapasitas kipas pendingin untuk mengatasi masalah penurunan viskositas akibat fuel dilution.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan pengendalian temperatur untuk menjaga rezim</h3></summary>
  <p><strong>Catatan:</strong> Menyusun checklist tiga lapis pengendalian termal agar titik kerja tetap terkunci di zona aman kurva Stribeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat merekomendasikan langkah pengendalian suhu yang sesuai (pendingin, kebersihan sirip, oli VI tinggi).</p>
  <h4>Poin bahasan</h4><ul><li>Pastikan pendingin oli / sirip udara rumah bantalan bebas kerak</li><li>Gunakan oli ber-VI tinggi pada mesin dengan rentang suhu lebar</li><li>Tetapkan ambang alarm suhu sebelum titik kerja menyentuh \(H_{\min}\)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Ambang alarm suhu: ditetapkan di bawah suhu kritis \(T_{\mathrm{kritis}}\) di mana \(H(T_{\mathrm{kritis}}) = H_{\min}\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung viskositas kritis \(\eta_{\min}\) dari 13.D. (2) Cari suhu oli \(T_{\mathrm{kritis}}\) yang sesuai dengan \(\eta_{\min}\). (3) Setel alarm peringatan operator \(10^\circ\text{C}\)–\(15^\circ\text{C}\) di bawah \(T_{\mathrm{kritis}}\).</p>
  <h4>Contoh &amp; latihan</h4><p>Jika bantalan diprediksi menyentuh \(H_{\min}\) saat oli mencapai \(95^\circ\text{C}\), alarm suhu rumah bantalan sebaiknya disetel pada \(80^\circ\text{C}\)–\(85^\circ\text{C}\) agar operator punya waktu menurunkan beban sebelum kerusakan terjadi. Latihan: sebutkan tindakan perbaikan paling cepat saat alarm suhu berbunyi akibat sirip pendingin tertutup debu.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 14 dan mengantar ke siklus beban kejut di Bab 15 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori suhu-viskositas dengan proteksi operasi harian.</p>
  <h4>Kesalahan umum</h4><p>Menetapkan batas alarm suhu seragam (\(100^\circ\text{C}\)) untuk semua jenis bantalan tanpa memeriksa viskositas oli masing-masing.</p>
  </details>

</details>

<details>
<summary><h2>Bab 15: Rezim kerja mesin start-stop dan siklus beban kejut</h2></summary>
<p><strong>Catatan:</strong> Bab ini mengulas tantangan tribologi pada mesin berulang kali menyala-mati (start-stop) dan mesin berbeban impulsif (mesin pres, crusher, kompresor piston).</p>

  <details>
  <summary><h3>A. Akumulasi keausan pada mesin sering start-stop</h3></summary>
  <p><strong>Catatan:</strong> Menunjukkan bahwa sebagian besar umur keausan bantalan dapat terkuras pada momen transisi start-stop meskipun durasinya singkat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa dua mesin dengan total jam kerja sama bisa memiliki keausan berbeda bila frekuensi start-stop berbeda.</p>
  <h4>Poin bahasan</h4><ul><li>Satu siklus start-stop memaksa bantalan melintasi boundary dan mixed dua kali</li><li>Ketiadaan waktu jeda pendinginan vs. oli terdrainase habis saat mati lama</li><li>Contoh: mesin pengangkat (hoist), lift, dan kendaraan perkotaan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Akumulasi kerusakan transisi sebanding dengan jumlah siklus \(n_{\mathrm{siklus}}\) selain jam jalan kontinu (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung jumlah siklus start-stop per hari dan per tahun. (2) Bandingkan waktu di zona boundary terhadap total waktu operasi. (3) Tingkatkan perlindungan aditif AW atau pakai pelumasan pra-tekanan bila frekuensi start-stop tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Mesin diesel cadangan yang dinyalakan untuk uji pendek 15 menit setiap minggu mengumpulkan lebih banyak proporsi keausan start-up dibandingkan generator dasar yang berjalan stabil berhari-hari tanpa dimatikan. Latihan: sebutkan dua komponen tambahan yang dapat melindungi bantalan mesin start-stop.</p>
  <h4>Batas Cakupan</h4><p>Tidak membahas pemodelan kuantitatif umur lelah kumulatif (Miner's rule) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Memperdalam 6.A–6.B dan 6.E.</p>
  <h4>Kesalahan umum</h4><p>Menjadwalkan perawatan bantalan semata berdasarkan total jam jalan tanpa menghitung jumlah siklus start-stop.</p>
  </details>

  <details>
  <summary><h3>B. Dampak beban kejut (shock load) terhadap keruntuhan film</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bagaimana lonjakan beban sesaat \(W_{\mathrm{puncak}} \gg W_{\mathrm{rata}}\) menekan bilangan Hersey ke kiri secara instan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan risiko beban kejut sesaat pada bantalan luncur (mixed/boundary) dan bantalan gelinding (indentasi).</p>
  <h4>Poin bahasan</h4><ul><li>Beban kejut memeras ketebalan film oli ke bawah puncak asperity</li><li>Efek squeeze-film membantu meredam sesaat bila durasi impak sangat singkat</li><li>Beban berulang cepat dapat memicu kelelahan permukaan dan keretakan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Faktor layanan beban kejut \(K_s &gt; 1\): \(H_{\mathrm{ef}} = \frac{\eta N}{K_s P_{\mathrm{rata}}}\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Estimasi faktor beban kejut \(K_s\) sesuai jenis mesin (misal \(1{,}5\text{–}2{,}5\) untuk crusher/punch press). (2) Gunakan \(P_{\mathrm{ef}} = K_s P_{\mathrm{rata}}\) saat menghitung bilangan Hersey. (3) Pastikan titik kerja puncak tidak jatuh ke scuffing.</p>
  <h4>Contoh &amp; latihan</h4><p>Jika mesin pencacah (crusher) memiliki beban rata-rata \(2\text{ MPa}\) tetapi lonjakan batu keras memberi \(K_s = 2{,}5\) (\(P_{\mathrm{puncak}} = 5\text{ MPa}\)), bilangan Hersey sesaat anjlok hingga \(40\%\) dari nilai nominalnya! Latihan: hitung ulang margin keamanan \(H_{\mathrm{ef}}/H_{\mathrm{trans}}\) pada mesin dengan \(H_{\mathrm{nom}} = 5 \times 10^{-7}\), \(H_{\mathrm{trans}} = 2{,}5 \times 10^{-7}\), dan \(K_s = 2{,}0\).</p>
  <h4>Batas Cakupan</h4><p>Persamaan diferensial squeeze-film Reynolds berada di Buku 76 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan 6.C ke pemakaian faktor layanan desain.</p>
  <h4>Kesalahan umum</h4><p>Menilai keamanan mesin pemecah batu hanya memakai beban daya rata-rata motor.</p>
  </details>

  <details>
  <summary><h3>C. Peran squeeze-film sebagai penyelamat sesaat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara kualitatif mengapa oli kental membutuhkan waktu untuk terperas keluar saat dua permukaan saling mendekat cepat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan efek squeeze-film (gerak normal) dari efek baji hidrodinamik (gerak tangensial).</p>
  <h4>Poin bahasan</h4><ul><li>Saat dua pelat mendekat cepat, fluida di celah membangun tekanan penolak sesaat</li><li>Mekanisme kunci yang menyelamatkan bantalan pena piston (wrist pin) mesin torak</li><li>Bekerja makin efektif bila viskositas oli tinggi dan durasi impak singkat</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tekanan squeeze-film sebanding dengan \(\eta\) dan laju pendekatan \(-\frac{dh}{dt}\) (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kenali kontak dengan beban bolak-balik cepat meski kecepatan gesernya rendah. (2) Pahami bahwa squeeze-film menunda kontak logam sampai arah beban berbalik. (3) Jaga pasokan oli agar celah kembali terisi saat beban terlepas.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan pena piston mesin 4-tak, sudut ayun kecil membuat kecepatan geser rendah, tetapi efek squeeze-film saat tekanan pembakaran mendorong piston ke bawah menjaga film oli agar tidak pecah total. Latihan: sebutkan perbedaan arah gerak permukaan antara pembangkitan <em>oil wedge</em> dan <em>squeeze-film</em>.</p>
  <h4>Batas Cakupan</h4><p>Solusi analitis squeeze-film untuk pelat paralel/lingkaran dibahas di Buku 76 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Melengkapi mekanisme 4.A pada konteks beban dinamis.</p>
  <h4>Kesalahan umum</h4><p>Mengira squeeze-film mampu menopang beban statis searah secara permanen tanpa kecepatan geser.</p>
  </details>

  <details>
  <summary><h3>D. Pemilihan pelumas khusus untuk siklus start-stop dan kejut</h3></summary>
  <p><strong>Catatan:</strong> Merangkum ciri pelumas yang tepat bagi mesin berisiko transisi tinggi: aditif AW/EP kuat, VI tinggi, dan ketahanan oksidasi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan prioritas spesifikasi oli untuk mesin kontinu mulus vs. mesin start-stop beban kejut.</p>
  <h4>Poin bahasan</h4><ul><li>Aditif AW/EP untuk melindungi saat film terperas tipis</li><li>Tackifier ringan atau gemuk EP pada kontak terbuka lambat</li><li>Viskositas satu tingkat lebih tinggi bila efek squeeze-film diandalkan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Kriteria seleksi khusus: paket aditif kuat + margin \(\eta\) + stabilitas VI (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tandai mesin berkarakter start-stop atau beban kejut tinggi. (2) Pilih spesifikasi oli AW/EP (bukan R&amp;O murni). (3) Perketat jadwal pemeriksaan kebersihan oli dan partikel aus.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada kompresor piston atau gearbox mesin pres, oli beraditif EP/AW serta pemakaian viskositas sedikit lebih tinggi memberi bantalan pengaman ganda terhadap keruntuhan film sesaat. Latihan: jelaskan mengapa oli turbin R&amp;O tanpa aditif AW kurang cocok dipakai pada gearbox mesin pemecah batu.</p>
  <h4>Batas Cakupan</h4><p>Detail standar ISO/API pelumas ada di Buku 74 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Memperluas 7.C pada kondisi operasi berat.</p>
  <h4>Kesalahan umum</h4><p>Menurunkan biaya dengan memakai oli hidrolik/turbin biasa pada mesin berbeban kejut tinggi.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan evaluasi siklus operasi non-tunak</h3></summary>
  <p><strong>Catatan:</strong> Menyusun ceklis 3 pertanyaan untuk menilai apakah kondisi non-tunak (start-stop/kejut) mendominasi umur komponen.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memutuskan kapan analisis titik tunggal Stribeck harus diganti analisis pita siklus kerja.</p>
  <h4>Poin bahasan</h4><ul><li>Pertanyaan 1: berapa kali start-stop per hari?</li><li>Pertanyaan 2: berapa rasio beban puncak terhadap beban rata-rata?</li><li>Pertanyaan 3: apakah kecepatan geser pernah berhenti sesaat di bawah beban?</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Profil beban non-tunak: pita operasi \([H_{\min,\mathrm{siklus}}, H_{\max,\mathrm{siklus}}]\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Jawab ketiga pertanyaan dari log operasi mesin. (2) Bila salah satu ekstrem, desain sistem berdasarkan <em>ujung kiri</em> pita siklus kerja. (3) Dokumentasikan risiko untuk tim perawatan.</p>
  <h4>Contoh &amp; latihan</h4><p>Dengan mengevaluasi ujung kiri pita siklus (saat beban puncak dan suhu panas), perancang dapat mencegah kejutan kerusakan dini meskipun titik rata-rata tampak aman. Latihan: sebutkan ujung pita paling kritis pada sebuah mesin pengangkat (crane) yang mengangkat beban berat lalu berhenti di udara.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 15 dan mengantar ke pelumas padat di Bab 16 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan Bab 9 dan Bab 12 ke kondisi industri berat.</p>
  <h4>Kesalahan umum</h4><p>Melakukan satu perhitungan titik rata-rata untuk mesin yang kerjanya penuh hentakan dan jeda berhenti.</p>
  </details>

</details>

<details>
<summary><h2>Bab 16: Pelumas padat sebagai penolong rezim batas menuju Buku 79</h2></summary>
<p><strong>Catatan:</strong> Bab ini memberikan pengantar singkat mengenai kapan dan bagaimana pelumas padat (grafit, MoS₂, PTFE) menyelamatkan kontak di rezim boundary ekstrem sebelum pembahasan penuh di Buku 79.</p>

  <details>
  <summary><h3>A. Kapan pelumas cair gagal dan pelumas padat diperlukan</h3></summary>
  <p><strong>Catatan:</strong> Memetakan kondisi ekstrem—suhu sangat tinggi, vakum, kecepatan sangat lambat, atau beban sangat tinggi—yang melampaui batas oli cair.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan tiga situasi kerja di mana pelumas padat unggul dibanding minyak mineral.</p>
  <h4>Poin bahasan</h4><ul><li>Temperatur sangat tinggi (di atas batas oksidasi/penguapan oli)</li><li>Lingkungan vakum, bersih/pangan, atau berdebu lekat</li><li>Kontak berkecepatan sangat lambat dengan beban besar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Domain pelumas padat: boundary ekstrem di mana \(\eta \to 0\) atau fluida tidak dapat dipertahankan (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah suhu kerja melebihi batas oli cair atau aditif EP. (2) Periksa risiko kontaminasi debu/vakum. (3) Pertimbangkan pelumas padat (lapisan kering, pasta, atau campuran gemuk).</p>
  <h4>Contoh &amp; latihan</h4><p>Engsel pintu oven industri bersuhu \(300^\circ\text{C}\) tidak dapat memakai oli mineral biasa karena langsung menguap dan meninggalkan kerak karbon; pelapisan grafit kering tetap melumasi secara aman. Latihan: sebutkan alasan mengapa satelit di ruang vakum mengandalkan pelumas padat seperti MoS₂ dibanding oli biasa.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan formulasi, aplikasi, dan mekanisme penuh pelumas padat menjadi milik Buku 79 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menjembatani Bab 2 (boundary) menuju Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Mengira pelumas padat dapat menggantikan sirkulasi oli pada bantalan hidrodinamik berkecepatan tinggi yang butuh pendinginan.</p>
  </details>

  <details>
  <summary><h3>B. Mekanisme geser mudah pada struktur lamelar (grafit dan MoS₂)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara konseptual bagaimana bidang kristal berlapis yang mudah bergeser menurunkan koefisien gesek boundary.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan syarat lingkungan antara grafit (butuh sedikit kelembapan udara) dan MoS₂ (unggul di vakum/kering).</p>
  <h4>Poin bahasan</h4><ul><li>Struktur lembaran atom dengan ikatan dalam kuat dan ikatan antar-lapis lemah</li><li>Grafit bekerja buruk di udara sangat kering atau vakum tinggi</li><li>MoS₂ melekat kuat pada baja dan tetap licin dalam ruang hampa</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pelumas padat lamelar: grafit (C) dan molibdenum disulfida (\(\mathrm{MoS}_2\)) (Bhushan, 2013; Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kenali kondisi atmosfer operasi (lembap/udara terbuka vs. kering/vakum). (2) Pilih MoS₂ untuk lingkungan vakum atau beban ekstrem logam-logam. (3) Pilih grafit untuk udara terbuka bersuhu sangat tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila sikat karbon atau bantalan grafit dipakai di ruang vakum tinggi, gesekan dan keausannya justru melonjak karena ketiadaan molekul uap air yang membantu pergeseran lapisan grafit. Latihan: pilih di antara grafit dan MoS₂ untuk melumasi ulir pada tungku terbuka bersuhu tinggi.</p>
  <h4>Batas Cakupan</h4><p>Struktur kristalografi rinci dan jenis pelapisan PVD MoS₂ dibahas di Buku 79 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 2.A dan 16.A.</p>
  <h4>Kesalahan umum</h4><p>Menyamakan sifat grafit dan MoS₂ pada semua kondisi kelembapan dan vakum.</p>
  </details>

  <details>
  <summary><h3>C. PTFE dan polimer gesekan rendah pada beban ringan</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan PTFE (politetrafluoroetilen) sebagai pelumas padat non-lamelar untuk bushing ringan bebas oli.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan keunggulan koefisien gesek rendah dan keterbatasan beban/suhu PTFE dibanding MoS₂.</p>
  <h4>Poin bahasan</h4><ul><li>Koefisien gesek kering sangat rendah (\(\approx 0{,}04\text{–}0{,}10\) pada beban sedang)</li><li>Cocok untuk aplikasi bebas minyak (pangan, tekstil, alat medis)</li><li>Keterbatasan: mudah mengalami deformasi merayap (creep) pada beban berat dan konduktivitas panas rendah</li></ul>
  <h4>Definisi &amp; notasi</h4><p>PTFE murni maupun komposit berpengisi serat kaca/perunggu (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah aplikasi menuntut operasi kering/bersih tanpa noda oli. (2) Cek nilai \(PV\) (2.F) agar tidak melampaui batas panas/creep polimer. (3) Gunakan komposit berpengisi bila butuh kekuatan tekan lebih tinggi.</p>
  <h4>Contoh &amp; latihan</h4><p>Bushing kering berlapis PTFE sering dipakai pada mesin pengemas makanan dan engsel peralatan laboratorium agar tidak mengontaminasi produk dengan tetesan oli. Latihan: sebutkan mengapa bushing PTFE polos kurang cocok untuk bantalan utama mesin berkecepatan dan berbeban sangat tinggi.</p>
  <h4>Batas Cakupan</h4><p>Spesifikasi bushing polimer lengkap dibahas di Buku 79 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan batas \(PV\) (2.F) ke pilihan material.</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien gesek rendah PTFE berarti ia juga tahan beban setara baja keras.</p>
  </details>

  <details>
  <summary><h3>D. Sinergi pelumas padat sebagai aditif di dalam gemuk</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemakaian suspensi grafit atau MoS₂ di dalam gemuk EP sebagai cadangan darurat di rezim boundary.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami peran partikel padat dalam gemuk saat beban kejut menembus film pelumas dasar.</p>
  <h4>Poin bahasan</h4><ul><li>Gemuk membawa partikel padat ke zona kontak lalu melapisinya</li><li>Perlindungan darurat saat beban impulsif memeras habis minyak dasar</li><li>Perhatian: partikel padat <strong>tidak cocok</strong> untuk filter halus dan bantalan gelinding berkecepatan sangat tinggi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gemuk berpadatan (solid-fortified grease), tipikal \(1\%\text{–}5\%\) \(\mathrm{MoS}_2\) atau grafit (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi kontak lambat-berat (pin ekskavator, sendi CV, ulir beban besar). (2) Gunakan gemuk EP + MoS₂ untuk mencegah galling saat benturan. (3) Hindari pemakaian gemuk berpartikel padat pada bantalan bola putaran tinggi presisi.</p>
  <h4>Contoh &amp; latihan</h4><p>Pin bucket ekskavator yang menerima hentakan tanah dan lumpur pada kecepatan ayun lambat sangat terbantu oleh gemuk dengan tambahan \(3\%\) MoS₂ agar tetap terhindar dari pengelasan mikro. Latihan: jelaskan mengapa gemuk berpartikel padat tidak dianjurkan untuk sistem sirkulasi oli berfilter \(5\ \mu\text{m}\).</p>
  <h4>Batas Cakupan</h4><p>Komposisi pengental gemuk dibahas di Buku 74 dan 79 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 9.A dan 15.D ke Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Menambahkan bubuk grafit/MoS₂ bebas ke dalam oli sirkulasi mesin modern yang memiliki filter halus.</p>
  </details>

  <details>
  <summary><h3>E. Batas cakupan menuju Buku 79 (Pelumas Padat)</h3></summary>
  <p><strong>Catatan:</strong> Merangkum posisi pengantar pelumas padat sebagai penolong batas kiri kurva Stribeck dan menyerahkan detailnya ke Buku 79.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mengetahui batas materi Buku 73 dan topik apa yang akan dilanjutkan di Buku 79.</p>
  <h4>Poin bahasan</h4><ul><li>Di Buku 73: peran konseptual pelumas padat menyelamatkan rezim boundary</li><li>Di Buku 79: kimia, metode aplikasi pelapisan, uji umur pakai, dan tabel \(PV\) lengkap</li><li>Peralihan mulus kembali ke pengamatan tanda lapangan di Bab 17</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Batas cakupan antara Buku 73 (Rezim) dan Buku 79 (Pelumas Padat) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gunakan pelumas padat hanya bila rezim boundary ekstrem tak terhindarkan. (2) Rujuk Buku 79 untuk rincian pemilihan ketebalan lapisan dan substrat. (3) Pantau keausan kering secara berkala.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah memahami opsi pelumas padat sebagai penyelamat sisi kiri kurva Stribeck, Bab 17 beralih ke cara mendeteksi gejala mesin yang terjebak terlalu lama di rezim boundary. Latihan: sebutkan dua tanda kondisi yang menjadi alasan untuk beralih dari Buku 73 ke Buku 79.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 16 sesuai batas cakupan rumpun (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menautkan Buku 73 ke Buku 79.</p>
  <h4>Kesalahan umum</h4><p>Menerapkan pelumas padat sebagai solusi utama padahal masalah sebenarnya mudah diatasi dengan menaikkan viskositas oli.</p>
  </details>

</details>

<details>
<summary><h2>Bab 17: Tanda lapangan mesin yang bekerja terlalu lama pada rezim batas</h2></summary>
<p><strong>Catatan:</strong> Bab ini menerjemahkan teori kurva Stribeck menjadi indikator praktis—suhu, suara, bau, getaran, perubahan warna komponen, dan tren daya—untuk mendeteksi kegagalan boundary lebih dini.</p>

  <details>
  <summary><h3>A. Indikator suhu berlebih dan kenaikan beban arus motor</h3></summary>
  <p><strong>Catatan:</strong> Menghubungkan lonjakan koefisien gesek boundary terhadap naiknya arus listrik motor penggerak dan temperatur rumah bantalan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menggunakan pembacaan ampere motor dan termometer inframerah sebagai detektor awal pergeseran ke kiri kurva Stribeck.</p>
  <h4>Poin bahasan</h4><ul><li>Naiknya \(\mu\) menaikkan torsi tahanan \(\implies\) arus motor (A) ikut merambat naik</li><li>Kenaikan suhu lokal di atas tren dasar normal (\(> 10^\circ\text{C}\)–\(15^\circ\text{C}\))</li><li>Pentingnya membandingkan terhadap baseline mesin yang sama</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Hubungan daya listrik-gesek: \(\Delta P_{\mathrm{motor}} \approx \Delta P_f = (\mu_b - \mu_h) W v\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Catat suhu rumah bantalan dan arus motor saat operasi normal (baseline). (2) Pantau kenaikan mendadak atau tren merangkak naik pada beban sama. (3) Segera periksa pasokan oli dan kondisi viskositas sebelum terjadi macet.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila pompa industri yang biasanya menarik \(20\text{ A}\) pada \(62^\circ\text{C}\) tiba-tiba menarik \(24\text{ A}\) pada suhu bantalan \(85^\circ\text{C}\) tanpa perubahan aliran, salah satu bantalannya sangat mungkin sudah jatuh ke rezim mixed/boundary. Latihan: mengapa perbandingan terhadap baseline sendiri lebih andal daripada sekadar melihat satu angka suhu absolut?</p>
  <h4>Batas Cakupan</h4><p>Standar evaluasi getaran dan analisis tren daya lanjutan dibahas di Buku 33 dan 81 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Prasyarat: 5.A dan 8.A.</p>
  <h4>Kesalahan umum</h4><p>Menaikkan setelan proteksi overload motor agar tidak mudah trip saat bantalan mulai mengalami gesekan berat.</p>
  </details>

  <details>
  <summary><h3>B. Indikator suara, decitan stick-slip, dan bau oli terbakar</h3></summary>
  <p><strong>Catatan:</strong> Mengenali petunjuk indrawi lapangan berupa bunyi berdecit, geraman kasar, dan bau gosong akibat panas kilat boundary.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengaitkan perubahan suara dan bau oli dengan mekanisme gesekan kontak padat atau degradasi panas.</p>
  <h4>Poin bahasan</h4><ul><li>Suara decit/melengking bernada tinggi pada kecepatan rendah (indikasi stick-slip)</li><li>Bau tajam oli teroksidasi akibat suhu kontak melebihi titik tahan oli</li><li>Perubahan warna oli menjadi gelap keruh dan timbulnya lumpur</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Tanda akustik dan olfaktori kegagalan pelumasan batas (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Dengarkan perubahan bunyi mesin terutama saat fase start-up atau beban puncak. (2) Periksa warna dan bau sampel oli dari gelas duga (sight glass). (3) Jangan abaikan decitan kecil yang muncul berulang pada titik yang sama.</p>
  <h4>Contoh &amp; latihan</h4><p>Roda gigi terbuka atau rantai yang mengering segera mengeluarkan bunyi berderit logam dan bau tajam akibat panas lokal sebelum terlihat keausan makro yang jelas. Latihan: jelaskan keterkaitan antara warna oli yang menghitam cepat dengan keberadaan titik panas boundary.</p>
  <h4>Batas Cakupan</h4><p>Pengujian laboratorium bilangan asam (TAN) dan oksidasi dibahas di Buku 78 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 3.D dan 8.A ke inspeksi lapangan.</p>
  <h4>Kesalahan umum</h4><p>Menyelesaikan bunyi decit dengan menambah dosis gemuk acak di luar penyebab panas.</p>
  </details>

  <details>
  <summary><h3>C. Indikator visual permukaan: polishing, scoring, dan temper color</h3></summary>
  <p><strong>Catatan:</strong> Mengulas cara membaca ‘rekam jejak’ rezim pelumasan langsung dari permukaan logam saat inspeksi buka tutup.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat membedakan tampilan normal (running-in halus) dari tanda bahaya (goresan kasar, perubahan warna biru/jerami).</p>
  <h4>Poin bahasan</h4><ul><li>Temper color (jerami–ungu–biru): bukti panas permukaan ekstrem (\(> 200^\circ\text{C}\))</li><li>Scoring/scuffing searah luncur: bukti putusnya film dan las dingin</li><li>Permukaan mengkilap berlebihan (polishing) pada roda gigi lambat</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Skala kualitatif inspeksi visual kerusakan boundary (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan permukaan komponen dari sisa oli saat pemeriksaan. (2) Gunakan senter miring untuk menonjolkan guratan searah gerak. (3) Foto dan dokumentasikan lokasi (ujung gigi, tepi bantalan) untuk menelusuri akar penyebab.</p>
  <h4>Contoh &amp; latihan</h4><p>Ditemukannya warna kebiruan pada ujung gigi roda gigi baja merupakan bukti kuat bahwa suhu kilat lokal sempat menembus \(280^\circ\text{C}\)–\(300^\circ\text{C}\) saat beban puncak — jelas menandakan kegagalan film. Latihan: sebutkan perbedaan antara goresan sejajar arah geser (scuffing) dan lubang cekung lelah (pitting).</p>
  <h4>Batas Cakupan</h4><p>Katalog foto kegagalan tribologi penuh berada di Buku 77 dan Buku 81 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Memperdalam 5.C.</p>
  <h4>Kesalahan umum</h4><p>Membersihkan bekas scuffing dengan kikir atau ampelas tanpa menyelidiki mengapa film oli runtuh.</p>
  </details>

  <details>
  <summary><h3>D. Indikator serpihan logam pada saringan dan sumbat magnet</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan pemanfaatan sumbat pembuangan magnetik (magnetic drain plug) dan potongan filter sebagai detektor keausan boundary aktif.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan serbuk hitam halus (aus normal ringan) dari serpihan logam kasar berkilau (scuffing/spalling aktif).</p>
  <h4>Poin bahasan</h4><ul><li>Serpihan halus seperti lumpur tipis vs. kepingan logam terasa kasar di jari</li><li>Partikel kuningan/perunggu mengkilap (indikasi aus bushing/sinkronizer)</li><li>Kenaikan mendadak volume serpihan di sumbat magnet antar-jadwal servis</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pemeriksaan filter/sumbat magnet sebagai indikator cepat laju aus (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Saat mengganti oli, potong dan buka lipatan kertas filter di bawah cahaya terang. (2) Usap sumbat magnet untuk menilai tekstur dan jumlah serpihan. (3) Jika muncul kepingan kasar, segera jadwalkan inspeksi dalam dan analisis oli.</p>
  <h4>Contoh &amp; latihan</h4><p>Munculnya serpihan berkilau berwarna keemasan pada filter sistem oli gearbox menandakan bushing perunggu atau roda gigi cacing sedang mengalami keausan boundary/korosi yang harus segera dihentikan sebelum merambat. Latihan: apa tindakan pertama Anda bila ditemukan serpihan baja berkilau berukuran milimeter pada sumbat magnet?</p>
  <h4>Batas Cakupan</h4><p>Analisis spektrometri logam terlarut (ppm) dibahas di Buku 78 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 8.D ke inspeksi praktis harian.</p>
  <h4>Kesalahan umum</h4><p>Membuang filter oli bekas begitu saja tanpa pernah memeriksa isinya saat terjadi gangguan mesin.</p>
  </details>

  <details>
  <summary><h3>E. Alur respons cepat lapangan saat gejala boundary muncul</h3></summary>
  <p><strong>Catatan:</strong> Menyusun urutan tindakan aman empat langkah ketika tanda lapangan mesin terjebak di rezim boundary terdeteksi.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menentukan prioritas tindakan: turunkan beban/suhu, cek level &amp; kondisi oli, inspeksi mekanis, dan koreksi pelumas.</p>
  <h4>Poin bahasan</h4><ul><li>Langkah 1: Turunkan beban atau hentikan mesin jika suhu mendekati batas bahaya</li><li>Langkah 2: Verifikasi level, tekanan, suhu pendingin, dan kebersihan oli</li><li>Langkah 3: Inspeksi alignment, clearance, dan tanda aus visual</li><li>Langkah 4: Koreksi viskositas/aditif dan catat di log pemeliharaan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Protokol respons lapangan 4-langkah (Aman \(\to\) Suplai \(\to\) Mekanis \(\to\) Pelumas) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Lindungi mesin dari seizure dengan mengurangi beban segera. (2) Cek apakah akar masalah sederhana (level rendah, filter buntu, pendingin kotor). (3) Baru pertimbangkan penggantian spesifikasi oli atau pelapisan permukaan bila sistem mekanis normal.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila bantalan memanas karena pipa pendingin oli tersumbat kerak, menaikkan viskositas oli tanpa membersihkan pendingin hanya menunda masalah. Latihan: susun urutan pemeriksaan lapangan untuk gearbox yang baru selesai diganti oli namun langsung lebih panas dari biasanya.</p>
  <h4>Batas Cakupan</h4><p>Prosedur lengkap diagnosis lapangan dirinci di Buku 81 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menutup Bab 17 sebelum masuk ke aplikasi rantai dan sendi engsel Bab 18–19.</p>
  <h4>Kesalahan umum</h4><p>Langsung menambahkan aditif aftermarket ke dalam oli panas yang mungkin sudah terkontaminasi serpihan logam.</p>
  </details>

</details>

<details>
<summary><h2>Bab 18: Memetakan rezim pelumasan rantai sepeda dan rantai konveyor</h2></summary>
<p><strong>Catatan:</strong> Bab ini membandingkan posisi rantai sepeda (ringan, cepat, terbuka) dan rantai konveyor industri (lambat, berat, panas/berdebu) pada satu kurva Stribeck konseptual.</p>

  <details>
  <summary><h3>A. Titik kontak kritis di dalam sambungan pin-bushing rantai</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan mengapa pelumasan rantai harus menembus ke antara pin dan bushing, bukan sekadar membasahi pelat luar.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengidentifikasi area kerja utama gesekan rantai saat melilit masuk dan keluar sproket.</p>
  <h4>Poin bahasan</h4><ul><li>Gerak ayun kecil sudut pin terhadap bushing saat memasuki/meninggalkan gigi sproket</li><li>Kecepatan geser relatif sangat rendah meskipun rantai bergerak cepat</li><li>Beban tarik rantai terkonsentrasi pada bidang kecil pin-bushing</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Gesekan utama rantai terjadi di pasangan pin–bushing dengan gerak osilasi sudut terbatas (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Kenali bahwa pelumasan permukaan luar hanya berfungsi mencegah karat. (2) Pastikan pelumas cair cukup encer untuk meresap masuk (kapilaritas) ke celah pin–bushing. (3) Ukur pemanjangan rantai (chain elongation) sebagai indikator aus di zona tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Rantai yang diolesi gemuk kental hanya di sisi luarnya tetap akan cepat aus dan memanjang karena gemuk tidak mampu mengalir ke bagian dalam pin–bushing tempat gesekan sebenarnya terjadi. Latihan: sebutkan mengapa keausan pin–bushing menyebabkan jarak antar-mata rantai bertambah panjang.</p>
  <h4>Batas Cakupan</h4><p>Desain dimensi dan kekuatan tarik rantai mengacu pada rumpun Elemen Mesin (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 2.E dan 9.A ke aplikasi nyata sehari-hari.</p>
  <h4>Kesalahan umum</h4><p>Menyemprotkan pelumas dalam jumlah banyak pada sisi luar pelat rantai tanpa memberi waktu meresap atau mengelap sisanya.</p>
  </details>

  <details>
  <summary><h3>B. Posisi rantai sepeda pada kurva Stribeck</h3></summary>
  <p><strong>Catatan:</strong> Menganalisis kondisi beban sedang, kecepatan ayun rendah, dan paparan debu/air pada rantai sepeda.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa rantai sepeda berada di zona boundary–mixed dan membutuhkan kompromi retensi vs. kebersihan.</p>
  <h4>Poin bahasan</h4><ul><li>Kecepatan geser pin rendah \(\implies H\) kecil (boundary menuju mixed)</li><li>Pelumas terlalu lengket menangkap debu pasir \(\to\) pasta abrasif</li><li>Opsi pelumas kering (wax/PTFE) vs. pelumas basah (wet lube)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai sepeda: rezim boundary/mixed ringan dengan risiko dominan abrasi debu (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Bersihkan kotoran dan pasir lama sebelum melumasi ulang. (2) Pilih pelumas kering (wax) untuk kondisi berdebu atau pelumas basah untuk hujan. (3) Lap kelebihan pelumas di sisi luar agar tidak menarik debu.</p>
  <h4>Contoh &amp; latihan</h4><p>Menambah oli mesin kental pada rantai sepeda di jalan berdebu awalnya terasa licin, tetapi dalam puluhan kilometer debu jalanan menempel membentuk pasta pengamplas yang mempercepat aus pin–bushing! Latihan: jelaskan mengapa wax rantai sering menghasilkan efisiensi lebih baik dalam kondisi kering berdebu.</p>
  <h4>Batas Cakupan</h4><p>Pengujian efisiensi watt rantai sepeda secara presisi berada di luar cakupan (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Membandingkan 18.A dengan kasus industri di 18.C.</p>
  <h4>Kesalahan umum</h4><p>Menambah lapisan oli baru di atas rantai sepeda yang sudah penuh pasir dan lumpur.</p>
  </details>

  <details>
  <summary><h3>C. Posisi rantai konveyor industri berbeban berat</h3></summary>
  <p><strong>Catatan:</strong> Membandingkan rantai konveyor pabrik (lambat, beban tonase, suhu oven atau lembap) terhadap rantai sepeda pada kurva Stribeck.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menjelaskan mengapa rantai konveyor terdorong jauh lebih ke kiri (boundary murni) dan menuntut aditif EP atau pelumas padat.</p>
  <h4>Poin bahasan</h4><ul><li>Beban tarik jauh lebih tinggi (\(P\) besar) dan kecepatan sangat rendah (\(N\) kecil)</li><li>Pada konveyor oven, suhu tinggi menguapkan oli mineral biasa</li><li>Kebutuhan oli rantai suhu tinggi sintetik (ester/PAG) atau suspensi grafit/MoS₂</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rantai konveyor: \(P\) tinggi, \(N\) rendah, \(T\) tinggi \(\implies H_{\mathrm{konveyor}} \ll H_{\mathrm{sepeda}}\) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Tentukan apakah suhu konveyor di bawah atau di atas batas oli mineral (\(\approx 120^\circ\text{C}\)). (2) Gunakan pelumas khusus rantai beraditif EP/anti-wear dengan penetrasi baik. (3) Untuk suhu ekstrem oven, pertimbangkan pelumas padat atau sintetik rendah residu karbon.</p>
  <h4>Contoh &amp; latihan</h4><p>Rantai konveyor di jalur pengeringan cat bersuhu \(220^\circ\text{C}\) akan segera mengunci bila diberi oli mineral biasa karena oli berubah menjadi kerak karbon keras; penggunaan oli ester khusus atau dispersi grafit menjaga sambungan pin tetap bergerak bebas. Latihan: sebutkan dua bahaya utama apabila rantai konveyor macet pada beberapa sambungan saja.</p>
  <h4>Batas Cakupan</h4><p>Rincian desain sistem pelumasan otomatis konveyor berada di luar cakupan (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 14.A dan 16.A–16.B.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan oli rantai sepeda biasa pada rantai konveyor industri suhu tinggi.</p>
  </details>

  <details>
  <summary><h3>D. Perbandingan satu kurva Stribeck: sepeda vs. konveyor</h3></summary>
  <p><strong>Catatan:</strong> Menyandingkan kedua aplikasi dalam satu peta Stribeck relatif untuk menunjukkan peran rasio \(\eta N / P\).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan pergeseran relatif kedua pita kerja rantai beserta konsekuensi pilihan pelumasnya.</p>
  <h4>Poin bahasan</h4><ul><li>Keduanya berada di sisi kiri kurva Stribeck (bukan hidrodinamik penuh)</li><li>Konveyor berada lebih jauh ke kiri karena \(P\) besar dan \(N\) kecil</li><li>Perbedaan prioritas: sepeda (anti-debu &amp; ringan) vs. konveyor (EP &amp; tahan panas)</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Posisi relatif: \(H_{\mathrm{konveyor}} &lt; H_{\mathrm{sepeda}} &lt; H_{\mathrm{trans}}\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Gambarkan zona kiri kurva Stribeck. (2) Tempatkan rantai konveyor dekat batas paling kiri dan rantai sepeda sedikit lebih ke kanan. (3) Pasangkan strategi pelumas sesuai risiko utama masing-masing.</p>
  <h4>Contoh &amp; latihan</h4><p>Meskipun sama-sama bernama ‘rantai’ dan bergerak di luar film penuh, solusi pelumasannya sangat berbeda karena jenis kontaminasi dan suhu operasinya berlawanan. Latihan: tempatkan rantai cam mesin mobil yang terendam oli sirkulasi pada kurva Stribeck yang sama dan bandingkan posisinya terhadap rantai sepeda.</p>
  <h4>Batas Cakupan</h4><p>Menutup perbandingan singkat dua jenis rantai (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Memperkuat pemahaman perbandingan lintas mesin seperti 13.B.</p>
  <h4>Kesalahan umum</h4><p>Mengasumsikan bahwa pelumas terbaik untuk rantai industri otomatis optimal juga bagi rantai sepeda.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan jadwal inspeksi keausan rantai boundary</h3></summary>
  <p><strong>Catatan:</strong> Menyusun panduan praktis pemantauan pemanjangan dan kebersihan rantai sebagai indikator kesehatan pelumasan.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat menggunakan alat ukur panjang rantai (chain checker) untuk mengevaluasi efektivitas pelumasan.</p>
  <h4>Poin bahasan</h4><ul><li>Pengukuran batas pemanjangan (misal \(0{,}5\%\text{–}0{,}75\%\) sepeda, \(2\%\text{–}3\%\) konveyor)</li><li>Pencegahan keausan gigi sproket akibat rantai yang sudah melar</li><li>Frekuensi pelumasan ulang mengikuti lingkungan debu/air/panas</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Persentase pemanjangan rantai: \(\%\Delta L = \frac{L_{\mathrm{ukur}} - L_{\mathrm{nom}}}{L_{\mathrm{nom}}} \times 100\%\) (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Ukur jarak antara beberapa mata rantai dalam kondisi tegang ringan. (2) Hitung persen pemanjangan dibanding pitch nominal. (3) Ganti rantai sebelum merusak profil gigi sproket dan tinjau ulang metode pelumasan bila aus terlalu cepat.</p>
  <h4>Contoh &amp; latihan</h4><p>Bila rantai sepeda baru sudah melar \(0{,}75\%\) dalam waktu setengah umur normalnya, penyebab tersering adalah interval pembersihan yang terlalu jarang sehingga debu abrasif mempercepat keausan boundary. Latihan: hitung persen pemanjangan jika 10 pitch nominal sepanjang \(127\text{ mm}\) terukur menjadi \(128{,}9\text{ mm}\).</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 18 dan mengantar ke kontak bolak-balik lambat di Bab 19 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan teori Stribeck ke pemeliharaan preventif.</p>
  <h4>Kesalahan umum</h4><p>Menunggu rantai putus atau gigi sproket runcing sebelum mengganti rantai yang sudah melar.</p>
  </details>

</details>

<details>
<summary><h2>Bab 19: Rezim pelumasan pada sendi engsel dan kontak bolak-balik lambat</h2></summary>
<p><strong>Catatan:</strong> Bab ini membahas mengapa gerak berayun bolak-balik (oscillating) dan lambat seperti engsel, pin lengan ekskavator, dan bushing suspensi selalu sulit membangun film hidrodinamik.</p>

  <details>
  <summary><h3>A. Mengapa gerak bolak-balik merusak kontinuitas baji oli</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan secara fisis bahwa setiap pembalikan arah gerak memaksa kecepatan \(U\) melewati nol sehingga baji oli runtuh berulang kali.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan perbedaan mendasar antara poros berputar searah dan pin berayun bolak-balik.</p>
  <h4>Poin bahasan</h4><ul><li>Pada tiap ujung ayunan: \(U = 0 \implies H = 0\)</li><li>Jika sudut ayun kecil, oli tidak sempat tertarik melingkari seluruh keliling pin</li><li>Akumulasi panas dan aus terfokus pada satu busur beban sempit</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Profil kecepatan osilasi: \(U(t) = U_{\max}\sin(\omega_0 t)\) yang melewati nol dua kali tiap siklus (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Identifikasi apakah sambungan berputar penuh searah atau berayun sudut terbatas. (2) Bila berayun, tandai bahwa film hidrodinamik penuh hampir tak pernah terbentuk. (3) Fokuskan desain pada aditif EP, gemuk tahan peras, atau bushing kering.</p>
  <h4>Contoh &amp; latihan</h4><p>Pin lengan ekskavator yang hanya berayun \(\pm 30^\circ\) di bawah beban tanah berat tidak pernah mendapatkan putaran penuh untuk membentuk baji oli; seluruh beban terus menekan satu sisi bushing yang sama. Latihan: jelaskan mengapa keausan pada bushing engsel berbentuk lonjong (tidak seragam melingkar).</p>
  <h4>Batas Cakupan</h4><p>Detail desain bushing tekan-pas mengacu pada rumpun Elemen Mesin (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 2.E dan 18.A.</p>
  <h4>Kesalahan umum</h4><p>Memakai rumus bantalan jurnal hidrodinamik kontinu untuk memperkirakan umur pakai pin yang hanya berayun.</p>
  </details>

  <details>
  <summary><h3>B. Fenomena fretting wear pada ayunan mikroskopik</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan secara ringkas bahaya keausan fretting ketika amplitudo ayunan sangat kecil (mikrometer).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu mengenali gejala khas debu oksida cokelat kemerahan (pada baja) dari sambungan yang bergetar mikro.</p>
  <h4>Poin bahasan</h4><ul><li>Amplitudo sangat kecil memerangkap serpihan oksida di dalam zona kontak</li><li>Pelumas tidak mudah masuk ulang ke tengah area kontak</li><li>Tampilan bubuk cokelat kemerahan (cocoa powder) di sekitar engsel/sambungan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Fretting: kerusakan boundary beramplitudo sangat kecil (\(\sim \mu\text{m}\)) yang dipercepat oksidasi (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa getaran kecil berulang pada sendi atau sambungan tekan yang seharusnya diam. (2) Amati munculnya noda karat cokelat kering di celah sambungan. (3) Mitigasi dengan pelumas viskositas rendah yang mampu meresap, pasta pelumas padat, atau penguncian kontak agar tak bergeser.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan roda kendaraan yang diangkut berminggu-minggu di atas kapal atau truk tanpa berputar sering mengalami <em>false brinelling</em> (sejenis fretting) akibat getaran mesin pengangkut yang membuat bola berayun mikro di satu titik. Latihan: sebutkan perbedaan antara karat lembap biasa dan noda oksida hasil fretting wear.</p>
  <h4>Batas Cakupan</h4><p>Pembahasan metalurgi fretting corrosion penuh menjadi cakupan Buku 77 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Memperkaya pengamatan tanda lapangan Bab 17.</p>
  <h4>Kesalahan umum</h4><p>Mengira gemuk kental biasa dapat otomatis mengalir masuk ke celah getaran fretting yang sangat rapat.</p>
  </details>

  <details>
  <summary><h3>C. Desain alur gemuk (grease grooves) pada bushing lambat</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan peran alur penyalur gemuk agar pelumas dapat masuk ke zona beban pada gerak ayun lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu membedakan lokasi alur gemuk yang tepat (di luar zona beban puncak) agar tidak merusak area tumpu.</p>
  <h4>Poin bahasan</h4><ul><li>Alur harus mendistribusikan gemuk ke tepi zona beban</li><li>Hindari memotong alur tepat di titik tekanan tertinggi bila masih diharapkan sedikit efek film</li><li>Fungsi pembersihan: gemuk baru yang dipompa mendorong kotoran/serpihan keluar</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Prinsip purging gemuk: pelumasan ulang berkala membuang kontaminan dan mengisi ulang aditif EP (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Pastikan terdapat nipple gemuk (grease fitting) dan jalur alur menuju zona geser. (2) Pompa gemuk secara teratur pada kondisi tanpa beban bila memungkinkan agar gemuk menyebar merata. (3) Bersihkan bibir seal dari kotoran sebelum menempelkan nozzle pompa.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada alat berat, operator memompa gemuk EP setiap awal shift sampai gemuk bersih tampak sedikit keluar di bibir seal, memastikan pasir abrasif dan air terdesak keluar dari area boundary pin–bushing. Latihan: mengapa mengisi gemuk tanpa membersihkan nipple terlebih dulu justru mempercepat aus bushing?</p>
  <h4>Batas Cakupan</h4><p>Desain detail pola alur oli bantalan hidrodinamik dibahas di Buku 06 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan 16.D ke praktik perawatan lapangan.</p>
  <h4>Kesalahan umum</h4><p>Membuat alur oli terlalu banyak dan lebar di zona beban utama sehingga luas tumpu menyusut drastis.</p>
  </details>

  <details>
  <summary><h3>D. Opsi bushing berpelumas mandiri (self-lubricating)</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan kapan penggunaan bushing perunggu berpori (oilite) atau komposit PTFE lebih baik dari gemuk manual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat memilih antara bushing gemuk manual vs. bushing berpelumas mandiri untuk sendi yang sulit dijangkau.</p>
  <h4>Poin bahasan</h4><ul><li>Bushing sintered bronze mengandung pori berisi oli yang keluar saat hangat</li><li>Bushing komposit berlapis PTFE/grafit untuk gerak lambat bebas perawatan</li><li>Cocok untuk engsel tersembunyi di dalam peralatan rumah tangga atau otomotif</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Alternatif batas \(H \to 0\): bushing berpori (impregnated) atau komposit polimer-logam (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah titik engsel mudah dijangkau teknisi untuk pelumasan berkala. (2) Jika tersembunyi dan bebannya sedang, gunakan bushing berpelumas mandiri. (3) Cek batas nilai \(PV\) (2.F) agar tidak terjadi overheating.</p>
  <h4>Contoh &amp; latihan</h4><p>Banyak engsel pintu mobil dan motor wiper modern memakai bushing komposit berpelumas mandiri sehingga tidak memerlukan pelumasan ulang selama umur kendaraan. Latihan: sebutkan satu keunggulan dan satu keterbatasan bushing sintered bronze dibanding pin baja bergemuk.</p>
  <h4>Batas Cakupan</h4><p>Detail pemilihan material self-lubricating berada di Buku 79 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Menautkan 16.C dan 19.A ke pilihan desain praktis.</p>
  <h4>Kesalahan umum</h4><p>Mengisi ulang bushing berpori dengan gemuk kental yang justru menyumbat pori-pori oli kapilernya.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan strategi pelumasan untuk kontak bolak-balik</h3></summary>
  <p><strong>Catatan:</strong> Memadatkan panduan pemilihan pelumas dan inspeksi untuk seluruh jenis sendi engsel dan kontak ayun lambat.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum keputusan pelumasan sendi ayun berdasarkan beban, aksesibilitas, dan risiko kontaminasi.</p>
  <h4>Poin bahasan</h4><ul><li>Tiga pilar: gemuk EP/MoS₂, akses purging rutin, atau bushing self-lubricating</li><li>Pemantauan celah (play) pin dan kemunculan serbuk fretting</li><li>Kesiapan menuju bab penutup batas kurva Stribeck Bab 20</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta keputusan sendi engsel: beban berat + akses mudah \(\to\) gemuk EP/MoS₂; beban sedang + sulit dijangkau \(\to\) self-lubricating (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Evaluasi amplitudo ayun dan besar beban kontak. (2) Pilih strategi retensi pelumas (gemuk EP atau bushing mandiri). (3) Tetapkan interval inspeksi kelonggaran dan pembersihan.</p>
  <h4>Contoh &amp; latihan</h4><p>Strategi sederhana ini mencegah hampir seluruh kegagalan dini pada sambungan pin, engsel industri, dan mekanisme linkage. Latihan: tentukan pilihan pelumasan terbaik untuk engsel pintu gerbang berat di luar ruang yang terkena hujan.</p>
  <h4>Batas Cakupan</h4><p>Menutup Bab 19 dan mengantar ke bab penutup batas kurva Stribeck di Bab 20 (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Sintesis akhir kelompok aplikasi elemen khusus.</p>
  <h4>Kesalahan umum</h4><p>Menggunakan oli cair encer pada engsel vertikal terbuka yang langsung mengalir habis akibat gravitasi.</p>
  </details>

</details>

<details>
<summary><h2>Bab 20: Batas kurva Stribeck konseptual untuk kontak titik bertekanan sangat tinggi</h2></summary>
<p><strong>Catatan:</strong> Bab penutup ini mengulas keterbatasan model kurva Stribeck klasik (\(\mu\) vs. \(\eta N/P\)) ketika diterapkan pada kontak titik/garis bertekanan GPa (EHL), fluida non-Newtonian, serta ringkasan seluruh Buku 73.</p>

  <details>
  <summary><h3>A. Mengapa bilangan Hersey klasik tidak cukup untuk kontak titik EHL</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa tekanan lokal Hertz (GPa) dan perubahan viskositas terhadap tekanan membuat rumus \(\eta N / P\) terlalu sederhana bagi bola dan rol.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menyebutkan dua variabel fisik penting yang hilang dari bilangan Hersey klasik pada kontak titik EHL.</p>
  <h4>Poin bahasan</h4><ul><li>Piezoviscosity: viskositas melonjak ribuan kali lipat pada tekanan GPa</li><li>Deformasi elastis logam: area kontak berubah seiring beban</li><li>Perbandingan rasio slide-to-roll (SRR) yang memengaruhi koefisien gesek EHL</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Pada EHL, gesekan bergantung tidak hanya pada \(H\), tetapi juga pada koefisien tekanan-viskositas \(\alpha_p\), modulus elastisitas \(E'\), dan SRR (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Periksa apakah kontak berupa konformal (bantalan jurnal) atau non-konformal titik/garis (bantalan bola, roda gigi). (2) Pada kontak non-konformal bertekanan GPa, gunakan Stribeck hanya sebagai <em>peta kualitatif</em>. (3) Beralih ke teori EHL lengkap di Buku 76 untuk hitungan eksak.</p>
  <h4>Contoh &amp; latihan</h4><p>Dua jenis oli dengan viskositas atmosfer sama (\(0{,}04\text{ Pa}\cdot\text{s}\)) dapat menghasilkan ketebalan film dan gesekan berbeda pada bantalan bola karena perbedaan koefisien tekanan-viskositas (\(\alpha_p\)) antara oli naftenik dan parafinik/sintetik! Latihan: sebutkan mengapa deformasi elastis mengubah perilaku kurva terhadap beban dibanding bantalan kaku.</p>
  <h4>Batas Cakupan</h4><p>Persamaan EHL penuh dan parameter tak berdimensi \((U^<em>, G^</em>, W^*)\) berada di Buku 76 (Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Keterkaitan</h4><p>Melengkapi 4.C dan menegaskan batas teori Buku 73.</p>
  <h4>Kesalahan umum</h4><p>Menghitung bilangan Hersey bantalan bola menggunakan rumus \(P = W/(LD)\) lalu membandingkannya langsung dengan grafik bantalan jurnal.</p>
  </details>

  <details>
  <summary><h3>B. Efek shear-thinning dan pemanasan geser pada tekanan tinggi</h3></summary>
  <p><strong>Catatan:</strong> Menjelaskan bahwa pada laju geser sangat tinggi di film tipis EHL, oli berperilaku non-Newtonian sehingga lereng kanan kurva tidak selalu naik linier.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu menjelaskan mengapa koefisien gesek EHL dapat mendatar atau bahkan sedikit menurun pada kecepatan sangat tinggi.</p>
  <h4>Poin bahasan</h4><ul><li>Shear-thinning (penurunan viskositas akibat laju geser ekstrem)</li><li>Thermal softening (panas geser lokal menurunkan viskositas di dalam celah sempit)</li><li>Batas traksi (limiting shear stress) pada fluida EHL bertekanan GPa</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Deviasi lereng kanan Stribeck pada EHL: \(\mu\) bisa mendatar atau turun karena <em>thermal &amp; shear-thinning</em> (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Amati apakah laju geser \(U/h\) melampaui \(10^6\text{ s}^{-1}\) (umum pada EHL cepat). (2) Sadari bahwa asumsi viskositas Newton konstan (4.B) mulai menyimpang. (3) Jangan menyamakan mendatarnya \(\mu\) di kecepatan ekstrem dengan masuk ke rezim boundary.</p>
  <h4>Contoh &amp; latihan</h4><p>Pada bantalan bola turbin jet berkecepatan ekstrem, panas geser lokal dan shear-thinning membuat kurva Stribeck di sisi kanan melengkung datar (plateau termal), bahkan saat film penuh masih tebal! Latihan: jelaskan perbedaan fisik antara <em>plateau kiri</em> (boundary) dan <em>pelandaian kanan</em> (efek termal/shear-thinning) pada kurva Stribeck.</p>
  <h4>Batas Cakupan</h4><p>Reologi fluida non-Newtonian (Eyring/Carreau) dibahas di literatur lanjutan dan Buku 76 (Stachowiak &amp; Batchelor, 2014).</p>
  <h4>Keterkaitan</h4><p>Melengkapi pemahaman 4.B di ujung kanan ekstrem kurva.</p>
  <h4>Kesalahan umum</h4><p>Mengira koefisien gesek yang berhenti naik di kecepatan sangat tinggi berarti bantalan sudah rusak.</p>
  </details>

  <details>
  <summary><h3>C. Pengaruh rasio gelinding-geser (slide-to-roll ratio, SRR)</h3></summary>
  <p><strong>Catatan:</strong> Memperkenalkan konsep SRR untuk membedakan gesekan bantalan bola (dominan gelinding) dari roda gigi/cam (campuran gelinding-geser).</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca memahami mengapa kontak gelinding murni memiliki gesekan jauh lebih rendah daripada kontak geser pada bilangan Hersey serupa.</p>
  <h4>Poin bahasan</h4><ul><li>Definisi \(\mathrm{SRR} = \frac{|U_1 - U_2|}{(U_1 + U_2)/2}\)</li><li>Gelinding murni (\(\mathrm{SRR} = 0\)) vs. geser murni (\(\mathrm{SRR} = 2\))</li><li>Kurva gesek EHL berubah tinggi secara signifikan bila SRR dinaikkan</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Rasio geser-terhadap-gelinding: \(\mathrm{SRR} = \frac{2|U_1 - U_2|}{U_1 + U_2}\) (Hutchings &amp; Shipway, 2017).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Hitung kecepatan permukaan benda 1 (\(U_1\)) dan benda 2 (\(U_2\)) di titik kontak. (2) Evaluasi nilai SRR di antara \(0\) dan \(2\). (3) Sadari bahwa makin dekat SRR ke \(2\) (geser murni), makin tinggi risiko panas kilat dan keausan.</p>
  <h4>Contoh &amp; latihan</h4><p>Bantalan bola radial bekerja mendekati \(\mathrm{SRR} \approx 0\) (efisiensi sangat tinggi), garis pitch roda gigi memiliki \(\mathrm{SRR} = 0\), sedangkan puncak gigi roda gigi dan flat-tappet cam mengalami SRR besar sehingga membutuhkan aditif pelindung lebih kuat. Latihan: hitung nilai SRR bila permukaan 1 bergerak \(4\text{ m/s}\) dan permukaan 2 bergerak \(2\text{ m/s}\) searah.</p>
  <h4>Batas Cakupan</h4><p>Perhitungan profil kurva traksi EHL mendalam di luar cakupan Buku 73 (Hutchings &amp; Shipway, 2017).</p>
  <h4>Keterkaitan</h4><p>Mengaitkan kembali perbedaan perilaku roda gigi (8.B) dan cam (9.B).</p>
  <h4>Kesalahan umum</h4><p>Menggunakan satu kurva gesek gelinding murni untuk memprediksi panas gesek gigi yang bergeser cepat.</p>
  </details>

  <details>
  <summary><h3>D. Kapan analisis harus berpindah ke Buku 76, 77, 80, atau 81</h3></summary>
  <p><strong>Catatan:</strong> Menyusun peta navigasi akhir bagi pembaca yang menghadapi masalah melebihi cakupan kurva Stribeck konseptual.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca dapat mengarahkan kebutuhan perhitungan atau pengujian lebih lanjut ke buku rumpun Tribologi yang tepat.</p>
  <h4>Poin bahasan</h4><ul><li>Butuh hitung \(h_{\min}\) dan \(\Lambda\) EHL penuh \(\to\) Buku 76</li><li>Butuh klasifikasi dan laju keausan Archard \(\to\) Buku 77</li><li>Butuh analisis oli bekas (ppm logam, TAN) \(\to\) Buku 78; pelumas padat \(\to\) Buku 79; uji lab \(\to\) Buku 80; diagnosis lapangan \(\to\) Buku 81</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Peta navigasi resmi rumpun Tribologi dan Pelumasan (Buku 71–81) (Bhushan, 2013).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Rumuskan pertanyaan inti yang belum terjawab oleh peta Stribeck konseptual. (2) Cocokkan dengan fokus bahasan Buku 76–81. (3) Lanjutkan analisis menggunakan alat ukur atau persamaan dari buku tersebut.</p>
  <h4>Contoh &amp; latihan</h4><p>Setelah menyimpulkan bahwa sebuah bantalan rol bekerja di tekanan GPa dengan potensi EHL tipis, pembaca langsung melanjutkan ke Buku 76 untuk menghitung \(h_{\min}\) Dowson–Higginson dan memeriksa kebersihan oli di Buku 78. Latihan: tentukan buku tujuan yang tepat apabila Anda ingin (a) merancang eksperimen tribometer pin-on-disc dan (b) menafsirkan lonjakan kadar Fe pada uji oli bekas.</p>
  <h4>Batas Cakupan</h4><p>Penanda batas akhir Buku 73 terhadap buku tetangga (Bhushan, 2013).</p>
  <h4>Keterkaitan</h4><p>Menghubungkan seluruh buku di rumpun Tribologi dan Pelumasan.</p>
  <h4>Kesalahan umum</h4><p>Memaksakan rumus Hersey sederhana untuk menyelesaikan masalah yang memerlukan analisis EHL numerik atau uji laboratorium.</p>
  </details>

  <details>
  <summary><h3>E. Ringkasan penutup seluruh seri Blueprint Buku 73</h3></summary>
  <p><strong>Catatan:</strong> Merangkum inti pengetahuan 20 bab Buku 73 beserta empat rujukan akademik baku yang menjadi tumpuannya.</p>
  <p><strong>Brief:</strong></p>
  <h4>Tujuan</h4><p>Pembaca mampu merangkum fungsi kurva Stribeck, ciri tiga rezim, bahaya boundary, efek suhu, dan batas model dalam satu sintesis utuh.</p>
  <h4>Poin bahasan</h4><ul><li>Peta utuh: Anatomi Stribeck (Bab 1) \(\to\) Tiga Rezim (Bab 2–4) \(\to\) Transisi &amp; Pemilihan (Bab 5–7) \(\to\) Bahaya &amp; Aplikasi (Bab 8–20)</li><li>Daftar 4 rujukan utama terverifikasi (Stachowiak &amp; Batchelor 2014, Hutchings &amp; Shipway 2017, Bhushan 2013, Hamrock, Schmid, &amp; Jacobson 2004)</li><li>Kesadaran batas disiplin dan keselamatan operasi</li></ul>
  <h4>Definisi &amp; notasi</h4><p>Sintesis akhir Buku 73: \(\mu\) vs. \(H = \eta N / P\) sebagai peta keputusan tribologi (Stachowiak &amp; Batchelor, 2014; Hutchings &amp; Shipway, 2017; Bhushan, 2013; Hamrock, Schmid, &amp; Jacobson, 2004).</p>
  <h4>Rumus &amp; prosedur</h4><p>(1) Selalu periksa label, skala, dan satuan sumbu sebelum membaca kurva Stribeck. (2) Gunakan viskositas pada suhu operasi aktual dan perhitungkan fase start-stop serta beban kejut. (3) Padukan margin viskositas dengan aditif AW/EP atau pelumas padat sesuai rezim kerja.</p>
  <h4>Contoh &amp; latihan</h4><p>Pemahaman kokoh mengenai tiga rezim pelumasan membekali insinyur mesin untuk memilih oli secara rasional, mencegah kerusakan panas berantai (thermal runaway/scuffing), dan melanjutkan studi ke sifat pelumas (<strong>Buku 74</strong>) serta perhitungan film EHL penuh (<strong>Buku 76</strong>). Latihan: buat satu lembar rangkuman visual kurva Stribeck buatan sendiri yang menandai letak engsel, rantai, cam, bantalan jurnal, dan bantalan rol.</p>
  <h4>Batas Cakupan</h4><p>Penutup resmi seluruh rangkaian Bab 1–20 Blueprint Buku 73.</p>
  <h4>Keterkaitan</h4><p>Menutup buku ketiga dari rumpun Tribologi dan Pelumasan (setelah Buku 71 dan 72).</p>
  <h4>Kesalahan umum</h4><p>Menyimpan grafik Stribeck tanpa menuliskan konteks suhu kerja, kekasaran permukaan, atau jenis aditif.</p>
  </details>

</details>

<h2>Daftar Pustaka</h2>
<ul>
  <li>Bhushan, B. (2013). <em>Introduction to Tribology</em> (2nd ed.). John Wiley &amp; Sons. ISBN 978-1-119-94453-9.</li>
  <li>Hamrock, B. J., Schmid, S. R., &amp; Jacobson, B. O. (2004). <em>Fundamentals of Fluid Film Lubrication</em> (2nd ed.). CRC Press. ISBN 978-0-8247-5371-9.</li>
  <li>Hutchings, I., &amp; Shipway, P. (2017). <em>Tribology: Friction and Wear of Engineering Materials</em> (2nd ed.). Butterworth-Heinemann. ISBN 978-0-08-100910-9.</li>
  <li>Stachowiak, G. W., &amp; Batchelor, A. W. (2014). <em>Engineering Tribology</em> (4th ed.). Elsevier / Butterworth-Heinemann. ISBN 978-0-12-397047-3.</li>
</ul>
